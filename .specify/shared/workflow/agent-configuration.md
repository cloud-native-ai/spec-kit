# Agent-Specific Configuration

This document provides agent detection and per-agent operational guidance for commands that need agent-aware behavior. The official support set, tiers, folders and CLI requirements are owned by `AGENT_CONFIG` in `src/specify_cli/__init__.py`; per-tool references live in `docs/reference/cli/`.

## Step 1: Identify Executing Agent

Before executing workflows that require agent-specific file operations, identify which AI agent is running:

| Agent (key) | Detection Signals |
|-------------|-------------------|
| **Codex CLI** (`codex`) | `.codex/` directory exists; session runs in the OpenAI Codex CLI / IDE / Web agent |
| **Qoder CLI** (`qodercli`) | `.qoder/` directory exists; `AGENTS.md` instructions loaded; terminal-native CLI session |
| **DeepSeek Harness** (`deepseek-harness`) | `.dsh/` directory exists; session runs in the DeepSeek Harness desktop app or Web UI |
| **Hermes Agent** (`hermes`) | `.hermes/` directory exists; `HERMES.md` instructions loaded |
| **Qoder Desktop** (`qoder`) | `.qoder/` directory exists (shared with Qoder CLI and Qoder IDE); desktop app session |
| **Qoder IDE** (`qoder-ide`) | `.qoder/` directory exists (shared with Qoder CLI and Qoder Desktop); IDE session with `.qoder/rules/**/*.md` and `AGENTS.md` compatibility |

`.qoder/` alone does not distinguish the three Qoder family products — use host context (CLI terminal vs IDE vs desktop app) and do not guess. If you cannot identify your agent, skip agent-specific guidance and proceed with the standard workflow.

## Step 2: Per-Agent File Operation Guidance

All supported agents share the same project layout: canonical instructions in `.specify/instructions.md` (aliases per `.specify/shared/workflow/symlink-model.md`), commands in the per-key command directory, and rendered agents (where supported) in `.qoder/agents/`. Guidance below covers only tool-specific operating notes.

### Codex CLI (`codex`)

- **Instructions**: root `AGENTS.md`; commands in `.codex/commands/`; `.codexignore` is the codex ignore file.
- **File creation**: prefer targeted edits to full-file rewrites; check script exit codes explicitly.
- **Agents**: annotated — definitions are not rendered into a project-level agent directory.

### Qoder CLI (`qodercli`)

- **Instructions / rules**: root `AGENTS.md` plus `.qoder/rules/**/*.md` (additive; no documented override priority); `AGENTS.local.md` is project-local private; `.qoder/project_rules.md` is not read by the CLI.
- **Commands**: shared `.qoder/commands/` (with `description` frontmatter).
- **Render verification**: `ls -la .qoder/agents/` (real files, no symlinks); refresh with `specify render-agents --ai qodercli`. The `.qoder/agents/` directory is shared with Qoder IDE, so one render serves both.
- **CLI check**: `requires_cli: True` probes the `qodercli` binary; missing it exits 1 with the install URL and `--ignore-agent-tools` hint.

### DeepSeek Harness (`deepseek-harness`)

- **Instructions**: `AGENTS.md`-style instruction files (`_INSTRUCTIONS_FILE_MAP["deepseek-harness"] = "AGENTS.md"`); exact default candidate names are an Assumption (see `docs/reference/cli/deepseek-harness.md`).
- **Commands**: `.dsh/skills/speckit-<stem>/SKILL.md` user-invocable bundles; no `.dsh/commands`, no `.dshignore`, no `.dsh/skills` symlink.
- **Agents**: annotated (no project-level agent-file convention documented). `requires_cli: False` — no CLI check.

### Hermes Agent (`hermes`)

- **Instructions**: root `HERMES.md`; commands in `.hermes/commands/`; skills link `.hermes/skills`.
- **Agents**: annotated — no project-level agent render target.
- **CLI check**: `requires_cli: True` probes `hermes`.

### Qoder Desktop (`qoder`)

- **Surfaces**: shares `.qoder/commands/` and `.qoder/skills` with Qoder CLI and Qoder IDE; usage of `.qoder/commands` is documented by Qoder (`docs/reference/cli/qoder.md`).
- **Instructions / rules**: no project-level instructions-file convention found — Assumption; do not invent one.
- **Agents**: annotated — agents are managed in the in-app Settings > Agent surface; `render-agents --ai qoder` is rejected.
- **CLI check**: skipped (`requires_cli: False`).

### Qoder IDE (`qoder-ide`)

- **Instructions / rules**: `.qoder/rules/**/*.md` plus `AGENTS.md` compatibility (rules win on conflict); `.qoder/project_rules.md` is the old IDE format alias.
- **Commands**: shared `.qoder/commands/`.
- **Render verification**: `specify render-agents --ai qoder-ide` writes the same shared `.qoder/agents/{slug}.agent.md` as `qodercli` (byte-identical); real files only.
- **CLI check**: skipped (`requires_cli: False`).

## Step 3: Capture Execution Feedback

If you encounter an agent-specific obstacle during execution, generate a feedback document at:

```
.specify/feedback/<command>-<agent-slug>-<YYYY-MM-DDTHH-MM-SS>.md
```

Structure:

```markdown
# Agent Execution Feedback

**Source**: <command-name>
**Agent**: <agent-slug>
**Timestamp**: <ISO-8601>
**Outcome**: <success-with-workaround | partial-failure | full-failure>

## Obstacle
[Description of the agent-specific issue encountered]

## Workaround Applied
[What was done to work around the issue, if anything]

## Suggested Improvement
[Specific change to the command template that would prevent this issue]
```

Only generate feedback when a genuine agent-specific obstacle was encountered.
