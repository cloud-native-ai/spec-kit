# Skill Delegation Definitions (技能委派定义)

This file is the **single source of truth** for **skill-to-skill delegation** (技能委派). It owns the definition and responsibility split, the adjacent-concept boundary table, the two closed delegation forms and their selection rule, the input/output contract boundary, the recursion and nesting rules, declaration semantics and dynamic triggering, the deterministic read-only validation rules, post-processing ownership, and the wiring surface. Every other document reaches this page by pointer and MUST NOT restate its closed sets, criteria or tables.

## What this page owns (本页拥有的事实组)

Owned fact groups:

1. Definition and responsibility (定义与责任)
2. Adjacent-concept boundary table (相邻概念边界表)
3. The two forms and the selection rule (两形态与选择判据)
4. Input/output contract boundary (输入/输出契约边界)
5. Recursion and nesting rules (递归/嵌套规则)
6. Declaration semantics and dynamic triggering (声明语义与动态触发)
7. Deterministic read-only validation rules (确定性只读检验规则)
8. Post-processing ownership (后处理归属)
9. Wiring surface (接线面)

### Non-owned facts and owner pointers (不拥有的事实与 owner 指针)

This page does not own the following facts. Each is owned by the cited document and reached by pointer; this page MUST NOT restate the cited closed sets or rules.

| Non-owned fact (不拥有的事实) | Owner pointer (owner 指针) |
|---|---|
| Command-surface → skill wiring and surface classification | `.specify/shared/definitions/surface-interface-definitions.md` § 7 |
| Superagent–subagent role model, seven-field downlink, uplink, Termination settlement and communication channel | `.specify/shared/definitions/superagent-definitions.md` |
| Subagent execution modes, concurrency obligation, workdir harness duty, dispatch-time governance | `.specify/shared/definitions/subagent-definitions.md` |
| Agent layer taxonomy (Template → Instance → Execution) | `.specify/shared/definitions/agent-definitions.md` |
| Skill reference syntax, accepted forms and normalization | `.specify/shared/definitions/skill-reference-definitions.md` |
| Stateful-skill state kinds and STATE-SYNC notice | `.specify/shared/definitions/stateful-skill-definitions.md` |
| Feedback step and the Nesting rule (four-unit precedent) | `.specify/shared/workflow/feedback-step.md` |
| Artifact commit and closeout step | `.specify/shared/workflow/artifact-commit-step.md` |
| Stage three-part skeleton and read-only wrap-up deferral (`WRAPUP-DEFERRED`) | `.specify/skills/sdd-loop-driver/references/stage-prompts.md` |
| Nested SDD invocation | `.specify/skills/sdd-loop-driver/references/nested-invocation.md` |
| Same-author detection delegation | `.specify/shared/workflow/objective-analysis-gate.md` |
| Pre-action structure-review reading records (distinct record class; owner read-only, not edited by this concept) | `.specify/shared/definitions/pre-action-structure-review-definitions.md` |
| User-facing output channel ownership (root executor only) | `.specify/shared/guidelines/user-facing-output.md` |
| Decision items, decision-block transfer and implementation | `.specify/shared/definitions/decision-definitions.md` |
| Mechanism policy and policy boundaries | `.specify/shared/definitions/mechanism-policy-definitions.md` |
| Fast-fail binary triage, anomaly line and escalation form | `.specify/shared/guidelines/fast-fail.md` |
| Confirmation-gate policy | `.specify/shared/guidelines/confirmation-gates.md` |
| Probe classes, probe object, handler and binding | `.specify/shared/definitions/probe-definitions.md` |

## Definition and responsibility (定义与责任)

**Skill-to-skill delegation** occurs when one currently executing skill (the **caller**, 调用者) hands a bounded responsibility to another skill (the **delegatee**, 被委派者) inside the caller's own `SKILL.md` workflow, the delegatee executes according to its own `SKILL.md`, and the result is returned to the caller. A call that does not have a running skill as caller and the target skill's `SKILL.md` as the delegatee's execution authority is not skill-to-skill delegation (see the boundary table below).

**Responsibility split (责任主体)**:

- The **caller** is responsible for the delegation decision, the input payload, result consumption, the aggregate return, and its own Wrap-up.
- The **delegatee** is responsible for its own execution, its outputs, and its own Wrap-up.
- Only the **root executor** owns user-visible output; the channel-ownership rules are owned by `.specify/shared/guidelines/user-facing-output.md` and reached by pointer.

## Adjacent-concept boundary table (相邻概念边界)

This table only draws the boundary; it MUST NOT alter the semantics of the cited owners.

