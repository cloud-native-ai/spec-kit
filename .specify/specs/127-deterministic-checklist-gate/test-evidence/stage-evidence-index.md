# Stage evidence index — Feature 127 (Deterministic Checklist Gate（确定性 checklist 校验门）)

`EVIDENCE_DIR` = `.specify/specs/127-deterministic-checklist-gate/test-evidence`

## Stage rows

| Stage | Commit | Evidence |
|-------|--------|----------|
| requirements | `4f3d4bfd0`（close-out `8c1ac6d1e`） | `requirements.jsonl`; `requirements-validator.txt`; `verbatim-check.txt`; `flow-class-lookup.txt`; `measurements-2026-12-16.txt`; `pre-analyze.txt` |
| clarify | `4748c5692`（close-out `b8779bb53`） | `clarify-gates.txt`; `clarify.jsonl`; `clarify-facts.txt` |
| plan | `9be935a54`（close-out `69eae44a4`） | `plan.md` / `research.md` / `data-model.md` / `quickstart.md` / `contracts/` x5 / `feature-ref.md`; `plan-gates.txt`; `research-measurements-2026-12-16.txt`; `plan-audit.md` |
| tasks | `d7de991cb`（close-out `74c81386d`） | `tasks.md`; `tasks-gates.txt`; `tasks.jsonl`; `tasks-premises-2026-12-16.txt`; `coverage-baseline.txt`; `coverage-accounting.txt` |
| checklist | `b29078b3e`（close-out `2a90dcac7`） | `checklists/requirements.md`; `checklists/requirements-quality-2026-12-16.md`; `checklist-gates.txt`; `checklist.jsonl`; `checklist-selfcheck.txt`; `checklist-spec-readings.txt` |
| analyze (8 轮) | repairs `c019f41e3` / `f6aeea58c` / `5db624b36` / `cc42c6ccf` / `6eb93f4bb` / `6a652f9fa` / `5bccc7b67`（checkpoint `a5627d6b7`） | `analyze/`（merged-report 与逐轮 findings）; `repair-r1..r7` records + gates; `analyze.jsonl` |
| implement pkg1 (T001–T006) | `035b75ce7` / `0d4fa28c3` / `1d1a89349` | `pre-change-measurements.md`; `coverage-accounting.txt`; `red-first-2026-12-16.txt`; `red-first-evidence.md`; `baseline-failed.txt`; `implement.jsonl` (seq 1–2) |
| implement pkg2 (T007–T021) | `57c01451d` / `033cffae4` / `a70128a49` | `engine-mirror-sync.txt`; `us2-guard-run.txt`; `us3-guard-run.txt`; `implement.jsonl` (seq 3) |
| implement pkg3 (T022–T036) | `339051804` / `9f5f25a9a` / `75a9b8a86` / `608bc6acc` / `6837ca598` | `us3-lint-interface.txt`; `template-reader-check.txt`; `us4-guard-run.txt`; `boundary-record.txt`; `compiled-fanout.txt`; `us5-guard-run.txt`; `us6-guard-run.txt`; `implement.jsonl` (seq 4) |
| implement pkg4 (T037–T047) | `57cd29b15` / `8977d0946` / `0b4b20ca3` | `us7-new-guards.txt`; `us7-repin.txt`; `init-distribution.txt`; `mirror-parity.txt`; `us7-related-suite.txt`; `scope-closure.txt`; `out-of-scope-preservation.txt`; `verbatim-check-tasks.txt`; `quickstart-run.md`; `smoke-2026-12-16.txt`; `verification.md`; `implement.jsonl` (seq 5) |
| implement close-out (flip) | candidate tree `840f4cc74`（T048 closure-row registration） → this close-out commit | `closure-verdict.json` payload + reading identity rows；two-carrier `Planned → Implemented` flip in the single implement close-out commit |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=840f4cc7407220f9f257cac1348e6a6c10c6f004
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-16T11:33:19Z

closure_reading_command=python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/127-deterministic-checklist-gate --repo . --json-out .specify/specs/127-deterministic-checklist-gate/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/127-deterministic-checklist-gate/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Planned
closure_reading_working_tree=clean (git status --porcelain empty at the reading, before the payload write)

Payload summary: `final_path={"blocked": 0, "deferred": 0, "fail": 0, "partial": 0, "pass": 4, "total": 4, "unknown": 0}`;
`completion_conditions={"every_final_path_pass": true, "no_open_rows": true, "smoke_record_pass": true,
"status_row_per_criterion": true}`; `tasks={"closed": 48, "deferred": 0, "in_progress": 0, "open": 0}`;
`flow_class=execution`; `reasons=[]`; `waived=[]`.

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first
parent of the implement close-out commit. The reading was taken with a clean working tree and both carriers
still `Planned`, so the measured tree is byte-identical to that commit's tree, and no commit landed between
the reading and the flip: the payload (`closure-verdict.json`), these identity rows and the two-carrier
`Planned → Implemented` flip land together in the single implement close-out commit (owner:
`shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at implement close-out).
