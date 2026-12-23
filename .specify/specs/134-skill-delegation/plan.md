# Implementation Plan: 134-skill-delegation — Skill Delegation（技能委派）

**Branch**: `134-skill-delegation` | **Date**: 2026-12-21 | **Spec**: `.specify/specs/134-skill-delegation/requirements.md`
**Requirement → Feature**: `134-skill-delegation` → Feature 134 Skill Delegation（技能委派）
**Input**: Specification from `.specify/specs/134-skill-delegation/requirements.md`（34 FR / 10 SC / 15 Shared Strings / 16 Assumptions；Clarifications 11 条已写回），`.specify/constitution.md` v1.23.0，Phase 0 实测（`research.md`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段以单一成文链落地（research → contracts → data-model → quickstart/feature-ref → plan → 门禁 → 同作者审计 → registry），后件消费前件落盘输出，按 `single-unit` 串行；无并发 dispatch/settle 区间读数，故 `effective=not_evaluated`。

## Summary

把用户委托原文（`requirements.md` `**Input**` 逐字承载，278 chars）收敛为一套可判定、可复算的技能间委派规范与最小落点：

- **单一概念 owner（[[STR-001]]）**：新建 `shared/definitions/skill-delegation-definitions.md`（+镜像），单一声明 skill-to-skill 委派定义与调用者/被委派者/根会话责任、12 行相邻概念边界表（命令→技能、superagent↔subagent、`isolated-subagent`/`inline-session` 两行、文档引用、团队/代理席位与调用 `run-agent` 技能的口径、软交接、`run-skills`/命令面回退、同作者检测、嵌套 SDD、普通指针、131 记录类区分）、与 superagent–subagent 结构的关系、两封闭形态与选择判据、复用既有信封的输入/输出契约与失败传播、递归/循环/深度/预算/写域/反嵌套/嵌套 SDD 规则、声明语义与动态触发、只读检查规则与后处理归属。既有 owner 仅按指针引用或最小接线：只读指针引用 owner（逐字节未改）为 `superagent-definitions.md`、`skill-reference-definitions.md`、`surface-interface-definitions.md`、`stateful-skill-definitions.md`、`agent-definitions.md`、`feedback-step.md`、`artifact-commit-step.md`、`stage-prompts.md` 与 131 owner 文档；可编辑面仅 `subagent-definitions.md`（A-08 additive 边界句）、`skills/internal/run-agent/SKILL.md`（同句）及接入/模板/指南/参考面（FR-032 清单；详见 C-05/C-07/C-08/C-46/C-48）。
- **两形态与判据**：封闭 `isolated-subagent`（默认；独立子代理以目标 `SKILL.md` 为唯一有界任务权威，既有 fork/subprocess 承载、七字段下行+四注入+workdir harness 三件套、Termination 结算）与 `inline-session`（仅 `session-bound-context` / `no-isolated-carrier` / `interactive-continuity` 三理由、当前会话同步、严格串行永不计并发、不承载 N≥2 或 SDD、不伪造派发边/结算）；省事/更快/简单/成本/无理由/闭集外理由被具名拒绝且不静默降级；等价/差异矩阵逐项成文。
- **输入/输出与失败**：输入由三段骨架、命令→技能模板字段、七字段/四注入、workdir harness 三件套、决策块、快速失败条款组合（无第二载荷 schema，缺字段阻断派发）；回传携带结果/证据/异常行/并发三元组/身份（隔离另含 `harness=` 回执与 Termination 结算证据），缺项不完整且父层不消费不补填；失败/异常按既有快速失败与结算值原样逐层上送；内联保留异常行与 STATE-SYNC 行。
- **递归/嵌套边界**：链身份逐层携带（父/子/共享 run/链根/深度/特性上下文）与逐子项聚合；自委派/祖先回环 `delegation-cycle`；深度上限 2 条委派边、超限 `delegation-depth-exceeded` 且不可抬高；槽位/预算不放大、N≥2 仅合法进程承载、缺区间 `not_evaluated`；写域由既有机制串行化或拒绝；反嵌套禁令逐条保留，仅对 `subagent-definitions.md` § Dispatch-Time Governance Obligation 追加 A-08 allowance 句并同步 `run-agent/SKILL.md`；driver/loop roster 机器读单一真源为 fact `driver_loop_targets`（初值仅 `sdd-loop-driver`；owner 页只留含义与指针）；嵌套 SDD 正交。
- **声明面与只读校验**：技能 `SKILL.md` 的 `## Delegation Declaration`（[[STR-010]]）文法（`- \`<target>\` — <condition>`、U+2014、空/缺席=不委派、至多一节）、目标按既有技能引用归一化为 `skill`、七类 finding 标签（[[STR-007]]/[[STR-009]]/[[STR-011]]…[[STR-015]]）；新增单用途只读确定性检查器 `scripts/python/skill-delegation-check.py`（`--action check [--repo <root>] [--format text|json]`，0/1/2，零写盘，读最小声明事实）；未声明审计只判 `SKILL.md` 正文的显式执行引用（句级闭合词表 + 五类排除组），8 技能 11 边回填后 61 技能零误差。
- **最小机器值域**：`shared/declarations/facts/skill-delegation.yaml`（`kind: mapping`；`finding_labels`、`declaration_grammar`、`driver_loop_targets`、`execution_context_verbs`、`audit_exclusion_markers` 五键）经 `declaration_reader.py` 读取、`contract.yaml` 末尾 append-only 登记；缺/坏 exit 2；源码不内嵌第二份字面量。
- **接入与后处理归属**：模板/脚手架只登记可选声明且缺省无声明；create-skills / improve-skills / run-skills / run-agent 接入；`.specify/skills.md`（双写 `templates/skills.md`）与 `docs/reference/skills/specification.md` 指针；framework-map +3 行；逐单元 `(unit_id, run_id)` 自记（内联与隔离同 `skill:<name>`，共享 run id，`--feature`/`--feature-id`，既有引擎 duplicate/`simple-unit` 语义不变）、只读阶段 `WRAPUP-DEFERRED: <原因>` 继承、STATE-SYNC 行保留、probe/closeout/observer/evidence/mirror 单 owner 不新增第二套。
- **守卫与闭合**：4 个新守卫模块 + 6 个既有 pinned-test 同趟重钉/扩展（H2 集合 4 处、contract.yaml 键集/尾行 2 处），两项变异演练红跑，唯一入口 `scripts/bash/run-tests.sh`，EAS 包含性（SC-010 五要件）与 `comm -13` 空基线。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md` §2；按 `requirements.md` `**Input**` 原文出现序）：

- `source_span`: `requirements.md:18 **Input**（278 chars；派发简报 §1.1 委托原文，逐字对账原文）` · `kind`: `carried` · `target_span`: `Summary 全文与 contracts/ 的 C-01…C-60（技能委派语义/两形态/输入输出/递归嵌套与技能内声明及动态触发/框架后处理）`
- `source_span`: `要件四类（范围量词「整个框架/技能之间」；质量约束「明确定义/规范/补全/正确」；受众与受益「框架/技能作者与代理」；情态与顺序「通常独立子代理/特殊场景当前会话内联/可能递归嵌套/动态按情况触发」）` · `kind`: `carried` · `target_span`: `范围量词→全框架通用 owner+FACT+既有 owner 最小接线；质量约束→可判定契约 C-01…C-60 与守卫；受众→owner 页基准读者与接线面；情态与顺序→默认 isolated-subagent + 封闭 inline 理由、链/深度规则、动态触发、逐单元后处理`
- `source_span`: `回译校验（自 plan 执行文本重建委托并逐要件比对原文）` · `kind`: `carried` · `target_span`: `重建六子句（语义定义、两形态与场景、输入输出处理、递归嵌套、技能内声明与动态触发、后处理正确性）无范围收缩、无 dropped 项；原文语言与双空格引号逐字保留于 requirements **Input**`

## Technical Context

**Language/Version**: Python `>=3.8` 标准库 only（新只读检查器 `scripts/python/skill-delegation-check.py` 单文件；`pyproject.toml` 既有 `requires-python = ">=3.8"`，零新增第三方依赖）；Markdown（owner 文档、技能 `SKILL.md`、指南、docs 页、规格产物）；YAML block-subset/v1（声明事实、`contract.yaml` 追加行）。
**Primary Dependencies**: 零新增——复用 `scripts/python/declaration_reader.py`（事实读取/降级）、`scripts/python/script_interface_cli.py`（help/version 约定）、`scripts/python/sync-mirrors.py`（镜像生成与核对）、`scripts/bash/run-tests.sh`（唯一测试入口）、既有 feedback / run-determination / exec-quant 引擎（只消费，零 schema 改动）；无网络/模型/外部服务。
**Storage**: 文件系统——声明事实 `shared/declarations/facts/skill-delegation.yaml` 与 `contract.yaml` 登记行；运行时记账仍写既有 session / feedback / exec-quant store；无新存储根、无数据库。
**Testing**: 唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <测试路径/参数>`（缺省 xdist 形态，路径与参数原样转交）；本阶段为文档型阶段：`targeted-set-v1` 在 stage_base=`00357b04b` 上无执行面变更，E3 行记 `status=not-run-docs-only`（六项缩减字段，`test-evidence/plan.jsonl`）；只跑确定性门与只读测量。
**Target Platform**: POSIX（macOS/Linux）；单次进程只读 CLI、无 GUI、无网络；技能声明为 Markdown 文本。
**Project Type**: 框架规范 + 单文件只读检查器 + 技能模板/接入面接线 + pytest 守卫（文档/框架仓库）；不新增顶层目录。
**Performance Goals**: 无运行时 SLA；检查器单次扫描 61 个 `SKILL.md`（及夹具树）为毫秒级文本处理，无轮询、无 daemon。
**Constraints**: 只读零写盘；单一声明事实 + 源码不内嵌第二份字面量；客户端中性（shipped 面不出现框架 spec 路径/Feature 编号）；既有 owner 与引擎 schema 零改动；131 owner 逐字节未改；不新增技能/命令/依赖/第二机制；镜像仅由生成器产出；不 push。
**Scale/Scope**: 3 个新共享根文件（owner 文档 / 事实 / 检查器）+ 20 个既有共享根文件编辑（13 个技能 `SKILL.md`/清单 + 7 个非技能共享根：`contract.yaml` / `subagent-definitions.md` / `framework-map.md` / `skills-template.md` / `skills.md` / `create-new-skill.sh` / `docs/reference/skills/specification.md`）+ 4 个新测试模块 + 6 个既有测试文件重钉 + 2 个既有守卫模块的声明式 allowance 更新（review-repair-r1）+ 模板与技能镜像；plan 设计 bundle：4 份契约 60 条款（C-01…C-60）+ data-model（13 实体 / 14 不变量 / 20 校验规则）+ quickstart（S-1 已执行 + S-2…S-11 计划）+ feature-ref + research；生命周期载体 2 个（Feature 134 详情 + 索引 134 行）。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 需求已裁决为准**：Clarifications 11 条（Q-01/Q-03/Q-04 resolved，Q-02 由本 plan 裁定）与 34 FR / 10 SC 是权威；plan 只细化落点/契约实现细节，不改 FR/SC 语义；`requirements.md` 本阶段零改动。
- **PA2 — Q-02 已裁定**：检查器载体 `scripts/python/skill-delegation-check.py`（新单用途只读脚本）；CLI `--action check [--repo <root>] [--format text|json]`；finding JSON/text 格式与 0/1/2 退出码见契约 C-36/C-37；静态执行引用识别器的闭合指令词表与排除标记全部落 fact，经 `declaration_reader` 读取（R-01/R-03/R-04/R-08）。
- **PA3 — 审计扫描面闭合为 `SKILL.md` 正文**：不扫 `references/**/*.md`；实测参考文档带来 9 条噪声/候选（软交接、边界说明、路径约定；`test-evidence/m04-audit-probe.txt`），而 8 技能声明在 `SKILL.md` 中承载，回填后审计零误差（7 命中全已声明；R-04，Decision Tension T-003）。
- **PA4 — 目标归一化在检查器内实现**：按 FR-025/Clarifications 以 `skill-reference-definitions.md` 接受形式 + NP-2…NP-8 归一化为 `skill` 结果；与 owner § Boundary（唯一可执行形态在 tests/）的冲突按 requirements 优先并披露为 Decision Tension T-002；不改写该 owner 文档。
- **PA5 — 声明节放置在 `## Wrap-up` 之前**：8 个技能统一位置；3 个 sdd 技能的 H2 精确钉值测试同趟重钉（additive pin update，不削弱断言）；其余 5 个技能无 H2 精确集合钉值（已实测）。
- **PA6 — 既有 owner 最小编辑面**：`subagent-definitions.md` 仅 § Dispatch-Time Governance Obligation 追加 allowance 句（原三禁逐字保留）；`run-agent/SKILL.md` anti-nesting 块同步同句并保留 `**Pre-dispatch probe` 边界与既有守卫字面量；`superagent-definitions.md` 等其余 owner 零改动；`framework-map.md` +3 行客户端中性。
- **PA7 — 值域经 fact 读取**：检查器不内嵌 finding 标签/文法 token/禁用目标/执行 cue/排除标记的字面量副本（以 AST/字符串常量扫描守卫断言）；形态值/理由码/深度上限不落 fact（owner 页 + Shared Strings + 守卫钉住）。
- **PA8 — 文档型阶段测试预算**：plan 不运行 pytest/新增守卫；E3 记 `not-run-docs-only`；EP-005 保持 `unverified`；确定性门记录见 `test-evidence/plan-gates.txt`。
- **PA9 — 镜像由生成器产出**：全部触达源经 `sync-mirrors.py --write` 投影（`templates/skills.md` 两个下游面 —— `.specify/templates/skills.md` 镜像与 `.specify/skills.md` 手动双写 —— 分列两行）；基线 `--check` 实测 rc 0；判据为无新增漂移。
- **PA10 — 同作者审计**：plan 产物由本会话撰写；Constitution Check 与 Post-Generation Quality Gate 评分按 `.specify/shared/workflow/objective-analysis-gate.md` 委派 fresh-context 只读子代理（Scope A 宪法/落点/闭合；Scope B 契约/数据模型/快查/模板一致性），结果落 `test-evidence/plan-audit.md`。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表从 `.specify/constitution.md` v1.23.0 的 26 条现行原则动态派生（`^### <numeral>. <name>` 按出现顺序逐条渲染）；判据对象是 plan 阶段产物与设计裁决；Expected Artifact Set 中 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段交付，其执行合规由 review 按同表复核。

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（34 FR / 10 SC，Clarifications 11 条）派生；60 条款逐条承载 FR；`feature-ref.md` §4 给出 FR→条款与 SC→证据映射 |
| II | Feature-Centric Development | ✅ Pass | 独立 Feature 134（clarify Q-01 裁定）；本阶段两载体同步 `Draft → Planned` 并记录 plan bundle；不新建/合并/拆分其他 Feature；`Total Features` 不变 |
| III | Intent-Driven Development | ✅ Pass | Summary 先述概念 owner/形态/声明/后处理边界的"what/why"；Fidelity ledger 回指 `**Input**`；research R-01…R-12 每项含被否方案与否决理由 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | C-01…C-60 条款先于实现；C-55 列 4 个新守卫模块与两项变异演练；C-56 列 6 个既有 pinned-test 同趟重钉；implement 先红后绿 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册/配置/tier/指令符号链接变更；无新增 CLI 命令或受支持代理项 |
| VI | Continuous Quality & Observability | ✅ Pass | 检查器封闭信封/退出码/确定性排序/零写盘/finding 7 标签闭集 + fact 降级 exit 2；门读数落 `test-evidence/plan-gates.txt` |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 本阶段只落 plan 设计制品；状态上限 `Planned`；`Implemented` 归 `/speckit.implement`；`tasks.md`/`verification.md` 列为标准成员待后续阶段产出 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数 M-01…M-10 取自代码/测试/真实清单（`research.md`）；闭集/阈值/触发以既有 owner 与事实文件为准；实测 61 技能/51 facts/镜像 rc 0 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 单一 owner + 单一 fact + 单一只读检查器；零新 daemon/服务/存储/注册表/调度器/队列/依赖；复用既有信封与引擎；不实现未落地 carrier |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新文件落既有命名与位置（`shared/definitions/`、`shared/declarations/facts/`、`scripts/python/`、`tests/{contract,integration}/`）；无保留名冲突；无新顶层目录 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：改动先落框架源（`shared/`、`skills/`、`scripts/`、`templates/`），`.specify/` 镜像经 `sync-mirrors.py --write` 生成；实例文档双写 `templates/skills.md` ↔ `.specify/skills.md` |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `declaration_reader.py`、`script_interface_cli.py`、`sync-mirrors.py`、`run-tests.sh` 与既有引擎；未新增生成器/构建脚本/工具记录（检查器本身是 FR-025 明确要求的交付能力） |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 强化 Controlled Execution 与 Change Validation：句级识别器实测 61 技能回填模拟 0 未声明误差（`test-evidence/m04-audit-probe.txt`）；Fact Impact Sweep affected 6 测试文件 + review-repair-r1 增补 2 个按路径/共享树钉值的既有守卫（F-17/F-18）+ 两项变异演练设计（C-55）；既有引擎零 schema 回归断言（C-51/C-55） |
| XIV | One Source of Truth (Authority & Reference Discipline) | ⚠ Partial — see Complexity Tracking | 概念唯一 owner [[STR-001]]；机器值域唯一 fact（C-40）；既有 owner 指针引用不复述（C-05/C-11）；Partial 原因：检查器在 `scripts/python/skill-delegation-check.py` 内实现 `skill-reference-definitions.md` 的 NP-2…NP-8 归一化，与该 owner § Boundary「仅 tests/ 可执行」存在跨 owner 张力（T-002；Complexity Tracking 第 1 行）；Pinned 字面量仅在 Shared Strings 与守卫测试 |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | owner 文档对基准读者写作（术语定义在页首/边界表带 owner 指针）；检查器 detail 为事实描述并引用 owner；quickstart 逐例 Premises |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 缺输入/坏 fact exit 2；不完整回传父层不消费不补填；声明未声明/非法内联理由具名拒绝；同作者审计发现与处置落 `test-evidence/plan-audit.md` |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新顶层/运行时目录；新文件落既有 area；测试临时物走 `tmp_path`；证据落既有 `test-evidence/`；无未登记目录 |
| XVIII | Grounded Naming | ✅ Pass | 名称取 requirements/clarify 既有词（`skill-delegation`、[[STR-010]]、形态/finding 字面量、`delegation-cycle`/`delegation-depth-exceeded`）；新检查器名 `skill-delegation-check.py` 按 Q-02 授权沿用同族既有检查器命名约定（`surface-interface-check.py` / `structure-review-check.py`）作描述性自选 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径/旗标/标签即语义（`--action check`、`--format`、`finding_labels`、`declaration_grammar` 无需猜）；封闭集在 fact/owner 单点列出并由测试钉住 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 新守卫为小夹具契约测试，经唯一 runner 默认并行档运行；不改 runner 参数；无慢测或时长注册表；docs-only 阶段不跑测试 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 新检查器遵循 `-h/--help`、`--version` 单行、未声明选项非零退出、零写盘（C-42）；复用 `script_interface_cli` 约定；只读脚本亦有副作用/退出码声明 |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 阶段入口与收尾重读 requirements/constitution；方向审计按驱动 checkpoint 协议记录；同作者审计结果落 `test-evidence/plan-audit.md` |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；同作者检测与质量门由 fresh-context 只读子代理执行并记录；不新增第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command/skill 面；新检查器为只读脚本（非 surface），不参与 skill/command 表面名册；技能与命令的 `classification` 标记不变 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文由 `requirements.md:18` `**Input**` 逐字承载（278 chars，SC-010）；Summary 携带 owner 形态 fidelity ledger（稳定锚 + 要件四类 carried/disposed + 回译校验）；plan 不改写原文 |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 无未忽略 scratch：只读探针与证据落既有 worktree/`test-evidence/`；变更集 ⊆ SC-010 允许差异集（单一公式 owner：`requirements.md` SC-010；EAS 快照 `test-evidence/eas-snapshot-896b3f05d.txt`；注册载体已由 EAS lifecycle-target 成员承载）；临时探针清理；不触碰既有脏文件（基线 `test-evidence/dirty-file-baseline.txt`） |

