# Specification Quality Checklist: File Space-Time Coordinate（文件时空坐标）

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: 2026-12-23
**Feature**: [requirements.md](../requirements.md)

## Content Quality

- [x] Implementation details follow the class-scoped rule: `execution`-class spec may name acceptance-surface technical carriers (owner/fact/engine paths, `file://<filepath>@<hash>` protocol tokens, result/exit-code closed sets) with measurable results; no `expression`-class leakage
- [x] Focused on user value and business needs (usable bilingual term, unambiguous file-only coordinate, explicit old-format/selector rejection)
- [x] Written for non-technical stakeholders (Overview, user stories and Glossary/Shared Strings give plain-language terms; detailed machine contract is labeled)
- [x] All mandatory sections completed (Related Feature, User Scenarios & Testing, Requirements, Success Criteria, Assumptions, Runtime Stack, Execution Premises, Inherited Blockers, Shared Strings, Open Questions, Architecture)

## Requirement Completeness

- [x] No [NEEDS CLARIFICATION] markers remain
- [x] Requirements are testable and unambiguous (FR-001…FR-022 each carry MUST/MUST NOT with decidable conditions; FR-006/007/010/011/012/013 fix closed sets and grammar)
- [x] Stability / containment claims name a baseline referent and a derivable allowed-delta set (SC-009: baseline `2e4bfa60a…`, comparison unit, allowed-delta source formula, complement and invariants, failure conditions, recomputable commands; owner `.specify/shared/guidelines/closed-set-claims.md`)
- [x] Success criteria are measurable (SC-001…SC-010 each state observable guard/fixture/command outcomes)
- [x] Success criteria follow the class-scoped technology-agnostic rule (`execution`-class criteria name acceptance-surface carriers and measurable results; owner `.specify/shared/guidelines/requirements-guidelines.md` § Technology-Agnostic Exception)
- [x] All acceptance scenarios are defined (6 user stories, 22 Given/When/Then scenarios; every defined SC-001…SC-010 is cited by at least one scenario)
- [x] Edge cases are identified (13 edge-case groups: `@` split, literal `#`/`%` zero-escaping and selector forms, prefix anomalies, path safety, hash tokens, old format/selector regression, object types, repo state, fact/contract, glossary, lifecycle count correction, 135/136 history read-only, stage boundary)
- [x] Scope is clearly bounded (Out of Scope section + FR-022 non-goals + FR-018 historical read-only)
- [x] Dependencies and assumptions identified (A-01…A-18; RS-001…RS-007; EP-001…EP-007)
- [x] Open Questions carries no blocking item and every entry has a disposition (Q-01, Q-02 both `deferred` — owner `/speckit.plan`; no blocking marker)
- [x] Architecture assertions each trace to an FR, SC or explicit constraint; plan references rather than repeats (section labeled requirement-level only, each bullet cites FR/SC)

## Feature Readiness

- [x] All functional requirements have clear acceptance criteria (FR → SC mapping in acceptance scenarios; SC-001…SC-005 final-path cover main journeys)
- [x] User scenarios cover primary flows (US1 terminology/prefix, US2 file-only/selector removal, US3 format/roundtrip/old-format rejection, US4 engine/closed sets/fact, US5 in-place reuse evolution, US6 fidelity/lifecycle/scope)
- [x] Feature meets measurable outcomes defined in Success Criteria (SC-001…SC-005 `**Path**: final`; SC-006…SC-010 `**Path**: supporting`)
- [x] Implementation details stay within the class-scoped exception: no `expression`-class leakage; technical carriers appear only on the execution acceptance surface

## Notes

- Deterministic checker first: `python3 .specify/scripts/python/validate-requirements.py .specify/specs/137-file-spacetime-coordinate/requirements.md` → `status: ok`; 7 labels pass (id-contiguous, doc-order, ref-resolvable, marker-count, dup-id, path-marker, assumptions-required); `0 error(s), 0 warning(s)`; scanned 407 lines, 32 definition rows (FR-001…FR-022 + SC-001…SC-010), 8 shared strings (clarify 2026-12-23 removed obsolete STR-009/STR-010 after adopting the zero-escaping closed set).
- Clarify 2026-12-23 (Mode A, 10 appended rulings): last-`@` split confirmed; zero-escaping closed set adopted (`filepath` literal for `#`/`:`/`@`/`%`/space/Unicode; no percent encode/decode layer; obsolete STR-009 `%25`/STR-010 `%23` removed); result categories stay at 9 (removed `anchor-unresolvable`/`content-mismatch`); `content_identity` removed from model/engine (unknown structured key → exit 2); legacy `<40hex>:<path>` and selector-form inputs (trailing `#…` after hash / `[#<selector>]` as locator part) hard-rejected `invalid-locator` exit 1, while literal `#` inside `<filepath>` is a filename character; bilingual term aliases extended; fact `statement` pinned to 6 keys and `canonical_form_tokens` to `scheme_prefix` + `filepath_hash_separator`; time normalization and glossary in-place update confirmed; Feature 137 carriers stay Draft with Total Features 130 and 135/136 untouched. `**Input**` unchanged (195 chars / 423 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898`).
- Three-section contract: `Assumptions` non-empty (A-01…A-18); `Open Questions` non-blocking with dispositions (Q-01/Q-02 `deferred` to plan); `Architecture` requirement-level only with each assertion citing FR/SC.
- Commission fidelity: `**Input**` payload verified 195 chars / 423 UTF-8 bytes / SHA-256 `08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898` against the brief canonical repr; recomputation recorded in `test-evidence/verbatim-check.txt`.
- In-passing correction disclosed: `.specify/features.md` at base `2e4bfa60a` has 129 data rows / `**Total Features**: 129`, not the brief's stated 128; after adding Feature 137 the header is corrected to 130 in the same pass (A-18; `test_registry_completeness.py::test_c3_features_header_count_matches_rows`).
- Items marked incomplete require spec updates before `/speckit.clarify` or `/speckit.plan` — none incomplete at this run.
