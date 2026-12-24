# Implementation Plan: Efficiency Retrospective（效率回顾）

**Branch**: `139-efficiency-retrospective` | **Date**: 2026-12-24 | **Spec**: `.specify/specs/139-efficiency-retrospective/requirements.md`
**Requirement → Feature**: `139-efficiency-retrospective` → Feature 139 Efficiency Retrospective（效率回顾）
**Input**: Specification from `.specify/specs/139-efficiency-retrospective/requirements.md`
**Execution Record**: requested=24 / effective=1 / effective_reason=single-unit（plan 单执行体；内部同作者只读审计子代理不计写并发）

> **Concurrency obligation（执行义务，按指针抵达）**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This template restates none of their rules.

## Summary

把「SDD 效率回顾」落成一套可判定、可复算、可并发执行、可按证据分流的交付设计：在 `.specify/specs/139-efficiency-retrospective/` 下以 `retrospective/`（A 回顾记录）、`verdict/`（B 判决与分流记录）、`disposition/`（C 处置交付物 + 交付索引）三段落盘，门序固定 A → B → C；A 段包含 140 候选全量范围决策表（基线 26 纳入）、逐稳定键一元一件的机制记录 JSON（`<spec-dir-name>#M-NN` → `<spec-dir-name>__M-NN.json`）、证据缺口清单、历史线索独立复核记录与并发复核记录；B 段由 `routing.json` 承载按 requirements 封闭谓词可机械复算的三分支分流；C 段按分支产出与 `F_rep` 1:1 的维修需求集（一元一件 + 索引）与/或单份 dated 再审视报告（四节 + 断言—证据映射 + 可行性四值），未触发分支以固定占位显式标注 `not-triggered` + 原因。确定性闭合检查由新建只读脚本 `scripts/python/retrospective-closure-check.py`（strict 镜像）承担：运行时从 `requirements.md` 的唯一 owner 段落解析闭域与配对表（不携带第二份闭集常量），对 V-01…V-20 检查项产出 pass/block 与可留痕 JSON 证据。回顾本体按效率维度 `D1`–`D8`（超预算再按 spec 切片）并发只读复核、按稳定键顺序无关归并、冲突按有序优先序留痕。新规格子目录在 `shared/definitions/framework-map.md` 登记单行 client-neutral 条目并同步镜像，按 126 先例同趟重钉唯一既有守卫（135 的 framework-map 行数检查）；不新增平台/调度器/数据库/第二分类数据文件/评分系统/自动传输面，不改被回顾 spec 与其他 Feature 状态。

## Technical Context

**Language/Version**: Python `>=3.8`（`pyproject.toml` 既有 `requires-python`，实测 Python 3.11.11 可用）；shell/git 只读命令；不引入新语言。
**Primary Dependencies**: 仅 Python 标准库（`json`、`re`、`hashlib`、`argparse`、`pathlib`）+ 既有 `scripts/python/script_interface_cli.py`（`-h/--help`/`--version`/未声明选项拒绝的统一 helper）；取证只读消费既有存储与引擎（exec-quant、run-determination、measure、concurrency-check、context-audit、git）；镜像同步复用 `scripts/python/sync-mirrors.py`。零新增第三方依赖。
**Storage**: 文件系统、一元一件：A/B/C 产物在 `.specify/specs/139-efficiency-retrospective/{retrospective,verdict,disposition}/`；记录为 JSON/MD 文本（UTF-8）；无数据库、无缓存、无新运行时存储、无共享可变聚合文件；既有 `.specify/exec-quant/`、`.specify/session/`、`.specify/feedback/`、`.specify/retention/`、`.specify/evidence/`、各 spec `test-evidence/` 与 git 只读。
**Testing**: pytest 经唯一入口 `scripts/bash/run-tests.sh`（fast tier 默认排除 `slow`；定向 `--serial`/`--workers`，plan 阶段不运行测试套件、严禁 `--full`，E3 记 `not-run-docs-only`）；implement 阶段新增 `tests/contract/test_retrospective_closure_contract.py`（新脚本接口/检查项/域运行时所有权），同趟重钉 `tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows`；Tests Mode ON（宪法 IV，测试先行红→绿）。
**Target Platform**: POSIX/Linux 开发宿主（框架仓库 + `.specify/` 运行时投影 two hats）；脚本跨平台 Python 3.8+；离线、无网络。
**Project Type**: single（框架源 `scripts/`、`shared/`、`tests/` + 同仓 `.specify/` 客户端投影 + 规格子树 dated 交付物）。
**Performance Goals**: 无吞吐指标；确定性/可复算优先（同输入同 findings/decision、归并与完成顺序无关、零网络、脚本只读）；不设虚构耗时/令牌目标。
**Constraints**: 闭域与谓词唯一 owner 为 `requirements.md`（plan/contracts/data-model 只引用、不复制枚举；脚本运行时解析 owner）；不新增运行时平台/调度器/第二分类数据文件/数据库/评分系统/自动传输面；历史 dated 记录只读不回改；唯一写工作区为本线 worktree（主仓仅授权状态脊只读引用）；不 push/切分支/建删 worktree；脚本接口契约；strict 镜像对逐字节一致；新目录种类登记 `shared/definitions/framework-map.md` 且仅重钉 1 个既有测试节点；临时物仅走已忽略 `.specify/.tmp/`。
**Scale/Scope**: 22 FR / 11 SC / 33 definition rows（requirements）；3 契约 38 条款（C-01…C-38）；12 实体 / 17 不变量 / 20 校验规则；quickstart 10 场景；EAS `standard` 固定成员 27 + 两类动态一元一件族（机制记录 per-key、维修需求 per-key）；26 个回顾纳入 spec 基线与 140 候选全量决策表；10 个 Fact Impact Sweep 事实类（测试树 9 类 + 全仓非测试交付面 1 类；affected 1 个测试节点）。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Core Principles Compliance**（从 `.specify/constitution.md` v1.23.0 的 26 条现行原则按文档顺序动态派生；`### <numeral>. <name>` 命名逐字保留）：

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已澄清 `requirements.md`（22 FR / 11 SC）派生；`feature-ref.md` §4/§5 给出 FR→条款与 SC→证据映射；`research.md` M-01…M-20 提供实测依据 |
| II | Feature-Centric Development | ✅ Pass | 独立 Feature 139 两载体同趟 `Draft → Planned`、`Total Features` 保持 133；被回顾特性行/状态只读不动（C-35）；复用裁决留存于 requirements § Related Feature |
| III | Intent-Driven Development | ✅ Pass | 六条承重决策 T-001…T-006 按 decision-tension owner 记录 decision/antithesis/poles/discriminating_evidence/expected_sacrifice/revision_trigger；先意图后落点 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 3 份契约 C-01…C-38 先行；implement 阶段新增守卫 + 重钉守卫（先红后绿）；quickstart route (b) 逐例声明前提与契约钉；Tests Mode ON |
| V | AI Agent Integration Standards | ✅ Pass | 不改变官方支持集/`AGENT_CONFIG`/agent 适配；回顾对象含既有并发/驱动机制但不改其实现；范围限于 spec-kit 框架自身（C-26） |
| VI | Continuous Quality & Observability | ✅ Pass | 记录带 `as_of`、闭包检查结果留证据文件、失败阻断（C-25）；根因修复不在此特性夹带；不建 `.bak`，历史即备份（C-14） |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 本阶段止于 `Planned`（不落 `Implemented`）；plan 门签全部运行留证；Pre-Status-Flip 未触发；Phase 1 产物按序落盘 |
| VIII | Code as the Single Source of Truth | ✅ Pass | 现状读数取自代码/脚本/存储/git（research M-03…M-19）；静态存在/文档宣称不充当正向运行证据（C-08）；缺口如实 `not_evaluated` |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 零新平台/调度器/数据库/第二分类数据文件/评分系统/自动传输面；仅一个只读 stdlib 校验脚本 + spec 产物（C-26、C-27）；复用既有引擎与存储 |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新目录 `retrospective/`、`verdict/`、`disposition/`、`records/`、`repair-requirements/` 为 lowercase kebab-case 语义路径；脚本名仿 sibling `closure-acceptance-check.py`；无嵌套 README |
| XI | Dogfooding (Self-Application) | ✅ Pass | 走自身 SDD 链；两顶帽子分清：框架源脚本 + strict 镜像同步，framework-map 源/镜像同改，历史档案只读；L2 机制先于实例（C-27、C-38） |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `sync-mirrors.py`、`script_interface_cli.py`、既有证据存储与只读引擎；仅在既有校验器未覆盖的回顾 bundle 上新增一个确定性检查器（C-27） |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 强化 Learning Capture（证据回顾与缺口披露）与 Change Validation（可复算闭合检查/分流谓词）；不新增评分/成熟度报告（C-26） |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 闭域/配对/谓词唯一 owner 为 `requirements.md`；脚本运行时解析 owner（C-30）、契约只引用不复制；镜像由生成器产出 |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 记录与交付物带读者/场景语境、未触发分支显式占位+原因、证据缺口显著披露不得读作全部生效（C-10、C-17） |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 证据冲突/不可裁定按 fast-fail 保留两条并上抛（C-08、C-33）；输入解析失败 exit 2 不静默默认（C-30）；同作者审计注入 fast-fail 子句 |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 新目录种类同趟登记 `shared/definitions/framework-map.md` 行 + 镜像（C-38）；临时物用既有 `.specify/.tmp/`（S-10）；不建无文档目录 |
| XVIII | Grounded Naming | ✅ Pass | 键/路径/脚本名来自 requirements 或 sibling 约定（`#M-NN`、`__` 派生、`retrospective-closure-check.py`）；改名跨引用同趟 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径本身承载 A/B/C 三段与一元一件键；读者可从 `delivery-index.md` / `routing.json` 一步定位产物与缺口（S-1/S-2 可观测） |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | implement 阶段经唯一入口 `run-tests.sh` 定向运行（`--serial`/`--workers`），不缩选择/不跳过；plan 阶段 docs-only 不跑套件；新增守卫低成本（C-27、C-38） |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 新脚本保留 `-h/--help` 四标签、`--version`、未声明选项 exit 2、只读/唯一 `--json-out` 写（C-27、C-28）；复用 `script_interface_cli.py` |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | plan 入口重读规则/需求/证据基线；checkpoint 方向审计记录 on-track；不新增机制，只延续评审习惯 |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更 AI 撰写：实现后按 `.specify/workflow/git.md` 的 AI review 流程（直合 trunk + 读合并历史 review）；本阶段不 push、不合并 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 不新增 human command/skill 入口；新脚本是 internal 引擎，带程序化 CLI 契约（S-1）；既有表面分类不变（C-26） |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | `requirements.md` `**Input**` 逐字承载（207 chars / 579 UTF-8 bytes / SHA-256 `840fb193…`，C-37）；保真台账见 requirements § 委托保真台账；plan 未改上游 |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 所有写落已跟踪规格子树/载体/记录/证据；临时 root `.specify/.tmp/` 已忽略；先 `gitignore-gate.py check-ignore`/`classify`（C-36）；不新增未忽略 runtime dir |

