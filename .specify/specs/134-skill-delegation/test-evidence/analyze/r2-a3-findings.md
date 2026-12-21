# analyze-a3 round 2 findings — line 134-skill-delegation / run r20261221T070615Z-134a

- package: `analyze-r2-a3` (round 2 full re-run, bounded read-only)
- read domain: `contracts/` (4 files, 60 clauses C-01…C-60) · `tasks.md` (91 rows T001–T091) · `coverage-baseline.txt` · `.specify/constitution.md` · `test-evidence/analyze/a3-findings.md`
- concurrency readings: `requested=24` · `effective=1` · `effective_reason=single-unit`
- write surface: this file only; no existing file modified.

## Verdict

- round-2 findings: 10 (CRITICAL 0 / HIGH 0 / MEDIUM 5 / LOW 5) — all carried over from round 1, new 0
- resolved since round 1: 3 (a3-F001, a3-F002, a3-F008)
- carried dispositions: 13 total — fixed 3 / deferred 10 / rejected 0
- residue (open MEDIUM/LOW): 10
- constitution conflicts: 0 (all 26 principles I–XXVI scanned)

## Rerun delta

### Resolved Since Last Run

- **a3-F001 (HIGH, inconsistency)** — closed by repair-r1. Evidence: `tasks.md:324` (T046) now reads `execution_context_verbs` (25-member closed list per C-40); `contracts/recursion-and-declaration.contract.md:29` (C-40) backticked closed list = 19 English + 6 Chinese = 25 tokens (recomputed: 25). Contract and task now agree; no other `24-member` occurrence in domain (`grep` = 0).
- **a3-F002 (HIGH, inconsistency)** — closed by repair-r1. Evidence: `contracts/postprocessing-and-delivery.contract.md:8` (C-46) now "指向安装态路径 `.specify/shared/definitions/skill-delegation-definitions.md`"; `:10` (C-48) adds "上述接入面技能内的 owner 文档指针使用安装态路径 …"; `:23` (C-55) notes surfaces guard uses install-state path; `tasks.md:328` (T050), `:319` (T041), `:229` (T006), `:344` (T060), `:393` (T087), `:22` (DoD-4) aligned. Remaining `shared/definitions/skill-delegation-definitions.md` occurrences are framework-source creation/mirror/registration contexts (C-01/C-05/C-07/C-10/C-54/C-57, T010/T040/T073/T084), not shipped client pointers.
- **a3-F008 (MEDIUM, inconsistency)** — closed by repair-r1 (carried disposition below). Evidence: `contracts/recursion-and-declaration.contract.md:13` (C-30) now declares the machine-readable truth source as fact `driver_loop_targets` (initial `sdd-loop-driver`; owner page meaning + pointer only) and "扩员须修订该 fact 并同步守卫"; `:20` (C-34), `tasks.md:299` (T034), `:23` (DoD-5) consistent.

### New Since Last Run

- None (0). repair-r1 changes inside the read domain re-read: `tasks.md` lines 22/217/229/299/324/328/344/391–393/504; `contracts/` C-12, C-30, C-34, C-46, C-48, C-55, C-58. No new inconsistency, ambiguity, gap or constitution conflict introduced.

## Round-2 findings (all carried over; no new)

