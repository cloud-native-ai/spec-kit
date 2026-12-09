# analyze-r4-wp01 findings — 122-super-sub-channel（第 4 轮增量复检：requirements 读域）

- line: `122-super-sub-channel` / run `r20261209T035636Z-122a` / stage `analyze` / stage_attempt **4** / wp `analyze-r4-wp01`
- 读域: `.specify/specs/122-super-sub-channel/requirements.md`（416 行，全文分块）；`checklists/`（两份全文）；`.specify/features.md`（表头 `:1`–`:8` 与 122 行 `:131`）；`.specify/features/122-super-sub-channel.md`（88 行，全文）
- 基线（只读）: 第 3 轮本包 findings `test-evidence/analyze/r3-wp01-findings.md`（111 行，全文）
- 口径 owner: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- 只读声明: 未修改任何制品文件、未提交、未推送、未派发子代理；唯一写面为本文件
- 增量口径: 第 3 轮归属本读域的 C/H = **2 条 HIGH**（第 3 轮合并读数 new HIGH 3 = wp01 2 + wp03 1，本包承接其中的 wp01 两项：`r3-wp01-F001` / `r3-wp01-F002`）

## 0. 头部统计

| 读数 | 数值 |
|---|---|
| 第 3 轮归属本读域的 CRITICAL/HIGH | **2 条 HIGH**（0 CRITICAL） |
| 其中 resolved | **2**（`r3-wp01-F001` / `r3-wp01-F002`） |
| partially-resolved | **0** |
| unresolved | **0** |
| invalidated-by-change | **0** |
| 本轮新增 findings | **CRITICAL 0 / HIGH 0 / MEDIUM 0 / LOW 2**（合计 2，均由第 3 轮修复引入） |

门读数注记（供归并者汇总，不代替归并裁定）：第 3 轮 C/H unresolved = 0；本轮新增 HIGH = 0；第 2 轮遗留 `E-24`（partially）的三个子义务已全部闭合（§2 末条）。

## 1. 机械读数（按当前文件复算）

- `requirements.md` **416 行**（`wc -l`）；FR **35** 条（`FR-001`…`FR-035` 连续无缺号；`:315` 的 `- **FR-015 成员 → owner 文件映射` 为度量行、非定义行）；SC **13** 条（`SC-001`…`SC-013` 连续）；`NEEDS CLARIFICATION` / `TKTK` / `???` 活跃标记 0。
- 验收场景 **24** 条（US1 3 / US2 5 / US3 4 / US4 4 / US5 8）；Edge Cases **13** 条（`:153`–`:165`）；Assumptions 8（A-01…A-08）；RS 行 10（RS-001…RS-010）；EP 行 7（EP-001…EP-007）；调研问题 7；SC `Path` 标记 final 7 / supporting 6。
- SC `承载：` 引用：13 条 SC 去重覆盖 **27** 条 FR；未被 SC 承载的恰为 **8** 条（`FR-010` / `FR-012` / `FR-018` / `FR-019` / `FR-022` / `FR-024` / `FR-025` / `FR-029`），按清单声明由验收场景承载（US2 AS3/AS5、US5 AS4–AS8）→ 27 + 8 = 35 / 35，与 `checklists/requirements.md:30` 一致；`承载：` 段无悬空 FR 引用。
- `checklists/requirements.md`：**17 / 17** `[x]`、0 未勾；`:7` 记校验器读数 `scanned: 417 lines, 48 definition rows, 0 shared strings`（48 = 35 FR + 13 SC；417 = `wc -l` 416 + 1，该 +1 偏移本轮已在行内显式说明；transcript `test-evidence/requirements-repair4-gates.txt` 在读域外，不独立复核）。
- `checklists/requirements-quality-20261209.md`：40 条全未勾，其中 16 条带 `Gap` 标签（CHK001–CHK008、CHK024、CHK026、CHK030、CHK031、CHK035–CHK037、CHK040）；`:6` 重章读数（407 行为 analyze 第 3 轮复检测得；416 行 / 35 FR / 13 SC / 24 场景 / 13 边界 / 8 Assumptions / 10 RS / 7 EP / 7 问题）逐项复算一致；`:7` 的 contracts 6 份 82 条款、tasks 62 任务行 82 绿点为跨域读数（wp03 域，未独立复核）；`:118` 已改为不引用旧计数的读法并载明条目锚点为旧版行号。
- `.specify/features.md`：表头已收敛为**单组** `Last Updated: 2026-12-09` + `Total Features: 117`，数据行实测 **117** 条，一致；`Last Updated` 值内嵌收敛依据长括号（其历史声明经 git 核实为真：`2026-12-07` + `111` 组在 122 行登记前的父提交 `1b1174e5` 已存在）；122 行 `:131` Status = `Planned`、描述为 owner 路径指针，其 `Last Updated` 格的最后一条记录为**第 2 轮**回环修复。
- 详情文件：Status = `Planned`（`:6`）；`Last Updated` = 第 3 轮回环修复（`:8`）；`:22` 35 FR、`:31` contracts 82 条款、`:69` 35 FR / 13 SC / 24 场景；Status Tracking（`:83`–`:88`）最后两行为第 1 / 第 2 轮 analyze 修复记录，**无第 3 轮行**；`:86` tasks 阶段行记 58 任务行 / 79 绿点（dated 阶段记录）。
- 三处状态一致：requirements `:5`、索引 `:131`、详情 `:6` 均为 `Planned`。

