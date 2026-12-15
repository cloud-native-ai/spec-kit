# W1 Policy / Parser Batch Report — `w1-policy-parser`

- Run: `r20261215T095429Z-94a2` · Team: `five-layer-alignment`
- Lane: SDD feature · Role: status-policy + view-parser owner-flow executor
- Findings: D3-F004, D2-F005, D5-F018, D6-F015
- Status: **completed**
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Harness: `/storage/project/cloud-native-ai/spec-kit/AGENTS.md`

## Findings

### D3-F004 (P0, specs) — requirements.md `**Status**` is not a lifecycle state; registry is sole lifecycle authority

**Resolution (adjudicated 2026-12-15):** documented the authority boundary at the state-machine owner and the
requirements template; no bulk edits to the 108 `requirements.md` files.

- `shared/workflow/feature-integration.md` — added `### Sole lifecycle status authority` under `## Status State
  Machine`: `.specify/features.md` registry `Status` column is the sole lifecycle status authority; a spec's
  `requirements.md` `**Status**` header is an initial/authoring annotation (legacy `Draft`/`Planned` may survive
  as written), MUST NOT be read as lifecycle status, gate a transition, or updated to keep pace.
- `templates/requirements-template.md` — added an authoring-annotation comment beside `**Status**: Draft`
  pointing at `.specify/features.md` and `shared/workflow/feature-integration.md` § Status State Machine; kept
  the `**Status**` line and the Flow Class/Flow Type placement intact.
- `docs/reference/commands/feature.md` — its stale Feature Statuses table/flow line now points at the owner
  state machine and repeats the registry-only authority sentence (allowed scope: docs reference stating the rule).
- Search for other owner sentences treating requirements `Status` as lifecycle state found none
  (`templates/commands/requirements.md` only uses it as a positional anchor; `seal-utils.py`,
  `closure-acceptance-check.py`, `pre-analyze-check.py`, `acceptance-hardening.md` already read only the
  registry row + feature detail `**Status**`).

**Verification:**
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_acceptance_state_machine.py tests/contract/test_sealed_status_domain.py tests/contract/test_status_gate_owner.py tests/contract/test_acceptance_schema_ownership.py tests/contract/test_planned_delivery_projection_contract.py -q` → exit 0, `79 passed` (includes new
  `test_requirements_status_is_not_a_lifecycle_state_and_registry_is_sole_authority`).
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_flow_class_spec_declaration.py -k "template" -q` → exit 0, `3 passed` (template header/placement intact).

### D2-F005 (P1, features) — `Relocated` added to the canonical Feature status state machine

**Resolution:** `Relocated` is now a named terminal archive/moved-pointer status in the canonical state machine
and its schema owner, consistent with `shared/definitions/non-disposable-definitions.md` (registry status domain
line 193; status × verdict table `Relocated` excluded by name).

- `templates/feature-details-template.md` § Canonical Status State Machine:
  - Status Tracking list gains `- **Relocated** (terminal — archive/moved pointer): [STATUS_RELOCATED_CRITERIA]`.
  - Transition table gains `Sealed → Relocated` and legacy `Completed → Relocated` (explicit user ruling only),
    owned by `/speckit.feature` archive-pointer action after `seal-utils.py --action archive-gate` admits the
    row; no transition leaves `Relocated`; explanatory paragraph states terminal semantics and points at the
    status × verdict owner (`non-disposable-definitions.md` § Status Readability).
  - `[FEATURE_STATUS]` glossary row admits `Relocated`.
- `shared/workflow/feature-integration.md` § Status State Machine: `/speckit.feature` protocol row for
  `Sealed → Relocated` (legacy `Completed` only with explicit user ruling) + terminal-pointer paragraph.
- `shared/workflow/acceptance-hardening.md` § Feature Status (schema owner): added
  `### Relocated — the terminal archive/moved pointer` (admitted only via archive-gate; not a live row).
- `docs/reference/commands/feature.md` — stale Feature Statuses table replaced by a pointer to the owner (and
  records the `requirements.md` Status non-lifecycle boundary).
