# /speckit.tools

**Readers**: developers and agents invoking `/speckit.tools` — 工具记录操作统一入口：定义、修改、查看或调用 Tool；以及核对命令行为的贡献者。
**Reading scenario**: 当需要了解 `/speckit.tools` 的用途（工具记录操作统一入口：定义、修改、查看或调用 Tool）、语法、执行流程、产物与退出行为时。

Define, modify, view, or invoke reusable **Tools** — pre-verified capability records with explicit behavioral rules.

**接口面向 (Facing)**: `external`（human-facing）— 投影自源模板 `templates/commands/tools.md` 的 `classification` 标记。

## What a Tool Is

A **Tool** is a named, pre-verified, reusable definition of one concrete capability, persisted at `.specify/tools/<name>.md`, that an agent invokes *instead of* working out how to perform that action on the fly. It is an **abstraction layer between an agent's intent and the environment's reality**.

It exists to remove two failure modes of the unmediated default:

- **Environment variance** — the same logical capability is not the same command everywhere: the binary may be named differently, be a different version, need different flags per version, or differ by CPU architecture or OS. An agent reasoning from training knowledge picks one plausible invocation and gets it wrong on the machine actually present. A record pins what is **verified here** and states the known variance explicitly.
- **Throwaway generated scripts** — for anything non-trivial an LLM otherwise writes ad-hoc script code in the moment, varying in quality and correctness and differing **between runs**, so behavior is not reproducible. A record replaces per-run improvisation with something verified once and reused thereafter.

What that buys: **stability** (same behavior across runs, sessions, and agents), **efficiency** (no re-deriving or re-validating the invocation, so less inference overhead), and **authority** (a record's behavioral rules override the agent's built-in training knowledge).

Hence the operating rule — **reuse before generating**: before writing script code for a complex or repeatable action, look for an existing Tool. See `.specify/shared/workflow/tool-reuse-gate.md` and Constitution Principle XII. The canonical concept definition is `.specify/shared/definitions/tool-definitions.md`.

> **Terminology**: unqualified "Tool" here means the record above. A supported coding agent (Claude Code, Codex CLI, …) is an **AI agent CLI**; the `tools:` frontmatter key on an agent is its **tool-call list**. Three different things.

## When to Use

- Before generating a script for a complex action — check whether a Tool already covers it
- To define a new tool record with behavioral rules that the AI agent must follow
- To capture environment variance (verified version, version-specific flags, platform, architecture, fallback)
- To modify or view an existing tool definition
- To invoke a defined tool with preview and confirmation
- To list all registered tools in the project

## Syntax

```text
/speckit.tools [argument]
```

| Input | Intent |
|-------|--------|
| Tool purpose or name | Define a new tool or view an existing one |
| `tool_id` | Resolve by ID |
| Verb phrase ("run...", "execute...") | Invoke a defined tool |
| No arguments | List all registered tools |

**Important**: Natural-language arguments describe the **tool capability to define**, not immediate execution. `/speckit.tools download DingTalk docs` means "create/locate a tool for downloading DingTalk docs", not "download now".

## Modes → Intent Routing

`/speckit.tools` is the **single entry point** for every tool operation. It recognizes intent and routes to the owning skill; it does not render templates inline.

| Mode | Recognized intent | Routes to |
|------|-------------------|-----------|
| **define** | "定义工具", "创建工具", "define/create/add/register a tool" | `create-tools` skill |
| **modify** | "修改工具", "优化工具", "modify/improve/fix a tool", "add alias", "verify tool" | `improve-tools` skill |
| **view** | "查看工具", "view/show a tool" | read-only display |
| **list** | "列出工具", "list tools" | read-only display |
| **invoke** | "调用工具", "执行工具", "invoke/run a tool" | invocation gate |

**Definition-first**: a record exists so its behavioral rules **override the agent's built-in training knowledge**. Mandatory fields therefore come from the user; discovery only bootstraps a `Draft` for the user to complete. A record auto-filled from model knowledge would defeat its own purpose.

Empty arguments list all records plus contextual suggestions; ambiguous intent reports the capability list rather than guessing.

## Tool Types

| Type | Scope | Example |
|------|-------|---------|
| `project-script` | Project-level | `scripts/bash/deploy.sh` |
| `system-binary` | System-level | `/usr/bin/jq`, `/usr/local/bin/docker` |
| `shell-function` | Shell-session-level | Functions from `${HOME}/.bashrc` |
| `webhook` | Network-level | `https://ci.example.com/api/trigger-build` |

