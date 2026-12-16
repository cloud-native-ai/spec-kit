# Implementation Plan: 128-requirements-sc-acceptance — Requirements SC Acceptance（需求模板与 SC 验收门）

**Branch**: `128-requirements-sc-acceptance` | **Date**: 2026-12-16 | **Spec**: `.specify/specs/128-requirements-sc-acceptance/requirements.md`
**Requirement → Feature**: `128-requirements-sc-acceptance` → Feature 128 Requirements SC Acceptance（需求模板与 SC 验收门）
**Input**: Specification from `.specify/specs/128-requirements-sc-acceptance/requirements.md`（22 FR / 10 SC / 3 shared strings / 14 assumptions / 8 RS / 8 EP；clarify 5 条裁决已回写），`.specify/constitution.md` v1.23.0，本阶段 Phase 0 实测（`research.md`、`test-evidence/plan-baseline.txt`、`test-evidence/plan-sweep-readings.txt`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段以单一设计成文链落地（research → contracts → data-model → quickstart/feature-ref → plan → gates → 同作者审计 → registry），后件消费前件落盘输出，按 `single-unit` 串行；无并发 dispatch/settle 区间读数，故 `effective=not_evaluated`。

## Summary

把 2026-12-16 feedback 消化 backlog 行 390 / 385 的切片落成三个共用同一组模板/规则/门禁面的增量交付：

