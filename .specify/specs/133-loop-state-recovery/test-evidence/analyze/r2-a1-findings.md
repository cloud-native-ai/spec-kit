# Analyze Findings — Package `analyze-r2-a1` (Round 2, full rerun after repair-r1 `1bfd5b04a`)

- Line: `133-loop-state-recovery` · Run: `r20261218T024000Z-133a` · Package: `analyze-r2-a1` (bounded read-only analysis, round 2 full rerun)
- Read domain: `.specify/specs/133-loop-state-recovery/requirements.md`; `.specify/specs/133-loop-state-recovery/checklists/requirements.md`; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md`; `.specify/features.md` (065 row); `.specify/features/065-loop-interruption-recovery.md`
- R1 comparison object: `.specify/specs/133-loop-state-recovery/test-evidence/analyze/a1-findings.md` (closure comparison only; all judgments rest on current artifacts)
- Caliber owner: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- Write surface: this file only (no existing artifact modified; no journal/state-spine/commit; no branch change)
- Concurrency reading: `requested=24` / `effective=1` / `effective_reason=single-unit`
- Execution anomalies: 未发现异常
- Cross-domain note: `plan.md` / `tasks.md` / `contracts/*` / `data-model.md` / `research.md` (incl. R-01…R-16) / `constitution.md` / brief §1.1 / external ah 089 files / other `test-evidence/*` files are outside this read domain — not read, not used as a basis of judgment; where named below they are marked `cross-domain`.
- Validation note: this package is an analysis package, not a validator; C/H findings await the independent validation wave (this round yields 0 C/H).

## Findings (21 total: C=0 / H=0 / M=16 / L=5)

### r2-a1-F001 — MEDIUM — inconsistency
- **id / severity / category**: `r2-a1-F001` / `MEDIUM` / `inconsistency` (carried over from a1-F005)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:374,214,216,220,222,226,242,246,248,250,252,365-372`
- **statement**: The Citation convention (l.374) requires FR/contract/task/test to cite table literals as `[[STR-NNN]]` and "不再复制原文", yet FR bodies copy table literals verbatim; and the fence end marker `<!-- loop-state:end -->` (l.214) has no STR id at all (table l.365–372 has 8 rows; only the begin marker is STR-006).
- **evidence**: per-line literal counts in FR range 210–254 (recomputable by substring count): l.214 `check-spine`×1 + `<!-- loop-state:end -->`×1; l.216 `check-spine`×2; l.220 `heartbeat-stalled`×2 + `lifecycle-spine-violation`×1; l.222 `check-spine`×1; l.226 `--action recover`×1; l.242 `recover-<line>.lock` / `attempts/lock-…` literal; l.246/248/250/252 further copies; table l.365–372 contains no end-marker row.
- **propagation_surface**: `plan → tasks / implementation (contracts/tests shared-literal pinning)`

### r2-a1-F002 — MEDIUM — ambiguity
- **id / severity / category**: `r2-a1-F002` / `MEDIUM` / `ambiguity` (carried over from a1-F007)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:214,220,182,400`
- **statement**: FR-002 requires `spine_state=running` ⇒ `spine_last_verdict` absent or `RUNNING` (any other recorded verdict is a check-spine violation), while FR-005 / Edge Cases / Q-03 define the `lifecycle-spine-violation` contradiction only for a recorded terminal `last_verdict` (`DONE`/`FAILED`/`DEAD` etc.). Non-terminal non-RUNNING verdicts (e.g. `TIMEOUT`) fall into an undefined gap and "终态证据" is not closed-defined.
- **evidence**: l.214 "`running` 只能缺席或为 `RUNNING`"; l.220 "（或记录的终态 `last_verdict` 与 `running` 矛盾）"; l.182 "记录的 `last_verdict` 为终态（`DONE`/`FAILED`/`DEAD` 等）时视为矛盾"; l.400 "（或 `last_verdict` 与 `running` 矛盾）".
- **propagation_surface**: `plan → tasks / implementation (check-spine rules + snapshot detection, SC-001/SC-002)`

### r2-a1-F003 — MEDIUM — inconsistency
- **id / severity / category**: `r2-a1-F003` / `MEDIUM` / `inconsistency` (carried over from a1-F008)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:226,202,401,291`
- **statement**: `--window` scope differs — FR-007 / Q-04 / A-08 restrict it to `watch --apply`, Edge l.202 says "`--window` 仅 `watch`" (includes dry-run); with "不适用于所选动作的旗标为用法错误（exit 2）", `watch` dry-run + `--window` is exit 2 under FR-007 but legal under Edge. `--break-lock` "仅随 `--apply` 有义" never says whether without `--apply` it is exit 2 or silently ignored.
- **evidence**: l.226 "`--window` 仅用于 `watch --apply`"; l.202 "`--window` 仅 `watch`（缺省取解析后的 watcher `window` 阈值，未知时 `watch --apply` 拒绝写入）"; l.401 / l.291 "`--window` 仅用于 `watch --apply`"; `--break-lock` l.226/291/401/402 + Edge l.202 "仅随 `--apply` 有义".
- **propagation_surface**: `plan → tasks / implementation (CLI flag legality matrix, SC-003)`

### r2-a1-F004 — MEDIUM — ambiguity
- **id / severity / category**: `r2-a1-F004` / `MEDIUM` / `ambiguity` (carried over from a1-F009)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:234,343,193,122,226`
- **statement**: FR-011 requires stop for a live `TIMEOUT` "只有在最终 `--once` 快照与用户显式决定之后才允许停线" and says the engine records `requires_explicit_decision=true` "而不是替人决定", while also declaring `action=stop` success (exit 0) and `--apply` writing `stalled` + handoff. No explicit-decision input flag exists in the closed flag set (l.226) and no `result`/`reason`/exit is defined for a "pending decision" branch; two readings (execute stop and annotate vs refuse/await decision) fit the text.
- **evidence**: l.234; l.343 SC-006; l.193; l.122 US3-5; flag list l.226.
- **propagation_surface**: `plan → tasks / implementation (stop branch, SC-006)`

### r2-a1-F005 — MEDIUM — coverage-gap
- **id / severity / category**: `r2-a1-F005` / `MEDIUM` / `coverage-gap` (carried over from a1-F010; checklist `[Gap]` CHK016)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:199,226,291,401,216`; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:41`
- **statement**: "缺失或占位 `run_id`" refusal is required (FR-007 l.226; Edge l.199) but the placeholder predicate is never closed (empty/whitespace/other forms; `run-unknown` occurs 0 times in requirements); missing/unresolved `state_dir` or `stage` has no defined action / `result` / `reason` (only generic unreadable-required-input exit 2 at l.216). Refusal branches for SC-003 cannot be enumerated deterministically.
- **evidence**: `grep -c 'run-unknown' requirements.md` = 0; `占位` occurs at l.59/199/226/291/401 with no enumeration; `state_dir` mentions (185/193/216/338/353/385/399) define no missing-state-dir behavior; checklist l.41 CHK016.
- **propagation_surface**: `plan → tasks / implementation (refusal branches & tests, SC-003)`

### r2-a1-F006 — MEDIUM — underspecification
- **id / severity / category**: `r2-a1-F006` / `MEDIUM` / `underspecification` (carried over from a1-F011)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:238,240,198,141,275`
- **statement**: FR-013 / FR-014 / Edge require a failed recovery record to carry "失败步骤", but FR-013's enumerated recovery-record keys (`spine_recovery_action` / `spine_recovery_result` / `spine_recovery_at` / `spine_recovery_run_id` / `spine_recovery_attempt` / `spine_recovery_reason` + optional `spine_handoff_path`) contain no steps field, and the text never says whether "失败步骤" maps to a spine key, the envelope `steps[]`, or `spine_recovery_reason`.
- **evidence**: l.238 key list (no steps key); l.240 "失败时留下可见的 `failed` 记录与失败步骤"; l.198; l.141; l.275 Key Entities.
- **propagation_surface**: `plan → tasks / implementation (recovery record schema/tests, SC-007)`

### r2-a1-F007 — MEDIUM — ambiguity
- **id / severity / category**: `r2-a1-F007` / `MEDIUM` / `ambiguity` (carried over from a1-F012)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:185,216,230,104,399`
- **statement**: The `--out` boundary (l.185) compares realpath against "state dir / repo" but "repo" is undefined when `--repo` is not supplied (explicit `--repo` vs cwd vs git top-level); unreadable `--repo` behavior (skip identity check vs exit 2) is unstated; detached-HEAD branch comparison is unstated. The same undefined `repo` token appears in FR-009 evidence resolution ("相对 spec_dir / repo 或绝对路径", l.230).
- **evidence**: l.185; l.216 (identity check only "当提供可读 `--repo`…"); l.230; l.104 US2-4; l.399 Q-02.
- **propagation_surface**: `plan → tasks / implementation (check-spine CLI boundary & identity, salvage evidence resolution, SC-001/SC-004)`

### r2-a1-F008 — MEDIUM — coverage-gap
- **id / severity / category**: `r2-a1-F008` / `MEDIUM` / `coverage-gap` (carried over from a1-F013)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:53` vs FR 210-254 / Edge 181-202 / SC 338-347; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:84`
- **statement**: § 现状锚点 (l.53) records "stale-signal 物理隔离与 stale-unisolated 停线归 065c", but `stale-unisolated` occurs nowhere else in requirements (1 hit, dated anchor only); `detector` and `missing-context` occur 0 times. A dated anchor paragraph is not a normative requirement; no FR/SC/Edge/evidence trace exists for these behaviors (contract text is `cross-domain`, not read).
- **evidence**: string counts: stale-unisolated=1 (l.53), detector=0, missing-context=0; checklist l.84 CHK038.
- **propagation_surface**: `plan → tasks / implementation (stop action coverage & traceability)`

### r2-a1-F009 — MEDIUM — underspecification
- **id / severity / category**: `r2-a1-F009` / `MEDIUM` / `underspecification` (carried over from a1-F014, statement refined)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:218,290,400,339`; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:24`
- **statement**: FR-004 (l.218) only states threshold is "watcher 拥有的最大年龄（owner：`watch-target.sh`，本规格不复述数值）"; the resolution chain ("显式参数 → `watch-target.sh --help` Defaults → unknown，不内置第二常量") lives only in A-07 (l.290) / Q-03 (l.400). Neither states the outcome when resolution yields unknown (non-trigger vs cannot-evaluate vs stop); `fresh` / `fresh=null` occurs 0 times in requirements (CHK005's claimed non-trigger rule is not in requirements; Q-03 only reaches "unknown").
- **evidence**: `heartbeat_max_age` occurs lines [290,400] only; `fresh` count 0; l.218, l.290, l.400, l.339 SC-002; checklist l.24 CHK005.
- **propagation_surface**: `plan → tasks / implementation (heartbeat-stalled threshold tests, SC-002)`

### r2-a1-F010 — MEDIUM — ambiguity
- **id / severity / category**: `r2-a1-F010` / `MEDIUM` / `ambiguity` (carried over from a1-F015)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:218,181,183,339`
- **statement**: FR-004 requires `loop_state` to "保持 `RUNNING`，MUST NOT 据心跳停跳判 `STALLED`/`TIMEOUT`", but when the same fixture also matches another derived condition (e.g. `deadline-overrun-live` / `unwatched`) it is unspecified whether the pre-existing derived value is kept or forced to `RUNNING`; Edge l.183 explicitly allows multi-form coexistence without a `loop_state` precedence rule.
- **evidence**: l.218; l.181; l.183; l.339 SC-002.
- **propagation_surface**: `plan → tasks / implementation (snapshot loop_state derivation, SC-002)`

### r2-a1-F011 — MEDIUM — inconsistency
- **id / severity / category**: `r2-a1-F011` / `MEDIUM` / `inconsistency` (carried over from a1-F016)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:315,345-347`
- **statement**: The RS-exclusion note (l.315) says FR-001/FR-006/FR-019/FR-020 "其验收分别由 SC-010、SC-008、SC-009 承载", but SC-009's carrier list names only FR-016 and FR-018; none of the four FRs is carried by SC-009 (FR-001/FR-020→SC-010, FR-006/FR-019→SC-008). Wrong carrier plus dead reference (4 FRs → 3 SC names).
- **evidence**: l.315; SC-008 l.345 carries FR-006/017/019; SC-009 l.346 carries FR-016/018; SC-010 l.347 carries FR-001/016/020.
- **propagation_surface**: `plan → tasks / implementation (FR↔SC traceability matrix)`

### r2-a1-F012 — MEDIUM — ambiguity
- **id / severity / category**: `r2-a1-F012` / `MEDIUM` / `ambiguity` (carried over from a1-F017)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:230,226,188,341`
- **statement**: FR-009 (l.230) says with `--salvage --evidence <ref>` "至少一个证据引用可定位（相对 spec_dir / repo 或绝对路径）" while the same line and Edge l.188 say "证据引用不可定位拒绝（exit 1）". With multiple `--evidence` refs it is unclear whether one locatable ref suffices while others are ignored or any unlocatable ref rejects the whole action, and what gets written into `spine_salvage_evidence` (only locatable refs? all?).
- **evidence**: l.230; l.226; l.188; l.341 SC-004.
- **propagation_surface**: `plan → tasks / implementation (salvage gate evidence handling, SC-004)`

### r2-a1-F013 — MEDIUM — ambiguity
- **id / severity / category**: `r2-a1-F013` / `MEDIUM` / `ambiguity` (carried over from a1-F018)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:210,347,284`; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:17`
- **statement**: FR-001 / SC-010 anchor verbatim compliance on "派发简报 §1.1", but requirements persists no copy, path, or fingerprint (hash/char count) of the brief; A-01 (l.284) repeats the canonical claim without a durable referent. Checklist CHK001 records the brief only at the sanctioned temp root. After temp cleanup the canonical original cannot be re-verified.
- **evidence**: `派发简报` occurs lines [174,210,284,347,359] with no brief path or hash; checklist l.17 CHK001; `3ee961a171565325fbab611b25f612746aa9c0ed` occurs [59,347,359] as the base-commit referent, not a brief fingerprint.
- **propagation_surface**: `plan → tasks / implementation (SC-010 evidence reproducibility)`

### r2-a1-F014 — MEDIUM — ambiguity
- **id / severity / category**: `r2-a1-F014` / `MEDIUM` / `ambiguity` (new in round 2; checklist open question CHK008)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:183,220,290,400`; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:27`
- **statement**: Multi-form adjudication says "按固定优先级" (l.183, l.220) / "按 I1–I8 固定序全部列出、一次按完整清单裁决" (l.290, l.400), but `I1–I8` appears only as that range token; requirements never enumerates the I1–I8 order nor points to an owner for it. The fixed priority cannot be deterministically applied or tested when forms coexist (Edge l.183).
- **evidence**: `I1`/`I8` occur only at lines [290,400]; no I1…I8 list exists in requirements; FR-005 l.220 only anchors the insertion between `watch` and DONE/`verify`; checklist l.27 CHK008.
- **propagation_surface**: `plan → tasks / implementation (multi-form action adjudication, SC-002)`

### r2-a1-F015 — MEDIUM — ambiguity
- **id / severity / category**: `r2-a1-F015` / `MEDIUM` / `ambiguity` (new in round 2; residual edge of repaired FR-007/FR-009)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:226,230,401,404`
- **statement**: Repaired FR-007 makes `--salvage` legal whenever the post-reclassification action is `resume`; when the last-line sentinel is present the pre-flag action is already `resume`, so `resume` + `--salvage --evidence <ref>` is legal by the letter, while FR-009 scopes salvage recording/writes to the no-sentinel scenario ("阶段产物齐备但无末行完成哨兵时") and never says whether salvage fields are written (or whether the combination is exit 2) in the sentinel-present case.
- **evidence**: l.226 "`--salvage` 仅当含该旗标重分类后的裁决动作为 `resume`…时合法"; l.230 salvage write scoped to "阶段产物齐备但无末行完成哨兵时"; l.401 Q-04; l.404 addendum.
- **propagation_surface**: `plan → tasks / implementation (CLI flag legality/behavior matrix, SC-003)`

### r2-a1-F016 — MEDIUM — inconsistency
- **id / severity / category**: `r2-a1-F016` / `MEDIUM` / `inconsistency` (new in round 2)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:222,214`
- **statement**: FR-006(b) requires the driver, before ending the session, to write the spine as `stalled` or `reentry-required` "（含阶段、已试次数、最近判定与证据指针）", but FR-002 requires `spine_stall_reason` (plus `spine_evidence`) for `stalled` and requires stage/attempt/last_verdict only for `reentry-required`. FR-006(b)'s content list omits `spine_stall_reason`; a stalled spine written per FR-006(b) fails FR-002 check-spine validation.
- **evidence**: l.222 "（含阶段、已试次数、最近判定与证据指针）"; l.214 "`stalled` 需 `spine_stall_reason` 与至少一个 `spine_evidence`，`reentry-required` 需 `spine_stage` / `spine_attempt` / `spine_last_verdict` / `spine_evidence`"; `spine_stall_reason` absent from l.222.
- **propagation_surface**: `plan → tasks / implementation (driver doc rules + stalled spine write, SC-001/SC-008)`

### r2-a1-F017 — LOW — inconsistency
- **id / severity / category**: `r2-a1-F017` / `LOW` / `inconsistency` (carried over from a1-F019)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:22,56`; `.specify/features/065-loop-interruption-recovery.md:31`
- **statement**: requirements describes the parent Feature 065 spec as "52 条 FR 定义、17 条 SC 定义" (l.22, l.56), while the bound Feature detail's creation record says "52 FR / 10 SC / 5 user stories / 10 key entities / 5 shared strings" (l.31). Not annotated as stale; count drift across the two in-domain artifacts (dated-record narrative, no downstream acceptance dependency).
- **evidence**: l.22 & l.56 "17 条 SC 定义"; 065 detail l.31 "10 SC".
- **propagation_surface**: `none` (narrative dated reading; capped at MEDIUM, tiered LOW)

### r2-a1-F018 — LOW — ambiguity
- **id / severity / category**: `r2-a1-F018` / `LOW` / `ambiguity` (carried over from a1-F020)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:254,49`; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:89`
- **statement**: FR-020 (l.254, normative) embeds stage-scoped statements: "requirements 阶段不改变 Feature 归属/注册行（绑定由 clarify 裁定）；本阶段为文档型阶段，测试预算记录 `status=not-run-docs-only`". After the 2026-12-18 clarify bound Feature 065 and updated both carriers, these sentences read as current constraints with no date/expiry boundary (same for § 现状锚点 dated readings, l.49).
- **evidence**: l.254; l.49 heading "dated record"; checklist l.89 CHK040.
- **propagation_surface**: `none` (narrative scope wording; tiered LOW)

### r2-a1-F019 — LOW — ambiguity
- **id / severity / category**: `r2-a1-F019` / `LOW` / `ambiguity` (carried over from a1-F021)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:232,192,342`
- **statement**: The isolation directory template `<state-dir>/attempts/<attempt>-<run-id>-<epoch>/` (FR-010 l.232) does not specify sanitization when `<run-id>` contains path separators or illegal filename characters (placeholder refusal covers missing/placeholder identity only); SC-005 (l.342) "删除数为 0" does not state its counting scope (state dir vs whole repo).
- **evidence**: l.232; l.192; l.342.
- **propagation_surface**: `plan → tasks / implementation (retry isolation naming & counting assertions, SC-005)`

### r2-a1-F020 — LOW — inconsistency
- **id / severity / category**: `r2-a1-F020` / `LOW` / `inconsistency` (new in round 2; drift introduced by repair-r1 edit)
- **artifact**: `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:13,100`; `.specify/features/065-loop-interruption-recovery.md:21`; `.specify/features.md:77`; `.specify/specs/133-loop-state-recovery/checklists/requirements.md:18,42`
- **statement**: Three carriers state the requirements-stage checklist was preserved untouched ("requirements 阶段的 `checklists/requirements.md` 是历史记录，不被刷新或改写" / "保持不动" / "既有 `checklists/requirements.md` 原样保留"), but repair-r1 (`1bfd5b04a`) rewrote two checked lines of that file (l.18, l.42) to match repaired FR-001/SC-010; the preservation claims are now false as current-tree statements.
- **evidence**: `git show 1bfd5b04a -- .specify/specs/133-loop-state-recovery/checklists/requirements.md` shows l.18 and l.42 changed; quality checklist l.13/l.100; 065 detail l.21; features.md:77 checklist entry; requirements checklist l.18/l.42 now reference post-repair FR-001 payload definition.
- **propagation_surface**: `none` (stage-record narrative; tiered LOW)

### r2-a1-F021 — LOW — inconsistency
- **id / severity / category**: `r2-a1-F021` / `LOW` / `inconsistency` (new in round 2; terminology)
- **artifact**: `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:3,5`
- **statement**: Header line 3 says "检验 Feature 133（`133-loop-state-recovery`，Feature 065 剩余切片 065b/065c 演化规格）需求文本", while line 5 and the 2026-12-18 clarify binding resolve Feature 065 as the bound feature and state "不新建 Feature 133 行/详情". Terminology drift calling the spec "Feature 133".
- **evidence**: l.3 "Feature 133"; l.5 "Feature 065 … 不新建 Feature 133 行/详情"; requirements.md:25 binding decision; `grep '^| 133 ' .specify/features.md` = 0 rows.
- **propagation_surface**: `none` (naming drift; tiered LOW)

## Checklist accountability (pass H)

- `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md`: 40 unchecked items (`CHK001`…`CHK040`, contiguous); unchecked `[Gap]` = 1 (`CHK016`, line 41); all 40 carry a trace anchor and a dimension tag; FR refs 20/20, SC refs 10/10.
- `CHK016 disposition: raised-as-finding r2-a1-F005`
- Gate identity: unchecked `[Gap]` = 1 · raised-as-finding = 1 · undispositioned = 0 → `unchecked + unraised + undispositioned = 0`.
- Other substantive mappings: CHK001→F013; CHK002 closed (FR-001 payload definition, l.210); CHK003/CHK004→F001; CHK005→F009; CHK006→F010; CHK007→F002; CHK008→F014; CHK013→F007; CHK015→F003 & F015; CHK019→F012; CHK020→F019; CHK022→F004; CHK027→F006; CHK032 re-adjudicated (see R1 non-C/H handling); CHK038→F008; CHK040→F018. Remaining unchecked items are open checklist questions without a confirmed in-domain defect.
- `.specify/specs/133-loop-state-recovery/checklists/requirements.md`: 19/19 `[x]`, 0 unchecked; two previously false checked claims (l.18, l.42) now match requirements after repair-r1; preservation-claim drift → r2-a1-F020.

## Coverage summary (in-domain only)

- Counts: FR 20 (FR-001…FR-020; 20/20 carry `**可复算判据**`), SC 10 (SC-001…SC-010; `Path: final` 7 / `supporting` 3), User Stories 6, Acceptance Scenarios 27, Edge Cases 22, A-01…A-16 (16), RS-001…RS-007 (7), EP-001…EP-006 (6; 5 verified / EP-003 unverified), STR-001…STR-008 (8), Clarifications 5 Q&A (Session 2026-12-18) + 1 addendum (l.404), Open Questions Q-01 disposition `resolved`.
- FR→SC: all 20 FR named in at least one SC carrier (SC-001: FR-002/003/013; SC-002: FR-004/005; SC-003: FR-007/012/014; SC-004: FR-008/009; SC-005: FR-010; SC-006: FR-011; SC-007: FR-013/014/015; SC-008: FR-006/017/019; SC-009: FR-016/018; SC-010: FR-001/016/020); RS-covered 16 + 4 named non-RS FR; note mis-cites SC-009 (r2-a1-F011).
- Shared Strings: 8 table rows (l.365–372); all `[[STR-NNN]]` references resolve; literal copies and unlisted end marker → r2-a1-F001.
- Evidence pointers: `### Measurement Sources & Collection Methods` l.351–359 map SC-001…SC-010; SC-010 points to `test-evidence/verbatim-check.txt` (not in read domain, not read).
- Not evaluated (cross-domain): plan/tasks→task coverage, contract clause content (incl. 23-code table), research `R-01…R-16` (incl. R-16), constitution alignment, EAS 27-member list, `test-evidence/*` other than a1-findings.md, external ah 089 files.

## Feature linkage summary

- Bound feature: Feature 065 (`SDD 循环中断感知与状态恢复`), `Planned`.
- Registry carriers: `.specify/features.md:77` (065 row; Status `Planned`; Last Updated carries 2026-11-22 audit + four 2026-12-18 entries — clarify / plan / tasks / checklist); `.specify/features/065-loop-interruption-recovery.md:6` (`**Status**: Planned`; Last Updated 2026-12-18; Latest Review l.21–27 carries the same four entries; Related Specifications l.103–109 list the 133 spec / checklists / plan / tasks / gates).
- No Feature 133 row: `grep '^| 133 ' .specify/features.md` = 0 hits; line 6 mentions 133 only inside the Last Updated 2026-12-18 checklist note.
- `requirements.md` § Related Feature (l.13–25) declares Feature ID 065 and the clarify binding resolution; matches both carriers (count drift → r2-a1-F017; checklist term → r2-a1-F021; preservation claim → r2-a1-F020). No hard feature-linkage finding.

## Systemic observations

- Repair-r1 closed all four R1 C/H cleanly in-domain; however its edit to the historical requirements-stage checklist left three carriers' "原样保留" claims stale (r2-a1-F020), and the repair wording leaves one flag-matrix edge (r2-a1-F015) plus an FR-006(b)/FR-002 field-list mismatch (r2-a1-F016).
- Same delegation cluster as R1: clarified details live in Assumptions / Clarifications / A-07 rather than FR/Edge text (r2-a1-F002, F004, F009, F010, F014), so FR/SC/Edge alone is not self-contained for those edges; undefined closed tokens (`I1–I8`) lack an owner pointer.
- Shared-literal hygiene persists (r2-a1-F001): the Shared Strings table and citation convention are only partially enforced, and the fence end marker has no STR id.

## Metrics

- Findings: 21 total — CRITICAL 0 / HIGH 0 / MEDIUM 16 / LOW 5.
- Categories: inconsistency 7 · ambiguity 10 · coverage-gap 2 · underspecification 2.
- R1 non-C/H handling: 16 carried (13 M + 3 L; a1-F014 refined as r2-a1-F009); 5 new (3 M + 2 L); 1 R1 M (a1-F006) re-adjudicated as not a defect and dropped — FR-006 l.222 "三条规则与调用点" reads as rules (a)–(c) + call point (d), matching SC-008's four items (l.345).
- Conversion note: this package reports findings only; remediation is not applied here.

## R1 confirmed C/H closure check (round 2 mandatory)

| R1 finding | status | current artifact evidence |
|---|---|---|
| `a1-F001` | 已闭合 | `requirements.md:210` FR-001 defines `**Input**` payload as both `**Input**` field lines (incl. label prefix + quotes) and its 判据 refers to those two lines; `:174` US6-3; `:347` SC-010 ①; `:359` SC-010 Source; `checklists/requirements.md:42` updated to same definition. |
| `a1-F002` | 已闭合 | `requirements.md:347` SC-010 ②③④ now carries baseline referent (`3ee961a171565325fbab611b25f612746aa9c0ed`), comparison unit (repo-relative change set via `git diff --name-only <base>..HEAD` ∪ `git ls-files --others --exclude-standard`), allowed-delta set (`plan.md` § Expected Artifact Set named members ∪ enumerated spec-subtree evidence classes), failure conditions and recomputable commands; `:359` Source repeats; `checklists/requirements.md:18` updated to match. |
| `a1-F003` | 已闭合 | `requirements.md:226` FR-007 (含该旗标重分类后的裁决动作), `:230` FR-009, `:228` FR-008, `:120` US3-3, `:188` Edge Cases, `:292` A-09, `:341` SC-004 all adopt the post-reclassification reading; `:404` Clarifications addendum fixes the unique reading (Q-04/Q-05 text unchanged). |
| `a1-F004` | 已闭合 | `requirements.md:214` FR-002 "未声称（缺席或 `none`）时两者必须缺席"; `:187` Edge Cases "MUST 缺席（不得为 `none`，也不得有残留证据字段）（FR-002）" — same predicate, one valid shape. |

Execution anomalies: 未发现异常
