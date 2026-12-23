# analyze-a3 findings — 136-sdd-loop-efficiency (round 1)

- package: `analyze-a3` / run `r20261222T154500Z-136a`
- read domain: 4 contracts + `tasks.md` + `coverage-baseline.txt` + `constitution.md` + `handoff.md`
- concurrency reading: `requested=24 / effective=1（本 worker 内）/ effective_reason=single-unit`

## Findings

### a3-F001
- id: a3-F001
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/136-sdd-loop-efficiency/handoff.md` L26, L30-49; `.specify/specs/136-sdd-loop-efficiency/tasks.md` L19, L35, L65, L350-353
- statement: handoff 将 T001–T047 整体移交 crew 却把完成这些任务所必需写入的文件（`tasks.md`、`verification.md`、`.specify/features.md`、`.specify/features/136-sdd-loop-efficiency.md`）列入全员禁止清单且不在 territory 内，T044–T047 及任务行闭合无法由 crew 合法执行。
- evidence: handoff.md L26 `T001–T047 (id range)`；L49 禁止 `requirements.md, tasks.md, verification.md, handoff.md` 与 `.specify/features.md, .specify/features/136-sdd-loop-efficiency.md`；territory L30-47 未含这些路径。tasks.md T044/T045/T046（L350-352）写 `verification.md`，T047（L353）翻转两载体 `Planned → Implemented`；expected-artifact 行 10（L65）把 `tasks.md` update 归 T047；DoD-1（L19）/GATE-3（L35）要求 `tasks.md` 全部行 `[X]`（当前全部为 `- [ ]`）。
- recommendation: 二选一并在两个制品同步：(a) handoff 将 Task Reference 限定为 crew 可写范围（如 T001–T043，另列 spec-side T044–T047 与 `tasks.md` 勾选职责），或 (b) 在 handoff territory 增补 `tasks.md`/`verification.md`/两个 feature 载体路径并为 C-62 声明明确例外；同时明确任务行 `[X]` 的写入者。

### a3-F002
- id: a3-F002
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/136-sdd-loop-efficiency/handoff.md` L33, L57; `.specify/specs/136-sdd-loop-efficiency/tasks.md` L221-353
- statement: handoff 要求每个完成任务写一条 `writeback/<T-NNN>.yaml`，但 tasks.md 47 条任务无任何一行创建或写回该记录。
- evidence: handoff.md L57 `One record per completed task at .specify/specs/136-sdd-loop-efficiency/writeback/<T-NNN>.yaml`；territory L33 允许 `writeback/**`；tasks.md T001–T047 与 DoD-1…DoD-9、GATE-1…GATE-6 全文无 `writeback/` 引用，也无对应拥有任务。
- recommendation: 在 tasks.md 增加 writeback 生成/收口任务与 evidence 路径（或声明由 driver/spec side 统一生成），否则从 handoff Writeback 移除该义务或改由 handoff 自身声明外部生成者。

