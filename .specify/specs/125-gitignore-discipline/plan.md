# Implementation Plan: 125-gitignore-discipline — Gitignore Discipline（忽略纪律）

**Branch**: `125-gitignore-discipline` | **Date**: 2026-12-14 | **Spec**: `.specify/specs/125-gitignore-discipline/requirements.md`
**Requirement → Feature**: `125-gitignore-discipline` → Feature 125 Gitignore Discipline（忽略纪律）
**Input**: Specification from `.specify/specs/125-gitignore-discipline/requirements.md`（23 FR / 10 SC / 14 assumptions / 10 RS / 6 EP；clarify 11 条 Clarifications 行已回写），`.specify/constitution.md` v1.22.0，本阶段 Phase 0 实测（`research.md`）。

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This plan restates none of their rules.

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`。分区规则 `decompose-plan-v1`：plan 阶段以单一成文链落地（research → contracts → data-model → quickstart/feature-ref → plan → gates → 同作者审计 → registry），后件消费前件落盘输出，按 `single-unit` 串行；无并发 dispatch/settle 区间读数，故 `effective=not_evaluated`。

## Summary

把用户委托的「尊重项目 `.gitignore` 及其 pattern、从规则源头杜绝 agent 生成未忽略临时文件并被误提交」落成一条可判定的完整闭环：

- **宪法原则**：项目 `.gitignore` 及其 pattern 是项目意志关于「什么不得进入版本控制」的权威载体；除封闭例外外，不得创建/遗留/暂存/提交未被 `.gitignore` 覆盖且非意图交付物的文件；两个校验点（写入前 + 暂存/提交前）；违反显式呈现并由 `confirmation-gates` 治理；原则只承载权威载体、硬禁止、两个校验点、指针与零新机制句。live 编 `XXVI.`、template 编 `XXV.`，标题逐字 `Gitignore Discipline (忽略纪律)`；live 版本 1.22.0 → 1.23.0 并 prepend Sync Impact Report。
- **instructions 完整流程**：template + live 新增顶层 `## Gitignore Discipline (忽略纪律)`，覆盖四阶段（创建前分类 → 落盘前忽略校验 → 暂存/提交前门控 → 清理与例外）并以指针接入 owner 页、`artifact-commit-step.md`、`confirmation-gates.md`、`temp-directory-discipline.md`、`directory-governance.md`、门控脚本与阶段命令；不复述 owner 规则表。
- **单一 owner 页**：新建 `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md` 经 `sync-mirrors.py --write` 生成）承载完整规则正文（含封闭五项例外、`git add -f` 授权记录四字段、违反处置与降级、相邻 owner 边界）；定义点计数 = 1。
- **只读门控脚本**：`scripts/python/gitignore-gate.py`（镜像 `.specify/scripts/python/gitignore-gate.py`）提供 `check-ignore`（三值 `ignored` / `not-ignored` / `non-git`）与 `classify`（四值 `intended` / `ignored-authorized` / `ignored` / `unignored-undeclared`）两个动作，退出码 0/1/2，确定性、零写盘、无网络；`artifact-commit-step.md` 暂存步前一行指针接入。
- **确定性守卫与钉值**：新建 `tests/contract/test_gitignore_discipline.py`（FR-013(a)–(e) + FR-015/016/017 例外与边界 + 结构断言）；同趟重钉 4 个既有测试文件的受影响计数/版本/清单钉值（double-landing、fast-fail、pinning-distribution、script-interface test_c26）。
- **分发与自托管**：框架源经既有 `sync-mirrors.py` / `generate-instructions.sh` / `specify init` 抵达 `.specify/` 镜像与下游项目；零新机制、零新服务、零新顶层目录；既有 owner 正文零改写（仅 `artifact-commit-step.md` 一行指针）。

**Fidelity ledger**（owner: `shared/definitions/commission-fidelity-definitions.md` §2；按 `source_span` 原文出现序）：

- `source_span`: `Input L8「需要在constitution和instruction中增加一个完整的流程」` · `kind`: `carried` · `target_span`: `Summary 交付面（宪法原则 + instructions 完整流程）/ C-02, C-04`
- `source_span`: `Input L8「需要让speckit框架充分尊重项目中的.gitignore以及其中的pattern」` · `kind`: `carried` · `target_span`: `Summary 宪法原则 / C-02（权威载体 + 全部 ignore 层 + git 语义）`
- `source_span`: `Input L8「.gitignore」→ 术语派生` · `kind`: `renamed` · `target_span`: `标题与概念名 Gitignore Discipline（忽略纪律）；保留 .gitignore 为原词别名` · `reason`: `规范标题由用户原词 .gitignore 派生，不主张为委托原词`
- `source_span`: `Input L8「speckit框架」「项目」「agent」（受众与受益）` · `kind`: `carried` · `target_span`: `Summary 约束对象（框架流程与 agent，服务于项目版本控制排除意志）/ C-02, C-04`
- `source_span`: `Input L8「agent经常会生成一些不符合规范的临时文件」` · `kind`: `carried` · `target_span`: `Summary 故障情景 + 硬禁止与封闭例外 / C-15, C-19`
- `source_span`: `Input L8「这些文件不被@.gitignore 包含经常会不小心被提交到git中」` · `kind`: `carried` · `target_span`: `Summary 故障情景 + 守卫红例 / C-02, C-09, C-11, C-20`
- `source_span`: `Input L8「我希望能够彻底解决这个问题,在一开始的规则中就杜绝这些现象」` · `kind`: `carried` · `target_span`: `Summary 规则层 + 两个校验点（创建/写入前与暂存/提交前）/ C-02, C-04, C-20, C-21`

## Technical Context

