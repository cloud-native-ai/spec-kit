# Supported Agent Tools

**Readers**: developers picking a supported AI coding assistant or comparing tier assignments before running `specify init`.
**Reading scenario**: when you need the roster of supported agent tools, the Qoder family differences and the pointer to each per-tool CLI reference page.

Spec Kit's `specify` CLI can bootstrap its `/speckit.*` command surface into a
number of AI coding agents. The authoritative list lives in `AGENT_CONFIG` and
`_ASSISTANT_TIERS` in [src/specify_cli/__init__.py](../../../src/specify_cli/__init__.py).

This directory collects a concise reference for each officially supported agent.
Every per-tool page is an **original summary plus links** to the tool's official
documentation (source URLs noted at the top of each file); no vendor documentation
text is reproduced. Sources were last reviewed on 2026-12-24 — always confirm
against the upstream source for the latest details.

> **Terminology**: "tools" in this document means **AI agent CLIs** (Codex CLI,
> Qoder CLI, …). It does *not* mean the **Tool definition records** owned by
> `/speckit.tools` — those are pre-verified capability records under
> `.specify/tools/`, defined in
> [tool-definitions.md](../../../shared/definitions/tool-definitions.md). A third
> sense, an agent's `tools:` frontmatter key, is its **tool-call list**.

## Support matrix

| Key | Name | Tier | Agent folder | CLI required | Official source |
|-----|------|------|--------------|--------------|-----------------|
| `codex` | Codex CLI | Tier 1 | `.codex/` | yes | https://github.com/openai/codex |
| `qodercli` | Qoder CLI | Tier 1 | `.qoder/` | yes | https://qoder.com/zh/cli |
| `deepseek-harness` | DeepSeek Harness | Tier 2 | `.dsh/` | no | https://www.deepseek.com/en/harness/ |
| `hermes` | Hermes Agent | Tier 2 | `.hermes/` | yes | https://hermes-agent.nousresearch.com/docs |
| `qoder` | Qoder Desktop | Tier 2 | `.qoder/` | no | https://qoder.com/zh/qoder |
| `qoder-ide` | Qoder IDE | Tier 2 | `.qoder/` | no | https://qoder.com/zh/ide |

- **Tier 1** — common CLI-form AI tools; first-class targets validated by the
  contract/integration test suite.
- **Tier 2** — non-CLI-form tools (IDE-based / desktop / platform agents);
  supported targets with a narrower validation surface.

### Qoder family differences (shared surfaces and per-product differences)

All three Qoder keys share the project folder `.qoder/`. Each claim below carries the
official source and capture date `2026-12-24`, or is marked **Assumption**.

| Dimension | `qoder` — Qoder Desktop | `qodercli` — Qoder CLI | `qoder-ide` — Qoder IDE |
|---|---|---|---|
| Product form | Standalone desktop agent workbench (official page, verified 2026-12-24) | Terminal-native command-line agent (official page, verified 2026-12-24) | AI-native IDE (official page, verified 2026-12-24); VS Code secondary-development lineage comes from the user commission — **Assumption** |
| Official entry / install | https://qoder.com/zh/qoder (verified 2026-12-24) | https://qoder.com/zh/cli (verified 2026-12-24) | https://qoder.com/zh/ide (verified 2026-12-24) |
| requires_cli / CLI check | False; no CLI check (desktop app) | True; binary probe `qodercli`; failure exits 1 with install URL and `--ignore-agent-tools` hint (docs examples use `qoder` as command name — **Assumption**/dated naming record) | False; no CLI check (IDE) |
| Tier | Tier 2 | Tier 1 | Tier 2 |
| Project directory | `.qoder/` | `.qoder/` | `.qoder/` |
| Command surface | `.qoder/commands` shared, `.md` with `description` frontmatter (docs.qoder.com/qoder/commands, verified 2026-12-24) | Same `.qoder/commands` shared set; `description` required (docs.qoder.com/cli/commands, verified 2026-12-24) | Same `.qoder/commands` shared set (docs.qoder.com/user-guide/commands, verified 2026-12-24) |
| Instructions / rules | No project-level instructions-file convention found — **Assumption**, no mapping invented | `AGENTS.md` root + `.qoder/rules/**/*.md` additive + `AGENTS.local.md` private; `.qoder/project_rules.md` is not a CLI source (docs.qoder.com/cli/memory, verified 2026-12-24) | `.qoder/rules/**/*.md` + `AGENTS.md` compatibility (rules win on conflict) (docs.qoder.com/user-guide/rules, verified 2026-12-24) |
| Agent definition surface | Managed in-app under Settings > Agent; no project-level agent-file convention (docs.qoder.com/qoder/custom-agents, verified 2026-12-24) — annotated | Project-level `.qoder/agents/*.md`, frontmatter `name` defines the name (docs.qoder.com/cli/subagent, verified 2026-12-24) | Shared `.qoder/agents` directory; documented fields name/description/model/tools/skills (docs.qoder.com/extensions/subagent, verified 2026-12-24) |
| Shared agent render | Not rendered (`render-agents --ai qoder` rejected) | `render-agents --ai qodercli` writes `.qoder/agents/{slug}.agent.md` common fields only | `render-agents --ai qoder-ide` writes the same shared `.qoder/agents` file byte-identically |
| skills surface | `.qoder/skills` shared link — **Assumption** (treated as part of the shared `.qoder/` folder) | `.qoder/skills` (docs.qoder.com, verified 2026-12-24) | `.qoder/skills` (docs.qoder.com, verified 2026-12-24) |
| History and memory | Stored separately from Qoder IDE; supports importing data (docs.qoder.com/qoder/overview, verified 2026-12-24) | CLI session/history rules per official docs (verified 2026-12-24) | IDE memory/rules are independent; history/memory stored separately from Desktop (verified 2026-12-24) |
| Legacy key semantics | New `qoder` meaning from 2026-12-24 (Desktop) | Former `qoder` CLI meaning migrated to `qodercli` | New key |

