# analyze-wp01 findings — 122-super-sub-channel

- line: `122-super-sub-channel` / run `r20261209T035636Z-122a` / stage `analyze` / wp `analyze-wp01` / attempt `wp01-a1-w1`
- 读域: `.specify/specs/122-super-sub-channel/requirements.md`；`.specify/specs/122-super-sub-channel/checklists/`（两份）；`.specify/features.md`（表头 `:10`–`:11` 与 122 行 `:133`）；`.specify/features/122-super-sub-channel.md`
- 口径 owner: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md`（severity 由 propagation_surface 派生；`none` 封顶 MEDIUM；承载成功判据的封闭清单声明按 untestable acceptance criterion 记 HIGH）
- 严重级统计: CRITICAL 0 / HIGH 17 / MEDIUM 16 / LOW 2 / 合计 35
- 说明: 本包**未**读 plan / tasks / contracts / research / data-model 等读域外制品作判定依据；跨域问题在 `statement` 内具名并标 `cross-domain`。

## 编号与覆盖的机械读数（本包特有核对项）

- FR 编号: 定义行 31 条，`FR-001`…`FR-031` 连续、无缺号、无重复定义行。
- SC 编号: 定义行 13 条，`SC-001`…`SC-013` 连续、无缺号、无重复定义行。
- FR→用户故事: 31/31 落在 `#### …（US1…US5）` 分组头下（US1: FR-001…007；US2: 008…012；US3: 013…019；US4: 020…025；US5: 026…031）。**但**分组归属与实际覆盖场景不一致，见 wp01-F018。
- FR→成功判据: **需求内不存在显式映射**——SC 段（`:289`–`:321`）对 `FR-NNN` 的引用计数为 0，验收场景段（`:64`–`:145`）同为 0（wp01-F011）。唯一可推导的桥是 RS 表 `FR` 列 + `Joint acceptance` 列，覆盖 28/31（wp01-F012）。
- 其余计数复算: 验收场景 19（US1 3 / US2 4 / US3 4 / US4 4 / US5 4）；Edge Cases 12；Assumptions 8；RS 行 10；EP 行 7；调研问题 7；`NEEDS CLARIFICATION` 标记 0；Clarifications Q 行 7 + 5 = 12（另有 1 条「非提问的规范化动作」）。

## Findings

### wp01-F001 — FR-013 无条件协议优先与 FR-015 完成判定路径不可移除，在本线实测读数下互斥
- severity: HIGH
- category: 内部不一致
- artifact: `.specify/specs/122-super-sub-channel/requirements.md:185`（FR-013）、`:187`（FR-015）、`:157`（Edge Case）；`.specify/features/122-super-sub-channel.md:49`
- statement: FR-013 规定读数「支持」时 MUST 走协议通道；同文件规定会移除或替换完成判定路径的协议形态 MUST NOT 被采用。详情文件 `:49` 记本线 plan 裁决：`qodercli` 1.1.108 确实暴露 ACP v1 服务端面，但其唯一规范传输是 stdio 且 agent stdout 被协议独占，采用即替换完成判定路径；A2A 需 HTTP(S) 与 well-known URI。
- evidence: 两条 MUST 对同一「支持」读数给出互斥指令；features/122:49 记「协议通道在本特性中没有实现」；Edge Cases 12 条（`:148`–`:159`）中 0 条覆盖「协议面已声明但载体形态不可采纳」这一实际读数类别。
- propagation_surface: FR-013 / FR-015 → plan → tasks / 实现（判定链本体）

### wp01-F002 — SC-005（`final` 路径）要求两条通道各执行一次结算，而协议通道在本特性不实现
- severity: HIGH
- category: 覆盖缺口
- artifact: `requirements.md:297`（SC-005）、`:110`（US3 AS4）、`:120`、`:124`（US4 AS1）；`.specify/features/122-super-sub-channel.md:49`、`:51`
- statement: SC-005 与 US3 AS4 / US4 AS1 / US4 Independent Test 都要求同一夹具在协议通道与 stdio 通道各执行一次并逐值比对结算读数；本线 plan 裁决协议通道不实现且不引入新回传载体（features/122:51「§ Carrier Evidence 与 § Termination 零改动」），需求未授权用夹具替代真实协议通道来满足一条 `final` 判据。
- evidence: SC-005 标 `**Path**: final`（`:297`）；`grep -c 夹具 requirements.md` → 8 处（`:86`/`:103`/`:120`/`:124`/`:268`/`:296`/`:297`/`:312`），无一处授权夹具替身。
- propagation_surface: SC-005 / US3 AS4 / US4 AS1（final 判据）

