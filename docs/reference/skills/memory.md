# Memory System (memory-as-files)

**Readers**: contributors working with the memory-as-files layer over the session and knowledge stores.
**Reading scenario**: when you need the memory record/recall mechanics, `memory-utils.py` actions or the store boundary.

Spec Kit keeps a dynamic, file-based memory layer alongside the static memory assets
(`constitution.md`, `features.md`, `features/<ID>.md`, `tools.md`). It records the
non-derivable takeaways of conversations that happen **through** Spec Kit commands and
skills, so later sessions can build on prior decisions, preferences, and working state.

The design borrows the "memory as files" idea from
[agentscope-ai/ReMe](https://github.com/agentscope-ai/ReMe) but intentionally omits the
heavy parts: there is **no vector store** — retrieval scans the entry files'
keyword/tag scoring.

## Terminology (ADR-0003)

**"Memory system" is the umbrella name for this entire layer** — the engine, the two
skills, and the two top-level tier stores (`.specify/session/`, `.specify/knowledge/`).
It is never the name of one tier, and it is never a directory name. The two
archive tiers are always referred to by their scope names:

- **session — short-term memory**: working context (progress, in-flight state). The
  *forgettable* tier.
- **knowledge — long-term memory**: cross-session, project-global knowledge (stable
  preferences, conventions, lasting decisions). The *durable* tier.

Say "session vs knowledge", never "memory vs knowledge" — the latter collides with the
umbrella name and is ambiguous.

**Maturity promotion chain:** `session → knowledge → constitution/features`. Working
notes mature into distilled knowledge; knowledge that becomes durable project truth is
promoted into the static memory assets (`constitution.md`, `features.md`, `tools.md`)
and must not remain duplicated in `knowledge/` afterwards.

## Scope boundary

This memory only records LLM conversations that are **driven by a Spec Kit command or
skill** — not arbitrary chat. Because Spec Kit is scaffolding (it cannot intercept raw
model turns), the agent writes memory deliberately while executing a command/skill. The
engine enforces the boundary: every `record` must carry a `--source` of the form
`/speckit.<command>` or `skill:<name>`, and any other source is rejected.

## Layout

```
.specify/
  session/            # short-term / working memory (append-only)
    <UTC-ts>-<slug>.md
  knowledge/          # long-term / distilled memory (upsert by slug)
    <slug>.md
```

Each tier is a first-class top-level store under `.specify/` (feature 105); the memory
system has no shared container directory and no scalar state (req 055).

- **session** — ephemeral working context of a current effort (progress, in-flight state).
  Safe to prune.
- **knowledge** — durable, cross-session knowledge (stable preferences, conventions,
  lasting decisions). Re-recording the same title updates the existing entry.

**Governed session retention**: `/speckit.sanitize --lane retention` consumes session
records and deletes them only after a durable carrier exists. Run-determination records
are retired only when `settled_at` is present; free-form session notes need a promotion
decision first (a `knowledge/` entry, a `.specify/history/` entry, or an explicit
`ephemeral` label). The default grace after the receipt, and the closed store roster a retention
run may scan, are machine facts owned by
`shared/declarations/facts/memory-retention-thresholds.yaml#/statement` and read by
`scripts/python/record-retention.py`; this page states the judgement (what is retired, and what is
never retired) and reaches the numbers by that pointer. `prune` remains the low-level age/count
bound; it does not perform the promotion/receipt gate and should not be used as the primary
retention path.

Each entry is a Markdown file with YAML frontmatter (`id, scope, source, feature, tags,
title, created, session_id, summary`) plus a body. Conflict-free store discipline
(req 055): the per-scope entry list is **derived on demand** by scanning `*.md`
frontmatter — never persisted — so concurrent records across branches never share a
write target. A legacy per-scope `index.json` is read as a read-only fallback and
retired on the first mutating action or `reindex`.

### What NOT to store

Never store anything derivable from project state — code, architecture, file layouts, git
history, or anything already in the constitution / features / tools registries. Memory is
only for **non-derivable** context.

The universal recording obligation and the repeated-emphasis promotion trigger are owned by
`shared/guidelines/knowledge-promotion.md`; the answer-landing table is owned by
`shared/guidelines/ask-record-repeat.md`. This document owns the store mechanics and does not
restate those rules.

## Engine: `memory-utils.py`

The engine is a shared, standard-library-only script at
`.specify/scripts/python/memory-utils.py` (source: `scripts/python/memory-utils.py`).

| Action | Purpose |
|--------|---------|
| `record` | Write one entry to `session` or `knowledge` (the only write target is the entry file itself). Requires a valid `--source`. |
| `recall` | Search by `--query` keywords + `--tags` / `--source` / `--feature` / `--since` filters; ranks by keyword overlap and recency. |
| `list` | List the most recent entries in a scope (no query). |
| `prune` | Low-level bound on short-term memory via `--max-entries` and/or `--max-age-days` (no promotion/receipt gate; governed consumption is `/speckit.sanitize --lane retention`). |
| `reindex` | Explicit migration entry point (req 055): derives entries from the files and retires a legacy per-scope `index.json`. Idempotent. |

Example:

```bash
# capture a decision to short-term memory
python3 .specify/scripts/python/memory-utils.py --action record \
  --scope session --source "/speckit.plan" \
  --title "Chose JWT auth" --tags "decision,auth" --feature "012-auth" \
  --content "User picked JWT over sessions; API must stay stateless."

# recall it later
python3 .specify/scripts/python/memory-utils.py --action recall \
  --scope all --query "jwt auth" --limit 5
```

`record`, `prune`, and `reindex` always print JSON. `recall` and `list` print human-readable
text by default; pass `--format json` for machine parsing.

## Skills

Two skills wrap the engine for agent use:

- **memory-record** — the capture half. Invoked during/after a `/speckit.*` command or skill
  to distill and persist a takeaway. Chooses `session` vs `knowledge` and sets the correct
  `--source`.
- **memory-recall** — the retrieval half. Invoked at task start (or mid-task) to pull
  relevant entries and fold them into working context.

Both reference the engine as `${SKILL_WORKDIR}/.specify/scripts/python/memory-utils.py` and
operate on the two memory tiers under `${SKILL_WORKDIR}/.specify/session/` and
`${SKILL_WORKDIR}/.specify/knowledge/`.
