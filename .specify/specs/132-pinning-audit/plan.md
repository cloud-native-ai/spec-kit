# Implementation Plan: 132-pinning-audit — Pinning Audit（钉住审计）

**Branch**: `132-pinning-audit` | **Date**: 2026-12-18 | **Spec**: `.specify/specs/132-pinning-audit/requirements.md`
**Requirement → Feature**: `132-pinning-audit` → Feature 132 Pinning Audit（钉住审计）
**Input**: Specification from `.specify/specs/132-pinning-audit/requirements.md`（20 FR / 10 SC / 8 shared strings / 12 RS rows / 7 EPs；Clarifications 10 行；`**Input**` 逐字承载 brief §1.1），`.specify/constitution.md` v1.23.0，Phase 0 实测（`research.md`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段以单一成文链串行落地（research → contracts → data-model → quickstart/feature-ref → plan → 阶段门禁 → 同作者审计 → Feature Integration → 提交与记账），后件消费前件已落盘输出，无并发 dispatch/settle 区间读数；两次同作者只读审计为 host-internal 检测调用，不构成合法并发载体（`research.md` R10）。

## Summary

把 2026-12-17 spec-kit ↔ ai-harness 全面对账缺口 G3 收敛为可判定、可复算的 **Pinning Audit（钉住审计）** 交付面，补全既有 Feature 120（Pinning Methodology / 钉住方法论）的载体族，不引入第二套钉住机制 / 存储 / 注册表 / 评分器：

