# Composite Skill Optimization（复合技能三层优化方法论）

> **Owner note**: this file owns the **built-in** methodology for optimizing a *composite
> workspace skill* (`*-workspace`): the detection predicate, the three-layer coordinate
> system (L1 semantics / L2 optimization / L3 execution), the per-layer optimization
> workflow, the overlay authoring rules, and the superagent↔subagent evaluation-correction
> orchestration. It is a **built-in default of improve-skills**, not a user-supplied
> direction: once a target is detected as composite, this workflow applies without the user
> having to describe it. Every existing contract (evidence engine, dispatch modes,
> concurrency obligation, settlement, pushdown, slimming, red lines, flywheel) is reached
> **by pointer and never restated** — when this file and an owner disagree, the owner wins.
>
> Empirical origin: the dingtalk-workspace three-layer refactor and its optimization loops
> (2026-12). The elements below are generalized from that real implementation; each layer's
> workflow is the procedure improve-skills runs on any composite target.

## Detection — 复合技能判据（步骤 2 调研消费）

Run this classification during Workflow step 2 (implementation research), **before** the
step-3 candidate freeze, so a composite-optimization candidate can be raised as a standing
candidate (same pattern as the self-optimization grant). A target is a **composite workspace
skill** when it shows the structural signature below — judge from the target's own files, not
from its name alone:

| Signal | Where to look | Meaning |
|--------|---------------|---------|
| A root `SKILL.md` that **routes** rather than executes | root body | the main agent understands intent and dispatches; it does not itself run the domain's business commands |
| A strategy/knowledge tier | `references/` sub-tree of recipes / pitfalls / error-codes / danger-ops | "how to do it better" knowledge, separate from command facts |
| An execution/command tier | `references/` sub-tree of per-product command references + an execution contract | "how to do it precisely" command facts, consumed by a worker |
| A dispatch + receipt contract | a worker-dispatch / worker-contract pair | superagent assembles a dynamic brief, subagent returns a structured receipt |
| Inheritance from official/base skills | a provenance / structure-matrix record | local overlay on top of upstream `*-` connector skills |

A skill with only some of these is **partially composite**: apply the layers that exist and
record the missing ones as gap candidates (evidence-gated, never fabricated). A single-file
skill with no dispatch contract is **not** composite — use the ordinary loop. Detection is a
classification, not a defect claim (HC5): record `composite=true/false/partial` with the
signals observed in the research note.

## The three layers — 坐标系定义与术语划界

The methodology's **L1 / L2 / L3 are layers of skill content and responsibility**, not agent
nesting and not the progressive-loading ladder. Three coordinate systems must be kept
distinct (a frequent confusion):

| Coordinate system | What its levels mean | Owner |
|---|---|---|
| **This methodology: L1 / L2 / L3** | L1 = semantics & routing (what to do); L2 = optimization knowledge (how to do it better); L3 = precise execution (how to do it) | this file |
| Progressive loading L0–L3 | frontmatter / body / references / scripts disclosure tiers of a *single* skill | [`./skill-slimming-principles.md`](./skill-slimming-principles.md), [`./pushdown-optimization.md`](./pushdown-optimization.md) |
| Agent taxonomy / dispatch depth | Agent Template → Instance → Execution; superagent/subagent are *relative roles on a dispatch edge*, chain depth 2 | `.specify/shared/definitions/agent-definitions.md`, `subagent-definitions.md` § Dispatch-Time Governance Obligation |

**The three layers (content/responsibility):**

- **L1 — 语义理解层 (semantics).** Faces the user. Accurately understands the user's intent
  *and the semantics carried by context*, including the user's follow-up input after an
  execution. Carries: the semantic card, the intent/disambiguation guide, the domain routing
  table, the dispatch/acceptance/close-out flow. The main agent (superagent) lives here and
  **does not execute domain business commands**.
- **L2 — 优化层 (optimization).** Solves "how to do it better". Carries **positive best
  practices** and **negative pitfalls** (plus error-codes / danger-ops / capability-limits),
  a semantic/symptom **hit-index** that selects them, and the **dispatch contract**. This is
  where the superagent↔subagent evaluation-correction loop is orchestrated.
- **L3 — 精确执行层 (execution).** Runs the concrete actions, usually inside a subagent with
  a **clean context**. Little improvisation: follow the brief efficiently and precisely.
  Carries per-product command facts (parameters + return-value handling), the execution
  contract, and delegation boundaries to more specialized skills.

