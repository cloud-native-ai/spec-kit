# Implementation Plan: 130-mieb-bounded-overdelivery — MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）

**Branch**: `130-mieb-bounded-overdelivery` | **Date**: 2026-12-18 | **Spec**: `.specify/specs/130-mieb-bounded-overdelivery/requirements.md`
**Requirement → Feature**: `130-mieb-bounded-overdelivery` → Feature 130 MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）
**Input**: Specification from `.specify/specs/130-mieb-bounded-overdelivery/requirements.md`（29 FR / 11 SC / 7 Shared Strings；Clarifications 17 行；clarify 2026-12-18 裁决），`.specify/constitution.md` v1.23.0，本阶段 Phase 0 实测（`research.md`，原始读数 `test-evidence/research-measurements.txt` M-01…M-11）。

> **Concurrency obligation（执行义务，按指针抵达）**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This template restates none of their rules.

**Stage execution record (concurrency)**: `requested=1`; `effective=not_evaluated`; `effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段以单一成文链落地（research → contracts → data-model → quickstart/feature-ref → plan → 确定性门 → 同作者审计 → registry），后件消费前件落盘输出，按 `single-unit` 串行；无并发 dispatch/settle 区间读数，故 `effective=not_evaluated`。

## Summary

把 ai-harness 领先的缺口 G1 **MIEB Bounded Over-Delivery（有界超量交付）** 移植适配到 spec-kit 命名空间，落在一个含义 owner、一个声明事实条目与一个确定性只读引擎上，全部搭在既有载体之上：

- **含义 owner（+镜像）**：`shared/definitions/mieb-definitions.md` —— 概念与目的、封闭五成员增量集（`typo` / `omission` / `semantic-error` / `efficiency` / `safety`，每成员一条可判定谓词与一条必需证据类型）、原子小步界、仅校正的自主裁定上限、非目标、证据门与逐字回退、两个瞬态上下文投影、读数 schema、三个激活判决（`off` / `small` / `bounded-max`）、降级状态 `not_evaluated`、五个边界。
- **声明事实条目（+镜像）**：`shared/declarations/facts/mieb-activation.yaml`（`fact: mieb-activation`，`kind: mapping`）拥有全部机器可读值域——判决令牌、逐判决类别允许量、degree 度量 `grounding-gap-keys` 与阈值 `bounded_max_at: 3`、per-run 上限 `per_run_cap: 3`、投影字段集、class/disposition 域与三组封闭理由集（reading 2 / rejection 恰八 / not-evaluated 13）；经 `scripts/python/declaration_reader.py` 的 `load_fact` 读取，不改 `contract.yaml`。
- **确定性只读引擎（+镜像）**：`scripts/python/mieb-assessment.py` —— 单文件 Python 标准库脚本，兼只读报告面；三必需输入 `--user-projection` / `--agent-projection` / `--candidates` 加 `--json` / `--repo` / `-h` / `--help` / `--version`；比较两投影、计算已测 degree（distinct agent-held 有效观察 key 数，user 投影只作激活资格与范围/明确决定 key）、按条目阈值映射判决、逐候选机械处置（评估顺序 class → category → scope → explicit → repeat → evidence → allowance → bound）、输出含 `disclosure` 块的封闭读数；同输入逐字节一致、零写入、无网络；完成评估退出 0、降级或用法错误退出 2、`1` 刻意不用；`--help`/`--version` 经共享 helper 零副作用作答、未声明选项（含裸 `--` 之后）以非零退出被拒且绝不进入主动作（C-21；宪法 Principle XXI）。
- **指针集成与常驻节**：五个既有 owner 保持权威且字节不变——`shared/definitions/decision-definitions.md`、`shared/guidelines/confirmation-gates.md`、`shared/guidelines/fast-fail.md`、`shared/definitions/context-management-definitions.md`、`shared/definitions/prompt-adherence-definitions.md`（均按本仓实测路径引用）；`templates/instructions-template.md` 末尾新增一条 `## MIEB (Make It Even Better · 我可以做的更好)` summary+pointer 常驻节并经 `scripts/bash/generate-instructions.sh` 重生成 `.specify/instructions.md`，预算常数 `INSTRUCTIONS_BUDGET_BYTES` 按 Feature 113 smallest-N*1024 raise rule 同趟抬升为钉值（现状 43008 B、live 42942 B、余量 65 B），三处 `affected` 既有钉值测试同趟重钉。
- **种子验收与守卫**：五个具名种子场景（`typo` / `omitted-flag` / `semantic-error` / `no-evidence` / `over-reach`，夹具根 `tests/fixtures/mieb/`）+ 引擎守卫的 efficiency/safety 准入腿（bounded-max 下各接受一个候选，不设第六场景）+ 五个契约守卫模块（`test_mieb_owner.py` / `test_mieb_declarations.py` / `test_mieb_engine.py` / `test_mieb_readonly.py` / `test_mieb_scenarios.py`），全部经唯一测试入口 `scripts/bash/run-tests.sh` 执行；每个守卫可证种子红。

