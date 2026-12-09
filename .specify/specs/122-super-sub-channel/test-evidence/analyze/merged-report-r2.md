# 跨产物一致性分析 · 合并报告（第 2 轮） — 122-super-sub-channel

- line `122-super-sub-channel` / run `r20261209T035636Z-122a` / stage `analyze` / stage_attempt **2**
- 归并者：stage-integrator（确定性归并；不重新分析、不派发、不重规划）
- 归并顺序（声明序，逐字遵守）：`analyze-r2-wp01` → `analyze-r2-wp02` → `analyze-r2-wp03` → `analyze-r2-wp04`
- 输入：4 份第 2 轮 findings（`test-evidence/analyze/r2-wp0N-findings.md`）+ 4 份 verdict（wp01 pass / wp02 pass / wp03 pass，38 confirmed / 3 refuted / wp04 pass，a2-w2 修订版）
- 对照基线（只读）：第 1 轮合并报告 `test-evidence/analyze/merged-report.md`
- 口径 owner：`skills/internal/analyze-artifacts/SKILL.md` + `references/validation-and-report.md` §6 + `references/detection-and-severity.md`
- 本阶段只读：`commit_required=false`，未提交、未推送、未修改任何需求/计划/任务/契约/测试/清单制品；唯一写面为本文件

## 0. 汇总（三类汇总 + 门判据读数）

### 0.1 汇总一：本轮新增 findings 严重级统计（verdict 应用后）

| 严重级 | wp01 | wp02 | wp03 | wp04 | 合计 |
|---|---|---|---|---|---|
| CRITICAL | 0 | 0 | 0 | 0 | **0** |
| HIGH | 6 | 1 | 4 | 4 | **15** |
| MEDIUM | 7 | 8 | 11 | 5 | **31** |
| LOW | 1 | 4 | 3 | 1 | **9** |
| **合计** | **14** | **13** | **18** | **10** | **55** |

- verdict 应用后：**无 finding 被驳回、无 severity 调整**；15 条 HIGH 全部 confirmed（`r2-wp01-F005` / `r2-wp01-F006` 为 `confirmed-with-evidence-note`，主张与严重级不变、证据指针按 verdict 修正；wp02 的 1 条 HIGH 经 `validated: direct re-read` 独立确认）。
- 55 条全部为本轮新增（New Since Last Run）；无 carried-over 行（见 §14）。

### 0.2 汇总二：第 1 轮 CRITICAL/HIGH 逐条判定汇总

**基线口径**：第 1 轮合并报告主表的 C/H 集合（1 CRITICAL + 31 HIGH = **32 条**），与第 1 轮合并报告 §16 的合并 ID 逐条对应。

| 包 | 第 1 轮 C/H（合并基线） | resolved | partially-resolved | unresolved | invalidated-by-change |
|---|---|---|---|---|---|
| wp01 | 17 HIGH（`F-01`–`F-05` / `B-01`–`B-06` / `C-01`–`C-02` / `E-01`–`E-03` / `G-01`） | 13 | 4 | 0 | 0 |
| wp02 | 3 HIGH（`C-09` / `F-10` / `F-11`） | 3 | 0 | 0 | 0 |
| wp03 | 5 HIGH（`F-22` / `F-23` / `B-16` / `F-24` / `A-02`） | 4 | 1 | 0 | 0 |
| wp04 | 1 CRITICAL + 6 HIGH（`A-09` / `A-10` / `F-30` / `E-18` / `B-18` / `B-19` / `A-11`） | 5 | 2 | 0 | 0 |
| **合计** | **1 CRITICAL + 31 HIGH = 32** | **25** | **7** | **0** | **0** |

> 口径注记：wp02 包内自报「第 1 轮本包 4 条 HIGH」，其中第 4 条 `F-09` / `wp02-F001` 已在第 1 轮验证波**下调为 MEDIUM**（第 1 轮合并报告 `F-09`），四项均判 resolved。若采包内检测时口径，则合计 33 条、resolved 26；归并采用第 1 轮合并报告基线（32 条）为权威口径。门读数只使用 unresolved，两种口径同为 **0**。

**partially-resolved 全部条目（7 条，下一轮修复的输入）：**

| 序 | 合并 ID / 原 ID | 残留（一句话） | 第 2 轮承接 |
|---|---|---|---|
| 1 | `C-01` / wp01-F008 | 度量口径段已落地，但 4 项可复算定义仍缺：SC-006 成员②/⑦无具名 owner 文件、SC-009「标记为 modify」无来源、SC-010 镜像映射与检查命令未指名、SC-007 机制→文件判定方法未定义 | `C-18`（r2-wp01-F006） |
| 2 | `C-02` / wp01-F010 | `channel_preference` 已给出字段名/取值域/缺省/设定者，但「`stdio-only` MUST 压制支持读数」与 FR-013「支持则 MUST 优先协议」对同一读数明文互斥 | `F-34`（r2-wp01-F001） |
| 3 | `E-02` / wp01-F011 | SC 的 `承载：` 引用与验收场景引用已补齐（SC 承载去重 27 条 FR），但 FR→验收出口仍缺 5 条（FR-012/022/024/025/029），且 `checklists/requirements.md:30` 的 `[x]` 覆盖声明被同域证据否证 | `E-26`（r2-wp01-F005） |
| 4 | `F-05` / wp01-F015 | `checklists/requirements.md:7` 已重盖章并取代旧声明，但 `:24` 边界计数（9/8/13）与 `:30` FR 覆盖声明仍被否证 | `E-26` / `F-38`（r2-wp01-F005 / F014） |
| 5 | `A-02` / wp03-F005 | 四处成员集已收敛为指针引用，但「零新增机制」三套词表并存（FR-021 / owner 页 § Zero Second Mechanism / C-079 内联六成员），且 C-055 自认两者不同词表却未规定冲突时谁 governs | `A-13`（r2-wp03-F008） |
| 6 | `A-10` / wp04-F002 | 下行七字段与消息类已清除，但上行回传要素仍以中文散文复述 4/5 成员；另 `research.md:316` 结算值域行是否构成 C-074 残留待裁定（`cross-domain`；被证伪的旧证据子句已按 a2-w2 修订替换为直接重读） | `F-56`（r2-wp04-F001） |
| 7 | `A-11` / wp04-F007 | Q6 表已登记「转引用」义务，但 `skills/internal/run-agent/SKILL.md:131-135` 载体未改（七字段标识符仍逐字列出且同句称「never copied here」），消除义务落在实现阶段；tasks 侧认领属 `cross-domain` | 无新 finding 承接（实现阶段义务） |

**unresolved 全部条目：0 条（空）。**

### 0.3 汇总三：已驳回与跨包抑制

| 项 | 条数 | 说明 |
|---|---|---|
| 已驳回（finding 级 `refuted`） | **0** | 无 finding 从主表删除；§5 留空表 |
| 非 finding 的 evidence / readings 检查被驳回 | **3** | 全部来自 wp03 verdict（`r2-wp03-F006-evidence` / `r2-wp03-F007-evidence` / `r2-wp03-§0-readings`）；仅证据数字缺陷，不改变任何主张与严重级；修正已并入对应行 Evidence 列（§5） |
| 跨包重复抑制 | **0** | 4 包读域按文件级互斥；6 组候选对判定为「不抑制」（§6） |
| severity 调整 | **0** | — |

> 另：wp04 的 a2-w1 波曾对 `A-10` 的一条证据子句给出 `refuted-evidence`；该结果已被 a2-w2 修订消费（判定值 `partially-resolved` 与残留指针保留），不属本轮 verdict 的 finding 驳回。

### 0.4 门判据读数与门判定

| 读数 | 数值 |
|---|---|
| **本轮新增 CRITICAL + HIGH 条数** | 0 + 15 = **15** |
| **第 1 轮 C/H 中 unresolved 条数** | **0**（合并基线 32 条中） |

**门判定：不通过。** 两项不同时为 0 —— 第 1 轮 C/H 已全部闭合（resolved 25 / partially-resolved 7 / unresolved 0），但本轮新增 15 条 HIGH 仍开放。按 owner §6「a cleared backlog and a clean rerun are different claims」，本报告不得读作 ready to implement。

### 0.5 verdict 应用台账

| 包 | attempt | verdict 文件 | verdict | checks | confirmed | refuted | 备注 |
|---|---|---|---|---|---|---|---|
| wp01 | r2-wp01-a2-w1 | `122-super-sub-channel-analyze-r2-wp01-a2w1.verdict.json` | pass | 25（14 新增 finding + 10 第 1 轮判定 + 1 包内机械读数） | 25（2 条 confirmed-with-evidence-note；1 条非 finding 的 confirmed-with-defect） | 0 | severity 无调整 |
| wp02 | r2-wp02-a2-w1 | `122-super-sub-channel-analyze-r2-wp02-a2w1.verdict.json` | pass | 13（全部为本轮 finding） | 13 | 0 | HIGH 经 `validated: direct re-read` 确认（§5.5 Subagent-unavailable fallback） |
| wp03 | r2-wp03-a2-w1 | `122-super-sub-channel-analyze-r2-wp03-a2w1.verdict.json` | pass | 41（18 新增 finding + 3 非 finding 检查 + 20 第 1 轮判定） | 38 | 3（均非 finding） | evidence 数字修正已并入 `B-22` / `F-49` 行 |
| wp04 | r2-wp04-a2-w2 | `122-super-sub-channel-analyze-r2-wp04-a2w2.verdict.json` | pass | 11（6 delta + 5 spot） | 11（pass） | 0 | a2-w2 修订经逐字保留核验；底层 18 条 confirmed 由 a2-w1 波给出 |

### 0.6 主表 / 溢出切分与 ID 前缀映射

- 主表上限 50 行（owner §5）；本轮 55 条 finding 的切分：**主表 = 15 HIGH + 31 MEDIUM = 46 行；溢出摘要 = 9 LOW**（§17）。每行仍带新 ID、原 ID、严重级、类别与一行主张，不丢行。
- ID 前缀按 worker 声明类别的主名词映射到 owner 八通道字母（`detection-and-severity.md` § The eight passes），并**延续第 1 轮合并报告的类内序号最大值**（A-12 / B-20 / C-16 / E-23 / F-33 / G-02），使 ID 跨运行稳定、不重用：本轮新增 `A-13`–`A-14`、`B-21`–`B-23`、`C-17`–`C-24`、`E-24`–`E-35`、`F-34`–`F-61`、`G-03`–`G-04`。
- §16 的 ID 对照表覆盖**全部 55 条**（含溢出 9 条）。

| 声明类别（worker 原值主名词） | owner 检测通道 | 前缀 | 本轮条数 |
|---|---|---|---|
| 重复定义 / duplication | A · Duplication | `A` | 2 |
| 歧义 / ambiguity | B · Ambiguity | `B` | 3 |
| 欠指定 / underspecification | C · Underspecification | `C` | 8 |
| 覆盖缺口 / coverage-gap | E · Coverage gaps | `E` | 12 |
| 内部不一致 / inconsistency | F · Inconsistency | `F` | 28 |
| 特性链接问题 | G · Feature relevance & accuracy | `G` | 2 |
| （本次无） | D · Constitution alignment | `D` | 0 |
| （本次无） | H · Checklist accountability | `H` | 0 |
| （本次无） | I · Decision Tension records | `I` | 0 |

## 1. analyze-r2-wp01 — 读域：`requirements.md`（385 行）；`checklists/`（两份）；`.specify/features.md`（表头与 122 行）；`.specify/features/122-super-sub-channel.md`

