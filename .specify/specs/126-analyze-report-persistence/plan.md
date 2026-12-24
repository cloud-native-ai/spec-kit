# Implementation Plan: 126-analyze-report-persistence — Analyze Report Persistence（分析报告持久化）

**Branch**: `126-analyze-report-persistence` | **Date**: 2026-12-16 | **Spec**: `.specify/specs/126-analyze-report-persistence/requirements.md`
**Requirement → Feature**: `126-analyze-report-persistence` → Feature 126 Analyze Report Persistence（分析报告持久化）
**Input**: Specification from `.specify/specs/126-analyze-report-persistence/requirements.md`（23 FR / 10 SC；clarify 6 项裁决 Q 8→14 与 A-02…A-10 已回写），`.specify/constitution.md` v1.23.0，本阶段 Phase 0 实测（`research.md` + `test-evidence/research-measurements.txt`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段以单一成文链落地（research → contracts → data-model → quickstart/feature-ref → plan → gates → 同作者审计 → registry），后件消费前件落盘输出，按 `single-unit` 串行；无并发 dispatch/settle 区间读数，故 `effective=not_evaluated`。

## Summary

把 analyze 的报告与 finding 记录变成 spec 目录下的一等持久化制品，并修正相关点：

- **一等持久化载体**：`<spec-dir>/analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}`（两位零填充轮次号，首轮 `01`，新轮 = 最大编号 + 1，既有轮不覆盖/不修改/不删除；零 finding 四件俱在）；报告主表与 JSONL ledger 的 finding ID 集合相等；“findings JSONL”措辞解析到真实落盘 ledger（FR-002/FR-003/FR-005/C-01…C-04）。
- **stable ID、disposition 与跨轮次一致**：ID `^[A-Z]-\d{2}$`（类别首字母 + 两位零填充）跨轮沿用、不复用、不重编号；disposition 封闭词表 `open` / `fixed` / `deferred` / `rejected`（`deferred`/`rejected` 与 residue row 必填非空 `reason`）；C/H-only 轮 residue 集合 = 上一轮 open MEDIUM/LOW；前后轮 ledger 确定性派生 New / Carried over / Resolved；`round.json` 必填字段与增量复检协议持久化；逐轮记录永久保留（FR-006…FR-010/C-07…C-15）。
- **finding→locus+after-text digest 与确定性检查器**：`digest.json` `entries` 按 ID 键入 `{locus, after_text, sha256}`；`fixed` 缺 digest 判 `missing-digest`，文件缺失/行漂移/文本不同/sha256 矛盾判 `stale`，仅四条件全真判 `match`；`stale`/`missing-digest` 不计 fixed、不关闭门禁；新增只读 stdlib 检查器 `scripts/python/analyze-report-check.py`（CLI `--spec-dir <spec-dir> [--round <NN>] [--repo <repo-root>] [--json]`，退出码 0/1/2，`--json` 含逐条 verdict `match`/`stale`/`missing-digest`/`invalid`）（FR-011…FR-013、FR-021/C-09、C-16…C-20）。
- **OSOT 单一 owner 与指针接线**：唯一 owner = `shared/definitions/analyze-report-definitions.md`（镜像经 `sync-mirrors.py` 生成，定义点计数 = 1）；`skills/internal/analyze-artifacts/**`、`templates/commands/analyze.md`、driver `stage-prompts.md`/`dispatch-recipes.md` 与 `docs/reference/commands/analyze.md` 只按路径/锚点引用；既有 owner 边界保留，只读例外两句最小指针对齐（FR-014/FR-015/C-21…C-23）。
- **相关点修正与边界**：7 个 analyze 面陈旧 `--spec <spec-dir>` 形态统一改为 `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir <spec-dir>`（只读、不传 `--freeze`；既有 `test_clause_coverage.py` 的 `--spec` 子串断言保留不改写，实测 7 文件 / 4 份 per-tool 副本，C-D1）；segmented-run 每阶段边界全量基线回归明确不采纳，归既有两槽位测试预算 owner `efficiency-model.md` §2.1（FR-016、FR-022/C-24、C-29）。
- **分发与确定性守卫**：改动落框架源并经 `sync-mirrors.py` / `regen-command-copies.py` / `specify init` 既有复制路径到达下游；新增 `tests/contract/test_analyze_report_persistence.py` 红/绿守卫经唯一入口 `scripts/bash/run-tests.sh` 执行（FR-017…FR-020/C-25…C-28、C-31）；只读边界与只读证明时序：验证波 `git status --porcelain` 通过先于持久化落盘、证明不排除路径（FR-004/C-05、C-06）。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md` §2；按来源原文出现序）：

- `source_span`: `requirements.md **Input** 段一「处理所有的feedback,对于较大的改动可以使用并发的子代理执行sdd-loop-driver技能进行完整的sdd流程」` · `kind`: `carried` · `target_span`: `Summary（一等持久化载体 + 稳定 ID/disposition + digest/检查器 + OSOT/分发/守卫 + 范围边界）`
- `source_span`: `requirements.md **Input** 段二「用户在本轮已确认选择：启动 4 个并发 SDD（每条特性一条独立 SDD 线，跑完整 SDD 流程）。」` · `kind`: `carried` · `target_span`: `本 plan 的特征槽位与 Stage execution record（单线 single-unit；并发义务按指针）`
- `source_span`: `requirements.md § 特性切片 主题「analyze 报告/发现的一等持久化与 finding digest」` · `kind`: `carried` · `target_span`: `Summary + C-01…C-20`
- `source_span`: `requirements.md § 特性切片 backlog 行 379/388 原文与点名路径（analyze-artifacts、analyze.md、stage-prompts、sdd-loop-driver）` · `kind`: `carried` · `target_span`: `Summary + C-21…C-27 + feature-ref.md 共享交付根/镜像映射`
- `source_span`: `requirements.md 术语「findings JSONL」「report/ledger/digest」「stable IDs+dispositions」「after-text digest」「segmented-run 每阶段边界全量基线回归」` · `kind`: `renamed` · `target_span`: `持久化载体文件名 findings.jsonl / digest.json / round.json / report.md；C-29 保留原文边界短语` · `reason`: `文件名与 schema 键由 clarify 定稿（A-03/A-06），原文概念保留为双语句子与术语；无 dropped 条目`

## Technical Context

**Language/Version**: Markdown（owner 定义页、技能、命令模板、driver 参考、docs 页）+ Python `>=3.8` 标准库 only（检查器 `scripts/python/analyze-report-check.py` 与 pytest 守卫；零新增第三方依赖，`pyproject.toml` 既有 `requires-python` 约束）。
**Primary Dependencies**: 零新增——复用 `scripts/python/sync-mirrors.py`（镜像生成/核对）、`scripts/python/regen-command-copies.py`（per-tool 副本生成）、`src/specify_cli/__init__.py` `copy_local_templates`（init 分发）、`scripts/bash/run-tests.sh`（唯一测试入口）、`scripts/python/account-clause-coverage.py`（CLI 参数事实源，只消费零改动）与既有 pytest。
**Storage**: 无新运行期 store、无新顶层目录；持久化载体落在 per-feature spec 目录内 `<spec-dir>/analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}`（每轮独立目录，永久保留）；不改 `runtime-store-layout`。
**Testing**: 唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`（缺省并行档 `-n <effective> --dist load`）；plan 为文档型阶段，E3 行记 `status=not-run-docs-only`（`test-evidence/plan.jsonl`）；守卫与红/绿证据留待 implement。
**Target Platform**: 框架仓（framework sources `skills/`、`shared/`、`scripts/`、`templates/commands/`、`docs/` + `.specify/` 运行时镜像 + per-tool 副本）；下游项目经 `specify init` 既有复制路径接收改动。
**Project Type**: prompt/document framework + 只读 Python 检查器 + pytest 契约守卫（无 UI、无网络、无常驻服务）。
**Performance Goals**: 无运行时性能 SLA；检查器对 ledger/digest 做线性读取与复算，毫秒—亚秒级；无网络调用。
**Constraints**: 变更集 MUST ⊆ C-33 允许差异集 = Expected Artifact Set 具名成员（守卫字面钉）∪ 126 spec 证据/产物路径族 ∪ Wrap-up 记账记录族 ∪ 本线 observer 实例路径（`contracts/guard-and-boundary.contract.md` C-33 Closed-Set Claims 五要件：基线参照物 `3152eaa21`）；只读于分析对象产物，只写声明载体与既有 Wrap-up 记账；不新增守护进程/服务/顶层 store；不修改测试预算 owner（`efficiency-model.md` §2.1）；不手改镜像/per-tool 副本；定义点计数 = 1；7 文件陈旧 `--spec` 形态清零；既有守卫断言不削弱。
**Scale/Scope**: 规格子树 1 plan + 1 research + 1 data-model + 1 quickstart + 5 contracts（33 条款 C-01…C-33）+ 1 feature-ref + 证据 4 份；框架源 9 个编辑/新建面（2 新建：owner 页 + 检查器；6 既有编辑：analyze SKILL、validation-and-report、analyze 命令模板、stage-prompts、dispatch-recipes、framework-map 独立注册指针行）+ 1 docs 页；镜像/副本：`.specify/shared/` 2（owner 页 + framework-map）、`.specify/scripts/python/` 1、`.specify/skills/internal/analyze-artifacts/` 2、`.specify/skills/sdd-loop-driver/` 2、4 份 per-tool analyze 副本；测试面 1 个新守卫模块（既有受钉测试零改写）。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 落点与命名固定（clarify 裁定沿用）**：owner 页 `shared/definitions/analyze-report-definitions.md`（镜像 `.specify/shared/definitions/analyze-report-definitions.md`）；检查器 `scripts/python/analyze-report-check.py`（镜像 `.specify/scripts/python/analyze-report-check.py`）；新守卫 `tests/contract/test_analyze_report_persistence.py`；载体根 `<spec-dir>/analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}`。
- **PA2 — owner 页正文边界**：完整持久化契约只在 owner 页（C-21）；消费面只按路径/锚点引用（C-22）；既有 owner 页既有正文零改写，唯一对齐点是 `skills/internal/analyze-artifacts/SKILL.md` 的 sanctioned exception 句与 `references/validation-and-report.md` §6 “No file writes.” 句的最小指针对齐（C-23）；`shared/definitions/framework-map.md` 新增独立注册指针行登记 `analyze-reports/` 目录种类（directory-governance §3 创建即登记义务；既有 Feature specs 行保持基线字面不改）。
- **PA3 — 检查器接口封闭**：`contracts/digest-and-checker.contract.md` C-19/C-20 钉死 `--spec-dir/--round/--repo/--json`、默认 round/repo、退出码 0/1/2、verdict 封闭四值 `match`/`stale`/`missing-digest`/`invalid` 与 `-h/--help/--version`/未知选项行为；实现不得增删选项或改变判决序。
- **PA4 — 同作者评分已委派**：Constitution Check 与生成后质量门的评分对象由本会话作者所写，按 `.specify/shared/workflow/objective-analysis-gate.md` 派发两个不相交作用域的 fresh-context 只读审计（宪法合规 / 生成后质量与完整性），回传显式异常行；结果落 `test-evidence/plan-audit.md`。**披露**：首次派发对 fast-fail 注入句采用转述而非逐字节复制 owner 字面量块（`shared/guidelines/fast-fail.md` § 注入子句），该偏差按 Fast Fail 纪律记入 `test-evidence/plan-audit.md` 与 feedback 优化点，后续派发 MUST 内联 owner 字面量块。
- **PA5 — 文档型阶段测试预算**：plan 不跑 pytest；E3 行 `status=not-run-docs-only`（`test-evidence/plan.jsonl`）；确定性门读数落 `test-evidence/plan-gates.txt`；守卫与场景测试证据留待 implement。
- **PA6 — digest 形态与判定**：`digest.json` 精确 schema（C-16）、`after_text` 去行终止符保留首尾空白、`sha256` = UTF-8 小写 hex（C-17）、`missing-digest`/`stale`/`match` 判定与程序退出码/结构化输出（C-18/C-19）。
- **PA7 — coverage 命令修正集合**：统一 `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir <spec-dir>`；实测 7 文件（源技能/镜像/命令模板/4 份 per-tool 副本）清零且既有 `test_clause_coverage.py` `--spec` 子串断言不改写（C-24；C-D1/C-D2）。
- **PA8 — driver 文案与 docs 对齐**：`stage-prompts.md` 与 `dispatch-recipes.md` 指向最新 `round-NN/` 的持久化 `report.md` 与 `findings.jsonl`（阶段日志为补充，非唯一产物）；`docs/reference/commands/analyze.md` 表述对齐 owner 只读规则（C-25/C-27）。
- **PA9 — 边界与不改项**：不改 `detection-and-severity.md`、不改 `efficiency-model.md` 预算规则、不新增服务/store、不采纳 segmented-run 每阶段边界全量回归（C-29）；不改既有 spec 目录（125 及更早）。
- **PA10 — 事实以实测为准**：本 plan 引用的计数/钉值/路径均为 2026-12-16 本 worktree 实测（`research.md` M-01…M-10、C-D1…C-D5）；未测项不宣称，`plan-gates.txt` 记录终读。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表从 `.specify/constitution.md` v1.23.0 的 26 条现行原则动态派生（`^### <numeral>. <name>` 按出现顺序）；判据对象是 plan 阶段的产物与设计裁决；Expected Artifact Set 中的 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段的交付，其执行合规由 review 按同表复核。

