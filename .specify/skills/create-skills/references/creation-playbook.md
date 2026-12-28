# Creation playbook — conversation to Skill, and the completion report

The conversational procedure around the workflow skeleton: distilling from a
conversation, converging with the user, and what the completion report carries.

## Case B — distill from the current conversation (no user input)

The user provided no input (empty arguments). Distill a reusable Skill from the current
conversation history:

1. **Prefer an execution-notes doc over raw transcript**: if the workflow ran in a prior (possibly compacted) session, first look for a dated notes doc (e.g. `${SKILL_WORKDIR}/docs/notes/`) capturing the key commands and outcomes, and distill from it — mining a raw or compacted transcript is slow and lossy. When no such note exists, advise the user (in the wrap-up report) to record key commands into a dated notes doc *during* future executions so later distillation has a reliable source.
2. **Review the conversation history**: Identify recurring task patterns, explicit user intent (e.g., "save as a skill", "solidify this workflow"), multi-step operations with reuse value, and domain-specific decision logic.
3. **Distill a reusable workflow**: Extract the core task objective, key execution steps, trigger conditions/keywords, and required tools/scripts/resources.
4. **Generate Skill metadata**: Produce a concise English `name` (e.g., `data-validation`, `api-testing`) and a `description` with capability summary plus trigger keywords.
5. **Minimal clarification**: If critical information cannot be determined, ask **only one question at a time**. Prioritize: target output, scope (project vs personal), checklist vs multi-step workflow.

## Incremental clarification (Step 4)

Ask **only one question per round**, waiting for user response. Prioritize:
- Target output: What should the Skill produce?
- Applicable scenarios: Under what trigger conditions?
- Resource needs: Scripts, references, templates, or toolchain?

Iterate until:
1. Frontmatter is complete (`name`, `description`)
2. Body has clear executable steps
3. Resource directories are ready as needed
4. All resource links use relative paths

## Completion report content (Step 8)

Summarize:
- Detected runtime mode (Spec Kit project vs standalone) and which Spec-Kit-specific steps were skipped
- Skill capabilities and directory structure
- `SKILL.md` path and `skill_id`
- The skill level decision (project-level by default; global-level only by explicit promotion)
- The statefulness decision (stateless, or stateful with the declared state kinds) per `.specify/shared/definitions/stateful-skill-definitions.md`
- Example prompts
- Which built-in agents the Skill was propagated to (or "none" if no role match)
- Suggested next-step customizations (e.g., add references, scripts, or personalized trigger keywords)