"""Contract tests for contracts/scope-and-containment.contract.md — C-401…C-410 (Feature 128).

Subject: verbatim commission Input, the four adjacent points, single-owner/pointer discipline,
mirror and runner invocation forms, distribution shape, pinned-test maintenance, zero new
mechanism, writing discipline and the closed-set claim on plan.md.
"""
from __future__ import annotations

import ast
import re
import subprocess
import sys
from pathlib import Path

import pytest

from script_api import load_engine_module, run_engine_in_process

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
SPEC_DIR = ROOT / ".specify" / "specs" / "128-requirements-sc-acceptance"
REQUIREMENTS = SPEC_DIR / "requirements.md"
PLAN = SPEC_DIR / "plan.md"
GUIDELINES = ROOT / "shared" / "guidelines" / "requirements-guidelines.md"
ACCEPTANCE_HARDENING = ROOT / "shared" / "workflow" / "acceptance-hardening.md"
EXPRESSION_GATES = ROOT / "shared" / "workflow" / "expression-gates.md"
ROSTER = ROOT / "shared" / "declarations" / "facts" / "driver-gate-roster.yaml"
TEMPLATE_REQ = ROOT / "templates" / "requirements-template.md"
TEMPLATE_PLAN = ROOT / "templates" / "plan-template.md"
CREATE_REQ_SKILL = ROOT / "skills" / "internal" / "create-requirements" / "SKILL.md"
CREATE_PLAN_SKILL = ROOT / "skills" / "internal" / "create-plan" / "SKILL.md"
ANALYZE_SKILL = ROOT / "skills" / "internal" / "analyze-artifacts" / "SKILL.md"
ANALYZE_REPORT_REF = ROOT / "skills" / "internal" / "analyze-artifacts" / "references" / "validation-and-report.md"
CLARIFY_TAXONOMY = ROOT / "shared" / "constants" / "clarify-taxonomy.md"
MANAGE_CONSTITUTION = ROOT / "skills" / "internal" / "manage-constitution" / "SKILL.md"
DOCS_REQ = ROOT / "docs" / "reference" / "commands" / "requirements.md"
VALIDATOR = ROOT / "scripts" / "python" / "validate-requirements.py"
SYNC_MIRRORS = ROOT / "scripts" / "python" / "sync-mirrors.py"
RUN_TESTS = ROOT / "scripts" / "bash" / "run-tests.sh"
GATE = ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts" / "pre-analyze-check.py"
SRC_INIT = ROOT / "src" / "specify_cli" / "__init__.py"
PIN_CHECKER_TEST = ROOT / "tests" / "contract" / "test_requirements_checker.py"
PIN_FORM_TEST = ROOT / "tests" / "contract" / "test_checker_form.py"
PIN_EAS_TEST = ROOT / "tests" / "contract" / "test_expected_artifact_set_contract.py"
SCANNER = ROOT / ".specify" / "scripts" / "python" / "scan-confirmation-gates.py"

AUTH = "处理所有的feedback,对于较大的改动可以使用并发的子代理执行sdd-loop-driver技能进行完整的sdd流程"
BACKLOG_390 = (
    "requirements 模板缺 Assumptions/Open Questions 与 architecture 章节; "
    "technology-agnostic 指南与 execution-class 契约规范冲突需声明例外; "
    "SC→acceptance scenario 计划门 | `templates/requirements-template.md`, `templates/plan-template.md`"
)
BACKLOG_385 = (
    "plan/requirements: expression-class Phase-1 artifacts 仍无条件; SC 验收场景门禁缺; "
    "post-remediation restatement sweep 仅一跳; derived-count revisit; "
    "constitution sync propagation 固定模板 | `skills/internal/create-plan/SKILL.md`, "
    "`skills/internal/create-requirements/SKILL.md`, `skills/internal/manage-constitution/SKILL.md`"
)
BASELINE_SHA = "3152eaa216f281b881e5df14ca68180fac3e142c"
SOURCE_SCAN_DIRS = ("shared", "templates", "skills", "docs", "scripts")
ADJACENT_FILES = (CREATE_PLAN_SKILL, ANALYZE_SKILL, ANALYZE_REPORT_REF, CLARIFY_TAXONOMY, MANAGE_CONSTITUTION)


def _read(path: Path) -> str:
    assert path.is_file(), "missing subject file: %s" % path
    return path.read_text(encoding="utf-8")


def _findings_with_checks(source: str, name: str) -> set[str]:
    tree = ast.parse(source)
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id == name
                and isinstance(node.value, ast.Set)):
            return {elt.value for elt in node.value.elts if isinstance(elt, ast.Constant)}
    raise AssertionError("pin %s is missing" % name)