**Language/Version**: Markdown（宪法/模板/instructions/owner 页） + Python `>=3.8` 标准库 only（门控脚本 `gitignore-gate.py`、pytest 守卫；`pyproject.toml` 既有 `requires-python = ">=3.8"`，零新增第三方依赖）。
**Primary Dependencies**: 零新增——复用 git CLI（实测 2.43.5：`git check-ignore` / `git ls-files` / `git rev-parse`）、`scripts/bash/run-tests.sh`（唯一测试入口）、`scripts/python/sync-mirrors.py`（镜像生成/核对）、`scripts/bash/generate-instructions.sh`（instructions 按节加法 reconcile）、`src/specify_cli/__init__.py` 的 `copy_local_templates`（init 分发）与既有 pytest。
**Storage**: 无新存储、无新运行时目录、无 `.gitignore` 规则新增（既有 `.specify/.gitignore` 已含 `.tmp/`、`state/` 等）；授权记录落在当前运行既有的记录面（本 spec 子树 `test-evidence/`、`notes/` 证据落点类文件，或运行 session / closeout 记录；证据落点类按 C-23/SC-009 路径族谓词 = 两子树下全部文件与 spec 根 `coverage-baseline.txt`）；证据落既有 `test-evidence/`。
**Testing**: 唯一入口 `bash scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`，缺省并行档）。阶段预算：plan 为文档型阶段，`targeted-set-v1` 在 `stage_base=388d6ff87` 上无可执行面选择，E3 行记 `status=not-run-docs-only`（六项缩减字段）；本阶段只跑确定性门与只读测量（`test-evidence/research-measurements.txt`）。
**Target Platform**: 框架仓（framework sources + `.specify/` 运行时镜像 + 本仓 live 宪法/instructions）；分发面经 `sync-mirrors.py`、`generate-instructions.sh`、`specify init` 抵达下游项目；`tests/` 与规格子树是本仓测试/设计面（不随框架分发）。
**Project Type**: prompt/document framework + CLI 分发包（Markdown 规范正文 + 只读 Python 门控脚本 + pytest 契约守卫；无 UI、无网络、无常驻服务）。
**Performance Goals**: 无运行时性能 SLA；门控脚本只做少量 git 只读查询，毫秒—亚秒级。
**Constraints**: 变更集 MUST ⊆ Expected Artifact Set ∪ 证据落点类（SC-009 五要件：基线参照物 = feature base `aaccec31d`；比较单元 = plan 声明的产物类，即 Expected Artifact Set 四类 + 证据落点类（C-23）；允许差异集 = `plan.md` § Expected Artifact Set 的 33 个具名成员 ∪ 证据落点类（`.specify/specs/125-gitignore-discipline/test-evidence/` 与 `.specify/specs/125-gitignore-discipline/notes/` 下全部文件，加 spec 根 `.specify/specs/125-gitignore-discipline/coverage-baseline.txt`，路径族谓词，机械复算）；`sync-mirrors.py` / `generate-instructions.sh` 依赖映射仅用于校验镜像/投影对子集，不用于推导其余成员；允许集之外与基线逐字节一致 + 允许集之内通过结构不变量；零未定义聚合词）；零新机制/服务/第二分类数据文件（FR-021）；既有 owner 页既有正文零改写（唯一例外：`artifact-commit-step.md` 暂存步前一行指针，FR-011）；既有守卫断言不得削弱（FR-020/FR-023）；镜像 MUST 由既有生成器产出且 byte-identical（FR-019）；新/改规范正文满足双语、用户可理解性、`BLOCKING_RE` 零新增命中、Closed-Set Claims（FR-022）。
**Scale/Scope**: 规格子树 1 份 plan + 1 research + 1 data-model + 1 quickstart + 5 contracts（24 条款）+ 1 feature-ref + 证据 4 份；框架源 6 个编辑/新建面 + 6 个 `.specify/` 镜像；测试面 1 个新守卫 + 4 个受钉测试文件重钉；生命周期载体 2 个（feature detail + 索引行）。

**Plan Assumptions（plan 阶段记录的标准裁决）**：

- **PA1 — 落点与命名固定（clarify 裁定沿用）**：owner 页 `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md`）；门控脚本 `scripts/python/gitignore-gate.py`（镜像 `.specify/scripts/python/gitignore-gate.py`）；守卫 `tests/contract/test_gitignore_discipline.py`；宪法标题 `Gitignore Discipline (忽略纪律)`，live `XXVI.` / template `XXV.`。
- **PA2 — 门控 CLI 封闭文法**：`gate-interface.contract.md` C-08…C-13 钉死两个动作、封闭选项集（`--repo` / `--stdin` / `--intended` / `--intended-file` / `--authorization-file` 与三个标志）、封闭输出 JSON 形状与退出码 0/1/2；实现不得增删选项或改变判决序。
- **PA3 — 授权权威的程序可判形态**：`authority` 仅接受 `user: <非空引文/指针>` 或 `record:<仓库根相对 .md 路径>#<非空具名裁定>`（路径可解析且裁定字面出现）；其他形态（含 agent/self 自我授权）按无效记录处理；`recorded_at` 以 ISO-8601 UTC 正则校验。
- **PA4 — 同作者评分已委派**：Constitution Check 与生成后质量门的评分对象由本会话作者所写，按 `.specify/shared/workflow/objective-analysis-gate.md` 派发两个不相交作用域的 fresh-context 只读审计（宪法合规 / 生成后质量与完整性），回传显式异常行；结果落 `test-evidence/plan-audit.md`。
- **PA5 — 同趟重钉的受影响集合**：4 个测试文件（`test_constitution_double_landing.py`、`test_fast_fail_discipline.py`、`test_pinning_distribution.py`、`test_script_interface_contract.py::test_c26_generator_skill_carries_the_mandate_entry`）按 Fact Impact Sweep 逐项重钉；后两者是本次 sweep 发现的需求未点名钉值（`test_pinning_distribution.py` 42/43、`test_script_interface_contract.py::test_c26` 陈旧 14→18）；其余既有守卫不触碰。
- **PA6 — 文档型阶段测试预算**：plan 不跑 pytest；E3 行 `status=not-run-docs-only`（`test-evidence/plan.jsonl`）；守卫与场景测试证据留待 implement；`run-tests.sh --collect-only` 仅作机制测量记录于 M-06。
- **PA7 — `.specify/.gitignore` 模板与已安装副本本线不改**：无新运行期目录；既有规则（`.tmp/`、`state/` 等）保持并验证 byte-identical；`templates/gitignore-specify-template` 不在本线 Expected Artifact Set。
- **PA8 — instructions 新节位置固定**：置于 `## Temporary Directory Discipline` 之后、`## Script Interface Contract` 之前；不触碰 `DISCIPLINE_ORDER`（Token Efficiency / User-Facing Comprehension / Fast Fail / Dogfooding）与 `CONTIGUOUS_THREE`（Documentation Map / Proactive Flow Trigger / Fact, Correctness & Logic Checks）。
- **PA9 — 单一既有 owner 编辑面**：除 `shared/workflow/artifact-commit-step.md` 加一行指针外，`temp-directory-discipline.md`、`directory-governance.md`、`confirmation-gates.md`、`scan-temp-usage.py`、`scan-confirmation-gates.py` 既有正文零改写。
- **PA10 — 事实以实测为准**：本 plan 引用的计数/钉值/路径均为 2026-12-14 本 worktree 实测（`research.md` M-01…M-11 + clarify-facts）；未测项不宣称，`plan-gates.txt` 记录终读。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**判据范围声明**：本表从 `.specify/constitution.md` v1.22.0 的 25 条现行原则动态派生（`^### <numeral>. <name>` 按出现顺序）；本特性自身将在 implement 阶段追加 `XXVI. Gitignore Discipline (忽略纪律)`（模板侧 `XXV.`），该条不属现行 roster，故不在本表内。本表判据对象是 plan 阶段的产物与设计裁决；Expected Artifact Set 中的 `feature-delivery` 与 `pinned-test` 成员是 implement 阶段的交付，其执行合规由 review 按同表复核。

