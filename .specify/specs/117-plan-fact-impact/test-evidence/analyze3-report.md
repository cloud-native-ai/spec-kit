# /speckit.analyze — Feature 117 `117-plan-fact-impact` (round 3, resumed full re-run, 2026-12-07)

**Verdict: NOT ready for `/speckit.implement`.** The full re-run is **not clean**: one new HIGH (F-18) is open, independently confirmed by a fresh-context read-only validator (1 sent → 1 confirm, 0 downgrade, 0 reject). **Separately, the repair backlog is cleared**: all four round-2 CRITICAL/HIGH findings (D-02, F-01, C-07, E-01) and all thirteen round-2 MEDIUM/LOW remediated findings verify closed with quoted evidence (17 resolved). 23 prior MEDIUM/LOW findings remain open (13 M + 10 L, carried over); 2 findings are new this round (F-18 HIGH, F-19 LOW). A cleared backlog and a clean rerun are different claims, and this round states both.

- **Inputs**: `requirements.md` (12 FR / 6 SC / 4 STR), `plan.md` (41-member Expected Artifact Set, sweep record F1–F5, 8 premises), `research.md` (D-1…D-8), `data-model.md` (E-1…E-11, V-1…V-4, I-1…I-15), `contracts/` ×4 (43 clauses), `quickstart.md` (7 scenarios), `feature-ref.md`, `tasks.md` (33 rows, 43 green claims), `checklists/` (17 + 40 items), `.specify/features.md` row 117, feature detail, `.specify/constitution.md`.
- **Round status**: round 3 after repair commits `cc6d5448f` and `935093941`. Full re-run was mandatory (no incremental exemption): the repair changed contract surfaces across all three artifact classes. This line resumes a prior round-3 attempt whose wrap-up records exist but whose report file was never written; this run re-executed the full-domain read and the validation wave rather than reusing that verdict.
- **Deterministic gates (full-run, all exit 0)**: `account-clause-coverage.py --spec-dir` → `status: ok` (claimed 43, FR 12/12, baseline-delta 0; one pre-existing `clause-unparsable` warning — 111 named-unparseable files, unchanged from prior rounds); `validate-requirements.py` → 0/0 (193 lines / 18 definition rows / 4 shared strings); `validate-tasks.py` → PASS 0/0; `validate-decision-tensions.py` → ok (0 records, 0 high); `pre-analyze-check.py --stage plan` and `--stage tasks` → `decision=pass errors=0 advisories=82` (5 QA-10 external-clause + 77 not-yet-created-path advisories, expected pre-implementation).

## Execution shape (disclosed)

- **Same-author gate**: does not fire. The artifacts were authored by this line's independent stage executors and repaired by prior analyze rounds, not by this session's agent; the analyze skill's delegation trigger therefore does not apply to detection. Detection was a direct bounded read over the fully loaded artifact set (all listed inputs read in full), concurrency reading `requested=1 / effective=1 / effective_reason=single-unit`.
- **Validation wave**: one external-subprocess carrier dispatch (`.specify/skills/internal/create-team/scripts/dispatch.sh`, `qodercli -p --output-format stream-json --permission-mode auto --tools Read Grep Glob Bash --no-session-persistence`), fresh context, one process for the single CRITICAL/HIGH finding (F-18), disjoint from detection, 127.2 s, exit 0. Reading `requested=1 / effective=1`; bound `min(slot_cap 6, ceiling 4)` = 4 → pass.
- **Read-only proof**: `git status --porcelain` measured 0 lines immediately before detection and after the validation wave; `HEAD` stayed `4e9b9b3cfbb5866e9dbcfb6d37e69da700591739`; the validator's brief/logs live under the sanctioned ignored root `.specify/.tmp/analyze-r3-resume/`.

## Rerun delta

### Resolved Since Last Run (17 — with closure evidence)

