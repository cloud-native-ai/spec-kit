# 跨产物一致性分析 · 合并报告 — 122-super-sub-channel

- line `122-super-sub-channel` / run `r20261209T035636Z-122a` / stage `analyze` / stage_attempt 1
- 归并者：stage-integrator（确定性归并；不重新分析、不派发、不重规划）
- 归并顺序（声明的 integration_order，逐字遵守）：`analyze-wp01` → `analyze-wp02` → `analyze-wp03` → `analyze-wp04`
- 口径 owner：`skills/internal/analyze-artifacts/SKILL.md` + `references/validation-and-report.md`（§6 报告形态）+ `references/detection-and-severity.md`
- 输入：4 份已验证 findings + 4 份 verdict（全部 `verdict=pass`）
- 本阶段只读：`commit_required=false`，未提交、未推送、未修改任何需求/计划/任务/契约/测试/清单制品

## 0. 严重级汇总（合并后）

| 严重级 | 合并条数 | 主表条数 | 溢出摘要条数 |
|---|---|---|---|
| CRITICAL | 1 | 1 | 0 |
| HIGH | 31 | 31 | 0 |
| MEDIUM | 58 | 18 | 40 |
| LOW | 16 | 0 | 16 |
| **合计** | **106** | **50** | **56** |

- **已驳回（refuted）条数**：**1**（`wp01-F017`）
- **跨包抑制（duplicate suppressed）条数**：**0**（判据与候选对见 §6）
- **verdict 未覆盖条数**：**4**（`wp01-F022` / `wp01-F023` / `wp01-F029` / `wp01-F030`，全部 MEDIUM；owner §5.5 规定 MEDIUM/LOW 跳过验证波，故不构成验证缺口）
- **severity-adjusted 条数**：**2**（`wp01-F021` MEDIUM→HIGH；`wp02-F001` HIGH→MEDIUM）

### 0.1 verdict 应用台账

| 包 | attempt | verdict 文件 | verdict | checks | confirmed | severity-adjusted | refuted | 非 finding 检查 |
|---|---|---|---|---|---|---|---|---|
| wp01 | wp01-a1-w2 | `122-super-sub-channel-analyze-wp01-a1w2.verdict.json` | pass | 35 | 32 | 1（`wp01-F021`→HIGH） | 1（`wp01-F017`） | 3（`wp01-delta-header-severity-stats` / `wp01-delta-rerun-section` / `wp01-delta-scope-boundary`，均为 delta 节核验，非 finding） |
| wp02 | wp02-a1-w1 | `122-super-sub-channel-analyze-wp02-a1w1.verdict.json` | pass | 31 | 30 | 1（`wp02-F001`→MEDIUM） | 0 | 0 |
| wp03 | wp03-a1-w1 | `122-super-sub-channel-analyze-wp03-a1w1.verdict.json` | pass | 21 | 21 | 0 | 0 | 0 |
| wp04 | wp04-a1-w1 | `122-super-sub-channel-analyze-wp04-a1w1.verdict.json` | pass | 19 | 19 | 0 | 0 | 0 |

> wp01 的 35 条 checks 中有 32 条 finding 检查 + 3 条 delta 节核验；`wp01-F017` 已在 `wp01-a1-w2` 的 findings 文件中删除，本报告据 verdict 保留一条「已驳回」记录（§5）。

### 0.2 主表与溢出摘要的切分（owner §5「Limit to 50 findings; aggregate the remainder in an overflow summary」）

- 主表上限 50 行；溢出摘要承载其余 56 行，**每一行仍带新 ID、原 ID、严重级、类别与一行主张**，不丢行。
- 切分规则（确定性）：严重级降序（CRITICAL→HIGH→MEDIUM→LOW）→ 声明的 integration_order（wp01→wp04）→ 原 finding id 字典序。
- 因此主表 = 1 CRITICAL + 31 HIGH + 18 MEDIUM；溢出摘要 = 40 MEDIUM + 16 LOW。
- ID 对照表（§16）覆盖**全部 106 条**，不只主表。

### 0.3 类别 → owner 检测通道字母映射（ID 前缀依据）

| 声明类别（worker 原值的主名词） | owner 检测通道 | ID 前缀 | 条数 |
|---|---|---|---|
| 重复定义 / duplication | A · Duplication（重复定义） | `A` | 12 |
| 歧义 / ambiguity | B · Ambiguity（歧义） | `B` | 20 |
| 欠指定 / underspecification | C · Underspecification（欠指定） | `C` | 16 |
| （本次无） | D · Constitution alignment（宪法对齐） | `D` | 0 |
| 覆盖缺口 / coverage-gap | E · Coverage gaps（覆盖缺口） | `E` | 23 |
| 内部不一致 / inconsistency | F · Inconsistency（内部不一致） | `F` | 33 |
| 特性链接问题 | G · Feature relevance & accuracy（特性链接） | `G` | 2 |
| （本次无） | H · Checklist accountability（清单问责） | `H` | 0 |
| （本次无） | I · Decision Tension records（决策张力记录） | `I` | 0 |

> 映射口径：ID 前缀取 **worker 声明类别的主名词**（括号内的限定语不改变前缀），按 `detection-and-severity.md` § The eight passes 的通道字母取值；`Category` 列逐字保留 worker 原值。归并者不重新裁定类别。

## 1. analyze-wp01 — 读域：`.specify/specs/122-super-sub-channel/requirements.md`；`checklists/`（两份）；`.specify/features.md`（表头 `:10`–`:11` 与 122 行 `:133`）；`.specify/features/122-super-sub-channel.md`

