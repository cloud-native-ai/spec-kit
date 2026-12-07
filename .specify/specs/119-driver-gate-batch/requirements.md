# Requirements Specification: Driver Gate Batch — 驱动门批（条款形态、TDD 切段、验证器判死、预算序列、复发计数）

**Requirement Branch**: `119-driver-gate-batch`  
**Created**: 2026-11-30  
**Status**: Draft  
**Flow Class**: execution
**Flow Type**: -
**Input**: User description: "driver 门批：①plan 阶段增加 clause-form 检查（pre-analyze 消费 clause_extract；以 advisory 起步并给具名升级条件）；②TDD-heavy 分段在测试/实现边界切包（dispatch-recipes）；③验证器派发的墙钟与无进展判死（stage-prompts；停线而非杀进程）；④budget slot 作为序列记录（efficiency-model + loop-state writer）；⑤checkpoint 观察的 recurrence counter（checkpoint-protocol）。来源：039 REC-068-01/03、050 REC-080-04、054 REC-084-14、056 REC-086-C1。稳定优先：除 ② 为文档外均为加法读数；③ 不得引入自动 kill；逐项须有证据与测试。"

## Related Feature *(mandatory)*

**Feature ID**: 119  
**Feature Name**: Driver Gate Batch（驱动门批）

## Overview

本特性把 SDD 循环驱动（sdd-loop-driver）在近期多条特性线上反复出现、但各自因证据不足或需要复发起步而延期的**五个门级摩擦**收敛为一批可验收的驱动义务。五个来源均为既有评审的具名建议，114 特性线的自省表已逐项记录延期理由；本特性只在其延期理由被解除或按「advisory 起步 + 具名升级」重新裁决后落地，不重新发明机制。

| 证据锚 | 事实 | 本特性落点 |
|---|---|---|
| `.specify/specs/068-exec-quant-feedback-channel/review.md` §3 F1（REC-068-01） | plan 阶段门对 `md-none` / 零条款契约没有形态检查，条款语法错配到 tasks 阶段才以 ANOMALY 暴露 | 门①（FR-001…FR-005） |
| `.specify/specs/068-exec-quant-feedback-channel/review.md` §3 F3（REC-068-03） | TDD 重段耗尽回合预算；阶段级常数连续两次上调（120→400→500）仍未收敛 | 门②（FR-006…FR-008） |
| `.specify/specs/080-humanize-run-output/review.md` §3 F5（REC-080-04） | 验证器派发在 71 分钟静默挂起（83 个 stream event 无 verdict），无超时、无无进展检测 | 门③（FR-009…FR-013） |
| `.specify/specs/084-harness-triple-structure/review.md` §3 N8（REC-084-14） | 预算记录的机器面（`test_budget_after_baseline`）声称的预算与后续授权及事实相反 | 门④（FR-014…FR-017） |
| `.specify/specs/086-efficient-test-execution/review.md` §3 F5（REC-086-C1） | 跨波复发的过程缺陷每次都被重新发现并路由到评审，没有复发计数 | 门⑤（FR-018…FR-020） |
| `.specify/specs/114-driver-stability-hardening/test-evidence/introspection-coverage.md` § Deferred | 039 REC-068-01/03、050 REC-080-04、054 REC-084-14、056 REC-086-C1 五项均具名延期（证据不足 / 需复发起步 / 属他者 owner） | 本特性逐项解除或改形落地 |

**稳定优先口径（本特性的实现姿态）**：五个门项中，② 是纯文档改动；①③④⑤ 是加法读数与加法记录（新 advisory、新判死读数、新序列字段、新计数字段），不改变阶段序列、完成哨兵字面量、watcher 判定与退出码、重试与卡死处置、分解与快车道语义、预算槽位封闭集与既有检查的严重度。③ 明确不引入自动 kill。

## Assumptions & Decisions *(adjudicated here, not asked)*

