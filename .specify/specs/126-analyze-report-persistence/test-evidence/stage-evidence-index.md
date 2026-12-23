# Stage evidence index — 126-analyze-report-persistence

`EVIDENCE_DIR` = `.specify/specs/126-analyze-report-persistence/test-evidence`

## Stage rows

| Stage | Commit / evidence | Evidence |
|-------|-------------------|----------|
| requirements | spec artifacts committed pre-implement | `requirements.md`; `requirements-validator.txt`; `verbatim-check.txt`; `measurements-2026-12-16.txt`; `requirements.jsonl`; `checkpoints/01-requirements.md` |
| clarify | spec artifacts committed pre-implement | `clarify-facts.txt`; `clarify-gates.txt`; `clarify.jsonl`; `checkpoints/02-clarify.md` |
| plan | plan commit `41e9763f9` | `plan.md` / `research.md` / `data-model.md` / 5 `contracts/` / `quickstart.md` / `feature-ref.md`; `research-measurements.txt`; `plan-gates.txt`; `plan-audit.md`; `plan.jsonl`; `checkpoints/03-plan.md` |
| tasks | spec artifacts committed pre-implement | `tasks.md`; `tasks-gates.txt`; `coverage-baseline.txt`; `coverage-accounting.txt`; `tasks.jsonl`; `checkpoints/04-tasks.md` |
| checklist | spec artifacts committed pre-implement | `checklists/requirements.md`; `checklists/requirements-quality-2026-12-16.md`; `checklist-gates.txt`; `checklist-selfcheck.txt`; `checklist-spec-readings.txt`; `checklist.jsonl`; `checkpoints/05-checklist.md` |
| analyze | spec artifacts committed pre-implement | `analyze/`; `repair-r1.md`; `repair-r2.md`; `analyze-gates.txt`; `analyze.jsonl`; `checkpoints/06-analyze.md` |
| implement pkg1 (T001–T011) | feature commits `330c23220`..`9b13a38a2` | `notes/pre-change-measurements.md`; `notes/red-first-evidence.md`; `red-first-2026-12-16.txt`; `red-run-pkg1.txt`; `us1-guard-run.txt`; `us2-guard-run.txt`; `pkg1-gates.txt`; `implement.jsonl` |
| implement pkg2 (T012–T023) | feature commits `920bc41b9`..`9172c3ea0` | `us3-guard-run.txt`; `us4-guard-run.txt`; `us5-guard-run.txt`; `mirror-parity.txt`; `distribution-check.txt`; `live-sync.txt`; `pkg2-gates.txt`; `pkg2-fix1-gates.txt`; `verify-implement-pkg*` |
| implement pkg3 (T024–T032 / US7 + Polish close-out) | candidate tree C `922f50a7390b0ef7c0ccdb7ba9fdc4c8829a93aa` | `boundary-check.txt`; `notes/quickstart-run.md`; `docs-compliance.txt`; `targeted-run.txt`; `targeted-failed.txt`; `verbatim-check-final.txt`; `scope-closure.txt`; `smoke-2026-12-16.txt`; `verification.md`; `tasks.md` (32/32 `[x]`); both lifecycle carriers `Planned` on candidate tree C |
| implement close-out flip | candidate tree `922f50a7390b0ef7c0ccdb7ba9fdc4c8829a93aa` → this close-out commit (B) | `closure-verdict.json` payload + reading identity rows below; two-carrier `Planned → Implemented` flip in the single implement close-out commit; `close-out-receipt.txt` |

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=922f50a7390b0ef7c0ccdb7ba9fdc4c8829a93aa
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-23T12:21:23Z

