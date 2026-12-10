# 跨产物一致性分析 · 合并报告 — 123-commission-fidelity

- **line** `123-commission-fidelity` / **run** `r20261210T040000Z-123a` / **stage** `analyze` / **stage_attempt 3**
- **归并者**：stage-integrator（确定性归并；不重新分析、不重新分级、不派发、不重规划、不提交）
- **归并顺序（声明）**：`a1` → `a2` → `a3`（第 1 → 2 → 3 轮判定链按时间读）；节内 id 字典序
- **口径 owner**：`skills/internal/analyze-artifacts/SKILL.md` + `references/validation-and-report.md`（§5.5 验证 / §6 报告 / §7 下一步）+ `references/detection-and-severity.md`；**门判据 owner 指针**：`skills/external/sdd-loop-driver/references/dispatch-recipes.md:199`（analyze 门：报告中 CRITICAL/HIGH 发现为零或已处置）
- **输入**（4 份 findings + 2 份 verdict；全部在盘、全部未修改）：

| 输入 | 轮次 / 读域 | 读数 |
|---|---|---|
| `test-evidence/analyze/a1-findings.md` | 第 1 轮 · 需求/清单/注册表域 | 19 条：0C / 0H / 14M / 5L |
| `test-evidence/analyze/a2-findings.md` | 第 1 轮 · 计划侧 4 文件 | 7 条：0C / 0H / 1M / 6L |
| `test-evidence/analyze/r2-a3-findings.md` | 第 2 轮增量复检 · a3 域 | 新增 5 条：1H / 2M / 2L；第 1 轮 11 条逐条四态 |
| `test-evidence/analyze/r3-a3-findings.md` | 第 3 轮增量复检 · a3 域 | 新增 2 条：1M / 1L；第 2 轮 5 条逐条四态 |
| `wp/123-commission-fidelity-analyze-a3-a1w1.verdict.json` | 第 1 轮验证波 | `verdict=pass`（3H 全 confirm；3M 抽检 confirm；0 downgrade） |
| `wp/123-commission-fidelity-analyze-r2-a3-a2w1.verdict.json` | 第 2 轮验证波 | `verdict=pass`（1H confirm；3 resolved 抽检 confirm；0 downgrade） |

- **写面**：本文件（唯一）；未提交、未 push、未修改任何输入（只读证明见 §8）。
- **归并边界**：逐字承接各轮 findings 的发现文本、判级与四态判定；归并者不新增、不改级、不发明处置、不应用修复（口径 owner §9）。

## 0. ① 最终严重级汇总

### 0.1 本轮（第 3 轮）终态

- **开放项：仅 a3 轮 3 的 1 MEDIUM（`r3-a3-F001`）+ 1 LOW（`r3-a3-F002`）**——两条均为被修 loci 上检出的带建议残余（非回归），见 §5.3。
- 本轮新增 CRITICAL/HIGH = **0**；本轮无验证波义务（口径 owner §5.5：MEDIUM/LOW 免验证）。
- 本轮修复引入的新问题 = **0 条**（`r3-a3-findings.md` §0 逐字：「修复引入的新问题：0 条」）。

### 0.2 严重级账本（按来源轮）

| 来源 | CRITICAL | HIGH | MEDIUM | LOW | 终态 |
|---|---|---|---|---|---|
| a1（第 1 轮 · 需求/清单/注册表） | 0 | 0 | 14 | 5 | `unresolved`（standing advisory；读域复用未触，M/L 门判据豁免） |
| a2（第 1 轮 · 计划侧 4 文件） | 0 | 0 | 1 | 6 | `unresolved`（standing advisory；同上） |
| a3 第 1 轮（契约/任务/research） | 0 | 3 | 5 | 3 | 11/11 `resolved`（第 2 轮复检；3 HIGH 经独立验证 pass） |
| a3 第 2 轮 | 0 | 1 | 2 | 2 | 5/5 `resolved`（第 3 轮复检；1 HIGH 经独立验证 pass） |
| **a3 第 3 轮** | **0** | **0** | **1** | **1** | **开放**（带建议；无 C/H） |
| **合计（44 条）** | **0** | **4** | **23** | **17** | 新增 C/H 全部已处置（resolved 且经独立验证）；开放 2（M/L） |

**口径注**：「本轮开放项」指本轮（第 3 轮）新增、尚无后续处置轮次的发现。a1/a2 的 MEDIUM/LOW 为第 1 轮读数在后续轮次按哈希复用（§2）、从未进入修复回环的 standing advisory——按四态记 `unresolved`（§0.3 与 §3/§4 逐条），不构成门阻挡（口径 owner §7：「LOW/MEDIUM only → proceed with suggestions」）。

### 0.3 四态汇总与逐条索引

| 四态 | a1 | a2 | a3 第 1 轮 | a3 第 2 轮 | a3 第 3 轮 | 合计 |
|---|---|---|---|---|---|---|
| `resolved` | 0 | 0 | 11 | 5 | 0 | 16 |
| `partially-resolved` | 0 | 0 | 0 | 0 | 0 | 0 |
| `unresolved` | 19 | 7 | 0 | 0 | 0 | 26 |
| `invalidated-by-change` | 0 | 0 | 0 | 0 | 0 | 0 |
| 开放（新增、尚无复检轮） | 0 | 0 | 0 | 0 | 2 | 2 |

逐条索引：

- **a1（19 条，全部 `unresolved` · standing advisory）**：a1-F001 M · a1-F002 M · a1-F003 M · a1-F004 M · a1-F005 M · a1-F006 M · a1-F007 M · a1-F008 M · a1-F009 M · a1-F010 M · a1-F011 M · a1-F012 M · a1-F013 M · a1-F014 M · a1-F015 L · a1-F016 L · a1-F017 L · a1-F018 L · a1-F019 L
- **a2（7 条，全部 `unresolved` · standing advisory）**：a2-F001 M · a2-F002 L · a2-F003 L · a2-F004 L · a2-F005 L · a2-F006 L · a2-F007 L
- **a3 第 1 轮（11 条，全部 `resolved`）**：a3-F001 H · a3-F002 H · a3-F003 H · a3-F004 M · a3-F005 M · a3-F006 M · a3-F007 M · a3-F008 M · a3-F009 L · a3-F010 L · a3-F011 L
- **a3 第 2 轮（5 条，全部 `resolved`）**：r2-a3-F001 H · r2-a3-F002 M · r2-a3-F003 M · r2-a3-F004 L · r2-a3-F005 L
- **a3 第 3 轮（2 条，开放）**：r3-a3-F001 M · r3-a3-F002 L

## 1. ② 门判据读数与门判定

