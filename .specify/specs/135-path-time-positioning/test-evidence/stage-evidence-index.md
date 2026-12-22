# Stage evidence index — 135-path-time-positioning

`EVIDENCE_DIR` = `.specify/specs/135-path-time-positioning/test-evidence`

## Stage rows

| Stage | Commit | Evidence |
|-------|--------|----------|
| requirements | `a2889d903`（U4 `b598bbfe5` / close-out `23761e9ef`） | `requirements.md`; `requirements-validator.txt`; `verbatim-check.txt`; `measurements-2026-12-22.txt`; `pre-analyze.txt`; `requirements.jsonl`; `candidate-binding.txt`; `checkpoints/01-requirements.md` |
| clarify | `076a2b786`（U4 `54083aa02` / close-out `26afddc96`） | `clarify-gates.txt`; `clarify.jsonl`; `clarify-taxonomy-scan.txt`; `clarify-binding-rescan.txt`; `checkpoints/02-clarify.md` |
| plan | `366986a26`（evidence `7c821b40d` / U4 `fac9960e4` / close-out `1e70322ec`） | `plan.md` / `research.md` / `data-model.md` / `contracts/` x4 / `quickstart.md` / `feature-ref.md`; `plan-gates.txt`; `plan-measurements.txt`; `plan-audit.md`; `plan.jsonl`; `eas-snapshot-366986a26.txt`; `checkpoints/03-plan.md` |
| tasks | `f5f5b9a7e`（U4 `9c55d1b94` / close-out `aaf7998d5`） | `tasks.md`; `tasks-gates.txt`; `tasks.jsonl`; `tasks-measurements.txt`; `tasks-baseline-mirrors.txt`; `coverage-baseline.txt`; `coverage-accounting.txt`; `plan-derived-coverage.txt`; `checkpoints/04-tasks.md` |
| checklist | `014956b5b`（U4 `2db73e55f` / close-out `1184a8e32`） | `checklists/requirements.md`; `checklists/requirements-quality-2026-12-22.md`; `checklist-gates.txt`; `checklist-validator-requirements-quality-2026-12-22.json`; `checklist-selfcheck.txt`; `checklist-spec-readings.txt`; `checklist.jsonl`; `checkpoints/05-checklist.md` |
| analyze (2 rounds + repair-r1) | `ffc1b5f42` / `0a553e14b` / `38aed4256`（U4 `ad0130a15`） | `analyze/`; `repair-r1.md`; `repair-r1-gates.txt`; `repair-r1-plan-edits.txt`; `repair-r1-sc010-allowed-delta.txt`; `analyze.jsonl`; `workspace-*.json`; `checkpoints/06-analyze.md` |
| implement pkg1 (T001–T011) | `606662886` / `f97bb1c80` / `2869b2135` | `notes/pre-change-measurements.md`; `notes/red-first-evidence.md`; `red-first-2026-12-22.txt`; `baseline-failed-implement.txt`; `e2-baseline-run.txt`; `coverage-accounting.txt`; `verbatim-check-tasks.txt`; `implement.jsonl` (seq 1); `pkg1-fix1.md` |
| implement pkg2 (T012–T022 / US1+US2) | `d8da57c9f` / `28286c497` / `4ab21941b` / `3a690eace` | `pkg2-t012-fact-registration.txt`; `pkg2-owner-doc-and-mirrors.txt`; `pkg2-fix1.md`; `pkg2-fix1.txt`; `us1-guards.txt`; `us1-existing-owners-untouched.txt`; `us2-guards.txt` |
| implement pkg3 (T021–T029 / US2) | `ffdd34a94` / `3e9723045` / `d167718f9` | `pkg3-engine-and-mirrors.txt`; `us2-pin-audit-compat.txt`; `script-interface-check.txt`; `us6-zero-second-mechanism.txt` (root-path disclosure: `test-evidence/pkg3-fix1.md` / `test-evidence/pkg3-fix1.txt` at repo root — outside SC-010 allowed-delta set, see `scope-closure.txt`; review-repair-r1: migrated to spec 子树 `.specify/specs/135-path-time-positioning/test-evidence/pkg3-fix1.md` / `pkg3-fix1.txt`, current reading in `scope-closure-r1.txt`) |
| implement pkg4 (T030–T041 / US3) | `2b378bb13` / `3093fd107` / `4e49781de` | `us3-guards.txt`; `us3-no-state.txt`; `script-interface-check.txt` |
| implement pkg5 (T042–T053 / US4+US5) | `7a3281b1e` / `d68a92e14` / `91c37634a` | `us4-guards.txt`; `us5-guards.txt`; `us5-owner-chapters.txt`; `us5-existing-owner-boundary.txt`; `us5-writing-discipline.txt`; `us5-pointer-grammar.txt` |
| implement pkg6 (T054–T062 / US6 wiring) | `827cda51c` / `1133ee930` / `5fcbd63f6` | `us6-framework-map.txt`; `us6-shared-workflow-wiring.txt`; `us6-command-copies.txt` |
| implement pkg7 (T063–T074 / US6 skills+agent face) | `aa8a9f1a7` / `35968433f` | `us6-skill-wiring.txt`; `us6-agent-face-reading.txt` |
| implement pkg8 (T075–T082 / US6 guards+repins+mutation) | `85c617be3` / `a66c086b3` / `5cf67cb92` | `us6-carrier-coverage.txt`; `us6-mirrors-distribution.txt`; `us6-existing-owners-compatible.txt`; `us6-pinned-repins.txt`; `us6-guards-all.txt`; `mutation-drill-owner.txt`; `mutation-drill-fact.txt` |
| implement pkg9 (T083–T086 / Polish) | `8613ebb3c` / `87c7df3c1` / `814a63fe8` / `f63d722db` | `us6-zero-second-mechanism.txt`; `notes/quickstart-run.md`; `quickstart-run-raw.txt`; `smoke-2026-12-22.txt`; `verification.md`; `pkg9-fix1.md` |
| implement pkg10 (T087–T090 / Polish+close-out readings) | `d0ce062ad`（candidate close-out tree C） | `docs-sync-eval.txt`; `glossary-proposal.txt`; `scope-closure.txt`; `gate1-run.txt`; `gate1-failed-names-current.txt`; `verification.md` (SC-001…SC-010, Completion Gate readings, Scope readings); `tasks.md` (90/90 `[x]`); `.specify/glossary.md` (+1 term row); two lifecycle carriers synced with Status `Planned` on C |
| implement close-out flip | candidate tree `d0ce062ad` → this close-out commit (B) | `closure-verdict.json` payload + reading identity rows below; two-carrier `Planned → Implemented` flip in the single implement close-out commit; `us7-lifecycle.txt` |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=d0ce062ad28876fc408cab2c203b33cabb6d8029
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-22T15:49:11Z

