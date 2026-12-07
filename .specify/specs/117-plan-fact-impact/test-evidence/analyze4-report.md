# /speckit.analyze — Feature 117 `117-plan-fact-impact` (round 4, full re-run, 2026-12-07)

**Verdict: no open CRITICAL/HIGH — `/speckit.implement` may proceed.** Both round-3 findings are closed by repair commit `57046a98b`: F-18 (HIGH) and F-19 (LOW), each independently confirmed by a fresh-context read-only validator (1 dispatch covering 2 closure claims → 2 confirm, 0 downgrade, 0 reject; validator anomaly line `未发现异常`). The full re-run found **no new CRITICAL/HIGH** and **one new LOW** (F-20: the feature detail still restates the pre-repair A-01 containment wording, with one related phrase in the plan's Decision Tensions rationale). **13 MEDIUM and 11 LOW remain open** as recorded suggestions. The two claims are stated separately: the F-18/F-19 repair backlog is cleared, and this rerun is C/H-clean; the artifact set is nevertheless not finding-free, and the MEDIUM/LOW residue is unchanged in kind from round 3.

- **Inputs**: `requirements.md` (12 FR / 6 SC / 4 STR), `plan.md` (41-member Expected Artifact Set, sweep record F1–F5, 8 premises), `research.md` (D-1…D-8, R-1…R-3), `data-model.md` (E-1…E-11, V-1…V-4, I-1…I-15), `contracts/` ×4 (43 clauses), `quickstart.md` (7 scenarios), `feature-ref.md`, `tasks.md` (33 rows, 43 green claims), `checklists/` (17 + 40 items), `.specify/features.md` row 117, feature detail `.specify/features/117-plan-fact-impact.md`, `.specify/constitution.md`.
- **Round status**: round 4 after repair commit `57046a98b` (F-18/F-19 repair; F-18 text touches `requirements.md`, `plan.md` and `tasks.md`). A **full re-run** was mandated by the dispatch — no incremental exemption: the repair spans all three artifact classes, and every artifact was read in full this round.
- **Round record**: touched loci = `requirements.md:30,:116`, `plan.md:59,:272`, `tasks.md:149,:375` (repair commit `57046a98b`); dispositions = F-18 **fixed**, F-19 **fixed**, F-20 **new**, the other 23 open findings **deferred** (unchanged, each with a concrete suggestion). No domain was reused from a prior round; detection re-read the complete set (full re-run).
- **Deterministic gates (full-run, all exit 0)**: `account-clause-coverage.py --spec-dir` → `status: ok` (claimed 43, FR 12/12, baseline-delta 0; the one pre-existing `clause-unparsable` warning — 111 named-unparseable files — is unchanged from prior rounds); `validate-requirements.py` → 0/0 (193 lines / 18 definition rows / 4 shared strings); `validate-tasks.py` → PASS 0/0; `validate-decision-tensions.py` → ok (0 records, `high=0`); `pre-analyze-check.py --stage plan` and `--stage tasks` → `decision=pass errors=0` with **83** advisories (5 QA-10 external-clause + 78 not-yet-created-path; one more path advisory than round 3 because A-01 now names `tests/fixtures/plan-fact-impact/`). Gate outputs are kept under the sanctioned ignored root `.specify/.tmp/analyze-r4/`.

## Execution shape (disclosed)

- **Same-author gate**: does not fire. The artifacts were authored by this line's independent stage executors and repaired by prior analyze rounds, not by this session's agent; detection was still a direct bounded read over the fully loaded artifact set (every listed input read in full), concurrency reading `requested=1 / effective=1 / effective_reason=single-unit`.
- **Validation wave**: one external-subprocess carrier dispatch (`.specify/skills/internal/create-team/scripts/dispatch.sh`, `qodercli -p --output-format stream-json --permission-mode auto --tools Read Grep Glob Bash --no-session-persistence`), fresh context, disjoint from detection, one process for the two closure claims; 173.2 s, 15 turns, exit 0. Reading `requested=1 / effective=1`; bound `min(slot_cap 6, ceiling 4)` = 4 → pass. Both claims returned `confirm`; the validator's closing anomaly line was `未发现异常`.
- **Read-only proof**: `git status --porcelain` measured 0 lines at session start, immediately before the report write, and after the validation wave; `HEAD` stayed `de150ce679cf2df74acefc3294f58558ecbb1b4a`; `git branch --show-current` = `117-plan-fact-impact`. The validator's brief/logs live under the sanctioned ignored root `.specify/.tmp/analyze-r4/`.

## Rerun delta

### Resolved Since Last Run (2 — with closure evidence)

| ID | Round-3 severity | Closure evidence |
|----|------------------|------------------|
| F-18 | HIGH | `requirements.md:30` (A-01) now: "受约束的**生产面**限于四处 owner … 及其运行时镜像——生产面内零脚本改动、零新门禁、零新存储或注册表；SC-003/SC-004 要求的契约测试模块（`tests/contract/`）与 fixture 树（`tests/fixtures/plan-fact-impact/`）是新增的验证载体，不在该生产面限制之内。" `:116` (FR-011) now: "生产面的全部改动 MUST 是模板/技能文本的加法及其镜像；SC-003/SC-004 要求的契约测试模块与 fixture 树是位于该生产面之外的验证载体。" `plan.md:59` and `:272` mirror the qualifier ("… plus four contract test modules and a fixture tree as verification carriers outside it"). The validator confirmed the permitted change set no longer excludes the tests/fixtures that SC-003 (`:142`), SC-004 (`:143`) and the plan EAS (`plan.md:98-140`) mandate, and audited every MUST/MUST-NOT in the three files: none forbids them. Verdict: `confirm`. |
| F-19 | LOW | `tasks.md:149` now cites `HEAD 935093941`; at that commit the record itself held 41 EAS rows (12 modify + 29 create) — independently counted — while the previously cited `cc6d5448f` held 38. `tasks.md:375` now states the trap count 45, matching `:155`'s 41 members plus the 4 Mirror Obligations rows; direct member-row count at HEAD = 45 (41 + 4). History matches the finding: `935093941` had already updated `:155` but left the Notes at 42 and cited `cc6d5448f`; `57046a98b` repairs both. Verdict: `confirm`. Residual wording notes (pre-existing, outside F-19's stated assertion): the header's sibling "fixture count" has no dedicated premise row (substantiated indirectly by DoD-2's "15 个 fixture 文件" and the 15 EAS fixture rows), and "直接数 plan.md 表格行" is shorthand for the member-row predicate. |

