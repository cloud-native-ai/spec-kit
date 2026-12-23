# Research — 130-mieb-bounded-overdelivery — Phase 0（现状实测与设计输入）

**Date**: 2026-12-18 · **Branch**: `130-mieb-bounded-overdelivery` · **Stage base**: `b4cdca54b`（feature base `3ee961a171565325fbab611b25f612746aa9c0ed`）
本文只提供设计输入，不是运行时规则正文：MIEB 含义 owner 是 `shared/definitions/mieb-definitions.md`，
机器可读值域 owner 是 `shared/declarations/facts/mieb-activation.yaml`，引擎行为 owner 是
`scripts/python/mieb-assessment.py`（三者均为 implement 交付物，本阶段不创建）。
全部命令以仓库根（本 worktree）为相对基准、可复算；实测原始读数落
`test-evidence/research-measurements.txt`（M-01…M-11）。

**方法说明**：本阶段为 `/speckit.plan` 的 Phase 0（create-plan Step 3/Phase 0），不是独立 `/speckit.research`；
项目上下文通过定向有界读取 + 确定性探针 + 一次 fresh-context 只读代码库探查完成（记录见
`test-evidence/plan-audit.md` § Codebase exploration）。未写入 `.specify/studies/` 研究档案——该目录不在本线
owned_paths 与 FR-029 目标集内。

## R-1 — 移植源与目标仓的 owner 命名空间差异（实测确认）

- ai-harness 098 / Feature 103 的五个运行时载体为只读外部参照（requirements § 现状锚点）：其 owner 文档 286 行、
  facts 条目 87 行、引擎 746 行；其决策治理 owner 文件名与本仓不同（本仓为 `shared/definitions/decision-definitions.md`）。
- 本仓实测（M-01）：`mieb` 在 `shared/ scripts/ templates/ skills/ src/ tests/` 0 命中；目标路径
  `shared/definitions/mieb-definitions.md`、`shared/declarations/facts/mieb-activation.yaml`、
  `scripts/python/mieb-assessment.py`、`tests/fixtures/mieb` 均不存在。
- 本仓命名空间为 `.specify/` 与 `/speckit.*`；决策治理 owner 是 `shared/definitions/decision-definitions.md`
  （669 行；§ 决策类别、§ 档案即投影与决策生产者清单）。交付物不带入移植源的命名空间前缀与外部路径字面量。

## R-2 — 五个集成 owner 在位且本节抄录其路径与锚点（M-02）

| 边界 | 本仓实测路径 | 行数 | 本 plan 引用的锚点 |
|------|--------------|------|-------------------|
| 决策治理 | `shared/definitions/decision-definitions.md` | 669 | § 决策类别(Decision Classes)；§ 档案即投影与决策生产者清单 |
| 确认门控 | `shared/guidelines/confirmation-gates.md` | 149 | § 两级判据；§ 破坏性动作清单；§ 治理保留清单；§ 存疑从严 |
| 快速失败 | `shared/guidelines/fast-fail.md` | 310 | § 分流判据（第 9 行） |
| 上下文管理 | `shared/definitions/context-management-definitions.md` | 212 | § Layers；§ Red Lines（第 96 行） |
| 提示遵从度 | `shared/definitions/prompt-adherence-definitions.md` | 187 | § Reading Contract；§ Red Lines |

五份文档在 plan 阶段未修改；SHA-256 读数已记入 M-02（实现入口基线的逐字节守卫在 implement 入口重新采集并钉入
`tests/contract/test_mieb_owner.py`）。两个只读引擎 `scripts/python/context-audit.py`、`scripts/python/prompt-adherence.py`
同属不改面。

## R-3 — 声明层合同接受 `mapping` 类 fact 且读取入口按 slug 走 layer walk（M-03）

- `shared/declarations/contract.yaml` 的 `fact_kinds` 含 `mapping`（五类之一）；`required_fact_keys` 为
  `fact / kind / statement / consumers / former_carriers`。
- `shared/declarations/facts/` 现有 45 个 fact 文件，其中 13 个 `kind: mapping`（含 `arc-verdict-mapping.yaml` 的嵌套
  mapping 先例）；`scripts/python/declaration_reader.py`（496 行）提供 `find_repo`（L120）/ `layer_dir`（L330）/
  `load_facts`（L372，按 `facts/*.yaml` 遍历）/ `load_fact`（L400，按 `fact:` slug 匹配）。