**Core Principles Compliance**（rendered from `.specify/constitution.md` v1.23.0，26 条原则按出现顺序逐条派生）：

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（23 FR / 10 SC）派生；5 份契约 33 条款逐条承载 FR；`feature-ref.md` 给出 FR→条款（23 行）与 SC→证据（10 行）映射 |
| II | Feature-Centric Development | ✅ Pass | Feature 126 在本阶段 `Draft → Planned`（registry 行 + 详情文件 + `## Planned Delivery` 指针）；无其他 Feature 状态变更；Total Features 保持 121 |
| III | Intent-Driven Development | ✅ Pass | 委托原文 → requirements 23 FR → 契约条款；A-01…A-15、clarify Q 8→14 与 PA1…PA10 显式披露全部裁决 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 设计交付含行为检查器 `scripts/python/analyze-report-check.py`（C-19/C-20）与行为/结构守卫 `tests/contract/test_analyze_report_persistence.py`（C-28）；implement 按先红后绿落地 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册/配置/tier/指令符号链接变更；无新 command 或 skill |
| VI | Continuous Quality & Observability | ✅ Pass | 确定性检查器以退出码/结构化输出判决；守卫红/绿 fixture；失败名基线比较；机制侧修复（owner 页 + 检查器 + 守卫）而非实例补丁 |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 独立绑定 Feature 126（clarify A-10 复扫保留）；状态上限 `Planned`；plan 集由已验证规格派生 |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数来自实读与引擎执行（M-01…M-10）；脚本行为事实 owner 为代码，规则语义 owner 为 owner 页 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 零新 daemon/服务/运行期 store/登记系统；检查器为单一 stdlib 只读脚本；守卫只判既定契约 |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新 owner 页用小写 kebab-case `shared/definitions/analyze-report-definitions.md`（模仿 `*-definitions.md` 兄弟）；无保留文件名占用 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：改动落框架源后由既有 `sync-mirrors.py`/`regen-command-copies.py` 投影到 `.specify/` live 副本与 per-tool 副本，镜像不手改 |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `sync-mirrors.py`、`regen-command-copies.py`、`specify init` 复制路径、`run-tests.sh` 与 `account-clause-coverage.py` argparse；无新生成器/构建脚本 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 强化 Task Understanding（持久化报告/ledger/digest 可定位）与 Change Validation（检查器 + 红/绿守卫可机械复算） |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 持久化规则正文定义点 = 1（owner 页）；消费面仅路径/锚点指针；镜像为机器再生成副本；契约/数据模型为设计来源 |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 新 owner 页与消费面按各自读者面撰写；面向人的违规/报告信息带路径与原因；不复述 XV owner 枚举 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 实测差异就地纠正并披露（C-D1 7 文件/4 副本；C-D2 `.prompt.md` 副本；C-D3 既有 manifest 条件；C-D4 跨文件扫描/目录登记约束）；审计派发按 PA4 执行并披露转述偏差（`plan-audit.md`）；审计 findings 逐项回写处置 |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 无新顶层/运行时目录；新增 `<spec-dir>/analyze-reports/` 目录种类按 directory-governance §3 同趟登记 `shared/definitions/framework-map.md` 独立注册指针行（+镜像，C-21）；证据落既有 `test-evidence/` |
| XVIII | Grounded Naming | ✅ Pass | 命名沿用 requirements Key Entities 与 clarify 定稿字样（analyze-reports、report.md、findings.jsonl、digest.json、round.json、analyze-report-check.py）；文件命名模仿同族 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径即语义（`analyze-reports/round-<NN>/...`、`shared/definitions/analyze-report-definitions.md`、`analyze-report-check.py`）；单一信息维度 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 新守卫为小 fixture 测试，经唯一 runner 默认并行档运行；不改 runner 参数；未新增慢测或时长注册表 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 新检查器为只读脚本（`optional-read-only` 面仍提供 `-h/--help/--version`、四标签帮助、未知选项 exit 2、零写盘）（C-19） |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本阶段在进入与收尾重读规则与目标；方向判定记录于 `test-evidence/plan-audit.md` |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；合并历史评审按既有 git workflow 声明执行；无第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；既有 analyze 面朝向不变；检查器不是 human-facing 入口 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文在 requirements 逐字承载（SC-010）；本 plan Summary 携带 owner 形态 fidelity ledger（无静默丢弃） |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 无新运行期目录/未忽略 scratch；所有交付路径为已跟踪意图交付物，证据落既有 spec 子树 `test-evidence/`；不改 `.gitignore` 规则 |