**Gates Status**: ⚠ 25/26 rows Pass，1 Partial（XIV — 已登记于 Complexity Tracking 并对应 Decision Tension T-002），0 Fail；其余门禁全部通过。

**Re-check after Phase 1**: 2026-12-21 — 设计产物（`research.md`、`data-model.md`、4 份契约 60 条款、`quickstart.md`、`feature-ref.md`）落盘后复跑本表：25 行 Pass + 1 行 Partial（XIV，已登记 Complexity Tracking 与 T-002），0 Fail。复检要点：① C-01…C-60 与 requirements 34 FR / 10 SC 全覆盖（`feature-ref.md` §4/§5）；② data-model 的 13 实体 / 14 不变量 / 20 校验规则与契约一致；③ 检查器 CLI/退出码/finding 封集与 fact 键集合一致（C-36…C-41）；④ Fact Impact Sweep `affected` 6 个 token 遍既有测试文件（F-7/F-8/F-9）于 2026-12-21 review-repair-r1 增补 2 个按路径/共享树钉值的既有守卫（F-17/F-18），共 8 个（EAS 快照成员不变）；⑤ 变更集 ⊆ `requirements.md` SC-010 的允许差异集（单一公式与 EAS 快照 `test-evidence/eas-snapshot-896b3f05d.txt` 见 SC-010），无未定义聚合词；⑥ 同作者审计发现已处置（`test-evidence/plan-audit.md`）。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — 检查器作为单用途新只读脚本落地，而非扩展既有只读检查器