# --------------------------------------------------------------------------- #
# C-401 — verbatim commission Input
# --------------------------------------------------------------------------- #

def test_c401_input_carries_commission_text_verbatim():
    assert len(AUTH) == 60, "authorization literal length drifted: %d" % len(AUTH)
    assert len(BACKLOG_390) == 211, "backlog 390 literal length drifted: %d" % len(BACKLOG_390)
    assert len(BACKLOG_385) == 306, "backlog 385 literal length drifted: %d" % len(BACKLOG_385)
    text = _read(REQUIREMENTS)
    start = text.index("**Input**")
    end = text.index("## Related Feature")
    region = text[start:end]
    for name, literal in (("USER_AUTH", AUTH), ("BACKLOG_390", BACKLOG_390), ("BACKLOG_385", BACKLOG_385)):
        assert literal in region, "C-401: %s is not carried verbatim in the **Input** region" % name


# --------------------------------------------------------------------------- #
# C-402 — adjacent four points zero-change anchors
# --------------------------------------------------------------------------- #

def test_c402_adjacent_four_points_keep_their_baseline_anchors():
    create_plan = _read(CREATE_PLAN_SKILL)
    lines = create_plan.splitlines()
    p1 = next((i for i, l in enumerate(lines) if l.startswith("## Phase 1: Design & Contracts")), None)
    assert p1 is not None, "C-402: create-plan § Phase 1 heading is missing"
    phase1 = []
    for line in lines[p1 + 1:]:
        if line.startswith("## "):
            break
        phase1.append(line)
    phase1_text = "\n".join(phase1)
    assert "**Prerequisites:** Technical Context defined and unknowns resolved." in phase1_text
    assert "**Output**: data-model.md, /contracts/*, quickstart.md, feature-ref.md" in phase1_text

    analyze_lines = _read(ANALYZE_SKILL).splitlines()
    assert len(analyze_lines) >= 43, "C-402: analyze-artifacts SKILL truncated"
    assert "one-hop neighbors" in analyze_lines[42], (
        "C-402: analyze-artifacts line 43 must keep the one-hop restatement sweep anchor"
    )
    assert "Rerun delta" in _read(ANALYZE_REPORT_REF), (
        "C-402: analyze-artifacts validation-and-report must keep the rerun delta anchor"
    )

    taxonomy_lines = _read(CLARIFY_TAXONOMY).splitlines()
    assert len(taxonomy_lines) >= 95, "C-402: clarify-taxonomy truncated"
    assert "Derived-count revisit" in taxonomy_lines[94], (
        "C-402: clarify-taxonomy line 95 must keep the derived-count revisit anchor"
    )

    constitution = _read(MANAGE_CONSTITUTION)
    heading = "### Step 4 — Consistency propagation checklist"
    assert heading in constitution.splitlines(), "C-402: manage-constitution § Step 4 heading missing"
    idx = constitution.splitlines().index(heading)
    c_lines = constitution.splitlines()
    body = []
    for line in c_lines[idx + 1:]:
        if line.startswith("### "):
            break
        body.append(line)
    body_text = "\n".join(body)
    for path_token in (
        "/.specify/templates/plan-template.md",
        "/.specify/templates/requirements-template.md",
        "/.specify/templates/tasks-template.md",
        "/README.md",
        "/docs/tutorials/quickstart.md",
    ):
        assert path_token in body_text, (
            "C-402: manage-constitution § Step 4 fixed propagation list lost %r" % path_token
        )


# --------------------------------------------------------------------------- #
# C-403 — single owner, pointer-not-copy
# --------------------------------------------------------------------------- #

def _files_with_heading(heading: str) -> list[Path]:
    hits = []
    for sub in SOURCE_SCAN_DIRS:
        base = ROOT / sub
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            if any(line.strip() == heading for line in path.read_text(encoding="utf-8").splitlines()):
                hits.append(path)
    return hits


