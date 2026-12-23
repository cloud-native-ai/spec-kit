# Agent Skills Specification — source and summary

**Readers**: skill authors and reviewers checking the Agent Skills standard this project follows and where its authoritative text lives.
**Reading scenario**: when you need the upstream specification links, the validation tool pointer and the licence note.

- **Authoritative source:** <https://agentskills.io/specification>
- **Upstream repository:** <https://github.com/agentskills/agentskills> (Apache-2.0)
- **Validation tool:** [skills-ref](https://github.com/agentskills/agentskills/tree/main/skills-ref)
- **Licence of this page:** MIT (original work of the spec-kit project)

> This page is an **original summary** written for this project. It reproduces no
> upstream specification text. The upstream specification owns every exact
> constraint — field lengths, character rules, required/optional status — so read
> it there before you rely on a detail. Nothing here is a substitute for it.

## What the format is, in outline

Agent Skills is an open, agent-neutral packaging format for a capability an AI
agent can load on demand. A skill is a directory whose entry point is a single
`SKILL.md`: YAML frontmatter declaring the skill's identity and activation
description, followed by Markdown instructions the agent reads once it decides
the skill applies. Optional sibling directories hold executable scripts,
reference material the agent reads only when needed, and static assets such as
templates or data files.

The design intent is progressive disclosure: a small always-loaded identity
layer, a larger instruction layer loaded on activation, and resources loaded
only when a step actually needs them. That is why the format favours a short
entry file with references one level deep over a single large document.

## How this project uses the format

| Surface | Role |
|---------|------|
| `skills/external/<name>/`, `skills/internal/<name>/` | authored skills (framework source) |
| `.specify/skills/` | runtime projection installed into a project |
| `create-skills` / `improve-skills` skills | authoring and revision workflow |
| `docs/reference/skills/` | this project's own skill documentation |

Project-side conventions that go beyond the upstream format (classification,
`skill_id`, concurrency obligations, mirror parity) are owned by this repository,
not by the specification — see `shared/definitions/skill-reference-definitions.md`
and the `create-skills` skill.

**Delegation declaration.** A skill that delegates a bounded task to another skill
declares the optional `## Delegation Declaration` section in its own `SKILL.md`. Its
semantics, declaration grammar and dynamic-trigger rules are owned by
`shared/definitions/skill-delegation-definitions.md`, and the read-only deterministic
checker is `scripts/python/skill-delegation-check.py`.

**Surface facing (面向).** Every skill declares exactly one facing in its frontmatter
`classification` field — `external` (human-facing) or `internal` (machine-facing). The
closed vocabulary, the equivalence between the two spellings and every rule of the two
contracts are owned by `shared/definitions/surface-interface-definitions.md` (runtime
`.specify/shared/definitions/surface-interface-definitions.md`).

Internal skills are **machine-facing**: they are reached through their declared
`## Programmatic Contract` (invocation / inputs / outputs / failure) and their explicit
`human_entry` — a `/speckit.<stem>` that resolves to a command template, or the literal
`none` when no human entry exists. A person addresses the declared human entry, never the
machine surface directly: when a machine-facing skill is addressed by name from a chat
entry, the carrier fails closed and names that entry (`none` is stated honestly) without
executing any part of the skill. Documentation MUST NOT teach a usage block as the human
entry experience for a machine-facing skill.

## Attribution

The Agent Skills specification is published by the agentskills project at
<https://agentskills.io/specification> under Apache-2.0. This project links to it
and summarises it in its own words; the earlier verbatim snapshot of that
specification was removed in the 2026-11-19 licence review so that no
third-party specification text is redistributed here.