| 概念 (Concept) | 是否技能委派 (Skill delegation?) | 可判定判据 (Decidable criterion) | 既有 owner 指针 (Owner pointer) |
|---|---|---|---|
| ① 命令模板经 `## Skill Delegation` / `## Delegation` 调用技能 | 否（命令→技能委派） | 调用方是命令模板、技能是命令的可执行体；命令保留入口与 Wrap-up 生命周期 | `.specify/shared/definitions/surface-interface-definitions.md` § 7（delegation, not registration）；`.specify/templates/commands/*.md` |
| ② superagent 派发 subagent 执行代理职责 | 否（角色边 / 派发） | 子执行体按 Agent Instance / Template 定义运行，不由某技能 `SKILL.md` 作为唯一任务权威 | `.specify/shared/definitions/superagent-definitions.md`；`.specify/shared/definitions/subagent-definitions.md` |
| ③ `isolated-subagent` 形态调用目标技能 | 是 | 调用者是运行中技能；子执行体以目标技能 `SKILL.md` 为唯一有界任务权威；形成一条角色边 | 本 owner（this owner page）+ `.specify/shared/definitions/superagent-definitions.md` |
| ④ `inline-session` 形态直接调用目标技能 | 是 | 调用者是运行中技能；同一 agent / session 同步执行目标技能 `SKILL.md`；无派发边；须具名封闭理由码 | 本 owner（this owner page） |
| ⑤ 技能正文引用另一技能路径作为阅读材料 | 否（文档引用 / reading reference） | 仅引用路径获取规则或参考，不触发被引用技能按自身 `SKILL.md` 执行 | 被引用技能 `SKILL.md` |
| ⑥ 团队 / 代理席位派发（team seat、`run-agent` 的派发动作） | 否（团队或代理执行编排；但运行中技能调用 `run-agent` 技能工作流本身属技能→技能委派并须声明） | 派发对象是席位 / 代理执行（角色边），委派语义与声明规则不适用于该派发动作；运行中技能调用 `run-agent` 的 `SKILL.md` 工作流构成技能→技能委派边，须在调用者声明中列出 `run-agent` | `.specify/shared/definitions/agent-definitions.md`；`create-team`；`run-agent` |
| ⑦ 技能间软交接（soft handoff） | 否（交接 handoff） | 交出方自身阶段职责已完成或暂停，把对象 / 剩余流程交给接收技能作为新主办方；不组装委派输入载荷，不持有结构化回传契约 | 被交接技能 `SKILL.md`；`.specify/skills/sdd-project-setup/references/setup-recipes.md` § 软协同契约；`.specify/skills/internal/run-agent/references/dispatch-preflight.md` |
| ⑧ `run-skills` 按名称 / 路径解析并执行技能，或命令副本缺失时按 owner 技能路径直接加载（命令面 / runner 回退） | 否（runner / 命令面执行；自调用属 runner 递归） | 动作是解析位置阶梯、加载并转述产出；非具名占位符 `<name>` 不是静态目标；被它执行的目标技能内部若发生委派则另判；自调用属 runner 递归而非技能委派 | `.specify/skills/internal/run-skills/SKILL.md`；`.specify/shared/definitions/skill-reference-definitions.md` |
| ⑨ 同作者检测委派（fresh-context 只读子代理） | 否（检测委派门） | 目的是独立检测而非执行另一技能的 `SKILL.md` 工作流 | `.specify/shared/workflow/objective-analysis-gate.md` |
| ⑩ 团队席位嵌套 SDD 运行 | 否（从属 SDD 执行路径） | 走六项入口校验、授权谓词与 handoff；有自身 line / 状态脊 | `.specify/skills/sdd-loop-driver/references/nested-invocation.md` |
| ⑪ 技能文档中指向其他技能 / 文档的普通指针 | 否（指针引用 / plain pointer） | 仅路径 / 节锚指向，不构成调用 | 各既有 owner 文档（`SKILL.md` 等） |
| ⑫ `pre-action-structure-review` 结构评估读数记录与逐单元 Wrap-up 记账分属不同记录类 | 否（非本概念） | 结构评估读数是 131 owner 的记录类，逐单元 Wrap-up 记账归既有反馈 / 判定 / 量化引擎；不写第二份结构评估记录，也不依赖未落地的 `delegation-reuse carrier`（已记录缺口） | `.specify/shared/definitions/pre-action-structure-review-definitions.md`（只读引用）；`.specify/shared/workflow/feedback-step.md` |

## Relation to the superagent–subagent structure (与 superagent–subagent 结构的关系)

- `isolated-subagent` for each delegation forms exactly one role edge: the parent is the caller execution and the child is the delegated skill execution. It follows the seven-field downlink, the returning uplink, the termination settlement and the role-depth semantics owned by `.specify/shared/definitions/superagent-definitions.md`, reached by pointer and not restated here.
- The model MUST NOT add a new role value, a fourth layer, an entity type, or a second protocol.
- `inline-session` forms no dispatch edge — it has no independent Execution and no role edge — but it still carries the chain identity used for post-processing ownership.

## Delegation forms (委派形态)

The delegation form is a **closed two-value set**, case-sensitive and written verbatim as `isolated-subagent` and `inline-session`. Every delegation selects exactly one of the two values and records the selected form verbatim in the caller's result or return. The closed sets MUST NOT be extended by any skill or configuration (不可扩展); a third form or an implicit form MUST NOT be invented (不得发明第三形态或隐含形态).

### `isolated-subagent` (usual and default form)

`isolated-subagent` is the usual and default form (通常形态、默认形态). It MUST invoke the delegated skill through an independent subagent: a new, isolated-context Agent Execution whose sole bounded task authority is the target skill's `SKILL.md`, landing through the existing dispatch carriers — the same-family fork carrier or the heterogeneous subprocess carrier (native only under the existing single-dispatch rule; the host in-process subagent path MUST NOT serve as a concurrency carrier; a session-creation API is not a carrier). Its payload carries the seven-field downlink (七字段下行), the four injections (四注入), and the workdir harness triple (workdir harness 三件套). The parent settles the attempt under the existing Termination contract and consumes only a complete return. It MUST NOT add a dispatch mechanism, scheduler, queue, or new carrier.

### `inline-session` (special-scenario form)

`inline-session` is the special-scenario form (特殊场景形态): the current agent, inside the current session (当前 agent、当前 session), synchronously reads and follows the target skill's `SKILL.md` and returns the result directly to the caller. It has no independent context (无独立上下文), no concurrency, and shares the session budget and write scope with the caller. It is strictly serial (严格串行) and is never counted as a concurrency carrier, a concurrency slot, or a reserve (永不计入并发承载、并发槽位或 reserve). It MUST NOT host N≥2 concurrent delegations or an SDD run (不得承载 N≥2 并发或 SDD 运行). It MUST NOT fabricate a dispatch edge, a settlement value, or a harness receipt (不得伪造派发边、结算值或 harness 回执).

## Form selection rule (形态选择规则)