def test_c403_single_definition_points_and_check_name_roster():
    section_hits = _files_with_heading("## Section Contract (三节契约)")
    assert section_hits == [GUIDELINES], (
        "C-403: Section Contract definition point must be unique to guidelines; found %r"
        % [str(p.relative_to(ROOT)) for p in section_hits]
    )
    exception_hits = _files_with_heading("## Technology-Agnostic Exception (类作用域例外)")
    assert exception_hits == [GUIDELINES], (
        "C-403: exception definition point must be unique to guidelines; found %r"
        % [str(p.relative_to(ROOT)) for p in exception_hits]
    )
    coverage_heading = "## Success Criteria Acceptance Coverage"
    owner_hits = []
    for sub in ("shared", "docs"):
        for path in sorted((ROOT / sub).rglob("*.md")):
            if any(line.strip() == coverage_heading for line in path.read_text(encoding="utf-8").splitlines()):
                owner_hits.append(path)
    assert owner_hits == [ACCEPTANCE_HARDENING], (
        "C-403: coverage semantics definition point must be unique to acceptance-hardening; found %r"
        % [str(p.relative_to(ROOT)) for p in owner_hits]
    )
    assert _read(ACCEPTANCE_HARDENING).splitlines().count(coverage_heading) == 1
    assert _read(TEMPLATE_PLAN).splitlines().count(coverage_heading) == 1, (
        "C-403: plan template must carry the skeleton heading exactly once"
    )
    roster_text = _read(ROSTER)
    assert roster_text.count("sc-acceptance-coverage") == 1, (
        "C-403: the check name must have exactly one definition point in the roster"
    )
    assert "sc-acceptance-coverage" not in _read(EXPRESSION_GATES), (
        "C-403: expression-gates owner table must point at the roster, not restate the check name"
    )


def test_c403_consumer_pointers_resolve_to_existing_owner_files():
    owners = (GUIDELINES, ACCEPTANCE_HARDENING, EXPRESSION_GATES, ROSTER)
    for owner in owners:
        assert owner.is_file(), "C-403: owner file missing: %s" % owner
    template_text = _read(TEMPLATE_REQ)
    assert "requirements-guidelines.md" in template_text, (
        "C-403: requirements template must point at the rules owner"
    )
    for path in (TEMPLATE_REQ, CREATE_REQ_SKILL, DOCS_REQ):
        text = _read(path)
        refs = re.findall(r"(?:\.specify/)?(?:shared/[A-Za-z0-9_./-]+\.md|skills/[A-Za-z0-9_./-]+\.md|[A-Za-z0-9_./-]+\.yaml)", text)
        assert refs, "C-403: %s carries no owner pointer reference" % path.relative_to(ROOT)
    assert "requirements-guidelines.md" in _read(DOCS_REQ), (
        "C-403: docs command page must point at the rules owner"
    )


# --------------------------------------------------------------------------- #
# C-404 — framework source, mirrors, distribution
# --------------------------------------------------------------------------- #

def test_c404_mirror_and_runner_invocation_forms_parse_against_help():
    py_help = subprocess.run([sys.executable, str(SYNC_MIRRORS), "--help"], cwd=str(ROOT),
                             capture_output=True, text=True)
    assert py_help.returncode == 0, py_help.stderr
    for flag in ("--check", "--write", "--only"):
        assert flag in py_help.stdout + py_help.stderr, "sync-mirrors interface lacks %s" % flag

    runner_help = subprocess.run(["bash", str(RUN_TESTS), "--help"], cwd=str(ROOT),
                                 capture_output=True, text=True)
    assert runner_help.returncode == 0, runner_help.stderr
    runner_out = runner_help.stdout + runner_help.stderr
    for token in ("--names-out", "--full", "pytest arguments"):
        assert token in runner_out, "run-tests.sh interface lacks %s" % token

    gate_help = subprocess.run([sys.executable, str(GATE), "--help"], cwd=str(ROOT),
                               capture_output=True, text=True)
    assert gate_help.returncode == 0, gate_help.stderr
    for flag in ("--spec-dir", "--stage", "--repo"):
        assert flag in gate_help.stdout + gate_help.stderr, "gate interface lacks %s" % flag


def test_c404_fresh_init_distribution_shape_covers_both_templates(tmp_path):
    text = _read(SRC_INIT)
    start = text.find("def copy_local_templates")
    assert start != -1, "C-404: copy_local_templates is missing"
    end = text.find("\ndef ", start + 1)
    segment = text[start:] if end == -1 else text[start:end]
    assert "templates" in segment and "shutil.copy2" in segment, (
        "C-404: copy_local_templates must copy the templates directory into the fresh init tree"
    )
    for template in (TEMPLATE_REQ, TEMPLATE_PLAN):
        assert template.is_file(), "C-404: distribution source template missing: %s" % template
        mirror = ROOT / ".specify" / "templates" / template.name
        assert mirror.is_file(), "C-404: template mirror missing: %s" % mirror

    from specify_cli import copy_local_templates

    fresh = tmp_path / "fresh-init"
    copy_local_templates(fresh, "qoder", "sh")
    copied_plan = fresh / ".specify" / "templates" / "plan-template.md"
    copied_req = fresh / ".specify" / "templates" / "requirements-template.md"
    assert copied_plan.is_file() and copied_req.is_file(), (
        "C-404: fresh copy_local_templates must deliver both templates"
    )
    assert "## Success Criteria Acceptance Coverage" in copied_plan.read_text(encoding="utf-8"), (
        "C-404: fresh copy of plan template must carry the coverage section"
    )
    req_text = copied_req.read_text(encoding="utf-8")
    for heading in ("## Assumptions", "## Open Questions", "## Architecture"):
        assert heading in req_text, (
            "C-404: fresh copy of requirements template must carry %s" % heading
        )


