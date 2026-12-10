# Analyze Findings — analyze-a3（Round 1）

**Line**: `123-commission-fidelity` · **Run**: `r20261210T040000Z-123a` · **Stage**: `analyze` · **Package**: `analyze-a3` · **Date**: 2026-12-10
**Mode**: bounded read-only detection worker（fresh context；未派发子代理、未提交、未写状态脊）。HIGH 的独立只读验证波尚未运行（归编排者）。
**口径 owner**: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`。
**读域**: `.specify/specs/123-commission-fidelity/contracts/`（5 文件 / 28 条款）、`tasks.md`（32 行）、`research.md`；框架侧只读核对 `shared/definitions/`（`surface-interface-definitions.md`、`pinning-definitions.md` 体例样本）与 `.specify/constitution.md`（编号与条文）。
**域外（不作判定依据）**: requirements.md、plan.md、data-model.md、quickstart.md、feature-ref.md、checklists/、test-evidence/ 既有内容、registry；plan 的 Decision Tensions（I pass）与 checklist 核对（H pass）不在本包。

**Verdict**: 11 findings — CRITICAL 0 / HIGH 3（待验证波）/ MEDIUM 5 / LOW 3。域内未发现已裁定的宪法 MUST 冲突；F007 记录 XIV 例外集边界的文字欠指定（非已裁定冲突）。

## Findings index

| id | severity | category | 一句话 |
|----|----------|----------|--------|
| a3-F001 | HIGH | inconsistency | 映射成员集：C-17「≥6」vs DoD-3「=6」，守卫无法仲裁 |
| a3-F002 | HIGH | inconsistency | 测试运行时文件行为：tmp_path 复制/删改 vs「不改任何文件/无文件写」 |
| a3-F003 | HIGH | underspecification | C-28 第 3 项「不引用编号」前提无条款/守卫强制 |
| a3-F004 | MEDIUM | underspecification | C-05「仅携带五节」的封闭半句无计划断言/变异 |
| a3-F005 | MEDIUM | underspecification | C-06/C-21⑥ owner 侧「不转述义务清单」无判定锚 |
| a3-F006 | MEDIUM | underspecification | 台账封闭集：5 字段中 3 个必填条件未固定，语义列非空未断言 |
| a3-F007 | MEDIUM | inconsistency | C-25/C-19 设计来源例外未点名 contracts/，而契约自身重列成员集 |
| a3-F008 | MEDIUM | coverage gap | research C-D2 的 MUST（「丢弃处置」限定语）零条款/任务/测试承载 |
| a3-F009 | LOW | ambiguity | C-08「与」字面合取，负例要求析取语义 |
| a3-F010 | LOW | inconsistency | C-05 标题与 C-26 术语形大小写不一致 |
| a3-F011 | LOW | inconsistency | T030 消费 T023/T025 输出却无 blockedBy（同相位他行均有） |

## Findings（明细）

### a3-F001 · HIGH · inconsistency · 映射成员集规模判据互斥
- **artifact**: `contracts/mapping.contract.md:11`（C-17）vs `tasks.md:20`（DoD-3）；辅证 `tasks.md:138`（US4 Goal）、`tasks.md:142`（T022）、`contracts/mapping.contract.md:25`（C-17 守卫义务）
- **statement**: 同一对象（映射成员集规模）存在互斥判据：C-17 只要求「表 MUST **至少**覆盖六个点名接触点」（第 7 行合法），DoD-3 要求「适用面映射**只**声明六个接触点」（第 7 行违例）；T022/Phase 6 Goal 也按恰六行编写。C-17 的「覆盖数 MUST 等于声明数」若读作同一张表的行数自比则恒真，无法仲裁；唯一结构守卫只断言六项点名在场、四列非空、无重复，均不钉「行数 = 6」。C-17 的变异方向（删一行/复制同名行）也只覆盖覆盖缺口与幽灵项。
- **evidence**（可复算）: `grep -n '至少' contracts/mapping.contract.md` → 1 hit（line 11）；DoD-3 原文见 `tasks.md:20`；守卫义务 line 25 与 `contracts/contract-test.contract.md:42-43` 的函数行不含行数断言；任务行计数 32。
- **propagation_surface**: owner 文档 § 5 映射表 + 守卫断言（`test_mapping_closed_set_coverage` / `test_mapping_rows_shape`）+ DoD-3 验收 — 实现期须在「≥6」与「=6」之间二选一，无机械仲裁。

### a3-F002 · HIGH · inconsistency · 测试运行时文件行为判据互斥
- **artifact**: `contracts/contract-test.contract.md:50`（守卫义务第 1 条）vs `:52`（守卫义务第 3 条）；同向条款 `:14`（C-23）；审计面 `tasks.md:155`（T024）
- **statement**: 同一对象（守卫模块运行时行为）存在互斥判据：第 50 行要求反向样本在 `tmp_path` **复制** owner 文档并**删/改**一个结构面（运行时创建并改写文件）；第 52 行却写「测试**不创建、不修改任何文件**；全部断言只读」，C-23 亦写「**不改任何文件**」，T024 的非 linter 审计判据写「只读、无…**文件写**」。按字面，tmp_path 腿必违例；按意图（仅仓库/被测工件只读）应豁免临时副本——两种读法在域内无仲裁文字。
- **evidence**（可复算）: `sed -n '50p;52p' contracts/contract-test.contract.md`（tmp_path 腿 / no-file 句）；C-23 见 line 14；T024 见 `tasks.md:155`；五份契约其余位置未对「任何文件」设范围限定。
- **propagation_surface**: 守卫模块运行时行为 + T024 审计读数 + C-23/FR-023 判定 — 审计可能依字面判违例，或被迫做无文字依据的口径裁定。

### a3-F003 · HIGH · underspecification · 交接契约第 3 项前提不可判定
- **artifact**: `contracts/scope-and-handoff.contract.md:18`（C-28 第 3 项）；关联 `contracts/principle-and-owner.contract.md:23`（C-06）
- **statement**: C-28 第 3 项「不回写」的结论依赖前提「owner 文档按名称引用原则、**不引用编号**」，但 C-06 只强制「按名称引用」并禁止转述义务清单/Rationale，**未禁止** owner 文档同时书写草案编号 `XXV`；无任何条款或守卫对「不引用编号」作判定。若实现期 owner 文档写入编号，而落位运行的最终编号与之不同（live 现为 XXIV、模板现为 XXIII，落位后模板面编号将为 XXIV、live 为 XXV），第 3 项前提为假且全部守卫仍绿——交接契约不可判定。
- **evidence**（可复算）: `grep -rn '不引用编号' contracts/ tasks.md research.md` → 2 hits（`scope-and-handoff.contract.md:18`、`research.md:42`），均为断言句，0 处条款/测试强制；C-06 判定锚仅 Rationale 结论句字面（line 23）；live/template 计数见 `research.md` R-03 与宪法 Sync Impact Report（live 24 / template 23）。
- **propagation_surface**: 线后 `/speckit.constitution` 落位运行（是否需要回写的判断）+ owner 文档编号引用形态。

### a3-F004 · MEDIUM · underspecification · C-05「仅携带五节」封闭半句无守卫
- **artifact**: `contracts/principle-and-owner.contract.md:15`（C-05）；计划断言 `contracts/contract-test.contract.md:29`（`test_owner_document_five_sections`）；任务面 `tasks.md:97`（T010）；变异面 `contracts/contract-test.contract.md:39`
- **statement**: C-05 声明 owner 文档「MUST 携带**且仅携带**以下五节」。计划守卫只断言「五节标题各恰一次且可解析」（存在性），断言分布与 T010 均未包含「无第六节」的计数断言；契约的变异方向只覆盖删节标题/指针改裸路径/节内插表，未覆盖「新增第六个 H2 节」。带外第六节不会使任何断言转红——「仅」半句无计划断言承载（H2 计数 = 5 可机械判定，但无人认领）。
- **evidence**（可复算）: C-05 line 15 原文；函数行 line 29；T010 line 97「五节标题各恰一次且可解析」；变异清单 line 39 三项均不含新增节。
- **propagation_surface**: owner 文档结构 + `test_owner_document_five_sections`（契约 MUST 的封闭半句在实现期无灵敏度证明）。

### a3-F005 · MEDIUM · underspecification · owner 侧「不转述义务清单」无判定锚
- **artifact**: `contracts/principle-and-owner.contract.md:23`（C-06）；`contracts/contract-test.contract.md:12`（C-21⑥）、`:45-46`（函数行）、`:39`（变异清单）
- **statement**: 指针关系在 owner 侧有两个半句：「不转述义务清单」与「不转述 Rationale 正文」。C-06 只给出 Rationale 结论句字面作为判定锚；**义务清单重述没有固定锚**（六义务名称及其句形也未在契约内固定为解析文法），守卫义务的变异方向也不含 owner 侧重述。C-21⑥ 声称守卫覆盖「owner 不转述原则义务清单」，其灵敏度无计划证明——实现可写出永远为绿的弱断言。
- **evidence**（可复算）: C-06 line 23（唯一判定锚为 Rationale 字面）；C-21⑥ line 12；断言分布 line 45（`test_principle_pointer_consistency` → C-06、C-21⑥）；变异清单 line 39 三项均针对草案侧或节标题。
- **propagation_surface**: owner 文档（义务清单重述风险）+ `test_principle_pointer_consistency`。

### a3-F006 · MEDIUM · underspecification · 台账封闭集的「必填条件/语义」层不封闭
- **artifact**: `contracts/ledger-and-classes.contract.md:11`（C-07）、`:12`（C-08）；计划守卫 `contracts/contract-test.contract.md:39`（守卫义务第 1 条）
- **statement**: 台账字段封闭集只在「名称」层封闭（恰五字段、3+3 取值域）。「必填条件」层只固定了 `disposition`（仅 `kind = dropped`）与 `reason`（renamed 或 excluded-with-reason）两个字段；**`source_span` / `kind` / `target_span` 的必填条件单元格内容与缺失时的判定未被约束**——缺 `kind` 的条目无法分类，却可被判「完整」（完整性谓词的负例集不含这三种缺失）。表内「语义」列的非空性亦未断言（C-17 对映射表写了「四列非空」，C-07 未写同款）。
- **evidence**（可复算）: C-07 line 11（五字段 + 逐字段语义）；C-08 line 12（固定条件 2/5；负例 3 + 正例 1 均不覆盖 source_span/kind/target_span）；守卫义务 line 39（集合相等 + 3/3 取值域 + 既定必填条件）。
- **propagation_surface**: owner 文档 § 2 + 完整性谓词（落位后运行时台账条目的「完整/不完整」判定）。

### a3-F007 · MEDIUM · inconsistency · 设计来源例外未点名 contracts/
- **artifact**: `contracts/scope-and-handoff.contract.md:12`（C-25）、`contracts/mapping.contract.md:13`（C-19）；重列面 `contracts/principle-and-owner.contract.md:16-20`、`ledger-and-classes.contract.md:11-12`、`mapping.contract.md:11`；读数面 `tasks.md:21`（DoD-4）、`tasks.md:168`（T028）
- **statement**: C-25 把设计来源例外枚举为「本规格（FR 与原则草案）」，C-19 规定「其他位置 MUST NOT 重列成员集，只可按路径引用」；但 `contracts/` 自身逐字重列了五节标题、五字段、3+3 取值域、六接触点与七条路径。契约文件既未被点名为设计来源，也未被点名为测试钉值或镜像——按字面落入「其余位置/其他位置」即自违例；若按「本规格 = 含 contracts/」读，则括号枚举不完整。SC-006 的「计数 = 1」是否豁免契约文件取决于 requirements 的允许例外集（本包域外），故本行只以域内文字边界立据。
- **evidence**（可复算）: C-25 line 12 原文；C-19 line 13 原文；重列成员计数：5 标题 + 5 字段 + 3+3 取值域 + 6 接触点/7 路径；count=1 读数要求见 `tasks.md:21,168`。
- **propagation_surface**: SC-006 计数读数（T028 / DoD-4）+ owner 文档 § 2/§ 5 的运行时定义权。`cross-domain`：requirements.md § Success Criteria 的例外集文本未读。

### a3-F008 · MEDIUM · coverage gap · research 的 MUST 无下游承载
- **artifact**: `research.md:99`（C-D2 末句）；无承载（`contracts/` 与 `tasks.md` 均无对应条款/任务/断言）
- **statement**: research 以 MUST 句规定「owner 文档 **MUST** 以『丢弃处置』限定该字段（`disposition`），避免与验收域混读」；该规范句零契约条款、零任务行、零测试断言承载——T013 的 § 2 作者行未提限定语，18 个函数无对应断言。实现若漏写，守卫不会转红，设计来源到实现的义务链在此断开。
- **evidence**（可复算）: `grep -rn '丢弃处置' contracts/ tasks.md research.md` → 1 hit（`research.md:99`）；T013 原文见 `tasks.md:111`。
- **propagation_surface**: owner 文档 § 2（落位后运行时台账字段与验收域 `Disposition` 的消歧）。

### a3-F009 · LOW · ambiguity · C-08 的「与」字面合取
- **artifact**: `contracts/ledger-and-classes.contract.md:12`（C-08）
- **statement**: 「`reason` 在 `kind = renamed` **与** `disposition = excluded-with-reason` 时必填」中的「与」字面读作合取；但合取读法在字段联动下不可满足（`disposition` 只在 `kind = dropped` 出现，renamed 不可能同时带 disposition），且与负例 1「缺 `reason` 的 `renamed` 判不完整」矛盾。意图为析取（任一情形必填）。负例已钉死语义，故非功能性歧义，仅措辞可误导读实现者。
- **evidence**（可复算）: C-08 line 12（条件句 + 三条负例）；`research.md` R-06 的负例/正例读数（renamed 缺 reason → False；dropped + excluded-with-reason + reason → True）。
- **propagation_surface**: none（负例已钉死判定，无下游继承）。

### a3-F010 · LOW · inconsistency · 两个强制命名形态大小写不一致
- **artifact**: `contracts/principle-and-owner.contract.md:17-18`（C-05 标题）vs `contracts/scope-and-handoff.contract.md:13`（C-26 术语形）
- **statement**: C-05 固定标题写 `Fidelity Ledger Field Closed Set` / `Load-Bearing Classes and Discriminator`，C-26 固定术语形写 `Fidelity ledger（保真台账）` / `Load-bearing classes（要件四类）`；同一词干的强制形态大小写不同，而 T029 的命名检查未声明大小写规则。同一 owner 文档将并存两种形态。
- **evidence**（可复算）: C-05 lines 17-18；C-26 line 13；T029 见 `tasks.md:169`。
- **propagation_surface**: owner 文档 + T029 命名检查（外观级，语义意图一致）。

### a3-F011 · LOW · inconsistency · T030 的跨相位依赖未标注
- **artifact**: `tasks.md:170`（T030）
- **statement**: T030 标 `[P]` 且无 `blockedBy`，但其内容明写消费「T023 运行」的失败名与镜像终态（T025 之后）的 `--check` 输出；同一相位内 T026（`[blockedBy: T023]`）、T027（`[blockedBy: T022,T025]`）、T032（三依赖）均显式标注。相位顺序覆盖实际执行，但「显式依赖用 blockedBy」的标注纪律不一致。
- **evidence**（可复算）: blockedBy 行见 `tasks.md:166,167,172`；`grep -n '\[P\]' tasks.md` → T029/T030/T031 三行；Notes（line 231）「[P] = 无未完成依赖」。
- **propagation_surface**: implement 期 T030 执行顺序（低风险，相位顺序兜底）。

## Coverage Summary（域内读数）

| 维度 | 读数 | 判据 |
|------|------|------|
| 契约文件 / 条款 | 5 / 28 | `grep -hoE '\*\*C-[0-9]{2}\*\*' contracts/*.md \| sort -u \| wc -l` → 28，C-01…C-28 连续无缺号、无重复 |
| 任务行 | 32（T001…T032，8 相位） | `grep -cE '^- \[ \] T[0-9]{3} ' tasks.md` → 32；无重复 ID |
| 绿点认领 | 28 条款 × 1 | 29 个 `[green:]` 中 28 个为条款认领（每条 C-NN 恰一次）；另 1 个是 Format 节模板占位 `[green: contracts/<file>#<C-NN>]`（模板占位，不报） |
| FR 声明链 | FR-001…FR-028 全覆盖 | 五契约声明 6+10+3+4+5 互斥连续；28/28 FR 至少有 1 条承载任务行；无零任务 FR |
| 条款→测试 | 19 条款有测试函数 | 18 函数在断言分布各出现恰一次；其余 9 条款（C-01/03/18/19/24/25/26/27/28）由具名读数/披露证据承载（verbatim-check、SC-006、SC-007、naming-check、relative-criteria、收尾披露） |
| Plan 派生覆盖 | 17/17 | tasks 的 Plan-Derived Coverage 表 17 行 = plan Expected Artifact Set 17 成员；Fact Impact Sweep F1–F9 零 affected 与 research C-D4 的 T138/262 coincidental 读数一致 |
| 声明 vs 接线边界 | 可判定 | C-18 由 T027 的 SC-007 变更集读数承载（测试不复跑范围检查，避免第二判定器）；域内无被点名文件出现在任何计划写目标 |
| 成功判据链 | SC-001…SC-009 | SC-001…005 → GATE-4；SC-006 → T028/DoD-4；SC-007 → T027 + C-18/C-24；SC-009 → research R-05 + T023/T030；**SC-008 在域内无锚点（cross-domain，见下）** |

## Feature Linkage Readout（域内）

7/7 域内产物（5 契约 + tasks + research）携带同一绑定：`123-commission-fidelity → Feature 123 Commission Fidelity（委托保真）`。索引行与详情文件不在读域，未作核对。

## Constitution Alignment Readout（域内）

- 契约引用的五条原则逐一对上 live 宪法：IV Test-First（`.specify/constitution.md:239`）、VII 的 NON-NEGOTIABLE「Template-only features」（`:286`）、XI 两顶帽子（`:315`）、XIV 测试钉值（`:345`）、XXI 的 `pytest-module` 排除（`:518`）；编号与内容均一致。
- 未发现域内条款与宪法 MUST 的实质冲突。F007 是 XIV 例外集边界的文字欠指定：若 SC-006 的允许例外集（域外）不含 `contracts/`，契约自身的重列将构成 XIV 冲突（在该度量口径下为 CRITICAL）；契约文本应显式点名设计来源边界。
- C-28 四项的可判定性：第 1/2/4 项为披露在场性判定（T032 可核），第 3 项的前提不可判定（见 a3-F003）。

## Unmapped Tasks

T001 / T002（Setup：notes 与镜像/覆盖基线采集）与 T026（registry 同步，DoD-6）不携带 FR 或绿点，属证据/登记职责，非覆盖缺口。

## Systemic Observation

F004–F007 共享同一薄弱面：契约集把**成员名与形态**钉得很实，但若干判定半句停在「语义锚 + 计划函数名」层（C-05 的「仅」、C-06 的义务清单、C-07 的三字段必填条件），且设计来源/例外集边界（C-19/C-25）未显式归类 `contracts/`。簇级建议：实现前为每个半句点明具体断言或变异方向，并在例外集中显式归类 `contracts/`；本观察不抬高任何单行 severity。

## Cross-domain Notes（未作判定依据）

- plan.md（Decision Tensions 的 I pass、Inherited Blockers 处置）、requirements.md 的 § 待落位原则草案正文、checklists/（H pass）、registry 载体、FR/SC 定义本身均在本包读域之外。
- 「原则草案是否复述字段表」的最终判定需要 requirements.md 在域内；域内可确认 C-06 的「表行计数 = 0」是**合法窄化判定器**（比较单位与读数已点名，属 do-not-flag 的正当形态），故不构成 finding。草案正文若以散文重述字段集，只有 analyze/review 的重复定义检查能捕获——建议由持有 requirements.md 的包确认。
- SC-008：域内任何产物（含 GATE-4 的 SC-001…005、契约的 SC-006/007、research 的 SC-009）均未引用本特性的 SC-008；其是否存在与覆盖须由持有 requirements.md/plan.md 的包核对。

## Anomalies

未发现异常

## Metrics

- Findings：11（HIGH 3 / MEDIUM 5 / LOW 3 / CRITICAL 0）；HIGH 待独立验证波。
- 计数：条款 28 / 任务 32 / 测试函数 18 / 绿点认领 28 / FR 28 / Expected Artifact 17。
- 只读证明：除本文件（唯一写面）外未创建或修改任何文件；未提交、未 push、未派发子代理。