- **A-01 门① 以 advisory 起步**：不沿用 REC-068-01 的「即 error」形态。理由：114 自省表的延期理由（复发起步证据仍薄）未被推翻；本特性改用「advisory + 具名升级条件」。具名条件为 E1 `recurrence-two-lines`（同一 clause-form advisory 在本特性落地后连续两条 SDD 线复现）与 E2 `downstream-anomaly-attribution`（后续阶段 ANOMALY 或门失败被归因到已发出的 clause-form advisory）。任一条件成立时，由一次具名后续变更把该检查升级为 blocking；本特性 MUST NOT 自动升级。advisory 是已决形态（error 为被拒替代，见 Out of Scope），不是暂取；E1 以 SDD 线为单位计数，同一条线内 plan/tasks 各发射一次只计该线 1 次；E1 的「同一 advisory」身份 = 同一缺口类别（namespace 读取缺口 / 无条款形态 / 零可抽取条款），跨线按类别比较、不要求同一路径；E2 的归因者 = 后续 ANOMALY 或门失败记录的作者，该记录 MUST 显式引用已发出的 `clause-form` advisory（路径 + 消息摘录）方可计数。
- **A-02 门① 的形态读取器**：以 `clause_extract.form_of()` 为唯一形态判定实现（Program-First；不新写第二套语法）。现有 gate 的 `CLAUSE_ID` 接受 `[A-Z]{2,4}-\d{2}` 等遗留前缀，而 `clause_extract` 仅识别 `C-\d+`：于是对 Markdown 契约会出现「`form_of()` 读作 `md-none`、文件却含遗留前缀条款记号、抽取为 0」的组合，该组合必须单独命名为 namespace 读取缺口，不得误报为「无条款形态」；判别谓词见 FR-003 / C-107——gate 侧对遗留前缀的记号扫描只是缺口探针，不是第二套形态判定。非 `C-` 命名空间的迁移属 REC-080-03 的 owner，本特性不接管。
- **A-03 门③ 的 fallback 字面量**：回退基础短语为 [[STR-002]] `validated: direct re-read`；该短语的规范 owner 是 `skills/internal/analyze-artifacts/references/validation-and-report.md` § 5.5（评审侧 `skills/internal/review-sdd-process/SKILL.md` § 5 为同形引用）。两处 owner 的括注只覆盖 `subagent unavailable`（且以「连续两次派发失败」为条件），没有开放原因槽；本特性**不声称** owner 括注承载判死原因——驱动只引用基础短语，判死原因（`wall-clock` / `no-progress`）记录在该次派发的驱动自有记录（`row_type: verifier-dispatch` 行的 `cause` 字段，C-306）；两处 owner 保持只读、本特性不修订。
- **A-04 门③ 的判定层与停线语义**：墙钟与无进展判死只作用于**验证器子派发**这一层；不进入 watcher 的 verdict/退出码，也不改变阶段 deadline 与重试上限（取值归 § U5 owner，本特性不复述数值）。判死后直接进入既有 U5 **停环动作**（状态脊 `stalled` + 四要素上送件；`Registry blocked` 是 closure 判定的落点状态、不属 U5 停环动作，本特性不新增该转态），**不消耗阶段重试计数**，U5 步骤 1–2 对既有终止判定的重试路由不变；进程**不杀**，自动 TIMEOUT 停仍要求显式用户裁定这一既有边界不被本特性改写。两项判死读数以既有「阶段增补读数（114）」同形的新增段落写入 `stage-prompts.md` § Independent Verification（既有四条件不变）；每次派发读数与按阶段的 fallback 率落该阶段 U4 阶段记录，状态脊沿用既有字段集（不新增监听字段）。
- **A-05 门④ 的写入面**：来源建议把 writer 放在 `loop-state.py`，但该引擎被钉为只读快照（`SKILL.md` 硬性要求 + `tests/contract/test_loop_state_contract.py`）。稳定优先约束下的唯一一致读法是：序列写入仍落在既有预算记录写入面（阶段提示词），`loop-state.py` 保持只读，至多只读地暴露最新授权；不得为序列给引擎新增写动作。本特性取「至多」的零改动读法：不新增只读暴露，审计直接读取既有预算记录，`loop-state.py` 与其只读契约测试逐字节不变。
- **A-06 门⑤ 的观察载体**：`checkpoint-protocol.md` 目前并未定义 `observations:` 字段，086 各检查点里的 `- observations:` 是未获协议承认的自由文本。本特性在协议 owner 中正式定义观察条目形态与 `recurrence:` 计数；缺字段的遗留检查点按 recurrence=1 读取，不重写历史检查点。计数范围缺省为该线自身的检查点序列（每条线从 1 起算）；跨线复发可作为证据引用，但不自动累计。
- **A-07 来源行号**：输入中的 039/050/054/056 指 114 自省表 `introspection-coverage.md` 的来源列编号；评审报告段落是建议内容的权威路径，寄存器行为指针。
- **A-08 无人值守自裁决**：本阶段按派发纪律自行裁决并记录假设，未向用户提问；`[NEEDS CLARIFICATION]` 计数为 0。
- **A-09 来源目标路径的现状修正**：REC-068-03 指向的预算 owner 文件已被特性 085 删除，本特性以现行阶段角色族为预算 owner，不恢复已删文件；REC-080-04 所称「验证器派发 helper」在 `stage-prompts.md` 中并无同名 helper，规则落在 § Independent Verification；镜像以 `sync-mirrors.py` 的平铺映射（`.specify/skills/sdd-loop-driver/`）为准。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - plan 尾即点名契约条款形态缺口，不再漏到 tasks 阶段 (Priority: P1)

驱动在 plan 阶段 U4 运行 `pre-analyze-check.py --stage plan` 时，对 `contracts/*` 逐文件读取条款形态：`md-none` 或零可抽取条款会得到一条点名文件、形态与条款数的 `clause-form` advisory；阶段判定仍为 `pass`，但缺口在产生它的阶段被看见。

**Why this priority**: 068 F1 显示同一类错配会在下一阶段变成 ANOMALY 并引发整表 id 重写；这是最早、最便宜的发现点。证据仍薄则先 advisory，避免制造新的假红。

**Independent Test**: 用 seeded fixture（一份 `form=md-none` 无条款记号的契约 + 一份 `form_of()` 读作 `md-none`、含遗留 `[A-Z]{2,4}-\d{2}` 前缀条款记号且抽取为 0 的契约）运行 `--stage plan`：两条 advisory 分别点名文件/形态/条款数，decision 仍为 `pass` 且 exit 0；干净规格不产生该 advisory。

**Acceptance Scenarios**:

1. **Given** 一个 plan 阶段规格的 `contracts/` 中含 `md-none` 文件，**When** `pre-analyze-check.py --stage plan` 运行，**Then** 输出一条 `clause-form` advisory，点名路径、`form=md-none` 与条款数，且 decision 仍为 `pass`。
2. **Given** 同一规格以 `--strict` 运行，**Then** 该 advisory 仍不阻挡（decision `pass`、exit 0），且既有 `missing-path` 的 `--strict` 升级行为不变。
3. **Given** 一份 `form_of()` 读作 `md-none`、含遗留 `[A-Z]{2,4}-\d{2}` 前缀条款记号且抽取为 0 的契约，**Then** advisory 将其命名为 namespace 读取缺口并指向其 owner，MUST NOT 报成「无条款形态」。
4. **Given** 同一规格随后在 tasks 阶段被预检，**Then** 同一缺陷契约在 tasks 阶段再次各产生一条 `clause-form` advisory（阶段独立发射、不抑制），decision 仍为 `pass`；E1 的线级计数按 A-01 仍只计该线 1 次。