- When the responsibility can be expressed as a bounded payload and a legal isolated carrier exists, the caller MUST choose `isolated-subagent`; this is the default (默认 / usually), and a default fall into `inline-session` is not allowed.
- The caller MAY choose `inline-session` only when at least one closed reason below holds; the selected reason code MUST be recorded in the caller's result (记录于调用者结果).
- 「省事 / 更快 / 简单 / 成本」(convenience / expedient, faster, simpler / easier, cost), an out-of-set reason, or an inline choice with no encoded reason MUST be rejected and named an **illegal inline reason** (非法内联理由). A rejected inline request MUST NOT be silently downgraded to `inline-session` (不得静默降级) and MUST NOT be rewritten into a legal reason.
- `no-isolated-carrier` MUST be grounded in an existing carrier-capability probe or host-capability reading — never a bare assertion（以既有载体能力探针或宿主能力读数为据，不凭断言）.

## Inline-session closed reason set and constraints (内联形态的封闭理由集与约束)

The `inline-session` form is valid only when at least one reason from the **closed reason set** holds and is recorded in the caller's result. The closed reason set is exactly:

1. `session-bound-context` — the delegated skill depends on the live context of the current session, which a bounded payload cannot express.
2. `no-isolated-carrier` — the host provides no legal isolated carrier; this follows the existing virtual-degradation semantics, and `no-isolated-carrier` MUST be grounded in an existing carrier-capability probe or host-capability reading — never a bare assertion（以既有载体能力探针或宿主能力读数为据，不凭断言）.
3. `interactive-continuity` — same-turn interactive continuity or synchronous interaction is required.

Constraints of `inline-session`:

- Execution is synchronous inside the current agent and current session (当前 agent、当前 session 内同步执行); the caller reads and follows the target skill's `SKILL.md`, with no independent context.
- `inline-session` is strictly serial (严格串行) and is never counted as a concurrency carrier, a concurrency slot, or a reserve (永不计入并发承载、并发槽位或 reserve).
- It MUST NOT host N≥2 concurrent delegations or an SDD run (不得承载 N≥2 并发或 SDD 运行).
- It MUST NOT fabricate a dispatch edge, a settlement value, or a harness receipt (不得伪造派发边、结算值或 harness 回执).
- The reason code and the selected form MUST be re-decidable at review (复核时可重新判定).
- Both closed sets (the two form values and the three inline reason codes) MUST NOT be extended by any skill or configuration (两闭集不得由任何技能或配置扩展; not extensible).

## Equivalence and difference matrix (等价面与差异面矩阵)

**Equivalence faces (等价面)** — the two forms share the same semantic contract on all six faces:

| Equivalence face (等价面) | `isolated-subagent` | `inline-session` |
|---|---|---|
| Semantic contract / delegation definition (语义合同 / 委派语义定义) | same (相同) | same (相同) |
| Input/output contract obligations (输入/输出契约义务) | same (相同) | same (相同) |
| Identity and ownership for post-processing accounting (身份与归属，用于后处理记账) | same (相同) | same (相同) |
| Failure and anomaly propagation (失败与异常传播) | same (相同) | same (相同) |
| Declaration and dynamic triggering (声明与动态触发) | same (相同) | same (相同) |
| Post-processing responsibility (后处理责任) | same (相同) | same (相同) |

**Difference dimensions (差异面)** — the seven dimensions and their values:

| Dimension (维度) | `isolated-subagent` | `inline-session` |
|---|---|---|
| Context inheritance (上下文继承) | Independent context; receives only the bounded payload (独立上下文，仅收有界载荷) | Shares the current session context and budget (共享当前会话上下文与预算) |
| Permissions and write scope (权限与写范围) | Declared workdir / write domain; independent worktree when isolated (声明 workdir / 写域；独立时用独立 worktree) | Caller session scope; MUST NOT write outside it (调用者会话作用域，不得越界写入) |
| Visibility (可见性) | Existing dispatch records / artifact triplet (既有派发记录 / 产物三元组) | In-session inline activity (会话内联活动) |
| Failure return channel (失败回传通道) | Existing Termination settlement and uplink (既有 Termination 结算与 uplink) | Direct return, fail-closed, no settlement edge (直接返回，fail-closed，无结算边) |
| Accounting identity (记账身份) | Independent `unit_id` + shared run identity (独立 `unit_id` + 共享 run 身份) | Unit identity on the same chain + shared run identity (同一链上的单元身份 + 共享 run 身份) |
| Concurrency (并发) | May be a concurrency unit; N≥2 requires a legal process carrier (可作并发单元，N≥2 须合法进程承载) | Strictly serial, never counted as a concurrency carrier (严格串行，永不计为并发承载) |
| Nesting constraint (嵌套约束) | Role edge chain governed by depth/cycle and anti-nesting bounds (角色边链受深度/循环与反嵌套约束) | In-session chain governed by depth/cycle and write-scope bounds (会话内链受深度/循环与写域约束) |

Consumers MUST cite this matrix by pointer and MUST NOT restate it (消费者按指针引用本矩阵，不复述).

Accounting identity note: an `inline-session` and an `isolated-subagent` delegated execution of the same target skill share the same unit identity `skill:<name>` and the same shared run identity, and `inline-session` creates no new unit type (见 § Accounting identity equivalence).

## Input contract (输入契约)

A delegation input is composed from existing envelopes (既有信封) and this page declares no second payload schema (不得另起第二套载荷 schema): it MUST NOT define a new payload schema file, a second key-set roster or a second envelope (本页不定义新的载荷 schema 文件、键集清单或第二信封). Semantically it is the equivalent composition of the existing stage three-part skeleton (背景与权威文档 / 执行要求 / 完成尾标与回传契约, owned by `.specify/skills/sdd-loop-driver/references/stage-prompts.md` § Stage Prompt Skeleton) and the command→skill template `Inputs` / `Outputs` fields (`.specify/templates/commands/*.md`; `.specify/shared/definitions/surface-interface-definitions.md` § 7). Missing any required field blocks dispatch (缺任一必需字段即阻断派发): the payload MUST NOT be dispatched until the field is present.