- attempt `wp01-a1-w2`；verdict `pass`；本节 findings 35 条（主表 33 / 溢出 2）
- 节内排序：原 finding id 字典序（`wp01-F001` … `wp01-F036`，`wp01-F017` 已驳回故缺席）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation | Evidence（worker 原值） |
|---|---|---|---|---|---|---|---|
| `F-01` | 内部不一致 | FR-013 / FR-015 → plan → tasks / 实现（判定链本体） | **HIGH** | `.specify/specs/122-super-sub-channel/requirements.md:185`（FR-013）、`:187`（FR-015）、`:157`（Edge Case）；`.specify/features/122-super-sub-channel.md:49` | FR-013 规定读数「支持」时 MUST 走协议通道；同文件规定会移除或替换完成判定路径的协议形态 MUST NOT 被采用。详情文件 `:49` 记本线 plan 裁决：`qodercli` 1.1.108 确实暴露 ACP v1 服务端面，但其唯一规范传输是 stdio 且 agent stdout 被协议独占，采用即替换完成判定路径；A2A 需 HTTP(S) 与 well-known URI。 | — | 两条 MUST 对同一「支持」读数给出互斥指令；features/122:49 记「协议通道在本特性中没有实现」；Edge Cases 12 条（`:148`–`:159`）中 0 条覆盖「协议面已声明但载体形态不可采纳」这一实际读数类别。 |
| `E-01` | 覆盖缺口 | SC-005 / US3 AS4 / US4 AS1（final 判据） | **HIGH** | `requirements.md:297`（SC-005）、`:110`（US3 AS4）、`:120`、`:124`（US4 AS1）；`.specify/features/122-super-sub-channel.md:49`、`:51` | SC-005 与 US3 AS4 / US4 AS1 / US4 Independent Test 都要求同一夹具在协议通道与 stdio 通道各执行一次并逐值比对结算读数；本线 plan 裁决协议通道不实现且不引入新回传载体（features/122:51「§ Carrier Evidence 与 § Termination 零改动」），需求未授权用夹具替代真实协议通道来满足一条 `final` 判据。 | — | SC-005 标 `**Path**: final`（`:297`）；`grep -c 夹具 requirements.md` → 8 处（`:86`/`:103`/`:120`/`:124`/`:268`/`:296`/`:297`/`:312`），无一处授权夹具替身。 |
| `F-02` | 内部不一致 | FR-009 / FR-011（探测判定规则）→ plan → tasks | **HIGH** | `requirements.md:329` vs `:235`（A-03）、`:180`（FR-011）、`:340` | `:329` 仍写「支持协议通道」由「确定性探测**或既有 owner 声明的事实**判定」，而 A-03 与 FR-011 规定读数只来自确定性探测、声明事实 MUST NOT 单独构成「支持」读数；`:340`（clarify 收窄）与之同向。全文无任何取代或作废标记。 | — | `grep -n "已取代\\|被取代\\|作废\\|superseded\\|deprecated" requirements.md` → 0 命中；同一文件内两条互斥读法并存。 |
| `F-03` | 内部不一致 | RS-007 → plan 的 owner 页选择 → SC-001 | **HIGH** | `requirements.md:327`、`:266`（RS-007 `Pin` 格）vs `:233`（A-01）、`:338` | A-01 与第二场会话 `:338` 已裁定通道分类与选择规则的唯一 owner 为既有 `shared/definitions/superagent-definitions.md` 就地扩展且 MUST NOT 新建平行定义页；`:327` 写「本阶段只裁决「恰有一个 owner」，**不指定具体页**…plan 阶段**优先**在既有…内扩展」，RS-007 的 `Pin` 格写「owner 页由 plan 阶段按 A-01 **指定**」。 | — | 三处对同一 owner 决定给出三种状态（已裁定具体页 / 未指定 / 待 plan 指定）；A-01 另含「MUST NOT 新建平行定义页」硬约束。 |
| `F-04` | 内部不一致 | SC-006（变更前后 diff 判据） | **HIGH** | `requirements.md:187`（FR-015）、`:298`（SC-006）、`:157`、`:339` | FR-015 前半句列六项（哨兵字面量与最后非空行、watcher 判定与退出码、阶段 deadline、卡死处置、结算值域与每值正证据要求、确认门），后半句列三项（哨兵字面量 + 最后非空行 + 退出记录），SC-006 列五项（去掉结算值域与每值正证据）；「退出记录」只出现在三项集，不在 SC-006 的审计集内。 | — | 三处成员集计数 6 / 3 / 5 且互不相同；`grep -n 退出记录 requirements.md` → 8 处命中（`:34`/`:157`/`:187`/`:226`/`:237`/`:262`/`:339` 等），`:298` 不含该词。 |
| `B-01` | 歧义 | SC-006 / FR-028 → 实现阶段的冻结边界 | **HIGH** | `requirements.md:187`（FR-015）、`:206`（FR-028）、`:157`（Edge Case）、`:298`（SC-006） | FR-015 在「MUST 零改动」之后紧接「任何一项改动 MUST 作为一次有据修订记录，并同步其 owner 页与契约测试」；FR-028 写绝对「MUST NOT 改阶段链、哨兵字面量、watcher 退出码与确认门」；Edge Case `:157` 写「MUST NOT 被采用」；SC-006 要求「读数差异为空」。需求未指名哪一句管辖。 | — | 四处对同一冻结范围并存绝对冻结与可修订两种读法；SC-006 的「diff 为空」与 FR-015 的修订路径互斥。 |
| `B-02` | 歧义 | SC-007（final 判据） | **HIGH** | `requirements.md:299`（SC-007）、`:315`（SC-007 Source）、`:36`、`:196`（FR-021）、`:206`（FR-028）、`:216`（Out of Scope）、`:248`（调研问题 5）、`:281`（EP-005）、`:236`（A-04） | SC-007 要求「变更集结构审计中该成员集计数全为 0」，但成员集在各处互不相同：Overview 6 项（无 ownership 模型）；FR-021 7 项（含第二 ownership 模型）；FR-028 5 项（无常驻服务与调度器）；Out of Scope 8 项（含第二渲染器）；调研问题 5 与 EP-005 各 6 项（无 ownership）；SC-007 7 项（含 ownership、无渲染器）；A-04 4 项。 | — | 逐处成员计数 6 / 7 / 5 / 8 / 6 / 6 / 7 / 4；SC-007 标 `**Path**: final`。需求内无一处声明「以哪一处为封闭枚举」。 |
| `C-01` | 欠指定 | SC-001 / SC-006 / SC-007 / SC-008 / SC-009 / SC-010（验收判据） | **HIGH** | `requirements.md:293`、`:298`、`:299`、`:300`、`:301`、`:302` | 六条判据分别要求「定义性正文计数为 1」「变更前后读数差异为空」「变更集…计数全为 0」「副本计数 = 0」「`git diff` 为空」「镜像一致性检查通过」，但「变更集」未定义（相对什么 diff、是否含未跟踪文件），计数单位与扫描范围未给，SC-010 未指名基线 referent。 | — | `grep -n 变更集 requirements.md` → 5 处（`:269`/`:299`/`:302`/`:315`/`:318`），无一处定义；SC-010 的析取式「均有对应框架源改动**或由既有同步命令产生**」使判据接近不可否证。 |
| `B-03` | 歧义 | SC-003（final 判据） | **HIGH** | `requirements.md:295`（SC-003）、`:267`（RS-008 `Joint acceptance`） | 同一句内并存「探测前后工作树无新增或改动文件」（delta 读法）与判据「`git status --porcelain` 探测前后均为空」（绝对空读法）；在任何已有状态的工作树里后者按字面不可满足，需求未指名探测前的基线读数。 | — | `:295` 与 `:267` 都写「探测前后 `git status --porcelain` 为空」；两处均无基线 referent。 |
| `C-02` | 欠指定 | FR-003 / SC-004（final 判据）→ plan → tasks | **HIGH** | `requirements.md:169`（FR-003）、`:103`（US3 Independent Test）、`:296`（SC-004） | FR-003 把「能力读数与派发声明」并列为判定输入，US3 夹具矩阵与 SC-004 都把「× 派发声明」当作一个轴，但全文未定义该输入的具名字段、封闭取值域、缺省读法或设定者；FR-013 的无条件协议优先也未说明派发声明能否压制一个「支持」读数。 | — | `grep -n 派发声明 requirements.md` → 3 处（`:103`/`:169`/`:296`），0 处定义；`grep -c 'channel_preference\\|stdio-only\\|auto' requirements.md` → 0。 |
| `E-02` | 覆盖缺口 | 需求 → 计划 → 任务 → 成功判据 → 证据 的可追溯链 | **HIGH** | `requirements.md:289`–`:321`（Success Criteria）、`:64`–`:145`（User Scenarios & Testing） | 13 条 SC 的正文与 19 条验收场景均未引用任何 FR 编号；唯一可推导的桥是 `### Runtime Stack & Dependency Ownership` 的 `FR` 列与 `Joint acceptance` 列，覆盖 28/31。 | — | `awk 'NR>=289&&NR<=321' requirements.md \| grep -oE 'FR-[0-9]{3}' \| sort -u \| wc -l` → 0；`awk 'NR>=64&&NR<=145' requirements.md \| grep -oE 'FR-[0-9]{3}' \| sort -u \| wc -l` → 0。 |
| `E-03` | 覆盖缺口 | FR-007 / FR-019 / FR-030 → 验证门 | **HIGH** | `requirements.md:173`（FR-007）、`:191`（FR-019）、`:208`（FR-030）；`:258`–`:269`（RS 表） | RS 表 `FR` 列覆盖 28 条，缺 FR-007 / FR-019 / FR-030；这三条因此既无 RS 行，也无经 RS 行可推导的 SC。 | — | RS `FR` 列去重计数 28；按 `FR` 列 + `Joint acceptance` 列逐条推导 FR→SC 集合，FR-007 / FR-019 / FR-030 均为空集。 |
| `B-04` | 歧义 | EP-007 → plan 的记录 schema 决定 → SC-002 | **HIGH** | `requirements.md:170`（FR-004）、`:283`（EP-007） | 附加字段必然改变记录 schema，而同句要求「既有记录格式零改动，既有记录仍可读」；EP-007 复述同一未决读法（可作为附加字段落入 + 既有记录格式零改动且仍可读），需求未指名 schema 校验者来裁决两种读法。 | — | `:170` 与 `:283` 两处并列两种互斥读法；无裁决者指名。 |
| `B-05` | 歧义 | FR-009 / FR-010 → 探测实现与 SC-004 夹具矩阵 | **HIGH** | `requirements.md:92`（US2 AS3）vs `:148`（Edge Cases） | US2 AS3 把「探测超时、输出不可解析或**探测手段缺失**」一律读作「无法判定」；Edge Case `:148` 把「**探测命令不存在**、CLI 不暴露任何协议面」读作「不支持」。两者都涉及「缺失」，需求未给出判别规则。 | — | 两处对「缺失」类失败给出不同读数；FR-009（`:178`）只要求「至少区分」两种具名读法，未给判别规则。 |
| `F-05` | 内部不一致 | 该清单作为 requirements 阶段放行依据 → plan / tasks 的门读数 | **HIGH** | `.specify/specs/122-super-sub-channel/checklists/requirements.md:7`、`:24`、`:30`；`requirements.md:335`–`:342` | 该清单声明全部计数来自一次 `validate-requirements.py` 运行（`scanned: 281 lines`）并声明「no clarification write-back landed afterwards, so no re-run was required」；但 requirements.md 现为 342 行、含「Session 2026-12-09（无人值守 clarify 阶段，Mode A）」六行写回，且文件 mtime 晚于该清单。 | — | `wc -l requirements.md` → 342；`stat -c '%y'` → requirements.md `12:26:49` vs checklists/requirements.md `12:12:24`；清单 `:24` 写「9 条边界」却列 8 个名字，实际 12 条；清单 `:30` 声称每条 FR 被 SC-001…SC-013 覆盖，而 SC 段 FR 引用计数为 0（见 wp01-F011）。 |
| `G-01` | 特性链接问题 | 特性注册表 → 下游对该特性状态与阶段门禁的判读 | **HIGH** | `requirements.md:5`、`:17`、`:30`、`:238`、`:333`、`:337` vs `.specify/features.md:133`（`Status` 列）与 `.specify/features/122-super-sub-channel.md:6`、`:8` | requirements.md 的 `**Status**: Draft` 与 § Related Feature / A-06 / Clarifications 共六处断言索引行与详情文件「状态保持 `Draft`」；而索引 122 行 `Status` 列为 `Planned`，详情文件 `**Status**: Planned` 且 `Last Updated` 记 `Draft → Planned`。 | — | `grep -n Draft requirements.md` → 6 处命中；features.md:133 `Status` = `Planned`；features/122:6 = `Planned`、`:8` 记状态迁移。 |
| `E-04` | 覆盖缺口 | FR-018 / FR-019 → 任务分解 | **MEDIUM** | `requirements.md:191`（FR-019，分组头 `:183` US3）、`:190`（FR-018）、`:144`（US5 AS4） | FR-019（反嵌套与许可链纪律）在全文除自身定义行外无任何引用；唯一覆盖它与 FR-018 的验收场景是 US5 AS4（`:144`「快速失败注入、并发义务、报告义务与重锚定锚点摘要同样物理在场，反嵌套与许可链纪律不变」），而两条 FR 均被归入 US3 分组头。 | — | `grep -n FR-019 requirements.md` 除 `:191` 外 0 命中；`:144` 属 US5，`:190`/`:191` 属 US3 分组。 |
| `E-05` | 覆盖缺口 | SC-008 / SC-013 → 验证门 | **MEDIUM** | `requirements.md:300`（SC-008）、`:305`（SC-013）；`:258`–`:269`（RS 表） | RS 表 `Joint acceptance` 列引用 SC-001…SC-007 与 SC-009…SC-012 共 11 条，SC-008 与 SC-013 缺席；SC-008 在自身定义行与 Source 行之外零引用。这两条恰好与无 RS 行的 FR-005 / FR-030 语义对应，但需求内无映射。 | — | RS `Joint acceptance` 去重 SC 计数 11；`grep -n SC-008 requirements.md` → 仅 `:300` 与 `:316`。 |
| `F-06` | 内部不一致 | 探测实现边界 → plan → tasks | **MEDIUM** | `requirements.md:236`（A-04）、`:196`（FR-021）vs `:180`（FR-011） | A-04 写探测「MUST NOT 占用端口、MUST NOT 启动任何常驻或一次性进程（FR-011）」，FR-021 写「对**探测**不在允许之列（探测零副作用且 MUST NOT 占用端口，FR-011）」；而 FR-011 只禁「跨运行的能力缓存、能力 registry、守护进程或端口占用」，一次性进程禁令不在被引用的条款内。 | — | FR-011（`:180`）的禁令成员集 4 项，不含「一次性进程」；两处引用同一条款承载不同义务。 |
| `B-06` | 歧义 | 探测实现与 SC-003（`final` 成功判据，依赖「零副作用」封闭清单声明） | **HIGH** | `requirements.md:177`（FR-008）、`:180`（FR-011）、`:236`（A-04）、`:90`（US2 AS1）、`:158`（Edge Case）、`:82`（US2 正文） | FR-008 列三项且只禁「常驻进程」（不写工作树 / 不启动常驻进程 / 不改变子代理或宿主状态）；FR-011 列四项（缓存 / registry / 守护进程 / 端口）且不含工作树；A-04 加「常驻**或一次性**进程」；US2 AS1 退回「零写入、零常驻进程」两项；Edge Case `:158` 写「零副作用且 MUST NOT 占用端口」。 | — | 元素集复算 3（`:177`）/ 4（`:180`）/ 4+（`:236`）/ 2（`:90`）/ 2（`:158`），五处互不相同；无一处声明以哪一处为封闭枚举（`:82` 复述与 `:177` 同集，不构成第六处互异元素集）。SC-003 为 `final` 成功判据且依赖「零副作用」这一封闭清单声明，按 owner `detection-and-severity.md` § Containment claims，承载成功判据的封闭清单声明记 untestable acceptance criterion，故 severity 由 MEDIUM 上调为 HIGH。 |
| `B-07` | 歧义 | 通道分类 owner 页 → SC-001 / SC-004 | **MEDIUM** | `requirements.md:167`（FR-001）、`:178`（FR-009）、`:296`（SC-004） | 「封闭」要求成员集固定，「至少」允许扩集，同句后半段又要求新增成员走 owner 页修订；需求未给出「封闭」与「至少」并存时新增成员究竟走修订还是被自动允许。FR-009 的「至少区分两种」与 SC-004 预设的恰好三值（支持 / 不支持 / 无法判定）是同型问题。 | — | FR-001 一句内并存「封闭」「至少」「MUST 走 owner 页修订」三种约束；SC-004（`:296`）的夹具矩阵固定三值。 |
| `B-08` | 歧义 | FR-015 → 协议形态采纳判据（与 wp01-F001 同源） | **MEDIUM** | `requirements.md:187`、`:157`、`:339` | 若完成判定路径与通道无关，则没有载体能与它冲突；能冲突则管辖句需要限定。需求未把「通道管辖什么、绝对不管辖什么」写成可判定边界；`:339` 的 clarify 结论复述同一读法。 | — | 同一段内两句互为前提；`:157` 与 `:187` 的禁令依赖「可冲突」读法，而 `:187` 的管辖句依赖「无关」读法。 |
| `C-03` | 欠指定 | SC-008 / FR-005 / FR-007 → 验证门 | **MEDIUM** | `requirements.md:300`（SC-008）、`:171`（FR-005）、`:173`（FR-007）；`.specify/features/122-super-sub-channel.md:49`、`:51` | SC-008 以「若引入新回传载体」为前件；本线 plan 裁决不引入新回传载体（features/122:51），需求未说明前件不成立时记为 pass、not-applicable 还是 vacuous；FR-005 / FR-007 的 owner 页修订义务被推给「后续特性」（features/122:49）。 | — | SC-008 标 `**Path**: supporting` 且带条件前件；features/122:49「协议承载留待后续特性，届时履行 FR-005 / FR-007 的 owner 页修订义务」。 |
| `C-04` | 欠指定 | SC-002（final 判据） | **MEDIUM** | `requirements.md:294`（SC-002）、`:186`（FR-014）、`:70`、`:74` | SC-002 写「任取一条本特性引入后产生的派发记录」，未说明总体、抽样条数、是否必须覆盖两条通道、由谁判定「可解析」；FR-014 与 SC-002 都用「可解析」作判据词但未给解析对象、解析器或失败读法。 | — | `grep -n 可解析 requirements.md` → 6 处（`:70`/`:74`/`:92`/`:149`/`:266`/`:294`），无一处给解析深度；SC-002 的抽样动词为「任取一条」。 |
| `C-05` | 欠指定 | SC-003（final 判据） | **MEDIUM** | `requirements.md:295`（SC-003）、`:311`（SC-003 Source） | 判据写「输出与退出码逐字节相同」，但「输出」未指名对象；若它是探测记录，记录形态里的时间戳类字段使逐字节相同按构造不可达。 | — | `:295` 与 `:311` 均未指名比较对象；`:311` 只写「探测命令、≥3 次输出与退出码、探测前后 `git status --porcelain` 读数」。 |
| `C-06` | 欠指定 | 记录 schema → SC-002 / SC-004 | **MEDIUM** | `requirements.md:227`（Key Entities: Capability Reading）、`:186`（FR-014）、`:228`、`:268`、`:294`（SC-002） | 需求只用中文散文写「支持 / 不支持 / 无法判定」，全文对 `supported` / `unsupported` / `undetermined` 的命中数为 0；FR-014 要求回退记录含「能力读数指针」、SC-002 要求该指针可解析，但需求从未说明被指向的记录存在哪里、保留多久、重试时是否覆写、缺该字段的既有记录如何读。 | — | `grep -c 'supported\\|unsupported\\|undetermined' requirements.md` → 0；`grep -n 能力读数指针 requirements.md` → 7 处（`:99`/`:108`/`:186`/`:224`/`:228`/`:268`/`:331`），无一处给存储位置或生命周期。 |
| `E-06` | 覆盖缺口 | Edge Cases → 任务分解 | **MEDIUM** | `requirements.md:151`、`:152`、`:153`（Edge Cases） | `:151`（协议通道中途失效不得推断为取消）、`:152`（父方与子方通道身份记录不一致 → 具名冲突行）、`:153`（重试即新 label，旧尝试的通道读数不得当作当前结果）都是 MUST 语气义务，但 31 条 FR 无一承载。 | — | 三条边界条目在 FR-001…FR-031 中无对应条款；其义务对象（既有结算契约、具名冲突行、label 语义）未映射到任何 FR。 |
| `C-07` | 欠指定 | 特性治理待办 → 后续阶段 | **MEDIUM** | `requirements.md:30`（095 / 019 反向交叉引用）、`:224` 与 `:342`（词汇表登记）；`.specify/features/122-super-sub-channel.md:81`–`:85` | 两处都只写成待办散文（「交由 plan 阶段或驱动处置」），未指定由谁、在哪个阶段处置，也未给出登记落地前由什么规则约束；详情文件 Status Tracking 三行（requirements / clarify / plan）均未记该待办的处置。095 / 019 详情文件在本读域外，**cross-domain**，本包不核其是否已落地。 | — | `:30` 与 `:224`/`:342` 的待办无 owner 字段；features/122:83–:85 三行无该待办记录。 |
| `B-09` | 歧义 | 既有 runner 的改动边界 → FR-027 / SC-009 | **MEDIUM** | `requirements.md:154`、`:218`（Out of Scope） | `:154` 写「不得为此新建第二 runner；按回退处理并记录，**或**按 owner 页修订扩展既有 runner（由 plan 阶段裁定）」——一个 MUST NOT 之后跟一个由下游裁定的二选一，需求本身没有给出裁定规则；Out of Scope `:218` 写「重做派发机制、前置检查或派发配方（归 060 / 061 / 104）」，与「扩展既有 runner」读法相抵。 | — | `:154` 的析取式无判据；`:218` 与 `:154` 的后半支指向相反方向。 |
| `B-10` | 歧义 | 通道分类 owner 页的术语边界 → SC-001 | **MEDIUM** | `requirements.md:42`（现状锚点）、`:224`（Key Entities）、`:342`（Clarifications） | 本规格至少承载三种「通道」：通信通道（本特性）、反馈通道（`.specify/glossary.md`，特性 068）、以及 `:42` 从 owner 页 § Zero Second Mechanism 引入的「**transport** 或通知通道」；消歧规则只覆盖前两种，第三种未被登记。 | — | `:224` 与 `:342` 的消歧对象为 {通信通道, 反馈通道}；`grep -n 通知通道 requirements.md` → 仅 `:42` 一处。 |
| `E-07` | 覆盖缺口 | FR-025 → 词汇表登记（与 wp01-F029 同源） | **MEDIUM** | `requirements.md:224`、`:342`、`:200`（FR-025） | 该边界只作为 Key Entities 的散注与 Clarifications 的一条「非提问的规范化动作」存在；FR-025 只规定命名来源顺序与协议名官方写法（A2A / ACP），不承载该边界，因此无 owner 与验收判据。 | — | `grep -n 反馈通道 requirements.md` → 2 处（`:224`、`:342`），均非 FR；FR-025（`:200`）无该边界。 |
| `G-02` | 特性链接问题 | 特性注册表 → 阶段判读 | **MEDIUM** | `.specify/features/122-super-sub-channel.md:18` vs `:8`、`:31`、`:81`–`:85`；`checklists/requirements-quality-20261209.md:7` | 详情文件 `:18` 写「No review yet — this feature is at the clarify stage」，而同文件 `:8`/`:31` 记 plan 已落盘、Status Tracking（`:81`–`:85`）末行为 plan；同域的 quality checklist `:7` 记 `tasks.md`（58 任务行 / 79 绿点）已在位，而 Status Tracking 无 tasks 行。 | — | features/122:18 与 :85 相差两个阶段；quality checklist:7 记 tasks.md 存在；features/122 Status Tracking 三行（requirements / clarify / plan），无 tasks 行。 |
| `C-08` | 欠指定 | SC-013（supporting 判据） | **MEDIUM** | `requirements.md:305`（SC-013）、`:208`（FR-030）、`:250`（调研问题 7） | 判据要求「每条外部事实带 URL、发布/更新日期与访问日期」且「问题逐条可对应」，但需求未说明「来源未标注日期」这一占位写法是否满足日期腿，也未说明「逐条对应」在调研问题被拆成子小节时如何判。 | — | `:305` 的两项判据均无计数单位；`:250` 的调研问题 7 只问采集方法，未给验收读法。 |

