"""Contract tests for contracts/requirements-template-sections.contract.md — C-101…C-109 (Feature 128).

Subject: the requirements template three sections ([[STR-001]] / [[STR-002]] / [[STR-003]]),
the deterministic `assumptions-required` label on `scripts/python/validate-requirements.py`, the
owner rules in `shared/guidelines/requirements-guidelines.md`, the workflow/doc wiring and the
declared-class corpus safety.

Red-first (Constitution IV): red until the template sections, the seventh validator label, the
owner section and the consumer wiring land.
"""
from __future__ import annotations

import ast
import json
import re
from pathlib import Path

import pytest

from script_api import load_engine_module, run_engine_in_process

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "templates" / "requirements-template.md"
MIRROR_TEMPLATE = ROOT / ".specify" / "templates" / "requirements-template.md"
GUIDELINES = ROOT / "shared" / "guidelines" / "requirements-guidelines.md"
SKILL = ROOT / "skills" / "internal" / "create-requirements" / "SKILL.md"
DOCS_CMD = ROOT / "docs" / "reference" / "commands" / "requirements.md"
VALIDATOR = ROOT / "scripts" / "python" / "validate-requirements.py"
PIN_TEST = ROOT / "tests" / "contract" / "test_requirements_checker.py"
CHECKER_FORM_TEST = ROOT / "tests" / "contract" / "test_checker_form.py"
EXPRESSION_GATES = ROOT / "shared" / "workflow" / "expression-gates.md"
FIXTURES = ROOT / "tests" / "fixtures" / "requirements-sc-acceptance" / "sections"
SPECS = ROOT / ".specify" / "specs"

THREE_SECTIONS = ("## Assumptions", "## Open Questions", "## Architecture")
BASE_SIX = (
    "## Related Feature",
    "## User Scenarios & Testing",
    "## Requirements",
    "## Success Criteria",
    "## Shared Strings",
    "## Clarifications",
)
EXPECTED_H2 = (
    "## Related Feature",
    "## User Scenarios & Testing",
    "## Requirements",
    "## Success Criteria",
    "## Assumptions",
    "## Open Questions",
    "## Architecture",
    "## Shared Strings",
    "## Clarifications",
)
FINDING_LINE = re.compile(r"^(\d+): ([a-z-]+): (.*)$")


def _read(path: Path) -> str:
    assert path.is_file(), "missing subject file: %s" % path
    return path.read_text(encoding="utf-8")


def _h2(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.startswith("## ")]


def _section_body(text: str, heading: str) -> str:
    lines = text.splitlines()
    idx = next((i for i, line in enumerate(lines) if line.strip() == heading), None)
    assert idx is not None, "missing section %r" % heading
    body = []
    for line in lines[idx + 1:]:
        if line.startswith("## "):
            break
        body.append(line)
    return "\n".join(body)


def _sub_body(text: str, heading_prefix: str) -> str:
    lines = text.splitlines()
    idx = next((i for i, line in enumerate(lines) if line.startswith(heading_prefix)), None)
    assert idx is not None, "missing section %r" % heading_prefix
    body = []
    for line in lines[idx + 1:]:
        if line.startswith("### ") or line.startswith("## "):
            break
        body.append(line)
    return "\n".join(body)


def _comments(body: str) -> list[str]:
    return re.findall(r"<!--(.*?)-->", body, re.S)


def _run_validator(args):
    return run_engine_in_process(VALIDATOR, args)


def _finding_lines(stdout: str):
    out = []
    for line in stdout.splitlines():
        m = FINDING_LINE.match(line)
        if m:
            out.append((int(m.group(1)), m.group(2), m.group(3)))
    return out


def _findings_for_label(stdout: str, label: str):
    return [f for f in _finding_lines(stdout) if f[1] == label]


def _pin_set(source: str, name: str) -> set[str]:
    tree = ast.parse(source)
    for node in tree.body:
        if (isinstance(node, ast.Assign)
                and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id == name):
            if isinstance(node.value, ast.Set):
                return {elt.value for elt in node.value.elts if isinstance(elt, ast.Constant)}
    raise AssertionError("pin %s is missing from the test module" % name)


