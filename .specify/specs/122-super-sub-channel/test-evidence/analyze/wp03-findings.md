# analyze-wp03 findings — 122-super-sub-channel

- line: `122-super-sub-channel` · run: `r20261209T035636Z-122a` · stage: `analyze` · WP: `analyze-wp03` · attempt: `wp03-a1-w1`
- 读域（文件级）: `.specify/specs/122-super-sub-channel/contracts/`（6 份 / 79 条款）、`.specify/specs/122-super-sub-channel/tasks.md`（58 任务行）
- 口径 owner（按指针）: `skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`；角色 `agents/templates/sdd-analysis-worker.agent.md`
- 只读执行；本文件是唯一写面。

## 0. 机械核对读数（可复算）

| 核对项 | 读数 | 结论 |
|--------|------|------|
| 契约条款定义数 | 6 份合计 79 条（channel-owner 19 / capability-probe 15 / channel-selection 10 / carrier-and-settlement 10 / engineering-discipline 16 / research 9） | 编号 C-001…C-079 唯一、无重号、无跳号、无越界 |
| 条款 → `[green:]` 认领 | 79 个 tag / 79 个不同 `(契约, 条款)` / 0 dangling / 0 collision / 0 uncovered | DoD-3「各被恰一条认领一次」成立 |
| 条款 → 计划测试模块 → 测试作者行 | 79/79 条款均被其 `可追溯性` 表所列测试模块的作者行显式点名（T006/T012/T019/T027/T034/T036） | 0 条款未被任何任务行提及 |
| 契约 `可追溯性` 表行数 | 19/15/10/10/16/9 = 79，与条款定义一一对应 | 0 缺行 / 0 冗行 |
| 契约引用 FR 覆盖 | 条款与追溯表合计引用 FR-001…FR-031，31 个全覆盖、无缺号 | 契约侧 FR 无覆盖缺口 |
| 任务行窄模式 `^- [ ] T[0-9]{3}` | 58 个任务行全部匹配；T001…T058 唯一、无重号、无跳号 | 通过（例外见 wp03-F017） |
| `blockedBy` 依赖图 | 55 条依赖边全部可解析；0 自环；0 环（DFS 无回边）；0 前向引用 | 无环 |
| 禁止复制的四张既有表 | 「下行七字段 / 上行五要素 / 四类消息 / 结算七值 / C1–C6 载体表」在 6 份契约 + tasks.md 中**只被具名、从未被枚举**；`C-?[1-6]` 载体行 ID 零命中 | 无第二份定义（见 §3 零发现声明） |
| tests mode 决策 | ON（第 9 行）；测试写作行 T006/T012/T019/T027/T034/T035/T036 共 7 个模块 = DoD-4「六个契约测试模块 + 一个集成测试模块」 | 有对应测试写作任务 |
| 任务行产出路径 | 58/58 行均含至少一个反引号路径 | 无「无产出路径」行 |

## 1. Findings

### wp03-F001 — HIGH — inconsistency
- artifact: `.specify/specs/122-super-sub-channel/contracts/capability-probe.contract.md:19`（C-024）↔ `tasks.md:172`（T012）、`tasks.md:180`（T014）
- statement: 同一封闭探测阶梯在三处给出三个不同的阶数：契约编号 ①②③④（4 阶，④ 内含 3 个子分支 = 6 个具名结果），T012 与 T014 均写「五阶 / 五阶梯」，T014 自身又枚举 6 个结果分支。
- evidence: C-024 文本含 4 个序号标记（①②③④）；`tasks.md:172` 「封闭阶梯五阶各有具名结果且无未命名分支（C-024）」；`tasks.md:180` 「实现 C-024 的封闭五阶梯」后列 6 条 `读数/理由` 对。
- category: inconsistency
- propagation_surface: 计划 → 任务 / 实现（T012 的断言与 T014 的实现将按不同阶数落地）

