# Implementation Plan: 127-deterministic-checklist-gate — Deterministic Checklist Gate（确定性 checklist 校验门）

**Branch**: `127-deterministic-checklist-gate` | **Date**: 2026-12-16 | **Spec**: `.specify/specs/127-deterministic-checklist-gate/requirements.md`
**Requirement → Feature**: `127-deterministic-checklist-gate` → Feature 127 Deterministic Checklist Gate（确定性 checklist 校验门）
**Input**: Specification from `.specify/specs/127-deterministic-checklist-gate/requirements.md`（28 FR / 9 SC / 15 assumptions / 13 RS rows / 8 EPs；clarify 11 条 Clarifications 行已回写），`.specify/constitution.md` v1.23.0（26 条原则），本阶段 Phase 0 实测（`research.md`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段以单一成文链落地（research → data-model → contracts → quickstart/feature-ref → plan → gates → 同作者审计 → registry → evidence），后件消费前件落盘输出，按 `single-unit` 串行；无并发 dispatch/settle 区间读数，故 `effective=not_evaluated`。

## Summary

把 2026-12-16 feedback 消化 backlog（行 377 / 381 / 389 / 372，原文逐字承载于 `requirements.md` `**Input**`）落成一条
可判定的 checklist 确定性门闭环：

- **单一校验器/lint 引擎**：新建只读确定性引擎 `scripts/python/validate-checklist.py`（[[STR-001]]，镜像经 strict
  `sync-mirrors.py` 同步）——默认结构模式五项检查：四项结构检查 `chk-contiguous` / `traceability` / `forbidden-leading` / `file-line`
  （解析 `file:line` 引用）加 soft-cap 检查（`checks[]` label `soft-cap`，finding label `soft-cap-overflow-undeclared`）；
  三条机械 lint `scope-predicate-drift` / `modal-verb-consistency` /
  `credential-channel-cross-reference`（`--lint <rule|all>` 模式）；接口经 `script_interface_cli.py`
  （位置 checklist 文件、`--requirements`、`--repo`、`--json`、`--lint`、`-h/--help`、`--version`、未知选项退出 2），
  退出码 0/1/2、零写盘、标准库、Python `>=3.8`；闭合词汇与阈值（`FORBIDDEN_LEADING`、`TRACE_MARKERS`、
  `MODAL_VERBS`、`CREDENTIAL_TERMS`、`CHANNEL_TERMS`、`QUANTIFIERS`、`CONDITION_LEADERS`、
  `TRACEABILITY_FLOOR_PERCENT`、`SOFT_CAP_ITEMS`）为引擎模块级常量唯一定义点。
- **模板与方法指引缺口**：`templates/checklist-template.md` 头部 meta 块新增非空 `**Readers**:`（[[STR-004]]）与
  `**Reading scenario**:`（[[STR-005]]）两行（前 40 非空行内、围栏外、精确 `READER_MARKERS` 语法），模板派生
  checklist 经 `doc-consistency-check.py --faces reader --path <checklist>` 首跑 pass；`shared/guidelines/
  checklist-methodology.md` 以加法保留既有章节并收敛 soft cap 规则（超限由头部 meta 块非空 `**Overflow**:`
  （[[STR-006]]）声明让位，无声明报 `soft-cap-overflow-undeclared` warning；无第二数字硬顶），新增校验器/lint
  规则叙述与每条规则至少一对红/绿示例并只按路径+常量名引用引擎常量。
- **工作流接线与阶段边界**：`create-checklist` 生成后调用 [[STR-001]]，退出 1 先修复重跑至 0、退出 2 停下报告，
  退出码/errors/warnings/verdict 写入报告并把 `--json` 落 `<spec-dir>/test-evidence/checklist-validator-<stem>.json`；
  checklist 阶段确定性算子**划界**——`pre-analyze-check.py --stage` 花名册保持 requirements/plan/tasks 三值不变，
  driver checklist U4 以同一命令复跑读取 verdict（exit 0 且 `status=ok`），`stage-prompts.md` § Deterministic Gates
  增一行 checklist U4 指针；`create-checklist`/`templates/commands/checklist.md` 的阈值表述按 owner 指针收敛
  （recheck 形态保留；4 个 per-tool 命令副本再生）。
- **相邻修复**：`scripts/python/run-determination.py` 的 `ARG_MANIFEST["determine"]["source"]` 增列 [[STR-003]]
  `--feature`（parser 已接受；渲染器 manifest-driven 零改动），按 compile-embeds → regen-command-copies.py →
  sync-mirrors.py --write 全量重编译传播（87 编译单元 + 108 副本 + 60 技能镜像，全量编译面渲染 `--feature <FEATURE>`）；
  `skills/internal/sanitize-materials/SKILL.md` layout/migration 指引与 `src/specify_cli/__init__.py` 两处
  `unknown-residue` 拒绝理由、`docs/reference/commands/migrate.md` 对应行同指 `/speckit.sanitize --lane layout`
  （[[STR-002]]，纯文本对齐，零删除/保留容器/exit 3 语义与既有断言不变）。