# --------------------------------------------------------------------------- #
# C-101 / C-102 — template three sections, guidance, existing preservation
# --------------------------------------------------------------------------- #

def test_c101_three_sections_sit_between_success_criteria_and_shared_strings_in_order():
    text = _read(TEMPLATE)
    headings = _h2(text)
    for heading in THREE_SECTIONS:
        assert headings.count(heading) == 1, (
            "C-101: the template must carry exactly one %r heading; found %r" % (heading, headings)
        )
    idx = {heading: headings.index(heading) for heading in THREE_SECTIONS}
    sc = next(i for i, h in enumerate(headings) if h.startswith("## Success Criteria"))
    shared = next(i for i, h in enumerate(headings) if h.startswith("## Shared Strings"))
    assert sc < idx["## Assumptions"] < idx["## Open Questions"] < idx["## Architecture"] < shared, (
        "C-101: section order must be Success Criteria -> STR-001 -> STR-002 -> STR-003 -> Shared Strings; "
        "got %r" % headings
    )


def test_c101_each_section_carries_author_guidance_comment_with_its_status_and_form():
    text = _read(TEMPLATE)
    bodies = {heading: _section_body(text, heading) for heading in THREE_SECTIONS}
    comments = {heading: "\n".join(_comments(bodies[heading])) for heading in THREE_SECTIONS}
    for heading in THREE_SECTIONS:
        assert comments[heading].strip(), (
            "C-101: %s must carry a directly-following author-guidance HTML comment" % heading
        )

    assumptions = comments["## Assumptions"]
    assert ("mandatory" in assumptions.lower() or "required" in assumptions.lower()
            or "必填" in assumptions), "C-101: Assumptions guidance must state its mandatory status"
    assert "None" in assumptions, "C-101: Assumptions guidance must state the explicit None form"
    assert ("declared" in assumptions.lower() or "Flow Class" in assumptions
            or "声明" in assumptions), "C-101: Assumptions guidance must scope to declared-class specs"

    oq = comments["## Open Questions"]
    assert ("optional" in oq.lower() or "可选" in oq), "C-101: Open Questions guidance must state optional status"
    assert "Q-NN" in oq, "C-101: Open Questions guidance must state the Q-NN item form"
    assert "deferred" in oq and "resolved" in oq, (
        "C-101: Open Questions guidance must name the deferred/resolved dispositions"
    )
    assert ("non-blocking" in oq.lower() or "非阻塞" in oq), (
        "C-101: Open Questions guidance must state non-blocking scope"
    )

    arch = comments["## Architecture"]
    assert ("optional" in arch.lower() or "可选" in arch), "C-101: Architecture guidance must state optional status"
    assert "FR" in arch and "SC" in arch, "C-101: Architecture guidance must relate to FR/SC"
    assert "plan" in arch.lower(), "C-101: Architecture guidance must state detailed design belongs to plan"
    arch_tokens = ("actor", "component", "boundar", "interface", "data flow", "constraint",
                   "参与者", "组件", "边界", "接口", "数据流", "约束")
    assert any(token in arch.lower() for token in arch_tokens), (
        "C-101: Architecture guidance must describe its requirement-level content form"
    )


def test_c101_three_sections_prefill_no_real_content():
    text = _read(TEMPLATE)
    for heading in THREE_SECTIONS:
        body = _section_body(text, heading)
        remainder = re.sub(r"<!--.*?-->", "", body, flags=re.S)
        assert remainder.strip() == "", (
            "C-101: %s must carry guidance only (no prefilled real content); leftover: %r"
            % (heading, remainder.strip()[:120])
        )


def test_c102_existing_sections_and_order_preserved():
    text = _read(TEMPLATE)
    headings = _h2(text)
    assert len(headings) == len(EXPECTED_H2), (
        "C-102: template H2 set changed beyond the three added sections: %r" % headings
    )
    for heading, prefix in zip(headings, EXPECTED_H2):
        assert heading.startswith(prefix), (
            "C-102: existing heading/order must be preserved; expected %r, got %r" % (prefix, heading)
        )