---

### User Story 2 - 验证器派发挂起被墙钟与无进展判死，停线而不杀进程 (Priority: P1)

驱动在 U4 派发验证器子代理时，每次派发携带声明的墙钟上限与「连续 N 个事件无 verdict」判死读数；任一触发即判本次派发死亡，直接进入 U5 停环动作（不消耗阶段重试）并自动落 `validated: direct re-read`，同时记录 fallback 率。进程不被杀死。

**Why this priority**: 080 F5 的 71 分钟静默说明没有判死机制时，无人值守线会把一次挂起变成一次长静默；而停线与不杀是仓库既有的安全边界，二者必须同时成立。

**Independent Test**: 用模拟验证器事件流（超过墙钟，或连续 N 个事件无 verdict）驱动判死路径：§ Independent Verification 段落声明 U5 停环动作（状态脊 `stalled` + 四要素上送件）、不消耗阶段重试与 no-kill/terminate 禁令，测试断言该声明在场；种子流推导 fallback 基础短语/原因与可复算 fallback 率；包含性测试按 SC-003 钉死的判定单位（发信号形态调用）证明驱动参考未引入任何 kill/terminate 调用面。

**Acceptance Scenarios**:

1. **Given** 一次验证器派发超过声明的墙钟上限，**When** 驱动求值该派发，**Then** 该次派发判死，线按 U5 停环动作（状态脊 `stalled` + 四要素上送件）停下且不消耗阶段重试，且未向进程发出任何 kill/terminate 信号。
2. **Given** 验证器事件流自上次 verdict 起连续 N 个事件仍无 verdict，**Then** 同一判死生效，fallback 记录 `validated: direct re-read` 与原因（wall-clock 或 no-progress）。
3. **Given** 某阶段没有任何验证器派发，**Then** fallback 率记为 `not_evaluated`，不得写成 0 或估计值。

---

### User Story 3 - TDD 重段在测试/实现边界切包，段预算按实测定尺 (Priority: P2)

驱动参考文档在「阶段子代理预算与分段」中新增一条切段规则：TDD 重的阶段把包边界放在「测试写作」与「实现+转绿」之间，并按任务行 × 实测回合数为每段定预算，而不是再次上调阶段级常数。

**Why this priority**: 068 F3 的两次上调未收敛说明常数路线已失效；纯文档改动成本最低，但需与既有包边界、TDD 顺序 owner 和预算常数 owner 保持一致。

**Independent Test**: 结构契约测试抽取「阶段子代理预算与分段」节：断言新规则只在该节出现、阶段级常数与包边界字面量保持不变、TDD 顺序以指针引用既有 owner；源与镜像同步且字节一致。

**Acceptance Scenarios**:

1. **Given** `dispatch-recipes.md`，**When** 结构契约测试读取预算与分段节，**Then** 新切段规则存在且只在该节出现，并只以指针引用 TDD 顺序 owner。
2. **Given** 仓库，**Then** 阶段级 `run-turn-budget` 常数、包边界 owner 与既有守卫边界不变；② 无脚本与 agent 模板改动。

---

### User Story 4 - 预算授权成为序列，审计读最新一条 (Priority: P2)

测试预算记录携带有序的授权序列：每条授权有自己的日期、范围与槽位集；后一次授权追加而不是只写在散文里；审计按最新一条判定「本线是否守住预算」。

**Why this priority**: 084 N8 的机器面与事实相反，会让后续审计和评审得到相反答案；改为序列是最小可判定的修复面。

**Independent Test**: 用两份不同范围授权的 fixture 运行审计：判定依据是最新授权；遗留单值记录作为一条隐式授权读取且裁决不变；缺字段的畸形成员被点名。

**Acceptance Scenarios**:

1. **Given** 基线之后预算被放宽，**When** 追加一条新授权，**Then** 审计按最新授权判定，且遗留单值字段不再声称比最新授权更窄的预算。
2. **Given** 只有遗留单值记录，**Then** 审计将其读作一条隐式授权，遗留 fixture 的裁决不变。
3. **Given** 一条缺日期、范围或槽位集的授权成员，**Then** 审计按成员点名违规，不静默忽略，不回退到更窄的前一条。

---

### User Story 5 - 复发观察带计数，达到两次必须晋升或显式搁置 (Priority: P2)

检查点协议为观察条目定义必填的 `recurrence:` 计数；同一观察在本线第二次出现时计数为 2，驱动必须把它晋升为具名驱动变更或显式搁置，并记录处置。

**Why this priority**: 086 F5 的跨波复发每次都被重新发现；计数把「再次见到」变成必须处置的状态，而不是又一条自由文本。

**Independent Test**: 用同一观察出现在两个检查点的 fixture：第二条的 recurrence=2 且必须带处置；遗留无计数字段读取为 1；协议五段结构与回滚测试保持绿色。

**Acceptance Scenarios**:

1. **Given** 同一观察在本线第二次出现在检查点中，**When** 第二个检查点写入，**Then** 其 `recurrence:` 为 2，且条目带 `promoted`（具名变更）或 `parked`（显式搁置）处置。
2. **Given** 一个无 `recurrence:` 的遗留检查点，**Then** 读取为 recurrence=1，不要求处置，历史文件不被重写。
3. **Given** recurrence ≥ 2 却无处置，**Then** 下一次 U4 按检查点协议报违规并点名该观察。

### Edge Cases

