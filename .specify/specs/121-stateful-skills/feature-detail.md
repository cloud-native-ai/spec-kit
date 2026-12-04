# Feature Detail — 121-stateful-skills

**Status**: Ready for Review

**Status transition**: 2026-12-04 — basis: review.md four segments pass / code gate `allow` / ARC `accept` / P0×0. This transition does not change the parent Feature 013 status, which remains `Implemented`.

**Feature**: Stateful Skills（有状态的技能）

Spec-local claim carrier (closure resolver step 3). The project feature registry
(`.specify/features.md`) carries no row for 121: it is an evolution spec bound to
Feature 013 Skills Command, whose own row stays `Implemented` and is never flipped by
this line. This file states the status the closure judgement is asked to license, so
`closure-acceptance-check.py --spec-dir .specify/specs/121-stateful-skills` reads the
claim from the spec directory itself.

Evidence of record: `verification.md` (SC rows + smoke + red-run blocks + evidence
bindings) and `test-evidence/verification-input.md` (commands, pointers, gate
re-validation, targeted-set attribution).