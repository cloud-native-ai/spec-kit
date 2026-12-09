# analyze-r3-wp03 findings — 122-super-sub-channel（第 3 轮增量复检）

- line: `122-super-sub-channel` · run: `r20261209T035636Z-122a` · stage: `analyze` · stage_attempt: **3** · WP: `analyze-r3-wp03`
- 读域（文件级互斥）: `.specify/specs/122-super-sub-channel/contracts/`（6 份 / **82** 条款）、`.specify/specs/122-super-sub-channel/tasks.md`（**62** 任务行 / 全文 `blockedBy` 出现 **64** 处，与 brief 一致）
- 口径 owner（按指针）: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- 基线（只读）: `test-evidence/analyze/merged-report-r2.md`、`test-evidence/analyze/r2-wp03-findings.md`；touched-loci 精确 diff 取自 `git show 4d6177909`（contracts / plan 侧）与 `git show 221529246`（tasks 侧）
- 只读执行；唯一写面为本文件；未修改任何制品；未 commit / push / 派发子代理。

## 头部统计

| 项 | 读数 |
|---|---|
| 第 2 轮归属本读域的 CRITICAL/HIGH | **0 CRITICAL + 4 HIGH**（`F-45` / `E-31` / `F-46` / `F-47`） |
| 四态判定 | **resolved 4 · partially-resolved 0 · unresolved 0 · invalidated-by-change 0** |
| 本轮新增 | **0 CRITICAL + 1 HIGH + 3 MEDIUM + 1 LOW = 5**（`r3-wp03-F001`…`F005`） |
| 新增中由修复引入 | 5 / 5（全部落在 `4d6177909` / `221529246` 的改动面上） |

## 0. 机械核对读数（本轮复算，可复现）

| 核对项 | 读数 | 结论 |
|--------|------|------|
| 契约条款定义 | **82** 唯一（channel-owner 20 / capability-probe 15 / channel-selection 12 / carrier 10 / engineering 16 / research 9）；C-001…C-082 无缺号、无重号；各契约内文件序单调 | 通过 |
| 可追溯性表 | **82** 行，与 82 条定义双射（0 缺 / 0 冗） | 通过 |
| 契约头 FR 行 vs 条款体 FR 并集 | 6/6 份相等（21/8/12/7/11/4）；跨契约并集 = FR-001…FR-035 全 35 个 | 通过 |
| 条款尾部 FR 注解 vs 追溯表 FR 列 | **1 处不一致**：C-022 注解含 FR-021、追溯表该行只写 FR-008, FR-011 | 第 2 轮 `F-50` 残留，未修（见 §3） |
| 正文提及级 FR vs 追溯表 | C-009 / C-031 / C-080 的散文明引 FR（21 / 009 / 021）不在追溯 FR 列；沿用第 2 轮「尾部注解」口径，不记为违规（观察） | 不计 finding |
| `[green:]` 认领 | **82** tag / 82 个不同 `(契约, 条款)` / 0 dangling / 0 collision / 0 uncovered | DoD-3 双射成立 |
| 任务行窄模式 `^- [ ] T[0-9]{3}` | **62** 行（T001–T003、T005–T063；T004 已删） | 与 brief 一致 |
| `blockedBy` 依赖图 | **110** 条边 / 52 行带标签（修复前 106，`221529246` 新增 4 条、无删除）；0 不可解析 / 0 自环 / 0 环 / 0 前向引用 | 图自身无缺陷 |
| `[P]` 与 `blockedBy` 并存 | **21** 行（T002 T015 T016 T021 T022 T023 T024 T029 T030 T031 T032 T038 T039 T040 T041 T042 T043 T044 T045 T047 T049）；仅 `[P]` 9 行 | 第 2 轮 `F-49` 残留（见 §3） |
| 第 2 轮 F-46 修复复算 | T038（`:291`）`blockedBy: T037,T010,T017,T025,T033`；其祖先集现含 T009/T014/T015/T016/T021/T022/T023/T024 与 T012/T019/T027 | 原主张已闭合；残留 T060–T063（见 F005） |
| 陈旧计数残留 | 正文（条款体 / 任务行）零「六格 / 五阶 / 79 条款 / 31 FR」；仅 §修复裁定记录的两处改前读数（:447、:521）作为**日期化记录**保留 | 合规（OSOT 日期化记录例外） |
| tests mode | ON（`tasks.md:9`）不变；7 个测试写作行 / 7 个 red-run 块不变 | 一致 |

