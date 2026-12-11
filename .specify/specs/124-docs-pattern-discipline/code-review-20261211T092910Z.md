# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `124-docs-pattern-discipline` |
| **基准** | `2d84fbbc07990641d5aeab5673eb1cb84e4c7137` (`2d84fbbc0`) |
| **目标** | `f02be7fa594900d1f68aec7faa553221470b0c25` (`f02be7fa5`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-11T09:07:07Z` |

## 变更概览

```
 .claude/commands/speckit.docs.md                   |    5 +
 .github/prompts/speckit.docs.prompt.md             |    5 +
 .opencode/command/speckit.docs.md                  |    5 +
 .qoder/commands/speckit.docs.md                    |    5 +
 .specify/features.md                               |    4 +-
 .specify/features/124-docs-pattern-discipline.md   |    7 +-
 .specify/skills/create-docs/SKILL.md               |    6 +-
 .specify/skills/improve-docs/SKILL.md              |    3 +
 .../baseline-failed.txt                            |  243 +
 .../coverage-baseline.txt                          |    2 +-
 .../notes/quickstart-run.md                        |   52 +
 .../notes/red-first-evidence.md                    |   25 +
 .../specs/124-docs-pattern-discipline/tasks.md     |   68 +-
 .../test-evidence/baseline-run.txt                 | 9487 ++++++++++++++++++++
 .../test-evidence/closure-verdict.json             |   38 +
 .../test-evidence/coverage-accounting.txt          |   36 +-
 .../test-evidence/docs-pattern-baseline.md         |  188 +
 .../test-evidence/expression-compat.txt            |  234 +
 .../test-evidence/green-run.txt                    |   71 +
 .../test-evidence/guard-faces.txt                  |  110 +
 .../test-evidence/mirror-parity-final.txt          |   48 +
 .../test-evidence/pre-change-measurements.md       |  295 +
 .../test-evidence/red-first-2026-12-11.txt         |  139 +
 .../test-evidence/relative-criteria.txt            |   32 +
 .../test-evidence/sc-005-wiring.txt                |   62 +
 .../test-evidence/scope-audit.txt                  |  244 +
 .../test-evidence/single-owner-readings.txt        |  143 +
 .../test-evidence/stage-evidence-index.md          |   39 +
 .../test-evidence/two-hats.txt                     |   63 +
 .../test-evidence/us2-guard-run.txt                |   33 +
 .../test-evidence/us3-guard-run.txt                |   47 +
 .../test-evidence/us4-guard-run.txt                |   31 +
 .../test-evidence/verbatim-check-implement.txt     |   37 +
 .../124-docs-pattern-discipline/verification.md    |  426 +
 docs/concepts/documentation-model.md               |   66 +
 skills/external/create-docs/SKILL.md               |    6 +-
 skills/external/improve-docs/SKILL.md              |    3 +
 templates/commands/docs.md                         |    5 +
 tests/contract/test_docs_pattern_discipline.py     |  549 ++
 tests/contract/test_expression_compatibility.py    |    4 +-
 40 files changed, 12808 insertions(+), 58 deletions(-)
```

---

## Review 意见


### 🔴 [BLOCKING] templates/commands/docs.md (Line 62)

> 新增 ### 指针子节改变了 templates/commands/docs.md 的字节，而 tests/contract/test_stage_class_wiring.py:230-233 的 UNCHANGED_SHA256["docs"] 钉的是基线树字节 33a07d30…；当前 sha256 = 35d5c61d…。该守卫在冻结基线中为绿（基线树文件字节与钉值逐字节一致，已复核），本 delta 使其转红：review 定向集（targeted-set-v1，stage_base=f02be7fa5，359 文件）失败名相对 243 名基线 comm -13 出现 test_clarify_is_inside_and_the_other_entry_points_are_untouched。所需再钉（或把该测试纳入允许差异集 ⑩ 后的重钉）不在 delta 内——合入会留下新红。

<sub>17:07:14</sub>


### 🔴 [BLOCKING] skills/external/improve-docs/SKILL.md (Line 93)

> step-5 声明检查引入 doc-consistency-check.py token，越出 tests/contract/test_expression_gate_wiring.py 的 W1…W4 封闭接线面（ENGINE_TOKENS 见 :63-67；仅 create-docs/humanize 被豁免，:356-375）。该测试在冻结基线中为绿，本 delta 使其转红（review 定向集 comm -13：test_a6_wiring_set_is_closed）。修复需扩充封闭接线集（该测试文件不在允许差异集 ①–⑩），或改用不点名引擎的接线形态。

<sub>17:07:14</sub>


### 🔴 [BLOCKING] .specify/skills/create-docs/SKILL.md (Line 69)

> 镜像对 .specify/skills/{create-docs,improve-docs}/SKILL.md 的改动无法被 tests/contract/test_channel_engineering.py::test_two_hats_framework_source 识别：122 的 plan map 不含这对，回退分支把 .specify/skills/<x>/SKILL.md 映射到不存在的 skills/<x>/SKILL.md（真正的源是 skills/external/<x>/SKILL.md，:770-801）。镜像对自 122 基线至本线 implement 入口零改动（git log 复核为空），本线 T019（5bb26817c）扇出后该测试转红（review 定向集 comm -13：test_two_hats_framework_source）。

<sub>17:07:14</sub>


### 🟠 [IMPORTANT] tests/contract/test_docs_pattern_discipline.py (Line 215)

> 「路径形 token」谓词无契约侧封闭定义（analyze r2-a1-F002 的遗留 MEDIUM）：_path_shaped 把任何含 / 的反引号 token 计为路径形，而 FR-005(b) 明文允许自由说明携带命令名——bash scripts/bash/run-tests.sh 这类兼具命令名与路径形的 token 会被判为第二个路径形 token 而误红。处置：守卫的谓词是现行契约文本的一种可采纳操作化；闭合歧义需修订 C-05.1/FR-005(b) 的谓词定义（不在本 delta 内），在修订前该风险披露于 review.md。

<sub>17:07:18</sub>


### 🟢 [SUGGESTION] tests/contract/test_docs_pattern_discipline.py (Line 538)

> test_r1_subject_set_excludes_owner_documents_and_records 只对常量 R1_SUBJECT_DOCS 断言其位于 docs/ 且不在 shared/、.specify/、tests/ 前缀下；没有扫描或排除行为可供检验，断言对常量之外默认为真。建议改名为常量守卫（或在 face-4 扫描入口真正剔除 B1…B3 路径后再断言）。

<sub>17:07:18</sub>


### 👍 [PRAISE] tests/contract/test_docs_pattern_discipline.py (Line 433)

> face-4 的反例灵敏度成立：缺指针近拷贝红 / 相邻 Source 行转绿 / 两路径 token、目录目标、不可解析路径各自红 / 围栏内同形行不计；近拷贝判定复用既有 duplicate 面常量与归一化函数，围栏外 Source 行扫描拒绝空转（R1 节缺失即红）。与 red-first 记录互证：红跑 4 个失败名全部为结构缺失，不是导入/正则/夹具错误。

<sub>17:07:18</sub>


### 👍 [PRAISE] tests/contract/test_docs_pattern_discipline.py (Line 346)

> 五面守卫经 tests/script_api.py::run_engine_in_process 复用既有 docs-utils validate 与 doc-consistency-check reader 面，未复制第二套链接/声明判据；全部夹具写 tmp_path，仓库树零写；断言均为结构/集合判定（名称级差、恰四条边界、恰一行 Source 路径 token），可复算。

<sub>17:07:18</sub>


<!-- coverage-receipt:begin -->
receipt_version=1
base=2d84fbbc07990641d5aeab5673eb1cb84e4c7137
head=f02be7fa594900d1f68aec7faa553221470b0c25
base_source=explicit
renderer=text
changed_files=40
judged_files=25
skipped_files=15
gap_files=0
lines_added=2370
lines_deleted=43
file.01.path=.claude/commands/speckit.docs.md
file.01.verdict=skipped
file.01.reason=generated
file.02.path=.github/prompts/speckit.docs.prompt.md
file.02.verdict=skipped
file.02.reason=generated
file.03.path=.opencode/command/speckit.docs.md
file.03.verdict=skipped
file.03.reason=generated
file.04.path=.qoder/commands/speckit.docs.md
file.04.verdict=skipped
file.04.reason=generated
file.05.path=.specify/features.md
file.05.verdict=reviewed
file.06.path=.specify/features/124-docs-pattern-discipline.md
file.06.verdict=reviewed
file.07.path=.specify/skills/create-docs/SKILL.md
file.07.verdict=reviewed
file.08.path=.specify/skills/improve-docs/SKILL.md
file.08.verdict=reviewed
file.09.path=.specify/specs/124-docs-pattern-discipline/baseline-failed.txt
file.09.verdict=skipped
file.09.reason=generated
file.10.path=.specify/specs/124-docs-pattern-discipline/coverage-baseline.txt
file.10.verdict=skipped
file.10.reason=generated
file.11.path=.specify/specs/124-docs-pattern-discipline/notes/quickstart-run.md
file.11.verdict=reviewed
file.12.path=.specify/specs/124-docs-pattern-discipline/notes/red-first-evidence.md
file.12.verdict=reviewed
file.13.path=.specify/specs/124-docs-pattern-discipline/tasks.md
file.13.verdict=reviewed
file.14.path=.specify/specs/124-docs-pattern-discipline/test-evidence/baseline-run.txt
file.14.verdict=skipped
file.14.reason=generated
file.15.path=.specify/specs/124-docs-pattern-discipline/test-evidence/closure-verdict.json
file.15.verdict=reviewed
file.16.path=.specify/specs/124-docs-pattern-discipline/test-evidence/coverage-accounting.txt
file.16.verdict=skipped
file.16.reason=generated
file.17.path=.specify/specs/124-docs-pattern-discipline/test-evidence/docs-pattern-baseline.md
file.17.verdict=reviewed
file.18.path=.specify/specs/124-docs-pattern-discipline/test-evidence/expression-compat.txt
file.18.verdict=skipped
file.18.reason=generated
file.19.path=.specify/specs/124-docs-pattern-discipline/test-evidence/green-run.txt
file.19.verdict=skipped
file.19.reason=generated
file.20.path=.specify/specs/124-docs-pattern-discipline/test-evidence/guard-faces.txt
file.20.verdict=skipped
file.20.reason=generated
file.21.path=.specify/specs/124-docs-pattern-discipline/test-evidence/mirror-parity-final.txt
file.21.verdict=reviewed
file.22.path=.specify/specs/124-docs-pattern-discipline/test-evidence/pre-change-measurements.md
file.22.verdict=reviewed
file.23.path=.specify/specs/124-docs-pattern-discipline/test-evidence/red-first-2026-12-11.txt
file.23.verdict=skipped
file.23.reason=generated
file.24.path=.specify/specs/124-docs-pattern-discipline/test-evidence/relative-criteria.txt
file.24.verdict=reviewed
file.25.path=.specify/specs/124-docs-pattern-discipline/test-evidence/sc-005-wiring.txt
file.25.verdict=reviewed
file.26.path=.specify/specs/124-docs-pattern-discipline/test-evidence/scope-audit.txt
file.26.verdict=reviewed
file.27.path=.specify/specs/124-docs-pattern-discipline/test-evidence/single-owner-readings.txt
file.27.verdict=reviewed
file.28.path=.specify/specs/124-docs-pattern-discipline/test-evidence/stage-evidence-index.md
file.28.verdict=reviewed
file.29.path=.specify/specs/124-docs-pattern-discipline/test-evidence/two-hats.txt
file.29.verdict=reviewed
file.30.path=.specify/specs/124-docs-pattern-discipline/test-evidence/us2-guard-run.txt
file.30.verdict=skipped
file.30.reason=generated
file.31.path=.specify/specs/124-docs-pattern-discipline/test-evidence/us3-guard-run.txt
file.31.verdict=skipped
file.31.reason=generated
file.32.path=.specify/specs/124-docs-pattern-discipline/test-evidence/us4-guard-run.txt
file.32.verdict=skipped
file.32.reason=generated
file.33.path=.specify/specs/124-docs-pattern-discipline/test-evidence/verbatim-check-implement.txt
file.33.verdict=reviewed
file.34.path=.specify/specs/124-docs-pattern-discipline/verification.md
file.34.verdict=reviewed
file.35.path=docs/concepts/documentation-model.md
file.35.verdict=reviewed
file.36.path=skills/external/create-docs/SKILL.md
file.36.verdict=reviewed
file.37.path=skills/external/improve-docs/SKILL.md
file.37.verdict=reviewed
file.38.path=templates/commands/docs.md
file.38.verdict=reviewed
file.39.path=tests/contract/test_docs_pattern_discipline.py
file.39.verdict=reviewed
file.40.path=tests/contract/test_expression_compatibility.py
file.40.verdict=reviewed
<!-- coverage-receipt:end -->
