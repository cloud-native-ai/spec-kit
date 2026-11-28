# Red-first evidence — Feature 113

One slot per test that MUST go red before its subject exists. Each slot records: the command (always through `bash scripts/bash/run-tests.sh`, see `tasks.md` § Environment Prerequisites), the real output, and the exit status. A slot with no recorded output means the red-first step has not been executed yet — an empty slot is never evidence.

The failing-test baseline name list, its capture flag and its name-level comparison form are owned by `/speckit.implement`'s `**Test runs**` bullet; this file references that owner and does not restate it.

## Foundational (B0)

### RF-01 — checker unit tests vs the absent engine (T005 → T014)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_surface_interface_check.py -q`
- Red output @ 2026-11-28 (before T008; head of the run): `E AssertionError: /usr/local/bin/python3: can't open file '<repo>/scripts/python/surface-interface-check.py': [Errno 2] No such file or directory` / `E assert 2 == 0` — every case fails on its own missing engine through a subprocess, never on an import/collection error.
- Exit status: **1** — `15 failed, 192 warnings in 6.23s`
- Green run: **T014** — `15 passed in 6.39s`; reference `test-evidence/foundational-green.txt` § 1.

### RF-02 — owner/pointer contract tests vs the absent owner page and guards (T006 → T014)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_contract.py -q`
- Red output @ 2026-11-28 (before T007/T012): `E AssertionError: the marker owner must carry the key and its grammar` (test_marker_carrier_split), `... 10 failed, 1 passed` — the one pass is `test_no_second_attribute_or_file`, a stay-green guard whose subject (a second attribute) never existed.
- Exit status: **1**
- Green run: **T014** — `24 passed, 2 failed`; the two failures are RF-04's authoring-schema slots (`T006 → T022`), not foundational clauses. Reference `test-evidence/foundational-green.txt` § 1.

### RF-03 — migration equivalence guard vs the still four-limb consumer (T011 → T015)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_script_interface_contract.py tests/contract/test_marker_migration_equivalence.py -q -k "1_5_path_only or emit_rule_without_marker_limb or recomputation_limbs or distribution_path_alone or zero_divergence"`
- Red output @ 2026-11-28 — run in a HEAD (`9aff7a563`) worktree with the NEW test files copied in, so the pre-change consumer is the subject: `E AssertionError: C-502: the distribution-layer path is the only provenance signal; the marker no longer participates; got recomputed=False failed=['skill-declares-external']` plus three sibling failures (`test_1_5_path_only`, `test_emit_rule_without_marker_limb`, `test_c30_the_recomputation_limbs_are_published_by_the_rule`). The equivalence measurement itself passes in both states by design (zero divergence is its subject).
- Exit status: **1** — `4 failed, 1 passed in 6.96s`
- Green run: **T015** — `94 passed, 1 failed, 1 skipped`; the one failure is the pre-existing baseline failure `test_c26_generator_skill_carries_the_mandate_entry` (recorded in `test-evidence/rollout-B0.md` § 7). The measured equivalence: `skills=61 divergences=0` · `old_third_party=18 new_third_party=18`.

## US1

### RF-04 — template guards vs the templates without the classification field (T006 → T022)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_contract.py -q -k "skills_template or create_skills_skeleton"`
- Red output @ 2026-11-28 (T014 foundational run, before T019): `FAILED ...::test_skills_template_requires_classification`, `FAILED ...::test_create_skills_skeleton_requires_classification` — `templates/skills-template.md` carried no `classification:` field and `create-skills` had no skeleton field or missing/invalid validation.
- Exit status: **1** (2 failed, 24 passed at T014)
- Green run: **T022** — both tests pass; reference `test-evidence/us1-green.txt` § 1.

## US2

### T026 — US2 verification: full coverage and fixture red samples (2026-11-28)

- Coverage after B1 (`test-evidence/rollout-B1-classification.txt`): `surfaces=94 commands=33 skills=61 external=51 internal=43 unclassified=0 gaps=0`; `check` → `result: findings=0 red_kind=none`, EXIT=0.
- Tests through the single entry: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_surface_interface_check.py tests/contract/test_surface_interface_contract.py -q` → `26 passed in 6.44s` (EXIT=0).
- Fixture red samples (the reverse set remains reachable after B1): `missing` → `missing-classification | /speckit.alpha`; `duplicate` → `duplicate-classification`; `invalid` → `invalid-classification`; `layer-conflict` → `layer-conflict | skill:beta`; `command-entry` → `command-entry-conflict | /speckit.alpha`; `dangling` → `dangling-classification`; `truncated` → `inventory-truncated`; `client-disagreement` → `copy-disagreement | /speckit.plan` (all at EXIT=1; control at EXIT=0).

## US3

### RF-05 — declaration guards vs surfaces without `## Default Response` (T027 → T033)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_declarations.py -q`
- Red output @ 2026-11-28 (before T029/T030): `FAILED ...::test_no_bare_usage_default`, `::test_all_external_surfaces_cover_triggers`, `::test_rules_explicit_and_reproducible`, `::test_default_response_block_present` — 51 external surfaces carried no block. The three passes are vacuous-by-absence guards (no fields to judge: kind/flag/pointer checks) that become real once the blocks land.
- Exit status: **1** — `4 failed, 3 passed in 6.29s`
- Green run: **T033** — `test_surface_interface_declarations.py` 7/7; reference `test-evidence/us3-green.txt` § 1–2.

### RF-06 — humanize session-summary tests vs the four-row routing (T028 → T033)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_humanize_session_summary.py tests/contract/test_humanize_command_surface.py -q`
- Red output @ 2026-11-28 (before T031/T032): `FAILED ...test_unattended_does_not_block`, `::test_five_sections_from_session`, `::test_zero_dispatch_zero_write`, `::test_fact_anchors_traceable` — the fifth routing row, the Session Summary branch and the humanize Default Response block were absent; the remaining five failures are the pre-existing humanize baseline rows.
- Exit status: **1** — `9 failed, 97 passed in 6.67s`
- Green run: **T033** — session tests 5/5; `test_humanize_session_summary.py` + `test_humanize_command_surface.py` carry only the four pre-existing baseline failures; reference `test-evidence/us3-green.txt`.

## US4

### RF-07 — internal-contract and fail-closed tests vs missing contract blocks (T034 → T038)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_declarations.py tests/contract/test_surface_interface_contract.py -q`
- Red output @ 2026-11-28 (before T035/T037): `FAILED ...::test_internal_contract_blocks_present`, `::test_contract_fields_or_standard_pointer`, `::test_human_entry_resolves_or_none`, `::test_internal_not_human_registered`, `::test_fail_closed_no_half_actions`, `::test_skills_run_intent_guard` — 43 internal skills carried no contract block and `/speckit.skills` carried no run-intent guard.
- Exit status: **1** — `6 failed, 18 passed in 8.16s`
- Green run: **T038** — `24 passed in 6.30s`; reference `test-evidence/us4-green.txt`.

## US5

### RF-08 — docs drift guard vs the docs without a facing line (T039 → T049)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_declarations.py -q`
- Red output @ 2026-11-28 (before T040–T042): `FAILED ...::test_docs_projection_drift` and `FAILED ...::test_internal_docs_presentation` — 30 command docs carried no facing line and `docs/reference/skills/specification.md` lacked the machine-facing/human-entry paragraph.
- Exit status: **1** — `2 failed, 10 passed in 6.61s`
- Green run: **T049** — `12 passed`; reference `test-evidence/us3-green.txt` § 1 and `test-evidence/rollout-final.txt`.