### wp01-F003 — Clarifications 第一场会话 `:329` 与 A-03 / FR-011 / 第二场会话 `:340` 直接相反，且无取代标记
- severity: HIGH
- category: 内部不一致
- artifact: `requirements.md:329` vs `:235`（A-03）、`:180`（FR-011）、`:340`
- statement: `:329` 仍写「支持协议通道」由「确定性探测**或既有 owner 声明的事实**判定」，而 A-03 与 FR-011 规定读数只来自确定性探测、声明事实 MUST NOT 单独构成「支持」读数；`:340`（clarify 收窄）与之同向。全文无任何取代或作废标记。
- evidence: `grep -n "已取代\|被取代\|作废\|superseded\|deprecated" requirements.md` → 0 命中；同一文件内两条互斥读法并存。
- propagation_surface: FR-009 / FR-011（探测判定规则）→ plan → tasks

### wp01-F004 — Clarifications `:327` 与 RS-007 Pin 格把 owner 页决定推给 plan，与 A-01 已裁定页冲突
- severity: HIGH
- category: 内部不一致
- artifact: `requirements.md:327`、`:266`（RS-007 `Pin` 格）vs `:233`（A-01）、`:338`
- statement: A-01 与第二场会话 `:338` 已裁定通道分类与选择规则的唯一 owner 为既有 `shared/definitions/superagent-definitions.md` 就地扩展且 MUST NOT 新建平行定义页；`:327` 写「本阶段只裁决「恰有一个 owner」，**不指定具体页**…plan 阶段**优先**在既有…内扩展」，RS-007 的 `Pin` 格写「owner 页由 plan 阶段按 A-01 **指定**」。
- evidence: 三处对同一 owner 决定给出三种状态（已裁定具体页 / 未指定 / 待 plan 指定）；A-01 另含「MUST NOT 新建平行定义页」硬约束。
- propagation_surface: RS-007 → plan 的 owner 页选择 → SC-001

### wp01-F005 — FR-015 同一段内对「完成判定路径」给出两个成员集，SC-006 给出第三个
- severity: HIGH
- category: 内部不一致
- artifact: `requirements.md:187`（FR-015）、`:298`（SC-006）、`:157`、`:339`
- statement: FR-015 前半句列六项（哨兵字面量与最后非空行、watcher 判定与退出码、阶段 deadline、卡死处置、结算值域与每值正证据要求、确认门），后半句列三项（哨兵字面量 + 最后非空行 + 退出记录），SC-006 列五项（去掉结算值域与每值正证据）；「退出记录」只出现在三项集，不在 SC-006 的审计集内。
- evidence: 三处成员集计数 6 / 3 / 5 且互不相同；`grep -n 退出记录 requirements.md` → 8 处命中（`:34`/`:157`/`:187`/`:226`/`:237`/`:262`/`:339` 等），`:298` 不含该词。
- propagation_surface: SC-006（变更前后 diff 判据）

### wp01-F006 — 完成判定路径是绝对冻结还是可经一次有据修订改动，四处给出互斥读法
- severity: HIGH
- category: 歧义
- artifact: `requirements.md:187`（FR-015）、`:206`（FR-028）、`:157`（Edge Case）、`:298`（SC-006）
- statement: FR-015 在「MUST 零改动」之后紧接「任何一项改动 MUST 作为一次有据修订记录，并同步其 owner 页与契约测试」；FR-028 写绝对「MUST NOT 改阶段链、哨兵字面量、watcher 退出码与确认门」；Edge Case `:157` 写「MUST NOT 被采用」；SC-006 要求「读数差异为空」。需求未指名哪一句管辖。
- evidence: 四处对同一冻结范围并存绝对冻结与可修订两种读法；SC-006 的「diff 为空」与 FR-015 的修订路径互斥。
- propagation_surface: SC-006 / FR-028 → 实现阶段的冻结边界

### wp01-F007 — 封闭清单声明不可判定：SC-007 的「零新增机制」成员集在全文有 8 种不同复述
- severity: HIGH
- category: 歧义
- artifact: `requirements.md:299`（SC-007）、`:315`（SC-007 Source）、`:36`、`:196`（FR-021）、`:206`（FR-028）、`:216`（Out of Scope）、`:248`（调研问题 5）、`:281`（EP-005）、`:236`（A-04）
- statement: SC-007 要求「变更集结构审计中该成员集计数全为 0」，但成员集在各处互不相同：Overview 6 项（无 ownership 模型）；FR-021 7 项（含第二 ownership 模型）；FR-028 5 项（无常驻服务与调度器）；Out of Scope 8 项（含第二渲染器）；调研问题 5 与 EP-005 各 6 项（无 ownership）；SC-007 7 项（含 ownership、无渲染器）；A-04 4 项。
- evidence: 逐处成员计数 6 / 7 / 5 / 8 / 6 / 6 / 7 / 4；SC-007 标 `**Path**: final`。需求内无一处声明「以哪一处为封闭枚举」。
- propagation_surface: SC-007（final 判据）

