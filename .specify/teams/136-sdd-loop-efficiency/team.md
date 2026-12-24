---
name: SDD Loop Efficiency Construction
slug: 136-sdd-loop-efficiency
description: Serial construction crew for Feature 136 — SDD loop efficiency across four directions (stage prompt discipline, driver context budget, write-package parallel admission and pure evidence/doc merge, targeted test invocation convention), spec-side writeback only.
binding:
  owner: sdd-run
  owner_id: r20261222T154500Z-136a
  origin: 136-sdd-loop-efficiency
lifecycle_state: active
goal: >-
  Deliver spec 136: cut SDD driver and subagent tool round-trip overhead, keep the driver session within its
  context budget with controlled handoff through the existing state spine, admit parallel worktree-isolated write
  packages while refusing unjustified serial plans (WG-19) and merging pure evidence/doc small packages without
  weakening per-package independent verification, and unify targeted test invocation behind one declared owner —
  with single owner definitions, generated mirrors, client neutrality and preserved quality gates. The bound Anchor
  `.specify/anchoring/136-sdd-loop-efficiency/anchor.md` is authoritative.
anchor_slug: 136-sdd-loop-efficiency
territory:
  write:
    - .specify/specs/136-sdd-loop-efficiency/notes/**
    - .specify/specs/136-sdd-loop-efficiency/writeback/**
    - .specify/specs/136-sdd-loop-efficiency/test-evidence/**
    - .specify/specs/136-sdd-loop-efficiency/coverage-baseline.txt
    - .specify/specs/136-sdd-loop-efficiency/baseline-failed.txt
    - .specify/session/**
    - .specify/feedback/**
    - .specify/exec-quant/**
    - .specify/retention/**
    - skills/**
    - agents/**
    - tests/**
    - docs/reference/**
    - .specify/skills/**
    - .specify/agents/templates/**
    - .specify/specs/070-subagent-task-teams/contracts/wp-gate.md
  read:
    - "**"
  forbidden:
    - .specify/specs/136-sdd-loop-efficiency/requirements.md
    - .specify/specs/136-sdd-loop-efficiency/tasks.md
    - .specify/specs/136-sdd-loop-efficiency/verification.md
    - .specify/specs/136-sdd-loop-efficiency/handoff.md
    - .specify/specs/136-sdd-loop-efficiency/plan.md
    - .specify/specs/136-sdd-loop-efficiency/data-model.md
    - .specify/specs/136-sdd-loop-efficiency/contracts/**
    - .specify/specs/136-sdd-loop-efficiency/quickstart.md
    - .specify/specs/136-sdd-loop-efficiency/research.md
    - .specify/specs/136-sdd-loop-efficiency/feature-ref.md
    - .specify/specs/136-sdd-loop-efficiency/checkpoints/**
    - .specify/specs/136-sdd-loop-efficiency/checklists/**
    - .specify/specs/136-sdd-loop-efficiency/journal.md
    - .specify/anchoring/**
    - .specify/teams/**
    - .specify/state/**
    - .specify/features.md
    - .specify/features/136-sdd-loop-efficiency.md
  non_path:
    - { type: runtime, target: "host agent concurrency and rendered agent surfaces (specify render-agents output)" }
pattern: serial
created: 2026-12-23
updated: 2026-12-23
seats:
  sdd-implement-coordinator:
    sdd-invocation: forbidden
  sdd-implement-executor:
    sdd-invocation: forbidden
  sdd-stage-verifier:
    sdd-invocation: forbidden
  sdd-stage-integrator:
    sdd-invocation: forbidden
  reporter:
    sdd-invocation: forbidden
stage_seats:
  implement:
    seats: [sdd-implement-coordinator, sdd-implement-executor, sdd-stage-verifier, sdd-stage-integrator]
    max_parallel: 1
members:
  - agent: sdd-implement-coordinator
    role: implement-coordinator
    class: serial-only
    lifecycle: temporary
  - agent: sdd-implement-executor
    role: implement-executor
    class: serial-only
    lifecycle: temporary
  - agent: sdd-stage-verifier
    role: stage-verifier
    class: serial-only
    lifecycle: temporary
  - agent: sdd-stage-integrator
    role: stage-integrator
    class: serial-only
    lifecycle: temporary
  - agent: reporter
    role: reporter
    class: serial-only
    lifecycle: temporary
    reporting-territory:
      read: [".specify/state/136-sdd-loop-efficiency.md", ".specify/specs/136-sdd-loop-efficiency/test-evidence/**", ".specify/teams/136-sdd-loop-efficiency/runs/**"]
      write: [".specify/specs/136-sdd-loop-efficiency/test-evidence/reporter-136-sdd-loop-efficiency.live.log"]
    reporting-cadence: default
config:
  isolation: shared-tree
  agent_concurrency:
    requested: 1
    effective: 1
    reason: serial quality-first construction; one active stage at a time
  verifier_reserve: 1
  decomposition_slot_cap: 6
  checkpoint_policy:
    propose: true
    max_config_changes: 1
    ratification: standing
  coordinator_slot: roster-only
  summary:
    enabled: false
    reason: run-scoped
handoff_ref: .specify/specs/136-sdd-loop-efficiency/handoff.md
---

## Goal

Deliver spec 136 through a serial construction chain: implementation in task order, independent verification, deterministic integration, and spec-side writeback. The bound Anchor at `.specify/anchoring/136-sdd-loop-efficiency/anchor.md` is authoritative; this section is readability only.

## Static Structure

| Agent | Role | Stage | Type | Lifecycle |
|-------|------|-------|------|-----------|
| sdd-implement-coordinator | implement-coordinator | implement | Worker | temporary |
| sdd-implement-executor | implement-executor | implement | Worker | temporary |
| sdd-stage-verifier | stage-verifier | implement | Worker | temporary |
| sdd-stage-integrator | stage-integrator | implement | Worker | temporary |
| reporter | reporter | all stages | Meta | temporary |

Every seat resolves to an existing template under `.specify/agents/templates/`. Members carry class `serial-only` (the agent-root class in `shared/declarations/facts/concurrency-class.yaml`); the team runs one active seat at a time (`config.agent_concurrency.requested=1`).

## Dynamic Structure

Pattern: **serial** (quality-first). `implement → verify → integrate`; one active stage at a time. The write-package partition in `tasks.md` (PKG-0, PKG-A…PKG-H) declares which file-disjoint task packages (PKG-A ↔ PKG-B; PKG-C and PKG-E after PKG-A; PKG-D after PKG-C) may run under `write_isolation=worktree` through the SDD driver, while shared-file chains, the mirror sync (PKG-F), Polish (PKG-G) and close-out (PKG-H) stay serial. The crew writes one writeback record per completed task at `.specify/specs/136-sdd-loop-efficiency/writeback/<T-NNN>.yaml`; the design face (`requirements.md`, `tasks.md`, `verification.md`, `handoff.md`, plan-owned artifacts) is read-only to the crew.

## Self-Improvement Contract

- Subject: this persisted team definition; member executions are evidence.
- Observe: completed run reports and Post-Run Critique.
- Improve: route through `improve-team`; preserve authority, maturity gates, budget, kill-switch and verifier independence.
- Verify: validate now and wait for a comparable later run.
