# Feature Detail: Todo Command

**Feature ID**: 025  
**Name**: Todo Command  
**Description**: Discover, insert, execute, and park contextual TODO blocks with reviewable plans and JSON output.
**Status**: Implemented
**Created**: 2026-06-22  
**Last Updated**: 2026-11-22

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 025（Todo Command）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 025（Todo Command）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

`/speckit.todo` provides List, Collection, Insertion, and Park modes. The scanner recognizes Markdown fences and source-comment markers, emits context and malformed-block diagnostics as JSON, converts blocks into bounded execution plans, removes completed blocks in the execution step, and stores parked ideas under `.specify/memory/todo/`.

## Latest Review

2026-11-22 implementation audit: machine-readable output, comment-form detection, context completion, completed-block removal, and the Park lifecycle are all current behavior. The earlier Future Evolution entries for JSON output and source-marker cleanup were already delivered and have been removed.

## Key Changes

1. Add a dedicated `/speckit.todo` command concept to the Spec Kit command set.
2. Define special fenced TODO marker discovery for eligible text files.
3. Require source context to accompany every extracted TODO block.
4. Convert extracted TODO blocks into grouped, reviewable execution plans.
5. Establish safe handling for no-op, malformed, oversized, and risky TODO content.
6. (Phase 1) Data model formalised: `TodoBlock`, `MalformedBlock`, `TodoGroup`, `TodoPlan`, `ExecutionBatch` with canonical state transitions and 17 cross-entity invariants. Evidence: `data-model.md`.
7. (Phase 1) CLI contract for `search-todo.sh` locked: flags, exit codes, JSON schema, discovery rules (D-1…D-8), context rules (C-1…C-4), and FR traceability. Evidence: `contracts/search-todo-cli.md`.
8. (Phase 1) End-to-end user quickstart published, demonstrating embed → scan → review → confirm → execute → verify loop. Evidence: `quickstart.md`.
9. (Tasks Phase) Breakdown now aligns with three stories and priorities: US1(P1) collection, US2(P1) insertion, US3(P2) safe handling; tests are mandated first by Constitution Principle IV. Evidence: `.specify/specs/020-speckit-todo-command/tasks.md`.
10. (Tasks Phase) Added governance synchronization tasks to update feature index/detail and verification logs as cross-cutting closure requirements. Evidence: `.specify/specs/020-speckit-todo-command/tasks.md`.

## Implementation Notes

- The command is an AI chat instruction, not a shell command users run directly.
- The discovery source is the repository-provided `search-todo.py` script (Python; the `.sh` heritage name is retired from the docs and shared strings).
- The marker string is provisional and may be finalized during clarification if needed.
- Planning and execution should preserve the existing Spec Kit safety pattern of reviewable, bounded changes.

## 2026-10 TODO-in-Context Hardening

The TODO-in-Context discipline landed (owner: `.specify/shared/guidelines/todo-in-context.md`, narrative: `docs/concepts/todo-in-context.md`, both wired into the Documentation Map):

- **Comment-form detection** (FR-014, contract D-9..D-12/C-5/C-6): the scanner now recognizes `#`/`//`/`--` comment-run markers in non-Markdown files — a fence inside source code is a syntax error, so the comment form is the embedded-todo shape for code. Blocks carry `form: fence|comment`; comment blocks have null heading and blank-line-bounded context; the comment form is structurally never malformed.
- **Form-aware insertion** (FR-015): insertion picks fence for Markdown targets, comment for source files, places the block at the element it refers to, and keeps content to a short intent (context completes it).
- **Context completion** (Collection Mode Step 3): ambiguous blocks are interpreted from surrounding context first; only irreducible ambiguity asks the user.
- **Completed-block removal** (FR-016): executed-and-verified blocks are removed in the same step — the landed change plus git history is the record.
- Fixtures grew `src/db.sql` and `src/legacy.ts` (all three tokens, single-line and multi-line blocks, wrong-case/no-whitespace negatives); wiring guarded by `tests/contract/test_todo_in_context_wiring.py`.

## Future Evolution Suggestions

- Add filtering by path, marker priority, or TODO category.

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/025-todo-command.md
- Specification: .specify/specs/020-speckit-todo-command/requirements.md
- Quality Checklist: .specify/specs/020-speckit-todo-command/checklists/requirements.md

## Status Tracking

- **Draft**: Concept and feature registry entry created.
- **Planned**: Requirements specification and quality checklist exist for the command.
- **Implemented**: Task breakdown completed with executable phases across scanner, prompt insertion flow, safety hardening, docs, and feature-governance synchronization.
- **Ready for Review**: Validation evidence confirms TODO discovery, planning, and safety behavior.
- **Completed**: Accepted and available as part of the supported Spec Kit workflow.

## Related Specifications/Requirements

- Specification: .specify/specs/020-speckit-todo-command/requirements.md
  Quality Checklist: .specify/specs/020-speckit-todo-command/checklists/requirements.md