| 读数 | 值 | 依据（可复核） |
|---|---|---|
| **新增 CRITICAL/HIGH = 0** | **0**（第 3 轮：C 0 / H 0） | `r3-a3-findings.md` §0「CRITICAL 0 / HIGH 0」；§3 本轮新增仅 2 条 M/L |
| **前轮 C/H unresolved = 0** | **0** | 第 1 轮 3 HIGH → r2 §2.1 逐条 `resolved`（C-17 / C-23 / C-06 锚）+ verdict `a3-a1w1`（`high_confirmed 3`、`high_downgraded 0`、`high_rejected 0`）；第 2 轮 1 HIGH → r3 §2 `resolved`（C-23 重写）+ verdict `r2-a3-a2w1`（`new_high_confirmed 1`、`downgraded 0`、`rejected 0`） |
| a3 域前轮 M/L unresolved | 0 | 第 1 轮 8M+3L → r2 全部 `resolved`；第 2 轮 2M+2L → r3 全部 `resolved` |
| 门判据（owner） | CRITICAL/HIGH 发现为零**或**已处置 | `dispatch-recipes.md:199`；本报告两条读数同时成立（新增为零 ∧ 前轮清零） |

**门判定：通过（PASS）。** 新增 C/H = 0 与前轮 C/H unresolved = 0 同时成立；开放项仅 2 条 M/L（`r3-a3-F001` / `r3-a3-F002`），按口径 owner §7 以建议随阶段携带。按口径 owner §6 的 rerun-delta 纪律，本判定同时声明两件独立的事：**前轮 C/H 已清零**（resolved 附证据）且**复检未见新 C/H**——两者均已成立。

## 2. ③ 复用声明（a1/a2 第 1 轮读数，依据具名）

**声明**：a1 与 a2 复用**第 1 轮读数**（`a1-findings.md` / `a2-findings.md` 全文列为合并输入）；第 2/3 轮及本报告均未重新检测其读域、未改写其发现、未对其作新判定。

**依据 1 —— 提交史为空**：`git log 2c0510a11..HEAD -- <a1/a2 读域路径>` 输出为空（r2/r3 记录与本次现场复算一致）。分析回环两笔修复 `6dbaa2290` / `3bc59e034` 的 `git show --stat` 均只触及 `contracts/`（5 份）+ `tasks.md` + `test-evidence/`——未触及 a1 读域（`requirements.md`、`checklists/`、`.specify/features.md`、`.specify/features/123-commission-fidelity.md`）与 a2 读域（`plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`）。

**依据 2 —— 哈希现场复算一致**（本次归并执行 `sha256sum`，全量值与 r2/r3 登记前缀逐项一致）：

| 域 | 路径 | sha256（现场复算，全量） |
|---|---|---|
| a1 | `requirements.md` | `fd0b5474f247db75f16ec7a108fa449ba39e9a1ff42e6459f343133b94d8c0ad` |
| a1 | `checklists/requirements.md` | `e7022b66fe7021163ff279a36f23442f0c1e447a07a3c58703131b72c5ac1e4a` |
| a1 | `checklists/requirements-quality-2026-12-10.md` | `4ac3a8b43a2878f6635af4cb1afda64f7b03c7ea1246df8c85db36f20c9ac835` |
| a1 | `.specify/features.md` | `00c70318357c77050045a3b213f1c4f99075b28a4058d6349acf9039af3e3e0d` |
| a1 | `.specify/features/123-commission-fidelity.md` | `9ab9fa928220f79210495a0b35cbdab0683f40ccdf8c58fc43c9bfaa66047333` |
| a1 | `test-evidence/analyze/a1-findings.md`（读数载体） | `007067cfcec725357deede664a5b16202c409a0bbf26f4b10e1735676b102c91` |
| a2 | `plan.md` | `de73752283e2653847cfedbd4b0a1cfee932b04b1e098887c96ed46204e60ec2` |
| a2 | `data-model.md` | `33d21a38924017e4e6a6b71b6af43bb69fe1321a1268029079b1c98c84593d19` |
| a2 | `quickstart.md` | `2b94d2f29590d13bbb167f34cdc50c9c1e590bf010b08a133501ad9fe30826ca` |
| a2 | `feature-ref.md` | `ac8496d05b9ae7dafbad07b0de07766e8186baf459feed89e30b1107f26380b8` |
| a2 | `test-evidence/analyze/a2-findings.md`（读数载体） | `f040cb7b2e43b02ee5b6bb9e17a2623f9b6d773ad7e80e4fe94c75470655b2fa` |

**依据 3 —— 轮次记录具名**：`r2-a3-findings.md` §1 与 `r3-a3-findings.md` §1 均载有「a1/a2 复用第 1 轮读数」的具名声明与上表哈希；两轮均无静默复用。

**a3 链内复用核对**：第 3 轮 touched-loci 之外的文件（`mapping.contract.md`、`scope-and-handoff.contract.md`、`research.md`）未被 `3bc59e034` 触碰——现场复算哈希与第 2 轮登记一致（`633452c7…6ccc07` / `a4d26f3a…3cf317b` / `8d875b3b…1b528e`）。a3 域 7 文件（5 契约 + tasks + research）现场哈希与 r3 登记值一致，证明本报告逐条闭合证据对应现行树。

## 3. a1 — 第 1 轮 · 需求/清单/注册表域（19 条）

- 读域：`requirements.md` / `checklists/` / `.specify/features.md`（123 行）/ `.specify/features/123-commission-fidelity.md`
- 检测路径标记（源文件）：`(detected: direct read, subagent unavailable)`——按派发约束未派发子代理；本包无 C/H，验证波义务不发生（口径 owner §5.5）。
- 四态：19/19 `unresolved`（standing advisory；读域复用未触、未进入修复回环；M/L 门判据豁免）。
- 特别关注五面裁定（源文件 §1 摘要）：① 原则草案与 owner 指针关系未触 CRITICAL（草案节表行 `grep -c '^|'` = 0、五字段名命中 = 0；委托句在 `:60`）；② 28↔32 追溯域内计数自洽（任务层 cross-domain）；③ 台账字段封闭集完全性 = 3 条 MEDIUM（F002/F003/F004）；④ 映射封闭集边界残留 3 条（F008/F009/F015）；⑤ 宪法交接契约域内无缺陷（宪法文本 cross-domain）。

