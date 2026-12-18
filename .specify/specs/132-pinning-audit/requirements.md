# Requirements Specification: Pinning Audit（钉住审计）

**Requirement Branch**: `132-pinning-audit`  
**Created**: 2026-12-18  
**Status**: Draft  
<!-- `**Status**` 是初始/作者标注（authoring annotation；历史遗留值如 `Draft`/`Planned` 原样保留），
     不是生命周期状态，也不参与任何生命周期转换。Feature 生命周期状态的唯一权威是
     `.specify/features.md` 注册表的 `Status` 列（状态机 owner：`shared/workflow/feature-integration.md`
     § Status State Machine）；本文件不随阶段更新该字段。 -->
**Flow Class**: execution
**Flow Type**: -
<!-- 这两行是特性线类别的唯一声明处，由 /speckit.requirements 语义判定后自动写入，作者可改：
     Flow Class = execution | expression；Flow Type 仅 expression 线有效（owner 的封闭集：
     technique-document / user-manual / reference / runbook / design-note），execution 线写 `-`。
     特性索引与详情至多留指向本行的指针，不复制取值。 -->
**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 132（Pinning Audit（钉住审计））的问题范围、需求契约与验收判据的读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定「从 ai-harness 移植的只读确定性 pin audit 引擎检查什么、4 份 pinning 声明事实与封闭值域是什么、inline 声明语法与 finding 标签如何归属 120 owner 页、与 prompt-adherence 传感器的边界、plan/implement 接线与双身份分发如何落地」时打开本规格，据 FR-001…FR-020 与 SC-001…SC-010 决定 clarify 与后续阶段是否放行
**Input**: User description: "和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏."

## Related Feature *(mandatory)*

**Feature ID**: 120  
**Feature Name**: Pinning Methodology（钉住方法论）

<!-- 绑定裁决（2026-12-18 clarify Mode A，见 § Clarifications › Session 2026-12-18（clarify））：绑定既有 Feature 120（pinning 载体族既有 owner）作为其演化规格（evolution spec）；Feature 120 状态保持 `Ready for Review`，不倒退；Feature 132 行保留为已绑定的规格行（Draft）；绑定义务（Feature 120 详情文件 Related Specifications + 索引行 Last Updated）同趟履行。 -->

## Overview

本线切片来自 2026-12-17 的 spec-kit ↔ ai-harness 全面对账缺口 G3（引自主仓对账报告 `report.md` 的 G3 行）：**Pinning audit —— 钉住方法论的确定性审计引擎与声明事实（补全 Feature 120）**。

本仓 Feature 120（`120-pinning-methodology`）已交付钉住方法论三件套：`shared/definitions/pinning-definitions.md`（154 行，含层令牌、钉形态、反模式三张封闭集表与计量单位）、`shared/guidelines/pinning-guidelines.md`（44 行）与 `shared/patterns/pinning-pattern.md`（38 行），另有 instructions 常驻节与 create-skills / improve-skills 指针。ai-harness 的同主题（spec 104 / Feature 108）多交付了确定性审计能力与四份声明事实：只读审计引擎 `pin-audit.py`（812 行）、`pinning-{declaration-kinds,forms,finding-labels,scan-surface}.yaml`、`ai-harness/shared/guidelines/pinning.md`（99 行）与 `ai-harness/shared/guidelines/pinning-patterns.md`（122 行）。本特性把审计必需的机械面补进本仓既有 120 载体族（以本仓 120 的 owner 为准，不搬 ai-harness 的文档切分与文件路径），让「钉住是否仍成立」有一份只读、确定、可复算的交付面读数，而不新建第二套钉住机制 / 存储 / 注册表，也不与 prompt-adherence（109）的运行时遵从读数混淆。

本特性要收敛为可判定需求的内容（详见 § Requirements）：

- **只读确定性审计引擎**：单一入口（[[STR-001]]）按扫描面事实解析内联 `<!-- pin` 声明、解析 locator、判定强调组与主题身份、把预算读数委派既有 owner（`skill-shape.py` 与指令面节字节上限），输出确定性文本/JSON 读数与四态退出码（0/1/2/3）；零写盘、零网络、无持久索引。
- **四份声明事实**：`pinning-declaration-kinds`、`pinning-forms`、`pinning-finding-labels`、`pinning-scan-surface` 落声明层并登记 `contract.yaml`，成为封闭值域与扫描面的唯一机器 owner。
- **120 owner 语义补全**：声明块语法与键集、locator 形态、声明种类 / 声明形态、主题身份与强调组规则、10 个 finding 标签含义、两传感器边界与诚实声明；显式区分审计的声明形态轴与 120 既有四成员钉形态闭集，不改写既有闭集与计量单位。
- **必要接线与分发**：既有 `templates/commands/plan.md` 作者侧指针与 `templates/commands/implement.md` 消费侧收尾运行；`framework-map.md` 登记；镜像、per-tool 命令副本与 fresh-init 分发。
- **边界**：不新增 `/speckit.*` 命令、守护进程、第二注册表 / 存储 / 评分器 / pin 生命周期状态域；prompt-adherence 的 owner / 引擎 / 事实保持不变；审计只观测交付面，不观测规则是否被遵守。

## 现状锚点（2026-12-18 本仓与 ai-harness 只读实测；dated record，仅作可行性输入，非运行时保证）

- **本仓审计面缺席**：`scripts/python/pin-audit.py` 不存在；`grep -r 'pin-audit' shared/ scripts/ templates/ skills/ tests/ src/ docs/` 零命中（2026-12-18 实测）；`shared/declarations/facts/pinning-*.yaml` 不存在（`ls` rc 2）。
- **声明层**：`shared/declarations/facts/` 含 45 份 `.yaml` 事实（无 pinning 事实）；`shared/declarations/contract.yaml` 110 行，含 append-only 事实登记块（如 093 / 105 / 094 / 110 各块与 `registered_facts` 序列）；`scripts/python/declaration_reader.py` 496 行，提供 `load_fact(repo, slug)` / `load_facts` / `find_repo` 等入口；`scripts/python/script_interface_cli.py` 642 行（`-h/--help`/`--version`/未声明选项拒绝的既有 helper）。
- **Feature 120 载体族**：`shared/definitions/pinning-definitions.md` 154 行——三张封闭集表（层令牌 7 令牌 / 4 族；Pin Forms 4 成员 `pointer` / `contract-line` / `executable-pin` / `regenerated-copy`，带 rank；反模式 AP-01…AP-05）与计量单位声明（只数三张表的锚定键格）；`shared/guidelines/pinning-guidelines.md` 44 行（六条决策分支 a–f，预算 owner 指向 `skills/external/improve-skills/scripts/skill-shape.py`）；`shared/patterns/pinning-pattern.md` 38 行（模式 A–E）；`templates/instructions-template.md` 333 行、`## Pinning (钉住)` 常驻节在 line 69（live `.specify/instructions.md` line 81）；`shared/definitions/framework-map.md` 73 行，pinning 三行在 lines 65 / 67 / 68。
- **相邻传感器与预算 owner**：`shared/definitions/prompt-adherence-definitions.md` 187 行；`scripts/python/prompt-adherence.py` 1586 行；`shared/declarations/facts/prompt-adherence-*.yaml` 共 5 份（layers / deviation-classes / reading-status / signals / strengths）；`skills/external/improve-skills/scripts/skill-shape.py` 422 行（实测 verdict 为 `slim-recommended` 时返回 10，否则 0——pin audit 可沿用的超预算信号）。
- **接线面现状**：`templates/commands/plan.md` 94 行与 `templates/commands/implement.md` 86 行，`grep -n 'pinning'` 零命中（尚无 pin 接线；ai-harness 侧在 plan.md line 65 与 implement.md line 56 各有一处接线）；`scripts/python/sync-mirrors.py` 861 行，`MIRROR_PAIRS` 含 `scripts → .specify/scripts`（strict）、`shared → .specify/shared`、`templates → .specify/templates`（排除 `commands`）、`skills/external → .specify/skills`（扁平）与 `skills/internal → .specify/skills/internal`；`scripts/python/regen-command-copies.py` 164 行。
- **既有 pinning 守卫**：`tests/contract/test_pinning_distribution.py` 669 行 / 11 个 `def test_`；`tests/contract/test_pinning_owner_page.py` 1019 行 / 30 个 `def test_`（2026-12-18 实测）。
- **ai-harness 只读参考（外部，非运行时依赖；2026-12-18 实测）**：
  - `ai-harness/scripts/python/pin-audit.py` 812 行；`--help` 声明 `--workspace-root PATH` / `--json` / `-h` / `--version`；`--version` 实测 `pin-audit.py 0.0.22`；退出码 0 干净（exceptions 可呈现）/ 1 至少一条 finding / 2 用法或输入错误 / 3 至少一个不可读载体（findings 仍打印、不遮蔽）；`DECLARED_OPTIONS = ("--workspace-root", "--json")`，未声明选项（含 `--` 之后）在任何读取前拒绝；`sys.dont_write_bytecode = True`；引擎条件表 `LABELS`（10）/ `KINDS`（2）/ `FORMS`（2）与 4 份事实在启动时比对，失配即退出 2。
  - 4 份事实：`pinning-declaration-kinds.yaml` 14 行（closed-set：`pin` / `emphasis`）；`pinning-forms.yaml` 13 行（closed-set：`pointer` / `inline`；note：pointer 携带 owner 目标，inline 在裁决点携带被钉文本）；`pinning-finding-labels.yaml` 22 行（closed-set：`invalid-declaration` / `dangling-pointer` / `emphasis-incomplete` / `emphasis-drift` / `undeclared-duplicate` / `second-owner` / `stale-pin` / `double-inline-conflict` / `budget-exceeded` / `unreadable-carrier`）；`pinning-scan-surface.yaml` 34 行（mapping；`rule: source-shadows-runtime`；`families`: `skills` / `templates` / `shared` 各带 source 与 runtime；`instruction_surface: .ah/instructions.md`；3 条 `exclusions`；5 条 `non_observable`）。
  - ai-harness 文档切分：`ai-harness/shared/definitions/pinning-definitions.md` 206 行；`ai-harness/shared/guidelines/pinning.md` 99 行；`ai-harness/shared/guidelines/pinning-patterns.md` 122 行；`ai-harness/.ah/features/108-pinning-methodology.md` 55 行；`ai-harness/.ah/specs/104-pinning-methodology/` 目录含 `requirements.md`（54,336 B）/ `plan.md`（42,525 B）/ `tasks.md`（68,238 B）/ `data-model.md`（12,770 B）/ `feature-ref.md`（10,168 B）/ `quickstart.md`（8,675 B）/ `review.md` / `code-review.md` / `verification.md` / `seal.md` / `merge-manifest.json` / `contracts/`（4 文件 616 行）/ `checklists/` / `notes/` / `test-evidence/`；**目录内无 `research.md`**（brief §1.2 的列举含 research 与实测不符，以实测为准）。
  - ai-harness 的声明样例：`pinning-patterns.md` 在 line 74 / 92 / 111 在围栏代码块中给出三份示例 `<!-- pin` 块；`pinning.md` line 75 有一份真实 inline 声明块（首行 `<!-- pin`、键行 `kind: pin` 等、末行 `-->`）。
