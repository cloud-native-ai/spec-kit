# Implementation Plan: 135-path-time-positioning — Path-Time Positioning（文件路径的时空定位）

**Branch**: `135-path-time-positioning` | **Date**: 2026-12-22 | **Spec**: `.specify/specs/135-path-time-positioning/requirements.md`
**Requirement → Feature**: `135-path-time-positioning` → Feature 135 Path-Time Positioning（文件路径的时空定位）
**Input**: Specification from `.specify/specs/135-path-time-positioning/requirements.md`（23 FR / 10 SC / 6 Shared Strings / 17 Assumptions / 9 Clarifications rulings；`**Input**` 逐字承载 brief §1.1 114 chars），`.specify/constitution.md` v1.23.0，Phase 0 实测（`research.md`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段单一成文链串行推进（research → contracts → data-model → quickstart/feature-ref → plan → 门禁 → 同作者审计 → Feature Integration → 提交与记账），后件消费前件已落盘输出，无并发 dispatch/settle 区间读数；同作者只读审计为 fresh-context 检测调用，不构成并发写载体。

## Summary

把用户委托原文（`requirements.md` `**Input**` 逐字承载，114 chars / UTF-8 306 bytes）收敛为一套可判定、可复算的「文件路径的时空定位（Path-Time Positioning）」机制，复用-first 落地为单一概念 owner + 最小声明事实 + 只读确定性引擎 + 既有面最小指针接线：

