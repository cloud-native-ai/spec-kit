# Feature Detail: Qoder Support

**Feature ID**: 020  
**Name**: Qoder Support  
**Description**: Add Qoder as a supported CLI assistant across initialization, validation, documentation, and release distribution.  
**Status**: Implemented  
**Created**: 2026-03-29  
**Last Updated**: 2026-12-15

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 020（Qoder Support）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 020（Qoder Support）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

Qoder Support enables Spec Kit users to choose Qoder as a first-class CLI-based assistant during project setup and ongoing project maintenance. The feature aligns initialization, dependency validation, refresh flows, user-facing documentation, and release outputs so teams can adopt Qoder without manual patching or inconsistent instructions.

## Latest Review

Generated implementation plan `006-add-qoder-support/plan.md` plus Phase 0/1 design artifacts, then decomposed the work into executable tasks in `006-add-qoder-support/tasks.md`. The review confirmed Qoder should be delivered as an officially approved assistant, identified the existing governance/documentation drift, and mapped the work into CLI, refresh, documentation, distribution, and audit task groups.

2026-12-15 (five-layer-alignment `w3-fu-006-009` evidence completion): the 10 legacy unchecked rows in `006-add-qoder-support/tasks.md` were closed with executed evidence (`test-evidence/2026-12-15-*`: QA scenarios 1–6, targeted tests 53 passed / 1 pre-existing baseline failure unrelated, wheel package audit exit 0, FR-010 missing-templates probe exit 1); legacy DoD checkbox rows were converted to `- DoD-N:` form with `DoD Status: green`; `verification.md` (SC-001…SC-005 all `pass`, smoke exit 0) and `review.md` (evidence-completion review) landed; requirements `Status: Draft` left as authoring annotation per feature-integration § Sole lifecycle status authority. Closure gate reading `closure-acceptance-check.py --spec-dir .specify/specs/006-add-qoder-support --json` exits 2 (legacy schema input defect: SC-001 carries 0 `**Path**` markers; requirements/plan predate the 081/084 closure schema) — recorded as the exact blocker with reopening condition (schema-normalization owner flow then re-run checker). No falsifying evidence; status stays `Implemented`.

## Key Changes

1. Extended `src/specify_cli/__init__.py` assistant matrix with `qoder` metadata, CLI validation guidance, and `--ai` help updates.
2. Added Qoder command bootstrap generation to `.qoder/commands/` for initialization flows.
3. Updated governance/whitelist surfaces to include Qoder: constitution, plan template, agents prompt/template, installation docs, README, usage guide, and instructions content.
4. Extended instruction refresh compatibility to generate `QODER.md` symlink plus `.qoder/project_rules.md` handling.
5. Added contract, integration, and unit test coverage for Qoder init/refresh/support-surface/distribution rules.
6. Kept Feature 020 status as Implemented and synchronized task tracking with completed implementation work.

## Implementation Notes

- Treat Qoder as a CLI-based assistant with the same lifecycle expectations users already have for other supported CLI assistants.
- Keep Qoder naming, acquisition guidance, and support status consistent across product surfaces.
- Validate both new-project and existing-directory flows because users may adopt Qoder in either path.
- Preserve parity across supported script variants in distributed outputs.
- Upstream reference patches under `tmp/patches/qoder-main/` may inform implementation, but acceptance should be governed by the current specification and project governance.
- Shared governance and template assets used by other approved assistants are in scope and must be updated together to avoid drift.

## Future Evolution Suggestions

- Add automated release audits that compare assistant support claims across docs, help text, and packaged outputs.
- Track assistant adoption and support incidents to refine onboarding guidance for newly added assistants.
- Consider a more centralized assistant capability matrix to reduce future drift when new assistants are introduced.

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/020-qoder-support.md
- Specification: .specify/specs/006-add-qoder-support/requirements.md
- Plan: .specify/specs/006-add-qoder-support/plan.md
- Tasks: .specify/specs/006-add-qoder-support/tasks.md
- Research: .specify/specs/006-add-qoder-support/research.md
- Data Model: .specify/specs/006-add-qoder-support/data-model.md
- Quickstart: .specify/specs/006-add-qoder-support/quickstart.md
- Contracts: .specify/specs/006-add-qoder-support/contracts/
- Feature References: .specify/specs/006-add-qoder-support/feature-ref.md

## Status Tracking

- **Draft**: The feature intent is identified, but the requirements specification has not yet been validated.
- **Planned**: The Qoder support requirements are approved and ready for implementation planning.
- **Implemented**: Qoder support works across the defined user journeys in code and generated artifacts.
- **Ready for Review**: Implementation is complete, validation passes, and release-ready outputs include Qoder consistently.
- **Completed**: Qoder support is merged, documented, and shipped as an officially supported assistant.

## Related Specifications/Requirements

- Specification: .specify/specs/006-add-qoder-support/requirements.md
  Quality Checklist: .specify/specs/006-add-qoder-support/checklists/requirements.md