- **只读确定性审计引擎（C-10…C-20）**：新增单一 stdlib 入口 `scripts/python/pin-audit.py`（[[STR-001]]，经 `sync-mirrors.py` strict 对镜像到 `.specify/scripts/python/pin-audit.py`）。按扫描面事实解析内部 `<!-- pin`（[[STR-002]]）声明、解析 `path#Heading` locator、判定主题身份与强调组、按标签语义发 10 类 finding、把预算读数委派既有 `skill-shape.py` 与既有节字节上限（[[STR-008]]）、输出确定性文本 / JSON 读数与四态退出码（0/1/2/3）；零写盘、零网络、无索引；永不观测规则是否被遵守。
- **四份声明事实（C-27）**：`pinning-declaration-kinds`（[[STR-005]]，2 值）、`pinning-forms`（[[STR-006]]，2 值）、`pinning-finding-labels`（[[STR-007]]，10 标签）、`pinning-scan-surface`（[[STR-004]]，规则 [[STR-003]]、3 族、instruction 面 `.specify/instructions.md`、3 排除、5 不可观测面）落 `shared/declarations/facts/`，经 `declaration_reader.py` 读取并在 `shared/declarations/contract.yaml` append-only 追加 flat-key 登记；事实是唯一机器值域 owner，缺 / 坏 / 失配即退出 2。
- **120 owner 语义补全（C-21…C-22）**：`shared/definitions/pinning-definitions.md` 新增第 12 面「审计声明与语义」与语义节：声明语法 / 键集 / 必填 / 键间约束、locator、声明种类与声明形态含义、主题身份与强调组、10 标签含义与触发条件、扫描面与五条不可观测面诚实边界；显式区分声明形态轴（`pointer` / `inline`）与既有四成员钉形态闭集，不改写既有三张闭集表、计量单位与既有 11 面。
- **两传感器边界（C-23…C-24）**：静态披露传感器（本审计）与运行时遵从传感器（109 prompt-adherence）互不外推；109 的 owner 文档、引擎与 5 份事实字节差为零；「声明缺席既非遵从也非缺陷」进入文本输出与 owner 页；无 pin 生命周期状态域。
- **必要接线与双身份分发（C-28…C-30）**：`templates/commands/plan.md` 在 `## Skill Delegation` 的 `- **Outputs**:` 之后新增 `- **Pinning (author side)**:` 指针条目；`templates/commands/implement.md` 同锚点新增 `- **Pinning (consumer side)**:` 条目；`framework-map.md` 新增引擎 1 行 + 四份事实各 1 行并补注 owner-page 行；镜像与 per-tool 副本由既有生成器产出，fresh `specify init` 收到全部产物。
- **守卫与既有守卫同趟扩展（C-31…C-33）**：新增 5 个守卫模块（引擎 / 事实 / owner / 接线分发 / fresh-init 集成），每项检查带红绿 fixture 与反例样本；同趟扩展 2 个既有守卫（`FACES` 11→12、`POST_132_FACT_KEYS` 并入允许键集合）且不削弱；全部经唯一入口 `scripts/bash/run-tests.sh` 运行；既有基线红项不新增失败名。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md` § 2；台账落点 = 本 Summary 自身，按 `source_span` 出现序）：

- `source_span`: requirements `**Input**`「和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏.」 · `kind`: `carried` · `target_span`: requirements.md `**Input**` 逐字原文（未改写）+ 本 Summary 首段范围引用 + `feature-ref.md`
- `source_span`: 派发 brief §1.1 获确认的建线选择句（「按仓内 SDD 流程为 ai-harness 领先的缺口建线；建议先取 G11 loop-state recovery、G2 Pre-Action Structure Review、G1 MIEB、G3 pin-audit 等优先级最高项」） · `kind`: `dropped` · `target_span`: `named-gap: G1/G2/G11 不在本线 132-pinning-audit 切片内` · `disposition`: `excluded-with-reason` · `reason`: 本线只承接 G3 pin-audit（brief §1.2 切片），其余候选缺口留待独立建线
- `source_span`: 派发 brief §1.2 切片（缺口 G3 pinning audit：审计引擎 `scripts/python/pin-audit.py` + 4 份声明事实 + 必要接线，补全 Feature 120 载体族） · `kind`: `carried` · `target_span`: 本 Summary 五条交付面 + `contracts/` C-01…C-33 + `feature-ref.md` FR→条款映射

## Technical Context

**Language/Version**: Python `>=3.8`（`pyproject.toml` 既有 `requires-python = ">=3.8"`）standard library only（`argparse` / `json` / `os` / `re` / `subprocess` / `sys` / `pathlib`）+ 既有仓内 helper（`scripts/python/script_interface_cli.py`、`scripts/python/declaration_reader.py`）；Markdown 规则正文与 YAML 子集声明事实；pytest 守卫。
**Primary Dependencies**: 零新增第三方依赖——只读消费既有 `declaration_reader.py`（事实加载）、`script_interface_cli.py`（help/version/选项契约 helper）、`skills/external/improve-skills/scripts/skill-shape.py`（预算 owner，rc 10 = 超预算）、`scripts/python/sync-mirrors.py`（镜像生成 / `--check`）、`scripts/python/regen-command-copies.py`（per-tool 副本）、`scripts/bash/run-tests.sh`（唯一测试入口）、`.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py`（阶段门）。
**Storage**: 无新存储、无新运行时目录、无索引 / 缓存 / 锁；审计读数读时派生；四份声明事实落既有 `shared/declarations/facts/` 并在 `shared/declarations/contract.yaml` 追加登记。
**Testing**: 唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`（默认 xdist 形态 `-n <effective> --dist load`，测试路径与参数原样转交）。本阶段为文档型阶段：`targeted-set-v1` 在 `stage_base=2bdffee6a` 上无执行面变更，E3 行记 `status=not-run-docs-only`（六字段，`test-evidence/plan.jsonl`）；只跑确定性门与只读测量（`test-evidence/plan-gates.txt`、`test-evidence/plan-measurements.txt`）。
**Target Platform**: 框架仓（framework sources + `.specify/` 运行时镜像，两顶帽子）+ 下游项目经既有镜像 / init 分发；`tests/` 与规格子树为本仓守卫 / 设计面（不随框架分发）。
**Project Type**: prompt/document framework + CLI 分发包（Markdown 规则正文 + 只读确定性 Python 引擎 + 声明事实 + pytest 契约守卫；无 UI、无网络、无常驻服务）。
**Performance Goals**: 无运行时 SLA；本地只读扫描（本仓 `skills` 442 / `templates` 49 / `shared` 92 个 Markdown 载体，M-09），线性复杂度；预算委派至多每内联载体一次子进程调用。
**Constraints**: 变更集 MUST ⊆ `plan.md` § Expected Artifact Set 具名成员 ∪ 本特性规格子树 `.specify/specs/132-pinning-audit/` 路径前缀下全部文件 ∪ `.specify/features/120-pinning-methodology.md`（`requirements.md` SC-009 五要件：基线参照物 = feature base `3ee961a171565325fbab611b25f612746aa9c0ed`；比较单元 = plan 声明的产物类；允许差异集 = Expected Artifact Set 具名成员 ∪ 本特性规格子树 `.specify/specs/132-pinning-audit/` 路径前缀下全部文件（含 `requirements.md` / `checklists/` / `checkpoints/` / `journal.md` / `coverage-baseline.txt` / `test-evidence/`）∪ `.specify/features/120-pinning-methodology.md`；允许集之外与基线逐字节一致）；只读引擎零写盘 / 零网络 / 无索引；零新机制 / 服务 / 命令；既有 120 闭集与计量单位不回退；109 零字节差；镜像由生成器产出不手改；既有守卫不削弱；写作满足双语、面向读者与 closed-set-claims。
**Scale/Scope**: 4 份新事实 + 1 个新引擎 + 1 个 owner 页扩展 + contract.yaml 追加登记 + 2 个命令模板接线（8 个 per-tool 副本）+ framework-map 6 行更新 + 5 个新守卫模块 + 2 个既有守卫同趟扩展；plan 设计 bundle：4 份契约（33 条款）+ data-model + quickstart + feature-ref + research；生命周期载体 `.specify/features.md` 132 行与 `.specify/features/132-pinning-audit.md`。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 设计边界以 Clarifications 为准**：10 行 Clarifications（Feature 120 绑定、`pinning-forms` 不改名 + 两轴消歧、接线锚点在 `## Skill Delegation` 的 `**Outputs**` 之后、缺省根 `find_repo` + `.specify` parent）与 A-01…A-16 为上游权威；plan 只细化实现落点，不改 FR 语义。
- **PA2 — 事实登记用 flat-key 追加**：四份事实按 093 / 105 / 110 flat-key 先例在 `contract.yaml` 末尾追加 4 个顶层键，不写入 094 `registered_facts` 序列；同趟扩展 `tests/contract/test_declaration_facts.py` 的精确允许键集合（`research.md` R2、`contracts/wiring-and-distribution.contract.md` C-27）。
- **PA3 — owner 页扩为 12 面**：`shared/definitions/pinning-definitions.md` 新增第 12 面「审计声明与语义」与语义节；新增表用非已声明表头；既有三张闭集表与计量单位不动；同趟扩展 `FACES` 11→12（`research.md` R3、`contracts/owner-and-sensors.contract.md` C-21/C-22）。
- **PA4 — 引擎条件表 + 启动一致性校验**：引擎持有最小可发出条件表（`LABELS` / `KINDS` / `FORMS`；发射词汇表，非第二值域 owner），启动时读事实断言集合相等，失配 / 缺 / 坏 → 退出 2 不输出读数（`research.md` R4、`contracts/audit-entry.contract.md` C-20）。
- **PA5 — 预算委派与例外**：`skills` 族调既有 `skill-shape.py`（rc 10 → `over-budget`、0 → `within-budget`、其余 → `not-evaluable`）；`instruction` 面按声明行之前最近 `## ` 节的 [[STR-008]] `N B` 上限；`templates`/`shared` → `not-evaluable`；例外仅来自声明 `exception` 字段（`research.md` R5、`contracts/declaration-and-emphasis.contract.md` C-09）。
- **PA6 — 接线锚点固定**：两模板只在 `## Skill Delegation` 内 `- **Outputs**:` 条目之后各加一条 bullet，不新增 `##` 节、不复制 criteria；per-tool 副本经 `regen-command-copies.py` 再生（`research.md` R6、C-28/C-29）。
- **PA7 — 守卫编制与受影响既有守卫**：5 个新守卫模块 + 2 个既有守卫同趟扩展（`test_pinning_owner_page.py`、`test_declaration_facts.py`）；既有基线红项（`test_pinning_distribution.py` 两测）不修复、不新增失败名（`research.md` R8、C-31/C-32）。
- **PA8 — 镜像与分发基线**：编辑前 `sync-mirrors.py --check` rc 0、`regen-command-copies.py --check` rc 0（M-02/M-03）；判据为触达对子无 NEW drift，镜像由生成器产出；fresh-init 资产复制路径已由 M-11 探针验证。
- **PA9 — 同作者评分已委派**：Constitution Check 与 Post-Generation Quality Gate 的评分对象由本会话作者撰写，按 `.specify/shared/workflow/objective-analysis-gate.md` 派发两个不相交作用域的 fresh-context 只读审计，回传带显式异常行；结果落 `test-evidence/plan-audit.md`（`research.md` R10）。
- **PA10 — 事实以实测为准**：本 plan 引用的计数 / 行号 / 路径均为 2026-12-18 本 worktree 实测（`research.md` M-01…M-18）；ai-harness 只读参考按实测（spec 104 无 `research.md`）；未测项不宣称。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表从 `.specify/constitution.md` v1.23.0 的 26 条现行原则动态派生（`### <numeral>. <name>` 按出现顺序）；判据对象是 plan 阶段产物与设计裁决；Expected Artifact Set 中的 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段的交付，其执行合规由 review 按同表复核。

