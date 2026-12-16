# Requirements Specification: Requirements SC Acceptance (需求模板与 SC 验收门)

**Requirement Branch**: `128-requirements-sc-acceptance`
**Created**: 2026-12-16
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -
**Input**: User description: "处理所有的feedback,对于较大的改动可以使用并发的子代理执行sdd-loop-driver技能进行完整的sdd流程"

**Input (Backlog slices, verbatim)**:

backlog 行 390（speckit-requirements）:
requirements 模板缺 Assumptions/Open Questions 与 architecture 章节; technology-agnostic 指南与 execution-class 契约规范冲突需声明例外; SC→acceptance scenario 计划门 | `templates/requirements-template.md`, `templates/plan-template.md`

backlog 行 385（improve-skills）:
plan/requirements: expression-class Phase-1 artifacts 仍无条件; SC 验收场景门禁缺; post-remediation restatement sweep 仅一跳; derived-count revisit; constitution sync propagation 固定模板 | `skills/internal/create-plan/SKILL.md`, `skills/internal/create-requirements/SKILL.md`, `skills/internal/manage-constitution/SKILL.md`

## Related Feature *(mandatory)*

**Feature ID**: 128
**Feature Name**: Requirements SC Acceptance (需求模板与 SC 验收门)

**Binding basis**（requirements 阶段按派发简报 §0 建立固定身份 128；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫并裁定保留或改绑，见 A-02）：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md`（注册前实测 120 条数据行）与 `.specify/features/*.md`：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `053` Machine-Decidable Artifact Propositions | Implemented | requirements 确定性校验器与 checker 行为契约 | 相邻：本线扩展 `validate-requirements.py` 标签集并在同趟更新其钉值；`053` 不拥有模板章节、例外声明或 SC 覆盖门 | 不改绑 |
| `069` Execution/Expression SDD | Implemented | 执行/表达分类判据、台账与同构映射 | 引用：例外的类作用域读取其判据权属；本线不改台账/判据 | 不改绑 |
| `077` Doc-SDD Integration | Ready for Review | 特性线 `flow_class` 声明面与阶段命令类别读取 | 相邻：本线读取同一声明行；不改门禁 owner 表口径 | 不改绑 |
| `081` Acceptance Hardening | Completed | SC `**Path**` 契约、closure verdict、Runtime Stack / Premises / Inherited Blockers | 相邻：SC 覆盖门禁是新增的 plan 阶段检查；不改其 `Path`/closure 规则正文 | 不改绑 |
| `084` Harness Triple Structure | Completed | 声明层 fact（含 `driver-gate-roster`） | 消费：门禁检查名仍由该声明层拥有；不新增第二分类数据 | 不改绑 |
| `117` Plan Fact Impact Sweep & Expected Artifact Set | Ready for Review | plan 期事实清扫与预期制品集声明 | 相邻：plan 模板新增节会触及既有 H2 序列 pin；无范围重叠 | 不改绑 |
| `119` Driver Gate Batch | Ready for Review | driver 门级义务（clause-form 等） | 相邻：复用既有 plan 门禁入口；无重叠 | 不改绑 |
| `123` Commission Fidelity | Implemented | 委托保真纪律 | 引用：仅遵守 `**Input**` 逐字承载义务 | 不改绑 |
| `124` Documentation Pattern Discipline | Ready for Review | 文档空间 R1/R2 内容与索引纪律 | 正交：`124` 管 `docs/` 内容形态，本线管 requirements/plan 模板与门禁 | 不改绑 |
| `125` Gitignore Discipline | Ready for Review | `.gitignore` 尊重流程与暂存门控 | 正交：本线不触碰忽略规则 | 不改绑 |

裁定理由：无候选 Feature 拥有「requirements 模板三节（Assumptions / Open Questions / Architecture）补齐与校验地位」「technology-agnostic 规则的 execution/expression 类作用域例外」「plan 阶段 SC→acceptance scenario 覆盖门禁」这三项范围。三者共享同一 backlog 切片簇且触及同一组模板/规则/门禁面，合并为一条特性线交付；注册义务：`.specify/features.md` 的 `128` 行与 `.specify/features/128-requirements-sc-acceptance.md` 已在本阶段建立，状态读数为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本文件不另立状态表）。

**clarify 复扫（2026-12-16，reuse-first 门）**：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 复扫 `.specify/features.md` 候选行（`053` Implemented / `069` Implemented / `077` Ready for Review / `081` Completed / `084` Completed / `117` Ready for Review / `119` Ready for Review / `123` Implemented / `124` Ready for Review / `125` Ready for Review），并以范围关键词检索 `.specify/features.md` 与 `.specify/features/*.md`（无特性以「requirements 模板三节补齐与校验」「technology-agnostic 类作用域例外」「SC→acceptance scenario 计划门」为范围；命中仅为校验器 / 门禁 / 委托纪律的既有归属）；裁定**保留绑定 128、不改绑**（Feature 128 行与详情文件在位，Status `Draft`；读数见 `test-evidence/clarify-facts.txt` 与 § Clarifications）。

## Overview

用户委托（逐字见 `**Input**`）要求处理全部 feedback；本线切片来自 2026-12-16 feedback 消化的两条 backlog 原文（backlog 行 390 与 385，逐字见上）。本特性收敛三个相互关联的缺口：

1. **requirements 模板缺三节**：`templates/requirements-template.md` 只有 Related Feature / User Scenarios & Testing / Requirements / Success Criteria / Shared Strings / Clarifications，缺 Assumptions、Open Questions 与 Architecture 章节；`shared/guidelines/requirements-guidelines.md` 已在文字上要求「Record defaults in the Assumptions section」，工作流与校验却未给这些章节明确地位（必填/可选、校验规则、与既有章节的关系），作者只能靠模仿既有 spec。
2. **technology-agnostic 指南与 execution-class 契约冲突**：`shared/guidelines/requirements-guidelines.md`（Checklist 三条、Quick Rules、Success Criteria Guidelines）、`templates/requirements-template.md` 注释与 `skills/internal/create-requirements/SKILL.md` step 11 要求 Success Criteria 无条件 technology-agnostic；但 execution 类约定（`shared/workflow/acceptance-hardening.md` § Closure Verdict / § Runtime Stack & Dependency Ownership、`shared/workflow/expression-gates.md` 阶段算子、`pre-analyze-check.py` 与 `validate-requirements.py` 的 `path-marker`）要求可机器判定的具体载体（路径、命令、契约、pin）。两者需要一份显式的类作用域例外声明（哪类 spec 允许技术特定表述、边界如何判定、单一 owner 是谁），而不是继续相互矛盾。
3. **SC→acceptance scenario 计划门缺失**：plan 阶段没有任何确定性/可判定门禁检查 requirements 定义的每条 Success Criterion 是否被至少一条 acceptance scenario 覆盖；无覆盖的 SC 可以一路进入 tasks/implement 直到 closure 才暴露。

相邻四点在 requirements 阶段明确划界、不纳入本特性（逐条见 § 显式排除项「相邻点」）：expression-class 的 Phase-1 artifacts 仍无条件生成；post-remediation restatement sweep 仅一跳；derived-count revisit；constitution sync propagation 固定模板。四者分属独立阶段/owner，本线只记录现状与归属，不改其规则段落。

本特性采用既有机制与单一 owner：规则正文落既有 owner 页（`shared/guidelines/requirements-guidelines.md`、`shared/workflow/acceptance-hardening.md`、`shared/workflow/expression-gates.md`、`shared/declarations/facts/driver-gate-roster.yaml`），模板承载骨架与指针，扩展既有确定性校验器与 plan 阶段门禁，经既有镜像与分发机制到达下游与 live 副本；不新增服务、命令、分类数据或登记系统，不重写既有 spec。

## 现状锚点（2026-12-16 本仓实测；dated record，仅作可行性输入，非运行时保证）

- **提交与身份**：worktree 分支 `128-requirements-sc-acceptance`；HEAD `801a4837b`（feature base `3152eaa216f281b881e5df14ca68180fac3e142c` 上的 observer instance 提交）；`.specify/specs/128-requirements-sc-acceptance/` 建目录前不存在；`.specify/features.md` 实测 `**Total Features**: 120`、数据行 120 条（最新 125）。
- **requirements 模板**：`.specify/templates/requirements-template.md` 193 行，6 个 H2：Related Feature / User Scenarios & Testing / Requirements / Success Criteria / Shared Strings / Clarifications；无 Assumptions、Open Questions、Architecture 章节；与 `templates/requirements-template.md` `cmp` 一致（byte-identical）。
- **plan 模板**：`templates/plan-template.md` 336 行，11 个 H2（Summary、Technical Context、Constitution Check、Decision Tensions、Project Structure、Fact Impact Sweep、Execution Premises、Inherited Blockers、Document Structure、Complexity Tracking、Phase 1: Design Artifacts Summary）；与 `.specify/templates/plan-template.md` `cmp` 一致；无 SC→acceptance scenario 覆盖节。
- **requirements 规则/技能**：`shared/guidelines/requirements-guidelines.md` 150 行；技术无关绝对表述在 checklist 第 22 / 33 / 44 行、Quick Rules 与 Success Criteria Guidelines（第 134–150 行）；`skills/internal/create-requirements/SKILL.md` 199 行，step 11 第 119 行 `Define measurable, technology-agnostic Success Criteria.`；`templates/requirements-template.md` 第 138 行注释 `These must be technology-agnostic and measurable.`；`docs/reference/commands/requirements.md` 第 39 / 70 行同含绝对表述；上述文件与 `.specify/` 对应镜像 `cmp` 一致。
- **校验器与门禁**：`scripts/python/validate-requirements.py` 555 行，`LABELS` 六项（id-contiguous / doc-order / ref-resolvable / marker-count / dup-id / path-marker）；`path-marker` 仅在声明 Flow Class 的 spec 上判定；docstring 标签枚举由 `tests/contract/test_requirements_checker.py` 的 `REQUIREMENTS_CHECKS` 集合钉住。`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` 1627 行；检查名 roster `shared/declarations/facts/driver-gate-roster.yaml` 42 行（7 个 checks + requirements/plan/tasks 三阶段输入）；`shared/workflow/expression-gates.md` 190 行，plan 行 `G-plan-fact` 已点名 `pre-analyze-check.py --stage plan`；`shared/workflow/acceptance-hardening.md` 852 行（§ Closure Verdict 的 `Path` 契约 line 381，§ Runtime Stack & Dependency Ownership line 404）。
- **声明类 spec 语料**：既有（不含本规格）`.specify/specs/*/requirements.md` 中声明 `**Flow Class**` 的实测 48 份；48/48 携带 `## Assumptions`/`### Assumptions` 标题且正文非空；含 `Open Questions` 标题的 0 份；含 `Architecture` 标题的 0 份；SC 定义行实测 425 条（`^- **SC-\d{3}**`）。本规格落盘后含本规格共 49 份声明类 spec。
- **受钉测试（实测）**：`tests/contract/test_expected_artifact_set_contract.py` `PLAN_H2_SEQUENCE` 11 项（lines 31–43）；`tests/contract/test_requirements_checker.py` `REQUIREMENTS_CHECKS` 6 标签；`tests/contract/test_checker_form.py` 读取该 pin；`tests/contract/test_flow_class_spec_declaration.py` 模板声明行位置/占位/无判据文本断言（lines 380+）；`tests/contract/test_acceptance_state_machine.py` 模板 Status 注释断言（line 595 起）；`tests/contract/test_requirements_convention_entry_points.py` D-1 采样步 pin（line 109）；`tests/contract/test_expression_gates_doc.py` 检查项数 = `LABELS` 长度断言（lines 766–800）。
- **相邻四点（实测锚点）**：expression-class Phase-1 artifacts 无条件输出在 `skills/internal/create-plan/SKILL.md` § Phase 1（line 239 起，line 257 输出清单）；post-remediation restatement sweep 仅一跳在 `skills/internal/analyze-artifacts/SKILL.md` line 43（Incremental re-check protocol）与 `references/validation-and-report.md` rerun delta；derived-count revisit 仅在 `shared/constants/clarify-taxonomy.md` line 95（Mode A，实测出现 1 处，Mode B/C 无）；constitution sync propagation 固定模板在 `skills/internal/manage-constitution/SKILL.md` § Step 4（line 316 起，固定 5 条清单）。
- **工具在位（实测）**：`scripts/python/sync-mirrors.py`、`scripts/bash/run-tests.sh`、`scripts/python/flow-class-check.py`、`scripts/python/scan-confirmation-gates.py`、`src/specify_cli/__init__.py` 均存在；命令与完整输出见 `test-evidence/measurements-2026-12-16.txt`。

