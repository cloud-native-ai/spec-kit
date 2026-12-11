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

# -- Smoke record (T026) --

smoke_command=env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_pattern_discipline.py
smoke_exit_code=0
smoke_evidence_path=.specify/specs/124-docs-pattern-discipline/test-evidence/green-run.txt

# -- Review dimensions (T027; NOT in pytest — never claimed as mechanically guaranteed) --

## Review dimensions

Owner of the dimension split: `contracts/guard-module.contract.md` § 评审维度. The six items below
were self-checked against the final tree and are recorded as review readings, not as mechanical
guarantees.

1. **Anchor completeness and stability (A-07)**: both contract anchors referenced by the wiring
   resolve to stable headings — `#r1-content-discipline` → `## R1 Content Discipline`,
   `#r2-navigation-and-index-discipline` → `## R2 Navigation and Index Discipline`
   (`docs/concepts/documentation-model.md`); the pointer lines in `templates/commands/docs.md`,
   `skills/external/create-docs/SKILL.md` and `skills/external/improve-docs/SKILL.md` carry those
   anchors. Fragments are stripped before the mechanical link check; anchor completeness stays a
   review dimension, not a guaranteed property.
2. **R1 semantic judgment (pattern vs concrete fact; mixed tables cell by cell)**: the R1 section's
   own text is pattern-level (definitions, dispositions, boundaries) and points at other owners
   (constitution X for reserved filenames; create-docs Desired-State Baseline for the directory
   taxonomy / notes lifecycle / root-entry registry) without re-listing them. The changed-set
   document's `Source:` examples sit inside fenced blocks (face-4). The semantic borderline cases
   (pattern paragraph vs an unpointed owner projection; a mixed table judged cell by cell) are
   judged here, not by pytest.
3. **Three-state table existence and state attribution (C-04)**: the R1 section carries the single
   three-state table with rows S1 (owner found ∧ drift = yes → pointer only), S2 (owner absent →
   MUST NOT enter), S3 (undecidable → conservative, same as S2). The guard reads only the two
   question landmarks, never the table body — table semantics belong to requirements FR-004 and to
   this review dimension.
4. **Projection freshness (C-05.3)**: the pointer grammar guarantees owner identifiability and path
   resolvability only; whether a shown projection has drifted since its owner changed is carried by
   R1 semantic review and subsequent reconcile runs — no mechanical freshness claim is made.
5. **Narrative consistency beyond the Map role sentence**: the R2 decision sentence (docs root
   index layer = the single machine-readable index) and the role sentence (Documentation Map is not
   a second full index; its refresh belongs to its existing generation flow) do not conflict with
   any other narrative in the owner page, the command template or the two skills — the wiring texts
   cite the same anchors and restate no rule body.
6. **Frozen-baseline honesty**: the three baseline lists (`[orphans]` / `[no-declaration]` /
   `[broken-links]`) were captured in `test-evidence/docs-pattern-baseline.md` before the first
   document-space edit (T002, 2026-12-11); the implement-entry failure-name baseline was captured in
   `.specify/specs/124-docs-pattern-discipline/baseline-failed.txt` before the first edit (243
   names); both are dated records and match the sets used by the guards and by T030's readings.

# -- Relative criteria readings (T030; full record in test-evidence/relative-criteria.txt) --

mirror_failure_pairs=∅ (T001 edit-time baseline) vs ∅ (T028 final); `current − baseline = ∅` — zero new drift
test_failure_names_guard=0 names (T026 green run) vs 243-name frozen baseline; `comm -13 = 0 lines`
test_failure_names_expression=5 names (T020 run), all in the frozen baseline; `comm -13 = 0 lines`
