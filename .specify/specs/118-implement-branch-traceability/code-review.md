# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `118-implement-branch-traceability` |
| **基准** | `3ebc4701fb3abbfc95e9df2dbd87f53308cb0823` (`3ebc4701f`) |
| **目标** | `d83829e5c4155a8a249b0e39d54a6fd5fe38712e` (`d83829e5c`) |
| **基准来源** | `feature-first-commit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-11-30T13:04:40Z` |

## 变更概览

```
 .../records/20261130T083456963873Z-3d7bed51.json   |    1 +
 .../records/20261130T084431128123Z-a7d8f793.json   |    1 +
 .../records/20261130T090727726803Z-7a41b1d0.json   |    1 +
 .../records/20261130T091929856421Z-bf244ea2.json   |    1 +
 .../records/20261130T092944968228Z-3cd3b7ff.json   |    1 +
 .../records/20261130T100117178289Z-9734ebed.json   |    1 +
 .../records/20261130T101243960603Z-3c7ea735.json   |    1 +
 .../records/20261130T102407492266Z-6438cd11.json   |    1 +
 .../records/20261130T105522308576Z-7055c700.json   |    1 +
 .specify/features.md                               |    5 +-
 .../features/114-driver-stability-hardening.md     |    1 +
 .../features/118-implement-branch-traceability.md  |   69 +
 .../20261130T083505Z-speckit-requirements.md       |   23 +
 .../feedback/20261130T084435Z-speckit-clarify.md   |   24 +
 .specify/feedback/20261130T090727Z-speckit-plan.md |   21 +
 .../feedback/20261130T091935Z-speckit-tasks.md     |   23 +
 .../feedback/20261130T092955Z-speckit-checklist.md |   23 +
 .../feedback/20261130T100124Z-speckit-analyze.md   |   23 +
 .../feedback/20261130T101252Z-speckit-analyze.md   |   23 +
 .../feedback/20261130T102411Z-speckit-analyze.md   |   23 +
 .../20261130T105529Z-skill-implement-feature.md    |   23 +
 .specify/glossary.md                               |    1 +
 .specify/register.md                               |    1 +
 ...T083543Z-r20261129T183000Z-118d-requirements.md |   43 +
 ...61130T084500Z-r20261130T083645Z-0a95-clarify.md |   62 +
 ...20261130T090732Z-r20261130T084800Z-118p-plan.md |   48 +
 .../20261130T092000Z-r20261130T0918Z-118t-tasks.md |   49 +
 ...61130T093006Z-r20261130T0929Z-118c-checklist.md |   48 +
 ...0261130T100210Z-r20261130T0939Z-118a-analyze.md |   39 +
 ...61130T105551Z-r20261130T1055Z-118i-implement.md |   43 +
 .specify/scripts/python/declared-branch-check.py   |  642 ++
 ...n-speckit-requirements-r20261127t081500z-112.md |   10 +-
 ...ation-speckit-analyze-r20261127t094343z-112a.md |   29 +-
 ...tion-speckit-plan-r20261128t014100z-113-plan.md |   10 +-
 ...on-speckit-tasks-r20261128t021357z-113-tasks.md |   10 +-
 ...n-speckit-analyze-r20261128t032902z-113-anal.md |   10 +-
 ...n-speckit-requirements-r20261129t183000z-118.md |  196 +
 ...ation-speckit-clarify-r20261130t083645z-0a95.md |  202 +
 ...mination-speckit-plan-r20261130t084800z-118p.md |  192 +
 ...rmination-speckit-tasks-r20261130t0918z-118t.md |  202 +
 ...ation-speckit-checklist-r20261130t0929z-118c.md |  207 +
 ...ination-speckit-analyze-r20261130t0939z-118a.md |  185 +
 ...n-speckit-analyze-r20261130t1003z-118a-repai.md |  184 +
 ...ination-speckit-analyze-r20261130t1016z-118a.md |  202 +
 ...n-skill-implement-feature-r20261130t1055z-11.md |  195 +
 .../skills/internal/implement-feature/SKILL.md     |   31 +
 .../baseline-failed.c-sorted.txt                   |  225 +
 .../baseline-failed.txt                            |  225 +
 .../checklists/requirements-quality-2026-11-30.md  |   91 +
 .../checklists/requirements.md                     |   48 +
 .../contracts/checker-interface.contract.md        |   75 +
 .../contracts/containment-guards.contract.md       |   73 +
 .../contracts/gate-reading.contract.md             |   53 +
 .../coverage-baseline.txt                          |  787 ++
 .../current-failed-run2.txt                        |  223 +
 .../current-failed.txt                             |  224 +
 .../data-model.md                                  |   60 +
 .../feature-ref.md                                 |   33 +
 .../notes/analyze-round1-repair.md                 |   36 +
 .../notes/pre-change-measurements.md               |   18 +
 .../notes/quickstart-run.md                        |   71 +
 .../notes/red-first-evidence.md                    |   56 +
 .../118-implement-branch-traceability/plan.md      |  207 +
 .../quickstart.md                                  |   63 +
 .../requirements.md                                |  170 +
 .../118-implement-branch-traceability/research.md  |  146 +
 .../t019-existing-batch-failed.c-sorted.txt        |    4 +
 .../t019-existing-batch-failed.txt                 |    4 +
 .../t022-focused-failed.txt                        |    4 +
 .../118-implement-branch-traceability/tasks.md     |  232 +
 .../test-evidence/analyze-repair-exec-quant.txt    |    1 +
 .../analyze-repair-feedback-record.txt             |    9 +
 .../test-evidence/analyze-repair-pre-analyze.txt   |    9 +
 .../analyze-repair-run-determination.txt           |    9 +
 .../test-evidence/analyze-repair-tensions.txt      |   13 +
 .../test-evidence/analyze-repair-validator.txt     |   16 +
 .../test-evidence/analyze-report.md                |  161 +
 .../test-evidence/analyze2-report.md               |  149 +
 .../test-evidence/baseline-suite-run.txt           | 7441 +++++++++++++++++++
 .../test-evidence/checklist-concurrency.txt        |   12 +
 .../test-evidence/checklist-exec-quant.txt         |    1 +
 .../test-evidence/checklist-feedback-record.txt    |    9 +
 .../test-evidence/checklist-pre-analyze.txt        |    5 +
 .../checklist-requirements-validator.txt           |   10 +
 .../test-evidence/checklist-run-determination.txt  |    8 +
 .../test-evidence/checklist-selfcheck.txt          |   16 +
 .../test-evidence/checklist-spec-readings.txt      |   46 +
 .../test-evidence/clarify-exec-quant.txt           |    1 +
 .../test-evidence/clarify-feedback-record.txt      |    9 +
 .../test-evidence/clarify-flow-class.txt           |    7 +
 .../clarify-pre-analyze-postcommit.txt             |    2 +
 .../test-evidence/clarify-pre-analyze.txt          |    2 +
 .../test-evidence/clarify-prerequisites.json       |    1 +
 .../test-evidence/clarify-run-determination.txt    |    8 +
 .../test-evidence/clarify-validator-postcommit.txt |   10 +
 .../test-evidence/clarify-validator.txt            |   10 +
 .../declared-branch-classifications.json           |  821 +++
 .../test-evidence/declared-branches.json           | 1558 ++++
 .../test-evidence/plan-baseline-pairs.txt          |   14 +
 .../test-evidence/plan-concurrency.txt             |    9 +
 .../test-evidence/plan-exec-quant.txt              |    1 +
 .../test-evidence/plan-feedback-record.txt         |    9 +
 .../test-evidence/plan-mirror-baseline.txt         |   15 +
 .../test-evidence/plan-objective-analysis.md       |   62 +
 .../test-evidence/plan-pre-analyze-postcommit.txt  |    2 +
 .../test-evidence/plan-pre-analyze-preaudit.txt    |    2 +
 .../test-evidence/plan-pre-analyze.txt             |    2 +
 .../test-evidence/plan-requirements-revalidate.txt |   10 +
 .../test-evidence/plan-run-determination.txt       |    9 +
 .../test-evidence/plan-tension-validator.txt       |   11 +
 .../test-evidence/plan-validator-postcommit.txt    |   10 +
 .../test-evidence/red-first-run.txt                |  275 +
 .../requirements-decomposition-postcommit.json     |    1 +
 .../test-evidence/requirements-decomposition.json  |    1 +
 .../test-evidence/requirements-exec-quant.txt      |    1 +
 .../test-evidence/requirements-feedback-record.txt |    9 +
 .../test-evidence/requirements-flow-class.txt      |    7 +
 .../requirements-pre-analyze-postcommit.json       |   16 +
 .../requirements-pre-analyze-postcommit.txt        |    2 +
 .../test-evidence/requirements-pre-analyze.txt     |    2 +
 .../requirements-run-determination.txt             |    9 +
 .../requirements-validator-postcommit.txt          |   10 +
 .../test-evidence/requirements-validator.txt       |   10 +
 .../test-evidence/t003-runner-help.txt             |   10 +
 .../test-evidence/t003-sync-mirrors-check.txt      |   15 +
 .../test-evidence/t020-quickstart-raw.txt          |   61 +
 .../test-evidence/t021-self-application-derive.txt |    5 +
 .../test-evidence/t022-closure-check-preflip.txt   |    8 +
 .../test-evidence/t022-closure-check.txt           |   17 +
 .../test-evidence/t022-final-comm-run1.txt         |    9 +
 .../test-evidence/t022-final-comm.txt              |   12 +
 .../test-evidence/t022-final-suite-run-2.txt       | 7363 +++++++++++++++++++
 .../test-evidence/t022-final-suite-run.txt         | 7401 +++++++++++++++++++
 .../test-evidence/t022-flaky-attribution.txt       |   26 +
 .../test-evidence/t022-focused-batch.txt           |  164 +
 .../test-evidence/t022-focused-comm.txt            |    8 +
 .../t022-full-tier-attribution-pre-edit.txt        |   38 +
 .../test-evidence/t022-full-tier-attribution.txt   |   26 +
 .../test-evidence/t022-full-tier-clean-rerun.txt   |   13 +
 .../test-evidence/t022-full-tier-run.txt           | 7532 ++++++++++++++++++++
 .../test-evidence/t022-gates-3-4-5.txt             |   19 +
 .../test-evidence/t022-mirror-check.txt            |   20 +
 .../test-evidence/t022-validators.txt              |   16 +
 .../test-evidence/tasks-concurrency.txt            |   12 +
 .../test-evidence/tasks-exec-quant.txt             |    1 +
 .../test-evidence/tasks-feedback-record.txt        |    9 +
 .../test-evidence/tasks-mirror-baseline.txt        |   14 +
 .../test-evidence/tasks-pre-analyze-postcommit.txt |    3 +
 .../test-evidence/tasks-pre-analyze.txt            |    3 +
 .../test-evidence/tasks-run-determination.txt      |    9 +
 .../test-evidence/tasks-runner-interface.txt       |    9 +
 .../test-evidence/tasks-validate.txt               |    2 +
 .../test-evidence/tasks-validator-postcommit.txt   |    2 +
 .../test-evidence/us1-t013-collect-direct.txt      |   33 +
 .../test-evidence/us1-t013-tests.txt               |    9 +
 .../test-evidence/us1-t014-comparable-diff.txt     |    5 +
 .../test-evidence/us1-t014-determinism-runs.txt    |   11 +
 .../test-evidence/us1-t014-inventory-a.json        |   34 +
 .../test-evidence/us1-t014-inventory-b.json        |   34 +
 .../test-evidence/us1-t014-tests.txt               |    9 +
 .../test-evidence/us1-t015-slot-captures.txt       |   13 +
 .../test-evidence/us1-t015-tests.txt               |    9 +
 .../test-evidence/us2-t016-tests.txt               |    9 +
 .../test-evidence/us2-t017-fixture-battery.txt     |   52 +
 .../test-evidence/us2-t017-tests.txt               |    9 +
 .../test-evidence/us3-t018-diff-name-only.txt      |   26 +
 .../us3-t018-edited-sources-diff-check.txt         |    2 +
 .../test-evidence/us3-t018-guard-tests.txt         |   25 +
 .../test-evidence/us3-t018-region-check.txt        |    5 +
 .../test-evidence/us3-t019-drill.txt               |   73 +
 .../test-evidence/us3-t019-existing-batch-comm.txt |   10 +
 .../test-evidence/us3-t019-existing-batch.txt      |  168 +
 .../workspace-clarify-postcommit.json              |  323 +
 .../test-evidence/workspace-clarify-postcommit.txt |    1 +
 .../workspace-plan-postcommit-check.json           |    1 +
 .../test-evidence/workspace-plan-postcommit.json   |  323 +
 .../workspace-requirements-postcommit.json         |  323 +
 .../workspace-requirements-postcommit.txt          |    2 +
 .../workspace-tasks-postcommit-check.json          |    1 +
 .../test-evidence/workspace-tasks-postcommit.json  |  323 +
 .../verification.md                                |  114 +
 .specify/templates/verification-log-template.md    |   15 +
 scripts/python/declared-branch-check.py            |  642 ++
 skills/internal/implement-feature/SKILL.md         |   31 +
 templates/verification-log-template.md             |   15 +
 tests/contract/test_declared_branch_check.py       |  577 ++
 .../contract/test_declared_branch_traceability.py  |  365 +
 .../anchored/src/demo.py                           |    9 +
 .../base/spec/contracts/demo.contract.md           |    5 +
 .../base/spec/data-model.md                        |    3 +
 .../base/spec/requirements.md                      |    4 +
 .../base/spec/test-evidence/.gitkeep               |    0
 .../base/spec/verification.md                      |    6 +
 .../declared-branch-traceability/base/src/demo.py  |    7 +
 .../declared-branch-traceability/base/src/rules.md |    5 +
 .../capture-dirty/spec/verification.md             |    6 +
 .../dangling-anchor/src/demo.py                    |    9 +
 .../deleted/_delete.txt                            |    1 +
 .../deleted/src/blob.bin                           |  Bin 0 -> 18 bytes
 .../deleted/src/notes.txt                          |    1 +
 .../excluded/src/demo.py                           |    8 +
 .../.specify/skills/internal/demo/SKILL.md         |    3 +
 .../mirror-pair/skills/internal/demo/SKILL.md      |    3 +
 .../declared-branch-traceability/moved/src/demo.py |    9 +
 .../text-conditional/src/rules.md                  |    9 +
 .../unanchored/src/demo.py                         |    9 +
 .../zero-branch/src/demo.py                        |    7 +
 207 files changed, 43580 insertions(+), 45 deletions(-)
```