**Core Principles Compliance**（rendered from `.specify/constitution.md` v1.22.0，25 条原则按出现顺序逐条派生）：

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 本 plan 由已验证 `requirements.md`（23 FR / 10 SC）派生；5 份契约 24 条款逐条承载 FR；`feature-ref.md` 给出 FR→条款与 SC→证据映射 |
| II | Feature-Centric Development | ✅ Pass | Feature 125 在本阶段 `Draft → Planned`（registry 行 + 详情文件 + `## Planned Delivery` 指针）；无其他 Feature 状态变更 |
| III | Intent-Driven Development | ✅ Pass | 委托原文 → requirements 23 FR → 契约条款；A-01…A-14、clarify 6 裁决与 PA1…PA10 显式披露全部裁决 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 设计交付含行为门控脚本 `scripts/python/gitignore-gate.py`（C-08…C-13）与行为/结构守卫 `tests/contract/test_gitignore_discipline.py`（C-20 / C-21）；implement 按先红后绿落地守卫与受钉测试，无模板类豁免 |
| V | AI Agent Integration Standards | ✅ Pass | 零 agent 名册/配置/tier/指令符号链接变更；无新命令或技能 |
| VI | Continuous Quality & Observability | ✅ Pass | 守卫以红/绿 fixture 与结构断言把约束变成可判定读数；失败名基线相对冻结基线判零新增；机制侧修复（owner 页 + 门控 + 守卫）而非实例补丁 |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 独立绑定 Feature 125（clarify reuse-first 复扫保留）；状态上限 `Planned`；plan 集由已验证规格派生（宪法 VII 流程） |
| VIII | Code as the Single Source of Truth | ✅ Pass | Phase 0 读数全部来自实读与执行（M-01…M-11）；门控行为事实 owner 为脚本代码，规则语义 owner 为 owner 页 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 零新 Daemon/linter/服务/登记系统/第二分类数据文件；门控脚本复用 git 与既有脚本面；守卫只判既定契约（C-23） |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新 owner 页用小写 kebab-case `shared/guidelines/gitignore-discipline.md`；无保留文件名占用；规格布局不变 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 两顶帽子具名：框架源（templates/shared/scripts/skills）编辑后由既有 `sync-mirrors.py`/`generate-instructions.sh` 投影到 `.specify/` live 副本；镜像不手改 |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 `sync-mirrors.py`、`generate-instructions.sh`、`specify init`、`run-tests.sh` 与 git CLI；零新生成器/构建脚本 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 规则在创建前与提交前两个源头拦截误提交（Task Understanding / Change Validation）；claim 以实测读数支撑 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 规则正文定义点 = 1（owner 页）；宪法/instructions 只含摘要 + 路径指针；既有 owner 页不复制新正文；镜像为机械副本且可校验 |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 面向人呈现的违规消息给路径 + 原因；新文档按既定读者面写作并双语呈现核心概念；不新造行话 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 违规/非 git/已跟踪命中均显式呈现，不静默吞掉；plan 实测发现的需求外钉值（PA5/C-D1/C-D2）就地纠正并披露于 research.md |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 零新顶层/运行时目录；临时测量走受制裁根 `~/tmp/125-gitignore-discipline/plan-probe/` 并同操作清理；证据落既有 `test-evidence/` |
| XVIII | Grounded Naming | ✅ Pass | 命名取委托原词 `.gitignore` 与概念派生标题 `Gitignore Discipline（忽略纪律）`（派生关系已在 Summary fidelity ledger 记为 `renamed` 并保留原词别名）；路径即语义 `gitignore-gate.py` / `gitignore-discipline.md` |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径即语义（`shared/guidelines/gitignore-discipline.md`、`scripts/python/gitignore-gate.py`）；owner 页按阶段组织，单节单一职责 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 新守卫为小 fixture 测试，经唯一 runner 默认并行档运行；不改 runner 参数；未新增慢测或时长注册表 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 新脚本只读（basis `optional-read-only`），仍提供 `-h/--help/--version`、四标签帮助与未知选项 exit 2；无写触发选项；零写盘（C-08） |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本阶段在进入与收尾重读规则与目标；方向判定记录于 `test-evidence/plan-audit.md` |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更为 AI 撰写；合并历史评审按既有 git workflow 声明执行；不新增第二评审台账 |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | 无新 command / skill 面；门控脚本不是 human-facing 命令面；现有面朝向不变 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | 委托原文在 requirements `**Input**` 逐字承载（SC-008）；本 plan 的 Summary 携带 owner 形态 fidelity ledger（封闭字段 `source_span` / `kind` / `target_span` / `reason`，按原文序；无 `dropped` 条目）；四个要件类（范围量词、质量约束、受众与受益、情态与顺序）均显式承载或处置 |

**Gates Status**: ✅ All gates pass — 25/25 rows Pass，无 Fail / Partial 行。

**Re-check after Phase 1**: 2026-12-14 — 设计产物（`research.md`、`data-model.md`、5 份契约、`quickstart.md`、`feature-ref.md`）落盘后复跑本表：25 行维持 Pass（IV 原判 Partial 已按同作者审计 Finding 1 纠正为 Pass：本特性交付行为门控脚本与行为/结构守卫，不属模板类豁免）。复检要点：① 24 条主条款与 FR-001…FR-023 全覆盖（`feature-ref.md` 映射表）；② 宪法原则标题/编号/钉值与 clarify 裁决一致；③ 门控接口与授权记录四字段在 `gate-interface.contract.md` 与 `data-model.md` 之间一致；④ 变更集 ⊆ Expected Artifact Set（证据落点类除外）且无未定义聚合词；⑤ Fact Impact Sweep 的 affected 文件全部进入 Expected Artifact Set。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file — it MUST NOT restate the criteria table, the rejection list or the threshold table.*

### T-001 — 候选路径门控做成独立只读脚本，而非扩展既有扫描器或把判定埋进守卫

- **decision**: 新增独立只读脚本 `scripts/python/gitignore-gate.py` 承载 `check-ignore` 与 `classify` 两动作，供所有流程驱动提交在暂存前调用。
- **antithesis**: 扩展现有确定性扫描器 `scripts/python/scan-temp-usage.py` 增加候选路径判定动作；当项目只想维持一份脚本清单与一个扫描器入口时它更优——少一个 CLI 面，少一份接口契约探针表面积。
- **binding_constraints**:
  - pole_a: FR-014 要求一个可被提交流程在暂存前调用的确定性候选路径判定，且自带动作面与退出码；FR-012/FR-021 要求既有扫描器的扫描边界与规则保持不变。
  - pole_b: 零新脚本保持 `scripts/python/` 脚本清单与接口契约面不增，减少维护与探针成本。
- **discriminating_evidence**: 检查 `scripts/python/scan-temp-usage.py` 的现有调用面是否已经提供候选路径分类动作，且能否在不修改其已声明扫描边界的前提下承载 `check-ignore`/`classify` 两动作与 0/1/2 退出码；结果二值：能 / 不能。实测：不能（其 CLI 只有 `--root`/`--json`/`--summary`，语义是文档与 shell 的临时用法静态扫描，扩写将改动 FR-012 保护的既有边界）。
- **expected_sacrifice**: SC-002 Source ↓ 新增一条 CLI 接口契约面（帮助/版本/未知选项/零副作用探针）与一个脚本文件，需在守卫与脚本接口测试中额外维护。
- **revision_trigger**: 若新脚本面连续两个版本出现接口契约回归，或与既有门控动作出现重叠（同输入双查询）≥2 次 → 重开，评估折叠进既有引擎并同步修订宪法原则与 owner 页边界。

### T-002 — classify 候选忽略判定与已跟踪命中扫描共用 `--no-index` 查询语义

