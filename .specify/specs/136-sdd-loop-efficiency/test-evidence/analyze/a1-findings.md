# Analyze Findings — package `analyze-a1` (round 1)

- Line: `136-sdd-loop-efficiency` / Run: `r20261222T154500Z-136a`
- Worker: SDD Analysis Worker (read-only, isolated)
- Read domain (analyzed artifacts): `.specify/specs/136-sdd-loop-efficiency/requirements.md`; `.specify/specs/136-sdd-loop-efficiency/checklists/requirements.md`; `.specify/specs/136-sdd-loop-efficiency/checklists/requirements-quality-2026-12-23.md`; `.specify/features.md` (header + feature 136 row); `.specify/features/136-sdd-loop-efficiency.md`
- Calibration references: `.specify/skills/internal/analyze-artifacts/SKILL.md`; `.specify/skills/internal/analyze-artifacts/references/detection-and-severity.md`
- Out-of-band anomalies: 未发现异常

## Deterministic checks performed (recomputable)

- `**Input**` window (line 18, between `User description: "` and line-final closing quote): 283 chars / 453 UTF-8 bytes / SHA-256 `f7c47ced7da9c563e33ece6ffbba9362073784e0766e46e16e278423e6ff2ade` — matches FR-001 / SC-008 / feature detail claims exactly.
- Definitions: FR-001…FR-023 contiguous (23); SC-001…SC-008 contiguous (8; Path final 5 / supporting 3); STR-001…STR-013 contiguous (13), every `[[STR-NNN]]` reference resolves, no unused STR.
- Acceptance scenarios: 18 total across 6 user stories (US1 3, US2 4, US3 4, US4 2, US5 3, US6 2) — see a1-F005.
- Quality checklist `requirements-quality-2026-12-23.md`: 40 CHK items, all anchors resolve to FR-001…FR-023 / SC-001…SC-008 (fr_cov 23/23, sc_cov 8/8).
- Registry: `.specify/features.md` 128 data rows = `**Total Features**: 128`; feature 136 row present, Status `Planned`, Spec Path `.specify/specs/136-sdd-loop-efficiency/requirements.md`, includes dated checklist note; 135 has no row.
- Three feature-binding carriers: ID/name agree (`requirements.md` Related Feature, `features.md` 136 row, `features/136-sdd-loop-efficiency.md`); Status in registry row and detail file = `Planned`.

## Findings

### a1-F001
- **severity**: HIGH
- **category**: inconsistency / coverage gap (pin-host obligation)
- **artifact**: `.specify/specs/136-sdd-loop-efficiency/requirements.md:202` (FR-004), `:219` (FR-021), `:295` (SC-001) vs `.specify/features/136-sdd-loop-efficiency.md:8,36,48,68,73,91` and `checklists/requirements-quality-2026-12-23.md:88`
- **statement**: Requirements name only one stage-prompts SHA-256 re-pin host, while the feature detail declares two hosts — the second pin host `test_skill_delegation_owner_contract.py` is absent from FR-004 / FR-021 / SC-001.
- **evidence**: FR-004/FR-021/SC-001 cite only `tests/integration/test_skill_delegation_postprocessing.py`; feature detail line 48 records F-1 as "两处 stage-prompts SHA-256 新值重钉 `test_skill_delegation_postprocessing.py` + `test_skill_delegation_owner_contract.py`"; quality checklist line 88 (CHK008) records `test_skill_delegation_owner_contract.py` has 0 hits in requirements and is named only by plan PA7.
- **recommendation**: Update `requirements.md` FR-004, FR-021 and SC-001 (and SC-007 if referenced) to name both SHA-256 pin hosts, or correct the feature detail / plan F-1 if only one host is factual. Requirements and plan must agree before tasks/implement.

### a1-F002
- **severity**: HIGH
- **category**: ambiguity / underspecification (containment claim, SC-008 allowed-delta set)
- **artifact**: `.specify/specs/136-sdd-loop-efficiency/requirements.md:302` (SC-008) and `checklists/requirements-quality-2026-12-23.md:75,88`
- **statement**: SC-008's allowed-delta set does not classify the 094 handoff archive artifacts, and "阶段 wrap-up 记录类" has no enumerated referent, so the containment claim is not mechanically derivable for known files in this line's diff.
- **evidence**: SC-008 enumerates the spec-subtree class only under `.specify/specs/136-sdd-loop-efficiency/` (`test-evidence/`, `checklists/`, `checkpoints/`, `notes/`, `journal.md`, `verification.md`, `requirements.md`) plus generic "阶段 wrap-up 记录类"; quality checklist line 75 (CHK040) names `.specify/anchoring/…/anchor.md`, `.specify/teams/…/team.md`, `handoff.md`, `handoff-territory-check.txt` and line 88 records them as 0 hits in plan EAS. These paths are outside the enumerated spec subtree, leaving their allowed-set membership undecidable for two reviewers.
- **recommendation**: In `requirements.md` SC-008, explicitly add/classify the handoff/registry governance artifacts created by this line (e.g. a named class with path prefixes under `.specify/anchoring/` and `.specify/teams/`) or add them to the plan EAS; define the "阶段 wrap-up 记录类" referent (path set) so the allowed-delta set is mechanically derivable.

