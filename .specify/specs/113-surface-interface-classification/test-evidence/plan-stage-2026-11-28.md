# Plan Stage Evidence — 2026-11-28

Line `113-surface-interface-classification`; run `r20261128T014100Z-113-plan`; stage `plan` attempt 1; baseline `e4bedc2d2` (clarify close-out); branch `113-surface-interface-classification` (shared tree, per the state spine).

## Mode & inputs

- **Class**: `flow_class=execution`, `flow_type=-`, `source=declaration` — read once with `flow-class-check.py --action lookup --unit-id "spec:113-surface-interface-classification"` (rc 0). Execution-class obligations apply: dynamic Constitution Check, Execution Premises, Inherited Blockers, contracts and zero-regression evidence.
- **Inputs read**: `requirements.md` (18 FR / 6 SC; A-01…A-08; three clarify rulings), `.specify/constitution.md` v1.20.0, `.specify/features/113-surface-interface-classification.md`, the measured carriers in `research.md`, the flow-class precedent (`shared/definitions/flow-class-definitions.md` + `scripts/python/flow-class-check.py`), the script-interface owner and checker, the humanize skill and its run-mode/report-shape references, the command generator and copy toolchain, the pre-analyze/tension/workspace engines, and the 112 plan set as the same-shape precedent.
- **Unattended, no user questions**: plan-level adjudications recorded as PA1…PA11 in `plan.md`; the marker-semantics ruling is inherited from requirements by pointer.
- **Same-author scoring (PA1)**: delegated to two fresh-context read-only subagents over disjoint scopes (A: plan/research/data-model; B: contracts/quickstart/feature-ref). Detection only; the author validated and repaired. Report: `test-evidence/plan-audit.md`.

## Execution record (concurrency)

`requested=1`; `effective=not_evaluated`; `effective_reason=dependency-edge`.

Units were enumerated before the shape was chosen: U1 research → U2 `plan.md` decisions → U3 `data-model.md` → U4 contracts ×6 → U5 `quickstart.md` + `feature-ref.md` → U6 Feature Integration → U7 gates → U8 same-author audit. Each successor was blocked by its predecessor (contracts reference the data model; the quickstart exercises the contracts; the registry edit follows the design set; the audit follows the landed artifacts), so the chain is serial under the condition-bound code `dependency-edge` from `shared/declarations/facts/serial-reason.yaml`; the evidence form is each predecessor's completion pointer (the file written, listed under "Artifact paths" below). One native Explore delegation served U1 as a single read-only delegation — not a concurrency carrier under `shared/definitions/subagent-definitions.md` § Three Execution Modes. No per-unit dispatch/settle intervals were recorded, so `effective` is the literal `not_evaluated`, never a number.

## Phase 0 — measured baselines (detail in `research.md` § 1)

| Measurement | Value |
|-------------|-------|
| Surfaces | 33 commands (0 classified), 18 external + 43 internal skills (all classified, 0 mismatches) = **94** |
| Classification consumers | only `scripts/python/script-interface-check.py` (Declared Exceptions recompute + `--emit-rule`); no `src/speckit_cli` consumer |
| §1.5 old-vs-new equivalence | 61 skills, **0 divergences**, old third-party 18 = new 18 (`plan-equivalence.txt`) |
| Mirror / copy baselines | `sync-mirrors.py --check` rc 0 (scripts 136, shared 133, projections ok); `regen-command-copies.py --check` rc 0 |
| Flow-class inventory | 94 units, 0 findings (`plan-baseline-flowclass.txt`) |
| Test entry | default ladder finds no pytest; `SPECKIT_PYTHON=/usr/local/bin/python3` collects 4 tests in 0.12 s (`plan-tests-collect.txt`) |
| Command docs | 31 files; `status`/`measure` missing (pre-existing gap, PA9) |
| Generator | `generate_commands` writes a shared AUTO-GENERATED marker line; `.qoder` is the only frontmatter tool |
| Dependency records | 089 `deferred_tasks` (T081/T086); 080 verification `SC-001`/`SC-004` partial; 062 all pass |

## Phase 1 — design artifacts produced

| Artifact | Path | Count |
|----------|------|-------|
| Plan | `plan.md` | 23-row dynamic Constitution Check (all Pass) · Decision Tensions `N/A` + four trigger lines · 11 execution premises (EP-010 `falsified` + `fallback`) · 3 inherited-blocker dispositions (`not-applicable`) · mirror obligations · gate/audit record |
| Research | `research.md` | 38 measurements (M-001…M-038) · 14 resolved design points (D-001…D-014) |
| Data model | `data-model.md` | 11 entities (E-1…E-11) · 26 invariants (I-1…I-26) · 6 state domains |
| Contracts | `contracts/` | 6 files, **62 clauses**: surface-classification (12), checker (10), human-facing (12), machine-facing (10), marker-migration (8), rollout (10) |
| Quickstart | `quickstart.md` | 8 scenarios; S-1/S-7/S-8 gap measurement executed, the rest pinned per example with premises |
| Feature reference | `feature-ref.md` | binding, delivery surfaces, mirror map, FR-001…FR-018 → clause map, SC-001…SC-006 → evidence map, 2 substitution records, B0…B4 |

