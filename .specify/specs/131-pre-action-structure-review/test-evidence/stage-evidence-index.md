# Stage evidence index — Feature 131 (Pre-Action Structure Review（行动前结构审视）)

`EVIDENCE_DIR` = `.specify/specs/131-pre-action-structure-review/test-evidence`

## Stage rows

| Stage | Commit | Evidence |
|-------|--------|----------|
| requirements | `3ee961a17`（feature base） | `requirements.jsonl`; `requirements-validator.txt`; `verbatim-check.txt`; `flow-class-lookup.txt`; `flow-class-lookup-before.txt`; `measurements-2026-12-18.txt` |
| clarify | — | `clarify-gates.txt`; `clarify.jsonl`; `repair-r1.md`; `repair-r1-gates.txt` |
| plan | — | `plan.md` / `research.md` / `data-model.md` / `quickstart.md` / `contracts/` ×4 / `feature-ref.md`; `plan-gates.txt`; `plan-audit.md`; `research-measurements.txt` |
| tasks | `9240aa129` | `tasks.md`; `tasks-gates.txt`; `tasks.jsonl`; `tasks-premises.txt`; `tasks-pre-analyze.json`; `coverage-baseline.txt`; `coverage-accounting.txt` |
| checklist | — | `checklists/requirements.md`; `checklists/requirements-quality-2026-12-18.md`; `checklist-gates.txt`; `checklist.jsonl`; `checklist-selfcheck.txt`; `checklist-spec-readings.txt`; `checklist-validator-requirements-quality-2026-12-18.json` |
| analyze (3 waves) | `e2442ccd6`（checkpoint 06 `c2e22442c`） | `analyze/`; `analyze.jsonl`; `workspace-analyze.json` |
| implement pkg1 (T001–T011) | `b191f4ab8` / `2bb5dceb8` / `d45c159ca` | `e2-baseline-run.txt`; `pre-change-measurements.md`; `verbatim-check-implement.txt`; `foundational-collect-only.txt`; `red-first-2026-12-18.txt`; `red-first-evidence.md`; `baseline-failed.txt`; `implement.jsonl` (seq 1) |
| implement pkg2 (T012–T019) | `0251a29f5` / `18c8972a1` / `e8139ad23` / `047750500` | `us1-guard-run.txt`; `us2-guard-run.txt`; `pkg2-support-guard-run.txt`; `implement.jsonl` (seq 2–5) |
| implement pkg3 (T020–T024) | `b9dc523ff` / `251075af1` / `d52c7cee6` / `488204b70` | `us3-guard-run.txt`; `us4-guard-run.txt`; `us5-guard-run.txt`; `implement.jsonl` (seq 6–10) |
| implement pkg4 (T025–T038) | `6cf783112` / `5ea3541fe` / `e48992a7e` / `461427873` / `0d9a1284f` | `us6-mirror-write.txt`; `us6-boundary-guard-run.txt`; `us6-mieb-instructions.txt`; `mirror-parity-final.txt`; `us6-flip-mutation.txt`; `scope-closure.txt`; `quickstart-run.md`; `mirror-refresh-verify.txt`; `affected-suite-run.txt`; `affected-suite-failed.names.txt`; `coverage-accounting-implement.txt`; `smoke-2026-12-18.txt`; `verification.md`; `implement.jsonl` (seq 11) |
| implement close-out (flip) | candidate tree `0d9a1284f` → this close-out commit | `closure-verdict.json` payload + reading identity rows; two-carrier `Planned → Implemented` flip and `us6-lifecycle.txt` in the single implement close-out commit |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=0d9a1284f15aa3696e85044d0d99e03e19288f62
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-18T04:37:47Z

closure_reading_command=python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/131-pre-action-structure-review --repo . --json-out .specify/specs/131-pre-action-structure-review/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/131-pre-action-structure-review/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Planned
closure_reading_working_tree=clean (git status --porcelain empty at the reading, before the payload write)

Payload summary: `final_path={"blocked": 0, "deferred": 0, "fail": 0, "partial": 0, "pass": 7, "total": 7, "unknown": 0}`;
`completion_conditions={"every_final_path_pass": true, "no_open_rows": true, "smoke_record_pass": true,
"status_row_per_criterion": true}`; `tasks={"closed": 38, "deferred": 0, "in_progress": 0, "open": 0}`;
`flow_class=execution`; `reasons=[]`; `waived=[]`.

An earlier reading attempt on intermediate candidate tree `461427873` returned `block` with three
`runtime-dependency-not-owned` reasons (RS-001, RS-002, RS-003) because that tree omitted the
template-required `RS-NNN_joint_acceptance=` rows; the omission was repaired in candidate tree
`0d9a1284f` (verification.md carries `RS-001_joint_acceptance=pass` / `RS-002_joint_acceptance=pass` /
`RS-003_joint_acceptance=pass`) and the reading was re-run on the exact repaired tree. The superseded
`block` payload was removed and replaced; no commit landed between the accept reading and the flip.

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first
parent of the implement close-out commit. The reading was taken with a clean working tree and both carriers
still `Planned`, so the measured tree is byte-identical to that commit's tree, and no commit landed between
the reading and the flip: the payload (`closure-verdict.json`), these identity rows, the two-carrier
`Planned → Implemented` flip and `us6-lifecycle.txt` land together in the single implement close-out commit
(owner: `shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at implement
close-out).
