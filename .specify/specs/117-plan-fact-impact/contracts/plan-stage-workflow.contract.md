# Contract: plan-stage-workflow（plan 期工作流义务与稳定边界）

**Feature**: 117 | **Spec**: `../requirements.md`
**性质**: 行为契约（create-plan 步骤与完成报告读数）+ 稳定性契约（不允许改变的既有面）。

## create-plan 强制步骤

**C-401** create-plan 技能 MUST 把事实影响清扫作为强制工作流步骤：清扫 MUST 在 plan 定稿前执行，步骤文本 MUST 要求执行命令、记录完整命中并给出分类结果。 (FR-010)

**C-402** create-plan 技能 MUST 把预期制品集作为强制工作流步骤：声明 MUST 在 plan 检查点定稿，步骤文本 MUST 要求标准成员、特性交付、扫中 pinned 测试与生命周期目标的枚举或缩减集理由。 (FR-010)

**C-403** plan 阶段的完成报告 MUST 给出两项读数：清扫结果（受影响条目数或零命中）与预期制品集读数（声明形态与生命周期目标读数）。 (FR-010)

**C-404** 两项义务 MUST 落在既有工作流结构内（Outline 步骤序列），MUST NOT 增设新命令、新入口或新编排面。 (FR-010)

## 稳定边界

**C-405** 既有 plan 阶段门禁的判据与 verdict MUST 保持不变：`pre-analyze-check.py --stage plan` 的检查逻辑、Constitution Check 的语义与行集合均 MUST NOT 被修改。 (FR-010, FR-011)

**C-406** `scan-confirmation-gates.py` 的模式（`BLOCKING_PATTERNS`、`DESTRUCTIVE_KEYWORDS`）、豁免集（`SELF_REL`、`POLICY_DOCS`）与其扫描面 MUST NOT 被修改；改造后实测 total MUST 等于改动前基线（plan § Execution Premises 记录基线读数）。 (FR-012)

**C-407** 本特性 MUST NOT 修改 runner/watcher 语义与任务行格式规则；四处 owner 的新增文本 MUST 以零新增阻塞命中设计。 (FR-011, FR-012)

**C-408** 四处 owner 源文件与其运行时镜像 MUST 逐字节一致（既有 `sync-mirrors.py` 对）；本特性 MUST NOT 手改镜像。 (FR-011)

**C-409** 允许差异集 MUST 是 plan § `[[STR-002]]` 在基线上冻结的声明成员（成员指纹于实现前记录，序列化 owner：data-model I-13；实现期扩张须附 data-model E-11 形态的记录 waiver）加本 spec 目录、特性注册表与绑定特性详情文件（按完整文件计）；`git diff --name-status <baseline>..HEAD` 导出的实际差异路径集 MUST 是允许差异集的子集（集合外路径为 0）；集合之外、基线树与当前树皆存在的路径 MUST 逐字节一致。 (SC-005)

**C-410** 集合之内 MUST NOT 删除或改写既有 plan 门判据、扫描器模式或任务行格式规则；既有 plan 阶段 gate 在同一 fixture 输入上的 verdict MUST 不变（前后两读，记录 fixture 输入与两个 verdict）。 (FR-011)

## 可追溯性

| 条款 | 需求 | 实现期测试/证据 |
|------|------|----------------|
| C-401…C-404 | FR-010 | `test_plan_stage_workflow_contract.py`（步骤文本与读数） |
| C-405 | FR-010, FR-011 | 技能文本断言 + `pre-analyze-check.py --stage plan` 前后 verdict 记录 |
| C-406, C-407 | FR-012 | 扫描器源码 diff 为空 + total 前后读数相等（基线读数见 plan § Execution Premises EP-003 / `test-evidence/plan-baseline-scanner.txt`） |
| C-408 | FR-011 | `sync-mirrors.py --check` 四对全部 ok |
| C-409, C-410 | SC-005 | `git diff --name-status <baseline>..HEAD` 集合核对 + 段级 diff |