# analyze-a3 R2 findings — 136-sdd-loop-efficiency (round 2, full re-run)

- package: `r2-a3` / run `r20261222T154500Z-136a` / round `2` (full re-run, no untouched-domain reuse)
- read domain: 4 contracts + `tasks.md` + `coverage-baseline.txt` + `constitution.md` + `handoff.md`
- concurrency reading: `requested=24 / effective=1（本 worker 内）/ effective_reason=single-unit`
- input state: repair-r1 commit `1e7768891` touched `handoff.md` (Task Reference split, Writeback sentence) and `tasks.md` (EAS count 47 → 50 in L9/L52/L107); the 4 contracts, `coverage-baseline.txt` and `constitution.md` are unchanged since R1.

## New Findings (R2)

### a3-R2-F001
- id: a3-R2-F001
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/136-sdd-loop-efficiency/handoff.md` L26, L30-49; `.specify/specs/136-sdd-loop-efficiency/tasks.md` L48, L223, L348
- statement: handoff L26 断言 T001–T043 所需写路径全部位于 `## Territory`，但 T001 与 T042 的 scratch 规则明确指向 `.specify/.tmp/`，该路径既不在 Territory 也不在 forbidden 清单，crew 被允许写/清理的 sanctioned scratch 根实际不可写。
- evidence: handoff.md L26 `every write path these tasks need lies inside ## Territory`；Territory L30-49 无 `.specify/.tmp/**`；tasks.md L48 规定 `not-ignored` 时改用受制裁根 `.specify/.tmp/`；T001 L223 `any scratch path MUST be ... use .specify/.tmp/`；T042 L348 `clean only scratch this task created under .specify/.tmp/`。
- recommendation: 在 handoff Territory 增补 `write: .specify/.tmp/**`（与宪法 XVII / gitignore 纪律的受制裁根一致），或同步收窄 T001/T042 的 scratch 表述使其落在 Territory 内；两个制品同趟对齐。

