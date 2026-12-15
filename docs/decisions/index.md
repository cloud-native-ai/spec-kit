# Architecture Decision Records (ADR)

**Readers**: anyone looking up the project architecture decision records.
**Reading scenario**: when you need the ADR list and its status in one place.

Append-only log of significant decisions. Statuses: Proposed | Accepted | Deprecated | Superseded by ADR-XXXX. Never rewrite history — annotate.

| ADR | Title | Status | Date |
|-----|-------|--------|------|
| [0001](0001-adopt-docs-taxonomy.md) | Adopt six-type docs taxonomy with uppercase special-name registry and notes lifecycle | Accepted | 2026-07-28 |
| [0002](0002-reserved-filenames.md) | Reserved Filenames: strict blocking of ALL-CAPS names outside their registered location; directory indexes use index.md | Accepted | 2026-07-28 |
| [0003](0003-memory-terminology.md) | Memory terminology: "memory system" is the umbrella name; the two tiers are session (short-term, forgettable) vs knowledge (long-term); promotion chain session → knowledge → constitution/features | Accepted | 2026-08-03 |
| [0004](0004-two-track-strategy.md) | Two-track strategy: spec-kit is the stable line (stability and bug fixes); ai-harness is the experimental line; no client switching or migration until a recorded revisit trigger | Accepted | 2026-11-24 |

New entries: copy [template.md](template.md), number sequentially (NNNN), add a row here.
