# analyze-r2-a3 findings — 133-loop-state-recovery (round 2, full rerun)

- line: `133-loop-state-recovery` / run `r20261218T024000Z-133a` / package `analyze-r2-a3`
- round: 2 — full rerun after repair-r1 `1bfd5b04a` (round-1 confirmed C/H closure verification + full severity set re-adjudication)
- read domain (judgment basis only): `.specify/specs/133-loop-state-recovery/contracts/` (4 files; 70 clauses C-01…C-70), `.specify/specs/133-loop-state-recovery/tasks.md`, `.specify/constitution.md` (+ analysis-caliber owner: `analyze-artifacts` skill refs); R1 findings `test-evidence/analyze/a3-findings.md` used only as the closure-comparison object
- write surface: this file only (read-only analysis; no existing file modified)
- concurrency reading: `requested=24` / `effective=1` / `effective_reason=single-unit`
- scope note (cross-domain, not used as judgment basis): `requirements.md`, `plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `features.md`, `checklists/` and source/test files are outside this package's read domain; FR/SC/feature-linkage semantics were checked only through in-domain citations.

## Summary

- findings total 13: **CRITICAL 0 / HIGH 0 / MEDIUM 5 / LOW 8**
- R1 confirmed C/H `a3-F001…a3-F005`: all 5 **已闭合** by repair-r1 (closure table at file end); R1 MEDIUM `a3-F010` also closed; 11 R1 MEDIUM/LOW carried over unchanged; **2 new since last run** (1 MEDIUM — T031 stale reason vocabulary copy introduced by repair-r1 partial propagation; 1 LOW — C-70 ↔ tasks.md gitignore-procedure duplication introduced by repair-r1)
- deterministic structural checks (all pass, recomputable):
  - clauses: 70 = 16 (check-spine C-01..C-16) + 32 (recovery C-17..C-48) + 9 (interruption C-49..C-57) + 13 (compat C-58..C-70); contiguous, unique; every definition line matches `^- \*\*C-\d{2}\*\*:` and has balanced `**` (md-bold-closed OK)
  - clause tokens in contracts/tasks: all resolve within C-01..C-70 (no out-of-range token; `C-00` hits in raw `C-(\d{2})` scan are substring false positives of `SC-0NN`)
  - tasks: 52 rows T001..T052 contiguous, 52 open `[ ]`; `[P]` only T001–T003; `[USn]` only Phase 3–8 (44 rows; Setup/Foundational/Polish zero)
  - `[green:]` claims: 70 refs / 70 unique clauses (no duplicate, no gap); every `contracts/<file>#C-NN` resolves to that file's clause range
  - `[blockedBy:]`: every referenced task exists and is strictly earlier (0 violations); rows without blockedBy = T001–T004
  - FR: FR-001..FR-020 all claimed via `承载 FR-` on task rows (20/20; all 52 rows carry ≥1 claim); all 20 FR appear in contracts
  - SC: SC-001..SC-010 all referenced in contracts; tasks.md carries literal SC-001..SC-008/SC-010, SC-009 covered via range "SC-008…SC-010" (T051:312)
  - Tests Mode ON present (`tasks.md:11`)
- zero-C/H floor sample (re-read): single-task-row FR coverage = 0 (min claim multiplicity 2: FR-020 → T040/T049; FR-001/FR-005/FR-009/FR-010/FR-011 = 3 rows); sampled FR-020 rows (T040:289 zero-regression/zero-new-dependency ↔ claim; T049:301 scope closure ↔ claim), FR-011 rows (T025:229 stop handoff ↔ claim; T019:220, T026:230 ↔ claim) — claims match row content; outcome: no additional coverage finding.

## Rerun delta