- **decision**: 技能委派的确定性只读校验/审计落在一个新的单用途脚本 `scripts/python/skill-delegation-check.py`（+镜像），而非扩展 `surface-interface-check.py` / `pin-audit.py` / `structure-review-check.py`。
- **antithesis**: 扩展现有 `surface-interface-check.py`（它已枚举 skills 与 commands 并已有 `--action check` CLI），把声明解析与未声明审计并入同一入口；当运维希望所有技能相关只读检查只有一个 CLI 入口、且其封闭 finding 列表不介意扩员时它更优——少一个脚本与镜像、少一个 CLI 契约面。
- **binding_constraints**:
  - pole_a: FR-025 允许复用或新增只读检查器，但既有检查器的 finding 闭集/动作面被既有契约测试精确钉住；新增 7 类声明/审计 finding 不得改写其闭集与语义（C-36…C-38；FR-032 零第二机制下的单一职责检查器）。
  - pole_b: 只保留一个技能面只读检查器入口，不增加脚本/镜像/CLI 契约面与维护成本。
- **discriminating_evidence**: 统计 `surface-interface-check.py` / `pin-audit.py` / `structure-review-check.py` 的封闭 finding/动作集合并核对既有契约测试是否断言精确相等；若扩展现有脚本是否需改动其被钉闭集——结果二值：需要改写既有闭集（则必须新建）或可无损并入（则可复用）。
- **expected_sacrifice**: SC-008 Source ↑ 满足 pole_a 即牺牲 pole_b：新增一个独立检查器脚本、镜像、CLI 旗标面与独立守卫模块，运维/代理需要知道第二个入口，且检查器数量增加。
- **revision_trigger**: 若后续出现统一的「所有只读检查器单一入口」治理要求或两个检查器 CLI 语义漂移导致使用混淆（≥2 次观测）→ 重开，评估把两者并入带子动作的统一入口并同步重钉既有闭集守卫。

### T-002 — 检查器内实现技能引用归一化，优先于 skill-reference owner 的「仅测试内可执行」边界句

- **decision**: 检查器按其判决路径实现 `skill-reference-definitions.md` 的接受形式与 NP-2…NP-8 归一化（结果须为 `skill`），把 `command-surface` 与归一化失败同判 `unresolvable-delegation-target`；不改写 `skill-reference-definitions.md` 的边界句。
- **antithesis**: 检查器不实现归一化，只按朴素裸名/精确路径匹配目标（或要求声明条目一律写规范 skill 名），归一化仍只由 `tests/contract/skill_reference_matrix.py` 的测试实现承担；当严格遵守 `skill-reference-definitions.md` § Boundary（「唯一可执行形态是 tests/ 内测试实现，永不进 scripts/、永不做门」）且声明作者愿意接受更严格式时它更优——零跨 owner 边界冲突、检查器更小。
- **binding_constraints**:
  - pole_a: FR-025 与 Clarifications 明确要求校验器按既有技能引用语法接受形式与 NP-2…NP-8 归一化为 `skill` 结果，`command-surface` 或失败同按 [[STR-011]]；声明作者可按既有语法书写参考形式（裸名/路径/`skill:`/引号等）。
  - pole_b: `skill-reference-definitions.md` § Boundary 规定该语法的唯一可执行形态在 tests/，不得在 scripts/ 或 gate 中出现第二实现。
- **discriminating_evidence**: 用声明夹具分别写入裸名、带引号、`skill:name`、路径形式与 `/name` 形式，运行检查器并断言归一化结果与 [[STR-011]] 触发；同时核对 skill-reference owner 文档仍逐字节未改——结果二值：夹具按 NP 语义判定且 owner 未改（成立）或出现第二字面量/owner 被改（不成立）。
- **expected_sacrifice**: SC-004 Source ↓ 满足 pole_a 即牺牲 pole_b：`scripts/` 下出现技能引用语法的第二个可执行实现，检查器正确性依赖与 owner 文档的手工同步；owner 的「仅测试内、不做门」边界句在本特性范围内被 requirements 覆盖而非修订。
- **revision_trigger**: 若 `skill-reference-definitions.md` 的接受形式或 NP 顺序发生修订（≥1 次），或检查器目标归一化与 `tests/contract/skill_reference_matrix.py` 的矩阵行出现 ≥1 处分歧，或 owner 方新增针对 gate 实现的显式允许/禁止修订 → 重开，评估：(a) 给该 owner 增加最小指针/allowance 句，或 (b) 把归一化下沉为共享 helper 供测试与检查器同源调用。

### T-003 — 未声明审计只扫 `SKILL.md` 正文（句级闭词识别），而非把 `references/**/*.md` 一并纳入

- **decision**: 未声明执行引用审计的扫描面闭合为每个技能的 `SKILL.md` 正文；识别器按「单反引号可归一化为 `skill` 的引用 + 同句闭合执行 cue + 五类排除组」判定，`references/**/*.md` 不在扫描面。
- **antithesis**: 把 `references/**/*.md` 一并纳入审计，并维持更宽的上下文词表，从而也捕获只在参考文档中描述的执行委派（例如 humanize-conclusion 的 `references/run-mode.md` 承载 run-agent 派发）；当参考文档被视为技能正文的等价面且团队愿意维护更大排除清单时它更优——覆盖面更完整。
- **binding_constraints**:
  - pole_a: FR-023/FR-025 要求无自动误报边界（不得标记阅读指针、软交接、自身、声明节、围栏代码、占位路径、runner 与命令面回退）且 A-11 回填 8 技能后全部既有技能审计 error 数 MUST 为 0；实测把 references 纳入会新增 11 条噪声/误报（软交接/边界说明/路径约定）。
  - pole_b: 参考文档中的执行委派也能被静态审计捕获，减少「声明写在 SKILL.md、执行描述藏在 references」的漏报风险。
- **discriminating_evidence**: 在同一 61 技能树（模拟 A-11 回填后）分别运行 SKILL.md-only 与 references-inclusive 两种扫描并统计未声明 finding 数（可复算证据与脚本见 `test-evidence/m04-audit-probe.txt`）：实测 SKILL.md-only 为 0、references-inclusive 为 9 条噪声/候选（含软交接与边界句）——结果二值：SM-only=0 且 references-inclusive>0（成立）或否则（不成立）。
- **expected_sacrifice**: SC-004 Source ↓ 满足 pole_a 即牺牲 pole_b：只在 `references/` 中描述执行委派的技能（如 humanize-conclusion 的 run-mode 说明）不会被静态审计自动发现，只能依靠作者按 A-11 回填声明与评审纪律覆盖。
- **revision_trigger**: 若出现「执行委派只写在 references 且未声明」逃逸到生产的实例（≥1 次），或 references 文本被规范化到零噪声可审计形态 → 重开，评估扩大扫描面或为 references 增加等价声明面。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/134-skill-delegation/
├── requirements.md               # 权威需求（clarify 已写回；34 FR / 10 SC / 15 shared strings）
├── checklists/
│   └── requirements.md           # 需求质量清单（requirements/clarify 阶段已产）
├── plan.md                       # 本文件
├── research.md                   # Phase 0：M-01…M-10 实测 + R-01…R-12 裁决
├── data-model.md                 # Phase 1：E-01…E-13 / I-01…I-14 / V-01…V-20
├── contracts/
│   ├── owner-and-boundaries.contract.md          # C-01…C-12
│   ├── forms-and-contracts.contract.md           # C-13…C-24
│   ├── recursion-and-declaration.contract.md     # C-25…C-45
│   └── postprocessing-and-delivery.contract.md   # C-46…C-60
├── quickstart.md                 # 快速验证路径（S-1 已执行基线 + S-2…S-11 计划场景）
├── feature-ref.md                # Feature 134 绑定、交付根、镜像映射、FR/SC 映射、overlap 裁决
├── tasks.md                      # tasks 阶段输出（本阶段不创建，是制品集成员）
├── verification.md               # implement 阶段输出（本阶段不创建，是制品集成员）
└── test-evidence/                # 规格子树证据类（plan-gates.txt / plan.jsonl / plan-audit.md / research-measurements.txt / sweep-*.txt 等）
```

### Source Code (repository root)

```text
shared/definitions/skill-delegation-definitions.md      # create：技能委派概念唯一 owner（框架源；镜像经 sync-mirrors 投影）
shared/declarations/facts/skill-delegation.yaml        # create：唯一最小声明事实（kind: mapping；框架源；镜像投影）
shared/declarations/contract.yaml                      # modify：末尾 append-only 登记 skill-delegation 键（框架源；镜像投影）
shared/definitions/subagent-definitions.md             # modify：§ Dispatch-Time Governance Obligation 仅追加 A-08 allowance 句（框架源；镜像投影）
shared/definitions/framework-map.md                    # modify：+3 注册行（框架源；镜像投影）
scripts/python/skill-delegation-check.py               # create：只读确定性校验/审计器（框架源；strict 镜像投影）
scripts/bash/create-new-skill.sh                       # modify：头部注释指针注册（框架源；镜像投影）
templates/skills-template.md                           # modify：注释指针注册可选声明（框架源；镜像投影）
templates/skills.md                                    # modify：+1 指针句（框架源；镜像 .specify/templates/skills.md + 手动双写 .specify/skills.md）
docs/reference/skills/specification.md                 # modify：+1 指针段（无镜像）
skills/external/{create-skills,improve-skills,sdd-loop-driver,sdd-project-setup,sdd-house-keeping,humanize-conclusion,coaching-skills}/
                                                       # modify：模板/接入面指针或 8 技能中的 7 个外部技能声明回填（含 create-skills 质量清单；镜像 .specify/skills/<name>/）
