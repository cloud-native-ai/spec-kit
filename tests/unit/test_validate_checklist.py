"""Unit tests: deterministic checklist validator engine ``scripts/python/validate-checklist.py``.

Feature 127 (127-deterministic-checklist-gate), T003 (Foundational, red-first).

The engine is absent before T007; every test that exercises it fails on the
missing-subject assertion (``missing validator engine``), never on an import or
collection error, so the red run records a missing subject rather than a fixture
breakage.

Pins the unit-layer behaviour derived from
``.specify/specs/127-deterministic-checklist-gate/contracts/``:

* ``chk-contiguous`` (C-08), ``traceability`` (C-09/C-10), ``forbidden-leading``
  (C-11), ``file-line`` (C-12/C-13), ``soft-cap`` (C-14) and scanning invariants
  (C-16);
* the three mechanical lints through ``--lint`` (C-17..C-22);
* interface probes: help/version, unknown-option exit 2, exit codes 0/1/2,
  zero-write, deterministic repeated output (C-01/C-02/C-06);
* the module-level closed constants single definition (C-15).
"""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.unit

ROOT = Path(__file__).resolve().parents[2]
ENGINE = ROOT / "scripts" / "python" / "validate-checklist.py"

FIVE_LABELS = (
    "chk-contiguous",
    "traceability",
    "forbidden-leading",
    "file-line",
    "soft-cap",
)
LINT_RULES = (
    "scope-predicate-drift",
    "modal-verb-consistency",
    "credential-channel-cross-reference",
)

NAMED_CONSTANTS = (
    "FORBIDDEN_LEADING",
    "TRACE_MARKERS",
    "MODAL_VERBS",
    "CREDENTIAL_TERMS",
    "CHANNEL_TERMS",
    "QUANTIFIERS",
    "CONDITION_LEADERS",
    "QUESTION_AUXILIARIES",
    "PREDICATE_LEADERS",
    "TRACEABILITY_FLOOR_PERCENT",
    "SOFT_CAP_ITEMS",
    "LINT_RULES",
)

BASE_REQUIREMENTS = """# Requirements: Sample Feature

## Requirements

### User Story 1 — Sample story

- **FR-001**: All requirements MUST be validated deterministically.
- **FR-002**: The engine MUST report dangling anchors. (C-01)

## Success Criteria

- **SC-001**: A clean checklist passes validation.

## Edge Cases

- Missing requirements file exits with code 2.
"""


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #


def _run(*args, cwd=None):
    assert ENGINE.is_file(), f"missing validator engine: {ENGINE}"
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(
        [sys.executable, str(ENGINE), *args],
        capture_output=True,
        text=True,
        env=env,
        cwd=str(cwd or ROOT),
    )


def _run_json(*args, cwd=None):
    proc = _run(*args, "--json", cwd=cwd)
    payload = None
    if proc.stdout.strip():
        try:
            payload = json.loads(proc.stdout)
        except json.JSONDecodeError:
            payload = None
    return proc, payload


def _check(payload, label):
    assert payload is not None, "engine did not emit a JSON payload"
    matches = [c for c in payload.get("checks", []) if c.get("label") == label]
    assert matches, f"checks[] lacks label {label!r}: {payload.get('checks')}"
    return matches[0]


def _findings(payload, label=None, severity=None):
    out = []
    for finding in (payload or {}).get("findings", []):
        if label is not None and finding.get("label") != label:
            continue
        if severity is not None and finding.get("severity") != severity:
            continue
        out.append(finding)
    return out


def _checklist_text(items, *, extra_meta=()):
    lines = [
        "# Requirements Quality Checklist: Sample",
        "",
        "**Purpose**: fixture",
        "**Created**: 2026-12-16",
        "**Feature (Requirement Scope)**: sample",
        "**Requirements (What)**: requirements.md",
    ]
    lines.extend(extra_meta)
    lines += ["", "## Completeness", ""]
    lines.extend(items)
    return "\n".join(lines) + "\n"


def _make_repo(tmp_path, name="repo"):
    repo = tmp_path / name
    (repo / ".git").mkdir(parents=True)
    return repo


def _write_spec(repo, *, items, requirements=BASE_REQUIREMENTS, checklist_text=None,
                name="ux.md", in_checklists=True):
    spec = repo / "spec"
    (spec / "checklists").mkdir(parents=True, exist_ok=True)
    if requirements is not None:
        (spec / "requirements.md").write_text(requirements, encoding="utf-8")
    checklist = (spec / "checklists" if in_checklists else spec) / name
    if checklist_text is None:
        checklist_text = _checklist_text(items)
    checklist.write_text(checklist_text, encoding="utf-8")
    return spec, checklist