- **Resolved since last run**: `a3-F001`, `a3-F002`, `a3-F003`, `a3-F004`, `a3-F005` (R1 confirmed C/H — evidence in closure table below); `a3-F010` (MEDIUM — T045:297 now names `git stash`/`git restore -- skills/external/sdd-loop-driver/scripts/loop-state.py` or an ignored sanctioned-root copy behind `gitignore-gate.py check-ignore`, and forbids `.bak`/`.backup`/`.orig` copies).
- **New since last run**: `r2-a3-F005` (= T031 stale recover-reason enumeration; remediation propagation gap), `r2-a3-F013` (= C-70 ↔ tasks.md:84 near-duplicate gitignore two-checkpoint procedure introduced by remediation).
- **Carried over** (same issue, current id): `a3-F006→r2-a3-F001`, `a3-F007→r2-a3-F002`, `a3-F008→r2-a3-F003`, `a3-F009→r2-a3-F004`, `a3-F011→r2-a3-F006`, `a3-F012→r2-a3-F007`, `a3-F013→r2-a3-F008`, `a3-F014→r2-a3-F009`, `a3-F015→r2-a3-F010`, `a3-F016→r2-a3-F011`, `a3-F017→r2-a3-F012`.

## Findings

### r2-a3-F001
- id: r2-a3-F001
- severity: MEDIUM
- category: inconsistency
- artifact: `contracts/interruption-forms.contract.md:23-24` (C-55/C-56); `contracts/compatibility-and-tests.contract.md:16` (C-63); `tasks.md:266` (T033), `:271` (T035)
- statement: Contradictory doc obligations for the same object (`references/state-awareness.md` violation-code content): C-55 defines the owner reference as holding "check-spine 校验规则与违规码指针" and C-63/T033/T035 require a pointer-only section, while C-56 requires "违规码表" in `state-awareness.md` to match `loop-state.py` item-by-item and be pinned by contract tests. Table vs pointer cannot both be the settled reading (carried over from a3-F006).
- evidence:
  - `interruption-forms.contract.md:23`: "`state-awareness.md` 是引擎行为与规则表（…`check-spine` 校验规则与违规码指针…）的唯一人类可读 owner"
  - `interruption-forms.contract.md:24`: "`state-awareness.md` 中的两类形态判据、动作阶梯插入点、违规码表、… MUST 与 `loop-state.py` 行为逐项一致并由契约测试钉住"
  - `compatibility-and-tests.contract.md:16`: "增加 `check-spine` 规则与违规码指针章节"
  - `tasks.md:271` (T035): "the `check-spine` rule summary with a pointer to the 23-code violation table"
- propagation_surface: `skills/external/sdd-loop-driver/references/state-awareness.md` (T035) + doc-pin tests in `tests/contract/test_loop_state_recovery_contract.py` (T033/T038)

### r2-a3-F002
- id: r2-a3-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `contracts/interruption-forms.contract.md:18` (C-53(b)) vs `contracts/check-spine.contract.md:17` (C-07), `:19` (C-09); `tasks.md:270` (T034)
- statement: Lifecycle rule (b) tells the driver to write the spine as `stalled` or `reentry-required` "含当前阶段、已试次数、最近判定与证据指针"; that field set omits `spine_stall_reason`, which C-07 requires for `stalled` ("`stalled` 需 `spine_stall_reason` 与至少一个 `spine_evidence`"), so a `stalled` spine written per C-53(b) is invalid under check-spine (`missing-required-field`). "最近判定" also collides with C-09 when the last recorded verdict is `DONE` ("`retrying`/`stalled` 若带判定 MUST NOT 为 `DONE`"). Same incomplete list carried into T034 (carried over from a3-F007).
- evidence:
  - `interruption-forms.contract.md:18`: "(b) 驱动者确须结束会话前 MUST 把状态脊写为 `stalled` 或 `reentry-required`（含当前阶段、已试次数、最近判定与证据指针）并显式上报"
  - `check-spine.contract.md:17`: "`stalled` 需 `spine_stall_reason` 与至少一个 `spine_evidence`"
  - `check-spine.contract.md:19`: "`retrying`/`stalled` 若带判定 MUST NOT 为 `DONE`"
  - `tasks.md:270` (T034): "(b) … write the state spine `stalled` or `reentry-required` (stage, attempts, last verdict, evidence pointers)"
- propagation_surface: `skills/external/sdd-loop-driver/SKILL.md` Hard Requirements (T034) + doc pin in `tests/contract/test_loop_state_recovery_contract.py` (T033) + driver behavior

