# Stage evidence index — Feature 122 (Super↔Sub Communication Channel)

`EVIDENCE_DIR` = `.specify/specs/122-super-sub-channel/test-evidence`

## Stage rows

| Stage | Commit | Evidence |
|-------|--------|----------|
| requirements | `d0a5cc745` → repairs `670e51165` / `863ad2a3c` / `cf4147b0b` | `requirements-validator.txt`; `requirements.jsonl`; `requirements-repair{1..4}-gates.txt`; `flow-class-lookup.txt` |
| clarify | `86ba8fb54`（checkpoint `76d69619a`） | Feature 122 binding (registry + detail); `clarify-gates.txt`; `clarify.jsonl` |
| plan | `5876a488e` → rereviews `e14962e04` / `4d6177909` | `plan.md` / `research.md` / `data-model.md` / `quickstart.md` / `contracts/` ×6 / `feature-ref.md`; `plan-*.{txt,json}` |
| tasks | `fd391a7e9` → repairs `ba8b400e2` / `221529246` / `2cbba42df` | `tasks.md`; `tasks-gates.txt` / `tasks-r2-gates.txt` / `tasks-repair-gates.txt`; `tasks.jsonl`; `coverage-baseline.txt` |
| checklist | `f53430d56`（checkpoint `012d393d0`） | `checklists/`; `checklist.jsonl` |
| analyze (4 轮) | `15beae857`（checkpoint 06） | `test-evidence/analyze/`; `repair-pt-r3-gates.txt` |
| implement | `1dfb4bcc8` … `5cf72e4ae`（pkg1–pkg6） | `red-*.txt` / `red-*.names.txt`; `t03x-*` / `t04x-*` / `t05x-*`; `pkg6-targeted-*`; `smoke-channel-probe*`; `closure-verdict.json`; `notes/`（改前读数、镜像基线、各读数笔记、quickstart 运行记录） |
| implement close-out (flip) | （本提交） | payload + reading identity rows + `Planned → Implemented` on both carriers |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=5cf72e4aee76efdbdb273c108e3f2102a9abaa98
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-09T13:56:24Z

closure_reading_command=python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/122-super-sub-channel --json-out .specify/specs/122-super-sub-channel/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/122-super-sub-channel/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Planned
closure_reading_working_tree=clean (git status --porcelain empty at the reading)

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first parent of the implement close-out commit. The reading was taken with a clean working tree, so the measured tree is byte-identical to that commit's tree, and no commit landed between the reading and the flip: the payload, these identity rows and the flip on both status carriers land in the single implement close-out commit (owner: `shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at implement close-out).

No earlier `block` conclusion exists for this line; the pre-reading dry runs were incomplete-by-construction (no SC rows yet) and wrote no payload. The only recorded reading is the one above (`verdict=accept`, `waived` 空集；复跑无需带 `--waive`).

## Post-close-out containment reading

The authoritative post-close-out reading (the `HARD_GATE_END_SHA` rewrite to this close-out commit + `tests/contract/test_closure_hard_gate.py` over `base..end`) is owned by the driver's U4 and lands after this commit; it is recorded beside this index when it runs, never in `verification.md` (which cannot name its own commit).
