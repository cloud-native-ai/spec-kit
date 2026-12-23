# Verification Log — 126-analyze-report-persistence

## Red-run record — tests/contract/test_analyze_report_persistence.py

red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_analyze_report_persistence.py
red_run_exit_code=1
red_run_failing_count=37
red_run_failing_names=tests/contract/test_analyze_report_persistence.py::test_c01_c02_c03_owner_carrier_rules,tests/contract/test_analyze_report_persistence.py::test_c04_missing_carrier_is_never_read_as_zero_finding,tests/contract/test_analyze_report_persistence.py::test_c05_c06_checker_leaves_analysis_artifacts_unchanged,tests/contract/test_analyze_report_persistence.py::test_c05_owner_read_only_boundary_rules,tests/contract/test_analyze_report_persistence.py::test_c06_owner_proof_timing_rules,tests/contract/test_analyze_report_persistence.py::test_c07_c08_c09_c10_owner_ledger_rules,tests/contract/test_analyze_report_persistence.py::test_c07_id_shape_uniqueness_and_dup_id,tests/contract/test_analyze_report_persistence.py::test_c08_minimal_fields_and_conditional_requirements,tests/contract/test_analyze_report_persistence.py::test_c09_locus_grammar_invalid_forms,tests/contract/test_analyze_report_persistence.py::test_c10_disposition_closed_set_and_reason,tests/contract/test_analyze_report_persistence.py::test_c11_c12_c13_owner_cross_round_rules,tests/contract/test_analyze_report_persistence.py::test_c11_c18_authority_verbatim_stale_and_reanchor,tests/contract/test_analyze_report_persistence.py::test_c11_c18_no_authority_branch_unverified_and_first_authority,tests/contract/test_analyze_report_persistence.py::test_c11_cross_round_negatives,tests/contract/test_analyze_report_persistence.py::test_c11_retained_rejected_excluded_and_no_digest_required,tests/contract/test_analyze_report_persistence.py::test_c11_two_round_id_continuity_and_closed_row_retention,tests/contract/test_analyze_report_persistence.py::test_c12_c_h_only_residue_row_set_equality,tests/contract/test_analyze_report_persistence.py::test_c13_delta_buckets_disjoint_and_new_fixed_only_new,tests/contract/test_analyze_report_persistence.py::test_c14_c15_owner_round_record_rules,tests/contract/test_analyze_report_persistence.py::test_c14_round_json_required_fields_and_incremental_persistence,tests/contract/test_analyze_report_persistence.py::test_c15_prior_round_directory_bytes_unchanged,tests/contract/test_analyze_report_persistence.py::test_c16_c17_digest_schema_and_match,tests/contract/test_analyze_report_persistence.py::test_c18_digest_missing_and_invalid_entries,tests/contract/test_analyze_report_persistence.py::test_c18_digest_stale_variants,tests/contract/test_analyze_report_persistence.py::test_c19_checker_defaults_and_input_errors,tests/contract/test_analyze_report_persistence.py::test_c19_checker_help_version_and_unknown_option,tests/contract/test_analyze_report_persistence.py::test_c28_a_report_and_ledger_four_files_parseable,tests/contract/test_analyze_report_persistence.py::test_c28_a_zero_finding_round_persists_explicit_verdict,tests/contract/test_analyze_report_persistence.py::test_fr020_d_coverage_command_form_and_stale_count_zero,tests/contract/test_analyze_report_persistence.py::test_fr020_e_fresh_init_distribution,tests/contract/test_analyze_report_persistence.py::test_fr020_e_owner_single_definition_point,tests/contract/test_analyze_report_persistence.py::test_fr020_e_pointer_list_and_consumer_pointers,tests/contract/test_analyze_report_persistence.py::test_structure_checker_mirror_byte_identical,tests/contract/test_analyze_report_persistence.py::test_structure_driver_pointer_and_docs_alignment,tests/contract/test_analyze_report_persistence.py::test_structure_framework_map_and_pinned_literals,tests/contract/test_analyze_report_persistence.py::test_structure_mirrors_and_command_copies_clean,tests/contract/test_analyze_report_persistence.py::test_structure_owner_mirror_byte_identical
red_run_evidence_path=.specify/specs/126-analyze-report-persistence/test-evidence/red-first-2026-12-16.txt

# -- Implementation results --