### a3-R2-F001 (carried_from: a3-F003)
- severity: MEDIUM
- category: duplication
- propagation_surface: contracts → tasks T073/T085/T086 and guard assertions (drift risk between parallel restatements)
- artifact: `.specify/specs/134-skill-delegation/contracts/owner-and-boundaries.contract.md:23` (C-10), `:25` (C-12) · `contracts/postprocessing-and-delivery.contract.md:22` (C-54), `:26` (C-58), `:27` (C-59)
- statement: same closed-set facts remain restated across contract clauses: (a) C-10/C-59 protect engine "schema、取值域、存储布局、阈值或去重键" while C-54 keeps only "schema 与取值域"; (b) C-12 and C-58 still both restate the scope-closure baseline referent, comparison unit, EAS snapshot and dirty-file baseline. repair-r1 converted both into SC-010 projections and named SC-010 owner (partial reduction), but two parallel restatements remain.
- evidence: C-10 literal "schema、取值域、存储布局、阈值或去重键"; C-54 literal "schema 与取值域"; C-59 literal "schema/取值域/存储布局/阈值/去重键". C-12 ②/③ and C-58 both contain `8dd79206e5d987b89496f2b2e22330daf2b7f5a6`, `git diff --name-only …` ∪ `git ls-files --others --exclude-standard`, `test-evidence/eas-snapshot-896b3f05d.txt`, `test-evidence/dirty-file-baseline.txt`.
- recommendation: keep one owner per fact (C-10 for engine protection keys; SC-010 for scope closure as already declared) and make C-54/C-58/C-12 pure path pointers, or align enumerations exactly and state once.

### a3-R2-F002 (carried_from: a3-F004)
- severity: MEDIUM
- category: ambiguity
- propagation_surface: owner doc "后处理归属" → tasks T067/T068/T069 and integration guard `test_per_unit_records_share_run_id_and_distinct_unit_ids`
- artifact: `.specify/specs/134-skill-delegation/contracts/forms-and-contracts.contract.md:25` (C-24) · `contracts/postprocessing-and-delivery.contract.md:14` (C-49), `:16` (C-51) · `tasks.md:362` (T067), `:364` (T069)
- statement: C-24 and C-49 invoke the "四单元先例" (four-unit precedent) while enumerating only three identity forms (`/speckit.<cmd>`, `skill:<name>`, `custom:<owner>/<name>`); C-51 separately gives Exec Quant four unit types (`command` / `skill` / `custom-unit` / `agent`). The identity form of the `agent` unit is never stated, so the accounting-identity map the guard must pin is not fully determinate.
- evidence: C-24 literal "四单元先例一致（命令 `/speckit.<cmd>`、技能 `skill:<name>`、自定义 `custom:<owner>/<name>`）" (3 forms); C-49 same 3 forms + "`templates/commands/review.md` 四单元先例"; C-51 "Exec Quant 沿用既有 `command` / `skill` / `custom-unit` / `agent` 值域"; T067/T069 repeat the 3-form / 4-type pairing.
- recommendation: name the four precedent units and the identity form for each (including `agent`), or narrow the claim and explain the fourth unit type.

### a3-R2-F003 (carried_from: a3-F005)
- severity: MEDIUM
- category: coverage-gap
- propagation_surface: implementation/verification of `scripts/python/skill-delegation-check.py` (C-36/C-37 branches shipped untested) and fresh-init client surface
- artifact: `.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:25` (C-36), `:26` (C-37) · `contracts/postprocessing-and-delivery.contract.md:23` (C-55) · `tasks.md:228` (T005), `:320` (T042), `:349` (T065), `:389` (T083), `:390` (T084)
- statement: C-36 defines three tree-mode branches (`framework-source` / `client-install` / exit 2 `owner-unavailable` stderr) and C-37 makes "树模式不可判定" an exit-2 input error, but C-55's 12-function validator inventory (T005) has no fixture for `client-install` mode or the undeterminable-tree exit-2 branch. No task exercises a freshly initialized client tree: T065/T083 only `cmp` mirrors, T084 only checks client-neutrality, T042 only describes implementing tree-mode detection.
- evidence: `grep -n "client-install" tasks.md contracts/*.md` → contracts recursion-and-declaration.contract.md:25,26 and tasks.md:320 only. C-55 validator inventory names `test_checker_repo_tree_pass_and_exit_zero`, `test_checker_missing_and_malformed_fact_exit_two` — no client-install / undeterminable-tree function.
- recommendation: add a named guard/fixture for `client-install` tree mode and for tree-mode-undeterminable exit 2 (no pass envelope, stderr diagnostic), and add a task running the checker against a freshly initialized `.specify/skills` tree or equivalent temporary client-install tree.