- **① contracts 目录不存在或为空**：不产生 `clause-form` advisory；`--stage requirements` 不扫描 contracts。
- **① 非 `.md` 契约文件**（YAML/OpenAPI）：按 `clause_extract` 既有 `yaml-openapi` / `yaml-assertions` 形态读取；仅当返回 `md-none` 或零可抽取条款时告警。
- **① 不可读契约文件**：沿用 gate 既有输入错误语义（exit 2），不得降级成 advisory。
- **① 纯索引类 `contracts/*.md`（本就无条款）**：advisory 会点名；作者可用既有 `--waive CHECK:path:line` 逐行豁免，waived 计入摘要，不新增豁免通道。
- **② 非 TDD 阶段或无测试写作任务**：切段规则 no-op，不强制拆分。
- **② 包边界两处既有上限不一致**（文档 ~10/≤16 与 WG-09 ≤8）：以更严格的既有 owner 为准，新规则不复制数字。
- **③ 验证器恰在墙钟边界返回 verdict**：以先到者为序；已拿到 verdict 的派发不判死。
- **③ 验证器进程已退出但无 verdict**：按无进展/无 verdict 判死，仍不杀进程（已退出则无可杀）。
- **③ 一个阶段内多次验证器派发**：fallback 率按阶段计（判死并回退的派发数 / 该阶段验证器派发总数）；分母为零记 `not_evaluated`。
- **③ 宿主无法派发子代理**：沿用既有 `driver-u4` / `host-no-subagent` 路径，不触发本判死。
- **④ 只有遗留单值字段**：读作一条隐式授权；不得因缺少序列而判缺失。
- **④ 两条授权 seq 相同或倒序**：按畸形成员点名；latest 由严格递增的 seq 决定，不按时间戳猜测。
- **④ 最新授权比遗留字段更宽**：遗留字段不得继续声称更窄预算；要么由最新条目派生，要么标记为遗留并给出派生指针。
- **⑤ 观察无框架位置或无可归一化陈述**：不能建立身份即不计入复发；条目本身按畸形报告。
- **⑤ 同一观察跨线出现**：可在证据中引用，但不自动累计；每条线从 1 起算。
- **⑤ 已有检查点含自由文本 `observations:`**：读取为 recurrence=1，不重写历史文件。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `pre-analyze-check.py` MUST 在 `--stage` 为 `plan` 或 `tasks` 时，对 `contracts/` 下每个契约文件调用 `clause_extract.form_of()` 读取条款形态与可抽取条款数；对 `form=md-none` 或零可抽取条款的文件输出一条点名文件路径、形态与条款数的 `clause-form` 发现（检查名 [[STR-001]]）。`--stage requirements` 及更早阶段 MUST NOT 扫描 contracts。
- **FR-002**: `clause-form` 发现 MUST 为 advisory：不改变阶段 decision（保持 `pass`）、不改变退出码（无 error 时 0），且在 `--strict` 下仍不阻挡；其唯一升级路径是 FR-005 的具名条件。该 advisory MUST 可经既有 `--waive CHECK:path:line` 逐行豁免，waived 计入既有摘要，MUST NOT 新增豁免通道。
- **FR-003**: 当契约文件被 `clause_extract.form_of()` 读作 `md-none`、条款抽取数为 0，且文件含有遗留 `[A-Z]{2,4}-\d{2}` 形态的非 `C-` 命名空间条款定义记号时，`clause-form` 发现 MUST 将其命名为 namespace 读取缺口、点名观察到的前缀并指向该命名空间的 owner（`REC-080-03`）；MUST NOT 将其报成「无条款形态」。判别谓词与 C-107 一致；gate 侧对该遗留前缀的记号扫描只是缺口探针，不构成 A-02 之外的形态判定。非 `C-` 命名空间的迁移/归一化不在本特性范围内。
- **FR-004**: 检查名 MUST 在 `shared/declarations/facts/driver-gate-roster.yaml` 的封闭检查集中声明一次；代码与测试 MUST 引用该声明，MUST NOT 在第二处硬编码检查名或严重度。
- **FR-005**: 两个具名升级条件 MUST 记录在门禁规则的 owner（`efficiency-model.md` §6 或 roster 声明的同等单一 owner）中：E1 `recurrence-two-lines` 与 E2 `downstream-anomaly-attribution`（定义见 A-01）；advisory 消息 MUST 指向该 owner 段落。本特性 MUST NOT 自动执行升级；升级只能由一次具名后续变更完成。
- **FR-006**: `dispatch-recipes.md` §「阶段子代理预算与分段」 MUST 新增一条切段规则：TDD 重的阶段把包边界放在「测试写作」与「实现+转绿」之间，并按任务行 × 实测回合数为每段定 `run-turn-budget`，替代再次上调阶段级常数。该规则 MUST 以指针引用 TDD 顺序 owner（宪法 §IV 与 implement 技能），MUST NOT 复述或重排 TDD 阶段顺序。
- **FR-007**: 门② MUST 为纯文档改动：MUST NOT 改变阶段级 `run-turn-budget` 常数、包边界 owner（含 WG-09 的更严格上限）、阶段序列、完成哨兵、重试/卡死处置、分解与快车道语义；MUST NOT 改动脚本或 agent 模板。
- **FR-008**: 门② MUST 由结构契约测试验证：测试抽取 `dispatch-recipes.md` 的预算与分段节，断言新规则只在该节出现、既有常数与包边界字面量不变；源与 `.specify` 镜像 MUST 同步且字节一致。
- **FR-009**: 验证器派发层（`stage-prompts.md` § Independent Verification） MUST 声明两项判死读数：单次派发的墙钟上限（取值落在 10–15 分钟，精确值在 owner 声明一次）与「连续 N 个验证器事件无 verdict」（N 为正整数，在 owner 声明一次，缺省值的单一 owner 是该声明）。「验证器事件」的单位、verdict 事件的定义、事件流的来源与该次派发墙钟的起点 MUST 由同一 owner 段落一并声明一次（本 FR 不复述其定义）。两项只作用于验证器子派发。
- **FR-010**: 墙钟到期或连续 N 个事件无 verdict 时，驱动 MUST 判该次派发死亡，并直接进入既有 U5 停环动作（状态脊 `stalled`、四要素上送件；其余处置归 § U5 owner，本 FR 不复述、不新增 Registry 转态）；该停线 MUST NOT 消耗阶段重试计数，U5 步骤 1–2 对既有终止判定（`ANOMALY` / `FAILED` / `DEAD` / `NO_SIGNAL` / `INCOMPLETE` / `TIMEOUT` / `RUNNING`）的重试路由逐字不变；MUST NOT 向验证器进程发出任何 kill/terminate 信号；MUST NOT 改变 watcher 的 verdict/退出码，也 MUST NOT 改变阶段 deadline 与重试上限。
- **FR-011**: 判死后验证结果 MUST 回退为直接重读（由 U4 执行者在该次判死处置内、停线上送之前完成），并记录回退基础短语 [[STR-002]]（规范 owner：`skills/internal/analyze-artifacts/references/validation-and-report.md` § 5.5，驱动只引用不复述其括注）；判死原因（wall-clock / no-progress）与该次派发的证据指针 MUST 记录在驱动自有的派发记录行（`row_type: verifier-dispatch`，C-306），MUST NOT 声称由上述 owner 的括注承载。
- **FR-012**: 驱动 MUST 按**阶段**记录 fallback 率（判死并回退的验证器派发数 / 该阶段验证器派发总数），载体为该阶段 U4 阶段记录；线级读数如需引用，由各阶段记录复算聚合，MUST NOT 另设载体。分母为零时 MUST 记字面量 `not_evaluated`，MUST NOT 写 0 或估计值；该读数 MUST 可从阶段记录复算。
- **FR-013**: 无进展判死 MUST 只消费验证器子派发自身的 verdict 事件流；MUST NOT 把它提升为 watcher 的判定输入，也 MUST NOT 把它改写为阶段级 stream 增长规则（watch-model 的「进度不参与判定」不变量保持不变）。
- **FR-014**: 测试预算记录 MUST 以有序序列承载预算授权（[[STR-004]]）：每条授权携带日期、授权范围（测试选择面，记为 `scope.selection`）、槽位集（顶层 `slots`，唯一槽位集）与来源（`source`）；序列为追加式，最新一条 = 序列号严格递增后的最大者，MUST NOT 以时间戳猜测最新。遗留单值字段（`test_budget_after_baseline`）MUST NOT 声称比最新授权更窄的预算：或由最新条目派生，或标记为遗留并给出派生指针。
- **FR-015**: `audit-test-budget.py` MUST 按最新授权判定预算合规；当记录中没有授权序列时，MUST 把遗留记录读作一条隐式授权，且遗留 fixture 的既有裁决不变。
- **FR-016**: 缺日期、范围（或 `scope.selection` 为空）、槽位集或来源（`source`）的授权成员 MUST 被审计按成员点名违规；MUST NOT 静默忽略，也 MUST NOT 回退到更窄的前一条授权。
- **FR-017**: 授权序列 MUST 落在既有测试预算围栏 / 状态脊内：MUST NOT 新增存储、台账或封闭槽位集之外的 slot 值；写入面仍是既有预算记录写入面（阶段提示词）；`loop-state.py` MUST 保持只读（不新增写动作），至多只读暴露最新授权。
- **FR-018**: `checkpoint-protocol.md` MUST 定义检查点观察条目形态，并含必填的 `recurrence:` 计数字段（[[STR-003]]，整数 ≥1）与「同一观察」的身份规则（归一化陈述 + 框架位置，在 owner 声明一次）；缺该字段的遗留检查点 MUST 读取为 recurrence=1，历史文件不被重写。观察条目无法建立身份（缺框架位置或无可归一化陈述）时 MUST NOT 计入复发，且该条目 MUST 由下一次 U4 检查点步骤按畸形条目报告（报告行形态与 FR-019 的违规报告行一致）。
- **FR-019**: 当同一观察在本线检查点序列中的 recurrence 达到 2 或以上时，驱动 MUST 将其晋升为具名驱动变更（在 `register.md` 登记一行 id，该行的「一行含义」点名 owner 与目标；新铸 id 沿用 `<PREFIX>-<feature>-NN` 形态，例如 `REC-119-NN`）或显式搁置（既有搁置存储 + 状态），并把处置记录在该观察条目中。处置有效性谓词：`promoted <id>` 的 id MUST 解析到 `register.md` 现有行，`parked <todo 路径>` 的路径 MUST 存在于 `.specify/todo/`，`none` 只在 recurrence=1 时合法。recurrence ≥ 2 却无有效处置的条目 MUST 由下一次 U4 检查点步骤（检查点协议的新增节）检测，并以点名该观察的报告行呈现；该报告行为 advisory 形态，MUST NOT 阻断阶段推进或改变既有哨兵判定。MUST NOT 让它继续作为未处置的新观察存在。
- **FR-020**: 晋升与搁置 MUST 复用既有机制（`register.md` 的具名变更/决策记录；`.specify/todo/` 的搁置存储）；MUST NOT 新增存储、调度器或第二台账。检查点协议既有五段结构与回滚语义 MUST 保持不变；`SKILL.md` MUST NOT 被编辑——其过时「四步」措辞的修复留在 Out of Scope，本特性不声称其已是指针形态。
- **FR-021**: 稳定性边界：本特性 MUST NOT 改变阶段序列、完成哨兵字面量、watcher 判定与退出码、重试与卡死处置、分解与快车道语义、预算槽位封闭集，以及既有检查的严重度。包含性 MUST 以特性起始提交与冻结的名字级测试基线为参照；允许差异集 MUST 由被编辑的 owner 面（被编辑的驱动参考、`pre-analyze-check.py`、`audit-test-budget.py`、roster 声明）机械导出并用漂移断言钉住；集合之外，具名守卫套件的测试文件（按路径枚举于 `contracts/stability-containment.contract.md` C-603，单一 owner）MUST 与基线逐字节一致。
- **FR-022**: 五个门项 MUST 各有至少一条自动化测试/证据行：① 单元/契约 fixture；② 结构文档测试；③ 模拟验证器事件流的 fixture + 契约测试；④ 审计单元测试与 fixture；⑤ 契约测试 + 集成 fixture。所有测试 MUST 经 `scripts/bash/run-tests.sh` 运行并用名字级基线比较。

