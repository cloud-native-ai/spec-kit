"""Contract tests for Feature 125 gitignore-discipline.

Guards the behavior and structure clauses of
``contracts/guard-and-wiring.contract.md`` C-20 / C-21 and the interface
clauses C-08..C-13 via the read-only gate script
``scripts/python/gitignore-gate.py``:

* C-20 — FR-013(a)-(e) red/green cases through the gate actions
  ``check-ignore`` and ``classify``, in deterministic ``tmp_path`` git
  fixtures (including a linked worktree whose ``.git`` is a file).
* C-21 — FR-015 five closed exceptions, FR-016 tracked-ignored finding,
  FR-017 non-git explicit degradation, determinism / zero tree mutation,
  NUL-safe paths with spaces and non-ASCII characters, plus the structure
  assertions for the constitution principle, instructions section, owner
  page/mirror, OSOT single definition point and the artifact-commit pointer.
* C-08..C-13 interface surface — help/version/unknown-option, input
  validation, intended sources union, authorization record validation.

Red-first contract (Constitution IV): while the gate script, owner page,
constitution principle or instructions section are absent, every test fails
with an explicit "artifact missing" assertion — never an import error, a
regex error or a fixture error.
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
GATE = REPO_ROOT / "scripts" / "python" / "gitignore-gate.py"
OWNER = REPO_ROOT / "shared" / "guidelines" / "gitignore-discipline.md"
OWNER_MIRROR = REPO_ROOT / ".specify" / "shared" / "guidelines" / "gitignore-discipline.md"
CONSTITUTION_TEMPLATE = REPO_ROOT / "templates" / "constitution-template.md"
CONSTITUTION_LIVE = REPO_ROOT / ".specify" / "constitution.md"
INSTRUCTIONS_TEMPLATE = REPO_ROOT / "templates" / "instructions-template.md"
INSTRUCTIONS_LIVE = REPO_ROOT / ".specify" / "instructions.md"
ARTIFACT_COMMIT = REPO_ROOT / "shared" / "workflow" / "artifact-commit-step.md"
GENERATOR = REPO_ROOT / "scripts" / "bash" / "generate-instructions.sh"
SCANNER = REPO_ROOT / "scripts" / "python" / "scan-confirmation-gates.py"
PYPROJECT = REPO_ROOT / "pyproject.toml"
EXISTING_OWNERS = (
    REPO_ROOT / "shared" / "guidelines" / "temp-directory-discipline.md",
    REPO_ROOT / "shared" / "guidelines" / "directory-governance.md",
    REPO_ROOT / "shared" / "guidelines" / "confirmation-gates.md",
    ARTIFACT_COMMIT,
)

TITLE = "Gitignore Discipline (忽略纪律)"
SECTION_HEADING = "## " + TITLE
STAGE_TOKENS = (
    "Create/generate-time classification",
    "Pre-write ignore check",
    "Pre-staging/pre-commit gate",
    "Cleanup and exceptions",
)
REQUIRED_POINTERS = (
    ".specify/shared/guidelines/gitignore-discipline.md",
    "shared/workflow/artifact-commit-step.md",
    "shared/guidelines/confirmation-gates.md",
    "shared/guidelines/temp-directory-discipline.md",
    "shared/guidelines/directory-governance.md",
    "scripts/python/gitignore-gate.py",
)
POINTER_FILES = (
    ".specify/shared/guidelines/gitignore-discipline.md",
    ".specify/shared/workflow/artifact-commit-step.md",
    ".specify/shared/guidelines/confirmation-gates.md",
    ".specify/shared/guidelines/temp-directory-discipline.md",
    ".specify/shared/guidelines/directory-governance.md",
    "scripts/python/gitignore-gate.py",
)
EXCEPTION_KEYS = (
    "atomic-write-temp",
    "library-os-temp",
    "dated-record",
    "force-add-authorized",
    "out-of-repo",
)


# --- shared helpers --------------------------------------------------------


def _require_gate() -> Path:
    assert GATE.is_file(), (
        "artifact missing: scripts/python/gitignore-gate.py has not landed yet "
        "(T011/T012); this behavior test cannot run before the gate carrier exists"
    )
    return GATE


def _git_env() -> dict:
    env = os.environ.copy()
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_CONFIG_GLOBAL"] = os.devnull
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_AUTHOR_NAME"] = "Test Author"
    env["GIT_AUTHOR_EMAIL"] = "test@example.invalid"
    env["GIT_COMMITTER_NAME"] = "Test Author"
    env["GIT_COMMITTER_EMAIL"] = "test@example.invalid"
    return env


def _git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    result = subprocess.run(
        ["git", "-C", str(repo)] + list(args),
        capture_output=True,
        text=True,
        env=_git_env(),
        timeout=60,
    )
    if check and result.returncode != 0:
        raise AssertionError(
            "git {} failed in {}: rc={}\nstdout={}\nstderr={}".format(
                " ".join(args), repo, result.returncode, result.stdout, result.stderr
            )
        )
    return result


def _staged_names(repo: Path) -> list:
    result = subprocess.run(
        ["git", "-C", str(repo), "diff", "--cached", "--name-only", "-z"],
        capture_output=True,
        env=_git_env(),
        timeout=60,
    )
    assert result.returncode == 0, result.stderr
    return [part.decode("utf-8") for part in result.stdout.split(b"\0") if part]


def _write(repo: Path, rel: str, content: str = "x\n") -> Path:
    path = repo / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def _init_repo(tmp_path: Path, gitignore: str = "ignored/\n*.log\n*.cfg\n") -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    _git(repo, "config", "user.name", "Test Author")
    _git(repo, "config", "user.email", "test@example.invalid")
    _write(repo, ".gitignore", gitignore)
    _write(repo, "README.md", "seed\n")
    _git(repo, "add", ".gitignore", "README.md")
    _git(repo, "commit", "-q", "-m", "seed")
    return repo


def _run_gate(*args: str, cwd: Path = None, input_bytes: bytes = None) -> subprocess.CompletedProcess:
    gate = _require_gate()
    data = b"" if input_bytes is None else input_bytes
    return subprocess.run(
        [sys.executable, str(gate)] + list(args),
        cwd=str(cwd or REPO_ROOT),
        input=data,
        capture_output=True,
        env=_git_env(),
        timeout=60,
    )


def _assert_canonical_json(result: subprocess.CompletedProcess, payload: dict) -> None:
    text = result.stdout.decode("utf-8")
    stripped = text.rstrip("\n")
    assert "\n" not in stripped, "stdout must be a single JSON line, got: {!r}".format(text)
    expected = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    assert stripped == expected, (
        "stdout JSON must be compact, ensure_ascii=False and carry the fixed key order; "
        "expected={!r} actual={!r}".format(expected, stripped)
    )


def _parse_check(result: subprocess.CompletedProcess) -> dict:
    payload = json.loads(result.stdout.decode("utf-8"))
    assert list(payload.keys()) == ["results"], "check-ignore envelope keys: {!r}".format(
        list(payload.keys())
    )
    for row in payload["results"]:
        assert list(row.keys()) == ["path", "verdict"], (
            "check-ignore result keys must be [path, verdict], got {!r}".format(list(row.keys()))
        )
    _assert_canonical_json(result, payload)
    return payload


def _parse_classify(result: subprocess.CompletedProcess) -> dict:
    payload = json.loads(result.stdout.decode("utf-8"))
    assert list(payload.keys()) == ["results", "findings"], (
        "classify envelope keys must be [results, findings], got {!r}".format(list(payload.keys()))
    )
    for row in payload["results"]:
        assert list(row.keys()) == ["path", "verdict"], (
            "classify result keys must be [path, verdict], got {!r}".format(list(row.keys()))
        )
    for row in payload["findings"]:
        assert list(row.keys()) == ["path", "kind"], (
            "classify finding keys must be [path, kind], got {!r}".format(list(row.keys()))
        )
    _assert_canonical_json(result, payload)
    return payload


def _classify(
    repo: Path,
    candidates,
    intended=(),
    intended_file: Path = None,
    authorization_file: Path = None,
    use_stdin: bool = False,
) -> subprocess.CompletedProcess:
    args = ["classify", "--repo", str(repo)]
    if use_stdin:
        args.append("--stdin")
        data = ("\0".join(candidates) + "\0").encode("utf-8")
    else:
        data = None
    for item in intended:
        args.extend(["--intended", item])
    if intended_file is not None:
        args.extend(["--intended-file", str(intended_file)])
    if authorization_file is not None:
        args.extend(["--authorization-file", str(authorization_file)])
    if not use_stdin:
        args.extend(candidates)
    return _run_gate(*args, input_bytes=data)


def _check_ignore(repo: Path, paths, use_stdin: bool = False) -> subprocess.CompletedProcess:
    args = ["check-ignore", "--repo", str(repo)]
    if use_stdin:
        args.append("--stdin")
        data = ("\0".join(paths) + "\0").encode("utf-8")
    else:
        data = None
        args.extend(paths)
    return _run_gate(*args, input_bytes=data)


def _write_jsonl(path: Path, records) -> Path:
    lines = []
    for record in records:
        if isinstance(record, str):
            lines.append(record)
        else:
            lines.append(json.dumps(record, ensure_ascii=False))
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _record(
    path: str,
    reason: str = "approved override",
    authority: str = "user: approved in fixture",
    recorded_at: str = "2026-12-14T12:00:00Z",
) -> dict:
    return {
        "path": path,
        "reason": reason,
        "authority": authority,
        "recorded_at": recorded_at,
    }


def _tree_state(repo: Path):
    files = {}
    for path in sorted(repo.rglob("*")):
        if ".git" in path.relative_to(repo).parts:
            continue
        if path.is_file():
            files[path.relative_to(repo).as_posix()] = path.read_bytes()
    index = subprocess.run(
        ["git", "-C", str(repo), "ls-files", "--stage", "-z"],
        capture_output=True,
        env=_git_env(),
        timeout=60,
    )
    assert index.returncode == 0, index.stderr
    return files, index.stdout


def _flat(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def _section_body(text: str, heading: str) -> str:
    lines = text.splitlines()
    try:
        start = lines.index(heading)
    except ValueError:
        raise AssertionError(
            "artifact missing: section {!r} has not landed yet".format(heading)
        ) from None
    end = len(lines)
    for index in range(start + 1, len(lines)):
        if lines[index].startswith("## ") or lines[index].startswith("# "):
            end = index
            break
    return "\n".join(lines[start + 1:end])


def _principle_block(text: str, title: str) -> str:
    pattern = re.compile(
        r"(?m)^### [IVXLC0-9]+\. " + re.escape(title) + r"\s*$.*?(?=^### |^## |\Z)",
        re.S,
    )
    match = pattern.search(text)
    assert match is not None, (
        "artifact missing: principle block '### <numeral>. {}' has not landed yet; "
        "expected it on the live constitution and the template".format(title)
    )
    return match.group(0).rstrip() + "\n"


def _logical_bullets(lines):
    out = []
    start = None
    for index, line in enumerate(lines):
        if re.match(r"^\s*-\s+", line):
            if start is not None:
                out.append((start, index - 1, " ".join(x.strip() for x in lines[start:index])))
            start = index
        elif start is not None and line.strip() and not line.startswith("Rationale:"):
            continue
        elif start is not None:
            out.append((start, index - 1, " ".join(x.strip() for x in lines[start:index])))
            start = None
    if start is not None:
        out.append((start, len(lines) - 1, " ".join(x.strip() for x in lines[start:])))
    return out


def _check_principle_structure(block: str, title: str) -> None:
    lines = block.splitlines()
    heading = lines[0]
    assert re.match(r"^### [IVXLC0-9]+\. .+$", heading), (
        "(a) bad heading form: {!r}".format(heading)
    )
    bullets = _logical_bullets(lines)
    assert bullets, "(c) {}: no bullets".format(title)
    first_bullet = bullets[0][0]
    claim = " ".join(line.strip() for line in lines[1:first_bullet] if line.strip())
    assert claim.endswith(":"), (
        "(b) {}: the sentence between heading and first bullet must end with a colon; "
        "got ...{!r}".format(title, claim[-70:])
    )
    assert 3 <= len(bullets) <= 6, (
        "(c) {}: expected 3-6 logical bullets, got {}".format(title, len(bullets))
    )
    for _, _, text in bullets:
        assert "MUST" in text, (
            "(c) {}: bullet carries no MUST/MUST NOT: {!r}".format(title, text[:70])
        )
    long_lines = [line for line in lines if len(line) >= 100]
    assert not long_lines, (
        "(d) {}: lines must hard-wrap under 100 chars; {} do not (longest {})".format(
            title, len(long_lines), max(len(x) for x in long_lines)
        )
    )
    rationale_index = next(
        (i for i, line in enumerate(lines) if line.startswith("Rationale:")), None
    )
    assert rationale_index is not None, "(f) {}: no paragraph starting `Rationale:`".format(title)
    last_bullet_line = bullets[-1][1]
    between = [
        i for i in range(last_bullet_line + 1, rationale_index) if lines[i].strip()
    ]
    assert not between, (
        "(e) {}: expected exactly one blank line between bullets and Rationale:, "
        "found content on lines {}".format(title, between)
    )
    assert rationale_index == last_bullet_line + 2, (
        "(e) {}: Rationale: must follow bullets after exactly one blank line "
        "(bullets end at {}, Rationale: at {})".format(title, last_bullet_line, rationale_index)
    )
    rationale = " ".join(line.strip() for line in lines[rationale_index:] if line.strip())
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", rationale) if s.strip()]
    assert 1 <= len(sentences) <= 4, (
        "(f) {}: Rationale: must be 1-4 sentences, got {}".format(title, len(sentences))
    )
    assert not re.search(r"\[[A-Z_]{3,}\]", block), (
        "(g) {}: unresolved bracket placeholder left in the principle".format(title)
    )


def _blocking_re():
    spec = importlib.util.spec_from_file_location("_scan_gates_125", SCANNER)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.BLOCKING_RE


def _pointer_resolves(repo_relative: str) -> bool:
    if (REPO_ROOT / repo_relative).is_file():
        return True
    if repo_relative.startswith(".specify/"):
        return (REPO_ROOT / repo_relative[len(".specify/"):]).is_file()
    return False


# --- C-20: FR-013(a)-(e) red/green cases -----------------------------------


def test_c20_a_unignored_undeclared_staged_rejected(tmp_path: Path):
    repo = _init_repo(tmp_path)
    _write(repo, "src/new_feature.py", "print('new')\n")
    _git(repo, "add", "src/new_feature.py")
    staged = _staged_names(repo)
    assert staged == ["src/new_feature.py"], staged
    result = _classify(repo, staged)
    assert result.returncode == 1, result.stderr
    payload = _parse_classify(result)
    assert payload["results"] == [
        {"path": "src/new_feature.py", "verdict": "unignored-undeclared"}
    ]


def test_c20_b_ignored_staged_without_authorization_rejected(tmp_path: Path):
    repo = _init_repo(tmp_path)
    _write(repo, "ignored/secret.txt", "secret\n")
    _git(repo, "add", "-f", "ignored/secret.txt")
    staged = _staged_names(repo)
    assert "ignored/secret.txt" in staged
    result = _classify(repo, ["ignored/secret.txt"])
    assert result.returncode == 1, result.stderr
    payload = _parse_classify(result)
    assert payload["results"] == [{"path": "ignored/secret.txt", "verdict": "ignored"}]


def test_c20_c_ignored_untracked_scratch_not_candidate(tmp_path: Path):
    repo = _init_repo(tmp_path)
    _write(repo, "app.py", "print('app')\n")
    _git(repo, "add", "app.py")
    _write(repo, "ignored/scratch.tmp", "scratch\n")
    staged = _staged_names(repo)
    assert staged == ["app.py"], staged
    result = _classify(repo, staged, intended=["app.py"])
    assert result.returncode == 0, result.stderr
    payload = _parse_classify(result)
    assert payload["results"] == [{"path": "app.py", "verdict": "intended"}]
    assert payload["findings"] == []


def test_c20_d_intended_unignored_new_file_allowed(tmp_path: Path):
    repo = _init_repo(tmp_path)
    _write(repo, "docs/new_guide.md", "# guide\n")
    _git(repo, "add", "docs/new_guide.md")
    result = _classify(
        repo, ["docs/new_guide.md"], intended=["docs/new_guide.md"]
    )
    assert result.returncode == 0, result.stderr
    payload = _parse_classify(result)
    assert payload["results"] == [{"path": "docs/new_guide.md", "verdict": "intended"}]
    assert payload["findings"] == []


def test_c20_d_intended_sources_union_and_bad_shape(tmp_path: Path):
    repo = _init_repo(tmp_path)
    _write(repo, "docs/a.md", "a\n")
    _write(repo, "docs/b.md", "b\n")
    _git(repo, "add", "docs/a.md", "docs/b.md")
    intended_file = tmp_path / "intended.json"
    intended_file.write_text(json.dumps(["docs/b.md"]), encoding="utf-8")
    result = _classify(
        repo,
        ["docs/a.md", "docs/b.md"],
        intended=["docs/a.md"],
        intended_file=intended_file,
    )
    assert result.returncode == 0, result.stderr
    payload = _parse_classify(result)
    assert payload["results"] == [
        {"path": "docs/a.md", "verdict": "intended"},
        {"path": "docs/b.md", "verdict": "intended"},
    ]
    bad_shape = tmp_path / "bad-intended.json"
    bad_shape.write_text(json.dumps({"paths": ["docs/a.md"]}), encoding="utf-8")
    result = _classify(repo, ["docs/a.md"], intended_file=bad_shape)
    assert result.returncode == 2, "wrong-shape --intended-file must exit 2"
    result = _classify(
        repo, ["docs/a.md"], intended_file=tmp_path / "missing-intended.json"
    )
    assert result.returncode == 2, "missing --intended-file must exit 2"


def test_c20_e_pre_write_check_ignored_and_not_ignored(tmp_path: Path):
    repo = _init_repo(tmp_path, gitignore=".specify/.tmp/\nignored/\n*.log\n")
    _write(repo, ".specify/.tmp/125/probe.txt", "scratch\n")
    _write(repo, "src/unignored.txt", "new\n")
    ok = _check_ignore(repo, [".specify/.tmp/125/probe.txt"])
    assert ok.returncode == 0, ok.stderr
    assert _parse_check(ok)["results"] == [
        {"path": ".specify/.tmp/125/probe.txt", "verdict": "ignored"}
    ]
    miss = _check_ignore(repo, ["src/unignored.txt"])
    assert miss.returncode == 1, miss.stderr
    assert _parse_check(miss)["results"] == [
        {"path": "src/unignored.txt", "verdict": "not-ignored"}
    ]
    mixed = _check_ignore(
        repo, ["src/unignored.txt", ".specify/.tmp/125/probe.txt"]
    )
    assert mixed.returncode == 1, mixed.stderr
    assert _parse_check(mixed)["results"] == [
        {"path": "src/unignored.txt", "verdict": "not-ignored"},
        {"path": ".specify/.tmp/125/probe.txt", "verdict": "ignored"},
    ]


def test_c20_worktree_dotgit_file_fixture(tmp_path: Path):
    main = tmp_path / "main"
    main.mkdir()
    _git(main, "init", "-q")
    _git(main, "config", "user.name", "Test Author")
    _git(main, "config", "user.email", "test@example.invalid")
    _write(main, ".gitignore", "ignored/\n*.log\n")
    _write(main, "README.md", "seed\n")
    _git(main, "add", ".gitignore", "README.md")
    _git(main, "commit", "-q", "-m", "seed")
    linked = tmp_path / "linked"
    _git(main, "worktree", "add", "-q", str(linked), "-b", "wt-fixture")
    assert (linked / ".git").is_file(), "worktree fixture must carry .git as a file"
    _write(linked, "docs/wt-intended.md", "ok\n")
    _git(linked, "add", "docs/wt-intended.md")
    result = _classify(
        linked, ["docs/wt-intended.md"], intended=["docs/wt-intended.md"]
    )
    assert result.returncode == 0, result.stderr
    assert _parse_classify(result)["results"] == [
        {"path": "docs/wt-intended.md", "verdict": "intended"}
    ]
    _write(linked, "ignored/wt.log", "x\n")
    _git(linked, "add", "-f", "ignored/wt.log")
    result = _classify(linked, ["ignored/wt.log"])
    assert result.returncode == 1, result.stderr
    assert _parse_classify(result)["results"] == [
        {"path": "ignored/wt.log", "verdict": "ignored"}
    ]
    chk = _check_ignore(linked, ["ignored/wt.log"])
    assert chk.returncode == 0, chk.stderr
    assert _parse_check(chk)["results"] == [
        {"path": "ignored/wt.log", "verdict": "ignored"}
    ]


# --- C-21: exceptions, findings and degradation ----------------------------


def test_c21_exception_atomic_write_temp_cleaned_and_residue(tmp_path: Path):
    repo = _init_repo(tmp_path)
    temp_file = _write(repo, ".report.md.tmp", "partial\n")
    target = repo / "report.md"
    os.replace(str(temp_file), str(target))
    _git(repo, "add", "report.md")
    result = _classify(repo, ["report.md"], intended=["report.md"])
    assert result.returncode == 0, result.stderr
    payload = _parse_classify(result)
    assert payload["results"] == [{"path": "report.md", "verdict": "intended"}]
    assert ".report.md.tmp" not in {row["path"] for row in payload["findings"]}
    _write(repo, ".residue.md.tmp", "leftover\n")
    result = _classify(repo, [".residue.md.tmp"])
    assert result.returncode == 1, result.stderr
    assert _parse_classify(result)["results"] == [
        {"path": ".residue.md.tmp", "verdict": "unignored-undeclared"}
    ]


def test_c21_exception_library_os_temp_and_out_of_repo_rejected_as_input(tmp_path: Path):
    repo = _init_repo(tmp_path)
    with tempfile.TemporaryDirectory() as temp_dir:
        outside = Path(temp_dir) / "scratch.txt"
        outside.write_text("x\n", encoding="utf-8")
        for bad in (
            str(outside),
            "../outside.txt",
            "~/tmp/125-gitignore-discipline/probe/scratch.txt",
        ):
            result = _classify(repo, [bad])
            assert result.returncode == 2, (
                "{!r}: expected exit 2, got {} stderr={!r}".format(
                    bad, result.returncode, result.stderr
                )
            )
            stdout = result.stdout.decode("utf-8", "replace")
            assert "intended" not in stdout and "ignored-authorized" not in stdout
    result = _classify(repo, ["ignored/"])
    assert result.returncode == 2, "trailing-slash candidate path must exit 2"
    result = _classify(
        repo, ["README.md"], intended=[str(tmp_path / "outside-intended.md")]
    )
    assert result.returncode == 2, "absolute --intended path must exit 2"
    for bad in (str(tmp_path / "outside.txt"), "../outside.txt"):
        chk = _check_ignore(repo, [bad])
        assert chk.returncode == 2, "bad path {!r} must exit 2".format(bad)


def test_c21_exception_dated_record_intended_and_ignored_without_auth(tmp_path: Path):
    repo = _init_repo(tmp_path, gitignore="*.log\n")
    dated = ".specify/specs/125/test-evidence/record-2026-12-14.md"
    _write(repo, dated, "dated evidence\n")
    _git(repo, "add", dated)
    result = _classify(repo, [dated], intended=[dated])
    assert result.returncode == 0, result.stderr
    assert _parse_classify(result)["results"] == [
        {"path": dated, "verdict": "intended"}
    ]
    caught = ".specify/specs/125/test-evidence/record-2026-12-14.log"
    _write(repo, caught, "broad-pattern hit\n")
    _git(repo, "add", "-f", caught)
    result = _classify(repo, [caught], intended=[caught])
    assert result.returncode == 1, result.stderr
    assert _parse_classify(result)["results"] == [
        {"path": caught, "verdict": "ignored"}
    ]


def test_c21_exception_force_add_authorization_valid_forms(tmp_path: Path):
    repo = _init_repo(tmp_path, gitignore="ignored/\n*.secret\n")
    user_path = "ignored/authorized-by-user.txt"
    _write(repo, user_path, "x\n")
    _git(repo, "add", "-f", user_path)
    auth_user = _write_jsonl(
        tmp_path / "auth-user.jsonl",
        [_record(user_path, authority="user: approved in fixture brief item 4")],
    )
    result = _classify(repo, [user_path], authorization_file=auth_user)
    assert result.returncode == 0, result.stderr
    assert _parse_classify(result)["results"] == [
        {"path": user_path, "verdict": "ignored-authorized"}
    ]
    record_path = "notes/rulings.md"
    _write(
        repo,
        record_path,
        "# Rulings\n\n- RULING-125-FORCE-ADD: keep this ignored path\n",
    )
    rec_path = "ignored/authorized-by-record.secret"
    _write(repo, rec_path, "y\n")
    _git(repo, "add", "-f", rec_path)
    auth_rec = _write_jsonl(
        tmp_path / "auth-record.jsonl",
        [
            _record(
                rec_path,
                authority="record:notes/rulings.md#RULING-125-FORCE-ADD",
            )
        ],
    )
    result = _classify(repo, [rec_path], authorization_file=auth_rec)
    assert result.returncode == 0, result.stderr
    assert _parse_classify(result)["results"] == [
        {"path": rec_path, "verdict": "ignored-authorized"}
    ]


def test_c21_exception_authorization_invalid_forms_rejected(tmp_path: Path):
    repo = _init_repo(tmp_path, gitignore="ignored/\n")
    path = "ignored/entry.txt"
    _write(repo, path, "entry\n")
    _git(repo, "add", "-f", path)
    _write(repo, "notes/rulings.md", "# Rulings\n\n- OTHER-RULING: unrelated\n")
    missing_field = _record(path)
    del missing_field["recorded_at"]
    extra_field = _record(path)
    extra_field["extra"] = "not-allowed"
    cases = [
        ("missing-field", [missing_field]),
        ("extra-field", [extra_field]),
        ("self-authorization-agent", [_record(path, authority="agent: self-approved")]),
        ("self-authorization-self", [_record(path, authority="self")]),
        ("self-authorization-model", [_record(path, authority="model: declared")]),
        ("bad-timestamp", [_record(path, recorded_at="2026-12-14 12:00:00")]),
        ("duplicate-path", [_record(path), _record(path, reason="second")]),
        (
            "missing-record-file",
            [_record(path, authority="record:notes/missing.md#RULING-125")],
        ),
        (
            "missing-record-ruling",
            [_record(path, authority="record:notes/rulings.md#NO-SUCH-RULING")],
        ),
        ("empty-user-quote", [_record(path, authority="user:")]),
        ("empty-reason", [_record(path, reason="")]),
    ]
    for name, records in cases:
        auth = _write_jsonl(tmp_path / ("auth-{}.jsonl".format(name)), records)
        result = _classify(repo, [path], authorization_file=auth)
        assert result.returncode == 1, (
            "{}: expected exit 1 (no authorization), got {} stderr={!r}".format(
                name, result.returncode, result.stderr
            )
        )
        payload = _parse_classify(result)
        assert payload["results"] == [{"path": path, "verdict": "ignored"}], name


def test_c12_authorization_file_malformed_or_unreadable_exit_2(tmp_path: Path):
    repo = _init_repo(tmp_path)
    _write(repo, "docs/ok.md", "ok\n")
    _git(repo, "add", "docs/ok.md")
    missing = tmp_path / "does-not-exist.jsonl"
    result = _classify(
        repo, ["docs/ok.md"], intended=["docs/ok.md"], authorization_file=missing
    )
    assert result.returncode == 2, "unreadable --authorization-file must exit 2"
    malformed = tmp_path / "malformed.jsonl"
    malformed.write_text("{not valid json}\n", encoding="utf-8")
    result = _classify(
        repo, ["docs/ok.md"], intended=["docs/ok.md"], authorization_file=malformed
    )
    assert result.returncode == 2, "unparseable JSON Lines must exit 2"


def test_c21_fr016_tracked_ignored_finding_only_not_removed(tmp_path: Path):
    repo = _init_repo(tmp_path, gitignore="ignored/\n*.log\n")
    _write(repo, "config/legacy.cfg", "tracked earlier\n")
    _git(repo, "add", "config/legacy.cfg")
    _git(repo, "commit", "-q", "-m", "track legacy.cfg")
    _write(repo, ".gitignore", "ignored/\n*.log\n*.cfg\n")
    _git(repo, "commit", "-q", "-am", "ignore *.cfg")
    _write(repo, "docs/note.md", "note\n")
    _git(repo, "add", "docs/note.md")
    before = _tree_state(repo)
    result = _classify(repo, ["docs/note.md"], intended=["docs/note.md"])
    assert result.returncode == 0, result.stderr
    payload = _parse_classify(result)
    assert payload["results"] == [{"path": "docs/note.md", "verdict": "intended"}]
    assert payload["findings"] == [
        {"path": "config/legacy.cfg", "kind": "tracked-ignored"}
    ]
    assert (repo / "config/legacy.cfg").is_file(), "tracked file must not be deleted"
    assert _git(
        repo, "ls-files", "--error-unmatch", "config/legacy.cfg", check=False
    ).returncode == 0, "tracked file must remain tracked (no git rm --cached)"
    assert _tree_state(repo) == before
    result = _classify(repo, ["config/legacy.cfg"])
    assert result.returncode == 1, result.stderr
    assert _parse_classify(result)["results"] == [
        {"path": "config/legacy.cfg", "verdict": "ignored"}
    ]
    assert (repo / "config/legacy.cfg").is_file()


def test_c11_findings_outside_candidates_sorted_and_exit_unchanged(tmp_path: Path):
    repo = _init_repo(tmp_path)
    _write(repo, "stray/b_unclaimed.txt", "b\n")
    _write(repo, "stray/a_unclaimed.txt", "a\n")
    _write(repo, "docs/intended.md", "ok\n")
    _git(repo, "add", "docs/intended.md")
    result = _classify(repo, ["docs/intended.md"], intended=["docs/intended.md"])
    assert result.returncode == 0, result.stderr
    payload = _parse_classify(result)
    assert payload["results"] == [{"path": "docs/intended.md", "verdict": "intended"}]
    assert payload["findings"] == [
        {"path": "stray/a_unclaimed.txt", "kind": "untracked-unignored-outside-candidates"},
        {"path": "stray/b_unclaimed.txt", "kind": "untracked-unignored-outside-candidates"},
    ]


def test_c21_fr017_non_git_explicit_degradation(tmp_path: Path):
    plain = tmp_path / "plain"
    plain.mkdir()
    result = _check_ignore(plain, ["scratch.txt", "other.txt"])
    assert result.returncode == 2, result.stderr
    assert _parse_check(result)["results"] == [
        {"path": "scratch.txt", "verdict": "non-git"},
        {"path": "other.txt", "verdict": "non-git"},
    ]
    stderr = result.stderr.decode("utf-8", "replace")
    assert "gitignore-gate: non-git context:" in stderr, stderr
    result = _classify(plain, ["scratch.txt"])
    assert result.returncode == 2, result.stderr
    stderr = result.stderr.decode("utf-8", "replace")
    assert "non-git" in stderr, stderr
    stdout = result.stdout.decode("utf-8", "replace")
    assert "intended" not in stdout and "ignored-authorized" not in stdout, stdout


def test_c21_determinism_no_tree_mutation_and_nul_nonascii(tmp_path: Path):
    repo = _init_repo(tmp_path, gitignore="scratch dir/\n*.log\n")
    candidate = "docs/报告 final.md"
    ignored_path = "scratch dir/临时 文件.log"
    _write(repo, candidate, "hello\n")
    _git(repo, "add", candidate)
    _write(repo, ignored_path, "scratch\n")
    before = _tree_state(repo)
    intended_file = tmp_path / "intended.json"
    intended_file.write_text(
        json.dumps([candidate], ensure_ascii=False), encoding="utf-8"
    )
    result1 = _classify(
        repo, [candidate], intended_file=intended_file, use_stdin=True
    )
    result2 = _classify(
        repo, [candidate], intended_file=intended_file, use_stdin=True
    )
    assert result1.returncode == result2.returncode == 0, result1.stderr
    assert result1.stdout == result2.stdout, "two identical runs must be byte-identical"
    payload = _parse_classify(result1)
    assert payload["results"] == [{"path": candidate, "verdict": "intended"}]
    assert candidate in result1.stdout.decode("utf-8"), (
        "non-ASCII path must round-trip unescaped (ensure_ascii=False, NUL-safe stdin)"
    )
    chk = _check_ignore(repo, [ignored_path, candidate], use_stdin=True)
    assert chk.returncode == 1, chk.stderr
    assert _parse_check(chk)["results"] == [
        {"path": ignored_path, "verdict": "ignored"},
        {"path": candidate, "verdict": "not-ignored"},
    ]
    assert _tree_state(repo) == before, "gate runs must not mutate the working tree or index"


# --- C-08..C-10 interface surface ------------------------------------------


def test_c08_help_version_and_unknown_option():
    _require_gate()
    short = _run_gate("-h")
    long = _run_gate("--help")
    assert short.returncode == 0 and long.returncode == 0
    assert short.stdout == long.stdout and short.stdout.strip()
    help_text = short.stdout.decode("utf-8")
    for label in ("usage", "options", "side-effects", "exit-codes"):
        assert label in help_text, "help output missing label {!r}".format(label)
    version = _run_gate("--version")
    assert version.returncode == 0, version.stderr
    lines = version.stdout.decode("utf-8").splitlines()
    assert len(lines) == 1, "version output must be a single line: {!r}".format(version.stdout)
    match = re.match(r"^([\w.-]+\.py) (\d+)\.(\d+)\.(\d+)\s*$", lines[0])
    assert match is not None, "version line shape: {!r}".format(lines[0])
    assert match.group(1) == "gitignore-gate.py", lines[0]
    pyproject_text = PYPROJECT.read_text(encoding="utf-8")
    version_match = re.search(r'(?m)^version\s*=\s*"([^"]+)"', pyproject_text)
    assert version_match is not None
    assert lines[0].strip() == "gitignore-gate.py {}".format(version_match.group(1))
    unknown_opt = _run_gate("check-ignore", "--bogus")
    assert unknown_opt.returncode == 2, "unknown option must exit 2"
    unknown_action = _run_gate("frobnicate")
    assert unknown_action.returncode == 2, "unknown action must exit 2"


def test_c08_repo_defaults_to_cwd(tmp_path: Path):
    repo = _init_repo(tmp_path, gitignore="ignored/\n")
    _write(repo, "ignored/probe.txt", "x\n")
    result = _run_gate("check-ignore", "ignored/probe.txt", cwd=repo)
    assert result.returncode == 0, result.stderr
    assert _parse_check(result)["results"] == [
        {"path": "ignored/probe.txt", "verdict": "ignored"}
    ]


def test_c09_check_ignore_input_validation(tmp_path: Path):
    repo = _init_repo(tmp_path)
    cases = [
        (("check-ignore", "--repo", str(repo)), b""),
        (("check-ignore", "--repo", str(repo), "--stdin"), b""),
        (("check-ignore", "--repo", str(repo), "--stdin", "src/a.py"), b"src/a.py\x00"),
        (("check-ignore", "--repo", str(repo), "/abs/path.txt"), b""),
        (("check-ignore", "--repo", str(repo), "../outside.txt"), b""),
        (("check-ignore", "--repo", str(repo), "--stdin"), b"\x00"),
    ]
    for args, data in cases:
        result = _run_gate(*args, input_bytes=data)
        assert result.returncode == 2, (
            "expected exit 2 for {!r} data={!r}; got {} stderr={!r}".format(
                args, data, result.returncode, result.stderr
            )
        )


def test_c10_classify_input_validation(tmp_path: Path):
    repo = _init_repo(tmp_path)
    _write(repo, "docs/ok.md", "ok\n")
    _git(repo, "add", "docs/ok.md")
    cases = [
        (("classify", "--repo", str(repo)), b""),
        (("classify", "--repo", str(repo), "--stdin"), b""),
        (("classify", "--repo", str(repo), "--stdin", "docs/ok.md"), b"docs/ok.md\x00"),
        (("classify", "--repo", str(repo), "ignored/"), b""),
        (
            (
                "classify",
                "--repo",
                str(repo),
                "--intended",
                "/abs/intended.md",
                "docs/ok.md",
            ),
            b"",
        ),
        (
            (
                "classify",
                "--repo",
                str(repo),
                "--intended",
                "../intended.md",
                "docs/ok.md",
            ),
            b"",
        ),
    ]
    for args, data in cases:
        result = _run_gate(*args, input_bytes=data)
        assert result.returncode == 2, (
            "expected exit 2 for {!r} data={!r}; got {} stderr={!r}".format(
                args, data, result.returncode, result.stderr
            )
        )


# --- C-21 structure assertions ---------------------------------------------


def test_structure_constitution_principle_both_sides():
    template_text = CONSTITUTION_TEMPLATE.read_text(encoding="utf-8")
    live_text = CONSTITUTION_LIVE.read_text(encoding="utf-8")
    template_block = _principle_block(template_text, TITLE)
    live_block = _principle_block(live_text, TITLE)
    assert template_block.splitlines()[0] == "### XXV. " + TITLE, (
        "template principle numeral must be XXV: {!r}".format(template_block.splitlines()[0])
    )
    assert live_block.splitlines()[0] == "### XXVI. " + TITLE, (
        "live principle numeral must be XXVI: {!r}".format(live_block.splitlines()[0])
    )
    _check_principle_structure(template_block, TITLE)
    _check_principle_structure(live_block, TITLE)
    for label, block in (("template", template_block), ("live", live_block)):
        flat = _flat(block)
        lower = flat.lower()
        assert "`.gitignore`" in flat, "{}: .gitignore authority missing".format(label)
        assert "authoritative carrier" in lower, label
        assert "ignore layer" in lower, label
        assert "git check-ignore" in lower, label
        assert "MUST NOT create" in flat, label
        assert "intended deliverable" in lower, label
        assert "closed exception set" in lower, label
        assert "before the first write" in lower, label
        assert "before staging" in lower, label
        assert "path" in lower and "reason" in lower, label
        assert "confirmation-gates.md" in flat, label
        assert "cleanup" in lower, label
        assert ".specify/shared/guidelines/gitignore-discipline.md" in flat, label
        assert "referenced, not restated" in lower, label
        assert "MUST NOT justify" in flat and "daemon" in lower and "linter" in lower, label
        assert not any(line.lstrip().startswith("|") for line in block.splitlines()), (
            "{}: principle block must not carry an owner-page rule table".format(label)
        )
        for key in EXCEPTION_KEYS:
            assert key not in block, (
                "{}: principle block must not enumerate exception key {!r}".format(label, key)
            )
    blocking_re = _blocking_re()
    hits = []
    for lineno, line in enumerate(template_block.splitlines(), 1):
        hits.extend("L{0}:{1!r}".format(lineno, m.group(0)) for m in blocking_re.finditer(line))
    assert not hits, "template principle trips BLOCKING_RE: {}".format(hits)
    head = "\n".join(live_text.splitlines()[:40])
    assert "Sync Impact Report" in head, "live Sync Impact Report must be prepended"
    assert re.search(r"Version change: 1\.22\.0 → 1\.23\.0", head), head
    assert "Added principles:" in head and "Gitignore Discipline" in head
    assert re.search(r"\*\*Version\*\*:\s*1\.23\.0\b", live_text), "live version must be 1.23.0"
    assert re.search(r"\*\*Last Amended\*\*:\s*2026-12-14\b", live_text), (
        "live Last Amended must be 2026-12-14"
    )


def test_structure_instructions_section_both_sides():
    template_text = INSTRUCTIONS_TEMPLATE.read_text(encoding="utf-8")
    live_text = INSTRUCTIONS_LIVE.read_text(encoding="utf-8")
    blocking_re = _blocking_re()
    for label, text in (("template", template_text), ("live", live_text)):
        headings = [line for line in text.splitlines() if line.startswith("## ")]
        assert SECTION_HEADING in headings, (
            "artifact missing: {!r} section has not landed in {} instructions".format(
                SECTION_HEADING, label
            )
        )
        assert headings.count(SECTION_HEADING) == 1, label
        assert headings.index("## Temporary Directory Discipline") < headings.index(
            SECTION_HEADING
        ) < headings.index("## Script Interface Contract"), (
            "{}: new section must sit after Temporary Directory Discipline and before "
            "Script Interface Contract".format(label)
        )
        body = _section_body(text, SECTION_HEADING)
        for token in STAGE_TOKENS:
            assert token in body, "{}: missing stage token {!r}".format(label, token)
        for pointer in REQUIRED_POINTERS:
            assert pointer in body, "{}: missing pointer {!r}".format(label, pointer)
        for pointer_file in POINTER_FILES:
            assert _pointer_resolves(pointer_file), (
                "{0}: pointer {1!r} does not resolve".format(label, pointer_file)
            )
        assert "/speckit.implement" in body and "/speckit.review" in body, (
            "{}: phase commands pointer missing".format(label)
        )
        assert body.count("/speckit.") >= 4, label
        hits = []
        for lineno, line in enumerate(body.splitlines(), 1):
            hits.extend(
                "L{0}:{1!r}".format(lineno, m.group(0)) for m in blocking_re.finditer(line)
            )
        assert not hits, "{}: section trips BLOCKING_RE: {}".format(label, hits)
        if OWNER.is_file():
            owner_headings = [
                line.strip()
                for line in OWNER.read_text(encoding="utf-8").splitlines()
                if line.startswith("## ")
            ]
            copied = [h for h in owner_headings if h in body]
            assert not copied, "{}: section copies owner headings {}".format(label, copied)
    template_headings = set(re.findall(r"(?m)^## .+$", template_text))
    live_headings = set(re.findall(r"(?m)^## .+$", live_text))
    missing = sorted(template_headings - live_headings)
    assert not missing, "live instructions missing template headings: {}".format(missing)
    assert "## Recurring Operational Lessons" in live_headings
    generator_text = GENERATOR.read_text(encoding="utf-8")
    budget_match = re.search(r"INSTRUCTIONS_BUDGET_BYTES=(\d+)", generator_text)
    assert budget_match is not None, "cannot read INSTRUCTIONS_BUDGET_BYTES from generator"
    budget = int(budget_match.group(1))
    assert len(live_text.encode("utf-8")) < budget, (
        "live instructions {} bytes exceeds budget {}".format(
            len(live_text.encode("utf-8")), budget
        )
    )
    assert len(template_text.encode("utf-8")) < budget, (
        "template instructions {} bytes exceeds budget {}".format(
            len(template_text.encode("utf-8")), budget
        )
    )


def test_structure_artifact_commit_pointer_line():
    assert ARTIFACT_COMMIT.is_file(), (
        "artifact missing: shared/workflow/artifact-commit-step.md"
    )
    text = ARTIFACT_COMMIT.read_text(encoding="utf-8")
    headings = re.findall(r"(?m)^## .+$", text)
    assert headings == [
        "## The step",
        "## Boundaries",
        "## The `## Close-out` step",
        "## Why a shared owner rather than five copies",
    ], "artifact-commit-step heading sequence changed: {!r}".format(headings)
    body = _section_body(text, "## The step")
    lines = body.splitlines()
    pointer_hits = [
        index
        for index, line in enumerate(lines)
        if "guidelines/gitignore-discipline.md" in line
        and "gitignore-gate.py" in line
        and "classify" in line
    ]
    assert len(pointer_hits) == 1, (
        "artifact missing: expected exactly one pointer line (owner page + "
        "`gitignore-gate.py classify`) before numbered step 1; got {!r}".format(pointer_hits)
    )
    step_one = next(
        (
            index
            for index, line in enumerate(lines)
            if line.startswith("1. **Commit the artifact")
        ),
        None,
    )
    assert step_one is not None, "numbered step 1 missing from `## The step`"
    assert pointer_hits[0] < step_one, "pointer line must precede numbered step 1"
    flat = _flat(body)
    for phrase in (
        "Stage by explicit path; never `git add -A`",
        "Run the deletion-surface audit first",
        "Message shape** follows",
        "Do not commit another command's artifacts",
        "**Approval routing** follows",
    ):
        assert phrase in flat, "existing step text changed; missing {!r}".format(phrase)


def test_structure_owner_page_mirror_byte_identical():
    assert OWNER.is_file(), (
        "artifact missing: owner page shared/guidelines/gitignore-discipline.md "
        "has not landed yet"
    )
    assert OWNER_MIRROR.is_file(), (
        "artifact missing: owner page runtime mirror "
        ".specify/shared/guidelines/gitignore-discipline.md (sync-mirrors.py --write)"
    )
    assert OWNER.read_bytes() == OWNER_MIRROR.read_bytes(), (
        "owner page and its .specify/ mirror must be byte-identical"
    )


def test_structure_owner_definition_point_osot():
    assert OWNER.is_file(), (
        "artifact missing: owner page shared/guidelines/gitignore-discipline.md "
        "has not landed yet"
    )
    owner_text = OWNER.read_text(encoding="utf-8")
    owner_lines = owner_text.splitlines()
    owner_headings = [line.strip() for line in owner_lines if line.startswith("## ")]
    assert owner_headings, "owner page carries no `##` section headings"
    head_raw = "\n".join(owner_lines[:25])
    head_lower = head_raw.lower()
    assert "唯一真源" in head_raw and (
        "source of truth" in head_lower or "single source" in head_lower
    ), "owner page must open with a bilingual single-source-of-truth declaration"
    surfaces = [
        CONSTITUTION_TEMPLATE,
        CONSTITUTION_LIVE,
        INSTRUCTIONS_TEMPLATE,
        INSTRUCTIONS_LIVE,
    ] + list(EXISTING_OWNERS)
    hits = []
    definition_points = 0
    for path in [OWNER] + [p for p in surfaces if p.is_file()]:
        lines = {line.strip() for line in path.read_text(encoding="utf-8").splitlines()}
        present = [h for h in owner_headings if h in lines]
        if present and path == OWNER:
            definition_points += 1
        elif present:
            hits.append((path.relative_to(REPO_ROOT).as_posix(), present))
    assert hits == [], (
        "owner `##` headings copied into projection/existing-owner surfaces: {}".format(hits)
    )
    assert definition_points == 1, (
        "rule-body definition point count must be 1, got {}".format(definition_points)
    )
    anchors = {
        EXISTING_OWNERS[0]: ("## 1. 允许的落点", "## 3. 写入前检查"),
        EXISTING_OWNERS[1]: ("## 1. Naming rules", "## 4. Temporary directories"),
        EXISTING_OWNERS[2]: ("## 两级判据", "## 存疑从严"),
        EXISTING_OWNERS[3]: ("## The step", "## Boundaries"),
    }
    for path, expected in anchors.items():
        text = path.read_text(encoding="utf-8")
        for heading in expected:
            assert heading in text, (
                "existing owner {} lost its existing section {!r}".format(path.name, heading)
            )
