# DeepSeek Harness

**Readers**: developers using DeepSeek Harness (key `deepseek-harness`) with Spec Kit.
**Reading scenario**: when checking the DeepSeek Harness command surface, instruction mapping, or the evidence boundary behind each claim.

- **Agent key**: `deepseek-harness`
- **Name**: DeepSeek Harness
- **Tier**: 2 (public preview; desktop-first)
- **Agent folder**: `.dsh/`
- **CLI required**: no (`requires_cli: False`; the desktop app needs no CLI, `npx` is an optional route)
- **Official product page**: https://www.deepseek.com/en/harness/ — verified 2026-12-24
- **Developer guide**: https://deepseek-harness.github.io/deepseek-harness/en/guide/quickstart — verified 2026-12-24
- **Source repository**: https://github.com/deepseek-ai/deepseek-harness — verified 2026-12-24
- **Status**: public preview (Preview) — capabilities and conventions may change (official product page, verified 2026-12-24)

> **Link + summary page.** This is an original summary written for this project; no DeepSeek documentation text is reproduced here. Every product fact carries its official source URL and `verified 2026-12-24`, or is explicitly marked **Assumption**.

## What it is (verified 2026-12-24)

DeepSeek Harness (dsh) is a DeepSeek open-source (MIT) agent harness currently in public preview, built on a plugin-oriented architecture (official product page, verified 2026-12-24). It is distributed as a desktop application (macOS Apple silicon / Windows 64-bit downloads) or through a Web UI launched with Node.js via `npx @deepseek-ai/dsh web` (official product page, verified 2026-12-24). Its configuration home is `DSH_HOME` or `~/.dsh` with `settings.yaml` (official config catalog, verified 2026-12-24).

## Command surface (Spec Kit mapping)

Spec Kit ships DeepSeek Harness commands as project-level user-invocable skill bundles:

```text
<project>/.dsh/skills/speckit-<stem>/SKILL.md
```

- **Official skill discovery** (verified 2026-12-24): the project root discovers `<projectRoot>/.dsh/skills` (rank 100, ahead of `<projectRoot>/.agents/skills`) and the user root is `<dshHome>/skills`; skill names are kebab-case (`^[a-z0-9]+(?:-[a-z0-9]+)*$`); both directory bundles `<name>/SKILL.md` and flat files `<name>.md` are supported; frontmatter supports `user-invocable` and `disable-model-invocation` (https://deepseek-harness.github.io/deepseek-harness/en/reference/subsystems/skills.md).
- **Spec Kit adaptation** (**Assumption** / recorded decision): one bundle per canonical command template stem, with exactly three frontmatter fields — `name: speckit-<stem>`, `description` (from the template `short-description`, falling back to `description`), and `user-invocable: true`. Generation fails for an illegal stem or missing description. Spec Kit does not create `.dsh/commands`, `.dshignore`, or a `.dsh/skills` symlink.
- **Argument convention** (verified 2026-12-24 for the official side): official docs describe human slash commands as the `dsh-commands` plugin registry (`name` lowercase without slash, `description`, optional `input.hint`/`attachments`, handler) and do not document a project-level custom command file directory or `$ARGUMENTS` substitution (https://deepseek-harness.github.io/deepseek-harness/en/reference/subsystems/commands.md). Spec Kit therefore keeps the template's literal `$ARGUMENTS` unchanged, sets `arg_format` to `None`, and inserts the fixed input convention line: `Input convention: \`$ARGUMENTS\` denotes the user input supplied with the invocation; DeepSeek Harness documents no runtime substitution.` Runtime substitution is not documented; no multi-argument split or forwarding contract is claimed (**Assumption**).

## Instructions, ignore, agents and skills

| Surface | Spec Kit mapping | Evidence boundary |
|---|---|---|
| Instructions | `_INSTRUCTIONS_FILE_MAP["deepseek-harness"] = "AGENTS.md"` | `dsh-agent-instructions` discovers AGENTS.md-style instruction files under an agent's cwd (official config-catalog/workspace pages, verified 2026-12-24); the exact default candidate list is an **Assumption** |
| Ignore file | none | Official docs show no project-level ignore-file convention — **Assumption**: no `.dshignore` is created |
| Agent definitions | annotated (no render) | No project-level agent-definition file convention was found (official subsystem pages, verified 2026-12-24); `render-agents --ai deepseek-harness` is rejected as annotated non-render |
| Skills link | none | `.dsh/skills` holds the generated real bundles; it is not a symlink to `.specify/skills` |
| CLI existence check | skipped during `init` | `requires_cli: False` — the desktop application needs no CLI (official product page, verified 2026-12-24) |

## Assumptions (explicitly unverified defaults)

- Project-level agent-definition, ignore, and command-file directories: **Assumption** — not documented; Spec Kit does not invent them.
- Exact default instruction-file candidate list behind `dsh-agent-instructions`: **Assumption**; `AGENTS.md` is the mapped entry.
- `$ARGUMENTS` runtime substitution: **Assumption** — undocumented; Spec Kit preserves the literal and states the input convention instead.

## Sources and review record

- Official product page: https://www.deepseek.com/en/harness/ — accessed 2026-12-24
- Official quickstart: https://deepseek-harness.github.io/deepseek-harness/en/guide/quickstart — accessed 2026-12-24
- Official repository: https://github.com/deepseek-ai/deepseek-harness — accessed 2026-12-24
- Official subsystems: https://deepseek-harness.github.io/deepseek-harness/en/reference/subsystems/skills.md, https://deepseek-harness.github.io/deepseek-harness/en/reference/subsystems/commands.md, https://deepseek-harness.github.io/deepseek-harness/en/reference/subsystems/workspace.md, https://deepseek-harness.github.io/deepseek-harness/en/reference/config-catalog.md — accessed 2026-12-24
- Dated research record: `.specify/specs/138-agent-support-rebalance/test-evidence/external-facts-2026-12-24.txt`.

Because DeepSeek Harness is a public preview, later official changes are captured in a new dated evidence file (Q-03 trigger) rather than rewriting this record. Research prototypes and unofficial repositories are not treated as authority.