### r2-a3-F003
- id: r2-a3-F003
- severity: MEDIUM
- category: ambiguity
- artifact: `contracts/interruption-forms.contract.md:14` (C-52) vs `contracts/recovery-program.contract.md:56` (C-47)
- statement: Clause reference collision in C-52. In the same clause "（见 recover 契约 C-47）" resolves to this feature set's C-47 (`stale-unisolated` row), while "`attempts` 上限规则（既有 C-47 语义）" names a different rule from the 065a contract. In-domain the token `C-47` is a valid, different clause; the 065a owner path is named only in the file's Owner note (line 4), not at the citation (carried over from a3-F008).
- evidence:
  - `interruption-forms.contract.md:14`: "`stale-unisolated` 行…（见 recover 契约 C-47）；…`attempts` 上限规则（既有 C-47 语义）仍在候选动作之后统一应用"
  - `recovery-program.contract.md:56`: "- **C-47**: stale-unisolated 动作行…" (in-set C-47 is NOT the attempts-cap rule)
- propagation_surface: `loop-state.py` snapshot action ladder (attempts-cap placement; T008/T031) + `tests/unit/test_loop_state_spine_recovery.py` (T006) + `references/state-awareness.md` (T035)

### r2-a3-F004
- id: r2-a3-F004
- severity: MEDIUM
- category: ambiguity
- artifact: `contracts/check-spine.contract.md:14` (C-04), `:27` (C-11); `tasks.md:195` (T010), `:201` (T013)
- statement: A bare `state` key is simultaneously a `bare-state-key` (C-04: "裸键 `state` → `bare-state-key`") and a non-`spine_` prefixed key ("非 `spine_` 前缀键 → `non-spine-key`"); C-04 gives no precedence/exclusivity rule, so one key yields either one violation or two. The same lack of precedence affects combination cases (duplicate + empty value + non-`spine_`). Because C-11 requires deterministic per-rule ordering and T010 expects one distinguishable fixture per violation class, expected violation lists differ by reading (carried over from a3-F009).
- evidence:
  - `check-spine.contract.md:14`: "裸键 `state` → `bare-state-key`（`field=state`）；非 `spine_` 前缀键 → `non-spine-key`（`field=<key>`）；空值 → `empty-value`（`field=<key>`）" (no mutual-exclusion statement)
  - `tasks.md:201` (T013) copies both rules verbatim with no precedence; `tasks.md:195` (T010): "one fixture per violation class with distinguishable `code` / `field` / `detail`"
- propagation_surface: `loop-state.py` strict parser violations (T013) + `tests/unit/test_loop_state_spine_recovery.py` / `tests/contract/test_loop_state_check_spine_contract.py` (T010/T011)

### r2-a3-F005
- id: r2-a3-F005
- severity: MEDIUM
- category: inconsistency
- artifact: `tasks.md:251` (T031) vs `contracts/recovery-program.contract.md:57` (C-48), `:14` (C-23), `:22` (C-28)
- statement: NEW (introduced by repair-r1 partial propagation). T031 — the task implementing the closed reason vocabulary and carrying `[green: contracts/recovery-program.contract.md#C-48]` — enumerates the recover result reasons as `no-run-identity / window-unknown / action-changed / salvage-evidence-not-locatable / implement-code-uncommitted / missing-context`, omitting `attempt-unknown`, `path-out-of-stage`, `unmerged-entries` that repair-r1 added to C-48/C-23/C-28. Implementing T031's enumerated closed set literally would reject or omit the three reasons the contract mandates for `resume` refusals and the attempt-unknown downgrade (asserted in T019:220, T022:226, T027:244).
- evidence:
  - `tasks.md:251` (T031): "recover result reasons `no-run-identity` / `window-unknown` / `action-changed` / `salvage-evidence-not-locatable` / `implement-code-uncommitted` / `missing-context`" — token check: `attempt-unknown`=absent, `path-out-of-stage`=absent, `unmerged-entries`=absent
  - `recovery-program.contract.md:57` (C-48): "recover 侧结果 `reason` 另含 `no-run-identity` / `window-unknown` / `action-changed` / `salvage-evidence-not-locatable` / `implement-code-uncommitted` / `attempt-unknown` … / `path-out-of-stage` … / `unmerged-entries` … / `missing-context` …"
  - `recovery-program.contract.md:22` (C-28): "`reason=path-out-of-stage` … `reason=unmerged-entries` … `reason=missing-context` … 降级为 `retry`、`reason=attempt-unknown`"