## 1. 第 2 轮 CRITICAL/HIGH 逐条判定（本读域 4 条，均 HIGH）

| 第 2 轮 ID | 合并 ID | 判定 | 证据（本轮读数） |
|---|---|---|---|
| `r2-wp03-F001` | `F-45` | **resolved** | `channel-owner.contract.md:67`（C-080）现写明降级链：「载体形态不可采纳时读数 MUST **降级**并按 `channel-selection.contract.md` C-036 留下具名理由与能力读数指针：探测层按 C-009 表二给出 `unsupported`（具名载体形态理由），或对 `undeclared-carrier` 形态给出 `undetermined` / `envelope-unverifiable`；MUST NOT 把该读数记为或保留为 `supported`」；C-009 表二（`:40`–`:43`）给出逐形态读数；C-035（`channel-selection.contract.md:11`）与 T026（`tasks.md:227`）同向。原「条款体缺读数降级」闭合。**注**：该修复同时引入新矛盾，见 r3-wp03-F001。 |
| `r2-wp03-F002` | `E-31` | **resolved** | T012（`tasks.md:173`）现显式认领：「（C-080；其计划测试函数 `tests/contract/test_channel_probe.py::test_supported_requires_admissible_carrier` 的断言由**本行**写作，载体形态不可采纳逆样本夹具由 T060 产出）」；T060（`:193`）只以「（该函数的断言由 T012 写作）」指回同一作者；C-080 的 `[green:]` 仍归 T053（`:331`）。唯一作者成立。**注**：夹具产出行的顺序副作用见 r3-wp03-F002。 |
| `r2-wp03-F003` | `F-46` | **resolved** | T038 `[blockedBy: T037,T010,T017,T025,T033]`（`:291`）；闭包复算：七个变更集成员 owning 行（T009/T014/T015/T016/T021/T022/T023/T024）与三个测试作者行（T012/T019/T027）全部入祖先集；经 T046（`:309`）传递至 T053…T058（各 `blockedBy` 含 T046）。原「跨故事依赖无 `blockedBy` 边承载」闭合。**残留**：T060–T063 仍不在任何收口行祖先集，且 `:354` 的覆盖声明对 T060 为假 → 新 finding r3-wp03-F005 / F002。 |
| `r2-wp03-F004` | `F-47` | **resolved** | T027（`tasks.md:245`）现点名 runner 半边断言组落点：「runner 半边的独立断言组 MUST 写在同一模块的 runner 侧测试函数 `::test_existing_runners_still_judge`（C-054 的计划测试）内…MUST NOT 以 C-053 的测试函数代替 runner 半边的证据（analyze `A-05` / `F-47`）」；C-068 的计划测试保持 `::test_legacy_records_untouched`（`engineering-discipline.contract.md:60`）承载记录/legacy 半边；§ Notes（`:432`）同步。契约与任务侧不再互斥。 |

**第 2 轮 C/H 四态计数：resolved 4 · partially-resolved 0 · unresolved 0 · invalidated-by-change 0（共 4 条）。**

## 2. 本轮新增 findings（5 条）

