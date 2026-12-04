# Implementation Plan: Stateful Skills — 有状态的技能

**Branch**: `121-stateful-skills` | **Date**: 2026-12-04 | **Spec**: `.specify/specs/121-stateful-skills/requirements.md`
**Requirement → Feature**: `121-stateful-skills` → Feature 013 Skills Command
**Input**: 已核准 requirements（13 FR / 7 SC / 3 STR；clarify 五项收官 2026-12-04）、`.specify/constitution.md`（v1.21.0）、Phase 0 实读证据（`research.md`，基线 `311e9778e`）。

> **Concurrency obligation（执行义务，按指针抵达）**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields are `shared/declarations/facts/effective-concurrency.yaml`. This template restates none of their rules.

**Stage execution record (concurrency obligation)**: `requested=2`, `effective=2`, `effective_reason=—`（effective 等于 requested，无需理由码）。分区规则 `decompose-plan-v1`：U1 创作面调研与 U2 分发/注册表调研为两个独立只读单元，经两个 Explore 子代理并发派发（区间重叠实测，均返回 file:line 证据）；U3 research.md → U4 data-model → U5 contracts → U6 quickstart → U7 feature-ref → U8 plan 填充 → U9 注册表更新 → U10 验证为依赖链，按 `dependency-edge` 串行（后件消费前件）。

## Summary

把「有状态的技能」落成框架一等概念：一份唯一 owner 页（`shared/definitions/stateful-skill-definitions.md`，[[STR-001]]）承载三问判定、状态种类闭集（feedback 条目 / 学习到的知识 / 记住的记忆）、状态/包边界与四类 store 边界、SSOT 问题与「不提供统一方案」裁决、`stateful` 属性（[[STR-003]]）与状态声明文法、执行末尾提示规则（字面量 [[STR-002]]）、感知面封闭名册、六近邻消歧与第二份功能定义计量单位。创作面（create / improve / merge / run-skills）、模板/清单、命令模板与形状门以**指针**履行判定与登记义务；提示经既有 probe 编译链扩展一条 handler/binding 行，渲染进每个**已编译**技能的现有 `## Wrap-up`（未编译形态由模板 Feedback 指针承接，standalone 由技能正文的反向门自包含块承载）。零新增机制（成员集以 FR-012 为唯一枚举，本摘要不复述）；守卫全部落既有 `tests/` 层并逐项带逆样本；全部接线随既有镜像、命令副本再生成与 `specify init` 分发。

## Technical Context

