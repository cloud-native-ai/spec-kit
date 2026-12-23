# Feature 137 — Analyze r2-a3 findings (post-repair-r1 full re-scan)

- **Worker**: a3 (r2-a3; read-only analysis, leaf; does not dispatch, write state spine, or modify spec artifacts)
- **Read domain**: `tasks.md` (61 task rows) ↔ `contracts/` (3 files, 52 clauses C-01…C-52) ↔ `requirements.md` (22 FR / 10 SC / 8 STR / A-01…A-18 / RS-001…RS-007) ↔ `feature-ref.md` (§4 FR→clause, §5 SC→evidence, §6 guards, §7 overlap adjudication) ↔ `plan.md` § Expected Artifact Set / § Fact Impact Sweep / § Execution Premises ↔ `coverage-baseline.txt` / `test-evidence/coverage-accounting.txt` / `test-evidence/fact-impact-sweep.txt` ↔ authority refs (constitution, `one-source-of-truth.md`, `closed-set-claims.md`, `bilingual-expression.md`, `acceptance-hardening.md`, `efficiency-model.md` §2, brief).
- **Analysis time**: 2026-12-23 (worktree HEAD `c37ec947a`; read-only, no artifact modified)
- **Scan scope summary**:
  - Task graph: 61 contiguous task rows T001…T061; 52 `[green:]` claims = 52 unique clauses, per contract 16/21/15, strictly ascending in row order, zero duplicate; `[blockedBy:]` references all resolve, zero self-dependency, zero cycle; FR/SC citations all valid and complete (22/22, 10/10).
  - Contracts ↔ mappings: clause body tail markers = traceability tables = `feature-ref.md` §4/§5 = `plan.md` § Success Criteria Acceptance Coverage (all exact; contract FR/SC headers match body tails).
  - Coverage: 52 clauses claimed (16+21+15), FR 22/22, uncovered-beyond-baseline 0, status ok (`test-evidence/coverage-accounting.txt:13,803-814`; re-read in `test-evidence/repair-r1-gates.txt:57-65`); `coverage-baseline.txt` 787 lines = 2 header + 785 names, byte-sorted, excludes 137, base-sha `0cf004931008`; Plan-Derived Coverage = 33 rows (27 EAS members + 6 affected pinned-test files), zero EAS member uncovered, zero orphan, owning tasks all exist.
  - Fact Impact Sweep: affected 6 files = same 6 guard modules, all mapped to T005–T010; 3 declaration consumer guards verified to pin only registration key / `contract.yaml` line count (`tests/contract/test_declaration_facts.py:89`, `test_structure_review_declarations.py:274-303`, `test_skill_delegation_surfaces_contract.py:386-389`), consistent with F-5/C-50/T052 (no modification).
  - Overlap: `overlap-plan.json` 35 entries (same-path 23 / nested-path 12; 26 unique other specs); counts and IDs per path match `feature-ref.md` §7.1 table exactly (owner 1+1, fact 1+3, engine 1+7, framework-map 20+1).
  - Verbatim: `**Input**` payload recomputed = 195 chars / 423 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898` (matches FR-001 / C-52 / SC-009).
  - Scope/lifecycle: `git diff --name-only 2e4bfa60a… -- .specify/specs/135-path-time-positioning .specify/specs/136-sdd-loop-efficiency` empty; `.specify/features.md` 135/136 = `Ready for Review`, 137 = `Planned`, `Total Features` 130; `eas-snapshot-a7e29a69f.txt` `list_sha256` recomputed `a7e29a69f…` and 27 members identical to current plan EAS.
  - Repair-r1 confirmations in this domain: full-width canonical term 0 hits (half-width everywhere; lines like `requirements.md:46` are Chinese prose parens, not the term); text reflog `{`/`}` ban consistent across C-02/C-03/C-05, FR-006, A-05/A-06, Clarification Q2, T-004/T006/T020, DoD-4; baseline slot T001 present with unique spelling `<spec-dir>/baseline-failed.txt`, GATE-1/T012/SC-009 aligned; RS joint_acceptance RS-001…RS-003 + five-field ladder in T058/DoD-8; close-out order T056 (carriers stay `Planned`) → T058 → T059 → T060 (candidate tree C) → T061 (close-out B, `CLOSURE_READING_COMMIT=C=B^`); T050 drill target = `test_anchor_syntax_invalid_locator_cases`; canonical test node names referenced by tasks exist (except intentional T005 rename `test_adjacent_concept_boundary_table_14_rows`); all referenced scripts/templates exist and their CLI flags used in tasks exist (`run-tests.sh --full/--serial/--workers/--names-out`, `sync-mirrors.py --write/--only`, `account-clause-coverage.py --freeze`, `declaration_reader.py --action get --fact --repo`, `closure-acceptance-check.py --spec-dir`, `doc-consistency-check.py --faces reader`, `pin-audit.py --workspace-root`).

---

### r2-a3-F001

- **Severity**: HIGH
- **Location**: `tasks.md:239` (T029), `tasks.md:263` (T042), `feature-ref.md:23`
- **Evidence**:
  - `tasks.md:239` (T029, owner chapter `## Resolution and Validation Semantics`): “…read-only zero-write/offline/fetch-free/Git-state-free determinism, **declaration fact startup equality assertion** with error templates pointer to the contract…”
  - `tasks.md:263` (T042, owner chapter `## Declarations and Engine Pointers`): “…read-only deterministic engine … (closed four actions, no second copy of closed sets), **fact startup equality assertion**, mirror/replication pointers…”
  - `feature-ref.md:23`: “只读确定性引擎（[[STR-003]]）原地演进：四动作、CLI/结构化/输出/错误/退出码新契约、无 anchor/content_identity、**事实启动相等断言**”
  - Normative counterparts: `requirements.md:203` (FR-013) “引擎的最小发射条件表即该次读取所得的值域（单一真源），发射与断言所用成员词表 MUST 来自该读取结果，引擎代码 MUST NOT 硬编码第二份对外值域副本”; `contracts/engine-interface.contract.md:38` (C-30, “no second tuple”) “最小发射条件表 MUST 即该次读取所得的值域（单一真源）…引擎代码 MUST NOT 硬编码第二份对外值域副本”; `plan.md:125-132` (T-005) explicitly rejects the antithesis “在引擎代码中硬编码最小发射条件表…并在启动时与事实做集合/键集合相等断言”; `tasks.md:22` (DoD-4) / `tasks.md:243` (T033) already use the corrected wording (“声明事实启动读取…以读取所得值域为唯一发射词汇、不硬编码第二份值域副本”).