### r3-wp03-F001 — HIGH — inconsistency
- artifact: `contracts/channel-owner.contract.md:21`（C-006 首格）、`:67`（C-080 末句）、`:97`（C-006 守卫）；`contracts/channel-selection.contract.md:17`（C-038）、`:54`（C-038 守卫）；`tasks.md:215`（T021）、`:227`（T026）、`:331`（T053）
- statement: F-45 的修复新增了一条**无作用域**的禁止：`channel = stdio` 且 `capability_reading = supported` 的落盘记录 → 红 / 计数为 0 / MUST NOT 出现。但同一组契约为该字面形态定义了一个**合法来源**：C-006 的 stdio-only 格明写「读数任意；本格压制任何能力读数」；C-038 的八格矩阵含「支持且载体形态可采纳 × `stdio-only`」格（通道 = `stdio`、`channel_reason` = `declared-stdio-only`）；T021 要求派发记录携带「读数与理由」、C-036 要求回退记录携带能力读数指针——因此 stdio-only 声明下探测到可采纳的 `supported` 必然落出一条正是被禁字面形态的记录。被禁谓词只含（通道, 读数）两字段，缺少区分合法格（`declared-stdio-only`）与不可采纳载体格（`capability-unsupported`）所需的 `channel_reason`，含入声明不可机械判定。更甚：C-080 末句把同一形态限定为「矩阵**之外**」的记录，而 C-006 守卫把同一形态**无条件**判红——同一次修复引入的两句互相矛盾；且 C-006 守卫的新逆样本在 T053 的守卫核对清单中无执行载体（C-006 旧样本可被 C-038 守卫的 `auto`+`undetermined` 逆样本等价覆盖，新样本无任何对应物）。
- evidence: C-006（`channel-owner:21`）「`channel_preference = stdio-only` → `stdio` / `declared-stdio-only`（读数任意；本格压制任何能力读数）」；C-038（`channel-selection:17`）「四个读数格（…「支持且载体形态可采纳」…）× 派发声明（`auto` / `stdio-only`）…落盘记录 MUST NOT 出现「通道 `stdio` 且 `capability_reading = supported`」的形态」；C-080（`channel-owner:67`）「字面实现不产出 C-006 / C-038 矩阵之外的「通道 `stdio` 且 `capability_reading = supported`」记录」；C-006 守卫（`:97`）「再给出「`channel = stdio` 且 `capability_reading = supported`」的落盘记录 → 红（…矩阵外形态的计数为 0）」；C-036（`channel-selection:13`）「每一次回退 MUST 留下…能力读数指针」；T021（`tasks:215`）「记录通道身份、选择理由、派发声明 `channel_preference`…读数与理由、探测记录指针」；T053（`:331`）守卫清单逐项均不含 C-006 新逆样本。
- propagation_surface: 计划 → 任务 / 实现（T019 同一测试函数 `test_selection_matrix_exhaustive` 内的 C-006 与 C-038 两组断言互斥：按 C-038 矩阵落 stdio-only + supported 记录会被 C-006 守卫新逆样本判红，反之矩阵该格无法落盘；T026 的矩阵读数与 C-080 逆样本同受该谓词影响）

### r3-wp03-F002 — MEDIUM — inconsistency
- artifact: `tasks.md:173`（T012）、`:177`（T013）、`:191`（T018）、`:193`（T060）、`:94`（§ Format · blockedBy 语义）
- statement: E-31 的修复把 C-080 计划测试函数的写作显式交给 T012，但该函数的「载体形态不可采纳」逆样本夹具由 T060 产出，而 T060 的 `[blockedBy:]` 含 T013——夹具产出行被显式排在红跑行**之后**。由此两处声明不可同时满足：① T013 要求「按预期红（失败原因为探测脚本缺失）」，但红跑时同文件 C-080 断言还缺夹具，失败原因集必然混入夹具缺失，与声明原因互斥；② T018 要求 `test_channel_probe.py` 全绿，而 T018 与 T060 之间无任何边或阶段内序（同属 US2、均以 T017 为前驱），先于 T060 执行时 C-080 测试必红。夹具作为测试物料晚于实现产出、且先于红跑不存在，与红先行纪律的物料顺序相悖。修复 §8 声称「经 T046 传递至 T053…T058 收口行」，但 T053 的 C-080 逆样本核对对象同样只由 T060 产出。
- evidence: T012（`:173`）「…的断言由**本行**写作，载体形态不可采纳逆样本夹具由 T060 产出」；T013（`:177`）「确认按预期红（失败原因为探测脚本缺失）」；T060（`:193`）「[US2] [blockedBy: T008,T013,T014,T017]…`tests/fixtures/channel/` 追加一个 C-080 逆样本夹具可执行文件」；T018（`:191`）「[US2] [blockedBy: T017] 运行 `tests/contract/test_channel_probe.py` 全绿」；T053（`:331`）「C-080 的载体形态不可采纳逆样本读数为 `unsupported` + 具名载体形态理由」；§ Format（`:94`）「this task MUST NOT start until every listed task is `[X]`」；闭包机械复算：T060 不是 T018 的祖先、T013 是 T060 的祖先（方向相反）。
- propagation_surface: 任务 → 实现（US2 验证行 T018 与其红跑证据 T013 可先于其验证对象（夹具）执行；红先行记录的原因声明不可按调度满足）