implementation_date=2026-12-23
post_change_commit=see test-evidence/stage-evidence-index.md (CLOSURE_READING_COMMIT=C, close-out B = flip commit)

# -- Smoke test record (exactly one per feature) --

smoke_command=bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_analyze_report_persistence.py
smoke_exit_code=0
smoke_evidence_path=.specify/specs/126-analyze-report-persistence/test-evidence/smoke-2026-12-16.txt

# -- Success Criteria evaluation --
# Closed at T031 from measured evidence; each status is justified by the closure judgement on the
# candidate close-out tree C (recorded in § Completion Gate readings and test-evidence/closure-verdict.json).

SC-001_status=pass
SC-001_value=persistence carrier owner rules (12 chapters, four fixed files report.md/findings.jsonl/digest.json/round.json, report main-table ID set == ledger ID set, zero-finding explicit verdict) guarded green: test_c01_c02_c03_owner_carrier_rules, test_c28_a_report_and_ledger_four_files_parseable, test_c28_a_zero_finding_round_persists_explicit_verdict, test_c04_missing_carrier_is_never_read_as_zero_finding; full guard module 40 passed via unique runner (smoke raw test-evidence/smoke-2026-12-16.txt exit 0); quickstart S-1 inference + fixture-driven assertions in notes/quickstart-run.md
SC-001_note=final path: owner shared/definitions/analyze-report-definitions.md §1–§4; evidence test-evidence/smoke-2026-12-16.txt; notes/quickstart-run.md; test-evidence/pkg3-gates.txt

SC-002_status=pass
SC-002_value=two-round fixtures green: ID continuity/no renumber, C/H-only residue set equal prior open MEDIUM/LOW, closed rows retained as carried with unchanged disposition, authoritative digest carrying / no-authority unverified / first authority / re-anchor, disjoint delta buckets (new fixed only New, Resolved persists, rejected excluded), prior round bytes unchanged — test_c11_two_round_id_continuity_and_closed_row_retention, test_c12_c_h_only_residue_row_set_equality, test_c13_delta_buckets_disjoint_and_new_fixed_only_new, test_c11_cross_round_negatives, test_c11_c18_no_authority_branch_unverified_and_first_authority, test_c11_c18_authority_verbatim_stale_and_reanchor, test_c15_prior_round_directory_bytes_unchanged; guard module 40 passed
SC-002_note=final path: owner shared/definitions/analyze-report-definitions.md §7–§11; evidence test-evidence/smoke-2026-12-16.txt; notes/quickstart-run.md; test-evidence/us2-guard-run.txt

SC-003_status=pass
SC-003_value=digest/checker rules green: match/stale/missing-digest/invalid fixtures + exit codes 0/1/2 (test_c16_c17_digest_schema_and_match, test_c18_digest_stale_variants, test_c18_digest_missing_and_invalid_entries, test_c20_supplied_missing_entry_with_prior_authority_is_missing_digest, test_c19_checker_defaults_and_input_errors, test_c19_checker_help_version_and_unknown_option); quickstart S-3 real runs on temporary git fixture: valid match rc0, stale rc1, missing-digest rc1, invalid rc1, missing analyze-reports input-error rc2, repeated run tree hash unchanged; script-interface-check rc0
SC-003_note=final path: checker scripts/python/analyze-report-check.py (+ mirror); evidence notes/quickstart-run.md; test-evidence/smoke-2026-12-16.txt; test-evidence/us3-guard-run.txt

SC-004_status=pass
SC-004_value=read-only boundary + proof timing rules in owner §5/§6; guards test_c05_owner_read_only_boundary_rules, test_c06_owner_proof_timing_rules, test_c05_c06_checker_leaves_analysis_artifacts_unchanged green; quickstart S-3f checker repeated run leaves file tree sha256 69578586…3dbe unchanged; no new .specify/ top-level runtime store/dir (top_level_specify_new_dirs=0; analyze-reports lives under per-feature spec dir)
SC-004_note=supporting path: owner shared/definitions/analyze-report-definitions.md §5–§6; evidence test-evidence/smoke-2026-12-16.txt; notes/quickstart-run.md; test-evidence/docs-compliance.txt

