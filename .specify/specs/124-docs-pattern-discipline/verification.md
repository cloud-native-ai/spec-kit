# Verification Log — 124-docs-pattern-discipline

<!--
  Owner of the field schemas: shared/workflow/acceptance-hardening.md § Verification Vocabulary.
  This file is the implement-stage carrier. PKG-1 (T001–T011) writes the baseline block and the
  red-run record; smoke fields, SC rows and the completion-gate readings are filled by the
  remaining packages (T026 / T033 / T034) over the same file.
-->

# -- Baseline (recorded before the first /speckit.implement edit) --

baseline_commit=2d84fbbc0
baseline_date=2026-12-11
baseline_branch=124-docs-pattern-discipline
baseline_tree_clean=clean

# -- Red-run record (labeled blocks; one per red-first observation) --

## Red-run record — tests/contract/test_docs_pattern_discipline.py (five mechanical faces)

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 PYTHONDONTWRITEBYTECODE=1 bash scripts/bash/run-tests.sh -p no:cacheprovider --names-out .specify/.tmp/pkg1/red-names.txt tests/contract/test_docs_pattern_discipline.py
red_run_exit_code=1
red_run_failing_count=4
red_run_failing_names=tests/contract/test_docs_pattern_discipline.py::test_face3_declaration,tests/contract/test_docs_pattern_discipline.py::test_face4_source_pointer,tests/contract/test_docs_pattern_discipline.py::test_owner_landmarks_r1,tests/contract/test_docs_pattern_discipline.py::test_owner_landmarks_r2
red_run_evidence_path=.specify/specs/124-docs-pattern-discipline/test-evidence/red-first-2026-12-11.txt

# -- Single-owner readings (T018; full record in test-evidence/single-owner-readings.txt) --

sc001_r1_normative_body_non_exempt_count=1 (docs/concepts/documentation-model.md § R1; all other hits exempt (ii)/(iii)/(iv))
sc002_r2_normative_body_non_exempt_count=1 (docs/concepts/documentation-model.md § R2; same exception pattern)
sc006_positive_ownership_sentences_non_exempt=1 (owner page line 135; the role sentence line 136 is negative and not counted)
wiring_additive_form=PASS (template pure insert of one `###` subsection; create-docs one new non-numbered paragraph + two clause insertions with original line spans intact; improve-docs pure insertions)
structural_invariants=template `## ` six-section order intact; create-docs baseline numbered items = 5; improve-docs single-document and never-create/move/archive literals present