- **requirements 模板三节**：`templates/requirements-template.md` 在 `## Success Criteria` 后、`## Shared Strings` 前新增 `[[STR-001]]`（Assumptions，声明类 spec 必填，≥1 非空条目或显式 `None`）、`[[STR-002]]`（Open Questions，可选、仅非阻塞、`Q-NN` + 处置）、`[[STR-003]]`（Architecture，可选、需求级语境、详细设计归 plan）三节及作者指引；`scripts/python/validate-requirements.py` 新增确定性标签 `assumptions-required`（作用域 = 声明 `**Flow Class**` 的 spec；legacy 豁免；`None` 或非空条目判绿）；工作流/清单/文档接线到唯一 owner `shared/guidelines/requirements-guidelines.md`。
- **technology-agnostic 类作用域例外**：唯一 owner `shared/guidelines/requirements-guidelines.md` 新增 `## Technology-Agnostic Exception (类作用域例外)` 节（expression 严格 technology-agnostic；execution 仅允许可机器观测验收面所需的路径/脚本命令/协议/版本等载体且仍须陈述可测结果；三边界条件；类别开关只读 `**Flow Class**` 声明行，经 `scripts/python/flow-class-check.py --action lookup`，不按内容推断）；模板注释、`create-requirements` step 11、指南 checklist 三条 / Quick Rules / Success Criteria Guidelines、`docs/reference/commands/requirements.md` 消除无条件矛盾表述并改为类作用域措辞或 owner 指针。
- **SC→acceptance scenario 计划门**：`templates/plan-template.md` 新增必填映射节 `## Success Criteria Acceptance Coverage`（列 `SC` / `Acceptance scenario` / `Verification path / evidence`，置于 H2 序列末位以保护既有相邻性 pin）；语义唯一 owner `shared/workflow/acceptance-hardening.md` 新节 `## Success Criteria Acceptance Coverage`；检查名 `sc-acceptance-coverage`（blocking、不入 `strict_exempt`）登记进 `shared/declarations/facts/driver-gate-roster.yaml`，实现落在既有 `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` 的 `--stage plan`（复用 `G-plan-fact` 调用点，无新算子行、无新命令）；覆盖链接来源 (a) requirements Acceptance Scenarios 块内显式 SC 引用 或 (b) plan 映射表有效行；未覆盖 SC、未定义 SC 引用、空场景/空证据单元均 blocking 并点名 SC ID；确定性、类中立、无网络/模型判断；既有 plan 阶段 fixture 同趟补齐覆盖链接。
- **划界与纪律**：相邻四点（expression-class Phase-1 artifacts 无条件、post-remediation restatement sweep 仅一跳、derived-count revisit、constitution sync propagation 固定模板）明确不纳入且 owner 规则段落零改动；每条新规则定义点计数 = 1（owner 页 / 声明层 / 引擎）；零新机制；受钉测试同趟维护（`PLAN_H2_SEQUENCE`、`REQUIREMENTS_CHECKS`、`test_checker_form.py` 豁免集、`test_expression_gate_wiring.py` 内联 fixture 等）；框架源经 `sync-mirrors.py` 投影到 `.specify/` 镜像、经 `specify init` 分发。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md`；按 requirements `**Input**` 原文出现序）：

- `source_span`: `Input 用户授权原文「处理所有的feedback,对于较大的改动可以使用并发的子代理执行sdd-loop-driver技能进行完整的sdd流程」` · `kind`: `carried` · `target_span`: `requirements.md **Input** 逐字承载；本 plan 由 requirements.md 派生（C-401）`
- `source_span`: `Input backlog 390「requirements 模板缺 Assumptions/Open Questions 与 architecture 章节」` · `kind`: `carried` · `target_span`: `Summary 交付面 1 / C-101…C-109`
- `source_span`: `Input backlog 390「technology-agnostic 指南与 execution-class 契约规范冲突需声明例外」` · `kind`: `carried` · `target_span`: `Summary 交付面 2 / C-201…C-206`
- `source_span`: `Input backlog 390「SC→acceptance scenario 计划门」` · `kind`: `carried` · `target_span`: `Summary 交付面 3 / C-301…C-309`
- `source_span`: `Input backlog 385「expression-class Phase-1 artifacts 仍无条件; SC 验收场景门禁缺; post-remediation restatement sweep 仅一跳; derived-count revisit; constitution sync propagation 固定模板」` · `kind`: `carried` · `target_span`: `Summary 交付面 3 + 划界段 / C-402（四点不纳入，门禁缺 ↔ 交付面 3）`

Fidelity load-bearing classes: 范围量词（三节、全仓消费面、四条相邻点、每条 SC）→ 交付面 1–3 与 C-402；质量约束（必填/可选、类作用域边界、blocking 点名、MUST NOT 改写）→ C-102…C-105、C-202…C-206、C-301…C-302；受众与受益（需求作者、评审者、下游项目）→ Summary 与 C-107、C-404；情态与顺序（MUST / MUST NOT；定稿前运行门禁；三节位于 Success Criteria 后 Shared Strings 前——见 C-101）→ C-101、C-303、C-305。

## Technical Context

**Language/Version**: Markdown 模板/规则/技能/文档 + CPython `>=3.8` 标准库 only（修改既有 `scripts/python/validate-requirements.py` 与 `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`；`pyproject.toml` 既有 `requires-python = ">=3.8"`；零新增第三方依赖）。
**Primary Dependencies**: 既有引擎消费——`scripts/python/validate-requirements.py`、`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`、`scripts/python/flow-class-check.py`、`scripts/python/scan-confirmation-gates.py`、`scripts/python/sync-mirrors.py`、`src/specify_cli/__init__.py` 的 `copy_local_templates`、`scripts/bash/run-tests.sh`（唯一测试入口）。
**Storage**: 无新存储、无新运行时目录；设计制品与证据落 `.specify/specs/128-requirements-sc-acceptance/`（含 `test-evidence/`）；新测试 fixture 落 `tests/fixtures/requirements-sc-acceptance/`。
**Testing**: `bash scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`，缺省并行档）。plan 阶段为文档型阶段：不运行 pytest，E3 stage-status 行记 `status=not-run-docs-only`（`test-evidence/plan.jsonl`，stage_base `297151456`）；确定性门与只读测量落 `test-evidence/plan-gates.txt` 与 `plan-baseline.txt`。implement 阶段以红先/绿后跑 4 个新契约模块与受影响套件，并按冻结基线（requirements FR-019 绑定：implement 起点 `baseline` 槽位全量运行捕获的 `<spec-dir>/baseline-failed.txt`；槽位/全量口径/路径拼写/比较形态 owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2，`--names-out` 运行形态 owner `.specify/skills/internal/implement-feature/SKILL.md` § Test runs）做失败名差。
**Target Platform**: 框架仓（framework source + `.specify/` 镜像 + 本仓 live）；下游项目经 `sync-mirrors.py` 与 `specify init` 抵达；tests 在 Linux 运行。
**Project Type**: 框架源码（模板 / 规则 owner 页 / 技能 / 声明层 / 两个既有确定性引擎 + 契约测试）；无 UI、无网络、无常驻服务。
**Performance Goals**: 无运行时性能 SLA；新增校验与门禁检查为纯文本解析，毫秒级；不留常驻进程。
**Constraints**: 变更集 MUST ⊆ Expected Artifact Set ∪ 证据落点类（基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c`，SC-007 五要件见 C-409）；零新机制/服务/命令/第二分类数据（FR-020）；既有 `.specify/specs/` 目录与仓内既有脏文件 MUST NOT 改写；新校验/门禁作用域避免存量回退（声明类 49/49 含本规格合规；legacy 未声明豁免；旧 plan 不追溯重写）；确认门控扫描基线 30 blocking / 0 violations 零新增违规；镜像 MUST 由 `sync-mirrors.py` 产出且逐字节一致；每条新规则定义点计数 = 1；新增规范正文满足双语、可理解性、Grounded Naming、Closed-Set Claims。
**Scale/Scope**: 契约 4 份（34 条款）；数据模型 10 实体 / 5 校验规则 / 9 不变量；quickstart 6 场景（0–5）+ teardown；Expected Artifact Set 77 成员（standard-spec-stage 13 / feature-delivery 58 / pinned-test 4 / lifecycle-target 2，另列证据落点类）；新契约测试 4 模块 + 新 fixture 26 文件 + 既有 fixture 7 文件更新。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Core Principles Compliance**（从 `.specify/constitution.md` v1.23.0 的 26 条现行原则按出现顺序动态派生）：

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已澄清 `requirements.md`（22 FR / 10 SC）派生；4 份契约 34 条款逐条承载 FR；`feature-ref.md` 给出 FR→条款与 SC→证据映射 |
| II | Feature-Centric Development | ✅ Pass | Feature 128 在本阶段 `Draft → Planned`（registry 行 + 详情文件 + `## Planned Delivery`）；无其他 Feature 状态变更 |
| III | Intent-Driven Development | ✅ Pass | 三条交付面逐条追到 backlog 原文与 FR；设计决策 D-1…D-8 与 A-01…A-14 / clarify 5 裁决显式披露 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 两个既有引擎的行为扩展（`assumptions-required` 标签、`sc-acceptance-coverage` 检查）与模板/规则变更均配红先契约测试（4 个新模块 + fixture 红/绿矩阵）；`run-tests.sh` 唯一入口；无模板类豁免 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册 / 配置 / tier / 符号链接变更；无新命令或技能 |
| VI | Continuous Quality & Observability | ✅ Pass | 门禁与校验输出确定性可复跑读数；基线（30/0、零漂移、49/49）实测记录；机制侧修复（模板 + owner 页 + 引擎 + 声明层）而非实例补丁 |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 独立绑定 Feature 128；状态上限 `Planned`；plan 集由已验证规格派生 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数全部来自实读/实跑（`plan-baseline.txt`、`plan-sweep-readings.txt`）；规则语义 owner 与引擎行为 owner 分离且按路径引用 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 零新服务 / 守护进程 / linter / 登记系统 / 第二分类数据 / 新命令；门禁复用既有 plan 入口与声明层；模板只承载骨架与指针 |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新增 fixture 目录 `tests/fixtures/requirements-sc-acceptance/` 用小写 kebab-case 且路径即语义；新增测试模块沿用既有 pytest snake_case 命名（`test_*_contract.py`）；不触保留名 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：改动落 framework source，经既有 `sync-mirrors.py` 投影 `.specify/` 镜像、经 `specify init` 分发；本 spec 自身带 `## Assumptions`/`## Open Questions`/`## Architecture` 与 `## Success Criteria Acceptance Coverage` |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `validate-requirements.py`、`pre-analyze-check.py`、`flow-class-check.py`、`scan-confirmation-gates.py`、`sync-mirrors.py`、`copy_local_templates`、`run-tests.sh`；零新生成器 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 强化 Task Understanding（三节与架构语境）、Change Validation（SC 覆盖计划门与类作用域例外）、Learning Capture（指针与单一 owner） |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 三节契约与例外 → `requirements-guidelines.md`；覆盖语义 → `acceptance-hardening.md`；算子/调用点 → `expression-gates.md`；检查名 → `driver-gate-roster.yaml`；模板只承载骨架与指针；定义点计数 = 1（C-403 / SC-009） |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 新增模板指引与清单项按既定读者面写作；模板/技能指针携带定位上下文；不新造行话 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 现有 plan 阶段 fixture 缺口（M-9）归类为同趟纠正（C-308）并在 plan 披露；无静默修补；同作者审计与异常行按要求执行 |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 新目录 `tests/fixtures/requirements-sc-acceptance/` 位于既有 `tests/fixtures/` 约定下，路径即语义；不创建顶层/运行时目录；证据落既有 `test-evidence/` |
| XVIII | Grounded Naming | ✅ Pass | 名称取自 requirements 的 Shared Strings 与既有兄弟形态：`assumptions-required`、`sc-acceptance-coverage`、`## Success Criteria Acceptance Coverage`、`## Technology-Agnostic Exception (类作用域例外)`、`## Section Contract (三节契约)` |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 每条新规则落在读者预期位置：模板头骨架 + 注释指引、owner 页按节组织、门禁在既有 plan 入口产出命名 finding |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 新契约测试为小 fixture 文本测试，经唯一 runner 默认并行档运行；不改 runner 参数；无慢测或时长注册表 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 仅修改既有只读脚本（`validate-requirements.py`、`pre-analyze-check.py`）；无新脚本、无新选项；`--help`/`--version` 与未知选项拒绝语义由既有接口守卫继续覆盖 |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 阶段进入与收尾重读规则与目标；方向判定记录于 `test-evidence/plan-audit.md` |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；合并历史评审按既有 git workflow 声明执行；不新增第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；`create-requirements` / `create-plan` 保持 `internal`，`/speckit.requirements` / `/speckit.plan` 保持 `external` |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文在 requirements `**Input**` 逐字承载；本 plan Summary 携带 owner 形态 fidelity ledger（`source_span` / `kind` / `target_span`，按原文序，无 `dropped` 条目）；四要件类（范围量词、质量约束、受众与受益、情态与顺序）均显式承载 |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 无新增未忽略 scratch；证据落既有的 `test-evidence/`；临时测量在受制裁根内且不留文件；不触既有 `.gitignore` 与既有脏文件 |

**Gates Status**: ✅ All gates pass — 26/26 rows Pass，无 Fail / Partial 行。

**Re-check after Phase 1**: 2026-12-16 — 设计产物（`research.md`、`data-model.md`、4 份契约、`quickstart.md`、`feature-ref.md`）落盘后复跑本表：26 行维持 Pass。复检要点：① 34 条条款与 FR-001…FR-022 全覆盖（`feature-ref.md`）；② 模板新 H2 追加末位，保护 Constitution Check → Decision Tensions → Project Structure → Fact Impact Sweep 既有相邻性；③ 新检查名仅在 roster 单一登记、不新增算子行；④ Expected Artifact Set 77 成员与 sweep affected 一致；⑤ plan 模板新增文本避开 owner distinctive domain literal。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — SC 覆盖门禁复用既有 plan 阶门禁入口与声明层，而非新建独立门禁脚本或新算子行

