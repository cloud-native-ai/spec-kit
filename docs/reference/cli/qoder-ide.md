# Qoder IDE

**Readers**: developers using Qoder IDE (key `qoder-ide`) with Spec Kit and checking how it differs from Qoder CLI and Qoder Desktop.
**Reading scenario**: when checking the IDE key mapping, shared `.qoder/agents` rendering or the rules/commands documentation links.

- **Agent key**: `qoder-ide`
- **Name**: Qoder IDE
- **Tier**: 2
- **Agent folder**: `.qoder/` (shared with Qoder CLI and Qoder Desktop)
- **CLI required**: no (`requires_cli: False`)
- **Official product page**: https://qoder.com/zh/ide — verified 2026-12-24
- **Captured**: 2026-12-24

> **Link + summary page.** This is an original summary written for this project; no Qoder documentation text is reproduced here. Every product fact carries its official source URL and `verified 2026-12-24`, or is marked **Assumption**.

## What it is (verified 2026-12-24)

Qoder IDE is Qoder's AI-native IDE for real software development (https://qoder.com/zh/ide, verified 2026-12-24). The official page lists macOS 12+, Windows 10+ and Linux x64/ARM64 support, a built-in coding agent, browser agent, Expert/Agentic Chat/NEXT modes, and Rules/Commands/MCP extensions plus memory. The user commission describes it as based on a secondary development of VS Code; the fetched official pages only confirm the AI-native IDE form, so the VS Code lineage is recorded as an **Assumption**.

## Spec Kit integration (key `qoder-ide`)

| Surface | Mapping | Evidence boundary |
|---|---|---|
| Commands | Shared `.qoder/commands/*.md` with `description` frontmatter | IDE docs describe project commands under `.qoder/commands` with description/body form (https://docs.qoder.com/user-guide/commands, verified 2026-12-24); one generated set serves all three Qoder keys |
| Instructions / rules | `AGENTS.md` compatibility + `.qoder/rules/**/*.md` (rules win on conflict) | Official IDE rules docs (https://docs.qoder.com/user-guide/rules, verified 2026-12-24); `.qoder/project_rules.md` is the old IDE format |
| Ignore file | None | No documented convention |
| Agent definitions | Render into shared `.qoder/agents/{slug}.agent.md` | IDE docs list project `.qoder/agents/<agentName>.md` with name/description/model/tools/skills (https://docs.qoder.com/extensions/subagent, verified 2026-12-24); `render-agents --ai qoder-ide` writes the same common fields as `qodercli`, byte-identically |
| Skills | `.qoder/skills` | Official docs (verified 2026-12-24) |
| CLI check | Skipped | IDE application; `requires_cli: False` |
| History / memory | Independent rules/memory; stored separately from Qoder Desktop | Official overview (https://docs.qoder.com/qoder/overview, verified 2026-12-24) |
| VS Code lineage | — | **Assumption** from the user commission; not stated on the fetched official pages |

## Key migration (2026-12-24)

`qoder` now selects **Qoder Desktop**, `qodercli` is **Qoder CLI**, and `qoder-ide` is
**Qoder IDE**. Old `render-agents --ai qoder` migrates to `--ai qodercli` or
`--ai qoder-ide`; old `--ai qoder` (CLI semantics) migrates to `--ai qodercli`. There
is no implicit alias. Existing `.qoder/` workspace content remains valid and is not
treated as legacy.

## Sources and review record

- Official product page: https://qoder.com/zh/ide — accessed 2026-12-24
- Official rules: https://docs.qoder.com/user-guide/rules — accessed 2026-12-24
- Official commands: https://docs.qoder.com/user-guide/commands — accessed 2026-12-24
- Official subagent docs: https://docs.qoder.com/extensions/subagent — accessed 2026-12-24
- Official overview: https://docs.qoder.com/qoder/overview — accessed 2026-12-24
- Comparison siblings: [Qoder CLI](./qoder-cli.md), [Qoder Desktop](./qoder.md)