- **环境与固定身份**：worktree 为本线隔离目录（派发简报给定）；branch `132-pinning-audit`；HEAD `244567939`（observer instance 创建提交）；feature base `3ee961a171565325fbab611b25f612746aa9c0ed`；constitution v1.23.0；`.specify/specs/132-pinning-audit/requirements.md` 由驱动从 `.specify/templates/requirements-template.md` 手工 scaffold（234 行），本阶段就地填写；按固定身份纪律**不运行** `scripts/bash/create-new-requirements.sh`（避免另推编号/切分支），该摩擦记入证据与反馈。

## 既有约束（按指针引用）

- **宪法**：XIV One Source of Truth（owner / 指针纪律）、XXV Commission Fidelity（委托原文逐字承载）、XXI Script Interface Contract（`-h`/`--help`/`--version`/未声明选项）、XVI Fast Fail、XVII Directory Governance、XXVI Gitignore Discipline、XI Dogfooding（两顶帽子）、IX Framework Scope Discipline（零过度工程）、VI Continuous Quality & Observability、IV Test-First & Contract-Driven——`.specify/constitution.md` § Core Principles 各条。
- **Pinning 方法论**：`.specify/shared/definitions/pinning-definitions.md`（单一 owner；三张闭集表与计量单位）、`.specify/shared/guidelines/pinning-guidelines.md`、`.specify/shared/patterns/pinning-pattern.md`；AGENTS.md § Pinning。
- **OSOT 与写作纪律**：`.specify/shared/guidelines/one-source-of-truth.md`；`.specify/shared/guidelines/closed-set-claims.md`；`.specify/shared/guidelines/bilingual-expression.md`；`.specify/shared/guidelines/user-facing-comprehension.md`。
- **声明层与脚本契约**：`.specify/shared/definitions/script-interface-definitions.md`；`.specify/shared/definitions/harness-triple-definitions.md`；`shared/declarations/contract.yaml`（必填事实键、`fact_kinds`、事实登记块）；`.specify/shared/definitions/flow-class-definitions.md`。
- **两个传感器边界**：`.specify/shared/definitions/prompt-adherence-definitions.md`（109 的运行时读数 owner）；`.specify/shared/definitions/pinning-definitions.md` § Observability(可观测判据) 与 § Boundaries(与相邻纪律的边界)。
- **验收与门禁**：`.specify/shared/workflow/acceptance-hardening.md`（Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Closure Verdict / SC `Path`）；`.specify/shared/guidelines/confirmation-gates.md`。
- **双身份与分发**：`.specify/shared/definitions/dogfooding-definitions.md` § 2.1（framework source vs client runtime）；`scripts/python/sync-mirrors.py`（唯一镜像生成器，禁止手改镜像）；`scripts/python/regen-command-copies.py`（per-tool 命令副本）。
- **测试与提交**：AGENTS.md § Testing（唯一入口 `scripts/bash/run-tests.sh`）；`.specify/shared/guidelines/test-execution-efficiency.md`；`.specify/shared/workflow/artifact-commit-step.md`。
- **既有守卫不回退**：§ 现状锚点 列出的既有 pinning 守卫模块（两份）与相邻声明/校验器守卫并存；本线 MUST NOT 削弱既有断言（仅允许按新结构同趟更新并披露）。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 只读确定性 pin audit 引擎可运行并给出确定读数 (Priority: P1)

维护者与代理在任一已初始化的仓库上显式运行只读审计入口 [[STR-001]]：它按扫描面事实解析内联 `<!-- pin` 声明、解析 locator、判定强调组、把预算读数委派既有 owner，输出确定性的文本/JSON 读数与四态退出码（0 干净 / 1 存在 finding / 2 用法或输入错误 / 3 存在不可读载体），零写盘、零网络、无持久索引；它永不观测规则是否被遵守（该读数归 prompt-adherence）。

**Why this priority**: 这是缺口 G3 的核心交付——本仓 120 只有方法论三件套，没有任何确定性审计读面；没有引擎，声明事实与接线都无从消费。

**Independent Test**: 在 fixture 工作区构造合法与各类缺陷声明，分别运行 [[STR-001]] 的文本与 `--json` 形态，断言声明清单、finding 集合、budget 读数、退出码、确定性与 help/version/未声明选项语义；以只读探针确认无任何写盘。

**Acceptance Scenarios**:

1. **Given** 一个含合法声明（pointer 与 inline）的 fixture 工作区，**When** 用 `--workspace-root <fixture> --json` 运行引擎两次，**Then** 两次输出逐字节相同，载荷含 `workspace_root` / `families` / `scanned` / `declarations` / `findings` / `budget` / `exceptions` / `unreadable` / `not_observable` / `exit_scope`，退出码按 finding 有无取 0 或 1（承载：FR-003、FR-009；SC-001）。
2. **Given** 分别构造十类 finding 的缺陷 fixture（非法声明、站点标题不可解析、owner 指针悬空、强调声明不完整 / 漂移、未声明重复、第二 owner、双内联冲突、预算超限、不可读载体），**When** 运行引擎，**Then** 对应标签逐类触发且带 `path` / `line` / `message` / `identity`，finding 按 `(path, line, label)` 排序（承载：FR-005、FR-006、FR-007；SC-003）。
3. **Given** 未声明选项（含 `--` 之后的未声明选项）、不存在的 `--workspace-root` 目录、缺失或损坏的声明事实，**When** 调用引擎，**Then** 退出 2 且不输出读数；`-h` / `--help` 零副作用应答，`--version` 单行身份，引擎不写任何文件（含字节码缓存）（承载：FR-003、FR-010；SC-001）。
4. **Given** 一个不可读载体与若干可读 finding 并存，**When** 运行引擎，**Then** 退出 3、findings 仍完整打印、`unreadable-carrier` 与不可读清单可见，文本形态包含五条 `not_observable` 与「声明缺席既非遵从也非缺陷」陈述（承载：FR-006、FR-009；SC-001、SC-003）。
5. **Given** framework-source 根与 runtime 根并存（或仅 runtime 根存在），**When** 引擎解析扫描面，**Then** 按 [[STR-003]] 规则选边扫描（源根存在时遮蔽 runtime 根；仅无任何源族时读 instruction 面），根列表只来自 [[STR-004]] 事实（承载：FR-004、FR-012；SC-001、SC-002）。

---

### User Story 2 - 四份 pinning 声明事实落声明层并成为唯一机器值域 owner (Priority: P1)

把 ai-harness 的四份声明事实移植到本仓声明层（[[STR-005]]、[[STR-006]]、[[STR-007]]、[[STR-004]]），在 `shared/declarations/contract.yaml` 登记为 append-only 条目，经 `scripts/python/declaration_reader.py` 读取；封闭值域（声明种类 2 值、声明形态 2 值、finding 标签 10 值）与扫描面（3 个族、instruction 面、3 条排除、5 条不可观测面）由事实单一拥有，引擎不得在内嵌常量或散文里再复制一份。

**Why this priority**: 审计引擎的扫描面与所有封闭值域都必须有唯一机器可读 owner；没有事实，引擎的根列表与标签校验就没有可判定来源，也违背 OSOT。

**Independent Test**: 经 `declaration_reader` 读取四份事实并断言字段与成员；在缺事实 / 损坏事实 / 事实与引擎期望漂移三种 fixture 下断言引擎退出 2 或守卫转红；改变事实成员验证引擎读数随事实变化（单一 owner）。

**Acceptance Scenarios**:

1. **Given** 四份事实文件与 `contract.yaml` 登记在位，**When** 通过 `declaration_reader.py` 读取，**Then** 每份事实具备 `fact` / `kind` / `statement` / `consumers` / `former_carriers` 必填键，成员与端口值域一致（`pin` / `emphasis`；`pointer` / `inline`；10 个标签；扫描面 `rule` = [[STR-003]]、3 族、instruction 面 `.specify/instructions.md`、3 条排除、5 条 `non_observable`）（承载：FR-011、FR-012；SC-002）。
2. **Given** 某份事实缺失、格式损坏、结构不合（如 `rule` 非 [[STR-003]]、`non_observable` 不足 5 条）或引擎发出的标签不在事实成员内，**When** 启动引擎或运行守卫，**Then** 引擎退出 2（输入错误，绝不降级为 finding 或静默默认），守卫转红（含反例样本）（承载：FR-011、FR-012；SC-002）。
3. **Given** 一个 skills 载体的 inline 钉住且既有预算 owner 判定超预算（退出 10），**When** 运行引擎，**Then** budget 读数记 `over-budget`，无 `exception` 字段时发 `budget-exceeded` finding，带 `exception` 时进入 `exceptions` 输出类（含 identity 与 reason）而不发 finding；instruction 面按 [[STR-008]] 节字节上限判定；shared 族读数 `not-evaluable`（承载：FR-008；SC-004）。
4. **Given** 事实成员被修改，**When** 运行漂移守卫，**Then** 以事实为唯一机器 owner 的期望表按事实重算并判绿；把事实值改回不合法值则守卫转红（反例样本）（承载：FR-011；SC-002）。

---

### User Story 3 - 120 owner 页成为审计语法与语义的唯一定义点，两传感器边界保持 (Priority: P1)

在既有 120 载体族（`shared/definitions/pinning-definitions.md`、`shared/guidelines/pinning-guidelines.md`、`shared/patterns/pinning-pattern.md`）内补全 pin audit 的语义面：inline 声明语法与键集、locator 形态、声明种类 / 声明形态含义、主题身份与强调组规则、10 个 finding 标签的含义、静态披露传感器与 prompt-adherence（109）运行时读数的边界与诚实声明；显式区分审计的「声明形态」轴（`pointer` / `inline`）与 120 既有的四成员「钉形态」闭集，不改写既有闭集、计量单位与 109 的 owner / 引擎 / 事实。

**Why this priority**: 没有 owner 页的语义定义，声明事实只是孤立的机器值域，审计声明无从撰写；同时 120 已有闭集与守卫必须不被审计端口破坏（OSOT / 边界）。

**Independent Test**: 在 owner 页定位声明语法、键集、locator、主题身份、标签含义与两轴区分句；对比基线断言 120 既有三张闭集表与计量单位不变（或按 120 契约同批更新且相对冻结基线零新增失败）；对比 109 owner / 引擎 / 五份事实字节差异为零；检索无第二套注册表 / 存储 / 状态域 / 新命令。

**Acceptance Scenarios**:

1. **Given** `shared/definitions/pinning-definitions.md`，**When** 查找声明块语法、键集与必填键、locator 形态、主题身份规则、强调组语义、10 个 finding 标签含义与五条不可观测面，**Then** 全部在 owner 页有唯一定义点，事实与引擎以指针或命名引用它（承载：FR-013；SC-005）。
2. **Given** owner 页既有的三张封闭集表（层令牌、钉形态、反模式）与计量单位声明，**When** 对比改动前后，**Then** 四成员钉形态闭集与计量单位未被重定义；新增的「声明形态」轴被显式标注为与钉形态不同轴；受影响守卫同批更新且不削弱（承载：FR-013、FR-014；SC-005）。
3. **Given** `shared/definitions/prompt-adherence-definitions.md`、`scripts/python/prompt-adherence.py` 与 5 份 `prompt-adherence-*.yaml`，**When** 对比基线，**Then** 字节差异为零（若确需互引则至多一条指针行）；审计输出声明运行时遵从读数不在其可观测面内，「声明缺席既非遵从也非缺陷」在文本输出中出现；不存在第二注册表、持久存储、评分器或 pin 生命周期状态域，也不新增 `/speckit.*` 命令或守护进程（承载：FR-002、FR-014；SC-005）。

---

### User Story 4 - 必要接线：plan 作者侧、implement 消费侧与双身份分发 (Priority: P2)

在既有命令模板内做最小接线：`templates/commands/plan.md` 增加作者侧 pin 声明指引（非阻断、指针至 120 owner 文档）；`templates/commands/implement.md` 增加消费侧收尾运行审计的指引（树中存在声明时运行一次，findings / exceptions 作为非阻断披露事实；退出 3 如实报告为不可读，绝不读为 clean）；`framework-map.md` 登记新引擎与事实行；框架源经既有镜像 / 副本机制分发到 `.specify/`、各工具命令副本与 fresh-init 项目。

**Why this priority**: 端口若没有接线就只是孤立脚本；但接线必须是既有命令内的非阻断指针，不改变命令语义、不新增命令。

**Independent Test**: 检查两个命令模板的接线行与 per-tool 副本；运行镜像 / 副本 `--check` 与 fresh-init fixture 断言产物在位；`framework-map.md` 新行路径可解析。

**Acceptance Scenarios**:

1. **Given** `templates/commands/plan.md`，**When** 读取接线行，**Then** 它在既有步骤内以非阻断指针指向 120 owner 文档与声明形态，说明 plan 是其点名的契约内联块 / 钉住标题的 pinning artifact；per-tool 命令副本经 `regen-command-copies.py` 再生且零漂移（承载：FR-015；SC-006）。
2. **Given** `templates/commands/implement.md`，**When** 读取接线行，**Then** 收尾步骤在树携带 pin 声明时运行 [[STR-001]] 一次，把 findings / exceptions 作为非阻断披露事实带入收尾报告，并把退出 3 的不可读载体如实报告（绝不读为 clean），不自动修复、不阻断；per-tool 副本零漂移（承载：FR-016；SC-006）。
3. **Given** 框架源改动落地，**When** 运行 `scripts/python/sync-mirrors.py --check` 与 fresh-init fixture，**Then** 触达镜像零漂移（镜像由生成器产出、不手改），fresh 项目收到引擎、四份事实与更新后的 owner 文档与命令副本；`shared/definitions/framework-map.md` 的引擎与事实行路径可解析（承载：FR-017；SC-006）。

---

### User Story 5 - 确定性守卫、既有守卫不回退与写作合规 (Priority: P2)

新守卫覆盖引擎行为、四份事实、owner 页语义与接线 / 分发，每项检查带反例样本（red-first 语义）；既有 pinning 守卫与相关套件不削弱、相对冻结基线零新增失败；全部经唯一测试入口 `scripts/bash/run-tests.sh` 运行，离线确定性；新增 / 修改正文遵守双语、面向读者与 closed-set-claims 写作纪律。

**Why this priority**: 没有确定性守卫，审计行为与边界都无法回归；既有 pinning 闭集 / 计量单位 / 字节上限守卫必须同趟协同。

**Independent Test**: 经 `run-tests.sh` 运行新增与既有相关测试模块，逐项红 / 绿断言与基线差集；`script-interface-check.py` 零新增违规；抽查正文写作纪律。

**Acceptance Scenarios**:

1. **Given** 新守卫模块，**When** 经 `scripts/bash/run-tests.sh` 运行，**Then** 每项检查有红 fixture（缺陷行为触发失败）与绿 fixture，含反例样本；测试离线、确定性；失败名相对冻结基线 `comm -13` 为空（承载：FR-019；SC-007）。
2. **Given** 既有 pinning 守卫与相关模块，**When** 定向运行，**Then** 仅按结构扩展更新必要断言且不削弱，既有闭集 / 计量单位 / 字节预算断言保持；`scripts/python/script-interface-check.py` 对新增 [[STR-001]] 零新增违规（承载：FR-018、FR-019；SC-007）。
3. **Given** 相对基线提交的变更集，**When** 与 plan 声明的允许产物集比对，**Then** 允许集之外逐字节一致；无新增第三方依赖（仅 CPython 标准库）；正文满足双语表述与面向读者理解纪律；包含性声明满足 closed-set-claims 五要件（承载：FR-002、FR-018；SC-009）。

---

### User Story 6 - 委托原文逐字承载与阶段证据闭合 (Priority: P3)

`requirements.md` 的 `**Input**` 逐字承载派发简报 §1.1 的委托原文；本阶段证据文件与 E3 stage-status 行按约定落盘；已知摩擦（不运行 `create-new-requirements.sh`）如实记录。

**Why this priority**: 委托保真是宪法 XXV 义务与阶段门输入；证据与 E3 是阶段推进的记录面。

**Independent Test**: 逐字符比对 Input 与 brief 原文；检查 `test-evidence/` 六份文件与 `requirements.jsonl` 六字段。

**Acceptance Scenarios**:

1. **Given** `requirements.md` 的 `**Input**` 行与派发简报 §1.1，**When** 逐字符比对，**Then** 引文与原文完全一致（原语言与标点不变），比对记录落 `test-evidence/verbatim-check.txt`（承载：FR-001；SC-008）。
2. **Given** 本阶段产出的证据目录，**When** 检查 `flow-class-lookup.txt` / `requirements-validator.txt` / `pre-analyze.txt` / `verbatim-check.txt` / `measurements-2026-12-18.txt` / `requirements.jsonl`，**Then** 六项齐备，E3 行含 `stage` / `row_type` / `status` / `selection_basis` / `changed_paths` / `evidence_ptr` 且 `status=not-run-docs-only`、`stage_base=3ee961a171565325fbab611b25f612746aa9c0ed`（承载：FR-020；SC-010）。
3. **Given** 本阶段变更集，**When** 对照 feature base 与允许产物类，**Then** 仅有声明的规格 / 注册 / 详情 / 证据文档变化，未改框架源、未跑测试套件，已知摩擦记录在案（承载：FR-020；SC-009、SC-010）。

### Edge Cases

- **未闭合声明块**：首行 `<!-- pin` 之后直到 EOF 无 `-->` → 该块记 `invalid-declaration`（未闭合），扫描在该块终止处收束。
- **围栏代码块内的标记**：围栏（` ``` ` / `~~~`）内的 `<!-- pin` 行不是声明，样例块不得被审计识别为真实声明。
- **块内空白行 / 未知键 / 重复键 / 空值 / 缺必填键**：逐项构成 `invalid-declaration` 的违规描述（同块合并为一条 finding，消息列出全部违规）；`kind` / `form` 取值超出事实域同样归 `invalid-declaration`。
- **键间约束**：`form: pointer` 缺 `owner` → 违规；`kind: pin` 带 `sites` → 违规；`kind: emphasis` 缺 `sites` / `sites` 少于 2 项 / 含空项 → 违规；`priority` 非整数 → 违规（键间约束违规归 `invalid-declaration`）。主 `site` 不在 `sites` 中 → `emphasis-incomplete`（FR-007），不计入键间约束违规。
- **声明邻近性**：声明块最近的非空非注释行必须是其 `site` 点名的标题（标题文本相等），且声明所在载体路径等于 site 路径；不满足 → `invalid-declaration`（不误报为 stale）。
- **locator 形态**：`path#Heading` 缺 `#`、缺 path 或标题为空、目标文件不存在、标题在目标文本中出现次数 ≠ 1 → 不可解析；site 不可解析 → `stale-pin`，owner 不可解析 → `dangling-pointer`。
- **不可读载体 / 不可读目标**：读取失败（OSError / UnicodeDecodeError）→ `unreadable-carrier`（path 与 reason 可见）且退出码 3；同时存在 findings 时 findings 仍全量打印，退出 3 优先于 1，绝不报告为零 finding 或 clean。
- **主题身份**：存在 `owner` 时主题身份 = owner 目标；否则 = 逐字 `theme` 文本。同一身份组内多于一条 `emphasis` → 额外者报 `emphasis-incomplete`；列出的站点无 pin 声明 → `emphasis-incomplete`；列出站点声明身份或逐字 `theme` 与强调声明不一致 → `emphasis-drift`；组内未列出成员 → `undeclared-duplicate`；无强调声明且 ≥2 个不同站点各持 pin → 每个成员报 `undeclared-duplicate`。
- **第二 owner**：同一逐字 `theme` 的 pin 声明归并后出现 ≥2 个不同 `owner` 权威 → `second-owner`（报在首个成员）。
- **双内联冲突**：同一站点 ≥2 条 `form: inline` 的 pin 且非「全部 priority 非空且互不相同」→ `double-inline-conflict`。
- **预算读数边界**：`skills` 族载体委派既有 `skill-shape.py`（退出 10 → `over-budget`、0 → `within-budget`、其余 → `not-evaluable`）；`instruction` 面取声明行之前最近的 `## ` 节并解析 [[STR-008]]：`N B` 上限，缺上限/无节/不可读 → `not-evaluable`；`shared` 族 → `not-evaluable`。超预算载体只要有一条 inline 声明带 `exception` 即进入 `exceptions`（identity + reason）而不发 finding；无例外才发 `budget-exceeded`（报在首个 inline）。
- **`--workspace-root` 与默认工作区**：缺省取宿主引擎所在仓库根；显式路径必须是已存在目录，否则退出 2；`--workspace-root=` 形式合法；`--` 后的未声明选项同样退出 2。
- **声明事实失配 / 缺失**：事实缺失、不可解析、必填键缺失、`rule` 非 [[STR-003]]、`families` 为空、`non_observable` 不是 5 条、或事实成员与引擎发出的条件集失配 → 退出 2（输入错误，不是 finding）。
- **重复运行确定性**：同一工作树两次运行输出逐字节相同；declarations 按 `(path, line)`、findings 按 `(path, line, label)`、exceptions 按 `(path, line)`、unreadable 按路径排序。
- **缺席语义**：没有任何 pin 声明的工作区输出 `declarations: 0 / findings: 0`、退出 0，且文本输出明示「声明缺席既非遵从也非缺陷」；不得把缺席读为遵从或缺陷。