- **decision**: 把 SC→acceptance scenario 覆盖检查实现为既有 `pre-analyze-check.py --stage plan` 的一项检查（检查名 `sc-acceptance-coverage` 登记进既有 `driver-gate-roster.yaml` 的 `checks`），复用既有 `G-plan-fact` 调用点与声明层。
- **antithesis**: 新增只读脚本（例如 `scripts/python/check-sc-coverage.py`）并在 `expression-gates.md` 为 plan 阶段新增一个 `G-plan-sc-coverage` 算子行；当团队希望每次 gate 变更都有独立脚本入口、且 plan 门禁可以并行容错扩展时它更优——单脚本接口独立、`--help` 契约清晰。
- **binding_constraints**:
  - pole_a: FR-014 要求接入既有 plan 阶段门禁入口、复用 `G-plan-fact` 调用点，且 MUST NOT 新增命令或常驻服务。
  - pole_b: 每类新判定应有可独立单跑的入口与清晰接口面（独立退出码、独立 `--help` 契约、可脱离 plan 输入单独调用），便于定位与局部测试。
- **discriminating_evidence**: 检查 `pre-analyze-check.py --stage plan` 是否已在既有检查集合内接收 `spec_dir` 与 `requirements.md`/`plan.md` 作为 stage 输入，且其 `add(...)` 是否可挂新检查名而无需改 CLI 选项；结果二值：能 / 不能。实测：能（`run(args)` 在 plan stage 读取两件输入，检查名经 `declared_check` 取 roster 渲染）。
- **expected_sacrifice**: SC-003 Source ↓ 新检查与既有六类 finding 共用同一 JSON 载荷与 `--waive` 键空间，新增检查的失败会与既有检查在同一退出码（1）下合并呈现，评审者需按 `check` 字段区分来源。
- **revision_trigger**: 若同一 plan stage 运行出现 `sc-acceptance-coverage` 与既有检查产生无法按 `check` 区分的重叠 finding ≥2 次 → 重开，评估独立脚本入口并同步修订 `expression-gates.md` 算子表。

### T-002 — Assumptions 必填校验的作用域限定为声明 Flow Class 的 spec，而非全量 requirements 语料

- **decision**: `validate-requirements.py` 的 `assumptions-required` 只在头部声明 `**Flow Class**` 的 spec 上判定（与 `path-marker` 同口径）；未声明类别的 legacy 语料豁免，不追溯改写。
- **antithesis**: 对全部 `requirements.md` 强制要求非空 Assumptions 章节；当仓库已经完成全量语料迁移且希望无声明区的 spec 也被统一约束时它更优——规则无例外、作者无歧义。
- **binding_constraints**:
  - pole_a: FR-003 / FR-022 要求新强制规则避免存量回退且既有 spec 目录与旧 plan 不重写；本树实测 49/49 声明类 spec 合规，未声明语料存在。
  - pole_b: 规则应统一覆盖全部 requirements 语料，不留下「不写声明行即可跳过 Assumptions 校验」的规则缺口，作者无需记住声明行与校验作用域的耦合。
- **discriminating_evidence**: 在声明 `**Flow Class**: execution` 缺 Assumptions 的 fixture 与未声明类别的 legacy fixture 上分别运行 `validate-requirements.py`，看是否仅前者出现 `assumptions-required` finding；结果二值：仅前者 / 两者或零者。
- **expected_sacrifice**: SC-010 Source ↑ 未声明类别的旧规格不获得 Assumptions 强制约束；后续若把全量语料纳入强制，需要另立迁移决策并重跑全量 spec 复验。
- **revision_trigger**: 连续两次全量语料审计发现未声明类别的 legacy spec 出现假设缺失导致的返工 ≥2 次 → 重开，评估在声明行缺省路径上增加标记而不追溯改写的方案。

### T-003 — plan 模板新 H2 `## Success Criteria Acceptance Coverage` 追加为 H2 序列末位，而非插在 Summary / Constitution Check 附近

- **decision**: 把 `## Success Criteria Acceptance Coverage` 作为 `templates/plan-template.md` H2 序列的最后一项（`## Phase 1: Design Artifacts Summary` 之后），并同趟重钉 `PLAN_H2_SEQUENCE` 为 12 项。
- **antithesis**: 把覆盖映射节插在 `## Constitution Check` 之后、`## Decision Tensions` 之前（或 `## Project Structure` 之前），让读者在技术上下文之后立刻看到 SC 映射；当模板尚未被相邻性契约钉住、且读者希望映射靠近需求时它更优。
- **binding_constraints**:
  - pole_a: 既有契约测试钉住 `Constitution Check → Decision Tensions → Project Structure` 与 `Decision Tensions → Project Structure → Fact Impact Sweep` 的相邻性（`test_decision_tension_contract.py` / `test_plan_fact_impact_contract.py` 的相邻性断言），模板改动 MUST NOT 破坏既有 pin。
  - pole_b: 新映射节 MUST 保持必填且被 gate 读取，不得因位置改变而降低可见性或省略填写。
- **discriminating_evidence**: 在模板 H2 列表上检查新节插入点是否与既有相邻对冲突；结果二值：插入点在相邻对之间（破 pin）/ 不在（保 pin）。实测候选位置中 `Phase 1: Design Artifacts Summary` 之后为唯一无相邻性冲突的位置。
- **expected_sacrifice**: SC-003 Source ↓ 覆盖节在 plan 文档中位于 Phase 1 摘要之后，读者需读至文末才见映射表；`PLAN_H2_SEQUENCE` pin 与相关文档同步重钉一次。
- **revision_trigger**: 若后续 plan 评审连续两次指出 SC 映射在文末难以发现 ≥2 次 → 重开，评估把该节上移并同步修订相邻性契约的允许序列。

### T-004 — technology-agnostic 例外以类作用域措辞 + 单一 owner 指针写入既有 owner 页，而非各消费面内联例外正文

- **decision**: 在 `shared/guidelines/requirements-guidelines.md` 新增独立小节承载类作用域例外与三边界条件；模板、技能、清单、命令文档只写类作用域措辞并引用该节指针。
- **antithesis**: 在各消费面（模板注释、step 11、checklist 三条、命令文档）分别内联一小段例外说明；当消费面独立分发、读者不会打开 owner 页时它更优——无需跳转即可看到规则。
- **binding_constraints**:
  - pole_a: FR-008 / FR-017 要求例外与三边界条件有单一 owner 且定义点计数 = 1；宪法 XIV 禁止多处手写规则正文。
  - pole_b: FR-009 要求所有消费面消除无条件矛盾绝对表述，读者不打开 owner 页也应知道规则按类作用域。
