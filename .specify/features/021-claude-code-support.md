# Feature Detail: Claude Code Support

**Feature ID**: 021  
**Name**: Claude Code Support  
**Description**: Add Claude Code as a first-class assistant with custom commands and Claude Code-specific configuration assets.  
**Status**: Blocked  
**Created**: 2026-05-14  
**Last Updated**: 2026-12-15

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 021（Claude Code Support）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 021（Claude Code Support）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Claude Code Support enables Spec Kit users to create or refresh workspaces that are ready for Claude Code. The feature aligns assistant selection, generated project guidance, custom workflow command discovery, ignore configuration, documentation, and validation so Claude Code users can follow the same spec-driven workflow without manual setup.

## Latest Review

Generated implementation plan `009-claude-code-support/plan.md` plus Phase 0/1 design artifacts (`research.md`, `data-model.md`, `contracts/claude-code-support.openapi.yaml`, `quickstart.md`, and `feature-ref.md`), then decomposed the work into executable tasks in `009-claude-code-support/tasks.md`. The task breakdown confirms Feature 021 remains the sole primary feature, keeps Feature 020 Qoder Support as the closest implementation pattern, and sequences the Claude Code governance update as a foundational release blocker before user-story implementation can be considered complete.

2026-12-15 (five-layer-alignment `w3-fu-006-009` evidence completion; status audit correction `Implemented → Blocked` citing `.specify/specs/009-claude-code-support/verification.md`): `verification.md` and `review.md` landed; SC-001/SC-002/SC-004/SC-005 `pass`, SC-003 `partial` (single reviewer walkthrough; ladder recorded); smoke exit 0; targeted run 53 passed / 1 pre-existing baseline failure unrelated (research.md short-description, 067 baseline). Quickstart QA exposed unmet expectations: FR-006 residual R1 (customized generated `.claude/commands/speckit.requirements.md` and `.claudeignore` overwritten by refresh; regular-file `CLAUDE.md`/`.claude/project_rules.md` silently replaced by symlinks; no per-file conflict report; extra user-authored files preserved) and FR-009 residual R2 (`--ignore-agent-tools` prints no skipped-validation guidance). T062 full regression not run (bounded-batch rule; no dated full-suite record); DoD-2 red-first ordering unverified (tests + implementation in single commit `29cfe0f4b`); legacy closure schema missing (`closure-acceptance-check.py` exit 2: SC-001 carries 0 `**Path**` markers). tasks.md rows dispositioned: 5 `[X]`, 3 `[~]` deferred (T021, T037, T062); DoD converted with `DoD Status: pending`. Reopening: close R1/R2, complete full regression/red-first ruling, normalize legacy schema, re-run closure gate, then restore status only on evidence.

## Key Changes

1. Track Claude Code as a first-class supported assistant in the feature registry.
2. Define requirements for Claude Code custom command surfaces that map to canonical Spec Kit workflows.
3. Define requirements for Claude Code-specific ignore configuration that protects local, generated, dependency, cache, and sensitive content.
4. Require refresh behavior that preserves existing assistant integrations and user customizations where safe.
5. Require consistency audits across setup guidance, generated assets, documentation, and release artifacts.
6. Added planning artifacts for assistant metadata, command coverage, ignore policy, refresh behavior, support-surface audits, validation scenarios, and feature references.
7. Recorded the governance update as a blocking implementation concern because the current constitution-approved assistant list must include Claude Code before release readiness.
8. Added executable task breakdown with 66 tasks across setup, foundational governance, three user-story phases, and polish/regression validation.
9. Prioritized US1 as the MVP for new-project Claude Code readiness, followed by existing-workspace refresh safety and release-wide consistency audits.

## Implementation Notes

- Treat Claude Code-specific files as compatibility assets derived from canonical Spec Kit instructions.
- Preserve the many-assistants coexistence model used by existing assistant support features.
- Avoid making Claude Code guidance an independent source of truth for workflow behavior.
- Validate both new-project setup and existing-workspace refresh flows.
- Use the requirement specification as the source evidence for feature scope and acceptance.

## Future Evolution Suggestions

- Add automated audits that compare canonical workflow commands with Claude Code command coverage.
- Track Claude Code onboarding friction to refine command naming and ignore defaults.
- Consider a centralized assistant capability matrix to reduce drift across assistant integrations.

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/021-claude-code-support.md
- Specification: .specify/specs/009-claude-code-support/requirements.md
- Quality Checklist: .specify/specs/009-claude-code-support/checklists/requirements.md
- Plan: .specify/specs/009-claude-code-support/plan.md
- Research: .specify/specs/009-claude-code-support/research.md
- Data Model: .specify/specs/009-claude-code-support/data-model.md
- Contracts: .specify/specs/009-claude-code-support/contracts/
- Quickstart: .specify/specs/009-claude-code-support/quickstart.md
- Feature References: .specify/specs/009-claude-code-support/feature-ref.md
- Tasks: .specify/specs/009-claude-code-support/tasks.md

## Status Tracking

- **Draft**: The feature intent is identified, but the requirements specification has not yet been validated.
- **Planned**: Claude Code support requirements are drafted, quality-checked, and ready for clarification or planning.
- **Implemented**: Claude Code support works across the defined user journeys in generated assets and user-facing guidance.
- **Ready for Review**: Implementation is complete, validation passes, and release-ready outputs include Claude Code consistently.
- **Completed**: Claude Code support is merged, documented, and shipped as an officially supported assistant.

## Related Specifications/Requirements

- Specification: .specify/specs/009-claude-code-support/requirements.md
  Quality Checklist: .specify/specs/009-claude-code-support/checklists/requirements.md
- Plan: .specify/specs/009-claude-code-support/plan.md
- Tasks: .specify/specs/009-claude-code-support/tasks.md