- attempt `r2-wp01-a2-w1`；verdict `pass`；本节新增 findings 14 条（主表 13 / 溢出 1）
- 节内排序：原 finding id 字典序

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation | Evidence（verdict 核验指针） |
|---|---|---|---|---|---|---|---|
| `F-34` | 内部不一致 | FR-003 / FR-013 → SC-004（`final`）→ plan → tasks / 实现（判定链本体） | **HIGH** | `requirements.md:170`（FR-003）vs `:186`（FR-013）；`:313`（SC-004）；`:103`（US3 Independent Test） | FR-003 写「`channel_preference = stdio-only` MUST 使选中通道为 stdio 且理由非空（可压制一个「支持」读数）」；FR-013 写「读数支持**且**载体形态可采纳时 MUST 优先协议通道」，管辖规则未把派发声明列为前提。同一读数（支持 + 形态可采纳 + `stdio-only`）下两条 MUST 指向不同通道；SC-004 把该组合列为必须给出唯一答案的格却未指名管辖条款。 | — | confirmed HIGH：`grep -n channel_preference` → `:103/:170/:313/:374`，`:186` 无命中；冲突需求 + 传播面 SC-004（final），非 `none` |
| `E-24` | 覆盖缺口 | SC-002 / SC-004 / SC-005（均为 `final` 判据）→ 验证门 → tasks 的 `[green:]` 认领 | **HIGH** | `:311`（SC-002 ← FR-034/FR-035）、`:313`（SC-004 ← FR-032）、`:314`（SC-005 ← FR-017） | 三处 `承载：` 引用与判据不可同时成立：SC-002 的「任取一条记录」不可验证 FR-034 的双侧冲突行与 FR-035 的重试义务；SC-004 矩阵无「支持但载体形态不可采纳」维，而 FR-032 全部义务在该维；SC-005 明文不执行跨通道逐值比对，而 FR-017 要求两通道语义相同。 | — | confirmed HIGH（三处 `final` → untestable acceptance criterion） |
| `E-25` | 覆盖缺口 | SC-003（`final`；承载 FR-008 的封闭清单声明）→ 探测实现与契约测试 | **HIGH** | `:178`（FR-008 成员集 ①…⑤）vs `:312`（SC-003）；`:86`（US2 Independent Test） | FR-008 自述「US2 正文与验收场景、FR-011、A-04、Edge Cases 与 SC-003 MUST 按指针引用本成员集」，但 SC-003 既未引用该成员集，判据也只测成员 ①（工作树读数 delta）；成员 ②③④⑤（不启动进程/不占端口/不改状态/无持久状态）在 13 条 SC 中无任何判据。 | — | confirmed HIGH：「探测零副作用」指针命中集 `:82/:90/:159/:178/:181/:244/:358/:379`，不含 `:312`；成员②–⑤无判据 |
| `C-17` | 欠指定 | SC-001（`final` 判据）→ owner 页落地的唯一性验证 → 变更集结构审计 | **HIGH** | `:310`（SC-001）、`:307`（repo scan 口径）、`:168`（FR-001）、`:36`、`:233`–`:234`；`.specify/features.md:133`；`.specify/features/122-super-sub-channel.md:5` | SC-001 要求「含该定义性正文的文件计数为 1，其余出现位置均为路径引用」，但未定义什么算「规范性定义正文」、也未给允许例外集（OSOT 允许的测试字面量与机器再生成副本两类重复）；本仓至少三个文件已内联两成员枚举且无指向 owner 页的路径引用。 | — | confirmed HIGH：三处内联实测（requirements `:36/:168/:233-234`、features.md `:133`、features/122 `:5`）；`:307` 只定义扫描范围 → 判据不可判定 |
| `E-26` | 覆盖缺口 | FR-012 / FR-022 / FR-024 / FR-025 / FR-029 → 验证门（无验收出口）→ tasks 条款认领；`checklists/requirements.md` 作为 requirements 阶段放行依据 | **HIGH** | `:182`、`:198`、`:200`、`:201`、`:208`（五条 FR）；`:277`（RS-010）；`checklists/requirements.md:30` | 五条 FR 既不被任何 SC 的 `承载：` 引用，也不被任何验收场景承载（FR-012 只在 RS-008 `:275` 与 EP-006；FR-022/024/025 只在 RS-010 `:277` 与 Edge Cases `:157`；FR-029 只在 RS-003/RS-004）——相应 `Joint acceptance` 指向的 SC 均不测其义务。`checklists/requirements.md:30` 却已勾选 `[x]`「每条 FR … 被 SC-001…SC-013 的判据或故事场景显式引用覆盖」。 | — | confirmed-with-evidence-note（HIGH 不变）：机械复算 SC 承载去重 **27** 条（findings §1 记 26 为笔误）；缺口恰为 5 条；证据瑕疵更正：RS-003 `:270` 的 `Joint acceptance` 实为「（SC-009）」，「未指名任何 SC」只对 RS-004 成立；`:157` 只引 FR-022 |
| `C-18` | 欠指定 | SC-006 / SC-007（`final`）、SC-009 / SC-010（`supporting`）→ 验证门 → 证据采集口径 | **HIGH** | `:315`（SC-006）、`:316`（SC-007）、`:318`（SC-009）、`:319`（SC-010）；`:303`–`:308`（度量口径段） | 度量口径仍缺 4 项可复算定义：① SC-006 成员②退出记录与成员⑦确认门在需求内无具名 owner 文件；② SC-009 的「标记为 modify」未指名标记来源；③ SC-010 的「对应框架源文件」映射与「镜像一致性检查」命令未指名；④ SC-007 把 8 个机制映射为文件计数的判定方法未定义。 | — | confirmed-with-evidence-note（HIGH 不变）：证据瑕疵更正——「标记为 modify」实测 2 处（`:137` 与 `:318`），`:137` 同样未指名来源，缺口成立；SC-006/SC-007 为 `final` |
| `F-35` | 内部不一致 | RS-006 → SC-006 的逐成员审计范围 | MEDIUM | `:273`（RS-006）vs `:188`（FR-015）、`:315`（SC-006） | RS-006 的 `Joint acceptance` 只列 FR-015 七项成员中的 4 项（哨兵字面量、watcher 判定表与退出码、阶段 deadline、确认门），缺退出记录、卡死处置、结算值域与每值正证据要求；FR-015 的指针引用对象列表不含 RS 行，读者可把 4 项子集读作 SC-006 的可执行范围。 | — | confirmed MEDIUM（SC-006 自身判据仍为 7 项，不封顶 HIGH） |
| `G-03` | 特性链接问题 | 特性注册表 → 阶段判读与后续门禁（索引 / 详情 / 需求三方读数） | MEDIUM | `.specify/features/122-super-sub-channel.md:22`、`:86`、`:5`；`.specify/features.md:133` | 详情文件 `:22` 仍记「31 FR」（同文件 `:69` 与 requirements 均为 35 FR）；`:86` 记「58 条任务行 / 79 条契约条款绿点」（现为 62 / 82，读数取自简报 touched-loci 表，`cross-domain`）；`:5` 与索引行 `:133` 的「零新增机制」只列 8 项中的 6 项（缺第二 ownership 模型、第二渲染器）。 | — | confirmed MEDIUM；`cross-domain` 读数经验证器独立复算成立（62 任务行 / 82 条款 / 6 份契约） |
| `C-19` | 欠指定 | FR-005 / FR-007 / FR-013 / FR-017 → SC-004 / SC-005 / SC-008 → 验证门 | MEDIUM | `:107`（US3 AS1）、`:313`（SC-004）、`:125`–`:127`（US4 AS2–AS4 已标）、`:317`（SC-008）；`features/122:49`、`:51` | 本线 plan 裁决协议通道不实现、不引入新回传载体，US4 AS2–AS4 已标「本线不执行」条件义务；但 US3 AS1 与 SC-004 的「支持」格在本线同样不可执行，却无同类标注。SC-008 的前件不成立时记 pass / not-applicable / vacuous 仍未定义；FR-005 / FR-007 的 owner 页修订义务被推给后续特性，但两条 FR 仍是无条件 MUST。 | — | confirmed MEDIUM |
| `F-36` | 内部不一致 | FR-004 / SC-002 → 记录 schema 与派发记录写入实现 → tasks | MEDIUM | `:171`（FR-004）vs `.specify/features/122-super-sub-channel.md:51`；`:311`（SC-002） | FR-004 指名 `scripts/python/role-edge-check.py` 的 attempt 记录读取路径与其契约测试为 schema 校验者，而同域 `features/122:51` 记该引擎与其契约测试**零改动**；零改动的读取者只能验证「变更前记录仍解析出相同字段集与值」，无法验证新增的通道身份/选择理由/能力读数指针三个字段本身。SC-002 要求三字段「非空、可解析」，却未指名解析者、解析深度或失败读法。 | — | confirmed MEDIUM（`cross-domain`：引擎实际读取路径与契约测试内容未核） |
| `G-04` | 特性链接问题 | 特性注册表 → 阶段判读与 `/speckit.feature` 的 reconcile 读数 | MEDIUM | `.specify/features.md:3`–`:6` | 表头并列两组互相冲突的读数：`:3` `Last Updated: 2026-12-09` + `:4` `Total Features: 117`，与 `:5` `Last Updated: 2026-12-07` + `:6` `Total Features: 111`。数据行实测 117 行，与前一组相符，后一组为过期残留；索引是单一所有者状态文件，两组并存使读者与门禁无法判定哪一组管辖。 | — | confirmed MEDIUM（数据行 117 vs 111） |
| `F-37` | 内部不一致 | 该清单作为 analyze / implement 的需求质量门输入 → 合并报告的 CHK 去重映射 | MEDIUM | `.specify/specs/122-super-sub-channel/checklists/requirements-quality-20261209.md:6`、`:7`、`:11`、`:17`–`:107`、`:113`、`:118` | 该清单全面过期：`:6` 记「343 行 / 31 FR」（实为 385 行 / 35 FR）；`:7` 记 contracts 79 条款与 tasks 58 行（现 82 / 62，`cross-domain`）；`:11` 只列三趟改写；40 条 CHK 的 `file:line` 锚点全部指向改写前行号，其中 17 条的所指问题已在 requirements.md 中被处置却仍列为未完成项；`:118` 写「全部 40 条均为未完成项」而 analyze 正在执行；`:113` 规定 recheck 另开文件，该文件不存在。 | — | confirmed MEDIUM（锚点抽样：CHK001 `:169/:296` → `:170/:313`、CHK004 `:289-321` → `:310-322`、CHK015 `:329` → `:346`） |
| `E-27` | 覆盖缺口 | analyze 修复波的可追溯性 → 下一轮 analyze / review 的处置对账 | MEDIUM | `requirements.md:361`–`:385`（Session 3 处置记录）vs 第 1 轮 `test-evidence/analyze/wp01-findings.md` | Session 3 逐条记录了 17 条 HIGH 与 4 条 MEDIUM 的处置；第 1 轮本包其余 11 条 MEDIUM 在该记录中无处置条目，其中 wp01-F020 事实上已修复（A-04 `:244` 改为指针引用）却无记录，其余 10 条仍开放。 | — | confirmed MEDIUM（Session 3 条目计数 21 vs 第 1 轮本包 35 条） |
| `F-38` | 内部不一致 | `none` | LOW | `checklists/requirements.md:7`、`:20`、`:24` | 三项读数与需求实测不符：① `:7` 记 `scanned: 386 lines`，`wc -l` 实测 385（+1 偏移）；② `:24` 仍写「9 条边界」并列出 8 个名字，而 Edge Cases 实为 13 条；③ `:20` 把 baseline referent 写成「变更前读数与变更集清单」，与 `requirements.md:305` 的 `BASELINE`（首次落盘提交的第一父提交、判据一律 `BASELINE..HEAD`）不是同一读法。 | — | confirmed LOW（`propagation_surface = none` → 封顶 MEDIUM） |

> `Recommendation` 列：四个 worker 包均未产出 recommendation 字段；归并者不得发明补救编辑（owner §9），故填 `—`，留待 next-actions 步骤。`Evidence` 列为 owner §6 七列之外的扩展列，用于保留 verdict 已核验的证据链；owner §6 的七列全部在场。

## 2. analyze-r2-wp02 — 读域：`plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`