**Gates Status**: ✅ All gates pass — 26/26 rows Pass，无 Fail / Partial 行。

**Re-check after Phase 1**: 2026-12-16 — 设计产物（`research.md`、`data-model.md`、5 份契约、`quickstart.md`、`feature-ref.md`）落盘后复跑本表：26 行维持 Pass。复检要点：① 33 条主条款覆盖 FR-001…FR-023 与 SC-001…SC-010（`feature-ref.md` 映射表）；② 契约 C-01…C-33 连续且可被 `clause_extract` 解析；③ 载体路径/ID/disposition/digest/检查器 CLI 在 data-model、契约、quickstart 与 requirements 间一致；④ 变更集 ⊆ C-33 允许差异集（EAS 具名成员 ∪ 126 spec 路径族 ∪ Wrap-up 记账记录族 ∪ 本线 observer 实例路径）；⑤ Fact Impact Sweep 无 affected 既有测试、新守卫列入 EAS（2026-12-23 closure-repair 更新：F-10 `affected` — `tests/contract/test_stage_class_wiring.py` 的 analyze 剥离字节钉因 126 US5 有意模板正文改动重测量，pin 随同趟更新）。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — 确定性检查器做成独立只读脚本，而不内嵌进 coverage 引擎或 analyze 技能

- **decision**: 新增独立只读 stdlib 脚本 `scripts/python/analyze-report-check.py` 承担 ledger/digest 机械校验（CLI `--spec-dir/--round/--repo/--json`，退出码 0/1/2）。
- **antithesis**: 把 ledger/digest 校验作为 `scripts/python/account-clause-coverage.py` 的一个新动作，或只在 analyze 技能提示词中检查；当希望减少新脚本面与 CLI 接口契约探针成本、且校验与覆盖核算常同趟运行时它更优——少一个文件、少一个镜像对。
- **binding_constraints**:
  - pole_a: FR-013/FR-021 要求 digest/ledger 判决由程序退出码/结构化输出给出，且 FR-021 钉死 `scripts/python/analyze-report-check.py` 的路径、CLI 与退出码；FR-016 划定了不改 coverage 引擎自身的边界。
  - pole_b: 新增脚本引入一条 Script Interface Contract 面（帮助四标签、版本、未知选项）与 strict 镜像维护成本；扩展现有引擎则复用已有接口面。