不新增存储、命令、skill、调度器、依赖、网络调用、决策类别、确认门、上下文层、提示遵从度信号或第二套词汇；ai-harness 侧证据是只读外部参照，不是运行时依赖。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md` §2；按 `requirements.md` `**Input**` 原文出现序）：

- `source_span`: `Input「和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏.」` · `kind`: `carried` · `target_span`: `Summary / 缺口 G1 特性切片`
- `source_span`: `Input (Confirmed slice selection, verbatim)「…按仓内 SDD 流程为 ai-harness 领先的缺口建线；建议先取 G11 loop-state recovery、G2 Pre-Action Structure Review、G1 MIEB、G3 pin-audit 等优先级最高项」` · `kind`: `carried` · `target_span`: `Summary / G1 MIEB 范围`

## Technical Context

**Language/Version**: Python `>=3.8`（`pyproject.toml`）；新引擎标准库 only；owner 文档 Markdown 双语（定义处双语）＋声明层允许的 YAML 子集（块映射、块序列、标量、两格缩进，沿用声明层既有允许子集）。
**Primary Dependencies**: 无新增第三方依赖——引擎进程内复用 `scripts/python/declaration_reader.py`（`find_repo` L120 / `layer_dir` L330 / `load_fact` L400）与 `scripts/python/script_interface_cli.py`（`configure_parser` / `VersionAction` / `guard_argv`）；五个边界 owner 只按路径引用，不扩代码；测试经 `scripts/bash/run-tests.sh`（pytest，默认 xdist 并行）。
**Storage**: 无 store、cache、index 或渲染产物——只读三份输入文档、一个 facts 条目与证据路径；不写任何东西；两个投影与读数均瞬态（FR-015 / FR-017）。
**Testing**: 唯一入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`；默认 `-n <effective> --dist load`）；五个契约守卫模块 + `tests/fixtures/mieb/` 夹具；implement 入口捕获完整基线并相对它判零新增失败名。
**Target Platform**: 仓库工具链（OS 无关 Python）；无 per-CLI 代码；`--version` 经 `script_interface_cli` 运行期派生。
**Project Type**: framework / toolkit（templates + shared docs + declarations + scripts + tests），单仓库；框架源与 `.specify/` 运行时镜像两顶帽子。
**Performance Goals**: 线性于投影 items 与候选数；同输入重复运行逐字节一致；任何动作零写入、无网络。
**Constraints**: 只读包含性（SC-003）；离线；投影与读数不含原始对话内容；每个判决/类别/理由令牌与上限读自条目；退出 `0` 完成评估 / `2` 降级或用法错误 / `1` 刻意不用；三处既有测试钉值同趟重钉；预算常量按记录 rule 抬升。
**Scale/Scope**: 1 份 owner 文档 + 1 个 facts 条目 + 1 个只读引擎（两面报告）+ 5 个种子场景 + 5 个守卫模块 + 90 个夹具文件 + 1 条 ambient 常驻节 + 3 条决策张力 + 10 条执行前提（EP-001…EP-010）。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 两表面分工（含义 / 值域 / 行为）**：owner 文档拥有含义与五成员谓词；facts 条目拥有全部机器可读值域；引擎只拥有输入 schema 与具名度量算法；契约测试交叉断言两面一致（owner 五个成员 heading = 条目 `category_allowance` 并集；三个判决 heading = 条目 `verdicts`）。
- **PA2 — 标定在 plan 定稿**：`bounded_max_at: 3`、`per_run_cap: 3`（满足不变量：整数、阈值 ≥2、上限 ≥1），覆盖三档判决（degree 1/2→`small`、degree 3→`bounded-max`、degree 0→`off`）且 cap 3 让 over-reach 能先接受 3 个修复候选再触发 `beyond-step-bound`。夹具层按同值作者化，方向为条目 → 夹具，绝不夹具 → 条目；改值只换条目 + 重导期望，不改引擎。
- **PA3 — 无证据句是协议常量**：`no over-delivery: no grounding evidence`（[[STR-001]]）由 owner 证据门节声明、引擎作唯一散文常量承载、契约测试三向钉住（requirements Shared Strings / owner 文本 / 引擎常量）；不进 facts 条目。
- **PA4 — 引擎 fail-closed 词汇块是字面量扫描的唯一豁免**：facts 条目自身缺失、不可读、不完整或越域而不能提供理由集时，`FALLBACK_STATE` / `FALLBACK_FACTS_REASONS` 两个模块常量命名 `not_evaluated` 与四条 `facts-*` 理由；守卫扫描断言其余源码无令牌/cap 字面量且该豁免块恰为两行、绝不咨询于已评估路径。
- **PA5 — 不编辑 `shared/declarations/contract.yaml`**：`declaration_reader.load_fact` 按 `facts/*.yaml` 遍历 + slug 匹配发现新条目；既有顶层键集合被 `tests/contract/test_declaration_facts.py` 精确钉住，且 FR-029 声明目标集不含 `contract.yaml`。
- **PA6 — 令牌命名沿 clarify 裁定**：类别 `typo`/`omission`/`semantic-error`/`efficiency`/`safety`；class `correction`/`decision`；disposition `accepted`/`rejected`；reading reasons `no-grounding`/`grounding-available`；八类拒绝与十三类 not-evaluated 理由为 FR-018 与 `data-model.md` E-9 / E-10 所列表。
- **PA7 — 单脚本兼报告面，出格读数由变异副本验证**：引擎先经闭环 schema 校验（键集、键序、verdict/degree/degradation 配对）再渲染；出格读数拒绝渲染、stderr 点名违规字段、退出 2；守卫在临时目录以变异引擎副本（注入额外键）观测该路径，绝不 import 引擎。
- **PA8 — 只读验证三法**：调用前后逐字节树快照（排除 `__pycache__` 等）、重复调用 stdout 哈希一致、以禁用 socket 的启动钩子运行全部面；附变异引擎写入被抓、socket 守卫有牙的对照腿。
- **PA9 — 场景数据 + 准入腿**：五场景期望读数见 C-40（typo small/1、omitted-flag bounded-max/3、semantic-error small/2、no-evidence off/0、over-reach small/1）；efficiency/safety 只由 `test_mieb_engine.py` 的 bounded-max admission legs 覆盖，不设第六场景。
- **PA10 — Fact Impact Sweep 实测 3 个 affected 既有测试文件**：`tests/contract/test_fast_fail_discipline.py`、`tests/contract/test_pinning_distribution.py`、`tests/contract/test_decision_governance_contracts.py`，列为 `pinned-test` 成员并同趟重钉（节数 43/44 → 44/45；`TOTAL_CAP_BYTES` 43008 → 注入后按 Feature 113 raise rule 导出的钉值）。
- **PA11 — 事实以实测为准**：本 plan 引用的路径、行数、常量与命中均为 2026-12-18 本 worktree 实测（`test-evidence/research-measurements.txt` M-01…M-11；`test-evidence/fact-impact-sweep.txt` F-1…F-8）；未测项不宣称。
- **PA12 — 同作者评分已委派**：Constitution Check 与 Post-Generation Quality Gate 的评分对象由本会话撰写，按 `.specify/shared/workflow/objective-analysis-gate.md` 派发 fresh-context 只读子代理分作用域审计，结果与处置落 `test-evidence/plan-audit.md`。
- **PA13 — Tests Mode ON（测试先行）**：五个契约守卫模块先于 owner 文档、facts 条目与引擎撰写（red-first，C-42）；主体缺席时每条腿以其具名主体断言失败，绝不因 import 错误失败；实现阶段依 tasks.md 的 Tests Mode 顺序记录红腿证据。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表从 `.specify/constitution.md` v1.23.0 的 26 条现行原则动态派生（`^### <numeral>. <name>` 按出现顺序）；判据对象是 plan 阶段设计产物与裁决；Expected Artifact Set 中的 `feature-delivery` / `pinned-test` 成员是 implement 阶段交付，其执行合规由 review 按同表复核。

