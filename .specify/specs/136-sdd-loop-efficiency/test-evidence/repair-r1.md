# Analyze Repair r1 — 136-sdd-loop-efficiency

- Run: `r20261222T154500Z-136a` / branch `136-sdd-loop-efficiency`
- Input scope: 3 confirmed HIGH findings (`a1-F001`, `a1-F002`, `a3-F001`) only; no shipped source, script or test implementation touched.
- PLAN CONSTRAINT: `plan_constraint=active` (plan_commit `5095ee81f85667c6919dcadee59f035bbf6b5a76`, approved_baseline_commit `6938de0636927f70f2d1377d57622780ca4af21a`); all plan-owned touches are line-level consistency declared in `repair-r1-plan-edits.txt`.

## a1-F001 — stage-prompts SHA-256 re-pin hosts (HIGH confirmed)

- Pin hosts verified in tree: `tests/integration/test_skill_delegation_postprocessing.py:28,252` (`STAGE_PROMPTS` + `READ_ONLY_HASHES["…/stage-prompts.md"]`), `tests/contract/test_skill_delegation_owner_contract.py:43` (`READ_ONLY_HASHES["skills/external/sdd-loop-driver/references/stage-prompts.md"] = 53dba26a…`).
- Edits in `.specify/specs/136-sdd-loop-efficiency/requirements.md`:
  - `:202` FR-004 — names both hosts as SHA-256 pin hosts (re-pin same pass, new content new hash, assertion strength unchanged).
  - `:219` FR-021 — names both hosts in the touched-pinned-value list.
  - `:295` SC-001 — names both hosts for the new-hash re-pin.
  - `:190` Edge Cases — adds the second host beside `test_skill_delegation_postprocessing.py`.
- Sync in `.specify/features/136-sdd-loop-efficiency.md:36` — clarify record now names both hosts (`tests/integration/test_skill_delegation_postprocessing.py`, `tests/contract/test_skill_delegation_owner_contract.py`).
- Verdict `not_supported` adoption: verifier noted feature detail `:36` previously named only one host — corrected at `:36`; verifier noted `SC-007` names no pin host — confirmed no edit needed; `owner_contract` SHA pin presence verified at `:43` (value `53dba26a0b76728f64c05ba8fc76c41fb8465d8822328dc55c46be7f1bcd69c0`).

## a1-F002 — SC-008 allowed-delta mechanically derivable (HIGH confirmed)

- Edit in `.specify/specs/136-sdd-loop-efficiency/requirements.md:302` (SC-008): allowed-delta is now a closed five-class union:
  - (a) plan Expected Artifact Set named members (incl. the 3 newly backfilled `handoff-governance` members);
  - (b) spec-subtree evidence class under `.specify/specs/136-sdd-loop-efficiency/` (`test-evidence/`, `checklists/`, `checkpoints/`, `notes/`, `journal.md`, `verification.md`, `requirements.md`), with explicit containment note that driver records (`checkpoints/**`, `test-evidence/driver-u4-*`) are already included;
  - (c) 094 handoff governance artifacts (handoff-governance): `.specify/anchoring/<goal-slug>/anchor.md` (this line `.specify/anchoring/136-sdd-loop-efficiency/anchor.md`), `.specify/teams/<team-slug>/team.md` (this line `.specify/teams/136-sdd-loop-efficiency/team.md`), `.specify/specs/136-sdd-loop-efficiency/handoff.md`, `.specify/specs/136-sdd-loop-efficiency/writeback/`;
  - (d) wrap-up record class as a closed path-prefix enumeration grounded in `.specify/shared/workflow/artifact-commit-step.md` § What it commits ("run-determination record, exec-quant record, feedback entry, session/memory note") plus the close-out receipt owner: `.specify/session/` (run-determination and session/memory records), `.specify/knowledge/` (memory records, if written at close-out), `.specify/feedback/`, `.specify/exec-quant/records/`, `.specify/retention/closeout/`;
  - (e) plan Fact Impact Sweep existing-guard update set.
  - Outside-set count MUST be 0; main-repo dirty files (e.g. `.specify/trigger/index.json`) and other-line isolated items (135) are not part of this line's change set (base `a7fce6aaf444f694ac2db22a59942d4a67d8eb2b` `base..HEAD` tree + untracked worktree entries), explicitly attributed to main-repo/other line rather than this line's commits.
