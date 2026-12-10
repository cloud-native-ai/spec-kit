# Analyze · 123-commission-fidelity · 第 1 轮有界包 `analyze-a1` 发现报告

- **Run**: `r20261210T040000Z-123a` / stage `analyze` / package `analyze-a1`
- **口径 owner**: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- **读域**（判定依据仅限）: `requirements.md` / `checklists/` / `.specify/features.md`（123 行）/ `.specify/features/123-commission-fidelity.md`
- **写面**: 本文件（唯一；未修改任何其他文件、未提交、未派发子代理）
- **检测路径标记**: 全部发现为 `(detected: direct read, subagent unavailable)`——本包按派发约束不派发子代理，故口径的同作者委派波与 C/H 验证波均未在本包内执行（见 §10）
- **异常行**: 未发现异常

## 0. 执行摘要

19 条发现：**CRITICAL 0 / HIGH 0 / MEDIUM 14 / LOW 5**。分类计数：歧义 5、欠指定 7、不一致 4、
覆盖缺口 1、特性链接 1、重复 1。特别关注五项裁定见 §1：指针关系未触达 CRITICAL 入口（原则草案 0 表行、
0 字段名）；28↔32 任务可追溯为 cross-domain，域内 28 FR ↔ C-01…C-28 计数自洽；台账封闭集的
组合闭包存在三条 MEDIUM；映射封闭集边界见 a1-F008/F009/F015；宪法交接契约四项在 FR-028 内逐项可定位，
无域内缺陷。H 清单责任计数：unchecked [Gap] 2 + unraised 0 + undispositioned 0。

## 1. 特别关注面裁定（派发点名）

1. **原则草案与 owner 指针关系（字段表复述 = CRITICAL 触发）— 未触发。**
   证据（可复算）：`sed -n '46,62p' requirements.md | grep -c '^|'` = **0**；同片段内
   `source_span|target_span|kind|disposition|reason` 字段名命中 = **0**；委托句在 :60
   （「完整纪律…由 `shared/definitions/commission-fidelity-definitions.md` 拥有」）。
   草案内联的是三值/三值取值名（`carried/renamed/dropped`；`deferred/excluded-with-reason/asked`，:56），
   非五字段表；该并存已由 clarify Q/A 裁定（:332、A-04 :250），且满足 SC-006 判别规则条件 (c)
   （让渡唯一来源，:297）。→ 不构成 CRITICAL。
2. **28 条款与 32 任务可追溯 — cross-domain。** `tasks.md`、`coverage-accounting.txt` 均不在读域；
   域内仅能确认计数自洽：28 FR（`grep -c '^- \*\*FR-'` = 28）↔ 契约 C-01…C-28（详情 :35）↔
   声称 "claimed 28 / FR 28/28 / uncovered-beyond-baseline 0"（features.md:132、详情 :36）。
   任务级映射验证须由持有 tasks.md 的包执行。
3. **台账字段封闭集完全性 — 三条 MEDIUM**：a1-F002（disposition 组合语义）、a1-F003（reason 可现性 +
   无条件必填字段集未声明）、a1-F004（三值语义未要求定义）。
4. **映射封闭集（声明 vs 接线）边界 —** A-03 边界本身可判定（SC-007 变更集交集 + SC-005 行解析，
   :249/:339）；残留三条：a1-F008（成员资格判据）、a1-F009（FR-019 计数规则错对象）、a1-F015（覆盖率分母）。
5. **宪法交接契约可判定性 — 无域内缺陷。** FR-028（:224）四项（入参 / 回指 / 不回写 / 非编号预留）
   逐项可定位，判据 = 收尾报告与状态脊披露可定位；宪法文本与 `/speckit.constitution` 落位行为属
   cross-domain，见 §10。

## 2. Findings

