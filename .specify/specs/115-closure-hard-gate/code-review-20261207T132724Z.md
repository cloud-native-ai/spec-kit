# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `115-closure-hard-gate` |
| **基准** | `d916a57ecb8aa7faab7efd1b3acfd18da17c8fd3` (`d916a57ec`) |
| **目标** | `18ff1bb7819d9edd53ef93a2025847c654c65b1d` (`18ff1bb78`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-07T12:49:39Z` |

## 变更概览

```
 .claude/commands/speckit.implement.md              |    1 +
 .github/prompts/speckit.implement.prompt.md        |    1 +
 .opencode/command/speckit.implement.md             |    1 +
 .qoder/commands/speckit.implement.md               |    1 +
 .specify/features.md                               |    2 +-
 .specify/features/115-closure-hard-gate.md         |    3 +-
 .specify/shared/workflow/acceptance-hardening.md   |   34 +
 .../skills/internal/implement-feature/SKILL.md     |    2 +
 .../sdd-loop-driver/references/stage-prompts.md    |    2 +
 .../115-closure-hard-gate/coverage-baseline.txt    |    6 +-
 .../115-closure-hard-gate/notes/n02-disposition.md |   72 +
 .../notes/pre-change-measurements.md               |  163 +
 .../115-closure-hard-gate/notes/quickstart-run.md  |  118 +
 .../notes/red-first-evidence.md                    |  279 +
 .specify/specs/115-closure-hard-gate/tasks.md      |   48 +-
 .../test-evidence/closure-verdict.json             |   38 +
 .../test-evidence/fanout-guard-run.txt             |   41 +
 .../test-evidence/full-suite-baseline-names.txt    |  226 +
 .../test-evidence/full-suite-baseline-run.txt      | 7486 ++++++++++++++++++++
 .../test-evidence/guard-full-run.txt               |   77 +
 .../test-evidence/mirror-parity.txt                |   93 +
 .../test-evidence/red-leg-run.txt                  |  346 +
 .../test-evidence/scan-readings-t017.txt           |   29 +
 .../test-evidence/smoke-closure-verdict-block.json |   43 +
 .../test-evidence/smoke-closure-verdict.json       |   38 +
 .../test-evidence/stage-evidence-index.md          |   38 +
 .../test-evidence/suite-baseline-names.txt         |   16 +
 .../test-evidence/suite-baseline-run.txt           |  532 ++
 .../test-evidence/suite-comparison.txt             |   68 +
 .../test-evidence/suite-current-names.txt          |   16 +
 .../test-evidence/suite-current-run.txt            |  532 ++
 .../test-evidence/tasks-pre-analyze.txt            |   14 +
 .../test-evidence/tasks-validator.txt              |   13 +
 .../specs/115-closure-hard-gate/verification.md    |  123 +
 shared/workflow/acceptance-hardening.md            |   34 +
 .../sdd-loop-driver/references/stage-prompts.md    |    2 +
 skills/internal/implement-feature/SKILL.md         |    2 +
 templates/commands/implement.md                    |    1 +
 tests/contract/test_closure_hard_gate.py           | 1157 +++
 39 files changed, 11669 insertions(+), 29 deletions(-)
```

---

## Review 意见


### 🔴 [BLOCKING] tests/contract/test_closure_hard_gate.py (Line 861)

> The feature's own guard module is RED at the reviewed head 18ff1bb78. The close-out commit added the closure-reading identity rows (test-evidence/stage-evidence-index.md, added by 18ff1bb78) that activate the N-02 end-binding conjunct, while verification.md:18 still records the pre-close-out HARD_GATE_END_SHA=bfeac954b. Executed through scripts/bash/run-tests.sh: 1 failed / 15 passed, AssertionError: end^=a8f5ed435382d9d20d9479c4e0a096620d5b3db0 but CLOSURE_READING_COMMIT=3acc79123a6ef6e6a11a1f275986ea350ea489b0. The close-out commit does not touch verification.md, so the row could not have been updated there. The driver paragraph stage-prompts.md:94 element (6) requires rewriting that row to the verified close-out commit and re-running the guard before the next stage is dispatched; that rewrite commit does not exist. Fix: land the one-line END rewrite as its own commit and re-run the module.

<sub>20:52:30</sub>


### 🔴 [BLOCKING] templates/commands/implement.md (Line 62)

> The added pointer line sits OUTSIDE the wiring card that strip_wiring() removes (card = lines 28-35), so stripping no longer restores the frozen baseline bytes for stem implement: measured 45775bacc6e59bc0d0f10618d93649abc160870cd69f22c993bf848115e9df66 vs pinned 526a12c6bf69575917dd7fa3a3d19afac509aa99516bb3f91bdb675b645d8974. Two existing contract tests go red: test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[implement] and test_humanize_command_surface.py::test_wc13_stage_class_pin_remeasured. Neither name is in the implement-entry baseline (test-evidence/full-suite-baseline-names.txt, 226 names), so both are NEW failures introduced by this delta, and SC-003's six-module set structurally could not see them. Deleting line 62 restores the pin byte for byte, so attribution is exact. The sanctioned fix is the documented re-measure path (test_stage_class_wiring.py:93-168; precedents 081/091/093/113) applied after end, or moving the pointer inside the card.

<sub>20:52:30</sub>


### 🟠 [IMPORTANT] tests/contract/test_closure_hard_gate.py (Line 851)

> The N-02 conjunct infers its own applicability from the ABSENCE of the identity row: when CLOSURE_READING_COMMIT is missing it prints 'this is the pre-flight reading; the end-binding conjunct is not applied' and passes. That silent-pass branch is what certified the pre-flight tree green while the END row was already stale, and it is why the close-out could land the activating rows without the guard turning red until after the flip. The pre-flight mode should be an explicit declared input (an env var or a recorded row), not an inference from absence, so that a missing identity row in an authoritative run is a failure rather than a skip.

<sub>20:52:30</sub>


### 👍 [PRAISE] tests/contract/test_closure_hard_gate.py (Line 206)

> Every judgement in this module is a deterministic program that prints its hit paths and counts instead of returning a bare boolean (_report), and the module refuses to degrade to base..HEAD when a bound row is absent. That is the discipline the rest of the framework is still missing.

<sub>20:52:30</sub>


> **未提交范围（未评审）**: 1 个未提交路径未计入本次评审对象（.specify/specs/115-closure-hard-gate/test-evidence/review-tree-side-effect.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=d916a57ecb8aa7faab7efd1b3acfd18da17c8fd3
head=18ff1bb7819d9edd53ef93a2025847c654c65b1d
base_source=explicit
renderer=text
changed_files=39
judged_files=5
skipped_files=34
gap_files=0
lines_added=1196
lines_deleted=0
file.01.path=.claude/commands/speckit.implement.md
file.01.verdict=skipped
file.01.reason=generated
file.02.path=.github/prompts/speckit.implement.prompt.md
file.02.verdict=skipped
file.02.reason=generated
file.03.path=.opencode/command/speckit.implement.md
file.03.verdict=skipped
file.03.reason=generated
file.04.path=.qoder/commands/speckit.implement.md
file.04.verdict=skipped
file.04.reason=generated
file.05.path=.specify/features.md
file.05.verdict=skipped
file.05.reason=non-code-file
file.06.path=.specify/features/115-closure-hard-gate.md
file.06.verdict=skipped
file.06.reason=non-code-file
file.07.path=.specify/shared/workflow/acceptance-hardening.md
file.07.verdict=skipped
file.07.reason=generated
file.08.path=.specify/skills/internal/implement-feature/SKILL.md
file.08.verdict=skipped
file.08.reason=generated
file.09.path=.specify/skills/sdd-loop-driver/references/stage-prompts.md
file.09.verdict=skipped
file.09.reason=generated
file.10.path=.specify/specs/115-closure-hard-gate/coverage-baseline.txt
file.10.verdict=skipped
file.10.reason=generated
file.11.path=.specify/specs/115-closure-hard-gate/notes/n02-disposition.md
file.11.verdict=skipped
file.11.reason=non-code-file
file.12.path=.specify/specs/115-closure-hard-gate/notes/pre-change-measurements.md
file.12.verdict=skipped
file.12.reason=non-code-file
file.13.path=.specify/specs/115-closure-hard-gate/notes/quickstart-run.md
file.13.verdict=skipped
file.13.reason=non-code-file
file.14.path=.specify/specs/115-closure-hard-gate/notes/red-first-evidence.md
file.14.verdict=skipped
file.14.reason=non-code-file
file.15.path=.specify/specs/115-closure-hard-gate/tasks.md
file.15.verdict=skipped
file.15.reason=non-code-file
file.16.path=.specify/specs/115-closure-hard-gate/test-evidence/closure-verdict.json
file.16.verdict=skipped
file.16.reason=generated
file.17.path=.specify/specs/115-closure-hard-gate/test-evidence/fanout-guard-run.txt
file.17.verdict=skipped
file.17.reason=generated
file.18.path=.specify/specs/115-closure-hard-gate/test-evidence/full-suite-baseline-names.txt
file.18.verdict=skipped
file.18.reason=generated
file.19.path=.specify/specs/115-closure-hard-gate/test-evidence/full-suite-baseline-run.txt
file.19.verdict=skipped
file.19.reason=generated
file.20.path=.specify/specs/115-closure-hard-gate/test-evidence/guard-full-run.txt
file.20.verdict=skipped
file.20.reason=generated
file.21.path=.specify/specs/115-closure-hard-gate/test-evidence/mirror-parity.txt
file.21.verdict=skipped
file.21.reason=generated
file.22.path=.specify/specs/115-closure-hard-gate/test-evidence/red-leg-run.txt
file.22.verdict=skipped
file.22.reason=generated
file.23.path=.specify/specs/115-closure-hard-gate/test-evidence/scan-readings-t017.txt
file.23.verdict=skipped
file.23.reason=generated
file.24.path=.specify/specs/115-closure-hard-gate/test-evidence/smoke-closure-verdict-block.json
file.24.verdict=skipped
file.24.reason=generated
file.25.path=.specify/specs/115-closure-hard-gate/test-evidence/smoke-closure-verdict.json
file.25.verdict=skipped
file.25.reason=generated
file.26.path=.specify/specs/115-closure-hard-gate/test-evidence/stage-evidence-index.md
file.26.verdict=skipped
file.26.reason=generated
file.27.path=.specify/specs/115-closure-hard-gate/test-evidence/suite-baseline-names.txt
file.27.verdict=skipped
file.27.reason=generated
file.28.path=.specify/specs/115-closure-hard-gate/test-evidence/suite-baseline-run.txt
file.28.verdict=skipped
file.28.reason=generated
file.29.path=.specify/specs/115-closure-hard-gate/test-evidence/suite-comparison.txt
file.29.verdict=skipped
file.29.reason=generated
file.30.path=.specify/specs/115-closure-hard-gate/test-evidence/suite-current-names.txt
file.30.verdict=skipped
file.30.reason=generated
file.31.path=.specify/specs/115-closure-hard-gate/test-evidence/suite-current-run.txt
file.31.verdict=skipped
file.31.reason=generated
file.32.path=.specify/specs/115-closure-hard-gate/test-evidence/tasks-pre-analyze.txt
file.32.verdict=skipped
file.32.reason=generated
file.33.path=.specify/specs/115-closure-hard-gate/test-evidence/tasks-validator.txt
file.33.verdict=skipped
file.33.reason=generated
file.34.path=.specify/specs/115-closure-hard-gate/verification.md
file.34.verdict=skipped
file.34.reason=non-code-file
file.35.path=shared/workflow/acceptance-hardening.md
file.35.verdict=reviewed
file.36.path=skills/external/sdd-loop-driver/references/stage-prompts.md
file.36.verdict=reviewed
file.37.path=skills/internal/implement-feature/SKILL.md
file.37.verdict=reviewed
file.38.path=templates/commands/implement.md
file.38.verdict=reviewed
file.39.path=tests/contract/test_closure_hard_gate.py
file.39.verdict=reviewed
<!-- coverage-receipt:end -->
