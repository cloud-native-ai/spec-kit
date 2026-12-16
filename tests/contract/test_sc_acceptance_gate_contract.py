"""Contract tests for contracts/sc-acceptance-coverage-gate.contract.md — C-301…C-309 (Feature 128).

Subject: the deterministic plan-stage `sc-acceptance-coverage` check, the plan template mapping
section, the roster/operator declarations, the create-plan Step 5 wiring and the requirements-side
SC citation support.
"""
from __future__ import annotations

import ast
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from script_api import run_engine_in_process

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
GATE = ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts" / "pre-analyze-check.py"
VALIDATOR = ROOT / "scripts" / "python" / "validate-requirements.py"
FIXTURES = ROOT / "tests" / "fixtures" / "requirements-sc-acceptance" / "gate"
PLAN_TEMPLATE = ROOT / "templates" / "plan-template.md"
REQUIREMENTS_TEMPLATE = ROOT / "templates" / "requirements-template.md"
GUIDELINES = ROOT / "shared" / "guidelines" / "requirements-guidelines.md"
ROSTER = ROOT / "shared" / "declarations" / "facts" / "driver-gate-roster.yaml"
EXPRESSION_GATES = ROOT / "shared" / "workflow" / "expression-gates.md"
CREATE_PLAN_SKILL = ROOT / "skills" / "internal" / "create-plan" / "SKILL.md"
PLAN_H2_PIN_TEST = ROOT / "tests" / "contract" / "test_expected_artifact_set_contract.py"
ACCEPTANCE_FIXTURES = ROOT / "tests" / "fixtures" / "acceptance-hardening"
WIRED_TEST = ROOT / "tests" / "contract" / "test_expression_gate_wiring.py"

PLAN_H2_EXPECTED = [
    "## Summary",
    "## Technical Context",
    "## Constitution Check",
    "## Decision Tensions",
    "## Project Structure",
    "## Fact Impact Sweep",
    "## Execution Premises",
    "## Inherited Blockers",
    "## Document Structure",
    "## Complexity Tracking",
    "## Phase 1: Design Artifacts Summary",
    "## Success Criteria Acceptance Coverage",
]
SIX_PLAN_FIXTURES = (
    "positive", "inherited-clean", "inherited-mutation",
    "premise-mutation", "runtime-gap-mutation", "runtime-zero-row",
)
SCENARIO_LOCATOR = re.compile(r"US(\d+)\s*场景\s*\d+")
GIVEN_WHEN_THEN = (re.compile(r"\bGiven\b", re.I), re.compile(r"\bWhen\b", re.I), re.compile(r"\bThen\b", re.I))


def _read(path: Path) -> str:
    assert path.is_file(), "missing subject file: %s" % path
    return path.read_text(encoding="utf-8")


def _gate(case_dir: Path):
    r = run_engine_in_process(GATE, [
        "--spec-dir", str(case_dir), "--stage", "plan", "--repo", str(ROOT),
    ])
    assert r.stdout.strip(), (
        "gate produced no JSON for %s: rc=%r stderr=%s" % (case_dir.name, r.returncode, r.stderr)
    )
    try:
        record = json.loads(r.stdout)
    except json.JSONDecodeError as exc:
        raise AssertionError("gate stdout is not JSON for %s: %r (%s)" % (case_dir.name, r.stdout[:200], exc))
    return r, record


def _coverage_findings(record):
    return [f for f in record.get("findings", []) if f.get("check") == "sc-acceptance-coverage"]


def _error_checks(record):
    return {f.get("check") for f in record.get("findings", []) if f.get("severity") == "error"}


def _messages(findings):
    return " || ".join(str(f.get("message", "")) for f in findings)


def _canon_findings(record):
    return sorted(
        (f.get("check"), f.get("path"), f.get("line"), f.get("severity"), f.get("message"))
        for f in record.get("findings", [])
    )


def _yaml_block(text: str, key: str):
    lines = text.splitlines()
    idx = next((i for i, l in enumerate(lines) if l.strip() == key + ":"), None)
    assert idx is not None, "missing YAML block %r in roster" % key
    base = len(lines[idx]) - len(lines[idx].lstrip())
    out = []
    for line in lines[idx + 1:]:
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        if indent <= base:
            break
        out.append(line)
    return out


def _yaml_list(text: str, key: str):
    items = []
    for line in _yaml_block(text, key):
        stripped = line.strip()
        if stripped.startswith("- "):
            items.append(stripped[2:].strip())
    return items


