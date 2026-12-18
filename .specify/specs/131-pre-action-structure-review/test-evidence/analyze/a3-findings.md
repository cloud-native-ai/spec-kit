# analyze-a3 findings — 131-pre-action-structure-review (round 1)

- line `131-pre-action-structure-review` / run `r20261218T024027Z-131a` / package `analyze-a3`
- read domain (file-disjoint): `.specify/specs/131-pre-action-structure-review/contracts/` (4 files), `tasks.md`, `.specify/constitution.md`
- rubric owner: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- mode: strictly read-only; single unit — `requested=24`, `effective=1`, `effective_reason=single-unit`
- anomaly line: 未发现异常

## Severity summary

| severity | count |
|---|---|
| CRITICAL | 0 |
| HIGH | 0 |
| MEDIUM | 8 |
| LOW | 3 |

(HIGH/CRITICAL none → no validation wave needed at this layer; MEDIUM/LOW skip validation per `validation-and-report.md` §5.5.)

## Findings

### a3-F001 — MEDIUM — inconsistency
- id: a3-F001
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/131-pre-action-structure-review/tasks.md:126-169` (`### FR Coverage` / `### SC Coverage`) vs task-row footers `.specify/specs/131-pre-action-structure-review/tasks.md:218-337`
- statement: The two coverage tables (`Owning task(s)`) and the per-task `承载 FR-/SC-` footers are two enumerations of the same relation and disagree in both directions; a reader cannot tell which enumeration is authoritative for FR/SC traceability.
- evidence: Recomputable by parsing task rows for `承载 …` tokens and comparing with §FR Coverage / §SC Coverage (read-only script result): 20 of 25 FR rows diverge (footer-only entries, no table-only entries): e.g. FR-006 footer T003(:229),T017(:252) vs table T012,T016,T026; FR-019 footer T004(:230),T006(:232),T008(:234),T031(:330) vs table T005,T015,T018,T023,T024; FR-024 footer T011(:237),T035(:334),T036(:335) vs table T007,T010,T022,T034; FR-025 footer T004,T011,T032,T036,T038 vs table T014,T030,T034,T037; FR-001 footer T035 vs table T002,T037. All 10 SC rows diverge (both directions): e.g. SC-001 table-only T003,T012; SC-002 footer-only T009 vs table-only T004,T013; SC-004 footer-only T008 vs table-only T005,T018; SC-010 footer-only T037(:336),T038(:337) vs table-only T007.
- propagation_surface: `tasks.md` traceability → implement-stage review / clause-and-FR coverage accounting / SC evidence closure

### a3-F002 — MEDIUM — inconsistency (task-ordering contradiction)
- id: a3-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/131-pre-action-structure-review/tasks.md:303` (T024), `:315` (T025), `:232` (T006), `:309-322` (Phase 8)
- statement: T024 (`Verify US5 green`) runs `tests/contract/test_structure_review_readonly.py`, which per T006 asserts "source vs mirror same-fixture same-verdict"; the mirror `.specify/scripts/python/structure-review-check.py` is created only by T025, but T024 declares `[blockedBy: T023]` only and sits in Phase 7 before Phase 8's T025 — the DAG allows (and the phase order mandates) T024 to run before its required mirror exists.
- evidence: `sed -n '303p'` → `T024 [US5] [blockedBy: T023] ... run ... test_structure_review_judgement.py tests/contract/test_structure_review_readonly.py`; `sed -n '315p'` → `T025 [US6] [blockedBy: T023] Generate the four runtime mirrors with python3 scripts/python/sync-mirrors.py --write ...`; `grep -n 'source vs mirror same-fixture same-verdict' tasks.md` → line 232 (T006, in the readonly guard). T024's blockedBy set lacks T025; no other task creates the mirror.
- propagation_surface: implement execution order → T024 guard run outcome / C-06·C-21 verification green turn

### a3-F003 — MEDIUM — inconsistency (missing concrete dependency)
- id: a3-F003
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/131-pre-action-structure-review/tasks.md:330` (T031), `:331` (T032), `:173` (Format), `:353` (Phase Dependencies)
- statement: Phase 9 is declared to depend on completion of all stories (`:353` "Polish (Phase 9): 依赖全部故事完成后的终态"), and Format `:173` requires explicit dependencies to carry concrete `blockedBy` task ids, but T031 and T032 carry no `blockedBy` at all although both consume post-implementation artifacts (T031 executes quickstart S-2/S-3/S-4 commands that need the engine and mirrors; T032 refreshes checklist notes with "post-implementation gate readings").
- evidence: Script-parsed `blockedBy` sets: no-dep tasks = T001–T010, T031, T032; T031 text `:330` "[P] Quickstart rehearsal: execute ... quickstart.md ..."; T032 text `:331` "Refresh ... notes with post-implementation gate readings (validate-requirements status, five guard runs, mirror zero drift, clause accounting)"; T033/T034 in the same phase do carry `[blockedBy: ...]`.
- propagation_surface: implement execution order (scheduler may start T031/T032 before T015–T025 outcomes exist) → evidence files / checklist notes

