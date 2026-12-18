# analyze-a3 findings — 133-loop-state-recovery (round 1)

- line: `133-loop-state-recovery` / run `r20261218T024000Z-133a` / package `analyze-a3`
- read domain (judgment basis only): `contracts/` 4 files, `tasks.md`, `.specify/constitution.md` (+ analysis-caliber owner: `analyze-artifacts` skill refs)
- write surface: this file only (read-only analysis; no existing file modified)
- concurrency reading: `requested=24` / `effective=1` / `effective_reason=single-unit`
- scope note (cross-domain, not used as judgment basis): `requirements.md`, `plan.md`, `features.md`, `features/065-*.md`, `checklists/`, and source/tests files are outside this package's read domain; FR/SC/feature-linkage semantics were checked only through in-domain citations.

## Summary

- findings total 17: CRITICAL 2 / HIGH 3 / MEDIUM 5 / LOW 7
- deterministic structural checks (all pass, recomputable):
  - clauses: 70 = 16 (check-spine C-01..C-16) + 32 (recovery C-17..C-48) + 9 (interruption C-49..C-57) + 13 (compat C-58..C-70); contiguous, unique; every definition line matches `^- \*\*C-\d{2}\*\*:` (md-bold-closed OK)
  - clause tokens in contracts/tasks: all resolve to C-01..C-70 (no out-of-range token)
  - tasks: 52 rows contiguous T001..T052; 52 open `[ ]` rows; `[P]` only T001-T003; `[USn]` only Phase 3-8 (Setup/Foundational/Polish zero)
  - `[green:]` claims: 70 refs / 70 unique clauses (no duplicate, no gap); each `contracts/<file>#C-NN` resolves to that file's clause range
  - `[blockedBy:]`: every referenced task exists and is strictly earlier (0 violations)
  - FR: FR-001..FR-020 all referenced in `tasks.md` (20/20), no out-of-range FR; SC-001..SC-010 all referenced across contracts and `tasks.md` (GATE-4/T051)
  - Tests Mode ON present (`tasks.md:11`); `grep -niE 'gitignore|check-ignore' tasks.md contracts/*.md` -> 0 hits (basis for a3-F001)

## Findings

### a3-F001
- id: a3-F001
- severity: CRITICAL
- category: constitution-conflict
- artifact: `.specify/constitution.md:679-696` (XXVI; hard prohibition :688-691, two checkpoints :692-694) vs `.specify/specs/133-loop-state-recovery/tasks.md:143` (T001), `:157/:172/:192/:193/:216/:241/:263/:308` (notes writes), `:294` (T045), `:126-127` (premise ls lacks `notes`)
- statement: Constitution XXVI makes two ignore-state checkpoints mandatory for every flow ("flows MUST check ignore state before the first write and MUST gate candidate paths before staging or committing", `constitution.md:692-694`) and forbids unignored scratch creation (`:688-691`). `tasks.md` drives a flow that creates a new in-repo directory (`notes/` at T001:143; premise `ls` at :126-127 shows it absent), writes evidence/backup files, and stages/commits paths (T022/C-27 commit path; T049 scope audit), yet neither `tasks.md` nor any contract carries an ignore-state check before the first write, a candidate-path gate before staging/committing, or a pointer to `.specify/shared/guidelines/gitignore-discipline.md`. Missing mandated quality gate under a NON-NEGOTIABLE constitution principle.
- evidence:
  - `constitution.md:692-694` verbatim: "Two checkpoints (两个校验点): flows MUST check ignore state before the first write and MUST gate candidate paths before staging or committing; a violation MUST show the path and the reason..."
  - `tasks.md:143`: "Capture pre-change measurements into `.specify/specs/133-loop-state-recovery/notes/pre-change-measurements.md` (create the `notes/` directory in the same trip)"
  - `grep -niE 'gitignore|check-ignore' .specify/specs/133-loop-state-recovery/tasks.md .specify/specs/133-loop-state-recovery/contracts/*.md` -> 0 lines (recomputable)
  - GATE-1..GATE-5 (`tasks.md:32-36`) contain no ignore-state reading; T045:294 "(backup + restore + sha256 verify each time)" is an unignored-scratch risk locus
