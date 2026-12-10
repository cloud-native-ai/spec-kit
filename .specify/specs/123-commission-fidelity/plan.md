# Implementation Plan: 123-commission-fidelity — Commission Fidelity（委托保真）

**Branch**: `123-commission-fidelity` | **Date**: 2026-12-10 | **Spec**: `.specify/specs/123-commission-fidelity/requirements.md`
**Requirement → Feature**: `123-commission-fidelity` → Feature 123 Commission Fidelity（委托保真）
**Input**: Specification from `.specify/specs/123-commission-fidelity/requirements.md`（28 FR / 10 SC / A-01…A-10 / 4 RS / 6 EP；clarify 2026-12-10 五项裁决），`.specify/constitution.md` v1.21.0，本阶段 Phase 0 实测（`research.md`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=2`；`effective=not_evaluated`；`effective_reason=dependency-edge`。分区规则 `decompose-plan-v1`：U1 只读调研与测量（八问，`research.md`）→ U2 `research.md` → U3 `data-model.md` → U4 五份契约 → U5 `quickstart.md` + `feature-ref.md` → U6 `plan.md` 填充 → U7 三门与证据 → U8 同作者审计（两个只读作用域）→ U9 registry 推进与提交。两个审计派发同批发出（作用域不相交），但都是宿主内并行上下文、未产生 dispatch/settle 区间读数，故 `effective` 取字面 `not_evaluated`；写链后件消费前件落盘输出，按 `dependency-edge` 串行，证据形态 = 前件单元 id 与其完成指针（落盘文件 + `test-evidence/plan-audit.md`）。

## Summary

把「原文即准」从一个零散先例（`requirements.md` 的 `**Input**` 字段逐字保留原文）推广为一条**待落位原则草案**与一份**完整纪律 owner 文档**，并以**定向契约测试**锁住文档形态与指针一致性。本特性交付四件工件：① 原则草案 Principle XXV 逐字留在本规格（`.specify/constitution.md` 本线零改动，落位归线后干净上下文 `/speckit.constitution`）；② `shared/definitions/commission-fidelity-definitions.md` 五节完整纪律（规范载体 / 台账字段封闭集 / 要件四类与删除判别 / 回译程序 / 适用面映射），经既有镜像引擎投影到 `.specify/shared/definitions/`；③ 适用面映射**只声明不接线**——六个点名接触点逐点标注欠/不欠与一句判据，被点名文件本线零改动；④ `tests/contract/test_commission_fidelity.py` 六类结构断言（18 个测试函数），先红后绿、经唯一入口运行。

**零新增机制**：不新增 linter / 评分器 / 登记系统 / 新流程步骤 / 功能性脚本 / 新目录（FR-024）；执行形态 = 评审 + 按需的定向契约测试（宪法 IX）。映射的「欠台账」是现状读数，不是待办或改动指令（A-03 clarify 复核）。

**本特性不落位宪法**：原则只在规格内以「待落位」存在；`quickstart.md` 给出线后落位运行的入参与期望（FR-028 交接契约四项）。

## Technical Context

**Language/Version**: Markdown（owner 文档、规格产物与 five contracts）+ Python `>=3.8` 标准库 only（pytest 守卫模块；`pyproject.toml` 既有 `requires-python = ">=3.8"`，零新增依赖）。
**Primary Dependencies**: 无新增——复用 `scripts/python/sync-mirrors.py`（镜像投影）、`scripts/bash/run-tests.sh`（唯一测试入口）、`scripts/python/closure-acceptance-check.py`（只读继承抽取，仅本阶段测量）、pytest（既有）。
**Storage**: 无存储、无运行时目录、无 `.gitignore` 规则。台账落点是转述工件自身（FR-009）；本特性不新建台账存储根。证据落既有 `test-evidence/`。
**Testing**: `bash scripts/bash/run-tests.sh`（pytest；缺省并行档，路径选择透传）。本阶段为文档型阶段：`targeted-set-v1` 不选任何可执行面测试，E3 行记 `not-run-docs-only`（六项缩减字段）；本阶段的只读测量命令（镜像基线、收集能力、解析原型、继承抽取）执行并记录于 `test-evidence/plan-measurements.txt`，不构成测试运行。全量失败名基线按既定预算时序在 implement 派发前由驱动冻结（PA5）。
**Target Platform**: 框架仓（framework sources + `.specify/` 运行时镜像）；下游项目经既有 publish → install → `specify init` / refresh 获得 owner 文档。
**Project Type**: documentation / prompt framework（Markdown + pytest 守卫；无运行时服务、无 UI、无网络）。
**Performance Goals**: 无运行时性能目标；守卫是对小文档的结构解析，毫秒级。
**Constraints**: 变更集 MUST ⊆ 允许差异集 ①–⑥（SC-007）；MUST NOT 修改 `.specify/constitution.md`、六个接触点文件、`templates/commands/review.md`；镜像与测试以**相对判据**记录（FR-027）；两顶帽子（宪法 XI，概念权威 `shared/definitions/dogfooding-definitions.md` § 2）——owner 文档落框架源、`.specify` 副本只经同步引擎生成。
**Scale/Scope**: 2 个共享交付根文件（1 新建 owner 文档 + 1 新建守卫模块）+ 1 个镜像副本 + spec 子树 6 份 plan 产物（5 契约）+ 2 个 registry 载体；零新脚本、零新目录。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 契约测试路径沿用 A-09 缺省**：`tests/contract/test_commission_fidelity.py` 为单一具名路径，不改名；SC-007 允许集按此读取。
- **PA2 — owner 文档的可解析文法固定为五锚**：五节标题逐字（C-05）；字段表头 `| 字段 | 语义 | 必填条件 |`；两行取值域声明（C-08）；`### 要件 N：` + `- changes: ` / `- unchanged: `（C-11/C-12）；`### 步骤 N：` + `- 输入：` / `- 输出：` / `- 判定：`（C-14）；映射表头 `| 接触点 | 路径引用 | 欠/不欠 | 判据 |`（C-17）。该文法已由解析器原型实测（`research.md` M-10）。
- **PA3 — 映射现状读数 = 5 欠 / 1 不欠**：六项成员的逐行归属与判据由 owner 文档 § 适用面映射单一拥有（FR-019；本 plan 不复述成员清单）。设计判断的要点是该读者口径：规范锚已在位的转述面读为「不欠」，其余行动前转述面读为「欠台账」；读数是设计判断，不是义务施加（A-03）。
- **PA4 — 同作者评分已委派**：Constitution Check 与生成后质量门的评分对象是本会话作者所写，按 `.specify/shared/workflow/objective-analysis-gate.md` 委派两个不相交作用域的只读审计（宪法合规 / 生成后质量与完整性），派发须携 fast-fail 注入句并回传显式异常行；发现与处置记录在 `test-evidence/plan-audit.md`。
- **PA5 — 失败名基线冻结在 implement 入口**：本阶段不跑全量；全量 `--names-out` E2 行由驱动在 implement 派发前写入状态脊（`skills/external/sdd-loop-driver/references/efficiency-model.md` § 2 的两槽位预算）；SC-009 的「零新增失败名」以该冻结基线为 referent。
- **PA6 — 不加 framework-map 行与 glossary 行**：`shared/definitions/framework-map.md` 与 `.specify/glossary.md` 均**不在** SC-007 允许差异集 ①–⑥ 内；本线的可发现性由规格、Feature 详情与 owner 文档路径承载；登记动作归后续治理（非本线）。
- **PA7 — 原则草案与 owner 文档的互不转述锚**：原则草案不含字段表（表行 = 0）；owner 文档不含 Rationale 结论句字面「以更窄的范围正确地做错的事」与六条义务项的 Bold 引导字面；测试按这两个锚断言「不转述」。
- **PA8 — 本阶段为文档型阶段**：E3 `not-run-docs-only`（六项缩减字段：stage / row_type / status / selection_basis / changed_paths / evidence_ptr）；三门读数落 `test-evidence/plan-gates.txt`。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表判据范围是**本阶段（plan）的产物与设计裁决**。`Expected Artifact Set` 中 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段的交付，其合规性由 review 阶段按同一张表复核；因此行 IV / VII 以「本阶段不产实现代码」判 Partial/Pass 不与制品集收录 implement 交付相矛盾。