### Input payload field table (输入载荷字段表)

Every row maps one semantic field of a delegation input to an existing envelope and an existing-owner pointer; each existing owner owns the pointed field and its rules by pointer, and this page restates none of them.

| Semantic field (语义字段) | Content and existing envelope (内容与既有信封) | Existing-owner pointer (既有 owner 指针) |
|---|---|---|
| Target skill reference (目标技能引用) | The target skill written in an accepted skill-reference form and normalized to a `skill` outcome; a raw reference that fails normalization blocks dispatch | `.specify/shared/definitions/skill-reference-definitions.md` (accepted forms and normalization; outcome must be `skill`) |
| Bounded responsibility and task boundary (有界职责与任务边界) | The bounded responsibility, scope and stop boundary; maps to the stage skeleton 第②段 task-authority content and the role downlink fields `role_declaration` / `authority_ref` | `.specify/skills/sdd-loop-driver/references/stage-prompts.md` § Stage Prompt Skeleton; `.specify/shared/definitions/superagent-definitions.md` § The super↔sub Protocol |
| Authoritative docs / brief (权威文档 / 简报) | The authoritative target-state documents, constitution pointers and brief; maps to stage skeleton 第①段 and the command→skill `Inputs` field | `.specify/skills/sdd-loop-driver/references/stage-prompts.md` § Stage Prompt Skeleton; `.specify/templates/commands/*.md` (`Inputs` field) |
| Parameters and context (参数与上下文) | Invocation parameters and bounded context; maps to the command→skill `Inputs` field and, for `isolated-subagent`, travels inside the bounded payload only (no ambient context inheritance) | `.specify/templates/commands/*.md` (`Inputs` field); `.specify/shared/definitions/subagent-definitions.md` § Three Execution Modes |
| Caller and chain identity (调用者与链身份) | Caller/parent identity, child identity, shared run identity, chain root and depth position, plus feature context when present; maps to the role downlink identity fields and the post-processing unit key | `.specify/shared/definitions/superagent-definitions.md` § The super↔sub Protocol; `.specify/shared/workflow/feedback-step.md` § Nesting rule |
| Write line / write domain and concurrency declaration (写线/写域与并发声明) | The declared write line or write domain and the concurrency reading/declaration (`requested` / `effective` / `effective_reason`); maps to the workdir/territory declaration and the concurrency obligation | `.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation; `.specify/shared/definitions/subagent-definitions.md` § Dispatch-Time Governance Obligation |
| Return contract and return channel (回传契约与返回通道) | The required return fields (see § Delegation return contract) and the existing `return_channel` downlink field; maps to the stage skeleton 第③段 completion contract and the uplink rules | `.specify/shared/definitions/superagent-definitions.md` § The super↔sub Protocol; `.specify/skills/sdd-loop-driver/references/stage-prompts.md` § Stage Prompt Skeleton |
| Applicable decision block (适用的决策块) | Present only when the delegation implements an already-recorded decision; the `decision_block` rides inside the existing payload as task-authority content, never as an eighth role field | `.specify/shared/definitions/decision-definitions.md` § 传递与实施 (decision block) |
| Fast-fail clause and four injections (快速失败条款与四注入) | The fast-fail injection clause plus the four pre-existing injections: the fast-fail clause, the concurrency obligation, the reporting duty and the re-anchoring anchor digest; their text is reached by pointer and never restated | `.specify/shared/guidelines/fast-fail.md` § 子代理派发注入; `.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation; `.specify/shared/guidelines/reporting-obligations.md`; `.specify/shared/definitions/re-anchoring-definitions.md` |
| Role downlink (seven-field downlink, 七字段下行) | The seven role fields of the existing super↔sub protocol (`parent_identity`, `child_label`, `role_declaration`, `dispatch_duty`, `depth_position`, `authority_ref`, `return_channel`); isolated dispatch envelope, referenced by pointer | `.specify/shared/definitions/superagent-definitions.md` § The super↔sub Protocol |
| Workdir harness triple (workdir harness 三件套, `isolated-subagent` only) | The three pieces: `workdir=<absolute path>`, the first-read duty for `<workdir>/AGENTS.md`, and the `harness=` return receipt; missing any one piece blocks dispatch | `.specify/shared/definitions/subagent-definitions.md` § Workdir Harness Duty |

No second payload schema (无第二载荷 schema): every semantic field above points at an existing envelope field — the stage three-part skeleton, the command→skill template `Inputs` / `Outputs` fields, the seven-field downlink, the four injections, the workdir harness triple, and the decision block. This page MUST NOT create a new schema file, a second key-set roster or a second envelope.

## Persistence and temporary-file landing rules (落点与临时文件规则)

Persisted inputs and outputs, and temporary files, MUST land only in existing sanctioned locations: the target project workdir (`<workdir>`), the spec directory (`.specify/specs/<feature>/`), the evidence directory (`.specify/specs/<feature>/test-evidence/`), or an existing sanctioned temporary root (受制裁临时根). A delegation MUST NOT create a new storage root, a second state surface, or place state data inside a skill package (不新建存储根、第二状态面或把状态数据放进技能包).

Temporary material follows the temporary-directory discipline (only an already-ignored sanctioned root, such as `<project>/.specify/.tmp/<purpose>/` or `~/tmp/<project>/<purpose>/`) and the gitignore discipline (ignore status is verified before the first write); the temporary root, cleanup and ignore rules are owned by `.specify/shared/guidelines/temp-directory-discipline.md` and `.specify/shared/guidelines/gitignore-discipline.md`. Skill state and policy boundaries follow `.specify/shared/definitions/stateful-skill-definitions.md` (§ State vs Skill Package; § State-Sync Notice at Execution End) and `.specify/shared/definitions/mechanism-policy-definitions.md` (§ Consumption Contract), reached by pointer and never restated here.

