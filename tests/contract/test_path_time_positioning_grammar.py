"""Contract guard: canonical form, escaping, anchors, round-trip (Feature 135).

Covers `contracts/grammar-and-anchors.contract.md` C-15…C-27 and the grammar
side of SC-002: canonical form and fixed segmentation, closed escaping
(%25/%23) and literal characters, path safety rejections, time-input lexical
classification and rejected expressions, anchor syntax, parse/format round-trip
and format rejections, content identity, line/heading/symbol anchor resolution,
pin-audit compatibility, and a red-green fixture over illegal inputs.

The engine is driven as a subprocess through argv arrays against temporary Git
repositories built in ``tmp_path``; every helper asserts the subject exists with
a ``missing subject:`` message so the pre-implementation red run fails cleanly.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
ENGINE_REL = "scripts/python/path-time-positioning.py"
ENGINE = ROOT / ENGINE_REL
PIN_AUDIT_REL = "scripts/python/pin-audit.py"
PIN_AUDIT = ROOT / PIN_AUDIT_REL
PIN_AUDIT_SHA256 = "28863c70746dff67016b9d7ee0b88252e1bddf88d6de646fbb37f080cfb34f6b"

FULL40 = "0123456789abcdef0123456789abcdef01234567"
FULL64 = "0123456789abcdef" * 4

APP_PY = (
    "# First Heading\n"
    "alpha = 1\n"
    "def foo():\n"
    "    return alpha\n"
    "\n"
    "## Second Heading\n"
    "beta = foo()\n"
    'label = "alpha beta"\n'
)
GUIDE_MD = "# Guide\nintro line\n\n## Details\nbody line\n"

TEXT_FILES = {
    "src/app.py": APP_PY,
    "docs/guide.md": GUIDE_MD,
    "empty.txt": "",
    "oneline.txt": "only\n",
    "two.txt": "a\n\n",
    "sym/unique.txt": "def uniqueThing():\n    return 1\n",
    "sym/prefix.txt": "uniqueThing2\n",
    "sym/wrapped.txt": "my_uniqueThing\nuniqueThing here\n",
    "dup_heading.md": "# Dup\ntext\n# Dup\n",
    "escaped_heading.md": "## C# 100%\nbody\n",
    "symbols.py": '# marker_symbol in comment\nx = "marker_symbol"\n',
    "single_symbol.py": 's = "only_sym"\n',
    "odd/at@b:c file.txt": "special\n",
    "\u76ee\u5f55/\u6587\u4ef6.txt": "unicode\n",
    "Case/File.txt": "case\n",
    "caf\u00e9.txt": "accent\n",
    "old/name.txt": "rename me\n",
}
BYTE_FILES = {
    "bin/data.bin": b"\x00\x01alpha\n",
    "latin1.txt": b"\xff\xfe alpha\n",
}


class Run:
    def __init__(self, proc):
        self.proc = proc
        self.rc = proc.returncode
        self.out = proc.stdout.decode("utf-8", "replace")
        self.err = proc.stderr.decode("utf-8", "replace")


def _require_engine() -> Path:
    assert ENGINE.is_file(), f"missing subject: {ENGINE_REL}"
    return ENGINE


def _run(*args, cwd=None, env=None) -> Run:
    engine = _require_engine()
    proc = subprocess.run(
        [sys.executable, str(engine), *[str(a) for a in args]],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        cwd=str(cwd or ROOT), env=env,
    )
    return Run(proc)


def _json(run: Run) -> dict:
    assert run.out.strip(), (
        f"expected JSON on stdout, got empty (rc={run.rc}, stderr={run.err[:300]})")
    try:
        payload = json.loads(run.out)
    except ValueError as exc:
        raise AssertionError(f"stdout is not JSON ({exc}): {run.out[:300]}")
    assert isinstance(payload, dict), f"JSON payload is not an object: {run.out[:200]}"
    return payload


def _parse(locator: str) -> Run:
    return _run("--action", "parse", "--locator", locator, "--format", "json")


def _format(structured: dict) -> Run:
    return _run(
        "--action", "format",
        "--structured", json.dumps(structured, ensure_ascii=False),
        "--format", "json",
    )


def _resolve(repo: Path, locator: str = None, structured: dict = None) -> Run:
    args = ["--action", "resolve", "--repo", str(repo), "--format", "json"]
    if locator is not None:
        args += ["--locator", locator]
    else:
        args += ["--structured", json.dumps(structured, ensure_ascii=False)]
    return _run(*args)


def _check(repo: Path, *locators: str) -> Run:
    args = ["--action", "check", "--repo", str(repo), "--format", "json"]
    for locator in locators:
        args += ["--locator", locator]
    return _run(*args)


def _git_env():
    env = dict(os.environ)
    env.update({
        "GIT_AUTHOR_NAME": "Fixture",
        "GIT_AUTHOR_EMAIL": "fixture@example.com",
        "GIT_COMMITTER_NAME": "Fixture",
        "GIT_COMMITTER_EMAIL": "fixture@example.com",
    })
    return env


def _git(repo: Path, *args, check=True):
    proc = subprocess.run(
        ["git", "-C", str(repo), *[str(a) for a in args]],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=_git_env(),
    )
    if check:
        assert proc.returncode == 0, (
            f"git {' '.join(str(a) for a in args)} failed rc={proc.returncode}: "
            f"{proc.stderr.decode('utf-8', 'replace')[:400]}")
    return proc


def _git_out(repo: Path, *args) -> str:
    return _git(repo, *args).stdout.decode("utf-8").strip()


def _make_repo(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    _git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    for rel, content in TEXT_FILES.items():
        path = repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8"))
    for rel, content in BYTE_FILES.items():
        path = repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    os.symlink("src/app.py", str(repo / "link"))
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "initial")
    c1 = _git_out(repo, "rev-parse", "HEAD")
    _git(repo, "tag", "v1-light")
    _git(repo, "tag", "-a", "v1-ann", "-m", "annotated tag")
    _git(repo, "branch", "feature")
    blob = _git_out(repo, "rev-parse", "HEAD:src/app.py")
    _git(repo, "tag", "-a", "blob-ann", blob, "-m", "annotated blob tag")

    (repo / "src/app.py").write_bytes((APP_PY + "gamma = 2\n").encode("utf-8"))
    (repo / "new").mkdir()
    _git(repo, "mv", "old/name.txt", "new/name.txt")
    (repo / "added_c2.txt").write_bytes(b"new\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "second")
    c2 = _git_out(repo, "rev-parse", "HEAD")
    return {
        "repo": repo,
        "c1": c1,
        "c2": c2,
        "blob_src": blob,
        "blob_empty": _git_out(repo, "rev-parse", "HEAD:empty.txt"),
    }


def _load_module(name: str, path: Path):
    assert path.is_file(), f"missing subject: {path.relative_to(ROOT).as_posix()}"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None, f"unable to load {path}"
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _field(payload: dict, key: str):
    assert key in payload, f"missing field {key!r} in {sorted(payload)}"
    return payload[key]


# --------------------------------------------------------------------------- #
# C-15 / C-16 — canonical form and fixed segmentation
# --------------------------------------------------------------------------- #

def test_canonical_form_and_segmentation():
    _require_engine()
    run = _parse(f"{FULL40}:src/app.py")
    assert run.rc == 0, f"canonical locator must parse: {run.err[:300]}"
    payload = _json(run)
    assert payload["schema_version"] == 1
    assert payload["action"] == "parse"
    assert payload["locator"] == f"{FULL40}:src/app.py"
    assert payload["temporal_input"] == FULL40
    assert payload["input_category"] == "full-commit"
    assert payload["path"] == "src/app.py"
    assert payload["anchor"] is None

    # First ':' splits time from path phrase; later ':' belong to the path.
    run = _parse(f"{FULL40}:odd/at@b:c file.txt")
    assert run.rc == 0, run.err
    payload = _json(run)
    assert payload["temporal_input"] == FULL40
    assert payload["path"] == "odd/at@b:c file.txt"
    assert payload["anchor"] is None

    # First unescaped '#' starts the optional anchor phrase; %23 stays literal.
    payload = _json(_parse(f"{FULL40}:p%23q#heading=A"))
    assert payload["path"] == "p#q"
    assert payload["anchor"] == {"kind": "heading", "value": "A"}
    payload = _json(_parse(f"{FULL40}:p#heading=A%23B"))
    assert payload["path"] == "p"
    assert payload["anchor"] == {"kind": "heading", "value": "A#B"}
    # Only the first '=' splits anchor kind from value.
    payload = _json(_parse(f"{FULL40}:p#heading=A=B"))
    assert payload["anchor"] == {"kind": "heading", "value": "A=B"}
    payload = _json(_parse(f"{FULL40}:src/app.py#line=2"))
    assert payload["anchor"] == {"kind": "line", "value": "2"}

    # Segmentation errors: missing ':', empty time, empty path, multiple anchors.
    for locator, message in (
        ("no-colon-here", "missing temporal/path separator ':'"),
        (":src/app.py", "empty temporal component"),
        (f"{FULL40}:", "empty path component"),
        (f"{FULL40}:p#line=1#line=2", "multiple anchors"),
        (f"{FULL40}:p#line=", "empty anchor value"),
        (f"{FULL40}:p#bogus=x", "unknown anchor kind"),
        (f"{FULL40}:p#line", "missing '=' in anchor"),
    ):
        run = _parse(locator)
        assert run.rc == 1, f"{locator!r} must fail with exit 1, got rc={run.rc}"
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (locator, payload)
        assert payload["message"] == message, (locator, payload.get("message"))
        assert payload["action"] == "parse"
        assert payload["locator"] == locator

    # parse performs no normalization and does not access a repository.
    payload = _json(_parse("HEAD:src/app.py"))
    assert payload["temporal_input"] == "HEAD"
    assert payload["input_category"] == "mutable-ref"
    payload = _json(_parse(f"{FULL40.upper()}:src/app.py"))
    assert payload["temporal_input"] == FULL40.upper()
    assert payload["input_category"] == "mutable-ref"
    payload = _json(_parse(f"{'0' * 40}:src/app.py"))
    assert payload["input_category"] == "full-commit"


# --------------------------------------------------------------------------- #
# C-17 — closed escaping and literal characters
# --------------------------------------------------------------------------- #

def test_closed_escaping_and_literal_characters():
    _require_engine()
    payload = _json(_parse(f"{FULL40}:a%25b%23c.md#line=1"))
    assert payload["path"] == "a%b#c.md"
    assert payload["anchor"] == {"kind": "line", "value": "1"}

    # Single-pass decode: %2523 becomes the literal three characters %23.
    payload = _json(_parse(f"{FULL40}:x%2523y"))
    assert payload["path"] == "x%23y"

    # '%' and '#' are the only escaped characters; all other %XX are malformed.
    for locator in (
        f"{FULL40}:p%",
        f"{FULL40}:p%2",
        f"{FULL40}:p%2f",
        f"{FULL40}:p%2F",
        f"{FULL40}:p%41",
        f"{FULL40}:p#heading=a%2fb",
    ):
        run = _parse(locator)
        assert run.rc == 1, f"{locator!r} must be rejected"
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (locator, payload)
        assert payload["message"] == "malformed escape sequence", (locator, payload)

    # Literal '/', '@', ':', space, Unicode and '=' round-trip unchanged.
    literal_path = "odd/at@b:c file/\u76ee\u5f55 \u6587\u4ef6.txt"
    payload = _json(_parse(f"{FULL40}:{literal_path}#heading=A=B"))
    assert payload["path"] == literal_path
    assert payload["anchor"] == {"kind": "heading", "value": "A=B"}

    structured = {
        "temporal": FULL40,
        "path": "a@b:c d/\u6587\u4ef6 #1%2.txt",
        "anchor": {"kind": "heading", "value": "H#1%2"},
    }
    run = _format(structured)
    assert run.rc == 0, run.err
    locator = _json(run)["locator"]
    assert locator.startswith(FULL40 + ":")
    assert "a@b:c d/\u6587\u4ef6 %231%252.txt" in locator
    assert "#heading=H%231%252" in locator
    assert locator.count("#") == 1, f"only the anchor lead may stay unescaped: {locator!r}"
    back = _json(_parse(locator))
    assert back["path"] == structured["path"]
    assert back["anchor"] == structured["anchor"]

    # No case folding or Unicode normalization.
    for path in ("Src/App.py", "Caf\u00e9.txt", "Cafe\u0301.txt"):
        run = _format({"temporal": FULL40, "path": path})
        assert run.rc == 0, (path, run.err)
        roundtrip = _json(_parse(_json(run)["locator"]))
        assert roundtrip["path"] == path, f"path must round-trip verbatim: {path!r}"


# --------------------------------------------------------------------------- #
# C-18 — path safety rejections
# --------------------------------------------------------------------------- #

def test_path_safety_rejections():
    _require_engine()
    cases = (
        ("/abs/path", "absolute path"),
        ("./a", "leading './'"),
        (".", "'.' segment"),
        ("a/./b", "'.' segment"),
        ("..", "'..' segment"),
        ("../a", "'..' segment"),
        ("a/../b", "'..' segment"),
        ("a//b", "empty path segment"),
        ("a/", "trailing slash"),
        ("a\\b", "backslash in path"),
        ("a\x01b", "control character in path"),
        ("a\x7fb", "control character in path"),
    )
    for path, message in cases:
        run = _parse(f"{FULL40}:{path}")
        assert run.rc == 1, f"unsafe path {path!r} must be rejected"
        payload = _json(run)
        assert payload["result"] == "unsafe-path", (path, payload)
        assert payload["message"] == message, (path, payload.get("message"))

    # NUL cannot travel through argv; exercise the structured decode path.
    run = _format({"temporal": FULL40, "path": "a\u0000b"})
    assert run.rc == 1, f"NUL path must be rejected: rc={run.rc}"
    payload = _json(run)
    assert payload["result"] == "unsafe-path"
    assert payload["message"] == "NUL character in path"

    # Empty path is a syntax failure, not unsafe-path.
    payload = _json(_parse(f"{FULL40}:"))
    assert payload["result"] == "invalid-locator"
    assert payload["message"] == "empty path component"

    # Decoding happens before the safety check; %2e is not a valid escape.
    payload = _json(_parse(f"{FULL40}:a/%2e%2e/b"))
    assert payload["result"] == "invalid-locator"
    assert payload["message"] == "malformed escape sequence"


# --------------------------------------------------------------------------- #
# C-19 / C-20 — accepted time variants and rejected expressions
# --------------------------------------------------------------------------- #

def test_time_variant_classification_and_rejected_expressions():
    _require_engine()
    accepted = (
        (FULL40, "full-commit"),
        (FULL64, "full-commit"),
        ("abcd", "abbreviated-commit"),
        ("abc123", "abbreviated-commit"),
        ("0" * 39, "abbreviated-commit"),
        ("a" * 41, "abbreviated-commit"),
        (FULL40.upper(), "mutable-ref"),
        ("Abcdef12", "mutable-ref"),
        ("HEAD", "mutable-ref"),
        ("main", "mutable-ref"),
        ("v1-ann", "mutable-ref"),
        ("refs/heads/main", "mutable-ref"),
    )
    for token, category in accepted:
        run = _parse(f"{token}:src/app.py")
        assert run.rc == 0, f"{token!r} must parse: {run.err[:300]}"
        payload = _json(run)
        assert payload["input_category"] == category, (token, payload["input_category"])
        assert payload["temporal_input"] == token

    rejected = (
        "base..head", "HEAD~1", "HEAD^", "HEAD~2", "HEAD^2",
        "HEAD@{1}", "@{u}", "-foo", "/foo", "foo/", "a//b",
        "foo.lock", "foo bar", "foo?", "foo*", "foo[0]",
        "foo\\bar",
    )
    for token in rejected:
        run = _parse(f"{token}:src/app.py")
        assert run.rc == 1, f"temporal token {token!r} must be rejected"
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (token, payload)
        assert payload["message"] == "unsupported temporal expression", (token, payload)

    for temporal in ("abc123", FULL40.upper(), "HEAD", "main", "v1-ann", "0" * 63):
        run = _format({"temporal": temporal, "path": "src/app.py"})
        assert run.rc == 1, f"format must reject non-canonical temporal {temporal!r}"
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (temporal, payload)
        assert payload["message"] == "non-canonical temporal component"

    for temporal in (FULL40, FULL64):
        run = _format({"temporal": temporal, "path": "src/app.py"})
        assert run.rc == 0, run.err
        assert _json(run)["locator"] == f"{temporal}:src/app.py"


# --------------------------------------------------------------------------- #
# C-22…C-24 syntax side + C-27 — anchor syntax in parse/format
# --------------------------------------------------------------------------- #

def test_anchor_syntax_invalid_locator_cases():
    _require_engine()
    for locator, message in (
        (f"{FULL40}:p#line=", "empty anchor value"),
        (f"{FULL40}:p#heading=", "empty anchor value"),
        (f"{FULL40}:p#symbol=", "empty anchor value"),
        (f"{FULL40}:p#line", "missing '=' in anchor"),
        (f"{FULL40}:p#heading", "missing '=' in anchor"),
        (f"{FULL40}:p#kind=x", "unknown anchor kind"),
        (f"{FULL40}:p#line=1#line=2", "multiple anchors"),
        (f"{FULL40}:p#heading=A#b", "multiple anchors"),
    ):
        run = _parse(locator)
        assert run.rc == 1, locator
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (locator, payload)
        assert payload["message"] == message, (locator, payload.get("message"))

    # parse accepts semantically invalid non-empty values (no repo judgement).
    for locator, expected in (
        (f"{FULL40}:p#line=0", {"kind": "line", "value": "0"}),
        (f"{FULL40}:p#line=01", {"kind": "line", "value": "01"}),
        (f"{FULL40}:p#line=-1", {"kind": "line", "value": "-1"}),
        (f"{FULL40}:p#symbol=1abc", {"kind": "symbol", "value": "1abc"}),
        (f"{FULL40}:p#symbol=foo-bar", {"kind": "symbol", "value": "foo-bar"}),
        (f"{FULL40}:p#heading=\u4efb\u610f", {"kind": "heading", "value": "\u4efb\u610f"}),
    ):
        run = _parse(locator)
        assert run.rc == 0, (locator, run.err[:200])
        assert _json(run)["anchor"] == expected

    # format rejects illegal anchors as invalid-locator (never anchor-unresolvable).
    invalid_anchors = (
        {"kind": "bogus", "value": "x"},
        {"kind": "line", "value": ""},
        {"kind": "heading", "value": ""},
        {"kind": "symbol", "value": ""},
        {"kind": "line", "value": "0"},
        {"kind": "line", "value": "01"},
        {"kind": "line", "value": "-1"},
        {"kind": "line", "value": "abc"},
        {"kind": "symbol", "value": "1abc"},
        {"kind": "symbol", "value": "a-b"},
    )
    templates = {
        "invalid canonical anchor", "empty anchor value", "unknown anchor kind",
    }
    for anchor in invalid_anchors:
        run = _format({"temporal": FULL40, "path": "src/app.py", "anchor": anchor})
        assert run.rc == 1, (anchor, run.out)
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (anchor, payload)
        assert payload["message"] in templates, (anchor, payload)
        assert payload["result"] != "anchor-unresolvable"

    for bad_anchor in ("line=1", {"kind": "line"}):
        run = _format({"temporal": FULL40, "path": "src/app.py", "anchor": bad_anchor})
        assert run.rc == 2, (bad_anchor, run.out, run.err)
        assert run.err.startswith("path-time-positioning: ")
        assert "malformed structured input" in run.err


# --------------------------------------------------------------------------- #
# C-27 — parse/format round-trip and format rejection matrix
# --------------------------------------------------------------------------- #

def test_parse_format_roundtrip_and_format_rejections():
    _require_engine()
    values = [
        {"temporal": FULL40, "path": "src/app.py"},
        {"temporal": FULL40, "path": "odd/at@b:c file.txt", "anchor": {"kind": "line", "value": "3"}},
        {"temporal": FULL40, "path": "\u76ee\u5f55/\u6587\u4ef6.txt", "anchor": {"kind": "line", "value": "42"}},
        {"temporal": FULL40, "path": "a#b%c.txt"},
        {"temporal": FULL40, "path": "Caf\u00e9.txt", "anchor": {"kind": "symbol", "value": "uniqueThing"}},
        {"temporal": FULL64, "path": "a@b:c d", "anchor": {"kind": "heading", "value": "H #1%2"}},
    ]
    for value in values:
        run = _format(value)
        assert run.rc == 0, (value, run.err[:300])
        payload = _json(run)
        assert payload["action"] == "format"
        locator = payload["locator"]
        parsed = _json(_parse(locator))
        assert parsed["temporal_input"] == value["temporal"]
        assert parsed["input_category"] == "full-commit"
        assert parsed["path"] == value["path"]
        assert parsed["anchor"] == value.get("anchor"), (value, parsed["anchor"])
        # format(parse(x)) stabilizes on the canonical text.
        rebuilt = {"temporal": parsed["temporal_input"], "path": parsed["path"]}
        if parsed["anchor"] is not None:
            rebuilt["anchor"] = parsed["anchor"]
        again = _json(_format(rebuilt))
        assert again["locator"] == locator

    for canonical in (
        f"{FULL40}:odd/at@b:c file.txt#line=2",
        f"{FULL40}:a%23b%25c#heading=H%23",
        f"{FULL64}:src/app.py",
    ):
        parsed = _json(_parse(canonical))
        rebuilt = {"temporal": parsed["temporal_input"], "path": parsed["path"]}
        if parsed["anchor"] is not None:
            rebuilt["anchor"] = parsed["anchor"]
        rendered = _json(_format(rebuilt))
        assert rendered["locator"] == canonical, (canonical, rendered["locator"])

    # format rejections: non-canonical temporal / illegal anchor -> invalid-locator.
    for temporal in ("abc123", FULL40.upper(), "HEAD"):
        payload = _json(_format({"temporal": temporal, "path": "src/app.py"}))
        assert payload["result"] == "invalid-locator"

    # Illegal path -> unsafe-path.
    for path, message in (
        ("/abs", "absolute path"),
        ("./a", "leading './'"),
        ("a/../b", "'..' segment"),
        ("a//b", "empty path segment"),
        ("a/", "trailing slash"),
        ("a\\b", "backslash in path"),
        ("a\u0000b", "NUL character in path"),
        ("a\x01b", "control character in path"),
    ):
        run = _format({"temporal": FULL40, "path": path})
        assert run.rc == 1, (path, run.out)
        payload = _json(run)
        assert payload["result"] == "unsafe-path", (path, payload)
        assert payload["message"] == message, (path, payload.get("message"))

    # Malformed structured input exits 2 with a stderr diagnostic and empty stdout.
    malformed = [
        "{not json",
        "[]",
        "null",
        "{}",
        json.dumps({"temporal": FULL40}),
        json.dumps({"temporal": FULL40, "path": "a", "extra": 1}),
        json.dumps({"temporal": 123, "path": "a"}),
        json.dumps({"temporal": FULL40, "path": ["a"]}),
        json.dumps({"temporal": FULL40, "path": "a", "content_identity": FULL40}),
    ]
    for raw in malformed:
        run = _run("--action", "format", "--structured", raw, "--format", "json")
        assert run.rc == 2, (raw, run.rc, run.out, run.err)
        assert run.out == "", f"malformed structured input must not emit stdout: {run.out[:200]!r}"
        assert run.err.startswith("path-time-positioning: "), run.err[:200]
        assert "malformed structured input" in run.err, run.err[:200]
        assert "Traceback" not in run.err


# --------------------------------------------------------------------------- #
# C-25 — content identity (parsed text absence + structured cases)
# --------------------------------------------------------------------------- #

def test_content_identity_text_absence_and_structured_cases(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1, blob = fixture["repo"], fixture["c1"], fixture["blob_src"]

    # The canonical text grammar carries no content identity.
    parsed = _json(_parse(f"{c1}:src/app.py"))
    assert "content_identity" not in parsed
    assert set(parsed) == {
        "schema_version", "action", "locator", "temporal_input",
        "input_category", "path", "anchor",
    }

    # Content-identity-only (or missing one positional component) is the named
    # invalid-locator exception (exit 1), not malformed structured input.
    for structured in (
        {"content_identity": blob},
        {"temporal": c1, "content_identity": blob},
        {"path": "src/app.py", "content_identity": blob},
    ):
        run = _resolve(repo, structured=structured)
        assert run.rc == 1, (structured, run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (structured, payload)

    # Schema-level malformed or formatting errors exit 2 without a result label.
    for bad_identity in ("z" * 40, blob.upper(), "abc", blob + "a", 123):
        run = _resolve(repo, structured={
            "temporal": c1, "path": "src/app.py", "content_identity": bad_identity})
        assert run.rc == 2, (bad_identity, run.rc, run.out, run.err)
        assert run.out == "", f"exit 2 must not emit stdout: {run.out[:200]!r}"
        assert run.err.startswith("path-time-positioning: "), run.err[:200]
        assert "Traceback" not in run.err

    # Matching identity resolves; mismatching identity is content-mismatch (exit 1).
    run = _resolve(repo, structured={
        "temporal": c1, "path": "src/app.py", "content_identity": blob})
    assert run.rc == 0, run.err
    payload = _json(run)
    assert payload["result"] == "resolved"
    assert payload["blob"] == blob
    assert payload["anchor"] is None
    assert payload["workspace_observation"] == "not-applicable"

    other_blob = fixture["blob_empty"]
    assert other_blob != blob
    run = _resolve(repo, structured={
        "temporal": c1, "path": "src/app.py", "content_identity": other_blob})
    assert run.rc == 1, run.out
    payload = _json(run)
    assert payload["result"] == "content-mismatch"
    assert payload["message"] == "content identity does not match resolved blob"

    # Priority 2 > 1 > 0: environment error outranks the content-only invalid-locator.
    non_git = tmp_path / "not_a_repo"
    non_git.mkdir()
    run = _resolve(non_git, structured={"content_identity": blob})
    assert run.rc == 2, (run.rc, run.out, run.err)
    payload = _json(run)
    assert payload["result"] == "not-a-git-repo"


# --------------------------------------------------------------------------- #
# C-22 — line anchor resolution semantics
# --------------------------------------------------------------------------- #

def test_line_anchor_resolution_semantics(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]

    def _resolve_anchor(path: str, suffix: str):
        run = _resolve(repo, locator=f"{c1}:{path}{suffix}")
        return run.rc, _json(run)

    rc, payload = _resolve_anchor("oneline.txt", "#line=1")
    assert rc == 0, payload
    assert payload["result"] == "resolved"
    assert payload["anchor"] == {"kind": "line", "value": "1", "line": 1}

    rc, payload = _resolve_anchor("two.txt", "#line=2")
    assert rc == 0, payload
    assert payload["anchor"]["line"] == 2

    rc, payload = _resolve_anchor("src/app.py", "#line=3")
    assert rc == 0, payload
    assert payload["anchor"] == {"kind": "line", "value": "3", "line": 3}
    rc, payload = _resolve_anchor("src/app.py", "#line=8")
    assert rc == 0, payload
    assert payload["anchor"]["line"] == 8

    out_of_range = (
        ("oneline.txt", "#line=2"),
        ("two.txt", "#line=3"),
        ("empty.txt", "#line=1"),
        ("src/app.py", "#line=9"),
    )
    for path, suffix in out_of_range:
        rc, payload = _resolve_anchor(path, suffix)
        assert rc == 1, (path, suffix, payload)
        assert payload["result"] == "anchor-unresolvable", (path, suffix, payload)
        assert payload["message"] == "line number out of range", (path, suffix, payload)

    for value in ("0", "01", "-1", "+1", "abc", "1 "):
        rc, payload = _resolve_anchor("oneline.txt", f"#line={value}")
        assert rc == 1, (value, payload)
        assert payload["result"] == "anchor-unresolvable", (value, payload)
        assert payload["message"] == "anchor value does not match kind", (value, payload)


# --------------------------------------------------------------------------- #
# C-23 — heading anchor aligned with pin-audit
# --------------------------------------------------------------------------- #

def test_heading_anchor_matches_pin_audit(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]
    pin_audit = _load_module("pin_audit_135_grammar", PIN_AUDIT)
    assert hasattr(pin_audit, "_heading_texts"), "pin-audit must expose _heading_texts"
    assert hasattr(pin_audit, "HEADING_RE"), "pin-audit must expose HEADING_RE"

    guide_text = TEXT_FILES["docs/guide.md"]
    headings = pin_audit._heading_texts(guide_text)
    assert headings == ["Guide", "Details"]
    expected_lines = []
    for number, line in enumerate(guide_text.splitlines(), 1):
        match = pin_audit.HEADING_RE.match(line)
        if match:
            expected_lines.append((match.group(2).strip(), number))
    for text, line in expected_lines:
        run = _resolve(repo, locator=f"{c1}:docs/guide.md#heading={text}")
        assert run.rc == 0, (text, run.err[:300])
        payload = _json(run)
        assert payload["result"] == "resolved"
        assert payload["anchor"] == {"kind": "heading", "value": text, "line": line}

    # Escaped '#'/'%' inside the heading text match the literal heading line.
    run = _resolve(repo, locator=f"{c1}:escaped_heading.md#heading=C%23 100%25")
    assert run.rc == 0, run.err
    payload = _json(run)
    assert payload["anchor"] == {"kind": "heading", "value": "C# 100%", "line": 1}

    # Unescaped '#' inside the anchor value is a second-anchor syntax violation.
    run = _resolve(repo, locator=f"{c1}:escaped_heading.md#heading=C# 100%")
    assert run.rc == 1
    assert _json(run)["result"] == "invalid-locator"
    assert _json(run)["message"] == "multiple anchors"

    for locator in (
        f"{c1}:docs/guide.md#heading=guide",      # case-sensitive
        f"{c1}:docs/guide.md#heading=Missing",    # 0 hits
        f"{c1}:dup_heading.md#heading=Dup",       # multiple hits
    ):
        run = _resolve(repo, locator=locator)
        assert run.rc == 1, locator
        payload = _json(run)
        assert payload["result"] == "anchor-unresolvable", (locator, payload)
        assert payload["message"] == "anchor does not match exactly once", (locator, payload)


# --------------------------------------------------------------------------- #
# C-24 — symbol anchor and binary / non-UTF-8 rule
# --------------------------------------------------------------------------- #

def test_symbol_anchor_and_binary_non_utf8(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]

    def _resolve_one(locator: str):
        run = _resolve(repo, locator=locator)
        return run.rc, _json(run)

    rc, payload = _resolve_one(f"{c1}:sym/unique.txt#symbol=uniqueThing")
    assert rc == 0, payload
    assert payload["result"] == "resolved"
    assert payload["anchor"] == {"kind": "symbol", "value": "uniqueThing", "line": 1}

    # Whole-identifier matching: a prefix/suffix adjacency is not a match;
    # comment/string text is not excluded.
    rc, payload = _resolve_one(f"{c1}:sym/prefix.txt#symbol=uniqueThing")
    assert rc == 1
    assert payload["result"] == "anchor-unresolvable"
    assert payload["message"] == "anchor does not match exactly once"

    rc, payload = _resolve_one(f"{c1}:sym/wrapped.txt#symbol=uniqueThing")
    assert rc == 0, payload
    assert payload["anchor"]["line"] == 2

    rc, payload = _resolve_one(f"{c1}:symbols.py#symbol=marker_symbol")
    assert rc == 1, payload
    assert payload["result"] == "anchor-unresolvable"
    assert payload["message"] == "anchor does not match exactly once"

    rc, payload = _resolve_one(f"{c1}:single_symbol.py#symbol=only_sym")
    assert rc == 0, payload
    assert payload["anchor"]["line"] == 1

    for value in ("1abc", "foo-bar"):
        rc, payload = _resolve_one(f"{c1}:sym/unique.txt#symbol={value}")
        assert rc == 1, (value, payload)
        assert payload["result"] == "anchor-unresolvable", (value, payload)
        assert payload["message"] == "anchor value does not match kind", (value, payload)

    # Binary (NUL) and non-UTF-8 blobs: no anchor resolves the blob id;
    # with an anchor they are anchor-unresolvable (blob is not decodable text).
    for path in ("bin/data.bin", "latin1.txt"):
        run = _resolve(repo, locator=f"{c1}:{path}")
        assert run.rc == 0, (path, run.err[:300])
        payload = _json(run)
        assert payload["result"] == "resolved"
        assert payload["anchor"] is None
        assert payload["blob"] == _git_out(repo, "rev-parse", f"{c1}:{path}")

        for suffix in ("#line=1", "#symbol=alpha", "#heading=missing"):
            rc, payload = _resolve_one(f"{c1}:{path}{suffix}")
            assert rc == 1, (path, suffix, payload)
            assert payload["result"] == "anchor-unresolvable", (path, suffix, payload)
            assert payload["message"] == "blob is not decodable text", (path, suffix, payload)


# --------------------------------------------------------------------------- #
# pin-audit compatibility (C-23 / C-11)
# --------------------------------------------------------------------------- #

def test_pin_audit_compatibility_unchanged(tmp_path):
    _require_engine()
    assert PIN_AUDIT.is_file(), f"missing subject: {PIN_AUDIT_REL}"
    assert hashlib.sha256(PIN_AUDIT.read_bytes()).hexdigest() == PIN_AUDIT_SHA256, (
        f"{PIN_AUDIT_REL} must stay byte-identical to the feature base")
    pin_audit = _load_module("pin_audit_135_compat", PIN_AUDIT)
    assert pin_audit._heading_texts("# A\n## B\nno\n") == ["A", "B"]

    # Existing path#Heading locator resolution still works without any time component.
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    (workspace / "doc.md").write_text("# Heading\ntext\n", encoding="utf-8")
    unreadable = set()
    assert pin_audit._resolve_locator(
        workspace, "doc.md#Heading", unreadable, lambda p: str(p)) is True
    assert pin_audit._resolve_locator(
        workspace, "doc.md#Missing", unreadable, lambda p: str(p)) is False

    # The path#Heading-only input is not a path-time locator (it lacks a time component).
    run = _parse("doc.md#Heading")
    assert run.rc == 1, "path#Heading alone must not parse as a path-time locator"
    payload = _json(run)
    assert payload["result"] == "invalid-locator"
    assert payload["message"] == "missing temporal/path separator ':'"


# --------------------------------------------------------------------------- #
# red-green fixture over illegal inputs
# --------------------------------------------------------------------------- #

def test_grammar_guard_red_fixture_on_illegal_inputs():
    _require_engine()

    def _expect_rejected(locator: str) -> str:
        run = _parse(locator)
        assert run.rc == 1, f"expected rejection (rc 1) for {locator!r}, got rc={run.rc}"
        payload = _json(run)
        result = payload.get("result")
        assert result in ("invalid-locator", "unsafe-path"), (locator, payload)
        assert "message" in payload and payload["message"]
        return result

    illegal = [
        f"{FULL40}:src/app.py#line=",
        f"{FULL40}:src/app.py%2f",
        f"{FULL40}:/abs/path",
        "base..head:src/app.py",
        f"{FULL40}:src/app.py#bogus=x",
    ]
    results = [_expect_rejected(locator) for locator in illegal]
    assert "invalid-locator" in results and "unsafe-path" in results

    # Mutation (red fixture): the same guard turns red on a valid canonical locator,
    # and repairing the mutated illegal input turns parse green again.
    good = f"{FULL40}:src/app.py"
    assert _parse(good).rc == 0
    with pytest.raises(AssertionError):
        _expect_rejected(good)

    bad = f"{FULL40}:src/app.py#line="
    repaired = bad + "1"
    assert _expect_rejected(bad) == "invalid-locator"
    assert _parse(repaired).rc == 0
