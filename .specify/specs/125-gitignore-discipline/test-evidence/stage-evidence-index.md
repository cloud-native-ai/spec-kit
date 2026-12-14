# Stage evidence index — Feature 125 (Gitignore Discipline（忽略纪律）)

`EVIDENCE_DIR` = `.specify/specs/125-gitignore-discipline/test-evidence`

## Stage rows

| Stage | Commit | Evidence |
|-------|--------|----------|
| requirements | `9d22d75d3`（close-out `7821bb644`） | `requirements.jsonl`; `requirements-validator.txt`; `verbatim-check.txt`; `flow-class-lookup.txt`; `loop-state-requirements.json` |
| clarify | `bebf48221`（close-out `4e3fa2c04`） | `clarify-gates.txt`; `clarify.jsonl`; `clarify-facts.txt` |
| plan | `9f1e77d8a`（close-out `3642c579c`） | `plan.md` / `research.md` / `data-model.md` / `quickstart.md` / `contracts/` ×5 / `feature-ref.md`; `plan-gates.txt`; `research-measurements.txt`; `plan-audit.md` |
| tasks | `5adf8fd4a`（close-out `aed0c256c`） | `tasks.md`; `tasks-gates.txt`; `tasks.jsonl`; `coverage-baseline.txt`; `coverage-accounting.txt`; `pre-analyze.txt` |
| checklist | `65bff3c91`（close-out `7e3d5bfac`） | `checklists/requirements-quality-2026-12-14.md`; `checklist-gates.txt`; `checklist.jsonl`; `checklist-selfcheck.txt`; `checklist-spec-readings.txt` |
| analyze (3 轮) | repairs `763cdc3f9` / `7b9d62e72`（records `6a0c789f5`） | `analyze/`（merged-report 与逐波读数）; `repair-r1-gates.txt`; `repair-r2-gates.txt` |
| implement pkg1 (T001–T010) | `e722c5e77` / `138540356` / `46434d912` / `141df338a` / `2a29384e0` | `e2-baseline-run.txt`; `measurements-2026-12-14.txt`; `red-first-2026-12-14.txt`; `us1-guard-run.txt`; `us2-guard-run.txt`; `us2-refresh.txt`; `notes/pre-change-measurements.md` |
| implement pkg2 (T011–T017) | `66c2db13d` / `29a477927` / `06432cad6` / `4c4d3c383` | `us3-guard-run.txt`; `us4-osot-check.txt`; `us5-guard-run.txt`; `mirror-parity.txt`; `verbatim-check-implement.txt` |
| implement pkg3 (T018–T030) | `0ff36846b` / `6e25183f8` | `mirror-parity-final.txt`; `distribution-check.txt`; `scope-closure.txt`; `self-hosting-closure.txt`; `smoke-2026-12-14.txt`; `implement.jsonl` |
| implement close-out (flip) | （本提交） | payload + reading identity rows；两载体 `Planned → Implemented` 已于 `6e25183f8` 翻转（具名偏差，见下） |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=6e25183f86e9ecee964aebb6b0e17f1f59079817
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-14T16:17:03Z

closure_reading_command=python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/125-gitignore-discipline --repo . --json-out .specify/specs/125-gitignore-discipline/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/125-gitignore-discipline/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Implemented
closure_reading_working_tree=clean (git status --porcelain empty at the reading, before the payload write)

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first parent of the implement close-out commit. The reading was taken with a clean working tree, so the measured tree is byte-identical to that commit's tree, and no commit landed between the reading and the flip: the payload, these identity rows and the `HARD_GATE_END_SHA` row land in the single implement close-out commit (owner: `shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at implement close-out).

Deviation from the 123/124 shape (named): this line's pkg3 flipped both carriers to `Implemented` in `6e25183f8` (after verification close, T024–T030), so the payload's `claimed_status` reads `Implemented` at the closure reading and the two-carrier flip is already on the first parent of the close-out commit rather than inside it. The U4 re-run's `claimed_status` is the same value (`Implemented`) and only the `verdict` comparison applies (driver U4 读数 (4)). `waived` is the empty set: the U4 re-run needs no `--waive`.

## Post-close-out containment reading

The authoritative post-close-out reading (the `HARD_GATE_END_SHA` rewrite to this close-out commit + `tests/contract/test_closure_hard_gate.py` over `base..end`) is owned by the driver's U4 and lands after this commit; it is recorded beside this index when it runs, never in `verification.md` (which cannot name its own commit).
