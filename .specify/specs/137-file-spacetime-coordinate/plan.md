# Implementation Plan: 137-file-spacetime-coordinate — File Space-Time Coordinate（文件时空坐标）

**Branch**: `137-file-spacetime-coordinate` | **Date**: 2026-12-23 | **Spec**: `.specify/specs/137-file-spacetime-coordinate/requirements.md`
**Requirement → Feature**: `137-file-spacetime-coordinate` → Feature 137 File Space-Time Coordinate（文件时空坐标）
**Input**: Specification from `.specify/specs/137-file-spacetime-coordinate/requirements.md`

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This template restates none of their rules.

本阶段并发读数：`requested=24` / `effective=1` / `effective_reason=single-unit`（plan 为单执行体；内部同作者审计子代理是只读 fresh-context，不计写并发）。

## Summary

将 Feature 135 的时空定位能力**原地演进**为「文件时空坐标(File Space-Time Coordinate)」：

- 术语与协议：首选双语术语 [[STR-007]]（`文件时空坐标(File Space-Time Coordinate)`）；规范文本形态 `file://<filepath>@<hash>`，固定字面前缀 [[STR-004]]，按**最后一个 `@`** 切分，零转义字面路径，路径安全校验保留（FR-002…FR-007）。
- 定位对象：只定位 Git 提交树中的文件条目（常规文件 blob `100644`/`100755`）；彻底移除 `[#<selector>]` / `line`/`heading`/`symbol` 锚点与 `content_identity` 维度；任何 selector 形态或旧格式 `<40hex>:<path>` 输入一律判 [[STR-006]]（exit 1），不静默兼容（FR-005、FR-008）。
- 单套交付面：仍为唯一 owner [[STR-001]]、唯一声明事实 [[STR-002]]（键 [[STR-008]]、`statement` 精确 6 键、`canonical_form_tokens` 精确 2 键、`contract.yaml` 保持 122 行）、唯一只读确定性引擎 [[STR-003]]（四动作 `parse`/`format`/`resolve`/`check`、9 类封闭结果、退出码 0/1/2 优先级 `2>1>0`）；同步 6 个守卫、glossary 既有词条、framework-map 三行；16 个既有接线源实测纯指针、零改动；不新增第二套协议/owner/fact/engine/存储/命令/技能（FR-013、FR-014、FR-015）。
- Q-01 在 `research.md` + `contracts/engine-interface.contract.md`/`contracts/coordinate-grammar.contract.md` 裁定；Q-02 在 `contracts/declaration-and-wiring.contract.md` + 本文件 Fact Impact Sweep 裁定。
- 历史只读：`.specify/specs/135-path-time-positioning/`、`.specify/specs/136-sdd-loop-efficiency/` 与 135/136 两载体状态（`Ready for Review`）不动；137 两载体本阶段 `Draft → Planned`，Total Features 保持 130（FR-018、FR-021）。
- 本阶段为 plan（docs-only）：E3 `plan.jsonl` 记 `not-run-docs-only`；不运行测试套件/`--full`。

## Technical Context

**Language/Version**: Python `>=3.8`（`pyproject.toml` 既有 `requires-python`，2026-12-23 只读实测）；引擎与声明读取仅用 CPython 标准库（零新增第三方依赖）。
**Primary Dependencies**: 无新增依赖；只读复用 `scripts/python/script_interface_cli.py`、`scripts/python/declaration_reader.py`、宿主 `git` CLI（只读对象查询，argv 数组、无 shell、无 fetch）。
**Storage**: 无数据库/缓存/持久索引；唯一交付存储为既有单份 owner 文档、单份声明事实（YAML mapping）、单份引擎脚本、既有 `shared/declarations/contract.yaml`（122 行不变）；文档/术语面为 `.specify/glossary.md` 既有词条与 `shared/definitions/framework-map.md` 三行；镜像由 `scripts/python/sync-mirrors.py` 生成。
**Testing**: pytest 经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`；单节点/单文件 `--serial`、一般小集 `--workers 4`；6 个既有守卫模块原地重编 + 至少一次具名变异演练；plan 阶段不运行（E3 `not-run-docs-only`）；后续全量仅按 136 两槽位约定。
**Target Platform**: POSIX（Linux 宿主，Git CLI 可用）；Python 3.8+；引擎跨平台标准库实现（路径与 Git 只读查询）。
**Project Type**: single（Spec Kit 框架源 + 同仓 `.specify/` 运行时投影，two hats）。
**Performance Goals**: 无吞吐指标；只读确定性优先：同一输入与仓库状态双跑输出逐字节一致；单次动作仅做只读 Git 对象查询与工作区只读观察（无常驻、无网络）。
**Constraints**: 只读/离线/零写盘（含 `sys.dont_write_bytecode=True`、无 `__pycache__`/锁/临时文件）、零网络、不 fetch、不改 Git 状态；输出不含时间戳/绝对路径；声明事实启动读取/结构校验失败即 exit 2；client-neutral shipped 文本；镜像不手改；不 push、不切分支。
**Scale/Scope**: 4 个框架源共享交付根（owner/fact/engine/framework-map）+ 4 个 `.specify/` 镜像 + 1 个 glossary 既有词条 + 6 个重编守卫模块 + 2 个生命周期载体 + 本规格设计 bundle（plan/research/data-model/3 contracts/quickstart/feature-ref）；16 个接线源与模板/per-tool 副本零改动；EAS 27 成员。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Core Principles Compliance** (rendered from `.specify/constitution.md` v1.23.0, 26 principles in document order):

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 设计全部可追溯 requirements FR-001…FR-022 / SC-001…SC-010：`feature-ref.md` § 4/§ 5 与 `plan.md` § Success Criteria Acceptance Coverage |
| II | Feature-Centric Development | ✅ Pass | Feature 137 独立行与详情两载体同趟 `Draft → Planned`，Total Features 130 不变；135/136 状态不动（FR-014、FR-018、FR-020） |
| III | Intent-Driven Development | ✅ Pass | `research.md` R-01…R-12 记录裁决与依据；5 条承重决策（T-001…T-005）按 decision-tension owner 记录 antithesis/证据/代价/重开条件 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 契约 C-01…C-52 先行；实现阶段先重编 6 守卫（红）再改 owner/fact/engine（绿）；每类正反 fixture + 具名变异演练（C-48、C-49） |
| V | AI Agent Integration Standards | ✅ Pass | 不新增/不修改 agent 集成配置；引擎为 internal 只读脚本，接口经 `script_interface_cli.py`（C-33） |
| VI | Continuous Quality & Observability | ✅ Pass | 封闭结果/退出码/固定错误模板/只读探针/双跑一致/声明事实三层启动校验（C-21…C-35）；YAGNI：零第二机制、零新增依赖（C-52） |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 本阶段止于 `Planned`（不落 `Implemented`）；E3 `not-run-docs-only`；135/136 不回退；测试经唯一入口（C-49、C-52） |
| VIII | Code as the Single Source of Truth | ✅ Pass | 现状以只读代码实测（`research.md` M-03/M-04/M-06/M-09）为据，不凭文档印象；owner 声明以代码/契约落点为准（C-41、C-48） |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 只有单文件只读引擎 + 单份事实 + 单份 owner；零新服务/调度器/存储/命令/技能/依赖（C-52） |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新制品全部落 `.specify/specs/137-file-spacetime-coordinate/`（plan-template 约定的既有名）；无保留文件名冲突；路径即语义 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 走自身 SDD 流程（requirements→clarify→plan）；mechanism fix 落框架源 `shared/`、`scripts/` 并由生成器投影镜像（C-40、C-51） |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用既有 `script_interface_cli.py`/`declaration_reader.py`/`sync-mirrors.py`/守卫骨架；不新增检查器或工具记录（C-17、C-30、C-51） |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 提升 Change Validation（封闭结果/退出码/确定性）与 Task Understanding（简明双语术语 + `file://` 协议前缀）；不改反馈红线 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 语义 owner [[STR-001]]、机器值域 owner [[STR-002]]、正文只按指针引用；引擎三层启动校验：层 A1 CLI 用法/选项矩阵合法选项域（协议固定、fact 加载前校验，允许硬编码选项域元组）；层 A2 校验 schema/键集/类型与协议标量常量（`file://`/`@`、0/1/2）；层 B 四成员运行时词表即启动时经 `declaration_reader.py` 读取声明事实所得的值域（单一真源），不硬编码第二份运行时成员表（「无第二份硬编码值域副本」专指层 B）（T-005） |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 术语以简明中英文双语并列 [[STR-007]]；错误消息封闭英文短句；owner 与 glossary 提供定义与指针；无未解释行话 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | plan 阶段实测校正 brief 陈旧前提（Total 130、3 消费者守卫无需重钉），均披露于 `research.md`/`feature-ref.md`；事实失配=exit 2；子代理注入 fast-fail 子句 |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 无新顶层目录；临时夹具使用 `.specify/.tmp/`（已忽略，quickstart S-9）；新 spec 制品在既定规格子树 |
| XVIII | Grounded Naming | ✅ Pass | 首选术语来自用户委托原词并归一为 [[STR-007]]，保留用户原词为别名；文件/键名沿用既有 135 路径（owner/fact/engine）不另起名 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 用户视图：`file://<filepath>@<hash>` 一眼可辨协议、文件路径、版本；`parse`/`format`/`resolve`/`check` 输出直接携带 filepath/hash/commit/blob；单次改进只增加「文件级定位」一个维度 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 守卫测试设计允许 `--serial`/`--workers 4`；不改 runner；E3 docs-only 阶段不运行套件；全量按 136 两槽位（C-49） |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | `-h/--help` 四标签、单行 `--version`、未声明选项 exit 2、零副作用（C-18、C-33）；`script-interface-check.py` 零新增违规 |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | plan 入口重读规则/状态脊；`research.md`/`plan.md` 记录 R-01…R-12、T-001…T-005 与按规则修订的轨迹；审计后复检记录 |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更由 AI 撰写，实施后按 `.specify/workflow/git.md` 的 AI review 流程（直合 trunk + 读合并历史 AI review）执行；本阶段不落实现 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 引擎为 `internal` 机器接口（programmatic contract：调用、输入、输出、失败）；不注册人类入口；不新增表面 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | `requirements.md` 的 `**Input**` 逐字保留（195 字符 / UTF-8 423 字节 / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`，C-52）；本 plan 不转述或改写委托原文，三要点（双语术语+`file://`、只定位文件去 selector、`<filepath>@hash`）逐项落契约与任务 |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 本阶段写入均在已跟踪规格子树/载体/证据；临时夹具用忽略根 `.specify/.tmp/`；提交前跑 `gitignore-gate.py classify`；无未忽略 scratch（quickstart S-9） |

**Gates Status**: ✅ 26 Pass + 0 Partial + 0 Fail；无无理由 Fail。

**Re-check after Phase 1**: 2026-12-23 — 复检同一表（26 行）；设计产物（`research.md`、`data-model.md`、3 份契约 C-01…C-52、`quickstart.md`、`feature-ref.md`）落盘后复核：XIV 按 T-005 单一事实读取为 Pass；26 条 Pass；0 Fail；Complexity Tracking 无违规行。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file; it MUST NOT restate the criteria table, the rejection list or the threshold table.*

Fields: `decision`, `antithesis`, `binding_constraints` (with `pole_a` and `pole_b`), `discriminating_evidence`, `expected_sacrifice`, `revision_trigger`; record identifier `tension_id` (`T-NNN`).

### T-001 — 零转义字面路径，而非保留百分号转义层

