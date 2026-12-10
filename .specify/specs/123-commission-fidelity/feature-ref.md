# Feature Reference — 123-commission-fidelity → Feature 123 Commission Fidelity（委托保真）

**Feature**: 123 Commission Fidelity（委托保真）— 读数 `Draft → Planned`（本阶段由 `/speckit.plan` 推进）
**Spec**: `.specify/specs/123-commission-fidelity/requirements.md`（28 FR / 10 SC）
**Binding basis**: `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules；requirements § Related Feature 的候选扫描与 clarify reuse-first 复扫保留绑定 `123`。

## 共享交付根声明（overlap-check 的读取面）

本特性在共享根（`shared/` / `skills/` / `scripts/` / `templates/` / `src/` / `agents/` / `docs/`）内的**交付路径恰一条**：

- `shared/definitions/commission-fidelity-definitions.md`

其余交付不在共享根内，不参与跨特性重叠判定：`.specify/shared/definitions/commission-fidelity-definitions.md`（镜像投影）、`tests/contract/test_commission_fidelity.py`（守卫模块）、`.specify/specs/123-commission-fidelity/` 子树（规格产物）、`.specify/features/123-commission-fidelity.md` 与 `.specify/features.md`（registry 载体）。

**声明卫生**：映射声明点名的六个接触点（run-agent 派发载荷、stage-prompts 三段骨架与 brief、create-plan、create-tasks、create-requirements、review 记录）在本线**零改动**。为让 overlap 声明扫描不把它们误读成本特性的交付，本文件中这些路径以纯文本出现、不加反引号且不作行首：skills/internal/run-agent/SKILL.md；skills/external/sdd-loop-driver/references/stage-prompts.md；skills/internal/create-plan/SKILL.md；skills/internal/create-tasks/SKILL.md；skills/internal/create-requirements/SKILL.md；skills/internal/review-feature-quality/SKILL.md；templates/commands/review.md。它们的所有权仍属各自既有特性/命令面。

## 镜像映射

| 源（框架源） | 镜像（运行时副本） | 生成方式 |
|--------------|--------------------|----------|
| `shared/definitions/commission-fidelity-definitions.md` | `.specify/shared/definitions/commission-fidelity-definitions.md` | `python3 scripts/python/sync-mirrors.py --write --only shared`（pair `shared → .specify/shared`，无排除）；判据 = 相对 2026-12-10 基线（rc 0、138 文件逐字节一致）无新增漂移 + 新对逐字节一致 |

`tests/`、spec 子树与 registry 载体无镜像 / 无分发义务。

## FR → 契约条款表

| FR | 条款 | 契约文件 | 交付落点 |
|----|------|----------|----------|
| FR-001 | C-01 | principle-and-owner | 本规格 `**Input**` 两段逐字 |
| FR-002 | C-02 | principle-and-owner | 本规格 § 待落位原则草案 |
| FR-003 | C-03 | principle-and-owner | 变更集排除 `.specify/constitution.md` |
| FR-004 | C-04 | principle-and-owner | owner 文档 + 镜像 |
| FR-005 | C-05 | principle-and-owner | owner 文档五节 |
| FR-006 | C-06 | principle-and-owner | 草案指针句 / owner 不转述 |
| FR-007 | C-07 | ledger-and-classes | owner § 2 字段表 |
| FR-008 | C-08 | ledger-and-classes | owner § 2 取值域与必填条件 |
| FR-009 | C-09 | ledger-and-classes | owner § 2 落点与排序 |
| FR-010 | C-10 | ledger-and-classes | owner § 1 规范载体 |
| FR-011 | C-11 | ledger-and-classes | owner § 3 四类与判别 |
| FR-012 | C-12 | ledger-and-classes | owner § 3 样例 |
| FR-013 | C-13 | ledger-and-classes | owner § 3 合并禁令 |
| FR-014 | C-14 | ledger-and-classes | owner § 4 四步 |
| FR-015 | C-15 | ledger-and-classes | owner § 4 处置与禁止 |
| FR-016 | C-16 | ledger-and-classes | owner § 1 / § 4 两跳同规 |
| FR-017 | C-17 | mapping | owner § 5 映射表 |
| FR-018 | C-18 | mapping | 变更集与接触点交集为空 |
| FR-019 | C-19 | mapping | 成员集单一 owner |
| FR-020 | C-20 | contract-test | `tests/contract/test_commission_fidelity.py` |
| FR-021 | C-21 | contract-test | 六类断言 |
| FR-022 | C-22 | contract-test | 红先证据 |
| FR-023 | C-23 | contract-test | 非 linter 边界 |
| FR-024 | C-24 | scope-and-handoff | 零新增机制 |
| FR-025 | C-25 | scope-and-handoff | OSOT 层级 |
| FR-026 | C-26 | scope-and-handoff | 术语命名 |
| FR-027 | C-27 | scope-and-handoff | 相对判据 |
| FR-028 | C-28 | scope-and-handoff | 落位交接契约 |

## SC → 证据面表

| SC | 判据摘要 | 证据面 |
|----|----------|--------|
| SC-001 | 原则草案与 owner 双落地、指针唯一、镜像一致 | 契约测试输出（五节定位 / 指针句 / 表行计数）+ `sync-mirrors.py --check` |
| SC-002 | 台账字段封闭集完备、负例可复算 | 契约测试输出 + 负例列表 |
| SC-003 | 要件四类判别可复算（每类 1 changes / 1 unchanged） | 契约测试输出 |
| SC-004 | 回译四步 × 三要素、两类处置 | 契约测试输出 |
| SC-005 | 映射覆盖六点名接触点、逐行标注与判据 | 契约测试输出 + 映射表解析读数 |
| SC-006 | 台账字段定义性正文全仓计数 = 1 | 检索命令、输出与逐命中归类记录（review 阶段） |
| SC-007 | 变更集 ⊆ 允许差异集 ①–⑥ + 结构不变量 | 变更集清单与逐文件归类（`verification.md`） |
| SC-008 | 镜像相对基线无新增漂移 + 两文件一致 | 编辑前后 `--check` 输出 |
| SC-009 | 定向契约测试全绿且零新增失败名 | run-tests 命令、完整输出与 `comm -13` 读数 |
| SC-010 | 红先取证（结构缺失原因） | `test-evidence/red-first-*.txt` + 树状态 |

## 跨特性边界

| 特性 | 它拥有的东西 | 本特性与它的边界 | 本线动作 |
|------|--------------|------------------|----------|
| 051 User-Facing Comprehension | 输出读者纪律（行话白/黑名单） | XV 管输出、本条管输入委托的转述保真 | 只按路径引用 XV owner，不复述其枚举 |
| 052 Fast Fail | 异常二值分流 | 对象是异常，不是委托转述 | 无代码依赖；边界句在 owner 文档 |
| 113 Surface Interface Classification | 命令/技能接口朝向 | 正交；owner 文档不是 command/skill 面 | 无改动 |
| 122 Super↔Sub Channel | 通道分类、探测与回退；派发载荷是其面 | 派发载荷是本特性的映射接触点之一 | 映射只声明、不接线 |
| 109 Prompt Adherence | 提示遵从度只读评价 | 评价对象不同；「删除后交付物是否改变」可互为参照但绝不复用其存储 | 无存储接触 |
| 005 Constitution Command | 宪法生成/修订命令 | 线后落位通道；不是原则 owner | 落位运行使用它 |
| 038 / 053 / 062 / 073 / 074 / 120 | 干预台账 / 机器可判定命题 / 输出人类友好化 / 记录生命周期 / 控制链统一 / 钉住方法论 | 均不以「委托转述保真」为范围（reuse-first 复扫） | 无绑定 |

## 本阶段（plan）之外的交付

implement 阶段的交付集见 `plan.md` § Expected Artifact Set；`tasks.md` 与 `verification.md` 分别是 `/speckit.tasks` 与 `/speckit.implement` 的输出，本文件不预写。
