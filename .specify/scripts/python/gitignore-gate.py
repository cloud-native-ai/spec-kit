#!/usr/bin/env python3
"""Read-only deterministic ignore gate for Gitignore Discipline (忽略纪律).

Actions (closed set): ``check-ignore`` and ``classify``. Stdlib only, CPython >= 3.8,
no network, no disk writes, read-only git subcommands only. Behaviour owner is this
script; rule semantics owner is ``.specify/shared/guidelines/gitignore-discipline.md``;
interface contract is ``contracts/gate-interface.contract.md``.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

EXIT_OK = 0
EXIT_DENIED = 1
EXIT_ERROR = 2

ACTIONS = ("check-ignore", "classify")
AUTH_KEYS = frozenset(("path", "reason", "authority", "recorded_at"))
RECORDED_AT_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,9})?Z$"
)

HELP = """usage: gitignore-gate.py <action> [options] [--] [path ...]

actions:
  check-ignore    query git ignore state for repo-root-relative paths
  classify        classify staging candidates as allowed or denied

options:
  --repo PATH               repository root (default: current directory)
  --stdin                   read NUL-separated paths from standard input
  --intended PATH           declare an intended deliverable (repeatable; classify)
  --intended-file FILE      read intended deliverables as a JSON string array (classify)
  --authorization-file FILE read JSON Lines authorization records (classify)
  -h, --help                show this help and exit
  --version                 print the script name and framework version and exit

