# Verification — 120-pinning-methodology

**Stage**: implement · **Started**: 2026-12-04
**Entry commit**: `2fff18337a440182aca049c3e861d7b4ef8e0a09` · **Test budget**: E2 full-suite baseline in `.specify/state/120-pinning-methodology.md` `<!-- test-budget:begin -->` (`rc=1 passed=10588 failed=226`, `.specify/specs/120-pinning-methodology/baseline-failed.txt`)
**Premise drift**: task-row premises were re-measured at generation HEAD `fb62a6519`; the captured referent is `2fff18337` (7 record/registry-only commits later). Every task-row premise re-verified at the captured referent in `notes/pre-change-measurements.md` — no reading moved.
**Vocabulary**: red-run blocks below use the owner schema of `shared/workflow/acceptance-hardening.md` § Verification Vocabulary (this file does not restate it). SC status rows land at T035.

## Red-run record — 2026-12-04T02:26:31Z (red-first guard batch before any story implementation)

red_run_command=SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/integration/test_pinning_fresh_init.py -q --names-out .specify/specs/120-pinning-methodology/test-evidence/red-first-guard-names.txt
red_run_exit_code=1
red_run_failing_count=73
red_run_failing_names=tests/contract/test_pinning_distribution.py::test_all_new_pointers_resolve; tests/contract/test_pinning_distribution.py::test_ambient_section_both_sides; tests/contract/test_pinning_distribution.py::test_command_template_pointers; tests/contract/test_pinning_distribution.py::test_framework_map_rows; tests/contract/test_pinning_distribution.py::test_inverse_samples[adherence-containment]; tests/contract/test_pinning_distribution.py::test_inverse_samples[ambient-section]; tests/contract/test_pinning_distribution.py::test_inverse_samples[command-template]; tests/contract/test_pinning_distribution.py::test_inverse_samples[framework-map-rows]; tests/contract/test_pinning_distribution.py::test_inverse_samples[pointer-resolver]; tests/contract/test_pinning_distribution.py::test_inverse_samples[second-evaluation-surface]; tests/contract/test_pinning_distribution.py::test_inverse_samples[section-count-literals]; tests/contract/test_pinning_distribution.py::test_inverse_samples[skill-surface]; tests/contract/test_pinning_distribution.py::test_mirror_pairs_identical; tests/contract/test_pinning_distribution.py::test_no_second_evaluation_surface; tests/contract/test_pinning_distribution.py::test_prompt_adherence_containment; tests/contract/test_pinning_distribution.py::test_section_count_literals_updated; tests/contract/test_pinning_distribution.py::test_skill_surface_pointers; tests/contract/test_pinning_owner_page.py::test_anti_pattern_closed_list; tests/contract/test_pinning_owner_page.py::test_bilingual_and_disambiguation; tests/contract/test_pinning_owner_page.py::test_boundary_109_pointer; tests/contract/test_pinning_owner_page.py::test_boundary_one_source_compatibility; tests/contract/test_pinning_owner_page.py::test_boundary_reanchoring_pointer; tests/contract/test_pinning_owner_page.py::test_counting_unit_declared; tests/contract/test_pinning_owner_page.py::test_disambiguation_anchors_resolve; tests/contract/test_pinning_owner_page.py::test_disclosure_and_precedence_present; tests/contract/test_pinning_owner_page.py::test_emphasis_definition_and_evidence_pointer; tests/contract/test_pinning_owner_page.py::test_form_rank_and_conflict_rule; tests/contract/test_pinning_owner_page.py::test_glossary_single_entry; tests/contract/test_pinning_owner_page.py::test_growth_rule_stated; tests/contract/test_pinning_owner_page.py::test_guidance_decision_branches; tests/contract/test_pinning_owner_page.py::test_guidance_no_literal_restatement; tests/contract/test_pinning_owner_page.py::test_inverse_samples[anti-pattern-closed-list]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[bilingual-and-disambiguation]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[boundary-109]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[boundary-one-source]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[boundary-reanchoring]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[counting-unit]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[disambiguation-anchors]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[disclosure-and-precedence]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[emphasis]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[form-rank]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[glossary-single-entry]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[growth-rule]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[guidance-branches]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[guidance-no-restatement]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[layer-no-restatement]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[layer-tokens]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[object-and-definition]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[observability]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[owner-declares-all-faces]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[owner-mirror-identity]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[pattern-no-closed-set]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[pattern-set]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[pin-forms]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[precedence-no-voting]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[second-definition-scan]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[threshold-literals]; tests/contract/test_pinning_owner_page.py::test_inverse_samples[token-projection]; tests/contract/test_pinning_owner_page.py::test_layer_section_has_no_mechanism_restatement; tests/contract/test_pinning_owner_page.py::test_layer_tokens_closed_set; tests/contract/test_pinning_owner_page.py::test_no_second_definition_scan; tests/contract/test_pinning_owner_page.py::test_no_threshold_literals; tests/contract/test_pinning_owner_page.py::test_object_and_definition_present; tests/contract/test_pinning_owner_page.py::test_observability_composition; tests/contract/test_pinning_owner_page.py::test_owner_declares_all_faces; tests/contract/test_pinning_owner_page.py::test_owner_mirror_identity; tests/contract/test_pinning_owner_page.py::test_pattern_no_closed_set_inline; tests/contract/test_pinning_owner_page.py::test_pattern_set_five_patterns; tests/contract/test_pinning_owner_page.py::test_pin_forms_closed_set; tests/contract/test_pinning_owner_page.py::test_precedence_no_voting_rule; tests/contract/test_pinning_owner_page.py::test_token_projection_paths_resolve; tests/integration/test_pinning_fresh_init.py::test_fresh_init_generator_emits_the_ambient_section; tests/integration/test_pinning_fresh_init.py::test_fresh_init_installs_the_three_documents
red_run_evidence_path=.specify/specs/120-pinning-methodology/test-evidence/red-first-guard-run.txt
red_first_labels=rf-owner-guards, rf-guidance-guards, rf-pattern-guards, rf-distribution-guards, rf-109-containment-guards, rf-fresh-init-guards
red_first_note=All 81 collected tests ran in one batch; the 73 failures are the artifact assertions (missing owner/guidance/pattern pages, missing wiring, absent ambient section, absent 109 pointer). The 8 greens are the sensitivity legs and the two already-satisfied policy checks (dated records, glossary senses, container baseline), enumerated in notes/red-first-evidence.md.