- attempt `r2-wp02-a2-w1`；verdict `pass`；本节新增 findings 13 条（主表 9 / 溢出 4）
- 节内排序：原 finding id 字典序

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation | Evidence（verdict 核验指针） |
|---|---|---|---|---|---|---|---|
| `E-28` | 覆盖缺口（兼内部不一致） | SC-002（`feature-ref.md:109`）→ tasks / 实现 / 跨特性重叠预检消费面 | **HIGH** | `data-model.md:68`、`plan.md:155-188`（Expected Artifact Set）、`:192-205`（Mirror Obligations）、`:140`、`:175`、`feature-ref.md:17-27`、`:37-48` | `data-model.md:68` 声明的第四写入方 `skills/internal/create-team/SKILL.md` § Report 在 plan 的 Expected Artifact Set（9 项）、Mirror Obligations（10 行）与 feature-ref 的九项交付根/镜像映射中均不出现。按该读法，团队座位载体在本变更集内没有写入方，SC-002 对其派发记录不可满足；按 plan/feature-ref 的读法（只把 `dispatch.sh` 记为写入方），`data-model.md:68` 的写入方映射错误。两种读法都要求一次裁定。 | — | confirmed HIGH，`validated: direct re-read`（§5.5 Subagent-unavailable fallback）；四份制品机械核对：`create-team/SKILL.md` 仅出现在 `data-model.md:68` 一处 |
| `F-39` | 内部不一致 | 计划 → 任务 / 实现（`test_channel_selection.py` 的六格断言与 SC-004） | MEDIUM | `data-model.md:107`（不变量 2）· `quickstart.md:87-94`（六格矩阵）· `quickstart.md:100` | 不变量 2 收尾句写「因此不存在「读数 `supported` 但通道落 `stdio`」的第七格」，而六格矩阵第 4 格正是 `stdio-only` + `supported` → `stdio`（理由 `declared-stdio-only`）；`quickstart.md:100` 的同题表述带「来自不可采纳载体」限定，`data-model.md:107` 丢了该限定，按字面读与第 4 格互斥。 | — | confirmed MEDIUM |
| `F-40` | 内部不一致 | 计划 → 任务 / 实现（T-003 决策的成立依据） | MEDIUM | `plan.md:103` | 同一条实测读数先写 `grep -n 'rm -f\|find .* -name\|rotate\|retention'` 在三份脚本中零命中，紧接着写「唯一的 `rm -f` 作用于脚本自身的临时文件」——备选集含 `rm -f`，两读互斥。底层事实在读域外，`cross-domain`，不判定真值。 | — | confirmed MEDIUM |
| `C-20` | 欠指定 | 计划 → 任务 / 实现（T-004 决策与 `revision_trigger`） | MEDIUM | `plan.md:114`（discriminating_evidence）· `plan.md:116`（revision_trigger） | 判别证据 (b) 的结果空间只写「缺失计数 = 0 → 决策成立；缺失计数 ≥ 2 → 反题成立」，`revision_trigger` 同样以「≥2 次」为重开条件；计数 = 1 落在两极之外，既不判决策成立也不触发重开，该点不可判。本条不属 `dtr-*` 标签域（该域裁决为 0）。 | — | confirmed MEDIUM |
| `F-41` | 内部不一致 | SC-002（`feature-ref.md:109`）→ tasks / verification | MEDIUM | `plan.md:104`（T-003 expected_sacrifice）· `plan.md:115`（T-004 expected_sacrifice）· `feature-ref.md:109`（SC-002） | `plan.md:104` 写「本线没有为它单列 SC」（传感器 = `capability_probe_ref` 悬空计数），`plan.md:115` 写「该可达性没有任何成功判据承载」（传感器 = 派发记录缺失通道字段计数）；而 `feature-ref.md:109` 的 SC-002（`final`）证据面正是三字段非空可解析，与两个传感器逐项对应。两份读域内制品对「有无 SC 承载」给出相反断言。 | — | confirmed MEDIUM（`cross-domain`：requirements 侧抽样强度不判） |
| `E-29` | 覆盖缺口 | SC-005（`feature-ref.md:112`）→ tasks / verification | MEDIUM | `quickstart.md:113`（判据 2）· `:116`（读数标题）· `:118-131`（读数）· `:133` · `feature-ref.md:112` | 判据 2 要求「判定引擎的动作集、退出码与**违例种类集合**零新增」，而 `:116` 的基线标题与 `:133` 的结论句只列动作集与退出码；违例种类集合在读域内无任何基线读数。`:128` 的输出以 `…` 截断、`:130` 的退出码说明含 `(…)`，违例种类是否出现在 `--help` 中不可由该读数推导；`feature-ref.md:112` 却把三者都归给 `--help` 读数。 | — | confirmed MEDIUM |
| `C-21` | 欠指定 | SC-003（`feature-ref.md:110`）+ E-4 记录形态 → tasks / verification | MEDIUM | `quickstart.md:67` · `:70` · `data-model.md:84-87` · `plan.md:87` | `quickstart.md:67` 称 `/home/agent/.local/bin/qodercli` 是符号链接，并称「E-4 的 `cli_resolved_path` 与 `target_sha256` 使两者在记录上可区分」；E-4 只有一个路径字段（另一个是内容哈希），两条路径不可能同时入记录。扫描对象声明为「`command -v` 解析到的可执行文件」，而 `:70` 的三次确定性扫描实际作用于真实路径；记录落哪条路径、`target_sha256` 取哪个文件，制品未声明。 | — | confirmed MEDIUM |
| `C-22` | 欠指定 | SC-005 / SC-006 / SC-007 → tasks / verification | MEDIUM | `feature-ref.md:112`、`:113`（SC-006「FR-015 封闭成员集（7 项）」）、`:114`（SC-007「FR-021 封闭成员集（8 项）」）· `quickstart.md:110`、`:114` | 三条 SC 的证据面在读域内给出具体 requirements 侧口径（SC-005 改 stdio 单侧；SC-006 的 FR-015 成员集 7 项；SC-007 的 FR-021 成员集 8 项），其 owner 是 `requirements.md`（读域外）。读域内三处口径自洽，但与第 1 轮合并报告的互异读数不同；本包不判定 requirements 现行文本是否一致（`cross-domain`）。 | — | confirmed MEDIUM |
| `E-30` | 覆盖缺口 | 计划 → 任务 / 实现（E-3 落点） | MEDIUM | `data-model.md:68`、`:90`、`feature-ref.md:59` | `data-model.md:68` 写落点清单「按 owner 页 § Carrier Evidence 的载体 ID **逐个对应**」并只列四类载体（驱动阶段派发 / 外部 CLI 子进程 / 团队座位 / 原生宿主子代理）；读域内可见的载体 ID 词表规模是 C1–C6。四类与 C1–C6 的对应关系、其余 ID 是否也需要通道字段落点，读域内无声明（`cross-domain`）。 | — | confirmed MEDIUM |
| `F-42` | 内部不一致 | `none` | LOW | `plan.md:55` | Constitution Check 表头为 4 列（`#` / `Principle` / `Compliance` / `Evidence`，`:39`），行 XV 以一个多余的空单元格结尾（5 格）；`:41-64` 的 24 行中仅该行为 5 格，其余 23 行 4 格。该行由 F-17 修复引入。 | — | confirmed LOW |
| `F-43` | 内部不一致 | `none` | LOW | `plan.md:161`、`:163` · 对照 `:388`、`:393` | Expected Artifact Set 注记仍写 `channel-owner.contract.md = C-001…C-019`、`channel-selection.contract.md = C-035…C-044`，而同一文件 Phase 1 表声明前者 20 条款（+C-080）、后者 12 条款（+C-081/C-082）；`:388`/`:393` 与 feature-ref 彼此一致，仅两处注记滞后。 | — | confirmed LOW |
| `F-44` | 内部不一致 | `none` | LOW | `plan.md:310`（pattern）· `:312`（command）· `:314`（hits） | F11 的 hits 记录「E-4 原字段名 `probe_version` 在 `tests/contract/test_exec_quant_channel_boundary.py:130` 命中 1 处」，但该事实的 pattern/command 只含 `probe_record_version` 等新字段名；`probe_record_version` 不含子串 `probe_version`，该命中读数无法由记录复现。 | — | confirmed LOW |
| `B-21` | 歧义 | `none` | LOW | `data-model.md:49` · 对照 `:88`、`:90` | `:49` 以裸「表二」指代 owner 页 C-009 的载体形态判定表，而同文件 `:88` 写作「C-009 **表一**」、`:90` 写作「C-009 **表二**」；`data-model.md` 自身只有一张表（`:37-45`），无「表二」，裸指代会把读者引向本文件内不存在的对象。 | — | confirmed LOW（`surface = none`） |

> `Recommendation` 与 `Evidence` 列说明同 §1 表末注。

## 3. analyze-r2-wp03 — 读域：`contracts/`（6 份 / 82 条款）、`tasks.md`（62 任务行）