**Core Principles Compliance**（rendered from `.specify/constitution.md` v1.23.0，26 条原则按出现顺序逐条派生）：

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（20 FR / 10 SC）派生；4 份契约 33 条款逐条承载 FR；`feature-ref.md` 给出 FR→条款与 SC→证据映射 |
| II | Feature-Centric Development | ✅ Pass | Feature 132 在本阶段 `Draft → Planned`（registry 行 + 详情文件）；绑定父特性 Feature 120 状态保持 `Ready for Review`；`Total Features` 124 不变 |
| III | Intent-Driven Development | ✅ Pass | 委托原文（requirements `**Input**`）→ 20 FR → 契约条款；Clarifications 10 行与 PA1…PA10 显式披露全部裁决 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 设计给出 5 个守卫模块的红/绿 fixture 与反例样本（C-31）与契约 C-01…C-33；implement 先红后绿落地，无模板类豁免 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册 / 配置 / tier / 指令符号链接变更；无新命令或技能 |
| VI | Continuous Quality & Observability | ✅ Pass | 门禁读数以确定性程序给出（pre-analyze / validate-decision-tensions / clause extract / 守卫）；机制侧修复（引擎 + 事实 + owner 页 + 守卫），非症状抑制 |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 绑定 Feature 120 演化规格（clarify 复扫维持）；状态上限 `Planned`；plan 集由已验证规格派生；`feature-ref.md` 映射可追溯 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数全部来自实读与执行（M-01…M-18）；引擎行为事实 owner 是代码，语义含义 owner 是 120 owner 页，机器值域 owner 是四份事实 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 零新 daemon / linter 服务 / 登记系统 / 第二分类数据文件 / 新命令；复用既有引擎、镜像与测试入口；只补最小只读引擎、4 事实、owner 语义与接线 |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新守卫 / 契约使用小写 kebab-case；事实落既有 `shared/declarations/facts/`；无保留文件名占用；规格布局不变 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：改动先落框架源（`scripts/` / `shared/` / `templates/`），`.specify/` 镜像经 `sync-mirrors.py --write` 投影、per-tool 副本经 `regen-command-copies.py` 再生（不手改） |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `declaration_reader.py`、`script_interface_cli.py`、`skill-shape.py`、`sync-mirrors.py`、`regen-command-copies.py`、`run-tests.sh`；零新生成器 / 构建脚本 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 直接改善 Controlled Execution / Change Validation：交付面有确定、可复算、诚实的读数；`configured ≠ used` 证据纪律保持（不观测遵守） |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 四份事实拥有机器值域与扫描面；120 owner 页拥有语义；109 载体不改；guidelines / pattern 只按指针引用；引擎条件表仅为发射词汇表、启动时与事实做相等断言且失配即退出 2（不构成第二 owner）；守卫从事实复算期望集合 |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 引擎消息为陈述句并带路径 / 原因；缺席陈述双语可见；文档按声明读者面写作；不新造行话 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 事实 / 输入错误退出 2，不可读载体退出 3 且不被 findings 遮蔽；plan 阶段两席同作者审计发现按纠正裁量就地修复并记录于 `test-evidence/plan-audit.md` |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新顶层 / 运行时目录；临时探针在 `.specify/.tmp/`（已忽略）并清理；证据落既有 `test-evidence/` |
| XVIII | Grounded Naming | ✅ Pass | 命名取 ai-harness 同款 slug 与既有仓内路径（`pinning-forms` 保留并消歧）；无即兴新名 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径与旗标名即语义（`pin-audit.py`、`--workspace-root`、`--json`、JSON 字段名）；无预防性重构 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 新守卫为小 `tmp_path` fixture 测试，经唯一 runner 默认并行档运行；不改 runner 参数；无慢测或时长注册表 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 引擎经 `script_interface_cli` helper 应答 `-h` / `--help` / `--version`，未声明选项在任何读取前退出 2，零写盘含字节码缓存（C-10 / C-11 / C-17） |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 方向判定（on-track）按驱动协议在驱动侧 checkpoint 记录（`checkpoints/03-plan.md`，由驱动 U4 创建）；本阶段审计发现与处置记录于 `test-evidence/plan-audit.md`；本 plan 不新造重读机制 |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；合并历史评审按既有 git workflow 声明执行；不新增第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；引擎为只读内部脚本（非 human-facing command）；现有面朝向不变 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文在 requirements `**Input**` 逐字承载（SC-008）；本 Summary 携带 owner 形态 fidelity ledger（封闭字段 `source_span` / `kind` / `target_span`，按原文序） |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 无未忽略 scratch 载入：探针在 `.specify/.tmp/`（已忽略）并清理；变更集只含 Expected Artifact Set 与 SC-009 允许差异集（本特性规格子树 `.specify/specs/132-pinning-audit/` 与 `.specify/features/120-pinning-methodology.md`） |

**Gates Status**: ✅ All gates pass — 26/26 rows Pass，无 Fail / Partial 行。

**Re-check after Phase 1**: 2026-12-18 — 设计产物（`research.md`、`data-model.md`、4 份契约、`quickstart.md`、`feature-ref.md`）落盘后复核本表：26 行维持 Pass。复检要点：① 33 条契约条款与 FR-001…FR-020 全覆盖（`feature-ref.md` 映射表）；② 契约与 `data-model.md` E-1…E-11 / I-01…I-13 / V-01…V-16 一致（键集、locator、身份分组、标签锚点、预算三值、退出四态）；③ 接线锚点与真实模板行号一致（plan.md line 60 / implement.md line 52 的 `- **Outputs**:` 之后）；④ Fact Impact Sweep `affected: 2`（`test_pinning_owner_page.py` FACES、`test_declaration_facts.py` 允许键集合）且新守卫进入 Expected Artifact Set；⑤ 变更集 ⊆ Expected Artifact Set ∪ SC-009 允许差异集（本特性规格子树 `.specify/specs/132-pinning-audit/` 与 `.specify/features/120-pinning-methodology.md`），无未定义聚合词。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — 四份事实走 contract.yaml flat-key 追加登记，而非 registered_facts 序列行

