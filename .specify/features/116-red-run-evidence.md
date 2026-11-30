# Feature Detail: Red-Run Evidence（红跑证据一等公民）

**Feature ID**: 116
**Name**: Red-Run Evidence（红跑证据一等公民）
**Description**: 把 red-first 从可断言的散文升级为一等记录：在 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 定义 red-run 三元组（逐字命令、退出码、失败计数/失败名），并在任何声称 red-first 的位置要求该记录；缺失即不可声称 red-first。词表与证据义务纯加法，不改既有 smoke 三元组、状态词表与门禁判定语义。
**Status**: Planned
**Created**: 2026-11-30
**Last Updated**: 2026-11-30

## Overview

Standalone Feature registered at the clarify checkpoint (2026-11-30, Mode A on line `116-red-run-evidence`). The brief originates from Feature 114's review: its report claimed "10-red state recorded" while the repository held only green runs, and the repair round could only reconstruct the red state after the fact (`.specify/specs/114-driver-stability-hardening/review-r1.md` § F2, § 5.4 REC-114-02). This feature makes the red-run observation a first-class record — command, exit code, failing count/names — and requires it wherever red-first is claimed; missing evidence makes the claim unsupported, never silently accepted.

Scope boundary: additive vocabulary and evidence obligations only. The smoke triple, the six-value status set, the five-field measurement ladder, the `Planned → Implemented` four conditions and the `Blocked` transition keep their semantics; the closure checker is not changed; no new store, scanner or engine behavior.