def _yaml_mapping_keys(text: str, key: str):
    keys = []
    block = _yaml_block(text, key)
    if not block:
        return keys
    block_indent = min(len(l) - len(l.lstrip()) for l in block)
    for line in block:
        indent = len(line) - len(line.lstrip())
        stripped = line.strip()
        if indent == block_indent and stripped.endswith(":") and not stripped.startswith("-"):
            keys.append(stripped[:-1].strip())
    return keys


def _parse_table(body_lines):
    header = None
    rows = []
    for line in body_lines:
        stripped = line.strip()
        if not stripped.startswith("|"):
            if header is not None and rows:
                break
            continue
        cells = [c.strip().strip("`").strip() for c in stripped.strip("|").split("|")]
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if all(set(c) <= set("-: ") for c in cells):
            continue
        rows.append(cells)
    return header, rows


def _plan_section_body(text: str, heading: str):
    lines = text.splitlines()
    idx = next((i for i, l in enumerate(lines) if l.strip() == heading), None)
    if idx is None:
        return None
    body = []
    for line in lines[idx + 1:]:
        if line.startswith("## "):
            break
        body.append(line)
    return body


def _valid_scenario_cell(cell: str, requirements_text: str) -> bool:
    if cell.strip() in ("", "-", "--", "—", "–"):
        return False
    stories = {int(n) for n in re.findall(r"^\s*###\s+User Story\s+(\d+)\b", requirements_text, re.M)}
    locator_ok = False
    for m in SCENARIO_LOCATOR.finditer(cell):
        if int(m.group(1)) in stories:
            locator_ok = True
    if locator_ok:
        return True
    positions = []
    for rx in GIVEN_WHEN_THEN:
        m = rx.search(cell)
        if m is None:
            return False
        positions.append(m.start())
    return positions == sorted(positions)


# --------------------------------------------------------------------------- #
# C-301 / C-302 / C-307 — gate matrix over the fixture pairs
# --------------------------------------------------------------------------- #

def test_c301_source_a_full_coverage_passes_expression_plan():
    r, record = _gate(FIXTURES / "covered-source-a")
    assert r.returncode == 0, "%s: %s" % (r.stdout, r.stderr)
    assert record["decision"] == "pass", record
    assert record["summary"]["errors"] == 0, record
    assert not _coverage_findings(record), record


def test_c301_source_b_full_coverage_passes_execution_plan():
    r, record = _gate(FIXTURES / "covered-source-b")
    assert r.returncode == 0, "%s: %s" % (r.stdout, r.stderr)
    assert record["decision"] == "pass", record
    assert record["summary"]["errors"] == 0, record
    assert not _coverage_findings(record), record
    plan = _read(FIXTURES / "covered-source-b" / "plan.md")
    requirements = _read(FIXTURES / "covered-source-b" / "requirements.md")
    body = _plan_section_body(plan, "## Success Criteria Acceptance Coverage")
    assert body is not None, "covered-source-b fixture must carry a coverage section"
    header, rows = _parse_table(body)
    assert header == ["sc", "acceptance scenario", "verification path / evidence"], header
    by_sc = {row[0]: row for row in rows}
    assert "SC-001" in by_sc and "SC-002" in by_sc, rows
    assert SCENARIO_LOCATOR.search(by_sc["SC-001"][1]), (
        "source-b fixture must exercise the US<n> 场景 <m> locator"
    )
    assert _valid_scenario_cell(by_sc["SC-002"][1], requirements), (
        "source-b fixture must exercise the plan-level Given/When/Then scenario"
    )


def test_c302_missing_sc_fails_naming_sc_002():
    r, record = _gate(FIXTURES / "missing-sc")
    assert r.returncode == 1, "missing-sc must exit 1: %s" % r.stdout
    assert record["decision"] == "fail", record
    findings = _coverage_findings(record)
    assert findings, "missing-sc must emit an sc-acceptance-coverage finding: %r" % record
    assert "SC-002" in _messages(findings), "the finding must name SC-002: %r" % findings
    assert _error_checks(record) == {"sc-acceptance-coverage"}, _error_checks(record)


def test_c302_unknown_sc_reference_fails_naming_sc_999():
    r, record = _gate(FIXTURES / "unknown-sc")
    assert r.returncode == 1, "unknown-sc must exit 1: %s" % r.stdout
    assert record["decision"] == "fail", record
    findings = _coverage_findings(record)
    assert findings, "unknown-sc must emit an sc-acceptance-coverage finding: %r" % record
    assert "SC-999" in _messages(findings), "the finding must name SC-999: %r" % findings