# --------------------------------------------------------------------------- #
# C-405 — pinned test maintenance
# --------------------------------------------------------------------------- #

def test_c405_pins_are_maintained_without_weakening():
    checker_src = _read(PIN_CHECKER_TEST)
    checks_pin = _findings_with_checks(checker_src, "REQUIREMENTS_CHECKS")
    assert "assumptions-required" in checks_pin, "C-405: REQUIREMENTS_CHECKS pin must include the new label"
    pin_line = next((l for l in checker_src.splitlines() if "REQUIREMENTS_CHECKS_053 =" in l), "")
    assert '"assumptions-required"' in pin_line, "C-405: 053 exemption must include assumptions-required"
    form_line = next((l for l in _read(PIN_FORM_TEST).splitlines() if "VR_CHECKS - {" in l), "")
    assert "assumptions-required" in form_line, "C-405: checker_form exemption must include assumptions-required"

    eas_source = _read(PIN_EAS_TEST)
    tree = ast.parse(eas_source)
    sequence = None
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id == "PLAN_H2_SEQUENCE"):
            sequence = [elt.value for elt in node.value.elts if isinstance(elt, ast.Constant)]
    assert sequence is not None and len(sequence) == 12, (
        "C-405: PLAN_H2_SEQUENCE pin must be re-pinned to 12 entries"
    )
    assert sequence[-1] == "## Success Criteria Acceptance Coverage"

    req_clarity = next((l for l in _read(EXPRESSION_GATES).splitlines() if "G-req-clarity" in l), "")
    assert "assumptions-required" in req_clarity, (
        "C-405: expression-gates G-req-clarity row must name the new label"
    )


# --------------------------------------------------------------------------- #
# C-406 — zero new mechanism
# --------------------------------------------------------------------------- #

def test_c406_zero_new_mechanism_structural_checks():
    py_dir = ROOT / "scripts" / "python"
    assert list(py_dir.glob("*sc-acceptance*")) == [], "C-406: no second gate script may be added"
    for name in ("check-sc-coverage.py", "sc-acceptance-coverage.py", "validate-sc-coverage.py"):
        assert not (py_dir / name).exists(), "C-406: second gate script %s must not exist" % name
    gate_dir = ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts"
    assert list(gate_dir.glob("*sc*coverage*")) == [], "C-406: no second gate script in the driver"
    assert list(gate_dir.glob("*acceptance*")) == [], "C-406: no second gate script in the driver"

    command_templates = ROOT / "templates" / "commands"
    assert list(command_templates.glob("*acceptance*")) == []
    assert list(command_templates.glob("*coverage*")) == []
    assert list((ROOT / "shared" / "declarations" / "facts").glob("*sc-acceptance*")) == [], (
        "C-406: no second classification data file may be added"
    )

    gates_text = _read(EXPRESSION_GATES)
    plan_ids = set()
    for line in gates_text.splitlines():
        if line.strip().startswith("| plan |"):
            plan_ids.update(re.findall(r"`(G-plan-[a-z-]+)`", line))
    assert plan_ids == {"G-plan-fact", "G-plan-structure"}, (
        "C-406: the plan stage keeps its two existing operators only: %r" % plan_ids
    )
    assert "**面数 = 6**" in _read(EXPRESSION_GATES), "C-406: the six-face closed set is unchanged"

    scan = subprocess.run([sys.executable, str(SCANNER), "--summary"], cwd=str(ROOT),
                          capture_output=True, text=True)
    assert scan.returncode == 0, scan.stderr
    assert "blocking confirmation gates: 30" in scan.stdout, scan.stdout
    assert "violations (reversible still blocking): 0" in scan.stdout or \
        "violations (reversible gates still blocking): 0" in scan.stdout, scan.stdout


# --------------------------------------------------------------------------- #
# C-407 / C-408 — writing discipline and owner body anchors
# --------------------------------------------------------------------------- #