**Gates Status**: ✅ 26 Pass + 0 Partial + 0 Fail；无无理由 Fail。

**Re-check after Phase 1**: 2026-12-24 — Phase 1 产物（`research.md` M-01…M-20 / R-01…R-16、`data-model.md` E-01…E-12 / I-01…I-17 / V-01…V-20、3 份契约 C-01…C-38、`quickstart.md` S-1…S-10、`feature-ref.md`）落盘后按同表逐条复检：26 行仍全部 Pass；XIV（单 owner 运行时解析）与 XVI（异常 halt/exit 2）以 C-30/C-33 为准；Complexity Tracking 无违例行。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file; it MUST NOT restate the criteria table, the rejection list or the threshold table.*

Fields: `decision`, `antithesis`, `binding_constraints` (with `pole_a` and `pole_b`), `discriminating_evidence`, `expected_sacrifice`, `revision_trigger`; record identifier `tension_id` (`T-NNN`).

### T-001 — 三段交付载体目录（retrospective/verdict/disposition）与按稳定键派生的一元一件文件名，而不是单文件聚合记录

- **decision**: 交付落盘拆为 `retrospective/`（A）、`verdict/`（B）、`disposition/`（C）三个语义目录，机制记录与维修需求各自按稳定键派生文件名一元一件（`<spec-dir-name>__<mechanism-id>.json/.md`），目录种类在 framework-map 登记单行。
- **antithesis**: 把所有回顾产出收进单一 `retrospective.json`/单份汇总文档并平铺于 spec 根；当范围只有少量 spec、无需并发写入且希望零目录治理成本时它更优——文件少、索引简单、无需 framework-map 注册与镜像同步。
- **binding_constraints**:
  - pole_a: FR-005 与 FR-016 要求逐稳定键一元一件、并发复核单元写不同路径或只读返回，FR-015 要求 A/B/C 三段与 A→B→C 门序可机械区分；单一聚合文件在并发下形成共享可变写点，冲突不可归并。
  - pole_b: 宪法 XVII 目录治理要求新目录种类创建同趟登记区域目录图且保持 client-neutral，同时不引入无文档目录与第二分类数据文件；A/B/C 命名须自解释且路径即语义。
- **discriminating_evidence**: 构造双并发单元夹具对同一记录目录写入两个不同稳定键，并运行闭包检查：选定方案两单元 `write_surface` 互不重叠、文件路径不同、闭包 `decision=pass`；单一聚合方案两单元写同一路径，闭包报 `concurrency-record-invalid`（写面重叠或 `duplicate_keys>0`）且无法归并。结果二值（不同路径且 pass / 同路径冲突）。
- **expected_sacrifice**: SC-008 Source ↓ 新增三目录与固定骨架文件及动态 per-key 文件族；须在 framework-map 追加注册行并按 126 先例重钉 135 的 framework-map 行数守卫，目录与索引维护成本高于单文件。
- **revision_trigger**: 若后续回顾收敛为一次性只读输出且明确无并发写入需求，或目录治理改由其他登记面承担 → 新立 dated 裁定再重开布局；不得在未登记目录下静默新增文件。

