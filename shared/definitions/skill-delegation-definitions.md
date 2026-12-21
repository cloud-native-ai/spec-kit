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
| Command-surface → skill wiring and surface classification | `shared/definitions/surface-interface-definitions.md` § 7 |
| Superagent–subagent role model, seven-field downlink, uplink, Termination settlement and communication channel | `shared/definitions/superagent-definitions.md` |
| Subagent execution modes, concurrency obligation, workdir harness duty, dispatch-time governance | `shared/definitions/subagent-definitions.md` |
| Agent layer taxonomy (Template → Instance → Execution) | `shared/definitions/agent-definitions.md` |
| Skill reference syntax, accepted forms and normalization | `shared/definitions/skill-reference-definitions.md` |
| Stateful-skill state kinds and STATE-SYNC notice | `shared/definitions/stateful-skill-definitions.md` |
| Feedback step and the Nesting rule (four-unit precedent) | `shared/workflow/feedback-step.md` |
| Artifact commit and closeout step | `shared/workflow/artifact-commit-step.md` |
| Stage three-part skeleton and read-only wrap-up deferral (`WRAPUP-DEFERRED`) | `skills/external/sdd-loop-driver/references/stage-prompts.md` |
| Nested SDD invocation | `skills/external/sdd-loop-driver/references/nested-invocation.md` |
| Same-author detection delegation | `shared/workflow/objective-analysis-gate.md` |
| Pre-action structure-review reading records (distinct record class; owner read-only, not edited by this concept) | `shared/definitions/pre-action-structure-review-definitions.md` |
| User-facing output channel ownership (root executor only) | `shared/guidelines/user-facing-output.md` |
| Decision items, decision-block transfer and implementation | `shared/definitions/decision-definitions.md` |
| Mechanism policy and policy boundaries | `shared/definitions/mechanism-policy-definitions.md` |
| Fast-fail binary triage, anomaly line and escalation form | `shared/guidelines/fast-fail.md` |
| Confirmation gates | `shared/guidelines/confirmation-gates.md` |
| Probe classes, probe object, handler and binding | `shared/definitions/probe-definitions.md` |

## Definition and responsibility (定义与责任)

**Skill-to-skill delegation** occurs when one currently executing skill (the **caller**, 调用者) hands a bounded responsibility to another skill (the **delegatee**, 被委派者) inside the caller's own `SKILL.md` workflow, the delegatee executes according to its own `SKILL.md`, and the result is returned to the caller. A call that does not have a running skill as caller and the target skill's `SKILL.md` as the delegatee's execution authority is not skill-to-skill delegation (see the boundary table below).

**Responsibility split (责任主体)**:

- The **caller** is responsible for the delegation decision, the input payload, result consumption, the aggregate return, and its own Wrap-up.
- The **delegatee** is responsible for its own execution, its outputs, and its own Wrap-up.
- Only the **root executor** owns user-visible output; the channel-ownership rules are owned by `shared/guidelines/user-facing-output.md` and reached by pointer.

## Adjacent-concept boundary table (相邻概念边界)

This table only draws the boundary; it MUST NOT alter the semantics of the cited owners.

