# Pre-change scope scan snapshot — Feature 139 (implement pkg1, T004)

**Date**: 2026-12-24
**Stage**: implement (pkg1, T004) — pre-change snapshot before any 139 implementation edit
**HEAD at capture**: `728f8857921d6367107f83b18b68f8e3c23691e3`
**Run ID**: r20261224T151500Z-139a
**Candidate enumeration**: active spec directories under `.specify/specs/` excluding `139-efficiency-retrospective`, plus archived spec directories under `.specify/archive/specs/`.

## Counts

| Measurement | Value |
|---|---|
| Active candidates (excl. 139) | `121` |
| Archive candidates | `19` |
| Total candidates | `140` |
| In-scope specs (requirements § 纳入清单, 26 rows) | `26` (`24` active + `2` archive) |
| In-scope dirs with `requirements.md` present | `26/26` (missing: none) |
| Out-of-scope candidates | `114` (`97` active + `17` archive) |

## In-scope (26) — presence check

| # | spec_dir | location | dimension | criterion | requirements.md |
|---|----------|----------|-----------|-----------|-----------------|
| 1 | `035-token-efficiency` | active | D1 | `I-A` | present |
| 2 | `044-reduce-confirmation-flows` | active | D5 | `I-A` | present |
| 3 | `055-conflict-free-stores` | active | D8 | `I-B` | present |
| 4 | `058-sdd-loop-driver` | active | D2,D3,D6 | `I-B` | present |
| 5 | `059-exec-quant-recording` | active | D7 | `I-C` | present |
| 6 | `061-subagent-cli-config` | active | D7 | `I-C` | present |
| 7 | `064-subagent-concurrency` | active | D3 | `I-B` | present |
| 8 | `065-loop-interruption-recovery` | active | D6 | `I-B` | present |
| 9 | `065a-state-awareness` | active | D6 | `I-B` | present |
| 10 | `066-loop-state-awareness-a` | archive | D6 | `I-B` | present |
| 11 | `067-loop-efficiency-hardening` | active | D2,D3,D4,D7 | `I-A` | present |
| 12 | `068-exec-quant-feedback-channel` | active | D7 | `I-C` | present |
| 13 | `069-execution-expression-sdd` | active | D7 | `I-C` | present |
| 14 | `069b-isomorphism-migration-metrics` | archive | D7 | `I-C` | present |
| 15 | `070-subagent-task-teams` | active | D3,D4 | `I-A` | present |
| 16 | `075-sdd-loop-efficiency` | active | D2,D4 | `I-A` | present |
| 17 | `085-sdd-temporary-goal-team` | active | D3 | `I-B` | present |
| 18 | `086-efficient-test-execution` | active | D4 | `I-A` | present |
| 19 | `088-speckit-visualization` | active | D7 | `I-C` | present |
| 20 | `093-concurrency-by-default` | active | D3 | `I-A` | present |
| 21 | `094-goal-team-parallel` | active | D3 | `I-B` | present |
| 22 | `098-suite-speed-optimizations` | active | D4 | `I-A` | present |
| 23 | `110-context-management` | active | D1 | `I-A` | present |
| 24 | `119-driver-gate-batch` | active | D2,D7 | `I-B` | present |
| 25 | `133-loop-state-recovery` | active | D6 | `I-B` | present |
| 26 | `136-sdd-loop-efficiency` | active | D1,D2,D4 | `I-A` | present |

## Active candidates (121, excl. 139)