### wp03-F002 — HIGH — inconsistency
- artifact: `tasks.md:36`（GATE-7）↔ `tasks.md:24`（DoD-8）
- statement: GATE-7 的检查命令把 `shared/definitions/superagent-definitions.md` 列入「`git diff` 输出为空」的对象集，而同一行的括号说明自认该文件整文件 diff 因新增通道节而**非空**；DoD-8 对同一对象正确地只取 § Carrier Evidence 与 § Termination 两段。两处对同一对象给出互斥的比较单位。
- evidence: `tasks.md:36` check 字面量含 `git diff -- shared/definitions/superagent-definitions.md …` 且要求「输出为空」，同行括号写「owner 页整文件 diff 因新增通道节而**非空**」；`tasks.md:24` DoD-8 的对象写作「owner 页 § Carrier Evidence 与 § Termination」。T008（`tasks.md:150`）就地新增通道节，故整文件 diff 必非空。
- category: inconsistency
- propagation_surface: 任务 → 实现（完成门按字面检查无法通过）

### wp03-F003 — HIGH — ambiguity
- artifact: `contracts/channel-owner.contract.md:11`（C-001）、`:93`（守卫义务）↔ `tasks.md:158`（T011）
- statement: C-001 的「全仓定义性正文计数恰为 1」判据的扫描范围写作「`.specify/` 运行时副本」，未区分「整个 `.specify/`」与「镜像子树（`.specify/shared/`、`.specify/scripts/`、`.specify/skills/`）」；按前者读法，本特性自己的契约文件即是非 owner 文件且已含成员集规范性正文，计数为 1 不可达，且 C-001 的逆样本条件已被本仓自身满足。
- evidence: C-002（`:13`）在契约内写「成员集 MUST 恰为两个机器标识 `protocol`（协议通道）与 `stdio`（标准流通道）」；C-009（`:27–45`）在契约内完整给出两张封闭表；`tasks.md:142`（T006）同样枚举 `protocol` / `stdio`。C-001 逆样本（`:93`）为「在任一非 owner 文件种植一份成员枚举 → 红」，而 `.specify/specs/122-super-sub-channel/contracts/channel-owner.contract.md` 即是这样的非 owner 文件。T011（`tasks.md:158`）复述同一扫描范围并断言计数为 1。
- category: ambiguity
- propagation_surface: 计划 → 任务 / 实现（C-001 与 T011 的断言可能自始不可满足）

### wp03-F004 — HIGH — inconsistency
- artifact: `contracts/capability-probe.contract.md:19`（C-024）、`:7`（契约头）
- statement: C-024 的第 ④ 阶写「按 C-010 的载体形态表取读数与理由」，但载体形态判定表由 C-009 表二拥有；C-010 是「读数来源唯一性」，不含任何表。同一错指在契约头重复一次。
- evidence: `channel-owner.contract.md:36–43` 表二标题为「载体形态判定表（按载体形态成键）」，位于 C-009 条款体内；`channel-owner.contract.md:47` C-010 标题为「读数来源唯一性」，全文无表。`capability-probe.contract.md:7` 写「也不拥有协议标记集与载体形态表（归同一契约的 C-009 / C-010）」——同一句内 C-009 正确、C-010 错误，且「同一契约」指代不明（capability-probe 自身不含表）。
- category: inconsistency
- propagation_surface: 计划 → 任务 / 实现（T014 按此指针实现阶梯第 ④ 阶）

### wp03-F005 — HIGH — duplication
- artifact: `contracts/channel-owner.contract.md:49`（C-011）、`:57`（C-015）；`contracts/channel-selection.contract.md:29`（C-044）；`contracts/engineering-discipline.contract.md:11`（C-055）
- statement: 「不新建第二状态面 / 第二 registry / 第二存储根」这一义务在四条分属三份契约的条款中各定义一次，成员集互不相同；承担机械审计的 C-055 成员集不含 C-015 的第二渲染器、派发器、transport、通知通道、持久化根，故一个新增通知通道或第二渲染器的变更集可同时通过 C-055 审计并违反 C-015。
- evidence: C-011 成员集 = {第二状态面, 第二 registry, 第二存储根}；C-044 = {第二状态面, 第二 registry, 第二存储根, 通道专用日志根}；C-015 = {持久化根, registry, 第二渲染器, 派发器, 调度器, 队列, transport, 通知通道}；C-055 = {常驻服务, 守护进程, 调度器, 第二 registry, 第二状态面, 集成队列, 第二 ownership}（`:66` 守卫义务复述同一 7 成员集）。T038（`tasks.md:282`）与 T057（`tasks.md:330`）按 C-055 的 7 成员集计数；C-015 的唯一计划测试是 `test_communication_channel.py::test_zero_second_mechanism_reconciliation`（owner 页文本在场断言），无变更集审计。
- category: duplication
- propagation_surface: 计划 → 任务 / 实现