### T-002 — 逐机制记录由只读复核单元取证并写 JSON 一元一件 + 统一四元组证据指针，而不是单进程机械扫描脚本自动生成全部记录

- **decision**: 机制记录由只读复核单元基于既有证据源逐条取证、按统一四元组 `{source, locator, reading, as_of}` 写指针并显式承载 verdict/mismatch/repairability/gap 字段；闭包脚本只做确定性校验与缺口核对，不生成语义判决。
- **antithesis**: 写一个单进程扫描脚本从 exec-quant/session/feedback 自动汇总指标并按模板生成全部记录；当所有效率宣称都已机器化为同质字段、证据源统一 schema 时它更优——无需人工/模型判断、可重复且零叙事偏差。
- **binding_constraints**:
  - pole_a: FR-005…FR-009 需把来源 spec 的 FR/SC 宣称、落地接线点（代码/模板/默认开关/调用图）、真实运行证据与失配配对起来；大量宣称是定性或跨异构源（文档/代码/git/记录），纯机械扫描无法判定 `verdict`/`mismatch_kind`/`repairability`。
  - pole_b: FR-007/FR-008/FR-018 要求证据不编造、缺口如实、静态反证不得当正向运行证据、判定可复核；扫描脚本只能给读数不能给结论，且不得新建测量基础设施（宪法 IX / A-14）。
- **discriminating_evidence**: 对同一机制样例比较两种产出并喂入闭包脚本：纯机械扫描只按 grep 计数写 record，因缺 `claim`/`landed` 语义或缺“缺口三件套”而命中 `record-field-missing`/`record-gap-invalid`；合规夹具记录 `decision=pass`。结果二值（机械产物 fail / 合规记录 pass）。
- **expected_sacrifice**: SC-002 Source ↓ 逐机制取证需人工/模型阅读与语义判断，token 与时间成本高于单脚本扫描；证据缺口多时须写大量 `not_evaluated` 缺口（不得填估计值）。
- **revision_trigger**: 若后续多数效率宣称被机器化为声明事实且证据源统一 schema → 重开评估生成器；不得以扫描计数替代真实运行证据或编造数字。

### T-003 — 确定性闭合检查脚本落于 scripts/python/ 并运行时解析 requirements 闭域，而不是靠人工核对或内嵌第二份闭集常量

- **decision**: 新建只读 stdlib 脚本 `scripts/python/retrospective-closure-check.py`（strict 镜像 `.specify/scripts/python/`），其闭域与合法配对表在运行时从 `requirements.md` 唯一 owner 段落解析；脚本不含第二份闭集常量，解析失败 exit 2 不静默默认。
- **antithesis**: 不写新脚本，用现有校验器 + 一份人工核对清单逐年执行；当本回顾为一次性且闭集很少时它更优——无新脚本维护、无 strict 镜像与接口契约测试成本。
- **binding_constraints**:
  - pole_a: FR-017 要求可判定闭合检查且失败阻断；FR-003/FR-007/FR-009/FR-011/FR-012/FR-014 的闭域与配对表 owner 是 requirements.md，脚本不得复制第二份闭集，须随 owner 变化而变化（C-30）。
  - pole_b: 宪法 XXI 脚本接口契约、strict 镜像对、目录治理与宪法 IX/FR-022 不新增平台边界要求在既有文档化 `scripts/python/` 内落只读脚本并逐字节镜像。
- **discriminating_evidence**: 运行 `python3 scripts/python/retrospective-closure-check.py --spec-dir <fixture>`：合法夹具 exit 0；篡改 `routing.json` 的 `disposition` 夹具 exit 1 且 finding 含 `routing-recompute-mismatch`；修改夹具 `requirements.md` owner 的 `verdict` 闭集成员后，脚本对新成员接受、对移除成员拒绝，且脚本源码 grep 无该闭集字面常量。结果二值（owner 变动驱动判决且脚本无常量 / 未变或自带常量）。
- **expected_sacrifice**: SC-008 Source ↓ 新增一个框架脚本 + strict 镜像 + 契约测试；须维护 `-h/--help/--version`/只读/退出码合规与 owner 段落解析的稳健性，requirements owner 形态改版会波及解析。
- **revision_trigger**: 若 requirements owner 段落形态大改或框架引入可承载闭域的通用声明层校验器 → 新立 dated 裁定迁入该声明层；不得在脚本内就地硬编码闭集绕过 owner。

### T-004 — 回顾本体按效率维度 D1–D8 切分只读并发复核单元（超预算再按 spec 切片）并有序优先序裁定冲突，而不是单进程串行回顾

- **decision**: 回顾执行默认按效率维度 `D1`–`D8` 切分为并发只读复核单元（单维度超槽位预算再按 spec 切片），范围跨 ≥2 维度或 ≥2 spec 时调度 ≥2 单元，按稳定键顺序无关归并、冲突按证据优先序留痕，逐单元/阶段记录 `requested`/`effective`/`effective_reason`（串行回退带封闭原因码）。
- **antithesis**: 单个执行体按顺序逐 spec 复核并写记录；当范围集中在少数 spec/单维度或宿主无法并行且无外部进程载体时它更优——无归并冲突、无并发记录与协调成本。
- **binding_constraints**:
  - pole_a: 用户委托明确「需要使用并发的方法回顾过去所有的和效率相关的spec」；FR-016 要求默认按维度切分、跨 ≥2 维度或 spec 时 ≥2 个并发只读单元、稳定键可归并、冲突留痕并记录并发读数；命令/技能类属 concurrent-by-default（093 声明）。
  - pole_b: 并发单元必须只读或写互斥按条路径、归并与完成顺序无关、冲突按证据优先序裁定不得静默覆盖；串行回退必须引用 `serial-reason.yaml` 封闭原因码及 owner 证据形态（C-32）。
- **discriminating_evidence**: 对 `retrospective/concurrency-record.json` 夹具运行闭包脚本：范围跨多 spec/维度时 ≥2 单元、写面互斥、`order_independent=true`、`duplicate_keys=0`、`unique_keys==记录数` → pass；将 `units` 截为 1 或让两单元写同一路径 → `concurrency-record-invalid`。结果二值（≥2 且互斥 pass / 单单元或重叠 fail）。
- **expected_sacrifice**: SC-009 Source ↓ 并发单元划分、归并日志、冲突裁定与并发读数三字段需额外协调与 token 成本；冲突需按证据优先序人工/工具裁定。
- **revision_trigger**: 若范围缩为 1 spec / 1 维度，或宿主无并行能力且无法使用外部进程（附 `host-no-parallel` 证据形态）→ 以封闭串行原因码记录并串行执行；重开须有新 dated 证据。