- **decision**: 四份 pinning 声明事实在 `shared/declarations/contract.yaml` 以 flat-key 顶层键追加登记（沿用 093 / 105 / 110 先例），同趟把既有 094 守卫的允许键集合扩展 `POST_132_FACT_KEYS`。
- **antithesis**: 把四份事实写进 `registered_facts` 序列的四个 `declaration-subset/v1` 行（各带 `subset_id` / `value_domain` / `statement_keys`）；当消费者需要按注册表逐事实校验 statement 键集、且层由注册表驱动发现时它更优——单点登记，消费者直接读注册的 `value_domain`。
- **binding_constraints**:
  - pole_a: 新事实 MUST 经声明层唯一 reader 读取、携带该层必填键并在登记块可发现，且不破坏既有 contract 键与 `registered_facts` 序列（FR-011、C-27）。
  - pole_b: 登记方式对既有 094 守卫零侵入——其精确键集合断言与 `registered_facts` 两行集合保持原样。
- **discriminating_evidence**: 在 `contract.yaml` 追加 4 个 flat-key 后运行 `tests/contract/test_declaration_facts.py`：flat-key 方案只把 4 键并入允许集即转绿，而把 4 行插入 `registered_facts` 时该测试的行集合断言直接转红；结果二值（绿 / 红）。
- **expected_sacrifice**: SC-009 Source ↑ 同趟修改 1 个既有守卫文件（`tests/contract/test_declaration_facts.py` 允许键集合）以扩展键集合，变更集多出一处需归入允许集的修改；pole_b 的零侵入被牺牲。
- **revision_trigger**: 若声明层引入以 `registered_facts` 为唯一发现面的通用 registry，或 flat-key 登记被新守卫判为未注册 ≥1 次 → 重开，评估迁移为序列行并同批修订该守卫。

### T-002 — 120 owner 页新增第 12 面并同趟扩展 FACES 守卫，而非把审计语义并入既有面零守卫编辑

- **decision**: 在 `shared/definitions/pinning-definitions.md` 的 Owner Declaration 面清单新增第 12 面「审计声明与语义」，并同趟把既有 `tests/contract/test_pinning_owner_page.py` 的 `FACES` 元组与计数断言由 11 扩为 12。
- **antithesis**: 保持 11 面清单不动，把审计语义并入既有 Observability(可观测判据) 与 Boundaries(与相邻纪律的边界) 两节作为子段；当既有守卫文件 MUST 保持逐字节不变（零守卫编辑预算）时它更优——只改 owner 页，免去守卫同趟编辑。
- **binding_constraints**:
  - pole_a: owner 页自声明 MUST 命名它拥有的每个事实面，新增的审计语义面在主声明中可见并被守卫断言（FR-013、C-21）。
  - pole_b: 既有 owner-page 守卫的计数断言（`FACES` 11）保持原样、零同趟守卫编辑。
- **discriminating_evidence**: 落地后运行 `tests/contract/test_pinning_owner_page.py`：新增第 12 面并把 `FACES` 计数改 12 时模块绿；把第 12 面名从 owner 页删去后该守卫转红；结果二值（绿 / 红）。
- **expected_sacrifice**: SC-005 Source ↑ 同趟修改 1 个既有守卫文件（`FACES` 元组与 `len(FACES)` 断言），占变更面一处；pole_b 的零守卫编辑被牺牲。
- **revision_trigger**: 若 owner 页后续再增 ≥3 个面使守卫改动频率升高，或出现守卫冻结约束 → 重开，评估把面清单改为数据化投影。

### T-003 — 引擎保留最小可发出条件表并在启动时与事实做相等断言，而非纯事实动态派生

- **decision**: 引擎保留最小可发出条件表（`LABELS` 10 / `KINDS` 2 / `FORMS` 2），启动时与三份 closed-set 事实成员集做相等断言，失配即退出 2。
- **antithesis**: 不内置成员表，运行期完全从事实动态派生标签与域校验（发出标签前查事实成员）；当标签集预计频繁增删、希望事实改动零代码同步时它更优——单处编辑即生效。
- **binding_constraints**:
  - pole_a: 事实是唯一机器值域 owner；事实缺失 / 损坏 / 结构不合或与引擎可发出条件失配 MUST 以退出 2 失败关闭，引擎 MUST NOT 静默接受自己的表（FR-011、C-04、C-20）。
  - pole_b: 新增或改名一个 finding 标签只需改事实一处，引擎无需同步编辑——单文件演进。