### wp03-F006 — MEDIUM — duplication
- artifact: 5 处 `可追溯性` 表：`channel-owner.contract.md:76/:86/:81`；`channel-selection.contract.md:38/:44`；`capability-probe.contract.md:56`；`carrier-and-settlement.contract.md:35/:43`；`engineering-discipline.contract.md:60`
- statement: 5 个计划测试函数各被两条分属不同契约的条款同时指定为唯一计划测试，两条条款因此无法被独立验证；其中 4 对的条款文本本身高度重叠。
- evidence: `test_channel_probe.py::test_probe_host_surface` ← C-016 + C-031；`test_communication_channel.py::test_additive_fields_only` ← C-011 + C-044；`test_channel_selection.py::test_selection_matrix_exhaustive` ← C-006 + C-038；`test_carrier_and_settlement.py::test_no_new_carrier_and_engine_untouched` ← C-013 + C-045；`test_carrier_and_settlement.py::test_legacy_records_untouched` ← C-053 + C-068。79 条款对应 74 个不同测试函数。
- category: duplication
- propagation_surface: 计划 → 任务 / 实现

### wp03-F007 — MEDIUM — inconsistency
- artifact: 6 份契约的 `**FR 覆盖**` 头行 vs 各自条款体与 `可追溯性` 表的 FR 列
- statement: 6/6 份契约的 FR 覆盖头行与该契约自身条款/追溯表实际引用的 FR 集合不一致（4 份漏报、1 份漏报+多报、1 份多报）。
- evidence: channel-owner 头 9 个 FR，条款实引 20 个（漏 FR-009/010/011/012/013/014/016/020/025/026/030）；channel-selection 头 4 个，实引 8 个（漏 FR-004/015/016/021）；engineering-discipline 头 9 个，实引 11 个（漏 FR-015/029）；research 头 2 个，实引 4 个（漏 FR-008/021）；capability-probe 头 6 个，实引 7 个（漏 FR-027）；carrier-and-settlement 头 7 个，实引 7 个但成员不同（见 wp03-F008）。
- category: inconsistency
- propagation_surface: 计划 → 任务（FR→契约映射表按头行读会漏掉 11 个 FR 的归属）

### wp03-F008 — MEDIUM — coverage-gap
- artifact: `contracts/carrier-and-settlement.contract.md:4`（头行）
- statement: 该契约的 FR 覆盖头行声明 FR-015，但契约内 10 条条款的条款体与 `可追溯性` 表均未引用 FR-015；同时 C-049 引用了头行未声明的 FR-004。头行因此既多报又漏报。
- evidence: 条款/追溯表实引 FR 集合 = {FR-004, FR-005, FR-006, FR-016, FR-017, FR-020, FR-027}；头行 = {FR-005, FR-006, FR-015, FR-016, FR-017, FR-020, FR-027}。FR-015 在本读域内由 C-041（channel-selection）与 C-064（engineering-discipline）承担。
- category: coverage-gap
- propagation_surface: 计划 → 任务

### wp03-F009 — MEDIUM — inconsistency
- artifact: `tasks.md:118`（T001）、`:120`（T002）、`:124`（T004）↔ `tasks.md:340`（Phase Dependencies）
- statement: 阶段依赖正文写「T001 必须先于本阶段其余行（`notes/` 目录与改前基线）」，但 T002–T005 均标 `[P]`（格式定义：不同文件、无依赖）且无 `blockedBy: T001`；T002 与 T004 的产出路径落在 T001 才创建的 `notes/` 目录内。
- evidence: `tasks.md:340` 「T001 必须先于本阶段其余行」；`tasks.md:91` `[P]` 定义为「Can run in parallel (different files, no dependencies)」；T002 产出 `notes/baseline-mirror-check.txt`、T004 产出 `notes/red-first-evidence.md`，二者所在目录由 T001（`tasks.md:118` 「建 … `notes/` 目录」）创建；T002/T003/T004/T005 的 `blockedBy` 标签缺失（13 个无依赖标签行之一）。
- category: inconsistency
- propagation_surface: 任务 → 实现（调度器按 `[P]` 可在 T001 之前起 T002/T004）