- **decision**: `<filepath>` 按字面原样承载，零转义闭集：`#`、`:`、`@`、`%`、空格、Unicode、`[`/`]` 均为字面字符，不存在百分号编码/解码层（`%25`/`%23` 按字面三字符处理）；仅保留路径安全校验（C-03、C-04）。
- **antithesis**: 保留 135 的封闭转义（`%` → `%25`、`#` → `%23`，单次解码）并移入 `file://` 语法；当路径频繁含 `%`/`#` 且希望文本视觉上保持 ASCII 安全时它更优——已有 135 守卫/消费者无需改动编码层。
- **binding_constraints**:
  - pole_a: requirements 的 Clarifications Session 2026-12-23 第 2 条（零转义闭集）与 FR-006/FR-007/SC-003 明确要求无编码/解码层、`%25`/`%23` 按字面字符处理、`format` 不做任何转义或归一化。
  - pole_b: 保留 `%25`/`%23` 编码层可让既有 135 owner/fact/act 的 `escape_leader`/`escape_percent`/`escape_hash` token 与测试夹具继续有效，避免一次符号迁移。
- **discriminating_evidence**: 用两条夹具对照并复算 `parse(format(x)) == x`：`file://a#b@<hash>`（filepath 字面 `a#b`）与 `file://a%23b@<hash>`（filepath 字面 `a%23b`）。零转义方案下两条均 `parse` 成功、`format` 原样输出并原样往返；保留 `%25`/`%23` 转义方案下 `file://a#b@<hash>` 的 `#` 需被拒绝或编码（无法接受字面 `a#b`），且 `%23` 解码为 `a#b` 会把两个不同字面路径映射成同一 filepath（往返不等）。结果二值（零转义两夹具均原样往返 / 转义方案拒绝或折叠其中一条）。
- **expected_sacrifice**: SC-003 Source ↓ 因 `%`/`#` 均字面承载，旧 `%25`/`%23` 编码语义与 `escape_*` token 从事实/owner/守卫移除，既有 135 守卫与任何依赖单次解码的消费者必须改写为字面比较。
- **revision_trigger**: 若真实路径用例中出现必须携带 `%XX` 与 `#` 且有区分大小写/Unicode 规范化需求的场景，或零转义导致 selector 拒绝规则无法判定（出现被接受的含 `#`/`[` 的 hash 位置输入）→ 重开评估恢复最小转义并同步 C-05/C-06 与守卫。

### T-002 — 彻底移除锚点与 content_identity 维度，而非保留辅助校验

- **decision**: 定位对象严格是提交树常规文件 blob；`anchor`/`selector`/`content_identity` 从语法、结构化模型、action 参数、事实键（`anchor_kinds`）与结果类别（`anchor-unresolvable`/`content-mismatch`）彻底移除；selector 形态输入一律 `invalid-locator`（exit 1），结构化携带这些键属未知键 exit 2（C-06、C-10、C-37、C-38）。
- **antithesis**: 保留 `content_identity` 作为可选辅助校验（解析后比对 blob 对象 ID 是否仍等于调用者记录）并保留锚点既有实现以兼容 135 消费者；当需要「既定位文件又验证内容未变」或需要保留 135 的行/标题/符号解析调用方时它更优——一次改动更小。
- **binding_constraints**:
  - pole_a: requirements Clarifications 第 3/4 条与 FR-005/FR-010/FR-013/FR-022 明确移除 content_identity 与锚点维度，结果类别精简为 9 值；委托原话要求「不应该包含 `[#<selector>]` 这种额外的定位符」且目的是定位文件而非内容。
  - pole_b: 保留辅助可选维度可避免删除既有代码/测试与调用方能力，且内容标识可被视作「不进入坐标文本」的独立检查选项。
- **discriminating_evidence**: 对结构化输入 `{"filepath":"src/app.py","hash":"<full40>","content_identity":"<full40>"}` 运行 `format`/`resolve`：移除方案按未知键退出 2 且不输出结果；保留方案需定义该键的语法、结果类别（`content-mismatch`）与往返位置。再对文本 `file://src/app.py@<full40>#line=3` 运行 `parse`：移除方案判 `invalid-locator`；保留方案会接受为锚点。结果二值（移除方案统一拒绝 / 保留方案接受或需要额外例外表）。
- **expected_sacrifice**: SC-002 Source ↓ 内容级校验与文件内部定位能力从本引擎移除；需要行/标题/符号定位的调用方必须改用相邻 `path:line` / `path#Heading` pinning 等机制，且既有 135 锚点/内容标识夹具与类别断言全部改写。
- **revision_trigger**: 若 ≥1 个独立消费方需要「文件坐标 + 内容未变」的原子校验且相邻机制无法覆盖，或出现必须按文件内位置定位的合法用例 → 重开评估恢复为独立附加字段（不进入坐标语法）并同步 FR/SC/契约与结果类别。

### T-003 — 旧格式与 selector 输入硬拒绝（`invalid-locator`），而非静默兼容

- **decision**: 旧形态 `<40hex>:<path>`（含 `#line=3` 等）与任何缺 `file://` 前缀、selector 形态（`#…` 在 `<hash>` 位置/坐标尾部或 `[#<selector>]` 作为定位符组成部分）在 `parse`/`resolve`/`check` 一律判 `invalid-locator`（exit 1）；无兼容分支、自动转换或降级（C-01、C-05、C-06、C-48）。
- **antithesis**: 提供静默兼容/自动转换层（识别 `<commit>:<path>` 与 `#selector` 并在内部折叠为新形态），当存在大量历史持久坐标或外部脚本仍写旧格式时它更优——升级不需迁移调用方。
- **binding_constraints**:
  - pole_a: requirements Clarifications 第 5 条与 FR-008 明确硬拒绝旧格式（理由：135 于 2026-12-22 刚合入、无历史持久坐标需兼容；明确拒绝避免两套格式并存造成混淆，是「不易混淆、易用」的关键）；正反守卫与变异演练必须证明能抓回旧格式/selector 回归。
  - pole_b: 兼容层可让既有 135 坐标文本继续解析，减少一次性迁移成本，但需同时定义两种语法、错误优先级与隐藏歧义（如 `:` 与 `@`、`#` 在两侧）。
- **discriminating_evidence**: 用旧格式 `8824d1e9b03bd93e093583b029611e58a992ce77:src/app.py` 与 selector 输入 `file://src/app.py@<full40>#line=3` 对照运行：硬拒方案两者均 exit 1 `invalid-locator` 且不产生 `resolved`；兼容方案会接受并产生 `resolved`（或需在结果中附带转换来源）。再检索**持久坐标存储面**（运行时记录/配置/状态存储中由本机制写入的坐标，排除 135 历史规格树与测试夹具中的示例字符串）：持久旧格式坐标数据为 0（135 刚合入、无持久坐标存储）。结果二值（两输入均拒绝 / 任一被接受）。
- **expected_sacrifice**: SC-005 Source ↓ 任何仍写旧 `<40hex>:<path>` 或带 `#selector` 的既有示例/脚本不再被引擎接受，必须迁移到 `file://<filepath>@<hash>`；且无法通过静默升级兼容旧调用方。
- **revision_trigger**: 若实测发现 ≥1 处必须保留的持久化旧格式坐标（历史记录/第三方产物）且无法批量迁移，或用户显式要求兼容窗口 → 重开评估提供显式迁移命令/受限期兼容模式并同步 C-01/C-06/C-48 与守卫。

### T-004 — 在最后一个 `@` 切分，而非首个 `@` 或转义分隔符

- **decision**: 精确匹配前缀 `file://` 后，余串 MUST 在**最后一个 `@`（从右往左）** 切分为 `<filepath>`（左）与 `<hash>`（右）；两侧非空；filepath 可含字面 `@`；缺失 `@` 或任一侧为空 → `invalid-locator`（C-02）。
- **antithesis**: 按**首个 `@`** 切分，或沿用转义分隔符（如 `%40` 或 `<path>@@<hash>`）；当希望从左向右简单扫描且路径通常不含 `@` 时它更优——解析器更简单。
- **binding_constraints**:
  - pole_a: requirements Clarifications 第 1 条与 FR-006/SC-003 明确按最后一个 `@` 切分，使含 `@` 的路径（如 `user@host/file.py`）无歧义并满足往返 `parse(format(x)) == x`；`format` 不做转义（T-001 零转义）。
  - pole_b: 首个 `@` 切分让左侧 filepath 扫描最短，在零转义下若路径含 `@` 需要额外转义规则（与 T-001 冲突）；转义分隔符则新增编码层。
- **discriminating_evidence**: 对 `file://user@host/file.py@8824d1e9b03bd93e093583b029611e58a992ce77` 分别实现切分并复算 `parse(format(x)) == x`：末位 `@` 方案得 filepath `user@host/file.py`、hash 完整 40 位，`format(parse(s))` 还原同一规范文本；首个 `@` 方案得 filepath `user`、hash `host/file.py@8824...`，规范化往返不等（`format(parse(s)) != s`，或 hash 被判非法）。对 `file://a@b@c`：末位方案 filepath `a@b`、hash `c`（两侧合法 token 时往返一致），首个方案 filepath `a`、hash `b@c` 往返不等。结果二值（末位方案原样往返 / 首个方案往返不等或拒绝）。
- **expected_sacrifice**: SC-003 Source ↓ 切分实现必须从右往左扫描；文本形式 hash 侧无法表达含 `@` 的 token（末位 `@` 切分将其并入 filepath；结构化 `hash` 含 `@` 仍按 C-05 判定），且 hash 禁用 `{`/`}`（reflog 花括号：文本 `file://src/app.py@HEAD@{1}` 切分后 hash `{1}` 与结构化 `HEAD@{1}` 对称判 `invalid-locator`），`file://` 后无主机语义意味着 `user@host/...` 会被当作仓库根相对路径（而非 host）。
- **revision_trigger**: 若真实仓库路径大量以 `@` 结尾导致末位切分无法解析，或需要支持含 `@` 的可变 ref 名 → 重开评估切分规则或引入显式转义/结构化优先并同步 C-02/C-03。

### T-005 — 引擎以启动读取的声明事实值域为运行时发射词汇，并分三层执行 CLI 用法校验、schema/键集/类型与协议标量常量校验，而非在代码中硬编码第二份运行时成员表