**Core Principles Compliance**（rendered from `.specify/constitution.md` v1.21.0，24 条原则按出现顺序逐条派生）：

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（28 FR / 10 SC）派生；五份契约 28 条款逐条挂 FR；`feature-ref.md` 声明交付根与 FR→条款表 |
| II | Feature-Centric Development | ✅ Pass | Feature 123 在本阶段 `Draft → Planned`（registry 行 + 详情文件）；无其他 Feature 状态变更 |
| III | Intent-Driven Development | ✅ Pass | 用户案例（范围收缩 / 质量与受众丢失）→ 六条义务项 → 契约条款；A-01…A-10 与 PA1…PA8 披露全部裁决 |
| IV | Test-First & Contract-Driven Implementation | ⚠ Partial — see Complexity Tracking | 模板类特性（宪法 VII 条款）：交付物是 Markdown 文档 + 一个结构守卫模块；守卫先红后绿（C-22），无运行时产品代码 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册 / 配置 / tier / 指令符号链接变更 |
| VI | Continuous Quality & Observability | ✅ Pass | 相对判据（FR-027）；守卫变异腿；机制侧修复（owner 文档 + 守卫）而非实例补丁；无 `.bak` |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 独立绑定 123（reuse-first 复扫保留）；状态上限 `Planned`；plan 集由已验证规格派生 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数全部来自实读与引擎执行（M-01…M-12）；`research.md` 记录命令与输出 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 零新增 linter / 评分器 / 登记系统 / 流程步骤 / 脚本（FR-024）；映射只声明（T-001）；守卫只判文档结构（T-003） |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新文档名 imitates 同类 `*-definitions.md` 兄弟；无保留文件名占用；`.specify/specs/` 布局不变 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：owner 文档落框架源，`.specify` 副本经既有同步引擎生成；修复落机制侧（owner + 守卫），下一次执行自然携带 |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用镜像引擎、唯一测试入口、闭包引擎（只读测量）；零新脚本 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 强化 Task Understanding（委托语义在转述链不丢失）与 Change Validation（文档形态被守卫锁住）；claim 以实测读数支撑，无评分面 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 运行时 owner = owner 文档；规格（FR 与原则草案）= 日期化设计来源（A-04／C-25）；测试字面量 = 测试钉值；`data-model.md` 不援引设计来源例外，其投影句把成员集的唯一来源让渡给 owner 文档路径（落在 SC-006 计数规则 (c) 之外）；SC-006 计数 = 1 由 review 检索记录判定；`disposition` 同形不同义已消歧（`research.md` C-D2） |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | owner 文档与 quickstart 按读者基线撰写；只按路径引用 XV owner，不复述其枚举（requirements § 边界：与既有原则与特性的关系，逐条「判定方式」句） |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 测量偏差（Input 计数 100→101、`disposition` 同形词）就地纠正并披露（`research.md` C-D2/C-D3）；审计派发携注入句并要求异常行（PA4） |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新目录；证据落既有 `test-evidence/`；测量用内联临时脚本、不落仓 |
| XVIII | Grounded Naming | ✅ Pass | 三术语按用户词与规格 Key Entities（C-26）；文件名模仿兄弟体例 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径即语义（`commission-fidelity-definitions.md`）；owner 文档开篇自声明五个面；单一信息维度 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 守卫为小结构断言，经唯一 runner 默认并行档；不改 runner 参数；无时长注册表 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 零新脚本；守卫是 pytest 模块（`pytest-module` 排除，C-23）；复用引擎已合规 |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本阶段在 T0/T1 重读锚点与规则；方向判定记录于 `test-evidence/plan-audit.md` |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更 AI 撰写；review 按 `.specify/workflow/git.md` 的合并历史评审；无第二 review 台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；owner 文档是定义文档；守卫是 pytest 模块；映射不触碰任何 surface 的 classification 标记 |