### wp03-F010 — MEDIUM — duplication
- artifact: `tasks.md:124`（T004）、`:146/:176/:208/:242/:278`（T007/T013/T020/T028/T037）、`:320`（T052）↔ `tasks.md:34`（GATE-5）
- statement: 红先行记录有两个承载文件：五个红跑行把红输出写入 `notes/red-first-evidence.md`，而 GATE-5 只扫描 `verification.md` 的 `## Red-run record — ` 块；T052 要求在 `verification.md` 写出这些块但未指明来源，两份同 schema 记录可各自漂移。
- evidence: T004 建 `notes/red-first-evidence.md` 骨架并声明「块语法、字段集与有效性规则归 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary」；GATE-5 (A) 的 awk 只在 `verification.md` 上计数 `red_run_command|exit_code|failing_count|failing_names|evidence_path`；T052（`tasks.md:320`）写「按 … 指针的 red-run record 块（每个红先行测试文件一个块，五字段齐备）」，未指名从 `notes/red-first-evidence.md` 转录。
- category: duplication
- propagation_surface: 任务 → 实现

### wp03-F011 — MEDIUM — underspecification
- artifact: `tasks.md:24`（DoD-8）、`:36`（GATE-7）、`:252`（T032）、`:294`（T044）；`contracts/carrier-and-settlement.contract.md:51`（C-053 守卫义务）
- statement: 全部以裸 `git diff` 为判据的零改动检查均未声明比较基线（工作树 vs 暂存区 vs 某 commit）；`tasks.md:419` 允许「Commit after each task or logical group」，提交后 `git diff` 对已提交改动恒为空，判据随之失效。
- evidence: 5 处判据字面量均为「`git diff` 为空 / 输出为空」，无一处带 `--cached`、`HEAD` 或 commit ref；`tasks.md:419` Notes 写「Commit after each task or logical group」。T029（`tasks.md:246`）与 C-046/C-047/C-048 守卫义务改用 `sha256sum` 段落读数，是本读域内唯一不依赖 `git diff` 的零改动判据。
- category: underspecification
- propagation_surface: 任务 → 实现

### wp03-F012 — MEDIUM — coverage-gap
- artifact: `tasks.md:85`（Environment Prerequisites）
- statement: pytest 解释器被实测判为 `partial`（唯一入口解析失败），并声明「实现阶段 MUST 先解决解释器解析」，但 58 个任务行中没有任何一行认领该解决动作，而 T001(g) 的失败名单冻结与 GATE-1 都依赖该入口可用。
- evidence: `tasks.md:85` probe 读数 `error: no interpreter with pytest found (tried SPECKIT_PYTHON, .venv/bin/python, python3, python)`，affected 列点名 T007/T013/T020/T028/T037/T051 与 GATE-1；全文检索 `SPECKIT_PYTHON` / `.venv` / `解释器` 只命中第 85 行本身，零任务行认领。
- category: coverage-gap
- propagation_surface: 任务 → 实现

### wp03-F013 — MEDIUM — duplication
- artifact: `contracts/engineering-discipline.contract.md:37`（C-068）↔ `contracts/carrier-and-settlement.contract.md:27`（C-053）、`:29`（C-054）
- statement: C-068「迁移兼容」的两半分别是 C-053（既有记录与 legacy 不改写）与 C-054（既有 runner 继续可判）的近乎逐字重述，但 C-068 的唯一计划测试指向 C-053 的测试函数，其 runner 半边无独立证据。
- evidence: C-068 文本「既有 runner 与既有线…MUST 继续可读可判；既有记录 MUST NOT 被改写，legacy 记录按既有 legacy 规则处理」；C-053 文本「既有记录与 legacy 记录 MUST NOT 被改写，仍可读，且按既有 legacy 规则处理」；C-054 文本「既有 runner…MUST 在通道维度引入后继续可读可判」。C-068 计划测试 = `test_carrier_and_settlement.py::test_legacy_records_untouched`（= C-053 的测试）；C-054 的测试是 `::test_existing_runners_still_judge`。
- category: duplication
- propagation_surface: 计划 → 任务（T057 认领 C-068、T056 认领 C-053/C-054）