**Layer attribution rule** (where an observation lands): a misread intent / wrong route /
missed follow-up → L1; a "could have done better" method choice or a non-error trap → L2; a
wrong flag / parameter / return-value handling / fabricated command → L3. When an observation
spans layers, fix the **highest** layer that caused it (a wrong route is an L1 defect even if
it surfaces as an L3 command error).

## L1 optimization workflow — 语义层

Goal: make the skill's understanding match the user's **real** expectation, mined from history
rather than assumed.

1. **Collect invocation history.** Reuse the evidence engine — do not build a second collector:
   `.specify/shared/workflow/evidence-step.md` Step A/B with `evidence-utils.py --action
   collect --target skill:<workspace-name> --lanes all` (the session lane already covers the
   qoder/qwenworkcn session stores). Standalone deployments without the engine fall back to the
   execution-window evidence per [`./loop-playbook.md`](./loop-playbook.md) `## Step 3`.
2. **Extract the user's second input.** The turn *after* an execution carries the truest
   feedback (right/wrong, good/bad). The session lane already preserves it:
   `candidates[].request.followUp` (the last user turn of an episode) and
   `result.userCorrectionObserved` / the `user-correction` learning signal
   (`.specify/scripts/js/better-harness/session-analysis/episode-facts.mjs`). The institutional
   settle point is `run-determination.py`'s satisfaction axis (`--prev-user-turn-class`:
   `continuation_negative → rejected`, `continuation_non_negative → accepted`). **Do not**
   read the aggregate `workTrace.userCorrections` count as a signal source — it is a known
   producer/consumer drift (the Node producer never emits that key); use `followUp` /
   `userCorrectionObserved` instead.
3. **Aggregate into a real expectation, then diff.** Summarize history + follow-up feedback
   into the L1 expected behavior (what the user actually wanted, what they corrected), compare
   against the current semantic card / intent guide / routing table, and form the optimization
   candidates. Freeze them with the rest of the step-3 list.
4. **Implement at L1.** Repeated user corrections become **explicit decision branches**
   (intent → correct route), per [`./skill-quality-checklist.md`](./skill-quality-checklist.md);
   the semantic card keeps four slots — goal / object-and-scope / prohibitions / verifiable
   acceptance conditions (exit code 0 is not acceptance). Follow-up input is part of the current
   intent: update the card before re-dispatch; prohibitions take priority; never silently inherit
   a prior consent.

## L2 optimization workflow — 优化层

Goal: encode "how to do it better" as positive best practices + negative pitfalls, and run the
superagent↔subagent loop that applies them.

1. **Reuse the L1 history** (same evidence run; do not re-collect).
2. **Split feedback by polarity.** From the user's corrections / optimization suggestions:
   - **positive** (a method that worked, a better route) → land in **best practices**;
   - **negative** (a trap, a wrong method, a non-error failure) → land in **pitfalls**.
   The polarity判据 is the existing misuse-vs-pitfall gate — reuse it, do not restate:
   [`./loop-playbook.md`](./loop-playbook.md) `## Step 4` § Misuse-vs-pitfall reflection gate
   (expected-behavior-under-misuse → fix method-selection instructions = positive branch;
   genuine trap → pitfall with symptom/scope/workaround). Paired before/after prose follows
   [`./hardening-examples.md`](./hardening-examples.md); constraint-non-compliance is a
   *placement* problem per [`./constraint-placement.md`](./constraint-placement.md).
3. **Load the right knowledge per execution.** After the semantic card is fixed, a
   **hit-index** (semantic signal / symptom → positive recipe + negative pitfall/error/danger
   pointers + one-line hit rationale) selects what to inject. The brief carries **pointers, not
   full bodies**; semantics first, symptoms second.
4. **Dynamic-context subagent + superagent evaluation-correction** — the core execution
   structure; see § Execution structure and § Evaluation & correction below.

**Knowledge taxonomy** (the L2 asset classes a composite target should carry): positive
`best_practices/` recipes · negative `pitfalls` (non-error traps) · `error-codes` (error
recovery) · `danger-ops` (the single authoritative danger list) · `capability-limits`. A
structure matrix registers per-domain completeness and a gap backlog; missing experience-layer
content is filled only with execution evidence, never invented from generic best practice.