- propagation_surface: `loop-state.py` recover reason constants/closed vocabulary (T031) + tests (T018/T019/T027)

### r2-a3-F006
- id: r2-a3-F006
- severity: LOW
- category: ambiguity
- artifact: `contracts/check-spine.contract.md:16` (C-06)
- statement: C-06 says "`spine_attempt` 若非在 MUST 为非负整数". Sibling fields in the same clause and C-05 use "若在 MUST" ("if present, MUST"); "若非在" is a malformed contraction whose literal reading ("if absent") inverts the obligation; contextually "若在" is intended (carried over from a3-F011).
- evidence:
  - `check-spine.contract.md:16`: "`spine_attempt` 若非在 MUST 为非负整数（非整数 → `invalid-integer`，负数 → `negative-attempt`）；`spine_stage_started_at` 与 `spine_stage_deadline_epoch` 若在 MUST 为正整数 epoch…"
  - same line has "若在 MUST" 3 more times; `check-spine.contract.md:15` uses "若在 MUST"
- propagation_surface: `loop-state.py` strict parser (T013) type check for optional `spine_attempt` + tests (T010)

### r2-a3-F007
- id: r2-a3-F007
- severity: LOW
- category: duplication
- artifact: `contracts/check-spine.contract.md:8` (C-01) vs `:30` (C-14)
- statement: C-14 restates C-01's read-only constraints (no mtime change, no git state change, no lock/target writes) and repeats the unreadable-spine exit-2 rejection already stated in C-01 and C-13; only "不触发 watcher 调用" is new. Two clauses of the same contract imposing the same obligations must stay in sync; the lower-quality duplicate (C-14) should reference C-01 rather than restate it (carried over from a3-F012).
- evidence:
  - `check-spine.contract.md:8` (C-01): "`check-spine` 全程只读：MUST NOT 写状态脊、修复/迁移文件、改 mtime、调用 git 写操作、发信号、加锁或写四件套；唯一写路径是显式 `--out`" / "状态脊路径缺失/不可读时 MUST 以退出码 `2` 拒绝并点名输入"
  - `check-spine.contract.md:30` (C-14): "`check-spine` 不改变任何文件 mtime、不修改 git 状态、不触发 watcher 调用、不写锁/隔离目录/上送件；对不可读缺失状态脊…按 C-01 以 exit `2` 拒绝并点名输入"
- propagation_surface: `loop-state.py` check-spine read-only boundary (T012/T015) + tests (T011)

### r2-a3-F008
- id: r2-a3-F008
- severity: LOW
- category: duplication
- artifact: `tasks.md:250` (T030 row)
- statement: T030 carries the FR claim marker "— 承载 FR-014" twice in one row (two occurrences; all other 51 rows carry exactly one `承载 FR-NNN`). A duplicated traceability marker is redundant and drifts the row's claim reading (carried over from a3-F013).
- evidence:
  - `tasks.md:250`: `T030` row contains `承载 FR-014` at the pre-`[green:]` position and again at the row end (count = 2; per-row duplicate scan flags only line 250)
- propagation_surface: `tasks.md` traceability/coverage accounting (row-level FR claim)

### r2-a3-F009
- id: r2-a3-F009
- severity: LOW
- category: ambiguity
- artifact: `tasks.md:25` (DoD-7) vs `:36` (GATE-5) and red-first rows `:160, :175, :195, :196, :219, :220, :244, :266`
- statement: DoD-7 requires "五项红跑记录块" (five-item red-run record blocks). GATE-5 defines five KEYS per `## Red-run record — ` block and requires at least one block (no block count); the task list carries 8 red-first record rows (T004, T006, T010, T011, T018, T019, T027, T033). "五项" can be read as five keys per block or five blocks; no gate enforces a count (carried over from a3-F014).
- evidence:
  - `tasks.md:25`: "…并含三键 smoke 记录、五项红跑记录块与 mutation drill 记录"
  - `tasks.md:36` GATE-5 (A): "each `## Red-run record — ` block carries each of the five keys exactly once … at least one block"
  - red-first rows: `:160` T004, `:175` T006, `:195` T010, `:196` T011, `:219` T018, `:220` T019, `:244` T027, `:266` T033 (8 rows)