### New Since Last Run (1)

- **F-20 (LOW; exposed by the round-3 repair)** — the repair qualified the authoritative A-01/FR-011 to the constrained **production surface**, but descriptive copies of the pre-repair wording survive outside the repaired locations: `.specify/features/117-plan-fact-impact.md:14` ("Scope: four template/skill owners … plus their runtime mirrors. Zero script changes…") and `:40` ("only template/skill text plus mirrors change") still read as whole-change-set containment, and `plan.md:61` still says the stability boundary "把影响限制在四处 owner 及其镜像" without the qualifier. A dated design record repeats the shorthand at `research.md:20` ("keeps the change set at the four owners named in A-01"). The closure validator independently noted `plan.md:61` (plus non-normative shorthand at `requirements.md:26` and `tasks.md:376`) and judged them non-normative — none forbids the tests/fixtures — which is why this is LOW: no gate reads these sentences, and T033 rewrites the detail at implement. The detail's two sentences are stronger than the others ("Scope:", "only"), so they head the row.

## Findings (open rows: 24 — 0 CRITICAL / 0 HIGH / 13 MEDIUM / 11 LOW; carried-over marked `(carried over)`)

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation |
|----|----------|---------------------|----------|-------------|---------|----------------|
| F-20 | Inconsistency | none (feature-record narrative; no downstream artifact inherits it) | LOW (new; exposed by the repair) | detail `.specify/features/117-plan-fact-impact.md:14,:40`; `plan.md:61`; related dated record `research.md:20` | Post-repair, the feature detail's current prose still restates the pre-repair A-01 containment verbatim ("Scope: four template/skill owners … plus mirrors"; "only template/skill text plus mirrors change"), and the plan's Decision Tensions rationale still limits the stability impact to the four owners and mirrors without the production-surface qualifier. Under the repaired requirements the contract tests and fixture tree are lawful verification carriers outside that surface. | Qualify both detail sentences (production surface + verification carriers outside it) or convert them to pointers to A-01/FR-011; extend the same qualifier to `plan.md:61` or reference FR-011 there; the dated research D-3 sentence may be left as history or qualified when next touched. |
| F-03 | Inconsistency | plan sweep record → template C-103/C-105/C-108/C-112 → seeded-fixture legs (T010/T013, SC-001) | MEDIUM (carried over) | `plan.md:158-236`; `data-model.md:22-40,53`; `contracts/fact-impact-sweep.contract.md:12,16`; `requirements.md:107-108`; `quickstart.md:47` | No hit-counting unit is defined (grep line / occurrence / file / E-3 entry); F5 collapses five patterns+commands into one E-2 entry (singular fields), merges four multi-pattern files, and carries no `pinned_text`, while claiming "the section shape it proposes". | Define the unit in E-3/I-6; split F5 per pattern or mark it non-conforming; align quickstart's example granularity. |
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
| G-02 | Feature | A-05/QA-9 → EP-008 → detail clarify record | MEDIUM (carried over) | `requirements.md:34,182`; `plan.md:144,255`; `tests/contract/test_spec_feature_binding_integrity.py:15-16,103-108,154-167`; `tests/contract/test_registry_completeness.py:48-54` | The "contract-pinned detail file" claim is overstated: C-2 checks Feature-ID membership and c3 checks header count vs rows; only a path-prefix schema check exists — no test verifies the detail path exists. | Extend the cited test, or narrow the claim. |
| G-03 | Feature | plan → index/detail plan records → review/analyze feature checks | MEDIUM (carried over) | `plan.md:28`; detail `:22`; `.specify/features.md:124`; `tasks.md:161` | The plan-phase Feature-list re-validation has no recorded result (the tasks phase records its equivalent). | Record it (one line or the 051 house form) in plan and mirror it. |
| B-05 | Ambiguity | feature-details template (T020) → T019 zero-copy test / SC-006 | LOW (carried over) | `requirements.md:114`; `contracts/planned-delivery-projection.contract.md:10,12`; `research.md:24`; `data-model.md:95,98,126`; `quickstart.md:73,74`; `tasks.md:79,198,264` | Presence form "已有 affected 条目" vs numeric `affected: <n>` coexist; "计数" stays unqualified in FR-009/C-303/quickstart/research. | Adopt one form; qualify as "复述的计数". |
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