### Key Entities *(include if requirement involves data)*

- **Clause-form 发现**：一次契约形态检查的结果；属性为契约路径、读出的形态、可抽取条款数、是否为 namespace 读取缺口（判别谓词见 FR-003）；严重度固定为 advisory。
- **验证器派发尝试**：一次验证器子派发的读数；属性为请求的墙钟上限、实际经过时间、自上次 verdict 起的事件数、判死原因、fallback 字面量、证据指针；汇入 fallback 率的分子/分母。
- **预算授权条目**：测试预算序列的一员；属性为序列号、授权日期、授权范围（`scope.selection`）、唯一槽位集（顶层 `slots`）、来源；最新一条是审计的判定依据。
- **检查点观察条目**：检查点中的一条观察；属性为陈述、框架位置、身份键（由归一化陈述 + 框架位置派生）、recurrence 计数、处置（promoted / parked / none；有效性谓词见 FR-019）与证据指针。
- **具名升级条件**：门① 的两个条件标识 E1 `recurrence-two-lines` 与 E2 `downstream-anomaly-attribution`（身份与归因规则见 A-01）；触发后由具名后续变更执行升级。

### Runtime Stack & Dependency Ownership

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython ≥3.8 标准库（`pre-analyze-check.py`、`audit-test-budget.py`、`loop-state.py` 只读路径） | signed-contract | CPython 上游（本仓只消费） | `pyproject.toml` 既有 `requires-python`；零新增第三方依赖 | `pyproject.toml` | 新增/受影响脚本与测试在 ≥3.8 解释器上经唯一测试入口通过；新增第三方 import 为零 | FR-001, FR-002, FR-003, FR-004, FR-005, FR-014, FR-015, FR-016, FR-017 | EP-001 |
| RS-002 | `clause_extract.py`（条款形态判定的唯一实现） | signed-contract | `shared/definitions/contract-clause-definitions.md`（形态规则 owner；本仓只消费） | 既有文件与形态集；不新写第二套语法 | `scripts/python/clause_extract.py` | 形态判定的所有 fixture 只调用该实现；第二份判定器为零 | FR-001, FR-003 | EP-002 |
| RS-003 | POSIX `bash`（runner；watcher 判定不改） | signed-contract | bash 上游 / 运行环境（本仓只消费） | 不新增版本下限；门③ 不改 watcher 判定与退出码 | `scripts/bash/run-tests.sh` | 所有测试经该入口运行；watcher 契约测试相对冻结基线零新增失败名 | FR-010, FR-013, FR-022 | EP-003 |
| RS-004 | `pytest` 测试运行器（唯一入口） | signed-contract | pytest 上游（本仓只消费） | `pyproject.toml` 既有声明；零新增依赖 | `scripts/bash/run-tests.sh` | 新增 fixture/契约测试经该入口运行，失败名相对冻结基线零新增 | FR-022 | EP-004 |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 在 plan 阶段的 fixture 中，`md-none` 契约与「读作 `md-none`、含遗留前缀条款记号且抽取为 0」的遗留命名空间契约各产生一条点名文件/形态/条款数的 `clause-form` advisory；同一规格在 tasks 阶段再次预检时同一缺陷契约再次各产生一条（阶段独立重发、不抑制）；decision 保持 `pass`、exit 0；`--strict` 下同样不阻挡；干净契约零 advisory。 — **Path**: final
- **SC-002**: 两个具名升级条件（E1 / E2）在门禁 owner 中可读到，advisory 消息指向该段落；本特性运行中未发生自动升级（decision 与 exit 码的证据与 SC-001 相同）。 — **Path**: supporting
- **SC-003**: 模拟验证器事件流的 fixture 中，超过墙钟或连续 N 个事件无 verdict 的派发被判死：§ Independent Verification 段落声明 U5 停环动作（状态脊 `stalled` + 四要素上送件指针、不消耗阶段重试）并显式携带 no-kill/terminate 禁令，测试断言该声明在场；种子流推导出回退基础短语 [[STR-002]] 与原因、以及可复算的 fallback 率（零分母为 `not_evaluated`）；驱动参考中无任何 kill/terminate 调用面（包含性断言；判定单位：调用面 = 发信号形态调用——`kill` 带非 0 信号、SIGKILL/SIGTERM 记号、`terminate()` 调用；扫描语料为 `skills/external/sdd-loop-driver/references/` 下全部参考文件；语料中已有的 `kill -0` 存活探针（信号 0，不发出信号）与禁令句本身显式排除；阴性对照证明扫描器可红）。 — **Path**: final
- **SC-004**: 预算序列 fixture 中，两条不同范围的授权以严格递增 seq 追加，审计按最新一条判定；遗留单值 fixture 的裁决与改前一致；畸形成员被点名；`loop-state.py` 只读契约测试保持绿色。 — **Path**: supporting
- **SC-005**: 检查点 fixture 中，同一观察在第二个检查点得到 recurrence=2 并要求 `promoted` 或 `parked` 处置；无计数字段的遗留检查点读取为 1；协议五段结构与回滚测试保持绿色。 — **Path**: supporting
- **SC-006**: TDD 切段规则只出现在 `dispatch-recipes.md` 的预算与分段节，阶段级预算常数、包边界 owner 与既有守卫边界不变；② 的脚本与 agent 模板零改动。 — **Path**: supporting
- **SC-007**: 五个门项各至少一条自动化测试/证据行存在且经 `scripts/bash/run-tests.sh` 通过；新增/受影响测试的失败名相对冻结基线零新增。 — **Path**: supporting
- **SC-008**: 稳定性包含性可判定：以特性起始提交 `1d6a6a8e9` 与冻结的失败名基线为参照，允许差异集由被编辑 owner 面机械导出并有漂移断言；集合之外，七项具名守卫套件的测试文件（按路径枚举于 `contracts/stability-containment.contract.md` C-603，单一 owner）与基线逐字节一致；两位 fresh-context 只读复核者各自按同一包含性声明复现同一 verdict，记录落在 `test-evidence/containment-review.txt`，分歧即阻断闭合直至对账。 — **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: `tests/unit/test_pre_analyze_clause_form.py`（新文件：md-none / 遗留命名空间 / 干净契约 / requirements 不扫描 / 不可读 fixture 用例）与 `tests/unit/test_pre_analyze_check.py`（既有 fixture 的计数适配）的 stdout/exit 码；经 `scripts/bash/run-tests.sh` 运行并保存 `--names-out` 读数。
- **SC-002 Source**: 门禁 owner 文本的结构断言（条件标识在场、advisory 消息指向该段）与 SC-001 的 decision/exit 读数。
- **SC-003 Source**: 模拟验证器事件流的 fixture 测试输出（原因与比率算术）、§ Independent Verification 段落的 U5 停环声明/不消耗重试/no-kill 禁令的记号断言记录、包含性断言记录（信号形态零命中 + `kill -0`/禁令句排除 + 阴性对照）、派发行 `fallback` 与 `cause` 字段断言。
- **SC-004 Source**: `tests/unit/test_audit_budget_authorizations.py` 新增序列用例与 fixture 输出（具名守卫 `tests/unit/test_audit_test_budget.py` 逐字节不变）；`tests/contract/test_loop_state_contract.py` 的只读断言。
- **SC-005 Source**: `tests/contract/test_checkpoint_protocol.py` 与新增集成 fixture 的检查点文件/断言输出。
- **SC-006 Source**: 结构契约测试对 `dispatch-recipes.md` 的抽取输出；`git diff --stat` 证明 ② 无脚本/agent 模板改动。
- **SC-007 Source**: runner 的失败名清单与 `test-evidence/` 下保存的运行记录。
- **SC-008 Source**: 特性起始提交（`1d6a6a8e9`）与冻结基线文件；允许差异集的派生输出与漂移断言；具名守卫测试文件的字节比较记录。