**Language/Version**: Markdown（owner 页/模板/技能文本）+ Python `>=3.8`（既有引擎与 pytest 守卫；`pyproject.toml` 既有约束，零新增依赖）
**Primary Dependencies**: 无新增——复用 `scripts/python/probe-utils.py`（compile-embeds / handlers）、`sync-mirrors.py`、`regen-command-copies.py`、`scripts/bash/run-tests.sh`、pytest（既有）
**Storage**: 无新增 store；状态落点只按路径引用既有 `.specify/feedback/`、`.specify/session|knowledge/` 与运行期策略（`mechanism-policy-definitions.md`），本特性不写任何状态
**Testing**: pytest 经唯一入口 `scripts/bash/run-tests.sh`（缺省 xdist `-n <effective> --dist load`）；新增契约测试 + 一个集成测试；运行面证据为一次记录在案的执行演练（非传感器）
**Target Platform**: 框架仓与下游 init 项目（Linux 本阶段实测；macOS 由同一分发链承接）
**Project Type**: documentation/prompt framework（`templates/` + `shared/` + `skills/` + `tests/`；无运行时服务）
**Performance Goals**: 无运行时性能目标；守卫执行受定向集约束（TEST BUDGET 见 `tasks.md` 落地）
**Constraints**: 零新增机制（FR-012）；镜像与副本逐字节/内容一致；不新增或扩宽扫描器；Plan 阶段 docs-only；仓库既有脏文件不触碰（`.specify/trigger/index.json`、`.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt`）
**Scale/Scope**: 基线读数 61 个 `SKILL.md`（60 个携带编译最终小节）/ 33 个命令模板（27 个携带编译 `## Wrap-up`）/ 87 个编译单元 / 131 个 probe Objects / 137+475+140 个镜像文件

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Core Principles Compliance** (rendered from `.specify/constitution.md` v1.21.0, 24 principles in order):

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | requirements → plan 全链；每个技术决策回溯 FR 条款（`feature-ref.md` FR→条款表） |
| II | Feature-Centric Development | ✅ Pass | 绑定 Feature 013、无新增/合并/拆分；再评估记录于 `feature-ref.md` § Binding |
| III | Intent-Driven Development | ✅ Pass | Summary/Research/Contracts 以 WHAT-WHY 驱动；裁定理由逐条入 `research.md` |
| IV | Test-First & Contract-Driven Implementation | ⚠ Partial — see Complexity Tracking | 守卫契约先行（C-066/C-087 逆样本义务），但本特性无运行时产品代码（宪法 VII 模板类条款）；见 Complexity Tracking |
| V | AI Agent Integration Standards | ✅ Pass | 无 agent 名册、`AGENT_CONFIG`、tier 或配置变更 |
| VI | Continuous Quality & Observability | ✅ Pass | 确定性守卫 + 逆样本；机制侧修复（重编译）而非实例补丁；无 `.bak` 类文件 |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | reuse-first 绑定 013；状态不回退（`Implemented` 保持）；Pre-Status-Flip 未触发（implement 阶段才评估） |
| VIII | Code as the Single Source of Truth | ✅ Pass | B-1…B-10 全部 file:line 实读（`research.md`）；引擎行为以代码为准 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 文档/指针/测试；无运行时平台、同步器或网络面（FR-006 裁决） |
| X | Documentation Naming & Location Conventions | ✅ Pass | 小写 kebab-case 新页；`SKILL.md` 强制名不改；`index.md` 规则不触发 |
| XI | Dogfooding (Self-Application) | ✅ Pass | Two Hats 声明：框架面编辑全部落框架源（`shared/`、`skills/`、`templates/`、`tests/`），`.specify/` 生成镜像不手改；spec 制品与证据落 `.specify/specs/121-stateful-skills/`（规划/证据面）；机制修复（注册表 + 重编译） |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用 5 个既有引擎/运行器；零新脚本（FR-012） |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 强化 Learning Capture 维度（状态同步告知）；无评分/成熟度机制 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | owner 页唯一；其余全指针；字面量值权威 = owner 页提示节（requirements § Shared Strings 的 `STR-002` 行为规格引用锚点，C-040）；standalone 块 = 测试钉住的字面量（合法重复 #2；owner 变更即守卫红，C-045）；允许复制枚举（`data-model.md` INV-N3）；计量单位 owner = owner 页 § Counting Unit（`data-model.md` E-8 为投影） |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | owner 页/报告文案按纪律；提示为 agent 面，人类转述时适用（Edge Case） |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | `run-skills` 路径纠偏按「纠正」就地修复并披露（`research.md` R-6）；无静默裁定 |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 无新顶层目录；`tests/fixtures/stateful-skills/` 落既有 fixtures 约定；临时物用既有 gitignore 根 |
| XVIII | Grounded Naming | ✅ Pass | 采用用户词（stateful / STATE-SYNC / STR 值）；兄弟体例（`shared/definitions/*-definitions.md`） |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 路径即语义；无预防性重构；单一信息维度（概念 + 一条提示） |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 守卫经唯一 runner（并行缺省）；定向集；无时长注册表或排名面 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 零新脚本；被复用引擎已合规（`-h`/`--version`/未声明选项拒绝） |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 阶段执行记录 + 每步规则复核；drift 状态 `on-track` |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更 AI 撰写；review 阶段按 `.specify/workflow/git.md` 读合并历史（不建第二台账） |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | owner 页是定义文档（非 command/skill 面）；被编辑技能 `classification` 不变；`stateful` 与接口朝向正交（C-008） |

**Gates Status**: ✅ 23 Pass / 1 Partial（IV，模板类特性按宪法 VII 判定，见 Complexity Tracking）；零未解释 Fail。

**Re-check after Phase 1**（2026-12-04，Phase 1 制品落盘后）：同一表已对设计制品复核——IV 的 Partial 仍成立且已入 Complexity Tracking；其余 23 行证据更新为指向 `contracts/`、`data-model.md`、`quickstart.md` 与 `feature-ref.md` 的具体条款/实体；无常驻章节新增（A-08 维持）。

## Decision Tensions

*Owner: `.specify/shared/guidelines/decision-tension.md`（记录形态、可采纳判据、拒绝形态与承重门槛的唯一真源；本节不复述其判据表）。*

### T-001 — 提示经 probe 编译面新增一条 handler/binding 行承载，而不是把步骤并入 feedback-step.md