- **decision**: 引擎对声明事实的启动校验分为三层，每次动作前（`-h`/`--help`/`--version` 除外）执行：(A1) CLI 用法/选项矩阵层（协议接口契约；fact 加载前按 C-17/C-18/C-19/C-28 校验）——`--action {parse,format,resolve,check}` 合法选项域与选项组合矩阵；合法选项域是协议接口固定常量（与层 A2 协议标量常量同性质），引擎 MAY 且 MUST 以硬编码合法选项域完成读取任何输入/事实前的 usage 校验（`invalid choice for --action: <value>`），`_validate_matrix` 的选项域元组属此层，不是「第二份成员词表」；`--action bogus` + 损坏 fact 时先报 usage 错误（exit 2）。(A2) schema/键集/类型与协议标量常量校验——经 `scripts/python/declaration_reader.py` 从引擎所属仓库读取 fact `path-time-positioning` 后校验：顶层键集 `{fact, kind, statement, consumers, former_carriers}`、`statement` 精确 6 键（`actions`/`time_input_categories`/`result_categories`/`workspace_observations`/`canonical_form_tokens`/`exit_codes`）、各成员集的类型与结构、`canonical_form_tokens` 恰 2 键且值为 `scheme_prefix: "file://"` 与 `filepath_hash_separator: "@"`、`exit_codes` 恰 3 键且值为 `ok: 0`/`locator-failure: 1`/`input-error: 2`（这些协议标量常量由 C-01/C-02/C-25/C-27 固定，校验它们允许且必须，不构成第二份闭集成员副本）。(B) 运行时发射/分类词表层——四个封闭成员词表 `actions`/`time_input_categories`/`result_categories`/`workspace_observations` 作为运行时输出/分类/动作派发词汇，其成员 MUST 仅来自该次读取结果（单一真源）并作为唯一发射词汇，引擎代码 MUST NOT 硬编码与事实并行的运行时发射/分类成员表、MUST NOT 对这些成员做集合/键集合相等断言 against 硬编码期望值；「无第二份硬编码值域副本」专指本层 B。事实缺失、损坏或结构/键集不合（含必填键缺失、类型错误、`statement` 键集滞留 `anchor_kinds`、协议标量常量值不符）exit 2 且不输出结果，MUST NOT 静默默认（C-30、C-38）。
- **antithesis**: 在引擎代码中硬编码四个封闭成员词表的运行时发射/分类并行副本（`actions` 4、`time_input_categories` 3、`result_categories` 9、`workspace_observations` 4）并在启动时与事实做集合/键集合相等断言；当需要在事实被篡改加入未实现成员时独立检测失配，它更优——可发现事实声明了代码未实现的成员。注意：层 A1 的 CLI 合法选项域（`--action {parse,format,resolve,check}`）与层 A2 的 `canonical_form_tokens`（`"file://"`/`"@"`）、`exit_codes`（0/1/2）精确值校验及顶层/statement 键集、类型/结构校验属协议接口契约层，允许且必须保留，不是本反题所拒的第二份成员词表。
- **binding_constraints**:
  - pole_a: requirements FR-013 与 SC-004 要求：层 A1 的 CLI 合法选项域在 fact 加载前校验（C-17/C-18/C-28 固定顺序）；层 A2 以协议标量常量（`file://`/`@`、0/1/2）与 schema/键集为校验对象；层 B 以读取所得值域作为运行时唯一发射词汇且不硬编码第二份运行时成员表；事实缺失/损坏/结构键集失配必须退出 2 且不得静默默认；「无第二份硬编码值域副本」专指层 B。
  - pole_b: 代码内硬编码四成员词表的运行时并行副本在事实被篡改加入未实现成员时可独立检测失配，但会形成与事实并行的第二份运行时成员词表，违反 One Source of Truth 与 FR-013 的层 B 禁令（指向四成员运行时词表），且需要两处同步编辑，正是本决策拒绝的方案；层 A1 选项域元组与层 A2 标量常量校验不是该副本。
- **discriminating_evidence**: 在临时副本对 fact 做结构/键集或协议标量损坏（删除 `statement` 必填键、`statement` 残留 `anchor_kinds`、或 `canonical_form_tokens`/`exit_codes` 协议标量常量改值）并运行引擎，须 exit 2 且 stdout 为空（层 A2 校验在位）；以 `--action bogus` + 损坏 fact 运行，须先报 usage 诊断 `invalid choice for --action: bogus`（层 A1 先于 fact 加载，C-28）；再检视引擎源码：(i) 层 B 是否对四个成员词表持有与事实并行的硬编码运行时发射/分类成员表或执行集合/键集合相等断言 against 硬编码期望值（`_validate_matrix` 的 CLI 选项域元组属层 A1，不计入）；(ii) 是否具备层 A2 的 schema/键集/类型 + 协议标量常量校验；(iii) 层 A1 是否在 fact 加载前以固定选项域校验 `--action`。结果二值（A1 选项域校验在位、A2 校验在位、层 B 无第二份硬编码运行时成员表 / 缺失任一层或存在层 B 第二份成员表）。
- **expected_sacrifice**: SC-004 Source ↓ 引擎不保留层 B 的四成员运行时硬编码副本，事实被篡改加入未实现成员时不靠第二份成员表检测；超集成员（额外/未实现）不被发射、不退出 2（逃逸由 revision_trigger 监测），子集缺失所需发射标签时由结构/键集校验与引擎控制流 fail-closed（退出 2、不静默接受）；层 A1 CLI 合法选项域与层 A2 协议标量常量（`file://`/`@`、0/1/2）仍由精确校验，不受此代价影响。
- **revision_trigger**: 若层 B 四成员运行时词表被篡改加入未实现成员并造成逃逸（≥1 次失配逃逸），或结构/键集校验不足以 fail-closed，或封闭值域需要独立于事实的编译期断言 → 重开评估改为在守卫/测试中从事实派生期望集合或引入构建期校验，不回到引擎内层 B 第二份硬编码成员表。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/137-file-spacetime-coordinate/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (M-01…M-16 / R-01…R-12; Q-01/Q-02 rulings)
├── data-model.md        # Phase 1 output (E-01…E-10 / I-01…I-13 / V-01…V-20)
├── quickstart.md        # Phase 1 output (S-1…S-9; per-example premises & route (b))
├── contracts/           # Phase 1 output (coordinate-grammar / engine-interface / declaration-and-wiring; C-01…C-52)
├── feature-ref.md       # Phase 1 output (binding, delivery roots, mirrors, FR/SC maps, overlap adjudication)
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
├── verification.md      # Implementation output (/speckit.implement command - NOT created by /speckit.plan)
├── checklists/          # requirements checklist (created by requirements stage)
└── test-evidence/       # stage evidence: requirements/clarify/plan records & gates
```

### Source Code (repository root)

```text
shared/definitions/path-time-positioning-definitions.md   # unique semantic owner (in-place evolution)
shared/declarations/facts/path-time-positioning.yaml      # unique declaration fact (in-place evolution)
shared/definitions/framework-map.md                       # three registration rows updated
scripts/python/path-time-positioning.py                   # single read-only deterministic engine (in-place evolution)
.specify/shared/definitions/path-time-positioning-definitions.md  # owner mirror (generated by sync-mirrors)
.specify/shared/declarations/facts/path-time-positioning.yaml     # fact mirror (generated)
.specify/shared/definitions/framework-map.md              # framework-map mirror (generated)
.specify/scripts/python/path-time-positioning.py          # engine mirror (generated, strict pair)
.specify/glossary.md                                      # existing proposed entry updated in place (no mirror)
tests/contract/test_path_time_positioning_owner.py        # guard rewritten in place
tests/contract/test_path_time_positioning_grammar.py      # guard rewritten in place
tests/contract/test_path_time_positioning_engine.py       # guard rewritten in place
tests/contract/test_path_time_positioning_declarations.py # guard rewritten in place
tests/contract/test_path_time_positioning_wiring.py       # guard rewritten in place
tests/integration/test_path_time_positioning_init.py      # integration guard rewritten in place
.specify/features/137-file-spacetime-coordinate.md        # lifecycle carrier: Draft -> Planned
.specify/features.md                                      # 137 row status Draft -> Planned; Total Features 130 unchanged
```

**Structure Decision**: 沿用 135 的单套交付面做原地演进（2 个 owner/fact 框架源文件 + 1 个 engine 框架源 + framework-map 三行描述 + glossary 既有词条），镜像经既有 `sync-mirrors.py` 投影；不新建顶层目录、不新增第二引擎/存储/命令/技能。16 个既有接线源（3 shared workflow + 3 command templates + 10 skills）实测纯指针零改动；`shared/declarations/contract.yaml` 保持 122 行不变；`templates/commands/` 与 12 份 per-tool 副本零改动。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies. This declaration MUST NOT be deferred to review or to implementation.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/137-file-spacetime-coordinate/plan.md` | standard-spec-stage | create | 本文件（in-place 填充） |
| `.specify/specs/137-file-spacetime-coordinate/research.md` | standard-spec-stage | create | Phase 0 实测 M-01…M-16 与裁决 R-01…R-12 |
| `.specify/specs/137-file-spacetime-coordinate/data-model.md` | standard-spec-stage | create | 逻辑模型 E-01…E-10 / I-01…I-13 / V-01…V-20 |
| `.specify/specs/137-file-spacetime-coordinate/contracts/coordinate-grammar.contract.md` | standard-spec-stage | create | C-01…C-16 |
| `.specify/specs/137-file-spacetime-coordinate/contracts/engine-interface.contract.md` | standard-spec-stage | create | C-17…C-37 |
| `.specify/specs/137-file-spacetime-coordinate/contracts/declaration-and-wiring.contract.md` | standard-spec-stage | create | C-38…C-52 |
| `.specify/specs/137-file-spacetime-coordinate/quickstart.md` | standard-spec-stage | create | S-1…S-9（逐例前提与 route (b)） |
| `.specify/specs/137-file-spacetime-coordinate/feature-ref.md` | standard-spec-stage | create | 绑定、交付根、镜像、FR/SC 映射、overlap 裁决 |
| `.specify/specs/137-file-spacetime-coordinate/tasks.md` | standard-spec-stage | create | tasks 阶段产出；本阶段不创建，是制品集成员 |
| `.specify/specs/137-file-spacetime-coordinate/verification.md` | standard-spec-stage | create | implement 阶段产出；本阶段不创建，是制品集成员 |
| `shared/definitions/path-time-positioning-definitions.md` | feature-delivery | modify | owner 原地演进（[[STR-001]]） |
| `.specify/shared/definitions/path-time-positioning-definitions.md` | feature-delivery | modify | 镜像（`sync-mirrors.py --write` 生成） |
| `shared/declarations/facts/path-time-positioning.yaml` | feature-delivery | modify | 声明事实 6 键/2 token 键原地演进（[[STR-002]]） |
| `.specify/shared/declarations/facts/path-time-positioning.yaml` | feature-delivery | modify | 镜像（同上） |
| `scripts/python/path-time-positioning.py` | feature-delivery | modify | 只读确定性引擎原地演进（[[STR-003]]） |
| `.specify/scripts/python/path-time-positioning.py` | feature-delivery | modify | 镜像（scripts strict 对，同上） |
| `shared/definitions/framework-map.md` | feature-delivery | modify | owner/fact/engine 三行描述更新 |
| `.specify/shared/definitions/framework-map.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/glossary.md` | feature-delivery | modify | 既有 proposed 词条原地更新为主术语与别名 |
| `tests/contract/test_path_time_positioning_owner.py` | pinned-test | modify | 守卫重编：术语/11 章/14 行边界表/14 面采用表/变异 |
| `tests/contract/test_path_time_positioning_grammar.py` | pinned-test | modify | 守卫重编：`file://<filepath>@<hash>`/last-`@`/零转义/selector 与旧格式拒绝 |
| `tests/contract/test_path_time_positioning_engine.py` | pinned-test | modify | 守卫重编：CLI/输出/错误/9 类结果/退出码/只读/仓库/工作区观察 |
| `tests/contract/test_path_time_positioning_declarations.py` | pinned-test | modify | 守卫重编：fact 6 键/2 token 键/contract 122 行/reader/篡改 |
| `tests/contract/test_path_time_positioning_wiring.py` | pinned-test | modify | 守卫重编：16 源纯指针/framework-map/glossary/镜像/中性 |
| `tests/integration/test_path_time_positioning_init.py` | pinned-test | modify | 守卫重编：fresh-init 分发与新 locator |
| `.specify/features/137-file-spacetime-coordinate.md` | lifecycle-target | modify | 详情：`Draft → Planned` + plan 记录 |
| `.specify/features.md` | lifecycle-target | modify | 137 行 `Draft → Planned` + Last Updated（Total Features 130 不变） |

- **Lifecycle target**: present — `.specify/features/137-file-spacetime-coordinate.md` 详情与 `.specify/features.md` 索引 137 行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。

**Omitted standard members**: none.

### Mirror Obligations *(mandatory when any changed file has mirrors or generated copies)*

