---
name: create-skills
description: "从用户输入或对话历史创建新的 Spec Kit / Agent Skill（默认项目级，升格全局需显式操作）。当用户提到创建技能、新建 skill、添加技能时使用。"
skill_id: "<SKILL:.specify/skills/create-skills/SKILL.md>"
classification: external
---

# create-skills

> **Concurrency obligation（执行义务，按指针抵达）**: this skill is an execution body — before the first real action, run the one-shot assessment (class → carrier → partition), default to concurrent execution for two or more independent units, and when serial name a reason code and record the `requested` / `effective` / `effective_reason` reading. Authored text: `.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation; class table: `.specify/shared/declarations/facts/concurrency-class.yaml`; reason codes: `.specify/shared/declarations/facts/serial-reason.yaml`; reading fields: `.specify/shared/declarations/facts/effective-concurrency.yaml`. This body restates none of their rules.

## Goal

Create a high-quality Skill (for a Spec Kit project or any host application) from explicit user input or by distilling reusable workflows from the current conversation. The expected result is a well-structured `SKILL.md`.

## Workflow

### 0. Detect the runtime mode (Spec Kit project vs standalone)

Detect the runtime mode first — the rule below is self-contained; in a Spec Kit project the reference doc `.specify/shared/workflow/runtime-mode.md`, **when present**, carries the same rule (optional integration, never required):

- `${SKILL_WORKDIR}/.specify/` **exists** → **Spec Kit project mode**: run the full workflow below (scaffolding, identity finalization, agent propagation, engine-backed Feedback).
- `${SKILL_WORKDIR}/.specify/` **does not exist** → **standalone mode** (first-class, not a degraded path): the standalone adaptations are in [`./references/standalone-mode.md`](./references/standalone-mode.md) `## Standalone-mode adaptations`.

State the detected mode briefly in the final report.

### 1. Determine the creation source

**Case A — User provided explicit input**

Parse `skill name` and `description` from the user input:

- **skill name**: A concise command-like identifier matching the project script validator: letters, digits, hyphens (`-`), and underscores (`_`) only. A reference form is accepted — `/name`, `@name`, `skill:name` normalize to the bare name per `.specify/shared/definitions/skill-reference-definitions.md` (a new skill is **named**, not resolved).
- **description**: A capability summary plus trigger keyword list. Format: `This skill can <capability>. Use this when the user mentions [ "keyword1", "keyword2", ... ]`. **No-workflow-summary rule**: the description MUST NOT summarize the workflow steps or body content — an agent that sees a workflow summary in the description will skip loading the body and execute a degraded version. Capability + triggers only.

**Cross-SSOT collision check**: an absent skill at the detected root does not mean the name is free — scan the other locations that can own or load a Skill of that name; if the input is only a valid name and the Skill already exists at the detected mode's skills root, redirect to `improve-skills` rather than creating a duplicate. On a hit, report *entity location + who references it* and choose a documented path — MUST NOT create a second entity with the same name silently. Scan targets, decision table and the layered split's front-door / lower-layer authoring rules: [name-collision-and-layering.md](./references/name-collision-and-layering.md) §1 and §2.

**Case B — User provided no input (empty arguments)**

Distill a reusable Skill from the current conversation history, following [`./references/creation-playbook.md`](./references/creation-playbook.md) `## Case B — distill from the current conversation (no user input)`.

If the description is missing, derive it from the current conversation or ask one targeted clarification question.

### 2. Determine SKILL_HOME and metadata

