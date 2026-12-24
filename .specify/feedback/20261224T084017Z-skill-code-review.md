---
id: "20261224T084017Z-skill-code-review"
unit_id: "skill:code-review"
unit_type: "skill"
run_id: "r20261224T025726Z-138a"
scope: "local"
probe: "skill-code-review-wrapup"
kind: "internal"
slice: "skills"
feature: "138-agent-support-rebalance"
feature_id: "138"
partial: false
created: "2026-12-24T08:40:17Z"
summary: "Code segment for 138-agent-support-rebalance range db0372394..8fa0823bd (493 changed files; renderer text): triage=run, receipt 493 changed / 151 judged / 342 generated skipped / 0 gap; segment blocke"
---

## Review
Code segment for 138-agent-support-rebalance range db0372394..8fa0823bd (493 changed files; renderer text): triage=run, receipt 493 changed / 151 judged / 342 generated skipped / 0 gap; segment blocked; gate=deny blocking-unresolved; blocking 1 / important 2 / suggestion 1 / nitpick 0 / question 0 / praise 2; capture skipped hat=framework. Blocking: manifest-driven legacy cleanup/migrate path traversal (src/specify_cli/__init__.py:2367; independently validated confirm). Important: DSH short-description-only rejection (l.1847); surface-interface-check misses DSH bundles (line 77).

## Optimization Points
- 1) Path traversal from raw manifest keys into project_path/rel -> unlink() and _migrate_archive_target Path(rel).parts; enforce normalization + workspace/archive containment. 2) DSH description falls back only after requiring description (contract says short-description first). 3) surface-interface-check TOOL_COPY_DIRS/_copy_token omit .dsh/skills bundles (marker line 6 beyond first 5 lines). 4) generate-instructions tools-utils gate is an undeclared traceability deviation (suggestion).