---

## Review 意见


### 🟢 [SUGGESTION] scripts/python/declared-branch-check.py (Line 634)

> main() catches only InputError: an OSError raised while reading a changed path (e.g. read_bytes at line 292) escapes as a Python traceback whose process exit status 1 collides with C-111's 'reading red'. Wrap the action body so every cannot-derive cause maps to exit 2 and emits the not-evaluated reading.

<sub>21:04:46</sub>


### ⚪ [NITPICK] scripts/python/declared-branch-check.py (Line 467)

> DM-006 fixes declared_branch_inventory to a repo-relative path or 'none'; the ValueError fallback in _inventory_rel returns an absolute path when the feature dir sits outside the repo, a value the slot grammar does not admit. Fail closed (exit 2) or render the path repository-relative.

<sub>21:04:46</sub>


### 👍 [PRAISE] tests/contract/test_declared_branch_check.py (Line 447)

> The determinism case drives two real derive runs and compares the whole inventory except generated_at (C-110/SC-003), and every case exercises the real collect/derive subprocess surface rather than a regex of internals — executable evidence for the contract, not a mirror of the parser.

<sub>21:04:46</sub>


<!-- coverage-receipt:begin -->
receipt_version=1
base=3ebc4701fb3abbfc95e9df2dbd87f53308cb0823
head=d83829e5c4155a8a249b0e39d54a6fd5fe38712e
base_source=feature-first-commit
renderer=text
changed_files=207
judged_files=24
skipped_files=183
gap_files=0
lines_added=1734
lines_deleted=0
file.001.path=.specify/exec-quant/records/20261130T083456963873Z-3d7bed51.json
file.001.verdict=skipped
file.001.reason=generated
file.002.path=.specify/exec-quant/records/20261130T084431128123Z-a7d8f793.json
file.002.verdict=skipped
file.002.reason=generated
file.003.path=.specify/exec-quant/records/20261130T090727726803Z-7a41b1d0.json
file.003.verdict=skipped
file.003.reason=generated
file.004.path=.specify/exec-quant/records/20261130T091929856421Z-bf244ea2.json
file.004.verdict=skipped
file.004.reason=generated
file.005.path=.specify/exec-quant/records/20261130T092944968228Z-3cd3b7ff.json
file.005.verdict=skipped
file.005.reason=generated
file.006.path=.specify/exec-quant/records/20261130T100117178289Z-9734ebed.json
file.006.verdict=skipped
file.006.reason=generated
file.007.path=.specify/exec-quant/records/20261130T101243960603Z-3c7ea735.json
file.007.verdict=skipped
file.007.reason=generated
file.008.path=.specify/exec-quant/records/20261130T102407492266Z-6438cd11.json
file.008.verdict=skipped
file.008.reason=generated
file.009.path=.specify/exec-quant/records/20261130T105522308576Z-7055c700.json
file.009.verdict=skipped
file.009.reason=generated
file.010.path=.specify/features.md
file.010.verdict=skipped
file.010.reason=non-code-file
file.011.path=.specify/features/114-driver-stability-hardening.md
file.011.verdict=skipped
file.011.reason=non-code-file
file.012.path=.specify/features/118-implement-branch-traceability.md
file.012.verdict=skipped
file.012.reason=non-code-file
file.013.path=.specify/feedback/20261130T083505Z-speckit-requirements.md
file.013.verdict=skipped
file.013.reason=non-code-file
file.014.path=.specify/feedback/20261130T084435Z-speckit-clarify.md
file.014.verdict=skipped
file.014.reason=non-code-file
file.015.path=.specify/feedback/20261130T090727Z-speckit-plan.md
file.015.verdict=skipped
file.015.reason=non-code-file
file.016.path=.specify/feedback/20261130T091935Z-speckit-tasks.md
file.016.verdict=skipped
file.016.reason=non-code-file
file.017.path=.specify/feedback/20261130T092955Z-speckit-checklist.md
file.017.verdict=skipped
file.017.reason=non-code-file
file.018.path=.specify/feedback/20261130T100124Z-speckit-analyze.md
file.018.verdict=skipped
file.018.reason=non-code-file
file.019.path=.specify/feedback/20261130T101252Z-speckit-analyze.md
file.019.verdict=skipped
file.019.reason=non-code-file
file.020.path=.specify/feedback/20261130T102411Z-speckit-analyze.md
file.020.verdict=skipped
file.020.reason=non-code-file
file.021.path=.specify/feedback/20261130T105529Z-skill-implement-feature.md
file.021.verdict=skipped
file.021.reason=non-code-file
file.022.path=.specify/glossary.md
file.022.verdict=skipped
file.022.reason=non-code-file
file.023.path=.specify/register.md
file.023.verdict=skipped
file.023.reason=non-code-file
file.024.path=.specify/retention/closeout/20261130T083543Z-r20261129T183000Z-118d-requirements.md
file.024.verdict=skipped
file.024.reason=non-code-file
file.025.path=.specify/retention/closeout/20261130T084500Z-r20261130T083645Z-0a95-clarify.md
file.025.verdict=skipped
file.025.reason=non-code-file
file.026.path=.specify/retention/closeout/20261130T090732Z-r20261130T084800Z-118p-plan.md
file.026.verdict=skipped
file.026.reason=non-code-file
file.027.path=.specify/retention/closeout/20261130T092000Z-r20261130T0918Z-118t-tasks.md
file.027.verdict=skipped
file.027.reason=non-code-file
file.028.path=.specify/retention/closeout/20261130T093006Z-r20261130T0929Z-118c-checklist.md
file.028.verdict=skipped
file.028.reason=non-code-file
file.029.path=.specify/retention/closeout/20261130T100210Z-r20261130T0939Z-118a-analyze.md
file.029.verdict=skipped
file.029.reason=non-code-file
file.030.path=.specify/retention/closeout/20261130T105551Z-r20261130T1055Z-118i-implement.md
file.030.verdict=skipped
file.030.reason=non-code-file
file.031.path=.specify/scripts/python/declared-branch-check.py
file.031.verdict=skipped
file.031.reason=generated
file.032.path=.specify/session/20261127T082907Z-run-determination-speckit-requirements-r20261127t081500z-112.md
file.032.verdict=skipped
file.032.reason=non-code-file
file.033.path=.specify/session/20261127T094640Z-run-determination-speckit-analyze-r20261127t094343z-112a.md
file.033.verdict=skipped
file.033.reason=non-code-file
file.034.path=.specify/session/20261128T015944Z-run-determination-speckit-plan-r20261128t014100z-113-plan.md
file.034.verdict=skipped
file.034.reason=non-code-file
file.035.path=.specify/session/20261128T021416Z-run-determination-speckit-tasks-r20261128t021357z-113-tasks.md
file.035.verdict=skipped
file.035.reason=non-code-file
file.036.path=.specify/session/20261128T032902Z-run-determination-speckit-analyze-r20261128t032902z-113-anal.md
file.036.verdict=skipped
file.036.reason=non-code-file
file.037.path=.specify/session/20261130T083452Z-run-determination-speckit-requirements-r20261129t183000z-118.md
file.037.verdict=skipped
file.037.reason=non-code-file
file.038.path=.specify/session/20261130T084420Z-run-determination-speckit-clarify-r20261130t083645z-0a95.md
file.038.verdict=skipped
file.038.reason=non-code-file
file.039.path=.specify/session/20261130T090720Z-run-determination-speckit-plan-r20261130t084800z-118p.md
file.039.verdict=skipped
file.039.reason=non-code-file
file.040.path=.specify/session/20261130T091843Z-run-determination-speckit-tasks-r20261130t0918z-118t.md
file.040.verdict=skipped
file.040.reason=non-code-file
file.041.path=.specify/session/20261130T092942Z-run-determination-speckit-checklist-r20261130t0929z-118c.md
file.041.verdict=skipped
file.041.reason=non-code-file
file.042.path=.specify/session/20261130T100113Z-run-determination-speckit-analyze-r20261130t0939z-118a.md
file.042.verdict=skipped
file.042.reason=non-code-file
file.043.path=.specify/session/20261130T101240Z-run-determination-speckit-analyze-r20261130t1003z-118a-repai.md
file.043.verdict=skipped
file.043.reason=non-code-file
file.044.path=.specify/session/20261130T102402Z-run-determination-speckit-analyze-r20261130t1016z-118a.md
file.044.verdict=skipped
file.044.reason=non-code-file
file.045.path=.specify/session/20261130T105516Z-run-determination-skill-implement-feature-r20261130t1055z-11.md
file.045.verdict=skipped
file.045.reason=non-code-file
file.046.path=.specify/skills/internal/implement-feature/SKILL.md
file.046.verdict=skipped
file.046.reason=generated
file.047.path=.specify/specs/118-implement-branch-traceability/baseline-failed.c-sorted.txt
file.047.verdict=skipped
file.047.reason=non-code-file
file.048.path=.specify/specs/118-implement-branch-traceability/baseline-failed.txt
file.048.verdict=skipped
file.048.reason=non-code-file
file.049.path=.specify/specs/118-implement-branch-traceability/checklists/requirements-quality-2026-11-30.md
file.049.verdict=skipped
file.049.reason=non-code-file
file.050.path=.specify/specs/118-implement-branch-traceability/checklists/requirements.md
file.050.verdict=skipped
file.050.reason=non-code-file
file.051.path=.specify/specs/118-implement-branch-traceability/contracts/checker-interface.contract.md
file.051.verdict=skipped
file.051.reason=non-code-file
file.052.path=.specify/specs/118-implement-branch-traceability/contracts/containment-guards.contract.md
file.052.verdict=skipped
file.052.reason=non-code-file
file.053.path=.specify/specs/118-implement-branch-traceability/contracts/gate-reading.contract.md
file.053.verdict=skipped
file.053.reason=non-code-file
file.054.path=.specify/specs/118-implement-branch-traceability/coverage-baseline.txt
file.054.verdict=skipped
file.054.reason=non-code-file
file.055.path=.specify/specs/118-implement-branch-traceability/current-failed-run2.txt
file.055.verdict=skipped
file.055.reason=non-code-file
file.056.path=.specify/specs/118-implement-branch-traceability/current-failed.txt
file.056.verdict=skipped
file.056.reason=non-code-file
file.057.path=.specify/specs/118-implement-branch-traceability/data-model.md
file.057.verdict=skipped
file.057.reason=non-code-file
file.058.path=.specify/specs/118-implement-branch-traceability/feature-ref.md
file.058.verdict=skipped
file.058.reason=non-code-file
file.059.path=.specify/specs/118-implement-branch-traceability/notes/analyze-round1-repair.md
file.059.verdict=skipped
file.059.reason=non-code-file
file.060.path=.specify/specs/118-implement-branch-traceability/notes/pre-change-measurements.md
file.060.verdict=skipped
file.060.reason=non-code-file
file.061.path=.specify/specs/118-implement-branch-traceability/notes/quickstart-run.md
file.061.verdict=skipped
file.061.reason=non-code-file
file.062.path=.specify/specs/118-implement-branch-traceability/notes/red-first-evidence.md
file.062.verdict=skipped
file.062.reason=non-code-file
file.063.path=.specify/specs/118-implement-branch-traceability/plan.md
file.063.verdict=skipped
file.063.reason=non-code-file
file.064.path=.specify/specs/118-implement-branch-traceability/quickstart.md
file.064.verdict=skipped
file.064.reason=non-code-file
file.065.path=.specify/specs/118-implement-branch-traceability/requirements.md
file.065.verdict=skipped
file.065.reason=non-code-file
file.066.path=.specify/specs/118-implement-branch-traceability/research.md
file.066.verdict=skipped
file.066.reason=non-code-file
file.067.path=.specify/specs/118-implement-branch-traceability/t019-existing-batch-failed.c-sorted.txt
file.067.verdict=skipped
file.067.reason=non-code-file
file.068.path=.specify/specs/118-implement-branch-traceability/t019-existing-batch-failed.txt
file.068.verdict=skipped
file.068.reason=non-code-file
file.069.path=.specify/specs/118-implement-branch-traceability/t022-focused-failed.txt
file.069.verdict=skipped
file.069.reason=non-code-file
file.070.path=.specify/specs/118-implement-branch-traceability/tasks.md
file.070.verdict=skipped
file.070.reason=non-code-file
file.071.path=.specify/specs/118-implement-branch-traceability/test-evidence/analyze-repair-exec-quant.txt
file.071.verdict=skipped
file.071.reason=non-code-file
file.072.path=.specify/specs/118-implement-branch-traceability/test-evidence/analyze-repair-feedback-record.txt
file.072.verdict=skipped
file.072.reason=non-code-file
file.073.path=.specify/specs/118-implement-branch-traceability/test-evidence/analyze-repair-pre-analyze.txt
file.073.verdict=skipped
file.073.reason=non-code-file
file.074.path=.specify/specs/118-implement-branch-traceability/test-evidence/analyze-repair-run-determination.txt
file.074.verdict=skipped
file.074.reason=non-code-file
file.075.path=.specify/specs/118-implement-branch-traceability/test-evidence/analyze-repair-tensions.txt
file.075.verdict=skipped
file.075.reason=non-code-file
file.076.path=.specify/specs/118-implement-branch-traceability/test-evidence/analyze-repair-validator.txt
file.076.verdict=skipped
file.076.reason=non-code-file
file.077.path=.specify/specs/118-implement-branch-traceability/test-evidence/analyze-report.md
file.077.verdict=skipped
file.077.reason=non-code-file
file.078.path=.specify/specs/118-implement-branch-traceability/test-evidence/analyze2-report.md
file.078.verdict=skipped
file.078.reason=non-code-file
file.079.path=.specify/specs/118-implement-branch-traceability/test-evidence/baseline-suite-run.txt
file.079.verdict=skipped
file.079.reason=non-code-file
file.080.path=.specify/specs/118-implement-branch-traceability/test-evidence/checklist-concurrency.txt
file.080.verdict=skipped
file.080.reason=non-code-file
file.081.path=.specify/specs/118-implement-branch-traceability/test-evidence/checklist-exec-quant.txt
file.081.verdict=skipped
file.081.reason=non-code-file
file.082.path=.specify/specs/118-implement-branch-traceability/test-evidence/checklist-feedback-record.txt
file.082.verdict=skipped
file.082.reason=non-code-file
file.083.path=.specify/specs/118-implement-branch-traceability/test-evidence/checklist-pre-analyze.txt
file.083.verdict=skipped
file.083.reason=non-code-file
file.084.path=.specify/specs/118-implement-branch-traceability/test-evidence/checklist-requirements-validator.txt
file.084.verdict=skipped
file.084.reason=non-code-file
file.085.path=.specify/specs/118-implement-branch-traceability/test-evidence/checklist-run-determination.txt
file.085.verdict=skipped
file.085.reason=non-code-file
file.086.path=.specify/specs/118-implement-branch-traceability/test-evidence/checklist-selfcheck.txt
file.086.verdict=skipped
file.086.reason=non-code-file
file.087.path=.specify/specs/118-implement-branch-traceability/test-evidence/checklist-spec-readings.txt
file.087.verdict=skipped
file.087.reason=non-code-file
file.088.path=.specify/specs/118-implement-branch-traceability/test-evidence/clarify-exec-quant.txt
file.088.verdict=skipped
file.088.reason=non-code-file
file.089.path=.specify/specs/118-implement-branch-traceability/test-evidence/clarify-feedback-record.txt
file.089.verdict=skipped
file.089.reason=non-code-file
file.090.path=.specify/specs/118-implement-branch-traceability/test-evidence/clarify-flow-class.txt
file.090.verdict=skipped
file.090.reason=non-code-file
file.091.path=.specify/specs/118-implement-branch-traceability/test-evidence/clarify-pre-analyze-postcommit.txt
file.091.verdict=skipped
file.091.reason=non-code-file
file.092.path=.specify/specs/118-implement-branch-traceability/test-evidence/clarify-pre-analyze.txt
file.092.verdict=skipped
file.092.reason=non-code-file
file.093.path=.specify/specs/118-implement-branch-traceability/test-evidence/clarify-prerequisites.json
file.093.verdict=skipped
file.093.reason=non-code-file
file.094.path=.specify/specs/118-implement-branch-traceability/test-evidence/clarify-run-determination.txt
file.094.verdict=skipped
file.094.reason=non-code-file
file.095.path=.specify/specs/118-implement-branch-traceability/test-evidence/clarify-validator-postcommit.txt
file.095.verdict=skipped
file.095.reason=non-code-file
file.096.path=.specify/specs/118-implement-branch-traceability/test-evidence/clarify-validator.txt
file.096.verdict=skipped
file.096.reason=non-code-file
file.097.path=.specify/specs/118-implement-branch-traceability/test-evidence/declared-branch-classifications.json
file.097.verdict=skipped
file.097.reason=non-code-file
file.098.path=.specify/specs/118-implement-branch-traceability/test-evidence/declared-branches.json
file.098.verdict=skipped
file.098.reason=non-code-file
file.099.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-baseline-pairs.txt
file.099.verdict=skipped
file.099.reason=non-code-file
file.100.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-concurrency.txt
file.100.verdict=skipped
file.100.reason=non-code-file
file.101.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-exec-quant.txt
file.101.verdict=skipped
file.101.reason=non-code-file
file.102.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-feedback-record.txt
file.102.verdict=skipped
file.102.reason=non-code-file
file.103.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-mirror-baseline.txt
file.103.verdict=skipped
file.103.reason=non-code-file
file.104.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-objective-analysis.md
file.104.verdict=skipped
file.104.reason=non-code-file
file.105.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-pre-analyze-postcommit.txt
file.105.verdict=skipped
file.105.reason=non-code-file
file.106.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-pre-analyze-preaudit.txt
file.106.verdict=skipped
file.106.reason=non-code-file
file.107.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-pre-analyze.txt
file.107.verdict=skipped
file.107.reason=non-code-file
file.108.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-requirements-revalidate.txt
file.108.verdict=skipped
file.108.reason=non-code-file
file.109.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-run-determination.txt
file.109.verdict=skipped
file.109.reason=non-code-file
file.110.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-tension-validator.txt
file.110.verdict=skipped
file.110.reason=non-code-file
file.111.path=.specify/specs/118-implement-branch-traceability/test-evidence/plan-validator-postcommit.txt
file.111.verdict=skipped
file.111.reason=non-code-file
file.112.path=.specify/specs/118-implement-branch-traceability/test-evidence/red-first-run.txt
file.112.verdict=skipped
file.112.reason=non-code-file
file.113.path=.specify/specs/118-implement-branch-traceability/test-evidence/requirements-decomposition-postcommit.json
file.113.verdict=skipped
file.113.reason=non-code-file
file.114.path=.specify/specs/118-implement-branch-traceability/test-evidence/requirements-decomposition.json
file.114.verdict=skipped
file.114.reason=non-code-file
file.115.path=.specify/specs/118-implement-branch-traceability/test-evidence/requirements-exec-quant.txt
file.115.verdict=skipped
file.115.reason=non-code-file
file.116.path=.specify/specs/118-implement-branch-traceability/test-evidence/requirements-feedback-record.txt
file.116.verdict=skipped
file.116.reason=non-code-file
file.117.path=.specify/specs/118-implement-branch-traceability/test-evidence/requirements-flow-class.txt
file.117.verdict=skipped
file.117.reason=non-code-file
file.118.path=.specify/specs/118-implement-branch-traceability/test-evidence/requirements-pre-analyze-postcommit.json
file.118.verdict=skipped
file.118.reason=non-code-file
file.119.path=.specify/specs/118-implement-branch-traceability/test-evidence/requirements-pre-analyze-postcommit.txt
file.119.verdict=skipped
file.119.reason=non-code-file
file.120.path=.specify/specs/118-implement-branch-traceability/test-evidence/requirements-pre-analyze.txt
file.120.verdict=skipped
file.120.reason=non-code-file
file.121.path=.specify/specs/118-implement-branch-traceability/test-evidence/requirements-run-determination.txt
file.121.verdict=skipped
file.121.reason=non-code-file
file.122.path=.specify/specs/118-implement-branch-traceability/test-evidence/requirements-validator-postcommit.txt
file.122.verdict=skipped
file.122.reason=non-code-file
file.123.path=.specify/specs/118-implement-branch-traceability/test-evidence/requirements-validator.txt
file.123.verdict=skipped
file.123.reason=non-code-file
file.124.path=.specify/specs/118-implement-branch-traceability/test-evidence/t003-runner-help.txt
file.124.verdict=skipped
file.124.reason=non-code-file
file.125.path=.specify/specs/118-implement-branch-traceability/test-evidence/t003-sync-mirrors-check.txt
file.125.verdict=skipped
file.125.reason=non-code-file
file.126.path=.specify/specs/118-implement-branch-traceability/test-evidence/t020-quickstart-raw.txt
file.126.verdict=skipped
file.126.reason=non-code-file
file.127.path=.specify/specs/118-implement-branch-traceability/test-evidence/t021-self-application-derive.txt
file.127.verdict=skipped
file.127.reason=non-code-file
file.128.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-closure-check-preflip.txt
file.128.verdict=skipped
file.128.reason=non-code-file
file.129.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-closure-check.txt
file.129.verdict=skipped
file.129.reason=non-code-file
file.130.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-final-comm-run1.txt
file.130.verdict=skipped
file.130.reason=non-code-file
file.131.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-final-comm.txt
file.131.verdict=skipped
file.131.reason=non-code-file
file.132.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-final-suite-run-2.txt
file.132.verdict=skipped
file.132.reason=non-code-file
file.133.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-final-suite-run.txt
file.133.verdict=skipped
file.133.reason=non-code-file
file.134.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-flaky-attribution.txt
file.134.verdict=skipped
file.134.reason=non-code-file
file.135.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-focused-batch.txt
file.135.verdict=skipped
file.135.reason=non-code-file
file.136.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-focused-comm.txt
file.136.verdict=skipped
file.136.reason=non-code-file
file.137.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-full-tier-attribution-pre-edit.txt
file.137.verdict=skipped
file.137.reason=non-code-file
file.138.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-full-tier-attribution.txt
file.138.verdict=skipped
file.138.reason=non-code-file
file.139.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-full-tier-clean-rerun.txt
file.139.verdict=skipped
file.139.reason=non-code-file
file.140.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-full-tier-run.txt
file.140.verdict=skipped
file.140.reason=non-code-file
file.141.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-gates-3-4-5.txt
file.141.verdict=skipped
file.141.reason=non-code-file
file.142.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-mirror-check.txt
file.142.verdict=skipped
file.142.reason=non-code-file
file.143.path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-validators.txt
file.143.verdict=skipped
file.143.reason=non-code-file
file.144.path=.specify/specs/118-implement-branch-traceability/test-evidence/tasks-concurrency.txt
file.144.verdict=skipped
file.144.reason=non-code-file
file.145.path=.specify/specs/118-implement-branch-traceability/test-evidence/tasks-exec-quant.txt
file.145.verdict=skipped
file.145.reason=non-code-file
file.146.path=.specify/specs/118-implement-branch-traceability/test-evidence/tasks-feedback-record.txt
file.146.verdict=skipped
file.146.reason=non-code-file
file.147.path=.specify/specs/118-implement-branch-traceability/test-evidence/tasks-mirror-baseline.txt
file.147.verdict=skipped
file.147.reason=non-code-file
file.148.path=.specify/specs/118-implement-branch-traceability/test-evidence/tasks-pre-analyze-postcommit.txt
file.148.verdict=skipped
file.148.reason=non-code-file
file.149.path=.specify/specs/118-implement-branch-traceability/test-evidence/tasks-pre-analyze.txt
file.149.verdict=skipped
file.149.reason=non-code-file
file.150.path=.specify/specs/118-implement-branch-traceability/test-evidence/tasks-run-determination.txt
file.150.verdict=skipped
file.150.reason=non-code-file
file.151.path=.specify/specs/118-implement-branch-traceability/test-evidence/tasks-runner-interface.txt
file.151.verdict=skipped
file.151.reason=non-code-file
file.152.path=.specify/specs/118-implement-branch-traceability/test-evidence/tasks-validate.txt
file.152.verdict=skipped
file.152.reason=non-code-file
file.153.path=.specify/specs/118-implement-branch-traceability/test-evidence/tasks-validator-postcommit.txt
file.153.verdict=skipped
file.153.reason=non-code-file
file.154.path=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t013-collect-direct.txt
file.154.verdict=skipped
file.154.reason=non-code-file
file.155.path=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t013-tests.txt
file.155.verdict=skipped
file.155.reason=non-code-file
file.156.path=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t014-comparable-diff.txt
file.156.verdict=skipped
file.156.reason=non-code-file
file.157.path=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t014-determinism-runs.txt
file.157.verdict=skipped
file.157.reason=non-code-file
file.158.path=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t014-inventory-a.json
file.158.verdict=skipped
file.158.reason=non-code-file
file.159.path=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t014-inventory-b.json
file.159.verdict=skipped
file.159.reason=non-code-file
file.160.path=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t014-tests.txt
file.160.verdict=skipped
file.160.reason=non-code-file
file.161.path=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t015-slot-captures.txt
file.161.verdict=skipped
file.161.reason=non-code-file
file.162.path=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t015-tests.txt
file.162.verdict=skipped
file.162.reason=non-code-file
file.163.path=.specify/specs/118-implement-branch-traceability/test-evidence/us2-t016-tests.txt
file.163.verdict=skipped
file.163.reason=non-code-file
file.164.path=.specify/specs/118-implement-branch-traceability/test-evidence/us2-t017-fixture-battery.txt
file.164.verdict=skipped
file.164.reason=non-code-file
file.165.path=.specify/specs/118-implement-branch-traceability/test-evidence/us2-t017-tests.txt
file.165.verdict=skipped
file.165.reason=non-code-file
file.166.path=.specify/specs/118-implement-branch-traceability/test-evidence/us3-t018-diff-name-only.txt
file.166.verdict=skipped
file.166.reason=non-code-file
file.167.path=.specify/specs/118-implement-branch-traceability/test-evidence/us3-t018-edited-sources-diff-check.txt
file.167.verdict=skipped
file.167.reason=non-code-file
file.168.path=.specify/specs/118-implement-branch-traceability/test-evidence/us3-t018-guard-tests.txt
file.168.verdict=skipped
file.168.reason=non-code-file
file.169.path=.specify/specs/118-implement-branch-traceability/test-evidence/us3-t018-region-check.txt
file.169.verdict=skipped
file.169.reason=non-code-file
file.170.path=.specify/specs/118-implement-branch-traceability/test-evidence/us3-t019-drill.txt
file.170.verdict=skipped
file.170.reason=non-code-file
file.171.path=.specify/specs/118-implement-branch-traceability/test-evidence/us3-t019-existing-batch-comm.txt
file.171.verdict=skipped
file.171.reason=non-code-file
file.172.path=.specify/specs/118-implement-branch-traceability/test-evidence/us3-t019-existing-batch.txt
file.172.verdict=skipped
file.172.reason=non-code-file
file.173.path=.specify/specs/118-implement-branch-traceability/test-evidence/workspace-clarify-postcommit.json
file.173.verdict=skipped
file.173.reason=non-code-file
file.174.path=.specify/specs/118-implement-branch-traceability/test-evidence/workspace-clarify-postcommit.txt
file.174.verdict=skipped
file.174.reason=non-code-file
file.175.path=.specify/specs/118-implement-branch-traceability/test-evidence/workspace-plan-postcommit-check.json
file.175.verdict=skipped
file.175.reason=non-code-file
file.176.path=.specify/specs/118-implement-branch-traceability/test-evidence/workspace-plan-postcommit.json
file.176.verdict=skipped
file.176.reason=non-code-file
file.177.path=.specify/specs/118-implement-branch-traceability/test-evidence/workspace-requirements-postcommit.json
file.177.verdict=skipped
file.177.reason=non-code-file
file.178.path=.specify/specs/118-implement-branch-traceability/test-evidence/workspace-requirements-postcommit.txt
file.178.verdict=skipped
file.178.reason=non-code-file
file.179.path=.specify/specs/118-implement-branch-traceability/test-evidence/workspace-tasks-postcommit-check.json
file.179.verdict=skipped
file.179.reason=non-code-file
file.180.path=.specify/specs/118-implement-branch-traceability/test-evidence/workspace-tasks-postcommit.json
file.180.verdict=skipped
file.180.reason=non-code-file
file.181.path=.specify/specs/118-implement-branch-traceability/verification.md
file.181.verdict=skipped
file.181.reason=non-code-file
file.182.path=.specify/templates/verification-log-template.md
file.182.verdict=skipped
file.182.reason=generated
file.183.path=scripts/python/declared-branch-check.py
file.183.verdict=reviewed
file.184.path=skills/internal/implement-feature/SKILL.md
file.184.verdict=reviewed
file.185.path=templates/verification-log-template.md
file.185.verdict=reviewed
file.186.path=tests/contract/test_declared_branch_check.py
file.186.verdict=reviewed
file.187.path=tests/contract/test_declared_branch_traceability.py
file.187.verdict=reviewed
file.188.path=tests/fixtures/declared-branch-traceability/anchored/src/demo.py
file.188.verdict=reviewed
file.189.path=tests/fixtures/declared-branch-traceability/base/spec/contracts/demo.contract.md
file.189.verdict=reviewed
file.190.path=tests/fixtures/declared-branch-traceability/base/spec/data-model.md
file.190.verdict=reviewed
file.191.path=tests/fixtures/declared-branch-traceability/base/spec/requirements.md
file.191.verdict=reviewed
file.192.path=tests/fixtures/declared-branch-traceability/base/spec/test-evidence/.gitkeep
file.192.verdict=reviewed
file.193.path=tests/fixtures/declared-branch-traceability/base/spec/verification.md
file.193.verdict=reviewed
file.194.path=tests/fixtures/declared-branch-traceability/base/src/demo.py
file.194.verdict=reviewed
file.195.path=tests/fixtures/declared-branch-traceability/base/src/rules.md
file.195.verdict=reviewed
file.196.path=tests/fixtures/declared-branch-traceability/capture-dirty/spec/verification.md
file.196.verdict=reviewed
file.197.path=tests/fixtures/declared-branch-traceability/dangling-anchor/src/demo.py
file.197.verdict=reviewed
file.198.path=tests/fixtures/declared-branch-traceability/deleted/_delete.txt
file.198.verdict=reviewed
file.199.path=tests/fixtures/declared-branch-traceability/deleted/src/blob.bin
file.199.verdict=skipped
file.199.reason=binary
file.200.path=tests/fixtures/declared-branch-traceability/deleted/src/notes.txt
file.200.verdict=reviewed
file.201.path=tests/fixtures/declared-branch-traceability/excluded/src/demo.py
file.201.verdict=reviewed
file.202.path=tests/fixtures/declared-branch-traceability/mirror-pair/.specify/skills/internal/demo/SKILL.md
file.202.verdict=reviewed
file.203.path=tests/fixtures/declared-branch-traceability/mirror-pair/skills/internal/demo/SKILL.md
file.203.verdict=reviewed
file.204.path=tests/fixtures/declared-branch-traceability/moved/src/demo.py
file.204.verdict=reviewed
file.205.path=tests/fixtures/declared-branch-traceability/text-conditional/src/rules.md
file.205.verdict=reviewed
file.206.path=tests/fixtures/declared-branch-traceability/unanchored/src/demo.py
file.206.verdict=reviewed
file.207.path=tests/fixtures/declared-branch-traceability/zero-branch/src/demo.py
file.207.verdict=reviewed
<!-- coverage-receipt:end -->