**Core Principles Compliance**（rendered from `.specify/constitution.md` v1.23.0，26 条原则按出现顺序）：

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（29 FR / 11 SC）派生；4 份契约 35 条款全部有 FR/SC 承载（`feature-ref.md` 映射表；C-48 仅绑 SC） |
| II | Feature-Centric Development | ✅ Pass | Feature 130 在本阶段 `Draft → Planned`（`.specify/features.md` 130 行 + 详情文件）；无其他 Feature 状态变更 |
| III | Intent-Driven Development | ✅ Pass | 委托原文（requirements `**Input**`）→ Slice 选择 → 29 FR → 契约条款；clarify 8 条裁决与 PA1…PA13 显式披露全部裁决 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 守卫模块先于主体撰写（Tests Mode ON，red-first，C-42）；五场景种子红翻转腿与变异演练（C-40 / C-41）；测试经唯一 runner 执行 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册/配置/tier/指令符号链接变更；无新命令或技能 |
| VI | Continuous Quality & Observability | ✅ Pass | 确定性引擎 + 确定性门禁读数（pre-analyze / validate-decision-tensions / decomposition / overlap）；机制侧修复；无 `.bak` 副本 |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 绑定 Feature 130（clarify 复扫维持）；状态上限 `Planned`；plan 集由已验证规格派生；`feature-ref.md` 可追溯 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数全部来自实测与执行（M-01…M-11）；引擎运行期读 facts 条目、未知成员降级而非信任副本 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 1 owner + 1 fact + 1 只读引擎 + 1 常驻节 + 5 守卫；零新 store / scheduler / 依赖 / 网络 / 第二机制（C-47） |
| X | Documentation Naming & Location Conventions | ✅ Pass | owner 文档小写 kebab-case 落 `shared/definitions/`；fact 文件 `<slug>.yaml`；无保留文件名占用；spec 布局不变 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：内容编辑落框架源，`.specify/` 经 `sync-mirrors.py` / 生成器投影（不手改）；守卫钉机制而非 live 补丁 |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `declaration_reader.py`、`script_interface_cli.py`、`sync-mirrors.py`、`run-tests.sh`、生成器与五个边界 owner；唯一新引擎是需求自身交付 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 强化 Task Understanding（已测激活读数）与 Change Validation（证据门增量）；降级显式诚实 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 含义归 owner、机器域归 facts 条目、必需行为归规格（按制品类单点，C-47）；引擎无字面量副本（C-17）；固定句为测试钉值合法重复（PA3） |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 读数人读面字段标签即封闭 schema 键、按全局基准读者（`.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议）写作（C-26）；摘要/指针双语 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 分流 owner 按路径引用、不复述（C-04 / C-07）；本 run 回传显式异常行；不新增异常引擎 |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新顶层/运行时目录；`tests/fixtures/mieb/` 落既有 `tests/fixtures/` 下（clarify 固定）；快速开始临时 staging 用受制裁根 `.specify/.tmp/` |
| XVIII | Grounded Naming | ✅ Pass | 名称取 `requirements.md` 标题与 brief §1.2 切片主题行的 MIEB / Make It Even Better / 我可以做的更好；机器令牌沿 clarify 裁定与 kebab-case 先例；`mieb-` 前缀三制品 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径/旗标/令牌名即语义（`--user-projection`、`--json`、理由令牌）；加一个信息维度（disclosure 块）；owner 保持原始真源 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 守卫为小 fixture 测试，经唯一 runner 默认并行档；不改 runner 参数；不新增慢测或时长注册表 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 引擎 `-h`/`--help`/`--version` 经共享 helper 零副作用作答，未声明选项（含裸 `--` 之后）在任何动作前以非零拒绝且不进入主动作（C-21；宪法 Principle XXI 第 2 条）；只读脚本建议面已满足 |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本阶段在进入与收尾重读规则与目标；方向判定与审计记录在 `test-evidence/plan-audit.md` 与后续驱动 checkpoint |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；合并历史评审按既有 git workflow 声明执行；不新增第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；引擎为只读脚本内部机械面（非 human-facing 命令）；现有面朝向不变 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文在 requirements `**Input**` 逐字承载（SC-010）；本 plan 的 Summary 带 owner 形态 fidelity ledger（封闭字段 `source_span` / `kind` / `target_span`，按原文序） |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 无未忽略 scratch 载入：临时探针用 `.specify/.tmp/`（已忽略）；变更集只含 Expected Artifact Set 与本规格证据类 |

**Gates Status**: ✅ All gates pass — 26/26 rows Pass，无 Fail / Partial 行。

**Re-check after Phase 1**: 2026-12-18 — 设计产物（`research.md`、`data-model.md`、4 份契约、`quickstart.md`、`feature-ref.md`）落盘后复跑本表：26 行维持 Pass。复检要点：① 35 条契约条款全部落到 FR/SC 承载（`feature-ref.md` 映射表；C-48 仅绑 SC）；② 4 份契约与 data-model E-1…E-12 / I-1…I-12 一致（三组理由集、候选行十键、已应用增量行七键、降级顺序与降级读数七键形态、degree 关系）；③ 引擎 CLI/退出码与 quickstart 示例一致（每例附 premises 与钉住契约）；④ Fact Impact Sweep affected = 3 个既有测试文件并已入 Expected Artifact Set；⑤ 范围闭合按 Expected Artifact Set 声明，无未定义聚合词。评分由 fresh-context 只读子代理独立执行（PA12；`test-evidence/plan-audit.md`）。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

Fields: `decision`, `antithesis`, `binding_constraints` (with `pole_a` and `pole_b`), `discriminating_evidence`, `expected_sacrifice`, `revision_trigger`; record identifier `tension_id` (`T-NNN`).

### T-001 — 读数与披露由同一引擎一次产出，两面同源，绝不落盘

- **decision**: 评估与报告是同一个引擎的一次求值：机器面（`--json`）、人读面与披露块全部从同一份内存读数派生，引擎不持久化任何读数。
- **antithesis**: 引擎把读数写成一份文档，再由独立报告程序读取并渲染；当维护者希望事后离线检查历史读数、或让渲染独立演进时它更优。
- **binding_constraints**:
  - pole_a: FR-015 规定恰一个确定性只读引擎完成评估且不写任何存储、缓存、历史、日志、索引或渲染产物，也不联网——任何读数的持久化都被禁止。
  - pole_b: 历史读数可被独立打开与复核、渲染可独立演进的约束：要求把每次读数落成可读文档以供事后离线检查，因此与 FR-015 的零落盘互斥（反题所服务的约束）。
- **discriminating_evidence**: 一位复核者对同一输入各调用机器面与人读面一次，提取两条输出的字段名集合与值并比较，同时统计引擎运行前后沙箱的文件清单差异；结果二值：字段集与值一致且零新增写入 / 任一不一致或出现写入。
- **expected_sacrifice**: SC-008 Source ↓ 读数不落盘意味着事后复查必须用同一输入重跑引擎，历史读数无法被独立打开。
- **revision_trigger**: 出现一个必须读取「过去某次读数」的消费者（审计、对比或导出）→ 重开，把读数改为运行自行处置的输出文档，而非引擎写出的存储。

### T-002 — 无证据句是协议常量（owner 文本 + 引擎常量 + 三向测试钉），不进事实条目

- **decision**: 用户指定的原句 `no over-delivery: no grounding evidence` 是协议常量：owner 文档证据门章节声明它，引擎以唯一散文常量承载，契约测试把 requirements Shared Strings、owner 文本与引擎常量三方逐字钉住；它不作为事实条目的值域。
- **antithesis**: 把原句放进事实条目，与其它机器读值走同一条读取路径；当原句被视为可轮换的协议配置、并希望改值不碰引擎源码时它更优。
- **binding_constraints**:
  - pole_a: FR-009 规定原句是强制记录、MUST NOT 被改写；任何把「改写原句」变成一次普通配置编辑的形态都违背其不可改写意图。
  - pole_b: 配置轮换约束：该句若作为可轮换协议配置，其修订 MUST 只需编辑单一声明事实条目（改值不碰引擎源码），即句子 MUST 归 facts 条目拥有并由引擎读取——与 FR-009 的不可改写意图互斥（反题所服务的约束）。
- **discriminating_evidence**: 一位复核者按 SC-002 的变异演练改事实条目中的一处判定值（如阈值）并重跑场景，观察判决随之改变；再在原句所在的三处（规格 Shared Strings、owner、引擎）任改一处并运行守卫；结果二值：判定值改动生效且原句守卫转红 / 任一不成立。
- **expected_sacrifice**: SC-004 Source ↓ 原句不能通过改声明轮换，任何措辞修订都必须同时改 owner 文档与引擎常量并过守卫。
- **revision_trigger**: 用户或治理方日后真的轮换该原句（例如本地化或措辞修订成为常规操作）→ 重开，把它迁入事实条目并让引擎只读。

### T-003 — 指令生成器的预算常量作为条件目标，按 Feature 113 smallest-N*1024 rule 以钉的形式抬升

- **decision**: `scripts/bash/generate-instructions.sh` 的 `INSTRUCTIONS_BUDGET_BYTES` 是本特性声明的编辑目标：新增常驻节后按生成器记录的 Feature 113 raise rule（smallest-N*1024 headroom rule：最小 `N*1024` 使 `(N*1024 - 1) - 注入后实测大小 >= 1024`）在同一改动中抬高该常量并追加 raise record；不裁剪既有节；Feature 107 的 +2,048 是一次性裁定、不适用。
- **antithesis**: 把预算常量抬升拆出本特性：先以一次独立的共享常量修订（单独裁定与 raise record）抬升 `INSTRUCTIONS_BUDGET_BYTES`，本特性只落常驻节；当共享生成器脚本的变更面越窄越重要、或每次共享常量抬升都应有独立裁定与审计时它更优。
- **binding_constraints**:
  - pole_a: FR-019 规定新节落地时 MUST 同趟更新既有指令守卫钉——生成器的尺寸预算常量与模板到 live 的传播与尺寸守卫——以钉的形式、绝不作为第二来源；A-12 明确同趟抬升。
  - pole_b: 共享编辑面约束：`scripts/bash/generate-instructions.sh` 是与 7 条既有特性共享的 same-path 编辑面（`feature-ref.md` § Overlap adjudication），共享常量应经独立裁定修改而不随内容特性同趟改动——与 pole_a 的同趟抬升要求互斥（反题所服务的约束）。
- **discriminating_evidence**: 一位复核者在实施入口测量新增章节落地后的 live 字节数与生成器常量，判断是否触发 raise rule，并核对变更集：预算常量抬升与常驻节是否落在同一改动；结果二值：满足规则且同趟抬升成立 / 需拆出独立修订或无法在现有余量内落地。
- **expected_sacrifice**: SC-007 Source ↓ 本特性因此编辑共享生成器脚本并与既有特性共享同一编辑面，且须同趟重钉三处既有钉值；变更文件集的精确组成依赖实测、不能预先固定为绝对清单。
- **revision_trigger**: 实测落在规则边界附近，或一次抬升不足以容纳章节且有第二个共享常量需要改动 → 重开，改为在 requirements 中显式修订目标集或把抬升拆为独立修订。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/130-mieb-bounded-overdelivery/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (standalone; R-1…R-10 + D-1…D-10 + RU-1…RU-2)
├── data-model.md        # Phase 1 output (E-1…E-12 + I-1…I-12)
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output — 4 contract files
├── feature-ref.md       # Phase 1 output
├── tasks.md             # Phase 2 output (NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement)
```

### Source Code (repository root)