## 2. 第 3 轮本包 CRITICAL/HIGH 逐条判定（2 条）

### `r3-wp01-F001`（HIGH，内部不一致：SC-004 理由要求与 FR-003 第 1 步互斥）→ **resolved**
- 证据：SC-004 `:324` 已将「支持但载体形态不可采纳」维按 `channel_preference` 拆为两格并各自钉死唯一理由取值——`auto` 格按 FR-032 判（通道 = stdio 且理由字段点名载体形态理由）；`stdio-only` 格按 FR-003 第 1 步判（通道 = stdio 且理由字段取固定值 `declared-stdio-only`；载体形态读数只进入能力读数指针，不进入理由字段，亦不覆盖第 1 步结果）。该句与 FR-003 `:175` 第 1 步（`stdio-only` 压制任何能力读数、固定理由、后续步骤不得覆盖）、FR-013 `:191` 的适用前提（仅 `auto` 适用）、FR-032 `:219`（不可采纳 → stdio + 具名理由 + 读数指针）逐句相容；US3 Independent Test `:104` 已同步为「按 SC-004 的逐格理由规则核对取值」。同一格不再出现两个互斥理由值，原 finding 的两种读法（按维读冲突 / 按仅 `auto` 读缺作用域限定）均消除。

### `r3-wp01-F002`（HIGH，欠指定：SC-005「第二份定义性正文计数 = 0」不可复算）→ **resolved**
- 证据：§ Success Criteria 度量口径新增专条 `:319`，给出完整可复算结构——(a) repo scan 内且排除第一份定义 owner 页 `shared/definitions/superagent-definitions.md`；(b) 规范语气自行给出上行五要素或四类消息的成员枚举、或为该成员集分配判定语义；(c) 非让渡声明（单条成员名提及与纯路径指针不计入）；判别结构 (b)(c) 的判读方式、逐命中归类记录要求与允许例外集 (i)–(iv) 整体沿用 SC-001 规则；并写明扫描范围（本段 repo scan）、计数文件集（该范围内属于本段变更集定义的路径）、计数单位（文件）与判据（计数 = 0）。度量口径段头 `:308` 的 owner 列举已纳入 SC-005；SC-005 `:325` 以指针引用该规则且证据指针同步为「检索命令、其输出及逐命中归类记录」。原 finding 的三个缺口（判别规则、owner 清单、可复算口径）逐条闭合；此前的 cross-domain 风险（`contracts/` 是否构成第二份定义）由例外 (iv) 的显式适用句消除（`:319` 与 `:314` 的例外 (iv) 文件类清单当前逐字一致）。

### 承接说明：`E-24`（第 2 轮 partially）→ **cumulative resolved**
- 子项 ①（SC-002 ← FR-034/FR-035）第 3 轮已关闭；子项 ②、③ 拆分为 `r3-wp01-F001` / `r3-wp01-F002`，本轮均判 resolved。第 2 轮本包 C/H 至此无残留。

## 3. 本轮新增 findings（2 条，均为第 3 轮修复引入）

