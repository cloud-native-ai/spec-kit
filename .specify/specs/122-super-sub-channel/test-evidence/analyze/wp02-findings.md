# analyze-wp02 findings — 122-super-sub-channel

- **line / run**: `122-super-sub-channel` / `r20261209T035636Z-122a` · **stage**: `analyze` · **package**: `analyze-wp02` · **attempt**: `wp02-a1-w1`
- **读域**（文件级，互斥）：`plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`
- **口径 owner**：`skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- **严重级**：按 `detection-and-severity.md` § Severity assignment；`propagation_surface` 为首字段（§ Propagation surface governs the cap）
- **确定性裁决（已消费，未语义重评）**：`scripts/python/validate-decision-tensions.py --spec .specify/specs/122-super-sub-channel --json` → `status: ok`，`records: 4`，六个标签（`dtr-anchor` / `dtr-section-missing` / `dtr-record-incomplete` / `dtr-tension-id` / `dtr-rejected-form` / `expected-sacrifice-unmapped`）全部 `pass` / `count 0` / `severity 0`，`channel.high = 0`。本包**不**就 Decision Tension 的结构类缺陷出具 HIGH——该通道值域为 HIGH-or-0 且裁决为 0。F022…F025 是标签域之外的**内容**观察，一律 MEDIUM。
- **读域限制**：`tests/`、`contracts/`、`research.md`、`requirements.md`、`tasks.md`、`shared/`、`skills/`、`scripts/` 均在读域外；F1…F10 声明的 grep 读数**未**在本包复算（复算即以域外文件为判定依据）。相关条目标 `cross-domain`。

## 本包未执行的技能步骤（归并者须知）

1. **§5.5 独立验证波未执行**：该 owner 要求「every CRITICAL and HIGH finding MUST be confirmed by an independent read-only validation subagent」。本包分配**禁止派发子代理**（`MUST NOT 派发子代理`），故验证波不在本包范围。**本文件 4 条 HIGH 全部处于未验证状态**，归并者 MUST 在整合前按 §5.5 派发验证波，或按 §5.5 Subagent-unavailable fallback 标注 `(validated: direct re-read, subagent unavailable)`。
2. **§6 的 ID 形态与本包分配冲突**：该 owner 要求 ID 以**类别首字母**为前缀且「MUST NOT carry a scope-letter prefix or scope numbering」；本包分配强制 `wp02-F<NNN>`（scope 前缀）。本包按分配执行；归并者在整合进 §6 主表时 MUST 重编号为类别首字母形态（`C-nn` / `H-nn` / `I-nn` …），并在 Rerun delta 中保留 `wp02-F<NNN>` ↔ 新 ID 的对照，否则两次运行之间无法匹配。
3. **§6「No file writes」与本包分配冲突**：该 owner 的报告形态禁止写文件；本包分配显式授予唯一写面。本包按分配写入 findings 文件；§6 的合并报告仍由归并者产出。
4. **传播面上限已遵守**：§5.5 规定 `propagation_surface = none` 的行上限为 MEDIUM。本包 7 条 LOW 的 `propagation_surface` 均为 `none`，4 条 HIGH 均为非 `none`，无上限违规行。
5. **§6 的 Coverage Summary / Feature Linkage Summary / Unmapped Tasks / Metrics 槽位未填**：这些槽位依赖 `requirements.md`、`tasks.md` 与 `.specify/features*`（均在读域外），由其它 Worker 或归并者填充。


| severity | 条数 |
|---|---|
| CRITICAL | 0 |
| HIGH | 4 |
| MEDIUM | 20 |
| LOW | 7 |
| **合计** | **31** |

> **ID 连续性说明**：`wp02-F005` 在定稿时弃用，编号未回填，故 ID 序列在 `F004` 与 `F006` 之间有一处空缺；31 条 finding 的 ID 唯一、递增、字典序稳定。

---

## HIGH

### wp02-F001 — `capability_reason` 声明「封闭七值」但表内枚举 8 个值
- **severity**: HIGH
- **propagation_surface**: `计划 → 任务 / 实现`（owner 页通道节的封闭理由域经 C-009 落实现）
- **artifact**: `.specify/specs/122-super-sub-channel/data-model.md:32`（声明）· `:37-45`（表）
- **statement**: 同一制品内，字段说明声明 `capability_reason` 为「封闭七值」，其下的读数↔理由对应表实际枚举 8 个互异值。
- **evidence**: 表 7 行（`:39`…`:45`）中 `:45` 一行并列两个值 `surface-unreadable` / `surface-timeout`；逐值计数 = `cli-not-found`、`no-protocol-surface-declared`、`transport-conflicts-completion-path`、`envelope-requires-port`、`admissible-carrier-declared`、`envelope-unverifiable`、`surface-unreadable`、`surface-timeout` = **8**。声明值 **7**。
- **category**: 内部不一致

### wp02-F002 — E-4 的 `probed_at` 时间戳与 SC-003「输出逐字节相同」不可同时成立
- **severity**: HIGH
- **propagation_surface**: SC-003（`feature-ref.md:104`）→ tasks / verification
- **artifact**: `data-model.md:97`（`probed_at`）· `data-model.md:100`（逐字节相同）· `feature-ref.md:104`（SC-003）· `data-model.md:99`（记录由调用方写入）
- **statement**: E-4 含 `probed_at`（UTC 时间戳），而 SC-003 与 `data-model.md:100` 都要求「同一 CLI 与同一输入重复探测，输出与退出码逐字节相同」；制品未声明 `probed_at` 由探测输出还是由调用方写入。
- **evidence**: `data-model.md:99` 只说「探测记录由**调用方**在派发前写入既有派发日志目录；探测动作本身不写盘」，未界定 `probed_at` 的产出方。若由探测输出，则逐字节相同不成立（时间戳随运行变化）；若由调用方补写，则探测输出可逐字节相同而**记录**不可。两种读法在读域内均无判据。
- **category**: 欠指定

### wp02-F003 — 扫描时间上界（`surface-timeout`）使探测读数非确定，与 SC-003 / EP-008 冲突
- **severity**: HIGH
- **propagation_surface**: SC-003（`feature-ref.md:104`）+ EP-008（`plan.md:315`）→ tasks / verification
- **artifact**: `plan.md:27`（Performance Goals）· `data-model.md:45`（`surface-timeout`）· `data-model.md:100` · `plan.md:315`（EP-008 `verified`）
- **statement**: 探测被规定为「扫描时间上界是探测脚本的一个声明常量；超出即 `undetermined` / `surface-timeout`」，而同一批制品要求同一输入的探测输出逐字节相同；墙钟上界使读数依赖机器负载。
- **evidence**: `plan.md:27` 与 `data-model.md:45` 把 `surface-timeout` 定义为「扫描超出声明的时间上界」→ `undetermined`；`data-model.md:100` 与 `feature-ref.md:104` 要求 ≥3 次逐字节相同。EP-008（`plan.md:315`）以「三次扫描输出 SHA-256 逐字节相同（`4719e457…`）」为 `verified` 证据，该证据不含时间维度，未覆盖超时分支。
- **category**: 内部不一致

### wp02-F004 — F9 确认门基线的触及文件集「三个」与「五个」并存，containment claim 的基线指称不可机械推导
- **severity**: HIGH
- **propagation_surface**: C-070 验证门（`contracts/engineering-discipline.contract.md`，读域外）→ tasks / verification
- **artifact**: `plan.md:288` · `plan.md:289`
- **statement**: 同一条 F9 记录内，「本特性触及其中三个文件」具名 3 个文件，紧接的实测基线与判据却都以「这五个文件」/「本次触及的五个文件」为对象；第 5 个（及第 4 个）文件在读域内无任何具名。
- **evidence**: `plan.md:288` 具名 `shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`skills/internal/run-agent/SKILL.md`（3 项），随后写「**实现入口实测基线（2026-12-09）：这五个文件的命中数均为 0**」；`plan.md:289` 再写「本特性的判据因此写成「本次触及的五个文件命中数不增」（C-070）」。判据所依赖的允许增量集合因此不可机械推导（对照 `closed-set-claims.md`，本包按指针引用其判据，不复述）。
- **category**: 内部不一致