| ID | Sev | Category | Artifact (path:line) | Statement | Evidence (可复算) | Propagation surface |
|----|-----|----------|----------------------|-----------|--------------------|---------------------|
| a1-F001 | MEDIUM | inconsistency | `requirements.md:307`（SC-007）；对照 `:298`（度量口径）、`:308`（SC-008） | SC-007 括注的结构不变量写作「**⑧**与④逐字节一致」，而允许差异集只枚举 ①–⑥；⑧ 是无定义成员的悬空引用。 | `grep -n '⑧' requirements.md` → 仅 :307 一处；`⑤与④` 见 :298，`④与⑤` 见 :308；`:298` 的 ①–⑥ 枚举不含 ⑦/⑧。**域内 CHK036 命中。** | 计划 → 任务/实现的 SC-007 包含性校验（tasks/implement 按 SC-007 文本编码读数） |
| a1-F002 | MEDIUM | ambiguity | `requirements.md:192`（FR-008）；对照 `:112`（US2-2）、`:302`（SC-002） | `disposition` 对 `kind ≠ dropped` 的条目是「允许但不要求」还是「禁止出现」，需求未闭合：FR-008 只说「仅在 kind = dropped 时必填」，而 US2-2/SC-002 把「对 carried 填 disposition」列为不完整负例（预设禁止）。 | FR-008 义务句 :192 与 :112、:302 的负例清单并置可判；文中无「MUST NOT 出现在 kind≠dropped」类句子。**域内 CHK007 命中。** | owner 文档 § 台账字段封闭集；契约测试 FR-021 ② 负例断言 |
| a1-F003 | MEDIUM | underspecification | `requirements.md:192`（FR-008）、`:191`（FR-007）、`:302`（SC-002） | 完整性谓词的必填条件集不封闭：(a) `reason` 在 `carried` / `dropped+deferred` / `dropped+asked` 三情形下允许/可选/禁止未定义；(b) `source_span` / `kind` / `target_span` 的无条件必填性从未声明，而 FR-008 的通用句「不满足必填条件的条目判为不完整」以之为前提。 | FR-008 :192 只给定 `reason` 两个必填情形与 `disposition` 一个必填情形；FR-007 :191 只要求「逐字段给出语义」，未含必填性；负例清单 :302 仅三条。**[Gap] CHK008、CHK010 命中。** | owner 文档 § 台账字段封闭集；契约测试 ② 与负例列表 |
| a1-F004 | MEDIUM | underspecification | `requirements.md:192`（FR-008）、`:191`（FR-007） | `deferred` / `excluded-with-reason` / `asked` 三值的**语义**未被要求定义（FR-007 只要求字段语义、FR-008 只给取值域），两名评审者对同一条目可能归类不同。 | 全文无三值语义句；`grep -c '^- \*\*FR-'` = 28 且 FR-007/008 原文可逐句核对。**[Gap] CHK009 命中。** | owner 文档 § 台账字段封闭集；台账判定跨评审一致性 |
| a1-F005 | MEDIUM | underspecification | `requirements.md:187`（FR-006）、`:214`（FR-021⑥） | FR-006 的反向义务「owner 文档 MUST NOT 以转述义务清单取代原则文本」缺少机械锚：判据句称「上述两项在**原则草案节内**可机械判定」，但第二项判定面在 owner 文档；FR-021 六类断言的 ⑥ 又只括注原则侧检查（原则含指针、不含字段表），反向义务无断言类承接。 | FR-006 :187 判据句与义务句并置可判；FR-021 :214 ⑥ 括注单向；六类断言清单内无 owner 侧检查。**域内 CHK001/CHK003 命中。** | owner 文档（反取代义务）；契约测试 FR-021 ⑥ 范围 |
| a1-F006 | MEDIUM | coverage gap | `requirements.md:107`（US2 IST）、`:269`（不占 RS 行段）、`:301`–`:310`（SC 承载清单）；`checklists/requirements.md:28` | FR-009 / FR-010 仅由 US2 Independent Test 承载列表点名，无任何 Acceptance Scenario 或 SC 承载；FR-026 / FR-028 无任何场景、SC、IST 或 RS 承载。与 checklist「每条 FR…被至少一个 Acceptance Scenario 或 SC 承载」的全覆盖声明矛盾。 | `grep -n 'FR-009\|FR-010\|FR-026\|FR-028' requirements.md`：FR-009/010 命中 :107/:166/:167/:193/:194/:266/:340，均非场景或 SC 承载；FR-026 仅 :222/:269；FR-028 仅 :9/:224/:248/:269/:342。SC 承载清单（:301–:310）无此四者。**域内 CHK038 命中。** | 契约测试断言选择；implement 阶段 FR→证据映射 |
| a1-F007 | MEDIUM | feature linkage | `.specify/features.md:132`；`.specify/features/123-commission-fidelity.md:6–8,69–74`；`checklists/requirements-quality-2026-12-10.md:4` | 最新已到达阶段为 checklist（清单文件 Created 2026-12-10、39 项在盘），但特性索引 123 行与详情文件均无 checklist 阶段记账：行内无 checklist 字样，Status Tracking 止于 tasks 四行，Last Updated 写「tasks 完成」。状态 Planned 与阶段记录两事分判后，阶段记录缺失。 | `sed -n '132p' .specify/features.md \| grep -c checklist` = 0；详情 `grep -c checklist` = 1（仅 :62 的 Related Files 链接，requirements 阶段清单）；`sed -n '69,74p' 详情` 仅 requirements/clarify/plan/tasks 四行。记账义务 owner（feature-integration.md § Core Protocol）在读域外，标记 cross-domain 惯例参照。 | 特性注册表消费面（`/speckit.status`、路线图与阶段报告） |
| a1-F008 | MEDIUM | ambiguity | `requirements.md:207`（FR-017）、`:251`（A-05）、`:305`（SC-005） | 接触点「封闭集」的成员资格判据缺失：FR-017 以「至少覆盖」六点名项定义，A-05 允许 plan/implement 增补但未给判入/判出谓词；六项之外（如 thinking 摘要）是否属集内不可一致判定。 | FR-017 :207 措辞「封闭集，至少覆盖」；A-05 :251 只有增补程序、无成员判据；SC-005 :305 以声明集为读。**域内 CHK023 命中。** | owner 文档 § 适用面映射；契约测试 FR-021 ⑤ |
| a1-F009 | MEDIUM | inconsistency | `requirements.md:209`（FR-019）、`:297`（度量口径判别规则） | FR-019 的判据「全仓定义性正文计数 = 1（按度量口径的例外集）」借用了例外集，但「规范性定义正文」判别规则 (a)–(c) 的标题与正文明确只写给**台账字段封闭集**（SC-006），未声明如何适用于映射成员集；映射「恰一个 owner」的义务因此无成文判别器。 | :297 规则标题「「台账字段封闭集的规范性定义正文」判别规则与允许例外集（SC-006）」；FR-019 :209 只引用「例外集」三字。**域内 CHK034 命中。** | owner 文档 § 适用面映射；SC-006 式计数读数 |
| a1-F010 | MEDIUM | underspecification | `requirements.md:297`（例外集 (iv)） | SC-006 例外集 (iv) 的类别描述是「本特性自身的规格与设计制品」，但枚举只含 requirements/plan/tasks/contracts/checklists；同目录另有 data-model.md / research.md / quickstart.md / feature-ref.md，其能否命中规则 (b)（规范语气自给成员枚举）系于内容，例外集枚举未闭合。 | 枚举文本 :297 与目录文件清单（ls）比对；规则 (b)/(c) 文本 :297。**域内 CHK037 命中；文件内容 cross-domain。** | SC-006 检索读数（若计数 > 1 则支撑判据失效） |
| a1-F011 | MEDIUM | ambiguity | `requirements.md:57`（原则草案·要件四类）、`:195`（FR-011） | 判别问句「删掉它，交付物会不会变？」中「交付物」的指代未定（转述工件本身，还是据转述行动的最终产物）；不同指代会改变四类要件的归类结果。 | 原则 :57 与 FR-011 :195 均只出现「交付物」一词，无定义句。**域内 CHK014 命中。** | owner 文档 § 要件四类判别程序；契约测试 FR-021 ③ |
| a1-F012 | MEDIUM | ambiguity | `requirements.md:75`（边界·XXII）、对照 `:193`（FR-009 台账落点） | XXII 边界句以「本线不新增锚点 / 检查点定义文件」「owner 文档不定义检查点工件」为判定，但「检查点工件」无定义；台账（转述随附、回译前核对）可被读作检查点系统，边界判定留有争议口。 | :75 判定句与 :193 台账定义的并置；全文无「检查点工件」定义句（grep 可核）。**域内 CHK033 命中。** | owner 文档内容边界；边界句的评审判定 |
| a1-F013 | MEDIUM | underspecification | `requirements.md:166`（Edge Cases·原文不可得）、`:193`–`:194`（FR-009/FR-010） | 原文不可得时「视为重建不出、缺口进台账」，但此时台账条目 `source_span` 以何种形态落值未定义；FR-009 的排序规则（按 `source_span` 在原文中的出现序）在无原文时同样失据。:167 只覆盖「锚点不可定位」并给出具名理由形态，未覆盖「原文整体不可得」。 | Edge Case :166 与 :167 相邻对照；FR-009 :193 排序句。**域内 CHK012 命中。** | owner 文档 § 规范载体/台账；边界情形处置 |
| a1-F014 | MEDIUM | underspecification | `requirements.md:202`（FR-015）、`:193`（FR-009） | 回译发现的缺口「MUST 进入台账」，但：(a) 该条目应取 kind 何值（缺口是审计发现，非转述处置记录）；(b) 台账在转述时落于载体、回译发生在行动前，回写时点与落点衔接未规定。 | :202 与 :193 并置；全文无「回译缺口 → kind」映射句。**域内 CHK020 命中。** | owner 文档 § 回译程序；台账落点规则 |
| a1-F015 | LOW | underspecification | `requirements.md:305`（SC-005） | 「覆盖数 = 声明数（无遗漏、无幽灵项）」的分母「声明数」未与被解析的映射表独立定义，解析即声明时可退化为恒等式；六点下限（:207）部分抵消，但等式本身仍有自证面。 | :305 判据句；FR-017 :207 的六点下限并置。**域内 CHK027 命中。** | SC-005 解析读数 |
| a1-F016 | LOW | inconsistency | `requirements.md:79` | 「**四个**既有特性」实列五个 ID（`051`/`052`/`113`/`122`/`109`）与五项能力（输出可理解性/异常分流/接口分类/通道维度/提示遵从度评价）。 | :79 单行内数得 5 个反引号 ID、5 个能力名词。 | 无（计数标签，语义可自恢复）→ none |
| a1-F017 | LOW | ambiguity | `requirements.md:220`（FR-024）、`:298`（SC-007 允许集①） | FR-024 写「MUST NOT 新建目录（除…与 spec 目录）」，字面可读作禁止 spec 子树内新子目录（本包写面 `test-evidence/analyze/` 即属此形）；SC-007 ① 以子树路径集放行。FR-024 以 SC-007 为可复算判据（:220），判据侧可解，但义务句与判据的读法张力未声明。 | :220 与 :298 并置；`:220`「可复算判据：变更集的允许集判定成立（SC-007）」。 | 实现阶段变更集自检（按 FR-024 字面读时） |
| a1-F018 | LOW | duplication | `requirements.md:260`、`:273` | RS / EP 两节节头内联复述外部 owner 的封闭域（`Form`：in-scope/signed-contract/user-waived；`Status`：verified/unverified/falsified；`Decision` 仅在 falsified 必填），非机械再生成、非测试钉值、非日期化记录三类合法重复之一；owner 变更时存在漂移面。若 acceptance-hardening.md 自身规定该节头逐字格式，则应按「模板规定的重复」降级为不成文。 | :260、:273 原文；owner 文件在读域外（cross-domain）。 | 无直接下游 → none |
| a1-F019 | LOW | inconsistency | `checklists/requirements.md:21`；对照 `requirements.md` US1–US5 | requirements 阶段清单声称「5 个用户故事共 **15** 条 Given/When/Then」，实际为 **17** 条（US1 4 + US2 4 + US3 3 + US4 3 + US5 3）。 | `grep -o '\*\*Given\*\*' requirements.md \| wc -l` = **17**；逐节行号 US1 :94–97、US2 :111–114、US3 :128–130、US4 :144–146、US5 :160–162。 | 无 → none |