### wp01-F008 — 封闭清单声明不可判定：SC-001 / SC-006 / SC-007 / SC-008 / SC-009 / SC-010 缺基线 referent、计数单位或扫描范围
- severity: HIGH
- category: 欠指定
- artifact: `requirements.md:293`、`:298`、`:299`、`:300`、`:301`、`:302`
- statement: 六条判据分别要求「定义性正文计数为 1」「变更前后读数差异为空」「变更集…计数全为 0」「副本计数 = 0」「`git diff` 为空」「镜像一致性检查通过」，但「变更集」未定义（相对什么 diff、是否含未跟踪文件），计数单位与扫描范围未给，SC-010 未指名基线 referent。
- evidence: `grep -n 变更集 requirements.md` → 5 处（`:269`/`:299`/`:302`/`:315`/`:318`），无一处定义；SC-010 的析取式「均有对应框架源改动**或由既有同步命令产生**」使判据接近不可否证。
- propagation_surface: SC-001 / SC-006 / SC-007 / SC-008 / SC-009 / SC-010（验收判据）

### wp01-F009 — SC-003 的工作树判据自相矛盾且按字面不可满足
- severity: HIGH
- category: 歧义
- artifact: `requirements.md:295`（SC-003）、`:267`（RS-008 `Joint acceptance`）
- statement: 同一句内并存「探测前后工作树无新增或改动文件」（delta 读法）与判据「`git status --porcelain` 探测前后均为空」（绝对空读法）；在任何已有状态的工作树里后者按字面不可满足，需求未指名探测前的基线读数。
- evidence: `:295` 与 `:267` 都写「探测前后 `git status --porcelain` 为空」；两处均无基线 referent。
- propagation_surface: SC-003（final 判据）

### wp01-F010 — 欠指定：「派发声明」是判定规则的两个输入之一，全文无字段名、取值域、缺省值与 owner
- severity: HIGH
- category: 欠指定
- artifact: `requirements.md:169`（FR-003）、`:103`（US3 Independent Test）、`:296`（SC-004）
- statement: FR-003 把「能力读数与派发声明」并列为判定输入，US3 夹具矩阵与 SC-004 都把「× 派发声明」当作一个轴，但全文未定义该输入的具名字段、封闭取值域、缺省读法或设定者；FR-013 的无条件协议优先也未说明派发声明能否压制一个「支持」读数。
- evidence: `grep -n 派发声明 requirements.md` → 3 处（`:103`/`:169`/`:296`），0 处定义；`grep -c 'channel_preference\|stdio-only\|auto' requirements.md` → 0。
- propagation_surface: FR-003 / SC-004（final 判据）→ plan → tasks

### wp01-F011 — 覆盖缺口：SC 段与全部验收场景对 FR 编号的引用计数为 0，需求内不存在 FR→SC 可追溯映射
- severity: HIGH
- category: 覆盖缺口
- artifact: `requirements.md:289`–`:321`（Success Criteria）、`:64`–`:145`（User Scenarios & Testing）
- statement: 13 条 SC 的正文与 19 条验收场景均未引用任何 FR 编号；唯一可推导的桥是 `### Runtime Stack & Dependency Ownership` 的 `FR` 列与 `Joint acceptance` 列，覆盖 28/31。
- evidence: `awk 'NR>=289&&NR<=321' requirements.md | grep -oE 'FR-[0-9]{3}' | sort -u | wc -l` → 0；`awk 'NR>=64&&NR<=145' requirements.md | grep -oE 'FR-[0-9]{3}' | sort -u | wc -l` → 0。
- propagation_surface: 需求 → 计划 → 任务 → 成功判据 → 证据 的可追溯链

### wp01-F012 — 覆盖缺口：FR-007 / FR-019 / FR-030 不在任何 RS 行内，因而没有可推导的成功判据
- severity: HIGH
- category: 覆盖缺口
- artifact: `requirements.md:173`（FR-007）、`:191`（FR-019）、`:208`（FR-030）；`:258`–`:269`（RS 表）
- statement: RS 表 `FR` 列覆盖 28 条，缺 FR-007 / FR-019 / FR-030；这三条因此既无 RS 行，也无经 RS 行可推导的 SC。
- evidence: RS `FR` 列去重计数 28；按 `FR` 列 + `Joint acceptance` 列逐条推导 FR→SC 集合，FR-007 / FR-019 / FR-030 均为空集。
- propagation_surface: FR-007 / FR-019 / FR-030 → 验证门

### wp01-F013 — 冲突：FR-004 要求通道身份作为附加字段落入既有载体记录，同时要求「既有记录格式零改动」
- severity: HIGH
- category: 歧义
- artifact: `requirements.md:170`（FR-004）、`:283`（EP-007）
- statement: 附加字段必然改变记录 schema，而同句要求「既有记录格式零改动，既有记录仍可读」；EP-007 复述同一未决读法（可作为附加字段落入 + 既有记录格式零改动且仍可读），需求未指名 schema 校验者来裁决两种读法。
- evidence: `:170` 与 `:283` 两处并列两种互斥读法；无裁决者指名。
- propagation_surface: EP-007 → plan 的记录 schema 决定 → SC-002

