# Stage evidence index — Feature 132 (Pinning Audit（钉住审计）)

`EVIDENCE_DIR` = `.specify/specs/132-pinning-audit/test-evidence`

## Closure-use reading (记录式硬门)

CLOSURE_READING_COMMIT=1342e2ba3669e87c4c3f8e4f644d098e081edede
CLOSURE_READING_TREE_STATE=candidate-close-out-tree
CLOSURE_READING_AT=2026-12-18T05:23:28Z

closure_reading_command=python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/132-pinning-audit --json-out .specify/specs/132-pinning-audit/test-evidence/closure-verdict.json
closure_reading_exit_code=0
closure_reading_verdict=accept
closure_reading_payload=.specify/specs/132-pinning-audit/test-evidence/closure-verdict.json
closure_reading_reasons=none
closure_reading_waived=none
closure_reading_claimed_status=Planned
closure_reading_working_tree=clean (git status --porcelain empty at the reading, before the payload write)

`CLOSURE_READING_COMMIT` is the tree that was measured — the candidate close-out tree, which is the first parent of the implement close-out commit. The reading was taken with a clean working tree, so the measured tree is byte-identical to that commit's tree, and no commit landed between the reading and the flip: the payload, these identity rows and the two-carrier status flip land in the single implement close-out commit (owner: `shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at implement close-out).

## Evidence index

| Stage | Primary evidence |
|-------|------------------|
| requirements | `test-evidence/flow-class-lookup.txt`, `requirements-validator.txt`, `pre-analyze.txt`, `verbatim-check.txt`, `measurements-2026-12-18.txt`, `requirements.jsonl` |
| clarify | `test-evidence/clarify-facts.txt`, `clarify-gates.txt`, `clarify.jsonl` |
| plan | `test-evidence/plan-measurements.txt`, `plan-gates.txt`, `plan-audit.md`, `plan.jsonl` |
| tasks | `test-evidence/tasks-gates.txt`, `tasks.jsonl`, `coverage-baseline.txt` |
| checklist | `test-evidence/checklist-gates.txt`, `checklist-validator-requirements-quality-2026-12-18.json`, `checklist-spec-readings.txt`, `checklist-selfcheck.txt`, `checklist.jsonl` |
| analyze | `test-evidence/analyze/`, `analyze.jsonl`, `checkpoints/06-analyze.md` |
| implement (pkg1–pkg5) | `notes/pre-change-measurements.md`; `baseline-failed.txt` + `test-evidence/e2-baseline-run.txt`; `test-evidence/red-first-2026-12-18.txt` + `notes/red-first-evidence.md`; `test-evidence/{us2-facts,us1-engine-verify,us3-owner,us4-mirrors,us4-wiring,us6-evidence-closure}.txt`; `test-evidence/{guard-suite,existing-guards,scope-closure,dependencies}.txt`; `notes/quickstart-run.md`; `test-evidence/smoke-2026-12-18.txt`; `test-evidence/completion-gate.txt`, `completion-gate-gate1.txt`, `completion-gate-gate5.txt`, `completion-gate-failed-names.txt`; `verification.md`; `test-evidence/implement.jsonl` (E3 rows seq 2–6, baseline seq 1) |
| close-out (this commit) | `test-evidence/closure-verdict.json`, `test-evidence/stage-evidence-index.md`; two-carrier status `Planned → Implemented` |