| ID | Round-2 severity | Closure evidence |
|----|------------------|------------------|
| D-02 | CRITICAL | `contracts/plan-stage-workflow.contract.md:36` now points at "plan § Execution Premises EP-003 / `test-evidence/plan-baseline-scanner.txt`"; the live "（基线 30）" copy is gone. A full grep of requirements/plan/tasks/data-model/feature-ref/contracts finds no live scanner-total copy outside EP-003 and dated records. |
| F-01 | HIGH | `requirements.md:59` US2 goal now: "review 的 artifact 段分母由既有派生规则给出（stage 规则 ∪ plan 声明），plan 的声明只是该并集的一个输入，不单独充当分母。" — matches `shared/workflow/acceptance-hardening.md` § Review Composition ("The denominator is that union — never 'the artifacts that happen to exist'"). |
| C-07 | HIGH | `data-model.md:134-147` E-11 + I-14/I-15 define the waiver (member, baseline SHA+date, reason, authority = user ruling only; one dated file under this spec's `test-evidence/` or `notes/`); `requirements.md:144,:153`, `contracts/plan-stage-workflow.contract.md:26`, `plan.md:96,:142`, `tasks.md:36,:290`, `feature-ref.md:26` all reach E-11 by pointer; the authority boundary matches `templates/feature-details-template.md` item 5. |
| E-01 | HIGH | `plan.md:132,:137` declare `tasks/reduced-set.tasks.md` and `lifecycle/tasks-with-registration.tasks.md`; `data-model.md:127,:131` add both to E-10; `tasks.md:196,:200` schedule them (T007/T009), rows 33/38 of Plan-Derived Coverage (`:78,:83`), fixture legs in T014 (`:236`); `quickstart.md:79,:87,:89` name them; `contracts/expected-artifact-set.contract.md:48` and `feature-ref.md:25` carry the C-213/C-214 readings. |
| C-03 | MEDIUM | `plan.md:163` declares the scope as "`tests/` … with each fact's recorded scope carrying the filter its command actually applies" and states that unsearched data types are "not claimed as covered (E-1/C-102)"; per-fact scope lines `:168,:175,:182,:189,:196`; contracts C-102/C-111 and data-model E-1/E-2 carry the same rule; T010 (`tasks.md:214`) adds the scope-vs-coverage red leg. |
| C-08 | MEDIUM | `data-model.md:70` I-13 fixes the hash input exactly (sha256 over the UTF-8 bytes of the sorted member paths, one repo-relative path per LF-terminated line, no other bytes) and requires the digest beside the sorted member list; `plan.md:96` and T001 (`tasks.md:174`) record both. |
| C-09 | MEDIUM | `data-model.md:14,:29` scope = path + executed filter; contracts C-102/C-111; plan sweep scope (`:163`); T010's scope-vs-coverage leg — the contract/schema can now bind a recorded scope to the executed command's coverage. |
| F-05 | MEDIUM | Plan EAS categories now sit inside E-6's closed set (`standard-spec-stage` / `feature-delivery` / `lifecycle-target`); annotations moved to the Note column (`plan.md:98-140`). |
| F-08 | LOW | `tasks.md:44-86` Plan-Derived Coverage now carries the per-row `Source` column (`expected-artifact`), satisfying C-210/E-9. |
| F-09 | LOW | `tasks.md:30` GATE-3 and `:296` T032 now attribute SC coverage to `feature-ref.md` and the Requirement Coverage Map, stating the tool has no SC lane. |
| F-13 | MEDIUM | `requirements.md:153` SC-005 **Source** keeps the "加本 spec 目录、特性注册表与绑定特性详情文件" allowance. |
| F-14 | MEDIUM | `plan.md:100` declares `requirements.md`; EAS re-derived to 41 members (12 + 27 + 2 — DoD-6 `:22`); `quickstart.md:56` lists requirements and cites the seven-member owner (`review-feature-quality/SKILL.md` § Segment A, verified: requirements, plan, tasks, contracts, data-model, quickstart, verification). |
| F-15 | MEDIUM | `tasks.md:20` DoD-4, `:33` GATE-6, `:286` T027 now carry a single-valued comparison target: T001's capture MUST equal the plan-time EP-003 record, and a difference is blocking (no "pick one"). |
| B-06 | MEDIUM | `requirements.md:110` FR-005, `contracts/expected-artifact-set.contract.md:12` C-203 and `data-model.md:68` I-8 now agree on affected-only membership ("`coincidental` 命中不是成员"). |
| B-07 | LOW | `quickstart.md:87` Scenario 6 premises name `lifecycle/registry-fixture.md`, `plan-with-target.md`, `tasks-with-registration.tasks.md` and `plan-no-target.md`, and the pinning module `tests/contract/test_expected_artifact_set_contract.py`. |
| E-02 | MEDIUM | `tasks.md:117-133` Requirement Coverage Map now lists all 33 rows (T002/T003/T004/T031/T033 added; T001/T007/T023/T024/T032 completed), with the fill note at `:124`. |
| E-03 | MEDIUM | `tasks.md:296` T032's `blockedBy` now includes T030. |

### New Since Last Run (2)

- **F-18 (HIGH, validated confirm)** — `requirements.md:116` FR-011's final sentence ("全部改动 MUST 是模板/技能文本的加法及其镜像。") and `:30` A-01 ("改动限于四处 owner … 及其运行时镜像") literally restrict the feature's change set to template/skill text + mirrors, excluding the four contract test modules and the 15-file fixture tree that SC-003/SC-004 and the plan's Expected Artifact Set mandate. The finding existed in neither round-1 nor round-2 report; it is introduced-or-exposed by the requirements-layer settlement of the change set around the repaired SC-005.
- **F-19 (LOW)** — `tasks.md` § Measured Premises provenance/count drift: the header (`:149`) cites HEAD `cc6d5448f` for the EAS member count, but at that commit the record itself held 38 members (the 41-member value exists only after `935093941`); and the Notes block (`:375`) still states the pre-repair trap count 42 while `:155` states 45.

## Findings (open rows: carried-over marked `(carried over)`)

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation |
|----|----------|---------------------|----------|-------------|---------|----------------|
| F-18 | Inconsistency | requirements FR-011/A-01 → plan → tasks/implement（计划 → 任务 / 实现） | **HIGH** (new; validated: confirm) | `requirements.md:30,:116`, `:142-144,:151-153`, `:186`; `plan.md:59,:272`; `tasks.md:18,:66-84,:214,:236` | FR-011/A-01's unqualified change-set wording literally forbids anything beyond template/skill text and mirrors, while the same requirements (SC-003/SC-004, QA-10's own lesson) and the plan mandate four contract test modules and a fixture tree. Under the literal reading the permitted and mandated sets are mutually exclusive. | Qualify both statements: the constrained **production surface** is the four owners + mirrors; new contract tests and fixtures are added verification carriers outside that limit — or extend the clause to name the verification carriers. Mirror any wording change into `plan.md:59,:272`. |
| F-19 | Inconsistency | none | LOW (new) | `tasks.md:149,:155,:375` | The repair updated the EAS count to 41 at `:155` but the measurement record stayed self-inconsistent: the header cites HEAD `cc6d5448f` (where the record held 38 members), and the Notes block still says the trap count is 42 while `:155` says 45. | Re-stamp the header to the repair commit (`935093941`) and update the Notes trap count to 45. |
| F-03 | Inconsistency | plan sweep record → template C-103/C-105/C-108/C-112 → seeded-fixture legs (T010/T013, SC-001) | MEDIUM (carried over) | `plan.md:158-236`; `data-model.md:28-40,53`; `contracts/fact-impact-sweep.contract.md:12,16`; `requirements.md:107-108`; `quickstart.md:47` | No hit-counting unit is defined (grep line / occurrence / file / E-3 entry); F5 collapses five patterns+commands into one E-2 entry (singular fields), merges four multi-pattern files, and carries no `pinned_text`, while claiming "the section shape it proposes". | Define the unit in E-3/I-6; split F5 per pattern or mark it non-conforming; align quickstart's example granularity. |
| F-04 | Inconsistency | data-model E-1…E-4 → template C-106/C-108 → T010 → seeded fixture | MEDIUM (carried over) | `data-model.md:33-40`; `contracts/fact-impact-sweep.contract.md:18`; `requirements.md:108`; `plan.md:202-233` | E-3 requires `locator` + `pinned_text` for every hit while FR-003/C-106 require them only for `affected`; for coincidental hits "the currently asserted literal" has no defined value; the plan's 28 all-coincidental rows carry neither. | Align E-3 to C-106 (affected-only fields) and add the field-scope leg to T010. |
| F-06 | Inconsistency | C-110 green claim → implement stability evidence | MEDIUM (carried over) | `contracts/fact-impact-sweep.contract.md:28,43`; `tasks.md:214,222,286` | C-110 ("no new grep engine/validator/gate/store/registry") is claimed green on T013, but its traceability row assigns it to stability evidence; T010's legs contain no no-new-engine assertion and T027 does not claim C-110. | Move the claim to T027/T029 with an explicit leg, or add the leg to the US1 test. |
| C-02 | Underspecification | review denominator / Plan-Derived Coverage / SC-005 freeze instrument | MEDIUM (carried over) | `requirements.md:110`; `contracts/expected-artifact-set.contract.md:12`; `data-model.md:62`; `plan.md:98-142`; `tasks.md:110,113,174` | The 41-member EAS still omits the evidence carriers this spec creates (3 `notes/*`, `coverage-baseline.txt`, the `test-evidence/*` records, and now E-11 waiver files), so "every artifact this spec creates or modifies" remains false for this instance; the T001 fingerprint carrier is itself undeclared. | Declare an evidence-carrier class in C-203/EAS, or state the category boundary explicitly. |
| C-04 | Underspecification | EAS model / FR-005 / SC-005 | MEDIUM (carried over) | `data-model.md:62,78`; `requirements.md:110`; `contracts/expected-artifact-set.contract.md:12` | Deletions are unrepresentable (action closed `create|modify`); a deletion-bearing feature lands as an outside-set D entry, voiding SC-005. | Add `delete`, or record the deliberate exclusion plus disposition. |
| C-05 | Underspecification | SC-001 seeded-fixture leg (final path) → C-112 → T010/T030 | MEDIUM (carried over) | `contracts/fact-impact-sweep.contract.md:34`; `tasks.md:214,236,292`; `plan.md:123-138` | No declared fixture plan carries a sweep section; T030 also depends on "the fixture plan's declared re-pin set" — neither has a carrier. | Declare one sweep-bearing fixture plan and map it to T006/T010/T030. |
| B-01 | Ambiguity | plan template lifecycle branch / lifecycle fixtures (SC-004) | MEDIUM (carried over) | `requirements.md:112`; `contracts/expected-artifact-set.contract.md:18`; `data-model.md:83`; `plan.md:252` | The predicate deciding that a repository "declares" a standard lifecycle target is undefined; a valid `none` and a missed detection are indistinguishable. | Define the detection predicate (search surface, evidence shape, multi-target rule). |
| B-02 | Ambiguity | FR-003/C-105/C-106 → E-3/E-4 → T010 → every re-pin decision | MEDIUM (carried over) | `requirements.md:108`; `contracts/fact-impact-sweep.contract.md:16,18`; `data-model.md:38,42-48` | "Pins the fact" — the predicate deciding `affected` vs `coincidental` — is undefined and unowned; three names are used for the field (当前 pinned 文本 / 当前断言 / `pinned_text`). | Define the predicate, cite the owner, use one name. |
| B-03 | Ambiguity | FR-003/C-106 → template sweep → future coincidental classifications | MEDIUM (carried over) | `requirements.md:108`; `contracts/fact-impact-sweep.contract.md:18`; `data-model.md:40`; `quickstart.md:36` | `coincidental` still requires only a "named reason" with no sufficiency bar; a vacuous reason can legalise a genuinely affected hit. | State the minimum sufficiency bar. |
| B-04 | Ambiguity | create-plan Step 4.6 / C-401–C-402 / quickstart S2 | MEDIUM (carried over) | `requirements.md:110,115`; `contracts/expected-artifact-set.contract.md:10`; `contracts/plan-stage-workflow.contract.md:10`; `plan.md:9`; `quickstart.md:52`; `data-model.md:57` | Finalization timing is written both "before the plan checkpoint" and "at the plan checkpoint", and "plan checkpoint" is undefined. | Define the moment once and use one phrasing everywhere. |
| G-01 | Feature | QA-8 rationale → detail Overview → future numbering decisions | MEDIUM (carried over) | `requirements.md:181`; detail `:16`; `.specify/features.md:28,33,45,54` | "本仓特性号与 spec 号一一对应" is false (019→104, 024→097, 036→032, 045→043) and is repeated in the detail's Overview. | Correct the rationale and the detail sentence; the 117 binding stands. |
| G-02 | Feature | A-05/QA-9 → EP-008 → detail clarify record | MEDIUM (carried over) | `requirements.md:34,182`; `plan.md:141,255`; `tests/contract/test_spec_feature_binding_integrity.py:15-16,103-108,154-167`; `tests/contract/test_registry_completeness.py:48-54` | The "contract-pinned detail file" claim is overstated: C-2 checks Feature-ID membership and c3 checks header count vs rows; only a path-prefix schema check exists — no test verifies the detail path exists. | Extend the cited test, or narrow the claim. |
| G-03 | Feature | plan → index/detail plan records → review/analyze feature checks | MEDIUM (carried over) | `plan.md:28`; detail `:22`; `.specify/features.md:124`; `tasks.md:161` | The plan-phase Feature-list re-validation has no recorded result (the tasks phase records its equivalent). | Record it (one line or the 051 house form) in plan and mirror it. |
| B-05 | Ambiguity | feature-details template (T020) → T019 zero-copy test / SC-006 | LOW (carried over) | `requirements.md:114`; `contracts/planned-delivery-projection.contract.md:10,12`; `data-model.md:95,98,126`; `quickstart.md:73,74`; `tasks.md:77,193,255,259` | Presence form "已有 affected 条目" vs numeric `affected: <n>` coexist; "计数" stays unqualified in FR-009/C-303/quickstart/research. | Adopt one form; qualify as "复述的计数". |
| C-06 | Underspecification | T030/T031 execution → temp-workdir creation/teardown | LOW (carried over) | `tasks.md:292,294`; `.specify/shared/guidelines/temp-directory-discipline.md:12` | T030/T031 name "a temp workdir" without the sanctioned temp root. | Name `.specify/.tmp/...` and record teardown. |
| E-04 | Coverage | Shared Strings owner → contracts → template/test literal matching | LOW (carried over) | `requirements.md:156-165`; `contracts/fact-impact-sweep.contract.md:16,18`; `contracts/planned-delivery-projection.contract.md:16`; `contracts/expected-artifact-set.contract.md:18`; `data-model.md:15,39,84,95` | The contract-pinned literals `affected`/`coincidental`/`no hits`/`none` have no Shared Strings row or declared owner. | Register them or declare data-model the owner and extend the citation convention. |
| F-07 | Inconsistency | feature-ref → clause coverage claim | LOW (carried over) | `feature-ref.md:16,33`; `plan.md:284`; `contracts/fact-impact-sweep.contract.md:34`; `contracts/expected-artifact-set.contract.md:36-38`; `contracts/plan-stage-workflow.contract.md:18` | "Unmapped clauses: 0" is still false by the file's own tables: C-112, C-213 and C-214 appear in no FR row, and FR-010's row omits C-405. | Complete the tables or restate the count with its scope. |
| F-10 | Inconsistency | detail Latest Review ↔ index chronology | LOW (carried over) | detail `:24,26`; `.specify/features.md:124` | The detail lists the checklist record before the tasks record although tasks ran first. | Reorder the entries. |
| F-11 | Inconsistency | plan EP-007 → implement baseline evidence trail | LOW (carried over) | `research.md:45` | D-6 still carries the dead pointer `(plan-full-suite.txt)`; the file on disk is `plan-full-suite-summary.txt`. All other evidence pointers resolve. | Fix the pointer. |
| F-12 | Inconsistency | fixture tree T005/T010 → SC-001 seeded re-run; SC-005 freeze | LOW (carried over) | `quickstart.md:42,47`; `plan.md:124,125`; `tasks.md:70,71` | Scenario 1's transcript still hits `seeded/test_retry_budget.py:4`, not in the declared seeded tree (`seeded/tracked/feature.py` + `test_feature.py`). | Align the example (or declare the additional fixture). |
| F-16 | Inconsistency | detail stage record → implement evidence lookup | LOW (carried over) | detail `:26`; `tasks.md:110,113` | The detail's tasks evidence list still implies `coverage-baseline.txt` sits beside the `test-evidence/` files; it lives at the spec root. | Give the spec-root path. |
| F-17 | Inconsistency | none | LOW (carried over) | `data-model.md:67` | I-7 cites "V-3's closed set" for member categories, but V-3 defines only the form pair; the category closed set is E-6. | Repoint I-7 to E-6. |
| D-03 | Duplication | implement-stage prose edits (T021/T025/T028) relying on these restatements | LOW (carried over) | `research.md:52,54` | Research restates guard-owned facts as prose (the four-name `REPO_PROPER_NAMES` enumeration; the pinned-literal count) instead of citing them. | Cite the constants by name/path without reproducing the list or count. |