## Environment Applicability

A record can state **where its invocation is verified to hold** and **how it differs elsewhere**. Every field is optional — omit what does not vary. An empty field means "no known variance", never "verified everywhere".

| Field | Purpose |
|-------|---------|
| Verified Version | The exact version the contract was verified against |
| Version Differences | Invocation/flag differences across versions |
| Platform | OS applicability and per-OS differences |
| Architecture | CPU-architecture applicability or differences |
| Fallback | What to use when the primary source is unavailable |
| Preflight Check | A cheap command proving the tool is usable |

**Verified, not assumed**: a record MUST NOT claim a version, platform, or architecture it was not verified on. When variance is known but one invocation cannot cover it, put the branch in the relevant field rather than silently pinning one form. Re-verify after a toolchain, OS, or machine change — `improve-tools` handles this as the *environment drift* improvement class.

## Execution Flow

### Define (create new tool)

1. **Collect mandatory fields** from the user:
   - **Tool Name**: Identifier for the tool
   - **Tool Type**: One of the four canonical types
   - **Source Identifier**: Script path, binary path, function name, or URL
   - **Description**: What this tool does in the project context

2. **Collect optional behavioral rules** — RFC 2119 format:
   - `MUST` — absolute requirement for every invocation
   - `MUST NOT` — absolute prohibition
   - `SHOULD` / `SHOULD NOT` — recommended/discouraged practices

3. **Persist record** at `.specify/tools/<tool-name>.md` with a deterministic `tool_id`.

4. **Report** — the record persisted in step 3 is the single source of truth; there is no registry (discovery explained in `.specify/tools.md`).

### Modify (update existing tool)

- Field-level updates only — unchanged fields are preserved
- Behavioral rules support add, remove, and replace operations
- Re-validates mandatory fields after modification

### View / List

- **Single tool**: Displays complete definition including behavioral rules
- **List mode**: Summary table of all registered tools

### Invoke (execute a defined tool)

1. **Preview** — Displays resolved command, parameters, and applicable behavioral rules
2. **Confirm** — Explicit `Proceed with execution? (yes/no)` prompt
3. **Execute** — Runs exactly as previewed (no parameter modifications)
4. **Record** — Logs the invocation session

## Behavioral Rules

Rules are **authoritative** — when a tool has a definition record, the AI agent uses the persisted behavioral rules instead of its training knowledge.

```markdown
- MUST redirect stderr to a log file when running in CI
- MUST NOT pass credentials via command-line arguments
- SHOULD use --dry-run flag for first invocation on production data
```

## Output Artifacts

| Artifact | Location |
|----------|----------|
| Tool definition | `.specify/tools/<tool-name>.md` |
| Discovery doc | `.specify/tools.md` (explanatory; created if absent by `/speckit.instructions`) |

## Tool Statuses

| Status | Meaning |
|--------|---------|
| Draft | Missing mandatory fields or parameters |
| Verified | All mandatory fields present, ready for invocation |

## Edge Cases

- **Name conflict**: Same tool name under different types requires user disambiguation
- **Non-existent source**: Warning issued but record created as `Draft`
- **Incomplete record invocation**: Blocked with guidance to complete the definition
- **Contradictory rules**: Persisted as-is with advisory note (user is authoritative)

## Companion Skills

| Skill | Owns | Canonical path |
|-------|------|----------------|
| `create-tools` | Authoring a new record: intake, template selection, validation, persistence | `.specify/skills/internal/create-tools/SKILL.md` |
| `improve-tools` | Field-level refinement of an existing record: source/contract correction, rule hardening, alias/rename, `Draft` → `Verified` promotion | `.specify/skills/internal/improve-tools/SKILL.md` |

The four type templates live inside the owning skill at `.specify/skills/internal/create-tools/templates/` (`tool-project-script-template.md`, `tool-system-binary-template.md`, `tool-shell-function-template.md`, `tool-webhook-template.md`). Shared type semantics, the rules format, and the invocation preview contract are defined once in `.specify/shared/definitions/tool-definitions.md`.

**Dogfooding**: Spec Kit manages its own core scripts through this command — see the records under `.specify/tools/` and the discovery notes in `.specify/tools.md`.

## Prerequisites

- (Optional) Repo available for project-script discovery

## Next Steps

- Depends on the tool defined — use it in subsequent workflow steps