---

## MEDIUM

### wp02-F006 — feature-ref 声明「七个交付根」，表内 9 行，plan 两处声明 9 个
- **severity**: MEDIUM
- **propagation_surface**: 跨特性重叠预检消费面 → tasks
- **artifact**: `feature-ref.md:29` · `feature-ref.md:17-27`（表）· `plan.md:29` · `plan.md:362`
- **statement**: 共享交付根的数量在 feature-ref 的散文中为 7，在其自身表格与 plan 的两处声明中为 9。
- **evidence**: `feature-ref.md:17-27` 表体 9 行（1 `create` + 8 `modify`）；`feature-ref.md:29` 写「上列**七个**交付根下**不新建任何平行定义页**」；`plan.md:29` 写「9 个共享交付根文件（1 个新建脚本 + 8 处修改）」；`plan.md:362` 写「9 个共享交付根路径」。`feature-ref.md:29` 同句还写「唯一新建文件是上表第三行的探测脚本」——第三行确为 `scripts/python/channel-probe.py`，与 9 行表自洽，故「七个」为孤立漂移。
- **category**: 内部不一致

### wp02-F007 — Inherited Blockers 称「五个依赖详情文件」但只具名 4 个
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`
- **artifact**: `plan.md:336` · `plan.md:326-332`（依赖声明块）
- **statement**: 抽取集的计数与具名清单不一致。
- **evidence**: `plan.md:326-330` 声明 5 个依赖（`095` / `060` / `061` / `023` / `104`）；`plan.md:332` 注明 `104-agents-run` 无独立详情文件；`plan.md:336` 仍写「**五个**依赖详情文件均**没有** `## Deferred` 一节（2026-12-09 实测：`095` / `060` / `061` / `023` 的 `## ` 标题清单中无 `Deferred`）」——具名 4 个。详情文件实为 4 个。
- **category**: 内部不一致