## Requirements *(mandatory)*

### Functional Requirements

#### 委托承载与范围（US3 / US5 / US6）

- **FR-001**: 本规格的 `**Input**` 字段 MUST 逐字承载派发简报 §1.1 的委托原文（原语言、原标点、原空格，不增删改、不翻译、不概括）：`和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏.`；任何对委托的转述 MUST 遵守 Commission Fidelity（宪法 XXV，owner `shared/definitions/commission-fidelity-definitions.md`）。**可复算判据**：`**Input**` 引号内文本是简报 §1.1 原文字符串的逐字符子串（SC-008）。
- **FR-002**: 本特性的范围 MUST 限定为「把 pin audit 的审计必需机械面补进本仓 Feature 120 既有载体族」：只读确定性审计引擎、四份声明事实、120 owner 页的声明语法 / 语义补全、既有命令与分发面的必要接线、确定性守卫；MUST NOT 引入第二套钉住机制 / 存储 / 注册表 / 评分器，MUST NOT 新增 `/speckit.*` 命令、守护进程或后台服务，MUST NOT 改写既有 spec 目录（129 及更早）与既有 120 闭集成员，MUST NOT 观测或推断运行时遵从度（归 prompt-adherence），且审计为建议性、非阻断（findings / exceptions 只披露）。**可复算判据**：变更集范围审计与结构化搜索无新增机制；SC-005、SC-009 可判定。

#### 只读确定性审计引擎（US1）

- **FR-003**: 框架源 MUST 提供一个单一、只读、确定性的审计入口 [[STR-001]]（由 `scripts/python/sync-mirrors.py` 的 strict 对镜像到 `.specify/scripts/python/`，不手改镜像）；CLI 选项集合为 `--workspace-root PATH`（缺省经既有 `declaration_reader.find_repo(<引擎文件路径>)` 解析宿主仓库根：框架源形态返回仓库根，返回值名为 `.specify` 时改取其 parent；显式值必须是已存在目录）与 `--json`（机器可读载荷），另有既有 helper 的 `-h` / `--help` 与 `--version`；任何未声明选项（含裸 `--` 之后的选项）MUST 在读取任何输入前被拒绝并以退出 2 结束；引擎 MUST 零写盘（含禁用字节码缓存）、零网络、无持久索引 / 缓存 / 锁，只读取本地文件。**可复算判据**：CLI 探针与只读文件系统探针（SC-001）。
- **FR-004**: 引擎的扫描面 MUST 仅从 [[STR-004]] 事实解析，不在引擎内持有根列表：按 [[STR-003]] 规则，当某个族的 framework-source 根（`skills` / `templates` / `shared`）存在时选源根并遮蔽其 runtime 对应根（`.specify/skills` / `.specify/templates` / `.specify/shared`），否则取存在的 runtime 根；仅当没有任何 framework-source 族目录存在时，才把 instruction 面（`.specify/instructions.md`）纳入扫描；扫描对象为选中根下全部 Markdown 载体（按路径排序）；排除项（机器再生成镜像副本、测试载体与夹具、spec 目录下的 dated 记录）由扫描面事实声明并在构造上不落入扫描面。**可复算判据**：源 / runtime 两形态目录 fixture 的 roots 与 scanned 读数（SC-001、SC-002）。
- **FR-005**: 内联声明语法 MUST 为 HTML 注释块：首行逐字 [[STR-002]]、末行逐字 `-->`（位于围栏代码块外的顶层行）；块内每行一条 `key: value`；允许键封闭集为 `kind` / `form` / `site` / `sites` / `owner` / `theme` / `consumer` / `reason` / `review` / `exception` / `priority`，必填键为 `kind` / `form` / `site` / `theme` / `consumer` / `reason` / `review`；键间约束：`kind` 与 `form` 必须是事实域成员，`form: pointer` 必须带 `owner`，`kind: pin` 禁止 `sites`，`kind: emphasis` 必须带 `sites`（以 `|` 分隔且 ≥2 项、无空项），`priority` 必须为整数；主 `site` 是否在 `sites` 内归 FR-007 强调组规则判定（越界记 `emphasis-incomplete`，不属此处键间约束违规）；任何违规（含未闭合块、块内空白行、未知键、重复键、空值、缺必填键、键间约束）MUST 合并为一条 `invalid-declaration` finding（消息列出全部违规）；声明块紧接着的命名标题（最近的非空非注释行的标题文本）必须等于 `site` 的标题且声明所在载体路径等于 `site` 路径，否则同样记 `invalid-declaration`。**可复算判据**：声明语法 fixture 矩阵逐条触发 / 不触发指定 finding（SC-003）。
- **FR-006**: locator 解析 MUST 采用 `path#Heading` 形态（path 与标题都非空）；目标文件必须存在且标题文本在目标文件中恰出现一次；站点 locator 不可解析 → `stale-pin`；`owner` locator 不可解析 → `dangling-pointer`；载体或目标不可读（OSError / UnicodeDecodeError）→ `unreadable-carrier`（带 path 与 reason）且退出码 3——不可读绝不报告为零 finding，findings 仍完整打印，退出 3 优先于退出 1。**可复算判据**：locator / 不可读 fixture（SC-003）。
- **FR-007**: 强调组与主题身份判定 MUST 保持与 ai-harness 审计语义一致：主题身份 = 存在 `owner` 时为 owner 目标，否则为逐字 `theme` 文本；按主题身份分组后：同一身份组内第二条及以后的 `emphasis` → `emphasis-incomplete`；主站点不在其 `sites` 内 → `emphasis-incomplete`；`sites` 列出的站点无 pin 声明 → `emphasis-incomplete`；列出站点的 pin 声明身份或逐字 `theme` 与强调声明不一致 → `emphasis-drift`；组内未列出的 pin 成员 → `undeclared-duplicate`；组内无强调声明且 ≥2 个不同站点各持 pin → 每个成员 `undeclared-duplicate`；同一逐字 `theme` 的 pin 声明出现 ≥2 个不同 `owner` 权威 → `second-owner`；同一站点 ≥2 条 `form: inline` 的 pin 声明且非「priority 全部非空且两两不同」→ `double-inline-conflict`。**可复算判据**：各标签的红 / 绿 fixture（SC-003）。
- **FR-008**: 预算读数 MUST 委派既有 owner 与既有节上限：仅 `form: inline` 的 pin 声明计入载体预算；`skills` 族载体调用既有 `skills/external/improve-skills/scripts/skill-shape.py`（退出 10 → `over-budget`，0 → `within-budget`，其余或 owner 缺失 → `not-evaluable`）；`instruction` 面取声明行之前最近的 `## ` 节，在该节内解析 [[STR-008]] 的 `N B` 上限并与节字节数比较（`over-budget` / `within-budget` / `not-evaluable`）；`shared` 族载体读数 `not-evaluable`；超预算载体若无任何带 `exception` 的 inline 声明 → `budget-exceeded` finding（报在首个 inline 声明）；若有 `exception` → 每条带例外的声明进入 `exceptions` 输出类（identity + reason，可见于读数）而不发 finding；MUST NOT 另建例外注册表，MUST NOT 静默放行超预算。**可复算判据**：skills / instruction / shared 三类 budget fixture 与 exception fixture（SC-004）。
- **FR-009**: 输出、确定性与退出码语义 MUST 固定：finding 形如 `{label, path, line, message, identity}` 且 `label` 必须属于事实域（每个发出的标签都按事实校验）；JSON 载荷顶层键为 `workspace_root` / `families` / `scanned` / `declarations`（每条含 `path` / `line` / `site` / `kind` / `form`）/ `findings` / `budget`（`path` / `kind` / `reading`）/ `exceptions`（`identity` / `reason`）/ `unreadable`（`path` / `reason`）/ `not_observable` / `exit_scope`；文本形态含 scope、declarations、findings、budget、exceptions、unreadable、`not observable` 清单与缺席陈述（「声明缺席既非遵从也非缺陷；本审计只观测交付面」）；声明按 `(path, line)`、findings 按 `(path, line, label)`、exceptions 按 `(path, line)`、unreadable 按路径排序，同一工作树两次运行输出逐字节相同；退出码 0 干净（exceptions 仍可呈现）/ 1 至少一条 finding / 2 用法或输入错误（未声明选项、缺失 workspace、缺失或不可用的声明事实）/ 3 至少一个不可读载体（findings 仍打印并优先于 1）。**可复算判据**：输出 schema / 排序 / 双跑一致 / 四态退出码 fixture（SC-001、SC-003）。
- **FR-010**: 引擎 MUST 满足 Script Interface Contract（owner `shared/definitions/script-interface-definitions.md`）：`-h` / `--help` 零副作用应答；`--version` 单行身份（运行时读框架版本，与既有 `script_interface_cli.py` 行为一致）；未声明选项非零退出（退出 2）；脚本在 `scripts/python/script-interface-check.py` 下零新增违规。**可复算判据**：接口契约守卫输出（SC-001、SC-007）。

#### Pin 声明事实（US2）

- **FR-011**: 四份声明事实 MUST 落 `shared/declarations/facts/` 并在 `shared/declarations/contract.yaml` 的事实登记块中追加登记：[[STR-005]]（closed-set：`pin`、`emphasis`）、[[STR-006]]（closed-set：`pointer`、`inline`；pointer 携带 owner 目标，inline 在裁决点携带被钉文本）、[[STR-007]]（closed-set：10 个 finding 标签：`invalid-declaration`、`dangling-pointer`、`emphasis-incomplete`、`emphasis-drift`、`undeclared-duplicate`、`second-owner`、`stale-pin`、`double-inline-conflict`、`budget-exceeded`、`unreadable-carrier`）与 [[STR-004]]（mapping，见 FR-012）；每份事实 MUST 带必填键 `fact` / `kind` / `statement` / `consumers`（消费者为 [[STR-001]]）/ `former_carriers`，经 `scripts/python/declaration_reader.py` 读取；事实是这些值域与扫描面的唯一机器 owner——引擎读取事实成员并校验每个发出的标签，不得在代码或散文里另立一份同值域副本；任何事实缺失、损坏、结构不合或与引擎条件集失配 MUST 为输入错误（退出 2），绝不降级为 finding 或静默默认。**可复算判据**：`declaration_reader` 读取断言、缺 / 坏 / 失配事实的退出 2 读数与反例守卫（SC-002）。
- **FR-012**: [[STR-004]] 事实 MUST 为 `kind: mapping`，`statement` 携带：`rule` = [[STR-003]]；`families` 三项（`skills` → source `skills` / runtime `.specify/skills`；`templates` → source `templates` / runtime `.specify/templates`；`shared` → source `shared` / runtime `.specify/shared`）；`instruction_surface` = `.specify/instructions.md`；`exclusions` 至少三项（扫描源的机器再生成镜像副本、测试载体与夹具、spec 目录下的 dated 记录）；`non_observable` 恰 5 条（某段文本是否本应被钉住；某条钉住是否改善运行时遵守；运行时遵守读数本身（归 prompt-adherence 引擎）；某条钉住的理由是否成立；强调是否改善注意力）。引擎启动 MUST 校验这些结构（缺键、规则不符、族为空、`non_observable` 不足 5 条即退出 2）。**可复算判据**：事实字段断言 + 结构破坏的反例（SC-002）。

