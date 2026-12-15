# Evidence-Completion Review — 009-claude-code-support

> This file is an evidence-completion review record produced by five-layer-alignment batch `w3-fu-006-009` on 2026-12-15. It is **not** a fresh `/speckit.review` four-segment implementation/code review of the original 2026-05 implementation (no such review record existed before); it records what was verified now, the residuals found, and the acceptance/status decision.

## 0. Context

| Field | Value |
|-------|-------|
| Requirement Key | `009-claude-code-support` |
| Related Feature | 021 Claude Code Support |
| Repository / Workdir | `/storage/project/cloud-native-ai/spec-kit` |
| Branch / HEAD | `master` @ `2d94516e150dd7f3dbb22e0b4a7167e25852d913` (working tree also carries other batches' uncommitted changes) |
| Review date | 2026-12-15 |
| Reviewer | five-layer-alignment `w3-fu-006-009` evidence-completion executor (single bounded unit) |
| Historical implementation commit | `29cfe0f4b` (add support for claude code, 2026-05-14) |

## 1. Segments (evidence-completion scope)

| Segment | Verdict | Basis |
|---------|---------|-------|
| Process | blocked (evidence-completion finding) | Original process review absent. Legacy tasks.md DoD checkbox rows were converted to the current template's non-checkbox `- DoD-N:` form; `**DoD Status**: pending`. DoD-1/DoD-7 unmet (FR-006/FR-009 residuals below), DoD-2 unverified (red-first ordering: tests + implementation landed together in single commit `29cfe0f4b`; no red-run record). |
| Artifact | pass (evidence-completion scope) | Expected legacy artifact set present: `requirements.md`, `plan.md`, `tasks.md`, `research.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `contracts/claude-code-support.openapi.yaml`, `checklists/requirements.md`; newly landed: `verification.md`, `review.md`, `test-evidence/2026-12-15-*.txt`. Missing: none. Legacy closure-schema elements absent and recorded as closure-gate input defect (not retrofitted). |
| Implementation | blocked | Smoke record pass (exit 0, evidence exists); SC-001/SC-002/SC-004/SC-005 `pass`, SC-003 `partial` (single reviewer walkthrough cannot establish 95% first-time users; ladder fields recorded). QA scenario 3 expectation NOT MET (R1: customized generated command file and `.claudeignore` overwritten; regular-file `CLAUDE.md`/`.claude/project_rules.md` silently replaced by symlinks on instruction refresh; no per-file conflict report; extra user-authored files preserved). QA scenario 5 expected skipped-validation guidance absent (R2). Full pytest regression unrun (R3). Targeted run 53 passed / 1 pre-existing baseline failure unrelated. |
| Code | not-evaluated | No fresh diff/code review in this bounded batch; historical implementation predates later refactors (Feature 022 assistant matrix consolidation etc.). Reason recorded; no blocking entry claimed. |
| Acceptance Reality Check (ARC) | not producible — input error | `closure-acceptance-check.py --spec-dir .specify/specs/009-claude-code-support --json` exits 2: `requirements.md:109 SC-001 carries 0 **Path** markers; exactly one is required (AS-01)`. No verdict / `final_path` record; exit 2 is an input defect, not a feature verdict. Evidence-side assessment: the `Implemented` claim is not fully supported (R1/R2/R4/R5, DoD-1/DoD-7 unmet, DoD-2 unverified) → audit correction `Implemented → Blocked` landed on both carriers (registry row 021 + feature detail 021). |

## 2. Findings / residuals

- **R1 (FR-006, blocking)**: refresh of customized Claude Code files does not preserve or clearly report conflicts — customized generated `.claude/commands/speckit.requirements.md` and `.claudeignore` overwritten by init refresh; regular-file `CLAUDE.md` / `.claude/project_rules.md` silently replaced by symlinks by `generate-instructions.sh`; no per-file conflict report (only generic non-empty-directory warning / anchor-skip lines); extra user-authored files preserved. Contract `claude-code-support.openapi.yaml` 409 `ConflictResult` / `preservedCustomContent` / `conflictedAssets` have no runtime implementation. Reopening condition: implement preservation/conflict reporting and re-run QA scenario 3.
- **R2 (FR-009, minor)**: `--ignore-agent-tools` skip path gives no explicit notice that local Claude Code availability was not verified (QA scenario 5 expected bullet 3 unmet). Reopening condition: print skipped-validation guidance and re-run QA scenario 5.
- **R3 (T062)**: full pytest regression not run in this bounded batch (dispatcher rule forbids full-suite runs) and no dated 009 full-suite record exists. Reopening condition: run full suite via `scripts/bash/run-tests.sh` with name-level baseline comparison.
- **R4 (DoD-2)**: historical red-first ordering unverifiable from the tree (single commit `29cfe0f4b`; no red-run record). Reopening condition: owner ruling on retroactive red-first evidence or waiver.
- **R5 (closure gate input defect)**: legacy `requirements.md` / `plan.md` predate the closure schema (no `**Path**` markers, Runtime Stack & Dependency Ownership, Execution Premises, Inherited Blockers). Reopening condition: dedicated schema-normalization owner flow, then re-run the checker.
- **R6 (test-suite consolidation)**: some original test-file paths referenced by checked task rows were consolidated/removed by later features; current equivalents were exercised (targeted run 53 passed / 1 pre-existing baseline failure unrelated).

## 3. Evidence pointers

- `verification.md` — SC status rows (with ladder for SC-003), smoke record, QA result table, residuals R1–R6, closure-gate reading, status decision
- `test-evidence/2026-12-15-targeted-tests.txt`
- `test-evidence/2026-12-15-smoke.txt`
- `test-evidence/2026-12-15-qa-validation.txt`
- `test-evidence/2026-12-15-package-audit.txt`
- `test-evidence/2026-12-15-closure-gate.txt`

## 4. Outcome

Evidence completed for the 13 legacy unchecked rows: 5 task rows closed `[X]` with evidence, 3 task rows deferred `[~]` with named reasons (T021, T037, T062), 8 legacy DoD rows converted with `DoD Status: pending` (DoD-1/DoD-7 unmet, DoD-2 unverified). verification.md and review.md now exist. Registry Feature 021 status aligned `Implemented → Blocked` (audit correction citing `verification.md`), reopening conditions R1–R5 named.