### wp02-F008 — T-003 反题称派发日志目录覆盖「attempt / status / log 四件套」但只具名 3 件
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`（T-003 的 pole_b 与 revision_trigger 依赖该集合）
- **artifact**: `plan.md:97`
- **statement**: T-003 反题的成立条件引用一个四件套，却只列出三个成员名。
- **evidence**: `plan.md:97`：「当派发日志目录的清理策略只覆盖 attempt / status / log **四件套**时它更优」。具名成员 = `attempt`、`status`、`log` = 3。该集合的 owner 在读域外，本包不判定其真值，仅记录计数与具名不符。
- **category**: 内部不一致

### wp02-F009 — F1 的通道附加字段 token 扫描漏掉 E-3 六字段中的两个
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`（实现阶段据 F1 判断既有断言是否被触及）
- **artifact**: `plan.md:212-217`（F1）· `data-model.md:56-63`（E-3 字段表）
- **statement**: F1 标题为「通道附加字段的字面量」，其 pattern 只覆盖 E-3 六个附加字段中的四个，漏掉 `channel` 与 `capability_reason`。
- **evidence**: E-3 字段表（`data-model.md:58-63`）= `channel`、`channel_reason`、`channel_preference`、`capability_reading`、`capability_reason`、`capability_probe_ref`（6）。F1 pattern（`plan.md:214`）= `'channel_reason|capability_reading|channel_preference|capability_probe_ref'`（4）。未覆盖：`channel`、`capability_reason`。
- **category**: 覆盖缺口

### wp02-F010 — E-4 的 12 个字段名中 11 个未进入 Fact Impact Sweep，含通用名 `label` / `cli` / `probed_at`
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`
- **artifact**: `data-model.md:84-97`（E-4 字段表）· `plan.md:212-300`（F1…F10）
- **statement**: 事实影响扫描的 pattern 集合不含 E-4 记录形态引入的字段名，其中数个是极通用标识符，存在与既有钉住字面量相撞而未被检出的风险。
- **evidence**: E-4 字段 12 个：`probe_version`、`label`、`cli`、`cli_resolved_path`、`scan_mode`、`target_sha256`、`matched_protocol`、`marker_hits`、`carrier_shape`、`capability_reading`、`capability_reason`、`probed_at`。F1…F10 的 pattern 中仅 `capability_reading` 出现（F1）。未扫 11 个，含 `label` / `cli` / `probed_at`。
- **category**: 覆盖缺口

### wp02-F011 — F9 的 pattern 与 command 的备选集不同，读数不能由声明的 pattern 复现
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`
- **artifact**: `plan.md:284`（pattern）· `plan.md:286`（command）
- **statement**: F9 声明的 pattern 含 2 个备选，实际执行的 command 含 3 个，多出的 `scan-confirmation-gates` 未在 pattern 中声明。
- **evidence**: `plan.md:284` pattern = `'TOUCHED_DECLARATION_FILES|confirmation_gate_scan_adds_no_hits'`（2）；`plan.md:286` command = `grep -rn --include=*.py -E 'TOUCHED_DECLARATION_FILES|confirmation_gate_scan_adds_no_hits|scan-confirmation-gates' tests/`（3）。命中集因此含 pattern 无法推导的来源。
- **category**: 内部不一致

### wp02-F012 — quickstart 场景 1 的「读法」（三字段）不足以支撑其自身的判据
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`（SC-002 的读法被实现阶段复用）
- **artifact**: `quickstart.md:16-22`（读法）· `quickstart.md:24`（判据）
- **statement**: 场景 1 规定读者只取三个字段，但其判据是一个需要另外两个字段的当且仅当命题。
- **evidence**: 读法表（`quickstart.md:18-22`）= `channel`、`channel_reason`、`capability_probe_ref`（3）。判据（`quickstart.md:24`）= 「`channel = protocol` **当且仅当** `channel_preference = auto` 且 `capability_reading = supported`」——所需 `channel_preference` 与 `capability_reading` 均不在读法内。同一判据在 `data-model.md:108`（不变量 2）重复。
- **category**: 覆盖缺口

### wp02-F013 — quickstart 场景 4 的「当前实测读数」与该场景的三条判据无关
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`（SC-005 / SC-006 的证据面）
- **artifact**: `quickstart.md:106-110`（判据）· `quickstart.md:112-125`（实测读数）
- **statement**: 场景 4 的三条判据分别关于结算值一致、引擎动作集零新增、哨兵/watcher/deadline/确认门 diff 为空，而所给实测读数是本线的 flow-class 类别解析，三条判据无一条由它支撑。
- **evidence**: 判据（`quickstart.md:108-110`）3 条；读数（`quickstart.md:115-123`）为 `flow-class-check.py --action lookup` 输出 `flow_class: execution` / `flow_type: -` / `marker: null`；`quickstart.md:125` 自述该读数的用途是「plan 阶段按执行类门禁集校验」，属阶段门禁而非场景 4 的结算/判定不变性。
- **category**: 覆盖缺口