**Gates Status**: ⚠ 1 partial — Principle IV 为 `Partial (justified)`（宪法 VII 模板类条款）；无 Fail 行。

**Re-check after Phase 1**: 2026-12-10 — 设计产物（`data-model.md`、五份契约、`quickstart.md`、`feature-ref.md`、`research.md`）落盘后复跑本表：24 行维持原判（IV 仍 `Partial (justified)`，其余 Pass）；复检要点：① C-07/C-08 的两张解析面与 `research.md` M-10 的实测一致；② C-17 的六点名覆盖在 `data-model.md` E-6 与 `quickstart.md` 均可追溯；③ C-22 的红先义务与 SC-010 的证据路径一致。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — 映射只声明不接线：六个接触点在本线保持现状

- **decision**: 本特性只交付 owner 文档内的适用面映射声明（逐点路径引用 + 欠/不欠现状读数 + 一句判据），MUST NOT 修改任何被点名的接触点文件；接线（在 run-agent / stage-prompts / create-* / review 记录内实际嵌入台账与回译）留给后续特性。
- **antithesis**: 在本线直接接线——给 run-agent 派发载荷嵌入台账模板、给 stage-prompts 骨架加回译校验步骤、给 create-* 的转述面加台账行；当「保真义务必须在真实接触面立即生效、而声明层无人消费」时它更优——缺口在本线即被闭合，而不是等着一个可能不来的后续特性。
- **binding_constraints**:
  - pole_a: 宪法 IX 与 FR-024 禁新增机制；FR-018 把映射定义为声明、把接线排除在本线之外；SC-007 的允许差异集 ①–⑥ 不含任何接触点文件——接线会使范围判定直接失败。
  - pole_b: 声明若完全无人执行，真实流程中的静默压缩仍在发生；本线的价值依赖后续接线特性兑现。
