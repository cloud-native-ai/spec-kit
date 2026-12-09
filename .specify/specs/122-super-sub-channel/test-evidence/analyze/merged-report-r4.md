# 跨产物一致性分析 · 合并报告（第 4 轮） — 122-super-sub-channel

- line `122-super-sub-channel` / run `r20261209T035636Z-122a` / stage `analyze` / stage_attempt **4**
- 归并者：stage-integrator（确定性归并；不重新分析、不重派发、不重规划）
- 归并顺序（声明序，逐字遵守）：`analyze-r4-wp01` → `analyze-r4-wp02`；节内 finding id 字典序
- 输入（2 份，均 `exit=0` 且含显式异常行）：
  - `test-evidence/analyze/r4-wp01-findings.md`（读域：requirements / checklists / 特性注册表）
  - `test-evidence/analyze/r4-wp02-findings.md`（读域：contracts / tasks）
- 口径 owner：`skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- 验证波：本轮新增 **0 CRITICAL / 0 HIGH**，按 owner §5.5 免独立验证波；第 3 轮 C/H 判定为包内直接复算判定（非新增 finding，同样不需验证波）
- 本阶段只读：未提交、未推送、未修改任何输入文件与制品；唯一写面为本文件

## 0. 汇总（三类汇总 + 门判定）

### 0.1 汇总一：本轮新增 findings 严重级统计

| 严重级 | wp01 | wp02 | 合计 |
|---|---|---|---|
| CRITICAL | 0 | 0 | **0** |
| HIGH | 0 | 0 | **0** |
| MEDIUM | 0 | 1 | **1** |
| LOW | 2 | 2 | **4** |
| **合计** | **2** | **3** | **5** |

- wp01 新增 = `r4-wp01-F001` / `r4-wp01-F002`（均 LOW，均由第 3 轮修复引入）。
- wp02 新增 = `r4-wp02-F001`（MEDIUM）/ `r4-wp02-F002` / `r4-wp02-F003`（均 LOW），合计 3 条。
- 派发简报将 wp02 新增记为「1 M / 0 L」，与包输出（1 M / 2 L）不符；按「输入 findings 为权威」采用包输出计数，见 §5 `ANOMALY-04`。该差异只涉及 LOW，门判据（新增 C/H = 0）不受影响。

### 0.2 汇总二：第 3 轮归属本轮的 C/H 逐条判定（3 条，全部 resolved）

| 序 | ID | 第 3 轮级 | 本轮判定 | 证据指针（一句话复述） |
|---|---|---|---|---|
| 1 | `r3-wp01-F001` | HIGH | **resolved** | SC-004 `requirements.md:324` 已按 `channel_preference` 把「支持但载体形态不可采纳」维拆为 `auto` / `stdio-only` 两格并各自钉死唯一理由取值（`auto` 格按 FR-032 `:219`；`stdio-only` 格按 FR-003 `:175` 第 1 步固定值 `declared-stdio-only`，载体形态读数只进能力读数指针），与 FR-013 `:191`（仅 `auto` 适用）逐句相容；US3 Independent Test `:104` 已同步为按 SC-004 逐格理由规则核对。原两种互斥读法均消除。 |
| 2 | `r3-wp01-F002` | HIGH | **resolved** | 度量口径新增专条 `requirements.md:319` 给出 SC-005「第二份定义性正文计数 = 0」的完整可复算结构——(a) repo scan 内排除第一份定义 owner 页；(b) 规范语气成员枚举或判定语义；(c) 非让渡声明；判读方式、逐命中归类与例外集 (i)–(iv) 整体沿用 SC-001 规则，并写明扫描范围 / 计数文件集 / 计数单位 / 判据；`:308` owner 列举已纳入 SC-005，`:325` 证据指针同步为「检索命令、其输出及逐命中归类记录」；例外 (iv) 显式适用句（`:319` 与 `:314` 文件类清单逐字一致）消除 contracts/ 构成第二份定义的跨域风险。 |
| 3 | `r3-wp03-F001` | HIGH | **resolved** | 谓词统一为 `channel = stdio ∧ capability_reading = supported ∧ channel_reason ≠ declared-stdio-only` 判红并带合法 carve-out：C-080 末句 `contracts/channel-owner.contract.md:67`、C-006 守卫 `:97`、C-080 逆样本守卫 `:100`、C-038 `contracts/channel-selection.contract.md:17`、C-038 守卫 `:54` 一致，C-080 明写「与 C-006 守卫的判定同一」；机械复核读域内 `capability_reading = supported` 共 **8** 处全部带 `channel_reason` 作用域。执行载体补入 T005（`tasks.md:127`，夹具先于红跑可得）与 T019（`:207`）/ T053（`:331`）断言；`T005 ∈ ancestry(T013)`、`T005 / T012 ∈ ancestry(T018)` 以 109 条 `blockedBy` 边复算为真。 |

- 计数：**resolved 3 / partially-resolved 0 / unresolved 0 / invalidated-by-change 0**。
- 承接说明：第 2 轮 `E-24`（partially）的子义务 ②、③ 即上述 `r3-wp01-F001` / `r3-wp01-F002`（子义务 ① 已于第 3 轮关闭），本轮均 resolved → **`E-24` cumulative resolved**，第 2 轮本线 C/H 至此无残留。

### 0.3 汇总三：本轮 MEDIUM/LOW 完整清单（5 条）与建议处置

| ID | 级 | 一句话 | 建议处置 |
|---|---|---|---|
| `r4-wp01-F001` | LOW | 详情文件头 `:8` 已声明第 3 轮修复，但 Status Tracking（`:88`）与索引 `features.md:131` 末条仍止于第 2 轮，同一变更的声明与记录粒度不一致（状态 / 日期无冲突）。 | 下一次修复向详情 `:83`–`:88` 追加第 3 轮记录行并同步索引 122 行末条；纯记录补写，无状态或日期漂移需改。 |
| `r4-wp01-F002` | LOW | SC-005 新判别规则 `requirements.md:319` 重抄例外 (iv) 的六个文件类清单（owner 在 `:314`），构成 drifting copy。 | 删除 `:319` 后半句再抄列，保留「允许例外集 (i)–(iv) 整体沿用该规则」的指针引用即可。 |
| `r4-wp02-F001` | MEDIUM | C-055 ③（`contracts/engineering-discipline.contract.md:11`）要求「实现前」逐成员对照，但唯一产出 / 复算对照表的 T038（`tasks.md:291`）/ T057（`:339`）均在 US1–US4 实现之后执行，全任务图无「实现前」载体或证据落点。 | 需一次二选一裁定：优先在 US1 前补一行实现前对照任务（保留契约「实现前」语义与证据面句），或将义务后移为结构审计时点并同步改写 C-055 ③；裁定前不得视为已覆盖。 |
| `r4-wp02-F002` | LOW | `tasks.md:354` 把 T060 记为「不产出变更集成员的纯验证行」，但 T060（`:193`）保留「不满足时 MUST 就地补齐并同步镜像对」写入分支，覆盖理由与行文互斥（阶段序缓解，无执行序矛盾）。 | 把 `:354` 与 §9 `:530` 改为「T061–T063 为纯验证行；T060 保留条件写入分支但不在 T038 祖先集内」或等价措辞。 |
| `r4-wp02-F003` | LOW | C-038 将该读数维按 `channel_preference` 改为两格后，channel-owner 的 C-080 中句（`:67`）与 C-006 守卫（`:97`）仍以单数「该格」指称，与两格定义不一致（逐格取值仍唯一）。 | 两处改为「该两格 / 该维的两格」与 C-038（`channel-selection.contract.md:17` / `:54`）对齐；行为取值不变。 |

### 0.4 门判据读数与门判定

| 读数 | 数值 |
|---|---|
| **本轮新增 CRITICAL + HIGH 条数** | 0 + 0 = **0** |
| **第 3 轮 C/H 中 unresolved 条数** | **0**（3 条判定全部 resolved） |

**门判定：pass。** 两项同为 0。注记：新增 MEDIUM 1 / LOW 4 与 §3 的遗留项不入门判据，但均转入修复清单；`pass` 仅对本条门判据成立，不读作整个 analyze 阶段无开放项。

### 0.5 免验证波声明

本轮新增无 CRITICAL/HIGH，§0.2 的 3 条第 3 轮 C/H 判定由包内直接复算给出（非新增 finding），按 owner §5.5 不触发独立验证波；本报告 §0.2 判定即包内判定，未经第三方 verdict 复核。

## 1. analyze-r4-wp01 — 读域：`requirements.md`（416 行）；`checklists/`（两份）；`.specify/features.md`（表头与 122 行）；`.specify/features/122-super-sub-channel.md`（88 行）

- `exit=0`；含显式异常行（输入 §8，见本报告 §5 `ANOMALY-01`）；本节新增 findings **2 条**（0 C / 0 H / 0 M / 2 L）
- 节内排序：finding id 字典序
- 包内机械读数摘要：FR 35 / SC 13（连续无缺号）；验收场景 24 / Edge Cases 13 / Assumptions 8 / RS 10 / EP 7；SC `承载：` 去重覆盖 27 条 FR + 8 条由验收场景承载 = 35/35，无悬空引用；`checklists/requirements.md` 17/17 `[x]`；`requirements-quality-20261209.md` 40 条未勾（16 条带 `Gap`，伞形处置 raised-as-finding `F-37`，仍未关闭）；`features.md` 表头单组 2026-12-09 / 117 且数据行 117 条一致；三处 Status = `Planned` 一致。
- 第 3 轮本包 C/H：2 条（`r3-wp01-F001` / `r3-wp01-F002`），本轮均 resolved（§0.2 序 1–2）；第 2 轮 `E-24` 随之 cumulative resolved。

| ID | 严重级 | 类别 | 位置 | 主张与证据（含指针） | 传播面 |
|---|---|---|---|---|---|
| `r4-wp01-F001` | LOW | 特征元数据不完整（G） | `.specify/features/122-super-sub-channel.md:8` vs `:83`–`:88`；旁证 `.specify/features.md:131` | 第 3 轮修复把详情文件 `Last Updated` 改为「requirements：analyze 第 3 轮回环修复」（`:8`），但 Status Tracking 最后一行为第 2 轮记录（`:88`，第 1 / 第 2 轮各有具名行 `:87` / `:88`），索引 122 行 `Last Updated` 格末条亦止于第 2 轮；不一致由 `cf4147b0b` 只更新文件头引入（此前两处同止于第 2 轮）。状态、日期、ID / 名称无冲突。 | none（注册表 / 详情为终端记录，无下游继承）→ 按封顶规则取 LOW |
| `r4-wp01-F002` | LOW | 重复 / 单一真源（A） | `requirements.md:319` vs `:314` | 新增 SC-005 判别规则在「与 SC-001 规则的关系」句再次抄列例外 (iv) 的六个文件类（requirements / plan / research / data-model / contracts / tasks），owner 是 `:314`；两处当前逐字一致，但改例外 (iv) 需同改两处，构成 drifting copy；前半句「例外集 (i)–(iv) 整体沿用该规则」已覆盖其意，再抄列属可删冗余。由 `cf4147b0b` 新增。 | SC-005 判据 → 验证门（若两处漂移，命中归类可能按旧清单执行） |

## 2. analyze-r4-wp02 — 读域：`contracts/`（6 份 / 82 条款）；`tasks.md`（535 行 / 62 任务行）

- `exit=0`；含显式异常行（输入 §7 两条，见本报告 §5 `ANOMALY-02` / `ANOMALY-03`）；本节新增 findings **3 条**（0 C / 0 H / 1 M / 2 L）
- 节内排序：finding id 字典序
- 包内机械核对摘要（复算，可复现）：契约条款 82 唯一、C-001…C-082 无缺号 / 重号；追溯表 82 行与定义双射；`[green:]` 82 真实 tag / 82 唯一（契约, 条款）/ 0 dangling / 0 collision；任务行 62（T004 已删除）；`blockedBy` 109 条边（修复前 110，`2cbba42df` 删除 T060→T013 一条）0 环 / 0 前向引用；T038 祖先集覆盖 § Phase Dependencies 声明的 17 行；`capability_reading = supported` 8 处谓词作用域 8/8 通过；契约头 FR 并集 = FR-001…FR-035。残留：C-022 追溯表 FR 列缺 FR-021（→ 第 2 轮 `F-50` 仍 open）。
- 第 3 轮本包 C/H：1 条（`r3-wp03-F001`），本轮 resolved（§0.2 序 3）。

| ID | 严重级 | 类别 | 位置 | 主张与证据（含指针） | 传播面 |
|---|---|---|---|---|---|
| `r4-wp02-F001` | MEDIUM | inconsistency（时点义务与证据落点互斥；由 `r3-wp03-F004` 修复引入） | `contracts/engineering-discipline.contract.md:11`（C-055 ③ 与新增「证据面」句）↔ `tasks.md:291`（T038）、`:339`（T057）；参证 `:151`（T008） | C-055 ③ 规范性句要求「**实现前** MUST 逐成员对照」，新增证据面句要求对照表作为结构审计读数的一部分落盘；但全文件唯一产出 / 复算该对照表的 T038（US5，Phase 6）与 T057（Phase 7 收口）均在 US1–US4 实现之后执行，T008 只承担「相反判定时具名记录差异」的条件义务。机械检索：`逐成员对照` 在 tasks.md 仅命中 T038 / T057（及 §9 处置记录 `:532`）。原缺陷的证据面部分已补，本条是其修复后残留的时点冲突。 | 计划 → 任务 / 实现（SC-007 结构审计证据可在未做实现前对照的情况下事后生成；实现阶段对照产物无落点、不可核） |
| `r4-wp02-F002` | LOW | inconsistency（覆盖理由不实；由 `r3-wp03-F005` 修复引入） | `tasks.md:354`（§ Phase Dependencies · US5 行）· `:530` / `:533`（§9）↔ `:193`（T060） | 修复把 US5 依赖理由改写为「T060 / T061 / T062 / T063 为验证行，只写 `verification.md` 读数、不产出变更集成员」，对 T061–T063 成立，对 T060 不成立：T060 保留「不满足时 MUST 就地补齐并同步镜像对」分支，可写 `shared/definitions/superagent-definitions.md`（Expected Artifact Set 第 13 行，`tasks.md:60`）与 `scripts/python/channel-probe.py`（第 15 行，`:62`）并做镜像同步，即产出变更集成员；§9「T060 改为纯验证行」记录与 T060 行文互斥。运行期影响受 Phase 3 → Phase 6 阶段序缓解，不构成执行序矛盾。 | 任务 → 实现（依赖理由被读作覆盖证明；T038 祖先集排除 T060 的理由字面不成立） |
| `r4-wp02-F003` | LOW | inconsistency（指称漂移；由 `r3-wp03-F001` 修复引入） | `contracts/channel-owner.contract.md:67`（C-080 中句「夹具矩阵的该格」）· `:97`（C-006 守卫「矩阵中的「支持但载体形态不可采纳」格」）↔ `contracts/channel-selection.contract.md:17` / `:54`（「该两格 / 该维的两格」） | C-038 已将该读数维从单格表述改为「按 `channel_preference` 分两格判定」并全篇用「该两格」，但 channel-owner 两处引用未同步，仍以单数「格」指称，与两格定义不一致。行为面无分歧：两格的逐格通道与 `channel_reason` 由 C-006 封闭表与 C-038 两格句唯一确定，本条只影响指称与守卫叙述精确性。 | 契约 → 测试 / 实现（守卫与夹具作者可能把「只作选择规则层夹具输入」的说明只读作单格；逐格取值仍唯一） |

## 3. 非门输入的遗留处置（转修复清单）

### 3.1 第 3 轮 MEDIUM/LOW 处置（wp02 §3 转录）

| 第 3 轮 ID | 严重级 | 处置 | 读数（一句话） |
|---|---|---|---|
| `r3-wp03-F002` | MEDIUM | **fixed** | 夹具产出移入 T005（`:127`），T012 改指 T005（`:173`），T060 `blockedBy` 改为 T008,T014,T017（`:193`）；闭包复算为真。 |
| `r3-wp03-F003` | MEDIUM | **fixed** | C-022 与 T034 / T038 / T057 / T041 删除成员计数并加「MUST NOT 内联成员计数」；活跃文本零计数残留（仅日期化记录 `:451` 保留）。 |
| `r3-wp03-F004` | MEDIUM | **fixed（证据面）** | C-055 补证据面（`:11`）、T008 补差异记录义务（`:151`）、T038 / T057 补对照表与复算（`:291` / `:339`）；时点残点另立 `r4-wp02-F001`。 |
| `r3-wp03-F005` | LOW | **partially-fixed** | `:354` 所列 17 行经闭包复算全部 ∈ `ancestry(T038)`；T060 排除理由仍不实，另立 `r4-wp02-F002`。 |

### 3.2 第 2 轮遗留（本线要求 / 契约 / 任务域；沿用两包本轮复核读数）

| 第 2 轮 ID | 级 | 状态 | 读数（一句话） |
|---|---|---|---|
| `G-03` / r2-wp01-F008 | MEDIUM | resolved | 详情 `:31` 已更新为 82 条款；`:86` 的 58/79 属 dated 阶段记录。 |
| `G-04` / r2-wp01-F011 | MEDIUM | resolved | `features.md` 表头收敛为单组 2026-12-09 / 117，数据行实测 117 一致。 |
| `F-37` / r2-wp01-F012 | MEDIUM | partially | `:6` / `:7` / `:118` 已重章；40 条条目正文仍为旧版读数与旧行号锚点，Notes `:113` / `:114` 旧读数未清。 |
| `F-35` / r2-wp01-F007 | MEDIUM | unresolved | RS-006 `:278` `Joint acceptance` 仍只列 FR-015 七成员中的 4 项（缺 ② 退出记录 / ⑤ 卡死处置 / ⑥ 结算值域）。 |
| `F-36` / r2-wp01-F010 | MEDIUM | unresolved | FR-004 `:176` schema 校验者与详情 `:51`「判定引擎及其契约测试零改动」关系未裁；引擎内容 cross-domain 未核。 |
| `C-19` / r2-wp01-F009 | MEDIUM | unresolved | US3 AS1 `:108` 仍未按 US4 AS2–AS4 体例标「本线不执行」。 |
| `E-27` / r2-wp01-F013 | MEDIUM | unresolved | Clarifications 第 1 场修复会话的处置记录覆盖缺口未变；新增第 3 轮会话块（`:410`–`:416`）只记第 3 轮 2 HIGH + 三处过期读数。 |
| `wp01-F033`（第 1 轮） | LOW | unresolved | 详情 `:18` `Latest Review` 仍写「this feature is at the clarify stage」。 |
| `F-38` / r2-wp01-F014 | LOW | resolved（文档化） | `:7` 已行内说明 417 = 416 + 1 的校验器口径；校验器 `+1` 语义本身仍在读域外。 |
| `F-48`（C-024 ④b/④c 与 C-009 表一/表二） | MEDIUM | open | 本轮 diff 未触碰 C-024 / C-009。 |
| `B-22`（`::` 缩写解析规则） | MEDIUM | open | 6 份契约仍未定义，未在本轮修复范围。 |
| `F-49`（`[P]` + `blockedBy` 并存） | MEDIUM | open | 21 行并存，§ Format 仍未定义并存语义。 |
| `A-13`（C-015「transport 或通知通道」） | MEDIUM | open | `channel-owner.contract.md:57` 原文未改。 |
| `A-14`（T034/T038/T057「8 项」与 T041「7 项」） | MEDIUM | **fixed** | 由 `2cbba42df` 清除；仅日期化记录 `tasks.md:451` 保留计数。 |
| `F-50`（C-022 追溯表 FR 列缺 FR-021） | MEDIUM | open | `capability-probe.contract.md:47` 追溯行仍为 FR-008, FR-011。 |
| `B-23`（C-001 扫描范围 / `.specify/features/**` 归属） | MEDIUM | open | C-001 原文未改。 |
| `F-51`（C-016 以 C-031 的测试为唯一计划测试） | MEDIUM | open | 可追溯性表未改（tasks 侧按 T012 双断言组缓解）。 |
| `F-52`（两个 `…on_both_channels` 测试名） | MEDIUM | open | `carrier-and-settlement.contract.md` 表未改。 |
| `E-32`（GATE-5 awk 不校验 red-run 块数） | MEDIUM | open | GATE-5（`tasks.md:34`）未改。 |
| `E-33`（§ Notes 绿点收口双断言义务无对应文本） | MEDIUM | open | § Notes（`tasks.md:422` 起）未改。 |
| `F-53`（T004 跳号与 T059–T063 文件序倒置） | LOW | open | 62 任务行仍无 T004。 |
| `F-54`（C-080 / C-081 / C-082 跨契约文件序） | LOW | open | 条款分布未改。 |
| `F-55`（裸相对路径） | LOW | open | T011 与 GATE-2 等原文未改。 |

## 4. 输入完整性核对（归并者）

| 核对项 | wp01 | wp02 |
|---|---|---|
| `exit` / 显式异常行 | 0 / 有（1 条，§5 `ANOMALY-01`） | 0 / 有（2 条，§5 `ANOMALY-02` / `-03`） |
| 头部统计与正文 finding 逐条一致 | 一致（0/0/0/2 ↔ F001–F002） | 一致（0/0/1/2 ↔ F001–F003） |
| 第 3 轮 C/H 判定与头部统计一致 | 一致（2/2 resolved） | 一致（1/1 resolved） |
| 与派发简报的偏差 | 无 | 新增 LOW 计数：简报 0 vs 包输出 2（`ANOMALY-04`，按包输出归并） |

- 跨包重复抑制：无。两包读域文件级互斥（wp01 = requirements / checklists / 注册表；wp02 = contracts / tasks）；包间边界指针（如 C-038 → SC-004、SC-006/SC-007 的跨域引用）按输入声明的 cross-domain 边界原样保留，归并者不重判。
- 归并者未重新打开任何制品；本核对仅消费两份 findings 的自述读数与包间一致性结构。

## 5. 异常记录（输入披露 3 条 + 归并者披露 1 条）

- `ANOMALY-01`（wp01 §8，转录）：派发简报的 touched-loci 将 `.specify/features.md` 的「122 行」列为 `cf4147b0b` 的改动面，但该提交 diff 只改表头四行、未触碰 122 行；wp01 已对表头与 122 行一并全量重读，无判定依赖该差异，无需纠正或裁定。
- `ANOMALY-02`（wp02 §7，转录）：分配基线 `r3-wp02-findings.md` 的自述读域为 plan / data-model / quickstart / feature-ref，与本轮读域 contracts / tasks 不同；wp02 已以第 3 轮同域包 `r3-wp03-findings.md` 为域基线（分配意图 = 第 3 轮同域包），属本地纠正，未越域。
- `ANOMALY-03`（wp02 §7，转录）：`2cbba42df` 提交标题记「1 HIGH + 2 MEDIUM + 1 LOW」，但 §9 处置表与 diff 显示同批还包含 `r3-wp03-F004`（MEDIUM），实际为 1 HIGH + 3 MEDIUM + 1 LOW；提交消息计数为记录偏差，不影响任何判定。
- `ANOMALY-04`（归并者）：派发简报将 wp02 本轮新增记为「0 C / 0 H / 1 M / 0 L」，而包输出（`r4-wp02-findings.md` §0 / §2）为 1 M + 2 L（`r4-wp02-F002` / `r4-wp02-F003`）合计 3 条。按「输入 findings 为权威」的归并口径采用包输出计数；差异只涉及 LOW，门判据（新增 C/H = 0）不受影响。判据应用：纠正（唯一读法、局部可逆、未证伪任何下游前提、未越本动作范围），已就地执行并在此披露。

## 6. 读过的文件（只读）

- `test-evidence/analyze/r4-wp01-findings.md`（全文，128 行）
- `test-evidence/analyze/r4-wp02-findings.md`（全文，125 行）
- `test-evidence/analyze/merged-report-r2.md`（头部 §0，体例参照）
- `test-evidence/analyze/` 目录清单（文件名与时间戳核对）

## 7. 写面与阶段声明

- 唯一写面：本文件。未提交、未推送、未修改任何输入 findings、需求 / 计划 / 任务 / 契约 / 清单制品或注册表。
- 归并为本轮 analyze 的确定性收口：三类汇总（§0.1–§0.3）+ 门判定（§0.4，`pass`）+ 遗留转修复清单（§3）。