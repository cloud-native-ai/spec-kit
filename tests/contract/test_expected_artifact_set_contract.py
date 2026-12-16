"""Contract test: the Expected Artifact Set declaration (C-201…C-214, Feature 117).

Plan-template legs pin the ``### Expected Artifact Set`` subsection inside
``## Project Structure``: uniqueness, the unchanged H2 sequence (the only new
H2 is ``## Fact Impact Sweep``), the checkpoint-finalization mandate, the
member fields and closed category/action sets, the reduced-form reasons, the
lifecycle-target branches, and the pointer-only relation to the review-side
derivation owner.

Tasks-template legs pin ``## Plan-Derived Coverage`` directly after
``## Completion Gate``: the two-source map, the closed action vocabulary, the
per-row fields, the unclaimed-blocks-completion rule and the no-orphan rule.

Fixture legs judge the three plan fixtures (standard accepted, reduced
accepted with reasons and no task row for the omitted member, missing
declaration red) and the two lifecycle readings (target present with its
registration row; explicit ``none``).
"""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "tests" / "fixtures" / "plan-fact-impact"
PLAN_TEMPLATE = ROOT / "templates" / "plan-template.md"
TASKS_TEMPLATE = ROOT / "templates" / "tasks-template.md"
SPEC_PLAN = ROOT / ".specify" / "specs" / "117-plan-fact-impact" / "plan.md"