- Existing status-state-machine tests updated (stale-pin updates with dated comments):
  `tests/contract/test_sealed_status_domain.py` (state set = seven + `Relocated`;
  renamed `test_template_transition_table_carries_the_sealed_edges_and_state_set`),
  `tests/contract/test_status_gate_owner.py` (governed state set adds `Relocated`),
  `tests/contract/test_planned_delivery_projection_contract.py` (`STATE_TRANSITIONS` gains the two rows).
- Added `test_relocated_is_in_the_canonical_state_machine_and_integration_protocol` in
  `tests/contract/test_acceptance_state_machine.py`.

**Verification:** same 79-passed command as D3-F004; exit 0.

**Residual note (out of permitted file list):** `templates/feature-index-template.md:20` and
`skills/internal/manage-features/SKILL.md:132` closed status-vocabulary lines still enumerate the seven lifecycle
values without `Relocated`; they were not in this batch's editable files. Reopening condition: when authorized
to touch the status-vocabulary carriers, add `Relocated` to both and update
`tests/contract/test_acceptance_state_machine.py::FEATURE_STATUS_VALUES` (7 → 8). The canonical state
machine, its schema owner, and `non-disposable-definitions.md` are aligned.

### D5-F018 (P2, teams) — team-view restricted frontmatter parser reads block scalars

**Resolution:** extended the closed-subset frontmatter parser in `scripts/python/team-view.py` to parse
`|`/`>` block scalars (`|`, `|-`, `|+`, `>`, `>-`, `>+`, optional indentation indicator) into plain strings
with literal/folded line joining and YAML chomping (clip/strip/keep); nested block scalars under mappings are
supported; inconsistent indentation reports `形态异常`; all other closed-subset behavior unchanged.

**Red → green:**
- Before: `python3 .specify/scripts/python/team-view.py 086-efficient-test-execution --json` (rc 0) →
  `problems: {'goal': '不可读'}`, `other_keys.goal.problem = '不可读'`.
- After: same command (rc 0) → `problems: {}`, `other_keys` item `{'key': 'goal', 'problem': null}`, `goal:
  {declared: true, form: inline, state: goal 需归一为 anchor_slug, identity_unchanged: true}`.
- Across all 25 live `.specify/teams/*/team.md`: zero `goal` / `description` / custom-key block-scalar problems
  remain (`regeneration`, `invariants`, `benchmark`, `sync_constraint`, `layering`, `capability_axes`,
  `build_command` now readable). One unrelated pre-existing problem remains on
  `post-refactor-mechanism-integrity` (`item: 形态异常` from a flow-map value containing ASCII commas; not
  block-scalar related and not introduced by this change).
- Tests: replaced the old pin `test_block_scalar_is_unreadable_not_guessed` in
  `tests/unit/test_team_view_parsers.py` with folded/literal/chomp + nested-custom-key tests; added
  `test_block_scalar_goal_and_custom_keys_are_readable` in `tests/integration/test_team_view_program.py`.
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_team_view_parsers.py tests/integration/test_team_view_program.py tests/integration/test_team_view_degradation.py tests/contract/test_team_view_program_contract.py tests/contract/test_team_view_degradation_contract.py tests/contract/test_team_view_command.py -q`
  → exit 1, `144 passed, 1 failed`; the single failure is the known pre-existing baseline failure
  `tests/contract/test_team_view_degradation_contract.py::test_report_naming_owner_and_schema_unchanged_since_baseline`
  (documented in the batch brief; not touched).

### D6-F015 (P2, mechanisms) — docs-utils validate exits 1 when violations exist

**Resolution:** aligned `--action validate` behavior with the declared `--help` contract
(`0 success; 1 a documented check failed; 2 argument or environment error`): `main()` in
`skills/external/create-docs/scripts/docs-utils.py` returns `1` when `args.action == "validate"` and
`out["violations"]` is non-empty; all other actions and the printed JSON payload are unchanged.

**Red → green:**
- Before: `python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root .` → rc 0 with
  6 violations; on `tests/fixtures/docs_command/messy_project` → rc 0 with 5 violations.
- After: root validate → rc **1** with 6 violations (`broken-link`, `note-frontmatter`,
  `root-entry-oversize`); clean fixture → rc **0** with `{"violations": []}`;
  `python3 skills/external/create-docs/scripts/docs-utils.py --help | grep exit-codes` →
  `exit-codes: 0 success; 1 a documented check failed; 2 argument or environment error`.
- Tests updated: `tests/contract/test_docs_utils_cli.py` (C-7 asserts rc 1; C-9 replaced by
  `test_c9_exit_one_on_violations_zero_on_clean`), `tests/contract/test_docs_pattern_discipline.py`
  (`_validate_json` asserts rc == 1 iff violations else 0), `tests/integration/test_docs_command_scenarios.py`
  (`test_sc006` asserts rc 1), `tests/integration/test_expression_line_pilot.py` S7 checks
  `returncode == (1 if violations else 0) and violations == []`.
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_utils_cli.py tests/contract/test_docs_pattern_discipline.py tests/integration/test_expression_line_pilot.py tests/unit/test_docs_utils_obligation.py -q`
  → exit 0, `70 passed`.