## Success Criteria — status (implement close-out, 2026-12-04; canonical carrier rows added at repair8, 2026-12-04)

<!-- The key=value block is the record (owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary;
     the closure judgement `scripts/python/closure-acceptance-check.py` parses these lines and nothing else).
     The human-readable view below is rendered FROM the block and must agree with it; where they disagree,
     the block wins and the view is stale. -->

SC-001_status=pass
SC-001_value=owner-core selection 49 passed; 6-face mutation drill (delete/weaken -> red, exact-reverse -> green), unrepaired mutation legs 0
SC-001_note=the owner page carries every FR-001 fact face as a decidable rule; evidence test-evidence/us1-green.txt, test-evidence/sc001-sc002-mutation-drill.txt

SC-002_status=pass
SC-002_value=anchored-definition duplicate count 0; planted duplication turns the guard red, removal turns it green
SC-002_note=second-definition scan uses the owner page's counting unit; evidence test-evidence/sc002-scan.txt

SC-003_status=pass
SC-003_value=guidance legs 4 passed; pattern-set legs 5 passed; example pointer list 0 unresolved
SC-003_note=FR-012 decision branches and the five patterns each carry criteria, a real example and an owner pointer; evidence test-evidence/us2-green.txt, test-evidence/us3-green.txt, test-evidence/sc003-example-pointers.txt

SC-004_status=pass
SC-004_value=distribution legs 76 passed + fresh-init 2 passed; mirror pairs cmp-identical; regen --check rc 0; framework-map 3 rows
SC-004_note=all product classes asserted (mirror pairs / generated artifacts / framework registration / no-mirror registration / fresh-init); evidence test-evidence/us4-green.txt, test-evidence/us4-instructions.txt, test-evidence/us4-mirror-parity.txt

SC-005_status=pass
SC-005_value=boundary/disambiguation/glossary/containment/second-evaluation legs 14 passed; 109 suites 77 passed with zero new failure names
SC-005_note=the 109-side byte diff is exactly the one added pointer line; evidence test-evidence/us5-green.txt, test-evidence/us5-109-failed.txt

SC-006_status=pass
SC-006_value=container audit delta 0 across the seven frozen lists; skill-shape exit 0; instructions section guards green; existing scanner findings zero new
SC-006_note=zero new member of FR-019's closed member set; evidence test-evidence/sc006-container-audit.txt, test-evidence/us4-shape.txt, test-evidence/polish-existing-gates.txt

SC-007_status=pass
SC-007_value=resolver legs 76 passed; unresolved pointers 0; dead-pointer inverse leg red
SC-007_note=every pointer added by this feature resolves at landing time; evidence test-evidence/us4-green.txt, test-evidence/sc003-example-pointers.txt