## 既有约束（按指针引用）

- **宪法**（`.specify/constitution.md` v1.23.0）：I SDD、II Feature-Centric、IV Test-First & Contract-Driven、VI Continuous Quality、VII Workflow Gates、IX Framework Scope Discipline (No Over-Engineering)、XI Dogfooding（两顶帽子）、XIV One Source of Truth、XV User-Facing Comprehension、XVII Directory Governance、XVIII Grounded Naming、XXV Commission Fidelity、XXVI Gitignore Discipline。
- **OSOT / 指针非复制**：`.specify/shared/guidelines/one-source-of-truth.md`；`shared/definitions/flow-class-definitions.md` § 特性线声明面（`spec:` 键）。
- **类轴与门禁 owner**：`shared/definitions/flow-class-definitions.md`（判据与取值）；`shared/workflow/expression-gates.md`（阶段算子、调用点、阻断级别）；`shared/workflow/acceptance-hardening.md`（Feature Status、Verification Vocabulary、Gates、Closure Verdict、Runtime Stack / Execution Premises / Inherited Blockers）。
- **requirements 规则**：`shared/guidelines/requirements-guidelines.md`；`shared/constants/clarify-taxonomy.md`；`shared/declarations/facts/driver-gate-roster.yaml`。
- **写作与声明**：`.specify/shared/guidelines/closed-set-claims.md`（包含性声明五要件）；`.specify/shared/guidelines/bilingual-expression.md`；`.specify/shared/guidelines/user-facing-comprehension.md`；`.specify/shared/guidelines/temp-directory-discipline.md`；`.specify/shared/guidelines/gitignore-discipline.md`（忽略纪律四阶段）。
- **提交与门控**：`.specify/shared/workflow/artifact-commit-step.md`（显式路径暂存、deletion-surface 审计、预暂存门控）；`.specify/shared/guidelines/confirmation-gates.md`。
- **镜像与分发**：`scripts/python/sync-mirrors.py`（框架源 → `.specify/` 镜像）；`src/specify_cli/__init__.py`（`specify init` 模板复制）。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - requirements 模板补齐三节并在工作流/校验中定地位 (Priority: P1)

文档维护者与后续需求作者打开 requirements 模板时，能看到 Assumptions、Open Questions 与 Architecture 三节及其明确地位；requirements 工作流与确定性校验器对必填的 Assumptions 给出可判定判决，对可选的 Open Questions 与 Architecture 给出清晰规则与归属。

**Why this priority**: backlog 行 390 的第一项缺口；三节缺失导致作者模仿既有 spec、假设无落点、未决问题与架构语境散落。

**Independent Test**: 检查模板源与镜像含三节及指引/顺序；对声明 Flow Class 的 fixture 运行 `validate-requirements.py`，缺失/空 Assumptions 判红点名，合规判绿；检查清单与指南包含 Open Questions/Architecture 规则。

**Acceptance Scenarios**:

1. **Given** `templates/requirements-template.md` 与 `.specify/templates/requirements-template.md`，**When** 读取模板，**Then** 含 [[STR-001]]、[[STR-002]]、[[STR-003]] 三节（位于 Success Criteria 之后、Shared Strings 之前），每节带地位/形态/关系指引且既有章节保持，两侧逐字节一致（承载：FR-002、FR-006、FR-018；判据：SC-001）。
2. **Given** 一份声明 `**Flow Class**: execution` 但缺失或空置 Assumptions 节的 spec，**When** 运行 `validate-requirements.py`，**Then** 非零退出并输出点名该节的 finding；补齐非空条目或显式 `None` 后判绿（承载：FR-003、FR-007；判据：SC-001、SC-010）。
3. **Given** 一份携带 Open Questions 节的 spec，**When** 运行要求质量清单与评审，**Then** 每条问题带稳定 ID 与处置且无阻塞项仅驻留于此；阻塞歧义仍以 `[NEEDS CLARIFICATION:` 标记承载，clarify 回答记入 `## Clarifications`（append-only）（承载：FR-004；判据：SC-001）。
4. **Given** 一份 execution 类 spec 携带 Architecture 节，**When** 校验其内容，**Then** 只承载需求级系统语境且不定义或复制 FR/SC，详细设计归 plan；未携带 Architecture 不因本特性失败（可选）（承载：FR-005；判据：SC-001）。

---

### User Story 2 - technology-agnostic 例外按类声明且消费面一致 (Priority: P1)

requirements 规则 owner 声明一条按 `flow_class` 作用域的技术无关例外：expression 类保持严格 technology-agnostic，execution 类允许为可判定验收面指名必要技术载体；所有消费面（模板、技能、指南、清单、文档）不再保留相互矛盾的绝对表述。

**Why this priority**: backlog 行 390 的第二项缺口；不澄清例外，执行类合法技术判据与准则文本持续冲突，评审/作者无法一致判分。

**Independent Test**: 读取 `shared/guidelines/requirements-guidelines.md` 断言例外节与三边界条件；文本扫描消费面无绝对矛盾；对 execution/expression 两类样例按清单判定得到相反结果。

**Acceptance Scenarios**:

1. **Given** `shared/guidelines/requirements-guidelines.md`，**When** 读取规则，**Then** 含按 `flow_class` 作用域的例外与三边界条件：expression 保持严格 technology-agnostic，execution 允许可判定验收面所需技术载体且仍须陈述可测结果（承载：FR-008；判据：SC-002）。
2. **Given** 模板注释、`create-requirements` 技能 step 11、要求质量清单三条与 `docs/reference/commands/requirements.md`，**When** 检查措辞，**Then** 无未限定矛盾绝对句，均以类作用域措辞或指针引用 owner（承载：FR-009；判据：SC-002）。
3. **Given** 一份 execution 类样例（SC 含路径/命令验收载体）与一份 expression 类样例（SC 含框架实现细节），**When** 按清单/评审判定，**Then** 前者通过、后者不通过；未声明类别按 flow-class owner 默认 `execution` 并带既有标记，不按内容推断类别（承载：FR-010、FR-008；判据：SC-002）。

---

### User Story 3 - SC→acceptance scenario 计划门 (Priority: P1)

plan 阶段在定稿前运行确定性门禁：requirements 定义的每条 Success Criterion 都必须有至少一条 acceptance scenario 覆盖链接；缺失、悬空引用或空场景判 blocking，未覆盖的 SC id 被点名。

**Why this priority**: backlog 行 390 的第三项与 backlog 行 385「SC 验收场景门禁缺」为同一缺口；没有此门，SC 覆盖缺口直到 closure 才暴露。

**Independent Test**: 对全/缺/悬空/空场景 fixture 运行 plan 门禁；断言 pass/fail、点名 SC id、确定性复跑与两类 plan 同等适用。

**Acceptance Scenarios**:

1. **Given** plan 覆盖表为 requirements 定义的每条 SC 提供非空 acceptance scenario 链接，**When** 运行 plan 阶段门禁，**Then** decision=pass 且判决记入 plan 阶段证据（承载：FR-011、FR-012、FR-014；判据：SC-003）。
2. **Given** 一条 SC 无任何 acceptance scenario 覆盖链接，**When** 运行门禁，**Then** 非零退出/fail 且 finding 点名该 SC（承载：FR-011、FR-015；判据：SC-003）。
3. **Given** 覆盖表引用未定义的 SC 编号或场景单元为空，**When** 运行门禁，**Then** 判 blocking 失败（承载：FR-011、FR-012、FR-013；判据：SC-003）。
4. **Given** 同一输入重复运行门禁，**When** 比较两次判决，**Then** 完全一致；execution 与 expression 两类 plan 均受检（承载：FR-014、FR-015；判据：SC-003）。