#### Owner 语义与两传感器边界（US3）

- **FR-013**: 本仓 120 owner 页 `shared/definitions/pinning-definitions.md` MUST 成为 pin audit 语义的唯一定义点，至少成文：内联声明块语法与键集 / 必填键 / 键间约束、`path#Heading` locator 形态与解析规则、声明种类（`pin` / `emphasis`）与声明形态（`pointer` / `inline`）的含义、主题身份与强调组判定语义、10 个 finding 标签各自的含义与触发条件、扫描面与五条不可观测面的诚实边界；owner 页 MUST 显式区分「声明形态」轴（来自 [[STR-006]] 的 `pointer` / `inline`）与既有「钉形态（Pin Forms）」四成员闭集（`pointer` / `contract-line` / `executable-pin` / `regenerated-copy`）不是同一轴，MUST NOT 重定义既有三张闭集表及其计量单位；若 owner 页新增表或节影响既有计量 / 字节 / 表头守卫，相关守卫 MUST 在同一变更中更新且不削弱；`pinning-guidelines.md` 与 `pinning-pattern.md` 只按指针引用，不复制定义；任何其他位置 MUST 以路径 / 命名指针引用，不产生第二份功能定义。**可复算判据**：owner 页定位检索 + 既有闭集 / 计量守卫（SC-005）。
- **FR-014**: 两传感器边界与诚实纪律 MUST 保持：pin audit 只是静态披露（交付面）传感器——声明存在性、可解析性、站点完整性、预算；它 MUST NOT 观测或表述运行时是否遵守规则（运行时读数归 `shared/definitions/prompt-adherence-definitions.md` 的 prompt-adherence 引擎），MUST NOT 存在第二注册表 / 持久存储 / 评分器 / 排名，MUST NOT 引入 pin 生命周期状态域（陈旧及其他缺陷一律投影为 finding，不留存状态）；「声明缺席既非遵从也非缺陷」MUST 出现在文本输出与 owner 页；prompt-adherence 的 owner 文档、引擎与 5 份事实 MUST NOT 被修改（若确需互引，至多一条指针行；否则字节差异为零）。**可复算判据**：基线字节差 + 输出字段与文本断言（SC-005）。

#### 必要接线、双身份分发与写作合规（US4 / US5）

- **FR-015**: 作者侧接线 MUST 落在既有命令模板 `templates/commands/plan.md` 内（非阻断、指针形态），锚点为 `## Skill Delegation` 节内 `**Outputs**` 条目之后的 `- **Pinning (author side)**:` 指针条目（与 ai-harness 同位）：当 plan 强制一个契约内联块或指定一个被钉住的标题时，按 120 owner 文档记录的声明形态写下 pin 声明，并把 plan 作为该块的 pinning artifact；接线行 MUST NOT 复制 owner 判据；每工具命令副本 MUST 由 `scripts/python/regen-command-copies.py` 再生（零漂移、不手改）。**可复算判据**：模板接线行定位 + 副本 `--check`（SC-006）。
- **FR-016**: 消费侧接线 MUST 落在既有命令模板 `templates/commands/implement.md` 内（非阻断），锚点为 `## Skill Delegation` 节内 `**Outputs**` 条目之后的 `- **Pinning (consumer side)**:` 指针条目（与 ai-harness 同位）：收尾时当树携带 pin 声明，运行 [[STR-001]] 一次（`--workspace-root <repo>` 形态），把 findings 与 exceptions 作为已披露的非阻断事实带入收尾报告；退出 3 的不可读载体 MUST 如实报告为不可读（绝不读为 clean）；MUST NOT 自动修复、MUST NOT 把 findings 作为阻断门；命令副本同样由 `regen-command-copies.py` 再生。**可复算判据**：模板接线行定位 + 副本 `--check`（SC-006）。
- **FR-017**: 分发与双身份 MUST 走既有通道：所有框架源改动先落 `shared/` / `scripts/` / `templates/`（按需 `skills/`），`.specify/` 运行时镜像 MUST 由 `scripts/python/sync-mirrors.py` 生成且 `--check` 零漂移（不得手改镜像）；命令模板变更经 `regen-command-copies.py` 再生全部 per-tool 副本；`shared/definitions/framework-map.md` MUST 以指针行登记新引擎、四份事实与 owner 页变更（路径可解析）；fresh `specify init` 项目 MUST 经既有资产复制收到引擎、四份事实、更新后的 owner 文档与命令副本。**可复算判据**：`--check` 读数、fresh-init fixture 产物清单与 framework-map 路径解析（SC-006）。
- **FR-018**: 写作与依赖纪律 MUST 满足：新增 / 修改的规范正文遵守 Bilingual Expression（定义处核心概念与标题双语）、User-Facing Comprehension 与 Closed-Set Claims（包含性 / 稳定性声明按五要件书写）；仅依赖 CPython 标准库与既有仓内 helper，不新增第三方依赖，保持 `pyproject.toml` 的 `requires-python = ">=3.8"` 兼容；既有 120 闭集、prompt-adherence 与无关 owner 页正文不被改写；既有测试断言不得削弱（仅允许按新结构同趟更新并披露）。**可复算判据**：变更集审计、写作抽查与既有守卫输出（SC-007、SC-009）。

#### 守卫、测试与阶段证据（US5 / US6）

- **FR-019**: 确定性守卫 MUST 覆盖全部新增行为并带反例样本（每项检查均有红 fixture 与绿 fixture）：引擎（声明语法、locator、强调组、第二 owner、双内联冲突、预算委派与 exception、四态退出码与优先级、双跑一致、只读零写盘、help / version / 未声明选项、事实缺失 / 损坏退出 2、[[STR-003]] 选边）、四份事实（登记、必填键、成员与引擎漂移）、owner 页（语法 / 边界 / 既有闭集不回退）、接线与分发（模板指针、命令副本、镜像零漂移、framework-map、fresh-init）；全部经唯一测试入口 `scripts/bash/run-tests.sh` 运行、离线确定性；失败名相对冻结基线 `comm -13` 为空（基线在 implement 起点槽位冻结）；新增脚本在 `script-interface-check.py` 下零新增违规。**可复算判据**：守卫测试输出与基线差集读数（SC-007）。
- **FR-020**: requirements 阶段 MUST 落盘并留痕：就地填写的 `requirements.md`、质量清单 `.specify/specs/132-pinning-audit/checklists/requirements.md`、Feature 132 未绑定注册行（`.specify/features.md`，`**Total Features**` 与数据行同趟编辑）与详情文件 `.specify/features/132-pinning-audit.md`（Status 保持 `Draft`，绑定留 clarify 解析）、以及 `test-evidence/` 六项证据（`flow-class-lookup.txt`、`requirements-validator.txt`、`pre-analyze.txt`、`verbatim-check.txt`、`measurements-2026-12-18.txt`、`requirements.jsonl` 的 E3 `stage-status` 行：六字段、`status=not-run-docs-only`、`selection_basis` 说明 targeted-set-v1 + `stage_base=3ee961a171565325fbab611b25f612746aa9c0ed` 且仅文档面变化）；不运行 `scripts/bash/create-new-requirements.sh` 的已知摩擦 MUST 记入证据（如 `flow-class-lookup.txt` 旁注或提交说明）；本阶段不跑测试（`status=not-run-docs-only`）。**可复算判据**：文件与字段检查（SC-009、SC-010）。

### 显式排除项（Out of Scope）

- **不搬 ai-harness 文档切分**：不新增 ai-harness 切分的 `pinning.md` 与 `pinning-patterns.md` 两个 guidelines 文件；语义落本仓 120 既有三件套（`shared/definitions/pinning-definitions.md` / `shared/guidelines/pinning-guidelines.md` / `shared/patterns/pinning-pattern.md`），文档组织差异为 skip-by-design（FR-002、FR-013）。
- **不引入第二套钉住机制 / 存储 / 注册表**：无第二登记表、无 pin 生命周期状态域、无持久索引、无例外注册表、无评分器 / 成熟度报告 / 排名（FR-002、FR-014）。
- **不新增命令或服务**：不新增 `/speckit.*` 命令、守护进程、后台服务或调度器；审计只在被显式运行时读取本地文件（FR-002、FR-014）。
- **不观测运行时遵从**：不改 `shared/definitions/prompt-adherence-definitions.md`、`scripts/python/prompt-adherence.py` 与 5 份 `prompt-adherence-*.yaml`（除至多一条互引指针）；静态披露读数与运行时读数互不外推（FR-014）。
- **不重定义既有闭集**：120 的层令牌（7 令牌 / 4 族）、钉形态（4 成员）、反模式（AP-01…AP-05）与计量单位不变；不改写既有 dated 记录与既有 spec 目录（129 及更早）（FR-002、FR-013、FR-018）。
- **不在 requirements 阶段改框架源或跑测试**：实现与测试排在后续阶段；本阶段只改规格 / 注册 / 详情 / 证据文档（FR-020）。
- **不自动修复 / 不设强制门**：findings 与 exceptions 只披露，不自动 unpin、不自动改写载体、不阻断实现；退出码只表达审计读数（FR-008、FR-016）。
- **不新增第三方依赖**：仅 CPython 标准库与既有仓内 helper（FR-018）。

### Key Entities *(include if requirement involves data)*

- **Pin Declaration（钉住声明）**：内联 HTML 注释块 [[STR-002]] … `-->`，键集与必填键见 FR-005；每条声明带载体路径 + 行号身份与 `site`（`path#Heading`）locator。
- **Declaration Kind（声明种类）**：[[STR-005]] 事实所有的封闭两值 `pin` / `emphasis`；`pin` 为单站点声明，`emphasis` 列出同主题的完整 `sites` 全集。
- **Declaration Form（声明形态）**：[[STR-006]] 事实所有的封闭两值 `pointer`（携带 owner 目标）/ `inline`（在裁决点携带被钉文本）；与 120 既有四成员「钉形态」闭集不是同一轴（FR-013）。
- **Theme Identity / Theme Group（主题身份 / 主题组）**：身份 = 存在 `owner` 时为 owner 目标，否则为逐字 `theme`；同身份声明归为一组，由强调组规则判定（FR-007）。
- **Pin Auditor（审计入口）**：[[STR-001]]，只读确定性引擎；读事实、扫描面载体与预算 owner 输出，不写盘、不开网络、不建索引（FR-003…FR-010）。
- **Finding（审计发现）**：`{label, path, line, message, identity}`；`label` ∈ [[STR-007]] 的 10 个封闭值（FR-009、FR-011）。
- **Budget Reading / Exception（预算读数 / 例外）**：`within-budget` / `over-budget` / `not-evaluable` 三值读数与声明自带的 `exception` 字段投影出的例外记录（identity + reason），不设独立注册表（FR-008）。
- **Scan Surface（扫描面）**：[[STR-004]] 事实的 mapping：规则 [[STR-003]]、3 个族、instruction 面、3 条排除、5 条不可观测面（FR-004、FR-012）。
- **Declaration Fact（声明事实）**：`shared/declarations/facts/` 下经 `declaration_reader.py` 读取、在 `contract.yaml` 登记、带必填键的机器声明文件（FR-011）。
- **Audit Reading（审计读数）**：JSON 载荷或文本输出 + `exit_scope` + 退出码 0 / 1 / 2 / 3（FR-009）。