- `001-unify-command-handoffs` — OUT
- `006-add-qoder-support` — OUT
- `009-claude-code-support` — OUT
- `012-skill-home-workdir` — OUT
- `013-portable-skill-creation` — OUT
- `016-refactor-tools-command` — OUT
- `018-cli-priority-support` — OUT
- `020-speckit-todo-command` — OUT
- `021-agent-specific-config` — OUT
- `023-agent-framework-redesign` — OUT
- `024-agent-env-config` — OUT
- `025-agent-skill-enablement` — OUT
- `027-feedback-mechanism` — OUT
- `028-sdd-workflow-refactor` — OUT
- `029-glossary-mechanism` — OUT
- `030-summarize-project` — OUT
- `031-task-complexity-rubric` — OUT
- `032-dogfooding-practice` — OUT
- `033-docs-command` — OUT
- `034-evidence-infra` — OUT
- `035-token-efficiency` — IN
- `036-team-summary` — OUT
- `037-goal-registry` — OUT
- `038-goal-target` — OUT
- `039-session-export` — OUT
- `040-agent-metadata-portability` — OUT
- `041-refactor-feedback-probe` — OUT
- `042-goal-team-creation` — OUT
- `043-init-commit-stamp` — OUT
- `044-reduce-confirmation-flows` — IN
- `045-sanitize-command` — OUT
- `047-feedback-introspection` — OUT
- `048-derive-command` — OUT
- `049-docs-reconcile` — OUT
- `050-proactive-flow-trigger` — OUT
- `051-user-facing-comprehension` — OUT
- `052-fast-fail-principle` — OUT
- `053-machine-decidable-artifacts` — OUT
- `055-conflict-free-stores` — IN
- `056-probe-handler-system` — OUT
- `057-decompose-command-skills` — OUT
- `058-sdd-loop-driver` — IN
- `059-exec-quant-recording` — IN
- `060-decompose-subagent-dispatch` — OUT
- `061-subagent-cli-config` — IN
- `062-humanize-command` — OUT
- `063-review-p1-governance` — OUT
- `064-subagent-concurrency` — IN
- `065-loop-interruption-recovery` — IN
- `065a-state-awareness` — IN
- `067-loop-efficiency-hardening` — IN
- `068-exec-quant-feedback-channel` — IN
- `069-execution-expression-sdd` — IN
- `070-subagent-task-teams` — IN
- `071-review-code-integration` — OUT
- `072-client-self-improvement` — OUT
- `073-record-retention-and-housekeeping` — OUT
- `074-goal-team-sdd-unification` — OUT
- `075-sdd-loop-efficiency` — IN
- `076-decision-tension-contract` — OUT
- `077-doc-sdd-integration` — OUT
- `078-coaching-skills` — OUT
- `079-bilingual-expression` — OUT
- `080-humanize-run-output` — OUT
- `081-acceptance-hardening` — OUT
- `082-self-explanatory-integration` — OUT
- `083-mechanism-policy-separation` — OUT
- `084-harness-triple-structure` — OUT
- `085-sdd-temporary-goal-team` — IN
- `086-efficient-test-execution` — IN
- `087-arch-diagram-docs` — OUT
- `088-speckit-visualization` — IN
- `089-script-interface-contract` — OUT
- `090-re-anchoring` — OUT
- `091-auto-git-closeout` — OUT
- `093-concurrency-by-default` — IN
- `094-goal-team-parallel` — IN
- `095-superagent-role` — OUT
- `096-sdd-observer-agent` — OUT
- `097-speckit-migrate-command` — OUT
- `098-suite-speed-optimizations` — IN
- `099-speckit-seal` — OUT
- `100-seal-slice-archive` — OUT
- `101-anchor-goal-realignment` — OUT
- `102-line-registry-registration` — OUT
- `103-team-view` — OUT
- `104-agents-run` — OUT
- `105-runtime-store-layout` — OUT
- `106-background-silent-failure` — OUT
- `107-decision-governance` — OUT
- `108-team-view-degradation` — OUT
- `109-prompt-adherence` — OUT
- `110-context-management` — IN
- `111-general-best-practices` — OUT
- `112-decision-batch-panel` — OUT
- `113-surface-interface-classification` — OUT
- `114-driver-stability-hardening` — OUT
- `115-closure-hard-gate` — OUT
- `116-red-run-evidence` — OUT
- `117-plan-fact-impact` — OUT
- `118-implement-branch-traceability` — OUT
- `119-driver-gate-batch` — IN
- `120-pinning-methodology` — OUT
- `121-stateful-skills` — OUT
- `122-super-sub-channel` — OUT
- `123-commission-fidelity` — OUT
- `124-docs-pattern-discipline` — OUT
- `125-gitignore-discipline` — OUT
- `126-analyze-report-persistence` — OUT
- `127-deterministic-checklist-gate` — OUT
- `128-requirements-sc-acceptance` — OUT
- `129-docs-evidence-gate` — OUT
- `130-mieb-bounded-overdelivery` — OUT
- `131-pre-action-structure-review` — OUT
- `132-pinning-audit` — OUT
- `133-loop-state-recovery` — IN
- `134-skill-delegation` — OUT
- `135-path-time-positioning` — OUT
- `136-sdd-loop-efficiency` — IN
- `137-file-spacetime-coordinate` — OUT
- `138-agent-support-rebalance` — OUT

## Archive candidates (19)

- `002-mcp-tool-call` — OUT
- `003-speckit-agents-command` — OUT
- `004-speckit-tools-command` — OUT
- `005-tool-skill-ids` — OUT
- `007-skill-install-layout` — OUT
- `008-create-skills-skill` — OUT
- `011-ai-tools-support` — OUT
- `014-agent-framework-refactor` — OUT
- `015-role-based-agents` — OUT
- `017-consolidate-draft-skills` — OUT
- `019-tier2-hermes-iflow` — OUT
- `022-eei-agent-triad` — OUT
- `026-agent-team-management` — OUT
- `046-browser-site-memory` — OUT
- `054-agent-registration-wiring` — OUT
- `066-loop-state-awareness-a` — IN
- `069a-flow-classification-docs-gates` — OUT
- `069b-isomorphism-migration-metrics` — IN
- `092-non-disposable` — OUT

## Confirmation

- 140 candidates = 121 active + 19 archive; 26 in-scope = 24 active + 2 archive; 114 out = 97 active + 17 archive; every in-scope directory present with `requirements.md` (26/26).
- Snapshot is dated 2026-12-24; later candidate changes require a new dated snapshot without rewriting this one (C-02).