## Shared Strings

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `clause-form` | FR-001, roster declaration, unit/contract fixtures |
| `STR-002` | `validated: direct re-read` | FR-011, fallback contract tests |
| `STR-003` | `recurrence:` | FR-018, checkpoint protocol tests/templates |
| `STR-004` | `authorizations` | FR-014, audit fixtures/tests |

**Citation convention**: When an FR, contract, task, or test references one of these strings, write `[[STR-NNN]]` instead of copy-pasting the literal.

## Clarifications

### Session 2026-11-30（requirements；自裁决，无提问）

- Q: 门① 直接按 REC-068-01 升为 error 吗？ → A: 否。维持 114 延期理由，本特性以 advisory 起步并记录两个具名升级条件（A-01 / FR-005）。
- Q: 形态检查用哪套语法？ → A: `clause_extract.form_of()` 为唯一实现；非 `C-` 命名空间造成的零条款单列为 namespace 读取缺口，不误报为无形态（A-02 / FR-003）。
- Q: 门③ 判死后 fallback 用什么字面量？ → A: 复用基础短语 [[STR-002]] `validated: direct re-read`，判死原因（`wall-clock` / `no-progress`）另记于驱动自有的派发行 `cause` 字段；owner 括注只覆盖 `subagent unavailable`、本特性不借用（A-03 / FR-011，analyze 修复轮修订）。
- Q: 判死会杀进程或改 watcher 吗？ → A: 不。直接进入 U5 停环动作、不消耗阶段重试；watcher 判定/退出码与阶段 deadline/重试上限不变（A-04 / FR-010、FR-013）。
- Q: 门④ 的 writer 放 `loop-state.py` 吗？ → A: 不。该引擎只读是钉死边界；序列写入保留在既有写入面，引擎至多只读暴露最新授权（A-05 / FR-017）。
- Q: 门⑤ 是对既有字段加计数吗？ → A: 否，`observations:` 目前不是协议字段；本特性正式定义条目形态与计数，遗留按 1 读取（A-06 / FR-018）。
- Q: 五项之外是否顺手修其他缺口（如 SKILL.md 的「四步 checkpoint」旧述）？ → A: 否，列入 Out of Scope，避免扩大稳定面。