### `r4-wp01-F001` — 详情文件头部声明第 3 轮修复，Status Tracking 与索引行记录止于第 2 轮
- **id**: `r4-wp01-F001`
- **severity**: LOW
- **category**: 特征元数据不完整（G）
- **artifact**: `.specify/features/122-super-sub-channel.md:8` vs `:83`–`:88`；旁证 `.specify/features.md:131`
- **statement**: 第 3 轮修复把详情文件 `Last Updated` 改为「requirements：analyze 第 3 轮回环修复」（`:8`），但该文件 Status Tracking 的最后一行仍是「analyze 第 2 轮回环修复」（`:88`）——该表对第 1 / 第 2 轮修复各有具名行（`:87` / `:88`），第 3 轮缺失，break 了文件自身已建立的记录粒度；索引 122 行 `Last Updated` 格的最后一条同样止于第 2 轮。状态（`Planned`）、日期（2026-12-09）、ID / 名称均无冲突，故不是状态或日期漂移，而是同一变更在「文件头声明」与「变更记录表 / 索引记录」之间的粒度不一致。
- **evidence**: 详情 `:8`「**Last Updated**: 2026-12-09（requirements：analyze 第 3 轮回环修复）」；`:87`/`:88` 两行修复记录存在且 `:88` 为文件最后一行记录；`features.md:131` 的 `Last Updated` 格末条为「requirements analyze 第 2 轮回环修复 … stage_attempt 2」。该不一致由 `cf4147b0b` 只更新文件头、未追加记录行引入（此前文件头与记录表同止于第 2 轮，无分歧）。
- **propagation_surface**: none（注册表 / 详情文件为终端记录，无下游制品继承）→ 按封顶规则取 LOW

### `r4-wp01-F002` — SC-005 新判别规则重复枚举例外 (iv) 的文件类清单
- **id**: `r4-wp01-F002`
- **severity**: LOW
- **category**: 重复 / 单一真源（A）
- **artifact**: `.specify/specs/122-super-sub-channel/requirements.md:319` vs `:314`
- **statement**: 新增的 SC-005 判别规则在「与 SC-001 规则的关系」句中再次抄列例外 (iv) 的六个文件类（「requirements / plan / research / data-model / contracts / tasks」），而该清单的 owner 是 `:314` 的例外 (iv)。两处当前逐字一致，但若例外 (iv) 增删文件类，需同改两处，构成 drifting copy；该句前半句已写明「允许例外集 (i)–(iv) 整体沿用该规则」，后半句的再抄列属可删除的冗余。
- **evidence**: `:319`「例外 (iv) 使 `.specify/specs/122-super-sub-channel/` 下的 requirements / plan / research / data-model / contracts / tasks 均不计入」；`:314` 例外 (iv)「本特性自身的规格与设计制品——`.specify/specs/122-super-sub-channel/` 下的 requirements / plan / research / data-model / contracts / tasks，它们是 owner 页所实现的需求与设计来源」。该句由 `cf4147b0b` 新增。
- **propagation_surface**: SC-005 判据 → 验证门（若两处漂移，验证记录的命中归类可能按旧清单执行）

## 4. H — checklist accountability（H 通道账目）

- `checklists/requirements.md`：17 条全部 `[x]`，unchecked = 0 → 无待处置项。
- `checklists/requirements-quality-20261209.md`：40 条未勾选，其中 16 条带 `Gap` 标签（CHK001–CHK008、CHK024、CHK026、CHK030、CHK031、CHK035–CHK037、CHK040）。
  - 处置（机器可读标记）：`CHK001–CHK040 disposition: raised-as-finding F-37`（原 `r2-wp01-F012`，carried MEDIUM；对象即「清单全面过期」——本轮修复只重章头部读数并在 `:118` 载明锚点为旧版行号，条目正文未重裁）。
  - 计数：`unchecked + unraised + undispositioned = 0`（伞形处置，无例外项；伞形 finding 本身仍未关闭，见 §5）。

## 5. 第 2 轮 MEDIUM/LOW 残余与第 1 轮 LOW 现状（非本轮门输入，按 r3 §5 复核）