side-effects: none; read-only git queries only, writes nothing, no network
exit-codes: 0 all paths ignored/allowed; 1 a path not ignored/denied; 2 non-git context or input/environment error
"""


class GateError(Exception):
    """Input or environment error mapped to exit code 2."""


def _find_version_root(start: Path):
    here = start.resolve()
    for _ in range(13):
        if (here / "pyproject.toml").is_file() and (here / ".git").exists():
            return here
        if here.parent == here:
            return None
        here = here.parent
    return None


def _read_framework_version() -> str:
    root = _find_version_root(Path(__file__).resolve().parent)
    if root is None:
        return "unknown"
    try:
        lines = (root / "pyproject.toml").read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return "unknown"
    in_project = False
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            in_project = line == "[project]"
            continue
        if not in_project:
            continue
        key, sep, value = line.partition("=")
        if not sep or key.strip() != "version":
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        return value or "unknown"
    return "unknown"


def _parse_args(argv):
    action = None
    repo = "."
    use_stdin = False
    intended = []
    intended_files = []
    authorization_file = None
    positionals = []
    show_help = False
    show_version = False
    end_opts = False
    args = list(argv)
    i = 0
    while i < len(args):
        tok = args[i]
        if not end_opts and tok == "--":
            end_opts = True
            i += 1
            continue
        if not end_opts and tok.startswith("--") and "=" in tok:
            name, _, inline = tok.partition("=")
            if name == "--repo":
                repo = inline
            elif name == "--intended":
                intended.append(inline)
            elif name == "--intended-file":
                intended_files.append(inline)
            elif name == "--authorization-file":
                authorization_file = inline
            else:
                raise GateError("unknown option: %s" % tok)
            i += 1
            continue
        if not end_opts and tok.startswith("-") and tok != "-":
            if tok in ("-h", "--help"):
                show_help = True
                i += 1
                continue
            if tok == "--version":
                show_version = True
                i += 1
                continue
            if tok == "--stdin":
                use_stdin = True
                i += 1
                continue
            if tok in ("--repo", "--intended", "--intended-file", "--authorization-file"):
                if i + 1 >= len(args):
                    raise GateError("option %s requires a value" % tok)
                value = args[i + 1]
                if tok == "--repo":
                    repo = value
                elif tok == "--intended":
                    intended.append(value)
                elif tok == "--intended-file":
                    intended_files.append(value)
                else:
                    authorization_file = value
                i += 2
                continue
            raise GateError("unknown option: %s" % tok)
        if action is None:
            action = tok
        else:
            positionals.append(tok)
        i += 1
    return {
        "action": action,
        "repo": repo,
        "use_stdin": use_stdin,
        "intended": intended,
        "intended_files": intended_files,
        "authorization_file": authorization_file,
        "positionals": positionals,
        "help": show_help,
        "version": show_version,
    }


def _valid_rel_path(path) -> bool:
    if not isinstance(path, str) or path == "":
        return False
    if path.startswith("/") or path.endswith("/"):
        return False
    if "\x00" in path:
        return False
    parts = path.split("/")
    if parts[0].startswith("~"):
        return False
    for part in parts:
        if part == "" or part == "." or part == "..":
            return False
    return True


def _read_stdin_paths():
    raw = sys.stdin.buffer.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise GateError("stdin paths are not valid UTF-8: %s" % exc)
    return [token for token in text.split("\x00") if token != ""]


def _collect_paths(use_stdin, positionals):
    if use_stdin and positionals:
        raise GateError("positional paths and --stdin are mutually exclusive")
    if use_stdin:
        paths = _read_stdin_paths()
    else:
        paths = list(positionals)
    if not paths:
        raise GateError("at least one path is required")
    for path in paths:
        if not _valid_rel_path(path):
            raise GateError("invalid repo-root-relative path: %r" % path)
    return paths


def _git(repo_root, args, input_bytes=None):
    env = dict(os.environ)
    env.setdefault("GIT_OPTIONAL_LOCKS", "0")
    try:
        if input_bytes is None:
            return subprocess.run(
                ["git", "-C", repo_root] + list(args),
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                env=env,
            )
        return subprocess.run(
            ["git", "-C", repo_root] + list(args),
            input=input_bytes,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
        )
    except OSError as exc:
        raise GateError("failed to run git: %s" % exc)


def _resolve_repo(repo_arg):
    repo_path = os.path.abspath(repo_arg)
    if not os.path.isdir(repo_path):
        raise GateError("repository path is not a directory: %s" % repo_arg)
    proc = _git(repo_path, ["rev-parse", "--show-toplevel"])
    if proc.returncode != 0:
        return None
    out = proc.stdout.decode("utf-8", "replace").strip()
    return out or None


def _ignored_paths(repo_root, paths):
    if not paths:
        return set()
    try:
        payload = b"\x00".join(p.encode("utf-8") for p in paths) + b"\x00"
    except UnicodeEncodeError as exc:
        raise GateError("path is not encodable as UTF-8: %s" % exc)
    proc = _git(
        repo_root, ["check-ignore", "--no-index", "--stdin", "-z"], payload
    )
    if proc.returncode not in (0, 1):
        raise GateError(
            "git check-ignore failed (rc=%d): %s"
            % (proc.returncode, proc.stderr.decode("utf-8", "replace").strip())
        )
    matched = set()
    for chunk in proc.stdout.split(b"\x00"):
        if not chunk:
            continue
        try:
            matched.add(chunk.decode("utf-8"))
        except UnicodeDecodeError:
            matched.add(chunk.decode("utf-8", "replace"))
    return matched


def _emit(payload):
    data = (
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n"
    ).encode("utf-8")
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()


def _run_check_ignore(parsed):
    paths = _collect_paths(parsed["use_stdin"], parsed["positionals"])
    repo_root = _resolve_repo(parsed["repo"])
    if repo_root is None:
        _emit({"results": [{"path": p, "verdict": "non-git"} for p in paths]})
        sys.stderr.write(
            "gitignore-gate: non-git context: %s is not inside a git repository\n"
            % parsed["repo"]
        )
        return EXIT_ERROR
    ignored = _ignored_paths(repo_root, paths)
    results = [
        {"path": p, "verdict": "ignored" if p in ignored else "not-ignored"}
        for p in paths
    ]
    _emit({"results": results})
    if all(row["verdict"] == "ignored" for row in results):
        return EXIT_OK
    return EXIT_DENIED


def _load_intended(intended_args, intended_files):
    result = set()
    for path in intended_args:
        if not _valid_rel_path(path):
            raise GateError("invalid intended path: %r" % path)
        result.add(path)
    for file_arg in intended_files:
        try:
            text = Path(file_arg).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            raise GateError("cannot read --intended-file %s: %s" % (file_arg, exc))
        try:
            data = json.loads(text)
        except ValueError as exc:
            raise GateError("invalid JSON in --intended-file %s: %s" % (file_arg, exc))
        if not isinstance(data, list) or any(
            not isinstance(item, str) for item in data
        ):
            raise GateError(
                "--intended-file must be a JSON string array: %s" % file_arg
            )
        for item in data:
            if not _valid_rel_path(item):
                raise GateError(
                    "invalid intended path in %s: %r" % (file_arg, item)
                )
            result.add(item)
    return result


def _authorization_record_valid(record, repo_root) -> bool:
    if set(record.keys()) != AUTH_KEYS:
        return False
    for key in AUTH_KEYS:
        value = record.get(key)
        if not isinstance(value, str) or value == "":
            return False
    if record["reason"].strip() == "":
        return False
    if not _valid_rel_path(record["path"]):
        return False
    authority = record["authority"]
    if authority.startswith("user:"):
        if authority[len("user:"):].strip() == "":
            return False
    elif authority.startswith("record:"):
        rest = authority[len("record:"):]
        rel_path, sep, ruling = rest.partition("#")
        if sep == "" or ruling.strip() == "":
            return False
        if not rel_path.endswith(".md") or not _valid_rel_path(rel_path):
            return False
        record_file = os.path.join(repo_root, *rel_path.split("/"))
        if not os.path.isfile(record_file):
            return False
        try:
            content = Path(record_file).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return False
        if ruling.strip() not in content:
            return False
    else:
        return False
    if RECORDED_AT_RE.fullmatch(record["recorded_at"]) is None:
        return False
    return True


def _load_authorizations(file_arg, repo_root):
    if file_arg is None:
        return set()
    try:
        text = Path(file_arg).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise GateError("cannot read --authorization-file %s: %s" % (file_arg, exc))
    records = []
    for lineno, raw in enumerate(text.splitlines(), 1):
        if raw.strip() == "":
            continue
        try:
            parsed = json.loads(raw)
        except ValueError as exc:
            raise GateError(
                "invalid JSON on line %d of --authorization-file: %s"
                % (lineno, exc)
            )
        records.append(parsed)
    counts = {}
    for record in records:
        if isinstance(record, dict):
            path = record.get("path")
            if isinstance(path, str):
                counts[path] = counts.get(path, 0) + 1
    valid = set()
    for record in records:
        if not isinstance(record, dict):
            continue
        path = record.get("path")
        if not isinstance(path, str) or counts.get(path, 0) != 1:
            continue
        if _authorization_record_valid(record, repo_root):
            valid.add(path)
    return valid


def _nul_paths(proc, what):
    if proc.returncode != 0:
        raise GateError(
            "%s failed (rc=%d): %s"
            % (
                what,
                proc.returncode,
                proc.stderr.decode("utf-8", "replace").strip(),
            )
        )
    out = []
    for chunk in proc.stdout.split(b"\x00"):
        if not chunk:
            continue
        try:
            out.append(chunk.decode("utf-8"))
        except UnicodeDecodeError:
            out.append(chunk.decode("utf-8", "replace"))
    return out


def _collect_findings(repo_root, candidate_set):
    tracked = _nul_paths(_git(repo_root, ["ls-files", "-z"]), "git ls-files")
    tracked_ignored = (
        _ignored_paths(repo_root, tracked) if tracked else set()
    )
    untracked = _nul_paths(
        _git(repo_root, ["ls-files", "--others", "--exclude-standard", "-z"]),
        "git ls-files --others",
    )
    pairs = set()
    for path in untracked:
        if path not in candidate_set:
            pairs.add((path, "untracked-unignored-outside-candidates"))
    for path in tracked_ignored:
        pairs.add((path, "tracked-ignored"))
    findings = [
        {"path": path, "kind": kind} for path, kind in sorted(pairs)
    ]
    return findings


def _run_classify(parsed):
    candidates = _collect_paths(parsed["use_stdin"], parsed["positionals"])
    intended = _load_intended(parsed["intended"], parsed["intended_files"])
    repo_root = _resolve_repo(parsed["repo"])
    if repo_root is None:
        sys.stderr.write(
            "gitignore-gate: non-git context: %s is not inside a git repository\n"
            % parsed["repo"]
        )
        return EXIT_ERROR
    valid_auth = _load_authorizations(parsed["authorization_file"], repo_root)
    ignored_candidates = _ignored_paths(repo_root, candidates)
    candidate_set = set(candidates)
    findings = _collect_findings(repo_root, candidate_set)
    results = []
    for path in candidates:
        if path in ignored_candidates:
            verdict = (
                "ignored-authorized" if path in valid_auth else "ignored"
            )
        elif path in intended:
            verdict = "intended"
        else:
            verdict = "unignored-undeclared"
        results.append({"path": path, "verdict": verdict})
    _emit({"results": results, "findings": findings})
    if all(
        row["verdict"] in ("intended", "ignored-authorized")
        for row in results
    ):
        return EXIT_OK
    return EXIT_DENIED


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    try:
        parsed = _parse_args(argv)
    except GateError as exc:
        sys.stderr.write("gitignore-gate: %s\n" % exc)
        return EXIT_ERROR
    if parsed["help"]:
        sys.stdout.write(HELP)
        return EXIT_OK
    if parsed["version"]:
        sys.stdout.write("%s %s\n" % (Path(__file__).name, _read_framework_version()))
        return EXIT_OK
    try:
        action = parsed["action"]
        if action is None:
            raise GateError("missing action (expected: check-ignore, classify)")
        if action not in ACTIONS:
            raise GateError("unknown action: %s" % action)
        if action == "check-ignore" and (
            parsed["intended"]
            or parsed["intended_files"]
            or parsed["authorization_file"] is not None
        ):
            raise GateError("option not valid for check-ignore")
        if action == "check-ignore":
            return _run_check_ignore(parsed)
        return _run_classify(parsed)
    except GateError as exc:
        sys.stderr.write("gitignore-gate: %s\n" % exc)
        return EXIT_ERROR


if __name__ == "__main__":
    sys.exit(main())
