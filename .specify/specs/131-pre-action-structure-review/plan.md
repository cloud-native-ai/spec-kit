# Implementation Plan: 131-pre-action-structure-review — Pre-Action Structure Review（行动前结构审视）

**Branch**: `131-pre-action-structure-review` | **Date**: 2026-12-18 | **Spec**: `.specify/specs/131-pre-action-structure-review/requirements.md`
**Requirement → Feature**: `131-pre-action-structure-review` → Feature 131 Pre-Action Structure Review（行动前结构审视）
**Input**: Specification from `.specify/specs/131-pre-action-structure-review/requirements.md`（25 FR / 10 SC / 17 assumptions / 10 RS / 6 EP；Clarifications 9 条 Q→A（CL-01…CL-09）+ § Clarified Declared Value Domains），`.specify/constitution.md` v1.23.0，Phase 0 实测（`research.md`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段以单一成文链落地（research → contracts → data-model → quickstart / feature-ref → plan → 确定性门 → 同作者审计 → registry），后件消费前件落盘输出，按 `single-unit` 串行；无并发 dispatch/settle 区间读数，故 `effective=not_evaluated`。

## Summary

把 2026-12-17 spec-kit ↔ ai-harness 对账缺口 **G2 — Pre-Action Structure Review（行动前结构审视）** 移植为可判定、可复算、单一 owner 的结构面能力（requirements `**Input**` 逐字承载用户授权与确认选择）：

- **三件新交付（框架源 + `.specify/` 镜像）**：(1) 概念含义唯一 owner `shared/definitions/pre-action-structure-review-definitions.md`（所有权声明、前置门与一次性规则、四类分类判据与优先级、执行图义务、粒度界、不可分解映射、记录义务、降级、边界；对每个机器读值域按指针引用 fact 条目、对集成 owner 按路径引用、零复述）；(2) 机器读值域唯一 owner `shared/declarations/facts/pre-action-structure-review.yaml`（八 statement 键固定为 Clarify 的确定值：`structure_classes`、`coordination_cost`、`unit_count_ceiling`、`refusal_reasons`、`shape_serial_codes`、`structure_block`、`digest`、`degradation_reasons`；block-subset/v1 可加载；`shared/declarations/contract.yaml` 末尾追加注册行）；(3) 只读确定性判定引擎 `scripts/python/structure-review-check.py`（`--record PATH [--repo PATH] [--json]`；退出码 0/1/2；九 finding 码 + `input-error`；两面同源同字节；全值经 `declaration_reader.load_fact` 读取；仅标准库、零网络、零写入；复用 `script_interface_cli.py`）。
- **集成接缝（既有机制零改写）**：结构读区块写在既有 concurrency reading record 的 `evidence.structure`（同一触发、同一 run 身份、同一记录；零第二存储）；既有 `concurrency-check.py reading` 零感知、五动作不变；顶层 `units` 包含关系判定（集外 id 缺陷，不补写不推断）；`effective` / `effective_reason` 只渲染不重算；五份并发 fact、`serial-reason.yaml` 与 `subagent-definitions.md` 两树字节未变（FR-021、CL-01/CL-04）。
- **判据与边界**：CL-01 独立 owner + 纯指针挂接；CL-02 值域固定；CL-03 CLI 面；CL-04 接缝；CL-05 粒度界（margin 正数 + `<1e-9` 比较式、ceiling 绑定与 `unit-count-exceeds-ceiling`、拒绝/理由/类-形态/图良构/条件字段判据）；CL-06 五守卫模块 + 夹具树 + seeded-red 翻转腿；CL-07 Expected Artifact Set（FR-025 目标集含注册行、`test_declaration_facts.py` 仅加性 `POST_131_FACT_KEYS`、131 注册载体、四镜像）；CL-08 保留 Feature 131；CL-09 MIEB 缺失边界（零引用、不虚构 owner）与常驻指令层不新增小节。
- **双身份**：全部框架源经 `scripts/python/sync-mirrors.py --write` 投影、`--check` 零漂移（写前基线 rc 0，`research.md` M-02）；下游经既有镜像 / `specify init` 抵达。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md` §2；按 requirements `**Input**` 原文出现序）：

- `source_span`: `requirements.md **Input**（line 10）句 1：用户授权原文` · `kind`: `carried` · `target_span`: `requirements.md **Input** 逐字承载；本 plan Summary 切片来源（对账缺口 G2）`
- `source_span`: `requirements.md **Input**（line 10）句 2：用户确认选择原文（多缺口选择，首取 G11 / G2 / G1 / G3）` · `kind`: `carried` · `target_span`: `本特性切片 = G2 Pre-Action Structure Review；MIEB 缺失按 FR-004 划界（不依赖、不虚构）`
- `source_span`: `requirements.md **Input**（line 10）句 2 中 G2 之外的三项候选缺口（G11 loop-state recovery / G1 MIEB / G3 pin-audit）` · `kind`: `dropped` · `target_span`: `具名缺口位：本 plan 不设计、不交付这三项（属其他特性线 / 后续批次范围）` · `disposition`: `deferred`

**Back-translation check（回译核对）**：句 1 回译 = "conduct a comprehensive reconciliation with the ai-harness project, find and fill gaps"；句 2 回译 = "build SDD lines for the gaps where ai-harness leads; suggested highest-priority items: G11 loop-state recovery, G2 Pre-Action Structure Review, G1 MIEB, G3 pin-audit"。回译与原文语义一致，无增删；本线只承载 G2，其余三项按上表 `dropped` 记缺口位。

**Clarification 编号约定**：本 plan / 契约 / 证据中出现的 `CL-01`…`CL-09` 依次指 `requirements.md` § Clarifications `### Session 2026-12-18` 的九条 Q→A（按出现顺序；该节原文未打编号标签）。

## Technical Context