## 3. H 清单责任（checklist accountability）

- 要求目录下清单 2 份：`checklists/requirements.md`（全部 `[x]`，无未勾 `[Gap]`）；
  `checklists/requirements-quality-2026-12-10.md`（39 项全部未勾，恰 2 项带 `[Gap]` 标签）。
- 计数：**unchecked [Gap] 2 + unraised 0 + undispositioned 0 = 2 ✔**
- `CHK008 disposition: raised-as-finding a1-F003`
- `CHK009 disposition: raised-as-finding a1-F004`

清单 Notes 点名的 13 个优先项处置（非 [Gap] 者无强制，仍逐项交代）：

| CHK | 处置 |
|-----|------|
| CHK003 | raised-as-finding a1-F005 |
| CHK008 | raised-as-finding a1-F003 |
| CHK009 | raised-as-finding a1-F004 |
| CHK012 | raised-as-finding a1-F013 |
| CHK013 | covered-by requirements.md:195（FR-011 已要求四类「成员与成员判据」，内容按设计让渡 owner） |
| CHK014 | raised-as-finding a1-F011 |
| CHK020 | raised-as-finding a1-F014 |
| CHK023 | raised-as-finding a1-F008 |
| CHK027 | raised-as-finding a1-F015 |
| CHK033 | raised-as-finding a1-F012 |
| CHK034 | raised-as-finding a1-F009 |
| CHK036 | raised-as-finding a1-F001 |
| CHK037 | raised-as-finding a1-F010 |