## Delegation return contract (委派回传契约)

A delegation return MUST be a structured result. Every form MUST carry at least the following required items (必需项):

| Required item (必填项) | Requirement (要求) |
|---|---|
| Result or deliverable path (结果或交付物路径) | The path of the result or deliverable produced by the delegated skill |
| Evidence pointer (证据指针) | A resolvable pointer to the evidence backing the result |
| Explicit anomaly line (显式异常行) | One explicit anomaly line: `ANOMALY: <one-line fact>` when anomalies exist, or exactly `未发现异常` when none exists; a missing anomaly line is itself an anomaly |
| Concurrency reading triple (并发读数三元组) | `requested` / `effective` / `effective_reason`; when an interval was not evaluated, record the existing `not_evaluated` literal, never `0` or an estimate |
| Returner identity (返回者身份) | The identity of the returning executor (the delegated skill or child execution identity) |

`isolated-subagent` MUST additionally carry the `harness` receipt — `harness=<resolved AGENTS.md path>` or `harness=absent` — and the settlement evidence required by the existing Termination contract (`.specify/shared/definitions/superagent-definitions.md` § Termination). `inline-session` MUST NOT fabricate a harness receipt or a settlement value.

A return missing any required item is **incomplete** (不完整回传), and the parent MUST NOT consume its conclusion. The parent MUST NOT fill or backfill any missing field (不得补填缺失字段), and a missing item MUST NOT be completed by the parent on the delegatee's behalf. These return items are the existing envelope's return elements; no second return schema is defined here.

## Failure and anomaly propagation (失败与异常传播)

Failure and anomaly classification and propagation follow the existing owners by pointer; this page adds no new classification, gate or settlement value.

- **Fast-fail binary triage.** The fast-fail binary triage (repair vs adjudication, 修正 vs 决策) and the explicit anomaly line `ANOMALY: <one-line fact>` follow `.specify/shared/guidelines/fast-fail.md`. An explicit `ANOMALY: <one-line fact>` line MUST be propagated verbatim (逐层原样上送), never swallowed, rewritten or fabricated.
- **Confirmation-gate discipline unchanged.** Gate control follows `.specify/shared/guidelines/confirmation-gates.md`; no new gate is introduced by delegation (不新增门).
- **Termination settlement values unchanged.** For `isolated-subagent`, the settlement values follow the closed set owned by `.specify/shared/definitions/superagent-definitions.md` § Termination; no surface adds a new settlement value or invents a value outside that closed set, and such a value MUST NOT be invented (不得新增或自创取值). `inline-session` produces no settlement value.
- **Verbatim layer-by-layer propagation.** Failures, anomalies and incomplete returns MUST be propagated verbatim layer by layer to the parent (逐层原样上送); the parent MUST NOT fake success (禁止伪装成功), MUST NOT perform a silent retry (禁止静默重试), and MUST NOT perform a silent repair (禁止静默修复). Reactions remain the existing report / retry / stop rules owned by `.specify/shared/definitions/superagent-definitions.md` § Reactions; reporting an abnormal or incomplete return is mandatory and no layer may downgrade it.

## Inline-session input/output preservation (内联形态输入/输出保留义务)

`inline-session` uses the same semantic contract as `isolated-subagent` for its input and its output (同一语义合同), omitting only dispatch-only fields (派发专属字段): the role-edge seven-field downlink, the workdir harness triple and the settlement evidence. Its input fields are the rows of § Input payload field table that are not dispatch-only, and its return carries the same required items listed in § Delegation return contract (结果路径、证据指针、异常行、并发三元组与返回者身份).

- **Preserve the anomaly line and the STATE-SYNC notice verbatim.** The caller MUST preserve verbatim the delegated skill's `STATE-SYNC` notice line and explicit anomaly line (原样保留 STATE-SYNC 行与异常行，不吞掉、不伪造), following the relay-preservation precedent in `.specify/skills/internal/run-skills/SKILL.md` and the notice owner `.specify/shared/definitions/stateful-skill-definitions.md` § State-Sync Notice at Execution End.
- **Fail-closed.** Failure MUST be fail-closed (失败关闭): the caller stops and propagates the failure rather than claiming success or continuing on an unverified result.
- **No fabricated dispatch artifacts.** `inline-session` MUST NOT fabricate a dispatch edge, a settlement value or a harness receipt (不得伪造派发边、结算值或 harness 回执); it has no independent Execution and no role edge, and it still carries the chain identity for post-processing attribution.

## Accounting identity equivalence (记账身份等价)

For accounting and post-processing attribution, `inline-session` and `isolated-subagent` delegated executions of the same target skill share the same unit identity `skill:<name>` and the same shared run identity, and `inline-session` creates no new unit type (内联与隔离形态的同一被委派技能共享同一单元身份 `skill:<name>` 与共享 run 身份，内联不产生新单元类型). The identity value `skill:<name>` is identical for both forms; this page adds no new unit type, no second store and no second record type.

The equivalence and difference matrix above and post-processing attribution share this same identity口径 (同一口径). Even though `inline-session` forms no dispatch edge, it still carries the chain identity layer by layer (see § Relation to the superagent–subagent structure), so post-processing attribution remains possible. The identity and attribution rules are consistent with the four-unit precedent in `.specify/shared/workflow/feedback-step.md` § Nesting rule and the command → skill precedent in `.specify/templates/commands/review.md`: command `/speckit.<cmd>`, skill `skill:<name>` (same for both forms), custom `custom:<owner>/<name>`. Per-unit accounting itself is owned by `.specify/shared/workflow/feedback-step.md` § Nesting rule and adds no new mechanism.