### T-005 — 维修需求集按 F_rep 一元一件 + 索引 + 移交指针、再审视报告单份 dated 且映射零无支撑，而不是在回顾内直接修复或合并成单一清单

- **decision**: C 段把可维修失效输出为与 `F_rep` 1:1 的逐条维修需求（固定七标签含移交指针，本回顾不实现修复），把再审视分支输出为单份 dated 报告（固定四节 + 断言—证据映射表 + 可行性闭域四值 + 条件项），未触发分支以固定路径占位标 `not-triggered` + 原因。
- **antithesis**: 回顾结束时直接修复可维修失效（改代码/默认开关）或把所有维修点汇成 `routing.json` 中的一份列表；当失效项少、修复局部且用户希望立即闭环时它更优——省去下游移交往返。
- **binding_constraints**:
  - pole_a: FR-013/FR-014/FR-022 规定本回顾阶段不直接实现修复（移交下游），维修需求须逐条可追溯、与 `F_rep` 1:1、一元一件并附索引与移交指针；再审视报告为单份 dated 文档且含四节、可行性闭域与断言—证据映射。
  - pole_b: 未触发分支必须显式 `not-triggered` + 原因占位（不得缺省缺失）；不得引入无关重构或改动被回顾 spec；下游须能据条目独立验证。
- **discriminating_evidence**: 对夹具（`F_rep` 2 键 / `F_non` 1 键 → `repair-then-re-examine`）运行闭包脚本：`disposition/repair-requirements/` 恰 2 个派生名文件 + index 列 2 键、报告 `status: triggered`、`feasibility` 闭域、映射表无空证据行 → pass；多/少一个条目或空证据行 → `repair-set-mismatch`/`reexamination-report-invalid`。结果二值（精确 1:1 与零空证据 pass / 任一偏离 fail）。
- **expected_sacrifice**: SC-006 Source ↓ 实际修复不在本特性闭环内完成，须移交下游执行；维修条目与再审视报告逐条补齐字段与证据的编写成本高于直接改几行代码。
- **revision_trigger**: 若用户明确要求在本特性内直接实现某条维修，须先修订 requirements 的范围边界（新 dated 裁定）并把修复落为独立 EAS 成员；否则不得就地在回顾里修复。

### T-006 — 历史线索（138 状态脊第 380 行）与既有静态读数仅作待复核假设并逐子主张独立取证，而不是照抄结论或另建全量测量设施

- **decision**: 把 138 状态脊第 380 行的效率专题结论登记为待复核假设，在 `retrospective/clue-reverification-2026-12-24.json` 中按四个固定子主张（`unwired`、`default-off`、`no-measurement`、`repair-or-reexamine-suggestion`）分别给独立 `conclusion_pointer` 与闭域 `outcome`；既有静态读数（pre-scan/研究读数）只作 dated 事实或反证，不作正向运行证据，不新建测量设施。
- **antithesis**: 直接采用历史线索作为结论并据此给分流意见，或另建一个全量静态扫描器一次性重测所有机制；当线索刚产出且可信或需要完整机器化重测时它更优——省去逐子主张复核或得到统一机器读数。
- **binding_constraints**:
  - pole_a: FR-010/FR-018 要求线索仅作假设、四子主张分别对照独立实测证据给指针、`outcome` 取闭集四值，不得把历史记录或来源 spec 宣称当自身证词；FR-008/A-14 要求复用既有存储与记录、不新建测量基础设施。
  - pole_b: 证据可得性不均（exec-quant 的 token/satisfaction 多数 `not_evaluated`、若干纳入 spec 无 test-evidence），必须如实记 `not_evaluated` 缺口与 `unblock`，不得估计；静态读数只能作 dated 事实或反证。
