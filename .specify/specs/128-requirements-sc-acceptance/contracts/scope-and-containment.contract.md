# Contract: scope-and-containment（范围闭合、单一 owner 与分发）

**Feature**: 128-requirements-sc-acceptance → Feature 128 Requirements SC Acceptance（需求模板与 SC 验收门）
**FR 覆盖**: FR-001, FR-016, FR-017, FR-018, FR-019, FR-020, FR-021, FR-022
**载体**: `.specify/specs/128-requirements-sc-acceptance/requirements.md`、`plan.md`、`.specify/features.md`、`.specify/features/128-requirements-sc-acceptance.md`、`test-evidence/`

本契约规定委托保真、相邻点划界、单一 owner、框架源与镜像分发、受钉测试同趟维护、零新机制、写作纪律与范围闭合。

## 条款

- **C-401** (verbatim input): `requirements.md` 的 `**Input**` 行/节 MUST 逐字承载派发简报 §1 的用户授权原文与两条 backlog 原文（含原标点、反引号与路径字面量），不翻译、不改写、不概括；逐字符比对证据落 `test-evidence/verbatim-check.txt`。 (FR-001)
- **C-402** (adjacent four points out of scope): 四条相邻点 MUST 明确划界不纳入，且其 owner 规则段落 MUST 零改动：expression-class Phase-1 artifacts 无条件（`skills/internal/create-plan/SKILL.md` § Phase 1）、post-remediation restatement sweep 仅一跳（`skills/internal/analyze-artifacts/SKILL.md` line 43 与 `references/validation-and-report.md`）、derived-count revisit（`shared/constants/clarify-taxonomy.md` line 95）、constitution sync propagation 固定模板（`skills/internal/manage-constitution/SKILL.md` § Step 4）；变更集检查 MUST 证明这些段落与基线逐字节一致。 (FR-016)
- **C-403** (single owner, pointer-not-copy): 三节契约与 technology-agnostic 例外 → `shared/guidelines/requirements-guidelines.md`；SC 覆盖语义 → `shared/workflow/acceptance-hardening.md`；门禁算子/调用点 → `shared/workflow/expression-gates.md`；检查名 roster → `shared/declarations/facts/driver-gate-roster.yaml`；模板只承载骨架与指针；技能/命令/清单/文档以路径引用，不复制规则表或枚举；每条新规则仓内定义点计数 MUST = 1。 (FR-017)
- **C-404** (framework source and distribution): 本特性对框架行为的改动 MUST 落 framework source：mirror-paired 面（实测 `scripts/python/sync-mirrors.py` 的 `MIRROR_PAIRS` 六对：`templates/`、`skills/external/`、`skills/internal/`、`agents/`、`scripts/`、`shared/`）经该机制同步到 `.specify/` 镜像（逐字节一致，不手改镜像）；`docs/`（本仓开发文档，不随框架分发）与 `tests/`（本仓契约测试与 fixture，不镜像、不经 `specify init` 复制）及 `src/`（如需）为非 mirror-paired 面，直接编辑仓库源、无镜像投影义务；更新后的两份模板 MUST 经既有 `specify init`（`copy_local_templates`）复制路径到达下游 fresh fixture；MUST NOT 以手改 `.specify/` 副本作为唯一修复；`sync-mirrors.py --check` 相对基线参照物（feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c` 的零漂移状态）以 pair 级 drift 输出集合差为零新增漂移为判据。 (FR-018)
- **C-405** (pinned test maintenance): 因模板/指引/校验器/门禁改变而失效的既有 pin MUST 同趟重钉并保持断言强度不回退：`PLAN_H2_SEQUENCE`、`REQUIREMENTS_CHECKS` 与 docstring 枚举、`test_checker_form.py` 的 053 标签豁免集、`test_expression_gates_doc.py` 的检查项数动态断言、`shared/workflow/expression-gates.md` 的 `G-req-clarity` 行；`scripts/bash/run-tests.sh` 是唯一测试入口；Fact Impact Sweep MUST 记录全部 affected；定向套件相对冻结基线（基线参照物与 owner 指针见 FR-019：implement 起点 `baseline` 槽位全量运行捕获的全量基线 `<spec-dir>/baseline-failed.txt`，owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2）失败名差 `comm -13` MUST 为空。 (FR-019)
- **C-406** (zero new mechanism): MUST NOT 新增守护进程、服务、linter 服务、第二分类数据文件、登记系统或新 `/speckit.*` 命令；门禁复用既有 plan 门禁入口与声明层；新增/修改文本 MUST 使 `scripts/python/scan-confirmation-gates.py` 相对基线参照物（feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c` 的扫描读数 30 blocking gates / 0 violations）零新增 blocking 违规——比较单元为 `--json` 的 gate 集合差与 `violations`（verdict=auto_execute）集合差均无新增，且不引入非破坏性阻塞确认。 (FR-020)
- **C-407** (writing discipline): 新增/修改规范正文 MUST 遵守双语表述、用户可理解性（全局基准读者）、Grounded Naming、Closed-Set Claims（满足五要件）、临时目录与 gitignore 纪律（不产生未忽略 scratch）；MUST NOT 留下未展开占位符或 active `[NEEDS CLARIFICATION:` 标记。 (FR-021)
- **C-408** (scope closure): 本特性变更集 MUST ⊆ plan 的 Expected Artifact Set ∪ 证据落点类（基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c`）；既有 spec 目录、既有 owner 正文（除指定新增节、指针加法与 C-205 指定的消费面行改写——该类改写为唯一既有正文改写面，范围逐行限于 FR-009 列出的文件与行）与仓内既有脏文件 MUST NOT 改写；新校验规则作用域 MUST 避免存量回退（已声明类 spec 全满足强制假设规则；未声明 legacy 语料豁免；旧 plan 不追溯重写）；SC→acceptance scenario 门禁自本特性后的 plan 阶段起生效。 (FR-022)
- **C-409** (closed-set claim five elements): SC-007 的包含性声明 MUST 满足五要件：基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c`；比较单元 = Expected Artifact Set 产物类 + 证据落点类；允许差异集 = 具名成员 ∪ 被编辑源经依赖映射派生的镜像/投影（由漂移守卫钉住）；允许集之外与基线逐字节一致、允许集之内通过结构不变量（无未展开占位、既有节序列与标题保持）；未定义聚合词清零、违规计数 = 0。 (FR-021, FR-022)
- **C-410** (plan-stage boundary): 本阶段只收设计制品与证据，MUST NOT 落实现改动（`templates/`、`shared/`、`skills/`、`scripts/`、`tests/` 的实现留给 implement 阶段）；证据落 `.specify/specs/128-requirements-sc-acceptance/test-evidence/`；不 push、不触碰隔离项与他线产物。 (FR-022)

## 可追溯性

| 条款 | FR | 实现期/评审判据 |
|------|-----|-----------------|
| C-401 | FR-001 | `test-evidence/verbatim-check.txt` 逐字符比对 |
| C-402 | FR-016 | 变更集与相邻段落 diff 检查 |
| C-403 | FR-017 | 定义点检索与指针解析 |
| C-404 | FR-018 | `sync-mirrors.py --check`、镜像 `cmp`、init 复制 fixture |
| C-405 | FR-019 | Fact Impact Sweep 记录 + 定向套件失败名差 |
| C-406 | FR-020 | `scan-confirmation-gates.py` 读数 + 结构检索 |
| C-407, C-409 | FR-021, FR-022 | 写作检查 + 变更集归类 |
| C-408, C-410 | FR-022 | 变更集清单 + 阶段边界检查 |
