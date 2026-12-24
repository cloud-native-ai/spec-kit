# /speckit.instructions

**Readers**: developers and agents invoking `/speckit.instructions` — 生成或更新项目指令文件与各工具兼容符号链接；以及核对命令行为的贡献者。
**Reading scenario**: 当需要了解 `/speckit.instructions` 的用途（生成或更新项目指令文件与各工具兼容符号链接）、语法、执行流程、产物与退出行为时。

Generate or update project instructions and compatibility symlinks, ensuring a consistent AI context across all supported tools.

**接口面向 (Facing)**: `external`（human-facing）— 投影自源模板 `templates/commands/instructions.md` 的 `classification` 标记。

## When to Use

- **Immediately after `specify init` — a required second step, not an optional follow-up.** `specify init` distributes resources (`.specify/templates/`, `.specify/scripts/`, `.specify/shared/`, `.specify/session/`, `.specify/knowledge/`) but never writes `.specify/instructions.md` and never creates any agent symlink; until this command runs, no agent has an instruction file to read. It renders `.specify/instructions.md` from the template and creates every supported instruction alias — `AGENTS.md`, `QODER.md`, `HERMES.md`, `.qoder/project_rules.md`, and `.qoder/rules/instructions.md`
- After template, documentation, or configuration updates to refresh AI context
- When compatibility symlinks need to be recreated
- To sync project-wide AI instructions across the six officially supported agents (`codex`, `qodercli`, `deepseek-harness`, `hermes`, `qoder`, `qoder-ide`)

## Syntax

```text
/speckit.instructions [instruction scope or audience]
```

`[instruction scope or audience]` is optional:
- Empty: comprehensive creation/update of the full instructions file
- With content: update only the requested sections, keeping unrelated sections untouched

## Execution Flow

1. **Setup** — Runs `generate-instructions.sh` to ensure the basic directory structure and template `.specify/instructions.md` exist. Creates a timestamped backup (`.specify/instructions.md-<DATE>`), auto-fuses the old `## Project Overview`, and creates symlinks for supported AI tools.

2. **Preserve & decompose existing instructions** (only if instructions already existed):
   - Reads the pre-run backup snapshot (never a file the run already overwrote)
   - Semantically splits it into topic blocks (governance rules, conventions, registries, tribal knowledge, etc.) written to temp files under `.specify/.tmp/instructions-preserve/`
   - Classifies each block by provenance (`auto-generated` / `user-authored` / `mixed`) so hand-authored knowledge is flagged must-keep

3. **Analyze project context**:
   - Reads `README.md` for project purpose and features
   - Inspects configuration files (`pyproject.toml`, `package.json`, etc.) for tech stack
   - Checks `.specify/constitution.md` for mandated project rules
   - Checks `.specify/features.md` for feature status
   - Only considers `.specify/` at the project root (ignores subdirectory instances)

4. **Update instructions content**:
   - Fills placeholders with concrete details from analysis
   - Updates Documentation Map with correct file references
   - Preserves user-authored content; supersedes machine-maintained legacy sections (registry tables are replaced by the `## Skills & Tools` pointer; an inline `## Git Workflow` block's branch roles migrate to `.specify/workflow/git.md` before removal)
   - Incorporates user input for targeted sections

5. **Reintegrate preserved blocks** (only if step 2 ran):
   - Merges each temp block back into the freshly generated file, reconciling matching sections and re-appending dropped ones
   - Keeps `user-authored` content on conflict, verifies full coverage, then cleans up the temp directory (backup is retained)

6. **Validation** — Ensures well-formatted Markdown that clearly describes the project to a fresh AI instance and that no `user-authored` content was lost.

7. **Report** — Outputs the instructions file path, summarizes preserved/reconciled blocks, and confirms symlink status for all supported AI tools.

## Update Strategy

| Mode | Behavior |
|------|----------|
| Full update (no arguments) | Auto-updates Documentation Map, Tech Stack, Key Directories, Build/Test commands. Preserves custom notes; legacy registry/Git Workflow sections are superseded, not preserved. |
| Partial update (with arguments) | Modifies only requested sections, leaves everything else untouched. |

## Symlink Model

The canonical file is `.specify/instructions.md`. Compatibility files are symlinks:

| Symlink | Target Tool |
|---------|-------------|
| `AGENTS.md` | `codex`, `qodercli`, `qoder-ide`, `deepseek-harness` (AGENTS-style instruction entry) |
| `QODER.md` | Qoder family shared alias (Qoder Desktop / Qoder CLI / Qoder IDE) |
| `HERMES.md` | Hermes Agent |
| `.qoder/project_rules.md` | Qoder IDE old-format alias (shared Qoder alias) |
| `.qoder/rules/instructions.md` | Qoder IDE rule directory (also read by Qoder CLI additively) |

The supported skills directory aliases (`.codex/skills`, `.hermes/skills`, `.qoder/skills`) are created by the CLI (`copy_local_templates`), not by this command.

## Output Artifacts

| Artifact | Location |
|----------|----------|
| Instructions file | `.specify/instructions.md` |
| Compatibility symlinks | `AGENTS.md`, `QODER.md`, `HERMES.md`, `.qoder/project_rules.md`, `.qoder/rules/instructions.md` |
| Skills discovery doc | `.specify/skills.md` (created if absent) |
| Tools discovery doc | `.specify/tools.md` (created if absent) |

## Error Handling

- **Critical (stops)**: Cannot write instructions file, required metadata unreadable, permission denied
- **Warning (continues)**: Setup script non-zero but prerequisites exist, empty tool/skill docs, symlinks already valid

## Prerequisites

- Run when you need to (re)generate project-wide AI instructions or compatibility symlinks

## Next Steps

- Run [`/speckit.skills`](skills.md) to populate the Tools and Skills sections based on the project scan
