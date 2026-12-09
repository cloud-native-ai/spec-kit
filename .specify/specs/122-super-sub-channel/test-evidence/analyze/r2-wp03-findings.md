# analyze-r2-wp03 findings — 122-super-sub-channel（第 2 轮增量复检）

- line: `122-super-sub-channel` · run: `r20261209T035636Z-122a` · stage: `analyze` · stage_attempt: **2** · WP: `analyze-r2-wp03` · attempt: `r2-wp03-a2-w1`
- 读域（文件级，与本轮其它包互斥）: `.specify/specs/122-super-sub-channel/contracts/`（6 份 / **82** 条款）、`.specify/specs/122-super-sub-channel/tasks.md`（**62** 任务行）
- 口径 owner（按指针）: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`；角色 `agents/templates/sdd-analysis-worker.agent.md`
- 基线: 第 1 轮本包 findings `test-evidence/analyze/wp03-findings.md`（只读，未修改）；第 1 轮本读域 C/H = **0 CRITICAL / 5 HIGH**
- 只读执行；本文件是唯一写面。未修改任何需求/计划/任务/契约/测试/清单文件；未 commit；未 push；未派发子代理。

## 0. 机械核对读数（本轮复算，可复现）

| 核对项 | 读数 | 结论 |
|--------|------|------|
| 契约条款定义数 | 6 份合计 **82**（channel-owner 20 / capability-probe 15 / channel-selection 12 / carrier-and-settlement 10 / engineering-discipline 16 / research 9） | 与 brief 的 82 一致 |
| 条款编号 | C-001…C-082 唯一、无重号、无缺号；**文件序与编号序不再全局单调**（C-080 在 channel-owner 末尾、C-081/C-082 在 channel-selection 末尾） | 见 r2-wp03-F017 |
| 可追溯性表行数 | 20/15/12/10/16/9 = 82，与条款定义一一对应 | 0 缺行 / 0 冗行 |
| 条款 → `[green:]` 认领 | 82 个 tag / 82 个不同 `(契约, 条款)` / 0 dangling / 0 collision / 0 uncovered（`[green: <contract>#<clause>]` 为 § Format 的示例字面量，不计入） | DoD-3「各被恰一条认领一次」成立 |
| 契约 FR 头行 vs 条款体 | 6/6 份头行集合 = 条款体实引集合（21/8/12/7/11/4）；跨契约并集 = FR-001…FR-035 全 35 个，无缺号 | 第 1 轮 F007/F008 已修（见 §1） |
| 条款体 FR vs 可追溯性 FR 列 | 5 份一致；capability-probe C-022 条款体含 FR-021、追溯表该行漏 FR-021 | 见 r2-wp03-F010 |
| 任务行窄模式 `^- [ ] T[0-9]{3}` | **62** 行全部匹配；ID = T001–T003、T005–T063（**T004 已删**，1 处跳号） | 见 r2-wp03-F016 |
| 以 `- [` 开头的非任务行 | 0 行（§ Notes 两行已改为 `- 标记 …`） | 第 1 轮 F017 已修 |
| `blockedBy` 依赖图 | **111** 条边全部可解析；0 自环；0 环（DFS 无回边）；0 前向引用 | 图本身无缺陷；**跨故事覆盖有缺口**（r2-wp03-F003） |
| `[P]` 与 `blockedBy` 并存行 | **21** 行同时带 `[P]` 与 `blockedBy`；10 行仅 `[P]` | 见 r2-wp03-F007 |
| tests mode 决策 | ON（`tasks.md:9`）；测试写作行 T006/T012/T019/T027/T034/T035/T036 = 7 个模块；红跑行 T007/T013/T020/T028/T037（后者写 3 块）= 7 个 red-run 块 | 与 DoD-4 一致；GATE-5 不校验块数（r2-wp03-F014） |
| 计划测试函数 → 条款 | 82 条款对应 80 个不同 `(模块, 函数)`；5 个函数各被两条条款同时指定 | 第 1 轮 F006 部分收敛（见 §1） |

## 1. 第 1 轮 CRITICAL / HIGH 逐条判定（本读域 5 条，0 CRITICAL）

| 第 1 轮 ID | 判定 | 证据（本轮读数） |
|---|---|---|
| `wp03-F001`（C-024 阶数三处不一致） | **resolved** | `capability-probe.contract.md:19` 现声明「阶梯为四阶（①…④），其中第 ④ 阶内含三个具名子分支，合计六个具名结果——本条是该计数的唯一 owner」；`tasks.md:173`（T012）改为「四阶（①…④）…合计六个具名结果…阶数与子分支计数归 C-024 所有，本行按指针引用，MUST NOT 另立枚举」；`tasks.md:181`（T014）改为「四阶 + 第 ④ 阶的三个具名子分支…MUST NOT 复制该枚举」。三处阶数已一致。 |
| `wp03-F002`（GATE-7 与 DoD-8 比较单位互斥） | **resolved** | `tasks.md:36`（GATE-7）拆为 ① 文件级 `git diff BASELINE..HEAD -- <五个文件>` 与 ② owner 页两段「按 T001 落盘的段落字节读数逐项比对（成员级）…MUST NOT 用整文件 diff 代替该比对」；`tasks.md:24`（DoD-8）同两类比较单位。两处单位已一致。 |
| `wp03-F003`（C-001 扫描范围歧义 + 自证逆样本） | **resolved** | `channel-owner.contract.md:11` 现含「**扫描范围**（消除「全仓」与「整个 `.specify/`」两种读法）：框架源树与其运行时镜像子树…**`.specify/specs/**` 显式排除**」与「**要求投影声明**：本契约 C-002 / C-009 中出现的成员集与表是对 owner 页内容的要求投影」；`tasks.md:143`（T006）与 `:159`（T011）按同一范围执行。残留的 `.specify/features/**` 缺口另记为 r2-wp03-F011。 |
| `wp03-F004`（C-024 第 ④ 阶错指 C-010） | **resolved** | `capability-probe.contract.md:19` ④b 现为「按 C-009 **表二**（载体形态判定表）取读数与理由」；契约头 `:7` 现为「归 `channel-owner.contract.md` C-009 的两张表」（「同一契约」指代不明已消）；`tasks.md:181`（T014）同步指向 C-009 表二。 |
| `wp03-F005`（「不建第二面/registry/存储根」四处各自定义成员集） | **partially-resolved** | 收敛已发生：C-044（`channel-selection.contract.md:29`）现写「成员集归 `channel-owner.contract.md` C-011（该条是 FR-004 侧该义务的唯一 owner，本条按指针引用，MUST NOT 另立成员集）」；C-015（`channel-owner.contract.md:57`）不再枚举 8 成员集；C-055（`engineering-discipline.contract.md:11`）改为按指针引用 `requirements.md` FR-021。**残留缺口**：C-055 只审计 FR-021 的词表，C-015 只对齐 owner 页 § Zero Second Mechanism 的词表，C-055 自认「两者不是同一词表」却未规定冲突时谁 governs、也未要求两套审计同时执行；因此「新增一个属 § Zero Second Mechanism 但不属 FR-021 的成员」的变更集仍可同时通过 C-055 审计并违反 C-015。判定该成员归属需读 `requirements.md` FR-021 与 owner 页 § Zero Second Mechanism（**cross-domain**）。 |

**第 1 轮 C/H 计数**：resolved 4 · partially-resolved 1 · unresolved 0 · invalidated-by-change 0（共 5 条）。

## 2. 第 1 轮 MEDIUM / LOW 逐条判定（16 条）

| 第 1 轮 ID | 判定 | 证据（本轮读数） |
|---|---|---|
| `wp03-F006`（5 个测试函数各被两条条款指定） | **partially-resolved** | 契约侧分配未改（5 对仍在：`test_additive_fields_only`←C-011+C-044、`test_selection_matrix_exhaustive`←C-006+C-038、`test_probe_host_surface`←C-016+C-031、`test_no_new_carrier_and_engine_untouched`←C-013+C-045、`test_legacy_records_untouched`←C-053+C-068）。tasks 侧收敛：`tasks.md:143/173/207/245` 逐行要求「为两条条款各写一组独立断言」，`tasks.md:432` 记录该纪律。残留：独立断言组是散文义务，无机械判据；且 `tasks.md:432` 对绿点收口行下的 MUST 在 T053–T057 无载体（r2-wp03-F015）。 |
| `wp03-F007`（6 份契约 FR 头行与实引不一致） | **resolved** | 6/6 份头行集合 = 条款体实引集合（channel-owner 21、capability-probe 8、channel-selection 12、carrier-and-settlement 7、engineering-discipline 11、research 4）；跨契约并集覆盖 FR-001…FR-035 全部 35 个。 |
| `wp03-F008`（carrier-and-settlement 头行多报 FR-015、漏报 FR-004） | **resolved** | `carrier-and-settlement.contract.md:4` 头行现为 FR-004, 005, 006, 016, 017, 020, 027，与条款体/追溯表实引集合逐项相同；FR-015 现由 C-003/C-004（channel-owner）与 C-039/C-040/C-041（channel-selection）承担。 |
| `wp03-F009`（T001 必须先于本阶段其余行但 T002–T005 无 `blockedBy`） | **resolved** | `tasks.md:123`（T002）现为 `[P] [blockedBy: T001]`；`tasks.md:349`（Phase Dependencies · Setup）改写为「T001 必须先于 T002…T003 与 T005 的写目标不在 `notes/` 内，故无 T001 依赖」。残留的 `[P]` 与 `blockedBy` 并存另记为 r2-wp03-F007。 |
| `wp03-F010`（红先行记录两个承载文件） | **resolved** | T004 已删（`tasks.md:495` 记录删除理由）；`tasks.md:34`（GATE-5）声明 `verification.md` 是 red-run record 的**唯一承载文件**且「MUST NOT 另建第二份同 schema 记录」；T007/T013/T020/T028/T037 直接写该文件；`tasks.md:329`（T052）改为「原样保留、MUST NOT 被本行覆写或改写」。 |
| `wp03-F011`（裸 `git diff` 未声明比较基线） | **resolved** | DoD-8（`:24`）、GATE-7（`:36`）、T032（`:259`）、T041（`:297`）、T044（`:303`）与 `carrier-and-settlement.contract.md:51`（C-053 守卫义务）全部改为 `BASELINE..HEAD` 区间并注明「MUST NOT 用裸 `git diff`」；`tasks.md:428` 记录提交节奏不影响这些判据。 |
| `wp03-F012`（pytest 解释器 `partial` 无任务行认领） | **resolved** | 新增 `tasks.md:119`（T059）认领解释器解析，产出 `test-evidence/interpreter-resolution.txt`；T001、T007、T013、T020、T028、T037、T051 均增 `[blockedBy: T059]`；`tasks.md:86` 的 `affected` 列同步为「T059（解决行）、T001(g) 与全部测试类行…」。 |
| `wp03-F013`（C-068 重述 C-053/C-054 且 runner 半边无独立证据） | **unresolved** | `engineering-discipline.contract.md:37`（C-068）文本未变（仍是「既有 runner 与既有线…MUST 继续可读可判；既有记录 MUST NOT 被改写，legacy 记录按既有 legacy 规则处理」），`:60` 的计划测试仍是 `test_carrier_and_settlement.py::test_legacy_records_untouched`（= C-053 的测试）。tasks 侧新增的收敛要求与该分配直接冲突，见 r2-wp03-F004。 |
| `wp03-F014`（C-013 重述 C-045…C-048 四项义务） | **unresolved** | `channel-owner.contract.md:53`（C-013）文本未变，仍合并重述「不引入新的回传载体」+「§ Carrier Evidence 与 § Termination MUST 零改动」+「`role-edge-check.py` 与其契约测试 MUST 零改动」，与 C-045/C-046/C-047/C-048 逐项对应；两组仍各自被不同绿点行认领（T053 与 T056）。`tasks.md:502` 自认「契约侧重述不改」。 |
| `wp03-F015`（T014 内联 6 个读数/理由分支） | **resolved** | `tasks.md:181`（T014）现为「每一阶的读数与理由按指针取自 C-024 与 C-009 的两张表，本行 MUST NOT 复制该枚举（analyze `A-07`）」；内联 6 组枚举已删除。 |
| `wp03-F016`（C-016/C-031/C-032 宿主面三处重叠且成员集不同） | **resolved** | `channel-owner.contract.md:59`（C-016）现写「其**派发前宿主面**按 `capability-probe.contract.md` C-031 抵达（本契约不重复定义宿主面位置与既有五族表的零改动成员集）」；`capability-probe.contract.md:33`（C-031）自认「本条是该「零改动」成员集的唯一 owner：{行集、族编号、族名、判定、失败处置链}」；C-032（`:35`）改为引用 C-031 的集合；`tasks.md:183`（T015）按指针引用 C-031。残留的 C-016 测试错配另记为 r2-wp03-F012。 |
| `wp03-F017`（Notes 段 2 行以 `- [` 开头） | **resolved** | `tasks.md:424/:425` 现为 `- 标记 `[P]`：` / `- 标记 `[Story]`：`；全文件以 `- [` 开头的行只剩 62 个任务行。 |
| `wp03-F018`（C-038「理由字段」未指名） | **resolved** | `channel-selection.contract.md:17`（C-038）现为「每格选中的通道与记录的**`channel_reason`**（封闭四值，归 `channel-owner.contract.md` C-006）MUST 一致且非空」；`tasks.md:207`（T019）与 `:227`（T026）同步具名。 |
| `wp03-F019`（GATE-4/GATE-5 用裸 `verification.md` 路径） | **partially-resolved** | `verification.md` 已统一为规范路径（GATE-4/GATE-5/DoD-2/DoD-7/T018/T026/T033/T046/T051/T052 与 § Task State Sigil、§ Path Conventions）。**残留**：`tasks.md:159`（T011）仍写「读数落 `verification.md`」裸路径；`notes/…` 一族在 GATE-2 与 13 个任务行仍为裸相对路径。见 r2-wp03-F018。 |
| `wp03-F020`（GATE-10「同一目标 CLI」未指名） | **resolved** | `tasks.md:39`（GATE-10）现为「对**真实 CLI `qodercli` 与夹具各连续探测 ≥3 次**（对象范围与 T018 一致）」，并补「比较对象是探测输出，不是调用方写入的探测记录」「delta 为空；MUST NOT 要求该读数本身为空」「三次运行均未触发 `surface-timeout` 分支」。 |
| `wp03-F021`（T047 标 `[P]` 且无 `blockedBy`） | **resolved** | `tasks.md:319`（T047）现为 `[P] [blockedBy: T008]`；`tasks.md:355`（Phase Dependencies · Polish）补「T047 显式 `blockedBy: T008`（其内容按指针指向通道节）」。残留的 `[P]` 与 `blockedBy` 并存另记为 r2-wp03-F007。 |

**第 1 轮 MEDIUM/LOW 计数**：resolved 12 · partially-resolved 2 · unresolved 2 · invalidated-by-change 0（共 16 条）。

## 3. 本轮新增 findings（修复引入或第 1 轮未覆盖）

### r2-wp03-F001 — HIGH — inconsistency
- artifact: `contracts/channel-owner.contract.md:67`（C-080 条款体）↔ `:100`（C-080 守卫义务）、`contracts/channel-owner.contract.md:21`（C-006）、`contracts/channel-selection.contract.md:15`（C-037）、`:17`（C-038）、`:11`（C-035）
- statement: C-080 条款体只写「载体形态不可采纳时 MUST 回退到 `stdio` 通道并按 C-036 留下具名理由与能力读数指针」，**未规定读数同时降级**；按字面执行会产出「通道 = `stdio` 且读数 = `supported`」的记录，而 C-006 的封闭表只有四格（`auto`+`supported` → `protocol`/`capability-supported`）且「不得增删格」，C-038 的六格矩阵无此格，C-037 又禁止「`stdio` 且 `channel_reason` 缺失或为空」——`channel_reason` 的封闭四值中没有一个能表达「读数支持但载体不可采纳」。同一文件的 C-080 守卫义务、C-035 与 T026 则都写明读数降级为 `unsupported`。
- evidence: C-080 条款体（`:67`）无「读数落 `unsupported`/`undetermined`」字样；C-080 守卫义务（`:100`）写「断言读数不是 `supported` 而是 `unsupported` + 具名载体形态理由」；C-035（`channel-selection.contract.md:11`）写「读数落 `unsupported` / `undetermined` 并按 C-036 具名回退」；`tasks.md:227`（T026）写「载体形态不可采纳的读数落在既有六格之内（`unsupported` + 具名载体形态理由），MUST NOT 构成第七格」。三方一致而条款体缺失。
- propagation_surface: 计划 → 任务 / 实现（按条款体字面实现的探测脚本与派发面会产出 C-006/C-037/C-038 全部判定为红的记录）
- category: inconsistency

### r2-wp03-F002 — HIGH — coverage-gap
- artifact: `contracts/channel-owner.contract.md:92`（C-080 计划测试）↔ `tasks.md:173`（T012）、`tasks.md:193`（T060）、`tasks.md:331`（T053）
- statement: C-080 的唯一计划测试 `test_channel_probe.py::test_supported_requires_admissible_carrier` **没有任何测试作者行认领其写作**。T012 是 `test_channel_probe.py` 的作者行，其断言清单逐条点名 C-009/C-010/C-016/C-020…C-027/C-029…C-034，唯独不含 C-080；T060 的「产出路径」只列 `tests/fixtures/channel/` 的逆样本夹具与对 T008/T014 产出的核对，未认领该测试函数。对照同批新增的 T061/T062/T063，三行都显式写「…的断言（由 T019 / T027 写作）」。
- evidence: `tasks.md:173`（T012）枚举止于 C-034；`tasks.md:193`（T060）产出路径为「`tests/fixtures/channel/` 追加一个 C-080 逆样本夹具可执行文件…并核对 T008 落地的 owner 页通道节表二…T014 落地的探测脚本」；`tasks.md:229/231/265`（T061/T062/T063）分别写「的断言（由 T019 写作）」「的断言（由 T019 写作）」「的断言（由 T027 写作）」；`tasks.md:331`（T053）却要求「`test_channel_probe.py::test_supported_requires_admissible_carrier` 承载 C-080」全绿。
- propagation_surface: 任务 → 实现（DoD-3 的 C-080 绿点与 DoD-4 的红先行义务依赖一个无人认领写作的测试函数；T060 的验证方式将无对象可跑）
- category: coverage-gap

### r2-wp03-F003 — HIGH — inconsistency
- artifact: `tasks.md:349`–`:355`（Phase Dependencies）↔ `tasks.md:291`（T038）、`:339`（T057）、`:331`–`:341`（T053…T058）、`tasks.md:94`（`blockedBy` 语义）
- statement: 跨故事依赖只以散文存在于 § Phase Dependencies，无任何 `blockedBy` 边承载。机械复算：T038 的祖先集为 {T034–T037, T059}，**不含 US1…US4 的任何一行**；T057 与 T053…T058 的祖先集为 {T005–T008, T034–T048, T051, T059}，**不含 T009、T014、T015、T016、T021、T022、T023、T024**——即 `subagent-definitions.md`、`channel-probe.py`、`dispatch-preflight.md`、`run-agent/SKILL.md`、`dispatch.sh`、`stage-runner.sh`、`dispatch-recipes.md` 七个变更集成员的 owning row 全部不在审计行的祖先集内。T057 自称「在**全量变更集**落位后复算结构审计」，T053…T058 自称运行 `test_channel_probe.py` / `test_channel_selection.py` / `test_carrier_and_settlement.py` 中承载 C-001…C-082 的断言，而这三个测试文件的作者行（T012/T019/T027）同样不在其祖先集内。
- evidence: 祖先集由 111 条 `blockedBy` 边闭包复算（0 unresolved / 0 自环 / 0 环 / 0 前向引用）；T038 缺 T008/T009/T014/T015/T016/T021/T022/T023/T024；T057 与 T053 缺 T009/T014/T015/T016/T021/T022/T023/T024；`tasks.md:94` 写「Tasks without the tag follow phase order only」，而 T053…T058 与 T057 均带 tag，故其顺序由 tag 决定而非阶段序；`tasks.md:354` 写「User Story 5 (Phase 6): 依赖 US1…US4 的实现落位」、`:355` 写「Polish (Phase 7): 依赖全部用户故事完成」，两处均无边承载。
- propagation_surface: 任务 → 实现（T057 的「全量变更集」零新增机制审计可在七个成员未落位时通过 → 计数偏低的假绿；六条契约绿点收口行可在其验证对象不存在时执行）
- category: inconsistency

### r2-wp03-F004 — HIGH — inconsistency
- artifact: `tasks.md:245`（T027）↔ `contracts/engineering-discipline.contract.md:60`（C-068 可追溯性行）
- statement: T027 对 C-068 下的两条 MUST 与 C-068 的计划测试分配直接互斥：T027 要求「C-068：C-053 的既有记录/legacy 半边与 C-054 的既有 runner 半边 MUST 各有独立断言组，**MUST NOT 以 C-053 的测试函数代替 runner 半边的证据**（analyze `A-05`）」，而 C-068 在可追溯性表中的唯一计划测试正是 C-053 的测试函数 `test_carrier_and_settlement.py::test_legacy_records_untouched`。按契约分配执行即违反 T027 的 MUST NOT，按 T027 执行则 C-068 失去其唯一计划测试。
- evidence: `engineering-discipline.contract.md:60` `| C-068 | FR-027 | \`test_carrier_and_settlement.py::test_legacy_records_untouched\` |`；`:43` `| C-053 | FR-027 | \`::test_legacy_records_untouched\` |`（同一函数）；`tasks.md:245` 上述引文；`tasks.md:502` 自认「`A-05`…的整段重述去重需同步改契约与绿点认领」，本阶段不代改。
- propagation_surface: 任务 → 实现（T027 的 MUST NOT 无法在 C-068 的声明测试函数内满足；C-068 的 runner 半边证据无合法承载）
- category: inconsistency

### r2-wp03-F005 — MEDIUM — inconsistency
- artifact: `contracts/capability-probe.contract.md:19`（C-024 ④b/④c）↔ `contracts/channel-owner.contract.md:36`–`:45`（C-009 表一/表二）、`:57`（C-015）
- statement: C-024 的 ④b/④c 与 C-009 表二存在分支重叠与不可达：① ④c 的条件写作「一个匹配但**该协议**在表二中无行」，而表二按**载体形态**成键、协议在表二中永远无行，条件本身 ill-formed；② 表二的 `undeclared-carrier` 行给出的读数/理由（`undetermined`/`envelope-unverifiable`）与 ④c 完全相同，两条路径并存且无消歧；③ 表一的两行（`acp`→`stdio-protocol`、`a2a`→`http-port-protocol`）都命中表二，故 ④c 与 `undeclared-carrier` 行在当前表下均不可达，`local-socket-protocol` 行亦无表一行映射到它。后果：`supported` 读数在当前阶梯 + 表下**不可达**，C-035（`supported`+`auto` MUST 选中协议通道）与 C-006 的 `capability-supported` 格只能由合成矩阵数据满足；T005 的夹具清单也确无产出 `supported` 的夹具，却要求为不可达的 ④c 造「合取命中但形态表无行」夹具。另注：C-015 称「通道维度分类载体形态，本身不是 transport」，而表二唯一的 `supported` 行恰是一个 socket/fd 对形态。
- evidence: `capability-probe.contract.md:19` ④b「按 C-009 **表二**取读数与理由」、④c「一个匹配但该协议在表二中无行 → `undetermined` / `envelope-unverifiable`」；`channel-owner.contract.md:33`–`:34` 表一两行、`:38`–`:43` 表二四行（含 `undeclared-carrier` → `undetermined`/`envelope-unverifiable`）；`:45` 自述「表一没有任何行映射到它（`local-socket-protocol`）」；`tasks.md:127`（T005）夹具清单含「合取命中但形态表无行」、无 `supported` 夹具。
- propagation_surface: 计划 → 任务 / 实现（探测脚本的分支实现与夹具树；C-035/C-080 的可验证性）
- category: inconsistency

### r2-wp03-F006 — MEDIUM — ambiguity
- artifact: 6 份契约的可追溯性表（61/82 行使用 `::` 缩写），代表行 `contracts/channel-owner.contract.md:79`（C-007）、`:80`（C-008）、`:82`（C-010）、`:86`（C-014）、`:87`（C-015）
- statement: 计划测试列的 `::` 缩写未在任何契约中定义解析规则。「承接上一行的模块」与「本契约的默认模块」两种读法对 5 条条款给出不同模块归属：C-007/C-008（上一行 C-006 为 `test_channel_selection.py`；默认模块读法为 `test_communication_channel.py`）、C-010（上一行 C-009 为 `test_channel_probe.py`；默认模块读法为 `test_communication_channel.py`）、C-014/C-015（上一行 C-013 为 `test_carrier_and_settlement.py`；默认模块读法为 `test_communication_channel.py`）。tasks 侧只对「上一行」读法自洽（T019 钉 C-007/C-008、T012 钉 C-010、T027 钉 C-014/C-015）。第 1 轮本包对 C-015 的证据即按「默认模块」读法写成 `test_communication_channel.py::test_zero_second_mechanism_reconciliation`，与 tasks 侧冲突——该歧义已实际造成一次错误归属。
- evidence: 6 份契约中 `| C-NNN | … | \`::` 形态的行数 = 12/9/12/7/13/8 = 61；`channel-owner.contract.md` 可追溯性表行序在 `e14962e04` 前后未变（`git show e14962e04^` 复核），故歧义非本轮引入；`tasks.md:207`（T019）钉 C-006/C-007/C-008 于 `test_channel_selection.py`，`:173`（T012）钉 C-009/C-010/C-016 于 `test_channel_probe.py`，`:245`（T027）钉 C-013/C-014/C-015 于 `test_carrier_and_settlement.py`；第 1 轮 `wp03-F005` 的 evidence 文本把 C-015 记为 `test_communication_channel.py::…`。
- propagation_surface: 计划 → 任务 / 实现（实现者按错误读法会把断言写进错误的测试文件，与 T012/T019/T027 的作者行分配冲突）
- category: ambiguity

### r2-wp03-F007 — MEDIUM — inconsistency
- artifact: `tasks.md:92`（`[P]` 定义）↔ 21 个任务行（`T002 T015 T016 T021 T022 T023 T024 T029 T030 T031 T032 T038 T039 T040 T041 T042 T043 T044 T045 T047 T049`）
- statement: `[P]` 在 § Format 中定义为「Can run in parallel (different files, **no dependencies**)」，而 21 个任务行同时携带 `[P]` 与 `[blockedBy: …]`。§ Format 未定义两者并存时的语义，也未声明 `blockedBy` 优先。第 1 轮 F009/F021 的修复是「补 `blockedBy`」而保留 `[P]`，因此该矛盾是修复引入的（修复前这些行是「有 `[P]` 无依赖」，修复后变成「有 `[P]` 又有依赖」）。仅按 `[P]` 读的调度器会把这些行当作可与同阶段任意行并行。
- evidence: `tasks.md:92` `- **[P]**: Can run in parallel (different files, no dependencies)`；`:94` `**[blockedBy: T001,T002]** (optional): explicit dependency tag…`；机械计数：`^- \[ \] T[0-9]{3} \[P\].*\[blockedBy:` 命中 21 行；仅 `[P]` 无 `blockedBy` 的 10 行为 T003/T005/T006/T012/T019/T027/T034/T035/T036/T060。
- propagation_surface: 任务 → 实现（调度器对 `[P]` 的处理；`scripts/python/validate-tasks.py` 是否对并存形态告警属 **cross-domain**）
- category: inconsistency

### r2-wp03-F008 — MEDIUM — duplication
- artifact: `contracts/engineering-discipline.contract.md:11`（C-055）、`contracts/channel-owner.contract.md:57`（C-015）、`contracts/research.contract.md:27`（C-079）
- statement: 「零新增机制」这一义务类现在并存三套词表，且其中两套在契约内被部分复述：① C-055 按指针引用 `requirements.md` FR-021 的封闭成员集并明写「MUST NOT 另立成员集」；② C-015 按指针引用 owner 页 § Zero Second Mechanism 的成员名，同句却点名「该节禁止新增的「transport 或通知通道」」两个成员——与它自己上一句「MUST NOT 复述其成员清单」互斥，且它还要求 owner 页写一句含该消歧的边界声明，等于把这两个成员名推到 owner 页上；③ C-079 直接内联六成员清单「不引入常驻服务、守护进程、调度器、第二 registry、第二状态面、集成队列」并要求 `research.md` 说明所选形态如何满足它。C-055 自认 ① 与 ②「不是同一词表」，但未规定冲突时谁 governs。
- evidence: `engineering-discipline.contract.md:11`「该成员集由 FR-021 拥有，本契约按指针引用，MUST NOT 另立成员集——`channel-owner.contract.md` C-015 引用的是 owner 页 § Zero Second Mechanism 的成员名，两者不是同一词表」；`channel-owner.contract.md:57`「该节的成员名与边界由该节拥有，本契约按路径引用，MUST NOT 复述其成员清单」与同句「与该节禁止新增的「transport 或通知通道」不是同一对象」；`research.contract.md:27`（C-079）六成员内联清单。
- propagation_surface: 计划 → 任务 / 实现（T038/T057 的审计词表、T027 的 C-015 断言、research.md 的形态边界说明）
- category: duplication

### r2-wp03-F009 — MEDIUM — duplication
- artifact: `tasks.md:279`（T034）、`:291`（T038）、`:339`（T057）、`:297`（T041）
- statement: tasks.md 在声明「成员集归 FR-021 / FR-015 所有，本行按指针引用，MUST NOT 另立成员集」的同一句里硬编码了 owner 的成员**计数**——FR-021 的「零新增机制」封闭成员集（**8 项**）出现 3 次，FR-015 的「既有判定纪律」封闭成员集（**7 项**）出现 2 次。计数是 owner 拥有的事实；按 One Source Of Truth，owner 变更成员集时这些字面量会静默漂移，且与同句的「按指针引用」自相矛盾。第 1 轮读数为 7 成员（C-055 侧），本轮为 8 项（FR-021 侧），说明该计数确实会随 owner 变化。
- evidence: `tasks.md:279`「按 `requirements.md`（只读）FR-021 的「零新增机制」封闭成员集（8 项）逐成员计数全为 0…（C-055；成员集归 FR-021 所有，本行按指针引用，MUST NOT 另立成员集）」；`:291`（T038）同构；`:339`（T057）同构；`:297`（T041）「FR-015 的「既有判定纪律」封闭成员集（7 项）」；`engineering-discipline.contract.md:11`/`:29`（C-055/C-064）均不给计数。
- propagation_surface: 任务 → 实现（结构审计与判定纪律比对的逐成员计数；owner 变更时 tasks 侧判据静默失配）
- category: duplication

### r2-wp03-F010 — MEDIUM — inconsistency
- artifact: `contracts/capability-probe.contract.md:15`（C-022 条款体）↔ `:47`（C-022 可追溯性行）
- statement: C-022 条款体结尾标注 `(FR-008, FR-011, FR-021)`，但可追溯性表该行的 FR 列只写 `FR-008, FR-011`，漏 FR-021。这是本轮唯一一处条款体与追溯表 FR 列不一致（其余 81 条逐条一致）。FR-021 正是 C-022「MUST NOT 启动任何进程 / 绑定或占用端口 / 打开监听套接字 / 作为服务端接受连接」的零新增机制归属，漏列会使按追溯表读 FR→契约映射的人把该义务只归到 FR-008/FR-011。
- evidence: `capability-probe.contract.md:15` 末 `(FR-008, FR-011, FR-021)`；`:47` `| C-022 | FR-008, FR-011 | \`::test_zero_side_effect_and_no_process\` |`；机械复算：条款体 FR 并集与追溯表 FR 并集在 5 份契约中相等，仅 capability-probe 差 FR-021。
- propagation_surface: 计划 → 任务（FR→契约映射按追溯表读会漏 FR-021 在探测零副作用面上的归属）
- category: inconsistency

### r2-wp03-F011 — MEDIUM — ambiguity
- artifact: `contracts/channel-owner.contract.md:11`（C-001 扫描范围）、`:96`（守卫义务）↔ `tasks.md:77`（Plan-Derived Coverage 第 30/31 行）、`:323`（T049）
- statement: C-001 的扫描范围写作「框架源树与其运行时镜像子树——`shared/`、`skills/`、`scripts/`、`templates/`、`agents/`、`src/`、`docs/` 以及 `.specify/` 下**与之对应的镜像子树**；`.specify/specs/**` 显式排除」。既然需要对 `.specify/specs/**` 作显式排除，该句也可读作「`.specify/` 全域在范围内，除 specs 外」；而 `.specify/features/122-super-sub-channel.md` 与 `.specify/features.md` 既不是任何框架源树的镜像子树、也未被显式排除。T049 要求把 plan+tasks 事实同步进 `.specify/features/122-super-sub-channel.md` 的 Overview / Key Changes / Implementation Notes / Related Files——若该文件写出 `protocol` / `stdio` 成员集，C-001 的「定义性正文计数恰为 1」即在 `.specify/features/` 上失败，而 T011 的断言按 C-001 的声明执行。
- evidence: `channel-owner.contract.md:11` 上述引文；`:96`「扫描范围按 C-001 声明的框架源树与其镜像子树（`.specify/specs/**` 显式排除）…逆样本：在该扫描范围内的任一非 owner 文件种植一份成员枚举 → 红」；`tasks.md:323`（T049）要求同步 `.specify/features/122-super-sub-channel.md` 与 `.specify/features.md`。`.specify/features*` 属读域外，本包不读其内容（**cross-domain**）。
- propagation_surface: 计划 → 任务 / 实现（T006/T011 的计数断言可能在实现阶段因 `.specify/features/**` 的内容而红）
- category: ambiguity

### r2-wp03-F012 — MEDIUM — inconsistency
- artifact: `contracts/channel-owner.contract.md:59`（C-016）↔ `:88`（C-016 可追溯性行）、`tasks.md:173`（T012）
- statement: C-016 已改为「其**派发前宿主面**按 `capability-probe.contract.md` C-031 抵达（本契约不重复定义宿主面位置与既有五族表的零改动成员集）」，但其唯一计划测试仍是 `test_channel_probe.py::test_probe_host_surface`——即 C-031 的测试函数。C-016 自身的四项义务（探测的输入/判定/失败读法的 owner 是本节；可执行形态是 `scripts/python/channel-probe.py`；MUST NOT 新建 registry；MUST NOT 新建第二能力面）因此无专属断言；T012 只写「探测宿主面三项指针（C-016）」，未点名这四项中的任何一项。`test_probe_host_surface` 承载 C-016+C-031 的独立断言组要求（`tasks.md:173`）在 C-016 一侧无对象可断言。
- evidence: `channel-owner.contract.md:59` 上述引文；`:88` `| C-016 | FR-009, FR-012 | \`test_channel_probe.py::test_probe_host_surface\` |`；`capability-probe.contract.md:56` `| C-031 | FR-012 | \`::test_probe_host_surface\` |`（同一函数）；`tasks.md:173`「探测宿主面三项指针（C-016）…该文件的 `test_probe_host_surface` 被 C-016 与 C-031 两条条款同时指定为唯一计划测试（analyze `A-03` / `A-08`），本行 MUST 为两条条款各写一组独立断言」。
- propagation_surface: 计划 → 任务 / 实现（T012 无法为 C-016 写出有对象的独立断言组）
- category: inconsistency

### r2-wp03-F013 — MEDIUM — inconsistency
- artifact: `contracts/carrier-and-settlement.contract.md:42`（C-052 计划测试）、`contracts/channel-selection.contract.md:45`（C-041 计划测试）↔ 各自条款体与守卫义务
- statement: 两个计划测试函数的**名称**断言了本线明文禁止验证的跨通道性质：C-052 的 `test_settlement_readings_identical_on_both_channels` 与 C-041 的 `test_completion_path_identical_on_both_channels`，而 C-052 条款体写「**跨通道逐值比对属承载协议通道的后续特性的义务**——本线协议通道不实现，MUST NOT 以夹具替身冒充真实协议通道来满足它」，C-041 守卫义务写「本线协议通道不实现，MUST NOT 以夹具替身冒充真实协议通道来满足跨通道比对」。T027/T031/T033/T055 已把判据改为 stdio 单侧，但函数名仍是唯一承载「两条通道逐值一致」这一未验证性质的字面量，未来读者或门禁按名索引会误读为跨通道比对已验证。
- evidence: `carrier-and-settlement.contract.md:42` `| C-052 | FR-016, FR-017 | \`::test_settlement_readings_identical_on_both_channels\` |`；`:25`（C-052 条款体）上述引文；`channel-selection.contract.md:45` `| C-041 | FR-015, FR-016 | \`::test_completion_path_identical_on_both_channels\` |`；`:56`（C-041 守卫义务）上述引文；`tasks.md:245`（T027）「同一夹具在 **stdio 通道**执行一次结算…且跨通道比对不执行（C-052）」、`:257`（T031）「**跨通道逐值比对在本线不执行**」。
- propagation_surface: 计划 → 任务 / 实现（测试函数名与条款体的可验证范围不一致；绿点收口行按名核对时易误判）
- category: inconsistency

### r2-wp03-F014 — MEDIUM — coverage-gap
- artifact: `tasks.md:34`（GATE-5）↔ `tasks.md:11`（Tests）、`:367`（Within Each User Story）、`:329`（T052）
- statement: GATE-5(A) 的 awk 只要求「至少一个 `## Red-run record — ` 块且每块五字段齐备」（`END { if (n==0 || (inblk && !full())) bad=1 }`），**不校验块数**；(B)–(E) 只做字段形态与路径存在性检查。而 § Tests、§ Within Each User Story 与 T052 都要求「每个红先行测试文件一个块」——红先行测试文件共 7 个（`test_communication_channel.py`、`test_channel_probe.py`、`test_channel_selection.py`、`test_carrier_and_settlement.py`、`test_channel_engineering.py`、`test_channel_fresh_init.py`、`test_research_artifact.py`），对应 7 个块（T007/T013/T020/T028 各 1 块，T037 写 3 块）。缺 1–6 个块时 GATE-5 仍绿。结合 r2-wp03-F003（T052 的祖先集不含 T013/T020/T028），缺块不会被任何门捕获。
- evidence: `tasks.md:34` GATE-5(A) 的 awk 字面量 `(n==0 || (inblk && !full()))`；(B)(C)(E) 为 `grep -cE` 相等比较、(D) 为 `test -s`，均不含块数；`tasks.md:329`（T052）「确认 T007 / T013 / T020 / T028 / T037 已写入的 red-run record 块（每个红先行测试文件一个块，五字段齐备…）」；`tasks.md:287`（T037）「以三个 `## Red-run record — <测试文件>` 块写入」。
- propagation_surface: 任务 → 实现（完成门对红先行证据的完备性无判据；DoD-4 的红先行义务可被部分满足而门不转红）
- category: coverage-gap

### r2-wp03-F015 — MEDIUM — coverage-gap
- artifact: `tasks.md:432`（§ Notes · 共享计划测试函数的独立可验证性）↔ `tasks.md:331`–`:339`（T053…T057）
- statement: § Notes 对绿点收口行下了一条 MUST：「契约绿点收口行 MUST 分别核对两条条款的断言组，MUST NOT 以「同一函数绿」代替两条条款各自的证据」。该 MUST 在 T053…T057 六行中无任何对应文本——六行只写「运行 <测试文件> 中承载 C-0NN…C-0NN 的断言全绿，并逐条核对守卫义务——<守卫义务枚举>」，无一处提到共享函数的两条条款需分别核对。§ Notes 是绑定性散文但无 owning row，义务因此无执行载体。
- evidence: `tasks.md:432`「测试作者行 MUST 为每条条款写一组独立断言（任一条款被单独破坏时该测试转红），契约绿点收口行 MUST 分别核对两条条款的断言组，MUST NOT 以「同一函数绿」代替两条条款各自的证据」；`tasks.md:331`（T053）守卫义务枚举为「定义性正文计数为 1…六格矩阵逆样本转红、C-080 的载体形态不可采纳逆样本…、§ Carrier Evidence 与 § Termination 段落字节 diff 为空、owner 页既有守卫不破」，无共享函数核对项；T054/T055/T056/T057 同构。
- propagation_surface: 任务 → 实现（DoD-3 的「各被恰一条认领一次且检查通过」在共享函数上退化为「同一函数绿」）
- category: coverage-gap

### r2-wp03-F016 — LOW — inconsistency
- artifact: `tasks.md:119`（T059）、`:193`（T060）、`:229`（T061）、`:231`（T062）、`:265`（T063）、`:495`（§5 任务修复裁定记录）
- statement: 任务 ID 出现一处跳号（T004 已删，其余不重编号）与五处文件序倒置（T059 是文件首行却取最大序号；T060–T063 插在各阶段中部）。§5 记录了 T004 的删除理由，但 § Format、DoD-1/DoD-3 与 § Notes 均未声明「ID 允许跳号 / 不要求与文件序一致」。第 1 轮本包的机械核对把「T001…T058 唯一、无重号、无跳号」列为通过项，说明跳号此前不是被接受的形态。
- evidence: 机械枚举 62 行 ID = T001 T002 T003 T005 … T063，`T004` 缺失；`tasks.md:119` 为首个任务行、ID 为 T059；`tasks.md:495`「`T004` | **删除**…删除不重编号其余任务」；`tasks.md:90`–`:97`（§ Format）无 ID 连续性或文件序约定。
- propagation_surface: 任务 → 实现（`scripts/python/validate-tasks.py` 与 `account-clause-coverage.py` 是否假设 ID 连续属 **cross-domain**）
- category: inconsistency

### r2-wp03-F017 — LOW — inconsistency
- artifact: `contracts/channel-owner.contract.md:67`（C-080）、`:92`；`contracts/channel-selection.contract.md:31`（C-081）、`:33`（C-082）、`:49`、`:50`
- statement: 条款编号与文件序不再全局单调：channel-owner（6 份中的第 1 份）含 C-001…C-019 与 **C-080**，channel-selection（第 3 份）含 C-035…C-044 与 **C-081/C-082**。ID 仍唯一、无缺号，且各契约内单调（`green-cross-phase` 判据未破坏），但「按编号排序即文件序」这一第 1 轮机械核对所依赖的性质已失效；§4 的裁定记录只声明「条款序在各自契约内保持单调」。
- evidence: 机械复算 82 条定义的 (契约, ID) 序列：channel-owner = C-001…C-019, C-080；channel-selection = C-035…C-044, C-081, C-082；`tasks.md:478`「C-080 归 `contracts/channel-owner.contract.md`（T053 认领）、C-081 / C-082 归 `contracts/channel-selection.contract.md`（T055 认领）…条款序在各自契约内保持单调」；第 1 轮 `wp03-findings.md` §0「编号 C-001…C-079 唯一、无重号、无跳号、无越界」。
- propagation_surface: 计划 → 任务（按编号区间推定契约归属的工具或读者）
- category: inconsistency

### r2-wp03-F018 — LOW — inconsistency
- artifact: `tasks.md:159`（T011）、`:31`（GATE-2）、`:123`（T002）、`:155`（T010）、`:187`（T017）、`:223`（T025）、`:253`–`:259`（T029–T032）、`:291`–`:305`（T038–T045）、`:321`（T048）、`:325`（T050）↔ `tasks.md:110`（Path Conventions）
- statement: 第 1 轮 F019 的修复把 `verification.md` 统一为规范路径 `.specify/specs/122-super-sub-channel/verification.md`，但同一批修复漏掉了两族：① T011 行尾仍写裸 `verification.md`（该行是 F019 修复清单未覆盖的唯一任务行）；② `notes/…` 一族在 GATE-2 与 13 个任务行仍是裸相对路径，而 § Path Conventions 声明 Feature evidence 的规范位置是 `.specify/specs/122-super-sub-channel/`（`notes/`、`verification.md`、`coverage-baseline.txt`、`test-evidence/`）。同文件内 T003 与 T059 已用完整路径，`notes/` 与 `verification.md` 却混用。
- evidence: `tasks.md:159`（T011）末「读数落 `verification.md`」；`tasks.md:31`（GATE-2）「相对 `notes/baseline-mirror-check.txt` 零 NEW DIFF 行」；`tasks.md:123`（T002）「完整输出落 `notes/baseline-mirror-check.txt`」；`tasks.md:125`（T003）用完整路径 `.specify/specs/122-super-sub-channel/coverage-baseline.txt`；`tasks.md:110`（Path Conventions）上述声明；`tasks.md:469`（F-28 处置）列举的修复对象为「GATE-4 / GATE-5 / DoD-2 / DoD-7 / T018 / T026 / T033 / T046 / T051 / T052 与 § Task State Sigil、§ Path Conventions」，不含 T011。
- propagation_surface: 任务 → 实现（按裸路径执行会把证据落到仓库根而非 feature 目录；GATE-2 的比较对象路径与 T002 的产出路径若不同基准则门不可判）
- category: inconsistency

## 4. 计数

| 项 | 条数 | ids |
|----|------|-----|
| 本轮新增 CRITICAL | 0 | — |
| 本轮新增 HIGH | 4 | r2-wp03-F001 … r2-wp03-F004 |
| 本轮新增 MEDIUM | 11 | r2-wp03-F005 … r2-wp03-F015 |
| 本轮新增 LOW | 3 | r2-wp03-F016 … r2-wp03-F018 |
| 本轮新增合计 | 18 | |

分类分布：inconsistency 11 · coverage-gap 4 · ambiguity 2 · duplication 2 · underspecification 0 · 宪法冲突 0 · 特性链接问题 0。

第 1 轮本读域 C/H（5 条）判定：resolved 4 · partially-resolved 1 · unresolved 0 · invalidated-by-change 0。
第 1 轮本读域 MEDIUM/LOW（16 条）判定：resolved 12 · partially-resolved 2 · unresolved 2 · invalidated-by-change 0。

## 5. 零发现声明与读数来源声明

- **宪法冲突 0 条**：`.specify/constitution.md` 在读域外，本包未读、未作为判定依据；读域内未出现与 AGENTS.md 所载原则（One Source Of Truth / Closed-Set Claims / Grounded Naming / Temporary Directory Discipline / Script Interface Contract / Concurrent Development Safety）冲突的条款或任务行。r2-wp03-F009 与 r2-wp03-F008 是 One Source Of Truth 面的复制/词表分裂，按 inconsistency/duplication 记，不记为宪法冲突。
- **与 owner 页重复的第二份定义 0 条（CRITICAL 类）**：四张受保护既有表（下行七字段 / 上行五要素 / 四类消息 / 结算七值 / C1–C6 载体表）在 6 份契约 + tasks.md 中仍只被具名引用、从未被枚举；`C-?[1-6]` 形态的载体表行 ID 在读域内零命中。C-012、C-050、C-074 三条禁止条款本身只具名不枚举。§ Zero Second Mechanism 的成员名**不属**上述四张表，但 C-015 点名了两个成员——按 r2-wp03-F008 记为 MEDIUM，非 CRITICAL。
- **条款编号与绿点认领 0 缺陷**：82 条定义唯一无缺号；82 个 `[green:]` 认领与 82 条定义构成双射（0 dangling / 0 collision / 0 uncovered）；每契约的认领集中在单行（T053…T058），条款序在行内单调。
- **依赖图自身 0 缺陷**：111 条 `blockedBy` 边全部可解析，无自环、无环、无前向引用（跨故事覆盖缺口见 r2-wp03-F003，不属图缺陷）。
- **tests mode 决策一致**：`tasks.md:9` 判 ON 并给出确定性 grep 依据与 Principle VII 门不适用的理由；`tasks.md:510`（§7）维持 ON 且理由与新基线（FR 35 / SC 13）一致；7 个测试写作行与 DoD-4 的「六个契约测试模块 + 一个集成测试模块」一致；5 个红跑行与 7 个红先行文件一致（GATE-5 的块数判据缺口见 r2-wp03-F014）。
- **特性链接问题 0 条**：读域内不含 `.specify/features.md` 与 `.specify/features/122-super-sub-channel.md`；`tasks.md:5` 与 Plan-Derived Coverage 行 30/31 声明了绑定与 T049 的登记复核义务。索引/详情一致性判定需读域外制品，本包不作结论。
- **未复用第 1 轮对未触碰框架 owner 页的读数**：`shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`.specify/constitution.md`、`skills/internal/run-agent/**`、`skills/external/sdd-loop-driver/**`、`skills/internal/create-team/scripts/dispatch.sh` 均在读域外，本包**未读**、**未复用**第 1 轮对它们的任何读数；凡涉及它们的判定一律以读域内制品的字面引用为据，并已标 `cross-domain`。
- **跨域具名（不作判定，交归并者）**：`requirements.md` FR-015 / FR-021 的封闭成员集与 § Success Criteria 的 `BASELINE` 度量口径（r2-wp03-F003/F008/F009）、owner 页 § Zero Second Mechanism 的成员名（r2-wp03-F008）、`data-model.md` E-3 / E-4（C-011 / C-044 / C-022 引用）、`plan.md` § Expected Artifact Set 与 § Mirror Obligations（T052 / T048 引用）、`scripts/python/validate-tasks.py` 对 `[P]`+`blockedBy` 并存与 ID 跳号的处理（r2-wp03-F007 / F016）、`.specify/features*`（r2-wp03-F011）。

## 6. 读过的文件清单

读域内（判定依据）:
- `.specify/specs/122-super-sub-channel/contracts/channel-owner.contract.md`（101 行 / C-001…C-019 + C-080）
- `.specify/specs/122-super-sub-channel/contracts/capability-probe.contract.md`（67 行 / C-020…C-034）
- `.specify/specs/122-super-sub-channel/contracts/channel-selection.contract.md`（58 行 / C-035…C-044 + C-081…C-082）
- `.specify/specs/122-super-sub-channel/contracts/carrier-and-settlement.contract.md`（52 行 / C-045…C-054）
- `.specify/specs/122-super-sub-channel/contracts/engineering-discipline.contract.md`（70 行 / C-055…C-070）
- `.specify/specs/122-super-sub-channel/contracts/research.contract.md`（48 行 / C-071…C-079）
- `.specify/specs/122-super-sub-channel/tasks.md`（511 行 / 62 任务行 / T001–T003, T005–T063）

基线与口径（按 brief 授权）:
- `.specify/specs/122-super-sub-channel/test-evidence/analyze/wp03-findings.md`（第 1 轮本包 findings，只读）
- `.specify/skills/internal/analyze-artifacts/references/detection-and-severity.md`（严重级与传播面口径 owner）
- `git show e14962e04^:.specify/specs/122-super-sub-channel/contracts/channel-owner.contract.md`（读域内文件的上一修订，仅用于判定 r2-wp03-F006 的歧义是否本轮引入）

未读（读域外，未作为判定依据）: `requirements.md`、`plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`、`journal.md`、`checklists/`、`checkpoints/`、`.specify/features*`、`.specify/constitution.md`、`scripts/python/*.py`、`shared/`、`skills/`（除上述口径 owner）、`test-evidence/analyze/merged-report.md` 及其余 wp0N findings。