### wp01-F014 — 冲突：US2 AS3 与 Edge Case `:148` 对「缺失」类失败给出互斥读数
- severity: HIGH
- category: 歧义
- artifact: `requirements.md:92`（US2 AS3）vs `:148`（Edge Cases）
- statement: US2 AS3 把「探测超时、输出不可解析或**探测手段缺失**」一律读作「无法判定」；Edge Case `:148` 把「**探测命令不存在**、CLI 不暴露任何协议面」读作「不支持」。两者都涉及「缺失」，需求未给出判别规则。
- evidence: 两处对「缺失」类失败给出不同读数；FR-009（`:178`）只要求「至少区分」两种具名读法，未给判别规则。
- propagation_surface: FR-009 / FR-010 → 探测实现与 SC-004 夹具矩阵

### wp01-F015 — checklists/requirements.md 的 `[x]` 判定基于 clarify 改写之前的文本，其自述被同域证据否证
- severity: HIGH
- category: 内部不一致
- artifact: `.specify/specs/122-super-sub-channel/checklists/requirements.md:7`、`:24`、`:30`；`requirements.md:335`–`:342`
- statement: 该清单声明全部计数来自一次 `validate-requirements.py` 运行（`scanned: 281 lines`）并声明「no clarification write-back landed afterwards, so no re-run was required」；但 requirements.md 现为 342 行、含「Session 2026-12-09（无人值守 clarify 阶段，Mode A）」六行写回，且文件 mtime 晚于该清单。
- evidence: `wc -l requirements.md` → 342；`stat -c '%y'` → requirements.md `12:26:49` vs checklists/requirements.md `12:12:24`；清单 `:24` 写「9 条边界」却列 8 个名字，实际 12 条；清单 `:30` 声称每条 FR 被 SC-001…SC-013 覆盖，而 SC 段 FR 引用计数为 0（见 wp01-F011）。
- propagation_surface: 该清单作为 requirements 阶段放行依据 → plan / tasks 的门读数

### wp01-F016 — 特性链接冲突：requirements.md 六处断言 Feature 122 状态为 `Draft`，索引行与详情文件均为 `Planned`
- severity: HIGH
- category: 特性链接问题
- artifact: `requirements.md:5`、`:17`、`:30`、`:238`、`:333`、`:337` vs `.specify/features.md:133`（`Status` 列）与 `.specify/features/122-super-sub-channel.md:6`、`:8`
- statement: requirements.md 的 `**Status**: Draft` 与 § Related Feature / A-06 / Clarifications 共六处断言索引行与详情文件「状态保持 `Draft`」；而索引 122 行 `Status` 列为 `Planned`，详情文件 `**Status**: Planned` 且 `Last Updated` 记 `Draft → Planned`。
- evidence: `grep -n Draft requirements.md` → 6 处命中；features.md:133 `Status` = `Planned`；features/122:6 = `Planned`、`:8` 记状态迁移。
- propagation_surface: 特性注册表 → 下游对该特性状态与阶段门禁的判读

### wp01-F018 — FR-019 在自身定义行之外零引用；FR-018 / FR-019 归 US3 而其唯一覆盖场景在 US5
- severity: MEDIUM
- category: 覆盖缺口
- artifact: `requirements.md:191`（FR-019，分组头 `:183` US3）、`:190`（FR-018）、`:144`（US5 AS4）
- statement: FR-019（反嵌套与许可链纪律）在全文除自身定义行外无任何引用；唯一覆盖它与 FR-018 的验收场景是 US5 AS4（`:144`「快速失败注入、并发义务、报告义务与重锚定锚点摘要同样物理在场，反嵌套与许可链纪律不变」），而两条 FR 均被归入 US3 分组头。
- evidence: `grep -n FR-019 requirements.md` 除 `:191` 外 0 命中；`:144` 属 US5，`:190`/`:191` 属 US3 分组。
- propagation_surface: FR-018 / FR-019 → 任务分解

### wp01-F019 — SC-008 与 SC-013 不出现在任何 RS 行的 Joint acceptance 列，是孤儿成功判据
- severity: MEDIUM
- category: 覆盖缺口
- artifact: `requirements.md:300`（SC-008）、`:305`（SC-013）；`:258`–`:269`（RS 表）
- statement: RS 表 `Joint acceptance` 列引用 SC-001…SC-007 与 SC-009…SC-012 共 11 条，SC-008 与 SC-013 缺席；SC-008 在自身定义行与 Source 行之外零引用。这两条恰好与无 RS 行的 FR-005 / FR-030 语义对应，但需求内无映射。
- evidence: RS `Joint acceptance` 去重 SC 计数 11；`grep -n SC-008 requirements.md` → 仅 `:300` 与 `:316`。
- propagation_surface: SC-008 / SC-013 → 验证门