Binding adjudication (recorded in `requirements.md` § Clarifications › Session 2026-11-30（clarify）): create a new Feature 116 rather than extend an existing one — no existing Feature covers red-run evidence as its subject (114 owns driver-stability obligations; REC-114-02 is that review's recommendation, and 114 keeps `Ready for Review`); the ID follows the spec/branch number space, with 115 taken by the parallel line `115-closure-hard-gate`; the index row, this detail file and the spec's Related Feature block land in the same batch.

## Latest Review

- **2026-11-30 — analyze repair**: the analyze report's three HIGH findings closed in place — I-03 (SC-003/FR-009 now define the counted unit of "三要素重复定义": anchored `red_run_<field>=` key lines and `## Red-run record — ` label lines outside the owner/mirror/carrier, prose mentions not counted), E-02 (C-16/GATE-5 gain check (E), command value non-empty, plus the `empty-command` fixture and an executed empty-value capture), E-03 (fixture matrix gains `none-reported`, `names-count-mismatch`, `names-unsorted`, `names-duplicated`, `unresolved-evidence-path`; C-03/C-04 traceability re-attributed). Mechanically fixable MEDIUMs landed in passing (I-01/I-02/I-04/I-08/I-09/I-10/I-11/I-12/E-01/U-04/U-05/U-07/F-01); LOW rows deferred to implement. Validators: validate-requirements ok, validate-tasks PASS 0 error, pre-analyze plan/tasks pass 0 error. Evidence: `.specify/specs/116-red-run-evidence/test-evidence/repair-e02-empty-command.txt`, `quickstart-gate-command-form.txt` § S-9. Status remains `Planned`.
- **2026-11-30 — analyze**: cross-artifact analysis round 1 landed — 25 findings (0 CRITICAL / 3 HIGH / 18 MEDIUM / 4 LOW); three fresh-context read-only detection scopes plus a validation wave (3 confirm / 1 downgrade / 0 reject); FR coverage 11/11, clause coverage 26/26 claimed, 0 beyond the frozen baseline. Report: `.specify/specs/116-red-run-evidence/test-evidence/analyze-report.md`. Status remains `Planned`.
- **2026-11-30 — tasks**: `tasks.md` landed — 26 tasks in 6 phases (6 `[P]` rows), GATE-1…GATE-7 emitted, Requirement Coverage Map 11 FR / 6 SC, 26 clauses each claimed exactly once; `validate-tasks.py` PASS (0 error / 4 known warnings: `green-cross-phase` ×1 and `parallel-safe` ×3, adjudicated in `test-evidence/tasks-validator.txt`); `pre-analyze-check --stage tasks` `decision=pass` (0 error / 19 expected missing-path advisories); clause coverage claimed 26 / FR 11/11. Status remains `Planned` — tasks generation initiates no lifecycle transition.
- **2026-11-30 — checklist**: `checklists/red-run-evidence-2026-11-30.md` landed — 35 requirements-quality items (CHK001…CHK035; 15 satisfied / 20 open; 100% traceability; soft cap 40 not exceeded) in eight quality-dimension sections, focused on the record schema/owner and evidence verifiability. Same-author detection was delegated to three fresh-context read-only detectors (A requirements-internal 12 / B design cross-check 12 / C tasks cross-check 12): 31 accepted (merged into 20 open items), 5 dropped with reasons, 0 downgraded; nine detector anomaly lines all disposed. Status remains `Planned` — a pre-implement checklist initiates no lifecycle transition. Evidence: `.specify/specs/116-red-run-evidence/test-evidence/checklist-stage-2026-11-30.md`.
- **2026-11-30 — plan**: `plan.md` + Phase 1 set landed — `data-model.md` (6 entities / 13 invariants), `contracts/` ×3 (26 clauses: RR-01…RR-10, CS-01…CS-08, AD-01…AD-08), `quickstart.md` (6 scenarios, executed/disclaimed states declared per example), `feature-ref.md`; 24-row Constitution Check (all Pass); decision tension T-001 (one labeled block per red-first observation, claims resolve by test-set label) validated `status: ok` after the delegated audit falsified the earlier single-record draft; `pre-analyze-check --stage plan` `decision=pass` (0 error / expected missing-path advisories only); mirror baseline rc 0 (zero drift). Same-author score delegated in three disjoint fresh-context scopes (Constitution Check / artifacts / tension semantics); records in `.specify/specs/116-red-run-evidence/test-evidence/`. Status Draft → Planned.
- **2026-11-30 — clarify (Mode A, self-adjudicated)**: Feature 116 bound — `.specify/features.md` row (Draft), this detail file and the `requirements.md` Related Feature cross-reference. Re-measured after the Session edit: `validate-requirements.py` status `ok` (0 error / 0 warning; 181 lines / 17 definition rows / 5 shared strings), `pre-analyze-check.py --stage requirements` `decision=pass` (0 error / 0 advisory; fr=11 sc=6), and the registry contract tests `test_spec_feature_binding_integrity.py` (C-0/C-1/C-2) + `test_registry_completeness.py` (c3) green via `scripts/bash/run-tests.sh`. Evidence: `.specify/specs/116-red-run-evidence/test-evidence/clarify-validator.txt`, `clarify-pre-analyze.txt`, `clarify-registry-guards.txt`.
- **2026-11-30 — requirements stage**: `requirements.md` authored — 3 user stories, 11 FR / 6 SC, shared strings STR-001…STR-005, runtime stack 4 rows (all signed-contract). Gates: validator `status: ok` (0/0; 177 lines at that reading, 17 definition rows / 5 shared strings), `pre-analyze-check --stage requirements` `decision=pass` (errors=0 / advisories=0; fr=11 sc=6), flow class `execution` by declaration. Evidence: `test-evidence/requirements-validator.txt`, `pre-analyze-requirements.txt`, `flow-class-lookup.txt`; requirements-quality checklist at `checklists/requirements.md`.

## Key Changes

1. **Owner schema**: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary gains the single red-run record definition — verbatim command, observed exit code, failing count plus runner-reported failing names — with the validity rule that exit 0 or an empty failing list is not a red run; the `.specify/shared/` mirror is written in the same batch and kept byte-identical.
2. **Declarative carrier**: `templates/verification-log-template.md` carries the machine-readable `red_run_*` fields (STR-001…STR-005) as labeled blocks — one block per red-first observation, present exactly when a feature claims red-first, each valid per the owner definition.
3. **Gate**: a machine-checkable Completion Gate item requires every red-first claim to resolve to a complete record; a missing or invalid record blocks implement closure.
4. **Claim surfaces**: the four closed classes — tasks' red-first evidence obligation, implement's red observation, the feature `verification.md`, and review/detail/summary prose — reach the schema by pointer (repo-relative path + `§ Verification Vocabulary`) and never restate the triple.
5. **Audit rule**: a claim without a compliant record is marked unsupported and withdrawn or re-pointed; green runs and post-change reconstructions never serve as red-first evidence, while a pre-change reconstruction may be kept as a dated teeth-check record.
6. **Additive parity**: smoke record fields, status vocabulary, measurement ladder, the four `Planned → Implemented` conditions and the `Blocked` transition are unchanged; no new store, scanner, scheduler or engine behavior.

## Implementation Notes

- **Additive only**: the red-run schema is a second, independent record next to the smoke record; existing semantics are untouched and the stability judge is name-level against the implement-frozen baseline (`--names-out` form).
- **One owner, pointers elsewhere**: the triple is defined only in `acceptance-hardening.md` § Verification Vocabulary (framework source and `.specify` mirror); every other surface references it, never copies it.
- **Capture at failure time**: the record is produced when the red run happens; backfilling after implementation lands, or re-running against a changed tree, is forbidden.
- **No engine change**: `run-determination.py --red-first-refs` keeps its parameter set and behavior; a non-compliant referenced file is treated as unsupported evidence under the schema, not by engine logic.
- **Forward-only**: dated red-run notes that predate the schema are not rewritten; they are cited as dated records only.

## Future Evolution Suggestions

- After the schema has been exercised on several features, measure how often prose red-first claims lack a resolvable record; add a deterministic checker only if that evidence shows the audit rule alone is insufficient.
- If an external consumer later needs to parse the record mechanically, consider a stable regex pinned beside the owner definition — defer until such a consumer exists.

## Related Files

- `.specify/specs/116-red-run-evidence/requirements.md` — this feature's spec
- `.specify/specs/116-red-run-evidence/plan.md` — implementation plan (owner subsection, carrier block, GATE-5, three skill edits, structural guard)
- `.specify/specs/116-red-run-evidence/data-model.md` — 6 entities / 13 invariants
- `.specify/specs/116-red-run-evidence/contracts/` — 3 contracts (26 clauses)
- `.specify/specs/116-red-run-evidence/quickstart.md` — 6 verification scenarios
- `.specify/specs/116-red-run-evidence/feature-ref.md` — Feature 116 binding and evidence maps
- `.specify/specs/116-red-run-evidence/checklists/requirements.md` — requirements-stage quality checklist
- `.specify/specs/116-red-run-evidence/checklists/red-run-evidence-2026-11-30.md` — checklist-stage requirements-quality checklist (35 items)
- `.specify/specs/116-red-run-evidence/tasks.md` — dependency-ordered task list (26 tasks / 6 phases; GATE-1…GATE-7)
- `.specify/specs/116-red-run-evidence/coverage-baseline.txt` — clause-coverage baseline frozen at tasks generation (base-sha `0147a359eb6a`)
- `.specify/specs/116-red-run-evidence/test-evidence/` — plan-stage measurements, baseline captures, the delegated audit record, the analyze report and the repair captures
- `shared/workflow/acceptance-hardening.md` + `.specify/shared/workflow/acceptance-hardening.md` — owner surface to extend (not yet modified)
- `templates/verification-log-template.md` + `.specify/templates/verification-log-template.md` — declarative carrier to extend (not yet modified)
- `.specify/specs/114-driver-stability-hardening/review-r1.md` — trigger evidence (§ F2 / REC-114-02)

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-11-30 | requirements | Draft | 11 FR / 6 SC; validator ok 0/0; pre-analyze requirements pass (fr=11 sc=6); checklist landed |
| 2026-11-30 | clarify | Draft | Feature 116 bound — index row + this detail file + spec cross-reference; validator and pre-analyze re-measured green; registry contract tests green |
| 2026-11-30 | plan | Planned | plan.md + data-model (6 entities / 13 invariants) + contracts ×3 (26 clauses) + quickstart (6 scenarios) + feature-ref; tension T-001 ok; pre-analyze plan pass 0 error / 11 expected advisories; mirror baseline zero drift; same-author audit delegated in three disjoint scopes |
| 2026-11-30 | checklist | Planned | red-run-evidence-2026-11-30.md — 35 items (15 established / 20 open), 100% traceability; same-author detection in three scopes (36 raw → 31 accepted / 5 dropped / 0 downgraded); structure check PASS; no lifecycle transition (pre-implement) |
| 2026-11-30 | tasks | Planned | tasks.md — 26 tasks / 6 phases / 6 `[P]` rows; GATE-1…GATE-7; validate-tasks PASS 0 error / 4 adjudicated warnings; pre-analyze tasks pass 0 error; clause coverage 26/26 claimed, FR 11/11; coverage-baseline.txt frozen (787 lines, base-sha 0147a359eb6a) |
| 2026-11-30 | analyze | Planned | analyze-report.md — 25 findings (0 CRITICAL / 3 HIGH / 18 MEDIUM / 4 LOW); three detection scopes + validation wave; FR 11/11, clause 26/26, 0 beyond baseline |
| 2026-11-30 | analyze repair | Planned | I-03 / E-02 / E-03 closed (counted unit defined; GATE-5 (E) + empty-command fixture; five fixture legs + traceability re-attribution); mechanical MEDIUMs landed; validators 0 error |

## Related Specifications/Requirements

- Specification: .specify/specs/116-red-run-evidence/requirements.md
  Quality Checklist: .specify/specs/116-red-run-evidence/checklists/requirements.md