| ID | Category | propagation_surface | Severity | Location(s) | Summary | 四态 / 备注 |
|---|---|---|---|---|---|---|
| a1-F001 | inconsistency | plan → tasks/implement 的 SC-007 包含性校验 | MEDIUM | `requirements.md:307`（对照 `:298`、`:308`） | SC-007 括注的结构不变量写作「⑧与④逐字节一致」，而允许差异集只枚举 ①–⑥——⑧ 是无定义成员的悬空引用（全文仅 `:307` 一处 ⑧）。域内 CHK036 命中。 | `unresolved` · advisory |
| a1-F002 | ambiguity | owner 文档 § 台账字段封闭集；契约测试 FR-021② 负例断言 | MEDIUM | `requirements.md:192`（对照 `:112`、`:302`） | `disposition` 在 `kind ≠ dropped` 时是「允许但不要求」还是「禁止出现」未闭合：FR-008 只说「仅在 kind = dropped 时必填」，而 US2-2 / SC-002 把「对 carried 填 disposition」列为不完整负例（预设禁止）；全文无「MUST NOT 出现在 kind≠dropped」句。域内 CHK007 命中。 | `unresolved` · advisory |
| a1-F003 | underspecification | owner 文档 § 台账字段封闭集；契约测试 ② 与负例列表 | MEDIUM | `requirements.md:192`、`:191`、`:302` | 完整性谓词必填条件集不封闭：(a) `reason` 在 carried / dropped+deferred / dropped+asked 三情形未定义；(b) `source_span` / `kind` / `target_span` 的无条件必填性从未声明，而 FR-008 的通用句以之为前提。`[Gap]` CHK008、CHK010 命中。 | `unresolved` · advisory（注：其「三字段无条件必填」前提在 a3 修复的取向裁定中被引用，见 §7.2-3；requirements 侧文本未改） |
| a1-F004 | underspecification | owner 文档 § 台账字段封闭集；台账判定跨评审一致性 | MEDIUM | `requirements.md:192`、`:191` | `deferred` / `excluded-with-reason` / `asked` 三值的语义未被要求定义（FR-007 只要求字段语义、FR-008 只给取值域）——两名评审者对同一条目可能归类不同。`[Gap]` CHK009 命中。 | `unresolved` · advisory |
| a1-F005 | underspecification | owner 文档（反取代义务）；契约测试 FR-021⑥ 范围 | MEDIUM | `requirements.md:187`、`:214` | FR-006 的反向义务「owner 文档 MUST NOT 以转述义务清单取代原则文本」缺机械锚：判据句称「上述两项在原则草案节内可机械判定」，但第二项判定面在 owner 文档；FR-021 六类断言的 ⑥ 只括注原则侧检查。域内 CHK001/CHK003 命中。 | `unresolved` · advisory |
| a1-F006 | coverage gap | 契约测试断言选择；implement 阶段 FR→证据映射 | MEDIUM | `requirements.md:107`、`:269`、`:301`–`:310`；`checklists/requirements.md:28` | FR-009 / FR-010 仅由 US2 IST 承载；FR-026 / FR-028 无任何场景、SC、IST 或 RS 承载——与 checklist「每条 FR 被至少一个 Acceptance Scenario 或 SC 承载」的全覆盖声明矛盾。域内 CHK038 命中。 | `unresolved` · advisory |
| a1-F007 | feature linkage | 特性注册表消费面（`/speckit.status`、路线图与阶段报告） | MEDIUM | `.specify/features.md:132`；`.specify/features/123-commission-fidelity.md:6–8,69–74`；`checklists/requirements-quality-2026-12-10.md:4` | 最新已到达阶段为 checklist（清单在盘 39 项），但特性索引 123 行与详情文件均无 checklist 阶段记账（行内无 checklist 字样；Status Tracking 止于 tasks 四行）。记账义务 owner 在读域外（cross-domain 惯例参照）。 | `unresolved` · advisory |
| a1-F008 | ambiguity | owner 文档 § 适用面映射；契约测试 FR-021⑤ | MEDIUM | `requirements.md:207`、`:251`、`:305` | 接触点「封闭集」成员资格判据缺失：FR-017 以「至少覆盖」六点名项定义，A-05 允许 plan/implement 增补但未给判入/判出谓词；六项之外（如 thinking 摘要）不可一致判定。域内 CHK023 命中。 | `unresolved` · advisory |
| a1-F009 | inconsistency | owner 文档 § 适用面映射；SC-006 式计数读数 | MEDIUM | `requirements.md:209`、`:297` | FR-019 判据「全仓定义性正文计数 = 1（按度量口径的例外集）」借用了例外集，但「规范性定义正文」判别规则 (a)–(c) 的标题与正文明确只写给台账字段封闭集（SC-006）——映射「恰一个 owner」义务无成文判别器。域内 CHK034 命中。 | `unresolved` · advisory |
| a1-F010 | underspecification | SC-006 检索读数（若计数 > 1 则支撑判据失效） | MEDIUM | `requirements.md:297` | SC-006 例外集 (iv) 的类别描述是「本特性自身的规格与设计制品」，但枚举只含 requirements/plan/tasks/contracts/checklists；同目录另有 data-model / research / quickstart / feature-ref，能否命中规则 (b) 系于内容——枚举未闭合。域内 CHK037 命中。 | `unresolved` · advisory |
| a1-F011 | ambiguity | owner 文档 § 要件四类判别程序；契约测试 FR-021③ | MEDIUM | `requirements.md:57`、`:195` | 判别问句「删掉它，交付物会不会变？」中「交付物」的指代未定（转述工件本身，还是据转述行动的最终产物）——不同指代会改变四类要件的归类结果。域内 CHK014 命中。 | `unresolved` · advisory |
| a1-F012 | ambiguity | owner 文档内容边界；边界句的评审判定 | MEDIUM | `requirements.md:75`、`:193` | 边界 XXII 以「本线不新增锚点 / 检查点定义文件」「owner 文档不定义检查点工件」为判定，但「检查点工件」无定义；台账（转述随附、回译前核对）可被读作检查点系统。域内 CHK033 命中。 | `unresolved` · advisory |
| a1-F013 | underspecification | owner 文档 § 规范载体/台账；边界情形处置 | MEDIUM | `requirements.md:166`、`:193`–`:194` | 原文不可得时「视为重建不出、缺口进台账」，但 `source_span` 以何种形态落值未定义；FR-009 的排序规则（按 source_span 出现序）在无原文时失据；`:167` 只覆盖「锚点不可定位」。域内 CHK012 命中。 | `unresolved` · advisory |
| a1-F014 | underspecification | owner 文档 § 回译程序；台账落点规则 | MEDIUM | `requirements.md:202`、`:193` | 回译发现的缺口「MUST 进入台账」，但 (a) 该条目应取 kind 何值未定（缺口是审计发现，非转述处置记录）；(b) 回写时点与落点衔接未规定。域内 CHK020 命中。 | `unresolved` · advisory |
| a1-F015 | underspecification | SC-005 解析读数 | LOW | `requirements.md:305` | 「覆盖数 = 声明数」的分母「声明数」未与被解析的映射表独立定义，解析即声明时可退化为恒等式；六点下限（`:207`）部分抵消。域内 CHK027 命中。 | `unresolved` · advisory |
| a1-F016 | inconsistency | none（计数标签，语义可自恢复） | LOW | `requirements.md:79` | 「四个既有特性」实列五个 ID（051/052/113/122/109）与五项能力。 | `unresolved` · advisory |
| a1-F017 | ambiguity | implement 阶段变更集自检（按 FR-024 字面读时） | LOW | `requirements.md:220`、`:298` | FR-024「MUST NOT 新建目录（除…与 spec 目录）」字面可读作禁止 spec 子树内新子目录；SC-007① 以子树路径集放行——义务句与判据的读法张力未声明（判据侧可解）。 | `unresolved` · advisory |
| a1-F018 | duplication | none（owner 变更时的漂移面） | LOW | `requirements.md:260`、`:273` | RS/EP 两节节头内联复述外部 owner 的封闭域（Form / Status / Decision 必填条件），非三类合法重复之一；若 acceptance-hardening.md 规定节头逐字格式则按「模板规定的重复」降级（cross-domain）。 | `unresolved` · advisory |
| a1-F019 | inconsistency | none | LOW | `checklists/requirements.md:21` | requirements 阶段清单声称「5 个用户故事共 15 条 Given/When/Then」，实际 17 条（US1 4 + US2 4 + US3 3 + US4 3 + US5 3）。 | `unresolved` · advisory |