## 4. Coverage Summary

- FR 28（连续 FR-001…028，`grep -c` = 28）；SC 10（连续 SC-001…010）；验收场景 17；Edge Cases 9；
  Assumptions 10；RS 行 4；EP 6（:262–:282）。
- **FR → SC/场景承载**：21 条 FR 出现在 SC「承载」清单（:301–:310 并集），加场景点名后共 **24/28**
  （85.7%）有 SC 或场景承运；**FR-009、FR-010（仅 IST）、FR-026、FR-028（无任何承运）** = a1-F006。
- SC → FR 反向：10/10 SC 均标注 ≥2 条 FR，无无主 SC。
- 单行者抽样（no-C/H 地板）：本包无 C/H，按口径应收「每个单任务行承载的需求」样本——该样本在
  tasks.md（读域外），标记 cross-domain；域内以**全量**三角枚举替代：28 FR × 10 SC × 17 场景 × 5 IST 全查。
- 覆盖记账脚本（account-clause-coverage.py）未运行：其输入含 tasks/contracts（读域外）→ cross-domain，
  域内以 features.md:132 / 详情 :36 的「claimed 28 / FR 28/28 / uncovered 0」声称并置，未被域内证据反驳。

## 5. Feature Linkage Summary

| 检查 | 读数 |
|------|------|
| ID / Name 一致性（requirements:15–16 ↔ features.md:132 ↔ 详情:3–4） | 一致：123 / Commission Fidelity（委托保真） |
| Status 一致性（features.md:132 ↔ 详情:6） | 一致：Planned（requirements 阶段读数 Draft 为日期化陈述 :29） |
| Spec Path / Details 链接（features.md:132） | 指向 :132 行内路径与详情文件，均存在 |
| 阶段记账（最新阶段 = checklist） | **缺记账** → a1-F007 |
| 绑定置信度 | 高（requirements § Related Feature :18–31 的裁定表与 clarify 复扫 :343 一致；候选 051/052/113/122/109/005 + 038/053/062/073/074/120 无范围冲突） |

