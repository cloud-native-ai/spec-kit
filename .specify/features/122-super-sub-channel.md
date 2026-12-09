# Feature Detail: Super↔Sub Communication Channel（协议优先 + stdio 回退）

**Feature ID**: 122
**Name**: Super↔Sub Communication Channel（协议优先 + stdio 回退）
**Description**: 在 023 / 060 / 061 / 095 / 104 之上强化 super agent ↔ subagent 的通信通道：定义通道概念与封闭分类（协议通道 / stdio 通道）并给出唯一 owner，规定派发前的确定性零副作用能力探测，落实「支持协议则优先协议、不支持则回退 stdout/stderr」的判定链与具名回退记录，并要求两条通道下完成判定、结算语义、载体证据、上行五要素与四类消息保持同一语义；零新增机制（不引入常驻服务、守护进程、调度器、第二 registry、第二状态面或集成队列），新载体只以修订 `shared/definitions/superagent-definitions.md` 的方式落地。
**Status**: Draft
**Created**: 2026-12-09
**Last Updated**: 2026-12-09（clarify：Mode A 保留新建 Feature 122 + 5 条自行裁决；状态保持 `Draft`）

## Overview

Standalone Feature registered at the requirements stage of line `122-super-sub-channel` (2026-12-09, per the dispatch brief's fixed identity: spec directory, branch and registry row all named `122-super-sub-channel`). Motivation: the framework's super↔sub communication today has exactly one shape — the parent hands a prompt through stdin to an independent child process (`qodercli` fork carrier or a heterogeneous agent's own CLI subprocess), the child's stdout/stderr land as logs, completion is judged by "the last non-empty log line equals the stage sentinel" plus the exit record, and the structured return fields are held in place by prompt discipline rather than by any channel-level contract. That channel is simple and efficient, but its limits are measured: the sentinel is a last-line literal comparison; the parse surface for structured fields is free text, so missing, wrong or truncated fields are invisible at the channel layer; the parent cannot know before dispatch whether the child supports any structured channel and can only fall back after a failure; anomaly lines, progress and results share one byte stream with no channel-level message-class guarantee.

This feature adds a **channel dimension** on top of that existing channel: the channel concept and its closed classification, a deterministic pre-dispatch capability probe, the "protocol first, stdio fallback" decision chain with a named fallback record, and the requirement that completion judgement, settlement semantics, carrier evidence, the five-element uplink and the four message classes mean the same thing on both channels. Protocol selection itself and all protocol facts stay out of this stage and land in the plan stage's `research.md`.

## Latest Review

No review yet — this feature is at the clarify stage. **Binding resolved (2026-12-09, `/speckit.clarify` Mode A)**: the reuse-first rescan over candidates `095` / `019` / `060` / `061` / `023-agent-framework-redesign` / `104-agents-run` ruled **keep the new Feature 122** — no candidate has "super↔sub communication channel" as its scope; `095`'s only absorbed sibling (`106`) refined its own owner page's settlement contract without adding an owner page or a mechanism, while this feature needs an owner-page decision, a pre-dispatch probe surface and possibly a § Zero Second Mechanism amendment; `095` is also one step from terminal `Sealed`. Full scan readings and rationale live in `.specify/specs/122-super-sub-channel/requirements.md` § Related Feature / § Clarifications. Pending duty outside this line's write territory: the reverse cross-reference in `095` / `019` detail files.

## Key Changes

1. Requirements artifact landed: `.specify/specs/122-super-sub-channel/requirements.md` — 31 FR / 13 SC / 8 assumptions / 7 research questions; Flow Class `execution`.
2. Channel concept, closed classification and single-owner rule established as requirements (FR-001…FR-007), with the new-carrier landing rule bound to the existing owner page rather than a parallel table.
3. Pre-dispatch capability probe specified as deterministic, reproducible and side-effect-free, with named failure readings and conservative fallback (FR-008…FR-012).
4. Protocol-first / stdio-fallback decision chain with a named, recorded degradation and zero silent fallback (FR-013…FR-019).
5. Zero-new-machinery, carrier-evidence, concurrency-safety, script-interface, directory-governance and grounded-naming obligations carried as requirements (FR-020…FR-025), plus two-hats, migration compatibility and scope limits (FR-026…FR-031).
6. Clarify (Mode A, 2026-12-09): five self-adjudicated clarifications integrated — channel classification / selection-rule owner ratified as in-place extension of `shared/definitions/superagent-definitions.md` (no parallel page); the channel governs only the structured-return and message-class carrier while the sentinel + exit-record completion path stays present and unchanged on both channels (forms that would remove it are not adoptable); a 「支持」 reading comes only from the deterministic probe, with existing owner-declared capability facts usable as probe input only; new functional scripts stay admissible under FR-023 and dispatch-scoped ephemeral processes/sockets are admissible for the channel but never for the probe; terminology normalized to 「通信通道（Communication Channel）」 to avoid collision with the glossary's 「反馈通道」. Zero FR/SC added, removed or renumbered (31 / 13 unchanged).

## Planned Delivery

*Not yet available — the plan stage has not run; this section is filled once `plan.md` exists.*

## Implementation Notes

- Two Hats: every change intended for downstream projects lands in framework sources (`shared/`, `skills/`, `scripts/`, `templates/`); `.specify/` copies are generated mirrors reached through publish → install → `specify init` (FR-026).
- Existing judgement discipline is untouched: sentinel literal and last-non-empty-line rule, watcher verdict table and exit codes, stage deadline, stall handling, settlement value domain and confirmation gates all stay as they are (FR-015, FR-028).
- A new return carrier is landed only by revising `shared/definitions/superagent-definitions.md` § Carrier Evidence and § Termination together with its judgement engine's contract tests; no second carrier table or settlement copy anywhere (FR-005, FR-006).
- The protocol channel must not become a second judgement: settlement values, per-value positive evidence, reactions and violation kinds stay with their existing owner and engine (FR-016).
- Protocol selection, protocol facts and the capability-probe mechanism are plan-stage research, not requirements-stage conclusions (FR-030).

## Future Evolution Suggestions

- After the first real line runs on both channels, measure whether the probe's cost justifies any reuse of the existing CLI capability facts — no new scoring or blocking surface.
- Consider whether other host agent CLIs gain protocol surfaces later; today the feature records facts only and makes no adaptation commitment (FR-029).

## Related Files

- `.specify/specs/122-super-sub-channel/requirements.md` — this feature's spec (31 FR / 13 SC; Flow Class `execution`)
- `.specify/specs/122-super-sub-channel/test-evidence/requirements-validator.txt` — requirements validator transcript (status ok, 0 error / 0 warning)
- `.specify/specs/122-super-sub-channel/test-evidence/flow-class-lookup.txt` — flow-class lookup reading (`flow_class=execution`, `flow_type=-`, `source=declaration`)
- `.specify/specs/122-super-sub-channel/test-evidence/requirements.jsonl` — E3 `stage-status` row (`not-run-docs-only`)
- `.specify/specs/122-super-sub-channel/test-evidence/clarify-gates.txt` — clarify gate transcript (validate-requirements ok 0/0 with doc-order pass; pre-analyze `decision=pass`; append-only 7 → 12 rows)
- `.specify/specs/122-super-sub-channel/test-evidence/clarify.jsonl` — E3 `stage-status` row (`not-run-docs-only`)
- `.specify/shared/definitions/superagent-definitions.md` — owner of the super↔sub protocol, settlement contract and carrier evidence (referenced, not modified in this stage)
- `.specify/shared/definitions/subagent-definitions.md` — owner of the child side (execution modes, visibility contract, dispatch-time governance)
- `.specify/skills/sdd-loop-driver/references/watch-model.md` — owner of the verdict state machine, exit codes and deadline semantics (untouched)

## Status Tracking

| Date | Stage | Status | Note |
|------|-------|--------|------|
| 2026-12-09 | requirements | Draft | 31 FR / 13 SC / 8 assumptions / 7 research questions; validator ok 0 error / 0 warning (44 definition rows); flow-class lookup `execution` / `-` / `source=declaration`; E3 `not-run-docs-only`; Feature 122 row + this detail file registered per the dispatch brief; binding to be re-adjudicated at clarify |
| 2026-12-09 | clarify | Draft | Mode A：保留新建 Feature 122（候选 095 / 019 / 060 / 061 / 023-agent-framework-redesign / 104-agents-run 扫描读数与理由见 requirements § Related Feature）；5 条自行裁决写回 requirements（owner 页就地扩展 / 通道只管辖结构化回传载体 / 「支持」只来自探测 / 新增脚本与一次性进程边界 / 术语规范形）；零 FR·SC 增删改（31 / 13）；validate-requirements ok 0 error / 0 warning（343 行 / 44 definition rows，doc-order pass）；pre-analyze `--stage requirements` decision=pass errors=0 advisories=0；Clarifications append-only 7 → 12 行；E3 `not-run-docs-only`；clarify 无状态迁移权，状态保持 `Draft`；待办：095 / 019 详情文件的反向交叉引用（越出本线写域） |