### wp02-F014 — quickstart 场景 1 与场景 2 使用两个不同的目标可执行路径，场景 2 的确定性证据不在设计规定的扫描目标上
- **severity**: MEDIUM
- **propagation_surface**: SC-003（`feature-ref.md:104`）→ tasks / verification
- **artifact**: `quickstart.md:29-30` · `quickstart.md:68` · `plan.md:85`（T-002 decision）· `data-model.md:88-91`（`cli` / `cli_resolved_path` / `target_sha256`）
- **statement**: 场景 1 把 `qodercli` 解析为 `/home/agent/.local/bin/qodercli`，场景 2 的三次确定性扫描却针对 `/home/agent/.qoder/bin/qodercli/qodercli-1.1.108`；制品未声明两者的关系，而设计规定扫描对象是「解析到的可执行文件」。
- **evidence**: `quickstart.md:30` = `/home/agent/.local/bin/qodercli`；`quickstart.md:68` = `B=/home/agent/.qoder/bin/qodercli/qodercli-1.1.108`；`plan.md:85` = 「探测对**解析到的可执行文件**做一次确定性静态标记扫描」。E-4 同时记录 `cli` 与 `cli_resolved_path` 与 `target_sha256`，两条路径的读数在记录形态上可区分，但读域内无「同一 inode」的声明。
- **category**: 内部不一致

### wp02-F015 — `unsupported` 理由的散文枚举（plan 与 quickstart）遗漏 `cli-not-found`
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`
- **artifact**: `plan.md:53`（Constitution Check 行 XV）· `quickstart.md:96` · `data-model.md:39-42`
- **statement**: 两处散文把 `unsupported` 的理由细分为三项，而 data-model 的封闭对应表给出四项。
- **evidence**: `plan.md:53` = 「读数区分「没有协议面 / 载体与完成判定路径冲突 / 需要端口 / 无法判定」四种具名情形」；`quickstart.md:96` = 「`unsupported` 内部还按 `capability_reason` 细分（无协议面 / 载体与完成判定路径冲突 / 需要端口）」。`data-model.md:39-42` 的 `unsupported` 理由 = `cli-not-found`、`no-protocol-surface-declared`、`transport-conflicts-completion-path`、`envelope-requires-port`（4）。两处散文均未出现 `cli-not-found`。
- **category**: 内部不一致

### wp02-F016 — Expected Artifact Set 中 `requirements.md` 的 Action=`modify` 与其 Note「本阶段只读」矛盾
- **severity**: MEDIUM
- **propagation_surface**: 变更集清单 → tasks / verification
- **artifact**: `plan.md:165` · `quickstart.md:133`
- **statement**: 同一行声明该成员的动作是 `modify`，备注却声明本阶段只读。
- **evidence**: `plan.md:165` = `| .specify/specs/122-super-sub-channel/requirements.md | standard-spec-stage | modify | 本阶段只读；plan 不改 FR/SC 语义 |`；`quickstart.md:133` 复述「不改 `requirements.md` 的 FR/SC 语义」。「modify」与「本阶段只读」在同一行不可同真。
- **category**: 内部不一致

### wp02-F017 — Expected Artifact Set 收录 implement 阶段交付（9 + 8 项）却未收录 `verification.md`
- **severity**: MEDIUM
- **propagation_surface**: 变更集清单 → tasks / verification
- **artifact**: `plan.md:152-184`（Expected Artifact Set）· `plan.md:129`（Project Structure）
- **statement**: 制品集声明包含 implement 阶段的源文件与测试文件，但不包含同一阶段产出的 `verification.md`。
- **evidence**: Expected Artifact Set 共 31 行：12 `standard-spec-stage` + 9 `feature-delivery` + 8 `pinned-test` + 2 `lifecycle-target`；`feature-delivery` 与 `pinned-test` 均为 implement 阶段交付。`plan.md:129` 在 Project Structure 中声明 `verification.md # Implementation output (/speckit.implement command)`，该路径未出现在 31 行中。声明形态（`standard`）的取值域 owner 在读域外。
- **category**: 覆盖缺口

