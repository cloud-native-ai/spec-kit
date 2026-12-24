# Qoder CLI

**Readers**: developers using Qoder CLI (`qodercli` agent key, `.qoder/commands`, shared `.qoder/agents`) and its memory-source documentation.
**Reading scenario**: when checking Qoder CLI command generation, key migration, memory sources or the docs.qoder.com links.

- **Agent key:** `qodercli` (named `qoder` before the 2026-12-24 rebalance — see "Key migration")
- **Tier:** 1
- **Agent folder:** `.qoder/` (commands in `.qoder/commands`, `.md` files; shared with Qoder Desktop and Qoder IDE)
- **CLI binary probe:** `qodercli` (official docs examples use `qoder` as the command name — dated naming difference recorded as Assumption; the probe stays `qodercli`)
- **Official product page:** https://qoder.com/zh/cli — verified 2026-12-24
- **Official docs:** https://docs.qoder.com/en/cli/quick-start
- **Memory sources:** https://docs.qoder.com/cli/memory
- **Captured:** 2026-12-24 (dated CLI observations below: 2026-10-18; memory sources captured 2026-08-05)

> **Link + summary page.** The product overview below is an original summary
> written for this project; no Qoder documentation text is reproduced here.
> Install routes, sign-in options and settings drift — read the official sources
> above before acting on a detail. The dated sections below are this project's own
> verified records, not vendor documentation.

> **Qoder family key migration (2026-12-24).** `qoder` = **Qoder Desktop**,
> `qodercli` = **Qoder CLI**, `qoder-ide` = **Qoder IDE**. Old `--ai qoder`
> (CLI semantics) migrates to `--ai qodercli`; old `render-agents --ai qoder`
> migrates to `--ai qodercli` or `--ai qoder-ide`. There is no implicit
> `qoder`→CLI alias. Existing `.qoder/` workspace content remains valid and is
> not treated as legacy.

## What it is (summary, verified 2026-12-24)

Qoder CLI is Qoder's terminal-native agentic coding tool (https://qoder.com/zh/cli,
verified 2026-12-24). The official product page lists macOS/Linux installation via
`curl -fsSL https://qoder.com/install | bash`, Windows PowerShell/CMD installers,
SDK packages (`@qoder-ai/qoder-agent-sdk` for TypeScript and `qoder-agent-sdk` for
Python) and ACP/CI/CD usage. It shares the `.qoder/` project folder with Qoder
Desktop and Qoder IDE.

## Qoder family differences (captured 2026-12-24)