### wp01-F020 — A-04 与 FR-021 把「探测 MUST NOT 启动一次性进程」标注为 `（FR-011）`，但 FR-011 不含该禁令
- severity: MEDIUM
- category: 内部不一致
- artifact: `requirements.md:236`（A-04）、`:196`（FR-021）vs `:180`（FR-011）
- statement: A-04 写探测「MUST NOT 占用端口、MUST NOT 启动任何常驻或一次性进程（FR-011）」，FR-021 写「对**探测**不在允许之列（探测零副作用且 MUST NOT 占用端口，FR-011）」；而 FR-011 只禁「跨运行的能力缓存、能力 registry、守护进程或端口占用」，一次性进程禁令不在被引用的条款内。
- evidence: FR-011（`:180`）的禁令成员集 4 项，不含「一次性进程」；两处引用同一条款承载不同义务。
- propagation_surface: 探测实现边界 → plan → tasks

### wp01-F021 — 「零副作用」的元素集在五处复述中互不相同
- severity: HIGH
- category: 歧义
- artifact: `requirements.md:177`（FR-008）、`:180`（FR-011）、`:236`（A-04）、`:90`（US2 AS1）、`:158`（Edge Case）、`:82`（US2 正文）
- statement: FR-008 列三项且只禁「常驻进程」（不写工作树 / 不启动常驻进程 / 不改变子代理或宿主状态）；FR-011 列四项（缓存 / registry / 守护进程 / 端口）且不含工作树；A-04 加「常驻**或一次性**进程」；US2 AS1 退回「零写入、零常驻进程」两项；Edge Case `:158` 写「零副作用且 MUST NOT 占用端口」。
- evidence: 元素集复算 3（`:177`）/ 4（`:180`）/ 4+（`:236`）/ 2（`:90`）/ 2（`:158`），五处互不相同；无一处声明以哪一处为封闭枚举（`:82` 复述与 `:177` 同集，不构成第六处互异元素集）。SC-003 为 `final` 成功判据且依赖「零副作用」这一封闭清单声明，按 owner `detection-and-severity.md` § Containment claims，承载成功判据的封闭清单声明记 untestable acceptance criterion，故 severity 由 MEDIUM 上调为 HIGH。
- propagation_surface: 探测实现与 SC-003（`final` 成功判据，依赖「零副作用」封闭清单声明）

### wp01-F022 — FR-001 的「封闭的通道分类」与同句「MUST 至少能区分两类」并存，未给扩集判据
- severity: MEDIUM
- category: 歧义
- artifact: `requirements.md:167`（FR-001）、`:178`（FR-009）、`:296`（SC-004）
- statement: 「封闭」要求成员集固定，「至少」允许扩集，同句后半段又要求新增成员走 owner 页修订；需求未给出「封闭」与「至少」并存时新增成员究竟走修订还是被自动允许。FR-009 的「至少区分两种」与 SC-004 预设的恰好三值（支持 / 不支持 / 无法判定）是同型问题。
- evidence: FR-001 一句内并存「封闭」「至少」「MUST 走 owner 页修订」三种约束；SC-004（`:296`）的夹具矩阵固定三值。
- propagation_surface: 通道分类 owner 页 → SC-001 / SC-004

### wp01-F023 — FR-015 的「完成判定路径与通道无关」与「会移除或替换该路径的协议形态 MUST NOT 被采用」自相牵制
- severity: MEDIUM
- category: 歧义
- artifact: `requirements.md:187`、`:157`、`:339`
- statement: 若完成判定路径与通道无关，则没有载体能与它冲突；能冲突则管辖句需要限定。需求未把「通道管辖什么、绝对不管辖什么」写成可判定边界；`:339` 的 clarify 结论复述同一读法。
- evidence: 同一段内两句互为前提；`:157` 与 `:187` 的禁令依赖「可冲突」读法，而 `:187` 的管辖句依赖「无关」读法。
- propagation_surface: FR-015 → 协议形态采纳判据（与 wp01-F001 同源）

### wp01-F024 — 欠指定：SC-008 的条件前件不成立时的裁定未定义
- severity: MEDIUM
- category: 欠指定
- artifact: `requirements.md:300`（SC-008）、`:171`（FR-005）、`:173`（FR-007）；`.specify/features/122-super-sub-channel.md:49`、`:51`
- statement: SC-008 以「若引入新回传载体」为前件；本线 plan 裁决不引入新回传载体（features/122:51），需求未说明前件不成立时记为 pass、not-applicable 还是 vacuous；FR-005 / FR-007 的 owner 页修订义务被推给「后续特性」（features/122:49）。
- evidence: SC-008 标 `**Path**: supporting` 且带条件前件；features/122:49「协议承载留待后续特性，届时履行 FR-005 / FR-007 的 owner 页修订义务」。
- propagation_surface: SC-008 / FR-005 / FR-007 → 验证门

### wp01-F025 — 欠指定：SC-002 的抽样框与「可解析」的解析深度未定义
- severity: MEDIUM
- category: 欠指定
- artifact: `requirements.md:294`（SC-002）、`:186`（FR-014）、`:70`、`:74`
- statement: SC-002 写「任取一条本特性引入后产生的派发记录」，未说明总体、抽样条数、是否必须覆盖两条通道、由谁判定「可解析」；FR-014 与 SC-002 都用「可解析」作判据词但未给解析对象、解析器或失败读法。
- evidence: `grep -n 可解析 requirements.md` → 6 处（`:70`/`:74`/`:92`/`:149`/`:266`/`:294`），无一处给解析深度；SC-002 的抽样动词为「任取一条」。
- propagation_surface: SC-002（final 判据）