### a1-F003
- **severity**: MEDIUM
- **category**: inconsistency (required-key terminology / fixture expectation)
- **artifact**: `.specify/specs/136-sdd-loop-efficiency/requirements.md:206` (FR-008), compared with `:204` (FR-006), `:246` (A-05), `:179` (Edge Cases), `:296` (SC-002), `:359` (Clarification Q2)
- **statement**: FR-008 labels `spine_next_action` as one of the "完整必填键" (7 keys) accepted by `check-spine`, conflicting with the other requirement text that defines six required keys and treats `spine_next_action` as an unknown retained `spine_*` key.
- **evidence**: FR-008 says "夹具用完整必填键（`spine_schema: v1`、`spine_state: reentry-required`、`spine_stage`、`spine_attempt`、`spine_last_verdict`、`spine_evidence`、`spine_next_action` [[STR-011]]）验证 ... `check-spine` 判定 `result=pass`"; Clarification Q2 and Edge Cases line 179 specify required keys = `spine_schema` / `spine_state` / `spine_stage` / `spine_attempt` / `spine_last_verdict` / `spine_evidence` and state unknown `spine_*` keys (including `spine_next_action`) are retained without violation (non-`spine_` keys fail).
- **recommendation**: Reword FR-008 to separate "完整必填键（6 键）" from "`spine_next_action`（未知 `spine_*` 键，保留不报违规）"; ensure the guard fixture asserts six required keys and does not assert `spine_next_action` as required.

### a1-F004
- **severity**: MEDIUM
- **category**: ambiguity / underspecification (path disjointness and whitelist normalization)
- **artifact**: `.specify/specs/136-sdd-loop-efficiency/requirements.md:207` (FR-009), `:210` (FR-012), `:170` (Edge Cases); `checklists/requirements-quality-2026-12-23.md:47` (CHK021)
- **statement**: `owned_paths` "文件级两两不相交" and "归一化后" have no defined normalization or overlap rule, so the WG-19 admission and merge-whitelist decisions are not reproducible between reviewers/fixtures.
- **evidence**: FR-009 requires pairwise file-level disjointness without defining normalization; FR-012 requires `owned_paths` "归一化后" under `.specify/specs/<feature-spec-dir>/` or `docs/` without stating the normalization (repo-root relative POSIX, `.`/`..` collapsing, trailing slash, directory-prefix containment); Edge Cases line 170 mentions intersection/containment only; checklist CHK021 raises the same missing normalization/containment criteria.
- **recommendation**: Add a concrete normalization and overlap rule to FR-009 / FR-012 (or an explicit pointer to a single owner with that rule): paths normalized to repo-root-relative POSIX form, dot segments collapsed, no trailing slash, identical or ancestor/descendant directory-prefix paths count as conflict, and the intersection path set is recorded as evidence for `write-conflict`.

### a1-F005
- **severity**: LOW
- **category**: internal inconsistency (count drift)
- **artifact**: `.specify/specs/136-sdd-loop-efficiency/checklists/requirements.md:21` vs `.specify/specs/136-sdd-loop-efficiency/requirements.md` § User Scenarios & Testing (`:72-164`)
- **statement**: The requirements-stage checklist claims 6 user stories contain 20 Given/When/Then acceptance scenarios; the requirements file contains 18.
- **evidence**: Counted numbered `**Given**` acceptance items: US1 3 (`:82-84`), US2 4 (`:98-101`), US3 4 (`:115-118`), US4 2 (`:132-133`), US5 3 (`:147-149`), US6 2 (`:163-164`) = 18, not 20.
- **recommendation**: Correct the count in `checklists/requirements.md:21` to 18 (or add the two missing scenarios to `requirements.md` if 20 was intended).

### a1-F006
- **severity**: LOW
- **category**: inconsistency (recorded gate reading)
- **artifact**: `.specify/features/136-sdd-loop-efficiency.md:8,89` vs `.specify/specs/136-sdd-loop-efficiency/checklists/requirements.md:38`
- **statement**: Recorded pre-analyze gate readings for the same command/stage disagree (`0 error / 0 advisory after detail` vs `errors=0 / advisories=21`) without an explanation of run scope or content change.
- **evidence**: Feature detail line 8 and status-tracking line 89 record `pre-analyze-check.py --stage requirements --repo .` decision=pass "0 error / 0 advisory（feature detail 建立后复核）"; checklist requirements line 38 records clarify rerun of the same command (`--stage requirements --repo .`) decision=pass with `errors=0 / advisories=21` (missing-path advisories for planned guard modules/paths).
- **recommendation**: Reconcile the two records in `features/136-sdd-loop-efficiency.md` (cite run/stage time and actual `advisories=21` clarify reading, or explain the delta) so only one accurate reading is presented per run.

### a1-F007
- **severity**: LOW
- **category**: governance / stage-recording drift
- **artifact**: `.specify/features.md:6` (header Last Updated) vs `.specify/features.md:144` (feature 136 row)
- **statement**: The feature index header Last Updated log records 136 requirements/clarify/plan stage entries but lacks the 136 checklist stage entry that is present in the feature 136 row, leaving index header metadata stale relative to the row.
- **evidence**: Grep on `.specify/features.md`: line 6 contains `136 requirements 落账`, `136 clarify 落账`, `136 plan 落账` but no 136 checklist entry / no `requirements-quality-2026-12-23`; line 144 (136 row) contains the checklist stage note (`requirements-quality-2026-12-23`, 40 CHK / Planned / Total Features 128).
- **recommendation**: Append the dated 136 checklist note to the `.specify/features.md` header `**Last Updated**` line (line 6) in the same convention as the prior 136 stage entries, or record the agreed exception if the header is not a stage carrier.

COUNTS: C=0 H=2 M=2 L=3 TOTAL=7