- **discriminating_evidence**: 构造 clue 夹具使某子主张 `conclusion_pointer` 指向线索原件自身或为空 → 闭包脚本报 `clue-record-invalid`；换成独立实测指针（如接线 grep 读数或存储分布读数）且四子主张齐全 → pass。结果二值（独立指针 pass / 自证或缺失 fail）。
- **expected_sacrifice**: SC-004 Source ↓ 独立复核每子主张需逐项取证，可能得出 `partially_confirmed`/`refuted`/`not_evaluated` 而无法直接复述历史结论；证据缺位时只能记缺口。
- **revision_trigger**: 若主仓状态脊不可读或某子主张证据源不可达 → 该子主张记 `not_evaluated` 并在 `unblock` 说明；可读性恢复后另立 dated 复核记录，不改写既有记录。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/139-efficiency-retrospective/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (M-01…M-20 / R-01…R-16)
├── data-model.md        # Phase 1 output (E-01…E-12 / I-01…I-17 / V-01…V-20)
├── contracts/           # Phase 1 output (3 files, C-01…C-38)
│   ├── scope-and-records.contract.md          # C-01…C-14
│   ├── routing-and-deliverables.contract.md   # C-15…C-26
│   └── closure-and-concurrency.contract.md    # C-27…C-38
├── quickstart.md        # Phase 1 output (S-1…S-10; per-example route & premises)
├── feature-ref.md       # Phase 1 output (binding/mirrors/FR→C/SC→evidence/overlap/scope)
├── tasks.md             # Phase 2 output (/speckit.tasks — NOT created by /speckit.plan)
├── verification.md      # Implementation output (/speckit.implement — NOT created by /speckit.plan)
├── retrospective/       # A 段交付物（scope-decision、records/、evidence-gaps、clue-reverification、concurrency-record）
├── verdict/             # B 段交付物（verdict-summary.md、routing.json）
├── disposition/         # C 段交付物（delivery-index.md、repair-requirements/、reexamination-report）
├── checklists/          # requirements checklist (requirements stage)
└── test-evidence/       # 阶段证据（requirements/clarify/plan/... 门读数、sweep、audit、E3）
```

### Source Code (repository root)

```text
scripts/python/retrospective-closure-check.py         # 确定性只读闭合检查脚本（新建；CLI 契约 C-27/C-28）
.specify/scripts/python/retrospective-closure-check.py # strict 镜像（sync-mirrors.py 生成）
shared/definitions/framework-map.md                   # 新增一行 Efficiency retrospective carrier 目录种类注册（client-neutral）
.specify/shared/definitions/framework-map.md          # 镜像（sync-mirrors.py 生成）
tests/contract/test_retrospective_closure_contract.py # 新守卫（脚本接口/检查项/域运行时所有权/framework-map 新行）
tests/contract/test_path_time_positioning_wiring.py   # 唯一既有 pinned-test 重钉（framework-map +4 → +5）
.specify/features.md                                  # 139 行 Draft → Planned；Total Features 保持 133
.specify/features/139-efficiency-retrospective.md     # 详情 Status: Planned + Planned Delivery 指针 + Status Tracking
```

**Structure Decision**：本特性是「框架源单脚本 + 规格子树 dated 交付物」形状。框架源侧只碰两个共享根路径：新增 `scripts/python/retrospective-closure-check.py`（含 strict 镜像）与在 `shared/definitions/framework-map.md` 追加一行目录种类注册（含镜像）；`tests/` 侧只碰一新增守卫与一既有守卫重钉。规格子树内新增三个目录种类（`retrospective/`、`verdict/`、`disposition/`，含嵌套 `records/` 与 `repair-requirements/`），按宪法 XVII 在 framework-map 登记（C-38）。不新增顶层目录、不新增运行时目录（故 `.gitignore` 无需改动；临时物仅用已忽略 `.specify/.tmp/`）、不改任何模板/命令/技能/CLI 源码、不改被回顾 spec。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies. This declaration MUST NOT be deferred to review or to implementation.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/139-efficiency-retrospective/plan.md` | standard-spec-stage | create | 本文件（in-place 填充） |
| `.specify/specs/139-efficiency-retrospective/research.md` | standard-spec-stage | create | Phase 0 实测 M-01…M-20 / R-01…R-16 |
| `.specify/specs/139-efficiency-retrospective/data-model.md` | standard-spec-stage | create | E-01…E-12 / I-01…I-17 / V-01…V-20 |
| `.specify/specs/139-efficiency-retrospective/contracts/scope-and-records.contract.md` | standard-spec-stage | create | C-01…C-14 |
| `.specify/specs/139-efficiency-retrospective/contracts/routing-and-deliverables.contract.md` | standard-spec-stage | create | C-15…C-26 |
| `.specify/specs/139-efficiency-retrospective/contracts/closure-and-concurrency.contract.md` | standard-spec-stage | create | C-27…C-38 |
| `.specify/specs/139-efficiency-retrospective/quickstart.md` | standard-spec-stage | create | S-1…S-10（逐例 route 与前提） |
| `.specify/specs/139-efficiency-retrospective/feature-ref.md` | standard-spec-stage | create | 绑定/交付/镜像/FR→C/SC→证据/overlap/scope |
| `.specify/specs/139-efficiency-retrospective/tasks.md` | standard-spec-stage | create | tasks 阶段产出（本阶段不创建；EAS 标准成员） |
| `.specify/specs/139-efficiency-retrospective/verification.md` | standard-spec-stage | create | implement 阶段产出（本阶段不创建；EAS 标准成员） |
| `scripts/python/retrospective-closure-check.py` | feature-delivery | create | 确定性只读闭合检查脚本（C-27…C-30） |
| `.specify/scripts/python/retrospective-closure-check.py` | feature-delivery | create | strict 镜像（sync-mirrors.py） |
| `shared/definitions/framework-map.md` | feature-delivery | modify | 新增一行目录种类注册（C-38） |
| `.specify/shared/definitions/framework-map.md` | feature-delivery | modify | 镜像（sync-mirrors.py） |
| `.specify/specs/139-efficiency-retrospective/retrospective/scope-decision-2026-12-24.md` | feature-delivery | create | 范围全量决策表（140 候选）+ 元数据基线行 |
| `.specify/specs/139-efficiency-retrospective/retrospective/evidence-gaps.json` | feature-delivery | create | 证据缺口清单（与 not_evaluated 记录相等） |
| `.specify/specs/139-efficiency-retrospective/retrospective/clue-reverification-2026-12-24.json` | feature-delivery | create | 历史线索独立复核记录（四子主张） |
| `.specify/specs/139-efficiency-retrospective/retrospective/concurrency-record.json` | feature-delivery | create | 并发单元/归并/冲突/读数记录 |
| `.specify/specs/139-efficiency-retrospective/verdict/verdict-summary.md` | feature-delivery | create | 判定/失配/可维修性/分流/gap 披露摘要 |
| `.specify/specs/139-efficiency-retrospective/verdict/routing.json` | feature-delivery | create | 可机械复算分流记录 |
| `.specify/specs/139-efficiency-retrospective/disposition/delivery-index.md` | feature-delivery | create | 交付索引（A/B/C → 验证证据） |
| `.specify/specs/139-efficiency-retrospective/disposition/repair-requirements/index.md` | feature-delivery | create | 维修需求索引（triggered 表 / not-triggered 占位） |
| `.specify/specs/139-efficiency-retrospective/disposition/reexamination-report-2026-12-24.md` | feature-delivery | create | 单份 dated 再审视报告（触发）或 not-triggered 占位 |
| `tests/contract/test_retrospective_closure_contract.py` | pinned-test | create | 新守卫（脚本接口/检查项/域运行时所有权/framework-map 新行） |
| `tests/contract/test_path_time_positioning_wiring.py` | pinned-test | modify | F-7 唯一 affected：framework-map 行数守卫重钉（+5 + 允许 token） |
| `.specify/features/139-efficiency-retrospective.md` | lifecycle-target | modify | 详情：`Draft → Planned` + Planned Delivery + Status Tracking |
| `.specify/features.md` | lifecycle-target | modify | 139 行 `Draft → Planned` + Last Updated（`Total Features` 保持 133） |

**动态一元一件族（非静态枚举）**：`retrospective/records/<spec-dir-name>__<mechanism-id>.json`（每个稳定键恰一文件，键集合由范围 IN 集合与逐 spec 拆解决定）与 `disposition/repair-requirements/<spec-dir-name>__<mechanism-id>.md`（仅 repair 分支触发时，与 `F_rep` 1:1）。两者的成员路径由稳定键命名规则（C-05/C-19）与固定骨架文件（`delivery-index.md`、`index.md`、`routing.json`）机械派生；闭包检查 V-04/V-07/V-17 强制其存在性与 1:1；执行期实际成员集合在闭包证据与交付索引中留痕，不在此表虚构静态条目。

**Omitted standard members**: none.

**Lifecycle target**: present — 每个 Feature MUST 更新 `.specify/features.md` 的注册行与 `.specify/features/<ID>-<slug>.md` 详情两载体；注册规则：header `**Total Features**` 与数据行同趟编辑（本 plan 阶段保持 133），行状态与详情 `**Status**` 同趟一致（C-35）。

### Mirror Obligations *(mandatory when any changed file has mirrors or generated copies)*

**Baseline measured before the edit**（2026-12-24，`research.md` M-13）：`python3 .specify/scripts/python/sync-mirrors.py --check` → rc 0（templates 22 / skills/external 540 / skills/internal 163 / agents 20 / scripts 147 / shared 153 文件逐字节一致 + 6 projections ok）。判据为**本 spec 触及的镜像对无 NEW drift**（不写预写绝对通过断言）。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `scripts/python/retrospective-closure-check.py`（create） | `.specify/scripts/python/retrospective-closure-check.py`（pair `scripts → .specify/scripts` strict，无 projection） | `diff -q` 两文件一致；`sync-mirrors.py --check` 无 NEW drift（对比基线 rc 0） |
| `shared/definitions/framework-map.md`（modify） | `.specify/shared/definitions/framework-map.md`（pair `shared → .specify/shared`） | 逐字节一致；`sync-mirrors.py --check` 无 NEW drift（对比基线 rc 0） |
| 规格子树、`tests/`、`test-evidence/`、`.specify/features.md`、`.specify/features/139-efficiency-retrospective.md` | —（无镜像 / 无分发义务；no mirror surfaces） | 无镜像生成；`tests/`、`test-evidence/` 与规格子树不进入 MIRROR_PAIRS |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here; this section MUST NOT be deferred to review or to implementation.*

