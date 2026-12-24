# Stage evidence index — 137-file-spacetime-coordinate

`EVIDENCE_DIR` = `.specify/specs/137-file-spacetime-coordinate/test-evidence`

## Stage rows

| Stage | Commit / evidence | Evidence |
|-------|-------------------|----------|
| requirements | spec artifacts committed pre-implement | `requirements.md`; `requirements-validator.txt`; `verbatim-check.txt`; `measurements-2026-12-23.txt`; `requirements.jsonl`; `checkpoints/01-requirements.md` |
| clarify | spec artifacts committed pre-implement | `clarify-taxonomy-scan.txt`; `clarify-gates.txt`; `clarify-binding-rescan.txt`; `clarify.jsonl`; `checkpoints/02-clarify.md` |
| plan | plan commit `55e6514e0` | `plan.md` / `research.md` / `data-model.md` / 3 `contracts/` / `quickstart.md` / `feature-ref.md`; `plan-gates.txt`; `plan-measurements.txt`; `plan-audit.md`; `plan.jsonl`; `eas-snapshot-a7e29a69f.txt`; `checkpoints/03-plan.md` |
| tasks | spec artifacts committed pre-implement | `tasks.md`; `tasks-gates.txt`; `tasks-baseline-mirrors.txt`; `tasks-measurements.txt`; `coverage-baseline.txt`; `coverage-accounting.txt`; `plan-derived-coverage.txt`; `checkpoints/04-tasks.md` |
| checklist | spec artifacts committed pre-implement | `checklists/requirements.md`; `checklists/requirements-quality-2026-12-23.md`; `checklist-gates.txt`; `checklist-selfcheck.txt`; `checklist-spec-readings.txt`; `checklist.jsonl`; `checkpoints/05-checklist.md` |
| analyze | spec artifacts committed pre-implement | `analyze/`; `repair-r1.md`..`repair-r4.md`; `analyze.jsonl`; `checkpoints/06-analyze.md` |
| implement pkg1 (T001–T013) | `3856defc3`..`d359044b3` | `notes/pre-change-measurements.md`; `notes/red-first-evidence.md`; `red-first-2026-12-23.txt`; `baseline-failed.txt`; `e2-baseline-run.txt`; `baseline-slot.txt`; `baseline-pointer.txt`; `implement.jsonl`; `pkg1-gitignore-gate.txt` |
| implement pkg2 (T014–T023 / US1+US2) | `afd525ffa`..`0caf5a316` | `us1-guards.txt`; `us2-guards.txt`; `us2-grammar-guard.txt`; `us2-pin-audit.raw.txt`; `pkg2-gitignore-gate.txt`; `pkg2-mirrors-check.txt` |
| implement pkg3 (T024–T038 / US3+US4) | `5d89fc1bb`..`b79486cf9` | `us3-guards.txt`; `us4-guards.txt`; `us4-no-anchor-surface.txt`; `script-interface-check.txt`; `pkg3-gitignore-gate.txt` |
| implement pkg4 (T039–T052 / US5) | `728e06adc`..`c31c37e94` | `us5-owner-chapters.txt`; `us5-term-binding.txt`; `us5-supersession-readonly.txt`; `us5-boundaries-adoption.txt`; `us5-glossary.txt`; `us5-framework-map.txt`; `us5-wiring-minimal.txt`; `mutation-drill-legacy.txt`; `mutation-drill-selector.txt`; `us5-guards-all.txt`; `us5-declaration-consumers.txt` |
| implement pkg5 (T053–T061 / US6+Polish close-out) | `187f39701` / `d56d630af` / `33fe33cce` (candidate tree C) | `us6-zero-second-stack.txt`; `docs-sync-eval.txt`; `us6-mirrors-docs.txt`; `scope-closure.txt`; `us6-carriers.txt`; `notes/quickstart-run.md`; `smoke-2026-12-23.txt`; `gate1-run.txt`; `gate1-failed-names-current.txt`; `verification.md`; `tasks.md` (61/61 `[x]`); both lifecycle carriers `Planned` on candidate tree C |
| implement close-out flip | candidate tree `33fe33cce1b9d8260d3449a68d2ced65a3702367` → this close-out commit (B) | `closure-verdict.json` payload + reading identity rows below; two-carrier `Planned → Implemented` flip in the single implement close-out commit; `close-out-receipt.txt` |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=33fe33cce1b9d8260d3449a68d2ced65a3702367
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-23T09:02:10Z

closure_reading_command=python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/137-file-spacetime-coordinate --repo . --json-out .specify/specs/137-file-spacetime-coordinate/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/137-file-spacetime-coordinate/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Planned
closure_reading_working_tree=clean (tracked tree clean at the reading: `git status --porcelain` empty, `git diff --quiet` rc 0, `git diff --cached --quiet` rc 0; both carriers `Planned`; the payload write is the reading's only write after the clean check)
exit_code=0
verdict=accept
payload=closure-verdict.json
reasons=none
waived=none
claimed_status=Planned
working_tree=clean

Payload summary: `final_path={"blocked": 0, "deferred": 0, "fail": 0, "partial": 0, "pass": 5, "total": 5, "unknown": 0}`;
`completion_conditions={"every_final_path_pass": true, "no_open_rows": true, "smoke_record_pass": true,
"status_row_per_criterion": true}`; `tasks={"closed": 61, "deferred": 0, "in_progress": 0, "open": 0}`;
`flow_class=execution`; `claimed_status=Planned`; `verdict=accept`; `reasons=[]`; `waived=[]`;
`smoke={"command": "env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_path_time_positioning_engine.py",
"evidence_exists": true, "evidence_path": ".specify/specs/137-file-spacetime-coordinate/test-evidence/smoke-2026-12-23.txt",
"exit_code": "0", "present": true, "records": 1}`.

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first
parent of the implement close-out commit. The reading was taken with a clean tracked working tree and both
carriers still `Planned`, so the measured tree is byte-identical to that commit's tree, and no commit
landed between the reading and the flip: the payload (`closure-verdict.json`), these identity rows, the
close-out receipt and the two-carrier `Planned → Implemented` flip land together in the single implement
close-out commit (owner: `shared/workflow/acceptance-hardening.md` § Feature Status § The record-based
hard gate at implement close-out).