- **decision**: `classify` 对候选路径的忽略判定用 `git check-ignore --no-index --stdin -z`（与 C-09/C-11 同一查询语义；`--no-index` 使已跟踪/已暂存候选同样按 `.gitignore` 规则报告命中），另用 `git ls-files -z` 加同一 `git check-ignore --no-index --stdin -z` 单独扫描已跟踪命中忽略 pattern 的文件作为 `tracked-ignored` finding（仅报告、不改变候选判决与退出码）。
- **antithesis**: 候选判定只用默认 `git check-ignore --stdin -z`（不传 `--no-index`，已跟踪/已暂存路径不报告），仅 `tracked-ignored` finding 扫描才传 `--no-index`；当候选只可能是未跟踪路径时它更贴近 git 默认过滤，但已暂存/已跟踪且被 `.gitignore` 覆盖的候选会漏判 `ignored`，与 C-11/C-20(b) 冲突。
- **binding_constraints**:
  - pole_a: FR-008 要求被 `.gitignore` 覆盖且无授权的候选不得暂存（含已暂存/已跟踪路径，C-20(b)）；FR-016 要求已跟踪文件命中忽略 pattern 时只报告 finding、不静默移除；未被忽略的已跟踪正常修改在意图集合内仍判 `intended` 放行。
  - pole_b: 候选查询以单次 `--no-index` 查询完成，避免按未跟踪/已跟踪拆分多路候选查询；findings 扫描沿用一次 `git ls-files -z` 遍历。
- **discriminating_evidence**: 在 fixture 中创建命中 `.gitignore` 的已跟踪/已暂存文件，分别运行默认与 `--no-index` 的 `git check-ignore --stdin -z`；结果二值：默认查询是否报告该路径 / `--no-index` 是否报告。实测：默认 rc=1 空输出（不报告），`--no-index` rc=0 输出该路径（报告）；据此候选判定采用 `--no-index`。
- **expected_sacrifice**: SC-002 / SC-006 Source ↑ `tracked-ignored` finding 扫描沿用独立 `git ls-files -z` 遍历（只报告、不改变退出码），每次 `classify` 增加一次已跟踪文件遍历开销；已暂存/已跟踪被忽略候选在无授权时判 `ignored` 拒绝，fixture 必须覆盖该分支。
- **revision_trigger**: 若 verification/守卫读数中两次连续测量显示两路扫描使门控总耗时 >2 秒，或 git 改变 `--no-index` 对已跟踪/已暂存路径的报告行为 → 重开，改写判定序并在契约与 owner 页同步修订。

### T-003 — 非 git 上下文以显式 `non-git` 判决/降级退出呈现

- **decision**: 在非 git 上下文，`check-ignore` 对每个查询路径输出 `non-git` 判决并以 exit 2 退出，`classify` 以 exit 2 并在 stderr 明示 `non-git` 降级；两动作均不产生任何放行判决。
- **antithesis**: 把非 git 上下文并入普通输入错误（仅 exit 2 + 通用错误文本，不设 `non-git` 专值）；当门控只关心「成功/失败」且由上层统一处理环境错误时它更优——输出契约少一个值。
- **binding_constraints**:
  - pole_a: FR-017 要求流程显式声明非 git 事实并降级，MUST NOT 伪造「已通过检查」；FR-013(e) 的写入前校验需要显式区分「未忽略」与「无法校验」。
  - pole_b: 错误契约只保留单一通用 exit 2 文本与最小关闭集合，不新增额外的封闭判决值或错误码分支（接口面最小化）。