def test_c102_guidance_comments_carry_no_criteria_or_how_to_decide_text():
    text = _read(TEMPLATE)
    for token in ("behavior-oracle", "reader-oracle", "mixed-oracle"):
        assert token not in text, "C-102: template must not restate classification criteria (%r)" % token
    assert not re.search(r"^[^\n]*(判据|如何判定)", text, re.MULTILINE), (
        "C-102: template must not carry a how-to-decide sentence"
    )
    for heading in THREE_SECTIONS:
        comments = "\n".join(_comments(_section_body(text, heading)))
        assert not re.search(r"^\s*\|.*\|", comments, re.MULTILINE), (
            "C-102: %s guidance comment must not carry a criteria table" % heading
        )


def test_c102_mirror_is_byte_identical():
    source = TEMPLATE.read_bytes()
    mirror = MIRROR_TEMPLATE.read_bytes() if MIRROR_TEMPLATE.is_file() else None
    assert mirror == source, "C-102: templates mirror must be byte-identical to the source"


# --------------------------------------------------------------------------- #
# C-103 / C-104 — validator label and scope
# --------------------------------------------------------------------------- #

def test_c103_valid_declared_fixture_passes():
    r = _run_validator([str(FIXTURES / "valid-declared.md")])
    assert r.returncode == 0, "C-103: valid declared fixture must pass: %s\n%s" % (r.stdout, r.stderr)
    assert not _findings_for_label(r.stdout, "assumptions-required"), r.stdout


def test_c103_missing_assumptions_fixture_fails_naming_the_section():
    r = _run_validator([str(FIXTURES / "missing-assumptions.md")])
    assert r.returncode == 1, "C-103: missing Assumptions must exit 1: %s" % r.stdout
    findings = _findings_for_label(r.stdout, "assumptions-required")
    assert findings, "C-103: missing Assumptions must emit an assumptions-required finding: %s" % r.stdout
    assert any("Assumptions" in text for _, _, text in findings), findings


def test_c103_empty_assumptions_fixture_fails_naming_the_section():
    r = _run_validator([str(FIXTURES / "empty-assumptions.md")])
    assert r.returncode == 1, "C-103: empty Assumptions must exit 1: %s" % r.stdout
    findings = _findings_for_label(r.stdout, "assumptions-required")
    assert findings, "C-103: empty Assumptions must emit an assumptions-required finding: %s" % r.stdout
    assert any("Assumptions" in text for _, _, text in findings), findings


def test_c103_explicit_none_h3_and_legacy_fixtures_pass(tmp_path):
    for name in ("none-assumptions.md", "h3-assumptions.md", "legacy-undeclared.md"):
        r = _run_validator([str(FIXTURES / name)])
        assert r.returncode == 0, "C-103: %s must pass: %s\n%s" % (name, r.stdout, r.stderr)
        assert not _findings_for_label(r.stdout, "assumptions-required"), r.stdout
    text = _read(FIXTURES / "none-assumptions.md")
    listed = tmp_path / "listed-none.md"
    listed.write_text(text.replace("\nNone\n", "\n- None\n"), encoding="utf-8")
    r = _run_validator([str(listed)])
    assert r.returncode == 0, "C-103: list-prefixed None must pass: %s" % r.stdout
    assert not _findings_for_label(r.stdout, "assumptions-required"), r.stdout


def test_c104_labels_tuple_has_seventh_label_appended():
    mod = load_engine_module(VALIDATOR)
    assert mod.LABELS == (
        "id-contiguous", "doc-order", "ref-resolvable", "marker-count", "dup-id",
        "path-marker", "assumptions-required",
    ), "C-104: LABELS must carry the six existing labels plus appended assumptions-required: %r" % (mod.LABELS,)


