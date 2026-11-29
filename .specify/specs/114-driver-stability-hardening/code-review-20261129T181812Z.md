# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `114-driver-stability-hardening` |
| **基准** | `072d04b3dfdc51bc549dd0820fa6ad3fe9e8ab4b` (`072d04b3d`) |
| **目标** | `b69a5d4e24800ab245f7c1379847e37b98516c9a` (`b69a5d4e2`) |
| **基准来源** | `feature-first-commit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-11-29T18:06:58Z` |

## 变更概览

```
 .specify/features.md                               |   5 +-
 .../features/114-driver-stability-hardening.md     |  65 +++++++
 .../sdd-loop-driver/references/dispatch-recipes.md |   3 +
 .../sdd-loop-driver/references/stage-prompts.md    |   7 +-
 .../sdd-loop-driver/references/watch-model.md      |   2 +
 .../skills/sdd-loop-driver/scripts/stage-runner.sh |  22 ++-
 .../checklists/requirements.md                     |  45 +++++
 .../checklists/stability-2026-11-29.md             |  51 ++++++
 .../contracts/attribution-envelope.contract.md     |  23 +++
 .../driver-process-obligations.contract.md         |  53 ++++++
 .../114-driver-stability-hardening/data-model.md   |  22 +++
 .../114-driver-stability-hardening/feature-ref.md  |  27 +++
 .../specs/114-driver-stability-hardening/plan.md   | 111 ++++++++++++
 .../114-driver-stability-hardening/quickstart.md   |   8 +
 .../114-driver-stability-hardening/requirements.md | 196 +++++++++++++++++++++
 .../114-driver-stability-hardening/research.md     |  33 ++++
 .../specs/114-driver-stability-hardening/tasks.md  |  99 +++++++++++
 .../test-evidence/affected-failed-names.txt        |   9 +
 .../test-evidence/green-new-tests.txt              |   7 +
 .../test-evidence/pre-analyze-plan.json            |   2 +
 .../test-evidence/pre-change.md                    |  11 ++
 .../test-evidence/requirements-validator.txt       |  10 ++
 .../114-driver-stability-hardening/verification.md |  31 ++++
 .../sdd-loop-driver/references/dispatch-recipes.md |   3 +
 .../sdd-loop-driver/references/stage-prompts.md    |   7 +-
 .../sdd-loop-driver/references/watch-model.md      |   2 +
 .../sdd-loop-driver/scripts/stage-runner.sh        |  22 ++-
 tests/contract/test_attribution_envelope.py        | 119 +++++++++++++
 tests/contract/test_driver_stability_process.py    |  91 ++++++++++
 .../driver-stability/base-missing/.gitkeep         |   0
 .../driver-stability/merged-tree-red/.gitkeep      |   0
 .../driver-stability/runtime-backups/.gitkeep      |   0
 .../driver-stability/status-gate-missing/.gitkeep  |   0
 .../driver-stability/u1-ambiguous/.gitkeep         |   0
 34 files changed, 1068 insertions(+), 18 deletions(-)
```

---

## Review 意见


### 🟠 [IMPORTANT] tests/contract/test_attribution_envelope.py (Line 23)

> PEP 604 union in a runtime annotation without `from __future__ import annotations`: `def _run_stage(tmp_path: Path, run_id: str | None)` is evaluated at import time, so this module raises TypeError on Python 3.8/3.9 — the repository declares requires-python >=3.8 and ruff target-version py38, and 66 of the other 67 test files that use `str | None` carry the future import. Add `from __future__ import annotations` (one line) so the new contract suite collects on every supported interpreter.

<sub>02:07:43</sub>


### 🟢 [SUGGESTION] skills/external/sdd-loop-driver/scripts/stage-runner.sh (Line 236)

> The run id is appended verbatim into the space-separated four-piece envelope (`run_field=" run=$RUN_ID"`). A run id containing whitespace or a newline would inject extra `key=value` tokens that the watcher first-seen reader would misparse. Consider rejecting whitespace in --run-id / SPECIFY_RUN_ID (or stating the constraint in the usage header).

<sub>02:07:43</sub>


### 👍 [PRAISE] skills/external/sdd-loop-driver/scripts/stage-runner.sh (Line 233)

> Backward-compatible envelope shape done right: the optional field is appended after the existing keys, the no-id path is byte-identical to the old format, and the contract test asserts both directions against the real runner and the real watcher (own vs unattributed) rather than mocks — so the zero-verdict-change claim is measured, not asserted.

<sub>02:07:43</sub>


