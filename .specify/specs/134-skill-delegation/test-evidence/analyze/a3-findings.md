# analyze-a3 findings — line 134-skill-delegation / run r20261221T070615Z-134a

- package: `analyze-a3` (round 1, bounded read-only)
- read domain: `contracts/` (4 files, 60 clauses C-01…C-60) · `tasks.md` (91 rows T001–T091) · `coverage-baseline.txt` · `.specify/constitution.md`
- focus: clause integrity/determinability, contract↔FR/SC alignment, task graph (green claim / blockedBy / [P] / phase order / Tests Mode ON / red-run & GATE-5 / pinned re-pins / guards & mutation drills / mirror & fresh-init), coverage alignment, coverage-baseline freeze consistency, constitution (all 26 principles), cross-artifact naming/numbering (STR-001…STR-015, C-01…C-60, FR/SC refs)

## Verdict

- findings: 13 (CRITICAL 0 / HIGH 2 / MEDIUM 6 / LOW 5)
- constitution conflicts confirmed: 0 (all 26 principles scanned; see "Constitution alignment")
- no file outside the declared write surface was modified.

## Findings

### a3-F001
- severity: HIGH
- category: inconsistency
- propagation_surface: tasks → implementation (`skill-delegation.yaml` fact content + validator guard exact-count assertions)
- artifact: `.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:29` (C-40) · `.specify/specs/134-skill-delegation/tasks.md:324` (T046)
- statement: C-40 pins `execution_context_verbs` as a closed 25-member list; T046 instructs creating the fact with a "24-member closed list per C-40". The numeric count contradicts the owner clause.
- evidence: C-40 backticked token list = `delegate, delegates, delegated, delegation, invoke, invokes, invoked, dispatch, dispatches, dispatched, apply, applies, applied, call, calls, called, execute, executes, executed` (19) + `委派, 委托, 调用, 派发, 驱动, 执行` (6) = 25. `re.findall(r'`([^`]+)`', inner)` over the `execution_context_verbs` parenthetical returns 25 tokens; T046 literal reads `(24-member closed list per C-40)`.
- recommendation: fix T046 to 25 (C-40 is the value owner); if the intended list is 24, amend C-40 explicitly and re-check the shared-string/requirements side, but do not leave the contract and task disagreeing.

### a3-F002
- severity: HIGH
- category: inconsistency
- propagation_surface: shipped `templates/skills-template.md` + `scripts/bash/create-new-skill.sh` → downstream client projects (pointer resolves to a nonexistent path in install state)
- artifact: `.specify/specs/134-skill-delegation/contracts/owner-and-boundaries.contract.md:18` (C-08) · `.specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md:8` (C-46) · `.specify/specs/134-skill-delegation/tasks.md:328` (T050) · `.specify/specs/134-skill-delegation/tasks.md:319` (T041)
- statement: C-08 requires shipped `templates/skills.md` to write the owner-doc pointer with the install-state path `.specify/shared/definitions/skill-delegation-definitions.md`; C-46/T050 require shipped `templates/skills-template.md` and `scripts/bash/create-new-skill.sh` to point at the framework-source path `shared/definitions/skill-delegation-definitions.md`. Two shipped pointer surfaces in the same feature use incompatible path conventions; in a client install only `.specify/shared/…` exists.
- evidence: C-08 literal "且以安装态路径 `.specify/shared/definitions/skill-delegation-definitions.md` 书写"; C-46 literal "并指向 `shared/definitions/skill-delegation-definitions.md`"; T050 literal "pointing at `shared/definitions/skill-delegation-definitions.md`"; T041 literal "using install-state path `.specify/shared/definitions/skill-delegation-definitions.md`". Constitution Principles XIX and XXI both record that the framework source copy MUST NOT be the path a downstream project is told to open (their install-state path convention).
- recommendation: decide one path convention for shipped pointers (normally install-state `.specify/shared/definitions/skill-delegation-definitions.md`) and align C-46, T050 and both guard expectations (`test_template_and_scaffold_default_no_declaration`, `test_authoring_and_runtime_integration_pointers`).

### a3-F003
- severity: MEDIUM
- category: duplication
- propagation_surface: contracts → tasks T073/T085/T086 and guard assertions (drift risk between parallel restatements)
- artifact: `.specify/specs/134-skill-delegation/contracts/owner-and-boundaries.contract.md:23,25` (C-10, C-12) · `.specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md:22,26,27` (C-54, C-58, C-59)
- statement: the same closed-set facts are restated in multiple contract files: (a) C-10 / C-54 / C-59 all restate the reuse-first landing set and the engine non-modification list, and C-54 is already narrower — it names only "schema 与取值域" and drops "存储布局、阈值或去重键" that C-10 and C-59 keep; (b) C-12 and C-58 both restate the SC-010 five-element containment claim, with C-58 self-declared "复述为可判定条款" and abbreviating C-12's explicit `规格子树证据类` enumeration to a shorthand. Any future edit to one copy can diverge from the other.
- evidence: diff C-10 "schema、取值域、存储布局、阈值或去重键" vs C-54 "schema 与取值域" vs C-59 "schema/取值域/存储布局/阈值/去重键"; C-12 enumerates `.specify/specs/134-skill-delegation/` `test-evidence/`、`notes/`、`checklists/`、`checkpoints/`、`journal.md`、`verification.md`、`coverage-baseline.txt`、`requirements.md` while C-58 lists only the class names. Constitution Principle XIV allows only three legitimate duplicates (regenerated mirror, test pin, dated record); these are authored contract clauses.
- recommendation: keep one owner per fact (C-10 for the landing closed set, C-12 for scope closure) and turn C-54/C-58/C-59 restatements into path-clause pointers, or align the enumerations exactly and state them once.

### a3-F004
- severity: MEDIUM
- category: ambiguity
- propagation_surface: owner doc "后处理归属" section → tasks T067/T068 and integration guard `test_per_unit_records_share_run_id_and_distinct_unit_ids`
- artifact: `.specify/specs/134-skill-delegation/contracts/forms-and-contracts.contract.md:25` (C-24) · `.specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md:14,16` (C-49, C-51) · `.specify/specs/134-skill-delegation/tasks.md:362,364` (T067, T069)
- statement: C-24 and C-49 invoke a "四单元先例" (four-unit precedent) while enumerating only three unit identity forms (`/speckit.<cmd>`, `skill:<name>`, `custom:<owner>/<name>`). C-51 separately gives Exec Quant four existing unit types (`command` / `skill` / `custom-unit` / `agent`). The identity form of the fourth unit (`agent`) is never stated, so the accounting-identity mapping the guard must pin is not fully determinate.
- evidence: C-24 literal "四单元先例一致（命令 `/speckit.<cmd>`、技能 `skill:<name>`、自定义 `custom:<owner>/<name>`）" (3 forms); C-49 literal "身份形式沿用既有：命令 `/speckit.<cmd>`、技能 `skill:<name>`（内联与隔离同身份）、自定义 `custom:<owner>/<name>`" (3 forms) and "`templates/commands/review.md` 四单元先例"; C-51 literal "Exec Quant 沿用既有 `command` / `skill` / `custom-unit` / `agent` 值域"; T067/T069 repeat the 3-form list alongside the 4-type list.
- recommendation: name the four units of the precedent and state the identity form for each (including the `agent` unit type), or narrow the claim to three forms and explain the fourth unit type.

### a3-F005
- severity: MEDIUM
- category: coverage-gap
- propagation_surface: implementation/verification of `scripts/python/skill-delegation-check.py` (C-36/C-37 branches shipped untested) and fresh-init client surface
- artifact: `.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:25,26` (C-36, C-37) · `.specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md:23` (C-55) · `.specify/specs/134-skill-delegation/tasks.md:228,320,349,389,390` (T005, T042, T065, T083, T084)
- statement: C-36 defines three tree-mode branches (`framework-source` → `client-install` → exit 2 with `owner-unavailable` on stderr) and C-37 makes "树模式不可判定" an exit-2 input error, but no named guard function in C-55's inventory (T005) exercises `client-install` mode or the undeterminable-tree exit-2 branch (`test_checker_repo_tree_pass_and_exit_zero` covers the repo tree; `test_checker_missing_and_malformed_fact_exit_two` names only missing/malformed fact). No task exercises a freshly initialized client tree: the mirror tasks (T065, T083) only `cmp` source↔mirror, and T084 only checks client-neutrality; T042 only describes implementing tree-mode detection.
- evidence: C-55 inventory has 12 validator functions, none naming `client-install` or tree-mode-undeterminable (full name list at postprocessing-and-delivery.contract.md:23); `grep -n "client-install" tasks.md` matches only T042 (line 320) and nothing in T005/T059/T080/T088/T089; C-36/C-37 literals at recursion-and-declaration.contract.md:25–26.
- recommendation: add a named guard/fixture for `client-install` tree mode and for tree-mode-undeterminable exit 2 (no `pass` envelope, stderr diagnostic), and add a task that runs the checker against a freshly initialized `.specify/skills` tree (or an equivalent temporary client-install tree).

### a3-F006
- severity: MEDIUM
- category: coverage-gap
- propagation_surface: validator guard `test_audit_exclusions_a_to_g_never_flag` → undeclared-reference audit behavior (C-39/C-41)
- artifact: `.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:30,33` (C-41, C-44) · `.specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md:23` (C-55) · `.specify/specs/134-skill-delegation/tasks.md:228` (T005)
- statement: C-41 defines five `audit_exclusion_markers` groups (`pointer`, `handoff`, `runner`, `inbound`, `negation`), but C-44 requires exclusion fixtures only for "(a)…(g) 每类各一" and the pinned guard function is named `test_audit_exclusions_a_to_g_never_flag`. The `inbound` (passive/incoming sentences) and `negation` groups are mandated in the fact and clause but have no required fixture or named guard; deleting either group can pass the specified guard set while producing false positives.
- evidence: C-41 literal "另排除被动/入向句（命中 `inbound` 组…）与否定句（命中 `negation` 组…）"; C-44 literal "并对 (a)…(g) 每类各一排除夹具断言零 finding"; C-55 inventory contains only `test_audit_exclusions_a_to_g_never_flag`; T045 (tasks.md:323) requires implementing all five groups but T005 lists no inbound/negation fixture function.
- recommendation: extend C-44 and the validator guard scope (function name or additional function) to require one zero-finding fixture per each of the five groups, explicitly covering `inbound` and `negation`.

### a3-F007
- severity: MEDIUM
- category: inconsistency
- propagation_surface: implement setup step T003 → `requirements.md` `**Input**` line / SC-010 containment claim
- artifact: `.specify/specs/134-skill-delegation/contracts/owner-and-boundaries.contract.md:25` (C-12) · `.specify/specs/134-skill-delegation/tasks.md:217,393` (T003, T087)
- statement: C-12 ① forbids rewriting the `**Input**` line in the plan and implementation phases and ③ declares "原文子串比对失败…即失败"; T003 authorizes the opposite on failure — "in which case repair only the `**Input**` quote in place". The same object (the verbatim commission line) gets mutually exclusive criteria on the failure path (fail the containment claim vs repair-and-proceed).
- evidence: C-12 literal "本 plan 与实现阶段不改写该行" and "推翻条件：原文子串比对失败…即失败"; T003 literal "requirements.md stays read-only unless the comparison fails, in which case repair only the `**Input**` quote in place"; T087 only re-verifies.
- recommendation: pick one failure-path rule — either C-12's fail-closed condition (T003 only verifies and records; failure is raised) or an explicit authorized correction in C-12 ①/③ — and align T003/T087 wording.

### a3-F008
- severity: MEDIUM
- category: inconsistency
- propagation_surface: owner doc ↔ `shared/declarations/facts/skill-delegation.yaml` `driver_loop_targets` → checker `forbidden-delegation-target` judgment
- artifact: `.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:13,20,29` (C-30, C-34, C-40) · `.specify/specs/134-skill-delegation/tasks.md:299,324` (T034, T046)
- statement: C-30 places the driver/loop target roster in the owner document and states its expansion duty as "扩员须修订 owner 并同步守卫" — it omits the fact `driver_loop_targets`, which C-34/C-40 make the machine-read source for the checker. Expanding the roster by the stated procedure alone leaves the checker's `forbidden-delegation-target` judgment blind to the new target.
- evidence: C-30 literal "driver/loop 目标 roster 由 owner 文档声明（初值仅 `sdd-loop-driver`），扩员须修订 owner 并同步守卫"; C-34 literal "目标命中 owner 声明的 driver/loop roster（初值 `sdd-loop-driver`，机器读自 fact `driver_loop_targets`）"; C-40 statement key `driver_loop_targets`（序列，初值恰 `sdd-loop-driver`）; C-38 assigns machine value domain to the fact.
- recommendation: amend C-30's expansion sentence to require updating `driver_loop_targets` in the fact (or declare the fact the single owner of the machine roster and make the owner doc a pointer), and mirror the duty in T034/T046.

### a3-F009
- severity: LOW
- category: inconsistency
- propagation_surface: evidence-path literals in C-56 / tasks T003, T087
- artifact: `.specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md:24` (C-56) · `.specify/specs/134-skill-delegation/tasks.md:217,393`
- statement: C-56 writes the evidence directory as `test_evidence/` (`test_evidence/` 留证 and `test_evidence/verbatim-check.txt`), while tasks.md (36 occurrences) and the other contracts use `test-evidence/`.
- evidence: `grep -n "test_evidence" contracts/*.md tasks.md` returns only postprocessing-and-delivery.contract.md:24; T003/T087 write `.specify/specs/134-skill-delegation/test-evidence/verbatim-check.txt`.
- recommendation: correct the two C-56 literals to `test-evidence/`.

### a3-F010
- severity: LOW
- category: inconsistency
- propagation_surface: implement gate execution (T089/T091 reading GATE-3…GATE-6)
- artifact: `.specify/specs/134-skill-delegation/tasks.md:32,34,35,406,495,515,516,517,518`
- statement: GATE-1 and GATE-2 sit under `## Completion Gate` (lines 32–35); GATE-3…GATE-6 sit at the file tail after `## Notes` (lines 515–518) with no heading and outside that section, while T091 (line 406) instructs running "GATE-1…GATE-6 check commands from this file's § Completion Gate".
- evidence: `grep -nE "^## |^- GATE-[0-9]+:" tasks.md` shows GATE-3…GATE-6 only at 515–518 after `## Notes` at 495; T091 literal "from this file's § Completion Gate".
- recommendation: move GATE-3…GATE-6 into the `## Completion Gate` section (line ~35) or change T091's reference to the file tail.

### a3-F011
- severity: LOW
- category: ambiguity
- propagation_surface: checker CLI (`scripts/python/skill-delegation-check.py`) behavior + validator guard `test_checker_help_version_and_unknown_option`
- artifact: `.specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:25,31` (C-36, C-42) · `.specify/specs/134-skill-delegation/tasks.md:228,320` (T005, T042)
- statement: C-36 says `--action check` is the only action and that an omitted or non-`check` value follows "argparse 约定". Argparse convention does not by itself decide whether an omitted `--action` defaults to `check` (if the option is not required) or exits 2 (if required / choices enforced); the contract therefore leaves the default-invocation behavior undecidable, and the pinned test name covers only unknown options.
- evidence: C-36 literal "动作面 `--action check`（唯一动作；缺省或非 `check` 取值按 argparse 约定）"; C-42 requires undeclared options exit 2 but does not address omitted `--action`; T042 repeats "single action `--action check`" without a default/required statement.
- recommendation: state explicitly whether `--action` is required (omitted → exit 2) or defaults to `check`, and add the case to the CLI guard function.

### a3-F012
- severity: LOW
- category: inconsistency
- propagation_surface: completion evidence in `verification.md` vs `test-evidence/mutation-drills.txt`
- artifact: `.specify/specs/134-skill-delegation/tasks.md:27,387,404` (DoD-9, T081, T089)
- statement: DoD-9 requires `verification.md` itself to contain a "mutation drill 记录"; T081 records mutation drills only in `.specify/specs/134-skill-delegation/test-evidence/mutation-drills.txt`, and T089 (the task that closes `verification.md`) writes SC blocks and the smoke record but not a mutation-drill record. No task writes that record into `verification.md`.
- evidence: DoD-9 literal "并含三键 smoke 记录、GATE-5 红跑记录块与 mutation drill 记录"; T081 literal "record commands, red outputs and restore proof in `.specify/specs/134-skill-delegation/test-evidence/mutation-drills.txt`"; T089 text lists only SC-001…SC-010 blocks plus smoke record.
- recommendation: either add the mutation-drill record (or a dated pointer line) to T089's `verification.md` close-out, or relax DoD-9 to point at `test-evidence/mutation-drills.txt`.

### a3-F013
- severity: LOW
- category: underspecification
- propagation_surface: frozen baseline header (evidence pointer only; nothing downstream consumes it)
- artifact: `.specify/specs/134-skill-delegation/coverage-baseline.txt:2` · `.specify/specs/134-skill-delegation/tasks.md:215,231,403` (T001, T008, T088)
- statement: the frozen baseline header names `per-form counts: notes/clause-form-census.md`, but `notes/` does not exist at tasks stage and no task creates `notes/clause-form-census.md` (T001 creates `notes/` with `pre-change-measurements.md`; T008 adds `notes/red-first-evidence.md`; T088 adds `notes/quickstart-run.md`). As written the baseline header carries a dangling evidence pointer.
- evidence: `test -e .specify/specs/134-skill-delegation/notes/clause-form-census.md` → absent (`notes/` absent); `grep -rn "clause-form-census" tasks.md contracts/ coverage-baseline.txt` → only coverage-baseline.txt:2.
- recommendation: either add an owning task to produce `notes/clause-form-census.md` (or relocate the census) or correct the baseline header pointer if it is generator boilerplate.

## Coverage & consistency checks run (all inside read domain)

- Contracts: 60 clauses C-01…C-60, contiguous per file and globally unique; all in `- **C-NN**: …` (md-bold-closed) form; per-file counts 12/12/15/21 match each file's title range (`C-01…C-12`, `C-13…C-24`, `C-25…C-45`, `C-46…C-60`).
- FR/SC/STR references: contracts reference FR-001…FR-034 and SC-001…SC-010 with no out-of-range reference and zero un-referenced FR/SC; Shared Strings [[STR-001]]…[[STR-015]] all used, none out of range.
- tasks.md: exactly 91 rows T001–T091 contiguous, no duplicates, row format conforms; `[USn]` tags only in story phases; every blockedBy reference resolves to an existing earlier task; `[P]` sets (T001–T003, T004–T007, T051–T058, T060–T062, T074–T079, sole T088) touch disjoint files; every task carries 承载 or `[green:]`.
- `[green:]` claims: exactly 60 tags, each clause C-01…C-60 claimed exactly once, contract-file match correct, per-contract claim sequence monotonic in document order (DoD-8 satisfied).
- Pinned re-pins: the 6 existing test files in C-56 map 1:1 to T074–T079; C-55 inventory 11+12+4+4 = 31 functions matches T004–T007 and T080's "31 test functions"; C-47's 11 delegation edges match T051–T058 targets; 2 mutation drills match C-55/T081.
- Plan-derived coverage table: 69 expected-artifact rows + 7 affected-pinned-test rows = 76; contract-file verify rows match every clause-owning task.
- Expected-artifact alignment: all files edited/created by contract clauses (C-05/C-07/C-08/C-09/C-40/C-46/C-47/C-48/C-54/C-57) have a produce/update row, including all 13 touched skills sources and their mirrors.
- coverage-baseline.txt: header excludes 134-skill-delegation, base-sha prefix `5e2d87eb3bfa` equals tasks premise HEAD `5e2d87eb3bfa…`; 785 unique entries, `LC_ALL=C` sorted (full file), zero 134 entries → consistent with all 60 134 clauses being claimed (uncovered-beyond-baseline expected 0).
- Tests Mode ON / red-run / GATE-5: stated in tasks head; T004–T007 precede T008 red run, T010+ blocked; T008 writes the five-key `## Red-run record — ` block; GATE-5 awk and (B)–(E) checks are well-formed and consistent with the five keys.
- No termination/loop error in the blockedBy graph (all references are to earlier task IDs).

## Constitution alignment

All 26 principles (I–XXVI) scanned against contracts + tasks; no confirmed MUST-level conflict (0 CRITICAL). Notes:
- Principle IV: T004–T008 carry the red-first obligation for new behavior; pinned-test re-pins T074–T079 are blockedBy content rows (same-trip per C-56) — read as guard-expectation maintenance, not a conflict.
- Principle XIV: F003 records cross-contract restatement of the same closed-set facts (duplication risk, not a confirmed violation of the three-duplicate rule).
- Principles XIX/XXI install-state path convention: supporting evidence in F002 (shipped pointer path), graded as inconsistency because those MUST-NOT clauses literally bind other owners.

## Systemic observations

- Cross-contract restatement is the dominant pattern behind F003 and F008: the same fact appears in 2–3 clauses and one copy is already narrower/less complete than another (C-54 vs C-10/C-59; C-30 roster duty missing the fact). Turning one copy into the owner and the others into path-clause pointers would remove the drift surface.
- The guard inventory (C-55's 31 named functions) is strong for declaration/audit/backpostprocessing centers but leaves contract branches unnamed (client-install tree mode, tree-mode-undeterminable exit 2 — F005; inbound/negation exclusion groups — F006). Adding fixture rows at the contract level is the mechanism-side fix.
- Path literals are a recurring low-grade drift surface in this artifact set (`test-evidence/` vs `test_evidence/` F009; framework vs install-state path F002; `notes/clause-form-census.md` dangling pointer F013).

## Out-of-scope (cross-domain, not used as determination basis)

- `requirements.md` / `plan.md` / `data-model.md` / `quickstart.md` / `checklist` / registry files were not read; Plan-Derived Coverage row counts (69/7/76) and FR/SC/STR literal definitions are taken as stated in tasks.md/contracts and not independently re-measured. Cross-domain note: C-55 refers to "quickstart S-2…S-10" while tasks T088 / coverage row 8 refer to "S-2…S-11" (reconcile against `quickstart.md` in the spec-chain scope).
