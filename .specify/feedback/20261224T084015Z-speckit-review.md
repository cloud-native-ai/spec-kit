---
id: "20261224T084015Z-speckit-review"
unit_id: "/speckit.review"
unit_type: "command"
run_id: "r20261224T025726Z-138a"
scope: "local"
probe: "speckit-review-wrapup"
kind: "internal"
slice: "commands"
feature: "138-agent-support-rebalance"
feature_id: "138"
partial: false
created: "2026-12-24T08:40:15Z"
summary: "Feature 138-agent-support-rebalance review (REVIEW_BASE=db03723945320b464095f87d82b246b4b2451c6f, REVIEW_HEAD=8fa0823bd7fce9ac8c087cff47d00a51c581429e, 493 changed files): four segments + ARC verdict "
---

## Review
Feature 138-agent-support-rebalance review (REVIEW_BASE=db03723945320b464095f87d82b246b4b2451c6f, REVIEW_HEAD=8fa0823bd7fce9ac8c087cff47d00a51c581429e, 493 changed files): four segments + ARC verdict BLOCKED. Process pass (P0 0 / P1 6 / P2 5, findings F1-F11); artifact pass (373/373 required-present + 195/195 declared deletions absent, P0 0, no findings); implementation pass (P0 0; targeted 22-module run rc 1, 4 failed / 197 passed all in the frozen 286 baseline, comm -13 = 0 new failures; smoke 59 passed rc 0); code blocked gate=deny blocking-unresolved (receipt 493 changed / 151 judged / 342 generated skipped / 0 gap; blocking 1 / important 2 / suggestion 1 / praise 2; blocking manifest-driven legacy cleanup/migrate path traversal at src/specify_cli/__init__.py:2367 independently validated confirm; 2 important answered). ARC accept/agree pre-migration (claimed Implemented, final_path pass 7/7). Transition Implemented -> Ready for Review REFUSED: condition (c) failed (1 blocking entry), carriers remain Implemented, blocking-unresolved recorded; unattended halt-and-report.

## Optimization Points
- 1) Blocking path traversal in manifest-driven legacy cleanup/migrate (src/specify_cli/__init__.py:2367): normalize/validate manifest keys and enforce workspace/archive containment before unlink/archive. 2) DSH short-description-only template rejected (l.1847) and surface-interface-check misses DSH bundles (line 77). 3) Process friction: rendered agents ship model: auto causing launch failures; watch-target window stretched by deadline+grace; missing worktree_path falsely DEAD; 47 analyze open M/L have no disposition carrier; scaffold derives number+1 and attempts checkout; implement.jsonl lacks verifier-dispatch rows.
