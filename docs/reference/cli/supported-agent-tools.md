# Supported Agent Tools

**Readers**: developers picking a supported AI coding assistant or comparing tier assignments before running `specify init`.
**Reading scenario**: when you need the roster of supported agent tools and the pointer to each per-tool CLI reference page.

Spec Kit's `specify` CLI can bootstrap its `/speckit.*` command surface into a
number of AI coding agents. The authoritative list lives in `AGENT_CONFIG` and
`_ASSISTANT_TIERS` in [src/specify_cli/__init__.py](../../../src/specify_cli/__init__.py).

This directory collects a concise reference for each officially supported agent.
Every per-tool page is an **original summary plus links** to the tool's official
documentation (source URLs noted at the top of each file); no vendor documentation
text is reproduced. Sources were last reviewed on 2026-07-11 — always confirm
against the upstream source for the latest details.

> **Terminology**: "tools" in this document means **AI agent CLIs** (Claude Code,
> Codex CLI, …). It does *not* mean the **Tool definition records** owned by
> `/speckit.tools` — those are pre-verified capability records under
> `.specify/tools/`, defined in
> [tool-definitions.md](../../../shared/definitions/tool-definitions.md). A third
> sense, an agent's `tools:` frontmatter key, is its **tool-call list**.

## Support matrix

| Key | Name | Tier | Agent folder | CLI required | Official source |
|-----|------|------|--------------|--------------|-----------------|
| `claude`   | Claude Code    | Tier 1 | `.claude/`   | yes | https://docs.claude.com/en/docs/claude-code |
| `codex`    | Codex CLI      | Tier 1 | `.codex/`    | yes | https://github.com/openai/codex |
| `qoder`    | Qoder CLI      | Tier 1 | `.qoder/`    | yes | https://docs.qoder.com/en/cli |
| `opencode` | opencode       | Tier 1 | `.opencode/` | yes | https://opencode.ai/docs |
| `hermes`   | Hermes Agent   | Tier 2 | `.hermes/`   | yes | https://hermes-agent.nousresearch.com/docs |
| `copilot`  | GitHub Copilot | Tier 2 | `.github/`   | no (IDE-based) | https://docs.github.com/en/copilot |

- **Tier 1** — common CLI-form AI tools; first-class targets validated by the
  contract/integration test suite.
- **Tier 2** — non-CLI-form tools (IDE-based / platform agents); supported
  targets with a narrower validation surface.

### Agent surface notes (Qoder)

For Qoder, agent definitions render into the project-level `.qoder/agents/` directory as real files (concept: `shared/definitions/agent-definitions.md` → Host Registration Surface). That directory is **shared between Qoder CLI and Qoder IDE**, so one render reaches both (verified 2026-10-08 against https://docs.qoder.com/extensions/subagent and https://docs.qoder.com/cli/subagent); the user-level `~/.qoder/agents/` also exists but belongs to the user and is never touched by the framework; and a filename does not define the agent name — the frontmatter `name` field does. Update the surface after authoring/refining agent definitions with `specify render-agents --ai qoder`.

Only these officially supported agents may be added (Constitution Principle V);
config parsing rejects unknown providers.

## Per-tool references

- [Claude Code](./claude-code.md)
- [Codex CLI](./codex-cli.md)
- [Qoder CLI](./qoder-cli.md)
- [opencode](./opencode.md)
- [Hermes Agent](./hermes-agent.md)
- [GitHub Copilot](./github-copilot.md)

## Selecting an agent

Pass the key via `--ai` at init time:

```bash
python -m specify_cli init <PROJECT_NAME> --ai <claude|codex|qoder|opencode|hermes|copilot>
```

Each agent receives its own native command directory (e.g. `.claude/commands`,
`.github/prompts`, `.qoder/commands`) and file format, rendered from the single
set of templates in `templates/commands/*.md`.