### wp03-F014 — MEDIUM — duplication
- artifact: `contracts/channel-owner.contract.md:53`（C-013）↔ `contracts/carrier-and-settlement.contract.md:11/13/15/17`（C-045/C-046/C-047/C-048）
- statement: C-013 把「不引入新回传载体」+「§ Carrier Evidence 与 § Termination 零改动」+「`role-edge-check.py` 与其契约测试零改动」四项义务合并重述一遍，与 carrier-and-settlement 契约的 C-045…C-048 逐项对应，两组各自被不同绿点行认领。
- evidence: C-013 文本含「不引入新的回传载体」「§ Carrier Evidence 与 § Termination MUST 零改动」「`scripts/python/role-edge-check.py` 与其契约测试 MUST 零改动」；C-045「MUST NOT 引入新的回传载体」、C-046「§ Carrier Evidence 封闭表 MUST 零改动」、C-047「§ Termination MUST 零改动」、C-048「`scripts/python/role-edge-check.py` MUST 零改动…`tests/contract/test_role_edge_engine.py` MUST 零改动」。C-013 计划测试 `test_no_new_carrier_and_engine_untouched` 与 C-045 的计划测试同名（见 wp03-F006）。
- category: duplication
- propagation_surface: 计划 → 任务

### wp03-F015 — MEDIUM — duplication
- artifact: `tasks.md:180`（T014）↔ `contracts/capability-probe.contract.md:19`（C-024）
- statement: T014 的任务行把 C-024 封闭阶梯的 6 个 `读数/理由` 结果分支逐条内联复述，构成契约条款之外的第二份枚举副本；两份副本之间没有任何漂移检测机制。
- evidence: `tasks.md:180` 内联 6 组（`unsupported`/`cli-not-found`、`undetermined`/`surface-unreadable`、`undetermined`/`surface-timeout`、`unsupported`/`no-protocol-surface-declared`、查形态表、`undetermined`/`envelope-unverifiable`），与 C-024 的 6 个具名结果一一对应但位于不同文件；`tasks.md:94` 的 `[green:]` 机制只跟踪条款认领，不跟踪任务行内的枚举副本。
- category: duplication
- propagation_surface: 任务 → 实现

### wp03-F016 — MEDIUM — duplication
- artifact: `contracts/capability-probe.contract.md:33`（C-031）、`:35`（C-032）↔ `contracts/channel-owner.contract.md:59`（C-016）
- statement: 探测宿主面义务在三处重叠定义：C-016 与 C-031 都把宿主面定位到 `skills/internal/run-agent/references/dispatch-preflight.md` 的附加段，C-031 与 C-032 都要求既有五族表零改动但各自给出不同的「零改动」成员集。
- evidence: C-016「其**派发前宿主面**是 `skills/internal/run-agent/references/dispatch-preflight.md` 的附加探测段」；C-031「落在 … `dispatch-preflight.md` 的一个附加段。既有五族前置检查表的行集、判定与失败处置链 MUST 零改动」；C-032「MUST NOT 改变既有五族前置检查表的族编号、族名或行数」。C-031 成员集 = {行集, 判定, 失败处置链}；C-032 成员集 = {族编号, 族名, 行数}。C-031 与 C-016 共享同一计划测试函数（见 wp03-F006）。
- category: duplication
- propagation_surface: 计划 → 任务

### wp03-F017 — LOW — inconsistency
- artifact: `tasks.md:415`、`:416`（`## Notes` 段）
- statement: tasks.md 中有 2 行以 `- [` 开头但不匹配窄模式 `^- [ ] T[0-9]{3}`，位于 Notes 段而非任务行区；若窄模式校验按「所有以 `- [` 开头的行」扫描，这两行会被计为格式错误。
- evidence: `tasks.md:415` = `- [P] tasks = different files, no dependencies`；`tasks.md:416` = `- [Story] label maps task to specific user story for traceability`。58 个真实任务行（T001…T058）全部匹配窄模式。GATE-3 的 `grep -cE '^- \[[ >]\]'` 不命中这两行（`[` 后为 `P` / `S`），故 GATE-3 不受影响；窄模式校验器的实际扫描范围在读域外（cross-domain）。
- category: inconsistency
- propagation_surface: 任务 → 实现（取决于 `validate-tasks.py` 的扫描范围）
- cross-domain: 需归并者对照 `scripts/python/validate-tasks.py` 的窄模式实现

