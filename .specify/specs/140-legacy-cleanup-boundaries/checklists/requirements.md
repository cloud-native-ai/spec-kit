# Specification Quality Checklist: Legacy Cleanup Boundaries（遗留清理边界补齐）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-25
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] Implementation details follow the class-scoped rule: `execution`-class spec may name acceptance-surface technical carriers (decision-function/authorization-region anchors, closed value domains and predicates, path patterns, digest constants) with measurable results; no `expression`-class leakage
- [x] Focused on user value and business needs (closing four legacy-cleanup boundary gaps without touching user content, with explicit supersession of the 138 FR-005 directory clause)
- [x] Written for non-technical stakeholders (Overview, user stories, closed-domain tables and Assumptions give plain-language terms; machine-contract rows are labeled)
- [x] All mandatory sections completed (Related Feature, User Scenarios & Testing, Requirements, Success Criteria, Assumptions, Runtime Stack & Dependency Ownership, Execution Premises, Open Questions, Architecture)

## Requirement Completeness

- [x] No `[NEEDS CLARIFICATION]` markers remain
- [x] Requirements are testable and unambiguous (FR-001…FR-024 each carry MUST/MUST NOT with decidable predicates; closed kind/reason/roster/digest/pattern domains are owned in § 清理边界模型)
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (SC-009: base `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`, comparison unit repo-relative changed paths, allowed delta classes + structural invariants + complement assertion; owner `.specify/shared/guidelines/closed-set-claims.md`)
- [x] Success criteria are measurable (SC-001…SC-010 each state observable counts/sets/predicates/gate readings)
- [x] Success criteria follow the class-scoped technology-agnostic rule (`execution`-class criteria name acceptance-surface carriers and measurable results; owner `.specify/shared/guidelines/requirements-guidelines.md` § Technology-Agnostic Exception)
- [x] All acceptance scenarios are defined (6 user stories, 21 Given/When/Then scenarios; every defined SC-001…SC-010 is cited by at least one scenario)
- [x] Edge cases are identified (13 edge-case groups: directory-symlink with manifest entries, dangling symlinks, wrong directory suffix, manifest mismatch precedence, missing instruction reference, project-root candidate, settings.local.json blocking prune, active tool dirs, permission failure, dry-run/apply drift, partial legacy forms, duplicate roster copy, historical archive references)
- [x] Scope is clearly bounded (FR-012/FR-013 prune boundaries, FR-021 stage/history boundaries, FR-024 non-goals, § 清理边界模型 kind/reason closed sets)
- [x] Dependencies and assumptions identified (A-01…A-15; RS-001…RS-004; EP-001…EP-006)
- [x] Open Questions carries no blocking item and every entry has a disposition (Q-01 deferred to plan Fact Impact Sweep / Project Structure; Q-02 deferred to plan/implement docs evaluation; no blocking marker)
- [x] Architecture assertions each trace to an FR, SC or explicit constraint; plan references rather than repeats (section labeled requirement-level only, each bullet cites FR/SC)

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria (FR → SC mapping in acceptance scenarios; SC-001…SC-007 `final` cover the main journeys)
- [x] User scenarios cover primary flows (US1 agent residue, US2 ignore files and plain-file aliases, US3 empty-directory prune, US4 same-source/archive/idempotency/preservation naming, US5 138 FR-005 supersession + single-source + docs/tests, US6 requirements-stage gates + lifecycle carriers)
- [x] Feature meets measurable outcomes defined in Success Criteria (SC-001…SC-007 `**Path**: final`; SC-008…SC-010 `**Path**: supporting`; at least one final present)
- [x] Implementation details stay within the class-scoped exception: no `expression`-class leakage; technical carriers appear only on the execution acceptance surface

## Notes

- Deterministic checker first: `python3 .specify/scripts/python/validate-requirements.py .specify/specs/140-legacy-cleanup-boundaries/requirements.md` → `status: ok`; 7 labels pass (id-contiguous, doc-order, ref-resolvable, marker-count, dup-id, path-marker, assumptions-required); `0 error(s), 0 warning(s)`; scanned 403 lines, 34 definition rows (FR-001…FR-024 + SC-001…SC-010), 0 shared strings. Counts derive from the checker run recorded in `test-evidence/requirements-validator.txt`.
- Other gates (all recorded in `test-evidence/`): `flow-class-check.py --action lookup` → `flow_class=execution`, `flow_type=-`, `source=declaration` (before-declaration reading recorded in `flow-class-lookup-before.txt`); `pre-analyze-check.py --stage requirements` → `decision=pass`, 0 error / 0 advisory, fr=24 sc=10 (`pre-analyze.txt`); `decomposition-check.py --mode plan` → `decision=proceed`, fr_count=24 (`decomposition-plan.txt`); `overlap-check.py` → `decision=clear`, current_paths=0 (`overlap.txt`).
- Commission fidelity: `**Input**` payload verified 100 chars / 202 UTF-8 bytes / SHA-256 `94348a6962325f37e7feb7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf` against the brief §1 canonical repr; recomputation recorded in `test-evidence/verbatim-check.txt`.
- Three-section contract: `Assumptions` non-empty (A-01…A-15); `Open Questions` non-blocking with dispositions (Q-01/Q-02 deferred with owner and timing); `Architecture` requirement-level only with each assertion citing FR/SC.
- Historical verification (dated snapshot, `test-evidence/history-verification.txt`): 28-slug framework Agent template roster from all-history union equals the brief list; 9c5b6398f removed-product agent dirs each hold 25 files with the pinned filename patterns and 0 manifest entries (its 28 manifest entries are all under `.qoder/agents/`); 0d7519521 removed 75 manifest entries (100 → 25; 25 each from `.claude/agents`, `.github/agents`, `.opencode/agents`; `--numstat` 5/305 lines); `.claudeignore` and `.copilotignore` each have exactly 2 distinct historical digests with source commits.
- Registry count: base `.specify/features.md` 133 data rows / `**Total Features**: 133`; after adding Feature 140 the registry is 134 data rows / `**Total Features**: 134` (same pass); other feature rows/statuses untouched (`test-evidence/candidate-binding.txt`).
- Requirements stage is docs-only: E3 `not-run-docs-only` (six-field record in `test-evidence/requirements.jsonl`); no test suite or `--full` run; plan-owned files untouched (`PLAN-EDIT: none`).
- Items marked incomplete require spec updates before `/speckit.clarify` or `/speckit.plan` — none incomplete at this run.
