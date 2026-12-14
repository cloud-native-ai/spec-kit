# Verification Log — 125-gitignore-discipline

baseline_commit=64960108e4fd9e35a1355c09f876ede94b752223
baseline_date=2026-12-14
baseline_branch=125-gitignore-discipline
baseline_tree_clean=clean

## Red-run record — tests/contract/test_gitignore_discipline.py

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py
red_run_exit_code=1
red_run_failing_count=26
red_run_failing_names=tests/contract/test_gitignore_discipline.py::test_c08_help_version_and_unknown_option,tests/contract/test_gitignore_discipline.py::test_c08_repo_defaults_to_cwd,tests/contract/test_gitignore_discipline.py::test_c09_check_ignore_input_validation,tests/contract/test_gitignore_discipline.py::test_c10_classify_input_validation,tests/contract/test_gitignore_discipline.py::test_c11_findings_outside_candidates_sorted_and_exit_unchanged,tests/contract/test_gitignore_discipline.py::test_c12_authorization_file_malformed_or_unreadable_exit_2,tests/contract/test_gitignore_discipline.py::test_c20_a_unignored_undeclared_staged_rejected,tests/contract/test_gitignore_discipline.py::test_c20_b_ignored_staged_without_authorization_rejected,tests/contract/test_gitignore_discipline.py::test_c20_c_ignored_untracked_scratch_not_candidate,tests/contract/test_gitignore_discipline.py::test_c20_d_intended_sources_union_and_bad_shape,tests/contract/test_gitignore_discipline.py::test_c20_d_intended_unignored_new_file_allowed,tests/contract/test_gitignore_discipline.py::test_c20_e_pre_write_check_ignored_and_not_ignored,tests/contract/test_gitignore_discipline.py::test_c20_worktree_dotgit_file_fixture,tests/contract/test_gitignore_discipline.py::test_c21_determinism_no_tree_mutation_and_nul_nonascii,tests/contract/test_gitignore_discipline.py::test_c21_exception_atomic_write_temp_cleaned_and_residue,tests/contract/test_gitignore_discipline.py::test_c21_exception_authorization_invalid_forms_rejected,tests/contract/test_gitignore_discipline.py::test_c21_exception_dated_record_intended_and_ignored_without_auth,tests/contract/test_gitignore_discipline.py::test_c21_exception_force_add_authorization_valid_forms,tests/contract/test_gitignore_discipline.py::test_c21_exception_library_os_temp_and_out_of_repo_rejected_as_input,tests/contract/test_gitignore_discipline.py::test_c21_fr016_tracked_ignored_finding_only_not_removed,tests/contract/test_gitignore_discipline.py::test_c21_fr017_non_git_explicit_degradation,tests/contract/test_gitignore_discipline.py::test_structure_artifact_commit_pointer_line,tests/contract/test_gitignore_discipline.py::test_structure_constitution_principle_both_sides,tests/contract/test_gitignore_discipline.py::test_structure_instructions_section_both_sides,tests/contract/test_gitignore_discipline.py::test_structure_owner_definition_point_osot,tests/contract/test_gitignore_discipline.py::test_structure_owner_page_mirror_byte_identical
red_run_evidence_path=.specify/specs/125-gitignore-discipline/test-evidence/red-first-2026-12-14.txt

## Review dimensions

# -- Review dimensions (T017; manual review, NOT in pytest — never claimed as mechanically guaranteed) --

Manual verification (T017, 2026-12-14): the owner page section 6 exception set and authorization-record
definitions in `shared/guidelines/gitignore-discipline.md` were reviewed against the FR-015 / FR-016 /
FR-017 fixture readings captured in `.specify/specs/125-gitignore-discipline/test-evidence/us5-guard-run.txt`
(8 passed, exit 0) and the owner/OSOT readings in `test-evidence/us4-osot-check.txt`.

