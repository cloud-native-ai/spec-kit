# Analyze Findings — Package `analyze-a1` (Round 1)

- Line: `133-loop-state-recovery` · Run: `r20261218T024000Z-133a` · Package: `analyze-a1` (bounded read-only analysis, round 1)
- Read domain: `.specify/specs/133-loop-state-recovery/requirements.md`; `.specify/specs/133-loop-state-recovery/checklists/requirements.md`; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md`; `.specify/features.md` (065 row); `.specify/features/065-loop-interruption-recovery.md`
- Caliber owner: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- Write surface: this file only (no existing artifact modified; no journal/state-spine/commit)
- Concurrency reading: `requested=24` / `effective=1` / `effective_reason=single-unit`
- Execution anomalies: 未发现异常
- Cross-domain note: `plan.md` / `tasks.md` / `contracts/*` / `research.md` (R-16 etc.) / `constitution.md` / brief §1.1 / external ah 089 files are outside this read domain — not read, not used as a basis of judgment; where named below they are marked `cross-domain`.
- Validation note: this package is an analysis package, not a validator; C/H findings await the independent validation wave of the orchestrating run.

## Findings (21 total: C=0 / H=4 / M=14 / L=3)

### a1-F001 — HIGH — inconsistency
- **id**: `a1-F001`
- **severity**: `HIGH`
- **category**: `inconsistency` (ambiguity of acceptance payload)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:10-11,174,210,347`; `.specify/specs/133-loop-state-recovery/checklists/requirements.md:42`
- **statement**: FR-001 (l.210) requires "本规格的 `**Input**` 字段 MUST 逐字承载派发简报 §1.1 的两条委托原文" and SC-010 (l.347) says "`**Input**` 包含派发简报 §1.1 两条原文的逐字符子串", but only the first original sits under the `**Input**` label (l.10); the second original sits under a different label `**Input (follow-up, same commission, verbatim)**` (l.11). A literal `**Input**`-field comparison cannot find the second original; the comparison payload boundary (single field vs both labeled lines; label/quote prefix and whitespace inclusion) is undefined. Checklist l.42 ("brief §1.1 两条原文均逐字符命中 `**Input**` 载荷") repeats the loose reading.
- **evidence**: `requirements.md:10` `**Input**: User description: "和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏."`; `requirements.md:11` `**Input (follow-up, same commission, verbatim)**: User description: "按仓内 SDD 流程…"`; `requirements.md:210` FR-001; `:174` US6-3 "比对 `**Input**` 载荷"; `:347` SC-010; `checklists/requirements.md:42`; checklist CHK001–CHK002 (lines 17–18).
- **propagation_surface**: `plan → tasks / implementation (SC-010 verbatim-check & acceptance)`

### a1-F002 — HIGH — inconsistency
- **id**: `a1-F002`
- **severity**: `HIGH`
- **category**: `inconsistency` (containment-claim defect / checklist false-pass)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:347,359,59`; `.specify/specs/133-loop-state-recovery/checklists/requirements.md:18`
- **statement**: SC-010 (l.347) asserts a containment claim ("变更集限于框架源 + 运行时镜像 + owner 文档/引用 + 测试 + 规格产物") without a baseline referent, comparison unit, or mechanically derivable allowed-delta set inside the criterion; the base commit `3ee961a171565325fbab611b25f612746aa9c0ed` occurs only once in requirements (l.59 § 现状锚点); `Expected Artifact Set` / allowed-delta terms occur 0 times; the SC-010 Source (l.359) says "相对 feature base 的变更集清单" without the hash. The requirements checklist l.18 is marked `[x]` claiming "SC-010 按五要件书写" and cites `plan.md` 声明的 Expected Artifact Set facts not present in SC-010 (plan is cross-domain). Per detection-and-severity containment-claim rule, this is an untestable acceptance criterion.
- **evidence**: `grep -c 'Expected Artifact Set' requirements.md` = 0; `grep -c '3ee961a171565325fbab611b25f612746aa9c0ed' requirements.md` = 1 (line 59 only); `requirements.md:347` SC-010 text; `checklists/requirements.md:18` checked claim.
- **propagation_surface**: `plan → tasks / implementation (SC-010 acceptance & change-set audit)`

### a1-F003 — HIGH — inconsistency
- **id**: `a1-F003`
- **severity**: `HIGH`
- **category**: `inconsistency` (cross-clause conflict)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:226,230,120,188,401`
- **statement**: FR-007 (l.226), Edge Cases (l.188) and Clarify Q-04 (l.401) make `--salvage` legal only when the adjudicated action is `resume` (non-`resume` + `--salvage` → exit 2). FR-009 (l.230) and US3-3 (l.120) make the no-last-line-sentinel / no-valid-salvage case adjudicate to `retry` and require `--salvage --evidence <locatable>` to enter the write-`spine_salvage: accepted`-then-commit flow (`resume`). In the only scenario where salvage is needed, the pre-flag action is `retry`, so `--salvage` is always illegal as literally written; whether "裁决动作" is evaluated before or after flag-driven reclassification is unspecified — circular conflict / unreachable path.
- **evidence**: `requirements.md:226` "`--salvage` 仅当裁决动作为 `resume` 且至少携带一个 `--evidence` 引用时合法（非 `resume` 带 `--salvage` exit 2…）"; `:230` "未记录有效 salvage … 则动作 MUST 为 `retry`；以 `--salvage --evidence <ref>` 显式记录时…"; `:120` US3-3; `:188`; `:401`.
- **propagation_surface**: `plan → tasks / implementation (CLI flag validation, action ladder, SC-004)`

### a1-F004 — HIGH — inconsistency
- **id**: `a1-F004`
- **severity**: `HIGH`
- **category**: `inconsistency` (cross-clause conflict)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:214,187`
- **statement**: FR-002 (l.214) says when salvage is unclaimed (`spine_salvage` absent or `none`), `spine_salvage_evidence` and `spine_salvage_at` MUST both be absent; Edge Cases (l.187) says "未声称 salvage 时两个键必须缺席或为 `none` 且不得有残留证据字段" (permits `none` values). The same predicate is classified into two different valid shapes; the check-spine validation rule and the recover write rule cannot be satisfied by one implementation.
- **evidence**: `requirements.md:214` "未声称（缺席或 `none`）时两者必须缺席"; `requirements.md:187` "未声称 salvage 时两个键必须缺席或为 `none` 且不得有残留证据字段".
- **propagation_surface**: `plan → tasks / implementation (check-spine validation matrix & tests, SC-001)`

### a1-F005 — MEDIUM — inconsistency
- **id**: `a1-F005`
- **severity**: `MEDIUM`
- **category**: `inconsistency` (duplication / citation convention)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:374,365-372,214,216,220,226`
- **statement**: Shared Strings citation convention (l.374) requires FR/contract/task/test to write `[[STR-NNN]]` and "不再复制原文", but FR bodies copy table literals verbatim (FR-002 l.214 copies `<!-- loop-state:end -->`, which is not in the STR table at all; FR-003 l.216 copies `check-spine`; FR-005 l.220 copies `heartbeat-stalled` ×2 and `lifecycle-spine-violation`; FR-007 l.226 copies `recover` in `--action recover`). The fence is a begin+end pair but only the begin marker is STR-006; the end marker has no STR id.
- **evidence**: `requirements.md:374` convention text; per-line counts: l.214 `<!-- loop-state:end -->`×1; l.216 `check-spine`×2; l.220 `heartbeat-stalled`×2, `lifecycle-spine-violation`×1; l.226 `recover`×1 (`--action recover`); table l.365–372 has 8 rows and no end marker.
- **propagation_surface**: `plan → tasks / implementation (contracts/tests shared-literal pinning)`

### a1-F006 — MEDIUM — inconsistency
- **id**: `a1-F006`
- **severity**: `MEDIUM`
- **category**: `inconsistency`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:222,345`
- **statement**: FR-006 (l.222) enumerates four rules (a)–(d) but its "**可复算判据**" says "三条规则与调用点在 SKILL.md 可定位并指向 `state-awareness.md`（SC-008）"; SC-008 (l.345) enumerates four items (同回合派发+监听 / 结束前写 `stalled`/`reentry-required` / watchbeat 写入义务 / `check-spine` 调用点). The count claim contradicts the enumeration and makes the SC-008 doc acceptance check ambiguous (3 vs 4).
- **evidence**: `requirements.md:222` (a)–(d) + "三条规则"; `requirements.md:345` SC-008 enumeration.
- **propagation_surface**: `plan → tasks / implementation (SC-008 docs check)`

### a1-F007 — MEDIUM — ambiguity
- **id**: `a1-F007`
- **severity**: `MEDIUM`
- **category**: `ambiguity`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:214,220,182,400`
- **statement**: FR-002 (l.214) requires for `spine_state=running` that `spine_last_verdict` be absent or `RUNNING` (any other recorded verdict is a check-spine violation), while FR-005 (l.220), Edge Cases (l.182) and Clarify Q-03 (l.400) define the `lifecycle-spine-violation` contradiction only for a recorded terminal `last_verdict` (`DONE`/`FAILED`/`DEAD` etc.) against `running`. Non-terminal non-RUNNING verdicts fall into an undefined gap; "终态证据" (exit record / final sentinel) is not closed-defined.
- **evidence**: `:214` "`running` 只能缺席或为 `RUNNING`"; `:220` "（或记录的终态 `last_verdict` 与 `running` 矛盾）"; `:182` "…为终态（`DONE`/`FAILED`/`DEAD` 等）时视为矛盾…"; `:400` "（或 `last_verdict` 与 `running` 矛盾）".
- **propagation_surface**: `plan → tasks / implementation (check-spine rules + snapshot detection, SC-001/SC-002)`

### a1-F008 — MEDIUM — inconsistency
- **id**: `a1-F008`
- **severity**: `MEDIUM`
- **category**: `inconsistency`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:226,202,401,291`
- **statement**: `--window` scope differs: FR-007 (l.226), Clarify Q-04 (l.401) and A-08 (l.291) restrict it to `watch --apply` ("`--window` 仅用于 `watch --apply`"), while Edge Cases (l.202) says "`--window` 仅 `watch`" (includes the dry-run path). With "不适用于所选动作的旗标 exit 2", `watch` dry-run + `--window` is exit 2 under FR-007 but legal under Edge. Additionally `--break-lock` "仅随 `--apply` 有义" never says whether it is a usage error (exit 2) or silently ignored without `--apply`.
- **evidence**: `:226` / `:202` / `:401` / `:291` exact quotes.
- **propagation_surface**: `plan → tasks / implementation (CLI flag legality matrix, SC-003)`

### a1-F009 — MEDIUM — ambiguity
- **id**: `a1-F009`
- **severity**: `MEDIUM`
- **category**: `ambiguity`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:234,343,193,122,226`
- **statement**: FR-011 (l.234) requires stop for a live `TIMEOUT` to occur "只有在最终 `--once` 快照与用户显式决定之后" and says the engine records `requires_explicit_decision=true` "而不是替人决定", while also declaring `action=stop` success (exit 0) and `--apply` writing `stalled` + handoff. No explicit-decision input flag exists in the closed flag set (l.226), and no `result`/`reason`/exit is defined for a "pending decision" branch. Two readings (execute stop and annotate vs refuse/await decision) fit the text.
- **evidence**: `:234`, `:343` SC-006, `:193`, `:122` US3-5; flag list `:226`.
- **propagation_surface**: `plan → tasks / implementation (stop branch, SC-006)`

### a1-F010 — MEDIUM — coverage-gap
- **id**: `a1-F010`
- **severity**: `MEDIUM`
- **category**: `coverage-gap` (checklist `[Gap]` item CHK016)
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:199,226,291,401,216`; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:41`
- **statement**: "缺失或占位 `run_id`" refusal is required (FR-007 l.226; Edge l.199) but the placeholder predicate is never closed (empty/whitespace/other forms; `run-unknown` appears 0 times in requirements, only in checklist CHK016); missing/unresolved `state_dir` or `stage` has no defined action / `result` / `reason` (only generic "必需输入（spine 路径）不可读 exit 2", FR-003 l.216). Refusal tests for these preconditions cannot be enumerated deterministically.
- **evidence**: `grep -c 'run-unknown' requirements.md` = 0; `占位` occurrences lines 59/199/226/291/401 without enumeration; state dir mentions (185/193/216/338/353/385/399) none define missing-state-dir behavior; checklist l.41 CHK016.
- **propagation_surface**: `plan → tasks / implementation (refusal branches & tests, SC-003)`

### a1-F011 — MEDIUM — underspecification
- **id**: `a1-F011`
- **severity**: `MEDIUM`
- **category**: `underspecification`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:238,240,198,141,275`
- **statement**: FR-013/FR-014/Edge require a failed recovery record to include "失败步骤", but FR-013's enumerated recovery-record keys (`spine_recovery_action` / `spine_recovery_result` / `spine_recovery_at` / `spine_recovery_run_id` / `spine_recovery_attempt` / `spine_recovery_reason` + optional `spine_handoff_path`) contain no steps field, and the text never says whether "失败步骤" is a spine key, the envelope `steps[]`, or `spine_recovery_reason`. Schema/validation/tests cannot pin it.
- **evidence**: `:238` key list (no steps key); `:240`; `:198`; `:141`; `:275` Key Entities (same key summary).
- **propagation_surface**: `plan → tasks / implementation (recovery record schema/tests, SC-007)`

### a1-F012 — MEDIUM — ambiguity
- **id**: `a1-F012`
- **severity**: `MEDIUM`
- **category**: `ambiguity`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:185,216,104,399`
- **statement**: `--out` boundary (l.185) compares realpath against "state dir / repo" but "repo" is undefined when `--repo` is not supplied (explicit `--repo` vs cwd vs git top-level); unreadable `--repo` behavior (skip identity check vs exit 2) is unstated; detached-HEAD branch comparison is unstated (FR-003 l.216 identity check only triggers "当提供可读 `--repo` 且机读段携带 `spine_branch` / `spine_stage_base_commit`").
- **evidence**: `:185`; `:216`; `:104` US2-4; `:399` Clarify Q-02.
- **propagation_surface**: `plan → tasks / implementation (check-spine CLI boundary & identity, SC-001)`

### a1-F013 — MEDIUM — coverage-gap
- **id**: `a1-F013`
- **severity**: `MEDIUM`
- **category**: `coverage-gap`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:53` vs FR 210-254 / Edge 181-202 / SC 338-347; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:84`
- **statement**: § 现状锚点 (l.53) records "stale-signal 物理隔离与 stale-unisolated 停线归 065c", but `stale-unisolated` occurs nowhere else in requirements (1 hit total, dated anchor only); `detector` and `missing-context` occur 0 times (checklist CHK038 reports these contract-introduced items have no FR/SC/Edge anchor; cross-domain contract text not read). A dated anchor paragraph is not a normative requirement; no FR/SC/Edge/evidence trace exists for these behaviors.
- **evidence**: `grep -c` stale-unisolated=1 (l.53), detector=0, missing-context=0; `requirements.md:53`; checklist l.84.
- **propagation_surface**: `plan → tasks / implementation (stop action coverage & traceability)`

### a1-F014 — MEDIUM — underspecification
- **id**: `a1-F014`
- **severity**: `MEDIUM`
- **category**: `underspecification`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:218,290,400,339`
- **statement**: FR-004 (l.218) only states threshold is "watcher 拥有的最大年龄（owner：`skills/external/sdd-loop-driver/scripts/watch-target.sh`，本规格不复述数值）"; the resolution chain ("显式参数 → `watch-target.sh --help` Defaults → unknown，不内置第二常量"), the field name `heartbeat_max_age`, and the unknown-threshold behavior (`fresh=null` non-trigger) exist only in A-07 (l.290) / Clarify Q-03 (l.400), not in FR-004 or Edge Cases. A reader of FR/SC alone cannot decide the unknown-threshold case.
- **evidence**: `grep -c 'heartbeat_max_age' requirements.md` = 2 (lines 290, 400); `:218` FR-004; `:290`; `:400`; `:339` SC-002.
- **propagation_surface**: `plan → tasks / implementation (heartbeat-stalled threshold tests, SC-002)`

### a1-F015 — MEDIUM — ambiguity
- **id**: `a1-F015`
- **severity**: `MEDIUM`
- **category**: `ambiguity`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:218,181,183,339`
- **statement**: FR-004 (l.218) requires loop_state to "保持 `RUNNING`，MUST NOT 据心跳停跳判 `STALLED`/`TIMEOUT`", but when the same fixture also matches another derived condition (e.g. `deadline-overrun-live` / `unwatched`) it is unspecified whether the pre-existing derived value is kept or forced to `RUNNING`; Edge Cases (l.183) explicitly allows multi-form coexistence, so the precedence is not closed.
- **evidence**: `:218`; `:181`; `:183`; `:339` SC-002.
- **propagation_surface**: `plan → tasks / implementation (snapshot loop_state derivation, SC-002)`

### a1-F016 — MEDIUM — inconsistency
- **id**: `a1-F016`
- **severity**: `MEDIUM`
- **category**: `inconsistency`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:315,345-347`
- **statement**: The RS-exclusion note (l.315) says FR-001/FR-006/FR-019/FR-020 "其验收分别由 SC-010、SC-008、SC-009 承载", but SC-009's carrier list names only FR-016 and FR-018; none of the four FRs is carried by SC-009 (FR-001→SC-010, FR-006/FR-019→SC-008, FR-020→SC-010). The mapping note contains a wrong carrier and a dead reference.
- **evidence**: `:315` quote; SC-008 `:345` 承载 FR-006、FR-017、FR-019; SC-009 `:346` 承载 FR-016、FR-018; SC-010 `:347` 承载 FR-001、FR-016、FR-020.
- **propagation_surface**: `plan → tasks / implementation (FR↔SC traceability matrix)`

### a1-F017 — MEDIUM — ambiguity
- **id**: `a1-F017`
- **severity**: `MEDIUM`
- **category**: `ambiguity`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:230,226,188,341`
- **statement**: FR-009 (l.230) says with `--salvage --evidence <ref>` "至少一个证据引用可定位（相对 spec_dir / repo 或绝对路径）" while the same requirement and Edge Cases (l.188) say "证据引用不可定位拒绝（exit 1）". With multiple `--evidence` refs it is unclear whether one locatable ref suffices while others are ignored, or whether any unlocatable ref rejects the whole action; what gets written into `spine_salvage_evidence` (only locatable ones? all?) is not stated.
- **evidence**: `:230`; `:226`; `:188`; `:341` SC-004.
- **propagation_surface**: `plan → tasks / implementation (salvage gate evidence handling, SC-004)`

### a1-F018 — MEDIUM — underspecification
- **id**: `a1-F018`
- **severity**: `MEDIUM`
- **category**: `underspecification`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:210,347,284`; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:17`
- **statement**: FR-001/SC-010 anchor verbatim compliance on "派发简报 §1.1", but requirements persists no copy, path, or fingerprint (hash/char count) of the brief; A-01 (l.284) repeats the canonical claim without a durable referent. Checklist CHK001 records the brief only at the sanctioned temp root `.specify/.tmp/sdd-loop/tmp/133-loop-state-recovery/brief-requirements.md`. After temp cleanup the canonical original (especially the follow-up sentence, which FR-001 does not quote inline) cannot be re-verified.
- **evidence**: `requirements.md:210`, `:347`, `:284`; checklist l.17; grep "派发简报" yields only § 1.1 references with no path or hash; no brief snapshot path or fingerprint string exists in requirements.
- **propagation_surface**: `plan → tasks / implementation (SC-010 evidence reproducibility)`

### a1-F019 — LOW — inconsistency
- **id**: `a1-F019`
- **severity**: `LOW`
- **category**: `inconsistency`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:22,56`; `.specify/features/065-loop-interruption-recovery.md:31`
- **statement**: requirements describes the parent Feature 065 spec as "52 条 FR 定义、17 条 SC 定义" (l.22, l.56), while the bound Feature detail's creation record says "52 FR / 10 SC / 5 user stories / 10 key entities / 5 shared strings" (l.31). The count is not annotated as stale; cross-checking the two in-domain artifacts yields a count drift (dated-record narrative, no downstream acceptance dependency).
- **evidence**: `requirements.md:22` and `:56` "17 条 SC 定义"; `065-loop-interruption-recovery.md:31` "10 SC".
- **propagation_surface**: `none` (narrative dated reading; capped at MEDIUM, tiered LOW)

### a1-F020 — LOW — ambiguity
- **id**: `a1-F020`
- **severity**: `LOW`
- **category**: `ambiguity`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:254,49,22,56`; `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:89`
- **statement**: FR-020 (l.254, normative) embeds stage-scoped statements: "requirements 阶段不改变 Feature 归属/注册行（绑定由 clarify 裁定）；本阶段为文档型阶段，测试预算记录 `status=not-run-docs-only`". After the 2026-12-18 clarify bound Feature 065 and updated both registry carriers, these sentences read as current constraints; no date/expiry boundary is given, so a reviewer may treat them as standing rules or current facts (same for § 现状锚点 dated readings, l.49).
- **evidence**: `requirements.md:254`; `:49` heading "dated record"; checklist l.89 CHK040.
- **propagation_surface**: `none` (narrative scope wording; tiered LOW)

### a1-F021 — LOW — ambiguity
- **id**: `a1-F021`
- **severity**: `LOW`
- **category**: `ambiguity`
- **artifact**: `.specify/specs/133-loop-state-recovery/requirements.md:232,192,342`
- **statement**: The isolation directory template `<state-dir>/attempts/<attempt>-<run-id>-<epoch>/` (FR-010 l.232) does not specify sanitization when `<run-id>` contains path separators or illegal filename characters (placeholder identity refusal covers missing/placeholder only); SC-005 (l.342) "删除数为 0" does not state its counting scope (state dir vs whole repo).
- **evidence**: `:232`; `:192`; `:342`.
- **propagation_surface**: `plan → tasks / implementation (retry isolation naming & counting assertions, SC-005)`

## Checklist accountability (pass H)

- `.specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md`: 40 unchecked items (`CHK001`…`CHK040`); unchecked `[Gap]` items = 1 (`CHK016`, line 41).
- `CHK016 disposition: raised-as-finding a1-F010`
- Gate identity: unchecked `[Gap]` = 1 · raised-as-finding = 1 · undispositioned = 0 → `unchecked + unraised + undispositioned = 0`.
- Other 39 unchecked items carry non-Gap dimension tags (Ambiguity/Clarity/Consistency/Coverage/…); pass H does not gate them. Substantive ones raised here: CHK001→a1-F018, CHK002→a1-F001, CHK003/CHK004→a1-F005, CHK005→a1-F014, CHK006→a1-F015, CHK007→a1-F007, CHK013→a1-F012, CHK015→a1-F003 & a1-F008, CHK019→a1-F017, CHK020→a1-F021, CHK022→a1-F009, CHK027→a1-F011, CHK032→a1-F006, CHK038→a1-F013, CHK040→a1-F020. Remaining unchecked items are open checklist questions without a confirmed in-domain defect (recorded, not raised).
- `.specify/specs/133-loop-state-recovery/checklists/requirements.md`: 19/19 items checked `[x]`, 0 unchecked; two checked claims are contradicted by the requirement text — SC-010 five-element claim (`checklists/requirements.md:18` → a1-F002) and `**Input**` verbatim claim (`:42` → a1-F001).

## Coverage summary (in-domain only)

- Counts: FR 20 (FR-001…FR-020; each carries `**可复算判据**`, 20/20), SC 10 (SC-001…SC-010; `Path: final` 7 / `supporting` 3), User Stories 6, Acceptance Scenarios 27, Edge Cases 22, Assumptions A-01…A-16 (16), RS-001…RS-007 (7), EP-001…EP-006 (6; verified 5 / unverified 1 = EP-003), Shared Strings STR-001…STR-008 (8), Clarifications 5 Q&A (Session 2026-12-18), Open Questions Q-01 disposition `resolved`.
- FR→SC: all 20 FR are named in at least one SC carrier list (FR-001→SC-010; FR-002/003/013→SC-001; FR-004/005→SC-002; FR-007/012/014→SC-003; FR-008/009→SC-004; FR-010→SC-005; FR-011→SC-006; FR-013/014/015→SC-007; FR-006/017/019→SC-008; FR-016/018→SC-009; FR-020→SC-010); no FR without carrier. One carrier note mis-cites SC-009 (a1-F016).
- SC→FR: every SC names at least one carrying FR (SC-001: FR-002/003/013; SC-002: FR-004/005; SC-003: FR-007/012/014; SC-004: FR-008/009; SC-005: FR-010; SC-006: FR-011; SC-007: FR-013/014/015; SC-008: FR-006/017/019; SC-009: FR-016/018; SC-010: FR-001/016/020).
- RS coverage: every RS row names ≥1 FR and ≥1 EP; non-RS FR set {FR-001, FR-006, FR-019, FR-020} has a stated rationale (note mis-cite a1-F016); all referenced 065-contract clause ranges fall within the declared contract sizes at `requirements.md:56` (LS 23 / RC 38 / SP 32 / SN 44 / NR 22; arithmetic only — contract texts are cross-domain).
- Evidence pointers: `### Measurement Sources & Collection Methods` lines 351–359 map SC-001…SC-010; SC-010 points to `test-evidence/verbatim-check.txt` (file not in read domain, not read).
- Not evaluated (cross-domain): plan/tasks→task coverage, contract clause content, research `R-16` etc., constitution alignment, `test-evidence/*`, external ah 089 files.

## Feature linkage summary

- Bound feature: Feature 065 (`SDD 循环中断感知与状态恢复`), `Planned`.
- Registry carriers: `.specify/features.md:77` (065 row; Status `Planned`; Last Updated carries four 2026-12-18 entries — clarify / plan / tasks / checklist); `.specify/features/065-loop-interruption-recovery.md:6` (`**Status**: Planned`; Latest Review lines 21–27 carries the same four entries; Related Specifications lines 103–109 list the 133 spec / checklist / plan / tasks / gates).
- No Feature 133 row: `grep '^| 133 ' .specify/features.md` = 0 hits (confirmed).
- `requirements.md` § Related Feature (lines 13–25) declares Feature ID 065 and the binding resolution (no new Feature 133 row/detail); matches both carriers. No feature-linkage finding. (Count mention drift 17 vs 10 SC → a1-F019.)

## Systemic observations

- Delegation-layer pattern: many FRs delegate detail to 065 contracts (SP/SN/LS/RC/NR) and plan; in-domain verification is limited to pointer existence and clause-range arithmetic. Several clarified details live only in Assumptions / Clarifications / the dated anchor paragraph (a1-F007, a1-F009, a1-F013, a1-F014, a1-F015, a1-F020), so FR/SC/Edge text alone is not self-contained for those edges.
- Shared-literal hygiene: the Shared Strings table and citation convention (`requirements.md:361-374`) is only partially enforced; prose copies coexist with `[[STR-NNN]]` and the fence end marker has no STR id (a1-F005).
- Acceptance-criteria defects cluster on two SC-level claims: SC-010 (`**Input**` payload ambiguity a1-F001; containment claim / five-element mismatch a1-F002) and SC-004 salvage/evidence handling (a1-F003, a1-F017). Requirements-checklist false-passes occur at `checklists/requirements.md:18` and `:42`.

## Metrics

- Findings: 21 total — CRITICAL 0 / HIGH 4 / MEDIUM 14 / LOW 3.
- Categories: inconsistency 9 · ambiguity 7 · underspecification 3 · coverage-gap 2.
- Conversion note: this package reports findings only; remediation is not applied here.

Execution anomalies: 未发现异常
