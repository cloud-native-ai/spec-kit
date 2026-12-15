# Spec archive merge receipt — 2026-12-15

- **Reason**: Five-layer Alignment remediation D3-F011 (user adjudication, 2026-12-15): the canonical spec archive root is `.specify/archive/specs/`; the singular `.specify/archive/spec/` root was merged into it.
- **Method**: `git mv` per directory (archive-not-delete: content byte-identical, history preserved; the empty source root was removed).
- **Before**: `.specify/archive/spec/` — 8 spec directories; `.specify/archive/specs/` — 11 spec directories + `CONSOLIDATION-LEDGER.md`.
- **After**: `.specify/archive/spec/` — absent; `.specify/archive/specs/` — 19 spec directories + `CONSOLIDATION-LEDGER.md` + this receipt.
- **Collisions**: none.
- **Rollback**: git history (`git mv` each destination path back to `.specify/archive/spec/`).

## Moves (source → destination)

| Source | Destination |
|--------|-------------|
| `.specify/archive/spec/002-mcp-tool-call/` | `.specify/archive/specs/002-mcp-tool-call/` |
| `.specify/archive/spec/004-speckit-tools-command/` | `.specify/archive/specs/004-speckit-tools-command/` |
| `.specify/archive/spec/005-tool-skill-ids/` | `.specify/archive/specs/005-tool-skill-ids/` |
| `.specify/archive/spec/011-ai-tools-support/` | `.specify/archive/specs/011-ai-tools-support/` |
| `.specify/archive/spec/014-agent-framework-refactor/` | `.specify/archive/specs/014-agent-framework-refactor/` |
| `.specify/archive/spec/015-role-based-agents/` | `.specify/archive/specs/015-role-based-agents/` |
| `.specify/archive/spec/019-tier2-hermes-iflow/` | `.specify/archive/specs/019-tier2-hermes-iflow/` |
| `.specify/archive/spec/026-agent-team-management/` | `.specify/archive/specs/026-agent-team-management/` |