PLAN_H2_SEQUENCE = [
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

QUICKSTART = ".specify/specs/900-fixture-feature/quickstart.md"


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


def plan_section() -> str:
    return fx.declaration_section(read(PLAN_TEMPLATE))


def tasks_section() -> str:
    return fx.coverage_section(read(TASKS_TEMPLATE))


class TestPlanTemplateDeclaration:
    def test_c201_exactly_one_declaration_inside_project_structure(self):
        text = read(PLAN_TEMPLATE)
        project = fx.h2_section(text, "## Project Structure")
        headings = [line.strip() for line in project.splitlines()
                    if line.startswith("### ")]
        assert headings.count("### Expected Artifact Set") == 1, (
            "C-201: exactly one `### Expected Artifact Set` must sit inside `## Project Structure`"
        )

    def test_c201_h2_sequence_unchanged_except_the_sweep_section(self):
        headings = h2_headings(read(PLAN_TEMPLATE))
        assert headings == PLAN_H2_SEQUENCE, (
            "C-201: the plan template H2 sequence must stay unchanged "
            "(the only new H2 is `## Fact Impact Sweep`); found %r" % headings
        )

    def test_c202_checkpoint_finalization_mandate(self):
        body = norm(plan_section())
        assert "plan checkpoint" in body, "C-202: the declaration is finalized at the plan checkpoint"
        assert "MUST NOT be deferred to review or to implementation" in body, (
            "C-202: deferral to review or implementation must be forbidden"
        )

    def test_c203_member_fields_and_closed_sets(self):
        body = norm(plan_section())
        assert "whole-file paths only" in body, "C-203: members are whole-file paths"
        for category in ("standard-spec-stage", "feature-delivery", "pinned-test",
                         "lifecycle-target"):
            assert category in body, f"C-203: category {category!r} must be named"
        assert "`create` or `modify`" in body or "create" in body and "modify" in body
        assert "pinned test file" in body and "affected" in body, (
            "C-203: affected pinned test files must be members"
        )
        assert "coincidental" in body and "never a member" in body, (
            "C-203: a coincidental hit must never be a member"
        )
        assert "standard lifecycle target" in body, (
            "C-203: the standard lifecycle target must be named"
        )

    def test_c204_reduced_form_reasons(self):
        body = norm(plan_section())
        assert "reduced" in body, "C-204: the reduced form must be declared"
        assert "one reason per omitted member" in body, (
            "C-204: the reduced form requires one reason per omitted member"
        )
        assert "tasks then generates no row for it" in body, (
            "C-204: tasks must not generate a row for an omitted member"
        )

    def test_c205_c208_pointer_only_relation_to_the_derivation_owner(self):
        body = norm(plan_section())
        assert "shared/workflow/acceptance-hardening.md" in body, (
            "C-205: the review-side derivation owner must be named by pointer"
        )
        assert "Review Composition" in body, "C-205: the owner section must be named"
        assert "MUST NOT restate its enumeration" in body, (
            "C-205: the declaration must not restate the owner's enumeration"
        )
        assert "second derivation" in body, (
            "C-208: a second derivation must be forbidden"
        )

    def test_c206_c207_lifecycle_target_as_standard_member(self):
        body = norm(plan_section())
        assert "Lifecycle target" in body, "C-206: the lifecycle-target line must exist"
        assert "present" in body and "none" in body, (
            "C-206: both branches (present / explicit none) must be carried"
        )
        assert "registration rule" in body, "C-206: the registration rule must be named"
        spec_plan = fx.declaration_section(read(SPEC_PLAN))
        rows = fx.member_rows(spec_plan)
        assert any(
            row["path"] == ".specify/features.md" and row["category"] == "lifecycle-target"
            for row in rows
        ), "C-207: this feature's plan must name the registry row as a lifecycle-target member"
        assert re.search(r"Lifecycle target[^\n]*present", norm(spec_plan)), (
            "C-207: this repository declares the lifecycle target; silence is not 'none'"
        )


class TestTasksTemplateCoverage:
    def test_c209_exactly_one_section_directly_after_completion_gate(self):
        text = read(TASKS_TEMPLATE)
        headings = h2_headings(text)
        assert headings.count("## Plan-Derived Coverage") == 1, (
            "C-209: exactly one `## Plan-Derived Coverage` section is required"
        )
        anchor = headings.index("## Completion Gate")
        assert headings[anchor + 1] == "## Plan-Derived Coverage", (
            "C-209: the section must sit directly after `## Completion Gate`"
        )

    def test_c210_two_sources_actions_and_per_row_fields(self):
        body = norm(tasks_section())
        assert "affected-pinned-test" in body and "expected-artifact" in body, (
            "C-210: the map must consume the plan's two sources"
        )
        for action in ("produce", "update", "execute re-pin"):
            assert action in body, f"C-210: mapping action {action!r} must be named"
        for field in ("Source", "Entry", "Owning task"):
            assert field in body, f"C-210: per-row field {field!r} must be named"

    def test_c211_unclaimed_blocks_completion(self):
        body = norm(tasks_section())
        assert "unclaimed" in body and "judged complete" in body, (
            "C-211: an unclaimed entry or uncovered member must block completion"
        )
        assert "never to drop the entry" in body, (
            "C-211: the remedy is a row, never a dropped entry"
        )

    def test_c212_no_third_enumeration_or_orphan_rows(self):
        body = norm(tasks_section())
        assert "no third enumeration" in body, (
            "C-212: the map must not become a third membership enumeration"
        )
        assert "orphan" in body, (
            "C-212: a row whose entry the plan does not carry must be rejected as an orphan"
        )


class TestPlanFixtures:
    def standard_plan(self) -> str:
        return read(FIXTURES / "plans" / "standard-set.plan.md")

    def reduced_plan(self) -> str:
        return read(FIXTURES / "plans" / "reduced-set.plan.md")

    def test_c213_standard_set_is_accepted(self):
        plan = self.standard_plan()
        members = [row["path"] for row in fx.member_rows(fx.declaration_section(plan))]
        assert len(members) == 7, "sentinel: the standard fixture declares seven members"
        assert fx.expected_set_problems(plan, standard_members=members) == []

    def test_c213_reduced_set_is_accepted_with_reasons(self):
        standard = self.standard_plan()
        roster = [row["path"] for row in fx.member_rows(fx.declaration_section(standard))]
        problem_list = fx.expected_set_problems(self.reduced_plan(), standard_members=roster)
        assert problem_list == [], problem_list
        section = fx.declaration_section(self.reduced_plan())
        assert fx.declaration_form(section) == "reduced"
        assert QUICKSTART in fx.omission_reasons(section)

    def test_c213_missing_declaration_goes_red(self):
        missing = read(FIXTURES / "plans" / "missing-declaration.plan.md")
        problems = fx.expected_set_problems(missing)
        assert problems, "C-213: the missing-declaration fixture must be judged red"
        assert any("Expected Artifact Set" in problem for problem in problems)

    def test_c213_standard_tasks_cover_every_entry(self):
        plan = self.standard_plan()
        tasks = read(FIXTURES / "tasks" / "standard-set.tasks.md")
        assert fx.coverage_problems(tasks, plan) == []

    def test_c213_unclaimed_member_goes_red(self):
        plan = self.standard_plan()
        tasks = read(FIXTURES / "tasks" / "unclaimed-member.tasks.md")
        problems = fx.coverage_problems(tasks, plan)
        assert any(".specify/features/900-fixture-feature.md" in problem
                   for problem in problems), problems

    def test_c213_reduced_tasks_carry_no_row_for_the_omitted_member(self):
        plan = self.reduced_plan()
        tasks = read(FIXTURES / "tasks" / "reduced-set.tasks.md")
        assert fx.coverage_problems(tasks, plan, omitted={QUICKSTART}) == []
        rows = fx.coverage_rows(fx.coverage_section(tasks))
        assert all(row["entry"] != QUICKSTART for row in rows), (
            "C-213: the omitted member must carry no task row"
        )

    def test_c214_lifecycle_target_present_with_registration_row(self):
        plan = read(FIXTURES / "lifecycle" / "plan-with-target.md")
        tasks = read(FIXTURES / "lifecycle" / "tasks-with-registration.tasks.md")
        section = fx.declaration_section(plan)
        assert fx.lifecycle_reading(section) == "present"
        targets = [row for row in fx.member_rows(section)
                   if row["category"] == "lifecycle-target"]
        assert targets, "C-214: the target must appear as a standard member"
        assert "registration rule" in norm(section), (
            "C-214: the target's registration rule must be named"
        )
        target_path = "tests/fixtures/plan-fact-impact/lifecycle/registry-fixture.md"
        assert fx.registration_row_present(tasks, target_path), (
            "C-214: the tasks side must carry the target's registration row"
        )
        assert fx.coverage_problems(tasks, plan) == []

    def test_c214_no_target_reads_explicit_none(self):
        plan = read(FIXTURES / "lifecycle" / "plan-no-target.md")
        section = fx.declaration_section(plan)
        assert fx.lifecycle_reading(section) == "none", (
            "C-214: a repository without a declared target writes the explicit 'none' reading"
        )
        assert fx.expected_set_problems(plan) == []