### a3-F002 (carried-open)
- id: a3-F002
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/136-sdd-loop-efficiency/handoff.md` L35, L59; `.specify/specs/136-sdd-loop-efficiency/tasks.md` L221-353
- statement: handoff Writeback 要求每个完成任务写 `writeback/<T-NNN>.yaml`，但 tasks.md 仍未出现任何 `writeback/` 引用或拥有任务（含新增的 T044–T047 说明）。
- evidence: handoff.md L59 `One record per completed task at .../writeback/<T-NNN>.yaml`，L35 允许 `writeback/**`；`grep -n writeback tasks.md` 零命中；T001–T047 与 DoD/GATE 无该义务的拥有行。
- recommendation: 在 tasks.md 增补 writeback 生成/收口任务及证据路径（或声明由 spec side 在任务闭合时统一生成），并同步 handoff L59。

### a3-F003 (carried-open)
- id: a3-F003
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/136-sdd-loop-efficiency/tasks.md` L226; `.specify/specs/136-sdd-loop-efficiency/handoff.md` L26, L51
- statement: T004 仍要求把 E2 baseline 行写入未定义的 `STATE_SPINE_PATH`，而 handoff 禁止 `.specify/state/**`、Territory 无 state-spine 写路径，且 L26 仍断言全部写路径在 Territory 内。
- evidence: tasks.md L226 `record ... the E2 baseline row in the state spine at STATE_SPINE_PATH`（全文仅此一处，无定义）；handoff.md L51 禁止 `.specify/state/**`；Territory L30-49 无 state spine 路径；handoff L26 的“every write path ... lies inside ## Territory”与该行直接冲突。
- recommendation: 在 tasks.md 写明 `STATE_SPINE_PATH` 的具体值/owner；若位于 `.specify/state/**`，在 handoff Territory 增补写路径或把 T004 的脊柱写入改由 spec side 执行并回写证据。

### a3-F004 (carried-open)
- id: a3-F004
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/136-sdd-loop-efficiency/handoff.md` L49, L51
- statement: Territory 显式允许写 `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md`，而 forbidden 的 `contracts/**` 仍未限定作用域，仓级读法下两者矛盾，T023 仍无无歧义的合法路径。
- evidence: handoff.md L49 `write: .specify/specs/070-subagent-task-teams/contracts/wp-gate.md`；L51 forbidden 列出 `contracts/**` 无前缀限定；tasks.md T023 L287 编辑该 070 文件。
- recommendation: 将 forbidden 的 `contracts/**` 限定为 `.specify/specs/136-sdd-loop-efficiency/contracts/**`，保留 070 路径的显式例外。

### a3-F005 (carried-open)
- id: a3-F005
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/136-sdd-loop-efficiency/tasks.md` L316-322, L369, L379
- statement: 依赖叙述仍声明 US5 依赖 US1 T008 的 `stage-prompts.md` 投影且 T030 断言 stage-prompts 调用面，但 T030–T036 的 blockedBy 仍未包含 T008。
- evidence: tasks.md L369/L379 `US5 ... depends on US1 T008`；T033 L319 `(already projected in T008)`；T030 L316 断言 stage-prompts 调用面；T030–T036 blockedBy 链（L316-322）无 T008。
- recommendation: 在 T030（或 T031/T034）blockedBy 加入 T008，使任务图编码已声明的依赖。

### a3-F006 (carried-open)
- id: a3-F006
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/136-sdd-loop-efficiency/tasks.md` L335, L253, L270, L289, L322, L411
- statement: T038 镜像同步 blockedBy 仍遗漏四个变异演练（T011/T017/T025/T036）与 T034/T035，变异窗口可能与镜像同步并发污染 `.specify/` 镜像。
- evidence: T038 L335 blockedBy 仅 `T008,T009,T014,T015,T021,T022,T028,T032,T033,T037`；T011 L253 / T017 L270 / T025 L289 / T036 L322 临时改写并恢复源文件；PKG-F 表 L411 声明依赖 PKG-A…PKG-E。
- recommendation: 将 `T011,T017,T025,T036,T034,T035`（或其完成节点）加入 T038 blockedBy，与 PKG-F 包级依赖一致。

### a3-F007 (carried-open)
- id: a3-F007
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/136-sdd-loop-efficiency/contracts/parallel-admission-and-merge.contract.md` L16, L20, L22, L24; `.specify/specs/136-sdd-loop-efficiency/tasks.md` L282, L285
- statement: 契约未变：PA-03/PA-05/PA-06 仍未定义 `write_isolation` 的字段粒度（plan 级 vs 逐包级）及混合取值时“有效 `write_isolation` 非 worktree”的判定，WG-19 候选谓词不可判定。
- evidence: PA-03 L16 将 `write_isolation` 称为闭集字段；PA-07 L24 在逐包夹具 `_write_pair(overlap=False)` 中补 `write_isolation: "worktree"`；PA-05 L20 / PA-06 L22 使用单数“有效 `write_isolation`”无混合值规则；T021 L285 实现该判定。
- recommendation: 在 PA-05/PA-06 明确字段层级与混合判据，并在 T018/T019 增补混合值夹具。

### a3-F008 (carried-open)
- id: a3-F008
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/136-sdd-loop-efficiency/contracts/parallel-admission-and-merge.contract.md` L26, L30; `.specify/specs/136-sdd-loop-efficiency/tasks.md` L301, L303
- statement: 契约未变：PA-08 仍未定义全部候选合并超界时的分组/配对算法（全有或全无 vs 确定性两两合并与顺序），T026/T028 缺确定判据。
- evidence: PA-08 L26 仅规定合并后须满足 WG-09/`max_turns` 上限且“越界或成环 MUST NOT 合并”；PA-10 L30 与 T026 L301 只断言 3 包→1 包与超界不合并；T028 L303 未含分组算法。
- recommendation: 在 PA-08 明确确定性分组规则，并在 PA-10/T026 增加对应夹具。

### a3-F009 (carried-open)
- id: a3-F009
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/136-sdd-loop-efficiency/tasks.md` L125, L130, L248, L252, L265, L269, L336; `.specify/specs/136-sdd-loop-efficiency/contracts/context-budget.contract.md` L38
- statement: Clause Coverage 仍将 PD-09 与 CB-14 的 owning task 记为 T039，但 T039 的命令不运行证明两条的关键测试，CB-14 的“23 码封闭表不变”仍无任何任务行显式断言。
- evidence: 表 L125 `PD-09 → T039`、L130 `CB-14 → T039`；T039 L336 仅跑 neutrality/non_regression_070/efficiency 与文本扫描；既有 loop-state 钉住由 T016 L269 运行；T012 L265 与 T016 L269 命令仍无 23 码计数断言。
- recommendation: 将 CB-14 owning task 改为 T016 并在 T012/T016 增补 23 码集合断言；将 PD-09 owning task 改为 T010 或将 `test_sdd_loop_driver_stage_prompt_discipline.py` 纳入 T039 验证命令。

### a3-F010 (carried-open)
- id: a3-F010
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/136-sdd-loop-efficiency/contracts/prompt-discipline.contract.md` L22; `.specify/specs/136-sdd-loop-efficiency/tasks.md` L250, L252, L269, L320, L335
- statement: PD-06 要求既有钉住（含 `test_c18_mirror_pair_no_drift`）保持绿，但 T008 改 `stage-prompts.md` 后直到 T038 才同步镜像，T010/T016/T034 仍不跑 c18，红窗口依旧。
- evidence: PD-06 L22 钉住 `test_c18_mirror_pair_no_drift`；T008 L250 改源未同步镜像；T010 L252 仍注 `mirror parity test_c18 is verified after the serial mirror sync in T038`；T038 L335 在全部源编辑之后；T016 L269、T034 L320 命令无 c18。
- recommendation: 在改源任务同趟同步对应镜像并跑 c18，或在 PD-06/DoD-2 显式声明“既有钉住绿”仅在 T038/T040 后判定并记录该已知红窗口。

### a3-F011 (carried-open)
- id: a3-F011
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/136-sdd-loop-efficiency/tasks.md` L251, L268, L319, L390-393
- statement: Dependencies 叙述仍称 T008→T009、T014→T015、T032→T033 依序执行，但任务行只共同依赖前置 T007/T013/T031；L391 的“T014 then T015（T014 points at the file T015 edits）”与顺序自相矛盾。
- evidence: L390 `T008 then T009 run in order after T007`，T009 L251 blockedBy 仅 T007；L391 `T014 then T015 ... (T014 points at the file T015 edits)`，T015 L268 blockedBy 仅 T013 且 `[P]`；L393 `T032 then T033 run in order after T031`，T033 L319 blockedBy 仅 T031。
- recommendation: 补齐 blockedBy 边（T009→T008、T015→T014、T033→T032）或改写 L390-393 与任务行一致。

### a3-F012 (carried-open)
- id: a3-F012
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/136-sdd-loop-efficiency/contracts/context-budget.contract.md` L14
- statement: CB-02 括号内“数值只由该 owner 定义，本文与 owner 文档不复写数字”仍自相矛盾：owner 文档就是数值定义点。
- evidence: CB-02 L14 `数值只由该 owner 定义，本文与 owner 文档不复写数字`。
- recommendation: 改为“数值只由该 owner 定义，本文与其他文件不复写数字”（或守卫按“除 owner 外不得出现阈值字面量”表述）。

## Carried Dispositions

- a3-F001 → fixed — repair-r1 split handoff Task Reference: L26 hands only T001–T043 to the crew, L28 assigns T044–T047 (`verification.md`, protected-surface check, two-carrier flip) to spec side and reserves all `tasks.md` row closures `[ ] → [X]` to spec side (L28; Writeback L59). Residual `.specify/.tmp/` gap raised as a3-R2-F001.
- a3-F002 → deferred — handoff L59 still requires `writeback/<T-NNN>.yaml`; `tasks.md` has zero `writeback` occurrences (47 task rows unchanged).
- a3-F003 → deferred — tasks.md L226 still names undefined `STATE_SPINE_PATH`; handoff L51 forbids `.specify/state/**`, Territory L30-49 has no state-spine path.
- a3-F004 → deferred — handoff L49 allows `.specify/specs/070-subagent-task-teams/contracts/wp-gate.md` while L51 still lists unqualified `contracts/**`.
- a3-F005 → deferred — tasks.md L369/L379 still state US5 depends on T008, but T030–T036 blockedBy (L316-322) still omit T008.
- a3-F006 → deferred — T038 L335 blockedBy still omits T011,T017,T025,T036,T034,T035 while PKG-F L411 claims PKG-A…PKG-E dependency.
- a3-F007 → deferred — parallel-admission-and-merge contract unchanged: PA-03 L16 / PA-05 L20 / PA-06 L22 still lack field-granularity and mixed-value rule.
- a3-F008 → deferred — PA-08 L26 unchanged: no deterministic grouping algorithm for overflow candidates.
- a3-F009 → deferred — Clause Coverage L125/L130 still map PD-09/CB-14 to T039; T039 L336 still runs neither proving guard nor 23-code assertion.
- a3-F010 → deferred — PD-06 L22 still demands `test_c18_mirror_pair_no_drift` green; T010 L252 still defers parity to T038 L335.
- a3-F011 → deferred — Dependencies L390-393 unchanged; T009 L251 / T015 L268 / T033 L319 still omit the narrated ordering edges.
- a3-F012 → deferred — CB-02 L14 wording unchanged (`本文与 owner 文档不复写数字`).

COUNTS: C=0 H=0 M=10 L=2
CARRIED: fixed=1 deferred=11 rejected=0