- **discriminating_evidence**: 在无 `.git` 的目录运行 `git -C <dir> check-ignore --stdin -z <<< foo`；结果二值：退出码是否为 128 且 stderr 含 `not a git repository`（若是，则流程可用该原语稳定映射到 `non-git` 显式降级；若否，则不设专值）。实测：rc=128 且 stderr 为 `fatal: not a git repository ...`（M-05）。
- **expected_sacrifice**: SC-003 Source ↓ 新增一个封闭判决值/降级分支需要两动作的守卫与流程文档同步覆盖，增加测试用例面。
- **revision_trigger**: 若下游流程无法区分 `non-git` 与参数错误并把非 git 误报为检查通过（观察到 ≥1 次事故），或上游 git 语义改变非 repo 退出码 → 重开，调整降级载体并在契约与 owner 页同步。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/125-gitignore-discipline/
├── requirements.md      # Specification（requirements / clarify 输出；plan 仅对 FR-005 做一处记号级引用澄清）
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output — Q1–Q8、M-01…M-11、C-D1…C-D6
├── data-model.md        # Phase 1 output — E-1…E-11、I-01…I-10、V-01…V-12
├── quickstart.md        # Phase 1 output — S-1…S-4
├── contracts/           # Phase 1 output — 五份契约（24 条款 C-01…C-24）
├── feature-ref.md       # Phase 1 output — 交付根、镜像映射、FR→条款（23 行）、SC→证据（10 行）
├── test-evidence/       # 阶段证据（research-measurements / plan-gates / plan-audit / plan.jsonl 等）
├── checklists/          # requirements 阶段检查清单（既有）
├── checkpoints/         # 驱动检查点（既有）
├── tasks.md             # Phase 2 output (/speckit.tasks command — NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement command)
```

### Source Code (repository root)

```text
.specify/constitution.md                                 # live 宪法：XXVI 原则 + Sync Impact Report + 版本 1.23.0
templates/constitution-template.md                       # 框架源：XXV 原则块
.specify/templates/constitution-template.md              # 镜像（sync-mirrors.py 生成）
templates/instructions-template.md                       # 框架源：新顶层节 ## Gitignore Discipline (忽略纪律)
.specify/templates/instructions-template.md              # 镜像（同上）
.specify/instructions.md                                 # live instructions：generate-instructions.sh 注入新节
shared/guidelines/gitignore-discipline.md                # 框架源：规则正文唯一 owner 页（新建）
.specify/shared/guidelines/gitignore-discipline.md       # 镜像（同上）
shared/workflow/artifact-commit-step.md                  # 框架源：## The step 暂存步前一行指针（纯加法）
.specify/shared/workflow/artifact-commit-step.md         # 镜像（同上）
scripts/python/gitignore-gate.py                         # 框架源：只读门控脚本（新建：check-ignore / classify）
.specify/scripts/python/gitignore-gate.py                # 镜像（同上；scripts pair strict）
skills/internal/manage-constitution/SKILL.md             # 框架源：MUST-include 清单第 18 条
.specify/skills/internal/manage-constitution/SKILL.md   # 镜像（同上）
tests/contract/test_gitignore_discipline.py              # 新守卫（FR-013 + 例外/边界 + 结构）
tests/contract/test_constitution_double_landing.py       # 受钉测试：TEMPLATE/LIVE/COMMAND 计数与 watchlist
tests/contract/test_fast_fail_discipline.py              # 受钉测试：版本/原则行/节计数/watchlist 长度
tests/contract/test_pinning_distribution.py              # 受钉测试：节计数字面量 42/43 → 43/44
tests/contract/test_script_interface_contract.py         # 受钉测试：MUST-include 计数 14 → 18（陈旧重钉）
.specify/features/125-gitignore-discipline.md            # Feature 详情：Draft → Planned + Planned Delivery 指针
.specify/features.md                                     # Feature 索引 125 行：Status → Planned + Last Updated
```

**Structure Decision**: 本特性在既有框架仓布局上新增 **3 个文件**——规则正文 owner 页
`shared/guidelines/gitignore-discipline.md`、只读门控脚本 `scripts/python/gitignore-gate.py`、守卫模块
`tests/contract/test_gitignore_discipline.py`（及其按 `MIRROR_PAIRS` 必需的两个 `.specify/` 镜像），其余
为既有文件的加法/钉值编辑（宪法/模板/instructions/artifact-commit-step/manage-constitution/4 个受钉测试
/注册表）；零新顶层目录、零新运行时目录、零新机制或服务。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/125-gitignore-discipline/plan.md` | standard-spec-stage | create | 本文件 |
| `.specify/specs/125-gitignore-discipline/research.md` | standard-spec-stage | create | Phase 0 八问调研 |
| `.specify/specs/125-gitignore-discipline/data-model.md` | standard-spec-stage | create | E/I/V 设计投影 |
| `.specify/specs/125-gitignore-discipline/quickstart.md` | standard-spec-stage | create | S-1…S-4 |
| `.specify/specs/125-gitignore-discipline/contracts/input-and-verbatim.contract.md` | standard-spec-stage | create | C-01 |
| `.specify/specs/125-gitignore-discipline/contracts/governance-landing.contract.md` | standard-spec-stage | create | C-02…C-07 |
| `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md` | standard-spec-stage | create | C-08…C-13 |
| `.specify/specs/125-gitignore-discipline/contracts/owner-page-rules.contract.md` | standard-spec-stage | create | C-14…C-19 |
| `.specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md` | standard-spec-stage | create | C-20…C-24 |
| `.specify/specs/125-gitignore-discipline/feature-ref.md` | standard-spec-stage | create | 交付根与 FR/SC 映射 |
| `.specify/specs/125-gitignore-discipline/verification.md` | standard-spec-stage | create | implement 阶段产出（`/speckit.implement`）；本阶段不创建，但它是本制品集的成员 |
| `.specify/specs/125-gitignore-discipline/requirements.md` | standard-spec-stage | modify | plan 阶段对 FR-005 的一处外部测试条款引用做记号级澄清（单数字条款记号 → 「节传播检查」），不改 FR/SC 语义；其余修改归 requirements / clarify / analyze 修复阶段 |
| `templates/constitution-template.md` | feature-delivery | modify | 新增 `XXV. Gitignore Discipline (忽略纪律)` 原则块 |
| `.specify/templates/constitution-template.md` | feature-delivery | modify | 镜像（`sync-mirrors.py --write` 生成） |
| `.specify/constitution.md` | feature-delivery | modify | live 宪法：`XXVI.` 原则 + Sync Impact Report + 版本 1.23.0 |
| `templates/instructions-template.md` | feature-delivery | modify | 新增顶层 `## Gitignore Discipline (忽略纪律)` 节 |
| `.specify/templates/instructions-template.md` | feature-delivery | modify | 镜像（同上） |
| `.specify/instructions.md` | feature-delivery | modify | live instructions：`generate-instructions.sh` 注入新节 |
| `shared/guidelines/gitignore-discipline.md` | feature-delivery | create | 规则正文唯一 owner 页 |
| `.specify/shared/guidelines/gitignore-discipline.md` | feature-delivery | create | 镜像（`sync-mirrors.py --write` 生成） |
| `shared/workflow/artifact-commit-step.md` | feature-delivery | modify | `## The step` 暂存步前一行指针（纯加法） |
| `.specify/shared/workflow/artifact-commit-step.md` | feature-delivery | modify | 镜像（同上） |
| `scripts/python/gitignore-gate.py` | feature-delivery | create | 只读门控脚本 `check-ignore` / `classify` |
| `.specify/scripts/python/gitignore-gate.py` | feature-delivery | create | 镜像（同上；scripts pair strict） |
| `skills/internal/manage-constitution/SKILL.md` | feature-delivery | modify | MUST-include 清单新增第 18 条 |
| `.specify/skills/internal/manage-constitution/SKILL.md` | feature-delivery | modify | 镜像（同上） |
| `tests/contract/test_gitignore_discipline.py` | pinned-test | create | 新守卫（FR-013 最小集 + 例外/边界 + 结构断言） |
| `tests/contract/test_constitution_double_landing.py` | pinned-test | modify | 重钉 TEMPLATE 24→25 / LIVE 25→26 / COMMAND 17→18 / watchlist 11→12 |
| `tests/contract/test_fast_fail_discipline.py` | pinned-test | modify | 重钉版本 1.22.0→1.23.0、watchlist 11→12、原则行 25/24→26/25、节计数 42/43→43/44 |
| `tests/contract/test_pinning_distribution.py` | pinned-test | modify | 重钉节计数字面量 42/43→43/44（断言与 mutation 腿） |
| `tests/contract/test_script_interface_contract.py` | pinned-test | modify | 重钉 `test_c26` MUST-include 计数 14→18（基线陈旧计数按新事实重钉） |
| `.specify/features/125-gitignore-discipline.md` | lifecycle-target | modify | `Draft → Planned` + `## Planned Delivery` 指针 + plan 事实 |
| `.specify/features.md` | lifecycle-target | modify | 125 行状态 `Draft → Planned` 与 Last Updated |

- **Lifecycle target**: present — `.specify/features/<ID>.md` 详情文件与 `.specify/features.md` 索引行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。

### Mirror Obligations

**Baseline measured before the edit**（2026-12-14，`research.md` M-06）：`python3 scripts/python/sync-mirrors.py --check` → rc 0；`templates/ == .specify/templates/`（23 files）、`shared/ == .specify/shared/`（139 files）、`scripts/ == .specify/scripts/`（139 files）、`skills/internal/ == .specify/skills/internal/`（163 files）byte-identical；`skills/external/` 540、`agents/` 20；六条 projection 检查 ok。判据为**本 spec 触及的镜像对无 NEW drift**；绝不写预先断言的绝对通过。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `templates/constitution-template.md` | `.specify/templates/constitution-template.md`（pair `templates → .specify/templates`，排除 `commands`，lenient） | `python3 scripts/python/sync-mirrors.py --check` — 与编辑前基线比较无新增漂移；`cmp` 该对逐字节一致 |
| `templates/instructions-template.md` | `.specify/templates/instructions-template.md`（同上） | 同上 |
| `shared/guidelines/gitignore-discipline.md` | `.specify/shared/guidelines/gitignore-discipline.md`（pair `shared → .specify/shared`，lenient） | 同上 |
| `shared/workflow/artifact-commit-step.md` | `.specify/shared/workflow/artifact-commit-step.md`（同上） | 同上 |
| `scripts/python/gitignore-gate.py` | `.specify/scripts/python/gitignore-gate.py`（pair `scripts → .specify/scripts`，strict） | 同上；strict 不允许镜像侧存在多余文件 |
| `skills/internal/manage-constitution/SKILL.md` | `.specify/skills/internal/manage-constitution/SKILL.md`（pair `skills/internal → .specify/skills/internal`，lenient，排除 `site`） | 同上 |
| `.specify/constitution.md`、`.specify/instructions.md`、`tests/contract/*.py`、规格子树、registry 载体 | —（无镜像 / 无分发义务；live 与测试面不镜像；live instructions 由 `scripts/bash/generate-instructions.sh` 按节加法 reconcile） | 登记为 no-mirror surfaces；`feature-ref.md` § 镜像映射同表 |

