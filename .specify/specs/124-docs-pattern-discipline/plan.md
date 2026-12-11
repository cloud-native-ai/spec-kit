# Implementation Plan: 124-docs-pattern-discipline — Documentation Pattern Discipline（文档模式化与索引纪律）

**Branch**: `124-docs-pattern-discipline` | **Date**: 2026-12-11 | **Spec**: `.specify/specs/124-docs-pattern-discipline/requirements.md`
**Requirement → Feature**: `124-docs-pattern-discipline` → Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律）
**Input**: Specification from `.specify/specs/124-docs-pattern-discipline/requirements.md`（23 FR / 10 SC / 12 assumptions / 9 RS / 6 EP；clarify 2026-12-11 五项裁决已回写），`.specify/constitution.md` v1.22.0，本阶段 Phase 0 实测（`research.md`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=2`；`effective=not_evaluated`；`effective_reason=dependency-edge`。分区规则 `decompose-plan-v1`：U1 只读调研与测量（Q1–Q8，`research.md`）→ U2 `research.md` → U3 `data-model.md` → U4 五份契约 → U5 `quickstart.md` + `feature-ref.md` → U6 `plan.md` 填充 → U7 三门与证据 → U8 同作者审计（两个只读作用域）→ U9 registry 推进与提交。写链后件消费前件落盘输出，按 `dependency-edge` 串行，证据形态 = 前件单元 id 与其落盘指针（文件 + `test-evidence/plan-audit.md`）。两个审计派发同批发出（作用域不相交），但都是宿主内并行上下文、未产生 dispatch/settle 区间读数，故 `effective` 取字面 `not_evaluated`。

## Summary

把用户委托的两条文档纪律从习惯变成可判定规则与机械守卫：

- **R1 内容纪律**：`docs/` 文档只写抽象设计模式；可被代码/机器工件权威记录的具体事实只可按路径/锚点指针引用（派生投影 MUST 携带 [[STR-001]] `Source:` 指针行）；判别由两问（owner 问 + 漂移问）+ **唯一三态判定表**（S1 / S2 / S3，表体归 requirements FR-004）可复算；四条封闭边界（owner 文档 / 带日期记录 / 测试钉值豁免 + 主体集 = `docs/` 与两技能产出）。
- **R2 导航纪律**：文档开头声明 Readers/Purpose 两行（简称；逐字形 = `**Readers**:` / `**Reading scenario**:`，复用既有 reader 面标记）；每份文档 MUST 可经**索引链传递闭包**到达（源集 = 根入口 `README.md` 与全部 `index.md`；根入口与索引节点免到达性义务；「根入口覆盖全部 `docs/`」是分层索引链的覆盖义务，非逐文件直链；无孤儿）；链接路径可解析、断链在 reconcile 中检出；单一机器可读索引裁决为 **docs 根索引层**（规范句唯一落 owner 页 R2 节），Documentation Map 保持环境级指针表角色；索引由 `/speckit.docs` 的 reconcile 维护并有机械检查。

交付形态：R1/R2 规范正文**唯一落位** `docs/concepts/documentation-model.md` 的两个增量节（既有节字节级不变 + 顶部补 Readers/Purpose 两行，即 `**Readers**:` / `**Reading scenario**:`）；`templates/commands/docs.md`、`skills/external/create-docs`、`skills/external/improve-docs` 只做指针与 reconcile 义务的**增补**；一个 `tests/contract/` pytest 模块锁住五个可机械面；既有语料缺口以**冻结基线**记账、零新增为判据。零新增脚本、零新增目录、零新增 linter/常驻进程。

**Fidelity ledger（XXV，对派发简报 §1 委托的重述）**：carried — 范围量词（**两条**规则、**具体**信息由代码记录、开发人员**与**各自 Agent）、质量约束（只写抽象模式、不复制具体值、链接与索引**很关键**）、受众与受益（项目开发人员与各自 Agent）、情态与顺序（先定规则、再由命令/技能消费）；renamed — 无（R1 / R2 / `Source:` 均为委托与简报原词）；dropped — 无。

## Technical Context

**Language/Version**: Markdown（owner 页、命令模板、两技能与五份契约）+ Python `>=3.8` 标准库 only（pytest 守卫模块；`pyproject.toml` 既有 `requires-python = ">=3.8"`，零新增依赖）。
**Primary Dependencies**: 零新增——复用 `scripts/bash/run-tests.sh`（唯一测试入口）、`scripts/python/regen-command-copies.py`（副本再生成）、`scripts/python/sync-mirrors.py`（技能镜像）、`scripts/python/doc-consistency-check.py`（reader / duplicate 面）、`skills/external/create-docs/scripts/docs-utils.py`（validate / broken-link / fix-links）与 pytest（既有）。
**Storage**: 无存储、无运行时目录、无 `.gitignore` 规则；证据落既有 `test-evidence/`。
**Testing**: `bash scripts/bash/run-tests.sh`（pytest；缺省并行档，路径选择透传）。本阶段为文档型阶段：`targeted-set-v1` 不选任何可执行面测试，E3 行记 `not-run-docs-only`（六项缩减字段）；本阶段的只读测量命令（语料/孤儿/断链/镜像/收集能力）执行并记录于 `test-evidence/research-measurements.txt`，不构成测试运行。全量失败名基线按既定预算时序在 implement 派发前由驱动冻结（PA5）。
**Target Platform**: 框架仓（framework sources + `.specify/` 运行时镜像）。分发边界按 AGENTS.md 的 shared/docs 边界与 `shared/definitions/dogfooding-definitions.md` § 2：命令模板与两技能随框架分发（下游经 publish → install → `specify init` / refresh 获得指针接线）；owner 页（`docs/`）是本仓开发文档、守卫（`tests/`）是本仓测试面，均不随框架分发。
**Project Type**: documentation / prompt framework（Markdown + pytest 守卫；无运行时服务、无 UI、无网络）。
**Performance Goals**: 无运行时性能目标；守卫是对小文档的结构解析，毫秒级。
**Constraints**: 变更集 MUST ⊆ Expected Artifact Set **∪ 证据落点类**，且该并集 MUST ⊆ 允许差异集 ①–⑩（SC-008；二层包含 + 三合取按 `contracts/wiring-and-scope.contract.md` C-20；证据落点类按该条定义——族类，不构成本 plan 的 EAS 成员枚举）；本 spec 根的驱动槽位名单文件（`baseline-failed*.txt` / `final-failed*.txt`；拼写与冻结动作归 efficiency-model §2 / implement-feature SKILL § Test runs，按指针，不重述）亦属证据落点类（analyze 回环 4 修复）；MUST NOT 修改 `.specify/constitution.md`、`.specify/instructions.md` 与范围外命令/技能；两顶帽子（宪法 XI，概念权威 `shared/definitions/dogfooding-definitions.md` § 2）；一切比较用相对基线（FR-023）；新守卫 MUST NOT 削弱既有 docs 契约测试。
**Scale/Scope**: 共享根 5 份文件（4 modify + 1 create）+ 2 个技能镜像 + 4 份命令副本 + 规格子树 6 份 plan 产物（5 契约）+ 证据与注册表；零新脚本、零新目录、零新顶层面。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 守卫路径固定**：`tests/contract/test_docs_pattern_discipline.py` 为单一具名路径（A-07 缺省与 clarify FR-006 载体裁定），不改名、不拆分。
- **PA2 — owner 节的可解析文法固定**（守卫面 5 的解析地标，逐字，测试钉值）：
  - R1 节标题行以 `## R1 ` 起头；两问以逐字行 `1. **Owner question**` / `2. **Drift question**` 承载；「无 owner 不入文」以逐字句 `An unowned concrete fact MUST NOT enter the documentation space.` 承载；四条边界以逐字行首 `- **B1 — Owner documents**:` / `- **B2 — Dated records**:` / `- **B3 — Test literal pins**:` / `- **B4 — Subject set**:` 承载。
  - R2 节标题行以 `## R2 ` 起头；声明规则行含 `**Readers**:` / `**Reading scenario**:` 两标记；裁决句逐字含 `The docs root index layer is the single machine-readable index.`；角色句逐字含 `The Documentation Map is not a second full index`。
  - 这些字面量分别由 `contracts/pattern-discipline.contract.md` C-04（R1 标题 / 两问 / 无 owner 句）与 C-06（B1…B4）、`contracts/navigation-index.contract.md` C-12（声明两标记）与 C-15（R2 标题 / 裁决句 / 角色句）拥有；守卫与 owner 文本两侧同批落盘（守卫测试字面量 = 测试钉值，OSOT 合法重复）。