SC-005_status=pass
SC-005_value=FR-014 mechanical definition-point predicate: tracked .md minus exclusions hits exactly shared/definitions/analyze-report-definitions.md (count=1); consumer surfaces carry resolvable pointers only (owner page 12 chapters / owner source+mirror byte-identical; skill/reference/template/driver/docs pointers); guards test_fr020_e_owner_single_definition_point, test_fr020_e_pointer_list_and_consumer_pointers, test_existing_protected_guard_pins_preserved green; protected existing guards unchanged vs base 3152eaa21 (diff 0); guard module 40 passed
SC-005_note=supporting path: owner shared/definitions/analyze-report-definitions.md; evidence test-evidence/us4-guard-run.txt; test-evidence/smoke-2026-12-16.txt; test-evidence/docs-compliance.txt

SC-006_status=pass
SC-006_value=coverage command arg fix: stale `--spec <spec-dir>` count = 0 across the 7 analyze faces; fixed `--spec-dir <spec-dir>` present in all 7; engine accepts `--spec-dir` (non-exit-2) vs `--spec` exit 2 (recorded pkg2 us5); guard test_fr020_d_coverage_command_form_and_stale_count_zero green; read-only existing tests/contract/test_clause_coverage.py untouched and its only failure in T027 is baseline-known test_c5_gate_budget_is_unchanged_by_the_owner_document
SC-006_note=supporting path: evidence test-evidence/us5-guard-run.txt; test-evidence/targeted-run.txt; test-evidence/mirror-parity.txt; read-only existing guard preserved

SC-007_status=pass
SC-007_value=framework-source distribution + driver wiring: sync-mirrors.py --check rc0 (templates 23 / skills-external 540 / skills-internal 163 / agents 20 / scripts 141 / shared 141 byte-identical; 6 projections ok); regen-command-copies.py --check rc0; fresh-init fixture guard test_fr020_e_fresh_init_distribution green; driver analyze artifact/gate pointers test_structure_driver_pointer_and_docs_alignment green; guard module 40 passed; docs/reference/commands/analyze.md aligned (Read-only on analysis artifacts + owner §5 pointer)
SC-007_note=supporting path: evidence test-evidence/mirror-parity.txt; test-evidence/distribution-check.txt; test-evidence/live-sync.txt; notes/quickstart-run.md §S-4

SC-008_status=pass
SC-008_value=deterministic guard suite green via unique entry: guard module tests/contract/test_analyze_report_persistence.py 40 passed (smoke raw test-evidence/smoke-2026-12-16.txt exit 0); T027 targeted + related 10 modules 1266 passed / 11 failed all baseline-known names, LC_ALL=C comm -13 baseline(282) current(11) empty rc0 (0 new failures); red-first 37 failed all missing-subject (verification red-run record); protected existing guard pins preserved
SC-008_note=supporting path: evidence test-evidence/targeted-run.txt; test-evidence/targeted-failed.txt; test-evidence/smoke-2026-12-16.txt; verification.md red-run record

SC-009_status=pass
SC-009_value=scope closure (Closed-Set Claims five elements, C-33): baseline 3152eaa21; comparison unit git diff --name-only 3152eaa21..HEAD ∪ unignored working-tree changes; closure-repair change set 174 paths = EAS 36 members (36/36 present; guard literal pin sha 43f276d0425c0b365f0757e0db1458ea34193f6419038819f5a6ba3000b7567e; parsed table == literal, add/remove drills red-pinned; test_c33_eas_drift_guard_literal_pin passed) + 126 spec path family 105 + Wrap-up record family 31 + observer instance paths 2; violation count 0; budget owner efficiency-model.md unchanged; existing spec dirs (125 and earlier) unchanged; no new top-level .specify store/daemon/service
SC-009_note=supporting path: evidence test-evidence/scope-closure.txt; test-evidence/boundary-check.txt; verification.md § Scope readings; test-evidence/pkg3-gates.txt; test-evidence/closure-repair-gates.txt