**Baseline measured before the edit**（2026-12-23，`research.md` M-02）：`python3 scripts/python/sync-mirrors.py --check` → rc 0（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 146 / shared 152 files byte-identical + 6 projection ok）；`python3 scripts/python/regen-command-copies.py --check` → rc 0。判据为**本 spec 触及的镜像对无 NEW drift**；不写预写的绝对通过断言。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/definitions/path-time-positioning-definitions.md` | `.specify/shared/definitions/path-time-positioning-definitions.md`（pair `shared → .specify/shared`） | 与编辑前基线（rc 0）比较无 NEW drift；`cmp` 逐字节一致 |
| `shared/declarations/facts/path-time-positioning.yaml` | `.specify/shared/declarations/facts/path-time-positioning.yaml`（同上） | 同上 |
| `shared/definitions/framework-map.md` | `.specify/shared/definitions/framework-map.md`（同上） | 同上 |
| `scripts/python/path-time-positioning.py` | `.specify/scripts/python/path-time-positioning.py`（pair `scripts → .specify/scripts`，strict） | 同上；运行后无 `__pycache__` |
| `.specify/glossary.md`、`tests/`、规格子树、`.specify/features/137-file-spacetime-coordinate.md`、`.specify/features.md`、`test-evidence/` | —（无镜像 / 无分发义务） | 登记为 no-mirror surfaces；`feature-ref.md` § 3 同表 |

`regen-command-copies.py --check` 保持 rc 0（`templates/commands/` 与 12 份 per-tool 副本零改动）。

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here; this section MUST NOT be deferred to review or to implementation.*

**Record shape**: one instance of the fact-impact-sweep record; `contracts/` 与 `data-model.md` 不复写该形状。
**Scope**: `tests/`（`--include='*.py'`）——既有钉住断言的宿主树；所有命令以仓库根为相对基准、可复算，完整 line-level 原始命中有序落于 `test-evidence/fact-impact-sweep.txt`。
**Reading**: hits — `affected: 6` 个既有测试文件（`tests/contract/test_path_time_positioning_owner.py`、`test_path_time_positioning_grammar.py`、`test_path_time_positioning_engine.py`、`test_path_time_positioning_declarations.py`、`test_path_time_positioning_wiring.py`、`tests/integration/test_path_time_positioning_init.py`），其 affected 节点逐条见下（F-1…F-12；其中 F-10/F-11 为 repair-r2 补入的旧结构化键名与冒号形态 f-string/变量夹具搜索组，F-12 为 repair-r3 补入的旧错误消息模板搜索组，命中均落在同一 6 文件并逐节点列出；F-12 raw 56 行，未被 F-1…F-11 命中者 37 行 = grammar 22 / engine 15，唯一此前未列 affected 节点 `test_pin_audit_compatibility_unchanged` 已纳入重钉裁决）；其余命中按各组标注 `coincidental` 或零命中。旧协议行并集读数（F-10/F-11 合并去重）：engine 215 行、grammar 109 行、init 2 行（见 `test-evidence/fact-impact-sweep.txt`）。3 个声明消费者守卫（`test_declaration_facts.py`、`test_structure_review_declarations.py`、`test_skill_delegation_surfaces_contract.py`）实测仅钉登记键/contract 行数、不钉 `statement` 成员，因 fact 键与 122 行不变而无需修改（与 brief 预判不同，按实测披露）。

### F-1 — token: 移除的事实键与旧锚点/转义 token 名 `anchor_kinds|anchor-unresolvable|content-mismatch|content_identity|temporal_path_separator|anchor_lead|anchor_kind_value_separator|escape_lead|escape_percent|escape_hash`

- **pattern**: `'anchor_kinds|anchor-unresolvable|content-mismatch|content_identity|temporal_path_separator|anchor_lead|anchor_kind_value_separator|escape_lead|escape_percent|escape_hash'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE "anchor_kinds|anchor-unresolvable|content-mismatch|content_identity|temporal_path_separator|anchor_lead|anchor_kind_value_separator|escape_lead|escape_percent|escape_hash" tests/ --include='*.py'`
- **hits**（65 行；完整行列表见 `test-evidence/fact-impact-sweep.txt` § F-1）:
  - affected `tests/contract/test_path_time_positioning_declarations.py`（9 行；lines 47,59,64-69,133）— current: `STATEMENT_KEYS` 含 `"anchor_kinds"`、`ANCHOR_KINDS = ["line","heading","symbol"]`、`RESULT_CATEGORIES` 含 `anchor-unresolvable`/`content-mismatch`、`CANONICAL_FORM_TOKENS` 含 6 旧键 — expected re-pin: `STATEMENT_KEYS` 6 键（删 `anchor_kinds`）、`ANCHOR_KINDS` 删除、`RESULT_CATEGORIES` 9 值、`CANONICAL_FORM_TOKENS` 2 键（`scheme_prefix`/`filepath_hash_separator`）。
  - affected `tests/contract/test_path_time_positioning_engine.py`（31 行；constants lines 55-63 + nodes `test_error_message_templates`、`test_closed_result_label_emission_eleven_categories`、`test_exit_codes_and_priority`、`test_batch_ordering_duplicates_and_empty_input`、`test_structured_input_validation_and_error_partition`、`test_declaration_fact_startup_validation`、`test_fail_closed_error_handling`、`test_engine_guard_red_fixture_on_failure_categories`、`test_oversized_line_anchor_is_anchor_unresolvable`）— current: 11 类别常量、anchor/content-identity 错误模板与夹具 — expected re-pin: 9 类别；删除 anchor/content-mismatch 模板断言并改写为 selector/结构化未知键拒绝；`test_closed_result_label_emission_eleven_categories` 重命名为九类别；anchor 专测节点改写为新协议拒绝/文件级语义。
  - affected `tests/contract/test_path_time_positioning_grammar.py`（22 行；`test_anchor_syntax_invalid_locator_cases`、`test_parse_format_roundtrip_and_format_rejections`、`test_content_identity_text_absence_and_structured_cases`、`test_line_anchor_resolution_semantics`、`test_heading_anchor_matches_pin_audit`、`test_symbol_anchor_and_binary_non_utf8`）— current: 锚点/内容标识语法与语义夹具 — expected re-pin: selector 形态 `invalid-locator`、结构化 `content_identity` 未知键 exit 2、锚点专测改写为文件级解析/二进制不解码；pin-audit 兼容断言仅保留 owner 字节哈希与 `_resolve_locator("doc.md#Heading")` 行为（`doc.md#Heading` 无时间组件仍被本引擎拒绝）；同节点内引擎 `parse("doc.md#Heading")` 旧消息断言按 C-01/C-25 重钉为 `missing scheme prefix 'file://'`（见 F-12）。
  - affected `tests/contract/test_path_time_positioning_owner.py`（1 行 line 82）— current: `RESULT_CATEGORIES` 11 值 — expected re-pin: 9 值。
  - affected `tests/contract/test_path_time_positioning_wiring.py`（1 行 line 182）— current: `CLOSED_MARKERS` 含旧字面量集合 — expected re-pin: 新闭集字面量（`file://`、`@`、`filepath_hash_separator` 等，按新守卫）。
  - coincidental `tests/contract/test_harness_triple_structure.py:236` — reason: 无关 fixture id `negative-exclusion-anchor-unresolvable` 的子串命中；非本特性结果标签域，无断言变化。

### F-2 — token: 旧文法/锚点/转义字面量 `#line=|#heading=|#symbol=|%25|%23|<commit-id>|<commit>:`

- **pattern**: `'#line=|#heading=|#symbol=|%25|%23|<commit-id>|<commit>:'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE "#line=|#heading=|#symbol=|%25|%23|<commit-id>|<commit>:" tests/ --include='*.py'`
- **hits**（81 行 literal pattern；完整行列表见 `test-evidence/fact-impact-sweep.txt` § F-2；另有 f-string/变量冒号形态见 F-11，并集去重后 engine 215 / grammar 109 行）:
  - affected `tests/contract/test_path_time_positioning_declarations.py`（2 行 lines 68-69）— current: `CANONICAL_FORM_TOKENS` 旧 `":"`/`"#"`/`"%25"`/`"%23"` 值 — expected re-pin: `scheme_prefix:"file://"` / `filepath_hash_separator:"@"`；另 F-11 line 312 旧 `--locator FULL40:src/app.py` 见 F-11。
  - affected `tests/contract/test_path_time_positioning_engine.py`（21 行 literal；F-10 71 行 + F-11 144 行，并集 215 行；F-2 节点 `test_json_and_text_output_schemas`、`test_error_message_templates`、`test_closed_result_label_emission_eleven_categories`、`test_exit_codes_and_priority`、`test_batch_ordering_duplicates_and_empty_input`、`test_double_run_determinism_and_environment_independence`、`test_engine_guard_red_fixture_on_failure_categories`、`test_oversized_line_anchor_is_anchor_unresolvable`、`test_surrogate_and_control_anchor_inputs_rejected_cleanly`；F-10/F-11 补入节点见 F-10/F-11 及下方等价裁决）— current: 旧 `<commit>:<path>#anchor` 与 `f"{token}:src/app.py"`、`{temporal,path}` 夹具/输出/退出码断言 — expected re-pin: `file://<filepath>@<hash>` 新夹具与 `{filepath,hash}` 结构化值；旧格式与 selector 断言改为 `invalid-locator` exit 1；`test_surrogate_and_control_anchor_inputs_rejected_cleanly` 改写为控制字符/selector 拒绝的新协议等价测试（不删除）。
  - affected `tests/contract/test_path_time_positioning_grammar.py`（53 行 literal；F-10 73 行 + F-11 36 行，并集 109 行；F-2 节点 `module line 5` + `test_canonical_form_and_segmentation`、`test_closed_escaping_and_literal_characters`、`test_anchor_syntax_invalid_locator_cases`、`test_parse_format_roundtrip_and_format_rejections`、`test_line_anchor_resolution_semantics`、`test_heading_anchor_matches_pin_audit`、`test_symbol_anchor_and_binary_non_utf8`、`test_grammar_guard_red_fixture_on_illegal_inputs`；F-10/F-11 补入 `test_path_safety_rejections`、`test_time_variant_classification_and_rejected_expressions`）— current: `_parse(f"{FULL40}:src/app.py")` 等旧分隔/转义/锚点夹具 — expected re-pin: `_parse(f"file://src/app.py@{FULL40}")`、last-`@`、零转义字面往返、selector/旧格式拒绝、`format` 新限制；pin-audit owner 字节哈希与 `_resolve_locator("doc.md#Heading")` 行为保留，`parse("doc.md#Heading")` 消息按 C-01/C-25 重钉为 `missing scheme prefix 'file://'`（见 F-12）。
  - affected `tests/contract/test_path_time_positioning_owner.py`（3 行：lines 348,351 helper + line 434 `test_owner_chapter_structure_and_fact_groups`）— current: `%25`/`%23`/`first colon split` 断言 — expected re-pin: 新第 5 章断言（`file://`、last `@`、零转义、已移除维度）。
  - affected `tests/contract/test_path_time_positioning_wiring.py`（2 行 lines 183-184）— current: `CLOSED_MARKERS` 旧字面量 — expected re-pin: 新闭集字面量集合。
  - affected `tests/integration/test_path_time_positioning_init.py`（F-2 literal 0 行；F-11 line 151 `--locator f"{FULL40}:src/app.py"` + F-10 line 157 `payload["path"]`，见 F-10/F-11）— expected re-pin: `file://src/app.py@<full40>` 与 `payload["filepath"]`。
  - （`test_path_time_positioning_declarations.py` 的两行已在上方；无其他 affected 文件。）

### F-3 — token/wording: 旧首选术语 `Path-Time Positioning|文件路径的时空定位|时空定位`