def test_c302_empty_scenario_cell_fails_naming_sc_002():
    r, record = _gate(FIXTURES / "empty-scenario")
    assert r.returncode == 1, "empty-scenario must exit 1: %s" % r.stdout
    assert record["decision"] == "fail", record
    findings = _coverage_findings(record)
    assert findings, "empty-scenario must emit an sc-acceptance-coverage finding"
    assert "SC-002" in _messages(findings), findings
    assert _error_checks(record) == {"sc-acceptance-coverage"}, _error_checks(record)


def test_c302_empty_evidence_cell_fails_naming_sc_002():
    r, record = _gate(FIXTURES / "empty-evidence")
    assert r.returncode == 1, "empty-evidence must exit 1: %s" % r.stdout
    assert record["decision"] == "fail", record
    findings = _coverage_findings(record)
    assert findings, "empty-evidence must emit an sc-acceptance-coverage finding"
    assert "SC-002" in _messages(findings), findings
    assert _error_checks(record) == {"sc-acceptance-coverage"}, _error_checks(record)


def test_c307_non_empty_invalid_scenario_locator_and_duplicate_rows_fail():
    plan = _read(FIXTURES / "duplicate-invalid" / "plan.md")
    requirements = _read(FIXTURES / "duplicate-invalid" / "requirements.md")
    body = _plan_section_body(plan, "## Success Criteria Acceptance Coverage")
    assert body is not None, "duplicate-invalid fixture must carry a coverage section"
    _, rows = _parse_table(body)
    sc001_rows = [row for row in rows if row and row[0] == "SC-001"]
    assert len(sc001_rows) >= 2, "duplicate-invalid must carry duplicate SC-001 rows: %r" % rows
    invalid_cells = [row[1] for row in sc001_rows if not _valid_scenario_cell(row[1], requirements)]
    assert invalid_cells and any(cell.strip() not in ("", "-", "--", "—", "–") for cell in invalid_cells), (
        "duplicate-invalid must carry a non-empty scenario cell with no valid locator: %r" % sc001_rows
    )
    r, record = _gate(FIXTURES / "duplicate-invalid")
    assert r.returncode == 1, "duplicate-invalid must exit 1: %s" % r.stdout
    assert record["decision"] == "fail", record
    findings = _coverage_findings(record)
    assert findings, "duplicate-invalid must emit an sc-acceptance-coverage finding"
    assert "SC-001" in _messages(findings), findings
    assert _error_checks(record) == {"sc-acceptance-coverage"}, _error_checks(record)


def test_c301_prose_only_mention_is_not_a_link():
    r, record = _gate(FIXTURES / "prose-only")
    assert r.returncode == 1, "prose-only must fail the uncovered SC-001: %s" % r.stdout
    assert record["decision"] == "fail", record
    findings = _coverage_findings(record)
    assert findings, "prose-only must emit an sc-acceptance-coverage finding"
    assert "SC-001" in _messages(findings), findings
    assert _error_checks(record) == {"sc-acceptance-coverage"}, _error_checks(record)


def test_c301_no_sc_definitions_pass_with_zero_uncovered():
    r, record = _gate(FIXTURES / "no-sc")
    assert r.returncode == 0, "no-sc must pass: %s\n%s" % (r.stdout, r.stderr)
    assert record["decision"] == "pass", record
    assert record["summary"]["errors"] == 0, record
    assert not _coverage_findings(record), record


def test_c307_repeated_runs_are_deterministic():
    for case in ("covered-source-b", "missing-sc"):
        r1, rec1 = _gate(FIXTURES / case)
        r2, rec2 = _gate(FIXTURES / case)
        assert r1.returncode == r2.returncode, case
        assert rec1["decision"] == rec2["decision"], case
        assert _canon_findings(rec1) == _canon_findings(rec2), case
        if case == "missing-sc":
            assert rec1["decision"] == "fail", rec1