- **单一概念 owner（[[STR-001]]）**：新建 `shared/definitions/path-time-positioning-definitions.md`（+ 镜像），单一声明定义与组成（空间组件：仓库根相对 POSIX 路径 + 可选内容锚点；时间组件：可解析为唯一提交对象 ID 的 Git 版本标识；缺一不可；内容标识独立可选）、活路径引用 vs 时间冻结引用判据与两形态、规范形态 `<commit-id>:<path>[#<anchor>]` 与首 `:` / 首个未转义 `#` / 首个 `=` 分段、封闭转义 `%25`/`%23`（大写十六进制）、三类锚点 `#line=<n>` / `#heading=<text>` / `#symbol=<name>`、时间值域与归一化（完整/缩写/HEAD/branch/tag、annotated tag 剥离、non-commit 拒绝、区间/相对表达式拒绝）、工作区观察四值、只读确定性解析/校验语义（11 类封闭结果、退出码 0/1/2 且 `2>1>0`、批量输入序/索引/重复项/空集退出 2）、13 行相邻概念边界表、14 行框架面采用分类表（判据固定顺序 + 检验问句）、兼容/迁移与非目标、声明与引擎指针。
- **最小声明事实（[[STR-002]]）**：`shared/declarations/facts/path-time-positioning.yaml`（`kind: mapping`；`actions` / `anchor_kinds` / `time_input_categories` / `result_categories` / `workspace_observations` / `canonical_form_tokens` / `exit_codes`），经 `scripts/python/declaration_reader.py` 读取并在 `shared/declarations/contract.yaml` 末尾 append-only flat-key 登记（121→122 行）；引擎启动时读取事实并与自身发射条件表做集合相等断言，缺失/损坏/失配退出 2，不保留对外值域的第二份副本。
- **单一只读确定性引擎（[[STR-003]]）**：`scripts/python/path-time-positioning.py`（+ strict 镜像），动作封闭 `parse` / `format` / `resolve` / `check`；CLI 旗标/动作矩阵/JSON 与文本输出 schema/错误模板在 `contracts/engine-interface.contract.md` 钉死（Q-01）；只读零写盘（`sys.dont_write_bytecode = True`、无缓存/锁/临时文件）、零网络/不 fetch/不改 Git 状态、argv 数组无 shell、双跑逐字节一致、`-h/--help/--version` 零副作用、未声明选项（含裸 `--` 后）读取前退出 2。
- **既有面最小指针接线（Q-02，16 个源文件）**：shared workflow 3（`evidence-step.md`、`feature-integration.md`、`acceptance-hardening.md`）+ 命令模板 3（`implement.md` 在 Pinning bullet 后增 `- **Path-Time Positioning (consumer side)**:`、`review.md`、`seal.md`）+ 技能 10（review-feature-quality / review-sdd-process / code-review / implement-feature / seal-artifact / collect-evidence / manage-features / manage-history / memory-record / sdd-loop-driver `SKILL.md`）；代理模板实测无直接写入时间冻结内容主张者（observer journal 走既有 `journal-utils.py` 文法）故不编辑；每处只增补指向 [[STR-001]] 的指针句，不复制判据/闭集/表，不冻结活引用面，不重定义既有指针文法；镜像与 per-tool 副本由既有生成器产出。
- **声明与接线守卫**：`contracts/` 4 文件 62 条款 C-01…C-62（连续）；`data-model.md` 12 实体 / 17 不变量 / 28 校验规则；6 个新守卫模块 + 4 个既有测试精确重钉（`test_declaration_facts.py`、`test_structure_review_declarations.py`、`test_skill_delegation_surfaces_contract.py`、`test_stage_class_wiring.py`），每类红/绿 fixture、两项变异演练、唯一测试入口 `bash scripts/bash/run-tests.sh`、基线 `comm -13` 为空、`script-interface-check.py` 零新增违规。
- **范围闭合**：单 owner + 单事实 + 单引擎 + 最小指针接线 + framework-map 3 行 + glossary 提案（implement 收尾 `origin=auto`/`status=proposed`）+ 守卫；零第二套存储/注册表/服务/调度器/缓存/依赖/命令/技能/强制门；不联网/fetch/改史/push；不回溯重写既有记录（FR-018…FR-022）。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md` §2；`source_span` 均取 `requirements.md:18 **Input**` 原文片段，按出现序）：

- `source_span`: `requirements.md:18 **Input**「在整个框架中引入"文件路径的时空定位"机制」` · `kind`: `carried` · `target_span`: `范围量词「整个框架中」→ 14 行框架面采用分类表（C-07）+ 16 文件最小指针接线覆盖 8 载体族（C-51…C-55）；情态/顺序「引入…机制」→ 复用-first 单 owner/单事实/单引擎/最小指针接线（C-49/C-51…C-56/C-60，R-11）`
- `source_span`: `requirements.md:18 **Input**「传统上 一个文件通过文件路径进行定位(空间定位)」` · `kind`: `carried` · `target_span`: `空间组件定义（C-03）+ 规范文本形态（C-15）+ 路径安全/精确匹配（C-18/C-21）`
- `source_span`: `requirements.md:18 **Input**「但是基于git进行版本管理的项目中的文件还有一个git版本的标识(时间定位)」` · `kind`: `carried` · `target_span`: `时间组件定义（C-03）+ 时间值域/归一化/对象类型（C-19/C-20/C-21/C-33）`
- `source_span`: `requirements.md:18 **Input**「只有这两个结合在一起才能真正的明确定位一个文件或内容.」` · `kind`: `carried` · `target_span`: `质量约束「只有两者结合/真正明确定位」→ 缺一不可定义（C-03）+ 只读对象库确定性解析（C-28/C-33）+ 失败如实呈现/不伪造成功（C-30/C-31/C-47）`

**受众与受益类（派生解释，非委托原文片段）**：原文无独立受众子句；本线按范围量词「整个框架中」与受益对象「一个文件或内容」解释受众为框架维护者、代理与下游项目读者，落到 owner 页基准读者与客户端中性 shipped 文本（C-12），不列为 carried 台账项。
**回译校验（执行前按 §4 执行，非原文片段）**：从本 plan 执行文本重建四子句（定义与组成、规范形态与解析校验、框架各面采用义务与活/冻结边界、复用-first 落点）并逐要件比对原文，无范围收缩、无 dropped 项；原文语言与标点保留于 `requirements.md:18 **Input**`。

## Technical Context

**Language/Version**: Python `>=3.8` 标准库 only（新只读引擎 `scripts/python/path-time-positioning.py` 单文件；复用 `script_interface_cli.py` / `declaration_reader.py`；零新增第三方依赖）；Markdown（owner 文档、接线文件、规格产物）；YAML block-subset/v1（声明事实、`contract.yaml` 追加行）。
**Primary Dependencies**: 零新增——只读消费 `scripts/python/declaration_reader.py`（事实加载）、`scripts/python/script_interface_cli.py`（help/version/选项 helper）、`scripts/python/sync-mirrors.py`（镜像生成/核对）、`scripts/python/regen-command-copies.py`（per-tool 命令副本）、`scripts/bash/run-tests.sh`（唯一测试入口）、宿主 Git 2.43.5（只读对象查询）；无网络/模型/外部服务。
**Storage**: 无新存储根、无数据库、无缓存/索引/锁；唯一新增的存储类文件为 `shared/declarations/facts/path-time-positioning.yaml`（+ 镜像）与 `contract.yaml` 一行登记（另有概念 owner 文档与只读引擎两个新文件，见 Expected Artifact Set）；运行时记录仍走既有 session/feedback/exec-quant/retention store。
**Testing**: 唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <测试路径/参数>`（缺省 xdist 形态，路径与参数原样转交）；本阶段为文档型阶段：`targeted-set-v1` 在 stage_base=`54083aa02ab52807d896f0a255d010633860310d` 上无执行面变更，E3 行记 `status=not-run-docs-only`（六字段，`test-evidence/plan.jsonl`）；只跑确定性门与只读测量。
**Target Platform**: POSIX（Linux/macOS）；单进程只读 CLI，无 GUI、无网络、无常驻服务；owner 文档/接线文本为 Markdown。
**Project Type**: 框架规范 + 单文件只读引擎 + 声明事实 + 既有面指针接线 + pytest 契约守卫（framework repo + `.specify/` 镜像）；不新增顶层目录、命令或技能。
**Performance Goals**: 无运行时 SLA；每次 `resolve`/`check` 对目标仓库做常数次只读 Git 对象查询（`rev-parse`/`ls-tree`/`cat-file`/`ls-files`），线性于输入条数；无轮询、无 daemon、无索引。
**Constraints**: 引擎只读零写盘（含禁字节码缓存）/零网络/不 fetch/不改 Git 状态；封闭值域只在事实单一拥有；既有 owner 语义与格式不变；shipped 文本客户端中性且不新增 confirmation-gate 命中；不新增 instructions 节；镜像由生成器产出不手改；不 push；变更集 ⊆ SC-010 允许差异集。
**Scale/Scope**: 3 个新 shipped 根文件（owner 文档 / 事实 / 引擎）+ 镜像与命令副本投影（`shared → .specify/shared`、`scripts → .specify/scripts`、`templates → .specify/templates` + per-tool 命令副本、`skills/{external,internal} → .specify/skills`）+ 18 个既有 shipped 源文件编辑（`contract.yaml`、`framework-map.md`、3 shared workflow、3 command templates、10 skill `SKILL.md`）+ per-tool 命令副本 12 文件 + 技能镜像 10 文件（9 internal + 1 external）+ shared 镜像 7 文件（owner、fact、contract、framework-map、3 workflow）+ `tests/` 6 个新守卫模块 + 4 个既有测试重钉 + 2 个生命周期载体；plan 设计 bundle：4 契约 62 条款 + data-model（12 实体 / 17 不变量 / 28 校验规则）+ quickstart（9 场景）+ feature-ref + research。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 需求已裁决为准**：Clarifications 9 条（Q-01/Q-02 由本 plan 裁定；Q-03/Q-04 resolved）与 23 FR / 10 SC 是权威；plan 只细化落点与实现接口，不改 FR/SC 语义，`requirements.md` 本阶段零改动。
- **PA2 — Q-01 已裁定**：动作封闭 `parse`/`format`/`resolve`/`check`；CLI 旗标集合 `--action` / `--locator` / `--structured` / `--repo` / `--format` / `-h|--help` / `--version`；JSON/text 输出 schema 与错误消息模板见 `contracts/engine-interface.contract.md` C-35…C-38；声明事实键名与 statement 键集顺序见 data-model E-08 / C-49。
- **PA3 — Q-02 已裁定**：最小接线集合 = 3 shared workflow + 3 命令模板 + 10 技能 = 16 源文件，按载体族覆盖表（C-55）；代理模板经实测无直接写入者不入集合（C-54）；`framework-map.md` 增 3 行；镜像与副本经既有生成器（C-56）。
- **PA4 — 声明事实单份 mapping + flat-key 登记**：`path-time-positioning.yaml` 单文件 `kind: mapping`（与 134 先例同构）；`contract.yaml` 末尾追加 1 行；同趟重钉 3 个既有登记守卫（C-59），不改 `registered_facts` 序列。
- **PA5 — 引擎条件表与启动一致性校验**：引擎持最小发射条件表并在启动时经 `declaration_reader.load_fact` 与事实成员集做相等断言，失配/缺失/损坏退出 2；条件表是发射词汇表而非第二 owner；守卫从事实读取期望集合复算（C-41；Decision Tension T-002）。
- **PA6 — 语法/锚点语义**：`parse` 不访问仓库、不判可解析性，按 FR-006 无仓库词法规则披露 `input_category`（`full-commit`/`abbreviated-commit`/`mutable-ref`）且不归一化；`format` 只接受规范结构化位置值并拒绝非规范时间组件与非法锚点（`invalid-locator` exit 1）、非法路径（`unsafe-path` exit 1）及 schema 级畸形输入（exit 2）；仅含内容标识缺时间/路径的结构化输入为 `invalid-locator` 具名例外（exit 1）；`heading` 判据与 `pin-audit.py::_heading_texts` 同源且不改 pin-audit；`line`/`symbol`/二进制规则按 C-22…C-24。
- **PA7 — 工作区观察只读实现**：只对可变 ref 且解析提交 == 当前 HEAD 且有工作树时计算；`clean` 用 nofollow lstat + 字节比较 + 只读索引同 blob ID；其余为 `dirty`/`absent`/`not-applicable`（C-32；Decision Tension T-003）。
- **PA8 — 仓库上下文显式化**：`resolve`/`check` 必填 `--repo`，禁止默认/祖先 `.specify` 搜索；嵌套 worktree 解析自身 gitdir/HEAD/对象库；bare 允许（C-33/C-46；Decision Tension T-004）。
- **PA9 — 只读与确定性**：`sys.dont_write_bytecode = True`、零写盘/零网络/不 fetch/不改 Git 状态、argv 数组、固定环境变量、双跑逐字节一致、`script-interface-check.py` 零新增违规（C-42…C-44）。
- **PA10 — 文档型阶段与同作者审计**：plan 不运行 pytest（E3 `not-run-docs-only`；EP-005 保持 `unverified`）；同作者评分按 `.specify/shared/workflow/objective-analysis-gate.md` 委派两份 fresh-context 只读审计并落 `test-evidence/plan-audit.md`（R-12）。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表从 `.specify/constitution.md` v1.23.0 的 26 条现行原则动态派生（`^### <numeral>. <name>` 按出现顺序逐条渲染）；判据对象是 plan 阶段产物与设计裁决；Expected Artifact Set 中 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段交付，其执行合规由 review 按同表复核。

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（23 FR / 10 SC，Clarifications 9 条）派生；62 条款逐条承载 FR；`feature-ref.md` §4/§5 给出 FR→条款与 SC→证据映射 |
| II | Feature-Centric Development | ✅ Pass | 独立 Feature 135（clarify Q-03 裁定）；本阶段两载体同步 `Draft → Planned` 并记录 plan bundle；不新建/合并/拆分其他 Feature；`Total Features` 128 不变 |
| III | Intent-Driven Development | ✅ Pass | Summary 先述定义/组成/活冻结/引擎/接线边界的 what/why；Fidelity ledger 回指 `**Input**`；research R-01…R-12 记录实测驱动的设计裁决（选择与预期代价），反题/证伪条件/重开触发见 T-001…T-004 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 62 条款先于实现；C-58 列 6 个新守卫模块与两项变异演练；C-59 列 4 个受影响既有测试同趟精确重钉；implement 先红后绿 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册 / 配置 / tier / 指令符号链接变更；无新增 CLI 命令或受支持代理项；不编辑 agents 模板（C-54） |
| VI | Continuous Quality & Observability | ✅ Pass | 引擎封闭输出/错误模板/退出码与确定性双跑；事实降级 exit 2；门读数落 `test-evidence/plan-gates.txt`；机制侧修复（owner/fact/engine/guards），非症状抑制 |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 本阶段只落 plan 设计制品；状态上限 `Planned`；`Implemented` 归 `/speckit.implement`；`tasks.md`/`verification.md` 列为标准制品集成员 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数 M-01…M-16 取自代码/测试/真实清单（`research.md`）；`heading` 判据按代码 `pin-audit.py` 对齐（R-05）；git 能力经 2.43.5 实测（M-07） |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 单一 owner + 单一事实 + 单一只读引擎 + 最小指针接线；零新 daemon/服务/存储/注册表/调度器/队列/依赖/命令/技能；不新增 instructions 节 |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新文件落既有命名与位置（`shared/definitions/`、`shared/declarations/facts/`、`scripts/python/`、`tests/{contract,integration}/`）；无保留文件名占用；无新顶层目录 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：改动先落框架源（`shared/`、`scripts/`、`templates/`、`skills/`），`.specify/` 镜像经 `sync-mirrors.py --write` 生成；per-tool 副本经 `regen-command-copies.py` 再生 |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `declaration_reader.py`、`script_interface_cli.py`、`sync-mirrors.py`、`regen-command-copies.py`、`run-tests.sh` 与宿主 Git 只读查询；零新生成器/构建脚本/工具记录 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 强化 Controlled Execution 与 Change Validation：统一可解析/可复算的时空定位语义、只读确定性校验与如实失败；证据纪律保持（配置 ≠ 使用；不可判定如实降级） |
| XIV | One Source of Truth (Authority & Reference Discipline) | ⚠ Partial — see Complexity Tracking | 概念唯一 owner [[STR-001]]；机器值域唯一事实 [[STR-002]]（C-49）；既有 owner 指针引用不复述（C-11/C-13/C-57）；引擎保留最小发射条件表以满足 FR-019 启动相等断言——属宪法 XIV 三类合法副本之外的工程取舍（已登记 Complexity Tracking 第 1 行与 T-002），失配即退出 2 且事实仍为唯一对外 owner |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | owner 文档对基准读者写作（术语与定义在页首/边界表带 owner 指针）；引擎错误文案为稳定模板并带类别；quickstart 逐例 Premises |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 事实/输入错误退出 2、不可判定不伪造成功（C-30/C-31/C-47）；缺失对象/非 Git/脏工作区如实分类；同作者审计发现与处置落 `test-evidence/plan-audit.md` |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新顶层 / 运行时目录；新文件落既有 area；夹具走 pytest `tmp_path` 或 `.specify/.tmp/`（已忽略）并清理；证据落既有 `test-evidence/` |
| XVIII | Grounded Naming | ✅ Pass | 名称取 requirements/clarify 既有词（`path-time-positioning`、`Path-Time Positioning`、`[[STR-001]]`…`[[STR-006]]` 所引路径字面量）；引擎/事实名按同族既有约定（`*-definitions.md` / `*.yaml` / `path-time-positioning.py`）作描述性自选 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径/旗标/键名即语义（`--action parse|format|resolve|check`、`workspace_observation`、`result_categories`、`canonical_form_tokens`）；封闭集在事实/owner 单点列出并由测试钉住 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 新守卫为小 `tmp_path` fixture 契约测试，经唯一 runner 默认并行档运行；不改 runner 参数；无慢测或时长注册表；docs-only 阶段不跑测试 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 新引擎经 `script_interface_cli` helper 应答 `-h`/`--help`/`--version`；未声明选项在任何读取前退出 2；零写盘含字节码缓存（C-35/C-42/C-44），`script-interface-check.py` 零新增违规 |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 阶段入口与收尾重读 requirements/constitution；同作者审计（A/B 两份只读子代理）覆盖方向与产物；结果落 `test-evidence/plan-audit.md`；不新造重读机制 |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；评审按既有 git workflow 声明执行；同作者检测与质量门由 fresh-context 只读子代理执行并记录；不新增第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；引擎为只读内部脚本（非 human-facing command）；现有面朝向不变（`skills/` 61 与 `templates/commands/` 33 计数不变） |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文在 `requirements.md:18` `**Input**` 逐字承载（FR-001/SC-010，114 chars / SHA-256）；Summary 携带 owner 形态 fidelity ledger（源锚 + 要件四类 carried + 回译校验）；plan 不改写原文 |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 无未忽略 scratch：只读探针/证据落既有 worktree/`test-evidence/`；变更集 ⊆ SC-010 允许差异集（EAS 快照 `test-evidence/eas-snapshot-<sha>.txt` + `dirty-file-baseline.txt`）；临时探针清理；不触碰既有脏文件 `.specify/trigger/index.json` 与 observer journal |

