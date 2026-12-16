# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `129-docs-evidence-gate` |
| **基准** | `ad7785b3d7415c0151057b8d2281424996248c27` (`ad7785b3d`) |
| **目标** | `55800a7c2248a2c710829ea0065e87e9069f266b` (`55800a7c2`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-16T09:52:43Z` |

## 变更概览

```
 .specify/features.md                               |     4 +-
 .specify/features/129-docs-evidence-gate.md        |    14 +-
 .specify/scripts/python/doc-consistency-check.py   |   307 +-
 .specify/shared/workflow/expression-gates.md       |    13 +-
 .../create-docs/references/engine-invocations.md   |    52 +-
 .specify/skills/create-docs/scripts/docs-utils.py  |   213 +-
 .../129-docs-evidence-gate/baseline-failed.txt     |   285 +
 .../129-docs-evidence-gate/coverage-baseline.txt   |     2 +-
 .../notes/pre-change-measurements.md               |    66 +
 .../129-docs-evidence-gate/notes/quickstart-run.md |    85 +
 .../notes/red-first-evidence.md                    |    15 +
 .specify/specs/129-docs-evidence-gate/tasks.md     |    70 +-
 .../test-evidence/cli-compat.txt                   |   102 +
 .../test-evidence/closure-verdict.json             |    38 +
 .../test-evidence/coverage-accounting.txt          |    40 +
 .../test-evidence/existing-guards.txt              |   569 +
 .../test-evidence/gate-then-commit.txt             |    97 +
 .../test-evidence/guard-collection.txt             |    55 +
 .../test-evidence/guard-suite.txt                  |    77 +
 .../implement-baseline-2026-12-16.txt              | 11403 +++++++++++++++++++
 .../test-evidence/implement.jsonl                  |     5 +
 .../test-evidence/mirror-dual-shape.txt            |    46 +
 .../test-evidence/mirror-parity.txt                |    71 +
 .../test-evidence/osot-check.txt                   |   154 +
 .../test-evidence/pkg2-stage-status.txt            |    45 +
 .../test-evidence/pkg2-targeted-failed-names.txt   |     0
 .../test-evidence/pkg3-stage-status.txt            |   268 +
 .../test-evidence/pkg3-targeted-failed-names.txt   |     9 +
 .../test-evidence/pkg4-gate1-failed-names.txt      |    18 +
 .../test-evidence/pkg4-gate1.txt                   |   556 +
 .../test-evidence/pkg4-targeted-failed-names.txt   |    18 +
 .../test-evidence/red-first-2026-12-16.txt         |   586 +
 .../test-evidence/scope-closure.txt                |   248 +
 .../test-evidence/smoke-2026-12-16.txt             |    21 +
 .../test-evidence/stage-evidence-index.md          |    26 +
 .../test-evidence/us1-inline-code.txt              |    64 +
 .../test-evidence/us2-untracked.txt                |    26 +
 .../test-evidence/us3-pointer-only.txt             |   119 +
 .../test-evidence/us4-validate-compat.txt          |   235 +
 .../test-evidence/verbatim-check-implement.txt     |    18 +
 .../specs/129-docs-evidence-gate/verification.md   |   144 +
 scripts/python/doc-consistency-check.py            |   307 +-
 shared/workflow/expression-gates.md                |    13 +-
 .../create-docs/references/engine-invocations.md   |    52 +-
 skills/external/create-docs/scripts/docs-utils.py  |   213 +-
 tests/contract/test_docs_evidence_gate.py          |  1471 +++
 46 files changed, 18101 insertions(+), 139 deletions(-)
```

---

## Review 意见


### 🟢 [SUGGESTION] scripts/python/doc-consistency-check.py (Line 559)

> evidence_baseline() spawns up to three git subprocesses per commit walked (rev-list + two git show calls) for each distinct path; a file with a long pointer-only commit chain scales linearly in process spawns per gate run. A single git log --raw/-p walk or per-(path,commit) blob memo would cut the cost; non-blocking (common case stops at the first content commit).

<sub>17:55:47</sub>


### 🟢 [SUGGESTION] tests/contract/test_docs_evidence_gate.py (Line 259)

> _assert_no_success_json() accepts any stdout that is not a JSON object carrying violations/entries, so arbitrary non-JSON text on stdout would pass the input-error assertion. Asserting empty/absent stdout on these exit-2 paths would tighten the C-25(d) input-error guard; non-blocking.

<sub>17:55:47</sub>


### 👍 [PRAISE] scripts/python/doc-consistency-check.py (Line 633)

> prose_view() masks closed inline-code spans with equal-length spaces preserving offsets, so the prose-view marker offset can drive field parsing on the original line (backticked source values stay intact) and unmatched runs stay literal — matches C-01/C-02 exactly.

<sub>17:55:47</sub>


### 👍 [PRAISE] skills/external/create-docs/scripts/docs-utils.py (Line 946)

> plan_baseline_update() implements deterministic first-seen identity grouping with retained-before-added ordering and verbatim note preservation; idempotence and note retention are pinned by test_c25d_update_baseline_lifecycle_note_and_idempotence.

<sub>17:55:47</sub>


### 👍 [PRAISE] tests/contract/test_docs_evidence_gate.py (Line 294)

> 39 deterministic no-network tests cover C-25(a)-(h) plus structure invariants over tmp_path + git init fixtures; the red-first run recorded 23 missing-subject failures (no import/regex/fixture errors) before any engine edit and all 39 pass after.

<sub>17:55:47</sub>


> **未提交范围（未评审）**: 4 个未提交路径未计入本次评审对象（.specify/specs/129-docs-evidence-gate/test-evidence/review-new-failures.txt, .specify/specs/129-docs-evidence-gate/test-evidence/review-smoke-run.txt, .specify/specs/129-docs-evidence-gate/test-evidence/review-targeted-failed-names.txt, .specify/specs/129-docs-evidence-gate/test-evidence/review-targeted.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=ad7785b3d7415c0151057b8d2281424996248c27
head=55800a7c2248a2c710829ea0065e87e9069f266b
base_source=explicit
renderer=text
changed_files=46
judged_files=34
skipped_files=12
gap_files=0
lines_added=4857
lines_deleted=138
file.01.path=.specify/features.md
file.01.verdict=reviewed
file.02.path=.specify/features/129-docs-evidence-gate.md
file.02.verdict=reviewed
file.03.path=.specify/scripts/python/doc-consistency-check.py
file.03.verdict=reviewed
file.04.path=.specify/shared/workflow/expression-gates.md
file.04.verdict=reviewed
file.05.path=.specify/skills/create-docs/references/engine-invocations.md
file.05.verdict=reviewed
file.06.path=.specify/skills/create-docs/scripts/docs-utils.py
file.06.verdict=reviewed
file.07.path=.specify/specs/129-docs-evidence-gate/baseline-failed.txt
file.07.verdict=skipped
file.07.reason=generated
file.08.path=.specify/specs/129-docs-evidence-gate/coverage-baseline.txt
file.08.verdict=skipped
file.08.reason=generated
file.09.path=.specify/specs/129-docs-evidence-gate/notes/pre-change-measurements.md
file.09.verdict=reviewed
file.10.path=.specify/specs/129-docs-evidence-gate/notes/quickstart-run.md
file.10.verdict=reviewed
file.11.path=.specify/specs/129-docs-evidence-gate/notes/red-first-evidence.md
file.11.verdict=reviewed
file.12.path=.specify/specs/129-docs-evidence-gate/tasks.md
file.12.verdict=reviewed
file.13.path=.specify/specs/129-docs-evidence-gate/test-evidence/cli-compat.txt
file.13.verdict=reviewed
file.14.path=.specify/specs/129-docs-evidence-gate/test-evidence/closure-verdict.json
file.14.verdict=reviewed
file.15.path=.specify/specs/129-docs-evidence-gate/test-evidence/coverage-accounting.txt
file.15.verdict=reviewed
file.16.path=.specify/specs/129-docs-evidence-gate/test-evidence/existing-guards.txt
file.16.verdict=reviewed
file.17.path=.specify/specs/129-docs-evidence-gate/test-evidence/gate-then-commit.txt
file.17.verdict=reviewed
file.18.path=.specify/specs/129-docs-evidence-gate/test-evidence/guard-collection.txt
file.18.verdict=skipped
file.18.reason=generated
file.19.path=.specify/specs/129-docs-evidence-gate/test-evidence/guard-suite.txt
file.19.verdict=reviewed
file.20.path=.specify/specs/129-docs-evidence-gate/test-evidence/implement-baseline-2026-12-16.txt
file.20.verdict=skipped
file.20.reason=generated
file.21.path=.specify/specs/129-docs-evidence-gate/test-evidence/implement.jsonl
file.21.verdict=reviewed
file.22.path=.specify/specs/129-docs-evidence-gate/test-evidence/mirror-dual-shape.txt
file.22.verdict=reviewed
file.23.path=.specify/specs/129-docs-evidence-gate/test-evidence/mirror-parity.txt
file.23.verdict=reviewed
file.24.path=.specify/specs/129-docs-evidence-gate/test-evidence/osot-check.txt
file.24.verdict=reviewed
file.25.path=.specify/specs/129-docs-evidence-gate/test-evidence/pkg2-stage-status.txt
file.25.verdict=skipped
file.25.reason=generated
file.26.path=.specify/specs/129-docs-evidence-gate/test-evidence/pkg2-targeted-failed-names.txt
file.26.verdict=skipped
file.26.reason=generated
file.27.path=.specify/specs/129-docs-evidence-gate/test-evidence/pkg3-stage-status.txt
file.27.verdict=skipped
file.27.reason=generated
file.28.path=.specify/specs/129-docs-evidence-gate/test-evidence/pkg3-targeted-failed-names.txt
file.28.verdict=skipped
file.28.reason=generated
file.29.path=.specify/specs/129-docs-evidence-gate/test-evidence/pkg4-gate1-failed-names.txt
file.29.verdict=skipped
file.29.reason=generated
file.30.path=.specify/specs/129-docs-evidence-gate/test-evidence/pkg4-gate1.txt
file.30.verdict=skipped
file.30.reason=generated
file.31.path=.specify/specs/129-docs-evidence-gate/test-evidence/pkg4-targeted-failed-names.txt
file.31.verdict=skipped
file.31.reason=generated
file.32.path=.specify/specs/129-docs-evidence-gate/test-evidence/red-first-2026-12-16.txt
file.32.verdict=skipped
file.32.reason=generated
file.33.path=.specify/specs/129-docs-evidence-gate/test-evidence/scope-closure.txt
file.33.verdict=reviewed
file.34.path=.specify/specs/129-docs-evidence-gate/test-evidence/smoke-2026-12-16.txt
file.34.verdict=reviewed
file.35.path=.specify/specs/129-docs-evidence-gate/test-evidence/stage-evidence-index.md
file.35.verdict=reviewed
file.36.path=.specify/specs/129-docs-evidence-gate/test-evidence/us1-inline-code.txt
file.36.verdict=reviewed
file.37.path=.specify/specs/129-docs-evidence-gate/test-evidence/us2-untracked.txt
file.37.verdict=reviewed
file.38.path=.specify/specs/129-docs-evidence-gate/test-evidence/us3-pointer-only.txt
file.38.verdict=reviewed
file.39.path=.specify/specs/129-docs-evidence-gate/test-evidence/us4-validate-compat.txt
file.39.verdict=reviewed
file.40.path=.specify/specs/129-docs-evidence-gate/test-evidence/verbatim-check-implement.txt
file.40.verdict=reviewed
file.41.path=.specify/specs/129-docs-evidence-gate/verification.md
file.41.verdict=reviewed
file.42.path=scripts/python/doc-consistency-check.py
file.42.verdict=reviewed
file.43.path=shared/workflow/expression-gates.md
file.43.verdict=reviewed
file.44.path=skills/external/create-docs/references/engine-invocations.md
file.44.verdict=reviewed
file.45.path=skills/external/create-docs/scripts/docs-utils.py
file.45.verdict=reviewed
file.46.path=tests/contract/test_docs_evidence_gate.py
file.46.verdict=reviewed
<!-- coverage-receipt:end -->
