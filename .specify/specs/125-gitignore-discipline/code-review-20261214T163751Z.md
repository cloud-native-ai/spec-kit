# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `125-gitignore-discipline` |
| **基准** | `64960108e4fd9e35a1355c09f876ede94b752223` (`64960108e`) |
| **目标** | `1ad36eefca613559b1e85676bff2dd3a24cad911` (`1ad36eefc`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-14T16:25:35Z` |

## 变更概览

```
 .specify/constitution.md                           |    52 +-
 .specify/features.md                               |     4 +-
 .specify/features/125-gitignore-discipline.md      |     6 +-
 .specify/instructions.md                           |     9 +
 .specify/scripts/python/gitignore-gate.py          |   514 +
 .specify/shared/guidelines/gitignore-discipline.md |   154 +
 .specify/shared/workflow/artifact-commit-step.md   |     2 +
 .../skills/internal/manage-constitution/SKILL.md   |    10 +
 .../125-gitignore-discipline/baseline-failed.txt   |   281 +
 .../125-gitignore-discipline/coverage-baseline.txt |     2 +-
 .../notes/pre-change-measurements.md               |    99 +
 .../notes/quickstart-run.md                        |    82 +
 .../notes/red-first-evidence.md                    |    52 +
 .specify/specs/125-gitignore-discipline/tasks.md   |    60 +-
 .../test-evidence/closure-verdict.json             |    38 +
 .../test-evidence/coverage-accounting.txt          |    32 +-
 .../test-evidence/distribution-check.txt           |    73 +
 .../test-evidence/e2-baseline-run.txt              | 10863 +++++++++++++++++++
 .../test-evidence/implement.jsonl                  |     3 +
 .../test-evidence/mirror-parity-final.txt          |    44 +
 .../test-evidence/mirror-parity.txt                |    56 +
 .../test-evidence/red-first-2026-12-14.txt         |   949 ++
 .../test-evidence/scope-closure.txt                |   212 +
 .../test-evidence/self-hosting-closure.txt         |    77 +
 .../test-evidence/smoke-2026-12-14.txt             |    19 +
 .../test-evidence/stage-evidence-index.md          |    41 +
 .../test-evidence/us1-guard-run.txt                |    18 +
 .../test-evidence/us2-guard-run.txt                |    18 +
 .../test-evidence/us2-refresh.txt                  |    93 +
 .../test-evidence/us3-guard-run.txt                |    18 +
 .../test-evidence/us4-osot-check.txt               |    42 +
 .../test-evidence/us5-guard-run.txt                |    18 +
 .../test-evidence/verbatim-check-implement.txt     |    16 +
 .../specs/125-gitignore-discipline/verification.md |   390 +
 .specify/templates/constitution-template.md        |    28 +
 .specify/templates/instructions-template.md        |     9 +
 scripts/python/gitignore-gate.py                   |   514 +
 shared/guidelines/gitignore-discipline.md          |   154 +
 shared/workflow/artifact-commit-step.md            |     2 +
 skills/internal/manage-constitution/SKILL.md       |    10 +
 templates/constitution-template.md                 |    28 +
 templates/instructions-template.md                 |     9 +
 tests/contract/test_constitution_double_landing.py |    10 +-
 tests/contract/test_fast_fail_discipline.py        |    12 +-
 tests/contract/test_gitignore_discipline.py        |  1153 ++
 tests/contract/test_pinning_distribution.py        |     8 +-
 tests/contract/test_script_interface_contract.py   |     6 +-
 47 files changed, 16225 insertions(+), 65 deletions(-)
```

---

## Review 意见


### 🔴 [BLOCKING] .specify/instructions.md (Line 120)

> 新增 live instructions 顶层章节 '## Gitignore Discipline (忽略纪律)' 后，既有 122 契约守卫 tests/contract/test_channel_engineering.py::test_instructions_pointer_section_untouched（C-063）转红：该守卫以 122 起点为基线 diff templates/instructions-template.md 与 .specify/instructions.md，只允许模板改动且显式封闭 live（offenders 判据 path == INSTRUCTIONS_LIVE_REL 恒命中）。review 的 targeted-set-v1 241 文件复跑实测 1 个基线外新失败名（comm -13 baseline-failed.txt 281 名 = 1；165 failed/5012 passed + 2 failed/15 passed），该模块不在 GATE-1 的 10 模块清单/SC-007/FR-023 枚举内。修复需为 122 闭环守卫落具名 allowance/re-pin 或调整落地路径，并复跑定向集。

<sub>00:26:26</sub>


### 🟠 [IMPORTANT] shared/guidelines/gitignore-discipline.md (Line 38)

> owner 页 §2 第三条不可覆盖 scratch 创建路径写作 '(c) 取得第 6 节第 (4) 项的显式授权'，与 FR-006 ③ '依 FR-015 的封闭例外规则修订 owner 页增补例外' 及其可复算判据 '未覆盖且非意图交付物的路径无「显式授权」类创建出口'（requirements.md:208）不一致；契约 C-19（owner-page-rules.contract.md:17）仍沿用旧措辞 '或取得显式授权'，且 §6(4) 是 `git add -f` 暂存豁免而非未覆盖路径的创建许可。需对齐 owner 页 §2(c) 与 C-19 到 FR-006 ③ 并重生成镜像。

<sub>00:26:26</sub>


### 🟢 [SUGGESTION] tests/contract/test_gitignore_discipline.py (Line 1129)

> test_structure_owner_definition_point_osot 的 definition_points 仅在 path == OWNER 时自增，恒为 1（只要 OWNER 有 ## 标题断言不可失败）；真正的漂移判据是 hits == []（owner ## 标题不得出现在投影面/既有 owner 页）。建议把定义点计数改为跨 surface 的独立可证伪计数，或直接以 hits == [] 为具名断言，避免绿而不判别。

<sub>00:26:26</sub>


### 👍 [PRAISE] scripts/python/gitignore-gate.py (Line 244)

> check-ignore/classify 共用单次 git check-ignore --no-index --stdin -z 查询（C-09/C-11/C-20(b) 统一），逐路径判决序（ignored -> ignored-authorized/ignored -> intended -> unignored-undeclared）与 C-12 四字段授权校验（user:/record: 两形态、重复 path 全无效、ISO-8601 UTC 正则）逐条对齐契约；JSON 输出单行、紧凑、键序固定、ensure_ascii=False；非 git 显式降级（check-ignore 输出 non-git + exit 2，classify exit 2 无放行判决）；零写盘、GIT_OPTIONAL_LOCKS=0；26 项守卫全绿。

<sub>00:26:36</sub>


### 👍 [PRAISE] tests/contract/test_gitignore_discipline.py (Line 417)

> 守卫模块覆盖 FR-013(a)-(e) 红/绿反例、FR-015 五项例外条件成立/不成立（原子写清理与残留、库/OS 与仓外路径 exit 2、带日期记录、授权有效/11 种无效形态）、FR-016 tracked-ignored 仅报告不移除、FR-017 非 git 显式降级、worktree(.git 文件) fixture、确定性/零树改写/NUL 非 ASCII 路径与 5 项结构断言；红跑 T005 在 e722c5e77 捕获 26 failed 且全部为 artifact missing 断言（无 import/regex/fixture 错误），红先记录五键块与 GATE-5 读数一致。

<sub>00:26:36</sub>


### 👍 [PRAISE] templates/constitution-template.md (Line 505)

> 宪法双落地同趟完成：template XXV / live XXVI — Gitignore Discipline (忽略纪律)，live 版本 1.22.0→1.23.0 与 Sync Impact Report 置顶；双落地钉值 TEMPLATE 24→25 / LIVE 25→26 / COMMAND 17→18 / watchlist 11→12 与 fast-fail 钉值（1.23.0、43/44、26/25、12）同趟更新，test_constitution_double_landing 全绿；原则块只承载原则+指针、无例外枚举/规则表。

<sub>00:26:36</sub>


### 👍 [PRAISE] scripts/python/gitignore-gate.py (Line 278)

> check-ignore 输入校验与退出码封闭（空集/绝对/../~ /--stdin 与位置参数互斥/trailing slash -> exit 2）与 C-09 完全对齐；非 git 上下文输出逐路径 non-git verdict 并在 stderr 以 gitignore-gate: non-git context: 明示。

<sub>00:26:36</sub>


### 🟢 [SUGGESTION] scripts/python/gitignore-gate.py (Line 385)

> 授权文件（--authorization-file）中一行是可解析 JSON 但非对象（如 [] / 字符串）时按无效记录静默跳过（按无授权拒绝），而 C-12 写「每行 MUST 为 JSON 对象」且「JSON 不可解析 MUST exit 2」；建议在实现或契约里明确该边界（exit 2 或写明非对象行按字段不全记录无效）。

<sub>00:26:39</sub>


> **未提交范围（未评审）**: 6 个未提交路径未计入本次评审对象（.specify/specs/125-gitignore-discipline/test-evidence/review-arc.json, .specify/specs/125-gitignore-discipline/test-evidence/review-new-failures.txt, .specify/specs/125-gitignore-discipline/test-evidence/review-selection.txt, .specify/specs/125-gitignore-discipline/test-evidence/review-smoke-run.txt, .specify/specs/125-gitignore-discipline/test-evidence/review-targeted.names.txt, .specify/specs/125-gitignore-discipline/test-evidence/review-targeted.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=64960108e4fd9e35a1355c09f876ede94b752223
head=1ad36eefca613559b1e85676bff2dd3a24cad911
base_source=explicit
renderer=text
changed_files=47
judged_files=23
skipped_files=24
gap_files=0
lines_added=3093
lines_deleted=51
file.01.path=.specify/constitution.md
file.01.verdict=reviewed
file.02.path=.specify/features.md
file.02.verdict=reviewed
file.03.path=.specify/features/125-gitignore-discipline.md
file.03.verdict=reviewed
file.04.path=.specify/instructions.md
file.04.verdict=reviewed
file.05.path=.specify/scripts/python/gitignore-gate.py
file.05.verdict=reviewed
file.06.path=.specify/shared/guidelines/gitignore-discipline.md
file.06.verdict=reviewed
file.07.path=.specify/shared/workflow/artifact-commit-step.md
file.07.verdict=reviewed
file.08.path=.specify/skills/internal/manage-constitution/SKILL.md
file.08.verdict=reviewed
file.09.path=.specify/specs/125-gitignore-discipline/baseline-failed.txt
file.09.verdict=skipped
file.09.reason=generated
file.10.path=.specify/specs/125-gitignore-discipline/coverage-baseline.txt
file.10.verdict=skipped
file.10.reason=generated
file.11.path=.specify/specs/125-gitignore-discipline/notes/pre-change-measurements.md
file.11.verdict=skipped
file.11.reason=non-code-file
file.12.path=.specify/specs/125-gitignore-discipline/notes/quickstart-run.md
file.12.verdict=skipped
file.12.reason=non-code-file
file.13.path=.specify/specs/125-gitignore-discipline/notes/red-first-evidence.md
file.13.verdict=skipped
file.13.reason=non-code-file
file.14.path=.specify/specs/125-gitignore-discipline/tasks.md
file.14.verdict=reviewed
file.15.path=.specify/specs/125-gitignore-discipline/test-evidence/closure-verdict.json
file.15.verdict=skipped
file.15.reason=generated
file.16.path=.specify/specs/125-gitignore-discipline/test-evidence/coverage-accounting.txt
file.16.verdict=skipped
file.16.reason=generated
file.17.path=.specify/specs/125-gitignore-discipline/test-evidence/distribution-check.txt
file.17.verdict=skipped
file.17.reason=generated
file.18.path=.specify/specs/125-gitignore-discipline/test-evidence/e2-baseline-run.txt
file.18.verdict=skipped
file.18.reason=generated
file.19.path=.specify/specs/125-gitignore-discipline/test-evidence/implement.jsonl
file.19.verdict=skipped
file.19.reason=generated
file.20.path=.specify/specs/125-gitignore-discipline/test-evidence/mirror-parity-final.txt
file.20.verdict=skipped
file.20.reason=generated
file.21.path=.specify/specs/125-gitignore-discipline/test-evidence/mirror-parity.txt
file.21.verdict=skipped
file.21.reason=generated
file.22.path=.specify/specs/125-gitignore-discipline/test-evidence/red-first-2026-12-14.txt
file.22.verdict=skipped
file.22.reason=generated
file.23.path=.specify/specs/125-gitignore-discipline/test-evidence/scope-closure.txt
file.23.verdict=skipped
file.23.reason=generated
file.24.path=.specify/specs/125-gitignore-discipline/test-evidence/self-hosting-closure.txt
file.24.verdict=skipped
file.24.reason=generated
file.25.path=.specify/specs/125-gitignore-discipline/test-evidence/smoke-2026-12-14.txt
file.25.verdict=skipped
file.25.reason=generated
file.26.path=.specify/specs/125-gitignore-discipline/test-evidence/stage-evidence-index.md
file.26.verdict=skipped
file.26.reason=generated
file.27.path=.specify/specs/125-gitignore-discipline/test-evidence/us1-guard-run.txt
file.27.verdict=skipped
file.27.reason=generated
file.28.path=.specify/specs/125-gitignore-discipline/test-evidence/us2-guard-run.txt
file.28.verdict=skipped
file.28.reason=generated
file.29.path=.specify/specs/125-gitignore-discipline/test-evidence/us2-refresh.txt
file.29.verdict=skipped
file.29.reason=generated
file.30.path=.specify/specs/125-gitignore-discipline/test-evidence/us3-guard-run.txt
file.30.verdict=skipped
file.30.reason=generated
file.31.path=.specify/specs/125-gitignore-discipline/test-evidence/us4-osot-check.txt
file.31.verdict=skipped
file.31.reason=generated
file.32.path=.specify/specs/125-gitignore-discipline/test-evidence/us5-guard-run.txt
file.32.verdict=skipped
file.32.reason=generated
file.33.path=.specify/specs/125-gitignore-discipline/test-evidence/verbatim-check-implement.txt
file.33.verdict=skipped
file.33.reason=generated
file.34.path=.specify/specs/125-gitignore-discipline/verification.md
file.34.verdict=reviewed
file.35.path=.specify/templates/constitution-template.md
file.35.verdict=reviewed
file.36.path=.specify/templates/instructions-template.md
file.36.verdict=reviewed
file.37.path=scripts/python/gitignore-gate.py
file.37.verdict=reviewed
file.38.path=shared/guidelines/gitignore-discipline.md
file.38.verdict=reviewed
file.39.path=shared/workflow/artifact-commit-step.md
file.39.verdict=reviewed
file.40.path=skills/internal/manage-constitution/SKILL.md
file.40.verdict=reviewed
file.41.path=templates/constitution-template.md
file.41.verdict=reviewed
file.42.path=templates/instructions-template.md
file.42.verdict=reviewed
file.43.path=tests/contract/test_constitution_double_landing.py
file.43.verdict=reviewed
file.44.path=tests/contract/test_fast_fail_discipline.py
file.44.verdict=reviewed
file.45.path=tests/contract/test_gitignore_discipline.py
file.45.verdict=reviewed
file.46.path=tests/contract/test_pinning_distribution.py
file.46.verdict=reviewed
file.47.path=tests/contract/test_script_interface_contract.py
file.47.verdict=reviewed
<!-- coverage-receipt:end -->