**Gates Status**: ⚠ 25/26 rows Pass，1 Partial（XIV — 已登记 Complexity Tracking 并对应 Decision Tension T-002），0 Fail；其余门禁全部通过。

**Re-check after Phase 1**: 2026-12-22 — 设计产物（`research.md`、`data-model.md`、4 份契约 62 条款、`quickstart.md`、`feature-ref.md`）落盘后复核本表：25 行 Pass + 1 行 Partial（XIV，已登记 Complexity Tracking 与 T-002），0 Fail。复检要点：① C-01…C-62 与 23 FR / 10 SC 全覆盖（`feature-ref.md` §4/§5 由条款尾标机器抽取）；② 62 条款 ID 连续且 `clause_extract.py` 形态 `md-bold-closed`；③ data-model 12 实体 / 17 不变量 / 28 校验规则与契约一致；④ Fact Impact Sweep `affected` 4 个既有测试文件全部进入 Expected Artifact Set 的 `pinned-test` 行；⑤ 变更集 ⊆ Expected Artifact Set ∪ SC-010 允许差异集，无未定义聚合词；⑥ 同作者审计发现与处置见 `test-evidence/plan-audit.md`。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — 最小声明事实取单份 mapping 文件，而非多份 closed-set 事实

- **decision**: 机器封闭值域落单份 `shared/declarations/facts/path-time-positioning.yaml`（`kind: mapping`），登记为 `contract.yaml` 一条 flat-key；而非拆成 anchor-kinds / result-categories / time-input-categories 等多份 closed-set 事实文件。
- **antithesis**: 拆为 4–5 份 closed-set 事实文件（每个值域一份列表型 `statement`），沿用 132 pinning 的四事实形态；当多个独立消费方只需各自值域、且希望通用 `_closed_members` 列表读取器直接消费时它更优——单值域校验更简单、消费者无需了解嵌套键。
- **binding_constraints**:
  - pole_a: requirements FR-019 与 STR-002 固定单一最小声明事实路径（[[STR-002]]）且要求封闭值域至少含锚点种类/结果类别/时间输入类别/规范形态 token；单一事实让「缺失/损坏/失配退出 2」只有一个登记点与单份镜像/守卫核对。
  - pole_b: 每值域独立文件让 closed-set 读取器与消费者解耦，单值域变更只需改一份列表文件并按既有 flat-key 先例登记。
- **discriminating_evidence**: 用 `declaration_reader.py --action get --fact path-time-positioning` 读取并执行引擎启动校验：单 mapping 方案返回含全部 7 个 statement 键的一个对象且引擎以嵌套键集合做相等断言；把同一值域拆成多份文件时该 single-fact slug 查询将失败或需要多个 slug 加载；结果二值（单对象 7 键可读并校验通过 / 不能）。
- **expected_sacrifice**: SC-007 Source ↓ 单一 mapping 事实要求消费方解析嵌套 statement 键并整表校验，无法像独立 closed-set 文件那样由通用列表读取器直接消费。
- **revision_trigger**: 若出现 ≥2 个不相关消费方仅需单个值域且无法复用 `declaration_reader.load_fact` 的嵌套读取，或事实文件成为冲突热点（≥2 次同文件合并冲突）→ 重开，评估按值域拆分并同步登记/守卫。

### T-002 — 引擎保留最小发射条件表并在启动时与事实做相等断言，而非纯事实动态派生

- **decision**: 引擎在代码中保留最小发射条件表（覆盖全部 7 个 statement 值域：`actions` / `anchor_kinds` / `time_input_categories` / `result_categories` / `workspace_observations` / `canonical_form_tokens` / `exit_codes` 的成员集合），启动时经 `declaration_reader.load_fact` 读取事实并做集合相等断言，失配即退出 2。
- **antithesis**: 引擎完全从事实动态派生所有封闭集合（只做 schema 存在性/类型校验，不保留成员表）；当值域需要频繁增删、希望事实改动零代码同步时它更优——单处编辑即生效，引擎更小。
- **binding_constraints**:
  - pole_a: FR-019 明确要求引擎启动时从事实读取并与「自身条件表」比对，缺失/损坏/失配必须退出 2，代码不得持有第二份对外值域副本；事实被篡改加入未声明成员时必须 fail-closed 而非静默接受。
  - pole_b: 纯动态派生让新增/改名一个成员只需事实一处编辑，避免两处同步成本与漂移风险。
- **discriminating_evidence**: 在临时副本把 `result_categories` 增加一个引擎未实现的成员并运行引擎：条件表比较方案退出 2 且不输出任何结果，恢复事实后正常；纯动态派生方案不会因该篡改退出 2；结果二值（退出 2 / 非退出 2）。
- **expected_sacrifice**: SC-003 Source ↑ 值域成员增删时必须同时编辑事实与引擎条件表两处，变更集扩大为两处同步编辑与一次守卫重钉。
- **revision_trigger**: 若封闭值域在任一自然季度发生 ≥2 次增删，或出现条件表与事实同步成为重复缺陷源（≥1 次失配逃逸）→ 重开，评估改为守卫从事实派生期望集合并废弃引擎成员表。

### T-003 — 工作区观察直接做只读字节与索引比对，而非依赖 `git status` 语义

- **decision**: 工作区观察 `clean`/`dirty`/`absent` 按 C-32 用 nofollow `lstat`、blob 字节比较与 `git --no-optional-locks ls-files -s -z -- <path>` 索引 blob ID 比对直接计算；而非调用 `git status --porcelain` 归类。
- **antithesis**: 以一次只读 `git status --porcelain -- <path>` 的输出映射为 `clean`/`dirty`/`absent`，当实现希望最短代码路径且接受 porcelain 状态语义（含 assume-unchanged/skip-worktree/stat cache 行为）时它更优——单次命令、少写解析逻辑。
- **binding_constraints**:
  - pole_a: FR-011 固定 `clean` = 工作树常规文件字节等于解析 blob 字节 **且** 索引以同一 blob ID 跟踪；`dirty` 为其余差异；解析永不读取工作树/索引内容作为定位来源；只读探针要求索引不被刷新/写入。
  - pole_b: 实现简单、由 Git 自身解释工作树状态，避免自写 nofollow/字节/索引解析代码。
- **discriminating_evidence**: 构造两个夹具：(i) 索引跟踪改后 blob 而工作树恢复原字节；(ii) 工作树字节等于 blob 但索引缺失该路径（未跟踪/未暂存状态差异）。对两者运行引擎与 `git status --porcelain` 比较观察值：直接比对方案按 C-32 定义给出确定值（夹具 i dirty、夹具 ii dirty），而 porcelain 文案映射可能在 staged/worktree 冲突或未跟踪细分上产生与定义不同的分类；结果二值（符合 C-32 定义 / 不符合）。
- **expected_sacrifice**: SC-004 Source ↑ 需要额外实现只读 lstat/字节/索引比对与对应夹具（含父目录 symlink、已暂存差异），代码量高于单次 `git status` 调用。
- **revision_trigger**: 若索引格式/稀疏检出/大小写敏感配置导致直接比对在真实仓库出现 ≥1 次误判，或 Git 提供可配置的严格字节+索引单一只读查询 → 重开，评估替换实现并更新 C-32 判据。

