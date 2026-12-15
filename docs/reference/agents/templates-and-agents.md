# Templates & Persisted Agents

**Readers**: developers inspecting templates and the persisted agent layers.
**Reading scenario**: when you need the template catalog, persisted-agent stores and dispatch records.

This document is the reference for the framework's **artifacts**: the canonical template
catalog that `create-agent`/`improve-agent` operate on, the persisted agents under
`.specify/agents/`, the registry, and the directory/render model that makes agents
available to every supported tool. For the concept model see [design.md](./design.md); for
the command/skill surface see [command-and-skills.md](./command-and-skills.md).

## The three agent directories (Worker/Meta division)

The three directories that hold `*.agent.md` files are divided along the Worker/Meta type
line (Feature 044):

| Directory | Category | Content | Placeholders | Directly runnable | Producer → Consumer |
|-----------|----------|---------|--------------|-------------------|---------------------|
| `agents/` | **Meta Agent preset set** | framework-maintenance agents operating on the framework's skills, agents, and structure | none | yes | framework maintainers → init render pipeline → tool agent dirs |
| `skills/internal/create-agent/templates/` | **Worker capability templates** | problem-domain agents along the capability dimension | `{{…}}` whitelist | no (instantiate first) | `create-agent` → team building / single-agent authoring |
| `skills/internal/create-team/templates/agents/` | **Worker responsibility templates** | problem-domain agents along the team-responsibility dimension (stage seats, orchestration contracts) | `{{…}}` whitelist | no | `create-team` → team building |

**Team pickup rule**: when composing a Team, Meta Agents are picked from `agents/`;
Worker Agents are instantiated from the capability/responsibility templates.

**Qualified terminology** (glossary-anchored): say "Meta Agent preset set", "Worker
capability template", "Worker responsibility template" — never a bare "templates", which
is ambiguous across the three locations.

**Adjudications of known asymmetries** (FR-025):
- `capacity-scope` (single-agent templates) vs `role-scope` (team supervisor template):
  **intentional** — capability scope names the capability slug a single agent fills;
  role scope names the team seat (team-supervisor) as such.
- Stage templates (executor/evaluator/optimizer) carry no runtime parameters:
  **intentional** — responsibility seats receive parameters from the team orchestration
  that fills them.

## Canonical template catalog

Agent templates are split by domain. This document covers the **single-agent** families, which
live at **`skills/internal/create-agent/templates/`** (installed mirror:
`.specify/skills/internal/create-agent/templates/`). The **multi-agent** templates — the Team Supervisor,
the three EEI stages, the parallel/serial/triad orchestration templates, and the workflow schema —
live at **`skills/internal/create-team/templates/agents/`** and are catalogued in the team docs
([`docs/reference/teams/orchestration.md`](../teams/orchestration.md); the shared term authority is
[`conceptual-model.md`](../../../skills/internal/create-team/references/conceptual-model.md)).

### Capacity templates (`agent-capacity-*`)

The seven Worker roles. Each Worker role template carries `supervisor: true` and
`capacity-scope: <slug>` in frontmatter.

| Template | Role | Type |
|----------|------|------|
| `agent-capacity-requirements-analyst-template.md` | Requirements Analyst | Worker |
| `agent-capacity-ux-analyst-template.md` | UX Analyst | Worker |
| `agent-capacity-system-designer-template.md` | System Designer | Worker |
| `agent-capacity-module-designer-template.md` | Module Designer | Worker |
| `agent-capacity-test-engineer-template.md` | Test Engineer | Worker |
| `agent-capacity-qa-engineer-template.md` | QA Engineer | Worker |
| `agent-capacity-knowledge-manager-template.md` | Knowledge Manager | Worker |

> The eighth role, **Team Supervisor** (the single Meta role, Meta at all stages), is a
> multi-agent template: `agent-team-supervisor-template.md` lives in
> `skills/internal/create-team/templates/agents/`. See [`docs/reference/teams/`](../teams/overview.md).