- [x] **Closed exception set, exactly five (FR-015 / C-15)**: owner page § 6 table carries
  `atomic-write-temp`, `library-os-temp`, `dated-record`, `force-add-authorized`, `out-of-repo` —
  five rows and no others; the sentence `例外集合封闭为五项；MUST NOT 存在隐含例外；增补或修改任何例外
  MUST 修订本 owner 页` is present. No implicit exception is stated anywhere in the page.
- [x] **Atomic-write temp condition matches fixture (FR-015(1))**: owner page requires same directory,
  dot-prefix or temp suffix, rename/delete in the same operation; cleaned temp is not a candidate and
  residue is judged as scratch (`unignored-undeclared`). Reading: fixture
  `test_c21_exception_atomic_write_temp_cleaned_and_residue` passed — cleaned `.report.md.tmp` absent
  from findings, residue `.residue.md.tmp` rejected exit 1.
- [x] **Library/OS temp and out-of-repo conditions match fixture (FR-015(2)/(5))**: owner page names
  `tempfile.TemporaryDirectory()`, build-tool staging and third-party run dirs as non-candidates, and
  `~/tmp/<project>/<purpose>/` as out-of-repo with `.gitignore` inapplicable; absolute / `..` / `~`
  inputs exit 2. Reading: fixture
  `test_c21_exception_library_os_temp_and_out_of_repo_rejected_as_input` passed — all three inputs
  exit 2 with no allow verdict on stdout; trailing-slash and absolute intended paths exit 2.
- [x] **Dated-record condition matches fixture (FR-015(3))**: owner page states dated records are
  intentional tracked records, MUST NOT be hidden by `.gitignore`, allowed as intended deliverables
  when unignored, and rejected as `ignored` when caught by a broad pattern without authorization.
  Reading: fixture `test_c21_exception_dated_record_intended_and_ignored_without_auth` passed —
  `.md` record allowed exit 0, `*.log`-caught record rejected exit 1.
- [x] **Force-add authorization form and four closed fields match fixtures (FR-015(4) / C-12)**:
  owner page names the closed record surface (no new storage), the four fields `path` / `reason` /
  `authority` / `recorded_at`, the two legal authority forms `user: <非空引文/指针>` and
  `record:<仓库根相对 .md 路径>#<非空具名裁定>`, rejection of `agent` / `self` / `model` self-authorization,
  invalid-or-duplicate records treated as no authorization, and malformed/unreadable JSON Lines exit 2.
  Reading: fixtures `test_c21_exception_force_add_authorization_valid_forms`,
  `test_c21_exception_authorization_invalid_forms_rejected` and
  `test_c12_authorization_file_malformed_or_unreadable_exit_2` passed — both valid forms allowed
  (`ignored-authorized`, exit 0); all 11 invalid forms (missing/extra field, agent/self/model,
  bad timestamp, duplicate path, missing record file/ruling, empty quote/reason) rejected (`ignored`,
  exit 1); missing/malformed files exit 2.
- [x] **Tracked file reported only, never silently removed (FR-016)**: owner page § 7 states
  `.gitignore` does not untrack a tracked file, the flow reports a `tracked-ignored` finding and
  leaves disposition to an explicit decision, and MUST NOT silently `git rm --cached` or delete.
  Reading: fixture `test_c21_fr016_tracked_ignored_finding_only_not_removed` passed — finding emitted,
  file still present and still tracked, tree/index unchanged.
- [x] **Non-git explicit degradation, no false green (FR-017)**: owner page § 7 states `check-ignore`
  emits `non-git` verdicts with exit 2 and `classify` exits 2, stderr names `non-git`, and stdout
  contains no allow verdict. Reading: fixture `test_c21_fr017_non_git_explicit_degradation` passed.
- [x] **Review-scope honesty (SC-010)**: this checklist records human-review alignment bounded to
  the cited fixtures; it MUST NOT be read as mechanical coverage beyond those fixture cases.