- **discriminating_evidence**: 修改 `shared/declarations/facts/pinning-finding-labels.yaml` 增一个引擎不发出的标签并运行引擎：相等断言方案退出 2 且不输出读数，恢复事实后正常；结果二值（退出 2 / 非退出 2）。
- **expected_sacrifice**: SC-009 Source ↑ 标签增删时必须同时编辑事实与引擎条件表两处，变更集扩大为两处同步编辑；pole_b 被牺牲。
- **revision_trigger**: 若一个季度内标签集合发生 ≥2 次增删，或条件表与事实同步成为重复缺陷源 → 重开，评估改为纯事实驱动并让守卫从事实派生集合。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/132-pinning-audit/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (Q/R 决策 + M-01…M-18 测量)
├── data-model.md        # Phase 1 output (E-1…E-11 / I-01…I-13 / V-01…V-16)
├── quickstart.md        # Phase 1 output (S-1…S-5)
├── contracts/           # Phase 1 output (4 files, C-01…C-33)
│   ├── declaration-and-emphasis.contract.md
│   ├── audit-entry.contract.md
│   ├── owner-and-sensors.contract.md
│   └── wiring-and-distribution.contract.md
├── feature-ref.md       # Phase 1 output (交付根、镜像、FR/SC 映射)
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
scripts/python/pin-audit.py                    # 新只读确定性审计引擎（框架源）
.specify/scripts/python/pin-audit.py          # 镜像（sync-mirrors.py strict 对生成）
shared/declarations/facts/pinning-declaration-kinds.yaml  # 新 closed-set 事实（[[STR-005]]）
shared/declarations/facts/pinning-forms.yaml              # 新 closed-set 事实（[[STR-006]]）
shared/declarations/facts/pinning-finding-labels.yaml     # 新 closed-set 事实（[[STR-007]]）
shared/declarations/facts/pinning-scan-surface.yaml       # 新 mapping 事实（[[STR-004]]）
.specify/shared/declarations/facts/pinning-*.yaml         # 四份事实镜像（sync-mirrors.py 生成）
shared/declarations/contract.yaml             # 追加 4 个 flat-key 事实登记键
.specify/shared/declarations/contract.yaml    # 镜像（sync-mirrors.py 生成）
shared/definitions/pinning-definitions.md     # 120 owner 页新增第 12 面与审计语义节
.specify/shared/definitions/pinning-definitions.md  # 镜像（sync-mirrors.py 生成）
shared/definitions/framework-map.md           # 新增引擎 + 4 事实行；owner-page 行补注
.specify/shared/definitions/framework-map.md  # 镜像（sync-mirrors.py 生成）
templates/commands/plan.md                    # 作者侧 `- **Pinning (author side)**:` 指针条目
templates/commands/implement.md               # 消费侧 `- **Pinning (consumer side)**:` 指针条目
# per-tool command copies (regenerated by scripts/python/regen-command-copies.py; no .specify/templates/commands/ mirror — retired)
.claude/commands/speckit.{plan,implement}.md
.github/prompts/speckit.{plan,implement}.prompt.md
.qoder/commands/speckit.{plan,implement}.md
.opencode/command/speckit.{plan,implement}.md
tests/contract/test_pin_audit_engine.py       # NEW guard: engine CLI / grammar / locator / emphasis / budget / exits / determinism / read-only / facts / scan surface
tests/contract/test_pin_audit_declarations.py # NEW guard: four facts + contract.yaml registration + declaration_reader + drift counterexamples
tests/contract/test_pin_audit_owner.py        # NEW guard: owner-page audit semantics / two axes / two sensors / 109 containment
tests/contract/test_pin_audit_wiring.py       # NEW guard: template wiring anchors / per-tool copies / framework-map rows / mirror parity
tests/integration/test_pinning_audit_init.py  # NEW guard: fresh-init distribution + clean unpinned tree exit 0
tests/contract/test_pinning_owner_page.py     # MODIFIED guard: FACES tuple + len(FACES) 11 -> 12 (existing 11 faces kept)
tests/contract/test_declaration_facts.py      # MODIFIED guard: allow set unions POST_132_FACT_KEYS
.specify/features/132-pinning-audit.md        # Feature detail (lifecycle carrier)
.specify/features.md                          # Feature index row 132 (lifecycle carrier)
```

**Structure Decision**: 在既有 prompt/document framework + Python 确定性引擎结构内落点：新增一个只读 stdlib 引擎 `scripts/python/pin-audit.py`，四份声明事实落既有 `shared/declarations/facts/` 并在 `shared/declarations/contract.yaml` append-only 登记，语义补全落既有 120 owner 页 `shared/definitions/pinning-definitions.md`，接线落既有 `templates/commands/plan.md` / `implement.md` 与 `shared/definitions/framework-map.md`；镜像与命令副本由既有 `sync-mirrors.py` / `regen-command-copies.py` 生成；新增 5 个守卫模块并同趟扩展 2 个既有守卫的受影响断言。不新增顶层目录、服务、注册表或第二套钉住机制；不搬 ai-harness 的文档切分。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/132-pinning-audit/plan.md` | standard-spec-stage | create | 本文件（in-place 填充） |
| `.specify/specs/132-pinning-audit/research.md` | standard-spec-stage | create | Phase 0 测量 M-01…M-18 与裁决 R1…R10 |
| `.specify/specs/132-pinning-audit/data-model.md` | standard-spec-stage | create | 逻辑模型 E-1…E-11 / I-01…I-13 / V-01…V-16 |
| `.specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md` | standard-spec-stage | create | C-01…C-09 |
| `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md` | standard-spec-stage | create | C-10…C-20 |
| `.specify/specs/132-pinning-audit/contracts/owner-and-sensors.contract.md` | standard-spec-stage | create | C-21…C-26 |
| `.specify/specs/132-pinning-audit/contracts/wiring-and-distribution.contract.md` | standard-spec-stage | create | C-27…C-33 |
| `.specify/specs/132-pinning-audit/quickstart.md` | standard-spec-stage | create | S-1…S-5 |
| `.specify/specs/132-pinning-audit/feature-ref.md` | standard-spec-stage | create | 交付根、镜像映射、FR/SC 映射 |
| `.specify/specs/132-pinning-audit/verification.md` | standard-spec-stage | create | implement 阶段产出；本阶段不创建，是制品集成员 |
| `.specify/specs/132-pinning-audit/tasks.md` | standard-spec-stage | create | tasks 阶段产出；本阶段不创建，是制品集成员 |
| `scripts/python/pin-audit.py` | feature-delivery | create | 只读确定性审计引擎（[[STR-001]]） |
| `.specify/scripts/python/pin-audit.py` | feature-delivery | create | 镜像（`sync-mirrors.py --write` 生成） |
| `shared/declarations/facts/pinning-declaration-kinds.yaml` | feature-delivery | create | closed-set 事实（[[STR-005]]） |
| `.specify/shared/declarations/facts/pinning-declaration-kinds.yaml` | feature-delivery | create | 镜像（同上） |
| `shared/declarations/facts/pinning-forms.yaml` | feature-delivery | create | closed-set 事实（[[STR-006]]） |
| `.specify/shared/declarations/facts/pinning-forms.yaml` | feature-delivery | create | 镜像（同上） |
| `shared/declarations/facts/pinning-finding-labels.yaml` | feature-delivery | create | closed-set 事实（[[STR-007]]） |
| `.specify/shared/declarations/facts/pinning-finding-labels.yaml` | feature-delivery | create | 镜像（同上） |
| `shared/declarations/facts/pinning-scan-surface.yaml` | feature-delivery | create | mapping 事实（[[STR-004]]） |
| `.specify/shared/declarations/facts/pinning-scan-surface.yaml` | feature-delivery | create | 镜像（同上） |
| `shared/declarations/contract.yaml` | feature-delivery | modify | 追加 4 个 flat-key 事实登记键（不改既有键） |
| `.specify/shared/declarations/contract.yaml` | feature-delivery | modify | 镜像（同上） |
| `shared/definitions/pinning-definitions.md` | feature-delivery | modify | 第 12 面 + 审计声明与语义节；既有三表 / 计量不变 |
| `.specify/shared/definitions/pinning-definitions.md` | feature-delivery | modify | 镜像（同上） |
| `shared/definitions/framework-map.md` | feature-delivery | modify | 引擎 1 行 + 四份事实各 1 行；owner-page 行补注 |
| `.specify/shared/definitions/framework-map.md` | feature-delivery | modify | 镜像（同上） |
| `templates/commands/plan.md` | feature-delivery | modify | `## Skill Delegation` 内 `Outputs` 之后 `- **Pinning (author side)**:` |
| `templates/commands/implement.md` | feature-delivery | modify | `## Skill Delegation` 内 `Outputs` 之后 `- **Pinning (consumer side)**:` |
| `.claude/commands/speckit.plan.md` | feature-delivery | modify | per-tool 副本（`regen-command-copies.py` 再生） |
| `.claude/commands/speckit.implement.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.github/prompts/speckit.plan.prompt.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.github/prompts/speckit.implement.prompt.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.qoder/commands/speckit.plan.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.qoder/commands/speckit.implement.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.opencode/command/speckit.plan.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.opencode/command/speckit.implement.md` | feature-delivery | modify | per-tool 副本（同上） |
| `tests/contract/test_pin_audit_engine.py` | pinned-test | create | 新守卫：引擎行为与只读性 |
| `tests/contract/test_pin_audit_declarations.py` | pinned-test | create | 新守卫：四份事实与登记 |
| `tests/contract/test_pin_audit_owner.py` | pinned-test | create | 新守卫：owner 语义与两传感器边界 |
| `tests/contract/test_pin_audit_wiring.py` | pinned-test | create | 新守卫：接线、副本、framework-map、镜像 |
| `tests/integration/test_pinning_audit_init.py` | pinned-test | create | 新集成守卫：fresh-init 分发 |
| `tests/contract/test_pinning_owner_page.py` | pinned-test | modify | Fact Impact Sweep F-5 affected：FACES 11→12（不削弱既有 11 面断言） |
| `tests/contract/test_declaration_facts.py` | pinned-test | modify | Fact Impact Sweep F-7 affected：允许键集合并入 `POST_132_FACT_KEYS` |
| `.specify/features/132-pinning-audit.md` | lifecycle-target | modify | 详情文件：`Draft → Planned` + plan 记录 |
| `.specify/features.md` | lifecycle-target | modify | 132 行状态 `Draft → Planned` + Last Updated（表头同趟） |

