# Analyze Report — Feature 118 `118-implement-branch-traceability`

**Stage**: analyze (round 1) · **Date**: 2026-11-30 · **Authority**: `requirements.md` (8 FR / 7 SC), constitution v-current (24 principles), analyze-artifacts skill + references · **Flow class**: execution (declaration) · **Locations below are relative to `.specify/specs/118-implement-branch-traceability/`** unless prefixed.

## 1. Method and evidence

- **Same-author condition**: **not fired** — the analyzed artifacts were authored by prior stage executors of this SDD line, not by this session. Detection was nevertheless delegated to **5 file-disjoint read-only SDD Analysis Workers** (fork carrier: `qodercli` 1.1.100 child processes via `dispatch.sh`, stream-json, `--no-session-persistence`, tools `Read Grep Glob Bash`): W1 requirements+research; W2 plan+data-model+quickstart+constitution; W3 contracts+tasks; W4 features.md+detail+feature-ref+feature-integration; W5 both checklists. READ-DOMAIN-CHECK matched each declaration; no domain overlap.
- **Merge rule**: deterministic — domain order W1…W5, then finding-id order; cross-worker duplicates merged, first declaration kept (duplicate sources named in the table's Summary/ID notes). Worker-local IDs were remapped to the stable category-prefixed IDs below.
- **Validation wave**: every CRITICAL/HIGH was sent to one independent fresh-context read-only validator (5 external processes, one parallel wave, detectors/validators disjoint). Validators received only the finding and its evidence locations; both evidence-boundary fields were mandatory. Result: **5 sent · 3 confirm · 2 downgrade · 0 reject** (downgrade rate 40%).
- **Read-only proof**: `git status --porcelain` was empty before the waves and again after the validation wave; the tracked artifact tree was never modified. The only writes are the sanctioned Wrap-up records (§12).
- **Concurrency reading**: `requested=5` / `effective=5` / `effective_reason: n/a — each wave fully overlapped its five units; the waves are dependency-ordered (validation after detection)`. Intervals: detection 09:39:59–09:52:55Z; validation 09:55:33–09:59:35Z (`detect-w*.attempt/.end`, `validate-*.attempt/.end`).
- **Deterministic gates**: `validate-requirements` ok 0/0; `validate-tasks` PASS 0/0 (27 green claims resolve once); `validate-decision-tensions` ok (2 records, all six labels 0); `pre-analyze --stage tasks` pass errors=0 advisories=19 (expected missing-path); `account-clause-coverage` status ok.

## 2. Findings

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation |
|----|----------|---------------------|----------|-------------|---------|----------------|
| A-01 | A duplication | C-304/C-308 → tasks T018/T019 | **MEDIUM** *(validated: downgraded from HIGH)* | requirements.md:110-111; contracts/containment-guards.contract.md:32-44,61-63 | FR-005 and FR-006 carry divergent versions of the protected-existing-surface enumeration (FR-005 omits 三连败/void and watcher; FR-006 omits FR-005's "文本" leg), and both are reproduced in C-304/C-308; further variant lists exist at requirements.md:20,33,78,166 with no declared owner. | Declare one owner for the enumeration and reference it from the other clauses; do **not** consolidate FR-005 into FR-006 (the validator showed that would delete the containment obligation). |
| B-01 | B ambiguity | C-204 → T010/T017 | **HIGH** *(validated: confirm)* | requirements.md:37,62,109; contracts/gate-reading.contract.md:24; research.md:23 | "门址报告" is required as a distinct output location by A-05/US2/FR-004/C-204 but is defined nowhere the spec points to; the named owners (implement § Test runs, fast-fail.md) contain no such report, so that half of the escalation is unlocatable/untestable. | Map "门址报告" to a named surface (the Step 8 progress/gate report or the `verification.md` Completion Gate section) across A-05/FR-004/C-204, or drop the term and keep `verification.md` as the sole carrier. |
| C-01 | C underspecification | DM-003/DM-004 → C-107 → T009/T014/T021 | **HIGH** *(validated: confirm)* | requirements.md:106-107; data-model.md:22-23; contracts/checker-interface.contract.md:37-40; research.md:121-124; plan.md:97,103 | FR-002's per-row anchor–branch justification ("另携一句…理由") and FR-001's one-line behavior description have no named field: DM-003 entries have only candidate_id/classification/reason/anchors; C-107 validates only `reason` non-emptiness; D-4 says "carried by the ledger" without a field, and plan T-001's only mitigation for existence-only resolution relies on it. | Add an explicit `justification` field (one sentence per `new` row) to DM-003 and DM-004 `new_rows[]` and validate it in C-107; or explicitly designate `reason` as that field and state the binding. |
| C-02 | C underspecification | DM-006/C-203 → verification.md, T021 | MEDIUM | requirements.md:109,139; data-model.md:23,25; contracts/gate-reading.contract.md:23-27 | FR-004 requires the cited-but-unresolvable anchor to be named in the verification record, but DM-006's untraceable-entry grammar is `<id>@<path>:<line> (<reason>)` and SC-004's "three elements" omit the anchor; it survives only in DM-004's `unresolved_anchors[]`. | Extend DM-006's entry grammar (or explicitly state the inventory path carries the anchor detail) and align SC-004's source with FR-004's "若有" anchor element. |
| C-03 | C underspecification | DM-006/C-203 → verification.md | MEDIUM | requirements.md:99,168; data-model.md:25 | The Edge Case and Out-of-Scope clauses require the modified-existing-branch boundary to be named in a "读数备注, MUST NOT 静默漏记", but DM-006 has exactly three keys and no notes carrier exists. | Add a named notes key/section to the reading, or remove the note obligation from the Edge Case/Out of Scope. |
| C-04 | C underspecification | C-104/C-105 → checker → inventory | MEDIUM | requirements.md:34,93,99; contracts/checker-interface.contract.md:20-28 | Deleted branches/files have no disposition: C-104 admits deleted paths into the changed-file range while C-105 derives candidates only from added lines, so a removed branch yields no candidate, no `skipped_files[]` entry and no note; no fixture covers deletion. | State that deletions are outside the new-branch reading and record them (e.g. in `skipped_files[]` or a boundary note), or extend the inventory with a deleted row class; add a fixture. |
| C-05 | C underspecification | DM-002 → checker/T008 | MEDIUM | data-model.md:21; contracts/checker-interface.contract.md:28; tasks.md:106 | `surface_class` (`code`\|`text`) and `pattern_family` have no derivation rule or declared value domain; C-105 names a single `BRANCH_PATTERNS` table but no family values, so the implementer must invent both and no test can assert them. | Define the closed value domain and the code/text assignment rule in data-model/C-105; make T008 cite it. |
| C-06 | C underspecification | C-302/C-303 → T011/T012/T018 | **LOW** *(validated: downgraded from HIGH)* | requirements.md:33,110; plan.md:143,149; contracts/containment-guards.contract.md:13-30 | FR-005's allowed-class list uses the slot-level phrase "验证记录的读数槽位" and names neither the verification-log template source nor its mirror; the comparison-domain exclusion lives only in C-302(c). | Point FR-005 at C-302/C-303 (or name the template and the comparison domain) so the prose matches its mandated five-element restatement. |
| C-07 | C underspecification | C-205/DM-006 → T010 | MEDIUM | contracts/gate-reading.contract.md:29,33; contracts/checker-interface.contract.md:37,53; data-model.md:25; quickstart.md:41,50 | A `derive` exit 2 from ledger errors (missing/invalid/unknown candidate) has no defined reading state or gate-item disposition: C-205 fails the item only on `untraceable ≥ 1` or first-capture failure, and `not-evaluated` is bound only to first-capture. | State the reading/gate behavior for every exit-2 cause (e.g. `not-evaluated` + gate item fails) in DM-006/C-205. |
| E-01 | E coverage | verification.md green → implement | **HIGH** *(validated: confirm)* | contracts/containment-guards.contract.md:22,32,69; tasks.md:104,151,152 | T018 claims C-301…C-304 green but executes only the `⊆` diff and the added-lines/region diff — not the contract-named `test_allowed_set_drift_guard` nor the mirror-closure, test-path-equality or structural-invariant legs; the guard's first passing verification is T019's module run, whose green claims are C-305…C-308. | Extend T018 to run the guard and name its legs, or move the C-301…C-304 green claims to the row that executes the module; keep the guard's red-first run (T007) out of the green-claim accounting. |
| E-02 | E coverage | verification.md green | MEDIUM | contracts/gate-reading.contract.md:19,29,46; tasks.md:126,139,104 | C-203/C-205 are claimed green at T015/T017, but their contract-named carrier `test_reading_slots_and_gate_semantics` is run by no verification row. | Add that test to T015/T017's run list or move the green claims to the row that runs it. |
| E-03 | E coverage | verification.md (C-206 green) | MEDIUM | contracts/gate-reading.contract.md:33,48; tasks.md:102,103,139 | C-206's zero-branch and `excluded` limbs have no executed carrier at T017: no zero-candidate fixture/test exists, and `::test_moved_and_excluded_rows` is named only in T005 authoring text, never run by T017. | Add a zero-branch assertion/fixture and an excluded case; extend T017's steps to cover all C-206 limbs. |
| E-04 | E coverage | C-105 → T013 | MEDIUM | contracts/checker-interface.contract.md:28; tasks.md:102,103,124 | The `text-conditional/` overlay is named by no test or verification row, leaving C-105's text-conditional pattern family without a declared exerciser. | Name the overlay in `test_candidate_enumeration_and_id_stability` and in a verification row. |
| F-01 | F inconsistency | C-108 → T009/T014 | MEDIUM | research.md:82-84; data-model.md:32; contracts/checker-interface.contract.md:42-44; `.specify/shared/definitions/contract-clause-definitions.md`:17-26,42-43 | Research F-6 and the data-model's clause-source parenthetical narrow the owner's six-form grammar to the canonical Markdown form; the owner mandates read-only recognition of legacy/YAML forms, so valid non-canonical clause anchors could resolve as untraceable. | Make the resolution explicitly "per the owner's six forms (legacy/YAML recognized read-only)", or record the narrowed form as an intentional limitation. |
| F-02 | F inconsistency | C-104/C-206 → checker | MEDIUM | contracts/gate-reading.contract.md:33; contracts/checker-interface.contract.md:20; requirements.md:94; tasks.md:106 | C-206 says pure-test non-behavior candidates are recorded as `excluded`, while C-104 excludes `tests/**` from enumeration entirely and the Edge Case says pure-test branches do not enter the inventory — the pure-test example is either inoperative or contradicts C-104. | Align C-206's example with C-104 (non-behavior candidates that enumeration does produce, e.g. pure-format lines, are `excluded`; pure-test code is never a candidate). |
| F-03 | F inconsistency | T-003/A13 boundary → implement | MEDIUM | plan.md:186-187; `.specify/specs/114-driver-stability-hardening/verification.md`:7-19 | Plan § Inherited Blockers states Feature 114 "has no `verification.md` status rows", but 114's verification.md carries seven `SC-00N_status=pass` rows; the empty extraction set is still correct, but the stated premise is false. | Correct the premise to the actual reason (no `blocked`/`deferred`/`partial` rows) while keeping the empty extraction set. |
| F-04 | F inconsistency | T020/review expectation | MEDIUM | plan.md:126,203; `.specify/features.md`:124; quickstart.md:3,7,24-59; tasks.md:160 | Plan and feature detail claim "8 scenarios (2 executed at plan time …; 6 implementation-time)", but quickstart has 8 numbered `[impl]` scenarios and 2 unnumbered `[now]` sanity checks; T020 runs "scenarios 1–7", not 6. | Correct the wording to "8 implementation-time scenarios; 2 now-runnable sanity checks executed at plan time". |
| F-05 | F inconsistency | tasks/verification map | LOW | tasks.md:78,160; quickstart.md:54 | T020's row claims FR-008 while the Requirement Coverage Map's FR-008 row lists only T010/T021, and T020 executes scenarios 1–7 whose self-application content is scenario 8 (carried by T019/T021/T022). | Align T020's FR-008 attribution with the map/content. |
| F-06 | F inconsistency | none | LOW | tasks.md:32,92,124-125,138-139,152,160 | The git CLI prerequisite's "affected" list (T008/T009/T018/T021) omits T001, T013–T017, T019 and T020, which also require git (`status`/`rev-parse`, checker `git diff`/`ls-files`, `git checkout --`). | Complete the affected-task list. |
| F-07 | F inconsistency | T008 checker guidance | LOW | research.md:58-59; `scripts/python/surface-interface-check.py`:564-568; `scripts/python/closure-acceptance-check.py`:278-281 | Research F-4 attributes a `parents[2]` + `.specify`-guard repository-root resolution to surface-interface-check.py, but that file resolves `--repo` or the cwd; the described pattern lives in closure-acceptance-check.py. | Correct research F-4's attribution so the checker copies the right pattern. |
| G-01 | G feature accuracy | none (registry is the artifact) | MEDIUM | `.specify/features.md`:124; `.specify/features/118-implement-branch-traceability.md`:16-20,57-60 | The completed tasks and checklist stages leave no stage record in either carrier: the Feature 118 index row's Last Updated cell and the detail's Latest Review/Status Tracking still present plan as the latest, although `feature-integration.md` § Core Protocol step 2 binds every lifecycle command to refresh the feature entry. | Add dated tasks-stage and checklist-stage records to the row and detail; status stays `Planned`. |
| G-02 | G feature accuracy | none (registry is the artifact) | MEDIUM | `.specify/features.md`:124; `.specify/features/118-implement-branch-traceability.md`:18; test-evidence/plan-pre-analyze*.txt | Both carriers record the plan-stage pre-analyze as 5 missing-path advisories; the final captures read 6 (only the pre-fixup pre-audit capture reads 5). | Correct the note to 6 postcommit advisories (5 pre-audit) or cite the pre-audit reading explicitly. |

**Totals**: 22 findings — CRITICAL 0 · HIGH 3 · MEDIUM 15 · LOW 4. By category: A 1 · B 1 · C 7 · E 4 · F 7 · G 2.

### Validation wave records (verbatim boundaries)

**[A-01] VERDICT: downgrade(MEDIUM)**
- *EVIDENCE_SUPPORTED*: The two enumerations do differ as quoted (requirements.md:110 vs :111; FR-005 omits "三连败停线与 void 规则" and "watcher 判定"; FR-006 omits FR-005's "文本" leg and narrows "状态机" to "特性状态机"). The contract reproduces both lists (C-304(a):37-38; C-308:61-63) and partially reconciles them (C-304(c):42 restores the 三连败/void text guard; C-305:48 pins key literals); "watcher 判定" is named in no contract clause. The drift is wider than the finding cites (requirements.md:20,33,78,166), and the checklist already records it (CHK016). The contract carries the lists, so the propagation surface is not `none`.
- *EVIDENCE_NOT_SUPPORTED*: "FR-005 and FR-006 restate the same obligation" is not supported — FR-005 is a five-element containment claim; FR-006's core is a semantic observation-only constraint; they are complementary and simultaneously satisfiable. "Divergent memberships" is true only of the illustrative parentheticals, not of the operative protected set: C-304(a) fixes membership path-wise over `skills scripts templates shared agents src tests`; the omitted members (watcher, void, three-attempt stop) all live inside that domain and do not escape the guard, so the containment claim is not void and SC-005/SC-006 remain testable. "FR-005's enumeration is the lower-quality duplicate" is not supported as a consolidation instruction — FR-005 carries the "文本" leg FR-006 lacks and anchors C-301…C-307/SC-005. HIGH is unsupported: no downstream task inherits a divergent membership (plan.md:32 and tasks.md:151-152 refer by pointer). The validator also noted the finding was delivered without its `propagation_surface` field (see §11 anomalies).

**[B-01] VERDICT: confirm**
- *EVIDENCE_SUPPORTED*: `requirements.md:37` (A-05) mandates "写入门址报告与验证记录"; `:62` (US2) mandates "写入运行记录与门址报告"; `:109` (FR-004, MUST) mandates "出现在门址报告与验证记录中" — the term is conjoined with a distinct record, so it denotes a separate carrier. `contracts/gate-reading.contract.md:24` (C-204) repeats it and its traceability row (`:47`) maps it to a planned test. `skills/internal/implement-feature/SKILL.md` § Test runs (`:181–208`) defines only the runner comparison; no "gate report"/"门址报告" occurs in SKILL.md or its mirror; `fast-fail.md` defines 上送件 but never 门址报告; repo-wide occurrence is confined to this feature's requirements/contract/checklist plus a closeout record quoting it. `plan.md:27` fixes the reading carrier as `verification.md` only; `data-model.md`/`tasks.md` contain no mapping; T017 (`tasks.md:139`) checks no gate report. C-204 is a MUST clause mapped to a planned test, so the unlocatable conjunct is acceptance-bearing and untestable → HIGH.
- *EVIDENCE_NOT_SUPPORTED*: The quotation "named in the gate report" at `research.md:23` could not be located at its apparent source (`SKILL.md` § Test runs) or anywhere in SKILL.md; whether it paraphrases the external ai-harness 100 review was not verifiable (A-08 makes that evidence-only). No SC names "门址报告"; HIGH rests on the C-204/T017 conjunct, not on SC coverage. The absence is repo-wide, broader than the claim's "implement-side" wording.

**[C-01] VERDICT: confirm**
- *EVIDENCE_SUPPORTED*: FR-002 (`requirements.md:107`): "每个可解析行 MUST 另携一句锚—分支对应理由" — "另携" plus A-03 (`:35`) and QA-4 (`:161`); FR-001 (`:106`) separately requires "一句话行为描述" and "分类与一句话理由". DM-003 (`data-model.md:22`) entries carry only `candidate_id`, `classification`, `reason` (one sentence, non-empty), `anchors`; DM-004 (`:23`) adds no field; DM-002's only text field is `snippet` (the raw added line). The data model self-declares as the single owner of record shapes and forbids field lists elsewhere (`:3–5`). C-107 (`contracts/checker-interface.contract.md:37–40`) validates only `reason` non-emptiness; no clause mentions the justification or QA-4. Research D-4 (`research.md:121–124`) and feature-ref.md:15 name a per-row justification "carried by the ledger", but no such field exists. The gap is load-bearing: plan.md:97 makes the justification part of T-001, and plan.md:103 says the existence-vs-expressiveness residual risk "只能由每行锚—分支理由与复核挑战观察"; the design's only observation channel for the F2 failure class has no landing point. The dated checklist already flags it (CHK002/CHK004 open).
- *EVIDENCE_NOT_SUPPORTED*: DM-003's `reason` is not literally designated "the classification reason" (`data-model.md:22` says only "one sentence, non-empty"); that binding is an inference from FR-001/C-206/T-002. "A run can pass every check" is a design-surface statement, not a measured run (the checker/ledger/inventory do not exist yet); it follows directly from C-107's enumerated validations. For FR-001's behavior description, "no distinct carrier" is supported, but the artifacts do not exclude someone privately reading `snippet`/`reason` as that description. Whether a future implementation adds an uncontracted field or stuffs both sentences into `reason` is outside these artifacts.

**[C-06] VERDICT: downgrade(LOW)**
- *EVIDENCE_SUPPORTED*: FR-005 (`requirements.md:110`) names the allowed classes as "owner 技能正文与其安装镜像、验证记录的读数槽位、新增声明分支检查器及其安装镜像、守卫/夹具测试" — a slot-level phrase that names neither `templates/verification-log-template.md` nor its `.specify/` mirror, although plan.md:143/149 list both and T011/T012 edit them. The exclusion of `verification.md`, `test-evidence/**`, `features.md`, `features/<ID>.md` from the byte comparison appears only in C-302(c) (containment-guards.contract.md:16-20).
- *EVIDENCE_NOT_SUPPORTED*: The inference that the claim "cannot be executed" and is void, and the HIGH severity, are not supported. FR-005/SC-005 explicitly mandate the five-element restatement per `closed-set-claims.md`, and feature-ref.md:18 maps FR-005 → C-301…C-307; the restatement satisfies all five elements decidably (C-301 baseline; C-302 per-class units + domain closure; C-303 mirror-derived closure and literal-pinned test set — `MIRROR_PAIRS` at `sync-mirrors.py:94` maps the templates tree; C-304 complement byte assertion + structural invariants). The template/mirror is determinable from requirement-side text (RS-003 names `templates/verification-log-template.md`; A-07; C-303(a)). Per `closed-set-claims.md` § 处置 / detection-and-severity.md:154-157, HIGH applies only when the claim backing an SC is untestable/void; SC-005's Source names the executable byte comparison and red/green guard evidence, so two independent executors reach the same verdict. The residue is imprecise summary wording repaired by its mandated restatement.

**[E-01] VERDICT: confirm**
- *EVIDENCE_SUPPORTED*: C-303 (`containment-guards.contract.md:22–30`) requires the guard to assert the three sources' `MIRROR_PAIRS` fan-out equals the three mirrors and to pin the two new tests + fixture topic with an equality assertion on the actual `tests/` new-path set. C-304 (`:32–44`) separates the `⊆` diff (a), the additions-only check (b), and the structural invariants (c). The contract's traceability row (`:69`) names `test_declared_branch_traceability.py::test_allowed_set_drift_guard` as the C-301/C-303 carrier. T006 (`tasks.md:104`) authors the guard and carries no `[green:]`; T018 (`:151`) claims C-301…C-304 and executes only two git commands — no pytest, no `MIRROR_PAIRS` read, no byte comparison, no invariant assertion. T019 (`:152`) is the first passing verification run of the module and claims only C-305…C-308. Green tags mean the row that turns the clause green (`templates/tasks-template.md:110`; DoD-1 at `tasks.md:12`), so C-303(a)(b), C-302(a) and C-304(c) are not turned green by T018. HIGH is consistent with the containment/SC severity rule (SC-005, DoD-1/DoD-3). 
- *EVIDENCE_NOT_SUPPORTED*: "first run only in T019" is imprecise — T007 (`:105`) already runs both modules red-first, so the guard executes (expected red) before T019; only its first passing/verification run is at T019. "nor its mirror byte-parity legs" is loose — mirror byte parity belongs to C-304(c)/C-306 and `test_owner_single_declaration_and_mirror_parity`, not to `test_allowed_set_drift_guard`; T018 executes none of these legs. The finding shows a misattributed green point, not lost execution: T019's module drill (and T022) will execute the guard; all tasks are still open, so no T018 execution evidence exists yet. It understates the gap: C-302(b)/(c) and C-301's `baseline_tree_clean` leg are also not exercised by T018.

## 3. Coverage summary

| Lane | Reading | Verdict |
|------|---------|---------|
| FR coverage | universe 8; claimed 8; uncovered 0 (`account-clause-coverage.py`) | pass |
| SC mapping | 7/7 carried by the Requirement Coverage Map and SC→evidence table | pass |
| Clause coverage | 27 clauses; 27 `[green:]` claims each resolving once; `validate-tasks.py` PASS | pass |
| Clause baseline | 785 uncovered names all baseline-internal; 0 beyond the frozen baseline | pass |
| Clause unparsable | 111 corpus files (pre-existing, corpus-wide; 1 parse doubt) — not introduced by this feature | warning, phase-visible |
| Coverage baseline | `coverage-baseline.txt` 787 lines, `base-sha d65f073a6289` | present |
| Single-task sample | Zero-finding floor **not triggered** — 3 confirmed HIGH findings; no zero-finding claim is made. | n/a |

**Coverage note**: the mapping percentages are presence claims (FR/SC/clause mapped); they are not verification-quality claims — E-01/E-02/E-03/E-04 record where a mapped clause's named carrier is not executed by its green row.

## 4. Feature linkage summary

| Item | Reading | Verdict |
|------|---------|---------|
| Binding | requirements § Related Feature (standalone, QA-1) ↔ Feature 118 ↔ feature-ref ↔ registry row ↔ detail: ID/name/spec/detail paths mutually consistent | high confidence, consistent |
| Registry row | Feature 118, status `Planned`, spec path present, detail present; header Total Features 111 = 111 data rows; ID unique | consistent; stage record gap = G-01 |
| Detail file | status Planned, links, Key Changes, Status Tracking consistent | consistent; missing tasks/checklist stage records = G-01 |
| Plan-stage metadata | pre-analyze advisory count recorded as 5; final captures 6 | drift = G-02 |
| feature-ref truth | 8 FR→clause rows and 7 SC→evidence rows checked against quoted clause bodies; each expresses its mapped obligation | pass |

## 5. Constitution alignment

- Plan Constitution Check renders **24/24 principles Pass**. The independent plan/data-model/constitution worker re-read the constitution and every cited evidence body: no Fail/Partial row, no missing mandated section, and no constitution conflict (pass D produced no finding).
- Decision-tension structure: section placement, T-NNN order/uniqueness and required fields are valid; `validate-decision-tensions.py` reports all six labels 0 (2 records). The channel's semantic re-scoring was **not** performed (owner forbids it).

## 6. Unmapped tasks

- **T007** — red-first evidence gate: no FR/SC citation; its owner is the file's **Tests Mode ON** declaration (Constitution IV). Recorded as a process row, not a coverage gap.
- Map-summary note (not a finding): T001, T002, T004 and T006 carry FR citations inside their own rows but are not listed in the Requirement Coverage Map summary table; the map is a per-FR view, not an exhaustive task census.

## 7. Checklist accountability (H pass)

All 39 unchecked items were read; the 7 items carrying the `Gap` tag are adjudicated:

```
CHK002 disposition: raised-as-finding C-01
CHK003 disposition: raised-as-finding C-03
CHK024 disposition: raised-as-finding C-07
CHK025 disposition: covered-by quickstart.md § Scenarios 7
CHK027 disposition: covered-by contracts/gate-reading.contract.md § C-206
CHK029 disposition: raised-as-finding C-04
CHK033 disposition: covered-by plan.md § Technical Context
```

**Census**: unchecked=39 (all items) · Gap=7 · raised=4 · covered-by=3 · unraised=0 · undispositioned=0 → gap-level residual **0**. Other high-impact non-Gap items were resolved in the same pass (CHK011→B-01; CHK004→C-01; CHK023→C-04 boundary; CHK013/CHK039 covered by C-302(c)/C-304(c); CHK021 covered by C-107/I-2).

## 8. Systemic observations

1. **Prose obligations without a named carrier** (B-01, C-01, C-02, C-03, C-07): the requirement layer names a justification, a note, a gate report or a reading state, but the design layer names no field/artifact for it. This is the feature's own target failure class (a rule with no landing point in the artifact chain) appearing in its own spec chain.
2. **Green-claim attribution vs executed carrier** (E-01…E-04, F-05): clause-partition rows claim first-green status while the contract-named test sits in another row or in no verification row. The pattern is bookkeeping drift, not missing test authoring; it weakens DoD-1's "exactly one row turns each clause green" claim.
3. **Hand-maintained metadata lag** (F-03, F-04, G-01, G-02): plan summaries, registry notes and counts drift from the artifacts they summarize; the registry stage record lags the lifecycle chain (latest stage actually reached = checklist).
4. **Owner/duplication drift across layers** (A-01, F-01, F-02, C-05): enumerations and value domains are restated with narrowed or divergent membership (protected-surface lists, clause grammar forms, excluded classes, DM-002 value domains). The validator confirmed A-01's operative containment is still sound; the drift is in prose copies.

## 9. Metrics

| Metric | Reading |
|--------|---------|
| Requirements | 8 FR + 7 SC; 3 user stories; 8 edge cases; 9 adjudications; 5 QA; 4 RS |
| Tasks | 22 (Setup 3 / Foundational 9 / US1 3 / US2 2 / US3 2 / Polish 3) |
| Coverage | FR 8/8 (100%); SC 7/7 mapped; clauses 27/27 green-claimed; 0 beyond baseline |
| Feature linkage | 100% (1/1 bound, high confidence) |
| Findings | 22 — CRITICAL 0 / HIGH 3 / MEDIUM 15 / LOW 4 |
| By category | A 1 · B 1 · C 7 · E 4 · F 7 · G 2 |
| Validation | 5 sent · 3 confirm · 2 downgrade · 0 reject · downgrade rate 40% |
| Checklist | 39 unchecked · 7 Gap · 4 raised · 3 covered · 0 unraised · 0 undispositioned |

## 10. Rerun delta

Not applicable — this is the **first analyze round** for Feature 118; no prior report exists. A post-remediation rerun would be round 2 and must re-adjudicate this round's findings (including the MEDIUM/LOW residue) or declare itself C/H-only with residue rows.

## 11. Next actions and gate verdict

- **Gate verdict: NOT CLEAN.** 3 confirmed HIGH findings remain open: **B-01** (undefined 门址报告), **C-01** (FR-002 justification has no carrier), **E-01** (T018 green claim lacks its contract-named guard legs). Remediate these, or record an explicit adjudication, before `/speckit.implement`; MEDIUM/LOW rows are advisory.
- Top remediation edits (offered, **not applied**):
  1. C-01: add `justification` to DM-003/DM-004 `new_rows[]` + C-107 validation; or bind `reason` explicitly.
  2. B-01: map 门址报告 to a named surface in A-05/FR-004/C-204 (or drop the term).
  3. E-01: extend T018 to run `test_allowed_set_drift_guard` or move the C-301…C-304 green claims.
  4. C-02/C-03/C-07: close the reading-carrier gaps in DM-006.
  5. E-02/E-03/E-04: name the missing test executions in the verification rows.
- The follow-up editing commands are invoked by the user/driver; this run applies nothing.
- **Anomalies / disclosures**: (1) the analyze skill's detection reference advertises a pass H it does not define (H lives in `SKILL.md`; executed from the owner) — feedback point, no effect; (2) the validator intake omits `propagation_surface` while objective-gate rule 3 requires it first — the A-01 validator flagged it; no verdict affected; (3) the run-determination settle leg updated a 113-scoped record (another line) — left uncommitted as a deviation. No in-passing artifact repairs were made; no artifact writes.

## 12. Wrap-up bookkeeping

- **Run determination**: `.specify/session/20261130T100113Z-run-determination-speckit-analyze-r20261130t0939z-118a.md` — token_consumption `not_evaluated`; elapsed **regressed** (observed lower bound 1,355,000 ms, single axis); artifact_correctness `not_evaluated`; satisfaction `not_evaluated` (pending_next_turn); trigger_feedback false.
- **Exec quant**: `.specify/exec-quant/records/20261130T100117178289Z-9734ebed.json`.
- **Feedback**: `.specify/feedback/20261130T100124Z-speckit-analyze.md` — feature 118; 677 since submission (threshold 10); `should_prompt=true` is a non-blocking notice only; **nothing transmitted**. Points include the pass-H owner drift, the validator-intake tension, registry stage-record lag, and a `[token-efficiency]` observation.
- **Threshold notice**: should_prompt true (non-blocking); no automatic submission.
- **Token reflection**: `[token-efficiency]` — the run used 5 detection + 5 validation external processes; worker re-reads of shared owners were necessary for independent detection; the ~36 KB of worker final text made verbatim-boundary consolidation expensive; a structured findings output would reduce it. No token counts are fabricated.
- **Docs sync**: `无需记录`.
- **Close-out**: `.specify/retention/closeout/20261130T100210Z-r20261130T0939Z-118a-analyze.md` — artifact commit: none (read-only stage); records commit: `not-created` (the stage dispatch forbids commits; the driver's records commit carries the records); merge not-run; push skipped; deviations: the 113-scoped settle record plus this run's uncommitted records; failure none.

ANALYZE-DONE