## Delegation chain identity and aggregation (委派链身份与逐子项聚合)

Every delegation carries the chain identity layer by layer. The chain identity fields are:

| Chain field (链身份字段) | Value and rule (取值与规则) |
|---|---|
| Parent identity (`parent_id`) | The identity of the parent execution or caller skill that hands the bounded responsibility to the child. |
| Child identity (`child_id`) | For `isolated-subagent`, the dispatch label of the isolated child execution; for `inline-session`, the target skill identity plus the chain record (no dispatch edge). |
| Shared run identity (`run_id`) | One shared run identity across the whole chain, following the existing run-id rules; it is never re-minted per delegation. |
| Chain root identity (`root_id`) | The identity of the chain-root execution (the root executor, depth 0); every layer keeps the same chain root. |
| Depth position (`depth`) | Chain root execution = 0, and each delegation layer increments by 1 (see § Closed depth cap). |
| Feature context (特性上下文) | The requirement key and, when registered, the feature id; carried layer by layer when present (存在时逐层携带). |
| Active ancestry (`active_ancestry`) | The active skills and executions in the chain; used by the refusal in § Cycle and self-delegation refusal. |

**Aggregation rule (聚合规则)**: every child return keeps per-child attribution — each child's result, evidence path, failure and anomaly (每个子项的结果、证据路径、失败与异常). An aggregate result MUST NOT replace child evidence (聚合结果不替代子项证据): it retains every child's result, evidence path, failure and anomaly, and the parent can drill down layer by layer (父层可逐层下钻). The chain identity fields map to the existing role downlink identity fields and the post-processing unit key by pointer; this page adds no second identity store and no second record type.

## Cycle and self-delegation refusal (循环与自委派拒绝)

No skill may delegate to itself or to any ancestor or active skill in the delegation chain (任何技能 MUST NOT 委派给自身或委派链中任一祖先/活动技能). A delegation to the caller itself or to any ancestor or active skill in the chain MUST be refused and named `delegation-cycle`, and the refusal MUST produce no second execution (不产生第二次执行，不执行该委派).

`run-skills` executing its own target as an ordinary invocation stays runner recursion per boundary table row ⑧ and is not a skill-to-skill delegation; this cycle refusal does not rewrite that runner recursion.

## Closed depth cap (封闭深度上限)

The delegation depth is a closed cap: from the chain-root execution (depth 0) there are at most 2 delegation edges — depth 1 and depth 2 are allowed, and depth 2 is the last permitted layer (自链根执行 depth 0 起最多 2 条委派边，depth 1 与 depth 2 允许). A delegation that would exceed the cap MUST be refused and named `delegation-depth-exceeded`.

No skill or configuration may raise this cap (任何技能或配置不得抬高该上限): this cap is closed and MUST NOT be raised, and no configuration option exists to increase it. The refusal reason is named `delegation-depth-exceeded`; the cap is evaluated at runtime, and the static declaration checker does not emit `delegation-depth-exceeded` (运行时求值，静态声明校验器不发射该理由).

The existing SDD permitted chain of depth 2 and its authorization predicate (`.specify/shared/definitions/subagent-definitions.md` § Dispatch-Time Governance Obligation) remain independent and co-exist with this cap: this cap adds no configuration option, and delegation MUST NOT extend the SDD chain depth or grant SDD hosting eligibility (delegation MUST NOT 扩展 SDD 链深度或授予 SDD 承载资格).

## Budget and slot non-amplification (槽位与预算不放大)

A delegation consumes only the caller's existing concurrency slots, the verifier reserve and the unit budget caps; it MUST NOT create a new slot pool and MUST NOT raise the limits of `.specify/shared/declarations/facts/concurrency-slot-and-reserve.yaml`, the `unit_count_ceiling`, or the per-run cap (每次委派只消耗调用者既有并发槽位、verifier reserve 与单元预算上限，MUST NOT 新建槽位池、抬高 `.specify/shared/declarations/facts/concurrency-slot-and-reserve.yaml` 上限、抬高 `unit_count_ceiling` 或 per-run cap).

- N ≥ 2 concurrent delegated units MUST run on a legal process carrier — fork (same-family) or subprocess (heterogeneous) as owned by `.specify/shared/definitions/subagent-definitions.md` § Three Execution Modes; the host in-process subagent path and a session-creation API are not carriers.
- `inline-session` is strictly serial and is never counted as a concurrency carrier, a concurrency slot, or a reserve (内联形态永不计为并发承载、并发槽位或 reserve).
- Each unit's concurrency reading triple (`requested` / `effective` / `effective_reason`) enters the parent aggregation layer by layer; a missing interval is recorded as `not_evaluated`, and MUST NOT be written as `0` or an estimate (缺失区间记 `not_evaluated`，MUST NOT 写 `0` 或估算).

## Write domain and territory (写域与 territory 规则)

Every delegation MUST declare its write domain / territory (每次委派 MUST 声明写域/territory). Concurrent delegated units' file-level write domains MUST be disjoint; when they intersect, the existing 单写者 / line registry / worktree-per-write-line / ownership mechanism owned by `.specify/shared/definitions/subagent-definitions.md` § Dispatch-Time Governance Obligation serializes or refuses the delegation — MUST NOT silently parallel-write and MUST NOT introduce a second lock (no second lock; 不引入第二把锁).

- `isolated-subagent` works inside its declared `<workdir>` and, when isolated, inside its independent worktree; it MUST NOT write outside the declared write domain.
- `inline-session` shares the caller's session and write scope, and MUST NOT write outside the caller's declared write domain or above its layer (内联形态共享调用者会话与写作用域，MUST NOT 越出调用者已声明写域或在其外层写入).