- **discriminating_evidence**: 检查 `scripts/python/account-clause-coverage.py` 的 argparse 声明与 `--help` 是否已含 ledger/digest 校验动作或参数；结果二值：已含（反题成立）/ 未含且扩展会改动其既有覆盖核算边界（决策成立）。实测（M-03、M-06）：其选项为 coverage/baseline/freeze 面，无 ledger/digest 入口，扩展将触碰 FR-016 禁止重设计的引擎。
- **expected_sacrifice**: SC-003 Source ↓ 新增一条独立 CLI 接口契约面（`-h/--help/--version`、四标签帮助、未知选项 exit 2）与 `scripts` strict 镜像维护成本，守卫需额外覆盖检查器探针用例。
- **revision_trigger**: 若该检查器与 coverage 引擎出现重复的 ledger/JSONL 解析逻辑 ≥2 处，或连续两个版本出现 Script Interface Contract 回归 → 重开，评估合并为 coverage 引擎动作并同步修订 C-19/C-24 与 FR-021。

### T-002 — 持久化落盘放在 validation wave 只读证明通过之后，而不是排除声明路径或先写盘

- **decision**: validation wave 完成且分析仓库 `git status --porcelain` 只读证明通过之后，才落盘 report/ledger/digest/round record；证明不排除声明路径。
- **antithesis**: 边分析边流式写入 `analyze-reports/`，并在只读证明中把 `<spec-dir>/analyze-reports/` 加入排除路径集；当需要在长 analyze 中途即查看部分报告、或分析仓库已有未提交运行记录干扰证明时它更优——报告更早可见、证明更易保持工作树空。
- **binding_constraints**:
  - pole_a: FR-004/A-07 要求只读证明不排除声明路径、不削弱只读保证；持久化是获准写面而非只读对象；validation wave 的证明读的是 `git status --porcelain` 未变化。
  - pole_b: 持久化落盘后移使分析期间报告不可见；`git status --porcelain` 对新增未跟踪文件必然非空（实测当前工作树 clean，任何新文件都会出现在 porcelain）。
- **discriminating_evidence**: 在不排除路径的情况下先写任一 `analyze-reports/` 文件再运行 `git status --porcelain`，观察输出是否为空；结果二值：空（排除路径方案可行）/ 非空（必须后置落盘）。实测语义：新文件路径在 porcelain 输出中出现（当前 `git status --porcelain` 为空，写新文件即被报告）。
- **expected_sacrifice**: SC-004 Source ↓ 持久化落盘推迟到验证波与只读证明之后，验证波期间阶段内暂无可读的持久化报告（报告可见性略降低）。
- **revision_trigger**: 若出现两次以上「验证波前必须读取持久化报告」的消费需求，或 git 忽略规则变化使声明路径不出现在 porcelain → 重开，重新裁定时序并在 owner 文档与 C-06 同步修订。

### T-003 — coverage 命令统一为 `--spec-dir <spec-dir>`，而不是纯位置参数

- **decision**: 7 个 analyze 面统一改用 `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir <spec-dir>`（只读、不传 `--freeze`）。
- **antithesis**: 改用引擎接受的纯位置参数 `account-clause-coverage.py <spec-dir>`；当希望命令文本最短、少一个长选项且引擎默认位置参数已足够时它更优——命令行更简洁。
- **binding_constraints**:
  - pole_a: FR-016 要求陈旧 `--spec <spec-dir>` 清零且既有 `test_clause_coverage.py::test_c5...` 的 `--spec` 子串断言与 `--freeze` 禁止断言 MUST NOT 被改写或削弱；纯位置参数不含 `--spec` 子串，会迫使改写该既有断言。
  - pole_b: 引擎 argparse 同时接受位置参数与 `--spec-dir`；最长、最小命令形态是位置参数。
- **discriminating_evidence**: 对两个候选形态分别检查引擎 argparse 是否接受（非 exit 2）与既有断言谓词 `"--spec" in line` 是否成立；结果二值：两者皆真（决策成立）/ 任一为假（反题成立）。实测（M-03）：`--spec-dir` 两者皆真；位置参数不满足 `--spec` 子串断言；`--spec` 形态 rc=2。
- **expected_sacrifice**: SC-006 Source ↓ 命令文本比位置参数略长（`--spec-dir <spec-dir>` 形态），并在 7 个 analyze 面模板/镜像/副本同步替换。
- **revision_trigger**: 若 `account-clause-coverage.py` 的 argparse 改名/移除 `--spec-dir`，或既有 `--spec` 子串断言被上游移除 → 重开，改选位置参数或同趟同步既有守卫钉值。

### T-004 — 每轮独立 `round-<NN>/` 目录永久保留，而不是单一可覆盖的当前文件

- **decision**: 每次 analyze 轮次写入独立 `<spec-dir>/analyze-reports/round-<NN>/` 四件文件；既有轮目录不覆盖、不修改、不删除，无自动清理上限。
- **antithesis**: 每个 spec 只在 `analyze-reports/` 下维护一份当前 `report.md`/`findings.jsonl`/`digest.json`/`round.json`，历史轮次压缩或丢弃；当磁盘占用敏感、且消费方只看最新报告时它更优——路径固定、无轮次枚举。
- **binding_constraints**:
  - pole_a: FR-009/FR-010 要求第 N+1 轮读取上一轮 ledger 派生 delta 与沿用 ID，上一轮记录仍可按路径/轮次检索且不被覆盖；residue/ID 连续性依赖不可变历史。
  - pole_b: 单份当前文件避免目录累积、消费方无需按最大编号定位最新轮次。