- **Description**: Repair-r1 closed the value-domain conflict (a1-F001) in requirements/contracts/plan/DoD-4/T033, but three places still carry the superseded “equality assertion” wording. T029 and T042 are implement instructions that author the shipped semantic owner (`shared/definitions/path-time-positioning-definitions.md` chapters 7 and 11); executed literally they would write a “fact startup equality assertion” semantics into the owner, contradicting C-30/FR-013/T-005 (“no second value-domain copy; read value domain is the sole emitter vocabulary”). This is a tasks↔contract/requirement semantic inconsistency on a load-bearing decision (must be corrected before implement). It is a residual of a1-F001, not a new design divergence.
- **Recommendation**: Replace “declaration fact startup equality assertion” / “fact startup equality assertion” / “事实启动相等断言” in `tasks.md:239`, `tasks.md:263`, `feature-ref.md:23` with the corrected semantics: declaration-fact startup validation (top-level/statement key-set + type/structural validation; read value domain as sole emitter vocabulary; no hardcoded second value-domain copy; mismatch → exit 2). Optionally review the generic phrase in `requirements.md:127` (“原地更新声明事实启动断言以免两套值域漂移”) for the same alignment.

### r2-a3-F002

- **Severity**: MEDIUM
- **Location**: `tasks.md:192-195` (T015–T018), `tasks.md:210-211` (T022–T023), `tasks.md:223,227` (T024, T028), `tasks.md:264` (T043), `tasks.md:268-269` (T047, T048), `tasks.md:286` (T054), `tasks.md:302` (T061)
- **Evidence**: Mechanical parse of `[blockedBy:]` tags (61 nodes, no bad refs, no cycles) followed by transitive closure of the final task T061 yields 8 tasks outside T061’s prerequisite closure: `T015, T016, T017, T018, T022, T023, T024, T028`. Concretely:
  - `T043` (`blockedBy: T042,T038`) verifies the full 11-chapter owner structure, but owner chapters authored by `T015` (ch3), `T022` (ch5) and `T024` (ch6) are not in its transitive prerequisites.
  - `T047` (`blockedBy: T046`, verifies glossary) is not blocked by `T016` (glossary edit).
  - `T048` (`blockedBy: T047`, verifies framework-map) is not blocked by `T017` (framework-map edit).
  - `T054` (`blockedBy: T053`, mirror/docs-sync verification) is not blocked by `T016`/`T017`.
  - Verification leaves `T018`, `T023`, `T028` are not ancestors of any later task, including T061.