**Language/Version**: Markdown（owner 定义与设计制品） + CPython `>=3.8` 标准库 only（判定引擎与 pytest 守卫；`pyproject.toml` 既有 `requires-python = ">=3.8"`，零新增第三方依赖）。
**Primary Dependencies**: 零新增——复用 `scripts/python/declaration_reader.py`（声明读取层，block-subset/v1）、`scripts/python/script_interface_cli.py`（`configure_parser` / `guard_argv` / `VersionAction`）、`scripts/python/sync-mirrors.py`（镜像生成与核对）、`scripts/bash/run-tests.sh`（唯一测试入口）与既有 pytest；只按指针引用 `scripts/python/concurrency-check.py`（既有 reading 判定）。
**Storage**: 无新存储、无新运行时目录。结构读区块骑在既有 concurrency reading record（`*.reading.yaml`，既有 per-entry 命名约定）的 `evidence.structure` 载荷下；判定引擎零写入。规格证据落 `.specify/specs/131-pre-action-structure-review/test-evidence/`。
**Testing**: 唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`（缺省 xdist 形态 `-n <effective> --dist load`，测试路径与其余参数原样转交）。plan 为文档型阶段：`targeted-set-v1` with `stage_base=e72e0f56a` 无执行面变更 → E3 行 `status=not-run-docs-only`（六缩减字段，`test-evidence/plan.jsonl`）；本阶段只跑确定性门与只读测量（`test-evidence/plan-gates.txt`、`research.md` M-01…M-12）。implement 阶段以红先/绿后跑五守卫模块与受影响既有守卫，并按冻结基线做失败名差。
**Target Platform**: 框架仓（framework sources + `.specify/` 运行时镜像）+ 下游项目经既有镜像 / `specify init` 分发；`tests/` 与规格子树为本仓测试/设计面（不随框架分发）；Linux。
**Project Type**: prompt/document framework + CLI 分发包（Markdown 规则 owner 正文 + 声明事实条目 + 只读 Python 确定性引擎 + pytest 契约守卫）；无 UI、无网络、无常驻服务。
**Performance Goals**: 无运行时 SLA；声明加载、记录解析与判定为线性文本/JSON 处理（毫秒级）；不留常驻进程。
**Constraints**: 变更集 MUST ⊆ `plan.md` § Expected Artifact Set ∪ 规格子树证据类（基线参照物 = implement 入口提交；`requirements.md` FR-025 目标集）；集成 owner 源与镜像两树相对实现入口基线逐字节一致；零第二机制/存储/索引/缓存/日志/度量；声明值只从单一事实条目机器读（引擎无域字面量）；镜像由生成器产出；`templates/instructions-template.md` / `.specify/instructions.md` / 生成器预算与 H2 钉值零改动；MIEB 零引用；既有守卫断言零削弱；不 push、不提交既有脏文件。
**Scale/Scope**: 框架源编辑/新建面 4 个（owner 定义、声明 fact、`contract.yaml` 注册行、判定引擎）+ 4 个 `.specify/` 镜像；五守卫模块（新）+ 一既有受钉测试仅加性扩展；夹具树 48 文件（records 17 / mutations 5 / scenarios 26）；plan 设计 bundle：4 份契约 24 条款（C-01…C-24）+ data-model（11 实体 / 13 不变量 / 16 校验规则）+ quickstart（S-1…S-4）+ feature-ref + research（Q1–Q8 / M-01…M-12）；生命周期载体 2 个。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 设计边界以 Clarifications 为准**：`CL-01`…`CL-09` 依次指 `requirements.md` § Clarifications `### Session 2026-12-18` 的九条 Q→A 按出现顺序（原文未打标签；编号约定见 Summary）。FR-006 读法 = 独立 owner + 纯指针（CL-01）；值域值固定（CL-02）；引擎 CLI/退出码/两面 schema（CL-03）；记录接缝与不重算（CL-04）；粒度界精确判据（CL-05）；守卫与场景落点及翻转腿形式（CL-06）；目标集（CL-07）；绑定 131（CL-08）；MIEB 与指令层边界（CL-09）。plan 只细化实现落点，不改 FR/SC 语义、不改标定值。
- **PA2 — fixture 命名与额外腿形态固定**：`records/<name>.reading.yaml`（17）；`mutations/<name>.yaml`（5）；`scenarios/<case>/<case>.reading.yaml` + `expected.json`（11 案）；`over-split` 额外腿 `scenarios/over-split/ceiling-two.reading.yaml` / `ceiling-two.expected.json` / `reordered.reading.yaml` / `reordered.expected.json`。`reordered` 腿断言同单元集反序声明得与自身规范重算一致的 digest 且合并顺序随声明顺序；`ceiling-two` 腿对 `facts-ceiling-two.yaml` 变异声明上限断言上限绑定/超限判定。以上形态由 `contracts/scenarios-and-guards.contract.md` C-21/C-22 固定。
- **PA3 — 引擎内协议/位置常量清单闭合**：`contracts/engine-and-cli.contract.md` C-08 列出全部允许常量；`tests/contract/test_structure_review_declarations.py` 逐项钉住并扫描引擎源码不得出现声明值字面量（class/axis/obligation/margin/ceiling/refusal/shape/change_reason/degradation/unit-field/block-field 表）。
- **PA4 — 既有受钉测试仅加性扩展**：唯一 `affected` 为 `tests/contract/test_declaration_facts.py::test_registration_is_additive_and_both_consumers_are_in_scope`；新增 `POST_131_FACT_KEYS = {"pre-action-structure-review"}` 并入并集；其余命中为 `coincidental`（Fact Impact Sweep F-1…F-7）。
- **PA5 — 标定依据与重开条件**：`margin` 0.25（fraction）与 `unit_count_ceiling` 4 为 clarify 2026-12-18 固定的确定值（A-03），沿用 ai-harness 099/104 既有校准作 dated 对照输入；本 plan 不改标。标定依据与重开条件记录于 Decision Tension T-002（ceiling 独立声明值）与 T-001/T-003。
- **PA6 — 文档型阶段测试预算**：plan 不跑 pytest；E3 `test-evidence/plan.jsonl` 记 `not-run-docs-only`；守卫与场景测试证据留待 implement。
- **PA7 — 同作者评分已委派**：plan 制品由本会话作者所写，Constitution Check 与生成后质量门的评分对象按 `.specify/shared/workflow/objective-analysis-gate.md` 派发 fresh-context 只读审计子代理（不相交作用域），结果落 `test-evidence/plan-audit.md`；发现按纠正裁量就地修复并在该文件披露。
- **PA8 — 事实以实测为准**：本 plan 引用的计数/行号/路径均为 2026-12-18 在 stage base `e72e0f56a` 上实测（`research.md` M-01…M-12）；未测项不宣称，漂移在 implement 报告。
- **PA9 — 镜像由生成器产出**：四个镜像文件只经 `sync-mirrors.py --write` 投影（`--only shared/... --only scripts/...` 可限域）；`--check` 判据为「无 NEW drift」（写前基线 rc 0 已实测）。
- **PA10 — ai-harness 099 仅只读设计输入**：不构成构建/运行/测试依赖；适配裁决表见 `requirements.md` § Overview 与 `feature-ref.md` § ai-harness 099 对照。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表从 `.specify/constitution.md` v1.23.0 的 26 条现行原则动态派生（`^### <numeral>. <name>` 按出现顺序）；判据对象是 plan 阶段产物与设计裁决；Expected Artifact Set 中的 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段交付，其执行合规由 review 按同表复核。