### r3-wp03-F003 — MEDIUM — duplication
- artifact: `contracts/capability-probe.contract.md:15`（C-022）
- statement: C-022 的修复新增「上述禁令是 `requirements.md` FR-008「探测零副作用」封闭成员集（**5 项**）在探测动作上的义务展开，按指针引用、MUST NOT 读作第二份成员集」。该句自称指针引用，却硬编码了 owner 拥有的成员计数（5 项）——与第 2 轮 `A-14` 记录的同类缺陷（tasks 侧硬编码 FR-021 的 8 项 / FR-015 的 7 项）同构：owner 成员集变更时该字面量静默失配，且与同句「按指针引用」自相矛盾。C-079（`research.contract.md:27`）在同一次修复中已按「MUST NOT 内联其成员或计数」改写，C-022 未同步该纪律。
- evidence: `capability-probe:15`「（5 项）…按指针引用、MUST NOT 读作第二份成员集」；同类残留：`tasks.md:279` / `:291` / `:339`「（8 项）」与 `:297`「（7 项）」；`research.contract.md:27`（C-079）「按指针引用，MUST NOT 内联其成员或计数」。
- propagation_surface: 计划 → 任务 / 实现（T012 的 C-022 断言枚举与「探测零副作用」逐成员判据；owner 成员集变更时契约侧计数静默漂移）

### r3-wp03-F004 — MEDIUM — coverage-gap
- artifact: `contracts/engineering-discipline.contract.md:11`（C-055 ③）↔ `tasks.md:151`（T008）、`:279`（T034）、`:291`（T038）、`:339`（T057）
- statement: 修复为 C-055 新增的「词表治理」③ 含两条无执行载体的 MUST：①「实现前 MUST 逐成员对照——把 FR-021 的每个成员映射到 owner 页词表中语义最近的条目（或「无对应」）」；② 同一次变更被两词表给出相反判定时「MUST 在 owner 页通道节具名记录该差异」。T034 的断言清单、T038/T057 的结构审计与 T008 的 owner 页内容清单均未提及该映射或差异记录，且无任何证据落点要求——义务无法被执行或核对（与第 2 轮 `E-33` 同类的「绑定性散文无 owning row」缺口，本次由修复新引入）。
- evidence: `engineering-discipline:11` ③ 引文；T034（`:279`）只要求「逐成员计数全为 0 且种植逆样本转红（C-055…）」；T038（`:291`）同构；T057（`:339`）同构；T008（`:151`）通道节内容清单无「差异记录」项。
- propagation_surface: 计划 → 任务 / 实现（词表治理的比对与具名记录义务无执行行、无证据面；A-13 治理修复不可判）

### r3-wp03-F005 — LOW — inconsistency
- artifact: `tasks.md:354`（§ Phase Dependencies · User Story 5 行）
- statement: F-46 修复改写的依赖理由声称 T038 的 `blockedBy` 边「其祖先集覆盖全部变更集成员行与三个测试作者行 T012 / T019 / T027」。机械闭包复算：三个测试作者行与七个变更集成员行已在祖先集内（F-46 成立），但 **T060 不在**——T060 向变更集追加 `tests/fixtures/channel/` 夹具（US2 的产出行，属 US2…US4 变更集成员），「全部变更集成员行」至少对 T060 为假（T061–T063 只写 `verification.md` 读数、T047 属 Polish，按「US1…US4 变更集」读法不算反例）。该不实覆盖声明与括注给出的四个收口行覆盖意图不符，且它是 T057「全量变更集」复算的对账依据。
- evidence: `tasks:354` 引文；T038 祖先集机械复算（110 条边闭包）不含 T060；T060（`:193`）「产出路径——`tests/fixtures/channel/` 追加一个 C-080 逆样本夹具可执行文件」；PDC（`:76`）第 29 行 `tests/fixtures/channel/` 为 expected-artifact 成员。
- propagation_surface: 任务 → 实现（依赖理由被读作覆盖证明；T057「全量变更集」复算的对账依据）