### Validated-row evidence boundaries (verbatim from the validator)

**F-18** (verdict `confirm`):

```
evidence_supported:
- `.specify/specs/117-plan-fact-impact/requirements.md:116` (FR-011 final sentence) — "全部改动 MUST 是模板/技能文本的加法及其镜像。" — is an unqualified containment statement over the feature's change set; `:30` (A-01) likewise says "改动限于四处 owner（templates/plan-template.md、templates/tasks-template.md、templates/feature-details-template.md、skills/internal/create-plan/SKILL.md）及其运行时镜像；零脚本改动、零新门禁、零新存储或注册表。" Read literally, neither admits Python contract-test modules or fixture files.
- The same requirements document mandates the excluded artifacts: `:142` (SC-003) requires template/skill contract tests with red/green two-phase evidence, `:151` (SC-003 Source) placing them under `tests/contract/`; `:143` (SC-004) requires closure-registry/reduced-set fixtures, `:152` (SC-004 Source) naming `tests/fixtures/plan-fact-impact/lifecycle/tasks-with-registration.tasks.md` and `tests/fixtures/plan-fact-impact/tasks/reduced-set.tasks.md`; `:144` (SC-005) defines the allowed difference set by reference to plan § Project Structure › Expected Artifact Set.
- `requirements.md:186` (QA-10) itself confirms this class of conflict: the original SC-005 allowed set "未含 SC-003/SC-004 必然新增的契约测试与 fixture，闭集声明与同规格其余部分矛盾". It repairs SC-005 by reference to the plan declaration but does not amend A-01 or FR-011.
- `.specify/specs/117-plan-fact-impact/plan.md:98-140` lists the four contract modules (`tests/contract/test_plan_fact_impact_contract.py`, `test_expected_artifact_set_contract.py`, `test_planned_delivery_projection_contract.py`, `test_plan_stage_workflow_contract.py`) and 15 `tests/fixtures/plan-fact-impact/...` files as Expected Artifact Set members with action `create`; `plan.md:59` states "全部改动是模板/技能文本加法、契约测试与 fixture"; `plan.md:272` states "the deliverable is … four contract test modules and fixtures"; `plan.md:9` (Summary) states the same broader change set.
- `.specify/specs/117-plan-fact-impact/tasks.md:18` (DoD-2), `:66-84` (Plan-Derived Coverage rows naming the modules and fixtures), `:214` (T010) and `:236` (T014) schedule those same modules and fixtures.
- Under the literal reading, FR-011/A-01's permitted change set and SC-003/SC-004's mandated deliverables are mutually exclusive; the requirements layer therefore contradicts its own success criteria and the plan's declared deliverable set, as claimed.

evidence_not_supported:
- SC-003/SC-004's text does not itself enumerate the four modules or 15 fixture files; that enumeration comes from `plan.md`/`tasks.md` (SC-004 Source names only two concrete fixture paths).
- SC-005 does not itself name the test/fixture paths; the allowance is reached through the plan's Expected Artifact Set declaration, which is the mechanism the finding cites.
- The "contradiction" is established under the literal reading the finding adopts; the artifacts also contain a contextual reading (FR-011's "稳定边界" framing, A-01's "零脚本/零门禁/零存储" list, plan.md:9/59/272) under which tests and fixtures sit outside the constrained product surface. The cited artifacts do not record an explicit authorial intent to forbid tests/fixtures, nor any measured downstream failure (gate result, review or implement round) evidencing impact; that impact is inferred, not observed.

anomaly: 未发现异常
```