### wp02-F018 — feature-ref 的「反引号路径只用于实际交付面（下表九项）」与同文件第 33 行的反引号测试面路径冲突
- **severity**: MEDIUM
- **propagation_surface**: 跨特性重叠预检消费面 → tasks
- **artifact**: `feature-ref.md:15` · `feature-ref.md:33`
- **statement**: 声明精度约定把反引号路径限定为九项交付面，但同文件的测试面声明对 8 条测试路径同样使用反引号。
- **evidence**: `feature-ref.md:15` = 「本文件的反引号路径**只用于实际交付面**（下表九项）……消费输入 MUST NOT 被读成交付物」；`feature-ref.md:33` = 「**测试面**（非重叠预检消费面，一并声明）：`tests/contract/test_communication_channel.py`、…、`tests/fixtures/channel/`」——8 条反引号路径。按第 15 行的字面读法，机器读取会把测试面排除在交付声明之外。
- **category**: 歧义

### wp02-F019 — plan 对宪法术语「两顶帽子」的释义与 constitution XI 的定义不同轴
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`（T-004 的 expected_sacrifice 复用该词）
- **artifact**: `plan.md:28`（Constraints）· `plan.md:113`（T-004）· `.specify/constitution.md:XI`（只读作判据）
- **statement**: constitution XI 把「两顶帽子 / Two hats」定义为「framework sources vs client runtime」，plan 把它释为「框架源改动 + 既有同步流程」，是另一条分解轴。
- **evidence**: constitution XI 条目原文 = 「**Two hats: framework sources vs client runtime (两顶帽子)**: this repository is simultaneously the framework's source (`skills/`, `templates/`, `scripts/`, `shared/`, `src/specify_cli/`) and one of its own client projects (`.specify/` …)」，并指 `shared/definitions/dogfooding-definitions.md` § 2 为概念权威。`plan.md:28` = 「两顶帽子（框架源改动 + 既有同步流程）」；`plan.md:113` = 「两顶帽子读数范围缩小（instructions 侧零改动）」。
- **category**: 歧义

### wp02-F020 — Constitution Check 表的适用范围（plan 阶段 vs 全特性）未声明，行的通过理由与制品集范围不一致
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`
- **artifact**: `plan.md:31-64`（表）· `plan.md:45`（行 VII）· `plan.md:61`（行 XXIII）· `plan.md:64`（Gates Status）· `plan.md:152-184`
- **statement**: 行 VII 与行 XXIII 以「本阶段不产实现代码 / 不落 tasks.md」为由判 Pass，而同一 plan 的 Expected Artifact Set 收录 17 项 implement 阶段交付；表未声明其判据范围是 plan 阶段还是全特性。
- **evidence**: `plan.md:45` = 「本阶段只落 plan 产物集，不写实现代码、不落 `tasks.md`」；`plan.md:61` = 「本阶段不产实现代码；契约与测试的评审由后续 review 阶段承接」；`plan.md:64` = 「**Gates Status**: ✅ All gates pass — 无 Fail 行，无 Partial 行」。Expected Artifact Set 中 `feature-delivery` 9 项 + `pinned-test` 8 项为 implement 阶段交付。读域内无范围声明。
- **category**: 歧义

### wp02-F021 — 封闭集成员字面量出现在非 owner 位置且无投影声明（`matched_protocol` / `carrier_shape`）— cross-domain
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`（C-009 两张封闭表，读域外）
- **artifact**: `data-model.md:92` · `quickstart.md:40-41` · `data-model.md:9`（owner 声明）· `data-model.md:35`（E-2 的投影声明）· `plan.md:52`（行 XIV）
- **statement**: E-2 的读数↔理由表带有「本表是记录形态的取值域投影」声明，而 E-4 的 `matched_protocol`（`acp` / `a2a`）与 quickstart 的 `carrier_shape = stdio-protocol` 同样具体化了 owner 页拥有的封闭集，却无对应投影声明。
- **evidence**: `data-model.md:35` = 「（判据 owner 为 owner 页；本表是记录形态的取值域投影）」；`data-model.md:92` = 「命中的协议标识（`acp` / `a2a`）」，无同类声明；`quickstart.md:40-41` 给出 `matched_protocol = acp`、`carrier_shape = stdio-protocol`；`data-model.md:9` 与 `plan.md:52` 声明描述符集与形态表的 owner 为 owner 页。**cross-domain**：成员是否属该封闭集须读 `contracts/channel-owner.contract.md` C-009，本包不判定。
- **category**: 重复定义

### wp02-F022 — T-003 与 T-004 的 `discriminating_evidence` 只有程序与二值结果空间，无实测读数
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`
- **artifact**: `plan.md:101`（T-003）· `plan.md:112`（T-004）· 对照 `plan.md:79`（T-001）· `plan.md:90`（T-002）
- **statement**: 四条 Decision Tension 中，T-001 与 T-002 的判别证据带实测读数，T-003 与 T-004 只给出方法与「结果二值」的结果空间。
- **evidence**: T-001（`plan.md:79`）以「**不存在**」收束；T-002（`plan.md:90`）给出「`--help` 全文 grep `acp` 命中 0；静态扫描命中 `session/prompt`(2)、`session/new`(4)、`agentCapabilities`(3)、`authMethods`(3)、`--acp`(3)」。T-003（`plan.md:101`）止于「结果二值：不相交 / 相交。」；T-004（`plan.md:112`）止于「结果二值：推过 / 未推过。」。本条**不属** `dtr-*` 标签域（该域裁决为 0，见文件头）。
- **category**: 欠指定