- propagation_surface: implement-stage flow T001..T052 (all written/staged paths) + T049 scope-closure audit; Completion Gate GATE-1..GATE-5

### a3-F002
- id: a3-F002
- severity: CRITICAL
- category: constitution-conflict
- artifact: `.specify/constitution.md:326` (VII Workflow Gates: Deferred tasks) vs `.specify/specs/133-loop-state-recovery/tasks.md:19` (DoD-1), `:34` (GATE-3), `:310` (T052)
- statement: Constitution VII requires a deferred task to be "marked `[~]` with `<!-- deferred: reason -->`" (`constitution.md:326`). `tasks.md` defines the only `[~]` disposition carrier as `verification.md`'s `deferred_tasks=` (DoD-1:19) and its gates never require the VII-mandated inline marker: GATE-3:34 checks only `[ ]`/`[>]`, T052:310 accepts `[~]` "with recorded reason". A `[~]` row carrying only a `deferred_tasks=` entry passes every task gate while violating VII's marker obligation.
- evidence:
  - `constitution.md:326` verbatim: "**Deferred tasks are first-class**: work that cannot run this session is marked `[~]` with `<!-- deferred: reason -->`, never left as `[ ]`"
  - `tasks.md:19`: "如有 `[~]`，理由记录在 `.specify/specs/133-loop-state-recovery/verification.md` 的 `deferred_tasks=`" (no `<!-- deferred:` mention)
  - `grep -nE 'deferred|\[~\]' tasks.md` -> only lines 19 and 310; neither names the inline marker
  - `tasks.md:34`: GATE-3 regex `^- \[[ >]\]` is blind to `[~]` rows and their marker
- propagation_surface: completion-gate acceptance of any future `[~]` row (DoD-1 / GATE-3 / T052; `verification.md`)