def _line_of(path, needle):
    for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if needle in line:
            return idx
    raise AssertionError(f"{needle!r} not found in {path}")


def _over_cap_items(count=41):
    return [
        f"- [ ] CHK{i:03d} Are requirements defined for aspect {i}? [FR-001]"
        for i in range(1, count + 1)
    ]


def _snapshot(root: Path):
    entries = []
    for path in sorted(root.rglob("*")):
        if "__pycache__" in path.parts:
            continue
        if path.is_file():
            entries.append((
                str(path.relative_to(root)),
                path.stat().st_size,
                hashlib.sha256(path.read_bytes()).hexdigest(),
            ))
    return entries


def _load_engine_module():
    assert ENGINE.is_file(), f"missing validator engine: {ENGINE}"
    spec = importlib.util.spec_from_file_location(
        "validate_checklist_under_test", ENGINE
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _as_set(value):
    if isinstance(value, str):
        return {value}
    return set(value)


def _tier_map(modal):
    if isinstance(modal, dict) and {"strong", "medium", "weak"} <= set(modal):
        return {key: _as_set(modal[key]) for key in ("strong", "medium", "weak")}
    tiers = {"strong": set(), "medium": set(), "weak": set()}
    if isinstance(modal, dict):
        for token, tier in modal.items():
            if isinstance(tier, str) and tier.lower() in tiers:
                tiers[tier.lower()].add(token)
    return tiers


# --------------------------------------------------------------------------- #
# chk-contiguous (C-08)
# --------------------------------------------------------------------------- #


def test_chk_contiguous_clean_sequence_passes(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Are all requirements defined with measurable criteria? [FR-001]",
        "- [x] CHK002 Is the error handling requirement documented? [FR-001]",
        "- [X] CHK003 Are acceptance criteria traceable to definitions? [SC-001]",
    ])
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["status"] == "ok"
    assert payload["errors"] == 0
    entry = _check(payload, "chk-contiguous")
    assert entry["status"] == "pass" and entry["count"] == 0


def test_chk_contiguous_missing_number_reports_line(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Are all requirements defined? [FR-001]",
        "- [ ] CHK003 Are success criteria measurable? [SC-001]",
    ])
    bad_line = _line_of(checklist, "CHK003")
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 1, proc.stdout + proc.stderr
    matches = [f for f in _findings(payload, "chk-contiguous", "error")
               if f["line"] == bad_line]
    assert matches, f"missing number must be reported at line {bad_line}: {payload}"
    assert _check(payload, "chk-contiguous")["status"] == "fail"


def test_chk_contiguous_duplicate_reports_line(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Are all requirements defined? [FR-001]",
        "- [ ] CHK002 Are success criteria measurable? [SC-001]",
        "- [ ] CHK002 Are success criteria measurable again? [SC-001]",
    ])
    line = _line_of(checklist, "measurable again")
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 1, proc.stdout + proc.stderr
    matches = [f for f in _findings(payload, "chk-contiguous", "error")
               if f["line"] == line]
    assert matches, f"duplicate must be reported at line {line}: {payload}"


def test_chk_contiguous_out_of_order_reports_line(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Are all requirements defined? [FR-001]",
        "- [ ] CHK003 Are success criteria measurable? [SC-001]",
        "- [ ] CHK002 Are success criteria measurable? [SC-001]",
    ])
    line_two = _line_of(checklist, "CHK002")
    line_three = _line_of(checklist, "CHK003")
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 1, proc.stdout + proc.stderr
    matches = [f for f in _findings(payload, "chk-contiguous", "error")
               if f["line"] in {line_two, line_three}]
    assert matches, f"out-of-order sequence must report a line-numbered finding: {payload}"


def test_chk_contiguous_format_violations_report_each_line(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Are all requirements defined? [FR-001]",
        "- [ ] CHK1 Are non-padded ids flagged? [FR-001]",
        "- [ ] CHK0001 Are four-digit ids flagged? [FR-001]",
        "- [ ] CHK001a Are letter suffixes flagged? [FR-001]",
        "- [ ] CHK003Are missing-space rows flagged? [FR-001]",
        "- [ ] Are rows missing an id flagged? [FR-001]",
    ])
    bad_needles = ["CHK1 ", "CHK0001", "CHK001a", "CHK003Are", "missing an id"]
    bad_lines = [_line_of(checklist, needle) for needle in bad_needles]
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 1, proc.stdout + proc.stderr
    flagged = {f["line"] for f in _findings(payload, "chk-contiguous", "error")}
    for line in bad_lines:
        assert line in flagged, (
            f"format violation on line {line} was not reported: {payload}"
        )


