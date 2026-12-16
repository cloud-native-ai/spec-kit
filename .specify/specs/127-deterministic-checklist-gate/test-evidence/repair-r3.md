# analyze 门回环修复记录 — repair-r3

- **Line**: `127-deterministic-checklist-gate`
- **Stage**: analyze gate repair round 3（repair-r3）
- **Worktree**: `.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate`
- **Branch**: `127-deterministic-checklist-gate`（base_sha `3152eaa216f281b881e5df14ca68180fac3e142c`；未切分支）
- **Date**: 2026-12-16
- **Findings closed**: 3/3（r3-a1-F001、r3-a3-F001、r3-a3-F002；3 份 verify verdict 全部 `confirm`）
- **Plan constraint**: active（plan_constraint=active，approved_baseline_commit=`f6aeea58c`）— plan-owned 制品（contracts/lint-rules.contract.md、data-model.md）的触碰均为一致性/完整性修复，逐条见下方 `PLAN-EDIT:` 段；未改变已批准 FR/SC 范围、架构方向与契约语义。
- **Deterministic gates**: 全通过，读数见 `test-evidence/repair-r3-gates.txt`（validate-requirements 0/0；validate-tasks 0/0；pre-analyze requirements/plan/tasks 均 pass；decomposition-check proceed；validate-decision-tensions 0/0；account-clause-coverage claimed 42 / FR 28/28）。

## Findings closure（3/3）

### 1. r3-a1-F001（HIGH，requirements.md / contracts/lint-rules.contract.md / data-model.md / tasks.md）— modal-verb-consistency 在本规格 canonical 输入上必然自触发
- `requirements.md` FR-012：明确**行内代码跨度（反引号内文本）与围栏代码块内的字样不参与提取与判定**（规则自身示例 `must`、`Should` 不构成变体命中）；明确**缺失规范情态动词的检查仅对 FR 定义行执行**——SC 定义行可为描述式（缺模态不报 finding），SC 仅在 FR 与其承载 SC 双端均带规范情态动词时参与档位冲突比对；定义行小写/混合大小写变体检查保留；纯叙述行与问题式无规范情态 checklist 项豁免保留；`MODAL_VERBS` 引擎常量单一拥有与指针引用不变；lint 家族名与判定目的未改。
- `requirements.md` Edge Cases（lint 误报边界）、US3 Acceptance Scenario 2、Clarifications 第二场 `modal-verb-consistency` 规则细则措辞同步为同一口径；`**Input**` 五段原文与 Flow Class / Flow Type 行未动。
- `contracts/lint-rules.contract.md` C-19：同步写入行内代码跨度与围栏代码块排除（围栏扫描口径引用 C-16）、缺失检查仅 FR 定义行、SC 描述式豁免与档位冲突双端条件、变体检查与问句项豁免；条款 id、FR 覆盖与规则 family 名不变。
- `data-model.md` V-12：同步为同一判定口径（见 PLAN-EDIT）。
- `tasks.md` T003 lint fixture 描述与 T019 实现描述同步（red fixture 覆盖 FR 缺失/变体与 FR↔SC 档位冲突；描述式 SC 缺模态豁免；反引号示例不命中；green fixture 一致样本）。
- 自触发复算（canonical `requirements.md`）：去除行内代码跨度后，28/28 FR 定义行均含规范情态动词、9/9 SC 定义行无小写/混合大小写变体命中；FR-012 行的 `must`/`Should` 全部位于反引号代码跨度内；无缺失模态与变体 finding 自触发。