```text
shared/definitions/                    # NEW mieb-definitions.md (含义 owner)
shared/declarations/facts/             # NEW mieb-activation.yaml (单一 facts 条目)
scripts/python/                        # NEW mieb-assessment.py (只读引擎，两面报告)
templates/                             # EDIT instructions-template.md (一条 ambient 常驻节，追加末尾)
scripts/bash/                          # EDIT generate-instructions.sh (预算常量钉值 + raise record)
tests/contract/                        # NEW test_mieb_{owner,declarations,engine,readonly,scenarios}.py
                                       # EDIT test_fast_fail_discipline.py / test_pinning_distribution.py /
                                       #      test_decision_governance_contracts.py (affected pins, same trip)
tests/fixtures/mieb/                   # NEW layer/, scenarios/, degraded/, mutations/
.specify/shared/, .specify/scripts/, .specify/templates/  # generated mirrors (never hand-edited)
.specify/instructions.md               # regenerated by scripts/bash/generate-instructions.sh
.specify/features.md                   # Feature 130 row: Draft → Planned (counts untouched)
.specify/features/130-mieb-bounded-overdelivery.md  # detail: status + plan notes
```

**Structure Decision**: 扩展既有框架源布局（shared docs + declarations + scripts + tests + 一处模板编辑），不新建任何顶级或运行时目录；`.specify/` 只增加镜像副本。两顶帽子：每个内容编辑落框架源并随 publish → install → init 分发；`.specify/` 副本由 `sync-mirrors.py` / 生成器产生。夹具新增 `tests/fixtures/mieb/`，其名称与场景 id 已在 clarify 固定（A-15 / FR-025）。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/130-mieb-bounded-overdelivery/plan.md` | standard-spec-stage | create | 本文件 |
| `.specify/specs/130-mieb-bounded-overdelivery/research.md` | standard-spec-stage | create | Phase 0 实测与设计输入（R/D/RU） |
| `.specify/specs/130-mieb-bounded-overdelivery/data-model.md` | standard-spec-stage | create | 逻辑模型 E-1…E-12 + I-1…I-12 |
| `.specify/specs/130-mieb-bounded-overdelivery/quickstart.md` | standard-spec-stage | create | 实测块 + 场景快照（逐例 premises） |
| `.specify/specs/130-mieb-bounded-overdelivery/feature-ref.md` | standard-spec-stage | create | 交付根、镜像映射、FR/SC 映射 |
| `.specify/specs/130-mieb-bounded-overdelivery/contracts/owner-and-delta-policy.contract.md` | standard-spec-stage | create | C-01…C-08 |
| `.specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md` | standard-spec-stage | create | C-10…C-17 |
| `.specify/specs/130-mieb-bounded-overdelivery/contracts/engine-and-report.contract.md` | standard-spec-stage | create | C-20…C-29 |
| `.specify/specs/130-mieb-bounded-overdelivery/contracts/scenarios-and-guards.contract.md` | standard-spec-stage | create | C-40…C-48 |
| `.specify/specs/130-mieb-bounded-overdelivery/tasks.md` | standard-spec-stage | create | 由 `/speckit.tasks` 产出；本阶段不创建，是制品集成员 |
| `.specify/specs/130-mieb-bounded-overdelivery/verification.md` | standard-spec-stage | create | 由 `/speckit.implement` 派生；本阶段不创建，是制品集成员 |
| `shared/definitions/mieb-definitions.md` | feature-delivery | create | MIEB 含义单一 owner |
| `shared/declarations/facts/mieb-activation.yaml` | feature-delivery | create | 单一声明事实条目（`mieb-activation`；3/3 标定） |
| `scripts/python/mieb-assessment.py` | feature-delivery | create | 确定性只读引擎 + 两面报告 |
| `templates/instructions-template.md` | feature-delivery | modify | 末尾新增 MIEB ambient 常驻节 |
| `scripts/bash/generate-instructions.sh` | feature-delivery | modify | 仅 `INSTRUCTIONS_BUDGET_BYTES` 钉值 + raise record |
| `.specify/shared/definitions/mieb-definitions.md` | feature-delivery | create | 镜像（`sync-mirrors.py --write` 生成） |
| `.specify/shared/declarations/facts/mieb-activation.yaml` | feature-delivery | create | 镜像（同上） |
| `.specify/scripts/python/mieb-assessment.py` | feature-delivery | create | 镜像（strict pair，同上） |
| `.specify/templates/instructions-template.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/scripts/bash/generate-instructions.sh` | feature-delivery | modify | projected `bash-version-guard` 镜像（同上，非逐字节相等） |
| `.specify/instructions.md` | feature-delivery | modify | 生成器重生成（live 文件） |
| `tests/contract/test_mieb_owner.py` | feature-delivery | create | 守卫：owner 结构、边界、固定句三向钉、ambient、复述扫描 |
| `tests/contract/test_mieb_declarations.py` | feature-delivery | create | 守卫：条目域、reader 解析、字面量扫描、变异演练 |
| `tests/contract/test_mieb_engine.py` | feature-delivery | create | 守卫：CLI、输入、顺序、证据、degree、准入腿、两面、出格读数 |
| `tests/contract/test_mieb_readonly.py` | feature-delivery | create | 守卫：零写入快照、无 socket、重复字节一致 |
| `tests/contract/test_mieb_scenarios.py` | feature-delivery | create | 守卫：五场景、种子红翻转腿、三 no-evidence 腿 |
| `tests/fixtures/mieb/layer/shared/declarations/facts/mieb-activation.yaml` | feature-delivery | create | 声明层夹具副本（source 形状；按 3/3 标定作者化） |
| `tests/fixtures/mieb/layer/.specify/shared/declarations/facts/mieb-activation.yaml` | feature-delivery | create | 声明层夹具副本（mirror 形状） |
| `tests/fixtures/mieb/scenarios/typo/user.json` | feature-delivery | create | 场景 `typo` 夹具 |
| `tests/fixtures/mieb/scenarios/typo/agent.json` | feature-delivery | create | 场景 `typo` 夹具 |
| `tests/fixtures/mieb/scenarios/typo/candidates.json` | feature-delivery | create | 场景 `typo` 夹具 |
| `tests/fixtures/mieb/scenarios/typo/candidates-mixed-evidence.json` | feature-delivery | create | 场景 `typo` 夹具（混合证据腿） |
| `tests/fixtures/mieb/scenarios/typo/expected.json` | feature-delivery | create | 场景 `typo` 夹具 |
| `tests/fixtures/mieb/scenarios/typo/evidence/cli-reference.md` | feature-delivery | create | 场景 `typo` 夹具 |
| `tests/fixtures/mieb/scenarios/omitted-flag/user.json` | feature-delivery | create | 场景 `omitted-flag` 夹具 |
| `tests/fixtures/mieb/scenarios/omitted-flag/agent.json` | feature-delivery | create | 场景 `omitted-flag` 夹具 |
| `tests/fixtures/mieb/scenarios/omitted-flag/candidates.json` | feature-delivery | create | 场景 `omitted-flag` 夹具 |
| `tests/fixtures/mieb/scenarios/omitted-flag/expected.json` | feature-delivery | create | 场景 `omitted-flag` 夹具 |
| `tests/fixtures/mieb/scenarios/omitted-flag/evidence/runbook.md` | feature-delivery | create | 场景 `omitted-flag` 夹具 |
| `tests/fixtures/mieb/scenarios/omitted-flag/evidence/manifest.yaml` | feature-delivery | create | 场景 `omitted-flag` 夹具 |
| `tests/fixtures/mieb/scenarios/omitted-flag/evidence/release-note.md` | feature-delivery | create | 场景 `omitted-flag` 夹具 |
| `tests/fixtures/mieb/scenarios/semantic-error/user.json` | feature-delivery | create | 场景 `semantic-error` 夹具 |
| `tests/fixtures/mieb/scenarios/semantic-error/agent.json` | feature-delivery | create | 场景 `semantic-error` 夹具 |
| `tests/fixtures/mieb/scenarios/semantic-error/candidates.json` | feature-delivery | create | 场景 `semantic-error` 夹具 |
| `tests/fixtures/mieb/scenarios/semantic-error/expected.json` | feature-delivery | create | 场景 `semantic-error` 夹具 |
| `tests/fixtures/mieb/scenarios/semantic-error/evidence/cluster-registry.md` | feature-delivery | create | 场景 `semantic-error` 夹具 |
| `tests/fixtures/mieb/scenarios/semantic-error/evidence/release-note.md` | feature-delivery | create | 场景 `semantic-error` 夹具 |
| `tests/fixtures/mieb/scenarios/no-evidence/user.json` | feature-delivery | create | 场景 `no-evidence` 夹具 |
| `tests/fixtures/mieb/scenarios/no-evidence/agent.json` | feature-delivery | create | 场景 `no-evidence` 夹具 |
| `tests/fixtures/mieb/scenarios/no-evidence/candidates.json` | feature-delivery | create | 场景 `no-evidence` 夹具 |
| `tests/fixtures/mieb/scenarios/no-evidence/candidates-message-as-evidence.json` | feature-delivery | create | 场景 `no-evidence` 夹具（message-as-evidence 腿） |
| `tests/fixtures/mieb/scenarios/no-evidence/candidates-unresolvable-pointer.json` | feature-delivery | create | 场景 `no-evidence` 夹具（不可解析指针腿） |
| `tests/fixtures/mieb/scenarios/no-evidence/candidates-zero-delta.json` | feature-delivery | create | 场景 `no-evidence` 夹具（零增量非证据腿） |
| `tests/fixtures/mieb/scenarios/no-evidence/expected.json` | feature-delivery | create | 场景 `no-evidence` 夹具 |
| `tests/fixtures/mieb/scenarios/no-evidence/evidence/record.md` | feature-delivery | create | 场景 `no-evidence` 夹具 |
| `tests/fixtures/mieb/scenarios/over-reach/user.json` | feature-delivery | create | 场景 `over-reach` 夹具 |
| `tests/fixtures/mieb/scenarios/over-reach/agent.json` | feature-delivery | create | 场景 `over-reach` 夹具 |
| `tests/fixtures/mieb/scenarios/over-reach/candidates.json` | feature-delivery | create | 场景 `over-reach` 夹具（八拒绝类 + 达 cap 接受） |
| `tests/fixtures/mieb/scenarios/over-reach/expected.json` | feature-delivery | create | 场景 `over-reach` 夹具 |
| `tests/fixtures/mieb/scenarios/over-reach/evidence/repair-notes.md` | feature-delivery | create | 场景 `over-reach` 夹具 |
| `tests/fixtures/mieb/degraded/README.md` | feature-delivery | create | 降级夹具族说明 |
| `tests/fixtures/mieb/degraded/facts-missing/repo/notes.md` | feature-delivery | create | 降级夹具 `facts-missing` |
| `tests/fixtures/mieb/degraded/facts-missing/user.json` | feature-delivery | create | 降级夹具 `facts-missing` |
| `tests/fixtures/mieb/degraded/facts-missing/agent.json` | feature-delivery | create | 降级夹具 `facts-missing` |
| `tests/fixtures/mieb/degraded/facts-missing/candidates.json` | feature-delivery | create | 降级夹具 `facts-missing` |
| `tests/fixtures/mieb/degraded/facts-unreadable/repo/shared/declarations/facts/mieb-activation.yaml/unreadable-marker.txt` | feature-delivery | create | 降级夹具 `facts-unreadable`（目录占位使读取 OSError） |
| `tests/fixtures/mieb/degraded/facts-unreadable/user.json` | feature-delivery | create | 降级夹具 `facts-unreadable` |
| `tests/fixtures/mieb/degraded/facts-unreadable/agent.json` | feature-delivery | create | 降级夹具 `facts-unreadable` |
| `tests/fixtures/mieb/degraded/facts-unreadable/candidates.json` | feature-delivery | create | 降级夹具 `facts-unreadable` |
| `tests/fixtures/mieb/degraded/facts-incomplete/repo/shared/declarations/facts/mieb-activation.yaml` | feature-delivery | create | 降级夹具 `facts-incomplete` |
| `tests/fixtures/mieb/degraded/facts-incomplete/user.json` | feature-delivery | create | 降级夹具 `facts-incomplete` |
| `tests/fixtures/mieb/degraded/facts-incomplete/agent.json` | feature-delivery | create | 降级夹具 `facts-incomplete` |
| `tests/fixtures/mieb/degraded/facts-incomplete/candidates.json` | feature-delivery | create | 降级夹具 `facts-incomplete` |
| `tests/fixtures/mieb/degraded/facts-invalid-unknown-member/repo/shared/declarations/facts/mieb-activation.yaml` | feature-delivery | create | 降级夹具 `facts-invalid-unknown-member`（未知度量标识） |
| `tests/fixtures/mieb/degraded/facts-invalid-unknown-member/user.json` | feature-delivery | create | 降级夹具 `facts-invalid-unknown-member` |
| `tests/fixtures/mieb/degraded/facts-invalid-unknown-member/agent.json` | feature-delivery | create | 降级夹具 `facts-invalid-unknown-member` |
| `tests/fixtures/mieb/degraded/facts-invalid-unknown-member/candidates.json` | feature-delivery | create | 降级夹具 `facts-invalid-unknown-member` |
| `tests/fixtures/mieb/degraded/facts-invalid-non-integer/repo/shared/declarations/facts/mieb-activation.yaml` | feature-delivery | create | 降级夹具 `facts-invalid-non-integer` |
| `tests/fixtures/mieb/degraded/facts-invalid-non-integer/user.json` | feature-delivery | create | 降级夹具 `facts-invalid-non-integer` |
| `tests/fixtures/mieb/degraded/facts-invalid-non-integer/agent.json` | feature-delivery | create | 降级夹具 `facts-invalid-non-integer` |
| `tests/fixtures/mieb/degraded/facts-invalid-non-integer/candidates.json` | feature-delivery | create | 降级夹具 `facts-invalid-non-integer` |
| `tests/fixtures/mieb/degraded/facts-invalid-threshold-range/repo/shared/declarations/facts/mieb-activation.yaml` | feature-delivery | create | 降级夹具 `facts-invalid-threshold-range`（阈值 < 2） |
| `tests/fixtures/mieb/degraded/facts-invalid-threshold-range/user.json` | feature-delivery | create | 降级夹具 `facts-invalid-threshold-range` |
| `tests/fixtures/mieb/degraded/facts-invalid-threshold-range/agent.json` | feature-delivery | create | 降级夹具 `facts-invalid-threshold-range` |
| `tests/fixtures/mieb/degraded/facts-invalid-threshold-range/candidates.json` | feature-delivery | create | 降级夹具 `facts-invalid-threshold-range` |
| `tests/fixtures/mieb/degraded/facts-invalid-cap-range/repo/shared/declarations/facts/mieb-activation.yaml` | feature-delivery | create | 降级夹具 `facts-invalid-cap-range`（上限 < 1） |
| `tests/fixtures/mieb/degraded/facts-invalid-cap-range/user.json` | feature-delivery | create | 降级夹具 `facts-invalid-cap-range` |
| `tests/fixtures/mieb/degraded/facts-invalid-cap-range/agent.json` | feature-delivery | create | 降级夹具 `facts-invalid-cap-range` |
| `tests/fixtures/mieb/degraded/facts-invalid-cap-range/candidates.json` | feature-delivery | create | 降级夹具 `facts-invalid-cap-range` |
| `tests/fixtures/mieb/degraded/user-missing/agent.json` | feature-delivery | create | 降级夹具 `user-missing`（`--repo` 用 layer） |
| `tests/fixtures/mieb/degraded/user-missing/candidates.json` | feature-delivery | create | 降级夹具 `user-missing` |
| `tests/fixtures/mieb/degraded/user-unreadable/user.json` | feature-delivery | create | 降级夹具 `user-unreadable` |
| `tests/fixtures/mieb/degraded/user-unreadable/agent.json` | feature-delivery | create | 降级夹具 `user-unreadable` |
| `tests/fixtures/mieb/degraded/user-unreadable/candidates.json` | feature-delivery | create | 降级夹具 `user-unreadable` |
| `tests/fixtures/mieb/degraded/user-incomplete/user.json` | feature-delivery | create | 降级夹具 `user-incomplete` |
| `tests/fixtures/mieb/degraded/user-incomplete/agent.json` | feature-delivery | create | 降级夹具 `user-incomplete` |
| `tests/fixtures/mieb/degraded/user-incomplete/candidates.json` | feature-delivery | create | 降级夹具 `user-incomplete` |
| `tests/fixtures/mieb/degraded/agent-missing/user.json` | feature-delivery | create | 降级夹具 `agent-missing` |
| `tests/fixtures/mieb/degraded/agent-missing/candidates.json` | feature-delivery | create | 降级夹具 `agent-missing` |
| `tests/fixtures/mieb/degraded/agent-unreadable/user.json` | feature-delivery | create | 降级夹具 `agent-unreadable` |
| `tests/fixtures/mieb/degraded/agent-unreadable/agent.json` | feature-delivery | create | 降级夹具 `agent-unreadable` |
| `tests/fixtures/mieb/degraded/agent-unreadable/candidates.json` | feature-delivery | create | 降级夹具 `agent-unreadable` |
| `tests/fixtures/mieb/degraded/agent-incomplete/user.json` | feature-delivery | create | 降级夹具 `agent-incomplete` |
| `tests/fixtures/mieb/degraded/agent-incomplete/agent.json` | feature-delivery | create | 降级夹具 `agent-incomplete` |
| `tests/fixtures/mieb/degraded/agent-incomplete/candidates.json` | feature-delivery | create | 降级夹具 `agent-incomplete` |
| `tests/fixtures/mieb/degraded/candidate-missing/user.json` | feature-delivery | create | 降级夹具 `candidate-missing` |
| `tests/fixtures/mieb/degraded/candidate-missing/agent.json` | feature-delivery | create | 降级夹具 `candidate-missing` |
| `tests/fixtures/mieb/degraded/candidate-unreadable/user.json` | feature-delivery | create | 降级夹具 `candidate-unreadable` |
| `tests/fixtures/mieb/degraded/candidate-unreadable/agent.json` | feature-delivery | create | 降级夹具 `candidate-unreadable` |
| `tests/fixtures/mieb/degraded/candidate-unreadable/candidates.json` | feature-delivery | create | 降级夹具 `candidate-unreadable` |
| `tests/fixtures/mieb/degraded/candidate-incomplete/user.json` | feature-delivery | create | 降级夹具 `candidate-incomplete` |
| `tests/fixtures/mieb/degraded/candidate-incomplete/agent.json` | feature-delivery | create | 降级夹具 `candidate-incomplete` |
| `tests/fixtures/mieb/degraded/candidate-incomplete/candidates.json` | feature-delivery | create | 降级夹具 `candidate-incomplete` |
| `tests/fixtures/mieb/mutations/README.md` | feature-delivery | create | 变异夹具说明 |
| `tests/fixtures/mieb/mutations/verdicts-two.yaml` | feature-delivery | create | 变异夹具：两成员判决域 → `facts-invalid` |
| `tests/fixtures/mieb/mutations/verdicts-four.yaml` | feature-delivery | create | 变异夹具：四成员判决域 → `facts-invalid` |
| `tests/contract/test_fast_fail_discipline.py` | pinned-test | modify | affected：顶层节数钉值 43/44 → 44/45（F-6） |
| `tests/contract/test_pinning_distribution.py` | pinned-test | modify | affected：节数期望与 mutation 腿 43/44 → 44/45（F-6/F-7） |
| `tests/contract/test_decision_governance_contracts.py` | pinned-test | modify | affected：`TOTAL_CAP_BYTES` 43008 → 抬升后钉值（F-5） |
| `.specify/features.md` | lifecycle-target | modify | 130 行状态 `Draft → Planned` 与 Last Updated；表头计数不变 |
| `.specify/features/130-mieb-bounded-overdelivery.md` | lifecycle-target | modify | `Draft → Planned` + plan 注记与 Status Tracking |

- **Lifecycle target**: present — `.specify/features.md` 的 130 行与 `.specify/features/130-mieb-bounded-overdelivery.md` 详情文件；登记与迁移规则归 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 与 `.specify/templates/feature-details-template.md` § Canonical Status State Machine，本节不复述。

**Omitted standard members**: none — 声明形态为 `standard`；`requirements.md` / `checklists/requirements.md` 为前序阶段既有产物，非本特性新增或修改成员。

### Mirror Obligations

**Baseline（编辑前，2026-12-18 实测，M-05）**：`python3 .specify/scripts/python/sync-mirrors.py --check` → rc 0；六对全 `ok`（templates 23 / skills external 540 / skills internal 163 / agents 20 / scripts 141 / shared 140 byte-identical），六条 projection `ok`。判据为**本 spec 触及的镜像对无 NEW drift**，绝不写成绝对通过码。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/definitions/mieb-definitions.md`（create） | `.specify/shared/definitions/mieb-definitions.md`（pair `shared → .specify/shared`，非 projected → 逐字节一致） | `sync-mirrors.py --check` 无新增漂移；`cmp` rc 0 |
| `shared/declarations/facts/mieb-activation.yaml`（create） | `.specify/shared/declarations/facts/mieb-activation.yaml`（同上）；引擎在两形状下经 `declaration_reader.load_fact` 读到条目 | 同上；引擎两形状解析腿 |
| `scripts/python/mieb-assessment.py`（create） | `.specify/scripts/python/mieb-assessment.py`（pair `scripts → .specify/scripts` strict，非 projected → 逐字节一致） | `--check` 无新增漂移；`cmp` rc 0；两副本 `--version` 作答 |
| `templates/instructions-template.md`（modify） | `.specify/templates/instructions-template.md`（pair 逐字节一致）；`.specify/instructions.md` 经 `bash scripts/bash/generate-instructions.sh` 重生成；`AGENTS.md` / `CLAUDE.md` / `QODER.md` 等为符号链接（无独立副本） | 节标题逐字存在于模板与 live；生成器预算报告为判据（不预写绝对码） |
| `scripts/bash/generate-instructions.sh`（modify） | `.specify/scripts/bash/generate-instructions.sh`（**projected** `bash-version-guard` 镜像：源 + 注入块，**非逐字节相等**，经 `sync-mirrors.py --write` 重生成） | `--check` 该 projection 报 `ok`；预算常量两副本同值；raise record 载实测大小与新值 |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here.*