SC-008_status=pass
SC-008_value=self-scan zero anchored duplicates (SC-002 command); four surfaces present and pointer-connected
SC-008_note=dogfooding record per surface in test-evidence/sc008-dogfooding.txt; evidence test-evidence/sc008-dogfooding.txt, test-evidence/sc002-scan.txt

smoke_command=bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/integration/test_pinning_fresh_init.py -q
smoke_exit_code=0
smoke_evidence_path=.specify/specs/120-pinning-methodology/test-evidence/smoke.txt

RS-004_joint_acceptance=pass
RS-005_joint_acceptance=pass

### Human view (rendered from the block above)

- **SC-001** · Path: final · Status: pass — 49 passed; mutation drill 6/6 with exact-reverse restoration; evidence `test-evidence/us1-green.txt`, `test-evidence/sc001-sc002-mutation-drill.txt`.
- **SC-002** · Path: final · Status: pass — duplicate count 0; planted-duplication inverse leg (red → green on removal); evidence `test-evidence/sc002-scan.txt`.
- **SC-003** · Path: final · Status: pass — guidance 4 passed + pattern 5 passed; example pointers 0 unresolved; evidence `test-evidence/us2-green.txt`, `test-evidence/us3-green.txt`, `test-evidence/sc003-example-pointers.txt`.
- **SC-004** · Path: final · Status: pass — 76 passed + fresh-init 2 passed; mirrors byte-identical, `regen-command-copies.py --check` rc 0, framework-map 3 rows; evidence `test-evidence/us4-green.txt`, `test-evidence/us4-instructions.txt`, `test-evidence/us4-mirror-parity.txt`. The smoke record above is the three-module run over the feature's main flow; the executed run used the pinned interpreter via `SPECKIT_PYTHON` per § Environment Prerequisites (`tasks.md`), captured in `test-evidence/smoke.txt` (81 passed, rc 0).
- **SC-005** · Path: supporting · Status: pass — 14 passed + 109 suites 77 passed with 0 new failure names; evidence `test-evidence/us5-green.txt`, `test-evidence/us5-109-failed.txt`.
- **SC-006** · Path: supporting · Status: pass — seven-list container audit delta 0; `skill-shape.py` exit 0; section guards green; evidence `test-evidence/sc006-container-audit.txt`, `test-evidence/us4-shape.txt`, `test-evidence/polish-existing-gates.txt`.
- **SC-007** · Path: supporting · Status: pass — 76 passed with resolver + dead-pointer inverse leg; 0 unresolved; evidence `test-evidence/us4-green.txt`, `test-evidence/sc003-example-pointers.txt`.
- **SC-008** · Path: supporting · Status: pass — self-scan zero duplicates; per-surface record; evidence `test-evidence/sc008-dogfooding.txt`, `test-evidence/sc002-scan.txt`.
- **RS-004** joint acceptance: pass — the guards pass through the single test entry on CPython 3.11.11 (declared `>=3.8`); mirror pairs and the fresh-init fixture prove the delivery surface complete.
- **RS-005** joint acceptance: pass — `regen-command-copies.py --check` rc 0; fresh-init fixture 2 passed.

## Implementation Checkpoints

- Setup (T001–T005): evidence landing points created; mirror/copy/section/anchor baselines, the 109 containment baseline, the 46-file dated-record freeze and the seven container-audit lists frozen at the implementation entry (`8f8780fd9`).
- Foundational (T006–T009): three guard modules authored; red-first batch 73/81 red captured in one run (`de91c00f2`).
- US1 (T010–T013): owner page + mirror; owner-core selection 49 passed; SC-001/SC-002 mutation drill (6 faces) with exact-reverse restoration proof (`041256027`, `cc42ee33f`).
- US2 (T014–T016): guidance page + mirror; guidance legs green (`7e19e69cb`).
- US3 (T017–T019): pattern set + mirror; pattern legs green; example pointer list 0 unresolved (`be20b6cc6`).
- US4 (T020–T029): ambient section both sides (42/43), four wiring pointers + per-tool copies, framework-map three rows, mirror parity, fresh-init legs, container audit delta 0 (`eab74a06e`, `8851e9827`).
- US5 (T030–T032): exactly one added line in the 109 owner page (numstat 1/0; removal reproduces the baseline), mirror parity, boundary/containment legs green, 109 suites zero new failures (`85fcb365b`, `7ec5ab0e6`).
- Polish (T033–T035): touched existing guards zero new failures; quickstart S-1…S-8 executed; smoke rc 0; verification input assembled.