def test_c307_execution_and_expression_plans_both_judged(tmp_path):
    r_exec, rec_exec = _gate(FIXTURES / "missing-sc")
    assert rec_exec["decision"] == "fail", rec_exec
    expression_copy = tmp_path / "missing-sc-expression"
    shutil.copytree(FIXTURES / "missing-sc", expression_copy)
    req = expression_copy / "requirements.md"
    req.write_text(
        req.read_text(encoding="utf-8").replace(
            "**Flow Class**: execution", "**Flow Class**: expression"
        ),
        encoding="utf-8",
    )
    r_expr, rec_expr = _gate(expression_copy)
    assert r_expr.returncode == 1, "expression-class plan must also be judged: %s" % r_expr.stdout
    assert rec_expr["decision"] == "fail", rec_expr
    assert "SC-002" in _messages(_coverage_findings(rec_expr)), _coverage_findings(rec_expr)
    assert "SC-002" in _messages(_coverage_findings(rec_exec)), _coverage_findings(rec_exec)


def test_c307_gate_invocation_form_parses_against_script_interface():
    help_run = subprocess.run(
        [sys.executable, str(GATE), "--help"], cwd=str(ROOT),
        capture_output=True, text=True,
    )
    assert help_run.returncode == 0, help_run.stderr
    for flag in ("--spec-dir", "--stage", "--repo"):
        assert flag in help_run.stdout + help_run.stderr, "gate interface lacks %s" % flag
    run = subprocess.run(
        [sys.executable, str(GATE.relative_to(ROOT)), "--spec-dir",
         "tests/fixtures/requirements-sc-acceptance/gate/covered-source-b",
         "--stage", "plan", "--repo", "."],
        cwd=str(ROOT), capture_output=True, text=True,
    )
    assert run.returncode == 0, "documented gate invocation form failed: %s\n%s" % (run.stdout, run.stderr)
    record = json.loads(run.stdout)
    assert record["stage"] == "plan" and record["decision"] == "pass", record


# --------------------------------------------------------------------------- #
# C-303 — plan template section
# --------------------------------------------------------------------------- #

def test_c303_plan_template_section_columns_position_and_guidance():
    text = _read(PLAN_TEMPLATE)
    headings = [l.strip() for l in text.splitlines() if l.startswith("## ")]
    new_heading = "## Success Criteria Acceptance Coverage"
    assert headings.count(new_heading) == 1, (
        "C-303: template must carry exactly one %s H2: %r" % (new_heading, headings)
    )
    assert headings[-1] == new_heading, (
        "C-303: the coverage section must be the last H2: %r" % headings
    )
    for earlier, later in (
        ("## Constitution Check", "## Decision Tensions"),
        ("## Decision Tensions", "## Project Structure"),
        ("## Project Structure", "## Fact Impact Sweep"),
    ):
        assert headings.index(earlier) < headings.index(later), (
            "C-303: adjacency %r -> %r broken" % (earlier, later)
        )
    body = _plan_section_body(text, new_heading)
    assert body is not None
    header, _ = _parse_table(body)
    assert header == ["sc", "acceptance scenario", "verification path / evidence"], (
        "C-303: coverage table columns must be SC / Acceptance scenario / Verification path / evidence: %r" % (header,)
    )
    body_text = "\n".join(body)
    lower = body_text.lower()
    assert "SC" in body_text and ("requirement" in lower or "requirements" in lower), (
        "C-303: guidance must state the mapping derives from requirements SC definitions"
    )
    assert ("redefine" in lower or "重定义" in body_text) and (
        "MUST NOT" in body_text or "不得" in body_text
    ), "C-303: guidance must forbid redefining SCs"
    assert "Given" in body_text and "When" in body_text and "Then" in body_text, (
        "C-303: guidance must state the plan-level Given/When/Then scenario form"
    )
    assert "场景" in body_text or "US<" in body_text or "US1" in body_text, (
        "C-303: guidance must state the requirements scenario locator form"
    )
    assert "finaliz" in lower or "定稿" in body_text, (
        "C-303: guidance must require filling before plan finalization"
    )
    assert "pre-analyze-check.py --stage plan" in body_text, (
        "C-303: guidance must require running pre-analyze-check.py --stage plan before finalization"
    )
    assert "report" in lower or "报告" in body_text, (
        "C-303: guidance must require reporting the gate reading"
    )
    for literal in ("in-scope", "signed-contract", "user-waived", "not-required", "verified", "resolved"):
        assert literal not in lower, (
            "C-303: plan template coverage text must not carry owner domain literal %r" % literal
        )


def test_c303_plan_h2_sequence_pin_re_pinned_to_twelve():
    source = _read(PLAN_H2_PIN_TEST)
    tree = ast.parse(source)
    value = None
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id == "PLAN_H2_SEQUENCE"):
            value = [elt.value for elt in node.value.elts if isinstance(elt, ast.Constant)]
    assert value is not None, "PLAN_H2_SEQUENCE pin is missing"
    assert value == PLAN_H2_EXPECTED, (
        "C-303: PLAN_H2_SEQUENCE pin must be re-pinned to the 12-entry sequence: %r" % value
    )