- 结论：新 fact 加入 `facts/` 即被 `load_fact` 发现，**无需编辑 `shared/declarations/contract.yaml`**——该文件里的
  append-only 注册键属于添加它们的各特性（093/105/110 等）的合同义务，不是普遍注册表；且 `tests/contract/test_declaration_facts.py`
  钉住了既有键集合的精确成员，新增顶层键会强制触碰 `tests/` 既有断言。本计划选择不编辑 `contract.yaml`，与 FR-029
  的声明目标集一致。

## R-4 — 只读引擎的房内形状、接口 helper 与退出码惯例（M-03 / M-07）

- 近邻 `scripts/python/context-audit.py`：单文件 Python 标准库、只读、经 `scripts/python/script_interface_cli.py`
  （642 行；`configure_parser` / `VersionAction` / `guard_argv` / `version_text`）作答 `-h`/`--help`/`--version`、
  未声明选项先于任何动作被拒、`--json` 机器面＋缺省人读面。
- MIEB 引擎无 finding 类（拒绝是 disposition 不是 finding），故退出码封闭为 `0`（完成评估）与 `2`（降级评估或用法错误），
  `1` 刻意不用并在 help 正文声明。
- `scripts/python/script-interface-check.py`（3053 行）按 `git ls-files '*.sh' '*.py'` 派生候选并运行探针判定
  `--help`/`--version`/未知选项；新引擎是一个只读候选（`optional-read-only` 类），仍按 FR-016 显式满足接口契约。

## R-5 — instructions 常驻节、字节预算与三处既有钉值（M-04，2026-12-18 实测）

- `templates/instructions-template.md`（333 行，39104 B，43 个 `## ` 顶层节）；`.specify/instructions.md`
  （353 行，42942 B，44 个顶层节，比模板多一个项目自有 `## Recurring Operational Lessons`）。
- `scripts/bash/generate-instructions.sh`（479 行）的 `INSTRUCTIONS_BUDGET_BYTES=43008` 位于第 131 行（唯一定义点）。
  生成器的 `over` 判决在 `size >= budget` 触发；最近记录的 raise rule = Feature 113 的 smallest-N*1024 headroom rule：
  最小 `N*1024` 使 `(N*1024 - 1) - 注入后实测大小 >= 1024`（Feature 107 的 +2,048 是其一节一次性裁定，不适用）。
  当前余量 `43008 - 1 - 42942 = 65 B`，任何新增节必然越界。
- 既有守卫中会被本次「新增一条 `## ` 节 + 提高预算常数」直接钉住的测试（实测扫描）：
    - `tests/contract/test_fast_fail_discipline.py`：顶层节数钉值 `TPL_EXPECTED = 43` / `LIVE_EXPECTED = 44`。
    - `tests/contract/test_pinning_distribution.py`：`_section_count_literals` 钉住 `test_fast_fail_discipline.py` 中的
      `43`/`44` 字面量；mutation 腿以 `TPL_EXPECTED = 43` / `LIVE_EXPECTED = 44` 字符串替换造红。
    - `tests/contract/test_decision_governance_contracts.py`：`TOTAL_CAP_BYTES = 43008` 钉住生成器预算常量并断言
      live 大小小于该值。
  其余提及 `INSTRUCTIONS_BUDGET_BYTES` / `43008` 的测试均从脚本派生（`test_instructions_size_budget.py`、
  `test_instructions_budget_superagent_section.py`、`test_gitignore_discipline.py`）或是无关主体的字面量禁令/
  变异种子（`test_superagent_definitions.py`、`test_communication_channel.py`、`test_superagent_zero_mechanism.py`、
  `test_pinning_owner_page.py`）——全部 `coincidental`（详见 plan.md § Fact Impact Sweep）。
- 节插入位置：追加到模板末尾（`## Agent Anti-Patterns (agent 反模式)` 之后）。既有相邻性钉值（Documentation Map →
  Proactive Flow Trigger → Input Sanity；Temporary Directory Discipline → Gitignore Discipline → Script Interface
  Contract；Super Agent 两邻；Fast Fail 连续三节与四纪律顺序）全部保持不动。