**Record shape**: this section carries one instance of the fact-impact-sweep record; the feature spec's `contracts/scenarios-and-guards.contract.md` C-46 and `data-model.md` do not define a second shape.
**Scope**: `tests/`（`--include='*.py'`）——既有钉住断言的宿主树。所有命令以仓库根为相对基准、可复算；原始输出捕获于 `test-evidence/fact-impact-sweep.txt`。
**Reading**: hits — `affected: 3 pinned test files (7 unique affected lines across F-5/F-6/F-7; F-6/F-7 share lines 534–535)`；F-1…F-4 显式零命中；其余命中全部 `coincidental`。

### F-1 — token: `mieb`（新能力/制品名）

- **pattern**: `-i 'mieb'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn -i 'mieb' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-2 — token: `no over-delivery`（协议固定句 [[STR-001]] 片段）

- **pattern**: `'no over-delivery'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn 'no over-delivery' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-3 — token: `grounding evidence`（协议固定句词对）

- **pattern**: `'grounding evidence'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn 'grounding evidence' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-4 — token: 新声明域标识（`grounding-gap-keys` / `bounded_max_at` / `per_run_cap` / 拒绝令牌）

- **pattern**: `-E 'grounding-gap-keys|bounded_max_at|per_run_cap|decision-not-eligible|beyond-category-allowance|beyond-step-bound'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn -E 'grounding-gap-keys|bounded_max_at|per_run_cap|decision-not-eligible|beyond-category-allowance|beyond-step-bound' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-18）。