> `Recommendation` 列：四个 worker 包均未产出 recommendation 字段，归并者不得发明补救编辑（owner §9「Do not apply them automatically」），故填 `—`，留待 next-actions 步骤。`Evidence` 列为 owner §6 七列之外的扩展列，用于保留 verdict 已核验的证据链；owner §6 的七列全部在场。

## 2. analyze-wp02 — 读域：`plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`

- attempt `wp02-a1-w1`；verdict `pass`；本节 findings 31 条（主表 5 / 溢出 26）
- 节内排序：原 finding id 字典序（`wp02-F005` 定稿时弃用，编号未回填，故 `F004` 与 `F006` 之间有一处空缺）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation | Evidence（worker 原值） |
|---|---|---|---|---|---|---|---|
| `F-09` | 内部不一致 | `计划 → 任务 / 实现`（owner 页通道节的封闭理由域经 C-009 落实现） | **MEDIUM** | `.specify/specs/122-super-sub-channel/data-model.md:32`（声明）· `:37-45`（表） | 同一制品内，字段说明声明 `capability_reason` 为「封闭七值」，其下的读数↔理由对应表实际枚举 8 个互异值。 | — | 表 7 行（`:39`…`:45`）中 `:45` 一行并列两个值 `surface-unreadable` / `surface-timeout`；逐值计数 = `cli-not-found`、`no-protocol-surface-declared`、`transport-conflicts-completion-path`、`envelope-requires-port`、`admissible-carrier-declared`、`envelope-unverifiable`、`surface-unreadable`、`surface-timeout` = **8**。声明值 **7**。 |
| `C-09` | 欠指定 | SC-003（`feature-ref.md:104`）→ tasks / verification | **HIGH** | `data-model.md:97`（`probed_at`）· `data-model.md:100`（逐字节相同）· `feature-ref.md:104`（SC-003）· `data-model.md:99`（记录由调用方写入） | E-4 含 `probed_at`（UTC 时间戳），而 SC-003 与 `data-model.md:100` 都要求「同一 CLI 与同一输入重复探测，输出与退出码逐字节相同」；制品未声明 `probed_at` 由探测输出还是由调用方写入。 | — | `data-model.md:99` 只说「探测记录由**调用方**在派发前写入既有派发日志目录；探测动作本身不写盘」，未界定 `probed_at` 的产出方。若由探测输出，则逐字节相同不成立（时间戳随运行变化）；若由调用方补写，则探测输出可逐字节相同而**记录**不可。两种读法在读域内均无判据。 |
| `F-10` | 内部不一致 | SC-003（`feature-ref.md:104`）+ EP-008（`plan.md:315`）→ tasks / verification | **HIGH** | `plan.md:27`（Performance Goals）· `data-model.md:45`（`surface-timeout`）· `data-model.md:100` · `plan.md:315`（EP-008 `verified`） | 探测被规定为「扫描时间上界是探测脚本的一个声明常量；超出即 `undetermined` / `surface-timeout`」，而同一批制品要求同一输入的探测输出逐字节相同；墙钟上界使读数依赖机器负载。 | — | `plan.md:27` 与 `data-model.md:45` 把 `surface-timeout` 定义为「扫描超出声明的时间上界」→ `undetermined`；`data-model.md:100` 与 `feature-ref.md:104` 要求 ≥3 次逐字节相同。EP-008（`plan.md:315`）以「三次扫描输出 SHA-256 逐字节相同（`4719e457…`）」为 `verified` 证据，该证据不含时间维度，未覆盖超时分支。 |
| `F-11` | 内部不一致 | C-070 验证门（`contracts/engineering-discipline.contract.md`，读域外）→ tasks / verification | **HIGH** | `plan.md:288` · `plan.md:289` | 同一条 F9 记录内，「本特性触及其中三个文件」具名 3 个文件，紧接的实测基线与判据却都以「这五个文件」/「本次触及的五个文件」为对象；第 5 个（及第 4 个）文件在读域内无任何具名。 | — | `plan.md:288` 具名 `shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`skills/internal/run-agent/SKILL.md`（3 项），随后写「**实现入口实测基线（2026-12-09）：这五个文件的命中数均为 0**」；`plan.md:289` 再写「本特性的判据因此写成「本次触及的五个文件命中数不增」（C-070）」。判据所依赖的允许增量集合因此不可机械推导（对照 `closed-set-claims.md`，本包按指针引用其判据，不复述）。 |
| `F-12` | 内部不一致 | 跨特性重叠预检消费面 → tasks | **MEDIUM** | `feature-ref.md:29` · `feature-ref.md:17-27`（表）· `plan.md:29` · `plan.md:362` | 共享交付根的数量在 feature-ref 的散文中为 7，在其自身表格与 plan 的两处声明中为 9。 | — | `feature-ref.md:17-27` 表体 9 行（1 `create` + 8 `modify`）；`feature-ref.md:29` 写「上列**七个**交付根下**不新建任何平行定义页**」；`plan.md:29` 写「9 个共享交付根文件（1 个新建脚本 + 8 处修改）」；`plan.md:362` 写「9 个共享交付根路径」。`feature-ref.md:29` 同句还写「唯一新建文件是上表第三行的探测脚本」——第三行确为 `scripts/python/channel-probe.py`，与 9 行表自洽，故「七个」为孤立漂移。 |

> `Recommendation` 列：四个 worker 包均未产出 recommendation 字段，归并者不得发明补救编辑（owner §9「Do not apply them automatically」），故填 `—`，留待 next-actions 步骤。`Evidence` 列为 owner §6 七列之外的扩展列，用于保留 verdict 已核验的证据链；owner §6 的七列全部在场。

## 3. analyze-wp03 — 读域：`contracts/`（6 份 / 79 条款）、`tasks.md`（58 任务行）

- attempt `wp03-a1-w1`；verdict `pass`；本节 findings 21 条（主表 5 / 溢出 16）
- 节内排序：原 finding id 字典序

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation | Evidence（worker 原值） |
|---|---|---|---|---|---|---|---|
| `F-22` | inconsistency | 计划 → 任务 / 实现（T012 的断言与 T014 的实现将按不同阶数落地） | **HIGH** | `.specify/specs/122-super-sub-channel/contracts/capability-probe.contract.md:19`（C-024）↔ `tasks.md:172`（T012）、`tasks.md:180`（T014） | 同一封闭探测阶梯在三处给出三个不同的阶数：契约编号 ①②③④（4 阶，④ 内含 3 个子分支 = 6 个具名结果），T012 与 T014 均写「五阶 / 五阶梯」，T014 自身又枚举 6 个结果分支。 | — | C-024 文本含 4 个序号标记（①②③④）；`tasks.md:172` 「封闭阶梯五阶各有具名结果且无未命名分支（C-024）」；`tasks.md:180` 「实现 C-024 的封闭五阶梯」后列 6 条 `读数/理由` 对。 |
| `F-23` | inconsistency | 任务 → 实现（完成门按字面检查无法通过） | **HIGH** | `tasks.md:36`（GATE-7）↔ `tasks.md:24`（DoD-8） | GATE-7 的检查命令把 `shared/definitions/superagent-definitions.md` 列入「`git diff` 输出为空」的对象集，而同一行的括号说明自认该文件整文件 diff 因新增通道节而**非空**；DoD-8 对同一对象正确地只取 § Carrier Evidence 与 § Termination 两段。两处对同一对象给出互斥的比较单位。 | — | `tasks.md:36` check 字面量含 `git diff -- shared/definitions/superagent-definitions.md …` 且要求「输出为空」，同行括号写「owner 页整文件 diff 因新增通道节而**非空**」；`tasks.md:24` DoD-8 的对象写作「owner 页 § Carrier Evidence 与 § Termination」。T008（`tasks.md:150`）就地新增通道节，故整文件 diff 必非空。 |
| `B-16` | ambiguity | 计划 → 任务 / 实现（C-001 与 T011 的断言可能自始不可满足） | **HIGH** | `contracts/channel-owner.contract.md:11`（C-001）、`:93`（守卫义务）↔ `tasks.md:158`（T011） | C-001 的「全仓定义性正文计数恰为 1」判据的扫描范围写作「`.specify/` 运行时副本」，未区分「整个 `.specify/`」与「镜像子树（`.specify/shared/`、`.specify/scripts/`、`.specify/skills/`）」；按前者读法，本特性自己的契约文件即是非 owner 文件且已含成员集规范性正文，计数为 1 不可达，且 C-001 的逆样本条件已被本仓自身满足。 | — | C-002（`:13`）在契约内写「成员集 MUST 恰为两个机器标识 `protocol`（协议通道）与 `stdio`（标准流通道）」；C-009（`:27–45`）在契约内完整给出两张封闭表；`tasks.md:142`（T006）同样枚举 `protocol` / `stdio`。C-001 逆样本（`:93`）为「在任一非 owner 文件种植一份成员枚举 → 红」，而 `.specify/specs/122-super-sub-channel/contracts/channel-owner.contract.md` 即是这样的非 owner 文件。T011（`tasks.md:158`）复述同一扫描范围并断言计数为 1。 |
| `F-24` | inconsistency | 计划 → 任务 / 实现（T014 按此指针实现阶梯第 ④ 阶） | **HIGH** | `contracts/capability-probe.contract.md:19`（C-024）、`:7`（契约头） | C-024 的第 ④ 阶写「按 C-010 的载体形态表取读数与理由」，但载体形态判定表由 C-009 表二拥有；C-010 是「读数来源唯一性」，不含任何表。同一错指在契约头重复一次。 | — | `channel-owner.contract.md:36–43` 表二标题为「载体形态判定表（按载体形态成键）」，位于 C-009 条款体内；`channel-owner.contract.md:47` C-010 标题为「读数来源唯一性」，全文无表。`capability-probe.contract.md:7` 写「也不拥有协议标记集与载体形态表（归同一契约的 C-009 / C-010）」——同一句内 C-009 正确、C-010 错误，且「同一契约」指代不明（capability-probe 自身不含表）。 |
| `A-02` | duplication | 计划 → 任务 / 实现 | **HIGH** | `contracts/channel-owner.contract.md:49`（C-011）、`:57`（C-015）；`contracts/channel-selection.contract.md:29`（C-044）；`contracts/engineering-discipline.contract.md:11`（C-055） | 「不新建第二状态面 / 第二 registry / 第二存储根」这一义务在四条分属三份契约的条款中各定义一次，成员集互不相同；承担机械审计的 C-055 成员集不含 C-015 的第二渲染器、派发器、transport、通知通道、持久化根，故一个新增通知通道或第二渲染器的变更集可同时通过 C-055 审计并违反 C-015。 | — | C-011 成员集 = {第二状态面, 第二 registry, 第二存储根}；C-044 = {第二状态面, 第二 registry, 第二存储根, 通道专用日志根}；C-015 = {持久化根, registry, 第二渲染器, 派发器, 调度器, 队列, transport, 通知通道}；C-055 = {常驻服务, 守护进程, 调度器, 第二 registry, 第二状态面, 集成队列, 第二 ownership}（`:66` 守卫义务复述同一 7 成员集）。T038（`tasks.md:282`）与 T057（`tasks.md:330`）按 C-055 的 7 成员集计数；C-015 的唯一计划测试是 `test_communication_channel.py::test_zero_second_mechanism_reconciliation`（owner 页文本在场断言），无变更集审计。 |

> `Recommendation` 列：四个 worker 包均未产出 recommendation 字段，归并者不得发明补救编辑（owner §9「Do not apply them automatically」），故填 `—`，留待 next-actions 步骤。`Evidence` 列为 owner §6 七列之外的扩展列，用于保留 verdict 已核验的证据链；owner §6 的七列全部在场。

## 4. analyze-wp04 — 读域：`research.md`；框架 owner 页只读交叉核对（`shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`.specify/constitution.md`、`skills/internal/run-agent/SKILL.md`、`skills/internal/run-agent/references/dispatch-preflight.md`、`skills/external/sdd-loop-driver/references/dispatch-recipes.md`、`skills/external/sdd-loop-driver/scripts/stage-runner.sh`、`skills/internal/create-team/scripts/dispatch.sh`）

