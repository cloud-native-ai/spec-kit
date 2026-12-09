# analyze-r3-wp01 findings — 122-super-sub-channel（第 3 轮增量复检）

- line: `122-super-sub-channel` / run `r20261209T035636Z-122a` / stage `analyze` / stage_attempt **3** / wp `analyze-r3-wp01`
- 读域: `.specify/specs/122-super-sub-channel/requirements.md`（407 行，全文分块读取）；`checklists/`（两份，全文）；`.specify/features.md`（表头 `:1`–`:11` 与 122 行 `:133`）；`.specify/features/122-super-sub-channel.md`（88 行，全文）
- 基线（只读）: 第 2 轮合并报告 `test-evidence/analyze/merged-report-r2.md`；第 2 轮本包 findings `r2-wp01-findings.md`
- 口径 owner: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- 只读声明: 未修改任何需求/计划/任务/契约/清单制品、未提交、未推送；唯一写面为本文件
- 增量口径: 第 2 轮合并报告 §1（wp01 读域）新增 C/H = 6 条 HIGH（合并 ID `F-34` / `E-24` / `E-25` / `C-17` / `E-26` / `C-18`）；第 1 轮 wp01 的 4 条 C/H partial 残留已分别由这 6 条中的对应行承接，不另计

## 0. 头部统计

| 读数 | 数值 |
|---|---|
| 第 2 轮归属本包读域的 CRITICAL/HIGH | **6 条 HIGH**（0 CRITICAL） |
| 其中 resolved | **5**（`F-34` / `E-25` / `C-17` / `E-26` / `C-18`） |
| partially-resolved | **1**（`E-24`） |
| unresolved | **0** |
| invalidated-by-change | **0** |
| 本轮新增 findings | **CRITICAL 0 / HIGH 2 / MEDIUM 0 / LOW 0**（合计 2，均为第 2 轮修复引入） |

门读数注记（供归并者汇总，不代替归并裁定）：r2 C/H unresolved = 0；本轮新增 HIGH = 2（`r3-wp01-F001` / `r3-wp01-F002`）。

## 1. 机械读数（按当前文件复算）

- `requirements.md` 407 行（`wc -l` 与 `awk NR` 一致）；FR 定义 **35** 条（`FR-001`…`FR-035`，连续无缺号）；SC **13** 条（`SC-001`…`SC-013`；`final` 7 + `supporting` 6）。
- 验收场景 **24** 条（US1 3 / US2 5 / US3 4 / US4 4 / US5 8）；Edge Cases **13** 条（`:153`–`:165`）；Assumptions 8（A-01…A-08）；调研问题 7；RS 行 10；EP 行 7；`NEEDS CLARIFICATION` 活跃标记 0。
- SC `承载：` 引用去重覆盖 **27 / 35** 条 FR；无 SC 承载的 8 条（`FR-010` / `FR-012` / `FR-018` / `FR-019` / `FR-022` / `FR-024` / `FR-025` / `FR-029`）**全部**有验收场景出口（US2 AS3/AS5、US5 AS4–AS8）——`checklists/requirements.md:30` 的 27 + 8 = 35 声明与该复算一致。
- `checklists/requirements.md`：**17 / 17** `[x]`，0 未勾；`:7` 记校验器读数 `scanned: 408 lines, 48 definition rows, 0 shared strings`（48 = 35 FR + 13 SC，自洽；`408` 对 407 行的 +1 偏移与第 2 轮 `F-38` ① 同型，校验器 transcript 在读域外、不可独立复核）。
- `checklists/requirements-quality-20261209.md`：40 条全未勾（其中 16 条带 `[Gap]` 标签）；内容仍为修复前读数（`:6` 343 行 / 31 FR / 19 场景 / 12 边界；`:7` 79 条款 / 58 任务行；`:118` 仍写「全部 40 条均为未完成项」）。
- `.specify/features.md`：表头 `:3`–`:6` **仍是两组互斥读数**（`2026-12-09` + `117` 与 `2026-12-07` + `111`）；数据行 117（与前一组相符）；122 行 `:133` Status = `Planned`，描述已为 owner 路径指针。
- 详情文件：Status = `Planned`（`:6`）；`:5` 零新增机制为 FR-021 指针；`:22` 35 FR；`:69` 35 FR / 13 SC / 24 场景；`:31` 仍记「contracts 六份，79 条款」（现读数为 82，见 §6 复用声明）。
- 三处状态一致：requirements `:5`、索引 `:133`、详情 `:6` 均为 `Planned`。

## 2. 第 2 轮本包 CRITICAL/HIGH 逐条判定（6 条）