### T-004 — 仓库上下文仅取显式 `--repo`，而非从引擎路径或工作目录自动发现

- **decision**: `resolve`/`check` 必须提供显式 `--repo PATH`，仓库发现只对该路径只读执行；无默认根、无引擎自身路径自定位、无 `.specify/` 祖先搜索。
- **antithesis**: 允许 `--repo` 缺省并像 `pin-audit.py` 一样经 `declaration_reader.find_repo(<引擎路径>)` 或当前工作目录自动发现宿主仓库；当交互调用者希望直接运行引擎而少写一个参数时它更优——CLI 更省事。
- **binding_constraints**:
  - pole_a: FR-012 明确要求仓库上下文由显式路径参数提供，MUST NOT 从引擎自身文件路径向上搜索或搜索 `.specify/`/任何祖先目录（避免在嵌套 worktree 或镜像调用中自匹配外层仓库）；嵌套 worktree 必须解析为自身 gitdir/HEAD/对象库。
  - pole_b: 自动发现让单仓交互调用省去参数，且与既有只读脚本的缺省根习惯一致。
- **discriminating_evidence**: 在嵌套 worktree 夹具中放置 `--repo` 指向内层 worktree（并从外层仓库或其镜像路径运行引擎）：显式方案解析内层 worktree 的 HEAD/对象并报告差异；自动发现方案会解析外层仓库或产生错误自匹配（HEAD/提交不一致）；结果二值（解析内层 / 解析外层或失败）。
- **expected_sacrifice**: SC-004 Source ↓ 调用方每次 `resolve`/`check` 都必须显式传 `--repo`，缺失即退出 2，交互便利性下降且所有夹具/守卫需提供显式路径。
- **revision_trigger**: 若真实调用中因缺省 `--repo` 导致 ≥2 次误用或集成摩擦，或引擎被嵌入只读流程需要零参数调用 → 重开，评估增加明确受限的默认路径规则并同步 C-33/C-46 与守卫。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/135-path-time-positioning/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output（M-01…M-16 + R-01…R-12）
├── data-model.md        # Phase 1 output（E-01…E-12 / I-01…I-17 / V-01…V-28）
├── quickstart.md        # Phase 1 output（S-1…S-9，逐例前提与 route (b) 钉住）
├── contracts/           # Phase 1 output（4 文件 62 条款 C-01…C-62）
│   ├── positioning-semantics.contract.md
│   ├── grammar-and-anchors.contract.md
│   ├── engine-interface.contract.md
│   └── declaration-and-wiring.contract.md
├── feature-ref.md       # Phase 1 output（绑定、交付根、镜像、FR/SC 映射、overlap 裁决）
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
shared/definitions/path-time-positioning-definitions.md      # 新概念唯一 owner（[[STR-001]]）（新增）
shared/declarations/facts/path-time-positioning.yaml         # 最小声明事实（[[STR-002]]）（新增）
shared/declarations/contract.yaml                            # 末尾 append-only 登记新事实（修改）
shared/definitions/framework-map.md                          # +3 客户端中性登记行（修改）
shared/workflow/evidence-step.md                             # 证据 dated 内容主张指针句（修改）
shared/workflow/feature-integration.md                       # feature 注册 dated 记录指针句（修改）
shared/workflow/acceptance-hardening.md                      # review/verification 记录时间上下文指针句（修改）
scripts/python/path-time-positioning.py                      # 只读确定性引擎（[[STR-003]]）（新增）
.specify/shared/definitions/path-time-positioning-definitions.md  # 镜像（sync-mirrors.py 生成）
.specify/shared/declarations/facts/path-time-positioning.yaml     # 镜像（同上）
.specify/shared/declarations/contract.yaml                   # 镜像（同上）
.specify/shared/definitions/framework-map.md                 # 镜像（同上）
.specify/shared/workflow/{evidence-step,feature-integration,acceptance-hardening}.md  # 镜像（同上）
.specify/scripts/python/path-time-positioning.py             # 镜像（scripts strict 对，同上）
templates/commands/implement.md                              # Skill Delegation 内 Pinning 之后 consumer pointer bullet（修改）
templates/commands/review.md                                 # Delegation 内指针句（修改）
templates/commands/seal.md                                   # Delegation 内指针句（修改）
# per-tool command copies (regenerated by scripts/python/regen-command-copies.py; no .specify/templates/commands/ mirror — retired)
.claude/commands/speckit.{implement,review,seal}.md
.github/prompts/speckit.{implement,review,seal}.prompt.md
.qoder/commands/speckit.{implement,review,seal}.md
.opencode/command/speckit.{implement,review,seal}.md
skills/internal/{review-feature-quality,review-sdd-process,code-review,implement-feature,seal-artifact,collect-evidence,manage-features,manage-history,memory-record}/SKILL.md  # 各增 1 指针句（修改）
skills/external/sdd-loop-driver/SKILL.md                     # ## Boundary 末增 1 指针句（修改）
.specify/skills/internal/.../SKILL.md                        # 9 个内部技能镜像（sync-mirrors.py 生成）
.specify/skills/sdd-loop-driver/SKILL.md                     # 外置技能镜像（同上）
tests/contract/test_path_time_positioning_owner.py           # 新守卫：owner 文档/边界/采用表/变异（新增）
tests/contract/test_path_time_positioning_grammar.py         # 新守卫：文法/转义/锚点/往返/format 拒绝（新增）
tests/contract/test_path_time_positioning_engine.py          # 新守卫：动作/CLI/结果/退出码/只读确定性/仓库与路径情形（新增）
tests/contract/test_path_time_positioning_declarations.py    # 新守卫：事实/登记/reader/失配（新增）
tests/contract/test_path_time_positioning_wiring.py          # 新守卫：接线/载体覆盖/framework-map/镜像（新增）
tests/integration/test_path_time_positioning_init.py         # 新集成守卫：fresh-init 分发（新增）
tests/contract/test_declaration_facts.py                     # 既有守卫 A-01：POST_135_FACT_KEYS 并入精确并集（修改）
tests/contract/test_structure_review_declarations.py         # 既有守卫 A-02：末行移位 + allowed_post_baseline（修改）
tests/contract/test_skill_delegation_surfaces_contract.py    # 既有守卫 A-03：contract.yaml 行数/末行移位（修改）
tests/contract/test_stage_class_wiring.py                    # 既有守卫 A-04：implement strip-card 基线哈希重测（修改）
.specify/features/135-path-time-positioning.md               # Feature 详情：Draft → Planned（修改）
.specify/features.md                                         # Feature 135 行：Draft → Planned + Last Updated（修改）
```

**Structure Decision**: 在既有 prompt/document framework + Python 确定性引擎结构内落点：新增单一概念 owner 页、一份最小声明事实与一个只读 stdlib 引擎（`scripts/python/path-time-positioning.py`，strict 镜像），既有 16 个共享 workflow / 命令模板 / 技能面只增补指向 [[STR-001]] 的最小指针句（+ 镜像与 per-tool 副本），`framework-map.md` +3 行，新增 6 个守卫模块并同趟精确重钉 4 个受影响既有测试；不新增顶层目录、存储、注册表、服务、命令或技能。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/135-path-time-positioning/plan.md` | standard-spec-stage | create | 本文件（in-place 填充） |
| `.specify/specs/135-path-time-positioning/research.md` | standard-spec-stage | create | Phase 0 实测 M-01…M-16 与裁决 R-01…R-12 |
| `.specify/specs/135-path-time-positioning/data-model.md` | standard-spec-stage | create | 逻辑模型 E-01…E-12 / I-01…I-17 / V-01…V-28 |
| `.specify/specs/135-path-time-positioning/contracts/positioning-semantics.contract.md` | standard-spec-stage | create | C-01…C-14 |
| `.specify/specs/135-path-time-positioning/contracts/grammar-and-anchors.contract.md` | standard-spec-stage | create | C-15…C-33 |
| `.specify/specs/135-path-time-positioning/contracts/engine-interface.contract.md` | standard-spec-stage | create | C-34…C-48 |
| `.specify/specs/135-path-time-positioning/contracts/declaration-and-wiring.contract.md` | standard-spec-stage | create | C-49…C-62 |
| `.specify/specs/135-path-time-positioning/quickstart.md` | standard-spec-stage | create | S-1…S-9（逐例前提与 teardown） |
| `.specify/specs/135-path-time-positioning/feature-ref.md` | standard-spec-stage | create | 绑定、交付根、镜像、FR/SC 映射、overlap 裁决 |
| `.specify/specs/135-path-time-positioning/tasks.md` | standard-spec-stage | create | tasks 阶段产出；本阶段不创建，是制品集成员 |
| `.specify/specs/135-path-time-positioning/verification.md` | standard-spec-stage | create | implement 阶段产出；本阶段不创建，是制品集成员 |
| `shared/definitions/path-time-positioning-definitions.md` | feature-delivery | create | 概念唯一 owner（[[STR-001]]） |
| `.specify/shared/definitions/path-time-positioning-definitions.md` | feature-delivery | create | 镜像（`sync-mirrors.py --write` 生成） |
| `shared/declarations/facts/path-time-positioning.yaml` | feature-delivery | create | 最小声明事实（[[STR-002]]） |
| `.specify/shared/declarations/facts/path-time-positioning.yaml` | feature-delivery | create | 镜像（同上） |
| `shared/declarations/contract.yaml` | feature-delivery | modify | 末尾 append-only 追加 1 行 flat-key 登记 |
| `.specify/shared/declarations/contract.yaml` | feature-delivery | modify | 镜像（同上） |
| `scripts/python/path-time-positioning.py` | feature-delivery | create | 只读确定性引擎（[[STR-003]]） |
| `.specify/scripts/python/path-time-positioning.py` | feature-delivery | create | 镜像（scripts strict 对，同上） |
| `shared/definitions/framework-map.md` | feature-delivery | modify | +3 客户端中性登记行（owner/fact/engine） |
| `.specify/shared/definitions/framework-map.md` | feature-delivery | modify | 镜像（同上） |
| `shared/workflow/evidence-step.md` | feature-delivery | modify | `## Notes for embedders` 末增 1 指针句 |
| `.specify/shared/workflow/evidence-step.md` | feature-delivery | modify | 镜像（同上） |
| `shared/workflow/feature-integration.md` | feature-delivery | modify | `## Feature Continuous Evolution` 末增 1 指针句 |
| `.specify/shared/workflow/feature-integration.md` | feature-delivery | modify | 镜像（同上） |
| `shared/workflow/acceptance-hardening.md` | feature-delivery | modify | `## Review Composition` 末增 1 指针句 |
| `.specify/shared/workflow/acceptance-hardening.md` | feature-delivery | modify | 镜像（同上） |
| `templates/commands/implement.md` | feature-delivery | modify | `## Skill Delegation` 内 Pinning 之后增 consumer pointer bullet |
| `templates/commands/review.md` | feature-delivery | modify | `## Delegation` 内增 1 指针句（`### Segment 1` 之前） |
| `templates/commands/seal.md` | feature-delivery | modify | `## Delegation` 末增 1 指针句 |
| `.claude/commands/speckit.implement.md` | feature-delivery | modify | per-tool 副本（`regen-command-copies.py` 再生） |
| `.claude/commands/speckit.review.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.claude/commands/speckit.seal.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.github/prompts/speckit.implement.prompt.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.github/prompts/speckit.review.prompt.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.github/prompts/speckit.seal.prompt.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.qoder/commands/speckit.implement.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.qoder/commands/speckit.review.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.qoder/commands/speckit.seal.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.opencode/command/speckit.implement.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.opencode/command/speckit.review.md` | feature-delivery | modify | per-tool 副本（同上） |
| `.opencode/command/speckit.seal.md` | feature-delivery | modify | per-tool 副本（同上） |
| `skills/internal/review-feature-quality/SKILL.md` | feature-delivery | modify | `## Boundaries` 末增 1 指针句 |
| `.specify/skills/internal/review-feature-quality/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/review-sdd-process/SKILL.md` | feature-delivery | modify | `## Boundaries` 末增 1 指针句 |
| `.specify/skills/internal/review-sdd-process/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/code-review/SKILL.md` | feature-delivery | modify | `## Strict Requirements` 末增 1 指针句 |
| `.specify/skills/internal/code-review/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/implement-feature/SKILL.md` | feature-delivery | modify | `## Boundaries` 末增 1 指针句 |
| `.specify/skills/internal/implement-feature/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/seal-artifact/SKILL.md` | feature-delivery | modify | `## Behavior Rules` 末增 1 指针句 |
| `.specify/skills/internal/seal-artifact/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/collect-evidence/SKILL.md` | feature-delivery | modify | `### 4. 边界申明` 末增 1 指针句 |
| `.specify/skills/internal/collect-evidence/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/manage-features/SKILL.md` | feature-delivery | modify | `## Boundaries` 末增 1 指针句 |
| `.specify/skills/internal/manage-features/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/manage-history/SKILL.md` | feature-delivery | modify | `## Boundaries` 末增 1 指针句 |
| `.specify/skills/internal/manage-history/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/memory-record/SKILL.md` | feature-delivery | modify | `## Path Conventions` 末增 1 指针句 |
| `.specify/skills/internal/memory-record/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/external/sdd-loop-driver/SKILL.md` | feature-delivery | modify | `## Boundary` 末增 1 指针句 |
| `.specify/skills/sdd-loop-driver/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `tests/contract/test_path_time_positioning_owner.py` | pinned-test | create | 新守卫：owner 文档与变异演练 |
| `tests/contract/test_path_time_positioning_grammar.py` | pinned-test | create | 新守卫：文法/锚点/往返/format 拒绝 |
| `tests/contract/test_path_time_positioning_engine.py` | pinned-test | create | 新守卫：引擎动作/结果/退出码/只读确定性/仓库状态 |
| `tests/contract/test_path_time_positioning_declarations.py` | pinned-test | create | 新守卫：事实/登记/reader/失配 |
| `tests/contract/test_path_time_positioning_wiring.py` | pinned-test | create | 新守卫：接线/载体覆盖/framework-map/镜像 |
| `tests/integration/test_path_time_positioning_init.py` | pinned-test | create | 新集成守卫：fresh-init 分发 |
| `tests/contract/test_declaration_facts.py` | pinned-test | modify | Fact Impact Sweep F-6 affected：并入 `POST_135_FACT_KEYS`（不削弱既有断言） |
| `tests/contract/test_structure_review_declarations.py` | pinned-test | modify | Fact Impact Sweep F-6 affected：登记行移位 + `allowed_post_baseline` 加键 |
| `tests/contract/test_skill_delegation_surfaces_contract.py` | pinned-test | modify | Fact Impact Sweep F-6 affected：contract.yaml 行数 121→122 + 末行移位 |
| `tests/contract/test_stage_class_wiring.py` | pinned-test | modify | Fact Impact Sweep F-7 affected：`BASELINE_SHA256["implement"]` 重测 |
| `.specify/features/135-path-time-positioning.md` | lifecycle-target | modify | 详情文件：`Draft → Planned` + plan 记录 |
| `.specify/features.md` | lifecycle-target | modify | 135 行状态 `Draft → Planned` + Last Updated（表头同趟） |

- **Lifecycle target**: present — `.specify/features/135-path-time-positioning.md` 详情文件与 `.specify/features.md` 索引 135 行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。

**Omitted standard members**: none.

### Mirror Obligations *(mandatory when any changed file has mirrors or generated copies)*

**Baseline measured before the edit**（2026-12-22，research M-02/M-03）：`python3 scripts/python/sync-mirrors.py --check` → rc 0；templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 145 / shared 150 files byte-identical + 6 条 projection ok；`python3 scripts/python/regen-command-copies.py --check` → rc 0。判据为**本 spec 触及的镜像 / 副本对无 NEW drift**；不写预写的绝对通过断言。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/definitions/path-time-positioning-definitions.md` | `.specify/shared/definitions/path-time-positioning-definitions.md`（pair `shared → .specify/shared`） | 与编辑前基线（rc 0）比较无 NEW drift；`cmp` 逐字节一致 |
| `shared/declarations/facts/path-time-positioning.yaml` | `.specify/shared/declarations/facts/path-time-positioning.yaml`（同上） | 同上 |
| `shared/declarations/contract.yaml` | `.specify/shared/declarations/contract.yaml`（同上） | 同上 |
| `shared/definitions/framework-map.md` | `.specify/shared/definitions/framework-map.md`（同上） | 同上 |
| `shared/workflow/{evidence-step,feature-integration,acceptance-hardening}.md` | `.specify/shared/workflow/{evidence-step,feature-integration,acceptance-hardening}.md`（同上） | 同上 |
| `scripts/python/path-time-positioning.py` | `.specify/scripts/python/path-time-positioning.py`（pair `scripts → .specify/scripts`，strict） | 同上 |
| `skills/internal/{review-feature-quality,review-sdd-process,code-review,implement-feature,seal-artifact,collect-evidence,manage-features,manage-history,memory-record}/SKILL.md` | `.specify/skills/internal/<name>/SKILL.md`（pair `skills/internal → .specify/skills/internal`） | 同上 |
| `skills/external/sdd-loop-driver/SKILL.md` | `.specify/skills/sdd-loop-driver/SKILL.md`（pair `skills/external → .specify/skills` 扁平） | 同上 |
| `templates/commands/{implement,review,seal}.md` | `.claude/commands/speckit.{implement,review,seal}.md`；`.github/prompts/speckit.{implement,review,seal}.prompt.md`；`.qoder/commands/speckit.{implement,review,seal}.md`；`.opencode/command/speckit.{implement,review,seal}.md`（12 文件；per-tool copies via `regen-command-copies.py`；NO `.specify/templates/commands/` mirror — retired） | `regen-command-copies.py --check` 无 NEW drift；副本含新增指针行 |
| `tests/`、规格子树、`.specify/features/135-path-time-positioning.md`、`.specify/features.md`、`test-evidence/` | —（无镜像 / 无分发义务） | 登记为 no-mirror surfaces；`feature-ref.md` §3 同表 |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here.*