- EAS backfill in `.specify/specs/136-sdd-loop-efficiency/plan.md:248-250` — 3 rows appended: `.specify/anchoring/136-sdd-loop-efficiency/anchor.md`, `.specify/teams/136-sdd-loop-efficiency/team.md`, `.specify/specs/136-sdd-loop-efficiency/handoff.md` (Category `handoff-governance`, Action `update`, note «094 handoff 建档产物（tasks U4 后按 C-68 产生；SC-008 允许类 handoff-governance）»). Counts 47 → 50 at `plan.md:50`, `plan.md:92`; pure-number sync at `feature-ref.md:101`, `tasks.md:9,52,107`, and `.specify/features/136-sdd-loop-efficiency.md:47,68,72`.
- Verdict `not_supported` adoption: verifier noted `test-evidence/handoff-territory-check.txt` is already covered by the spec-subtree `test-evidence/` class and checklist line 88 lists only anchor/team/handoff — SC-008 keeps `test-evidence/` as a covered class and class (c) enumerates exactly the three governance paths; `requirements.md`/`plan.md` carry no `阶段 wrap-up 记录类` undefined referent anymore (replaced by the closed path set).

## a3-F001 — handoff crew task range vs C-62 forbidden surfaces (HIGH confirmed)

- Edit in `.specify/specs/136-sdd-loop-efficiency/handoff.md`:
  - `:24-30` `## Task Reference` — splits crew-executed `T001–T043` (id range; all required write paths inside `## Territory`) from spec-side `T044–T047` (id range; `verification.md` derivation + Completion Gate readings, protected-surface check and record-gate close-out two-carrier flip); states all `tasks.md` row closures (`[ ]` → `[X]`) are spec-side writes only (C-62/C-67) and the crew MUST NOT edit `tasks.md`.
  - `:59` `## Writeback` — adds that the spec side marks `[X]` in `tasks.md` from the writeback set plus independent verification results (C-66/C-67); C-65 record fields unchanged.
- Frontmatter (`handoff/v1`, `state: active`, `goal_slug`, `team_slug`), `## Status` template sentence, `anchor.md`/`team.md` `handoff_ref` untouched; section headings/order verified equal to `skills/internal/create-team/references/handoff-contract-template.md`: `## Status`, `## Goal`, `## Targets`, `## Task Reference`, `## Territory`, `## Acceptance Criteria`, `## Writeback`, `## Crew`.
- Verdict `not_supported` adoption: T046's task row records to `test-evidence/final-surface-check.txt` (coverage row 11 associates it with `verification.md`) — the spec-side range prose says "protected-surface check and record-gate close-out" without claiming T046 writes `verification.md`; all 47 task rows confirmed `- [ ]` (0 closed).

## Gate readings (full output: `test-evidence/repair-r1-gates.txt`)

- `validate-requirements.py`: status ok, 0 error / 0 warning, 370 lines / 31 definition rows / 13 shared strings, rc 0.
- `pre-analyze-check.py --stage requirements`: decision=pass, errors=0, advisories=617, waived=0, fr=23 sc=8 tasks=47 clauses=46 files=13, rc 0.
- `pre-analyze-check.py --stage plan`: decision=pass, errors=0, advisories=621, waived=0, rc 0.
- `pre-analyze-check.py --stage tasks`: decision=pass, errors=0, advisories=621, waived=0, rc 0.
- `decomposition-check.py --mode tasks`: decision=proceed, fr=23, task_count=47, reasons=[], rc 0.
- Verbatim assertion: `**Input**` window equals prompt commission line verbatim — 283 chars / 453 bytes / SHA-256 `f7c47ced7da9c563e33ece6ffbba9362073784e0766e46e16e278423e6ff2ade`; FR=23, SC=8, Flow Class=execution, Flow Type=-. Handoff three-way consistency (`goal_slug`/`team_slug` + both `handoff_ref`) OK.