---

### User Story 4 - 相邻点划界、单一 owner 与零新机制 (Priority: P2)

需求与评审者能从规格中看到相邻四点的明确划界及理由；每条新规则只有单一 owner 定义点，消费面只引用指针；不新增服务、命令、分类数据或登记系统，确认门控扫描零新增违规。

**Why this priority**: 保持特性范围闭合、OSOT 纪律与框架范围纪律（宪法 IX / XIV）。

**Independent Test**: 检查 § 显式排除项 与变更集，相邻 owner 规则段落零改动；定义点检索计数 = 1；运行 `scan-confirmation-gates.py` 与机制检索。

**Acceptance Scenarios**:

1. **Given** § 显式排除项的四个相邻点，**When** 检查 spec 与 diff，**Then** 每点具名现状/owner/划界理由，其规则段落零改动（承载：FR-016、FR-022；判据：SC-004、SC-007）。
2. **Given** 三节规则、例外与 SC 门禁的定义点，**When** 全仓检索，**Then** 每条新规则定义点计数 = 1，消费面只引用 owner 路径（承载：FR-017、FR-021；判据：SC-004、SC-009）。
3. **Given** 实现变更，**When** 运行确认门控扫描与机制检索，**Then** 无新增服务/命令/分类数据/登记系统，`scan-confirmation-gates.py` 相对基线零新增违规（承载：FR-020、FR-017；判据：SC-008）。

---

### User Story 5 - 存量安全、受钉测试与分发 (Priority: P2)

新规则不破坏存量语料或既有守卫：已声明类 spec 的强制假设校验零新增失败，未声明 legacy 不受影响；受影响 pin 同趟更新并保持断言强度；框架源经既有镜像与分发路径到达下游。

**Why this priority**: 新增强制规则与新模板节直接触及既有 validation/plan 契约与 pin；若破坏存量即失去可采纳性。

**Independent Test**: 实测 48 份声明类 spec 复跑新校验；`sync-mirrors.py --check` 与 `cmp` 校验镜像；经唯一入口运行定向相关套件并比较失败名基线（冻结基线见 FR-019）。

**Acceptance Scenarios**:

1. **Given** 48 份声明 Flow Class 的既有 spec 实测均含非空 Assumptions，**When** 复跑新校验规则，**Then** 零新增失败；未声明 legacy spec 不受新规则影响（承载：FR-003、FR-022；判据：SC-010）。
2. **Given** framework source 改动，**When** 运行 `sync-mirrors.py --check` 并 `cmp` 触碰镜像，**Then** 无新增漂移、镜像 byte-identical；fresh `specify init` fixture 收到更新后的两份模板（承载：FR-018；判据：SC-005）。
3. **Given** 受钉测试与相关套件，**When** 经 `scripts/bash/run-tests.sh` 运行，**Then** 受影响 pin 同趟更新、断言未削弱、失败名集合相对冻结基线 `comm -13` 为空（冻结基线 = FR-019 绑定的 `baseline` 槽位全量基线 `<spec-dir>/baseline-failed.txt`；槽位时点/全量口径/路径拼写/比较形态 owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2，`--names-out` 运行形态 owner `.specify/skills/internal/implement-feature/SKILL.md` § Test runs）（承载：FR-019、FR-020；判据：SC-005）。

---

### User Story 6 - 委托保真、范围闭合与写作合规 (Priority: P2)

委托原文逐字保留；变更集相对基线只在声明的预期制品与证据落点内变化；新增规范正文遵守写作与声明纪律。

**Why this priority**: 宪法 XXV 委托保真与 Closed-Set Claims 的硬要求，确保规格与交付可审计。

**Independent Test**: 逐字符比对 `**Input**`；对照 plan 的 Expected Artifact Set 与基线检查变更集；核对写作规则与占位符/标记状态。

**Acceptance Scenarios**:

1. **Given** 派发简报 §1 原文与本文件 `**Input**` 行/节，**When** 逐字符比对，**Then** 用户授权原文与两条 backlog 原文完全一致（含反引号/分号/路径/箭头）（承载：FR-001；判据：SC-006）。
2. **Given** 本特性变更集，**When** 与 plan 的 Expected Artifact Set 及证据落点类比对，**Then** 允许集之外零改动、之内结构不变量成立、未定义聚合词清零（承载：FR-022、FR-016；判据：SC-007）。
3. **Given** 新增规范正文与评审核对，**When** 检查双语/可理解性/定义点/占位符，**Then** 合规且无 active 澄清标记或未展开占位符（承载：FR-021、FR-017；判据：SC-008、SC-009）。

---

### Edge Cases