### `F-34` / `r2-wp01-F001`（HIGH，内部不一致）→ **resolved**
- 证据：FR-003 `:175` 重写为**两步判定规则**（第 1 步 `stdio-only` 压制任何能力读数、理由 `declared-stdio-only`、后续步骤 MUST NOT 覆盖；第 2 步仅在 `auto` 执行）；FR-013 `:191` 补「适用前提」只在 `auto` 适用、`stdio-only` 时唯一答案 stdio；SC-004 `:323` 的 8 格矩阵逐格预期由 FR-003 唯一决定；US3 正文 `:100`、Independent Test `:104`、AS1 `:108` 同源引用。同一读数（支持 + 可采纳 + `stdio-only`）下不再有两条 MUST 竞争。

### `E-24` / `r2-wp01-F002`（HIGH，覆盖缺口）→ **partially-resolved**
- 子项 ①（SC-002 ← FR-034/FR-035）：**关闭**。SC-002 `:321` 判据扩为三段——任取一条记录三字段 + 双侧不一致夹具（点名冲突字段与两侧路径、冲突行计数 = 1）+ 重试夹具（新旧 label 不同、旧证据保留、当前结果只引用新 label 的通道读数），两个 FR 的义务与判据可同时成立。
- 子项 ②（SC-004 ← FR-032）：**维度缺口关闭、但修复引入新冲突**。`:323` 已补「支持但载体形态不可采纳」维（4 读数格 × 2 = 8 格）；同一句对「该格」理由字段的载体形态要求与 FR-003 第 1 步固定值冲突 → 新增 `r3-wp01-F001`。
- 子项 ③（SC-005 ← FR-017）：**未闭合**。`:324` 把 FR-017 的义务改由「变更集内第二份定义性正文的文件计数 = 0」承载，但该计数没有可复算判别规则 → 新增 `r3-wp01-F002`。

### `E-25` / `r2-wp01-F003`（HIGH，覆盖缺口）→ **resolved**
- 证据：FR-008 `:183` 仍为「探测零副作用」5 项成员集唯一 owner 句；SC-003 `:322` 明确「按 FR-008 的成员集逐成员判定」并给出成员 ①–⑤ 的各自判据（① 工作树 delta；② 新增子进程计数 = 0；③ 监听/绑定套接字计数 = 0；④ 状态面规范化读数差异为空；⑤ 跨运行持久文件计数 = 0 且不读前次产物）；US2 Independent Test `:86` 同步「逐成员核对、判据见 SC-003」。成员 ②–⑤ 的无判据缺口关闭。

### `C-17` / `r2-wp01-F004`（HIGH，欠指定）→ **resolved**
- 证据：度量口径 `:314` 新增「规范性定义正文」判别规则（(a) 框架交付面 (b) 规范语气自行枚举或赋义 (c) 非让渡声明）与允许例外集 (i)–(iv)；FR-001 `:173` 明示「最小区分义务、不构成成员集定义」；SC-001 `:320` 改按该规则计数并留逐命中归类记录；注册表 122 行与详情 `:5` 已移除内联成员枚举、改为 owner 路径指针（commit `863ad2a3c` diff 核实）。

### `E-26` / `r2-wp01-F005`（HIGH，覆盖缺口）→ **resolved**
- 证据：5 条 FR 均取得验收出口并回填 FR 正文——FR-012 `:187` → US2 AS5 `:94`；FR-022 `:203` / FR-024 `:205` / FR-025 `:206` / FR-029 `:213` → US5 AS5–AS8 `:146`–`:149`。机械复算 27（SC 承载）+ 8（场景承载）= 35/35，与 `checklists/requirements.md:30` 的 `[x]` 声明逐项一致。

### `C-18` / `r2-wp01-F006`（HIGH，欠指定）→ **resolved**
- 证据：度量口径新增 4 项可复算定义——`:315` FR-015 七成员 → 具名 owner 文件映射（含成员 ② 退出记录 → `watch-model.md` § 1 + 写入方 `stage-runner.sh`；成员 ⑦ 确认门 → `confirmation-gates.md` + `scan-confirmation-gates.py`）；`:316` SC-009「标记为 modify」来源 = `plan.md` § Expected Artifact Set 的 `Action` 列，且 `Action = modify` ∩ 既有记录 MUST 为空；`:317` SC-010 映射来源（`plan.md` § Mirror Obligations / `feature-ref.md` § 镜像映射）与检查命令 `python3 scripts/python/sync-mirrors.py --check`；`:318` SC-007「机制→文件」二值结构审计方法。SC-006/007/009/010（`:325`–`:329`）均按指针引用上述口径。

## 3. 本轮新增 findings（2 条，均为第 2 轮修复引入）

