# Stage evidence index — 133-loop-state-recovery (Feature 065 remainder slices 065b/065c)

`EVIDENCE_DIR` = `.specify/specs/133-loop-state-recovery/test-evidence`

## Stage rows

| Stage | Commit | Evidence |
|-------|--------|----------|
| requirements | `395846dcb`（close-out `c52f83b37`） | `requirements.md`; `requirements-validator.txt`; `verbatim-check.txt`; `flow-class-lookup.txt`; `measurements-2026-12-18.txt`; `pre-analyze.txt`; `requirements.jsonl` |
| clarify | `094164776`（close-out `b75d808b0`） | `clarify-gates.txt`; `clarify.jsonl`; `clarify-facts.txt`; `flow-class-lookup.txt` |
| plan | `2aecb274f`（close-out `f91003518`） | `plan.md` / `research.md` / `data-model.md` / `quickstart.md` / `contracts/` x4 / `feature-ref.md`; `plan-gates.txt`; `research-measurements.txt`; `plan-audit.md`; `plan.jsonl` |
| tasks | `39b1b71da`（close-out `120ec5efc`） | `tasks.md`; `tasks-gates.txt`; `tasks.jsonl`; `coverage-baseline.txt`; `coverage-accounting.txt` |
| checklist | `d96322873`（close-out `09bbdf9ae`） | `checklists/requirements.md`; `checklists/requirements-quality-2026-12-18.md`; `checklist-gates.txt`; `checklist.jsonl`; `checklist-selfcheck.txt`; `checklist-spec-readings.txt` |
| analyze (2 rounds) | repair `1bfd5b04a` / checkpoint `b0e6ef62c` | `analyze/`; `repair-r1.md`; `repair-r1-gates.txt`; `analyze.jsonl` |
| implement pkg1 (T001–T009) | `a167c4266` / `e080ced26` | `pre-change-measurements.md`; `coverage-accounting.txt`; `red-first-evidence.md`; `baseline-failed.txt`; `us1-interruptions.txt`; `implement.jsonl` (seq 1–4) |
| implement repair-r1/r2 | `07e0cb30a` / `b0b491050` | `implement-repair-r1.md`; `implement-repair-r2.md`; `implement.jsonl` (seq 5, 7) |
| implement pkg2 (T012–T026) | `eab904524` | `us2-check-spine.txt`; `us3-recover.txt`; `implement.jsonl` (seq 6) |
| implement pkg3 (T027–T038) | `5baa9066a` / `8c40f02bc` / `d83c94089` / `eaf7b1358` | `us4-locks.txt`; `us5-docs.txt`; `implement.jsonl` (seq 8–11) |
| implement pkg4 (T039–T049) | `ca08f78d8` / `9496ba619` | `us6-compat-guards.txt`; `us6-065a-regression.txt`; `script-interface.txt`; `us6-docs-mirror.txt`; `guard-suite.txt`; `mutation-drills.txt`; `self-test.txt`; `us6-compat.txt`; `baseline-diff.txt`; `scope-closure.txt` |
| implement pkg4 Polish (T050–T052) | `125d92162` / `ecd8c5ef1` / `2940e3738` | `notes/quickstart-run.md`; `smoke-2026-12-18.txt`; `verification.md` (SC-001…SC-010, smoke record, GATE-1…GATE-6 readings, joint acceptance rows, status-flip ruling disclosure) |
| implement close-out flip | candidate tree `2940e3738` → this close-out commit | `closure-verdict.json` payload + reading identity rows; two-carrier `Planned → Implemented` flip in the single implement close-out commit |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=2940e3738785b623614aa8eda785eeb25d530df6
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-18T05:38:27Z

closure_reading_command=python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/133-loop-state-recovery --repo . --feature-detail .specify/features/065-loop-interruption-recovery.md --json-out .specify/specs/133-loop-state-recovery/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/133-loop-state-recovery/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Planned
closure_reading_working_tree=clean (git status --porcelain empty at the reading, before the payload write)

Payload summary: `final_path={"blocked": 0, "deferred": 0, "fail": 0, "partial": 0, "pass": 7, "total": 7, "unknown": 0}`;
`completion_conditions={"every_final_path_pass": true, "no_open_rows": true, "smoke_record_pass": true,
"status_row_per_criterion": true}`; `tasks={"closed": 52, "deferred": 0, "in_progress": 0, "open": 0}`;
`flow_class=execution`; `reasons=[]`; `waived=[]`.

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first
parent of the implement close-out commit. The reading was taken with a clean working tree and both carriers
still `Planned`, so the measured tree is byte-identical to that commit's tree, and no commit landed between
the reading and the flip: the payload (`closure-verdict.json`), these identity rows and the two-carrier
`Planned → Implemented` flip land together in the single implement close-out commit (owner:
`shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at implement close-out).

Notes on the reading sequence (disclosed): (1) the first invocation without a carrier flag exited 2
(input error: the spec key `133-loop-state-recovery` has no registry row by design — bound to Feature 065);
repaired by adding `--feature-detail .specify/features/065-loop-interruption-recovery.md` on the same
candidate tree, per acceptance-hardening "exit code 2 is an input defect, never a verdict". (2) that run
returned `block` on `runtime-dependency-not-owned: RS-004/RS-005/RS-007` because verification.md lacked
the three in-scope runtime rows' `RS-NNN_joint_acceptance` keys; the keys (with existing evidence pointers)
were added and the candidate tree re-committed as `ecd8c5ef1`, after which the clean-tree reading accepted.
The candidate tree was refreshed once more with the status-flip ruling disclosure in verification.md
(`2940e3738`), measured again on the clean tree: verdict accept, claimed_status Planned, final_path 7/7 pass.
