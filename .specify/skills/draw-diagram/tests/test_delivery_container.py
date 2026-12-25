"""Container-fitness contract (D1 容器条款 / D6 #17).

RED anchor (2026-12-25 user screenshot): a 4101px fishbone image inside a 960px card with
block-layout `figure img { margin-inline: auto }` pushed the image's left edge to -2941px,
outside scrollLeft's reachable range — the page opened on mid-image whitespace.

Positive: the shipped delivery.css keeps an overflowing image's left edge reachable
(flex auto margins absorb only positive free space), a wide image rides figure.wide,
and check-delivery-container.py passes a conforming page.
Negative: block-layout bare auto centering and a wide image in a narrow card must fail.

Run through the repository runner:
    bash .specify/scripts/bash/run-tests.sh .specify/skills/draw-diagram/tests/test_delivery_container.py -q
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
CSS = SKILL_ROOT / "assets" / "delivery.css"
CHECK = SKILL_ROOT / "scripts" / "check-delivery-container.py"
CONTRACT = SKILL_ROOT / "references" / "delivery-contract.md"

PNG_1PX = bytes.fromhex(
    "89504e470d0a1a0a0000000d494844520000000100000001080600000"
    "01f15c4890000000d49444154789c626001000000ffff030000060005"
    "57bfabd40000000049454e44ae426082")


def _page(css: str, figure_class: str, img_width: int) -> str:
    return (f"<!DOCTYPE html><html lang=\"zh-CN\"><head><style>{css}</style></head>"
            f"<body><main><figure class=\"{figure_class}\">"
            f"<img src=\"wide.png\" width=\"{img_width}\"></figure></main></body></html>")


def _run_checker(html: Path) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(CHECK), "--html", str(html)],
                          capture_output=True, text=True, timeout=60)


class DeliveryCssInvariants(unittest.TestCase):
    def test_figure_is_flex_and_img_auto_margins(self):
        css = CSS.read_text(encoding="utf-8")
        fig = re.search(r"figure\.diagram[^{}]*\{([^}]*)\}", css)
        self.assertIsNotNone(fig, "figure.diagram rule missing")
        self.assertRegex(fig.group(1), r"display\s*:\s*flex\b")
        img = re.search(r"figure img\s*\{([^}]*)\}", css)
        self.assertIsNotNone(img)
        self.assertRegex(img.group(1), r"margin-inline\s*:\s*auto")

    def test_wide_carriage_rule_exists(self):
        css = CSS.read_text(encoding="utf-8")
        self.assertRegex(css, r"figure\.wide\s*\{[^}]*100vw")

    def test_contract_wires_container_clause_and_d6_check(self):
        text = CONTRACT.read_text(encoding="utf-8")
        self.assertIn("容器随图选型", text)
        self.assertIn("check-delivery-container.py", text)
        self.assertIn("| 17 |", text)


class CheckerBehavior(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        (self.dir / "wide.png").write_bytes(PNG_1PX)
        self.css = CSS.read_text(encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_conforming_wide_page_passes(self):
        html = self.dir / "ok.html"
        html.write_text(_page(self.css, "diagram wide", 4101), encoding="utf-8")
        proc = _run_checker(html)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_block_auto_centering_fails(self):
        bad_css = ("figure.diagram { overflow-x: auto; } "
                   "figure img { display: block; margin-inline: auto; }")
        html = self.dir / "bad.html"
        html.write_text(_page(bad_css, "diagram wide", 4101), encoding="utf-8")
        proc = _run_checker(html)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("unsafe-centering", proc.stdout)

    def test_wide_image_in_narrow_card_fails(self):
        html = self.dir / "narrow.html"
        html.write_text(_page(self.css, "diagram", 4101), encoding="utf-8")
        proc = _run_checker(html)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("wide-image-in-narrow-card", proc.stdout)

    def test_small_image_without_wide_passes(self):
        # Domain-legitimate reverse case: a 760px image in the default card must NOT flag.
        html = self.dir / "small.html"
        html.write_text(_page(self.css, "diagram", 760), encoding="utf-8")
        proc = _run_checker(html)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

    def test_missing_image_fails(self):
        html = self.dir / "missing.html"
        html.write_text(_page(self.css, "diagram wide", 4101).replace("wide.png", "gone.png"),
                        encoding="utf-8")
        proc = _run_checker(html)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("image-missing", proc.stdout)

    def test_help_version_and_undeclared_option(self):
        for flag in ("--help", "--version"):
            proc = subprocess.run([sys.executable, str(CHECK), flag],
                                  capture_output=True, text=True, timeout=60)
            self.assertEqual(proc.returncode, 0, f"{flag}: {proc.stderr}")
        proc = subprocess.run([sys.executable, str(CHECK), "--definitely-not-an-option"],
                              capture_output=True, text=True, timeout=60)
        self.assertEqual(proc.returncode, 2)


if __name__ == "__main__":
    unittest.main()