closure_reading_command=python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/126-analyze-report-persistence --repo . --json-out .specify/specs/126-analyze-report-persistence/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/126-analyze-report-persistence/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Planned
closure_reading_working_tree=clean (tracked tree clean at the reading: `git status --porcelain` empty at candidate tree C 922f50a73; both carriers `Planned`; the payload write is the reading's only write after the clean check)
payload_sha256=84015ccf95818c70607dd203b44f4e911eee1b73c5c2bb929d00d143f39b8e15

Payload summary: `final_path={"blocked": 0, "deferred": 0, "fail": 0, "partial": 0, "pass": 3, "total": 3, "unknown": 0}`;
`completion_conditions={"every_final_path_pass": true, "no_open_rows": true, "smoke_record_pass": true,
"status_row_per_criterion": true}`; `tasks={"closed": 32, "deferred": 0, "in_progress": 0, "open": 0}`;
`flow_class=execution`; `claimed_status=Planned`; `verdict=accept`; `reasons=[]`; `waived=[]`;
`smoke={"command": "bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_analyze_report_persistence.py",
"evidence_exists": true, "evidence_path": ".specify/specs/126-analyze-report-persistence/test-evidence/smoke-2026-12-16.txt",
"exit_code": "0", "present": true, "records": 1}`.

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, the first
parent of the implement close-out commit. The reading was taken on that exact tree with both carriers
still `Planned`, so the measured tree is byte-identical to that commit's tree, and no commit landed
between the reading and the flip: the payload (`closure-verdict.json`), these identity rows, the
close-out receipt and the two-carrier `Planned → Implemented` flip land together in the single
implement close-out commit (owner: `shared/workflow/acceptance-hardening.md` § Feature Status § The
record-based hard gate at implement close-out).

## Post-close-out containment reading (post-close-out B; stage-prompts § 阶段增补读数（115）(6))

POST_CLOSE_OUT_CLOSURE_READING_COMMIT=177f55edf5d3acf5eda2d0a9802ed9aca5e3dd25
POST_CLOSE_OUT_CLOSURE_READING_TREE_STATE=post-close-out
POST_CLOSE_OUT_CLOSURE_READING_AT=2026-12-23T12:37:42Z

In field shorthand, this post-close-out reading's identity is `CLOSURE_READING_COMMIT=B` (`177f55edf5d3acf5eda2d0a9802ed9aca5e3dd25`), `TREE_STATE=post-close-out`, `AT=2026-12-23T12:37:42Z`. The closure-use identity rows above are unchanged (`CLOSURE_READING_COMMIT=922f50a7390b0ef7c0ccdb7ba9fdc4c8829a93aa` == `git rev-parse B^`, expected difference is the candidate tree vs the close-out commit itself).

- `B^ == C` recheck: `git rev-parse 177f55edf^` = `922f50a7390b0ef7c0ccdb7ba9fdc4c8829a93aa` ✓
- `HARD_GATE_BASE_SHA=3152eaa216f281b881e5df14ca68180fac3e142c`; `HARD_GATE_END_SHA=177f55edf5d3acf5eda2d0a9802ed9aca5e3dd25` (rewritten C→B)
- containment reading (`git diff --name-only 3152eaa21..B` ∪ unignored worktree vs C-33 allowed-delta four-class union): `base..B` = 148 paths (EAS 35 + spec-126 family 88 + Wrap-up 23 + observer 2), post-B worktree additions all inside spec-126 family / Wrap-up record families, **violation 0**; B diff (`C..B`) = 6 paths (two carriers in EAS + four spec-126 evidence files). Full readings in `test-evidence/implement-integrate-gates.txt`.
- closure rerun on B: `test-evidence/closure-verdict-rerun.json` (rc 0, `verdict=accept`, `claimed_status=Implemented`, `final_path pass=3/3`, tasks 32 closed / 0 open).

| Stage | Evidence | Artifacts |
|-------|----------|-----------|
| implement integrate / U4 readings | close-out B `177f55edf5d3acf5eda2d0a9802ed9aca5e3dd25` (B^==C) | `implement-summary.md`; `closure-verdict-rerun.json`; `implement-integrate-gates.txt`; `checkpoint-07-implement-input.md`; `verification.md` (END→B); `implement.jsonl` (baseline transport copy + integrate/U4 stage-status row); Wrap-up records (Run Determination / Exec Quant / Feedback / retention closeout receipt) |