- **双身份与守卫**：框架源先行、既有镜像/副本/编译面机制同步（`--check` 零新增漂移与 fresh init 分发验证）；
  新增定向测试 `tests/unit/test_validate_checklist.py`、`tests/contract/test_checklist_validator.py`、
  `tests/contract/test_checklist_gate.py`，受影响既有钉值测试同趟更新且不削弱断言；零新顶层目录、零新服务/
  守护进程/登记系统/第二套规则副本。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md`；按 `source_span` 原文出现序）：

- `source_span`: `requirements.md **Input** L10「处理所有的feedback,对于较大的改动可以使用并发的子代理执行sdd-loop-driver技能进行完整的sdd流程」` · `kind`: `carried` · `target_span`: `Summary 交付面 / C-39, C-42 范围与提交纪律`
- `source_span`: `requirements.md **Input** L11（backlog 行 377：无确定性 checklist validator …）` · `kind`: `carried` · `target_span`: `Summary 引擎与结构检查 / C-01…C-18`；字面词 `checklist validator` 以 Grounded Naming 落为 `validate-checklist.py`（[[STR-001]]）
- `source_span`: `requirements.md **Input** L12（backlog 行 381：checklist 模板缺 Readers/Reading scenario … soft cap 40 …）` · `kind`: `carried` · `target_span`: `Summary 模板/方法指引 / C-24…C-27`
- `source_span`: `requirements.md **Input** L13（backlog 行 389：checklist 机械 lint …）` · `kind`: `carried` · `target_span`: `Summary 三条 lint / C-17…C-23`
- `source_span`: `requirements.md **Input** L14（backlog 行 372：create-checklist Wrap-up 缺 --feature；sanitize migrate unknown-residue 修复入口 …）` · `kind`: `carried` · `target_span`: `Summary 相邻修复与传播 / C-33…C-36`

## Technical Context

**Language/Version**: Python `>=3.8` 标准库 only（新校验器引擎、pytest 守卫；`pyproject.toml` 既有 `requires-python = ">=3.8"`，零新增第三方依赖）+ Markdown（模板、方法指引、技能/命令模板、文档）。
**Primary Dependencies**: 零新增——复用 `scripts/python/script_interface_cli.py`（`-h/--help`/`--version`/未知选项 helper）、`scripts/python/doc-consistency-check.py`（reader 面检查器）、`scripts/python/sync-mirrors.py`、`scripts/python/regen-command-copies.py`、`scripts/python/probe-utils.py --action compile-embeds`、`scripts/bash/run-tests.sh`（唯一测试入口）与既有 pytest。
**Storage**: 无新存储、无新运行时目录、无 `.gitignore` 规则新增；阶段证据落既有 `.specify/specs/127-deterministic-checklist-gate/test-evidence/`。
**Testing**: 唯一入口 `bash scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`，缺省并行档）；本阶段为文档型阶段，`targeted-set-v1` 不选可执行测试面，E3 记 `status=not-run-docs-only`（六项缩减字段，`stage_base=ab0cf3a9e`）；确定性门读数落 `test-evidence/plan-gates.txt`。
**Target Platform**: 框架仓（framework sources + `.specify/` 运行时镜像 + per-tool 命令副本）；分发经既有 `specify init` → `copy_tree_with_rewrite` 抵达下游项目；`tests/` 与规格子树是本仓测试/设计面（不随框架分发）。
**Project Type**: prompt/document framework + CLI 分发包（Markdown 规范/模板 + 只读 Python 引擎 + pytest 契约守卫；无 UI、无网络、无常驻服务）。
**Performance Goals**: 无运行时性能 SLA；校验器对 |checklist| 行文本做线性正则扫描，毫秒级。
**Constraints**: 变更集 MUST ⊆ Expected Artifact Set ∪ 证据落点类（证据落点类含 `test-evidence/`、`checkpoints/` 与 `checklists/` 下全部文件，加 spec 根 `coverage-baseline.txt` 与 `baseline-failed.txt`；SC-009 五要件，`contracts/adjacent-distribution-guard.contract.md` C-39；基线 = feature base `3152eaa216f281b881e5df14ca68180fac3e142c`）；既有校验器语义/标签集零改动（C-40）；不手改 `.specify/` 镜像与 `AUTO-GENERATED` 编译段；编译面/副本/镜像按 `compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write` 固定顺序同步，`--check` 零新增漂移（C-32/C-34）；既有测试断言不削弱（C-38）；新引擎满足脚本接口契约（`-h/--help`/`--version`/未知选项退出 2/零写盘，C-01/C-02）；不 push、不提交既有脏文件、只提交本特性产物。
**Scale/Scope**: 规格子树 1 plan + 1 research + 1 data-model + 1 quickstart + 5 contracts（42 条款 C-01…C-42）+ 1 feature-ref + 证据；框架源 10 个编辑/新建面 + 编译面扇出（27 命令模板 + 60 技能 `SKILL.md` = 87 编译单元；108 个 per-tool 命令副本；60 个技能镜像 + 5 个非编译源镜像 = 65 镜像）；测试面 3 个新模块 + 6 个受钉测试更新；生命周期载体 2 个。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 引擎与测试落点固定**：引擎 = `scripts/python/validate-checklist.py`（[[STR-001]]，镜像 `.specify/scripts/python/validate-checklist.py`）；引擎测试 = `tests/unit/test_validate_checklist.py`，接口/schema 契约测试 = `tests/contract/test_checklist_validator.py`，内容/接线守卫 = `tests/contract/test_checklist_gate.py`（requirements FR-025 的「或」由 plan 定名为二者并存：行为单位测试与接口契约分层）。
- **PA2 — `--lint` 模式语义（C-D3）**：不带 `--lint` 运行默认结构模式五项检查——四项结构检查（C-08…C-12）加 soft-cap 检查（C-14，`checks[]` label `soft-cap`），`checks[]` 按固定顺序含 `chk-contiguous` / `traceability` / `forbidden-leading` / `file-line` / `soft-cap` 五条；带 `--lint <rule|all>` 仅运行所选 lint 规则（lint 规则名即 `checks[].label` 与 `findings[].label`，不运行结构检查与 soft-cap 检查）；非法规则名退出 2。
- **PA3 — 闭合常量单一拥有（C-D4）**：`QUANTIFIERS`、`CONDITION_LEADERS`、`QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`、`MODAL_VERBS` 与档位、`CREDENTIAL_TERMS`、`CHANNEL_TERMS`、`FORBIDDEN_LEADING`、`TRACE_MARKERS`、`TRACEABILITY_FLOOR_PERCENT`、`SOFT_CAP_ITEMS` 全部为引擎模块级常量；方法指引按路径+常量名引用；`PREDICATE_LEADERS` 为 methodogy Required Patterns 谓词的封闭集合（Q3）。
- **PA4 — 输入失败语义（C-D6）**：requirements 缺失/不可读/不可解析一律退出 2（不降级）；`--repo` 显式给出且非存在目录 → 退出 2；未给 `--repo` 且默认仓库根不可解析（非 git 工作树）时仅 `file-line` 检查 `degraded` + `repo-unresolvable` warning；无 error finding 时总 `status=degraded`（存在 error finding 时按 C-06 优先级为 `error`），无 error 时退出 0。
- **PA5 — soft-cap 告警形态（C-D5）**：`**Overflow**:` 仅从头部 meta 块（首个 `##` 之前）识别值非空的行；`> SOFT_CAP_ITEMS` 缺声明发 `label=soft-cap-overflow-undeclared`、`severity=warning` 的 finding；以 `checks[]` 条目 `label=soft-cap` 承载（无声明超限 `count=1`、`status=pass`；有效声明或 ≤ 上限 `count=0`、`status=pass`；warning-only 不改变由 error 决定的退出码与总 `status=ok`）。
- **PA6 — 同作者评分已委派**：Constitution Check 与生成后质量门的评分对象由本会话作者所写，按 `.specify/shared/workflow/objective-analysis-gate.md` 派发两个不相交作用域的 fresh-context 只读审计（宪法合规 / 生成后质量与完整性），回传带显式异常行；结果落 `test-evidence/plan-audit.md`。
- **PA7 — 文档型阶段测试预算**：plan 不跑 pytest；E3 行 `status=not-run-docs-only`（`test-evidence/plan.jsonl`，`stage_base=ab0cf3a9e`）；仅执行确定性门与只读测量（`test-evidence/research-measurements-2026-12-16.txt`）。
- **PA8 — 全量编译面扇出接受**：`ARG_MANIFEST` 增列 `--feature` 会重写 87 编译单元 + 108 per-tool 副本 + 60 技能镜像（EAS 逐文件枚举）；字节上限余量实测充足（最大段 2389 → 约 2409 B < 2500 B）；`test_feedback_step_reference_form.py` 与 `test_docs_step_injection.py` 只刷新陈旧尺寸注释、阈值断言不变；`test_compile_propagation_order.py` 同趟补强 `--feature` 传播断言。
- **PA9 — `test_expression_compatibility.py` 同趟更新**：`skills/internal/create-checklist/SKILL.md` 从 `_FEATURE_087_BANNER_ONLY` 移出，改为带新内容 markers 的 authored allowance（不削弱其它条目）；`templates/commands/checklist.md` 的 stage allowance 与 `sanitize-materials` 的既有 markers 保留；该测试引用的 069a 清单归档路径缺陷属既存基线（C-D1），本线不修。
- **PA10 — 边界裁定沿用**：`pre-analyze-check.py --stage` 三值不变；driver 修改限 `stage-prompts.md` § Deterministic Gates 一行 checklist U4 指针（镜像同步）；U4 复跑命令 `validate-checklist.py <new checklist> --requirements <spec-dir>/requirements.md --json`，完成条件 exit 0 且 `status=ok`。
- **PA11 — 证据落点类与范围**：证据落点类 = `.specify/specs/127-deterministic-checklist-gate/test-evidence/`、`.specify/specs/127-deterministic-checklist-gate/checkpoints/` 与 `.specify/specs/127-deterministic-checklist-gate/checklists/`（后续阶段 dated checklist 产物类）下全部文件，加 spec 根 `.specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt`（T002 冻结产出）与 `.specify/specs/127-deterministic-checklist-gate/baseline-failed.txt`（implement 起点全量槽位经 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4）（路径族谓词）；`requirements.md` 在 plan 阶段只读（不改 FR/SC/Input）；`checklists/` 后续阶段新增 dated checklist 产物显式纳入允许集。
- **PA12 — 零新机制**：无新守护进程/linter 服务/登记表/第二规则副本/新目录/新 `.gitignore` 规则；新校验器只由 `create-checklist`（生成后）与 driver U4（复跑）以及测试按路径调用；框架源先行、镜像由既有生成器产出。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表从 `.specify/constitution.md` v1.23.0 的 26 条现行原则动态派生（`^### <numeral>. <name>` 按出现顺序）；判据对象是 plan 阶段的产物与设计裁决；Expected Artifact Set 中 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段交付，其执行合规由 review 按同表复核。