- **Description**: The `[blockedBy:]` DAG is acyclic and all references resolve, but its transitive closure is incomplete: a scheduler that fires a task once all of its `blockedBy` tags are closed could start verifiers (`T043`, `T047`, `T048`, `T054`) before the edits they assert, and the final close-out `T061` does not transitively depend on the US1/US2/US3 verification branches or on T015/T016/T017/T022/T024. `GATE-3` / `T059` (“all task rows [x]”) partially compensates by requiring every row closed before candidate tree C, but the declared dependency ordering does not enforce it. (Same defect class as the pre-existing residue MEDIUM a3-F004.)
- **Recommendation**: Add the missing explicit edges: `T043 [blockedBy: T042,T038,T015,T022,T024]`; `T047 [blockedBy: T046,T016]`; `T048 [blockedBy: T047,T017]`; `T054 [blockedBy: T053,T047,T048]` (or at minimum `T016,T017`); and link the verification branches into the close-out chain (e.g., `T053 [blockedBy: T052,T018,T023,T028]` or `T055`/`T057` depending on them) so the T061 transitive closure covers all 61 tasks. Keep phase-order text in sync.

### r2-a3-F003

- **Severity**: MEDIUM
- **Location**: `requirements.md:345` (SC-010); `features.md:146`; `plan.md:19`; `tasks.md:288,301,302` (T056, T060, T061)
- **Evidence**:
  - `requirements.md:345` (SC-010): “`.specify/features.md` 含 137 行且 `Status: Draft`…该详情存在且 `**Status**: Draft`…**本阶段未创建/修改任何 plan-owned 文件**… **Path**: supporting”.
  - Current registry: `features.md:146` 137 row status `Planned`, `features.md:7` `**Total Features**: 130`; `plan.md:19` states the plan stage already moved both carriers `Draft → Planned`.
  - `tasks.md:288` (T056) keeps carriers `Planned` and writes implement records; `tasks.md:301` (T060) candidate tree C keeps `Planned`; `tasks.md:302` (T061) flips `Planned → Implemented`. Plan-owned files (`plan.md`, `contracts/`, `data-model.md`, `research.md`, `quickstart.md`) were already modified after requirements stage (plan stage and repair-r1).
- **Description**: SC-010 is drafted as a requirements-stage point-in-time assertion (carriers `Status: Draft`; no plan-owned file modified). At implement verification/close-out both literal claims are false (carriers become `Planned`/`Implemented`; plan-owned files exist). Recording `SC-010_status=pass` would not be literally verifiable; recording `partial/deferred` requires the five-field ladder. The closure checker does not block on a non-pass `supporting` SC (it only requires ladder legality), so this is not a closure blocker, but it leaves an ambiguous verification obligation (`T058` says “supporting SC-006…SC-010 per measured readings”).
- **Recommendation**: Date-stamp SC-010 explicitly as requirements-stage evidence (“at the requirements stage: …”) or restate its re-verifiable core for implement close (137 row present, `Feature Details`/`Spec Path` pointers correct, `Total Features` == data rows == 130, 135/136 rows and statuses untouched, requirements header fields intact) while moving the `Status: Draft` / “no plan-owned edits” claims to a dated requirements-stage note. Keep SC-010 `supporting` and ensure `T058` writes a consistent status/note (and ladder if non-pass).

### r2-a3-F004

- **Severity**: MEDIUM
- **Location**: `tasks.md:287` (T055); later writers `tasks.md:298` (T057), `tasks.md:299` (T058), `tasks.md:301` (T060), `tasks.md:302` (T061); `tasks.md:300` (T059 GATE-6); `requirements.md:344` (SC-009)
- **Evidence**:
  - `tasks.md:287` (T055) is the only task that classifies the change set vs feature base `2e4bfa60a…` into the SC-009 allowed-delta set and confirms outside path count 0; it writes `test-evidence/scope-closure.txt`.
  - T055 runs before: `T057` (writes `notes/quickstart-run.md`, temporary fixtures), `T058` (writes `§ SC statuses`, smoke evidence `test-evidence/smoke-2026-12-23.txt`), `T060` (writes `test-evidence/closure-verdict.json`, `test-evidence/stage-evidence-index.md`, `verification.md` § Recorded bounds), `T061` (lifecycle carrier flip, close-out receipt, independent `closure-verdict-rerun.json`).
  - `T059` re-runs GATE-1…GATE-6, but GATE-6 only checks recorded gitignore-gate readings exist; no later task re-runs the path classification.
  - `requirements.md:344` (SC-009) defines the scope-closure claim over the repository-root-relative change set with “允许集之外变更路径数 MUST 为 0” (final-tree predicate); `tasks.md:27` (DoD-9) states the same final-tree closure.