### a3-R2-F004 (carried_from: a3-F006)
- severity: MEDIUM
- category: coverage-gap
- propagation_surface: validator guard `test_audit_exclusions_a_to_g_never_flag` → undeclared-reference audit behavior (C-39/C-41)
- artifact: `.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:30` (C-41), `:33` (C-44) · `contracts/postprocessing-and-delivery.contract.md:23` (C-55) · `tasks.md:228` (T005)
- statement: C-41 defines five `audit_exclusion_markers` groups (`pointer`, `handoff`, `runner`, `inbound`, `negation`), but C-44 requires exclusion fixtures only for "(a)…(g) 每类各一" and the pinned guard is `test_audit_exclusions_a_to_g_never_flag`. The `inbound` (passive/incoming sentences) and `negation` groups are mandated in fact/clause but have no required fixture or named guard; deleting either can still pass the specified guard set with false positives.
- evidence: C-41 literal "另排除被动/入向句（命中 `inbound` 组…）与否定句（命中 `negation` 组…）"; C-44 literal "并对 (a)…(g) 每类各一排除夹具断言零 finding"; C-55 and T005 list only `test_audit_exclusions_a_to_g_never_flag`.
- recommendation: extend C-44 and the validator guard scope to require one zero-finding fixture per each of the five groups, explicitly covering `inbound` and `negation`.

### a3-R2-F005 (carried_from: a3-F007)
- severity: MEDIUM
- category: inconsistency
- propagation_surface: implement setup step T003 → `requirements.md` `**Input**` line / SC-010 containment claim
- artifact: `.specify/specs/134-skill-delegation/contracts/owner-and-boundaries.contract.md:25` (C-12) · `tasks.md:217` (T003), `:393` (T087)
- statement: C-12 ① still unconditionally says "本 plan 与实现阶段不改写该行" for the `**Input**` line, while T003 still authorizes the opposite on failure — "requirements.md stays read-only unless the comparison fails, in which case repair only the `**Input**` quote in place". The same object gets mutually exclusive criteria on the failure path. repair-r1 moved C-12's "推翻条件" to a SC-010 pointer but left the "不改写该行" prohibition and T003's repair branch.
- evidence: C-12 literal "本 plan 与实现阶段不改写该行" and "不变量与推翻条件按 SC-010"; T003 literal "requirements.md stays read-only unless the comparison fails, in which case repair only the `**Input**` quote in place"; T087 only re-verifies.
- recommendation: pick one failure-path rule — fail-closed per C-12/SC-010 (T003/T087 verify and record only) or an explicit authorized correction in C-12 — and align T003/T087.

### a3-R2-F006 (carried_from: a3-F009)
- severity: LOW
- category: inconsistency
- propagation_surface: evidence-path literals in C-56 / tasks T003, T087
- artifact: `.specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md:24` (C-56) · `tasks.md:217` (T003), `:393` (T087)
- statement: C-56 writes the evidence directory as `test_evidence/` (`（\`test_evidence/\` 留证）` and `test_evidence/verbatim-check.txt`) while tasks.md (42 occurrences) and the other contracts use `test-evidence/`.
- evidence: `grep -o "test_evidence/" contracts/*.md | sort | uniq -c` → 2 hits, both postprocessing-and-delivery.contract.md:24; `grep -o "test-evidence/" tasks.md | wc -l` → 42; T003/T087 write `.specify/specs/134-skill-delegation/test-evidence/verbatim-check.txt`.
- recommendation: correct the two C-56 literals to `test-evidence/`.