skills/internal/{manage-instructions,manage-todo,research-feature,run-skills,run-agent}/
                                                       # modify：3 个内部技能声明回填 + run-skills/run-agent 接入面（镜像 .specify/skills/internal/<name>/）
tests/contract/test_skill_delegation_owner_contract.py      # create：owner 页/边界/形态/契约/递归/接线/中性/131 未改
tests/contract/test_skill_delegation_validator_contract.py  # create：声明解析/校验/审计/退出码/fact/零写盘/回填零误差
tests/contract/test_skill_delegation_surfaces_contract.py   # create：模板/脚手架/接入面/镜像/fact 登记/8 技能条目/重钉守卫
tests/integration/test_skill_delegation_postprocessing.py   # create：既有引擎逐单元记账/去重/simple-unit/feature/WRAPUP-DEFERRED/STATE-SYNC
tests/contract/{test_sdd_loop_driver_skill.py,test_non_regression_070.py,test_sdd_project_setup_skill.py,test_sdd_house_keeping_skill.py,test_declaration_facts.py,test_structure_review_declarations.py}
                                                       # modify：6 处既有 pinned-test 同趟重钉（H2 集 4 / contract.yaml 键集与尾行 2）
```

**Structure Decision**: 本特性在现有框架仓库的 `shared/`（概念 owner + 声明事实 + 最小登记/指针/加法修订）、`scripts/`（一个只读检查器与一个脚手架指针）、`templates/`（技能模板与指南指针）、`skills/`（4 个接入面技能 + 8 个声明回填技能）与 `docs/`（一个参考页指针）中落地；不新增顶层目录、包、服务、存储、注册表或运行时。运行时镜像 `.specify/shared/`、`.specify/scripts/`、`.specify/templates/`、`.specify/skills/` 由 `scripts/python/sync-mirrors.py` 生成（禁止手改）；`.specify/skills.md` 是 `templates/skills.md` 的手动双写副本（与 `.specify/templates/skills.md` 镜像三者 byte-identical）。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/134-skill-delegation/plan.md` | standard-spec-stage | create | 本文件 |
| `.specify/specs/134-skill-delegation/research.md` | standard-spec-stage | create | Phase 0 实测与裁决 |
| `.specify/specs/134-skill-delegation/data-model.md` | standard-spec-stage | create | 逻辑模型 E/I/V |
| `.specify/specs/134-skill-delegation/contracts/owner-and-boundaries.contract.md` | standard-spec-stage | create | C-01…C-12 |
| `.specify/specs/134-skill-delegation/contracts/forms-and-contracts.contract.md` | standard-spec-stage | create | C-13…C-24 |
| `.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md` | standard-spec-stage | create | C-25…C-45 |
| `.specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md` | standard-spec-stage | create | C-46…C-60 |
| `.specify/specs/134-skill-delegation/quickstart.md` | standard-spec-stage | create | S-1 已执行 + S-2…S-11 计划 |
| `.specify/specs/134-skill-delegation/feature-ref.md` | standard-spec-stage | create | 绑定/交付根/镜像/FR-SC/overlap 裁决 |
| `.specify/specs/134-skill-delegation/tasks.md` | standard-spec-stage | create | tasks 阶段产出；本阶段不创建，是制品集成员 |
| `.specify/specs/134-skill-delegation/verification.md` | standard-spec-stage | create | implement 阶段产出；本阶段不创建，是制品集成员 |
| `shared/definitions/skill-delegation-definitions.md` | feature-delivery | create | 概念唯一 owner（框架源） |
| `.specify/shared/definitions/skill-delegation-definitions.md` | feature-delivery | create | 镜像（sync-mirrors.py 生成） |
| `shared/declarations/facts/skill-delegation.yaml` | feature-delivery | create | 唯一最小声明事实（框架源） |
| `.specify/shared/declarations/facts/skill-delegation.yaml` | feature-delivery | create | 镜像（同上） |
| `shared/declarations/contract.yaml` | feature-delivery | modify | 末尾 append-only 登记行 |
| `.specify/shared/declarations/contract.yaml` | feature-delivery | modify | 镜像（同上） |
| `scripts/python/skill-delegation-check.py` | feature-delivery | create | 只读确定性校验/审计器（框架源） |
| `.specify/scripts/python/skill-delegation-check.py` | feature-delivery | create | strict 镜像（同上） |
| `shared/definitions/subagent-definitions.md` | feature-delivery | modify | 仅 A-08 additive allowance 句 |
| `.specify/shared/definitions/subagent-definitions.md` | feature-delivery | modify | 镜像（同上） |
| `shared/definitions/framework-map.md` | feature-delivery | modify | +3 注册行 |
| `.specify/shared/definitions/framework-map.md` | feature-delivery | modify | 镜像（同上） |
| `templates/skills-template.md` | feature-delivery | modify | 注释指针（无活动声明节） |
| `.specify/templates/skills-template.md` | feature-delivery | modify | 镜像（同上） |
| `scripts/bash/create-new-skill.sh` | feature-delivery | modify | 头部注释指针；缺省无声明 |
| `.specify/scripts/bash/create-new-skill.sh` | feature-delivery | modify | 镜像（同上） |
| `templates/skills.md` | feature-delivery | modify | +1 指针句（指南源） |
| `.specify/templates/skills.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/skills.md` | feature-delivery | modify | 手动双写副本（与源 byte-identical） |
| `docs/reference/skills/specification.md` | feature-delivery | modify | 参考页指针段（无镜像） |
| `skills/external/create-skills/SKILL.md` | feature-delivery | modify | 创建步接入指针 |
| `.specify/skills/create-skills/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/external/create-skills/references/skill-creation-quality-checklist.md` | feature-delivery | modify | 质量清单声明判定项 |
| `.specify/skills/create-skills/references/skill-creation-quality-checklist.md` | feature-delivery | modify | 镜像（同上） |
| `skills/external/improve-skills/SKILL.md` | feature-delivery | modify | 改进/质量清单接入指针 |
| `.specify/skills/improve-skills/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/run-skills/SKILL.md` | feature-delivery | modify | 运行面接入指针（保留转述义务） |
| `.specify/skills/internal/run-skills/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/run-agent/SKILL.md` | feature-delivery | modify | anti-nesting 同句 + 派发治理接受 |
| `.specify/skills/internal/run-agent/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/manage-instructions/SKILL.md` | feature-delivery | modify | 声明回填（memory-recall / memory-record） |
| `.specify/skills/internal/manage-instructions/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/manage-todo/SKILL.md` | feature-delivery | modify | 声明回填（memory-recall / memory-record） |
| `.specify/skills/internal/manage-todo/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/research-feature/SKILL.md` | feature-delivery | modify | 声明回填（study-code） |
| `.specify/skills/internal/research-feature/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/external/sdd-loop-driver/SKILL.md` | feature-delivery | modify | 声明回填（create-agent / run-agent） |
| `.specify/skills/sdd-loop-driver/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/external/sdd-project-setup/SKILL.md` | feature-delivery | modify | 声明回填（run-agent） |
| `.specify/skills/sdd-project-setup/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/external/sdd-house-keeping/SKILL.md` | feature-delivery | modify | 声明回填（run-agent） |
| `.specify/skills/sdd-house-keeping/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/external/humanize-conclusion/SKILL.md` | feature-delivery | modify | 声明回填（run-agent） |
| `.specify/skills/humanize-conclusion/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/external/coaching-skills/SKILL.md` | feature-delivery | modify | 声明回填（improve-skills） |
| `.specify/skills/coaching-skills/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `tests/contract/test_skill_delegation_owner_contract.py` | pinned-test | create | 新守卫：owner 页/边界/形态/契约/递归/接线/中性/131 未改 |
| `tests/contract/test_skill_delegation_validator_contract.py` | pinned-test | create | 新守卫：声明解析/校验/审计/退出码/fact/零写盘/回填零误差 |
| `tests/contract/test_skill_delegation_surfaces_contract.py` | pinned-test | create | 新守卫：模板/脚手架/接入面/镜像/fact 登记/8 技能条目/重钉守卫 |
| `tests/integration/test_skill_delegation_postprocessing.py` | pinned-test | create | 新守卫：既有引擎逐单元记账/去重/simple-unit/feature/文档指针 |
| `tests/contract/test_sdd_loop_driver_skill.py` | pinned-test | modify | Fact Impact Sweep `affected`：PINNED_H2_SECTIONS 加入 Delegation Declaration |
| `tests/contract/test_non_regression_070.py` | pinned-test | modify | Fact Impact Sweep `affected`：expected H2 列表同点加入 |
| `tests/contract/test_sdd_project_setup_skill.py` | pinned-test | modify | Fact Impact Sweep `affected`：PINNED_H2 同点加入 |
| `tests/contract/test_sdd_house_keeping_skill.py` | pinned-test | modify | Fact Impact Sweep `affected`：PINNED_H2 同点加入 |
| `tests/contract/test_declaration_facts.py` | pinned-test | modify | Fact Impact Sweep `affected`：POST_134_FACT_KEYS 并入精确键集合断言 |
| `tests/contract/test_structure_review_declarations.py` | pinned-test | modify | Fact Impact Sweep `affected`：登记尾行重钉 + allowed_post_baseline 加 `skill-delegation` |
| `.specify/features/134-skill-delegation.md` | lifecycle-target | modify | 134 详情：Draft → Planned + Latest Review/Key Changes/Related Files/Last Updated |
| `.specify/features.md` | lifecycle-target | modify | 134 行 Status Draft → Planned + Last Updated；`Total Features` 不变 |

- **Lifecycle target**: present — `.specify/features/<ID>.md` 详情文件与 `.specify/features.md` 索引行（134 行已由 requirements 阶段建立）；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules / Status State Machine 拥有，本节不复述。本 plan 阶段迁移 `Draft → Planned`，MUST NOT 落 `Implemented`。

**Omitted standard members**: none（standard 形式，未省略任何标准成员）。

### Mirror Obligations

**Baseline measured before the edit**（2026-12-21，`research.md` M-02）：`python3 scripts/python/sync-mirrors.py --check` → rc 0；`templates/` 23 / `skills/external` 540 / `skills/internal` 163 / `agents` 20 / `scripts` 144 / `shared` 148 files byte-identical；6 条 projection ok；`diff -q templates/skills.md .specify/skills.md` 与 `diff -q templates/skills.md .specify/templates/skills.md` 均一致。判据为**本 spec 触及的镜像对无 NEW drift**；不写与既有漂移无关的绝对通过断言。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/definitions/skill-delegation-definitions.md` | `.specify/shared/definitions/skill-delegation-definitions.md`（pair `shared → .specify/shared`） | `sync-mirrors.py --write --only shared` 后 `--check --only shared` 无新增漂移；`cmp` 逐字节一致 |
| `shared/declarations/facts/skill-delegation.yaml` | `.specify/shared/declarations/facts/skill-delegation.yaml`（同上） | 同上 |
| `shared/declarations/contract.yaml` | `.specify/shared/declarations/contract.yaml`（同上） | 同上 |
| `shared/definitions/subagent-definitions.md`、`shared/definitions/framework-map.md` | `.specify/shared/definitions/{subagent-definitions,framework-map}.md`（同上） | 同上 |
| `scripts/python/skill-delegation-check.py` | `.specify/scripts/python/skill-delegation-check.py`（pair `scripts → .specify/scripts`，strict） | `--write --only scripts` → `--check --only scripts` 无新增漂移；`cmp` 一致；不新增 projection 例外 |
| `scripts/bash/create-new-skill.sh` | `.specify/scripts/bash/create-new-skill.sh`（同上） | 同上 |
| `templates/skills-template.md` | `.specify/templates/skills-template.md`（pair `templates → .specify/templates`，排除 `commands`） | `--write --only templates` → `--check --only templates` 无新增漂移；`cmp` 一致 |
| `templates/skills.md`（镜像面） | `.specify/templates/skills.md`（pair `templates → .specify/templates`） | `--write --only templates` → `--check --only templates` 无新增漂移；`cmp` 逐字节一致 |
| `templates/skills.md`（手动双写面） | `.specify/skills.md`（`generate-instructions.sh` 仅缺文件时创建，本仓为手动双写；057 教训：同一源带两类镜像面分列两行） | `cmp templates/skills.md .specify/skills.md` 逐字节一致；`test_run_skills_wiring.py::test_c4` 双写断言通过 |
| `skills/external/{create-skills,improve-skills,sdd-loop-driver,sdd-project-setup,sdd-house-keeping,humanize-conclusion,coaching-skills}/…`、`skills/internal/{manage-instructions,manage-todo,research-feature,run-skills,run-agent}/…` | `.specify/skills/...` 与 `.specify/skills/internal/...` 对应投影（pairs `skills/external → .specify/skills` 扁平、`skills/internal → .specify/skills/internal`） | `--write --only skills/external`、`--write --only skills/internal` 后 `--check` 无新增漂移；`test_sdd_loop_driver_skill.py::test_c18_mirror_pair_no_drift` 等 MIRROR_FILES 断言通过 |
| `docs/reference/skills/specification.md`、`tests/**`、规格子树、`.specify/features/*` | —（无镜像 / 无分发义务） | 登记为 no-mirror surfaces；`feature-ref.md` §3 同表 |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here; this section MUST NOT be deferred to review or to implementation.*