| Dimension | `qoder` — Qoder Desktop | `qodercli` — Qoder CLI | `qoder-ide` — Qoder IDE |
|---|---|---|---|
| Product form | Standalone desktop agent workbench (product page, verified 2026-12-24) | Terminal-native command-line agent (product page, verified 2026-12-24) | AI-native IDE (product page, verified 2026-12-24); VS Code lineage is an Assumption from the user commission |
| Official entry | https://qoder.com/zh/qoder | https://qoder.com/zh/cli | https://qoder.com/zh/ide |
| requires_cli | False | True (binary probe `qodercli`) | False |
| Tier | Tier 2 | Tier 1 | Tier 2 |
| Project folder | `.qoder/` | `.qoder/` | `.qoder/` |
| Commands | `.qoder/commands` shared | `.qoder/commands` shared | `.qoder/commands` shared |
| Instructions / rules | No project-level convention found (Assumption) | `AGENTS.md` + `.qoder/rules/**/*.md` additive + `AGENTS.local.md`; `.qoder/project_rules.md` is not a CLI source | `.qoder/rules/**/*.md` + `AGENTS.md` compatibility (rules win on conflict) |
| Agent surface | In-app Settings > Agent (annotated) | `.qoder/agents/*.md` (render common fields) | Same shared `.qoder/agents` (render common fields) |
| skills | `.qoder/skills` shared link (Assumption) | `.qoder/skills` | `.qoder/skills` |
| History / memory | Separate from Qoder IDE; supports data import (https://docs.qoder.com/qoder/overview, verified 2026-12-24) | Official CLI docs (verified 2026-12-24) | Independent rules/memory; separate from Desktop history/memory |

Official sources: https://qoder.com/zh/qoder, https://qoder.com/zh/cli,
https://qoder.com/zh/ide, https://docs.qoder.com/cli/subagent,
https://docs.qoder.com/cli/commands, https://docs.qoder.com/extensions/subagent,
https://docs.qoder.com/user-guide/commands, https://docs.qoder.com/user-guide/rules,
https://docs.qoder.com/qoder/overview, https://docs.qoder.com/qoder/commands,
https://docs.qoder.com/qoder/custom-agents (all accessed 2026-12-24).

## Project rules & memory sources (CLI)

Per the CLI memory docs (docs.qoder.com/cli/memory), `qodercli` loads project-level rules from:

| File | Scope |
|------|-------|
| `~/.qoder/AGENTS.md` | User level |
| `<project>/AGENTS.md` | Project level (searched upward from the working directory to the directory containing `.git`) |
| `<project>/AGENTS.local.md` | Project-local, private |
| `<project>/.qoder/rules/**/*.md` | Rule files; frontmatter controls triggering (`alwaysApply`, glob, …) |

- When `AGENTS.md` and `.qoder/rules/` coexist, **both are injected** (additive context). The CLI docs define **no override priority** between them; the "rules win on conflict" statement exists only in the **IDE** docs.
- **`.qoder/project_rules.md` is not a CLI source.** It is the Qoder IDE's old format and does not appear in the CLI docs — there is no CLI-side priority relationship between it and `AGENTS.md`, because the CLI simply never reads it.

## Verified dispatch flags & settings (dated record, 2026-10-18)

Observed on `qodercli 1.1.73` (macOS arm64). This is a **dated record, not a runtime
guarantee**; the runtime owner for per-CLI capabilities is `CAPABILITY_MATRIX` in
`scripts/python/execution-config.py`.

- `qodercli --help` lists `-m, --model <model>`, `--reasoning-effort <level>`, and
  `--context-window <size>` — the three flags a resolved external dispatch may pass.
- The host settings file `~/.qoder/settings.json` carries the current model selection
  (`model.name`), the per-model context window
  (`model.preferences[<name>].contextWindow`), and the per-model reasoning effort
  (`model.preferences[<name>].reasoning.effort`, when set).
- Per-dispatch configuration resolution is owned by `scripts/python/execution-config.py`;
  the resolved configuration is recorded per dispatch by
  `scripts/python/exec-quant.py --action collect-dispatch`.

## Spec Kit integration

Spec Kit renders `/speckit.*` commands into the shared `.qoder/commands/*.md` set (one
generated set serves `qoder`, `qodercli` and `qoder-ide`; each copy carries a
`description` frontmatter). The canonical instructions file `.specify/instructions.md`
is surfaced to the **CLI** via the root `AGENTS.md` symlink. Two more symlinks point at
the same canonical file for **Qoder IDE** compatibility: `.qoder/project_rules.md` (old
format, never read by the CLI) and `.qoder/rules/instructions.md` (rule-directory
format, also loaded by the CLI additively). Because every alias resolves to
`.specify/instructions.md`, no content divergence or conflict is possible in a Spec Kit
project.

Agent definitions render into the shared `.qoder/agents/{slug}.agent.md` target via
`specify render-agents --ai qodercli` or `--ai qoder-ide`, byte-identically for both
keys, emitting only the fields documented for both CLI and IDE (`name`, `description`,
`model`, `tools`, `skills`). CLI-only `maxTurns` and `color` are not written and are
reported as unmapped intents. `render-agents --ai qoder` is rejected because `qoder`
now selects Qoder Desktop (annotated).