# --------------------------------------------------------------------------- #
# C-304 — roster and operator row
# --------------------------------------------------------------------------- #

def test_c304_roster_declares_check_blocking_not_strict_exempt():
    text = _read(ROSTER)
    checks = _yaml_list(text, "checks")
    assert "sc-acceptance-coverage" in checks, (
        "C-304: roster statement.checks must declare sc-acceptance-coverage: %r" % checks
    )
    strict_exempt = _yaml_list(text, "strict_exempt")
    assert "sc-acceptance-coverage" not in strict_exempt, (
        "C-304: sc-acceptance-coverage MUST NOT enter strict_exempt: %r" % strict_exempt
    )
    severity_block = "\n".join(_yaml_block(text, "severities"))
    assert "sc-acceptance-coverage" not in severity_block, (
        "C-304: severities block must stay unchanged (blocking call-site literal): %r" % severity_block
    )
    stages = _yaml_mapping_keys(text, "stages")
    assert stages == ["requirements", "plan", "tasks"], (
        "C-304: roster stages must stay requirements/plan/tasks: %r" % stages
    )


def test_c304_expression_gates_plan_row_points_to_owner_and_roster_without_new_operator():
    text = _read(EXPRESSION_GATES)
    assert "sc-acceptance-coverage" not in text, (
        "C-304: expression-gates.md must not restate the check-name roster (pointer only)"
    )
    plan_rows = [l for l in text.splitlines() if l.strip().startswith("| plan |")]
    assert len(plan_rows) == 2, "C-304: the stage operator table must keep exactly two plan rows: %r" % plan_rows
    operator_ids = set()
    for row in plan_rows:
        operator_ids.update(re.findall(r"`(G-plan-[a-z-]+)`", row))
    assert operator_ids == {"G-plan-fact", "G-plan-structure"}, operator_ids
    fact_row = next((r for r in plan_rows if "G-plan-fact" in r), "")
    assert "pre-analyze-check.py --stage plan" in fact_row, (
        "C-304: G-plan-fact row must still name the plan-stage gate entry"
    )
    assert "acceptance-hardening.md" in fact_row and "Success Criteria Acceptance Coverage" in fact_row, (
        "C-304: G-plan-fact row must point at the coverage semantics owner section"
    )
    assert "driver-gate-roster.yaml" in fact_row, (
        "C-304: G-plan-fact row must point at the check-name roster"
    )


# --------------------------------------------------------------------------- #
# C-305 — create-plan workflow
# --------------------------------------------------------------------------- #

def test_c305_create_plan_step5_requires_coverage_and_gate_run_with_phase1_unchanged():
    text = _read(CREATE_PLAN_SKILL)
    lines = text.splitlines()
    idx = next((i for i, l in enumerate(lines) if l.startswith("### Step 5")), None)
    assert idx is not None, "C-305: create-plan SKILL carries no Step 5 section"
    step5 = []
    for line in lines[idx + 1:]:
        if line.startswith("## ") or line.startswith("### "):
            break
        step5.append(line)
    step5_text = "\n".join(step5)
    assert "Success Criteria Acceptance Coverage" in step5_text, (
        "C-305: Step 5 finalization must require filling the coverage section"
    )
    assert "pre-analyze-check.py --stage plan" in step5_text, (
        "C-305: Step 5 finalization must require running the plan-stage gate"
    )
    assert ("report" in step5_text.lower() or "报告" in step5_text), (
        "C-305: Step 5 finalization must require reporting the gate reading"
    )

    p1 = next((i for i, l in enumerate(lines) if l.startswith("## Phase 1: Design & Contracts")), None)
    assert p1 is not None, "C-305: the § Phase 1 section must be preserved"
    phase1 = []
    for line in lines[p1 + 1:]:
        if line.startswith("## "):
            break
        phase1.append(line)
    phase1_text = "\n".join(phase1)
    assert "**Prerequisites:** Technical Context defined and unknowns resolved." in phase1_text, (
        "C-305: § Phase 1 prerequisites line must be unchanged"
    )
    assert "**Output**: data-model.md, /contracts/*, quickstart.md, feature-ref.md" in phase1_text, (
        "C-305: § Phase 1 output line must be unchanged (adjacent point 1 zero change)"
    )
    assert "1. **Extract entities from feature spec**" in phase1_text, (
        "C-305: § Phase 1 body must be unchanged"
    )