**Record shape**: one instance of the fact-impact-sweep record; `contracts/` 与 `data-model.md` 不复写该形状。
**Scope**: `tests/`（`--include='*.py'`）——既有钉住断言的宿主树（F-7 的 scope 为其命名单文件）。所有命令以仓库根为相对基准、可复算。
**Reading**: hits — `affected: 4`（F-6 的 3 个既有测试文件节点；F-7 的 `test_stage_class_wiring.py` implement 参数节点）；其余命中全部 `coincidental` 或零命中。

### F-1 — token: 新概念/名称字面量 `path-time-positioning|spatiotemporal|时空定位`

- **pattern**: `'path-time-positioning|path_time_positioning|spatiotemporal|spatio-temporal|时空定位'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "path-time-positioning|path_time_positioning|spatiotemporal|spatio-temporal|时空定位" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-22）。

### F-2 — token: 新文件路径/文件 slug `path-time-positioning-definitions.md|path-time-positioning.yaml|path-time-positioning.py`

- **pattern**: `'path-time-positioning-definitions\.md|path-time-positioning\.yaml|path-time-positioning\.py'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "path-time-positioning-definitions\.md|path-time-positioning\.yaml|path-time-positioning\.py" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-22）。

### F-3 — token: 新事实 statement 键名 `anchor_kinds|time_input_categories|workspace_observations|canonical_form_tokens|result_categories`

