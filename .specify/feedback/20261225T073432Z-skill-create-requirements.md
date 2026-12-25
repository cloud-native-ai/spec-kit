---
id: "20261225T073432Z-skill-create-requirements"
unit_id: "skill:create-requirements"
unit_type: "skill"
run_id: "r20261225T072425Z-140a"
scope: "local"
probe: "skill-create-requirements-wrapup"
kind: "internal"
slice: "skills"
feature: "140-legacy-cleanup-boundaries"
feature_id: "140"
partial: false
created: "2026-12-25T07:34:32Z"
summary: "Requirements stage for line 140-legacy-cleanup-boundaries: authored .specify/specs/140-legacy-cleanup-boundaries/requirements.md (FR-001…FR-024 / SC-001…SC-010 / A-01…A-15 / RS-001…RS-004 / EP-001…EP-"
---

## Review
Requirements stage for line 140-legacy-cleanup-boundaries: authored .specify/specs/140-legacy-cleanup-boundaries/requirements.md (FR-001…FR-024 / SC-001…SC-010 / A-01…A-15 / RS-001…RS-004 / EP-001…EP-006 / 6 user stories / 21 acceptance scenarios) and checklists/requirements.md, registered Feature 140 Draft in .specify/features.md (133 -> 134 data rows and Total Features) and .specify/features/140-legacy-cleanup-boundaries.md. Content: closed legacy cleanup boundary model — candidate kind closed set extended to seven (existing four + removed-legacy-agent-symlink / removed-unregistered-agent-render / removed-compat-alias-file), preservation reason closed set extended to five (existing four + unregistered-agent-slug), 28-slug framework Agent template roster (single runtime owner in OBSOLETE-ASSET-REGISTRY; source = all-history union of agents/templates/*.agent.md), per-directory render filename patterns (.claude/agents/<slug>.md, .github/agents/<slug>.agent.md, .opencode/agents/<slug>.md), legacy symlink normalization into <project>/.specify/agents/, manifest precedence and directory-symlink non-descent, .claudeignore two historical digests, .copilotignore two historical digests, plain-file instruction alias byte-equality gate against .specify/instructions.md, skills aliases non-symlink preservation, bottom-up safe empty-directory prune to removed product roots (.claude/.github/.opencode) without crossing project root, explicit supersession of 138 FR-005's unlink-only directory clause, single-source/union-dedup/dry-run zero-write/archive-first/idempotency/non-blocking path+reason naming, user-content zero touch, docs/tests sync obligations downstream, stage boundaries. Gates: validate-requirements ok 0 error / 0 warning (403 lines / 34 definition rows / 0 shared strings); flow-class lookup execution / - / source=declaration; pre-analyze --stage requirements pass 0 error / 0 advisory (fr=24 sc=10); decomposition --mode plan proceed (fr=24); overlap clear (no declaration artifact; cross-feature overlap deferred to plan Fact Impact Sweep); Input verbatim 100 chars / 202 bytes SHA-256 94348a6962325f37e7feb7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf; E3 not-run-docs-only (stage_base=4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c); Total Features 133 -> 134; other feature rows untouched; historical verification readings recorded in test-evidence/history-verification.txt.

## Optimization Points
- 1) Closed-domain model made decidable: kind seven values / reason five values / roster 28 slugs / four historical digests / three dir filename patterns / prune rule / 138 FR-005 supersession are each pinned in requirements.md § 清理边界模型 with precedence tables; validator ok 0/0 and pre-analyze pass 0/0.
- 2) Fixed-identity scaffold: live branch 140-legacy-cleanup-boundaries would make create-new-requirements.sh derive 141 and attempt git checkout; ran the script in a gitignored branch-free sandbox (max specs number 139) -> BRANCH_NAME 140-legacy-cleanup-boundaries / FEATURE_NUM 140; recorded in test-evidence/scaffold.txt, no branch created or switched.
- 3) Historical verification independent and read-only: 28-slug union equals brief list; 9c5b6398f removed-product agent dirs 25/25/25 with pinned filename patterns and 0 manifest entries (manifest 28 entries all .qoder/agents/); 0d7519521 removed 300 manifest entries; claudeignore/copilotignore each exactly 2 distinct historical digests with source commits (test-evidence/history-verification.txt).
- 4) pre-analyze --stage requirements first run reported 1 missing-path advisory (.specify/shared/glossary.md absent); corrected the pointer to .specify/shared/workflow/glossary.md (project glossary .specify/glossary.md) and reran to 0 error / 0 advisory.
- 5) token-efficiency: a few Bash readouts of giant single-line registry rows (features.md tail, 138 FR-005 multi-keyword extract) exceeded tool preview and spilled to temp files; mitigated by Python field projections and targeted Read ranges. Exact token counts unavailable and not fabricated; no further token-efficiency issue.
- 6) overlap-check reports decision=clear because requirements stage has no delivery declaration yet; cross-feature overlap with 138 and other features is deferred to plan Fact Impact Sweep and disclosed rather than silently accepted.
- 7) Docs Sync Eval: requirements stage touched no docs/ page, template, command, skill or script; conclusion 无需记录 recorded in test-evidence/docs-sync-eval.txt; PLAN-EDIT none; concurrency requested=24 / effective=1 / effective_reason=single-unit.