## 6. Constitution Alignment

- 宪法文本 **不在读域** → 宪法冲突检查（pass D）仅能通过域内自述判定：requirements :72–:80 对
  XV / XXII / XIV / IX / XI 的边界句均给出「判定方式」，域内未见违反其自述约束的文本；
  **未发现域内可判定的宪法冲突，无 CRITICAL**。
- 潜在 XIV 卫生项 = a1-F018（LOW，cross-domain：若模板规定节头格式则不成文）。
- 原则未落位状态在全部域内产物一致（「待落位」；无「已生效/已落位」宣称）→ FR-028 前半句未见违反。

## 7. Unmapped Tasks

- 任务级（tasks.md 的 32 行、28/28 绿点认领、8 相位）**读域外**，本包不作判定；
  域内登记的特性行/详情声称（32 任务、claimed 28、零 uncovered）彼此一致，未见域内矛盾。
- 域内可判的 FR 无主承运问题见 a1-F006（SC/场景层，而非任务层）。

## 8. Systemic Observations

- **簇 1（边界对象的组合闭包）**：a1-F002 / F003 / F004 同指台账完整性谓词——单字段语义写得细，
  字段×kind 的组合矩阵与值语义未闭合。聚合观察，不提级。
- **簇 2（借用式判别规则的对象匹配）**：a1-F009 / F010 / F015 同指「一条规则为一类对象写成，
  被另一类对象按名称借用」的形态；建议 owner 文档把判别规则改写为按对象参数化的通用句。