- 传播守卫 `tests/contract/test_instructions_section_propagation.py` 的 C1 检查要求模板每一条 `## ` 标题逐字存在于 live 文件；
  生成器的 additive reconcile 按模板顺序把缺失整节注入 live；`templates/` ↔ `.specify/templates/` 是逐字节镜像对。

## R-6 — 镜像对与基线（M-05）

`scripts/python/sync-mirrors.py` 的 `MIRROR_PAIRS` 六对（L93–101）：`templates ↔ .specify/templates`（排除 commands）、
`skills/external ↔ .specify/skills`（扁平）、`skills/internal ↔ .specify/skills/internal`、`agents ↔ .specify/agents/templates`、
`scripts ↔ .specify/scripts`（strict）、`shared ↔ .specify/shared`。2026-12-18 `--check` rc 0（全对 byte-identical，
templates 23 / skills external 540 / internal 163 / agents 20 / scripts 141 / shared 140；六条 projection ok）。
`generate-instructions.sh` 是 `bash-version-guard` 投影镜像（源 + 注入块，非逐字节相等）；`mieb-assessment.py`、
`mieb-definitions.md`、`mieb-activation.yaml` 不在 `PROJECTED_FILES` 中 → 经 `--write` 生成后逐字节一致。
`.specify/instructions.md` 由生成器重生成（不是镜像对成员）。

## R-7 — 测试与夹具布局、唯一 runner 与守卫惯例（M-07）

`tests/contract/`（447 项）、`tests/unit/`（111 项）、`tests/fixtures/` 在位；`tests/fixtures/mieb` 不存在。
唯一测试入口 `scripts/bash/run-tests.sh`（463 行；镜像 `.specify/scripts/bash/run-tests.sh` 为投影副本）；
`pyproject.toml` 声明 `contract` marker 与 pytest-xdist。兄弟引擎守卫（`tests/contract/test_prompt_adherence_*.py`、
`test_context_management_*.py`）均把引擎当子进程/独立进程调用、绝不在守卫模块里 import 引擎；夹具按特征落
`tests/fixtures/<feature>/`。`tests/script_api.py` 提供 `run_engine_in_process`，但只读/零写入守卫需要真实子进程隔离
（socket 阻断、树快照），故 MIEB 守卫沿用子进程调用。

## R-8 — 指针形状的边界：三份 owner 自带禁止复述

`fast-fail.md` § 分流判据 拥有校正-裁定分流判据与两份封闭清单；`confirmation-gates.md` 拥有两级判据、破坏性动作清单、
治理保留清单与存疑从严；`context-management-definitions.md` § Red Lines 拥有无存储/无网络/读数不含原始用户文本红线；
`prompt-adherence-definitions.md` § Reading Contract 拥有遵从度读数字段契约。这四份 owner 及 `decision-definitions.md`
均禁止消费者复述；MIEB 全部按路径 + 节锚点引用，引擎不重实现任何语义判据（候选声明的 `class` 机械强制，语义分类
逐候选披露、可评审）。

## R-9 — plan 阶段确定性门读数与门形态（M-10 / M-11 与 plan-gates.txt）

- `flow-class-check.py --action lookup --unit-id "spec:130-mieb-bounded-overdelivery"`（本阶段唯一一次读取）：
  `flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0。
- `pre-analyze-check.py --stage plan`：读取 `requirements.md + plan.md`，要求 `## Execution Premises` 表（封闭
  `Status` 域 verified/unverified/falsified，falsified 需 Decision）、`## Inherited Blockers` 的声明块（
  `**Dependency artifacts (declared, never implied)**` 或精确句 `Dependency set: none`）、`## Success Criteria
  Acceptance Coverage` 表的合法场景格与非空证据格；`clause-form` 在 plan 阶段扫描 `contracts/`；count-claim 守护
  `N FR`/`N SC` 字样必须与实际 29 / 11 一致；不存在的反引号路径只记 advisory。
