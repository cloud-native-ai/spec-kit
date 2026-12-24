# Analyze R2 Findings — package `r2-a1` (line 136-sdd-loop-efficiency, round 2, full re-run)

- Read domain: `requirements.md`, `checklists/requirements.md`, `checklists/requirements-quality-2026-12-23.md`, `.specify/features.md` (header + 136 row), `.specify/features/136-sdd-loop-efficiency.md`.
- R2 nature: full re-adjudication of CRITICAL/HIGH/MEDIUM/LOW (no untouched-domain reuse; repair-r1 touched 3/3 domains + cross-artifact contract surfaces).
- Known registered item: PD/CB/PA/TI prefix clause_extract read seam (`md-none`) is covered by register `REC-080-03` and plan R-13/PA13; per assignment it is NOT raised as a new finding here.

## New Findings (R2)

### a1-F003 — `carried-open`
- **id**: a1-F003 (carried-open)
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/specs/136-sdd-loop-efficiency/requirements.md:206` (vs `:204`, `:246`, `:296`, `:179`, `:359`)
- **statement**: FR-008 still labels all 7 handoff fields — including `spine_next_action` — as the "完整必填键" (complete required keys) fixture set, conflicting with FR-006, SC-002, A-05, Edge Cases and Clarifications, which require exactly six keys and classify `spine_next_action` as an unknown `spine_*` key that is retained without violation.
- **evidence**: Line 206: "以夹具用完整必填键（`spine_schema: v1`、`spine_state: reentry-required`、`spine_stage`、`spine_attempt`、`spine_last_verdict`、`spine_evidence`、`spine_next_action` [[STR-011]]）验证……`check-spine` 判定 `result=pass`". Contrast line 204 FR-006 ("未知 `spine_*` 键被保留且不报违规"), line 296 SC-002 ("必填键 `spine_schema: v1`/`spine_state`/`spine_stage`/`spine_attempt`/`spine_last_verdict`/`spine_evidence`，`next_action` 写 `spine_next_action`"), line 179 Edge Cases (six missing-required keys; `spine_next_action` unknown-key rule), line 246 A-05, line 359 Clarifications.
- **recommendation**: Reword FR-008 to separate the six required keys from the additionally attached unknown key `spine_next_action` (e.g. "完整必填键 + 未知键 `spine_next_action`"), or drop "必填" for the 7-key fixture list.

### a1-F004 — `carried-open`
- **id**: a1-F004 (carried-open)
- **severity**: MEDIUM
- **category**: ambiguity / underspecification
- **artifact**: `.specify/specs/136-sdd-loop-efficiency/requirements.md:178`, `:207`, `:210`, `:363`; partial mitigation at `:170`
- **statement**: Repair-r1 added the overlap rule (file-level intersection or containment, with intersection-path evidence) at Edge Cases:170, but "归一化后" used by the merge whitelist (FR-012:210), Edge Cases:178 and Clarifications:363 still has no defined normalization rule; WG-19 admission (FR-009:207/FR-010:208) still says only "文件级两两不相交" without a normalization reference.
- **evidence**: Line 170: "`owned_paths` 有任意文件级交集或包含关系 → 不得并行，记录 `write-conflict` 与相交路径集合证据" (overlap half now defined). Lines 178/210/363 repeat "`owned_paths` 归一化后" with no definition (repo-root-relative POSIX path? strip `./`? resolve `..`? trailing slash?).
- **recommendation**: Define normalization once (e.g. repo-root-relative POSIX path, no leading `./`, `..` resolved/rejected) and reference it from FR-009/FR-010/FR-012, Edge Cases:170/178 and Clarifications:363.

### a1-R2-F001
- **id**: a1-R2-F001
- **severity**: MEDIUM
- **category**: inconsistency
- **artifact**: `.specify/features/136-sdd-loop-efficiency.md:47`, `:68`, `:72` vs `:91`; `.specify/features.md:6`, `:144`
- **statement**: The Expected Artifact Set member count diverges across the two registry carriers and within the feature detail: the plan narrative declares 50 members (including 3 `handoff-governance` members), while the Status Tracking plan row and the index header row still record 47 members without `handoff-governance`.
- **evidence**: Detail:47 "EAS（standard，50 成员）：11 standard-spec-stage + 13 源/文档 + 11 镜像 + 4 新守卫 + 6 既有测试修改 + 2 lifecycle-target + 3 handoff-governance" (=50); detail:68 "standard EAS of 50 members（含 3 handoff-governance）"; detail:72 "50 成员 = 11 standard-spec-stage + 24 feature-delivery [13 源/文档 + 11 镜像] + 10 pinned-test + 2 lifecycle-target + 3 handoff-governance" (=50). Contrast detail:91 "EAS standard 47 成员（13 源/文档 + 11 镜像 + 4 新守卫 + 6 既有测试 + 11 standard + 2 lifecycle）" (=47); features.md:6 and :144 "EAS standard 47 成员（11 standard-spec-stage + 24 feature-delivery [13 源/文档 + 11 镜像] + 10 pinned-test + 2 lifecycle-target）" (=47). Also checklist context line 7 (`checklists/requirements-quality-2026-12-23.md:7`) records 47 as a pre-repair snapshot.
- **recommendation**: Update detail:91 and features.md:6/:144 to 50 members including the 3 handoff-governance members (11+24+10+2+3), or record the amendment explicitly in the status/index notes.

### a1-F005 — `carried-open`
- **id**: a1-F005 (carried-open)
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/136-sdd-loop-efficiency/checklists/requirements.md:21` vs `requirements.md:82-84`, `:98-101`, `:115-118`, `:132-133`, `:147-149`, `:163-164`
- **statement**: The requirements-stage checklist still claims 6 user stories contain 20 Given/When/Then acceptance scenarios; `requirements.md` contains 18.
- **evidence**: Counted scenario lines: US1 82–84 (3), US2 98–101 (4), US3 115–118 (4), US4 132–133 (2), US5 147–149 (3), US6 163–164 (2) = 18. Checklist line 21: "6 个用户故事共 20 条 Given/When/Then 场景".
- **recommendation**: Correct the checklist count to 18 (or add the missing scenarios if 20 was intended).