### a3-R2-F007 (carried_from: a3-F010)
- severity: LOW
- category: inconsistency
- propagation_surface: implement gate execution (T089/T091 reading GATE-3…GATE-6)
- artifact: `.specify/specs/134-skill-delegation/tasks.md:32,34,35,406,495,515,516,517,518`
- statement: GATE-1 and GATE-2 sit under `## Completion Gate` (lines 32–35); GATE-3…GATE-6 sit at the file tail after `## Notes` (lines 515–518, preceded by blank lines 507–514) with no heading and outside that section, while T091 (line 406) instructs running "GATE-1…GATE-6 check commands from this file's § Completion Gate".
- evidence: `grep -nE "^(## |\- GATE-[0-9]+:)" tasks.md` → GATE-3..GATE-6 only at 515–518 after `## Notes` at 495; T091 literal "from this file's § Completion Gate".
- recommendation: move GATE-3…GATE-6 into the `## Completion Gate` section, or change T091's reference to the file tail.

### a3-R2-F008 (carried_from: a3-F011)
- severity: LOW
- category: ambiguity
- propagation_surface: checker CLI (`scripts/python/skill-delegation-check.py`) behavior + validator guard `test_checker_help_version_and_unknown_option`
- artifact: `.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:25` (C-36), `:31` (C-42) · `tasks.md:228` (T005), `:320` (T042)
- statement: C-36 says `--action check` is the only action and that an omitted or non-`check` value follows "argparse 约定". Argparse convention does not decide whether an omitted `--action` defaults to `check` (option not required) or exits 2 (required / choices enforced); the pinned guard `test_checker_help_version_and_unknown_option` covers only unknown options.
- evidence: C-36 literal "动作面 `--action check`（唯一动作；缺省或非 `check` 取值按 argparse 约定）"; C-42 addresses undeclared options only; T042 repeats single action `--action check` with no default/required statement.
- recommendation: state explicitly whether `--action` is required (omitted → exit 2) or defaults to `check`, and add the case to the CLI guard function.

### a3-R2-F009 (carried_from: a3-F012)
- severity: LOW
- category: inconsistency
- propagation_surface: completion evidence in `verification.md` vs `test-evidence/mutation-drills.txt`
- artifact: `.specify/specs/134-skill-delegation/tasks.md:27` (DoD-9), `:387` (T081), `:404` (T089)
- statement: DoD-9 requires `verification.md` itself to contain a "mutation drill 记录"; T081 records mutation drills only in `.specify/specs/134-skill-delegation/test-evidence/mutation-drills.txt`, and T089 (the task that closes `verification.md`) writes SC blocks and the smoke record but not a mutation-drill record. No task writes that record into `verification.md`.
- evidence: DoD-9 literal "并含三键 smoke 记录、GATE-5 红跑记录块与 mutation drill 记录"; T081 literal "record commands, red outputs and restore proof in `.specify/specs/134-skill-delegation/test-evidence/mutation-drills.txt`"; T089 lists only SC-001…SC-010 blocks plus smoke record.
- recommendation: add the mutation-drill record (or a dated pointer line) to T089's `verification.md` close-out, or relax DoD-9 to point at `test-evidence/mutation-drills.txt`.

### a3-R2-F010 (carried_from: a3-F013)
- severity: LOW
- category: underspecification
- propagation_surface: frozen baseline header (evidence pointer only; nothing downstream consumes it)
- artifact: `.specify/specs/134-skill-delegation/coverage-baseline.txt:2` · `tasks.md:215` (T001), `:231` (T008), `:403` (T088)
- statement: the frozen baseline header names `per-form counts: notes/clause-form-census.md`, but `notes/` does not exist at tasks stage and no task creates `notes/clause-form-census.md` (T001 creates `notes/pre-change-measurements.md`; T008 adds `notes/red-first-evidence.md`; T088 adds `notes/quickstart-run.md`).
- evidence: `test -e .specify/specs/134-skill-delegation/notes/clause-form-census.md` → absent (`notes/` absent); `grep -rn "clause-form-census" tasks.md contracts/ coverage-baseline.txt` → coverage-baseline.txt:2 only.
- recommendation: add an owning task to produce `notes/clause-form-census.md`, or correct the baseline header pointer if it is generator boilerplate.