**Record shape**: this section carries one instance of the fact-impact-sweep record; the feature spec's `contracts/` record-shape contract and `data-model.md` E-01…E-04 refine the per-fact and per-hit field sets. Do not define a second shape.

**Scope**: `tests/`（`--include=*.py --include=*.mjs`）——既有钉住断言与测试 pin 的宿主树；所有命令以仓库根为相对基准、可复算；完整 line-level 原始命中有序落于 `test-evidence/fact-impact-sweep.txt`。
**Reading**: hits — 10 个事实类：测试树 9 类（F-1…F-9：5 类零命中、4 类命中；`affected` 测试节点唯一 `tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows`，其余命中逐条/逐文件归为 `coincidental`；新守卫 `tests/contract/test_retrospective_closure_contract.py` 为 create，不来自既有命中）与全仓非测试交付面 1 类（F-10：新增/触碰面与 dated 只读面判定）。

### F-1 — token: 新闭合检查脚本名（retrospective-closure-check）

- **pattern**: `'retrospective-closure-check|retrospective_closure'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "retrospective-closure-check|retrospective_closure" tests/ --include=*.py --include=*.mjs`
- **hits**: none（显式零命中读数；新增脚本名在当前测试树无既有 pin）

### F-2 — token: 本特性引入的闭域与记录字段 token

- **pattern**: `'wired-not-activated|activated-no-effect|paper-only|partially_effective|repair_reason|clue_outcome|gap_reason'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "wired-not-activated|activated-no-effect|paper-only|partially_effective|repair_reason|clue_outcome|gap_reason" tests/ --include=*.py --include=*.mjs`
- **hits**: none（显式零命中读数；闭域 token 未被既有测试钉住）

### F-3 — wording: 特性名/slug（139-efficiency-retrospective / Efficiency Retrospective）

- **pattern**: `'139-efficiency-retrospective|efficiency-retrospective|Efficiency Retrospective'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "139-efficiency-retrospective|efficiency-retrospective|Efficiency Retrospective" tests/ --include=*.py --include=*.mjs`
- **hits**: none（显式零命中读数；既有测试不引用该特性名）

### F-4 — count: 生命周期注册表计数短语（Total Features）

- **pattern**: `'Total Features'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "Total Features" tests/ --include=*.py --include=*.mjs`
- **hits**（9 行 / 4 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-4）:
  - coincidental `tests/contract/test_anchor_layout_migrate.py` — reason: 行 129/134/145 为迁移夹具的临时 `Total Features: 2/3` 字符串，与本特性 `Total Features` 保持 133 无关。
  - coincidental `tests/contract/test_analyze_report_persistence.py` — reason: 行 1737 动态正则读取真实 header 并比对行数，不硬编码 133；本阶段保持 133 行且 header 同步。
  - coincidental `tests/contract/test_registry_completeness.py` — reason: 行 50/51 动态解析 header 数值，不与固定常量比较。
  - coincidental `tests/integration/test_migrate_us2_safety.py` — reason: 行 394/400/424 为迁移夹具的临时 `Total Features: 2/3`，与 139 无关。

### F-5 — token: 回顾载体目录/文件名词

- **pattern**: `'retrospective/|/verdict/|disposition/|evidence-gaps\.json|routing\.json|delivery-index\.md|scope-decision-'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "retrospective/|/verdict/|disposition/|evidence-gaps\.json|routing\.json|delivery-index\.md|scope-decision-" tests/ --include=*.py --include=*.mjs`
- **hits**（1 行 / 1 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-5）:
  - coincidental `tests/integration/test_migrate_us4_equivalence.py` — reason: 行 230 的测试文案字符串 `disposition/status`，与三段落盘目录无关。

### F-6 — count: scripts/python 文件数 pin 与新脚本路径字面

- **pattern**: `'147 files|scripts/ ==|retrospective-closure'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "147 files|scripts/ ==|retrospective-closure" tests/ --include=*.py --include=*.mjs`
- **hits**: none（显式零命中读数；无测试钉 scripts 对文件总数 147，新增脚本使 147→148 不需重钉；脚本接口扫描为动态）。

### F-7 — token: framework-map 注册文件（唯一 affected）

- **pattern**: `'framework-map\.md'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "framework-map\.md" tests/ --include=*.py --include=*.mjs`
- **hits**（52 行 / 17 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-7）:
  - affected `tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows` — current: `assert len(lines) == len(baseline_lines) + 4; assert len(extra_lines) == 4; allowed_extra_tokens=(OWNER_REL, FACT_REL, ENGINE_REL, ANALYZE_REPORT_OWNER_REL)` — expected re-pin: `assert len(lines) == len(baseline_lines) + 5; assert len(extra_lines) == 5; allowed_extra_tokens=(OWNER_REL, FACT_REL, ENGINE_REL, ANALYZE_REPORT_OWNER_REL, "Efficiency retrospective carrier")`（该文件行 654–710；同文件其余 framework-map 命中行 96/656/706/707/738/741 为只读引用/中性检查，随文件重钉后仍成立；按 126 先例与 C-38）。
  - coincidental `tests/contract/test_superagent_definitions.py` — reason: 断言 owner 页在 framework-map 有指针行存在（行 206/208），特定行查找不受新增无关行影响。
  - coincidental `tests/contract/test_general_best_practices.py` — reason: 校验 best-practices 的注册行在源/镜像存在（行 29/30/265），不钉行数。
  - coincidental `tests/contract/test_framework_map_archive_row.py` — reason: 只定位 Anchor/Goal/Team 等既有标签行且断言无 spec-local goal/team 树；新行不含 goal/team。
  - coincidental `tests/contract/test_skill_delegation_surfaces_contract.py` — reason: 断言三条 skill-delegation 注册行与镜像逐字节一致；新行不含其路径，镜像同步后仍相等。
  - coincidental `tests/contract/test_pinning_distribution.py` — reason: 只断言三条 pinning 路径各恰一行（行 223–230）与镜像一致；新增无关行不影响。
  - coincidental `tests/contract/test_prompt_adherence_owner.py` — reason: 断言 prompt-adherence 相关行恰 2 行；新行不含 prompt-adherence 路径。
  - coincidental `tests/contract/test_stateful_skill_surfaces.py` — reason: 校验既有 stateful 行内容，不钉总行数。
  - coincidental `tests/contract/test_store_layout_live_refs.py` — reason: 断言 framework-map 中已退休旧 store 根字面只出现 1 次（tombstone 行）；新行避免该字面，计数不变。
  - coincidental `tests/contract/test_analyze_report_persistence.py` — reason: 断言 analyze-reports 注册行与镜像包含该词；新行不涉及。
  - coincidental `tests/contract/test_communication_channel.py` — reason: 断言 framework-map 不含 `Communication Channel`/`通信通道`；新行不含。
  - coincidental `tests/contract/test_runtime_store_layout.py` — reason: 引用 framework-map 校验 store 布局既有词条，不钉行数。
  - coincidental `tests/contract/test_directory_governance.py` — reason: 断言既有 store 目录（housekeeping/state/.tmp/anchoring）在 framework-map 已注册；新增行不删除它们。
  - coincidental `tests/contract/test_pin_audit_wiring.py` — reason: 定位 pin-audit 注册行内容；新行不含其路径。
  - coincidental `tests/contract/test_superagent_zero_mechanism.py` — reason: 指认 superagent 指针行在 framework-map；新行不含 superagent。
  - coincidental `tests/contract/test_dogfooding_practice.py` — reason: 注释引用 framework-map 退休记录；不解析总行数。
  - coincidental `tests/integration/test_path_time_positioning_init.py` — reason: 读取 framework-map 文件名常量用于 path-time init 夹具；无行数断言。