def test_c104_docstring_enumerates_exactly_the_pinned_labels():
    mod = load_engine_module(VALIDATOR)
    extracted = set(re.findall(r"^  ([A-Za-z][A-Za-z-]*)\s{2,}", mod.__doc__ or "", re.M))
    assert "assumptions-required" in extracted, (
        "C-104: module docstring must enumerate assumptions-required"
    )
    assert extracted == set(mod.LABELS), (
        "C-104: docstring enumeration drifted from LABELS: %r vs %r" % (sorted(extracted), sorted(mod.LABELS))
    )


def test_c104_requirements_checks_pin_matches_validator_labels():
    mod = load_engine_module(VALIDATOR)
    pin_source = PIN_TEST.read_text(encoding="utf-8")
    pinned = _pin_set(pin_source, "REQUIREMENTS_CHECKS")
    assert "assumptions-required" in pinned, (
        "C-104: tests/contract/test_requirements_checker.py REQUIREMENTS_CHECKS pin must add assumptions-required"
    )
    assert pinned == set(mod.LABELS), (
        "C-104: REQUIREMENTS_CHECKS pin must equal validator LABELS: %r vs %r" % (sorted(pinned), sorted(mod.LABELS))
    )


def test_c104_053_exemption_pins_name_the_new_label():
    pin_lines = PIN_TEST.read_text(encoding="utf-8").splitlines()
    line = next((l for l in pin_lines if "REQUIREMENTS_CHECKS_053 =" in l), "")
    assert '"assumptions-required"' in line, (
        "C-104: REQUIREMENTS_CHECKS_053 must exempt assumptions-required too; got %r" % line
    )
    form_lines = CHECKER_FORM_TEST.read_text(encoding="utf-8").splitlines()
    exemption = next((l for l in form_lines if "VR_CHECKS - {" in l), "")
    assert "assumptions-required" in exemption, (
        "C-104: test_checker_form.py 053 exemption set must add assumptions-required; got %r" % exemption
    )


def test_c104_expression_gates_req_clarity_row_names_seven_labels():
    line = next((l for l in EXPRESSION_GATES.read_text(encoding="utf-8").splitlines()
                 if "G-req-clarity" in l), "")
    assert line, "C-104: expression-gates.md carries no G-req-clarity row"
    for label in ("id-contiguous", "doc-order", "ref-resolvable", "marker-count",
                  "dup-id", "path-marker", "assumptions-required"):
        assert label in line, "C-104: G-req-clarity row must name %s: %s" % (label, line)
    assert "七" in line or "seven" in line.lower(), (
        "C-104: G-req-clarity row must state seven structural checks: %s" % line
    )


# --------------------------------------------------------------------------- #
# C-105 / C-106 — owner section and checklist
# --------------------------------------------------------------------------- #

def test_c105_c106_guidelines_carries_section_contract_owner_section():
    text = _read(GUIDELINES)
    heading = "## Section Contract (三节契约)"
    assert text.splitlines().count(heading) == 1, (
        "C-105/C-106: %s must exist exactly once" % heading
    )
    body = _section_body(text, heading)
    assert body.strip(), "C-105/C-106: Section Contract owner section is empty"
    for token in ("Assumptions", "Open Questions", "Architecture", "assumptions-required",
                  "Q-NN", "deferred", "resolved", "NEEDS CLARIFICATION"):
        assert token in body, "C-105/C-106: Section Contract must name %r" % token
    assert "plan" in body.lower(), "C-106: Section Contract must state detailed design belongs to plan"
    assert "FR" in body and "SC" in body, "C-106: Section Contract must state the FR/SC boundary"
    mod = load_engine_module(VALIDATOR)
    assert not any("open-question" in label or "architecture" in label for label in mod.LABELS), (
        "C-105/C-106: Open Questions and Architecture must not receive validator labels"
    )