## 4. a2 — 第 1 轮 · 计划侧 4 文件（7 条）

- 读域（互斥）：`plan.md` / `data-model.md` / `quickstart.md` / `feature-ref.md`
- 轮 1 裁决（源文件）：全严重级；本包 0C/0H → 独立验证波不触发（MEDIUM/LOW 免验，口径 owner §5.5）。
- 四态：7/7 `unresolved`（standing advisory；读域复用未触）。
- 特别关注五面读数（源文件「特别关注项读数」）：原则草案 ↔ owner 指针关系域内无「原则复述字段表」证据（CRITICAL 不成立；域内字段表均为让渡型投影，落盘后由 V-14/V-17 与 SC-006 的 review 检索裁决）；28 条款 ↔ 32 任务半程：FR↔C 28/28、分布 6/10/3/4/5、SC 证据 10/10（任务半程 cross-domain）；台账封闭集恰五字段 + 完整性谓词六合取项（语义/必填条件归 owner § 2）；映射封闭集 7/7 路径 `test -e` PRESENT、声明不接线成立（残余 a2-F006）；宪法交接契约 S-3 第 4 条不可判定（= a2-F004）、S-2 #3 证据指针断链（= a2-F001）。

| ID | Category | propagation_surface | Severity | Location(s) | Summary | 四态 / 备注 |
|---|---|---|---|---|---|---|
| a2-F001 | inconsistency | quickstart S-2 #3 premises → 线后落位运行；review 的路径引用完整性复核 | MEDIUM | `quickstart.md:95` | S-2 第 3 条 premises 以不存在的 `contracts/governance-landing.contract.md#C-25` 作证据指针（契约目录恰 5 文件、无此文件；C-24…C-28 属 `scope-and-handoff.contract.md`；C-25 = FR-025「OSOT 层级」，与「per-surface 编号差异」非同一命题）。源文件 ANOMALY #1。 | `unresolved` · advisory |
| a2-F002 | inconsistency | plan → tasks / implement / review 对守卫清单的读取（按 16 读取将漏 V-17） | LOW | `plan.md:127`（次锚 `:187`） | `V-01…V-16`（`:127`/`:187`）与回填读数「17 validation rules（`V-01…V-17`）」（`:315`）及 data-model 实际 17 行自相矛盾。源文件 ANOMALY #2。 | `unresolved` · advisory |
| a2-F003 | inconsistency | plan → review 的 feature-ref 完整性复核 | LOW | `plan.md:318`；`feature-ref.md:73` | plan 回填称 feature-ref「跨特性边界（10 行）」；实际该表为 7 个数据行（12 个特性 ID，6 个并入 1 行）——与 `plan.md:311`「read from the written files」相悖。源文件 ANOMALY #3。 | `unresolved` · advisory |
| a2-F004 | underspecification | quickstart S-3 #4 → 线后落位运行的登记推进核验 | LOW | `quickstart.md:131` | S-3 第 4 条「落位后核验」的期望是「Feature 123 的 registry 读数推进到落位后的合理状态」——「合理状态」无可判定判据（同节其余三条均给可执行命令或可判定期望）。 | `unresolved` · advisory |
| a2-F005 | ambiguity | none（纯元数据可读性；按传播面规则上限 MEDIUM） | LOW | `plan.md:5` | Input 清单「28 FR / 10 SC / A-01…A-10 / 4 RS / 6 EP」中的「4 RS」在读域四文件内无展开或定义（`grep -n '\bRS\b'` → 恰 1 命中）。若 RS 展开在 requirements / research 内需域外核对（cross-domain）。 | `unresolved` · advisory |
| a2-F006 | duplication | owner 文档 § 5 ↔ feature-ref 声明（review 的映射覆盖复核） | LOW | `feature-ref.md:15` | feature-ref 以「六个接触点（六名 + 七路径）」复述映射封闭集的成员与基数（第二出现面）；`data-model.md:109`/`:84`、`plan.md:35` 均声明不复述成员清单。非 OSOT 三例外 → 漂移向量（A-05 允许增补成员时会失步；未给 owner § 5 锚）。 | `unresolved` · advisory |
| a2-F007 | coverage | plan → review 的制品集完整性判定（集合 owner 语义在域外） | LOW | `plan.md:152`–`:170`（次锚 `:132`–`:133`） | Expected Artifact Set 收录 verification.md（注明「本阶段不创建，但它是本制品集的成员」）却不收录 tasks.md（tasks.md 已实际存在）——成员不对称，域内不可解析为有意裁决（cross-domain 若按设计仅收交付物 + 规格输入可 reject）。 | `unresolved` · advisory |

## 5. a3 — 判定链（第 1 → 2 → 3 轮）

### 5.1 第 1 轮（a3，11 条 → 全部 `resolved`）

- 读域：`contracts/`（5 份 / 28 条款）、`tasks.md`（32 行）、`research.md`
- 验证波（verdict `a3-a1w1`，pass）：3 HIGH 全 confirm；3 MEDIUM 抽检（a3-F004 / F006 / F008）confirm；0 reject / 0 downgrade；1 条记录异常（a3-F004/F005 变异清单证据指针误指文件——主张本体成立、级别不变，见 §7.2-2）。
- 名册（id / severity / category）以 `a3-findings.md` 索引核对；四态与闭合证据取自 `r2-a3-findings.md` §2（本报告的声明输入）。

