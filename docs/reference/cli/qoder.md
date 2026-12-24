# Qoder Desktop

**Readers**: developers using Qoder Desktop (key `qoder`) with Spec Kit and checking how it differs from Qoder CLI and Qoder IDE.
**Reading scenario**: when checking the Desktop key mapping, shared `.qoder/` surfaces or the 2026-12-24 key migration.

- **Agent key**: `qoder` (Qoder Desktop; before the 2026-12-24 rebalance this key meant the CLI)
- **Name**: Qoder Desktop
- **Tier**: 2
- **Agent folder**: `.qoder/` (shared with Qoder CLI and Qoder IDE)
- **CLI required**: no (`requires_cli: False`)
- **Official product page**: https://qoder.com/zh/qoder — verified 2026-12-24
- **Captured**: 2026-12-24

> **Link + summary page.** This is an original summary written for this project; no Qoder documentation text is reproduced here. Every product fact carries its official source URL and `verified 2026-12-24`, or is marked **Assumption**.

## What it is (verified 2026-12-24)

Qoder Desktop is Qoder's standalone desktop agent workbench (https://qoder.com/zh/qoder, verified 2026-12-24). It is an independent desktop product that originated from Quest mode in Qoder IDE and coexists with the IDE; conversation history and memory are stored separately, with data import supported from Qoder IDE and other sources (https://docs.qoder.com/qoder/overview, verified 2026-12-24). The product page describes an agent harness with bot/discussion/project/extension surfaces and remote/mobile/desktop access.

## Spec Kit integration (key `qoder`)

| Surface | Mapping | Evidence boundary |
|---|---|---|
| Commands | Shared `.qoder/commands/*.md` with `description` frontmatter | Qoder Desktop documents project commands under `.qoder/commands` (https://docs.qoder.com/qoder/commands, verified 2026-12-24); one generated set serves all three Qoder keys |
| Instructions / rules | None mapped | No project-level instructions-file convention found — **Assumption**; Spec Kit does not invent one |
| Ignore file | None | No documented convention |
| Agent definitions | Annotated (no render) | Agents are managed in-app under Settings > Agent (https://docs.qoder.com/qoder/custom-agents, verified 2026-12-24); no project-level agent-file convention documented — `render-agents --ai qoder` is rejected as annotated non-render |
| Skills | `.qoder/skills` shared link | Treated as shared `.qoder/` surface — **Assumption** |
| CLI check | Skipped | Desktop application; `requires_cli: False` |
| History / memory | Separate from Qoder IDE | Official overview states both products coexist with separate history/memory storage (https://docs.qoder.com/qoder/overview, verified 2026-12-24) |

## Key migration (2026-12-24)

`qoder` now selects **Qoder Desktop**; the former CLI semantics moved to `qodercli`,
and the IDE is `qoder-ide`. Old `--ai qoder` (CLI semantics) migrates to `--ai qodercli`;
old `render-agents --ai qoder` migrates to `--ai qodercli` or `--ai qoder-ide`. There
is no implicit alias. Because the three products share `.qoder/`, existing `.qoder/`
workspace content remains valid and is not treated as legacy.

## Sources and review record

- Official product page: https://qoder.com/zh/qoder — accessed 2026-12-24
- Official overview: https://docs.qoder.com/qoder/overview — accessed 2026-12-24
- Official commands: https://docs.qoder.com/qoder/commands — accessed 2026-12-24
- Official custom agents: https://docs.qoder.com/qoder/custom-agents — accessed 2026-12-24
- Comparison siblings: [Qoder CLI](./qoder-cli.md), [Qoder IDE](./qoder-ide.md)