- **Flow Class 未声明 legacy spec**：新 Assumptions 必填校验豁免（与 `path-marker` 同口径），不追溯改写；一旦声明类别即受检（FR-003、FR-022）。
- **Assumptions 无内容**：必须显式写 `None` 或至少一条非空条目；空节/节缺失在声明类 spec 判红（FR-003）。
- **Open Questions 出现阻塞歧义**：不得只驻留该节，转为 `[NEEDS CLARIFICATION:` 标记（既有 marker-count 与上限规则不变）；requirements 退出前由 clarify 处置并落到 `## Clarifications`（FR-004）。
- **clarify 推翻假设**：更新 Assumptions 条目（或标已推翻），并在 `## Clarifications` 追加 Q→A；append-only 不重写旧会话（FR-004、FR-006）。
- **类别切换 / re-baseline**：改动 `**Flow Class**` 声明行后按既有 re-baseline 规则重跑 requirements 门禁；例外作用域随声明类别改变，不静默翻转（FR-008、FR-009）。
- **技术记号边界**：execution 类 SC 点名验收命令/路径/协议属于允许；指名内部算法/数据结构/模块内部属越界；expression 类任何实现细节越界（FR-008、FR-010）。
- **无 SC 定义**：门禁对空 SC 集不产生未覆盖项（不虚构失败）；有 SC 定义则逐条要求覆盖（FR-011）。
- **仅散文提及 SC**：不在 `**Acceptance Scenarios**` 块也不在 plan 覆盖表中的 SC 提及不构成结构性覆盖链接，仍判未覆盖（FR-011、FR-013）。
- **覆盖表重复或冲突行**：同一 SC 多行均须指向有效场景；任一行空场景/未知 SC 判失败（FR-011、FR-012）。
- **旧 plan 无覆盖节**：不追溯重写既有已关闭 spec；门禁自本特性后的 plan 阶段起生效（FR-014、FR-022）。
- **模板占位符**：模板自身保留占位指引；产物 spec 不得残留未展开占位（skeleton 判定保持）（FR-002、FR-021）。
- **镜像漂移**：框架源改动后未同步镜像 → `sync-mirrors.py --check` / `cmp` 判红（FR-018）。
- **既有 pin 冲突**：plan 模板 H2 序列或 validator 标签集改变既有 pin，必须同趟更新且不得弱化或跳过断言（FR-019）。
- **确认门控扫描**：新规范文本若触发 blocking pattern，措辞调整规避，不扩大扫描器豁免（FR-020、FR-021）。
- **相邻点误触**：实现中顺手改动 analyze-artifacts / clarify-taxonomy / manage-constitution 相邻段落即越界，按 FR-016 判违规。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: 本规格 `**Input**` 行/节 MUST 逐字承载派发简报 §1 的用户授权原文与两条 backlog 切片原文（backlog 行 390 与 385，含原标点、反引号与路径字面量；不翻译、不改写、不概括）；任何后续转述履行 Commission Fidelity（宪法 XXV，owner `shared/definitions/commission-fidelity-definitions.md`）。**可复算判据**：`**Input**` 引文与简报 §1 逐字符一致，证据落 `test-evidence/verbatim-check.txt`（SC-006）。
- **FR-002**: `templates/requirements-template.md`（及经 `scripts/python/sync-mirrors.py` 投影的 `.specify/templates/requirements-template.md`）MUST 新增三个具名章节 [[STR-001]]、[[STR-002]]、[[STR-003]]，置于 `## Success Criteria` 之后、`## Shared Strings` 之前；每节 MUST 带作者指引注释，写明本节地位（必填/可选）、条目形态及与既有章节的关系；模板 MUST NOT 预填真实内容、MUST NOT 删除或改写既有章节标题。**可复算判据**：模板结构断言定位三节、顺序与指引；既有章节标题保持一致（SC-001）。
- **FR-003**: [[STR-001]]（Assumptions）MUST 为必填章节：任何声明 `**Flow Class**` 的 spec（execution 或 expression）MUST 携带该节（H2 或 H3 标题，标题文本以 `Assumptions` 开头）且至少含一条非空条目，或显式写 `None`；`scripts/python/validate-requirements.py` MUST 增加一项确定性检查（标签定稿为 `assumptions-required`；标签集、docstring 枚举、契约测试 pin 与 `shared/workflow/expression-gates.md` 的 `G-req-clarity` 行同趟更新）在缺失、空节或无任何非空条目且未显式写 `None` 时非零退出并输出点名该节的 finding；判定范围 MUST 限定为已声明 Flow Class 的 spec（与 `path-marker` 同口径；未声明 legacy 语料豁免；实测 48/48 既有声明类 spec 已合规，无存量回退）。**可复算判据**：缺节/空节 fixture 判红并点名、合规 fixture 判绿、既有 48 份声明类 spec 零新增失败（SC-001、SC-010）。
- **FR-004**: [[STR-002]]（Open Questions）MUST 为可选章节，仅承载**非阻塞**未决问题：存在时条目 MUST 带稳定 ID（`Q-NN`）与处置（`deferred` 附归属/时机，或 `resolved` 指向 `## Clarifications` 行）；会阻塞 plan/实现的歧义 MUST 继续以 `[NEEDS CLARIFICATION:` 标记承载（既有 marker-count 与最多 3 条规则不变），MUST NOT 只写在 Open Questions；clarify 回答后按既有 append-only 规则记入 `## Clarifications` 并更新或移除对应条目。校验规则：确定性校验器不新增 Open Questions 标签（既有 active-marker 规则不变）；节存在时标题形态（H2 或 H3，标题文本以 `Open Questions` 开头）与条目形态（`Q-NN` 稳定 ID 与处置）由模板结构断言、要求质量清单与评审判定；要求质量清单（`shared/guidelines/requirements-guidelines.md` § Create Spec Quality Checklist）MUST 增一条「Open Questions 无阻塞项且每条带处置」检查。**可复算判据**：模板/清单/工作流文档断言 + 阻塞项仅落 Open Questions 的样例在检查清单被标失败（SC-001）。
- **FR-005**: [[STR-003]]（Architecture）MUST 为可选章节（execution 类跨组件或含外部接口边界时建议填写）：存在时仅承载需求级系统语境——参与者、组件/边界、接口/数据流与约束；MUST NOT 用其定义或复制 FR/SC 条目，MUST NOT 与 requirements/SC 矛盾；详细设计（技术上下文、数据模型、契约、结构）归 plan 阶段。工作流与清单 MUST 写明该归属关系，并要求：若出现 Architecture 节，每条断言可回溯到 FR 或 SC 或显式约束；plan 的 `## Technical Context` / `## Project Structure` 引用而非重复；Architecture 不设确定性校验标签，由要求质量清单与评审检查判定。**可复算判据**：模板含该节与指引；清单项与评审检查可判定（SC-001）。
- **FR-006**: requirements 工作流与文档 MUST 给三节明确地位并完成接线：`skills/internal/create-requirements/SKILL.md`（生成步骤与校验步骤）、`shared/guidelines/requirements-guidelines.md`（Checklist、Quick Rules、For AI Generation、Section Requirements）、`templates/requirements-template.md` 指引与 `docs/reference/commands/requirements.md`（章节清单与 success criteria 措辞）MUST 反映三节及 FR-008 例外；消费面 MUST 以指针或简短摘要引用 owner，MUST NOT 复制别处规则正文；既有契约测试钉住的步骤/措辞（`test_requirements_convention_entry_points.py` 的 D-1 采样步短语、`test_flow_class_spec_declaration.py` 的声明行位置/占位形态、`test_acceptance_state_machine.py` 的 Status 注释）MUST 保留。**可复算判据**：结构断言与既有测试保持绿（SC-001、SC-005）。
- **FR-007**: 模板与校验器变更 MUST 配契约测试（经 `scripts/bash/run-tests.sh` 运行）：(a) 模板含三节与指引、镜像一致；(b) 缺/空 Assumptions 的声明类 spec 触发新校验 finding 且非零退出，合规 spec 通过；(c) 新标签登记进 `validate-requirements.py` docstring 枚举与 `tests/contract/test_requirements_checker.py` 的 pin 集合，既有六项检查行为不回退；(d) 未声明 Flow Class 的 legacy spec 不受新必填规则影响；红先于实现。**可复算判据**：测试 fixture 红/绿输出与 rc（SC-001）。
- **FR-008**: technology-agnostic 规则的类作用域例外 MUST 在单一 owner（`shared/guidelines/requirements-guidelines.md`）声明：(a) `expression` 类（`**Flow Class**: expression`）保持严格 technology-agnostic，SC/FR MUST NOT 引入语言、框架、数据库、内部 API 等实现细节；(b) `execution` 类 MAY 在 FR/SC 中指名具体技术载体（路径、脚本/命令、协议/schema、工具/版本、可复现命令），当且仅当该载体属于可机器观测的验收面且移除它会使判据不可判定；(c) 边界三条件：声明/解析类别为 execution；技术记号属于验收面而非内部实现设计（数据模型/算法/模块内部归 plan）；技术记号是可判定性所必需；(d) 类别开关只读声明行（owner `shared/definitions/flow-class-definitions.md`；未声明按默认 `execution` 并带既有标记），MUST NOT 从内容推断；(e) execution 类仍 MUST 陈述可测结果，不可只有实现细节。**可复算判据**：owner 页含例外节与三边界条件；类别解析引用 `scripts/python/flow-class-check.py`（SC-002）。
- **FR-009**: MUST 消除全仓与例外冲突的绝对表述：`templates/requirements-template.md` line 138 注释、`skills/internal/create-requirements/SKILL.md` step 11（line 119）、`shared/guidelines/requirements-guidelines.md` 的 checklist 三条（lines 22 / 33 / 44）与 Quick Rules / Success Criteria Guidelines、以及 `docs/reference/commands/requirements.md`（lines 39 / 70）MUST 改为类作用域措辞或指向 owner 例外节的指针（pointer-not-copy）；不得保留「所有 SC 必须无技术细节」的无条件矛盾句。**可复算判据**：文本扫描无矛盾绝对句 + 指针可解析（SC-002）。
- **FR-010**: 例外装配 MUST 有守卫：契约测试断言 owner 例外节存在且含类作用域与三边界条件；消费面（模板 / 技能 / 指南 / 文档）无未限定矛盾；一个 execution 类样例（SC 含路径/命令载体）按清单判通过，一个 expression 类样例（SC 含框架实现细节）按清单判不通过（语义项由 checklist/评审判定并在测试/评审记录留证）；类别解析走 `flow-class-check.py --lookup` 声明行（不推断）。**可复算判据**：结构/文本断言测试 + 两类样例判定记录（SC-002）。
- **FR-011**: SC→acceptance scenario 覆盖 MUST 在 plan 阶段由确定性门禁判定：对 `requirements.md` 中定义的每条 `SC-NNN`，至少存在一条 acceptance scenario 覆盖链接（来源 (a) 或 (b) 任一满足即算覆盖；同一 `SC-NNN` 多行均须有效；仅散文提及不构成链接）——来源可为 (a) requirements 用户故事的 `**Acceptance Scenarios**` 块中显式引用该 `SC-NNN` 的场景，或 (b) plan 覆盖表（FR-012）中指向有效验收场景的行；任一 SC 缺链接、引用未定义 SC、或场景为空 MUST 判 blocking（非零退出 / decision=fail）且 finding 点名具体 SC ID；判决 MUST 确定性、可复跑（同输入同判决）、无网络、无模型判断，并对所有声明类（execution 与 expression）同等适用。**可复算判据**：红/绿 fixture 与 exit code（SC-003）。
- **FR-012**: `templates/plan-template.md` MUST 新增一个必填映射节（节名定稿为 `## Success Criteria Acceptance Coverage`，语义与结构不变）：以表格为每条 `SC-NNN` 提供至少一行映射「`SC-NNN` → acceptance scenario（requirements 场景定位或 plan 级 Given/When/Then 场景）→ 验证路径/证据」；空场景、未知 SC、遗漏 SC 均为可判定失败；指引 MUST 说明映射由 requirements 的 SC 定义衍生，不得在此重定义 SC；该节 MUST 在 plan 定稿前填写并接受门禁判定。**可复算判据**：模板结构断言 + 门禁对 fixture 的判决（SC-003）。
- **FR-013**: requirements 侧支持 MUST 就位：`templates/requirements-template.md` 的 Acceptance Scenarios 指引与 `shared/guidelines/requirements-guidelines.md` MUST 要求场景行显式引用其所覆盖的 `SC-NNN`（作为判据承载）并保持 Given/When/Then 结构；既有 `validate-requirements.py` 的引用可解析检查（`ref-resolvable`）MUST 覆盖场景中的 SC 引用（既有能力保持）；模板/清单 MUST 说明 plan 覆盖门禁如何消费这些链接。**可复算判据**：模板/指引断言 + 场景 SC 引用解析测试（SC-003）。
- **FR-014**: 门禁 MUST 接入既有 plan 阶段门禁入口（`pre-analyze-check.py --stage plan` 及其声明层 roster `shared/declarations/facts/driver-gate-roster.yaml`）；检查名定稿为 `sc-acceptance-coverage`（blocking，登记 roster `checks` 且不加入 `strict_exempt`；复用既有 `G-plan-fact` 调用点，不新增阶段算子行），在 plan 定稿前运行并把判决记入 plan 阶段门禁证据；`shared/workflow/expression-gates.md` 的 owner 表同趟保持一致且不复制检查名清单（检查名只在声明层定义，owner 表以指针引用；不复制面表/算子表到模板或技能）；`skills/internal/create-plan/SKILL.md` 步骤与 `templates/plan-template.md` MUST 在定稿前要求运行该门禁并报告读数；MUST NOT 新增命令或常驻服务。**可复算判据**：门禁调用记录/测试 + 声明与 owner 表同趟一致（SC-003）。
- **FR-015**: 门禁测试 MUST 存在（经 `scripts/bash/run-tests.sh` 运行，确定性）：至少覆盖 (a) 全 SC 覆盖 → pass；(b) 删去某 SC 覆盖 → fail 且点名该 SC；(c) 引用未定义 SC → fail；(d) 空场景单元 → fail；(e) 同输入复跑同判决；(f) execution 与 expression 两类 plan 均被判定；红先于实现。**可复算判据**：新增守卫模块红/绿输出与 rc（SC-003）。
- **FR-016**: 相邻四点 MUST 明确划界、不纳入本特性：expression-class Phase-1 artifacts 无条件生成、post-remediation restatement sweep 仅一跳、derived-count revisit、constitution sync propagation 固定模板——逐条列于 § 显式排除项（实测现状 + owner + 划界理由）；本特性 diff MUST NOT 修改这些相邻点的规则段落（`skills/internal/create-plan/SKILL.md` 的 Phase 1 段落、`skills/internal/analyze-artifacts/SKILL.md` 与 `references/validation-and-report.md`、`shared/constants/clarify-taxonomy.md`、`skills/internal/manage-constitution/SKILL.md` § Step 4）。**可复算判据**：变更集检查相关段落零改动 + spec 记载四点（SC-004、SC-007）。
- **FR-017**: 单一 owner（OSOT / pointer-not-copy）：三节状态与校验规则 + technology-agnostic 例外边界的唯一正文 owner = `shared/guidelines/requirements-guidelines.md`；SC→acceptance scenario 覆盖语义唯一 owner = `shared/workflow/acceptance-hardening.md`；门禁算子/调用点 = `shared/workflow/expression-gates.md`；检查名 roster = `shared/declarations/facts/driver-gate-roster.yaml`；模板只承载骨架与指针；技能/命令/清单/文档以路径引用，不复制规则表或枚举；每条新规则仓内定义点计数 = 1。**可复算判据**：定义点检索计数 = 1 + 指针解析（SC-004、SC-009）。
- **FR-018**: 框架源与分发：本特性对框架行为的改动 MUST 落 framework source：其中 mirror-paired 面（实测 `scripts/python/sync-mirrors.py` 的 `MIRROR_PAIRS` 六对：`templates/`、`skills/external/`、`skills/internal/`、`agents/`、`scripts/`、`shared/`）经该既有投影机制同步到 `.specify/` 镜像（逐字节一致，不手改镜像）；`docs/`（本仓开发文档，不随框架分发）与 `tests/`（本仓契约测试与 fixture，不镜像、不经 `specify init` 复制）及 `src/`（如需）为非 mirror-paired 面，直接以仓库源编辑、无镜像投影义务；更新后的 `templates/requirements-template.md` 与 `templates/plan-template.md` 经既有 `specify init` 复制路径到达下游项目；MUST NOT 以手改 `.specify/` 生成副本作为唯一修复。**可复算判据**：`sync-mirrors.py --check` 输出相对基线参照物（feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c` 的零漂移状态；编辑前同脚本六对 ok 实测见 `test-evidence/plan-baseline.txt`）的比较单元——pair 级 drift 输出集合差——为零新增漂移 + 触碰镜像 `cmp` 一致 + 分发 fixture 读数（SC-005）。
- **FR-019**: 受钉测试同趟维护：因模板/指引/校验器/门禁改变而失效的既有 pin（实测如 `tests/contract/test_expected_artifact_set_contract.py` 的 `PLAN_H2_SEQUENCE`、`tests/contract/test_requirements_checker.py` 的 `REQUIREMENTS_CHECKS` 与 docstring 枚举、`tests/contract/test_checker_form.py`、`tests/contract/test_expression_gates_doc.py` 的检查项数断言、`shared/workflow/expression-gates.md` 的 `G-req-clarity` 行、`tests/contract/test_flow_class_spec_declaration.py` 与 `tests/contract/test_acceptance_state_machine.py` 的模板 pin）MUST 在同一变更内重钉并保持断言强度不回退；`scripts/bash/run-tests.sh` 是唯一测试入口；既有 guard MUST NOT 被削弱或跳过。**冻结基线绑定**：冻结基线 = 两槽位测试预算的 `baseline` 槽位（implement 起点/首个任务前，全量测试运行）经唯一测试入口 `scripts/bash/run-tests.sh` 实测捕获、并落盘为 `<spec-dir>/baseline-failed.txt` 的失败名基线清单——槽位时点与顺序、全量口径、证据路径拼写（`<spec-dir>/baseline-failed.txt` 唯一拼写）与 `comm -13` 名称级比较形态的 owner = `skills/external/sdd-loop-driver/references/efficiency-model.md` §2（两槽位测试预算）；唯一测试入口与 `--names-out` 名称级捕获运行形态的 owner = `.specify/skills/internal/implement-feature/SKILL.md` § Test runs；同口径四锚点与基线取得后 MUST NOT 重取的 owner = `.specify/shared/guidelines/test-execution-efficiency.md` § 测量的四个锚点 / § 测量的取舍：一次执行，一份证据；参照状态即 implement 起点的未编辑树，捕获后 MUST NOT 重取以匹配新结果。**可复算判据**：Fact Impact Sweep 记录全部 affected，定向套件经唯一入口复跑后相对该冻结基线（`<spec-dir>/baseline-failed.txt`）的失败名集合差 `comm -13` 为空（零新增失败；SC-005）。
- **FR-020**: 零新机制：MUST NOT 新增守护进程、服务、linter 服务、第二分类数据文件、登记系统或新 `/speckit.*` 命令；门禁复用既有 plan 门禁入口与声明层；新增/修改文本 MUST 使 `scripts/python/scan-confirmation-gates.py` 相对基线参照物（feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c` 的扫描状态：30 blocking gates / 0 violations，可用同脚本 `--summary` 在基线树复算）零新增 blocking 违规——比较单元为 `scan-confirmation-gates.py --json` 的 gate 集合差与 `violations`（verdict=auto_execute）集合差（新增 gate 条目 = 0、新增 violation = 0），且不引入非破坏性阻塞确认。**可复算判据**：扫描读数（基线参照物 + 比较单元差）+ 结构检索（SC-008）。
- **FR-021**: 写作与纪律合规：新增/修改规范正文 MUST 遵守双语表述、用户可理解性（全局基准读者）、Grounded Naming、Closed-Set Claims（范围声明满足五要件）、临时目录与 gitignore 纪律（不产生未忽略 scratch）；不得留下未展开占位符或 active `[NEEDS CLARIFICATION:` 标记。**可复算判据**：扫描/校验读数 + 评审检查（SC-008、SC-009）。
- **FR-022**: 范围闭合与存量安全：本特性变更集 MUST ⊆ plan 声明的 Expected Artifact Set ∪ 证据落点类（基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c`）；既有 spec 目录、既有 owner 正文（除指定新增节、指针加法与 FR-009 指定的消费面行改写——该类改写为唯一既有正文改写面，改写范围逐行限于 FR-009 列出的文件与行）与仓内既有脏文件 MUST NOT 改写；新校验规则作用域 MUST 避免存量回退（已声明类 spec 全部满足强制假设规则；未声明 legacy 语料豁免；旧 plan 不追溯重写）；SC→acceptance scenario 门禁自本特性后的 plan 阶段起生效。**可复算判据**：变更集差集 + 既有 48 份 spec 复跑读数 + diff 检查（SC-007、SC-010）。

### 显式排除项（Out of Scope）

- **相邻点 1 — expression-class Phase-1 artifacts 仍无条件**：现状 `skills/internal/create-plan/SKILL.md` § Phase 1（line 239 起）无条件输出 `data-model.md` / `contracts/` / `quickstart.md` / `feature-ref.md`；owner 为 plan 阶段设计产物策略。裁定：**划界不纳入**；按类条件化生成是独立的 plan 产物形状变更，与本线三项范围正交，留在 backlog。
- **相邻点 2 — post-remediation restatement sweep 仅一跳**：现状 `skills/internal/analyze-artifacts/SKILL.md` line 43 的增量复检只查 repaired loci 与其 one-hop neighbors；owner 为 analyze 阶段。裁定：**划界不纳入**；属于 analyze 增量复检策略的独立后续项。
- **相邻点 3 — derived-count revisit**：现状 `shared/constants/clarify-taxonomy.md` line 95 仅在 Mode A 集成规则内含 Derived-count revisit（实测 1 处，Mode B/C 无）；owner 为 clarify 分类法。裁定：**划界不纳入**；属 clarify 阶段集成义务，与模板/例外/SC 门正交。
- **相邻点 4 — constitution sync propagation 固定模板**：现状 `skills/internal/manage-constitution/SKILL.md` § Step 4（line 316 起）维护固定 5 条文件传播清单；owner 为 constitution 修订技能。裁定：**划界不纳入**；属独立治理流程扩展。
- **Runtime Stack / Execution Premises / Inherited Blockers 模板槽**：归 `shared/workflow/acceptance-hardening.md` 与既有 backlog 项；本特性不向 requirements 模板新增这三类槽。
- **不改既有 SC 契约与验收规则**：`**Path**` 契约、closure verdict、Runtime Stack 行规则正文不改。
- **不重写存量**：既有 spec 目录与旧 plan 不重写，不迁移 legacy 语料。
- **不新增机制**：无服务、守护进程、命令、分类数据文件或登记系统。
- **不放宽 expression 类**：technology-agnostic 对 expression 保持严格；requirements 不承载详细设计。
- **不改 flow-class 判据与台账**：只在消费侧引用既有判据与声明面。

### Key Entities *(include if requirement involves data)*

- **Template Section Contract**：Assumptions（必填）/ Open Questions（可选，非阻塞）/ Architecture（可选，需求级语境）三节的模板骨架、地位、校验规则与既有章节关系（owner `shared/guidelines/requirements-guidelines.md`）。
- **Technology-Agnostic Exception**：按 `flow_class` 作用域的技术载体允许边界与三条件（owner `shared/guidelines/requirements-guidelines.md`；类别判据 owner `shared/definitions/flow-class-definitions.md`）。
- **SC Acceptance Coverage Map**：每条 `SC-NNN` → acceptance scenario 链接的映射（`templates/plan-template.md` 承载；plan 阶段确定性门禁判定）。
- **Plan Gate Finding**：确定性门禁判决（pass/fail、未覆盖 SC ID、未定义引用、空场景）。
- **Adjacent Points Register**：四条相邻点的实测现状、owner 与划界裁定（§ 显式排除项）。
- **Pinned Surfaces**：受模板/validator/roster 变更影响的既有契约测试钉值。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython 与 `pytest` 运行器（新增/受影响测试与守卫的收集与执行） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（实测 2026-12-16）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 定向相关套件经唯一入口运行，失败名相对冻结基线（基线参照物与 owner 指针见 FR-019：implement 起点 `baseline` 槽位全量运行捕获的 `<spec-dir>/baseline-failed.txt`）零新增（SC-005） | FR-007, FR-015, FR-019 | EP-006 |
| RS-002 | requirements 确定性校验器（`validate-requirements.py`） | in-scope | 本特性（按本规格扩展并同趟更新钉值） | 不适用（仓内脚本交付） | — | 缺/空 Assumptions 的声明类 spec 判红并点名；合规 spec 判绿；既有六项检查不回退（SC-001、SC-010） | FR-003, FR-006, FR-007, FR-019, FR-022 | EP-001, EP-003 |
| RS-003 | plan 阶段确定性门禁（`pre-analyze-check.py --stage plan` 与声明层 roster） | in-scope | 本特性（扩展检查与 roster 声明） | 不适用（仓内脚本/声明交付） | — | SC→acceptance scenario 覆盖不足判红并点名未覆盖 SC；全覆盖判绿；同输入同判决（SC-003） | FR-011, FR-012, FR-014, FR-015 | EP-004 |
| RS-004 | 模板与规则 owner 页（`templates/requirements-template.md`、`templates/plan-template.md`、`shared/guidelines/requirements-guidelines.md`、`shared/workflow/acceptance-hardening.md`、`shared/workflow/expression-gates.md`） | in-scope | 本特性（框架源编辑） | 不适用（仓内文档/模板交付） | — | 模板含新章节与状态规则；例外声明唯一 owner 且消费面无矛盾；门禁规则有 owner（SC-001、SC-002、SC-003） | FR-002, FR-004, FR-005, FR-006, FR-008, FR-009, FR-012, FR-013, FR-017 | EP-001, EP-005 |
| RS-005 | 镜像同步（框架源 → `.specify/` 镜像） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/sync-mirrors.py` 在位（实测 2026-12-16） | `scripts/python/sync-mirrors.py` | `--check` 无新增漂移；触碰镜像与源 byte-identical（SC-005、SC-001） | FR-018 | EP-001 |
| RS-006 | 特性线类别解析（`flow-class-check.py`） | signed-contract | 本仓既有引擎（只消费，零改动） | `scripts/python/flow-class-check.py` 在位（实测 2026-12-16） | `scripts/python/flow-class-check.py` | 类别读取声明行而非推断；例外与门禁按类解析（SC-002） | FR-008, FR-010 | EP-007 |
| RS-007 | 确认门控扫描器（`scan-confirmation-gates.py`） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/scan-confirmation-gates.py` 在位（实测 2026-12-16） | `scripts/python/scan-confirmation-gates.py` | 新增/修改文本相对基线零新增 blocking 违规（SC-008） | FR-020, FR-021 | EP-008 |
| RS-008 | 下游分发（`specify init` 复制更新后的模板） | signed-contract | 本仓既有 CLI（只消费，零改动） | `src/specify_cli/__init__.py` 在位（实测 2026-12-16） | `src/specify_cli/__init__.py` | fresh init fixture 收到更新后的两份模板（SC-005） | FR-018 | EP-001 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-001（`**Input**` 逐字文本义务）、FR-016（相邻点划界与上下文关系义务）不消费任何运行时能力；其验收分别由 SC-006 与 SC-004 / SC-007 承载。按 owner 的列集语义（`Capability` = 本特性消费或交付的运行时能力），这些 FR 不占 RS 行；任何后续把其中之一接到运行时能力上的变更 MUST 同时补一行 RS 并补该行的 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | framework source 与 `.specify/` 运行时镜像在基线可经 `sync-mirrors.py` 投影且触达模板/指南镜像 byte-identical | 实测 2026-12-16：requirements-template / plan-template / requirements-guidelines / create-requirements SKILL 四对 `cmp` rc 0；`sync-mirrors.py` 在位 | verified | — |
| EP-002 | 既有已声明 Flow Class 的 spec 全数携带非空 Assumptions 节，因此把新增强制假设校验限定于声明类 spec 不引入存量回退 | 实测 2026-12-16：48 份声明类 spec；0 缺失；0 空节 | verified | — |
| EP-003 | `validate-requirements.py` 的标签集由契约测试钉住且允许同趟加法式扩展（新标签 + pin 同更新） | 实测：`tests/contract/test_requirements_checker.py` `REQUIREMENTS_CHECKS` 六标签；`test_checker_form.py` 读取该 pin；`validate-requirements.py` `LABELS` 六项 | verified | — |
| EP-004 | plan 阶段门禁入口为 `pre-analyze-check.py --stage plan`，检查名由 `shared/declarations/facts/driver-gate-roster.yaml` 声明式拥有，可同趟扩展 | 实测：roster 42 行（7 个 checks + requirements/plan/tasks 阶段）；`shared/workflow/expression-gates.md` 的 `G-plan-fact` 行点名该入口 | verified | — |
| EP-005 | `templates/plan-template.md` 的 H2 序列由既有契约测试钉住，新增章节须同趟重钉且不削弱既有断言 | 实测：`tests/contract/test_expected_artifact_set_contract.py` `PLAN_H2_SEQUENCE` 11 项（lines 31–43） | verified | — |
| EP-006 | 唯一测试入口 `scripts/bash/run-tests.sh` 可运行新增/受影响契约测试并相对冻结基线比较失败名 | 待 implement 起点按 FR-019 绑定的 `baseline` 槽位全量基线参照物（`<spec-dir>/baseline-failed.txt`，owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2）实测收集与基线冻结 | unverified | — |
| EP-007 | `flow-class-check.py --action lookup` 可从声明行解析类别且默认/降级语义明确，无需推断 | 实测：`shared/definitions/flow-class-definitions.md` § 特性线声明面；引擎在位 | verified | — |
| EP-008 | `scan-confirmation-gates.py` 可对改动面扫描零新增违规，且新规则文本可措辞规避阻断模式 | 待 implement 实测 | unverified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的 `053` / `069` / `077` / `081` / `084` / `117` / `119` / `123` / `124` / `125`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Requirements 模板三节补齐与地位落地：`templates/requirements-template.md` 与镜像同时含 [[STR-001]]、[[STR-002]]、[[STR-003]] 三节（位于 Success Criteria 后、Shared Strings 前）及地位/形态/关系指引；Assumptions 必填规则被确定性校验器执行（声明类 spec 缺/空节判红并点名，合规判绿；未声明 legacy 豁免）；Open Questions 非阻塞规则与 Architecture 需求级归属写入工作流与清单；受影响既有 pin 同趟更新且既有检查不回退（承载：FR-002、FR-003、FR-004、FR-005、FR-006、FR-007、FR-018；判据：模板结构断言、validator 红/绿 fixture 输出、镜像 `cmp`、定向测试输出；证据指针：`test-evidence/` 与测试记录） **Path**: final
- **SC-002**: technology-agnostic 例外按类生效：`shared/guidelines/requirements-guidelines.md` 含类作用域例外与三边界条件；模板注释、`create-requirements` 技能、指南 checklist / Quick Rules / SC Guidelines、命令文档无未限定矛盾绝对句并以指针/类作用域措辞引用 owner；execution 样例（SC 含技术验收载体）按清单通过、expression 样例（SC 含框架实现细节）按清单不通过；类别开关只读声明行不推断（承载：FR-008、FR-009、FR-010；判据：文本/结构断言测试 + 两类样例判定记录；证据指针：测试输出与评审记录） **Path**: final
- **SC-003**: SC→acceptance scenario 计划门：`templates/plan-template.md` 含必填覆盖映射节；确定性门禁对 requirements 每条 SC 校验覆盖——全覆盖 fixture pass，未覆盖 SC 点名 fail 且非零，未定义 SC 引用/空场景 fail，同输入同判决，execution 与 expression 两类 plan 均判；门禁接入既有 plan 阶段入口并记入阶段证据（承载：FR-011、FR-012、FR-013、FR-014、FR-015；判据：门禁 fixture 输出、rc、JSON 判决与调用记录；证据指针：新增守卫与门禁运行记录） **Path**: final
- **SC-004**: 相邻点划界与单一定义点：四条相邻点在 spec 中具名划界且对应 owner 规则段落零改动；每项新规则（三节契约、例外、SC 覆盖门禁）仓内定义点计数 = 1 且消费面指针可解析（承载：FR-016、FR-017；判据：变更集检查 + 定义点检索 + 指针解析；证据指针：diff 清单与检索输出） **Path**: supporting
- **SC-005**: 分发与既有守卫不回退：`sync-mirrors.py --check` 相对基线参照物（feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c` 的零漂移状态）无新增漂移（比较单元 = `--check` 的 pair 级 drift 输出集合差为空）且触碰镜像 byte-identical；fresh `specify init` fixture 收到更新后的两份模板；受钉测试同趟更新且定向相关套件相对冻结基线零新增失败（冻结基线 = FR-019 绑定的 `baseline` 槽位全量基线 `<spec-dir>/baseline-failed.txt`，槽位/全量口径/路径拼写/比较形态 owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2，`--names-out` 运行形态 owner `.specify/skills/internal/implement-feature/SKILL.md` § Test runs）、断言未削弱（承载：FR-018、FR-019、FR-007、FR-006；判据：`--check` 输出、`cmp`、fixture 断言、失败名集合差 `comm -13` 相对该冻结基线为空；证据指针：逐项输出记录） **Path**: supporting
- **SC-006**: 委托原文逐字承载：`**Input**` 中的用户授权原文与两条 backlog 原文与派发简报 §1 逐字符一致（含反引号、分号、路径与箭头）；证据落 `test-evidence/verbatim-check.txt`（承载：FR-001；判据：逐字符比对差为空；证据指针：`test-evidence/verbatim-check.txt`） **Path**: supporting
- **SC-007**: 范围闭合（closed-set-claims 五要件）：基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c`；比较单元 = plan 声明的 Expected Artifact Set 产物类 + 证据落点类；允许差异集 = plan 的具名成员 ∪ 被编辑源经依赖映射派生的镜像/投影（由漂移守卫钉住）；允许集之外与基线逐字节一致，允许集之内通过结构不变量（语法、无未展开占位、既有节序列与标题保持）；未定义聚合词清零；违规计数 = 0（承载：FR-016、FR-022；判据：变更集与允许集之差 = 空 + 结构不变量逐项成立；证据指针：变更集清单与逐文件归类记录） **Path**: supporting
- **SC-008**: 零新机制与写作合规：无新增守护进程/服务/linter/第二分类数据/登记系统/新命令（结构化检索与断言）；新增/修改文本使 `scan-confirmation-gates.py` 相对基线参照物（feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c` 的扫描读数 30 blocking gates / 0 violations）零新增 blocking 违规（比较单元 = `--json` 的 gate 集合差与 `violations` 集合差均无新增）；新增规范正文满足双语/用户可理解性/Grounded Naming 且无 active 澄清标记或未展开占位符（承载：FR-020、FR-021；判据：扫描输出 + 检索 + 评审；证据指针：扫描读数与评审记录） **Path**: supporting
- **SC-009**: 指针-非复制与 owner 边界：新增规则不在别处复制正文；模板/技能/清单/文档只引用 owner 路径；既有 owner 页既有正文零改写（除指定新增节、指针加法与 FR-009 指定的消费面行改写，改写范围逐行限于 FR-009 列出的文件与行）；定义点计数 = 1（承载：FR-017、FR-021；判据：定义点检索、文本相似检测、指针解析、既有断言；证据指针：检索与测试输出） **Path**: supporting
- **SC-010**: 存量安全：声明 Flow Class 的 48 份既有 spec 均携带非空 Assumptions 节（2026-12-16 实测 48/48），新强制校验复跑零新增失败；未声明 legacy spec 不受新规则影响；既有 spec/plan 目录不重写；`path-marker`、closure verdict 与 Runtime Stack 既有规则行为不变（承载：FR-003、FR-022；判据：全量复跑读数 + diff；证据指针：复跑输出与变更集） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 模板结构断言输出；validator 红/绿 fixture 输出与退出码；触碰模板镜像 `cmp`；定向契约测试输出。
- **SC-002 Source**: owner 页与消费面文本/结构断言输出；execution/expression 两类样例判定记录；`flow-class-check.py --action lookup` 输出。
- **SC-003 Source**: plan 门禁 fixture 输出、rc、JSON 判决与调用记录；`pre-analyze-check.py --stage plan` 运行输出；新增守卫测试输出。
- **SC-004 Source**: 变更集 diff 清单；相邻 owner 段落 diff 检查；定义点检索命令输出与指针解析记录。
- **SC-005 Source**: `sync-mirrors.py --check` 输出（基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c` 的零漂移状态；比较单元 = pair 级 drift 输出差）；镜像 `cmp`；fresh init fixture 产物清单；经 `scripts/bash/run-tests.sh` 的定向套件输出与 `comm -13` 失败名比较读数（冻结基线 = FR-019 绑定的 `baseline` 槽位全量基线 `<spec-dir>/baseline-failed.txt`；基线参照物 = implement 起点未编辑树、按 `efficiency-model.md` §2 的 `baseline` 槽位全量运行捕获，槽位/全量口径/路径拼写/比较形态 owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2，`--names-out` 运行形态 owner `.specify/skills/internal/implement-feature/SKILL.md` § Test runs，同口径 owner `.specify/shared/guidelines/test-execution-efficiency.md` § 测量的四个锚点）。
- **SC-006 Source**: 逐字符比对脚本输出与差集读数（`test-evidence/verbatim-check.txt`）。
- **SC-007 Source**: 变更集清单（相对 feature base）与逐文件归类；plan 的 Expected Artifact Set 与结构不变量读数。
- **SC-008 Source**: 结构化检索输出（新机制/服务/数据文件）；`scan-confirmation-gates.py` 读数相对基线参照物（feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c`：30 blocking gates / 0 violations）的比较单元差（`--json` gate 集合差 + `violations` 集合差）；评审记录。
- **SC-009 Source**: 定义点检索输出；文本相似/副本检测输出；指针解析与既有守卫输出。
- **SC-010 Source**: 对 48 份声明类 spec 的新校验复跑输出；未声明 legacy spec 抽样/检索；diff 检查；既有规则回归输出。