- **Lifecycle target**: present — `.specify/features/132-pinning-audit.md` 详情文件与 `.specify/features.md` 索引行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。

### Mirror Obligations

**Baseline measured before the edit**（2026-12-18，`research.md` M-02/M-03）：`python3 scripts/python/sync-mirrors.py --check` → rc 0；六对全部 byte-identical（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 141 / shared 140）+ 6 条 projection ok；`python3 scripts/python/regen-command-copies.py --check` → rc 0。判据为**本 spec 触及的镜像 / 副本对无 NEW drift**；不写预写的绝对通过断言。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `scripts/python/pin-audit.py` | `.specify/scripts/python/pin-audit.py`（pair `scripts → .specify/scripts`，strict） | 与编辑前基线（rc 0）比较无新增漂移；`cmp` 逐字节一致 |
| `shared/declarations/facts/pinning-{declaration-kinds,forms,finding-labels,scan-surface}.yaml` | `.specify/shared/declarations/facts/pinning-*.yaml`（pair `shared → .specify/shared`） | 同上 |
| `shared/declarations/contract.yaml` | `.specify/shared/declarations/contract.yaml` | 同上 |
| `shared/definitions/pinning-definitions.md` | `.specify/shared/definitions/pinning-definitions.md` | 同上 |
| `shared/definitions/framework-map.md` | `.specify/shared/definitions/framework-map.md` | 同上 |
| `templates/commands/plan.md`、`templates/commands/implement.md` | `.claude/commands/speckit.{plan,implement}.md`；`.github/prompts/speckit.{plan,implement}.prompt.md`；`.qoder/commands/speckit.{plan,implement}.md`；`.opencode/command/speckit.{plan,implement}.md` — per-tool copies via `regen-command-copies.py`；NO `.specify/templates/commands/` mirror（retired） | `regen-command-copies.py --check` 无新增漂移；副本含新增接线 bullet |
| `tests/`、规格子树、`.specify/features/132-pinning-audit.md`、`.specify/features.md`、`test-evidence/` | —（无镜像 / 无分发义务） | 登记为 no-mirror surfaces；`feature-ref.md` § 镜像映射同表 |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here; this section MUST NOT be deferred to review or to implementation.*

**Record shape**: one instance of the fact-impact-sweep record; `contracts/` 与 `data-model.md` 不复写该形状。
**Scope**: `tests/`（`--include='*.py'`）——既有钉住断言的宿主树。所有命令以仓库根为相对基准、可复算。
**Reading**: hits — `affected: 2`（F-5 `tests/contract/test_pinning_owner_page.py`；F-7 `tests/contract/test_declaration_facts.py`）；其余命中全部 `coincidental` 或零命中。

### F-1 — token: 新引擎路径名 `pin-audit`

- **pattern**: `'pin-audit'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn "pin-audit" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-2 — token: 四份声明事实 slug

- **pattern**: `'pinning-(declaration-kinds|forms|finding-labels|scan-surface)'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "pinning-(declaration-kinds|forms|finding-labels|scan-surface)" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-3 — token: 内联声明标记 `<!-- pin`

- **pattern**: `'<!-- pin'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -- "<!-- pin" tests/`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-4 — token: 10 个 finding 标签字面量

- **pattern**: `'invalid-declaration|dangling-pointer|emphasis-incomplete|emphasis-drift|undeclared-duplicate|second-owner|stale-pin|double-inline-conflict|budget-exceeded|unreadable-carrier'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "invalid-declaration|dangling-pointer|emphasis-incomplete|emphasis-drift|undeclared-duplicate|second-owner|stale-pin|double-inline-conflict|budget-exceeded|unreadable-carrier" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_constitution_double_landing.py:78,79,88,89,97,98` — reason: 注释措辞「stale-pin update」记录无关原则计数更新，非断言字面量。
  - coincidental `tests/contract/test_clause_coverage.py:87` — reason: 同类「stale-pin update」注释。
  - coincidental `tests/contract/test_expression_gate_wiring.py:348,367,370` — reason: 同类注释措辞。
  - coincidental `tests/contract/test_user_facing_comprehension_section.py:242` — reason: 节标题含 `dangling-pointer guard` 字样，是无关守卫名，非本标签域。
  - coincidental `tests/contract/test_probe_nonentity_catalog.py:95` — reason: 「stale-pin update」注释。
  - coincidental `tests/contract/test_fast_fail_discipline.py:1307,1367` — reason: 计数断言尾注「stale-pin」，断言对象无关。
  - coincidental `tests/contract/test_criterion_subject.py:558` — reason: 同类注释。
  - coincidental `tests/contract/test_neutrality_budget.py:54,219` — reason: 同类注释与说明文字。
  - coincidental `tests/contract/test_wrap_up_wording_gate_safe.py:75` — reason: 同类注释。
  - coincidental `tests/unit/test_derive_validate.py:354` — reason: 断言无关字符串 `"step-budget-exceeded"`（子串命中，非 `budget-exceeded` 标签断言）。

### F-5 — count: owner 页 FACES 面数（11 → 12）

