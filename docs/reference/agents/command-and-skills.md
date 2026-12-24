# Command & Skills

**Readers**: developers and agents needing the operational surface of the single-agent framework.
**Reading scenario**: when you need how `/speckit.agents` routes intent and how the authoring skills are wired.

This document describes the **operational surface** of the Agent framework: the single-agent
`/speckit.agents` command, how it recognizes intent and routes to skills, the single-agent
authoring/refinement skills, and the temporary/persistent agent lifecycle. Multi-agent teams
are owned by a separate command (`/speckit.team`) and the team skills (`create-team`,
`improve-team`). For the underlying concept model see [design.md](./design.md).

## The single-agent entry point: `/speckit.agents`

`/speckit.agents` is the **only** single-agent command. It creates, refines, or **runs** one agent;
team operations (organize / run several agents) are directed to `/speckit.team`. Its contract:

- It **recognizes intent**, then **routes to the owning skill**.
- It **delegates** — it never renders templates inline.
- Persistent agents are always written to the canonical layered stores `.specify/agents/templates/<name>.agent.md` / `.specify/agents/instances/<name>.agent.md`;
  tool-specific directories are symlinks and are **never** written to directly.

> Source: `templates/commands/agents.md` (installed as the `/speckit.agents` command).

### Intent → capability routing

