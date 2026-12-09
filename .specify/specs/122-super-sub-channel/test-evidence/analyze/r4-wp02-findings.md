# analyze-r4-wp02 findings — 122-super-sub-channel（第 4 轮增量复检）

- **line / run**: `122-super-sub-channel` / `r20261209T035636Z-122a` · **stage**: `analyze` · **stage_attempt**: 4 · **package**: `analyze-r4-wp02`
- **读域**（文件级，互斥）：`.specify/specs/122-super-sub-channel/contracts/`（6 份 / **82** 条款）、`.specify/specs/122-super-sub-channel/tasks.md`（535 行 / **62** 任务行）
- **口径 owner**：`skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- **严重级口径**：`propagation_surface` 为首字段，severity 由其派生（owner § Propagation surface governs the cap）
- **基线（只读）**：`test-evidence/analyze/r3-wp02-findings.md`（分配基线，自述读域为 plan / data-model / quickstart / feature-ref，本域内无 C/H）；`r3-wp03-findings.md`（第 3 轮与**本轮同读域**的包：contracts + tasks，其 5 条 finding 为本轮判定输入）；`r3-wp01-findings.md` 头部（仅确认其 2 条新 HIGH 属 requirements 域、不在本读域）；`r2-wp03-findings.md` / `merged-report-r2.md`（经 r3-wp03 §3 残留清单转引，正文未重读）。第 3 轮合并读数复核一致：新增 HIGH 3 = wp01 2 / wp03 1；第 2 轮 C/H → resolved 14 / partially 1（`E-24`，requirements 域）。
- **touched-loci**：`2cbba42df`（`git show` 的本读域 diff 全读：4 份契约 + tasks.md；该提交的 `test-evidence/repair-pt-r3-gates.txt` 为记录文件，不读）；`cf4147b0b`（requirements / checklists / 注册表）在读域外，由本轮 wp01 覆盖，本包不读、不判。
- **复用声明（读域外，具名；`2cbba42df --stat` 未包含该组路径）**：`plan.md` / `data-model.md` / `quickstart.md` / `feature-ref.md` / `research.md`（各制品本体本轮未读，沿用第 3 轮读数）；框架 owner 页 `shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`（本线未写、本提交未触碰，仅以指针出现在本读域，本包不核其正文）。
- **只读**：未提交、未推送、未修改任何制品；唯一写面为本文件；未派发子代理、未加载驱动技能、未写状态脊。

## 0. 头部统计

| 项 | 读数 |
|---|---|
| 第 3 轮归属本读域的 CRITICAL/HIGH | **0 CRITICAL + 1 HIGH**（`r3-wp03-F001`） |
| resolved | **1** |
| partially-resolved | 0 |
| unresolved | 0 |
| invalidated-by-change | 0 |
| 本轮新增 CRITICAL | 0 |
| 本轮新增 HIGH | 0 |
| 本轮新增 MEDIUM | **1**（`r4-wp02-F001`） |
| 本轮新增 LOW | **2**（`r4-wp02-F002` / `r4-wp02-F003`） |
| 本轮新增合计 | **3** |

- 本轮新增无 CRITICAL/HIGH，按 owner §5.5 不触发验证波；`r3-wp03-F001` 是判定而非新增 finding，同样不需验证波。
- 第 3 轮 wp02（plan / data-model / quickstart / feature-ref）的 4 条 MEDIUM 不在本读域，且 `2cbba42df` 未触碰其制品，本轮不复判。

## 1. 第 3 轮 C/H 逐条判定

### `r3-wp03-F001`（HIGH，inconsistency）→ **resolved**

- **原主张三分量**：① `channel = stdio` 且 `capability_reading = supported` 的禁止谓词无 `channel_reason` 作用域，把 C-006 首格的合法 stdio-only 形态一并判红；② C-080 末句把该形态限定为「矩阵之外」而 C-006 守卫无条件判红，同句互斥；③ C-006 守卫新增逆样本在 T053 守卫核对清单无执行载体。
- **证据（当前读数）**：
  - ①+② 已闭合：C-080 末句（`contracts/channel-owner.contract.md:67`）与 C-006 守卫（`:97`）、C-080 逆样本守卫（`:100`）、C-038 条款（`contracts/channel-selection.contract.md:17`）与 C-038 守卫（`:54`）统一为「`channel = stdio` 且 `capability_reading = supported` 且 `channel_reason ≠ declared-stdio-only`」判红，并给出合法 carve-out（`channel_reason = declared-stdio-only` 的 stdio-only 压制格 MUST NOT 判红）；C-080 明写「与 C-006 守卫的判定同一」。机械复核：读域内 `capability_reading = supported` 全部 **8** 处（channel-owner:67/:97/:100、channel-selection:17、tasks:127/:207/:331/:529）均带 `channel_reason` 作用域，无残留的无作用域谓词。
  - ③ 已闭合：`tasks.md:127`（T005）在 Setup 同时产出 C-080 载体形态不可采纳逆样本夹具与 C-006 守卫矩阵外形态逆样本记录，并声明「MUST 在红跑行与全绿行之前可得」；`tasks.md:207`（T019）为 C-006 守卫两种形态各写断言（矩阵外逆样本转红、矩阵内合法记录不判红）；`tasks.md:331`（T053）守卫核对清单补入该逆样本与「不判红」正样本。顺序机械复核：`T005 ∈ ancestry(T013)`、`T005 / T012 ∈ ancestry(T018)`（`blockedBy` 闭包以 109 条边复算），夹具先于红跑可得。
- **证据边界（cross-domain）**：C-038 新增句把「逐格理由规则」按指针交给 `requirements.md` SC-004（`cf4147b0b` 修复后的要求侧判据），该文件不在本读域，本包只判定契约/任务侧的谓词一致性与执行载体，不判定 SC-004 正文与 C-038 的逐格取值是否一致。

## 2. 本轮新增 finding

### r4-wp02-F001 — C-055 ③ 的「实现前」对照义务无实现前载体，唯一证据落在实现后的结构审计

- **id**: `r4-wp02-F001`
- **severity**: MEDIUM
- **category**: inconsistency（时点义务与证据落点互斥；由 `r3-wp03-F004` 的修复引入）
- **artifact**: `contracts/engineering-discipline.contract.md:11`（C-055 ③ 规则与新增「证据面」句）↔ `tasks.md:291`（T038）、`:339`（T057）；参证 `tasks.md:151`（T008）
- **statement**: 修复为 C-055 ③ 新增的证据面句要求「③ 的逐成员对照表 MUST 作为结构审计读数（SC-007 的证据指针）的一部分落盘」，但全文件唯一产出/复算该对照表的两行是 T038（US5，Phase 6，「变更集结构审计读数」）与 T057（Phase 7 收口行），均在 US1–US4 实现落位**之后**执行；T008 只承担「相反判定时具名记录差异」的条件义务，不产出对照表。C-055 ③ 的规范性句同时要求「**实现前** MUST 逐成员对照」——该时点在全任务图中没有任何执行载体或证据落点，实现阶段无法核对对照是否先于实现完成。
- **evidence**: `engineering-discipline.contract.md:11`「③ 比对规则：实现前 MUST 逐成员对照——把 FR-021 的每个成员映射到 owner 页词表中语义最近的条目（或「无对应」）…**证据面**：③ 的逐成员对照表 MUST 作为结构审计读数（SC-007 的证据指针）的一部分落盘」；`tasks.md:291`「并产出 C-055 ③ 的逐成员对照表…映射表落同一笔记文件」；`tasks.md:339`「复算 C-055 ③ 的逐成员对照表」；机械检索：`逐成员对照` 在 tasks.md 仅命中 T038 / T057（及 §9 处置记录 `:532`），实现行 T008（`:151`）只含差异记录义务。原缺陷（第 3 轮 `F004`：无任何执行载体）的证据面部分已补，本条是其修复后残留的时点冲突。
- **propagation_surface**: 计划 → 任务 / 实现（SC-007 的结构审计证据可在未做「实现前」对照的情况下事后生成；实现阶段的对照产物无落点、不可核）

### r4-wp02-F002 — US5 依赖行把 T060 记为「不产出变更集成员」的纯验证行，但 T060 保留就地补齐写入分支

- **id**: `r4-wp02-F002`
- **severity**: LOW
- **category**: inconsistency（覆盖理由不实；由 `r3-wp03-F005` 的修复引入）
- **artifact**: `tasks.md:354`（§ Phase Dependencies · US5 行）· `:530` / `:533`（§9 处置表）↔ `:193`（T060）
- **statement**: 修复把 US5 依赖理由改写为「T060 / T061 / T062 / T063 为验证行，只写 `verification.md` 读数、不产出变更集成员」，用以说明 T038 的 `blockedBy` 祖先集为何不含这四行。该陈述对 T061–T063 成立，对 T060 **不成立**：T060 仍保留「不满足时 MUST 就地补齐并同步镜像对」分支——该分支可写 `shared/definitions/superagent-definitions.md`（Expected Artifact Set 第 13 行，`tasks.md:60`）与 `scripts/python/channel-probe.py`（第 15 行，`:62`）并做镜像同步，即产出变更集成员。「T060 改为纯验证行」的 §9 记录与 T060 行文互斥。运行期影响受 Phase 3 → Phase 6 的阶段序缓解（T060 先于 T038），故不构成执行序矛盾。
- **evidence**: `tasks.md:354`「T060 / T061 / T062 / T063 为验证行，只写 `verification.md` 读数、不产出变更集成员」；`tasks.md:193`「…本行核对 T008 落地的 owner 页通道节表二…、T014 落地的探测脚本按 C-080 判定可采纳性（**不满足时 MUST 就地补齐并同步镜像对**：`python3 scripts/python/sync-mirrors.py --write --only shared --only scripts`…）」；`tasks.md:530`「T060 改为纯验证行」。同类先例：第 3 轮 `r3-wp03-F005`（同一覆盖声明的错误，LOW）。
- **propagation_surface**: 任务 → 实现（依赖理由被读作覆盖证明；T038 祖先集排除 T060 的理由不成立于字面）

### r4-wp02-F003 — C-038 把「支持但载体形态不可采纳」维拆成两格后，channel-owner 两处仍以单数「格」指称

- **id**: `r4-wp02-F003`
- **severity**: LOW
- **category**: inconsistency（指称漂移；由 `r3-wp03-F001` 的修复引入）
- **artifact**: `contracts/channel-owner.contract.md:67`（C-080 中句「夹具矩阵的该格」）· `:97`（C-006 守卫「矩阵中的「支持但载体形态不可采纳」格」）↔ `contracts/channel-selection.contract.md:17`（「「支持但载体形态不可采纳」维按 `channel_preference` 分两格判定」/「该两格是选择规则层的夹具输入」）· `:54`（「该维的两格」）
- **statement**: 修复在 C-038 把该读数维从单格表述改为「按派发声明分两格」并全篇改用「该两格 / 该维的两格」，但未同步 channel-owner 的两处引用：C-080 中句仍写「（夹具矩阵的该格）」，C-006 守卫仍写「矩阵中的「支持但载体形态不可采纳」格」——在矩阵实际为两格的读法下，这两处单数指称与 C-038 的定义不一致。行为面无分歧：两格的逐格通道与 `channel_reason` 由 C-006 封闭表与 C-038 的两格句唯一确定，故本条只影响指称与守卫叙述的精确性。
- **evidence**: `channel-owner.contract.md:67`「选择规则层若收到「`supported` + 载体形态不可采纳」的组合（夹具矩阵的该格），MUST 按 C-006 落 `stdio` 并点名载体形态理由」；`:97`「…矩阵中的「支持但载体形态不可采纳」格只作选择规则层的夹具输入」；`channel-selection.contract.md:17`「…维按 `channel_preference` 分两格判定…该两格是选择规则层的夹具输入」；`:54`「「支持但载体形态不可采纳」维的两格按…核对（`auto` 格点名载体形态理由、`stdio-only` 格 = `declared-stdio-only`）」。
- **propagation_surface**: 契约 → 测试 / 实现（守卫与夹具作者可能把「只作选择规则层夹具输入」的说明只读作单格；C-006 / C-038 的逐格取值仍唯一）

## 3. 第 3 轮 MEDIUM/LOW 处置（residue；不参与 C/H 判定）

| 第 3 轮 ID | 严重级 | 处置 | 读数 |
|---|---|---|---|
| `r3-wp03-F002` | MEDIUM | **fixed** | 夹具产出移入 T005（`:127`），T012 指针改指 T005（`:173`），T060 `blockedBy` 改为 T008,T014,T017（`:193`），T060 不再产出夹具；`T005 ∈ ancestry(T013)`、`T005 / T012 ∈ ancestry(T018)` 机械复核为真 |
| `r3-wp03-F003` | MEDIUM | **fixed** | C-022（`capability-probe.contract.md:15`）删除「（5 项）」并加「MUST NOT 内联其成员计数」；T034 / T038 / T057 / T041 删除「（8 项）/（7 项）」并加同句纪律；机械检索：活跃任务/契约文本零成员计数残留（仅日期化处置记录 `tasks.md:451` 保留「（8 项）」，属 OSOT 日期化记录例外） |
| `r3-wp03-F004` | MEDIUM | **fixed（证据面）** | C-055 补证据面（`:11`）；T008 补差异记录义务（`:151`）、T038 / T057 补对照表与差异记录复算（`:291` / `:339`）；时点残点另立 `r4-wp02-F001` |
| `r3-wp03-F005` | LOW | **partially-fixed** | `:354` 所列 17 行（T005 / T006 / T008 / T009 / T014–T016 / T021–T024 / T012 / T019 / T027 / T034–T036）经闭包复算全部 ∈ `ancestry(T038)`；T060 的排除理由仍不实，另立 `r4-wp02-F002` |

## 4. 第 2 轮遗留 MEDIUM/LOW（本读域；沿用第 3 轮读数，本轮未覆盖、不重判）

| 第 2 轮 ID | 状态 | 读数 |
|---|---|---|
| `F-48`（C-024 ④b/④c 与 C-009 表一/表二） | open | 本轮 diff 未触碰 C-024 / C-009 |
| `B-22`（`::` 缩写解析规则） | open | 6 份契约仍未定义，未在本轮修复范围 |
| `F-49`（`[P]` + `blockedBy` 并存） | open | 机械复算 **21** 行并存，§ Format 仍未定义并存语义 |
| `A-13`（C-015 点名「transport 或通知通道」） | open | `channel-owner.contract.md:57` 原文未改 |
| `A-14`（T034/T038/T057「8 项」与 T041「7 项」） | **fixed** | 由 `2cbba42df` 清除；仅日期化记录 `tasks.md:451` 保留计数 |
| `F-50`（C-022 追溯表 FR 列缺 FR-021） | open | 复算：注解含 FR-021，追溯行（`capability-probe.contract.md:47`）仍为 FR-008, FR-011 |
| `B-23`（C-001 扫描范围 / `.specify/features/**` 归属） | open | C-001 原文未改 |
| `F-51`（C-016 以 C-031 的测试为唯一计划测试） | open | 可追溯性表未改（tasks 侧按 T012 双断言组缓解） |
| `F-52`（两个 `…on_both_channels` 测试名） | open | `carrier-and-settlement.contract.md` 表未改 |
| `E-32`（GATE-5 awk 不校验 red-run 块数） | open | GATE-5（`tasks.md:34`）未改 |
| `E-33`（§ Notes 绿点收口双断言义务无对应文本） | open | § Notes（`tasks.md:422` 起）未改 |
| `F-53`（T004 跳号与 T059–T063 文件序倒置） | open | 62 任务行仍无 T004 |
| `F-54`（C-080 / C-081 / C-082 跨契约文件序） | open | 条款分布未改 |
| `F-55`（裸相对路径） | open | T011 与 GATE-2 等原文未改 |

## 5. 本轮机械核对（复算，可复现）

| 核对项 | 读数 | 结论 |
|---|---|---|
| 契约条款定义 | **82** 唯一（channel-owner 20 / capability-probe 15 / channel-selection 12 / carrier 10 / engineering 16 / research 9）；C-001…C-082 无缺号、无重号；各文件内文件序单调 | 通过 |
| 可追溯性表 | **82** 行，与 82 条定义双射（0 缺 / 0 冗） | 通过 |
| `[green:]` 认领 | **82** 真实 tag（另有 1 处 § Format 示例不计）/ 82 个唯一 `(契约, 条款)` / 0 dangling / 0 collision / 82 条款全覆盖；各契约内条款序单调 | 通过 |
| 任务行 | **62**（T001–T003、T005–T063；T004 已删除） | 与 brief 一致 |
| `blockedBy` 图 | **109** 条边 / 52 行带标签（修复前 110，`2cbba42df` 删除 T060→T013 一条）；0 不可解析 / 0 自环 / 0 环 / 0 前向引用 | 图自身无缺陷 |
| T038 祖先集 | 覆盖 § Phase Dependencies 声明的 17 行（T005 / T006 / T008 / T009 / T014–T016 / T021–T024 / T012 / T019 / T027 / T034–T036）；T060–T063 不在其中（与声明一致） | 所列行为真；T060 理由见 `F002` |
| F001 谓词作用域 | `capability_reading = supported` 8 处全部带 `channel_reason ≠ declared-stdio-only` | 通过 |
| 契约头 FR vs 条款体并集 | 6/6 份相等（21/8/12/7/11/4）；跨契约并集 = FR-001…FR-035 | 通过 |
| 条款注解 vs 追溯表 FR 列 | **1** 处不一致：C-022（注解含 FR-021，追溯行缺）→ `F-50` 残留 | 未修（residue） |
| 陈旧计数残留 | 活跃条款/任务文本零「六格 / 五阶 / 79 条款 / 31 FR / （5|7|8 项）」；仅 §2/§8 日期化处置记录保留改前读数 | 合规 |

## 6. 边界与未执行项

- **cross-domain（不作判定，具名交归并者）**：`requirements.md` 的 SC-004 逐格理由规则、SC-005 度量口径与 FR-003 / FR-015 / FR-021 成员集（C-038、T005、T019、T026、T055 的指针目标；本包未读）；`plan.md` / `data-model.md` / `quickstart.md` / `feature-ref.md` / `research.md`（复用第 3 轮读数，未重读、未重判）；框架 owner 页正文。
- **未执行**：子代理派发、pytest、`validate-tasks.py` / `account-clause-coverage.py`；机械读数以只读内联 Python 复算（条款 / 追溯 / green / 任务行 / `blockedBy` 闭包 / 谓词作用域）。
- 本轮新增 3 条均为 MEDIUM/LOW → 按 owner §5.5 无需新增验证波；§1 的判定与证据指针供归并者复核。
- 本文件是唯一写面；未越域作判定，未修改任何制品。

## 7. 异常行

- `ANOMALY:` 分配基线 `r3-wp02-findings.md` 的自述读域为 plan / data-model / quickstart / feature-ref，与本轮读域 contracts/tasks 不同；第 3 轮与本读域同域的是 `r3-wp03-findings.md`（头部自述读域即 contracts + tasks）。已以其为域基线（分配意图 = 第 3 轮同域包），r3-wp02 仍按分配读取并确认本域内无 C/H——本地纠正，未越域、未需裁定。
- `ANOMALY:` `2cbba42df` 提交标题记「1 HIGH + 2 MEDIUM + 1 LOW」，但 §9 处置表与 diff 显示同批修复还包含 `r3-wp03-F004`（MEDIUM），实际为 1 HIGH + 3 MEDIUM + 1 LOW；提交消息计数为记录偏差，不影响本包任何判定。