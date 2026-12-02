# Clarify Detection Record — 120-pinning-methodology (Mode A)

**Date**: 2026-12-02
**Condition**: same-author — `requirements.md` was authored minutes earlier by the same agent lineage (requirements → clarify chain without a break), so the coverage scan was delegated per `shared/workflow/objective-analysis-gate.md`.
**Delegation**: three fresh-context, read-only detectors (SDD Clarify Analyzer), disjoint scopes; no two agents audited the same section pair.
- Scope A: Related Feature / Overview / Assumptions & Decisions / Clarifications (+ registry and glossary cross-checks)
- Scope B: User Scenarios & Testing (5 stories / 18 scenarios) / Edge Cases (9)
- Scope C: Requirements (21 FR) / Key Entities / Runtime Stack / Success Criteria (8 SC) / Shared Strings (4) / Out of Scope

Mechanically derived premises handed to the detectors: FR=21, SC=8, stories=5, scenarios=18, assumptions A-01…A-10=10, edge cases=9, STR rows=4 (validator: 4 shared strings).

## Findings and dispositions

| # | Scope | Finding (anchor) | Propagation surface | Disposition |
|---|-------|------------------|---------------------|-------------|
| 1 | A | `Related Feature: Need clarification` (L12–13) | `features.md` + spec | **Adopted** → Q1: Feature 120 registered. Detector suggested next-free ID 117; validation against branch occupancy (115/117/118/119 held by parallel lines) and the 116 shared-number-space precedent overrode it to **120** — the one downgraded recommendation this run |
| 2 | A | Seal disambiguation target "Feature 099 的 seal 语义" is not a path; no framework-source owner page exists | owner page | **Adopted (repair)** → FR-011 now cites `scripts/python/seal-utils.py` (receipt schema, `pinned_commit`; owner-selection order: code first) |
| 3 | A | Version pinning "相关 Tool 记录" names no existing record | owner page | **Adopted (repair)** → FR-011 path anchor = `pyproject.toml` dependency declaration |
| 4 | A | A-08 "plan MAY add existing surfaces" defers the surface set to plan | `plan.md` | **Not carried** — A-08 already bounds plan to existing surfaces with MUST NOT invent new commands/skills/runtime; no acceptance change |
| 5 | A | A-10 measuring unit deferred to the not-yet-written owner page | `tasks.md` | **Not carried** — the owner page MUST own the unit (one-source-of-truth); A-10/SC-002 already say the guard reads that declaration |
| 6 | A | A-06 says the glossary term is registered "at wrap-up"; row already present | none | **Not carried** — the sentence records the requirements wrap-up fact truthfully; state verified (see glossary evidence: exactly one binding, `auto`/`proposed`) |
| 7 | B | US2 independent test rests on 抽查 while SC-003 claims a mechanical guard | `tests/contract/` | **Adopted** → Q4: mechanical scan reusing SC-002's counting unit, with inverse sample; sampling is advisory only |
| 8 | B | US1 AC1 "非仅描述" lacks a predicate | none | **Not carried** — SC-001 supplies the decidable predicate (per-face assertion + mutation leg) |
| 9 | B | "Pin without owner" prohibition lacks a mutation leg | `plan.md` | **Not carried** — mechanically covered by FR-021's resolver guard / SC-007 dead-pointer inverse sample, and conceptually by FR-007 anti-pattern #4 on the owner page |
| 10 | B | Routing-style scenarios assert authoring acts, not artifact states | none | **Not carried** — US2/US3 independent tests already include fixture application; scenario level stays narrative |
| 11 | B | Pattern-set phrasing vs A–E tokens | `tasks.md` | **Not carried** — wording-level; FR-013 fixes A–E |
| 12 | B | Content conflict vs ownership conflict not distinguished by a scenario | none | **Not carried** — US1 AC2 and Edge Case 2 address different subjects; no contradiction |
| 13 | B | Downstream-not-refreshed negative direction unobserved | `tests/integration/` | **Not carried** — the edge case states the boundary; acceptance is the fresh-init fixture |
| 14 | B | US5 containment baseline discharged only at implement time | none | **Not carried** — inherent to the implementation-entry baseline design; not an ambiguity |
| 15 | C | FR-009's "该文件" is indefinite across two real files for a byte-diff claim | owner page | **Adopted** → Q2: framework source `shared/definitions/prompt-adherence-definitions.md` only |
| 16 | C | Guard basenames (`skill-shape.py`, `redline-check.py`, `surface-interface-check.py`, `sync-mirrors`) do not resolve as written | `tasks.md`/`contracts/` | **Adopted (repair)** → repo-relative paths in FR-008 / FR-015 / FR-017 |
| 17 | C | Container audit ("zero new mechanism") had no comparand inventory | `plan.md` | **Adopted** → Q5: `surface-interface-check.py --action inventory` member list + store/scanner/network inventory, allowed delta empty |
| 18 | C | Glossary proposal already landed (FR-011 reads as create) | owner page | **Not carried** — landing was authorized at the requirements wrap-up; no duplicate created; state verified and kept `proposed` |

Orchestrator-sourced (context load, outside the delegated scopes): the improve-skills entry-pointer landing file was ambiguous between several references → **Adopted** → Q3 (`references/constraint-placement.md`, keeping SC-004's "two skill surfaces" count).

## Rates and anomalies

- Raw findings: 18; adopted into artifacts: 8 (5 clarifications + 3 repair arenas); not carried: 11 (capped by `none`/covered propagation, reasons above); detector recommendations overridden in validation: 1 (ID 117 → 120, branch-occupancy evidence).
- Detector anomaly lines: three (`ANOMALY: …` — US2 sampling basis; FR-009 indefiniteness; Seal owner absence). All disposed by the adjudications above; none left open.
- No finding was silently dropped; each non-carried item names the covering requirement or the reason.