- **PA3 — 变更集内的 docs 文档恰一份**：`docs/concepts/documentation-model.md`（声明两行 + 两个追加节；既有节字节级不变）。守卫的“变更集绿”断言以该文件为受检对象；孤儿/声明基线比较以 `test-evidence/docs-pattern-baseline.md` 为 referent。
- **PA4 — 同作者评分已委派**：Constitution Check 与生成后质量门的评分对象是本会话作者所写，按 `.specify/shared/workflow/objective-analysis-gate.md` 委派两个不相交作用域的只读审计（宪法合规 / 生成后质量与完整性），派发携 fast-fail 注入句并回传显式异常行；发现与处置记录在 `test-evidence/plan-audit.md`。
- **PA5 — 失败名基线冻结在 implement 入口**：本阶段不跑全量测试；全量 `--names-out` E2 行由驱动在 implement 派发前写入状态脊（efficiency-model § 2 的两槽位预算）；**测试失败名基线**供 SC-010 的测试侧「零新增失败名」读数（方向 `current − baseline`）；**SC-007 的镜像侧**以镜像失败对集合的编辑前基线为 referent（同 `--only` 作用域）——两者载体各异、不共用判据。
- **PA6 — 不加 framework-map 行与 glossary 行**：`shared/definitions/framework-map.md` 与 `.specify/glossary.md` 均不在允许差异集 ①–⑩ 内；本线可发现性由规格、Feature 详情与 owner 页路径承载，登记动作归后续治理。
- **PA7 — improve-docs 的既有哈希允许条目只改理由、不加容忍**：`tests/contract/test_expression_compatibility.py` 的 `ALLOWED_POST_BASELINE_CHANGES` 已按路径容纳 `skills/external/improve-docs/SKILL.md`（087 入口，`markers` 断言不变）；本线对该条目追加一条日期化修订句（2026-12-11 Feature 124，声明不改断言、不扩容忍），该测试文件因此以 `pinned-test` / `modify` 进入制品集（SC-008 ⑩ 的具名路径集）。
- **PA8 — 本阶段为文档型阶段**：E3 `not-run-docs-only`（六项缩减字段：stage / row_type / status / selection_basis / changed_paths / evidence_ptr）；三门读数落 `test-evidence/plan-gates.txt`。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表判据范围是**本阶段（plan）的产物与设计裁决**；`Expected Artifact Set` 中 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段的交付，其合规性由 review 阶段按同一张表复核。因此行 IV 以「本阶段不产实现代码」判 Partial / 模板类条款，不与制品集收录 implement 交付相矛盾。

