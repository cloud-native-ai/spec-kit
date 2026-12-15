"""Contract test: the Planned Delivery projection (C-301…C-307, Feature 117).

Template legs pin the ``## Planned Delivery`` section of
``templates/feature-details-template.md``: uniqueness and mandatory status,
the two pointer lines (expected artifact set with its declaration form; sweep
result as ``affected: <n>`` or the literal ``no hits``), the zero-copy rule,
pointer resolvability, and the untouched existing sections and canonical
status state machine.

Fixture legs judge the two instantiated details through
``fixture_support.py``: two pointer lines, zero copied member names / hit
lines / assertion text / counts, and the ``no hits`` literal on the zero-hit
instance.
"""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "tests" / "fixtures" / "plan-fact-impact"
TEMPLATE = ROOT / "templates" / "feature-details-template.md"
FIXTURE_PLAN = FIXTURES / "plans" / "standard-set.plan.md"

SECTION = "## Planned Delivery"

FEATURE_DETAIL_H2_SEQUENCE = [
    "## Overview",
    "## Latest Review",
    "## Key Changes",
    "## Planned Delivery",
    "## Implementation Notes",
    "## Future Evolution Suggestions",
    "## Related Files",
    "## Status Tracking",
    "## Placeholder Glossary",
    "## Replacement Rules",
    "## Validation Checklist (To be removed after instantiation)",
    "## Related Specifications/Requirements",
]

STATE_TRANSITIONS = [
    ("(n/a)", "Draft"),
    ("Draft", "Planned"),
    ("Planned", "Implemented"),
    ("Planned", "Blocked"),
    ("Blocked", "Implemented"),
    ("Blocked", "Ready for Review"),
    ("Implemented", "Blocked"),
    ("Implemented", "Ready for Review"),
    ("Ready for Review", "Sealed"),
    ("Ready for Review", "Completed"),
    # Stale-pin update (2026-12-15, Five-Layer Alignment W1 D2-F005): the canonical
    # state machine gains the terminal `Relocated` archive/moved-pointer rows.
    ("Sealed", "Relocated"),
    ("Completed", "Relocated"),
    ("Sealed", "Ready for Review"),
]


def _load_support():
    spec = importlib.util.spec_from_file_location(
        "_plan_fact_impact_support", FIXTURES / "fixture_support.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


fx = _load_support()


def read(path: Path) -> str:
    assert path.is_file(), f"missing file: {path}"
    return path.read_text(encoding="utf-8")


def norm(text: str) -> str:
    return " ".join(text.split())


def h2_headings(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.startswith("## ")]


def template_section() -> str:
    return fx.h2_section(read(TEMPLATE), SECTION)


class TestProjectionTemplateSection:
    def test_c301_exactly_one_mandatory_section(self):
        text = read(TEMPLATE)
        assert h2_headings(text).count(SECTION) == 1, (
            "C-301: exactly one `## Planned Delivery` section is required"
        )
        body = norm(template_section())
        assert "Mandatory" in body, "C-301: the section must declare itself mandatory"

    def test_c302_two_pointer_lines_with_forms_and_results(self):
        body = norm(template_section())
        assert "Expected artifact set" in body, (
            "C-302: an expected-artifact-set pointer line is required"
        )
        assert "`### Expected Artifact Set`" in body, (
            "C-302: the expected-set pointer must name the plan section"
        )
        assert "standard | reduced" in body or "standard" in body and "reduced" in body, (
            "C-302: the expected-set pointer must state the declaration form"
        )
        assert "Fact impact sweep" in body, (
            "C-302: a fact-impact-sweep pointer line is required"
        )
        assert "`## Fact Impact Sweep`" in body, (
            "C-302: the sweep pointer must name the plan section"
        )
        assert "affected: <n>" in body, (
            "C-302: the sweep pointer must give the affected count form"
        )
        assert "no hits" in body, "C-302: the sweep pointer must carry the no-hits form"

    def test_c303_zero_copy_rule(self):
        body = norm(template_section())
        assert "Do not restate member lists, hit lists, assertion text or counts" in body, (
            "C-303: the zero-copy rule must be stated"
        )
        lines = template_section().splitlines()
        assert not any(line.strip().startswith("|") for line in lines), (
            "C-303: the section must not carry a member/hit table"
        )
        assert not re.search(r"\bassert\b", template_section()), (
            "C-303: no assertion text belongs in the projection"
        )

    def test_c304_pointer_paths_name_the_plan(self):
        body = template_section()
        pointer_lines = fx.projection_pointer_lines(body)
        assert len(pointer_lines) == 2, "C-304: exactly two pointer lines"
        for line in pointer_lines:
            assert "plan.md" in line, "C-304: each pointer line names the repo-relative plan path"
        assert body.count("plan path") >= 1, "C-304: the plan path placeholder must be explicit"

    def test_c305_zero_hit_feature_writes_no_hits(self):
        body = norm(template_section())
        assert 'writes the literal `no hits`' in body, (
            "C-305: zero-hit features must write the literal 'no hits'"
        )

    def test_c307_existing_sections_and_state_machine_untouched(self):
        headings = h2_headings(read(TEMPLATE))
        assert headings == FEATURE_DETAIL_H2_SEQUENCE, (
            "C-307: the feature-details H2 sequence must be unchanged apart from the "
            "inserted projection section; found %r" % headings
        )
        text = read(TEMPLATE)
        heading = "### Canonical Status State Machine (single source of truth)"
        start = text.index(heading)
        tail = text[start + len(heading):]
        end = re.search(r"^(?:## |### )", tail, re.M)
        state_section = tail[: end.start()] if end else tail
        rows = []
        for line in state_section.splitlines():
            match = re.match(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", line)
            if not match:
                continue
            left, right = match.group(1), match.group(2)
            if left in ("From",) or set(left) <= set("-: "):
                continue
            rows.append((left, right))
        assert rows == STATE_TRANSITIONS, (
            "C-307: the canonical status state machine's transition table changed"
        )


class TestProjectionFixtures:
    def test_c306_with_hits_projection_accepted_and_zero_copy(self):
        detail = read(FIXTURES / "feature-details" / "with-hits.feature-detail.md")
        plan = read(FIXTURE_PLAN)
        section = fx.projection_section(detail)
        assert fx.projection_problems(section) == []
        assert fx.projection_copy_violations(section, plan) == []
        assert "affected: 3" in section

    def test_c306_no_hits_projection_writes_the_literal(self):
        detail = read(FIXTURES / "feature-details" / "no-hits.feature-detail.md")
        plan = read(FIXTURE_PLAN)
        section = fx.projection_section(detail)
        assert fx.projection_problems(section) == []
        assert fx.projection_copy_violations(section, plan) == []
        assert "`no hits`" in section

    def test_c306_mechanical_grep_over_the_section_is_zero(self):
        plan = read(FIXTURE_PLAN)
        detail = read(FIXTURES / "feature-details" / "with-hits.feature-detail.md")
        section = fx.projection_section(detail)
        members = [row["path"] for row in fx.member_rows(fx.declaration_section(plan))]
        assert members, "sentinel: the plan declares members to copy from"
        pointer_paths = set(re.findall(r"`([^`]*plan\.md)`", section))
        copied = [
            path for path in members if path in section and path not in pointer_paths
        ]
        assert copied == [], f"member names copied into the projection: {copied}"
        assertions = re.findall(r"assert [^\n`]+", plan)
        assert assertions, "sentinel: the sweep carries assertion text to copy from"
        assert [text for text in assertions if text in section] == []