- **decision**: Spec Kit 项目模式的提示载体取「probe 注册表 1 个 agent-handler 行 + 1 个 binding 行 + 既有 `compile-embeds` 重编译」，使提示成为每个技能最终小节的独立一步，规则正文只在 owner 页。
- **antithesis**: 在 `shared/workflow/feedback-step.md` § Reflection procedure 追加一个条件子步（纯指针）；当团队希望零注册表改动、零编译面扇出、且认为最终小节链只应有一个既有编辑点时它更优——改动面最小，87 个编译面字节不动。
- **binding_constraints**:
  - pole_a: 提示必须作为每个技能最终小节的显式步骤出现，规则正文归概念 owner 页，不得并入 feedback 步骤的语义与门控。
  - pole_b: 既有注册表与全部编译面保持稳定，一次提示接线不改写它们的字节与位置。
- **discriminating_evidence**: 接线后运行 `python3 .specify/scripts/python/probe-utils.py --action compile-embeds --check`；二值：`zero drift` 且每个技能面渲染出 `State Sync Notice` 行（成立）vs 任一技能面缺行或注册表校验拒绝（不成立）。
- **expected_sacrifice**: SC-004 Source ↓ 重编译使全部 87 个编译面的 banner 指纹一次性变更、60 个技能面各增一行；镜像与 per-tool 副本再生成量随之增加——以 `sync-mirrors.py --check` 与 `regen-command-copies.py --check` 归零承接。
- **revision_trigger**: 若重编译后任一 wrap-up 节超过 2500 B 守卫上限（基线最大 2264 B），或排序/字节守卫连续两轮转红 → 重开，改取 feedback-step.md 指针载体并回退注册表两行。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/121-stateful-skills/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output — B-1…B-10 + R-1…R-12
├── data-model.md        # Phase 1 output — E-1…E-8 / INV-* / Validation Rules
├── quickstart.md        # Phase 1 output — S-0…S-10
├── contracts/           # Phase 1 output — 5 files, C-001…C-092
│   ├── owner-page.contract.md
│   ├── attribute-declaration.contract.md
│   ├── notice-carrier.contract.md
│   ├── consumer-surfaces.contract.md
│   └── distribution-guards.contract.md
├── feature-ref.md       # Phase 1 output — FR/SC/STR 映射 + 交付面
├── checklists/          # requirements 阶段既有
├── test-evidence/       # E3/门禁读数与后续证据
├── tasks.md             # Phase 2 output (/speckit.tasks — NOT created by /speckit.plan)
└── verification.md      # Implementation output (/speckit.implement)
```

### Source Code (repository root)

```text
shared/definitions/stateful-skill-definitions.md    # NEW — 概念 owner 页（C-001…C-012）
shared/definitions/probe-definitions.md             # +1 agent-handler 行 +1 HandlerBinding 行（C-043）
shared/definitions/framework-map.md                 # +1 登记行（C-083）
skills/external/create-skills/SKILL.md              # Step 2/3/6/8 判定·登记·声明写入·报告义务（C-026）
skills/external/create-skills/references/skill-anatomy.md            # 可选键指针（C-029）
skills/external/create-skills/references/skill-creation-quality-checklist.md   # 状态性检查项（C-027）
skills/external/create-skills/references/creation-playbook.md        # 报告字段（C-026）
skills/external/improve-skills/SKILL.md             # 每次优化重判义务（C-027）
skills/external/improve-skills/references/skill-quality-checklist.md # 状态性检查项（C-027）
skills/external/merge-skills/SKILL.md               # 重判/报告义务（C-028）
skills/internal/run-skills/SKILL.md                 # 转述保留提示（C-048）
templates/skills-template.md                        # 可选属性注释 + Feedback 指针行（C-030/C-053）
templates/commands/skills.md                        # 概念入口指针（C-063）
skills/**/SKILL.md（60 个携带编译面）                 # 重编译：banner 指纹 + 一行 State Sync Notice
templates/commands/*.md（27 个携带编译面）           # 重编译：banner 指纹（33 个模板全部经副本再生成校验）
tests/contract/test_stateful_skill_definition.py    # NEW 守卫（C-001…C-012 变异腿）
tests/contract/test_stateful_skill_attribute.py     # NEW 守卫（C-020…C-030 + 逆样本）
tests/contract/test_stateful_skill_notice.py        # NEW 守卫（C-040…C-053 + 逆样本）
tests/contract/test_stateful_skill_surfaces.py      # NEW 守卫（C-060…C-066 / C-090…C-092）
tests/integration/test_stateful_skill_fresh_init.py # NEW 守卫（C-084）
tests/fixtures/stateful-skills/                     # NEW 夹具（有状态/无状态 × 命中/未命中）
.specify/skills/, .specify/shared/, .specify/templates/  # 镜像投影（生成，永不手改）
```

**Structure Decision**: 扩展既有「框架源 → `.specify/` 镜像 → init」分发形状：在 `shared/definitions/` 新增一份 owner 页，在既有 probe 注册表增加两行并重编译既有最终小节面，在三个创作技能、`run-skills`、模板/清单与命令模板上增加指针，守卫落既有 `tests/` 层；无新顶层目录、无新运行面。

### Mirror Obligations *(mandatory — 本特性触达大量镜像与生成副本)*

基线（2026-12-04，`test-evidence/plan-baseline.txt`）：六镜像对 byte-identical（rc=0）、命令副本一致（rc=0）、`compile-embeds --check` 87 units zero drift。判据一律为**相对该基线「无新漂移」**，不写绝对预置期望。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `shared/definitions/stateful-skill-definitions.md`（NEW） | `.specify/shared/definitions/stateful-skill-definitions.md` | 投影后 `sync-mirrors.py --check --only shared` rc=0（无新漂移；基线 137 files ok） |
| `shared/definitions/probe-definitions.md` | `.specify/shared/definitions/probe-definitions.md` | 同上 |
| `shared/definitions/framework-map.md` | `.specify/shared/definitions/framework-map.md` | 同上 |
| `skills/external/create-skills/{SKILL.md,references/skill-anatomy.md,references/skill-creation-quality-checklist.md,references/creation-playbook.md}` | `.specify/skills/create-skills/` 对应文件 | 投影后 `sync-mirrors.py --check` rc=0 |
| `skills/external/improve-skills/{SKILL.md,references/skill-quality-checklist.md}` | `.specify/skills/improve-skills/` 对应文件 | 同上 |
| `skills/external/merge-skills/SKILL.md` | `.specify/skills/merge-skills/SKILL.md` | 同上 |
| `skills/internal/run-skills/SKILL.md` | `.specify/skills/internal/run-skills/SKILL.md` | 同上 |
| 60 个 `skills/**/SKILL.md`（重编译变更；全仓 61 个，`skills/internal/manage-anchor/SKILL.md` 无最终小节不带编译面） | `.specify/skills/**` 对应镜像 | `compile-embeds` 后投影；`compile-embeds --check` rc=0 且 `sync-mirrors.py --check` rc=0 |
| `templates/skills-template.md` | `.specify/templates/skills-template.md` | `sync-mirrors.py --check` rc=0 |
| `templates/commands/*.md`（27 个 banner + `skills.md` 指针；33 个模板全部在再生成校验范围） | `.claude/commands/speckit.*.md`、`.github/prompts/speckit.*.prompt.md`、`.opencode/command/speckit.*.md`、`.qoder/commands/speckit.*.md`（既有目录；`regen-command-copies.py` 再生成；**无** `.specify/templates/commands/` 镜像——已退役） | `regen-command-copies.py --check` rc=0（基线 rc=0） |
| `scripts/` — 零编辑 | `.specify/scripts/` | `sync-mirrors.py --check` rc=0（无新漂移） |

## Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列形态与取值域）。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | probe 编译机能把 kind=agent handler 渲染为「owner 路径 § 标题」行，并校验 action 为 owner 文件真实 `##` 标题；label 由 handler_id 自动派生 | `scripts/python/probe-utils.py:721-782, 933-936, 1014-1047, 1168-1188` | verified | — |
| EP-002 | 编译单元发现 = `templates/commands/*.md` + `skills/**/SKILL.md`，基线 87 单元零漂移 | B-4（`compile-embeds --check: 87 units, zero drift`） | verified | — |
| EP-003 | 六镜像对在基线零漂移（其中 `scripts` 对含 6 个投影文件——`PROJECTED_FILES`，按 `mirror == project(source)` 判定并各自命名 kind；其余 131 个文件逐字节一致）；`shared/`、`skills/`、`templates/` 均在 `MIRROR_PAIRS` | B-1；`scripts/python/sync-mirrors.py:93-131` | verified | — |
| EP-004 | per-tool 命令副本在基线一致；现役目录 = `.claude`/`.github`/`.opencode`/`.qoder` | B-2；`scripts/python/regen-command-copies.py:47-64` | verified | — |
| EP-005 | 唯一测试入口可运行新增契约/集成测试；本环境缺省 `python3` 无 pytest，须经 `SPECKIT_PYTHON=<带 pytest 的解释器>` 传参（本环境实测 `/usr/local/bin/python3`，属环境观测不构成版本下限） | `test-evidence/plan-registry-guards.txt`（6 passed rc=0）、`quickstart.md` S-0 实测 | verified | — |
| EP-006 | `stateful` 键为全新占用（仅 2 处无关散文命中） | B-6 | verified | — |
| EP-007 | 词汇表 `Stateful Skill` 词条已是 `auto`/`proposed` 且含义指针化 | B-8（`.specify/glossary.md:213`） | verified | — |
| EP-008 | Feature 013 索引行与详情已登记本规格且状态 `Implemented`；plan 无需改状态 | B-9 | verified | — |
| EP-009 | `specify init` 经 `copy_local_templates` 安装 `shared/`、`templates/`（除 commands）与 `skills`（外扁平/内嵌套） | `src/specify_cli/__init__.py:2441-2769`；先例 `tests/integration/test_pinning_fresh_init.py:18-49` | verified | — |
| EP-010 | 计划门禁引擎可用且参数域已知 | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --help`、`.specify/scripts/python/validate-decision-tensions.py --help` 实测 | verified | — |