- `validate-decision-tensions.py --spec`：`## Constitution Check` → `## Decision Tensions` → `## Project Structure`
  连续锚点；每条 `### T-NNN —` 六字段行文法（`- **field**: value`；pole 两子行两格缩进）；`expected_sacrifice`
  须以 `<SC-NNN> Source <↓|↑>` 起始并绑定 requirements § Measurement Sources 中已声明的 SC Source。
- `overlap-check.py` 只从 `feature-ref.md` 的 backticked `PATH_ROOTS` 文件路径收集声明交付根，与本仓既有特性实际
  交付面比较；`templates/instructions-template.md` 与 `scripts/bash/generate-instructions.sh` 是共享编辑面（需要在
  feature-ref 中裁定 same-path）。
- `decomposition-check.py --mode plan --requirements ...`：`decision=proceed`（29 FR ≤ 120 ceiling）。
- `scan-confirmation-gates.py --json` 基线（M-06）：total 30（`keep_gate` 29 / `auto_execute` 1）、violations 0；
  新增文本须保持零新增 blocking。

## R-10 — 同作者条件与并发读数（阶段记录）

- 本计划的设计产物与 `requirements.md` 由同一 agent、同一会话撰写 → 同作者门槛成立：Constitution Check 评分与
  Post-Generation Quality Gate 交由 fresh-context 只读子代理按 `.specify/shared/workflow/objective-analysis-gate.md`
  分作用域独立执行；发现与处置记录在 `test-evidence/plan-audit.md`。