## Coverage Summary

| Check | Result |
|---|---|
| FR coverage | 12/12 — each FR cited from contract citation groups (`[fr-uncovered] pass (0)`) |
| Clause coverage | 43/43, each claimed exactly once (T013 12 / T018 14 / T022 7 / T026 5 / T027 2 / T028 1 / T029 2 = 43) |
| SC coverage | 6/6 in `feature-ref.md` + Requirement Coverage Map (the coverage tool has no SC lane; attribution corrected by the F-09 fix) |
| Expected-artifact members | **41/41** mapped (12 standard-spec-stage + 27 feature-delivery + 2 lifecycle-target); 0 unclaimed |
| Affected pinned entries | **0** — explicit reading (33 hit lines over 28 files, all `coincidental`) |
| Coverage baseline | present, frozen (785 names); `[coverage-baseline-delta] pass (0)`; `[clause-unparsable]` warning is the pre-existing 111-file named-unparseable class |
| Single-task-row requirements | none — minimum 2 rows (FR-006: T014, T015) |
| Sampling (backing the C/H absence outside F-18) | re-read FR-005→T004/T006/T014/T015, FR-007→T006/T009/T014/T015, SC-004→T004/T006/T009/T014/T018/T032; every claimed row exists, and its description substantiates the criterion (T006's E-5 fixtures carry the `lifecycle_target` field; T009/T014/T015 carry the direct lifecycle legs) |

## Feature Linkage Summary

| Check | Result |
|---|---|
| ID/name/status coherence | ✅ Feature 117 "Plan Fact Impact Sweep & Expected Artifact Set（计划期事实影响清扫与预期制品集）" identical across `requirements.md:12-13`, `.specify/features.md:124`, the detail, `plan.md:4`, `tasks.md:5`; status `Planned` is the lawful status before implement |
| Stage-recording duties | ✅ both carriers record the same lifecycle stages (clarify / plan / tasks / checklist) dated 2026-11-30; `/speckit.analyze` is not a lifecycle command in `feature-integration.md` § Core Protocol, so no analyze record is owed; the detail's ordering drift is F-10 |
| Feature metadata accuracy | ⚠ G-01 (false numbering rationale) and G-02 (overstated test pin) carried over |
| Plan-phase re-validation record | ⚠ G-03 carried over |
| Feature files present | ✅ `.specify/features.md` row 124 and `.specify/features/117-plan-fact-impact.md` |

## Constitution Alignment Issues

- **No CRITICAL constitution finding.** Principle IV is judged **Partial (justified)** under Principle VII's template-only gate — the constitution prescribes exactly this judgment for features with no executable runtime code (`plan.md:30,:266-272`); red-first is still honored by the four contract modules and SC-003's two-phase record.
- **Principle XIV (One Source of Truth)**: D-02's live-copy defect is closed (no live scanner-total copy outside EP-003/dated records). F-19 is a LOW hygiene drift inside one measurement record.
- **Principle XVI (Fast Fail)**: no in-artifact anomaly this round; the validator returned `未发现异常`. A framework instrument defect is disclosed in the close-out receipt (the analyze skill/command text documents `account-clause-coverage.py --spec` while the engine's interface is `--spec-dir`) — outside this read-only stage's write scope.
- All other principles: no conflict observed.

## Unmapped Tasks

None. All 33 task rows appear in at least one FR/SC lane (map re-derived this round); all 41 EAS members have at least one owning row; the affected-pinned-test source is an explicit zero; no orphan rows.

## Systemic Observations (clusters — no severity raised per row)

1. **Predicate-definition debt** (B-01, B-02, B-03, F-03, F-04, C-05): the sweep family's classification and counting predicates remain undefined; the fixture family the repair completed gives them a natural carrier.
2. **Record-surface drift** (F-07, F-10, F-11, F-12, F-16, F-17, F-19, E-04, D-03): small stale claims and restatements in records; the repair fixed three of this family (F-08, F-09, B-07) but introduced one more (F-19).
3. **Unqualified scope language** (F-18, B-04): MUSTs whose scope words are not bounded by their intent; the plan carries the intended reading, the requirements layer does not.

## Metrics

| Metric | Value |
|---|---|
| Total FR / SC / STR | 12 / 6 / 4 |
| Tasks | 33 |
| Clause coverage | 43/43 (100%) |
| FR coverage | 12/12 (100%) |
| SC coverage | 6/6 (100%) |
| EAS member coverage | 41/41 (100%) |
| Open findings | 25 total: **0 CRITICAL / 1 HIGH / 13 MEDIUM / 11 LOW** |
| Open by family | ambiguity 5 · duplication 1 · inconsistency 11 · underspecification 4 · coverage 1 · feature 3 |
| Resolved since round 2 | 17 (4 C/H + 13 M/L) |
| Validation wave | 1 sent → 1 confirm, 0 downgrade, 0 reject (downgrade rate 0%) |
| Deterministic gates | 6 green (all exit 0) |

## Checklist accountability (pass H)

- `checklists/requirements.md`: 17 items, all checked `[x]` — 0 unchecked.
- `checklists/requirements-quality-2026-11-30.md`: 40 items, 0 checked; **15 carry `[Gap]`** and are dispositioned here in the machine-checkable form:

CHK004 disposition: raised-as-finding F-03
CHK006 disposition: covered-by contracts/fact-impact-sweep.contract.md § C-111 (with data-model.md § I-2)
CHK013 disposition: covered-by requirements.md § Measurement Sources › SC-001 Source (with contracts § C-112)
CHK017 disposition: covered-by tasks.md § Plan-Derived Coverage (produce rows for upstream-delivered members)
CHK018 disposition: covered-by quickstart.md § Scenario 2 (seven-member owner: review-feature-quality/SKILL.md § Segment A)
CHK020 disposition: raised-as-finding C-04
CHK024 disposition: covered-by data-model.md § E-6, V-3, V-4
CHK025 disposition: raised-as-finding B-01
CHK030 disposition: covered-by contracts/planned-delivery-projection.contract.md § C-304
CHK031 disposition: covered-by tasks.md § T033
CHK033 disposition: covered-by tasks.md § T001
CHK035 disposition: covered-by contracts/planned-delivery-projection.contract.md § C-307
CHK036 disposition: covered-by plan.md § Execution Premises EP-005 (with research.md § D-6)
CHK038 disposition: covered-by tasks.md § Tests (notes/red-first-evidence.md)
CHK039 disposition: raised-as-finding E-04

- Count line: unchecked `[Gap]` items **15** = raised-as-finding **4** + covered-by **11**; **unraised 0; undispositioned 0**. The remaining 25 unchecked items carry non-`[Gap]` tags and are outside this gate's obligation; several overlap open findings anyway (CHK002→B-02, CHK009→B-03, CHK019→B-04, CHK029→B-05).

## Next actions & remediation (not applied)

1. **F-18 (blocking)**: qualify FR-011's final sentence and A-01 — the constrained **production surface** is the four owners + mirrors; new contract tests and fixtures are added verification carriers outside that limit (or extend the clause to name them). Mirror the qualifier into `plan.md:59,:272`.
2. **Cheap MEDIUM batch**: C-02 (declare the evidence-carrier class or state the category boundary), F-03/F-04/B-02 (one hit unit + one pinned predicate + affected-only E-3 fields), C-05 (a sweep-bearing fixture plan), B-01/B-03 (detection predicate + reason sufficiency bar).
3. **LOW batch**: F-07/F-10/F-11/F-12/F-16/F-17/F-19 (record repairs), E-04 (literal owners), D-03 (cite the constants), C-06 (sanctioned temp root), B-05 (one projection form).
4. Remediation is **not** applied by this skill; applying it belongs to `/speckit.requirements`, `/speckit.plan` or `/speckit.tasks` (or the line's repair stage).

## Wrap-up (bookkeeping)

Run Determination / Exec Quant / Feedback (`--feature 117-plan-fact-impact`) are recorded under this run's id, and the close-out receipt is written under `.specify/retention/closeout/`; these records and this report are committed together as `chore(117-plan-fact-impact): analyze round 3 records and report` (no push). The prior aborted round-3 attempt's records remain untouched as dated records.