- propagation_surface: `verification.md` red-run record blocks + GATE-5 verdict (T051/T052)

### r2-a3-F010
- id: r2-a3-F010
- severity: LOW
- category: ambiguity
- artifact: `tasks.md:205, 230, 274, 289, 294, 295, 296, 299, 300` (T017, T026, T038, T040, T042, T043, T044, T047, T048)
- statement: Nine task rows use the malformed runner phrase "run the unique entry `…run-tests.sh` over see `tests/…`, see `tests/…`" — the token sequence "over see" (9 occurrences) is a wording defect that leaves the exact invocation shape grammatically ambiguous (carried over from a3-F015).
- evidence:
  - `grep -o 'over see' tasks.md | wc -l` → 9; lines 205, 230, 274, 289, 294, 295, 296, 299, 300
  - e.g. `tasks.md:205` (T017): "run the unique entry `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over see `tests/contract/test_loop_state_check_spine_contract.py`, see `tests/unit/test_loop_state_spine_recovery.py`"
- propagation_surface: verification task execution commands (T017/T026/T038/T040/T042/T043/T044/T047/T048) recorded into `test-evidence/`

### r2-a3-F011
- id: r2-a3-F011
- severity: LOW
- category: duplication
- artifact: `contracts/recovery-program.contract.md:57` (C-48); `.specify/constitution.md:390-391` (XIV)
- statement: C-48 restates the 15-term "快照既有" reason enumeration inline (`not-dispatched` … `attempts-exhausted`) without naming the owner path/anchor for that existing vocabulary or declaring this contract its owner. Under XIV (reference, not copy), the inline copy is a second authority for snapshot reason literals that can drift from the snapshot owner (carried over from a3-F016).
- evidence:
  - `recovery-program.contract.md:57`: "快照既有 `not-dispatched` / `remote-unreachable` / … / `attempts-exhausted`，本特性新增 `stale-unisolated` / `lifecycle-spine-violation`…"
  - `.specify/constitution.md:390`: "**Reference, not copy**: a consuming location cites the owner's path … and MUST NOT restate the owner's table, threshold literal, or enumeration."
- propagation_surface: `loop-state.py` recover reason constants (T031) + `references/state-awareness.md` (T035) + tests pinning the vocabulary

### r2-a3-F012
- id: r2-a3-F012
- severity: LOW
- category: inconsistency
- artifact: `tasks.md:11, 312` vs `:35, 36`
- statement: The same condition-set owner is cited by two different paths within `tasks.md`: `.specify/shared/workflow/acceptance-hardening.md` (line 11 Tests Mode; line 312 T051) and `shared/workflow/acceptance-hardening.md` (GATE-4 line 35 § Gates; GATE-5 line 36 § Verification Vocabulary). The two paths name different copies (runtime mirror vs framework source), leaving which copy is authoritative for the gate condition sets unstated (carried over from a3-F017).
- evidence:
  - `tasks.md:11`: "`.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary"
  - `tasks.md:35`: "condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates"
  - `tasks.md:36`: "condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary"
  - `tasks.md:312` (T051): "per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary"
- propagation_surface: GATE-4/GATE-5 condition-set source reading (T052) + T051 recording