- attempt `wp04-a1-w1`；verdict `pass`；本节 findings 19 条（主表 7 / 溢出 12）
- 节内排序：原 finding id 字典序

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation | Evidence（worker 原值） |
|---|---|---|---|---|---|---|---|
| `A-09` | 重复定义（宪法 XIV「MUST NOT restate the owner's table, threshold literal, or enumeration」） | research → plan → contracts → tasks → 实现（令牌集一旦漂移即静默分叉） | **CRITICAL** | `.specify/specs/122-super-sub-channel/research.md:170`（对照自述 `:13`、`:162`） | `research.md` 在 Q2.a 映射表行首逐字复制了 `superagent-definitions.md:50` 拥有的四消息类封闭令牌全集，而同文件两处自述「不复制这些表」。 | — | `:170` 行首为 ``四类消息（`ack` / `answer` / `result` / `attention-escalation`）``，四个令牌与 owner 页 § Message classes 的封闭集完全一致；`:13`「本文件按路径引用 … 四类消息 … **不复制这些表**」、`:162`「本节不复制这些表」；该行论点是「A2A 没有这四个令牌的封闭分类」，论证不需要令牌本身。 |
| `A-10` | 重复定义 | research → plan → contracts → tasks | **HIGH** | `.specify/specs/122-super-sub-channel/research.md:168,169,171,179,180,182` | Q2 两张映射表以中文散文复述了 owner 页的下行七字段、上行五要素与结算七值三组封闭枚举，并附带「六个概念」「三个 A2A 没有的值」两处计数断言。 | — | `:168`/`:179` 列「父/子身份、角色声明、派发义务、深度、授权引用、回传通道」= owner 页 `:44` 七字段中的 7 项（合并两项）+ 计数「六个概念」；`:169`/`:180` 列「结果/交付路径、证据指针、显式异常行、并发读数三元组、返回执行体身份」= owner 页 `:48` 五要素全集；`:171`/`:182` 点名 `anomaly`/`silent-end`/`unknown` 三值并称「三个 A2A 没有的值」。三组均为 owner 页封闭枚举的副本，且计数可与 owner 页独立漂移。 |
| `F-30` | 内部不一致（跨条款矛盾，共享对象 = 能力探测的副作用边界） | contracts（C-022 零副作用）→ tasks → 探测脚本实现；若按「写盘」实现，则该脚本不再是只读脚本，宪法 XXI 的 `-h`/`--version`/未声明选项拒绝义务随之适用 | **HIGH** | `.specify/specs/122-super-sub-channel/research.md:223` 与 `:283`（对 `:295`） | 探测「不写盘」与「探测记录是既有派发日志目录下的逐件文件」两句对同一对象（能力探测）给出互斥判据。 | — | `:223`「探测只**读**一个文件 … 不与目标 CLI 建立任何会话、不写盘」；`:283`「探测只读一个文件 … 不写盘。因此探测零副作用与不占用端口两条硬边界**同时**满足」；`:295`「探测记录是既有派发日志目录下的逐件文件」。逐件文件落地即写盘。两句均未声明「由调用方而非探测脚本写记录」这一调和读法。 |
| `E-18` | 覆盖缺口（前置检查族缺第⑥项；记录面第二处） | research → plan → contracts → tasks → 派发前置链 | **HIGH** | `.specify/specs/122-super-sub-channel/research.md:214-219,276`（对 `skills/internal/run-agent/references/dispatch-preflight.md:7,13`） | 新增的 CLI 能力探测在框架既有前置检查唯一权威落点中没有声明落点，其记录面也与该落点声明的记录面不同。 | — | `dispatch-preflight.md:3`「本表是 preflight 的唯一权威落点——三技能侧仅存引用」，`:7` 规定结论「以**每项 ≤3 行摘要**写入调用方的状态脊/派发凭证的前置检查段」，`:13` 检查③已覆盖「子代理 CLI 可用性与版本」（`<cli> --version`）。`research.md:276` 把交付形态定为「一个只读探测脚本、既有脚本/配方的附加字段写入」，`:295` 把探测记录定为「既有派发日志目录下的逐件文件」——与 preflight 的状态脊/凭证记录面不同；`:291-297` 的 owner 页修订表**不含** `dispatch-preflight.md`。 |
| `B-18` | 歧义（宪法 XVIII Grounded Naming） | research → plan → contracts → tasks → attempt/载荷实现 | **HIGH** | `.specify/specs/122-super-sub-channel/research.md:231-238`（对 `shared/definitions/superagent-definitions.md:44`、`skills/internal/run-agent/SKILL.md:131-135`） | 新增的 `channel` / `channel_reason` 字段与既有下行七字段的第七项 `return_channel` 同名不同义，`research.md` 未声明两者关系。 | — | `superagent-definitions.md:44` 下行七字段第七项为 `return_channel`；`run-agent/SKILL.md:131-135` 在派发载荷中承载该七字段；`research.md:168`/`:179` 自己把「回传通道」列为七字段之一。`research.md:237-238` 的探测读数表新增 `channel` = `stdio`、`channel_reason` = `capability-unsupported`。同一派发链上两个 `channel` 词根字段，值域与语义均未对照声明。 |
| `B-19` | 歧义 | research → plan → contracts → tasks → attempt 记录实现 | **HIGH** | `.specify/specs/122-super-sub-channel/research.md:231-238,278`（对 `skills/internal/create-team/scripts/dispatch.sh:173`、`shared/definitions/superagent-definitions.md:120-125`） | 新增的 `carrier_shape` 与既有 attempt 记录的 `carrier` 字段构成两组近名封闭词表落在同一条记录上，关系未声明。 | — | `dispatch.sh:173` 写 `"carrier": "c2-subprocess"`；`superagent-definitions.md:122`/`:123` 另有 `c3-team-seat` / `c4-native`——`carrier` 是 C1–C6 派生词表。`research.md:278` 引入 `carrier_shape` 值域 `stdio-protocol` / `http-port-protocol` / `local-socket-protocol`（`:233` 读数 `stdio-protocol`）。两个词表近名、值域不交、是否正交未声明。 |
| `A-11` | 重复定义（框架层既存副本；本线改动面覆盖该文件） | 派发载荷构造 → 任何读取该清单的下游 | **HIGH** | `skills/internal/run-agent/SKILL.md:131-135` | 该块逐字列出下行七字段全部标识符，同时在同一句中声明「never copied here」，构成自相矛盾的第二份枚举。 | — | `:132-133` 列出 `parent_identity`、`child_label`、`role_declaration`、`dispatch_duty`、`depth_position`、`authority_ref`、`return_channel` 七项，与 `superagent-definitions.md:44` 全集一致；`:135` 结尾为「are never copied here」。owner 页 `:44` 是唯一所有者。`research.md:276` 声明本线交付形态含「既有脚本/配方的附加字段写入」，该文件在改动面内。 |

> `Recommendation` 列：四个 worker 包均未产出 recommendation 字段，归并者不得发明补救编辑（owner §9「Do not apply them automatically」），故填 `—`，留待 next-actions 步骤。`Evidence` 列为 owner §6 七列之外的扩展列，用于保留 verdict 已核验的证据链；owner §6 的七列全部在场。

## 5. 已驳回（refuted）记录

| 原 ID | 所在包 | verdict | 驳回证据指针 |
|---|---|---|---|
| `wp01-F017` | wp01 | 122-super-sub-channel-analyze-wp01-a1w2.verdict.json（checks[0] result=refuted severity_after=none） | templates/requirements-template.md:14-22 的 § Related Feature 只强制 Feature ID + Feature Name，无 Spec Path 字段；.specify/shared/workflow/feature-integration.md:83 中 Spec Path 仅为索引列职责；owner 特性严重级表的 HIGH 仅限「引用不存在的 feature ID/name」或「与索引/详情冲突」，二者均不成立 → 落入 DO-NOT-FLAG |

> 被驳回的 finding 已从主表与溢出摘要删除，仅保留本行；其原编号 `wp01-F017` 未重排（其余编号保持与 verdict 的逐条对照）。

## 6. 跨包重复判定（先声明先得）

- 判据（确定性）：两条 finding 构成「同一事实被两个包各自命中」，当且仅当它们指向**同一判定对象（同一 artifact 锚点）**且**同一缺陷类别**。
- 结果：**跨包抑制 0 条**。四个包的读域按文件级互斥切分（wp01=requirements+checklists+features；wp02=plan/data-model/quickstart/feature-ref；wp03=contracts+tasks；wp04=research+框架 owner 页），跨包同锚点重复在结构上不可能出现；实际候选对全部落在不同判定对象上。

| 候选对 | 共享的表面 | 判定对象差异 | 结论 |
|---|---|---|---|
| wp01-F007 ↔ wp03-F005 | 「零新增机制」成员集在多处互不相同 | wp01-F007 判定对象 = requirements 内 SC-007 判据的成员集（8 处复述 → 判据不可判定）；wp03-F005 判定对象 = 三份契约的 C-011/C-015/C-044/C-055 条款重复定义 + C-055 审计成员集漏 C-015 成员（审计漏洞）。两者锚点集合不相交，且 wp03-F005 含 wp01-F007 不具备的新事实（可同时通过 C-055 审计并违反 C-015）。 | 不抑制 |
| wp01-F026 ↔ wp02-F002 | SC-003「输出逐字节相同」× 时间戳字段 | wp01-F026 判定对象 = requirements:295/:311 的判据**未指名比较对象**；wp02-F002 判定对象 = data-model:97/:99 的 **`probed_at` 产出方未界定**。前者即使 data-model 界定了产出方仍成立，后者即使判据指名了对象仍成立。 | 不抑制 |
| wp01-F021 ↔ wp02-F003 | 探测零副作用 / 探测确定性 | wp01-F021 判定对象 = requirements 内「零副作用」元素集五处互异（封闭清单声明）；wp02-F003 判定对象 = plan.md:27 / data-model.md:45 的**墙钟时间上界**使读数依赖机器负载。 | 不抑制 |
| wp01-F008 ↔ wp03-F011 | 「计数=0 / diff 为空」类判据缺基线 referent | wp01-F008 判定对象 = requirements 的 SC-001/006/007/008/009/010 六条判据（其中 SC-009 为 `git diff` 为空）；wp03-F011 判定对象 = tasks.md:24/:36/:252/:294 与 carrier-and-settlement.contract.md:51 的**裸 `git diff` 判据**（工作树 vs 暂存区 vs commit）。锚点集合不相交。 | 不抑制 |
| wp02-F021 ↔ wp04-F002 | owner 页封闭集出现在非 owner 位置 | wp02-F021 判定对象 = data-model.md:92 / quickstart.md:40-41 的 `matched_protocol` / `carrier_shape` **缺投影声明**；wp04-F002 判定对象 = research.md:168-182 的**中文散文复述**七字段/五要素/结算值 + 计数断言。 | 不抑制 |
| wp04-F003 ↔ wp02-F002 | 探测「不写盘」vs 探测记录逐件文件 | wp04-F003 判定对象 = research.md:223/:283 与 :295 的互斥判据（research 内**缺**调和读法）；wp02-F002 判定对象 = data-model.md:99 **已给出**调和读法（调用方写入）但 `probed_at` 产出方仍未界定。方向相反。 | 不抑制 |
| wp01-F010 ↔ wp02-F012 | 派发声明 / `channel_preference` 字段 | wp01-F010 判定对象 = requirements 内「派发声明」**无字段名/取值域/缺省/owner**；wp02-F012 判定对象 = quickstart.md:16-24 的**读法三字段不足以支撑自身判据**（判据需 `channel_preference` 与 `capability_reading`）。 | 不抑制 |

