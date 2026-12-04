---
name: stateless-skill
description: Test fixture — a skill whose capability uses no cross-run state. Use this when the user mentions ["stateless fixture", "no write"].
classification: external
---

# stateless-skill

Test fixture for the 121-stateful-skills guards. It is a versioned fixture, not a distributable skill: it lives under `tests/fixtures/` and stays outside the distribution scan unit.

## Goal

Demonstrate the stateless default: no `stateful` key, no state declaration, an ordinary `## Feedback` section, and two script paths — a "state-like write" path and a "no write" path — neither of which can emit the state-sync notice, because condition (a) (the skill declares `stateful: true`) never holds.

## Workflow

### Prepare

Read this run's inputs.

### State-like write path

This path writes a one-off output file for the human user. That file is a single-run deliverable, not cross-execution state: the three-question test stays unmet at question (2), so the skill remains stateless even though a write happened.

### No-write path

This path produces no writes at all. It is the "no write" scenario of the drill.

### Framework bookkeeping

The wrap-up records framework-level bookkeeping for this unit: a feedback entry, a run-determination record and an exec-quant record. Every unit produces these on every run — they are not skill state and MUST NOT be read as making this skill stateful.

## Feedback

**Runtime-mode gate.** If `${SKILL_WORKDIR}/.specify/` does not exist, this skill is running in standalone mode (a non–Spec Kit deployment) — skip this entire Feedback step: no engine call, no feedback entry.

At wrap-up, run the feedback self-reflection step per `.specify/shared/workflow/feedback-step.md` (when present).