- **discriminating_evidence**: 检查单份当前文件方案能否同时满足「上一轮记录字节不变可检索」与「新轮不修改旧轮」；结果二值：能（反题成立）/ 不能（决策成立）。按 FR-010 与 clarify A-03 定稿，单份可覆盖方案与不可变历史约束冲突。
- **expected_sacrifice**: SC-002 Source ↓ 每轮新增四件文件并需要按最大 `round-NN` 计算最新轮次，目录数随轮次线性增长且需在守卫中覆盖轮次定位逻辑。
- **revision_trigger**: 若同一 spec 的轮次目录超过 20 轮并造成检索/harness 成本可观测恶化，或出现明确的自动清理需求 → 重开，评估在 owner 文档增补归档/清理策略（须同步修订 FR-010 保留规则）。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/126-analyze-report-persistence/
├── requirements.md      # Specification（requirements / clarify 输出；plan 只读）
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output — Q1–Q9、M-01…M-10、C-D1…C-D5
├── data-model.md        # Phase 1 output — E-1…E-14、I-01…I-18、V-01…V-16
├── quickstart.md        # Phase 1 output — S-1…S-4
├── contracts/           # Phase 1 output — 五份契约（33 条款 C-01…C-33）
├── feature-ref.md       # Phase 1 output — 共享交付根、镜像映射、FR→条款（23 行）、SC→证据（10 行）
├── test-evidence/       # 阶段证据（research-measurements / plan-gates / plan-audit / plan.jsonl 等）
├── checklists/          # requirements 阶段检查清单（既有）
├── checkpoints/         # 驱动检查点（既有）
├── tasks.md             # Phase 2 output (/speckit.tasks command — NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
shared/definitions/analyze-report-definitions.md                 # 框架源：持久化契约唯一 owner 页（新建）
.specify/shared/definitions/analyze-report-definitions.md        # 镜像（sync-mirrors.py 生成）
scripts/python/analyze-report-check.py                           # 框架源：只读确定性检查器（新建）
.specify/scripts/python/analyze-report-check.py                  # 镜像（sync-mirrors.py 生成；scripts strict）
skills/internal/analyze-artifacts/SKILL.md                       # 框架源：指针加法（只读例外/ledger/--spec-dir）
.specify/skills/internal/analyze-artifacts/SKILL.md              # 镜像（sync-mirrors.py 生成）
skills/internal/analyze-artifacts/references/validation-and-report.md  # 框架源：§6 只读句最小指针对齐
.specify/skills/internal/analyze-artifacts/references/validation-and-report.md  # 镜像
templates/commands/analyze.md                                    # 框架源：--spec-dir + 持久化输出指针
.claude/commands/speckit.analyze.md                              # per-tool 副本（regen-command-copies.py 生成）
.github/prompts/speckit.analyze.prompt.md                        # per-tool 副本（regen-command-copies.py 生成）
.qoder/commands/speckit.analyze.md                               # per-tool 副本（regen-command-copies.py 生成）
.opencode/command/speckit.analyze.md                             # per-tool 副本（regen-command-copies.py 生成）
skills/external/sdd-loop-driver/references/stage-prompts.md      # 框架源：analyze 产物核验指向持久化轮次
.specify/skills/sdd-loop-driver/references/stage-prompts.md      # 镜像（sync-mirrors.py 生成）
skills/external/sdd-loop-driver/references/dispatch-recipes.md   # 框架源：analyze 门说明指向持久化轮次
.specify/skills/sdd-loop-driver/references/dispatch-recipes.md   # 镜像（sync-mirrors.py 生成）
docs/reference/commands/analyze.md                               # docs 页：只读表述对齐 + 持久化指针
shared/definitions/framework-map.md                              # 框架源：独立注册指针行登记 analyze-reports/ 目录（directory-governance §3；Feature specs 行不改）
.specify/shared/definitions/framework-map.md                     # 镜像（sync-mirrors.py 生成）
tests/contract/test_analyze_report_persistence.py                # 新守卫（FR-020 红/绿用例 + 结构断言）
.specify/features/126-analyze-report-persistence.md              # Feature 详情：Draft → Planned + Planned Delivery
.specify/features.md                                             # Feature 索引 126 行：Status → Planned + Last Updated
```

**Structure Decision**: 本特性在既有框架仓布局上新增 **3 个文件**——owner 页 `shared/definitions/analyze-report-definitions.md`、只读检查器 `scripts/python/analyze-report-check.py` 与守卫模块 `tests/contract/test_analyze_report_persistence.py`（及其按 `MIRROR_PAIRS`/生成器必需的 `.specify/` 镜像与四份 per-tool 副本）；其余为既有文件的指针/参数形态编辑（含 `framework-map.md` 独立注册指针行的目录种类登记）与注册表状态推进；零新顶层目录、零新运行期目录、零新服务或 store。`<spec-dir>/analyze-reports/` 是 analyze 运行时写入 spec 目录的载体目录，其目录种类已按 directory-governance §3 登记进 Feature specs 目录地图（独立注册指针行，既有 Feature specs 行保持基线字面）。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/126-analyze-report-persistence/plan.md` | standard-spec-stage | create | 本文件 |
| `.specify/specs/126-analyze-report-persistence/research.md` | standard-spec-stage | create | Phase 0 调研 |
| `.specify/specs/126-analyze-report-persistence/data-model.md` | standard-spec-stage | create | E/I/V 设计投影 |
| `.specify/specs/126-analyze-report-persistence/quickstart.md` | standard-spec-stage | create | S-1…S-4 |
| `.specify/specs/126-analyze-report-persistence/contracts/persistence-carrier.contract.md` | standard-spec-stage | create | C-01…C-06 |
| `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md` | standard-spec-stage | create | C-07…C-15 |
| `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md` | standard-spec-stage | create | C-16…C-20 |
| `.specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md` | standard-spec-stage | create | C-21…C-27 |
| `.specify/specs/126-analyze-report-persistence/contracts/guard-and-boundary.contract.md` | standard-spec-stage | create | C-28…C-33 |
| `.specify/specs/126-analyze-report-persistence/feature-ref.md` | standard-spec-stage | create | 交付根与 FR/SC 映射 |
| `.specify/specs/126-analyze-report-persistence/verification.md` | standard-spec-stage | create | implement 阶段产出（`/speckit.implement`）；本阶段不创建，但它是本制品集的成员 |
| `.specify/specs/126-analyze-report-persistence/requirements.md` | standard-spec-stage | modify | 已由 requirements / clarify 落盘；plan 阶段只读，后续 analyze 修复阶段可改；不重写 FR/SC 语义 |
| `shared/definitions/analyze-report-definitions.md` | feature-delivery | create | 持久化契约唯一 owner 页 |
| `.specify/shared/definitions/analyze-report-definitions.md` | feature-delivery | create | 镜像（`sync-mirrors.py --write --only shared` 生成） |
| `scripts/python/analyze-report-check.py` | feature-delivery | create | 只读确定性检查器（stdlib、无网络） |
| `.specify/scripts/python/analyze-report-check.py` | feature-delivery | create | 镜像（`sync-mirrors.py --write --only scripts` 生成；strict） |
| `skills/internal/analyze-artifacts/SKILL.md` | feature-delivery | modify | 指针加法 + `--spec-dir <spec-dir>` 命令形态 |
| `.specify/skills/internal/analyze-artifacts/SKILL.md` | feature-delivery | modify | 镜像（`sync-mirrors.py --write` 生成） |
| `skills/internal/analyze-artifacts/references/validation-and-report.md` | feature-delivery | modify | §6 只读句最小指针对齐 + 报告持久化指针 |
| `.specify/skills/internal/analyze-artifacts/references/validation-and-report.md` | feature-delivery | modify | 镜像（同上） |
| `templates/commands/analyze.md` | feature-delivery | modify | `--spec-dir <spec-dir>` + 输出指针；保留只读于分析对象产物 + 记账例外 |
| `.claude/commands/speckit.analyze.md` | feature-delivery | modify | per-tool 副本（`regen-command-copies.py` 生成） |
| `.github/prompts/speckit.analyze.prompt.md` | feature-delivery | modify | per-tool 副本（`regen-command-copies.py` 生成） |
| `.qoder/commands/speckit.analyze.md` | feature-delivery | modify | per-tool 副本（`regen-command-copies.py` 生成） |
| `.opencode/command/speckit.analyze.md` | feature-delivery | modify | per-tool 副本（`regen-command-copies.py` 生成） |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | feature-delivery | modify | analyze 产物核验指向最新 `round-NN/` 持久化 report/ledger |
| `.specify/skills/sdd-loop-driver/references/stage-prompts.md` | feature-delivery | modify | 镜像（`sync-mirrors.py --write` 生成） |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | feature-delivery | modify | analyze 门说明指向最新 `round-NN/` 持久化 report/ledger |
| `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` | feature-delivery | modify | 镜像（同上） |
| `docs/reference/commands/analyze.md` | feature-delivery | modify | 只读表述与 owner 对齐；保留 Readers/Reading scenario |
| `shared/definitions/framework-map.md` | feature-delivery | modify | 独立注册指针行登记 `analyze-reports/` 目录种类（directory-governance §3；既有 Feature specs 行保持基线字面不改） |
| `.specify/shared/definitions/framework-map.md` | feature-delivery | modify | 镜像（`sync-mirrors.py --write --only shared` 生成） |
| `tests/contract/test_analyze_report_persistence.py` | pinned-test | create | 新守卫（FR-020 红/绿用例 + 结构断言） |
| `tests/contract/test_stage_class_wiring.py` | pinned-test | modify | affected pinned hit：analyze `BASELINE_SHA256` 重测量（126 US5 有意改 analyze 模板正文；`--spec`→`--spec-dir` 接口修复） |
| `.specify/features/126-analyze-report-persistence.md` | lifecycle-target | modify | `Draft → Planned` + `## Planned Delivery` 指针 + plan 事实 |
| `.specify/features.md` | lifecycle-target | modify | 126 行状态 `Draft → Planned` 与 Last Updated（表头同趟） |