| ID | Category | propagation_surface | Severity | Location(s) | Summary | 四态 / 闭合证据（第 2 轮复检） |
|---|---|---|---|---|---|---|
| a3-F001 | inconsistency | owner 文档 § 5 映射表 + 守卫断言 + DoD-3 验收 | HIGH | `contracts/mapping.contract.md:11`（C-17）vs `tasks.md:20`（DoD-3） | 映射成员集规模判据互斥：C-17「至少六个」vs DoD-3「只六个」；唯一结构守卫不钉行数 = 6，「覆盖数 = 声明数」可读作恒真式。 | `resolved`：C-17 唯一化为「表体行数 MUST 恰为 6（SC-005『至少六』为下界，恰六时成立；>6 不合法）」+ 守卫义务行数断言与 >6 变异（`mapping.contract.md:11,25`）+ C-21⑤（`contract-test.contract.md:12`）+ T022（`tasks.md:142`）；跨域前提 SC-005（`requirements.md:305`）核对为下界。 |
| a3-F002 | inconsistency | 守卫模块运行时行为 + T024 审计读数 + C-23/FR-023 判定 | HIGH | `contracts/contract-test.contract.md:50` vs `:52`（C-23 `:14`）；审计面 `tasks.md:155` | 测试运行时文件行为判据互斥：tmp_path 复制/删改 vs「不改任何文件 / 无文件写」——两种读法在域内无仲裁文字。 | `resolved`：C-23 重写为「仓库树零写入；唯一允许的写是 pytest `tmp_path`（仓库外临时目录）内副本」+ 守卫义务同口径（`:14,:52`）+ T024 同步（`tasks.md:155`）。新判据的残余缺口另立 r2-a3-F001（已再 resolved，见 §5.2/§5.3）。 |
| a3-F003 | underspecification | 线后 `/speckit.constitution` 落位运行 + owner 文档编号引用形态 | HIGH | `contracts/scope-and-handoff.contract.md:18`（C-28 第 3 项）；关联 `principle-and-owner.contract.md:23`（C-06） | 交接契约第 3 项「不引用编号」前提无条款/守卫强制——若 owner 文档写入编号 `XXV`，第 3 项前提为假且守卫仍绿。 | `resolved`：C-06 增「MUST NOT 以编号引用该原则（含草案编号 `XXV`）」+ 三条判定锚（Rationale 结论句缺席 / 义务标签缺席 / 编号缺席）+ C-28 第 3 项挂靠锚③ + C-21⑥ + T008/T011（`tasks.md:95,98`）；跨域前提（Rationale 句在 `requirements.md:62`、六标签可解析）已核。残余判据精度另立 r2-a3-F004（已再 resolved）与 r3-a3-F002（开放 LOW）。 |
| a3-F004 | underspecification | owner 文档结构 + `test_owner_document_five_sections` | MEDIUM | `contracts/principle-and-owner.contract.md:15`（C-05）；断言面 `contract-test.contract.md:29`；`tasks.md:97` | C-05「仅携带五节」的封闭半句无计划断言/变异——带外第六节不会使任何断言转红。 | `resolved`：C-05 增「『仅携带』半句由 `^## ` 节标题计数恰为 5 强制」+ 守卫节计数断言与变异方向（`:15,:39`）+ C-21①（`contract-test.contract.md:12`）+ T010（`tasks.md:97`）。 |
| a3-F005 | underspecification | owner 文档 + `test_principle_pointer_consistency` | MEDIUM | `contracts/principle-and-owner.contract.md:23`（C-06）；`contract-test.contract.md:12,45` | owner 侧「不转述义务清单」无判定锚——六义务名称及句形未固定为解析文法，守卫变异不含 owner 侧重述。 | `resolved`：C-06 锚② 以草案节 `- **…**：` 解析标签集（恰六条），逐条断言字面不在 owner 文档出现 + 守卫变异方向（复制义务标签）+ T003/T011（`tasks.md:81,98`）；六标签与 C-26 三术语形互为倒置、无字面碰撞。 |
| a3-F006 | underspecification | owner 文档 § 2 + 完整性谓词（运行时台账判定） | MEDIUM | `contracts/ledger-and-classes.contract.md:11`（C-07）、`:12`（C-08） | 台账封闭集的「必填条件 / 语义」层不封闭：source_span / kind / target_span 必填条件未约束、语义列非空未断言。 | `resolved`：C-07 增「语义」「必填条件」两列 MUST 非空；C-08 固定全部五字段必填条件 + 判定集 + 守卫钉值 + T012/T013（`tasks.md:110,111`）。残余（判定集灵敏度、data-model 投影互斥、失败面枚举）另立 r2-a3-F002/F003/F005（均已再 resolved）；残余再立 r3-a3-F001（开放 MEDIUM）。 |
| a3-F007 | inconsistency | SC-006 计数读数（T028/DoD-4）+ owner 文档 § 2/§ 5 | MEDIUM | `contracts/scope-and-handoff.contract.md:12`（C-25）、`mapping.contract.md:13`（C-19）；重列面在 5 契约 | 设计来源例外未点名 `contracts/`，而契约自身重列成员集——按字面落入「其他位置」即自违例。 | `resolved`：C-19 与 C-25 均显式点名 `.specify/specs/123-commission-fidelity/` 下设计制品（含 `contracts/`）属设计来源、不构成运行时第二 owner；跨域前提 SC-006 例外 (iv)（`requirements.md:297`）逐项成员与其一致。 |
| a3-F008 | coverage gap | owner 文档 § 2（运行时台账字段与验收域 `Disposition` 消歧） | MEDIUM | `research.md:99`（C-D2 末句）；无承载 | research 的 MUST（owner 文档 MUST 以「丢弃处置」限定 `disposition`）零契约条款 / 零任务行 / 零测试断言承载。 | `resolved`：C-07 增「`disposition` 行的语义单元格 MUST 含限定语『丢弃处置』（源出 research C-D2）」+ 守卫钉值 + T012（`tasks.md:110`），义务链完整。 |
| a3-F009 | ambiguity | none（负例已钉死判定，无下游继承） | LOW | `contracts/ledger-and-classes.contract.md:12`（C-08） | 「`reason` 在 `kind = renamed` 与 `disposition = excluded-with-reason` 时必填」的「与」字面读作合取（不可满足），意图为析取。 | `resolved`：「与」→「或」（`:12`），与负例语义一致。跨域备注：`requirements.md:192` / `:302` 仍用「与」（只读未改，归 a1 域，见 §6.8）。 |
| a3-F010 | inconsistency | owner 文档 + T029 命名检查（外观级） | LOW | `contracts/principle-and-owner.contract.md:17`–`:18`（C-05）vs `scope-and-handoff.contract.md:13`（C-26） | 两个强制命名形态大小写不一致（`Fidelity Ledger Field Closed Set` vs `Fidelity ledger` 术语形）。 | `resolved`：C-05 § 2/§ 3 标题英文对齐 C-26 术语形（`Fidelity ledger field closed set` / `Load-bearing classes and discriminator`）；域内旧形态零残留。 |
| a3-F011 | inconsistency | implement 期 T030 执行顺序（低风险，相位顺序兜底） | LOW | `tasks.md:170`（T030） | T030 标 `[P]` 且无 `blockedBy`，但其内容消费 T023 运行与 T025 之后的 `--check` 输出。 | `resolved`：T030 改 `[blockedBy: T023,T025]` 并撤 `[P]`；Parallel Opportunities（`tasks.md:197`）同步；validate-tasks 0 warning。 |