### `r3-wp01-F001` — SC-004 对「支持但载体形态不可采纳」格的理由要求与 FR-003 第 1 步的固定理由值互斥
- **id**: `r3-wp01-F001`
- **severity**: HIGH
- **category**: 内部不一致
- **artifact**: `.specify/specs/122-super-sub-channel/requirements.md:323`（SC-004）vs `:175`（FR-003 第 1 步）；旁证 `:100`（US3 正文）、`:191`（FR-013 适用前提）
- **statement**: SC-004 的 8 格矩阵对「支持但载体形态不可采纳」格要求「通道 = stdio 且理由字段点名载体形态理由」。按现行文本，该表述指向一个读数**维**（含 `auto` 与 `stdio-only` 两格）；而 FR-003 第 1 步规定 `channel_preference = stdio-only` 时理由字段 MUST 具名 `declared-stdio-only`，且「后续步骤 MUST NOT 覆盖本步结果」。在该维的 `stdio-only` 格上，同一理由字段被要求取两个不同值；SC-004 未把该句限定在 `auto` 格。两种读法（按维读 → 与 FR-003 互斥；按仅 `auto` 读 → SC-004 缺作用域限定）都要求一次裁定。该缺陷由第 2 轮修复引入：`declared-stdio-only` 与新矩阵句均为 commit `863ad2a3c` 新增。
- **evidence**: FR-003 `:175`「第 1 步（派发声明门）：`channel_preference = stdio-only` 时选中 stdio 通道，理由字段 MUST 非空且具名（`declared-stdio-only`）…后续步骤 MUST NOT 覆盖本步结果」；SC-004 `:323`「「支持但载体形态不可采纳」格按 FR-032 判：通道 = stdio 且理由字段点名载体形态理由」；US3 正文 `:100` 与 FR-013 `:191` 均把 `stdio-only` 的理由钉为 `declared-stdio-only`；相邻的 US3 Independent Test `:104` 只要求「理由字段非空」，不含载体形态理由要求——三处约束不一致。
- **propagation_surface**: SC-004（`final` 判据）→ 8 格夹具矩阵实现 → 验证门（逐格理由核对）

### `r3-wp01-F002` — SC-005 的「第二份定义性正文计数 = 0」没有可复算的判别规则
- **id**: `r3-wp01-F002`
- **severity**: HIGH
- **category**: 欠指定
- **artifact**: `.specify/specs/122-super-sub-channel/requirements.md:324`（SC-005）vs `:308`（度量口径段头）、`:314`（规范性定义正文规则）；旁证 `:318`
- **statement**: SC-005 新增判据「变更集内第二份定义性正文的文件计数 = 0」（用于承载 FR-017 的语义同一义务），但「定义性正文」对「上行五要素与四类消息」这一对象没有判别规则：度量口径段自述只拥有 SC-001 / SC-006 / SC-007 / SC-008 / SC-009 / SC-010 的计数口径（`:308`），其中 `:314` 的「规范性定义正文」规则把对象钉死为「通道分类」；`:318` 的「第二份定义正文」仅定义在 FR-021 的 ownership 模型 / 渲染器两个成员上。SC-005 既未引用任何判别规则，也不在度量口径的 owner 清单内，因此该计数不可复算（命中归类、允许例外集、扫描与计数单位的适用均缺）。该判据由第 2 轮 E-24 修复引入（commit `863ad2a3c` 新增）。
- **evidence**: SC-005 `:324`「上行五要素与四类消息仍只由其 owner 页定义（变更集内第二份定义性正文的文件计数 = 0，两通道语义同一在本线以**定义源唯一性**承载）…判据：…+ 第二份定义性正文计数 = 0；证据指针：…第二份定义性正文检索计数」；`:308` 段头的 owner 列举不含 SC-005；`:314` 规则首句「一段文本构成『通道分类的规范性定义正文』，当且仅当…」；`:318`「第二 ownership 模型 / 第二渲染器 = 对既有 ownership 模型或渲染映射的第二份定义正文」。**cross-domain 风险**：变更集中的 `contracts/` 等设计制品是否构成对上行五要素 / 四类消息的「第二份定义」不可由本包判定（`contracts/` 不在读域，且现文本未给例外集声明）。
- **propagation_surface**: SC-005（`final` 判据）→ 验证门 → 证据采集口径（检索命令与逐命中归类无法派生）

## 4. H — checklist accountability（H 通道账目）

- `checklists/requirements.md`：17 条全部 `[x]`，unchecked = 0 → 无待处置项。
- `checklists/requirements-quality-20261209.md`：40 条未勾选，其中 16 条带 `[Gap]` 标签（`CHK001`–`CHK008`、`CHK024`、`CHK026`、`CHK030`、`CHK031`、`CHK035`–`CHK037`、`CHK040`）。
  - 处置：`CHK001`–`CHK040` disposition: raised-as-finding `r2-wp01-F012`（合并 ID `F-37`，carried MEDIUM；该 finding 的对象即「清单全面过期」，40 条锚点均指向改写前行号，逐条重裁属该 finding 的修复面而非本轮新增）。
  - 计数：`unchecked + unraised + undispositioned = 0`（伞形处置，无例外项）。

