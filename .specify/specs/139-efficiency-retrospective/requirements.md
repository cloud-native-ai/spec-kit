# Requirements Specification: Efficiency Retrospective（效率回顾）

**Requirement Branch**: `139-efficiency-retrospective`
**Created**: 2026-12-24
**Status**: Draft
<!-- `**Status**` 是初始/作者标注（authoring annotation；历史遗留值如 `Draft`/`Planned` 原样保留），
     不是生命周期状态，也不参与任何生命周期转换。Feature 生命周期状态的唯一权威是
     `.specify/features.md` 注册表的 `Status` 列（状态机 owner：`shared/workflow/feature-integration.md`
     § Status State Machine）；本文件不随阶段更新该字段。 -->
**Flow Class**: execution
**Flow Type**: -
**Readers**: spec-kit 维护者与框架代理（需要核定过往效率提升手段是否真实生效、据证据做维修或流程再审视裁决的执行者）、以及需要追踪 Feature 139 回顾范围、判定取值域、分流规则与阶段证据的下游项目读者；读者基准沿用 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者
**Reading scenario**: 当需要判定「哪些过往 spec 属于效率回顾范围、每个效率手段的声称/落地/实际运行证据与判定是什么、是否存在纸面效果与真实效果不匹配、失效时先维修还是再审视整个 SDD 开发流程、回顾如何并发执行」时打开本规格，据 FR-001…FR-022 与 SC-001…SC-011 决定 clarify / plan 是否放行
**Input**: User description: "SDD自身的效率问题不是简单的改造就能解决的，这个效率问题动摇了spec-kit框架本身的价值根基，如果不能解决效率问题sdd开发方法将变得不可行而失去价值。需要使用并发的方法回顾过去所有的和效率相关的spec，从根源上去看过往所有的提升效率的手段是否生效，是否存在实际效果和真实效果不匹配的问题。如果是过去的效率提升失效那么可以先进行特性维修，否则我们就需要从根源上去重新审视整个SDD开发流程的合理性和可行性。"

## Related Feature *(mandatory)*

**Feature ID**: 139
**Feature Name**: Efficiency Retrospective（效率回顾）