### 5.2 第 2 轮（r2-a3，新增 5 条 → 全部 `resolved`）

- 证据：`r2-a3-findings.md`（第 1 轮 11 条全部 `resolved`：必修集 8/8 + LOW 3/3）。
- 验证波（verdict `r2-a3-a2w1`，pass）：1 new HIGH confirm（3 项检查：证据 / 互斥 / 严重级）；3 resolved 抽检（a3-F001/F002/F006）confirm；`anomalies: []`。
- 四态（第 3 轮复检）：5/5 `resolved`。

| ID | Category | propagation_surface | Severity | Location(s) | Summary | 四态 / 闭合证据（第 3 轮复检） |
|---|---|---|---|---|---|---|
| r2-a3-F001 | inconsistency | T024 边界审计读数 + C-23/FR-023 判定 + T004/T023 运行命令形态 | HIGH | `contracts/contract-test.contract.md:14`（C-23）、`:52` vs `:13`（C-22 强制运行）；`tasks.md:82,154,155` | 「仓库树零写入」判据在字面读法下被解释器字节码缓存（`tests/contract/__pycache__/` 实存）违反、又与 C-22 的强制 pytest 运行互斥——两种读法无仲裁文字。 | `resolved`：C-23 改为「测试逻辑零写仓库树」——判据 = ①运行前后两次 `git status --porcelain` 剔除 `?? .pytest_cache/` 行后逐行一致 ∧ ②测试代码静态审计；`__pycache__` / `.pytest_cache` 不计入判据；`PYTHONDONTWRITEBYTECODE=1` / `-p no:cacheprovider` 为可选抑制；tmp_path 副本豁免成文；守卫义务与 T024 同步、T004/T023 增可选抑制。前提复验：`.gitignore:2` 仅忽略 `__pycache__/`；pytest 配置无其它写口。 |
| r2-a3-F002 | inconsistency | data-model 读者（V-05）+ 守卫实现者对正例/负例判读 | MEDIUM | `contracts/ledger-and-classes.contract.md:12`（C-08）vs `data-model.md:39,45` | C-08 的 `target_span` 条件（dropped 禁现）与 data-model 完整性谓词投影（三字段非空为无条件合取项、dropped 仍有具名缺口位）互斥。 | `resolved`：取向 (b)——C-08 恢复「`target_span` 对所有条目恒必填（dropped 时承载台账内具名缺口位）」并挂靠 data-model E-3（`:31,:39,:45` 三方一致）；旧条件化负例撤、正例补具名缺口位；上游前提 FR-007/FR-008（`requirements.md:191-192`）无冲突。取向依据见 repair-r2-gates § Orientation（写面约束 + 记录意图单向支持 b + a1-F003 同以无条件必填为前提）。 |
| r2-a3-F003 | underspecification | 完整性谓词（交付守卫判红能力）+ C-21② + T013 | MEDIUM | `contracts/ledger-and-classes.contract.md:12,39`；`contract-test.contract.md:12`；`tasks.md:111` | 「恰七例」判定集对两个条件分支（renamed ⇒ target_span；excluded-with-reason ⇒ reason）无负例——灵敏度不可证明，且「恰」封闭补例空间。 | `resolved`：判定集改「至少十例」并补 ⑦（renamed 缺 target_span）、⑧（dropped 缺 target_span）、⑨（dropped 缺 disposition）、⑩（dropped + excluded-with-reason 缺 reason）；C-21②/守卫义务/T003/T013 同步；旧「七例 / 恰七」零残留。残余灵敏度另立 r3-a3-F001（开放）。 |
| r2-a3-F004 | underspecification | `test_principle_pointer_consistency` 灵敏度与误报面 | LOW | `contracts/principle-and-owner.contract.md:23`（C-06 锚③） | 锚③ 正则 `\b[IVXLCDM]{1,8}\b` 与语义义务两侧失准：过宽（`ID`/`CLI`/`XML`/`MD` 误命中）、过窄（`xxv` 与 `25` 漏报）。 | `resolved`：锚③ 改三路合取——(a) 全文不含 `XXV`（大小写不敏感）；(b) 名称行无独立 `25`；(c) 候选经白名单 `ID/CLI/XML/MD` 剔除后做罗马结构 fullmatch；误报防护回归样本入守卫义务；T008/T011 同步。残余边界另立 r3-a3-F002（开放）。 |
| r2-a3-F005 | inconsistency | 完整性谓词实现者读法（判定集可仲裁） | LOW | `contracts/ledger-and-classes.contract.md:12`（C-08） | C-08 父句失败面枚举「（缺失必填字段或出现禁止字段）」窄于其判定集（含「越域 kind」）。 | `resolved`：括注改「（缺失必填字段、出现禁止字段或取值越域）」，与判定集第 ③ 例对齐。 |

### 5.3 第 3 轮（r3-a3，新增 2 条 → 开放）

- 证据：`r3-a3-findings.md`；无 C/H → 无验证波义务（口径 owner §5.5）。
- 性质：两条均为被修 loci 上检出的**残余**（非回归）；修复引入的新问题 0 条。