## Gates (verbatim captures)

- **pre-analyze `--stage plan`**: `decision=pass`, `errors=0`, `advisories=48`, `waived=0`; `fr=18 sc=6 clauses=62 files=13` → `pre-analyze-plan.txt` / `.json`. All advisories are the expected missing-path of this feature's not-yet-created implementation files plus external-namespace clause mentions (`IP-05`, `IP-07`). No error.
- **pre-analyze `--stage requirements`** (post-correction re-run): `decision=pass`, `errors=0` → `plan-pre-analyze-requirements.txt`.
- **requirements validator** (post-correction): 0 error / 0 warning; 210 lines / 24 definition rows / 4 shared strings → `plan-requirements-validator.txt`.
- **Decision-tension validator**: `status: ok`; 0 records, N/A form accepted → `plan-tensions.txt`.
- **Plan integrity**: `h1_heading=1`, `feature_stamp=1`, `placeholder_tokens=0`, `technical_context_sections=1` (the key is defined and the producing one-liner is pasted in the file) → `plan-integrity.txt`.
- **Workspace guard**: snapshot then check → `{"status": "clean", "changed": []}` → `workspace-plan.json` / `workspace-plan-check.txt`.
- **Mirror / copy / flow-class / test-entry baselines**: rc 0 / rc 0 / 94 units 0 findings / 4 collected → the four baseline files.

## Same-author audit (PA1)

- **Condition**: the scored artifacts were authored by this run; self-review is weak evidence, so detection was delegated to fresh-context read-only subagents.
- **Scopes**: A = `plan.md`, `research.md`, `data-model.md`; B = `contracts/`, `quickstart.md`, `feature-ref.md`. Disjoint; no file pair audited twice.
- **Findings**: 24 total — A: 0 blocking / 6 important / 3 suggestion; B: 4 blocking / 9 important / 2 suggestion.
- **Dispositions**: 23 repaired in the artifacts before commit; 1 (A3, Decision Tensions) repaired by making the cross-team rationale explicit under the owner's admissibility rule 3 rather than adding a T-record; severity unchanged. Downgrade rate 0. Full table: `test-evidence/plan-audit.md`.
- **Post-audit gate re-runs**: all gates re-run after the repairs and remain green (numbers above are the final ones).

## In-passing corrections and anomalies

Corrections (one reading consistent with the recorded intent, local and reversible):

1. **Requirements § Runtime Stack premise cells**: prose values replaced by `EP-NNN` ids (duty ① of `shared/workflow/acceptance-hardening.md` § Execution Premises); RS-006's `FR` cell extended with FR-011/FR-018; RS-008 added for the humanize runtime surface (FR-010, EP-007). No FR/SC/STR id changed; the requirements validator and the requirements pre-analyze were re-run once.
2. **Inherited-blocker join keys**: `080-humanize-run-output/verification.md` carries the historical `079` numbering on its first line; the dispositions use `079:SC-001_status` / `079:SC-004_status` verbatim and the plan states the reason.
3. **Feature detail `080` path**: the clarify detail named a non-existent `.specify/features/080-humanize-run-output.md`; corrected to the existing spec path.
4. **Plan artifacts**: the audit's clause/exit/test-pin/scope corrections (see `plan-audit.md`), all landed before the commit.

No unresolved anomaly. Known dispositions: EP-010 is a `falsified` premise with `fallback` (SPECKIT_PYTHON workaround; the default ladder is unchanged); the `status`/`measure` documentation gap is disclosed and outside FR-015 (PA9); the 48 pre-analyze advisories are expected and named.

## Feature integration

- `.specify/features.md` row 113: status **Draft → Planned**, plan-stage note appended; header `Total Features: 109` unchanged (no new feature).
- `.specify/features/113-surface-interface-classification.md`: status **Planned**, Latest Review plan entry, Key Changes/Implementation Notes refreshed, Status Tracking `Planned` line marked achieved, related files extended.

## Artifact paths written by this stage

`plan.md`, `research.md`, `data-model.md`, `contracts/` ×6, `quickstart.md`, `feature-ref.md`, `test-evidence/plan-stage-2026-11-28.md`, `test-evidence/plan-audit.md`, `test-evidence/plan-integrity.txt`, `test-evidence/plan-tensions.txt`, `test-evidence/plan-requirements-validator.txt`, `test-evidence/plan-pre-analyze-requirements.txt`, `test-evidence/pre-analyze-plan.{txt,json}`, `test-evidence/plan-baseline-mirrors.txt`, `test-evidence/plan-baseline-copies.txt`, `test-evidence/plan-baseline-flowclass.txt`, `test-evidence/plan-tests-collect.txt`, `test-evidence/plan-equivalence.txt`, `test-evidence/workspace-plan.json`, `test-evidence/workspace-plan-check.txt`, `requirements.md` (premise cells + RS-006/RS-008), `.specify/features.md` (row 113 only), `.specify/features/113-surface-interface-classification.md`.

**Next stage**: `tasks` (driver dispatch; not started here).