- **Lifecycle target**: present — `.specify/features/<ID>.md` 详情文件与 `.specify/features.md` 索引行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。
- **证据落点类**: `.specify/specs/126-analyze-report-persistence/` 下的阶段证据文件（`test-evidence/`、`checkpoints/` 等，路径族谓词）由 C-33 允许差异集路径族覆盖；Wrap-up 记账记录族与 observer 实例路径同为 C-33 允许差异集非 EAS 类，不逐件枚举。

### Mirror Obligations

**Baseline measured before the edit**（2026-12-16，`research.md` M-04）：`python3 scripts/python/sync-mirrors.py --check` → rc 0；`templates/ == .specify/templates/`（23 files）、`skills/external/ == .specify/skills/`（540 files）、`skills/internal/ == .specify/skills/internal/`（163 files）、`agents/ == .specify/agents/templates/`（20 files）、`scripts/ == .specify/scripts/`（140 files）、`shared/ == .specify/shared/`（140 files）全部 byte-identical；六条 projection 检查 ok；`regen-command-copies.py --check` → rc 0。判据为**本 spec 触及的镜像对无 NEW drift**；绝不写预先断言的绝对通过。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/definitions/analyze-report-definitions.md` | `.specify/shared/definitions/analyze-report-definitions.md`（pair `shared → .specify/shared`，lenient） | `python3 scripts/python/sync-mirrors.py --check` 与编辑前基线比较无新增漂移；`cmp` 该对逐字节一致 |
| `scripts/python/analyze-report-check.py` | `.specify/scripts/python/analyze-report-check.py`（pair `scripts → .specify/scripts`，strict） | 同上；strict 不允许镜像侧多余文件 |
| `skills/internal/analyze-artifacts/SKILL.md` | `.specify/skills/internal/analyze-artifacts/SKILL.md`（pair `skills/internal → .specify/skills/internal`，lenient） | 同上 |
| `skills/internal/analyze-artifacts/references/validation-and-report.md` | `.specify/skills/internal/analyze-artifacts/references/validation-and-report.md`（同上） | 同上 |
| `templates/commands/analyze.md` | `.claude/commands/speckit.analyze.md`；`.github/prompts/speckit.analyze.prompt.md`；`.qoder/commands/speckit.analyze.md`；`.opencode/command/speckit.analyze.md`（per-tool 副本 via regen-command-copies.py；无 `.specify/templates/commands/` 镜像） | `regen-command-copies.py --check` 与基线比较无新增漂移；四份副本与模板同步 |
| `skills/external/sdd-loop-driver/references/stage-prompts.md` | `.specify/skills/sdd-loop-driver/references/stage-prompts.md`（pair `skills/external → .specify/skills`，lenient） | `sync-mirrors.py --check` 与基线比较无新增漂移；`cmp` 该对逐字节一致 |
| `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md`（同上） | 同上 |
| `shared/definitions/framework-map.md` | `.specify/shared/definitions/framework-map.md`（pair `shared → .specify/shared`，lenient） | `python3 scripts/python/sync-mirrors.py --check` 与编辑前基线比较无新增漂移；`cmp` 该对逐字节一致 |
| `docs/reference/commands/analyze.md`、`tests/contract/test_analyze_report_persistence.py`、规格子树、registry 载体 | —（无镜像 / 无分发义务；live 与测试面不镜像） | 登记为 no-mirror surfaces；`feature-ref.md` § 镜像映射同表 |

## Fact Impact Sweep

**Record shape**: this section carries one instance of the fact-impact-sweep record as defined by
`templates/plan-template.md` § `## Fact Impact Sweep` (the record-shape owner); 本 spec 的契约与
`data-model.md` 不复写该形状，也不声明本节之外的字段细化。Do not define a second shape.