- `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/integration/test_docs_command_scenarios.py -k "sc001 or sc002 or sc006" -q`
  → exit 0, `3 passed`.

**Residual note (out of permitted file list):** `.specify/specs/033-docs-command/contracts/docs-utils-cli.md`
C-9 still documents the pre-change exit semantics (`0=成功（含"发现违规但正常报告"）`); spec files were not in
this batch's editable list. Reopening condition: when spec 033's contract is in scope, update C-9 to the
delivered validate exit contract (1 on reported violations, 0 when clean).

## Changed paths

Canonical:
- `templates/requirements-template.md`
- `templates/feature-details-template.md`
- `shared/workflow/feature-integration.md`
- `shared/workflow/acceptance-hardening.md`
- `scripts/python/team-view.py`
- `skills/external/create-docs/scripts/docs-utils.py`
- `docs/reference/commands/feature.md`

Tests:
- `tests/contract/test_acceptance_state_machine.py`
- `tests/contract/test_sealed_status_domain.py`
- `tests/contract/test_status_gate_owner.py`
- `tests/contract/test_planned_delivery_projection_contract.py`
- `tests/contract/test_docs_utils_cli.py`
- `tests/contract/test_docs_pattern_discipline.py`
- `tests/integration/test_docs_command_scenarios.py`
- `tests/integration/test_expression_line_pilot.py`
- `tests/integration/test_team_view_program.py`
- `tests/unit/test_team_view_parsers.py`

Mirrors synced (`sync-mirrors.py --write --only` for the six canonical prefixes above):
- `.specify/templates/requirements-template.md`
- `.specify/templates/feature-details-template.md`
- `.specify/shared/workflow/feature-integration.md`
- `.specify/shared/workflow/acceptance-hardening.md`
- `.specify/scripts/python/team-view.py`
- `.specify/skills/create-docs/scripts/docs-utils.py`

Mirror check:
`python3 scripts/python/sync-mirrors.py --check --only templates/requirements-template.md --only templates/feature-details-template.md --only shared/workflow/feature-integration.md --only shared/workflow/acceptance-hardening.md --only scripts/python/team-view.py --only skills/external/create-docs/scripts/docs-utils.py`
→ exit 0 (`ok` for all four mirror groups, 6 files byte-identical).

## Pre-existing / unrelated observations (not caused by this batch)

- Known baseline failure: `test_team_view_degradation_contract.py::test_report_naming_owner_and_schema_unchanged_since_baseline`
  (`skills/internal/create-team/SKILL.md` differs from baseline object) — listed as known pre-existing; left untouched.
- Broader out-of-scope contract runs hit pre-existing repo-state failures unrelated to these edits
  (e.g. `test_flow_class_spec_declaration.py::{test_feature_index_has_no_class_column,test_feature_detail_stores_no_class_value}`
  reading retired `.specify/memory/features/077.md`; `test_gate_wiring_081.py` / `test_closure_hard_gate.py`
  fixture/driver baseline checks; `test_seal_boundaries.py` live spec registry difference;
  `test_neutrality_budget.py` gate total 30 > 23.25; `test_docs_command_scenarios.py` historical
  BASE_COMMIT comparison checks). None are in files touched by this batch.
- `post-refactor-mechanism-integrity/team.md` still yields `item: 形态异常` from the pre-existing flow-map
  comma parsing limitation (unrelated to block scalars).

## Anomaly line

未发现异常（无就地修复）

ALIGNMENT-REMEDIATION-DONE