- **pattern**: `'len(FACES) == 11'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn "len(FACES) == 11" tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_pinning_owner_page.py:233` — current: `assert len(FACES) == 11` — expected re-pin: `assert len(FACES) == 12`；同时 `tests/contract/test_pinning_owner_page.py:40` `FACES = (` 元组追加第 12 面名「审计声明与语义」（既有 11 项逐字保留）。

### F-6 — count: owner 页三张闭集表的锚定键数（保持不变）

- **pattern**: `'len(keys) == 16'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn "len(keys) == 16" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_pinning_owner_page.py:330` — reason: 本特性不改写三张闭集表与计量单位，键数保持 16，断言不动。

### F-7 — token/count: contract.yaml 顶层键集合精确断言

- **pattern**: `'POST_110_FACT_KEYS|PRE_EXISTING_CONTRACT_KEYS'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn "POST_110_FACT_KEYS\|PRE_EXISTING_CONTRACT_KEYS" tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_declaration_facts.py:44,67,285,461,463-466` — current: `assert set(contract) - PRE_EXISTING_CONTRACT_KEYS == ({"registered_facts"} | POST_094_FACT_KEYS | POST_105_FACT_KEYS | POST_110_FACT_KEYS)` — expected re-pin: 新增常量 `POST_132_FACT_KEYS = {"pinning-declaration-kinds", "pinning-forms", "pinning-finding-labels", "pinning-scan-surface"}` 并入同一集合并集断言；既有键与断言保持。
  - coincidental `tests/contract/test_context_management_declarations.py:66,138` — reason: 该守卫仅做子集检查（`missing_pre_existing = ... - keys`），追加键不触发。

### F-8 — token: 命令模板路径引用

- **pattern**: `'templates/commands/plan.md|templates/commands/implement.md'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn "templates/commands/plan.md\|templates/commands/implement.md" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/helpers_introspection.py:59` — reason: 文档示例字符串，非断言。
  - coincidental `tests/contract/test_gate_wiring_081.py:166,169,191` — reason: 断言 implement 模板 § Feature Integration 存在，与新增的 Skill Delegation bullet 无关。
  - coincidental `tests/contract/test_baseline_preflight_contract.py:17,144` — reason: 断言 pre-flight 文本位于「follow its steps 1–9」之前；新 bullet 追加在 Outputs 之后，次序不变。
  - coincidental `tests/contract/test_closure_hard_gate.py:27` — reason: 读取 implement 模板的 closure 条款，不钉 bullet 列表或节数。
  - coincidental `tests/contract/test_fast_fail_discipline.py:1862,1958` — reason: 旧 FEATURE_WRITE_SURFACE 清单与注释；fast-fail 措辞扫描按 marker 行限定，新 bullet 不含 marker。

### F-9 — wording: `Skill Delegation` 节名

- **pattern**: `'Skill Delegation'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn "Skill Delegation" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_baseline_preflight_contract.py:18,145` — reason: 失败消息与注释中的定位说明，无对 bullet 数量或行号的断言。

### F-10 — count/inventory: 容器审计的脚本清单

- **pattern**: `'container-baseline|container_audit'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn "container-baseline\|container_audit" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_pinning_distribution.py:44,425,481,482,654,660,664,665` — reason: 该容器审计基线在 plan 起点已红（executables delta 27 / scanners delta 11，research M-10）；新增 `scripts/python/pin-audit.py` 只使同一已红断言多一条 delta 项，测试名不变；120 规格目录不改写（FR-002）。
  - coincidental `tests/contract/test_stateful_skill_surfaces.py:466,508` — reason: 该容器审计在 plan 起点已红（baseline diff 2900 路径、4 条 scanner-like，含 4 个既有脚本）；新增脚本只落在同一已红断言内，测试名不变；121 规格目录不改写。
  - coincidental `tests/contract/test_stateful_skill_surfaces.py:528` — reason: 无关的 probe-registry 行数断言；本特性不新增 probe 行。

### F-11 — token: framework-map 既有 path 断言

- **pattern**: `'\.specify/shared/definitions/pinning-definitions\.md'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn "\.specify/shared/definitions/pinning-definitions\.md" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_pinning_distribution.py:60,225` — reason: 该 framework-map 行守卫查找 `.specify/shared/...` 前缀而 map 现用源路径（基线已红）；新增行沿用源路径约定，不增加 `.specify/shared/...` 行。
  - coincidental `tests/contract/test_pinning_owner_page.py:28` — reason: 镜像字节一致断言的路径常量；owner 源与镜像保持 byte-identical。
  - coincidental `tests/integration/test_pinning_fresh_init.py:37` — reason: 既有 fresh-init 指针元组；本特性不改该元组或其断言。

### F-12 — wording: 缺席陈述（新字面量）