### 2. r3-a3-F001（CRITICAL，tasks.md）— 既有受钉测试新增行为断言缺实现前红先证人
- **T005**（Phase 2，T006 红跑前）：除 `tests/contract/test_checklist_gate.py` 外，新增预写 5 个受影响既有钉值测试的新行为断言/allowance —— `tests/contract/test_compile_propagation_order.py`（manifest `--feature` 与编译面 `--feature <FEATURE>` 传播断言）、`tests/contract/test_review_p1_recheck_waiver.py`（校验器调用断言，保留 §5 recheck 字面量）、`tests/contract/test_expression_compatibility.py`（create-checklist 移出 `_FEATURE_087_BANNER_ONLY` 并加入带新 content markers 的 authored `ALLOWED_POST_BASELINE_CHANGES`）、`tests/integration/test_store_layout_migration_us1_us2.py` 与 `tests/integration/test_store_layout_migration_us3_us6.py`（修复入口字面量断言，保留既有 `unknown-residue` 断言）；这些断言实现前 MUST 红（missing subject/marker）、实现后绿且不削弱既有断言。
- **T006**：红跑命令扩展为三个新模块 + 上述 5 个既有受钉模块（共 8 个模块），红跑记录（`verification.md` 五键块与 `red-first-evidence.md`）覆盖全部新断言；失败原因判据扩为 missing subject / missing not-yet-implemented behavior（engine absent；required literal/line、manifest `--feature` entry、validator call 或 allowance marker absent），仍排除 import/regex/fixture errors。
- **T038**：保留为实现后「受钉值同趟更新/复跑验证」，`[blockedBy: T037,T005]`；措辞与受影响文件数对齐（7 个受影响既有钉值测试：5 个承载 T005 预写的新行为断言/allowance、2 个仅注释尺寸刷新）；仅当实现行为不同才更新期望值/allowance markers，复跑 7 个模块并记录。
- 同步 T003 的 `MUST NOT modify or weaken existing tests` 限定为「T005-authored red-first assertion additions 之外」；Plan-Derived Coverage 行 40/41/44/45/46/47、Fact Impact Sweep 映射、Phase 2 Purpose、DoD-4、Notes 同步。
- Tests Mode 保持 ON；任务总数 48 ≤ 160；`[green:]` 42 条款各恰认领一次（42/42 唯一）。

### 3. r3-a3-F002（HIGH，tasks.md）— US3/US4 无出边到 US7，T037 可提前执行
- **T037** `[blockedBy: T022,T024,T027,T033,T036]`：依赖 US3 验证端点 T022、US4 模板链端点 T024、US4 方法指引链端点 T027、US5 验证端点 T033、US6 验证端点 T036；T037 祖先闭包 34 个任务，包含 US3 T017–T022 与 US4 T023–T027 全部任务；T038–T048 经 T037 继承（T048 祖先闭包覆盖全部 US3/US4；T038 另含 T005）。
- 同步 Dependencies & Execution Order（Phase Dependencies US7 行、User Story Dependencies US7 行、Within Each Story）与 Notes；`[blockedBy]` 均为更早存在任务、无环、无 forward ref，validate-tasks 0 warning。
- `tasks.md` L324 叙述与依赖图自洽：US7 依赖 US3/US4/US5/US6 全部内容编辑与验证完成（T022/T024/T027/T033/T036）。

## PLAN-EDIT 声明（plan-owned 触碰，均为一致性/完整性修复，不改变已批准 FR/SC 范围、架构方向与契约语义）

PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md` — minor — C-19 补入行内代码跨度/围栏代码块排除口径（引 C-16）、缺失规范情态检查仅 FR 定义行（SC 描述式豁免）、SC 档位冲突双端条件（r3-a1-F001；lint family 名与判定目的不变）。
PLAN-EDIT: `.specify/specs/127-deterministic-checklist-gate/data-model.md` — minor — V-12 同步 C-19 判定口径（r3-a1-F001）。

## requirements.md FR/SC 定义集合与语义差异摘要
- 定义集合：FR-001…FR-028（28）、SC-001…SC-009（9）无新增/删除/改号；行数 402、definition rows 37、shared strings 6 不变；`**Input**` 五段原文与 Flow Class / Flow Type 行未改。
- 语义差异：仅 `modal-verb-consistency` 判定口径闭合（FR-012 + Edge Cases + US3 验收场景 + Clarifications 同步）——反引号行内代码跨度与围栏代码块不参与提取/判定；缺失规范情态动词只检查 FR 定义行（描述式 SC 缺模态不报 finding）；SC 仅在 FR 与其承载 SC 双端均带规范情态动词时参与档位冲突比对；变体检查与问题式 checklist 项豁免维持。其余 FR/SC 语义未改。

## 确定性门读数
见 `test-evidence/repair-r3-gates.txt`：validate-requirements 0/0；validate-tasks 0/0；pre-analyze-check requirements/plan/tasks 均 `decision=pass`（errors 0）；decomposition-check `proceed`（fr 28 / task 48）；validate-decision-tensions 0/0；account-clause-coverage claimed clauses 42、FR 28/28、uncovered beyond baseline 0、status ok。