def test_chk_contiguous_zero_items_exits_2(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(
        repo, items=[],
        checklist_text="# Checklist\n\n## Completeness\n\nNo items here.\n",
    )
    proc = _run(str(checklist))
    assert proc.returncode == 2, proc.stdout + proc.stderr


# --------------------------------------------------------------------------- #
# traceability (C-09 / C-10)
# --------------------------------------------------------------------------- #


def test_traceability_all_anchor_forms_and_gap_markers_are_traceable(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Are requirements enumerated per the section? [Req §Requirements]",
        "- [ ] CHK002 Are functional requirements validated? [FR-001]",
        "- [ ] CHK003 Are success criteria measurable? [SC-001]",
        "- [ ] CHK004 Are user story requirements complete? [US-1]",
        "- [ ] CHK005 Are Edge Case scenarios explicitly addressed?",
        "- [ ] CHK006 Are contract clauses referenced? [C-01]",
        "- [ ] CHK007 Are gaps recorded? [Gap]",
        "- [ ] CHK008 Are ambiguities recorded? [Ambiguity]",
        "- [ ] CHK009 Are conflicts recorded? [Conflict]",
        "- [ ] CHK010 Are assumptions recorded? [Assumption]",
    ])
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["errors"] == 0 and payload["warnings"] == 0, payload
    assert payload["scanned"]["items"] == 10
    assert payload["scanned"]["traceable"] == 10
    assert payload["scanned"]["traceability_ratio"] == 1.0
    assert _check(payload, "traceability")["status"] == "pass"
    assert not _findings(payload, "traceability")


def test_traceability_ratio_80_percent_passes(tmp_path):
    repo = _make_repo(tmp_path)
    items = [
        f"- [ ] CHK{i:03d} Are requirement aspects covered? [FR-001]"
        for i in range(1, 9)
    ] + [
        "- [ ] CHK009 Are unlabeled quality concerns recorded?",
        "- [ ] CHK010 Are remaining concerns recorded?",
    ]
    _, checklist = _write_spec(repo, items=items)
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["errors"] == 0, payload
    assert payload["warnings"] == 2, payload
    assert payload["scanned"]["traceable"] == 8
    assert payload["scanned"]["items"] == 10
    assert payload["scanned"]["traceability_ratio"] == 0.8
    entry = _check(payload, "traceability")
    assert entry["status"] == "pass" and entry["count"] == 2
    warn_lines = {f["line"] for f in _findings(payload, "traceability", "warning")}
    assert warn_lines == {
        _line_of(checklist, "CHK009"), _line_of(checklist, "CHK010")
    }


def test_traceability_ratio_79_percent_fails(tmp_path):
    repo = _make_repo(tmp_path)
    items = [
        f"- [ ] CHK{i:03d} Are requirement aspects covered? [FR-001]"
        for i in range(1, 80)
    ] + [
        f"- [ ] CHK{i:03d} Are unlabeled quality concerns recorded?"
        for i in range(80, 101)
    ]
    _, checklist = _write_spec(repo, items=items)
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert payload["scanned"]["traceable"] == 79
    assert payload["scanned"]["items"] == 100
    assert abs(payload["scanned"]["traceability_ratio"] - 0.79) < 1e-9
    ratio_errors = [f for f in _findings(payload, "traceability", "error")]
    assert ratio_errors, f"79% ratio must produce an error finding: {payload}"
    assert _check(payload, "traceability")["status"] == "fail"


def test_traceability_dangling_anchor_is_error(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Are requirements defined? [FR-001]",
        "- [ ] CHK002 Is the dangling reference caught? [FR-999]",
    ])
    bad_line = _line_of(checklist, "FR-999")
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 1, proc.stdout + proc.stderr
    matches = [f for f in _findings(payload, "traceability", "error")
               if f["line"] == bad_line]
    assert matches, f"dangling anchor must be reported at line {bad_line}: {payload}"


def test_traceability_missing_requirements_exits_2(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Are requirements defined? [FR-001]",
    ], requirements=None)
    proc = _run(str(checklist))
    assert proc.returncode == 2, proc.stdout + proc.stderr


# --------------------------------------------------------------------------- #
# forbidden-leading (C-11)
# --------------------------------------------------------------------------- #