## Inherited Blockers

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:
- `013`: `.specify/features/013-skills-command.md`, `.specify/specs/057-decompose-command-skills/verification.md`

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | — | not-applicable | — | — | 提取集为空：013 详情无 `## Deferred`；057 `verification.md` 五条 SC 状态行全 `pass`、无 blocked/deferred/partial、`deferred_tasks=` 空（B-10） |

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| IV. Test-First & Contract-Driven Implementation — ⚠ Partial（模板类特性） | 本特性交付物是 owner 页、frontmatter 属性、注册表行与指针接线，无运行时产品代码可先红后绿地实现；按宪法 VII「Template-only features」条款判 Partial（justified）。契约先行仍成立：C-066/C-087 要求每条新检查带逆样本，红先落盘的次序义务由 `/speckit.tasks` 在 `tasks.md` 中显式安排（本 plan 不预写 tasks）。 | 拒绝「无守卫、仅评审」：FR-010 要求确定性守卫与逆样本；拒绝「先写文档后补测试」：那会把红/绿证据推迟到无法区分实现缺陷与测试缺陷的位置。 |

## Phase 1: Design Artifacts Summary

*Backfilled after the Phase 1 artifacts landed on disk (2026-12-04).*

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Research | `research.md` | 10 baseline readings（B-1…B-10）+ 12 decisions（R-1…R-12）+ 8-item re-measure list |
| Data model | `data-model.md` | 8 entities（E-1…E-8）+ 18 invariants + 8 validation-rule rows |
| Contracts | `contracts/` | 5 files, 57 clauses: C-001…C-012, C-020…C-030, C-040…C-053, C-060…C-066, C-080…C-092 |
| Quickstart | `quickstart.md` | 11 scenarios（S-0…S-10）；S-0/S-1/S-2/S-3/S-8（副本腿）与 S-10（工作树读数）为已执行读数；S-4…S-7、S-9 逐例声明前提并命名钉住测试；S-10 的实现后清理义务为逐例声明 |
| Feature reference | `feature-ref.md` | 13 FR → 条款、7 SC → 证据、3 STR → 载体、7 工作包、6 条披露裁决 |