- **skill name** determines `SKILL_HOME`. Example: `name = "testing"` → `SKILL_HOME = <skills-root>/testing/` (root resolved per Step 0: `.specify/skills/` in a Spec Kit project; the project `skills/` root or the host skills directory otherwise).
- **Skill level (project vs global) — new Skills are project-level by default**: every Skill carries one level attribute. A newly created Skill is **project-level** and lands in the current project's skills root resolved below. **Global-level is never the default**: making a Skill globally available (moving it into a global skills library, or wiring it through a host-level load directory such as `$HOME/*`) is a separate, explicit **promotion** performed only when the user asks for it — never as part of creation. Record the level in the completion report.
- **description** must include keywords and trigger scenarios; avoid vague descriptions.
- **Statefulness**: judge per `.specify/shared/definitions/stateful-skill-definitions.md`; record optional `stateful` (absent = stateless).
- **Both layers before any write**: read the policy items this creation needs (where the new skill's runtime inputs come from, where its outputs land), then judge them with the owner's read-judge-stop check (§ Consumption Contract of `.specify/shared/definitions/mechanism-policy-definitions.md`), and stop on any item that has no value or two readings. A policy item the user did not state is **missing**, not a default to be invented. This check runs **before** the writability touch-test below and before the first file of § 3 — the touch-test writes a probe file, so a stop leaves no half product behind. **Policy missing** vs **environment error** are different wordings with different follow-ups (the user never said which one / the user named it but the path cannot be read): never report one as the other. A new skill is **named**, never resolved from a reference form — the naming grammar belongs to the skill-reference owner cited in § 1 and is not restated here.
- **Writability pre-flight (fail fast)**: before drafting any content, touch-test the parent directory of `SKILL_HOME` (e.g. `mkdir -p "$SKILL_HOME" && touch "$SKILL_HOME/.wtest"`). **Do not delete the probe file** — on hosts enforcing file protection, `rm` can trip `SAFE_DELETE_REQUIRED` and the cleanup becomes the failure; later probes overwrite it in place. Report an unwritable target up front instead of discovering it at the first write; the ownership causes and the `sudo chown` remedy are in [`./references/standalone-mode.md`](./references/standalone-mode.md) `## Host-directory ownership`.

Storage location options (`SKILL_HOME`) — the root is an **input resolved per Step 0**, never a hard dependency. All options below are project-level roots (the default level); a global-level target requires the explicit promotion step above:
- `.specify/skills/<name>/` — project-level primary **in Spec Kit project mode** (optional integration; when present it is the natural root for a Spec Kit project; when the project declares a dedicated bucket for create-skills outputs, e.g. `.specify/skills/customized/<name>/`, use that bucket)
- project `skills/<name>/` — the generic project-level root (framework-source or standalone code projects)
- host skills directory `<skills-dir>/<name>/` — standalone mode (the directory the host agent application loads skills from)
- `.github/skills/<name>/` — compatibility entry (symlink, not primary)
- `${HOME}/.copilot/skills/<name>/` — personal-level

When authoring the new Skill, follow the canonical `${SKILL_HOME}` / `${SKILL_WORKDIR}` path conventions:

- Use `${SKILL_HOME}/<relative-path>` for every Skill-owned resource reference (scripts, references, assets).
- Use `${SKILL_WORKDIR}/<relative-path>` for every runtime/user-facing path the new Skill reads or writes (inputs in the user's project, outputs delivered to the user).

### 3. Structure the Skill

#### SKILL.md Specification

**Frontmatter** (minimum required):

```yaml
---
name: <name>
description: <capability + trigger keywords>
classification: <external|internal>
---
```

- `classification` is **required** and closed: `external` (human-facing) or `internal`
  (machine-facing). The values' meaning, the closed vocabulary and the equivalence are owned by
  `.specify/shared/definitions/surface-interface-definitions.md` (runtime path
  `.specify/shared/definitions/surface-interface-definitions.md`); reference it, do not
  restate it. A Skill whose `classification` is missing or invalid is **non-conformant**
  and MUST fail validation — the read-only checker
  `.specify/scripts/python/surface-interface-check.py` names it as a `missing-classification` or
  `invalid-classification` finding.

Resource directory layout, the progressive-disclosure ladder, the content NOT to include, the degrees of freedom and the optional frontmatter fields with their `/`-menu behavior: [`./references/skill-anatomy.md`](./references/skill-anatomy.md).

**Body** — keep concise and actionable. Must include:
- Result goal
- Key steps (executable, checkable)
- Resource references (use relative paths: `./scripts/x.py`, `./references/details.md`)
- A `## Self-Improvement Contract` immediately before Feedback. In a Spec Kit project the form is owned by `.specify/shared/workflow/self-improvement-workflow.md` Create-Flow Integration (reference it, never copy its steps); standalone deployments carry an equivalent embedded contract.
- A `## Feedback` section as the final workflow section (mandatory) — the runtime-mode gate, the skill reference form for Spec Kit project mode and the self-contained standalone variant are specified in [`./references/skill-anatomy.md`](./references/skill-anatomy.md) `## Feedback Section`; a Skill lacking the section is **non-conformant** and MUST fail validation.
- Stateful per Step 2: one `## State Declaration` + the owner page's standalone state-sync block (owner: `.specify/shared/definitions/stateful-skill-definitions.md`); stateless carries neither.
- Delegation (optional): judge whether the new Skill delegates a bounded task to another skill; when it does, register the optional `## Delegation Declaration` section in the same `SKILL.md` body per `.specify/shared/definitions/skill-delegation-definitions.md` (absent = no delegation; the owner page owns the declaration grammar, forms and dynamic-trigger rules).

**Size control**: Keep `SKILL.md` under 500 lines. Move large details into `./references/`.

### 4. Incrementally clarify details

Ask **only one question per round**, waiting for user response — the question priorities and the iterate-until exit criteria are in [`./references/creation-playbook.md`](./references/creation-playbook.md) `## Incremental clarification (Step 4)`.

### 5. Finalize the Skill Identity (no registration)

There is no registry file in any mode — discoverability is guaranteed by the directory plus valid frontmatter, so do not write any registry row anywhere.

Finalize the identity inside `SKILL.md` itself:

- **skill_id**: `<SKILL:<resolved-path>/SKILL.md>` — Spec Kit installs record `.specify/skills/<name>/SKILL.md`; other roots record their own resolved path.
- **Canonical Path**: the same resolved path.

### 6. Validate the Skill

Run quality checks before reporting completion. The metadata / frontmatter, body, resource, discoverability, size, unrelated-file and self-improvement checks are owned by [the quality checklist](./references/skill-creation-quality-checklist.md) — the full validation workflow. Minimum checks:

- [ ] Feedback: the `## Feedback` section required by § 3 is present as the final workflow section, beginning with the runtime-mode gate
- [ ] Topology & links (host skill-topology registry or several agent load directories): the four integrity checks are [name-collision-and-layering.md](./references/name-collision-and-layering.md) §3
- [ ] Standalone mode only: format is consistent with sibling skills in the host directory, and no `.specify/**` path is referenced
- [ ] Spec Kit project mode: **run the existing skill-conformance contract suite** (`bash .specify/scripts/bash/run-tests.sh tests/contract/ -q -k "skill or runtime_mode"`) before reporting completion — new skills are subject to ALL pre-existing conformance contracts (runtime-mode gate, feedback-section shape); a later full-suite regression is the wrong place to discover a miss. **Fallback**: if the project has no `tests/` or `tests/contract/` directory, the suite is not applicable — verify conformance via the manual checklist items above (frontmatter / Feedback section / registry / size) and state "contract suite not applicable" explicitly in the completion report; do not spin on the missing suite or report it as a failure
- [ ] Spec Kit project mode: **attribute every red before reporting it** — when that suite is red, re-run it with `--tb=line` (`bash .specify/scripts/bash/run-tests.sh tests/contract/ --tb=line -k "skill or runtime_mode"`) and read, per failing assertion, **which skill it names**; then split the failures into **pre-existing debt** (skills this run never touched — an unsynced `.specify/skills/**` mirror is the common case) and **this new Skill's regression**. Quote the attribution command and that split in the completion report. A bare pass/fail count attributes nothing: while several skills of one family are edited in parallel, an unattributed red cannot be routed back to its author
- [ ] Statefulness: carriers agree with Step 2 (owner: `.specify/shared/definitions/stateful-skill-definitions.md`).
- [ ] **Mechanism / policy separation**: for each added line, answer the boundary test — does the skill body or `references/` hard-code an environment path, a user directory name or a default output location (policy written into the mechanism), or does reusable logic (a rule, a step order, a branch) live in the run-environment notes instead (mechanism left in the policy side)? Continue to judge the other side after a hit; on a hit name the file and the line or quoted sentence, and refuse to report completion until it is corrected. Judgement method: [mechanism-policy-check.md](./references/mechanism-policy-check.md); criteria owner: `.specify/shared/definitions/mechanism-policy-definitions.md` § Misplacement Symptoms

### 6.5 Pressure Test (RED-GREEN)

Apply the method in [pressure-testing.md](./references/pressure-testing.md) before registering a **discipline/workflow skill** (one that constrains agent behavior): its pre-dispatch rule, the RED / GREEN / REFACTOR arms, the pure-utility-skill substitution and the user waiver are owned there and are not restated here. Record which case applied in the completion report either way.

### 7. Propagate the Skill to built-in agents

Applies only when creating a **new** Skill **in Spec Kit project mode** — in standalone mode skip this step (no built-in role agents exist); the wiring goal, the Skill Enablement convention and the procedure are in [`./references/agent-propagation.md`](./references/agent-propagation.md).

**Before the first edit of § 7 and of § 8**, re-run the owner's read-judge-stop check over this creation's policy items — read them, judge each one, stop on any that are unstaked (§ Consumption Contract of `.specify/shared/definitions/mechanism-policy-definitions.md`). Both steps write (agent definitions here, the report there), so a missing policy stops here first with no file touched and no half-written report; a policy that is named but unreadable is the **environment error** class and reports that value, never the **policy missing** class.

1. **Guard**: skip if the new Skill is non-declarable (reference-only/meta: `create-agent`, `improve-agent`, `create-skills`, `improve-skills`, `create-team`, `improve-team`, `create-tools`, `improve-tools`). Normal user-created Skills proceed.
2. **Analyze, match, propose then apply — and the invariants**: role judgement against the seven built-in role agents, the match and no-match branches, the `| Agent | Skill | When to use |` confirmation, the two-file edit per matched agent and the invariants are in [`./references/agent-propagation.md`](./references/agent-propagation.md) `## Analyze, match, propose then apply`.

### 8. Report completion

Before writing the report, re-read this creation's policy items and judge them once more — the same read-judge-stop check, § Consumption Contract of `.specify/shared/definitions/mechanism-policy-definitions.md`. A policy item that turned out missing during Step 6 stops here rather than being reported as a completed creation, so a stop leaves no half-written report behind. Keep the two classes apart: **policy missing** (Step 6 never settled the item) versus **environment error** (an item was named but its value could not be read) — never report one as the other.

Summarize: the items are listed in [`./references/creation-playbook.md`](./references/creation-playbook.md) `## Completion report content (Step 8)`.

- Statefulness decision per `.specify/shared/definitions/stateful-skill-definitions.md`.

### 9. Report the feedback-driven changes

- Summarize the driving evidence, list changed files and the behavior expected to improve, and note unresolved feedback that needs another real execution to validate.

## Design Principles

- **Pinning methodology**: `.specify/shared/definitions/pinning-definitions.md`.

### Manage Degrees of Freedom

- **High / medium / low freedom** — the three tiers and the operations each fits: [`./references/skill-anatomy.md`](./references/skill-anatomy.md) `## Degrees of Freedom`.
- **Implement landing point**: which directory the new Skill lands in, and where its runtime inputs and outputs come from, are policy inputs the caller supplies. Ask for a landing point and offer the ready options; never bake one into the Skill's mechanism (§ Consumption Contract of `.specify/shared/definitions/mechanism-policy-definitions.md`).

### Anti-Patterns

The anti-pattern catalogue and the description rules behind it are owned by [the quality checklist](./references/skill-creation-quality-checklist.md) `## Anti-Pattern Prevention` and `## Metadata & Frontmatter` — consult them, do not restate them here.

## Self-Improvement Integration

A created Skill is an Execution Subject; the contract's placement is required by § 3 (Body) and its content is owned by the [quality checklist](./references/skill-creation-quality-checklist.md) `## Self-Improvement` and `.specify/shared/workflow/self-improvement-workflow.md` — do not copy their definitions into the generated Skill.


## Default Response
- `no_args` (session-or-status-summary): 以自然语言给出「This skill can create new Spec Kit Skills from user input or conversation history.」的当前状态或可执行结果摘要；没有可汇总内容时如实说明；不打印 usage 矩阵。
- `unclear_input` (one-clarifying-question): 只提出一个能区分意图的具体问题（目标或范围二选一），不猜测执行；回答后按本技能声明的入口继续。
- `unattended` (honest-stop): 无人值守时如实说明缺少的输入与已完成范围后停止，不阻塞等待、不代为回答。

## Wrap-up

<!-- AUTO-GENERATED by probe-utils.py --action compile-embeds — truth source: .specify/shared/definitions/probe-definitions.md (## Handler / ## HandlerBinding) — fingerprint: 92309d9f2697 — do not edit; edit the registry, then recompile -->

**Runtime-mode gate.** If `${SKILL_WORKDIR}/.specify/` does not exist, this skill is running in standalone mode (a non–Spec Kit deployment, e.g. a global agent skills directory) — skip this entire Wrap-up step: no engine call, no feedback entry.

1. Run Determination — `python3 .specify/scripts/python/run-determination.py --action determine --unit-id "skill:create-skills" --unit-type skill --run-id <RUN_ID> --complexity <COMPLEXITY>`；source args when available: `--session-file <SESSION_FILE> --session-rows <SESSION_ROWS> --tool <TOOL> --proxy-paths <PROXY_PATHS> --token-note <TOKEN_NOTE> --elapsed-ms <ELAPSED_MS> --elapsed-note <ELAPSED_NOTE> --names-current <NAMES_CURRENT> --names-baseline <NAMES_BASELINE> --declared-check <DECLARED_CHECK> --green-check <GREEN_CHECK> --red-first-refs <RED_FIRST_REFS> --collected <COLLECTED> --prev-user-turn-class <PREV_USER_TURN_CLASS> --unresolved-red <UNRESOLVED_RED> --red-source <RED_SOURCE> --feature <FEATURE>`
   尖括号为本轮运行时值——代入后照抄执行(占位 = 参数名去 --、转下划线、全大写;渲染集 = 引擎 manifest required + source,身份对已带实值)
2. Exec Quant — `python3 .specify/scripts/python/exec-quant.py --action collect --unit-id "skill:create-skills" --unit-type skill`；source args when available: `--run-id <RUN_ID>`
3. Feedback Record — `python3 .specify/scripts/python/feedback-utils.py --action record --unit-id "skill:create-skills" --unit-type skill --run-id <RUN_ID> --review <REVIEW> --points <POINTS>`
4. Threshold Notice — `.specify/shared/workflow/feedback-step.md` § "Threshold prompt protocol (canonical semantics for step 6)"
5. Token Reflection — `.specify/shared/workflow/feedback-step.md` § "Reflection procedure (the embedded step points here)"
6. Closeout — `.specify/shared/workflow/artifact-commit-step.md` § "The `## Close-out` step"
7. State Sync Notice — `.specify/shared/definitions/stateful-skill-definitions.md` § "State-Sync Notice at Execution End"