| 概念 (Concept) | 是否技能委派 (Skill delegation?) | 可判定判据 (Decidable criterion) | 既有 owner 指针 (Owner pointer) |
|---|---|---|---|
| ① 命令模板经 `## Skill Delegation` / `## Delegation` 调用技能 | 否（命令→技能委派） | 调用方是命令模板、技能是命令的可执行体；命令保留入口与 Wrap-up 生命周期 | `shared/definitions/surface-interface-definitions.md` § 7（delegation, not registration）；`templates/commands/*.md` |
| ② superagent 派发 subagent 执行代理职责 | 否（角色边 / 派发） | 子执行体按 Agent Instance / Template 定义运行，不由某技能 `SKILL.md` 作为唯一任务权威 | `shared/definitions/superagent-definitions.md`；`shared/definitions/subagent-definitions.md` |
| ③ `isolated-subagent` 形态调用目标技能 | 是 | 调用者是运行中技能；子执行体以目标技能 `SKILL.md` 为唯一有界任务权威；形成一条角色边 | 本 owner（this owner page）+ `shared/definitions/superagent-definitions.md` |
| ④ `inline-session` 形态直接调用目标技能 | 是 | 调用者是运行中技能；同一 agent / session 同步执行目标技能 `SKILL.md`；无派发边；须具名封闭理由码 | 本 owner（this owner page） |
| ⑤ 技能正文引用另一技能路径作为阅读材料 | 否（文档引用 / reading reference） | 仅引用路径获取规则或参考，不触发被引用技能按自身 `SKILL.md` 执行 | 被引用技能 `SKILL.md` |
| ⑥ 团队 / 代理席位派发（team seat、`run-agent` 的派发动作） | 否（团队或代理执行编排；但运行中技能调用 `run-agent` 技能工作流本身属技能→技能委派并须声明） | 派发对象是席位 / 代理执行（角色边），委派语义与声明规则不适用于该派发动作；运行中技能调用 `run-agent` 的 `SKILL.md` 工作流构成技能→技能委派边，须在调用者声明中列出 `run-agent` | `shared/definitions/agent-definitions.md`；`create-team`；`run-agent` |
| ⑦ 技能间软交接（soft handoff） | 否（交接 handoff） | 交出方自身阶段职责已完成或暂停，把对象 / 剩余流程交给接收技能作为新主办方；不组装委派输入载荷，不持有结构化回传契约 | 被交接技能 `SKILL.md`；`skills/external/sdd-project-setup/references/setup-recipes.md` § 软协同契约；`skills/internal/run-agent/references/dispatch-preflight.md` |
| ⑧ `run-skills` 按名称 / 路径解析并执行技能，或命令副本缺失时按 owner 技能路径直接加载（命令面 / runner 回退） | 否（runner / 命令面执行；自调用属 runner 递归） | 动作是解析位置阶梯、加载并转述产出；非具名占位符 `<name>` 不是静态目标；被它执行的目标技能内部若发生委派则另判；自调用属 runner 递归而非技能委派 | `skills/internal/run-skills/SKILL.md`；`shared/definitions/skill-reference-definitions.md` |
| ⑨ 同作者检测委派（fresh-context 只读子代理） | 否（检测委派门） | 目的是独立检测而非执行另一技能的 `SKILL.md` 工作流 | `shared/workflow/objective-analysis-gate.md` |
| ⑩ 团队席位嵌套 SDD 运行 | 否（从属 SDD 执行路径） | 走六项入口校验、授权谓词与 handoff；有自身 line / 状态脊 | `skills/external/sdd-loop-driver/references/nested-invocation.md` |
| ⑪ 技能文档中指向其他技能 / 文档的普通指针 | 否（指针引用 / plain pointer） | 仅路径 / 节锚指向，不构成调用 | 各既有 owner 文档（`SKILL.md` 等） |
| ⑫ `pre-action-structure-review` 结构评估读数记录与逐单元 Wrap-up 记账分属不同记录类 | 否（非本概念） | 结构评估读数是 131 owner 的记录类，逐单元 Wrap-up 记账归既有反馈 / 判定 / 量化引擎；不写第二份结构评估记录，也不依赖未落地的 `delegation-reuse carrier`（已记录缺口） | `shared/definitions/pre-action-structure-review-definitions.md`（只读引用）；`shared/workflow/feedback-step.md` |

## Relation to the superagent–subagent structure (与 superagent–subagent 结构的关系)

- `isolated-subagent` for each delegation forms exactly one role edge: the parent is the caller execution and the child is the delegated skill execution. It follows the seven-field downlink, the returning uplink, the termination settlement and the role-depth semantics owned by `shared/definitions/superagent-definitions.md`, reached by pointer and not restated here.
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