## Assumptions

*本阶段无向用户提问；以下缺省裁决与开放点的处置均由 requirements 阶段自行裁定；clarify 2026-12-16 已追加 Q→A（未推翻既有假设，按裁决回写 A-02 / A-03 / A-04 / A-07 / A-10）。*

- **A-01 委托原文与语言**：派发简报 §1 的用户授权原文与两条 backlog 原文即 canonical，逐字进入 `**Input**`（FR-001）；原文及其语言保持不变，任何转述遵守 Commission Fidelity；FR/SC 是对委托的可判定解读，不替代原文。
- **A-02 特性绑定**：按派发简报 §0 固定身份新建 Feature 128（`.specify/features.md` 行 + `.specify/features/128-requirements-sc-acceptance.md` 详情，Status `Draft`）；clarify 复扫（2026-12-16）已按 reuse-first 门执行并裁定保留绑定 128、不改绑（见 § Clarifications 与 `test-evidence/clarify-facts.txt`）。
- **A-03 三节地位与形态**：Assumptions 必填；Open Questions 可选（仅非阻塞）；Architecture 可选（需求级语境，详细设计归 plan）。三节默认标题逐字取 Shared Strings（[[STR-001]] / [[STR-002]] / [[STR-003]]），默认位于 Success Criteria 之后、Shared Strings 之前；模板指引写明地位与关系。Assumptions 必填由校验标签 `assumptions-required` 判定；Open Questions 与 Architecture 不设确定性校验标签（由模板结构断言、要求质量清单与评审判定）。
- **A-04 Assumptions 校验作用域**：新确定性校验（标签 `assumptions-required`）限定于声明 `**Flow Class**` 的 spec（只读声明行，与既有 `path-marker` 同口径），避免对未声明 legacy 语料造成追溯失败；实测 48/48 既有声明类 spec 已携带非空 Assumptions，故无存量回退。
- **A-05 Open Questions 与澄清标记边界**：Open Questions 只承载非阻塞、带处置的问题；阻塞歧义 MUST 保留 `[NEEDS CLARIFICATION:` 标记并由 clarify 处置（requirements 退出前 active 标记为 0 的既有规则不变）；已答问题归 `## Clarifications`（append-only）。
- **A-06 技术无关例外的类开关**：例外按解析类别生效——已声明 `expression` 保持严格 technology-agnostic；`execution` 允许可判定验收面所需技术载体（三边界条件）；未声明类别按流类 owner 默认 `execution` 并带既有标记；MUST NOT 按内容推断或静默改判。边界正文唯一 owner = `shared/guidelines/requirements-guidelines.md`，类别判据归 `shared/definitions/flow-class-definitions.md`。
- **A-07 SC 覆盖门禁的载体与判决**：clarify 定稿 plan 模板必填映射节节名为 `## Success Criteria Acceptance Coverage`、检查名为 `sc-acceptance-coverage`（登记 `driver-gate-roster.yaml` 的 `checks`，blocking，不加入 `strict_exempt`；复用既有 `G-plan-fact` 调用点，不新增阶段算子行），接入既有 plan 门禁入口（`pre-analyze-check.py --stage plan`）；覆盖链接来自 requirements 的 Acceptance Scenarios 块中显式 SC 引用或 plan 映射表有效行，任一满足即算覆盖（仅散文提及不算；同一 SC 多行均须有效）；语义（每条 SC 至少一条有效场景链接、缺失/悬空/空场景 blocking 点名、确定性、类中立）不变；plan 阶段只定实现细节，不再决定节名或检查名。
- **A-08 相邻四点划界**：expression-class Phase-1 artifacts 无条件生成、post-remediation restatement sweep 仅一跳、derived-count revisit、constitution sync propagation 固定模板四点全部划界不纳入；本线只记录现状/owner/理由，不修改其规则段落，后续作为独立 backlog 项处理。
- **A-09 存量安全与不追溯**：既有 spec 目录与旧 plan 不重写；新强制规则只作用于声明类 spec（48/48 已合规）；SC 覆盖门禁自本特性后的 plan 阶段起生效；未声明 legacy 语料与既有已关闭 plan 不因新规则追溯失败。
- **A-10 规则 owner 归属**：三节契约与 technology-agnostic 例外 → `shared/guidelines/requirements-guidelines.md`；SC 覆盖语义 → `shared/workflow/acceptance-hardening.md`；门禁算子/调用点 → `shared/workflow/expression-gates.md`；检查名 → `shared/declarations/facts/driver-gate-roster.yaml`；模板只承载骨架与指针。owner 落位经 clarify 定稿（见上）；plan 只定实现细节，MUST 保持每条新规则定义点计数 = 1。
- **A-11 零新机制**：复用既有校验器、plan 门禁入口、声明层、模板、镜像与分发路径；不新增服务、守护进程、命令、分类数据或登记系统（宪法 IX）。
- **A-12 本阶段文档型**：requirements 阶段只产文档/证据，不改可执行/测试路径；E3 stage-status 记 `status=not-run-docs-only`（stage_base=`801a4837b`，`test-evidence/requirements.jsonl`）。
- **A-13 注册同趟**：`.specify/features.md` 的 128 行、`**Total Features**`（120 → 121）、表头 `Last Updated` 与 `.specify/features/128-requirements-sc-acceptance.md` 在本阶段同趟更新（表头与数据行同趟编辑）。
- **A-14 写作与门禁合规**：新增/修改规范正文遵守双语、用户可理解性、Grounded Naming、Closed-Set Claims 五要件；新增文本使 `scan-confirmation-gates.py` 相对基线（基线参照物与比较单元见 FR-020）零新增 blocking 违规；不产生未忽略 scratch。