**Core Principles Compliance**（rendered from `.specify/constitution.md` v1.23.0，26 条原则按出现顺序逐条派生）：

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（28 FR / 9 SC）派生；5 份契约 42 条款逐条挂 FR；`feature-ref.md` 给出 FR→条款（28 行）与 SC→证据（9 行）映射 |
| II | Feature-Centric Development | ✅ Pass | Feature 127 在本阶段 `Draft → Planned`（`.specify/features.md` 127 行 + `.specify/features/127-deterministic-checklist-gate.md`）；无其他 Feature 状态变更 |
| III | Intent-Driven Development | ✅ Pass | 委托原文（4 条 backlog）→ 28 FR → 42 契约条款；A-01…A-15、clarify 5 裁决与 PA1…PA12 显式披露全部裁决；Fidelity ledger 在 Summary |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 交付含行为引擎 `scripts/python/validate-checklist.py`（C-01…C-23）与行为/契约守卫 `tests/unit/test_validate_checklist.py`、`tests/contract/test_checklist_validator.py`、`tests/contract/test_checklist_gate.py`（C-37）；implement 按先红后绿落地，非模板类豁免 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册/配置/tier/指令符号链接变更；无新命令或技能 |
| VI | Continuous Quality & Observability | ✅ Pass | 红/绿 fixture 与结构断言把约束变成可判定读数（C-22/C-37）；失败名基线相对冻结基线 `<spec-dir>/baseline-failed.txt`（implement 起点全量槽位经 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4）判零新增；机制侧修复（生成源 manifest、owner 页、守卫）而非实例补丁 |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 独立绑定 Feature 127（clarify reuse-first 复扫保留，A-12）；状态上限 `Planned`；plan 集由已验证规格派生 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数全部来自实读与引擎执行（`research.md` M-01…M-20 + `test-evidence/research-measurements-2026-12-16.txt`）；引擎常量 owner 为代码，规则叙述 owner 为方法指引 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 单一引擎承载结构检查+lint；零新增守护进程/服务/登记系统/第二套规则副本；复用既有 helper/镜像/副本/编译/测试入口（C-40） |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新引擎命名对齐 `validate-requirements.py`/`validate-tasks.py` 家族（Grounded Naming）；无新文档目录；规格布局不变 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：编辑只落框架源（`scripts/`、`templates/`、`shared/`、`skills/`、`src/` 文本），`.specify/` 镜像与 per-tool 副本经既有 sync/regen/compile 生成；修复落机制侧（manifest/owner 页/守卫） |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `script_interface_cli.py`、`doc-consistency-check.py`、`sync-mirrors.py`、`regen-command-copies.py`、`probe-utils.py --action compile-embeds`、`run-tests.sh`；零新生成器 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 把 checklist 质量口径从手写脚本升为可复算门（Task Understanding + Change Validation），claim 以实测读数支撑 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 闭合词汇/阈值唯一定义点 = 引擎模块常量（C-15）；规则叙述/示例 owner = 方法指引（C-27）；模板/技能/命令模板只按指针引用；镜像为机械副本可校验；无第二词表/阈值副本 |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 校验器输出给出逐 check verdict 与带行号 finding；方法指引与模板写作沿用全局基准读者，不新造行话 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 输入错误显式退出 2 不假绿；repo 不可解析显式 `degraded`；plan 实测发现既存 069a 归档路径缺陷（C-D1）与陈旧尺寸注释（C-D2）均已披露并给出边界处置 |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新目录；证据落既有 `test-evidence/`；临时 fixture 走受制裁根 `.specify/.tmp/` 并同操作清理（M-13） |
| XVIII | Grounded Naming | ✅ Pass | 引擎名沿用 `validate-*` 家族与 [[STR-001]]；规则名沿用委托原词（scope-predicate-drift / modal-verb-consistency / credential-channel-cross-reference）；路径即语义 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 单引擎双模式（结构检查默认 / lint opt-in）与单 owner 页（方法指引）收敛信息维度；CLI 标志面最小（C-02/C-07） |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 新测试为小 fixture 与结构断言，经唯一 runner 默认并行档运行；不改 runner 参数；无新慢测或时长注册表 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 新引擎经 `script_interface_cli.py` 提供 `-h/--help`/`--version` 与未知选项拒绝（退出 2），四标签帮助齐全，只读零写盘（C-01/C-02）；不产生新脚本接口违规 |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本阶段在进入与收尾重读目标/规则/范围锚点；方向判定记录于 `test-evidence/plan-audit.md` |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；合并历史评审按既有 git workflow 声明执行；不新增第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；新校验器是内部只读引擎（非 human-facing command）；现有面朝向不变 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文在 requirements `**Input**` 逐字承载（SC-008）；本 plan 的 Summary 携带 fidelity ledger（`source_span`/`kind`/`target_span`，按原文序，无 dropped） |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 零新增未忽略路径/临时目录；证据落既有 `test-evidence/`；临时 fixture 在 `.specify/.tmp/` 下并已清理；不新增 `.gitignore` 规则 |

**Gates Status**: ✅ All gates pass — 26/26 rows Pass，无 Fail / Partial 行。

**Re-check after Phase 1**: 2026-12-16 — 设计产物（`data-model.md`、5 份契约 C-01…C-42、`quickstart.md`、`feature-ref.md`、`research.md`）落盘后复跑本表：26 行维持 Pass。复检要点：① 42 条款与 FR-001…FR-028 全覆盖（`feature-ref.md` 映射表）；② 常量/阈值单一定义与 pointer 引用（C-15/C-27）在方法指引/模板/技能之间一致；③ 引擎接口/退出码/JSON schema 在 `data-model.md` 与 `engine-interface.contract.md` 一致；④ 变更集 ⊆ Expected Artifact Set ∪ 证据落点类（含 `test-evidence/`、`checkpoints/` 与 `checklists/` 下全部文件，加 spec 根 `coverage-baseline.txt` 与 `baseline-failed.txt`；SC-009 五要件）；⑤ Fact Impact Sweep 的 affected 文件全部进入 Expected Artifact Set。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — 单一引擎以 `--lint` 模式承载三条机械 lint，不建兄弟脚本/模块

- **decision**: 四项结构检查、soft-cap 检查与三条机械 lint 同落 `scripts/python/validate-checklist.py` 一个模块（默认结构模式五项检查；`--lint` 模式切换规则集，闭合常量同源单一拥有）。
- **antithesis**: 新建兄弟模块或兄弟脚本（如 `scripts/python/lint-checklist.py`）承载三条 lint；当 lint 规则预计独立演化、或单文件体量需要物理拆分时它更优——职责边界清晰、可单独演进与发布。
- **binding_constraints**:
  - pole_a: FR-010 与 FR-014 要求三条 lint 以同一校验器引擎的 `--lint` 模式实现、闭合常量同源单一模块并沿用同一接口契约；两套脚本会复制常量与接口探针面。
  - pole_b: 单引擎载荷 = 四结构检查 + soft-cap 检查 + 三 lint + 常量 + 两阶段解析器，模块规模与回归面集中，评审须同时看两套规则。
- **discriminating_evidence**: 检查既有校验器家族（`validate-requirements.py` 555 行、`validate-tasks.py` 704 行）是否均为单文件 CLI 并复用同一 `script_interface_cli.py` helper，且 requirements FR-010 是否把「同一校验器引擎的 `--lint` 模式」钉为裁定；结果二值：单文件同形成立且 FR-010 钉死（决策成立）/ 任一无（反题成立）。实测（M-01/M-02、requirements FR-010）：**两者皆真**。
- **expected_sacrifice**: SC-002 Source ↓ 单模块同时维护结构检查与 lint 两套规则面，任一内部改动共享解析器与常量，回归面集中在同一文件、测试须覆盖两种模式。
- **revision_trigger**: 连续两个版本出现引擎内 lint 与结构检查相互回归 ≥2 次，或单文件体量超过既有家族最大（704 行）两倍（>1408 行）→ 重开，评估拆分兄弟模块并同步修订 FR-010/FR-014。

### T-002 — requirements 缺失与显式非法 --repo 坚持退出 2，仅默认仓库根不可解析降级

- **decision**: `--requirements` 显式或默认推导缺失/不可读/不可解析一律退出 2；显式 `--repo` 非存在目录 → 退出 2；仅未给 `--repo` 且默认仓库根不可解析（非 git 工作树）时 `file-line` 检查降级（`degraded` + `repo-unresolvable` warning；无 error finding 时总 `status=degraded`、存在 error finding 时按 C-06 优先级为 `error`；无 error 时退出 0）。
- **antithesis**: requirements 缺失同样降级——跳过锚解析与追溯率判定、只跑可判的检查并报 `status=degraded`；当用户希望对孤立 checklist（无同目录 requirements）仍获得部分结构读数时它更优——可用性更高。
- **binding_constraints**:
  - pole_a: FR-004、FR-006 与 Edge Cases 明确要求 requirements 缺失/不可解析按退出码 2 报输入错误，不得静默判绿；离开 requirements 无法判定追溯底线与悬空锚。
  - pole_b: 对独立 checklist 严格退出 2 使其余检查完全不可用，调用方拿不到任何部分读数。
- **discriminating_evidence**: 读取 requirements FR-004 / FR-006 / Edge Cases 与 FR-008 文本、contract C-04，确认 requirements 缺失败语义是否显式退出 2、显式非法 `--repo` 是否退出 2、默认仓库根不可解析是否显式 degraded；结果二值：三处均明示（决策成立）/ requirements 缺失败未钉死（反题成立）。实测（requirements FR-004/FR-006/FR-008 + Edge Cases + contract C-04）：**三处均明示**。
- **expected_sacrifice**: SC-001 Source ↓ 缺少 `requirements.md` 时校验器不给出部分结构读数（调用方只得到退出 2 错误）；create-checklist 与 driver U4 在输入缺失时必须显式停下而非收部分结果。
- **revision_trigger**: 出现 ≥2 次「合法独立 checklist 因缺 requirements 无法运行」的真实用例 → 重开，评估在 FR-004/FR-006 增设显式 opt-in 降级开关并同步契约与测试。

