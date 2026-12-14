# Red-first evidence — 2026-12-14 (T005)

**Run**: the guard module `tests/contract/test_gitignore_discipline.py` was run before any
implementation or content edit, on the tree where the gate script, owner page, constitution
principle and instructions section are still absent.

- command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py`
- exit: 1
- failing count: 26
- failing names (sorted, de-duplicated):
  ```text
    tests/contract/test_gitignore_discipline.py::test_c08_help_version_and_unknown_option
  tests/contract/test_gitignore_discipline.py::test_c08_repo_defaults_to_cwd
  tests/contract/test_gitignore_discipline.py::test_c09_check_ignore_input_validation
  tests/contract/test_gitignore_discipline.py::test_c10_classify_input_validation
  tests/contract/test_gitignore_discipline.py::test_c11_findings_outside_candidates_sorted_and_exit_unchanged
  tests/contract/test_gitignore_discipline.py::test_c12_authorization_file_malformed_or_unreadable_exit_2
  tests/contract/test_gitignore_discipline.py::test_c20_a_unignored_undeclared_staged_rejected
  tests/contract/test_gitignore_discipline.py::test_c20_b_ignored_staged_without_authorization_rejected
  tests/contract/test_gitignore_discipline.py::test_c20_c_ignored_untracked_scratch_not_candidate
  tests/contract/test_gitignore_discipline.py::test_c20_d_intended_sources_union_and_bad_shape
  tests/contract/test_gitignore_discipline.py::test_c20_d_intended_unignored_new_file_allowed
  tests/contract/test_gitignore_discipline.py::test_c20_e_pre_write_check_ignored_and_not_ignored
  tests/contract/test_gitignore_discipline.py::test_c20_worktree_dotgit_file_fixture
  tests/contract/test_gitignore_discipline.py::test_c21_determinism_no_tree_mutation_and_nul_nonascii
  tests/contract/test_gitignore_discipline.py::test_c21_exception_atomic_write_temp_cleaned_and_residue
  tests/contract/test_gitignore_discipline.py::test_c21_exception_authorization_invalid_forms_rejected
  tests/contract/test_gitignore_discipline.py::test_c21_exception_dated_record_intended_and_ignored_without_auth
  tests/contract/test_gitignore_discipline.py::test_c21_exception_force_add_authorization_valid_forms
  tests/contract/test_gitignore_discipline.py::test_c21_exception_library_os_temp_and_out_of_repo_rejected_as_input
  tests/contract/test_gitignore_discipline.py::test_c21_fr016_tracked_ignored_finding_only_not_removed
  tests/contract/test_gitignore_discipline.py::test_c21_fr017_non_git_explicit_degradation
  tests/contract/test_gitignore_discipline.py::test_structure_artifact_commit_pointer_line
  tests/contract/test_gitignore_discipline.py::test_structure_constitution_principle_both_sides
  tests/contract/test_gitignore_discipline.py::test_structure_instructions_section_both_sides
  tests/contract/test_gitignore_discipline.py::test_structure_owner_definition_point_osot
  tests/contract/test_gitignore_discipline.py::test_structure_owner_page_mirror_byte_identical
  ```
- raw capture (command, complete output, exit status):
  `.specify/specs/125-gitignore-discipline/test-evidence/red-first-2026-12-14.txt`
- five-key block: `.specify/specs/125-gitignore-discipline/verification.md` § Red-run record

**Reading of each failure — all are structural absences, not import/regex/fixture errors**:

- 21 behavior/interface tests fail with `AssertionError: artifact missing: scripts/python/gitignore-gate.py has not landed yet (T011/T012)...`
- 2 owner-page structure tests fail with `AssertionError: artifact missing: owner page shared/guidelines/gitignore-discipline.md has not landed yet`
- 1 constitution structure test fails with `AssertionError: artifact missing: principle block '### <numeral>. Gitignore Discipline (忽略纪律)' has not landed yet...`
- 1 instructions structure test fails with `AssertionError: artifact missing: '## Gitignore Discipline (忽略纪律)' section has not landed in template instructions`
- 1 artifact-commit structure test fails with `AssertionError: artifact missing: expected exactly one pointer line ... before numbered step 1; got []`

All 26 failures carry an "artifact missing" assertion; zero import errors, regex errors or
fixture errors were observed.