- attempt `r2-wp03-a2-w1`；verdict `pass`（38 confirmed / 3 refuted）；本节新增 findings 18 条（主表 15 / 溢出 3）
- 节内排序：原 finding id 字典序
- 已核对的确定性裁决：`validate-decision-tensions.py` → `status: ok`、`records: 4`、六标签全 `pass` / `severity 0`、`channel.high = 0`（F-48 等为标签域外的内容观察）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation | Evidence（verdict 核验指针） |
|---|---|---|---|---|---|---|---|
| `F-45` | inconsistency | 计划 → 任务 / 实现（按条款体字面实现的探测脚本与派发面会产出 C-006 / C-037 / C-038 全部判定为红的记录） | **HIGH** | `contracts/channel-owner.contract.md:67`（C-080）↔ `:100`（守卫义务）、`:21`（C-006）；`contracts/channel-selection.contract.md:15`（C-037）、`:17`（C-038）、`:11`（C-035） | C-080 条款体只写「载体形态不可采纳时 MUST 回退到 `stdio` 通道并按 C-036 留下具名理由与能力读数指针」，**未规定读数同时降级**；按字面会产出「通道 = stdio 且读数 = supported」的记录，而 C-006 的封闭四格表（不得增删格）与 C-038 的六格矩阵均无此格、C-037 又禁止 `stdio` 且 `channel_reason` 缺失或为空。C-080 守卫义务、C-035 与 T026 三方均写读数降级为 `unsupported`，唯独条款体缺失。 | — | confirmed HIGH |
| `E-31` | coverage-gap | 任务 → 实现（DoD-3 的 C-080 绿点与 DoD-4 的红先行义务依赖一个无人认领写作的测试函数） | **HIGH** | `contracts/channel-owner.contract.md:92`（C-080 计划测试）↔ `tasks.md:173`（T012）、`:193`（T060）、`:331`（T053） | C-080 的唯一计划测试 `test_channel_probe.py::test_supported_requires_admissible_carrier` 没有任何测试作者行认领其写作：T012 的断言清单逐条点名 C-009/C-010/C-016/C-020…C-034，不含 C-080；T060 只产 `tests/fixtures/channel/` 逆样本夹具与对 T008/T014 产出的核对；对照 T061/T062/T063 均显式写「…的断言（由 T019 / T027 写作）」——而 T053 要求该函数承载 C-080 全绿。 | — | confirmed HIGH |
| `F-46` | inconsistency | 任务 → 实现（T057 的「全量变更集」零新增机制审计可在七个成员未落位时通过 → 计数偏低的假绿） | **HIGH** | `tasks.md:349`–`:355`（Phase Dependencies）↔ `:291`（T038）、`:339`（T057）、`:331`–`:341`（T053…T058）、`:94`（blockedBy 语义） | 跨故事依赖只以散文存在于 § Phase Dependencies，无任何 `blockedBy` 边承载：T038 的祖先集为 {T034–T037, T059}，不含 US1…US4 任何行；T057 与 T053…T058 的祖先集不含 T009 / T014 / T015 / T016 / T021 / T022 / T023 / T024——七个变更集成员的 owning row 全部不在审计行祖先集内；三个测试文件的作者行（T012/T019/T027）同样不在 T053…T058 的祖先集内。 | — | confirmed HIGH（111 条 blockedBy 边闭包复算；图自身 0 缺陷） |
| `F-47` | inconsistency | 任务 → 实现（T027 的 MUST NOT 无法在 C-068 的声明测试函数内满足） | **HIGH** | `tasks.md:245`（T027）↔ `contracts/engineering-discipline.contract.md:60`（C-068 可追溯性行） | T027 要求「C-068：C-053 的既有记录/legacy 半边与 C-054 的既有 runner 半边 MUST 各有独立断言组，MUST NOT 以 C-053 的测试函数代替 runner 半边的证据」，而 C-068 在可追溯性表中的唯一计划测试正是 C-053 的 `test_carrier_and_settlement.py::test_legacy_records_untouched`；按契约执行即违反 T027，按 T027 执行则 C-068 失去其唯一计划测试。 | — | confirmed HIGH |
| `F-48` | inconsistency | 计划 → 任务 / 实现（探测脚本的分支实现与夹具树；C-035 / C-080 的可验证性） | MEDIUM | `contracts/capability-probe.contract.md:19`（C-024 ④b/④c）↔ `contracts/channel-owner.contract.md:36`–`:45`（C-009 表一/表二）、`:57`（C-015） | ① ④c 条件写作「一个匹配但**该协议**在表二中无行」，而表二按**载体形态**成键，条件本身 ill-formed；② 表二的 `undeclared-carrier` 行与 ④c 同读数同理由且无消歧；③ 表一两行都命中表二，`local-socket-protocol` 行无表一映射，`supported` 在当前阶梯+表下不可达，T005 夹具清单也无 `supported` 夹具却要求为 ④c 造合取夹具。 | — | confirmed MEDIUM（`supported` 不可达为事实陈述，`:45` 已声明 local-socket-protocol 为保留形态，不构成证伪） |
| `B-22` | ambiguity | 计划 → 任务 / 实现（错误读法会把断言写进错误的测试文件，与 T012/T019/T027 的作者行分配冲突） | MEDIUM | 6 份契约的可追溯性表（61/82 行使用 `::` 缩写），代表行 `contracts/channel-owner.contract.md:79`（C-007）、`:80`（C-008）、`:82`（C-010）、`:86`（C-014）、`:87`（C-015） | 计划测试列的 `::` 缩写未在任何契约中定义解析规则；「承接上一行的模块」与「本契约的默认模块」两种读法对 C-007/C-008/C-010/C-014/C-015 给出不同模块归属（tasks 侧只对「上一行」读法自洽）；该歧义已实际造成第 1 轮一次错误归属。 | — | confirmed MEDIUM；evidence 分项行数经 verdict 纠正为 **12/12/7/9/13/8**（合计 61 不变；capability-probe 9→12、channel-selection 12→7、carrier-and-settlement 7→9） |
| `F-49` | inconsistency | 任务 → 实现（调度器对 `[P]` 的处理） | MEDIUM | `tasks.md:92`（`[P]` 定义）↔ 21 个任务行（T002 T015 T016 T021 T022 T023 T024 T029 T030 T031 T032 T038 T039 T040 T041 T042 T043 T044 T045 T047 T049） | `[P]` 在 § Format 中定义为「Can run in parallel (different files, **no dependencies**)」，而 21 个任务行同时带 `[P]` 与 `[blockedBy: …]`；§ Format 未定义并存语义或 `blockedBy` 优先。第 1 轮 F009/F021 的修复是「补 `blockedBy`」而保留 `[P]`，故该矛盾为修复引入。 | — | confirmed MEDIUM；evidence 经 verdict 纠正——仅 `[P]` 无 `blockedBy` 实为 **9 行**（T003 T005 T006 T012 T019 T027 T034 T035 T036），**T060 不带 `[P]`** |
| `A-13` | duplication | 计划 → 任务 / 实现（T038/T057 的审计词表、T027 的 C-015 断言、`research.md` 的形态边界说明） | MEDIUM | `contracts/engineering-discipline.contract.md:11`（C-055）、`contracts/channel-owner.contract.md:57`（C-015）、`contracts/research.contract.md:27`（C-079） | 「零新增机制」义务类并存三套词表：① C-055 按指针引用 FR-021 并明写「MUST NOT 另立成员集」；② C-015 按指针引用 owner 页 § Zero Second Mechanism 却在同句点名「transport 或通知通道」两个成员（与自身「MUST NOT 复述其成员清单」互斥）；③ C-079 直接内联六成员清单。C-055 自认 ① 与 ②「不是同一词表」却未规定冲突时谁 governs，因此新增一个属 owner 页但不属 FR-021 的成员仍可同时通过 C-055 审计并违反 C-015。 | — | confirmed MEDIUM |
| `A-14` | duplication | 任务 → 实现（结构审计与判定纪律比对的逐成员计数；owner 变更时 tasks 侧判据静默失配） | MEDIUM | `tasks.md:279`（T034）、`:291`（T038）、`:339`（T057）、`:297`（T041） | tasks.md 在声明「成员集归 FR-021 / FR-015 所有，本行按指针引用，MUST NOT 另立成员集」的同一句里硬编码 owner 的成员**计数**：FR-021 的 8 项出现 3 次，FR-015 的 7 项出现 2 次。计数是 owner 拥有的事实，owner 变更时这些字面量会静默漂移，且与同句「按指针引用」自相矛盾。 | — | confirmed MEDIUM |
| `F-50` | inconsistency | 计划 → 任务（按追溯表读 FR→契约映射会把 FR-021 在探测零副作用面的归属漏掉） | MEDIUM | `contracts/capability-probe.contract.md:15`（C-022 条款体）↔ `:47`（C-022 可追溯性行） | C-022 条款体结尾标注 `(FR-008, FR-011, FR-021)`，但可追溯性表该行的 FR 列只写 `FR-008, FR-011`，漏 FR-021（即「MUST NOT 启动任何进程 / 绑定或占用端口 / 打开监听套接字 / 作为服务端接受连接」的零新增机制归属）。这是 82 条中唯一一处条款体与追溯表 FR 列不一致。 | — | confirmed MEDIUM（其余 5 份契约的 FR 并集相等） |
| `B-23` | ambiguity | 计划 → 任务 / 实现（T006/T011 的计数断言可能在实现阶段因 `.specify/features/**` 的内容而红） | MEDIUM | `contracts/channel-owner.contract.md:11`（C-001 扫描范围）、`:96`（守卫义务）↔ `tasks.md:77`（PDC 第 30/31 行）、`:323`（T049） | C-001 的扫描范围既写「框架源树与其运行时镜像子树」，又显式排除 `.specify/specs/**`——该句也可读作「`.specify/` 全域在范围内，除 specs 外」；而 `.specify/features/122-super-sub-channel.md` 与 `.specify/features.md` 既非任何框架源树的镜像子树、也未被显式排除。T049 要求把 plan+tasks 事实同步进这两份文件；若写出 `protocol` / `stdio` 成员集，C-001 的「定义性正文计数恰为 1」即在 `.specify/features/` 上失败，而 T011 的断言按 C-001 的声明执行。 | — | confirmed MEDIUM（`cross-domain`：`.specify/features*` 内容未读） |
| `F-51` | inconsistency | 计划 → 任务 / 实现（T012 无法为 C-016 写出有对象的独立断言组） | MEDIUM | `contracts/channel-owner.contract.md:59`（C-016）↔ `:88`（可追溯性行）、`tasks.md:173`（T012） | C-016 已改为「其派发前宿主面按 `capability-probe.contract.md` C-031 抵达」，但其唯一计划测试仍是 C-031 的 `test_channel_probe.py::test_probe_host_surface`。C-016 自身的四项义务（探测输入/判定/失败读法的 owner 是本条；可执行形态是 `channel-probe.py`；MUST NOT 新建 registry；MUST NOT 新建第二能力面）由此无专属断言；T012 只写「探测宿主面三项指针（C-016）」，未点名这四项中的任何一项。 | — | confirmed MEDIUM |
| `F-52` | inconsistency | 计划 → 任务 / 实现（测试函数名与条款体的可验证范围不一致；绿点收口行按名核对时易误判） | MEDIUM | `contracts/carrier-and-settlement.contract.md:42`（C-052 计划测试）、`contracts/channel-selection.contract.md:45`（C-041 计划测试） | 两个计划测试函数的名称断言了本线明文禁止验证的跨通道性质：`test_settlement_readings_identical_on_both_channels` 与 `test_completion_path_identical_on_both_channels`；C-052 条款体与 C-041 守卫义务都写「本线协议通道不实现，MUST NOT 以夹具替身冒充真实协议通道来满足跨通道比对」。T027/T031/T033/T055 已把判据改为 stdio 单侧，但函数名仍是唯一承载「两条通道逐值一致」这一未验证性质的字面量。 | — | confirmed MEDIUM |
| `E-32` | coverage-gap | 任务 → 实现（完成门对红先行证据的完备性无判据；DoD-4 的红先行义务可被部分满足而门不转红） | MEDIUM | `tasks.md:34`（GATE-5）↔ `:11`（Tests）、`:367`（Within Each User Story）、`:329`（T052） | GATE-5(A) 的 awk 只要求「至少一个 red-run 块且每块五字段齐备」，**不校验块数**；(B)–(E) 只做字段形态与路径存在性检查。而 7 个红先行测试文件应各有一块（T037 写 3 块）；缺 1–6 个块时 GATE-5 仍绿，且 T052 的祖先集不含 T013/T020/T028，缺块不会被任何门捕获。 | — | confirmed MEDIUM |
| `E-33` | coverage-gap | 任务 → 实现（DoD-3 的「各被恰一条认领一次且检查通过」在共享函数上退化为「同一函数绿」） | MEDIUM | `tasks.md:432`（§ Notes）↔ `:331`–`:339`（T053…T057） | § Notes 下了一条 MUST：「契约绿点收口行 MUST 分别核对两条条款的断言组，MUST NOT 以「同一函数绿」代替两条条款各自的证据」。该 MUST 在 T053…T057 六行中无任何对应文本——六行只写「运行 <测试文件> 中承载 C-0NN…C-0NN 的断言全绿，并逐条核对守卫义务」，无一处提到共享函数的两条条款需分别核对；§ Notes 是绑定性散文但无 owning row，义务因此无执行载体。 | — | confirmed MEDIUM |
| `F-53` | inconsistency | 任务 → 实现（`validate-tasks.py` 等对 ID 连续性的假设属 `cross-domain`） | LOW | `tasks.md:119`（T059）、`:193`（T060）、`:229`（T061）、`:231`（T062）、`:265`（T063）、`:495`（§5 任务修复裁定记录） | 任务 ID 出现一处跳号（T004 删除、其余不重编号）与五处文件序倒置（T059 是文件首行却取最大序号；T060–T063 插在各阶段中部）；§ Format / DoD / § Notes 均未声明允许跳号或文件序不一致。第 1 轮机械核对的通过项「T001…T058 唯一、无跳号」说明跳号此前不是被接受的形态。 | — | confirmed LOW |
| `F-54` | inconsistency | 计划 → 任务（按编号区间推定契约归属的工具或读者） | LOW | `contracts/channel-owner.contract.md:67`（C-080）、`:92`；`contracts/channel-selection.contract.md:31`（C-081）、`:33`（C-082）、`:49`、`:50` | 条款编号与文件序不再全局单调：channel-owner（第 1 份契约）含 C-001…C-019 + C-080，channel-selection（第 3 份）含 C-035…C-044 + C-081/C-082。ID 仍唯一、无缺号且各契约内单调（`green-cross-phase` 判据未破坏），但「按编号排序即文件序」这一第 1 轮机械核对所依赖的性质已失效。 | — | confirmed LOW |
| `F-55` | inconsistency | 任务 → 实现（按裸路径执行会把证据落到仓库根；GATE-2 的比较对象路径与 T002 的产出路径若不同基准则门不可判） | LOW | `tasks.md:159`（T011）、`:31`（GATE-2）、`:123`（T002）、`:155`（T010）、`:187`（T017）、`:223`（T025）、`:253`–`:259`（T029–T032）、`:291`–`:305`（T038–T045）、`:321`（T048）、`:325`（T050）↔ `:110`（Path Conventions） | `verification.md` 已统一为规范路径，但同一批修复漏掉两族：① T011 行尾仍写裸 `verification.md`；② `notes/…` 一族在 GATE-2 与 13 个任务行仍是裸相对路径，而 § Path Conventions 声明规范位置为 `.specify/specs/122-super-sub-channel/`。同文件 T003 与 T059 已用完整路径，`notes/` 与 `verification.md` 却混用。 | — | confirmed LOW |