### r2-a3-F013
- id: r2-a3-F013
- severity: LOW
- category: duplication
- artifact: `contracts/compatibility-and-tests.contract.md:34` (C-70) vs `tasks.md:84`
- statement: NEW (introduced by repair-r1). C-70 and the tasks.md global paragraph are near-verbatim restatements of the Gitignore Discipline two-checkpoint procedure (same commands, same conditions, same `.specify/shared/workflow/artifact-commit-step.md` pointer) while both also cite `.specify/shared/guidelines/gitignore-discipline.md` as owner — a second normative copy that can drift; wording already diverges (`ignored` 才可写 in `tasks.md:84` vs `not-ignored` 时先落 ignore 规则或改用受制裁根 in `C-70:34`).
- evidence:
  - `compatibility-and-tests.contract.md:34`: "首次写入仓库内 scratch/运行期路径前以 `python3 .specify/scripts/python/gitignore-gate.py check-ignore <path>` 查询忽略状态（`not-ignored` 时先落 ignore 规则或改用受制裁根 `.specify/.tmp/` 再写；…）；staging/commit 前以 `python3 .specify/scripts/python/gitignore-gate.py classify`…"
  - `tasks.md:84`: "① 首次写入仓库内 scratch/运行期路径前运行 `python3 .specify/scripts/python/gitignore-gate.py check-ignore <path>`，`ignored` 才可写；`not-ignored` 时先落 ignore 规则或改用受制裁根 `.specify/.tmp/`…；② 每次 staging/commit 前运行 `python3 .specify/scripts/python/gitignore-gate.py classify --intended <explicit paths> -- <candidate paths>`…"
- propagation_surface: `tasks.md` / C-70 maintenance; implement-stage flow reading (T001–T052)

## R1 confirmed C/H closure table (a3-F001…a3-F005)

| R1 finding | status | current-artifact evidence |
|---|---|---|
| a3-F001 (CRITICAL — constitution XXVI gitignore gate missing) | 已闭合 | `contracts/compatibility-and-tests.contract.md:34` (C-70 now carries owner pointer + both checkpoints); `tasks.md:84` global two-checkpoint paragraph; `tasks.md:37` GATE-6 (recorded readings gate); `tasks.md:146` T001 check-ignore before first write; per-row check-ignore in T004:160, T006:175, T010:195, T011:196, T018:219, T019:220, T027:244, T033:266, T050:311; `tasks.md:226` T022 classify gate before staging/commit; `tasks.md:297` T045 backup-path gate; `tasks.md:301` T049 scope-closure readings; `tasks.md:313` T052 runs GATE-1…GATE-6 |
| a3-F002 (CRITICAL — constitution VII deferred marker not enforced) | 已闭合 | `tasks.md:19` DoD-1: `[~]` MUST carry inline `<!-- deferred: reason -->` + recomputable grep equality; `tasks.md:34` GATE-3: `[~]` count equals inline-marker count; `tasks.md:313` T052: a `[~]` row without the inline marker fails GATE-3 |
| a3-F003 (HIGH — watchbeat liveness contradiction C-51 vs C-53(c)/C-54) | 已闭合 | `contracts/interruption-forms.contract.md:10` C-51 now separates liveness evidence (`pid_alive is not True` 且 `heartbeat_fresh is not True`) from the watchbeat presence condition (`watchbeat_fresh is not True`，仅作 065 SN-34 的驱动者存在条件、不列入存活证据); exclusion reads "任一存活证据存在时（pid 存活、心跳新鲜）"; adds "watchbeat 只证驱动者存在，不属存活证据、不参与存活判定（C-53(c)、C-54）"; aligned in `tasks.md:175` T006 and `tasks.md:177` T008 |
| a3-F004 (HIGH — resume refusal conditions had no closed-vocabulary reason) | 已闭合 | `contracts/recovery-program.contract.md:14` C-23 refused class names `path-out-of-stage` / `unmerged-entries` / `missing-context`; `:22` C-28 assigns each refusal class its reason + `attempt-unknown` downgrade; `:57` C-48 adds the three codes to the closed vocabulary; `:21` C-27 and `:40` C-37 aligned on `attempt-unknown`; `tasks.md:220` T019, `:226` T022, `:244` T027 assert the codes (residual propagation gap in T031 reported as r2-a3-F005) |
| a3-F005 (HIGH — watch dry-run unknown-window classification contradiction) | 已闭合 | `contracts/recovery-program.contract.md:20` C-26 now reads "两者皆缺（窗口阈值未知）→ dry-run 与 `--apply` 均以 `result=refused`、`reason=window-unknown`、exit `1` 拒绝且零写（不为 `--apply` 写 watchbeat；dry-run 的 `steps` 说明拒绝原因）；其余 dry-run 只报告计划"; aligned with C-20:11, C-21:12, C-23:14; `tasks.md:219` T018 and `tasks.md:225` T021 state "zero write for BOTH dry-run and `--apply`" |

<!-- END OF FINDINGS -->