@pytest.mark.parametrize("leading", ["Verify", "Test", "Confirm", "Check", "vERIFY"])
def test_forbidden_leading_hits_are_errors(tmp_path, leading):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        f"- [ ] CHK001 {leading} the requirement is defined. [FR-001]",
    ])
    line = _line_of(checklist, "CHK001")
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 1, proc.stdout + proc.stderr
    matches = [f for f in _findings(payload, "forbidden-leading", "error")
               if f["line"] == line]
    assert matches, f"forbidden leading word {leading!r} not reported: {payload}"
    assert _check(payload, "forbidden-leading")["status"] == "fail"


def test_forbidden_leading_no_false_positive_for_checklist_prefix_and_questions(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Checklist-driven acceptance criteria are defined? [FR-001]",
        "- [ ] CHK002 Are checklist items question-form? [FR-001]",
        "- [ ] CHK003 Are requirements measurable? [FR-001]",
    ])
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert not _findings(payload, "forbidden-leading"), payload
    entry = _check(payload, "forbidden-leading")
    assert entry["status"] == "pass" and entry["count"] == 0


# --------------------------------------------------------------------------- #
# file-line (C-12 / C-13)
# --------------------------------------------------------------------------- #


def _repo_with_source(tmp_path):
    repo = _make_repo(tmp_path)
    src = repo / "src"
    src.mkdir()
    (src / "app.py").write_text("line one\nline two\nline three\n", encoding="utf-8")
    (tmp_path / "outside.txt").write_text("outside line one\n", encoding="utf-8")
    return repo


def test_file_line_valid_reference_passes(tmp_path):
    repo = _repo_with_source(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Is src/app.py:2 covered by requirements? [FR-001]",
    ])
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert not _findings(payload, "file-line"), payload
    entry = _check(payload, "file-line")
    assert entry["status"] == "pass" and entry["count"] == 0


@pytest.mark.parametrize("reference", [
    "src/missing.py:1",
    "src/app.py:0",
    "src/app.py:-1",
    "src/app.py:abc",
    "src/app.py:4",
    "../outside.txt:1",
])
def test_file_line_bad_references_are_errors(tmp_path, reference):
    repo = _repo_with_source(tmp_path)
    _, checklist = _write_spec(repo, items=[
        f"- [ ] CHK001 Is {reference} covered by requirements? [FR-001]",
    ])
    line = _line_of(checklist, "CHK001")
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 1, proc.stdout + proc.stderr
    matches = [f for f in _findings(payload, "file-line", "error")
               if f["line"] == line]
    assert matches, f"bad file:line reference {reference!r} not reported: {payload}"
    assert _check(payload, "file-line")["status"] == "fail"


def test_file_line_in_root_symlink_passes(tmp_path):
    repo = _repo_with_source(tmp_path)
    (repo / "alias.py").symlink_to(repo / "src" / "app.py")
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Is alias.py:2 covered by requirements? [FR-001]",
    ])
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert not _findings(payload, "file-line"), payload


def test_file_line_symlink_escaping_repo_root_is_error(tmp_path):
    repo = _repo_with_source(tmp_path)
    (repo / "escape.txt").symlink_to(tmp_path / "outside.txt")
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Is escape.txt:1 covered by requirements? [FR-001]",
    ])
    line = _line_of(checklist, "CHK001")
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 1, proc.stdout + proc.stderr
    matches = [f for f in _findings(payload, "file-line", "error")
               if f["line"] == line]
    assert matches, f"escaping symlink target not reported: {payload}"


def test_file_line_unresolvable_repo_root_degrades(tmp_path):
    work = tmp_path / "nogit"
    spec = work / "spec"
    (spec / "checklists").mkdir(parents=True)
    (spec / "requirements.md").write_text(BASE_REQUIREMENTS, encoding="utf-8")
    checklist = spec / "checklists" / "ux.md"
    checklist.write_text(
        _checklist_text(["- [ ] CHK001 Are requirements defined? [FR-001]"]),
        encoding="utf-8",
    )
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["status"] == "degraded", payload
    entry = _check(payload, "file-line")
    assert entry["status"] == "degraded", entry
    warnings = [f for f in _findings(payload, "repo-unresolvable", "warning")]
    assert warnings, f"unresolvable repo root must emit a repo-unresolvable warning: {payload}"
    assert payload["errors"] == 0
    assert sum(c["count"] for c in payload["checks"]) == (
        payload["errors"] + payload["warnings"]
    )


# --------------------------------------------------------------------------- #
# soft-cap (C-14)
# --------------------------------------------------------------------------- #