### wp03-F018 — LOW — ambiguity
- artifact: `contracts/channel-selection.contract.md:17`（C-038）
- statement: C-038 正文写「每格选中的通道与记录的理由字段 MUST 一致且非空」，未指名「理由字段」是 `channel_reason`（封闭四值）还是探测理由（封闭八值）；只有同文件守卫义务行才消歧为 `channel_reason`。
- evidence: C-038 正文用「记录的理由字段」；`:48` 守卫义务写「每格断言选中通道与 `channel_reason` 的对应关系与 `channel-owner.contract.md` C-006 表一致」。C-006 的 `channel_reason` 封闭域为 4 值（`channel-owner.contract.md:21`），C-008 的探测理由封闭域为 8 值（`:25`）。
- category: ambiguity
- propagation_surface: 计划 → 任务

### wp03-F019 — LOW — inconsistency
- artifact: `tasks.md:34`（GATE-5）、`:33`（GATE-4）↔ `tasks.md:30`（GATE-1）、`:32`（GATE-3）
- statement: 完成门对同一批文件混用路径限定：GATE-1/GATE-3 用仓库相对路径（`.specify/specs/122-super-sub-channel/tasks.md`），GATE-4/GATE-5 用裸 `verification.md`；而 `verification.md` 的规范位置在 Path Conventions 中声明为 `.specify/specs/122-super-sub-channel/` 下。
- evidence: `tasks.md:32` `grep -cE '^- \[[ >]\]' .specify/specs/122-super-sub-channel/tasks.md`；`tasks.md:34` awk 作用于裸 `verification.md`；`tasks.md:109` Path Conventions 写「Feature evidence: `.specify/specs/122-super-sub-channel/`（`notes/`、`verification.md`、`coverage-baseline.txt`、`test-evidence/`）」。
- category: inconsistency
- propagation_surface: 任务 → 实现

### wp03-F020 — LOW — underspecification
- artifact: `tasks.md:39`（GATE-10）
- statement: GATE-10 的检查对象写作「同一目标 CLI」，未指名是哪一只 CLI；同一判据在 T018 中被具体化为「真实 CLI `qodercli` 与夹具各连续探测 ≥3 次」，两处的对象范围不同。
- evidence: `tasks.md:39` 「同一目标 CLI 连续三次探测的输出与退出码逐字节相同，且探测前后 `git status --porcelain` 读数不变」；`tasks.md:190`（T018）「对真实 CLI `qodercli` 与夹具各连续探测 ≥3 次」；`tasks.md:86` 环境前置记录 `qodercli --version` → `1.1.108`。
- category: underspecification
- propagation_surface: 任务 → 实现

### wp03-F021 — LOW — inconsistency
- artifact: `tasks.md:310`（T047）↔ `tasks.md:346`（Phase Dependencies）
- statement: T047 标 `[P]` 且无 `blockedBy`，但其产出内容按指针指向 T008 产出的通道节，而 Phase Dependencies 声明 Polish 阶段依赖全部用户故事完成。
- evidence: `tasks.md:310` T047 无 `blockedBy` 标签（13 个无依赖标签行之一），内容为「按指针指向 `shared/definitions/superagent-definitions.md` 的通道节」；`tasks.md:346` 「Polish (Phase 7): 依赖全部用户故事完成」；通道节由 T008（`tasks.md:150`）产出。
- category: inconsistency
- propagation_surface: 任务 → 实现

## 2. 计数

| severity | 条数 | ids |
|----------|------|-----|
| CRITICAL | 0 | — |
| HIGH | 5 | wp03-F001 … wp03-F005 |
| MEDIUM | 11 | wp03-F006 … wp03-F016 |
| LOW | 5 | wp03-F017 … wp03-F021 |
| 合计 | 21 | |