**Scope**: `tests/`（`--include=*.py`）——扫描面的判据是「既有钉住断言的宿主树」；本特性新增/修改的 token、计数与措辞若会改动既有断言，只可能通过 `tests/` 下的断言发生。所有命令以仓库根为相对基准、可复算。
**Reading**: hits — `affected: 1`（10 条事实类：4 条零命中（F-1、F-3、F-5、F-6），5 条仅有 `coincidental` 命中（F-2、F-4、F-7、F-8、F-9），1 条 `affected`（F-10：`tests/contract/test_stage_class_wiring.py` analyze 剥离字节钉重测量）；全部命中的完整清单如下）。

### F-1 — token: 新载体/owner/检查器名称与新建路径

- **pattern**: `'analyze-reports|analyze-report-definitions|analyze-report-check|analyze_report_check|analyze-report-persistence|findings\.jsonl|digest\.json|round\.json|missing-digest|test_analyze_report_persistence'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'analyze-reports|analyze-report-definitions|analyze-report-check|analyze_report_check|analyze-report-persistence|findings\.jsonl|digest\.json|round\.json|missing-digest|test_analyze_report_persistence' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16）。

### F-2 — token: digest 字段名 `after_text`

- **pattern**: `'after_text'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'after_text' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_seal_merge_apply.py:576` — reason: 该测试局部变量 `after_text` 读取 merge-apply 文档，与 analyze digest 字段无关，断言文本不变。
  - coincidental `tests/contract/test_seal_merge_apply.py:577` — reason: 同上。
  - coincidental `tests/contract/test_seal_merge_apply.py:581` — reason: 同上。

### F-3 — token: 陈旧 coverage 形态 `account-clause-coverage.py --spec <spec-dir>` / 修正形态 `--spec-dir`

- **pattern**: `'account-clause-coverage\.py --spec|--spec <spec-dir>|account-clause-coverage\.py --spec-dir'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE --include='*.py' -- 'account-clause-coverage\.py --spec|--spec <spec-dir>|account-clause-coverage\.py --spec-dir' tests/`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16）。

### F-4 — token: 既有 `--spec` 子串断言（必须保持不触发的 coincidental 钉值）

- **pattern**: `'assert "--spec" in line'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE --include='*.py' -- 'assert "--spec" in line' tests/`
- **hits**:
  - coincidental `tests/contract/test_clause_coverage.py:1078` — reason: `--spec-dir` 仍包含子串 `--spec` 且不含 `--freeze`；该既有断言 MUST NOT 被改写，改后仍为绿，无需重钉。

### F-5 — wording: driver analyze log-only 产物措辞

- **pattern**: `'findings 报告正文|只读命令，不产新提交|findings report body|log-only'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'findings 报告正文|只读命令，不产新提交|findings report body|log-only' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16）。

### F-6 — token: `findings JSONL` 措辞