SC-010_status=pass
SC-010_value=final verbatim re-check PASS: **Input** payload 113 chars sha256 f2fdae7b2e665f02ae9fdfb0fbe8fa7b825e4b292db18dd8d7745967a3bb737b equal to baseline canonical; §2 slice 595 chars sha256 3c629a10a81a155f24083bbdd663896774eedbe0a0332487cb64d2a126ce5bf2 equal to baseline canonical; requirements sha256 16b17ebdefeb45310c5e9c2ff395e6552886c101ba89032e6a233bd2aa1774d3 (closure-repair SC-009 EAS count 35→36 sync; verbatim windows unchanged PASS); docs read-only wording aligned to owner with Readers/Reading scenario preserved; docs-sync conclusion 无需记录 (T026); doc-consistency reader findings 0; bilingual core concepts at owner definition site (12 bilingual headings / 7 bilingual terms); dated counts/paths
SC-010_note=supporting path: evidence test-evidence/verbatim-check-final.txt; test-evidence/verbatim-baseline.json; test-evidence/docs-compliance.txt; test-evidence/verbatim-check.txt

# -- Joint acceptance (one row per in-scope runtime-stack row) --
# In-scope runtime-stack rows in requirements.md: RS-006, RS-007, RS-008
# (RS-001…RS-005 are signed-contract rows whose joint acceptance cell is in requirements.md).

RS-006_joint_acceptance=pass
RS-007_joint_acceptance=pass
RS-008_joint_acceptance=pass

# -- Deferred tasks --

deferred_tasks=
deferred_reason_summary=none (zero [~] rows; all 32 tasks closed [x])

notes=SC blocks/RS joint-acceptance/smoke record written at T031; GATE readings and scope readings below; closure verdict on candidate tree C recorded at T032 and in test-evidence/closure-verdict.json (with reading identity in test-evidence/stage-evidence-index.md).

## Scope readings (T024 / T029)

