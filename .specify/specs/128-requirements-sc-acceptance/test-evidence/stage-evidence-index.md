# Stage evidence index — Feature 128 (Requirements SC Acceptance（需求模板与 SC 验收门）)

`EVIDENCE_DIR` = `.specify/specs/128-requirements-sc-acceptance/test-evidence`

## Stage rows

| Stage | Commit | Evidence |
|-------|--------|----------|
| requirements | `1ea8eff48`（close-out `df8f0d64d`） | `requirements.jsonl`; `requirements-validator.txt`; `verbatim-check.txt`; `flow-class-lookup.txt` |
| clarify | `29f8b266c`（close-out `edec9ee7c`） | `clarify-gates.txt`; `clarify.jsonl`; `clarify-facts.txt` |
| plan | `6b04258ce`（close-out `66b733380`） | `plan.md` / `research.md` / `data-model.md` / `quickstart.md` / `contracts/` ×4 / `feature-ref.md`; `plan-gates.txt`; `plan-audit.md`; `plan-sweep-readings.txt`; `plan-baseline.txt` |
| tasks | `bb1c93e9e`（close-out `88f6d6189`） | `tasks.md`; `tasks-gates.txt`; `tasks.jsonl`; `coverage-baseline.txt`; `coverage-accounting.txt`; `pre-analyze.txt` |
| checklist | `99615d289`（close-out `d05f7b8f6`） | `checklists/requirements-quality-2026-12-16.md`; `checklist-gates.txt`; `checklist.jsonl`; `checklist-selfcheck.txt`; `checklist-spec-readings.txt`; `checklist-stage-2026-12-16.md` |
| analyze (4 轮) | repairs `5f37b766b` / `bb8678642` / `e35d7e71f` / `41b17c1ef`（records `314bcf713` / `8b39bcf5e`; checkpoint `fe42d3166`） | `analyze/`（merged-report 与逐波读数）; `analyze.jsonl`; `repair-r1-gates.txt`; `repair-r2-gates.txt`; `repair-r3-gates.txt`; `repair-r1.jsonl`; `repair-r2.jsonl`; `repair-r3.jsonl` |
| implement pkg1 (T001–T007) | `ff8d8eafb` / `2f21d5e85` / `3e77c825c` | `e2-baseline-run.txt`; `pre-change-measurements.md`; `measurements-2026-12-16.txt`; `red-first-2026-12-16.txt`; `red-first-evidence.md`; `verbatim-check-implement.txt`; `implement.jsonl` |
| implement pkg2 (T008–T014) | `01c9a6816` / `cc399c6c9` | `us1-guard-run.txt` |
| implement pkg3 (T015–T018) | `90fce0073` / `1b0999011` | `us2-guard-run.txt` |
| implement pkg4 (T019–T028) | `03ac4b969` / `7e68f4c77` | `us3-guard-run.txt`; `us3-non-retroactive.txt` |
| implement pkg5 (T029–T034) | `9e1685719` | `us4-scope-readings.txt`; `us4-osot-check.txt`; `us5-corpus-safety.txt`; `mirror-parity-final.txt`; `distribution-check.txt`; `us5-repin-check.txt`; `zero-new-mechanism.txt` |
| implement pkg6 (T035–T038) | `9f303aa4a` | `us6-writing-compliance.txt`; `scope-closure.txt`; `us6-closed-set-claim.txt`; `us6-plan-boundary.txt` |
| implement pkg7 (T039–T045) | `935b9d983` | `quickstart-run.md`; `mirror-refresh-verify.txt`; `affected-suite-run.txt`; `affected-suite-failed.names.txt`; `smoke-2026-12-16.txt`; `verification.md`; `closure-verdict.json` |
| implement close-out (flip) | （本提交） | payload + reading identity rows；两载体 `Planned → Implemented` 已于 `935b9d983` 翻转（具名偏差，见下） |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=935b9d983cadc46d88618595c160417da9f1bcbc
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-16T11:00:37Z

closure_reading_command=python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --repo . --json-out .specify/specs/128-requirements-sc-acceptance/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/128-requirements-sc-acceptance/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Implemented
closure_reading_working_tree=clean (git status --porcelain empty at the reading, before the payload write)

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first parent of the implement close-out commit. The reading was taken with a clean working tree, so the measured tree is byte-identical to that commit's tree, and no commit landed between the reading and the flip: the payload, these identity rows and the `HARD_GATE_END_SHA` row land in the single implement close-out commit (owner: `shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at implement close-out).

Deviation from the 123 shape (named, same as the 124/125 precedent): this line's pkg7 flipped both carriers to `Implemented` in `935b9d983` (after the closure verdict was already `accept` under claimed `Planned`), so the payload's `claimed_status` reads `Implemented` at the closure reading and the two-carrier flip is already on the first parent of the close-out commit rather than inside it. The U4 re-run's `claimed_status` is the same value (`Implemented`) and only the `verdict` comparison applies (driver U4 读数 (4)). `waived` is the empty set: the U4 re-run needs no `--waive`.

## Post-close-out containment reading

The authoritative post-close-out reading (the `HARD_GATE_END_SHA` rewrite to this close-out commit + `tests/contract/test_closure_hard_gate.py` over `base..end`) is owned by the driver's U4 and lands after this commit; it is recorded beside this index when it runs, never in `verification.md` (which cannot name its own commit).
