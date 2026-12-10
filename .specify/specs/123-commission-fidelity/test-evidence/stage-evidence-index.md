# Stage evidence index — Feature 123 (Commission Fidelity（委托保真）)

`EVIDENCE_DIR` = `.specify/specs/123-commission-fidelity/test-evidence`

## Stage rows

| Stage | Commit | Evidence |
|-------|--------|----------|
| requirements | `6aec9a25d`（close-out `d21a6ac72`） | `requirements-validator.txt`; `requirements.jsonl`; `flow-class-lookup.txt`; `verbatim-check.txt` |
| clarify | `bdbf8eaa7`（close-out `8bcc12cef`） | `clarify-gates.txt`; `clarify.jsonl` |
| plan | `03d67a9ad`（close-out `a5806a89d`） | `plan.md` / `research.md` / `data-model.md` / `quickstart.md` / `contracts/` ×5 / `feature-ref.md`; `plan-gates.txt`; `plan-measurements.txt`; `plan-audit.md` |
| tasks | `689994df9`（close-out `ad271b76b`） | `tasks.md`; `tasks-gates.txt`; `tasks.jsonl`; `coverage-baseline.txt`; `coverage-accounting.txt` |
| checklist | `55c995d4e`（close-out `2c0510a11`） | `checklists/requirements-quality-2026-12-10.md`; `checklist-evidence.txt`; `checklist.jsonl` |
| analyze | repairs `6dbaa2290` / `3bc59e034`（checkpoints `d987b1e6e`） | `test-evidence/analyze/`; `repair-a3-gates.txt`; `repair-r2-gates.txt` |
| implement (pkg1–pkg3) | `4a41b770f` / `9c9639b3f` / `6df2803f2` / `addba22d0` / `276ba7529` / `9515e096e` / `c397cdffa` / `07fbbd921` / `bebd99a0a` / `04dbd495b` | `red-first-2026-12-10.txt`; `green-run.txt`; `green-run.names.txt`; `guard-run-t0*.txt`; `us2-runs.txt` / `us3-runs.txt` / `us4-runs.txt`; `guard-boundary-audit.txt`; `t025-mirror-final.txt`; `t027-scope-audit.txt`; `t028-single-owner-count.txt`; `naming-check.txt`; `relative-criteria.txt`; `pkg2-closeout.txt` / `pkg3-closeout.txt`; `notes/`（pre-change-measurements、quickstart-run） |
| implement close-out (flip) | （本提交） | payload + reading identity rows + `Planned → Implemented` on both carriers |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=04dbd495b39e85f78fe9cdc33ec40cd138deca2a
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-10T07:26:43Z

closure_reading_command=python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/123-commission-fidelity --json-out .specify/specs/123-commission-fidelity/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/123-commission-fidelity/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Planned
closure_reading_working_tree=clean (git status --porcelain empty at the reading, before the payload write)

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first parent of the implement close-out commit. The reading was taken with a clean working tree, so the measured tree is byte-identical to that commit's tree, and no commit landed between the reading and the flip: the payload, these identity rows, the `HARD_GATE_END_SHA` row and the flip on both status carriers land in the single implement close-out commit (owner: `shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at implement close-out).

The payload's `claimed_status` is `Planned` (read from `.specify/features.md` at the reading) — the flip to `Implemented` lands in this close-out commit, so the execution-side `Planned` and the U4-side `Implemented` are the expected difference (driver U4 读数 (4): 身份匹配后两读数只在 `verdict` 上要求一致). `waived` is the empty set: the U4 re-run needs no `--waive`.

## Post-close-out containment reading

The authoritative post-close-out reading (the `HARD_GATE_END_SHA` rewrite to this close-out commit + `tests/contract/test_closure_hard_gate.py` over `base..end`) is owned by the driver's U4 and lands after this commit; it is recorded beside this index when it runs, never in `verification.md` (which cannot name its own commit).