closure_reading_command=python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/135-path-time-positioning --repo . --json-out .specify/specs/135-path-time-positioning/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/135-path-time-positioning/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Planned
closure_reading_working_tree=clean (tracked tree clean at the reading: git diff --quiet rc 0, git diff --cached --quiet rc 0; git status --porcelain showed only `?? .specify/specs/135-path-time-positioning/journal.md`, observer-owned and never staged/committed/deleted; the payload write is the reading's only write after the clean check)

Payload summary: `final_path={"blocked": 0, "deferred": 0, "fail": 0, "partial": 0, "pass": 6, "total": 6, "unknown": 0}`;
`completion_conditions={"every_final_path_pass": true, "no_open_rows": true, "smoke_record_pass": true,
"status_row_per_criterion": true}`; `tasks={"closed": 90, "deferred": 0, "in_progress": 0, "open": 0}`;
`flow_class=execution`; `reasons=[]`; `waived=[]`.

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first
parent of the implement close-out commit. The reading was taken with a clean tracked working tree and
both carriers still `Planned`, so the measured tree is byte-identical to that commit's tree, and no
commit landed between the reading and the flip: the payload (`closure-verdict.json`), these identity
rows and the two-carrier `Planned → Implemented` flip land together in the single implement close-out
commit (owner: `shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at
implement close-out).