> **未提交范围（未评审）**: 4 个未提交路径未计入本次评审对象（.specify/specs/114-driver-stability-hardening/tasks.md, .specify/specs/114-driver-stability-hardening/test-evidence/introspection-coverage.md, .specify/specs/114-driver-stability-hardening/test-evidence/postmerge-baseline-names.txt, .specify/specs/114-driver-stability-hardening/test-evidence/review-smoke.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=072d04b3dfdc51bc549dd0820fa6ad3fe9e8ab4b
head=b69a5d4e24800ab245f7c1379847e37b98516c9a
base_source=feature-first-commit
renderer=text
changed_files=34
judged_files=6
skipped_files=28
gap_files=0
lines_added=236
lines_deleted=8
file.01.path=.specify/features.md
file.01.verdict=skipped
file.01.reason=non-code-file
file.02.path=.specify/features/114-driver-stability-hardening.md
file.02.verdict=skipped
file.02.reason=non-code-file
file.03.path=.specify/skills/sdd-loop-driver/references/dispatch-recipes.md
file.03.verdict=skipped
file.03.reason=generated
file.04.path=.specify/skills/sdd-loop-driver/references/stage-prompts.md
file.04.verdict=skipped
file.04.reason=generated
file.05.path=.specify/skills/sdd-loop-driver/references/watch-model.md
file.05.verdict=skipped
file.05.reason=generated
file.06.path=.specify/skills/sdd-loop-driver/scripts/stage-runner.sh
file.06.verdict=skipped
file.06.reason=generated
file.07.path=.specify/specs/114-driver-stability-hardening/checklists/requirements.md
file.07.verdict=skipped
file.07.reason=non-code-file
file.08.path=.specify/specs/114-driver-stability-hardening/checklists/stability-2026-11-29.md
file.08.verdict=skipped
file.08.reason=non-code-file
file.09.path=.specify/specs/114-driver-stability-hardening/contracts/attribution-envelope.contract.md
file.09.verdict=skipped
file.09.reason=non-code-file
file.10.path=.specify/specs/114-driver-stability-hardening/contracts/driver-process-obligations.contract.md
file.10.verdict=skipped
file.10.reason=non-code-file
file.11.path=.specify/specs/114-driver-stability-hardening/data-model.md
file.11.verdict=skipped
file.11.reason=non-code-file
file.12.path=.specify/specs/114-driver-stability-hardening/feature-ref.md
file.12.verdict=skipped
file.12.reason=non-code-file
file.13.path=.specify/specs/114-driver-stability-hardening/plan.md
file.13.verdict=skipped
file.13.reason=non-code-file
file.14.path=.specify/specs/114-driver-stability-hardening/quickstart.md
file.14.verdict=skipped
file.14.reason=non-code-file
file.15.path=.specify/specs/114-driver-stability-hardening/requirements.md
file.15.verdict=skipped
file.15.reason=non-code-file
file.16.path=.specify/specs/114-driver-stability-hardening/research.md
file.16.verdict=skipped
file.16.reason=non-code-file
file.17.path=.specify/specs/114-driver-stability-hardening/tasks.md
file.17.verdict=skipped
file.17.reason=non-code-file
file.18.path=.specify/specs/114-driver-stability-hardening/test-evidence/affected-failed-names.txt
file.18.verdict=skipped
file.18.reason=non-code-file
file.19.path=.specify/specs/114-driver-stability-hardening/test-evidence/green-new-tests.txt
file.19.verdict=skipped
file.19.reason=non-code-file
file.20.path=.specify/specs/114-driver-stability-hardening/test-evidence/pre-analyze-plan.json
file.20.verdict=skipped
file.20.reason=non-code-file
file.21.path=.specify/specs/114-driver-stability-hardening/test-evidence/pre-change.md
file.21.verdict=skipped
file.21.reason=non-code-file
file.22.path=.specify/specs/114-driver-stability-hardening/test-evidence/requirements-validator.txt
file.22.verdict=skipped
file.22.reason=non-code-file
file.23.path=.specify/specs/114-driver-stability-hardening/verification.md
file.23.verdict=skipped
file.23.reason=non-code-file
file.24.path=skills/external/sdd-loop-driver/references/dispatch-recipes.md
file.24.verdict=reviewed
file.25.path=skills/external/sdd-loop-driver/references/stage-prompts.md
file.25.verdict=reviewed
file.26.path=skills/external/sdd-loop-driver/references/watch-model.md
file.26.verdict=reviewed
file.27.path=skills/external/sdd-loop-driver/scripts/stage-runner.sh
file.27.verdict=reviewed
file.28.path=tests/contract/test_attribution_envelope.py
file.28.verdict=reviewed
file.29.path=tests/contract/test_driver_stability_process.py
file.29.verdict=reviewed
file.30.path=tests/fixtures/driver-stability/base-missing/.gitkeep
file.30.verdict=skipped
file.30.reason=non-code-file
file.31.path=tests/fixtures/driver-stability/merged-tree-red/.gitkeep
file.31.verdict=skipped
file.31.reason=non-code-file
file.32.path=tests/fixtures/driver-stability/runtime-backups/.gitkeep
file.32.verdict=skipped
file.32.reason=non-code-file
file.33.path=tests/fixtures/driver-stability/status-gate-missing/.gitkeep
file.33.verdict=skipped
file.33.reason=non-code-file
file.34.path=tests/fixtures/driver-stability/u1-ambiguous/.gitkeep
file.34.verdict=skipped
file.34.reason=non-code-file
<!-- coverage-receipt:end -->