> 上述 7 组候选对在 §11 Systemic Observations 中作为**簇级观察**聚合（owner §6：簇是跨行的模式，不是重定某一行的严重级的许可）。

## 7. Coverage Summary

### 7.1 确定性覆盖核算（`account-clause-coverage.py`，只读，未传 `--freeze`）

| 通道 | 读数 | 判定 |
|---|---|---|
| `status` | `baseline-missing` | **phase-visible problem**（见 §7.2） |
| `fr-uncovered` | FR universe 31 / claimed 31 / uncovered **0** | pass |
| 本特性条款（`clause.claimed`） | **79**（= 6 份契约的 C-001…C-079） | 与 wp03 独立复算一致 |
| 本特性未覆盖条款 | **0**（785 条 uncovered 全部属其它 spec 目录，本 spec 命中 0 条） | pass |
| `clause-uncovered`（全语料） | 785 / 3115（universe 3115 distinct names / 3134 ids） | fail，但**全部为其它特性**的条款，非本线缺口 |
| `clause-unparsable`（全语料） | 111 个文件无 clause id；其中 1 个声明了正向 form（parse doubt，不得读作 zero-and-covered） | fail，全语料级 |
| `coverage-baseline-delta` | baseline holds 0 names；0 条 uncovered 属 baseline-internal | fail（因 baseline 缺失） |
| `claims_outside_corpus` | 0 | pass |
| errors / warnings | 786 / 1 | — |

### 7.2 `baseline-missing`（owner SKILL.md §3 要求的 phase-visible problem + remedy）

- 引擎 `problems[0]` 原文：frozen baseline not found: `.specify/specs/122-super-sub-channel/coverage-baseline.txt` — an absent baseline is NOT an empty exemption list, so this run cannot judge the delta。
- owner `SKILL.md` §3 的 remedy：re-run `/speckit.tasks` to freeze `coverage-baseline.txt`（冻结基线是 `/speckit.tasks` 的职责 C-6；analyze 侧只消费，不得自行 `--freeze`）。
- 本线事实定位：`tasks.md:122` 的 **T003** 即是冻结该基线的任务行（`account-clause-coverage.py … --freeze > …/coverage-baseline.txt`），当前为 `- [ ]` 未执行；因此该状态是「implement 阶段任务尚未运行」，不是 analyze 输入缺陷。
- 归并者**未**执行 `--freeze`（owner §3 明禁），仅如实报告。

### 7.3 需求侧可追溯性（wp01 域内读数）

| 项 | 读数 | 来源 |
|---|---|---|
| FR 定义行 | 31（`FR-001`…`FR-031` 连续、无缺号、无重复） | wp01 机械读数 |
| SC 定义行 | 13（`SC-001`…`SC-013` 连续、无缺号、无重复） | wp01 机械读数 |
| SC 段对 `FR-NNN` 的引用计数 | **0** | wp01-F011（已并入主表） |
| 验收场景段对 `FR-NNN` 的引用计数 | **0** | wp01-F011 |
| RS 表 `FR` 列覆盖 | 28 / 31（缺 `FR-007` / `FR-019` / `FR-030`） | wp01-F012 |
| RS 表 `Joint acceptance` 列 SC 覆盖 | 11 / 13（缺 `SC-008` / `SC-013`） | wp01-F019 |
| 验收场景 / Edge Cases / Assumptions / RS 行 / EP 行 / 调研问题 | 19 / 12 / 8 / 10 / 7 / 7 | wp01 机械读数 |
| `NEEDS CLARIFICATION` 标记 | 0 | wp01 机械读数 |

### 7.4 任务侧覆盖（wp03 域内读数 + 归并者复算）

| 项 | 读数 | 来源 |
|---|---|---|
| 任务行（窄模式 `^- [ ] T[0-9]{3}`） | 58（`T001`…`T058` 唯一、无重号、无跳号） | wp03 机械读数 |
| 契约条款 → `[green:]` 认领 | 79 tag / 79 个不同 `(契约, 条款)` / 0 dangling / 0 collision / 0 uncovered | wp03 机械读数 |
| 契约 `可追溯性` 表行数 | 19+15+10+10+16+9 = 79，与条款定义一一对应 | wp03 机械读数 |
| 条款 → 计划测试模块 → 测试作者行 | 79 / 79 被显式点名 | wp03 机械读数 |
| 契约侧 FR 覆盖 | 31 / 31 全覆盖、无缺号 | wp03 机械读数 |
| `blockedBy` 依赖图 | wp03 记 55 条边全部可解析、0 自环、0 环、0 前向引用；verdict 复算记 79 条边、同样 0 缺陷 | wp03 + wp03 verdict（**两处边数读数不一致，见 §14 异常 3**） |
| Expected Artifact Set 成员 ↔ Plan-Derived Coverage 行 | 31 / 31 | tasks.md `:41`–`:78` |
| Plan-Derived Coverage 具名 owning task | 27 个不同任务行（58 行中） | 归并者复算 |
| 任务行含显式 `FR-NNN` | 18 / 58 | 归并者复算 |
| 任务行含 `[USn]` | 41 / 58 | 归并者复算 |
| 任务行含 `[green:]` | 6 / 58 | 归并者复算 |
| tests mode | ON（tasks.md `:9`，Principle IV；Principle VII 的 template-only 门不适用） | wp03 机械读数 |
| 零发现地板（owner §5.5 Zero-finding floor） | 不适用——本轮合并后 106 条 finding，非零发现 | — |

## 8. Feature Linkage Summary

| 项 | 索引（`.specify/features.md:133`） | 详情（`.specify/features/122-super-sub-channel.md`） | 需求（`requirements.md`） | 一致性 |
|---|---|---|---|---|
| Feature ID | `122` | `122` | `122` | 一致 |
| Name | Super↔Sub Communication Channel（协议优先 + stdio 回退） | 同 | 同（§ Related Feature） | 一致 |
| Status | `Planned` | `Planned`（`:6`） | `Draft`（`:5`/`:17`/`:30`/`:238`/`:333`/`:337` 共 6 处） | **不一致** → wp01-F016 |
| Last Updated | `2026-12-09`（记 `Draft → Planned` 迁移） | `2026-12-09`（plan：设计产物集落盘；状态 `Draft → Planned`） | — | 一致 |
| Details link | `.specify/features/122-super-sub-channel.md` | — | — | 在位 |
| Spec Path | `.specify/specs/122-super-sub-channel/requirements.md` | — | — | 在位（`wp01-F017` 就 Spec Path 字段被驳回） |
| 阶段记录（Status Tracking） | — | 3 行（requirements / clarify / plan），**无 tasks 行、无 checklist 行** | — | **不一致** → wp01-F033 |
| `## Latest Review` | — | 「No review yet — this feature is at the clarify stage」 | — | **过期**（plan / tasks / checklist 均已落盘）→ wp01-F033 |

### 8.1 Feature Linkage %（分母未由 owner 声明，故按可机械计算的比率分列）

| 比率 | 读数 | 说明 |
|---|---|---|
| 绑定存在性 | 索引行在位 + 详情文件在位 + 需求 § Related Feature 在位 = 3 / 3 | 绑定本身成立 |
| 状态断言一致性 | 0 / 6 | requirements.md 的 6 处状态断言全部为 `Draft`，注册表两处均为 `Planned` |
| 索引 ↔ 详情状态一致性 | 1 / 1 | 两处均 `Planned` |
| 阶段记录完整性 | 3 / 4 | 已达阶段为 requirements / clarify / plan / tasks（+ checklist），Status Tracking 只记 3 行 |
| 置信度 | high（ID / Name / Spec Path / Details link 全部互指且在位） | owner §4 feature linkage model 的 confidence 读数 |

> owner §6 Metrics 要求一个 `Feature Linkage %` 单值，但未声明分母；归并者不发明分母，故给出上列四个可机械复算的比率。

## 9. Constitution Alignment Issues

| ID | 原 ID | 严重级 | 声明类别 | 被引宪法原则 | 判定对象 |
|---|---|---|---|---|---|
| `A-09` | `wp04-F001` | **CRITICAL** | 重复定义（宪法 XIV「MUST NOT restate the owner's table, threshold literal, or enumeration」） | XIV · One Source Of Truth | `.specify/specs/122-super-sub-channel/research.md:170`（对照自述 `:13`、`:162`） |
| `B-18` | `wp04-F005` | **HIGH** | 歧义（宪法 XVIII Grounded Naming） | XVIII · Grounded Naming | `.specify/specs/122-super-sub-channel/research.md:231-238`（对 `shared/definitions/superagent-definitions.md:44`、`skills/internal/run-agent/SKILL.md:131-135`） |
| `B-20` | `wp04-F010` | **MEDIUM** | 歧义（宪法 XVIII Grounded Naming） | XVIII · Grounded Naming | `.specify/specs/122-super-sub-channel/research.md:218`（对 `:210`、`:429`） |

- 四个包中**没有**任何 finding 的声明类别为「宪法冲突 / constitution alignment」（wp03 的 §3 零发现声明另记「宪法冲突 0 条」，wp04 的 CRITICAL 走的是重复定义类别）。
- 上表三条是**类别中引用了宪法原则**的 finding；其严重级由 wp04 verdict 逐条确认（`wp04-F001`=CRITICAL、`wp04-F005`=HIGH、`wp04-F010`=MEDIUM），归并者按 verdict 采信，**未**重定严重级。
- 该读数与 owner「Constitution violations are always CRITICAL」之间存在待裁定张力，见 §14 异常 2。
- 另：`wp02-F019` 与 `wp02-F031` 把 `.specify/constitution.md` 只读用作**判据**（plan 的释义 / Principle 列标签与宪法标题的逐字比对），不构成宪法对齐发现。

## 10. Unmapped Tasks

- 判据（确定性，仅使用制品已声明的映射面）：任务行若在**行内**带 `[USn]` / `FR-NNN` / `SC-NNN` / `C-NNN` / `DoD-n` / `GATE-n` / `[green:]` 任一需求侧锚点，**或**在 `tasks.md` § Plan-Derived Coverage 表（`Owning task(s)` 列或 `Note` 列）被具名，则记为已映射。
- 结果：58 行中 **53 行已映射**，**5 行无任何需求侧锚点**。

| 任务行 | 行号 | 内容性质 | 需求侧锚点 |
|---|---|---|---|
| `T001` | `tasks.md:118` | 改前基线冻结（`notes/pre-change-measurements.md`；含失败测试基线名单捕获） | 无（行内无 FR/SC/C/DoD/GATE；未被 Plan-Derived Coverage 具名） |
| `T002` | `tasks.md:120` | 镜像漂移基线冻结（`notes/baseline-mirror-check.txt`） | 无 |
| `T003` | `tasks.md:122` | 条款覆盖基线冻结（`coverage-baseline.txt`，即 §7.2 的 remedy 承载行） | 无 |
| `T004` | `tasks.md:124` | `notes/red-first-evidence.md` 骨架（schema 按指针归 `acceptance-hardening.md`） | 无 |
| `T048` | `tasks.md:312` | 全量镜像收口（`sync-mirrors.py --write/--check` + 逐对 `diff -q`） | 无 |

> 这 5 行是**过程/证据行**（基线冻结、镜像收口、红先行骨架），不是需求实现行；它们在 `tasks.md` 内没有需求侧锚点，制品也未声明其需求归属。归并者不为其发明映射，仅如实列出。
> `T005`（夹具）与 `T051`（含 `SC-012`）虽同样无 `[USn]`，但分别带 `C-NNN` 条款引用与 `SC-012`，故记为已映射。

## 11. Systemic Observations

> owner §6：把若干指向同一弱面的 MEDIUM 聚合为一条簇级观察，**不因此抬高任何单行的严重级**。