> Every role template enforces **six mandatory sections** (Identity & Responsibilities,
> Project Context, Workflow, Upstream, Downstream, Output Format), uses only approved
> `{{PLACEHOLDER}}` variables, and declares its capability surface in the neutral
> `capability-tools:` / `skills:` frontmatter keys.

### Project-custom & shared single-agent assets

| Template | Purpose |
|----------|---------|
| `agent-project-custom-template.md` | A project-bound custom agent (marks its project + carries a scope guard) |
| `agent-supervision-delegation.md` | **Single-source** supervision snippet, inlined into every generated supervisor at generation time — edit only here |
| `agent-skill-enablement.md` | **Single-source** Skill Enablement protocol, composed into each role agent's `## Skill Enablement` section |

### Multi-agent templates (owned by the team domain)

The Stage templates (`agent-stage-{executor,evaluator,optimizer}`), the orchestration templates
(`agent-{parallel,serial,triad}-orchestration-template.md`), the Team Supervisor template, and the
`agent-workflow-schema.md` JSON schema backing serial orchestration are all
**multi-agent** artifacts under `skills/internal/create-team/templates/agents/`. They are documented in
[`docs/reference/teams/orchestration.md`](../teams/orchestration.md), not here.

## Persisted agents (`.specify/agents/`)

Persistent agents are stored as `<slug>.agent.md` in the layered stores `.specify/agents/templates/` (Meta Agent presets, installed by `specify init`) and `.specify/agents/instances/` (project-authored Instances) — the **single source
of truth**. The Meta Agent preset set ships active:

| Name | File | Status |
|------|------|--------|
| Structure Adjuster | `structure-adjuster.agent.md` | Active |
| Skill Verifier | `skill-verifier.agent.md` | Active |

The seven former preset role agents (Requirements Analyst, UX Analyst, System Designer,
Module Designer, Test Engineer, QA Engineer, Knowledge Manager) are Worker agents by the
operating-object criterion; they were relocated to `skills/internal/create-agent/templates/`
(`agent-capacity-<slug>-template.md`) and are distributed via instantiation, no longer as
presets (Feature 044).

The Team Supervisor (Meta role) is authored on demand from its team-domain template rather
than shipping as a preset row in the registry.

### Anatomy of a persisted role agent

Each generated role agent (example: `requirements-analyst.agent.md`) contains:

- **Frontmatter (neutral metadata)**: `name`, `description`, `user-invocable`,
  `disable-model-invocation`, `model-tier` (default `auto`), `capability-tools`, `skills`,
  `run-turn-budget`, `display-color`, plus the framework assembly keys `supervisor` and
  `capacity-scope: <slug>` (`role-scope` / `project` in the team-supervisor and
  project-custom variants). The vocabulary is tool-agnostic by contract; per-tool field
  names are produced only at render time by the tool metadata mapping in `specify_cli`.
- **Role / Stage / Type** section — states the role's Type and its per-stage Type
  (`executor` Worker · `evaluator` Meta · `optimizer` Meta), and its place in the Team/Loop.
- The **six mandatory sections** (Identity, Project Context, Workflow, Upstream, Downstream,
  Output Format).
- **Supervision & EEI Delegation** section — composed from the single-source snippet; declares
  the role-scoped EEI triad, role-default scoring dimensions and weights, and delegation rules.

## Discovery & the role workflow chain

There is **no separate registry file**. Agents are discovered by globbing
`.specify/agents/{templates,instances}/*.agent.md` and reading each file's frontmatter `name`/`description`.
The seven preset roles form this workflow chain:

```
Requirements Analyst → System Designer → Module Designer → Test Engineer → QA Engineer
                                  ↑      ↑                                  ↑                     ↓
                     UX Analyst ──┘      └── (interaction contracts)        └── feedback loop ────┘
                                                                                                   ↓
                                                                         Knowledge Manager (all roles)
```

UX Analyst is a cross-cutting design-phase Worker covering **all** user surfaces (front-end/GUI, CLI, commands, skills); it feeds UX specifications and interaction contracts to the System Designer and Module Designer.