## 3. 第 2 轮 MEDIUM/LOW 残留处置（residue；不参与本轮 C/H 判定）

| 第 2 轮 ID | 合并 ID | 状态 | 处置（reason） |
|---|---|---|---|
| `r2-wp03-F005` | `F-48` | open | deferred：C-024 ④b/④c 与 C-009 表一/表二未改（④c ill-formed、表一两行均命中表二、`supported` 不可达、T005 无 `supported` 夹具） |
| `r2-wp03-F006` | `B-22` | open | deferred：6 份契约仍未定义 `::` 缩写解析规则（61 处仍在） |
| `r2-wp03-F007` | `F-49` | open | deferred：21 行 `[P]`+`blockedBy` 并存；§ Format 未定义并存语义 |
| `r2-wp03-F008` | `A-13` | **fixed（部分）** | C-055 新增 ①②③ 治理（冲突时以 FR-021 为准）、C-079 去内联；残留：C-015（`channel-owner:57`）仍点名「transport 或通知通道」两个成员名，与其「MUST NOT 复述其成员清单」自句未解 |
| `r2-wp03-F009` | `A-14` | open | deferred：T034/T038/T057「（8 项）」与 T041「（7 项）」硬编码仍在（同类新增见本轮 F003） |
| `r2-wp03-F010` | `F-50` | open | deferred：C-022 追溯表 FR 列仍缺 FR-021（机械复算：82 条中唯一注解级不一致） |
| `r2-wp03-F011` | `B-23` | open | deferred：C-001 扫描范围文本未改，`.specify/features/**` 归属仍歧义 |
| `r2-wp03-F012` | `F-51` | open | deferred：C-016 仍以 C-031 的 `test_probe_host_surface` 为唯一计划测试，自身四项义务无专属断言 |
| `r2-wp03-F013` | `F-52` | open | deferred：`test_settlement_readings_identical_on_both_channels` / `test_completion_path_identical_on_both_channels` 两名未改 |
| `r2-wp03-F014` | `E-32` | open | deferred：GATE-5(A) awk 仍不校验 red-run 块数（仅 `n==0`） |
| `r2-wp03-F015` | `E-33` | open | deferred：§ Notes 的「绿点收口行分别核对两条条款断言组」MUST 在 T053…T058 仍无对应文本 |
| `r2-wp03-F016` | `F-53` | open | deferred：T004 跳号与 T059–T063 文件序倒置仍在；§ Format/DoD/Notes 未声明允许 |
| `r2-wp03-F017` | `F-54` | open | deferred：C-080 在 channel-owner、C-081/C-082 在 channel-selection，文件序非全局单调 |
| `r2-wp03-F018` | `F-55` | open | deferred：T011（`:159`）裸 `verification.md`、GATE-2（`:31`）与 13 个任务行 `notes/…` 裸相对路径仍在 |

处置口径：本轮为增量 C/H 复检，M/L 不进入验证波；16 条 deferred 的原因统一为「本轮修复未覆盖、非本包写域」，`A-13` 记为 fixed（部分）并保留上述残项。

## 4. 零发现声明与跨域声明

