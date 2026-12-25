---
id: "20261225T124229Z-skill-implement-feature"
unit_id: "skill:implement-feature"
unit_type: "skill"
run_id: "r20261225T072425Z-140a"
scope: "local"
probe: "skill-implement-feature-wrapup"
kind: "internal"
slice: "skills"
feature: "140-legacy-cleanup-boundaries"
feature_id: "140"
partial: false
created: "2026-12-25T12:42:29Z"
summary: "Implement stage for 140-legacy-cleanup-boundaries completed end to end across 6 packages (T001–T056, 56/56 tasks closed): closed legacy cleanup boundary model landed in src/specify_cli/__init__.py (7 "
---

## Review
Implement stage for 140-legacy-cleanup-boundaries completed end to end across 6 packages (T001–T056, 56/56 tasks closed): closed legacy cleanup boundary model landed in src/specify_cli/__init__.py (7 kinds / 5 reasons / 28-slug roster / 2x2 ignore digests / 3 layouts / 3 product roots in OBSOLETE-ASSET-REGISTRY; 3 new agent-dir predicates, ignore & plain-file alias gates, shared empty-ancestor prune, init summary threading, migrate same-source dry-run zero-write apply archive-first idempotence); tests first (red-run three labeled blocks, 12-node behavior guard, 3-node single-source guard with mutation drill, re-pinned asset cleanup contract, extended fixtures); docs/reference/commands/migrate.md synced with existing faces preserved and mirrors rc 0; quickstart S-1…S-10 rehearsed with S-10 teardown residual 0; verification SC-001…SC-010 pass (final 7/7) + smoke 12 passed exit 0 + red-run blocks valid + GATE-1…GATE-6 PASS (targeted 26 passed, regression 94 passed, NEW failures 0; mirrors/regen rc 0; 56/56 closed; smoke/final-path 7/7; GATE-5 A–E pass; gitignore classify intended denied 0); record-based hard gate reading on candidate tree C 38eb8139a7caa3e1dc732ae6a18c05fbc128844b → exit 0 verdict=accept claimed_status=Planned (final_path 7/7, reasons=[], waived=[]), single close-out commit flips both carriers Planned→Implemented with Total Features 134 unchanged and all other rows untouched; docs-sync conclusion recorded; PLAN-EDIT none; no push/branch/worktree/main-repo/status-spine write.

## Optimization Points
- 1) Program-first closure and gate checks: closure-acceptance-check / run-tests.sh / sync-mirrors / regen-command-copies / gitignore-gate produced deterministic verdicts; final targeted 26 passed and regression 94 passed with 0 failed-name entries and zero new failures vs baseline.
- 2) token-efficiency: batched Read/Grep, single-run full captures, JSON summaries and count-level projections avoided whole-file dumps; exact token counts had no trusted source so recorded not_evaluated without fabrication.
- 3) Residual risk disclosed: LC_ALL=C comm over the frozen baseline-failed.txt warns on sort order (baseline is sorted under default locale); final failed-name lists are empty and sorted-both comparison yields 0 new failures; no second --full was run.