## Anti-nesting boundary and driver/loop target roster (反嵌套边界与 driver/loop 目标名册)

The anti-nesting governance, its original bans and their additive bounded allowance are owned by `.specify/shared/definitions/subagent-definitions.md` § Dispatch-Time Governance Obligation, with the identical allowance sentence carried in the anti-nesting block of `.specify/skills/internal/run-agent/SKILL.md`; this page reaches them by pointer and restates none of their text. On the delegation side, a driver/loop skill MUST NOT be named as a delegation target, a delegation prompt carries no loop logic, delegation grants no `dispatch_duty`, and a delegated skill stays a leaf inside the depth and cycle limits above (被委派技能保持叶子).

The driver/loop target roster has exactly one machine-readable source: the `driver_loop_targets` statement member of the minimal declaration fact `.specify/shared/declarations/facts/skill-delegation.yaml` (the fact is the single machine-readable truth, 机器读单一真源; its membership is recorded only there). This page states only its meaning — a target listed in `driver_loop_targets` is a driver/loop skill forbidden as a delegation target and flagged by the deterministic checker — and points at the fact; expanding the roster requires revising that fact and syncing the guards. No skill or configuration may extend the roster (不得由技能扩展).

## Nested SDD orthogonality (嵌套 SDD 正交)

A nested SDD run started by a team seat through `.specify/skills/sdd-loop-driver/references/nested-invocation.md` is not a skill-to-skill delegation; the skill-delegation rules and nested SDD invocation are orthogonal (嵌套 SDD 调用与技能委派正交).

- Skill delegation MUST NOT be used to start, host or replace a nested SDD run (不得用于启动、承载或替代嵌套 SDD 运行), and a delegated skill MUST NOT become a driver host (被委派技能 MUST NOT 成为 driver host).
- The existing authorization predicate, the six entry checks and the handoff contract owned by `.specify/skills/sdd-loop-driver/references/nested-invocation.md` remain unchanged; delegation adds no entry check, no authorization bypass and no second handoff protocol.
- The pre-action structure-review reading records owned by `.specify/shared/definitions/pre-action-structure-review-definitions.md` and per-unit Wrap-up accounting remain distinct record classes; delegation writes no second structure-review record (不写第二份结构评估记录) and does not rely on the unlanded `delegation-reuse carrier` (不依赖未落地缺口，不作既有机制引用).

## Delegation declaration semantics (委派声明语义)

A skill's delegation declaration is one optional section in that skill's own `SKILL.md` body: the H2 heading `## Delegation Declaration` (the heading literal and the grammar tokens are machine values owned by the minimal declaration fact `.specify/shared/declarations/facts/skill-delegation.yaml`; this page owns their meaning).

- **At most one H2 section.** The declaration is at most one H2 section in the skill's `SKILL.md` body. Section recognition skips frontmatter, fenced code blocks and HTML comments, and the section scope runs from that heading to the next same-or-higher-level heading (H1 or H2). Two or more such H2 sections are malformed and named `malformed-delegation-declaration`, with the duplicate section named in the finding detail.
- **Absent or empty means no delegation.** When the section is absent, or contains only blank lines and HTML comments, the skill is read as declaring no delegation (读作「不委派」).
- **Declaration entry grammar.** Every non-empty, non-comment line of a non-empty section MUST be one declaration entry: the line prefix `- ` (ASCII hyphen plus single space), then exactly one target skill reference wrapped in single backticks, then the separator space + U+2014 em dash + space, then a free-text trigger condition that is non-empty after trimming leading and trailing whitespace. One line carries exactly one target; compound or empty references are not allowed; a line whose shape does not match is named `malformed-delegation-declaration`, and a shape-valid entry whose condition is empty is named `empty-delegation-condition`.
- **Target normalization.** The target reference is normalized by `.specify/shared/definitions/skill-reference-definitions.md` (accepted forms and normalization; declaration context is invocation, and `/name` is not forced to `command-surface`); the normalized outcome MUST be `skill`. A `command-surface` outcome, a normalization failure or a placeholder reference is named `unresolvable-delegation-target`. A duplicate normalized target within one declaration (from the second occurrence onward) is named `duplicate-delegation-target`; a target in the `driver_loop_targets` roster of the declaration fact is named `forbidden-delegation-target`; a target that is the skill itself or a declaration-graph ancestor (including a static declaration cycle) is named `delegation-cycle`.
- **Declaration content boundary.** A declaration carries the target reference and the trigger condition only; it MUST NOT copy the target skill's rules and MUST NOT become a second source of truth for them. A declaration is a potential set, not a grant of authority: it authorizes nothing beyond the general rules on this page.
- **Undeclared execution is a defect.** A skill body executing another skill whose normalized target is not listed in that skill's declaration is a defect named `undeclared-delegation-target`.
- **Command template section is not this surface.** The `## Skill Delegation` section of a command template belongs to command-to-skill wiring (`.specify/shared/definitions/surface-interface-definitions.md` § 7) and is not this declaration surface.

## Dynamic triggering rules (动态触发规则)

- The declaration is a **potential set** (潜在集合). At runtime the caller delegates only those declared targets whose trigger condition holds in the current context (仅当触发条件当下成立时才委派); the caller MUST NOT statically invoke every declared target unconditionally (不得静态无条件调用全部声明目标).
- A trigger condition is free text judged by the caller at runtime (自由文本，由调用者运行时判定). The checker and any other program MUST NOT evaluate the truth of a condition statically (不做静态真值判定).
- Every triggered delegation records its target, its selected form and its reason code or condition basis in the caller's existing result, report or return carrier (记录在调用者既有结果/报告/回传载体中); no new storage is created for this record.
- A declared target whose condition does not hold in the current context is not a defect (未触发的声明不构成缺陷).

## Post-processing ownership (后处理归属)