- **pattern**: `'Path-Time Positioning|文件路径的时空定位|时空定位'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE "Path-Time Positioning|文件路径的时空定位|时空定位" tests/ --include='*.py'`
- **hits**（11 行；完整行列表见 `test-evidence/fact-impact-sweep.txt` § F-3）:
  - affected `tests/contract/test_path_time_positioning_owner.py`（lines 1,46,515,526）— current: `CANONICAL_TERM = "Path-Time Positioning（文件路径的时空定位）"`、docstring、instructions 断言与 mutation replace — expected re-pin: `CANONICAL_TERM = "文件时空坐标(File Space-Time Coordinate)"`（[[STR-007]]），别名与旧名仅历史来源；mutation 用新术语替换。
  - affected `tests/contract/test_path_time_positioning_wiring.py:678` — current: `assert "Path-Time Positioning（文件路径的时空定位）" in owner` — expected re-pin: `assert "文件时空坐标(File Space-Time Coordinate)" in owner` 并保留 client-neutral/别名断言。
  - coincidental `tests/contract/test_path_time_positioning_wiring.py:355,365` — reason: 断言 `templates/commands/implement.md` 既有指针 bullet 以 `- **Path-Time Positioning (consumer side)**:` 开头；16 接线源实测纯指针零改动（C-47），该断言保持通过。
  - coincidental `tests/contract/test_path_time_positioning_wiring.py:705` — reason: `# Path-Time Positioning not in instructions`；instructions 零改动（C-51），断言保持。
  - coincidental `tests/contract/test_stage_class_wiring.py:191` — reason: 注释提到 implement.md 的指针 bullet；implement.md 未改，strip-card 基线哈希不变。
  - affected `tests/integration/test_path_time_positioning_init.py`（lines 1,105）— current: `assert "Path-Time Positioning（文件路径的时空定位）" in owner` — expected re-pin: `assert "文件时空坐标(File Space-Time Coordinate)" in owner`。

### F-4 — token/count: 结果类别常量与断言 `result_categories|RESULT_CATEGORIES`

- **pattern**: `'result_categories|RESULT_CATEGORIES'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE "result_categories|RESULT_CATEGORIES" tests/ --include='*.py'`
- **hits**（18 行；完整行列表见 `test-evidence/fact-impact-sweep.txt` § F-4）:
  - affected `tests/contract/test_path_time_positioning_declarations.py`（6 行：constants lines 49,57-61,135 + `test_registration_line_append_only_and_reader_reads:252` + `test_fact_tamper_and_drift_counterexamples:261,268`）— current: 11 值列表与断言 — expected re-pin: 9 值（移除 `anchor-unresolvable`/`content-mismatch`），tamper 夹具改删 `not-a-file` 或新增未声明成员。
  - affected `tests/contract/test_path_time_positioning_engine.py`（7 行：line 48, `test_closed_result_label_emission_eleven_categories:707-708`, `test_declaration_fact_startup_validation:1096`, `test_engine_guard_red_fixture_on_failure_categories:1839-1841`, `test_surrogate_and_control_anchor_inputs_rejected_cleanly:2044`）— current: 11 值常量与类别断言 — expected re-pin: 9 值常量；对应节点重命名为九类别与重钉断言。
  - affected `tests/contract/test_path_time_positioning_owner.py`（2 行 lines 80,345）— current: `RESULT_CATEGORIES` 11 值 — expected re-pin: 9 值。
  - affected `tests/integration/test_path_time_positioning_init.py`（3 行 lines 110,144,145 — `len(body["statement"]["result_categories"]) == 11`）— expected re-pin: `== 9` 并更新 docstring/断言。

### F-5 — count/token: `contract.yaml` 登记与行数钉值 `contract\.yaml|CONTRACT_BASELINE_LINES|POST_135_FACT_KEYS|POST_134_FACT_KEYS`

- **pattern**: `'contract\.yaml|CONTRACT_BASELINE_LINES|POST_135_FACT_KEYS|POST_134_FACT_KEYS'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE "contract\.yaml|CONTRACT_BASELINE_LINES|POST_135_FACT_KEYS|POST_134_FACT_KEYS" tests/ --include='*.py'`
- **hits**（47 行，15 个文件；完整行列表见 `test-evidence/fact-impact-sweep.txt` § F-5）:
  - coincidental `tests/contract/test_path_time_positioning_declarations.py`（11 行；`CONTRACT_BASELINE_LINES = 121`、`CONTRACT_BASELINE_SHA256`、`test_contract_yaml_exact_keys_and_mirror_parity`）— reason: `contract.yaml` 保持 122 行、基线 121+SHA-256 不变（C-39）；断言保持。
  - coincidental `tests/contract/test_declaration_facts.py`（8 行；`POST_135_FACT_KEYS = {"path-time-positioning"}`、`test_registration_is_additive…`）— reason: fact 键不变，登记键集不变（C-50）。
  - coincidental `tests/contract/test_structure_review_declarations.py`（4 行；`test_contract_yaml_registration_line_is_appended_and_existing_keys_are_untouched`）— reason: 末行/`allowed_post_baseline` 不变（C-39、C-50）。
  - coincidental `tests/contract/test_skill_delegation_surfaces_contract.py`（2 行；`len(lines) == 122` 与末行）— reason: 行数 122 与末行不变（C-39、C-50）。
  - coincidental `tests/contract/test_concurrency_declarations.py`（6 行）、`test_context_management_declarations.py`（2 行）、`test_harness_triple_structure.py`（4 行）、`test_parallel_lines.py`（2 行）、`test_pin_audit_declarations.py`（2 行）、`test_pin_audit_wiring.py`（1 行）、`test_structure_review_owner.py`（1 行）、`tests/fixtures/context_management_support.py`（1 行）、`test_concurrency_check_engine.py`（1 行）、`test_path_time_positioning_wiring.py`（1 行 line 96 MIRROR_PAIRS 含 contract.yaml）、`tests/integration/test_path_time_positioning_init.py`（1 行 line 25 `CONTRACT_REL` 常量）— reason: 仅读取/引用 contract.yaml 或无关事实登记，contract 行数/键集不变、无断言需变。

### F-6 — token: 事实 statement 键名 `workspace_observations|time_input_categories|canonical_form_tokens|exit_codes`

- **pattern**: `'workspace_observations|time_input_categories|canonical_form_tokens|exit_codes'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE "workspace_observations|time_input_categories|canonical_form_tokens|exit_codes" tests/ --include='*.py'`
- **hits**（38 行；完整行列表见 `test-evidence/fact-impact-sweep.txt` § F-6）:
  - affected `tests/contract/test_path_time_positioning_declarations.py`（13 行；lines 48,50-52,134,136,142-143,145,149-153）— current: `STATEMENT_KEYS` 7 键与旧 token 键/值断言 — expected re-pin: 6 键（去 `anchor_kinds`）+ 2 键 `canonical_form_tokens`（`scheme_prefix`/`filepath_hash_separator`）；`time_input_categories`/`workspace_observations`/`exit_codes` 断言保留。
  - coincidental `tests/contract/test_path_time_positioning_engine.py:786`（1 行）— reason: 命中为函数名 `test_exit_codes_and_priority` 的子串，不是 statement 键断言；无断言变化。
  - coincidental（24 行，21 个无关文件）：`test_decision_tension_validator.py`、`test_pin_audit_engine.py`、`test_sdd_loop_driver_gates.py`、`test_harness_triple_structure.py`、`test_declared_branch_check.py`、`test_sdd_loop_driver_wp_gate.py`（3 行）、`test_declaration_facts.py`、`test_channel_probe.py`、`test_line_envelope_contract.py`、`test_non_regression_064.py`、`test_context_management_declarations.py`、`test_checklist_validator.py`、`test_run_determination_passive_wiring.py`、`test_merge_provenance_gate.py`、`test_export_skill_rework.py`、`test_surface_interface_check.py`、`test_interview_utils.py`、`test_docs_utils_obligation.py`、`test_document_utils_office_pack_unpack.py`、`test_admission_check.py`（2 行）、`test_document_utils_pdf_render.py` — reason: 均为 `exit_codes` 函数名子串或无关事实声明，非本 fact 的 statement 键断言；无断言变化。

### F-7 — token: 新 fact token 键与新形态字面量 `filepath_hash_separator|scheme_prefix|file://<filepath>`

- **pattern**: `'filepath_hash_separator|scheme_prefix|file://<filepath>'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE "filepath_hash_separator|scheme_prefix|file://<filepath>" tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-23；新键/新形态尚未存在于测试树，新增守卫后由重编后的 6 守卫覆盖）。

### F-8 — token: 新前缀字面量 `file://`

- **pattern**: `'file://'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE "file://" tests/ --include='*.py'`
- **hits**（5 行；完整行列表见 `test-evidence/fact-impact-sweep.txt` § F-8）:
  - coincidental `tests/contract/test_path_time_positioning_engine.py:1127,1699` — reason: `file:///nonexistent/...` 仅作临时 git 仓库 remote URL 夹具（测试离线 no-fetch 行为），不是文件时空坐标语法；该模块虽整体 affected，但这两行的字面量不是坐标夹具，无需按坐标文法重钉。
  - coincidental `tests/unit/test_document_utils_office_docx.py:357,371,373` — reason: LibreOffice CLI `-env:UserInstallation=file:///tmp/...` URI 参数夹具，与文件时空坐标无关。

### F-9 — token/count: owner 章节标题、旧定义措辞与边界表行数 `Content Anchors|Canonical Form, Variants|content identity optional independent|len\(rows\) == 13|adjacent_concept_boundary_table_13_rows|C-25 — content identity`

- **pattern**: `'Content Anchors|Canonical Form, Variants|content identity optional independent|len\(rows\) == 13|adjacent_concept_boundary_table_13_rows|C-25 — content identity'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE "Content Anchors|Canonical Form, Variants|content identity optional independent|len\(rows\) == 13|adjacent_concept_boundary_table_13_rows|C-25 — content identity" tests/ --include='*.py'`
- **hits**（7 行；完整行列表见 `test-evidence/fact-impact-sweep.txt` § F-9）:
  - affected `tests/contract/test_path_time_positioning_owner.py:37` — current: `"## Canonical Form, Variants and Escaping(规范形态、可接受变体与转义)",` — expected re-pin: `"## Canonical Form, Segmentation and Escaping(规范形态、切分与转义)",`。
  - affected `tests/contract/test_path_time_positioning_owner.py:38` — current: `"## Content Anchors and Content Identity(内容锚点与内容标识)",` — expected re-pin: `"## File-Level Scope and Removed Dimensions(文件级范围与已移除维度)",`。
  - affected `tests/contract/test_path_time_positioning_owner.py:196` — current: `("content identity optional independent", ["content identity", "内容标识"]),`（Definition 章）— expected re-pin: 改为「文件级定位/无内容标识维度」断言（不再要求 optional/independent 语义）。
  - affected `tests/contract/test_path_time_positioning_owner.py:213` — current: `assert len(rows) == 13, (` — expected re-pin: `assert len(rows) == 14, (`（相邻概念边界表按 requirements FR-016 的 14 行类）。
  - affected `tests/contract/test_path_time_positioning_owner.py:412` — current: `def test_adjacent_concept_boundary_table_13_rows():` — expected re-pin: 重命名为 `test_adjacent_concept_boundary_table_14_rows` 并保持 `_check_boundary_table` 调用。
  - affected `tests/contract/test_path_time_positioning_owner.py:445` — current: `], "Content Anchors chapter")` — expected re-pin: 新第 5 章标签（`"File-Level Scope and Removed Dimensions"`）与条目断言。
  - affected `tests/contract/test_path_time_positioning_grammar.py:595` — current: `# C-25 — content identity (parsed text absence + structured cases)` — expected re-pin: 注释/节点改为 selector/旧格式拒绝与结构化未知键分区（旧测试节点按 F-1 不删除而改写）。

### F-10 — token: 旧结构化输入/输出键名 `temporal|temporal_input|anchor|path`（repair-r2 补入）

