"""Contract guard: canonical form, zero-escaping, selectors, round-trip (Feature 137).

Covers `contracts/coordinate-grammar.contract.md` C-01…C-16 and the grammar
side of SC-002 / SC-003: canonical `file://<filepath>@<hash>` form with last-`@`
segmentation, zero-escaping literal filepath (`%25`/`%23` literal, no decode
layer), path safety rejections, time-input lexical classification and rejected
expressions, selector & legacy rejection, parse/format round-trip and format
rejections, structured unknown-key partition, file-level blob resolution,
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

SELECTOR_MESSAGE = "selector is not part of a file coordinate"
PREFIX_MESSAGE = "missing scheme prefix 'file://'"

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
# C-01 / C-02 / C-03 — canonical form and last-@ segmentation
# --------------------------------------------------------------------------- #

def test_canonical_form_and_segmentation():
    _require_engine()
    run = _parse(f"file://src/app.py@{FULL40}")
    assert run.rc == 0, f"canonical locator must parse: {run.err[:300]}"
    payload = _json(run)
    assert payload["schema_version"] == 1
    assert payload["action"] == "parse"
    assert payload["locator"] == f"file://src/app.py@{FULL40}"
    assert payload["filepath"] == "src/app.py"
    assert payload["hash"] == FULL40
    assert payload["input_category"] == "full-commit"
    assert set(payload) == {
        "schema_version", "action", "locator", "filepath", "hash", "input_category",
    }
    assert "anchor" not in payload and "content_identity" not in payload

    # Last-@ segmentation: literal '@' belongs to the filepath side.
    run = _parse(f"file://user@host/file.py@{FULL40}")
    assert run.rc == 0, run.err
    payload = _json(run)
    assert payload["filepath"] == "user@host/file.py"
    assert payload["hash"] == FULL40
    run = _parse(f"file://a@b@{FULL40}")
    assert run.rc == 0, run.err
    payload = _json(run)
    assert payload["filepath"] == "a@b"
    assert payload["hash"] == FULL40
    run = _parse(f"file://odd/at@b:c file.txt@{FULL40}")
    assert run.rc == 0, run.err
    payload = _json(run)
    assert payload["filepath"] == "odd/at@b:c file.txt"
    assert payload["hash"] == FULL40

    # '#' in the filepath is a literal file name character, not a separator.
    payload = _json(_parse(f"file://p#q@{FULL40}"))
    assert payload["filepath"] == "p#q"
    assert payload["hash"] == FULL40
    payload = _json(_parse(f"file://p#line=1@{FULL40}"))
    assert payload["filepath"] == "p#line=1"
    assert payload["hash"] == FULL40

    # Reflog braces: last-@ split yields hash '{1}', rejected by C-05; braces in
    # the filepath side stay literal.
    run = _parse(f"file://src/app.py@HEAD@{{1}}")
    assert run.rc == 1, f"reflog locator must be rejected: rc={run.rc}"
    payload = _json(run)
    assert payload["result"] == "invalid-locator", payload
    assert payload["message"] == "unsupported temporal expression", payload
    assert payload["action"] == "parse"
    payload = _json(_parse(f"file://a@{{1}}/b@{FULL40}"))
    assert payload["filepath"] == "a@{1}/b"
    assert payload["hash"] == FULL40

    # Prefix and segmentation errors: missing prefix, missing '@', empty sides.
    for locator, message in (
        ("no-prefix-here", PREFIX_MESSAGE),
        ("file://src/app.py", "missing '@' separator"),
        (f"file://@{FULL40}", "empty filepath component"),
        ("file://src/app.py@", "empty hash component"),
    ):
        run = _parse(locator)
        assert run.rc == 1, f"{locator!r} must fail with exit 1, got rc={run.rc}"
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (locator, payload)
        assert payload["message"] == message, (locator, payload.get("message"))
        assert payload["action"] == "parse"
        assert payload["locator"] == locator

    # Selector forms at the hash position: '#' or '[' triggers the selector message.
    for locator in (
        f"file://src/app.py@{FULL40}#line=3",
        f"file://src/app.py@{FULL40}[#0]",
        f"file://src/app.py@{FULL40}[0]",
    ):
        run = _parse(locator)
        assert run.rc == 1, f"{locator!r} must fail with exit 1, got rc={run.rc}"
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (locator, payload)
        assert payload["message"] == SELECTOR_MESSAGE, (locator, payload.get("message"))
        assert payload["locator"] == locator

    # Legacy '<commit>:<path>' forms are rejected with the prefix message (no compatibility).
    for locator in (
        f"{FULL40}:src/app.py",
        "HEAD:src/app.py",
        "doc.md#Heading",
    ):
        run = _parse(locator)
        assert run.rc == 1, f"legacy locator {locator!r} must fail with exit 1"
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (locator, payload)
        assert payload["message"] == PREFIX_MESSAGE, (locator, payload.get("message"))

    # parse performs no normalization and does not access a repository.
    payload = _json(_parse("file://src/app.py@HEAD"))
    assert payload["hash"] == "HEAD"
    assert payload["input_category"] == "mutable-ref"
    payload = _json(_parse(f"file://src/app.py@{FULL40.upper()}"))
    assert payload["hash"] == FULL40.upper()
    assert payload["input_category"] == "mutable-ref"
    payload = _json(_parse(f"file://src/app.py@{'0' * 40}"))
    assert payload["input_category"] == "full-commit"


# --------------------------------------------------------------------------- #
# C-03 / C-04 — zero-escaping literal characters and path safety
# --------------------------------------------------------------------------- #

def test_closed_escaping_and_literal_characters():
    _require_engine()

    # Zero-escaping: '%25' / '%23' / '%2523' are literal characters, never decoded.
    payload = _json(_parse(f"file://a%25b%23c.md@{FULL40}"))
    assert payload["filepath"] == "a%25b%23c.md"
    assert payload["hash"] == FULL40
    payload = _json(_parse(f"file://a#b%c.md@{FULL40}"))
    assert payload["filepath"] == "a#b%c.md"
    payload = _json(_parse(f"file://x%2523y@{FULL40}"))
    assert payload["filepath"] == "x%2523y"

    # There is no percent-escape syntax: every literal '%XX' sequence is accepted
    # verbatim as part of the filepath (and never triggers an escape error).
    for raw_path in ("p%", "p%2", "p%2f", "p%2F", "p%41", "p#heading=a%2fb"):
        run = _parse(f"file://{raw_path}@{FULL40}")
        assert run.rc == 0, (raw_path, run.err[:300])
        payload = _json(run)
        assert payload["filepath"] == raw_path, (raw_path, payload)
        assert payload["hash"] == FULL40

    # Literal '/', '@', ':', space, Unicode, '#', '=', '%', brackets and braces
    # round-trip unchanged with no encoding layer.
    literal_path = "odd/at@b:c file/\u76ee\u5f55 \u6587\u4ef6.txt"
    payload = _json(_parse(f"file://{literal_path}#h@{FULL40}"))
    assert payload["filepath"] == f"{literal_path}#h"
    assert payload["hash"] == FULL40

    structured = {
        "filepath": "a@b:c d/\u6587\u4ef6 #1%2.txt",
        "hash": FULL40,
    }
    run = _format(structured)
    assert run.rc == 0, run.err
    locator = _json(run)["locator"]
    assert locator == f"file://a@b:c d/\u6587\u4ef6 #1%2.txt@{FULL40}"
    assert "%25" not in locator and "%23" not in locator
    back = _json(_parse(locator))
    assert back["filepath"] == structured["filepath"]
    assert back["hash"] == structured["hash"]

    # No case folding or Unicode normalization.
    for path in ("Src/App.py", "Caf\u00e9.txt", "Cafe\u0301.txt"):
        run = _format({"filepath": path, "hash": FULL40})
        assert run.rc == 0, (path, run.err)
        roundtrip = _json(_parse(_json(run)["locator"]))
        assert roundtrip["filepath"] == path, f"path must round-trip verbatim: {path!r}"


# --------------------------------------------------------------------------- #
# C-04 — path safety rejections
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
        run = _parse(f"file://{path}@{FULL40}")
        assert run.rc == 1, f"unsafe path {path!r} must be rejected"
        payload = _json(run)
        assert payload["result"] == "unsafe-path", (path, payload)
        assert payload["message"] == message, (path, payload.get("message"))

    # Absolute path after the prefix: 'file:///abs' has filepath '/abs'.
    run = _parse(f"file:///abs/path@{FULL40}")
    assert run.rc == 1
    payload = _json(run)
    assert payload["result"] == "unsafe-path"
    assert payload["message"] == "absolute path"

    # NUL cannot travel through argv; exercise the structured decode path.
    run = _format({"filepath": "a\u0000b", "hash": FULL40})
    assert run.rc == 1, f"NUL path must be rejected: rc={run.rc}"
    payload = _json(run)
    assert payload["result"] == "unsafe-path"
    assert payload["message"] == "NUL character in path"

    # Empty components are syntax failures, not unsafe-path.
    payload = _json(_parse(f"file://@{FULL40}"))
    assert payload["result"] == "invalid-locator"
    assert payload["message"] == "empty filepath component"
    payload = _json(_parse("file://src/app.py@"))
    assert payload["result"] == "invalid-locator"
    assert payload["message"] == "empty hash component"

    # Zero-escaping equivalence: '%2e%2e' is literal data, not a '..' segment,
    # while an actual '..' segment remains unsafe-path.
    payload = _json(_parse(f"file://a/%2e%2e/b@{FULL40}"))
    assert payload["filepath"] == "a/%2e%2e/b"
    payload = _json(_parse(f"file://a/../b@{FULL40}"))
    assert payload["result"] == "unsafe-path"
    assert payload["message"] == "'..' segment"


# --------------------------------------------------------------------------- #
# C-05 / C-07 — accepted time variants and rejected expressions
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
        run = _parse(f"file://src/app.py@{token}")
        assert run.rc == 0, f"{token!r} must parse: {run.err[:300]}"
        payload = _json(run)
        assert payload["input_category"] == category, (token, payload["input_category"])
        assert payload["hash"] == token

    rejected = (
        "base..head", "HEAD~1", "HEAD^", "HEAD~2", "HEAD^2",
        "HEAD@{1}", "@{u}", "-foo", "/foo", "foo/", "a//b",
        "foo.lock", "foo bar", "foo?", "foo*", "foo\\bar",
    )
    for token in rejected:
        run = _parse(f"file://src/app.py@{token}")
        assert run.rc == 1, f"temporal token {token!r} must be rejected"
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (token, payload)
        assert payload["message"] == "unsupported temporal expression", (token, payload)

    # Hash-position '#' or '[' takes the selector message (C-05/V-03).
    for token in ("foo[0]", f"{FULL40}#line=3", f"{FULL40}[#0]"):
        run = _parse(f"file://src/app.py@{token}")
        assert run.rc == 1, f"selector token {token!r} must be rejected"
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (token, payload)
        assert payload["message"] == SELECTOR_MESSAGE, (token, payload)

    for temporal in ("abc123", FULL40.upper(), "HEAD", "main", "v1-ann", "0" * 63):
        run = _format({"filepath": "src/app.py", "hash": temporal})
        assert run.rc == 1, f"format must reject non-canonical temporal {temporal!r}"
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (temporal, payload)
        assert payload["message"] == "non-canonical temporal component", (temporal, payload)

    for temporal in (FULL40 + "#line=3", FULL40 + "[#0]"):
        run = _format({"filepath": "src/app.py", "hash": temporal})
        assert run.rc == 1, (
            f"format must reject selector temporal {temporal!r}")
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (temporal, payload)
        assert payload["message"] == SELECTOR_MESSAGE, (temporal, payload)

    for temporal in (FULL40, FULL64):
        run = _format({"filepath": "src/app.py", "hash": temporal})
        assert run.rc == 0, run.err
        assert _json(run)["locator"] == f"file://src/app.py@{temporal}"


# --------------------------------------------------------------------------- #
# C-05 / C-06 / C-08 — selector / legacy rejection and structured malformed input
# --------------------------------------------------------------------------- #

def test_anchor_syntax_invalid_locator_cases():
    _require_engine()
    # Any selector form in the hash position is invalid-locator with the selector message.
    for locator in (
        f"file://src/app.py@{FULL40}#line=3",
        f"file://src/app.py@{FULL40}#heading=Guide",
        f"file://src/app.py@{FULL40}#symbol=foo",
        f"file://src/app.py@{FULL40}[#0]",
        f"file://src/app.py@[#{FULL40}]",
        f"file://src/app.py@{FULL40}[0]",
    ):
        run = _parse(locator)
        assert run.rc == 1, locator
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (locator, payload)
        assert payload["message"] == SELECTOR_MESSAGE, (locator, payload.get("message"))

    # Legacy coordinate forms (including old anchor syntax) are rejected by the prefix rule.
    for locator in (
        f"{FULL40}:src/app.py",
        f"{FULL40}:src/app.py#line=3",
        f"{FULL40}:src/app.py#heading=Guide",
        "HEAD:src/app.py",
        "@:src/app.py",
    ):
        run = _parse(locator)
        assert run.rc == 1, locator
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (locator, payload)
        assert payload["message"] == PREFIX_MESSAGE, (locator, payload.get("message"))

    # parse accepts literal '#'/brackets in the filepath and non-canonical hash tokens
    # (no repository judgement at parse time).
    for locator, expected in (
        (f"file://p#line=1@{FULL40}", "p#line=1"),
        (f"file://p[0]@{FULL40}", "p[0]"),
        (f"file://a#b%c.md@{FULL40}", "a#b%c.md"),
        (f"file://p@HEAD", "p"),
        (f"file://p@abc123", "p"),
        (f"file://p@{FULL40.upper()}", "p"),
    ):
        run = _parse(locator)
        assert run.rc == 0, (locator, run.err[:200])
        assert _json(run)["filepath"] == expected, (locator, _json(run))

    # format rejects selector-form hashes as invalid-locator (never a removed category).
    for bad_hash in (
        FULL40 + "#line=3",
        FULL40 + "#heading=Guide",
        FULL40 + "[#0]",
        "HEAD#line=1",
    ):
        run = _format({"filepath": "src/app.py", "hash": bad_hash})
        assert run.rc == 1, (bad_hash, run.out)
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (bad_hash, payload)
        assert payload["message"] == SELECTOR_MESSAGE, (bad_hash, payload)
        assert payload["result"] not in ("anchor-unresolvable", "content-mismatch")

    # Removed dimensions are unknown structured keys: malformed structured input exit 2.
    for bad_structured in (
        {"filepath": "src/app.py", "hash": FULL40, "anchor": "line=1"},
        {"filepath": "src/app.py", "hash": FULL40, "anchor": {"kind": "line", "value": "1"}},
        {"filepath": "src/app.py", "hash": FULL40, "selector": "#line=1"},
        {"filepath": "src/app.py", "hash": FULL40, "content_identity": FULL40},
    ):
        run = _format(bad_structured)
        assert run.rc == 2, (bad_structured, run.out, run.err)
        assert run.out == "", f"malformed structured input must not emit stdout: {run.out[:200]!r}"
        assert run.err.startswith("path-time-positioning: ")
        assert "malformed structured input" in run.err
        assert "Traceback" not in run.err
    for missing_key in (
        {"filepath": "src/app.py"},
        {"hash": FULL40},
    ):
        run = _format(missing_key)
        assert run.rc == 2, (missing_key, run.out, run.err)
        assert run.out == ""
        assert "malformed structured input" in run.err
        assert "missing key" in run.err


# --------------------------------------------------------------------------- #
# C-08 / C-09 — parse/format round-trip and format rejection matrix
# --------------------------------------------------------------------------- #

def test_parse_format_roundtrip_and_format_rejections():
    _require_engine()
    values = [
        {"filepath": "src/app.py", "hash": FULL40},
        {"filepath": "odd/at@b:c file.txt", "hash": FULL40},
        {"filepath": "\u76ee\u5f55/\u6587\u4ef6.txt", "hash": FULL40},
        {"filepath": "a#b%c.txt", "hash": FULL40},
        {"filepath": "Caf\u00e9.txt", "hash": FULL40},
        {"filepath": "a@b:c d", "hash": FULL64},
        {"filepath": "a@{1}/b", "hash": FULL40},
    ]
    for value in values:
        run = _format(value)
        assert run.rc == 0, (value, run.err[:300])
        payload = _json(run)
        assert payload["action"] == "format"
        locator = payload["locator"]
        assert locator == f"file://{value['filepath']}@{value['hash']}"
        parsed = _json(_parse(locator))
        assert parsed["filepath"] == value["filepath"]
        assert parsed["hash"] == value["hash"]
        assert parsed["input_category"] == "full-commit"
        # parse(format(x)) == x
        assert {"filepath": parsed["filepath"], "hash": parsed["hash"]} == value
        # format(parse(s)) stabilizes on the canonical text.
        again = _json(_format({"filepath": parsed["filepath"], "hash": parsed["hash"]}))
        assert again["locator"] == locator

    for canonical in (
        f"file://odd/at@b:c file.txt@{FULL40}",
        f"file://a#b%c#d.md@{FULL40}",
        f"file://src/app.py@{FULL64}",
    ):
        parsed = _json(_parse(canonical))
        rendered = _json(_format({"filepath": parsed["filepath"], "hash": parsed["hash"]}))
        assert rendered["locator"] == canonical, (canonical, rendered["locator"])

    # format rejections: non-canonical temporal -> invalid-locator.
    for temporal in ("abc123", FULL40.upper(), "HEAD"):
        payload = _json(_format({"filepath": "src/app.py", "hash": temporal}))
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
        run = _format({"filepath": path, "hash": FULL40})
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
        json.dumps({"filepath": FULL40}),
        json.dumps({"hash": FULL40}),
        json.dumps({"filepath": "a", "hash": FULL40, "extra": 1}),
        json.dumps({"filepath": 123, "hash": FULL40}),
        json.dumps({"filepath": "a", "hash": 123}),
        json.dumps({"filepath": ["a"], "hash": FULL40}),
        json.dumps({"temporal": FULL40, "path": "a"}),
        json.dumps({"filepath": "a", "hash": FULL40, "content_identity": FULL40}),
        json.dumps({"filepath": "a", "hash": FULL40, "locator": f"file://a@{FULL40}"}),
        json.dumps({"filepath": "a", "hash": FULL40, "prefix": "file://"}),
    ]
    for raw in malformed:
        run = _run("--action", "format", "--structured", raw, "--format", "json")
        assert run.rc == 2, (raw, run.rc, run.out, run.err)
        assert run.out == "", f"malformed structured input must not emit stdout: {run.out[:200]!r}"
        assert run.err.startswith("path-time-positioning: "), run.err[:200]
        assert "malformed structured input" in run.err, run.err[:200]
        assert "Traceback" not in run.err


# --------------------------------------------------------------------------- #
# C-05 / C-10 / C-37 — removed dimensions and structured unknown-key partition
# --------------------------------------------------------------------------- #

def test_content_identity_text_absence_and_structured_cases(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1, blob = fixture["repo"], fixture["c1"], fixture["blob_src"]

    # The canonical parse schema carries no anchor / content_identity dimensions.
    parsed = _json(_parse(f"file://src/app.py@{c1}"))
    assert "content_identity" not in parsed and "anchor" not in parsed
    assert set(parsed) == {
        "schema_version", "action", "locator", "filepath", "hash", "input_category",
    }

    # Unknown structured keys (removed dimensions and text/prefix keys) exit 2
    # with a malformed structured-input diagnostic and no result label.
    for unknown_key, value in (
        ("content_identity", blob),
        ("anchor", {"kind": "line", "value": "1"}),
        ("selector", "#line=1"),
        ("locator", f"file://src/app.py@{c1}"),
        ("prefix", "file://"),
    ):
        structured = {"filepath": "src/app.py", "hash": c1, unknown_key: value}
        run = _resolve(repo, structured=structured)
        assert run.rc == 2, (unknown_key, run.rc, run.out, run.err)
        assert run.out == "", (
            f"exit 2 must not emit stdout: {run.out[:200]!r}")
        assert run.err.startswith("path-time-positioning: "), run.err[:200]
        assert "malformed structured input" in run.err, run.err[:200]
        assert f"unknown key '{unknown_key}'" in run.err, run.err[:300]
        assert "Traceback" not in run.err

    # Legacy structured shape ({temporal, path}) is a key-set violation too.
    run = _resolve(repo, structured={"temporal": c1, "path": "src/app.py"})
    assert run.rc == 2, (run.rc, run.out, run.err)
    assert run.out == ""
    assert "malformed structured input" in run.err

    # There is no content-identity-only exception branch: exit 2, not invalid-locator.
    run = _resolve(repo, structured={"content_identity": blob})
    assert run.rc == 2, (run.rc, run.out, run.err)
    assert run.out == ""
    assert "malformed structured input" in run.err

    # Hash lexical rules at the structured resolve face: braces / selector forms
    # are locator-level invalid-locator (exit 1).
    for bad_hash, message in (
        ("HEAD@{1}", "unsupported temporal expression"),
        ("a#b", SELECTOR_MESSAGE),
        ("a[0]", SELECTOR_MESSAGE),
    ):
        run = _resolve(repo, structured={"filepath": "src/app.py", "hash": bad_hash})
        assert run.rc == 1, (bad_hash, run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (bad_hash, payload)
        assert payload["message"] == message, (bad_hash, payload)

    # Wrong types stay schema-level malformed input (exit 2).
    run = _resolve(repo, structured={"filepath": "src/app.py", "hash": 123})
    assert run.rc == 2, (run.rc, run.out, run.err)
    assert run.out == ""
    assert "malformed structured input" in run.err

    # Matching structured value resolves the file blob; no content identity or anchor.
    run = _resolve(repo, structured={"filepath": "src/app.py", "hash": c1})
    assert run.rc == 0, run.err
    payload = _json(run)
    assert payload["result"] == "resolved"
    assert payload["blob"] == blob
    assert payload["filepath"] == "src/app.py"
    assert payload["hash"] == c1
    assert "anchor" not in payload and "content_identity" not in payload
    assert payload["workspace_observation"] == "not-applicable"

    # Priority 2 > 1 > 0: environment error outranks locator-level judgement, while
    # schema-level shape errors precede repository context.
    non_git = tmp_path / "not_a_repo"
    non_git.mkdir()
    run = _resolve(non_git, structured={"filepath": "src/app.py", "hash": c1})
    assert run.rc == 2, (run.rc, run.out, run.err)
    payload = _json(run)
    assert payload["result"] == "not-a-git-repo"

    run = _resolve(non_git, structured={"content_identity": blob})
    assert run.rc == 2, (run.rc, run.out, run.err)
    assert run.out == ""
    assert "malformed structured input" in run.err


# --------------------------------------------------------------------------- #
# C-13 — file-level resolution semantics (formerly line-anchor semantics)
# --------------------------------------------------------------------------- #

def test_line_anchor_resolution_semantics(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]

    def _resolve_one(path: str):
        run = _resolve(repo, locator=f"file://{path}@{c1}")
        return run.rc, _json(run)

    for path in ("oneline.txt", "two.txt", "src/app.py", "empty.txt"):
        rc, payload = _resolve_one(path)
        assert rc == 0, (path, payload)
        assert payload["result"] == "resolved"
        assert payload["filepath"] == path
        assert payload["hash"] == c1
        assert payload["commit"] == c1
        assert payload["input_category"] == "full-commit"
        assert payload["blob"] == _git_out(repo, "rev-parse", f"{c1}:{path}")
        assert "anchor" not in payload

    # File-internal line selectors are not part of a file coordinate.
    for suffix in ("#line=1", "#line=2", "#line=0", "#line=01", "#line=-1"):
        run = _resolve(repo, locator=f"file://oneline.txt@{c1}{suffix}")
        assert run.rc == 1, (suffix, run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (suffix, payload)
        assert payload["message"] == SELECTOR_MESSAGE, (suffix, payload)

    run = _resolve(repo, locator=f"file://missing.txt@{c1}")
    assert run.rc == 1
    payload = _json(run)
    assert payload["result"] == "path-absent"
    assert payload["message"] == "path absent from commit tree"


# --------------------------------------------------------------------------- #
# C-06 / C-23 — heading selector rejection aligned with pin-audit
# --------------------------------------------------------------------------- #

def test_heading_anchor_matches_pin_audit(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]
    pin_audit = _load_module("pin_audit_137_grammar", PIN_AUDIT)
    assert hasattr(pin_audit, "_heading_texts"), "pin-audit must expose _heading_texts"
    assert hasattr(pin_audit, "HEADING_RE"), "pin-audit must expose HEADING_RE"

    guide_text = TEXT_FILES["docs/guide.md"]
    headings = pin_audit._heading_texts(guide_text)
    assert headings == ["Guide", "Details"]

    # Heading selector forms are rejected as selector syntax, never resolved.
    for locator in (
        f"file://docs/guide.md@{c1}#heading=Guide",
        f"file://docs/guide.md@{c1}#heading=guide",
        f"file://docs/guide.md@{c1}#heading=Missing",
        f"file://dup_heading.md@{c1}#heading=Dup",
        f"file://escaped_heading.md@{c1}#heading=C%23 100%25",
        f"file://escaped_heading.md@{c1}#heading=C# 100%",
    ):
        run = _resolve(repo, locator=locator)
        assert run.rc == 1, (locator, run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (locator, payload)
        assert payload["message"] == SELECTOR_MESSAGE, (locator, payload)

    # '#' in the filepath side stays literal; the file still resolves its blob.
    run = _resolve(repo, locator=f"file://escaped_heading.md@{c1}")
    assert run.rc == 0, run.err
    payload = _json(run)
    assert payload["blob"] == _git_out(repo, "rev-parse", f"{c1}:escaped_heading.md")
    parsed = _json(_parse(f"file://docs/g#uide.md@{c1}"))
    assert parsed["filepath"] == "docs/g#uide.md"


# --------------------------------------------------------------------------- #
# C-13 — symbol selector rejection and binary / non-UTF-8 file semantics
# --------------------------------------------------------------------------- #

def test_symbol_anchor_and_binary_non_utf8(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]

    def _resolve_one(locator: str):
        run = _resolve(repo, locator=locator)
        return run.rc, _json(run)

    # Files formerly exercised via symbol anchors now resolve as file entries.
    for path in ("sym/unique.txt", "sym/prefix.txt", "sym/wrapped.txt",
                 "symbols.py", "single_symbol.py"):
        rc, payload = _resolve_one(f"file://{path}@{c1}")
        assert rc == 0, (path, payload)
        assert payload["result"] == "resolved"
        assert payload["filepath"] == path
        assert payload["blob"] == _git_out(repo, "rev-parse", f"{c1}:{path}")
        assert "anchor" not in payload

    # Symbol selector forms are rejected as selector syntax.
    for locator in (
        f"file://sym/unique.txt@{c1}#symbol=uniqueThing",
        f"file://sym/unique.txt@{c1}#symbol=1abc",
        f"file://single_symbol.py@{c1}#symbol=only_sym",
    ):
        rc, payload = _resolve_one(locator)
        assert rc == 1, (locator, payload)
        assert payload["result"] == "invalid-locator", (locator, payload)
        assert payload["message"] == SELECTOR_MESSAGE, (locator, payload)

    # Binary (NUL) and non-UTF-8 blobs resolve to their blob object id without decoding.
    for path in ("bin/data.bin", "latin1.txt"):
        run = _resolve(repo, locator=f"file://{path}@{c1}")
        assert run.rc == 0, (path, run.err[:300])
        payload = _json(run)
        assert payload["result"] == "resolved"
        assert "anchor" not in payload
        assert payload["blob"] == _git_out(repo, "rev-parse", f"{c1}:{path}")

        rc, payload = _resolve_one(f"file://{path}@{c1}#line=1")
        assert rc == 1, (path, payload)
        assert payload["result"] == "invalid-locator", (path, payload)
        assert payload["message"] == SELECTOR_MESSAGE, (path, payload)


# --------------------------------------------------------------------------- #
# pin-audit compatibility (C-06 / C-01)
# --------------------------------------------------------------------------- #

def test_pin_audit_compatibility_unchanged(tmp_path):
    _require_engine()
    assert PIN_AUDIT.is_file(), f"missing subject: {PIN_AUDIT_REL}"
    assert hashlib.sha256(PIN_AUDIT.read_bytes()).hexdigest() == PIN_AUDIT_SHA256, (
        f"{PIN_AUDIT_REL} must stay byte-identical to the feature base")
    pin_audit = _load_module("pin_audit_137_compat", PIN_AUDIT)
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

    # The path#Heading-only input is not a file space-time coordinate (it lacks the
    # 'file://' scheme prefix and a hash component); rejected per C-01/C-25.
    run = _parse("doc.md#Heading")
    assert run.rc == 1, "path#Heading alone must not parse as a file space-time coordinate"
    payload = _json(run)
    assert payload["result"] == "invalid-locator"
    assert payload["message"] == PREFIX_MESSAGE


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
        f"file://src/app.py@{FULL40}#line=3",
        f"file://src/app.py@{FULL40}#bogus=x",
        f"file:///abs/path@{FULL40}",
        f"file://src/app.py@base..head",
        f"{FULL40}:src/app.py",
        "file://src/app.py@",
    ]
    results = [_expect_rejected(locator) for locator in illegal]
    assert "invalid-locator" in results and "unsafe-path" in results

    # Mutation (red fixture): the same guard turns red on a valid canonical locator,
    # and repairing the mutated illegal input turns parse green again.
    good = f"file://src/app.py@{FULL40}"
    assert _parse(good).rc == 0
    with pytest.raises(AssertionError):
        _expect_rejected(good)

    bad = f"file://src/app.py@{FULL40}#line=3"
    assert _expect_rejected(bad) == "invalid-locator"
    assert _parse(good).rc == 0