| 合并 ID / 原 ID | 级 | 本轮复核（证据指针） |
|---|---|---|
| `G-03` / r2-wp01-F008 | MEDIUM | **resolved**：详情 `:31` 已更新为 82 条款；`:86` 的 58/79 是 dated 阶段记录（单一真源纪律允许的带日期重复）；`:22` / `:5` 此前已修 |
| `G-04` / r2-wp01-F011 | MEDIUM | **resolved**：`features.md` 表头收敛为单组 2026-12-09 / 117，数据行 117 条实测一致 |
| `F-37` / r2-wp01-F012 | MEDIUM | **partially**：`:6` / `:7` / `:118` 已重章；40 条条目正文仍为旧版读数与旧行号锚点（`:118` 已声明须重定位）；Notes `:113` 仍称 requirements 清单「21 项全部 `[x]`」（现为 17 项），`:114` 仍称其记 `scanned: 281 lines`（现为 417）——均属伞形 finding 的未闭合面 |
| `F-35` / r2-wp01-F007 | MEDIUM | unresolved：RS-006 `:278` 的 `Joint acceptance` 仍只列 FR-015 七成员中的 4 项（①③④⑦），缺 ② 退出记录、⑤ 卡死处置、⑥ 结算值域 |
| `F-36` / r2-wp01-F010 | MEDIUM | unresolved：FR-004 `:176` 的 schema 校验者（`role-edge-check.py` attempt 读取路径与其契约测试）与详情 `:51`「判定引擎与其契约测试零改动」的关系仍未裁；引擎内容 cross-domain 未核 |
| `C-19` / r2-wp01-F009 | MEDIUM | unresolved：US3 AS1 `:108` 仍未按 US4 AS2–AS4 体例标「本线不执行」（本线协议通道不实现） |
| `E-27` / r2-wp01-F013 | MEDIUM | unresolved：Clarifications 第 1 场修复会话的处置记录覆盖缺口未变；新增第 3 轮会话块（`:410`–`:416`）只记第 3 轮 2 HIGH + 三处过期读数 |
| `wp01-F033`（第 1 轮） | LOW | unresolved：详情 `:18` `Latest Review` 仍写「this feature is at the clarify stage」 |
| `F-38` / r2-wp01-F014 | LOW | **resolved（文档化）**：`:7` 已行内说明「417 = 当前 `wc -l` 416 + 1，校验器口径」，偏移不再无名；校验器 `+1` 语义本身仍在读域外，未独立复核 |

## 6. 复用与跨域声明

- **复用（具名落盘）**：`plan.md` / `data-model.md` / `quickstart.md` / `feature-ref.md` / `research.md` 沿用第 3 轮读数、本轮未打开（touched-loci 核实：`cf4147b0b` 只改本读域四件 + transcript；`2cbba42df` 只改 `contracts/` 与 `tasks.md`）。框架 owner 页（`superagent-definitions.md` 等）本线未写，未读。
- **cross-domain（未核，不作判定依据）**：`contracts/` 现状（82 条款）与 `tasks.md` 现状（62 任务行 / 82 绿点）属 wp03 读域——本包引用的计数来自派发简报与 r3 §6，未独立复核；`test-evidence/requirements-repair4-gates.txt`（校验器 transcript）未读，`scanned: 417` / `48 definition rows` 的原文不可独立复核；FR-004 schema 校验者所指的引擎与契约测试内容未核。
- **git 元数据（仅作历史核实）**：`git show cf4147b0b` / `git show 2cbba42df --stat` 核改动面；`git log -S'| 122 |' -- .specify/features.md` 与 `git show 1b1174e5:.specify/features.md` 核实表头收敛依据的历史声明（`2026-12-07` + `111` 组确在 122 行登记前存在）。

## 7. 读过的文件

- `.specify/specs/122-super-sub-channel/requirements.md`（416 行，全文分块）
- `.specify/specs/122-super-sub-channel/checklists/requirements.md`（39 行，全文）
- `.specify/specs/122-super-sub-channel/checklists/requirements-quality-20261209.md`（118 行，全文）
- `.specify/features.md`（表头 `:1`–`:8`、122 行 `:131`；数据行计数 117）
- `.specify/features/122-super-sub-channel.md`（88 行，全文）
- 基线输入（只读）：`test-evidence/analyze/r3-wp01-findings.md`（111 行，全文）
- 口径指针（非判定依据）：`skills/internal/analyze-artifacts/SKILL.md`、`references/detection-and-severity.md`、`references/validation-and-report.md`
- git 元数据：见 §6

## 8. 异常行

ANOMALY: 派发简报的 touched-loci 将 `.specify/features.md` 的「122 行」列为 `cf4147b0b` 的改动面，但该提交 diff 只改表头四行、未触碰 122 行（`git show cf4147b0b -- .specify/features.md` 可证）；本包已对表头与 122 行一并全量重读，无判定依赖该差异，无需纠正或裁定，仅披露简报与提交实际改动面的偏差。