| ID | Category | propagation_surface | Severity | Location(s) | Summary | 四态 / 建议（offer，未自动应用） |
|---|---|---|---|---|---|---|
| r3-a3-F001 | underspecification | 完整性谓词（implement 阶段断言语义）+ C-21② 意图 + owner 文档 § 2 运行时读法 | MEDIUM（开放） | `contracts/ledger-and-classes.contract.md:12,39`；`contract-test.contract.md:12`；`tasks.md:81,111` | C-08 判定集双向灵敏度仍有缺口：(i) 负例侧无「`dropped` 且 `disposition` 取值越域（如验收域值 `resolved`）」样本——不实现 disposition 域检查的谓词可通过全部十一例却把该条目判完整；(ii) 正例侧仅钉一种合法形态——合法 `dropped + deferred`（无 `reason`）与 `carried` 无「判为完整」样本，过严谓词（如 `dropped ⇒ reason`）同样通过全部十一例。 | **开放**。建议：负例集补「`kind = dropped`、`disposition` 越域」；正例集补合法形态样本（`dropped + deferred` 无 `reason`；`carried`；`renamed + reason`），或改述为「至少覆盖上述分支（两侧样本各负其责）」。 |
| r3-a3-F002 | underspecification | `test_principle_pointer_consistency` 误报 / 漏报面；C-28 第 3 项前提的机械强制面 | LOW（开放） | `contracts/principle-and-owner.contract.md:23,39`；`tasks.md:95,98`；前提面 `scope-and-handoff.contract.md:18` | 锚③ 残余精度边界：(i) 白名单为封闭枚举而同形缩写是开放集（`CI`/`CD`/`CM`/`DV` 通过罗马结构 fullmatch 且不在白名单 → 合规行误红）；(ii) 「独立词元」边界语义未固定（CJK 相邻：`原则25` / `原则XXIV` 不被捕获；数字 lookaround 读法则会捕获——同一契约两种可判读结果）；(iii) 「原则 25」变异样本未钉所在行形态。 | **开放**。建议：白名单扩为含 `CI`/`CD`/`CM`/`DC`/`DV` 等（或改「原则/Principle 邻域内」范围收窄）；(b)(c) 边界形态钉死（如 `(?<![0-9A-Za-z])25(?![0-9A-Za-z])`，并显式规定 CJK 相邻是否计入「独立」）；变异样本所在行形态写死（名称行内）。 |

## 6. 跨轮聚合读数

### 6.1 Coverage Summary

- **a1 域**：FR 28 / SC 10 / 验收场景 17 / Edge Cases 9 / Assumptions 10 / RS 4 / EP 6；FR → SC/场景承运 **24/28 = 85.7%**（FR-009/010 仅 IST；FR-026/028 无承载 → a1-F006）；SC → FR 10/10 无无主 SC。
- **a2 域**：FR ↔ C **28/28**（6+10+3+4+5 互斥连续，无重复）；SC → 证据面 10/10 非空；V 规则 17 行 ↔ 18 个 `::test_*` 函数；接触点 **7/7** 路径在位；占位符扫描 0。
- **a3 域（第 3 轮全量复跑读数，最新）**：`validate-tasks.py` → `PASS — 0 error(s), 0 warning(s)`（32 行）；`account-clause-coverage.py` → `status: ok`（`[fr-uncovered] pass (0)`；`[clause-uncovered] pass (785)` 基线内；`[coverage-baseline-delta] pass (0)`；`[clause-unparsable] fail (111)` 为全仓既有类）；结构计数：条款 28 / 任务 32 / 绿点认领 28（每条款恰一次）/ 测试函数 18 / Expected Artifact 17/17。

### 6.2 清单问责（H pass，来自 a1）

- unchecked `[Gap]` 2 + unraised 0 + undispositioned 0（净欠账 0）：`CHK008 disposition: raised-as-finding a1-F003`、`CHK009 disposition: raised-as-finding a1-F004`；质量清单 39 项在盘（`checklists/requirements-quality-2026-12-10.md`）。

### 6.3 Feature Linkage Summary

| 检查 | 读数 |
|---|---|
| ID / Name 一致性（requirements:15–16 ↔ features.md:132 ↔ 详情:3–4） | 一致：`123` / `Commission Fidelity（委托保真）` |
| Status 一致性（features.md:132 ↔ 详情:6） | 一致：`Planned` |
| Spec Path / Details 链接 | 在位，指向存在的文件 |
| 阶段记账（最新阶段 = checklist） | 缺记账 → a1-F007（`unresolved` · advisory） |

### 6.4 Constitution Alignment

- 本阶段 **0 CRITICAL**，无宪法冲突发现。a1：宪法文本不在其读域，域内边界句自述无违反（XV / XXII / XIV / IX / XI 均给出判定方式）；a2：宪法未裁决（cross-domain），plan 侧声明自洽（24 原则 I–XXIV、IV 为 Partial 且有 Complexity Tracking 行）；a3：契约引用的五条原则（IV Test-First / VII template-only / XI 两顶帽子 / XIV 测试钉值 / XXI pytest-module 排除）逐一对上 live 宪法，未发现域内实质冲突（曾记的 XIV 例外集边界文字欠指定随 a3-F007 resolved 闭合）。

### 6.5 Unmapped Tasks

- a1/a2 域外（任务层归 a3 链）；a3 第 3 轮读数：T001–T032 共 32 行、28 绿点认领、0 dangling；T001/T002（Setup）与 T026（registry 同步）为证据/登记职责，非覆盖缺口。域内无新增无主任务。

### 6.6 Systemic Observations（聚合，不抬高任何单行 severity）

- **簇 1（a1）**：台账完整性谓词——单字段语义写得细，字段 × kind 的组合矩阵与值语义未闭合（F002/F003/F004）。
- **簇 2（a1）**：借用式判别规则的对象匹配——一条规则为一类对象写成、被另一类对象按名称借用（F009/F010/F015）。
- **簇 3（a1）**：双向义务、单向判据（F005）。
- **a2**：SO-1 回填计数应作「待复算声明」（F002/F003 为实例）；SO-2 接触点集合三种措辞收敛于同一 7 路径集。
- **a3**：F004–F007 共享「语义锚 + 计划函数名」薄弱面；第 3 轮残余 r3-a3-F001/F002 同属「判定集 / 判据边界灵敏度」族——修复已将其压缩至 M/L，未再抬级。

### 6.7 验证波台账（verdict 应用）

| verdict 文件 | stage_attempt | verdict | 检查构成 | 读数 | 异常 |
|---|---|---|---|---|---|
| `123-commission-fidelity-analyze-a3-a1w1.verdict.json` | 1 | pass | 6 项：a3-F001/F002/F003（HIGH，confirm）+ a3-F004/F006/F008（MEDIUM 抽检，confirm） | `high_verified 3 / high_confirmed 3 / rejected 0 / downgraded 0`；`medium_spot_checked 3 / confirmed 3`；downgrade 率 0 | 1 条：a3-F004/F005 变异清单证据指针误指文件（主张本体成立、级别不变） |
| `123-commission-fidelity-analyze-r2-a3-a2w1.verdict.json` | 2 | pass | 6 项：r2-a3-F001/a/b/c（1 HIGH 三面 confirm）+ resolved 抽检 a3-F001/F002/F006（confirm） | `new_high_verified 1 / new_high_confirmed 1 / rejected 0 / downgraded 0`；`resolved_spot_checked 3 / resolved_confirmed 3`；downgrade 率 0 | 0 |
| （第 3 轮） | 3 | 无波 | 无 C/H → 口径 owner §5.5 免验证 | — | — |