- **pattern**: `'anchor_kinds|time_input_categories|workspace_observations|canonical_form_tokens|result_categories'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "anchor_kinds|time_input_categories|workspace_observations|canonical_form_tokens|result_categories" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-22）。

### F-4 — token: 连字符结果类别标签 `invalid-locator|unsafe-path|revision-unresolvable|path-absent|not-a-file|content-mismatch|object-missing|not-a-git-repo|anchor-unresolvable`

- **pattern**: `'invalid-locator|unsafe-path|revision-unresolvable|path-absent|not-a-file|content-mismatch|object-missing|not-a-git-repo|anchor-unresolvable'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "invalid-locator|unsafe-path|revision-unresolvable|path-absent|not-a-file|content-mismatch|object-missing|not-a-git-repo|anchor-unresolvable" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_harness_triple_structure.py:236` — reason: 既有无关 fixture id `negative-exclusion-anchor-unresolvable` 的子串命中；非本特性结果标签域，无断言变化。

### F-5 — token: 时间输入类别 `full-commit|abbreviated-commit|mutable-ref`

- **pattern**: `'full-commit|abbreviated-commit|mutable-ref'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "full-commit|abbreviated-commit|mutable-ref" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-22）。

### F-6 — count/token: `contract.yaml` 登记键集合与末行/行数精确钉值

- **pattern**: `'POST_134_FACT_KEYS|POST_131_FACT_KEYS|allowed_post_baseline|len\(lines\) == 121|registration line must be appended|POST_132_FACT_KEYS'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "POST_134_FACT_KEYS|POST_131_FACT_KEYS|allowed_post_baseline|len\(lines\) == 121|registration line must be appended|POST_132_FACT_KEYS" tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_skill_delegation_surfaces_contract.py::test_mirrors_and_contract_registration`（line 386）— current: `assert len(lines) == 121, (` — expected re-pin: `assert len(lines) == 122, (` 并同步该函数 lines 389-391 的末行期望顺移（`lines[-1]` = `path-time-positioning: shared/declarations/facts/path-time-positioning.yaml`；`lines[-2]` = `skill-delegation: ...`；`lines[-3]` = `pre-action-structure-review: ...`），保留 131 行断言与精确性。
  - coincidental `tests/contract/test_declaration_facts.py:74` — reason: `POST_132_FACT_KEYS` 常量保持原样。
  - coincidental `tests/contract/test_declaration_facts.py:83` — reason: `POST_134_FACT_KEYS = {"skill-delegation"}` 保留；新常量 `POST_135_FACT_KEYS` 追加其后。
  - coincidental `tests/contract/test_declaration_facts.py:88` — reason: `POST_131_FACT_KEYS = {"pre-action-structure-review"}` 保留（131 守卫 regex 钉住）。
  - affected `tests/contract/test_declaration_facts.py::test_registration_is_additive_and_both_consumers_are_in_scope`（line 484）— current: `| POST_131_FACT_KEYS | POST_132_FACT_KEYS | POST_134_FACT_KEYS), (` — expected re-pin: 新增常量 `POST_135_FACT_KEYS = {"path-time-positioning"}` 并在精确并集末尾追加 `| POST_135_FACT_KEYS`（保持 `| POST_110_FACT_KEYS | POST_131_FACT_KEYS` 邻接），断言强度不变。
  - affected `tests/contract/test_structure_review_declarations.py::test_contract_yaml_registration_line_is_appended_and_existing_keys_are_untouched`（line 275）— current: `), "registration line must be appended as the last line of contract.yaml (C-03)"` — expected re-pin: 该断言块（lines 273-281）末行期望改为 `path-time-positioning: shared/declarations/facts/path-time-positioning.yaml`；`lines[-2]` 期望改为 `skill-delegation: ...`；`lines[-3]` 期望保留 `pre-action-structure-review: ...`。
  - affected `tests/contract/test_structure_review_declarations.py::test_contract_yaml_registration_line_is_appended_and_existing_keys_are_untouched`（line 292）— current: `allowed_post_baseline = {` — expected re-pin: 集合加入 `"path-time-positioning"`（保留其余 6 键）。
  - affected `tests/contract/test_structure_review_declarations.py::test_contract_yaml_registration_line_is_appended_and_existing_keys_are_untouched`（line 298）— current: `assert set(contract) - set(baseline) == allowed_post_baseline, (` — expected re-pin: 断言表达式保持不变（精确集合相等，集合内容经 line 292 重钉）。
  - coincidental `tests/contract/test_structure_review_declarations.py:300` — reason: 失败消息文本不变。
  - coincidental `tests/contract/test_structure_review_declarations.py:311` — reason: 131 守卫 regex 要求 `POST_131_FACT_KEYS = {"pre-action-structure-review"}` 字面量仍在，保持。
  - coincidental `tests/contract/test_structure_review_declarations.py:313` — reason: 失败消息文本不变。
  - coincidental `tests/contract/test_structure_review_declarations.py:316` — reason: 要求 `| POST_110_FACT_KEYS | POST_131_FACT_KEYS` 邻接；重钉保持该邻接。
  - coincidental `tests/contract/test_structure_review_declarations.py:317` — reason: 失败消息文本不变。

### F-7 — count/token: `implement.md` strip-card 基线哈希钉值

- **pattern**: `'BASELINE_SHA256|279da3b6a3401bc55b1aa90fa9906b239b0ffd27a5ff5fa3fbecc2d360d6584e'`
- **scope**: `tests/contract/test_stage_class_wiring.py`（单文件）
- **command**: `grep -rnE "BASELINE_SHA256|279da3b6a3401bc55b1aa90fa9906b239b0ffd27a5ff5fa3fbecc2d360d6584e" tests/contract/test_stage_class_wiring.py`
- **hits**:
  - coincidental `tests/contract/test_stage_class_wiring.py:190` — reason: `BASELINE_SHA256 = {` 字典定义行结构不变。
  - affected `tests/contract/test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[implement]`（line 197）— current: `"implement": "279da3b6a3401bc55b1aa90fa9906b239b0ffd27a5ff5fa3fbecc2d360d6584e",` — expected re-pin: 按该测试 documented legitimate-edit 路径，用其 `strip_wiring` + `_sha256_text` 重测追加 C-52 指针 bullet 后的 implement.md 的 strip-card SHA-256 并更新该值及注释（其余 6 个模板哈希不变）。
  - coincidental `tests/contract/test_stage_class_wiring.py:558` — reason: 断言表达式 `assert _sha256_text(stripped) == BASELINE_SHA256[stem]` 不变。

### F-8 — token/count: 容器审计/脚本清单基线红项命中新引擎

- **pattern**: `'container_audit_empty_delta|container_audit_zero_new_members|container-baseline'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "container_audit_empty_delta|container_audit_zero_new_members|container-baseline" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_pinning_distribution.py:44` — reason: 容器基线路径常量；新增脚本只改变该既有基线红测试（`test_container_audit_empty_delta`）内部的 delta 项，不新增失败测试名。
  - coincidental `tests/contract/test_pinning_distribution.py:481` — reason: 该测试在 implement 起点基线已红（134 冻结基线含此名）；新增 `scripts/python/path-time-positioning.py` 与镜像只落在同一已红断言内，测试名不变。
  - coincidental `tests/contract/test_stateful_skill_surfaces.py:466` — reason: 同类容器基线 glob 读取；新增脚本不新增失败名。
  - coincidental `tests/contract/test_stateful_skill_surfaces.py:508` — reason: 该测试在 134 冻结基线已红；新增脚本只改变其内部 delta 计数，测试名不变。

### F-9 — token/count: `framework-map` 新增 3 行与 skill-delegation 登记行/行数守卫