分类分布：inconsistency 9 · duplication 6 · ambiguity 3 · underspecification 2 · coverage-gap 2 · 宪法冲突 0 · 特性链接问题 0（读域内无 `.specify/features*` 制品，见 §3）。

## 3. 零发现声明（带证据）

- **宪法冲突 0 条**：读域内无 `.specify/constitution.md`（读域外，未作为判定依据）；读域内未出现与 AGENTS.md 所载原则（One Source Of Truth / Closed-Set Claims / Grounded Naming / Temporary Directory Discipline / Script Interface Contract / Concurrent Development Safety）冲突的条款或任务行。契约侧对脚本接口契约、目录治理、并发写者、命名有据均设专条（C-058/C-059/C-060/C-069）。
- **与 owner 页重复的第二份定义 0 条（CRITICAL 类）**：四张受保护既有表在 6 份契约 + tasks.md 中只被具名引用、从未被枚举——「下行七字段」命中 6 处、「上行五要素」8 处、「四类消息」8 处、「结算七值」7 处，全部为「MUST NOT 复制 / 按路径引用 / 不得出现定义性正文」句式；`C-?[1-6]` 形态的载体表行 ID 在读域内零命中。C-012、C-050、C-074 三条禁止条款本身也只具名不枚举。
- **条款编号与绿点认领 0 缺陷**：79 条定义唯一无缺号；79 个 `[green:]` 认领与 79 条定义构成双射（0 dangling / 0 collision / 0 uncovered）；每契约的认领集中在单行（T053…T058），条款序在行内单调，不触发 `green-cross-phase`。
- **依赖图 0 缺陷**：55 条 `blockedBy` 边全部可解析，无自环、无环、无前向引用。
- **tests mode 决策一致**：第 9 行判 ON 并给出确定性 grep 依据与 Principle VII 门不适用的理由；7 个测试写作行（T006/T012/T019/T027/T034/T035/T036）与 DoD-4 的「六个契约测试模块 + 一个集成测试模块」一致；五个红跑行（T007/T013/T020/T028/T037）与 GATE-5 的「每个红先行测试文件一个块」一致（7 个红先行文件）。
- **特性链接问题 0 条**：读域内不含 `.specify/features.md` 与 `.specify/features/122-super-sub-channel.md`；tasks.md 第 5 行与 Plan-Derived Coverage 行 30/31 声明了绑定与 T049 的登记复核义务。索引/详情一致性判定需读域外制品，本包不作结论。
- **跨域具名（不作判定，交归并者）**：`data-model.md` E-3 / E-4（C-011、C-044、C-022 引用）、`plan.md` § Expected Artifact Set 与 § Mirror Obligations（T052、T048 引用）、`requirements.md` § 调研问题七条（C-071 引用）、`scripts/python/validate-tasks.py` 窄模式扫描范围（wp03-F017）、`.specify/features*`（§3 末条）。

## 4. 读过的文件清单

读域内（判定依据）:
- `.specify/specs/122-super-sub-channel/contracts/channel-owner.contract.md`（96 行 / C-001…C-019）
- `.specify/specs/122-super-sub-channel/contracts/capability-probe.contract.md`（67 行 / C-020…C-034）
- `.specify/specs/122-super-sub-channel/contracts/channel-selection.contract.md`（51 行 / C-035…C-044）
- `.specify/specs/122-super-sub-channel/contracts/carrier-and-settlement.contract.md`（52 行 / C-045…C-054）
- `.specify/specs/122-super-sub-channel/contracts/engineering-discipline.contract.md`（70 行 / C-055…C-070）
- `.specify/specs/122-super-sub-channel/contracts/research.contract.md`（48 行 / C-071…C-079）
- `.specify/specs/122-super-sub-channel/tasks.md`（423 行 / T001…T058）

授权文件（口径与角色，按 brief 具名）:
- `.specify/skills/internal/analyze-artifacts/SKILL.md`
- `.specify/skills/internal/analyze-artifacts/references/detection-and-severity.md`
- `.specify/agents/templates/sdd-analysis-worker.agent.md`

未读（读域外，未作为判定依据）: `requirements.md`、`plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`、`journal.md`、`checklists/`、`checkpoints/`、`.specify/features*`、`.specify/constitution.md`、`scripts/python/*.py`、`shared/`、`skills/`。