| 簇 | 成员（新 ID） | 共同弱面 |
|---|---|---|
| SC-003 确定性判据族 | `B-03` / `C-05` / `C-09` / `F-10` / `C-14` | 同一条 `final` 判据 SC-003（同一 CLI / 同一输入重复探测，输出与退出码逐字节相同 + 探测前后工作树读数）在四个域各被命中一次：比较对象未指名、时间戳产出方未界定、墙钟上界使读数非确定、工作树判据自相矛盾、门禁对象范围与任务行不一致。判据本身尚不可测。 |
| 封闭清单 / containment claim 不可判定族 | `B-02` / `C-01` / `F-23` / `B-16` / `A-02` / `C-13` | 「计数 = 1 / 计数 = 0 / diff 为空 / 零新增机制」类声明缺基线 referent、比较单位或扫描范围；`closed-set-claims.md` 的三要素在需求、契约、任务三层同时缺席。 |
| owner 页封闭集的非 owner 副本族 | `A-09` / `A-10` / `A-11` / `A-12` / `A-01` / `A-07` | 四类消息令牌、下行七字段、上行五要素、结算七值、载体形态表、探测阶梯枚举在 research / data-model / quickstart / tasks / 框架脚本中各自留下第二份副本或缺投影声明。 |
| 声明计数 vs 实际枚举漂移族 | `F-09` / `F-12` / `F-13` / `F-14` / `F-22` / `F-25` | 同一制品内「封闭七值 / 七个交付根 / 五个依赖详情文件 / 四件套 / 五阶」等计数词与实际枚举成员数不符，或头行声明集合与实引集合不符。 |
| 阶段记录与状态漂移族 | `G-01` / `G-02` / `F-05` | 需求侧 6 处状态断言、详情文件 `## Latest Review` 的阶段陈述、requirements 阶段清单的 `[x]` 效力，三者各自停留在更早的阶段读数上。 |
| 判别证据不具判别力族 | `C-10` / `C-11` / `C-12` / `E-13` | 四条 Decision Tension 中 T-003 / T-004 的 `discriminating_evidence` 止于二值结果空间、在两极下同判、或以违反自身决策为前提；`expected_sacrifice` 后半段无成功判据承载。（`validate-decision-tensions.py` 六标签裁决为 0，故本簇全部为标签域外的内容观察，一律 MEDIUM。） |

> 簇成员中 `wp01-F009` / `wp01-F026` / `wp02-F002` / `wp02-F003` / `wp03-F020` 亦即 §6 中判定为「不抑制」的候选对；簇级聚合不改变任一行的严重级。

## 12. Metrics

| 指标 | 读数 |
|---|---|
| Total Reqs | **31 FR + 13 SC**（另有 19 验收场景 / 12 Edge Cases / 8 Assumptions / 10 RS 行 / 7 EP 行 / 7 调研问题） |
| Tasks | **58** 任务行（`T001`…`T058`） |
| 契约条款 | **79**（6 份契约，C-001…C-079） |
| Coverage % — FR（引擎 `fr-uncovered`） | **100%**（31 / 31 claimed，uncovered 0） |
| Coverage % — 本特性条款 | **100%**（79 / 79 被 `[green:]` 认领，本 spec 未覆盖 0） |
| Coverage % — Expected Artifact Set | **100%**（31 / 31 成员在 Plan-Derived Coverage 有 owning task） |
| Coverage % — 需求内 FR→SC 可追溯 | **0%**（SC 段与验收场景段对 `FR-NNN` 引用计数均为 0；RS 表桥覆盖 28 / 31 = 90.3%） |
| Feature Linkage % | 见 §8.1（四个可机械复算比率；owner 未声明单值分母） |
| Ambiguity 条数 | **20** |
| Duplication 条数 | **12** |
| Inconsistency 条数 | **33** |
| Coverage-gap 条数 | **23** |
| Underspecification 条数 | **16** |
| Feature-linkage 条数 | **2** |
| Critical 条数 | **1** |
| 合并 finding 总数 | **106** |
| 已驳回条数 | **1** |
| 跨包抑制条数 | **0** |
| 验证波覆盖率（CRITICAL/HIGH） | **32 / 32 = 100%**（1 CRITICAL + 31 HIGH 全部有 verdict check；`propagation_surface=none` 的 9 行全为 LOW，无越上限行） |
| 降级/调整率（owner §5.5 要求报告的 metric） | 派发验证 32 条 C/H → confirmed 30 / severity-adjusted 2 / reject 0；**调整率 6.25%**（`wp01-F021` 上调、`wp02-F001` 下调）。另 `wp01-F017` 在 a1-w1 波被 refuted（该条为 HIGH）。 |

> 降级率读数按 owner §5.5「Downgrade rate is a reported metric」如实给出；本轮调整率 6.25%，不构成「检测过度评级」的证据，也未被吸收为静默修正。

## 13. 清单问责（H pass）处置表

- owner `SKILL.md` §5 H：每个未勾选的 `[Gap]` 条目 MUST 被 raise 为 finding，或带机器可核的处置标记；报告 MUST 使 `unchecked + unraised + undispositioned = 0` 可观察，非零则**阻断 analyze 门**。
- 读数：`checklists/requirements.md` 未勾选 **0** 条（17 条全部 `[X]`）；`checklists/requirements-quality-20261209.md` 未勾选 **40** 条，其中带 `Gap` 标签的 **16** 条。H pass 的绑定集合 = 16 条。

| CHK | 标签 | 处置标记 |
|---|---|---|
| `CHK001` | Completeness, Gap, Req §FR-003 / §SC-004 | `CHK001 disposition: raised-as-finding C-02`（原 `wp01-F010`） |
| `CHK002` | Completeness, Gap, Req §FR-009 / §Key Entities | `CHK002 disposition: raised-as-finding C-06`（原 `wp01-F027`） |
| `CHK003` | Completeness, Gap, Req §FR-014 / §SC-002 | `CHK003 disposition: raised-as-finding C-06`（原 `wp01-F027`） |
| `CHK004` | Completeness, Gap, Req §Success Criteria / §RS-001…RS-010 | `CHK004 disposition: raised-as-finding E-02`（原 `wp01-F011`） |
| `CHK005` | Completeness, Gap, Req §FR-013 / §US2 AS1 / §US3 AS1 | `CHK005 disposition: raised-as-finding F-01`（原 `wp01-F001`） |
| `CHK006` | Completeness, Gap, Req §FR-031 / §SC-012 | **未处置**（`CHK006 disposition:` 缺） |
| `CHK007` | Completeness, Gap, Req §Edge Cases | `CHK007 disposition: raised-as-finding E-06`（原 `wp01-F028`） |
| `CHK008` | Completeness, Gap, Req §Related Feature / §Key Entities / §Clarifications | `CHK008 disposition: raised-as-finding C-07`（原 `wp01-F029`） |
| `CHK024` | Consistency, Gap, Req §FR-025 / §Key Entities / §Clarifications:342 | `CHK024 disposition: raised-as-finding E-07`（原 `wp01-F032`） |
| `CHK026` | Measurability, Gap, Req §SC-001 / §SC-006 / §SC-007 / §SC-008 / §SC-009 | `CHK026 disposition: raised-as-finding C-01`（原 `wp01-F008`） |
| `CHK030` | Measurability, Gap, Req §SC-002 | `CHK030 disposition: raised-as-finding C-04`（原 `wp01-F025`） |
| `CHK031` | Measurability, Gap, Req §SC-005 / §SC-008 | `CHK031 disposition: raised-as-finding E-01`（原 `wp01-F002`） |
| `CHK035` | Coverage, Gap, Req §Edge Cases | `CHK035 disposition: raised-as-finding F-01`（原 `wp01-F001`） |
| `CHK036` | Coverage, Gap, Req §Edge Cases:150-151 | **未处置**（`CHK036 disposition:` 缺） |
| `CHK037` | Edge Cases, Gap, Req §FR-022 / §Edge Cases:156 | **未处置**（`CHK037 disposition:` 缺） |
| `CHK040` | Non-Functional, Gap, Req §FR-008 / §FR-009 / §Edge Cases:149 | **未处置**（`CHK040 disposition:` 缺） |

### 13.1 H pass 计数（owner 要求可观察）

| 项 | 条数 |
|---|---|
| 未勾选 `[Gap]` 条目（unchecked） | 16 |
| 已 raise 为 finding（raised） | 12 |
| 已带 `covered-by` 处置标记（dispositioned） | 0 |
| **未 raise 且未处置（undispositioned）** | **4**（`CHK006` / `CHK036` / `CHK037` / `CHK040`） |
| **residual = unchecked 中既未 raise 也未 dispositioned** | **4 ≠ 0** |

- 四个 worker 包中，`wp01` 明确把 `CHK006` / `CHK011` / `CHK014` / `CHK027` / `CHK032` / `CHK036` / `CHK037` / `CHK039` / `CHK040` 列为「本包未重复收录」（理由：依赖 plan / tasks / contracts 侧读数或需跨域核验）；`wp02` / `wp03` / `wp04` 的 findings 中亦无任何一条以这 4 条 CHK 为判定对象。
- 因此 `CHK006` / `CHK036` / `CHK037` / `CHK040` 在合并输出中**既未被 raise 为 finding，也无 `covered-by` 标记**。
- 归并者**不**为它们发明 finding（assignment：不重新分析），也**不**代填 `covered-by`（`CHK006`/`CHK040` 的问题问的是「需求是否声明/量化」，答案在需求侧为否，`covered-by <plan/tasks 锚点>` 会误读问题本身——该清单 §Note 明示它不评审 plan / tasks 质量）。
- 按 owner §5 H「a non-zero count blocks the analyze gate」：**本轮 analyze 门在 H pass 上被阻断**。该判定需编排者裁定，见 §14 异常 1。
- 附注：另外 24 条未勾选条目不带 `Gap` 标签（`Conflict` 13 / `Ambiguity` 10 / `Consistency` 11 / `Measurability` 8 / `Clarity` 6 / `Coverage` 3 / `Edge Cases` 3 / `Dependency` 1 / `Non-Functional` 1 / `Completeness` 8，标签可叠加），不在 owner H pass 的绑定集合内；其中 17 条已被 wp01 findings 覆盖（见 wp01 § 与既有 quality checklist 的重叠说明），其余未单独处置。

## 14. 异常与待裁定项

| # | 项 | 状态 | 需要的裁定 |
|---|---|---|
| 1 | H pass residual = 4（`CHK006` / `CHK036` / `CHK037` / `CHK040`） | **待编排者裁定** | 是补派一个只读检测包覆盖这 4 条 CHK，还是接受 `covered-by` 处置并指名锚点？归并者不得发明 finding，也不得代填会误读问题本身的 `covered-by`。 |
| 2 | 三条 finding 的**类别**引用宪法原则（`wp04-F001` XIV、`wp04-F005` / `wp04-F010` XVIII），但严重级分别为 CRITICAL / HIGH / MEDIUM | **待编排者裁定** | owner「Constitution violations are always CRITICAL」是否适用于「类别引用宪法原则但未声明 MUST 违反」的 finding？归并者按 verdict 采信原严重级，未重定。 |
| 3 | `blockedBy` 依赖边数读数不一致：wp03 findings 记 **55** 条边，wp03 verdict 的机械复算记 **79** 条边；两者同记 0 自环 / 0 环 / 0 前向引用 | **待编排者裁定** | 两条读数不能同时为真。归并者不改写任一来源，差异如实并列；需裁定哪一口径是权威（55 = 依赖边数？79 = 依赖边 + green 认领？）。 |

## 15. 归并方法与读法披露

1. **verdict 优先**：逐条读四份 verdict 的 `checks[]`；`result=refuted` 的 `wp01-F017` 从报告删除并保留一行已驳回记录（§5）；`result=severity-adjusted` 的 `wp01-F021`（→HIGH）与 `wp02-F001`（→MEDIUM）采用 `severity_after`。
2. **分节次序**：按声明读域次序 wp01 → wp02 → wp03 → wp04（§1–§4），节标题写明该包读域。
3. **节内排序**：按**原 finding id**（`wp0N-F<NNN>`）字典序——rule 3 在 rule 5 引入新 ID 之前成立，且原 id 字典序是跨运行稳定的唯一序。
4. **跨包重复**：先声明先得；本轮 0 条抑制，7 组候选对的判定对象差异见 §6。
5. **重编号**：主表与溢出摘要 ID 采用 owner §6 的类别首字母形态；ID 对照表（§16）覆盖全部 106 条。
6. **ID 前缀映射**：取 worker 声明类别的主名词按 owner 八通道字母映射（§0.3）。assignment 举例中的 `L-01` 在 owner 的通道名册（A/B/C/D/E/F/G/H/I）中**无对应通道**，故未使用；归并者按 assignment 的绑定语「按 owner 的类别→字母映射」执行。若编排者本意为某一类别指定 `L`，§16 的对照表使重编号成为一次机械替换。
7. **50 行上限**：owner §5「Limit to 50 findings; aggregate the remainder in an overflow summary」——主表 50 行 + 溢出摘要 56 行，每行仍带 ID 与主张，不丢行（§0.2）。
8. **槽位**：Coverage Summary（§7）/ Feature Linkage Summary（§8）/ Unmapped Tasks（§10）/ Metrics（§12）四个槽位由归并者读取 `requirements.md` / `plan.md` / `tasks.md` / `.specify/features.md` / `.specify/features/122-super-sub-channel.md` 后填写；另按 owner §6 补齐 Constitution Alignment Issues（§9）与 Systemic Observations（§11），按 owner §5 H 补齐清单问责处置表（§13）。
9. **只读**：`account-clause-coverage.py` 以位置参数运行、**未**传 `--freeze`（owner §3 明禁）；未修改任何制品；未提交；未推送。

## 16. ID 对照表（全部 106 条）