- **pattern**: `'声明缺席|absence of pin'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "声明缺席|absence of pin" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-13 — wording: owner 页既有 `_no_threshold_literals` 守卫（关键词邻数字正则）

- **pattern**: `'_no_threshold_literals|_THRESHOLD_LITERAL'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn "_no_threshold_literals\|_THRESHOLD_LITERAL" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_pinning_owner_page.py:81,174,388,655,656,870` — reason: 断言不修改（正则定义 / 调用 / 反例样本）；新增 owner 文本按 research R3 避开阈值字面量（关键词邻数字）与 `43008`，守卫保持绿。

## Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises — 本表承载列集，不定义值域。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 120 三件套与既有 pinning 守卫在位，可在不破坏既有闭集 / 计量 / 字节守卫的前提下扩展 | M-04/M-10：`pinning-definitions.md` 154 行 / guidelines 44 / pattern 38；守卫 1019 行 30 tests 与 669 行 11 tests、fresh-init 143 行 2 tests 在位；affected 钉值仅 FACES 计数与允许键集合（F-5/F-7） | verified | — |
| EP-002 | 声明层、脚本接口 helper 与预算 owner 在位且按现状接口可被只读消费 | M-06/M-07：`declaration_reader.py` 496 行、`script_interface_cli.py` 642 行；`skill-shape.py` 422 行，实测 SKILL.md 运行 rc 10（`slim-recommended`）；`.specify/skills/improve-skills/scripts/skill-shape.py` 运行时镜像在位 | verified | — |
| EP-003 | 镜像 / 命令副本生成器覆盖触达对子并可 `--check` / `--write` | M-02/M-03：`sync-mirrors.py --check` rc 0（六对 byte-identical + 6 projection ok）；`regen-command-copies.py --check` rc 0；`MIRROR_PAIRS` 含 `scripts → .specify/scripts`（strict）与 `shared → .specify/shared` | verified | — |
| EP-004 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增守卫，且既有失败名可冻结为名字级基线 | plan 为文档型阶段（测试预算 `not-run-docs-only`，未运行测试套件）；收集与冻结在 implement 起点执行 | unverified | — |
| EP-005 | `specify init` 的资产复制覆盖 `templates/` / `shared/` / `scripts/` / `skills/` 到 fresh 工作区（含新引擎、事实与更新后的命令副本） | M-11 探针：在受制裁临时根调用 `specify_cli.copy_local_templates(fresh, "qoder", "sh")`，`.specify/scripts/python/declaration_reader.py`、`script_interface_cli.py`、`.specify/shared/definitions/pinning-definitions.md`、`.specify/shared/declarations/contract.yaml`、`.specify/shared/declarations/facts/prompt-adherence-layers.yaml`、`.specify/skills/improve-skills/scripts/skill-shape.py`、`.qoder/commands/speckit.{plan,implement}.md` 全部落位；既有 `tests/integration/test_pinning_fresh_init.py`（2 tests）演示同一入口；新产物在 implement 后由新集成守卫复测 | verified | — |
| EP-006 | ai-harness 只读参考树在位（引擎、四份事实、owner 文档与 spec 104 目录），可据以端口语义 | M-08：`pin-audit.py` 812 行；事实 14 / 22 / 13 / 34 行；ah `pinning-definitions.md` 206、`pinning.md` 99、`pinning-patterns.md` 122 行；spec 104 契约 189 / 149 / 98 / 180 行与 `data-model.md` 186 行；spec 104 无 `research.md` | verified | — |
| EP-007 | 固定身份 worktree / branch / base 已就位，spec 目录由驱动手工 scaffold；`create-new-requirements.sh` 有意不运行 | M-17：branch `132-pinning-audit`、HEAD `2bdffee6a`、base `3ee961a17`；`create-new-plan.sh --json` rc 0 返回四变量；spec 目录含 requirements / checklists / journal / checkpoints / test-evidence | verified | — |

## Inherited Blockers

*Owner: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — 本表承载列集，不定义值域。*

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `120`: `.specify/features/120-pinning-methodology.md`, `.specify/specs/120-pinning-methodology/verification.md`
- `109`: `.specify/features/109-prompt-adherence.md`, `.specify/specs/109-prompt-adherence/verification.md`

依赖集依据：120 是本特性绑定的父特性（evolution spec，clarify 2026-12-18 绑定）；109 是两传感器边界的相邻 owner（只边界关系，无继承记录）。
三源抽取读数（2026-12-18 实测，research M-13）：120 与 109 的详情文件均无 `## Deferred` 节；120 的 verification 8 条 SC 状态全为 `pass`（无 blocked/deferred/partial、无 `deferred_tasks=` 行）；109 的 verification 9 条 SC 状态全为 `pass`、`deferred_tasks=` 为空 → 抽取集合为空（0 行待处置）。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | — | not-applicable | — | — | 零行读数：120 / 109 详情无 `## Deferred`、verification 无 blocked/deferred/partial 状态行、`deferred_tasks=` 为空；无继承记录待处置，不连接任何源行 |

## Complexity Tracking

N/A — Constitution Check 26 行全部 Pass，无 Fail / Partial 行需要理由。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-18):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 11 entities（E-1…E-11）+ 13 invariants（I-01…I-13）+ 16 validation rules（V-01…V-16） |
| Contracts | `contracts/` | 4 files, 33 clauses（C-01…C-33）：`declaration-and-emphasis`（C-01…C-09）、`audit-entry`（C-10…C-20）、`owner-and-sensors`（C-21…C-26）、`wiring-and-distribution`（C-27…C-33） |
| Quickstart | `quickstart.md` | 5 scenarios（S-1 作者流无命令；S-2 本阶段已执行只读基线；S-3 审计入口逐例声明；S-4 接线与分发逐例声明；S-5 阶段门复算） |
| Feature reference | `feature-ref.md` | 17 delivery roots + 7 mirror mapping rows + FR→clause 20 rows + SC→evidence 10 rows + cross-feature 5 rows + registry/lifecycle |
| Research | `research.md` | M-01…M-18 + R1…R10（`test-evidence/plan-measurements.txt`） |
| Evidence (evidence-sink class，证据落点类) | `test-evidence/`（规格子树 `.specify/specs/132-pinning-audit/` 内） | plan-gates.txt / plan-audit.md / plan.jsonl / plan-measurements.txt |

契约形态读数（2026-12-18，`clause_extract.py` 复算）：四份契约的条款定义行（`- **C-NN** ...`）均可提取；`pre-analyze-check --stage plan` 的门读数见 `test-evidence/plan-gates.txt`（以该门实际输出为准，本节不预写计数）。

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | US1 场景 1 | `tests/contract/test_pin_audit_engine.py`（CLI / JSON 键 / 排序 / 双跑一致 / 只读零写盘 / 四态退出 / 扫描面）输出 |
| SC-002 | US2 场景 1 | `tests/contract/test_pin_audit_declarations.py`（declaration_reader 读取、contract.yaml 登记、事实漂移与退出 2 反例）输出 |
| SC-003 | US1 场景 2 | `tests/contract/test_pin_audit_engine.py`（语法 / locator / 强调组 / 10 标签红绿矩阵）输出 |
| SC-004 | US2 场景 3 | `tests/contract/test_pin_audit_engine.py`（skills / instruction / shared 预算与 exception 类 fixture）输出 |
| SC-005 | US3 场景 1 | `tests/contract/test_pin_audit_owner.py` + `tests/contract/test_pinning_owner_page.py` + 109 基线字节差零记录 |
| SC-006 | US4 场景 1 | `tests/contract/test_pin_audit_wiring.py` + `tests/integration/test_pinning_audit_init.py` + `sync-mirrors.py --check` / `regen-command-copies.py --check` 输出 |
| SC-007 | US5 场景 1 | 经 `scripts/bash/run-tests.sh` 的新增与既有相关测试输出、冻结基线失败名 `comm -13`、`script-interface-check.py` 输出 |
| SC-008 | US6 场景 1 | `test-evidence/verbatim-check.txt`（requirements `**Input**` 逐字符比对） |
| SC-009 | US5 场景 3 | 相对 `3ee961a171565325fbab611b25f612746aa9c0ed` 的变更集归类记录、结构不变量与搜索读数 |
| SC-010 | US6 场景 2 | `test-evidence/` requirements 六项证据与 `requirements.jsonl`、plan 阶段 `plan-gates.txt` / `plan-audit.md` / `plan.jsonl` |
