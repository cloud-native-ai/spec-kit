# Checklist Stage Record — 113-surface-interface-classification — 2026-11-28

**Stage**: checklist (`/speckit.checklist`, skill `create-checklist`)
**Line**: 113-surface-interface-classification · branch `113-surface-interface-classification`
**Entry baseline**: commit `0cfce1933` (tasks stage closed)
**Stage sentinel**: `CHECKLIST-DONE`

## Inputs and setup

- Prerequisite script: `bash scripts/bash/check-prerequisites.sh --json` → `REQUIREMENTS_DIR=/storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification`, `MODE=C`, `WRITABLE=true`; `AVAILABLE_DOCS` includes plan/tasks/contracts/quickstart artifacts.
- Flow-class read (once, reused): `python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:113-surface-interface-classification"` → `flow_class=execution`, `source=declaration`; the expression-class gate branch does not apply, so the existing gate set stays unchanged.
- Intent clarification (unattended self-adjudication, no interview): Depth = Standard · Audience = Reviewer · Focus = top 2 relevance clusters — ① classification governance and machine checkability; ② human-facing / machine-facing response contracts.

## Same-author detection delegation (objective-analysis-gate)

- **Condition**: fired — requirements.md / plan.md / contracts / tasks.md were all authored by this same agent lineage on 2026-11-28 across the requirements → clarify → plan → tasks passes.
- **Split (disjoint artifact scopes, two fresh-context read-only detectors)**:
  - Detector A — requirements-internal quality audit: requirements.md + constitution.md only.
  - Detector B — cross-artifact omission detection: requirements.md + plan.md + contracts/*.md + tasks.md + quickstart.md + data-model.md.
- **Briefing premises (mechanically derived, 2026-11-28)**: 18 FR / 6 SC / 4 STR / 5 user stories / 11 acceptance scenarios / 8 edge cases / 8 assumptions (`A-01…A-08`) / 8 Runtime-Stack rows (`RS-001…RS-008`) / 209 lines / 62 clauses across 6 contract files.
- **Detection/validation split**: detectors produced findings only; the author (this stage) validated each row against the requirement text and merged accepted rows into the checklist. Rows dropped or merged are listed below with their reason; the downgrade rate is reported.

## Checklist artifact

- **File**: `.specify/specs/113-surface-interface-classification/checklists/surface-interface-2026-11-28.md` (new file; the requirements-stage checklist `checklists/requirements.md` is left untouched).
- **Shape**: 39 items, CHK001…CHK039; 6 quality-dimension sections; 6 items verified satisfied (`[x]`), 33 open (`[ ]`) with one-line findings; 39/39 carry a traceability tag (100% ≥ 80% floor); soft cap 40 not exceeded.
- **Focus**: the two relevance clusters above; plan/tasks/contracts used only as gap sensors — no plan/task quality grading.

## Detector findings & dispositions

### Detector A — requirements-internal (19 rows)

| Detector row | Disposition | Checklist landing | Reason |
|---|---|---|---|
| A1 `unclassified` vs closed binary; lifecycle undefined | accepted | CHK005 | Quoted Edge Case vs FR-002/A-01 tension is real; design resolves it silently (C-101/C-205). |
| A2 SC-002 sampling frame undefined; cited source not FR-backed | accepted | CHK028 | SC-002's Source names a checker assertion no FR requires (FR-004 covers classification only). |
| A3 "is a script a Surface?" | **dropped** | — | Misreading: Key Entities defines Surface as command or skill; Overview/US4 frame scripts as internal callers (“由命令、技能与脚本内部调用”), and FR-003 enumerates only commands and skills. |
| A4 baseline capture undefined; contract attributes not scoped per surface kind | accepted (partial) | CHK031 | Baseline capture + per-kind applicability of “退出码/schema” folded into the SC-005 falsifiability item. |
| A5 SC-001 measured by the same checker, no independent enumeration oracle | accepted | CHK032 | Sharp circularity finding; merged with the reading-mode question. |
| A6 Constitution XXI bans a second checker | **dropped** | — | Misreading: XXI's “The rule MUST NOT justify a second checker” is scoped to that principle's own enforcement; plan PA5 decides the new engine with rationale and no constitution row fails. |
| A7 trigger renamed (模糊输入 vs 无法理解的自然语言输入); “有价值” subjective | accepted | CHK013, CHK015 | Two terms for one trigger across FR-005/Input/US3/SC-002/Key Entities; “valuable default” folded into the anti-pattern decidability item. |
| A8 marker-meaning owner unresolved | **dropped** | — | Resolved inside the requirements artifact: §Clarifications Session 2026-11-28 ruling 2 assigns facing meaning to the new owner page and keeps key/grammar at `script-interface-definitions.md`. Detector read FR-002/A-05/RS-004 but not the ruling. |
| A9 five FRs (007/015/016/017/018) map to no SC | accepted | CHK027 | Verified: SC-006 does not cover docs/boundaries; FR-015 additionally has no acceptance scenario. |
| A10 SC-004's “契约文档/人读入口清单” not required by any FR | accepted | CHK029 | Verified: FR-008 requires a contract, not a document nor a list artifact. |
| A11 batch split only in Assumptions; A-02/A-06 parked there | accepted (partial) | CHK009 | Batch authority folded in; A-02 pairing is carried by Edge Cases + FR-008, A-06 merely restates FR-013 — not raised separately. |
| A12 Overview “31+/60+” vs FR-011 runtime-derived rule; undated humanize premise | accepted | CHK035 | Genuine internal consistency question; noted as a possible labelled dated reading, not asserted as a violation. |
| A13 zero-dispatch vs no-new-executor; five-section unanchored; literal not in Shared Strings | accepted (partial) | CHK021, CHK019 | Dispatch-strength divergence folded into a new item; five-section ownership folded into CHK019. The “无可汇总内容” literal is a response phrase with no other consumer — not raised as a shared string. |
| A14 Shared Strings consumed-by omits FR-002; Key Entities equivalence restated | accepted | CHK025 | Verified: STR-003/004 bodies are cited by FR-002 but the Consumed by column omits it. |
| A15 “current session” has no observable-source referent | accepted | CHK014 | Folded into the fact-anchor item so SC-003 traceability is judgeable against one store. |
| A16 migration record has no FR owner; “脚本豁免集合” undefined anywhere else | accepted | CHK010 | Verified: the term occurs only in the Edge Case; no FR creates the record. |
| A17 SC-006 no threshold/rule identity | accepted | CHK030 | Duplicate of the local item; merged. |
| A18 EP-xxx premises defined only in plan; RS-002/003 “duplicate” rows | accepted (partial) | CHK011 | EP-resolution part accepted. The NFR part is dropped: the RS table itself is requirement-level and carries the stack constraints; RS-002/RS-003 name different tools sharing one contract path, not duplicates. |
| A19 “fail-closed”/“半程动作” not observable | accepted | CHK007 | Folded into the no-human-entry item so the refusal shape is bounded once. |

**Detector A rate**: 19 rows → 16 accepted (14 checklist items, some merged; 3 partial), 3 dropped (A3, A6, A8) — drop rate 3/19 ≈ 16%. No subagent fallback was used.

### Detector B — cross-artifact (18 rows)

| Detector row | Disposition | Checklist landing | Reason |
|---|---|---|---|
| B1 provenance consumers: checker + EXCEPTION_LIMBS + glossary live pointer | accepted | CHK038 | Verified: FR-002 names one machine consumer; the glossary pointer is a live documentation consumer disclosed only by tasks.md. |
| B2 `unclassified` literal vs value | accepted | CHK005 | Duplicate of A1; merged with lifecycle and completion effect. |
| B3 FR-003 “来源” / Entity “契约所有者” vs design view fields | accepted | CHK011 | Verified: the view carries `layer`/`path`, no `source` or `contract_owner`; the “来源” reading is not stated. |
| B4 per-surface `## Default Response` block not required by any FR/SC | accepted | CHK012 | Verified: C-307/C-604 add a 51-surface gate with no requirement anchor. |
| B5 `human_entry`/`none`/list undefined | accepted | CHK007, CHK030 | Merged into the fail-closed shape item and the SC-004 artifact item. |
| B6 carrier/channel/lookup-before-routing not required | accepted | CHK016 | Verified: FR-008 states outcomes only; C-407 adds the carrier, channel and lookup step. |
| B7 dual-use surfaces' programmatic path documentation dropped by design | accepted | CHK035 | Verified conflict: Edge Case requires it; C-401 requires contract blocks only of internal surfaces. The earlier `[x]` verdict on this item was flipped to open. |
| B8 dangling definition and scan scope absent | accepted | CHK003 | Merged into the finding-vocabulary item (scope + exclusions). |
| B9 eight finding kinds and 0/1/2 exits unrequired | accepted | CHK003, CHK004 | Merged into the finding-vocabulary and error-state items. |
| B10 completion criterion undefined; checker runner unspecified | accepted | CHK015 | Verified: “完成判据” is used but never defined; C-604's composite gate derives from no FR. |
| B11 approval undefined; FR-012 scope misfit for human-facing change | accepted | CHK023 | Merged with the approval item; scope question added. |
| B12 client refresh behavior + re-initialization remedy | accepted | CHK008 | Merged into the downstream-migration item. |
| B13 61 markers inherited without re-adjudication | accepted | CHK014 | Verified: plan PA6 is the only carrier of this premise. |
| B14 scripts as surfaces (PA3 wording) | **downgraded** | CHK013 (verdict `[x]`) | Requirements are self-consistent (Key Entities + FR-003 exclude scripts); the conflicting wording lives in plan PA3 and is a plan-side convergence item, not a requirement defect. |
| B15 no-arg boundary, current-session definition, unattended no-arg outcome | accepted | CHK024, CHK019, CHK017 | Merged into the humanize-boundary, fact-anchor and unattended items. |
| B16 “bare usage” unobservable by a deterministic checker | accepted | CHK020, CHK029 | Strengthens the SC-002 measurement item: the mechanical check reads declaration text, not runtime output. |
| B17 FR-015 subject narrowed; status/measure docs missing; docs not shipped | accepted | CHK002 | Merged into the docs-presentation item. |
| B18 batch set mismatch (4 families vs 5 units; non-surface batch inventory) | accepted | CHK009 | Merged with the batch-partition item. |

**Detector B rate**: 18 rows → 17 accepted (merged into 15 checklist items), 1 downgraded (B14), 0 fully dropped. No subagent fallback was used.

**Overall detection/validation**: 37 detector rows → 33 accepted, 3 dropped (A3, A6, A8), 1 downgraded (B14). Downgrade/drop rate = 4/37 ≈ 11% on a self-authored artifact set — at the low end; the accepted rows concentrate on design obligations that no FR authorizes (declaration blocks, finding kinds, carrier/channel, completion gate), which is the defect class self-review reproduces.

## Anomaly record

- Detector B reported: `ANOMALY: FR-002 and plan §Source Code record scripts/python/script-interface-check.py as the sole provenance consumer, but scripts/python/script_interface_cli.py:139 defines EXCEPTION_LIMBS a second time and .specify/glossary.md:146 still points the term's meaning at the old anchor (disclosed only by tasks.md).`
- **Disposition**: already disclosed at the tasks stage (out-of-plan premises) and carried by tasks T010 (second definition point) and T021 (glossary live pointer). This stage converts it into requirement-level traceability rows CHK038/CHK010; it does not edit the requirements and does not halt.
- No other anomaly; no in-passing correction was needed in this stage.