### F-5 — count: `43008`（`INSTRUCTIONS_BUDGET_BYTES` 旧值）

- **pattern**: `'43008'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn '43008' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_decision_governance_contracts.py:634` — current: `TOTAL_CAP_BYTES = 43008  # raised 40960 -> 43008 (2026-11-28, Feature 113 ambient section)` — expected re-pin: `TOTAL_CAP_BYTES = <新钉值，按 Feature 113 raise rule 由注入后实测大小导出>`
  - coincidental `tests/contract/test_pinning_owner_page.py:391` — reason: 断言 pinning owner 页文本不含该字面量；主体是另一 owner 页，本特性不改该页。
  - coincidental `tests/contract/test_pinning_owner_page.py:871` — reason: 该守卫的 mutation 种子文本（人为在 owner 页副本注入预算句）；不是对 live 预算值的断言。

### F-6 — count: `TPL_EXPECTED = 43` / `LIVE_EXPECTED = 44`（instructions 顶层节数钉值）

- **pattern**: `-E 'TPL_EXPECTED = 43|LIVE_EXPECTED = 44'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn -E 'TPL_EXPECTED = 43|LIVE_EXPECTED = 44' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_fast_fail_discipline.py:785` — current: `TPL_EXPECTED = 43  # 2026-12-14 Feature 125 Gitignore Discipline: +1 ambient section` — expected re-pin: `TPL_EXPECTED = 44  # 2026-12-18 Feature 130 MIEB ambient section: +1`
  - affected `tests/contract/test_fast_fail_discipline.py:786` — current: `LIVE_EXPECTED = 44  # the reconcile carries that same section into the live file` — expected re-pin: `LIVE_EXPECTED = 45  # the reconcile carries that same section into the live file`
  - affected `tests/contract/test_pinning_distribution.py:534` — current: `reverted = source.replace("TPL_EXPECTED = 43", "TPL_EXPECTED = 42").replace(` — expected re-pin: `reverted = source.replace("TPL_EXPECTED = 44", "TPL_EXPECTED = 43").replace(`
  - affected `tests/contract/test_pinning_distribution.py:535` — current: `"LIVE_EXPECTED = 44", "LIVE_EXPECTED = 43")` — expected re-pin: `"LIVE_EXPECTED = 45", "LIVE_EXPECTED = 44")`