**Core Principles Compliance**（rendered from `.specify/constitution.md` v1.22.0，25 条原则按出现顺序逐条派生）：

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（23 FR / 10 SC）派生；五份契约 23 个主条款逐条挂 FR；`feature-ref.md` 声明交付根与 FR→条款表 |
| II | Feature-Centric Development | ✅ Pass | Feature 124 在本阶段 `Draft → Planned`（registry 行 + 详情文件）；无其他 Feature 状态变更 |
| III | Intent-Driven Development | ✅ Pass | 委托（R1 抽象模式 + R2 链接索引）→ requirements 23 FR → 契约条款；A-01…A-12、clarify 6 行与 PA1…PA8 披露全部裁决 |
| IV | Test-First & Contract-Driven Implementation | ⚠ Partial — see Complexity Tracking | 模板类特性（宪法 VII `Template-only features` 条款）：交付物是 Markdown 文档 + 一个结构守卫模块；守卫先红后绿（implement），无运行时产品代码 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册 / 配置 / tier / 指令符号链接变更 |
| VI | Continuous Quality & Observability | ✅ Pass | 相对基线（FR-023）；守卫变异腿（五面反例）；机制侧修复（owner 页 + 守卫）而非实例补丁；无 `.bak` |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 独立绑定 Feature 124（reuse-first 复扫保留，A-09）；状态上限 `Planned`；plan 集由已验证规格派生 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数全部来自实读与引擎执行（M-01…M-14，`research.md` + `test-evidence/research-measurements.txt`） |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 零新增 linter / 评分器 / 常驻进程 / 流程步骤 / 脚本；映射与接线只声明（T-001/T-003）；守卫只判文档结构（C-22） |
| X | Documentation Naming & Location Conventions | ✅ Pass | 无新文档、无保留文件名占用；owner 页路径不变；规格布局不变 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：编辑只落框架源（`templates/commands/docs.md`、`skills/external/*`、owner 页），`.specify/skills/` 与 per-tool 副本经既有生成器产出；修复落机制侧（owner 正文 + 守卫） |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 run-tests / regen / sync-mirrors / doc-consistency-check / docs-utils 五个既有引擎；零新脚本 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 强化 Task Understanding（文档从事实副本退为指针层）与 Change Validation（五面机械守卫）；claim 以实测读数支撑，无评分面 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 规范正文计数 = 1（documentation-model 两节）；命令/技能只按路径+锚点引用；`Source:` 字面量与守卫地标为测试钉值；镜像为机器再生成副本；规格与 `research.md`/`data-model.md` 为设计来源（A-12；SC-006 计数影响按 requirements § 度量口径——规格在例外 (iv) 枚举内，design 投影按「无正面指派句」移出计数对象，见 `data-model.md` 头部注记）；冻结基线为带日期记录 |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | owner 页与命令/技能按各自读者面撰写；只按路径引用 XV owner，不复述其枚举（requirements § 边界逐条「判定方式」句） |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 测量偏差就地纠正并披露（C-D1…C-D6：分母口径、断链现状、Map 零编辑、baseline 五条目、章节契约、维度措辞）；审计派发携注入句并要求异常行（PA4） |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新目录；证据落既有 `test-evidence/`；测量用内联临时脚本、不落仓 |
| XVIII | Grounded Naming | ✅ Pass | 术语按用户与简报原词（R1 / R2 / `Source:`）；契约文件名模仿同类兄弟（`*-discipline` / `navigation-index`） |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径即语义（owner 页两个纪律节）；单一信息维度（每节一个纪律）；不新建结构面 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 新守卫为小结构断言，经唯一 runner 默认并行档；不改 runner 参数；无时长注册表 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 零新脚本；守卫是 pytest 模块（`pytest-module` 排除）；复用引擎已合规 |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本阶段在 T0/T1 重读锚点与规则；方向判定记录于 `test-evidence/plan-audit.md` |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更 AI 撰写；review 按 `.specify/workflow/git.md` 的合并历史评审；无第二 review 台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；现有 docs 面朝向不变；指针句不改变任何 surface 的 classification 标记 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文与 R1/R2 正文在 requirements 逐字承载（SC-009）；本 plan 的重述附 fidelity ledger（见 § Summary：carried / renamed / dropped 三类均显式处置，无静默丢弃） |

**Gates Status**: ⚠ 1 partial — Principle IV 为 `Partial (justified)`（宪法 VII 模板类条款）；无 Fail 行。

**Re-check after Phase 1**: 2026-12-11 — 设计产物（`data-model.md`、五份契约、`quickstart.md`、`feature-ref.md`、`research.md`）落盘后复跑本表：25 行维持原判（IV 仍 `Partial (justified)`，其余 Pass）。复检要点：① 契约 23 个主条款与 FR-001…FR-023 一一对应（`feature-ref.md` 映射表）；② PA2 的逐字地标在两契约与守卫契约（C-22.5）间一致；③ 五面反例义务与 SC-003 / SC-005 / SC-010 的证据路径一致；④ 变更集 ⊆ 允许差异集 ①–⑩（Expected Artifact Set 逐成员归入）。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — 规范正文落 owner 页增量节，不新建专页、不写进命令/技能

- **decision**: R1/R2 的规范正文以两个增量节落 `docs/concepts/documentation-model.md`，全仓只此一份；命令模板与两技能只按「仓库路径 + 节锚点」引用。
- **antithesis**: 新建独立 owner 页（如 `docs/concepts/docs-pattern-discipline.md`）承载两条纪律；当文档空间模型页继续膨胀到难以分节导航、或两条纪律需要独立生命周期时它更优——单页单一职责，锚点更短。
- **binding_constraints**:
  - pole_a: FR-017 与 SC-001/SC-002 要求规范正文计数 = 1 且落位为文档空间模型 owner 页；允许差异集 ⑧ 只含该页，新建 docs 文件超出本线允许集。
  - pole_b: 模型页承载两节后篇幅增长，读者须经锚点跳转；单页过载会削弱导航性（R2 自身的价值）。