- **宪法冲突 0 条**：`.specify/constitution.md` 在读域外，本包未读、未作判定依据；读域内未出现与 AGENTS.md 所载原则冲突的新条款。F001 / F005 按 inconsistency、F003 按 duplication、F004 按 coverage-gap 记，不升格为宪法冲突。
- **第二份定义正文 0 条（CRITICAL 类）**：四张受保护既有表、上行五要素、下行七字段在 6 份契约与 tasks.md 中仍只被具名引用；本次修复对 C-079 的反向去内联成立。
- **条款编号与绿点认领 0 缺陷**：82 条定义唯一无缺号；82 个 `[green:]` 与 82 条定义构成双射（0 dangling / 0 collision / 0 uncovered）。
- **依赖图自身 0 缺陷**：110 条 `blockedBy` 边全部可解析，0 自环、0 环、0 前向引用（跨故事覆盖的残留缺口见 F002 / F005，不属图缺陷）。
- **跨域（不作判定）**：
  - `requirements.md` 的 FR-003 / FR-008 / FR-015 / FR-021 成员集与 § Success Criteria 度量口径（C-001 / C-006 / C-022 / C-055 / C-064 / C-080 与 T034/T038/T041 按指针引用）——读域外，未读；
  - `plan.md` § Expected Artifact Set / § Mirror Obligations（C-053 守卫新增的「modify∩既有记录」认定来源、C-062 的映射认定）——读域外，未核；
  - `data-model.md` E-3 / E-4——本次修复**新增**的字段名 `capability_reason`（C-006 / C-038 / T026）与 `capability_reading`（C-080 及其守卫）在 data-model 中的定义存在性未核（cross-domain）；若未定义，为悬空字段名；
  - `shared/definitions/superagent-definitions.md` § Zero Second Mechanism 成员名（C-015）与 C-031 对 `dispatch-preflight.md` 通则作用域的重述（wp04 `F-57` 域）——读域外，未核；
  - `.specify/features*`（T049 绑定）与 `scripts/python/validate-tasks.py` / `account-clause-coverage.py`——未运行、未读。
- **记录偏差披露（不影响任何判定）**：① `merged-report-r2.md` §3 称「T053…T058 与 T057 均带 tag」，实读当前与上一版（`4d6177909:tasks.md`）T053–T058 均无 `[USn]` tag（仅 T046 带 `[US5]`）；② 同报告 §7.4 记「111 条 `blockedBy` 边」，对其基线提交 `4d6177909` 机械复算为 **106** 条（本轮修复 +4 = 110），第 2 轮读数不可复现。两项均为历史记录准确性问题，已作 ANOMALY 行披露，包内无动作。

## 5. 读过的文件

读域内（判定依据）:
- `.specify/specs/122-super-sub-channel/contracts/channel-owner.contract.md`（100 行 / C-001…C-019 + C-080）
- `.specify/specs/122-super-sub-channel/contracts/capability-probe.contract.md`（67 行 / C-020…C-034）
- `.specify/specs/122-super-sub-channel/contracts/channel-selection.contract.md`（58 行 / C-035…C-044 + C-081…C-082）
- `.specify/specs/122-super-sub-channel/contracts/carrier-and-settlement.contract.md`（52 行 / C-045…C-054）
- `.specify/specs/122-super-sub-channel/contracts/engineering-discipline.contract.md`（70 行 / C-055…C-070）
- `.specify/specs/122-super-sub-channel/contracts/research.contract.md`（48 行 / C-071…C-079）
- `.specify/specs/122-super-sub-channel/tasks.md`（521 行 / 62 任务行）

基线与口径（按 brief 授权）:
- `test-evidence/analyze/merged-report-r2.md`（第 2 轮合并报告，只读）
- `test-evidence/analyze/r2-wp03-findings.md`（第 2 轮本包 findings，只读）
- `skills/internal/analyze-artifacts/SKILL.md`、`references/detection-and-severity.md`、`references/validation-and-report.md`（口径 owner）
- `git show 4d6177909 -- .specify/specs/122-super-sub-channel/contracts/`（修复 diff，读域内文件的上一修订）
- `git show 221529246 -- .specify/specs/122-super-sub-channel/tasks.md`（修复 diff）
- `git show 4d6177909:.specify/specs/122-super-sub-channel/tasks.md`（上一版读数，仅用于边数与 tag 复算）

未读（读域外，未作判定依据）: `requirements.md`、`plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`、`journal.md`、`checklists/`、`checkpoints/`、`.specify/features*`、`.specify/constitution.md`、`scripts/python/*.py`、`shared/`、`skills/`（除口径 owner 三件套）、其余 `wp0N` findings 与 verdict 文件。