- **Description**: Scope-closure evidence is captured at T055 before T057–T061 create additional files (all presumably inside the allowed classes, but never re-classified). The final candidate tree C / close-out tree B therefore lacks a recorded final-tree allowed-delta classification; the “outside path count 0” claim rests on a point-in-time reading rather than the final change set. (Same defect class as residue MEDIUM a3-F009.)
- **Recommendation**: Add an explicit final-tree re-classification: either re-run the path classification/record within `T060` (candidate tree C, `git status --porcelain` empty) or in `T061` (close-out tree B) and update `test-evidence/scope-closure.txt`/`verification.md` with the final readings; make `T059` GATE-6 read that refreshed classification.

### r2-a3-F005

- **Severity**: MEDIUM
- **Location**: `requirements.md:207` (FR-017), `contracts/declaration-and-wiring.contract.md:34` (C-49), `plan.md:27`, `tasks.md:94`; command rows `tasks.md:179` (T011), `195` (T018), `211` (T023), `227` (T028), `248` (T038), `265` (T044), `267` (T046), `269` (T048), `270` (T049), `273` (T052), `299` (T058), `302` (T061); only compliant row `tasks.md:272` (T051)
- **Evidence**:
  - FR-017: “测试 MUST 经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` 运行，单节点/单文件用 `--serial`、一般小集用 `--workers 4`”.
  - C-49: same MUST; `plan.md:27` and `tasks.md:94` repeat “单节点/单文件 `--serial`、一般小集 `--workers 4`”. `stage-prompts.md:200` / `efficiency-model.md:174` also carry this convention (and exempt the full slots from worker flags).
  - Only `T051` (six modules, 6 modules small set) uses `--workers 4`. All other targeted commands omit every flag: `T011` runs 6 modules with no `--workers 4`; single-node/file or small-set checks `T018` (2 nodes), `T023` (4 nodes), `T028` (grammar module + 4 engine nodes), `T038` (1 module), `T044` (3 nodes), `T046` (3 nodes), `T048` (1 node), `T049` (4 nodes), `T052` (3 modules), `T058` (1 module), `T061` (1 test file) carry neither `--serial` nor `--workers 4`. `T001` (`--full`) correctly omits worker flags.
- **Description**: The task commands contradict the stated MUST invocation convention: without `--serial`/`--workers 4`, `run-tests.sh` uses its default parallel mode (`-n <effective> --dist load`, `scripts/bash/run-tests.sh:10-14`), not the prescribed single-node/file `--serial` or small-set `--workers 4` shape. This is a consistency defeat (performance/convention), not a functional blocker. (Same defect class as residue MEDIUM a3-F008.)
- **Recommendation**: Append `--serial` to single-node/single-file invocations and `--workers 4` to multi-file small-set invocations (notably `T011`, `T052`) across the listed task rows, matching FR-017/C-49/tasks § Format.

### r2-a3-F006

- **Severity**: MEDIUM
- **Location**: `requirements.md:205` (FR-015); `plan.md:230-340` § Fact Impact Sweep (F-1…F-9 only; F-4 at `plan.md:277`, F-5 at `plan.md:288`); `feature-ref.md:12`; `plan.md:353` (EP-007); actual measurement `test-evidence/fact-impact-sweep.txt:301-319` (`## Additional 16 wiring-source measurement (outside tests/; read-only)`)
- **Evidence**:
  - FR-015: “16 个既有接线源…凡出现旧规范形态字面量…或锚点描述的指针句 MUST 同步…；若只引用 owner 路径与「路径 + Git 版本」抽象概念则无需改动，**plan 的 Fact Impact Sweep MUST 实测并列出两类集合（改动/未改动）**”.
  - `plan.md` § Fact Impact Sweep contains F-1…F-9 only, and its Scope line (`plan.md:235`) is `tests/` (`--include='*.py'`). There is no wiring-source sweep block or changed/unchanged two-set listing in plan.md.
  - The actual 16-source grep measurement exists only in `test-evidence/fact-impact-sweep.txt:301+` (16 pure pointer hits + 1 `efficiency-model.md` existing git-use line); `contracts/declaration-and-wiring.contract.md:30` (C-47) enumerates all 16 sources and records changed set = 0.
  - `feature-ref.md:12` cites “见 `plan.md` § Fact Impact Sweep F-4/F-5”; `plan.md:353` EP-007 cites “`test-evidence/fact-impact-sweep.txt` F-4/F-5（16 源 grep 命中 16 条纯指针…）”. But F-4 is `result_categories|RESULT_CATEGORIES` and F-5 is `contract.yaml` registration (`plan.md:277,288`); neither is the 16-source measurement.