> `Recommendation` 与 `Evidence` 列说明同 §1 表末注。

## 4. analyze-r2-wp04 — 读域：`research.md`；框架 owner 页只读交叉核对

- attempt `r2-wp04-a2-w1` → `r2-wp04-a2-w2`（原地修订）；verdict `pass`（a2-w2 修订经 6 delta + 5 spot 核验）；本节新增 findings 10 条（主表 9 / 溢出 1）
- 节内排序：原 finding id 字典序

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation | Evidence（verdict 核验指针） |
|---|---|---|---|---|---|---|---|
| `F-56` | 内部不一致 | research → plan → contracts → tasks（下游据「不复述」为真而不再复核该组枚举） | **HIGH** | `research.md:15`、`:164`（对 `:171`、`:182`；对照 `shared/definitions/superagent-definitions.md:48`） | 本轮修复新增的自述「不复制这些表，也不复述其成员名或成员计数」被同文件 Q2.a / Q2.b 的「上行回传要素」行违反——该组 5 个成员中仍有 4 个以中文散文复述（结果/交付路径、证据指针、显式异常行、并发读数三元组）。 | — | a2-w1 波 confirmed；a2-w2 verdict delta-3 核验该行逐字保留；owner 页 `:48` 五要素对照成立 |
| `F-57` | 内部不一致 | research → plan → contracts → tasks → 派发前置链（实现后每个无协议面的 CLI 派发都会被前置检查拦停） | **HIGH** | `research.md:311`（对 `skills/internal/run-agent/references/dispatch-preflight.md:3`、`:7`） | 把能力探测定为 preflight 的「附加段」并声明失败处置链零改动，但该文件的通则是「检查先于派发：任一项不通过，MUST NOT 进入派发」，与本线「探测读数非 ok → 回退 stdio 并照常派发」的设计直接冲突；本机 `qodercli` 读数恰为 `unsupported`，按通则将停线。 | — | findings a2-w2 逐字保留；`dispatch-preflight.md` 本轮实读：`:3` 含该通则、`:7` 含「不确定时停在前置阶段」；`research.md:311` 附加段句未变 |
| `C-23` | 欠指定 | research → plan → contracts → tasks → attempt / 派发载荷实现 | **HIGH** | `research.md:305`（对 `:237-244`、`:254`、`:306`） | Q6 新增的 § The super↔sub Protocol 裁定枚举六个字段名，其中 `channel_preference` 与 `capability_probe_ref` 在本文件与读域内无任何定义（仅出现在 `:305`：无值域、无落点、无 owner 指针，未进入探测读数表与 § Q3.d 三组边界）；且裁定称六者「全部落在既有 attempt / sidecar 记录的附加字段上」，与本文件把 `capability_reading` / `capability_reason` 定为探测记录读数的写法矛盾。 | — | a2-w2 verdict spot-3：grep `channel_preference\|capability_probe_ref` 于 research.md 仍仅 `:305` 一处命中 |
| `F-58` | 内部不一致 | research → plan → tasks → owner 页修订面 | **HIGH** | `research.md:308`（对 `:305-309`、`shared/definitions/superagent-definitions.md` 全部节标题） | Q6 一方面把 owner 页每一节判为「否，零改动」，另一方面在同一表内要求「实现阶段在 owner 页通道节 MUST 写一句显式边界声明」；owner 页不存在该节（十个节标题：The Relative Role / Role Edges / Role Depth / The super↔sub Protocol / Termination / Role-Transition Injection / State Synchronization & Recovery / Visualization & Tracking / Zero Second Mechanism / Terminology Boundaries），两条义务互斥。 | — | a2-w2 verdict spot-4：`shared/definitions/` 与 `skills/internal/run-agent/` grep「通道节」= 0；research.md 仅 `:252`/`:308` 两处自指 |
| `F-59` | 内部不一致 | research → contracts → 探测实现（ACP 命中时的读数可被读成两个理由码） | MEDIUM | `research.md:292`（对 `:185`、`:186`） | 「设计处置理由不是探测理由码」的消歧句自称只覆盖 § Q2.a，而 § Q2.b 中结构完全相同的两句（`:185`「引入即新载体，须走 owner 页修订」、`:186`「落在 FR-015」）未被豁免，ACP 侧仍可被读作第二理由码。 | — | findings a2-w2 逐字保留 |
| `E-34` | 覆盖缺口 | research → plan → contracts → 通道字段值域 | MEDIUM | `research.md:252`（对 `:308`、`contracts/channel-selection.contract.md`） | 「值域归本线通道节」指向一个读域内不存在、且被 Q6 判为「零改动」而不会创建的节；同名契约文件存在却零引用。`channel` / `channel_reason` 的值域因此在本文件内无 owner。 | — | findings a2-w2 逐字保留；spot-4 兼容（该节不存在） |
| `C-24` | 欠指定 | research → plan → contracts → 探测记录命名 → 结算引擎读取面 | MEDIUM | `research.md:306`（对 `shared/definitions/superagent-definitions.md:121`） | 「探测记录不干扰结算」的承重裁定完全依赖 `scripts/python/role-edge-check.py` 的 `LOG_RECORD_SUFFIXES` 白名单内容，而本文件既未记录该白名单的成员或出处行号，又在同一行引入新后缀 `.channel-probe.json`；后缀匹配下 `.json` 与该表既有成员 `.jsonl` 的关系不可从本文件判定。**升级条件**：若白名单不存在或 `.json` 属其成员，本条升为 HIGH（`cross-domain`：引擎未核）。 | — | findings a2-w2 逐字保留（`cross-domain`） |
| `F-60` | 内部不一致 | research → plan（调研完整性读法） | MEDIUM | `research.md:203`（对 `:229`、`:334-370`） | 新增的 `--remote` 处置段把「未对这三项发起任何会话」归因于「探测零副作用边界」，但 § 本机实测本身启动进程并建立会话（`qodercli --acp` 取得 `initialize` 响应），不受探测零副作用约束；「未测 `--remote`」是调研范围选择，不是探测边界的推论。 | — | findings a2-w2 逐字保留 |
| `F-61` | 内部不一致（证据形态，弱） | research → plan | LOW | `research.md:459`、`:473-475`、`:484`、`:485`、`:487` | § 冲突的三元组表自述「每条冲突的每一侧各一行」，但冲突 10 把两个 URL 压进一格、冲突 11 两侧合为一行（脚注称「两侧引文同出一页…其三元组相同」）；对照冲突 6 的三侧三行。 | — | confirmed LOW（`surface` 非 `none` 但按证据形态记弱） |
| `E-35` | 覆盖缺口（cross-domain） | research → plan → contracts → tasks | MEDIUM | `research.md:5`、`:10`、`:13-15`、`:203`、`:308`、`:311`、`:322`、`:639` | 本轮修复新增多处对读域外制品的**承重引用**（契约条款区间与逐条条款号、`requirements.md` 的 FR 计数 / FR-021 / Key Entities 条目），本包无法复算其存在性与内容；其中 `:308` 把「`requirements.md` § Key Entities 的 Channel 条目已登记三对象消歧」当作裁定证据。 | — | findings a2-w2 逐字保留（`cross-domain`） |

> `Recommendation` 与 `Evidence` 列说明同 §1 表末注。

## 5. 已驳回（refuted）记录

**finding 级驳回：0 条**（无 finding 从主表或溢出摘要删除）。

**非 finding 的 evidence / readings 检查被驳回（3 条，均来自 wp03 verdict）：**

| 检查 | 所在包 | verdict | 驳回证据指针与处置 |
|---|---|---|---|
| `r2-wp03-F006-evidence` | wp03 | `122-super-sub-channel-analyze-r2-wp03-a2w1.verdict.json`（result=refuted，severity_after=n/a） | evidence 称 `::` 形态行数 = 12/9/12/7/13/8；机械复算 = **12/12/7/9/13/8**（合计 61 一致，capability-probe 9→12、channel-selection 12→7、carrier-and-settlement 7→9）。仅分项数字缺陷；`B-22` 的歧义主张与 MEDIUM 不变。修正已并入 §3 `B-22` 行 |
| `r2-wp03-F007-evidence` | wp03 | 同上（result=refuted，severity_after=n/a） | evidence 与 §0 称「仅 `[P]` 无 `blockedBy` 的 10 行（含 T060）」；机械复算 = **9 行**（T003 T005 T006 T012 T019 T027 T034 T035 T036），且 **T060 不带 `[P]`**（`[US2] [blockedBy: T008,T013,T014,T017]`）。21 行并存主张与 MEDIUM 不变。修正已并入 §3 `F-49` 行 |
| `r2-wp03-§0-readings` | wp03 | 同上（result=refuted，severity_after=n/a） | §0 第 24 行「82 条款对应 80 个不同 (模块, 函数)」自相矛盾且读数错误：按「上一行模块」解析 `::` 后 distinct (模块, 函数) = **77**（82 − 5 个共享函数）；共享函数恰 5 个，与 §1 的 5 对一致。§0 其余读数复算一致。修正已并入 §7.4 与 §12 |

**其他证据修正（不属驳回，按 verdict 采用）：**

- `r2-wp01-F005` / `r2-wp01-F006`：`confirmed-with-evidence-note`（HIGH 不变）；`E-26` / `C-18` 行已采用 verdict 的更正（SC 承载去重 27；RS-003 实指 SC-009；`:157` 只引 FR-022；「标记为 modify」2 处）。
- wp01 的「包内机械读数（§1）」检查为 `confirmed-with-defect`（非 finding）：§1 记「SC 承载引用去重覆盖 26 条 FR」应为 **27**（35 − 8），本报告 Coverage / Metrics 采用 27。
- wp04：a2-w1 波对 `A-10` 证据子句的 `refuted-evidence` 已被 a2-w2 修订消费；`E-18` 的 preflight 指针由 `:3` 修正为 `:24`（「唯一权威落点」句的实际位置），判定与严重级不变。

## 6. 跨包重复判定（先声明先得）

- 判据（确定性）：两条 finding 构成「同一事实被两个包各自命中」，当且仅当它们指向**同一判定对象（同一 artifact 锚点）**且**同一缺陷类别**。
- 结果：**跨包抑制 0 条**。四个包的读域按文件级互斥切分（wp01 = requirements + checklists + features；wp02 = plan/data-model/quickstart/feature-ref；wp03 = contracts + tasks；wp04 = research + 框架 owner 页），跨包同锚点重复在结构上不可能出现；实际候选对全部落在不同判定对象上。