**Record shape**: this section carries one instance of the fact-impact-sweep record; `contracts/` 与 `data-model.md` 不复写该形状。原始完整输出见 `test-evidence/fact-impact-sweep.txt`（所有命令 repo-root-relative、可复算）。
**Scope**: `tests/`（`--include='*.py'`；窄域条目在各自 scope 内具名）——既有钉住断言的宿主树；`tests/` 外（如 `.specify/archive/specs/069a-…/pre-change-file-hashes.txt`）不属于本 sweep 的测试树范围，另在末尾基线说明中披露。
**Reading**: hits — `affected` 8 个测试文件：token 遍 6 个（F-7 四个 H2 钉值文件，F-8/F-9 两个 contract.yaml 键集/尾行文件）+ 2026-12-21 review-repair-r1 按缺陷发现补入的 2 个按路径/共享树字面量钉值的既有守卫（F-17 `tests/contract/test_driver_gate_batch_containment.py`、F-18 `tests/contract/test_structure_review_owner.py`）；其余命中为 `coincidental` 或零命中。`F-1…F-4` 显式零命中。

### F-1 — token: `skill-delegation`（新 slug/名称）

- **pattern**: `'skill-delegation'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'skill-delegation' tests/`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-21）。

### F-2 — token: `Delegation Declaration`（新声明节标题字面量）

- **pattern**: `'Delegation Declaration'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'Delegation Declaration' tests/`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-21）。

### F-3 — token: 形态取值 / 内联理由码 / 七类 finding 标签闭集字面量

- **pattern**: `'isolated-subagent|inline-session|session-bound-context|no-isolated-carrier|interactive-continuity|delegation-cycle|delegation-depth-exceeded|undeclared-delegation-target|unresolvable-delegation-target|duplicate-delegation-target|forbidden-delegation-target|empty-delegation-condition|malformed-delegation-declaration'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -E -e 'isolated-subagent|inline-session|session-bound-context|no-isolated-carrier|interactive-continuity|delegation-cycle|delegation-depth-exceeded|undeclared-delegation-target|unresolvable-delegation-target|duplicate-delegation-target|forbidden-delegation-target|empty-delegation-condition|malformed-delegation-declaration' tests/`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-21）。

### F-4 — token: 新交付名称（检查器 / 事实 / owner 文档）

- **pattern**: `'skill-delegation-check|skill-delegation\.yaml|skill-delegation-definitions'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -E -e 'skill-delegation-check|skill-delegation\.yaml|skill-delegation-definitions' tests/`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-21）。

### F-5 — wording: 反嵌套原句三禁令（`subagent-definitions.md` / `run-agent/SKILL.md` 既有句，逐字保留）

- **pattern**: `'MUST NOT reference any driver/loop skill'` / `'MUST NOT instruct the subagent to load any skill'` / `'MUST NOT contain loop logic'`（三条各一次搜索，因 `grep -F -e` 多模式与 `-E` 冲突分别执行）
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'MUST NOT reference any driver/loop skill' tests/`；`grep -rn --include='*.py' -F -e 'MUST NOT instruct the subagent to load any skill' tests/`；`grep -rn --include='*.py' -F -e 'MUST NOT contain loop logic' tests/`
- **hits**:
  - coincidental `tests/contract/test_agents_run_skill_wiring.py:211` — reason: 断言三原句在 `run-agent` 正文存在；实现逐字保留原句、只在句后追加 allowance 新句（不含三原句字面量），断言不变且仍成立。
  - coincidental `tests/contract/test_agents_run_skill_wiring.py:212` — reason: 同上。
  - coincidental `tests/contract/test_agents_run_skill_wiring.py:213` — reason: 同上。
  - coincidental `tests/contract/test_sdd_invocation_governance.py:90` — reason: `ORIGINAL_PROHIBITION` 常量；守卫断言 gov 段逐字包含，实现保留原句，不变。
  - coincidental `tests/contract/test_sdd_invocation_governance.py:91` — reason: 同上。
  - coincidental `tests/contract/test_sdd_invocation_governance.py:92` — reason: 同上。

### F-6 — wording: `Anti-nesting obligation` 块锚点（`run-agent/SKILL.md` 编辑落点）

- **pattern**: `'Anti-nesting obligation'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'Anti-nesting obligation' tests/`
- **hits**:
  - coincidental `tests/contract/test_sdd_invocation_governance.py:84` — reason: `PROBE_START` 锚点；块边界不变，新增 allowance 句落在 `**Anti-nesting obligation` 与 `**Pre-dispatch probe` 之间，`test_the_pre_existing_probe_terms_still_hold` 所需 `反嵌套`/`层级`/`派发前`/`run-agent` 字样保留。
  - coincidental `tests/contract/test_role_transition_payload.py:220` — reason: 切片起点 `**Anti-nesting obligation`，终点 `**Pre-dispatch probe` 不变；`test_anti_nesting_red_lines_are_declared_by_their_owners` 所需 `driver/loop skill` / `load any skill` / `loop logic` / `subagent-definitions.md` 在本块保留。
  - coincidental `tests/contract/test_role_transition_payload.py:235` — reason: 同上（同一断言内的 stop 标记）。

### F-7 — token: 技能 `SKILL.md` H2 骨架精确相等钉值（3 个回填技能新增 `## Delegation Declaration`）