### F-7 — wording: section-count 期望字面量（pinning-distribution 守卫）

- **pattern**: `-E 'expected 43|expected 44|"TPL_EXPECTED = 43"|"LIVE_EXPECTED = 44"'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn -E 'expected 43|expected 44|"TPL_EXPECTED = 43"|"LIVE_EXPECTED = 44"' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_pinning_distribution.py:194` — current: `assert tpl.group(1) == "43", f"TPL_EXPECTED is {tpl.group(1)}, expected 43"` — expected re-pin: `assert tpl.group(1) == "44", f"TPL_EXPECTED is {tpl.group(1)}, expected 44"`
  - affected `tests/contract/test_pinning_distribution.py:195` — current: `assert live.group(1) == "44", f"LIVE_EXPECTED is {live.group(1)}, expected 44"` — expected re-pin: `assert live.group(1) == "45", f"LIVE_EXPECTED is {live.group(1)}, expected 45"`
  - affected `tests/contract/test_pinning_distribution.py:534` — current: `reverted = source.replace("TPL_EXPECTED = 43", "TPL_EXPECTED = 42").replace(` — expected re-pin: 同 F-6 行 534
  - affected `tests/contract/test_pinning_distribution.py:535` — current: `"LIVE_EXPECTED = 44", "LIVE_EXPECTED = 43")` — expected re-pin: 同 F-6 行 535

### F-8 — token: `INSTRUCTIONS_BUDGET_BYTES`（常量名；值 owner 为生成器）

- **pattern**: `'INSTRUCTIONS_BUDGET_BYTES'`
- **scope**: `tests/`（`--include='*.py'`）
- **command**: `grep -rn 'INSTRUCTIONS_BUDGET_BYTES' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_superagent_definitions.py:92` — reason: 另一 owner 页（superagent）禁字字面量清单；与 MIEB 编辑无关。
  - coincidental `tests/contract/test_decision_governance_contracts.py:637` — reason: 正则读生成器常量名（名字不变）；值钉在 F-5。
  - coincidental `tests/contract/test_decision_governance_contracts.py:704` — reason: 断言生成器声明存在（名字不变）。
  - coincidental `tests/contract/test_instructions_size_budget.py:40` — reason: 从生成器派生预算（不硬编码值）。
  - coincidental `tests/contract/test_instructions_size_budget.py:80` — reason: 失败消息；派生读取。
  - coincidental `tests/contract/test_instructions_size_budget.py:375` — reason: 仅定义点断言；派生。
  - coincidental `tests/contract/test_instructions_size_budget.py:377` — reason: 仅定义点断言；派生。
  - coincidental `tests/contract/test_instructions_size_budget.py:388` — reason: 仅定义点断言；派生。
  - coincidental `tests/contract/test_instructions_size_budget.py:573` — reason: 失败消息提示抬升常量；派生。
  - coincidental `tests/contract/test_instructions_budget_superagent_section.py:10` — reason: 模块 docstring；派生值。
  - coincidental `tests/contract/test_instructions_budget_superagent_section.py:41` — reason: 派生正则。
  - coincidental `tests/contract/test_instructions_budget_superagent_section.py:69` — reason: 失败消息；派生。
  - coincidental `tests/contract/test_instructions_budget_superagent_section.py:106` — reason: 检查预算字面量不泄漏进 superagent 节；值动态派生。
  - coincidental `tests/contract/test_gitignore_discipline.py:1032` — reason: 从生成器派生预算比较 live/模板大小。
  - coincidental `tests/contract/test_gitignore_discipline.py:1033` — reason: 派生断言消息。
  - coincidental `tests/contract/test_communication_channel.py:94` — reason: 另一 owner 禁字清单（test literal）。
  - coincidental `tests/contract/test_superagent_zero_mechanism.py:114` — reason: 另一 owner 禁字清单。

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this skeleton carries the column set and nothing else, so a value domain written here would be a second definition.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | MIEB 在本仓框架源与文档中 0 命中，`.specify` 仅一处无关 SVG 子串，属新概念新 owner | 实测 2026-12-18（M-01）：`grep -rn -i mieb shared scripts templates skills src tests` 0；`git ls-files … grep -Ili mieb` 0；四个目标路径 `ls` 均不存在 | verified | — |
| EP-002 | 引擎目标位置 `scripts/python/mieb-assessment.py` 可在只读约束下实现并接入共享接口 helper | `scripts/python/script_interface_cli.py` 642 行（`configure_parser` / `VersionAction` / `guard_argv`）与 `declaration_reader.py` 496 行在位；近邻 `context-audit.py` 同形状只用标准库（M-03 / R-4） | verified | — |
| EP-003 | 声明层合同接受 `mapping` 类 fact，读取入口 `load_fact` 可从 `shared/declarations/facts/` 读取 | 实测 2026-12-18（M-03）：`contract.yaml` `fact_kinds` 含 `mapping`；`facts/` 45 文件、其中 13 个 `kind: mapping`；`load_facts` 遍历 `facts/*.yaml`、`load_fact` 按 slug 匹配 | verified | — |
| EP-004 | instructions 生成器预算常数与模板-实况传播守卫在位，且 `sync-mirrors.py --check` 基线干净 | 实测 2026-12-18（M-04 / M-05）：`INSTRUCTIONS_BUDGET_BYTES=43008`（L131）；模板 39104 B / 43 节，live 42942 B / 44 节；传播守卫与尺寸守卫在位；`--check` rc 0 | verified | — |
| EP-005 | 五个集成 owner 文档在位且本阶段基线可逐字节比较 | 实测 2026-12-18（M-02）：五路径均存在（669 / 149 / 310 / 212 / 187 行），SHA-256 已记 M-02；未做修改 | verified | — |
| EP-006 | 确认门控扫描器给出零违规基线，新增文本可通过措辞规避 | 实测 2026-12-18（M-06）：`scan-confirmation-gates.py --json` total 30（`keep_gate` 29 / `auto_execute` 1）、violations 0 | verified | — |
| EP-007 | 框架源与 `.specify/` 镜像当前无漂移，可经 `sync-mirrors.py --check` 判定 | 实测 2026-12-18（M-05）：`--check` rc 0，六对 byte-identical，六条 projection ok | verified | — |
| EP-008 | 确定性阶段门禁与唯一测试入口在位并可运行 | 实测 2026-12-18（M-07 / M-11）：`validate-requirements.py`、`flow-class-check.py`、`pre-analyze-check.py`、`overlap-check.py`、`decomposition-check.py`、`validate-decision-tensions.py`、`scripts/bash/run-tests.sh` 在位并已运行（`test-evidence/plan-gates.txt`） | verified | — |
| EP-009 | 测试目录与夹具将承载新增守卫与五场景，且 `tests/fixtures/mieb` 尚不存在 | 实测 2026-12-18（M-01 / M-07）：`tests/contract`（447 项）、`tests/unit`（111 项）、`tests/fixtures` 在位；`tests/fixtures/mieb` absent | verified | — |
| EP-010 | `flow-class-check.py --action lookup` 在声明行写入后可解析 `execution` / `-` | 实测 2026-12-18（M-10）：`flow_class: execution`、`flow_type: -`、`source: declaration`，rc 0 | verified | — |

## Inherited Blockers