- **pattern**: `'["\'](temporal|temporal_input|anchor)["\']|\[["\']path["\']\]\s*==|["\']path["\']\s*:\s*["\'][^"\']*(/|\.py|\.md|\.txt|\.bin)'`
- **scope**: 6 个 pinned-test 模块（`tests/contract/test_path_time_positioning_{owner,grammar,engine,declarations,wiring}.py`、`tests/integration/test_path_time_positioning_init.py`）；同一 pattern 全 `tests/ --include='*.py'` 扫描为 309 行，非 6 模块的 163 行均为无关模块的 JSON `"path"`/`"anchor"` 键（如 pin-audit/gitignore 数据夹具），不属本特性结构化 schema，详见 `test-evidence/fact-impact-sweep.txt` § F-10 注记。
- **command**: `grep -rnE '["'"'"'](temporal|temporal_input|anchor)["'"'"']|\[["'"'"']path["'"'"']\]\s*==|["'"'"']path["'"'"']\s*:\s*["'"'"'][^"'"'"']*(/|\.py|\.md|\.txt|\.bin)' tests/contract/test_path_time_positioning_owner.py tests/contract/test_path_time_positioning_grammar.py tests/contract/test_path_time_positioning_engine.py tests/contract/test_path_time_positioning_declarations.py tests/contract/test_path_time_positioning_wiring.py tests/integration/test_path_time_positioning_init.py`
- **hits**（146 行；完整行列表见 `test-evidence/fact-impact-sweep.txt` § F-10）:
  - affected `tests/contract/test_path_time_positioning_engine.py`（71 行；nodes `test_structured_input_validation_and_error_partition` 23、`test_json_and_text_output_schemas` 14、`test_error_message_templates` 7、`test_surrogate_and_control_anchor_inputs_rejected_cleanly` 6、`test_oversized_line_anchor_is_anchor_unresolvable` 4、`test_closed_result_label_emission_eleven_categories` 3、`test_exit_codes_and_priority` 3、`test_declaration_fact_startup_validation` 2、`test_rename_case_unicode_unsafe_path_and_not_a_file` 2、`test_single_entry_four_actions` 1、`test_cli_flags_option_matrix_help_version_unknown_option` 1、`test_batch_ordering_duplicates_and_empty_input` 1、`test_engine_guard_red_fixture_on_failure_categories` 1、`test_fail_closed_error_handling` 1、`test_read_only_zero_write_offline_probe` 1、`test_workspace_observation_four_values` 1）— current: 旧结构化 `{temporal, path, anchor?, content_identity?}` 与输出键 `temporal_input`/`path`/`anchor` — expected re-pin: `{filepath, hash}` 结构化输入与输出 `filepath`/`hash`（按 C-21…C-24 固定键序）；未知键（含 `anchor`/`selector`/`content_identity`）exit 2；selector/旧格式拒绝断言。
  - affected `tests/contract/test_path_time_positioning_grammar.py`（73 行；nodes `test_parse_format_roundtrip_and_format_rejections` 22、`test_canonical_form_and_segmentation` 14、`test_closed_escaping_and_literal_characters` 12、`test_content_identity_text_absence_and_structured_cases` 8、`test_line_anchor_resolution_semantics` 4、`test_symbol_anchor_and_binary_non_utf8` 4、`test_anchor_syntax_invalid_locator_cases` 3、`test_time_variant_classification_and_rejected_expressions` 3、`test_heading_anchor_matches_pin_audit` 2、`test_path_safety_rejections` 1）— expected re-pin: `{filepath, hash}` 输入与 `payload["filepath"]`/`payload["hash"]` 断言；`payload["anchor"]` 改写为旧维度不存在/未知键 exit 2；`test_path_safety_rejections` 与 `test_time_variant_classification_and_rejected_expressions` 见 F-11 等价裁决。
  - affected `tests/integration/test_path_time_positioning_init.py`（1 行 line 157 `assert payload["path"] == "src/app.py"`）— expected re-pin: `payload["filepath"] == "src/app.py"` 并保留 `hash`/`input_category` 断言。
  - coincidental `tests/contract/test_path_time_positioning_owner.py:178`（owner 文案词表断言含 `anchor`/`path` 字面，非结构化键）；declarations/wiring 零命中。

### F-11 — token: 冒号形态旧 `<token>:<path>` 夹具（f-string/变量/`HEAD:`/`@:` + `:src/`；repair-r2 补入）

- **pattern**: `':src/|f["\'][^"\']*:[^"\']*/[^"\']*["\']|f["\'][^"\']*:\{[^"\']*["\']|["\'](HEAD|@):[A-Za-z0-9_.-]+/'`
- **scope**: 同上 6 个 pinned-test 模块（F-2 的字面 `<commit>:` pattern 只命中 81 行，匹配不到 f-string/变量形态；`tests/ --include='*.py'` 全扫含无关模块冒号字符串，不属坐标夹具）。
- **command**: `grep -rnE ':src/|f["'"'"'][^"'"'"']*:[^"'"'"']*/[^"'"'"']*["'"'"']|f["'"'"'][^"'"'"']*:\{[^"'"'"']*["'"'"']|["'"'"'](HEAD|@):[A-Za-z0-9_.-]+/' <6 pinned-test modules>`
- **hits**（185 行；完整行列表见 `test-evidence/fact-impact-sweep.txt` § F-11）:
  - affected `tests/contract/test_path_time_positioning_engine.py`（144 行；含 F-2 已列 21 行与补入节点 `test_single_entry_four_actions` 5、`test_cli_flags_option_matrix_help_version_unknown_option` 3、`test_json_and_text_output_schemas` 5、`test_error_message_templates` 23、`test_closed_result_label_emission_eleven_categories` 9、`test_exit_codes_and_priority` 10、`test_batch_ordering_duplicates_and_empty_input` 5、`test_declaration_fact_startup_validation` 3、`test_read_only_zero_write_offline_probe` 4、`test_double_run_determinism_and_environment_independence` 2、`test_repository_discovery_and_environment_results` 3、`test_fail_closed_error_handling` 6、`test_no_state_explicit_invocation` 2、`test_time_normalization_and_object_type_fixtures` 10、`test_workspace_observation_four_values` 10、`test_explicit_repo_nested_worktree_bare_shallow` 2、`test_rename_case_unicode_unsafe_path_and_not_a_file` 15、`test_engine_guard_red_fixture_on_failure_categories` 9、`test_subdir_repo_rejected_as_not_a_git_repo` 3、`test_oversized_line_anchor_is_anchor_unresolvable` 3、`test_surrogate_and_control_anchor_inputs_rejected_cleanly` 5、`test_malformed_tag_body_target_rejected_without_option_injection` 1、`test_bare_at_rejected_as_unsupported_temporal` 3）— current: `f"{c1}:src/app.py"`、`f"{token}:src/app.py"`、`"HEAD:src/app.py"`、`"@:src/app.py"`、`f"{c1}:{path}"` 等旧冒号夹具 — expected re-pin: `f"file://src/app.py@{token}"` / `f"file://{path}@{FULL40}"` 新形态、last-`@`、零转义；旧格式缺前缀与 selector 一律 `invalid-locator` exit 1（消息取 C-25）；全部节点原地改写不删除/跳过/放宽。
  - affected `tests/contract/test_path_time_positioning_grammar.py`（36 行；nodes `test_canonical_form_and_segmentation` 8、`test_grammar_guard_red_fixture_on_illegal_inputs` 7、`test_symbol_anchor_and_binary_non_utf8` 7、`test_heading_anchor_matches_pin_audit` 3、`test_time_variant_classification_and_rejected_expressions` 3、`test_parse_format_roundtrip_and_format_rejections` 2、`test_path_safety_rejections` 2、`test_closed_escaping_and_literal_characters` 1、`test_content_identity_text_absence_and_structured_cases` 1、`test_line_anchor_resolution_semantics` 1）— expected re-pin: 同上；`test_path_safety_rejections` 与 `test_time_variant_classification_and_rejected_expressions` 见下等价裁决。
  - affected `tests/contract/test_path_time_positioning_declarations.py`（1 行 line 312 `--locator "0123456789abcdef0123456789abcdef01234567:src/app.py"`，位于 `test_fact_tamper_and_drift_counterexamples` 的 `_parse_with` 辅助）— expected re-pin: `--locator "file://src/app.py@0123456789abcdef0123456789abcdef01234567"`；line 202 `f"missing subject: scripts/python/{helper}"` 为 coincidental f-string 误命中。
  - affected `tests/integration/test_path_time_positioning_init.py`（1 行 line 151 `"--locator", f"{FULL40}:src/app.py"`）— expected re-pin: `"--locator", f"file://src/app.py@{FULL40}"`；配合 F-10 line 157 输出键。
  - coincidental `tests/contract/test_path_time_positioning_wiring.py:215,477`（`git show f"{FEATURE_BASE}:{rel}"` 既有 git 用法，C-47/相邻边界表保持）；`tests/contract/test_path_time_positioning_engine.py:214,235` 与 `tests/contract/test_path_time_positioning_grammar.py:184`（`git rev-parse HEAD:src/app.py` 既有 git 只读用法，非坐标夹具）；engine line 288 `f"missing subject: scripts/python/{helper}"` 为 f-string 误命中。

### F-12 — token: 旧错误消息模板（repair-r3 补入）

- **pattern**: `'missing temporal/path separator \':\'|empty temporal component|empty path component|malformed escape sequence|multiple anchors|missing \'=\' in anchor|unknown anchor kind|empty anchor value|invalid canonical anchor|anchor value does not match kind|line number out of range|anchor does not match exactly once|blob is not decodable text|content identity does not match resolved blob|invalid content identity format'`
- **scope**: 同上 6 个 pinned-test 模块（`tests/contract/test_path_time_positioning_{owner,grammar,engine,declarations,wiring}.py`、`tests/integration/test_path_time_positioning_init.py`）。
- **command**: `grep -rnE "missing temporal/path separator ':'|empty temporal component|empty path component|malformed escape sequence|multiple anchors|missing '=' in anchor|unknown anchor kind|empty anchor value|invalid canonical anchor|anchor value does not match kind|line number out of range|anchor does not match exactly once|blob is not decodable text|content identity does not match resolved blob|invalid content identity format" <6 pinned-test modules>`
- **hits**（raw 56 行：grammar 31 / engine 25；完整行列表见 `test-evidence/fact-impact-sweep.txt` § F-12；其中未被 F-1…F-11 命中的旧消息模板行 37 行 = grammar 22 / engine 15）:
  - affected `tests/contract/test_path_time_positioning_grammar.py`（未被 F-1…F-11 命中的 22 行分布于节点：`test_canonical_form_and_segmentation` 5、`test_closed_escaping_and_literal_characters` 1、`test_path_safety_rejections` 2、`test_anchor_syntax_invalid_locator_cases` 4、`test_content_identity_text_absence_and_structured_cases` 1、`test_line_anchor_resolution_semantics` 2、`test_heading_anchor_matches_pin_audit` 2、`test_symbol_anchor_and_binary_non_utf8` 4、`test_pin_audit_compatibility_unchanged` 1）— expected re-pin: 前 8 个节点均已在 F-1/F-2/F-10/F-11 的 affected 节点清单中，旧消息模板断言按新协议统一重钉（selector/旧格式拒绝 → `selector is not part of a file coordinate` / `missing scheme prefix 'file://'`；其余非法 hash → `unsupported temporal expression`；非规范 `format` → `non-canonical temporal component`；移除锚点/内容标识消息与 `malformed escape sequence`，按零转义字面与文件级 blob 语义改写）；**新增 affected 节点 `test_pin_audit_compatibility_unchanged`（grammar.py:824-847，F-12 line 847）**：pin-audit 兼容概念保留（`PIN_AUDIT` 字节 SHA-256、`_heading_texts`、`_resolve_locator(workspace, "doc.md#Heading", ...)` 真/假行为不变），引擎 `parse("doc.md#Heading")` 仍判 `invalid-locator`（exit 1；`path#Heading` 无时间组件），但消息断言由旧 `missing temporal/path separator ':'` 重钉为 `missing scheme prefix 'file://'`（C-01/C-25）。
  - affected `tests/contract/test_path_time_positioning_engine.py`（未被 F-1…F-11 命中的 15 行分布于节点：`test_error_message_templates` 6、`test_structured_input_validation_and_error_partition` 3、`test_oversized_line_anchor_is_anchor_unresolvable` 2、`test_surrogate_and_control_anchor_inputs_rejected_cleanly` 4）— expected re-pin: 均已在 F-1/F-2/F-10/F-11 的 affected 节点清单中；旧消息模板断言按 C-25 新模板重钉（`missing scheme prefix 'file://'`/`missing '@' separator`/`empty filepath component`/`empty hash component`/`unsupported temporal expression`/`non-canonical temporal component` 与 selector 模板），移除 anchor/content-identity 模板断言并按 F-11 等价裁决改写为 selector/控制字符/结构化未知键拒绝。
  - owner/declarations/wiring/init：零命中。