- **pattern**: `'What This Skill Does'`（命中 H2 钉值测试文件；搜索以 `-l` 列文件）
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rln --include='*.py' -F -e 'What This Skill Does' tests/ | sort`
- **hits**:
  - affected `tests/contract/test_sdd_loop_driver_skill.py`（`PINNED_H2_SECTIONS`, line 28）— current: 列表以 `"SDD Observer（…）"`, `"Default Response"`, `"Wrap-up"` 收尾（无 Delegation Declaration） — expected re-pin: 在 `"Wrap-up"` 前插入 `"Delegation Declaration"`（additive pin update，其余行不变；commented pin-update 说明）。
  - affected `tests/contract/test_non_regression_070.py`（`PREDECESSOR_H2_SECTIONS`, line 285 与 `test_skill_sections_are_additive_only`, lines 306/317-326）— current: expected 列表以 `+ ["Default Response"] + PREDECESSOR_H2_SECTIONS[-1:]` 收尾 — expected re-pin: 在 `PREDECESSOR_H2_SECTIONS[-1:]` 前插入 `["Delegation Declaration"]`（保持其前每个 H2 相对顺序不变）。
  - affected `tests/contract/test_sdd_project_setup_skill.py`（`PINNED_H2`, line 22 / 断言 line 97）— current: `PINNED_H2` 在 `"Default Response"`, `"Wrap-up"` 收尾 — expected re-pin: 在 `"Wrap-up"` 前插入 `"Delegation Declaration"`。
  - affected `tests/contract/test_sdd_house_keeping_skill.py`（`PINNED_H2`, line 13 / 断言 line 84）— current: `PINNED_H2` 在 `"Default Response"`, `"Wrap-up"` 收尾 — expected re-pin: 在 `"Wrap-up"` 前插入 `"Delegation Declaration"`。

### F-8 — count/token: `contract.yaml` 登记键集合精确断言

- **pattern**: `'POST_131_FACT_KEYS|POST_132_FACT_KEYS|allowed_post_baseline'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -E 'POST_131_FACT_KEYS|POST_132_FACT_KEYS|allowed_post_baseline' tests/`
- **hits**:
  - coincidental `tests/contract/test_declaration_facts.py:74` — reason: `POST_132_FACT_KEYS` 常量保持原样；新键以新常量 `POST_134_FACT_KEYS = {"skill-delegation"}` 追加于其后，不改既有块。
  - coincidental `tests/contract/test_declaration_facts.py:82` — reason: `POST_131_FACT_KEYS` 字面量被 131 守卫 regex 钉住，保持原样。
  - affected `tests/contract/test_declaration_facts.py:478` — current: `| POST_131_FACT_KEYS | POST_132_FACT_KEYS), (` — expected re-pin: 在末尾追加 `| POST_134_FACT_KEYS`（保持 `| POST_110_FACT_KEYS | POST_131_FACT_KEYS` 邻接，131 守卫 line 310 regex 仍命中），并在常量区新增 `POST_134_FACT_KEYS = {"skill-delegation"}`。
  - affected `tests/contract/test_structure_review_declarations.py:287` — current: `allowed_post_baseline = {"pre-action-structure-review", "pinning-declaration-kinds", "pinning-forms", "pinning-finding-labels", "pinning-scan-surface"}` — expected re-pin: 集合并入 `"skill-delegation"`（注释注明 134 追加），仍为精确集合断言。
  - coincidental `tests/contract/test_structure_review_declarations.py:292` — reason: 精确集合断言表达式本身不变（集合内容经 287 重钉），断言强度不削弱。
  - coincidental `tests/contract/test_structure_review_declarations.py:294` — reason: 同上（失败消息行）。
  - coincidental `tests/contract/test_structure_review_declarations.py:305` — reason: 131 守卫 regex 要求 `POST_131_FACT_KEYS = {"pre-action-structure-review"}` 字面量仍在，保持不变。
  - coincidental `tests/contract/test_structure_review_declarations.py:307` — reason: 同上（失败消息文本）。
  - coincidental `tests/contract/test_structure_review_declarations.py:310` — reason: 要求 `| POST_110_FACT_KEYS | POST_131_FACT_KEYS` 邻接；重钉保持该邻接（新常量追加在 POST_132 之后）。
  - coincidental `tests/contract/test_structure_review_declarations.py:311` — reason: 同上（失败消息文本）。

### F-9 — wording: `contract.yaml` 131 登记行为末行的精确断言

- **pattern**: `'registration line must be appended as the last line'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn --include='*.py' -F -e 'registration line must be appended as the last line' tests/`
- **hits**:
  - affected `tests/contract/test_structure_review_declarations.py:275` — current: `assert lines[-1] == "pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml"` — expected re-pin: 新末行期望改为 `skill-delegation: shared/declarations/facts/skill-delegation.yaml`，并把 131 行断言改为「存在于倒数第二行/仍存在且其前内容未变」+ 保留 baseline 键不变性循环；披露为 134 追加登记行的受钉重钉（不削弱精确性）。

### F-10 — wording/path: 技能模板与脚手架文件被既有测试引用

- **pattern**: `'skills-template\.md|create-new-skill\.sh'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rln --include='*.py' -E 'skills-template\.md|create-new-skill\.sh' tests/ | sort`
- **hits**:
  - coincidental `tests/contract/test_feedback_skill_conformance.py` — reason: 断言模板与技能含 `## Feedback` 节；新增注释指针不改该节。
  - coincidental `tests/contract/test_feedback_step_reference_form.py` — reason: 模板反馈指针形态；不变。
  - coincidental `tests/contract/test_no_nested_skills.py` — reason: 扫描嵌套技能目录；不新增目录。
  - coincidental `tests/contract/test_portable_skill_creation.py` — reason: 模板无 Tools 小节、保留 Resources 小节；新增注释不触碰。
  - coincidental `tests/contract/test_runtime_mode_gate.py` — reason: 模板 Feedback runtime-mode 门；不变。
  - coincidental `tests/contract/test_shared_reference_rewrite.py` — reason: 模板的 `shared/<type>/<file>` 路径形态解析；新增模板指针使用安装态路径 `.specify/shared/definitions/skill-delegation-definitions.md`（测试 docstring 允许模板硬编码安装态路径），合法。
  - coincidental `tests/contract/test_skill_install_layout_contract.py` — reason: 运行脚手架到临时目录校验 JSON 载荷；输出契约不变，新增注释指针不改变字段。
  - coincidental `tests/contract/test_stateful_skill_attribute.py` — reason: `assert "stateful" not in scaffold`（line 255）；脚手架指针注释不含 `stateful` 字样；模板 frontmatter 既有 stateful 注释保持。
  - coincidental `tests/contract/test_stateful_skill_notice.py` — reason: stateful 提示面；不变。
  - coincidental `tests/contract/test_stateful_skill_surfaces.py` — reason: 指针/章节断言；新增指针不删除既有 literals 与锚点。
  - coincidental `tests/contract/test_surface_interface_contract.py` — reason: 模板保留 `classification` 字段与程序面约定；不变。
  - coincidental `tests/contract/test_token_efficiency_gates.py` — reason: 模板引用的 token-efficiency 指向；不变。
  - coincidental `tests/integration/test_skill_install_layout_integration.py` — reason: 安装布局集成；不变。
  - coincidental `tests/integration/test_stateful_skill_fresh_init.py` — reason: fresh init stateful；不变。

### F-11 — token: `framework-map.md` 被既有契约测试引用（新增 3 行）

- **pattern**: `'framework-map'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rln --include='*.py' -F -e 'framework-map' tests/ | sort`
- **hits**:
  - coincidental `tests/contract/test_communication_channel.py` — reason: 检查 channel 行存在与镜像等价；新行不与 channel 行冲突，镜像由 sync 保持一致。
  - coincidental `tests/contract/test_directory_governance.py` — reason: 目录治理与 map 存在性/镜像；新行不新增目录。
  - coincidental `tests/contract/test_dogfooding_practice.py` — reason: 断言 tombstone/迁移说明行；不变。
  - coincidental `tests/contract/test_framework_map_archive_row.py` — reason: 断言 archive 行；新行为追加行，不改既有行。
  - coincidental `tests/contract/test_general_best_practices.py` — reason: 源/镜像登记与一致；新行同为两树一致。
  - coincidental `tests/contract/test_pin_audit_wiring.py` — reason: 断言 pinning 行存在与镜像；新行不含冲突项。
  - coincidental `tests/contract/test_pinning_distribution.py` — reason: pinning 分发指针；不变。
  - coincidental `tests/contract/test_prompt_adherence_owner.py` — reason: 断言 prompt-adherence 行含指定路径；不变。
  - coincidental `tests/contract/test_runtime_store_layout.py` — reason: 断言每个 store 恰一行（`.specify/<name>/`）；新行不含 store 路径。
  - coincidental `tests/contract/test_stateful_skill_surfaces.py` — reason: 断言 stateful owner/引擎行存在；新行不冲突。
  - coincidental `tests/contract/test_store_layout_live_refs.py` — reason: 断言 tombstone 行数 = 1 与活引用；新行不提及 tombstone。
  - coincidental `tests/contract/test_superagent_definitions.py` — reason: 断言 superagent 行存在并描述所有权；新行不冒用该词族的行形状（新增行指向本 owner）。
  - coincidental `tests/contract/test_superagent_zero_mechanism.py` — reason: 断言指针清单；新行不新增第二机制。

### F-12 — token: 技能引用 owner 路径（消费者 exact-one 守卫）

- **pattern**: `'skill-reference-definitions.md'`
- **scope**: `tests/contract/test_skill_reference_consumers.py`
- **command**: `grep -n -F -e 'skill-reference-definitions.md' tests/contract/test_skill_reference_consumers.py`
- **hits**:
  - coincidental `tests/contract/test_skill_reference_consumers.py:9` — reason: docstring；断言逻辑不变。
  - coincidental `tests/contract/test_skill_reference_consumers.py:42` — reason: `OWNER_PATH` 常量；不变。
  - coincidental `tests/contract/test_skill_reference_consumers.py:61` — reason: permitted class `owner`；不变。
  - coincidental `tests/contract/test_skill_reference_consumers.py:62` — reason: permitted class `owner-mirror`；不变。
  - coincidental `tests/contract/test_skill_reference_consumers.py:118` — reason: mirror 前缀判断；不变。
  - coincidental `tests/contract/test_skill_reference_consumers.py:165` — reason: negative case 构造；不变。
  - coincidental `tests/contract/test_skill_reference_consumers.py:382` — reason: 断言 permitted_class；不变。
  - coincidental `tests/contract/test_skill_reference_consumers.py:383` — reason: 同上；不变。
  - **约束（非重钉）**：五消费者技能（run-skills / create-skills / improve-skills / merge-skills / coaching-skills）实测各恰含 1 处 owner 路径引用；实现新增接线文本 MUST NOT 再引用 `shared/definitions/skill-reference-definitions.md`，且新增 SKILL.md 文本 MUST NOT 写入 `NP-*`/失败类名/判据字面量（该守卫 containment 扫描）。

### F-13 — count: humanize-conclusion `SKILL.md` 的 `SKILL.md` 计数与词元预算

- **pattern**: `'SKILL\.md"\) == 1|skill_mentions|est_tokens_controllable|budget_tokens'`
- **scope**: `tests/contract/test_humanize_command_surface.py`
- **command**: `grep -rn --include='*.py' -E 'SKILL\.md"\) == 1|skill_mentions|est_tokens_controllable|budget_tokens' tests/contract/test_humanize_command_surface.py`
- **hits**:
  - coincidental `tests/contract/test_humanize_command_surface.py:145` — reason: 统计的是 command template `templates/commands/humanize.md` 的 `SKILL.md` 出现数；本特性编辑技能 `SKILL.md` 且声明不含 `SKILL.md` 字样。
  - coincidental `tests/contract/test_humanize_command_surface.py:146` — reason: 同上。
  - coincidental `tests/contract/test_humanize_command_surface.py:147` — reason: 同上。
  - coincidental `tests/contract/test_humanize_command_surface.py:744` — reason: 同上模板断言。
  - coincidental `tests/contract/test_humanize_command_surface.py:1736` — reason: 预算上限 5000 断言不变；实测 `est_tokens_controllable=4121/5000`，新增 4 行声明余量充足。
  - coincidental `tests/contract/test_humanize_command_surface.py:1737` — reason: 同上失败消息。
  - coincidental `tests/contract/test_humanize_command_surface.py:1739` — reason: 同上。
  - coincidental `tests/contract/test_humanize_command_surface.py:1740` — reason: 同上失败消息。

### F-14 — wording: 脚手架脚本默认无 stateful 的断言

- **pattern**: `'"stateful" not in scaffold'`
- **scope**: `tests/contract/test_stateful_skill_attribute.py`
- **command**: `grep -rn --include='*.py' -F -e '"stateful" not in scaffold' tests/contract/test_stateful_skill_attribute.py`
- **hits**:
  - coincidental `tests/contract/test_stateful_skill_attribute.py:255` — reason: 脚手架脚本新增注释指针只提 `Delegation Declaration`/`skill-delegation-definitions.md`，不含 `stateful` 字样；断言保持成立。

### F-15 — token: 技能指南双写一致性

- **pattern**: `'GUIDE_SRC|GUIDE_LIVE|templates/skills\.md|\.specify/skills\.md'`
- **scope**: `tests/contract/`（`--include='*.py'`）
- **command**: `grep -rln --include='*.py' -E 'GUIDE_SRC|GUIDE_LIVE|templates/skills\.md|\.specify/skills\.md' tests/contract/ | sort`
- **hits**:
  - coincidental `tests/contract/test_context_management_owner.py` — reason: 断言 `.specify/skills.md` 存在作说明文档指针；不变。
  - coincidental `tests/contract/test_registry_completeness.py` — reason: 断言 `.specify/skills.md` 与 `templates/skills.md` 存在；不变。
  - coincidental `tests/contract/test_run_skills_wiring.py` — reason: `test_c4` 断言 `templates/skills.md` 与 `.specify/skills.md` 字节一致并含 `run-skills`/`speckit.skills`；实现双写保持一致、既有字样保留，新增指针句 insert-only。

### F-16 — wording: 技能引用消费者「恰一处」断言

- **pattern**: `'exactly one'`
- **scope**: `tests/contract/test_skill_reference_consumers.py`
- **command**: `grep -n -F -e 'exactly one' tests/contract/test_skill_reference_consumers.py`
- **hits**:
  - coincidental `tests/contract/test_skill_reference_consumers.py:8` — reason: docstring；断言逻辑不变。
  - coincidental `tests/contract/test_skill_reference_consumers.py:152` — reason: 失败消息；断言逻辑不变，受 F-12 约束保护。

### F-17 — path pin: Feature 119 containment guard pinning `tests/contract/test_sdd_loop_driver_skill.py`

- **pattern**: `'tests/contract/test_sdd_loop_driver_skill.py'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rln --include='*.py' -F -e 'tests/contract/test_sdd_loop_driver_skill.py' tests/ | sort`
- **hits**:
  - affected `tests/contract/test_driver_gate_batch_containment.py:58`（`GUARD_SUITES`）— 按路径钉 `test_sdd_loop_driver_skill.py` 逐字节等于 `1d6a6a8e9`；review-repair-r1 以声明式 allowance 处理：`DECLARED_GUARD_UPDATES` 增加 dated 条目 `2026-12-21 Feature 134 T074 / C-56 (FR-033): re-pin PINNED_H2_SECTIONS adds "Delegation Declaration" before "Wrap-up"; assertions unchanged; disclosed in 16db5b20e and review-repair-r1`；其余 6 个 guard suite 仍逐字节相等。
  - coincidental `tests/contract/test_sdd_loop_driver_skill.py:416`（`FEATURE_DELIVERABLE_PATHS` 自列）、`tests/contract/test_non_regression_064.py:175`（存在性列表）、`tests/contract/test_085_disposal_table.py:69`（存在性列表）— 仅路径存在性/清单引用，无字节钉值；不变，全量套件 `comm -13` 为空证明零新增失败。

### F-18 — path/token pin: Feature 131 owner guard pinning `shared/definitions/subagent-definitions.md` and `SECOND_DECLARATION_TOKENS`

- **pattern**: `'shared/definitions/subagent-definitions.md'` / `'single-writer'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rln --include='*.py' -E 'shared/definitions/subagent-definitions\.md|single-writer' tests/ | sort`
- **hits**:
  - affected `tests/contract/test_structure_review_owner.py:50`（`INTEGRATION_OWNERS`）— 按路径钉 `shared/definitions/subagent-definitions.md`（源与 `.specify/` 镜像）逐字节等于 131 implement-entry baseline；review-repair-r1 以声明式 allowance 处理：`DECLARED_INTEGRATION_OWNER_UPDATES` 仅允许在 § Dispatch-Time Governance Obligation 追加恰一行（前缀 `Bounded allowance (A-08):`），原三禁逐字保留、镜像同步（disclosed in 3195f8d93; review-repair-r1）；其余 8 个 integration owner 与 concurrency engine 仍逐字节相等。
  - affected 词面规避 — `SECOND_DECLARATION_TOKENS`（`tests/contract/test_structure_review_owner.py:124-145`）含 `single-writer` 扫描非 spec `shared/`；owner 页写域句改写为不含任何 `SECOND_DECLARATION_TOKENS` 字面量的等价表述（`单写者 / line registry / worktree-per-write-line / ownership mechanism`，并指向 `shared/definitions/subagent-definitions.md` § Dispatch-Time Governance Obligation）；本特性改动的全部 `shared/` 文件扫描零命中。
  - coincidental 其他引用 `shared/definitions/subagent-definitions.md` 路径的既有测试（存在性/指针/段落断言）— 未改其断言，全量套件 `comm -13` 为空证明零新增失败。

**基线说明（非本 sweep 测试树范围，披露用）**：`tests/contract/test_expression_compatibility.py` 的 069a 冻结哈希清单（`.specify/archive/specs/069a-flow-classification-docs-gates/notes/pre-change-file-hashes.txt`）包含 9 个本特性将触碰的技能 `SKILL.md`；该测试文件的 7 个用例在 133 冻结失败名基线（`.specify/specs/133-loop-state-recovery/baseline-failed.txt:94-100`）中已红，本特性不新增失败名（implement 阶段以 `comm -13` 证明）。

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — 本表承载列集，不定义值域。

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 既有 61 个技能、33 个命令模板与相关 owner 文档在位，可据以定义边界、回填声明与接线 | M-01：`skills/external` 18 + `skills/internal` 43 = 61 个技能；8 个回填技能 H2 尾部与插入锚点实测（`research-measurements.txt`）；requirements § 现状锚点 2026-12-21 实测 | verified | — |
| EP-002 | 既有 superagent-subagent 角色/结算、反馈/判定/量化引擎与口径可只读消费且无须改 schema | M-05/M-06/M-10：`subagent-definitions.md` § Dispatch-Time Governance Obligation 与 `run-agent` anti-nesting 块锚点实测；`feedback-utils.py` / `run-determination.py` / `exec-quant.py` 在位；守卫断言不变（F-5/F-6/F-12/F-13） | verified | — |
| EP-003 | 技能模板/脚手架与 create-skills / improve-skills / run-skills / run-agent 及既有守卫可在不破坏既有断言的条件下扩展 | M-01/M-06/M-09：模板/脚手架/4 接入面技能/清单在位；`test_stateful_skill_attribute.py:255` 等既有断言与新增指针兼容（F-10/F-14/F-15）；`sync-mirrors --check` rc 0 | verified | — |
| EP-004 | 镜像生成器覆盖 `shared/`、`scripts/`、`templates/`、`skills/` 触达对子并可 `--check` / `--write` | M-02：`sync-mirrors.py --check` rc 0（`templates` 23 / `skills/external` 540 / `skills/internal` 163 / `scripts` 144 / `shared` 148 files byte-identical，6 条 projection ok）；`MIRROR_PAIRS` 含全部触达对；`templates/skills.md` 双下游面实测一致 | verified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增守卫，且既有失败名可冻结为名字级基线 | 待 implement 阶段实测收集与基线冻结（`scripts/bash/run-tests.sh` 在位；本阶段 docs-only，测试预算 `status=not-run-docs-only`，未执行 collection/baseline）；133 冻结基线 285 行为当前最新参照 | unverified | — |
| EP-006 | `pre-action-structure-review-definitions.md:37` 提及的 `delegation-reuse carrier` 未在仓内落地，本特性不依赖它 | M-10：全仓仅一处文本提及、无声明/实现/测试；clarify Q-04 裁定保持缺口、不改 131 owner；`test_evidence/clarify-binding-rescan.txt` | verified | — |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — 本表承载列集，不定义值域。

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `028`: `.specify/features/028-feedback-mechanism.md`, `.specify/specs/028-sdd-workflow-refactor/verification.md`
- `058`: `.specify/features/058-sdd-loop-driver.md`, `.specify/specs/058-sdd-loop-driver/verification.md`
- `095`: `.specify/features/095-superagent-role.md`, `.specify/specs/095-superagent-role/verification.md`
- `122`: `.specify/features/122-super-sub-channel.md`, `.specify/specs/122-super-sub-channel/verification.md`
- `131`: `.specify/features/131-pre-action-structure-review.md`, `.specify/specs/131-pre-action-structure-review/verification.md`

**Extraction reading（2026-12-21 实测，M-07）**：五详情文件均无 `## Deferred` 节（0 条）；五 `verification.md` 抽取：`058` 的 `SC-001_status`…`SC-008_status` 均为 `partial`（8 行）+ `058:deferred_tasks=T031`（1 行），`122:deferred_tasks=T051`（1 行），`028`/`095`/`131` 零行（全 pass；028 `deferred_tasks=` 空；095 `deferred_tasks=none`）→ 合计 10 条抽取行，全部逐条处置如下。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `058:SC-001_status` | not-applicable | — | this-slice | 058 自身分阶段验收状态（partial）；058 是 U0–U6 驱动/拓扑正交 owner，本线不继承其测量（`.specify/specs/058-sdd-loop-driver/verification.md:15`） |
| 2 | `058:SC-002_status` | not-applicable | — | this-slice | 同上（partial，line 19）；058 自身断点形态演练待其 T031，不归本线 |
| 3 | `058:SC-003_status` | not-applicable | — | this-slice | 同上（partial，line 23）；058 自身变异演练延后不归本线 |
| 4 | `058:SC-004_status` | not-applicable | — | this-slice | 同上（partial，line 27）；058 自身异常注入演练延后不归本线 |
| 5 | `058:SC-005_status` | not-applicable | — | this-slice | 同上（partial，line 31）；058 自身双拓扑演练延后不归本线 |
| 6 | `058:SC-006_status` | not-applicable | — | this-slice | 同上（partial，line 35）；058 自身 git 审计演练延后不归本线 |
| 7 | `058:SC-007_status` | not-applicable | — | this-slice | 同上（partial，line 39）；058 自身并行演练延后不归本线 |
| 8 | `058:SC-008_status` | not-applicable | — | this-slice | 同上（partial，line 43）；058 自身收束项不构成本特性前提 |
| 9 | `058:deferred_tasks` | not-applicable | — | this-slice | 058 的 `deferred_tasks=T031`（line 53）是 058 自身延后任务；本线不改 058 流程、不认领它 |
| 10 | `122:deferred_tasks` | not-applicable | — | this-slice | 122 的 `deferred_tasks=T051`（line 515）是 122 自身延后任务；本线仅沿用其通道规则（零改动）、不认领它 |
| 11 | — | not-applicable | — | — | 零行读数：028/095/131 详情无 `## Deferred` 且其 `verification.md` 无 blocked/deferred/partial 状态行与非空 `deferred_tasks=`；10 条抽取行已全部处置，不连接任何其他源行 |

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| XIV One Source of Truth — 检查器脚本在 `scripts/python/skill-delegation-check.py` 内实现 `skill-reference-definitions.md` 的接受形式 + NP-2…NP-8 归一化（该 owner § Boundary 限定语法的唯一可执行形态在 tests/，不得进 scripts/ 或 gate） | requirements FR-025 与 Clarifications 明确要求确定性只读校验器按既有技能引用语法的接受形式与 NP-2…NP-8 归一化为 `skill` 结果（`command-surface`/失败同判 [[STR-011]]）；requirements 为本线终态权威且 A-12 明确不改写 `skill-reference-definitions.md`；已登记 Decision Tension T-002 并披露 | 仅做裸名/精确路径匹配（违反 FR-025 声明作者可用任意既有接受形式的要求，并把合法路径/`skill:`/引号写法误判 [[STR-011]]）；或改写 `skill-reference-definitions.md` 允许 gate 实现（超出 A-12 允许的编辑面且改写既有 owner 边界句，Q-04/FR-032 禁止） |

## Phase 0: Research Review

- **Standalone research file**: [`research.md`](./research.md) — 实测证据 M-01…M-10 与 12 条裁决 R-01…R-12（检查器新脚本载体与 CLI、最小声明事实内容、声明文法解析细节、未声明审计识别器与排除边界、形态/理由码/深度不落 fact、落点与接线编辑面、8 技能回填内容与位置、识别器词表落 fact、模板/脚手架缺省无声明、后处理零新机制、守卫组合与两项变异演练、docs-only 测试预算与同作者审计）。
- **Exploration pass（降级路径已披露）**：本阶段对 owner 文档/技能/模板/脚手架/既有测试/声明层做定向只读实测（`wc -l` / `grep -n` / `diff -q` / `sync-mirrors --check` / `skill-shape.py --json` / 事实搜索 / 句级识别器原型扫描），未依赖 Explore 子代理的整文件摘要；所有读数与命令见 `research.md` M-01…M-10 与 `test-evidence/research-measurements.txt`（可复算）。
- **Docs & memory consulted**: `.specify/constitution.md`（v1.23.0，26 原则）、`requirements.md`（clarify 已裁决）、`shared/definitions/{skill-reference,subagent,surface-interface,stateful-skill,superagent}-definitions.md`、`shared/workflow/feedback-step.md`、`shared/guidelines/decision-tension.md`、`shared/definitions/framework-map.md`、`templates/{skills-template,skills}.md`、`scripts/python/{declaration_reader,sync-mirrors,surface-interface-check,script_interface_cli}.py`、`tests/contract/` 相关守卫与 `test_evidence/clarify-cross-skill-audit.txt`。
- **Unknowns**: 无；待澄清项计数为 0（requirements `marker-count` pass）。
- **Deliberate deviations disclosed**: (1) plan 未运行 `/speckit.plan` 的 setup 脚本（固定身份 worktree 已预建、spec 目录手工 scaffold，沿用 requirements/clarify 结构）；(2) Q-02 三个子项由本 plan 裁定，requirements 本阶段不改写；(3) 检查器内实现技能引用归一化与 `skill-reference-definitions.md` § Boundary 的跨 owner 张力按 requirements 优先执行并披露为 Decision Tension T-002；(4) 未声明审计扫描面不含 references，披露为 Decision Tension T-003；(5) 原有 069a 表达式兼容守卫 `test_expression_compatibility.py` 7 个用例处于冻结失败基线，本特性不新增失败名。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-21):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 13 entities（E-01…E-13）+ 14 invariants（I-01…I-14）+ 20 validation rules（V-01…V-20） |
| Contracts | `contracts/` | 4 files, 60 clauses（C-01…C-60）：`owner-and-boundaries`（C-01…C-12）、`forms-and-contracts`（C-13…C-24）、`recursion-and-declaration`（C-25…C-45）、`postprocessing-and-delivery`（C-46…C-60） |
| Quickstart | `quickstart.md` | 11 scenarios：S-1 已执行基线（7 条命令的实测读数）+ S-2…S-11 计划场景（逐例 Premises + route (b)） |
| Feature reference | `feature-ref.md` | 23 声明交付根 + 镜像映射表（10 行）+ FR→条款 34 行 + SC→证据 10 行 + 6 个同趟守卫披露 + overlap 裁决（180 overlaps 实测） |
| Research | `research.md` | M-01…M-10 实测 + R-01…R-12 裁决 |
| Evidence（spec-subtree evidence class） | `test-evidence/` | `plan-gates.txt` / `plan.jsonl` / `plan-audit.md` / `research-measurements.txt` / `fact-impact-sweep.txt` / `overlap-plan.json` / `m04-audit-probe.txt` |