- **discriminating_evidence**: 对照 `requirements.md` § 边界与 SC-007 允许差异集，检查六个点名接触点（含 `templates/commands/review.md`）是否落在本线允许改动集内；结果二值：全部不在（声明方案成立）/ 任一在（反题成立，必须接线）。实测（2026-12-10 路径在位 7/7）：**全部不在**。
- **expected_sacrifice**: SC-005 Source ↓ 覆盖读数只是条文声明而非运行行为——六个「欠台账」的缺口在本线与后续可预见窗口内保持存在，映射的价值取决于接线特性是否到来；该牺牲由 review 的映射行可解析性与范围交集空读数计收。
- **revision_trigger**: 出现两次以上「真实委托在映射已声明的接触点上再次发生语义丢失、且 review/analyze 点名该接触点」的记录 → 重开，评估把该接触点的接线升格为独立特性的优先级并明确排期。

### T-002 — 原则不落位宪法：本线只交付「待落位草案」

- **decision**: 原则以「待落位原则草案」形态逐字留在本规格；`.specify/constitution.md`、宪法模板、`manage-constitution` MUST-include 清单与守卫计数钉在本线全部零改动；落位由线后一个干净上下文子代理执行 `/speckit.constitution`。
- **antithesis**: 在本线直接落位——同一变更里完成宪法新增原则、模板同步、MUST-include 清单与守卫计数钉的连锁更新；当「原则的治理效力必须与纪律交付同批生效、不接受二段式递交」时它更优——避免「纪律已存在但原则未生效」的窗口。
- **binding_constraints**:
  - pole_a: FR-003 与 dispatch 明令 MUST NOT 修改 `.specify/constitution.md`；A-02 要求草案逐字不精化；A-08 把最终编号与 `x.y.z.ddd` 版本裁决权交给落位运行——本线自行落位会篡夺该裁决权并可能精化措辞。
  - pole_b: 在落位完成前，原则对其它流程没有治理效力；「待落位」可能被误读为宪法现状断言（FR-028 已明令禁止该读法）。
- **discriminating_evidence**: 检查本仓是否已存在承载落位的治理通道与连锁同步机制——`/speckit.constitution`（`skills/internal/manage-constitution/SKILL.md`）、模板 `templates/constitution-template.md`、双落地守卫（template 23 / live 24 / skill 16 / watchlist 11）与 SIR 惯例是否在位；结果二值：在位（二段式可执行、本线不落位成立）/ 不在位（反题成立）。实测（M-07/M-08）：**全部在位**。
- **expected_sacrifice**: SC-007 Source ↓ 宪法排除在变更集之外意味着本线的范围闭合以「原则尚无法定效力」为代价——读者在宪法中看不到这条原则，直到线后落位运行完成；该代价由 FR-028 的收尾披露与 quickstart 的入参期望显式承接。
- **revision_trigger**: 若线后落位运行在本规格 / owner 文档之外发现了新的入参形态或新裁决点（即交接契约四项不足以指导落位），或落位被连续两轮挂起 → 重开，评估把落位并入本线或修订交接契约。

### T-003 — 结构契约测试是唯一机械守卫：不建运行时保真检测器

- **decision**: 本线的机械守卫只是一个结构契约测试模块——它判 owner 文档的五节、字段封闭集、取值域、判别样例、回译四步、映射覆盖与指针一致性；保真义务在运行时的执行形态是评审加台账写作，不引入任何扫描转述工件、自动检测缺台账的运行时检测器。
- **antithesis**: 建一个运行时保真检测器——在派发链上扫描 brief / 载荷 / 记录，自动发现「无台账的转述」并告警或阻断；当「静默压缩的真实发生频率高到评审不可覆盖、且自动检测的假阳性可控」时它更优——它直接观测行为，而不是文档形态。
- **binding_constraints**:
  - pole_a: 宪法 IX 与 FR-024 禁新增 linter / 评分器 / 登记系统 / 流程步骤；FR-023 把测试能力封闭在文档结构与封闭集之内；台账落点是转述工件自身（FR-009），没有集中存储可供扫描——检测器将被迫新建第二状态面。
  - pole_b: 结构测试绿不等于保真被执行——一个结构完整但语义不忠的台账能通过全部断言，运行时的静默压缩仍不可见。