**Migration (2026-12-24)**: `qoder` now selects Qoder Desktop; the former CLI
semantics moved to `qodercli`, and the IDE is `qoder-ide`. Old `--ai qoder`
(CLI semantics) migrates to `--ai qodercli`; old `render-agents --ai qoder`
migrates to `--ai qodercli` or `--ai qoder-ide`. There is no implicit alias, and
existing `.qoder/` workspace content remains valid and is not treated as legacy.

### DeepSeek Harness sources and assumptions

DeepSeek Harness is in public preview; every fact below carries its official source
URL and capture date `2026-12-24`, or is an **Assumption**.

| Topic | Verified fact (official source) | Assumption / conservative handling |
|---|---|---|
| Product and license | DeepSeek Harness (key `deepseek-harness`), open source under MIT, public preview (https://www.deepseek.com/en/harness/, verified 2026-12-24) | Preview behaviour may evolve; no stability promise |
| Installation | Desktop downloads (macOS Apple silicon, Windows 64-bit) or `npx @deepseek-ai/dsh web` with Node.js (official product page, verified 2026-12-24) | `requires_cli: False`; `npx` is optional; no other channels treated as official |
| Config home | `DSH_HOME` or `~/.dsh` with `settings.yaml` (official config catalog, verified 2026-12-24) | No project-level config file invented |
| Skill surface | Project `<projectRoot>/.dsh/skills` (rank 100, ahead of `.agents/skills`); directory bundle `<name>/SKILL.md` or flat `<name>.md`; kebab-case names; `user-invocable` support (official subsystems/skills, verified 2026-12-24) | Spec Kit delivers commands as `.dsh/skills/speckit-<stem>/SKILL.md` user-invocable bundles; no `.dsh/commands` |
| Command surface | Human slash commands are a plugin registry (`dsh-commands`); no project-level command-file directory or `$ARGUMENTS` substitution documented (official subsystems/commands, verified 2026-12-24) | `$ARGUMENTS` literal preserved; `arg_format` is `None`; runtime substitution is not documented |
| Instruction files | `dsh-agent-instructions` discovers AGENTS.md-style instruction files (official config catalog/workspace, verified 2026-12-24) | Exact default candidate list is an **Assumption**; `_INSTRUCTIONS_FILE_MAP` maps `AGENTS.md` |
| Agent definitions / ignore | No project-level agent-definition or ignore-file convention found (official subsystem pages, verified 2026-12-24) | Annotated (no render, silent skip); no `.dshignore` |

Future official DeepSeek Harness changes are captured in a new dated external-facts record (the Q-03 trigger) rather than rewriting this record.

### Agent surface notes (Qoder)

For the Qoder CLI and Qoder IDE (`qodercli`, `qoder-ide`), agent definitions render into the project-level `.qoder/agents/` directory as real files (concept: `shared/definitions/agent-definitions.md` → Host Registration Surface). That directory is **shared between Qoder CLI and Qoder IDE**, so one render reaches both (verified 2026-10-08 against https://docs.qoder.com/extensions/subagent and https://docs.qoder.com/cli/subagent; re-verified 2026-12-24); the user-level `~/.qoder/agents/` also exists but belongs to the user and is never touched by the framework; and a filename does not define the agent name — the frontmatter `name` field does. Shared rendering emits only the common fields `name`, `description`, `model`, `tools`, and `skills` (frontmatter), so `maxTurns` and `color` are omitted and reported as unmapped intents. Update the surface after authoring/refining agent definitions with `specify render-agents --ai qodercli` or `specify render-agents --ai qoder-ide`. Qoder Desktop (`qoder`) is annotated: its agents live in the in-app Settings > Agent surface.

Only these officially supported agents may be added (Constitution Principle V);
config parsing rejects unknown providers.

## Per-tool references

- [Codex CLI](./codex-cli.md)
- [Qoder CLI](./qoder-cli.md)
- [DeepSeek Harness](./deepseek-harness.md)
- [Hermes Agent](./hermes-agent.md)
- [Qoder Desktop](./qoder.md)
- [Qoder IDE](./qoder-ide.md)

## Selecting an agent

Pass the key via `--ai` at init time:

```bash
specify init <PROJECT_NAME> --ai <codex|qodercli|deepseek-harness|hermes|qoder|qoder-ide>
```

Each agent receives its own native command surface (e.g. `.codex/commands`,
`.qoder/commands`, `.hermes/commands`, and DeepSeek Harness bundles under
`.dsh/skills/speckit-<stem>/SKILL.md`), rendered from the single set of
templates in `templates/commands/*.md`.