### T-003 — Wrap-up `--feature` 修在生成源并全量传播，不手补编译段

- **decision**: 在 `scripts/python/run-determination.py` 的 `ARG_MANIFEST["determine"]["source"]` 增列 `--feature`，经 `probe-utils.py --action compile-embeds` 全量重编译并向 87 编译单元、108 per-tool 副本、60 技能镜像传播。
- **antithesis**: 只在 `create-checklist/SKILL.md` 的 `AUTO-GENERATED` 编译段手工补 `--feature <FEATURE>`（或仅改该单文件），避免全仓编译面大扇出；当只求最小 diff 且不担心下一次编译覆盖时它更优——变更面最小。
- **binding_constraints**:
  - pole_a: FR-020 要求修复落生成源并经 `compile-embeds` 整体重编译，MUST NOT 手改编译段（下一次编译即漂移）；`compile-embeds --check` 以零漂移为判据。
  - pole_b: 全量传播会改写 87 个编译单元 + 108 个副本 + 60 个镜像，评审与镜像同步成本高、合并面大。
- **discriminating_evidence**: 检查 `run-determination.py` parser 是否已接受 `--feature`、`probe-utils.py` 渲染器是否仅从 manifest 取参、手改编译段是否会被 `compile-embeds --check` 判漂移；结果二值：三问皆真（决策成立）/ 任一否（反题成立）。实测（M-08、M-12、M-09）：parser L1664 已接受；渲染器 manifest-driven L1037–1044；基线 check 零漂移且以 drift 判 stale → **三问皆真**。
- **expected_sacrifice**: SC-004 Source ↓ 本特性触及 87 编译单元 + 108 副本 + 60 镜像的机制级扇出，评审需复核完整性而非单点；字节上限余量约消耗 20 B/段（最大段 2389 B → 约 2409 B，仍低于 2500 B）。
- **revision_trigger**: `compile-embeds` 若新增「按单元重编译」能力，或全量扇出在连续两个特性中出现合并冲突 ≥2 次 → 重开，评估按单元渲染并同步修订传播契约。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/127-deterministic-checklist-gate/
├── requirements.md      # Specification（requirements / clarify 输出；plan 只读）
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output — Q1–Q8、M-01…M-20、C-D1…C-D6
├── data-model.md        # Phase 1 output — E-1…E-15、I-01…I-12、V-01…V-15
├── quickstart.md        # Phase 1 output — S-1…S-4
├── contracts/           # Phase 1 output — 五份契约（42 条款 C-01…C-42）
├── feature-ref.md       # Phase 1 output — 交付根、镜像映射、FR→条款（28 行）、SC→证据（9 行）
├── coverage-baseline.txt # T002 冻结的条款覆盖基线（证据落点类路径族）
├── baseline-failed.txt   # implement 起点全量槽位冻结的失败名基线（证据落点类路径族）
├── test-evidence/       # 阶段证据（research-measurements / plan-gates / plan-audit / plan.jsonl 等）
├── checklists/          # 阶段 checklist 产物（dated checklist；证据落点类路径族）
├── checkpoints/         # 驱动检查点（既有）
├── tasks.md             # Phase 2 output (/speckit.tasks command — NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
scripts/python/validate-checklist.py                       # new: 只读引擎（4 结构检查 + soft-cap 检查 + --lint 三规则 + 常量）
scripts/python/run-determination.py                        # modify: ARG_MANIFEST["determine"]["source"] += --feature
templates/checklist-template.md                            # modify: **Readers**: / **Reading scenario**:
templates/commands/checklist.md                            # modify: 阈值表述按 owner 指针收敛（+ 编译面）
shared/guidelines/checklist-methodology.md                 # modify: soft-cap 收敛 + 校验/lint 规则与红/绿示例（owner）
skills/internal/create-checklist/SKILL.md                  # modify: 调用校验器/verdict 证据/指针化阈值（+ 编译面）
skills/internal/sanitize-materials/SKILL.md                # modify: layout/migration 指引点名 unknown-residue 修复入口
skills/external/sdd-loop-driver/references/stage-prompts.md # modify: § Deterministic Gates checklist U4 一行指针
src/specify_cli/__init__.py                                # modify: 两处 unknown-residue 拒绝理由文本对齐
docs/reference/commands/migrate.md                         # modify: unknown-residue 行文本对齐
tests/unit/test_validate_checklist.py                      # new: 引擎红/绿 + 接口行为测试
tests/contract/test_checklist_validator.py                 # new: CLI/JSON schema/退出码契约测试
tests/contract/test_checklist_gate.py                      # new: 模板/方法指引/Wrap-up/sanitize/driver/分发守卫
tests/contract/test_compile_propagation_order.py           # pinned-test: 补强 --feature 传播断言
tests/contract/test_feedback_step_reference_form.py        # pinned-test: 刷新实测尺寸注释（阈值不变）
tests/contract/test_docs_step_injection.py                 # pinned-test: 刷新实测尺寸注释（预算不变）
tests/contract/test_review_p1_recheck_waiver.py            # pinned-test: §5 recheck 保留 + 校验器调用断言
tests/contract/test_expression_compatibility.py            # pinned-test: create-checklist authored allowance
tests/integration/test_store_layout_migration_us1_us2.py   # pinned-test: 保留 unknown-residue 断言 + 修复入口断言
tests/integration/test_store_layout_migration_us3_us6.py   # pinned-test: 同上
```

编译面与镜像扇出（由既有生成器产出，逐文件列于下表 Expected Artifact Set）：

```text
templates/commands/<27 compiled>.md                        # compiled faces (27) via probe-utils compile-embeds
skills/{external,internal}/<60 skills>/SKILL.md            # compiled faces (60) via probe-utils compile-embeds
.{claude/commands,.github/prompts,.opencode/command,.qoder/commands}/speckit.<stem>*  # 108 per-tool copies via regen-command-copies.py
.specify/{templates,shared,scripts,skills}/...             # mirrors via sync-mirrors.py --write (scripts strict)
```

**Structure Decision**: 本特性在既有框架仓布局上新增 **4 个源/工程文件**——只读引擎 `scripts/python/validate-checklist.py` 与 3 个测试模块（`tests/unit/test_validate_checklist.py`、`tests/contract/test_checklist_validator.py`、`tests/contract/test_checklist_gate.py`），其余为既有文件的加法/钉值编辑（模板、方法指引、技能、命令模板、驱动参考、`src` 文本、migrate 文档、受钉测试、注册表）及既有生成器产生的编译面/副本/镜像扇出；零新顶层目录、零新运行时目录、零新服务。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete. Enumerates every artifact this spec creates or modifies; the review-side derivation rule stays with `shared/workflow/acceptance-hardening.md` § Review Composition.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| .specify/specs/127-deterministic-checklist-gate/plan.md | standard-spec-stage | create | 本文件 |
| .specify/specs/127-deterministic-checklist-gate/research.md | standard-spec-stage | create | Phase 0 八问调研 |
| .specify/specs/127-deterministic-checklist-gate/data-model.md | standard-spec-stage | create | E/I/V 设计投影 |
| .specify/specs/127-deterministic-checklist-gate/quickstart.md | standard-spec-stage | create | S-1…S-4 |
| .specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md | standard-spec-stage | create | C-01…C-07 |
| .specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md | standard-spec-stage | create | C-08…C-16 |
| .specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md | standard-spec-stage | create | C-17…C-23 |
| .specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md | standard-spec-stage | create | C-24…C-32 |
| .specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md | standard-spec-stage | create | C-33…C-42 |
| .specify/specs/127-deterministic-checklist-gate/feature-ref.md | standard-spec-stage | create | 交付根与 FR/SC 映射 |
| .specify/specs/127-deterministic-checklist-gate/tasks.md | standard-spec-stage | create | Phase 2 output（`/speckit.tasks`）；本阶段不创建，但它是本制品集成员 |
| .specify/specs/127-deterministic-checklist-gate/verification.md | standard-spec-stage | create | implement 阶段产出（`/speckit.implement`）；本阶段不创建，但它是本制品集成员 |
| .specify/specs/127-deterministic-checklist-gate/requirements.md | standard-spec-stage | modify | requirements/clarify 已建立；plan 阶段只读，不改 FR/SC/Input |
| scripts/python/validate-checklist.py | feature-delivery | create | 只读确定性 checklist 校验器 + `--lint` 模式（[[STR-001]]） |
| .specify/scripts/python/validate-checklist.py | feature-delivery | create | 镜像（`sync-mirrors.py --write` 生成；`scripts` strict） |
| scripts/python/run-determination.py | feature-delivery | modify | `ARG_MANIFEST["determine"]["source"]` 增列 `--feature`（[[STR-003]]） |
| .specify/scripts/python/run-determination.py | feature-delivery | modify | 镜像（同上） |
| templates/checklist-template.md | feature-delivery | modify | 头部 meta 块新增 `**Readers**:` / `**Reading scenario**:`（[[STR-004]]/[[STR-005]]） |
| .specify/templates/checklist-template.md | feature-delivery | modify | 镜像（同上） |
| templates/commands/checklist.md | feature-delivery | modify | 阈值表述指针化 + 编译面 `--feature <FEATURE>` |
| shared/guidelines/checklist-methodology.md | feature-delivery | modify | soft cap 收敛 + 校验器/lint 规则与红/绿示例（owner 页） |
| .specify/shared/guidelines/checklist-methodology.md | feature-delivery | modify | 镜像（同上） |
| skills/internal/create-checklist/SKILL.md | feature-delivery | modify | 调用校验器 + verdict 证据 + 阈值指针化（+ 编译面） |
| .specify/skills/internal/create-checklist/SKILL.md | feature-delivery | modify | 镜像（同上） |
| skills/internal/sanitize-materials/SKILL.md | feature-delivery | modify | layout/migration 指引点名 `/speckit.sanitize --lane layout`（[[STR-002]]；+ 编译面） |
| .specify/skills/internal/sanitize-materials/SKILL.md | feature-delivery | modify | 镜像（同上） |
| skills/external/sdd-loop-driver/references/stage-prompts.md | feature-delivery | modify | § Deterministic Gates 的 checklist U4 一行指针 |
| .specify/skills/sdd-loop-driver/references/stage-prompts.md | feature-delivery | modify | 镜像（同上） |
| src/specify_cli/__init__.py | feature-delivery | modify | 两处 `unknown-residue` 拒绝理由纯文本对齐 [[STR-002]] |
| docs/reference/commands/migrate.md | feature-delivery | modify | `unknown-residue` 行同指 [[STR-002]] |
| templates/commands/analyze.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/anchor.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/clarify.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/derive.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/docs.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/feedback.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/goal.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/history.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/implement.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/improve.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/instructions.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/interview.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/measure.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/plan.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/requirements.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/research.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/review.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/sanitize.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/seal.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/session.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/skills.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/status.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/tasks.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/team.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/todo.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| templates/commands/tools.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/coaching-skills/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/create-docs/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/create-pages/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/create-skills/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/database-utils/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/document-utils/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/draw-diagram/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/git-utils/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/humanize-conclusion/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/improve-docs/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/improve-skills/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/merge-skills/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/sdd-house-keeping/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/sdd-loop-driver/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/sdd-project-setup/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/ssh-utils/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/study-code/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/external/study-online/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/analyze-artifacts/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/archive-session/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/clarify-artifact/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/code-review/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/collect-evidence/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/create-agent/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/create-plan/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/create-requirements/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/create-tasks/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/create-team/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/create-tools/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/debt-audit/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/decide-batch/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/derive-architecture/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/implement-feature/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/improve-agent/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/improve-team/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/improve-tools/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/manage-agents/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/manage-constitution/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/manage-features/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/manage-feedback/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/manage-goal/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/manage-history/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/manage-instructions/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/manage-todo/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/memory-recall/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/memory-record/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/research-feature/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/review-feature-quality/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/review-sdd-process/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/run-agent/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/run-interview/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/run-skills/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/run-team/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/seal-artifact/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/self-improvement/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/study-kb/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/summarize-project/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| skills/internal/view-team/SKILL.md | feature-delivery | modify | compiled face：Run Determination 行渲染 `--feature <FEATURE>`（`--feature` manifest 传播） |
| .claude/commands/speckit.analyze.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.analyze.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.analyze.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.analyze.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.anchor.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.anchor.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.anchor.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.anchor.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.checklist.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.checklist.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.checklist.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.checklist.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.clarify.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.clarify.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.clarify.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.clarify.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.derive.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.derive.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.derive.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.derive.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.docs.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.docs.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.docs.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.docs.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.feedback.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.feedback.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.feedback.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.feedback.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.goal.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.goal.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.goal.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.goal.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.history.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.history.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.history.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.history.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.implement.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.implement.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.implement.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.implement.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.improve.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.improve.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.improve.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.improve.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.instructions.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.instructions.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.instructions.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.instructions.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.interview.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.interview.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.interview.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.interview.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.measure.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.measure.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.measure.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.measure.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.plan.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.plan.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.plan.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.plan.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.requirements.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.requirements.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.requirements.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.requirements.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.research.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.research.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.research.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.research.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.review.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.review.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.review.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.review.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.sanitize.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.sanitize.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.sanitize.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.sanitize.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.seal.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.seal.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.seal.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.seal.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.session.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.session.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.session.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.session.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.skills.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.skills.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.skills.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.skills.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.status.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.status.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.status.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.status.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.tasks.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.tasks.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.tasks.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.tasks.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.team.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.team.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.team.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.team.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.todo.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.todo.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.todo.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.todo.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .claude/commands/speckit.tools.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .github/prompts/speckit.tools.prompt.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .opencode/command/speckit.tools.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .qoder/commands/speckit.tools.md | feature-delivery | modify | per-tool command copy（`regen-command-copies.py` 再生） |
| .specify/skills/coaching-skills/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/create-docs/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/create-pages/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/create-skills/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/database-utils/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/document-utils/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/draw-diagram/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/git-utils/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/humanize-conclusion/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/improve-docs/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/improve-skills/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/merge-skills/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/sdd-house-keeping/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/sdd-loop-driver/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/sdd-project-setup/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/ssh-utils/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/study-code/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/study-online/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/analyze-artifacts/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/archive-session/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/clarify-artifact/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/code-review/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/collect-evidence/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/create-agent/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/create-plan/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/create-requirements/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/create-tasks/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/create-team/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/create-tools/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/debt-audit/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/decide-batch/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/derive-architecture/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/implement-feature/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/improve-agent/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/improve-team/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/improve-tools/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/manage-agents/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/manage-constitution/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/manage-features/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/manage-feedback/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/manage-goal/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/manage-history/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/manage-instructions/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/manage-todo/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/memory-recall/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/memory-record/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/research-feature/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/review-feature-quality/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/review-sdd-process/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/run-agent/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/run-interview/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/run-skills/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/run-team/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/seal-artifact/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/self-improvement/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/study-kb/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/summarize-project/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| .specify/skills/internal/view-team/SKILL.md | feature-delivery | modify | skill mirror（`sync-mirrors.py --write` 生成） |
| tests/unit/test_validate_checklist.py | pinned-test | create | 引擎红/绿 fixture、接口契约与退出码测试 |
| tests/contract/test_checklist_validator.py | pinned-test | create | CLI/JSON schema/退出码/确定性契约测试 |
| tests/contract/test_checklist_gate.py | pinned-test | create | 模板/方法指引/Wrap-up/sanitize/driver/init 分发守卫 |
| tests/contract/test_compile_propagation_order.py | pinned-test | modify | 补强 manifest 携带 `--feature` 与编译面渲染断言 |
| tests/contract/test_feedback_step_reference_form.py | pinned-test | modify | 刷新实测尺寸注释；`MAX_SECTION_BYTES = 2500` 断言不变 |
| tests/contract/test_docs_step_injection.py | pinned-test | modify | 刷新实测尺寸注释；`< 2500` 预算断言不变 |
| tests/contract/test_review_p1_recheck_waiver.py | pinned-test | modify | §5 recheck 形态保留 + 校验器调用断言 |
| tests/contract/test_expression_compatibility.py | pinned-test | modify | create-checklist 从 banner-only 移入 authored allowance |
| tests/integration/test_store_layout_migration_us1_us2.py | pinned-test | modify | 保留 `unknown-residue` 断言 + 修复入口字面量断言 |
| tests/integration/test_store_layout_migration_us3_us6.py | pinned-test | modify | 同上 |
| .specify/features/127-deterministic-checklist-gate.md | lifecycle-target | modify | `Draft → Planned` + plan 事实与状态跟踪 |
| .specify/features.md | lifecycle-target | modify | 127 行状态 `Draft → Planned` + Last Updated（表头与数据行同趟） |

- **Lifecycle target**: present — `.specify/features/<ID>.md` 详情文件与 `.specify/features.md` 索引行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。
- **Evidence-sink class**: `.specify/specs/127-deterministic-checklist-gate/test-evidence/`、`.specify/specs/127-deterministic-checklist-gate/checkpoints/` 与 `.specify/specs/127-deterministic-checklist-gate/checklists/`（后续阶段 dated checklist 产物类）下全部文件，加 spec 根 `.specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt`（T002 冻结产出）与 `.specify/specs/127-deterministic-checklist-gate/baseline-failed.txt`（implement 起点全量槽位经 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 产生并冻结；owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4）（路径族谓词，机械复算；两者均不属于 EAS 逐文件成员枚举，按 C-39 与 EAS 并集构成允许差异集，EAS 成员计数 292 不变）。
- **Fan-out closure**: 87 编译单元（27 命令 + 60 技能 `SKILL.md`，其中 `templates/commands/checklist.md`、`skills/internal/create-checklist/SKILL.md`、`skills/internal/sanitize-materials/SKILL.md` 已在上表列出，余 84 个已在上表逐文件列出）、108 per-tool 命令副本（其中 checklist 命令的 4 副本亦在上表逐文件列出）与 60 技能镜像（其中 2 个技能镜像已在上表列出，余 58 个已在上表逐文件列出）由共享源扇出闭包机械枚举；`tests/contract/test_checklist_gate.py` 以 `AUTO-GENERATED` banner 与 `regen-command-copies.py` 目录枚举断言真实扇出与清单相等（C-34/C-37）。

### Mirror Obligations

**Baseline measured before the edit**（2026-12-16，`research.md` M-12）：`python3 scripts/python/probe-utils.py --action compile-embeds --check` → `87 units, zero drift`（rc 0）；`python3 scripts/python/regen-command-copies.py --check` → rc 0；`python3 scripts/python/sync-mirrors.py --check` → rc 0（`templates/` 23、`skills/external/` 540、`skills/internal/` 163、`agents/` 20、`scripts/` 140、`shared/` 140 全部 byte-identical；六条 projection ok）；`doc-consistency-check.py --faces reader --path templates/checklist-template.md` → fail（`reader-declaration-missing`，预期现状）。判据为**本 spec 触及的镜像对无 NEW drift**；绝不写预先断言的绝对通过。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `scripts/python/validate-checklist.py` | `.specify/scripts/python/validate-checklist.py`（pair `scripts → .specify/scripts`，**strict**） | `sync-mirrors.py --check` 与编辑前基线比较无新增漂移；`cmp` 逐字节一致 |
| `scripts/python/run-determination.py` | `.specify/scripts/python/run-determination.py`（同上） | 同上 |
| `templates/checklist-template.md` | `.specify/templates/checklist-template.md`（pair `templates → .specify/templates`，排除 `commands`，lenient） | 同上 |
| `shared/guidelines/checklist-methodology.md` | `.specify/shared/guidelines/checklist-methodology.md`（pair `shared → .specify/shared`，lenient） | 同上 |
| `skills/internal/create-checklist/SKILL.md`、`skills/internal/sanitize-materials/SKILL.md` | `.specify/skills/internal/.../SKILL.md`（pair `skills/internal → .specify/skills/internal`，lenient，排除 `site`） | 同上 |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | `.specify/skills/sdd-loop-driver/references/stage-prompts.md`（pair `skills/external → .specify/skills`，lenient，排除 `site`/`internal`） | 同上 |
| `scripts/python/run-determination.py` manifest → 87 编译单元 | `templates/commands/*.md`（27）与 `skills/**/SKILL.md`（60）经 `probe-utils.py --action compile-embeds` 重编译 | `compile-embeds --check` 零漂移；全量单元渲染 `--feature <FEATURE>` |
| `templates/commands/*.md`（27 编译命令） | `.claude/commands/speckit.<stem>.md`；`.github/prompts/speckit.<stem>.prompt.md`；`.opencode/command/speckit.<stem>.md`；`.qoder/commands/speckit.<stem>.md`（108 副本，`regen-command-copies.py` 全量再生；NO `.specify/templates/commands/` mirror — retired） | `regen-command-copies.py --check` 与编辑前基线比较无新增漂移；副本内容随模板再生成 |
| 60 个技能 `SKILL.md` 源 | `.specify/skills/**/SKILL.md`（60 镜像，`sync-mirrors.py --write`） | `sync-mirrors.py --check` 无新增漂移；`cmp` 逐字节一致 |
| `src/specify_cli/__init__.py`、`docs/reference/commands/migrate.md`、`tests/*`、规格子树、registry 载体 | —（无镜像 / 无分发义务） | 登记为 no-mirror surfaces；`feature-ref.md` § 镜像映射同表 |

## Fact Impact Sweep

**Record shape**: this section carries one instance of the fact-impact-sweep record as defined by `templates/plan-template.md` § `## Fact Impact Sweep`（record-shape owner）；本 spec 的契约与 `data-model.md` 不复写该形状。

**Scope**: `tests/`（`--include=*.py`）——扫描面判据是「既有钉住断言的宿主树」；本特性变更的 token/计数/措辞若会改动既有断言，只可能通过 `tests/` 下的断言发生。所有命令以仓库根为相对基准、可复算。
**Reading**: hits — `affected: 9 test files / 9 fact entries`（`test_compile_propagation_order.py`、`test_feedback_step_reference_form.py`、`test_docs_step_injection.py`、`test_review_p1_recheck_waiver.py`、`test_expression_compatibility.py`、`test_store_layout_migration_us1_us2.py`、`test_store_layout_migration_us3_us6.py`、`test_stage_class_wiring.py`、`test_humanize_command_surface.py`；`test_expression_compatibility.py` 跨 F10/F12 只计一次；后两个字节钉守卫模块经 review-repair-r1 补记为 F7 affected）；其余命中全部 `coincidental`。

### F1 — token: 新引擎与新守卫文件名

- **pattern**: `'validate-checklist|validate_checklist|test_checklist_gate|test_checklist_validator|checklist-validator'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'validate-checklist|validate_checklist|test_checklist_gate|test_checklist_validator|checklist-validator' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16；grep rc=1）。

### F2 — token: 新规则名 / 检查标签 / 闭合常量标识符

- **pattern**: `'scope-predicate-drift|modal-verb-consistency|credential-channel-cross-reference|chk-contiguous|forbidden-leading|soft-cap-overflow-undeclared|soft-cap|TRACEABILITY_FLOOR_PERCENT|SOFT_CAP_ITEMS|FORBIDDEN_LEADING|TRACE_MARKERS|MODAL_VERBS|CREDENTIAL_TERMS|CHANNEL_TERMS'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'scope-predicate-drift|modal-verb-consistency|credential-channel-cross-reference|chk-contiguous|forbidden-leading|soft-cap-overflow-undeclared|soft-cap|TRACEABILITY_FLOOR_PERCENT|SOFT_CAP_ITEMS|FORBIDDEN_LEADING|TRACE_MARKERS|MODAL_VERBS|CREDENTIAL_TERMS|CHANNEL_TERMS' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16；grep rc=1）。

### F3 — wording/count: 被删除的阈值副本（create-checklist / 命令模板）

- **pattern**: `'soft cap 40|soft-capped at 40|soft cap 40 items|≥80%|80 %'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'soft cap 40|soft-capped at 40|soft cap 40 items|≥80%|80 %' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16；grep rc=1）。

### F4 — token: 溢出声明字面 `**Overflow**`

- **pattern**: `'\*\*Overflow\*\*|Overflow'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE '\*\*Overflow\*\*|Overflow' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16；grep rc=1）。

### F5 — token: `unknown-residue` 与修复入口字面量

- **pattern**: `'unknown-residue'`；`'--lane layout'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'unknown-residue' tests/ --include='*.py'`；`grep -rn --include='*.py' -- '--lane layout' tests/`
- **hits**:
  - affected `tests/integration/test_store_layout_migration_us1_us2.py:323` — current: `assert "unknown-residue" in container["reason"]` — expected re-pin: keep assertion + add `assert "/speckit.sanitize --lane layout" in container["reason"]`（C-36/C-38；既有断言不变）
  - affected `tests/integration/test_store_layout_migration_us3_us6.py:169,171,284` — current: `container["current"] == "unknown-residue"` / `"unknown-residue" in reason` / `"unknown-residue" in container["reason"]` — expected re-pin: keep all + add repair-entry literal assertion（C-36/C-38）
  - coincidental `tests/integration/test_migrate_us2_safety.py:10,172,186` — reason: docstring 与 `"unknown-residue" in container["reason"]` 子串断言；文案对齐保留该子串，无断言变更。
  - coincidental `tests/fixtures/store-layout-105/builders.py:22` — reason: fixture 注释描述聚合器角色（unknown-residue 场景），不改该 fixture。
  - `--lane layout` 零命中（同一命令 rc=1）：新字面量断言由 `tests/contract/test_checklist_gate.py` 新增。

### F6 — token: 编译面新增占位 `--feature <FEATURE>` 与 `--feature` 既有命中

- **pattern**: `'--feature <FEATURE>'`；`'--feature'`；`'source args when available'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn --include='*.py' -- '--feature <FEATURE>' tests/`；`grep -rn --include='*.py' -- '--feature' tests/`；`grep -rn 'source args when available' tests/ --include='*.py'`
- **hits**:
  - `--feature <FEATURE>` 零命中（zero-hit reading，新增断言由 `test_checklist_gate.py` 与 `test_compile_propagation_order.py` 提供）。
  - affected `tests/contract/test_compile_propagation_order.py`（无既有 `--feature` 字面命中；同趟补强断言：manifest source 含 `--feature` 且编译面渲染 `--feature <FEATURE>`，见 C-38）。
  - coincidental `tests/contract/test_sdd_loop_driver_wrapup_accounting.py:86,113,114` — reason: 断言 driver U4 文案含 `--feature` 与 feedback-step owner 文案 `--feature <requirement-key>`/`--feature-id`；本线不改那些文本，无断言变更。
  - coincidental `tests/contract/test_feedback_entry_schema.py:32`、`tests/integration/test_memory_preservation.py:180`、`tests/integration/test_feedback_command_record.py:32`、`tests/contract/test_seal_engine_contract.py:48`、`tests/contract/test_declared_branch_check.py:128,166`、`tests/integration/test_seal_074_round.py:259`、`tests/fixtures/non-disposable/corpus-a1/scripts/python/closure-acceptance-check.py:24,25,59,490,491,543,544,555,556,558,559,581,582,1793,1808,1810` — reason: 其它引擎 CLI 的 `--feature`/`--feature-detail` 标志与调用，与本线 manifest 渲染无关。
  - coincidental `tests/contract/test_engine_face_contract.py:187,331` — reason: 断言 `source args when available` 在编译面存在；加 `--feature` 不删改该串，C-20/C-21 断言不变量不变。
  - coincidental（其余 `--feature` 同形命中均属其它 CLI/夹具域，无断言变更）。

### F7 — count/bytes: 编译面字节上限、字节钉与陈旧尺寸注释

- **pattern**: `'MAX_SECTION_BYTES|2389|2135|1777|BASELINE_SHA256|UNCHANGED_SHA256'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'MAX_SECTION_BYTES|2389|2135|1777|BASELINE_SHA256|UNCHANGED_SHA256' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_feedback_step_reference_form.py:39` — current: `# convention line), growing the largest compiled face to ~2135 B. The budget rises` — expected re-pin: comment `~2135 B` → `~2409 B`（2389 B baseline + 20 B `--feature <FEATURE>` placeholder；implement 重测确认）while `MAX_SECTION_BYTES = 2500` (L43) unchanged.
  - affected `tests/contract/test_docs_step_injection.py:163` — current: `# args-manifest inline; the compiled command face grew to ~1777 B. Budget` — expected re-pin: comment `~1777 B` → `~2028 B`（2008 B baseline + 20 B；implement 重测确认）while `< 2500` assertion unchanged.
  - affected `tests/contract/test_stage_class_wiring.py:176,234` — current: `BASELINE_SHA256` pins the seven stage templates' wiring-card-stripped bytes; `UNCHANGED_SHA256` pins `docs.md` / `humanize.md` — expected re-pin: re-measure the seven stage rows and the `docs` row after the `--feature <FEATURE>` compiled fan-out（断言强度不变；review-repair-r1）and keep the module in the related-suite / GATE-1 list.
  - affected `tests/contract/test_humanize_command_surface.py:1824-1851` — current: `test_wc13_stage_class_pin_remeasured` re-asserts the humanize pin and every `BASELINE_SHA256` stage row — expected re-pin: same-trip re-measure via `test_stage_class_wiring.py`（review-repair-r1）and keep the module in the related-suite / GATE-1 list.
  - coincidental `tests/contract/test_feedback_step_reference_form.py:43,169,171` — reason: 常量定义与断言比较逻辑；阈值不变、不削弱。
  - coincidental `tests/contract/test_stateful_skill_notice.py:41,267,269` — reason: 独立 2500 B 上限（技能 Wrap-up 段）；最大段含增量仍约 2409 B < 2500 B，无断言变更。
  - coincidental `tests/contract/test_requirements_convention_entry_points.py:61` — reason: 注释引用兄弟上限常量；不改该测试。

### F8 — token: create-checklist §5 recheck 形态钉值

- **pattern**: `'recheck-<date>-<topic>.md|append-only'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'recheck-<date>-<topic>.md\|append-only' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_review_p1_recheck_waiver.py:5,6,49,52,53` — current: `§5` recheck literals assertions — expected re-pin: text unchanged for these assertions（§5 编辑保留全部字面量）；同趟新增 `validate-checklist.py` 在 §5 的调用断言（C-38）。
  - coincidental `tests/contract/test_exec_quant_engine.py:717`、`test_exec_quant_aggregate.py:11,634,681`、`test_green_point_claim.py:590`、`test_clarify_semantic_completeness.py:13,301,303,309,329`、`test_constitution_double_landing.py:495`、`test_sdd_observer_lifecycle.py:156`、`test_script_interface_contract.py:303` — reason: 其它领域（append-only 记录/历史/观测器）的同形词；不读 create-checklist §5。

### F9 — token: checklist 模板/方法指引路径引用

- **pattern**: `'checklist-methodology|checklist-template'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'checklist-methodology\|checklist-template' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_user_facing_comprehension_section.py:73` — reason: `UNPOINTED_BY_STRUCTURE` 名单含 `checklist-methodology.md`（指令面不指向它的既有结构）；本线不改 instructions。
  - coincidental `tests/contract/test_shared_reference_rewrite.py:35`、`test_shared_reference_directory.py:20`、`tests/integration/test_shared_dir_install.py:14`、`tests/integration/test_zero_sdd_workflow_references.py:102` — reason: 共享参考目录的既有成员名单/安装断言；文件仍在位（内容扩展不影响成员存在）。

### F10 — wording: 069a allowance 三处（expression_compatibility）

- **pattern**: `'create-checklist|templates/commands/checklist'` in `tests/contract/test_expression_compatibility.py`
- **scope**: `tests/contract/test_expression_compatibility.py`
- **command**: `grep -rn 'create-checklist\|templates/commands/checklist' tests/contract/test_expression_compatibility.py`
- **hits**:
  - affected `tests/contract/test_expression_compatibility.py:204,941` — current: `"internal/create-checklist"` in `FROZEN_SKILLS` (unchanged) and `"skills/internal/create-checklist/SKILL.md"` in `_FEATURE_087_BANNER_ONLY` — expected re-pin: remove the path from `_FEATURE_087_BANNER_ONLY` and add an authored `ALLOWED_POST_BASELINE_CHANGES` entry with new content markers（`validate-checklist.py`、`checklist-validator-`）；roster/counts unchanged.
  - coincidental `tests/contract/test_expression_compatibility.py:898` — reason: stage templates allowance loop already covers `templates/commands/checklist.md` with `spec:<spec 目录名>`/`--action lookup`/`owner-unavailable` markers；本线编辑保留这些 markers，无条目变更。
  - coincidental `tests/contract/test_expression_compatibility.py:118` — reason: `checklist` 在 `FROZEN_COMMANDS` 名单（不新增/删除命令）。

### F11 — token: reader 声明标记 `**Readers**` / `Reading scenario`

- **pattern**: `'\*\*Readers\*\*|Reading scenario'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE '\*\*Readers\*\*|Reading scenario' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_doc_consistency_checker.py`（8 行）、`tests/unit/test_doc_consistency_rules.py`（2 行）、`test_bilingual_expression.py`（4 行）、`test_document_structure_gate.py`（4 行）、`test_expression_gates_doc.py`（2 行）、`test_expression_gate_wiring.py`（2 行）、`tests/integration/test_expression_line_pilot.py`（1 行）— reason: 均 pin reader 面既有标记语法/窗口或文档声明样例；本线新增模板的两行使用同一语法，不触发这些断言变更。

### F12 — token: 模板/技能/命令来源路径与读者面引用

- **pattern**: `'create-checklist|sanitize-materials|checklist\.md'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'create-checklist\|sanitize-materials\|checklist\.md' tests/ --include='*.py'`（经 `-l` 与逐文件复核）
- **hits**:
  - coincidental `tests/contract/test_migration_distribution.py:146`、`tests/contract/test_run_skills_wiring.py:45`、`tests/contract/test_skill_layer_visibility_guards.py:64`、`tests/contract/test_objective_analysis_gate.py:61`、`tests/contract/test_measurement_instruments.py:69`、`tests/contract/test_self_improvement_conformance.py:50` — reason: 技能/命令名册与绑定表（成员存在不变；本线不改名册）。
  - coincidental `tests/contract/test_sanitize_template.py`、`tests/contract/test_sanitize_retention_lane.py`、`tests/contract/test_sanitize_renumber_lane.py`、`tests/contract/test_seal_archive_gate.py:516`、`tests/contract/test_confirmation_gates_sweep.py:87` — reason: 断言 sanitize-materials 既有 lane/红线/markers 与模板越薄委派；本线只在 Layout lane 加法补 unknown-residue 修复入口行，保留全部既有断言文本与 markers。
  - coincidental `tests/contract/test_status_gate_owner.py:14` — reason: 文档性说明提及 `templates/commands/checklist.md`；无断言变更。
  - coincidental `tests/contract/test_shipped_surface_client_neutrality.py:53` — reason: `sanitize-materials` 已在 `KNOWN_DEBT` 豁免名单；新增 `/speckit.sanitize --lane layout` 不命中禁形（`Feature NNN`/`req NNN`/spec 路径）。
  - affected（经 F10 计入）`tests/contract/test_expression_compatibility.py` — 见 F10。

### F13 — count: 编译面单位/副本/镜像计数（硬编码常量）

- **pattern**: `'87 units|108 per-tool|60 skill mirrors'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE '87 units|108 per-tool|60 skill mirrors' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16；grep rc=1）。表面集合由 filesystem glob 派生（非硬编码 87/60），manifest 变动不改变单元集合；相关计数断言（`MIN_SURFACES`/`checked >= 60`）在 `test_feedback_step_reference_form.py` / `test_compile_propagation_order.py` 中按派生值判断，不被触发变更。

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this plan carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 框架源与 `.specify/` 镜像在本线触达面逐字节一致（编辑前基线），且既有同步脚本（sync-mirrors / regen-command-copies / compile-embeds）可在本仓运行 | M-12：`sync-mirrors.py --check` rc 0（六对 byte-identical，六条投影 ok）；`compile-embeds --check` 87 units zero drift；`regen-command-copies.py --check` rc 0 | verified | — |
| EP-002 | `doc-consistency-check.py --faces reader` 按 `READER_MARKERS` 与 40 非空行窗口判定，当前 checklist 模板缺两行声明 | M-04：`--faces reader --path templates/checklist-template.md` → `reader-declaration-missing` rc 1；`READER_MARKERS` L44–46、`READER_WINDOW = 40` L48 | verified | — |
| EP-003 | `pre-analyze-check.py` 的 `--stage` 花名册为 requirements/plan/tasks（有声明层覆盖入口），当前不接受 `checklist` | M-01/M-08：`pre-analyze-check.py` L99–103 `STAGES` 三值、L211–216 `_DECLARED_STAGES`；声明层 `driver-gate-roster.yaml` stages 同三值 | verified | — |
| EP-004 | `run-determination.py --action determine` 的 parser 接受 `--feature`/`--feature-id`，而 `ARG_MANIFEST.determine.source` 未列出二者；`probe-utils.py` 的编译面从该 manifest 渲染占位 | M-08：`ARG_MANIFEST` L103–113；parser `--feature` L1664–1667；`probe-utils.py` `_IDENTITY_FLAGS` L945 与 manifest 渲染 L1037–1044 | verified | — |
| EP-005 | 既有校验器家族（validate-requirements / validate-tasks）与 `script_interface_cli` helper 提供可复用的接口形态与 `-h/--help`/`--version` 约定 | M-01/M-02：`validate-requirements.py` 555 行 `LABELS` 6 项退出 0/1/2；`validate-tasks.py` 704 行；`script_interface_cli.py` 642 行；helper 采用 `_sig_guard`/`_sig_configure` | verified | — |
| EP-006 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集 `tests/` 下的新增测试模块，且既有失败名可经 implement 起点全量槽位冻结为名字级基线 `<spec-dir>/baseline-failed.txt`（`scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt`，owner = implement 阶段 E2 台账（状态脊 test-budget 围栏）/ implement U4） | M-14：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_validate_tasks_green_semantics.py` → 9 tests collected rc 0；`run-tests.sh --help` 列出 `--names-out` 与 `--full` | verified | — |
| EP-007 | `specify init` 的资产复制覆盖 `templates/`、`shared/`、`scripts/`、`skills/` 到 fresh 工作区（含更新后的 checklist 模板、方法指引与校验器） | M-13：受制裁临时根实测 `specify_cli.copy_local_templates(project, "claude", "sh")` → `.specify/templates/checklist-template.md`（1857 B）、`.specify/shared/guidelines/checklist-methodology.md`（9256 B）、`.specify/scripts/python/validate-requirements.py`（scripts 树整树复制入口，26321 B）、`.specify/skills/internal/create-checklist/SKILL.md`（10624 B）均存在；`.specify/scripts/python/` 59 个 `.py` 被复制；临时目录已清理 | verified | — |
| EP-008 | `sanitize-materials` 的 layout lane（L1–L4 / `anchor-layout-migrate.py`）在位；`skills/internal/sanitize-materials/SKILL.md` 当前无 `unknown-residue` 字样，`specify migrate` 拒绝报文写手动修复入口 | M-11：`SKILL.md` 510 行 Layout lane 起于 L399；`src/specify_cli/__init__.py` L4543–4553、L5111–5117；`docs/reference/commands/migrate.md` L83；既有断言只检查子串 `unknown-residue` | verified | — |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else. The dependency set these rows are extracted from MUST be declared in this section.

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `003`: `.specify/features/003-checklist-command.md`（无 spec 目录 / 无 `verification.md`）
- `010`: `.specify/features/010-requirements-command.md`（无 spec 目录 / 无 `verification.md`）
- `114`: `.specify/features/114-driver-stability-hardening.md`, `.specify/specs/114-driver-stability-hardening/verification.md`
- `115`: `.specify/features/115-closure-hard-gate.md`, `.specify/specs/115-closure-hard-gate/verification.md`
- `119`: `.specify/features/119-driver-gate-batch.md`, `.specify/specs/119-driver-gate-batch/verification.md`

三源抽取读数（M-18，实测）：五份详情均无 `## Deferred` 节；`114` / `115` / `119` 的 `verification.md` 状态行全部 `pass`（无 `blocked|deferred|partial` 行）；`119` 的 `deferred_tasks=` 为空；`003` / `010` 无 `verification.md`。合计 **0 行**待处置定位符，以哨兵行记录零行读数。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | — | not-applicable | — | — | 零行读数：`114`（SC-001…007 pass）、`115`（SC-001…006 pass）、`119`（SC-001…008 pass，`deferred_tasks=` 空）无待处置状态行；`003`/`010` 无 verification；五份详情无 `## Deferred`。本行处置抽取为空的读数，不连接任何源行 |

## Complexity Tracking

N/A — Constitution Check 26 行全部 Pass，无 Fail / Partial 行需要理由。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-16):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 15 entities（E-1…E-15）+ 12 invariants（I-01…I-12）+ 15 validation rules（V-01…V-15） |
| Contracts | `contracts/` | 5 files, 42 clauses（C-01…C-42）：`engine-interface`（C-01…C-07）、`check-rules`（C-08…C-16）、`lint-rules`（C-17…C-23）、`template-methodology-wiring`（C-24…C-32）、`adjacent-distribution-guard`（C-33…C-42） |
| Quickstart | `quickstart.md` | 4 scenarios（S-1 流程推演无命令；S-2 新引擎与守卫运行 per-example disclaimed with premises；S-3 镜像/编译/副本基线核对 executed 实测；S-4 分发面实测 + disclaimed with premises） |
| Feature reference | `feature-ref.md` | 共享交付根 10 条 + 编译面扇出闭包 + 镜像映射 + FR→条款 28 行 + SC→证据 9 行 + 跨特性边界 6 行 + 注册与生命周期 |
| Research | `research.md` | Q1–Q8 + M-01…M-20 + C-D1…C-D6 |
| Evidence | `test-evidence/research-measurements-2026-12-16.txt` / `plan-gates.txt` / `plan-audit.md` / `plan.jsonl` | dated 实测、确定性门读数、同作者审计、E3 stage-status 行 |

契约形态读数（2026-12-16，`clause_extract.py` 按条款解析器语义逐文件复算）：五份契约的条款定义行（`- **C-NN** ...`）形态 `md-bold-closed`，clause id 连续 C-01…C-42；`pre-analyze-check --stage plan` 的 clause 提取读数见 `test-evidence/plan-gates.txt`（以该门实际输出为准，本节不预写计数）。