| 候选对 | 共享的表面 | 判定对象差异 | 结论 |
|---|---|---|---|
| `E-24`（r2-wp01-F002）↔ `F-41`（r2-wp02-F005） | SC-002 的承载/证据面 | wp01 判定对象 = requirements `:311` 的 `承载：` 判据不可验证 FR-034/35；wp02 判定对象 = plan `:104`/`:115` 与 feature-ref `:109` 对「有无 SC 承载」的相反断言。锚点集合不相交，且断言方向相反 | 不抑制 |
| `F-34`（r2-wp01-F001）↔ `C-23`（r2-wp04-F003） | `channel_preference` 字段 | wp01 判定对象 = requirements 内两条 MUST 互斥（`:170` vs `:186`）；wp04 判定对象 = research `:305` 枚举了该字段却无定义。前者在字段有定义后仍成立，后者在 MUST 互斥消除后仍成立 | 不抑制 |
| `F-45`（r2-wp03-F001）↔ `F-39`（r2-wp02-F002） | 「stdio + supported」格 | wp03 判定对象 = C-080 条款体缺读数降级（`channel-owner:67`）；wp02 判定对象 = data-model `:107` 不变量句与 quickstart 六格矩阵字面冲突。不同锚点、不同缺陷类型（条款遗漏 vs 表述冲突） | 不抑制（同一弱面，见 §11 簇 1） |
| `A-13`（r2-wp03-F008）↔ `F-56`（r2-wp04-F001） | owner 页封闭集的非 owner 副本 | wp03 判定对象 = 三份契约的零新增机制词表并存与治理缺口；wp04 判定对象 = research 复述上行五要素中的 4 项。不同 owner 集、不同锚点 | 不抑制 |
| `A-14`（r2-wp03-F009）↔ `C-22`（r2-wp02-F008） | FR-015=7 / FR-021=8 的计数 | wp03 判定对象 = tasks 在指针句内硬编码计数（Self-drift 风险）；wp02 判定对象 = feature-ref 对 requirements 侧口径的断言在读域内不可核（`cross-domain`）。缺陷类别不同（duplication vs underspecification） | 不抑制 |
| `G-03`（r2-wp01-F008）↔ `F-37`（r2-wp01-F012） | 31 FR / 58 任务 / 79 条款的过期读数 | 同一包内、不同制品（features 详情/索引 vs quality checklist）；且不在跨包判定范围内 | 不抑制（同包，分别保留） |

## 7. Coverage Summary

### 7.1 确定性覆盖核算（`account-clause-coverage.py`，只读，未传 `--freeze`）

本轮归并时以位置参数运行、未传 `--freeze`；引擎不写文件（单次运行，完整输出已消费）。

| 通道 | 读数 | 判定 |
|---|---|---|
| `status` | **`baseline-missing`**（exit code 2） | **phase-visible problem**（见 §7.2） |
| `claimed clauses`（本特性） | **82** | 与 wp03 独立复算一致（6 份契约 C-001…C-082） |
| `fr-uncovered` | FR universe **35** / claimed **35** / uncovered **0** | **pass** |
| 本特性未覆盖条款 | **0**（785 条 uncovered 全部属其它 spec 目录，本 spec 命中 0 条） | pass |
| `clause-uncovered`（全语料） | 785 / 3118 distinct names（3137 ids） | fail，但全部为其它特性的条款，非本线缺口 |
| `clause-unparsable`（全语料） | 111 个文件无 clause id；1 个声明正向 form（parse doubt，不得读作 zero-and-covered） | fail，全语料级 |
| `coverage-baseline-delta` | baseline holds 0 names；785 条 uncovered 属 beyond-baseline | fail（因 baseline 缺失） |
| errors / warnings | 786 / 1 | — |

### 7.2 `baseline-missing`（owner SKILL.md §3 要求的 phase-visible problem + remedy）

- 引擎原文：frozen baseline not found: `.specify/specs/122-super-sub-channel/coverage-baseline.txt` — an absent baseline is NOT an empty exemption list, so this run cannot judge the delta。
- owner `SKILL.md` §3 的 remedy：re-run `/speckit.tasks` to freeze `coverage-baseline.txt`（冻结基线是 `/speckit.tasks` 的职责 C-6；analyze 侧只消费，**不得**自行 `--freeze`）。
- 本线事实定位：`tasks.md:125` 的 **T003** 即是冻结该基线的任务行（`account-clause-coverage.py … --freeze > …/coverage-baseline.txt`），当前为 `- [ ]` 未执行；该状态是「implement 阶段任务尚未运行」，不是 analyze 输入缺陷。
- 归并者**未**执行 `--freeze`，仅如实报告。

### 7.3 需求侧可追溯性（wp01 域内读数 + verdict 复算纠正）

| 项 | 读数 | 来源 |
|---|---|---|
| FR 定义行 | **35**（`FR-001`…`FR-035` 连续、无缺号、无重复） | wp01 机械读数 |
| SC 定义行 | **13**（`SC-001`…`SC-013`；`final` 7 + `supporting` 6） | wp01 机械读数 |
| SC `承载：` 引用去重覆盖 FR | **27 / 35 = 77.1%** | wp01 verdict 复算（纠正 findings §1 的 26） |
| 无任何 SC 承载的 FR | **8**：`FR-010`、`FR-012`、`FR-018`、`FR-019`、`FR-022`、`FR-024`、`FR-025`、`FR-029` | wp01 机械读数 |
| 其中无任何验收出口（SC 或验收场景） | **5**：`FR-012`、`FR-022`、`FR-024`、`FR-025`、`FR-029` | `E-26`（r2-wp01-F005） |
| 验收场景 | **19**（US1 3 / US2 4 / US3 4 / US4 4 / US5 4；US4 AS2–AS4 标「本线不执行」条件义务） | wp01 机械读数 |
| Edge Cases | **13**（`:148`–`:160`） | wp01 机械读数 |
| Out of Scope / Assumptions / RS 行 / EP 行 / 调研问题 | 8 / 8 / 10 / 7 / 7 | wp01 机械读数 |
| `NEEDS CLARIFICATION` 活跃标记 | 0 | wp01 机械读数 |
| RS `Joint acceptance` 对 SC 的覆盖 | `SC-008` 仍不出现在任何 RS 行的 `Joint acceptance`（第 1 轮 `wp01-F019` 的 partially 残留；本轮无新 finding 承接） | 第 2 轮 wp01 §3 |

### 7.4 任务侧覆盖（wp03 域内读数，verdict 复算纠正后）

| 项 | 读数 | 来源 |
|---|---|---|
| 任务行（窄模式 `^- [ ] T[0-9]{3}`） | **62**（`T001`–`T003`、`T005`–`T063`；`T004` 已删、未重编号） | wp03 机械读数 |
| `blockedBy` 依赖图 | **111** 条边，0 不可解析 / 0 自环 / 0 环 / 0 前向引用（图本身无缺陷；跨故事覆盖缺口见 `F-46`） | wp03 机械读数 |
| 契约条款 → `[green:]` 认领 | **82 tag / 82 个不同 (契约, 条款)** / 0 dangling / 0 collision / 0 uncovered | wp03 机械读数 |
| 契约 `可追溯性` 表行数 | 20 + 15 + 12 + 10 + 16 + 9 = **82**，与条款定义一一对应 | wp03 机械读数 |
| 条款体 FR 头行 vs 条款体实引 | 6/6 份相等（21/8/12/7/11/4）；跨契约并集覆盖 `FR-001`…`FR-035` | wp03 机械读数 |
| 82 条款 → distinct (模块, 函数) | **77**；5 个函数各被两条条款共享 | wp03 verdict 复算（纠正 §0 的 80） |
| tests mode | ON（`tasks.md:9`） | wp03 机械读数 |
| 测试写作行 / 红先行块 | 7 个模块（T006/T012/T019/T027/T034/T035/T036）/ 7 个 red-run 块（T037 写 3 块） | wp03 机械读数；GATE-5 不校验块数 → `E-32` |
| Expected Artifact Set | **32** 行（13 `standard-spec-stage` + 9 `feature-delivery` + 8 `pinned-test` + 2 `lifecycle-target`）↔ Plan-Derived Coverage 32/32 | wp02 §4，verdict 复算 |
| `[P]` 与 `blockedBy` 并存 | 21 行并存；9 行仅 `[P]`（T060 不带 `[P]`） | wp03 + verdict 纠正 |

## 8. Feature Linkage Summary

| 项 | 索引（`.specify/features.md:133`） | 详情（`.specify/features/122-super-sub-channel.md`） | 需求（`requirements.md`） | 一致性 |
|---|---|---|---|---|
| Feature ID | `122` | `122`（`:3`） | `122` | 一致 |
| Name | Super↔Sub Communication Channel（协议优先 + stdio 回退） | 同（`:4`） | 同（§ Related Feature） | 一致 |
| Status | `Planned` | `Planned`（`:6`） | `Planned`（`:5` 等，六处 `Draft` 已历史化） | **一致**（第 1 轮 `G-01` 已解） |
| Last Updated | **两组并存**：`2026-12-09` + `2026-12-07`（`:3`–`:6`） | `2026-12-09`（`:8`） | — | **索引内部冲突** → `G-04` |
| Details link | `.specify/features/122-super-sub-channel.md` | — | — | 在位 |
| Spec Path | `.specify/specs/122-super-sub-channel/requirements.md` | — | — | 在位 |
| 阶段记录（Status Tracking） | — | 5 行（requirements / clarify / plan / tasks / requirements-analyze 修复） | — | 与已落盘阶段一致 |
| `## Latest Review` | — | `:18` 仍写「No review yet — this feature is at the clarify stage」 | — | **过期**（第 1 轮 `G-02` / wp01-F033 残留，未解） |
| 计数口径 | 122 行描述只列 8 项零新增机制中的 6 项 | `:22` 记 31 FR（同文件 `:69` 为 35）；`:86` 记 58 任务行 / 79 绿点（现 62 / 82） | 35 FR / 13 SC | **不一致** → `G-03` |

### 8.1 Feature Linkage %（分母未由 owner 声明，按可机械复算的比率分列）

| 比率 | 读数 | 说明 |
|---|---|---|
| 绑定存在性 | 3 / 3 | 索引行 + 详情文件 + 需求 § Related Feature 全部在位 |
| 状态断言一致性 | 1 / 1 | 索引、详情、需求三方均为 `Planned`（第 1 轮为 0 / 6） |
| 索引 ↔ 详情状态一致性 | 1 / 1 | 两处均 `Planned` |
| 阶段记录完整性 | 5 / 5 | 已落盘阶段 requirements / clarify / plan / tasks / requirements-analyze 修复 = Status Tracking 5 行 |
| 详情计数准确性 | 0 / 3 | 31 FR、58 任务行 / 79 绿点、6 项零新增机制，三处均滞后（`G-03`） |
| Latest Review 新鲜度 | 0 / 1 | 仍停在 clarify 阶段陈述（`wp01-F033` 残留） |
| 置信度 | high | ID / Name / Spec Path / Details link 全部互指且在位 |

> owner §6 Metrics 要求一个 `Feature Linkage %` 单值，但未声明分母；归并者不发明分母，故给出上列可机械复算的比率。

## 9. Constitution Alignment Issues

| 项 | 读数 | 说明 |
|---|---|---|
| 本轮新增「宪法冲突」类别 finding | **0** | 四个包均未出具该类别 |
| 第 1 轮宪法相关 CRITICAL 的现状 | `A-09`（wp04-F001，宪法 XIV One Source Of Truth 面的重复定义）→ **resolved** | research.md 四消息类令牌全文零命中，自述收紧（见 §14） |
| One Source Of Truth 相关但按 worker 类别记录的行 | `A-13` / `A-14`（duplication）、`F-35` / `F-56`（内部不一致）、`G-03`（特性链接） | 与第 1 轮同一处理口径：类别引用原则但不声明 MUST 违反的行，按 worker 声明类别记录，不升格为宪法冲突 |
| wp03 零发现声明 | 「读域内未出现与 AGENTS.md 所载原则冲突的条款或任务行」 | r2-wp03-F009 / F008 按 inconsistency / duplication 记，不记宪法冲突 |

- 四个包中没有任何 finding 的声明类别为「宪法冲突 / constitution alignment」；本轮无 CRITICAL。
- `wp02` 的 `r2-wp02-F008` 等对 `.specify/constitution.md` 的引用为读域外核对，不构成宪法对齐发现。

## 10. Unmapped Tasks