- 并发读数（owner: `.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation）：本阶段
  可表示执行单元集为 `[plan-stage]`（单一成文链，后件消费前件落盘输出），记 `requested=1`、`effective=not_evaluated`、
  `effective_reason=single-unit`；无 dispatch/settle 区间读数。

## Decisions & Rationale（设计裁决，落地到 plan/contracts/data-model）

### D-1 — 单一含义 owner + 单一 facts 条目的两表面分工
- **Decision**: owner 文档拥有含义与五成员谓词；`mieb-activation` facts 条目拥有全部机器可读值域；引擎只读条目；契约测试交叉断言两面一致。
- **Rationale**: 符合本仓「markdown owner + yaml fact + script」（084 三重结构）先例（110 context-management 四 fact、109 prompt-adherence fact）；FR-003/FR-011 明定。
- **Alternatives considered**: 把令牌写进 owner 文档 prose 供引擎正则解析（拒绝：第二读取路径、易漂移）；把含义写进 facts 条目（拒绝：条目只存值域，FR-011 要求含义归 owner）。
- **Impact**: `test_mieb_declarations.py` 断言 owner 五个成员 heading = 条目 `category_allowance` 并集；owner 三个判决 heading = 条目 `verdicts`。

### D-2 — 标定值在 plan 定稿：`bounded_max_at: 3`、`per_run_cap: 3`
- **Decision**: facts 条目作者化时固定 `degree.bounded_max_at: 3`、`small_step.per_run_cap: 3`；夹具层以同值作者化（方向：条目 → 夹具）。
- **Rationale**: 满足不变量（整数：阈值 ≥2、上限 ≥1）；覆盖三种判决层级——degree 1/2 → `small`、degree 3 → `bounded-max`、degree 0 → `off`；cap 3 让越权场景可先接受 3 个修复候选、再以一个合法类别候选触发 `beyond-step-bound`。该标定由本计划按场景层级覆盖独立选定。
- **Alternatives considered**: `bounded_max_at: 2`（`small` 仅到 degree 1，semantic-error 场景只能落 bounded-max，判决层级覆盖变差）；`per_run_cap: 1`（越权场景难以同时覆盖 duplicate-element 与 beyond-step-bound）。
- **Impact**: `tests/fixtures/mieb/layer/` 两份声明层副本按 3/3 作者化；`expected.json` 的 degree/verdict 按此；改值只需改条目并重导期望，不改引擎（mutation drill 守护）。

### D-3 — 无证据固定句是协议常量，三向钉住，不进 facts 条目
- **Decision**: `no over-delivery: no grounding evidence`（[[STR-001]]）由 owner 证据门节声明、引擎作为唯一散文常量承载、契约测试把 requirements Shared Strings / owner 文本 / 引擎常量三方逐字钉住；它不是 facts 条目的值域。
- **Rationale**: FR-009 规定原句 MUST NOT 改写；放进可改声明会让「改写」变成普通配置编辑。SC-002 的引擎字面量扫描只覆盖判决/状态/类别/类/disposition/理由与 cap 值。
- **Alternatives considered**: 放进 facts 条目统一读取（拒绝：破坏「不可改写」意图，且扰动字面量扫描豁免边界）。
- **Impact**: 守卫含「转述扫描非盲」腿（改写一句即红）。

### D-4 — 引擎的降级词汇块是字面量扫描的唯一豁免并单列断言
- **Decision**: 当 facts 条目自身缺失、不可读、不完整或越域而不能提供理由集时，引擎以 `FALLBACK_STATE` / `FALLBACK_FACTS_REASONS` 两个常量给出 `not_evaluated` 与四条 `facts-*` 理由；守卫扫描断言其余源码无判决/状态/类别/类/disposition/理由令牌与 cap 值字面量，且该豁免块恰为仅有的两行。
- **Rationale**: 配置不可读时无法由配置声明命名其自身缺席的词汇（fail-closed 所必需）；把豁免面压到最小并机械断言唯一性。
- **Alternatives considered**: 让降级输出空 reason（拒绝：FR-014 要求声明封闭集内的理由）；把 fallback 放独立模块（拒绝：多一个表面，无收益）。
- **Impact**: `test_mieb_declarations.py` 两条腿：令牌/数值扫描 + 豁免块唯一性。

### D-5 — 不编辑 `contract.yaml`；新 fact 经 layer walk 加入声明层
- **Decision**: 新 fact 仅落 `shared/declarations/facts/mieb-activation.yaml`（+镜像），不加入 `shared/declarations/contract.yaml` 的注册块。
- **Rationale**: R-3 实测 `declaration_reader.load_fact` 按目录遍历 + slug 匹配即可读到；`contract.yaml` 既有顶层键集合被 `test_declaration_facts.py` 精确钉住；FR-029 声明目标集不含 `contract.yaml`。
- **Alternatives considered**: 按 093/105/110 先例追加顶层注册键并同趟重钉 `test_declaration_facts.py`（会扩大变更集到 FR-029 之外且无功能收益）。
- **Impact**: `test_mieb_declarations.py` 断言 `load_fact(repo, "mieb-activation")` 成功读取且条目元数据/键集正确。

### D-6 — 五成员类别令牌与八类拒绝理由命名沿移植源同族 kebab-case
- **Decision**: 类别 `typo` / `omission` / `semantic-error` / `efficiency` / `safety`；class `correction` / `decision`；disposition `accepted` / `rejected`；reading reasons `no-grounding` / `grounding-available`；八类拒绝理由 `decision-not-eligible` / `outside-delta-set` / `not-in-user-scope` / `reverses-explicit-decision` / `duplicate-element` / `no-grounding-evidence` / `beyond-category-allowance` / `beyond-step-bound`；十三类 not-evaluated 理由见 `data-model.md` E-10。
- **Rationale**: clarify 2026-12-18 裁定沿用移植源同种类别与 `shared/declarations/facts/` kebab-case 惯例；requirements FR-018 固定恰八类。
- **Alternatives considered**: 用本仓其他 fact 的短名（无依据、会与 clarify 裁定冲突）。
- **Impact**: facts 条目 `statement` 各值域；守卫测试字面量 pin（合法重复之一）。

### D-7 — 引擎按「单一评估 + 单内报告校验」设计，缺陷读数经变异副本验证
- **Decision**: `mieb-assessment.py` 单脚本内产出 reading 并先经 `_validate_reading`（精确键序 + 键集 + verdict/degree/degradation 配对）再渲染；出格读数拒绝渲染、stderr 点名违规字段、退出 2。守卫用临时目录内的变异引擎副本（在 reading 注入额外键）作为输入错误路径的观测腿，绝不 import 引擎。
- **Rationale**: FR-017 要求同一报告面兼两形态并拒绝 schema 外读数；单脚本即报告面（clarify 裁定）。
- **Alternatives considered**: 另起报告脚本（拒绝：第二表面、无收益）；只在测试导入内部函数（违反守卫子进程惯例）。
- **Impact**: 契约 C-26 与 C-42 测试载体。

### D-8 — 权限/只读验证走前后树快照 + socket 阻断
- **Decision**: `test_mieb_readonly.py` 对沙箱副本做调用前后逐字节树快照（排除 `__pycache__` 等名称）、重复调用 stdout 哈希一致、以禁用 socket 的启动钩子运行全部面，并附「变异引擎写入会被抓到」「socket 守卫有牙」的对照腿。
- **Rationale**: FR-015 / SC-003 / SC-008；盲检教训（负命题必须可证红）。
- **Alternatives considered**: 仅断言代码不含 `open(..., 'w')`（拒绝：脆弱且可绕）。
- **Impact**: 只读守卫模块的用例集。

### D-9 — 五种子场景数据在 implement 按标定独立作者化；admission legs 只进引擎守卫
- **Decision**: `tests/fixtures/mieb/scenarios/<case>/` 五目录按 `data-model.md` E-12 与契约 C-40 的期望读数作者化（typo small/1、omitted-flag bounded-max/3、semantic-error small/2、no-evidence off/0、over-reach small/1）；efficiency/safety 类别由 `test_mieb_engine.py` 在 bounded-max 下各接受一个候选的 admission legs 覆盖，不设第六场景。
- **Rationale**: FR-025 固定五场景 id 与夹具根；clarify 裁定「不扩种子场景数」。
- **Alternatives considered**: 第六个 efficiency 场景（违反 clarify 裁定）；把 admission 并入 over-reach（small 判决不允许 efficiency/safety）。
- **Impact**: 夹具清单（Expected Artifact Set 的 fixture 成员）与守卫用例名。

### D-10 — 影响面已测：三个既有测试文件为 `affected` pinned-test 成员
- **Decision**: 把 `tests/contract/test_fast_fail_discipline.py`、`tests/contract/test_pinning_distribution.py`、
  `tests/contract/test_decision_governance_contracts.py` 列为 `pinned-test` 成员，与模板节和预算常数同趟重钉：
  节数 43/44 → 44/45；`TOTAL_CAP_BYTES` 旧 43008 → 按 Feature 113 raise rule 由注入后实测大小导出的新钉值。
- **Rationale**: 实测扫描与命中（plan.md § Fact Impact Sweep F-5/F-6/F-7，F-4 为零命中）；不重钉则既有守卫必红。
- **Alternatives considered**: 不新增顶层节而改写既有节（拒绝：FR-019 要求新增一条常驻节、不裁剪既有节）。
- **Impact**: Expected Artifact Set 含 3 个 pinned-test 成员；Scope containment 声明覆盖它们。

## Open Questions & Risks

- **RU-1 — 预算抬升的具体数值**：按生成器记录的 Feature 113 raise rule 于 implement 由「注入后实测 live 大小」导出
  （`(N*1024 - 1) - size >= 1024` 的最小 N），plan 不预写数值；对应三处钉值之一 `TOTAL_CAP_BYTES` 同趟更新。
- **RU-2 — 场景夹具的具体文本**：夹具 JSON 文本在 implement 创作，但其期望读数（verdict/degree/disposition/披露）
  已在契约 C-40 固定；标定方向为条目 → 夹具。
- 无阻塞性未决问题：requirements 的 `[NEEDS CLARIFICATION]` 计数为 0，clarify 的 8 条裁决已回写。

## References

- `requirements.md`（本目录；29 FR / 11 SC / 7 Shared Strings / Clarifications 17 行）
- `test-evidence/research-measurements.txt`（M-01…M-11 原始读数）
- 外部只读参照（非运行时依赖）：ai-harness 项目的 098 规格目录（requirements § 现状锚点）、
  其 `shared/definitions/mieb-definitions.md`、`shared/declarations/facts/mieb-activation.yaml`、`scripts/python/mieb-assessment.py`
- 本仓相邻 owner：`.specify/constitution.md`（v1.23.0）、
  `shared/declarations/contract.yaml`、`scripts/python/declaration_reader.py`、
  `scripts/python/script_interface_cli.py`、`scripts/bash/generate-instructions.sh`、
  `scripts/python/sync-mirrors.py`、`templates/plan-template.md`