### Assumptions（对开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 委托原文与语言**：派发简报 §1.1 的授权原文即委托，逐字进入 `**Input**`（FR-001）；原文及其语言为 canonical；brief §1.2 的切片说明作为本特性的输入上下文（Overview / 现状锚点），不替代原文；FR / SC 是对委托的可判定解读。
- **A-02 Flow Class 判定理由**：判为 `execution` 类——主交付物是审计引擎（脚本）、四份声明事实（机器可读 YAML）与命令模板接线，验收由机器执行 / 解析 / 消费（退出码、JSON 载荷、finding 集合、事实读取、镜像 `--check`、fresh-init 产物），缺陷以可观测行为差异暴露（basis = behavior-oracle），不是读者面；`Flow Type` 取 `-`（execution 线不细分文档类型）。
- **A-03 特性绑定（clarify 已裁定）**：requirements 阶段 `Related Feature` 保持 `Need clarification`，并已建 Feature 132 注册行 + 详情（Draft）（FR-020）；clarify（2026-12-18）按 Feature Integration Mode A 复扫裁定：绑定既有 **Feature 120 Pinning Methodology（钉住方法论）** 作为其演化规格（evolution spec），Feature 132 行保留为已绑定规格行（Draft），Feature 120 状态保持 `Ready for Review` 不倒退；绑定依据与先例见 § Clarifications › Session 2026-12-18（clarify）。
- **A-04 端口范围与文档切分**：以本仓 120 既有 owner 为准（`shared/definitions/pinning-definitions.md` / `shared/guidelines/pinning-guidelines.md` / `shared/patterns/pinning-pattern.md`），不搬 ai-harness 的 `ai-harness/shared/guidelines/pinning.md` / `ai-harness/shared/guidelines/pinning-patterns.md` 切分与路径（skip-by-design）；审计必需的机械面（inline [[STR-002]] 声明语法、声明种类、声明形态、finding 标签、扫描面）落 owner 页与声明事实（FR-002、FR-013）。
- **A-05 声明形态轴与 120 钉形态闭集**：两轴不同——120「钉形态（Pin Forms）」是放置形态的封闭四成员（`pointer` / `contract-line` / `executable-pin` / `regenerated-copy`，带 rank）；审计声明的 `form` 字段是声明载荷形态的封闭两成员（`pointer` 携带 owner 目标 / `inline` 在裁决点携带被钉文本，来自 [[STR-006]]）。owner 页 MUST 显式区分两轴；不得改写既有四成员闭集与计量单位；clarify（2026-12-18）裁定**改名否决**：保留 ai-harness 同款 slug `pinning-forms`（[[STR-006]]），不改名、不同批改登记，改为在 owner 页以两轴称谓显式消歧（Declaration Form（声明形态）∈ {`pointer`, `inline`} vs Pin Forms（钉形态）四成员）；两处 `pointer` 各按所属轴读取、不互为别名（FR-011、FR-013）。
- **A-06 事实命名与登记**：四份事实 slug 默认沿用 ai-harness 命名（[[STR-005]]、[[STR-006]]、[[STR-007]]、[[STR-004]]），在 `shared/declarations/contract.yaml` 的 append-only 事实登记块各加一行；`consumers` 为 [[STR-001]]；文件以 `fact:` 字段为 slug 真源，经 `scripts/python/declaration_reader.py` 读取；`kind` 取 `closed-set` / `mapping`（落在 `fact_kinds` 封闭集合内）；不得新增第二种值域副本（FR-011）。
- **A-07 引擎载体、CLI 与退出码缺省**：单一只读 stdlib 引擎 [[STR-001]]（沿用 ai-harness 文件名；与既有 `validate-requirements.py` / `declaration_reader.py` / `script_interface_cli.py` 家族并存）；选项 `--workspace-root PATH` / `--json` / `-h` / `--help` / `--version`；缺省根经既有 `declaration_reader.find_repo(<引擎文件路径>)` 解析，返回值名为 `.specify`（镜像形态）时取 parent 为宿主仓库根（clarify 2026-12-18 裁定，与 ai-harness `host_repo` 逻辑同构）；退出码 0 干净 / 1 findings / 2 输入错误 / 3 不可读载体（3 优先于 1）；零写盘（禁用 bytecode 缓存）、零网络、无索引；plan 可细化实现细节但 MUST NOT 改变语义与退出码（FR-003、FR-009、FR-010）。
- **A-08 扫描面适配**：族与 runtime 根取本仓布局（`skills` → `.specify/skills`、`templates` → `.specify/templates`、`shared` → `.specify/shared`），instruction 面 = `.specify/instructions.md`；规则 [[STR-003]]、3 条排除与 5 条 `non_observable` 保持 ai-harness 语义；本仓框架源仓（两顶帽子）中 framework-source 根存在即遮蔽 runtime 根（FR-004、FR-012）。
- **A-09 预算委托 owner**：`skills` 族沿用本仓既有 `skills/external/improve-skills/scripts/skill-shape.py`（退出 10 = 超预算 / 0 = 预算内，实测 422 行）；`instruction` 面按既有节字节上限标记 [[STR-008]] 判定；`shared` 族 `not-evaluable`；预算例外只用声明自身 `exception` 字段，不建例外注册表（FR-008）。
- **A-10 接线点**：作者侧 `templates/commands/plan.md`（记录 pin 声明、plan 作为 pinning artifact）+ 消费侧 `templates/commands/implement.md`（收尾运行一次，findings / exceptions 非阻断披露，退出 3 如实报告）；插入锚点由 clarify（2026-12-18）定：两模板既有 `## Skill Delegation` 节内、`**Outputs**` 条目之后的新增指针条目（与 ai-harness 同位：ah plan.md line 65 / implement.md line 56），具体措辞由 plan 阶段定、锚点不变；不改变命令既有语义、不阻断、不新增命令；per-tool 副本经 `regen-command-copies.py` 再生（FR-015、FR-016）。
- **A-11 零新机制与边界**：不增第二套钉住机制 / 存储 / 注册表 / 评分；不改 prompt-adherence 的 owner / 引擎 / 5 份事实（至多一条互引指针）；不观测规则是否被遵守；缺席既非遵从也非缺陷；无 pin 生命周期状态域（FR-002、FR-014）。
- **A-12 双身份与分发**：框架源先行，`.specify/` 镜像由 `scripts/python/sync-mirrors.py` 生成（scripts strict 对 + shared + templates 对），不手改；命令模板变更再生 per-tool 副本；`framework-map.md` 登记新引擎与事实行；fresh-init fixture 验证分发（FR-017）。
- **A-13 既有守卫与测试边界**：新增守卫红 / 绿逐项成立且经唯一入口 `scripts/bash/run-tests.sh`；既有 pinning 守卫（实测 669 行 / 11 tests 与 1019 行 / 30 tests）若钉住被扩展的结构（owner 页表头 / 字节预算 / 闭集守卫）仅按新行为同趟更新且不削弱；失败名基线在 implement 起点槽位冻结；本阶段不跑测试（FR-019、FR-020）。
- **A-14 阶段纪律与已知摩擦**：本阶段为文档型阶段，E3 `status=not-run-docs-only`，`stage_base=3ee961a171565325fbab611b25f612746aa9c0ed`，changed_paths 仅文档面；按固定身份纪律**不运行** `scripts/bash/create-new-requirements.sh`（branch / worktree / spec 目录由驱动预建，脚本会另推编号或切分支），摩擦记入证据与反馈（FR-020）。
- **A-15 ai-harness 只读证据按实测**：`pin-audit.py` 812 行、四份事实 14 / 22 / 13 / 34 行、ah `pinning.md` 99 行、`pinning-patterns.md` 122 行、ah `pinning-definitions.md` 206 行、ah Feature 108 详情 55 行；ai-harness spec 104 目录**无 `research.md`**（brief §1.2 列举含 research 与实测不符，以实测为准，已记入 `measurements-2026-12-18.txt`）；这些是只读参考，不是运行时依赖。
- **A-16 术语与词汇表**：`Pinning (钉住)` 词条在 `.specify/glossary.md` 已存在（指向 `shared/definitions/pinning-definitions.md`），本特性不重定义该词条；「pin audit」作为审计入口与能力名称沿用 ai-harness 同名用法，不另造术语；若 wrap-up 提议新词条按 glossary 协议处理（本阶段不新增）。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython 与 `pytest` 运行器（守卫收集与执行） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（实测 2026-12-18）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 新增与既有相关守卫经唯一入口运行，失败名相对冻结基线 `comm -13` 为空（SC-007） | FR-019 | EP-004 |
| RS-002 | 脚本接口 helper（`-h`/`--help`、`--version`、未声明选项拒绝） | signed-contract | 本仓既有 helper（只消费，零改动） | `scripts/python/script_interface_cli.py` 在位（642 行，实测 2026-12-18） | `scripts/python/script_interface_cli.py` | 引擎的 help / version / 未声明选项行为与退出 2 契约成立（SC-001、SC-007） | FR-003, FR-010 | EP-002 |
| RS-003 | 声明层读取器（事实加载与校验） | signed-contract | 本仓既有引擎（只消费，零改动） | `scripts/python/declaration_reader.py` 在位（496 行，实测 2026-12-18） | `scripts/python/declaration_reader.py` | 四份事实可读、缺 / 坏 / 失配即退出 2（SC-002） | FR-011, FR-012 | EP-002 |
| RS-004 | 镜像同步（框架源 → `.specify/` 运行时投影） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/sync-mirrors.py` 在位（861 行，实测 2026-12-18） | `scripts/python/sync-mirrors.py` | `--check` 对触达镜像零漂移且逐字节一致（SC-006） | FR-017 | EP-003 |
| RS-005 | 命令副本再生（命令模板 → per-tool 副本） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/regen-command-copies.py` 在位（164 行，实测 2026-12-18） | `scripts/python/regen-command-copies.py` | `--check` 零漂移、副本同步（SC-006） | FR-015, FR-016, FR-017 | EP-003 |
| RS-006 | 预算 owner（skills 载体形状门） | signed-contract | 本仓既有引擎（只消费，零改动） | `skills/external/improve-skills/scripts/skill-shape.py` 在位（422 行；超预算退出 10、否则 0，实测 2026-12-18） | `skills/external/improve-skills/scripts/skill-shape.py` | 退出 10 → `over-budget`、0 → `within-budget`、其余 → `not-evaluable`（SC-004） | FR-008 | EP-002 |
| RS-007 | pin audit 引擎 [[STR-001]]（含镜像） | in-scope | 本特性 | 不适用（仓内脚本交付） | — | 语法 / locator / 强调组 / 预算 / 输出确定性与四态退出码逐项由守卫验证（SC-001、SC-003、SC-004） | FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010 | EP-004 |
| RS-008 | 四份 pin 声明事实与 `contract.yaml` 登记 | in-scope | 本特性 | 不适用（仓内声明层交付） | — | 事实可读、已登记、值域 / 漂移守卫红绿成立（SC-002） | FR-011, FR-012 | EP-001, EP-002 |
| RS-009 | 120 owner 文档补全（definitions / guidelines / pattern） | in-scope | 本特性 | 不适用（仓内共享文档交付） | — | 声明语法 / 语义 / 两轴区分 / 边界成文；既有闭集与计量守卫相对冻结基线零新增失败（SC-005、SC-007） | FR-013, FR-014, FR-018 | EP-001 |
| RS-010 | 命令模板接线、framework-map 与镜像投影 | in-scope | 本特性 | 不适用（仓内模板 / 文档交付） | — | 接线行定位、副本 / 镜像 `--check` 零漂移、map 行可解析（SC-006） | FR-015, FR-016, FR-017 | EP-003, EP-005 |
| RS-011 | 确定性守卫与测试模块（`tests/`） | in-scope | 本特性 | 不适用（仓内测试交付） | — | 红 / 绿用例与反例样本逐项成立、离线确定性、零新增失败（SC-007） | FR-019 | EP-004 |
| RS-012 | `specify init` 分发（引擎 / 事实 / 文档到 fresh 工作区） | signed-contract | 本仓既有 CLI（只消费，零改动） | `src/specify_cli/__init__.py` 在位（实测 2026-12-18） | `src/specify_cli/__init__.py` | fresh init fixture 收到引擎、四份事实与更新文档（SC-006） | FR-017 | EP-005 |