- **Description**: FR-015’s required changed/unchanged two-set listing is not present in plan.md § Fact Impact Sweep, and the two pointers to it (feature-ref §1 and plan EP-007) mis-cite F-4/F-5 instead of the FIS “Additional 16 wiring-source measurement” section. The underlying measurement and adjudication exist (FIS + C-47 + T049), so this is a traceability/requirement-compliance gap rather than a missing measurement.
- **Recommendation**: Add a short wiring-source sweep record to `plan.md` § Fact Impact Sweep (e.g., F-10 “wiring sources”, scope outside `tests/`, 16 hits / 16 unchanged sources, changed set 0, one existing git-use line `efficiency-model.md:225` excluded) with pointer to `test-evidence/fact-impact-sweep.txt:301+`; fix `feature-ref.md:12` and `plan.md:353` EP-007 citations accordingly (retain F-5 for the `contract.yaml` registration claim).

### r2-a3-F007

- **Severity**: LOW
- **Location**: `feature-ref.md:107`
- **Evidence**: `feature-ref.md:107`: “归属结论：4 个共享交付根均由本特性…修改；**除 135 外无任何既有 spec 对这些文件主张 same-path 交付**——全部 20 条 `framework-map.md` same-path 历史行级声明（含 135 自身）与 12 条 nested-path 目录级声明…均已逐条裁决”. `overlap-plan.json` contains 35 entries: framework-map.md same-path = 20 specs, of which 19 are non-135 (`048, 073, 078, 084, 089, 095, 097, 100, 105, 107, 109, 110, 111, 112, 113, 120, 121, 132, 134`); only owner/fact/engine same-path claims are 135-only. The table row at `feature-ref.md:105` correctly states “same-path 20（…/135）”.
- **Description**: The conclusion sentence is overbroad and contradicts its own table/JSON: existing specs other than 135 do claim same-path delivery of `shared/definitions/framework-map.md` (row-level historical claims, all adjudicated in the table). No silent overlap exists; only the summary wording is wrong.
- **Recommendation**: Qualify the sentence: “除 135 外无任何既有 spec 对 owner/fact/engine 三文件主张 same-path 交付；`framework-map.md` 另有 19 个既有 spec 的 same-path 历史行级声明（连同 135 共 20 条），所有权归各自特性、均已逐条裁决”.

### r2-a3-F008

- **Severity**: LOW
- **Location**: `test-evidence/tasks-gates.txt:19`; `test-evidence/tasks.jsonl:1`; `test-evidence/pre-analyze-tasks.txt:2`; compare current `tasks.md` (421 lines / 61 rows) and `test-evidence/repair-r1-gates.txt:69,74`
- **Evidence**:
  - `tasks-gates.txt:19`: `{"mode": "tasks", … "measured": {"fr_count": 22, "task_count": 60, …}}`.
  - `tasks.jsonl:1` `evidence_ptr`: “validate-tasks PASS … **60 task rows**; decomposition-check … **task=60**; pre-analyze-check … **tasks=60** … **files=11**”.
  - `pre-analyze-tasks.txt:2`: summary `"tasks": 60, "clauses": 52, "files": 11`; advisory lines `tasks.md` line 190 / 265, while current tasks.md has the corresponding advisories at line 191 / 266 (`repair-r1-gates.txt:74`).
  - Current state: `tasks.md` = 421 lines, 61 task rows; `repair-r1-gates.txt:69,74`: `task_count=61`, `tasks=61`, `files=12`.
