# Feature Reference — FR → Clause / SC → Evidence

**Feature**: 128-requirements-sc-acceptance → Feature 128 Requirements SC Acceptance（需求模板与 SC 验收门） | **Spec**: `requirements.md`

## FR → Clause map

| FR | Clause(s) | Deliverable |
|----|-----------|-------------|
| FR-001 | C-401 | `requirements.md` `**Input**` verbatim + `test-evidence/verbatim-check.txt` |
| FR-002 | C-101, C-102 | requirements template three sections + guidance + mirror |
| FR-003 | C-103, C-104, C-109 | `validate-requirements.py` label `assumptions-required` + declared-class scope + corpus safety |
| FR-004 | C-105 | Open Questions optional/non-blocking + checklist item |
| FR-005 | C-106 | Architecture optional requirement-level + plan ownership |
| FR-006 | C-107 | workflow/docs wiring + preserved pins |
| FR-007 | C-104, C-108, C-109 | contract tests (template/validator fixtures/pin/legacy) |
| FR-008 | C-201, C-202, C-203, C-204 | technology-agnostic exception owner section + class scope + three boundaries + class switch |
| FR-009 | C-205 | consumer surfaces class-scoped wording / pointers |
| FR-010 | C-204, C-206 | guard tests + execution/expression sample judgments + class lookup |
| FR-011 | C-301, C-302 | coverage semantics owner + blocking failures naming SC ids |
| FR-012 | C-302, C-303 | plan template `## Success Criteria Acceptance Coverage` mapping section |
| FR-013 | C-306 | requirements-side SC citation guidance + ref-resolvable |
| FR-014 | C-303, C-304, C-305, C-309 | gate wiring into existing plan entry + roster + skill step |
| FR-015 | C-307, C-308 | gate test matrix + fixture compatibility |
| FR-016 | C-305, C-402 | adjacent four points boundary, zero change to owner rule paragraphs |
| FR-017 | C-201, C-301, C-403 | single owner / pointer-not-copy, definition count = 1 |
| FR-018 | C-102, C-404 | framework source + mirrors + `specify init` distribution |
| FR-019 | C-308, C-405 | pinned tests same-trip maintenance + single test entry |
| FR-020 | C-406 | zero new mechanism + scanner baseline unchanged |
| FR-021 | C-407, C-409 | writing discipline + closed-set claim form |
| FR-022 | C-109, C-205, C-308, C-309, C-408, C-409, C-410 | scope closure + existing-safety + plan-stage boundary |

## SC → Evidence map

| SC | Evidence | Source |
|----|----------|--------|
| SC-001 | template structure assertion + validator red/green fixture rc + mirror cmp + affected pin re-pin + corpus 49/49 reading | `tests/contract/test_requirements_sections_contract.py`; `test_requirements_checker.py` pin; `test-evidence/plan-baseline.txt` |
| SC-002 | owner section assertion (class scope + three conditions) + consumer surface text/pointer assertions + two sample judgments + class lookup | `tests/contract/test_tech_agnostic_exception_contract.py`; `tests/fixtures/requirements-sc-acceptance/class/` |
| SC-003 | plan gate fixture matrix (pass/missing/unknown/empty/invalid scenario locator/dup/prose-only/no-SC/determinism/both classes) + roster & operator-row assertions + plan-stage evidence | `tests/contract/test_sc_acceptance_gate_contract.py`; `tests/fixtures/requirements-sc-acceptance/gate/` |
| SC-004 | adjacent four points anchor assertions + single-owner definition-point search + pointer resolution | `tests/contract/test_requirements_sc_scope_contract.py`; change-set classification |
| SC-005 | `sync-mirrors.py --check` zero new drift + mirror `cmp` + `copy_local_templates` fresh fixture + pinned test re-pin + failure-name diff `comm -13` empty | `tests/contract/test_requirements_sc_scope_contract.py`; `test-evidence/plan-baseline.txt`; implement evidence |
| SC-006 | verbatim comparison of `**Input**` against dispatch brief §1 | `test-evidence/verbatim-check.txt` |
| SC-007 | change-set classification against Expected Artifact Set ∪ evidence sink (baseline = feature base commit `3152eaa216f281b881e5df14ca68180fac3e142c`) + structural invariants | `plan.md` § Expected Artifact Set; change-set manifest |
| SC-008 | zero-new-mechanism structural search + `scan-confirmation-gates.py` reading (30/0 baseline) + bilingual/comprehension/naming checks | `tests/contract/test_requirements_sc_scope_contract.py`; `test-evidence/plan-baseline.txt` |
| SC-009 | definition-point counts (=1) + pointer resolution + existing owner body untouched assertions (except designated added sections/pointers and the C-205 consumer-surface line rewrites) | `tests/contract/test_requirements_sc_scope_contract.py`; pointer/definition-point search |
| SC-010 | declared-class corpus zero new failures (49/49 incl. this spec; 48/48 baseline) + legacy exemption + existing specs unchanged + regression checks | `tests/contract/test_requirements_sections_contract.py`; `test-evidence/plan-baseline.txt` |

## Counts

- FR → clause coverage: 22/22 FRs mapped; 4 contracts (C-101…C-109, C-201…C-206, C-301…C-309, C-401…C-410).
- SC → evidence coverage: 10/10 SCs mapped.
- Unmapped clauses: 0.
