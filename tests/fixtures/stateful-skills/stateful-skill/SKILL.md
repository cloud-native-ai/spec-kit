---
name: stateful-skill
description: Test fixture — a skill whose capability persists learned knowledge across runs. Use this when the user mentions ["stateful fixture", "record attempt"].
classification: external
stateful: true
---

# stateful-skill

Test fixture for the 121-stateful-skills guards. It is a versioned fixture, not a distributable skill: it lives under `tests/fixtures/` and stays outside the distribution scan unit.

## Goal

Demonstrate the paired stateful form: the `stateful` attribute, one `## State Declaration`, the standalone notice block in the body, and a named write point in the workflow.

## Workflow

### Prepare

Read this run's inputs. No persistent output is written here.

### Record Attempt

**Declared write point.** Persist one attempt record for this run to the skill's runtime store. The store location is a runtime policy input supplied by the caller; this fixture never hard-codes one.

### Fallback (miss path)

When the run produces no attempt record, this path performs **no** state write at all. This is the "miss" scenario used by the drill: execution reaches the end without executing any declared write point.

### Report

Summarize the run outcome for the caller.

## State Declaration

- `learned-knowledge` — written at: § Record Attempt

<!-- standalone-block-template:begin -->
**Standalone state-sync notice.** Reverse runtime-mode gate: this block applies only when `${SKILL_WORKDIR}/.specify/` does not exist (`[ ! -d "${SKILL_WORKDIR:-.}/.specify" ]`), i.e. standalone mode; in a Spec Kit project the compiled `## Wrap-up` step carries the notice instead.

At execution end, when this skill declares `stateful: true` **and** this run executed at least one write point named in `## State Declaration`, emit exactly one line:

`STATE-SYNC: 当前技能有状态修改，需要进行同步`

Otherwise emit nothing. The notice is informational only: MUST NOT trigger automatic sync, network transfer, new storage, engine calls, or blocking waits.
<!-- standalone-block-template:end -->

## Feedback

**Runtime-mode gate.** If `${SKILL_WORKDIR}/.specify/` does not exist, this skill is running in standalone mode (a non–Spec Kit deployment) — skip this entire Feedback step: no engine call, no feedback entry.

When this skill is stateful and this run executed a write point named in `## State Declaration`, follow `.specify/shared/definitions/stateful-skill-definitions.md` § State-Sync Notice at Execution End. This line is a pure pointer: it carries no literal, no trigger detail and no prohibition list.

At wrap-up, run the feedback self-reflection step per `.specify/shared/workflow/feedback-step.md` (when present).