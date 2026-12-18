# Plan-stage same-author audit record — 131-pre-action-structure-review

**Date**: 2026-12-18 · **Stage**: plan · **Stage base**: `e72e0f56a`
**Gate**: `.specify/shared/workflow/objective-analysis-gate.md` — the artifacts under audit (`plan.md`, `research.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `contracts/*.md`) were produced in this session by the same model family with multi-pass editing, so the same-author condition **held**.
**Staffing**: detection split into two **disjoint** scopes, each delegated to a fresh-context read-only subagent (Explore, read-only; no writes):
- **Audit A** — Constitution Check compliance: 26-principle roster and per-row verdict/evidence validity vs `.specify/constitution.md` v1.23.0 + the design artifacts.
- **Audit B** — design-bundle completeness and internal consistency: clause ids/coverage, value fidelity against `requirements.md` § Clarified Declared Value Domains, cross-artifact consistency, delivery-surface integrity, Fact Impact Sweep, contract deliberation markers, quickstart per-example premises/pins.
**Downgrade rate**: 0 / 15 — no separate validation wave was staffed; the orchestrator accepted all 15 findings and fixed each in place (none rejected or downgraded). Audit A: 7 findings (3 medium, 4 low). Audit B: 8 findings (3 medium, 5 low).

## Findings and dispositions

| # | Auditor | Propagation surface (first field) | Severity | Defect (file:line) | Disposition |
|---|---------|-----------------------------------|----------|--------------------|-------------|
| A1 | A | `.specify/features/131-pre-action-structure-review.md` / `.specify/features.md` | medium | `CL-01…CL-09` cited as clarification ids but unlabeled in `requirements.md` (`grep CL-0` 0 hits) → dangling citations, pre-analyze `external-clause` advisories | **fixed** — added one numbering-convention definition in `plan.md` Summary (CL-NN = the N-th Q→A of `requirements.md` § Clarifications `### Session 2026-12-18` in order) and referenced it in PA1 |
| A2 | A | `scripts/python/structure-review-check.py` | medium | Row XIV claims single definition point while C-08/C-13 list protocol/position constants (sha256, canonicalization id, class-domain size 4, fallback reason triple) — a fourth duplicate class per Principle XIV | **fixed** — row XIV evidence now names FR-020 / C-08's sanctioned protocol/position schema constants pinned by the declarations guard (explicitly not domain copies); C-08 already states this |
| A3 | A | `plan.md` Summary ledger (inherited by tasks/implement) | medium | Fidelity ledger entry 2 narrowed a multi-gap selection to G2 without recording the other three gaps; `source_span` lacked a line/anchor location; no back-translation check | **fixed** — ledger rewritten in the owner's closed shape: two `carried` entries with `requirements.md **Input**（line 10）` spans, one `dropped` entry for G11/G1/G3 with named gap slot + `disposition: deferred`; back-translation check recorded; numbering convention added |
| A4 | A | `contracts/engine-and-cli.contract.md` C-11 → human-readable face | medium | C-11 human face prints schema keys/codes with no context; row XV asserted "self-explanatory" | **fixed** — row XV evidence rewritten: human face fields fixed by CL-03, `code` + full-sentence `detail`, code meanings owned by the owner doc + declared fact, maintainer baseline reader; C-11 unchanged (CL-03 fixes the line-by-line field names) |
| A5 | A | `none` | low | Row XIII claimed "直接改善" three dimensions with no before/after evidence | **fixed** — row XIII reworded: names the three Agent Work Loop dimensions, cites the Phase 0 zero-hit gap (M-04) as the starting-point evidence, and explicitly does not claim "improved" until implement/review before/after readings |
| A6 | A | `none` | low | Row I said 24 clauses carry FRs "逐条" while FR-001 mapped to no clause | **fixed** (same edit as B3) — FR-001 now covered by C-07 (with the verbatim-Input retention duty) |
| A7 | A | `test-evidence/plan-audit.md` | low | `plan-audit.md` / `plan.jsonl` cited as evidence but not on disk at audit time; no T0/T1/T2 reading recorded | **fixed** — both files landed in this phase (this file and `plan.jsonl`); the direction-audit reading is recorded below |
| B1 | B | `scripts/python/structure-review-check.py` (engine + guards) | medium | `contracts/reading-and-degree.contract.md:21` C-19 routes a non-mapping top-level `units` entry → `input-missing`, while `data-model.md` V-07 put "顶层 units 行非映射" under `input-out-of-domain` | **fixed** — `data-model.md` V-06/V-07 rewritten: top-level units entry non-mapping or missing `unit_id` → `input-missing`; `input-out-of-domain` keeps only domain/type cases (degree/refusal rows non-mapping, lists, supersession non-mapping, etc.) |
| B2 | B | `tests/contract/test_structure_review_judgement.py` | medium | C-16 non-text `class` → `input-missing`, C-18 non-text `unit_id` → `input-missing`, clashed with V-07's blanket type→`input-out-of-domain` wording | **fixed** — V-06 now carries "`class` 缺失或非文本" and "粒度行缺 `unit_id` 或非文本" as `input-missing`; V-07 scoped to domain/type cases; clauses C-16/C-18 unchanged |
| B3 | B | `tasks.md` (traceability derivation) | medium | `feature-ref.md` FR-001 row named no clause; no clause cited FR-001 | **fixed** — C-07 extended with the `**Input**` verbatim-retention duty and FR-001 citation; header union and feature-ref mapping updated |
| B4 | B | `contracts/owner-and-declarations.contract.md` | low | C-07 clause ended `(SC-008)` with no FR citation though its traceability row cited FR-025 | **fixed** — C-07 citation tail now `(FR-001, FR-025; SC-008, SC-010)` and its traceability row agrees |
| B5 | B | `feature-ref.md` | low | Contract `**FR 覆盖**` headers stale vs clause citations (owner file listed FR-008; engine file listed 5 extra) | **fixed** — all four headers regenerated to equal the union of their clauses' FR citations (verified programmatically, 4/4 equal) |
| B6 | B | `tasks.md` | low | C-22 cited SCs as a range `SC-003…SC-006` | **fixed** — enumerated `SC-003, SC-004, SC-005, SC-006`; C-24 tail also enumerated and widened to cite FR-021/FR-023 |
| B7 | B | `data-model.md` | low | E-7 table ordered `degradation_reason` before `supersession`, reversing the declared `structure_block.fields` order | **fixed** — E-7 rows reordered to match the declared order (`… deciding_shape, supersession, degradation_reason`) |
| B8 | B | `none` | low | `plan.md` listed `test-evidence/plan-audit.md` / `plan.jsonl` as landed evidence before they existed | **fixed** — both landed in this phase (pending-at-audit, discharged on write) |

**Count slip noted**: Audit B's closing breakdown summed to 71; the measured Expected Artifact Set is **77** rows = 13 `standard-spec-stage` + 61 `feature-delivery` (of which 48 fixtures) + 1 `pinned-test` + 2 `lifecycle-target` (verified by `plan-gates.txt` Gate 7).

## Post-fix verification (re-run, 2026-12-18)

- `pre-analyze-check.py --stage plan`: `decision=pass`, errors=0 (advisories all missing-path / external-clause; see `plan-gates.txt` Gate 2).
- `validate-decision-tensions.py --spec … --json`: `status=ok`, 0 errors / 0 warnings, 3 records.
- `validate-requirements.py`: `status: ok`, 0 error / 0 warning (requirements unchanged).
- Contract headers == clause-citation union: 4/4 true；`feature-ref.md` FR→clause mapping == actual clause citations: 0 diffs (25 rows); clause ids contiguous C-01…C-24 (24 total).
- Markdown table pipe-count integrity: all 7 design artifacts clean.
- Deterministic gates and clause-form evidence: `test-evidence/plan-gates.txt`.

## Direction audit (Re-Anchoring — T0 / T1 / T2)

- **T0 (enter)**: anchor = plan stage of line 131; RULES = plan only (no implementation edits to `shared/`/`scripts/`/`tests/`/`templates/`), don't change FR/SC/fixed values, don't push, only feature artifacts committed, unattended (no questions). Reading: **on-track**.
- **T1 (after design bundle written)**: re-read rules and `requirements.md` § Clarified Declared Value Domains (25 FR / 10 SC / 9 clarify rulings) before gates. Reading: **on-track**.
- **T2 (after same-author audits)**: 15 findings, all accepted and fixed in place, gates re-run green. Reading: **correction-applied**.