## Open Questions

- 无阻塞项：本阶段全部开放点已在 § Assumptions 裁决；`/speckit.clarify` 可在 `## Clarifications` 追加新的 Q→A 并按需回写正文，若有非阻塞后续问题可登记于此节（带 ID 与处置）。

## Architecture

需求级架构（详细设计归 plan）：

- **模板层**：`templates/requirements-template.md` 承载三节骨架与指引；`templates/plan-template.md` 承载 SC→acceptance scenario 覆盖映射节；镜像经 `scripts/python/sync-mirrors.py` 投影。
- **规则 owner 层**：`shared/guidelines/requirements-guidelines.md`（三节契约与 technology-agnostic 例外）、`shared/workflow/acceptance-hardening.md`（SC 覆盖门禁语义）、`shared/workflow/expression-gates.md`（门禁算子与调用点）、`shared/declarations/facts/driver-gate-roster.yaml`（检查名 roster）。
- **判定与守卫层**：`scripts/python/validate-requirements.py`（Assumptions 必填检查）、`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（plan 阶段 SC 覆盖检查）、分类读取引擎 `scripts/python/flow-class-check.py`（例外与门禁的类开关）及 `tests/contract/` 契约测试。

## Shared Strings *(optional, recommended when any string-literal is consumed verbatim by tests, contracts, snippets, or source)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `## Assumptions` | FR-002, FR-003 |
| `STR-002` | `## Open Questions` | FR-002, FR-004 |
| `STR-003` | `## Architecture` | FR-002, FR-005 |