**不占 RS 行的 FR 及可判定的不适用理由**（本段是这些 FR 的「无运行时能力」判据）：FR-001（`**Input**` 逐字文本义务）、FR-002（范围与边界纪律）、FR-020（requirements 阶段制品与证据清单）均不消费任何运行时能力；它们分别由 SC-008、SC-005 / SC-009 与 SC-009 / SC-010 承载。按 owner 的列集语义，这些 FR 不占 RS 行；任何后续把其中之一接到运行时能力上的变更，MUST 同时补一行 RS 并补该行的 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 120 三件套与既有 pinning 守卫在位，可在不破坏既有闭集 / 计量 / 字节守卫的前提下扩展 | § 现状锚点（154 / 44 / 38 行；两守卫模块 669 行 / 11 tests 与 1019 行 / 30 tests；2026-12-18 实测） | verified | — |
| EP-002 | 声明层、脚本接口 helper 与预算 owner 在位且按现状接口可被只读消费 | § 现状锚点（`declaration_reader.py` 496 行；`script_interface_cli.py` 642 行；`skill-shape.py` 422 行、超预算返回 10；2026-12-18 实测） | verified | — |
| EP-003 | 镜像 / 命令副本生成器覆盖触达对子并可 `--check` / `--write` | § 现状锚点（`sync-mirrors.py` 861 行 `MIRROR_PAIRS`；`regen-command-copies.py` 164 行；2026-12-18 实测） | verified | — |
| EP-004 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增守卫，且既有失败名可冻结为名字级基线 | 待 plan / implement 实测收集与基线冻结 | unverified | — |
| EP-005 | `specify init` 的资产复制覆盖 `templates/` / `shared/` / `scripts/` / `skills/` 到 fresh 工作区（含新引擎、事实与更新后的命令副本） | 待 plan 阶段以 fixture 实测复制路径与产物清单 | unverified | — |
| EP-006 | ai-harness 只读参考树在位（引擎、四份事实、owner 文档与 spec 104 目录），可据以端口语义 | § 现状锚点（812 行引擎；14 / 22 / 13 / 34 行事实；spec 104 目录与 4 份合同；2026-12-18 实测） | verified | — |
| EP-007 | 固定身份 worktree / branch / base 已就位，spec 目录由驱动手工 scaffold；`create-new-requirements.sh` 有意不运行 | § 环境与固定身份（branch `132-pinning-audit`；HEAD `244567939`；base `3ee961a17`；requirements.md 234 行 scaffold；2026-12-18 实测） | verified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 指向的既有 Feature 120 pinning-methodology，以及 109 prompt-adherence 的边界关系），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 审计入口 [[STR-001]] 可确定性运行且只读：fixture 上合法声明 → 退出 0（exceptions 仍可呈现）、缺陷 → 退出 1、用法 / 输入错误（未声明选项含 `--` 后、缺失 workspace、缺失 / 损坏事实）→ 退出 2、存在不可读载体 → 退出 3 且 findings 仍打印（3 优先于 1）；`--json` 载荷与文本输出满足 FR-009 的键与节；两次运行逐字节相同；只读探针确认零写盘（无 bytecode 缓存）、零网络、无索引；`-h` / `--help` 零副作用、`--version` 单行、未声明选项被拒（承载：FR-003、FR-009、FR-010；判据：CLI / 输出 / 只读 fixture 断言逐项成立；证据指针：新增引擎守卫测试输出） **Path**: final
- **SC-002**: 四份 pin 声明事实落声明层并成为唯一机器 owner：[[STR-005]]（`pin` / `emphasis`）、[[STR-006]]（`pointer` / `inline`）、[[STR-007]]（10 个标签）与 [[STR-004]]（`rule` = [[STR-003]]、3 族、instruction 面、3 条排除、5 条 `non_observable`）在 `shared/declarations/facts/` 经 `declaration_reader.py` 可读、在 `contract.yaml` 已登记、必填键齐全；缺 / 坏 / 失配事实 → 退出 2，标签不在事实域 → 拒绝；事实成员修改后守卫按事实复算（反例转红）（承载：FR-011、FR-012；判据：`declaration_reader` 读数 + 退出 2 探针 + 漂移守卫红绿；证据指针：新增事实 / 引擎守卫测试输出） **Path**: final
- **SC-003**: 声明语法、locator 与 finding 语义矩阵成立：十类 finding（`invalid-declaration` / `stale-pin` / `dangling-pointer` / `emphasis-incomplete` / `emphasis-drift` / `undeclared-duplicate` / `second-owner` / `double-inline-conflict` / `budget-exceeded` / `unreadable-carrier`）逐类在红 fixture 上触发且带 `path` / `line` / `message` / `identity`，绿 fixture 零 finding；[[STR-002]] 声明块键集 / 必填键 / 邻接性规则、`path#Heading` locator 精确性（标题恰出现一次）、主题身份与强调组规则、排序规则均逐项断言（承载：FR-005、FR-006、FR-007；判据：语法 / locator / 强调组 fixture 矩阵红绿；证据指针：引擎守卫测试输出） **Path**: final
- **SC-004**: 预算委派与例外输出类成立：`skills` 族 inline 载体委派既有 `skill-shape.py`（退出 10 → `over-budget`、0 → `within-budget`、其余 → `not-evaluable`），`instruction` 面按 [[STR-008]] 节字节上限判 `over-budget` / `within-budget` / `not-evaluable`，`shared` 族 `not-evaluable`；超预算无 `exception` → `budget-exceeded` finding，带 `exception` → `exceptions` 记录（identity + reason）可见且不发 finding；无例外注册表（承载：FR-008；判据：三类 budget fixture 与 exception fixture 断言；证据指针：引擎守卫测试输出） **Path**: final
- **SC-005**: 120 owner 语义补全与边界保持：`shared/definitions/pinning-definitions.md` 可定位声明块语法 / 键集 / locator / 主题身份 / 强调组 / 10 个标签含义 / 五条不可观测面，并显式区分声明形态轴（[[STR-006]]）与既有四成员钉形态闭集；既有三张闭集表与计量单位未被重定义、既有 pinning 守卫相对冻结基线零新增失败（失败名 `comm -13` 为空，判据同 SC-007 / FR-019）；`shared/definitions/prompt-adherence-definitions.md`、`scripts/python/prompt-adherence.py` 与 5 份 `prompt-adherence-*.yaml` 字节差为零（至多一条互引指针行）；无第二注册表 / 存储 / 评分器 / 状态域 / 新命令 / 服务；缺席既非遵从也非缺陷陈述可见（承载：FR-002、FR-013、FR-014；判据：owner 定位检索 + 基线字节差 + 守卫输出与基线差集读数；证据指针：owner 页定位与守卫测试输出） **Path**: final
- **SC-006**: 接线、镜像与分发闭环：`templates/commands/plan.md` 与 `templates/commands/implement.md` 的接线行可定位（作者侧声明指引、消费侧收尾运行一次、退出 3 如实报告，非阻断）；per-tool 副本经 `regen-command-copies.py` 再生且 `--check` 零漂移；`sync-mirrors.py --check` 对触达镜像零漂移（镜像由生成器产出）；`framework-map.md` 新行路径可解析；fresh `specify init` fixture 收到引擎、四份事实与更新文档 / 模板（承载：FR-015、FR-016、FR-017；判据：`--check` 读数 + fresh-init 产物清单 + 模板行定位；证据指针：镜像 / 副本检查输出与 init fixture 清单） **Path**: final
- **SC-007**: 确定性守卫与零回退：新增守卫逐项含红 / 绿 fixture 与反例样本，经唯一入口 `scripts/bash/run-tests.sh` 运行且离线确定性；既有 pinning 守卫与相关模块仅按新结构更新且不削弱；失败名相对冻结基线 `comm -13` 为空；[[STR-001]] 在 `script-interface-check.py` 下零新增违规（承载：FR-010、FR-018、FR-019；判据：守卫输出 + 基线差集 + 接口检查输出；证据指针：定向测试输出与检查器输出） **Path**: supporting
- **SC-008**: 委托原文逐字承载：`**Input**` 引号内文本与派发简报 §1.1 原文逐字符一致（原语言 / 标点 / 空格不变，无改写、摘要或翻译）；比对记录落 `test-evidence/verbatim-check.txt`（承载：FR-001；判据：逐字符比对差为空；证据指针：`test-evidence/verbatim-check.txt`） **Path**: supporting
- **SC-009**: 范围闭合与写作合规（closed-set-claims 五要件）：基线参照物 = feature base 提交 `3ee961a171565325fbab611b25f612746aa9c0ed`；比较单元 = plan 声明的产物类（引擎脚本、声明事实、共享 owner 文档、命令模板与副本、测试模块、特性产物与证据类）；允许差异集 = `plan.md` § Expected Artifact Set 的具名成员（按被编辑源与依赖映射派生或由守卫钉住）∪ 本特性规格子树 `.specify/specs/132-pinning-audit/` 路径前缀下的全部文件（按路径前缀机械判定：含 `requirements.md`、`checklists/`（含 dated 清单与 recheck）、`checkpoints/`、`journal.md`、`coverage-baseline.txt`、`test-evidence/` 及后续阶段在该子树内落盘的规格 / 证据文件）∪ `.specify/features/120-pinning-methodology.md`（clarify 绑定注记）；允许集之外与基线逐字节一致；允许集之内通过结构不变量（语法、无未展开占位、既有闭集 / 表头不变、指针可解析）；未定义聚合词清零；新增机制 / 服务 / 数据文件为零；正文满足双语与读者理解纪律（承载：FR-002、FR-018、FR-020；判据：变更集与允许集之差为空 + 结构与搜索读数；证据指针：变更集归类记录与扫描输出） **Path**: supporting
- **SC-010**: requirements 阶段制品与证据闭合：`requirements.md`、`checklists/requirements.md`、`.specify/features.md` 的 132 行与 `Total Features` 同趟更新、`.specify/features/132-pinning-audit.md`（Draft）在位；`test-evidence/` 六项齐备，`requirements.jsonl` 的 E3 行含 `stage` / `row_type` / `status` / `selection_basis` / `changed_paths` / `evidence_ptr` 且 `status=not-run-docs-only`、`selection_basis` 含 targeted-set-v1 与 `stage_base=3ee961a171565325fbab611b25f612746aa9c0ed`、changed_paths 仅文档面（承载：FR-020；判据：文件存在与字段解析；证据指针：`test-evidence/requirements.jsonl` 与规格目录） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 新增引擎守卫测试输出（CLI 探针、JSON / 文本载荷键、退出码四态、双跑一致、只读零写盘）；`scripts/bash/run-tests.sh` 调用记录。
- **SC-002 Source**: `declaration_reader.py` 读取输出、`contract.yaml` 登记检索、缺 / 坏 / 失配事实退出 2 探针、事实漂移守卫输出。
- **SC-003 Source**: 引擎守卫的语法 / locator / 强调组 / finding 标签 fixture 矩阵输出（红 / 绿逐项）。
- **SC-004 Source**: 预算委派与 exception fixture 输出（skills / instruction / shared 三类读数 + 例外类）。
- **SC-005 Source**: owner 页定位检索输出、基线字节差（prompt-adherence 面）、既有 pinning 守卫与新增 owner 守卫输出。
- **SC-006 Source**: `sync-mirrors.py --check` / `regen-command-copies.py --check` 输出、模板接线行定位、framework-map 路径解析、fresh-init fixture 产物清单。
- **SC-007 Source**: 经 `scripts/bash/run-tests.sh` 的新增与既有相关测试输出、相对冻结基线的 `comm -13` 失败名比较读数、`script-interface-check.py` 输出。
- **SC-008 Source**: 派发简报 §1.1 与 `**Input**` 引文的逐字符比对命令与输出（`test-evidence/verbatim-check.txt`）。
- **SC-009 Source**: 相对 `3ee961a171565325fbab611b25f612746aa9c0ed` 的变更集清单、plan 的 Expected Artifact Set、结构不变量与搜索读数。
- **SC-010 Source**: 规格 / 注册 / 详情 / 证据文件存在性与 `requirements.jsonl` 字段解析输出。