## L3 optimization workflow — 精确执行层

Goal: make the concrete actions precise — correct parameters and return-value handling — with
clean-context execution and honest delegation.

1. **Reference the official同类 skills.** Read the upstream connector skills as the
   command-surface baseline (for dingtalk-workspace: `ls -ld ~/.qwenworkcn/skills/dingtalk-*`).
   Their runtime-contract block, schema-discovery ladder, result semantics
   (`complete/hasMore/stopReason/failures`) and intent→entry→boundary route table are the
   comparison source. This is the **overlay** relationship — see § Overlay authoring rules.
2. **Complete and correct the CLI surface.** Fix the underlying command parameters and
   return-value handling against the **real** surface: parameters and return facts come from
   `schema` / real returns / precise leaf `--help`, never from memory (HC6). Unlisted flags are
   verified, not guessed; IDs/URLs/fields come from real returns.
3. **Delegate to more specialized skills where required.** Capabilities beyond this skill's
   command surface are delegated, not improvised: web automation → `profiles-browsers`,
   diagram rendering → `draw-diagram` (verify each delegate's real surface before documenting
   the path, HC6). L3 stores only site-selection knowledge / delegation rationale, not the
   execution implementation; a capability gap is never fabricated into a domain command, and a
   genuinely absent dimension is not "delegated away" into a virtual query.

## Execution structure — superagent 编排·评估·修正 + subagent 干净上下文执行

The composite execution structure is a **dispatch edge**, not a new agent layer. The
superagent (L1/L2, the main agent) assembles a dynamic brief and dispatches a subagent (L3)
that executes in a clean context; the superagent then evaluates the receipt and corrects.
All mechanics are owned by the shared contracts — reached by pointer:

| Concern | Owner (pointer, never restate) |
|---|---|
| superagent/subagent are relative roles on a dispatch edge (not a fourth layer) | `.specify/shared/definitions/superagent-definitions.md` § The Relative Role |
| dispatch payload + receipt protocol (ANOMALY line, concurrency triple) | `superagent-definitions.md` § The super↔sub Protocol |
| clean-context carrier choice: native = single delegation only; virtual = no isolation; external = the only concurrency carrier | `subagent-definitions.md` § Three Execution Modes / § Mode Selection |
| concurrency obligation + `requested/effective/effective_reason` reading | `subagent-definitions.md` § The Concurrency Obligation |
| child loads the target project's harness (three-piece, missing any → refuse) | `subagent-definitions.md` § Workdir Harness Duty |
| external dispatch observability (triplet, stream-json) | `subagent-definitions.md` § External Dispatch Visibility Contract |
| fast-fail injection at dispatch | `subagent-definitions.md` § Dispatch-Time Governance Obligation → `.specify/shared/guidelines/fast-fail.md` § 子代理派发注入 |
| communication channel (protocol/stdio closed set) | `superagent-definitions.md` § Communication Channel |

**Dynamic brief assembly (the L2 dispatch contract).** The brief injects, as pointers plus
only the user's explicit constraints verbatim: the semantic card (goal / object-and-scope /
prohibitions / acceptance conditions), the task and domain, the L2 hit (positive recipe +
negative pitfall/error/danger pointers + one-line rationale), the L3 command pointers, known
real inputs (IDs/URLs/prior outputs — never fabricated), constraints, confirmation state,
execution identity (parent_task_id / attempt_id / dispatch_mode), write-state & idempotency
key, and output landing. Pointer-not-body is the rule; cross-step handoff passes the prior
receipt's real IDs/URLs forward; danger confirmation is前置 by the superagent.

**Structured receipt (the L3 execution contract).** The subagent returns: a five-value status
(complete / partial / blocked / pending-confirmation / failed); per-acceptance-condition
evidence (the worker reports observations, it does not self-certify completion); write-state /
idempotency / per-side-effect ledger (`unknown` is neither success nor replayable); domain
mismatch; a line-initial `ANOMALY:` list (or an explicit "no anomaly"); the `harness=` receipt;
and the concurrency triple. Write-after-readback verifies truth — exit code 0 alone is never
success.

## Evaluation & correction — 结算与修正循环

