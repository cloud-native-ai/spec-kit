# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `133-loop-state-recovery` |
| **基准** | `b0e6ef62c67e61d775d1756afffbdf95fa690029` (`b0e6ef62c`) |
| **目标** | `5e479431764f6454a893906bb1143e9e79e21f02` (`5e4794317`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-18T05:57:56Z` |

## 变更概览

```
 .specify/features.md                               |     4 +-
 .../features/065-loop-interruption-recovery.md     |     6 +-
 .specify/skills/sdd-loop-driver/SKILL.md           |     7 +-
 .../sdd-loop-driver/references/stage-prompts.md    |     3 +
 .../sdd-loop-driver/references/state-awareness.md  |    87 +-
 .../skills/sdd-loop-driver/scripts/loop-state.py   |  2180 +++-
 .../133-loop-state-recovery/baseline-failed.txt    |   285 +
 .../133-loop-state-recovery/coverage-baseline.txt  |     2 +-
 .../notes/pre-change-measurements.md               |   118 +
 .../notes/quickstart-run.md                        |   137 +
 .../notes/red-first-evidence.md                    |   231 +
 .specify/specs/133-loop-state-recovery/tasks.md    |   108 +-
 .../test-evidence/baseline-diff.txt                |    54 +
 .../test-evidence/closure-verdict-rerun.json       |    38 +
 .../test-evidence/closure-verdict.json             |    38 +
 .../test-evidence/coverage-accounting.txt          |     8 +-
 .../test-evidence/e2-baseline-run.txt              | 12185 +++++++++++++++++++
 .../test-evidence/guard-suite.txt                  |    73 +
 .../test-evidence/implement-repair-r1.md           |    41 +
 .../test-evidence/implement-repair-r2.md           |    56 +
 .../test-evidence/implement-repair-r3.md           |    29 +
 .../test-evidence/implement.jsonl                  |    13 +
 .../test-evidence/mutation-drills.txt              |    97 +
 .../test-evidence/scope-closure.txt                |   338 +
 .../test-evidence/script-interface.txt             |    50 +
 .../test-evidence/self-test.txt                    |    75 +
 .../test-evidence/smoke-2026-12-18.txt             |    65 +
 .../test-evidence/stage-evidence-index.md          |    58 +
 .../test-evidence/us1-interruptions.txt            |    58 +
 .../test-evidence/us2-check-spine.txt              |    32 +
 .../test-evidence/us3-recover.txt                  |    31 +
 .../test-evidence/us4-locks.txt                    |    66 +
 .../test-evidence/us5-docs.txt                     |    73 +
 .../test-evidence/us6-065a-regression.txt          |    86 +
 .../test-evidence/us6-compat-guards.txt            |    62 +
 .../test-evidence/us6-compat.txt                   |    50 +
 .../test-evidence/us6-docs-mirror.txt              |    68 +
 .../test-evidence/verbatim-check-implement.txt     |    16 +
 .../specs/133-loop-state-recovery/verification.md  |   220 +
 docs/reference/skills/sdd-loop-driver.md           |     7 +-
 skills/external/sdd-loop-driver/SKILL.md           |     7 +-
 .../sdd-loop-driver/references/stage-prompts.md    |     3 +
 .../sdd-loop-driver/references/state-awareness.md  |    87 +-
 .../external/sdd-loop-driver/scripts/loop-state.py |  2180 +++-
 .../test_loop_state_check_spine_contract.py        |   424 +
 tests/contract/test_loop_state_contract.py         |    78 +-
 .../contract/test_loop_state_recovery_contract.py  |  1031 ++
 .../integration/test_loop_state_recovery_matrix.py |  1686 +++
 tests/unit/test_loop_state_engine.py               |     2 +
 tests/unit/test_loop_state_spine_recovery.py       |  1222 ++
 50 files changed, 23581 insertions(+), 294 deletions(-)
```

---

## Review 意见


### 🟢 [SUGGESTION] docs/reference/skills/sdd-loop-driver.md (Line 65)

> Section heading still reads "## 状态感知快照（065a-state-awareness）" although the section body now documents check-spine (065b) and recover (065c) alongside snapshot; a reader scanning headings cannot find the recovery program. Rename the heading to cover state awareness + validation + recovery (e.g. "## 状态感知、校验与恢复（loop-state）").

<sub>13:58:06</sub>


### 🟢 [SUGGESTION] tests/unit/test_loop_state_spine_recovery.py (Line 31)

> pytestmark = pytest.mark.unit uses a marker that is not registered in pyproject.toml (markers only lists contract/integration/serial/slow); every test in the new module emits PytestUnknownMarkWarning (192 warnings per run; 576 in the review targeted run). Register the marker or drop the line (the existing test_loop_state_engine.py carries no pytestmark).

<sub>13:58:06</sub>


### ⚪ [NITPICK] skills/external/sdd-loop-driver/scripts/loop-state.py (Line 4364)

> unique_handoff_path() builds and appends to a candidates list (candidates = [base] ... candidates.append(candidate)) that is never read; the loop already returns the first free path. Remove the dead local so the unique-suffix probe is obvious.

<sub>13:58:06</sub>


### 👍 [PRAISE] skills/external/sdd-loop-driver/scripts/loop-state.py (Line 768)

> parse_machine_segment_strict() is an independent strict parser kept apart from the lenient snapshot reader: a legacy fence-less spine is rejected by check-spine (machine-segment-missing) while snapshot still degrades to schema=legacy, and both directions are pinned (test_legacy_spine_without_fence_still_evaluates + test_legacy_spine_split_check_spine_rejects_snapshot_degrades).

<sub>13:58:06</sub>


### 👍 [PRAISE] skills/external/sdd-loop-driver/scripts/loop-state.py (Line 890)

> spine_update_text() rewrites only the fenced machine segment (fence-exterior prose preserved byte for byte, conflicting spine_last_verdict: DONE dropped when state becomes retrying/stalled) and writes via same-dir temp + fsync + os.replace; the byte-level prose diff and no-half-write tests (test_atomic_spine_write_prose_diff_and_no_half_write) pin the invariant.

<sub>13:58:06</sub>


### 👍 [PRAISE] skills/external/sdd-loop-driver/scripts/loop-state.py (Line 4592)

> The PKG2-F001 repair re-runs the resume known-attempt precondition after the --salvage reclassification and funnels spine_recovery_attempt through recovery_attempt_text() (always a decimal string); test_salvage_reclassification_rechecks_attempt_unknown asserts dry-run zero-write, applied retry (never a resume commit/pending), and a valid schema_version=1 envelope instead of the former TypeError crash.

<sub>13:58:06</sub>


### 👍 [PRAISE] skills/external/sdd-loop-driver/scripts/loop-state.py (Line 3937)

> Recovery lock protocol is explicit and auditable: O_CREAT|O_EXCL lock with pid/start/run_id/at/action/stage holder, bounded --lock-wait returning result=locked + detail.holder, --break-lock archives the old lock via os.replace (never unlink), release only own lock, and post-lock re-evaluation refuses action-changed with no side effects; pinned by the integration lock/action-changed/two-line tests and self-test.

<sub>13:58:06</sub>


> **未提交范围（未评审）**: 7 个未提交路径未计入本次评审对象（.specify/specs/133-loop-state-recovery/test-evidence/review-arc.json, .specify/specs/133-loop-state-recovery/test-evidence/review-mirrors.txt, .specify/specs/133-loop-state-recovery/test-evidence/review-new-failures.txt, .specify/specs/133-loop-state-recovery/test-evidence/review-selection.txt, .specify/specs/133-loop-state-recovery/test-evidence/review-smoke-run.txt, .specify/specs/133-loop-state-recovery/test-evidence/review-targeted-failed-names.txt, .specify/specs/133-loop-state-recovery/test-evidence/review-targeted.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=b0e6ef62c67e61d775d1756afffbdf95fa690029
head=5e479431764f6454a893906bb1143e9e79e21f02
base_source=explicit
renderer=text
changed_files=50
judged_files=47
skipped_files=3
gap_files=0
lines_added=11110
lines_deleted=293
file.01.path=.specify/features.md
file.01.verdict=reviewed
file.02.path=.specify/features/065-loop-interruption-recovery.md
file.02.verdict=reviewed
file.03.path=.specify/skills/sdd-loop-driver/SKILL.md
file.03.verdict=reviewed
file.04.path=.specify/skills/sdd-loop-driver/references/stage-prompts.md
file.04.verdict=reviewed
file.05.path=.specify/skills/sdd-loop-driver/references/state-awareness.md
file.05.verdict=reviewed
file.06.path=.specify/skills/sdd-loop-driver/scripts/loop-state.py
file.06.verdict=reviewed
file.07.path=.specify/specs/133-loop-state-recovery/baseline-failed.txt
file.07.verdict=skipped
file.07.reason=generated
file.08.path=.specify/specs/133-loop-state-recovery/coverage-baseline.txt
file.08.verdict=skipped
file.08.reason=generated
file.09.path=.specify/specs/133-loop-state-recovery/notes/pre-change-measurements.md
file.09.verdict=reviewed
file.10.path=.specify/specs/133-loop-state-recovery/notes/quickstart-run.md
file.10.verdict=reviewed
file.11.path=.specify/specs/133-loop-state-recovery/notes/red-first-evidence.md
file.11.verdict=reviewed
file.12.path=.specify/specs/133-loop-state-recovery/tasks.md
file.12.verdict=reviewed
file.13.path=.specify/specs/133-loop-state-recovery/test-evidence/baseline-diff.txt
file.13.verdict=reviewed
file.14.path=.specify/specs/133-loop-state-recovery/test-evidence/closure-verdict-rerun.json
file.14.verdict=reviewed
file.15.path=.specify/specs/133-loop-state-recovery/test-evidence/closure-verdict.json
file.15.verdict=reviewed
file.16.path=.specify/specs/133-loop-state-recovery/test-evidence/coverage-accounting.txt
file.16.verdict=reviewed
file.17.path=.specify/specs/133-loop-state-recovery/test-evidence/e2-baseline-run.txt
file.17.verdict=skipped
file.17.reason=generated
file.18.path=.specify/specs/133-loop-state-recovery/test-evidence/guard-suite.txt
file.18.verdict=reviewed
file.19.path=.specify/specs/133-loop-state-recovery/test-evidence/implement-repair-r1.md
file.19.verdict=reviewed
file.20.path=.specify/specs/133-loop-state-recovery/test-evidence/implement-repair-r2.md
file.20.verdict=reviewed
file.21.path=.specify/specs/133-loop-state-recovery/test-evidence/implement-repair-r3.md
file.21.verdict=reviewed
file.22.path=.specify/specs/133-loop-state-recovery/test-evidence/implement.jsonl
file.22.verdict=reviewed
file.23.path=.specify/specs/133-loop-state-recovery/test-evidence/mutation-drills.txt
file.23.verdict=reviewed
file.24.path=.specify/specs/133-loop-state-recovery/test-evidence/scope-closure.txt
file.24.verdict=reviewed
file.25.path=.specify/specs/133-loop-state-recovery/test-evidence/script-interface.txt
file.25.verdict=reviewed
file.26.path=.specify/specs/133-loop-state-recovery/test-evidence/self-test.txt
file.26.verdict=reviewed
file.27.path=.specify/specs/133-loop-state-recovery/test-evidence/smoke-2026-12-18.txt
file.27.verdict=reviewed
file.28.path=.specify/specs/133-loop-state-recovery/test-evidence/stage-evidence-index.md
file.28.verdict=reviewed
file.29.path=.specify/specs/133-loop-state-recovery/test-evidence/us1-interruptions.txt
file.29.verdict=reviewed
file.30.path=.specify/specs/133-loop-state-recovery/test-evidence/us2-check-spine.txt
file.30.verdict=reviewed
file.31.path=.specify/specs/133-loop-state-recovery/test-evidence/us3-recover.txt
file.31.verdict=reviewed
file.32.path=.specify/specs/133-loop-state-recovery/test-evidence/us4-locks.txt
file.32.verdict=reviewed
file.33.path=.specify/specs/133-loop-state-recovery/test-evidence/us5-docs.txt
file.33.verdict=reviewed
file.34.path=.specify/specs/133-loop-state-recovery/test-evidence/us6-065a-regression.txt
file.34.verdict=reviewed
file.35.path=.specify/specs/133-loop-state-recovery/test-evidence/us6-compat-guards.txt
file.35.verdict=reviewed
file.36.path=.specify/specs/133-loop-state-recovery/test-evidence/us6-compat.txt
file.36.verdict=reviewed
file.37.path=.specify/specs/133-loop-state-recovery/test-evidence/us6-docs-mirror.txt
file.37.verdict=reviewed
file.38.path=.specify/specs/133-loop-state-recovery/test-evidence/verbatim-check-implement.txt
file.38.verdict=reviewed
file.39.path=.specify/specs/133-loop-state-recovery/verification.md
file.39.verdict=reviewed
file.40.path=docs/reference/skills/sdd-loop-driver.md
file.40.verdict=reviewed
file.41.path=skills/external/sdd-loop-driver/SKILL.md
file.41.verdict=reviewed
file.42.path=skills/external/sdd-loop-driver/references/stage-prompts.md
file.42.verdict=reviewed
file.43.path=skills/external/sdd-loop-driver/references/state-awareness.md
file.43.verdict=reviewed
file.44.path=skills/external/sdd-loop-driver/scripts/loop-state.py
file.44.verdict=reviewed
file.45.path=tests/contract/test_loop_state_check_spine_contract.py
file.45.verdict=reviewed
file.46.path=tests/contract/test_loop_state_contract.py
file.46.verdict=reviewed
file.47.path=tests/contract/test_loop_state_recovery_contract.py
file.47.verdict=reviewed
file.48.path=tests/integration/test_loop_state_recovery_matrix.py
file.48.verdict=reviewed
file.49.path=tests/unit/test_loop_state_engine.py
file.49.verdict=reviewed
file.50.path=tests/unit/test_loop_state_spine_recovery.py
file.50.verdict=reviewed
<!-- coverage-receipt:end -->
