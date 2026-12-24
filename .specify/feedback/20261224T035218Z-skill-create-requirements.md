---
id: "20261224T035218Z-skill-create-requirements"
unit_id: "skill:create-requirements"
unit_type: "skill"
run_id: "r20261224T025726Z-138a"
scope: "local"
probe: "skill-create-requirements-wrapup"
kind: "internal"
slice: "skills"
feature: "138-agent-support-rebalance"
feature_id: "138"
partial: false
created: "2026-12-24T03:52:18Z"
summary: "Requirements stage for line 138-agent-support-rebalance: authored .specify/specs/138-agent-support-rebalance/requirements.md (FR-001…FR-022 / SC-001…SC-011 / 12 shared strings / A-01…A-20 / RS-001…RS-"
---

## Review
Requirements stage for line 138-agent-support-rebalance: authored .specify/specs/138-agent-support-rebalance/requirements.md (FR-001…FR-022 / SC-001…SC-011 / 12 shared strings / A-01…A-20 / RS-001…RS-004 / EP-001…EP-006) and checklist, registered Feature 138 Draft in .specify/features.md (131 → 132 rows/header) and .specify/features/138-agent-support-rebalance.md. Content: official support set closed to six keys codex/qodercli/deepseek-harness/hermes/qoder/qoder-ide; removed opencode/GitHub Copilot/Claude from all support surfaces with write-before reject and enumerated obsolete cleanup (init delete / migrate archive, user content untouched); added DeepSeek Harness with official-source facts (desktop/web preview, .dsh/skills SKILL.md bundles, AGENTS.md-style instructions, no $ARGUMENTS substitution, no fabricated command dir/ignore, agent annotated) and explicit assumptions, prototype excluded; Qoder family three explicit keys with Desktop/CLI/IDE differences, shared .qoder surfaces, shared .qoder/agents common-field render, legacy qoder key migration to qodercli; aliases/sanitize/migrate/dogfooding/mirrors/docs/glossary convergence and test pin update scope. Gates: validate-requirements ok 0 error/0 warning (385 lines / 33 definition rows / 12 shared strings); flow-class lookup execution / - / source=declaration (before owner-unavailable); pre-analyze --stage requirements pass 0 error/0 advisory (fr 22 sc 11); decomposition --mode plan proceed (fr 22); overlap clear (no declaration artifact); Input verbatim 310 chars / 440 bytes SHA-256 e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a; E3 not-run-docs-only stage_base=9c5b6398f784ecbb6fd8066d29ea4b632d539d79; fixed-identity 138 scaffold executed in branch-free sandbox (live branch scan would yield 139) recorded in test-evidence/scaffold.txt.

## Optimization Points
- 1) Total Features premise in brief verified: base registry had 131 data rows / **Total Features**: 131 (max ID 137, gaps 54/66/67/104/121/133), so Feature 138 registration lands 132 rows / 132 header with no correction needed.
- 2) create-new-requirements.sh auto-numbering scans existing branch 138-agent-support-rebalance and would derive 139 and attempt branch switch; used a branch-free sandbox view with dummy specs max 137 to produce exact 138 JSON/template while honoring no-branch-switch (test-evidence/scaffold.txt).
- 3) External facts verified via official DeepSeek Harness and Qoder sources captured 2026-12-24 (test-evidence/external-facts-2026-12-24.txt); unverified claims (Qoder IDE VS Code lineage beyond commission, Qoder Desktop instruction convention, DSH default instruction candidates/agent file/ignore/project command dir) recorded as explicit Assumptions rather than invented; local research prototype excluded as authority.
- 4) Qoder family shares .qoder/ per official docs, which collides with the existing folder-uniqueness pin and old qoder=CLI key semantics; resolved by family-level folder exception, qoder reassigned to Desktop, CLI moves to qodercli, no hidden alias, shared .qoder/agents render restricted to common fields (maxTurns/color unmapped).
- 5) vscode-settings.json is used for all assistants (not Copilot-only) and codexignore-template stays for codex; cleanup registry extended only with enumerated framework-owned legacy paths (symlink target / pinned legacy digest / render-manifest hash) preserving user and modified content.
- 6) token-efficiency: used targeted Read/Grep excerpts, batched Python scans and captured gate outputs instead of whole-file dumps; deterministic checks by programs; no new token-efficiency issue found; exact token counts unavailable and not fabricated.