This section owns the post-processing attribution map for a delegation chain. Every rule below works by pointer to an existing owner; this page adds no new mechanism, no new store and no new record type (不新增机制、存储或记录类型).

### Per-unit accounting ownership (逐单元记账归属)

Each runtime-reachable qualifying unit in a delegation chain — command identities and skill identities alike — MUST execute its own Run Determination, Exec Quant and Feedback Record through its own compiled `## Wrap-up`, keyed by its own `(unit_id, run_id)`. Identity forms follow the existing convention: a command uses `/speckit.<cmd>`, a skill uses `skill:<name>` (identical for `inline-session` and `isolated-subagent`), and a custom unit uses `custom:<owner>/<name>`.

- The caller MUST NOT suppress a delegated skill's wrap-up, MUST NOT write a delegated unit's record on its behalf, and MUST NOT back-fill a record after the fact (不得抑制、代写或事后回填).
- A delegated unit MUST NOT write a record belonging to a parent unit (被委派单元 MUST NOT 写父单元记录).
- Every carrier that actually executes at runtime and reaches wrap-up is one unit; command→skill and skill→skill chains mixed together follow the same rule, each carrier being its own unit.
- `run-skills` executing a target skill or the command-face fallback is not a delegation edge, but when that target skill reaches wrap-up according to its own `SKILL.md` it still records under its own identity.
- This attribution reuses the `.specify/shared/workflow/feedback-step.md` § Nesting rule and the four-unit precedent in `.specify/templates/commands/review.md`; no new mechanism, store or record type is introduced.

### Shared run identity and dedupe (共享 run 身份与去重)

A delegation chain shares one run identity while its units have distinct `unit_id` values; the chain identity fields are owned by § Delegation chain identity and aggregation. When a feature context exists, every accounting unit MUST pass `--feature <requirement-key>` and, when registered, `--feature-id <ID>`.

- Dedupe follows the existing engines' `(unit_id, run_id)` key: `feedback-utils.py` and `run-determination.py` return `duplicate: true` for a repeated key without writing a second record, and `exec-quant.py` prints a duplicate notice for the same key without writing a duplicate record.
- When the same skill is delegated more than once in one run, the key yields at most one record; a duplicate MUST NOT be forced (不得强行制造重复).
- The `simple-unit` skip and a `duplicate` result both count as satisfying accounting verification (计入满足).
- Missing source parameters are recorded honestly according to the engine readings; values MUST NOT be fabricated.

### Run Determination and Exec Quant per unit (逐单元运行判定与量化)

Run Determination and Exec Quant execute with each unit's own identity:

- Run Determination with `--complexity simple` returns `{"skipped": "simple-unit"}` and writes no determination record.
- A non-simple determination record lands in the existing session store tagged `run-determination`; when the record is absent, accounting degrades per the existing owner (`.specify/shared/workflow/feedback-step.md` § Run Determination) and the determination is never fabricated.
- Exec Quant keeps the existing `command` / `skill` / `custom-unit` / `agent` value domain and the existing store; no new measurement or record type is added.
- The step 6 threshold prompt is still decided jointly by `should_prompt` and the determination routing bit, with the composition rule unchanged.
- A parent unit MUST NOT sum or copy child-unit records to pose as its own record (父单元 MUST NOT 求和或复制子单元记录冒充自身记录).
- The schema, value domains and dedupe keys of `feedback-utils.py`, `run-determination.py` and `exec-quant.py` MUST NOT change; guards verify per-unit behavior using the existing engines in isolated temporary stores.

### Read-only-stage accounting exception (只读阶段记账例外)

Read-only stages (such as analyze) keep their Wrap-up accounting exception inside a delegation chain, inherited by pointer from `.specify/skills/sdd-loop-driver/references/stage-prompts.md` § 只读阶段变体; this page does not copy that text.

- Run Determination, Exec Quant and Feedback Record are the only write surface (唯一写面) in a read-only stage; each delegated unit MUST still run its own three steps.
- When a unit truly cannot write accounting, it MUST output `WRAPUP-DEFERRED: <reason>` on its last line (replacing a silent skip), and that line is not a completion signal.
- The existing owner (the driver's U4, or a caller authorized under the same rule) MUST rerun the three steps and write the backfill pointer before release or consumption of the result; release without backfill is incomplete and MUST NOT proceed on a completion claim.

### Single-owner boundaries for other post-processing (其他后处理的单 owner 边界)

Other framework post-processing keeps a single owner and is never duplicated:

- **STATE-SYNC notice.** When a delegated skill with `stateful: true` executes a write point, its returned notice line is governed by `.specify/shared/definitions/stateful-skill-definitions.md` § State-Sync Notice at Execution End; the caller MUST preserve the `STATE-SYNC` notice line verbatim (原样保留) and MUST NOT swallow (不吞掉) or fabricate (不伪造) it.
- **Probe attribution.** Probe attribution still resolves through the existing `unit_id → probe object` mapping owned by `.specify/shared/definitions/probe-definitions.md`; no new probe class is added.
- **Closeout and artifact commit.** Closeout and artifact commit remain the producing unit's duty per `.specify/shared/workflow/artifact-commit-step.md`; no second receipt and no second commit path is added.
- **Observer and journal.** Delegation adds no second observer and no second journal (不新增第二 observer 或 journal).
- **Evidence and mirrors.** Evidence lands in existing paths within the caller's stage test budget; mirrors are only generated by `.specify/scripts/python/sync-mirrors.py`.
- **Record-class separation.** The read-only pre-action structure-review reading records owned by `.specify/shared/definitions/pre-action-structure-review-definitions.md` and per-unit Wrap-up accounting are distinct record classes (不同记录类): delegation MUST NOT write a second structure-assessment reading record (不写第二份结构评估记录) and MUST NOT depend on the unlanded `delegation-reuse carrier`.