**Core Principles Compliance**（rendered from `.specify/constitution.md` v1.23.0，26 条原则按出现顺序逐条派生）：

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（25 FR / 10 SC）派生；4 份契约 24 条款逐条承载 FR；`feature-ref.md` 给出 FR→条款（25 行）与 SC→证据（10 行）映射 |
| II | Feature-Centric Development | ✅ Pass | Feature 131 在本阶段 `Draft → Planned`（`.specify/features.md` 仅 131 行 + `.specify/features/131-pre-action-structure-review.md` + `## Planned Delivery` 两指针行）；无其他 Feature 状态变更 |
| III | Intent-Driven Development | ✅ Pass | 委托原文（requirements `**Input**`）→ 25 FR → 24 契约条款；clarify 9 裁决与 PA1…PA10 显式披露全部裁决；Summary 携带 fidelity ledger |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 设计给出五守卫模块（C-21）与夹具树 48 文件；四 seeded 场景 + 翻转腿（C-22/C-23）；implement 先红后绿落地，无模板类豁免 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册 / 配置 / tier / 指令符号链接变更；无新命令或技能 |
| VI | Continuous Quality & Observability | ✅ Pass | 门禁读数由确定性程序给出（pre-analyze / validate-decision-tensions / overlap-check / 守卫）；机制侧新增 owner 文档 + 声明 fact + 只读引擎 + 契约守卫，非症状抑制 |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 绑定 Feature 131（clarify 复扫维持，CL-08）；状态上限 `Planned`；plan 集由已验证规格派生；`feature-ref.md` 映射可追溯 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数全部来自实读与执行（`research.md` M-01…M-12）；行为事实 owner 是引擎代码，值域 owner 是声明 fact 条目，含义 owner 是 owner 文档 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 零新 Daemon / linter 服务 / 登记系统 / 第二存储 / 第二评估；复用 `declaration_reader` / `script_interface_cli` / `sync-mirrors` / `run-tests`；只新增三件交付与守卫 |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新 owner 文档走 `shared/definitions/<slug>-definitions.md`；新 fact 走 `shared/declarations/facts/<slug>.yaml`；新引擎走 `scripts/python/<name>.py`；新守卫/夹具走既有 `tests/contract` 与 `tests/fixtures/` 约定；无保留名占用 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：改动落框架源（`shared/`、`scripts/`），`.specify/` 镜像经 `sync-mirrors.py --write` 投影（不手改）；本特性能力（行动前结构审视）亦以结构审视自身交付纪律设计 |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `declaration_reader.py`、`script_interface_cli.py`、`sync-mirrors.py`、`run-tests.sh`、既有 pytest 与既有并发引擎（按指针）；零新生成器/构建脚本 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 明确指向 Agent Work Loop 三维度：Task Understanding（请求级结构判定）、Change Validation（只读可复算判定面）、Reliable Delivery（显式执行图与粒度界）；改进起点以 Phase 0 实测缺口（`research.md` M-04 零命中）为证据；本 plan 不声称「improved」，效果 before/after 读数留待 implement/review |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 含义定义点 = 1（owner 文档）；机器读值域定义点 = 1（声明 fact 条目）；既有 reading schema 归 `effective-concurrency.yaml`；集成 owner 仅按指针引用且两树字节未变；非 spec `shared/` 固定扫描零第二声明（C-01/C-04）。引擎仅携带 FR-020 明确允许、由声明守卫钉住的协议/位置 schema 常量（`FACT_SLUG` / `DIGEST_ALGORITHM` / `CLASS_DOMAIN_SIZE` / 失败关闭回退组等，CL-02/CL-03；C-08 声明其不构成域副本，声明值仍只读 fact） |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 引擎两面输出按 CL-03 固定逐行同名字段，finding 行由 `code` 与完整句 `detail` 组成；码的释义 owner 在 owner 文档与声明 fact（面向维护者基准读者）；owner 文档按全局基准读者写作、核心概念双语（行动前结构审视等）；不新造行话 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 缺失/不可读/越域事实、记录、块 → 输入错误退出 2 不假绿；降级读数显式且有封闭理由；plan 阶段同作者审计（A/B）发现按纠正裁量就地修复并在 `test-evidence/plan-audit.md` 披露 |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新顶层/运行时目录；新目录 `tests/fixtures/structure-review/` 位于既有 `tests/fixtures/` 约定下、路径即语义；临时探针在受制裁根 `.specify/.tmp/` 并已清理；证据落既有 `test-evidence/` |
| XVIII | Grounded Naming | ✅ Pass | 名称取自委托切片与 ai-harness 同族兄弟：`pre-action-structure-review`、`structure-review-check.py`、`evidence.structure`、`degree-rationale-incomplete`；本仓命名空间、无 `ah-` 前缀 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 字段与码名即语义（`evidence.structure`、`deciding_shape`、`unit-count-exceeds-ceiling`）；owner 文档按概念分节（gate / classification / graph / degree / mapping / recording / degradation / boundaries）；CLI 形态最小 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 五守卫为小 fixture 与结构断言，经唯一 runner 默认并行档运行；不改 runner 参数；不新增慢测或时长注册表 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 新引擎复用 `configure_parser` / `guard_argv` / `VersionAction`：`-h/--help` 零副作用、`--version` 单行身份、未声明选项非零退出且不触达主动作（C-09）；只读零写入、零网络、仅标准库 |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本阶段进入与收尾重读规则与目标；方向判定与审计发现记录于 `test-evidence/plan-audit.md` |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；合并历史评审按既有 git workflow 声明执行；不新增第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；新判定引擎为内部只读机械面（非 human-facing 命令）；现有面朝向不变 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文在 requirements `**Input**` 逐字承载（SC-010）；本 plan 的 Summary 携带 owner 形态 fidelity ledger（`source_span` / `kind` / `target_span`，按原文序） |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 无未忽略 scratch：临时探针在 `.specify/.tmp/`（已忽略）并已清理；变更集只含 Expected Artifact Set 与规格子树证据类；不新增未忽略路径/`.gitignore` 规则 |

**Gates Status**: ✅ All gates pass — 26/26 rows Pass，无 Fail / Partial 行。

**Re-check after Phase 1**: 2026-12-18 — 设计产物（`research.md`、`data-model.md`、4 份契约 C-01…C-24、`quickstart.md`、`feature-ref.md`）落盘后复跑本表：26 行维持 Pass。复检要点：① 24 条款与 FR-001…FR-025 全覆盖（`feature-ref.md` 映射表）；② 契约 C-02/C-13 的值域与 clarify § Clarified Declared Value Domains 逐项一致（classes 次序、margin 0.25、ceiling 4、五拒绝理由、四行 shape 映射、九字段块、2×sha256+八 unit_fields、十降级理由）；③ `data-model.md` E-1…E-11 / I-01…I-13 / V-01…V-16 与契约的输入错误码/退出码一致；④ Fact Impact Sweep `affected` 文件（`tests/contract/test_declaration_facts.py`）已进入 Expected Artifact Set；⑤ 变更集 ⊆ Expected Artifact Set ∪ 规格子树证据类。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — 结构面以独立 owner 文档成文并纯指针挂接，不编辑集成 owner `subagent-definitions.md`

- **decision**: 结构面的含义、判据与规则由新 owner 文档 `shared/definitions/pre-action-structure-review-definitions.md` 独立拥有，按指针引用 `shared/definitions/subagent-definitions.md` § The Concurrency Obligation（Pre-action assessment 段）为同一一次性前置评估；该集成 owner 两树字节未变、页内不加反向指针。
- **antithesis**: 在 `shared/definitions/subagent-definitions.md` 的 Pre-action assessment 段内直接加一段结构面正文（或至少一个反向指针小节），读者从既有并发义务入口一跳可达；当读者总是从 `subagent-definitions.md` 进入、且两文件可同趟评审时它更优——单一入口免两跳。
- **binding_constraints**:
  - pole_a: FR-006 与 FR-021、SC-008 要求集成 owner（`subagent-definitions.md`、五份并发 fact、rubric、confirmation gates、flow-class 定义）在源与镜像两树相对实现入口基线逐字节未变、不被本特性编辑。
  - pole_b: 可达性要求消费者从既有 § The Concurrency Obligation 入口一跳读到结构面的规则与判据，不依赖两跳跳转。