"Superagent evaluates the subagent" is **settlement**, owned by
`superagent-definitions.md` § Termination (`completed` requires independent verification; the
parent settles before it reports; `role-edge-check.py --action settle` is the judgement
surface). "Correction" is **retry as a new attempt with a new label**, owned by
`superagent-definitions.md` § Reactions — never a silent in-place fix.

The composite acceptance rubric (order matters; failing any rule bars a "complete" claim):

1. **Completeness** — receipt fields, `harness`, and the explicit anomaly line all present;
   missing fields are not consumed and not filled in by the parent; unknown write-state →
   read back first.
2. **Acceptance mapping** — every acceptance condition has `pass/fail/unverified` with real
   evidence; `complete` iff all `pass`; never pass on exit code alone.
3. **Intent preservation** — object, scope, prohibitions match the current user semantics; no
   out-of-domain or extra writes.
4. **Write safety & idempotency** writes carry before/after state, per-side-effect ledger and
   readback; `unknown` is not success and not replayed.
5. **Anomaly & correction** — anomalies are surfaced honestly; **bounded correction**: at most
   one corrective re-dispatch (total dispatch ≤ 2) for the **same intent and same idempotency
   key**, new `attempt_id`, prior artifacts preserved.

**Bounded-correction boundary**: a corrective re-dispatch is allowed only when the receipt
evidence locates the fix, the user goal/confirmation scope is unchanged, and no new
unconfirmed side effect is added; the new brief carries the old receipt, the unmet acceptance
items, and the committed state. Goal/scope change, new write permission, unconfirmable
write-state, a recurring同类 anomaly, or a first correction that still fails acceptance →
**user adjudication**, never infinite retry. The worker's own retry budget and the
superagent's re-dispatch budget are **separate layers and do not stack** to relax writes.

## Overlay authoring rules — overlay 编写规则

**Overlay** (this methodology's term; no prior owner defines it) = the local optimization layer
a composite skill builds **on top of** official/base connector skills. Its substance is
*inheritance + correction*, observed in dingtalk-workspace's merge-provenance mechanism:

- **Official source is the baseline and comparison source.** Freeze the upstream command-surface
  facts (baseline tokens + a per-capability inheritance walk + a mechanical re-check script) so
  coverage is re-checkable, not a name-level claim. The upstream entity and its wiring are
  **deliberately left intact** — the overlay never edits the base.
- **Local experience is an evidence-dated increment.** Pitfalls / best practices are added with
  dated real-execution evidence; a stale limitation **falsified by the current command surface
  is not inherited**. Mechanical green proves frozen tokens and capability landing only —
  end-to-end behavior is covered by line-by-line verification and read-only help, never asserted
  from the green alone.
- **The overlay obeys the same content discipline.** Overlay knowledge is subject to HC4
  (detail lands in references/scripts), the pushdown pass
  ([`./pushdown-optimization.md`](./pushdown-optimization.md)) and the slimming taxonomy
  ([`./skill-slimming-principles.md`](./skill-slimming-principles.md)); a structure matrix
  registers completeness and a gap backlog filled only with evidence.
- **Layer summaries are controlled, not a second source of truth.** Each layer's in-place
  summary is self-consistent but subordinate to the authoritative layer; on conflict the
  authority wins, and editing the authority requires syncing the summaries (the consistency
  sweep in [`./loop-playbook.md`](./loop-playbook.md) `## Step 7`).

## Boundaries — 与既有机制的划界

- **vs self-optimization flywheel** ([`./self-optimization-grant.md`](./self-optimization-grant.md)):
  the flywheel is the *target skill's* runtime capability to learn **between** two of its own
  runs; this methodology is the *improve-skills loop's* execution structure for optimizing a
  composite target **within** one improvement loop. Different objects — do not conflate. The
  grant decision (grant/repair/not-applicable) is still made per the flywheel owner.
- **vs Self-Improvement routing** (`.specify/shared/workflow/self-improvement-workflow.md`):
  origin=`self` and the assisted-improver identity are owned there; this file adds the composite
  execution structure only.
- **vs the ordinary loop**: a non-composite target uses the standard Workflow without this
  methodology; detection is the switch.
- **Outcome discipline**: improvement effects are decided by the intervention ledger's next-run
  comparison (`.specify/shared/workflow/evidence-step.md` Step E); until then `outcome=pending`,
  never "improved" (HC9). Safety contracts may only tighten or supplement, never relax through a
  retrospective.