- **discriminating_evidence**: 检索三边界条件正文（如「验收面而非内部实现设计」等特征句）在仓内的定义点数量，看是否为 1 而消费面只含指针/类作用域短句；结果二值：=1 / ≥2（或 0）。
- **expected_sacrifice**: SC-002 Source ↓ 消费面读者若要判定 execution 类边界需沿 owner 指针打开 `requirements-guidelines.md`；模板与技能各多一条指针维护成本。
- **revision_trigger**: 若后续使用中连续出现 ≥3 次因未打开 owner 页而误判 expression / execution 边界 → 重开，评估在 checklist 内增加短示例而非复制边界清单。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/128-requirements-sc-acceptance/
├── plan.md              # This file
├── research.md          # Phase 0 output (M-1…M-12, D-1…D-8, R-1…R-3)
├── data-model.md        # Phase 1 output (E-1…E-10, V-1…V-5, I-1…I-9)
├── quickstart.md        # Phase 1 output (Scenario 0 executed; Scenarios 1–5 premise-listed)
├── contracts/           # Phase 1 output (4 contracts, 34 clauses)
├── feature-ref.md       # Phase 1 output (FR/SC mapping)
├── tasks.md             # Phase 2 output (/speckit.tasks — NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement)
```

### Source Code (repository root)

```text
templates/                              # requirements-template.md (three sections + guidance), plan-template.md (coverage section)
shared/guidelines/                      # requirements-guidelines.md (three-section contract + technology-agnostic exception owner)
shared/workflow/                        # acceptance-hardening.md (coverage semantics), expression-gates.md (G-req-clarity / G-plan-fact rows)
shared/declarations/facts/              # driver-gate-roster.yaml (+ sc-acceptance-coverage in checks)
skills/internal/create-requirements/    # SKILL.md (step 11 class-scoped; three-section wiring)
skills/internal/create-plan/            # SKILL.md (Step 5 finalization: coverage section + plan gate run)
skills/external/sdd-loop-driver/scripts/ # pre-analyze-check.py (+ sc-acceptance-coverage plan-stage check)
scripts/python/                         # validate-requirements.py (+ assumptions-required label)
docs/reference/commands/                # requirements.md (section list + class-scoped SC wording)
tests/contract/                         # 4 new contract modules + affected pinned tests re-pinned
tests/fixtures/requirements-sc-acceptance/  # new fixture tree (sections / gate / class)
tests/fixtures/acceptance-hardening/    # 6 plan-stage fixture plan.md updated with coverage section
tests/fixtures/expression_line/         # requirements.md gains Assumptions section
```

**Structure Decision**: extends the existing framework-source shape (templates + shared rule owners + internal skills + two existing deterministic engines + contract tests/fixtures); mirrors under `.specify/` are regenerated by `scripts/python/sync-mirrors.py`; no new top-level directory.

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies. This declaration MUST NOT be deferred to review or to implementation.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/128-requirements-sc-acceptance/requirements.md` | standard-spec-stage | modify | requirements/clarify 产出；plan 阶段不改（分析修复归后续阶段） |
| `.specify/specs/128-requirements-sc-acceptance/plan.md` | standard-spec-stage | create | 本文件 |
| `.specify/specs/128-requirements-sc-acceptance/research.md` | standard-spec-stage | create | Phase 0 实测与决策 |
| `.specify/specs/128-requirements-sc-acceptance/data-model.md` | standard-spec-stage | create | E-1…E-10 / V-1…V-5 / I-1…I-9 |
| `.specify/specs/128-requirements-sc-acceptance/contracts/requirements-template-sections.contract.md` | standard-spec-stage | create | C-101…C-109 |
| `.specify/specs/128-requirements-sc-acceptance/contracts/tech-agnostic-exception.contract.md` | standard-spec-stage | create | C-201…C-206 |
| `.specify/specs/128-requirements-sc-acceptance/contracts/sc-acceptance-coverage-gate.contract.md` | standard-spec-stage | create | C-301…C-309 |
| `.specify/specs/128-requirements-sc-acceptance/contracts/scope-and-containment.contract.md` | standard-spec-stage | create | C-401…C-410 |
| `.specify/specs/128-requirements-sc-acceptance/quickstart.md` | standard-spec-stage | create | Scenario 0–5 + teardown |
| `.specify/specs/128-requirements-sc-acceptance/feature-ref.md` | standard-spec-stage | create | FR→clause / SC→evidence |
| `.specify/specs/128-requirements-sc-acceptance/tasks.md` | standard-spec-stage | create | 由 `/speckit.tasks` 产出 |
| `.specify/specs/128-requirements-sc-acceptance/verification.md` | standard-spec-stage | create | 由 `/speckit.implement` 产出 |
| `.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md` | standard-spec-stage | modify | requirements/clarify 产出；后续 checklist 阶段可再更新 |
| `templates/requirements-template.md` | feature-delivery | modify | 三节骨架 + 指引；SC 注释类作用域化；Acceptance Scenarios SC 引用指引 |
| `.specify/templates/requirements-template.md` | feature-delivery | modify | 镜像（`sync-mirrors.py --write` 生成） |
| `templates/plan-template.md` | feature-delivery | modify | 新增 `## Success Criteria Acceptance Coverage`（末位 H2） |
| `.specify/templates/plan-template.md` | feature-delivery | modify | 镜像（同上） |
| `shared/guidelines/requirements-guidelines.md` | feature-delivery | modify | 三节契约 owner 节 + 例外 owner 节 + checklist/Quick Rules/SC Guidelines |
| `.specify/shared/guidelines/requirements-guidelines.md` | feature-delivery | modify | 镜像（同上） |
| `shared/workflow/acceptance-hardening.md` | feature-delivery | modify | 新增 `## Success Criteria Acceptance Coverage` 语义节 |
| `.specify/shared/workflow/acceptance-hardening.md` | feature-delivery | modify | 镜像（同上） |
| `shared/workflow/expression-gates.md` | feature-delivery | modify | `G-req-clarity` 七项标签行 + `G-plan-fact` 行指针 |
| `.specify/shared/workflow/expression-gates.md` | feature-delivery | modify | 镜像（同上） |
| `shared/declarations/facts/driver-gate-roster.yaml` | feature-delivery | modify | `checks` 追加 `sc-acceptance-coverage`（blocking、非 strict_exempt） |
| `.specify/shared/declarations/facts/driver-gate-roster.yaml` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/create-requirements/SKILL.md` | feature-delivery | modify | step 11 类作用域 + 三节接线 + SC 引用指引 |
| `.specify/skills/internal/create-requirements/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `skills/internal/create-plan/SKILL.md` | feature-delivery | modify | Step 5 定稿清单：覆盖节 + 门禁运行（不触 § Phase 1） |
| `.specify/skills/internal/create-plan/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `docs/reference/commands/requirements.md` | feature-delivery | modify | 章节清单与 SC 措辞类作用域化 |
| `scripts/python/validate-requirements.py` | feature-delivery | modify | 新增 `assumptions-required` 标签与判定 |
| `.specify/scripts/python/validate-requirements.py` | feature-delivery | modify | 镜像（scripts pair strict） |
| `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` | feature-delivery | modify | plan stage 新增 `sc-acceptance-coverage` 检查 |
| `.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py` | feature-delivery | modify | 镜像（同上） |
| `tests/contract/test_requirements_sections_contract.py` | feature-delivery | create | 三节 + 校验器 + 接线守卫 |
| `tests/contract/test_tech_agnostic_exception_contract.py` | feature-delivery | create | 例外 owner + 消费面 + 样例判定守卫 |
| `tests/contract/test_sc_acceptance_gate_contract.py` | feature-delivery | create | 覆盖门禁矩阵 + 模板/roster/skill 守卫 |
| `tests/contract/test_requirements_sc_scope_contract.py` | feature-delivery | create | 相邻点/单一 owner/零新机制/分发守卫 |
| `tests/fixtures/requirements-sc-acceptance/sections/valid-declared.md` | feature-delivery | create | 校验器绿 fixture |
| `tests/fixtures/requirements-sc-acceptance/sections/missing-assumptions.md` | feature-delivery | create | 校验器红 fixture（缺节） |
| `tests/fixtures/requirements-sc-acceptance/sections/empty-assumptions.md` | feature-delivery | create | 校验器红 fixture（空节） |
| `tests/fixtures/requirements-sc-acceptance/sections/none-assumptions.md` | feature-delivery | create | 显式 `None` 绿 fixture |
| `tests/fixtures/requirements-sc-acceptance/sections/h3-assumptions.md` | feature-delivery | create | H3 标题绿 fixture |
| `tests/fixtures/requirements-sc-acceptance/sections/legacy-undeclared.md` | feature-delivery | create | legacy 豁免 fixture |
| `tests/fixtures/requirements-sc-acceptance/gate/covered-source-b/requirements.md` | feature-delivery | create | 门禁绿 fixture（plan 表） |
| `tests/fixtures/requirements-sc-acceptance/gate/covered-source-b/plan.md` | feature-delivery | create | 同上 |
| `tests/fixtures/requirements-sc-acceptance/gate/covered-source-a/requirements.md` | feature-delivery | create | 门禁绿 fixture（Acceptance Scenarios SC 引用） |
| `tests/fixtures/requirements-sc-acceptance/gate/covered-source-a/plan.md` | feature-delivery | create | 同上 |
| `tests/fixtures/requirements-sc-acceptance/gate/missing-sc/requirements.md` | feature-delivery | create | 未覆盖 SC 红 fixture |
| `tests/fixtures/requirements-sc-acceptance/gate/missing-sc/plan.md` | feature-delivery | create | 同上 |
| `tests/fixtures/requirements-sc-acceptance/gate/unknown-sc/requirements.md` | feature-delivery | create | 未定义 SC 引用红 fixture |
| `tests/fixtures/requirements-sc-acceptance/gate/unknown-sc/plan.md` | feature-delivery | create | 同上 |
| `tests/fixtures/requirements-sc-acceptance/gate/empty-scenario/requirements.md` | feature-delivery | create | 空场景单元红 fixture |
| `tests/fixtures/requirements-sc-acceptance/gate/empty-scenario/plan.md` | feature-delivery | create | 同上 |
| `tests/fixtures/requirements-sc-acceptance/gate/empty-evidence/requirements.md` | feature-delivery | create | 空验证路径/证据单元红 fixture |
| `tests/fixtures/requirements-sc-acceptance/gate/empty-evidence/plan.md` | feature-delivery | create | 同上 |
| `tests/fixtures/requirements-sc-acceptance/gate/duplicate-invalid/requirements.md` | feature-delivery | create | 同 SC 多行之一无效红 fixture |
| `tests/fixtures/requirements-sc-acceptance/gate/duplicate-invalid/plan.md` | feature-delivery | create | 同上 |
| `tests/fixtures/requirements-sc-acceptance/gate/prose-only/requirements.md` | feature-delivery | create | 仅散文提及红 fixture |
| `tests/fixtures/requirements-sc-acceptance/gate/prose-only/plan.md` | feature-delivery | create | 同上 |
| `tests/fixtures/requirements-sc-acceptance/gate/no-sc/requirements.md` | feature-delivery | create | 无 SC 定义绿 fixture |
| `tests/fixtures/requirements-sc-acceptance/gate/no-sc/plan.md` | feature-delivery | create | 同上 |
| `tests/fixtures/requirements-sc-acceptance/class/execution-sample/requirements.md` | feature-delivery | create | execution 样例（SC 含路径/命令验收载体） |
| `tests/fixtures/requirements-sc-acceptance/class/expression-sample/requirements.md` | feature-delivery | create | expression 样例（SC 含框架实现细节） |
| `tests/fixtures/acceptance-hardening/positive/plan.md` | feature-delivery | modify | 追加覆盖节（既有 plan 阶段 fixture 兼容） |
| `tests/fixtures/acceptance-hardening/inherited-clean/plan.md` | feature-delivery | modify | 同上 |
| `tests/fixtures/acceptance-hardening/inherited-mutation/plan.md` | feature-delivery | modify | 同上 |
| `tests/fixtures/acceptance-hardening/premise-mutation/plan.md` | feature-delivery | modify | 同上 |
| `tests/fixtures/acceptance-hardening/runtime-gap-mutation/plan.md` | feature-delivery | modify | 同上 |
| `tests/fixtures/acceptance-hardening/runtime-zero-row/plan.md` | feature-delivery | modify | 同上 |
| `tests/fixtures/expression_line/requirements.md` | feature-delivery | modify | 追加 `## Assumptions` 非空节（validator 集成 fixture 兼容） |
| `tests/contract/test_expected_artifact_set_contract.py` | pinned-test | modify | `PLAN_H2_SEQUENCE` 11 → 12 项 |
| `tests/contract/test_requirements_checker.py` | pinned-test | modify | `REQUIREMENTS_CHECKS` 追加标签、053 豁免集、内联声明类 fixture 补 Assumptions |
| `tests/contract/test_checker_form.py` | pinned-test | modify | 053 标签豁免集追加 `assumptions-required`（按名豁免带理由） |
| `tests/contract/test_expression_gate_wiring.py` | pinned-test | modify | 内联 `_wired_fixture` 增加覆盖链接 |
| `.specify/features/128-requirements-sc-acceptance.md` | lifecycle-target | modify | `Draft → Planned` + `## Planned Delivery` + plan 证据 |
| `.specify/features.md` | lifecycle-target | modify | 128 行 `Draft → Planned` + Last Updated（表头与数据行同趟编辑） |