### a3-F003
- id: a3-F003
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/contracts/interruption-forms.contract.md:10` (C-51) vs `:18` (C-53(c)) and `:19` (C-54)
- statement: Cross-clause contradiction on the shared object "watchbeat freshness". C-51 defines `lifecycle-spine-violation` with "无任何存活证据（`pid_alive is not True` 且 `heartbeat_fresh is not True` 且 `watchbeat_fresh is not True`）" and names "watchbeat 新鲜" among the "存活证据" that exclude the form; C-53(c) says the marker "不参与完成/存活判定", and C-54 says "watchbeat 永不参与 `loop_state`、`DONE`、存活判定、attempt 计数或任何 watcher 判定". The same predicate (`watchbeat_fresh`) is both load-bearing liveness evidence (C-51) and forbidden from liveness determination (C-53(c)/C-54). Neither reading can be settled while its opposite stands.
- evidence:
  - `interruption-forms.contract.md:10`: "任一存活证据存在时（pid 存活、心跳新鲜或 watchbeat 新鲜）不报该形态（排除条件优先）"
  - `interruption-forms.contract.md:18`: "该标记只证驱动者存在，不参与完成/存活判定"
  - `interruption-forms.contract.md:19`: "watchbeat 永不参与 `loop_state`、`DONE`、存活判定、attempt 计数或任何 watcher 判定"
  - also duplicated into tasks: `tasks.md:172` (T006 "any live evidence excludes"), `tasks.md:267` (T034 lifecycle rule (c))
- propagation_surface: `skills/external/sdd-loop-driver/scripts/loop-state.py` snapshot lifecycle detector (T008) + `tests/unit/test_loop_state_spine_recovery.py` (T006) + `references/state-awareness.md` (T035)

### a3-F004
- id: a3-F004
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/contracts/recovery-program.contract.md:14` (C-23), `:22` (C-28), `:57` (C-48)
- statement: `resume` refusal conditions have no `reason` code in the closed vocabulary. C-28 requires `result=refused` exit `1` for candidate paths outside the Stage Artifact Map, absolute/`..` paths, unmerged entries (`git ls-files -u` non-empty), unresolved conflicts, or unresolved repo/spec_dir, but names no `reason`; C-23 classifies "未合并条目/非阶段路径" under `refused`; C-48 is a closed vocabulary that "MUST NOT 使用词表外 `reason`" and supplies only `missing-context` ("`state_dir` 或 `stage` 未解析时拒绝"), which covers none of the path-out-of-stage/unmerged/conflict refusal conditions. Implementer must either emit an out-of-vocabulary reason (violating C-48) or pick an unspecified in-vocabulary one (untestable, T019/T027 cannot pin it).
- evidence:
  - `recovery-program.contract.md:22`: "...候选路径落在 Stage Artifact Map 之外、spec 目录不可解析在 repo 之下、存在未合并条目（`git ls-files -u` 非空）或未解决冲突、或 repo/spec_dir 未解析 → 整次 `result=refused`、exit `1`..." (no `reason=`)
  - `recovery-program.contract.md:14`: "`refused`（前置拒绝：无 run 身份、salvage 证据不可定位、未合并条目/非阶段路径、动作漂移 `action-changed`、窗口未知、缺 stage/state-dir）"
  - `recovery-program.contract.md:57`: "recover 侧结果 `reason` 另含 `no-run-identity` / `window-unknown` / `action-changed` / `salvage-evidence-not-locatable` / `implement-code-uncommitted` / `missing-context` ... MUST NOT 使用词表外 `reason`"
  - task copies reuse the gap: `tasks.md:217` (T019 "out-of-scope, absolute, `..`, unmerged entries, conflicts" with no reason) and `tasks.md:223` (T022)
- propagation_surface: `loop-state.py` recover `resume` refusal path (T022) + `tests/contract/test_loop_state_recovery_contract.py` / `tests/integration/test_loop_state_recovery_matrix.py` (T018/T019/T027)

