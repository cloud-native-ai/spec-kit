"""Contract tests for contracts/tech-agnostic-exception.contract.md — C-201…C-206 (Feature 128).

Subject: the class-scoped technology-agnostic exception owner section, the three boundary
conditions, the declaration-only class switch, the consumer surfaces and the two class samples.
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

import pytest

from script_api import run_engine_in_process

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER = ROOT / "shared" / "guidelines" / "requirements-guidelines.md"
MIRROR_OWNER = ROOT / ".specify" / "shared" / "guidelines" / "requirements-guidelines.md"
TEMPLATE = ROOT / "templates" / "requirements-template.md"
SKILL = ROOT / "skills" / "internal" / "create-requirements" / "SKILL.md"
DOCS = ROOT / "docs" / "reference" / "commands" / "requirements.md"
FLOW_ENGINE = ROOT / "scripts" / "python" / "flow-class-check.py"
FIXTURES = ROOT / "tests" / "fixtures" / "requirements-sc-acceptance" / "class"
EXECUTION_SAMPLE = FIXTURES / "execution-sample" / "requirements.md"
EXPRESSION_SAMPLE = FIXTURES / "expression-sample" / "requirements.md"

EXCEPTION_HEADING = "## Technology-Agnostic Exception (类作用域例外)"
SOURCE_SCAN_DIRS = ("shared", "templates", "skills", "docs", "scripts")


def _read(path: Path) -> str:
    assert path.is_file(), "missing subject file: %s" % path
    return path.read_text(encoding="utf-8")


def _section_body(text: str, heading: str) -> str:
    lines = text.splitlines()
    idx = next((i for i, line in enumerate(lines) if line.strip() == heading), None)
    assert idx is not None, "missing owner section %r" % heading
    body = []
    for line in lines[idx + 1:]:
        if line.startswith("## "):
            break
        body.append(line)
    return "\n".join(body)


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


def _lookup(tmp_path: Path, unit: str, text: str):
    repo = tmp_path / ("repo-" + unit)
    (repo / ".specify" / "specs" / unit).mkdir(parents=True)
    (repo / "shared" / "definitions").mkdir(parents=True)
    shutil.copy2(ROOT / "shared" / "definitions" / "flow-class-definitions.md",
                 repo / "shared" / "definitions" / "flow-class-definitions.md")
    facts = ROOT / "shared" / "declarations" / "facts" / "flow-class-classes.yaml"
    if facts.is_file():
        (repo / "shared" / "declarations" / "facts").mkdir(parents=True)
        shutil.copy2(facts, repo / "shared" / "declarations" / "facts" / "flow-class-classes.yaml")
    (repo / ".specify" / "specs" / unit / "requirements.md").write_text(text, encoding="utf-8")
    r = run_engine_in_process(FLOW_ENGINE, [
        "--action", "lookup", "--unit-id", "spec:" + unit, "--repo", str(repo), "--format", "json",
    ])
    assert r.stdout.strip(), "flow-class-check produced no JSON: rc=%r stderr=%s" % (r.returncode, r.stderr)
    return r, json.loads(r.stdout)


def _declared_class(text: str):
    m = re.search(r"^\*\*Flow Class\*\*\s*:\s*(\S+)\s*$", text, re.MULTILINE)
    return m.group(1) if m else None


def _checklist_judges(sample_text: str) -> str:
    """Deterministic checklist judgement for the class samples (C-206(c))."""
    cls = _declared_class(sample_text)
    sc_lines = [l for l in sample_text.splitlines() if l.startswith("- **SC-")]
    assert sc_lines, "sample carries no SC definition line"
    sc_text = " ".join(sc_lines)
    if cls == "expression":
        implementation_detail = (
            re.search(r"\b(react|vue|angular|django|postgres|mysql|usememo|framework|database)\b",
                      sc_text, re.IGNORECASE) is not None
            or "`" in sc_text
        )
        return "fail" if implementation_detail else "pass"
    if cls == "execution":
        has_carrier = ("`" in sc_text
                       or re.search(r"(/|\.py\b|\.md\b|command|script|path|命令|路径)", sc_text, re.IGNORECASE) is not None)
        has_measurable = (
            re.search(r"(status\s*0|exit|%|\bms\b|count|within|record|measurable|通过|失败|状态|结果)",
                      sc_text, re.IGNORECASE) is not None
        )
        return "pass" if has_carrier and has_measurable else "fail"
    return "fail"


# --------------------------------------------------------------------------- #
# C-201 / C-202 / C-203 / C-204 — owner section
# --------------------------------------------------------------------------- #

def test_c201_owner_section_exists_as_single_definition_point_and_mirror_matches():
    text = _read(OWNER)
    assert text.splitlines().count(EXCEPTION_HEADING) == 1, (
        "C-201: %s must exist exactly once in the owner page" % EXCEPTION_HEADING
    )
    hits = _files_with_heading(EXCEPTION_HEADING)
    assert hits == [OWNER], (
        "C-201: the exception section heading must have exactly one definition point (%s); found %r"
        % (OWNER.relative_to(ROOT), [str(p.relative_to(ROOT)) for p in hits])
    )
    assert MIRROR_OWNER.is_file(), "C-201: guidelines mirror is missing"
    assert MIRROR_OWNER.read_bytes() == OWNER.read_bytes(), (
        "C-201: guidelines mirror must be byte-identical to the source"
    )


def test_c202_owner_section_states_class_scope_for_expression_and_execution():
    body = _section_body(_read(OWNER), EXCEPTION_HEADING)
    lower = body.lower()
    assert "expression" in lower and "execution" in lower, (
        "C-202: the exception must state both flow classes"
    )
    assert ("strict" in lower or "严格" in body), "C-202: expression scope must be strict"
    assert ("technology-agnostic" in lower or "技术无关" in body), (
        "C-202: the exception must remain anchored on technology-agnosticism"
    )
    assert ("验收面" in body or "acceptance surface" in lower or "machine-observable" in lower), (
        "C-202: execution scope must anchor on the machine-observable acceptance surface"
    )
    carrier_groups = (
        ("路径", "path"),
        ("命令", "command", "script"),
        ("协议", "protocol", "schema"),
        ("版本", "version", "tool"),
        ("可复现", "reproducible"),
    )
    for group in carrier_groups:
        assert any(token in lower for token in group), (
            "C-202: execution carrier list must cover %r" % (group,)
        )
    assert ("可测" in body or "measurable" in lower), (
        "C-202: execution must still state a measurable result"
    )
    assert ("结果" in body or "result" in lower), (
        "C-202: execution must state the result dimension"
    )


def test_c203_owner_section_states_three_boundary_conditions():
    body = _section_body(_read(OWNER), EXCEPTION_HEADING)
    lower = body.lower()
    assert "execution" in lower and any(t in lower for t in ("resolved", "declared", "声明", "解析")), (
        "C-203: boundary 1 must require a resolved/declared execution class"
    )
    assert ("验收面" in body or "acceptance surface" in lower), (
        "C-203: boundary 2 must name the acceptance surface"
    )
    assert ("内部实现" in body or "implementation design" in lower or "internal implementation" in lower), (
        "C-203: boundary 2 must exclude internal implementation design"
    )
    assert "plan" in lower, "C-203: boundary 2 must assign internal design to plan"
    assert ("可判定" in body or "decidable" in lower or "decidability" in lower), (
        "C-203: boundary 3 must require decidability"
    )
    assert any(t in lower for t in ("必需", "necessary", "required")), (
        "C-203: boundary 3 must state necessity"
    )


def test_c204_class_switch_reads_declaration_only_via_lookup_engine():
    body = _section_body(_read(OWNER), EXCEPTION_HEADING)
    assert "flow-class-check.py" in body and "lookup" in body, (
        "C-204: owner section must name flow-class-check.py --action lookup"
    )
    assert "**Flow Class**" in body or "Flow Class" in body, (
        "C-204: owner section must anchor the switch on the Flow Class declaration line"
    )
    assert "shared/definitions/flow-class-definitions.md" in body, (
        "C-204: owner section must point at the flow-class definitions owner"
    )
    lower = body.lower()
    assert ("default" in lower or "默认" in body), (
        "C-204: undeclared class must default to execution with the existing marker"
    )
    assert ("infer" in lower or "推断" in body), (
        "C-204: owner section must forbid content inference"
    )
    assert re.search(r"(not|never|must not|不)[^\n]{0,80}(infer|推断)", lower) or "不按内容推断" in body, (
        "C-204: the no-inference rule must be stated as a prohibition"
    )


def test_c204_lookup_engine_reads_declaration_line_only(tmp_path):
    exec_text = _read(EXECUTION_SAMPLE)
    expr_text = _read(EXPRESSION_SAMPLE)
    r, payload = _lookup(tmp_path, "900-class-execution-sample", exec_text)
    assert r.returncode == 0, r.stderr
    assert payload["flow_class"] == "execution" and payload["source"] == "declaration", payload

    r, payload = _lookup(tmp_path, "900-class-expression-sample", expr_text)
    assert r.returncode == 0, r.stderr
    assert payload["flow_class"] == "expression" and payload["source"] == "declaration", payload

    swapped = exec_text.replace("**Flow Class**: execution", "**Flow Class**: expression")
    r, payload = _lookup(tmp_path, "900-class-swapped-sample", swapped)
    assert r.returncode == 0, r.stderr
    assert payload["flow_class"] == "expression" and payload["source"] == "declaration", (
        "C-204: the class must follow the declaration line, not the content"
    )

    undeclared = "# Spec\n\n## Requirements\n\n- **FR-001**: a\n- **SC-001**: React renders fast.\n"
    r, payload = _lookup(tmp_path, "900-class-undeclared-sample", undeclared)
    assert r.returncode == 0, r.stderr
    assert payload["flow_class"] == "execution" and payload["source"] == "default", (
        "C-204: an undeclared spec must default to execution, never infer expression from content: %r" % payload
    )
    assert payload.get("marker"), "C-204: the default degradation must carry the existing marker"
    assert payload["flow_class"] != "expression", "C-204: content must never flip the class"


# --------------------------------------------------------------------------- #
# C-205 — consumer surfaces
# --------------------------------------------------------------------------- #

SCOPE_WORDS = (
    "expression", "execution", "flow class", "flow_class", "class-scoped",
    "class scoped", "class-scope", "类作用域", "按类", "owner", "requirements-guidelines.md",
    "exception", "例外", "scope", "作用域",
)


def _class_scoped(line: str) -> bool:
    lower = line.lower()
    if any(word in lower for word in SCOPE_WORDS):
        return True
    return re.search(r"\bclass\b", lower) is not None


def test_c205_consumer_surfaces_remove_unconditional_contradictions_and_point_at_owner():
    for path in (TEMPLATE, SKILL, DOCS, OWNER):
        text = _read(path)
        for line in text.splitlines():
            lower = line.lower()
            if "technology-agnostic" in lower or "no implementation details" in lower:
                assert _class_scoped(line), (
                    "C-205: %s carries an unconditional statement without class scope: %r"
                    % (path.relative_to(ROOT), line)
                )

    template = _read(TEMPLATE)
    assert "These must be technology-agnostic and measurable." not in template, (
        "C-205: template Success Criteria comment still carries the unconditional sentence"
    )
    skill = _read(SKILL)
    assert "Define measurable, technology-agnostic Success Criteria." not in skill, (
        "C-205: create-requirements step 11 still carries the unconditional sentence"
    )
    guidelines = _read(OWNER)
    for forbidden in (
        "- [ ] Success criteria are technology-agnostic (no implementation details)",
        "- [ ] No implementation details (languages, frameworks, APIs)",
        "- [ ] No implementation details leak into specification",
        "**Technology-agnostic**: No frameworks, languages, databases, or tools",
    ):
        assert forbidden not in guidelines, (
            "C-205: guidelines still carries the unconditional line %r" % forbidden
        )
    docs = _read(DOCS)
    for forbidden in (
        "- Success criteria (measurable, technology-agnostic)",
        "- Success criteria must be measurable and technology-agnostic",
    ):
        assert forbidden not in docs, (
            "C-205: docs command page still carries the unconditional line %r" % forbidden
        )


def test_c205_consumer_pointers_resolve_to_the_owner_exception_section():
    section_tokens = ("Technology-Agnostic Exception", "类作用域例外", "technology-agnostic-exception")
    for path in (TEMPLATE, SKILL, DOCS):
        lines = _read(path).splitlines()
        resolved = False
        for i, line in enumerate(lines):
            if "requirements-guidelines.md" not in line:
                continue
            window = "\n".join(lines[max(0, i - 3): i + 4])
            if any(token in window for token in section_tokens):
                resolved = True
                break
        assert resolved, (
            "C-205: %s must carry a resolvable pointer to the owner exception section"
            % path.relative_to(ROOT)
        )


# --------------------------------------------------------------------------- #
# C-206 — guard samples and declaration lookup
# --------------------------------------------------------------------------- #

def test_c206_samples_are_judged_oppositely_by_the_checklist():
    exec_text = _read(EXECUTION_SAMPLE)
    expr_text = _read(EXPRESSION_SAMPLE)
    assert _declared_class(exec_text) == "execution", "execution sample must declare execution"
    assert _declared_class(expr_text) == "expression", "expression sample must declare expression"
    exec_sc = next(l for l in exec_text.splitlines() if l.startswith("- **SC-"))
    expr_sc = next(l for l in expr_text.splitlines() if l.startswith("- **SC-"))
    assert "`" in exec_sc or "/" in exec_sc, (
        "execution sample SC must carry a technical carrier on the acceptance surface"
    )
    assert re.search(r"(status|exit|within|\bms\b|%|record|result)", exec_sc, re.IGNORECASE), (
        "execution sample SC must still state a measurable result"
    )
    assert re.search(r"\b(React|useMemo)\b", expr_sc) or re.search(r"\b(framework|database)\b", expr_sc, re.IGNORECASE), (
        "expression sample SC must carry an implementation detail"
    )
    assert _checklist_judges(exec_text) == "pass", (
        "C-206: the execution sample must pass the checklist judgement"
    )
    assert _checklist_judges(expr_text) == "fail", (
        "C-206: the expression sample must fail the checklist judgement"
    )