### wp02-F023 — T-003 的判别证据在其决策与反题两极下同判，不具判别力
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`
- **artifact**: `plan.md:96`（decision）· `plan.md:97`（antithesis）· `plan.md:101`（discriminating_evidence）
- **statement**: 判别证据是「两个并发写者各自对不同 label 探测一次，检查路径集合是否相交」，而决策与反题在「不同 label」前提下都产生不相交的路径集合，二值结果无法区分两极。
- **evidence**: 决策（`plan.md:96`）= 独立逐件文件 `<label>.channel-probe.json`；反题（`plan.md:97`）= 内联进 attempt 记录的附加字段、不产生第二个文件。判别证据（`plan.md:101`）= 「模拟两个并发写者各自对不同 label 探测一次，检查两者写出的路径集合是否相交；结果二值：不相交 / 相交」。决策下写 `<labelA>.channel-probe.json` 与 `<labelB>.channel-probe.json` → 不相交；反题下写 `<labelA>.attempt` 与 `<labelB>.attempt` → 不相交。两者同判。本条**不属** `dtr-*` 标签域。
- **category**: 欠指定

### wp02-F024 — T-004 的判别证据只能在违反其自身决策的前提下执行
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`
- **artifact**: `plan.md:107`（decision）· `plan.md:112`（discriminating_evidence）
- **statement**: T-004 的决策是「不修改 instructions 模板，不新增常驻节」，其判别证据却规定「看**新增节**是否把 live 文件推过生成器预算」，该测量以新增节存在为前提。
- **evidence**: `plan.md:107` = 「**decision**: 不修改 instructions 模板，不新增常驻节。」；`plan.md:112` = 「在实现后跑既有 instructions 预算契约测试与镜像检查，看新增节是否把 live 文件推过生成器预算；结果二值：推过 / 未推过。」——「新增节」在决策下不存在。本条**不属** `dtr-*` 标签域。
- **category**: 欠指定

### wp02-F025 — T-004 的 `expected_sacrifice` 后半段无成功判据承载
- **severity**: MEDIUM
- **propagation_surface**: `计划 → 任务 / 实现`
- **artifact**: `plan.md:113` · `feature-ref.md:100-114`（SC 表）· `feature-ref.md:111`（SC-010）
- **statement**: T-004 声明的牺牲后半段是「通道维度的可达性依赖派发前置检查与派发面的接线」，而 SC-001…SC-013 中无任何判据测量通道维度可达性；被引用的 SC-010 测量的是镜像一致性。
- **evidence**: `plan.md:113` = 「**expected_sacrifice**: SC-010 Source ↓ 两顶帽子读数范围缩小（instructions 侧零改动），通道维度的可达性依赖派发前置检查与派发面的接线。」`feature-ref.md:111` 的 SC-010 证据面 = 「变更集清单无「只改运行时副本」的改动 + 镜像一致性检查读数」。13 条 SC 的证据面逐条核对后无一覆盖可达性。校验器 `expected-sacrifice-unmapped` = pass（映射可解析），本条是对**测量充分性**的观察，不属该标签。
- **category**: 覆盖缺口

---

## LOW

### wp02-F026 — F7 的 pattern 用 ERE 转义括号，command 用 BRE 字面括号
- **severity**: LOW
- **propagation_surface**: `none`
- **artifact**: `plan.md:264`（pattern）· `plan.md:266`（command）
- **statement**: 声明的 pattern 与实际 command 处于不同正则方言；两者在本例中命中同一文本，但 pattern 不能复现 command 的语义。
- **evidence**: `plan.md:264` pattern = `'Super Agent \(相对逻辑角色\)'`（转义括号 = ERE 字面）；`plan.md:266` command = `grep -rn --include=*.py 'Super Agent (相对逻辑角色)' tests/`（无 `-E`，BRE 下 `(` 已是字面）。命中集相同（3 条，见 `plan.md:268-270`），故仅记为记法漂移。
- **category**: 内部不一致