- **全面复查读数**: 6 守卫中未被 F-1…F-11 命中的旧消息模板行全部位于上述 9 个 grammar 节点与 4 个 engine 节点；除 `test_pin_audit_compatibility_unchanged` 外均为已列 affected 节点，无其他遗漏；affected 文件数仍为 6。

**遗漏节点等价裁决（新协议重钉；逐节点原地改写，C-49 不删除/不跳过/不放宽）**:
- `test_bare_at_rejected_as_unsupported_temporal`（engine.py:2080-2098；F-11 3 行）：旧断言 `@:src/app.py` → `invalid-locator` / `unsupported temporal expression`。新协议下 `@:src/app.py` 缺 `file://` 前缀 → `invalid-locator` / `missing scheme prefix 'file://'`（C-01/C-25），文本输入面在 `parse`/`resolve` 断言该结果；`@` 本身不被 C-05 禁止（仅 `{`/`}`、`@{...}` 等被拒；结构化 `hash` 可含字面 `@`，见 C-05/E-03），文本 `file://src/app.py@a@b` 按 last-`@` 切分得 filepath `src/app.py@a`、hash `b`（两侧合法，`parse` 接受，与结构化 `hash` 含 `@` 的词法接受一致）。重钉为：`@:src/app.py`（文本 `parse`/`resolve`）断言 `invalid-locator` + `missing scheme prefix 'file://'`；正例由 `resolve` 的结构化输入面承载——结构化 `{"filepath":"src/app.py","hash":"a@b"}` 在 `resolve` 按 C-05/E-03/C-20 词法接受（断言不被判 `invalid-locator`；结果可为 `resolved` 或 `revision-unresolvable`，取决于仓库 ref 存在性）；另有文本 `parse` 正例 `file://src/app.py@a@b` 断言 `parse` 成功、`filepath == "src/app.py@a"`、`hash == "b"`（`parse` 仅文本输入面、禁 `--structured`，C-18/C-19/C-20；`check` 亦仅文本输入面，C-12；`format` 要求完整小写 hex，不承载 `a@b`）。保留节点名与原断言强度。
- `test_path_safety_rejections`（grammar.py:347-388；F-10 1 + F-11 2 行）：`_parse(f"{FULL40}:{path}")` → `_parse(f"file://{path}@{FULL40}")`；`_format({"temporal": FULL40, "path": "a\u0000b"})` → `_format({"filepath": "a\u0000b", "hash": FULL40})`；`f"{FULL40}:a/%2e%2e/b"` 的 `malformed escape sequence` 断言改写为零转义等价（`%2e%2e` 按字面三字符处理，C-03）与 `..`/路径安全分类断言（`unsafe-path`）；空路径消息按 C-25 更新为 `missing '@' separator` / `empty filepath component`；全部 path safety cases、`unsafe-path` 分类与 asserts 保留。
- `test_time_variant_classification_and_rejected_expressions`（grammar.py:392-433；F-10 3 + F-11 3 行）：候选文本 `f"file://src/app.py@{token}"`；分类断言 `payload["hash"]`/`payload["input_category"]`；`rejected` token 遍历同新形态并断言 `invalid-locator`，消息按 C-05/V-03/C-25 分类——含 `#`/`[` 的 hash 侧 token 断言 `selector is not part of a file coordinate`（现有 rejected 列表中的 `foo[0]`；`file://src/app.py@foo[0]` 的 hash 侧含 `[`），其余 token 断言 `unsupported temporal expression`；逐 token：`base..head`、`HEAD~1`、`HEAD^`、`HEAD~2`、`HEAD^2`、`HEAD@{1}`、`@{u}`（文本 `file://src/app.py@@{u}` 末位切分得 hash `{u}`）、`-foo`、`/foo`、`foo/`、`a//b`、`foo.lock`、`foo bar`、`foo?`、`foo*`、`foo\bar` → `invalid-locator` + `unsupported temporal expression`；`foo[0]`（以及任何含 `#` 或 `[` 的 hash 侧 token）→ `invalid-locator` + `selector is not part of a file coordinate`；`format` 用例改 `{"filepath":"src/app.py","hash":temporal}` 并保留非规范 token（`abc123`/大写 hex/`HEAD`/`main`/`v1-ann`/`0`*63）的 `non-canonical temporal component` 断言与成功用例 `locator == f"file://src/app.py@{temporal}"` 断言（若 format 用例的 hash 含 `#`/`[` 按 C-05/C-08 取 `selector is not part of a file coordinate`）。
- 其余 F-10/F-11 命中的 8 个 engine 遗漏节点（`test_single_entry_four_actions` 6、`test_cli_flags_option_matrix_help_version_unknown_option` 4、`test_repository_discovery_and_environment_results` 3、`test_no_state_explicit_invocation` 2、`test_time_normalization_and_object_type_fixtures` 10、`test_workspace_observation_four_values` 11、`test_explicit_repo_nested_worktree_bare_shallow` 2、`test_bare_at_rejected_as_unsupported_temporal` 3）与 engine 其余节点（含 `test_json_and_text_output_schemas` 19、`test_error_message_templates` 30、`test_closed_result_label_emission_eleven_categories` 12、`test_exit_codes_and_priority` 13、`test_batch_ordering_duplicates_and_empty_input` 6、`test_structured_input_validation_and_error_partition` 23、`test_declaration_fact_startup_validation` 5、`test_read_only_zero_write_offline_probe` 5、`test_double_run_determinism_and_environment_independence` 2、`test_fail_closed_error_handling` 7、`test_rename_case_unicode_unsafe_path_and_not_a_file` 17、`test_engine_guard_red_fixture_on_failure_categories` 10、`test_subdir_repo_rejected_as_not_a_git_repo` 3、`test_oversized_line_anchor_is_anchor_unresolvable` 7、`test_surrogate_and_control_anchor_inputs_rejected_cleanly` 11、`test_malformed_tag_body_target_rejected_without_option_injection` 1）按 F-1/F-2/F-10/F-11/F-12 的重钉面统一改写（结构化 `{filepath,hash}`、`file://<filepath>@<hash>`、输出键 `filepath/hash`、C-25 消息；旧错误消息模板断言按 C-25 更新）。
- grammar 其余节点（`test_canonical_form_and_segmentation` 22、`test_closed_escaping_and_literal_characters` 13、`test_parse_format_roundtrip_and_format_rejections` 24、`test_content_identity_text_absence_and_structured_cases` 9、`test_anchor_syntax_invalid_locator_cases` 3、`test_line_anchor_resolution_semantics` 5、`test_heading_anchor_matches_pin_audit` 5、`test_symbol_anchor_and_binary_non_utf8` 11、`test_grammar_guard_red_fixture_on_illegal_inputs` 7、`test_pin_audit_compatibility_unchanged` 见 F-12）与 init 151/157、declarations 312 按同一新协议重钉。

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this skeleton carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 宿主环境可用 Git CLI，可构建临时 git 夹具仓库做只读对象查询与失败情形成像 | `research.md` M-01/M-14（`git rev-parse HEAD`=`19caeb5a6…`、`git status --short` 仅 plan.md 模板）；requirements § 现状锚点 2026-12-23 实测 `git` 只读命令；quickstart S-4/S-5 夹具步骤 | verified | — |
| EP-002 | 可用 CPython（≥3.8）与 pytest 经唯一入口离线运行守卫，不需要第三方依赖 | `pyproject.toml` `requires-python = ">=3.8"`；`research.md` M-04/M-09/M-15 均以 `python3` 只读运行验证器/引擎现状成功；标准库脚本 | verified | — |
| EP-003 | 声明层可在不新增 `contract.yaml` 行（保持 122 行）前提下原地更新既有 fact 键并读取 | `research.md` M-03/M-05/M-16：`contract.yaml` 122 行、第 122 行为 `path-time-positioning`；`declaration_reader.py` 496 行；3 个消费者守卫不读 statement 成员 | verified | — |
| EP-004 | 镜像生成器覆盖 `shared/`、`scripts/` 等触达对子并可 `--check`/`--write` | `research.md` M-02：`sync-mirrors.py --check` rc 0（shared 152 / scripts 146 等）；命令副本生成器覆盖 per-tool 副本（`regen-command-copies.py --check` rc 0）；本特性不修改模板 | verified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集更新后的 6 守卫，且既有失败名可冻结为名字级基线 | 待 implement 阶段实测收集与基线冻结（`scripts/bash/run-tests.sh` 在位；本阶段 docs-only，`test-evidence/plan.jsonl` 记 `status=not-run-docs-only`，未运行测试套件） | unverified | — |
| EP-006 | 6 个既有守卫模块与相邻 owner/载体可读可更新且不削弱既有断言 | `research.md` M-06/M-08/M-09/M-11：6 模块在位（549/886/2098/359/705/238 行），16 接线源纯指针，客户端中性守卫模式已读 | verified | — |
| EP-007 | 16 个既有接线源仅含 owner 指针/抽象概念、未写死旧规范字面量 | `research.md` M-06；`test-evidence/fact-impact-sweep.txt` F-4/F-5（16 源 grep 命中 16 条纯指针、零旧字面量；`contract.yaml` 登记不变见 F-5） | verified | — |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else.

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `135`: `.specify/features/135-path-time-positioning.md`, `.specify/specs/135-path-time-positioning/verification.md`
- `136`: `.specify/features/136-sdd-loop-efficiency.md`, `.specify/specs/136-sdd-loop-efficiency/verification.md`
- `120`: `.specify/features/120-pinning-methodology.md`, `.specify/specs/120-pinning-methodology/verification.md`
- `132`: `.specify/features/132-pinning-audit.md`, `.specify/specs/132-pinning-audit/verification.md`
- `038`: `.specify/features/038-evidence-infrastructure.md`, `.specify/specs/038-goal-target/verification.md`
- `096`: `.specify/features/096-sdd-observer-agent.md`, `.specify/specs/096-sdd-observer-agent/verification.md`
- `099`: `.specify/features/099-speckit-seal.md`, `.specify/specs/099-speckit-seal/verification.md`
- `058`: `.specify/features/058-sdd-loop-driver.md`, `.specify/specs/058-sdd-loop-driver/verification.md`
- `123`: `.specify/features/123-commission-fidelity.md`, `.specify/specs/123-commission-fidelity/verification.md`
- `124`: `.specify/features/124-docs-pattern-discipline.md`, `.specify/specs/124-docs-pattern-discipline/verification.md`