### F-8 — count/token: 字面 133 或 Total Features 133 pin

- **pattern**: `'Total Features[^0-9]*133|\b133\b'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "Total Features[^0-9]*133|\b133\b" tests/ --include=*.py --include=*.mjs`
- **hits**（11 行 / 6 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-8）:
  - coincidental `tests/contract/test_migration_distribution.py` — reason: 行 89/90 注释引用 Feature 133（loop-state-recovery），非 139 计数。
  - coincidental `tests/contract/test_loop_state_recovery_contract.py` — reason: 行 1 docstring 引用 133-loop-state-recovery，与本特性无关。
  - coincidental `tests/contract/test_driver_gate_batch_containment.py` — reason: 行 69/72/76/77/81 注释引用 Feature 133 历史重钉，与 139 计数无关。
  - coincidental `tests/contract/test_loop_state_check_spine_contract.py` — reason: 行 1 docstring 引用 133-loop-state-recovery。
  - coincidental `tests/unit/test_loop_state_spine_recovery.py` — reason: 行 2 引用 133-loop-state-recovery。
  - coincidental `tests/integration/test_loop_state_recovery_matrix.py` — reason: 行 1 docstring 引用 133-loop-state-recovery。

### F-9 — wording: 新契约/交付文件名

- **pattern**: `'scope-and-records|routing-and-deliverables|closure-and-concurrency|test_retrospective_closure_contract'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "scope-and-records|routing-and-deliverables|closure-and-concurrency|test_retrospective_closure_contract" tests/ --include=*.py --include=*.mjs`
- **hits**: none（显式零命中读数；新契约与守卫文件在当前测试树无既有 pin）

### F-10 — structural: 全仓非测试交付面扫描（排除 `.git` 与 dated 只读面；列明其存在并判不改）

- **pattern**: `'git status --porcelain（全仓，不含 .git）；git status --porcelain -- <26 个纳入 spec 目录 / .specify/archive/specs / 历史 dated 路径 / .specify/specs（除 139）>'`
- **scope**: 全仓工作树（repo root；排除 `.git/` 与主仓 `/storage/project/cloud-native-ai/spec-kit`）；完整输出见 `test-evidence/fullrepo-scan.txt`
- **command**: `git status --porcelain | sort; git status --porcelain -- <26 in-scope spec dirs> | wc -l; git status --porcelain -- .specify/archive/specs | wc -l; git status --porcelain -- .specify/history .specify/session .specify/knowledge .specify/feedback .specify/retention docs/reference/history | wc -l; git status --porcelain -- .specify/specs | grep -v 139-efficiency-retrospective | wc -l; grep -c '^| [0-9]' .specify/features.md`
- **hits**（plan 阶段实测 2026-12-24）:
  - affected（本阶段受控写入面，属 EAS/阶段证据）: `.specify/specs/139-efficiency-retrospective/{plan.md,research.md,data-model.md,contracts/*,quickstart.md,feature-ref.md,test-evidence/*}`（新增/更新）；`.specify/features.md`（139 行 Draft→Planned + header Last Updated）；`.specify/features/139-efficiency-retrospective.md`（Draft→Planned + Planned Delivery + Status Tracking）——均在 EAS standard/lifecycle-target 成员内。
  - 只读面判不改（diff 为 0）: 26 个纳入 spec 目录（活跃 24 + 归档 2）diff=0；`.specify/archive/specs/` diff=0；历史 dated 路径（`.specify/history`、`.specify/session`、`.specify/knowledge`、`.specify/feedback`、`.specify/retention`、`docs/reference/history`）diff=0；`.specify/specs/` 其他 spec 目录（除 139）diff=0；`tests/`、`scripts/`、`templates/`、`shared/`、`src/` 本阶段 diff=0（实现交付由 implement 阶段按 EAS 落盘）。
  - 存在性断言（计划实现交付，plan 阶段按设计缺席）: `scripts/python/retrospective-closure-check.py`、`.specify/scripts/python/retrospective-closure-check.py`、`tests/contract/test_retrospective_closure_contract.py`、`retrospective/`、`verdict/`、`disposition/` 六路径 absent（预期；implement 阶段创建）；`shared/definitions/framework-map.md` 与镜像 present（待 implement 加一行）。
  - 边界确认（022/136/137/138）: 既有行状态只读核对 — `093`=Blocked、`136`=Ready for Review、`137`=Ready for Review、`138`=Ready for Review（未动）；`features.md` 133 数据行与 `**Total Features**: 133` 一致；138 状态脊/既有 spec/归档零改动，无静默冲突。

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this skeleton carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 本线 worktree 处于固定 base `feae9889b6979aa201ec8d11babca171a2beb425`（plan 起点 HEAD `7a2c7bbcb`），规格子树与既有存储可读 | `research.md` M-01；`test-evidence/dirty-file-baseline.txt`；`test-evidence/plan-measurements.txt` | verified | — |
| EP-002 | 既有运行证据存储可读且含可用记录（exec-quant 891 files、session 965 run-determination、feedback 1018、retention 329、evidence 161、test-evidence 74 dirs） | `research.md` M-03…M-07；`test-evidence/plan-measurements.txt` | verified | — |
| EP-003 | spec 语料可枚举（121 既往活跃 + 19 归档 = 140），全量决策表可复算；26 纳入项目录与 requirements.md 均在位 | `research.md` M-02/M-15；`test-evidence/scope-scan-2026-12-24.txt` | verified | — |
| EP-004 | 既有并发承载与并发义务 owner 在位（093 声明事实、subagent-definitions、sdd-loop-driver 并发义务、serial/effective 声明文件） | `research.md` M-08/M-18；`test-evidence/plan-measurements.txt` | verified | — |
| EP-005 | 回顾执行可在不新增测量基础设施的前提下用既有工具（git、既有记录存储、stdlib Python、闭合检查脚本）完成取证与复算 | plan 已设计 stdlib 只读校验器（C-27/C-30）并核实既有工具可达（M-01/M-13/M-17）；**执行期首次实跑**验证，plan 阶段不预判 | unverified | — |
| EP-006 | 历史 dated 记录与只读状态脊在回顾期间保持可读且不被改写；主仓为禁止写入路径（仅状态脊只读引用） | `research.md` M-12；C-14/C-34；状态脊第 380 行只读命中 1 | verified | — |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else. The dependency set these rows are extracted from MUST be declared in this section, either as the literal `**Dependency artifacts (declared, never implied)**` block or as the exact sentence `Dependency set: none`.