- **pattern**: `'exactly three skill-delegation registration rows|framework_map\.splitlines\(\)\) >= 81'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "exactly three skill-delegation registration rows|framework_map\.splitlines\(\)\) >= 81" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_skill_delegation_surfaces_contract.py:395` — reason: 断言 `len(framework_map.splitlines()) >= 81`；新增 3 行使 81→84 仍满足，无断言变化。
  - coincidental `tests/contract/test_skill_delegation_surfaces_contract.py:412` — reason: 断言 skill-delegation 自身 3 个登记路径恰 3 行；新增行指向新路径，不改变该计数。

### F-10 — token: shipped 文本客户端中性/退役字面量守卫入口

- **pattern**: `'BANNED_PATTERNS|RETIRED_LITERAL'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rnE "BANNED_PATTERNS|RETIRED_LITERAL" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_shipped_surface_client_neutrality.py:30` — reason: 守卫模式定义；新增/修改 shipped 文本 MUST 避免 `Feature NNN` / `.specify/specs/NNN-` 等模式（契约 C-12/C-51…C-53），守卫断言不变。
  - coincidental `tests/contract/test_shipped_surface_client_neutrality.py:89` — reason: 扫描新 owner 文档/事实/引擎与接线文本必须零命中；无断言变化。
  - coincidental `tests/contract/test_shipped_surface_client_neutrality.py:104` — reason: 同上。
  - coincidental `tests/contract/test_store_layout_live_refs.py:44` — reason: 退役字面量正则定义；新增/修改文本避免 `.specify/memory` 字面量，守卫断言不变。
  - coincidental `tests/contract/test_store_layout_live_refs.py:122` — reason: 扫描框架源文件必须零退役字面量；无断言变化。
  - coincidental `tests/contract/test_store_layout_live_refs.py:155` — reason: 同上。

### F-11 — count: confirmation-gate 总量钉值（新增 shipped 文本零命中）

- **pattern**: `'GATE_TOTAL'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn "GATE_TOTAL" tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_clause_coverage.py:87` — reason: `GATE_TOTAL = 27` 钉值（该测试 `test_c5_gate_budget_is_unchanged_by_the_owner_document` 已在 134 冻结基线红）；新增/修改 shipped 文本不引入 `BLOCKING_RE` 命中（C-12/C-51…C-53），测试名不变。
  - coincidental `tests/contract/test_clause_coverage.py:296` — reason: 同上（同一已红断言的比较行）。
  - coincidental `tests/contract/test_sdd_diffusion.py:113` — reason: `PRE_CHANGE_GATE_TOTAL = 27` 既有钉值（`test_trigger_edit_moves_no_gate` 基线已红）；无新增 gate 命中。
  - coincidental `tests/contract/test_sdd_diffusion.py:578` — reason: 同一已红断言比较行。
  - coincidental `tests/contract/test_sdd_diffusion.py:579` — reason: 同一失败消息文本。
  - coincidental `tests/contract/test_neutrality_budget.py:54` — reason: `GATE_TOTAL = 27` 钉值（`test_c4_budget_total_and_violations_after_the_feature_landed` / `test_c5...` 基线已红）；无断言变化。
  - coincidental `tests/contract/test_neutrality_budget.py:176` — reason: 同一已红断言比较行；新文本零 `BLOCKING_RE` 命中。
  - coincidental `tests/contract/test_neutrality_budget.py:177` — reason: 同一断言失败消息文本行；无断言变化。

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this skeleton carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 宿主环境可用 Git CLI（2.43.5），可构建临时 git 夹具仓库做只读对象查询与失败情形成像 | research M-07：`git --version` 2.43.5；`rev-parse --show-object-format` sha1；`--is-shallow-repository` false；`--no-optional-locks ls-tree -z` 输出实测（`shared/definitions/pinning-definitions.md` 路径条目） | verified | — |
| EP-002 | 可用 CPython（3.11.11）与标准库离线运行新增引擎与守卫，不需要第三方依赖 | research M-05/M-15：`pyproject.toml` `requires-python = ">=3.8"`；`python3 --version` Python 3.11.11；既有 `declaration_reader.py` / `script_interface_cli.py` / `validate-requirements.py` 在本环境只读运行成功 | verified | — |
| EP-003 | 声明层（`shared/declarations/facts/` 52 份、`declaration_reader.py` 496 行、`contract.yaml` 121 行）可在不破坏既有事实前提下新增并读取一份最小事实 | research M-05/M-09：52 份事实、reader 496 行、contract 121 行、`contract.yaml` 末行 `skill-delegation: ...`；R-02/R-09 的 flat-key 追加与 3 个既有登记守卫重钉方案 | verified | — |
| EP-004 | 镜像生成器覆盖 `shared/`、`scripts/`、`templates/`、`skills/` 触达对子并可 `--check` / `--write`，命令副本生成器覆盖 3 个 per-tool 模板 | research M-02/M-03：`sync-mirrors.py --check` rc 0（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 145 / shared 150 byte-identical + 6 projection ok）；`regen-command-copies.py --check` rc 0 | verified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增守卫，且既有失败名可冻结为名字级基线 | 待 implement 阶段实测收集与基线冻结（`scripts/bash/run-tests.sh` 在位；本阶段 docs-only，`plan.jsonl` 记 `status=not-run-docs-only`，未运行测试套件；134 冻结基线 286 行为当前最新参照） | unverified | — |
| EP-006 | 既有相邻 owner 与守卫（pinning/evidence/journal/skill-reference/doc-consistency/seal/feedback/wrap-up）可只读消费且无须改其语义 | research M-08/M-10：相关 owner 与守卫在位数值与受影响钉值清单；`pin-audit.py` 841 行；既有基线红项不新增失败名；`test_pin_audit_*` / `test_pinning_*` 等既有守卫在位 | verified | — |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else.

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `120`: `.specify/features/120-pinning-methodology.md`, `.specify/specs/120-pinning-methodology/verification.md`
- `132`: `.specify/features/132-pinning-audit.md`, `.specify/specs/132-pinning-audit/verification.md`
- `083`: `.specify/features/083-mechanism-policy-separation.md`, `.specify/specs/083-mechanism-policy-separation/verification.md`
- `038`: `.specify/features/038-evidence-infrastructure.md`, `.specify/specs/038-goal-target/verification.md`
- `096`: `.specify/features/096-sdd-observer-agent.md`, `.specify/specs/096-sdd-observer-agent/verification.md`
- `099`: `.specify/features/099-speckit-seal.md`, `.specify/specs/099-speckit-seal/verification.md`
- `058`: `.specify/features/058-sdd-loop-driver.md`, `.specify/specs/058-sdd-loop-driver/verification.md`
- `124`: `.specify/features/124-docs-pattern-discipline.md`, `.specify/specs/124-docs-pattern-discipline/verification.md`
- `105`: `.specify/specs/105-runtime-store-layout/verification.md`（105 为 legacy index-only 行，无 Feature 详情文件）
- `123`: `.specify/features/123-commission-fidelity.md`, `.specify/specs/123-commission-fidelity/verification.md`
- `129`: `.specify/features/129-docs-evidence-gate.md`, `.specify/specs/129-docs-evidence-gate/verification.md`

依赖集依据：requirements § Related Feature 的 11 个候选 Feature（边界/引用关系，无合并/改绑）；三源抽取读数（2026-12-22 实测，research M-12）：10 个详情文件（105 为 legacy index-only 行、无 Feature 详情文件）均无 `## Deferred` 非空列表项；verification 状态行抽取 15 条（下表逐条处置），120/096/099/105 抽取 0 行（038 `deferred_tasks=none` 构成一条非空 `deferred_tasks` 行；105 无详情文件）。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `132:SC-009_status` | not-applicable | — | this-slice | 132 自身变更集验收 `partial`（`.specify/specs/132-pinning-audit/verification.md:62`）；本特性只引用其 pinning 边界且不改其 owner/事实/守卫，不继承其测量 |
| 2 | `083:SC-005_status` | not-applicable | — | this-slice | 083 自身验收 `partial`（`.specify/specs/083-mechanism-policy-separation/verification.md:146`）；技能引用语法边界只读引用，不继承其测量 |
| 3 | `038:deferred_tasks` | not-applicable | — | this-slice | 038 的 `deferred_tasks=none`（`.specify/specs/038-goal-target/verification.md:30`）是空声明而非延迟项；本特性只消费证据合同（`evidenceRefs` 不变），不认领 |
| 4 | `058:SC-001_status` | not-applicable | — | this-slice | 058 自身分阶段验收 `partial`（`.specify/specs/058-sdd-loop-driver/verification.md:15`）；058 是 U0–U6 驱动/状态脊正交 owner，本线不继承其测量 |
| 5 | `058:SC-002_status` | not-applicable | — | this-slice | 同上（line 19）；058 自身断点形态演练待其 T031，不归本线 |
| 6 | `058:SC-003_status` | not-applicable | — | this-slice | 同上（line 23）；058 自身变异演练延后不归本线 |
| 7 | `058:SC-004_status` | not-applicable | — | this-slice | 同上（line 27）；058 自身异常注入演练延后不归本线 |
| 8 | `058:SC-005_status` | not-applicable | — | this-slice | 同上（line 31）；058 自身双拓扑演练延后不归本线 |
| 9 | `058:SC-006_status` | not-applicable | — | this-slice | 同上（line 35）；058 自身 git 审计演练延后不归本线 |
| 10 | `058:SC-007_status` | not-applicable | — | this-slice | 同上（line 39）；058 自身并行演练延后不归本线 |
| 11 | `058:SC-008_status` | not-applicable | — | this-slice | 同上（line 43）；058 自身收束项不构成本特性前提 |
| 12 | `058:deferred_tasks` | not-applicable | — | this-slice | 058 的 `deferred_tasks=T031`（line 53）是 058 自身延后任务；本线不改 058 流程、不认领它 |
| 13 | `124:SC-008_status` | not-applicable | — | this-slice | 124 自身 docs Source pointer 验收 `partial`（`.specify/specs/124-docs-pattern-discipline/verification.md:311`）；本特性保持 docs 指针为活引用、不改其规则 |
| 14 | `123:SC-007_status` | not-applicable | — | this-slice | 123 自身委托保真验收 `partial`（`.specify/specs/123-commission-fidelity/verification.md:100`）；本特性 `**Input**` 逐字承载（C-01）且不改 123 owner |
| 15 | `129:SC-010_status` | not-applicable | — | this-slice | 129 自身 docs evidence gate 验收 `partial`（`.specify/specs/129-docs-evidence-gate/verification.md:64`）；本特性不改其门禁与 owner |
| 16 | — | not-applicable | — | — | 零行读数：120/096/099 详情无 `## Deferred` 非空项、verification 无 blocked/deferred/partial 状态行与非空 `deferred_tasks=`；105 无详情文件且其 verification 无此类行；15 条抽取行已全部处置，不连接任何其他源行 |

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| XIV One Source of Truth — 引擎在代码中保留最小发射条件表（7 个 statement 值域的成员词表）并在启动时与事实做集合相等断言 | FR-019 明确要求引擎启动时与自身条件表比对、缺失/损坏/失配退出 2 且不得静默接受；事实仍为唯一对外机器值域 owner，条件表仅为发射词汇并在失配时 fail-closed（Decision Tension T-002） | 纯事实动态派生无法区分「事实被篡改加入未实现成员」与合法值域，不能按 FR-019 在失配时退出 2；把条件表改为生成物需新增生成器/构建步骤，违反零第二机制与复用-first（C-60） |