**Binding basis（requirements 阶段按派发 brief 固定身份 139 / slug `efficiency-retrospective` 登记；宪法 VII feature reuse-first 裁决）**：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md`（2026-12-24 实测 132 数据行、`**Total Features**: 132`、最大 ID 138，缺失号 54/66/67/104/121/133，139 尚未占用）与 `.specify/features/*.md`。注意 Feature ID 与 spec 编号是不同命名空间（例如 Feature 035 行名为 `Code Quality Tooling`、Feature 044 行为 `Agent Metadata Portability`，与 spec `035-token-efficiency` / `044-reduce-confirmation-flows` 编号同名而含义不同），绑定裁决只认 Feature 行名与职责，不按 spec 编号推断。

| 候选 Feature | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `075` SDD Loop Efficiency（演化切片） | Implemented | sdd-loop-driver 吞吐优化（快车道、两槽位测试预算、plan 小修约束等） | 本回顾的**被回顾对象之一**（spec `075-sdd-loop-efficiency`），其效能须被独立核实；Feature 行只读 | 不改绑、不回退 |
| `136` SDD Loop Efficiency（SDD 循环效率） | Ready for Review | 驱动/子代理工具批处理、上下文预算、write-package 并行、定向守卫测试调用 | 被回顾对象之一（spec `136-sdd-loop-efficiency`）且提供并发/批处理纪律；只读 | 不改绑、不回退 |
| `086` Efficient Test Execution (Concurrent by Default) | Ready for Review | 宪法 XX 与测试执行效率纪律（并发默认、隔离前置） | 被回顾对象之一（spec `086-efficient-test-execution`）；只读 | 不改绑、不回退 |
| `093` Concurrency by Default（subagent 并发作为框架基本属性） | Blocked | 并发义务、并发类表、槽位与有效并发读数 | 被回顾对象之一（spec `093-concurrency-by-default`）且是并发方法纪律 owner 的指针来源；只读 | 不改绑、不回退（状态保持 Blocked） |
| `110` Context Management（上下文的声明、组合与只读审计） | Ready for Review | 上下文声明/组合/只读审计引擎 | 被回顾对象之一（spec `110-context-management`）；只读 | 不改绑、不回退 |
| `098` Suite Speed Optimizations（切片） | Ready for Review | 测试套件五项提速优化 | 被回顾对象之一（spec `098-suite-speed-optimizations`）；只读 | 不改绑、不回退 |
| `058` 无人值守 SDD 循环驱动机制 | Implemented | 循环驱动、状态脊交接、并行线、预算与停滞默认值 | 被回顾对象之一（spec `058-sdd-loop-driver`）及其派生切片（065/065a/066/067/068/119/133 等）；只读 | 不改绑、不回退 |
| `059` Agent+LLM 执行量化记录(Execution Quant Recording) | Implemented | exec-quant 记录与量化数据面 | 被回顾对象之一（spec `059-exec-quant-recording`）及测量类切片（061/068/069/069b/088）；只读 | 不改绑、不回退 |
| `064` Subagent 并发归属、CLI 能力档案与生命周期解耦 | Implemented | subagent 并发归属与能力档案 | 被回顾对象之一（spec `064-subagent-concurrency`）及 Team 并发类切片（070/085/094）；只读 | 不改绑、不回退 |

**绑定裁定与登记**：没有既有 Feature 承担「跨 26 个效率相关 spec 的实效回顾 + 纸面/真实效果失配判定 + 失效维修/流程再审视分流」这一职责；把 139 绑到任一被回顾的 Feature 上会让审计者审计自身并超载既有 Feature（许多被回顾 Feature 已是 Implemented / Ready for Review / Blocked，只读要求且不得非法回退）。宪法 VII reuse-first 的「既有 Feature 能容纳则绑定」测试因此不成立（理由：被回顾对象集合跨 Feature；无 Topical 归属；审计与修复/再审视职责本身不被任何既有 Feature 拥有），故按固定身份新建独立 Feature 139（`.specify/features.md` 139 行 `Status: Draft` + `.specify/features/139-efficiency-retrospective.md`；`Total Features` 与数据行同趟编辑），不修改 075/086/093/098/110/136 等既有行状态。clarify 阶段如按 reuse-first 门复扫需保持这一裁决（除非用户显式改判）。

## Overview

用户委托（逐字承载于 `**Input**`）把 SDD 自身的效率问题定为动摇 spec-kit 框架价值根基的问题，要求：使用并发的方法回顾过去**所有**和效率相关的 spec，从根源上核定过往所有提升效率的手段是否生效、是否存在「实际效果与真实效果不匹配」，并据结果分流——若过去效率提升失效则**先进行特性维修**，**否则**从根源上重新审视整个 SDD 开发流程的合理性和可行性。本规格把这一委托收敛为五条可判定主线：

1. **回顾范围穷尽化与判据封闭化**：对 `.specify/specs/` 全部既往 spec（001–138）与归档切片（`.specify/archive/specs/`）逐一筛选，给出封闭的纳入/排除判据、效率维度集合与逐条清单（基线 140 个候选目录 → 26 个纳入项），候选清单只是起点而非封闭清单（FR-002…FR-004）。
2. **逐手段的根源实效核实**：把每个纳入 spec 拆成原子「效率手段」，逐条记录「来源声称 → 落地现状 → 实际生效证据 → 判定」四段证据链；判定取封闭四值；证据缺位如实记 `not_evaluated` 并给缺口指针，不得编造数字或估计；并独立复核历史线索而非照抄（FR-005…FR-010）。
3. **纸面效果与真实效果的失配判定**：区分「宣称/纸面生效」「已接线/已落地」「真实运行中实际生效」三个面，对每条手段给出封闭失配类型与成对证据指针（声称指针 + 反证指针）（FR-009）。
4. **处置分流与交付结构**：把「失效 ⇒ 先特性维修，否则（或不可维修）⇒ 从根源重新审视整个 SDD 开发流程」写成封闭触发谓词与分支规则；把「回顾 → 判决 → 处置」三段的交付结构与门序固定下来，两条分支都产出可判定的交付物（FR-011…FR-015）。
5. **并发回顾方法与阶段边界**：回顾本体按效率维度/切片切分为并发复核单元，产出按稳定键可归并的逐条记录，遵守框架并发义务与归属/写入规则，记录并发读数；requirements 阶段本身只落规格与生命周期载体，不改实现代码、不回改历史 dated 记录（FR-016…FR-022）。

**委托保真台账（Commission Fidelity, 宪法 XXV）**：

- **范围量词**「过去**所有**的和效率相关的spec」→ 全量筛选 121 个既往活跃 spec 目录 + 19 个归档 spec 目录（共 140），以封闭判据（I-A/B/C 与 O-1…O-4）裁决，不以 brief 候选为界（FR-002…FR-004）。
- **范围量词**「过往**所有**的提升效率的手段」→ 逐 spec 拆解为原子手段记录，不得用 spec 级聚合代替；每个手段四段证据链齐全（FR-005、FR-006）。
- **质量约束**「从根源上」「是否生效」「是否存在实际效果和真实效果不匹配」→ 判定必须有真实运行证据或如实 `not_evaluated`；区分纸面/落地/实际三面；失配须成对证据指针（FR-006、FR-007、FR-009）。
- **情态与顺序**「如果需要／如果是……那么可以先进行特性维修，**否则**……重新审视」→ 封闭分流谓词：失效且可维修 → 特性维修；无失效或失效不可维修 → 流程再审视；两类失效并存 → 先维修再审视（FR-011…FR-014）。
- **范围量词/质量约束**「需要使用并发的方法回顾」→ 回顾本体按维度/切片划分并发单元、可归并且遵守并发义务与归属规则；串行回退必须具名原因码（FR-016）。
- **受众与受益**「动摇了 spec-kit 框架本身的价值根基」「不可行而失去价值」→ 再审视分支以「整个 SDD 开发流程的合理性与可行性」为对象，产出可行性判断与必要改造路线（FR-014）。
- **回译校验**：据本规格执行文本回译委托，六项要件（全部 spec、全部手段、并发、失配、先维修否则再审视、框架价值/可行性）均能在 FR/SC 中一一对应；无丢弃项（dropped = 0），「可以」按「可选但已给出唯一可判定顺序」承载为「先维修」分流规则而非弱化义务。

## 现状锚点（2026-12-24 本仓只读实测；dated record，仅作可行性输入，非运行时保证，也不作任何效率判定结论）

- **Base / branch / worktree**：`git rev-parse HEAD` = `feae9889b6979aa201ec8d11babca171a2beb425`；当前分支 `139-efficiency-retrospective`；requirements 阶段工作树起始唯一未跟踪项为 `.specify/specs/139-efficiency-retrospective/`（见 `test-evidence/dirty-file-baseline.txt`）；主仓 `/storage/project/cloud-native-ai/spec-kit` 为隔离项（只读引用其状态脊，不写入）。
- **生命周期注册表**：`.specify/features.md` 恰 132 数据行、`**Total Features**: 132`、最大 ID 138；缺失号 54/66/67/104/121/133；139 未占用（见 `test-evidence/candidate-binding.txt` 由本阶段生成）。
- **spec 语料**：`.specify/specs/` 下既往活跃 spec 目录 121 个（001–138 中实际存在者，含 `065a-state-awareness`，不含 `139` 自身）；`.specify/archive/specs/` 下归档 spec 目录 19 个（目录条目 22 个，扣除 `CONSOLIDATION-LEDGER.md`、`DEFERRAL-085-2026-12-15.md`、`MERGE-RECEIPT-2026-12-15.md` 三个非目录文件）；合计 140 个候选目录，全量决策表见 `test-evidence/scope-scan-2026-12-24.txt`。
- **范围初筛（本阶段 evidence，非最终判决）**：按本规格 § 回顾范围与分类体系 的封闭判据，140 个候选 → 纳入 26 个（活跃 24 + 归档 2）、排除 114 个（活跃 97 + 归档 17）；brief §3 的 35 个候选中有 21 个纳入、14 个按判据排除，另有 5 个由判据补充纳入（`061`、`069`、`085` 活跃 + `066`、`069b` 归档）。
- **历史线索（待独立复核的假设，非结论）**：主仓只读状态脊 `/storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md` 第 380 行（brief 的 `STATE_SPINE_PATH`）的历史记录含一句「效率专题结论（历史效率手段多未接线/默认未启/无测量，建议做效率维修/流程再审视）」。该句是历史运行记录，本规格仅把它登记为待复核假设，由 FR-010 独立核实，不照抄为结论。
- **既有机制静态存在性（pre-scan 事实，非生效判定）**：9 个具名 owner 文档/引擎在当前工作树存在（`shared/guidelines/token-efficiency.md`、`shared/definitions/subagent-definitions.md`、`shared/declarations/facts/concurrency-class.yaml`、`scripts/python/concurrency-check.py`、`.specify/skills/sdd-loop-driver/references/efficiency-model.md`、`.specify/skills/sdd-loop-driver/references/stage-prompts.md`、`scripts/python/context-audit.py`、`scripts/python/measure.py`、`scripts/python/exec-quant.py`）；静态引用计数为 `concurrency-check.py` 1 个框架文件（`skills/internal/run-agent/SKILL.md`）、`context-audit.py` 1 个（`templates/instructions-template.md`）、`measure.py` 入口 `templates/commands/measure.md`、`run-determination.py` 87 个命令/技能文件、`exec-quant.py` 89 个；当前 worktree 运行数据文件数：`.specify/exec-quant` 2444、`.specify/session` 982、`.specify/feedback` 1040、`.specify/retention` 328；`scripts/bash/run-tests.sh` 具备并行默认（`-n <effective> --dist load`）、fast tier（默认排除 `slow`）、`--full` 与 `--serial`；`efficiency-model.md` 含 7 节；`stage-prompts.md` 含 4 条批处理纪律；主仓 249 个状态脊中 10 个含 `fast-lane=opt-in`、30 个含 `requested24`（主仓只读计数，仅作输入）。以上均为 dated 静态读数，**不构成任何「生效/未生效」判定**；逐手段判定是 Feature 139 执行期交付物（FR-006、FR-007）。
- **本阶段门禁与产物**：`validate-requirements.py`（0 error / 0 warning）、`flow-class-check.py --action lookup`（`execution` / `-` / `source=declaration`，声明前读数为脚手架模板占位导致的 `declaration-malformed`，见 `test-evidence/flow-class-lookup-before.txt`）、`pre-analyze-check.py --stage requirements`、`decomposition-check.py --mode plan`、`overlap-check.py` 的输出均落 `test-evidence/`（见 § Success Criteria → Measurement Sources & Collection Methods 与 `test-evidence/` 文件）。
- **同一工作项既往尝试的产物披露**：本线 `spine_attempt=3`；上一次 requirements 尝试已产出 `test-evidence/scaffold.txt`、`dirty-file-baseline.txt`、`scope-scan-2026-12-24.txt`、`pre-scan-clue-2026-12-24.txt` 与未填充的模板 `requirements.md`；本次在其上继续（修正 scope-scan 表头笔误 `141`→`140` 并补齐规格正文），scaffold 不重跑。

## 既有约束（按指针引用）

- 宪法 `.specify/constitution.md`：Specification-Driven Development、Feature-Centric、Test-First & Contract-Driven、One Source of Truth、Closed-Set Claims、Commission Fidelity（XXV）、Fast Fail（XVI）、Root-Cause Problem Solving、Framework Scope Discipline（IX）、Efficient Test Execution（XX）、Gitignore Discipline（XXVI）、Bilingual Expression、Grounded Naming、Self-Explanatory Structure、Re-Anchoring（XXII）。
- 类别与验收：`.specify/shared/definitions/flow-class-definitions.md`、`.specify/shared/workflow/acceptance-hardening.md`（§ Closure Verdict、§ Success Criteria Acceptance Coverage、§ Feature Status）、`.specify/shared/declarations/facts/success-criterion-path-values.yaml`。
- 写作与判定纪律：`.specify/shared/guidelines/requirements-guidelines.md`、`one-source-of-truth.md`、`bilingual-expression.md`、`closed-set-claims.md`、`token-efficiency.md`、`fast-fail.md`、`gitignore-discipline.md`、`test-execution-efficiency.md`、`user-facing-comprehension.md`。
- 生命周期与收口：`.specify/shared/workflow/feature-integration.md`（§ Feature Binding Rules、§ Status State Machine）、`glossary.md`、`artifact-commit-step.md`、`feedback-step.md`、`symlink-model.md`。
- 并发与归属：`.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation、`.specify/shared/declarations/facts/concurrency-class.yaml`、`serial-reason.yaml`、`effective-concurrency.yaml`、`.specify/shared/declarations/facts/concurrency-slot-and-reserve.yaml`；spec `093-concurrency-by-default` 的声明事实；`055-conflict-free-stores` 的并发写入布局；`sdd-loop-driver` 的并发义务。
- 相邻 owner 指针（只引用不复述）：`.specify/shared/workflow/objective-analysis-gate.md`（同作者检测委派与门规则）、`.specify/shared/definitions/non-disposable-definitions.md`（历史记录处置边界）、`docs/reference/history/`（历史教训只读）。

## 回顾范围与分类体系（FR-002…FR-004 的取值 owner；闭集声明按 closed-set-claims 判定）

本节是本特性「回顾范围、判据、维度、判定、失配、可维修性、分流」各封闭取值域的唯一 owner。下游 plan/tasks/implement 与检查器 MUST 以路径引用本节，不得另立第二份分类数据文件。

### 纳入 / 排除判据（闭合决策，按顺序取首个命中）

| 判据码 | 名称 | 判定条件（满足即命中） |
|--------|------|------------------------|
| `I-A` | 效率目标（efficiency goal declared） | 标题 / Input / Overview / FR / SC 明确提出降低时间成本（墙钟/时长/延迟/往返/速度）、令牌或上下文消耗、工具调用或派发次数、人工确认或门控成本、测试执行成本，或提高并发/吞吐 |
| `I-B` | 效率机制（efficiency mechanism） | 定义以「降低上述成本或提高吞吐」为明示理由的可判定机制（即使未使用「效率」一词，例如批处理读取、默认并发、可逆确认去除、状态/恢复快照、冲突无关存储） |
| `I-C` | 效率测量（efficiency measurement） | 定义或扩展上述效率量的记录、测量、投影、基线对比（exec-quant、耗时/令牌、efficiency projection / measure、三基线） |
| `O-1` | 仅继承约束 | 仅继承/引用他处效率纪律（token-efficiency、并发义务、测试效率）而无自身杠杆或测量 |
| `O-2` | 主目标非效率 | 主目标是正确性、安全性、结构、治理、文档、能力或角色/协议定义；效率词仅作理由或附带非目标保护 |
| `O-3` | 同形异义词 | 仅命中「reuse=代码复用、cache=数据缓存、parallel=数据/分支结构」等与工作流成本无关的词 |
| `O-4` | 无成本度量的精度/可用性/稳定性 | 以精准/可用/可靠/可见为目标但无 I-A/B/C 成本度量（如文件定位精度、可见性、稳定性） |

判定规则：先按 `I-A` → `I-B` → `I-C` 检查，任一命中即 `IN` 并记录命中码（可记录多个，首个为主码）；否则按 `O-1` → `O-2` → `O-3` → `O-4` 取**首个适用**排除码记 `OUT`。判据缺陷（无法确定唯一主目标或命中）不得就地逐案裁定，须按 fast-fail 记为待裁定异常。

### 效率维度（封闭集合，D1–D8）

| 维度码 | 名称 | 含义 |
|--------|------|------|
| `D1` | 令牌与上下文（token-context） | 上下文组成/索引/摘要优先/程序优先/消耗观察 |
| `D2` | 循环与往返（loop-roundtrip） | 阶段往返、工具调用批处理、快车道、驱动门批、进度解耦 |
| `D3` | 并发与吞吐（concurrency-throughput） | subagent 并发、Team/Goal 并行、槽位与有效并发 |
| `D4` | 测试执行成本（test-execution） | xdist/并行默认、slow 分档、会话缓存、定向调用、测试预算 |
| `D5` | 确认门控成本（confirmation-gate） | 可逆动作自动执行与破坏性动作前置确认的边界 |
| `D6` | 中断与恢复浪费（recovery-waste） | 中断感知、状态快照、状态恢复、续跑 |
| `D7` | 测量与投影（measurement） | 执行量化记录、反馈回传、基线、efficiency projection、只读 measure |
| `D8` | 工作区与合并冲突（workspace-conflict） | 并发写入布局、冲突无关存储、减少合并冲突成本 |

### 纳入清单（基线 26 项 = 活跃 24 + 归档 2；2026-12-24 快照，dated record）

| # | spec（目录名） | 位置 | 维度 | 主判据 | 纳入理由摘要 |
|---|----------------|------|------|--------|--------------|
| 1 | `035-token-efficiency` | active | D1 | I-A | Token 效率纪律：程序优先、摘要优先、消耗观察 |
| 2 | `044-reduce-confirmation-flows` | active | D5 | I-A | 确认门控精简，可逆动作自动执行 |
| 3 | `055-conflict-free-stores` | active | D8 | I-B | 冲突无关 feedback/memory 存储布局，按条文件降低合并冲突成本 |
| 4 | `058-sdd-loop-driver` | active | D2,D3,D6 | I-B | 无人值守循环驱动：多线并行、状态脊零上下文交接、预算/停滞默认值 |
| 5 | `059-exec-quant-recording` | active | D7 | I-C | agent+LLM 执行量化记录（时间/令牌/错误） |
| 6 | `061-subagent-cli-config` | active | D7 | I-C | 按派发量化字段（含 elapsed_ms、tokens、exit_code） |
| 7 | `064-subagent-concurrency` | active | D3 | I-B | subagent 并发归属、CLI 能力档案、生命周期解耦 |
| 8 | `065-loop-interruption-recovery` | active | D6 | I-B | 循环中断感知与确定性恢复 |
| 9 | `065a-state-awareness` | active | D6 | I-B | Feature 065 的状态感知快照引擎切片 |
| 10 | `066-loop-state-awareness-a` | archive | D6 | I-B | 归档切片：状态感知（Feature 065 切片 066），只读 |
| 11 | `067-loop-efficiency-hardening` | active | D2,D3,D4,D7 | I-A | 循环效率加固：分段派发、part brief、测试经济学、按派发测量、往返收敛 |
| 12 | `068-exec-quant-feedback-channel` | active | D7 | I-C | exec-quant 反馈通道：采集、打包、汇总 |
| 13 | `069-execution-expression-sdd` | active | D7 | I-C | 三测量基线（门禁调用、人工确认、requirements→analyze 墙钟） |
| 14 | `069b-isomorphism-migration-metrics` | archive | D7 | I-C | 归档切片：同构映射、迁移与测量工具（经既有通道的三基线），只读 |
| 15 | `070-subagent-task-teams` | active | D3,D4 | I-A | 任务分解与团队协同，面向实测更快的 subagent SDD 运行（墙钟目标） |
| 16 | `075-sdd-loop-efficiency` | active | D2,D4 | I-A | 驱动吞吐：快车道、两槽位全量测试预算、plan 小修约束、进度解耦 |
| 17 | `085-sdd-temporary-goal-team` | active | D3 | I-B | spec 作用域临时 Goal/Team 与多 agent 并发；默认 requested 24、按阶段有效并发 |
| 18 | `086-efficient-test-execution` | active | D4 | I-A | 测试高效执行：默认并发；宪法 XX |
| 19 | `088-speckit-visualization` | active | D7 | I-C | 可视化中的 efficiency projection 与 `/speckit.measure` 只读分析引擎（其规格的 efficiency projection 相关 SC/RS 条款） |
| 20 | `093-concurrency-by-default` | active | D3 | I-A | subagent 并发作为框架基本属性 |
| 21 | `094-goal-team-parallel` | active | D3 | I-B | goal/team 与 spec 两条并行执行线（并行模型） |
| 22 | `098-suite-speed-optimizations` | active | D4 | I-A | 测试套件五项提速：xdist 默认、slow 分档、会话缓存、去固定 sleep、进程内直调 |
| 23 | `110-context-management` | active | D1 | I-A | 上下文声明/组合/只读审计；有界索引与 token-efficiency 帽值 |
| 24 | `119-driver-gate-batch` | active | D2,D7 | I-B | 驱动门批：验证器派发墙钟与无进展判死；budget slot 序列 |
| 25 | `133-loop-state-recovery` | active | D6 | I-B | 循环状态恢复：补齐 Feature 065 的 065b/065c 剩余切片 |
| 26 | `136-sdd-loop-efficiency` | active | D1,D2,D4 | I-A | 工具批处理与阅读最小化、驱动上下文预算/交接、write-package 并行、定向守卫测试调用 |

**判据补充纳入的 5 项（不在 brief §3 候选清单内，由封闭判据得出）**：`061-subagent-cli-config`（D7/I-C）、`069-execution-expression-sdd`（D7/I-C）、`085-sdd-temporary-goal-team`（D3/I-B）以及归档 `066-loop-state-awareness-a`（D6/I-B）、`069b-isomorphism-migration-metrics`（D7/I-C）。brief §3 只是起点而非封闭清单。

**brief §3 候选中按判据排除的 14 项**：`060-decompose-subagent-dispatch`（O-2，派发机制拆分/复用，无成本或吞吐杠杆声明）、`102-line-registry-registration`（O-2，长任务可见性，非成本度量）、`105-runtime-store-layout`（O-2，存储位置命名，无效率声明）、`106-background-silent-failure`（O-2，后台派发结算正确性，仅保留测试预算不变）、`114-driver-stability-hardening`（O-2，稳定性硬化，其规格 FR 明确保持阶段/预算不变）、`117-plan-fact-impact`（O-2，事实影响清扫，未把再发现成本声明为成本）、`122-super-sub-channel`（O-2，super/sub 通道健壮性与语义，仅继承测试效率纪律）、`127-deterministic-checklist-gate`（O-2，确定性清单校验门，正确性）、`129-docs-evidence-gate`（O-2，文档证据门修正）、`131-pre-action-structure-review`（O-2，行动前结构审视定义与一次性评估整合为过程结构）、`132-pinning-audit`（O-2，静态 pin 审计，预算仅十项检查之一而非效率度量）、`134-skill-delegation`（O-2，技能委派语义，槽位不扩张仅约束）、`135-path-time-positioning`（O-2/ O-4，文件路径+git 版本定位精度，无成本/吞吐声明）、`137-file-spacetime-coordinate`（O-2/ O-4，135 的可用性/精度演进，无效率声明）。

**穷尽性核对（2026-12-24 基线）**：候选 140 = 活跃 121 + 归档 19；纳入 26（活跃 24 + 归档 2）+ 排除 114（活跃 97 + 归档 17）= 140；brief 候选 35 = 纳入 21 + 排除 14；补充纳入 5；无未分类目录。全量 140 行决策表（每目录含判决与判据码）见 `test-evidence/scope-scan-2026-12-24.txt`。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 穷尽盘点与封闭判据界定回顾范围 (Priority: P1)

作为 spec-kit 维护者，当我要求回顾「过去所有和效率相关的 spec」时，我拿到的是一份经过封闭判据筛选的完整清单：每个候选 spec 都有一行判决、判据码与纳入理由，没有 spec 被静默遗漏，也没有非效率 spec 被凭印象拖入。

**Why this priority**: 范围错误会让后续全部实效判定与分流结论失真；brief 的候选清单只是起点而非封闭清单，范围穷尽与判据可判定是整条回顾链的第一道根基。

**Independent Test**: 对 `.specify/specs/` 既往活跃目录与归档目录重跑筛选规则，断言每个目录恰有一行判决且判决可由判据码复算，纳入清单与判据一致。

**Acceptance Scenarios**:

1. **Given** 2026-12-24 基线含 140 个候选 spec 目录（活跃 121 + 归档 19），**When** 范围筛选执行，**Then** 全量决策表为每个目录给出恰一行判决（IN/OUT）、判据码与维度（IN 项），未分类目录数为 0 (SC-001)
2. **Given** brief §3 候选 35 项与判据补充纳入 5 项，**When** 对照纳入清单，**Then** 纳入 26 项逐条列明维度/主判据/理由，brief 候选中 14 项按首个适用排除码记录排除理由，且补充纳入项可追溯到 I-A/B/C 判据 (SC-001)
3. **Given** 基线之后新增或被复核的 spec 目录，**When** 范围被重新评估，**Then** 纳入/排除变化只由记录的判据码与证据决定，不得无判据增删，基线快照与变更记录并存 (SC-001)

---

### User Story 2 - 逐手段实效核实、失配判定与证据纪律 (Priority: P1)

作为需要据证据裁决的维护者，我能看到每个纳入 spec 的每条效率手段的「来源声称 → 落地现状 → 实际生效证据 → 判定」，以及它是否存在「纸面/宣称效果」与「真实运行效果」不匹配；证据缺位时系统如实标注为 `not_evaluated` 而不是给我编造的数字。

**Why this priority**: 用户委托的核心问题就是「从根源上看过往所有提升效率的手段是否生效、是否存在实际效果和真实效果不匹配」；没有逐手段的证据链与判定取值域，任何结论都不可复核。

**Independent Test**: 抽查任一纳入 spec 的任一机制记录，断言四段证据链字段齐全、判定属于封闭四值、失配类型属于封闭集合、证据指针对存在或缺口指针显式存在。

**Acceptance Scenarios**:

1. **Given** 任一纳入 spec 的 FR/SC 宣称了效率杠杆，**When** 回顾执行期拆解并取证，**Then** 该机制生成一条稳定键记录，含来源声称指针、落地现状指针（路径/符号/默认开关/接线点）、实际运行证据指针（或显式缺口）与判定值∈封闭四值，且每个纳入 spec 至少有 1 条机制记录 (SC-002)
2. **Given** 某机制仅存在于代码或文档而无真实运行/测量记录，**When** 核查证据是否充分，**Then** 判定记为 `not_evaluated` 并记录缺口原因与位置，不估算、不编造任何数字，且其失配类型与成对证据指针按 FR-009 记录 (SC-003, SC-004)
3. **Given** 某手段被声明为已生效但默认关闭、未接线或在宣称路径上未被调用，**When** 对照落地现状与运行证据，**Then** 失配类型记为 `unwired` 或 `wired-not-activated`，并给出声称指针 + 反证指针成对证据 (SC-004)
4. **Given** 历史记录中的「效率专题结论」线索（主仓状态脊 138 第 380 行），**When** 独立复核该线索，**Then** 给出 `confirmed` / `partially_confirmed` / `refuted` / `not_evaluated` 之一并附独立证据指针，不把历史记录照抄为结论 (SC-004)

---

### User Story 3 - 失效分流：先特性维修，否则从根源重新审视整个 SDD 开发流程 (Priority: P1)

作为决定下一步走向的维护者，我得到的是一个由记录机械推出的分流判决：若过去效率提升存在可维修的失效，先产出可追溯的特性维修需求集；若没有失效或失效不可维修，则产出对整个 SDD 开发流程合理性与可行性的再审视报告；两类并存时先维修、再审视。

**Why this priority**: 用户委托明确给出两支处置路径与顺序（「如果是过去的效率提升失效那么可以先进行特性维修，否则我们就需要从根源上去重新审视整个 SDD 开发流程的合理性和可行性」）；分流判据与两支交付物都必须可判定，否则回顾没有行动出口。

**Independent Test**: 以合成的机制记录集合代入分流谓词，断言分支输出与规则一致；检查被触发分支的交付物字段齐全、未触发分支显式标注 not-triggered 与原因。

**Acceptance Scenarios**:

1. **Given** 失效集中存在可维修项且无不可维修项，**When** 分流谓词求值，**Then** 触发 `repair` 分支，特性维修需求集为每个可维修失效机制给出 1 对 1 条目（来源 spec 与声称指针、失效与失配证据指针、目标行为、验收判据、受影响面） (SC-005, SC-006)
2. **Given** 无失效项（含全部 `not_evaluated` 情形），**When** 分流谓词求值，**Then** 触发 `re-examine` 分支，产出覆盖整个 SDD 流程的合理性评估、可行性判断与必要改造路线，每条断言附实测证据指针或 `not_evaluated` 标注，且证据缺口被显著披露而非读作「全部生效」 (SC-005, SC-007)
3. **Given** 失效集中同时存在可维修项与不可维修项，**When** 分流谓词求值，**Then** 触发 `repair-then-re-examine`，先交付特性维修需求集再交付流程再审视报告 (SC-005, SC-008)
4. **Given** 判决未完成或机制记录不完整时请求产出处置交付物，**When** 三段交付门序校验，**Then** 处置被阻断；不存在绕过判决的处置、也不存在绕过机制记录的判决 (SC-008)

---

### User Story 4 - 并发回顾方法与可归并产出 (Priority: P2)

作为组织回顾的执行者，我按效率维度或切片把回顾工作切成可并行的复核单元，由多个只读复核单元并发取证，产出按稳定键可归并的逐条记录，冲突由证据裁定而非静默覆盖，并记录真实的并发读数。

**Why this priority**: 用户明确要求「需要使用并发的方法回顾过去所有的和效率相关的 spec」；回顾本身若串行拖沓或写出冲突，既违背委托又违背框架并发纪律。

**Independent Test**: 对回顾运行的并发记录断言：存在按维度/切片的单元划分、≥2 个并发单元（当范围跨多维度/spec 时）、每单元产出可归并的稳定键记录、归并结果与单元顺序无关且无重复键、并发读数三字段齐全。

**Acceptance Scenarios**:

1. **Given** 回顾范围跨越多个维度与 spec，**When** 回顾执行，**Then** 工作量按维度/切片划分为独立并发复核单元（≥2），每单元分配明确归属与互不重叠的写入面或只读返回，单元产出按稳定键可顺序无关归并、去重后键唯一 (SC-009)
2. **Given** 两个并发单元对同一机制键返回冲突判定，**When** 归并，**Then** 冲突按证据指针裁定并记录裁定理由，不得静默覆盖；若仍无法裁定则按 fast-fail 记为待裁定异常；每个阶段记录 requested / effective / effective_reason 读数，串行回退必须引用封闭原因码 (SC-009)

---

### User Story 5 - 阶段边界、生命周期载体与委托保真 (Priority: P2)

作为审阅交付物的维护者，我能核对 requirements 阶段只落了规格与生命周期载体、没有越界修改实现代码或回改历史记录，用户委托原文被逐字节保真承载，Feature 139 的注册与状态正确落账。

**Why this priority**: 本特性自带「回顾/审计」性质，若阶段边界失守（顺手修、改历史记录）就破坏了审计可信度；委托原文保真是宪法 XXV 的硬要求。

**Independent Test**: 检查 features.md 第 139 行与详情状态、Total Features 数值、changed paths 集合、`**Input**` 复算三项读数与历史路径 diff 为空。

**Acceptance Scenarios**:

1. **Given** Feature 139 首次落账，**When** 生命周期载体登记，**Then** `.specify/features.md` 含 139 行 `Status: Draft`、`.specify/features/139-efficiency-retrospective.md` 存在且 `Status: Draft`、`Total Features` 132 → 133，其他既有特性状态不变，feature reuse-first 裁决与理由已记录 (SC-010)
2. **Given** requirements 阶段结束，**When** 检查变更路径集合，**Then** 仅含 139 spec 产物、本阶段证据与 wrap-up 记录；实现代码/模板/脚本/技能/测试路径变更数为 0；历史 dated 记录（既有 spec 目录、归档、状态脊、session/feedback 历史）未改写；未 push、未切分支、未建删 worktree (SC-010)
3. **Given** 用户委托原文（207 字符 / 579 UTF-8 字节），**When** 从 `requirements.md` 的 `**Input**` 窗口提取并复算，**Then** 字符数、字节数、SHA-256 三项全等；确定性门全部运行并留证据；E3 记录 `not-run-docs-only` 六字段 (SC-011)

### Edge Cases

- **证据缺位**：运行时记录不存在、损坏或不在可访问工作树内 → 记 `not_evaluated` 并填 `gap_reason` ∈ {`no-record`, `store-unreachable`, `record-incomplete`, `not-recomputable`}、`gap_location` 与 `unblock`，不得推断为生效或失效，也不得用估计值填充；但已确认未落地/未接线/默认关闭/未被调用的机制按 FR-007 以静态反证判 `not_effective`，不记 `not_evaluated`。
- **证据冲突**：同一机制的不同证据源给出相反读数（如记录称提速、状态脊称停滞） → 两条都记录，按 § 判定细则 → § 稳定键、归并与冲突 的有序优先序（可重读/复算且与当前状态一致的指针 → 一手所有者声明 → 同一指针较晚 as-of → 仍不成立则保留两条）裁定，仍无法裁定按 fast-fail 上抛，不静默择一。
- **归档切片只读**：归档 spec `066-loop-state-awareness-a`、`069b-isomorphism-migration-metrics` 纳入回顾但 MUST NOT 被回改；其为某活跃 Feature 的切片时须记录 lineage，避免与父线重复计数而不丢失来源追溯。
- **同一手段跨多 spec 血缘**（如 058 → 065/065a/066/067/068/119/133）：机制记录按「来源 spec + 机制」稳定键记录并标注 parent/child 血缘；分流失效集按机制记录计，不按 spec 计，合并评估时保留每条来源指针。
- **一个 spec 命中多个维度/判据**：记录全部维度，主判据取首个命中码；不得因多维度重复计入纳入计数。
- **可维修性边界模糊**（修复本质是结构重设计、流程级原因、成本高于收益或无明确可修机制）：按 § 判定细则 → § 可维修性 的四条条件判为 `non_repairable` 并记录封闭理由码（`structural-redesign` / `process-level` / `cost-exceeds-benefit` / `no-identifiable-mechanism`），触发流程再审视分支而非强行塞进维修。
- **全部 `not_evaluated`**：失效集 `F` 为空 → 按规则触发 `re-examine` 分支，且必须显著披露证据缺口，MUST NOT 表述为「全部生效」。
- **范围为空或判据缺陷**：若筛选结果 0 项纳入或无法确定唯一判据 → 记为判据缺陷/待裁定异常，不就地发明规则。
- **基线之后出现新 spec**：按同一封闭判据补筛并留日期快照；不得静默改写历史基线快照。
- **并发单元写入冲突**：并行单元只读审查或写各自互斥的按条文件（per-entry），归并由单一 owner 执行；不得共享可变聚合文件。
- **时间漂移**：证据读数带 as-of 日期；后续状态变化不追溯改写已入账的 dated 记录，重新取证另立新记录。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `**Input**` 行 MUST 逐字承载用户委托原文：唯一比较窗口为 `**Input**` 行中 `User description: "` 前缀与其后闭环引号 `"` 之间的 payload（前缀与闭引号排除在窗口外）；该 payload MUST 与 canonical 原文逐字节相等——207 个 Unicode 字符（UTF-8 579 字节）、SHA-256 `840fb193b9cc5b9cc9886fa689dc5bd94390fda9b44cf18aa1e88e84e311dea7`；复算读数 MUST 落入 `test-evidence/verbatim-check.txt`（三项全等）；原文的标点、措辞、空白 MUST NOT 被改写
- **FR-002**: 回顾范围筛选 MUST 覆盖 `.specify/specs/` 下全部既往活跃 spec 目录（001–138，含 `065a-state-awareness`，排除 139 自身）与 `.specify/archive/specs/` 下全部归档 spec 目录；筛选输出 MUST 是一张全量决策表，为每个候选目录给出恰一行判决、判据码与（IN 项）维度，未分类目录数为 0；基线快照 MUST 记录筛选日期与计数（2026-12-24 基线：140 候选 = 活跃 121 + 归档 19；纳入 26 = 活跃 24 + 归档 2；排除 114 = 活跃 97 + 归档 17），且后续新增 spec 目录 MUST 按同一判据补筛并另立日期快照，MUST NOT 改写既有 dated 快照
- **FR-003**: 纳入/排除判据与效率维度 MUST 以本规格 § 回顾范围与分类体系 为唯一 owner：纳入按 `I-A`（效率目标）/`I-B`（效率机制）/`I-C`（效率测量）判定并记录命中码；排除按 `O-1`（仅继承约束）→ `O-2`（主目标非效率）→ `O-3`（同形异义词）→ `O-4`（无成本度量的精度/可用性/稳定性）取首个适用码；维度 MUST 取封闭集合 `D1`–`D8`；范围增删 MUST 只由判据码与证据支撑，MUST NOT 凭印象或 brief 候选边界增删
- **FR-004**: 纳入基线清单 MUST 逐条列出 26 个纳入项（spec 目录名、活跃/归档位置、维度、主判据、理由），其中 MUST 包含 brief §3 未列而由判据补充纳入的 5 项（`061-subagent-cli-config`、`069-execution-expression-sdd`、`085-sdd-temporary-goal-team` 活跃 + `066-loop-state-awareness-a`、`069b-isomorphism-migration-metrics` 归档），并对 brief §3 候选中被排除的 14 项记录首个适用排除码与理由；brief §3 清单 MUST 被处理为起点而非封闭清单；下游若新增/移除纳入项 MUST 携带判据码与证据并更新清单，MUST NOT 静默改变基线
- **FR-005**: 每个纳入 spec MUST 被拆解为原子「效率手段（efficiency measure）」记录，每条记录携带稳定键（语法 `<spec-dir-name>#<mechanism-id>`，`<mechanism-id>` = `M-<两位以上序号>` 按来源 spec 宣称的文档顺序分配、跨重跑稳定且同 spec 内唯一）、来源声称指针（该 spec 的 FR/SC 条款位置/引用）、维度与主判据；MUST NOT 以 spec 级汇总代替逐手段记录；每个纳入 spec MUST 至少产出 1 条机制记录，纳入 spec 中无机制记录的数量 MUST 为 0；机制记录 MUST 一元一件（per-entry：一个稳定键一个文件，文件名由稳定键派生，精确目录布局由 plan 固定）以支持并发复核单元写入互不重叠路径
- **FR-006**: 每条机制记录 MUST 具备固定字段与四段证据链且各字段可定位：`key`（稳定键）、`source_spec`、`mechanism_id`、`dimension`、`claim`（来源 spec 的 FR/SC 宣称了什么效果）、`landed`（落地现状：实现路径/符号/模板/默认开关/接线点或「未落地」）、`runtime_evidence`（实际生效证据：运行记录/测量读数/记录路径与 as-of 日期，或显式「证据缺位」）、`verdict`（封闭四值判定）、`mismatch_kind`、`repairability`、`as_of`、`gap`（仅 `not_evaluated` 必填：`gap_reason` ∈ {`no-record`, `store-unreachable`, `record-incomplete`, `not-recomputable`}、`gap_location`、`unblock`），可带 `lineage`；证据指针 MUST 取 § 分类取值与谓词 → § 判定细则 的统一四元组形态 `{source, locator, reading, as_of}`；任何字段缺失 MUST 显式记为缺口或 not-applicable，MUST NOT 省略字段；缺口清单 MUST 汇总进回顾记录并与判决/处置交付物显式同行传递
- **FR-007**: 判定取值域 MUST 闭合为四值：`effective`（生效：落地且真实运行证据显示杠杆被实际使用且效果达到/超过来源宣称）、`partially_effective`（部分生效：仅部分宣称面生效或实测效果低于宣称）、`not_effective`（未生效：未落地/未接线/默认未启/在宣称路径未被调用/实测无收益）、`not_evaluated`（无法测量：证据缺位或不可得）；判定边界 MUST 按 § 分类取值与谓词 → § 判定细则 → § 判定边界与合法配对 的可判定规则执行：带量化目标按实测与宣称对比，未量化定性宣称按杠杆在宣称路径是否被实际使用且有无相反证据判定；「运行证据」MUST 指真实执行/使用记录，MUST NOT 以代码静态存在或文档宣称充当正向运行证据；`not_effective` 的 `unwired` / `wired-not-activated` 允许以静态反证（未接线/默认关闭/未被调用的代码/配置/调用图指针）证明，但该静态反证 MUST NOT 充当正向运行证据；证据缺位时 MUST 判 `not_evaluated` 并记录 `gap_reason`/`gap_location`/`unblock`；MUST NOT 编造数字或估计值；证据充分性不足时 MUST NOT 判 `effective`，冲突证据按 FR-018 处置
- **FR-008**: 回顾取证 MUST 复用仓库既有证据源并可复算：至少覆盖 `.specify/exec-quant/`（量化记录/评分/汇总）、`.specify/session/`（run-determination 与记忆记录）、`.specify/feedback/`（反馈条目）、`.specify/retention/`（收口/留存记录）、各 spec 的 `test-evidence/` 运行与门禁证据、git 提交历史与 diff、代码/模板/脚本/测试中的默认开关与接线点、以及本线只读状态脊引用；每条证据读数 MUST 记录可定位指针（路径/记录键/命令）与 as-of 日期，使得独立复核者可按指针重算或重新读取得到同一读数；回顾 MUST NOT 要求新建测量基础设施（复用既有存储与记录），MUST NOT 读取或写入禁止路径，读取外部/主仓仅限 brief 授权的只读状态脊引用
- **FR-009**: 失配判定 MUST 区分「宣称/纸面生效」「已落地/接线」「真实运行生效」三面并按封闭失配类型取值，按优先级取首个匹配：`unwired`（未接线：落地现状缺失）→ `wired-not-activated`（已接线但默认关闭/未启用/在宣称路径未触发）→ `paper-only`（纸面生效但无真实运行证据）→ `activated-no-effect`（已启用但实测无宣称收益或低于宣称）→ `none`（宣称与真实效果一致）；每条机制记录 MUST 给出一个失配类型，且 MUST 满足 § 分类取值与谓词 → § 判定细则 的 `verdict` ↔ `mismatch_kind` 合法配对表（`effective`↔`none`；`partially_effective`↔`activated-no-effect`；`not_effective`↔ `unwired`/`wired-not-activated`/`activated-no-effect`；`not_evaluated`↔`paper-only`）；失配类型非 `none` 时 MUST 给出成对证据指针 `claim_pointer` + `counter_pointer`（同为 `{source, locator, reading, as_of}` 四元组形态），MUST NOT 只凭印象给出失配
- **FR-010**: 历史线索（主仓只读状态脊 `/storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md` 第 380 行（brief 的 `STATE_SPINE_PATH`）所记「效率专题结论（历史效率手段多未接线/默认未启/无测量，建议做效率维修/流程再审视）」）MUST 被作为待复核假设独立核实：复核结果取值闭合为 `confirmed` / `partially_confirmed` / `refuted` / `not_evaluated`；其每个子主张（未接线、默认未启、无测量、维修/再审视建议）MUST 分别对照独立实测证据给出结论指针；MUST NOT 未取证即照抄历史记录为结论，MUST NOT 以历史记录替代本特性自身的逐机制判定
- **FR-011**: 处置分流 MUST 由封闭谓词机械推导：令 `failure(m) := verdict(m) ∈ {not_effective, partially_effective}`，`F_rep = {m : failure(m) ∧ repairability(m)=repairable}`，`F_non = {m : failure(m) ∧ repairability(m)=non_repairable}`；`repair` 分支触发当且仅当 `|F_rep| ≥ 1 且 |F_non| = 0`；`re-examine` 分支触发当且仅当 `|F| = 0 或 (|F_non| ≥ 1 且 |F_rep| = 0)`；`repair-then-re-examine` 分支触发当且仅当 `|F_rep| ≥ 1 且 |F_non| ≥ 1`；三分支互斥且穷尽；分流记录 MUST 写明触发分支、触发机制键集合、引用的规则与输入记录摘要；分流 MUST 只在全部机制记录的 verdict 与 repairability 完整后作出；`repair-then-re-examine` 下 MUST 先交付维修需求集再交付再审视报告；`not_evaluated` 不计入 `F`，但 MUST 在证据缺口清单中显著披露
- **FR-012**: 可维修性分类 MUST 闭合为三值：`repairable`（失效机制存在有界修复：现有框架面内的接线/默认/开关/执行路径/测量修复可恢复其宣称效果）、`non_repairable`（失效源于结构性或流程级原因、需重设计而非修复、修复面超出有界范围或成本超收益、或无明确机制可修）、`not_applicable`（未失效机制）；判定 MUST 按 § 分类取值与谓词 → § 判定细则 → § 可维修性 的四条有序条件执行（具体修复点路径指针、只改有界面且不新增平台/不重设计闭集 owner 或契约、受影响面可枚举且不改他特性契约、不要求重架构）；判为 `non_repairable` 时 MUST 记录封闭理由码之一（`structural-redesign` / `process-level` / `cost-exceeds-benefit` / `no-identifiable-mechanism`）；每个 `failure(m)` 机制 MUST 给出 `repairable` 或 `non_repairable` 并记录目标面或不可维修理由；未失效机制 MUST 记 `not_applicable`
- **FR-013**: 特性维修分支交付物（触发 `repair` 或 `repair-then-re-examine` 时）MUST 为每个 `F_rep` 机制产出恰一条维修需求，字段包含：来源 spec 与 FR/SC 声称指针、失效判定与失配类型及反证指针、目标行为、可判定的验收判据、受影响面（涉及 spec/文件/开关范围）、移交指针（指向下游执行入口的路径/登记点，交给下游实现/后续特性维修）；维修需求集 MUST 一元一件（per-entry：`F_rep` 每键恰一文件，附索引）并与 `F_rep` MUST 一一对应（零遗漏、零多余、零无关重构）；未触发维修分支时 MUST 在交付物中显式标记 not-triggered 与原因；本回顾阶段不直接实现修复
- **FR-014**: 流程再审视分支交付物（触发 `re-examine` 或 `repair-then-re-examine` 时）MUST 从根源上评估整个 SDD 开发流程的合理性与可行性，报告的输入 MUST 限于 B 段判决与分流记录（含其携带的 A 段机制记录指针、汇总读数与证据缺口清单），MUST NOT 绕过 B 段直接消费 A 段原始记录；报告为单份 dated 文档，至少包含：(a) 实测成本分布与证据（SDD 各阶段/门禁/派发/上下文/测试的成本证据指针，经 B 段记录携带）；(b) 合理性评估（哪些机制/门禁/步骤的成本与其价值不匹配，依据 B 段判决与分流记录所携带的 A 段机制记录指针与读数）；(c) 可行性判断（SDD 开发方法在当前框架下是否能以可接受成本持续可行，给出可判定判据与结论，结论取封闭四值 `viable` / `viable-with-conditions` / `not-viable` / `not_evaluated`，判据见 § 分类取值与谓词 → § 判定细则 → § 流程再审视可行性结论）；(d) 必要改造路线（候选项含预期收益、风险/权衡、证据状态与验证方式）；并附一张「断言—证据」映射表；每条断言 MUST 附实测证据指针或显式 `not_evaluated`，断言无证据支持的数量 MUST 为 0；未触发再审视分支时 MUST 显式标记 not-triggered 与原因
- **FR-015**: 交付结构 MUST 固定为三段且以 dated 产物落盘在 `.specify/specs/139-efficiency-retrospective/`（精确目录布局由 plan 固定）：(A) 回顾记录（范围决策表 + 逐机制实效记录，机制记录一元一件；附证据缺口清单）；(B) 判决与分流记录（判定汇总、失配汇总、可维修性、分流谓词结果）；(C) 处置交付物（维修需求集与/或流程再审视报告）与交付索引（映射 A/B/C 到验证证据）；门序 MUST 为 A → B → C：C 只能消费 B，B 只能消费 A；B 段记录 MUST 携带 C 段所需的 A 段机制记录指针、汇总读数与证据缺口清单以供转引，C 段 MUST NOT 绕过 B 段直接消费 A 段原始记录；证据缺口 MUST 显式携带到下游，不得在传递中丢失；未触发分支 MUST 以 not-triggered + 原因占位而非缺省缺失
- **FR-016**: 回顾本体 MUST 使用并发方法执行：切分键默认取效率维度（`D1`–`D8`），单维度单元超出可用槽位预算时按 spec 切片再分；当范围跨越 ≥2 个维度或 ≥2 个 spec 时 MUST 默认并发调度 ≥2 个只读复核单元；每单元 MUST 有唯一 `unit_id`、明确归属与互不重叠的写入面（只读返回或各自按条文件 per-entry），产出按稳定键（`<spec-dir-name>#<mechanism-id>`）可归并的记录；归并 MUST 与单元顺序无关、去重后键唯一、冲突按 § 分类取值与谓词 → § 判定细则 → § 稳定键、归并与冲突 的有序优先序裁定并留痕（① 可重读/复算且与当前状态一致的指针 ② 一手所有者声明优先于派生/转述 ③ 同一指针较晚 `as-of` 快照 ④ 不成立则保留两条读数并按 fast-fail 上抛）；并发承载 MUST 遵守 `.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation、`093-concurrency-by-default` 的声明事实与 `sdd-loop-driver` 的并发义务；每个回顾阶段/单元 MUST 按既有 owner 记录 `requested` / `effective` / `effective_reason` 读数（`effective-concurrency.yaml` 指针，不另立第二套并发度量）；串行回退 MUST 引用 `serial-reason.yaml` 的封闭原因码并附 owner 要求的证据形态，MUST NOT 无理由串行
- **FR-017**: 回顾交付物 MUST 经可判定闭合检查后方可宣告完成：检查必须覆盖（每个纳入 spec 有记录、每条机制记录字段齐全且稳定键唯一、机制记录一元一件落盘、verdict/mismatch/repairability 均在各自封闭取值域且 `verdict` ↔ `mismatch_kind` 满足合法配对表、非 `none` 失配成对指针齐全、引用可解析、证据指针可定位或显式缺口且 `gap_reason` 合法、分流结果可由记录机械复算、未触发分支已显式标注）；任一检查失败 MUST 阻断交付（MUST NOT 以「看起来差不多」或单步转绿宣称完成）；检查结果 MUST 以证据文件留痕
- **FR-018**: 回顾 MUST 保持证据独立性与快速失败纪律：被审查 spec 的宣称与历史线索 MUST NOT 作为自身生效的证词，判定 MUST 基于独立取证；复核单元宜使用全新上下文只读执行（同作者检测按 `.specify/shared/workflow/objective-analysis-gate.md` 委托）；遇到歧义或冲突时按 `.specify/shared/guidelines/fast-fail.md` 的二分判据处置——纠正就地修复并披露，裁定类异常 MUST 停在异常点上抛、MUST NOT 就地静默修平后继续；回顾中的假设 MUST 记录
- **FR-019**: requirements 阶段范围边界 MUST 成立：本阶段只落规格与生命周期载体及证据，MUST NOT 修改任何实现代码、模板、脚本、技能或测试（不得「顺手修」）；历史 dated 记录（既有 `.specify/specs/<NNN>/`、`.specify/archive/`、`.specify/history/`、`.specify/session/`、`.specify/knowledge/`、`.specify/feedback/` 既有条目、`docs/reference/history/` 与只读状态脊）MUST NOT 被改写；唯一写工作区为本线 worktree，主仓 `/storage/project/cloud-native-ai/spec-kit` 为禁止写入路径；MUST NOT push、切分支或建删 worktree
- **FR-020**: 生命周期载体 MUST 正确落账：`.specify/features.md` 新增第 139 数据行（`Status: Draft`、Feature Details 指向 `.specify/features/139-efficiency-retrospective.md`、Spec Path 指向 `.specify/specs/139-efficiency-retrospective/requirements.md`、Last Updated 为本阶段日期），`.specify/features/139-efficiency-retrospective.md` 新建且 `Status: Draft`，`**Total Features**` 132 → 133 与数据行同趟编辑；其他既有特性行/详情/状态 MUST NOT 被改动（含 093 保持 Blocked、136/137/138 保持 Ready for Review）；`Related Feature` MUST 绑定为 139 并记录宪法 VII feature reuse-first 裁决表与理由；clarify 复扫须保持该裁决除非用户显式改判
- **FR-021**: requirements 阶段操作门禁与效率纪律 MUST 全部执行并留证据到 `test-evidence/`：`validate-requirements.py`（0 error / 0 warning）、`flow-class-check.py --action lookup --unit-id "spec:139-efficiency-retrospective"`（声明行写入后读取复用）、`pre-analyze-check.py --stage requirements --spec-dir .specify/specs/139-efficiency-retrospective --repo .`、`decomposition-check.py --mode plan --requirements .specify/specs/139-efficiency-retrospective/requirements.md`、`overlap-check.py --spec-dir .specify/specs/139-efficiency-retrospective --repo .` 的输出、`requirements.jsonl` 的 E3 六字段记录（`not-run-docs-only`，不跑测试套件、严禁 `--full`）、以及完整 wrap-up（Run Determination / Exec Quant / Feedback Record / Threshold Notice / Token Reflection / Close-out，run_id `r20261224T151500Z-139a`，unit-id `skill:create-requirements`）；证据仅落 `test-evidence/` 与 wrap-up 记录路径，不得提交运行时缓存（gitignore-gate classify 先行）
- **FR-022**: 非目标与框架约束 MUST 保持：不新增运行时平台、调度器、第二套分类数据文件、数据库、评分系统或自动传输面（宪法 IX）；不评价 LLM/模型自身性能或用户项目代码，只评价 spec-kit 框架与 SDD 流程的效率手段；不复制他处 owner 的规则/阈值/枚举（按路径引用）；回顾执行期 MUST NOT 顺手修复机制或改写被回顾 spec；不改变既有 Feature 的状态或既有 spec 的交付面

### 分类取值与谓词（FR-007 / FR-009 / FR-011 / FR-012 展开；本表与 § 判定细则 是这些取值域与判据的唯一 owner）

| 类别 | 封闭取值 | 判定要点 |
|------|----------|----------|
| 判定 `verdict` | `effective` / `partially_effective` / `not_effective` / `not_evaluated` | 运行证据显示杠杆实际使用且效果达到/超过宣称 → effective；部分面或低于宣称 → partially_effective；未落地/未接线/默认未启/未调用/无收益 → not_effective；证据缺位或不可得 → not_evaluated |
| 失配 `mismatch_kind` | `unwired` / `wired-not-activated` / `paper-only` / `activated-no-effect` / `none` | 按优先级取首个匹配：未接线 → 接线未启用/未触发 → 纸面生效无运行证据 → 启用但无/低收益 → 一致；非 none 须成对证据指针（声称 + 反证） |
| 可维修性 `repairability` | `repairable` / `non_repairable` / `not_applicable` | 有界机制修复可恢复宣称效果 → repairable；结构性/流程级/需重设计/成本高于收益/无机制可修 → non_repairable；未失效 → not_applicable |
| 分流 `disposition` | `repair` / `re-examine` / `repair-then-re-examine` | `F_rep` 非空且 `F_non` 为空 → repair；`F` 为空 或（`F_non` 非空且 `F_rep` 为空）→ re-examine；`F_rep` 与 `F_non` 均非空 → repair-then-re-examine（先维修后审视） |
| 历史线索复核 `clue_outcome` | `confirmed` / `partially_confirmed` / `refuted` / `not_evaluated` | 子主张逐项对独立证据：全部成立 → confirmed；部分成立 → partially_confirmed；有子主张被反证 → refuted；无足够证据 → not_evaluated |
| 证据充分性 | 运行证据存在 / 缺口（gap） | 运行证据必须来自真实执行/使用记录（路径 + 读数 + as-of）；仅代码静态存在或文档宣称不计入运行证据；缺口须记录位置与原因 |

**判定与分流谓词（可机械复算）**：

- `failure(m) := verdict(m) ∈ {not_effective, partially_effective}`
- `F := {m : failure(m)}`；`F_rep := {m ∈ F : repairability(m) = repairable}`；`F_non := {m ∈ F : repairability(m) = non_repairable}`
- 分支互斥穷尽：`repair ⇔ |F_rep| ≥ 1 ∧ |F_non| = 0`；`re-examine ⇔ |F| = 0 ∨ (|F_non| ≥ 1 ∧ |F_rep| = 0)`；`repair-then-re-examine ⇔ |F_rep| ≥ 1 ∧ |F_non| ≥ 1`
- `not_evaluated ∉ F`，但必须进入证据缺口清单；当 `F = ∅` 时按 `re-examine` 分支执行，且缺口清单不得被读作「全部生效」

### 判定细则（clarify 2026-12-24 裁定；FR-005…FR-016 的判据 owner）

#### 证据指针与缺口（FR-006、FR-007）

| 对象 | 必填字段 |
|------|----------|
| 证据指针 `pointer` | `source`（仓内相对路径或可复算命令；作为正向运行证据时命令 MUST 为运行时读数可复算命令，形态见 § 证据路由）、`locator`（行号/章节锚/记录键/符号）、`reading`（观测读数）、`as_of`（`YYYY-MM-DD`） |
| 声称指针 `claim_pointer` | `pointer` 形态；`source` = 来源 spec 的 `requirements.md`，`locator` = 该 spec 的 `FR-NNN` / `SC-NNN`（或章节锚） |
| 反证指针 `counter_pointer` | `pointer` 形态；指向证明失配的读数或静态反证（未接线/默认关闭/未被调用） |
| 缺口 `gap`（仅 `not_evaluated` 必填） | `gap_reason` ∈ {`no-record`, `store-unreachable`, `record-incomplete`, `not-recomputable`}；`gap_location`（证据应在或缺失的位置）；`unblock`（补齐缺口所需证据） |

证据路由（按判定）：`effective` / `partially_effective` MUST 有运行证据指针；`not_effective` 的 `activated-no-effect` 用运行反证指针，`unwired` / `wired-not-activated` 允许用静态反证指针（代码/配置/调用图证明未接线、默认关闭或未被调用）且该静态反证 MUST NOT 充当正向运行证据；`not_evaluated` MUST 携带 `gap` 三项并按 FR-015 进入缺口清单随交付物传递。正向运行证据的命令形态 MUST 以路径 token 引用至少一个既有运行存储根（`.specify/exec-quant/`、`.specify/session/`、`.specify/feedback/`、`.specify/retention/`、`.specify/evidence/`、`.specify/specs/<key>/test-evidence/`、`.specify/archive/specs/<key>/test-evidence/` 或授权只读状态脊路径）；仅读取代码/模板/配置/spec 宣称路径的静态读命令（如 `git show HEAD:templates/...` 或读取 `requirements.md`/源码的 `python3 -c`）MUST NOT 充当正向运行证据，只可作静态反证或定位指针。

#### 判定边界与合法配对（FR-007、FR-009）

| 来源宣称 | 判定规则 |
|----------|----------|
| 带量化目标（FR/SC 写明时长、次数、令牌等阈值或倍数） | 实测达到或超过宣称 → `effective`；有可测正收益但低于宣称或仅部分宣称面生效 → `partially_effective`；实测无收益或杠杆未在宣称路径被使用 → `not_effective`；无可用运行证据 → `not_evaluated` |
| 定性（未量化目标） | 运行证据显示杠杆在宣称路径被实际使用且无相反证据 → `effective`；仅部分宣称面被实际使用 → `partially_effective`；已落地但默认关闭/未被调用/实测无正收益 → `not_effective`；无运行证据 → `not_evaluated` |

| `verdict` | 合法 `mismatch_kind` |
|-----------|----------------------|
| `effective` | `none` |
| `partially_effective` | `activated-no-effect` |
| `not_effective` | `unwired` / `wired-not-activated` / `activated-no-effect`（按 FR-009 优先级取首个） |
| `not_evaluated` | `paper-only` |

#### 可维修性（FR-012）

判定顺序：`verdict ∉ F` → `not_applicable`；`failure(m)` 且以下四条全满足 → `repairable`：(1) 存在现有框架面内的具体修复点路径指针（接线/默认开关/配置/调用路径/测量钩子）；(2) 只改该有界面即可恢复宣称路径——不新增运行时平台/调度器/数据库，不重设计被回顾 spec 的闭集 owner 或契约；(3) 受影响面可枚举且不改变其他特性已交付契约；(4) 不要求重架构一个阶段、规则族或多特性机制。任一不满足 → `non_repairable`，并记录封闭理由码之一：`structural-redesign`（需结构重设计）、`process-level`（流程级原因）、`cost-exceeds-benefit`（修复面超出有界范围或需新增平台/成本超收益）、`no-identifiable-mechanism`（无明确可修机制）。

#### 流程再审视可行性结论（FR-014）

| 结论值 | 判据 |
|--------|------|
| `viable` | 实测成本分布可接受且无证据支持的结构性成本缺陷 |
| `viable-with-conditions` | 仅在点名改造路线项被采纳时可行（须列出条件项） |
| `not-viable` | 证据显示成本不可持续，当前框架下 SDD 方法不可行 |
| `not_evaluated` | 证据不足（须列缺口指针） |

#### 稳定键、归并与冲突（FR-005、FR-016）

- 稳定键语法：`<spec-dir-name>#<mechanism-id>`；`<mechanism-id>` = `M-<两位以上序号>`，按来源 spec 中宣称出现的文档顺序分配，跨重跑稳定、同 spec 内唯一。
- 机制记录一元一件（per-entry：一个稳定键一个文件，文件名由稳定键派生；精确目录布局由 plan 固定）；维修需求同样一元一件并附索引。
- 冲突裁决优先序：① 归并时可重读/复算且与当前状态一致的指针优先；② 一手所有者声明优先于派生/转述；③ 同一指针重新测量的较晚 `as-of` 快照取代较早快照；④ 以上均不成立 → 两条读数与指针均保留并按 fast-fail 上抛（decision-needed），不得静默择一。
- 并发读数与串行原因码只按指针引用既有 owner（`effective-concurrency.yaml`、`serial-reason.yaml`），不复制、不另立第二套并发度量。

### Key Entities *(include if requirement involves data)*

- **Review Candidate（候选回顾对象）**：`.specify/specs/` 活跃目录与 `.specify/archive/specs/` 归档目录中的每个 spec 目录；属性：目录名、位置（active/archive）、判决（IN/OUT）、判据码、维度、理由、基线日期（FR-002…FR-004）。
- **In-Scope Spec（纳入 spec）**：26 个基线纳入项（活跃 24 + 归档 2）之一；携带 spec 目录名、维度集合、主判据、纳入理由、血缘（若有）（FR-004、FR-005）。
- **Efficiency Measure Record（效率手段记录）**：一次回顾的原子记录，一元一件（per-entry）；稳定键 `key` = `<spec-dir-name>#<mechanism-id>`；字段：`source_spec`、`mechanism_id`、`dimension`、`claim`、`landed`、`runtime_evidence`、`verdict`、`mismatch_kind`、`repairability`、`as_of`、`gap`（仅 `not_evaluated`）、`lineage`（若有）；证据指针统一为 `{source, locator, reading, as_of}` 四元组（FR-005…FR-009、FR-012）。
- **Mismatch Record（失配记录）**：机制记录上的失配字段与成对证据指针（`claim_pointer` + `counter_pointer`，四元组形态）；非 `none` 时必填，且须与 `verdict` 满足合法配对表（FR-009）。
- **Clue Re-verification Record（历史线索复核记录）**：对 138 状态脊线索的独立复核结果；字段：子主张、结论指针、outcome（FR-010）。
- **Routing Record（分流记录）**：触发分支、触发机制键集合（`F_rep` / `F_non` / `F`）、引用规则、输入记录摘要、顺序要求（FR-011）。
- **Repair Requirement（特性维修需求）**：`F_rep` 中每机制恰一条，一元一件并附索引；字段：来源 spec/声称指针、失效与失配证据指针、目标行为、验收判据、受影响面、移交指针（FR-013）。
- **Re-examination Report（流程再审视报告）**：单份 dated 文档，含整个 SDD 开发流程的合理性/可行性评估、必要改造路线与「断言—证据」映射表；可行性结论取封闭四值；每条断言带证据指针或 `not_evaluated`（FR-014）。
- **Delivery Index（交付索引）**：回顾记录 / 判决与分流记录 / 处置交付物 到验证证据的映射（FR-015、FR-017）。
- **Concurrency Record（并发读数记录）**：回顾阶段与单元的 `unit_id`、`requested` / `effective` / `effective_reason`（按既有 owner 三字段与口径）、单元划分（维度/切片）、归属与写入面（FR-016）。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 回顾范围穷尽且可判定：全量决策表覆盖基线 140 个候选 spec 目录（活跃 121 + 归档 19），每个目录恰一行且含 IN/OUT 判决、判据码（IN 项含维度与理由），未分类目录数 0；纳入基线为 26 项（活跃 24 + 归档 2），任何与基线的差异均带判据码与证据，且可由记录的复算命令/证据文件重新得到同一结果 **Path**: final
- **SC-002**: 逐手段记录完整：每个纳入 spec 至少 1 条机制记录（无机制记录的纳入 spec 数 0）；每条机制记录具备稳定键（`<spec-dir-name>#<mechanism-id>` 且全局唯一、一元一件落盘）、来源声称指针、落地现状指针、运行证据指针或显式缺口、`verdict` ∈ {`effective`, `partially_effective`, `not_effective`, `not_evaluated`}、`mismatch_kind` ∈ {`unwired`, `wired-not-activated`, `paper-only`, `activated-no-effect`, `none`}、`repairability` ∈ {`repairable`, `non_repairable`, `not_applicable`} 与 as-of 日期，且 `verdict` ↔ `mismatch_kind` 满足合法配对表，`not_evaluated` 记录携带 `gap_reason`/`gap_location`/`unblock`；缺字段或非法配对记录数 0 **Path**: final
- **SC-003**: 证据完整且零编造：每个非 `not_evaluated` 判定至少有 1 条可解析/可重读的证据指针（`effective` / `partially_effective` 必须是运行证据指针；`not_effective` 为运行反证指针或未接线/默认关闭/未被调用的静态反证指针，静态反证不得充当正向运行证据）；每个 `not_evaluated` 记录 `gap_reason` ∈ {`no-record`, `store-unreachable`, `record-incomplete`, `not-recomputable`}、`gap_location` 与 `unblock`；证据读数带 as-of 日期且可按记录指针/命令重算得到同一读数；无来源数字或估计值的计数为 0 **Path**: final
- **SC-004**: 失配判定与历史线索复核可判定：每条机制记录恰有一个失配类型且遵循封闭优先级并与 `verdict` 满足合法配对表；非 `none` 失配 100% 具备成对证据指针 `claim_pointer` + `counter_pointer`（统一四元组形态）；历史线索复核给出 `confirmed` / `partially_confirmed` / `refuted` / `not_evaluated` 之一并逐子主张附独立证据指针，未被照抄为结论 **Path**: final
- **SC-005**: 分流判决可机械复算：分流记录给出封闭分支之一（`repair` / `re-examine` / `repair-then-re-examine`）、触发机制键集合与引用规则；以同一机制记录重算 `F_rep` 与 `F_non` 得到同一分支（不一致数 0）；verdict 或 repairability 不完整时不存在分流结果；`repair-then-re-examine` 顺序为先维修后审视 **Path**: final
- **SC-006**: 特性维修交付物可判定：触发含维修分支时，维修需求条数与 `F_rep` 机制数相等且 1 对 1 键映射、一元一件（per-entry）并附索引，每条含来源 spec 与声称指针、失效/失配证据指针、目标行为、验收判据、受影响面与移交指针（缺失 0、多余 0、无关重构 0）；未触发时显式标注 not-triggered 与原因 **Path**: final
- **SC-007**: 流程再审视交付物可判定：触发含再审视分支时，报告为单份 dated 文档并覆盖整个 SDD 流程的实测成本分布、合理性评估、带判据的可行性判断与必要改造路线（每项含预期收益/风险权衡/证据状态/验证方式），并含「断言—证据」映射表；可行性判断结论 ∈ {`viable`, `viable-with-conditions`, `not-viable`, `not_evaluated`}；每条断言附证据指针或 `not_evaluated`（无支撑断言数 0）；未触发时显式标注 not-triggered 与原因 **Path**: final
- **SC-008**: 「回顾 → 判决 → 处置」结构与门序固定：回顾记录、判决与分流记录、处置交付物与交付索引均存在且可按索引定位；门序校验通过（处置只消费判决，处置所需的 A 段机制记录指针、汇总与缺口摘要经判决记录携带；判决只消费回顾记录；越序或缺失被阻断）；闭合检查失败项计数 0 **Path**: final
- **SC-009**: 并发回顾方法落实：回顾执行记录显示按维度（默认）或 spec 切片划分的并发复核单元（范围跨 ≥2 维度或 ≥2 spec 时并发单元数 ≥2）、每单元唯一 `unit_id`、归属与互斥写入面；单元产出按稳定键 `<spec-dir-name>#<mechanism-id>` 归并后键唯一且与归并顺序无关；冲突按有序优先序裁定并留痕（静默覆盖 0）；每阶段按既有 owner 记录 `requested` / `effective` / `effective_reason`（不另立第二套并发度量），串行回退引用 `serial-reason.yaml` 封闭原因码及 owner 要求的证据形态（无理由串行 0） **Path**: final
- **SC-010**: 生命周期载体与阶段边界可判定（包含式声明）：基线参照物为 base 提交 `feae9889b6979aa201ec8d11babca171a2beb425`；比较单元为仓库根相对路径变更集（`git diff --name-only <base>` ∪ `git ls-files --others --exclude-standard`，逐路径归类）；允许差异集为机械可枚举类别：`.specify/specs/139-efficiency-retrospective/**`（规格产物与阶段证据）、`.specify/features/139-efficiency-retrospective.md`、`.specify/features.md`（仅第 6 行 `**Last Updated**` 表头、139 数据行与 `**Total Features**` 计数；表头按 Feature Integration § Core Protocol step 2 刷新并记录当前阶段）与本运行新增的 wrap-up 记录路径（`.specify/session/`、`.specify/exec-quant/records/`、`.specify/feedback/`、`.specify/retention/closeout/`）；集合之外 MUST 与基线逐字节一致（实现代码/模板/脚本/技能/测试与历史 dated 记录 diff 为 0）；集合之内 MUST 通过结构不变量（`.specify/features.md` 恰 133 数据行、`**Total Features**: 133`、表头 `**Last Updated**` 行存在且承载当前阶段记录、除表头与 139 数据行外的其他既有行与状态不变；requirements 过 validator 0 error / 0 warning；证据文件可解析）；requirements 阶段 requirements.md 落 `Status: Draft`、`Total Features` 133、feature reuse-first 裁决表已记录、未 push/切分支/建删 worktree **Path**: supporting
- **SC-011**: 委托保真与阶段门禁可判定：`**Input**` 窗口 payload 与原文逐字节相等（207 字符 / 579 UTF-8 字节 / SHA-256 `840fb193b9cc5b9cc9886fa689dc5bd94390fda9b44cf18aa1e88e84e311dea7`，复算见 `test-evidence/verbatim-check.txt`）；`validate-requirements.py` 0 error / 0 warning；`flow-class-check.py --action lookup` 得 `execution` / `-` / `source=declaration`；`pre-analyze-check.py --stage requirements` 通过；`decomposition-check.py --mode plan` proceed；`overlap-check.py` 记录落地；E3 行 `not-run-docs-only` 六字段与 wrap-up 记录齐全（run_id `r20261224T151500Z-139a`） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: `test-evidence/scope-scan-2026-12-24.txt` 的全量 140 行决策表；复算方法：遍历 `.specify/specs/` 与 `.specify/archive/specs/` 的目录清单并统计 IN/OUT、判据码与维度计数。
- **SC-002 Source**: 回顾记录目录的逐机制记录集合与交付索引；由闭合检查脚本/核对命令统计每记录字段完整率与每纳入 spec 的记录数。
- **SC-003 Source**: 每条机制记录的运行证据指针（路径/记录键/命令 + as-of）与证据缺口清单；抽样或全量按指针重读/重算并与记录比对。
- **SC-004 Source**: 机制记录的失配字段与成对证据指针；历史线索复核记录对照只读状态脊第 380 行引用与独立实测证据指针。
- **SC-005 Source**: 分流记录与机制记录全集；以 FR-011 谓词从记录复算 `F_rep`/`F_non`/分支并与记录比对。
- **SC-006 Source**: 维修需求集与 `F_rep` 键集合的 1 对 1 映射检查；逐条字段存在性检查；未触发标记检查。
- **SC-007 Source**: 再审视报告的断言—证据映射表与证据指针集合；无支撑断言计数检查。
- **SC-008 Source**: 交付索引与三段产物的存在性/门序检查结果；闭合检查输出文件。
- **SC-009 Source**: 回顾并发记录（单元划分、归属、写入面、归并日志、冲突裁定、并发读数三字段）与阶段证据。
- **SC-010 Source**: `git status --short` 与 `git diff --name-only <base>` 对照 base `feae9889b6979aa201ec8d11babca171a2beb425`；`.specify/features.md` 与 `.specify/features/139-efficiency-retrospective.md` 内容核对；历史路径 diff 检查。
- **SC-011 Source**: `test-evidence/verbatim-check.txt`、`requirements-validator.txt`、`flow-class-lookup.txt`、`pre-analyze.txt`、`decomposition-plan.txt`、`overlap.txt`、`requirements.jsonl` 与 wrap-up 记录文件。

## Assumptions

- **A-01（Flow Class 判定理由）**：本特性的主交付物是机器可消费、可复算的回顾记录/判决记录/分流与处置产物（证据指针可解析、谓词可机械复算、闭合检查可判定），其缺陷在机器复算或下游消费面暴露，验收 oracle 是行为/复算面（`behavior-oracle`），故按 `.specify/shared/definitions/flow-class-definitions.md` 判为 `execution`；`Flow Type` 对执行类无意义，写 `-`。
- **A-02**：「效率相关 spec」按本规格 § 回顾范围与分类体系 的封闭判据（I-A/B/C、O-1…O-4）与维度（D1–D8）裁决；边界项按记录判据码入账，不凭印象。
- **A-03**：回顾范围基线为 2026-12-24 快照（140 候选：活跃 121 + 归档 19；纳入 26）；基线之后新增或变更的 spec 按同一判据补筛并另立日期快照。
- **A-04**：历史效率手段的运行证据可能部分缺失或不在可访问工作树内；证据缺位一律记 `not_evaluated` 与缺口指针，不估算、不编造。
- **A-05**：「实际效果与真实效果不匹配」按 brief §2 解释为「宣称/纸面生效」与「真实运行中实际生效」之间的失配，并细分落地/接线面（FR-009）。
- **A-06**：「失效」取 `not_effective` 与 `partially_effective`；`not_evaluated` 属证据缺口而非失效，B 项判定与分流据此执行。
- **A-07**：Feature 139 为新建独立 Feature（宪法 VII reuse-first 裁决见 § Related Feature）；既有效率相关 Feature 的只读状态与行不改动。
- **A-08**：历史线索（138 状态脊第 380 行）仅作待复核假设，其结论须由本特性独立实测验证（FR-010）。
- **A-09**：回顾执行期的并发方法遵守框架既有并发义务与 093 声明事实；本 requirements 阶段自身为单单元执行（`requested=24`、`effective=1`、`effective_reason=single-unit`）。
- **A-10**：requirements 阶段为文档型阶段（docs-only），不改实现代码、不跑测试套件（E3 记 `not-run-docs-only`）；历史 dated 记录只读。
- **A-11**：26 项纳入基线为 dated 快照；下游只能以判据码 + 证据新增/调整，不得无证据移除既有纳入项。
- **A-12**：证据读取限于本线 worktree 内可访问存储、git 历史与代码/模板/测试，以及 brief 授权的只读状态脊引用；不写入主仓或其他 worktree。
- **A-13**：不假设外部基准或行业标准；效果量级以被回顾 spec 自身宣称与仓库实测记录为准，二者不可得时记 `not_evaluated`。
- **A-14**：回顾复用既有测量存储与记录，不在回顾中新建测量基础设施（符合宪法 IX 与 FR-008）。
- **A-15**：Feature ID 与 spec 编号是不同命名空间（如 Feature 035/044 行名与 spec 035/044 不同名），绑定与引用按各自 owner 区分，不混用。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | 既有运行证据存储与记录面只读消费（`.specify/exec-quant/`、`.specify/session/`、`.specify/feedback/`、`.specify/retention/`、各 spec `test-evidence/`、git 历史） | in-scope | 本特性 | 不适用（仓内既有记录，只读消费） | — | 证据指针可解析/可重算、缺口显式、零编造（SC-003） | FR-006, FR-008, FR-017 | EP-001, EP-002 |
| RS-002 | 回顾记录、判决与分流记录、处置交付物与交付索引的仓内落盘与闭合检查 | in-scope | 本特性 | 不适用（spec 目录与证据产物） | — | 字段完整、闭集取值、谓词可机械复算、门序 A→B→C 可判定（SC-002, SC-005, SC-008） | FR-005, FR-007, FR-009, FR-011, FR-012, FR-013, FR-014, FR-015, FR-017 | EP-001, EP-003 |
| RS-003 | 并发复核承载与归并（既有 subagent 并发义务、只读/按条写入与稳定键归并） | in-scope | 本特性 | 不适用（复用既有并发承载） | — | 并发单元划分、稳定键归并、冲突裁定与并发读数可判定（SC-009） | FR-016 | EP-004 |
| RS-004 | CPython（既有 ≥3.8）与 git 只读命令（目录/历史/差异读取与证据复算） | signed-contract | CPython 上游 / git 上游；本仓既有环境只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（2026-12-24 只读实测）；零新增第三方依赖 | `pyproject.toml` | 证据复算命令可在既有环境离线执行得出同一读数（SC-001, SC-003, SC-010） | FR-002, FR-008, FR-019 | EP-001, EP-005 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-001（委托原文逐字文本义务）由 SC-011 承载，不消费运行时能力；FR-003/FR-004（判据与清单文本）是规格与证据约束，由 SC-001 承载；FR-010（历史线索复核记录）是记录内容义务，由 SC-004 承载；FR-018（独立性与 fast-fail 纪律）是过程约束，由 SC-003/SC-009 承载；FR-020（生命周期载体）是治理/文档交付，由 SC-010 承载；FR-021（阶段门禁与 wrap-up）是过程交付，由 SC-011 承载；FR-022（非目标与框架约束）是约束，由 SC-008/SC-009/SC-010 承载。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（`Status` 封闭域 `verified` / `unverified` / `falsified`）。本节在 `requirements.md` 中声明本特性所站立的 `EP-NNN` 及其陈述；`Evidence` / `Status` / `Decision` 的最终复核以 plan 阶段 `plan.md` § Execution Premises 的测量为准。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 本线 worktree 处于固定 base `feae9889b6979aa201ec8d11babca171a2beb425`、起始工作树仅含 139 spec 目录 | § 现状锚点（`test-evidence/dirty-file-baseline.txt`） | verified | — |
| EP-002 | 既有运行证据存储可读且含可用记录（`.specify/exec-quant/`、`.specify/session/`、`.specify/feedback/`、`.specify/retention/` 在当前 worktree 存在） | § 现状锚点（2026-12-24 文件计数 2444/982/1040/328；pre-scan 证据） | verified | — |
| EP-003 | spec 语料可枚举（121 活跃既往目录 + 19 归档目录），全量决策表可复算 | § 现状锚点与 `test-evidence/scope-scan-2026-12-24.txt` | verified | — |
| EP-004 | 既有并发承载与并发义务 owner 在位（subagent 并发派发、并发类/原因码/读数声明、sdd-loop-driver 并发义务） | § 现状锚点（pre-scan R1 九项 owner/引擎存在） | verified | — |
| EP-005 | 回顾执行可在不新增测量基础设施的前提下用既有工具（git、既有记录存储、既有脚本）完成取证与复算 | 待 plan/implement 阶段验证 | unverified | — |
| EP-006 | 历史 dated 记录与只读状态脊在回顾期间保持可读且不被改写 | § 现状锚点；状态脊只读引用 | verified | — |

## Open Questions

- **Q-01**：最终分流命中哪一支（`repair` / `re-examine` / `repair-then-re-examine`）只有在本特性回顾记录完成后才能判定；本阶段不预判。**处置**：`deferred`，owner = 下游 plan/implement 阶段（回顾执行与判决落账），timing = 机制记录与 verdict/repairability 全部入账后按 FR-011 谓词机械推导。
- **Q-02**：部分历史机制的运行证据可得性需逐机制取证确认（可能存在记录缺失或存储不可达）。**处置**：`deferred`，owner = 下游 implement 阶段回顾执行，timing = 逐机制取证时；缺位一律按 FR-007 记 `not_evaluated` 并披露缺口，不阻断本规格定稿。

## Architecture

以下为 requirement-level 上下文，仅陈述与 FR/SC 的关系，不定义或重复 FR/SC 条目；详细设计由 plan 负责。

- **角色与边界**：委托方（用户/维护者）提出回顾与分流诉求；回顾执行体由多个只读并发复核单元组成（FR-016、SC-009）；判决/分流层消费回顾记录（FR-011、SC-005）；处置层面向「特性维修需求」与「整个 SDD 流程再审视」两个出口（FR-013、FR-014、SC-006、SC-007）；下游 SDD 阶段消费本规格与证据（FR-015、FR-020、FR-021）。
- **数据流**：spec 语料与既有运行/记录存储 → 范围决策表与逐机制记录（A）→ 判定/失配/可维修性与分流记录（B）→ 维修需求集与/或再审视报告与交付索引（C）；门序固定为 A → B → C（FR-015、SC-008），证据缺口随流显式传递（FR-007、FR-015）。
- **证据与判据面**：闭集取值域与谓词由本规格 § 回顾范围与分类体系 与 § 分类取值与谓词 拥有（FR-003、FR-007、FR-009、FR-011、FR-012）；证据指针必须可定位、可重算（FR-008、SC-003）；闭合检查门判定交付是否成立（FR-017、SC-008）。
- **约束**：单写工作区为本线 worktree，历史 dated 记录只读，requirements 阶段零实现改动（FR-019、SC-010）；复用既有 owner 声明与存储，不新增平台/第二分类文件/评分系统（FR-022、A-14）；并发遵守既有并发义务与冲突无关写入布局（FR-016、SC-009）；异常按 fast-fail 二分处置（FR-018）。

## Clarifications

### Session 2026-12-24

- Q: 四值 `verdict` 的判定边界如何固定（尤其来源 FR/SC 未给出量化目标时），`verdict` 与 `mismatch_kind` 是否必须满足合法配对，`not_effective` 没有运行记录时能否成立？ → A: 按 § 分类取值与谓词 → § 判定细则 执行：带量化目标按实测对比，未量化定性宣称按杠杆在宣称路径是否实际使用且无相反证据判定；合法配对固定为 `effective`↔`none`、`partially_effective`↔`activated-no-effect`、`not_effective`↔`unwired`/`wired-not-activated`/`activated-no-effect`、`not_evaluated`↔`paper-only`；`not_effective` 的 `unwired`/`wired-not-activated` 允许用静态反证指针（未接线/默认关闭/未被调用）证明，该静态反证不得充当正向运行证据（FR-007、FR-009、SC-002、SC-003、SC-004 同步）。
- Q: 机制记录的固定字段、证据指针/成对指针/缺口披露的规范形态与并发写入布局如何固定？ → A: 机制记录字段固定为 `key`、`source_spec`、`mechanism_id`、`dimension`、`claim`、`landed`、`runtime_evidence`、`verdict`、`mismatch_kind`、`repairability`、`as_of`、`gap`（仅 `not_evaluated`）；证据指针统一四元组 `{source, locator, reading, as_of}`，非 `none` 失配用 `claim_pointer` + `counter_pointer` 成对形态；`not_evaluated` 必填 `gap_reason` ∈ {`no-record`, `store-unreachable`, `record-incomplete`, `not-recomputable`}、`gap_location`、`unblock` 并汇总进缺口清单传递；机制记录一元一件（per-entry，文件名由稳定键派生），避免并发写入冲突（FR-005、FR-006、FR-015、FR-016 同步）。
- Q: `repairability` 如何成为可判定判据（原「修复成本高于收益」不可判定）？ → A: 按 § 分类取值与谓词 → § 判定细则 → § 可维修性 执行：未失效 → `not_applicable`；失效且同时满足四条（具体修复点路径指针；只改有界面且不新增平台/不重设计闭集 owner 或契约；受影响面可枚举且不改他特性契约；不要求重架构）→ `repairable`；否则 `non_repairable` 并记录封闭理由码 `structural-redesign` / `process-level` / `cost-exceeds-benefit` / `no-identifiable-mechanism`（FR-012 同步）。
- Q: 维修需求集与流程再审视报告的交付形态、可行性结论取值域、移交指针如何固定？ → A: 维修需求集按 `F_rep` 一元一件（per-entry）+ 索引，1:1 映射，每条含来源声称指针、失效/失配反证指针、目标行为、验收判据、受影响面与移交指针（指向下游执行入口，不在本回顾实现修复）；流程再审视报告为单份 dated 文档，含四节与「断言—证据」映射表，可行性判断取封闭四值 `viable` / `viable-with-conditions` / `not-viable` / `not_evaluated` 并附判据；未触发分支显式标 `not-triggered` + 原因（FR-013、FR-014、SC-006、SC-007 同步）。
- Q: 并发回顾的切分键、稳定归并键、冲突裁决规则与并发读数/串行原因码来源如何固定？ → A: 默认切分键为效率维度 `D1`–`D8`，单维度超槽位预算时按 spec 切片再分；稳定键语法 `<spec-dir-name>#<mechanism-id>`（`M-<两位以上序号>` 按来源 spec 宣称文档顺序分配）；归并按稳定键排序且与完成顺序无关；冲突按有序优先序裁定（① 可重读/复算且与当前状态一致的指针 ② 一手所有者声明优先于派生 ③ 同一指针较晚 as-of 快照 ④ 均不成立则保留两条并 fast-fail 上抛）；并发读数与串行原因码只按指针复用既有 owner（`effective-concurrency.yaml`、`serial-reason.yaml`），不另立第二套度量（FR-016、SC-009 同步）。