### wp01-F026 — 欠指定：SC-003 的逐字节比较对象未指名
- severity: MEDIUM
- category: 欠指定
- artifact: `requirements.md:295`（SC-003）、`:311`（SC-003 Source）
- statement: 判据写「输出与退出码逐字节相同」，但「输出」未指名对象；若它是探测记录，记录形态里的时间戳类字段使逐字节相同按构造不可达。
- evidence: `:295` 与 `:311` 均未指名比较对象；`:311` 只写「探测命令、≥3 次输出与退出码、探测前后 `git status --porcelain` 读数」。
- propagation_surface: SC-003（final 判据）

### wp01-F027 — 欠指定：能力读数与失败读法的机器标识、能力读数指针的持久化位置与生命周期未给出
- severity: MEDIUM
- category: 欠指定
- artifact: `requirements.md:227`（Key Entities: Capability Reading）、`:186`（FR-014）、`:228`、`:268`、`:294`（SC-002）
- statement: 需求只用中文散文写「支持 / 不支持 / 无法判定」，全文对 `supported` / `unsupported` / `undetermined` 的命中数为 0；FR-014 要求回退记录含「能力读数指针」、SC-002 要求该指针可解析，但需求从未说明被指向的记录存在哪里、保留多久、重试时是否覆写、缺该字段的既有记录如何读。
- evidence: `grep -c 'supported\|unsupported\|undetermined' requirements.md` → 0；`grep -n 能力读数指针 requirements.md` → 7 处（`:99`/`:108`/`:186`/`:224`/`:228`/`:268`/`:331`），无一处给存储位置或生命周期。
- propagation_surface: 记录 schema → SC-002 / SC-004

### wp01-F028 — 欠指定：三条只活在 Edge Cases 里的 MUST 义务没有 FR 承载
- severity: MEDIUM
- category: 覆盖缺口
- artifact: `requirements.md:151`、`:152`、`:153`（Edge Cases）
- statement: `:151`（协议通道中途失效不得推断为取消）、`:152`（父方与子方通道身份记录不一致 → 具名冲突行）、`:153`（重试即新 label，旧尝试的通道读数不得当作当前结果）都是 MUST 语气义务，但 31 条 FR 无一承载。
- evidence: 三条边界条目在 FR-001…FR-031 中无对应条款；其义务对象（既有结算契约、具名冲突行、label 语义）未映射到任何 FR。
- propagation_surface: Edge Cases → 任务分解

### wp01-F029 — 欠指定：两条被声明为「待办」的义务无 owner、目标阶段与过渡判据
- severity: MEDIUM
- category: 欠指定
- artifact: `requirements.md:30`（095 / 019 反向交叉引用）、`:224` 与 `:342`（词汇表登记）；`.specify/features/122-super-sub-channel.md:81`–`:85`
- statement: 两处都只写成待办散文（「交由 plan 阶段或驱动处置」），未指定由谁、在哪个阶段处置，也未给出登记落地前由什么规则约束；详情文件 Status Tracking 三行（requirements / clarify / plan）均未记该待办的处置。095 / 019 详情文件在本读域外，**cross-domain**，本包不核其是否已落地。
- evidence: `:30` 与 `:224`/`:342` 的待办无 owner 字段；features/122:83–:85 三行无该待办记录。
- propagation_surface: 特性治理待办 → 后续阶段

### wp01-F030 — 歧义：Edge Case `:154` 的二选一由下游裁定，需求未给裁定规则
- severity: MEDIUM
- category: 歧义
- artifact: `requirements.md:154`、`:218`（Out of Scope）
- statement: `:154` 写「不得为此新建第二 runner；按回退处理并记录，**或**按 owner 页修订扩展既有 runner（由 plan 阶段裁定）」——一个 MUST NOT 之后跟一个由下游裁定的二选一，需求本身没有给出裁定规则；Out of Scope `:218` 写「重做派发机制、前置检查或派发配方（归 060 / 061 / 104）」，与「扩展既有 runner」读法相抵。
- evidence: `:154` 的析取式无判据；`:218` 与 `:154` 的后半支指向相反方向。
- propagation_surface: 既有 runner 的改动边界 → FR-027 / SC-009

### wp01-F031 — 术语漂移：「通道」在需求内承载三种词义，消歧规则只覆盖两种
- severity: MEDIUM
- category: 歧义
- artifact: `requirements.md:42`（现状锚点）、`:224`（Key Entities）、`:342`（Clarifications）
- statement: 本规格至少承载三种「通道」：通信通道（本特性）、反馈通道（`.specify/glossary.md`，特性 068）、以及 `:42` 从 owner 页 § Zero Second Mechanism 引入的「**transport** 或通知通道」；消歧规则只覆盖前两种，第三种未被登记。
- evidence: `:224` 与 `:342` 的消歧对象为 {通信通道, 反馈通道}；`grep -n 通知通道 requirements.md` → 仅 `:42` 一处。
- propagation_surface: 通道分类 owner 页的术语边界 → SC-001