The recognized-intent → capability → skill routing table is owned by [`/speckit.agents`](../commands/agents.md#intent-routing); this page does not copy it.

**Routing flow:**

1. **Recognize intent** from `$ARGUMENTS` and conversation/repo context — is this a
   single-agent *run*, single-agent *authoring* (create/refine), or a *team* request?
2. **Run** → hand the request to `run-agent`, which resolves the definition, presents the
   agent and the role relation, dispatches one independent execution and relays the return.
3. **Authoring** → check whether `.specify/agents/{templates,instances}/<name>.agent.md` exists: absent →
   `create-agent`; present → `improve-agent`. Build the `AgentAuthoringRequest`, handle
   backup/preservation, write to the target layer's store under `.specify/agents/`, verify per-file symlinks.
4. **Team request** → do **not** handle it here; direct the user to `/speckit.team` and stop.
5. **Ambiguous / unsupported** → do **not** guess silently. Report the recognized single-agent
   capabilities (create / refine / run) and request the missing intent (FR-019).

### Team topologies (owned by `/speckit.team`)

Organizing and running multiple agents (parallel / serial / iteration / continuous) is owned by
the team domain — the `create-team` skill via `/speckit.team`. Operational detail lives in
[`docs/reference/teams/orchestration.md`](../teams/orchestration.md) (and
[`continuous-operations.md`](../teams/continuous-operations.md) for the long-lived form).

## The single-agent skills

`/speckit.agents` owns no logic of its own beyond routing; the work is done by three skills.

### `create-agent` — authoring engine

The single authoring engine. Given a `kind`, it produces the corresponding artifact from
templates under `skills/internal/create-agent/templates/`:

| `kind` | Produces | Key source templates |
|--------|----------|----------------------|
| `role` | One role-based agent (six mandatory sections) | `agent-capacity-*-template.md` |
| `supervisor` | A role agent that runs its own EEI loop | role template + `agent-supervision-delegation.md` (inlined) |
| `custom` | A single narrow, general-purpose custom `.agent.md` (not project-bound) | free-form per intent |
| `project-custom` | A project-bound custom agent (marks its project + carries a scope guard) | `agent-project-custom-template.md` |

Key rules:
- **Supervision is active by default** (`supervisor: true`); the delegation snippet is
  **composed at generation time**, never copied into role templates — edit it only in
  `agent-supervision-delegation.md` (single source of truth).
- It targets an explicit **layer**: template (`.specify/agents/templates/`, `skills/internal/create-agent/templates/`), instance (`.specify/agents/instances/`), or execution (`.specify/agents/execution/{configs,scripts}/`).
- It accepts an `AgentAuthoringRequest` (`kind`, `role_slug`, `task`, `scoring_dimensions[]`,
  `threshold`, `max_iterations`, environment/workspace paths, `project_context`) and returns
  an `AuthoringResult` (`artifact_paths`, `kind`, `status`).

### `improve-agent` — refinement engine

Improves **any existing agent artifact** from real-usage evidence (user feedback, failure
cases, behavioral drift). It first classifies the target, then routes:

| Target kind | Match | Route |
|-------------|-------|-------|
| role | `agent-capacity-*-template.md` | six-section root-cause workflow |
| supervision snippet | `agent-supervision-delegation.md` | steps 3–5; **warns** the edit affects every supervisor |
| custom | `.specify/agents/instances/*.agent.md` | six-section workflow against the generated file |

Changes must be **evidence-based** and **minimal**, preserving established structure. To adjust
a multi-agent **team** (stages, orchestration, thresholds), use `improve-team` via `/speckit.team`.

### `run-agent` — dispatch engine

Turns an existing definition into a live, independent execution: it **resolves** the
definition across the layers (instance wins on collision), **presents** the agent, the role
relation (this session is the edge's superagent/root) and the effective execution config,
**dispatches** one independent Agent Execution (native / virtual / external per
`shared/definitions/subagent-definitions.md`), collects the **external** artifact triplet and
quantification record, and **reports** a return that satisfies the five-element uplink. The
output contract, the seven-field downlink, the child-label convention and the no-argument
listing behaviour are owned by `skills/internal/run-agent/SKILL.md` and referenced here by
pointer — this page does not restate its rules.

> **Team orchestration**: organizing and running multiple agents is owned by the team domain —
> the `create-team` skill via `/speckit.team`. It selects a pattern (parallel / serial /
> iteration / continuous) via a decision tree and enforces territory validation, DAG (no-cycle)
> validation, per-step handoff verification, a mandatory max-iteration cap, file-path-only
> handoff, context isolation, and — for `continuous` — maturity gating, a budget/circuit-breaker,
> and an independent verifier. See [`docs/reference/teams/orchestration.md`](../teams/orchestration.md) and
> [`continuous-operations.md`](../teams/continuous-operations.md) for full protocols.

## Agent lifecycle: temporary vs persistent

Every agent `create-agent` can produce has one of two lifecycles; choose it before generating files.

| Lifecycle | Where it lives | When to use | Tool config |
|-----------|----------------|-------------|-------------|
| **temporary** | Context-only — never written to disk | A worker/stage agent spawned for a single Loop or orchestration run; discarded when the run ends | None; exists only in the orchestrator's context (FR-011) |
| **persistent** | `.specify/agents/templates/<slug>.agent.md` or `.specify/agents/instances/<slug>.agent.md` (canonical layered stores) | A reusable role or supervisor kept across sessions | Rendered into render-mode tool agent dirs on init (`qodercli`/`qoder-ide` → shared `.qoder/agents/`); annotated tools carry no project agent surface |

**Persistent generation rules:**
- Write to the layer's store (`templates/` or `instances/`) — single source of truth per layer.
- On initialization the CLI renders each `*.agent.md` under `.specify/agents/{templates,instances}/`
  into each render-mode tool's agent dir as **real files** (instance wins on filename collision) — e.g. `.qoder/agents/<slug>.agent.md`, shared by `qodercli` and `qoder-ide`; annotated-mode tools (`codex`, `hermes`, `qoder`, `deepseek-harness`) carry no project-level agent surface. Never write tool-specific copies of framework agents.
- Agents are discovered by globbing `.specify/agents/{templates,instances}/*.agent.md` (frontmatter `name`/`description`); there is no separate registry file.

## Tool integration & provider whitelist

- **Approved providers**: the six officially supported keys — `codex`, `qodercli`, `deepseek-harness`, `hermes`, `qoder`, `qoder-ide` (canonical list: `AGENT_CONFIG`) — anything
  else is rejected at validation time.
- Each skill runs an **Agent-Specific Configuration** step: it identifies the executing agent
  from detection signals, optionally loads a `references/<agent-slug>-guide.md`, and captures
  execution feedback to `.specify/feedback/` when a genuine agent-specific obstacle
  occurs.
- **Frontmatter baseline** for generated agents:

  ```yaml
  ---
  name: "<required: unique identifier>"
  description: "<required: trigger words + when to use>"
  tools: [Read, Grep, Glob]
  model: auto
  maxTurns: 12
  ---
  ```

  Supported fields: `name` (required), `description` (required), `tools`, `disallowedTools`,
  `model` (`auto`/`lite`/`efficient`/`performance`/`ultimate`), `maxTurns`, `timeoutMins`, `skills`,
  `mcpServers`, `permissionMode`, `background`, `isolation`, `color`, plus the framework fields
  `user-invocable`, `disable-model-invocation`, `supervisor`, `capacity-scope`. Validation rejects
  invalid YAML, unsupported providers, and unresolved contradictions.

## Skill Enablement convention

Because framework skills and agent definitions install together, every installed skill is
invocable by every agent. The seven built-in role agents make this explicit and consistent so
they prefer a purpose-built framework skill over improvising the same operation. Each role agent
(and its `agent-capacity-*-template.md` generator) declares two things:

1. **`skills:` frontmatter** — a YAML list of the canonical slugs of the installed skills
   relevant to that role (e.g. `skills: [draw-diagram, memory-recall, memory-record, coaching-skills]`).
   Slugs MUST resolve to an installed `.specify/skills/<slug>/SKILL.md`. Meta/framework-authoring skills (`create-agent`, `improve-agent`,
   `create-skills`, `improve-skills`, `create-team`, `improve-team`) are **non-declarable** and never appear
   in a role agent's list.
2. **A `## Skill Enablement` body section** — the shared preference protocol (single source of
   truth at `skills/internal/create-agent/templates/agent-skill-enablement.md`, composed rather than
   reworded per agent) plus a `| Skill | When to use |` table whose skill set equals the
   `skills:` list. The protocol directs the agent to prefer an applicable skill, choose the most
   role-specific one when several apply, and degrade gracefully to direct execution (surfacing
   the failure) when no skill applies or a skill is unavailable.

The contract test `tests/contract/test_agent_skill_enablement.py` enforces this convention
(≥1 declared skill per agent, all references installed, no non-declarable slugs, section present,
and template parity).

## Handoffs

Once an agent is created or updated, refresh discovery metadata via `/speckit.instructions`.
Optionally run `/speckit.skills` first if an agent depends on a new skill, or `/speckit.tools`
for tool records.

## Traceability

Normative source: the command template `templates/commands/agents.md` (installed as
`/speckit.agents`) and the skill contracts `skills/internal/create-agent/SKILL.md` and
`skills/internal/improve-agent/SKILL.md`. For team operations see the team skills
`skills/internal/create-team/SKILL.md` and `skills/internal/improve-team/SKILL.md`.