- **discriminating_evidence**: 实现落盘后，对非 spec 的 `shared/` 树执行固定字符串扫描（classes / refusal / boundary 集合）并对 `subagent-definitions.md` 两树执行 `git diff --exit-code <baseline> -- shared/definitions/subagent-definitions.md .specify/shared/definitions/subagent-definitions.md`：若扫描零第二声明且 diff 为空，则独立 owner + 纯指针挂接可行（是/否）。
- **expected_sacrifice**: SC-008 Source ↑ 既有并发义务页内无反向指针；从 § The Concurrency Obligation 到新 owner 文档需要两跳，读者可达性依赖新 owner 文档路径与技能正文引用，而非页内链接。
- **revision_trigger**: 若连续两个下游特性或评审报告「从 § The Concurrency Obligation 无法找到结构面 owner」的缺口 ≥2 次，或未来某次显式修订决定编辑集成 owner → 重开，评估以一次显式 owner 修订加入反向指针（仍不把结构面正文回写为第二权威）。

### T-002 — `unit_count_ceiling` 为独立声明的设计判断（值 4），不从运行期 slot-and-reserve 事实推导

- **decision**: 准入单元数上限由本特性声明事实条目独立声明（clarify 固定值 4，整数 ≥2），评估时读取；与运行期 `concurrency-slot-and-reserve.yaml`（`slot_cap_default` 6 / `verifier_reserve` 1）无推导关系，派发时两个界取较小者生效。
- **antithesis**: 上限从 `concurrency-slot-and-reserve.yaml` 的 `slot_cap_default` 扣除 `verifier_reserve`（或直接复用运行期 slot 上限）推导得出；当运行期预算才是真正的瓶颈、且希望一个数字同时治理派发宽度与分解程度时它更优——只需调整一处值。
- **binding_constraints**:
  - pole_a: FR-014 要求上限是不少于 2 的整数、独立声明、评估时读取绝不冻结进源码，且绝不从 slot-and-reserve fact 或运行期 slot 上限推导；上限越域降级、判定面 `len(units) > ceiling` 判 `unit-count-exceeds-ceiling`。
  - pole_b: 运维简洁性要求准入上限与派发宽度同源一个预算数字，避免两个数字各自漂移造成「准入被拒但派发本可承载」或相反的空耗。
- **discriminating_evidence**: 在副本中改 `concurrency-slot-and-reserve.yaml` 的 `slot_cap_default` / `verifier_reserve` 后运行同一结构判定与准入 fixture：若结构 ceiling 数值（4）与准入决策保持不变、且只有改新 fact 的 `unit_count_ceiling` 才改变决策，则独立声明一极成立（是/否）。
- **expected_sacrifice**: SC-002 Source ↑ 需要维护两个可独立变动的界（结构上限与派发预算），运行期预算收紧不会自动收紧结构准入上限，直到声明事实条目经修订重标定。
- **revision_trigger**: 若连续三次运行出现因 `beyond-unit-ceiling` 被拒的候选而实际受限的是派发预算（slot）/ 或声明上限与运行期界长期系统性背离 ≥2 个特性周期 → 重开，只通过修订 `shared/declarations/facts/pre-action-structure-review.yaml` 的 `unit_count_ceiling` 重标定（零源码编辑），不改推导关系。

### T-003 — 图 digest 以逐 unit 紧凑排序 JSON 换行拼接后取 sha256，而非整体数组 JSON 或 Merkle 树

- **decision**: 图 digest = 对块 `units` 依声明顺序，每 unit 取八声明字段构造对象，`json.dumps(sort_keys=True, separators=(",", ":"), ensure_ascii=False)`，各 unit 序列化以 `\n` 连接，UTF-8 取 sha256 小写十六进制（64 hex）。
- **antithesis**: 对整个 `units` 数组做一次 `json.dumps(units, sort_keys=True, separators=(",", ":"))` 后取 sha256（整体数组 JSON），或构造逐 unit 叶子的 Merkle 根；当需要按 unit 前缀证明（Merkle）或想用库默认数组序列化最少代码时它更优——前者支持局部包含证明，后者无需逐 unit 拼接规则。
- **binding_constraints**:
  - pole_a: FR-010/FR-017 与 CL-02/CL-03 已固定 digest 的算法（sha256）、规范化标识（`canonical-json-sorted-compact-per-unit-newline-joined`）与八字段顺序（`digest.unit_fields`），并要求声明标识与引擎实现不一致即越域输入错误；记录下来的 digest 是跨运行可复算的图身份。
  - pole_b: 最小实现面与库默认行为（单次 `json.dumps(units)`，或外部可验证的 Merkle 子结构证明），减少自定义拼接语义的理解成本。