**Drift from Phase 0 expectation**: 无实体/条款数量级漂移；唯一设计增补是 C-053（未编译技能的模板 Feedback 纯指针载体）——在 C-047 的互斥矩阵中发现「编译前技能形态」缺口后补入，已被 `feature-ref.md` 披露第 6 条覆盖。

**Same-author audit (delegated, 2026-12-04) applied**: 两份全新上下文的只读审计（宪法合规复核 / 生成后质量门复核）独立出具发现后，以下修复已落地：C-047 载体矩阵第四格（两者皆无的技能形态）与 `manage-anchor` 事实核实；C-040 值权威方向（Shared Strings 表为值权威、owner 页为规则载体）；C-002/C-012 的复制例外与计量单位 owner 归属；C-045 standalone 块的机器校验副本 + 漂移守卫；全仓计数口径修正（61 个 `SKILL.md` / 60 个编译技能面；33 个命令模板 / 27 个编译面）；EP-010 证据锚补全路径。审计记录见 `test-evidence/plan-audit.md`。**修订（用户裁定 #1，2026-12-04T07:33Z）**：上述 C-040 值权威方向与 C-045 复制分类已被裁定取代——值权威改归 owner 页（requirements `STR-002` 行为规格引用锚点，C-040），standalone 块改归类为测试钉住的字面量（合法重复 #2，C-045）；本节保留为日期化审计记录。