### a3-F005
- id: a3-F005
- severity: HIGH
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/contracts/recovery-program.contract.md:20` (C-26) vs `:12` (C-21), `:14` (C-23), `:11` (C-20)
- statement: `watch` dry-run with unknown window is classified two ways. C-26 says `--apply` refuses with `result=refused`/`reason=window-unknown`/exit 1, while "dry-run 只报告计划（含解析到的窗口值；未知时 `steps` 说明拒绝原因且不写）" — a plan report, not a refusal. C-21 says an input refusal behaves identically in dry-run and `--apply` (`result=refused`, exit 1, zero write); C-23 puts "窗口未知" in the `refused` class; C-20 pins any `refused` result to exit 1. The dry-run result value and exit code for unknown window are contradictory/undetermined (dry-run plan vs refused).
- evidence:
  - `recovery-program.contract.md:20`: "两者皆缺 → `--apply` 以 `result=refused`、`reason=window-unknown`、exit `1` 拒绝写入；dry-run 只报告计划（含解析到的窗口值；未知时 `steps` 说明拒绝原因且不写）"
  - `recovery-program.contract.md:12`: "输入拒绝（如 C-22 的无 run 身份与 C-30 的证据不可定位）在 dry-run 与 `--apply` 下同样以 `result=refused`、退出码 `1` 结束且零写"
  - `recovery-program.contract.md:14`: "`refused`（前置拒绝：...窗口未知...）"
  - `tasks.md:216` (T018) pins "unknown window `refused(window-unknown)` exit 1" without dry-run/`--apply` distinction; `tasks.md:222` (T021) says "dry-run reports plan only"
- propagation_surface: `loop-state.py` recover `watch` evaluation/dry-run (T021) + `tests/contract/test_loop_state_recovery_contract.py` (T018) + `verification.md` SC-003 readings

### a3-F006
- id: a3-F006
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/contracts/interruption-forms.contract.md:23` (C-55), `:24` (C-56); `.specify/specs/133-loop-state-recovery/contracts/compatibility-and-tests.contract.md:16` (C-63); `.specify/specs/133-loop-state-recovery/tasks.md:263` (T033), `:268` (T035)
- statement: Contradictory doc obligations for the same object (`references/state-awareness.md` violation-code content): C-55 defines the owner reference as holding "check-spine 校验规则与违规码指针", C-63 requires "增加 `check-spine` 规则与违规码指针章节", T033 requires "`check-spine` rules pointer", T035 requires "the `check-spine` rule summary with a pointer to the 23-code violation table" (pointer only); C-56 says "`state-awareness.md` 中的...违规码表... MUST 与 `loop-state.py` 行为逐项一致并由契约测试钉住" (a table whose values are pinned). Table vs pointer cannot both be the settled reading; if only a pointer exists, C-56's per-item pin is untestable; if the table is copied into the shipped reference, C-55/C-63/T035's "pointer only" wording is false.
- evidence:
  - `interruption-forms.contract.md:23`: "唯一 owner reference：...`state-awareness.md` 是引擎行为与规则表（...`check-spine` 校验规则与违规码指针...）"
  - `interruption-forms.contract.md:24`: "文档取值与代码一致：`state-awareness.md` 中的两类形态判据、动作阶梯插入点、违规码表、恢复动作/结果封闭集..."
  - `compatibility-and-tests.contract.md:16`: "增加 `check-spine` 规则与违规码指针章节"
  - `tasks.md:268` (T035): "the `check-spine` rule summary with a pointer to the 23-code violation table"
- propagation_surface: `skills/external/sdd-loop-driver/references/state-awareness.md` (T035) + doc-pin tests in `tests/contract/test_loop_state_recovery_contract.py` (T033/T038)

### a3-F007
- id: a3-F007
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/contracts/interruption-forms.contract.md:18` (C-53(b)) vs `.specify/specs/133-loop-state-recovery/contracts/check-spine.contract.md:17` (C-07) and `:19` (C-09); `tasks.md:267` (T034), `:263` (T033)
- statement: Lifecycle rule (b) tells the driver to write the spine as `stalled` or `reentry-required` "含当前阶段、已试次数、最近判定与证据指针"; that field set matches C-07's `reentry-required` required fields exactly but omits `spine_stall_reason`, which C-07 requires for `stalled` ("`stalled` 需 `spine_stall_reason` 与至少一个 `spine_evidence`"). A `stalled` spine written per C-53(b) would be invalid under check-spine (`missing-required-field`). The same "最近判定" instruction also collides with C-09 for `stalled` when the last recorded verdict is `DONE` ("`retrying`/`stalled` 若带判定 MUST NOT 为 `DONE`"). The same incomplete list is carried into T034.
- evidence:
  - `interruption-forms.contract.md:18`: "(b) 驱动者确须结束会话前 MUST 把状态脊写为 `stalled` 或 `reentry-required`（含当前阶段、已试次数、最近判定与证据指针）"
  - `check-spine.contract.md:17`: "`stalled` 需 `spine_stall_reason` 与至少一个 `spine_evidence`"
  - `check-spine.contract.md:19`: "`retrying`/`stalled` 若带判定 MUST NOT 为 `DONE`"
  - `tasks.md:267`: "write the state spine `stalled` or `reentry-required` (stage, attempts, last verdict, evidence pointers)"
- propagation_surface: `skills/external/sdd-loop-driver/SKILL.md` Hard Requirements (T034) + `tests/contract/test_loop_state_recovery_contract.py` doc pin (T033) + driver behavior

### a3-F008
- id: a3-F008
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/133-loop-state-recovery/contracts/interruption-forms.contract.md:14` (C-52) vs `.specify/specs/133-loop-state-recovery/contracts/recovery-program.contract.md:56` (C-47)
- statement: Clause reference collision in C-52. In the same clause, "（见 recover 契约 C-47）" resolves to this feature set's C-47 (`stale-unisolated` row), while "`attempts` 上限规则（既有 C-47 语义）" names a different rule from the 065a contract. Within this contract set the token `C-47` is a valid, different clause; the 065a owner path is named only in the file's Owner note, not at the citation, so "既有 C-47 语义" cannot be resolved unambiguously in-domain.
- evidence:
  - `interruption-forms.contract.md:14`: "`stale-unisolated` 行...（见 recover 契约 C-47）；...`attempts` 上限规则（既有 C-47 语义）仍在候选动作之后统一应用"
  - `recovery-program.contract.md:56`: "- **C-47**: stale-unisolated 动作行..." (in-set C-47 is NOT the attempts-cap rule)