def test_c407_requirements_validator_clean_and_no_active_clarification_markers():
    r = run_engine_in_process(VALIDATOR, [str(REQUIREMENTS)])
    assert r.returncode == 0, "C-407: own requirements.md must pass the validator: %s\n%s" % (r.stdout, r.stderr)
    assert "0 error(s), 0 warning(s)" in r.stdout, r.stdout
    text = _read(REQUIREMENTS)
    assert not re.search(r"(?<!`)\[NEEDS CLARIFICATION:", text), (
        "C-407: no active NEEDS CLARIFICATION marker may remain"
    )


def test_c408_existing_owner_body_anchors_preserved():
    hardening = _read(ACCEPTANCE_HARDENING)
    headings = [
        "## Feature Status", "## Verification Vocabulary", "## Gates", "## Closure Verdict",
        "## Runtime Stack & Dependency Ownership", "## Execution Premises", "## Inherited Blockers",
        "## Schema Uniqueness", "## Review Composition", "## Extension Points",
    ]
    lines = hardening.splitlines()
    positions = []
    for heading in headings:
        assert heading in lines, "C-408: acceptance-hardening lost its %r section" % heading
        positions.append(lines.index(heading))
    assert positions == sorted(positions), "C-408: acceptance-hardening section order changed"
    for anchor in (
        "### The closed six-value status set",
        "### The smoke record — three fields, exactly one per feature",
        "### The red-run record — five fields, one labeled block per red-first observation",
    ):
        assert anchor in hardening, "C-408: acceptance-hardening lost anchor %r" % anchor

    gates = _read(EXPRESSION_GATES)
    for operator in (
        "G-req-clarity", "G-req-evidence", "G-clarify-clarity", "G-clarify-reader",
        "G-plan-fact", "G-plan-structure", "G-tasks-fact", "G-tasks-evidence",
        "G-checklist-reader", "G-checklist-duplicate", "G-analyze-fact", "G-analyze-review",
        "G-implement-structure", "G-implement-reader", "G-review-review", "G-review-fact",
    ):
        assert operator in gates, "C-408: expression-gates lost operator %s" % operator

    guidelines = _read(GUIDELINES)
    for anchor in (
        "## Specification Quality Validation",
        "### Create Spec Quality Checklist",
        "### Validation Process",
        "### Handle Validation Results",
        "## General Guidelines",
        "### Quick Rules",
        "### Stability and containment claims",
        "### Section Requirements",
        "### For AI Generation",
        "### Success Criteria Guidelines",
        "User-facing wording and context rules are defined once in `.specify/shared/guidelines/user-facing-comprehension.md`",
        "Stability / containment claims name a baseline referent and a derivable allowed-delta set",
        "Record defaults in the Assumptions section",
    ):
        assert anchor in guidelines, "C-408: guidelines lost anchor %r" % anchor

    skill = _read(CREATE_REQ_SKILL)
    for anchor in (
        "### 1. Generate short name", "### 4. Load the template", "### 6. Write the spec",
        "### 7. Quality validation (checker FIRST, checklist postponed)",
        "## Programmatic Contract", "## Wrap-up",
    ):
        assert anchor in skill, "C-408: create-requirements SKILL lost anchor %r" % anchor


# --------------------------------------------------------------------------- #
# C-409 — closed-set claim five elements on plan.md
# --------------------------------------------------------------------------- #

def test_c409_plan_closed_set_claim_five_elements():
    plan = _read(PLAN)
    assert BASELINE_SHA in plan, "C-409: plan must name the baseline referent commit"
    assert "Expected Artifact Set" in plan, "C-409: plan must name the Expected Artifact Set comparison unit"
    assert "证据落点类" in plan or "Evidence sink" in plan, (
        "C-409: plan must name the evidence-sink class as part of the comparison unit"
    )
    assert "allowed delta" in plan.lower() or "允许差异" in plan, (
        "C-409: plan must declare the allowed-delta class"
    )
    assert "test-evidence/" in plan, "C-409: plan must name the evidence-sink path family"
    assert "Mirror Obligations" in plan and "sync-mirrors.py" in plan, (
        "C-409: plan must pin mirror projections derived from edited sources"
    )
    assert "逐字节一致" in plan or "byte-identical" in plan, (
        "C-409: plan must state the byte-identical requirement"
    )
    assert "MUST NOT 改写" in plan or "MUST NOT be rewritten" in plan, (
        "C-409: plan must prohibit rewriting outside the allowed delta"
    )
    assert "30 blocking / 0 violations" in plan and "0 violations" in plan, (
        "C-409: plan must record the zero-new-violation baseline"
    )