**Citation convention**: FR、契约、任务与测试引用该字面量时写 `[[STR-NNN]]`，不再手抄字面量；`/speckit.analyze` 可校验引用可解析。

## Clarifications

### Session 2026-12-16（无人值守 requirements 阶段，自行裁决并记录）

- Q: requirements 模板新增三节各自必填还是可选、如何校验？ → A: Assumptions 必填（对声明 Flow Class 的 spec 由确定性校验器验存在与非空或显式 `None`）；Open Questions 可选且仅非阻塞（阻塞歧义仍走 `[NEEDS CLARIFICATION:` 标记，回答进 Clarifications）；Architecture 可选且只承载需求级系统语境（详细设计归 plan）（A-03、A-04、A-05、FR-002、FR-003、FR-004、FR-005）。
- Q: technology-agnostic 指南与 execution-class 契约规范冲突如何处置？ → A: 在唯一 owner `shared/guidelines/requirements-guidelines.md` 声明按 `flow_class` 作用域的例外与三边界条件；expression 保持严格，execution 允许可判定验收面所需技术载体且仍须陈述可测结果；类别只读声明行（未声明按默认 execution 并带标记），所有消费面改为类作用域措辞或指针（A-06、FR-008、FR-009、FR-010）。
- Q: SC→acceptance scenario 计划门的载体与判决形态？ → A: plan 模板增加必填覆盖映射节（默认 `## Success Criteria Acceptance Coverage`），覆盖链接可来自 requirements 的 Acceptance Scenarios 块中的 SC 引用或 plan 映射表；确定性检查接入既有 plan 阶段门禁入口（`pre-analyze-check.py --stage plan` / `driver-gate-roster` 声明式扩展）；未覆盖 SC、未定义 SC 引用、空场景均 blocking 且点名；同输入同判决，类中立（A-07、A-11、FR-011、FR-012、FR-013、FR-014、FR-015）。
- Q: 四条相邻点是否纳入本特性？ → A: 全部明确划界不纳入（expression-class Phase-1 artifacts 无条件、post-remediation restatement sweep 仅一跳、derived-count revisit、constitution sync propagation 固定模板）；本特性只记录现状/owner/理由，不改其规则段落，保留为独立后续 backlog 项（A-08、FR-016）。
- Q: 新增强制 Assumptions 校验会不会破坏存量 spec？ → A: 作用域限定为声明 Flow Class 的 spec（与 `path-marker` 同口径）；实测 48/48 既有声明类 spec 已合规；未声明 legacy 语料豁免；旧 plan 不追溯重写（A-04、A-09、FR-003、FR-022）。
- Q: Feature 绑定与注册如何处理？ → A: 按固定身份新建 Feature 128 并同趟在 `.specify/features.md`（120 → 121）与详情文件登记为 `Draft`；clarify 复扫后保留或改绑（A-02、A-13、§ Related Feature）。