- **discriminating_evidence**: 检查本仓既有 prose 纪律（XV / XIV / XVI / XXIV）的执行形态是否一律为「评审 + 定向契约测试」而非运行时检测器，并检索仓内是否已存在任何转述保真的运行时检测实现（`grep -rniE 'commission fidelity|委托保真|fidelity ledger|保真台账'` 于源树）；结果二值：既有纪律皆无运行时检测器且本域零实现（决策成立）/ 存在先例且可复用（反题成立）。实测（M-02 零命中；宪法 XV/XIV/XVI 正文均自述「评审 + targeted contract tests」）：**成立**。
- **expected_sacrifice**: SC-009 Source ↓ 「测试全绿」只证明文档形态与封闭集完备，不证明任何一次真实转述的保真；守卫绿与行为正确之间的空隙只能由评审与台账纪律自行承担；该牺牲由新守卫只断结构（C-23）与 review 的断言集合审计计收。
- **revision_trigger**: 出现两次以上「结构测试全绿但评审发现真实转述静默压缩」的记录 → 重开，评估一个只读、零存储的运行时检查形态（并先修订 FR-024 的新增机制禁令，而非在本线静默扩权）。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/123-commission-fidelity/
├── requirements.md      # Specification (/speckit.requirements / clarify 输出 — 本阶段只读)
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output — 八问调研（Q1–Q8）、实测读数 M-01…M-12、冲突消歧 C-D1…C-D4
├── data-model.md        # Phase 1 output — E-1…E-6、I-01…I-12、V-01…V-16
├── quickstart.md        # Phase 1 output — 线后 /speckit.constitution 入参与期望（S-1…S-3）
├── contracts/           # Phase 1 output — 五份契约（principle-and-owner / ledger-and-classes / mapping / contract-test / scope-and-handoff；C-01…C-28）
├── feature-ref.md       # Phase 1 output — 共享交付根声明、FR→条款表（28 行）、SC→证据表（10 行）、跨特性边界
├── test-evidence/       # 阶段证据（既有目录：measurements / gates / stage-status 行 / red-first）
├── tasks.md             # Phase 2 output (/speckit.tasks command — NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
shared/definitions/                    # 新增 commission-fidelity-definitions.md（唯一 owner，五节完整纪律）
.specify/shared/definitions/           # 镜像副本（sync-mirrors.py 生成，绝不手写）
tests/contract/                        # 新增 test_commission_fidelity.py（结构守卫，18 个测试函数）
```

**Structure Decision**: 本特性落在三个既有目录上，**唯一新建的框架源文件**是 `shared/definitions/commission-fidelity-definitions.md`；镜像副本由既有同步引擎生成；守卫模块落既有 `tests/contract/`。零新顶层目录、零新运行时目录、零新脚本。`.specify/specs/123-commission-fidelity/` 子树是标准规格产物面。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/123-commission-fidelity/plan.md` | standard-spec-stage | create | 本文件 |
| `.specify/specs/123-commission-fidelity/research.md` | standard-spec-stage | create | Phase 0 八问调研 |
| `.specify/specs/123-commission-fidelity/data-model.md` | standard-spec-stage | create | E-1…E-6 设计投影 |
| `.specify/specs/123-commission-fidelity/quickstart.md` | standard-spec-stage | create | 线后落位入参与期望 |
| `.specify/specs/123-commission-fidelity/contracts/principle-and-owner.contract.md` | standard-spec-stage | create | C-01…C-06 |
| `.specify/specs/123-commission-fidelity/contracts/ledger-and-classes.contract.md` | standard-spec-stage | create | C-07…C-16 |
| `.specify/specs/123-commission-fidelity/contracts/mapping.contract.md` | standard-spec-stage | create | C-17…C-19 |
| `.specify/specs/123-commission-fidelity/contracts/contract-test.contract.md` | standard-spec-stage | create | C-20…C-23 |
| `.specify/specs/123-commission-fidelity/contracts/scope-and-handoff.contract.md` | standard-spec-stage | create | C-24…C-28 |
| `.specify/specs/123-commission-fidelity/feature-ref.md` | standard-spec-stage | create | 共享交付根声明 |
| `.specify/specs/123-commission-fidelity/verification.md` | standard-spec-stage | create | implement 阶段产出（`/speckit.implement`）；本阶段不创建，但它是本制品集的成员 |
| `.specify/specs/123-commission-fidelity/requirements.md` | standard-spec-stage | modify | 由 requirements / clarify / analyze 修复阶段修改；**plan 阶段只读**，不改 FR/SC 语义 |
| `shared/definitions/commission-fidelity-definitions.md` | feature-delivery | create | 唯一 owner 文档（五节完整纪律） |
| `.specify/shared/definitions/commission-fidelity-definitions.md` | feature-delivery | create | 镜像副本（`sync-mirrors.py --write --only shared` 生成） |
| `tests/contract/test_commission_fidelity.py` | pinned-test | create | 六类结构断言，18 个测试函数；pytest 模块（不属脚本接口契约必需集） |
| `.specify/features/123-commission-fidelity.md` | lifecycle-target | modify | `Draft → Planned` + plan 事实 |
| `.specify/features.md` | lifecycle-target | modify | 索引行状态与 Last Updated |