| 新 ID | 原 ID | 严重级 | 类别 | 所在包 | 位置 |
|---|---|---|---|---|---|
| `F-01` | `wp01-F001` | HIGH | 内部不一致 | wp01 | 主表 |
| `E-01` | `wp01-F002` | HIGH | 覆盖缺口 | wp01 | 主表 |
| `F-02` | `wp01-F003` | HIGH | 内部不一致 | wp01 | 主表 |
| `F-03` | `wp01-F004` | HIGH | 内部不一致 | wp01 | 主表 |
| `F-04` | `wp01-F005` | HIGH | 内部不一致 | wp01 | 主表 |
| `B-01` | `wp01-F006` | HIGH | 歧义 | wp01 | 主表 |
| `B-02` | `wp01-F007` | HIGH | 歧义 | wp01 | 主表 |
| `C-01` | `wp01-F008` | HIGH | 欠指定 | wp01 | 主表 |
| `B-03` | `wp01-F009` | HIGH | 歧义 | wp01 | 主表 |
| `C-02` | `wp01-F010` | HIGH | 欠指定 | wp01 | 主表 |
| `E-02` | `wp01-F011` | HIGH | 覆盖缺口 | wp01 | 主表 |
| `E-03` | `wp01-F012` | HIGH | 覆盖缺口 | wp01 | 主表 |
| `B-04` | `wp01-F013` | HIGH | 歧义 | wp01 | 主表 |
| `B-05` | `wp01-F014` | HIGH | 歧义 | wp01 | 主表 |
| `F-05` | `wp01-F015` | HIGH | 内部不一致 | wp01 | 主表 |
| `G-01` | `wp01-F016` | HIGH | 特性链接问题 | wp01 | 主表 |
| `E-04` | `wp01-F018` | MEDIUM | 覆盖缺口 | wp01 | 主表 |
| `E-05` | `wp01-F019` | MEDIUM | 覆盖缺口 | wp01 | 主表 |
| `F-06` | `wp01-F020` | MEDIUM | 内部不一致 | wp01 | 主表 |
| `B-06` | `wp01-F021` | HIGH | 歧义 | wp01 | 主表 |
| `B-07` | `wp01-F022` | MEDIUM | 歧义 | wp01 | 主表 |
| `B-08` | `wp01-F023` | MEDIUM | 歧义 | wp01 | 主表 |
| `C-03` | `wp01-F024` | MEDIUM | 欠指定 | wp01 | 主表 |
| `C-04` | `wp01-F025` | MEDIUM | 欠指定 | wp01 | 主表 |
| `C-05` | `wp01-F026` | MEDIUM | 欠指定 | wp01 | 主表 |
| `C-06` | `wp01-F027` | MEDIUM | 欠指定 | wp01 | 主表 |
| `E-06` | `wp01-F028` | MEDIUM | 覆盖缺口 | wp01 | 主表 |
| `C-07` | `wp01-F029` | MEDIUM | 欠指定 | wp01 | 主表 |
| `B-09` | `wp01-F030` | MEDIUM | 歧义 | wp01 | 主表 |
| `B-10` | `wp01-F031` | MEDIUM | 歧义 | wp01 | 主表 |
| `E-07` | `wp01-F032` | MEDIUM | 覆盖缺口 | wp01 | 主表 |
| `G-02` | `wp01-F033` | MEDIUM | 特性链接问题 | wp01 | 主表 |
| `C-08` | `wp01-F034` | MEDIUM | 欠指定 | wp01 | 主表 |
| `F-07` | `wp01-F035` | LOW | 内部不一致 | wp01 | 溢出摘要 |
| `F-08` | `wp01-F036` | LOW | 内部不一致 | wp01 | 溢出摘要 |
| `F-09` | `wp02-F001` | MEDIUM | 内部不一致 | wp02 | 主表 |
| `C-09` | `wp02-F002` | HIGH | 欠指定 | wp02 | 主表 |
| `F-10` | `wp02-F003` | HIGH | 内部不一致 | wp02 | 主表 |
| `F-11` | `wp02-F004` | HIGH | 内部不一致 | wp02 | 主表 |
| `F-12` | `wp02-F006` | MEDIUM | 内部不一致 | wp02 | 主表 |
| `F-13` | `wp02-F007` | MEDIUM | 内部不一致 | wp02 | 溢出摘要 |
| `F-14` | `wp02-F008` | MEDIUM | 内部不一致 | wp02 | 溢出摘要 |
| `E-08` | `wp02-F009` | MEDIUM | 覆盖缺口 | wp02 | 溢出摘要 |
| `E-09` | `wp02-F010` | MEDIUM | 覆盖缺口 | wp02 | 溢出摘要 |
| `F-15` | `wp02-F011` | MEDIUM | 内部不一致 | wp02 | 溢出摘要 |
| `E-10` | `wp02-F012` | MEDIUM | 覆盖缺口 | wp02 | 溢出摘要 |
| `E-11` | `wp02-F013` | MEDIUM | 覆盖缺口 | wp02 | 溢出摘要 |
| `F-16` | `wp02-F014` | MEDIUM | 内部不一致 | wp02 | 溢出摘要 |
| `F-17` | `wp02-F015` | MEDIUM | 内部不一致 | wp02 | 溢出摘要 |
| `F-18` | `wp02-F016` | MEDIUM | 内部不一致 | wp02 | 溢出摘要 |
| `E-12` | `wp02-F017` | MEDIUM | 覆盖缺口 | wp02 | 溢出摘要 |
| `B-11` | `wp02-F018` | MEDIUM | 歧义 | wp02 | 溢出摘要 |
| `B-12` | `wp02-F019` | MEDIUM | 歧义 | wp02 | 溢出摘要 |
| `B-13` | `wp02-F020` | MEDIUM | 歧义 | wp02 | 溢出摘要 |
| `A-01` | `wp02-F021` | MEDIUM | 重复定义 | wp02 | 溢出摘要 |
| `C-10` | `wp02-F022` | MEDIUM | 欠指定 | wp02 | 溢出摘要 |
| `C-11` | `wp02-F023` | MEDIUM | 欠指定 | wp02 | 溢出摘要 |
| `C-12` | `wp02-F024` | MEDIUM | 欠指定 | wp02 | 溢出摘要 |
| `E-13` | `wp02-F025` | MEDIUM | 覆盖缺口 | wp02 | 溢出摘要 |
| `F-19` | `wp02-F026` | LOW | 内部不一致 | wp02 | 溢出摘要 |
| `F-20` | `wp02-F027` | LOW | 内部不一致 | wp02 | 溢出摘要 |
| `F-21` | `wp02-F028` | LOW | 内部不一致 | wp02 | 溢出摘要 |
| `B-14` | `wp02-F029` | LOW | 歧义 | wp02 | 溢出摘要 |
| `E-14` | `wp02-F030` | LOW | 覆盖缺口 | wp02 | 溢出摘要 |
| `B-15` | `wp02-F031` | LOW | 歧义 | wp02 | 溢出摘要 |
| `E-15` | `wp02-F032` | LOW | 覆盖缺口 | wp02 | 溢出摘要 |
| `F-22` | `wp03-F001` | HIGH | inconsistency | wp03 | 主表 |
| `F-23` | `wp03-F002` | HIGH | inconsistency | wp03 | 主表 |
| `B-16` | `wp03-F003` | HIGH | ambiguity | wp03 | 主表 |
| `F-24` | `wp03-F004` | HIGH | inconsistency | wp03 | 主表 |
| `A-02` | `wp03-F005` | HIGH | duplication | wp03 | 主表 |
| `A-03` | `wp03-F006` | MEDIUM | duplication | wp03 | 溢出摘要 |
| `F-25` | `wp03-F007` | MEDIUM | inconsistency | wp03 | 溢出摘要 |
| `E-16` | `wp03-F008` | MEDIUM | coverage-gap | wp03 | 溢出摘要 |
| `F-26` | `wp03-F009` | MEDIUM | inconsistency | wp03 | 溢出摘要 |
| `A-04` | `wp03-F010` | MEDIUM | duplication | wp03 | 溢出摘要 |
| `C-13` | `wp03-F011` | MEDIUM | underspecification | wp03 | 溢出摘要 |
| `E-17` | `wp03-F012` | MEDIUM | coverage-gap | wp03 | 溢出摘要 |
| `A-05` | `wp03-F013` | MEDIUM | duplication | wp03 | 溢出摘要 |
| `A-06` | `wp03-F014` | MEDIUM | duplication | wp03 | 溢出摘要 |
| `A-07` | `wp03-F015` | MEDIUM | duplication | wp03 | 溢出摘要 |
| `A-08` | `wp03-F016` | MEDIUM | duplication | wp03 | 溢出摘要 |
| `F-27` | `wp03-F017` | LOW | inconsistency | wp03 | 溢出摘要 |
| `B-17` | `wp03-F018` | LOW | ambiguity | wp03 | 溢出摘要 |
| `F-28` | `wp03-F019` | LOW | inconsistency | wp03 | 溢出摘要 |
| `C-14` | `wp03-F020` | LOW | underspecification | wp03 | 溢出摘要 |
| `F-29` | `wp03-F021` | LOW | inconsistency | wp03 | 溢出摘要 |
| `A-09` | `wp04-F001` | CRITICAL | 重复定义（宪法 XIV「MUST NOT restate the owner's table, threshold literal, or enumeration」） | wp04 | 主表 |
| `A-10` | `wp04-F002` | HIGH | 重复定义 | wp04 | 主表 |
| `F-30` | `wp04-F003` | HIGH | 内部不一致（跨条款矛盾，共享对象 = 能力探测的副作用边界） | wp04 | 主表 |
| `E-18` | `wp04-F004` | HIGH | 覆盖缺口（前置检查族缺第⑥项；记录面第二处） | wp04 | 主表 |
| `B-18` | `wp04-F005` | HIGH | 歧义（宪法 XVIII Grounded Naming） | wp04 | 主表 |
| `B-19` | `wp04-F006` | HIGH | 歧义 | wp04 | 主表 |
| `A-11` | `wp04-F007` | HIGH | 重复定义（框架层既存副本；本线改动面覆盖该文件） | wp04 | 主表 |
| `E-19` | `wp04-F008` | MEDIUM | 覆盖缺口 | wp04 | 溢出摘要 |
| `E-20` | `wp04-F009` | MEDIUM | 覆盖缺口 | wp04 | 溢出摘要 |
| `B-20` | `wp04-F010` | MEDIUM | 歧义（宪法 XVIII Grounded Naming） | wp04 | 溢出摘要 |
| `C-15` | `wp04-F011` | MEDIUM | 欠指定 | wp04 | 溢出摘要 |
| `F-31` | `wp04-F012` | MEDIUM | 内部不一致（证据形态） | wp04 | 溢出摘要 |
| `F-32` | `wp04-F013` | MEDIUM | 内部不一致 | wp04 | 溢出摘要 |
| `E-21` | `wp04-F014` | MEDIUM | 覆盖缺口（证据三元组缺失） | wp04 | 溢出摘要 |
| `C-16` | `wp04-F015` | MEDIUM | 欠指定 | wp04 | 溢出摘要 |
| `E-22` | `wp04-F016` | MEDIUM | 覆盖缺口 | wp04 | 溢出摘要 |
| `E-23` | `wp04-F017` | MEDIUM | 覆盖缺口（One Source of Truth：纪律自建而非引用） | wp04 | 溢出摘要 |
| `F-33` | `wp04-F018` | LOW | 内部不一致（证据形态，弱） | wp04 | 溢出摘要 |
| `A-12` | `wp04-F019` | LOW | 重复定义（框架层既存；本线改动面内） | wp04 | 溢出摘要 |

## 17. 溢出摘要（Overflow Summary，56 条）

> owner §5：主表上限 50 行，其余聚合进溢出摘要。下列每行保留新 ID、原 ID、严重级、类别与一行主张；全文（statement / evidence / propagation_surface / verdict 证据指针）见对应包的 findings 文件与 verdict 文件。

### 17.1 wp01（2 条）

| 新 ID | 原 ID | 严重级 | 类别 | 主张（一行） |
|---|---|---|---|---|
| `F-07` | `wp01-F035` | LOW | 内部不一致 | quality checklist `:6` 把 `343` 写成 requirements.md 的文件行数；同文件 `:114` 自述该值来自 validator 的 `scanned: 343 lines` 读数；`wc -l` 实测 342 行（文件以换行结尾）。 |
| `F-08` | `wp01-F036` | LOW | 内部不一致 | 该行声明「Edge cases are identified — 9 条边界（探测缺失/超时/中途失效/记录不一致/重试/runner 不支持该形态/legacy 记录/并发写者）」，括号内 8 个名字，requirements.md `:148`–`:159` 实为 12 条边界条目。 |

### 17.2 wp02（26 条）