Dependency set: none

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|

依据：本特性不继承任何依赖特性的未决测量——被回顾的 26 个 spec 是**只读审查对象**而非实现依赖，其阻塞/未决读数本身是回顾记录的事实输入（既不由本特性继承，也不由本特性回改）；实现面只复用框架既有文件（`scripts/python/`、`shared/definitions/framework-map.md`、`scripts/bash/run-tests.sh`）与标准库，不消费他特性的 deferred/blocked 测量。

## Complexity Tracking

N/A — Constitution Check 26 行全部 Pass，无违规需要理由化。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-24; 读数与 `test-evidence/plan-gates.txt` 一致):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | [`data-model.md`](./data-model.md) | 12 entities（E-01…E-12）+ 17 invariants（I-01…I-17）+ 20 validation rules（V-01…V-20） |
| Contracts | [`contracts/`](./contracts/) | 3 files, 38 clauses（C-01…C-38）：`scope-and-records`（C-01…C-14, 14）、`routing-and-deliverables`（C-15…C-26, 12）、`closure-and-concurrency`（C-27…C-38, 12） |
| Quickstart | [`quickstart.md`](./quickstart.md) | 10 scenarios（S-1/S-9/S-10 route (a) 已执行；S-2…S-8 route (b) 逐例前提/契约测试钉） |
| Feature reference | [`feature-ref.md`](./feature-ref.md) | binding + 交付落点/动态族 + 2 mirror rows + FR→clause 22 rows + SC→evidence 11 rows + Fact Impact Sweep（10 facts：F-1…F-9 + F-10；1 affected node）+ overlap 裁决（30 rows）+ scope closure |
| Research | [`research.md`](./research.md) | M-01…M-20 + R-01…R-16 + 未证实事项表 |
| Evidence（spec-subtree evidence class） | `test-evidence/` | `plan-gates.txt` / `plan-measurements.txt` / `plan-audit.md` / `plan.jsonl` / `fact-impact-sweep.txt` / `overlap-plan.json` / `plan-gitignore-gate.txt` / `eas-members.txt` / `fullrepo-scan.txt` |
| Expected Artifact Set | `plan.md` | 固定成员 27（standard-spec-stage 10 + feature-delivery 13 + pinned-test 2 + lifecycle-target 2；快照 `test-evidence/eas-members.txt`）+ 两类动态一元一件族（机制记录 / 维修需求 per-key） |

契约形态读数（2026-12-24，`python3 .specify/scripts/python/clause_extract.py .specify/specs/139-efficiency-retrospective/contracts/*.contract.md` 复算，读数见 `test-evidence/plan-gates.txt`）：3 份契约均为 `md-bold-closed`，条款数 14 / 12 / 12，ID 连续 C-01…C-38（38 unique）；`pre-analyze-check --stage plan` 门读数见 `test-evidence/plan-gates.txt`（以实际读数为准）。

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | US1 场景 1 | `retrospective/scope-decision-2026-12-24.md`（140 行全量决策表 + 元数据基线行）+ `tests/contract/test_retrospective_closure_contract.py`（范围计数/域/未分类用例；V-01…V-04；C-01…C-03, C-30） |
| SC-002 | US2 场景 1 | 机制记录全集 `retrospective/records/*.json` + 闭包检查 V-05…V-09（字段/键/文件名/配对）+ 新契约测试（记录 schema 用例；C-04…C-07, C-29） |
| SC-003 | US2 场景 2 | 每条记录 E-03 四元组与 `retrospective/evidence-gaps.json` + 闭包检查 V-10…V-13 + 新契约测试（指针源/运行证据根/缺口相等用例；C-08…C-10, C-13, C-29） |
| SC-004 | US2 场景 3 | 记录的 `mismatch_kind`+成对指针 + `retrospective/clue-reverification-2026-12-24.json`（四子主张 outcome）+ 闭包检查 V-09/V-10/V-14 + 新契约测试（C-07, C-11, C-12, C-29） |
| SC-005 | US3 场景 1 | `verdict/routing.json` 与记录全集复算一致 + 闭包检查 V-15/V-16 + 新契约测试（篡改 disposition 用例；C-15…C-17, C-29） |
| SC-006 | US3 场景 1 | `disposition/repair-requirements/index.md` + 与 `F_rep` 1:1 的派生名条目（七标签含 handoff）+ 未触发占位 + 闭包检查 V-17 + 新契约测试（C-17, C-19, C-20, C-29） |
| SC-007 | US3 场景 2 | `disposition/reexamination-report-2026-12-24.md`（四节 + 映射表 + feasibility 闭域 + 条件项）+ 闭包检查 V-18 + 新契约测试（C-17, C-21, C-22, C-29） |
| SC-008 | US3 场景 4 | `disposition/delivery-index.md`（A/B/C 三行 + 路径可解析）+ `test-evidence/closure-check.json`（decision=pass, findings=0）+ 门序 A→B→C 校验 + 闭包检查 V-15…V-19 + 新契约测试（C-16, C-18, C-23…C-25, C-27…C-29, C-38） |
| SC-009 | US4 场景 1 | `retrospective/concurrency-record.json`（≥2 只读单元/互斥写面/稳定键归并/冲突裁定/读数三字段/串行原因码）+ 闭包检查 V-20 + 新契约测试（C-05, C-31…C-33） |
| SC-010 | US5 场景 1 | 两载体 `Draft → Planned` 与 `Total Features` 133 + base `feae9889b6979aa201ec8d11babca171a2beb425` 变更集归类 + 历史路径只读 + `test-evidence/plan-gates.txt`（C-14, C-26, C-34, C-35, C-38） |
| SC-011 | US5 场景 3 | `test-evidence/verbatim-check.txt`（207 chars / 579 bytes / SHA-256 `840fb193b9cc5b9cc9886fa689dc5bd94390fda9b44cf18aa1e88e84e311dea7`）+ `test-evidence/plan-gates.txt` + `test-evidence/plan.jsonl`（E3 `not-run-docs-only` 六字段）+ wrap-up 记录（C-36, C-37） |