- propagation_surface: `loop-state.py` snapshot action ladder (attempts cap placement; T008/T031) + `tests/unit/test_loop_state_spine_recovery.py` (T006) + `references/state-awareness.md` (T035)

### a3-F009
- id: a3-F009
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/133-loop-state-recovery/contracts/check-spine.contract.md:14` (C-04), `:27` (C-11); `.specify/specs/133-loop-state-recovery/tasks.md:192` (T010), `:198` (T013)
- statement: A bare `state` key is simultaneously a `bare-state-key` (C-04: "裸键 `state` → `bare-state-key`") and a non-`spine_` prefixed key ("非 `spine_` 前缀键 → `non-spine-key`"); C-04 gives no precedence/exclusivity ("else") rule, so one key yields either one violation (`bare-state-key`) or two (`bare-state-key` + `non-spine-key`). The same lack of precedence affects combination cases (duplicate + empty value + non-`spine_`). Because C-11 requires deterministic per-rule order and T010 expects "one fixture per violation class with distinguishable `code` / `field` / `detail`", expected violation lists differ by reading.
- evidence:
  - `check-spine.contract.md:14`: "裸键 `state` → `bare-state-key`（`field=state`）；非 `spine_` 前缀键 → `non-spine-key`（`field=<key>`）；空值 → `empty-value`（`field=<key>`）" (no mutual-exclusion statement)
  - `tasks.md:198` (T013) copies both rules verbatim with no precedence ("bare `state` → `bare-state-key`; non-`spine_` → `non-spine-key`")
  - `tasks.md:192` (T010): "one fixture per violation class with distinguishable `code` / `field` / `detail`"
- propagation_surface: `loop-state.py` strict parser violations (T013) + `tests/unit/test_loop_state_spine_recovery.py` / `tests/contract/test_loop_state_check_spine_contract.py` (T010/T011)

### a3-F010
- id: a3-F010
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/133-loop-state-recovery/tasks.md:294` (T045); `.specify/constitution.md:311` (VI), `:688-696` (XXVI)
- statement: T045's mutation-drill instruction "(backup + restore + sha256 verify each time)" does not specify the backup carrier. Under the constitution, a file-preserving copy is prohibited ("Version control is the backup: under version control, a `.bak` / `.backup` / `.orig` copy MUST NOT be created to preserve a file", `constitution.md:311`) and any unignored scratch must be ignored before creation and cleaned at work-item end (`:688-691`, `:695-696`). As written, the task admits a constitution-violating realization (in-repo copy) with no stated git-based restore mechanism or cleanup step.
- evidence:
  - `tasks.md:294`: "one at a time remove ... from `skills/external/sdd-loop-driver/scripts/loop-state.py` (backup + restore + sha256 verify each time)"
  - `constitution.md:311`: "**Version control is the backup**: under version control, a `.bak` / `.backup` / `.orig` copy MUST NOT be created to preserve a file"
  - no `git restore`/`git checkout`/tmp-path mechanism named anywhere in T045