def test_soft_cap_over_without_declaration_is_warning_only(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=_over_cap_items(41))
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["status"] == "ok"
    assert payload["errors"] == 0
    assert payload["warnings"] == 1
    warnings = _findings(payload, "soft-cap-overflow-undeclared", "warning")
    assert len(warnings) == 1, payload
    entry = _check(payload, "soft-cap")
    assert entry["status"] == "pass" and entry["count"] == 1
    assert [c["label"] for c in payload["checks"]] == list(FIVE_LABELS)
    assert sum(c["count"] for c in payload["checks"]) == (
        payload["errors"] + payload["warnings"]
    )


def test_soft_cap_over_with_valid_declaration_yields_no_finding(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(
        repo,
        items=_over_cap_items(41),
        checklist_text=_checklist_text(
            _over_cap_items(41),
            extra_meta=("**Overflow**: Coverage requires 41 items spanning FR-001 and delivery checks.",),
        ),
    )
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["errors"] == 0 and payload["warnings"] == 0, payload
    assert payload["status"] == "ok"
    assert not _findings(payload, "soft-cap-overflow-undeclared")
    entry = _check(payload, "soft-cap")
    assert entry["status"] == "pass" and entry["count"] == 0


def test_soft_cap_declaration_does_not_exempt_other_error_checks(tmp_path):
    repo = _make_repo(tmp_path)
    items = _over_cap_items(41)
    items[0] = "- [ ] CHK001 Verify requirements are defined. [FR-001]"
    _, checklist = _write_spec(
        repo,
        items=items,
        checklist_text=_checklist_text(
            items,
            extra_meta=("**Overflow**: Coverage requires 41 items; declaration valid.",),
        ),
    )
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert payload["errors"] == 1, payload
    assert not _findings(payload, "soft-cap-overflow-undeclared")
    entry = _check(payload, "soft-cap")
    assert entry["status"] == "pass" and entry["count"] == 0
    assert _check(payload, "forbidden-leading")["status"] == "fail"


def test_soft_cap_exactly_at_limit_needs_no_declaration(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=_over_cap_items(40))
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["warnings"] == 0 and payload["errors"] == 0, payload
    entry = _check(payload, "soft-cap")
    assert entry["status"] == "pass" and entry["count"] == 0


def test_structural_mode_checks_fixed_order(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Are requirements defined? [FR-001]",
        "- [ ] CHK002 Are success criteria measurable? [SC-001]",
    ])
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert [c["label"] for c in payload["checks"]] == list(FIVE_LABELS)


# --------------------------------------------------------------------------- #
# lint fixtures (C-17..C-22)
# --------------------------------------------------------------------------- #


def _write_lint_spec(tmp_path, requirements_text, checklist_items=None):
    repo = _make_repo(tmp_path)
    items = checklist_items or [
        "- [ ] CHK001 Are requirements quality concerns recorded? [FR-001]",
    ]
    _, checklist = _write_spec(repo, items=items, requirements=requirements_text)
    return repo, checklist


def _lint_run(checklist, rule):
    return _run_json(str(checklist), "--lint", rule)


# -- scope-predicate-drift --


def test_lint_scope_predicate_consistent_sample_is_green(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: All requirements MUST be validated deterministically.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements, [
        "- [ ] CHK001 Are all requirements validated deterministically? [FR-001]",
    ])
    proc, payload = _lint_run(checklist, "scope-predicate-drift")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["findings"] == []
    assert payload["status"] == "ok"
    assert [c["label"] for c in payload["checks"]] == ["scope-predicate-drift"]
    entry = _check(payload, "scope-predicate-drift")
    assert entry["status"] == "pass" and entry["count"] == 0


def test_lint_scope_predicate_quantifier_drift_is_red(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: All requirements MUST be validated deterministically.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements, [
        "- [ ] CHK001 Are all requirements validated for every release? [FR-001]",
    ])
    fr_line = _line_of(Path(tmp_path / "repo" / "spec" / "requirements.md"), "FR-001")
    item_line = _line_of(checklist, "CHK001")
    proc, payload = _lint_run(checklist, "scope-predicate-drift")
    assert proc.returncode == 1, proc.stdout + proc.stderr
    findings = _findings(payload, "scope-predicate-drift", "error")
    assert findings, payload
    assert any(
        str(fr_line) in f["message"] and str(item_line) in f["message"]
        for f in findings
    ), f"finding must name both source ({fr_line}) and target ({item_line}) lines: {findings}"
    assert _check(payload, "scope-predicate-drift")["status"] == "fail"