**CLAIM-1 — F-18 closure** (verdict `confirm`):

```
evidence_supported:
- requirements.md:30 (A-01) now scopes the constraint to the "生产面" of the four owners and their mirrors and explicitly states the SC-003/SC-004 contract modules (`tests/contract/`) and fixture tree (`tests/fixtures/plan-fact-impact/`) are new verification carriers "不在该生产面限制之内".
- requirements.md:116 (FR-011) now reads "生产面的全部改动 MUST 是模板/技能文本的加法及其镜像；SC-003/SC-004 要求的契约测试模块与 fixture 树是位于该生产面之外的验证载体" — the unqualified "全部改动" is gone; the MUST is scoped to production surface.
- requirements.md:142-143 (SC-003/SC-004) mandate the contract tests and fixtures; requirements.md:144 (SC-005) derives the allowed diff set from the plan's EAS, which includes them, so the containment claim no longer conflicts.
- plan.md:59 and plan.md:272 carry the same qualifier, verified both in `git show 57046a98b` diff and in the current files.
- plan.md:98-140 EAS explicitly lists the four contract modules (rows 120-123) and 15 fixture files (rows 124-138) as `feature-delivery` members.
- MUST/MUST-NOT audit across all three files: requirements FR-001…FR-012, plan.md:62 and :142, tasks.md:20, :33, :42, :91, :110, :286, :296 — none forbids the tests/fixtures. FR-011's MUST-NOT list covers gate criteria/verdict, scanner patterns/total, runner/watcher semantics and task-row format; FR-012 constrains only the four owners' new text; plan.md:142 requires revising the EAS declaration if an affected pinned test is later found (consistent, not restrictive).
- Commit 57046a98b contains exactly these A-01/FR-011/plan:59/plan:272 edits; the three artifacts are byte-identical from 57046a98b through HEAD (de150ce67 only adds loop records), and the working tree is clean.
evidence_not_supported:
- The final clause is verified only at MUST level, as worded. Non-MUST descriptive shorthand remains at plan.md:61 ("FR-011/FR-012 的稳定边界把影响限制在四处 owner 及其镜像"), requirements.md:26 ("只加宽 … 撰写面与 … 工作流") and tasks.md:376 ("零脚本改动 …"). These are non-normative and do not forbid the tests — plan.md:9 itself says "Zero script changes" while including the four contract modules and fixture tree, establishing that test modules are not "scripts" in this document's usage — but plan.md:61 read literally still omits the qualifier.
- The delivered tests/fixtures were not observed (they do not exist yet per tasks.md:156); validation covers the declared change set only.
- The claim's phrase "the commit after which the record's EAS count is 41" is loose: the count is already 41 at 935093941 itself; its parent cc6d5448f holds 38.
```