- **discriminating_evidence**: 检查 `docs/concepts/documentation-model.md` 是否在位且是文档空间模型的既有 owner 页、允许差异集 ⑧ 是否恰指该路径；结果二值：两者皆真（决策成立）/ 任一为假（反题成立）。实测（M-07、`research.md` Q3）：**皆为真**。
- **expected_sacrifice**: SC-002 Source ↓ 单一 owner 页承担两条纪律的全部正文，页面长度与锚点密度上升；读者定位一条规则须先到该页再按节跳转，单页导航负担增加。
- **revision_trigger**: 该页新增节超过 5 个、或 R1/R2 节各自的稳定锚点在两次以上评审中被点名难定位 → 重开，评估拆出子 owner 页（须同步修订允许差异集）。

### T-002 — 单一索引 owner 落 docs 根索引层，本线零编辑 Documentation Map 载体

- **decision**: 单一机器可读索引 owner = docs 根索引层（根入口 `README.md` 导航 + 各区域 `index.md`）；裁决句与 Map 角色句只落 owner 页 R2 节；`.specify/instructions.md` 的 Documentation Map 在本线**零编辑**，其刷新仍归 `/speckit.instructions`。
- **antithesis**: 把 Documentation Map 立为 Agent 的单一机器可读索引，并在本线同步刷新 Map 使其成为全量清单；当 Map 已是事实上的 Agent 入口、且可逐文件自动生成时它更优——生成式索引少人工维护。
- **binding_constraints**:
  - pole_a: FR-015 与 clarify 裁决要求唯一 owner、Map 不做第二全量索引；允许差异集 ①–⑩ 不含 `.specify/instructions.md`；FR-019 禁手改生成物、docs 命令也不编辑兼容指令别名。
  - pole_b: Map 由 `/speckit.instructions` 生成，若两处都维护「全量导航」，两套清单会漂移（XIV 的失效模式）。
- **discriminating_evidence**: 以允许差异集核对 `.specify/instructions.md` 是否属于本线可改路径，并确认生成/刷新通道（`/speckit.instructions`）在位；结果二值：不在集内且通道在位（决策成立）/ 在集内（反题成立）。实测（M-13、C-D3、`research.md` Q3）：**不在集内、通道在位**。
- **expected_sacrifice**: SC-006 Source ↓ Map 在本线保持现状，其 24 行环境级清单不因本线变化；「单一索引」的运行时收益要等下一次 `/speckit.instructions` 刷新与 reconcile 对新文档的实际挂接才兑现。
- **revision_trigger**: 连续两次 `/speckit.docs` 运行出现「新文档无法被 reconcile 挂上任何索引」或 Map 与根索引出现指向冲突 → 重开，评估角色边界并修订 FR-015。

### T-003 — 机械守卫只判五面结构，锚点完整性与 R1 语义判断留评审

- **decision**: 唯一机械守卫是 `tests/contract/test_docs_pattern_discipline.py` 的五个结构面（链接 / 孤儿 / 声明 / Source 指针 / owner 地标）；标题锚点完整性与「模式 vs 具体事实」的语义判断由评审与 checklist 承担。
- **antithesis**: 扩展既有引擎做全量语义检查——把锚点解析纳入 `docs-utils.py` 的链接检查、并把 owner 复制判定做成全语料扫描；当语料规模扩大、评审带宽不足时它更优——检查无需人力。
- **binding_constraints**:
  - pole_a: 宪法 IX 与 FR-020 禁新增 linter 服务 / 常驻进程 / 第二套离线扫描器；A-07 把锚点检查深度留给 plan 裁定，而 anchor 稳定性的判定（标题改名是否语义等价）不可机械二值。
  - pole_b: 结构守卫绿不证明语义合规——一份带 `Source:` 行的错误投影仍能通过断言，语义复制在评审缺席时不可见。
- **discriminating_evidence**: 检查既有纪律（XV / XIV / XVI）的执行形态是否一律「评审 + 定向契约测试」，并确认 `docs-utils.py` 的链接检查是否剥离锚点；结果二值：是的（决策成立）/ 存在运行时全量检测先例（反题成立）。实测（M-05、M-06、`research.md` Q2 / Q6）：**成立**。
- **expected_sacrifice**: SC-003 Source ↓ 三反例判红只覆盖五面结构；锚点失效与语义性 owner 复制不被机械捕获，其发现依赖 review 维度的抽样与判断。
- **revision_trigger**: 出现两次以上「守卫全绿但评审点名同一类语义复制或锚点失效」的记录 → 重开，评估一个只读、零存储的锚点检查扩展（并先修订 FR-020 的新增机制禁令，而非在本线静默扩权）。

### T-004 — 语料不收敛：冻结基线 + 零新增判据，本线只改一份 docs 文档

- **decision**: 既有语料的 R2 缺口（孤儿 / 无声明 / 既有断链）在 implement 编辑前一次性冻结为**具名基线**并记入 `test-evidence/`；本线不修复语料，判据为名称级集合差的**零新增**。
- **antithesis**: 在本线一并收敛语料——为 91 份正式文档（六类目录递归；A-03 主体集 95 = 91 + 4 根保留入口，分母换算见 requirements § 现状锚点）补声明、为缺失区域补 `index.md`、修断链；当「规则落地即要求全空间合规」被接受、且语料规模足以在一轮内收敛时它更优——规则与语料同批达标。
- **binding_constraints**:
  - pole_a: 允许差异集 ①–⑩ 只含 `docs/concepts/documentation-model.md` 与文档参考页，语料文件不可改；FR-023 与 clarify 裁决要求记账不修复；收敛归后续 `/speckit.docs` 运行。
  - pole_b: 基线记账使「守卫全绿」只代表零新增，不代表合规；读者短期内仍会遭遇无声明 / 孤儿文档。