- 判据（确定性，与第 1 轮同口径，仅使用制品已声明的映射面）：任务行若在**行内**带 `[USn]` / `FR-NNN` / `SC-NNN` / `C-NNN` / `DoD-n` / `GATE-n` / `[green:]` 任一需求侧锚点，**或**在 `tasks.md` § Plan-Derived Coverage 表（`Owning task(s)` 列或 `Note` 列）被具名，则记为已映射。
- 结果：**62 行中 62 行已映射，Unmapped = 0**。

| 观察 | 明细 |
|---|---|
| 无行内锚点但有 PDC 具名 | `T047`（`docs/reference/agents/design.md` 更新，PDC 第 28 行）、`T049`（特性登记复核，PDC 第 37/38 行）、`T050`（quickstart 真实运行，PDC 第 10 行 Note）——按判据记为已映射 |
| 第 1 轮 Unmapped 的处置 | 第 1 轮的 5 行（`T001`–`T004`、`T048`）中：`T004` 已删除；`T001`/`T002`/`T003`/`T048` 现均在行内带需求侧锚点（`FR-015/016/026/028/031`、`GATE-9`、`GATE-2`、`GATE-6`、`DoD-3`、`DoD-6`、`DoD-8` 等），记为已映射 |
| 说明 | 该读数只说明「无需求侧锚点的任务行 = 0」，不评价锚点质量；`F-46`（跨故事依赖无边承载）是独立的任务序问题，不归入本槽位 |

## 11. Systemic Observations

> owner §6：把若干指向同一弱面的 MEDIUM 聚合为簇级观察，**不因此抬高任何单行的严重级**。

| 簇 | 成员（本轮新 ID） | 共同弱面 |
|---|---|---|
| 「stdio + supported」过渡读法跨层缺位 | `F-34` / `F-45` / `F-39` / `C-23` | 「读数支持但载体形态不可采纳 → 回退 stdio」这一过渡在需求（两条 MUST 互斥）、契约（C-080 条款体缺读数降级）、数据模型（不变量句与六格矩阵字面冲突）、research（字段枚举无定义）四层各有不同读法；同一概念在层间无单一 owner。 |
| 成功判据的证据出口族 | `E-24` / `E-25` / `E-26` / `E-29` / `E-31` / `F-41` | `final` 判据的可测性与承载在多层同时断裂：SC 承载挂到不可验证的 FR、封闭成员集只有一项被测、5 条 FR 无验收出口、判据基线缺项、C-080 测试无人写作、plan 与 feature-ref 对「有无 SC 承载」给出相反断言。 |
| owner 事实的副本与硬编码族 | `F-56` / `A-13` / `A-14` / `F-35` / `G-03` / `C-22` | 上行五要素、零新增机制成员集、成员计数（8/7）、FR-015 七项子集、两成员分类枚举在多份制品中各自留下第二份副本或硬编码；One Source Of Truth 的投影纪律在五处同时失灵。 |
| 注册表 / 清单读数滞后族 | `G-03` / `G-04` / `F-37` / `F-38` / `F-53` / `F-42` / `F-43` / `F-44` | 人工与机器维护的派生读数未随修复重建：详情文件计数、索引双表头、两份 checklist 的读数与锚点、plan 的低严重级计数/注记、tasks 的 ID 跳号与文件序倒置。 |
| 任务图调度语义族 | `F-46` / `F-49` / `E-32` / `E-33` | 跨故事依赖只以散文存在（无 `blockedBy` 边）、`[P]` 与 `blockedBy` 并存无优先级、红先行块数无门禁、§ Notes 的共享函数核对 MUST 无 owning row——任务图的「可调度性与完成判据」存在四处系统性缺口。 |
| research 指针与边界族 | `E-34` / `F-58` / `F-60` / `C-24` / `E-35` / `F-59` / `F-61` | 调研文档的值域指针指向不存在的节、零改动裁定与 MUST 新增句互斥、零副作用边界被误用、承重断言未证且升级条件明确、消歧作用域不对称、三元组表粒度自述与实例不符。 |

## 12. Metrics

| 指标 | 读数 |
|---|---|
| Total Reqs | **35 FR + 13 SC**（另有 19 验收场景 / 13 Edge Cases / 8 Assumptions / 10 RS 行 / 7 EP 行 / 7 调研问题） |
| Tasks | **62** 任务行（`T001`–`T003`、`T005`–`T063`） |
| 契约条款 | **82**（6 份契约，C-001…C-082） |
| Coverage % — FR（引擎 `fr-uncovered`） | **100%**（35 / 35 claimed，uncovered 0） |
| Coverage % — 本特性条款 | **100%**（82 / 82 被 `[green:]` 认领；本 spec 未覆盖 0） |
| Coverage % — Expected Artifact Set | **100%**（32 / 32 成员在 Plan-Derived Coverage 有 owning task） |
| Coverage % — 需求内 FR→SC 可追溯 | **77.1%**（27 / 35 被 SC `承载：` 引用）；有任一验收出口 **85.7%**（30 / 35）；完全无验收出口 **5 / 35** |
| Unmapped Tasks | **0 / 62** |
| Feature Linkage % | 见 §8.1（六个可机械复算比率；owner 未声明单值分母） |
| Ambiguity 条数 | **3**（`B-21`、`B-22`、`B-23`） |
| Duplication 条数 | **2**（`A-13`、`A-14`） |
| Inconsistency 条数 | **28**（`F-34`–`F-61`） |
| Coverage-gap 条数 | **12**（`E-24`–`E-35`） |
| Underspecification 条数 | **8**（`C-17`–`C-24`） |
| Feature-linkage 条数 | **2**（`G-03`、`G-04`） |
| Critical 条数 | **0** |
| 合并 finding 总数 | **55**（主表 46 + 溢出 9） |
| 已驳回（finding 级） | **0** |
| 跨包抑制条数 | **0** |
| 验证波覆盖率（C/H） | **15 / 15 = 100%**（0 CRITICAL + 15 HIGH 全部有 verdict check）；9 条 LOW 的 `propagation_surface` 为 `none`（5 条）或任务/计划侧弱形态（4 条），按 owner §5.5 的 MEDIUM/LOW 跳过规则不进入验证波；无 `none` 行越 MEDIUM 上限 |
| 降级/调整率（owner §5.5 metric） | 派发验证 15 条 HIGH → confirmed 15 / severity-adjusted 0 / reject 0；**调整率 0%**。另 3 条非 finding 的 evidence/readings 检查被 wp03 verdict 驳回（不改变任何 finding） |

## 13. 第 1 轮 MEDIUM/LOW 处置摘要（补充；不参与门判据）

| 包 | 第 1 轮 M/L 总数 | 已处置（resolved / fixed） | partially-resolved | unresolved | 备注 |
|---|---|---|---|---|---|
| wp01 | 18（M 16 / L 2） | 5 | 2（wp01-F018、wp01-F019） | 11（wp01-F022–F027、F032–F036；含 LOW F035/F036） | 残留中 `wp01-F033`（详情 `:18` 仍写 clarify 阶段）与 `wp01-F019`（SC-008 无 RS 行）在本报告 §8 / §7.3 可见 |
| wp02 | 27（M 20 / L 7） | 25 | 2（wp02-F013 → `E-29`；wp02-F025 → `F-41`） | 0 | 术语用 fixed / partially |
| wp03 | 16 | 12 | 2（wp03-F006 → `E-33`；wp03-F019 → `F-55`） | 2（wp03-F013 → tasks 侧冲突由 `F-47` 承接，契约侧重述仍未解；wp03-F014 无新 finding 承接） | — |
| wp04 | 12 | 9 | 2（wp04-F011 → `F-59`；wp04-F017（契约对 research 的零引用）残留，无新 finding 承接） | 1（wp04-F019：`dispatch.sh:173` 的 `"carrier": "c2-subprocess"` 无主字面量） | — |

> 该表只作处置对账；第 2 轮为完整轮（full severity set 复检），MEDIUM/LOW 按 owner §5.5 跳过验证波，不构成本轮门读数。

## 14. Rerun delta（相对第 1 轮合并报告）

### 14.1 Resolved Since Last Run（25 条，均为第 1 轮 C/H）

| 合并 ID | 原 ID | 关闭证据（短指针） |
|---|---|---|
| `F-01` | wp01-F001 | `requirements.md:186`（FR-013 收窄 + 管辖规则）、`:214`（FR-032）、`:151`（具名 Edge Case）、`:107`（US3 AS1） |
| `E-01` | wp01-F002 | SC-005 `:314` 单 stdio 结算 + 禁夹具替身；`:110`/`:120`/`:124`/`:272` 同步 |
| `F-02` | wp01-F003 | `:346` 只由确定性探测判定 + superseded-by A-03；与 `:243`/`:181` 同向 |
| `F-03` | wp01-F004 | `:344` A-01 裁决 + superseded-by；RS-007 `:274` Pin 格改写 |
| `F-04` | wp01-F005 | `:188` 为 7 项成员集唯一 owner；`:315`/`:133`/`:137`/`:141`/`:207`/`:151`/`:158` 全部指针化 |
| `B-01` | wp01-F006 | `:188` 冻结管辖规则写明「本特性内 MUST NOT 存在『有据修订』路径」；FR-028 `:207` 改为指针句 |
| `B-02` | wp01-F007 | FR-021 `:197` 为 8 项成员集唯一 owner；Overview / Out of Scope / A-04 / 调研问题 5 / EP-005 / SC-007 全部指针化 |
| `B-03` | wp01-F009 | SC-003 `:312` 与 RS-008 `:275` 改 delta 读法 + 明文「MUST NOT 要求该读数本身为空」 |
| `E-03` | wp01-F012 | FR-007 入 RS-005 `:272`、FR-019 入 RS-010 `:277`；FR-030 与新增 FR 由 `:279` 段承载 |
| `B-04` | wp01-F013 | FR-004 `:171` 指名 schema 校验者与裁决；EP-007 `:293` 同步 |
| `B-05` | wp01-F014 | FR-009 `:179` 拥有缺失类判别规则；US2 AS3 `:92`、Edge Case `:148` 同步 |
| `G-01` | wp01-F016 | requirements `:5` 为 `Planned`、六处历史化；索引 `:133` 与详情 `:6` 一致 |
| `B-06` | wp01-F021 | FR-008 `:178` 为 5 项成员集唯一 owner；`:82`/`:90`/`:181`/`:244`/`:159` 全部指针化 |
| `C-09` | wp02-F002 | `data-model.md:93` `probed_at` 产出方 = 调用方；`:95` 比较对象具名；`quickstart.md:63`、`feature-ref.md:110` 同向 |
| `F-10` | wp02-F003 | `plan.md:27` 上界为资源保护非判定输入；`data-model.md:96` `surface-timeout` 分支与 SC-003 关系；`plan.md:330` EP-008 证据范围 |
| `F-11` | wp02-F004 | `plan.md:294` 改为「全部五个」并逐个具名；五文件均为 feature-delivery + modify 成员 |
| `F-22` | wp03-F001 | `capability-probe.contract.md:19` 四阶 + 三子分支 = 六结果唯一 owner；`tasks.md:173`/`:181` 指针化 |
| `F-23` | wp03-F002 | GATE-7 `tasks.md:36` 拆文件级 / 成员级两比较单位；DoD-8 `:24` 同步 |
| `B-16` | wp03-F003 | `channel-owner.contract.md:11` 扫描范围 + 投影声明；`tasks.md:143`/`:159` 同范围 |
| `F-24` | wp03-F004 | `capability-probe.contract.md:19` ④b 改指 C-009 表二；契约头 `:7`、`tasks.md:181` 同步 |
| `A-09` | wp04-F001 | 四消息类令牌在 research 全文零命中；`:170`/`:171`/`:182` 改为异常行映射；自述 `:15`/`:164` 收紧 |
| `F-30` | wp04-F003 | `research.md:229` 新增「不写盘主语是探测动作」调和句；`:295` 同步 |
| `E-18` | wp04-F004 | Q6 表新增 preflight 行 `:311`（附加段 + 记录面统一声明）；verdict 指针修正为 preflight `:24` |
| `B-18` | wp04-F005 | `research.md:252` 第 1 组边界声明（`channel`/`channel_reason` vs `return_channel`） |
| `B-19` | wp04-F006 | `research.md:253` 第 2 组边界（`carrier_shape` vs `carrier` 正交）；`dispatch.sh:173` 一致 |