- **Lifecycle target**: present — `.specify/features/<ID>.md` 详情文件与 `.specify/features.md` 索引行；登记规则 owner 为 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules，本表不复述。
- Evidence sink (allowed delta class, not members): `.specify/specs/128-requirements-sc-acceptance/test-evidence/` path family plus spec-root evidence files `coverage-baseline.txt` (tasks-stage coverage baseline freeze) and `baseline-failed.txt` (FR-019 frozen baseline / two-slot test-budget list; spelling owned by `skills/external/sdd-loop-driver/references/efficiency-model.md` §2).

### Mirror Obligations

**Baseline measured before the edit**（2026-12-16，`test-evidence/plan-baseline.txt` § A）：`sync-mirrors.py --check` 全部 six pairs `ok`（templates 23 / skills external 540 / skills internal 163 / agents 20 / scripts 140 / shared 140 files, byte-identical）与六条 projection ok——零漂移基线。判据为**本 spec 触及的镜像对无 NEW drift**，绝不写预先断言的绝对通过。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `templates/requirements-template.md` | `.specify/templates/requirements-template.md`（pair `templates → .specify/templates`，排除 commands，lenient） | `python3 scripts/python/sync-mirrors.py --write --only templates` 后 `--check`——与基线比较无新增漂移；`cmp` 该对逐字节一致 |
| `templates/plan-template.md` | `.specify/templates/plan-template.md`（同上） | 同上 |
| `shared/guidelines/requirements-guidelines.md` | `.specify/shared/guidelines/requirements-guidelines.md`（pair `shared → .specify/shared`，lenient） | `--write --only shared` 后 `--check` 无新增漂移；`cmp` 一致 |
| `shared/workflow/acceptance-hardening.md` | `.specify/shared/workflow/acceptance-hardening.md`（同上） | 同上 |
| `shared/workflow/expression-gates.md` | `.specify/shared/workflow/expression-gates.md`（同上） | 同上 |
| `shared/declarations/facts/driver-gate-roster.yaml` | `.specify/shared/declarations/facts/driver-gate-roster.yaml`（同上） | 同上 |
| `skills/internal/create-requirements/SKILL.md` | `.specify/skills/internal/create-requirements/SKILL.md`（pair `skills/internal → .specify/skills/internal`，排除 site，lenient） | `--write --only skills/internal` 后 `--check --only skills/internal` 无新增漂移；`cmp` 一致 |
| `skills/internal/create-plan/SKILL.md` | `.specify/skills/internal/create-plan/SKILL.md`（同上） | 同上 |
| `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` | `.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py`（pair `skills/external → .specify/skills`，排除 site/internal） | `--write --only skills/external` 后 `--check --only skills/external` 无新增漂移；`cmp` 一致 |
| `scripts/python/validate-requirements.py` | `.specify/scripts/python/validate-requirements.py`（pair `scripts → .specify/scripts`，strict） | 同上；strict 不允许镜像侧多余文件 |
| `docs/reference/commands/requirements.md`、`tests/**`、规格子树、registry 载体 | —（无镜像 / 无分发义务） | 登记为 no-mirror surfaces |

## Fact Impact Sweep

**Record shape**: this section carries one instance of the fact-impact-sweep record as defined by `templates/plan-template.md` § `## Fact Impact Sweep` (the record-shape owner); this spec's contracts and `data-model.md` do not redefine it. Do not define a second shape.