### Session 2026-11-30（clarify；自裁决，无提问）

- Q: `Related Feature` 绑定到哪个 Feature？ → A: 新建独立 Feature 119（Driver Gate Batch），不绑定 114：114 的范围是八项稳定性义务且已 `Ready for Review`；本特性在其自省表中被具名延期（stable-first / 证据不足），并覆盖 114 范围之外的 implement TDD owner、efficiency-model / checkpoint-protocol 与两个检查脚本；114 无同主题兄弟规格（无 bind 先例）。索引新增 119 行（`Draft`）与 `.specify/features/119-driver-gate-batch.md` 详情。
- Q: 门③ 判死后的 fallback 记录采用哪种字面量形态？ → A: 采用基础短语 [[STR-002]] `validated: direct re-read`；判死原因（wall-clock / no-progress）记录在驱动自有派发行的 `cause` 字段，owner 括注只覆盖 `subagent unavailable`、本特性不借用（A-03 / FR-011；analyze 修复轮修订原读法）。
- Q: 门③ 两项判死读数写入 `stage-prompts.md` 的形态？ → A: 以既有「阶段增补读数（114）」同形的新增段落写入 § Independent Verification；既有四条件、watcher 判定/退出码、阶段 deadline 与重试上限不变（A-04 已补注）。
- Q: 每次派发读数与 fallback 率落在哪里？ → A: 每次派发读数落该阶段 U4 阶段记录，fallback 率由这些记录复算（FR-012 既有口径）；U5 停线沿用状态脊既有字段集，不新增监听字段。
- Q: FR-009 的墙钟精确值与 N 在本阶段定值吗？ → A: 不定值。FR-009 已裁定「区间 + owner 单点声明」；仓库无既有先例值（180 分钟阶段超时、120s deadline-grace、宿主窗口超时均为别物；`register.md` REC-080-04 是建议源措辞），具体值由后续阶段在 § Independent Verification 的同一增补段落声明一次。
- Q: 门① 检查名与严重度的单一声明位置？ → A: `shared/declarations/facts/driver-gate-roster.yaml#/statement` 是封闭集 owner（`efficiency-model.md` §6.2 自述「新增/改名以声明为准」，不承载集合所有权）；`clause-form` 与其 advisory 严重度只在 roster 声明一次，代码/测试引用；§6.2 表不加重复行。
- Q: E1 如何计数同一线内 plan 与 tasks 的两次发射？ → A: 以 SDD 线为单位计数，发射次数与阶段次数不重复计数；同一线内 plan/tasks 各发射一次只计 1 次（A-01 已补注）。
- Q: 门④ 的违规严重度与输出面？ → A: 沿用 `audit-test-budget.py` 既有审计模型（违规 = 点名成员的审计失败，exit 1）；不新增 advisory 层、`--strict` 通道或 `--json-out` 形态变更；门① 的新发现沿用 `pre-analyze-check.py` 既有 finding 记录形态。
- Q: 是否为 `loop-state.py` 增加只读暴露？ → A: 不增加（取 FR-017「至多」的零改动读法）；审计直接读取既有预算记录，`loop-state.py` 与 `tests/contract/test_loop_state_contract.py` 逐字节不变。
- Q: 稳定包含性的基线提交取哪个？ → A: 取 SC-008 已记录的 `1d6a6a8e9`；其后的 `21853c016` 等均为 spec-only 提交，测试树与失败名不变；implement 在代码改动前冻结名字级基线并记录实测读数。
- Q: 术语 `recurrence`（复发计数）与既有「阈值晋升」如何区分？ → A: 由 plan wrap-up 经 `glossary-utils.py --action add --origin auto --status proposed` 提议新增「观察复发计数」条目（冲突即停）；确认前以 FR-018 / FR-019 定义为准。

