# analyze-r3-wp02 findings — 122-super-sub-channel（第 3 轮增量复检）

- **line / run**: `122-super-sub-channel` / `r20261209T035636Z-122a` · **stage**: `analyze` · **stage_attempt**: 3 · **package**: `analyze-r3-wp02`
- **读域**（文件级，互斥）：`.specify/specs/122-super-sub-channel/` 下 `plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`
- **口径 owner**：`skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- **严重级**：`propagation_surface` 为首字段，severity 由其派生（`detection-and-severity.md` § Propagation surface governs the cap）
- **基线输入（读域外，按分配授权读取）**：`test-evidence/analyze/merged-report-r2.md`（第 2 轮合并报告）、`test-evidence/analyze/r2-wp02-findings.md`（第 2 轮本包 findings）
- **touched-loci 复核方式**：对 `4d6177909` 仅取本读域四个文件的 diff（`git show 4d6177909 -- <四个路径>`）与路径受限的 `git log`；该提交其它文件的 diff 未读。`221529246`（仅 `tasks.md`）与 `863ad2a3c`（requirements / checklists / 注册表）不在本读域，未读。
- **复用声明（读域外路径，命名）**：`requirements.md`（FR-008 成员集与 SC-002 / SC-003 口径）、`contracts/channel-owner.contract.md`（C-006 / C-009 / C-080）、`contracts/channel-selection.contract.md`（C-035 / C-038）、`shared/definitions/superagent-definitions.md`（§ The super↔sub Protocol、§ Carrier Evidence 的 C3 行）、`skills/internal/create-team/SKILL.md` § Report —— 以上仅复用第 2 轮已落盘读数（merged-report-r2 §1–§4 及其引用链），本轮未重读；未计算内容 hash（计算需读域外文件，按读域约束不执行），以「路径 + 复用声明」具名。
- **读域限制**：`requirements.md`、`contracts/`、`research.md`、`tasks.md`、`checklists/`、`tests/`、`scripts/`、`shared/`、`skills/`、`.specify/features*` 均在读域外；需其内容才能定案的条目标 `cross-domain`，不判定其真值。
- **只读**：未提交、未推送、未修改任何制品；唯一写面为本文件。

## 0. 统计

| 项 | 读数 |
|---|---|
| 第 2 轮本读域 CRITICAL/HIGH 基线 | **1 HIGH**（`E-28` / `r2-wp02-F001`；merged-report-r2 §2） |
| resolved | **1** |
| partially-resolved | 0 |
| unresolved | 0 |
| invalidated-by-change | 0 |
| 本轮新增 CRITICAL | 0 |
| 本轮新增 HIGH | 0 |
| 本轮新增 MEDIUM | **4** |
| 本轮新增 LOW | 0 |
| 本轮新增合计 | **4** |

- 本轮新增无 CRITICAL/HIGH，按 owner §5.5 不触发验证波（MEDIUM/LOW 跳过验证）；`E-28` 是本轮判定而非新增 finding，同样不需要验证波。
- 第 2 轮本读域的 MEDIUM/LOW（12 条）不在本轮分配内复判；touched-loci 上的观察见 §3.2。

## 1. 第 2 轮 C/H 逐条判定

| 合并 ID | 原 ID | 严重级 | 判定 | 证据指针 |
|---|---|---|---|---|
| `E-28` | `r2-wp02-F001` | HIGH | **resolved** | `data-model.md:68`（写入方「恰为三处」；C3 经 C1/C2 复用同 label 证据；独立 `c3-team-seat` 形态归 `create-team/SKILL.md` § Report、不在交付面内、不声明第四写入方）· `plan.md:175`（`dispatch.sh` 为 writer）· `plan.md:140`（团队座位派发写入既有 attempt 记录）· `feature-ref.md:24`（同 `dispatch.sh`）· `plan.md:454`（§6 裁定：采用 plan / feature-ref 读法，「三处声明一致」） |

**判定说明**：第 2 轮主张的两种互斥写入方映射（data-model 的第四写入方 vs plan / feature-ref 的三写入方）已收敛为单一读法——`4d6177909` 删除 `data-model.md:68` 的第四写入方声明，改为「恰三处写入方」并在 `plan.md` §6 记录裁定；读域内三份制品不再对同一对象给出相反断言。机械复核：`create-team/SKILL.md` 在 data-model 中只作为 c3 记录形态的规则 owner 出现，不再列为写入方；`plan.md` 与 `feature-ref.md` 的交付面均不含该文件。

**跨域残点（不影响 resolved）**：该裁定依赖两点读域外事实——owner 页 § Carrier Evidence 的 C3 行与 `create-team/SKILL.md` § Report 的既有规则（复用第 2 轮读数，未重读、未重算 hash）；以及「独立 `c3-team-seat` 起点记录是否属于 SC-002 的『派发记录』」——后者在读域内不可判定，已另立 `r3-wp02-F004`（cross-domain）承接，不改变本条判定。

## 2. 本轮新增 finding

### r3-wp02-F001 — 三个制品新增「按指针引用」句，却同句复述 FR-008 成员集计数与两个成员语义标签

- **id**: `r3-wp02-F001`
- **severity**: MEDIUM
- **category**: 重复定义（duplication）
- **artifact**: `quickstart.md:67` · `data-model.md:97` · `feature-ref.md:110`
- **statement**: `4d6177909` 在三个制品各新增一句「按指针引用 / 不复述」的说明，但同一句内仍复述 `requirements.md` FR-008 封闭成员集的**成员计数（5 项）**；`quickstart.md:67` 另外以「成员 ④（状态面）与成员 ⑤（跨运行持久文件）」复述两个成员的语义标签。三处分别自述「本文件不复述」「MUST NOT 读作第二份成员集」「本表不复述」，与同句的计数/成员标签复述自相矛盾；该计数与成员语义的 owner 是 `requirements.md` FR-008 / SC-003（读域外，本轮未读，不断言数字真值）。
- **evidence**: `quickstart.md:67`「零副作用的封闭成员集（`requirements.md` FR-008 的 5 项）与成员 ①–⑤ 的逐成员判据按 `requirements.md` SC-003 指针引用（本文件不复述）；…成员 ④（状态面）与成员 ⑤（跨运行持久文件）的读数…」；`data-model.md:97`「…封闭成员集（5 项）…按指针引用、MUST NOT 读作第二份成员集…」；`feature-ref.md:110`「…封闭成员集（5 项）…本表不复述…」。三处均为 `4d6177909` 新增文本（本包对该提交的读域 diff 可复现）。同类先例：round-2 `A-14`（tasks 在指针句内硬编码成员计数，MEDIUM）。
- **propagation_surface**: SC-003（`feature-ref.md:110`，final）→ verification / implement 阶段的逐成员判据与契约测试；owner 成员集变更时三处计数与成员标签静默漂移。

### r3-wp02-F002 — 「支持但载体形态不可采纳」格的降级读数有两支（unsupported / undetermined），矩阵该行只给单一 `channel_reason`

- **id**: `r3-wp02-F002`
- **severity**: MEDIUM
- **category**: 内部不一致（inconsistency）
- **artifact**: `quickstart.md:92` · `quickstart.md:104` · `data-model.md:107` · `feature-ref.md:111`
- **statement**: 八格矩阵的 `auto` + 「支持但载体形态不可采纳」格期望 `channel_reason = capability-unsupported`（`quickstart.md:92`），而修复波新增的说明句写该情形「降级为 `unsupported` / `undetermined`」（`quickstart.md:104`、`data-model.md:107`）。按 `data-model.md:60` 的 `channel_reason` 封闭四值域与 `:48` 的「`undetermined` MUST 保守回退」规则，落 `undetermined` 的降级必须产出 `capability-undetermined-conservative`，与矩阵该行的 `capability-unsupported` 不能同时成立；且矩阵「读数格」列把封闭三值读数与「支持 + 不可采纳载体」这一组合场景混列（`feature-ref.md:111` 同），该行的记录级 `capability_reading` 取值因此未被单一化。
- **evidence**: `quickstart.md:92`（行 2 期望 `capability-unsupported`）；`quickstart.md:104`（「探测层按 C-080 把该情形降级为 `unsupported` / `undetermined`」）；`data-model.md:107`（同句「降级为 `unsupported` / `undetermined`」，并称该格期望 `stdio` + `capability_reason` 点名载体形态理由）；`data-model.md:60`（四值封闭域）；`data-model.md:48`（undetermined 保守回退）；`feature-ref.md:111`（SC-004「四个读数格」同列该组合）。C-080 / C-038 的条款原文在读域外（contracts），本包不判定其措辞；读域内可判定的是矩阵行与说明句不能同时满足 undetermined 子情形。该字面冲突的前身为 round-2 `F-39`（MEDIUM）。
- **propagation_surface**: SC-004（`feature-ref.md:111`，final）→ `test_channel_selection.py` 的八格夹具与断言；undetermined 子情形下该格的 `channel_reason` 不可唯一断言。

### r3-wp02-F003 — SC-005 证据面与 plan 宪法表以成员计数指称 owner 页两组封闭集合

- **id**: `r3-wp02-F003`
- **severity**: MEDIUM
- **category**: 重复定义（duplication）
- **artifact**: `feature-ref.md:112`（SC-005）· `plan.md:54`（行 XIV）
- **statement**: `4d6177909` 新增的 SC-005 证据面以「上行五要素与四类消息」两个**成员计数**指称 owner 页 § The super↔sub Protocol 的两组封闭集合，未按指针引用；`plan.md:54`（既有文本，本轮全量重检再次命中）在同一原则行以「下行七字段、上行五要素、四类消息、结算七值」四个计数声称「按路径引用，不复制」。计数的 owner 是 `shared/definitions/superagent-definitions.md`（本线未触碰；复用第 2 轮读数），副本在 owner 变更时静默漂移。SC-005 的计数复述为修复波引入；`plan.md:54` 为同类既有实例（非本提交引入，如实并列）。
- **evidence**: `feature-ref.md:112`（新增文本「…+ 上行五要素与四类消息的**定义源唯一性**…」）；`plan.md:54`（「…本 plan 与全部制品按路径引用，不复制下行七字段、上行五要素、四类消息、结算七值与载体证据表…」）。owner 页的 5 / 4 / 7 / 7 计数按第 2 轮 wp04 已落盘读数复用（merged-report-r2 §4），本轮未重读、未重算 hash。同类先例：round-2 `A-14`（MEDIUM）。
- **propagation_surface**: SC-005（`feature-ref.md:112`，final）→ verification；「定义源唯一性」判据的对象规模随计数漂移，且 plan 的宪法合规证据行自身违反其所声明的指针纪律。

### r3-wp02-F004 — E-28 裁定把独立 `c3-team-seat` 起点记录置于交付面外，但 SC-002 的判据面未排除该形态 — cross-domain

- **id**: `r3-wp02-F004`
- **severity**: MEDIUM（cross-domain；升级条件见下）
- **category**: 覆盖缺口（coverage-gap，cross-domain）
- **artifact**: `data-model.md:68` · `feature-ref.md:109`（SC-002）
- **statement**: `E-28` 的裁定把「独立 `c3-team-seat` 起点记录形态」判归 `create-team/SKILL.md` § Report 并置于本变更集交付面外（`data-model.md:68`），但 `feature-ref.md:109` 的 SC-002（final）判据面是「本特性引入后产生的派发记录的 `channel` / `channel_reason` / `capability_probe_ref` 三字段非空可解析」。读域内未定义该独立起点记录是否属于 SC-002 的「派发记录」，也未定义团队座位派发是否总是经 C1/C2 写入；SC-002 对 C3 载体形态的覆盖因此未在读域内闭合。
- **evidence**: `data-model.md:68`（「独立 `c3-team-seat` 起点记录形态归 `create-team/SKILL.md` § Report，该文件不在本变更集的交付面内…本变更集不为该形态声明第四写入方」）；`feature-ref.md:109`（SC-002 证据面逐字）。**cross-domain**：`create-team/SKILL.md` § Report 的记录语义与 owner 页 § Carrier Evidence 的 C3 行在读域外，复用第 2 轮读数、本轮未重读；本包只记录「交付面外」与「SC-002 判据面」两处断言之间的范围未对齐。**升级条件**：若编排者/后续读域裁定该起点记录属于 SC-002 的派发记录，本条升为 HIGH（final 判据存在未覆盖的载体形态）。
- **propagation_surface**: SC-002（`feature-ref.md:109`，final）→ tasks / verification 与团队座位派发实现；SC-002 的证据面可能对本线引入的 C3 记录形态不可满足。

## 3. 域内机械核对与 touched-loci 观察

### 3.1 计数（本包机械读数）

| 项 | 读数 |
|---|---|
| `quickstart.md` 八格矩阵数据行 | 8（4 × `auto` + 4 × `stdio-only`） |
| `data-model.md:68` 声明的写入方 | 3（`stage-runner.sh` / `dispatch.sh` / `run-agent/SKILL.md`） |
| `feature-ref.md` FR 行 / SC 行 | 35（FR-001…FR-035 连续）/ 13（SC-001…SC-013 连续） |
| `plan.md` Constitution Check 行 | 24（I…XXIV） |
| `data-model.md` 关系不变量 | 6 |
| `plan.md` Expected Artifact Set 数据行 | 32（表内 33 行含表头） |
| `feature-ref.md:110` / `data-model.md:97` / `quickstart.md:67` 的「5 项」复述 | 3 处（均 `4d6177909` 新增） |

### 3.2 第 2 轮 MEDIUM/LOW 观察（不入本轮 finding 表、不重评分）

- `F-39`（M）：不变量 2 的「第七格」字面句已被 `4d6177909` 改写移除，其所诉字面冲突消解；本轮 `F002` 是同一格上的**新**残留，不是原行复报。
- 原址未见本提交改写、维持第 2 轮判定的观察项：`F-40`（`plan.md:103`）、`C-20`（`plan.md:114`）、`F-42`（`plan.md:55` 仍为 5 格）、`F-43`（`plan.md:161` / `:163` 条款区间仍未更新）、`F-44`（`plan.md:310-314` 改名读数仍不在 pattern 内）、`C-21`（`quickstart.md:69` 记录路径身份问题原文未改）、`F-41`（`plan.md:104` / `:115` 与 `feature-ref.md:109` 的「有无 SC 承载」相反断言未改）、`C-22`（`feature-ref.md:113` / `:114` 的 7 / 8 计数未改，跨域可核性仍开放）、`E-30`（`data-model.md:68` / `:90` 的四类载体 vs C1–C6 对应关系仍未声明）、`B-21`（`data-model.md:49` 裸「表二」未改）；`E-29`（`quickstart.md` 场景 4 文本未改，行号因新增行整体后移约 2 行）。
- 以上仅作 touched-loci 对账；第 2 轮 M/L 的正式处置不在本轮分配内。

### 3.3 修复变更的域内核对

| touched locus（`4d6177909`） | 域内核对结果 |
|---|---|
| `data-model.md:68` 写入方重写 | 与 `plan.md:140` / `:175`、`feature-ref.md:24` 一致；`E-28` 判 resolved |
| `data-model.md:97` 新增 FR-008 指针句 | 新增计数/成员标签复述 → `F001` |
| `data-model.md:107` 不变量 2 改写 | 八格规则与 `quickstart.md:89-98` 行数一致（8）；「第七格」字面冲突消解；新增「降级为 `unsupported` / `undetermined`」与矩阵行 2 冲突 → `F002` |
| `quickstart.md:26` 场景 1 判据加可采纳条件 | 与 `data-model.md:107`、E-2 可采纳前提同向，无新问题 |
| `quickstart.md:67` 新增指针句 | → `F001` |
| `quickstart.md:84-104` 六格→八格 | 矩阵数据行 8，与 `plan.md:178` / `:333` / `:376` 的「八格」声明一致；行 2 与说明句冲突 → `F002` |
| `feature-ref.md:99` FR-032 行加 C-006 / C-038 | 与 `plan.md:376` 的同步声明同向；条款侧（contracts）在读域外不判 |
| `feature-ref.md:108-117` SC 证据面更新 | `SC-003` 计数复述 → `F001`；`SC-005` 计数复述 → `F003`；`SC-002` 未改 → `F004` 的对象 |
| `plan.md:17` 零新增机制改指针句 | 删除六成员枚举，修复方向正确，无新问题 |
| `plan.md:178` / `:333` / `:376` 八格与可采纳输入 | 与 `quickstart.md` 八格矩阵、`data-model.md:107` 同向，无新问题 |
| `plan.md` §6 新增裁定记录（`:448-466`） | `E-28` 行（`:454`）与 `data-model.md:68` 逐项一致；其余行（`F-45` / `F-56` / `F-57` / `F-58` / `r2-wp04-F003` / `A-10` / `A-02`）是对 contracts / research 的跨域声明，本包不判 |

## 4. 本轮须由编排者知悉的边界

1. **`E-28` 的裁定前提在读域外**：C3 复用规则与 `c3-team-seat` 形态归 owner 页与 `create-team/SKILL.md` § Report；本包只核对了「三处写入方声明一致」这一读域内事实，未复核裁定所依赖的 owner 侧规则。
2. **`F002` 的契约侧**：C-080 / C-038 的条款原文在读域外；本包主张限于「矩阵行 2 与说明句在 undetermined 子情形下不能同时成立」。
3. **`F004` 是 cross-domain**：其定案需要 `create-team/SKILL.md` § Report 与 owner 页 C3 行的语义；升级条件已写在 finding 内。
4. **ID 形态**：本包按分配强制 `r3-wp02-F<NNN>`；归并进 owner §6 主表时须按类别首字母重编号，并保留对照。
5. **未执行项**：未派发子代理、未运行确定性校验器（本轮读域内无 Decision Tension 结构变化，`plan.md` § Decision Tensions 段落未在 `4d6177909` 中改动）、未计算复用域 hash（读域约束）。

## 5. 异常行

未发现异常