Refresh discovery metadata afterwards by running `/speckit.instructions`.

## Per-tool rendering (no tool is the format baseline)

No supported AI agent CLI is treated as the metadata format baseline. The neutral metadata
is translated at `specify init --ai <tool>` time through a single mapping (target
directory, file naming, per-field translation, provenance) maintained in `specify_cli`.
Fields with no counterpart on the target tool are skipped and reported, never emitted in a
foreign dialect. To override a tool's built-in agent (where the tool supports it), create a
file in that tool's agent directory whose frontmatter `name` exactly matches the built-in's
name, per the tool's own priority mechanism.

## Directory & render model

`.specify/agents/` is the **only** place agents are authored (presets under `templates/`,
Instances under `instances/`; taxonomy: `shared/definitions/agent-definitions.md`). At
`specify init --ai <tool>` the neutral metadata of every definition is **rendered into the
target tool's own agent format** and written as **real files** into that tool's agent
directory (instance wins on filename collision). The per-file symlink model is retired.
Never write framework agents into the tool directories directly — rendered outputs are
derived artifacts and are rebuilt from the neutral source.

```
.specify/agents/                 ← canonical source of truth (author here)
   ├── templates/                ← Meta Agent presets (shipped; self-contained `.agent.md` files)
   │     ├── structure-adjuster.agent.md
   │     └── skill-verifier.agent.md
   ├── instances/                ← Agent Instances (project-authored)
   ├── execution/                ← dispatch configs/ + scripts/ (tracked), logs/ (gitignored)
   ├── .render-manifest.json     ← render manifest (drift detection + stale prune)
   └── .backups/<tool>/          ← hand-edited outputs backed up before overwrite

.qoder/agents/    (real dir)  ── <slug>.agent.md  (Qoder format, rendered)
.claude/agents/   (real dir)  ── <slug>.md        (Claude format, rendered)
.github/agents/   (real dir)  ── <slug>.agent.md  (Copilot format, rendered)
.opencode/agents/ (real dir)  ── <slug>.md        (opencode format; filename = agent name)
```

The CLI renders on initialization, replacing any legacy per-file/whole-directory symlinks
(and any legacy flat `.specify/agents/*.agent.md` layout) with rendered real files.
Hand-modified outputs are backed up under `.backups/<tool>/` before being refreshed, and
outputs whose neutral source was deleted are pruned. Because each tool `agents/` is a real
directory, a tool can add its own agent files beside the rendered ones; such user assets
are never overwritten. Agent definitions are **self-contained** — there is no shared-assets
directory under the agent stores; the former `AGENTS.md`/`MEMORY.md`/`SOUL.md`/`USER.md`
shared files have been removed (agent runtime context is per chat-session, so they served
no purpose).

## Execution configuration & per-dispatch quantification

- **Three layers**, in precedence order: `.specify/agents/execution/configs/_defaults.yaml`
  (seeded once by `specify init`; content owner `templates/execution-config-defaults.yaml`),
  `configs/<slug>.yaml`, and inline dispatch parameters.
- **Schema authority**: `skills/internal/create-agent/references/execution-config.md`. The
  runtime resolver is `scripts/python/execution-config.py`; CLI capability values are owned
  only by its `CAPABILITY_MATRIX` and are never copied into this document.
- Each successful resolve writes a config snapshot under
  `.specify/agents/execution/logs/config-snapshots/`. After an **external** dispatch,
  `scripts/python/exec-quant.py --action collect-dispatch` records one `agent:<slug>` row
  per dispatch label, including the 11-field config group and the quantification method
  (`requested` vs `resolved`).

## Traceability

Normative source: the template catalog under `skills/internal/create-agent/templates/` and
`skills/internal/create-team/templates/agents/`, and the persisted agents under `.specify/agents/`.
The template guards `tests/contract/test_role_templates.py` (role template structure) and
`tests/contract/test_agent_skill_enablement.py` (skill enablement) keep templates and persisted agents conforming.
