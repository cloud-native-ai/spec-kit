---
name: Five-Layer Alignment Crew
slug: five-layer-alignment
description: Persistent serial crew for the five-layer alignment anchor — six read-only domain auditors inventory anchoring, features, specs, goals and teams plus the mechanism surfaces (commands, skills, scripts, docs), a synthesizer reconciles the evidence into one alignment register and remediation plan, and an independent verifier re-checks it; every run reports drift and disposition status.
binding:
  owner: human
  owner_id: human
  origin: null
lifecycle_state: active
goal: 'The bound Anchor .specify/anchoring/five-layer-alignment/anchor.md is authoritative: the five definition layers (anchoring, features, specs, goals, teams) and the mechanism surfaces that carry them (commands, skills, scripts, docs) are aligned with the actual implementation, and past-iteration drift is inventoried on evidence and driven to a named disposition. This field is a readability rendering only; the success criteria are not restated here.'
anchor_slug: five-layer-alignment
territory:
  write:
    - .specify/studies/five-layer-alignment/**
    - .specify/teams/five-layer-alignment/**
  read:
    - "**"
  forbidden:
    - .specify/anchoring/**
    - .specify/goals/**
    - .specify/features.md
    - .specify/features/**
    - .specify/specs/**
    - .specify/instructions.md
    - .specify/constitution.md
    - .specify/glossary.md
    - .specify/register.md
    - .specify/scripts/**
    - .specify/shared/**
    - .specify/skills/**
    - .specify/agents/**
    - .specify/templates/**
    - shared/**
    - skills/**
    - scripts/**
    - templates/**
    - src/**
    - tests/**
    - docs/**
    - agents/**
    - .claude/commands/**
    - .qoder/commands/**
    - .github/prompts/**
    - .opencode/command/**
  non_path:
    - { type: authority, target: "disposition-only — the team inventories, reconciles and verifies; every repair executes through its owning mechanism (SDD feature, /speckit.sanitize, /speckit.anchor, /speckit.goal, /speckit.team or another named owner flow), never by this team" }
    - { type: deliverables, target: "current register .specify/studies/five-layer-alignment/register.md, remediation plan .specify/studies/five-layer-alignment/remediation-plan.md, and per-run evidence .specify/studies/five-layer-alignment/runs/<run-id>/; run reports under .specify/teams/five-layer-alignment/runs/" }
    - { type: coverage, target: "read side is the whole repository — definitions, registries, specs, team/agent archives, mechanism sources and their mirrors, docs — so an alignment finding is never limited to one layer" }
pattern: serial
created: 2026-12-15
updated: 2026-12-15
members:
  - agent: agent-team-supervisor-template
    role: team-supervisor
    stage: meta
    type: Meta
    class: serial-only
    lifecycle: temporary
    responsibility: Serial Lead and sole Meta — reads the bound Anchor, dispatches the stage DAG in topological order, runs the per-handoff quality gate, owns the tracked team files (progress, item ledger, run report), and never performs a domain audit itself.
    blockedBy: []
  - agent: sdd-debt-governor
    role: anchor-auditor
    stage: executor
    type: Worker
    class: serial-only
    lifecycle: temporary
    responsibility: Read-only auditor for the anchoring layer — checks every anchor definition against anchor-definitions.md and the live tree (status, lifecycle, binding, criteria, targets, summary, cross-references), returning findings with evidence paths.
    blockedBy: []
  - agent: sdd-debt-governor
    role: feature-auditor
    stage: executor
    type: Worker
    class: serial-only
    lifecycle: temporary
    responsibility: Read-only auditor for the feature layer — reconciles the feature index, feature detail files and spec directories against each other and the actual tree (rows, states, links, slice bindings), returning findings with evidence paths.
    blockedBy: []
  - agent: sdd-debt-governor
    role: spec-auditor
    stage: executor
    type: Worker
    class: serial-only
    lifecycle: temporary
    responsibility: Read-only auditor for the spec layer — checks each live and archived spec tree for artifact-chain completeness, declared-vs-actual state alignment, dangling internal references and orphan or superseded leftovers, returning findings with evidence paths.
    blockedBy: []
  - agent: sdd-debt-governor
    role: goal-auditor
    stage: executor
    type: Worker
    class: serial-only
    lifecycle: temporary
    responsibility: Read-only auditor for the action-level Goal layer — checks every goal definition against goal-definitions.md and the actual files (composition, completion conditions, lifecycle, links), returning findings with evidence paths.
    blockedBy: []
  - agent: sdd-debt-governor
    role: team-auditor
    stage: executor
    type: Worker
    class: serial-only
    lifecycle: temporary
    responsibility: Read-only auditor for the team layer — checks every team definition (binding, anchor_slug resolution, roster resolution, territory, lifecycle, run and ledger artifacts) against actual agent definitions and the owner model, returning findings with evidence paths.
    blockedBy: []
  - agent: sdd-debt-governor
    role: mechanism-auditor
    stage: executor
    type: Worker
    class: serial-only
    lifecycle: temporary
    responsibility: Read-only auditor for the mechanism surfaces — cross-checks command templates against installed copies, skill and script mirrors, docs and instruction references, and whether commands, skills, scripts and docs agree with one another, returning findings with evidence paths.
    blockedBy: []
  - agent: sdd-debt-governor
    role: alignment-synthesizer
    stage: executor
    type: Worker
    class: serial-only
    lifecycle: temporary
    responsibility: Consumes the six accepted domain reports, deduplicates and cross-reconciles findings, assigns severity and a named disposition owner, and produces the alignment register and remediation plan in the deliverables directory.
    blockedBy: [anchor-auditor, feature-auditor, spec-auditor, goal-auditor, team-auditor, mechanism-auditor]
  - agent: sdd-stage-verifier
    role: alignment-verifier
    stage: evaluator
    type: Worker
    class: serial-only
    lifecycle: temporary
    responsibility: Independent verification seat, never the executor of the object verified — re-checks the accepted register evidence, re-runs the declared mechanical checks, and returns a per-criterion verdict with evidence.
    blockedBy: [alignment-synthesizer]
  - agent: reporter
    role: reporter
    stage: all stages
    type: Meta
    class: serial-only
    lifecycle: temporary
    responsibility: Reporter seat — emits the periodic state line into its one stream artifact and never performs audit work.
    blockedBy: []
    reporting-territory:
      read: [".specify/teams/.work/five-layer-alignment/**", ".specify/studies/five-layer-alignment/**", ".specify/teams/five-layer-alignment/runs/**"]
      write: [".specify/studies/five-layer-alignment/reporter-stream.live.log"]
    reporting-cadence: default
config:
  isolation: shared-tree
  handoff_protocol: file-path-only
  progress_file: .specify/teams/.work/five-layer-alignment/progress.md
  failure_strategy: retry-once-then-escalate
  verification: independent
  agent_concurrency: { requested: 6, effective: 5, reason: "six read-disjoint auditors are the only parallel units; default slot cap 6 minus verifier reserve 1 yields 5 available slots (concurrency-slot-and-reserve), so they drain 5 then 1; the rest of the chain is serial" }
  summary:
    enabled: true
    every: 1
    delivery_dir: .specify/anchoring/five-layer-alignment/summary/
    interactive: false
---

## Goal

**Authoritative definition**: `.specify/anchoring/five-layer-alignment/anchor.md` (`anchor_slug` reference, not a content copy). The Anchor's success criteria are read there and never restated here.

The crew keeps the project honest about the alignment between its five definition layers — anchoring, features, specs, goals and teams — together with the mechanism surfaces that carry them (commands, skills, scripts, docs) and the actual implementation. Each run inventories the layers afresh, reconciles the evidence into one register, and reports what is aligned, what drifted, and which owner holds each disposition.

## Static Structure

| Agent | Role | Stage | Type | Lifecycle | Responsibility |
|-------|------|-------|------|-----------|----------------|
| agent-team-supervisor-template | team-supervisor | meta | Meta | temporary | Serial Lead 与唯一 Meta：按 DAG 派发阶段、逐交接过质量门、写 tracked 团队文件（progress / items / run report），不亲自做域审计 |
| sdd-debt-governor | anchor-auditor | executor | Worker | temporary | 只读：anchoring 层 —— 锚点定义对照 anchor-definitions.md 与实际树（状态、生命周期、绑定、判据、Targets、summary、交叉引用） |
| sdd-debt-governor | feature-auditor | executor | Worker | temporary | 只读：feature 层 —— 特性索引、特性详情与 spec 目录三方对账（行、状态、链接、切片绑定） |
| sdd-debt-governor | spec-auditor | executor | Worker | temporary | 只读：specs 层 —— live/归档 spec 工件链完整性、声明与实际状态、悬空引用、孤儿与取代残留 |
| sdd-debt-governor | goal-auditor | executor | Worker | temporary | 只读：action-level Goal 层 —— goal 定义对照 goal-definitions.md 与实际文件（构成、完成条件、生命周期、链接） |
| sdd-debt-governor | team-auditor | executor | Worker | temporary | 只读：teams 层 —— 团队定义（绑定、anchor_slug 解析、名册解析、领地、生命周期、run 与台账）对照实际 agent 定义与 owner 模型 |
| sdd-debt-governor | mechanism-auditor | executor | Worker | temporary | 只读：机制载体 —— 命令模板与安装副本、技能/脚本镜像、文档与指令引用，以及 commands / skills / scripts / docs 彼此一致 |
| sdd-debt-governor | alignment-synthesizer | executor | Worker | temporary | 合并六份域报告：去重、跨层对账、分配严重度与处置 owner，产出 alignment register 与 remediation plan |
| sdd-stage-verifier | alignment-verifier | evaluator | Worker | temporary | 独立复核：重核 register 证据、重跑声明的确定性检查，按 Anchor 判据逐条给结论 |
| reporter | reporter | all stages | Meta | temporary | 周期状态行写入其唯一 stream artifact；不做审计工作 |

**Type basis**: every auditor and the synthesizer operate on business artifacts (definitions, documents, repository state) → `Worker`; the supervisor and the reporter operate on the run's own structure/state → `Meta`. The supervisor is the sole Meta role; the verifier is a Worker and is never the executor of the object it verifies.

## Dynamic Structure

**Pattern**: `serial` (质量优先). 选择依据（`create-team/references/patterns.md` 决策树）：Q1 否 —— 主体工作是一次有界的盘点与对账交付，长期性由 Anchor 生命周期承载，不按 cadence 到达；Q2 否 —— 六个域共享同一批被测状态（注册表、定义档案、镜像关系），跨域对账必须在综合席汇合；Q3 命中 —— 严格序列：六域审计 → 综合对账 → 独立复核。阶段内六域读域互不相交，可并发。

**DAG（无环）**：

```mermaid
flowchart LR
  subm["S1 layer-audit（六域并行，只读）"]
  subm --> S2["S2 reconcile-synthesis"]
  S2 --> S3["S3 independent-verification"]
```

| Stage | Seats | Blocked by | Outputs |
|-------|-------|------------|---------|
| `S1-layer-audit` | anchor-auditor · feature-auditor · spec-auditor · goal-auditor · team-auditor · mechanism-auditor | — | `.specify/studies/five-layer-alignment/runs/<run-id>/d1-anchoring.md` … `d6-mechanisms.md` |
| `S2-reconcile-synthesis` | alignment-synthesizer | S1 | `.specify/studies/five-layer-alignment/register.md`, `remediation-plan.md`, `runs/<run-id>/synthesis.md` |
| `S3-independent-verification` | alignment-verifier | S2 | `.specify/studies/five-layer-alignment/runs/<run-id>/verification.md` |

**Stage granularity**: each stage carries one task type — attribution (S1 per-domain findings), reconciliation (S2 cross-layer merge), verification (S3 independent verdict). A stage's outputs directory holds one bounded file set per run under the run's `<run-id>`; a run whose domain count exceeds one dispatch wave declares the wave split in its dispatch payload (`incremental_landing`).

### Stage S1 — layer-audit（只读，六域并行）

Auditor scopes (read sets are disjoint; a finding cites an evidence path inside the repository and the fact read from it):

- `anchor-auditor` — `.specify/anchoring/**` (definitions, bindings, lifecycle, `## Success Criteria`, Targets, summary trees), cross-checked against bound teams and anchor-definitions.md.
- `feature-auditor` — `.specify/features.md` and `.specify/features/**`, cross-checked against `.specify/specs/**` directory names and detail-file links.
- `spec-auditor` — `.specify/specs/**` and `.specify/archive/**` spec trees (artifact-chain completeness, state alignment, dangling references, orphan/superseded leftovers).
- `goal-auditor` — `.specify/goals/**` and goal-definitions.md (composition, completion conditions, lifecycle, links).
- `team-auditor` — `.specify/teams/**` (bindings, `anchor_slug` resolution, roster resolution, territory, lifecycle, runs and item ledgers) cross-checked against `.specify/agents/**`.
- `mechanism-auditor` — `templates/commands/**` vs installed command copies (`.claude/commands/`, `.qoder/commands/`, `.github/prompts/`, `.opencode/command/`), `skills/**` vs `.specify/skills/**`, `scripts/**` vs `.specify/scripts/**`, `shared/**` vs `.specify/shared/**`, `docs/reference/**` references, and the instructions surface.

Each domain report ends with the sentinel line `ALIGNMENT-DOMAIN-DONE` and an explicit anomaly line (`未发现异常` or `ANOMALY:` items). Deterministic engines are called where they exist (for example `goal-utils.py validate/list`, `sync-mirrors.py --check`, `regen-command-copies.py --check`, `surface-interface-check.py`, `script-interface-check.py`, `doc-consistency-check.py`); an engine that is absent or cannot run is itself reported as a finding with the attempted command and exit code.

**S1 quality gate**: every domain report is non-empty and ends with the sentinel plus an anomaly line; every finding carries a resolvable evidence path and a fact read from it; every declared domain directory name is retrievable in its report (`grep -c`); at least two real read-file evidence items back any wholesale claim; no write touches `territory.forbidden`.

### Stage S2 — reconcile-synthesis

The synthesizer merges the six accepted reports: dedupe same-path/same-fact findings, keep same-path/different-fact findings separate, reconcile cross-layer relationships (anchoring ↔ teams, features ↔ specs, goals ↔ definitions, mechanisms ↔ carriers), assign one stable finding id, a severity (`P0` / `P1` / `P2`), a named disposition owner lane (`SDD feature`, `/speckit.sanitize`, `/speckit.anchor`, `/speckit.goal`, `/speckit.team`, or another owner flow), and a wave/outcome in the remediation plan. Each finding records its prior status when an earlier register exists (`still` / `changed` / `resolved` / `new`); unresolved items from the prior register are carried forward with their evidence re-checked, never copied as facts.

**S2 quality gate**: every register row carries id / severity / evidence path / disposition / owner lane and cites its domain report(s); findings account for the domain reports with zero unexplained drops; every evidence path resolves; dispositions route to owning mechanisms and never authorize the team to edit canonical surfaces; at least two real read-file evidence items back the synthesis.

### Stage S3 — independent-verification

The verifier is independent of the auditors and the synthesizer. It re-checks a sample of register findings against the files they cite, re-runs the declared mechanical checks, and returns a per-criterion verdict against the Anchor's success criteria (`pass` / `partial` / `fail` with evidence) in `verification.md`, including the exact commands, exit codes and the full-vs-subset scope of every count.

**S3 quality gate**: every Anchor criterion carries a verdict plus evidence; at least two declared mechanical checks are actually re-run with recorded command and exit code; at least two findings are checked against their cited files by real reading; the verdict never substitutes an executor's self-report for evidence.

### Run close

The supervisor writes the run report at `.specify/teams/five-layer-alignment/runs/<UTC-timestamp>-report.md` per the create-team report contract (including `## Verification` and `## Nested SDD Runs`), updates `.specify/teams/five-layer-alignment/items.jsonl`, and records the summary status line. Deliverables live only under `.specify/studies/five-layer-alignment/`; run intermediates stay in git-ignored `.specify/teams/.work/five-layer-alignment/`.

## Self-Improvement Contract

Subject: this persisted team definition; member executions are evidence. Observe: completed run reports and Post-Run Critique. Improve: follow `.specify/shared/workflow/self-improvement-workflow.md`; route through `improve-team`. Boundary: preserve team authority, verifier independence and the disposition-only charter. Verify: validate now and wait for a comparable later run before claiming improvement.