- **discriminating_evidence**: 以允许差异集核对语料文件（如 `docs/reference/` 下的其他文档）是否在本线可改范围内，并确认 reconcile 具备按 desired state 收敛的既有通道；结果二值：不可改且通道在位（决策成立）/ 可改（反题成立）。实测（A-03、允许差异集 ①–⑩、M-04）：**不可改、通道在位**。
- **expected_sacrifice**: SC-004 Source ↓ 语料级声明读数在本线结束后仍远未达标（冻结基线记录的缺口原样保留）；「本线交付文档合规」与「语料合规」的差距只能由后续 reconcile 运行缩小。
- **revision_trigger**: 后续两次 `/speckit.docs` 全量 reconcile 仍未把孤儿与无声明集合显著收敛、或差距被反馈渠道连续点名 → 重开，评估把语料收敛升格为独立特性的排期。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/124-docs-pattern-discipline/
├── requirements.md      # Specification (/speckit.requirements / clarify 输出 — 本阶段只读)
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output — Q1–Q8、M-01…M-14、C-D1…C-D6
├── data-model.md        # Phase 1 output — E-1…E-9、I-01…I-08、V-01…V-12
├── quickstart.md        # Phase 1 output — S-1…S-4
├── contracts/           # Phase 1 output — 五份契约（输入逐字 / R1 / R2 / 接线与范围 / 守卫）
├── feature-ref.md       # Phase 1 output — 共享交付根、镜像映射、FR→条款（23 行）、SC→证据（10 行）
├── test-evidence/       # 阶段证据（既有目录；本阶段 research-measurements / plan-gates / plan-audit 与冻结基线落点）
├── tasks.md             # Phase 2 output (/speckit.tasks command — NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
docs/concepts/documentation-model.md      # R1/R2 规范正文增量节 + Readers/Purpose 两行（唯一 docs 变更）
templates/commands/docs.md                # Outline 内指针子节 + 索引义务（框架源；副本经再生成器扇出）
skills/external/create-docs/SKILL.md      # baseline 非编号索引义务 + Reconcile Loop R2/R6 增量
skills/external/improve-docs/SKILL.md     # 证据段 / 验证步骤的 R1/R2 指针与声明检查
tests/contract/test_docs_pattern_discipline.py   # 五面机械守卫（新建）
tests/contract/test_expression_compatibility.py  # PA7：既有允许条目的日期化修订句（不改断言）
```

**Structure Decision**: 本特性落在既有文件上，**唯一新建的文件**是守卫模块 `tests/contract/test_docs_pattern_discipline.py`（本仓测试面，非分发框架源）；四个被编辑文件中，命令模板与两技能是分发框架源（`templates/`、`skills/external/`），owner 页是宪法 X 管理下的本仓开发文档（`docs/`，不随框架分发），四者均已有既有 owner 身份；零新顶层目录、零新运行时目录、零新脚本。`.specify/skills/{create-docs,improve-docs}/` 与四份 per-tool 副本只经既有生成器产生。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/124-docs-pattern-discipline/plan.md` | standard-spec-stage | create | 本文件 |
| `.specify/specs/124-docs-pattern-discipline/research.md` | standard-spec-stage | create | Phase 0 八问调研 |
| `.specify/specs/124-docs-pattern-discipline/data-model.md` | standard-spec-stage | create | E/I/V 设计投影 |
| `.specify/specs/124-docs-pattern-discipline/quickstart.md` | standard-spec-stage | create | S-1…S-4 |
| `.specify/specs/124-docs-pattern-discipline/contracts/input-and-verbatim.contract.md` | standard-spec-stage | create | C-01…C-02 |
| `.specify/specs/124-docs-pattern-discipline/contracts/pattern-discipline.contract.md` | standard-spec-stage | create | C-03…C-11（含 C-05.x） |
| `.specify/specs/124-docs-pattern-discipline/contracts/navigation-index.contract.md` | standard-spec-stage | create | C-12…C-16 |
| `.specify/specs/124-docs-pattern-discipline/contracts/wiring-and-scope.contract.md` | standard-spec-stage | create | C-17…C-21 |
| `.specify/specs/124-docs-pattern-discipline/contracts/guard-module.contract.md` | standard-spec-stage | create | C-22（含 C-22.x）…C-23 |
| `.specify/specs/124-docs-pattern-discipline/feature-ref.md` | standard-spec-stage | create | 共享交付根声明 |
| `.specify/specs/124-docs-pattern-discipline/test-evidence/docs-pattern-baseline.md` | standard-spec-stage | create | implement 编辑前冻结的存量基线（FR-023） |
| `.specify/specs/124-docs-pattern-discipline/verification.md` | standard-spec-stage | create | implement 阶段产出（`/speckit.implement`）；本阶段不创建，但它是本制品集的成员 |
| `.specify/specs/124-docs-pattern-discipline/requirements.md` | standard-spec-stage | modify | 由 requirements / clarify / analyze 修复阶段修改；**plan 阶段只读**，不改 FR/SC 语义 |
| `docs/concepts/documentation-model.md` | feature-delivery | modify | R1/R2 增量节 + Readers/Purpose 两行；既有节字节级不变 |
| `templates/commands/docs.md` | feature-delivery | modify | Outline 内指针子节 + 索引维护/检查义务 |
| `.claude/commands/speckit.docs.md` | feature-delivery | modify | per-tool 副本（`regen-command-copies.py` 生成） |
| `.github/prompts/speckit.docs.prompt.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.qoder/commands/speckit.docs.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.opencode/command/speckit.docs.md` | feature-delivery | modify | per-tool 副本（同上） |
| `skills/external/create-docs/SKILL.md` | feature-delivery | modify | 索引义务 + 指针（框架源） |
| `.specify/skills/create-docs/SKILL.md` | feature-delivery | modify | 镜像（`sync-mirrors.py --write` 生成） |
| `skills/external/improve-docs/SKILL.md` | feature-delivery | modify | R1/R2 指针 + 声明检查（框架源） |
| `.specify/skills/improve-docs/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `tests/contract/test_docs_pattern_discipline.py` | pinned-test | create | 五面机械守卫（经唯一入口运行） |
| `tests/contract/test_expression_compatibility.py` | pinned-test | modify | PA7：既有 improve-docs 允许条目的日期化修订句；断言与容忍不变 |
| `tests/contract/test_stage_class_wiring.py` | pinned-test | modify | review 修复轮 R1（REC_W1）具名扩展：`UNCHANGED_SHA256["docs"]` 重钉（理由见 requirements.md § Success Criteria 度量口径「允许差异集 ⑩」，不在此复述） |
| `tests/contract/test_expression_gate_wiring.py` | pinned-test | modify | review 修复轮 R1（REC_W1）具名扩展：improve-docs 的声明检查纳入既有豁免体例（同上指针） |
| `tests/contract/test_channel_engineering.py` | pinned-test | modify | review 修复轮 R1（REC_W1）具名扩展：`_mirror_violations` 回退分支识别 external-skills 镜像对（同上指针） |
| `.specify/features/124-docs-pattern-discipline.md` | lifecycle-target | modify | `Draft → Planned` + plan 事实 |
| `.specify/features.md` | lifecycle-target | modify | 索引行状态与 Last Updated |

- **Lifecycle target**: present — `.specify/features/<ID>.md` 详情文件与 `.specify/features.md` 索引行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。

### Mirror Obligations

**Baseline measured before the edit**（2026-12-11，`research.md` M-10）：`python3 scripts/python/regen-command-copies.py --check` → rc 0（`OK: all per-tool command copies match the source templates.`）；`python3 scripts/python/sync-mirrors.py --check --only skills/external/create-docs --only skills/external/improve-docs` → rc 0（`ok skills/external/ == .specify/skills/ (8 files, byte-identical)`）。判据为**本 spec 触及的镜像对无 NEW drift**；绝不写预先断言的绝对通过。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `templates/commands/docs.md` | `.claude/commands/speckit.docs.md`；`.github/prompts/speckit.docs.prompt.md`；`.qoder/commands/speckit.docs.md`；`.opencode/command/speckit.docs.md` — per-tool copies via `regen-command-copies.py`；NO `.specify/templates/commands/` mirror (retired) | `python3 scripts/python/regen-command-copies.py --check` — 与编辑前基线比较无新增漂移；副本内容随模板再生成 |
| `skills/external/create-docs/SKILL.md` | `.specify/skills/create-docs/`（pair `skills/external → .specify/skills`，lenient，无排除） | `python3 scripts/python/sync-mirrors.py --check --only skills/external/create-docs` — 失败对集合无新增；`cmp` 该对逐字节一致 |
| `skills/external/improve-docs/SKILL.md` | `.specify/skills/improve-docs/`（同上） | `python3 scripts/python/sync-mirrors.py --check --only skills/external/improve-docs` — 同上 |
| `docs/concepts/documentation-model.md`、`tests/contract/*.py`、registry 载体、spec 子树 | —（无镜像 / 无分发义务；docs 与 tests 不镜像） | 登记为 no-mirror surfaces；`feature-ref.md` § 镜像映射同表 |

## Fact Impact Sweep

**Record shape**: this section carries one instance of the fact-impact-sweep record; the feature spec's `contracts/guard-module.contract.md` and `data-model.md` V-01…V-12 refine the per-fact and per-hit field sets. Do not define a second shape.

**Scope**: `tests/`（`--include=*.py`）——扫描面的判据是「既有钉住断言的宿主树」；本特性新增/修改的 token 与措辞若会改动既有断言，只可能通过 `tests/` 下的断言发生。所有命令以仓库根为相对基准、可复算。
**Reading**: 1 affected（`tests/contract/test_expression_compatibility.py`，PA7 的日期化修订；无断言转红）；其余 8 条事实类命中全部 `coincidental`。

### F1 — token: `Source:` 字面量（STR-001）

- **pattern**: `'Source:'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py 'Source:' tests/`
- **hits**:
  - coincidental `tests/contract/test_run_determination_engine.py:1430` — reason: `class TestGateBudgetOnEngineSource:` 是类名后缀，不是指针行。
  - coincidental `tests/contract/test_merge_provenance_gate.py:71`、`:83` — reason: `## Source: a-skill` 是 provenance 夹具的二级标题；指针行文法要求行首（可选 `>` 前缀）字面量，`## ` 前缀不匹配且不在守卫主体集。

### F2 — token: `**Readers**:` / `**Reading scenario**:` 标记

- **pattern**: `'\*\*Readers\*\*|Reading scenario'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E '\*\*Readers\*\*|Reading scenario' tests/`
- **hits**:
  - coincidental `tests/contract/test_doc_consistency_checker.py:61,62,281,293,322,460,639,678` — reason: 这些断言 pin reader 面引擎的既有标记与窗口语义；本线复用该语义、不改引擎，新增的是 documentation-model.md 顶部两行声明，无任何断言读取该文件。
  - coincidental `tests/contract/test_bilingual_expression.py:10,183,184,187`、`tests/contract/test_expression_gate_wiring.py:440,441`、`tests/contract/test_expression_gates_doc.py:363,364`、`tests/contract/test_document_structure_gate.py:98,99,104,105` — reason: 同型 pin（标记形态 / fixture 文本）；标记语法不变。

### F3 — token: `documentation-model` 路径

- **pattern**: `'documentation-model'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rln --include=*.py 'documentation-model' tests/`
- **hits**:
  - coincidental `tests/contract/test_directory_governance.py:122` — reason: 断言目录治理 owner 的 area map 含该路径字面；本线不改该文件、路径不变。
  - coincidental `tests/unit/test_docs_obligation_reuse.py:85,168` — reason: GUARD_ROWS 以字面钉 `test_directory_governance.py` 中的同一路径串；本线保留。
  - coincidental `tests/integration/test_docs_command_scenarios.py:110,865,873` — reason: `test_c021_path_unchanged` 允许 `M` 状态（改名/删除才红）；`test_c020_reader_projection_bounded` 读 `## Diagram Obligation for Readers` 节，该节字节级不变。

### F4 — wording: 孤儿（orphan）概念词

- **pattern**: `'孤儿|orphan'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E '孤儿|orphan' tests/`
- **hits**:
  - coincidental `tests/derive_fixtures.py:193`、`tests/contract/test_script_interface_contract.py:1089,1096,1101,3078,3079,3080,3081,3082`、`tests/contract/test_humanize_command_surface.py:2127,2133,2134`、`tests/contract/test_settlement_carriers.py:642`、`tests/contract/test_feedback_probe_registry.py:114,248,251,257,306,310,316` — reason: 均为其他领域（脚本接口配对、humanize 函数覆盖、settlement 边、feedback 注册表）的同形词，无一条判定 docs 空间可达性。

### F5 — token: `index.md`

- **pattern**: `'index\.md'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py 'index\.md' tests/`（52 行，分布于 docs-utils / structure / hugo / sanitize 等夹具）
- **hits**:
  - coincidental（全部）— reason: 均为夹具树与引擎既有行为的断言；本线不新建 `docs/index.md`、不修改任何区域 `index.md`、不改引擎，语料索引集合（4 处）无测试以计数钉住。

### F6 — count: 语料计数 `91` / `99`（分母换算按 requirements § 现状锚点：99 = 91 六类 + 7 notes + 1 archive；A-03 主体集 95 = 91 + 4 根保留入口）

- **pattern**: `'(^|[^0-9])(91|99)([^0-9]|$)'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include=*.py -E '(^|[^0-9])(91|99)([^0-9]|$)' tests/`
- **hits**:
  - coincidental `tests/contract/test_goal_targets_engine.py:59,166`、`test_goal_targets_check.py:45,114`、`test_focus_target_resolution.py:144`、`test_clarify_semantic_completeness.py:127` — reason: `99.9%` / `p99` 是目标值与文本样例。
  - coincidental `tests/contract/test_flow_class_ledger.py:285,307,1049,1056` — reason: `89 -> 91 / 91 -> 92` 是 flow-class 台账行数的日期化注释（`sliced-goal` 的 `91` 是 goal 行号），不是 docs 语料计数。

### F7 — token: docs 命令与技能面（`speckit.docs` / `templates/commands/docs`）

- **pattern**: `'speckit\.docs|templates/commands/docs'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rln --include=*.py 'speckit.docs\|templates/commands/docs' tests/`
- **hits**:
  - coincidental（全部 17 个文件中的 docs 相关行，`test_docs_command_template.py` / `test_docs_command_scenarios.py` / `test_expression_compatibility.py` / `test_flow_class_ledger.py` 等）— reason: 它们 pin 的是命令面的**结构性质**（六章序列、delegation、stop-and-confirm、Documentation Map 句、flow-class 读块、副本存在性）；本线编辑保留全部这些性质，无断言需要重钉。

### F8 — pinned allowance: improve-docs 的 069a 哈希允许条目

- **pattern**: `'improve-docs/SKILL\.md'`
- **scope**: `tests/contract/test_expression_compatibility.py`
- **command**: `grep -rn 'improve-docs/SKILL.md' tests/contract/test_expression_compatibility.py`
- **hits**:
  - affected `tests/contract/test_expression_compatibility.py`（`ALLOWED_POST_BASELINE_CHANGES` 的 `"skills/external/improve-docs/SKILL.md"` 条目，行 521–570）— current: 理由串以 `...and this entry authorizes nothing outside that scope.` 收束、`markers` 六项 + `added_markers: True` — expected re-pin: 理由串追加一条日期化修订句（`2026-12-11 Feature 124 … adds the R1/R2 pointer only; no assertion, marker or tolerance changes`），`markers` / `added_markers` 原样保留、断言零变更。

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this plan carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | `docs/concepts/documentation-model.md` 是文档空间模型的 owner 页，能在不与其既有内容冲突的前提下承载 R1/R2 规范正文 | M-07：页面在位（70 行、六个 `##` 节）；M-12：路径稳定性守卫允许 `M` 状态、`## Diagram Obligation for Readers` 节字节级不动即满足其 ≤12 行约束 | verified | — |
| EP-002 | 根入口 `README.md` 存在并以导航表索引 `docs/`，docs 根索引层可作单一机器可读索引 owner | M-03 / M-04：`README.md` 导航表实测；四份根保留入口在位；create-docs baseline item 1 已声明 README = Root entry | verified | — |
| EP-003 | 既有检查器提供 broken-link 检出与 reader / duplicate 面，路径可解析、接口可消费 | M-05：`docs-utils.py --action validate` 输出 JSON、`broken-link` 种类在位（今日计数 0）；M-06：reader 面在 owner 页判 `reader-declaration-missing`（预期）；`--help` 实测四面与 `--owner-path` | verified | — |
| EP-004 | `regen-command-copies.py` 与 `sync-mirrors.py` 覆盖本线触达的源（docs 命令四份 per-tool 副本；create-docs / improve-docs 镜像） | M-10：`regen --check` rc 0（全部副本匹配）；`sync --check --only skills/external/create-docs --only skills/external/improve-docs` rc 0（8 files byte-identical） | verified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集 `tests/contract/` 新增守卫，且既有失败名可冻结为名字级基线 | M-11：`--collect-only tests/contract/test_docs_command_template.py` → `22 tests collected`、rc 0；runner 的 `--names-out` 名称级失败清单能力为既有（`run-tests.sh --help`）；**证据范围**：名称级基线的实际冻结是 implement 派发前的驱动动作（PA5），本阶段验证机制 | verified | — |
| EP-006 | 既有语料对 R2 声明与区域索引大体未合规（Readers 1/95——95 = 91 六类 + 4 根保留入口，六类内 1/91；4 处 index.md；孤儿 79/95；分母换算见 requirements § 现状锚点；孤儿读数按 Phase 0 的「直达」口径记录，implement 冻结基线 MUST 按 FR-013 传递闭包谓词重采，两读数不同面），语料级判据必须用冻结基线而非全绿 | M-02 / M-03 / M-04（`test-evidence/research-measurements.txt` 名称级清单） | verified | — |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else. The dependency set these rows are extracted from MUST be declared in this section.

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `037`: `.specify/features/037-docs-command.md`（`037` 无 spec 目录，只有详情文件；无 `verification.md` 可声明）
- `087`: `.specify/features/087-arch-diagram-docs.md`, `.specify/specs/087-arch-diagram-docs/verification.md`
- `051`: `.specify/features/051-user-facing-comprehension.md`, `.specify/specs/051-user-facing-comprehension/verification.md`
- `113`: `.specify/features/113-surface-interface-classification.md`, `.specify/specs/113-surface-interface-classification/verification.md`
- `120`: `.specify/features/120-pinning-methodology.md`, `.specify/specs/120-pinning-methodology/verification.md`
- `079`: `.specify/features/079-bilingual-expression.md`, `.specify/specs/079-bilingual-expression/verification.md`

抽取读数（M-14，三源抽取实测）：`087` 两条 `partial` 状态行；`051` 六条 `deferred|partial` 状态行 + `deferred_tasks=T034,T060,T061`；`113` / `120` / `079` 零状态行且 `deferred_tasks=` 为空；六份详情均无 `## Deferred` 节。合计 **9 行**待处置，全部 `not-applicable`。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `087:SC-007_status` | not-applicable | — | this-slice | 087 自身的 supporting 行读数（图义务验收）；本线不消费其测量，边界是语义的（图载体 vs 内容形态） |
| 2 | `087:SC-010_status` | not-applicable | — | this-slice | 同上：087 的 partial 属该特性验收状态，不是本特性的前提 |
| 3 | `051:SC-001_status` | not-applicable | — | this-slice | 051 自身的验收读数；本线不复述 XV 规则正文，边界为输出措辞 vs 文档内容 |
| 4 | `051:SC-002_status` | not-applicable | — | this-slice | 同上 |
| 5 | `051:SC-005_status` | not-applicable | — | this-slice | 同上（deferred 原因为 051 的独立读者样本） |
| 6 | `051:SC-006_status` | not-applicable | — | this-slice | 同上 |
| 7 | `051:SC-007_status` | not-applicable | — | this-slice | 同上 |
| 8 | `051:SC-018_status` | not-applicable | — | this-slice | 同上（计数口径的解释性缺口，属 051 范围） |
| 9 | `051:deferred_tasks` | not-applicable | — | this-slice | 051 自身链的延期任务（T034/T060/T061），不属本切片 |
| 10 | — | not-applicable | — | — | `113` / `120` / `079` / `037` 零行读数：`113` / `120` / `079` 的 verification 无 `blocked|deferred|partial` 状态行且 `deferred_tasks=` 为空；`037` 无 verification、详情无 `## Deferred`。本行处置的是抽取为空的读数，不连接任何源行 |

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| IV. Test-First & Contract-Driven Implementation — `⚠ Partial (justified)`（template-only） | 本特性无运行时产品代码：交付物是一份 owner 页的规则正文、命令/技能的指针接线与一个结构守卫模块；守卫验证的是文档形态、封闭集与指针文法——正是宪法 § VII 的 NON-NEGOTIABLE **Template-only features** 条款所指的类。守卫仍按先红后绿交付（implement，C-22 的五面反例先行）。 | 判 `✅ Pass` 会宣称一个本特性并不交付的运行时 Test-First；兄弟模板类计划（116 / 119 / 120 / 123）均按同一路线记 `Partial (justified)`。 |

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts read from the written files, 2026-12-11):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 9 entities（E-1…E-9）+ 8 invariants（I-01…I-08）+ 12 validation rules（V-01…V-12） |
| Contracts | `contracts/` | 5 files, 23 primary clauses（C-01…C-23）+ 8 sub-clauses（C-05.1…C-05.3、C-22.1…C-22.5）= 31 clause bodies：`input-and-verbatim`（C-01…C-02）、`pattern-discipline`（C-03…C-11）、`navigation-index`（C-12…C-16）、`wiring-and-scope`（C-17…C-21）、`guard-module`（C-22…C-23） |
| Quickstart | `quickstart.md` | 4 scenarios（S-1 判定与指针示例 executed-as-text；S-2 守卫运行 disclaimed per example with premises；S-3 两顶帽子核对 executed 实测；S-4 冻结基线 disclaimed per example with premises） |
| Feature reference | `feature-ref.md` | 共享交付根 5 条 + 镜像映射 4 行 + FR→条款表（23 行）+ SC→证据表（10 行）+ 跨特性边界（6 行）+ 注册与生命周期 |
| Research | `research.md` | Q1–Q8 + M-01…M-14 实测 + C-D1…C-D6 消歧 |

契约形态读数（2026-12-11，以条款解析器语义逐文件复算）：五份契约的条款定义行（`- **C-NN** ...`）与 FR 的映射经 `feature-ref.md` 的 23 行表逐条对齐；`pre-analyze-check --stage plan` 的 clause 提取读数见 `test-evidence/plan-gates.txt`（以该门实际输出为准，本节不预写计数）。