## Phase 0: Research Review

- **Standalone research file**: [`research.md`](./research.md) — 实测证据 M-01…M-16 与 12 条裁决 R-01…R-12（owner 文档章节与单定义点、单份 mapping 事实、引擎 CLI/输出/错误模板、语法与 format 边界、锚点与 pin-audit 同源、工作区观察只读实现、显式仓库上下文与 Git 只读查询、Q-02 接线最小面与代理面排除、contract.yaml 登记与既有守卫重钉、守卫编制与变异/测试预算、复用-first 零第二机制、同作者审计与并发读数）。
- **Exploration pass（降级路径已披露）**：本阶段对 owner/共享 workflow/命令模板/技能/既有测试/声明层/依赖产物做定向只读实测（`wc` / `grep` / `sed` / `git rev-parse` / `ls-tree` / `sync-mirrors --check` / `regen-command-copies --check` / 事实抽取脚本），未派发 Explore 子代理做整文件摘要；降级路径为 bounded manual probe，读数与命令见 `research.md` M-01…M-16 与 `test-evidence/plan-measurements.txt`。
- **Docs & memory consulted**: `.specify/constitution.md`（v1.23.0，26 原则）、`requirements.md`（clarify 已裁决）、`shared/definitions/{pinning,skill-reference,script-interface,flow-class,commission-fidelity}-definitions.md`、`shared/workflow/{evidence-step,feature-integration,acceptance-hardening,objective-analysis-gate,feedback-step,artifact-commit-step}.md`、`shared/guidelines/decision-tension.md`、`templates/commands/{implement,review,seal}.md` 与相关技能 `SKILL.md`、`scripts/python/{declaration_reader,script_interface_cli,sync-mirrors,regen-command-copies,pin-audit,clause_extract}.py`、`tests/contract/` 相关守卫与 11 个依赖产物。
- **Unknowns**: 无；待澄清项计数为 0（requirements `marker-count` pass）。
- **Deliberate deviations disclosed**: (1) plan 未使用 Explore 子代理，改以只读实测命令（见上）；(2) 本阶段未运行 pytest（docs-only，E3 `not-run-docs-only`，EP-005 保持 `unverified`）；(3) `overlap-check.py` 报 `decision=overlap`（203 项，均为既有面 additive 指针修改/目录级声明，详见 `feature-ref.md` §7 与 `test-evidence/overlap-plan.json`），已按 §7.4 逐类归属裁决，本线不改 owner 语义、不并行写同一路径；(4) agent 模板不作接线编辑（C-54 实测依据）；(5) 未新增常驻 instructions 节（C-12/C-61）。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-22):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 12 entities（E-01…E-12）+ 17 invariants（I-01…I-17）+ 28 validation rules（V-01…V-28） |
| Contracts | `contracts/` | 4 files, 62 clauses（C-01…C-62）：`positioning-semantics`（C-01…C-14）、`grammar-and-anchors`（C-15…C-33）、`engine-interface`（C-34…C-48）、`declaration-and-wiring`（C-49…C-62） |
| Quickstart | `quickstart.md` | 9 scenarios（S-1 已执行基线；S-2…S-7 implement 后逐例前提与 route (b)；S-8 阶段门；S-9 teardown） |
| Feature reference | `feature-ref.md` | 21 shared delivery roots + 10 mirror mapping rows + FR→clause 23 rows + SC→evidence 10 rows + same-trip pinned-test disclosures + overlap 裁决（203 overlaps 实测） |
| Research | `research.md` | M-01…M-16 + R-01…R-12 |
| Evidence（spec-subtree evidence class） | `test-evidence/` | `plan-gates.txt` / `plan-measurements.txt` / `plan-audit.md` / `plan.jsonl` / `fact-impact-sweep.txt` / `overlap-plan.json` / `eas-snapshot-<sha>.txt` / `dirty-file-baseline.txt` |
| Expected Artifact Set | `plan.md` | 74 members（11 standard-spec-stage + 51 feature-delivery + 10 pinned-test + 2 lifecycle-target） |

契约形态读数（2026-12-22，`python3 scripts/python/clause_extract.py .specify/specs/135-path-time-positioning/contracts/*.contract.md` 复算）：4 份契约均为 `md-bold-closed`，条款数 14 / 19 / 15 / 14，ID 连续 C-01…C-62（62 unique）；`pre-analyze-check --stage plan` 的门读数见 `test-evidence/plan-gates.txt`（以该文件记录的实际读数为准，本节不预写计数）。

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | US1 场景 1 | `tests/contract/test_path_time_positioning_owner.py`（11 章节/定义组成/13 行边界表/单一定义点/变异演练；C-02, C-03, C-06, C-10, C-13） |
| SC-002 | US2 场景 1 | `tests/contract/test_path_time_positioning_grammar.py`（文法/分段/转义/锚点/往返/format 拒绝/内容标识；C-15, C-16, C-17, C-18, C-19, C-22, C-23, C-24, C-25, C-26, C-27） |
| SC-003 | US3 场景 1 | `tests/contract/test_path_time_positioning_engine.py`（四动作 CLI/输出/11 结果类别/退出码/批量/只读/确定性/事实/接口契约；C-26, C-27, C-28, C-29, C-30, C-31, C-33, C-34, C-35, C-36, C-37, C-38, C-39, C-40, C-41, C-42, C-43, C-44, C-45, C-46, C-47, C-48） |
| SC-004 | US4 场景 1 | `tests/contract/test_path_time_positioning_engine.py`（时间归一化/对象类型/脏工作区四值/浅克隆/重命名/大小写 Unicode/路径安全/嵌套 worktree；C-03, C-18, C-19, C-20, C-21, C-25, C-28, C-32, C-33, C-46） |
| SC-005 | US5 场景 1 | `tests/contract/test_path_time_positioning_owner.py` + `test_path_time_positioning_wiring.py`（14 行采用表/活冻结夹具/既有载体兼容；C-05, C-07, C-08, C-13, C-55） |
| SC-006 | US5 场景 4 | `tests/contract/test_path_time_positioning_wiring.py` + `tests/integration/test_path_time_positioning_init.py` + Fact Impact Sweep 接线 diff（C-08, C-11, C-50, C-51, C-52, C-53, C-54, C-55, C-57） |
| SC-007 | US6 场景 1 | `tests/contract/test_path_time_positioning_declarations.py` + 变更集归类/结构化搜索 + `sync-mirrors.py --check` + framework-map 指针检索（C-09, C-11, C-41, C-48, C-49, C-56, C-57, C-60） |
| SC-008 | US6 场景 3 | 唯一入口 `bash scripts/bash/run-tests.sh` 的守卫输出 + 变异演练记录 + 冻结失败名基线 `comm -13` + `script-interface-check.py` 输出（C-58, C-59） |
| SC-009 | US6 场景 2 | 源↔镜像 `cmp`/`--check` + framework-map 3 行指针解析 + docs-sync 评估 + glossary 提案记录 + 文档一致性（C-02, C-04, C-12, C-14, C-50, C-56, C-61） |
| SC-010 | US6 场景 4 | `test-evidence/verbatim-check.txt` + `test-evidence/eas-snapshot-<sha>.txt` + `test-evidence/dirty-file-baseline.txt` + 相对 feature base 的变更集归类读数（C-01, C-62） |