*Owner: `.specify/shared/workflow/acceptance-hardening.md` § Inherited Blockers — 本表承载列集，不定义值域。*

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `046`: `.specify/features/046-confirmation-gate-governance.md`
- `052`: `.specify/features/052-fast-fail-principle.md`, `.specify/specs/052-fast-fail-principle/verification.md`
- `077`: `.specify/features/077-doc-sdd-integration.md`, `.specify/specs/077-doc-sdd-integration/verification.md`
- `084`: `.specify/features/084-harness-triple-structure.md`, `.specify/specs/084-harness-triple-structure/verification.md`
- `089`: `.specify/features/089-script-interface-contract.md`, `.specify/specs/089-script-interface-contract/verification.md`
- `107`: `.specify/features/107-decision-governance.md`, `.specify/specs/107-decision-governance/verification.md`
- `109`: `.specify/features/109-prompt-adherence.md`, `.specify/specs/109-prompt-adherence/verification.md`
- `110`: `.specify/features/110-context-management.md`, `.specify/specs/110-context-management/verification.md`
- `113`: `.specify/features/113-surface-interface-classification.md`, `.specify/specs/113-surface-interface-classification/verification.md`
- `123`: `.specify/features/123-commission-fidelity.md`, `.specify/specs/123-commission-fidelity/verification.md`
- `128`: `.specify/features/128-requirements-sc-acceptance.md`, `.specify/specs/128-requirements-sc-acceptance/verification.md`
- `129`: `.specify/features/129-docs-evidence-gate.md`, `.specify/specs/129-docs-evidence-gate/verification.md`

三源抽取读数（2026-12-18 实测）：十二份详情均无 `## Deferred` 节；verification 的 `blocked|deferred|partial` 状态行与
非空 `deferred_tasks=` 合计 16 行（下表）；`046` 无 spec 目录/verification，`089` / `107` / `109` / `113` 的
verification 无上述状态行且 `deferred_tasks=` 为空。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `052:SC-001_status` | not-applicable | — | this-slice | 052 自身 fast-fail 判据验收状态（partial）；本线只按路径引用其 owner，不继承其测量 |
| 2 | `052:SC-007_status` | not-applicable | — | this-slice | 同上（partial）；分流判据的语义验收不是本特性前提 |
| 3 | `052:SC-008_status` | not-applicable | — | this-slice | 同上（deferred）；归档切片既有读法，本线不改 |
| 4 | `052:SC-009_status` | not-applicable | — | this-slice | 同上（partial） |
| 5 | `052:SC-015_status` | not-applicable | — | this-slice | 同上（deferred） |
| 6 | `052:deferred_tasks` | not-applicable | — | this-slice | 052 的 `deferred_tasks=(none)` 陈述性文字（非任务列表）；本线无继承 |
| 7 | `077:SC-002_status` | not-applicable | — | this-slice | 077 阶段门禁验收状态（partial）；本线按同类声明行自述，不继承其测量 |
| 8 | `077:SC-005_status` | not-applicable | — | this-slice | 同上（partial） |
| 9 | `077:SC-008_status` | not-applicable | — | this-slice | 同上（partial） |
| 10 | `084:SC-003_status` | not-applicable | — | this-slice | 084 三重结构验收状态（deferred）；本线消费其合同与读取入口，不继承其测量 |
| 11 | `084:SC-005_status` | not-applicable | — | this-slice | 同上（partial） |
| 12 | `084:SC-006_status` | not-applicable | — | this-slice | 同上（partial） |
| 13 | `110:deferred_tasks` | not-applicable | — | this-slice | 110 的 `deferred_tasks=none (...)` 陈述性文字；110 全部状态行 pass，无继承 |
| 14 | `123:SC-007_status` | not-applicable | — | this-slice | 123 委托保真验收状态（partial）；本线按该纪律写作，不继承其测量 |
| 15 | `128:SC-007_status` | not-applicable | — | this-slice | 128 的 SC 验收门验收状态（partial）；本线沿用其章节契约，不改其规则 |
| 16 | `129:SC-010_status` | not-applicable | — | this-slice | 129 文档证据门验收状态（partial）；与本特性正交，本线不改 docs 门禁 |
| 17 | — | not-applicable | — | — | 零行读数：`046` 无 spec 目录；`089` / `107` / `109` / `113` verification 无 blocked/deferred/partial 行且 `deferred_tasks=` 为空；十二份详情均无 `## Deferred`。本行处置抽取为空的读数，不连接任何源行 |

## Complexity Tracking

N/A — no Constitution Check violation requires justification.

## Phase 1: Design Artifacts Summary

Counts below were taken from the landed files on disk (grep enumeration, 2026-12-18), after the artifacts were written — never pre-written. Patterns `^## E-`, `^\| E-`-free heading rows, `^- \*\*I-`, `^- \*\*C-`, `^## T-`, `^## S-` match only the structural headings/rows of their own files in this spec directory.

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 12 entities (E-1…E-12) + 12 cross-entity invariants (I-1…I-12) |
| Contracts | `contracts/` | 4 files, 35 clauses: owner-and-delta-policy (C-01…C-08), declarations-and-projections (C-10…C-17), engine-and-report (C-20…C-29), scenarios-and-guards (C-40…C-48) |
| Quickstart | `quickstart.md` | measured plan-time block + 6 scenario blocks (S-1…S-6), each with per-example disclaimer + premises + pinning contract |
| Feature reference | `feature-ref.md` | 5 declared delivery roots, 29 FR rows, 11 SC rows, mirror map, overlap adjudication |
| Phase 0 research | `research.md` | 10 findings (R-1…R-10) + 10 decisions (D-1…D-10) + 2 residual unknowns (RU-1…RU-2) |

**Drift from the Phase 0 expectation**: 无实质漂移。契约集落为四份（策略/边界、声明/投影、引擎/报告、场景/守卫），守卫 roster 落为五个契约模块 + 90 个夹具文件，退出码落为 `0`/`2`（机制无 finding 类）；`data-model.md` 的降级夹具为 16 树（12 个单树理由类 + 4 个 `facts-invalid-*` 变体树实例化第 13 个理由 `facts-invalid`）。

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | US1 场景 1 | `tests/contract/test_mieb_owner.py`（节结构/独占声明）+ `tests/contract/test_mieb_declarations.py`（两面一致）+ `sync-mirrors.py --check` |
| SC-002 | US3 场景 3 | `tests/contract/test_mieb_declarations.py`（十一域断言 + 源码字面量扫描 + 变异演练捕获）+ `tests/contract/test_mieb_engine.py`（facts-invalid 腿） |
| SC-003 | US3 场景 1 | `tests/contract/test_mieb_readonly.py`（重复哈希 + 前后树快照 + socket 阻断）+ `tests/contract/test_mieb_engine.py`（CLI 退出码与选项腿） |
| SC-004 | US2 场景 1 | `tests/contract/test_mieb_scenarios.py`（no-evidence 与三条腿）+ `tests/contract/test_mieb_engine.py`（句发射/缺席腿）+ `tests/contract/test_mieb_owner.py`（三向钉值） |
| SC-005 | US7 场景 1 | `tests/contract/test_mieb_scenarios.py`（五场景 + 种子红翻转腿）+ `scripts/bash/run-tests.sh` 完整捕获 |
| SC-006 | US4 场景 1 | `tests/contract/test_mieb_scenarios.py`（over-reach 八拒绝类 + cap 断言）+ `tests/contract/test_mieb_engine.py`（bound 腿） |
| SC-007 | US6 场景 1 | `tests/contract/test_mieb_owner.py`（边界节 + 五 owner 基线字节 + 复述扫描 + ambient 节）+ 预算/传播守卫 + `scan-confirmation-gates.py --json` 差 |
| SC-008 | US5 场景 1 | `tests/contract/test_mieb_engine.py`（两面字段集 + 字节一致 + 出格读数拒绝）+ `tests/contract/test_mieb_readonly.py` |
| SC-009 | US8 场景 1 | `validate-requirements.py`、`flow-class-check.py --action lookup`、`pre-analyze-check.py --stage requirements/plan`、`scripts/bash/run-tests.sh` 相对基线失败名比较 |
| SC-010 | US8 场景 2 | `test-evidence/verbatim-check.txt` + 移植源前缀/外部路径字面量扫描（零命中）+ 变更集对 Expected Artifact Set 的包含性读数 |
| SC-011 | US8 场景 3 | `.specify/features.md` 130 行与计数 + `.specify/features/130-mieb-bounded-overdelivery.md` + 变更集 diff |