- **discriminating_evidence**: 按声明公式对同一 `units` 列表独立重算并比对引擎 `graph_digest.recomputed`：若对声明顺序的单元表得同一 64 hex、且把任一 unit 的任一字段或声明顺序改掉后 digest 变化（重放不变），则逐 unit 拼接一极成立（是/否）。
- **expected_sacrifice**: SC-004 Source ↑ digest 身份绑定到逐 unit 规范化拼接规则（改规范即改变历史 digest 语义）；不能做 Merkle 式的局部成员/前缀证明，任何字段或顺序变化都须全量重算。
- **revision_trigger**: 若未来某特性或下游需要对 unit 子集提供可验证的包含证明（Merkle 需求被具名提出），或规范化拼接实现导致跨语言复算分歧 ≥2 次 → 重开，经声明事实条目修订算法/规范化标识（迁移已记录 digest 或显式声明不兼容）。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/131-pre-action-structure-review/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output（Q1–Q8 + M-01…M-12）
├── data-model.md        # Phase 1 output（E-1…E-11 / I-01…I-13 / V-01…V-16）
├── quickstart.md        # Phase 1 output（S-1…S-4 + 示例 E-1…E-9）
├── contracts/           # Phase 1 output（4 files, C-01…C-24）
│   ├── owner-and-declarations.contract.md
│   ├── engine-and-cli.contract.md
│   ├── reading-and-degree.contract.md
│   └── scenarios-and-guards.contract.md
├── feature-ref.md       # Phase 1 output（交付根 / FR→条款 / SC→证据 / 镜像 / 边界）
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
shared/definitions/pre-action-structure-review-definitions.md   # 概念含义唯一 owner（新建，框架源）
shared/declarations/facts/pre-action-structure-review.yaml      # 机器读值域唯一 owner（新建；block-subset/v1）
shared/declarations/contract.yaml                               # 末尾追加注册行（modify；既有键零改动）
scripts/python/structure-review-check.py                        # 只读确定性判定引擎（新建，框架源）
.specify/shared/definitions/pre-action-structure-review-definitions.md  # 镜像（sync-mirrors.py --write 生成）
.specify/shared/declarations/facts/pre-action-structure-review.yaml     # 镜像（同上）
.specify/shared/declarations/contract.yaml                      # 镜像（同上）
.specify/scripts/python/structure-review-check.py               # 镜像（同上）
tests/contract/test_structure_review_owner.py                   # 守卫（新建）：owner/边界/零复述/字节一致
tests/contract/test_structure_review_declarations.py            # 守卫（新建）：声明值域/镜像/常量/变异演练
tests/contract/test_structure_review_judgement.py               # 守卫（新建）：判定/CLI/退出码/两面 schema
tests/contract/test_structure_review_readonly.py                # 守卫（新建）：只读/确定/接缝/五动作
tests/contract/test_structure_review_scenarios.py               # 守卫（新建）：四场景+腿+翻转腿
tests/contract/test_declaration_facts.py                        # 受钉既有守卫（modify：仅加性 POST_131_FACT_KEYS）
tests/fixtures/structure-review/                                # 夹具树（新建）：records 17 / mutations 5 / scenarios 26
.specify/features/131-pre-action-structure-review.md            # Feature 详情（生命周期载体，Draft → Planned）
.specify/features.md                                            # Feature 索引 131 行（Status / Last Updated）
```

**Structure Decision**: 在既有 prompt/document framework + 声明层 + 只读 Python 确定性引擎结构内落点：新增三份框架源（owner 定义、声明 fact、判定引擎）+ 一处既有声明注册表追加行（`shared/declarations/contract.yaml`），经既有 `scripts/python/sync-mirrors.py` 投影四份 `.specify/` 镜像（不手改）；新增五个契约守卫模块与 `tests/fixtures/structure-review/` 夹具树；既有受钉测试仅作加性键扩展。不新增顶层目录、服务、命令面或运行时目录；不改写任何集成 owner。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies. This declaration MUST NOT be deferred to review or to implementation.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/131-pre-action-structure-review/requirements.md` | standard-spec-stage | modify | requirements/clarify 已建立；plan 阶段只读（不改 FR/SC/Input） |
| `.specify/specs/131-pre-action-structure-review/checklists/requirements.md` | standard-spec-stage | modify | requirements 阶段产物；plan 阶段只读 |
| `.specify/specs/131-pre-action-structure-review/plan.md` | standard-spec-stage | create | 本文件 |
| `.specify/specs/131-pre-action-structure-review/research.md` | standard-spec-stage | create | Phase 0 调研与实测（Q1–Q8 / M-01…M-12） |
| `.specify/specs/131-pre-action-structure-review/data-model.md` | standard-spec-stage | create | E-1…E-11 / I-01…I-13 / V-01…V-16 |
| `.specify/specs/131-pre-action-structure-review/quickstart.md` | standard-spec-stage | create | S-1…S-4（逐例前提 + 钉住测试） |
| `.specify/specs/131-pre-action-structure-review/contracts/owner-and-declarations.contract.md` | standard-spec-stage | create | C-01…C-07 |
| `.specify/specs/131-pre-action-structure-review/contracts/engine-and-cli.contract.md` | standard-spec-stage | create | C-08…C-13 |
| `.specify/specs/131-pre-action-structure-review/contracts/reading-and-degree.contract.md` | standard-spec-stage | create | C-14…C-20 |
| `.specify/specs/131-pre-action-structure-review/contracts/scenarios-and-guards.contract.md` | standard-spec-stage | create | C-21…C-24 |
| `.specify/specs/131-pre-action-structure-review/feature-ref.md` | standard-spec-stage | create | 交付根、FR→条款、SC→证据、镜像与边界 |
| `.specify/specs/131-pre-action-structure-review/tasks.md` | standard-spec-stage | create | Phase 2 output（`/speckit.tasks`）；本阶段不创建，是制品集成员 |
| `.specify/specs/131-pre-action-structure-review/verification.md` | standard-spec-stage | create | implement 阶段产出（`/speckit.implement`）；本阶段不创建，是制品集成员 |
| `shared/definitions/pre-action-structure-review-definitions.md` | feature-delivery | create | 概念含义唯一 owner（C-01） |
| `shared/declarations/facts/pre-action-structure-review.yaml` | feature-delivery | create | 机器读值域唯一 owner（C-02） |
| `shared/declarations/contract.yaml` | feature-delivery | modify | 末尾追加注册行 `pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml`（C-03） |
| `scripts/python/structure-review-check.py` | feature-delivery | create | 只读确定性判定引擎（C-08…C-13） |
| `.specify/shared/definitions/pre-action-structure-review-definitions.md` | feature-delivery | create | 镜像（`sync-mirrors.py --write`；C-06） |
| `.specify/shared/declarations/facts/pre-action-structure-review.yaml` | feature-delivery | create | 镜像（同上） |
| `.specify/shared/declarations/contract.yaml` | feature-delivery | modify | 镜像（同上） |
| `.specify/scripts/python/structure-review-check.py` | feature-delivery | create | 镜像（同上） |
| `tests/contract/test_structure_review_owner.py` | feature-delivery | create | 守卫：owner/边界/零复述/字节一致（C-21） |
| `tests/contract/test_structure_review_declarations.py` | feature-delivery | create | 守卫：声明值域/镜像/常量/变异演练（C-21） |
| `tests/contract/test_structure_review_judgement.py` | feature-delivery | create | 守卫：判定/CLI/退出码/两面 schema（C-21） |
| `tests/contract/test_structure_review_readonly.py` | feature-delivery | create | 守卫：只读/确定/接缝/五动作（C-21） |
| `tests/contract/test_structure_review_scenarios.py` | feature-delivery | create | 守卫：四场景+腿+翻转腿（C-21/C-22/C-23） |
| `tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml` | feature-delivery | create | 判定绿 fixture（decomposable 合规图） |
| `tests/fixtures/structure-review/records/digest-mismatch.reading.yaml` | feature-delivery | create | 红 fixture：digest-mismatch |
| `tests/fixtures/structure-review/records/class-shape-contradiction.reading.yaml` | feature-delivery | create | 红 fixture：class-shape |
| `tests/fixtures/structure-review/records/class-evidence-missing.reading.yaml` | feature-delivery | create | 红 fixture：class-evidence-missing |
| `tests/fixtures/structure-review/records/duplicate-unit-id.reading.yaml` | feature-delivery | create | 红 fixture：重复 unit_id |
| `tests/fixtures/structure-review/records/forward-edge.reading.yaml` | feature-delivery | create | 红 fixture：前向依赖边 |
| `tests/fixtures/structure-review/records/edge-consumption-mismatch.reading.yaml` | feature-delivery | create | 红 fixture：边⇔消费不一致 |
| `tests/fixtures/structure-review/records/top-level-unit-divergence.reading.yaml` | feature-delivery | create | 红 fixture：unit-set-divergence |
| `tests/fixtures/structure-review/records/refusal-missing-evidence.reading.yaml` | feature-delivery | create | 红 fixture：refusal-incomplete |
| `tests/fixtures/structure-review/records/rebaseline-supersession.reading.yaml` | feature-delivery | create | 绿 fixture：合法 supersession 回基线 |
| `tests/fixtures/structure-review/records/missing-block.reading.yaml` | feature-delivery | create | 输入错误 fixture：block-missing |
| `tests/fixtures/structure-review/records/block-unreadable.reading.yaml` | feature-delivery | create | 输入错误 fixture：block-unreadable |
| `tests/fixtures/structure-review/records/unexpected-field.reading.yaml` | feature-delivery | create | 输入错误 fixture：block-field-unexpected |
| `tests/fixtures/structure-review/records/zero-unit-trivial.reading.yaml` | feature-delivery | create | 红 fixture：trivial 非恰 1 unit |
| `tests/fixtures/structure-review/records/must-not-decompose-single-unit.reading.yaml` | feature-delivery | create | 绿 fixture：must-not-decompose 恰 1 unit 且码匹配 |
| `tests/fixtures/structure-review/records/must-not-decompose-wrong-code.reading.yaml` | feature-delivery | create | 红 fixture：deciding_shape 码不匹配 |
| `tests/fixtures/structure-review/records/degraded-not-evaluated.reading.yaml` | feature-delivery | create | 绿 fixture：忠实渲染降级读数 |
| `tests/fixtures/structure-review/mutations/facts-margin-half.yaml` | feature-delivery | create | 变异副本：margin 0.125（改判定零源码编辑） |
| `tests/fixtures/structure-review/mutations/facts-margin-out-of-domain.yaml` | feature-delivery | create | 变异副本：margin 非正（输入错误） |
| `tests/fixtures/structure-review/mutations/facts-ceiling-two.yaml` | feature-delivery | create | 变异副本：ceiling 2（上限绑定） |
| `tests/fixtures/structure-review/mutations/facts-ceiling-below-two.yaml` | feature-delivery | create | 变异副本：ceiling < 2（输入错误） |
| `tests/fixtures/structure-review/mutations/facts-ceiling-non-integer.yaml` | feature-delivery | create | 变异副本：ceiling 非整数（输入错误） |
| `tests/fixtures/structure-review/scenarios/typo-fix/typo-fix.reading.yaml` | feature-delivery | create | 必名场景输入：typo-fix |
| `tests/fixtures/structure-review/scenarios/typo-fix/expected.json` | feature-delivery | create | 必名场景期望：typo-fix |
| `tests/fixtures/structure-review/scenarios/multi-artifact/multi-artifact.reading.yaml` | feature-delivery | create | 必名场景输入：multi-artifact |
| `tests/fixtures/structure-review/scenarios/multi-artifact/expected.json` | feature-delivery | create | 必名场景期望：multi-artifact |
| `tests/fixtures/structure-review/scenarios/atomic-acceptance/atomic-acceptance.reading.yaml` | feature-delivery | create | 必名场景输入：atomic-acceptance |
| `tests/fixtures/structure-review/scenarios/atomic-acceptance/expected.json` | feature-delivery | create | 必名场景期望：atomic-acceptance |
| `tests/fixtures/structure-review/scenarios/over-split/over-split.reading.yaml` | feature-delivery | create | 必名场景输入：over-split |
| `tests/fixtures/structure-review/scenarios/over-split/expected.json` | feature-delivery | create | 必名场景期望：over-split |
| `tests/fixtures/structure-review/scenarios/over-split/ceiling-two.reading.yaml` | feature-delivery | create | over-split 额外腿输入：ceiling-two |
| `tests/fixtures/structure-review/scenarios/over-split/ceiling-two.expected.json` | feature-delivery | create | over-split 额外腿期望：ceiling-two |
| `tests/fixtures/structure-review/scenarios/over-split/reordered.reading.yaml` | feature-delivery | create | over-split 额外腿输入：reordered |
| `tests/fixtures/structure-review/scenarios/over-split/reordered.expected.json` | feature-delivery | create | over-split 额外腿期望：reordered |
| `tests/fixtures/structure-review/scenarios/single-writer/single-writer.reading.yaml` | feature-delivery | create | 形态腿输入：single-writer |
| `tests/fixtures/structure-review/scenarios/single-writer/expected.json` | feature-delivery | create | 形态腿期望：single-writer |
| `tests/fixtures/structure-review/scenarios/fixed-order/fixed-order.reading.yaml` | feature-delivery | create | 形态腿输入：fixed-order |
| `tests/fixtures/structure-review/scenarios/fixed-order/expected.json` | feature-delivery | create | 形态腿期望：fixed-order |
| `tests/fixtures/structure-review/scenarios/no-carrier/no-carrier.reading.yaml` | feature-delivery | create | 形态腿输入：no-carrier |
| `tests/fixtures/structure-review/scenarios/no-carrier/expected.json` | feature-delivery | create | 形态腿期望：no-carrier |
| `tests/fixtures/structure-review/scenarios/bot-request/bot-request.reading.yaml` | feature-delivery | create | 支撑腿输入：自动面请求 |
| `tests/fixtures/structure-review/scenarios/bot-request/expected.json` | feature-delivery | create | 支撑腿期望：自动面请求 |
| `tests/fixtures/structure-review/scenarios/reentry/reentry.reading.yaml` | feature-delivery | create | 支撑腿输入：无实质变化重入 |
| `tests/fixtures/structure-review/scenarios/reentry/expected.json` | feature-delivery | create | 支撑腿期望：无实质变化重入 |
| `tests/fixtures/structure-review/scenarios/degraded-facts/degraded-facts.reading.yaml` | feature-delivery | create | 支撑腿输入：降级读数 |
| `tests/fixtures/structure-review/scenarios/degraded-facts/expected.json` | feature-delivery | create | 支撑腿期望：降级读数 |
| `tests/fixtures/structure-review/scenarios/missing-block/missing-block.reading.yaml` | feature-delivery | create | 支撑腿输入：缺块记录 |
| `tests/fixtures/structure-review/scenarios/missing-block/expected.json` | feature-delivery | create | 支撑腿期望：缺块记录 |
| `tests/contract/test_declaration_facts.py` | pinned-test | modify | 仅加性 `POST_131_FACT_KEYS = {"pre-action-structure-review"}` 并入精确键集并集（Fact Impact Sweep F-6 affected） |
| `.specify/features/131-pre-action-structure-review.md` | lifecycle-target | modify | `Draft → Planned` + `## Planned Delivery` 两指针行 + plan 阶段事实（C-07） |
| `.specify/features.md` | lifecycle-target | modify | 131 行 Status `Draft → Planned` 与 Last Updated；`**Total Features**` 124 不变（C-07） |

