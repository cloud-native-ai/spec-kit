"""Contract guard: the read-only deterministic engine interface (Feature 137).

Covers `contracts/engine-interface.contract.md` C-17…C-37 and the
`coordinate-grammar` resolve/check/workspace/repository legs C-12…C-16:
single entry with four actions, CLI flags / option matrix / help / version /
unknown options, JSON and text output schemas, fixed error message templates,
closed result-label emission over all nine categories, exit codes 0/1/2 with
2 > 1 > 0 precedence, batch order / duplicates / empty input, structured input
validation and error partition, declaration-fact three-layer startup validation,
read-only zero-write offline probes, double-run determinism and environment
independence, repository discovery and environment results, fail-closed handling,
no state / explicit invocation, time normalization and object-type fixtures,
workspace observation four values, explicit-repo / nested-worktree / bare /
shallow fixtures, rename / case / Unicode / unsafe-path / not-a-file fixtures,
selector/control rejection, and a red-green fixture over the failure categories.

Every leg drives the engine as a subprocess through argv arrays against
temporary Git fixtures in ``tmp_path``; helpers assert the subject exists with
a ``missing subject:`` message so the pre-implementation red run fails cleanly.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import zlib
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
ENGINE_REL = "scripts/python/path-time-positioning.py"
ENGINE = ROOT / ENGINE_REL
MIRROR_REL = ".specify/scripts/python/path-time-positioning.py"
ENGINE_MIRROR = ROOT / MIRROR_REL
FACT_REL = "shared/declarations/facts/path-time-positioning.yaml"

FULL40 = "0123456789abcdef0123456789abcdef01234567"
FULL64 = "0123456789abcdef" * 4

SELECTOR_MESSAGE = "selector is not part of a file coordinate"
PREFIX_MESSAGE = "missing scheme prefix 'file://'"

RESULT_CATEGORIES = [
    "resolved",
    "invalid-locator",
    "unsafe-path",
    "revision-unresolvable",
    "path-absent",
    "not-a-file",
    "object-missing",
    "not-a-git-repo",
    "unreadable",
]
LOCATOR_FAILURE_CATEGORIES = {
    "invalid-locator", "unsafe-path", "revision-unresolvable", "path-absent",
    "not-a-file", "object-missing",
}
ENVIRONMENT_CATEGORIES = {"not-a-git-repo", "unreadable"}


class Run:
    def __init__(self, proc):
        self.proc = proc
        self.rc = proc.returncode
        self.raw = proc.stdout
        self.out = proc.stdout.decode("utf-8", "replace")
        self.err = proc.stderr.decode("utf-8", "replace")


def _require_engine(path: Path = None) -> Path:
    target = Path(path) if path is not None else ENGINE
    assert target.is_file(), f"missing subject: {target.relative_to(ROOT).as_posix()}"
    return target


def _run(*args, engine: Path = None, cwd=None, env=None) -> Run:
    target = _require_engine(engine)
    proc = subprocess.run(
        [sys.executable, str(target), *[str(a) for a in args]],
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


def _parse(locator: str, *extra, **kwargs) -> Run:
    return _run(
        "--action", "parse", "--locator", locator, "--format", "json",
        *extra, **kwargs)


def _format(structured: dict, *extra, **kwargs) -> Run:
    return _run(
        "--action", "format",
        "--structured", json.dumps(structured, ensure_ascii=False),
        "--format", "json",
        *extra, **kwargs)


def _resolve(repo: Path, locator: str = None, structured: dict = None,
             *extra, **kwargs) -> Run:
    args = ["--action", "resolve", "--repo", str(repo), "--format", "json"]
    if locator is not None:
        args += ["--locator", locator]
    else:
        args += ["--structured", json.dumps(structured, ensure_ascii=False)]
    args += [str(a) for a in extra]
    return _run(*args, **kwargs)


def _check(repo: Path, *locators: str, **kwargs) -> Run:
    args = ["--action", "check", "--repo", str(repo), "--format", "json"]
    for locator in locators:
        args += ["--locator", locator]
    return _run(*args, **kwargs)


def _loc(filepath: str, token: str) -> str:
    return f"file://{filepath}@{token}"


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


def _write_tree(repo: Path, files: dict) -> None:
    for rel, content in files.items():
        path = repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_bytes(content.encode("utf-8"))


def _commit_all(repo: Path, message: str) -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)
    return _git_out(repo, "rev-parse", "HEAD")


def _init_repo(repo: Path) -> Path:
    repo.mkdir(parents=True, exist_ok=True)
    _git(repo, "init", "-q")
    _git(repo, "symbolic-ref", "HEAD", "refs/heads/main")
    return repo


def _make_repo(tmp_path: Path, name: str = "repo"):
    sub_src = _init_repo(tmp_path / f"{name}-subsrc")
    _write_tree(sub_src, {"s.txt": "sub\n"})
    sub_sha = _commit_all(sub_src, "sub initial")

    repo = _init_repo(tmp_path / name)
    _write_tree(repo, {
        "src/app.py": "hello\nworld\n",
        "src/lib.py": "def unique_helper():\n    return 1\n",
        "docs/guide.md": "# Guide\nintro\n\n## Details\nbody\n",
        "old/name.txt": "rename me\n",
        "Case/File.txt": "case\n",
        "caf\u00e9.txt": "accent\n",
        "sub/child.txt": "child\n",
        "empty.txt": "",
        "\u76ee\u5f55/\u6587\u4ef6.txt": "unicode\n",
        "dir with space/a@b:c.txt": "special\n",
        "bin/data.bin": b"\x00\x01binary",
        "flaky.txt": "flaky\n",
    })
    os.symlink("src/app.py", str(repo / "link"))
    _git(repo, "add", "-A")
    _git(repo, "update-index", "--add", "--cacheinfo", f"160000,{sub_sha},submod")
    _git(repo, "commit", "-q", "-m", "initial")
    c1 = _git_out(repo, "rev-parse", "HEAD")
    _git(repo, "tag", "v1-light")
    _git(repo, "tag", "-a", "v1-ann", "-m", "annotated tag")
    _git(repo, "branch", "other")
    blob = _git_out(repo, "rev-parse", "HEAD:src/app.py")
    _git(repo, "tag", "-a", "blob-ann", blob, "-m", "annotated blob tag")

    (repo / "src/app.py").write_bytes(b"hello\nworld\nmore\n")
    (repo / "new").mkdir()
    _git(repo, "mv", "old/name.txt", "new/name.txt")
    (repo / "added.txt").write_bytes(b"new\n")
    _git(repo, "add", "-A")
    _git(repo, "update-index", "--add", "--cacheinfo", f"160000,{sub_sha},submod")
    _git(repo, "commit", "-q", "-m", "second")
    c2 = _git_out(repo, "rev-parse", "HEAD")
    return {
        "repo": repo, "c1": c1, "c2": c2, "sub_sha": sub_sha,
        "blob_src": blob, "parent": tmp_path,
    }


def _simple_repo(tmp_path: Path, name: str, content: str = "hello\n"):
    repo = _init_repo(tmp_path / name)
    _write_tree(repo, {"src/app.py": content})
    commit = _commit_all(repo, "initial")
    blob = _git_out(repo, "rev-parse", "HEAD:src/app.py")
    return {"repo": repo, "commit": commit, "blob": blob}


def _make_missing_blob_repo(tmp_path: Path):
    fixture = _simple_repo(tmp_path, "missing_blob", "flake\n")
    blob = fixture["blob"]
    loose = fixture["repo"] / ".git" / "objects" / blob[:2] / blob[2:]
    assert loose.is_file(), f"fixture expected a loose blob object at {loose}"
    loose.unlink()
    return fixture


def _make_ambiguous_repo(tmp_path: Path):
    fixture = _simple_repo(tmp_path, "ambiguous", "amb\n")
    repo = fixture["repo"]
    tree = _git_out(repo, "rev-parse", "HEAD^{tree}")
    previous = _git_out(repo, "rev-parse", "HEAD")
    objects = repo / ".git" / "objects"
    seen = {}
    prefix = None
    for index in range(4000):
        stamp = 1700000000 + index
        body = (
            f"tree {tree}\nparent {previous}\n"
            f"author Fixture <fixture@example.com> {stamp} +0000\n"
            f"committer Fixture <fixture@example.com> {stamp} +0000\n\n"
            f"c{index}\n"
        ).encode("utf-8")
        raw = b"commit %d\0" % len(body) + body
        sha = hashlib.sha1(raw).hexdigest()
        bucket = objects / sha[:2]
        bucket.mkdir(exist_ok=True)
        (bucket / sha[2:]).write_bytes(zlib.compress(raw))
        candidate = sha[:4]
        if candidate in seen:
            prefix = candidate
            break
        seen[candidate] = sha
        previous = sha
    assert prefix is not None, "failed to build an abbreviated-commit collision"
    return {"repo": repo, "prefix": prefix, "commit": fixture["commit"]}


def _engine_repo_copy(tmp_path: Path, name: str = "eng", include_fact: bool = True):
    """Copy the engine + sibling helpers (+ declaration layer) into a tmp repo."""
    assert ENGINE.is_file(), f"missing subject: {ENGINE_REL}"
    repo = tmp_path / name
    scripts = repo / "scripts" / "python"
    scripts.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ENGINE, scripts / "path-time-positioning.py")
    for helper in ("declaration_reader.py", "script_interface_cli.py"):
        source = ROOT / "scripts" / "python" / helper
        assert source.is_file(), f"missing subject: scripts/python/{helper}"
        shutil.copy2(source, scripts / helper)
    shutil.copy2(ROOT / "pyproject.toml", repo / "pyproject.toml")
    if include_fact:
        shutil.copytree(ROOT / "shared" / "declarations", repo / "shared" / "declarations")
    return repo, scripts / "path-time-positioning.py"


def _tree_state(root: Path):
    entries = []
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root).as_posix()
        if path.is_symlink():
            entries.append((rel, "symlink", str(path.readlink())))
        elif path.is_dir():
            entries.append((rel, "dir", ""))
        elif path.is_file():
            entries.append((rel, "file", hashlib.sha256(path.read_bytes()).hexdigest()))
    return entries


def _load_module(name: str, path: Path):
    assert path.is_file(), f"missing subject: {path.relative_to(ROOT).as_posix()}"
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None, f"unable to load {path}"
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# --------------------------------------------------------------------------- #
# C-17 — single engine entry and closed actions
# --------------------------------------------------------------------------- #

def test_single_entry_four_actions(tmp_path):
    _require_engine()
    assert ENGINE_MIRROR.is_file(), f"missing subject: {MIRROR_REL}"
    assert ENGINE_MIRROR.read_bytes() == ENGINE.read_bytes(), (
        f"{MIRROR_REL} must be a byte-identical mirror of {ENGINE_REL}")
    engines = [p.name for p in sorted(ENGINE.parent.glob("*path*time*.py"))]
    assert engines == ["path-time-positioning.py"], (
        f"there must be exactly one engine entry file, found {engines}")

    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]

    parse_run = _parse(_loc("src/app.py", c1))
    assert parse_run.rc == 0, parse_run.err[:300]
    format_run = _format({"filepath": "src/app.py", "hash": c1})
    assert format_run.rc == 0, format_run.err[:300]
    resolve_run = _resolve(repo, locator=_loc("src/app.py", c1))
    assert resolve_run.rc == 0, resolve_run.err[:300]
    assert _json(resolve_run)["result"] == "resolved"
    check_run = _check(repo, _loc("src/app.py", c1))
    assert check_run.rc == 0, check_run.err[:300]
    assert _json(check_run)["summary"] == {"total": 1, "resolved": 1, "failed": 0}

    # No fifth action and no subcommand form.
    run = _run("--action", "delete", "--locator", _loc("src/app.py", c1))
    assert run.rc == 2, (run.rc, run.out, run.err)
    assert run.out == ""
    assert run.err.startswith("path-time-positioning: ")
    run = _run("parse", "--locator", _loc("src/app.py", c1))
    assert run.rc == 2, (run.rc, run.out, run.err)
    assert run.out == ""


# --------------------------------------------------------------------------- #
# C-18 / C-19 / C-33 — CLI flags, option matrix, help / version / unknown option
# --------------------------------------------------------------------------- #

def test_cli_flags_option_matrix_help_version_unknown_option(tmp_path):
    help_repo, help_engine = _engine_repo_copy(tmp_path, "helpeng", include_fact=False)

    before = _tree_state(help_repo)
    for flag in ("--help", "-h"):
        run = _run(flag, engine=help_engine)
        assert run.rc == 0, (flag, run.rc, run.err)
        text = run.out.lower()
        for label in ("usage", "options", "side-effects", "exit-codes"):
            assert label in text, f"{flag} help misses label {label!r}:\n{run.out[:800]}"
        for option in ("--action", "--locator", "--structured", "--repo", "--format"):
            assert option in run.out, f"{flag} help misses option {option}"
        for action in ("parse", "format", "resolve", "check"):
            assert action in run.out, f"{flag} help misses action {action}"
        for forbidden in ("--anchor", "--selector", "--content-identity", "--content_identity"):
            assert forbidden not in run.out, (
                f"{flag} help must not expose removed dimension flag {forbidden!r}")
    assert _tree_state(help_repo) == before, "--help/-h must write nothing"

    run = _run("--version", engine=help_engine)
    assert run.rc == 0, (run.rc, run.err)
    lines = [line for line in run.out.splitlines() if line.strip()]
    assert len(lines) == 1, f"--version must print one line: {run.out!r}"
    parts = lines[0].split()
    assert len(parts) == 2 and "path-time-positioning" in parts[0], lines[0]
    assert parts[1] == "0.0.22", f"version must come from pyproject.toml: {lines[0]!r}"
    assert _tree_state(help_repo) == before, "--version must write nothing"

    # Undeclared options are refused before any fact or input read.
    for argv, token in (
        (("--bogus",), "--bogus"),
        (("--action", "parse", "--locator", _loc("src/app.py", FULL40), "--bogus"), "--bogus"),
        (("--action", "parse", "--locator", _loc("src/app.py", FULL40), "--", "--bogus"), "--bogus"),
    ):
        run = _run(*argv, engine=help_engine)
        assert run.rc == 2, (argv, run.rc, run.out, run.err)
        assert run.out == "", f"usage error must not emit stdout: {run.out[:200]!r}"
        assert run.err.startswith("path-time-positioning: "), run.err[:200]
        assert f"unrecognized option: {token}" in run.err, run.err[:300]
        assert "declaration fact" not in run.err

    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]
    locator = _loc("src/app.py", c1)
    structured = json.dumps({"filepath": "src/app.py", "hash": c1})
    matrix = (
        (("--action", "parse"), "missing"),
        (("--action", "parse", "--locator", locator, "--locator", locator), None),
        (("--action", "parse", "--structured", structured), None),
        (("--action", "parse", "--locator", locator, "--repo", str(repo)), None),
        (("--action", "format"), "missing"),
        (("--action", "format", "--structured", structured, "--structured", structured), None),
        (("--action", "format", "--structured", structured, "--locator", locator), None),
        (("--action", "format", "--structured", structured, "--repo", str(repo)), None),
        (("--action", "resolve", "--locator", locator), "--repo"),
        (("--action", "resolve", "--repo", str(repo)), None),
        (("--action", "resolve", "--repo", str(repo), "--locator", locator,
          "--structured", structured), None),
        (("--action", "resolve", "--repo", str(repo), "--locator", locator,
          "--locator", locator), None),
        (("--action", "resolve", "--repo", str(repo), "--structured", structured,
          "--structured", structured), None),
        (("--action", "check", "--locator", locator), "--repo"),
        (("--action", "check", "--repo", str(repo)), "check requires at least one --locator"),
        (("--action", "check", "--repo", str(repo), "--locator", locator,
          "--structured", structured), None),
        ((), None),
        (("--action", "parse", "--locator", locator, "--format", "xml"), None),
        (("--action", "parse", "--locator", locator, "--anchor", "line=1"), None),
    )
    for argv, needle in matrix:
        run = _run(*argv)
        assert run.rc == 2, (argv, run.rc, run.out, run.err)
        assert run.out == "", (argv, run.out[:200])
        assert run.err.startswith("path-time-positioning: "), (argv, run.err[:200])
        if needle and needle != "missing":
            assert needle in run.err, (argv, needle, run.err[:300])
        if needle == "missing":
            assert "missing required option" in run.err, (argv, run.err[:300])

    # Flags may arrive in any order.
    run = _run("--format", "json", "--locator", locator, "--action", "parse")
    assert run.rc == 0, run.err[:300]
    assert _json(run)["locator"] == locator


# --------------------------------------------------------------------------- #
# C-21 / C-22 / C-23 / C-24 — JSON and text output schemas
# --------------------------------------------------------------------------- #

def test_json_and_text_output_schemas(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]
    locator = _loc("src/app.py", c1)

    parse_payload = _json(_parse(locator))
    assert list(parse_payload) == [
        "schema_version", "action", "locator", "filepath", "hash", "input_category",
    ]
    assert parse_payload["schema_version"] == 1
    assert parse_payload["action"] == "parse"
    assert parse_payload["filepath"] == "src/app.py"
    assert parse_payload["hash"] == c1

    # ensure_ascii=False: non-ASCII path stays literal in the JSON line.
    unicode_locator = _loc("\u76ee\u5f55/\u6587\u4ef6.txt", c1)
    run = _parse(unicode_locator)
    assert run.rc == 0, run.err[:300]
    assert "\u76ee\u5f55/\u6587\u4ef6.txt" in run.out
    assert "\\u76ee" not in run.out
    assert len(run.out.strip().splitlines()) == 1

    parse_fail = _json(_parse(f"{locator}#line="))
    assert list(parse_fail) == ["schema_version", "action", "locator", "result", "message"]
    assert parse_fail["result"] == "invalid-locator"

    format_payload = _json(_format({"filepath": "src/app.py", "hash": c1}))
    assert list(format_payload) == ["schema_version", "action", "locator"]
    assert format_payload["action"] == "format"
    assert format_payload["locator"] == locator
    format_fail = _json(_format({"filepath": "src/app.py", "hash": "HEAD"}))
    assert list(format_fail) == ["schema_version", "action", "result", "message"]
    assert "locator" not in format_fail

    resolve_payload = _json(_resolve(repo, locator=locator))
    assert list(resolve_payload) == [
        "schema_version", "action", "result", "input_form", "locator",
        "filepath", "hash", "commit", "blob", "workspace_observation",
        "input_category",
    ]
    assert resolve_payload["input_form"] == "text"
    assert resolve_payload["result"] == "resolved"
    assert resolve_payload["filepath"] == "src/app.py"
    assert resolve_payload["hash"] == c1
    assert resolve_payload["blob"] == fixture["blob_src"]
    assert "anchor" not in resolve_payload and "content_identity" not in resolve_payload

    structured = {"filepath": "src/app.py", "hash": c1}
    resolve_structured = _json(_resolve(repo, structured=structured))
    assert list(resolve_structured) == [
        "schema_version", "action", "result", "input_form",
        "filepath", "hash", "commit", "blob", "workspace_observation",
        "input_category",
    ]
    assert resolve_structured["input_form"] == "structured"

    resolve_text_fail = _json(_resolve(repo, locator=_loc("missing.py", c1)))
    assert list(resolve_text_fail) == [
        "schema_version", "action", "result", "input_form", "locator", "message",
    ]
    resolve_structured_fail = _json(
        _resolve(repo, structured={"filepath": "missing.py", "hash": c1}))
    assert list(resolve_structured_fail) == [
        "schema_version", "action", "result", "input_form", "message",
    ]

    non_git = tmp_path / "no_repo"
    non_git.mkdir()
    env_fail = _json(_resolve(non_git, locator=locator))
    assert list(env_fail) == ["schema_version", "action", "result", "message"]
    assert env_fail["result"] == "not-a-git-repo"

    check_payload = _json(_check(repo, locator, _loc("missing.py", c1)))
    assert list(check_payload) == ["schema_version", "action", "results", "summary"]
    assert list(check_payload["summary"]) == ["total", "resolved", "failed"]
    assert check_payload["summary"] == {"total": 2, "resolved": 1, "failed": 1}
    assert list(check_payload["results"][0]) == [
        "index", "locator", "result", "input_category",
        "filepath", "hash", "commit", "blob", "workspace_observation",
    ]
    assert list(check_payload["results"][1]) == [
        "index", "locator", "result", "message",
    ]
    assert check_payload["results"][0]["result"] == "resolved"
    assert check_payload["results"][1]["result"] == "path-absent"

    check_env_fail = _json(_check(non_git, locator))
    assert list(check_env_fail) == ["schema_version", "action", "result", "message"]
    assert check_env_fail["result"] == "not-a-git-repo"

    # Text outputs: fixed-order lines matching the JSON findings.
    run = _run("--action", "parse", "--locator", locator)
    assert run.rc == 0, run.err[:300]
    assert run.out.strip() == (
        f"parse: filepath=src/app.py hash={c1} input_category=full-commit")

    run = _run("--action", "format", "--structured",
               json.dumps({"filepath": "src/app.py", "hash": c1}))
    assert run.rc == 0, run.err[:300]
    assert run.out.strip() == f"format: {locator}"

    run = _run("--action", "resolve", "--repo", str(repo), "--locator", locator)
    assert run.rc == 0, run.err[:300]
    assert run.out.strip() == (
        f"resolve: resolved commit={c1} input_category=full-commit "
        f"filepath=src/app.py hash={c1} blob={fixture['blob_src']} "
        f"workspace_observation=not-applicable")

    run = _run("--action", "resolve", "--repo", str(repo),
               "--locator", _loc("missing.py", c1))
    assert run.rc == 1
    assert run.out.strip() == "resolve: path-absent: path absent from commit tree"

    run = _run("--action", "check", "--repo", str(repo),
               "--locator", locator, "--locator", _loc("missing.py", c1))
    assert run.rc == 1
    check_lines = [line for line in run.out.splitlines() if line.strip()]
    assert len(check_lines) == 3, check_lines
    assert check_lines[0] == (
        f"check[0]: resolved commit={c1} input_category=full-commit "
        f"filepath=src/app.py hash={c1} blob={fixture['blob_src']} "
        f"workspace_observation=not-applicable")
    assert check_lines[1] == "check[1]: path-absent: path absent from commit tree"
    assert check_lines[2] == "check summary: total=2 resolved=1 failed=1"


# --------------------------------------------------------------------------- #
# C-25 — error message templates and stderr diagnostics
# --------------------------------------------------------------------------- #

def test_error_message_templates(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1, blob_id = fixture["repo"], fixture["c1"], fixture["blob_src"]
    non_git = tmp_path / "non_git"
    non_git.mkdir()

    def _expect(run: Run, rc_expected: int, result: str, message: str) -> None:
        assert run.rc == rc_expected, (result, run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] == result, payload
        assert payload["message"] == message, (result, payload.get("message"))

    invalid_templates = (
        (_parse("no-prefix"), PREFIX_MESSAGE),
        (_parse(f"{c1}:src/app.py"), PREFIX_MESSAGE),
        (_parse("file://src/app.py"), "missing '@' separator"),
        (_parse(f"file://@{c1}"), "empty filepath component"),
        (_parse("file://src/app.py@"), "empty hash component"),
        (_parse(f"file://src/app.py@{c1}#line=1"), SELECTOR_MESSAGE),
        (_parse(f"file://src/app.py@{c1}[#0]"), SELECTOR_MESSAGE),
        (_parse("file://src/app.py@base..head"), "unsupported temporal expression"),
        (_parse("file://src/app.py@HEAD@{1}"), "unsupported temporal expression"),
        (_format({"filepath": "src/app.py", "hash": "HEAD"}),
         "non-canonical temporal component"),
    )
    for run, message in invalid_templates:
        _expect(run, 1, "invalid-locator", message)

    unsafe_templates = (
        (f"file:///abs/path@{c1}", "absolute path"),
        (f"file://./a@{c1}", "leading './'"),
        (f"file://a/./b@{c1}", "'.' segment"),
        (f"file://a/../b@{c1}", "'..' segment"),
        (f"file://a//b@{c1}", "empty path segment"),
        (f"file://a/@{c1}", "trailing slash"),
        (f"file://a\\b@{c1}", "backslash in path"),
        (f"file://a\x01b@{c1}", "control character in path"),
    )
    for locator, message in unsafe_templates:
        _expect(_parse(locator), 1, "unsafe-path", message)
    _expect(_format({"filepath": "a\u0000b", "hash": FULL40}), 1, "unsafe-path",
            "NUL character in path")

    _expect(_resolve(repo, locator=_loc("src/app.py", "a" * 64)), 1,
            "revision-unresolvable", "commit id length does not match repository object format")
    ambiguous = _make_ambiguous_repo(tmp_path)
    _expect(_resolve(ambiguous["repo"], locator=_loc("src/app.py", ambiguous["prefix"])), 1,
            "revision-unresolvable", "ambiguous abbreviated commit")
    _expect(_resolve(repo, locator=_loc("src/app.py", "no-such-ref")), 1,
            "revision-unresolvable", "revision does not resolve to a commit")
    _expect(_resolve(repo, locator=_loc("src/app.py", blob_id)), 1,
            "revision-unresolvable", "revision does not resolve to a commit")
    _expect(_resolve(repo, locator=_loc("src/app.py", "blob-ann")), 1,
            "revision-unresolvable", "annotated tag does not peel to a commit")

    _expect(_resolve(repo, locator=_loc("missing.py", c1)), 1,
            "path-absent", "path absent from commit tree")
    for path in ("sub", "link", "submod"):
        _expect(_resolve(repo, locator=_loc(path, c1)), 1,
                "not-a-file", "path is not a regular file blob")

    # Removed anchor/content-identity branches: selector forms and unknown keys.
    line_selector = _resolve(repo, locator=f"file://src/app.py@{c1}#line=99")
    _expect(line_selector, 1, "invalid-locator", SELECTOR_MESSAGE)
    assert "anchor-unresolvable" not in line_selector.out
    run = _resolve(repo, structured={
        "filepath": "src/app.py", "hash": c1, "content_identity": blob_id})
    assert run.rc == 2, (run.rc, run.out, run.err)
    assert run.out == ""
    assert "malformed structured input" in run.err
    assert "content-mismatch" not in run.out + run.err

    missing = _make_missing_blob_repo(tmp_path)
    _expect(_resolve(missing["repo"], locator=_loc("src/app.py", missing["commit"])), 1,
            "object-missing", "required git object missing")

    _expect(_resolve(non_git, locator=_loc("src/app.py", c1)), 2,
            "not-a-git-repo", "repository path is not a git repository")

    unread_repo = _init_repo(tmp_path / "unreadable")
    _write_tree(unread_repo, {"src/app.py": "u\n"})
    unread_commit = _commit_all(unread_repo, "initial")
    os.chmod(unread_repo, 0)
    try:
        _expect(_resolve(unread_repo, locator=_loc("src/app.py", unread_commit)), 2,
                "unreadable", "repository or object is unreadable")
    finally:
        os.chmod(unread_repo, 0o755)

    # Exit-2 stderr diagnostics: uniform prefix and fixed templates.
    eng_repo, eng_engine = _engine_repo_copy(tmp_path, "diag_eng")
    diagnostics = (
        (_run("--bogus", engine=eng_engine), "unrecognized option: --bogus"),
        (_run("--action", "resolve", "--locator", _loc("src/app.py", c1)),
         "missing required option"),
        (_run("--action", "check", "--repo", str(repo)),
         "check requires at least one --locator"),
        (_run("--action", "format", "--structured", json.dumps({"filepath": c1})),
         "malformed structured input"),
        (_run("--action", "resolve", "--repo", str(repo), "--structured",
              json.dumps({"filepath": "src/app.py", "hash": c1,
                          "content_identity": "z" * 40})),
         "unknown key 'content_identity'"),
    )
    for run, needle in diagnostics:
        assert run.rc == 2, (needle, run.rc, run.out, run.err)
        assert run.out == "", (needle, run.out[:200])
        assert run.err.startswith("path-time-positioning: "), (needle, run.err[:200])
        assert needle in run.err, (needle, run.err[:300])

    fact = eng_repo / "shared/declarations/facts/path-time-positioning.yaml"
    assert fact.is_file(), f"missing subject: {FACT_REL}"
    saved = fact.read_bytes()
    fact.write_bytes(b'fact: "unclosed\n')
    try:
        run = _run("--action", "parse", "--locator", _loc("src/app.py", FULL40),
                   engine=eng_engine)
        assert run.rc == 2, (run.rc, run.out, run.err)
        assert run.out == ""
        assert run.err.startswith("path-time-positioning: ")
        assert "declaration fact 'path-time-positioning' is unusable:" in run.err
    finally:
        fact.write_bytes(saved)


# --------------------------------------------------------------------------- #
# C-26 — closed result-label emission over nine categories
# --------------------------------------------------------------------------- #

def test_closed_result_label_emission_nine_categories(tmp_path):
    _require_engine()
    fact_path = ROOT / FACT_REL
    assert fact_path.is_file(), f"missing subject: {FACT_REL}"
    reader = _load_module("declaration_reader_137_engine", ROOT / "scripts/python/declaration_reader.py")
    fact = reader.load_fact(ROOT, "path-time-positioning")
    statement = fact["body"]["statement"]
    assert statement["result_categories"] == RESULT_CATEGORIES
    closed = set(RESULT_CATEGORIES)
    assert "anchor-unresolvable" not in closed and "content-mismatch" not in closed

    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]
    missing = _make_missing_blob_repo(tmp_path)
    non_git = tmp_path / "non_git_labels"
    non_git.mkdir()
    unread = _init_repo(tmp_path / "unreadable_labels")
    _write_tree(unread, {"src/app.py": "u\n"})
    unread_commit = _commit_all(unread, "initial")

    cases = (
        (_resolve(repo, locator=_loc("src/app.py", c1)), 0, ["resolved"]),
        (_parse("no-prefix"), 1, ["invalid-locator"]),
        (_parse(f"file:///abs/path@{c1}"), 1, ["unsafe-path"]),
        (_resolve(repo, locator=_loc("src/app.py", "no-such-ref")), 1, ["revision-unresolvable"]),
        (_resolve(repo, locator=_loc("missing.py", c1)), 1, ["path-absent"]),
        (_resolve(repo, locator=_loc("sub", c1)), 1, ["not-a-file"]),
        (_resolve(missing["repo"],
                  locator=_loc("src/app.py", missing["commit"])), 1, ["object-missing"]),
        (_resolve(non_git, locator=_loc("src/app.py", c1)), 2, ["not-a-git-repo"]),
    )
    emitted = set()
    for run, expected_rc, labels in cases:
        assert run.rc == expected_rc, (labels, run.rc, run.out, run.err)
        payload = _json(run)
        result = payload.get("result")
        assert result in closed, f"undeclared result label emitted: {result!r}"
        assert result == labels[0], (payload,)
        emitted.add(result)
        if expected_rc == 0:
            assert result == "resolved"

    os.chmod(unread, 0)
    try:
        run = _resolve(unread, locator=_loc("src/app.py", unread_commit))
        assert run.rc == 2
        payload = _json(run)
        assert payload["result"] in closed
        assert payload["result"] == "unreadable"
        emitted.add(payload["result"])
    finally:
        os.chmod(unread, 0o755)

    assert emitted == closed, f"all nine categories must be exercised: missing {closed - emitted}"

    # parse/format success emit no result field; their failures stay in two labels.
    for run in (_parse(_loc("src/app.py", c1)),
                _format({"filepath": "src/app.py", "hash": c1})):
        payload = _json(run)
        assert "result" not in payload, payload
    for run in (_parse("no-prefix"), _format({"filepath": "src/app.py", "hash": "HEAD"})):
        payload = _json(run)
        assert payload["result"] in {"invalid-locator", "unsafe-path"}

    # Exit-2 usage/input errors emit no result label (stdout empty).
    run = _run("--bogus")
    assert run.rc == 2 and run.out == ""
    assert "resolved" not in run.out

    # A non-resolved category never rides an exit-0 envelope.
    for run in (_parse(_loc("src/app.py", c1)), _resolve(repo, locator=_loc("src/app.py", c1))):
        payload = _json(run)
        if payload.get("result") == "resolved":
            assert run.rc == 0
        else:
            assert run.rc == 0 and "result" not in payload


# --------------------------------------------------------------------------- #
# C-27 / C-28 — exit codes 0/1/2 and priority 2 > 1 > 0
# --------------------------------------------------------------------------- #

def test_exit_codes_and_priority(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]
    missing = _make_missing_blob_repo(tmp_path)
    non_git = tmp_path / "non_git_exit"
    non_git.mkdir()
    locator = _loc("src/app.py", c1)

    # 0: every requested operation succeeds.
    assert _parse(locator).rc == 0
    assert _format({"filepath": "src/app.py", "hash": c1}).rc == 0
    assert _resolve(repo, locator=locator).rc == 0
    assert _check(repo, locator).rc == 0

    # 1: at least one locator-level failure (all six categories).
    locator_failures = (
        _parse("no-prefix"),
        _parse(f"file:///abs/path@{c1}"),
        _resolve(repo, locator=_loc("src/app.py", "no-such-ref")),
        _resolve(repo, locator=_loc("missing.py", c1)),
        _resolve(repo, locator=_loc("sub", c1)),
        _resolve(missing["repo"], locator=_loc("src/app.py", missing["commit"])),
    )
    for run in locator_failures:
        assert run.rc == 1, (run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] in LOCATOR_FAILURE_CATEGORIES, payload

    # 2: usage/input/environment errors.
    exit_two = (
        _run("--bogus"),
        _run("--action", "resolve", "--locator", locator),
        _run("--action", "format", "--structured", "{not json"),
        _run("--action", "resolve", "--repo", str(repo), "--structured",
             json.dumps({"filepath": "src/app.py", "hash": c1,
                         "content_identity": "z" * 40})),
        _run("--action", "check", "--repo", str(repo)),
        _resolve(non_git, locator=locator),
    )
    for run in exit_two:
        assert run.rc == 2, (run.rc, run.out, run.err)

    # 1 > 0: one success plus one failure in a check batch.
    run = _check(repo, locator, _loc("missing.py", c1))
    assert run.rc == 1
    payload = _json(run)
    assert payload["summary"] == {"total": 2, "resolved": 1, "failed": 1}

    # 2 > 1: an environment/usage error outranks locator failures.
    run = _check(non_git, _loc("missing.py", c1), "no-prefix")
    assert run.rc == 2
    payload = _json(run)
    assert payload["result"] == "not-a-git-repo"
    assert "results" not in payload
    assert "resolved" not in run.out

    run = _run("--action", "check", "--locator", "no-prefix")
    assert run.rc == 2
    assert run.out == ""

    # 2 > 1 > 0 priority: environment envelope outranks locator judgement; a
    # structured shape error stays exit 2 stderr-only even on a non-git repo.
    run = _resolve(non_git, structured={"filepath": "src/app.py", "hash": c1})
    assert run.rc == 2
    assert _json(run)["result"] == "not-a-git-repo"
    run = _resolve(non_git, structured={"content_identity": c1})
    assert run.rc == 2
    assert run.out == ""
    assert "malformed structured input" in run.err

    # Empty input set exits 2 and emits no resolved.
    run = _run("--action", "check", "--repo", str(repo))
    assert run.rc == 2
    assert run.out == ""
    assert "resolved" not in run.out
    assert "check requires at least one --locator" in run.err


# --------------------------------------------------------------------------- #
# C-29 — batch ordering, duplicates, empty input
# --------------------------------------------------------------------------- #

def test_batch_ordering_duplicates_and_empty_input(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1, c2 = fixture["repo"], fixture["c1"], fixture["c2"]

    locators = [
        _loc("src/app.py", c1),
        _loc("src/app.py", c1),
        _loc("missing.py", c1),
        _loc("src/app.py", c2),
    ]
    run = _check(repo, *locators)
    assert run.rc == 1, (run.rc, run.err[:300])
    payload = _json(run)
    results = payload["results"]
    assert len(results) == 4
    assert [item["index"] for item in results] == [0, 1, 2, 3]
    assert [item["locator"] for item in results] == locators
    assert results[0]["result"] == "resolved"
    assert results[1]["result"] == "resolved"
    for key in ("commit", "input_category", "filepath", "hash", "blob", "workspace_observation"):
        assert results[0][key] == results[1][key], f"duplicate results differ on {key}"
    assert results[2]["result"] == "path-absent"
    assert results[3]["result"] == "resolved"
    assert results[3]["commit"] == c2
    assert payload["summary"] == {"total": 4, "resolved": 3, "failed": 1}

    # Duplicates are never deduped.
    run = _check(repo, _loc("src/app.py", c1), _loc("src/app.py", c1))
    assert run.rc == 0
    payload = _json(run)
    assert payload["summary"] == {"total": 2, "resolved": 2, "failed": 0}
    assert [item["index"] for item in payload["results"]] == [0, 1]

    # Failure-only batch keeps input order and summary counts.
    run = _check(repo, _loc("missing.py", c1), "no-prefix", _loc("sub", c1))
    assert run.rc == 1
    payload = _json(run)
    assert [item["index"] for item in payload["results"]] == [0, 1, 2]
    assert [item["result"] for item in payload["results"]] == [
        "path-absent", "invalid-locator", "not-a-file"]
    assert payload["summary"] == {"total": 3, "resolved": 0, "failed": 3}

    # Empty input set exits 2, reports no resolved, emits no stdout.
    for argv in (
        ("--action", "check", "--repo", str(repo)),
        ("--action", "check", "--repo", str(repo), "--format", "json"),
    ):
        run = _run(*argv)
        assert run.rc == 2, (argv, run.rc)
        assert run.out == "", f"empty input must emit no stdout: {run.out[:200]!r}"
        assert "resolved" not in run.out
        assert run.err.startswith("path-time-positioning: ")
        assert "check requires at least one --locator" in run.err


# --------------------------------------------------------------------------- #
# C-10 / C-11 / C-20 — structured input validation and error partition
# --------------------------------------------------------------------------- #

def test_structured_input_validation_and_error_partition(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1, blob = fixture["repo"], fixture["c1"], fixture["blob_src"]
    non_git = tmp_path / "non_git_structured"
    non_git.mkdir()

    malformed_format = [
        "{not json", "[]", "null", "42", "{}",
        json.dumps({"filepath": c1}),
        json.dumps({"hash": "src/app.py"}),
        json.dumps({"filepath": "a", "hash": c1, "extra": 1}),
        json.dumps({"filepath": 123, "hash": c1}),
        json.dumps({"filepath": None, "hash": c1}),
        json.dumps({"filepath": ["a"], "hash": c1}),
        json.dumps({"filepath": "a", "hash": 123}),
        json.dumps({"filepath": "a", "hash": c1, "anchor": "line=1"}),
        json.dumps({"filepath": "a", "hash": c1, "anchor": {"kind": "line"}}),
        json.dumps({"filepath": "a", "hash": c1, "content_identity": blob}),
        json.dumps({"filepath": "a", "hash": c1, "locator": f"file://a@{c1}"}),
        json.dumps({"filepath": "a", "hash": c1, "prefix": "file://"}),
        json.dumps({"temporal": c1, "path": "a"}),
    ]
    for raw in malformed_format:
        run = _run("--action", "format", "--structured", raw, "--format", "json")
        assert run.rc == 2, (raw, run.rc, run.out, run.err)
        assert run.out == "", (raw, run.out[:200])
        assert run.err.startswith("path-time-positioning: ")
        assert "malformed structured input" in run.err

    malformed_resolve = [
        "{not json", "[]", "null",
        json.dumps({}),
        json.dumps({"filepath": c1}),
        json.dumps({"hash": "src/app.py"}),
        json.dumps({"filepath": "src/app.py", "hash": c1, "extra": 1}),
        json.dumps({"filepath": 5, "hash": c1}),
        json.dumps({"filepath": ["src/app.py"], "hash": c1}),
        json.dumps({"filepath": "src/app.py", "hash": 5}),
        json.dumps({"filepath": "src/app.py", "hash": c1, "anchor": "line=1"}),
        json.dumps({"filepath": "src/app.py", "hash": c1, "selector": "#line=1"}),
        json.dumps({"filepath": "src/app.py", "hash": c1, "content_identity": blob}),
    ]
    for raw in malformed_resolve:
        run = _run("--action", "resolve", "--repo", str(repo),
                   "--structured", raw, "--format", "json")
        assert run.rc == 2, (raw, run.rc, run.out, run.err)
        assert run.out == "", (raw, run.out[:200])
        assert run.err.startswith("path-time-positioning: ")
        assert "malformed structured input" in run.err

    # No content-identity-only exception branch: unknown keys are malformed input.
    for structured in (
        {"content_identity": blob},
        {"temporal": c1, "content_identity": blob},
        {"path": "src/app.py", "content_identity": blob},
    ):
        run = _resolve(repo, structured=structured)
        assert run.rc == 2, (structured, run.rc, run.out, run.err)
        assert run.out == ""
        assert "malformed structured input" in run.err

    # Present-but-empty strings classify as locator-level syntax failures.
    run = _format({"filepath": "", "hash": FULL40})
    assert run.rc == 1 and _json(run)["result"] == "invalid-locator"
    assert _json(run)["message"] == "empty filepath component"
    run = _format({"filepath": "a", "hash": ""})
    assert run.rc == 1 and _json(run)["result"] == "invalid-locator"
    assert _json(run)["message"] == "empty hash component"
    run = _format({"filepath": "/abs", "hash": FULL40})
    assert run.rc == 1 and _json(run)["result"] == "unsafe-path"
    run = _resolve(repo, structured={"filepath": "", "hash": c1})
    assert run.rc == 1 and _json(run)["result"] == "invalid-locator"
    run = _resolve(repo, structured={"filepath": "src/app.py", "hash": ""})
    assert run.rc == 1 and _json(run)["result"] == "invalid-locator"

    # Hash validation is split by action face (C-08 format vs C-05/E-03 resolve).
    run = _format({"filepath": "src/app.py", "hash": "abc123"})
    assert run.rc == 1 and _json(run)["result"] == "invalid-locator"
    assert _json(run)["message"] == "non-canonical temporal component"

    run = _resolve(repo, structured={"filepath": "src/app.py", "hash": c1.upper()})
    assert run.rc == 1, (run.rc, run.out, run.err)
    payload = _json(run)
    assert payload["result"] == "revision-unresolvable", payload
    assert payload["message"] == "revision does not resolve to a commit", payload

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

    # Evaluation order: structured shape is checked before repo context.
    run = _run("--action", "resolve", "--repo", str(non_git),
               "--structured", "{}", "--format", "json")
    assert run.rc == 2
    assert run.out == "", f"shape error must not emit an envelope: {run.out[:200]!r}"
    assert "malformed structured input" in run.err

    # Evaluation order: fact load precedes structured shape.
    eng_repo, eng_engine = _engine_repo_copy(tmp_path, "order_eng")
    fact = eng_repo / "shared/declarations/facts/path-time-positioning.yaml"
    assert fact.is_file(), f"missing subject: {FACT_REL}"
    saved = fact.read_bytes()
    fact.write_bytes(b'fact: "unclosed\n')
    try:
        run = _run("--action", "resolve", "--repo", str(repo),
                   "--structured", "{}", "--format", "json", engine=eng_engine)
        assert run.rc == 2, (run.rc, run.out, run.err)
        assert run.out == ""
        assert "declaration fact 'path-time-positioning' is unusable:" in run.err
    finally:
        fact.write_bytes(saved)


# --------------------------------------------------------------------------- #
# C-30 — declaration fact three-layer startup validation and no second table
# --------------------------------------------------------------------------- #

def _append_fact_member(text: str, key: str, member: str) -> str:
    lines = text.splitlines(True)
    for index, line in enumerate(lines):
        if line.strip() == f"{key}:":
            cursor = index + 1
            while cursor < len(lines):
                stripped = lines[cursor].strip()
                if stripped.startswith("- "):
                    indent = len(lines[cursor]) - len(lines[cursor].lstrip())
                    lines.insert(cursor + 1, " " * indent + "- " + member + "\n")
                    return "".join(lines)
                if stripped and not stripped.startswith("#"):
                    break
                cursor += 1
    raise AssertionError(f"fixture could not locate block list {key!r} in the fact file")


def _drop_fact_block(text: str, key: str) -> str:
    lines = text.splitlines(True)
    start = None
    for index, line in enumerate(lines):
        if line.strip() == f"{key}:":
            start = index
            break
    assert start is not None, f"fixture could not locate block {key!r} in the fact file"
    end = start + 1
    while end < len(lines):
        stripped = lines[end].strip()
        if stripped and not lines[end].startswith(" "):
            break
        end += 1
    return "".join(lines[:start] + lines[end:])


def test_declaration_fact_startup_validation(tmp_path):
    _require_engine()
    eng_repo, eng_engine = _engine_repo_copy(tmp_path, "fact_eng")
    target = _simple_repo(tmp_path, "fact_target")
    fact = eng_repo / "shared/declarations/facts/path-time-positioning.yaml"
    assert fact.is_file(), f"missing subject: {FACT_REL}"
    original = fact.read_text(encoding="utf-8")

    parse_locator = _loc("src/app.py", FULL40)
    structured = json.dumps({"filepath": "src/app.py", "hash": target["commit"]})

    def _all_actions():
        return (
            _run("--action", "parse", "--locator", parse_locator, engine=eng_engine),
            _run("--action", "format", "--structured",
                 json.dumps({"filepath": "src/app.py", "hash": FULL40}), engine=eng_engine),
            _run("--action", "resolve", "--repo", str(target["repo"]),
                 "--structured", structured, engine=eng_engine),
            _run("--action", "check", "--repo", str(target["repo"]),
                 "--locator", _loc("src/app.py", target["commit"]), engine=eng_engine),
        )

    for run in _all_actions():
        assert run.rc == 0, (run.rc, run.out, run.err)

    def _assert_unusable(runs):
        for run in runs:
            assert run.rc == 2, (run.rc, run.out, run.err)
            assert run.out == "", f"exit 2 must emit no stdout: {run.out[:200]!r}"
            assert run.err.startswith("path-time-positioning: ")
            assert "declaration fact 'path-time-positioning' is unusable:" in run.err
            assert "Traceback" not in run.err

    # Missing fact: fails closed for every action; help/version stay exempt.
    fact.unlink()
    assert _run("--help", engine=eng_engine).rc == 0
    assert _run("--version", engine=eng_engine).rc == 0
    _assert_unusable(_all_actions())
    fact.write_text(original, encoding="utf-8")

    # Corrupt fact: fails closed for every action.
    fact.write_bytes(b'fact: "unclosed\n')
    _assert_unusable(_all_actions())
    fact.write_text(original, encoding="utf-8")

    # Layer A2 structural / key-set / protocol-scalar mismatches exit 2.
    leftover_anchor = original.replace(
        "statement:\n", "statement:\n  anchor_kinds:\n    - line\n", 1)
    assert leftover_anchor != original
    wrong_fact = original.replace("fact: path-time-positioning", "fact: other-fact", 1)
    assert wrong_fact != original
    wrong_scheme = original.replace('scheme_prefix: "file://"', 'scheme_prefix: "http://"', 1)
    assert wrong_scheme != original
    wrong_exit = original.replace("input-error: 2", "input-error: 3", 1)
    assert wrong_exit != original
    missing_key = _drop_fact_block(original, "exit_codes")
    assert missing_key != original
    tampered_variants = (
        ("leftover anchor_kinds statement key", leftover_anchor),
        ("wrong fact slug", wrong_fact),
        ("wrong scheme_prefix scalar", wrong_scheme),
        ("wrong exit code scalar", wrong_exit),
        ("missing exit_codes statement key", missing_key),
    )
    for label, tampered in tampered_variants:
        fact.write_text(tampered, encoding="utf-8")
        _assert_unusable(_all_actions())
        fact.write_text(original, encoding="utf-8")
        for run in _all_actions():
            assert run.rc == 0, (label, run.rc, run.err)

    # Layer A1: usage/option matrix runs before fact load; a bogus action with a
    # corrupt fact reports the usage diagnostic first.
    fact.write_bytes(b'fact: "unclosed\n')
    try:
        run = _run("--action", "bogus", "--locator", parse_locator, engine=eng_engine)
        assert run.rc == 2, (run.rc, run.out, run.err)
        assert run.out == ""
        assert "invalid choice for --action: bogus" in run.err, run.err[:300]
        assert "declaration fact" not in run.err
    finally:
        fact.write_text(original, encoding="utf-8")

    # Layer B expected sacrifice: a superset member appended to a member vocabulary
    # is not detected by a hardcoded second member table and is never emitted.
    superset = _append_fact_member(original, "result_categories", "extra-category")
    assert superset != original
    fact.write_text(superset, encoding="utf-8")
    try:
        for run in _all_actions():
            assert run.rc == 0, (run.rc, run.out, run.err)
            assert "extra-category" not in run.out
    finally:
        fact.write_text(original, encoding="utf-8")

    # The fact is always loaded from the engine's own repo, never from --repo.
    target_fact = target["repo"] / "shared" / "declarations" / "facts" / "path-time-positioning.yaml"
    target_fact.parent.mkdir(parents=True, exist_ok=True)
    target_fact.write_bytes(b'fact: "unclosed\n')
    run = _run("--action", "resolve", "--repo", str(target["repo"]),
               "--locator", _loc("src/app.py", target["commit"]),
               "--format", "json", engine=eng_engine)
    assert run.rc == 0, (run.rc, run.out, run.err)
    assert _json(run)["result"] == "resolved"


# --------------------------------------------------------------------------- #
# C-31 — read-only, zero-write, offline probe
# --------------------------------------------------------------------------- #

def test_read_only_zero_write_offline_probe(tmp_path):
    _require_engine()
    eng_repo, eng_engine = _engine_repo_copy(tmp_path, "ro_eng")
    target = _simple_repo(tmp_path, "ro_target")
    repo, commit = target["repo"], target["commit"]
    _git(repo, "remote", "add", "origin", "file:///nonexistent/ro-target.git")

    scratch = tmp_path / "scratch"
    scratch.mkdir()
    env = dict(os.environ)
    env.pop("PYTHONDONTWRITEBYTECODE", None)
    env["TZ"] = "UTC"
    env["LC_ALL"] = "C"

    before_eng = _tree_state(eng_repo)
    before_target = _tree_state(repo)
    before_scratch = _tree_state(scratch)

    runs = [
        _run("--action", "parse", "--locator", _loc("src/app.py", FULL40),
             "--format", "json", engine=eng_engine, cwd=scratch, env=env),
        _run("--action", "format", "--structured",
             json.dumps({"filepath": "src/app.py", "hash": FULL40}),
             "--format", "json", engine=eng_engine, cwd=scratch, env=env),
        _run("--action", "resolve", "--repo", str(repo),
             "--locator", _loc("src/app.py", commit), "--format", "json",
             engine=eng_engine, cwd=scratch, env=env),
        _run("--action", "check", "--repo", str(repo),
             "--locator", _loc("src/app.py", commit),
             "--locator", _loc("missing.py", commit), "--format", "json",
             engine=eng_engine, cwd=scratch, env=env),
    ]
    assert runs[0].rc == 0, runs[0].err[:300]
    assert runs[1].rc == 0, runs[1].err[:300]
    assert runs[2].rc == 0, runs[2].err[:300]
    assert runs[3].rc == 1, runs[3].err[:300]

    assert _tree_state(eng_repo) == before_eng, (
        "engine repo tree changed during read-only calls (bytecode/cache/lock?)")
    assert _tree_state(repo) == before_target, (
        "target repository tree changed during read-only calls")
    assert _tree_state(scratch) == before_scratch, "engine wrote into the caller's cwd"

    # Network probe: block socket creation in-process; resolution must still work.
    block = tmp_path / "socket_block"
    block.mkdir()
    (block / "sitecustomize.py").write_text(
        "import socket\n"
        "class _BlockedSocket(socket.socket):\n"
        "    def __init__(self, *args, **kwargs):\n"
        "        raise RuntimeError('network access is blocked by guard probe')\n"
        "socket.socket = _BlockedSocket\n",
        encoding="utf-8",
    )
    net_env = dict(env)
    existing_py_path = net_env.get("PYTHONPATH", "")
    net_env["PYTHONPATH"] = str(block) + (os.pathsep + existing_py_path if existing_py_path else "")
    net_env["HTTP_PROXY"] = "http://127.0.0.1:9"
    net_env["HTTPS_PROXY"] = "http://127.0.0.1:9"
    net_env["ALL_PROXY"] = "http://127.0.0.1:9"
    run = _run("--action", "resolve", "--repo", str(repo),
               "--locator", _loc("src/app.py", commit), "--format", "json",
               engine=eng_engine, cwd=scratch, env=net_env)
    assert run.rc == 0, f"resolve must run without network: {run.err[:400]}"
    assert _json(run)["result"] == "resolved"
    assert "network access is blocked" not in run.err
    assert _tree_state(eng_repo) == before_eng
    assert _tree_state(repo) == before_target


# --------------------------------------------------------------------------- #
# C-32 — determinism and environment independence
# --------------------------------------------------------------------------- #

def test_double_run_determinism_and_environment_independence(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1, c2 = fixture["repo"], fixture["c1"], fixture["c2"]
    locator = _loc("src/app.py", c1)
    batch = [_loc("src/app.py", c1), _loc("missing.py", c1), _loc("src/app.py", c2)]

    def _invoke(fmt: str, cwd: Path, env: dict):
        return (
            _run("--action", "resolve", "--repo", str(repo), "--locator", locator,
                 "--format", fmt, cwd=cwd, env=env),
            _run("--action", "check", "--repo", str(repo),
                 *[arg for loc in batch for arg in ("--locator", loc)],
                 "--format", fmt, cwd=cwd, env=env),
            _run("--action", "parse", "--locator", locator, "--format", fmt,
                 cwd=cwd, env=env),
        )

    base_env = dict(os.environ)
    base_env["TZ"] = "UTC"
    base_env["LC_ALL"] = "C"
    scratch_a = tmp_path / "cwd_a"
    scratch_b = tmp_path / "cwd_b"
    scratch_a.mkdir()
    scratch_b.mkdir()

    for fmt in ("json", "text"):
        first = _invoke(fmt, scratch_a, base_env)
        second = _invoke(fmt, scratch_a, base_env)
        for a, b in zip(first, second):
            assert a.rc == b.rc
            assert a.raw == b.raw, f"double run differs in {fmt}"
            assert a.err == b.err, f"stderr differs in {fmt}"

        # Environment / cwd / mtime changes must not move the output bytes.
        os.utime(repo / "src/app.py", (1700000000, 1700000000))
        alt_env = dict(base_env)
        alt_env["TZ"] = "Asia/Shanghai"
        alt_env["LC_ALL"] = "POSIX"
        alt_env["LANG"] = "C.UTF-8"
        alt_env["COLUMNS"] = "40"
        third = _invoke(fmt, scratch_b, alt_env)
        for a, c in zip(first, third):
            assert a.rc == c.rc
            assert a.raw == c.raw, f"environment/cwd/mtime changed output in {fmt}"
            assert a.err == c.err

    # No absolute paths or timestamps in outputs.
    sample = _resolve(repo, locator=locator)
    assert str(repo.resolve()) not in sample.out
    assert str(tmp_path) not in sample.out
    assert not re.search(r"\b20\d{2}-\d{2}-\d{2}T", sample.out)


# --------------------------------------------------------------------------- #
# C-35 — repository discovery and environment results
# --------------------------------------------------------------------------- #

def test_repository_discovery_and_environment_results(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]
    locator = _loc("src/app.py", c1)

    # Missing --repo is a usage error (stderr, exit 2).
    for argv in (
        ("--action", "resolve", "--locator", locator),
        ("--action", "check", "--locator", locator),
    ):
        run = _run(*argv)
        assert run.rc == 2, (argv, run.rc, run.out, run.err)
        assert run.out == ""
        assert "missing required option" in run.err and "--repo" in run.err

    # Nonexistent / non-directory / non-Git paths -> not-a-git-repo envelope.
    a_file = tmp_path / "plain_file.txt"
    a_file.write_text("x\n", encoding="utf-8")
    non_git = tmp_path / "plain_dir"
    non_git.mkdir()
    absent_path = tmp_path / "does-not-exist"
    # A non-git directory whose ancestors carry a .specify marker must not be
    # discovered by ancestor search.
    noisy_parent = tmp_path / "noisy_parent"
    (noisy_parent / ".specify" / "shared" / "declarations").mkdir(parents=True)
    noisy_child = noisy_parent / "project"
    noisy_child.mkdir()
    for bad_repo in (absent_path, a_file, non_git, noisy_child):
        run = _resolve(bad_repo, locator=locator)
        assert run.rc == 2, (bad_repo, run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] == "not-a-git-repo", payload
        assert payload["message"] == "repository path is not a git repository"
        assert set(payload) == {"schema_version", "action", "result", "message"}

    # Unreadable repository -> unreadable envelope (exit 2).
    unread = _simple_repo(tmp_path, "unread_env")
    os.chmod(unread["repo"], 0)
    try:
        run = _resolve(unread["repo"], locator=_loc("src/app.py", unread["commit"]))
        assert run.rc == 2, (run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] == "unreadable"
        assert payload["message"] == "repository or object is unreadable"
        assert set(payload) == {"schema_version", "action", "result", "message"}

        run = _check(unread["repo"], _loc("src/app.py", unread["commit"]))
        assert run.rc == 2, (run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] == "unreadable"
        assert "results" not in payload
        assert "resolved" not in run.out
    finally:
        os.chmod(unread["repo"], 0o755)

    # Environment errors outrank per-locator judgement and emit no per-item results.
    run = _check(non_git, locator, "no-prefix")
    assert run.rc == 2
    payload = _json(run)
    assert payload["result"] == "not-a-git-repo"
    assert "results" not in payload
    assert "resolved" not in run.out

    # Repository context comes only from --repo: cwd is never consulted.
    scratch = tmp_path / "outside_scratch"
    scratch.mkdir()
    run = _resolve(repo, locator=locator)
    assert run.rc == 0, run.err[:300]
    run = _run("--action", "resolve", "--repo", str(repo), "--locator", locator,
               "--format", "json", cwd=scratch)
    assert run.rc == 0, run.err[:300]
    run = _run("--action", "resolve", "--repo", str(non_git), "--locator", locator,
               "--format", "json", cwd=repo)
    assert run.rc == 2
    assert _json(run)["result"] == "not-a-git-repo"


# --------------------------------------------------------------------------- #
# C-34 — fail-closed error handling
# --------------------------------------------------------------------------- #

def test_fail_closed_error_handling(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]
    non_git = tmp_path / "non_git_failclosed"
    non_git.mkdir()
    eng_repo, eng_engine = _engine_repo_copy(tmp_path, "failclosed_eng")
    fact = eng_repo / "shared/declarations/facts/path-time-positioning.yaml"
    assert fact.is_file(), f"missing subject: {FACT_REL}"
    fact.write_bytes(b'fact: "unclosed\n')
    locator = _loc("src/app.py", c1)

    failing = [
        (("--bogus",), None),
        (("--action", "format", "--structured", "{bad json"), None),
        (("--action", "resolve", "--locator", locator), None),
        (("--action", "check", "--repo", str(repo)), None),
        (("--action", "resolve", "--repo", str(repo), "--structured",
          json.dumps({"filepath": "src/app.py", "hash": c1,
                      "content_identity": "z" * 40})), None),
        (("--action", "resolve", "--repo", str(non_git),
          "--locator", locator, "--format", "json"), "envelope"),
        (("--action", "parse", "--locator", _loc("src/app.py", FULL40)), "fact"),
    ]
    for argv, kind in failing:
        engine = eng_engine if kind == "fact" else None
        first = _run(*argv, engine=engine)
        second = _run(*argv, engine=engine)
        assert first.rc == 2, (argv, first.rc, first.out, first.err)
        assert second.rc == 2
        assert first.raw == second.raw, f"stdout not deterministic for {argv}"
        assert first.err == second.err, f"stderr not deterministic for {argv}"
        assert "Traceback" not in first.err and "Traceback" not in first.out
        assert len(first.err.splitlines()) <= 20, f"stderr unbounded: {first.err!r}"
        if kind == "envelope":
            payload = _json(first)
            assert payload["result"] in ENVIRONMENT_CATEGORIES
            assert "resolved" not in first.out
            assert set(payload) == {"schema_version", "action", "result", "message"}
        else:
            assert first.out == "", f"exit 2 must emit no guessed envelope: {first.out[:200]!r}"
            assert "resolved" not in first.out
            assert first.err.startswith("path-time-positioning: ")

    unread = _simple_repo(tmp_path, "unread_failclosed")
    os.chmod(unread["repo"], 0)
    try:
        run = _resolve(unread["repo"], locator=_loc("src/app.py", unread["commit"]))
        assert run.rc == 2 and _json(run)["result"] == "unreadable"
        assert "resolved" not in run.out
        assert "Traceback" not in run.err
    finally:
        os.chmod(unread["repo"], 0o755)

    # Failures are never downgraded or rewritten as resolved.
    run = _resolve(repo, locator=_loc("missing.py", c1))
    assert run.rc == 1 and _json(run)["result"] == "path-absent"
    run = _check(repo, _loc("src/app.py", c1), _loc("missing.py", c1))
    assert run.rc == 1
    payload = _json(run)
    assert payload["results"][1]["result"] == "path-absent"
    # Exit 0 appears only when every requested operation succeeds.
    assert _resolve(repo, locator=_loc("src/app.py", c1)).rc == 0


# --------------------------------------------------------------------------- #
# C-36 / C-37 — no state, no machinery, explicit invocation, no anchor surface
# --------------------------------------------------------------------------- #

def test_no_state_explicit_invocation(tmp_path):
    _require_engine()
    source = ENGINE.read_text(encoding="utf-8")
    forbidden = (
        r"(?m)^\s*import\s+(?:sqlite3|shelve|pickle|socket|urllib|requests|sched)\b",
        r"(?m)^\s*from\s+(?:sqlite3|shelve|pickle|socket|urllib|requests|http|sched)\s+import\b",
        r"shell\s*=\s*True",
        r"\btime\.sleep\s*\(",
    )
    for pattern in forbidden:
        assert not re.search(pattern, source), (
            f"engine source matches forbidden state/network/shell pattern {pattern!r}")
    for removed in ("anchor_kinds", "anchor-unresolvable", "content-mismatch",
                    "content_identity", "ANCHOR_KINDS"):
        assert removed not in source, (
            f"engine source retains removed anchor/content-identity surface {removed!r}")

    eng_repo, eng_engine = _engine_repo_copy(tmp_path, "nostate_eng")
    target = _simple_repo(tmp_path, "nostate_target")
    repo, commit = target["repo"], target["commit"]
    scratch = tmp_path / "nostate_scratch"
    scratch.mkdir()

    before = _tree_state(tmp_path)
    runs = [
        _run("--action", "resolve", "--repo", str(repo),
             "--locator", _loc("src/app.py", commit), "--format", "json",
             engine=eng_engine, cwd=scratch),
        _run("--action", "check", "--repo", str(repo),
             "--locator", _loc("src/app.py", commit), "--format", "json",
             engine=eng_engine, cwd=scratch),
    ]
    assert [run.rc for run in runs] == [0, 0], [run.err for run in runs]
    assert _tree_state(tmp_path) == before, (
        "explicit read-only invocations must not create state, cache, lock or log files")

    # Explicit invocation only: no default action fires without arguments.
    run = _run(engine=eng_engine)
    assert run.rc == 2, f"no-argument invocation must be a usage error: rc={run.rc}"
    assert run.out == ""
    assert run.err.startswith("path-time-positioning: ")

    # No new /speckit.* command or skill is introduced by this feature.
    command_dirs = [
        ROOT / "templates" / "commands",
        ROOT / ".claude" / "commands",
        ROOT / ".github" / "prompts",
        ROOT / ".qoder" / "commands",
        ROOT / ".opencode" / "command",
    ]
    for directory in command_dirs:
        if not directory.is_dir():
            continue
        new_commands = [
            path.name for path in directory.rglob("*")
            if path.is_file() and "path-time-positioning" in path.name.lower()
        ]
        assert not new_commands, f"new command surface leaked into {directory}: {new_commands}"
    for layer in (ROOT / "skills" / "external", ROOT / "skills" / "internal"):
        if layer.is_dir():
            new_skills = [p.name for p in layer.iterdir() if "path-time-positioning" in p.name.lower()]
            assert not new_skills, f"new skill surface leaked into {layer}: {new_skills}"


# --------------------------------------------------------------------------- #
# C-12 / C-13 / C-15 — time normalization and object-type fixtures
# --------------------------------------------------------------------------- #

def test_time_normalization_and_object_type_fixtures(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1, c2, blob = fixture["repo"], fixture["c1"], fixture["c2"], fixture["blob_src"]
    tree = _git_out(repo, "rev-parse", f"{c1}^{{tree}}")

    normalized = (
        (c1, "full-commit", c1),
        (c1[:8], "abbreviated-commit", c1),
        ("main", "mutable-ref", c2),
        ("other", "mutable-ref", c1),
        ("HEAD", "mutable-ref", c2),
        ("v1-light", "mutable-ref", c1),
        ("v1-ann", "mutable-ref", c1),
    )
    for token, category, expected_commit in normalized:
        run = _resolve(repo, locator=_loc("src/app.py", token))
        assert run.rc == 0, (token, run.err[:300])
        payload = _json(run)
        assert payload["result"] == "resolved"
        assert payload["input_category"] == category, (token, payload)
        assert payload["commit"] == expected_commit, (token, payload["commit"])
        assert len(payload["commit"]) == 40 and payload["commit"] == payload["commit"].lower()

    # Uppercase / mixed-case hex is a mutable-ref candidate and does not resolve.
    for token in (c1.upper(), c1[:8].upper()):
        run = _resolve(repo, locator=_loc("src/app.py", token))
        assert run.rc == 1, token
        payload = _json(run)
        assert payload["result"] == "revision-unresolvable", payload
        assert payload["message"] == "revision does not resolve to a commit"

    # Full-id shape with a length that does not match the repository object format.
    run = _resolve(repo, locator=_loc("src/app.py", "a" * 64))
    assert run.rc == 1
    payload = _json(run)
    assert payload["result"] == "revision-unresolvable"
    assert payload["message"] == "commit id length does not match repository object format"

    # Abbreviated shape not shorter than the full object id (41-63) fails.
    for token in (c1 + "a", "a" * 63):
        run = _resolve(repo, locator=_loc("src/app.py", token))
        assert run.rc == 1, token
        assert _json(run)["result"] == "revision-unresolvable"

    # Ambiguous abbreviated commit.
    ambiguous = _make_ambiguous_repo(tmp_path)
    run = _resolve(ambiguous["repo"], locator=_loc("src/app.py", ambiguous["prefix"]))
    assert run.rc == 1
    payload = _json(run)
    assert payload["result"] == "revision-unresolvable"
    assert payload["message"] == "ambiguous abbreviated commit"

    # Non-commit objects fail as revision-unresolvable.
    for token in (blob, tree):
        run = _resolve(repo, locator=_loc("src/app.py", token))
        assert run.rc == 1, token
        payload = _json(run)
        assert payload["result"] == "revision-unresolvable"
        assert payload["message"] == "revision does not resolve to a commit"

    # Annotated tag pointing at a non-commit does not peel to a commit.
    run = _resolve(repo, locator=_loc("src/app.py", "blob-ann"))
    assert run.rc == 1
    payload = _json(run)
    assert payload["result"] == "revision-unresolvable"
    assert payload["message"] == "annotated tag does not peel to a commit"

    # SHA-256 object format repository: 64-hex full id resolves, 40-hex fails.
    sha256_repo = tmp_path / "sha256_repo"
    sha256_repo.mkdir()
    _git(sha256_repo, "init", "-q", "--object-format=sha256")
    _git(sha256_repo, "symbolic-ref", "HEAD", "refs/heads/main")
    _write_tree(sha256_repo, {"src/app.py": "sha256\n"})
    sha_c1 = _commit_all(sha256_repo, "initial")
    assert len(sha_c1) == 64
    run = _resolve(sha256_repo, locator=_loc("src/app.py", sha_c1))
    assert run.rc == 0, run.err[:300]
    payload = _json(run)
    assert payload["result"] == "resolved"
    assert payload["commit"] == sha_c1
    assert payload["input_category"] == "full-commit"
    run = _resolve(sha256_repo, locator=_loc("src/app.py", sha_c1[:8]))
    assert run.rc == 0
    payload = _json(run)
    assert payload["commit"] == sha_c1
    assert payload["input_category"] == "abbreviated-commit"
    run = _resolve(sha256_repo, locator=_loc("src/app.py", "a" * 40))
    assert run.rc == 1
    payload = _json(run)
    assert payload["result"] == "revision-unresolvable"
    assert payload["message"] == "commit id length does not match repository object format"


# --------------------------------------------------------------------------- #
# C-16 — workspace observation closed four values
# --------------------------------------------------------------------------- #

def test_workspace_observation_four_values(tmp_path):
    _require_engine()
    clean = _simple_repo(tmp_path, "obs_clean", "hello\n")
    repo, commit, blob = clean["repo"], clean["commit"], clean["blob"]

    run = _resolve(repo, locator=_loc("src/app.py", "HEAD"))
    assert run.rc == 0, run.err[:300]
    payload = _json(run)
    assert payload["result"] == "resolved"
    assert payload["workspace_observation"] == "clean"
    assert payload["input_category"] == "mutable-ref"
    assert payload["commit"] == commit
    assert payload["blob"] == blob

    # Structured mutable-ref form computes the same observation.
    run = _resolve(repo, structured={"filepath": "src/app.py", "hash": "HEAD"})
    assert run.rc == 0
    assert _json(run)["workspace_observation"] == "clean"

    # Dirty: modified worktree bytes, staged change, index untracked, non-regular type.
    modified = _simple_repo(tmp_path, "obs_modified", "hello\n")
    (modified["repo"] / "src/app.py").write_bytes(b"changed\n")
    payload = _json(_resolve(modified["repo"], locator=_loc("src/app.py", "HEAD")))
    assert payload["result"] == "resolved"
    assert payload["workspace_observation"] == "dirty"
    assert payload["blob"] == modified["blob"], (
        "resolution must read the committed blob, never the dirty worktree bytes")

    staged = _simple_repo(tmp_path, "obs_staged", "hello\n")
    (staged["repo"] / "src/app.py").write_bytes(b"staged\n")
    _git(staged["repo"], "add", "src/app.py")
    payload = _json(_resolve(staged["repo"], locator=_loc("src/app.py", "HEAD")))
    assert payload["workspace_observation"] == "dirty"

    untracked = _simple_repo(tmp_path, "obs_untracked", "hello\n")
    _git(untracked["repo"], "rm", "--cached", "-q", "src/app.py")
    payload = _json(_resolve(untracked["repo"], locator=_loc("src/app.py", "HEAD")))
    assert payload["workspace_observation"] == "dirty"

    non_file = _simple_repo(tmp_path, "obs_nonfile", "hello\n")
    (non_file["repo"] / "src/app.py").unlink()
    (non_file["repo"] / "src/app.py").mkdir()
    payload = _json(_resolve(non_file["repo"], locator=_loc("src/app.py", "HEAD")))
    assert payload["workspace_observation"] == "dirty"

    # Absent: no worktree directory entry for the path.
    absent = _simple_repo(tmp_path, "obs_absent", "hello\n")
    (absent["repo"] / "src/app.py").unlink()
    payload = _json(_resolve(absent["repo"], locator=_loc("src/app.py", "HEAD")))
    assert payload["result"] == "resolved"
    assert payload["workspace_observation"] == "absent"
    assert payload["blob"] == absent["blob"]

    # Not-applicable: immutable full id, abbreviated id, other commit ref, bare repo.
    payload = _json(_resolve(repo, locator=_loc("src/app.py", commit)))
    assert payload["workspace_observation"] == "not-applicable"
    payload = _json(_resolve(repo, locator=_loc("src/app.py", commit[:8])))
    assert payload["workspace_observation"] == "not-applicable"

    fixture = _make_repo(tmp_path, "obs_two")
    payload = _json(_resolve(fixture["repo"], locator=_loc("src/app.py", "other")))
    assert payload["result"] == "resolved"
    assert payload["workspace_observation"] == "not-applicable"

    bare = tmp_path / "obs_bare.git"
    _git(tmp_path, "clone", "-q", "--bare", str(repo), str(bare))
    run = _resolve(bare, locator=_loc("src/app.py", "HEAD"))
    assert run.rc == 0, run.err[:300]
    payload = _json(run)
    assert payload["result"] == "resolved"
    assert payload["workspace_observation"] == "not-applicable"


# --------------------------------------------------------------------------- #
# C-14 / C-35 — explicit repo, nested worktree, bare, shallow
# --------------------------------------------------------------------------- #

def test_explicit_repo_nested_worktree_bare_shallow(tmp_path):
    _require_engine()

    # Nested worktree inside an outer repository: the worktree's own gitdir/HEAD wins.
    outer = _init_repo(tmp_path / "outer")
    _write_tree(outer, {"a.txt": "outer one\n", ".specify/keep.txt": "keep\n"})
    outer_c1 = _commit_all(outer, "outer one")
    worktree = outer / "nested-wt"
    _git(outer, "worktree", "add", "-q", "-b", "wt", str(worktree), "HEAD")
    (outer / "a.txt").write_bytes(b"outer two\n")
    outer_c2 = _commit_all(outer, "outer two")
    assert outer_c1 != outer_c2
    assert _git_out(worktree, "rev-parse", "HEAD") == outer_c1
    run = _resolve(worktree, locator=_loc("a.txt", "HEAD"))
    assert run.rc == 0, run.err[:300]
    payload = _json(run)
    assert payload["result"] == "resolved"
    assert payload["commit"] == outer_c1, (
        "nested worktree must resolve its own HEAD, not the outer repository HEAD")
    assert payload["blob"] == _git_out(outer, "rev-parse", f"{outer_c1}:a.txt")

    # Nested inner repository inside an outer repo carrying a .specify tree.
    nested_outer = _init_repo(tmp_path / "nested_outer")
    (nested_outer / ".specify" / "shared" / "declarations").mkdir(parents=True)
    _write_tree(nested_outer, {"a.txt": "outer-a\n"})
    _commit_all(nested_outer, "outer")
    inner = _init_repo(nested_outer / "inner")
    _write_tree(inner, {"a.txt": "inner-a\n"})
    inner_commit = _commit_all(inner, "inner")
    run = _resolve(inner, locator=_loc("a.txt", "HEAD"))
    assert run.rc == 0, run.err[:300]
    payload = _json(run)
    assert payload["commit"] == inner_commit
    assert payload["blob"] == _git_out(inner, "rev-parse", f"{inner_commit}:a.txt")

    # Bare repository context: resolves, observation is not-applicable.
    source = _simple_repo(tmp_path, "bare_source", "bare\n")
    bare = tmp_path / "bare.git"
    _git(tmp_path, "clone", "-q", "--bare", str(source["repo"]), str(bare))
    run = _resolve(bare, locator=_loc("src/app.py", source["commit"]))
    assert run.rc == 0, run.err[:300]
    payload = _json(run)
    assert payload["result"] == "resolved"
    assert payload["commit"] == source["commit"]
    assert payload["workspace_observation"] == "not-applicable"

    # Shallow clone: present commit resolves; missing commit object is object-missing,
    # with no fetch and no object-store mutation.
    shallow_src = _init_repo(tmp_path / "shallow_src")
    _write_tree(shallow_src, {"src/app.py": "one\n", "old.txt": "old\n"})
    old_commit = _commit_all(shallow_src, "one")
    _write_tree(shallow_src, {"src/app.py": "two\n", "new.txt": "new\n"})
    new_commit = _commit_all(shallow_src, "two")
    shallow = tmp_path / "shallow_clone"
    _git(tmp_path, "clone", "-q", "--depth", "1", "--no-local",
         shallow_src.as_uri(), str(shallow))
    assert _git_out(shallow, "rev-parse", "--is-shallow-repository") == "true"
    _git(shallow, "remote", "set-url", "origin", "file:///nonexistent/shallow-src.git")

    before = _tree_state(shallow)
    run = _resolve(shallow, locator=_loc("src/app.py", new_commit))
    assert run.rc == 0, run.err[:300]
    payload = _json(run)
    assert payload["result"] == "resolved"
    assert payload["commit"] == new_commit

    run = _resolve(shallow, locator=_loc("old.txt", old_commit))
    assert run.rc == 1, (run.rc, run.out, run.err)
    payload = _json(run)
    assert payload["result"] == "object-missing", payload
    assert payload["message"] == "required git object missing"
    assert _tree_state(shallow) == before, (
        "shallow resolution must not fetch or mutate the object store")


# --------------------------------------------------------------------------- #
# C-13 / C-03 / C-04 — rename, case, Unicode, unsafe path, not-a-file
# --------------------------------------------------------------------------- #

def test_rename_case_unicode_unsafe_path_and_not_a_file(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1, c2 = fixture["repo"], fixture["c1"], fixture["c2"]

    # Rename is not followed: exact tree match at the requested commit only.
    run = _resolve(repo, locator=_loc("old/name.txt", c2))
    assert run.rc == 1 and _json(run)["result"] == "path-absent"
    run = _resolve(repo, locator=_loc("new/name.txt", c1))
    assert run.rc == 1 and _json(run)["result"] == "path-absent"
    run = _resolve(repo, locator=_loc("new/name.txt", c2))
    assert run.rc == 0
    assert _json(run)["blob"] == _git_out(repo, "rev-parse", f"{c2}:new/name.txt")
    run = _resolve(repo, locator=_loc("old/name.txt", c1))
    assert run.rc == 0
    assert _json(run)["blob"] == _git_out(repo, "rev-parse", f"{c1}:old/name.txt")

    # Case-sensitive exact matching.
    run = _resolve(repo, locator=_loc("case/file.txt", c2))
    assert run.rc == 1 and _json(run)["result"] == "path-absent"
    run = _resolve(repo, locator=_loc("Case/File.txt", c2))
    assert run.rc == 0

    # Unicode exact matching (no NFC/NFD normalisation).
    run = _resolve(repo, locator=_loc("caf\u00e9.txt", c2))
    assert run.rc == 0
    run = _resolve(repo, locator=_loc("cafe\u0301.txt", c2))
    assert run.rc == 1 and _json(run)["result"] == "path-absent"
    run = _resolve(repo, locator=_loc("\u76ee\u5f55/\u6587\u4ef6.txt", c2))
    assert run.rc == 0

    # Literal '/', '@', ':', space remain literal path data.
    run = _resolve(repo, locator=_loc("dir with space/a@b:c.txt", c2))
    assert run.rc == 0, run.err[:300]
    assert _json(run)["filepath"] == "dir with space/a@b:c.txt"

    # Unsafe paths are rejected before revision resolution (syntax/path safety first).
    for path, message in (
        ("/abs", "absolute path"),
        ("./a", "leading './'"),
        ("a/../b", "'..' segment"),
        ("a//b", "empty path segment"),
        ("a/", "trailing slash"),
        ("a\\b", "backslash in path"),
        ("a\x01b", "control character in path"),
    ):
        run = _resolve(repo, locator=f"file://{path}@no-such-ref")
        assert run.rc == 1, (path, run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] == "unsafe-path", (path, payload)
        assert payload["message"] == message, (path, payload.get("message"))

    # Not-a-file: tree, symlink, gitlink.
    for path in ("sub", "link", "submod"):
        run = _resolve(repo, locator=_loc(path, c2))
        assert run.rc == 1, (path, run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] == "not-a-file", (path, payload)
        assert payload["message"] == "path is not a regular file blob"
    run = _resolve(repo, locator=_loc("sub/child.txt", c2))
    assert run.rc == 0

    # Binary/non-UTF-8 content resolves as a file entry and reports the blob id.
    run = _resolve(repo, locator=_loc("bin/data.bin", c2))
    assert run.rc == 0, run.err[:300]
    payload = _json(run)
    assert payload["blob"] == _git_out(repo, "rev-parse", f"{c2}:bin/data.bin")
    assert "anchor" not in payload


# --------------------------------------------------------------------------- #
# C-26 red-green fixture over the nine failure categories
# --------------------------------------------------------------------------- #

def test_engine_guard_red_fixture_on_failure_categories(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]
    missing = _make_missing_blob_repo(tmp_path)
    non_git = tmp_path / "non_git_categories"
    non_git.mkdir()
    unread = _simple_repo(tmp_path, "unread_categories")

    def _expect_category(run: Run, expected: str, expected_rc: int) -> str:
        assert run.rc == expected_rc, (
            f"expected rc {expected_rc} for {expected}, got {run.rc}: {run.err[:200]}")
        payload = _json(run)
        actual = payload.get("result")
        assert actual == expected, f"expected result {expected!r}, got {actual!r}: {payload}"
        return actual

    cases = [
        (_resolve(repo, locator=_loc("src/app.py", c1)), "resolved", 0),
        (_parse("no-prefix"), "invalid-locator", 1),
        (_parse(f"file:///abs/path@{c1}"), "unsafe-path", 1),
        (_resolve(repo, locator=_loc("src/app.py", "no-such-ref")), "revision-unresolvable", 1),
        (_resolve(repo, locator=_loc("missing.py", c1)), "path-absent", 1),
        (_resolve(repo, locator=_loc("sub", c1)), "not-a-file", 1),
        (_resolve(missing["repo"],
                  locator=_loc("src/app.py", missing["commit"])), "object-missing", 1),
        (_resolve(non_git, locator=_loc("src/app.py", c1)), "not-a-git-repo", 2),
    ]
    seen = set()
    for run, expected, expected_rc in cases:
        seen.add(_expect_category(run, expected, expected_rc))

    os.chmod(unread["repo"], 0)
    try:
        run = _resolve(unread["repo"], locator=_loc("src/app.py", unread["commit"]))
        seen.add(_expect_category(run, "unreadable", 2))
    finally:
        os.chmod(unread["repo"], 0o755)

    assert seen == set(RESULT_CATEGORIES), (
        f"red-green fixture must cover all nine categories: missing "
        f"{set(RESULT_CATEGORIES) - seen}")

    # Red fixture: the assertion helper turns red on a category mismatch, and a
    # mutated input moves the emitted category.
    green = _resolve(repo, locator=_loc("src/app.py", c1))
    with pytest.raises(AssertionError):
        _expect_category(green, "invalid-locator", 1)
    mutated = _parse(f"file://src/app.py@{c1}#line=")
    assert _expect_category(mutated, "invalid-locator", 1) == "invalid-locator"
    with pytest.raises(AssertionError):
        _expect_category(mutated, "resolved", 0)


# --------------------------------------------------------------------------- #
# C-14 / C-35 — worktree subdirectory rejected as repository root
# --------------------------------------------------------------------------- #

def test_subdir_repo_rejected_as_not_a_git_repo(tmp_path):
    _require_engine()
    fixture = _make_repo(tmp_path)
    repo, c1 = fixture["repo"], fixture["c1"]
    subdir = repo / "src"
    assert subdir.is_dir(), "fixture must provide a worktree subdirectory"

    # A worktree subdirectory is accepted by Git ancestor discovery, but --repo
    # must name the worktree root: both root-relative and subdirectory-relative
    # locators fail as an environment error (never resolved / path-absent).
    for locator in (_loc("src/app.py", c1), _loc("app.py", c1)):
        run = _resolve(subdir, locator=locator)
        assert run.rc == 2, (locator, run.rc, run.out, run.err)
        payload = _json(run)
        assert payload["result"] == "not-a-git-repo", (locator, payload)
        assert payload["message"] == "repository path is not a git repository"
        assert set(payload) == {"schema_version", "action", "result", "message"}
        assert "resolved" not in run.out

    run = _check(subdir, _loc("src/app.py", c1), _loc("app.py", c1))
    assert run.rc == 2, (run.rc, run.out, run.err)
    payload = _json(run)
    assert payload["result"] == "not-a-git-repo", payload
    assert "results" not in payload
    assert "resolved" not in run.out

    # Root forms normalize to the same worktree root and stay accepted.
    for repo_arg, cwd in (
        (str(repo), None),
        (str(repo) + "/", None),
        (".", repo),
    ):
        run = _run("--action", "resolve", "--repo", repo_arg,
                   "--locator", _loc("src/app.py", c1), "--format", "json",
                   cwd=cwd)
        assert run.rc == 0, (repo_arg, run.rc, run.out, run.err)
        assert _json(run)["result"] == "resolved"

    # A nested worktree root resolves as its own root and stays accepted.
    outer = _init_repo(tmp_path / "outer_root")
    _write_tree(outer, {"a.txt": "outer\n"})
    _commit_all(outer, "outer")
    worktree = outer / "wt"
    _git(outer, "worktree", "add", "-q", "-b", "wt", str(worktree), "HEAD")
    run = _resolve(worktree, locator=_loc("a.txt", "HEAD"))
    assert run.rc == 0, run.err[:300]
    assert _json(run)["result"] == "resolved"


# --------------------------------------------------------------------------- #
# C-05 — oversized selector input rejected cleanly (formerly line anchor)
# --------------------------------------------------------------------------- #

def test_oversized_line_anchor_is_anchor_unresolvable(tmp_path):
    _require_engine()
    fixture = _simple_repo(tmp_path, "huge_line", "hello\nworld\n")
    repo, commit = fixture["repo"], fixture["commit"]
    huge = "9" * 5000

    # A huge selector-form hash is rejected at parse as selector syntax, with no
    # internal error and without parsing the removed anchor dimension.
    selector_locator = f"file://src/app.py@{commit}#line={huge}"
    parsed = _parse(selector_locator)
    assert parsed.rc == 1, (parsed.rc, parsed.out[:200], parsed.err[:200])
    payload = _json(parsed)
    assert payload["result"] == "invalid-locator", payload
    assert payload["message"] == SELECTOR_MESSAGE, payload
    assert "anchor-unresolvable" not in parsed.out
    assert "internal error" not in parsed.err

    # A huge hash token without selector syntax stays a lexical token at parse and
    # fails resolution as revision-unresolvable (never anchor-unresolvable).
    huge_token_locator = f"file://src/app.py@{huge}"
    parsed_token = _parse(huge_token_locator)
    assert parsed_token.rc == 0, (parsed_token.rc, parsed_token.out[:200], parsed_token.err[:200])
    payload = _json(parsed_token)
    assert payload["hash"] == huge
    assert payload["input_category"] == "abbreviated-commit"
    resolved = _resolve(repo, locator=huge_token_locator)
    assert resolved.rc == 1, (resolved.rc, resolved.out[:200], resolved.err[:200])
    payload = _json(resolved)
    assert payload["result"] == "revision-unresolvable", payload
    assert "anchor-unresolvable" not in resolved.out

    # Canonical format/resolve round-trip still works.
    formatted = _format({"filepath": "src/app.py", "hash": commit})
    assert formatted.rc == 0, (
        formatted.rc, formatted.out[:200], formatted.err[:200])
    locator = _json(formatted)["locator"]
    assert locator == _loc("src/app.py", commit)
    reparsed = _parse(locator)
    assert reparsed.rc == 0, reparsed.err[:200]
    assert _json(reparsed)["filepath"] == "src/app.py"

    # A mixed check batch still emits every per-item result and exits 1.
    valid = _loc("src/app.py", commit)
    batch = _check(repo, valid, selector_locator, valid)
    assert batch.rc == 1, (batch.rc, batch.out[:300], batch.err[:200])
    assert "internal error" not in batch.err
    payload = _json(batch)
    results = payload["results"]
    assert [item["index"] for item in results] == [0, 1, 2], results
    assert [item["result"] for item in results] == [
        "resolved", "invalid-locator", "resolved"], results
    assert results[1]["message"] == SELECTOR_MESSAGE, results[1]
    assert payload["summary"] == {"total": 3, "resolved": 2, "failed": 1}

    text_batch = _run("--action", "check", "--repo", str(repo),
                      "--locator", valid, "--locator", selector_locator,
                      "--locator", valid)
    assert text_batch.rc == 1, (
        text_batch.rc, text_batch.out[:300], text_batch.err[:200])
    assert "check[0]: resolved" in text_batch.out
    assert f"check[1]: invalid-locator: {SELECTOR_MESSAGE}" in text_batch.out
    assert "check[2]: resolved" in text_batch.out
    assert "check summary: total=3 resolved=2 failed=1" in text_batch.out


# --------------------------------------------------------------------------- #
# C-04 / C-05 — surrogate, control and selector inputs rejected cleanly
# --------------------------------------------------------------------------- #

def test_surrogate_and_control_anchor_inputs_rejected_cleanly(tmp_path):
    _require_engine()
    fixture = _simple_repo(tmp_path, "unicode_guard", "hello\n")
    repo, commit = fixture["repo"], fixture["commit"]

    # Lone surrogate in a structured filepath -> unsafe-path (never internal error).
    raw = json.dumps(
        {"filepath": "src/\ud800.py", "hash": FULL40}, ensure_ascii=True)
    run = _run("--action", "format", "--structured", raw, "--format", "json")
    assert run.rc == 1, (run.rc, run.out[:200], run.err[:200])
    payload = _json(run)
    assert payload["result"] == "unsafe-path", payload
    assert payload["message"] == "control character in path", payload
    assert "internal error" not in run.err

    # NUL cannot travel through argv; structured input must classify it.
    run = _run("--action", "format", "--structured",
               json.dumps({"filepath": "src/\u0000x.py", "hash": FULL40}),
               "--format", "json")
    assert run.rc == 1, (run.rc, run.out[:200], run.err[:200])
    payload = _json(run)
    assert payload["result"] == "unsafe-path", payload
    assert payload["message"] == "NUL character in path", payload

    # Zero-escaping: '%00' in the filepath is literal text (no decode layer); the
    # literal path resolves as path-absent rather than failing an escape error.
    run = _parse(f"file://src/%00x.py@{FULL40}")
    assert run.rc == 0, (run.rc, run.out[:200], run.err[:200])
    payload = _json(run)
    assert payload["filepath"] == "src/%00x.py", payload
    run = _resolve(repo, locator=f"file://src/%00x.py@{commit}")
    assert run.rc == 1, (run.rc, run.out[:200], run.err[:200])
    payload = _json(run)
    assert payload["result"] == "path-absent", payload
    assert "internal error" not in run.err

    # Raw non-UTF-8 argv bytes decode to surrogateescape code points.
    raw_locator = b"file://src/" + b"\x80" + b".py@" + FULL40.encode("ascii")
    proc = subprocess.run(
        [sys.executable.encode(), str(ENGINE).encode(),
         b"--action", b"parse", b"--locator", raw_locator,
         b"--format", b"json"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(ROOT))
    run = Run(proc)
    assert run.rc == 1, (run.rc, run.out[:200], run.err[:200])
    payload = _json(run)
    assert payload["result"] == "unsafe-path", payload
    assert payload["message"] == "control character in path", payload
    assert "internal error" not in run.err

    # Control characters in the hash position: format rejects as non-canonical,
    # resolve rejects lexically as unsupported temporal expression.
    for value in ("abc\u0000", "abc\n"):
        raw = json.dumps(
            {"filepath": "src/app.py", "hash": value}, ensure_ascii=True)
        run = _run("--action", "format", "--structured", raw, "--format", "json")
        assert run.rc == 1, (
            repr(value), run.rc, run.out[:200], run.err[:200])
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (repr(value), payload)
        assert payload["message"] == "non-canonical temporal component", (
            repr(value), payload)
        assert "internal error" not in run.err

        run = _run("--action", "resolve", "--repo", str(repo),
                   "--structured", raw, "--format", "json")
        assert run.rc == 1, (
            repr(value), run.rc, run.out[:200], run.err[:200])
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (repr(value), payload)
        assert payload["message"] == "unsupported temporal expression", (
            repr(value), payload)
        assert "internal error" not in run.err

    # Selector forms with control-like suffixes are rejected at the selector message.
    for locator in (
        f"file://src/app.py@{FULL40}#heading=%00",
        f"file://src/app.py@{commit}#heading=abc%00",
    ):
        run = _parse(locator)
        assert run.rc == 1, (locator, run.rc, run.out[:200], run.err[:200])
        payload = _json(run)
        assert payload["result"] == "invalid-locator", (locator, payload)
        assert payload["message"] == SELECTOR_MESSAGE, (locator, payload)
        assert "internal error" not in run.err
    run = _resolve(repo, locator=f"file://src/app.py@{commit}#heading=%00")
    assert run.rc == 1, (run.rc, run.out[:200], run.err[:200])
    payload = _json(run)
    assert payload["result"] == "invalid-locator", payload
    assert payload["message"] == SELECTOR_MESSAGE, payload
    assert "internal error" not in run.err

    raw = json.dumps(
        {"filepath": "src/app.py", "hash": commit, "anchor": {"kind": "heading", "value": "abc\u0000"}},
        ensure_ascii=True)
    run = _run("--action", "resolve", "--repo", str(repo),
               "--structured", raw, "--format", "json")
    assert run.rc == 2, (run.rc, run.out[:200], run.err[:200])
    assert run.out == ""
    assert "malformed structured input" in run.err
    assert "internal error" not in run.err


def test_malformed_tag_body_target_rejected_without_option_injection(tmp_path):
    _require_engine()
    fixture = _simple_repo(tmp_path, "malformed_tag", "hello\n")
    repo = fixture["repo"]

    for target_line in (b"object --help", b"object deadbeef"):
        raw = target_line + b"\ntype commit\ntag bogus\n\nmsg\n"
        proc = subprocess.run(
            ["git", "-C", str(repo), "hash-object", "--literally", "-t", "tag",
             "-w", "--stdin"],
            input=raw, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            env=_git_env())
        assert proc.returncode == 0, (
            proc.stderr.decode("utf-8", "replace")[:300])
        tag_sha = proc.stdout.decode("ascii").strip()
        assert len(tag_sha) == 40 and all(
            c in "0123456789abcdef" for c in tag_sha)

        run = _resolve(repo, locator=_loc("src/app.py", tag_sha))
        assert run.rc == 1, (
            target_line, run.rc, run.out[:200], run.err[:200])
        payload = _json(run)
        assert payload["result"] == "revision-unresolvable", (
            target_line, payload)
        assert payload["message"] == "annotated tag does not peel to a commit", (
            target_line, payload)
        assert "Traceback" not in run.err
        assert "internal error" not in run.err
        assert "usage:" not in run.err.lower()


def test_bare_at_rejected_as_unsupported_temporal(tmp_path):
    _require_engine()
    fixture = _simple_repo(tmp_path, "bare_at", "hello\n")
    repo, commit = fixture["repo"], fixture["commit"]

    # Legacy bare-@ prefix shape lacks the 'file://' scheme prefix -> rejected.
    for run in (_parse("@:src/app.py"), _resolve(repo, locator="@:src/app.py")):
        assert run.rc == 1, (run.rc, run.out[:200], run.err[:200])
        payload = _json(run)
        assert payload["result"] == "invalid-locator", payload
        assert payload["message"] == PREFIX_MESSAGE, payload

    # '@' itself is not forbidden in a structured hash: the token is lexically
    # accepted and only fails as an unresolvable revision (not invalid-locator).
    run = _resolve(repo, structured={"filepath": "src/app.py", "hash": "a@b"})
    assert run.rc in (0, 1), (run.rc, run.out[:200], run.err[:200])
    payload = _json(run)
    assert payload["result"] in {"resolved", "revision-unresolvable"}, payload
    assert payload["result"] != "invalid-locator", payload

    # Text form with a literal '@' in the filepath splits at the last '@'.
    parsed = _parse("file://src/app.py@a@b")
    assert parsed.rc == 0, (parsed.rc, parsed.out[:200], parsed.err[:200])
    payload = _json(parsed)
    assert payload["filepath"] == "src/app.py@a", payload
    assert payload["hash"] == "b", payload
    assert payload["input_category"] == "mutable-ref", payload

    # Accepted time forms stay unaffected.
    run = _resolve(repo, locator=_loc("src/app.py", "HEAD"))
    assert run.rc == 0, run.err[:300]
    assert _json(run)["input_category"] == "mutable-ref"
    run = _resolve(repo, locator=_loc("src/app.py", commit))
    assert run.rc == 0, run.err[:300]
    assert _json(run)["input_category"] == "full-commit"
