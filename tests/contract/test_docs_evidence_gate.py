"""Contract guard for Feature 129 Docs Evidence Gate（文档证据门禁）.

Owns the C-25(a)-(h) deterministic guard coverage declared by
``.specify/specs/129-docs-evidence-gate/contracts/dual-identity-and-guards.contract.md``:

* (a) inline-code marker red/green — prose view before marker detection, existing
      five evidence rules preserved, backticked ``source:`` values intact;
* (b) untracked baseline — HEAD date fresh pass / stale ``as-of-stale`` / non-git
      and unborn explicit ``not-evaluated`` / same-day before-after-commit parity;
* (c) pointer-only commit — content -> pointer-only -> content sequence plus the
      conservative cases (first commit, whitespace-only, mixed pointer+content);
* (d) docs-utils validate baseline classification and lifecycle — known / new /
      identity-change / stale / missing-malformed input errors and the explicit
      ``update-baseline`` added / removed / retained / note / idempotence surface;
* (e) gate-then-commit end-to-end including stale / malformed / new-violation legs;
* (f) both scripts' CLI contract — ``-h`` / ``--help`` zero side effects,
      ``--version`` single-line identity, undeclared options rejected (including
      after ``--``), new flags/action advertised and accepted;
* (g) OSOT definition-point counts — rule sentences only in
      ``shared/workflow/expression-gates.md``; validate schema/flags only on the
      docs-utils side;
* (h) mirror parity and dual-shape execution.

Tests are deterministic, network-free, and run through the repository's single
test entry (``scripts/bash/run-tests.sh``). Fixtures use pytest ``tmp_path`` with
``git init`` and explicit ``-c user.email`` / ``-c user.name``; the existing root
conftest neutralizes ``GIT_CONFIG_GLOBAL`` / ``GIT_CONFIG_SYSTEM``.

Red-first discipline (Constitution IV): every assertion fails with a clear
message when the new behaviour is absent; no import / regex / fixture errors.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
CHECKER = REPO_ROOT / "scripts" / "python" / "doc-consistency-check.py"
CHECKER_MIRROR = REPO_ROOT / ".specify" / "scripts" / "python" / "doc-consistency-check.py"
DOCS_UTILS = REPO_ROOT / "skills" / "external" / "create-docs" / "scripts" / "docs-utils.py"
DOCS_UTILS_MIRROR = REPO_ROOT / ".specify" / "skills" / "create-docs" / "scripts" / "docs-utils.py"
EXPRESSION_GATES = REPO_ROOT / "shared" / "workflow" / "expression-gates.md"
EXPRESSION_GATES_MIRROR = REPO_ROOT / ".specify" / "shared" / "workflow" / "expression-gates.md"
ENGINE_INVOCATIONS = REPO_ROOT / "skills" / "external" / "create-docs" / "references" / "engine-invocations.md"
ENGINE_INVOCATIONS_MIRROR = REPO_ROOT / ".specify" / "skills" / "create-docs" / "references" / "engine-invocations.md"
SYNC_MIRRORS = REPO_ROOT / "scripts" / "python" / "sync-mirrors.py"
CONTRACTS_DIR = REPO_ROOT / ".specify" / "specs" / "129-docs-evidence-gate" / "contracts"

DAY = "2020-01-01"
PREV_DAY = "2019-12-31"
ASOF_MID = "2020-01-05"
LATER_DAY = "2020-01-10"
EVEN_LATER_DAY = "2020-01-20"

DEFAULT_BASELINE_REL = "docs/.speckit/validate-baseline.json"

EVIDENCE_RULES = (
    "grade-asof-unpaired",
    "grade-invalid",
    "as-of-malformed",
    "as-of-stale",
    "source-missing",
)
VERIFY_JSON_KEYS = {
    "action", "checked_at", "scope", "faces",
    "findings", "count_check", "degradations",
}
DEGRADATION_KEYS = {"face", "status", "path", "line", "reason"}
BASELINE_ENTRY_KEYS = {"kind", "path", "detail", "note"}
BASELINE_OBJECT_KEYS = {"path", "known", "new", "stale", "counts"}
UPDATE_BASELINE_KEYS = {"path", "added", "removed", "retained"}
EXISTING_ACTIONS = (
    "scan", "expire", "clean", "archive-check", "stats", "validate",
    "fix-links", "audit", "obligation",
)
OWNER_SOURCE_DIRS = ("shared", "skills/external", "skills/internal", "scripts", "templates", "agents")


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #
def _run(script: Path, *args: str, cwd: Path | None = None) -> subprocess.CompletedProcess:
    assert script.is_file(), "subject script missing: %s" % script
    return subprocess.run(
        [sys.executable, str(script), *args],
        cwd=str(cwd) if cwd is not None else None,
        capture_output=True,
        text=True,
    )


def _json(proc: subprocess.CompletedProcess, context: str = "") -> dict:
    text = proc.stdout.strip()
    assert text, "expected a JSON document on stdout%s; stderr=%r" % (
        (" (" + context + ")") if context else "", proc.stderr[-600:]
    )
    try:
        payload = json.loads(text)
    except ValueError as exc:
        raise AssertionError(
            "stdout is not JSON%s: %s; head=%r" % (
                (" (" + context + ")") if context else "", exc, text[:400]
            )
        ) from exc
    assert isinstance(payload, dict), "expected a JSON object, got %r" % (type(payload),)
    return payload


def _write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _git(repo: Path, *args: str, date: str | None = None) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    if date is not None:
        env["GIT_AUTHOR_DATE"] = date + "T12:00:00+00:00"
        env["GIT_COMMITTER_DATE"] = date + "T12:00:00+00:00"
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        env=env,
    )
    assert proc.returncode == 0, "git %r failed: %s%s" % (
        args, proc.stdout, proc.stderr
    )
    return proc


def _git_init(repo: Path) -> Path:
    repo.mkdir(parents=True, exist_ok=True)
    _git(repo, "init", "-q")
    return repo


def _commit(repo: Path, message: str, date: str = DAY) -> None:
    _git(repo, "add", "-A")
    _git(
        repo,
        "-c", "user.email=guard@example.invalid",
        "-c", "user.name=guard",
        "commit", "-q", "-m", message,
        date=date,
    )


def _repo_with_head(base: Path, date: str = DAY) -> Path:
    repo = _git_init(base)
    _write(repo / "seed.txt", "seed\n")
    _commit(repo, "seed", date=date)
    return repo


def _doc_text(lines: list[str]) -> str:
    return "# Fixture\n\n" + "\n".join(lines) + "\n"


def _annotation(as_of: str = DAY, grade: str = "实测",
                source: str = "`pytest -q` exit 0") -> str:
    return "断言（证据：%s，as-of %s，source: %s）。" % (grade, as_of, source)


def _repo_with_doc(base: Path, lines: list[str], date: str = DAY,
                   name: str = "doc.md") -> tuple[Path, Path]:
    repo = _git_init(base)
    doc = _write(repo / name, _doc_text(lines))
    _commit(repo, "initial content", date=date)
    return repo, doc


def _verify(doc: Path, *extra: str, cwd: Path | None = None,
            checker: Path | None = None) -> tuple[subprocess.CompletedProcess, dict]:
    script = checker or CHECKER
    proc = _run(
        script,
        "--action", "verify",
        "--path", str(doc),
        "--faces", "evidence",
        "--format", "json",
        *extra,
        cwd=cwd,
    )
    payload = _json(proc, "verify evidence") if proc.stdout.strip() else {}
    return proc, payload


def _rule_names(payload: dict) -> list:
    findings = payload.get("findings") or []
    return [item.get("rule") for item in findings]


def _finding_set(payload: dict) -> tuple:
    findings = payload.get("findings") or []
    return tuple(sorted(
        (item.get("rule"), item.get("path"), item.get("line")) for item in findings
    ))


def _degradation_set(payload: dict) -> tuple:
    degradations = payload.get("degradations") or []
    return tuple(sorted(
        (item.get("status"), item.get("path"), item.get("line"), item.get("reason"))
        for item in degradations
    ))


def _reading(proc: subprocess.CompletedProcess, payload: dict) -> tuple:
    return (
        proc.returncode,
        (payload.get("faces") or {}).get("evidence"),
        _finding_set(payload),
        _degradation_set(payload),
    )


def _docs_root(base: Path) -> Path:
    """A deterministic docs space with three violations.

    * ``DESIGN.md`` (root) -> ``reserved-name-misuse``
    * ``docs/guide.md`` -> ``broken-link`` (``missing.md``)
    * ``docs/notes/bad.md`` -> ``note-frontmatter`` (missing frontmatter)
    """
    root = base / "root"
    _write(root / "DESIGN.md", "# Design\n")
    _write(root / "docs" / "guide.md", "# Guide\n\n[x](missing.md)\n")
    _write(root / "docs" / "notes" / "bad.md", "# Bad note\n")
    return root


def _baseline_path(root: Path) -> Path:
    return root / "docs" / ".speckit" / "validate-baseline.json"


def _tree_file_map(root: Path, exclude: set[str] | None = None) -> dict:
    exclude = exclude or set()
    mapping = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if rel in exclude:
            continue
        mapping[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return mapping


def _assert_no_success_json(proc: subprocess.CompletedProcess, context: str) -> None:
    text = proc.stdout.strip()
    assert text == "" or not text.startswith("{") or (
        "violations" not in text and "entries" not in text
    ), "%s: input error must not emit a success JSON payload; stdout=%r" % (
        context, proc.stdout[:400]
    )


def _input_error_prefix_on_stderr(proc: subprocess.CompletedProcess) -> bool:
    return any(
        line.strip().startswith("docs-utils: input error:")
        for line in proc.stderr.splitlines()
    )


def _owner_surface_files() -> list[Path]:
    files = []
    for rel in OWNER_SOURCE_DIRS:
        base = REPO_ROOT / rel
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file():
                continue
            if "__pycache__" in path.parts:
                continue
            if path.suffix in (".md", ".py", ".sh"):
                files.append(path)
    return files


# --------------------------------------------------------------------------- #
# C-25(a) — inline-code marker red/green
# --------------------------------------------------------------------------- #
def test_c25a_inline_code_only_marker_produces_no_finding(tmp_path: Path):
    doc = _write(
        tmp_path / "inline.md",
        "# Fixture\n\n"
        "单反引号 `证据：` 只是语法示例。\n"
        "半角 `证据:` 也只是示例。\n"
        "多反引号 ``证据：实测`` 与 ```证据:``` 仍只是示例。\n",
    )
    proc, payload = _verify(doc)
    assert proc.returncode == 0, (
        "inline-code-only markers must not be judged as annotated assertions: rc=%d stdout=%r"
        % (proc.returncode, proc.stdout[:600])
    )
    assert (payload.get("faces") or {}).get("evidence") == "pass", (
        "evidence face must be pass for inline-code-only markers: %r" % (payload.get("faces"),)
    )
    assert payload.get("findings") == [], (
        "inline-code-only markers must produce zero findings, got %r" % _rule_names(payload)
    )
    assert payload.get("degradations") == [], (
        "inline-code-only markers must not degrade: %r" % (payload.get("degradations"),)
    )


def test_c25a_prose_marker_existing_rules_fire(tmp_path: Path):
    repo, doc = _repo_with_doc(
        tmp_path / "repo",
        [
            "未成组：证据：实测，source: echo ok。",
            "非法等级：证据：猜测，as-of 2020-01-01，source: echo ok。",
            "畸形日期：证据：实测，as-of 2020/01/01，source: echo ok。",
            "缺来源：证据：实测，as-of 2020-01-01。",
            "过期：证据：实测，as-of 2019-12-31，source: echo ok。",
        ],
        date=DAY,
    )
    proc, payload = _verify(doc, cwd=repo)
    assert proc.returncode == 1, "prose-marker violations must fail the evidence face"
    rules = set(_rule_names(payload))
    for rule in EVIDENCE_RULES:
        assert rule in rules, "existing evidence rule %r must still fire; got %r" % (
            rule, sorted(r for r in rules if r)
        )


def test_c25a_backticked_source_value_is_parsed_intact(tmp_path: Path):
    repo, doc = _repo_with_doc(
        tmp_path / "repo",
        ["完整标注：" + _annotation(DAY)],
        date=DAY,
    )
    proc, payload = _verify(doc, cwd=repo)
    assert proc.returncode == 0, (
        "a legitimate annotation with backticked source must pass: rc=%d findings=%r"
        % (proc.returncode, _rule_names(payload))
    )
    assert (payload.get("faces") or {}).get("evidence") == "pass"
    assert payload.get("findings") == []
    assert payload.get("degradations") == []


def test_c25a_prose_offset_after_earlier_inline_code_marker(tmp_path: Path):
    repo, doc = _repo_with_doc(
        tmp_path / "repo",
        ["语法示例 `证据：` 之后才是真断言（证据：实测，as-of 2020-01-01，source: `pytest -q` exit 0）。"],
        date=DAY,
    )
    proc, payload = _verify(doc, cwd=repo)
    assert proc.returncode == 0, (
        "the prose marker offset must drive field parsing; inline-code marker earlier in "
        "the line must not poison grade/source: rc=%d findings=%r"
        % (proc.returncode, _rule_names(payload))
    )
    assert (payload.get("faces") or {}).get("evidence") == "pass"
    assert "source-missing" not in _rule_names(payload)
    assert "grade-invalid" not in _rule_names(payload)


# --------------------------------------------------------------------------- #
# C-25(b) — untracked baseline boundaries
# --------------------------------------------------------------------------- #
def test_c25b_untracked_fresh_passes_with_head_baseline(tmp_path: Path):
    repo = _repo_with_head(tmp_path / "repo", date=DAY)
    doc = _write(repo / "newdoc.md", _doc_text([_annotation(DAY)]))
    os.utime(doc, (0, 0))
    proc, payload = _verify(doc, cwd=repo)
    assert proc.returncode == 0, (
        "an untracked fresh annotation must pass against the HEAD date, not filesystem "
        "mtime: rc=%d findings=%r degradations=%r"
        % (proc.returncode, _rule_names(payload), payload.get("degradations"))
    )
    assert (payload.get("faces") or {}).get("evidence") == "pass"
    assert payload.get("findings") == []
    assert payload.get("degradations") == []

    _git(repo, "add", "newdoc.md")
    staged_proc, staged_payload = _verify(doc, cwd=repo)
    assert staged_proc.returncode == 0, (
        "a staged-uncommitted path also has no commit history and must use the HEAD date: "
        "rc=%d findings=%r degradations=%r"
        % (staged_proc.returncode, _rule_names(staged_payload),
           staged_payload.get("degradations"))
    )
    assert (staged_payload.get("faces") or {}).get("evidence") == "pass"


def test_c25b_untracked_stale_reports_as_of_stale(tmp_path: Path):
    repo = _repo_with_head(tmp_path / "repo", date=DAY)
    doc = _write(repo / "newdoc.md", _doc_text([_annotation(PREV_DAY)]))
    proc, payload = _verify(doc, cwd=repo)
    assert proc.returncode == 1, "an untracked stale annotation must fail the evidence face"
    assert "as-of-stale" in _rule_names(payload), (
        "as-of %s earlier than HEAD date %s must report as-of-stale, got %r"
        % (PREV_DAY, DAY, _rule_names(payload))
    )
    assert (payload.get("faces") or {}).get("evidence") == "fail"
    assert payload.get("degradations") == [], (
        "a git worktree path with HEAD date must not degrade to not-evaluated"
    )


def test_c25b_non_git_stays_not_evaluated(tmp_path: Path):
    doc = _write(tmp_path / "plain" / "doc.md", _doc_text([_annotation()]))
    proc, payload = _verify(doc)
    assert proc.returncode == 1, "non-git degraded evidence is never a pass"
    assert (payload.get("faces") or {}).get("evidence") == "not-evaluated", (
        "outside git the evidence face must stay not-evaluated: %r" % (payload.get("faces"),)
    )
    degradations = payload.get("degradations") or []
    assert degradations, "not-evaluated requires an explicit degradation record"
    for record in degradations:
        assert set(record.keys()) == DEGRADATION_KEYS, (
            "degradation record shape must stay face/status/path/line/reason, got %r"
            % sorted(record.keys())
        )
        assert record.get("status") == "not-evaluated"
        assert isinstance(record.get("reason"), str) and record["reason"].strip(), (
            "degradation reason must be a non-empty string"
        )
    lenient, lenient_payload = _verify(doc, "--allow-degraded")
    assert lenient.returncode == 0, "--allow-degraded is the sole explicit relaxation"
    assert (lenient_payload.get("faces") or {}).get("evidence") == "not-evaluated"


def test_c25b_unborn_head_stays_not_evaluated(tmp_path: Path):
    repo = _git_init(tmp_path / "unborn")
    doc = _write(repo / "doc.md", _doc_text([_annotation()]))
    proc, payload = _verify(doc, cwd=repo)
    assert proc.returncode == 1, "an unborn HEAD repo must not pass evidence"
    assert (payload.get("faces") or {}).get("evidence") == "not-evaluated", (
        "unborn HEAD must stay not-evaluated: %r" % (payload.get("faces"),)
    )
    degradations = payload.get("degradations") or []
    assert degradations and all(
        set(record.keys()) == DEGRADATION_KEYS and record.get("reason")
        for record in degradations
    ), "unborn HEAD degradation must carry a non-empty reason and the five-field shape"


def test_c25b_same_day_before_after_commit_parity(tmp_path: Path):
    repo = _repo_with_head(tmp_path / "repo", date=DAY)
    doc = _write(repo / "newdoc.md", _doc_text([_annotation(DAY)]))
    pre_proc, pre_payload = _verify(doc, cwd=repo)
    pre_reading = _reading(pre_proc, pre_payload)
    assert pre_reading[0] == 0 and pre_reading[1] == "pass", (
        "pre-commit untracked gate must pass; got %r" % (pre_reading,)
    )
    _commit(repo, "content", date=DAY)
    post_proc, post_payload = _verify(doc, cwd=repo)
    post_reading = _reading(post_proc, post_payload)
    assert post_reading[0] == 0 and post_reading[1] == "pass", (
        "post-commit gate must still pass on the same day; got %r" % (post_reading,)
    )
    assert pre_reading == post_reading, (
        "same-day before/after-commit readings must be identical: pre=%r post=%r"
        % (pre_reading, post_reading)
    )


# --------------------------------------------------------------------------- #
# C-25(c) — pointer-only vs content commits
# --------------------------------------------------------------------------- #
def test_c25c_content_pointer_content_sequence(tmp_path: Path):
    repo = _git_init(tmp_path / "repo")
    lines = [
        _annotation(ASOF_MID),
        "参考：[详情](docs/a.md)",
    ]
    doc = _write(repo / "doc.md", _doc_text(lines))
    _commit(repo, "content", date=DAY)
    p1, pay1 = _verify(doc, cwd=repo)
    assert p1.returncode == 0 and (pay1.get("faces") or {}).get("evidence") == "pass", (
        "content commit %s is the baseline; as-of %s must pass; findings=%r"
        % (DAY, ASOF_MID, _rule_names(pay1))
    )

    _write(doc, _doc_text([lines[0], "参考：[详情](docs/b.md)"]))
    _commit(repo, "pointer only", date=LATER_DAY)
    p2, pay2 = _verify(doc, cwd=repo)
    assert p2.returncode == 0, (
        "a pointer-only commit must not reset the as-of baseline: rc=%d findings=%r"
        % (p2.returncode, _rule_names(pay2))
    )
    assert (pay2.get("faces") or {}).get("evidence") == "pass"
    assert "as-of-stale" not in _rule_names(pay2), (
        "pointer-only commit must not make the earlier as-of stale"
    )

    changed = [
        "修订" + _annotation(ASOF_MID),
        "参考：[详情](docs/b.md)",
    ]
    _write(doc, _doc_text(changed))
    _commit(repo, "content change", date=EVEN_LATER_DAY)
    p3, pay3 = _verify(doc, cwd=repo)
    assert p3.returncode == 1, "a later content commit must advance the baseline"
    assert "as-of-stale" in _rule_names(pay3), (
        "as-of %s earlier than the new content commit %s must report as-of-stale, got %r"
        % (ASOF_MID, EVEN_LATER_DAY, _rule_names(pay3))
    )


def test_c25c_first_commit_is_content_baseline(tmp_path: Path):
    repo = _git_init(tmp_path / "repo")
    doc = _write(repo / "doc.md", _doc_text([_annotation(PREV_DAY)]))
    _commit(repo, "first commit", date=DAY)
    proc, payload = _verify(doc, cwd=repo)
    assert proc.returncode == 1, (
        "the first commit is a content commit and its %%cs is the baseline"
    )
    assert "as-of-stale" in _rule_names(payload), (
        "as-of %s earlier than first commit date %s must be stale, got %r"
        % (PREV_DAY, DAY, _rule_names(payload))
    )


def test_c25c_whitespace_only_change_is_content(tmp_path: Path):
    repo = _git_init(tmp_path / "repo")
    base_lines = [_annotation(ASOF_MID), "参考：[详情](docs/a.md)"]
    doc = _write(repo / "doc.md", _doc_text(base_lines))
    _commit(repo, "content", date=DAY)
    _write(doc, _doc_text(base_lines) + "\n")
    _commit(repo, "whitespace only", date=LATER_DAY)
    proc, payload = _verify(doc, cwd=repo)
    assert proc.returncode == 1, (
        "a whitespace-only change has no pointer token change and must be treated as "
        "content (baseline advances)"
    )
    assert "as-of-stale" in _rule_names(payload), (
        "conservative classification must advance the baseline to %s; findings=%r"
        % (LATER_DAY, _rule_names(payload))
    )


def test_c25c_mixed_pointer_and_content_is_content(tmp_path: Path):
    repo = _git_init(tmp_path / "repo")
    doc = _write(
        repo / "doc.md",
        _doc_text([_annotation(ASOF_MID), "参考：[详情](docs/a.md)"]),
    )
    _commit(repo, "content", date=DAY)
    _write(
        doc,
        _doc_text([
            _annotation(ASOF_MID),
            "参考：[详情](docs/b.md)",
            "补充内容",
        ]),
    )
    _commit(repo, "mixed", date=LATER_DAY)
    proc, payload = _verify(doc, cwd=repo)
    assert proc.returncode == 1, "mixed pointer+content change is a content commit"
    assert "as-of-stale" in _rule_names(payload), (
        "mixed change must advance the baseline to %s; findings=%r"
        % (LATER_DAY, _rule_names(payload))
    )


# --------------------------------------------------------------------------- #
# C-25(d) — validate baseline classification and lifecycle
# --------------------------------------------------------------------------- #
def test_c25d_default_validate_unchanged_and_ignores_baseline_file(tmp_path: Path):
    root = _docs_root(tmp_path)
    proc = _run(DOCS_UTILS, "--action", "validate", "--root", str(root))
    assert proc.returncode == 1, "default validate with violations must exit 1"
    first = _json(proc, "default validate")
    assert set(first.keys()) == {"violations"}, (
        "default validate output keys must stay exactly {violations}: %r" % sorted(first.keys())
    )
    assert not _baseline_path(root).exists(), (
        "default validate must not create or probe any baseline file"
    )

    _write(
        _baseline_path(root),
        json.dumps(
            {"entries": [dict(item, note="snap") for item in first["violations"]]},
            ensure_ascii=False, indent=2,
        ) + "\n",
    )
    baseline_bytes = _baseline_path(root).read_bytes()
    again = _run(DOCS_UTILS, "--action", "validate", "--root", str(root))
    assert again.returncode == 1
    second = _json(again, "default validate with baseline present")
    assert set(second.keys()) == {"violations"}, (
        "default validate must not auto-load the baseline file"
    )
    assert second == first, "default validate output must stay byte-identical"
    assert _baseline_path(root).read_bytes() == baseline_bytes, (
        "validate must stay read-only"
    )


def test_c25d_update_baseline_initial_freeze(tmp_path: Path):
    root = _docs_root(tmp_path)
    before_files = set(_tree_file_map(root).keys())
    proc = _run(
        DOCS_UTILS, "--action", "update-baseline",
        "--root", str(root), "--note", "upstream snapshot",
    )
    assert proc.returncode == 0, (
        "update-baseline must be an accepted action: rc=%d stderr=%r"
        % (proc.returncode, proc.stderr[-400:])
    )
    out = _json(proc, "update-baseline initial")
    assert set(out.keys()) == UPDATE_BASELINE_KEYS, (
        "update-baseline output keys must be path/added/removed/retained, got %r"
        % sorted(out.keys())
    )
    assert out["path"] == DEFAULT_BASELINE_REL, (
        "default baseline display path must be root-relative POSIX, got %r" % (out["path"],)
    )
    assert out["removed"] == [] and out["retained"] == [], (
        "first freeze has no removed or retained entries"
    )
    assert len(out["added"]) == 3, (
        "initial freeze must add the three fixture violations, got %r" % (out["added"],)
    )
    assert {entry["kind"] for entry in out["added"]} == {
        "reserved-name-misuse", "broken-link", "note-frontmatter",
    }
    for entry in out["added"]:
        assert set(entry.keys()) == BASELINE_ENTRY_KEYS, (
            "baseline entry keys must be kind/path/detail/note, got %r" % sorted(entry.keys())
        )
        assert entry["kind"] and entry["path"] and entry["detail"]
        assert entry["note"] == "upstream snapshot"

    baseline = _baseline_path(root)
    assert baseline.is_file(), "update-baseline must write the default baseline file"
    raw = baseline.read_text(encoding="utf-8")
    assert raw.endswith("\n"), "baseline file must end with a trailing newline"
    stored = json.loads(raw)
    assert set(stored.keys()) == {"entries"}, (
        "baseline store top level must have exactly the entries key"
    )
    assert stored["entries"] == out["added"], (
        "written entries must match the reported added list"
    )
    assert raw == json.dumps(stored, ensure_ascii=False, indent=2) + "\n", (
        "baseline serialization must be canonical json.dumps(indent=2, ensure_ascii=False) + newline"
    )
    after_files = set(_tree_file_map(root).keys())
    assert after_files - before_files == {DEFAULT_BASELINE_REL}, (
        "update-baseline must write only the baseline file, added=%r"
        % sorted(after_files - before_files)
    )


def test_c25d_validate_with_baseline_known_exit_zero(tmp_path: Path):
    root = _docs_root(tmp_path)
    freeze = _run(
        DOCS_UTILS, "--action", "update-baseline",
        "--root", str(root), "--note", "snap",
    )
    assert freeze.returncode == 0, (
        "update-baseline precondition failed: rc=%d stderr=%r"
        % (freeze.returncode, freeze.stderr[-400:])
    )
    baseline = _baseline_path(root)
    baseline_bytes = baseline.read_bytes()
    proc = _run(
        DOCS_UTILS, "--action", "validate",
        "--root", str(root), "--baseline", str(baseline),
    )
    assert proc.returncode == 0, (
        "known-only violations must exit 0 with a baseline: rc=%d stderr=%r"
        % (proc.returncode, proc.stderr[-400:])
    )
    out = _json(proc, "validate with baseline")
    assert set(out.keys()) == {"violations", "baseline"}, (
        "validate with baseline keeps violations and adds baseline, got %r" % sorted(out.keys())
    )
    violations = out["violations"]
    assert len(violations) == 3 and all(
        set(item.keys()) == {"kind", "path", "detail"} for item in violations
    ), "violations list must remain full with kind/path/detail elements"
    info = out["baseline"]
    assert set(info.keys()) == BASELINE_OBJECT_KEYS, (
        "baseline object keys must be path/known/new/stale/counts, got %r" % sorted(info.keys())
    )
    assert info["path"] == DEFAULT_BASELINE_REL
    assert info["known"] == violations
    assert info["new"] == [] and info["stale"] == []
    assert info["counts"] == {
        "violations": 3, "known": 3, "new": 0, "stale": 0,
    }, "counts must carry violations/known/new/stale integers: %r" % (info["counts"],)
    assert baseline.read_bytes() == baseline_bytes, (
        "validate must stay read-only when a baseline is supplied"
    )


def test_c25d_new_violation_reported_exit_one(tmp_path: Path):
    root = _docs_root(tmp_path)
    freeze = _run(DOCS_UTILS, "--action", "update-baseline", "--root", str(root))
    assert freeze.returncode == 0, "update-baseline precondition failed"
    _write(root / "docs" / "new.md", "# New\n\n[gone](missing2.md)\n")
    proc = _run(
        DOCS_UTILS, "--action", "validate",
        "--root", str(root), "--baseline", str(_baseline_path(root)),
    )
    assert proc.returncode == 1, "an out-of-baseline violation must exit 1"
    out = _json(proc, "validate new violation")
    info = out["baseline"]
    assert info["new"] == [
        {"kind": "broken-link", "path": "docs/new.md", "detail": "missing2.md"}
    ], "the new violation must be classified as new, got %r" % (info.get("new"),)
    assert info["counts"] == {
        "violations": 4, "known": 3, "new": 1, "stale": 0,
    }, "counts must reflect the new violation: %r" % (info.get("counts"),)


def test_c25d_identity_change_is_new_and_old_entry_stale(tmp_path: Path):
    root = _docs_root(tmp_path)
    freeze = _run(
        DOCS_UTILS, "--action", "update-baseline",
        "--root", str(root), "--note", "snap",
    )
    assert freeze.returncode == 0, "update-baseline precondition failed"
    _write(root / "docs" / "guide.md", "# Guide\n\n[x](other.md)\n")
    proc = _run(
        DOCS_UTILS, "--action", "validate",
        "--root", str(root), "--baseline", str(_baseline_path(root)),
    )
    assert proc.returncode == 1, "an identity change is a new violation"
    out = _json(proc, "validate identity change")
    info = out["baseline"]
    assert info["new"] == [
        {"kind": "broken-link", "path": "docs/guide.md", "detail": "other.md"}
    ], "changed detail must be reported as new, got %r" % (info.get("new"),)
    assert info["stale"] == [{
        "kind": "broken-link",
        "path": "docs/guide.md",
        "detail": "missing.md",
        "note": "snap",
    }], "the old identity entry must become stale with its note preserved, got %r" % (
        info.get("stale"),
    )
    assert info["counts"] == {
        "violations": 3, "known": 2, "new": 1, "stale": 1,
    }, "counts must reflect exact multiset matching: %r" % (info.get("counts"),)


def test_c25d_fixed_violation_leaves_stale_entry_visible(tmp_path: Path):
    root = _docs_root(tmp_path)
    freeze = _run(
        DOCS_UTILS, "--action", "update-baseline",
        "--root", str(root), "--note", "snap",
    )
    assert freeze.returncode == 0, "update-baseline precondition failed"
    (root / "DESIGN.md").unlink()
    proc = _run(
        DOCS_UTILS, "--action", "validate",
        "--root", str(root), "--baseline", str(_baseline_path(root)),
    )
    assert proc.returncode == 0, "a fixed violation leaves new empty and exits 0"
    out = _json(proc, "validate stale entry")
    info = out["baseline"]
    assert info["new"] == []
    assert len(info["stale"]) == 1, "the fixed entry must be reported stale"
    stale = info["stale"][0]
    assert set(stale.keys()) == BASELINE_ENTRY_KEYS
    assert (stale["kind"], stale["path"], stale["note"]) == (
        "reserved-name-misuse", "DESIGN.md", "snap",
    ), "stale entry must keep kind/path/detail/note, got %r" % (stale,)
    assert info["counts"] == {
        "violations": 2, "known": 2, "new": 0, "stale": 1,
    }, "stale entries must be visible and non-blocking: %r" % (info.get("counts"),)


def test_c25d_missing_and_malformed_baseline_input_errors(tmp_path: Path):
    root = _docs_root(tmp_path)
    bad_dir = tmp_path / "bad"
    cases: list[tuple[str, Path]] = []
    cases.append(("missing", tmp_path / "absent-baseline.json"))
    cases.append(("directory", root))
    cases.append(("invalid-json", _write(bad_dir / "invalid.json", "{not json")))
    cases.append(("top-list", _write(bad_dir / "top-list.json", json.dumps([]))))
    cases.append(("extra-top-key", _write(
        bad_dir / "extra-top.json", json.dumps({"entries": [], "extra": 1})
    )))
    cases.append(("missing-entries", _write(
        bad_dir / "missing-entries.json", json.dumps({"other": []})
    )))
    cases.append(("entries-not-list", _write(
        bad_dir / "entries-not-list.json", json.dumps({"entries": {}})
    )))
    cases.append(("entry-not-object", _write(
        bad_dir / "entry-not-object.json", json.dumps({"entries": ["x"]})
    )))
    cases.append(("entry-missing-note", _write(
        bad_dir / "entry-missing-note.json",
        json.dumps({"entries": [{"kind": "k", "path": "p", "detail": "d"}]}),
    )))
    cases.append(("entry-extra-key", _write(
        bad_dir / "entry-extra-key.json",
        json.dumps({"entries": [
            {"kind": "k", "path": "p", "detail": "d", "note": "", "extra": 1}
        ]}),
    )))
    for field in ("kind", "path", "detail"):
        entry = {"kind": "k", "path": "p", "detail": "d", "note": ""}
        entry[field] = ""
        cases.append(("empty-" + field, _write(
            bad_dir / ("empty-" + field + ".json"),
            json.dumps({"entries": [entry]}),
        )))
    cases.append(("wrong-type-note", _write(
        bad_dir / "wrong-type-note.json",
        json.dumps({"entries": [
            {"kind": "k", "path": "p", "detail": "d", "note": 1}
        ]}),
    )))
    cases.append(("wrong-type-kind", _write(
        bad_dir / "wrong-type-kind.json",
        json.dumps({"entries": [
            {"kind": 1, "path": "p", "detail": "d", "note": ""}
        ]}),
    )))

    for label, baseline_path in cases:
        proc = _run(
            DOCS_UTILS, "--action", "validate",
            "--root", str(root), "--baseline", str(baseline_path),
        )
        assert proc.returncode == 2, (
            "%s baseline must be an input error (exit 2), got rc=%d stdout=%r stderr=%r"
            % (label, proc.returncode, proc.stdout[:200], proc.stderr[:300])
        )
        assert _input_error_prefix_on_stderr(proc), (
            "%s baseline: stderr must carry a line starting with "
            "'docs-utils: input error:'; got %r" % (label, proc.stderr[:300])
        )
        _assert_no_success_json(proc, label)


def test_c25d_update_baseline_lifecycle_note_and_idempotence(tmp_path: Path):
    root = _docs_root(tmp_path)
    first = _run(
        DOCS_UTILS, "--action", "update-baseline",
        "--root", str(root), "--note", "first",
    )
    assert first.returncode == 0, (
        "update-baseline initial run failed: rc=%d stderr=%r"
        % (first.returncode, first.stderr[-400:])
    )
    out1 = _json(first, "lifecycle first")
    assert len(out1["added"]) == 3 and out1["retained"] == [] and out1["removed"] == []
    old_broken = next(e for e in out1["added"] if e["kind"] == "broken-link")
    old_design = next(e for e in out1["added"] if e["kind"] == "reserved-name-misuse")
    old_note = next(e for e in out1["added"] if e["kind"] == "note-frontmatter")

    (root / "docs" / "guide.md").unlink()
    _write(root / "docs" / "new.md", "# New\n\n[gone](missing2.md)\n")
    baseline = _baseline_path(root)
    before_map = _tree_file_map(root, exclude={DEFAULT_BASELINE_REL})

    second = _run(
        DOCS_UTILS, "--action", "update-baseline",
        "--root", str(root), "--note", "second",
    )
    assert second.returncode == 0, (
        "update-baseline update failed: rc=%d stderr=%r"
        % (second.returncode, second.stderr[-400:])
    )
    out2 = _json(second, "lifecycle update")
    assert set(out2.keys()) == UPDATE_BASELINE_KEYS
    assert out2["added"] == [{
        "kind": "broken-link",
        "path": "docs/new.md",
        "detail": "missing2.md",
        "note": "second",
    }], "new violation must be added with --note, got %r" % (out2.get("added"),)
    assert out2["removed"] == [old_broken], (
        "the fixed entry must be listed in removed with its old note, got %r"
        % (out2.get("removed"),)
    )
    assert {(
        e["kind"], e["path"], e["detail"], e["note"]
    ) for e in out2["retained"]} == {
        (old_design["kind"], old_design["path"], old_design["detail"], "first"),
        (old_note["kind"], old_note["path"], old_note["detail"], "first"),
    }, "retained entries must preserve their original note, got %r" % (out2.get("retained"),)

    raw = baseline.read_text(encoding="utf-8")
    assert raw.endswith("\n")
    stored = json.loads(raw)
    assert set(stored.keys()) == {"entries"}
    entries = stored["entries"]
    assert [e["path"] for e in entries] == [
        "DESIGN.md", "docs/new.md", "docs/notes/bad.md",
    ], (
        "written order must follow first-seen violation identity groups, got %r"
        % [e["path"] for e in entries]
    )
    assert entries[0]["note"] == "first"
    assert entries[1]["note"] == "second"
    assert entries[2]["note"] == "first"
    assert all(e["kind"] != "broken-link" or e["path"] != "docs/guide.md" for e in entries), (
        "removed entries must not be written back"
    )
    assert raw == json.dumps(stored, ensure_ascii=False, indent=2) + "\n", (
        "updated baseline must use canonical serialization"
    )
    after_map = _tree_file_map(root, exclude={DEFAULT_BASELINE_REL})
    assert after_map == before_map, (
        "update-baseline must write only the baseline file"
    )

    frozen_bytes = baseline.read_bytes()
    third = _run(
        DOCS_UTILS, "--action", "update-baseline",
        "--root", str(root), "--note", "third",
    )
    assert third.returncode == 0, "idempotent update-baseline run failed"
    out3 = _json(third, "lifecycle idempotent")
    assert out3["added"] == [] and out3["removed"] == [], (
        "unchanged tree must report no added/removed entries: %r" % (out3,)
    )
    assert len(out3["retained"]) == 3
    assert {e["note"] for e in out3["retained"]} == {"first", "second"}, (
        "existing notes must be preserved verbatim across updates: %r"
        % [e["note"] for e in out3["retained"]]
    )
    assert baseline.read_bytes() == frozen_bytes, (
        "idempotent rerun must leave the baseline file byte-identical"
    )
    assert _tree_file_map(root, exclude={DEFAULT_BASELINE_REL}) == before_map, (
        "idempotent rerun must write only the baseline file"
    )


def test_c25d_allow_special_flows_through_classification(tmp_path: Path):
    root = tmp_path / "root"
    _write(root / "CUSTOM.md", "# Custom\n")
    _write(root / "DESIGN.md", "# Design\n")
    freeze = _run(
        DOCS_UTILS, "--action", "update-baseline",
        "--root", str(root), "--allow-special", "CUSTOM.md", "--note", "n",
    )
    assert freeze.returncode == 0, (
        "update-baseline with --allow-special failed: rc=%d stderr=%r"
        % (freeze.returncode, freeze.stderr[-400:])
    )
    out = _json(freeze, "allow-special freeze")
    assert [e["path"] for e in out["added"]] == ["DESIGN.md"], (
        "--allow-special must extend the accepted set for update-baseline too: %r"
        % (out.get("added"),)
    )
    baseline = _baseline_path(root)
    strict = _run(
        DOCS_UTILS, "--action", "validate",
        "--root", str(root), "--allow-special", "CUSTOM.md",
        "--baseline", str(baseline),
    )
    assert strict.returncode == 0, (
        "validate with the same --allow-special and baseline must exit 0: rc=%d out=%r"
        % (strict.returncode, strict.stdout[:400])
    )
    strict_out = _json(strict, "allow-special validate")
    assert strict_out["baseline"]["new"] == []
    plain = _run(
        DOCS_UTILS, "--action", "validate",
        "--root", str(root), "--baseline", str(baseline),
    )
    assert plain.returncode == 1, (
        "without --allow-special the extra violation must be new and blocking"
    )
    plain_out = _json(plain, "plain validate")
    new_paths = [item["path"] for item in plain_out["baseline"]["new"]]
    assert "CUSTOM.md" in new_paths, (
        "the allowance change must flow through the same classification: %r" % (new_paths,)
    )


# --------------------------------------------------------------------------- #
# C-25(e) — gate-then-commit end-to-end
# --------------------------------------------------------------------------- #
def test_c25e_gate_then_commit_end_to_end(tmp_path: Path):
    repo = _repo_with_head(tmp_path / "repo", date=DAY)
    lines = [_annotation(DAY), "参考：[详情](docs/a.md)"]
    doc = _write(repo / "doc.md", _doc_text(lines))

    def gate() -> tuple[tuple, dict]:
        proc, payload = _verify(doc, cwd=repo)
        return _reading(proc, payload), payload

    r1, pay1 = gate()
    assert r1[0] == 0 and r1[1] == "pass", (
        "pre-commit gate on an untracked fresh document must exit 0/pass; got %r findings=%r"
        % (r1, _rule_names(pay1))
    )
    assert pay1.get("findings") == [] and pay1.get("degradations") == []

    _commit(repo, "content commit", date=DAY)
    r2, pay2 = gate()
    assert r2[0] == 0 and r2[1] == "pass", (
        "post-commit same-day gate must still exit 0/pass; got %r findings=%r"
        % (r2, _rule_names(pay2))
    )
    assert r2 == r1, (
        "same-day gate-then-commit reading set must be unchanged: pre=%r post=%r"
        % (r1, r2)
    )

    _write(doc, _doc_text([lines[0], "参考：[详情](docs/b.md)"]))
    _commit(repo, "pointer-only commit", date=LATER_DAY)
    r3, pay3 = gate()
    assert r3[0] == 0 and r3[1] == "pass", (
        "a pointer-only commit rerun must still exit 0/pass; got %r findings=%r"
        % (r3, _rule_names(pay3))
    )
    assert "as-of-stale" not in _rule_names(pay3)


def test_c25e_stale_and_malformed_annotation_fail_gate(tmp_path: Path):
    repo = _repo_with_head(tmp_path / "repo", date=DAY)
    stale_doc = _write(repo / "stale.md", _doc_text([_annotation(PREV_DAY)]))
    p1, pay1 = _verify(stale_doc, cwd=repo)
    assert p1.returncode == 1, "a stale annotation must make the gate exit non-zero"
    assert "as-of-stale" in _rule_names(pay1), (
        "stale annotation must surface as-of-stale, got %r" % _rule_names(pay1)
    )
    bad_doc = _write(
        repo / "bad.md",
        _doc_text(["断言（证据：实测，as-of 2020/01/01，source: `pytest -q` exit 0）。"]),
    )
    p2, pay2 = _verify(bad_doc, cwd=repo)
    assert p2.returncode == 1, "a malformed annotation must make the gate exit non-zero"
    assert "as-of-malformed" in _rule_names(pay2), (
        "malformed annotation must surface as-of-malformed, got %r" % _rule_names(pay2)
    )


def test_c25e_new_out_of_baseline_structure_violation_fails_gate(tmp_path: Path):
    root = _docs_root(tmp_path)
    freeze = _run(
        DOCS_UTILS, "--action", "update-baseline",
        "--root", str(root), "--note", "snap",
    )
    assert freeze.returncode == 0, (
        "apply this action before the structure gate: rc=%d stderr=%r"
        % (freeze.returncode, freeze.stderr[-400:])
    )
    clean = _run(
        DOCS_UTILS, "--action", "validate",
        "--root", str(root), "--baseline", DEFAULT_BASELINE_REL,
        cwd=root,
    )
    assert clean.returncode == 0, (
        "the wired gate command with a frozen baseline and no new violation must exit 0: "
        "rc=%d stdout=%r stderr=%r" % (clean.returncode, clean.stdout[:300], clean.stderr[:300])
    )
    _write(root / "docs" / "new.md", "# New\n\n[gone](missing2.md)\n")
    dirty = _run(
        DOCS_UTILS, "--action", "validate",
        "--root", str(root), "--baseline", DEFAULT_BASELINE_REL,
        cwd=root,
    )
    assert dirty.returncode == 1, "a new out-of-baseline violation must fail the gate"
    out = _json(dirty, "gate new violation")
    assert out["baseline"]["new"], "the new violation must be visible as baseline.new"


# --------------------------------------------------------------------------- #
# C-25(f) — CLI contract for both scripts
# --------------------------------------------------------------------------- #
def test_c25f_help_zero_side_effects(tmp_path: Path):
    for name, script in (("checker", CHECKER), ("docs-utils", DOCS_UTILS)):
        cwd = tmp_path / ("cwd-" + name)
        cwd.mkdir()
        before = sorted(p.name for p in cwd.iterdir())
        outputs = []
        for flag in ("-h", "--help"):
            proc = _run(script, flag, cwd=cwd)
            assert proc.returncode == 0, (
                "%s %s must exit 0: rc=%d stderr=%r"
                % (name, flag, proc.returncode, proc.stderr[:300])
            )
            text = proc.stdout.lower()
            for label in ("usage", "options", "side-effects", "exit-codes"):
                assert label in text, (
                    "%s %s help must carry the %r label" % (name, flag, label)
                )
            outputs.append(proc.stdout)
        assert outputs[0] == outputs[1], "%s -h and --help must be equivalent" % name
        assert sorted(p.name for p in cwd.iterdir()) == before, (
            "%s --help/-h must have zero side effects in cwd" % name
        )


def test_c25f_docs_utils_help_advertises_baseline_and_note():
    proc = _run(DOCS_UTILS, "--help")
    assert proc.returncode == 0, "docs-utils --help must exit 0"
    for option in ("--baseline", "--note"):
        assert option in proc.stdout, (
            "docs-utils --help must list %s; got %r" % (option, proc.stdout[:400])
        )


def test_c25f_checker_help_lists_declared_options():
    proc = _run(CHECKER, "--help")
    assert proc.returncode == 0, "checker --help must exit 0"
    for option in (
        "--action", "--spec-dir", "--path", "--owner-path", "--faces",
        "--strict", "--allow-degraded", "--format", "--json-out", "--freeze",
    ):
        assert option in proc.stdout, "checker --help must keep declaring %s" % option
    assert "verify" in proc.stdout and "structure" in proc.stdout, (
        "checker --help must keep both actions verify and structure"
    )


def test_c25f_version_single_line_identity():
    for name, script in (("checker", CHECKER), ("docs-utils", DOCS_UTILS)):
        proc = _run(script, "--version")
        assert proc.returncode == 0, "%s --version must exit 0" % name
        lines = [line for line in proc.stdout.splitlines() if line.strip()]
        assert len(lines) == 1, (
            "%s --version must print exactly one line, got %r" % (name, lines)
        )
        assert lines[0].startswith(script.name + " "), (
            "%s --version line must be '<script-name> <version>', got %r"
            % (name, lines[0])
        )


def test_c25f_undeclared_options_rejected_including_after_separator():
    for name, script in (("checker", CHECKER), ("docs-utils", DOCS_UTILS)):
        direct = _run(script, "--definitely-undeclared-option")
        assert direct.returncode != 0, (
            "%s must reject an undeclared option non-zero" % name
        )
        separated = _run(script, "--", "--definitely-undeclared-option")
        assert separated.returncode != 0, (
            "%s must reject an undeclared option after bare -- non-zero" % name
        )


def test_c25f_docs_utils_accepts_update_baseline_action(tmp_path: Path):
    root = tmp_path / "empty-root"
    root.mkdir()
    proc = _run(
        DOCS_UTILS, "--action", "update-baseline", "--root", str(root),
    )
    assert proc.returncode == 0, (
        "--action update-baseline must be accepted: rc=%d stderr=%r"
        % (proc.returncode, proc.stderr[-400:])
    )
    out = _json(proc, "update-baseline empty root")
    assert set(out.keys()) == UPDATE_BASELINE_KEYS
    assert out["added"] == [] and out["removed"] == [] and out["retained"] == []
    assert out["path"] == DEFAULT_BASELINE_REL


def test_c25f_flag_scope_baseline_and_note(tmp_path: Path):
    root = tmp_path / "root"
    root.mkdir()
    wrong_baseline = _run(
        DOCS_UTILS, "--action", "scan", "--root", str(root),
        "--baseline", str(root / "b.json"),
    )
    assert wrong_baseline.returncode == 2, (
        "--baseline outside validate/update-baseline must be an input error exit 2"
    )
    assert _input_error_prefix_on_stderr(wrong_baseline), (
        "--baseline scope error must use the input-error prefix; stderr=%r"
        % wrong_baseline.stderr[:300]
    )
    _assert_no_success_json(wrong_baseline, "baseline flag scope")
    wrong_note = _run(
        DOCS_UTILS, "--action", "validate", "--root", str(root), "--note", "x",
    )
    assert wrong_note.returncode == 2, (
        "--note outside update-baseline must be an input error exit 2"
    )
    assert _input_error_prefix_on_stderr(wrong_note), (
        "--note scope error must use the input-error prefix; stderr=%r"
        % wrong_note.stderr[:300]
    )
    _assert_no_success_json(wrong_note, "note flag scope")


def test_c25f_checker_json_and_action_surface_preserved(tmp_path: Path):
    repo, doc = _repo_with_doc(tmp_path / "repo", [_annotation(DAY)], date=DAY)
    proc, payload = _verify(doc, cwd=repo)
    assert proc.returncode == 0
    assert set(payload.keys()) == VERIFY_JSON_KEYS, (
        "verify JSON top-level fields must stay exact: %r" % sorted(payload.keys())
    )
    assert payload.get("action") == "verify"
    assert isinstance(payload.get("faces"), dict)
    assert payload["faces"].get("evidence") == "pass"
    source = CHECKER.read_text(encoding="utf-8")
    for rule in EVIDENCE_RULES:
        assert rule in source, "checker must keep evidence rule %r" % rule
    bad_face = _run(
        CHECKER, "--action", "verify", "--path", str(doc),
        "--faces", "nonexistent-face", "--format", "json",
    )
    assert bad_face.returncode == 2, "an unknown face must stay an input error (exit 2)"


# --------------------------------------------------------------------------- #
# C-25(g) — OSOT definition-point counts
# --------------------------------------------------------------------------- #
def test_c25g_rule_sentences_owned_by_expression_gates():
    assert EXPRESSION_GATES.is_file(), "expression-gates owner file missing"
    text = EXPRESSION_GATES.read_text(encoding="utf-8")
    assert "散文视图" in text, "marker rule sentence missing from expression-gates owner"
    assert re.search(r"prose[\s-]?view", text, re.I), (
        "marker rule sentence must carry the bilingual 'prose view' term"
    )
    assert "untracked 基线" in text, "untracked baseline rule sentence missing from owner"
    assert "pointer-only" in text and "指针提交" in text, (
        "pointer-only bilingual definition missing from owner"
    )
    assert "gate-then-commit" in text, "gate-then-commit order/readings missing from owner"
    assert re.search(r"写入[\s\S]{0,200}门禁[\s\S]{0,200}提交", text), (
        "gate-then-commit order (write -> gate -> commit) missing from owner"
    )
    assert "复跑" in text, "gate-then-commit post-commit rerun reading missing from owner"
    assert re.search(r"早于该文件[^。\n]{0,20}as-of 基线", text), (
        "as-of-stale sentence must align to '早于该文件的 as-of 基线'"
    )
    assert "重置" in text, "pointer-only MUST NOT reset the as-of baseline sentence missing"

    for word in ("owner", "pointer", "see", "reference", "ref", "path"):
        assert re.search(r"(?<![A-Za-z])%s(?![A-Za-z])" % word, text, re.I), (
            "closed ASCII frame word %r missing from owner" % word
        )
    for word in ("指针", "路径", "路径引用", "见", "链接"):
        assert word in text, "closed CJK frame word %r missing from owner" % word
    for punct in ("→", "->"):
        assert punct in text, "closed frame punctuation %r missing from owner" % punct


def test_c25g_rule_sentences_not_restated_in_engine_sources():
    anchors = ("散文视图", "untracked 基线", "指针提交", "gate-then-commit")
    owner_rel = EXPRESSION_GATES.relative_to(REPO_ROOT).as_posix()
    hits = {anchor: [] for anchor in anchors}
    for path in _owner_surface_files():
        rel = path.relative_to(REPO_ROOT).as_posix()
        text = path.read_text(encoding="utf-8", errors="ignore")
        for anchor in anchors:
            if anchor not in text:
                continue
            if path.suffix != ".md":
                hits[anchor].append(rel)
                continue
            if rel == owner_rel:
                continue
            bad_lines = [
                line for line in text.splitlines()
                if anchor in line and "expression-gates" not in line
            ]
            if bad_lines:
                hits[anchor].append(rel)
    for anchor in anchors:
        assert hits[anchor] == [], (
            "rule sentence %r must be defined only in %s; non-pointer hits: %r"
            % (anchor, owner_rel, hits[anchor])
        )
    assert owner_rel == "shared/workflow/expression-gates.md"


def test_c25g_validate_baseline_definition_points_owned_by_docs_utils_side():
    expected_docs_owner = "skills/external/create-docs/scripts/docs-utils.py"
    expected_ref_owner = "skills/external/create-docs/references/engine-invocations.md"
    baseline_owners = {
        expected_docs_owner,
        expected_ref_owner,
        "shared/workflow/expression-gates.md",
        "skills/external/create-docs/SKILL.md",
    }
    update_owners = {expected_docs_owner, expected_ref_owner}
    update_hits = set()
    path_hits = set()
    for path in _owner_surface_files():
        rel = path.relative_to(REPO_ROOT).as_posix()
        text = path.read_text(encoding="utf-8", errors="ignore")
        if "update-baseline" in text:
            update_hits.add(rel)
        if "validate-baseline.json" in text:
            path_hits.add(rel)
    assert update_hits == update_owners, (
        "update-baseline definition points must be exactly docs-utils + engine-invocations, "
        "got %r" % sorted(update_hits)
    )
    assert path_hits <= baseline_owners, (
        "validate-baseline.json schema/path mentions outside accepted pointer owners: %r"
        % sorted(path_hits - baseline_owners)
    )
    assert path_hits >= {expected_docs_owner, expected_ref_owner}, (
        "baseline path must be defined on both docs-utils side files, got %r" % sorted(path_hits)
    )

    invocations = ENGINE_INVOCATIONS.read_text(encoding="utf-8")
    assert "Validate" in invocations, "engine-invocations must keep § Validate"
    for token in (
        "--baseline", "--note", "update-baseline",
        "validate-baseline.json", "entries",
    ):
        assert token in invocations, (
            "engine-invocations § Validate must document %r" % token
        )
    assert re.search(r"^##+\s*Validate\b", invocations, re.M), (
        "engine-invocations must carry a Validate section heading"
    )

    source = DOCS_UTILS.read_text(encoding="utf-8")
    assert "feedback" not in source.lower(), (
        "docs-utils must not reference the feedback machinery"
    )
    assert "update-baseline" in source, "docs-utils must register update-baseline"
    assert "validate-baseline.json" in source, (
        "docs-utils must know the default baseline path"
    )
    choices = re.search(r"choices\s*=\s*\[([^\]]*)\]", source, re.S)
    assert choices, "the --action choices=[...] literal must be preserved"
    registered = set(re.findall(r"[\"']([a-z0-9-]+)[\"']", choices.group(1)))
    for action in EXISTING_ACTIONS:
        assert action in registered, "existing action %r must remain registered" % action
    assert "update-baseline" in registered, (
        "update-baseline must be added to the --action choices literal"
    )
    start = source.find("# --action obligation")
    end = source.find("# End of the read-only obligation block")
    assert start >= 0 and end > start, "obligation read-only block markers not found"
    block = source[start:end]
    assert "update-baseline" not in block, (
        "update-baseline writer must live outside the obligation read-only block"
    )


# --------------------------------------------------------------------------- #
# C-25(h) — mirror parity and dual-shape execution
# --------------------------------------------------------------------------- #
def test_c25h_mirror_pairs_byte_identical_and_sync_check_clean():
    pairs = (
        (CHECKER, CHECKER_MIRROR),
        (DOCS_UTILS, DOCS_UTILS_MIRROR),
        (EXPRESSION_GATES, EXPRESSION_GATES_MIRROR),
        (ENGINE_INVOCATIONS, ENGINE_INVOCATIONS_MIRROR),
    )
    for source, mirror in pairs:
        assert source.is_file(), "source missing: %s" % source
        assert mirror.is_file(), "mirror missing: %s" % mirror
        assert source.read_bytes() == mirror.read_bytes(), (
            "source/mirror drift: %s != %s"
            % (source.relative_to(REPO_ROOT), mirror.relative_to(REPO_ROOT))
        )
    assert SYNC_MIRRORS.is_file(), "sync-mirrors.py missing"
    proc = _run(SYNC_MIRRORS, "--check")
    assert proc.returncode == 0, (
        "sync-mirrors --check must report no drift:\n%s\n%s"
        % (proc.stdout[-800:], proc.stderr[-400:])
    )


def test_c25h_source_and_mirror_shapes_agree(tmp_path: Path):
    repo, doc = _repo_with_doc(
        tmp_path / "repo",
        [
            "行内代码 `证据：` 不是注记。",
            _annotation(DAY),
            "参考：[详情](docs/a.md)",
        ],
        date=DAY,
    )
    checker_readings = []
    for checker in (CHECKER, CHECKER_MIRROR):
        proc, payload = _verify(doc, cwd=repo, checker=checker)
        checker_readings.append(_reading(proc, payload))
    assert checker_readings[0] == checker_readings[1], (
        "source and mirror checker shapes must agree: %r" % (checker_readings,)
    )

    docs_readings = []
    for script, label in ((DOCS_UTILS, "src"), (DOCS_UTILS_MIRROR, "mirror")):
        root = _docs_root(tmp_path / ("docs-" + label))
        update = _run(
            script, "--action", "update-baseline",
            "--root", str(root), "--note", "shared",
        )
        assert update.returncode == 0, (
            "%s update-baseline failed: rc=%d stderr=%r"
            % (label, update.returncode, update.stderr[-400:])
        )
        update_payload = _json(update, label + " update-baseline")
        validate = _run(
            script, "--action", "validate",
            "--root", str(root), "--baseline", str(_baseline_path(root)),
        )
        assert validate.returncode == 0, (
            "%s validate --baseline failed: rc=%d stderr=%r"
            % (label, validate.returncode, validate.stderr[-400:])
        )
        validate_payload = _json(validate, label + " validate")
        docs_readings.append((
            update.returncode,
            update_payload.get("added"),
            update_payload.get("removed"),
            update_payload.get("retained"),
            validate.returncode,
            validate_payload.get("violations"),
            validate_payload.get("baseline"),
        ))
    assert docs_readings[0] == docs_readings[1], (
        "source and mirror docs-utils shapes must agree: %r" % (docs_readings,)
    )


# --------------------------------------------------------------------------- #
# Structure invariants from the four contract files
# --------------------------------------------------------------------------- #
def test_structure_invariants_from_contracts():
    contract_names = (
        "evidence-face.contract.md",
        "validate-baseline.contract.md",
        "expression-gates-wiring.contract.md",
        "dual-identity-and-guards.contract.md",
    )
    seen = {}
    for name in contract_names:
        path = CONTRACTS_DIR / name
        assert path.is_file(), "contract file missing: %s" % name
        text = path.read_text(encoding="utf-8")
        for clause in re.findall(r"\*\*(C-\d{2})\*\*", text):
            seen.setdefault(clause, []).append(name)
    expected = {"C-%02d" % number for number in range(1, 29)}
    assert set(seen) == expected, (
        "four contracts must define exactly C-01..C-28; missing=%r extra=%r"
        % (sorted(expected - set(seen)), sorted(set(seen) - expected))
    )
    duplicates = {cid: names for cid, names in seen.items() if len(names) != 1}
    assert not duplicates, "each clause must be defined once: %r" % duplicates

    assert CHECKER.is_file(), "doc-consistency-check.py missing"
    spec = importlib.util.spec_from_file_location("_dcc_invariants", CHECKER)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert tuple(module.FACES) == ("reader", "evidence", "duplicate", "count"), (
        "closed four-face set must stay unchanged"
    )
    assert tuple(module.GRADE_VALUES) == ("实测", "推断", "引用"), (
        "closed evidence grade set must stay unchanged"
    )
    assert tuple(module.GRADE_MARKERS) == ("证据：", "证据:"), (
        "marker set (fullwidth/halfwidth colon) must stay unchanged"
    )
    assert len(module.OWNER_PATHS) == 9, "OWNER_PATHS pinned at 9 must not change"
    assert getattr(module, "STRUCTURE_BASELINE_NAME", "") == "structure-baseline.txt", (
        "structure-baseline.txt mechanism name must stay unchanged"
    )
    assert (REPO_ROOT / "shared" / "workflow" / "evidence-step.md").is_file()
    assert (REPO_ROOT / "shared" / "guidelines" / "single-run-evidence.md").is_file()
