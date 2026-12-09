# analyze-r2-wp01 findings — 122-super-sub-channel（第 2 轮增量复检）

- line: `122-super-sub-channel` / run `r20261209T035636Z-122a` / stage `analyze` / stage_attempt **2** / wp `analyze-r2-wp01` / attempt `r2-wp01-a2-w1`
- 读域: `.specify/specs/122-super-sub-channel/requirements.md`（385 行，全文）；`.specify/specs/122-super-sub-channel/checklists/`（两份）；`.specify/features.md`（表头 `:1`–`:11` 与 122 行 `:133`）；`.specify/features/122-super-sub-channel.md`（87 行，全文）
- 基线输入（只读参考，未修改）: 第 1 轮 `test-evidence/analyze/wp01-findings.md`（35 条：CRITICAL 0 / HIGH 17 / MEDIUM 16 / LOW 2）
- 口径 owner: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md`（severity 由 `propagation_surface` 派生；`none` 封顶 MEDIUM；承载成功判据的封闭清单声明按 untestable acceptance criterion 记 HIGH；`HIGH` = 冲突需求 / 不可判定验收判据）
- **本轮新增严重级统计**: CRITICAL 0 / HIGH 6 / MEDIUM 7 / LOW 1 / 合计 14（`r2-wp01-F001`…`F014`；F001–F006 为 HIGH，F007–F013 为 MEDIUM，F014 为 LOW）
- **第 1 轮 CRITICAL/HIGH（17 条）判定计数**: resolved 13 / partially-resolved 4 / unresolved 0 / invalidated-by-change 0
- 第 1 轮 MEDIUM（16 条）: resolved 5 / partially-resolved 2 / unresolved 9；LOW（2 条）: unresolved 2
- 说明: 本包**未**读 plan / tasks / contracts / research / data-model / 框架 owner 页作判定依据；跨域问题在 `statement` 内具名并标 `cross-domain`。`tasks.md`（62 任务行）与 `contracts/`（82 条款）的读数取自派发简报的 touched-loci 表，本包未打开这两个文件。

## 1. 本轮机械读数（全部按当前文件复算）

- FR 定义行 **35** 条，`FR-001`…`FR-035` 连续、无缺号、无重复（第 1 轮 31 条）。
- SC 定义行 **13** 条（`SC-001`…`SC-013`）；`final` 7 条（SC-001…SC-007）+ `supporting` 6 条（SC-008…SC-013）。
- 验收场景 **19** 条（US1 3 / US2 4 / US3 4 / US4 4 / US5 4）；其中 **3 条**（US4 AS2/AS3/AS4，`:125`–`:127`）自带「本线不执行」条件义务标注。
- Edge Cases **13** 条（`:148`–`:160`；第 1 轮 12 条，本轮新增 1 条「协议面已声明但载体形态不可采纳」`:151`）。
- Out of Scope **8** 条；Assumptions **8** 条（A-01…A-08）；RS 行 **10**；EP 行 **7**；调研问题 **7**；`NEEDS CLARIFICATION` 活跃标记 **0**。
- `Draft` 命中 6 处（`:17`/`:30`/`:246`/`:350`/`:354`/`:381`），逐处均为「历史阶段读数 + 已迁移为 `Planned`」的带日期记录，无残留状态断言；`superseded-by` / 取代标记命中 4 处。
- `channel_preference` 命中 4 处（`:103`/`:170`/`:313`/`:374`）；`supported` / `unsupported` / `undetermined` 命中 **0**。
- SC 承载引用去重覆盖 **26** 条 FR；**未被任何 SC 承载**的 FR 为 8 条：`FR-010`、`FR-012`、`FR-018`、`FR-019`、`FR-022`、`FR-024`、`FR-025`、`FR-029`。其中 `FR-010`（US3 AS3 `:109`）与 `FR-018`/`FR-019`（US5 AS4 `:144`）有验收场景承载；`FR-012`/`FR-022`/`FR-024`/`FR-025`/`FR-029` 只出现在 RS 表 `FR` 列、EP 行或 Edge Cases 中。
- `.specify/features.md` 数据行 **117** 行，与 `:4` 的 `Total Features: 117` 相符；`:3`–`:6` 存在两组 `Last Updated` / `Total Features`（见 r2-wp01-F011）。

## 2. 第 1 轮 CRITICAL/HIGH 逐条判定（17 条，全部归属本包读域）

- **wp01-F001** → **resolved**｜`requirements.md:186`（FR-013 收窄为「支持**且**载体形态可采纳」并写明管辖规则）、`:214`（新增 FR-032）、`:151`（新增具名 Edge Case）、`:107`（US3 AS1 同步）；FR-013 与 FR-015 不再互斥。
- **wp01-F002** → **resolved**｜SC-005 `:314` 改为单 stdio 通道结算并明文「MUST NOT 以夹具替身冒充真实协议通道」；US3 AS4 `:110`、US4 Independent Test `:120`、US4 AS1 `:124` 与 RS-005 `:272` 的 `Joint acceptance` 同步。
- **wp01-F003** → **resolved**｜`:346` 已改写为「只由确定性探测判定」并留 `superseded-by A-03` 取代标记；与 A-03 `:243`、FR-011 `:181` 同向。
- **wp01-F004** → **resolved**｜`:344` 改写为 A-01 裁决并留 `superseded-by A-01`；RS-007 `:274` 的 `Pin` 格改为「按 A-01 裁定为既有 `shared/definitions/superagent-definitions.md` 就地扩展，MUST NOT 新建平行定义页」。
- **wp01-F005** → **resolved**｜FR-015 `:188` 成为「既有判定纪律」7 项封闭成员集的唯一 owner 句；SC-006 `:315`、US5 `:133`/`:137`/`:141`、FR-028 `:207`、Edge Cases `:151`/`:158` 全部改为指针引用；`grep` 复算无第二份成员集（RS-006 的 4 项子集见 r2-wp01-F007）。
- **wp01-F006** → **resolved**｜FR-015 `:188` 的冻结管辖规则写明「本特性内 MUST NOT 存在『有据修订』路径——修订只属承载协议通道的后续特性」，与 SC-006 的「差异为空」不再冲突；FR-028 `:207` 改为指针句。
- **wp01-F007** → **resolved**｜FR-021 `:197` 成为「零新增机制」8 项封闭成员集的唯一 owner 句；Overview `:36`、Out of Scope `:224`、A-04 `:244`、调研问题 5 `:256`、EP-005 `:291`、SC-007 `:316` 全部改为指针引用。
- **wp01-F008** → **partially-resolved**｜`§ Success Criteria` 新增度量口径段（`:303`–`:308`：BASELINE / 变更集 / repo scan / 比较单位），六条 SC 逐条补齐；残留四项可复算定义缺口见 **r2-wp01-F006**（SC-006 成员 owner 文件、SC-009 的 modify 标记来源、SC-010 的镜像映射与检查命令、SC-007 的机制→文件映射）。
- **wp01-F009** → **resolved**｜SC-003 `:312` 与 RS-008 `:275` 均改为 delta 读法（两次读数逐行相同），并明文「MUST NOT 要求该读数本身为空」。
- **wp01-F010** → **partially-resolved**｜FR-003 `:170` 已给出 `channel_preference` 字段名、封闭取值域 `auto` / `stdio-only`、缺省 `auto`、设定者（父方）与判定边界，US3 Independent Test `:103` 与 SC-004 `:313` 按指针引用；但「`stdio-only` MUST 压制支持读数」与 FR-013 的「MUST 优先协议」仍互斥，见 **r2-wp01-F001**。
- **wp01-F011** → **partially-resolved**｜SC 段对 `FR-NNN` 的引用计数由 0 变为 13/13 条 SC 全带 `承载：` 引用，19 条验收场景与 5 条 Independent Test 同样带引用（第 1 轮的核心机械读数已消除）；但反向的 FR→验收出口仍有 5 条缺口，且 `checklists/requirements.md:30` 的 `[x]` 覆盖声明被否证，见 **r2-wp01-F005**。
- **wp01-F012** → **resolved**｜FR-007 已入 RS-005 `:272` 的 `FR` 列，FR-019 已入 RS-010 `:277` 的 `FR` 列；FR-030 与新增 FR-032…FR-035 由 `:279` 的「不占 RS 行的 FR 及可判定的不适用理由」段承载并指名 SC-013 / SC-004 / SC-005 / SC-002。
- **wp01-F013** → **resolved**｜FR-004 `:171` 指名 schema 校验者（`scripts/python/role-edge-check.py` 的 attempt 记录读取路径与其契约测试）并给出裁决（新增字段加性；判据是变更前记录被解析出相同字段集与值）；EP-007 `:293` 同步。
- **wp01-F014** → **resolved**｜FR-009 `:179` 拥有「缺失」类失败的判别规则（父方侧入口不可用 → 无法判定；目标 CLI 命令不存在 / 不暴露协议面 → 不支持；超时或不可解析 → 无法判定）；US2 AS3 `:92` 与 Edge Cases 首条 `:148` 同步。
- **wp01-F015** → **partially-resolved**｜`checklists/requirements.md:7` 已按修复后重跑重新盖章（`scanned: 386 lines, 48 definition rows`，transcript 指向 `test-evidence/requirements-repair2-gates.txt`），并明文取代旧的 `281 lines` 与「no clarification write-back landed afterwards」声明；但 `:24` 的边界计数与 `:30` 的 FR 覆盖声明仍被同域证据否证，见 **r2-wp01-F005** 与 **r2-wp01-F012**。
- **wp01-F016** → **resolved**｜`requirements.md:5` 为 `Planned`，`:17`/`:30`/`:246`/`:350`/`:354` 六处均改为「历史读数 + 已迁移」；`.specify/features.md:133` 的 `Status` 列与 `.specify/features/122-super-sub-channel.md:6` 均为 `Planned`，三处一致。
- **wp01-F021** → **resolved**｜FR-008 `:178` 成为「探测零副作用」5 项封闭成员集的唯一 owner 句；US2 正文 `:82`、US2 AS1 `:90`、FR-011 `:181`（四项子集按指针）、A-04 `:244`、Edge Cases `:159` 全部改为指针引用，五处互异元素集消失。（该成员集的**验收出口**缺口另见 **r2-wp01-F003**。）

## 3. 第 1 轮 MEDIUM / LOW 处置摘要（不逐条展开，供归并去重）

| id | 判定 | 依据（短） |
|---|---|---|
| wp01-F018 | partially-resolved | FR-019 已入 RS-010 `:277`、US5 AS4 `:144` 承载 FR-018/FR-019；但两条 FR 仍在 US3 分组头（`:184`–`:192`）下，唯一覆盖场景在 US5 |
| wp01-F019 | partially-resolved | SC-008 `:317`、SC-013 `:322` 现有 `承载：` 引用；SC-013 由 `:279` 指名，但 SC-008 仍不出现在任何 RS 行 `Joint acceptance` |
| wp01-F020 | resolved | A-04 `:244` 改为按指针引用 FR-008 的 5 项成员集（含「不启动任何进程（常驻或一次性）」） |
| wp01-F022 | unresolved | FR-001 `:168` 仍同句并存「封闭」与「至少」 |
| wp01-F023 | unresolved | FR-015 `:188` 仍同段并存「完成判定路径与通道无关」与「会移除或替换该路径的形态 MUST NOT 被采用」 |
| wp01-F024 | unresolved | SC-008 `:317` 的条件前件不成立时裁定仍未定义（见 r2-wp01-F009） |
| wp01-F025 | unresolved | SC-002 `:311` 仍为「任取一条」，抽样框与「可解析」深度未定义（见 r2-wp01-F010） |
| wp01-F026 | unresolved | SC-003 `:312` 的逐字节比较对象仍未指名 |
| wp01-F027 | unresolved | 机器标识命中仍为 0；能力读数指针的存储位置与生命周期仍未给 |
| wp01-F028 | resolved | 三条 Edge Case MUST 义务由 FR-033 / FR-034 / FR-035（`:215`–`:217`）承载 |
| wp01-F029 | resolved | `:30` 与 `:232` 均补齐待办 owner 与处置阶段 |
| wp01-F030 | resolved | `:155` 收窄为单一读法（扩展既有 runner 在本线不适用） |
| wp01-F031 | resolved | 术语消歧补齐为三对象（`:42`、`:232`、`:359`） |
| wp01-F032 | unresolved | 术语边界仍只存在于 Key Entities `:232` 与 Clarifications `:359`，无 FR 承载 |
| wp01-F033 | unresolved | `features/122-super-sub-channel.md:18` 仍写「No review yet — this feature is at the clarify stage」 |
| wp01-F034 | unresolved | SC-013 `:322` 的计数单位与日期腿占位值仍未定义 |
| wp01-F035 | unresolved（同型复发） | 行数读数差仍为 +1（`wc -l` 385 vs checklist `scanned: 386`），见 r2-wp01-F012 |
| wp01-F036 | unresolved（恶化） | `checklists/requirements.md:24` 仍写「9 条边界」并列 8 个名字，实际由 12 增至 **13** 条 |

## 4. 本轮新增 findings

### r2-wp01-F001 — FR-003 的 `stdio-only` MUST 与 FR-013 的「支持则 MUST 优先协议」对同一读数给出互斥指令
- severity: HIGH
- category: 内部不一致
- artifact: `.specify/specs/122-super-sub-channel/requirements.md:170`（FR-003 判定边界）vs `:186`（FR-013）；`:313`（SC-004）；`:103`（US3 Independent Test）
- statement: FR-003 写「`channel_preference = stdio-only` MUST 使选中通道为 stdio 且理由非空（它可以压制一个「支持」读数）」；FR-013 写「子代理能力读数为「支持」**且**该读数所指向的协议载体形态可采纳时 MUST 优先使用协议通道」，其管辖规则只把 FR-015 的载体形态禁令列为前提，未把派发声明列为前提。同一读数（支持 + 形态可采纳 + `stdio-only`）下两条 MUST 指向不同通道。
- evidence: FR-013 `:186` 全文无 `channel_preference`；FR-003 `:170` 全文无「FR-013 管辖」限定；SC-004 `:313` 的夹具矩阵把该组合列为一个必须给出唯一答案的格（`支持` × `stdio-only`），却未指名哪一条 MUST 管辖。第 1 轮 CHK025 已提同一问题，本轮 FR-003 的补写把它从「未说明」升级为「明文互斥」。
- propagation_surface: FR-003 / FR-013 → SC-004（`final` 判据）→ plan → tasks / 实现（判定链本体）

### r2-wp01-F002 — E-02 / E-06 的 `承载：` 回填把判据无法验证的 FR 挂到 `final` 成功判据上
- severity: HIGH
- category: 覆盖缺口
- artifact: `requirements.md:311`（SC-002 ← FR-034、FR-035）、`:313`（SC-004 ← FR-032）、`:314`（SC-005 ← FR-017）
- statement: 三处 `承载：` 引用与其判据不可同时成立：① SC-002 的判据是「任取一条派发记录、三字段非空可解析」，而 FR-034 要求父方与子方记录不一致时产出具名冲突行、FR-035 要求重试时旧尝试读数不得当作当前结果——两者都需要**两条以上**记录或一个冲突夹具，单条抽样按构造不可验证；② SC-004 的夹具矩阵轴是「支持 / 不支持 / 无法判定」× `channel_preference` 两值，没有「支持但载体形态不可采纳」这一维，而 FR-032 的全部义务恰在该维上；③ SC-005 明文「本线不执行跨通道逐值比对」，而 FR-017 的义务是「上行五要素与四类消息在**两条通道**下语义相同」。
- evidence: `:311`/`:313`/`:314` 的判据文字逐条对照；SC-004 `:313` 的矩阵定义句不含载体形态轴；SC-005 `:314` 自带「MUST NOT 以夹具替身冒充真实协议通道」。这三条 `承载：` 均由本轮修复（Session 3 的 `E-02` / `E-06` / `F-01` 记录）写入。
- propagation_surface: SC-002 / SC-004 / SC-005（均为 `final` 判据）→ 验证门 → tasks 的 `[green:]` 认领

### r2-wp01-F003 — FR-008 的「探测零副作用」5 项封闭成员集只有成员 ① 被 SC-003 测量
- severity: HIGH
- category: 覆盖缺口
- artifact: `requirements.md:178`（FR-008 成员集 ①…⑤）vs `:312`（SC-003 判据）；`:86`（US2 Independent Test）
- statement: FR-008 自述「US2 正文与验收场景、FR-011、A-04、Edge Cases 与 **SC-003** MUST 按指针引用本成员集」，但 SC-003 既未按指针引用该成员集，其判据也只测成员 ①（探测前后工作树读数逐行相同）；成员 ② 不启动任何进程、③ 不占用端口、④ 不改变子代理或宿主状态、⑤ 不引入跨运行持久状态在全部 13 条 SC 中无任何判据。
- evidence: `:312` 全文仅含「三次读数逐字节相同 + `git status --porcelain` 逐行相同」两项判据；`grep -n 'FR-008 的「探测零副作用」' requirements.md` 的指针引用命中为 `:82`/`:90`/`:181`/`:244`/`:159`，不含 `:312`；`:86` 的 Independent Test 同样只断言输出逐字节相同、退出码相同与工作树 delta。
- propagation_surface: SC-003（`final` 判据，承载 FR-008 的封闭清单声明）→ 探测实现与契约测试

### r2-wp01-F004 — SC-001 的「定义性正文」判别规则与允许的例外集未定义，按度量口径字面计数可大于 1
- severity: HIGH
- category: 欠指定
- artifact: `requirements.md:310`（SC-001）、`:307`（repo scan 口径）、`:168`（FR-001）、`:36`、`:233`–`:234`（Key Entities）；`.specify/features.md:133`；`.specify/features/122-super-sub-channel.md:5`
- statement: SC-001 要求「含该定义性正文的文件计数为 1，其余出现位置均为路径引用」，但需求未定义什么算「规范性定义正文」、也未给允许的例外集（One-Source-Of-Truth 允许的「钉在测试里的字面量」与「机器再生成的副本」两类重复）。本仓至少三个文件已内联两成员枚举：requirements.md（FR-001 `:168`、Overview `:36`、Key Entities `:233`–`:234`）、`.specify/features.md:133`（索引行描述）、`.specify/features/122-super-sub-channel.md:5`（Description），三处均无指向 owner 页的路径引用。
- evidence: `grep -n '协议通道' requirements.md` 在 `:36`/`:168`/`:233` 命中；`.specify/features.md:133` 与 `features/122:5` 各含「协议通道 / stdio 通道」枚举且无路径引用；度量口径 `:307` 只定义扫描范围（`git ls-files` 全量），未定义判别规则。第 1 轮 CHK027 已提同一问题，本轮未被处置。
- propagation_surface: SC-001（`final` 判据）→ owner 页落地的唯一性验证 → 变更集结构审计

### r2-wp01-F005 — FR→验收出口仍有 5 条缺口，且 `checklists/requirements.md:30` 的 `[x]` 覆盖声明被同域证据否证
- severity: HIGH
- category: 覆盖缺口
- artifact: `requirements.md:182`（FR-012）、`:198`（FR-022）、`:200`（FR-024）、`:201`（FR-025）、`:208`（FR-029）；`:277`（RS-010）；`checklists/requirements.md:30`
- statement: `FR-012` / `FR-022` / `FR-024` / `FR-025` / `FR-029` 既不被任何 SC 的 `承载：` 引用，也不被任何验收场景承载：FR-012 只出现在 RS-008 `:275` 的 `FR` 列与 EP-006 `:292`，而 RS-008 的 `Joint acceptance` 指向的 SC-003 判据不测「既有前置检查与派发前自检零改动」；FR-022 / FR-024 / FR-025 只出现在 RS-010 `:277` 的 `FR` 列与 Edge Cases `:157`，而 RS-010 的 `Joint acceptance` 指向 SC-007 / SC-010 / SC-011 与 US5 AS4，无一验证「一文一件 + 派生索引即读即建 + 两个并发写者不同路径」「新目录登记」「Grounded Naming 来源顺序」；FR-029 只出现在 RS-003 `:270` / RS-004 `:271`，其 `Joint acceptance` 未指名任何 SC。
- evidence: SC `承载：` 去重集合缺这 5 条（见 §1）；`grep -n 'FR-022\|FR-024\|FR-025'` 的非定义行命中仅 `:157`/`:277`/`:293`；`checklists/requirements.md:30` 却声明「每条 FR … 被 SC-001…SC-013 的判据或故事场景显式引用覆盖」并已勾选 `[x]`。
- propagation_surface: FR-012 / FR-022 / FR-024 / FR-025 / FR-029 → 验证门（无验收出口）→ tasks 的条款认领；`checklists/requirements.md` 作为 requirements 阶段放行依据

### r2-wp01-F006 — 度量口径仍缺 4 项可复算定义，全部落在成功判据上
- severity: HIGH
- category: 欠指定
- artifact: `requirements.md:315`（SC-006）、`:316`（SC-007）、`:318`（SC-009）、`:319`（SC-010）；`:303`–`:308`（度量口径段）
- statement: ① SC-006 的比较单位是「该成员在其 owner 文件中的规范化正文」，但成员 ② 退出记录与成员 ⑦ 确认门在需求内没有具名 owner 文件（`:42` 只指名 superagent-definitions.md 承载结算值域、`:45` 只指名 watch-model.md 承载哨兵 / watcher / deadline / 卡死处置），判据无法定位待比较正文；② SC-009 的「变更集内**标记为 modify** 的既有记录文件」未指名标记来源（哪个清单或字段标记 modify）；③ SC-010 的「对应框架源文件」映射与「镜像一致性检查」命令未指名；④ SC-007 把 8 个**机制**成员映射为「文件计数」，机制→文件的判定方法未定义。
- evidence: `:303`–`:308` 只定义 BASELINE、变更集、repo scan 与「逐成员 / 逐文件规范化正文比较」；`grep -n '确认门' requirements.md` 的命中为 `:188`/`:207`/`:223`/`:273`，无 owner 文件指名；`grep -n '标记为 modify'` 仅 `:318` 一处。
- propagation_surface: SC-006 / SC-007（`final`）、SC-009 / SC-010（`supporting`）→ 验证门 → tasks 的证据采集口径

### r2-wp01-F007 — RS-006 的 `Joint acceptance` 只列 4 个成员，与 SC-006 的 7 项封闭成员集不一致
- severity: MEDIUM
- category: 内部不一致
- artifact: `requirements.md:273`（RS-006）vs `:188`（FR-015）、`:315`（SC-006）
- statement: RS-006 的 `Joint acceptance` 写「哨兵字面量、watcher 判定表与退出码集合、阶段 deadline 与确认门的变更前后 diff 为空（SC-006）」——只列 FR-015 七项成员中的 4 项，缺 ② 退出记录、⑤ 卡死处置、⑥ 结算值域与每值正证据要求；FR-015 的「MUST NOT 另立第二份成员集」把指针引用对象限定为「FR-028、SC-006、US5 与 Edge Cases」，未覆盖 RS 表，读者可把 RS-006 的 4 项子集读作 SC-006 的可执行范围。
- evidence: `:273` 的成员计数 4 vs `:188` / `:315` 的 7；FR-015 `:188` 的指针引用对象列表不含 RS 行。
- propagation_surface: RS-006 → SC-006 的逐成员审计范围（SC-006 自身判据仍为 7 项，故不封顶 HIGH）

### r2-wp01-F008 — 特性注册表计数漂移：详情文件与索引行仍记修复前的 FR / 任务 / 条款读数
- severity: MEDIUM
- category: 特性链接问题
- artifact: `.specify/features/122-super-sub-channel.md:22`（31 FR）、`:86`（58 任务行 / 79 绿点）、`:5`（零新增机制 6 项）；`.specify/features.md:133`（79 条款）
- statement: 详情文件 `:22` 记 requirements 制品为「31 FR / 13 SC」，而同文件 `:69` 与 requirements.md 均为 35 FR；`:86` 的 tasks 行记「58 条任务行 / 79 条契约条款绿点」，而本轮修复后为 62 任务行 / 82 条款（读数取自派发简报 touched-loci 表，**cross-domain**：本包未打开 `tasks.md` / `contracts/`）；`:87` 新增的 analyze 修复行未记 tasks 侧重排；`:5` 与索引行 `:133` 的「零新增机制」描述只列 8 项中的 6 项（缺第二 ownership 模型、第二渲染器）。
- evidence: `features/122:22` vs `:69` 同文件内 31 vs 35；`:86` 的 58 / 79 与简报读数 62 / 82；`:5` 与 `features.md:133` 的成员枚举各 6 项 vs FR-021 `:197` 的 8 项。
- propagation_surface: 特性注册表 → 阶段判读与后续门禁（索引 / 详情 / 需求三方读数）

### r2-wp01-F009 — 条件义务标注不一致：US3 AS1 与 SC-004 的「支持」格在本线同样不可执行，却未标条件义务；SC-008 前件不成立的裁定仍未定义
- severity: MEDIUM
- category: 欠指定
- artifact: `requirements.md:107`（US3 AS1）、`:313`（SC-004）、`:125`–`:127`（US4 AS2–AS4 已标）、`:317`（SC-008）；`.specify/features/122-super-sub-channel.md:49`、`:51`
- statement: 本线 plan 裁决「协议通道在本特性中没有实现」且「不引入新回传载体」（`features/122:49`、`:51`），因此 US4 AS2–AS4 被标为「本线不执行」的条件义务；但 US3 AS1（「支持且形态可采纳 → 选中协议通道」）与 SC-004 矩阵的「支持」格在本线同样不可执行（无任何可采纳载体形态），却未作同样标注，FR-013 的协议优先分支因此在本线没有任何可执行验收。SC-008 的条件前件不成立时记 pass / not-applicable / vacuous 仍未定义（第 1 轮 wp01-F024 残留），FR-005 / FR-007 的 owner 页修订义务被推给后续特性但两条 FR 仍是无条件 MUST。
- evidence: `:125`–`:127` 带「**条件义务**：仅在承载协议通道的特性中触发，本线不执行」，`:107` 与 `:313` 无同类标注；`:317` 仍以「若引入新回传载体」为前件且无 else 分支；`features/122:49` 记「协议承载留待后续特性，届时履行 FR-005 / FR-007 的 owner 页修订义务」。第 1 轮 CHK005 的「protocol 通道是否必须至少对一个真实 CLI 可达」仍未被回答。
- propagation_surface: FR-005 / FR-007 / FR-013 / FR-017 → SC-004 / SC-005 / SC-008 → 验证门

### r2-wp01-F010 — FR-004 指名的 schema 校验者与同域「判定引擎零改动」裁决相抵，SC-002 的「可解析」仍无解析者
- severity: MEDIUM
- category: 内部不一致
- artifact: `requirements.md:171`（FR-004）vs `.specify/features/122-super-sub-channel.md:51`；`requirements.md:311`（SC-002）
- statement: FR-004 指名 `scripts/python/role-edge-check.py` 的 attempt 记录读取路径与其契约测试为 schema 校验者，而同域 `features/122:51` 记该引擎与其契约测试**零改动**；零改动的读取者只能验证「变更前记录仍解析出相同字段集与值」，无法验证新增的通道身份 / 选择理由 / 能力读数指针三个字段本身。SC-002 要求这三项「非空、可解析」，但需求未指名解析者、解析深度或失败读法（第 1 轮 wp01-F025 / CHK012 残留）。
- evidence: `:171` 的裁决句只覆盖「变更前产生的记录」；`features/122:51`「`scripts/python/role-edge-check.py` 与其契约测试零改动」；`grep -n '可解析' requirements.md` 命中 `:70`/`:74`/`:92`/`:148`/`:149`/`:179`/`:274`/`:311`，无一处给解析深度。**cross-domain**：引擎实际读取路径与契约测试内容不在本包读域，本包不核其是否已支持新字段。
- propagation_surface: FR-004 / SC-002 → 记录 schema 与派发记录写入实现 → tasks

### r2-wp01-F011 — `.specify/features.md` 表头存在两组互相冲突的 `Last Updated` / `Total Features`
- severity: MEDIUM
- category: 特性链接问题
- artifact: `.specify/features.md:3`–`:6`
- statement: 表头并列两组读数：`:3` `**Last Updated**: 2026-12-09` + `:4` `**Total Features**: 117`，与 `:5` `**Last Updated**: 2026-12-07` + `:6` `**Total Features**: 111`。数据行实测 117 行，与前一组相符，后一组为过期残留；索引是单一所有者状态文件，两组并存使读者与门禁无法判定哪一组管辖。
- evidence: `grep -cE '^\| [0-9]{3} \|' .specify/features.md` → 117；`sed -n '1,6p'` 逐行读数如上。非本轮修复引入（第 1 轮本包读域仅覆盖 `:10`–`:11` 与 `:133`，未检出）。
- propagation_surface: 特性注册表 → 阶段判读与 `/speckit.feature` 的 reconcile 读数

### r2-wp01-F012 — `checklists/requirements-quality-20261209.md` 全面过期：计数、锚点与开放项清单均与修复后的制品不符
- severity: MEDIUM
- category: 内部不一致
- artifact: `.specify/specs/122-super-sub-channel/checklists/requirements-quality-20261209.md:6`、`:7`、`:11`、`:17`–`:107`、`:113`、`:118`
- statement: `:6` 记 requirements.md 为「343 行 / 31 FR」（实为 385 行 / 35 FR）；`:7` 记 `contracts/`（6 份 / 79 条款）与 `tasks.md`（58 任务行 / 79 绿点）（简报读数为 82 条款 / 62 任务行，**cross-domain**）；`:11` 只列三趟改写（初稿 / repair1 / clarify），未含本轮 analyze 修复；40 条 CHK 的 `file:line` 锚点全部指向改写前行号（例：CHK001 引 `:169`、CHK004 引 `:289`–`:321`、CHK015 引 `:329`，现分别位于 `:170` / `:310`–`:322` / `:346`）；按本包逐条对照，其中 17 条（CHK001/005/007/008/009/013/015/016/017/018/019/021/023/029/034/035/038）的所指问题已在 requirements.md 中被处置却仍列为未完成项。
- evidence: 逐条对照见 §2 / §3；`:118` 写「全部 40 条均为未完成项 — Items marked incomplete require spec updates before `/speckit.analyze`」，而 analyze 阶段正在执行；`:113` 规定 recheck 另开 `checklists/recheck-<date>-<topic>.md`，该文件不存在（`checklists/` 仅两份）。
- propagation_surface: 该清单作为 analyze / implement 的需求质量门输入 → 归并报告的 CHK 去重映射

### r2-wp01-F013 — Session 3 的修复处置记录只覆盖 17 条 HIGH + 4 条 MEDIUM，第 1 轮本包另有 11 条 MEDIUM 无处置条目
- severity: MEDIUM
- category: 覆盖缺口
- artifact: `requirements.md:361`–`:385`（Session 2026-12-09 analyze 上游修复）vs 第 1 轮 `test-evidence/analyze/wp01-findings.md`
- statement: Session 3 逐条记录了 17 条 HIGH（F-01 / E-01 / F-02 / F-03 / F-04 / B-01 / B-02 / wp01-F008 / B-03 / wp01-F010 / E-02 / E-03 / B-04 / B-05 / B-06 / F-05 / G-01）与 4 条 MEDIUM（E-06 / wp01-F029 + wp01-F032 / B-09 / B-10）的处置；第 1 轮本包其余 11 条 MEDIUM（wp01-F018 / F019 / F020 / F022 / F023 / F024 / F025 / F026 / F027 / F033 / F034）在该记录中无处置条目，其中 wp01-F020 事实上已被修复（A-04 `:244` 改为指针引用 FR-008）却无记录，其余 10 条仍开放。
- evidence: Session 3 条目计数 21 vs 第 1 轮本包 35 条；wp01-F020 的修复可由 `:244` 与 FR-008 `:178` 的指针引用证实。`merged-report.md` 的 ID 对照表不在本包读域，本包不核其槽位范围是否本就只覆盖这 21 条。
- propagation_surface: analyze 修复波的可追溯性 → 下一轮 analyze / review 的处置对账

### r2-wp01-F014 — `checklists/requirements.md` 的三项读数与需求实测不符（行数 +1、边界计数 9 / 8 / 13、baseline referent 表述）
- severity: LOW
- category: 内部不一致
- artifact: `.specify/specs/122-super-sub-channel/checklists/requirements.md:7`、`:20`、`:24`
- statement: ① `:7` 记 `scanned: 386 lines`，`wc -l requirements.md` 实测 385（与第 1 轮 wp01-F035 同型的 +1 偏移，可能源自校验器的行计数约定）；② `:24` 仍写「9 条边界」并列出 8 个名字，而 Edge Cases 实为 13 条（`:148`–`:160`）；③ `:20` 把 baseline referent 写成「变更前读数与变更集清单」，与 `requirements.md:305` 的 `BASELINE`（首次落盘提交的第一父提交、判据一律用 `BASELINE..HEAD`）不是同一读法。
- evidence: `wc -l` → 385；`sed -n '146,162p' requirements.md | grep -c '^- '` → 13；`:20` 与 `:305` 逐字对照。
- propagation_surface: none（清单读数精度；其 `[x]` 效力问题见 r2-wp01-F005）

## 5. 复用第 1 轮读数的声明

- 本包**未**复用第 1 轮对框架 owner 页（`shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`.specify/constitution.md`、`skills/internal/run-agent/**`、`skills/external/sdd-loop-driver/**`、`skills/internal/create-team/scripts/dispatch.sh`）的任何读数：本轮未打开这些文件，判定依据全部落在读域四件套内。
- 对 `.specify/features/122-super-sub-channel.md:49` / `:51`（plan 裁决：协议通道不实现、判定引擎零改动）的引用为本轮**实读**，非复用。
- `tasks.md`（62 任务行）与 `contracts/`（82 条款）的读数取自派发简报的 touched-loci 表，本包未打开这两个文件；相关 finding 已标 `cross-domain`。

## 6. 读过的文件清单

- `.specify/specs/122-super-sub-channel/requirements.md`（385 行，全文）
- `.specify/specs/122-super-sub-channel/checklists/requirements.md`（39 行，全文）
- `.specify/specs/122-super-sub-channel/checklists/requirements-quality-20261209.md`（118 行，全文）
- `.specify/features.md`（表头 `:1`–`:11`、122 行 `:133`、表尾列说明；另按 grep 复算数据行数 117）
- `.specify/features/122-super-sub-channel.md`（87 行，全文）
- 基线输入（只读）: `.specify/specs/122-super-sub-channel/test-evidence/analyze/wp01-findings.md`（325 行，全文）
- 口径指针（非判定依据）: `skills/internal/analyze-artifacts/references/detection-and-severity.md`（severity 派生、containment claim 与 DO-NOT-FLAG 段）