## Fact Impact Sweep

**Record shape**: this section carries one instance of the fact-impact-sweep record as defined by
`templates/plan-template.md` § `## Fact Impact Sweep` (the record-shape owner); 本 spec 的契约与
`data-model.md` 不复写该形状，也不声明本节之外的字段细化。Do not define a second shape.

**Scope**: `tests/`（`--include=*.py`）——扫描面的判据是「既有钉住断言的宿主树」；本特性新增/修改的
token、计数与措辞若会改动既有断言，只可能通过 `tests/` 下的断言发生。所有命令以仓库根为相对基准、可复算。
**Reading**: hits — `affected: 4 test files / 6 fact entries`（`test_constitution_double_landing.py`、
`test_fast_fail_discipline.py`、`test_pinning_distribution.py`、`test_script_interface_contract.py`）；
其余命中全部 `coincidental`。

### F-1 — token: 新原则/章节标题 `Gitignore Discipline` / `忽略纪律`

- **pattern**: `'Gitignore Discipline|忽略纪律'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'Gitignore Discipline|忽略纪律' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-14）。

### F-2 — token: 新载体域名 `gitignore-gate` / `gitignore-discipline` / `gitignore_discipline`

- **pattern**: `'gitignore-gate|gitignore-discipline|gitignore_discipline'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'gitignore-gate|gitignore-discipline|gitignore_discipline' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-14）。

### F-3 — token: `git add -f` 字面量（[[STR-002]]）

- **pattern**: `'git add -f'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'git add -f' tests/ --include='*.py'`
- **hits**:
  - 零命中（zero-hit reading, 2026-12-14）。

### F-4 — token: 授权记录四字段与判决值 `recorded_at` / `authorization-file` / `ignored-authorized` / `unignored-undeclared`

- **pattern**: `'recorded_at|authorization-file|ignored-authorized|unignored-undeclared'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'recorded_at|authorization-file|ignored-authorized|unignored-undeclared' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_sdd_routing_engine.py:255` — reason: sdd-route 引擎的 `recorded_at` 参数（不同域：路由记录时间戳，非本线授权记录）。
  - coincidental `tests/contract/test_sdd_routing_engine.py:273` — reason: 同上。
  - coincidental `tests/contract/test_sdd_routing_engine.py:274` — reason: 同上。
  - coincidental `tests/contract/test_sdd_routing_engine.py:406` — reason: 同上（断言字段为 None）。
  - coincidental `tests/contract/test_sdd_routing_engine.py:408` — reason: 同上。
  - coincidental `tests/contract/test_sdd_routing_engine.py:421` — reason: 同上（夹具时间戳）。
  - coincidental `tests/contract/test_sdd_routing_engine.py:424` — reason: 同上。
  - coincidental `tests/contract/test_green_point_claim.py:744` — reason: 测试函数名含 `recorded_at` 子串，非字段字面量。
  - coincidental `tests/fixtures/docs-obligation/build_fixtures.py:99` — reason: docs-obligation 夹具的 `recorded_at` 形参，与授权记录无关。
  - coincidental `tests/fixtures/docs-obligation/build_fixtures.py:101` — reason: 同上（夹具 frontmatter 字段）。
  - coincidental `tests/fixtures/sdd_loop_efficiency/driver-stall-fixture.py:407` — reason: 驱动器停滞夹具的时间戳字段，与授权记录无关。
  - coincidental `tests/fixtures/sdd_loop_efficiency/driver-stall-fixture.py:425` — reason: 同上。
  - coincidental `tests/fixtures/nested_sdd.py:357` — reason: 嵌套 SDD 夹具文本中的时间戳样例，与授权记录无关。
  - 其余三个新字面量 `authorization-file` / `ignored-authorized` / `unignored-undeclared` 零命中（同一命令）。

### F-5 — token: `check-ignore`（[[STR-001]] 原语）

- **pattern**: `'check-ignore'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'check-ignore' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_script_interface_contract.py:745` — reason: docstring 描述既有的 `git ls-files` 减 `git check-ignore` 候选集派生，不改该测试。
  - coincidental `tests/contract/test_summary_writeset.py:93` — reason: 既有 summary writeset 场景用 `git check-ignore` 做工具探针，与本线新增文件无关。
  - coincidental `tests/contract/test_summary_writeset.py:108` — reason: 同上。
  - coincidental `tests/contract/test_root_gitignore_anchoring.py:9` — reason: 既有根 `.gitignore` 锚定守卫的 oracle 说明；根 `.gitignore` 本线不改。
  - coincidental `tests/contract/test_root_gitignore_anchoring.py:44` — reason: 同上（参数列表 `"check-ignore", "-v", "--no-index"`）。
  - coincidental `tests/contract/test_root_gitignore_anchoring.py:48` — reason: 同上（失败消息文本）。
  - coincidental `tests/contract/test_temp_directory_discipline.py:89` — reason: 既有临时目录 owner 文档的必需 token 断言；该文档本线不改。
  - coincidental `tests/contract/test_tools_domain.py:11` — reason: 既有 tools 域守卫 docstring，用 `git check-ignore` 验证既有 `.specify/.gitignore` 规则；规则不变。
  - coincidental `tests/contract/test_tools_domain.py:54` — reason: 同上（`check-ignore -v` 调用）。
  - coincidental `tests/contract/test_tools_domain.py:62` — reason: 同上（`check-ignore -q` 调用）。
  - coincidental `tests/contract/test_non_disposable_seam.py:432` — reason: 既有 non-disposable seam 探针查询 `.specify/.tmp/`，规则不变。
  - coincidental `tests/contract/test_directory_governance.py:194` — reason: 既有目录治理守卫对 loop driver 文档的 token 断言；该文档本线不改。
  - coincidental `tests/contract/test_goal_migration.py:128` — reason: 既有 goal migration 守卫的 docstring，读取 git 自身忽略判定，与本线无关。
  - coincidental `tests/contract/test_goal_migration.py:137` — reason: 同上（`check-ignore -q --no-index` 调用）。
  - coincidental `tests/integration/test_trigger_telemetry.py:410` — reason: 既有 trigger telemetry 集成测试查询 `.specify/trigger/index.json`，规则不变。
  - coincidental `tests/integration/test_specify_gitignore_install.py:101` — reason: 既有 init 安装测试对 `.specify/.tmp/probe` 的忽略查询；模板与安装副本本线不改。

### F-6 — count: double-landing 三计数与 watchlist