# --------------------------------------------------------------------------- #
# C-306 / C-308 — requirements-side support and fixture compatibility
# --------------------------------------------------------------------------- #

def test_c306_requirements_side_requires_sc_citation_and_ref_resolvable_covers_it(tmp_path):
    template = _read(REQUIREMENTS_TEMPLATE)
    lines = template.splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("## User Scenarios & Testing")), None)
    assert start is not None, "requirements template lost its User Scenarios section"
    body = []
    for line in lines[start + 1:]:
        if line.startswith("## "):
            break
        body.append(line)
    body_text = "\n".join(body)
    lower = body_text.lower()
    assert "**Acceptance Scenarios**" in body_text, "C-306: template must keep Acceptance Scenarios"
    assert "SC-" in body_text, (
        "C-306: Acceptance Scenarios guidance must require referencing the covered SC-NNN"
    )
    assert "Given" in body_text and "When" in body_text and "Then" in body_text, (
        "C-306: Given/When/Then structure must be preserved"
    )
    assert any(token in lower or token in body_text for token in (
        "Success Criteria Acceptance Coverage", "acceptance coverage", "coverage gate",
        "pre-analyze-check", "覆盖门禁",
    )), "C-306: template guidance must explain the plan coverage gate consumption"

    guidelines = _read(GUIDELINES)
    gl_lower = guidelines.lower()
    assert "Acceptance Scenarios" in guidelines and "SC-" in guidelines, (
        "C-306: requirements guidelines must require scenario lines to cite SC-NNN"
    )
    assert any(token in gl_lower or token in guidelines for token in (
        "Success Criteria Acceptance Coverage", "acceptance coverage", "coverage gate",
        "pre-analyze-check", "覆盖门禁",
    )), "C-306: guidelines must explain how the plan coverage gate consumes the links"

    good = tmp_path / "good.md"
    good.write_text(
        "# Spec\n\n## Requirements\n\n- **FR-001**: a\n- **SC-001**: b\n\n"
        "## User Scenarios & Testing\n\n**Acceptance Scenarios**:\n\n"
        "1. **Given** x, **When** y, **Then** z (SC-001).\n",
        encoding="utf-8",
    )
    r = run_engine_in_process(VALIDATOR, [str(good)])
    assert r.returncode == 0, "C-306: defined SC reference in a scenario must pass: %s" % r.stdout
    bad = tmp_path / "bad.md"
    bad.write_text(good.read_text(encoding="utf-8").replace("(SC-001)", "(SC-009)"), encoding="utf-8")
    r = run_engine_in_process(VALIDATOR, [str(bad)])
    assert r.returncode == 1, "C-306: unresolved SC reference must fail: %s" % r.stdout
    assert "ref-resolvable" in r.stdout and "SC-009" in r.stdout, (
        "C-306: ref-resolvable must keep covering SC references in scenarios: %s" % r.stdout
    )


def test_c308_existing_plan_fixtures_carry_valid_coverage():
    for name in SIX_PLAN_FIXTURES:
        plan = _read(ACCEPTANCE_FIXTURES / name / "plan.md")
        body = _plan_section_body(plan, "## Success Criteria Acceptance Coverage")
        assert body is not None, (
            "C-308: fixture %s/plan.md must carry ## Success Criteria Acceptance Coverage" % name
        )
        header, rows = _parse_table(body)
        assert header == ["sc", "acceptance scenario", "verification path / evidence"], (
            "C-308: fixture %s coverage table columns drifted: %r" % (name, header)
        )
        sc_ids = {row[0] for row in rows if row}
        assert {"SC-001", "SC-002"} <= sc_ids, (
            "C-308: fixture %s must cover SC-001 and SC-002: %r" % (name, sc_ids)
        )
        assert "SC-001" in "\n".join(body) and "SC-002" in "\n".join(body), name


def test_c308_inline_wired_fixture_carries_a_coverage_link():
    text = _read(WIRED_TEST)
    start = text.find("def _wired_fixture")
    assert start != -1, "the wired fixture helper is missing"
    end = text.find("\ndef ", start + 1)
    segment = text[start:] if end == -1 else text[start:end]
    has_coverage = (
        "Success Criteria Acceptance Coverage" in segment
        or ("Acceptance Scenarios" in segment and "SC-001" in segment)
    )
    assert has_coverage, (
        "C-308: the inline _wired_fixture must carry a coverage link (source a or b)"
    )