- **T024 boundary (US7)**: segmented-run per-stage-boundary full baseline regression explicitly NOT adopted;
  owned by `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.1 two-slot test budget
  (baseline at implement entry / closure after review; no second full suite in implement; targeted-set-v1
  for intermediate stages); adopting it requires a separate owner change (FR-022, C-29). Readings:
  `efficiency-model.md` source+mirror unchanged vs base 3152eaa21 (sha256 6de05d7b…3d6a); `scripts/bash`
  zero change; zero `run-tests.sh --full` invocations in this feature's implement evidence; detailed in
  `test-evidence/boundary-check.txt`.
- **T029 scope closure (SC-009 / C-33)**: baseline referent `3152eaa216f281b881e5df14ca68180fac3e142c`;
  comparison unit = `git diff --name-only 3152eaa21..HEAD` ∪ unignored working-tree changes
  (`git status --porcelain`); allowed delta = plan EAS 36 named members (guard literal pin
  `43f276d0425c0b365f0757e0db1458ea34193f6419038819f5a6ba3000b7567e`, parsed table == literal and
  add/remove drills red; closure-repair added pinned-test member `tests/contract/test_stage_class_wiring.py`
  for F-10 analyze stripped-body pin re-measurement) ∪ `.specify/specs/126-analyze-report-persistence/**` ∪ Wrap-up bookkeeping
  record families (`.specify/exec-quant/records/`, `.specify/feedback/`, `.specify/retention/closeout/`,
  `.specify/session/`) ∪ observer instance paths (`.qoder/agents/sdd-observer-126-*`,
  `.specify/agents/instances/sdd-observer-126-*`); closure-repair change set = 174 paths
  (EAS 36 + spec family 105 + Wrap-up 31 + observer 2); **violation count = 0**; complement/invariants:
  existing spec dirs (125 and earlier) zero change, `efficiency-model.md` §2.1 zero change, no new
  top-level `.specify/` runtime store/daemon/service; details in `test-evidence/scope-closure.txt`.
- **Closure-repair (U6, 2026-12-23)**: closure full run delta vs 282 baseline = 3 new failures; 2 deterministic
  126-caused (`test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[analyze]` +
  `test_humanize_command_surface.py::test_wc13_stage_class_pin_remeasured`, same analyze stripped-body byte pin)
  fixed by re-measuring `BASELINE_SHA256["analyze"]` = `1afe5a14276e4b65891032b8e7e9947cd6e1704a1d67d4fbebd43ba94b763ccf`
  (intended 126 US5 body change); 1 flaky (`test_lifecycle_detach_reattach.py::test_lc_04_reservation_concurrent_single_winner`,
  concurrent registry read mid-write, isolation pass) attributed not-126 in `test-evidence/closure-attribution.md`;
  full readings in `test-evidence/closure-repair-gates.txt`.
- **T027 baseline comparison**: targeted + related 10-module suite 1266 passed / 11 failed (all
  baseline-known), sorted name-level `comm -13` empty (0 new failures); captured in
  `test-evidence/targeted-run.txt` and `test-evidence/targeted-failed.txt`.
- **T028 verbatim**: PASS (`test-evidence/verbatim-check-final.txt`).

## Completion Gate readings (T032 final re-validation)

- **GATE-1** — targeted + related guard suite zero NEW failures vs recorded baseline: command
  `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` over the 10 named contract modules
  with `--names-out test-evidence/targeted-failed.txt` → exit 1; `1266 passed, 11 failed in 19.10s`;
  11 failed names all present in `baseline-failed.txt` (282 entries, sha256 `5e3f964e…5449`);
  `LC_ALL=C comm -13 <(LC_ALL=C sort -u baseline) <(LC_ALL=C sort -u current)` → empty, 0 lines, rc 0;
  raw capture `test-evidence/targeted-run.txt`. Verdict: **PASS**.
- **GATE-2** — mirrors/copies verified: `python3 scripts/python/sync-mirrors.py --check` → rc 0
  (templates 23 / skills-external 540 / skills-internal 163 / agents 20 / scripts 141 / shared 141
  byte-identical; 6 projections ok; no NEW drift vs pre-edit baseline); `cmp` rc 0 for every touched
  source/mirror pair (owner doc, framework-map, checker, analyze SKILL, validation-and-report,
  stage-prompts, dispatch-recipes); `python3 scripts/python/regen-command-copies.py --check` → rc 0.
  Verdict: **PASS**.
- **GATE-3** — no open rows: `grep -cE '^- \[[ >]\]' tasks.md` = 0 (33/33 rows `[x]`, T001–T033 — T033 added by closure-repair 2026-12-23; zero `[~]`); `deferred_tasks=` empty. Verdict: **PASS**.
- **GATE-4** — final-path criteria pass + smoke record: `SC-001_status=pass`, `SC-002_status=pass`,
  `SC-003_status=pass` (3/3 final); exactly one three-key smoke record
  (`smoke_command=bash scripts/bash/run-tests.sh --workers 4 tests/contract/test_analyze_report_persistence.py`,
  `smoke_exit_code=0`, `smoke_evidence_path=.specify/specs/126-analyze-report-persistence/test-evidence/smoke-2026-12-16.txt`);
  evidence file exists and non-empty (`test -s` rc 0; raw `40 passed in 12.84s`, exit 0). Verdict: **PASS**.
- **GATE-5** — red-run record complete and valid: block-scan awk exits 0 (one `## Red-run record — tests/contract/test_analyze_report_persistence.py` block carries each of five keys exactly once; no red-run key outside a labeled block); exit-code key count 1 equals numeric-nonzero 1; failing-count key count 1 equals positive 1 (37); evidence path `test-evidence/red-first-2026-12-16.txt` exists non-empty; command key count 1 equals non-empty 1; names/count agreement 37 = 37 sorted unique names. Verdict: **PASS**.

Completion Gate verdict: GATE-1…GATE-5 all PASS. Closure verdict on candidate tree C: see
`test-evidence/closure-verdict.json` and `test-evidence/stage-evidence-index.md` (recorded at T032;
verdict `accept`).

## Recorded bounds（记录式硬门；115 规则）

HARD_GATE_BASE_SHA=3152eaa216f281b881e5df14ca68180fac3e142c
HARD_GATE_END_SHA=177f55edf5d3acf5eda2d0a9802ed9aca5e3dd25
`base` 取本线 feature base `3152eaa216f281b881e5df14ca68180fac3e142c`。`end` 行在 close-out 落账后由 implement integrate（driver U4 读数；owner：`skills/external/sdd-loop-driver/references/stage-prompts.md` § 阶段增补读数（115）(6)）由候选收尾树 C（`CLOSURE_READING_COMMIT=922f50a7390b0ef7c0ccdb7ba9fdc4c8829a93aa`，即 close-out B 的第一父提交）重写为收尾提交 B 本身（`177f55edf5d3acf5eda2d0a9802ed9aca5e3dd25`）；判定范围为 `base..end` = base..B。收口后包含性读数与读数身份见 `test-evidence/implement-integrate-gates.txt` 与 `test-evidence/stage-evidence-index.md`。