### a3-F004 — MEDIUM — underspecification
- id: a3-F004
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/131-pre-action-structure-review/contracts/owner-and-declarations.contract.md:13` (C-02), `.specify/specs/131-pre-action-structure-review/contracts/reading-and-degree.contract.md:11` (C-14), `.specify/specs/131-pre-action-structure-review/contracts/engine-and-cli.contract.md:15,21` (C-10, C-13), `:13` (C-09)
- statement: Two declared `degradation_reasons` tokens — `record-missing` (position 6) and `record-unreadable` (position 7) — are never assigned by any clause; the engine behavior for a missing or unreadable `--record` file (the obvious input-error paths) is undefined, and C-10 says input-error `reason` is "degradation_reasons 中位置对应的 token（见 C-13）" while C-13 maps only fact-loading positions 0/1/2 (and literal-fact 1/2).
- evidence: Reproducible count over all 4 contracts: `grep -o record-missing contracts/*.md | wc -l` = 1, `record-unreadable` = 1, both only in C-02's `degradation_reasons` list; every other token has ≥3 occurrences across clauses. C-14 defines only `block-missing`/`block-unreadable` for dotted-path layers; C-20 assigns `input-missing` only to missing top-level triple keys; C-09 defines CLI rejection for missing `--record` argument (argparse exit 2) but not a non-existent/unparseable `--record` path.
- propagation_surface: engine implementation (`scripts/python/structure-review-check.py` input-error classification) → judgement guard fixtures/assertions

### a3-F005 — MEDIUM — inconsistency (exit-code taxonomy tension)
- id: a3-F005
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/131-pre-action-structure-review/contracts/engine-and-cli.contract.md:13` (C-09) vs `:15` (C-10)
- statement: C-10 defines exit 2 strictly as `decision=input-error` and states "退出码 MUST 与 `decision` 一一对应，绝不假绿"; C-09 mandates exit 2 for two CLI-usage rejections that "不触达判定" (missing `--record` via argparse; undeclared option via `guard_argv`) — for these exit 2 is produced with no `decision` / no reading at all (and, under `--json`, no JSON object). The same exit code carries two mutually different classifications with no stated carve-out.
- evidence: C-09 `:13`: "`--record PATH` 必填（缺失由 argparse 以退出 2 拒绝，绝不触达判定）… 未声明选项经 `guard_argv(...)` … 非零退出（退出 2），且不触达主动作与任何写点"; C-10 `:15`: "退出码 MUST 精确为三层：`0` = 判定通过…；`1` = 文档化检查失败…；`2` = 输入错误（`decision=input-error`）…退出码 MUST 与 `decision` 一一对应". T015 `tasks.md:250` repeats both without resolution.
- propagation_surface: engine CLI surface + judgement guard assertions (`tests/contract/test_structure_review_judgement.py` exit-code checks)

### a3-F006 — MEDIUM — ambiguity (self-contradicting literal rule)
- id: a3-F006
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/131-pre-action-structure-review/contracts/engine-and-cli.contract.md:11` (C-08)
- statement: The same clause forbids carrying "声明值字面量常量（不复制 … degradation token、unit 字段表、block 字段表）" and then allows as schema constants items that are exactly those literals: "块角色字段名与五必填集合（`class`, `units`, `graph_digest`, `degree_rationale`, `refusals`）", "unit 八角色与标量/列表角色划分", and `FALLBACK_FACTS_REASONS = ("facts-missing", "facts-unreadable", "facts-out-of-domain")` whose three members are exactly `degradation_reasons` positions 0–2. The guard task T004 must implement "no declared-value literals" as a negative scan (`tasks.md:230`) without a stated boundary distinguishing "字段表/角色" or "degradation token/fallback tuple".
- evidence: Extracted strings: `MUST NOT 携带声明值字面量常量`, `允许且仅允许协议/位置 schema 常量`, `FALLBACK_FACTS_REASONS = ("facts-missing", "facts-unreadable", "facts-out-of-domain")`, `块角色字段名与五必填集合（class, units, graph_digest, degree_rationale, refusals）` all in line 11; overlap with `structure_block.fields` nine names and `digest.unit_fields` eight roles in C-02 (`owner-and-declarations.contract.md:13`), and with degradation tokens 0–2 listed in the same C-02 line.
- propagation_surface: engine source constants (C-08) + declarations guard literal-scan assertions (`tests/contract/test_structure_review_declarations.py`)

### a3-F007 — MEDIUM — coverage-gap
- id: a3-F007
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/131-pre-action-structure-review/contracts/owner-and-declarations.contract.md:23` (C-07) vs `.specify/specs/131-pre-action-structure-review/tasks.md:336` (T037), `:229` (T003)
- statement: C-07 is claimed green only at T037 (implement stage), but C-07's named obligations include items no task performs or asserts: Feature 131 `Draft → Planned` stage marking, the `## Planned Delivery` two pointer rows (Expected artifact set pointer + Fact impact sweep pointer), candidate-feature rebind recheck (093/060/064/070/094/095/122, CL-08). T037 covers only implement-stage carriers (Status Tracking implement row / Key Changes / Last Updated, features.md 131 row, Total Features 124); T003 claims "assertions per … C-07" but enumerates no C-07-specific assertion. (C-07 itself says "状态 `Implemented` 及其后迁移不属本阶段".)
- evidence: `grep -nE 'Planned Delivery|Draft → Planned|CL-08|093/060' tasks.md` → 0 hits; T037 `:336` text lists only implement-stage carrier edits; T003 `:229` assertion enumeration has no lifecycle/Input-verbatim/Planned-Delivery item; C-21's responsibility list for `test_structure_review_owner.py` (`scenarios-and-guards.contract.md:11`) likewise has no C-07 item.
- propagation_surface: implement (T037 lifecycle sync / T003 guard content) → feature detail + index carrier state, C-07 green claim

### a3-F008 — MEDIUM — coverage-gap
- id: a3-F008
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/131-pre-action-structure-review/contracts/scenarios-and-guards.contract.md:17` (C-24) vs `.specify/specs/131-pre-action-structure-review/tasks.md:320` (T030), `:333` (T034), `:31` (GATE-1)
- statement: C-24 imposes two implement-stage obligations with no owning task/check: (a) "每个被编辑的 Markdown/YAML 制品可解析且无未展开占位符"; (b) "全量套件经唯一入口 `scripts/bash/run-tests.sh` 相对基线零新增失败名". T030 runs only scope classification + `validate-requirements.py` + `pre-analyze-check.py --stage plan/tasks`; T034 runs only a selected affected subset (five structure guards + `test_declaration_facts.py` + four related guards); GATE-1 is scoped to "Targeted + related guard suite", not the full suite.
- evidence: `grep -c '全量' tasks.md` = 0; `grep -c '占位符' tasks.md` = 0; C-24 `:17` contains both strings; T034 `:333` selected paths list is a subset; GATE-1 `:31` wording "Targeted + related guard suite has zero NEW failures".
- propagation_surface: implement scope-closure / regression evidence (`test-evidence/scope-closure.txt`, `affected-suite-run.txt`) and GATE-1 reading

### a3-F009 — LOW — ambiguity (cross-domain reference)
- id: a3-F009
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/131-pre-action-structure-review/tasks.md:252` (T017), `:290` (T022)
- statement: Verification bullets cite `class [[STR-001]]` (T017) and `class [[STR-004]]` (T022) with no definition of these identifiers anywhere in the read domain (contracts, tasks.md, constitution), and the double-bracket form matches the placeholder shape flagged by detection pass B. Cross-domain note: these may resolve to requirement/user-story IDs in `requirements.md` (not in a3's read domain — not judged here).
- evidence: `grep -n 'STR-00' contracts/*.md` → 0 hits; `grep -n 'STR-00' tasks.md` → only lines 252 and 290; no `STR-001`/`STR-004` definition in either file.
- propagation_surface: implement verification reading (T017/T022 expected class token) → guard assertions / evidence files

### a3-F010 — LOW — underspecification
- id: a3-F010
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/131-pre-action-structure-review/contracts/reading-and-degree.contract.md:19` (C-18), `:21` (C-19), `.specify/specs/131-pre-action-structure-review/tasks.md:277` (T020)
- statement: For non-mapping rows the error code is undefined: C-18 says `degree_rationale` rows and `refusals` rows "每行是映射，字段封闭为 {...}" but assigns codes only to extra keys (`block-field-unexpected`) and missing/non-text `unit_id` (`input-missing`), not to a row that is not a mapping at all; C-19's top-level `units` clause "每个条目须为映射且带非空 `unit_id`（否则 `input-missing`）" leaves non-mapping element vs missing `unit_id` code assignment open, and T020 mirrors it as undifferentiated "(`input-missing` / `input-out-of-domain`)".
- evidence: C-18 `:19` and C-19 `:21` quoted strings; line 21: "在场时必须为 list（否则 `input-out-of-domain`），每个条目须为映射且带非空 `unit_id`（否则 `input-missing`）"; T020 `:277`: "……(`input-missing` / `input-out-of-domain`)".
- propagation_surface: engine input-error classification + judgement guard fixtures/assertions

### a3-F011 — LOW — underspecification (check-reach blind spot)
- id: a3-F011
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/131-pre-action-structure-review/tasks.md:320` (T030)
- statement: T030 computes the scope-closure change set as "`git diff --name-only <baseline>..HEAD` union untracked via `git status --porcelain`". `git diff <baseline>..HEAD` covers only committed changes, and the text asks `git status --porcelain` only for untracked paths; a tracked file modified-but-uncommitted at T030 falls through both arms of the union (check reach < proposition "变更文件集 MUST 不含集外路径", C-24 `:17`).
- evidence: T030 `:320` command text; C-24 `:17` "变更文件集 MUST 不含该集合之外的路径（…绝不静默扩围）"; the union wording is "union untracked via `git status --porcelain`".
- propagation_surface: scope-closure check reading (`test-evidence/scope-closure.txt`) → C-24 verification

## Checked consistent (no finding raised)

- Contracts: exactly 24 clause IDs `C-01…C-24` across 4 files (owner 7 / engine 6 / reading 7 / scenarios 4), each defined once, no duplicates; all `contracts/<file>#C-NN` references in tasks.md and cross-clause `(见 C-NN)` references resolve.
- Contract internal traceability: each clause's `(FR-…; SC-…)` annotation matches its §可追溯性 row; each contract header `**FR 覆盖**` equals the union of its traceability rows; union of the 4 contract headers = FR-001…FR-025; union of SC annotations = SC-001…SC-010.
- `[green:]`: 24 claims, one per clause, no duplicate/missing; within each contract task-number order is monotonically increasing (owner T012/T013/T014/T026/T027/T028/T037 → C-01…C-07; engine T015×4/T018/T023 → C-08…C-13; reading T016×3/T018/T020×2/T023 → C-14…C-20; scenarios T010/T022/T029/T030 → C-21…C-24); Notes `:429` agrees.
- Tasks: 38 rows T001–T038 sequential and unique, all `[ ]`; all `[blockedBy:]` ids resolve to existing tasks; dependency graph acyclic (0 cycles); no-dep set = T001–T010, T031, T032 (the last two raised as a3-F003).
- Fixture arithmetic: C-21 roster 17 records + 5 mutations + 26 scenario files (11 cases ×2 + over-split 2 extra legs ×2) = 48; matches C-21, tasks Basis `:8`, Plan-Derived rows 27–74; Plan-Derived Coverage has 79 rows = 77 EAS members (13/61/1/2) + 1 affected pinned test + 1 evidence-sink class row, matching `:8` and premise block `:205-207`.
- Tests Mode ON (`:10`) + red-first T011 (`:237`) + GATE-5 (`:35`): T011 writes the five-key `## Red-run record — ` block re-checked by GATE-5's awk/grep predicates (one block ≥1, each of 5 keys exactly once inside a labeled block, nonzero exit/failing-count, non-empty command/evidence path) — consistent and mechanically decidable; GATE-3/4 commands are decidable; GATE-1/2 reference cross-domain owners by pointer.
- SC path table: SC-001…SC-007 `final`, SC-008…SC-010 `supporting`; consistent with DoD-6 (`:25`), T035 (`:334`), GATE-4 (`:34`).
- Constitution (`.specify/constitution.md`): no MUST conflict found for IV (tests authored T003–T010 before T012+, T011 red gate), VII (workflow gates; no `[~]` deferred rows; no status regression), IX (stdlib-only read-only engine, no new service), XIV (contracts declared design-source not second owner `owner-and-declarations.contract.md:5`; pinned literals in tests are a legitimate duplicate), XX (sole entry `scripts/bash/run-tests.sh`), XXI (engine CLI is a superset of read-only-script requirements), XXIII (no conflict in tasks), XXIV (no new command/skill surface), XXV (verbatim `**Input**` preserved via C-07/T002/T037), XXVI (temp output under `.specify/.tmp/` with cleanup in T006/T031).

## Cross-domain notes (pointer-only; NOT used as judgment basis)

- `plan.md`, `requirements.md`, `data-model.md`, `research.md`, `quickstart.md`, `feature-ref.md`, checklists and the registry carriers are outside a3's read domain; contract/task references to them (e.g., "requirements.md § Clarified Declared Value Domains", EAS 77 members, implement-entry baseline) were checked only for syntactic resolvability/consistency inside the read-domain files.
- `serial-reason.yaml` code membership (C-02), `effective-concurrency.yaml` literal read (C-08), `declaration_reader.py`/`script_interface_cli.py` APIs and `efficiency-model.md` owners were not read here.
- "派发简报 §1.1" (C-07 `:23`, T002 `:219`) has no repo path in the read domain; its existence/bytes are a cross-domain matter (requirements/flow record).