**Scope**: `tests/`（每个 facts 按其命令记录的 `--include` 过滤条件；全量输出见 `test-evidence/plan-sweep-readings.txt`） — **Reading**: hits（affected: 6 test files + 1 既有 fixture 改写 `tests/fixtures/expression_line/requirements.md` + 6 plan fixture 改写 `tests/fixtures/acceptance-hardening/*/plan.md`，见 EAS；其余命中全部 `coincidental`；review-repair r1 按 F1/F2 将 `tests/unit/test_pre_analyze_clause_form.py` 与 gate-owner 守卫 `tests/contract/test_isomorphism_map.py` 的扫描面归入 affected，见 F10）。

### F1 — token: 新校验标签 `assumptions-required`

- **pattern**: `assumptions-required`
- **scope**: `tests/`（`--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "assumptions-required" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**: none — explicit zero-hit reading（exit 1；`plan-sweep-readings.txt`）

### F2 — token: 新门禁检查名 `sc-acceptance-coverage`

- **pattern**: `sc-acceptance-coverage`
- **scope**: `tests/`（`--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "sc-acceptance-coverage" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**: none — explicit zero-hit reading（exit 1）

### F3 — token: 新 plan H2 标题 `Success Criteria Acceptance Coverage`

- **pattern**: `Success Criteria Acceptance Coverage`
- **scope**: `tests/`（`--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "Success Criteria Acceptance Coverage" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**: none — explicit zero-hit reading（exit 1）

### F4 — token: 新模板三节标题与问题编号形态

- **pattern**: `Open Questions` / `Q-NN` / `^## Architecture` / `## Assumptions`（test code）
- **scope**: `tests/`（`--include=*.py --include=*.md --include=*.sh`；F4d 仅 `--include=*.py`）
- **commands**:
  - `grep -rn "Open Questions" tests/ --include=*.py --include=*.md --include=*.sh`
  - `grep -rn "Q-NN" tests/ --include=*.py --include=*.md --include=*.sh`
  - `grep -rn "^## Architecture" tests/ --include=*.py --include=*.md --include=*.sh`
  - `grep -rn "## Assumptions" tests/ --include=*.py`
- **hits**:
  - coincidental `tests/derive_fixtures.py:63,279` — reason: derive skill fixture generator texts unrelated to the requirements template (F4a)
  - none — explicit zero-hit readings for `Q-NN` and `^## Architecture` (exit 1)
  - coincidental `tests/contract/test_coaching_expectation_contract.py:190` — reason: a coaching fixture document body, not a requirements-template assertion (F4d)

### F5 — count/label-set pin: validator `LABELS` 6 → 7 与 `REQUIREMENTS_CHECKS`