- propagation_surface: `tasks.md` T045 execution + `verification.md` § Mutation drills + `test-evidence/mutation-drills.txt`

### a3-F011
- id: a3-F011
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/133-loop-state-recovery/contracts/check-spine.contract.md:16` (C-06)
- statement: C-06 says "`spine_attempt` 若非在 MUST 为非负整数". The sibling fields in the same clause and C-05 use the pattern "若在 MUST ..." ("if present, MUST ..."); "若非在" is a malformed contraction whose literal reading ("if absent") inverts the obligation. Contextually the intended reading is "若在" (if present); the literal text is defective.
- evidence:
  - `check-spine.contract.md:16`: "`spine_attempt` 若非在 MUST 为非负整数（非整数 → `invalid-integer`，负数 → `negative-attempt`）；`spine_stage_started_at` 与 `spine_stage_deadline_epoch` 若在 MUST 为正整数 epoch..."
  - same line has "若在 MUST" 3 more times; `check-spine.contract.md:15` uses "若在 MUST"
- propagation_surface: `loop-state.py` strict parser (T013) type check for optional `spine_attempt` + tests (T010)

### a3-F012
- id: a3-F012
- severity: LOW
- category: duplication
- artifact: `.specify/specs/133-loop-state-recovery/contracts/check-spine.contract.md:8` (C-01) vs `:30` (C-14)
- statement: C-14 restates C-01's read-only constraints (no mtime change, no git write/state change, no lock/target writes) and repeats the unreadable-spine exit-2 rejection already stated in C-01 and C-13; only "不触发 watcher 调用" is new. Two clauses of the same contract imposing the same obligations must stay in sync; the lower-quality duplicate (C-14) should reference C-01 rather than restate it.
- evidence:
  - `check-spine.contract.md:8` (C-01): "`check-spine` 全程只读：MUST NOT 写状态脊、修复/迁移文件、改 mtime、调用 git 写操作、发信号、加锁或写四件套；唯一写路径是显式 `--out`"; same line: "`--line-id` 缺失或状态脊路径缺失/不可读时 MUST 以退出码 `2` 拒绝并点名输入"
  - `check-spine.contract.md:30` (C-14): "`check-spine` 不改变任何文件 mtime、不修改 git 状态、不触发 watcher 调用、不写锁/隔离目录/上送件；对不可读缺失状态脊（无 `--spine` 且 Registry 无 `spine_path`）按 C-01 以 exit `2` 拒绝并点名输入"
- propagation_surface: `loop-state.py` check-spine read-only boundary (T012/T015) + tests (T011)

### a3-F013
- id: a3-F013
- severity: LOW
- category: duplication
- artifact: `.specify/specs/133-loop-state-recovery/tasks.md:247` (T030 row)
- statement: T030 carries the FR claim marker "— 承载 FR-014" twice (once before the `[green:]` list at char offset 1489, once again at the end of the row at offset 1766). A duplicated traceability marker is redundant and drifts the row's claim reading.
- evidence:
  - `tasks.md:247`: `match at 1489 承载 FR-014 [g` and `match at 1766 承载 FR-014` (two occurrences in one row; all other 51 rows carry one `承载 FR-NNN`)
- propagation_surface: `tasks.md` traceability/coverage accounting (row-level FR claim)

### a3-F014
- id: a3-F014
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/133-loop-state-recovery/tasks.md:25` (DoD-7) vs `:36` (GATE-5) and red-first rows `:157,172,192,193,216,217,241,263`
- statement: DoD-7 requires "五项红跑记录块" (five-item red-run record blocks). GATE-5 defines five KEYS per `## Red-run record — ` block and requires at least one block (no block count); the task list defines 8 red-first record instructions (T004, T006, T010, T011, T018, T019, T027, T033). "五项" can be read as five keys per block or five blocks; the reader cannot tell whether 5 or 8 blocks are required, and no gate enforces a count.
- evidence:
  - `tasks.md:25`: "...并含三键 smoke 记录、五项红跑记录块与 mutation drill 记录"
  - `tasks.md:36` GATE-5 (A): "each `## Red-run record — ` block carries each of the five keys exactly once ... at least one block"
  - red-first record rows: `:157` T004, `:172` T006, `:192` T010, `:193` T011, `:216` T018, `:217` T019, `:241` T027, `:263` T033 (8 rows)
- propagation_surface: `verification.md` red-run record blocks + GATE-5 verdict (T051/T052)

### a3-F015
- id: a3-F015
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/133-loop-state-recovery/tasks.md:202,227,271,286,291,292,293,296,297` (T017, T026, T038, T040, T042, T043, T044, T047, T048)
- statement: Nine task rows use the malformed runner phrase "run the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over see `tests/...`, see `tests/...`" — the token sequence "over see" is a wording defect (9 occurrences) that leaves the exact invocation shape ("see X, see Y") grammatically ambiguous (paths are obviously intended as runner arguments, but the contract text does not state it cleanly).
- evidence:
  - `grep -c 'over see' tasks.md`-equivalent: `grep -o 'over see' tasks.md | wc -l` -> 9; lines 202, 227, 271, 286, 291, 292, 293, 296, 297
  - e.g. `tasks.md:202` (T017): "run the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over see `tests/contract/test_loop_state_check_spine_contract.py`, see `tests/unit/test_loop_state_spine_recovery.py`"
- propagation_surface: verification task execution commands (T017/T026/T038/T040/T042/T043/T044/T047/T048) recorded into `test-evidence/`

### a3-F016
- id: a3-F016
- severity: LOW
- category: duplication
- artifact: `.specify/specs/133-loop-state-recovery/contracts/recovery-program.contract.md:57` (C-48); `.specify/constitution.md:390-391` (XIV)
- statement: C-48 restates the 15-term "快照既有" reason enumeration inline (`not-dispatched` ... `attempts-exhausted`) without naming the owner path/anchor for that existing vocabulary or declaring this contract its owner. Under XIV (reference, not copy), the inline copy is a second authority for the snapshot reason literals that can drift from the snapshot owner.
- evidence:
  - `recovery-program.contract.md:57`: "动作 `reason` 词表（封闭，供 recover 信封与线索消费）：快照既有 `not-dispatched` / `remote-unreachable` / ... / `attempts-exhausted`，本特性新增 `stale-unisolated` / `lifecycle-spine-violation`..."
  - `constitution.md:391`: "**Reference, not copy**: a consuming location cites the owner's path (plus a section anchor where the fact is one section of a larger owner) and MUST NOT restate the owner's table, threshold literal, or enumeration."
- propagation_surface: `loop-state.py` recover reason constants (T031) + `references/state-awareness.md` (T035) + tests pinning the vocabulary

### a3-F017
- id: a3-F017
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/133-loop-state-recovery/tasks.md:11,309` vs `:35,36`
- statement: The same condition-set owner is cited by two different paths within `tasks.md`: `.specify/shared/workflow/acceptance-hardening.md` (line 11 Tests Mode; line 309 T051) and `shared/workflow/acceptance-hardening.md` (GATE-4 line 35 § Gates; GATE-5 line 36 § Verification Vocabulary). The two paths name different copies (runtime mirror vs framework source), leaving which copy is authoritative for the gate condition sets unstated.
- evidence:
  - `tasks.md:11`: "`.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary"
  - `tasks.md:35`: "condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates"
  - `tasks.md:36`: "condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary"
  - `tasks.md:309` (T051): "per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary"
- propagation_surface: GATE-4/GATE-5 condition-set source reading (T052) + T051 recording

<!-- END OF FINDINGS -->