- **pattern**: `'TEMPLATE_COUNT|LIVE_COUNT|COMMAND_COUNT|DOUBLE_LANDING_WATCHLIST'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'TEMPLATE_COUNT|LIVE_COUNT|COMMAND_COUNT|DOUBLE_LANDING_WATCHLIST' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_constitution_double_landing.py:51` — current: `DOUBLE_LANDING_WATCHLIST = (` 11 entries — expected re-pin: append `"Gitignore Discipline (忽略纪律)"` as the 12th entry.
  - affected `tests/contract/test_constitution_double_landing.py:77` — current: `TEMPLATE_COUNT = 24` — expected re-pin: `TEMPLATE_COUNT = 25`.
  - affected `tests/contract/test_constitution_double_landing.py:86` — current: `LIVE_COUNT = 25` — expected re-pin: `LIVE_COUNT = 26`.
  - affected `tests/contract/test_constitution_double_landing.py:94` — current: `COMMAND_COUNT = 17` — expected re-pin: `COMMAND_COUNT = 18`.
  - coincidental `tests/contract/test_constitution_double_landing.py:258` — reason: reads `TEMPLATE_COUNT` constant dynamically; no literal to change.
  - coincidental `tests/contract/test_constitution_double_landing.py:259` — reason: error message string uses the constant.
  - coincidental `tests/contract/test_constitution_double_landing.py:308` — reason: reads `COMMAND_COUNT` constant dynamically.
  - coincidental `tests/contract/test_constitution_double_landing.py:309` — reason: error message string uses the constant.
  - coincidental `tests/contract/test_constitution_double_landing.py:352` — reason: iterates watchlist dynamically; new title lands on both sides.
  - coincidental `tests/contract/test_constitution_double_landing.py:406` — reason: filters watchlist dynamically; new title not in substring-confusable set.
  - coincidental `tests/contract/test_constitution_double_landing.py:422` — reason: mutation probe uses first watchlist entry; unchanged.
  - coincidental `tests/contract/test_constitution_double_landing.py:467` — reason: reads `LIVE_COUNT` constant dynamically.
  - coincidental `tests/contract/test_constitution_double_landing.py:468` — reason: error message string uses the constant.
  - coincidental `tests/contract/test_constitution_double_landing.py:502` — reason: reads newest watchlist entry dynamically; Sync Impact Report names `Gitignore Discipline`.
  - coincidental `tests/contract/test_self_explanatory_constitution.py:366` — reason: reads watchlist dynamically from carrier; new title lands in template (template watchlist membership check passes).
  - coincidental `tests/contract/test_fast_fail_discipline.py:1080` — reason: docstring prose mentioning watchlist; no assertion.
  - coincidental `tests/contract/test_fast_fail_discipline.py:1143` — reason: reads newest watchlist entry dynamically; Sync Impact Report names it.
  - coincidental `tests/contract/test_fast_fail_discipline.py:1265` — reason: tuple label comparing derived template_n to constant; constant updated in double-landing guard.
  - coincidental `tests/contract/test_fast_fail_discipline.py:1266` — reason: same for `LIVE_COUNT`.
  - coincidental `tests/contract/test_fast_fail_discipline.py:1267` — reason: same for `COMMAND_COUNT`.
  - coincidental `tests/contract/test_fast_fail_discipline.py:1299` — reason: regex parsing the watchlist literal; structure unchanged.
  - coincidental `tests/contract/test_fast_fail_discipline.py:1300` — reason: parse assert message; unchanged.

### F-6b — count: fast-fail watchlist 长度钉值

- **pattern**: `'len\(entries\) == 11'`
- **scope**: `tests/contract/test_fast_fail_discipline.py`
- **command**: `grep -n 'len(entries) == 11' tests/contract/test_fast_fail_discipline.py`
- **hits**:
  - affected `tests/contract/test_fast_fail_discipline.py:1307` — current: `assert len(entries) == 11, ...` — expected re-pin: `assert len(entries) == 12, ...`（注释同步 Feature 125）。

### F-7 — count: live 宪法原则行枚举 25 / before 24

- **pattern**: `'len\(rows\) == 25|len\(before\) == 24'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'len\(rows\) == 25|len\(before\) == 24' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_fast_fail_discipline.py:1357` — current: `assert len(rows) == 25, ...` — expected re-pin: `assert len(rows) == 26, ...`.
  - affected `tests/contract/test_fast_fail_discipline.py:1367` — current: `assert len(before) == 24, ...` — expected re-pin: `assert len(before) == 25, ...`.

### F-8 — count: instructions 顶层节计数 TPL_EXPECTED / LIVE_EXPECTED

- **pattern**: `'TPL_EXPECTED|LIVE_EXPECTED'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'TPL_EXPECTED|LIVE_EXPECTED' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_fast_fail_discipline.py:785` — current: `TPL_EXPECTED = 42` — expected re-pin: `TPL_EXPECTED = 43`.
  - affected `tests/contract/test_fast_fail_discipline.py:786` — current: `LIVE_EXPECTED = 43` — expected re-pin: `LIVE_EXPECTED = 44`.
  - coincidental `tests/contract/test_fast_fail_discipline.py:753` — reason: docstring prose naming the pins.
  - coincidental `tests/contract/test_fast_fail_discipline.py:754` — reason: docstring prose naming the pins.
  - coincidental `tests/contract/test_fast_fail_discipline.py:789` — reason: assertion compares measured counts to constants; constants updated at 785/786.
  - coincidental `tests/contract/test_fast_fail_discipline.py:790` — reason: error message uses constant.
  - coincidental `tests/contract/test_fast_fail_discipline.py:791` — reason: error message uses constant.
  - coincidental `tests/contract/test_fast_fail_discipline.py:794` — reason: assertion compares measured counts to constant.
  - coincidental `tests/contract/test_fast_fail_discipline.py:795` — reason: error message uses constant.
  - coincidental `tests/contract/test_fast_fail_discipline.py:796` — reason: error message uses constant.
  - coincidental `tests/contract/test_fast_fail_discipline.py:802` — reason: offset assertion uses constants.
  - coincidental `tests/contract/test_fast_fail_discipline.py:803` — reason: error message uses constants.
  - affected `tests/contract/test_pinning_distribution.py:194` — current: `assert tpl.group(1) == "42", ... expected 42` — expected re-pin: `"43"` / `expected 43`.
  - affected `tests/contract/test_pinning_distribution.py:195` — current: `assert live.group(1) == "43", ... expected 43` — expected re-pin: `"44"` / `expected 44`.
  - coincidental `tests/contract/test_pinning_distribution.py:191` — reason: regex capture of variable name; unchanged.
  - coincidental `tests/contract/test_pinning_distribution.py:192` — reason: same regex capture; unchanged.
  - affected `tests/contract/test_pinning_distribution.py:534` — current: `reverted = source.replace("TPL_EXPECTED = 42", "TPL_EXPECTED = 41").replace(` — expected re-pin: `reverted = source.replace("TPL_EXPECTED = 43", "TPL_EXPECTED = 42").replace(`.
  - affected `tests/contract/test_pinning_distribution.py:535` — current: `"LIVE_EXPECTED = 43", "LIVE_EXPECTED = 42")` — expected re-pin: `"LIVE_EXPECTED = 44", "LIVE_EXPECTED = 43")`.

### F-9 — count: live 宪法版本钉值 1.22.0

- **pattern**: `'1\.22\.0'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn '1\.22\.0' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_fast_fail_discipline.py:1117` — current: `assert m.group(1) == "1.22.0", ... expected 1.22.0` — expected re-pin: `"1.23.0"` / `expected 1.23.0`.

### F-10 — count: manage-constitution MUST-include 清单计数

- **pattern**: `'len\(names\) == 14'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'len\(names\) == 14' tests/ --include='*.py'`
- **hits**:
  - affected `tests/contract/test_script_interface_contract.py:367` — current: `assert len(names) == 14, ...`（HEAD 实测清单已 17 条，基线陈旧）— expected re-pin: `assert len(names) == 18, ...`（17→18 同趟更新；断言不弱化）。