def test_c105_c106_checklist_adds_open_questions_and_architecture_items():
    text = _read(GUIDELINES)
    checklist = _sub_body(text, "### Create Spec Quality Checklist")
    lower = checklist.lower()
    oq_lines = [l for l in checklist.splitlines() if "Open Questions" in l]
    assert oq_lines, "C-105: checklist must add an Open Questions item"
    assert any(("non-blocking" in l.lower() or "blocking" in l.lower() or "阻塞" in l)
               and ("disposition" in l.lower() or "处置" in l) for l in oq_lines), (
        "C-105: Open Questions checklist item must require non-blocking items with a disposition: %r" % oq_lines
    )
    arch_lines = [l for l in checklist.splitlines() if "Architecture" in l]
    assert arch_lines, "C-106: checklist must add an Architecture item"
    assert any(("FR" in l or "SC" in l) and ("trace" in l.lower() or "回溯" in l or "constraint" in l.lower() or "约束" in l)
               for l in arch_lines), (
        "C-106: Architecture checklist item must require traceability to FR/SC/constraint: %r" % arch_lines
    )
    assert "Technical Context" in text and "Project Structure" in text, (
        "C-106: guidelines must name the plan sections that own detailed design"
    )
    assert "plan" in lower, "C-106: checklist must state the plan ownership relation"


# --------------------------------------------------------------------------- #
# C-107 — workflow and docs wiring
# --------------------------------------------------------------------------- #

def test_c107_create_requirements_skill_wires_three_sections_and_preserves_pinned_step():
    text = _read(SKILL)
    for section in ("Assumptions", "Open Questions", "Architecture"):
        assert section in text, "C-107: create-requirements SKILL must reflect %s" % section
    assert "requirements-guidelines.md" in text, (
        "C-107: create-requirements SKILL must point at the rules owner"
    )
    assert "Section Contract" in text or "三节契约" in text, (
        "C-107: create-requirements SKILL must point at the Section Contract owner section"
    )
    peer_line = next((l for l in text.splitlines() if "**Peek at house conventions" in l), "")
    assert peer_line, "C-107: the pinned D-1 sampling step must be preserved"
    step = text[text.index(peer_line):]
    for token in ("requirements.md", "templates/requirements-template.md", "SPEC_FILE", "token-efficiency"):
        assert token in step, "C-107: pinned D-1 sampling step token %r must be preserved" % token


def test_c107_command_docs_list_three_sections_with_status_and_owner_pointer():
    text = _read(DOCS_CMD)
    for section in ("Assumptions", "Open Questions", "Architecture"):
        assert section in text, "C-107: docs command page section list must add %s" % section
    assert "requirements-guidelines.md" in text, (
        "C-107: docs command page must point at the rules owner"
    )
    lower = text.lower()
    assert ("mandatory" in lower or "required" in lower or "必填" in text), (
        "C-107: docs command page must state Assumptions' mandatory status"
    )
    assert ("optional" in lower or "可选" in text), (
        "C-107: docs command page must state optional status for Open Questions/Architecture"
    )


# --------------------------------------------------------------------------- #
# C-109 — declared-class corpus safety
# --------------------------------------------------------------------------- #

def test_c109_declared_class_corpus_has_no_assumptions_required_findings():
    mod = load_engine_module(VALIDATOR)
    assert "assumptions-required" in mod.LABELS, (
        "C-109: validator must expose the assumptions-required label before corpus safety can pass"
    )
    declared = []
    for path in sorted(SPECS.glob("*/requirements.md")):
        text = path.read_text(encoding="utf-8")
        if re.search(r"^\*\*Flow Class\*\*\s*:", text, re.MULTILINE):
            declared.append(path)
    own = SPECS / "128-requirements-sc-acceptance" / "requirements.md"
    assert own in declared, "C-109: this feature's own spec must carry a Flow Class declaration"
    assert len(declared) >= 49, "C-109: expected the measured declared-class corpus (>=49 including this spec)"
    for path in declared:
        r = _run_validator([str(path), "--json"])
        assert r.stdout.strip(), "C-109: validator produced no JSON for %s: %s" % (path, r.stderr)
        payload = json.loads(r.stdout)
        checks = {row["label"]: row for row in payload["checks"]}
        assert "assumptions-required" in checks, (
            "C-109: validator does not report the assumptions-required check for %s" % path
        )
        assert checks["assumptions-required"]["status"] == "pass", (
            "C-109: %s fails assumptions-required: %r" % (path, checks["assumptions-required"])
        )