### a3-F003
- id: a3-F003
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/136-sdd-loop-efficiency/tasks.md` L226; `.specify/specs/136-sdd-loop-efficiency/handoff.md` L30-49
- statement: T004 要求把 E2 baseline 行写入 `STATE_SPINE_PATH`，但该占位符在 tasks.md 未给出具体路径，且 handoff 禁止 `.specify/state/**`、territory 也无任何 state-spine 写路径。
- evidence: tasks.md L226 `record ... the E2 baseline row in the state spine at STATE_SPINE_PATH`（tasks.md 内无 `STATE_SPINE_PATH` 定义）；handoff.md L49 禁止 `.specify/state/**`；territory L30-47 不含 state spine 路径。
- recommendation: 在 tasks.md 写明 `STATE_SPINE_PATH` 具体值/所属 owner；若位于 `.specify/state/**`，在 handoff territory 增补该写路径或把 T004 的脊柱写入改由 spec side 执行并写回证据。

### a3-F004
- id: a3-F004
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/136-sdd-loop-efficiency/handoff.md` L47, L49
- statement: handoff territory 明确允许写 `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md`，但 forbidden 列表的 `contracts/**` 未限定作用域；若按仓级读法两者直接矛盾，T023 无合法执行路径。
- evidence: handoff.md L47 `write: .specify/specs/070-subagent-task-teams/contracts/wp-gate.md`；L49 forbidden 列出 `contracts/**` 无前缀限定；tasks.md T023（L287）编辑该文件。
- recommendation: 将 forbidden 的 `contracts/**` 限定为 `.specify/specs/136-sdd-loop-efficiency/contracts/**`（或删除仓级歧义），保留 070 路径的显式 write 例外。

### a3-F005
- id: a3-F005
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/136-sdd-loop-efficiency/tasks.md` L316-322, L369, L379
- statement: 依赖叙述声明 US5 依赖 US1 T008 的 `stage-prompts.md` 投影，且 T030 drift 守卫断言 stage-prompts 调用面 tokens，但 US5 任务行 T030–T036 的 blockedBy 均未包含 T008，任务图允许 US5 在 T008 前启动并使 T034 守卫假红。
- evidence: tasks.md L369/L379 `US5 ... depends on US1 T008 for the stage-prompts projection`；T033 L319 `do not edit ... stage-prompts.md (already projected in T008)`；T030 L316 断言 stage-prompts 调用面；T030–T036 blockedBy 链条（L316-322）仅含 T030/T031/T032/T033/T034，未见 T008。
- recommendation: 在 T030 或 T031 的 blockedBy 加入 T008（或至少 T034 blockedBy 加 T008），使任务图编码已声明的 US5←T008 依赖。

### a3-F006
- id: a3-F006
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/136-sdd-loop-efficiency/tasks.md` L335, L253, L270, L289, L322, L411
- statement: T038 镜像同步的 blockedBy 遗漏四个变异演练（T011/T017/T025/T036）与 T034/T035；变异演练会在恢复前临时改写 shipped 源文件，若与 T038 并发，`.specify/` 镜像可能捕获被变异的内容。
- evidence: T038 L335 blockedBy 仅 `T008,T009,T014,T015,T021,T022,T028,T032,T033,T037`；T011 L253 / T017 L270 / T025 L289 / T036 L322 均临时移除条款/检查并恢复；T038 同步 `stage-prompts.md`/`state-awareness.md`/`wp-gate.py`/`efficiency-model.md` 及调用面镜像；PKG-F 表（L411）却声明依赖 PKG-A…PKG-E（含变异任务）。
- recommendation: 将 `T011,T017,T025,T036,T034,T035`（或其完成节点）加入 T038 blockedBy，与 PKG-F 的包级依赖一致；或把变异演练改为在独立副本上执行。

### a3-F007
- id: a3-F007
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/136-sdd-loop-efficiency/contracts/parallel-admission-and-merge.contract.md` L16, L20, L22, L24; `.specify/specs/136-sdd-loop-efficiency/tasks.md` L282, L285
- statement: PA-03/PA-05/PA-06 未定义 `write_isolation` 的字段粒度（plan 级还是逐包级）及包间取值混合（一包 `worktree`、一包 `shared-tree`）时“有效 `write_isolation` 非 worktree”的判定，WG-19 准入谓词因此不可判定。
- evidence: PA-03 L16 将 `write_isolation` 称为闭集字段；PA-07 L24 要求在逐包夹具 `_write_pair(overlap=False)` 中补 `write_isolation: "worktree"`（暗示包级）；PA-05 L20 / PA-06 L22 使用单数“有效 `write_isolation`”且无混合值规则；T021 L285 需实现该候选判定。
- recommendation: 在 PA-05/PA-06 明确字段层级与混合取值判据（例如“任一候选包非 worktree 即触发”或“计划级字段优先级”），并在 T018/T019 增补混合值夹具。

### a3-F008
- id: a3-F008
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/136-sdd-loop-efficiency/contracts/parallel-admission-and-merge.contract.md` L26, L30; `.specify/specs/136-sdd-loop-efficiency/tasks.md` L301, L303
- statement: PA-08 规定合并须满足 WG-09/`max_turns` 上限且“合并为更少的有界包”，但未定义当全部候选合并超界时的分组/配对算法（全有或全无 vs 两两最大合并与顺序），驱动提示逻辑 T028 与 test-only 模型 T026 因此缺少确定判据。
- evidence: PA-08 L26 `在合并后仍满足既有单包有界上限...时，MUST 合并为更少的有界包...越界或成环 MUST NOT 合并`；PA-10 L30 与 T026 L301 仅断言 3 包→1 包与“越界不合并”；T028 L303 要求把规则写入 §13，但未含分组算法。
- recommendation: 在 PA-08 明确确定性分组规则（如“候选集合整体合并成功才合并，否则不合并”或“按确定性顺序贪心两两合并”），并在 PA-10/T026 增加该情形的夹具。

### a3-F009
- id: a3-F009
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/136-sdd-loop-efficiency/tasks.md` L125, L130, L248, L252, L265, L269, L336; `.specify/specs/136-sdd-loop-efficiency/contracts/context-budget.contract.md` L38
- statement: Clause Coverage 将 PD-09 与 CB-14 的 owning task 均记为 T039，但 T039 的命令/检查不运行证明这两条的关键测试，且 CB-14 的“23 码封闭表不变”无任何任务行显式断言。
- evidence: 表 L125 `PD-09 → T039`、L130 `CB-14 → T039`；T039 L336 仅运行 `test_shipped_surface_client_neutrality.py`/`test_non_regression_070.py`/`test_sdd_loop_driver_efficiency.py` 与文本扫描；CB-14 的既有钉住由 T016 L269 运行（`test_loop_state_recovery_contract.py`/`test_loop_state_contract.py`/`test_loop_state_check_spine_contract.py`/watch 测试），PD-09 的相邻 surface 无二次定义断言在 T006 L248 编写、T010 L252 运行；CB-14 契约 L38 的 23 码封闭表在 T012 L265 与 T016 命令中均未出现计数断言。
- recommendation: 将 CB-14 owning task 改为 T016，并在 T012 或 T016 增补 check-spine 违规码集合恰 23 的断言；将 PD-09 owning task 改为 T010（或 T006/T010 组合）或在 T039 的验证命令与检查项中加入 `test_sdd_loop_driver_stage_prompt_discipline.py` 的唯一 owner 检查。

### a3-F010
- id: a3-F010
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/136-sdd-loop-efficiency/contracts/prompt-discipline.contract.md` L22; `.specify/specs/136-sdd-loop-efficiency/tasks.md` L250, L252, L269, L320, L335
- statement: PD-06 要求既有钉住（含 `test_c18_mirror_pair_no_drift`）保持绿，但 T008 修改 `stage-prompts.md` 后直到 T038 才同步镜像；T010/T016/T034 均显式/实际不跑 c18，US1/US2/US5 检查点期间该既有钉住处于红态。
- evidence: PD-06 L22 钉住 `test_c18_mirror_pair_no_drift`；T008 L250 修改 `stage-prompts.md` 且未同步 `.specify/` 镜像；T010 L252 注 `mirror parity test_c18 is verified after the serial mirror sync in T038`；T038 L335 在全部源编辑之后才镜像；T016 L269、T034 L320 命令均无 c18。
- recommendation: 在 T008（或每个改源任务）同趟同步对应镜像并跑 c18，或在 PD-06/DoD-2 明确“既有钉住绿”仅在 T038/T040 之后的最终状态判定并记录该已知红窗口。

### a3-F011
- id: a3-F011
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/136-sdd-loop-efficiency/tasks.md` L251, L268, L319, L390-393
- statement: Dependencies 叙述称 T008→T009、T014→T015、T032→T033 须依序执行，但任务行只共同依赖前置 T007/T013/T031，未编码后序 blockedBy；且 L391 的“T014 then T015（T014 指向 T015 编辑的文件）”理由与顺序自相矛盾。
- evidence: L390 `T008 then T009 run in order after T007`，T009 L251 仅 blockedBy T007；L391 `T014 then T015 run in order after T013 (T014 points at the file T015 edits)`，T015 L268 仅 blockedBy T013 且 `[P]`；L393 `T032 then T033 run in order after T031`，T033 L319 仅 blockedBy T031。
- recommendation: 补齐 blockedBy 边（T009→T008、T015 与 T014 的先后按实际 owner 依赖确定、T033→T032），或改写 L390-393 为“可在同一包内并行/按内容锚点定位”。

### a3-F012
- id: a3-F012
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/136-sdd-loop-efficiency/contracts/context-budget.contract.md` L14
- statement: CB-02 括号内“数值只由该 owner 定义，本文与 owner 文档不复写数字”自相矛盾：owner 文档正是数值定义点，“owner 文档不复写数字”语义不成立。
- evidence: CB-02 L14 `数值只由该 owner 定义，本文与 owner 文档不复写数字`。
- recommendation: 改为“数值只由该 owner 定义，本文与其他文件不复写数字”，或在守卫中按“除 owner 外不得出现阈值字面量”表述。

COUNTS: C=0 H=1 M=9 L=2 TOTAL=12