契约形态读数（2026-12-21，`python3 scripts/python/clause_extract.py .specify/specs/134-skill-delegation/contracts/*.md` 逐文件复算）：4 份契约的条款定义行均可提取且形态 `md-bold-closed`，clause id 连续 C-01…C-60（12 / 12 / 21 / 15）；`pre-analyze-check --stage plan` 的门读数见 `test-evidence/plan-gates.txt`（以该门实际输出为准，本节不预写计数）。

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | US1 场景 1 | owner 文档存在性/边界表/责任主体/单一定义点断言（`tests/contract/test_skill_delegation_owner_contract.py`）与第二定义点检索输出（C-01…C-06, C-11；`test-evidence/`） |
| SC-002 | US2 场景 1 | 形态选择矩阵与封闭理由/非法理由拒绝/等价差异矩阵断言（`test_skill_delegation_owner_contract.py`；C-13…C-17, C-24） |
| SC-003 | US3 场景 1 | 输入字段映射、回传必填项/不完整拒绝、失败传播与内联保留断言（`test_skill_delegation_owner_contract.py`；C-18…C-23） |
| SC-004 | US4 场景 1 | 检查器 CLI/退出码/零写盘/七类 finding/排除边界夹具 + 回填后真实树 exit 0 + 模板/脚手架/接入面守卫（`test_skill_delegation_validator_contract.py`、`test_skill_delegation_surfaces_contract.py`；C-32…C-44, C-46…C-48） |
| SC-005 | US5 场景 1 | 链身份/循环/深度/预算/写域/反嵌套 additive/嵌套 SDD 断言与 `subagent-definitions.md` diff（`test_skill_delegation_owner_contract.py`；C-25…C-31） |
| SC-006 | US6 场景 1 | 既有引擎隔离 store 读数（共享 run id、异 unit_id、`duplicate: true`、`simple-unit`、feature flags）与 `WRAPUP-DEFERRED`/STATE-SYNC 指针断言（`tests/integration/test_skill_delegation_postprocessing.py`；C-24, C-49…C-53） |
| SC-007 | US7 场景 1 | 变更集路径归类、结构化搜索、依赖/目录清单与 `sync-mirrors.py --check` 输出（C-09, C-10, C-45, C-54, C-57, C-59；`test-evidence/scope-closure.txt`） |
| SC-008 | US7 场景 2 | 唯一入口 `run-tests.sh` 守卫输出、两项变异演练红跑记录、冻结失败名基线 `comm -13` 空（C-55, C-56；`test-evidence/mutation-drills.txt`、`guard-suite.txt`） |
| SC-009 | US7 场景 1 | 源↔镜像 `cmp` 与 `--check`、framework-map/指南/docs 指针检索、文档一致性（C-07, C-08, C-60；`test-evidence/` mirror 读数） |
| SC-010 | US7 场景 4 | `test-evidence/verbatim-check.txt`（`**Input**` 278 chars + SHA-256 持久化快照）、`test-evidence/eas-snapshot-896b3f05d.txt`（EAS 69 成员快照）、`test-evidence/dirty-file-baseline.txt`、相对 feature base 的变更集归类与禁止项扫描（C-12, C-58） |

