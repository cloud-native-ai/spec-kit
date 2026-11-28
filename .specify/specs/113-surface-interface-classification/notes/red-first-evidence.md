# Red-first evidence — Feature 113

One slot per test that MUST go red before its subject exists. Each slot records: the command (always through `bash scripts/bash/run-tests.sh`, see `tasks.md` § Environment Prerequisites), the real output, and the exit status. A slot with no recorded output means the red-first step has not been executed yet — an empty slot is never evidence.

The failing-test baseline name list, its capture flag and its name-level comparison form are owned by `/speckit.implement`'s `**Test runs**` bullet; this file references that owner and does not restate it.

## Foundational (B0)

### RF-01 — checker unit tests vs the absent engine (T005 → T014)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_surface_interface_check.py -q`
- Red output: _(pending — record verbatim at implement)_
- Exit status: _(pending)_
- Green run: _(pending — T014; reference `test-evidence/foundational-green.txt`)_

### RF-02 — owner/pointer contract tests vs the absent owner page and guards (T006 → T014)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_contract.py -q`
- Red output: _(pending)_
- Exit status: _(pending)_
- Green run: _(pending — T014)_

### RF-03 — migration equivalence guard vs the still four-limb consumer (T011 → T015)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_marker_migration_equivalence.py tests/contract/test_script_interface_contract.py -q`
- Red output: _(pending — the four-limb tuple pin keeps the new three-limb expectation red)_
- Exit status: _(pending)_
- Green run: _(pending — T015)_

## US1

### RF-04 — template guards vs the templates without the classification field (T006 → T022)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_contract.py -q -k "skills_template or create_skills_skeleton"`
- Red output: _(pending)_
- Exit status: _(pending)_
- Green run: _(pending — T022)_

## US3

### RF-05 — declaration guards vs surfaces without `## Default Response` (T027 → T033)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_declarations.py -q`
- Red output: _(pending)_
- Exit status: _(pending)_
- Green run: _(pending — T033; reference `test-evidence/us3-green.txt`)_

### RF-06 — humanize session-summary tests vs the four-row routing (T028 → T033)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_humanize_session_summary.py tests/contract/test_humanize_command_surface.py -q`
- Red output: _(pending)_
- Exit status: _(pending)_
- Green run: _(pending — T033)_

## US4

### RF-07 — internal-contract and fail-closed tests vs missing contract blocks (T034 → T038)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_declarations.py tests/contract/test_surface_interface_contract.py -q`
- Red output: _(pending)_
- Exit status: _(pending)_
- Green run: _(pending — T038; reference `test-evidence/us4-green.txt`)_

## US5

### RF-08 — docs drift guard vs the docs without a facing line (T039 → T049)

- Command: `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_surface_interface_declarations.py -q -k docs_projection_drift`
- Red output: _(pending)_
- Exit status: _(pending)_
- Green run: _(pending — T049)_