## Shared Strings *(optional, recommended when any string-literal is consumed verbatim by tests, contracts, snippets, or source)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `scripts/python/pin-audit.py` | FR-003, FR-016, SC-001, SC-007 |
| `STR-002` | `<!-- pin` | FR-005, SC-003 |
| `STR-003` | `source-shadows-runtime` | FR-004, FR-012, SC-002 |
| `STR-004` | `pinning-scan-surface` | FR-004, FR-011, FR-012, SC-002 |
| `STR-005` | `pinning-declaration-kinds` | FR-011, SC-002 |
| `STR-006` | `pinning-forms` | FR-011, FR-013, SC-002, SC-005 |
| `STR-007` | `pinning-finding-labels` | FR-011, SC-002 |
| `STR-008` | `本节字节上限` | FR-008, SC-004 |

**Citation convention**: When an FR, contract, task, or test references one of these strings, write `[[STR-NNN]]` instead of copy-pasting the literal. CI / `/speckit.analyze` can then verify that every `[[STR-NNN]]` reference resolves to a row in this section.

## Clarifications

### Session 2026-12-18（无人值守 requirements 阶段，自行裁决并记录）

- Q: 从 ai-harness 移植的 pin audit 引擎与 4 份事实应落在哪里、沿用哪些命名与接口？ → A: 以本仓 120 既有载体族为准（`shared/definitions/pinning-definitions.md` / `shared/guidelines/pinning-guidelines.md` / `shared/patterns/pinning-pattern.md`），不搬 ai-harness 的文档切分；引擎为单一 stdlib 只读脚本 [[STR-001]]，4 份事实沿用 slug [[STR-005]] / [[STR-006]] / [[STR-007]] / [[STR-004]] 并在 `shared/declarations/contract.yaml` append-only 登记；选项 `--workspace-root PATH` / `--json` / `-h` / `--help` / `--version`，退出码 0/1/2/3（A-04、A-06、A-07；FR-003、FR-011）。
- Q: 审计声明的 `form`（pointer / inline）与 120 既有四成员 Pin Forms 闭集冲突吗？ → A: 是两条不同的轴：120 Pin Forms 是放置形态（4 成员带 rank），审计声明 `form` 是声明载荷形态（[[STR-006]] 的 2 成员：pointer 携带 owner 目标 / inline 在裁决点携带被钉文本）；owner 页 MUST 显式区分两轴，不得改写既有闭集与计量单位；如需改名由 clarify 裁定并同批同步（A-05、FR-013）。
- Q: 预算读数如何委派、exception 如何呈现？ → A: `skills` 族沿用本仓既有 `skill-shape.py`（超预算退出 10）；`instruction` 面按既有节字节上限 [[STR-008]] 判定；`shared` 族 `not-evaluable`；超预算无 `exception` → `budget-exceeded` finding，带 `exception` → `exceptions` 输出类（identity + reason），不建例外注册表（A-09、FR-008）。
- Q: 接线点选在哪里？ → A: 既有命令模板：`templates/commands/plan.md` 作者侧（记录 pin 声明、plan 作为 pinning artifact）与 `templates/commands/implement.md` 消费侧（收尾运行一次，findings / exceptions 非阻断披露，退出 3 如实报告）；不新增命令、不改语义（A-10、FR-015、FR-016）。
- Q: 扫描面如何适配本仓目录、与 prompt-adherence 的边界如何保持？ → A: 族与 runtime 根按本仓布局（`.specify/skills` / `.specify/templates` / `.specify/shared`），instruction 面 `.specify/instructions.md`；规则 [[STR-003]]、3 条排除与 5 条 `non_observable` 保持；prompt-adherence 的 owner / 引擎 / 5 份事实不改（至多一条互引指针）；不观测运行时遵从（A-08、A-11、FR-004、FR-012、FR-014）。
- Q: 特性绑定与注册如何处理？ → A: `Related Feature` 保持 `Need clarification`，候选为既有 Feature 120 pinning-methodology；本阶段注册未绑定的 Feature 132 行（Draft）与详情文件，绑定留 clarify 解析（A-03、FR-020）。

### Session 2026-12-18（无人值守 clarify，自行裁决并记录）

- Q: 本规格应绑定既有 Feature 还是保留新建的 Feature 132？ → A: 绑定既有 **Feature 120 Pinning Methodology（钉住方法论）** 作为其演化规格（evolution spec）：120 拥有 pinning 载体族（`shared/definitions/pinning-definitions.md` / `shared/guidelines/pinning-guidelines.md` / `shared/patterns/pinning-pattern.md`），本特性只补全该载体族的审计机械面，reuse-first 门偏向复用既有 owner；绑定先例为演化 / 切片规格复用父 Feature（097→024、098→086、100→099、105→024）；Feature 120 状态保持 `Ready for Review`（不倒退），Feature 132 注册行保留为已绑定的规格行（Draft）；同趟更新 `.specify/features.md` 两行（132 行描述与 Last Updated；120 行 Last Updated 跟进注记）、`.specify/features/132-pinning-audit.md` 与 `.specify/features/120-pinning-methodology.md`（Related Specifications 条目 + Latest Review 注记）（A-03、FR-020）。
- Q: 审计声明的 `form` 轴与 120 既有四成员「钉形态（Pin Forms）」闭集共享 `pointer` 同形词，是否改名 `pinning-forms` 事实 slug 以避免同词异义？ → A: 不改名——保留 ai-harness 同款 slug `pinning-forms`（[[STR-006]]；既有 FR / SC / STR 引用不变，与 [[STR-005]] / [[STR-007]] / [[STR-004]] 命名对齐）；改为在 120 owner 页显式区分两轴：「Declaration Form（声明形态）」∈ {`pointer`, `inline`}（声明载荷形态，来自 [[STR-006]]）vs「Pin Forms（钉形态）」四成员闭集（放置形态，带 rank）；两处 `pointer` 各按所属轴语义读取、不互为别名，不改写既有闭集与计量单位（A-05、FR-013、SC-005）。
- Q: `templates/commands/plan.md` 作者侧与 `templates/commands/implement.md` 消费侧的接线行具体插在哪里？ → A: 两处都落在既有 `## Skill Delegation` 节内、`**Outputs**` 条目之后（与 ai-harness 同位：ah plan.md line 65 / implement.md line 56）：`plan.md` 增 `- **Pinning (author side)**: …` 指针条目（指向 120 owner 文档 `shared/definitions/pinning-definitions.md` 与 `shared/guidelines/pinning-guidelines.md`，说明 plan 是其所点名契约内联块 / 钉住标题的 pinning artifact）；`implement.md` 增 `- **Pinning (consumer side)**: …` 条目（收尾时树携带 pin 声明才运行 [[STR-001]] 一次，findings / exceptions 非阻断披露，退出 3 如实报告为不可读）；不复制 owner 判据、不改命令既有步骤、非阻断（A-10、FR-015、FR-016、SC-006）。
- Q: `--workspace-root` 缺省时「宿主引擎所在仓库根」如何确定性解析（框架源与 `.specify/` 镜像两形态）？ → A: 复用既有 `scripts/python/declaration_reader.py` 的 `find_repo(<引擎文件路径>)`：框架源形态返回仓库根；`.specify/` 镜像形态该函数返回 `.specify` 目录本身，此时取其上 parent 作为宿主仓库根（与 ai-harness `host_repo = engine_repo.parent if engine_repo.name == ".ah" else engine_repo` 同构，`.ah` → `.specify`）；显式 `--workspace-root PATH` 覆盖缺省且必须是已存在目录（否则退出 2）；引擎不另写根解析启发式（A-07、FR-003）。
