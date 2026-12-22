# Stage evidence index — 136-sdd-loop-efficiency (SDD Loop Efficiency（SDD 循环效率）)

`EVIDENCE_DIR` = `.specify/specs/136-sdd-loop-efficiency/test-evidence`

## Stage rows

| Stage | Commit | Evidence |
|-------|--------|----------|
| requirements | `5c86e78c4`（close-out `0e52aba51` / checkpoint `731c1f73b`） | `requirements.md`; `checklists/requirements.md`; `test-evidence/requirements.jsonl`; `flow-class-lookup.txt`; `requirements-validator.txt`; `pre-analyze.txt`; `verbatim-check.txt` |
| clarify | `6d979ad19`（close-out `47b098e93` / checkpoint `767826592`） | `requirements.md` Clarifications; `checklists/requirements.md`; `clarify.jsonl` |
| plan | `5095ee81f`（fix `6f839cd11` / close-out `62bb73248` / checkpoint `cb47a6af0`） | `plan.md`; `research.md`; `data-model.md`; `contracts/` (4 files, 46 clauses); `quickstart.md`; `feature-ref.md`; `plan.jsonl` |
| tasks (+ handoff) | `e7bdadb7a`（close-out `b8b2d995d` / handoff `88ed7b904`） | `tasks.md`; `coverage-baseline.txt`; `handoff.md`; `.specify/anchoring/136-sdd-loop-efficiency/anchor.md`; `.specify/teams/136-sdd-loop-efficiency/team.md`; `tasks.jsonl`; `handoff-territory-check.txt` |
| checklist | `8b28e78d5`（close-out `1aaba9437`） | `checklists/requirements-quality-2026-12-23.md`; `checklist.jsonl` |
| analyze (R1→repair-r1→R2) | repair `1e7768891`（close-out `baa6af431` / integrate `ec60b13d0` / checkpoint `03dd0f99f`） | `analyze/` (R1/R2 findings + merged-report); `analyze.jsonl`; `repair-r1.md`; `repair-r1-gates.txt`; `repair-r1-plan-edits.txt` |
| implement PKG-0 (wp01) | `7e30d4cf5` / `da6bd854c` / `a1a69de2f` | `baseline-failed.txt` (289 names); `coverage-baseline.txt`; `notes/pre-change-measurements.md`; `test-evidence/baseline-slot.txt`; `implement.jsonl` E2 transport row |
| implement Wave 1 (wp02 US1 + wp03 US2) | `798738ca7` / `ad84d10f3`; `9d73e107a` / `55fbc0a65` / `fea9239f8` | `us1-*.txt`; `us2-*.txt`; `test_sdd_loop_driver_stage_prompt_discipline.py`; `test_sdd_loop_driver_context_budget.py`; `wp-wave-readings.md` |
| implement Wave 2 (wp04 US3 + wp06 US5) | merged `e99f72fe` / `b9df7e38` | `us3-*.txt`; `us5-*.txt`; `wp-gate.py` WG-19; `efficiency-model.md` §2.9; `wp-wave-readings.md` |
| implement wp05 (US4, dependency-edge) | merged `0bc56c8d9` | `us4-*.txt`; `test_sdd_loop_driver_package_merge.py`; `wp-wave-readings.md` |
| implement wp07 (US6) + wp08 (Polish) | `ee737b325` / `5e7bbbf77`; `042039f8e` / `32c6ae8f8` / `d0b7e29ab` | `us6-mirrors.txt`; `guard-suite.txt`; `guard-suite-new-failures.txt`; `notes/quickstart-run.md`; `notes/red-first-evidence.md`; `test-evidence/mutation-drills.md`; `verification.md` |
| implement close-out T047 (wp09) | candidate tree `75133ccd38022c7a3cd56b88d5843ee373b23e13`（tasks.md 47/47 `[x]`, carriers `Planned`） | `closure-verdict.json` payload; reading identity rows below; `verification.md` (`HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA`); `tasks.md` (47/47 `[x]`) |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=75133ccd38022c7a3cd56b88d5843ee373b23e13
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-22T18:06:21Z

closure_reading_command=python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/136-sdd-loop-efficiency --repo . --json-out .specify/specs/136-sdd-loop-efficiency/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/136-sdd-loop-efficiency/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