## 5. 第 2 轮 MEDIUM/LOW 残余（非本轮门输入；不重裁定，仅如实登记）

| 合并 ID / 原 ID | 级 | 现状（证据指针） |
|---|---|---|
| `G-03` / r2-wp01-F008 | MEDIUM | partially：详情 `:22`（35 FR）与 `:5`（指针化）已修；残余 `:31` 仍记「六份，79 条款」（现 82，复用读数见 §6），`:86` 任务行记 58/79（dated 阶段记录） |
| `G-04` / r2-wp01-F011 | MEDIUM | unresolved：`features.md:3`–`:6` 两组 `Last Updated` / `Total Features` 并存未变 |
| `F-37` / r2-wp01-F012 | MEDIUM | unresolved：quality checklist 全量过期（`:6`/`:7`/`:118`），现文件未触碰 |
| `F-35` / r2-wp01-F007 | MEDIUM | unresolved：RS-006 `:278` 的 `Joint acceptance` 仍只列 FR-015 七成员中的 4 项 |
| `F-36` / r2-wp01-F010 | MEDIUM | unresolved：FR-004 `:176` 的 schema 校验者与详情 `:51`「判定引擎与其契约测试零改动」的关系未裁（引擎内容 cross-domain 未核） |
| `C-19` / r2-wp01-F009 | MEDIUM | unresolved：US3 AS1 `:108` 仍未按 US4 AS2–AS4 体例标「本线不执行」 |
| `E-27` / r2-wp01-F013 | MEDIUM | unresolved：Session 3 处置记录覆盖缺口未变；新增 Session 4（`:397`–`:408`）只记第 2 轮 7 项 |
| `wp01-F033`（第 1 轮） | LOW | unresolved：详情 `:18` `Latest Review` 仍写「at the clarify stage」 |
| `F-38` / r2-wp01-F014 | LOW | partially：② 边界计数 13 与具名清单已对齐、③ baseline referent 已对齐 `BASELINE`；① `scanned: 408` 对 407 行的 +1 偏移仍在（校验器口径，transcript 读域外） |

## 6. 复用与跨域声明

- **复用（具名落盘）**：`tasks.md` 62 任务行 / `contracts/` 6 份 82 条款的读数取自 `merged-report-r2.md` §7.4 与派发简报的 touched-loci 表；本包**未打开**这两个读域。未复用第 1 轮或框架 owner 页的任何读数。
- **cross-domain（未核，不作判定依据）**：度量口径 `:315`–`:318` 指名的 owner 文件与命令（`watch-model.md` §1/§3/§3.1、`stage-runner.sh`、驱动 `SKILL.md`、`superagent-definitions.md` §Termination、`confirmation-gates.md`、`scan-confirmation-gates.py`、`sync-mirrors.py`、`plan.md` § Expected Artifact Set / § Mirror Obligations、`feature-ref.md` § 镜像映射）在位性与内容；`test-evidence/requirements-repair3-gates.txt`（校验器 transcript）未读，故 `scanned: 408` / `48 definition rows` / `0 shared errors` 的原文不可独立复核。
- **第 3 轮增量复检的修复面**：commit `863ad2a3c` 对本包读域四件的全部改动已逐 hunk 核对（`git show 863ad2a3c -- <读域文件>`）；`4d6177909`（plan 系）与 `221529246`（tasks）不在读域，未打开。

## 7. 读过的文件

- `.specify/specs/122-super-sub-channel/requirements.md`（407 行，全文分块）
- `.specify/specs/122-super-sub-channel/checklists/requirements.md`（39 行，全文）
- `.specify/specs/122-super-sub-channel/checklists/requirements-quality-20261209.md`（118 行，全文）
- `.specify/features.md`（表头 `:1`–`:11`、122 行 `:133`；数据行计数 117）
- `.specify/features/122-super-sub-channel.md`（88 行，全文）
- 基线输入（只读）：`test-evidence/analyze/merged-report-r2.md`（514 行，全文）、`test-evidence/analyze/r2-wp01-findings.md`（196 行，全文）
- 口径指针（非判定依据）：`skills/internal/analyze-artifacts/SKILL.md`、`references/detection-and-severity.md`、`references/validation-and-report.md`
- git 元数据：`git log` / `git show 863ad2a3c`（仅取本读域文件的 diff 与 stat）