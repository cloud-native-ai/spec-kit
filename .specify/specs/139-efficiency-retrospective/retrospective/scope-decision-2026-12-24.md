# Scope Decision Table — Efficiency Retrospective（2026-12-24 baseline）

**Feature**: `139-efficiency-retrospective` → Feature 139 Efficiency Retrospective（效率回顾）
**Capture date**: 2026-12-24
**Baseline counts**: candidates=140 active=121 archive=19 in=26 in_active=24 in_archive=2 out=114

**Snapshot immutability (C-02 / FR-002)**: this is the dated 2026-12-24 baseline snapshot. Criteria (`I-A`/`I-B`/`I-C`; `O-1`→`O-2`→`O-3`→`O-4` first applicable) and dimensions (`D1`–`D8`) are owned by `../requirements.md` § 回顾范围与分类体系 and referenced here by code only. Later candidate changes (new or re-reviewed spec directories) MUST be screened by the same criteria and recorded in a new dated snapshot; this file MUST NOT be rewritten.
**Candidate scope**: all prior active spec directories under `.specify/specs/` (121; 139-efficiency-retrospective excluded as self) plus all archived spec directories under `.specify/archive/specs/` (19) = 140 candidates, zero unclassified.

| spec_dir | location | decision | criterion | dimension | rationale |
|----------|----------|----------|-----------|-----------|-----------|
| `001-unify-command-handoffs` | active | OUT | O-2 | - | Unify Command Handoffs: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `006-add-qoder-support` | active | OUT | O-2 | - | Add Qoder Support: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `009-claude-code-support` | active | OUT | O-2 | - | Claude Code Support: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `012-skill-home-workdir` | active | OUT | O-2 | - | SKILL_HOME and SKILL_WORKDIR Path Conventions: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `013-portable-skill-creation` | active | OUT | O-2 | - | Portable Skill Creation: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `016-refactor-tools-command` | active | OUT | O-2 | - | Refactor Tools Command — Definition-First Model: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `018-cli-priority-support` | active | OUT | O-2 | - | CLI Priority AI Tool Support: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `020-speckit-todo-command` | active | OUT | O-2 | - | Speckit Todo Command: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `021-agent-specific-config` | active | OUT | O-2 | - | Agent-Specific Configuration for Commands and Skills: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `023-agent-framework-redesign` | active | OUT | O-2 | - | Agent Framework Redesign: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `024-agent-env-config` | active | OUT | O-2 | - | Unified Env-Var Agent Configuration: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `025-agent-skill-enablement` | active | OUT | O-2 | - | Agent Skill Enablement: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `027-feedback-mechanism` | active | OUT | O-2 | - | Framework Feedback Mechanism: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `028-sdd-workflow-refactor` | active | OUT | O-2 | - | Reclassify sdd-workflow as a Shared Reference Directory: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `029-glossary-mechanism` | active | OUT | O-2 | - | Project Glossary Mechanism (项目词汇表机制): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `030-summarize-project` | active | OUT | O-2 | - | Visual Project Reporting — summarize-project Skill & analysis-project UML Enhancement: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `031-task-complexity-rubric` | active | OUT | O-2 | - | Task Complexity Rubric in Generated Instructions: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `032-dogfooding-practice` | active | OUT | O-2 | - | Dogfooding Practice Adoption: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `033-docs-command` | active | OUT | O-2 | - | /speckit.docs 文档规范与管理命令: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `034-evidence-infra` | active | OUT | O-2 | - | 公共证据采集基础设施(Better Harness 能力移植)+ improve-* 证据驱动改造: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `035-token-efficiency` | active | IN | I-A | D1 | Token Efficiency discipline: Program-First, Summary-First, consumption observation |
| `036-team-summary` | active | OUT | O-2 | - | Team Summary 信息管理机制(团队概念 → 项目管理概念映射 + 阶段性总结): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `037-goal-registry` | active | OUT | O-2 | - | Goal 作为项目级一等概念(goal 定义归档 + 团队引用 + 单一撰写入口 + 多团队协调): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `038-goal-target` | active | OUT | O-2 | - | Goal 的 Target 切片(run 级可指定的子成果分解): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `039-session-export` | active | OUT | O-2 | - | Session 导出与导出侧重命名(/speckit.session + export-session 通用化): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `040-agent-metadata-portability` | active | OUT | O-2 | - | 预置 Agent 定义的元信息中立化与按工具渲染分发: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `041-refactor-feedback-probe` | active | OUT | O-2 | - | Feedback 机制的 Probe 化重构(反馈插点 + 切片定向 + 三模式管理命令 + 外部 probe): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `042-goal-team-creation` | active | OUT | O-2 | - | 基于已定义 Goal 的团队创建流程(Goal→Target 分解提议 + 每 Target 一队): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `043-init-commit-stamp` | active | OUT | O-2 | - | init 落章机制——以 commit id 为唯一标识的框架来源回溯(Framework Source Stamp): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `044-reduce-confirmation-flows` | active | IN | I-A | D5 | confirmation flow reduction; reversible actions auto-run (Input states it harms efficiency) |
| `045-sanitize-command` | active | OUT | O-2 | - | 框架资料卫生治理——残留冗余清理与关键资料正确性检查(Sanitize Command): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `047-feedback-introspection` | active | OUT | O-2 | - | Feedback 自省流程(Feedback Introspection): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `048-derive-command` | active | OUT | O-2 | - | Derivation Command: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `049-docs-reconcile` | active | OUT | O-2 | - | /speckit.docs 三段式调协编排(目标结构驱动): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `050-proactive-flow-trigger` | active | OUT | O-1 | - | 主动触发机制——必经路径埋点、情境评估建议与阈值晋升自动执行(Proactive Flow Trigger): only inherits/cites efficiency discipline; no own cost lever or measurement |
| `051-user-facing-comprehension` | active | OUT | O-2 | - | 面向用户可理解性纪律——不用行话、带足上下文(User-Facing Comprehension): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `052-fast-fail-principle` | active | OUT | O-2 | - | 快速失败纪律——异常分流而非静默兜底(Fast Fail): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `053-machine-decidable-artifacts` | active | OUT | O-2 | - | 机器可判定的制品命题(Machine-Decidable Artifact Propositions): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `055-conflict-free-stores` | active | IN | I-B | D8 | conflict-free feedback/memory store layout; per-entry files, no shared mutable index (merge-conflict cost) |
| `056-probe-handler-system` | active | OUT | O-2 | - | Probe-Handler 体系（1 probe ⇒ N handler）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `057-decompose-command-skills` | active | OUT | O-2 | - | agent/team/skills 命令的技能化分解补全(run-skills 与 run-team): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `058-sdd-loop-driver` | active | IN | I-B | D2,D3,D6 | unattended SDD loop driver: multi-line parallel (FR-020), state spine zero-context handoff (FR-019), budget/stall defaults (FR-017) |
| `059-exec-quant-recording` | active | IN | I-C | D7 | agent+LLM execution quant recording (time/tokens/errors per run) |
| `060-decompose-subagent-dispatch` | active | OUT | O-2 | - | mechanism decomposition/commonization of subagent dispatch; no cost/throughput lever or measurement declared (0 efficiency/cost terms in requirements) |
| `061-subagent-cli-config` | active | IN | I-C | D7 | per-dispatch quantification: quality fields incl. elapsed_ms, tokens, exit_code (FR-015) |
| `062-humanize-command` | active | OUT | O-2 | - | `/speckit.humanize` 人性化改写命令（Humanize Command）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `063-review-p1-governance` | active | OUT | O-2 | - | Review P1 Governance（评审 P1 治理）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `064-subagent-concurrency` | active | IN | I-B | D3 | subagent concurrency ownership, CLI capability profiles, lifecycle decoupling |
| `065-loop-interruption-recovery` | active | IN | I-B | D6 | loop interruption awareness and deterministic recovery |
| `065a-state-awareness` | active | IN | I-B | D6 | state awareness snapshot engine slice of Feature 065 |
| `067-loop-efficiency-hardening` | active | IN | I-A | D2,D3,D4,D7 | loop efficiency hardening: segmented dispatch, part brief, test economics, per-dispatch measurement, round-trip convergence |
| `068-exec-quant-feedback-channel` | active | IN | I-C | D7 | exec-quant feedback channel: collection, packaging, aggregation |
| `069-execution-expression-sdd` | active | IN | I-C | D7 | three measured baselines (gate calls, manual confirmations, requirements->analyze wall clock); expression-class efficiency metric reuses 068 channel |
| `070-subagent-task-teams` | active | IN | I-A | D3,D4 | task decomposition and team coordination for materially faster subagent-driven SDD runs (wall-clock target) |
| `071-review-code-integration` | active | OUT | O-2 | - | 把 code-review 技能引入 /speckit.review 并统一 review 与 feedback 流程: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `072-client-self-improvement` | active | OUT | O-2 | - | 把 feedback 与 improve 机制扩散到客户项目自身（Client-Project Feedback & Self-Improvement）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `073-record-retention-and-housekeeping` | active | OUT | O-2 | - | Record Retention & SDD House-Keeping: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `074-goal-team-sdd-unification` | active | OUT | O-2 | - | Unified Goal/Team/Agent Control Hierarchy with SDD Invocation: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `075-sdd-loop-efficiency` | active | IN | I-A | D2,D4 | sdd-loop-driver throughput: fast lane, two-slot full-test budget, plan small-fix constraint, detached progress |
| `076-decision-tension-contract` | active | OUT | O-2 | - | 决策反题与反指标契约（Decision Tension Record）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `077-doc-sdd-integration` | active | OUT | O-2 | - | 项目文档的 SDD 接入（特性级类别与文档型阶段门禁）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `078-coaching-skills` | active | OUT | O-2 | - | Coaching Skills（教练技能）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `079-bilingual-expression` | active | OUT | O-2 | - | 双语表述（Bilingual Expression）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `080-humanize-run-output` | active | OUT | O-2 | - | Humanize Run Output（动作输出的人类友好化）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `081-acceptance-hardening` | active | OUT | O-2 | - | Stricter Acceptance & Artifact Review（更严格的验收与产物审查）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `082-self-explanatory-integration` | active | OUT | O-2 | - | Self-Explanatory Framework Integration（不言自明的框架集成）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `083-mechanism-policy-separation` | active | OUT | O-2 | - | 元技能治理：机制/策略分离（Meta-Skill Governance: Mechanism–Policy Separation）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `084-harness-triple-structure` | active | OUT | O-2 | - | Harness 三重结构（markdown + yaml + script）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `085-sdd-temporary-goal-team` | active | IN | I-B | D3 | spec-scoped temporary Goal/Team with multi-agent concurrency; agent_concurrency_requested default 24, per-stage effective concurrency |
| `086-efficient-test-execution` | active | IN | I-A | D4 | efficient test execution: concurrent by default; constitution XX |
| `087-arch-diagram-docs` | active | OUT | O-2 | - | 架构图为核心的文档空间（Architecture-Diagram-Centric Documentation Space）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `088-speckit-visualization` | active | IN | I-C | D7 | efficiency projection from exec-quant and /speckit.measure read-only analysis engine (SC-011/SC-013, RS-001/RS-006) |
| `089-script-interface-contract` | active | OUT | O-2 | - | 脚本接口契约（Script Interface Contract）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `090-re-anchoring` | active | OUT | O-1 | - | Re-Anchoring（不忘初心 · 温故而知新）: only inherits/cites efficiency discipline; no own cost lever or measurement |
| `091-auto-git-closeout` | active | OUT | O-2 | - | Automatic git Close-out（自动收口：提交 · 合并 · 推送与 git workflow 结合）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `093-concurrency-by-default` | active | IN | I-A | D3 | subagent concurrency as a default framework attribute across skills, commands, goal, team, loop |
| `094-goal-team-parallel` | active | IN | I-B | D3 | goal/team and spec as two parallel execution lines (parallelism model) |
| `095-superagent-role` | active | OUT | O-2 | - | super agent 作为相对逻辑角色（定义、协议与 harness 落点）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `096-sdd-observer-agent` | active | OUT | O-2 | - | sdd-observer agent（SDD 专用第三方观察者与 journal 记录）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `097-speckit-migrate-command` | active | OUT | O-2 | - | /speckit.migrate 一次性迁移收尾命令（旧版 specify 项目 → 新版预期态）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `098-suite-speed-optimizations` | active | IN | I-A | D4 | test suite five speed optimizations: xdist default, slow tier, session cache, no fixed sleep, in-process calls |
| `099-speckit-seal` | active | OUT | O-2 | - | /speckit.seal — 按 review 结论封装 spec 与分片合并回写（Split Merge-Back & Seal）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `100-seal-slice-archive` | active | OUT | O-2 | - | /speckit.seal — 分片归档步骤（Seal Slice Archive）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `101-anchor-goal-realignment` | active | OUT | O-2 | - | Anchor / Goal Semantic Realignment + Command-Surface Cleanup: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `102-line-registry-registration` | active | OUT | O-2 | - | long-task line registry visibility for /speckit.status; visibility not a cost metric |
| `103-team-view` | active | OUT | O-2 | - | /speckit.team view — 团队结构与状态只读呈现（Team View）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `104-agents-run` | active | OUT | O-2 | - | /speckit.agents run — 显式 run 子命令与 superagent/subagent 架构自动应用（Agents Run）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `105-runtime-store-layout` | active | OUT | O-2 | - | runtime store relocation/naming; no efficiency claim |
| `106-background-silent-failure` | active | OUT | O-2 | - | background dispatch settlement correctness; test-budget unchanged only |
| `107-decision-governance` | active | OUT | O-2 | - | Decision Governance — AI Agent 决策项的文本、选项、归档、传递与两类强调（Decision Governance）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `108-team-view-degradation` | active | OUT | O-2 | - | Team View Degradation Hardening — 真实团队定义下的诚实呈现与降级语义（Team View Degradation Hardening）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `109-prompt-adherence` | active | OUT | O-2 | - | Prompt Adherence Evaluation — 提示遵从度评价（Prompt Adherence Evaluation）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `110-context-management` | active | IN | I-A | D1 | context declaration/composition/read-only audit; bounded indexes with caps owned by token-efficiency |
| `111-general-best-practices` | active | OUT | O-2 | - | General Best Practices — 通用最佳实践模块（四分类封闭集 + 渐进积累）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `112-decision-batch-panel` | active | OUT | O-2 | - | Batch Decision Panel — 待决策项集中决策（Batch Decision Panel）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `113-surface-interface-classification` | active | OUT | O-2 | - | Surface Interface Classification — 人读自然语言接口与机读程序化接口: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `114-driver-stability-hardening` | active | OUT | O-2 | - | stability hardening; FR-011 explicitly preserves stages/budgets (no efficiency lever) |
| `115-closure-hard-gate` | active | OUT | O-2 | - | Closure Hard Gate — 闭合硬门（implement 收尾对将被闭合的确切树运行 closure 判定并把载荷写入阶段证据）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `116-red-run-evidence` | active | OUT | O-2 | - | Red-Run Evidence as a First-Class Record — 红跑证据一等公民（red-run 三元组）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `117-plan-fact-impact` | active | OUT | O-2 | - | plan fact impact sweep + expected artifact set for fact consistency; re-discovery reduction not declared as cost |
| `118-implement-branch-traceability` | active | OUT | O-2 | - | Implement Declared-Branch Traceability — implement 声明分支追溯（Completion Gate 读数）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `119-driver-gate-batch` | active | IN | I-B | D2,D7 | driver gate batch: verifier dispatch wall-clock and no-progress kill-switch (item 3); budget-slot sequence (item 4) |
| `120-pinning-methodology` | active | OUT | O-2 | - | Pinning Methodology — 钉住方法论（钉住 × 提示遵从度评价统一）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `121-stateful-skills` | active | OUT | O-2 | - | Stateful Skills — 有状态的技能: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `122-super-sub-channel` | active | OUT | O-2 | - | super<->sub channel robustness/semantics; test efficiency referenced as inherited discipline only |
| `123-commission-fidelity` | active | OUT | O-2 | - | Commission Fidelity（委托保真）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `124-docs-pattern-discipline` | active | OUT | O-2 | - | Documentation Pattern Discipline（文档模式化与索引纪律）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `125-gitignore-discipline` | active | OUT | O-2 | - | Gitignore Discipline（忽略纪律）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `126-analyze-report-persistence` | active | OUT | O-2 | - | Analyze Report Persistence（分析报告持久化）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `127-deterministic-checklist-gate` | active | OUT | O-2 | - | deterministic checklist validation gate (correctness) |
| `128-requirements-sc-acceptance` | active | OUT | O-2 | - | Requirements SC Acceptance (需求模板与 SC 验收门): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `129-docs-evidence-gate` | active | OUT | O-2 | - | docs evidence gate correctness fixes |
| `130-mieb-bounded-overdelivery` | active | OUT | O-2 | - | MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `131-pre-action-structure-review` | active | OUT | O-2 | - | pre-action structure review definition; one-shot assessment integration is process structure |
| `132-pinning-audit` | active | OUT | O-2 | - | static pin declaration audit; budget is one of ten checks, not an efficiency measure |
| `133-loop-state-recovery` | active | IN | I-B | D6 | loop-state recovery: completes Feature 065 remaining 065b/065c slices |
| `134-skill-delegation` | active | OUT | O-2 | - | skill delegation semantics (forms/payload); concurrency slot non-widening only |
| `135-path-time-positioning` | active | OUT | O-2 | - | file path + git version positioning precision; no efficiency/cost/throughput claim in requirements |
| `136-sdd-loop-efficiency` | active | IN | I-A | D1,D2,D4 | SDD loop efficiency: tool batching and minimal reading, driver context budget/handoff, write-package parallelism, targeted guard test invocation |
| `137-file-spacetime-coordinate` | active | OUT | O-2 | - | usability/precision evolution of 135 (file:// format, zero-escape, selector removal); no efficiency claim |
| `138-agent-support-rebalance` | active | OUT | O-2 | - | Agent Support Rebalance（代理支持集再平衡）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `002-mcp-tool-call` | archive | OUT | O-2 | - | MCP Tool Call Command: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `003-speckit-agents-command` | archive | OUT | O-2 | - | Speckit Agents Command: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `004-speckit-tools-command` | archive | OUT | O-2 | - | Speckit Tools Command: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `005-tool-skill-ids` | archive | OUT | O-2 | - | Deterministic Tool and Skill IDs: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `007-skill-install-layout` | archive | OUT | O-2 | - | Skill Install Layout: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `008-create-skills-skill` | archive | OUT | O-2 | - | Create Skills Skill: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `011-ai-tools-support` | archive | OUT | O-2 | - | AI Tools Support: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `014-agent-framework-refactor` | archive | OUT | O-2 | - | Agent Framework Refactor: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `015-role-based-agents` | archive | OUT | O-2 | - | Role-Based Agent Templates: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `017-consolidate-draft-skills` | archive | OUT | O-2 | - | Consolidate Draft Skills into Formal Skills: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `019-tier2-hermes-iflow` | archive | OUT | O-2 | - | Tier 2 Agent Support for Hermes-Agent and iFlow: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `022-eei-agent-triad` | archive | OUT | O-2 | - | EEI Agent Triad (Executor-Evaluator-Improver): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `026-agent-team-management` | archive | OUT | O-2 | - | Agent Team Management: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `046-browser-site-memory` | archive | OUT | O-2 | - | 浏览器站点记忆与分级自动化(browser-utils Site Memory): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `054-agent-registration-wiring` | archive | OUT | O-2 | - | Agent 定义到宿主注册面的接线(Agent Registration Wiring): primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `066-loop-state-awareness-a` | archive | IN | I-B | D6 | archived slice: state awareness (Feature 065 slice 066); superseded/archived duplicate-lineage slice, read-only |
| `069a-flow-classification-docs-gates` | archive | OUT | O-2 | - | 执行/表达二元分类与文档型门禁（Execution/Expression Classes & Document-Form Gates）— Feature 069 / Slice 069a: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |
| `069b-isomorphism-migration-metrics` | archive | IN | I-C | D7 | archived slice: isomorphism map, migration, and measurement instruments incl. how efficiency is measured (three baselines via existing channels) |
| `092-non-disposable` | archive | OUT | O-2 | - | Non-Disposable（不可一次性处置）: primary goal is not efficiency (no efficiency cost, lever or measurement declared) |

**Counts check (recomputed from table)**: candidates=140 (active=121, archive=19); in=26 (in_active=24, in_archive=2); out=114 (out_active=97, out_archive=17); unclassified=0.
**Brief §3 candidates**: 35 = 26 baseline IN minus 5 criterion-added (`061-subagent-cli-config`, `069-execution-expression-sdd`, `085-sdd-temporary-goal-team` active + `066-loop-state-awareness-a`, `069b-isomorphism-migration-metrics` archive) = 21 IN + 14 OUT (each OUT recorded with its first applicable exclusion code). The brief §3 list was used only as a starting point; the closed criteria govern this table (FR-004).

