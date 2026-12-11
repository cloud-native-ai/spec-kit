# Stage evidence index — Feature 124 (Docs Pattern Discipline（文档模式纪律）)

`EVIDENCE_DIR` = `.specify/specs/124-docs-pattern-discipline/test-evidence`

## Stage rows

| Stage | Commit | Evidence |
|-------|--------|----------|
| requirements | `ccf62e0c6`（close-out `f63fce67d`） | `requirements-validator.txt`; `requirements.jsonl`; `flow-class-lookup.txt`; `verbatim-check.txt` |
| clarify | `de15fcd59`（close-out `7e24a540b`） | `clarify-gates.txt`; `clarify.jsonl`; `clarify-facts.txt` |
| plan | `f5fafa6f8`（close-out `4f94d8870`） | `plan.md` / `research.md` / `data-model.md` / `quickstart.md` / `contracts/` ×5 / `feature-ref.md`; `plan-gates.txt`; `research-measurements.txt`; `plan-audit.md` |
| tasks | `38b3f87fe`（close-out `eebe3330d`） | `tasks.md`; `tasks-gates.txt`; `tasks.jsonl`; `coverage-baseline.txt`; `coverage-accounting.txt`; `pre-analyze.txt` |
| checklist | `0b44f8060`（close-out `d430cdfdb`） | `checklists/requirements-quality-2026-12-11.md`; `checklist-gates.txt`; `checklist.jsonl`; `checklist-selfcheck.txt`; `checklist-spec-readings.txt` |
| analyze (5 轮 + 终检) | repairs `fe1908097` / `e2e200a55` / `2728505ec` / `02b9aa497`（checkpoints `2d84fbbc0`） | `test-evidence/analyze/`（merged-report 与逐波读数）; `repair-r1-gates.txt` … `repair-r4-gates.txt` |
| implement (pkg1–pkg3) | `55fbd8509` / `ff90c7e0e` / `8c50d679a` / `dbbe3798b` / `ddf061410` / `b69729019` / `58156e338` / `2c0521d20` / `2fb8d6c8b` / `d2c8f1fe0` / `5bb26817c` / `e7ae00b8e` / `2d2c618da` / `aa1058bcf` / `f2b2eaaeb` | `red-first-2026-12-11.txt`; `baseline-run.txt`; `green-run.txt`; `guard-faces.txt`; `us2-guard-run.txt` / `us3-guard-run.txt` / `us4-guard-run.txt`; `mirror-parity-final.txt`; `scope-audit.txt`; `relative-criteria.txt`; `expression-compat.txt`; `two-hats.txt`; `single-owner-readings.txt`; `sc-005-wiring.txt`; `measurements-2026-12-11.txt`; `notes/`（pre-change-measurements、quickstart-run） |
| implement close-out (flip) | （本提交） | payload + reading identity rows；两载体 `Planned → Implemented` 已于 `aa1058bcf` 翻转（先 accept 后翻转，见 `verification.md` § Completion Gate readings） |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=f2b2eaaebc708d431e0b4ec1ced6fa6f1a85dc1a
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-11T08:55:33Z

closure_reading_command=python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/124-docs-pattern-discipline --repo . --feature-detail .specify/features/124-docs-pattern-discipline.md --feature-registry .specify/features.md --json-out .specify/specs/124-docs-pattern-discipline/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/124-docs-pattern-discipline/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Implemented
closure_reading_working_tree=clean (git status --porcelain empty at the reading, before the payload write)

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first parent of the implement close-out commit. The reading was taken with a clean working tree, so the measured tree is byte-identical to that commit's tree, and no commit landed between the reading and the flip: the payload, these identity rows, the `HARD_GATE_END_SHA` row and the status state land in the single implement close-out commit (owner: `shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at implement close-out).

Deviation from the 123 shape (named): this line's pkg3 flipped both carriers to `Implemented` in `aa1058bcf` (after a first `accept` under claimed `Planned`), so the payload's `claimed_status` reads `Implemented` at the closure reading — the U4 re-run's `claimed_status` is the same value and only the `verdict` comparison applies (driver U4 读数 (4)). `waived` is the empty set: the U4 re-run needs no `--waive`.

## Post-close-out containment reading

The authoritative post-close-out reading (the `HARD_GATE_END_SHA` rewrite to this close-out commit + `tests/contract/test_closure_hard_gate.py` over `base..end`) is owned by the driver's U4 and lands after this commit; it is recorded beside this index when it runs, never in `verification.md` (which cannot name its own commit).