### wp01-F032 — 覆盖缺口：术语边界（通信通道 MUST NOT 与反馈通道混同）未作为带 owner 与验收判据的需求
- severity: MEDIUM
- category: 覆盖缺口
- artifact: `requirements.md:224`、`:342`、`:200`（FR-025）
- statement: 该边界只作为 Key Entities 的散注与 Clarifications 的一条「非提问的规范化动作」存在；FR-025 只规定命名来源顺序与协议名官方写法（A2A / ACP），不承载该边界，因此无 owner 与验收判据。
- evidence: `grep -n 反馈通道 requirements.md` → 2 处（`:224`、`:342`），均非 FR；FR-025（`:200`）无该边界。
- propagation_surface: FR-025 → 词汇表登记（与 wp01-F029 同源）

### wp01-F033 — 特性链接：详情文件 `## Latest Review` 记「at the clarify stage」，与同域证据显示的 plan / tasks 已落盘不一致
- severity: MEDIUM
- category: 特性链接问题
- artifact: `.specify/features/122-super-sub-channel.md:18` vs `:8`、`:31`、`:81`–`:85`；`checklists/requirements-quality-20261209.md:7`
- statement: 详情文件 `:18` 写「No review yet — this feature is at the clarify stage」，而同文件 `:8`/`:31` 记 plan 已落盘、Status Tracking（`:81`–`:85`）末行为 plan；同域的 quality checklist `:7` 记 `tasks.md`（58 任务行 / 79 绿点）已在位，而 Status Tracking 无 tasks 行。
- evidence: features/122:18 与 :85 相差两个阶段；quality checklist:7 记 tasks.md 存在；features/122 Status Tracking 三行（requirements / clarify / plan），无 tasks 行。
- propagation_surface: 特性注册表 → 阶段判读

### wp01-F034 — 欠指定：SC-013 的计数单位与日期腿的占位值是否满足未定义
- severity: MEDIUM
- category: 欠指定
- artifact: `requirements.md:305`（SC-013）、`:208`（FR-030）、`:250`（调研问题 7）
- statement: 判据要求「每条外部事实带 URL、发布/更新日期与访问日期」且「问题逐条可对应」，但需求未说明「来源未标注日期」这一占位写法是否满足日期腿，也未说明「逐条对应」在调研问题被拆成子小节时如何判。
- evidence: `:305` 的两项判据均无计数单位；`:250` 的调研问题 7 只问采集方法，未给验收读法。
- propagation_surface: SC-013（supporting 判据）

### wp01-F035 — 行数读数不一致：requirements.md 实测 342 行，quality checklist `:6` 记 343 行
- severity: LOW
- category: 内部不一致
- artifact: `checklists/requirements-quality-20261209.md:6`、`:114`；`.specify/features/122-super-sub-channel.md:84`
- statement: quality checklist `:6` 把 `343` 写成 requirements.md 的文件行数；同文件 `:114` 自述该值来自 validator 的 `scanned: 343 lines` 读数；`wc -l` 实测 342 行（文件以换行结尾）。
- evidence: `wc -l requirements.md` → 342；`tail -c 1 requirements.md | od -c` → `\n`；`:6` 的其余计数（31 FR / 13 SC / 19 场景 / 12 边界 / 8 Assumptions / 10 RS / 7 EP / 7 调研问题）逐项复算全部相符。
- propagation_surface: none（读数表述精度）

### wp01-F036 — 清单计数不一致：checklists/requirements.md `:24` 写「9 条边界」却列 8 个名字，实际 12 条
- severity: LOW
- category: 内部不一致
- artifact: `.specify/specs/122-super-sub-channel/checklists/requirements.md:24`
- statement: 该行声明「Edge cases are identified — 9 条边界（探测缺失/超时/中途失效/记录不一致/重试/runner 不支持该形态/legacy 记录/并发写者）」，括号内 8 个名字，requirements.md `:148`–`:159` 实为 12 条边界条目。
- evidence: `awk 'NR>=146&&NR<=160 && /^- /' requirements.md | wc -l` → 12；`:24` 的数字 9 与名字数 8 互不相符。
- propagation_surface: none（清单计数精度；其 `[x]` 效力问题见 wp01-F015）

## 与既有 quality checklist 的重叠说明

`checklists/requirements-quality-20261209.md`（40 条 CHK，全部未勾选）已覆盖本包部分发现。为便于归并者去重，逐条对应如下：