## Carried dispositions (round-1 a3 findings, all 13)

| round-1 id | severity | status | disposition | reason / evidence |
|---|---|---|---|---|
| a3-F001 | HIGH | closed | fixed | T046 (`tasks.md:324`) now "25-member closed list per C-40"; C-40 (`recursion-and-declaration.contract.md:29`) has 25 tokens (19 EN + 6 ZH). |
| a3-F002 | HIGH | closed | fixed | C-46 (`postprocessing-and-delivery.contract.md:8`), C-48 (`:10`), C-55 (`:23`) now install-state path `.specify/shared/definitions/skill-delegation-definitions.md`; T050/T041/T006/T060/T087/DoD-4 aligned. |
| a3-F003 | MEDIUM | open | deferred | C-54 remains narrower ("schema 与取值域") than C-10/C-59; C-12 and C-58 still restate scope-closure baseline/unit/EAS snapshot/dirty-file baseline (partial repair). See a3-R2-F001. |
| a3-F004 | MEDIUM | open | deferred | 3 identity forms vs 4 unit types; `agent` identity form unstated. Unchanged. See a3-R2-F002. |
| a3-F005 | MEDIUM | open | deferred | No client-install / tree-mode-undeterminable exit-2 fixture, no fresh-init task. Unchanged. See a3-R2-F003. |
| a3-F006 | MEDIUM | open | deferred | C-44 "(a)…(g)" fixture set vs C-41 five groups; no inbound/negation fixture function. Unchanged. See a3-R2-F004. |
| a3-F007 | MEDIUM | open | deferred | repair-r1 moved C-12 "推翻条件" to SC-010 pointer, but C-12 ① "不改写该行" vs T003 repair-in-place remains. See a3-R2-F005. |
| a3-F008 | MEDIUM | closed | fixed | C-30 (`recursion-and-declaration.contract.md:13`) now names fact `driver_loop_targets` as machine truth source and expansion duty; C-34/T034/DoD-5 consistent. |
| a3-F009 | LOW | open | deferred | C-56 (`postprocessing-and-delivery.contract.md:24`) still uses `test_evidence/` twice. Unchanged. See a3-R2-F006. |
| a3-F010 | LOW | open | deferred | GATE-3…GATE-6 still at tail (515–518) after `## Notes` (495); T091 cites § Completion Gate. Unchanged. See a3-R2-F007. |
| a3-F011 | LOW | open | deferred | C-36 `--action` omitted behavior still undecided by argparse pointer. Unchanged. See a3-R2-F008. |
| a3-F012 | LOW | open | deferred | DoD-9 requires mutation-drill record in `verification.md`; T081 writes only mutation-drills.txt; T089 omits it. Unchanged. See a3-R2-F009. |
| a3-F013 | LOW | open | deferred | Baseline header names absent `notes/clause-form-census.md`; no task produces it. Unchanged. See a3-R2-F010. |

Counts: fixed 3 / deferred 10 / rejected 0.

## Residue rows (round-1 open MEDIUM/LOW — gate input)

| id | carried_from | severity | status | disposition |
|---|---|---|---|---|
| a3-R2-F001 | a3-F003 | MEDIUM | open | deferred |
| a3-R2-F002 | a3-F004 | MEDIUM | open | deferred |
| a3-R2-F003 | a3-F005 | MEDIUM | open | deferred |
| a3-R2-F004 | a3-F006 | MEDIUM | open | deferred |
| a3-R2-F005 | a3-F007 | MEDIUM | open | deferred |
| a3-R2-F006 | a3-F009 | LOW | open | deferred |
| a3-R2-F007 | a3-F010 | LOW | open | deferred |
| a3-R2-F008 | a3-F011 | LOW | open | deferred |
| a3-R2-F009 | a3-F012 | LOW | open | deferred |
| a3-R2-F010 | a3-F013 | LOW | open | deferred |

