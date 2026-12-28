# Phase 0 Research — Plan Fact Impact Sweep & Expected Artifact Set（计划期事实影响清扫与预期制品集）

**Feature**: 117 | **Date**: 2026-11-30 | **Spec**: `.specify/specs/117-plan-fact-impact/requirements.md`

Evidence roots (read-only, never runtime dependencies):
ai-harness `100-migrate-skill-prefix/review.md` § 5.1 REC-T1 (F1, F6), `090-loop-state-recovery/review.md` § 5.1 REC-T1 (F10–F12, F14), `099-pre-action-structure-review/review.md` § 5.1 REC-T1 (F1); this repository's `[ARTIFACT_EXPECTED_SET]` review payload and `shared/workflow/acceptance-hardening.md` § Review Composition.

## D-1 — The expected-set declaration lands inside `## Project Structure`, and the derivation rule keeps its owner

The review artifact segment already derives its denominator as "stage rules ∪ the feature's `plan.md` § Project Structure". Writing the declaration there makes it an input of the existing rule with no new derivation, no second enumeration and no new validator (FR-005, FR-006; A-03). The section is an H3 (`### Expected Artifact Set`) so the H2 sequence of the plan template is unchanged; the only H2 added to that template is `## Fact Impact Sweep`.

Placement constraint measured from a pinned test: the Decision Tensions adjacency clause in `tests/contract/test_decision_tension_contract.py` requires `## Decision Tensions` to be the direct successor of `## Constitution Check` and `## Project Structure` to be its direct successor. Therefore both new plan-template surfaces sit at or after `## Project Structure`: `### Expected Artifact Set` inside it, and `## Fact Impact Sweep` immediately after it. The sweep section and the declaration are both settled before the plan checkpoint, so their document order carries no semantic dependency.

## D-2 — The sweep record is a document record, not a new engine

Each changed fact class records a search pattern and a test-tree scope; each executed search records the exact command and the complete hit result; a zero-hit fact records its pattern, command and an explicit zero-hit reading (FR-001, FR-002). Hits are classified `affected` or `coincidental`; an affected entry carries the repo-relative test path (node id when the runner can select it), the current pinned text and the expected re-pin line (FR-003). The plan author executes the searches; the templates carry the obligation and the contract tests pin its shape. No grep engine, gate or store is added (FR-011; A-02). Re-running a recorded command must reproduce the same hit set — the reproducibility property SC-001 measures.

## D-3 — Tasks consumes two sources through one section

`## Plan-Derived Coverage` in the tasks template requires every affected pinned test and every expected-artifact-set member to map to at least one owning task row; the mapping action is produce, update, or execute its re-pin; any unclaimed entry blocks the tasks document from being judged complete (FR-004, FR-008). The create-tasks skill is NOT modified: it already treats `templates/tasks-template.md` as its structure source (`skills/internal/create-tasks/SKILL.md` § Workflow step 3), so the template section is part of what the generator reads. This keeps the change set at the four owners named in A-01.

## D-4 — The feature-detail projection is pointer-shaped and mechanically zero-copy

`## Planned Delivery` carries exactly two pointer lines — the expected artifact set (with its declaration form: standard or reduced) and the sweep result (affected entries, or `no hits`) — and no member list, hit list, assertion text or count (FR-009). SC-006 fixes the verification as a mechanical grep over the instantiated fixture section for member names, assertion text and counts, all zero; the zero-hit fixture writes `no hits`.

## D-5 — Fixtures: one seeded tree, three plan shapes, two delivery projections, two lifecycle readings

- Seeded fixture: one planted token, one planted count and one planted wording, each pinned by at least one fixture test; it proves SC-001 (complete enumeration, re-pin pairs, reproducible commands).
- Plan shapes: a standard-set plan, a reduced-set plan with per-member reasons, and a plan missing the declaration; the first two are accepted by the contract-test judgment helper, the third is red (SC-004; US2 Independent Test).
- Tasks shapes: a fully claimed tasks fixture and one with an unclaimed member (red).
- Delivery projections: a with-hits instance and a zero-hit instance (`no hits`).
- Lifecycle readings: a closure-registry-shaped fixture (one row per file with a registration rule) and a no-target fixture whose plan records explicit `none` (FR-007; SC-004).
- Fixture Python files that pin facts are small, fast and pass in the main suite (the `tests/fixtures/non-disposable/corpus-*` precedent); the re-pin rehearsal that edits a copy runs in a temp workdir and never mutates the live fixture.