依赖集依据：requirements § Related Feature 的 10 个候选 Feature（边界/引用关系，无合并/改绑）；三源抽取读数（2026-12-23 实测，`research.md` M-13）：10 个详情文件 `## Deferred` 均为空；verification 状态行抽取 14 条，逐条处置如下（136/120/096/099 抽取 0 行，无需行）。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `135:SC-010_status` | not-applicable | — | this-slice | 135 自身 supporting 路径的**历史**范围闭合读数 `partial`（`.specify/specs/135-path-time-positioning/verification.md:73`：字面允许集外 3 个 driver/framework 产物，feature-authored violation 0）；137 不继承 135 的测量，且按 FR-018 只读不改 135 档案与状态 |
| 2 | `132:SC-009_status` | not-applicable | — | this-slice | 132 自身范围闭合读数 `partial`（`.specify/specs/132-pinning-audit/verification.md:62`：框架阶段记账 26 路径）；137 只引用其 pinning 边界，不改其 owner/事实/守卫 |
| 3 | `038:deferred_tasks` | not-applicable | — | this-slice | `.specify/specs/038-goal-target/verification.md:30` `deferred_tasks=none` 是空声明字面量（抽取消歧规则使其成行），并非延迟任务；137 只消费证据合同（`evidenceRefs` 不变），不认领 |
| 4 | `058:SC-001_status` | not-applicable | — | this-slice | 058 驱动自身验收 `partial`（`.specify/specs/058-sdd-loop-driver/verification.md:15`：提醒次数演练待 T031）；058 是 U0–U6 驱动/状态脊正交 owner，本线不继承其测量 |
| 5 | `058:SC-002_status` | not-applicable | — | this-slice | 同上（line 19；断点形态样本） |
| 6 | `058:SC-003_status` | not-applicable | — | this-slice | 同上（line 23；变异演练归 058 自身） |
| 7 | `058:SC-004_status` | not-applicable | — | this-slice | 同上（line 27；异常注入演练归 058 自身） |
| 8 | `058:SC-005_status` | not-applicable | — | this-slice | 同上（line 31；双拓扑演练归 058 自身） |
| 9 | `058:SC-006_status` | not-applicable | — | this-slice | 同上（line 35；git 审计演练归 058 自身） |
| 10 | `058:SC-007_status` | not-applicable | — | this-slice | 同上（line 39；并行演练归 058 自身） |
| 11 | `058:SC-008_status` | not-applicable | — | this-slice | 同上（line 43；新项目演练归 058 自身） |
| 12 | `058:deferred_tasks` | not-applicable | — | this-slice | 058 自身延后任务 T031（line 53）；本线不改 058 流程、不认领它 |
| 13 | `123:SC-007_status` | not-applicable | — | this-slice | 123 自身范围闭合读数 `partial`（`.specify/specs/123-commission-fidelity/verification.md:100`：框架阶段记账口径边界）；137 的 `**Input**` 逐字承载（C-52）且不改 123 owner |
| 14 | `124:SC-008_status` | not-applicable | — | this-slice | 124 自身 docs Source pointer 验收 `partial`（`.specify/specs/124-docs-pattern-discipline/verification.md:311`）；137 保持 docs 指针活引用、不改其规则 |

依赖集零行说明：136/120/096/099 的详情与 verification 均无 blocked/deferred/partial 状态行与非空 `deferred_tasks=`（`research.md` M-13）。

## Complexity Tracking

无宪法违规：XIV One Source of Truth 已按 T-005 三层处置为 Pass——层 A1 CLI 用法/选项矩阵合法选项域（`--action {parse,format,resolve,check}`，协议固定、fact 加载前校验，允许硬编码选项域元组）；层 A2 校验 schema/键集/类型与协议标量常量（`file://`/`@`、0/1/2）；层 B 四成员运行时词表（`actions`/`time_input_categories`/`result_categories`/`workspace_observations`）即启动时经 `declaration_reader.py` 读取声明事实所得的值域（单一真源），引擎代码不硬编码第二份运行时成员表，「无第二份硬编码值域副本」专指层 B。

## Document Structure

N/A（本特性 `**Flow Class**: execution`；该章为表达类必需、执行类 MUST NOT 被要求产出 — 见 plan 模板与 `shared/workflow/expression-gates.md`；故不产出章节树/读者基准/证据表/事实 owner 表）。

## Phase 0: Research Review

- **Standalone research file**: [`research.md`](./research.md) — 实测证据 M-01…M-16 与 12 条裁决 R-01…R-12（Q-01 CLI/结构化/输出/错误/退出码/文法/时间/仓库/工作区/事实；Q-02 接线最小集与两类集合；守卫重编与变异；同作者审计与并发读数）。
- **Exploration pass（实测路径）**：本阶段对 owner/fact/engine、`shared/declarations/contract.yaml`、`declaration_reader.py`、16 个接线源、`framework-map.md`、glossary、6 个守卫模块、3 个声明消费者守卫与 10 个依赖产物做定向只读实测（`grep`/`sed`/`python3` 只读脚本/`sync-mirrors --check`/`regen-command-copies --check`），未派发 Explore 子代理做整文件摘要；读数见 `research.md` 与 `test-evidence/plan-measurements.txt`。
- **Docs & memory consulted**: `.specify/constitution.md`（v1.23.0，26 原则）、`requirements.md`（clarify 10 条裁决）、`shared/definitions/{path-time-positioning,pinning,skill-reference,script-interface,flow-class,commission-fidelity}-definitions.md`、`shared/workflow/{evidence-step,feature-integration,acceptance-hardening,objective-analysis-gate,feedback-step,artifact-commit-step,glossary}.md`、`shared/guidelines/{decision-tension,one-source-of-truth,closed-set-claims,fast-fail}.md`、135 的 plan/contracts/quickstart/feature-ref 样态、`scripts/python/{declaration_reader,sync-mirrors,regen-command-copies,clause_extract,validate-decision-tensions,validate-requirements}.py`、`skills/external/sdd-loop-driver/scripts/{pre-analyze-check,overlap-check}.py`、相关测试。
- **Unknowns**: 无；requirements 待澄清项计数 0（`validate-requirements.py` 0 error / 0 warning）。
- **Deliberate deviations disclosed**: (1) plan 未使用 Explore 子代理，改以只读实测命令（见上）；(2) 本阶段未运行 pytest（docs-only，E3 `not-run-docs-only`，EP-005 保持 `unverified`）；(3) `overlap-check.py` 报 `decision=overlap`（35 项：same-path 23 / nested-path 12；详见 `feature-ref.md` § 7 与 `test-evidence/overlap-plan.json`），已逐条归属裁决；(4) brief 预判 3 个声明消费者守卫需重钉 statement 成员，实测它们仅钉登记键/行数且 fact 键与 122 行不变 → coincidental 零改动（`feature-ref.md` § 6 / Fact Impact Sweep F-5）；(5) 16 接线源零改动（实测纯指针，C-47）；(6) 未新增常驻 instructions 节；owner 取代声明以 client-neutral 历史 slug 写法承载（C-43）。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-23; 读数与 `test-evidence/plan-gates.txt` 一致):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | [`data-model.md`](./data-model.md) | 10 entities（E-01…E-10）+ 13 invariants（I-01…I-13）+ 20 validation rules（V-01…V-20） |
| Contracts | [`contracts/`](./contracts/) | 3 files, 52 clauses（C-01…C-52）：`coordinate-grammar`（C-01…C-16, 16）、`engine-interface`（C-17…C-37, 21）、`declaration-and-wiring`（C-38…C-52, 15） |
| Quickstart | [`quickstart.md`](./quickstart.md) | 9 scenarios（S-1 plan 基线；S-2…S-7 implement 后逐例前提与 route (b)；S-8 plan 门与证据复算；S-9 teardown） |
| Feature reference | [`feature-ref.md`](./feature-ref.md) | 4 shared delivery roots + 4 mirror source rows + FR→clause 22 rows + SC→evidence 10 rows + 6 pinned-test rewrite disclosure + overlap 裁决（35 overlaps 实测：same-path 23 / nested-path 12） |
| Research | [`research.md`](./research.md) | M-01…M-16 + R-01…R-12 |
| Evidence（spec-subtree evidence class） | `test-evidence/` | `plan-gates.txt` / `plan-measurements.txt` / `plan-audit.md` / `plan.jsonl` / `fact-impact-sweep.txt` / `overlap-plan.json` / `eas-snapshot-<sha>.txt` / `dirty-file-baseline.txt` |
| Expected Artifact Set | `plan.md` | 27 members（10 standard-spec-stage + 9 feature-delivery + 6 pinned-test + 2 lifecycle-target） |

契约形态读数（2026-12-23，`python3 .specify/scripts/python/clause_extract.py .specify/specs/137-file-spacetime-coordinate/contracts/*.contract.md` 复算）：3 份契约均为 `md-bold-closed`，条款数 16 / 21 / 15，ID 连续 C-01…C-52（52 unique）；`pre-analyze-check --stage plan` 门读数见 `test-evidence/plan-gates.txt`（以该文件记录的实际读数为准，本节不预写计数）。

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | US1 场景 1 | `tests/contract/test_path_time_positioning_owner.py` + `test_path_time_positioning_wiring.py`（术语/11 章/glossary/framework-map；C-41, C-42, C-45） |
| SC-002 | US2 场景 1 | `tests/contract/test_path_time_positioning_grammar.py` + `test_path_time_positioning_engine.py` + `test_path_time_positioning_declarations.py`（selector/旧格式拒绝、9 类别、无 anchor_kinds、变异演练；C-05, C-06, C-13, C-26, C-37, C-38, C-41, C-44, C-48） |
| SC-003 | US3 场景 1 | `tests/contract/test_path_time_positioning_grammar.py` + `test_path_time_positioning_engine.py`（文法/last-`@`/零转义往返/format 拒绝/归一化/提交树 blob；C-01, C-02, C-03, C-04, C-05, C-07, C-08, C-09, C-10, C-12, C-13, C-15, C-20, C-23） |
| SC-004 | US4 场景 1 | `tests/contract/test_path_time_positioning_engine.py` + `test_path_time_positioning_declarations.py` + 3 个声明消费者守卫（9 类结果/退出码/批量/只读/确定性/事实断言/contract 122；C-07, C-08, C-10, C-11, C-12, C-14, C-15, C-16, C-17, C-18, C-19, C-20, C-21, C-22, C-23, C-24, C-25, C-26, C-27, C-28, C-29, C-30, C-31, C-32, C-33, C-34, C-35, C-38, C-39, C-50） |
| SC-005 | US5 场景 1 | `tests/contract/test_path_time_positioning_wiring.py` + `test_path_time_positioning_grammar.py` + `test_path_time_positioning_declarations.py` + 变更集/结构检索（C-01, C-06, C-17, C-30, C-36, C-38, C-39, C-43, C-47, C-48, C-52） |
| SC-006 | US5 场景 2 | 唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`（`--serial` / `--workers 4`）6 守卫输出 + 变异记录 + `test-evidence/plan.jsonl`（E3 `not-run-docs-only`；C-48, C-49, C-50） |
| SC-007 | US5 场景 4 | 对照 base 的 `git diff`/哈希 + `features.md` 135/136 行读取 + 既有载体/pin-audit 夹具输出（C-41, C-43, C-44, C-52） |
| SC-008 | US6 场景 4 | `sync-mirrors.py --check` + framework-map/glossary 检索 + `doc-consistency-check.py --faces reader` + docs-sync 评估记录 + 守卫（C-40, C-41, C-42, C-45, C-46, C-47, C-51） |
| SC-009 | US6 场景 1 | `test-evidence/verbatim-check.txt` + `test-evidence/eas-snapshot-<sha>.txt` + `test-evidence/dirty-file-baseline.txt` + 变更集归类读数（C-52） |
| SC-010 | US6 场景 2 | `test-evidence/plan-gates.txt` + 两载体字段读取 + `test_registry_completeness.py::test_c3_features_header_count_matches_rows` 输出（C-52） |