- **Lifecycle target**: present — `.specify/features/<ID>.md` 详情文件与 `.specify/features.md` 索引行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。
- **证据落点类（evidence-sink class，非特性交付变更集）**：`.specify/specs/131-pre-action-structure-review/test-evidence/**`、`checkpoints/**`、`checklists/**` 与 observer 专属未跟踪 `journal.md`；阶段 wrap-up 记录（`.specify/session/`、`.specify/feedback/`、`.specify/exec-quant/`、`.specify/retention/`）由记账引擎拥有、按阶段单列提交（FR-025 声明）。

### Mirror Obligations

**Baseline measured before the edit**（2026-12-18，`research.md` M-02）：`python3 .specify/scripts/python/sync-mirrors.py --check` → rc 0；六对全部 byte-identical（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 141 / shared 140）+ 六条 projection ok + per-tool command copies ok。判据为**本 spec 触及的镜像对无 NEW drift**；不写绝对通过断言。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/definitions/pre-action-structure-review-definitions.md` | `.specify/shared/definitions/pre-action-structure-review-definitions.md`（pair `shared → .specify/shared`） | `sync-mirrors.py --check` 相对写前基线无 NEW drift；`cmp` 逐字节一致 |
| `shared/declarations/facts/pre-action-structure-review.yaml` | `.specify/shared/declarations/facts/pre-action-structure-review.yaml`（同上 pair） | 同上 |
| `shared/declarations/contract.yaml` | `.specify/shared/declarations/contract.yaml`（同上 pair） | 同上 |
| `scripts/python/structure-review-check.py` | `.specify/scripts/python/structure-review-check.py`（pair `scripts → .specify/scripts`，strict） | 同上 |
| 五守卫模块、`tests/fixtures/structure-review/**`、`tests/contract/test_declaration_facts.py`、规格子树、`.specify/features/131-*.md`、`.specify/features.md` | —（无镜像 / 无分发义务） | 登记为 no-mirror surfaces；`feature-ref.md` § Mirror Mapping 同表 |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here; this section MUST NOT be deferred to review or to implementation.*

**Record shape**: one instance of the fact-impact-sweep record; `contracts/` 与 `data-model.md` 不复写该形状。
**Scope**: `tests/`（`--include=*.py`）——既有钉住断言的宿主树。所有命令以仓库根为相对基准、可复算。
**Reading**: hits — `affected: 1`（`tests/contract/test_declaration_facts.py::test_registration_is_additive_and_both_consumers_are_in_scope`，需仅加性键扩展）；其余全部命中为 `coincidental`；F-1…F-4 零命中。

### F-1 — token: 新名称切片 `pre-action-structure` / `structure-review` / `structure_review`

- **pattern**: `'pre-action-structure|structure-review|structure_review'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'pre-action-structure|structure-review|structure_review' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-2 — token: 新类 token 与块字段名 `must-not-decompose` / `beyond-unit-ceiling` / `deciding_shape` / `graph_digest`

- **pattern**: `'must-not-decompose|beyond-unit-ceiling|deciding_shape|graph_digest'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'must-not-decompose|beyond-unit-ceiling|deciding_shape|graph_digest' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-3 — token: 声明 statement 键 `shape_serial_codes` / `coordination_cost` / `structure_classes` / `degradation_reasons`

- **pattern**: `'shape_serial_codes|coordination_cost|structure_classes|degradation_reasons'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'shape_serial_codes|coordination_cost|structure_classes|degradation_reasons' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-4 — token: 计划新增常量名 `POST_131`

- **pattern**: `'POST_131'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'POST_131' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18；待 implement 写入 `tests/contract/test_declaration_facts.py` 常量）。

### F-5 — count: `contract.yaml` 顶层键集精确断言（新增平铺键 `pre-action-structure-review`）

- **pattern**: `'POST_094_FACT_KEYS|POST_105_FACT_KEYS|POST_110_FACT_KEYS|PRE_EXISTING_CONTRACT_KEYS'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'POST_094_FACT_KEYS|POST_105_FACT_KEYS|POST_110_FACT_KEYS|PRE_EXISTING_CONTRACT_KEYS' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_declaration_facts.py::test_registration_is_additive_and_both_consumers_are_in_scope`（lines 44, 54, 62, 67, 285, 461, 463, 464, 466）— current: `assert set(contract) - PRE_EXISTING_CONTRACT_KEYS == ({"registered_facts"} | POST_094_FACT_KEYS | POST_105_FACT_KEYS | POST_110_FACT_KEYS)` — expected re-pin: 新增 `POST_131_FACT_KEYS = {"pre-action-structure-review"}`（随既有 `POST_*_FACT_KEYS` 注释块）并并入同一并集 `| POST_131_FACT_KEYS`；既有 `vanished` / `top_level` / `registered_facts` 断言不变、不削弱。
  - coincidental `tests/contract/test_context_management_declarations.py:66,76,138` — reason: 该测试只做 pre-existing 键**子集**断言 `missing_pre_existing = (PRE_EXISTING_CONTRACT_KEYS | POST_093_FACT_KEYS | POST_105_FACT_KEYS) - keys`，新增平铺键不改变缺失集，断言保持绿。

### F-6 — token: `registered_facts`（序列断言与尾部节断言）

- **pattern**: `'registered_facts'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'registered_facts' tests/ --include=*.py`
- **hits**:
  - coincidental `tests/contract/test_declaration_facts.py:51,61,66,288,290,464,466,469,472` — reason: `registered_facts` 序列只含 094 的两行，新键是平铺键不进序列；`top_level[-1] == "registered_facts"` 的 `^([a-z_]+):` 正则不匹配连字符键（`pre-action-structure-review:`），断言保持绿。
  - coincidental `tests/contract/test_context_management_declarations.py:69,147,148` — reason: 只断言 `registered_facts` 节在追加后存活，与新平铺键无关。

### F-7 — token: `facts_dir.glob`（动态遍历 facts 目录的既有声明守卫）

- **pattern**: `'facts_dir.glob'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'facts_dir.glob' tests/ --include=*.py`
- **hits**:
  - coincidental `tests/contract/test_concurrency_declarations.py:104` — reason: `_judge_registration` 动态遍历 `shared/declarations/facts/*.yaml`；新 fact 按 block-subset/v1 可解析、stem == `fact:`、可经 `load_fact` 解析且有 `contract.yaml` 注册行，故 `assert _judge_registration(REPO_ROOT) == []`（line 191）保持绿。

### F-8 — count: `Total Features` 计数钉值（features.md 行数与状态列）

- **pattern**: `'Total Features'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'Total Features' tests/ --include=*.py`
- **hits**:
  - coincidental `tests/contract/test_registry_completeness.py:50,51` — reason: 断言 header 计数 == `^\| \d{3} \|` 行数；131 行已存在（`**Total Features**` 124），本特性只改 131 行状态列，计数不变。
  - coincidental `tests/contract/test_anchor_layout_migrate.py:129,134,145` — reason: 迁移测试自造 features.md 字符串 fixture。
  - coincidental `tests/integration/test_migrate_us2_safety.py:394,400,424` — reason: 集成迁移 fixture 自造字符串。

## Execution Premises

*Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — 本表承载列集，不定义值域。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 本仓 Concurrency Obligation / Pre-action assessment / 五份并发 fact / rubric / confirmation gates / flow-class 定义在位且按文档行为 | `research.md` M-03（224 / 58,62,35,33,71 / 19 / 149 / 294 行）、M-04（零命中缺口）、M-08（指令层读数）；requirements § 现状锚点 | verified | — |
| EP-002 | 声明读取层 `declaration_reader.py`（block-subset/v1）可加载新事实条目，引擎可按 `load_fact` 读取 | `research.md` M-05：`parse_subset` 探针读 099 fact 样本 → parse=ok、八 statement 键、classes 次序、`'4'` / `'0.25'` 标量、shape 键 4、obligation 3、degradation 10、block 9、unit_fields 8 | verified | — |
| EP-003 | 既有 `concurrency-check.py reading` 对携带附加 `evidence.structure` 块的记录判定不变 | `research.md` M-06：附加块探针 → rc 0、decision=pass、findings=0（受制裁临时根，探针已清理） | verified | — |
| EP-004 | `sync-mirrors.py` 覆盖 `shared` 与 `scripts` 镜像对子，`--check` 当前零漂移 | `research.md` M-02：`--check` rc 0；scripts 141 / shared 140 byte-identical；projected ×6 ok | verified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 可收集新增守卫并冻结名字级基线 | 待 implement 实测收集与基线冻结（plan 为文档型阶段，E3 `not-run-docs-only`；`tests/contract/` 443 模块既有可收集面 M-11） | unverified | — |
| EP-006 | `script_interface_cli.py`（`configure_parser` / `guard_argv` / `VersionAction`）可被新引擎复用，接口契约可判定 | `research.md` M-03（helpers 642 行在位）；`contracts/engine-and-cli.contract.md` C-09 固定调用形态 | verified | — |

## Inherited Blockers

*Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — 本表承载列集，不定义值域。*

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `093`: `.specify/features/093-concurrency-by-default.md`, `.specify/specs/093-concurrency-by-default/verification.md`
- `060`: `.specify/features/060-decompose-subagent-dispatch.md`, `.specify/specs/060-decompose-subagent-dispatch/verification.md`
- `064`: `.specify/features/064-subagent-concurrency.md`, `.specify/specs/064-subagent-concurrency/verification.md`
- `070`: `.specify/features/070-subagent-task-teams.md`, `.specify/specs/070-subagent-task-teams/verification.md`
- `094`: `.specify/features/094-goal-team-parallel.md`, `.specify/specs/094-goal-team-parallel/verification.md`
- `095`: `.specify/features/095-superagent-role.md`, `.specify/specs/095-superagent-role/verification.md`
- `122`: `.specify/features/122-super-sub-channel.md`, `.specify/specs/122-super-sub-channel/verification.md`

三源抽取读数（`research.md` M-09，2026-12-18 实测）：七份详情均无 `## Deferred` 节；`verification.md` 的 `blocked|deferred|partial` 状态行与 `deferred_tasks=` 抽取共 6 行（`093:SC-006_status` blocked、`093:SC-007_status` partial、`093:SC-010_status` partial、`094:SC-001_status` partial、`094:SC-010_status` partial、`122:deferred_tasks` = T051）；`060` / `064` / `070` / `095` 零行。六行全部 `not-applicable`（均为依赖特性自身验收状态，不构成本特性前提或输入）。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `093:SC-006_status` | not-applicable | — | this-slice | 093 自身验收状态（`blocked`：无真实并发运行读数）；本特性只按指针引用 093 的 owner/fact，不继承其 Blocked 状态或测量 |
| 2 | `093:SC-007_status` | not-applicable | — | this-slice | 093 支持路径状态（`partial`：团队/loop 专用 fixture 缺位）；正交，不构成前提 |
| 3 | `093:SC-010_status` | not-applicable | — | this-slice | 093 全量套件状态（`partial`：继承红集在 093 写域外）；本特性按 implement 入口基线自测，不继承其失败集 |
| 4 | `094:SC-001_status` | not-applicable | — | this-slice | 094 自身验收状态（`partial`：R2 重划后以 SC-004/SC-005 覆盖）；目标/团队并行正交于请求级结构判定 |
| 5 | `094:SC-010_status` | not-applicable | — | this-slice | 094 支持路径状态（`partial`：历史 86 failing ids 在 094 写域外）；正交 |
| 6 | `122:deferred_tasks` | not-applicable | — | this-slice | 122 的 `T051` 全量比较移入驱动 closure 槽位（其测预算安排）；通道选择与本特性正交，不依赖其测量 |
| 7 | — | not-applicable | — | — | 零行读数：`060` / `064` / `070` / `095` verification 无 blocked/deferred/partial 状态行；七份详情均无 `## Deferred` 节。本行只记录抽取为零的读数，不连接任何源行 |

## Complexity Tracking

N/A — Constitution Check 26 行全部 Pass，无 Fail / Partial 行需要理由。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-18):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 11 entities（E-1…E-11）+ 13 invariants（I-01…I-13）+ 16 validation rules（V-01…V-16）+ state transition 图 |
| Contracts | `contracts/` | 4 files, 24 clauses（C-01…C-24）：`owner-and-declarations`（C-01…C-07）、`engine-and-cli`（C-08…C-13）、`reading-and-degree`（C-14…C-20）、`scenarios-and-guards`（C-21…C-24） |
| Quickstart | `quickstart.md` | 4 scenarios（S-1 流程推演无命令；S-2 四 seeded 场景；S-3 判定面调用 E-2…E-6；S-4 双身份与边界 E-7…E-9），每例列前提 + 钉住测试 |
| Feature reference | `feature-ref.md` | 9 交付根 + FR→条款 25 行 + SC→证据 10 行 + 镜像映射 4 行 + 跨特性边界 8 行 + 099 对照 5 行 |
| Research | `research.md` | Q1–Q8 + M-01…M-12（原始读数见 `test-evidence/research-measurements.txt`） |
| Evidence（evidence-sink class） | `test-evidence/`（本特性规格子树证据类） | research-measurements.txt / plan-gates.txt / plan-audit.md / plan.jsonl |

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | US6 场景 5 | `contracts/owner-and-declarations.contract.md` C-01/C-04；`tests/contract/test_structure_review_owner.py`（owner 两树在位、非 spec `shared/` 零复述扫描） |
| SC-002 | US6 场景 4 | `contracts/owner-and-declarations.contract.md` C-02/C-03；`contracts/engine-and-cli.contract.md` C-13；`tests/contract/test_structure_review_declarations.py`（值域钉死、变异演练、越域输入错误） |
| SC-003 | US1 场景 1 | `contracts/reading-and-degree.contract.md` C-14/C-16/C-20；`contracts/scenarios-and-guards.contract.md` C-22；`tests/fixtures/structure-review/scenarios/{typo-fix,bot-request,reentry,degraded-facts}` |
| SC-004 | US2 场景 1 | `contracts/engine-and-cli.contract.md` C-12；`contracts/reading-and-degree.contract.md` C-17；`scenarios/multi-artifact` + `tests/contract/test_structure_review_judgement.py` |
| SC-005 | US3 场景 1 | `contracts/reading-and-degree.contract.md` C-18/C-19；`contracts/scenarios-and-guards.contract.md` C-22/C-23；`scenarios/over-split`（`ceiling-two` / `reordered`）+ 翻转腿 |
| SC-006 | US4 场景 1 | `contracts/owner-and-declarations.contract.md` C-02；`contracts/reading-and-degree.contract.md` C-16；`scenarios/{atomic-acceptance,single-writer,fixed-order,no-carrier}` + `serial-reason.yaml` 字节比较 |
| SC-007 | US5 场景 1 | `contracts/engine-and-cli.contract.md` C-09…C-12；`contracts/reading-and-degree.contract.md` C-15/C-20；`tests/contract/test_structure_review_judgement.py` + `test_structure_review_readonly.py` |
| SC-008 | US6 场景 1 | `contracts/owner-and-declarations.contract.md` C-01/C-04/C-05/C-07；`tests/contract/test_structure_review_owner.py`（集成 owner 两树字节一致、instructions 未变、MIEB 零引用） |
| SC-009 | US6 场景 2 | `contracts/owner-and-declarations.contract.md` C-06；`contracts/reading-and-degree.contract.md` C-19；`sync-mirrors.py --check`（`research.md` M-02）与双形态同结果守卫 |
| SC-010 | US6 场景 6 | `contracts/scenarios-and-guards.contract.md` C-21…C-24；五守卫经 `scripts/bash/run-tests.sh` 全绿；`test-evidence/plan-gates.txt`（pre-analyze pass、validate-requirements ok） |