- 本包独立复算并保留: wp01-F001（CHK005/CHK035 同源，但本包以 features/122:49 的 plan 裁决为域内证据）、wp01-F002（CHK031）、wp01-F003（CHK015）、wp01-F004（CHK016）、wp01-F005（CHK018）、wp01-F006（CHK019）、wp01-F007（CHK021）、wp01-F008（CHK026）、wp01-F009（CHK029）、wp01-F010（CHK001）、wp01-F011（CHK004）、wp01-F012（CHK004）、wp01-F013（CHK013）、wp01-F014（CHK034）、wp01-F018（CHK004 邻近）、wp01-F019（CHK004 邻近）、wp01-F020（CHK017）、wp01-F021（CHK009）、wp01-F022（CHK010）、wp01-F023（CHK020）、wp01-F024（CHK031）、wp01-F025（CHK012/CHK030）、wp01-F026（CHK028）、wp01-F027（CHK002/CHK003）、wp01-F028（CHK007）、wp01-F029（CHK008）、wp01-F030（CHK038）、wp01-F031（CHK023）、wp01-F032（CHK024）、wp01-F034（CHK033）。
- 本包新增、quality checklist 未覆盖: wp01-F015（该清单 `:7` 自述被否证——quality checklist `:114` 已观察但未列为条目）、wp01-F016（特性状态三方不一致）、wp01-F033（详情文件阶段陈述过期）、wp01-F035（342 vs 343 行）、wp01-F036（`:24` 的 9 vs 8 vs 12）。
- 本包**未**重复收录的 quality checklist 条目: CHK006、CHK011、CHK014、CHK027、CHK032、CHK036、CHK037、CHK039、CHK040——它们依赖 plan / tasks / contracts 侧读数或需跨域核验，超出本包读域。

## 读过的文件清单

- `.specify/specs/122-super-sub-channel/requirements.md`（342 行，全文）
- `.specify/specs/122-super-sub-channel/checklists/requirements.md`（40 行，全文）
- `.specify/specs/122-super-sub-channel/checklists/requirements-quality-20261209.md`（119 行，全文）
- `.specify/features.md`（仅表头 `:10`–`:11` 与 122 行 `:133`；另按 grep 定位表头行 `:138`–`:150` 的列说明）
- `.specify/features/122-super-sub-channel.md`（86 行，全文）
- 口径指针（非判定依据）: `skills/internal/analyze-artifacts/SKILL.md`、`skills/internal/analyze-artifacts/references/validation-and-report.md`、`skills/internal/analyze-artifacts/references/detection-and-severity.md`

## Rerun delta (attempt wp01-a1-w2)

本节记录第 2 次尝试（`wp01-a1-w2`）相对第 1 次尝试（`wp01-a1-w1`）的全部差异，唯一依据为独立验证器 verdict `122-super-sub-channel-analyze-wp01-a1w1.verdict.json`（`verdict=fail`；32 条 checks = 30 confirmed / 1 refuted / 1 severity-adjusted）。本次为有界重试，未重跑分析。

- **删除的 finding**: `wp01-F017`（verdict `result=refuted`、`severity_after=none`）。验证器证据: `templates/requirements-template.md:14-22` 的 § Related Feature 只强制 Feature ID + Feature Name，无 Spec Path 字段；`.specify/shared/workflow/feature-integration.md:83` 中 Spec Path 仅为索引列职责；owner 特性严重级表的 HIGH 仅限「引用不存在的 feature ID/name」或「与索引/详情冲突」，二者均不成立 → 落入 DO-NOT-FLAG。删除后**不重排**其余 `wp01-F<NNN>` 编号，以保持与 verdict 的逐条对照。
- **修正的 finding**: `wp01-F021`，severity `MEDIUM` → `HIGH`（verdict `result=severity-adjusted`、`severity_after=HIGH`）；同步修订其 `evidence`（元素集复算锚定为 3(`:177`)/4(`:180`)/4+(`:236`)/2(`:90`)/2(`:158`) 互不相同）与 `propagation_surface`（承载 SC-003 `final` 判据所依赖的「零副作用」封闭清单声明 → untestable acceptance criterion）。该条的 `statement` 与 `artifact` 逐字保留。
- **其余 30 条 confirmed findings**（`wp01-F001`–`wp01-F016`、`wp01-F018`–`wp01-F020`、`wp01-F024`–`wp01-F028`、`wp01-F031`–`wp01-F036`）**逐字保留、未重写、未重跑分析**；编号体系不变。
- **头部严重级统计同步复算**: CRITICAL 0 / HIGH 17 / MEDIUM 16 / LOW 2 / 合计 35（相对 `wp01-a1-w1` 的 HIGH 17 / MEDIUM 17 / LOW 2 / 合计 36：删除 1 条 HIGH 的 `wp01-F017`；`wp01-F021` 由 MEDIUM 调为 HIGH）。
- **未被 verdict 覆盖的 4 条**（`wp01-F022`、`wp01-F023`、`wp01-F029`、`wp01-F030`）不在 verdict 的 32 条 checks 内，按重试边界保持原样未动；文件内 finding 总数因此为 35。
- **连带修订**: § 与既有 quality checklist 的重叠说明 中对 `wp01-F017` 的引用已一并移除（该行原将其列为「本包新增、quality checklist 未覆盖」）。
