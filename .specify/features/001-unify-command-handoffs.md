# Feature Detail: Unify Command Handoffs

**Feature ID**: 001  
**Name**: Unify Command Handoffs  
**Description**: Declare command prerequisites and next steps through template handoffs.
**Status**: Blocked
**Created**: 2026-02-10  
**Last Updated**: 2026-12-28

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 001（Unify Command Handoffs）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 001（Unify Command Handoffs）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

The command templates carry handoff metadata and, for most commands, a `## Handoffs` body that names prerequisites and follow-up commands. Generated per-tool copies inherit this structure, and the quickstart documents part of the command relationship graph.

## Latest Review

2026-11-22 implementation audit: coverage is partial, not uniform. Thirty of 32 command templates have a `## Handoffs` body (`measure.md` and `status.md` do not), 21 have frontmatter `handoffs`, and the quickstart relationship table covers 15 of 32 commands. 2026-12-28 status decision: the legacy `Completed` status is reclassified to `Blocked` because final-path SC-001/SC-002/SC-003 remain partial at the measured tree. Remaining gap work stays visible as open task rows T004–T007; T008 is closed by this decision. The retired `docs/usage.md` horizon is superseded by the current docs paths `docs/tutorials/quickstart.md` (relationship table) and `docs/reference/commands/`.

## Key Changes

1. Add structured handoff metadata and body sections to command templates.
2. Propagate handoffs through generated per-tool command copies.
3. Document command sequencing in the quickstart and link the feature to its actual specification.

## Implementation Notes

- Primary surfaces: `templates/commands/`, `docs/tutorials/quickstart.md`, and generated host command directories.
- The audit also found malformed handoff YAML in several templates and a `plan.md` handoff missing `send`; these are implementation residuals, not hidden by the legacy status.

## Future Evolution Suggestions

- Close the `measure` / `status` body gap and the remaining quickstart relationships.
- Complete T004–T007 (body gap, frontmatter gap, quickstart coverage, malformed YAML/metadata) before revisiting Blocked.

## Related Files

- Feature Index: `.specify/features.md`
- Feature Detail: `.specify/features/001-unify-command-handoffs.md`
- Specification: `.specify/specs/001-unify-command-handoffs/requirements.md`
- Quality Checklist: `.specify/specs/001-unify-command-handoffs/checklists/requirements.md`

## Status Tracking

- **Draft**: Concept defined.
- **Planned**: Specification and design approved.
- **Implemented**: Handoff behavior delivered and verified.
- **Blocked**: A final-path acceptance criterion fails.
- **Ready for Review**: Review evidence complete with no blocking code-review entry.
- **Sealed**: Canonical seal criteria met.
- **Blocked** (current — 2026-12-28): Legacy `Completed` reclassified because SC-001/SC-002/SC-003 remain partial; gap tasks T004–T007 remain open.
- **Completed** (legacy — superseded 2026-12-28): Historical delivered status; replaced by the explicit Blocked decision.