### Session 2026-12-16（无人值守 clarify 阶段，自行裁决并记录）

- Q: requirements 模板三节的校验落点与作用域如何定稿（含新校验标签与形态判定）？ → A: Assumptions 必填由 `validate-requirements.py` 新标签 `assumptions-required` 执行（`LABELS`、docstring 枚举、`tests/contract/test_requirements_checker.py` 的 `REQUIREMENTS_CHECKS` pin 与 `shared/workflow/expression-gates.md` 的 `G-req-clarity` 行同趟更新）；作用域只读头部 `**Flow Class**` 声明行（与 `path-marker` 同口径；未声明 legacy 豁免；复核既有 48/48 声明类 spec 均含非空 Assumptions，零回退）；缺失、空节或无任何非空条目且未显式写 `None` 判红点名该节；Open Questions 与 Architecture 不新增确定性标签——Open Questions 的标题形态（H2 或 H3，标题以 `Open Questions` 开头）与条目形态（`Q-NN` 稳定 ID + 处置、无阻塞项）由模板结构断言、要求质量清单与评审判定，阻塞歧义仍走 `[NEEDS CLARIFICATION:` 标记；Architecture 可选、只承载需求级系统语境（详细设计归 plan），由清单与评审检查其不定义或复制 FR/SC（FR-002…FR-007、A-03、A-04、SC-001、SC-010）。
- Q: technology-agnostic 类作用域例外的 owner 落点、类开关读取与消费面措辞如何定稿？ → A: 唯一正文 owner 为 `shared/guidelines/requirements-guidelines.md`（镜像 `.specify/shared/guidelines/requirements-guidelines.md` 经 `sync-mirrors.py` 投影且逐字节一致，不手改镜像），页内以独立小节承载例外与三边界条件（expression 保持严格 technology-agnostic；execution 仅在可机器观测验收面必需时允许路径/脚本/命令/协议/版本等技术载体且仍须陈述可测结果；边界三条件为类别声明为 execution、记号属验收面而非内部设计、为可判定性必需）；类开关只读头部 `**Flow Class**` 声明行，经 `scripts/python/flow-class-check.py --action lookup` 读取（未声明按流类 owner 默认 execution 并带既有标记，不按内容推断）；消费面（模板注释、`create-requirements` step 11、checklist 三条、Quick Rules / Success Criteria Guidelines、`docs/reference/commands/requirements.md`）只写类作用域措辞并引用 owner 节指针，不复制边界清单（FR-008、FR-009、FR-010、A-06、SC-002）。
- Q: SC→acceptance scenario 计划门的节名、覆盖链接来源、门禁接入与判决形态如何定稿？ → A: 节名定稿为 `## Success Criteria Acceptance Coverage`（plan 模板必填映射节，不再推迟到 plan 定名）；覆盖链接满足其一即算覆盖：(a) requirements 的 `**Acceptance Scenarios**` 块中某条场景行显式引用该 `SC-NNN`，或 (b) plan 映射表中该 SC 至少一行且场景单元非空并指向有效验收场景（requirements 场景定位或 plan 级 Given/When/Then）；仅散文提及不算，同一 SC 多行均须有效；门禁接入 `pre-analyze-check.py --stage plan`（检查名定稿 `sc-acceptance-coverage`，同趟登记 `shared/declarations/facts/driver-gate-roster.yaml` 的 `checks`，blocking 且不加入 `strict_exempt`；复用既有 `G-plan-fact` 调用点，不新增阶段算子行或命令；`shared/workflow/expression-gates.md` owner 表同趟一致且不复制检查名清单）；判决形态为 blocking（非零退出 / `decision=fail`），对未覆盖 SC、未定义 SC 引用、空场景逐项点名具体 SC ID；无 SC 定义时零未覆盖项；同输入同判决、无网络、无模型判断、execution 与 expression 两类 plan 同等适用（FR-011…FR-015、A-07、SC-003）。
- Q: 相邻四点划界、单一 owner 定义点计数、零新机制与写作合规在 clarify 回写后如何复核？ → A: 四条相邻点（expression-class Phase-1 artifacts 无条件、post-remediation restatement sweep 仅一跳、derived-count revisit、constitution sync propagation 固定模板）维持划界不纳入，实测锚点未变，对应 owner 段落（`create-plan` § Phase 1、`analyze-artifacts` line 43 与 validation-and-report、`clarify-taxonomy` line 95、`manage-constitution` § Step 4）本特性 diff 零改动；每条新规则定义点计数 = 1（三节契约与例外 → `requirements-guidelines.md`；SC 覆盖语义 → `acceptance-hardening.md`；门禁算子/调用点 → `expression-gates.md`；检查名 → `driver-gate-roster.yaml`；模板只承载骨架与指针）；零新机制成立（不新增服务、守护进程、命令、第二分类数据文件或登记系统，复用既有校验器 / 门禁入口 / 声明层 / 镜像分发）；SC-007 保持 Closed-Set Claims 五要件（基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c`、比较单元、允许差异集派生、补集逐字节一致 + 结构不变量、未定义聚合词清零）；`scan-confirmation-gates.py` 基线 30 条 blocking 门 / 0 违规不变，本阶段回写零新增违规；无 active 澄清标记（`marker-count` pass 0）与未展开占位符（FR-016、FR-017、FR-020、FR-021、A-08、A-10、A-11、SC-004、SC-007、SC-008、SC-009）。
- Q: Feature 绑定的 reuse-first 复扫（A-02）结果？ → A: **保留绑定 128、不改绑**。复扫 `.specify/features.md` 候选行：`053` Implemented / `069` Implemented / `077` Ready for Review / `081` Completed / `084` Completed / `117` Ready for Review / `119` Ready for Review / `123` Implemented / `124` Ready for Review / `125` Ready for Review（与 requirements 阶段读数一致）；`.specify/features.md` 与 `.specify/features/*.md` 检索无候选以「requirements 模板三节补齐与校验」「technology-agnostic 类作用域例外」「SC→acceptance scenario 计划门」为范围；Feature 128 行与 `.specify/features/128-requirements-sc-acceptance.md` 已在位（Status `Draft`）；读数见 `test-evidence/clarify-facts.txt`（§ Related Feature、A-02）。
