# Feature Reference — FR → Clause / SC → Evidence

**Bound Feature**: Feature 118 — Implement Declared-Branch Traceability（实现声明分支追溯）
**Feature detail**: `.specify/features/118-implement-branch-traceability.md`
**Binding basis**: standalone Feature registered at the clarify checkpoint; 114’s introspection coverage
table defers ai-harness 100 REC-W1 to the implement-skill owner (requirements.md § Clarifications QA-1).
This plan maps the bound spec onto that feature without creating, merging or deprecating any other
Feature.

## FR → Clause / Deliverable

| FR | Clause(s) | Deliverable |
|----|-----------|-------------|
| FR-001 | C-101…C-107, C-111, C-112, C-201, C-206 | Checker source+mirror; Step 0 entry-baseline capture; gate re-derivation |
| FR-002 | C-107…C-109 | Anchor grammars + existence resolution + per-row `justification` (anchor–branch, validated by C-107) in the ledger |
| FR-003 | C-110…C-112, C-202, C-203, C-205 | Inventory regeneration; reading slots in `verification.md`; gate item |
| FR-004 | C-111, C-204, C-205 | NEW-test-name-shaped named escalation of untraceable rows |
| FR-005 | C-301…C-307 | Closed-set containment declaration; allowed-set drift guard |
| FR-006 | C-307, C-308 | Existing completion conditions byte-identical; no command/gate-file edits |
| FR-007 | C-101, C-306 | Single owner declaration + template pointer + mirror regeneration |
| FR-008 | C-205, C-207 | Self-application at this feature’s own implement run |

## SC → Evidence

| SC | Evidence |
|----|----------|
| SC-001 | Seeded fixture red/green pair (quickstart 1–2) run through the single test entry; both readings archived |
| SC-002 | This feature’s own `verification.md` reading: `declared=traced+untraceable`, `untraceable=0` |
| SC-003 | Two `derive` runs on one tree → identical comparable inventory + counts (determinism test) |
| SC-004 | Untraceable rows carry position + reason + cited-unresolvable anchors; zero silent absorptions (ledger coverage ⇒ exit 2) |
| SC-005 | Allowed-set drift guard + restricted baseline diff; deletion drill turns the guard red |
| SC-006 | `run-tests.sh --names-out` baseline/final name-level `comm -13` empty; existing contract tests green |
| SC-007 | Owner marker count = 1; mirror `diff`/`--check` clean; duplicate-obligation scan zero |