- **Lifecycle target**: present — `.specify/features/<ID>.md` 详情文件与 `.specify/features.md` 索引行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。

### Mirror Obligations

**Baseline measured before the edit**（2026-12-10，`python3 scripts/python/sync-mirrors.py --check --only shared`）：rc 0；`ok shared/ == .specify/shared/ (138 files, byte-identical)`。判据为**本 spec 触及的镜像对无 NEW drift**，绝不写预先断言的绝对通过。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/definitions/commission-fidelity-definitions.md` | `.specify/shared/definitions/commission-fidelity-definitions.md`（pair `shared → .specify/shared`，lenient，无排除） | `python3 scripts/python/sync-mirrors.py --check --only shared` — 与编辑前基线比较无**新增**漂移；`cmp` 新对逐字节一致 |
| `tests/`、`.specify/specs/123-commission-fidelity/`、registry 载体 | —（无镜像 / 无分发义务） | 登记为 no-mirror surfaces；`feature-ref.md` § 镜像映射同表 |

`templates/commands/` 与 per-tool 命令副本**不在本变更集内**（零命令模板改动）；`.specify/templates/commands/` 已 RETIRED，本特性不涉及 `regen-command-copies.py`。

## Fact Impact Sweep

**Record shape**: this section carries one instance of the fact-impact-sweep record; the feature spec's `contracts/contract-test.contract.md` and `data-model.md` V-01…V-16 refine the per-fact and per-hit field sets. Do not define a second shape.

**Scope**: `tests/`（`--include=*.py`）——扫描面的判据是「既有钉住断言的宿主树」；本特性新增/修改的 token 与措辞若会改动既有断言，只可能通过 `tests/` 下的断言发生。所有命令以仓库根为相对基准、可复算。
**Reading**: no affected hits（9 条事实类；两条有命中，全部 `coincidental`；零条 `affected`）

### F1 — token: owner 文档与测试模块的文件名/概念词

- **pattern**: `'commission-fidelity|commission_fidelity|commission fidelity|委托保真'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E 'commission-fidelity|commission_fidelity|commission fidelity|委托保真' tests/`
- **hits**: 无命中（grep 退出码 1）。显式零命中读数。

### F2 — token: 台账字段名与新概念词

- **pattern**: `'source_span|target_span|fidelity ledger|保真台账'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E 'source_span|target_span|fidelity ledger|保真台账' tests/`
- **hits**: 无命中（grep 退出码 1）。显式零命中读数。

### F3 — token: 台账取值域新字面

- **pattern**: `'excluded-with-reason'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py 'excluded-with-reason' tests/`
- **hits**: 无命中（grep 退出码 1）。显式零命中读数。

### F4 — wording: 待落位标记

- **pattern**: `'待落位|pending-landing|Pending-landing'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E '待落位|pending-landing|Pending-landing' tests/`
- **hits**: 无命中（grep 退出码 1）。显式零命中读数。

### F5 — token: 草案编号

- **pattern**: `'\bXXV\b'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E '\bXXV\b' tests/`
- **hits**: 无命中（grep 退出码 1）。显式零命中读数；草案编号不构成编号预留，未来落位改变编号也不触碰既有测试。

### F6 — wording: 回译概念词

- **pattern**: `'回译|back-translation|Back-Translation'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E '回译|back-translation|Back-Translation' tests/`
- **hits**: 无命中（grep 退出码 1）。显式零命中读数。

### F7 — count: shared 镜像文件计数的字面 `138`

- **pattern**: `'(^\|[^0-9])138([^0-9]\|$)'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E '(^|[^0-9])138([^0-9]|$)' tests/`
- **hits**:
  - coincidental `tests/contract/test_validate_tasks_green_semantics.py:1` — 当前文本 `"""Contract test: the `[green:]` tag's marker semantics in `validate-tasks.py` (T138, F-093-004).` — 理由：`T138` 是任务号，不是镜像文件计数；镜像基线计数（138 → 落盘后 139）没有任何测试以数值钉住（`test_mirror_parity_suite.py` 逐目录遍历比较）。
  - coincidental `tests/contract/test_validate_tasks_green_semantics.py:20` — `0 dangling (T138's own acceptance reading);` — 理由同上。

### F8 — wording: Input 先例句

- **pattern**: `'User description'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py 'User description' tests/`
- **hits**: 无命中（grep 退出码 1）。显式零命中读数；先例计数（`research.md` C-D3）只作 dated record。

### F9 — token: 台账 `disposition` 与验收 `Disposition` 的同形词（消歧读数，非变更事实）

- **pattern**: `'disposition'`（整词匹配；执行时以 `grep -w` 施加，命令见下行）
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -w disposition tests/ | wc -l`；`grep -rl --include=*.py -w disposition tests/ | wc -l`
- **hits**: 262 处 / 66 个文件（2026-12-10 实测），全部 `coincidental` — 理由：它们是其它 artifact 的字段/术语（如 `test_cleanup_idempotency.py` 的 `DISPOSITION_SCHEMA`、`test_settlement_carriers.py` 的 settlement dispositions、以及 acceptance-hardening 的 `Disposition` 域 `resolved/inherited/not-applicable`）。本特性的台账字段 `disposition` 只出现在**新** owner 文档与新守卫内，值域 `deferred/excluded-with-reason/asked` 与上述不交；无任何既有断言读取本特性的新文件。逐类归并见 `research.md` C-D2。

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this plan carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 本仓已有「`requirements.md` 的 `Input` 字段逐字保留原文」的先例且广泛存在，本原则的推广有仓内事实基础 | M-03：当前 101 个文件携带该形态（含本规格；需求阶段 dated record 为 100，增量即本规格自身） | verified | — |
| EP-002 | 「委托保真」在本仓无既有 owner 或第二份定义，新 owner 文档是新增概念而非既有能力的改写 | M-01 / M-02：零命中；`decommission` 同形词已消歧（C-D1） | verified | — |
| EP-003 | 映射声明点名的七个路径（六接触点 + 命令面）全部在位，映射可仅以路径引用成立 | M-04：7/7 present（逐一 `test -f`） | verified | — |
| EP-004 | 既有 `scripts/python/sync-mirrors.py` 能把 `shared/definitions/` 下的新 owner 文档同步到 `.specify/shared/definitions/`（镜像映射覆盖该目录） | M-05：pair `shared → .specify/shared`（lenient、无排除）；`--check --only shared` rc 0、138 文件逐字节一致 | verified | — |
| EP-005 | 契约测试可在 owner 文档落盘后确定性解析其五节、字段封闭集与判别样例（文档形态可由测试与 owner 文档共同固定） | M-10：解析器原型在文法样例上全项通过（字段 5、域 3/3、每类 1/1、四步×三要素、映射 6 行、三负例全 False + 一正例 True） | verified | — |
| EP-006 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集 `tests/contract/test_commission_fidelity.py`，且既有失败名可冻结为名字级基线 | M-06：`--collect-only tests/contract/test_anchor_definitions.py` → `5 tests collected`、rc 0（路径选择与收集经唯一入口生效）；`--names-out` 的名称级失败清单是 runner 的既有能力（`run-tests.sh --help` 实测）；**证据范围**：名称级基线的实际冻结是 implement 派发前的驱动动作（PA5），本阶段只验证机制 | verified | — |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else. The dependency set these rows are extracted from MUST be declared in this section.

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `051`: `.specify/features/051-user-facing-comprehension.md`, `.specify/specs/051-user-facing-comprehension/verification.md`
- `052`: `.specify/features/052-fast-fail-principle.md`, `.specify/specs/052-fast-fail-principle/verification.md`
- `113`: `.specify/features/113-surface-interface-classification.md`, `.specify/specs/113-surface-interface-classification/verification.md`
- `122`: `.specify/features/122-super-sub-channel.md`, `.specify/specs/122-super-sub-channel/verification.md`
- `109`: `.specify/features/109-prompt-adherence.md`, `.specify/specs/109-prompt-adherence/verification.md`
- `005`: `.specify/features/005-constitution-command.md`（`005` 无 spec 目录，只有详情文件；无 `verification.md` 可声明）

抽取读数（`research.md` Q8，由 `scripts/python/closure-acceptance-check.py` 的抽取函数实测）：14 行——`051` 六条 `partial`/`deferred` SC 行 + `deferred_tasks`；`052` 五条 `partial`/`deferred` SC 行 + `deferred_tasks`（`(none)` 字面按引擎语法产出行）；`122` 一条 `deferred_tasks`。`113` / `109` 全部 `pass` 且 `deferred_tasks=` 为空、`005` 无抽取源，均产零行（读数，非处置）。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `051:SC-001_status` | not-applicable | — | this-slice | 051 自身的验收读数（独立评审者待补）；本特性不消费其测量，边界是语义的（XV 输出读者 vs 本条输入保真） |
| 2 | `051:SC-002_status` | not-applicable | — | this-slice | 同上：051 的 partial 读数属该特性验收状态，不是本特性的前提 |
| 3 | `051:SC-005_status` | not-applicable | — | this-slice | 同上 |
| 4 | `051:SC-006_status` | not-applicable | — | this-slice | 同上（deferred 原因为 051 的独立读者样本） |
| 5 | `051:SC-007_status` | not-applicable | — | this-slice | 同上 |
| 6 | `051:SC-018_status` | not-applicable | — | this-slice | 同上 |
| 7 | `051:deferred_tasks` | not-applicable | — | this-slice | 051 自身链的延期任务（T034/T060/T061），不属本切片；无继承测量 |
| 8 | `052:SC-001_status` | not-applicable | — | this-slice | 052 自身验收读数（完整文档复跑缺口）；本特性不消费 |
| 9 | `052:SC-007_status` | not-applicable | — | this-slice | 同上（清单移动留痕样本不可测，属 052 的范围） |
| 10 | `052:SC-008_status` | not-applicable | — | this-slice | 同上（独立读者样本缺口） |
| 11 | `052:SC-009_status` | not-applicable | — | this-slice | 同上 |
| 12 | `052:SC-015_status` | not-applicable | — | this-slice | 同上 |
| 13 | `052:deferred_tasks` | not-applicable | — | this-slice | 值为 `(none) —— 2026-09-24 归零…` 的非空字面（引擎按语法产出行）；实义为空清单，不继承任何任务 |
| 14 | `122:deferred_tasks` | not-applicable | — | this-slice | 122 自身的延期任务（T051，全量第二槽位）；本线不消费该槽位；122 与本文的边界是派发载荷接触点（只声明、不接线） |
| 15 | — | not-applicable | — | — | `113` / `109` / `005` 零行读数：`113` / `109` 的 `verification.md` 全部 `SC-*_status=pass` 且 `deferred_tasks=` 为空；`005` 无 spec 目录、详情无 `## Deferred`；六依赖详情均无 `## Deferred`。本行处置的是抽取为空的读数，不连接任何源行 |

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| IV. Test-First & Contract-Driven Implementation — `⚠ Partial (justified)`（template-only） | 本特性无运行时产品代码：交付物是一份 Markdown owner 文档、一份规格产物集与一个结构守卫模块；守卫验证的是文档内容、封闭集与指针形态——正是宪法 § VII 的 NON-NEGOTIABLE **Template-only features** 条款所指的类。守卫仍按先红后绿（C-22）交付。 | 判 `✅ Pass` 会宣称一个本特性并不交付的运行时 Test-First；兄弟模板类计划（116 / 119 / 120 / 121）均按同一路线记 `Partial (justified)`。 |

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts read from the written files, 2026-12-10):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 6 entities（E-1 OriginalCommission / E-2 Restatement / E-3 LedgerEntry / E-4 LoadBearingElement / E-5 BackTranslationRun / E-6 RestatementSurface）+ 12 invariants（I-01…I-12）+ 17 validation rules（V-01…V-17） |
| Contracts | `contracts/` | 5 files, 28 clauses: `principle-and-owner.contract.md`（C-01…C-06）、`ledger-and-classes.contract.md`（C-07…C-16）、`mapping.contract.md`（C-17…C-19）、`contract-test.contract.md`（C-20…C-23）、`scope-and-handoff.contract.md`（C-24…C-28） |
| Quickstart | `quickstart.md` | 3 scenarios（S-1 入参组装 executed；S-2 落位运行 disclaimed per example with premises；S-3 落位后核验 disclaimed per example with premises） |
| Feature reference | `feature-ref.md` | 共享交付根 1 条 + 镜像映射 + FR→条款表（28 行，含契约文件列）+ SC→证据表（10 行）+ 跨特性边界（10 行） |
| Research | `research.md` | Q1–Q8 + M-01…M-12 实测 + C-D1…C-D4 消歧 |

契约形态读数（2026-12-10，以 `scripts/python/clause_extract.py` 的 `form_of()` / `extract_clauses()` 实跑得出，非记忆）：五份契约文件的 `form_of()` 全部读为 `md-bold-closed`；逐文件条款数依次为 `contract-test` 4（C-20…C-23）/ `ledger-and-classes` 10（C-07…C-16）/ `mapping` 3（C-17…C-19）/ `principle-and-owner` 6（C-01…C-06）/ `scope-and-handoff` 5（C-24…C-28），合计 **28**，与 FR-001…FR-028 一一对应。

**Phase 0 期望与实际输出的漂移**：Phase 0 预期映射表的「review 记录」路径可能只需一个文件；实际 A-10 要求同行点名 `skills/internal/review-feature-quality/SKILL.md` 与 `templates/commands/review.md` 两者（`mapping.contract.md` C-17 已按此固定）。另：`Input` 先例计数自 dated record 的 100 变为当前 101（增量为本规格自身），已在 `research.md` C-D3 记录而不回写历史读数。
