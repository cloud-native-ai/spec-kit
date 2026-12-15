# Quickstart: Validate Claude Code Support

## Prerequisites

- Work from the repository root.
- Implementation tasks for Feature 021 have been completed.
- To validate the normal tool-check path, Claude Code is available in the local environment.
- To validate the failure path, run in an environment where the Claude Code command is not available.

## Scenario 1: New project initialization with Claude Code

1. Initialize a new project with Claude Code selected.
2. Inspect the generated project for Claude Code compatibility assets:
   - Claude Code custom command directory
   - Claude Code guidance or compatibility file
   - `.claudeignore`
   - `.specify/` workflow assets
3. Confirm standard Spec Kit workflow commands are discoverable from the Claude Code command surface.

**Expected Result**:

- The project is initialized successfully.
- Claude Code-specific assets are present.
- Required `.specify/` workflow files remain available to Claude Code.
- Command coverage matches the canonical `templates/commands/*.md` inventory or documents explicit exclusions.

## Scenario 2: Existing workspace refresh

1. Start with a Spec Kit workspace that already contains another assistant integration such as Copilot, Qwen Code, opencode, or Qoder.
2. Add or refresh Claude Code support.
3. Compare assistant-specific directories before and after refresh.

**Expected Result**:

- Claude Code assets are created or updated.
- Existing assistant integrations remain intact.
- Canonical instruction links still point to `.specify/instructions.md` where appropriate.

## Scenario 3: Customized Claude Code files

1. Create a workspace with existing Claude Code files containing user-authored content.
2. Refresh Claude Code support.
3. Inspect changed files and refresh messages.

**Expected Result**:

- User custom content is preserved when safe.
- Any conflict is reported clearly.
- No customized file is silently overwritten.

## Scenario 4: Missing Claude Code validation

1. Ensure the Claude Code command is not available in the environment.
2. Attempt initialization with Claude Code selected and without the ignore flag.

**Expected Result**:

- Setup reports that Claude Code could not be validated.
- The message includes install/setup guidance.
- The message explains how to continue with the tool check intentionally skipped.

## Scenario 5: Skip validation intentionally

1. Run initialization with Claude Code selected and tool validation skipped.
2. Inspect generated assets.

**Expected Result**:

- Setup proceeds without local Claude Code validation.
- Generated assets are identical in required structure to the normal path.
- The user receives clear guidance that local Claude Code availability was not verified.

## Scenario 6: `.claudeignore` safety audit

1. Inspect `.claudeignore` generated in a Claude Code-ready project.
2. Confirm it excludes local environment, dependency, cache, build, temporary, and secret-like content.
3. Confirm it does not exclude required `.specify/` workflow artifacts or Claude Code command assets.

**Expected Result**:

- Privacy-sensitive and high-noise paths are excluded.
- Requirements, plan, tasks, instructions, and generated command assets remain accessible for the workflow.

## Scenario 7: Support-surface and release audit

1. Audit supported assistant references across governance, README, docs, CLI help, templates, generated assets, and release/package resources.
2. Compare each surface to the assistant support matrix.

**Expected Result**:

- Claude Code appears consistently wherever supported assistants are listed.
- No support surface contradicts another surface.
- Governance includes Claude Code as an officially approved assistant before release readiness is claimed.

## Scenario 8: Command coverage audit

1. Count canonical command templates under `templates/commands/`.
2. Generate Claude Code command assets.
3. Compare generated command names against canonical template names.

**Expected Result**:

- 100% of standard Spec Kit workflow commands are generated for Claude Code or have documented exclusions.
- Generated command descriptions preserve canonical workflow intent.

## Validation Notes (2026-12-15)

Executed end-to-end by evidence-completion batch `w3-fu-006-009` against HEAD `2d94516e1`; raw capture in `test-evidence/2026-12-15-qa-validation.txt`.

- **Scenario 1: PASS with note** — timed walkthrough 4 s (< 180 s): `specify init --ai claude` (claude CLI 2.1.160 on PATH) + documented required instructions refresh step produced 33 `.claude/commands/speckit.*.md`, 20 `.claude/agents`, `.claudeignore`, `.claude/skills -> ../.specify/skills`, `.specify/instructions.md`, `CLAUDE.md -> .specify/instructions.md`, `.claude/project_rules.md -> ../.specify/instructions.md`. `specify init` alone does not write `.specify/instructions.md` / `CLAUDE.md` — current documented Phase 1 requires the instructions refresh step (`docs/tutorials/quickstart.md:278`).
- **Scenario 2: PASS** — Copilot workspace with custom `.github/prompts/speckit.plan.prompt.md`; adding Claude left `.github` file list and custom content unchanged; Claude assets created (33 commands, `.claudeignore`, skills symlink).
- **Scenario 3: PARTIAL / expectation NOT MET** — extra user-authored files (`.claude/agents/my-custom.md`, `.claude/commands/speckit.custom.md`, `.claude/settings.json`) preserved; but customized generated `.claude/commands/speckit.requirements.md` and `.claudeignore` overwritten by init refresh, and regular-file `CLAUDE.md` / `.claude/project_rules.md` silently replaced by symlinks on instruction refresh; no per-file conflict report (only the generic non-empty-directory warning / anchor-skip lines). FR-006 gap recorded in `verification.md` § Residual (R1).
- **Scenario 4: PASS** — PATH without claude: exit 1, `'claude' not found - Claude Code is required for this project type.`, install URL `https://www.anthropic.com/claude-code`, `--ignore-agent-tools` tip.
- **Scenario 5: PARTIAL** — exit 0 with structurally identical assets; but output contains no explicit guidance that local Claude Code availability was not verified (expected bullet 3 unmet; FR-009 residual R2).
- **Scenario 6: PASS** — `.claudeignore` excludes dependencies/build/cache/temp/env/secrets/VCS noise, keeps `.specify/instructions.md`, `.specify/specs/`, `.claude/commands/` visible; generated file equals `templates/claudeignore-template`.
- **Scenario 7: PASS** — current canonical surfaces consistently name Claude Code (`AGENT_CONFIG` name/folder/install_url match README, installation, supported-agent-tools); governance/instructions list Claude Code; zero contradictory claims found; wheel audit includes claudeignore template and Claude metadata.
- **Scenario 8: PASS** — canonical command templates 33 / generated Claude commands 33, missing=[] extra=[], body signatures preserved, `$ARGUMENTS` kept, no unreplaced placeholders.