### wp02-F027 — Project Structure 树未列 `requirements.md`，而 Expected Artifact Set 收录它
- **severity**: LOW
- **propagation_surface**: `none`
- **artifact**: `plan.md:120-130`（Project Structure）· `plan.md:165`（Expected Artifact Set）
- **statement**: 同一 plan 的两处结构声明对 `requirements.md` 的收录不一致。
- **evidence**: `plan.md:121-129` 的树列出 8 项：`plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`contracts/`、`feature-ref.md`、`tasks.md`、`verification.md`——无 `requirements.md`。`plan.md:165` 把它列为 `standard-spec-stage` 成员。
- **category**: 内部不一致

### wp02-F028 — feature-ref 镜像表的 `test-evidence/` 路径精度低于 plan 的同名声明
- **severity**: LOW
- **propagation_surface**: `none`
- **artifact**: `feature-ref.md:48` · `plan.md:201`
- **statement**: 同一「无镜像 / 无分发义务」行在两份制品中给出不同精度的路径。
- **evidence**: `feature-ref.md:48` = `| tests/、test-evidence/ | — | 无镜像 / 无分发义务 |`（无 spec 目录前缀）；`plan.md:201` = `| `tests/`、`.specify/specs/122-super-sub-channel/test-evidence/` | — | 无镜像 / 无分发义务 |`。
- **category**: 内部不一致

### wp02-F029 — quickstart 场景 1 的「本机实测读数」标题下混装实测命令与预测表
- **severity**: LOW
- **propagation_surface**: `none`
- **artifact**: `quickstart.md:26`（标题）· `quickstart.md:28-34`（实测）· `quickstart.md:36-45`（预测）
- **statement**: 「本机实测读数（2026-12-09）」一节同时包含真实命令输出与一句预测性的读数表。
- **evidence**: `quickstart.md:28-34` 为实测命令（`command -v qodercli` → `/home/agent/.local/bin/qodercli`；`qodercli --version` → `1.1.108`）。`quickstart.md:36` = 「本线此后产生的每一条派发记录，其读数**都会是**」，其下 `quickstart.md:38-45` 的六行表为预测值，非 2026-12-09 实测。
- **category**: 歧义

### wp02-F030 — feature-ref 的 FR→条款表不含条款所属文件，定位需依赖 plan 的区间表
- **severity**: LOW
- **propagation_surface**: `none`
- **artifact**: `feature-ref.md:64-96` · `plan.md:158-163`
- **statement**: FR→条款表只有 `FR | 条款` 两列，C-001…C-079 的所属契约文件需另查 plan 的区间声明。
- **evidence**: `feature-ref.md:64` 表头 = `| FR | 条款 |`；`feature-ref.md:65-96` 共 31 行，无文件列。区间归属只在 `plan.md:158-163`（`channel-owner` C-001…C-019 等六段）。本包已复算：31 行 FR 连续无缺、79 个条款全部被引用且无越界引用。
- **category**: 覆盖缺口

### wp02-F031 — Constitution Check 行 VII 的 Principle 列附加了非宪法标题的子项标签
- **severity**: LOW
- **propagation_surface**: `none`
- **artifact**: `plan.md:45` · `.specify/constitution.md:273`（只读作判据）· `.specify/constitution.md:279`
- **statement**: 行 VII 的 Principle 列写作「Specification-Plan-Task-Implementation Workflow（Workflow Gates (NON-NEGOTIABLE)）」，括号内是宪法该原则正文里的子项标签，不是标题的一部分。
- **evidence**: `.specify/constitution.md:273` 标题 = `### VII. Specification-Plan-Task-Implementation Workflow`；`Workflow Gates (NON-NEGOTIABLE)` 是同节正文第 279 行的加粗子项。其余 23 行的 Principle 列与宪法标题逐字一致（已逐条核对）。
- **category**: 歧义

### wp02-F032 — Fact Impact Sweep 的 Scope 仅 `tests/`，8 个交付根在 `tests/` 之外且未给出排除理由 — cross-domain
- **severity**: LOW
- **propagation_surface**: `none`
- **artifact**: `plan.md:209`（Scope）· `plan.md:166-174`（feature-delivery 成员）· `plan.md:207`（Record shape）
- **statement**: 事实影响扫描的范围声明为 `tests/`，而本特性修改的 9 个交付根中有 8 个位于 `tests/` 之外；记录未给出把 `shared/`、`skills/`、`scripts/`、`docs/` 排除在扫描面之外的理由。
- **evidence**: `plan.md:209` = 「**Scope**: `tests/` — 每条事实记录其命令实际施加的过滤器（`--include=*.py` 或显式文件路径）」。`feature-delivery` 9 项中仅 `tests/` 之外的 8 项（`shared/` ×2、`scripts/python/` ×1、`skills/` ×4、`docs/` ×1）为修改/新建目标。**cross-domain**：这些树中是否存在被本特性触及的钉住字面量须读域外文件，本包不判定。
- **category**: 覆盖缺口