| 新 ID | 原 ID | 严重级 | 类别 | 主张（一行） |
|---|---|---|---|---|
| `F-13` | `wp02-F007` | MEDIUM | 内部不一致 | 抽取集的计数与具名清单不一致。 |
| `F-14` | `wp02-F008` | MEDIUM | 内部不一致 | T-003 反题的成立条件引用一个四件套，却只列出三个成员名。 |
| `E-08` | `wp02-F009` | MEDIUM | 覆盖缺口 | F1 标题为「通道附加字段的字面量」，其 pattern 只覆盖 E-3 六个附加字段中的四个，漏掉 `channel` 与 `capability_reason`。 |
| `E-09` | `wp02-F010` | MEDIUM | 覆盖缺口 | 事实影响扫描的 pattern 集合不含 E-4 记录形态引入的字段名，其中数个是极通用标识符，存在与既有钉住字面量相撞而未被检出的风险。 |
| `F-15` | `wp02-F011` | MEDIUM | 内部不一致 | F9 声明的 pattern 含 2 个备选，实际执行的 command 含 3 个，多出的 `scan-confirmation-gates` 未在 pattern 中声明。 |
| `E-10` | `wp02-F012` | MEDIUM | 覆盖缺口 | 场景 1 规定读者只取三个字段，但其判据是一个需要另外两个字段的当且仅当命题。 |
| `E-11` | `wp02-F013` | MEDIUM | 覆盖缺口 | 场景 4 的三条判据分别关于结算值一致、引擎动作集零新增、哨兵/watcher/deadline/确认门 diff 为空，而所给实测读数是本线的 flow-class 类别解析，三条判据无一条由它支撑。 |
| `F-16` | `wp02-F014` | MEDIUM | 内部不一致 | 场景 1 把 `qodercli` 解析为 `/home/agent/.local/bin/qodercli`，场景 2 的三次确定性扫描却针对 `/home/agent/.qoder/bin/qodercli/qodercli-1.1.108`；制品未声明两者的关系，而设计规定扫描对象是「解析到的可执行文件」。 |
| `F-17` | `wp02-F015` | MEDIUM | 内部不一致 | 两处散文把 `unsupported` 的理由细分为三项，而 data-model 的封闭对应表给出四项。 |
| `F-18` | `wp02-F016` | MEDIUM | 内部不一致 | 同一行声明该成员的动作是 `modify`，备注却声明本阶段只读。 |
| `E-12` | `wp02-F017` | MEDIUM | 覆盖缺口 | 制品集声明包含 implement 阶段的源文件与测试文件，但不包含同一阶段产出的 `verification.md`。 |
| `B-11` | `wp02-F018` | MEDIUM | 歧义 | 声明精度约定把反引号路径限定为九项交付面，但同文件的测试面声明对 8 条测试路径同样使用反引号。 |
| `B-12` | `wp02-F019` | MEDIUM | 歧义 | constitution XI 把「两顶帽子 / Two hats」定义为「framework sources vs client runtime」，plan 把它释为「框架源改动 + 既有同步流程」，是另一条分解轴。 |
| `B-13` | `wp02-F020` | MEDIUM | 歧义 | 行 VII 与行 XXIII 以「本阶段不产实现代码 / 不落 tasks.md」为由判 Pass，而同一 plan 的 Expected Artifact Set 收录 17 项 implement 阶段交付；表未声明其判据范围是 plan 阶段还是全特性。 |
| `A-01` | `wp02-F021` | MEDIUM | 重复定义 | E-2 的读数↔理由表带有「本表是记录形态的取值域投影」声明，而 E-4 的 `matched_protocol`（`acp` / `a2a`）与 quickstart 的 `carrier_shape = stdio-protocol` 同样具体化了 owner 页拥有的封闭集，却无对应投影声明。 |
| `C-10` | `wp02-F022` | MEDIUM | 欠指定 | 四条 Decision Tension 中，T-001 与 T-002 的判别证据带实测读数，T-003 与 T-004 只给出方法与「结果二值」的结果空间。 |
| `C-11` | `wp02-F023` | MEDIUM | 欠指定 | 判别证据是「两个并发写者各自对不同 label 探测一次，检查路径集合是否相交」，而决策与反题在「不同 label」前提下都产生不相交的路径集合，二值结果无法区分两极。 |
| `C-12` | `wp02-F024` | MEDIUM | 欠指定 | T-004 的决策是「不修改 instructions 模板，不新增常驻节」，其判别证据却规定「看**新增节**是否把 live 文件推过生成器预算」，该测量以新增节存在为前提。 |
| `E-13` | `wp02-F025` | MEDIUM | 覆盖缺口 | T-004 声明的牺牲后半段是「通道维度的可达性依赖派发前置检查与派发面的接线」，而 SC-001…SC-013 中无任何判据测量通道维度可达性；被引用的 SC-010 测量的是镜像一致性。 |
| `F-19` | `wp02-F026` | LOW | 内部不一致 | 声明的 pattern 与实际 command 处于不同正则方言；两者在本例中命中同一文本，但 pattern 不能复现 command 的语义。 |
| `F-20` | `wp02-F027` | LOW | 内部不一致 | 同一 plan 的两处结构声明对 `requirements.md` 的收录不一致。 |
| `F-21` | `wp02-F028` | LOW | 内部不一致 | 同一「无镜像 / 无分发义务」行在两份制品中给出不同精度的路径。 |
| `B-14` | `wp02-F029` | LOW | 歧义 | 「本机实测读数（2026-12-09）」一节同时包含真实命令输出与一句预测性的读数表。 |
| `E-14` | `wp02-F030` | LOW | 覆盖缺口 | FR→条款表只有 `FR \| 条款` 两列，C-001…C-079 的所属契约文件需另查 plan 的区间声明。 |
| `B-15` | `wp02-F031` | LOW | 歧义 | 行 VII 的 Principle 列写作「Specification-Plan-Task-Implementation Workflow（Workflow Gates (NON-NEGOTIABLE)）」，括号内是宪法该原则正文里的子项标签，不是标题的一部分。 |
| `E-15` | `wp02-F032` | LOW | 覆盖缺口 | 事实影响扫描的范围声明为 `tests/`，而本特性修改的 9 个交付根中有 8 个位于 `tests/` 之外；记录未给出把 `shared/`、`skills/`、`scripts/`、`docs/` 排除在扫描面之外的理由。 |

### 17.3 wp03（16 条）

| 新 ID | 原 ID | 严重级 | 类别 | 主张（一行） |
|---|---|---|---|---|
| `A-03` | `wp03-F006` | MEDIUM | duplication | 5 个计划测试函数各被两条分属不同契约的条款同时指定为唯一计划测试，两条条款因此无法被独立验证；其中 4 对的条款文本本身高度重叠。 |
| `F-25` | `wp03-F007` | MEDIUM | inconsistency | 6/6 份契约的 FR 覆盖头行与该契约自身条款/追溯表实际引用的 FR 集合不一致（4 份漏报、1 份漏报+多报、1 份多报）。 |
| `E-16` | `wp03-F008` | MEDIUM | coverage-gap | 该契约的 FR 覆盖头行声明 FR-015，但契约内 10 条条款的条款体与 `可追溯性` 表均未引用 FR-015；同时 C-049 引用了头行未声明的 FR-004。头行因此既多报又漏报。 |
| `F-26` | `wp03-F009` | MEDIUM | inconsistency | 阶段依赖正文写「T001 必须先于本阶段其余行（`notes/` 目录与改前基线）」，但 T002–T005 均标 `[P]`（格式定义：不同文件、无依赖）且无 `blockedBy: T001`；T002 与 T004 的产出路径落在 T001 才创建的 `notes/` 目录内。 |
| `A-04` | `wp03-F010` | MEDIUM | duplication | 红先行记录有两个承载文件：五个红跑行把红输出写入 `notes/red-first-evidence.md`，而 GATE-5 只扫描 `verification.md` 的 `## Red-run record — ` 块；T052 要求在 `verification.md` 写出这些块但未指明来源，两份同 schema 记录可各自漂移。 |
| `C-13` | `wp03-F011` | MEDIUM | underspecification | 全部以裸 `git diff` 为判据的零改动检查均未声明比较基线（工作树 vs 暂存区 vs 某 commit）；`tasks.md:419` 允许「Commit after each task or logical group」，提交后 `git diff` 对已提交改动恒为空，判据随之失效。 |
| `E-17` | `wp03-F012` | MEDIUM | coverage-gap | pytest 解释器被实测判为 `partial`（唯一入口解析失败），并声明「实现阶段 MUST 先解决解释器解析」，但 58 个任务行中没有任何一行认领该解决动作，而 T001(g) 的失败名单冻结与 GATE-1 都依赖该入口可用。 |
| `A-05` | `wp03-F013` | MEDIUM | duplication | C-068「迁移兼容」的两半分别是 C-053（既有记录与 legacy 不改写）与 C-054（既有 runner 继续可判）的近乎逐字重述，但 C-068 的唯一计划测试指向 C-053 的测试函数，其 runner 半边无独立证据。 |
| `A-06` | `wp03-F014` | MEDIUM | duplication | C-013 把「不引入新回传载体」+「§ Carrier Evidence 与 § Termination 零改动」+「`role-edge-check.py` 与其契约测试零改动」四项义务合并重述一遍，与 carrier-and-settlement 契约的 C-045…C-048 逐项对应，两组各自被不同绿点行认领。 |
| `A-07` | `wp03-F015` | MEDIUM | duplication | T014 的任务行把 C-024 封闭阶梯的 6 个 `读数/理由` 结果分支逐条内联复述，构成契约条款之外的第二份枚举副本；两份副本之间没有任何漂移检测机制。 |
| `A-08` | `wp03-F016` | MEDIUM | duplication | 探测宿主面义务在三处重叠定义：C-016 与 C-031 都把宿主面定位到 `skills/internal/run-agent/references/dispatch-preflight.md` 的附加段，C-031 与 C-032 都要求既有五族表零改动但各自给出不同的「零改动」成员集。 |
| `F-27` | `wp03-F017` | LOW | inconsistency | tasks.md 中有 2 行以 `- [` 开头但不匹配窄模式 `^- [ ] T[0-9]{3}`，位于 Notes 段而非任务行区；若窄模式校验按「所有以 `- [` 开头的行」扫描，这两行会被计为格式错误。 |
| `B-17` | `wp03-F018` | LOW | ambiguity | C-038 正文写「每格选中的通道与记录的理由字段 MUST 一致且非空」，未指名「理由字段」是 `channel_reason`（封闭四值）还是探测理由（封闭八值）；只有同文件守卫义务行才消歧为 `channel_reason`。 |
| `F-28` | `wp03-F019` | LOW | inconsistency | 完成门对同一批文件混用路径限定：GATE-1/GATE-3 用仓库相对路径（`.specify/specs/122-super-sub-channel/tasks.md`），GATE-4/GATE-5 用裸 `verification.md`；而 `verification.md` 的规范位置在 Path Conventions 中声明为 `.specify … |
| `C-14` | `wp03-F020` | LOW | underspecification | GATE-10 的检查对象写作「同一目标 CLI」，未指名是哪一只 CLI；同一判据在 T018 中被具体化为「真实 CLI `qodercli` 与夹具各连续探测 ≥3 次」，两处的对象范围不同。 |
| `F-29` | `wp03-F021` | LOW | inconsistency | T047 标 `[P]` 且无 `blockedBy`，但其产出内容按指针指向 T008 产出的通道节，而 Phase Dependencies 声明 Polish 阶段依赖全部用户故事完成。 |

### 17.4 wp04（12 条）

| 新 ID | 原 ID | 严重级 | 类别 | 主张（一行） |
|---|---|---|---|---|
| `E-19` | `wp04-F008` | MEDIUM | 覆盖缺口 | Q1 调研了三种协议，但 Q2 的 super↔sub 语义映射只覆盖两种，IBM ACP（Agent Communication Protocol）既无映射行也无「不在描述符集内」的处置句。 |
| `E-20` | `wp04-F009` | MEDIUM | 覆盖缺口 | `qodercli` 自身的 `--remote` / `--remote-session` / `remote-control`（daemon 子命令）被 `research.md` 记为「官方文档声明的协议面」，但既无处置句也无本机实测读数。 |
| `B-20` | `wp04-F010` | MEDIUM | 歧义（宪法 XVIII Grounded Naming） | 理由码 `no-protocol-surface-declared` 以「声明面」命名，而本线已判定声明面读取不可用作探测。 |
| `C-15` | `wp04-F011` | MEDIUM | 欠指定 | A2A 的 `capability_reason` 从未落成单一理由码，三处给出三种互不相同的成立理由；ACP 则有一致理由码。 |
| `F-31` | `wp04-F012` | MEDIUM | 内部不一致（证据形态） | § 冲突 的 11 条冲突条目无一携带 § 0 与 § Q7 自述的完整内联三元组，其中 4 条连 URL 都没有。 |
| `F-32` | `wp04-F013` | MEDIUM | 内部不一致 | Q4 表把 `@openai/codex-sdk` 作为已核实事实陈述，而 § 来源清单把该包页面明确列为「仅搜索结果摘要、未实际抓取，不作为已核实事实」。 |
| `E-21` | `wp04-F014` | MEDIUM | 覆盖缺口（证据三元组缺失） | Q4 表中 `codex exec` 的引文在「逐条来源」段没有对应来源。 |
| `C-16` | `wp04-F015` | MEDIUM | 欠指定 | Q6 对 § Termination / § Carrier Evidence / § Zero Second Mechanism 三节断言「零改动」，但未处理三处与本线设计直接相邻的 owner 条款。 |
| `E-22` | `wp04-F016` | MEDIUM | 覆盖缺口 | Q6 的 owner 页修订表不含 § The super↔sub Protocol，而该节把下行封闭在七个角色字段并显式保留「第八个角色字段」这一概念。 |
| `E-23` | `wp04-F017` | MEDIUM | 覆盖缺口（One Source of Truth：纪律自建而非引用） | `research.md` 自建证据三元组纪律，而同一 spec 目录存在未被引用的 `research.contract.md`；Q6 / Q3.d / Q5 讨论的对象另有未被引用的契约文件。 |
| `F-33` | `wp04-F018` | LOW | 内部不一致（证据形态，弱） | Q1.c 的两条否定性结论只给检索词，未指向支撑「未找到」的已抓取来源清单条目。 |
| `A-12` | `wp04-F019` | LOW | 重复定义（框架层既存；本线改动面内） | `dispatch.sh` 写入的 `carrier` 字面量 `c2-subprocess` 在 owner 页 C2 行没有对应声明，而 C3 / C4 行各有具名字面量。 |

