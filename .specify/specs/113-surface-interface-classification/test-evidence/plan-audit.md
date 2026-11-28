# Plan Same-Author Audit — Feature 113 (2026-11-28)

**Gate**: `.specify/shared/workflow/objective-analysis-gate.md` · **Condition**: the scored artifacts were authored by this plan run in the same session, through several editing passes; self-review is weak evidence. Detection was delegated to two fresh-context read-only subagents over disjoint scopes; the author validated and repaired. Detection and validation are disjoint (the auditors produced no finding they then validated).

**Scopes**: A = `plan.md`, `research.md`, `data-model.md`; B = `contracts/` ×6, `quickstart.md`, `feature-ref.md`. No file pair was audited twice.

## Scope A (9 findings: 0 blocking / 6 important / 3 suggestion)

| # | Derived severity | Finding | Disposition |
|---|------------------|---------|-------------|
| A1 | important | Constitution row II claimed Feature 113 advanced Draft → Planned while both carriers still read Draft | Fixed: both carriers advanced in this run (features.md row 113, Feature detail) |
| A2 | important | Plan cited `test-evidence/plan-stage-2026-11-28.md` and `plan-audit.md` before they existed | Fixed: both records written before commit |
| A3 | important | Decision Tensions `N/A` while the 跨团队 line admitted an external contract change; PA2/PA4 unrecorded | Repaired by rationale: the 跨团队 line now states the owner's admissibility rule 3 (the path-only mechanism satisfies both binding constraints, so the choice is a normal trade-off, not a retained tension); PA2/PA4 remain requirements-mandated implementation consequences. No T-record added; severity unchanged |
| A4 | important | Humanize `mode` domain / routing table owned by 080's data-model but absent from every change list; the options axis was not in the input set | Fixed: runtime owner-pointer moves to `references/run-mode.md` (080 data-model stays a dated record, not edited); `options_present` added as a declared routing input with top-down row 4 < row 5 order (research D-006, plan PA4, human-facing C-311) |
| A5 | important | No RS row covered FR-010/FR-011/FR-018; EP-006/EP-007/EP-010 orphaned | Fixed: RS-006 `FR` cell extended (FR-011/FR-018) with EP-006; RS-008 added (FR-010, EP-007); RS-002/RS-003 cite EP-010 |
| A6 | important | The 062 dependency bullet omitted its verification while the run had read it | Fixed: `.specify/specs/062-humanize-command/verification.md` added to the declared block |
| A7 | suggestion | `plan-integrity.txt` key was undefined and not reproducible | Fixed: the producing one-liner and key definitions are pasted in the file (`technical_context_sections=1`) |
| A8 | suggestion | EP-010 evidence mischaracterised `/usr/bin/python3` as pytest-less | Fixed: the venv's system-site-packages isolation is named as the cause; the falsified verdict and fallback stand |
| A9 | suggestion | Constitution table hid the `NON-NEGOTIABLE` annotation and row VII evidence was thin | Fixed: row VII carries the annotation and names the Workflow Gates block |

## Scope B (15 findings: 4 blocking / 9 important / 2 suggestion)

| # | Derived severity | Finding | Disposition |
|---|------------------|---------|-------------|
| B1 | blocking | `inventory-truncated` was both a finding (exit 1) and an exit-2 state | Fixed: truncation inside a detected mode is a finding at exit 1; exit 2 is input error / `owner-unavailable` only (checker C-204, research D-004) |
| B2 | important | Humanize routing change (`options_present`, row 5, `session-summary`, options-only refusal) absent from the contracts; options-only fit no trigger/kind | Fixed: human-facing C-311 now states the input, row order, mode value, parse-refusal status and runtime owner |
| B3 | blocking | Substitution record and traceability named IP-07; the pin that breaks on a fifth row is IP-05 | Fixed: IP-05 is the updated pin (four→five rows); IP-07 anchors are explicitly preserved (human-facing C-312 traceability, feature-ref § 6, research M-019/D-013, plan source tree) |
| B4 | blocking | C-503 removed one of four recompute limbs while claiming the four stayed unchanged | Fixed: three remaining recompute conditions; the owner page's marker bullet is removed (C-503, research D-008) |
| B5 | important | C-107 said copies carry no independent declaration while client mode treats copies as authoritative | Fixed: C-107 scopes framework-source projection vs client-install authoritative copy, with dedupe/agreement |
| B6 | important | C-404 forbade "registration in the command namespace" while commands delegate to internal skills; the carrier decision over lookup outcomes was undefined | Fixed: delegation is distinguished from registration; C-407 declares the invocation channel and a total decision over found-external / found-internal / not-found / unclassified / error |
| B7 | important | Quickstart S-8 said "all 18 external surfaces" (external surfaces = 51) | Fixed: "all 51 external surfaces (33 commands + 18 external skills)" |
| B8 | important | S-3 exercised 4 of 8 finding kinds under an "every kind" title | Fixed: four more fixtures added (`invalid`, `command-entry`, `truncated`, `client-disagreement`) with expected exits |
| B9 | blocking | `dangling-classification` had no scan scope; the tracked tree already has a marker under `tests/` | Fixed: scope is the declaration roots excluding `tests/`, `.specify/archive/`, `.specify/specs/`, `.specify/history/` and ignored paths (classification C-109, checker C-202, data-model E-5/I-10) |
| B10 | important | Substitution records lacked the affected tests and zero-regression evidence | Fixed: feature-ref § 6 rows name `test_script_interface_contract.py` (marker-limb / `--emit-rule`), IP-05/IP-07 and the 61-skill equivalence; C-506 names the tests |
| B11 | important | C-405/C-406 traceability pointed at the wrong planned tests | Fixed: both point at `test_surface_interface_contract.py::test_fail_closed_no_half_actions` (fixture-driven) |
| B12 | important | SC-006 evidence covered owner/pointer and checker red but not template enforcement (FR-014) | Fixed: `test_skills_template_requires_classification` and `test_create_skills_skeleton_requires_classification` added to § 2 and § 5 |
| B13 | important | Quickstart S-6's "carrier passes programmatic" premise had no clause or test | Fixed: C-407 declares the channel and the total decision; S-6 cites the clause and both fixtures |
| B14 | suggestion | Surface-classification header omitted FR-011; C-107 guard assignment mismatched | Fixed: FR-011 added; C-107's projection half assigned to the owner/copy guard and client-mode test |
| B15 | suggestion | S-2's intermediate red was written as an expectation with no real-tree route; C-505 said "runtime surface set" but measured skills only | Fixed: S-2 is a prediction pinned by the missing-marker fixture and replaced by a post-B0 capture; C-505 says "skill surface set" |

## Result

- **Same-author condition**: held; both scopes were delegated to fresh-context read-only auditors.
- **Findings**: 24 (4 blocking / 15 important / 5 suggestion).
- **Disposition**: 23 repaired in the artifacts; 1 (A3) repaired by rationale with severity unchanged; **0 severity downgrades**.
- **Anomaly lines returned by the auditors**: all named states in the tables above; all are repaired or explicitly dispositioned; no unresolved anomaly remains.
- **Post-repair gates**: pre-analyze plan `decision=pass` 0 error / 48 expected advisories; requirements validator 0/0; tension validator `ok`; plan integrity 1/1/0/1; workspace clean.