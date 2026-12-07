"""Contract test: the create-plan mandatory obligations (C-401…C-405, Feature 117).

Pins ``skills/internal/create-plan/SKILL.md``: both obligations (fact-impact
sweep before plan finalization; expected artifact set at the plan checkpoint)
land as one mandatory workflow step inside the existing Outline sequence, the
completion report carries both readings, no new command/entry/orchestration
surface appears, and the existing plan-gate criteria and verdict text stay
byte-unchanged.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills" / "internal" / "create-plan" / "SKILL.md"

EXISTING_STEP_HEADINGS = [
    "### Step 1 — Setup",
    "### Step 2 — Analyze and process user input",
    "### Step 3 — Load context",
    "### Step 4 — Implement plan workflow",
    "### Step 4.5 — Concurrency of this stage (default-concurrent)",
    "### Step 5 — Plan integrity gate + stop and report",
]

EXISTING_H2_SEQUENCE = [
    "## Goal",
    "## Input Contract",
    "## Workflow (Outline steps 1–5)",
    "## Feature Integration",
    "## Phase 0: Research Review & Context",
    "## Phase 1: Design & Contracts",
    "## Post-Generation Quality Gate: Contract Artifact Cleanup",
    "## Key rules",
    "## Boundaries",
    "## Programmatic Contract",
    "## Wrap-up",
]


def read(path: Path) -> str:
    assert path.is_file(), f"missing file: {path}"
    return path.read_text(encoding="utf-8")


def norm(text: str) -> str:
    return " ".join(text.split())


def step_headings(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.startswith("### Step ")]


def h2_headings(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.startswith("## ")]


def step_body(text: str, heading_prefix: str) -> str:
    lines = text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.startswith(heading_prefix):
            start = index
            break
    assert start is not None, f"missing step heading: {heading_prefix}"
    end = len(lines)
    for index in range(start + 1, len(lines)):
        if lines[index].startswith("### Step ") or lines[index].startswith("## "):
            end = index
            break
    return "\n".join(lines[start + 1:end])


class TestSkillObligationStep:
    def test_c401_c402_one_step_carries_both_obligations(self):
        text = read(SKILL)
        headings = step_headings(text)
        assert headings.count("### Step 4.6 — Plan-period declarations (mandatory)") == 1, (
            "C-401/C-402: one mandatory step must carry both obligations"
        )
        body = norm(step_body(text, "### Step 4.6"))
        assert "Fact Impact Sweep" in body, "C-401: the sweep section must be named"
        assert "before the plan is finalized" in body, (
            "C-401: the sweep must be executed before plan finalization"
        )
        assert "executed command" in body and "complete hits" in body, (
            "C-401: the step must require the executed command and complete hits"
        )
        assert "classification" in body and "coincidental" in body, (
            "C-401: the step must require the classification result"
        )
        assert "Expected Artifact Set" in body, "C-402: the declaration must be named"
        assert "plan checkpoint" in body, (
            "C-402: the declaration must be finalized at the plan checkpoint"
        )
        for phrase in ("standard spec-stage members", "feature deliveries",
                       "pinned test file", "lifecycle target", "registration rule",
                       "reduced"):
            assert phrase in body, f"C-402: the step must mention {phrase!r}"
        assert "one reason per omitted member" in body, (
            "C-402: the reduced form needs one reason per omission"
        )
        assert "none" in body, "C-402: the explicit none reading must be mentioned"

    def test_c403_completion_report_gives_both_readings(self):
        body = norm(step_body(read(SKILL), "### Step 4.6"))
        assert "completion report" in body, "C-403: the completion report must be addressed"
        assert "both readings" in body, "C-403: both readings must be required"
        assert "affected: <n>" in body and "no hits" in body, (
            "C-403: the sweep reading must be the affected count or the no-hits literal"
        )
        assert "declaration form" in body, "C-403: the set reading must include the form"
        assert "lifecycle-target reading" in body, (
            "C-403: the set reading must include the lifecycle reading"
        )

    def test_c404_inside_the_existing_workflow_structure(self):
        text = read(SKILL)
        headings = step_headings(text)
        assert len(headings) == len(EXISTING_STEP_HEADINGS) + 1, (
            "C-404: exactly one step is added to the existing sequence; found %r" % headings
        )
        assert headings[-1] == EXISTING_STEP_HEADINGS[-1], "C-404: Step 5 stays the last step"
        assert [h for h in headings if not h.startswith("### Step 4.6")] == EXISTING_STEP_HEADINGS, (
            "C-404: the existing steps and their order must be unchanged: %r" % headings
        )
        index_46 = next(i for i, h in enumerate(headings) if h.startswith("### Step 4.6"))
        assert headings[index_46 - 1].startswith("### Step 4.5"), (
            "C-404: the new step must sit after Step 4.5"
        )
        assert headings[index_46 + 1].startswith("### Step 5"), (
            "C-404: the new step must sit before Step 5"
        )
        assert h2_headings(text) == EXISTING_H2_SEQUENCE, (
            "C-404: no new H2 surface may be added to the skill"
        )
        assert "name: create-plan" in text, "C-404: the skill's registered name is unchanged"
        assert "`/speckit.plan`" in text, "C-404: no new command entry is introduced"

    def test_c405_existing_gate_and_verdict_text_unchanged(self):
        body = step_body(read(SKILL), "### Step 5")
        assert "**no** residual" in body, (
            "C-405: Step 5's placeholder check must stay byte-unchanged"
        )
        assert "`[UPPER_SNAKE_CASE]` placeholder tokens" in body, (
            "C-405: Step 5's placeholder literal must stay byte-unchanged"
        )
        assert "**exactly one** top-level" in body, (
            "C-405: Step 5's single-heading check must stay byte-unchanged"
        )
        assert "**Requirement → Feature**" in body, (
            "C-405: Step 5's requirement-stamp check must stay byte-unchanged"
        )
        whole = norm(read(SKILL))
        assert "pre-analyze" not in norm(step_body(read(SKILL), "### Step 4.6")).lower(), (
            "C-405: the new step must not redefine the plan-stage gate"
        )
        assert "Constitution Check" not in norm(step_body(read(SKILL), "### Step 4.6")), (
            "C-405: the new step must not rewrite the Constitution Check semantics"
        )
        assert "Constitution Check" in whole, "C-405: the existing Constitution Check text stays"