def test_lint_scope_predicate_condition_drift_is_red(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-002**: Checklists MUST be validated when run from the CLI.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements, [
        "- [ ] CHK002 Are checklists validated if run from the CLI? [FR-002]",
    ])
    fr_line = _line_of(Path(tmp_path / "repo" / "spec" / "requirements.md"), "FR-002")
    item_line = _line_of(checklist, "CHK002")
    proc, payload = _lint_run(checklist, "scope-predicate-drift")
    assert proc.returncode == 1, proc.stdout + proc.stderr
    findings = _findings(payload, "scope-predicate-drift", "error")
    assert findings, payload
    assert any(
        str(fr_line) in f["message"] and str(item_line) in f["message"]
        for f in findings
    ), findings


def test_lint_scope_predicate_subject_drift_is_red(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-003**: The system MUST validate checklists.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements, [
        "- [ ] CHK003 Are checklists validated by the engine? [FR-003]",
    ])
    fr_line = _line_of(Path(tmp_path / "repo" / "spec" / "requirements.md"), "FR-003")
    item_line = _line_of(checklist, "CHK003")
    proc, payload = _lint_run(checklist, "scope-predicate-drift")
    assert proc.returncode == 1, proc.stdout + proc.stderr
    findings = _findings(payload, "scope-predicate-drift", "error")
    assert findings, payload
    assert any(
        str(fr_line) in f["message"] and str(item_line) in f["message"]
        for f in findings
    ), findings


# -- modal-verb-consistency --


def test_lint_modal_fr_missing_modal_is_red(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: The system validates checklists.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements)
    fr_line = _line_of(Path(tmp_path / "repo" / "spec" / "requirements.md"), "FR-001")
    proc, payload = _lint_run(checklist, "modal-verb-consistency")
    assert proc.returncode == 1, proc.stdout + proc.stderr
    findings = [f for f in _findings(payload, "modal-verb-consistency", "error")
                if f["line"] == fr_line]
    assert findings, f"FR definition line without canonical modal must be reported: {payload}"
    assert _check(payload, "modal-verb-consistency")["status"] == "fail"


@pytest.mark.parametrize("variant", ["must", "Should"])
def test_lint_modal_variant_is_red(tmp_path, variant):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        f"- **FR-001**: The system {variant} validate checklists.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements)
    fr_line = _line_of(Path(tmp_path / "repo" / "spec" / "requirements.md"), "FR-001")
    proc, payload = _lint_run(checklist, "modal-verb-consistency")
    assert proc.returncode == 1, proc.stdout + proc.stderr
    findings = [f for f in _findings(payload, "modal-verb-consistency", "error")
                if f["line"] == fr_line]
    assert findings, f"variant modal {variant!r} must be reported: {payload}"