- **簇 3（指针关系的单向化）**：a1-F005 是「双向义务、单向判据」的唯一实例，但与簇 1/2 同属
  「可判定机器只覆盖了一半方向」的模式。
- **正向观察（非发现）**：28/28 FR 各带「可复算判据」、10/10 SC 各带证据指针、度量口径把
  baseline/变更集/扫描范围/例外集集中成唯一 owner 句——本报告多数 MEDIUM 属二阶细化，
  不涉基线功能不可完成。
- **落位依赖注记（非发现，cross-domain）**：落位后 SC-006 计数 = 1 依赖草案委托句（:60）在线后
  `/speckit.constitution` 中存续；交接入参为逐字文本（:224），落位运行行为在读域外，记录备查。

## 9. Metrics

| 指标 | 读数 |
|------|------|
| Total FRs / SCs / Scenarios / Edge cases | 28 / 10 / 17 / 9 |
| Findings total | 19（C 0 / H 0 / M 14 / L 5） |
| ambiguity / underspecification / inconsistency / coverage / feature / duplication | 5 / 7 / 4 / 1 / 1 / 1 |
| FR 承运率（SC 或场景） | 24/28 = 85.7% |
| Feature linkage | ID/Name/Status/Path 全一致；阶段记账缺口 1 |
| H 清单责任 | unchecked [Gap] 2；raised 2；undispositioned 0 |
| Validation wave | 未执行（本包禁派子代理；且无 C/H 行需要验证波） |
| 证据复核命令 | 见 §11 |

## 10. 限制与未跑步骤（披露）

1. **同作者委派 / 验证波**：口径要求同作者检测须委派新上下文；本包受派发约束「不派发子代理」，
   以 direct-read 标记替代，验证波留给编排层（本包无 C/H，按口径 MEDIUM/LOW 免验证）。
2. **pass I（Decision Tensions）**：判定对象为 `plan.md`，读域外 → 未跑，cross-domain。
3. **覆盖记账脚本**：输入含 tasks/contracts，读域外 → 未跑，cross-domain。
4. **宪法文本 / feature-integration 记账义务 / acceptance-hardening 节头格式 / 接触点文件内容 /
   data-model 等设计制品内容**：均读域外；相关条目已在行内标 cross-domain 并限定证据边界。
5. **域外未读亦未引用**：tasks.md、plan.md、research.md、data-model.md、quickstart.md、
   feature-ref.md、contracts/、test-evidence 其余文件、派发简报原文（FR-001 逐字性未能域内复核，
   证据指针 `test-evidence/verbatim-check.txt` 存在，未读其内容）。

## 11. 证据复核命令（本包实际执行）

```bash
grep -c '^- \*\*FR-' requirements.md                  # 28
grep -c '^- \*\*SC-[0-9]\{3\}\*\*' requirements.md     # 10
grep -o '\*\*Given\*\*' requirements.md | wc -l       # 17
sed -n '46,62p' requirements.md | grep -c '^|'        # 0（原则节表行）
sed -n '46,62p' requirements.md | grep -c 'source_span\|target_span\|`kind`\|`disposition`\|`reason`'  # 0
grep -n '⑧' requirements.md                           # 仅 :307
grep -n '⑤与④\|④与⑤' requirements.md                  # :298 / :308
grep -c '^- \[ \] CHK' checklists/requirements-quality-2026-12-10.md   # 39
grep -n '\[Gap' checklists/requirements-quality-2026-12-10.md          # CHK008 / CHK009（+Notes :77）
grep -c 'Req §' checklists/requirements-quality-2026-12-10.md          # 39
grep -n '四个既有特性' requirements.md                 # :79
grep -n '15 条 Given' checklists/requirements.md       # :21
sed -n '132p' .specify/features.md | grep -o checklist | wc -l         # 0
sed -n '69,74p' .specify/features/123-commission-fidelity.md | grep -o '^| 2026-12-10 | [a-z]*'  # 4 行，无 checklist
```

**异常行: 未发现异常**