### a1-F006 — `carried-open`
- **id**: a1-F006 (carried-open)
- **severity**: LOW
- **category**: inconsistency
- **artifact**: `.specify/specs/136-sdd-loop-efficiency/checklists/requirements.md:38` vs `.specify/features/136-sdd-loop-efficiency.md:8`, `:29`, `:89`
- **statement**: Recorded `pre-analyze-check.py --stage requirements` readings still disagree for the same stage: `errors=0 / advisories=21` in the checklist gate note versus `0 error / 0 advisory ... feature detail 建立后复核` in the feature detail.
- **evidence**: Checklist:38 "decision=pass（`errors=0` / `advisories=21` / `fr=23` / `sc=8` / `files=2`）"; detail:8 ":pre-analyze --stage requirements decision=pass（0 error / 0 advisory，feature detail 建立后复核）"; detail:29 "decision=pass（0 error / 0 advisory，feature detail 建立后复核；fr=23 sc=8）"; detail:89 "(0 error / 0 advisory after detail)".
- **recommendation**: Re-run `pre-analyze-check.py --stage requirements` once and record the single actual reading (or state the run timestamp/order that explains the difference).

### a1-F007 — `carried-open`
- **id**: a1-F007 (carried-open)
- **severity**: LOW
- **category**: inconsistency / feature metadata
- **artifact**: `.specify/features.md:6` (header Last Updated) vs `:144` (136 row)
- **statement**: The feature index header Last Updated log still ends at the 136 plan entry and lacks the 136 checklist stage entry that the 136 row itself records.
- **evidence**: Header line 6 ends with "…2026-12-23（136 plan 落账：… Total Features 128 不变）" with no "136 checklist 落账" entry; row line 144 includes "2026-12-23（checklist 落账：新增 dated `checklists/requirements-quality-2026-12-23.md` …）".
- **recommendation**: Append the 136 checklist entry to the index header Last Updated log for parity with the row record.

## Carried Dispositions

| R1 id | R1 severity | Disposition | Evidence (line-anchored) |
|-------|-------------|-------------|--------------------------|
| a1-F001 | HIGH | fixed | `requirements.md:202` FR-004 now names both hosts (`tests/integration/test_skill_delegation_postprocessing.py` and `tests/contract/test_skill_delegation_owner_contract.py`); same at `:190`, `:219` (FR-021), `:295` (SC-001). |
| a1-F002 | HIGH | fixed | `requirements.md:302` SC-008 allowed-delta now has class (a) EAS incl. 3 `handoff-governance`, class (c) 094 handoff-governance artifacts (anchor.md/team.md/handoff.md/writeback/), class (d) enumerated closed prefixes for wrap-up records; detail `:47/:68/:72` declare the 3 handoff-governance members. |
| a1-F003 | MEDIUM | deferred | Still open: `requirements.md:206` labels 7 keys incl. `spine_next_action` as "完整必填键"; conflicts with `:204`, `:179`, `:246`, `:296`, `:359` (six required + unknown retained key). |
| a1-F004 | MEDIUM | deferred | Partially addressed: overlap rule added at `requirements.md:170` (intersection or containment + intersection-path evidence), but normalization rule for "归一化后" still undefined at `:178`, `:210`, `:363`. |
| a1-F005 | LOW | deferred | Still open: `checklists/requirements.md:21` says 20 Given/When/Then scenarios; `requirements.md` has 18 (`:82-84`, `:98-101`, `:115-118`, `:132-133`, `:147-149`, `:163-164`). |
| a1-F006 | LOW | deferred | Still open: `checklists/requirements.md:38` records `advisories=21`; feature detail `:8/:29/:89` records `0 error / 0 advisory`. |
| a1-F007 | LOW | deferred | Still open: `.specify/features.md:6` header lacks the 136 checklist entry present in row `:144`. |

COUNTS: C=0 H=0 M=3 L=3
CARRIED: fixed=2 deferred=5 rejected=0