def test_lint_modal_fr_sc_tier_mismatch_is_red(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: The system MUST validate checklists.\n"
        "- **SC-001**: The system MAY validate checklists. （承载：FR-001）\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements)
    fr_line = _line_of(Path(tmp_path / "repo" / "spec" / "requirements.md"), "FR-001")
    sc_line = _line_of(Path(tmp_path / "repo" / "spec" / "requirements.md"), "SC-001")
    proc, payload = _lint_run(checklist, "modal-verb-consistency")
    assert proc.returncode == 1, proc.stdout + proc.stderr
    findings = _findings(payload, "modal-verb-consistency", "error")
    assert any(
        str(fr_line) in f["message"] and str(sc_line) in f["message"]
        for f in findings
    ), f"tier mismatch must name both lines ({fr_line}, {sc_line}): {findings}"


def test_lint_modal_descriptive_sc_is_exempt(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: The system MUST validate checklists.\n"
        "- **SC-001**: A clean checklist passes validation.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements)
    proc, payload = _lint_run(checklist, "modal-verb-consistency")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["findings"] == [], payload
    entry = _check(payload, "modal-verb-consistency")
    assert entry["status"] == "pass" and entry["count"] == 0


def test_lint_modal_inline_code_span_examples_are_not_matched(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: The engine MUST reject the variants `must` and `Should`.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements)
    proc, payload = _lint_run(checklist, "modal-verb-consistency")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["findings"] == [], payload


def test_lint_modal_consistent_sample_is_green(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: The system MUST validate checklists.\n"
        "- **SC-001**: The system MUST validate checklists. （承载：FR-001）\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements)
    proc, payload = _lint_run(checklist, "modal-verb-consistency")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["findings"] == [], payload
    assert payload["status"] == "ok"


# -- credential-channel-cross-reference --


def test_lint_credential_dangling_anchor_is_red(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: The credential store MUST validate tokens referenced by FR-999.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements)
    proc, payload = _lint_run(checklist, "credential-channel-cross-reference")
    assert proc.returncode == 1, proc.stdout + proc.stderr
    findings = _findings(payload, "credential-channel-cross-reference", "error")
    assert findings, payload
    assert _check(payload, "credential-channel-cross-reference")["status"] == "fail"


def test_lint_credential_one_way_reference_is_red(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: The credential store MUST comply with FR-002.\n"
        "- **FR-002**: The transport channel MUST encrypt payloads.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements)
    req_path = Path(tmp_path / "repo" / "spec" / "requirements.md")
    fr1_line = _line_of(req_path, "FR-001")
    fr2_line = _line_of(req_path, "FR-002")
    proc, payload = _lint_run(checklist, "credential-channel-cross-reference")
    assert proc.returncode == 1, proc.stdout + proc.stderr
    findings = _findings(payload, "credential-channel-cross-reference", "error")
    assert any(
        str(fr1_line) in f["message"] and str(fr2_line) in f["message"]
        for f in findings
    ), f"one-way pairing must name both lines ({fr1_line}, {fr2_line}): {findings}"


def test_lint_credential_conflict_pairing_is_red(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: The credential store MUST comply with FR-002.\n"
        "- **FR-002**: The transport channel MUST comply with FR-001 and FR-002.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements)
    proc, payload = _lint_run(checklist, "credential-channel-cross-reference")
    assert proc.returncode == 1, proc.stdout + proc.stderr
    findings = _findings(payload, "credential-channel-cross-reference", "error")
    assert findings, payload


def test_lint_credential_non_triggered_sample_is_green(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: The engine MUST validate checklists.\n"
        "- **SC-001**: A clean checklist passes validation.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements)
    proc, payload = _lint_run(checklist, "credential-channel-cross-reference")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["findings"] == [], payload
    entry = _check(payload, "credential-channel-cross-reference")
    assert entry["status"] == "pass" and entry["count"] == 0


def test_lint_credential_consistent_pairing_is_green(tmp_path):
    requirements = (
        "# Requirements: Sample\n\n## Requirements\n\n"
        "- **FR-001**: The credential store MUST comply with FR-002.\n"
        "- **FR-002**: The transport channel MUST comply with FR-001.\n"
    )
    _, checklist = _write_lint_spec(tmp_path, requirements)
    proc, payload = _lint_run(checklist, "credential-channel-cross-reference")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["findings"] == [], payload


def test_lint_red_fixtures_emit_rule_named_findings_and_exit_1(tmp_path):
    """C-22: each lint red fixture emits a finding labelled with the rule name and exits 1."""
    cases = {
        "scope-predicate-drift": (
            "- **FR-001**: All requirements MUST be validated deterministically.\n",
            ["- [ ] CHK001 Are all requirements validated for every release? [FR-001]"],
        ),
        "modal-verb-consistency": (
            "- **FR-001**: The system must validate checklists.\n",
            None,
        ),
        "credential-channel-cross-reference": (
            "- **FR-001**: The credential store MUST validate tokens referenced by FR-999.\n",
            None,
        ),
    }
    for rule, (fr_line, items) in cases.items():
        case_dir = tmp_path / rule
        case_dir.mkdir()
        requirements = "# Requirements: Sample\n\n## Requirements\n\n" + fr_line
        _, checklist = _write_lint_spec(case_dir, requirements, items)
        proc, payload = _lint_run(checklist, rule)
        assert proc.returncode == 1, f"{rule}: {proc.stdout}{proc.stderr}"
        assert any(f["label"] == rule for f in payload["findings"]), (
            f"{rule}: finding must carry the rule name as label: {payload}"
        )
        assert [c["label"] for c in payload["checks"]] == [rule]


# --------------------------------------------------------------------------- #
# interface probes (C-01 / C-02 / C-06)
# --------------------------------------------------------------------------- #


def test_help_aliases_and_version_single_line():
    assert ENGINE.is_file(), f"missing validator engine: {ENGINE}"
    short = _run("-h")
    long = _run("--help")
    assert short.returncode == 0, short.stdout + short.stderr
    assert long.returncode == 0, long.stdout + long.stderr
    assert short.stdout == long.stdout
    assert short.stdout.strip()
    version = _run("--version")
    assert version.returncode == 0, version.stdout + version.stderr
    lines = [line for line in version.stdout.splitlines() if line.strip()]
    assert len(lines) == 1, f"--version must print one line: {lines}"
    assert re.match(r"^validate-checklist\.py \S+$", lines[0]), lines[0]


def test_unknown_option_exits_2():
    assert ENGINE.is_file(), f"missing validator engine: {ENGINE}"
    proc = _run("--definitely-unknown-option")
    assert proc.returncode == 2, proc.stdout + proc.stderr


def test_missing_checklist_file_exits_2(tmp_path):
    assert ENGINE.is_file(), f"missing validator engine: {ENGINE}"
    proc = _run(str(tmp_path / "does-not-exist.md"))
    assert proc.returncode == 2, proc.stdout + proc.stderr


def test_zero_write_and_deterministic_repeated_output(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Are requirements defined? [FR-001]",
        "- [ ] CHK002 Are success criteria measurable? [SC-001]",
    ])
    before_workspace = _snapshot(repo)
    before_engine_dir = _snapshot(ENGINE.parent)

    first = _run(str(checklist), "--json")
    second = _run(str(checklist), "--json")
    assert first.returncode == 0 and second.returncode == 0, first.stdout + first.stderr
    assert first.stdout == second.stdout, "repeated --json output must be byte-identical"

    for args in (("-h",), ("--help",), ("--version",), ("--bogus-flag",)):
        _run(*args)

    assert _snapshot(repo) == before_workspace, "engine wrote into the workspace"
    assert _snapshot(ENGINE.parent) == before_engine_dir, "engine wrote into scripts/python"


# --------------------------------------------------------------------------- #
# module-level closed constants, single definition (C-15)
# --------------------------------------------------------------------------- #


def test_module_closed_constants_values_and_single_assignment():
    module = _load_engine_module()
    assert _as_set(module.FORBIDDEN_LEADING) == {"Verify", "Test", "Confirm", "Check"}
    assert _as_set(module.TRACE_MARKERS) == {
        "[Gap]", "[Ambiguity]", "[Conflict]", "[Assumption]",
    }
    assert _as_set(module.CREDENTIAL_TERMS) == {"credential", "credentials", "凭据"}
    assert _as_set(module.CHANNEL_TERMS) == {"channel", "channels", "通道"}
    assert _as_set(module.QUANTIFIERS) == {
        "all", "every", "each", "any", "no", "none", "only", "both",
        "at least", "at most", "exactly", "always", "never",
        "所有", "每个", "任一", "仅", "至少", "至多", "恰好", "全部",
    }
    assert _as_set(module.CONDITION_LEADERS) == {
        "when", "if", "unless", "whenever", "while", "only when", "only if",
        "except", "当", "若", "除非",
    }
    assert _as_set(module.QUESTION_AUXILIARIES) == {
        "Are", "Is", "Do", "Does", "Did", "Can", "Could", "Will", "Would",
        "Should", "Shall", "May", "Must", "Has", "Have", "Had",
    }
    assert _as_set(module.PREDICATE_LEADERS) == {
        "defined", "define", "specified", "documented", "quantified", "clarified",
        "addressed", "included", "excluded", "required", "consistent",
        "measurable", "measured", "covered", "identified", "validated",
        "verified", "tracked", "mapped", "referenced", "resolved", "tested",
        "described", "listed",
    }
    assert module.TRACEABILITY_FLOOR_PERCENT == 80
    assert module.SOFT_CAP_ITEMS == 40
    assert tuple(module.LINT_RULES) == LINT_RULES

    tiers = _tier_map(module.MODAL_VERBS)
    assert tiers["strong"] == {"MUST", "MUST NOT", "SHALL", "SHALL NOT"}
    assert tiers["medium"] == {"SHOULD", "SHOULD NOT"}
    assert tiers["weak"] == {"MAY"}

    label_tuples = [
        value for value in vars(module).values()
        if isinstance(value, (tuple, list)) and tuple(value) == FIVE_LABELS
    ]
    assert label_tuples, (
        "module must define the five structural check labels in fixed order "
        f"{FIVE_LABELS} as a module-level tuple"
    )

    tree = ast.parse(ENGINE.read_text(encoding="utf-8"))
    counts = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            names = [t.id for t in node.targets if isinstance(t, ast.Name)]
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            names = [node.target.id]
        else:
            continue
        for name in names:
            counts[name] = counts.get(name, 0) + 1
    for name in NAMED_CONSTANTS:
        assert counts.get(name) == 1, (
            f"{name} must be assigned exactly once at module level "
            f"(found {counts.get(name)})"
        )