### Session 2026-11-30（analyze 修复轮；自裁决，无提问）

- Q: FR-003 的判别谓词如何解除「形态可识别」与 `md-none` 的互斥？ → A: 谓词 = `form_of()` 读作 `md-none` + 含遗留 `[A-Z]{2,4}-\d{2}` 前缀条款记号 + 抽取为 0；gate 侧前缀探针只是缺口探针，不是第二套形态判定（FR-003 / C-107）。
- Q: 判死是否先走 U5 步骤 1 的重试？ → A: 否。按 US2 / SC-003 / A-04 的「触发即停」，判死直接进入 U5 停环动作、不消耗阶段重试；U5 步骤 1–2 对既有终止判定的重试路由不变（FR-010）。
- Q: 判死原因写入 owner 括注还是驱动自有字段？ → A: 驱动自有派发行 `cause` 字段；两处 owner 保持只读、不修订（A-03 / FR-011）。
- Q: 预算授权的槽位集取哪一套？ → A: 顶层 `slots` 为唯一槽位集；`scope` 只承载非空 `selection`（FR-014 / C-401）。
- Q: SC-003 的证据类别？ → A: 文档类——段落记号断言 + 种子流算术 + 包含性断言；驱动运行期状态脊行为归既有 U5 owner（SC-003）。
- Q: SC-004 的新用例落点？ → A: 新文件 `tests/unit/test_audit_budget_authorizations.py`；具名守卫 `tests/unit/test_audit_test_budget.py` 逐字节不变（SC-004 Source / C-410）。
- Q: fallback 率的记录作用域？ → A: 按阶段（载体为该阶段 U4 记录）；线级由阶段记录复算、不另设载体（FR-012）。
- Q: SC-003 包含性断言以什么为判定单位？ → A: 调用面 = 发信号形态调用（`kill` 非 0 信号 / SIGKILL / SIGTERM / `terminate()`）；扫描语料为 `references/` 下全部驱动参考文件；`kill -0` 存活探针与禁令句本身显式排除；合成阴性对照证明扫描器可红。

## Out of Scope

- 门① 自动升级为 blocking、非 `C-` 命名空间的迁移/归一化（REC-080-03 的 owner）、以及改变既有 `external-clause` / `missing-path` 等检查的语义。
- 门③ 的自动 kill、进程终止、watcher 判定/退出码改动、阶段 deadline 与重试上限改动，以及把无进展判定提升为 watcher 输入。
- 门④ 改动 `loop-state.py` 的只读边界、新增存储/台账、或在封闭槽位集之外新增 slot 值。
- 门⑤ 新增存储/调度器/第二台账、重写历史检查点，或修复既有的 `SKILL.md`「四步 checkpoint」旧述。
- 更改阶段序列、完成哨兵、分解/快车道语义或任何既有守卫阈值；重构预算台账的既有 slot 行。