---

## 已核对且未发现异常（供归并者参考）

1. **Constitution Check 编号对齐**：`plan.md:37-62` 的 24 行（I…XXIV）与 `.specify/constitution.md` 的 24 条 Core Principles 标题（`:212`…`:600`）**编号与顺序逐条一致**，无缺行、无错号、无重号（唯一偏差见 wp02-F031，为行 VII 的括号附加标签）。`plan.md:66` 的「24 行全部维持 ✅ Pass」与表行数一致。
2. **契约条款区间自洽**：`plan.md:360` 与 `:365` 声明的六份契约条款数 19 / 15 / 10 / 10 / 16 / 9 = 79，与各文件的 C 区间端点算术一致（`C-001…C-019`、`C-020…C-034`、`C-035…C-044`、`C-045…C-054`、`C-055…C-070`、`C-071…C-079`）。
3. **FR / SC 覆盖**：复算 `feature-ref.md` —— FR 表 31 行且 `FR-001…FR-031` 连续无缺；SC 表 13 行且 `SC-001…SC-013` 连续无缺（`final` 7 / `supporting` 6）；被引用的条款共 79 个，覆盖 `C-001…C-079` 全部，**未引用条款 0 个、越界引用 0 个**。
4. **条款引用落点**：Constitution Check 12 行、Re-check 要点、data-model、quickstart 中出现的全部 C 编号（C-001、C-008、C-009、C-012、C-013、C-024、C-033、C-034、C-035、C-036、C-037、C-039、C-042、C-043、C-050、C-057、C-059、C-060、C-063、C-066、C-070、C-045…C-048）均落在各自契约文件的声明区间内。
5. **Decision Tension 结构**：确定性校验器裁决 `status: ok`、`records: 4`、六个标签全部 `pass` / `severity 0`（见文件头）。四条记录的六个字段标签（`decision` / `antithesis` / `binding_constraints` / `discriminating_evidence` / `expected_sacrifice` / `revision_trigger`）全部在场且非空，`binding_constraints` 均为双极（`pole_a` + `pole_b`）。
6. **Expected Artifact Set ↔ feature-ref 交付根**：Expected Artifact Set 的 9 个 `feature-delivery` 成员与 `feature-ref.md:17-27` 的 9 行交付根**逐路径一致**（1 create + 8 modify）；8 个 `pinned-test` 成员与 `feature-ref.md:33` 的测试面 8 条路径一致。
7. **Mirror Obligations ↔ feature-ref 镜像映射**：`plan.md:190-201` 的 10 行与 `feature-ref.md:37-48` 的 10 行**逐行一致**（9 个源文件 + 1 行 `tests/`/`test-evidence/` 无镜像行），含 `stage-runner.sh` → `.specify/skills/sdd-loop-driver/scripts/stage-runner.sh` 这一去掉 `external/` 段的映射在两处写法相同（该映射是否符合 `sync-mirrors.py` 的 pair 定义须读域外文件，本包不判定）。
8. **Fact Impact Sweep 落点**：F1…F10 声明的 token / count / wording 在 `data-model.md` 与 `feature-ref.md` 中均有对应落点（F1 四字段见 `data-model.md:58-63`；F2 见 `feature-ref.md:21`；F3 见 `data-model.md:13` 与 `plan.md:166`；F4 见 `plan.md:170` 与 `feature-ref.md:23`；F5 见 `data-model.md:49` 与 `feature-ref.md:31`；F6 见 `plan.md:166`；F7 见 `plan.md:110` 与 `plan.md:203`；F8 见 `data-model.md:75` 与 `plan.md:310`；F9 见 `plan.md:66`；F10 见 `plan.md:110` 与 `plan.md:297`）。未发现同一事实在读域内被第二处**定义**（重复处均为指针引用或带 owner 声明的投影；唯一无投影声明的例外见 wp02-F021）。
9. **data-model 结构计数**：`plan.md:359` 声明「4 entities + 5 条关系不变量」与 `data-model.md` 的 E-1…E-4 四个实体、`## 关系与不变量` 的 1…5 五条一致。
10. **feature-ref 结构计数**：`plan.md:362` 声明的「五项跨特性边界」与 `feature-ref.md:54-60` 的 5 行边界表一致。
11. **F9 的既有漂移披露**：`plan.md:289` 记录的 `GATE_TOTAL = 27` vs 实测 `blocking confirmation gates: 30` 属**已记录在案的既有基线漂移**，按 `detection-and-severity.md` § DO-NOT-FLAG「Pre-existing baseline test failures already recorded」不作为发现；本包只就 wp02-F004 的触及文件集计数不一致出具发现。