- **pattern**: `REQUIREMENTS_CHECKS`
- **scope**: `tests/`（`--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "REQUIREMENTS_CHECKS" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**:
  - affected `tests/contract/test_requirements_checker.py:47` — current: `REQUIREMENTS_CHECKS = {` six-label set — expected re-pin: add `"assumptions-required"` member
  - affected `tests/contract/test_requirements_checker.py:59` — current: `REQUIREMENTS_CHECKS_053 = REQUIREMENTS_CHECKS - {"path-marker"}` — expected re-pin: `- {"path-marker", "assumptions-required"}`
  - coincidental `tests/contract/test_requirements_checker.py:6,107,119,541` — reason: read the pin symbol / assert membership dynamically; no assertion text changes
  - coincidental `tests/contract/test_checker_form.py:54,391` — reason: sibling pin reader / existence assertion; no literal change

### F5b — count wording: owner row 的「N 项结构检查」动态核对

- **pattern**: `项结构检查`
- **scope**: `tests/`（`--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "项结构检查" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**:
  - coincidental `tests/contract/test_expression_gates_doc.py:781,786` — reason: the label-count assertion reads `LABELS` live and compares the owner row's Chinese count + label names; no pinned literal changes (`CHINESE_DIGITS` already maps `七`)

### F6 — wording/structure pin: 053 label exemption set `"path-marker"}`

- **pattern**: `"path-marker"}`
- **scope**: `tests/`（`--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "\"path-marker\"}" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**:
  - affected `tests/contract/test_requirements_checker.py:59` — current: `REQUIREMENTS_CHECKS_053 = REQUIREMENTS_CHECKS - {"path-marker"}` — expected re-pin: `- {"path-marker", "assumptions-required"}`
  - affected `tests/contract/test_checker_form.py:313` — current: `for label in VR_CHECKS - {"path-marker"}:` — expected re-pin: `for label in VR_CHECKS - {"path-marker", "assumptions-required"}:` with a named exemption reason comment (053 artifacts not rewritten)

### F7 — count/structure pin: `PLAN_H2_SEQUENCE` 11 → 12 项

- **pattern**: `PLAN_H2_SEQUENCE`
- **scope**: `tests/`（`--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "PLAN_H2_SEQUENCE" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**:
  - affected `tests/contract/test_expected_artifact_set_contract.py:31` — current: 11-entry list ending `"## Phase 1: Design Artifacts Summary",` — expected re-pin: append `"## Success Criteria Acceptance Coverage",` as the 12th entry
  - coincidental `tests/contract/test_expected_artifact_set_contract.py:93` — reason: `assert headings == PLAN_H2_SEQUENCE` reads the pin; assertion text unchanged

### F7b — structure literal: plan H2 `"## Phase 1: Design Artifacts Summary"`

- **pattern**: `"## Phase 1: Design Artifacts Summary"`
- **scope**: `tests/`（`--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rn "\"## Phase 1: Design Artifacts Summary\"" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**:
  - affected `tests/contract/test_expected_artifact_set_contract.py:42` — current: last entry of `PLAN_H2_SEQUENCE` — expected re-pin: new heading line appended after it (same pin block as F7)

### F8 — wording: technology-agnostic 无条件绝对表述

- **pattern**: `technology-agnostic|No implementation details`
- **scope**: `tests/`（`--include=*.py --include=*.md --include=*.sh`）
- **command**: `grep -rnE "technology-agnostic|No implementation details" tests/ --include=*.py --include=*.md --include=*.sh`
- **hits**: none — explicit zero-hit reading（exit 1）

### F9 — scope predicate: declared-class `**Flow Class**`（test code，`--include=*.py`）

- **pattern**: `\*\*Flow Class\*\*`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn "\*\*Flow Class\*\*" tests/ --include=*.py`
- **hits**（43 行 / 9 文件）:
  - affected `tests/contract/test_requirements_checker.py:422` — current: `DECLARED_HEADER = "# Spec\n\n**Flow Class**: execution\n\n"` — expected re-pin: add a valid `## Assumptions` section with a non-empty item to the header constant (keeps `test_path_marker_leaves_the_five_existing_labels_untouched` green)
  - affected `tests/contract/test_requirements_checker.py:536` — current: clean fixture `"# Spec\n\n**Flow Class**: expression\n\n" + "## Success Criteria..."` — expected re-pin: add a valid `## Assumptions` section so exit stays 0
  - coincidental `tests/contract/test_requirements_checker.py:413,520` — reason: comment / absence assertion about the undeclared 053 spec; unchanged
  - coincidental `tests/contract/test_flow_class_spec_declaration.py:6,171,186,188,189,207,223,249,264,290,292,315,319,338,339,341,345,391,395,406,407,466,481,494,507,523,538,545,570` — reason: 069 declaration-grammar tests for `flow-class-check.py`; unrelated to the new validator label
  - coincidental `tests/contract/test_pre_analyze_repo_default.py:54,85` — reason: requirements-stage pre-analyze fixtures (validator not invoked); unchanged
  - coincidental `tests/contract/test_docs_gate_driver.py:70` — reason: comment about `flow_class_of`; unchanged
  - coincidental `tests/contract/test_acceptance_premises.py:811` — reason: flow-class rewrite mutation for the runtime-stack exemption; unchanged
  - coincidental `tests/contract/test_document_structure_gate.py:77` — reason: expression doc-structure fixture; validator not invoked
  - coincidental `tests/fixtures/non-disposable/corpus-a1/scripts/python/closure-acceptance-check.py:607` — reason: copied fixture script text
  - coincidental `tests/unit/test_flow_class_spec_key.py:91,93` — reason: `flow-class-check` unit fixtures; unchanged
  - coincidental `tests/integration/test_expression_line_pilot.py:17,245` — reason: prose about the class read; the fixture data hit is F9b's affected entry

### F9b — scope predicate: declared-class `**Flow Class**`（test markdown / fixtures，`--include=*.md`）

- **pattern**: `\*\*Flow Class\*\*`
- **scope**: `tests/`（`--include=*.md`）
- **command**: `grep -rn "\*\*Flow Class\*\*" tests/ --include=*.md`
- **hits**（36 行 / 36 文件）:
  - affected `tests/fixtures/expression_line/requirements.md:6` — current: file declares `**Flow Class**: expression` with no `## Assumptions` section — expected re-pin: add `## Assumptions` with at least one non-empty item (keeps `test_expression_line_pilot.py` S2 green)
  - coincidental `tests/fixtures/acceptance-hardening/{positive:11, inherited-clean:16, inherited-mutation:18, premise-mutation:14, runtime-gap-mutation:19, runtime-zero-row:15}/requirements.md` — reason: requirements.md itself unchanged; the paired `plan.md` gains the coverage section (see EAS)
  - coincidental 29 further fixture requirements files: `tests/fixtures/seal/**` 13 行（single-spec / merged-clean / seal-refusals 各 spec）、`tests/fixtures/non-disposable/**` 5 行、`tests/fixtures/acceptance-hardening/{audit-history 2, review-implemented-blocked, expected-artifact-missing, smoke-mutation, expr-supporting-only, execution-without-final, ladder-mutation, review-implemented-clean, mixed-path, negative}` 11 行 — reason: not exercised by `validate-requirements.py` or the plan-stage gate; files unchanged

### F10 — behavior: plan 阶段门禁覆盖面（`pre-analyze-check` 引用，`--include=*.py`）

- **pattern**: `pre-analyze-check`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn "pre-analyze-check" tests/ --include=*.py`
- **hits**（19 行 / 15 文件）:
  - affected `tests/contract/test_expression_gate_wiring.py:491` — current: `_wired_fixture` builds requirements with `- **SC-001**: first criterion.` and a plan with only premises/inherited blockers — expected re-pin: add a coverage link (requirements Acceptance Scenarios SC-001 citation or plan `## Success Criteria Acceptance Coverage` row) to the inlined fixture texts; assertion strength unchanged
  - affected `tests/unit/test_pre_analyze_clause_form.py:29` — current: minimal `_spec()` fixture plan carries no SC coverage link — expected re-pin (review F1): add a valid `## Success Criteria Acceptance Coverage` row covering `SC-001` to the `_spec()` fixture plan so the plan-stage gate stays green; assertion strength unchanged
  - affected `tests/contract/test_isomorphism_map.py` (guard-consumption surface; not a hit of this pattern) — current: the isomorphism guard scans the `shared/workflow/expression-gates.md` gate-owner operator column (`CODE_OPERATORS` includes `coverage`) — expected re-pin (review F2): `G-plan-fact` row pointer wording carries no owner-title literal or code-type operator token; the C-304 pointer assertion in `tests/contract/test_sc_acceptance_gate_contract.py:459` follows the reworded pointer (owner path plus semantics-section wording)
  - coincidental `tests/contract/test_acceptance_premises.py:4,67,189` — reason: assertions unchanged; the plan-stage fixture data it reads under `tests/fixtures/acceptance-hardening/{positive,inherited-clean,inherited-mutation,premise-mutation,runtime-gap-mutation,runtime-zero-row}/plan.md` gains a coverage section (EAS feature-delivery members)
  - coincidental `tests/contract/test_doc_consistency_checker.py:155`, `test_sdd_loop_driver_gates.py:25`, `test_pre_analyze_repo_default.py:22`, `test_gate_wiring_081.py:76`, `test_harness_triple_structure.py:595`, `test_docs_gate_driver.py:68,78`, `test_expression_gates_doc.py:440`, `test_measurement_instruments.py:233`, `test_driver_gate_batch_containment.py:43`, `tests/fixtures/non-disposable/corpus-a1/scripts/python/closure-acceptance-check.py:49`, `tests/unit/test_pre_analyze_gate_dod_count_skip.py:21`, `tests/unit/test_pre_analyze_check.py:1,11` — reason: comments / CLI-surface and roster references / tasks-stage unit fixtures; no assertion changes

**Affected entries**: 6 test files（`test_expected_artifact_set_contract.py`、`test_requirements_checker.py`、`test_checker_form.py`、`test_expression_gate_wiring.py`、`tests/unit/test_pre_analyze_clause_form.py`、`tests/contract/test_isomorphism_map.py`）+ fixture updates（`tests/fixtures/expression_line/requirements.md`、`tests/fixtures/acceptance-hardening/{6}/plan.md`）；C-304 pointer assertion in `tests/contract/test_sc_acceptance_gate_contract.py:459` follows the F2 pointer wording. No other hit requires an assertion change.

## Execution Premises

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | framework source 与 `.specify/` 运行时镜像在基线可经 `sync-mirrors.py` 投影且触达模板/指南镜像 byte-identical | `python3 scripts/python/sync-mirrors.py --check` 全部 pair ok（`test-evidence/plan-baseline.txt` § A） | verified | — |
| EP-002 | 既有声明 Flow Class 的 spec 全数携带非空 Assumptions 节，因此把新增强制假设校验限定于声明类 spec 不引入存量回退 | `test-evidence/plan-baseline.txt` § G：declared=49（含本规格）/ with_non_empty_assumptions=49 / missing=[] / empty=[] | verified | — |
| EP-003 | `validate-requirements.py` 标签集由契约测试钉住且允许同趟加法式扩展（新标签 + pin 同更新） | `tests/contract/test_requirements_checker.py` `REQUIREMENTS_CHECKS`；`test_checker_form.py` sibling pin 读取（`test-evidence/plan-baseline.txt` § F 源哈希） | verified | — |
| EP-004 | plan 阶段门禁入口为 `pre-analyze-check.py --stage plan`，检查名由 `shared/declarations/facts/driver-gate-roster.yaml` 声明式拥有，可同趟扩展 | roster 42 行（7 checks + stages requirements/plan/tasks）；`shared/workflow/expression-gates.md` `G-plan-fact` 行点名该入口 | verified | — |
| EP-005 | `templates/plan-template.md` 的 H2 序列由既有契约测试钉住，新增章节须同趟重钉且不削弱既有断言 | `tests/contract/test_expected_artifact_set_contract.py` `PLAN_H2_SEQUENCE` 11 项（lines 31–43） | verified | — |
| EP-006 | 唯一测试入口 `scripts/bash/run-tests.sh` 可运行新增/受影响契约测试并相对冻结基线比较失败名 | 待 implement 起点按 requirements FR-019 绑定的 `baseline` 槽位全量基线参照物（`<spec-dir>/baseline-failed.txt`；owner `skills/external/sdd-loop-driver/references/efficiency-model.md` §2）实测收集与基线冻结（plan 为文档型阶段，未运行 pytest） | unverified | — |
| EP-007 | `flow-class-check.py --action lookup` 可从声明行解析类别且默认/降级语义明确，无需推断 | `python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id spec:128-requirements-sc-acceptance` → execution / source=declaration（`plan-baseline.txt` § C）；`shared/definitions/flow-class-definitions.md` § 特性线声明面 | verified | — |
| EP-008 | `scan-confirmation-gates.py` 可对改动面扫描零新增违规，且新规则文本可措辞规避阻断模式 | 基线读数 30 blocking gates / 0 violations（`plan-baseline.txt` § B）；新文本尚未落盘（待 implement 实测） | unverified | — |

## Inherited Blockers

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:
- `053`: `.specify/features/053-machine-decidable-artifacts.md`, `.specify/specs/053-machine-decidable-artifacts/verification.md`
- `069`: `.specify/features/069-execution-expression-sdd.md`, `.specify/specs/069-execution-expression-sdd/verification.md`
- `077`: `.specify/features/077-doc-sdd-integration.md`, `.specify/specs/077-doc-sdd-integration/verification.md`
- `081`: `.specify/features/081-acceptance-hardening.md`, `.specify/specs/081-acceptance-hardening/verification.md`
- `084`: `.specify/features/084-harness-triple-structure.md`, `.specify/specs/084-harness-triple-structure/verification.md`
- `117`: `.specify/features/117-plan-fact-impact.md`, `.specify/specs/117-plan-fact-impact/verification.md`
- `119`: `.specify/features/119-driver-gate-batch.md`, `.specify/specs/119-driver-gate-batch/verification.md`
- `123`: `.specify/features/123-commission-fidelity.md`, `.specify/specs/123-commission-fidelity/verification.md`
- `124`: `.specify/features/124-docs-pattern-discipline.md`, `.specify/specs/124-docs-pattern-discipline/verification.md`
- `125`: `.specify/features/125-gitignore-discipline.md`, `.specify/specs/125-gitignore-discipline/verification.md`

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `053:SC-007_status` | not-applicable | — | — | `.specify/specs/053-machine-decidable-artifacts/verification.md:99` — the partial reading is 053's own team-view sample gap; this feature consumes 053's checker contract only |
| 2 | `069:SC-001_status` | not-applicable | — | — | `.specify/specs/069-execution-expression-sdd/verification.md:36` — 069 class-axis oracle measurement; this feature leaves class criteria and ledger untouched |
| 3 | `069:SC-002_status` | not-applicable | — | — | `.specify/specs/069-execution-expression-sdd/verification.md:45` — runtime consumption samples belong to 069's ledger measurement |
| 4 | `069:SC-003_status` | not-applicable | — | — | `.specify/specs/069-execution-expression-sdd/verification.md:54` — 069's expression-feature sample-size gate; unrelated |
| 5 | `069:SC-004_status` | not-applicable | — | — | `.specify/specs/069-execution-expression-sdd/verification.md:64` — 069's instrument-baseline measurement; not extended here |
| 6 | `069:SC-005_status` | not-applicable | — | — | `.specify/specs/069-execution-expression-sdd/verification.md:74` — 069's confirmation-count baseline; unrelated |
| 7 | `069:SC-006_status` | not-applicable | — | — | `.specify/specs/069-execution-expression-sdd/verification.md:84` — 069's wall-clock measurement; unrelated |
| 8 | `077:SC-002_status` | not-applicable | — | — | `.specify/specs/077-doc-sdd-integration/verification.md:77` — 077's stage-wiring two-state measurement; declaration read is reused unchanged |
| 9 | `077:SC-005_status` | not-applicable | — | — | `.specify/specs/077-doc-sdd-integration/verification.md:89` — 077's pilot U4 observation gap; unrelated |
| 10 | `077:SC-008_status` | not-applicable | — | — | `.specify/specs/077-doc-sdd-integration/verification.md:101` — 077's pilot stage-operator measurement gap; unrelated |
| 11 | `084:SC-003_status` | not-applicable | — | — | `.specify/specs/084-harness-triple-structure/verification.md:83` — 084's waived reason-fixture measurement; unrelated |
| 12 | `084:SC-005_status` | not-applicable | — | — | `.specify/specs/084-harness-triple-structure/verification.md:100` — 084's waived scratch-tree proof; unrelated |
| 13 | `084:SC-006_status` | not-applicable | — | — | `.specify/specs/084-harness-triple-structure/verification.md:109` — 084's waived zero-new-failure leg; unrelated |
| 14 | `123:SC-007_status` | not-applicable | — | — | `.specify/specs/123-commission-fidelity/verification.md:100` — 123's scope-accounting boundary reading; unrelated |
| 15 | `124:SC-008_status` | not-applicable | — | — | `.specify/specs/124-docs-pattern-discipline/verification.md:311` — 124's scope-accounting boundary reading; unrelated |
| 16 | `125:SC-009_status` | not-applicable | — | — | `.specify/specs/125-gitignore-discipline/verification.md:115` — 125's scope-accounting boundary reading; unrelated |

## Complexity Tracking

N/A — 26 条宪法检查全部 Pass，无 Fail / Partial 行。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (2026-12-16):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Research | `research.md` | 12 measurements (M-1…M-12), 8 decisions (D-1…D-8), 3 open risks (R-1…R-3) |
| Data model | `data-model.md` | 10 entities (E-1…E-10), 5 validation rules (V-1…V-5), 9 invariants (I-1…I-9) |
| Contracts | `contracts/` | 4 files, 34 clauses: `requirements-template-sections.contract.md` C-101…C-109 (9); `tech-agnostic-exception.contract.md` C-201…C-206 (6); `sc-acceptance-coverage-gate.contract.md` C-301…C-309 (9); `scope-and-containment.contract.md` C-401…C-410 (10) |
| Quickstart | `quickstart.md` | Scenario 0 executed with real pasted output; Scenarios 1–5 premise-listed; teardown |
| Feature reference | `feature-ref.md` | FR 22/22 mapped; SC 10/10 mapped; 0 unmapped clauses |

Execution-verify disposition: `quickstart.md` Scenario 0 commands were executed at plan time with their real output pasted（`test-evidence/plan-baseline.txt`）；Scenarios 1–5 target not-yet-landed artifacts, each carries a per-scenario premise list and names the contract test that pins it after implementation; no expected result is pre-written for an artifact that does not exist yet. Clause count measured by `python3 scripts/python/clause_extract.py .specify/specs/128-requirements-sc-acceptance/contracts/*.md`（`test-evidence/plan-gates.txt` § clause-extract）; FR/SC coverage measured from `feature-ref.md` tables (22 FR rows, 10 SC rows).

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | requirements 模板三节补齐与校验地位落地（US1 场景 1–4） | `tests/contract/test_requirements_sections_contract.py` + validator 红/绿 fixture + 镜像 `cmp` + 受钉测试重钉 |
| SC-002 | technology-agnostic 例外按类生效（US2 场景 1–3） | `tests/contract/test_tech_agnostic_exception_contract.py` + 两类样例判定记录 + `flow-class-check.py --action lookup` |
| SC-003 | SC→acceptance scenario 计划门（US3 场景 1–4） | `tests/contract/test_sc_acceptance_gate_contract.py` + gate fixture 矩阵 + roster/算子行断言 |
| SC-004 | 相邻四点划界与单一定义点（US4 场景 1–2） | `tests/contract/test_requirements_sc_scope_contract.py` + 变更集归类 + 定义点检索 |
| SC-005 | 分发与既有守卫不回退（US5 场景 2–3） | `sync-mirrors.py --check` + `cmp` + `copy_local_templates` fixture + 定向套件失败名差 |
| SC-006 | 委托原文逐字承载（US6 场景 1） | `test-evidence/verbatim-check.txt` 逐字符比对 |
| SC-007 | 范围闭合（US6 场景 2） | 变更集与 Expected Artifact Set 归类记录（基线 feature base `3152eaa216f281b881e5df14ca68180fac3e142c`） |
| SC-008 | 零新机制与写作合规（US4 场景 3、US6 场景 3） | 结构化检索 + `scan-confirmation-gates.py` 读数 + 评审检查 |
| SC-009 | 指针-非复制与 owner 边界（US4 场景 2、US6 场景 3） | 定义点检索 + 指针解析 + 既有 owner 正文零改写断言 |
| SC-010 | 存量安全（US5 场景 1） | 49/49 声明类 spec 复跑读数 + legacy 抽样 + diff 检查 |