- **Description**: Repair-r1 renumbered tasks 60→61 and updated `tasks.md` (and the checklist), but the earlier tasks-stage evidence files still record the pre-repair counts/line numbers and are not marked superseded. The current gate readings are present in `repair-r1-gates.txt`, so this is record-freshness hygiene, not a current-state gate failure.
- **Recommendation**: Either regenerate/annotate the tasks-stage evidence files after the repair, or add an explicit supersession pointer in them (and in `tasks.jsonl` `evidence_ptr`) to `repair-r1-gates.txt` so conflicting counts cannot be read as current.

### r2-a3-F009

- **Severity**: LOW
- **Location**: `tasks.md:181` (T013); compare `contracts/declaration-and-wiring.contract.md:12` (C-38)
- **Evidence**: `tasks.md:181`: “remove `anchor_kinds` and removed categories (**no transfer tokens**)”; C-38: “`canonical_form_tokens` 键集 MUST 精确为 2 键：`scheme_prefix: "file://"` 与 `filepath_hash_separator: "@"`（**零转义闭集下无转义 token**）”.
- **Description**: “no transfer tokens” is unclear/ambiguous in context; the intended constraint appears to be “no escape tokens” (zero-escaping closed set has no escape token). As written it could be read as an unrelated prohibition.
- **Recommendation**: Reword to “(no escape tokens)” / “（无转义 token）”.

### r2-a3-F010

- **Severity**: LOW
- **Location**: `requirements.md:203` (FR-013); `contracts/declaration-and-wiring.contract.md:12` (C-38); `tasks.md:181` (T013)
- **Evidence**:
  - `requirements.md:203`: “…`filepath_hash_separator: "@"`（[[STR-005]]），零转义闭集下无转义 token；**`consumers` 列表同步更新**；…”
  - `contracts/declaration-and-wiring.contract.md:12` (C-38): “…`canonical_form_tokens` …（零转义闭集下无转义 token）；**`consumers` 同步保持 7 项既有消费者**；`former_carriers: []`。”
  - `tasks.md:181` (T013): “…**keep the 7 existing `consumers`** and `former_carriers: []`…”
- **Description**: FR-013 says the `consumers` list is “同步更新” (updated in sync), while C-38/T013 require keeping the 7 existing consumers unchanged. The difference is minor (the 7 paths remain the consumers), but the requirement wording invites an unnecessary edit.
- **Recommendation**: Align FR-013 wording with C-38/T013: “`consumers` 保持 7 项既有消费者并与更新后的交付面核对一致”.

---

## Summary

- **Counts**: CRITICAL 0 · HIGH 1 · MEDIUM 5 · LOW 4 · total 10.
- **HIGH list**: r2-a3-F001 — residual “fact startup equality assertion” wording in `tasks.md:239,263` and `feature-ref.md:23` conflicting with C-30/FR-013/T-005 single-source semantics.
- **Confirmed closed in this domain (repair-r1)**: full-width canonical term (a1-F002/a2-F002), text reflog `{`/`}` rejection (a2-F001), baseline slot task + unique spelling (a3-F001), RS-001…RS-003 joint_acceptance + ladder (a3-F002), close-out order candidate C → close-out B (a3-F003), mutation-drill target (a3-F005), close-out identity/rerun semantics (a3-F006). Value-domain conflict (a1-F001) is closed in requirements/contracts/plan/DoD-4/T033, with the residual wording captured as r2-a3-F001.
- **Zero-finding classes**: CRITICAL — none found. 52-clause `[green:]` claim uniqueness/coverage/monotonicity — zero findings. Plan-Derived Coverage (27 EAS + 6 affected pinned) — zero findings. Overlap 35-entry adjudication completeness (table/JSON match) — zero findings (only wording F007). Verbatim `**Input**` hash — zero findings. 135/136 read-only & registry status — zero findings. Coverage baseline/accounting — zero findings (stale historical task-count evidence captured separately as F008).
- **Acceptable design choices (not findings)**: T058’s executed smoke command carries `SPECKIT_PYTHON=…` while the recorded `smoke_command` omits it — the verification template explicitly allows recording the wrapper script path (`bash scripts/bash/run-tests.sh …`) with no leading assignment, and T058 states that rule; T059 pre-marks close-out task rows `[x]` before candidate tree C — required to satisfy `no_open_rows=true` for the candidate-tree closure check and disclosed by repair-r1; `coverage-baseline.txt` files 458 vs live scan 461 — baseline intentionally excludes 137’s 3 contracts (`excluding 137-file-spacetime-coordinate`).
