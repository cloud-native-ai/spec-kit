#!/usr/bin/env python3
"""check-delivery-container.py — deterministic container-fitness check for a delivered HTML (D1/D6 #17).

Checks the *container*, not the diagram: an oversized image inside a scrollable figure must
stay reachable (no bare auto/center margins that push content past scrollLeft 0), a wide
image must ride a full-viewport `figure.wide` instead of a narrow card, and referenced
images must exist next to the HTML.

Usage:
  check-delivery-container.py --html FILE [--report NEW.json]

Exit codes: 0 pass; 1 violations (report still written); 2 usage or I/O error.
"""
from __future__ import annotations

import argparse
import json
import re
import struct
import sys
from pathlib import Path

VERSION = "1.0.0"

# CSS selectors whose horizontal centering can push an overflowing image out of reach.
IMG_RULE = re.compile(r"figure(?![\w-])[^{}]*\bimg\b[^{}]*\{([^}]*)\}", re.S)
HORIZONTAL_CENTER = re.compile(
    r"(?:margin-inline|margin-left|margin-right|margin)\s*:\s*([^;}]*)", re.S)
SAFE = re.compile(r"\bsafe\s+center\b")
BARE_CENTER = re.compile(r"(?<![\w-])(?:auto|center)(?![\w-])")
FIGURE_TAG = re.compile(r"<figure\b([^>]*)>(.*?)</figure>", re.S | re.I)
IMG_TAG = re.compile(r"<img\b([^>]*)>", re.S | re.I)
ATTR = re.compile(r"([\w-]+)\s*=\s*(\"[^\"]*\"|'[^']*')")
STYLE_BLOCK = re.compile(r"<style\b[^>]*>(.*?)</style>", re.S | re.I)
MEASURE = re.compile(r"--measure\s*:\s*(\d+)px")


def attrs(tag: str) -> dict:
    return {k.lower(): v[1:-1] for k, v in ATTR.findall(tag)}


def image_width(path: Path) -> int | None:
    """Intrinsic width in px: PNG IHDR, or SVG width attribute."""
    data = path.read_bytes()
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return struct.unpack(">I", data[16:20])[0]
    head = data[:4096].decode("utf-8", "replace")
    m = re.search(r"<svg\b[^>]*\bwidth=\"(\d+)(?:px)?\"", head)
    return int(m.group(1)) if m else None


def check(html_path: Path) -> list[dict]:
    violations: list[dict] = []
    text = html_path.read_text(encoding="utf-8")
    css = "\n".join(STYLE_BLOCK.findall(text))
    # Strip HTML comments everywhere, and CSS comments inside <style> blocks — both carry
    # example markup in delivery.css's header, not delivered content.
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"(<style\b[^>]*>)(.*?)(</style>)",
                  lambda m: m.group(1) + re.sub(r"/\*.*?\*/", "", m.group(2), flags=re.S) + m.group(3),
                  text, flags=re.S | re.I)
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)

    def fail(code, detail):
        violations.append({"code": code, "detail": detail})

    # 1. Reachable centering. Safe implementation = the figure is a flex container
    #    (flex auto margins absorb only positive free space; overflow falls back to start)
    #    and img margins are auto. Bare auto/center on a *block* figure is the observed bug.
    fig_is_flex = False
    for m in re.finditer(r"figure[^{}]*\{([^}]*)\}", css):
        if re.search(r"display\s*:\s*(?:inline-)?flex\b", m.group(1)):
            fig_is_flex = True
    for body in IMG_RULE.findall(css):
        for value in HORIZONTAL_CENTER.findall(body):
            tokens = value.strip()
            if SAFE.search(tokens):
                continue
            if BARE_CENTER.search(tokens) and not fig_is_flex:
                fail("unsafe-centering",
                     f"figure img horizontal margin '{tokens}' on a block figure — an "
                     "overflowing image loses its left edge past scrollLeft 0; make the "
                     "figure a flex container (delivery.css) or use 'safe center'")

    # 2. Wide-image carriage: intrinsic width > card measure requires figure.wide.
    measure = MEASURE.search(css)
    card_px = int(measure.group(1)) if measure else 960
    for fig_attrs, fig_body in FIGURE_TAG.findall(text):
        classes = attrs(fig_attrs).get("class", "").split()
        for img_attrs in IMG_TAG.findall(fig_body):
            a = attrs(img_attrs)
            src = a.get("src", "")
            if not src or src.startswith(("http://", "https://", "data:")):
                if src.startswith(("http://", "https://")):
                    fail("remote-image", f"img src is not a local relative path: {src}")
                continue
            img_path = (html_path.parent / src).resolve()
            if not img_path.is_file():
                fail("image-missing", f"referenced image not on disk: {src}")
                continue
            width = None
            if a.get("width", "").isdigit():
                width = int(a["width"])
            if width is None:
                width = image_width(img_path)
            if width is None:
                fail("width-unknown",
                     f"cannot determine intrinsic width of {src}; declare width= on <img>")
                continue
            if width > card_px and "wide" not in classes and "fit" not in classes:
                fail("wide-image-in-narrow-card",
                     f"{src} is {width}px wide (> card {card_px}px) but its figure has "
                     "neither class='wide' (full-viewport carriage) nor class='fit'")
    return violations


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    ap.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    ap.add_argument("--html", type=Path, required=True)
    ap.add_argument("--report", type=Path, default=None,
                    help="new JSON report file; an existing file is refused")
    args = ap.parse_args(argv)
    try:
        if not args.html.is_file():
            print(f"html not found: {args.html}", file=sys.stderr)
            return 2
        if args.report is not None:
            if args.report.exists() or args.report.is_symlink():
                print(f"refusing to overwrite: {args.report}", file=sys.stderr)
                return 2
            if not args.report.parent.is_dir():
                print(f"report parent missing: {args.report.parent}", file=sys.stderr)
                return 2
        violations = check(args.html)
    except (OSError, UnicodeError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    verdict = {"status": "pass" if not violations else "fail",
               "html": str(args.html), "violations": violations}
    if args.report is not None:
        args.report.write_text(json.dumps(verdict, ensure_ascii=False, indent=1) + "\n",
                               encoding="utf-8")
    print(json.dumps(verdict, ensure_ascii=False))
    return 0 if not violations else 1


if __name__ == "__main__":
    raise SystemExit(main())