## D-6 — Stability envelope and its baseline readings

Measured on the pre-implementation tree (2026-11-30, this worktree):

| Reading | Value | Command | Evidence |
|---------|-------|---------|----------|
| Confirmation-gate total | **30** (destructive 22, governance_kept 7, reversible 1), violations 0 | `python3 .specify/scripts/python/scan-confirmation-gates.py --summary` | `test-evidence/plan-baseline-scanner.txt` |
| Mirror drift | zero — all pairs byte-identical | `python3 scripts/python/sync-mirrors.py --check` | `test-evidence/plan-baseline-mirrors.txt` |
| New section literals in the test tree | 0 hits each (explicit zero-hit readings) | four `grep -rn <literal> tests/` runs | `test-evidence/plan-sweep-zero-hit-readings.txt` |
| Owner references in the test tree | 33 hit lines across 28 unique files | five `grep -rl <owner path or name> tests/ --include=*.py` runs | `test-evidence/plan-sweep-owner-path-hits.txt` |
| Baseline failing names (full suite, fast tier) | 223 names — environment-sensitive; Feature 114's 2026-11-28 readings for the same suite were 229 / 236 / 220 | `run-tests.sh --names-out` | `test-evidence/plan-full-failed-names.txt` (`plan-full-suite-summary.txt`) |
| Baseline failing names in the touched contract-test subset | 6 — a subset of the full-suite list | `run-tests.sh --names-out` over the 15 candidate modules | `test-evidence/plan-baseline-failed-names.txt` |

The 6 touched-subset failures are pre-existing and unrelated to this feature: three stale pins of the confirmation-gate total at 27 while the tree already measures 30 (`test_neutrality_budget.py::test_c4`, `::test_c5`, `test_user_facing_comprehension_doc.py::test_gn_c2`), two decision-tension terminology pins, and one flat-discovery roster pin. The full suite's 223 names are the broader pre-existing debt; a grep of the suite transcript for this feature's spec and feature-detail paths returns no failure that names them, so the plan-stage edits introduced no new failing name. The implement stage compares failures by name against this baseline and records the delta; a NEW name is a regression.

Scanner design constraint: the scanner's scanned surface includes `templates/*.md` and `skills/**/*.md`. New template and skill text must contain no `BLOCKING_PATTERNS` wording and no destructive-gate wording that would add a counted gate; the total must stay 30.

Neutrality constraint: `tests/contract/test_neutrality_budget.py`'s neutrality legs forbid repository-specific names (`spec-kit`, `specify-cli`, `specify_cli`, `cloud-native-ai`) and this repository's own spec-directory examples inside `templates/`. New template text stays project-neutral and generic.

Shared-breakage constraint: the plan template's existing literals pinned by `tests/contract/test_validate_tasks_parallel_safety.py` (the run-and-paste duty and the pattern-scope note) and the create-plan skill's three pinned phrases must survive; additions are allowed, removals are not.

## D-7 — The create-plan skill carries two mandatory steps and two readings

One new workflow step (`### Step 4.6`) is inserted before the integrity gate (Step 5): (a) the fact-impact sweep, executed before the plan is finalized; (b) the expected-artifact-set finalization at the plan checkpoint; the plan stage's completion report gives both readings. Existing plan-stage gate criteria and verdicts stay byte-unchanged; the skill edits are additive (FR-010, FR-011).

## D-8 — SC-005 is expressed through the feature's own declaration

SC-005's original allowed-difference enumeration omitted the contract tests and fixtures that SC-003/SC-004 require, which made the containment claim unsatisfiable. The requirements were corrected upstream (plan-session adjudication QA-10) so the allowed set is "the members declared in this plan's § Expected Artifact Set plus this spec directory, the feature registry and the bound feature detail". The correction is disclosed; it changes no other stability assertion.

## Open risks

- R-1: A later feature may repair the 069a hash-manifest debt (`tests/contract/test_expression_compatibility.py`), at which point the create-plan skill's material edit will need a declared allowance entry; the sweep records it as a coincidental hit today because the guard cannot currently evaluate it.
- R-2: Fixture grep reproducibility depends on recording commands with repo-root-relative paths and stable patterns; tasks will pin the fixture commands verbatim.
- R-3: The three stale total pins (27 vs 30) remain red after this feature; the stability claim is "total unchanged at 30", not "those pins turn green".