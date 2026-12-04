# Plan Audit — same-author detection record（120-pinning-methodology）

**Date**: 2026-12-02 · **Stage**: plan · **Condition**: same-author — the plan artifacts (`plan.md`, `research.md`, `data-model.md`, `contracts/` ×6, `quickstart.md`, `feature-ref.md`) were authored in an unbroken requirements → clarify → plan chain by the same agent lineage. The objective-analysis gate（`shared/workflow/objective-analysis-gate.md`）therefore fired: detection was delegated, validation stayed with the author.

## Delegation

Two fresh-context, read-only detectors（general-purpose subagents; disjoint scopes; fast-fail injection clause carried in both briefs; explicit anomaly line required on return):

- **Detector A — Constitution Check**: verify the 24-row table against `.specify/constitution.md` v1.21.0; open each cited artifact and judge whether the referenced body carries the mapped obligation.
- **Detector B — plan integrity / traceability / tensions**: plan integrity gate, FR→clause and SC→evidence coverage as assertions (quote the referenced bodies), decision-tension admissibility, closed-set-claim decidability, quickstart example states, internal consistency.

Mechanically derived premises handed to the detectors: 24 principles, 21 FR, 8 SC, 44 clauses across 6 files, 8 entities, 16 invariants, 20 validation rules, 8 quickstart scenarios, 1 `# Implementation Plan:` heading, stamp present, 0 placeholders.

**Disclosure**: the two earlier **research** dispatches（Explore, read-only) did **not** carry the fast-fail injection clause. Their outputs are measurements, not state changes; every claim they produced that this record or the plan relies on was re-measured directly（M-01…M-09). The omission is disclosed here per fast-fail's "nothing to report is still something to say" discipline.

## Findings and dispositions

| # | Detector | Propagation surface | Finding | Disposition |
|---|----------|---------------------|---------|-------------|
| 1 | A | `plan.md § Constitution Check` XIV; `contracts/layer-model.contract.md` C-12; `contracts/boundaries.contract.md` C-28; `data-model.md` E-3 | Term collision: 「层令牌」 already owns a value domain at `shared/declarations/facts/prompt-adherence-layers.yaml`（`host-prompt` / `project-rules`）; the new page declared a second "layer-token set" | **Adopted (repair)** — the pinning set is qualified as **pin-layer tokens（钉住层令牌）**; a fifth disambiguation added（C-09 / C-28 / R-01 / E-3）; row XIV evidence now names the separation |
| 2 | A | `plan.md` Re-check line; PA1; `research.md`; `plan-stage-status`; registry row + detail | `test-evidence/plan-audit.md` cited but absent | **Resolved by this record** — it is this run's pending output; every forward citation now has its file（written before the stage commit) |
| 3 | A | `plan.md § Constitution Check` XXII | Row claimed `on-track` verdicts with no recorded verdict | **Adopted** — § Direction audit below records the verdicts; row XXII cites this file |
| 4 | A | `plan.md § Phase 1 summary` | Stale “S-1…S-6” | **Already fixed** before the finding returned（edited to S-1…S-8 before detector completion; stale read). Verified: quickstart carries 8 scenarios |
| 5 | A | `plan.md § Constitution Check` I | Citation sets understated vs contract headers | **Adopted** — row I expanded (owner-page FR-020/A-10; layer-model FR-005; guidance-patterns FR-021; boundaries FR-011) |
| 6 | B | same as #2 | `plan-audit.md` absent | same disposition as #2 |
| 7 | B | `plan.md § Technical Context`; registry row + detail | Test-status contradiction：`not-run-docs-only` vs the E3 `executed-pytest` record | **Adopted** — plan Technical Context was already corrected in-run; the registry row and detail wording corrected now to the executed targeted run |
| 8 | B | `contracts/guards.contract.md` C-41; `feature-ref.md` SC-006 | FR-018's gate-hit containment leg（scanner per-finding output, empty allowed delta）had no clause | **Adopted** — C-41 now freezes five lists including `gate-hits.txt`（`scan-confirmation-gates.py --json`, comparison unit = finding lines）; PA5 / R-08 / SC-006 / quickstart S-3 updated |
| 9 | B | `research.md` R-08 | Scanner glob `skills/*/scripts/*check*.py` matches nothing; skill scanners sit one level deeper | **Adopted** — globs corrected to `skills/external/*/scripts/*check*.py` + `skills/internal/*/scripts/*check*.py` |
| 10 | B | `plan.md § Phase 1 summary` | Stale “S-1…S-6” / “premises-listed” wording | **Already fixed** before the finding returned; the summary now reads S-1…S-8 and “disclaimed per example with premises” |
| 11 | B | `feature-ref.md § FR map`; `owner-page.contract.md` C-10; `distribution.contract.md` C-36 | FR-003 mapped to a clause that declares FR-005; two clauses carried no FR pointer | **Adopted** — FR-003 → layer-model C-12/C-13/C-17 only; C-10 → FR-012/FR-019（A-04）; C-36 → FR-019（A-07) |
| 12 | B | `contracts/guards.contract.md` C-37 | Module scope omitted the guidance/pattern structural checks placed in `test_pinning_owner_page.py` | **Adopted** — C-37 scope expanded |
| 13 | B | `contracts/guards.contract.md` C-41; PA5; R-08; quickstart S-3 | Inventory comparison unit stated three ways | **Adopted** — unified: inventory output **excluding the volatile `generated_at:` line** |
| 14 | B | `quickstart.md` header | “Seven verification scenarios” vs eight sections | **Adopted** — corrected to “Eight” |

**Rates**: 14 raw findings；adopted-in-loop 10；resolved by landing this record 2；stale reads already fixed before return 2；open 0. Detector anomaly lines returned: 9; all disposed by the above. Validation downgraded 0 findings on substance（the two “already fixed” rows are snapshot timing, not downgrade).

## Direction audit（re-anchoring verdicts, XXII）

- **T0（after context load / before filling）**: `on-track` — anchor（plan stage, docs-only, no push, only this feature's artifacts）and rules（unattended / fast-fail / gates / budget）re-read.
- **T1（after plan artifacts landed）**: `correction-applied` — two gate failures repaired in passing: the `expected_sacrifice` double-SC binding in T-002 and the dangling `C-1` reference in `research.md`.
- **T1（after detector returns）**: `correction-applied` — the 10 adopted findings repaired in place; the layer-token collision was a correction (one reading consistent with XIV / FR-011: keep both closed sets distinct with qualified naming), local and reversible, no downstream premise falsified.
- **Decision-needed**: none.

## What this record is not

Detection only. No detector validated its own finding; the author validated and fixed. This record adds no scoring, threshold or second audit surface.