**CLAIM-2 — F-19 closure** (verdict `confirm`):

```
evidence_supported:
- tasks.md:149 now cites "HEAD 935093941"; independently counted at that commit, plan.md's EAS table has 41 rows (12 modify + 29 create) and the Mirror Obligations table 4 rows; at the previously cited cc6d5448f the EAS had 38 (Mirror 4).
- tasks.md:155 states 41 (12 modify + 29 create) and its trap says unbounded counting yields 45 (4 extra Mirror Obligations rows); tasks.md:375 now says 45.
- Direct count at HEAD: plan.md:100-140 = 41 EAS rows, plan.md:152-155 = 4 Mirror rows; the member-row predicate `^\| \`[^\`]+\` \|` over the whole plan.md returns exactly 45, with no matches outside those two tables.
- History matches F-19's premise: before 57046a98b (1c0e0b38e) the Notes trap said 42 while :155 said 45; 935093941 had already updated :155 to 41/45 but left the Notes at 42 and cited cc6d5448f; 57046a98b repairs both.
- The header's sibling "fixture count" assertion is corroborated: tasks.md:18 (DoD-2) says "15 个 fixture 文件", and the EAS contains 15 fixture rows at 935093941 and HEAD.
evidence_not_supported:
- The "direct plan.md table-row count" of 45 holds only for the member-row pattern; a literal count of every table row in plan.md is much larger. The Notes phrase "直接数 plan.md 表格行得 45" is shorthand relying on that pattern.
- No dedicated fixture-count row exists in the Measured Premises table; the header's fixture-count citation is substantiated only indirectly by DoD-2 and the 15 EAS fixture rows (this half of the header is outside the claim's stated assertion).
- I did not execute the recorded re-derivation commands against the 935093941 tree; I recomputed the counts with the same predicates over `git show`.
```

## Coverage Summary

| Check | Result |
|---|---|
| FR coverage | 12/12 — every FR cited from contract citation groups (`[fr-uncovered] pass (0)`) |
| Clause coverage | 43/43, each claimed exactly once (T013 12 / T018 14 / T022 7 / T026 5 / T027 2 / T028 1 / T029 2 = 43; 43 distinct claim ids) |
| SC coverage | 6/6 in `feature-ref.md` + Requirement Coverage Map (the coverage tool has no SC lane) |
| Expected-artifact members | **41/41** mapped (12 standard-spec-stage + 27 feature-delivery + 2 lifecycle-target); Plan-Derived Coverage has 41 expected-artifact rows; 0 unclaimed |
| Affected pinned entries | **0** — explicit reading (33 hit lines over 28 files, all `coincidental`) |
| Coverage baseline | present, frozen (785 names; `base-sha f2f8504c4a6a`, 367 files = 256 parsed + 111 named); `[coverage-baseline-delta] pass (0)`; `[clause-unparsable]` warning is the pre-existing 111-file named-unparseable class |
| Single-task-row requirements | none — minimum 2 rows (FR-006: T014, T015) |
| Zero-C/H sampling floor | 6 requirement/criterion mappings sampled — FR-002 (5 rows), FR-003 (4), FR-006 (2), FR-010 (4), SC-005 (10), SC-006 (5), 30 row references total; every claimed row exists and its description substantiates the criterion (e.g. T010 carries the C-101…C-112 legs; T014 the three plan fixtures, three tasks fixtures and two lifecycle readings; T027 the scanner/runner stability legs; T033 the lifecycle close-out) |
| Coverage-map completeness | all 33 task ids appear in the Requirement Coverage Map; no missing, no extra |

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
- **Principle XIV (One Source of Truth)**: D-02's live-copy defect stayed closed (no live scanner-total copy outside EP-003 and dated records); the F-18 repair removed the requirements-layer containment contradiction. F-20 is a LOW stale-copy drift on descriptive surfaces, not on a normative contract cell.
- **Principle XVI (Fast Fail)**: the closure validator returned `未发现异常`. A framework instrument defect is disclosed in the close-out receipt (the analyze skill/command text documents `account-clause-coverage.py --spec` while the engine's interface is `--spec-dir`) — outside this read-only stage's write scope.
- All other principles: no conflict observed (24-row Constitution Check intact; feature governance, no new scripts/surfaces/stores, template-only test mode declared).

## Unmapped Tasks

None. All 33 task rows appear in at least one FR/SC lane (map re-derived this round); all 41 EAS members have at least one owning row; the affected-pinned-test source is an explicit zero; no orphan rows.

## Systemic Observations (clusters — no severity raised per row)

1. **Predicate-definition debt** (B-01, B-02, B-03, F-03, F-04, C-05): the sweep family's classification and counting predicates remain undefined; the fixture family the repair completed gives them a natural carrier.
2. **Record-surface drift** (F-07, F-10, F-11, F-12, F-16, F-17, E-04, D-03, F-20): small stale claims and restatements in records; the repair closed F-19 but exposed one more (F-20), and the closure validator independently observed non-normative shorthand at `plan.md:61`, `requirements.md:26` and `tasks.md:376`.
3. **Unqualified scope language** (F-20, B-04): the requirements-layer MUSTs are now qualified (F-18 closed); what remains is descriptive shorthand whose scope words (Scope/only/boundary) are not bounded by their intent, plus the undefined "plan checkpoint" moment.

## Metrics

| Metric | Value |
|---|---|
| Total FR / SC / STR | 12 / 6 / 4 |
| Tasks | 33 |
| Clause coverage | 43/43 (100%) |
| FR coverage | 12/12 (100%) |
| SC coverage | 6/6 (100%) |
| EAS member coverage | 41/41 (100%) |
| Open findings | 24 total: **0 CRITICAL / 0 HIGH / 13 MEDIUM / 11 LOW** |
| Open by family | ambiguity 5 · duplication 1 · inconsistency 10 · underspecification 4 · coverage 1 · feature 3 |
| Resolved since round 3 | 2 (F-18 HIGH, F-19 LOW, both validator-confirmed) |
| New since round 3 | 1 (F-20 LOW) |
| Validation wave | 1 dispatch / 2 closure claims → 2 confirm, 0 downgrade, 0 reject (downgrade rate 0%) |
| Deterministic gates | 6 green (all exit 0) |

## Checklist accountability (pass H)

- `checklists/requirements.md`: 17 items, all checked `[x]` — 0 unchecked.
- `checklists/requirements-quality-2026-11-30.md`: 40 items, 0 checked; **15 carry a `Gap` tag** and are dispositioned here in the machine-checkable form (unchanged from round 3 — the file was not touched by the repair):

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

- Count line: unchecked `Gap` items **15** = raised-as-finding **4** + covered-by **11**; **unraised 0; undispositioned 0**. The remaining 25 unchecked items carry non-`Gap` tags and are outside this gate's obligation; several overlap open findings anyway (CHK002→B-02, CHK009→B-03, CHK019→B-04, CHK029→B-05).

## Next actions & remediation (not applied)

1. **No blocking action**: F-18 and F-19 are closed and validator-confirmed; the analyze gate allows `/speckit.implement` to proceed.
2. **Cheap MEDIUM batch (suggestions)**: C-02 (declare the evidence-carrier class or state the category boundary), F-03/F-04/B-02 (one hit unit + one pinned predicate + affected-only E-3 fields), C-05 (a sweep-bearing fixture plan), B-01/B-03 (detection predicate + reason sufficiency bar).
3. **LOW batch**: F-20 (qualify the feature detail's two sentences or convert them to pointers; extend the qualifier to `plan.md:61`), F-07/F-10/F-11/F-12/F-16/F-17 (record repairs), E-04 (literal owners), D-03 (cite the constants), C-06 (sanctioned temp root), B-05 (one projection form).
4. Remediation is **not** applied by this skill; applying it belongs to `/speckit.requirements`, `/speckit.plan` or `/speckit.tasks` (or the line's repair stage).

## Wrap-up (bookkeeping)

Run `r20261207T093447Z-117a4`: Run Determination → `.specify/session/20261207T093457Z-run-determination-skill-analyze-artifacts-r20261207t093447z.md`; Exec Quant → `.specify/exec-quant/records/20261207T093500179408Z-fc9c2b1d.json`; Feedback (`--feature 117-plan-fact-impact`) → `.specify/feedback/20261207T093505Z-skill-analyze-artifacts.md` (threshold `should_prompt: true` 684/10 but `trigger_feedback: false` → no notice surfaced; nothing transmitted); close-out receipt → `.specify/retention/closeout/20261207T093508Z-r20261207T093447Z-117a4-117-analyze-r4.md`. The engine settled the prior analyze3-resumed determination record (`settled_at` set; `not_evaluated`) — disclosed. These records, the receipt and this report are committed together as `chore(117-plan-fact-impact): analyze round 4 records and report` (no push).