Residue count: 10 (MEDIUM 5 / LOW 5).

## Checks run (all inside read domain)

- Contract integrity: 60 clauses C-01…C-60 contiguous and unique; all in `- **C-NN**: …` (md-bold-closed) form; per-file counts 12/12/15/21 match title ranges (C-01…C-12, C-13…C-24, C-25…C-45, C-46…C-60); STR-001…STR-015 all referenced, none out of range; FR-001…FR-034 and SC-001…SC-010 all referenced and all carried by tasks (34/34, 10/10).
- tasks.md graph: 91 rows T001–T091 contiguous, no duplicates; `[USn]` only in story phases (78 rows; Setup/Foundational/Polish untagged); every `[blockedBy:]` resolves to an earlier existing task; `[P]` sets (T001–T003, T004–T007, T051–T058, T060–T062, T074–T079, sole T088) touch disjoint files; every row carries `承载`.
- Green claims: 60 tags, each clause claimed exactly once, contract-file match correct, claim sequence monotonic in document order (DoD-8); 60/60 clauses claimed.
- Tests Mode ON / red-run / GATE-5: stated at `tasks.md:11`; T004–T007 precede T008 red run; T010+ blockedBy T008; T008 writes five-key `## Red-run record — ` block; GATE-5 awk and (B)–(E) checks well-formed.
- Guards / drills / pinned re-pins: C-55 inventory 11+12+4+4 = 31 functions all present in T004–T007 and counted by T080; 2 mutation drills match C-55 ↔ T081; 6 pinned files in C-56 map 1:1 to T074–T079; coverage table 76 rows = 69 expected-artifact + 7 affected-pinned-test, numbering contiguous.
- repair-r1 linkage: T046 25-member ↔ C-40 (25 tokens); install-state path in C-46/C-48/C-55/T006/T041/T050/T060/T087/DoD-4; scope-closure comparison unit `git diff --name-only 8dd79206…` ∪ `git ls-files --others --exclude-standard` identical in C-12/C-58/T085 with SC-010 named owner; `eas-snapshot-896b3f05d.txt` named in C-12/C-58/T085; referenced snapshots (`verbatim-check.txt`, `eas-snapshot-896b3f05d.txt`, `dirty-file-baseline.txt`) exist and are git-tracked.
- coverage-baseline.txt: header excludes 134-skill-delegation; base-sha `5e2d87eb3bfa` matches tasks premise HEAD `5e2d87eb3bfab124acd219027c2de91df4bf2d4d`; 785 unique body entries; `LC_ALL=C` sorted; zero 134 entries → consistent with 60/60 claimed.
- Constitution: all 26 principles I–XXVI scanned; 0 confirmed conflicts. Notes: IV red-first preserved (T004–T008); XIV F003 restatement risk not a confirmed violation of the three-duplicate rule; XIX/XXI install-state pointer aligned (a3-F002 closed); XXV commission-fidelity window/SHA pinned in C-12/T003/T087; XXVI gitignore two checkpoints in Format + GATE-6.
- Naming/numbering: C-01…C-60, T001–T091, FR-001…FR-034, SC-001…SC-010, STR-001…STR-015 all in range and mutually consistent across contracts and tasks.

## Cross-domain notes (not used as determination basis)

- `requirements.md`, `plan.md`, `data-model.md`, `quickstart.md`, `checklists/`, feature registry and evidence snapshot contents were not read. FR/SC literal definitions, data-model E-01…E-13 / I-01…I-14 / V-01…V-20 references, EAS 69-member membership, pinned-test file line numbers and the `list_sha256` value are taken as stated in tasks.md/contracts.
- Carried observation: C-55 refers to "quickstart S-2…S-10" while T088 (`tasks.md:403`) / coverage row 8 refer to "S-2…S-11" (reconcile against `quickstart.md` at spec-chain scope; same out-of-scope note as round 1).