### F-11 — wording: 既有 instructions 节标题 `Temporary Directory Discipline`

- **pattern**: `'Temporary Directory Discipline'`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'Temporary Directory Discipline' tests/ --include='*.py'`
- **hits**:
  - coincidental `tests/contract/test_temp_directory_discipline.py:36` — reason: existing section heading constant; section bytes unchanged, new section inserted after it.
  - coincidental `tests/contract/test_expression_compatibility.py:1019` — reason: allowed post-baseline change needle for existing section; needle preserved.
  - coincidental `tests/contract/test_directory_governance.py:40` — reason: existing section heading constant; section bytes unchanged.

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this plan carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | `templates/constitution-template.md` 与 `.specify/constitution.md` 可在既有原则表尾追加新原则并保持双落地；`skills/internal/manage-constitution/SKILL.md` MUST-include 清单与既有守卫钉值同趟可更新 | M-01/M-02（research-measurements.txt）：live 25 / template 24；TEMPLATE 24 / LIVE 25 / COMMAND 17 / watchlist 11；fast-fail 1.22.0 / 42,43 / 25,24 / 11；pinning-distribution 42,43 | verified | — |
| EP-002 | Git CLI 的 `git check-ignore` 在本仓与 fixture 仓库中可作为唯一忽略查询原语（已忽略 / 未忽略 verdict 可复算） | M-05：git 2.43.5；`git check-ignore --stdin -z` 混合 rc=0、全忽略 rc=0、无忽略 rc=1、已跟踪默认 rc=1/空、`--no-index` rc=0/路径；CJK/空格路径 NUL 安全 | verified | — |
| EP-003 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集 `tests/contract/` 新增守卫，且既有失败名可冻结为名字级基线 | M-06：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_temp_directory_discipline.py` → 11 tests collected, rc 0；`--help` 列出 `--names-out`（名称级失败清单） | verified | — |
| EP-004 | 分发脚本（`sync-mirrors.py` / `generate-instructions.sh` / `specify init` 复制路径）覆盖本线触达的源（templates / shared / scripts / skills / instructions） | M-06：`sync-mirrors.py --check` rc 0（六对全一致）；MIRROR_PAIRS 六对；init `copy_local_templates` 复制 templates 根文件 / `gitignore-specify-template` / `shared/`；generator 按节加法 reconcile L317–331 | verified | — |
| EP-005 | 既有相关守卫（temp-directory / directory-governance / root-gitignore / specify-gitignore-template / specify-gitignore-install）在位，且其既有断言针对本特性保留的既有 owner 页/规则/模板（不禁止本线加法扩展；受钉值更新影响的文件已由 Fact Impact Sweep 枚举） | M-07：五模块 `grep -c '^def test_'` → 11 / 18 / 4 / 4 / 3 = 40；逐文件读取断言面：temp 守卫断言 owner token / `.tmp/` 覆盖 / 指针节，directory 守卫断言 title/section 与 loop-driver token，root-gitignore 断言根 pattern 锚定，template 守卫断言 pattern 集与 copy 逐字节一致，install 守卫断言 fresh init 的 `.specify/.gitignore` 规则 | verified | — |
| EP-006 | 非 git 上下文（无 `.git` 的 fixture 目录）下 `git check-ignore` 不可用且可被测试稳定观察 | M-05：无 `.git` 目录运行 `git check-ignore --stdin -z` → rc=128，stderr `fatal: not a git repository ...` | verified | — |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else. The dependency set these rows are extracted from MUST be declared in this section.

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `046`: `.specify/features/046-confirmation-gate-governance.md`（无 spec 目录 / 无 `verification.md`）
- `083`: `.specify/features/083-mechanism-policy-separation.md`, `.specify/specs/083-mechanism-policy-separation/verification.md`
- `091`: `.specify/features/091-auto-git-closeout.md`, `.specify/specs/091-auto-git-closeout/verification.md`
- `111`: `.specify/features/111-general-best-practices.md`, `.specify/specs/111-general-best-practices/verification.md`
- `124`: `.specify/features/124-docs-pattern-discipline.md`, `.specify/specs/124-docs-pattern-discipline/verification.md`

三源抽取读数（M-09，实测）：五份详情均无 `## Deferred` 节；verification 的 `blocked|deferred|partial` 状态行
仅 `083:SC-005_status`（L146）与 `124:SC-008_status`（L311）2 行；`deferred_tasks=` 在 `083`/`091`/`111`
均为空（0 行）；`046` 无 verification。合计 2 行待处置，全部 `not-applicable`。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `083:SC-005_status` | not-applicable | — | this-slice | 083 自身支持路径验收状态（partial），本线不消费其测量；边界是语义的（元技能治理 vs 忽略纪律） |
| 2 | `124:SC-008_status` | not-applicable | — | this-slice | 124 自身文档模式/索引验收状态（partial），本线不改文档空间；不构成本特性前提 |
| 3 | — | not-applicable | — | — | 零行读数：`046` 无 verification、详情无 `## Deferred`；`091`/`111` verification 无 blocked/deferred/partial 状态行且 `deferred_tasks=` 为空；五份详情均无 `## Deferred`。本行处置抽取为空的读数，不连接任何源行 |

## Complexity Tracking

N/A — Constitution Check 25 行全部 Pass，无 Fail / Partial 行需要理由（原 IV 行 `⚠ Partial (justified)` 已被同作者审计纠正：本特性交付行为门控脚本与行为/结构守卫，不属模板类豁免；同批撤回对兄弟计划的陈旧引用）。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-14):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | `data-model.md` | 11 entities（E-1…E-11）+ 10 invariants（I-01…I-10）+ 12 validation rules（V-01…V-12） |
| Contracts | `contracts/` | 5 files, 24 clauses（C-01…C-24）：`input-and-verbatim`（C-01）、`governance-landing`（C-02…C-07）、`gate-interface`（C-08…C-13）、`owner-page-rules`（C-14…C-19）、`guard-and-wiring`（C-20…C-24） |
| Quickstart | `quickstart.md` | 4 scenarios（S-1 流程推演无命令；S-2 守卫运行 per-example disclaimed with premises；S-3 镜像基线核对 executed 实测；S-4 分发面 per-example disclaimed with premises） |
| Feature reference | `feature-ref.md` | 6 shared delivery roots + mirror mapping 6 source rows + FR→clause 23 rows + SC→evidence 10 rows + cross-feature boundaries 5 rows + registry/lifecycle |
| Research | `research.md` | Q1–Q8 + M-01…M-11 + C-D1…C-D6 |
| Evidence (evidence-sink class，证据落点类) | `test-evidence/`（证据落点类 = C-23 路径族谓词：`test-evidence/`、`notes/` 下全部文件 + spec 根 `coverage-baseline.txt`） | research-measurements.txt / plan-gates.txt / plan-audit.md / plan.jsonl |

契约形态读数（2026-12-14，`clause_extract.py` 按条款解析器语义逐文件复算）：五份契约的条款定义行
（`- **C-NN** ...`）均可提取且形态 `md-bold-closed`，clause id 连续 C-01…C-24；`pre-analyze-check --stage plan`
的 clause 提取读数见 `test-evidence/plan-gates.txt`（以该门实际输出为准，本节不预写计数）。
