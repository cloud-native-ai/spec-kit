# Feature Detail: Agent Metadata Portability

**Feature ID**: 044  
**Name**: Agent Metadata Portability  
**Description**: Render neutral agent metadata into Qoder, Claude, Copilot, and opencode files, with Codex and Hermes annotations.
**Status**: Implemented  
**Created**: 2026-08-13  
**Last Updated**: 2026-11-22 (implemented via /speckit.implement — spec 054 `054-agent-registration-wiring`: all 31 tasks closed, zero deferred; SC-001..004 all pass (verification.md); deliverables = `specify render-agents --ai <tool>` narrow CLI subcommand delegating to the existing renderer + `team-scope` framework-only neutral key (seat provenance) + create-team seat-instantiation & render-trigger steps + improve-team modify-time opt-in backfill + three teaching surfaces re-teaching the real render model (F-A02 dead letter closed) + host-registration-surface concept in agent-definitions.md + Qoder IDE/CLI shared-path docs with provenance + 5 guard test files (35 tests) with source-side mutation drills; regression comm -13 empty at every phase boundary vs the 49-entry name-level baseline. Same day, planned via /speckit.plan — plan.md + data-model.md (4 entities: Seat Instance / Render Trigger Command / Host Registration Surface / Render Manifest) + 4 contracts (seat-instantiation / render-trigger-cli / modify-backfill / teaching-and-guards) + quickstart.md (3 scenarios) + feature-ref.md; Constitution v1.13.0 check 16/16 Pass via delegated fresh-context scoring (zero divergence); design = create-team seat instantiation through create-agent's AgentAuthoringRequest delegation + new narrow CLI subcommand `specify render-agents --ai <tool>` delegating to the existing renderer + improve-team modify-time opt-in backfill + three teaching-surface corrections (F-A02) + host-registration-surface concept owned in agent-definitions.md. Status stays Implemented. Earlier the same day: spec 054 bound via /speckit.clarify — the render chain's missing wiring: seat/capacity-class instantiation at team creation, render-trigger ownership in the create-team flow, retired-symlink-model teaching corrections, Qoder IDE agent-surface documentation. Status stays Implemented; 054 is a bound continuation spec, not a status regression. Earlier: 2026-08-13 (planned via /speckit.plan: plan.md + data-model.md + 4 contracts + quickstart.md + feature-ref.md; Constitution v1.9.1 check 12 Pass / 1 Partial (IX, justified). Earlier the same day: registered via /speckit.clarify; second clarify round revised scope to the directory-level Worker/Meta taxonomy — `agents/` becomes exclusively framework-maintenance Meta Agents, the 7 role definitions relocate to `skills/create-agent/templates/` as Worker capability templates)

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 044（Agent Metadata Portability）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 044（Agent Metadata Portability）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Today the 7 preset role agents (`agents/*.agent.md`) carry one flat frontmatter in which framework assembly keys, Qoder-specific runtime fields (`model`/`tools`/`maxTurns`/`color`, documented as "Qoder-compatible fields" in `docs/reference/agents/templates-and-agents.md`), and no separation from the body coexist. Distribution is a per-file relative symlink (`ensure_per_file_agent_links()` in `src/specify_cli/__init__.py`) that hands the same Qoder-flavored file to every tool — `.claude` is never created (claude maps to `.github`), and codex receives no agents at all.

This Feature turns that around in one move:

1. **Separate**: agent metadata becomes a programmatically delimited block, distinct from the body that describes who the agent is and how it works.
2. **Neutralize**: the metadata uses tool-agnostic vocabulary; the Qoder dialect (including the camelCase `maxTurns` key) leaves the canonical layer.
3. **Render at init**: `specify init <project> --ai <tool>` translates the neutral metadata into the target tool's real supported format and writes real files (no symlinks) into the tool's agent directory. Mapping rows are sourced from each tool's official docs, with unverified rows explicitly flagged until confirmed.
4. **Define the three directories**: `agents/` (concrete runnable presets → Agent Template layer), `skills/create-agent/templates/` (single-agent authoring scaffolds with placeholders), `skills/create-team/templates/agents/` (team-domain authoring + orchestration contracts) — with the "templates" triple-meaning resolved.

Externally verified format facts feeding the mapping (as of 2026-08-13): Qoder `.qoder/agents/*.md` (docs.qoder.com/cli/subagent), opencode `.opencode/agents/` plural with `description` required and filename-as-name (opencode.ai/docs/agents), Copilot `.github/agents/*.agent.md` with VS Code also reading `.claude/agents/` (code.visualstudio.com custom-agents), Codex agents exist but as TOML under `$CODEX_HOME/agents/` (openai/codex source), Claude Code `.claude/agents/` (canonical URL code.claude.com/docs/en/sub-agents; field list second-party only in this run), Hermes undocumented.

Relationship to Feature 033 (Agent Project Context Parameterization): complementary layers, both touching the init/refresh path — 033 parameterizes the body's `## Project Context` section; 044 owns the metadata layer and the per-tool render/distribution pipeline that 033's refresh would ride on.

## Latest Review

2026-11-22 implementation audit: neutral metadata validation, real-file rendering, manifests, manual-edit backups, and stale pruning are present. Qoder, Claude, Copilot, and opencode have project-level renderers; Codex and Hermes retain annotations rather than rendered agent files. `specify render-agents` exposes the narrow render trigger.

Historical review — registered as Draft from the clarify session of requirement 040 (2026-08-13): chosen over binding Feature 033 because the metadata/distribution pipeline is a host capability with its own consumers, consistent with the 037→041 and 039→043 new-Feature precedents.

## Key Changes (planned)

1. Restructure preset agent definitions so metadata and body are programmatically separable (carrier form is an open clarify question — FR-002).
2. Replace Qoder-flavored keys with a neutral vocabulary defined in a single source of truth (field semantics, value domain, defaults, absent-field behavior).
3. Introduce the tool-metadata mapping as single source of truth, covering all six supported tools with per-row provenance; render at init into real files, replacing `ensure_per_file_agent_links()` symlink semantics while preserving instance-beats-template, stale-prune, and user-override protection.
4. Migration path for existing projects: replace legacy per-file links with rendered files without losing user-authored or hand-modified content (FR-019…FR-022).
5. Canonical three-directory taxonomy doc + glossary anchoring (FR-023…FR-026).

## Implementation Notes

- The symlink removal is a breaking structural change: every behavior `ensure_per_file_agent_links()` carries (instance wins on name collision, real-file-as-override, stale-link pruning, legacy whole-dir migration) must be re-homed in the render path or explicitly retired.
- No per-tool agent format is documented inside this repo today; the mapping's provenance column is the enforcement mechanism (FR-010, SC-003).
- Codex output is TOML, not Markdown — the renderer is format-aware, not a Markdown-only writer.
- After rendering, "user override vs rendered output" can no longer be distinguished by file type; the override-detection mechanism is an open clarify question (FR-021).
- Rename/retire discipline from instructions applies: retiring the symlink model must register obsolete assets and update `tests/contract/test_agents_symlink.py` and friends.

## Future Evolution Suggestions

- Feature 033's Project Context parameterization becomes a render pass on top of this pipeline.
- Support user-level agent directories (`~/.qoder/agents/`, `~/.copilot/agents/`, `~/.config/opencode/agents/`) once project-level rendering stabilizes.
- Hermes agent output once the tool publishes a file-based convention.

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/044-agent-metadata-portability.md
- Bound requirement: .specify/specs/040-agent-metadata-portability/requirements.md
- Bound requirement (continuation): .specify/archive/specs/054-agent-registration-wiring/requirements.md
- Distribution code: src/specify_cli/__init__.py (`_AGENT_LINK_DIRS`, `ensure_per_file_agent_links()`, `ensure_agent_layer_dirs()`, `copy_local_templates()`)
- Format documentation to update: docs/reference/agents/templates-and-agents.md
- Complementary feature: `.specify/features/033-agent-project-context-parameterization.md` (Agent Project Context Parameterization)

## Status Tracking

- **Draft**: Feature row first added to `.specify/memory/features.md`.
- **Planned**: `plan.md` (and any design artifacts) exist for the bound spec; Constitution Check has no unjustified Fail rows.
- **Implemented**: `tasks.md` has zero `[ ]` rows AND `verification.md` records a pass/deferred status for every Success Criterion. *(current state)*
- **Ready for Review**: All deferred tasks resolved/waived and review evidence produced.
- **Completed**: Final acceptance / merged.

## Related Specifications/Requirements

- Requirement 040 `040-agent-metadata-portability` — `.specify/specs/040-agent-metadata-portability/requirements.md` (bound 2026-08-13 via /speckit.clarify).
- Requirement 054 `054-agent-registration-wiring` — `.specify/archive/specs/054-agent-registration-wiring/requirements.md` (bound 2026-10-08 via /speckit.clarify). Belongs to this Feature because the renderer and the three-directory taxonomy it fixes are 044's deliverables: spec 040 built the render mechanism but left its input surface unwired (nothing installs the capability classes / stage frames into the render input, no command triggers rendering outside the specify CLI), which spec 054 closes — design ruling (b): `create-team` instantiates the seats it uses via `create-agent` at team-creation time; plus retired-symlink-model teaching corrections and the Qoder IDE agent-surface documentation gap.
