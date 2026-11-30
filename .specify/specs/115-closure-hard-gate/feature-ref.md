# Feature Reference — Closure Hard Gate

**Requirement key**: `115-closure-hard-gate` → **Feature 115** Closure Hard Gate（闭合硬门）
**Feature detail**: `.specify/features/115-closure-hard-gate.md` | **Registry row**: `.specify/features.md` (row 115; this plan advances `Draft → Planned`)
**Spec**: `.specify/specs/115-closure-hard-gate/requirements.md` | **Plan**: `plan.md`

## How this plan maps to the Feature

| Feature detail § Key Changes item | Plan delivery | Clause |
|---|---|---|
| 1. Owner page gains the record-based hard gate reading; four conditions / four transitions unchanged | New `### The record-based hard gate at implement close-out` subsection inside `shared/workflow/acceptance-hardening.md` § Feature Status (after the four `Blocked` transitions) | HG-01, HG-02 |
| 2. Driver § Independent Verification gains the implement U4 additive readings | New `**阶段增补读数（115）**` paragraph after the 114 paragraph in `skills/external/sdd-loop-driver/references/stage-prompts.md` | HG-07, HG-08, HG-12 |
| 3. Payload at `EVIDENCE_DIR/closure-verdict.json` in the engine's own `--json-out` shape | E-2 in `data-model.md`; named at both declared sites only (owner + driver) | HG-03, HG-10 |
| 4. Existing closure-consuming command/skill surfaces reach the owner by a one-line pointer | One pointer line each in `templates/commands/implement.md` and `skills/internal/implement-feature/SKILL.md` | HG-09 |
| 5. Contract tests guard owner clauses, U4 readings, fixed name, stability boundary; red first; single test entry | New `tests/contract/test_closure_hard_gate.py`; red leg `test-evidence/hard-gate-red-leg.txt` | SB-01…SB-08 |
| 6. Zero-change boundary | SHA-256 pins + structural pins + declared fan-out containment | HG-11, SB-01, SB-04, SB-05 |

## Deliverable surfaces

| Deliverable | Path | Mirror / generated copy | FR |
|---|---|---|---|
| Owner subsection | `shared/workflow/acceptance-hardening.md` | `.specify/shared/workflow/acceptance-hardening.md` | FR-001, FR-002 |
| Driver U4 readings | `skills/external/sdd-loop-driver/references/stage-prompts.md` | `.specify/skills/sdd-loop-driver/references/stage-prompts.md` | FR-003 |
| Implement command pointer | `templates/commands/implement.md` | `.claude/commands/speckit.implement.md`; `.github/prompts/speckit.implement.prompt.md`; `.qoder/commands/speckit.implement.md`; `.opencode/command/speckit.implement.md` | FR-004 |
| Implement skill pointer | `skills/internal/implement-feature/SKILL.md` | `.specify/skills/internal/implement-feature/SKILL.md` | FR-004 |
| Guard module | `tests/contract/test_closure_hard_gate.py` (new) | — | FR-005 |
| Payload (runtime artifact) | `EVIDENCE_DIR/closure-verdict.json` (per implement close-out) | — | FR-001 |

**Interface changes**: none. No script, CLI option, exit code, sentinel, verdict, reason, status value, transition or dispatch surface changes (HG-11).

## FR → clause → test

| FR | Clauses | Guard tests (`tests/contract/test_closure_hard_gate.py`) |
|---|---|---|
| FR-001 | HG-03, HG-04, HG-05, HG-06 (payload location HG-10) | `test_execution_side_obligations_present`, `test_block_forbids_flip_and_signal_clause`, `test_payload_fixed_name_at_declared_sites` |
| FR-002 | HG-01, HG-02 | `test_owner_subsection_present_with_four_elements`, `test_owner_four_conditions_and_transitions_untouched`, `test_owner_states_not_a_fifth_condition` |
| FR-003 | HG-07, HG-08, HG-12 | `test_u4_additive_readings_present`, `test_u4_failure_modes_named`, `test_waiver_reproduction_clause` |
| FR-004 | HG-09, HG-10, SB-03 | `test_pointer_lines_reach_owner_anchor`, `test_fixed_name_site_census`, `test_single_definition_scan` |
| FR-005 | SB-01…SB-08 | `test_engine_and_sentinel_byte_identity`, `test_declared_fanout_containment`, `test_in_set_structural_invariants`, plus the red leg record |
| FR-006 | HG-11, SB-01, SB-04, SB-08 | `test_engine_and_sentinel_byte_identity`, `test_zero_change_boundary_names`, `test_declared_fanout_containment` |

## SC → evidence

| SC | Criterion (from requirements) | Plan/implement evidence source |
|---|---|---|
| SC-001 | Record-based run present; missing / `block` / earlier-tree payloads produce no flip and no signal | Quickstart S-1…S-3 (executed readings) + `verification.md` status row; the guard pins the owner clause (HG-01/03/04/06) |
| SC-002 | U4 rejections on four fixtures; `accept` passes with the reading recorded | HG-07/HG-08 clause pins + driver U4 procedure (S-4); `verification.md` status row |
| SC-003 | Zero-change: engine + sentinel byte-identical; four conditions / four transitions, exit codes and reason set, and the Acceptance Reality Check's existing contract tests green-or-name-level-baseline (EP-007 fallback) | SB-01 SHA pins; SB-02 name-level comparison over the five modules (ARC's composition guard is `test_acceptance_review_composition.py`) vs `EVIDENCE_DIR/suite-baseline-names.txt`, path in `verification.md` |
| SC-004 | Single owner definition; pointers only | SB-03 scan counts + `test_pointer_lines_reach_owner_anchor` |
| SC-005 | Declared fan-out containment with structural invariants | SB-04/SB-05 guard over `HARD_GATE_BASE_SHA`/`HARD_GATE_END_SHA`; in-set invariants |

**Spec directory artifacts**: `plan.md`, `research.md`, `data-model.md`, `contracts/hard-gate-obligations.contract.md`, `contracts/stability-boundary.contract.md`, `quickstart.md`, `feature-ref.md`, `test-evidence/` (plan-stage readings), later `tasks.md` / `verification.md`.