- **pattern**: `'findings JSONL'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'findings JSONL' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-16）。

### F-7 — wording: 只读边界/记账例外既有测试钉值

- **pattern**: `'No file writes|does not modify any files|no file writes|no artifact writes|read-only \*\*on artifacts\*\*|strictly read-only on artifacts|sanctioned bookkeeping exception|wrap-up engine entries|Wrap-up bookkeeping entries'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'No file writes|does not modify any files|no file writes|no artifact writes|read-only \*\*on artifacts\*\*|strictly read-only on artifacts|sanctioned bookkeeping exception|wrap-up engine entries|Wrap-up bookkeeping entries' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_sdd_loop_driver_wrapup_accounting.py:5` — reason: docstring 叙述既有修复；断言不变。
  - coincidental `tests/contract/test_sdd_loop_driver_wrapup_accounting.py:68` — reason: 断言 `stage-prompts.md` 只读变体含 `no file writes` / `no artifact writes`；本线不改该变体，断言不变。
  - coincidental `tests/contract/test_sdd_loop_driver_wrapup_accounting.py:101` — reason: 断言 `templates/commands/analyze.md` 不含 `no file writes`；实现保留该缺失，断言不变。
  - coincidental `tests/contract/test_sdd_loop_driver_wrapup_accounting.py:102` — reason: 同上错误消息文本。
  - coincidental `tests/contract/test_sdd_loop_driver_wrapup_accounting.py:104` — reason: 断言 `templates/commands/analyze.md` 含 `no artifact writes`；实现保留，断言不变。
  - coincidental `tests/contract/test_sdd_loop_driver_wrapup_accounting.py:105` — reason: 断言含 `sanctioned bookkeeping exception`；实现保留，断言不变。
  - coincidental `tests/contract/test_sdd_loop_driver_wrapup_accounting.py:106` — reason: 断言含 `read-only **on artifacts**`；实现保留，断言不变。
  - coincidental `tests/contract/test_expression_compatibility.py:756` — reason: `skills/internal/analyze-artifacts/SKILL.md` 允许条目 markers（`strictly read-only on artifacts` / `wrap-up engine entries`）；实现保留两字面量，断言不变。
  - coincidental `tests/contract/test_expression_compatibility.py:760` — reason: `templates/commands/analyze.md` 允许条目 markers（`read-only **on artifacts**` / `Wrap-up bookkeeping entries`）；实现保留两字面量，断言不变。

### F-8 — wording: docs 页只读句

- **pattern**: `'Strictly read-only|does not modify any files'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'Strictly read-only|does not modify any files' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_team_view_degradation_contract.py:10` — reason: 该文件 docstring 的 “Strictly read-only:” 描述自身只读断言；不钉 `docs/reference/commands/analyze.md`，断言不变。

### F-9 — count: feature registry `Total Features` 与行数一致性

- **pattern**: `'Total Features'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'Total Features' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_anchor_layout_migrate.py:129,134,145` — reason: 迁移夹具的示例文本，与当前 registry 无关。
  - coincidental `tests/contract/test_registry_completeness.py:50,51` — reason: 动态解析 `Total Features` 并与行数比较；本线只改 126 行 Status/Last Updated、不改行数（121），断言保持绿。
  - coincidental `tests/integration/test_migrate_us2_safety.py:394,400,424` — reason: 迁移夹具示例文本，与当前 registry 无关。

### F-10 — token: 077 stage-class 守卫的 analyze 剥离字节钉

- **pattern**: `'be7cc9a7dcf1|1afe5a14276e'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'be7cc9a7dcf1|1afe5a14276e' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_stage_class_wiring.py` — current: `be7cc9a7dcf1dea439f39f7a050b0d4d2e4971c03e691acfb94facf57b89f826` — expected re-pin: `1afe5a14276e4b65891032b8e7e9947cd6e1704a1d67d4fbebd43ba94b763ccf`

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this plan carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | spec 目录内可新增报告/ledger/digest 持久化载体且不触碰既有 spec 目录与分析对象产物；repo 的 spec 目录约定可容纳该子目录 | M-01（既有 spec 子目录 `test-evidence/`/`notes/` 先例；requirements § 现状锚点） | verified | — |
| EP-002 | `account-clause-coverage.py` 的真实 CLI 接受位置参数与 `--spec-dir`，拒绝 `--spec`（exit 2）；既有 `test_clause_coverage.py` 的 `--spec` 子串断言对 `--spec-dir` 仍成立 | M-03（`--spec` rc=2 / `--spec-dir` rc=0；argparse L573/584/587；guard L1078） | verified | — |
| EP-003 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增契约守卫并支持定向/全量名级比较 | `bash scripts/bash/run-tests.sh --help` 实测给出 `usage/options/side-effects/exit-codes` 与 `--names-out`/`--full`（M-09 基线读数）；新增守卫收集待 implement 实测 | unverified | — |
| EP-004 | 分发脚本（`sync-mirrors.py` / `regen-command-copies.py` / `specify init` 复制路径）覆盖本线触达的源（skills/internal、skills/external、templates/commands、shared、scripts；docs 不属复制面） | M-04（sync-mirrors --check rc 0 六对；MIRROR_PAIRS L93–99；regen --check rc 0；`copy_local_templates` L2441 复制 scripts/templates/skills/shared 并生成 per-tool 副本） | verified | — |
| EP-005 | 既有相关守卫（`test_clause_coverage.py`、`test_closed_set_claims.py`、`test_expression_compatibility.py`、`test_mirror_parity_suite.py` 等）在位且允许加法式扩展与同趟钉值更新 | M-07（各守卫钉值行号与标记实测；`test_mirror_parity_suite.py` 动态派生镜像对；Fact Impact Sweep `affected: 1`：F-10 `test_stage_class_wiring.py` analyze 字节钉重测量，见 § Fact Impact Sweep） | verified | — |
| EP-006 | 只读证明（`git status --porcelain`）可在持久化落盘前执行，或在声明路径排除后可复算；validator 无写盘副作用 | M-01（`validation-and-report.md` §5.5 Read-only proof 要求 `git status --porcelain` unchanged；持久化位于 wave 之后，C-06 设计；当前工作树 clean） | verified | — |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else. The dependency set these rows are extracted from MUST be declared in this section.

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `002`: `.specify/features/002-analyze-command.md`（无 spec 目录 / 无 `verification.md`）
- `063`: `.specify/features/063-review-p1-governance.md`, `.specify/specs/063-review-p1-governance/verification.md`
- `105`: `.specify/specs/105-runtime-store-layout/verification.md`（无独立 105 详情文件；`features.md` 105 行 Details 指向 024 详情）
- `114`: `.specify/features/114-driver-stability-hardening.md`, `.specify/specs/114-driver-stability-hardening/verification.md`
- `119`: `.specify/features/119-driver-gate-batch.md`, `.specify/specs/119-driver-gate-batch/verification.md`
- `124`: `.specify/features/124-docs-pattern-discipline.md`, `.specify/specs/124-docs-pattern-discipline/verification.md`

三源抽取读数（M-09，2026-12-16 实测）：六份候选的详情均无 `## Deferred` 节；五份 verification 的
`blocked|deferred|partial` 状态行仅 `124:SC-008_status`（`124/verification.md:311`）1 行；
`deferred_tasks=` 在五份 verification 均为空（0 行）；002 无 verification；105 无详情文件。合计 1 行待处置。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `124:SC-008_status` | not-applicable | — | this-slice | 124 自身文档模式/索引验收状态（partial）；本线不改文档空间、不消费其测量；边界是语义的（docs R1/R2 vs analyze 持久化） |
| 2 | — | not-applicable | — | — | 零行读数：`002` 无 verification；`063`/`105`/`114`/`119` verification 无 blocked/deferred/partial 状态行且 `deferred_tasks=` 为空；六份详情/详情候选均无 `## Deferred`。本行处置抽取为空的读数，不连接任何源行 |

## Complexity Tracking

N/A — Constitution Check 26 行全部 Pass，无 Fail / Partial 行需要理由。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-16):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 14 entities（E-1…E-14）+ 18 invariants（I-01…I-18）+ 16 validation rules（V-01…V-16） |
| Contracts | `contracts/` | 5 files, 33 clauses（C-01…C-33）：`persistence-carrier`（C-01…C-06）、`ledger-records`（C-07…C-15）、`digest-and-checker`（C-16…C-20）、`owner-and-wiring`（C-21…C-27）、`guard-and-boundary`（C-28…C-33） |
| Quickstart | `quickstart.md` | 4 scenarios（S-1 首轮持久化推演无命令；S-2 两轮复检与 delta 无命令；S-3 检查器调用 per-example disclaimed with premises；S-4 镜像/命令副本基线核对 executed 实测） |
| Feature reference | `feature-ref.md` | 9 shared delivery roots + mirror mapping 9 rows（8 source rows + 1 no-mirror row）+ FR→clause 23 rows + SC→evidence 10 rows + cross-feature boundaries 6 rows + registry/lifecycle |
| Research | `research.md` | Q1–Q9 + M-01…M-10 + C-D1…C-D5 |
| Evidence | `test-evidence/`（证据落点类 = `.specify/specs/126-analyze-report-persistence/` 下证据文件） | research-measurements.txt / plan-gates.txt / plan-audit.md / plan.jsonl |

契约形态读数（2026-12-16，`clause_extract.py` 按条款解析器语义逐文件复算）：五份契约的条款定义行
（`- **C-NN** ...`）可提取且形态 `md-bold-closed`，clause id 连续 C-01…C-33；`pre-analyze-check --stage plan`
的 clause 提取读数见 `test-evidence/plan-gates.txt`（以该门实际输出为准，本节不预写计数）。