**Validator evidence boundaries（按口径 §5.5 承载）**：

- a3-F001：互斥主结论仅依赖 `mapping.contract.md:11` 与 `tasks.md:20` 两处逐字文本；「T022/Phase 6 恰六行」为合理读法而非逐字。
- a3-F002：`:50`「不是对生产树的红声明」不构成对 `:52` 文件范围的全句豁免；域内无仲裁文字（后经 `6dbaa2290` 补齐、r2 确认）。
- a3-F003：「写入编号则前提为假」为条件性断言、域内不可实证；可确认的是判定面缺失（后经修复补齐）。
- a3-F004：其 artifact 所引 `contract-test.contract.md:39` 不成立（实为 `principle-and-owner.contract.md:39`）；主张本体不受影响。
- a3-F006：「C-07 内含写作义务」为真；所指为断言面缺口而非条款文本缺失。
- a3-F008：断言链断链为本行主张本体，未发现反证。
- r2-a3-F001：全仓 `PYTHONDONTWRITEBYTECODE=1` 仅见于他测试为子进程构造的 env，不作用于唯一入口的主 pytest 进程；`.pytest_cache` 旁证不影响主证据。

### 6.8 Cross-domain notes（未作域内新判定，原样携带）

- `data-model.md:122`（V-05「三条负例与一条正例」）现窄于 C-08 的「至少十例 + 一例」——a2 读域只读，留 a2 域下轮增量核验（r2/r3 §5）。
- `requirements.md:192`（FR-008）保留「与」合取字面，C-08 已用「或」；负例集与判定语义一致——归 a1 域（r3 §5）。
- SC-008 在 a3 域仍无锚点——归持有 requirements / plan 的域处理（r2/r3 §5）。
- `research.md:79`（R-06）原型读数为 plan 期 dated record，不构成规范性冲突（r3 §5）。

## 7. 限制、既有异常与下一步

### 7.1 限制（披露）

- 第 2/3 轮为**增量复检**（a3 域全量重读 + a1/a2 按哈希复用；复用协议见 §2）；第 1 轮为全严重级首轮。
- a1 检测路径为 direct read（源文件标记：subagent unavailable）；无 C/H，故验证波义务不发生。
- 第 2/3 轮遗留的 cross-domain 备注（data-model / requirements / SC-008）见 §6.8——写出面约束，修复轮未触碰这些读域。
- 保留的跨域不确定性：a2-F007 的 Expected Artifact Set 设计语义（域外 owner）；a1-F018 是否属「模板规定的重复」（acceptance-hardening.md 域外）。

### 7.2 输入记录中的既有异常（已披露 / 已处置；不改变归并结论）

1. **a2 的 3 条 ANOMALY**（源文件 `## 异常（fast-fail）`）：`quickstart.md:95` 死指针（= a2-F001）、`plan.md:127/:187` 的 V-16/V-17 自相矛盾（= a2-F002）、`plan.md:318` 行数不符（= a2-F003）。只读约束下未就地修，转 finding 记录（四态 `unresolved` · advisory）。
2. **verdict `a3-a1w1` 的 1 条异常**（a3-F004/F005 变异清单证据指针误指文件）：主张本体成立、级别不变；两条已随后续修复与复检 `resolved`。
3. **r2-a3 的 2 条 ANOMALY**（C-23 字面互斥；C-08 vs data-model 谓词互斥）：经修复 `3bc59e034` 裁定闭合——r3 §6 逐字：「F002 取向 (b) 经 data-model E-3 与 FR-007/FR-008 前提核验成立（无上游冲突）；F001 以缓存路径豁免 + porcelain 相对判据闭合，经 .gitignore 与 pytest 配置核验可满足。」

### 7.3 下一步（建议，未自动应用——口径 owner §9）

- 开放 2 条（M/L）：按 `r3-a3-findings.md` §3 的 recommendation 在 implement 前顺手闭合——r3-a3-F001（C-08 判定集补负例与合法正例样本）；r3-a3-F002（锚③ 白名单 / 词元边界钉死）。
- a1/a2 的 23 条 MEDIUM/LOW 作为建议随阶段携带（不阻断 implement）。
- §6.8 的 cross-domain 备注由对应域 owner 处置。

## 8. 只读证明

- 唯一写面 = 本文件；本次归并仅新增本文件，未修改任何输入、未提交、未 push。
- `git status --porcelain` 读数：`?? …/merged-report.md`（本文件）与 `?? …/r3-a3-findings.md`（第 3 轮检测包产物，mtime 13:50、早于本归并，归并未触碰；其未提交状态属回环既有状态，由编排层的阶段收口处置）。
- 输入 4 份 findings 未修改（sha256 现场复算：a1-findings `007067cf…102c91`、a2-findings `f040cb7b…55b2fa`、r2-a3-findings `cabdc20e88a08012…dc617d`、r3-a3-findings `ea26b4d4e2e263a6…6bef0e`）；2 份 verdict 位于 `wp/`，未动。

## 9. Metrics

- **发现总量**：44（a1 19 / a2 7 / a3 第 1 轮 11 / 第 2 轮 5 / 第 3 轮 2）；级别 C 0 / H 4 / M 23 / L 17。
- **四态**：`resolved` 16 · `partially-resolved` 0 · `unresolved` 26（standing advisory）· `invalidated-by-change` 0 · 开放 2。
- **验证波**：2 波 / 均 pass；C/H 送验 4 → confirm 4 / downgrade 0 / reject 0（downgrade 率 **0/4**）；resolved 抽检 3/3 confirm；MEDIUM 抽检 3/3 confirm。
- **门读数**：新增 CRITICAL/HIGH = 0；前轮 C/H unresolved = 0 → **门判定通过**。
- **覆盖**：FR 28 / SC 10；FR 承运 24/28（85.7%）；FR↔C 28/28；接触点 7/7；条款 28 / 任务 32 / 绿点 28 / 测试函数 18。
- **复用**：11 文件哈希现场核验一致（§2）+ a3 域 7 文件与 r3 登记一致。
- **清单欠账**：0（2 个 `[Gap]` 全部 raised）。