> 补充：`F-09` / wp02-F001（第 1 轮已降为 MEDIUM）在 wp02 §1 判定 resolved（`data-model.md:32` 封闭八值 ↔ `:39-45` 8 个互异理由值复算一致）；不计入上述 C/H 基线。

### 14.2 New Since Last Run

**55 条**（`A-13`–`A-14` / `B-21`–`B-23` / `C-17`–`C-24` / `E-24`–`E-35` / `F-34`–`F-61` / `G-03`–`G-04`），逐条见 §1–§4 主表与 §17 溢出摘要。其中多条由修复引入或由修复暴露（如 `E-24`、`E-26`、`E-31`、`F-45`、`F-49`、`G-03`），按 owner §6 与旧行分开列出，不与 resolved 行混列。

### 14.3 Carried over

**0 条**（第 2 轮为完整复检，无未修旧行的原样搬入；第 1 轮 M/L 的开放项单独记于 §13，不进入本轮主表）。

## 15. 归并方法与读法披露

1. **verdict 优先**：逐条读四份 verdict 的 `checks[]`。无 finding 级 `refuted`，无 `severity-adjusted`；`confirmed-with-*` 采用 verdict 的 `severity_after` 与指针/证据修正（§5、§0.5）。
2. **分节次序**：按声明序 wp01 → wp02 → wp03 → wp04（§1–§4），节标题写明该包读域。
3. **节内排序**：按原 finding id（`r2-wp0N-F<NNN>`）字典序。
4. **跨包重复**：先声明先得；本轮 0 条抑制，6 组候选对的判定对象差异见 §6。
5. **重编号**：采用 owner §6 的类别首字母形态并延续第 1 轮类内序号最大值；ID 对照表（§16）覆盖全部 55 条。
6. **50 行上限**：主表 46 行 + 溢出摘要 9 行，不丢行（§0.6、§17）。
7. **槽位来源**：Coverage 的四项来源为（a）`account-clause-coverage.py` 只读运行（未传 `--freeze`）；（b）wp01 第 2 轮机械读数与 verdict 复算；（c）wp03 第 2 轮机械读数与 verdict 复算；（d）wp02 §4 的制品集读数。Feature Linkage 的四项来源为 `.specify/features.md`（表头与 122 行）、`.specify/features/122-super-sub-channel.md`（全文）、`requirements.md:5` 与 wp01 findings。Unmapped 由归并者按第 1 轮同口径的机械判据在 `tasks.md` 上复算（行内锚点或 PDC 具名）。
8. **单次运行证据**：覆盖核算只运行一次并消费其完整输出（未重跑至绿）；`--freeze` 明禁未用。
9. **只读**：未修改任何制品、未提交、未推送；唯一写面为本文件。

## 16. ID 对照表（全部 55 条）

| 新 ID | 原 ID | 严重级 | 类别 | 所在包 | 位置 |
|---|---|---|---|---|---|
| `F-34` | `r2-wp01-F001` | HIGH | 内部不一致 | wp01 | 主表 |
| `E-24` | `r2-wp01-F002` | HIGH | 覆盖缺口 | wp01 | 主表 |
| `E-25` | `r2-wp01-F003` | HIGH | 覆盖缺口 | wp01 | 主表 |
| `C-17` | `r2-wp01-F004` | HIGH | 欠指定 | wp01 | 主表 |
| `E-26` | `r2-wp01-F005` | HIGH | 覆盖缺口 | wp01 | 主表 |
| `C-18` | `r2-wp01-F006` | HIGH | 欠指定 | wp01 | 主表 |
| `F-35` | `r2-wp01-F007` | MEDIUM | 内部不一致 | wp01 | 主表 |
| `G-03` | `r2-wp01-F008` | MEDIUM | 特性链接问题 | wp01 | 主表 |
| `C-19` | `r2-wp01-F009` | MEDIUM | 欠指定 | wp01 | 主表 |
| `F-36` | `r2-wp01-F010` | MEDIUM | 内部不一致 | wp01 | 主表 |
| `G-04` | `r2-wp01-F011` | MEDIUM | 特性链接问题 | wp01 | 主表 |
| `F-37` | `r2-wp01-F012` | MEDIUM | 内部不一致 | wp01 | 主表 |
| `E-27` | `r2-wp01-F013` | MEDIUM | 覆盖缺口 | wp01 | 主表 |
| `F-38` | `r2-wp01-F014` | LOW | 内部不一致 | wp01 | 溢出摘要 |
| `E-28` | `r2-wp02-F001` | HIGH | 覆盖缺口（兼内部不一致） | wp02 | 主表 |
| `F-39` | `r2-wp02-F002` | MEDIUM | 内部不一致 | wp02 | 主表 |
| `F-40` | `r2-wp02-F003` | MEDIUM | 内部不一致 | wp02 | 主表 |
| `C-20` | `r2-wp02-F004` | MEDIUM | 欠指定 | wp02 | 主表 |
| `F-41` | `r2-wp02-F005` | MEDIUM | 内部不一致 | wp02 | 主表 |
| `E-29` | `r2-wp02-F006` | MEDIUM | 覆盖缺口 | wp02 | 主表 |
| `C-21` | `r2-wp02-F007` | MEDIUM | 欠指定 | wp02 | 主表 |
| `C-22` | `r2-wp02-F008` | MEDIUM | 欠指定 | wp02 | 主表 |
| `E-30` | `r2-wp02-F009` | MEDIUM | 覆盖缺口 | wp02 | 主表 |
| `F-42` | `r2-wp02-F010` | LOW | 内部不一致 | wp02 | 溢出摘要 |
| `F-43` | `r2-wp02-F011` | LOW | 内部不一致 | wp02 | 溢出摘要 |
| `F-44` | `r2-wp02-F012` | LOW | 内部不一致 | wp02 | 溢出摘要 |
| `B-21` | `r2-wp02-F013` | LOW | 歧义 | wp02 | 溢出摘要 |
| `F-45` | `r2-wp03-F001` | HIGH | inconsistency | wp03 | 主表 |
| `E-31` | `r2-wp03-F002` | HIGH | coverage-gap | wp03 | 主表 |
| `F-46` | `r2-wp03-F003` | HIGH | inconsistency | wp03 | 主表 |
| `F-47` | `r2-wp03-F004` | HIGH | inconsistency | wp03 | 主表 |
| `F-48` | `r2-wp03-F005` | MEDIUM | inconsistency | wp03 | 主表 |
| `B-22` | `r2-wp03-F006` | MEDIUM | ambiguity | wp03 | 主表 |
| `F-49` | `r2-wp03-F007` | MEDIUM | inconsistency | wp03 | 主表 |
| `A-13` | `r2-wp03-F008` | MEDIUM | duplication | wp03 | 主表 |
| `A-14` | `r2-wp03-F009` | MEDIUM | duplication | wp03 | 主表 |
| `F-50` | `r2-wp03-F010` | MEDIUM | inconsistency | wp03 | 主表 |
| `B-23` | `r2-wp03-F011` | MEDIUM | ambiguity | wp03 | 主表 |
| `F-51` | `r2-wp03-F012` | MEDIUM | inconsistency | wp03 | 主表 |
| `F-52` | `r2-wp03-F013` | MEDIUM | inconsistency | wp03 | 主表 |
| `E-32` | `r2-wp03-F014` | MEDIUM | coverage-gap | wp03 | 主表 |
| `E-33` | `r2-wp03-F015` | MEDIUM | coverage-gap | wp03 | 主表 |
| `F-53` | `r2-wp03-F016` | LOW | inconsistency | wp03 | 溢出摘要 |
| `F-54` | `r2-wp03-F017` | LOW | inconsistency | wp03 | 溢出摘要 |
| `F-55` | `r2-wp03-F018` | LOW | inconsistency | wp03 | 溢出摘要 |
| `F-56` | `r2-wp04-F001` | HIGH | 内部不一致 | wp04 | 主表 |
| `F-57` | `r2-wp04-F002` | HIGH | 内部不一致 | wp04 | 主表 |
| `C-23` | `r2-wp04-F003` | HIGH | 欠指定 | wp04 | 主表 |
| `F-58` | `r2-wp04-F004` | HIGH | 内部不一致 | wp04 | 主表 |
| `F-59` | `r2-wp04-F005` | MEDIUM | 内部不一致 | wp04 | 主表 |
| `E-34` | `r2-wp04-F006` | MEDIUM | 覆盖缺口 | wp04 | 主表 |
| `C-24` | `r2-wp04-F007` | MEDIUM | 欠指定 | wp04 | 主表 |
| `F-60` | `r2-wp04-F008` | MEDIUM | 内部不一致 | wp04 | 主表 |
| `F-61` | `r2-wp04-F009` | LOW | 内部不一致（证据形态，弱） | wp04 | 溢出摘要 |
| `E-35` | `r2-wp04-F010` | MEDIUM | 覆盖缺口（cross-domain） | wp04 | 主表 |

> 表内编号按 worker 声明类别的主名词映射：wp02 的 `F-42`–`F-44` 为三条内部不一致 LOW，`B-21` 为其唯一歧义 LOW（`r2-wp02-F013`）。

## 17. 溢出摘要（Overflow Summary，9 条 LOW）

> owner §5：主表上限 50 行，其余聚合进溢出摘要。下列每行保留新 ID、原 ID、严重级、类别与一行主张；全文（statement / evidence / propagation_surface / verdict 证据指针）见对应包的 findings 文件与 verdict 文件。

| 新 ID | 原 ID | 严重级 | 类别 | 主张（一行） |
|---|---|---|---|---|
| `F-38` | `r2-wp01-F014` | LOW | 内部不一致 | `checklists/requirements.md` 三项读数与需求实测不符（`scanned: 386` vs 385；「9 条边界」列 8 名实为 13；baseline referent 与 `BASELINE` 不同读法）。 |
| `F-42` | `r2-wp02-F010` | LOW | 内部不一致 | `plan.md:55` Constitution Check 行 XV 比表头多一个空单元格（5 格 vs 4 格），由 F-17 修复引入。 |
| `F-43` | `r2-wp02-F011` | LOW | 内部不一致 | Expected Artifact Set 的契约条款区间注记未随 C-080 / C-081 / C-082 更新（`plan.md:161`/`:163` 滞后于 `:388`/`:393`）。 |
| `F-44` | `r2-wp02-F012` | LOW | 内部不一致 | F11 的「`probe_version` 命中 1 处」读数不在该事实记录声明的 pattern / command 内，无法复现。 |
| `B-21` | `r2-wp02-F013` | LOW | 歧义 | `data-model.md:49` 以裸「表二」指代 owner 页 C-009 载体形态判定表，而同文件 `:88`/`:90` 分写表一/表二，本文件无「表二」。 |
| `F-53` | `r2-wp03-F016` | LOW | inconsistency | 任务 ID 一处跳号（T004 删除不重编号）与五处文件序倒置（T059–T063）；§ Format / DoD / Notes 未声明允许。 |
| `F-54` | `r2-wp03-F017` | LOW | inconsistency | 条款编号与文件序不再全局单调（C-080 在第 1 份契约、C-081/C-082 在第 3 份）；ID 唯一无缺、各契约内单调。 |
| `F-55` | `r2-wp03-F018` | LOW | inconsistency | `verification.md` 与 `notes/…` 两族路径在 T011 / GATE-2 / 13 个任务行仍为裸相对路径，与 § Path Conventions 的规范位置不一致。 |
| `F-61` | `r2-wp04-F009` | LOW | 内部不一致（证据形态，弱） | § 冲突三元组表自述「每条冲突每一侧各一行」，但冲突 10 把两个 URL 压进一格、冲突 11 两侧合为一行。 |