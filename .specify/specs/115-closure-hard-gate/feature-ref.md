# Feature Reference — Closure Hard Gate

**Requirement key**: `115-closure-hard-gate` → **Feature 115** Closure Hard Gate（闭合硬门）
**Feature detail**: `.specify/features/115-closure-hard-gate.md` | **Registry row**: `.specify/features.md` (row 115; plan-stage advanced `Draft → Planned`; current status Ready for Review)
**Spec**: `.specify/specs/115-closure-hard-gate/requirements.md` | **Plan**: `plan.md`

## How this plan maps to the Feature

| Feature detail § Key Changes item | Plan delivery | Clause |
|---|---|---|
| 1. Owner page gains the record-based hard gate reading; four conditions / four transitions unchanged | New `### The record-based hard gate at implement close-out` subsection inside `shared/workflow/acceptance-hardening.md` § Feature Status (after the four `Blocked` transitions) | C-101, C-102 |
| 2. Driver § Independent Verification gains the implement U4 additive readings | New `**阶段增补读数（115）**` paragraph after the 114 paragraph in `skills/external/sdd-loop-driver/references/stage-prompts.md` | C-107, C-108, C-112 |
| 3. Payload at `EVIDENCE_DIR/closure-verdict.json` in the engine's own `--json-out` shape | E-2 in `data-model.md`; named at both declared sites only (owner + driver) | C-103, C-110 |
| 4. Existing closure-consuming command/skill surfaces reach the owner by a one-line pointer | One pointer line each in `templates/commands/implement.md` and `skills/internal/implement-feature/SKILL.md` | C-109 |
| 5. Contract tests guard owner clauses, U4 readings, fixed name, stability boundary; red first; single test entry | New `tests/contract/test_closure_hard_gate.py`; red leg `notes/red-first-evidence.md` | C-201…C-208 |
| 6. Zero-change boundary | SHA-256 pins + structural pins + declared fan-out containment | C-111, C-201, C-204, C-205 |

## Deliverable surfaces

| Deliverable | Path | Mirror / generated copy | FR |
|---|---|---|---|
| Owner subsection | `shared/workflow/acceptance-hardening.md` | `.specify/shared/workflow/acceptance-hardening.md` | FR-001, FR-002 |
| Driver U4 readings | `skills/external/sdd-loop-driver/references/stage-prompts.md` | `.specify/skills/sdd-loop-driver/references/stage-prompts.md` | FR-003 |
| Implement command pointer | `templates/commands/implement.md` | `.claude/commands/speckit.implement.md`; `.github/prompts/speckit.implement.prompt.md`; `.qoder/commands/speckit.implement.md`; `.opencode/command/speckit.implement.md` | FR-004 |
| Implement skill pointer | `skills/internal/implement-feature/SKILL.md` | `.specify/skills/internal/implement-feature/SKILL.md` | FR-004 |
| Guard module | `tests/contract/test_closure_hard_gate.py` (new) | — | FR-005 |
| Payload (runtime artifact) | `EVIDENCE_DIR/closure-verdict.json` (per implement close-out) | — | FR-001 |

**Interface changes**: none. No script, CLI option, exit code, sentinel, verdict, reason, status value, transition or dispatch surface changes (C-111).

## FR → clause → test

| FR | Clauses | Guard tests (`tests/contract/test_closure_hard_gate.py`) |
|---|---|---|
| FR-001 | C-103, C-104, C-105, C-106 (payload location C-110) | `test_execution_side_obligations_present`, `test_block_forbids_flip_and_signal_clause`, `test_payload_fixed_name_at_declared_sites` |
| FR-002 | C-101, C-102 | `test_owner_subsection_present_with_four_elements`, `test_owner_four_conditions_and_transitions_untouched`, `test_owner_states_not_a_fifth_condition` |
| FR-003 | C-107, C-108, C-112 | `test_u4_additive_readings_present`, `test_u4_failure_modes_named`, `test_waiver_reproduction_clause` |
| FR-004 | C-109, C-110, C-203 | `test_pointer_lines_reach_owner_anchor`, `test_fixed_name_site_census`, `test_payload_fixed_name_at_declared_sites`, `test_single_definition_scan` |
| FR-005 | C-201…C-208 | `test_engine_and_sentinel_byte_identity`, `test_declared_fanout_containment`, `test_in_set_structural_invariants`, plus the red leg record |
| FR-006 | C-111, C-201, C-204, C-208 | `test_engine_and_sentinel_byte_identity`, `test_zero_change_boundary_names`, `test_declared_fanout_containment` |

## SC → evidence

| SC | Criterion (from requirements) | Plan/implement evidence source |
|---|---|---|
| SC-001 | Record-based run present; no-record (text-only) and `block` fixtures produce no flip and no signal; earlier-tree payloads are detected by the SC-002 reading-identity check and verdict comparison (no separate fixture) | Quickstart S-1/S-2 (executed accept/block readings; S-3 is the C-105 input-defect reading) + the C-104 clause pin + `verification.md` status row |
| SC-002 | U4 rejection branches named in the driver paragraph — missing/empty/unparsable/identity-mismatched payload, non-`accept` payload, non-`accept` re-run, verdict mismatch, unreproducible waiver — with the accept release path and the reading-record duty; measured as text conformance, not behavioral fixtures | C-107/C-108/C-112 clause pins (`test_u4_*`); S-4 enumeration; `verification.md` status row |
| SC-003 | Zero-change: engine + sentinel byte-identical; four conditions / four transitions, exit codes and reason set, and the Acceptance Reality Check's existing contract tests name-level compared against the frozen failed-name baseline (EP-007 fallback) | C-201 SHA pins; C-202 name-level comparison over the six-module set (ARC's composition guard is `test_acceptance_review_composition.py`; the owner-page schema guard is `test_acceptance_schema_ownership.py`) vs `EVIDENCE_DIR/suite-baseline-names.txt`, path in `verification.md` |
| SC-004 | Single owner definition; the driver reference carries only the U4 reading procedure and the pointer; the implement command/skill consumer surfaces carry only pointers | C-203 scan counts + `test_pointer_lines_reach_owner_anchor` |
| SC-005 | Declared fan-out containment with structural invariants; declaration-driven classes must equal their mechanical derivation | C-204/C-205 guard over `HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA`; in-set invariants (the spec-directory slice measured over `HARD_GATE_IMPLEMENT_ENTRY_SHA`..`HARD_GATE_END_SHA`); derivation equality |
| SC-006 | Guard module present with the FR-005 group and the red-first record | `tests/contract/test_closure_hard_gate.py` + `notes/red-first-evidence.md` + `test-evidence/guard-full-run.txt` (C-206) |

**Spec directory artifacts**: `plan.md`, `research.md`, `data-model.md`, `contracts/hard-gate-obligations.contract.md`, `contracts/stability-boundary.contract.md`, `quickstart.md`, `feature-ref.md`, `test-evidence/` (plan-stage readings), later `tasks.md` / `verification.md`.