# Requirements Specification: Agent Support Rebalance（代理支持集再平衡）

**Requirement Branch**: `138-agent-support-rebalance`
**Created**: 2026-12-24
**Status**: Draft
<!-- `**Status**` 是初始/作者标注（authoring annotation；历史遗留值如 `Draft`/`Planned` 原样保留），
     不是生命周期状态，也不参与任何生命周期转换。Feature 生命周期状态的唯一权威是
     `.specify/features.md` 注册表的 `Status` 列（状态机 owner：`shared/workflow/feature-integration.md`
     § Status State Machine）；本文件不随阶段更新该字段。 -->
**Flow Class**: execution
**Flow Type**: -
<!-- 这两行是特性线类别的唯一声明处，由 /speckit.requirements 语义判定后自动写入，作者可改：
     Flow Class = execution | expression；Flow Type 仅 expression 线有效（owner 的封闭集：
     technique-document / user-manual / reference / runbook / design-note），execution 线写 `-`。
     特性索引与详情至多留指向本行的指针，不复制取值。 -->
**Readers**: spec-kit 维护者、框架代理与贡献者、以及需要核对 `specify init --ai` 官方支持集、被移除产品（opencode / GitHub Copilot / Claude Code）的拒绝与升级清理行为、DeepSeek Harness 与 Qoder 家族三产品（Qoder Desktop / Qoder CLI / Qoder IDE）接入契约与差异的下游项目读者；读者基准沿用 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者
**Reading scenario**: 当需要判定「官方支持集是哪六个 key、移除三产品如何拒绝与清理旧遗留物、DeepSeek Harness 如何以官方来源与显式假设边界接入、Qoder 家族三产品的共享面与差异是什么、旧 `qoder` key 如何迁移、指令别名/镜像/测试 pin 如何收敛」时打开本规格，据 FR-001…FR-022 与 SC-001…SC-011 决定 clarify / plan 是否放行
**Input**: User description: "移除对 opencode,github copilot,claude的支持, 添加对DeepSeek Harness的支持. 另外需要明确支持qoder家族的三个qoder产品同时明确他们之间的差异: qoder(https://qoder.com/zh/qoder), qodercli(https://qoder.com/zh/cli)和qoder ide(https://qoder.com/zh/ide),qoder是qoder发行的类codex桌面版agent, qodercli是qoder发行的类Claude Code命令行agent 而 qoder ide是基于vscode二次开发的IDE类agent."

## Related Feature *(mandatory)*

**Feature ID**: 138
**Feature Name**: Agent Support Rebalance（代理支持集再平衡）

**Binding basis（requirements 阶段按派发 brief 固定身份 138 / slug `agent-support-rebalance` 登记）**：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md`（2026-12-24 实测 131 数据行、`**Total Features**: 131`、最大 ID 137，缺失号为 54/66/67/104/121/133，138 尚未占用）与 `.specify/features/*.md`，与本特性范围相关的候选如下：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定状态 |
|------|--------|--------------|----------------|----------|
| `022` AI Tools Support | Implemented | 官方 assistant 列表、`AGENT_CONFIG`/assistant profile、命令生成、能力矩阵与初始化分支 | 本特性改造其支持集名册与映射（移除三键、新增 DeepSeek Harness、扩展 Qoder 家族三键），但 022 的既有 Feature 行/详情/状态只读不改 | 不改绑、不回退；138 独立演进支持集 |
| `137` File Space-Time Coordinate（文件时空坐标） | Ready for Review | 文件时空坐标协议与只读引擎、160 系列之外的最新合入规格 | 无关；本特性只读不触碰 137 规格树与状态 | 不改绑 |
| `136` SDD Loop Efficiency（SDD 循环效率） | Ready for Review | SDD 驱动与子代理效率纪律（批处理读取、定向测试、两槽位） | 本特性遵守其测试与读取效率纪律；不修改 136 任何制品或状态 | 不改绑 |
| `131` Pre-Action Structure Review / `128` Requirements SC Acceptance / `124` Documentation Pattern Discipline / `123` Commission Fidelity | Ready for Review / Ready for Review / Ready for Review / Implemented | 行动前结构审视、SC 验收门、文档模式纪律、委托原文逐字保真 | 过程/制品纪律 owner 与指针；本特性按引用遵守，不改其制品 | 不改绑 |

**绑定裁定与登记**：无既有 Feature 以「官方支持集再平衡（移除 opencode / GitHub Copilot / Claude、新增 DeepSeek Harness、Qoder 家族三产品显式支持与差异、升级遗留物清理与迁移）」为职责；022 提供被本特性改造的支撑机制但其 Feature 已完成且只读。按固定身份新建独立 Feature 138（`.specify/features.md` 138 行 `Status: Draft` + `.specify/features/138-agent-support-rebalance.md`；`Total Features` 与数据行同趟编辑），不修改 022/136/137 等既有行的状态。clarify 阶段如按 reuse-first 门复扫需保持这一裁决（除非用户显式改判）。

## Overview

用户委托（逐字承载于 `**Input**`）要求三项支持集再平衡：1) 移除对 opencode、GitHub Copilot、Claude 的支持；2) 添加对 DeepSeek Harness 的支持；3) 明确支持 Qoder 家族的三个产品并明确差异——qoder（类 Codex 桌面版 agent，https://qoder.com/zh/qoder）、qodercli（类 Claude Code 命令行 agent，https://qoder.com/zh/cli）、qoder ide（基于 VS Code 二次开发的 IDE 类 agent，https://qoder.com/zh/ide）。

**委托保真台账（Commission Fidelity, 宪法 XXV）**：

- **范围量词**「移除对 opencode,github copilot,claude的支持」→ 指 Spec Kit 的**官方支持集**（`AGENT_CONFIG` / `_OFFICIAL_ASSISTANT_KEYS` 及其派生的初始化、命令/指令/ignore/agent 渲染、文档、模板、测试 pin 与仓库运行时镜像），移除三键并拒绝旧键调用、清理旧遗留物（FR-002…FR-006）；不把非支持面的多工具通用适配器（宿主配置技能、会话导出器、通用 JS 分析器）误当支持声明（FR-006、A-18）。
- **范围量词**「添加对DeepSeek Harness的支持」→ 以官方来源核实产品事实后新增第六个官方 key，覆盖配置项、命令表面、指令映射、agent 元数据策略、文档与测试（FR-007、FR-008、FR-022）。
- **范围量词**「明确支持qoder家族的三个qoder产品同时明确他们之间的差异」→ Qoder 家族成为三个显式官方 key（`qoder` 桌面、`qodercli` 命令行、`qoder-ide` IDE），逐项给出名称/形态/入口 URL/目录与文件约定/requires_cli/命令与指令生成/agent 渲染/docs，并在文档中列出三者差异（FR-009…FR-012）。
- **质量约束**「明确」「差异」→ 每个产品有唯一 key、唯一 profile、唯一文档页面与矩阵行；共享表面必须标出来源与日期，差异不得靠猜测补齐（FR-007、FR-009、FR-010、FR-022）。
- **兼容与迁移**：现有唯一 `qoder` key（原语义为 Qoder CLI）被重新指派为 Qoder Desktop，CLI 迁移到 `qodercli`、IDE 为 `qoder-ide`，并在文档与升级路径中显式说明，不留半支持或静默回退（FR-011、FR-004、FR-005）。
- **示例 vs 全集**：用户原文只点名三个产品名与三条 URL；产品能力（命令/agent/指令/ignore/skills 表面）由官方来源决定，无法证实的记为 Assumption，不臆造（FR-007、FR-022、A-09…A-12）。

**当前支持面实测（2026-12-24 只读，详见 `test-evidence/measurements-2026-12-24.txt`）**：`AGENT_CONFIG` 与 `_OFFICIAL_ASSISTANT_KEYS` 仍是六键 `claude`、`copilot`、`hermes`、`opencode`、`qoder`、`codex`；`_AGENT_METADATA_MAPPING` 对 `qoder`/`claude`/`copilot`/`opencode` 为 `render`、`codex`/`hermes` 为 `annotated`；`qoder` 唯一 key 的 name 为 `Qoder CLI`、folder `.qoder/`、install_url `https://qoder.com/cli`、requires_cli True、tier1；`docs/reference/cli/supported-agent-tools.md` 只有一行 `qoder` → `Qoder CLI` 并带一条 2026-10-08 的「Agent surface notes (Qoder)」；仓库无任何 DeepSeek Harness 引用；仓库自身有 `.claude/`（61 项）、`.github/`（60 项，含 agents/prompts/copilot-instructions 与 skills 别名）、`.opencode/`（60 项）、`.qoder/`（76 项）四套 dogfooding 产物，共 257 个 tracked 路径。`docs/reference/cli/` 现有 7 页（含 claude-code / github-copilot / opencode 三页待移除）；`.specify/glossary.md` 的 `Qwen Code CLI` 词条仍写「当前 AGENT_CONFIG 只含 claude/codex/copilot/hermes/opencode/qoder 六工具」；`scripts/bash/generate-instructions.sh` 仍创建 `CLAUDE.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md`、`.claude/project_rules.md` 等移除别名；测试侧粗略计数（含 `.specify` 外）为 qoder 134 文件、claude 100、opencode 61、codex 41、copilot 32、hermes 26，关键 pin 集中在 `tests/fixtures/ai_tools_support.py`、`tests/unit/test_ai_tools_support_matrix.py`、`tests/unit/test_tier_classification.py`、`tests/contract/test_agent_render.py` 等。

本特性收敛为六条可判定主线：

1. **官方支持集关闭为六键**：`codex`、`qodercli`、`deepseek-harness`、`hermes`、`qoder`、`qoder-ide`，每键 profile 具名且与 `AGENT_CONFIG` 单一 owner 一致（FR-002、FR-013、SC-001）。
2. **移除三产品且不留半支持**：opencode、GitHub Copilot、Claude 从全部支持表/分支/文档/模板/测试 pin/仓库 dogfooding 移除；旧键与未知 provider 在写入前被显式拒绝；升级遗留物按枚举规则清理或归档（FR-003…FR-006、SC-002、SC-003、SC-008）。
3. **新增 DeepSeek Harness 并保持证据边界**：官方页与官方开发文档核实产品形态、安装、目录与技能/指令约定；不支持或未证实的表面保持 annotated/保守并记为 Assumption；本地研究原型不作权威（FR-007、FR-008、FR-022、SC-004）。
4. **Qoder 家族三产品显式支持与差异**：Desktop/CLI/IDE 各有 key、名称、入口、requires_cli、tier、文档页与矩阵行；共享 `.qoder/` 表面与各自独有表面逐项列明；共享 agent 渲染只发两产品都文档化的字段；旧 `qoder` 语义迁移有唯一裁决（FR-009…FR-012、SC-005、SC-006）。
5. **指令别名、镜像、仓库自用产物与文档同步**：生成器只创建支持面别名；sanitize/migrate 的兼容别名清单更新；仓库自身移除产物清理、Qoder 产物保留并重渲染；框架源镜像零漂移；README/安装/概念/参考/glossary 的 live 声明收敛（FR-014…FR-016、SC-007、SC-008）。
6. **测试 pin 与生命周期/范围闭合**：受影响 pin 与守卫同趟更新、新守卫覆盖新契约、不削弱保留行为的断言；138 两载体 Draft、Total Features 131 → 132、历史档案只读；委托原文逐字与包含式范围闭合可判定（FR-001、FR-017…FR-021、SC-009…SC-011）。

## 现状锚点（2026-12-24 本仓只读实测；dated record，仅作可行性输入，非运行时保证）

- **Base / branch**：`git rev-parse HEAD` = `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`；当前分支 `138-agent-support-rebalance`；base 工作树 `git status --short` 空（见 `test-evidence/dirty-file-baseline.txt`）。
- **CLI 核心**：`src/specify_cli/__init__.py` 6,424 行 / 245,484 字节；`AGENT_CONFIG` 约在 line 72；`_AGENT_METADATA_MAPPING` 约在 line 461（qoder/claude/copilot/opencode 为 render；codex/hermes 为 annotated）；`_OFFICIAL_ASSISTANT_KEYS` 约在 line 802；`_ASSISTANT_COMMAND_DIRS`/`_ASSISTANT_EXTENSIONS`/`_ASSISTANT_COMMAND_FRONTMATTER`/`_ASSISTANT_ARG_FORMATS` 约在 line 812–844；`_SKILLS_SYMLINK_ASSISTANTS` 约在 line 1019；`_ASSISTANT_TIERS` 约在 line 1030；`_IGNORE_FILE_MAP` 约在 line 1320；`_INSTRUCTIONS_FILE_MAP` 约在 line 1325；`init` 命令分支约在 line 2589–2685；`cleanup_obsolete_framework_assets` 约在 line 2237；`render_agents` 约在 line 6293。
- **模板与文档**：`templates/instructions-template.md` 339 行 / 39,815 字节（line 298 列旧六工具；line 317 列旧别名）；`templates/claudeignore-template` 与 `templates/codexignore-template` 并存；`templates/vscode-settings.json` 被所有 assistant 的 init 共用（`configure_vscode_settings`，并非 Copilot 专用）；`docs/reference/cli/` 7 页；`README.md` 60 行 / 3,501 字节（line 48 旧支持清单）；`docs/tutorials/installation.md` 190 行（Prerequisites 与 `--ai` 示例列旧六工具）；`docs/concepts/overview.md` 494 行多处列旧支持面。
- **指令与脚本**：`scripts/bash/generate-instructions.sh` 491 行（创建 copilot-instructions、.claude/project_rules、.opencode/instructions、CLAUDE.md 等旧别名）；`scripts/python/sanitize-utils.py` 的 `COMPAT_SYMLINKS`/`COMPAT_SYMLINK_EXPECTATIONS` 含旧别名；`scripts/bash/research-project.sh` 的文档排除清单含 `CLAUDE.md`、QODER.md、AGENTS.md、`.github/copilot-instructions.md`、`.specify/instructions.md`。
- **仓库运行时镜像 / dogfooding**：`.claude/` 61 项（25 agents、33 commands、2 symlinks、1 settings.local.json）、`.github/` 60 项（25 agents、33 prompts、2 symlinks）、`.opencode/` 60 项（25 agents、33 command、2 symlinks）、`.qoder/` 76 项（45 agents、33 commands、4 symlinks、2 rules/settings 项）；根符号链接 `AGENTS.md`、`CLAUDE.md`、`HERMES.md`、`QODER.md` 均指向 `.specify/instructions.md`；`.claudeignore` 为 tracked 文件；`.claude/settings.local.json` 与 `.qoder/settings.local.json` 为 tracked 本地设置文件。
- **治理/生命周期**：`.specify/features.md` 167 行 / 328,391 字节，131 数据行 / `**Total Features**: 131`，136/137 行 `Ready for Review`；`.specify/glossary.md` 216 行 / 81,026 字节；`shared/ == .specify/shared/` 153 文件逐字节一致（`scripts/python/sync-mirrors.py --check` rc 0）。
- **测试 pin**：`tests/fixtures/ai_tools_support.py` 的 `_OFFICIAL_ASSISTANTS` 仍是旧六键；`tests/unit/test_ai_tools_support_matrix.py` 钉旧六键集合与 folder 唯一性；`tests/unit/test_tier_classification.py` 钉 TIER1/TIER2 集合；`tests/contract/test_agent_render.py` 钉 qoder 的 `maxTurns`/`color` 与 claude/copilot/opencode 渲染；`tests/contract/test_agent_surface_docs.py` 钉 Qoder CLI/IDE 共享 `.qoder/agents` 与两条官方来源；`tests/contract/test_cleanup_obsolete_assets.py` 钉旧清理范围。
- **官方外部事实（2026-12-24 抓取，见 `test-evidence/external-facts-2026-12-24.txt`）**：DeepSeek Harness 官方页、官方开发文档 subsystems/skills、commands、workspace、config-catalog；Qoder 官方产品页（/zh/qoder、/zh/cli、/zh/ide）与官方文档（docs.qoder.com 的 /cli/subagent、/extensions/subagent、/cli/commands、/user-guide/commands、/user-guide/rules、/qoder/overview、/qoder/commands、/qoder/custom-agents）。

## 既有约束（按指针引用）

- 宪法 `.specify/constitution.md`：Specification-Driven Development、Feature-Centric、Test-First & Contract-Driven、One Source of Truth、Bilingual Expression、Closed-Set Claims、Gitignore Discipline、Commission Fidelity、Framework Scope Discipline、AI-Generated Code Review Policy。
- 类别与验收：`.specify/shared/definitions/flow-class-definitions.md`、`.specify/shared/workflow/acceptance-hardening.md`（§ Feature Status、§ Verification Vocabulary、§ Closure Verdict、§ Runtime Stack & Dependency Ownership、§ Execution Premises、§ Inherited Blockers）、`.specify/shared/declarations/facts/success-criterion-path-values.yaml`。
- 写入与纪律：`.specify/shared/guidelines/one-source-of-truth.md`、`bilingual-expression.md`、`closed-set-claims.md`、`requirements-guidelines.md`、`gitignore-discipline.md`、`fast-fail.md`、`token-efficiency.md`、`.specify/shared/workflow/feature-integration.md`、`glossary.md`、`artifact-commit-step.md`、`feedback-step.md`、`symlink-model.md`。
- 相邻 owner：`shared/definitions/agent-definitions.md`（Agent 三层与 Host Registration Surface）、`shared/workflow/agent-configuration.md`、`shared/definitions/sdd-routing-definitions.md`、`docs/concepts/documentation-model.md`、`docs/concepts/upstream.md`、`skills/internal/manage-agents/`（宿主 CLI 配置边界，按指针引用不复述其规则）。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 移除 opencode / GitHub Copilot / Claude 的支持且不留半支持 (Priority: P1)

作为框架维护者与下游项目用户，我希望官方支持集不再包含 opencode、GitHub Copilot 与 Claude，任何旧 key 调用在写入前就被显式拒绝，升级旧工作区时框架自产遗留物被安全清理而用户内容不动，这样支持面只有一套口径、不会出现半支持或静默回退。

**Why this priority**: 委托三项中的第 1 项，决定官方支持集的封闭性、拒绝语义与升级安全，是后续新增/改名不变量的前提。

**Independent Test**: 检查 `AGENT_CONFIG`/`_OFFICIAL_ASSISTANT_KEYS` 不再含三键；用 `specify init --ai claude|copilot|opencode`、`specify render-agents --ai ...` 与未知 key 验证写入前拒绝；在夹具工作区放入旧生成命令/符号链接/ignore/渲染 agent 并运行 init 刷新与 migrate 计划，验证未改动的框架产物被移除/归档、改动或用户文件保留并上报、幂等；检索 live 文案无三产品支持声明。

**Acceptance Scenarios**:

1. **Given** 更新后的 `AGENT_CONFIG`、`_OFFICIAL_ASSISTANT_KEYS` 与各支持映射，**When** 检查官方支持集与每键 profile，**Then** 官方集合恰为六键且不含 claude/copilot/opencode，所有派生表、分支、测试 pin 与文档矩阵一致（SC-001、SC-002）。
2. **Given** 用户对已移除 key 或任意未知 key 调用 `specify init --ai` 或 `specify render-agents --ai`，**When** 命令执行，**Then** 在创建/修改任何文件之前以非零退出并给出显式错误（点名该 key 已不支持或未知，并列出六个受支持 key），不回退到通用命令复制，交互选择列表与 `specify check` 只体现六键（SC-002）。
3. **Given** 一个旧工作区含已移除 key 的框架自产命令文件、指向 `.specify/` 的符号链接、与退役模板逐字节一致的 `.claudeignore`、以及渲染清单中未被手改的旧 agent 文件，同时混有用户自写文件和被手改过的渲染文件，**When** 以受支持 key 运行 init 刷新或运行 migrate dry-run/apply，**Then** 仅未改动的框架自产遗留物被 init 清理或 migrate 归档，用户文件、被改文件与目录保留并在上报/注意力列表点名，重复执行幂等，migrate 计划与 init 决策同源（SC-003）。
4. **Given** live 文档、README、安装/快速开始/概念页、per-tool 参考页、指令模板与 `.specify/instructions.md`，**When** 检索三产品的支持声明，**Then** 不再把它们列为官方支持或保留其兼容别名；历史 dated 档案（旧 specs、archive、history、memory、session、dated evidence）保持原文不变（SC-002、SC-008）。
5. **Given** 框架测试套件中的支持集 pin 与移除产品专用测试，**When** 实施后运行相关守卫，**Then** 旧六键 pin 被更新为新六键/家族例外，仅移除特性专用测试删除或改指向保留行为，保留行为的断言不被删除、跳过或放宽（SC-002、SC-009）。

### User Story 2 - 新增 DeepSeek Harness 支持并有证据边界 (Priority: P1)

作为希望使用 DeepSeek Harness 的开发者，我希望 `specify init --ai deepseek-harness` 能生成与其官方约定相符的项目表面，并且文档明确区分已核实事实与假设，不把研究原型或猜测当官方能力。

**Why this priority**: 委托三项中的第 2 项，新增官方支持目标是核心增量。

**Independent Test**: 检查 `AGENT_CONFIG` 新条目与官方来源/日期记录；用最小资源夹具运行 `copy_local_templates(..., "deepseek-harness", "sh")` 验证 `.dsh/` 与 `.dsh/skills/speckit-<stem>/SKILL.md` 产物、frontmatter 与无 `$ARGUMENTS` 声明；验证无伪造 `.dsh/commands`、无 ignore 文件、无 skills symlink、`render-agents --ai deepseek-harness` 拒绝；检查文档页与矩阵行含来源、假设与非权威原型排除。

**Acceptance Scenarios**:

1. **Given** `AGENT_CONFIG["deepseek-harness"]`，**When** 读取键、名称、目录、安装 URL、requires_cli、tier 与全部映射，**Then** 逐项等于本规格裁决值（key 为 [[STR-001]]、name `DeepSeek Harness`、folder `.dsh/`、install_url [[STR-007]]、requires_cli False、tier2、命令表面 [[STR-002]]、指令映射 `AGENTS.md`、agent annotated），初始化不执行 CLI 检查并创建 `.dsh/` 与全部 canonical command 对应的 skill bundle（SC-004）。
2. **Given** 新增的 DeepSeek Harness 文档页与 support matrix 行，**When** 核对内容，**Then** 每条产品事实标注官方来源与 2026-12-24 捕获日期；未证实处（默认指令候选名、agent 定义文件约定、ignore 文件、项目级自定义 slash 命令目录）明确记为 Assumption 且采用保守声明；本机研究原型未被引用为权威（SC-004、SC-008）。

### User Story 3 - Qoder 家族三产品显式支持并说清差异 (Priority: P1)

作为同时使用 Qoder 桌面版、Qoder CLI 与 Qoder IDE 的开发者，我希望三个产品都是官方受支持 key，各自有明确名称、形态、入口与文档，同时准确知道哪些 `.qoder/` 表面对三者共享、哪些只对其中两者或各自独有，以及从旧 `qoder` key 如何迁移。

**Why this priority**: 委托三项中的第 3 项，且涉及现有 `qoder` key 语义迁移，是兼容性与支持面准确性的核心。

**Independent Test**: 检查 `AGENT_CONFIG`/tiers/命令/指令/agent 映射对 `qoder`、`qodercli`、`qoder-ide` 三键的取值；运行三键的 init 与 `render-agents` 验证共享 `.qoder/commands` 与 `.qoder/agents` 行为及合法渲染键集合；检查文档差异表覆盖形态、URL、CLI 检查语义、目录/文件约定、agent 渲染、指令/规则与历史/记忆分离；检索旧 `qoder`=CLI 的陈述与迁移说明。

**Acceptance Scenarios**:

1. **Given** 三个 Qoder 官方 key 与各自 profile，**When** 检查配置、入口 URL、requires_cli、tier 与能力矩阵，**Then** `qoder`=Qoder Desktop（requires_cli False、tier2、annotated、URL [[STR-008]]）、`qodercli`=Qoder CLI（requires_cli True、tier1、render、URL [[STR-009]]）、`qoder-ide`=Qoder IDE（requires_cli False、tier2、render、URL [[STR-010]]），三者共享 `.qoder/` 与 `.qoder/commands`，矩阵三行与三篇 per-tool 页面齐全（SC-005）。
2. **Given** Qoder 家族文档与 support matrix 的差异说明，**When** 对照官方来源核对，**Then** 明确列出三者的产品形态（桌面版 agent / 命令行 agent / AI-native IDE）、入口与安装方式、CLI 检查语义、项目目录/命令/指令与规则/agent 定义表面、历史与记忆是否共享、以及 agent 渲染目标 `.qoder/agents` 由 CLI 与 IDE 共享而 Desktop 为应用内管理（annotated），每条共享/差异主张带来源与日期，无法证实的（Desktop 的指令文件、VS Code 派生血统来源）记为 Assumption（SC-005、SC-008）。
3. **Given** 旧 `qoder` key 语义迁移与新共享渲染规则，**When** 检查迁移说明、检测行为与渲染输出，**Then** 文档明确旧 `--ai qoder`（CLI 语义）迁移到 `--ai qodercli`、`render-agents --ai qoder` 迁移到 `qodercli`/`qoder-ide`，无隐藏别名；既有 `.qoder/` 工作区内容不被判为遗留物；`.qoder/agents` 共享渲染只发 CLI 与 IDE 都文档化的字段（`name`/`description`/`model`/`tools`/`skills`），CLI 独有的 `maxTurns`/`color` 不再写入共享目标；folder 唯一性守卫按 Qoder 家族共享 `.qoder/` 的例外更新，`.qoder/` 存在时检测覆盖三个家族 key（SC-005、SC-006）。

### User Story 4 - 指令别名、仓库自用产物与镜像/文档一致收敛 (Priority: P2)

作为仓库维护者，我希望指令生成器只创建受支持面的兼容别名，仓库自身不再残留已移除产品的 dogfooding 产物，Qoder 产物保留并按新契约重渲染，框架源与 `.specify/` 镜像零漂移，live 文档与 glossary 的支持面声明一致。

**Why this priority**: 支持面变更如果只改 CLI 表而留下旧别名、旧镜像或旧文档，会形成隐性半支持与漂移。

**Independent Test**: 在临时项目运行指令生成器验证别名集合；检索 `sanitize-utils.py` 与 `research-project.sh` 的别名/排除清单；核对仓库工作树中已移除产品的 dogfooding 路径不存在、Qoder 路径存在且渲染字段为新集合；运行 `sync-mirrors.py --check`；检索 README/安装/概念/参考/glossary 的支持声明。

**Acceptance Scenarios**:

1. **Given** 更新后的 `scripts/bash/generate-instructions.sh`、`templates/instructions-template.md` 与 `shared/workflow/symlink-model.md`，**When** 生成或核对兼容别名，**Then** 仅创建/保留受支持面别名（根 `AGENTS.md`、`QODER.md`、`HERMES.md` 与 `.qoder/project_rules.md`、`.qoder/rules/instructions.md`），不再创建 `CLAUDE.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md`、`.claude/project_rules.md`；`sanitize-utils.py` 的兼容链接期望与 `research-project.sh` 的排除清单同步更新（SC-007）。
2. **Given** 仓库自身工作树与 `.specify/instructions.md`，**When** 检查 dogfooding 产物与说明文本，**Then** 已移除产品的框架自产目录/文件/别名不存在（用户本地设置文件如 `.claude/settings.local.json`、`.qoder/settings.local.json` 不被擅删），`.qoder/` 下命令、agent 与别名保留且 agent 渲染按共享字段重渲染，`.specify/instructions.md` 的支持清单更新为六键且无旧别名陈述，框架源与 `.specify/` 镜像逐字节一致（SC-007）。
3. **Given** 仓库自身的文档、模板与测试，**When** 运行更新后的守卫与定向测试，**Then** 支持集相关 pin、渲染/清理/别名/文档矩阵测试均按新契约通过，新增守卫对关键缺陷（旧键逃逸、伪造 DSH 命令目录、写入共享目标 CLI 独有字段、别名残留）能转红，测试经唯一入口 `scripts/bash/run-tests.sh` 运行（SC-009）。

### User Story 5 - 需求阶段保真、范围闭合与生命周期正确落账 (Priority: P2)

作为 SDD 驱动与审阅者，我希望 requirements 阶段的委托原文逐字可复算、范围闭合是可判定的包含式声明、生命周期两载体按固定身份 138 落 Draft 且不改动他线状态，以便后续 clarify/plan 有可信输入。

**Why this priority**: 过程与制品的可追溯性是后续阶段放行前提。

**Independent Test**: 从 requirements.md 提取 `**Input**` 引号内容复算长度/字节/SHA-256；按 SC-011 的五要件复算允许差异集与补集；检查 `.specify/features.md` 138 行、Total Features 132、其他行状态；检查 test-evidence 文件与 wrap-up 记录；确认无 plan-owned 改动与无 push。

**Acceptance Scenarios**:

1. **Given** 本规格与生命周期载体，**When** 解析 Feature 138 行、详情与 requirements 头部，**Then** 两载体均为 `Status: Draft`、`Total Features` 表头与 132 数据行一致、既有 022/136/137 等行状态未变、spec 文件和 checklists/evidence 齐备、无 plan-owned 文件改动（SC-010）。
2. **Given** 本规格 `**Input**` 与变更集，**When** 复算委托原文与范围闭合，**Then** `**Input**` 唯一比较窗口 payload 与 canonical 原文逐字节相等（310 字符 / 440 UTF-8 字节 / SHA-256 `e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a`），范围闭合按基线 `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`、比较单元、机械导出的允许差异集来源、补集与结构不变量、失败条件与复算命令五要件表达且允许集外路径数为 0（SC-011）。

### Edge Cases

- **旧 key 传入**：`--ai claude` / `--ai copilot` / `--ai opencode` 必须在任何写盘前被拒绝并点名「已移除/不受支持」，不得静默映射到其他 key；大小写或带空格变体如 `Claude` 同样不在闭集内。
- **未知 provider 与空 `--ai`**：任何不在 `AGENT_CONFIG` 的字符串都走既有封闭拒绝规则；交互模式默认项不得指向被移除的 `claude`。
- **共享目录 `.qoder/`**：三个 Qoder key 共用 `.qoder/`，folder 唯一性 pin 必须显式允许家族共享；`.qoder/` 存在时检测返回三个家族 key，不能因内部子目录差异误报或漏报。
- **旧 `qoder` 语义歧义**：旧 `--ai qoder` 曾代表 CLI；新语义为 Desktop。旧工作区 `.qoder/` 产物对新语义仍有效（共享 `.qoder/commands` 与别名），但 `requires_cli` 不再触发、`render-agents --ai qoder` 拒绝；文档与迁移说明必须显式指出改选 `--ai qodercli`。
- **升级遗留物边界**：仅 `speckit.<stem>.<ext>` 生成命令、指向 `.specify/` 的期望别名、与退役模板摘要一致的 `.claudeignore`、渲染清单中未改动的旧 agent 文件属于框架自产遗留物；用户自写文件、改名/修改过的文件、目录本身一律保留并上报。
- **DeepSeek Harness 能力缺口**：无已证实的项目级自定义 slash 命令目录、无已证实的项目级 agent 定义文件约定、无已证实的 ignore 文件、`$ARGUMENTS` 占位替换未文档化；任何一条都不得靠猜测补齐，必须保持保守/annotated 并在文档标注 Assumption。
- **DeepSeek Harness 技能路径碰撞**：`.dsh/skills` 既是官方项目技能发现根又用于命令 skill bundle；不得创建 `.dsh/skills -> .specify/skills` 符号链接，以免生成物写入 canonical skills 树。
- **Qoder 共享 agent 渲染字段**：`.qoder/agents` 由 CLI 与 IDE 共享；CLI 文档的 `maxTurns`/`color` 不在 IDE 文档字段集中，渲染器不得向共享目标写入这两个字段，应计为 unmapped；已有 `.qoder/agents/*.agent.md` 重渲染后旧字段消失且受影响测试同步更新。
- **指令别名与用户文件**：`.claude/settings.local.json`、`.qoder/settings.local.json` 是本地设置而非框架自产模板，清理时不得删除；`.claude/` 等目录若含用户文件删除其框架产物后目录保留。
- **历史档案**：旧 specs、archive、history、memory、session、dated evidence、历史 feature 行中的旧产品名是历史事实，必要时只加不改；不得回写或用于否定本特性新契约。
- **范围闭合与隔离**：主仓未提交的 426 个运行时副本改动、其他 worktree、状态脊不得触碰；本线只提交自身产物，不 push、不切分支、不建删 worktree。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `**Input**` 行 MUST 逐字承载用户委托原文：唯一比较窗口为 `**Input**` 行中 `User description: "` 前缀与其后闭环引号 `"` 之间的 payload（前缀与闭引号显式排除在窗口外）；该 payload MUST 与 canonical 原文逐字节相等——310 个 Unicode 字符（UTF-8 440 字节）、SHA-256 `e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a`，快照与复算读数见 `test-evidence/verbatim-check.txt`；保留原语言、原标点（ASCII 引号、冒号、逗号、括号、句点）、`支持, ` 等逗号后空格与大小写；不翻译、不改写、不概括、不折叠空白；原文及其语言为 canonical，本规格的 FR/SC 是其可判定解读而非替代；任何行动前转述按 Commission Fidelity（宪法 XXV；`shared/definitions/commission-fidelity-definitions.md`）记录台账（见 Overview）。
- **FR-002**: 官方支持集 MUST 关闭为恰六个有序 key：`codex`、`qodercli`、`deepseek-harness`、`hermes`、`qoder`、`qoder-ide`（[[STR-001]]、[[STR-003]]、[[STR-004]] 为其中三键的字面量）；唯一权威 owner 为 `src/specify_cli/__init__.py` 的 `AGENT_CONFIG` 与 `_OFFICIAL_ASSISTANT_KEYS`，其余表（tiers、命令目录/扩展名/frontmatter/arg format、skills symlink、agent metadata mapping、指令/ignore 映射、`specify init` 分支、渲染合法键集、能力矩阵、文档支持矩阵）MUST 只引用或投影该 owner（文档矩阵可由守卫对照 owner，不得反向成为第二真源）；被移除的 `claude`、`copilot`、`opencode` MUST NOT 出现在任何官方支持表、官方键列表、命令/指令/ignore/agent 生成映射或 `get_official_assistants()` 结果中；`_OFFICIAL_ASSISTANT_KEYS` 顺序 MUST 为 Tier 1 在前（`codex`、`qodercli`）后接 Tier 2（`deepseek-harness`、`hermes`、`qoder`、`qoder-ide`），交互选择的默认项 MUST 为受支持 key（首项 `codex`），MUST NOT 再引用被移除的默认值；任何新增官方 key 必须同步更新 owner 与全部投影，不得只加不派。
- **FR-003**: 移除 opencode、GitHub Copilot、Claude 的支持 MUST 覆盖全部现役支持面：`AGENT_CONFIG`、`_OFFICIAL_ASSISTANT_KEYS`、`_ASSISTANT_TIERS`、`_ASSISTANT_COMMAND_DIRS`、`_ASSISTANT_EXTENSIONS`、`_ASSISTANT_COMMAND_FRONTMATTER`、`_ASSISTANT_ARG_FORMATS`、`_SKILLS_SYMLINK_ASSISTANTS`、`_INSTRUCTIONS_FILE_MAP`、`_IGNORE_FILE_MAP`、`_AGENT_METADATA_MAPPING` 及其专属颜色/校验常量（如 `_OPENCODE_THEME_COLORS`、`_OPENCODE_COLOR_HEX_MAP`、`_QODER_AGENT_COLORS` 随映射收敛处置）、`init` 的命令生成与 symlink/ignore 分支、`templates/claudeignore-template` 资产与相关复制逻辑、`docs/reference/cli/` 对应 per-tool 页面、README/installation/quickstart/concepts/skills reference 与指令模板中的支持清单；移除后 MUST NOT 生成三键的命令、指令别名、ignore 文件或渲染 agent；`templates/vscode-settings.json` 与 `configure_vscode_settings` 为所有 assistant 共用的通用 VS Code 设置，MUST 保留而不得误删为 Copilot 专用；`templates/codexignore-template` 与 `.codexignore` 属于仍受支持的 `codex`，MUST 保留。
- **FR-004**: 旧键与未知 provider 的拒绝行为 MUST 唯一裁决为「写入前显式拒绝、无回退」：任何不在 `AGENT_CONFIG` 的 `--ai` 值（含 `claude`、`copilot`、`opencode`、大小写变体与其他未知字符串）在 `specify init`、`specify render-agents` 及任何 keyed helper 中 MUST 在任何文件系统写入/分支创建/模板复制之前以非零退出失败；错误消息 MUST 显式点名传入值并说明其不受支持或已移除，同时列出六个受支持 key（或其顺序列表）；被移除 key 的提示 MUST NOT 静默映射为其他 key；`init` 的命令生成 MUST 对六个官方 key 各有显式行为（五个生成分支 + DeepSeek Harness 的 skill bundle 生成或由统一映射驱动），通用兜底复制分支 MUST NOT 对未知 provider 可达、不得作为静默回退；`specify render-agents --ai` 的合法取值集 MUST 恰为 render 模式工具（`qodercli`、`qoder-ide`），其余（含被移除 key、`qoder`、`codex`、`hermes`、`deepseek-harness`）以现有 `BadParameter` 形态拒绝；`specify check` 与交互选择 MUST 只遍历/展示六个官方 key。
- **FR-005**: 升级会话遗留物的处置 MUST 唯一裁决为「枚举式框架自产清理/归档，用户内容零触碰」：在既有 obsolete framework asset 机制（`plan_obsolete_framework_asset_removals` / `cleanup_obsolete_framework_assets` 与 migrate planner 共用的同一决策函数）中扩展三被移除 key 的枚举遗留物集合，精确路径清单见 § 变更记录（本特性移除/新增路径）；处置规则 MUST 为：1) 已移除 key 的生成命令文件仅当文件名匹配 canonical command stem 的既定生成形态（`speckit.<stem>.md`、`speckit.<stem>.prompt.md` 等）时视为框架自产，按 init 删除 / migrate 归档（archive-first）；2) 指向 `.specify/instructions.md` 或 `.specify/skills` 的兼容别名符号链接仅当当前仍为符号链接且解析目标为该 canonical 路径时移除/归档；3) `.claudeignore` 仅当字节内容与退役模板摘要（清理注册表内钉住的 legacy digest）一致时移除/归档，否则保留并报告；4) 已移除 key 的渲染 agent 文件仅当在 `.specify/agents/.render-manifest.json` 中登记且当前文件 SHA-256 与清单记录一致（未被手改）时移除/归档并清理对应清单项，被手改文件保留并进入 attention/report；5) 永不删除目录、永不删除或改写用户自写文件与内容；6) 操作幂等、对不存在项无操作；7) init 的删除与 migrate 的归档计划从同一决策函数派生，不得两处各自枚举；8) 既有历史 obsolete 资产清理范围与语义保持不变，当前六键资产不受影响；9) Qoder 共享 `.qoder/` 表面与既有 Qoder 产物 MUST NOT 被当作遗留物清理。
- **FR-006**: 历史档案与范围边界 MUST 成立：`.specify/specs/<旧编号>/`（含 137、136、135 等）、.specify/specs/.archive/、`.specify/archive/`、`.specify/history/`、`.specify/session/`、`.specify/knowledge/`、`docs/reference/history/` 与既有 dated evidence/feature 行中的旧产品名属历史事实，MUST NOT 被修改或回改；live 支持面（代码、模板、文档、README、指令、测试、仓库 dogfooding 产物）MUST 与六键闭集一致，被移除三键在 live 面只允许出现在：历史 dated 记录、obsolete 移除注册表（既有 sanctioned `OBSOLETE-ASSET-REGISTRY` 区域或其扩展）、拒绝旧键/清理遗留物的守卫测试、以及说明「不得支持」的负向断言；非支持集目录的通用多工具适配器（`.specify/skills/internal/manage-agents/` 宿主 CLI 配置技能、`skills/internal/archive-session/` 等会话导出器的工具适配、`scripts/js/better-harness/` 通用分析器）不属于本特性定义的支持集，可保留其工具适配，但 MUST NOT 被表述为 Spec Kit 官方支持三产品的证据；共享工作流中的 agent 感知指引 `.specify/shared/workflow/agent-configuration.md` 属 live 支持面 MUST 同步为六键口径。
- **FR-007**: 新增 DeepSeek Harness 的配置项与官方事实 MUST 钉死如下裁决：`AGENT_CONFIG` 新增 key [[STR-001]]，`name` = `DeepSeek Harness`，`folder` = `.dsh/`，`install_url` = [[STR-007]]，`requires_cli` = False；`_OFFICIAL_ASSISTANT_KEYS` 纳入该 key，tier 为 `tier2`；官方已核实事实（来源与 2026-12-24 捕获日期记入 `test-evidence/external-facts-2026-12-24.txt` 与文档）：DeepSeek Harness（dsh）为 DeepSeek 官方开源产品（MIT、公开预览），可作桌面应用（macOS Apple silicon、Windows 64-bit 下载）或经 Node.js 以 `npx @deepseek-ai/dsh web` 启动 Web UI，源码与开发文档为 `https://github.com/deepseek-ai/deepseek-harness` 与 `https://deepseek-harness.github.io/deepseek-harness/en/guide/quickstart`；配置 home 为 `DSH_HOME` 或 `~/.dsh`（含 `settings.yaml`）；项目技能发现根为 `<projectRoot>/.dsh/skills`（先于 `.agents/skills`），技能为 `<name>/SKILL.md` 目录包或 `<name>.md` 平文件、名称 kebab-case、支持 `user-invocable` / `disable-model-invocation`；`dsh-agent-instructions` 发现 AGENTS.md 风格的指令文件；人类 slash 命令是插件注册表（`dsh-commands` 的 `CommandDefinition`：小写 name、description、可选 input/attachments、handler），官方文档未给出项目级自定义命令文件目录；本机 `/storage/project/cloud-native-ai/dsh-superagent-prototype` 是明确声明非官方产品的研究原型，MUST NOT 作为权威来源或文档依据。
- **FR-008**: DeepSeek Harness 的集成映射 MUST 采用保守且有据的形态：命令表面 MUST 为项目级 `user-invocable` skill 目录包 [[STR-002]]/`speckit-<stem>/SKILL.md`（每个 canonical command stem 一个，名称 kebab-case `speckit-<stem>`，frontmatter 含 `name: speckit-<stem>`、来自命令模板的 `description` 与 `user-invocable: true`），MUST NOT 伪造 `.dsh/commands` 目录或宣称存在项目级自定义 slash 命令文件约定；参数占位 MUST 裁决为「无」——`_ASSISTANT_ARG_FORMATS["deepseek-harness"]` 暴露空值/None，MUST NOT 为 DSH 声明 `$ARGUMENTS` 替换契约，文档 MUST 说明官方未文档化该占位符（模板正文对 `$ARGUMENTS` 的最终渲染处置由 plan 按其契约裁定，见 Q-01，但任何处置不得声称运行时替换）；`_ASSISTANT_COMMAND_DIRS["deepseek-harness"]` = `.dsh/skills`，命令格式/扩展名 = `SKILL.md` 目录包，命令覆盖统计（`get_assistant_generated_commands` / `compute_command_coverage`）MUST 识别 `speckit-<stem>/SKILL.md` 并达成 100% 覆盖；指令映射 `_INSTRUCTIONS_FILE_MAP["deepseek-harness"]` = [[STR-006]]（AGENTS.md 风格）；ignore 映射 MUST 无条目且不创建 `.dshignore`；skills symlink MUST 不纳入 `_SKILLS_SYMLINK_ASSISTANTS`（`.dsh/skills` 由生成器写入真实文件，避免与 canonical `.specify/skills` 冲突）；agent 元数据 `_AGENT_METADATA_MAPPING["deepseek-harness"]` MUST 为 `annotated`（含官方 provenance 与「未发现项目级 agent 定义文件约定，静默跳过」note），`render-agents --ai deepseek-harness` 按 annotated/非渲染拒绝；`requires_cli` False 使 init 跳过 CLI 存在性检查；文档 MUST 新增 DeepSeek Harness per-tool 页面、矩阵行、README/安装/指令模板引用；所有未证实默认值（AGENTS.md 候选文件名默认列表、agent 文件约定、ignore 文件、项目级命令文件目录）在文档与本规格 Assumptions 中显式记为 Assumption，MUST NOT 以猜测替代。
- **FR-009**: DeepSeek Harness 的文档与声明纪律 MUST 成立：新 per-tool 页面与 support matrix 行 MUST 为每条事实标注官方来源 URL 与「verified 2026-12-24」或 Assumption 标记，区分「官方已核实」与「假设/未发现」；MUST NOT 复制供应商文档正文（原创摘要 + 链接）；MUST NOT 引用研究原型作为产品事实来源；文档 MUST 声明 DeepSeek Harness 处于公开预览（Preview），能力与约定可能演进；当官方来源后续变化时，以新 dated 记录/来源复核更新文档而非改写历史记录。
- **FR-010**: Qoder 家族三产品 MUST 成为三个显式官方支持 key，逐项裁决如下：`qoder` = **Qoder Desktop**（官方产品名 Qoder，独立桌面版 agent 产品，源于 Qoder IDE 的 Quest 模式且与 IDE 并存、历史与记忆分开存储；用户委派称其「类 Codex 桌面版 agent」），`name` = `Qoder Desktop`，folder = [[STR-005]]，`install_url` = [[STR-008]]，`requires_cli` = False，tier2，agent metadata = `annotated`（应用内 Settings > Agent 管理本地/云端 agent，未发现项目级 agent 定义文件约定），命令表面共享 [[STR-011]]；`qodercli` = **Qoder CLI**（终端原生命令行 agent；用户委派称其「类 Claude Code 命令行 agent」；安装入口 macOS/Linux `curl -fsSL https://qoder.com/install | bash`、Windows PowerShell `irm https://qoder.com/install.ps1 | iex`、Windows CMD `curl -fsSL https://qoder.com/install.cmd -o install.cmd && install.cmd`），`name` = `Qoder CLI`，folder = [[STR-005]]，`install_url` = [[STR-009]]，`requires_cli` = True（CLI 存在性检查语义：缺失时以安装 URL 提示并支持 `--ignore-agent-tools` 跳过；二进制/入口名以既有 dated 记录 `qodercli` 与官方文档 `qoder` 双重来源记录为 Assumption，见 A-12），tier1，agent metadata = `render` 目标 [[STR-012]]；`qoder-ide` = **Qoder IDE**（AI 原生 IDE，官方文档确认内置编程智能体、Rules/Commands/MCP/Plugins、AGENTS.md 兼容；「基于 VS Code 二次开发」来自用户委派陈述，官方已抓取页面未明示上游血统，按 Assumption 记录），`name` = `Qoder IDE`，folder = [[STR-005]]，`install_url` = [[STR-010]]，`requires_cli` = False，tier2，agent metadata = `render` 目标 [[STR-012]]；三键 MUST 同时登记于 `AGENT_CONFIG`、`_OFFICIAL_ASSISTANT_KEYS`、`_ASSISTANT_TIERS`、命令/指令/agent 映射、能力矩阵与文档矩阵。
- **FR-011**: Qoder 家族的共享面与差异 MUST 按官方证据钉死并显式成文：共享面——三者项目目录均为 [[STR-005]]（folder 唯一性守卫 MUST 按家族共享例外更新，允许三键同取 `.qoder/`；该目录存在时 `detect_configured_assistants` 输出三个家族 key 而非漏报/误报）；命令目录均为 [[STR-011]]，`.md` 文件，frontmatter `description`（Desktop 与 CLI 文档明示；IDE 文档列项目命令目录与 `description`/正文形态，共享目录按一份生成集服务三者）；命令参数占位继续采用现有 `$ARGUMENTS` 约定并在文档声明其为 Spec Kit 既有约定而非 Qoder 文档保证（官方 CLI/Desktop 文档未文档化占位替换）；skills 目录共享 `.qoder/skills` 符号链接（CLI/IDE 有官方 Skills 文档；Desktop 按共享 `.qoder/` 处理记为 Assumption）；指令/规则——`qodercli` 加载根 [[STR-006]] 与 `.qoder/rules/**/*.md` 为加性上下文、`AGENTS.local.md` 为项目本地私有、`.qoder/project_rules.md` 不是 CLI 来源；`qoder-ide` 支持 `.qoder/rules/**/*.md` 并与 `AGENTS.md` 兼容（冲突时 rules 优先），旧 `.qoder/project_rules.md` 为旧格式；`qoder` Desktop 未发现项目级指令文件约定；agent 定义——`qodercli` 与 `qoder-ide` 共享项目级 `.qoder/agents/*.md`（frontmatter `name` 决定名称、`*.md` 文件名均合法；既有 `{slug}.agent.md` 命名继续有效），`qoder` Desktop 为应用内管理（annotated）；共享目标 [[STR-012]] 的 render 映射 MUST 只发出 CLI 与 IDE 官方文档均列出的字段（`name`、`description`、`model`（来自 model-tier）、`tools`（来自 capability-tools list）、`skills`（来自 skills list）），CLI 独有字段 `maxTurns`（run-turn-budget）与 `color`（display-color）MUST NOT 写入该共享目标且计为 unmapped（`_QODER_AGENT_COLORS` 随之移除）；`render-agents` 合法值集恰为 `qodercli`、`qoder-ide`（两者渲染同一共享产物，幂等），Desktop 的 `qoder` 以 annotated 拒绝；三者历史与记忆关系（Desktop 与 IDE 分开存储、支持从 IDE/Codex 等导入数据）MUST 写入差异说明；文档 MUST 在 `docs/reference/cli/` 的 Qoder 三页与 `docs/reference/cli/supported-agent-tools.md` 给出覆盖形态、入口 URL、CLI 检查语义、目录/命令/指令/规则/agent/skills/历史记忆的差异表，并标注官方来源与 2026-12-24 捕获日期及 Assumption。
- **FR-012**: 现有 `qoder` key 的兼容与迁移 MUST 唯一裁决为「按产品名重新指派 + 显式迁移文档，不留别名」：旧 `qoder`（name `Qoder CLI`、requires_cli True、install_url `https://qoder.com/cli`）语义整体迁移到新 key [[STR-003]]，`qoder` 重新成为 Qoder Desktop 的 key（name `Qoder Desktop`、requires_cli False、install_url [[STR-008]]）；不保留 `qoder`→CLI 的隐式别名、不新增 `qoder-desktop` 之类第二命名；因为三者共享 `.qoder/`、`.qoder/commands`、`.qoder/agents` 与 `AGENTS.md`/规则别名，既有 `.qoder/` 工作区在新语义下继续可用且 MUST NOT 被清理为遗留物；`--ai qoder` 之后选择 Desktop（同一 `.qoder/` 表面、不检查 CLI），旧 CLI 用户 MUST 在 README/installation/docs 迁移说明与 `docs/reference/cli/qoder-cli.md` 中被明确指导改用 `--ai qodercli`；`render-agents --ai qoder` 由原来的合法值变为拒绝，迁移说明 MUST 指导改用 `--ai qodercli` 或 `--ai qoder-ide`；被移除的三产品无任何迁移别名；迁移说明 MUST 记录旧/新 key 语义对照与生效日期（2026-12-24）。

- **FR-013**: 六键 profile 与派生映射 MUST 完整、自洽、可机器检查：每个 key 在 `get_assistant_profile` 中 MUST 暴露 `key`、`name`、`folder`、`install_url`、`requires_cli`、`tier`、`command_directory`、`command_format`、`arg_format`、`skills_symlink`、`officially_supported=True`；取值为：`codex`（Codex CLI，`.codex/`，`https://github.com/openai/codex`，requires_cli True，tier1，`.codex/commands`，`md`，`$ARGUMENTS`，instructions `AGENTS.md`，ignore `.codexignore`，skills symlink `.codex/skills`，agent annotated）、`qodercli`（按 FR-010/FR-012，`.qoder/commands`，`md`，`$ARGUMENTS`，frontmatter description，instructions `AGENTS.md` + `.qoder/rules/**/*.md`，skills symlink `.qoder/skills`，agent render）、`deepseek-harness`（按 FR-007/FR-008，`.dsh/skills`，`SKILL.md` 目录包，arg_format 空/无，frontmatter `name`+`description`，instructions `AGENTS.md`，无 ignore，无 skills symlink，agent annotated）、`hermes`（Hermes Agent，`.hermes/`，install_url None，requires_cli True，tier2，`.hermes/commands`，`md`，`$ARGUMENTS`，instructions `HERMES.md`，无 ignore，skills symlink `.hermes/skills`，agent annotated）、`qoder`（按 FR-010/FR-012，`.qoder/commands` 共享，`md`，`$ARGUMENTS` 既有约定，frontmatter description，instructions 无已证实映射/annotated，无 ignore，skills symlink `.qoder/skills`，agent annotated）、`qoder-ide`（按 FR-010/FR-011，`.qoder/commands` 共享，`md`，`$ARGUMENTS` 既有约定，frontmatter description，instructions `AGENTS.md` 兼容 + `.qoder/rules/**/*.md` rules 优先，无 ignore，skills symlink `.qoder/skills`，agent render 共享）；`_ASSISTANT_COMMAND_FRONTMATTER` MUST 含 Qoder 三键（description 必填文档依据）；DeepSeek Harness 的 SKILL.md frontmatter 规则按 FR-008 由生成器实现；无 ignore 的键 `_IGNORE_FILE_MAP.get(key)` MUST 返回空且 init 不生成 ignore 文件；`codex` 的 `.codexignore` 与 `hermes` 的 `HERMES.md` 保持既有行为；profile 一致性 MUST 由守卫对 owner 表与派生表交叉断言（含六键闭集、顺序、唯一名称、允许家族共享 folder）。
- **FR-014**: 指令生成与符号链接兼容模型 MUST 收敛到受支持面：`scripts/bash/generate-instructions.sh`、`templates/instructions-template.md`、`.specify/shared/workflow/symlink-model.md`、`.specify/instructions.md`、`scripts/python/sanitize-utils.py` 的 `COMPAT_SYMLINKS`/`COMPAT_SYMLINK_EXPECTATIONS`、`scripts/bash/research-project.sh` 的排除清单 MUST 收敛为仅支持受支持键的别名：根 `AGENTS.md`（用于 codex/qodercli/qoder-ide/deepseek-harness 的 AGENTS.md 风格指令）、`QODER.md`、`HERMES.md`、`.qoder/project_rules.md` 与 `.qoder/rules/instructions.md`（Qoder IDE 旧/规则目录别名；CLI 对 rules 别名加性读取），以及仍受支持的 `.codex/skills`、`.hermes/skills`、`.qoder/skills` 目录别名；MUST NOT 再创建或期望 `CLAUDE.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md`、`.claude/project_rules.md` 以及 `.github/skills`、`.claude/skills`、`.opencode/skills` 别名；`templates/instructions-template.md` 的 Runtime & Symlink 段与 Supported Agents 行 MUST 改为六键口径；`.specify/instructions.md` MUST 经刷新/同步更新为六键口径与新的别名模型（不得手改不一致）；生成指令脚本不得再清理/声明已移除产品的别名为活配置；迁移引擎 `compat-links` 维度对上述废弃别名按 FR-005 的枚举规则处理。
- **FR-015**: 仓库自身 dogfooding 产物与工程自用文件 MUST 按两个帽子裁决收敛：仓库作为框架自产物的已移除产品 dogfooding 项（`.claude/agents`、`.claude/commands`、`.claude/project_rules.md`、`.claude/skills`、`.github/agents`、`.github/prompts`、`.github/copilot-instructions.md`、`.github/skills`、`.opencode/agents`、`.opencode/command`、`.opencode/instructions.md`、`.opencode/skills`、根 `CLAUDE.md`、`.claudeignore`）MUST 从工作树移除且不再由脚本/生成器重建；`.claude/settings.local.json` 与 `.qoder/settings.local.json` 是本地设置文件而非框架自产模板，MUST NOT 被擅自删除；Qoder 产物（`.qoder/agents`、`.qoder/commands`、`.qoder/project_rules.md`、`.qoder/rules/instructions.md`、`.qoder/skills`、根 `QODER.md`）MUST 保留，其中 `.qoder/agents/*.agent.md` MUST 按 FR-011 的共享字段映射经渲染管线重渲染并由 `.specify/agents/.render-manifest.json` 记录（不得手改作为第二真源），旧 `maxTurns`/`color` 字段从共享产物消失；`AGENTS.md`、`HERMES.md` 别名保留；框架源改动（`src/`、`templates/`、`shared/`、`scripts/`、`skills/`、`docs/` 等）MUST 经 `scripts/python/sync-mirrors.py` 生成 `.specify/` 运行时镜像（`--check` 零漂移、不手改镜像），镜像与仓库 dogfooding 变更不得混入无关文件。
- **FR-016**: Live 文档、模板与词汇表 MUST 收敛且遵守 One Source of Truth：`README.md`、`docs/tutorials/installation.md`、`docs/tutorials/quickstart.md`、`docs/concepts/overview.md`、`docs/concepts/spec-driven.md`、`docs/concepts/vibe-coding.md`、`docs/reference/commands/instructions.md`、`docs/reference/cli/` 全部页面（删除三篇被移除产品页、更新 `codex-cli.md`/`hermes-agent.md`/`qoder-cli.md`、更新 `supported-agent-tools.md`、新增 `deepseek-harness.md`/`qoder.md`/`qoder-ide.md`）、`docs/reference/skills/` 的对应页面、`templates/instructions-template.md`、`.specify/instructions.md` 与 `.specify/glossary.md` 中**关于当前支持集/支持产品**的 live 声明 MUST 与 FR-002/FR-010/FR-011 一致：支持矩阵恰六行且 key/name/tier/folder/CLI 要求/official source 与 owner 相符；Qoder 三产品差异与共享面按 FR-011 成文；DeepSeek Harness 按 FR-008/FR-009 成文；旧 `qoder`=CLI 的陈述与「当前只有旧六工具」类陈述 MUST 更新或改为指向 `AGENT_CONFIG` 的指针（glossary 既有 user 词条按 `.specify/shared/workflow/glossary.md` 协议处理，冲突则记录不静默覆盖）；历史 dated 文档/历史词条正文不回改；文档 MUST client-neutral、不复制 owner 闭集表格（矩阵为文档投影并由守卫对照 owner）。
- **FR-017**: 受影响测试 pin 与守卫 MUST 被识别、同趟更新并不被削弱：最小受影响集合 MUST 至少覆盖 `tests/fixtures/ai_tools_support.py`、`tests/unit/test_ai_tools_support_matrix.py`、`tests/unit/test_tier_classification.py`、`tests/integration/test_ai_tools_init_all_assistants.py`、`tests/integration/test_ai_tools_multi_assistant_coexistence.py`、`tests/integration/test_ai_tools_instruction_preservation.py`、`tests/contract/test_agent_render.py`、`tests/contract/test_agent_render_migration.py`、`tests/contract/test_agent_surface_docs.py`、`tests/contract/test_capability_matrix_contract.py`、`tests/contract/test_cleanup_obsolete_assets.py`、`tests/contract/test_render_trigger_cli.py`、`tests/contract/test_tool_mapping.py`、`tests/contract/test_codex_init_contract.py`、`tests/contract/test_hermes_init_contract.py`、`tests/unit/test_qoder_bootstrap.py`、`tests/contract/test_qoder_command_frontmatter.py`、`tests/unit/test_init_summary_tiers.py`、`tests/contract/test_skills_symlink_regression.py`、`tests/unit/test_ensure_symlink.py`、`tests/unit/test_sanitize_checks_migration.py`、`tests/unit/test_sanitize_checks_index.py`、`tests/unit/test_migrate_planner.py`、`tests/contract/test_migrate_engine_contract.py`、`tests/contract/test_sdd_diffusion.py`、`tests/contract/test_line_registration_wiring.py`、`tests/contract/test_agent_dispatch_mechanism.py`、`tests/conftest.py` 与 `tests/fixtures/` 中旧支持集夹具；仅被移除行为专用的测试（如 Copilot/Claude/opencode 专用 layout、ignore、command 生成测试）MUST 删除或改指向保留行为，用户可感知的保留行为断言 MUST 更新而非删除/跳过/放宽；新增守卫 MUST 覆盖：六键闭集与顺序、被移除/未知 key 写入前拒绝（init 与 render-agents）、旧遗留物清理（未改动移除 / 手改保留并上报 / 用户文件与目录保留 / 幂等 / migrate 计划同源）、Qoder 家族 folder 共享例外与三键检测、Qoder 共享 agent 渲染字段集（不含 maxTurns/color）与合法 render 键集、DeepSeek Harness config/init/skill bundle/无 arg 占位/无伪造命令目录/annotated render 拒绝、指令别名生成器与 sanitize 兼容清单、docs 支持矩阵六行与 owner 对照；至少一次变异演练（如恢复被移除 key、向共享目标注入 `color`、为 DSH 伪造 `.dsh/commands`）MUST 使具名守卫转红后复原；测试执行 MUST 经唯一入口 `SPECKIT_PYTHON` 约定的 `scripts/bash/run-tests.sh`（定向单节点/文件用 `--serial`、一般小集用 `--workers 4`，requirements 阶段文档型记 E3 `not-run-docs-only`，严禁 `--full`；后续 implement 全量仅按 136 两槽位约定启动基线槽位）。
- **FR-018**: 生命周期载体与注册表 MUST 正确落账且不回退他线：新建 `.specify/features.md` 第 138 数据行（`Status: Draft`、Feature Details 指向 `.specify/features/138-agent-support-rebalance.md`、Spec Path 指向 `.specify/specs/138-agent-support-rebalance/requirements.md`、Last Updated 2026-12-24 记录 requirements 落账要点）与 `.specify/features/138-agent-support-rebalance.md`（`**Status**: Draft`），并把 `**Total Features**` 表头与数据行同趟从 131 更新为 132（base 实测 131 数据行 / `**Total Features**: 131`，与 brief 前提一致）；MUST NOT 改动 022/123/124/128/131/135/136/137 等既有 Feature 行的 `Status` 或详情内容；`Related Feature` 按固定身份登记为 138；本阶段 MUST NOT 修改任何 plan-owned 文件（plan.md、research.md、data-model.md、contracts/、quickstart.md、feature-ref.md）、不实现 CLI/模板/文档/测试改动、不切分支、不建删 worktree、不 push。
- **FR-019**: requirements 阶段 MUST 落盘并留痕（只做本阶段）：只就地填写 `.specify/specs/138-agent-support-rebalance/requirements.md`（`Related Feature` 138、`**Status**: Draft`、`**Flow Class**: execution`、`**Flow Type**: -`、`**Input**` 逐字）、生成 `.specify/specs/138-agent-support-rebalance/checklists/requirements.md`、新建 Feature 138 两载体；`test-evidence/` 下 MUST 落 `verbatim-check.txt`、`flow-class-lookup-before.txt`、`flow-class-lookup.txt`、`requirements-validator.txt`、`pre-analyze.txt`、`decomposition-plan.txt`、`overlap.txt`、`measurements-2026-12-24.txt`、`candidate-binding.txt`、`scaffold.txt`、`dirty-file-baseline.txt`、`external-facts-2026-12-24.txt`、`gitignore-gate.txt`、`requirements.jsonl`；wrap-up MUST 按 `.specify/skills/internal/create-requirements/SKILL.md` 的 `## Wrap-up` 落 Run Determination / Exec Quant / Feedback Record / Threshold Notice（非阻塞、不外发）/ Token Reflection（不虚构数值）/ Close-out（含 closeout receipt 于 `.specify/retention/closeout/`），unit-id `skill:create-requirements`、run_id `r20261224T025726Z-138a`，缺源参数如实 `not_evaluated`；本阶段不跑测试套件，E3 记 `not-run-docs-only`（六字段 JSONL，stage_base=`9c5b6398f784ecbb6fd8066d29ea4b632d539d79`）；提交按显式路径分组（产物提交与 wrap-up 记录提交），绝不 `git add -A`/`.`，不提交缓存或他线文件，不还原既有脏文件，不 push。
- **FR-020**: 范围闭合 MUST 以可判定的包含式声明表达（细节与复算命令见 SC-011）：基线参照物为 feature base 提交 `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`；比较单元为仓库根相对路径变更集（`git diff --name-only <base>` ∪ `git ls-files --others --exclude-standard`）逐路径归类；允许差异集 MUST 由具名来源机械导出：plan Expected Artifact Set 固定快照（`test-evidence/eas-snapshot-<sha>.txt`，含 list_sha256）∪ 规格子树证据类（`.specify/specs/138-agent-support-rebalance/` 下 requirements/checklists/test-evidence/notes/checkpoints/journal/verification/coverage-baseline/baseline-failed.txt 与 review 后 closure 槽位名单 final-failed*.txt）∪ 生命周期目标类（`.specify/features.md` 138 行与 Total Features 计数、`.specify/features/138-agent-support-rebalance.md`）∪ 阶段 wrap-up 记录类（`.specify/session/`、`.specify/feedback/`、`.specify/exec-quant/records/`、`.specify/retention/closeout/` 下本线新建文件）∪ plan 声明的既有文件原地更新/删除/新增类（`src/specify_cli/__init__.py`、`templates/`、`shared/`、`scripts/`、`skills/`、`docs/`、`README.md`、`tests/`、仓库 dogfooding 移除路径与重建的 `.specify/` 镜像/`.specify/instructions.md`、`.qoder/` 重渲染产物等，由 plan Fact Impact Sweep 列出精确集合）；允许集之外变更路径数 MUST 为 0；允许集内 MUST 满足结构不变量（六键闭集单一 owner、无第二支持集/表、无伪造 DSH 命令目录/ignore、共享 `.qoder/agents` 不含 CLI 独有字段、镜像不手改、历史档案未改、无 push、主仓与他线未触碰）；MUST 给出推翻/失败条件与可复算命令；MUST NOT 使用「其余/未受影响」等未定义聚合词。
- **FR-021**: 非目标与硬边界 MUST 保持不变：不 push、不切分支、不建删 worktree、不写主仓或其他 worktree、不还原主仓 426 个未提交运行时副本改动、不写状态脊（只读引用 `STATE_SPINE_PATH`）；不新增第七个官方支持 key、不保留被移除三键的半支持或隐式别名；不新增第二套支持表/注册表/数据库/服务/调度器/缓存/持久索引/第三方运行依赖；不改变 `manage-agents` 宿主 CLI 配置技能、会话导出器或通用 JS 分析器的既有行为边界（只按 FR-006 界定其非支持声明）；不回溯改写历史旧 specs/archive/history/feature 行/dated evidence；不重写无关文档；不改既有 `/speckit.*` 命令模板语义与目录结构；不引入新的常驻 instructions 顶层节；不联网运行时（仅事实核实在 requirements 阶段完成并留证据）；保持 Python `>=3.8` 与既有 CLI 参数语法兼容。
- **FR-022**: 外部事实核实与假设纪律 MUST 成立（覆盖 Qoder 三产品与 DeepSeek Harness）：所有产品事实 MUST 来自官方来源并在 `test-evidence/external-facts-2026-12-24.txt` 与文档中记录 URL、抓取/访问日期 2026-12-24 与关键引文/摘要；官方来源清单至少覆盖 DeepSeek 官方产品页与开发文档（技能/命令/工作区/配置目录）、Qoder 官方产品页三条 URL 与 docs.qoder.com 的 CLI/IDE/Desktop 子代理、命令、规则、概览页面；无法从官方来源证实或仅来自用户委派的陈述（Qoder IDE 的 VS Code 二次开发血统、Qoder Desktop 的指令文件约定、DeepSeek Harness 的默认指令候选文件名/agent 文件约定/ignore/项目命令目录、CLI 二进制名双来源）MUST 写入 Assumptions 并在文档标注为假设/未发现，MUST NOT 编造或把非官方原型仓库当权威；文档来源摘要 MUST 为原创摘要 + 链接，不复制供应商正文；官方事实与本规格裁决冲突时按 fast-fail 停在本层上报而非静默改判。

### 六键支持矩阵（FR-002 / FR-013 展开；取值 owner 为 `AGENT_CONFIG` 与同名派生表）

| Key | Name | 入口/安装 URL | requires_cli | Tier | Folder | 命令表面（目录 / 文件 / 占位） | 指令/规则 | ignore | skills 链接 | Agent 元数据 |
|-----|------|---------------|--------------|------|--------|--------------------------------|-----------|--------|-------------|--------------|
| `codex` | Codex CLI | `https://github.com/openai/codex` | True | tier1 | `.codex/` | `.codex/commands/speckit.<stem>.md`；`$ARGUMENTS` | [[STR-006]] | `.codexignore` | `.codex/skills` | annotated |
| [[STR-003]] | Qoder CLI | [[STR-009]] | True | tier1 | [[STR-005]] | [[STR-011]]/`speckit.<stem>.md`；frontmatter `description`；`$ARGUMENTS`（Spec Kit 约定） | [[STR-006]] + `.qoder/rules/**/*.md` 加性 | — | `.qoder/skills` | render → [[STR-012]] `{slug}.agent.md`（共同字段） |
| [[STR-001]] | DeepSeek Harness | [[STR-007]] | False | tier2 | `.dsh/` | [[STR-002]]/`speckit-<stem>/SKILL.md`；无 `$ARGUMENTS` 替换契约 | [[STR-006]] 风格 | — | 无 | annotated |
| `hermes` | Hermes Agent | —（无 install_url） | True | tier2 | `.hermes/` | `.hermes/commands/speckit.<stem>.md`；`$ARGUMENTS` | `HERMES.md` | — | `.hermes/skills` | annotated |
| `qoder` | Qoder Desktop | [[STR-008]] | False | tier2 | [[STR-005]] | [[STR-011]] 共享 | 未证实（annotated） | — | `.qoder/skills` | annotated（应用内 Settings > Agent） |
| [[STR-004]] | Qoder IDE | [[STR-010]] | False | tier2 | [[STR-005]] | [[STR-011]] 共享 | [[STR-006]] 兼容 + `.qoder/rules/**/*.md`（rules 优先） | — | `.qoder/skills` | render → [[STR-012]] 共享 |

### Qoder 家族三产品差异与共享面（FR-010 / FR-011 展开）

| 维度 | `qoder` — Qoder Desktop | `qodercli` — Qoder CLI | `qoder-ide` — Qoder IDE |
|------|-------------------------|------------------------|--------------------------|
| 产品形态 | 独立桌面版 agent 工作台（类 Codex 委派端到端任务；源于 IDE 的 Quest 模式；与 IDE 并存） | 终端原生命令行 agent（类 Claude Code） | AI 原生 IDE（内置编程智能体；用户委派称基于 VS Code 二次开发，官方抓取页仅确认 AI 原生 IDE 形态，血统列为 Assumption） |
| 官方入口/安装 | [[STR-008]]；下载页 `https://qoder.com/download` | [[STR-009]]；安装脚本 `https://qoder.com/install`、`install.ps1`、`install.cmd` | [[STR-010]]；下载页同上；支持 macOS 12+/Windows 10+/Linux x64/ARM64（官方页面） |
| requires_cli / 检查语义 | False；不检查 CLI（桌面应用） | True；CLI 存在性检查失败时提示安装 URL 并支持 `--ignore-agent-tools` | False；不检查 CLI（IDE） |
| Tier | tier2 | tier1 | tier2 |
| 项目目录 | `.qoder/` | `.qoder/` | `.qoder/` |
| 命令表面 | [[STR-011]]（项目命令，`.md` + frontmatter `description`，文件名即命令名，子目录用 `:` 命名空间） | 同一 [[STR-011]]（文档明示项目/用户级命令与 `description`；子目录冒号命名空间） | 同一 [[STR-011]]（文档明示项目命令目录与描述/正文形态；共享目录按一份生成集服务） |
| 指令/规则 | 未发现项目级指令文件约定（Assumption）；指令映射不臆造 | [[STR-006]] 根指令 + `AGENTS.local.md` 私有 + `.qoder/rules/**/*.md` 加性；`.qoder/project_rules.md` 非 CLI 来源 | `.qoder/rules/**/*.md` + [[STR-006]] 兼容（冲突时 rules 优先）；旧 `.qoder/project_rules.md` 为旧格式 |
| Agent 定义表面 | 应用内 Settings > Agent 管理本地/云端 agent（annotated，无项目文件约定） | 项目级 `.qoder/agents/*.md`（frontmatter `name` 决定名称，`*.md` 合法；支持 tools/color/maxTurns/skills/mcpServers 等） | 同一 [[STR-012]] 共享（文档列 name/description/model/tools/skills/mcpServers；不列 color/maxTurns） |
| 共享 agent 渲染 | 不渲染（annotated；`render-agents --ai qoder` 拒绝） | `render-agents --ai qodercli` 写 [[STR-012]] `{slug}.agent.md`，仅共同字段 | `render-agents --ai qoder-ide` 写同一 [[STR-012]]，同一共同字段（与 CLI 幂等共享） |
| skills 表面 | `.qoder/skills` 共享链接（Assumption：按共享 `.qoder/` 处理） | `.qoder/skills`（Skills 文档） | `.qoder/skills`（Skills 文档） |
| 历史与记忆 | 与 IDE 分开存储（官方概览明示），支持数据导入 | CLI 会话/记忆规则见官方文档 | IDE 记忆/Rules 独立；与 Desktop 历史/记忆分离 |
| 旧 key 语义 | 新 `qoder` 语义（2026-12-24 起） | 旧 `qoder` CLI 语义迁移到本 key | 新增 key |

### DeepSeek Harness 事实与假设边界（FR-007 / FR-008 / FR-009 展开；verified 2026-12-24）

| 事项 | 官方已核实事实（来源） | 假设/保守处理（Assumption） |
|------|------------------------|-----------------------------|
| 产品与许可 | DeepSeek Harness（dsh），DeepSeek 官方开源（MIT）、公开预览；构建于 Cordis「一切皆插件」；桌面应用或经代码启动 Web UI（官方产品页 [[STR-007]]） | 预览期 API/行为可能演进，文档不承诺稳定性 |
| 安装/入口 | 桌面 macOS（Apple silicon，macOS 13+）/Windows（64-bit，Windows 10+）；`npx @deepseek-ai/dsh web`（需 Node.js，官方页）；源码 `git clone https://github.com/deepseek-ai/deepseek-harness` | 不将 npx/桌面之外的分发渠道视为官方；`requires_cli=False`（桌面应用不需要 CLI，npx 为可选路线） |
| 配置目录 | `DSH_HOME` 或 `~/.dsh`（`settings.yaml`）；官方 config-catalog 多处明示（官方开发文档） | 不发明项目级配置文件或 `.deepseek/` 目录 |
| 技能表面 | 项目根发现 `<projectRoot>/.dsh/skills`（rank 100）与 `<projectRoot>/.agents/skills`（rank 200）；用户 `<dshHome>/skills`；kebab-case 名称；目录包 `<name>/SKILL.md` 或平文件 `<name>.md`；frontmatter 支持 `user-invocable`/`disable-model-invocation`（官方 subsystems/skills） | 命令以 user-invocable skill bundle 交付是 Spec Kit 的适配裁决；不虚构 `.dsh/commands` |
| 命令表面 | 人类 slash 命令由 `dsh-commands` 插件注册表提供（`name` 小写无斜杠、`description`、可选 `input.hint`/`attachments`、handler）；未文档化项目级自定义命令文件目录或 `$ARGUMENTS` 占位（官方 subsystems/commands） | 命令文件目录与参数占位按 FR-008 保守定，文档标注未文档化 |
| 指令文件 | `dsh-agent-instructions` 在 agent 自身 cwd 下发现 AGENTS.md 风格指令文件，支持同目录候选列表（官方 config-catalog/workspace） | 默认候选文件列表以 AGENTS.md 为主；精确默认候选集未抓取逐项核实，记为 Assumption；`_INSTRUCTIONS_FILE_MAP` 映射 [[STR-006]] |
| Agent 定义表面 | 官方文档有 agent preset / subagent 子系统与插件机制；未见项目级 agent 定义文件目录约定（官方子系统页） | annotated（静默跳过），不猜测项目路径；不渲染不声称支持 |
| ignore 文件 | 官方文档未见项目级 ignore 文件约定 | 不创建 `.dshignore`，`_IGNORE_FILE_MAP` 无条目 |
| 非官方原型 | 无（本机 `/storage/project/cloud-native-ai/dsh-superagent-prototype` 自述「Research prototype for reference only, not an official DeepSeek product」） | 仅作线索，MUST NOT 作为权威来源或文档依据 |

### 变更记录（本特性移除/新增路径；dated record，不参与 live-path 检查）

| 类别 | 路径 |
|------|------|
| 删除的 per-tool 文档 | `docs/reference/cli/claude-code.md`、`docs/reference/cli/github-copilot.md`、`docs/reference/cli/opencode.md`、`docs/reference/skills/claude.md`、`docs/reference/skills/copilot.md` |
| 新增的 per-tool 文档 | `docs/reference/cli/deepseek-harness.md`、`docs/reference/cli/qoder.md`、`docs/reference/cli/qoder-ide.md` |
| 删除的仓库 dogfooding 框架产物 | `CLAUDE.md`、`.claude/`（除 `settings.local.json` 外）、`.github/agents`、`.github/prompts`、`.github/copilot-instructions.md`、`.github/skills`、`.opencode/`、`.claudeignore` |
| 保留的仓库产物 | `QODER.md`、`AGENTS.md`、`HERMES.md`、`.qoder/`（重渲染 agent 并更新）、`.claude/settings.local.json`、`.qoder/settings.local.json` 等非框架自产本地文件 |
| 移除的模板资产 | `templates/claudeignore-template` |
| 移除的测试 | `tests/unit/test_copilot_layout.py`、`tests/unit/test_claude_command_generation.py`、`tests/unit/test_claude_ignore_policy.py`、`tests/integration/test_claude_validation.py`、`tests/integration/test_claude_refresh.py` 等仅覆盖被移除行为的用例（由 plan Fact Impact Sweep 列出完整集） |
| 新增 spec 子树 | `.specify/specs/138-agent-support-rebalance/`（requirements、checklists、test-evidence、wrap-up 记录）、`.specify/features/138-agent-support-rebalance.md`、`.specify/features.md` 138 行 |

### Key Entities *(include if requirement involves data)*

- **Official Support Set（官方支持集）**：恰六个有序 key `codex`、`qodercli`、`deepseek-harness`、`hermes`、`qoder`、`qoder-ide`；唯一 owner `AGENT_CONFIG` / `_OFFICIAL_ASSISTANT_KEYS`；所有派生映射、文档矩阵与测试 pin 是其投影（FR-002、FR-013）。
- **Agent Profile（代理画像）**：每键的 `key`/`name`/`folder`/`install_url`/`requires_cli`/`tier`/`command_directory`/`command_format`/`arg_format`/`skills_symlink`/agent 元数据模式（render/annotated）；六键取值表见上（FR-013）。
- **Removed Provider（被移除提供方）**：`claude`、`copilot`、`opencode`；支持表与生成逻辑中不存在，仅允许历史记录、obsolete 注册表与拒绝/清理测试出现；调用必须写入前拒绝（FR-003、FR-004、FR-006）。
- **Legacy Artifact（升级遗留物）**：被移除 key 的框架自产命令文件、期望的兼容别名符号链接、与退役模板摘要一致的 `.claudeignore`、渲染清单中未改动的旧渲染 agent 文件；按枚举式清理/归档规则处置，用户内容与目录零触碰（FR-005）。
- **DeepSeek Harness Entry（DeepSeek Harness 条目）**：key [[STR-001]]、name `DeepSeek Harness`、folder `.dsh/`、install_url [[STR-007]]、requires_cli False、tier2、命令表面 [[STR-002]] 的 user-invocable skill bundle、arg 占位无、指令 [[STR-006]]、无 ignore、无 skills 链接、agent annotated（FR-007、FR-008）。
- **Qoder Family Product（Qoder 家族产品）**：`qoder`（Desktop）、`qodercli`（CLI）、`qoder-ide`（IDE）三者；共享 `.qoder/`、[[STR-011]]、[[STR-012]]（仅 CLI/IDE）、`.qoder/skills`；差异见差异表；旧 `qoder` 语义迁移见 FR-012（FR-010…FR-012）。
- **Shared Qoder Agent Surface（Qoder 共享 agent 表面）**：[[STR-012]] `{slug}.agent.md`，CLI 与 IDE 共用；只发共同字段（`name`/`description`/`model`/`tools`/`skills`），CLI 独有 `maxTurns`/`color` 不写入并计 unmapped（FR-011、FR-015）。
- **Symlink Alias Set（兼容别名集）**：仅受支持面别名（`AGENTS.md`、`QODER.md`、`HERMES.md`、`.qoder/project_rules.md`、`.qoder/rules/instructions.md` 与 `.codex`/`.hermes`/`.qoder` 的 skills 链接）；由指令生成器、sanitize 期望与迁移引擎共享同一受支持口径（FR-014）。
- **Product Comparison Table（Qoder 差异表）**：文档化的三产品差异与共享面表，带官方来源与日期；支持矩阵六行与差异表是文档投影，由守卫对照 owner（FR-011、FR-016）。
- **Source Evidence Record（来源证据）**：`test-evidence/external-facts-2026-12-24.txt` 与文档来源注记，记录官方 URL、访问日期与已核实/假设分类（FR-009、FR-022）。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 官方支持集关闭为六键且 profile 自洽可判定：`AGENT_CONFIG` 与 `_OFFICIAL_ASSISTANT_KEYS` 恰含 `codex`、`qodercli`、`deepseek-harness`、`hermes`、`qoder`、`qoder-ide` 六键且顺序为 Tier 1（codex、qodercli）在前、Tier 2（deepseek-harness、hermes、qoder、qoder-ide）在后；六键 profile 的 name/folder/install_url/requires_cli/tier/command_directory/command_format/arg_format/skills_symlink 逐项等于 FR-013 与六键支持矩阵；tier1 集合恰为 {codex, qodercli}、tier2 为其余四键；folder 唯一性守卫允许 Qoder 家族共享 `.qoder/` 且其余键互异；`get_official_assistants()` 返回同序列表；六键之外无官方 key（承载：FR-002、FR-013；证据指针：owner 表与 `get_assistant_profile` 输出、六键 profile 守卫与矩阵测试输出） **Path**: final
- **SC-002**: 移除 opencode / GitHub Copilot / Claude 且无半支持可判定：三键不在 `AGENT_CONFIG`、`_OFFICIAL_ASSISTANT_KEYS`、tiers、命令/指令/ignore/agent 映射、渲染合法键集、初始化命令生成分支或 `docs/reference/cli/` per-tool 页面/矩阵/README/installation/概念页/指令模板/`.specify/instructions.md` 的 live 支持声明中；`specify init --ai claude|copilot|opencode` 与任意未知 key、`specify render-agents --ai <removed|qoder|codex|hermes|deepseek-harness>` 在任何写盘前非零退出并输出点名错误与六键合法列表；交互默认项为受支持 key 且 `specify check` 只遍历六键；live 三键出现仅限历史记录、obsolete 注册表与负向测试；`templates/claudeignore-template` 与三篇移除文档消失，`templates/vscode-settings.json`/`codexignore-template` 与受支持面保留（承载：FR-003、FR-004、FR-006；证据指针：拒绝命令读数、表/分支扫描、文档检索与守卫测试输出） **Path**: final
- **SC-003**: 升级遗留物处置与 migrate 同源可判定：夹具工作区含三被移除 key 的旧生成命令、期望别名符号链接、与退役模板摘要一致的 `.claudeignore`、渲染清单登记且未改动的旧 agent 文件，同时含用户自写文件、手改渲染文件与目录；init 刷新后仅未改动框架自产项被移除，手改/用户项与目录保留并在 attention/report 点名；`.claudeignore` 被改内容时保留；非符号链接或指向他处的同名文件保留；migrate dry-run 列出同一集合、apply 归档而非删除；连续运行幂等；既有 obsolete 资产语义不回归；Qoder 共享 `.qoder/` 产物不被清理（承载：FR-005；证据指针：清理夹具矩阵、migrate 计划/应用对比、attention 报告与二次运行读数） **Path**: final
- **SC-004**: DeepSeek Harness 支持端到端可判定：`AGENT_CONFIG["deepseek-harness"]` 为 {name: DeepSeek Harness, folder: .dsh/, install_url: https://www.deepseek.com/en/harness/, requires_cli: False}，tier2，纳入官方键；`copy_local_templates`/init 在 `requires_cli` 为 False 时跳过 CLI 检查，创建 `.dsh/` 与每个 canonical command stem 的 `.dsh/skills/speckit-<stem>/SKILL.md`（frontmatter `name: speckit-<stem>`、来自模板的 `description`、`user-invocable: true`），不创建 `.dsh/commands`/`.dshignore`/`.dsh/skills` 符号链接；arg_format 为空且文档不声明 `$ARGUMENTS` 替换；指令映射为 `AGENTS.md`；`_AGENT_METADATA_MAPPING["deepseek-harness"]` 为 annotated 且 `render-agents --ai deepseek-harness` 按非渲染拒绝；命令覆盖统计对 DSH 达 100%；文档新增 DSH 页面/矩阵行/README/安装引用且每条产品事实带官方来源与 2026-12-24 日期或 Assumption，研究原型未被引用为权威（承载：FR-007、FR-008、FR-009、FR-022；证据指针：config/init 夹具输出、生成文件检查、render 拒绝读数、覆盖统计与文档检索） **Path**: final
- **SC-005**: Qoder 家族三产品显式支持与差异可判定：`AGENT_CONFIG`/官方键中含 `qoder`（Qoder Desktop：requires_cli False、tier2、install_url `https://qoder.com/zh/qoder`、annotated）、`qodercli`（Qoder CLI：requires_cli True、tier1、install_url `https://qoder.com/zh/cli`、render）、`qoder-ide`（Qoder IDE：requires_cli False、tier2、install_url `https://qoder.com/zh/ide`、render）；三者 folder 均为 `.qoder/`；`render-agents` 合法值为 {qodercli, qoder-ide} 且两者写同一 `.qoder/agents/{slug}.agent.md`（幂等），输出 frontmatter 仅含共同字段 `name`/`description`/`model`/`tools`/`skills`，不含 `maxTurns`/`color`（CLI 独有字段计 unmapped），`render-agents --ai qoder` 拒绝；support matrix 恰六行含三行 Qoder；`docs/reference/cli/` 的 Qoder 三页与矩阵存在覆盖形态、入口、CLI 检查语义、目录/命令/指令与规则/agent 表面/skills/历史记忆的差异表并带官方来源与 2026-12-24 日期（VS Code 血统与 Desktop 指令约定记为 Assumption）；DESKTOP 与 IDE 历史/记忆分开存储的官方事实写入说明（承载：FR-010、FR-011、FR-016、FR-022；证据指针：三键 profile、render 产物字段检查、幂等重跑对比、文档差异表核对） **Path**: final
- **SC-006**: 旧 `qoder` key 迁移与共享目录行为可判定：文档/README/installation/`docs/reference/cli/qoder-cli.md` 明示 2026-12-24 起 `qoder`=Desktop、`qodercli`=CLI、`qoder-ide`=IDE，旧 `--ai qoder`（CLI semantics）迁移到 `--ai qodercli`、旧 `render-agents --ai qoder` 迁移到 `qodercli`/`qoder-ide`；无隐式别名把 `qoder` 映射到 CLI；`--ai qoder` 不触发 CLI 检查、`--ai qodercli` 触发 CLI 检查（缺失时提示安装 URL 与 `--ignore-agent-tools`）；`.qoder/` 存在时 `detect_configured_assistants` 返回三个家族 key；既有 `.qoder/` 命令/agent/别名在升级时不被清理；folder 唯一性测试按家族例外更新且仍断言非家族唯一性（承载：FR-004、FR-010、FR-012、FR-013；证据指针：三键 init/detect 夹具输出、文档迁移说明检索、folder 守卫输出） **Path**: final
- **SC-007**: 别名、仓库 dogfooding 与镜像收敛可判定：`scripts/bash/generate-instructions.sh` 生成且仅生成受支持别名（根 `AGENTS.md`、`QODER.md`、`HERMES.md`、`.qoder/project_rules.md`、`.qoder/rules/instructions.md` 与受支持 skills 链接），不生成 `CLAUDE.md`/`.github/copilot-instructions.md`/`.opencode/instructions.md`/`.claude/project_rules.md`/`.github/skills`/`.claude/skills`/`.opencode/skills`；`scripts/python/sanitize-utils.py` 的 COMPAT 清单与 `scripts/bash/research-project.sh` 排除清单同步；仓库工作树不含被移除产品的框架自产 dogfooding 路径，保留 `.claude/settings.local.json`/`.qoder/settings.local.json`、Qoder 产物与受支持根别名，`.qoder/agents` 经渲染重生成并只含共同字段；`.specify/instructions.md` 刷新为六键口径；`scripts/python/sync-mirrors.py --check` rc 0 且 `shared/` 与镜像逐字节一致（承载：FR-014、FR-015、FR-016；证据指针：生成器输出目录清单、仓库路径存在性检查、渲染产物检索、mirror check 输出与 instructions 检索） **Path**: final
- **SC-008**: Live 文档、指令模板与词汇表支持声明一致可判定：`README.md`、`docs/tutorials/installation.md`、`docs/tutorials/quickstart.md`、`docs/concepts/overview.md`、`docs/concepts/spec-driven.md`、`docs/concepts/vibe-coding.md`、`docs/reference/commands/instructions.md`、`docs/reference/cli/` 全部存活页面（矩阵 + 6 篇 per-tool 页）、`docs/reference/skills/` 对应页、`templates/instructions-template.md`、`.specify/instructions.md` 与 `.specify/glossary.md` 均不再把被移除三产品列为当前受支持，亦不再写「当前只有旧六工具」或「`qoder`=CLI」的当前态陈述；支持矩阵六行与 owner 逐项一致（由守卫对照）；Qoder 三产品差异表与 DeepSeek Harness 来源/假设表存在且来源日期为 2026-12-24；历史 dated 文档与历史词条正文未改；文档不复制 vendor 正文且不引入未授权常驻 instructions 节（承载：FR-006、FR-009、FR-016、FR-022；证据指针：文档/glossary 检索输出、矩阵对照守卫与 docs 差异检查） **Path**: supporting
- **SC-009**: 测试 pin、守卫更新与测试效率可判定：受影响 pin 集合（FR-017 列举）同趟更新，移除特性专用测试删除或改指向，保留行为断言未删除/跳过/放宽；新增守卫覆盖六键闭集与顺序、旧/未知 key 写入前拒绝、遗留物清理与 migrate 同源及幂等、Qoder 家族 folder 例外与三键检测、Qoder 共享 render 字段集与合法 render 键集、DeepSeek Harness 命令 bundle/arg 占位/annotated/无伪造目录、别名生成器与 sanitize 清单、支持矩阵六行对照；至少一次具名变异演练转红后复原；定向测试经 `scripts/bash/run-tests.sh`（`--serial` 或 `--workers 4`）运行通过；requirements 阶段文档型记 E3 `not-run-docs-only` 且未运行 `--full`（承载：FR-017、FR-019；证据指针：唯一入口守卫输出、变异记录、pin 更新清单与 `test-evidence/requirements.jsonl`） **Path**: supporting
- **SC-010**: 生命周期载体与阶段边界可判定：`.specify/features.md` 含 138 行且 `Status: Draft`、Feature Details 指向 `.specify/features/138-agent-support-rebalance.md`、Spec Path 指向 `.specify/specs/138-agent-support-rebalance/requirements.md`；该详情存在且 `**Status**: Draft`；`**Total Features**` 表头值与数据行数相等（base 实测 131 行 / 131，加 138 行后为 132 行 / 132）；022/123/124/128/131/135/136/137 等既有行与详情状态未变；`requirements.md` 的 `Related Feature` 为 `Feature ID: 138`、`Feature Name: Agent Support Rebalance（代理支持集再平衡）`、`**Status**: Draft` 为作者标注、`**Flow Class**: execution`、`**Flow Type**: -`；本阶段未创建/修改任何 plan-owned 文件、未提交/还原既有脏文件、未切分支/建删 worktree/写主仓/写状态脊/不 push（承载：FR-018、FR-019；证据指针：features.md/detail/requirements 字段读取、`test_registry_completeness.py::test_c3_features_header_count_matches_rows` 口径核对与 git 状态基线） **Path**: supporting
- **SC-011**: 委托保真与范围闭合可判定：① `**Input**` 唯一比较窗口 payload 与 canonical 逐字节相等——310 字符 / UTF-8 440 字节 / SHA-256 `e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a`（复算见 `test-evidence/verbatim-check.txt`），保留原语言、原标点与空格；② 范围闭合按封闭清单声明五要件：基线参照物 = feature base 提交 `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`；比较单元 = 仓库根相对路径变更集（`git diff --name-only <base>` ∪ `git ls-files --others --exclude-standard`）逐路径归类；允许差异集来源 = plan Expected Artifact Set 具名成员（`test-evidence/eas-snapshot-<sha>.txt` 固定并含 `list_sha256`）∪ 规格子树证据类 ∪ 生命周期目标类 ∪ 阶段 wrap-up 记录类 ∪ plan 声明的既有文件原地更新/删除/新增类（由 Fact Impact Sweep 列出精确成员）；允许集之外变更路径数 MUST 为 0；允许集内结构不变量：无第二支持集/表、无伪造 DSH 命令目录/ignore、共享 Qoder agent 文件不含 `maxTurns`/`color`、镜像未手改、历史档案未改、既有脏文件未提交未还原、无 push；③ 推翻/失败条件：窗口提取失败、长度/哈希/逐字节比对失败、出现允许集外路径或结构化扫描命中禁止项；④ 复算命令：按上列集合逐路径归类（违规 0）并对照 EAS 快照、dirty-file 基线、verbatim-check 复算（承载：FR-001、FR-020；证据指针：上述证据文件与变更集归类/结构化扫描输出） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: `AGENT_CONFIG`/`_OFFICIAL_ASSISTANT_KEYS`/派生表读取、`get_assistant_profile` 输出、六键 profile 守卫与矩阵测试输出。
- **SC-002 Source**: 旧/未知 key 的 init 与 render-agents 拒绝命令读数；表/分支/文档检索；`docs/reference/cli/` 页面清单与仓库路径检查；守卫测试输出。
- **SC-003 Source**: 清理夹具矩阵（未改动/手改/用户文件/目录/幂等）、migrate dry-run 计划与 apply 归档对比、attention 报告输出。
- **SC-004 Source**: `AGENT_CONFIG["deepseek-harness"]` 读取；`copy_local_templates` 夹具输出与 `.dsh/skills/speckit-<stem>/SKILL.md` 文件检查；覆盖统计；`render-agents` 拒绝读数；文档来源/假设检索。
- **SC-005 Source**: 三键 profile 读取；`render-agents --ai qodercli|qoder-ide` 产物字段与幂等重跑对比；`render-agents --ai qoder` 拒绝读数；文档差异表与官方来源检索。
- **SC-006 Source**: 三键 init/detect 夹具输出、文档迁移说明检索、folder 唯一性守卫输出。
- **SC-007 Source**: 指令生成器临时项目输出清单；仓库 dogfooding 路径存在性检查；`.qoder/agents` 渲染产物检索；`sync-mirrors.py --check` 输出；`.specify/instructions.md` 检索。
- **SC-008 Source**: 文档与 glossary 检索输出；支持矩阵对照 owner 守卫；docs 差异检查与历史档案对照 `git diff`。
- **SC-009 Source**: `scripts/bash/run-tests.sh` 定向/小集测试输出、变异演练记录、pin 更新清单、`test-evidence/requirements.jsonl` E3 行。
- **SC-010 Source**: `.specify/features.md`/`.specify/features/138-agent-support-rebalance.md`/requirements.md 字段解析输出、`test_registry_completeness.py::test_c3_features_header_count_matches_rows` 口径核对、`git status` 基线。
- **SC-011 Source**: `test-evidence/verbatim-check.txt`（310 字符 / 440 字节 / SHA-256 `e7a4aa7e…`）、EAS 快照、dirty-file 基线、变更集归类与结构化扫描输出。

## Assumptions

- **A-01 委托原文与语言**：派发 brief §1 的用户委托原文及其语言为 canonical；`**Input**` 逐字承载（FR-001），310 字符 / UTF-8 440 字节 / SHA-256 `e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a`；FR/SC 是可判定解读而非替代；六组 Commission Fidelity 台账见 Overview，无静默丢弃。
- **A-02 类别判定（execution）**：主交付物包含被机器执行的 CLI 支持集契约与生成产物（`AGENT_CONFIG`/profile、init 写入前拒绝、命令与 agent 渲染输出、清理决策函数、指令生成器与测试守卫），验收由守卫测试、命令退出码与生成文件检查判定；按 `flow-class-definitions.md` § 判据判为 `execution`；`**Flow Type**` 写 `-`。
- **A-03 固定身份与生命周期**：Feature ID `138`、slug `agent-support-rebalance`、spec 目录 `.specify/specs/138-agent-support-rebalance`、分支 `138-agent-support-rebalance`（base `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`）为派发固定身份；本阶段新建 Feature 138 行与详情（`Draft`），不占用/推导其他编号；`create-new-requirements.sh` 在活 worktree 会扫描到已存在的分支 `138-agent-support-rebalance` 而把编号推到 139 并尝试切分支，因此按 brief 固定身份在无 `.git` 的沙箱视图（放一份 137 占位规格，编号上限 137）运行同一脚本，得到 `BRANCH_NAME=138-agent-support-rebalance` / `FEATURE_NUM=138`，再落到固定目录；读数见 `test-evidence/scaffold.txt`。
- **A-04 注册表计数**：base 实测 `.specify/features.md` 131 数据行 / `**Total Features**: 131`（最大 ID 137，缺失号 54/66/67/104/121/133），与 brief 所述一致；新增 138 行后同趟更新为 132 数据行 / `**Total Features**: 132`；不改动其他既有特性行状态。
- **A-05 六键闭集与顺序裁决**：支持集关闭为 `codex`、`qodercli`、`deepseek-harness`、`hermes`、`qoder`、`qoder-ide`（Tier 1 在前：`codex`、`qodercli`；Tier 2 在后：`deepseek-harness`、`hermes`、`qoder`、`qoder-ide`）；不再新增其他 key；Tier 定义沿用 owner 语义（Tier 1 = 常见 CLI 形态；Tier 2 = 非 CLI 形态/平台/IDE/桌面 agent，验证面较窄）。
- **A-06 移除与拒绝裁决**：三键从全部支持面移除；任何不在 `AGENT_CONFIG` 的 key（含三键）在 `init`/`render-agents` 写入前非零退出并显式点名不受支持/已移除、列出合法六键；无兜底通用生成分支可达；交互默认项为受支持 key（首项 `codex`）；不保留迁移别名或半支持。
- **A-07 升级清理裁决**：在既有 obsolete framework asset 决策函数中增加三被移除 key 的枚举遗留物；只清/归档未改动的框架自产生成命令、期望符号链接、与退役模板摘要一致的 `.claudeignore`、渲染清单登记且哈希未变的旧 agent 文件；目录、用户文件、手改文件一律保留并上报；init 与 migrate 共用同一决策函数（migrate 归档优先）；操作幂等；Qoder 共享表面与既有 obsolete 语义不动。
- **A-08 DeepSeek Harness 配置裁决**：key `deepseek-harness`、name `DeepSeek Harness`、folder `.dsh/`、install_url `https://www.deepseek.com/en/harness/`、requires_cli False（桌面应用无需 CLI，`npx @deepseek-ai/dsh web` 为可选路线）、tier2（公开预览、桌面优先、验证面较窄）；官方事实来源与日期见 A-19。
- **A-09 DeepSeek Harness 命令表面与占位裁决**：因官方文档将人类 slash 命令定义为 `dsh-commands` 插件注册表且未给项目级命令文件目录，命令以项目级 user-invocable skill bundle 交付：`.dsh/skills/speckit-<stem>/SKILL.md`（kebab-case 名称、frontmatter `name`/`description`/`user-invocable: true`）；不伪造 `.dsh/commands`；`$ARGUMENTS` 占位裁决为「无」（`arg_format` 空、无运行时替换契约，文档不宣称替换）；模板正文中 `$ARGUMENTS` 字样的最终渲染处置归 plan（Q-01），但不得产生「已替换」声明；命令覆盖统计识别 skill bundle 目录。
- **A-10 DeepSeek Harness 其它表面裁决**：指令映射 `AGENTS.md`（官方 `dsh-agent-instructions` 的 AGENTS.md 风格；默认候选列表未逐项抓取，假设以 AGENTS.md 为主）；无 ignore 文件（不创建 `.dshignore`）；不创建 `.dsh/skills` 符号链接（避免生成物写入 canonical `.specify/skills` 冲突）；agent 元数据 annotated（未发现项目级 agent 定义文件约定，静默跳过）；`render-agents --ai deepseek-harness` 按非渲染拒绝；研究原型仓库仅作线索不作权威。
- **A-11 Qoder 家族 key/形态裁决**：`qoder` = Qoder Desktop（name `Qoder Desktop`、`.qoder/`、`https://qoder.com/zh/qoder`、requires_cli False、tier2、annotated）；`qodercli` = Qoder CLI（name `Qoder CLI`、`.qoder/`、`https://qoder.com/zh/cli`、requires_cli True、tier1、render）；`qoder-ide` = Qoder IDE（name `Qoder IDE`、`.qoder/`、`https://qoder.com/zh/ide`、requires_cli False、tier2、render）；三者共享 `.qoder/` 为官方事实决定的设计，folder 唯一性 pin 改为家族例外（非家族键仍唯一）。
- **A-12 Qoder 共享面/差异/来源裁决**：共享 `.qoder/commands`（md、frontmatter description、`$ARGUMENTS` 为 Spec Kit 既有约定而非 vendor 文档保证）、`.qoder/skills` 符号链接（Desktop 按共享 `.qoder/` 处理记为 Assumption）、`.qoder/agents` 由 CLI 与 IDE 官方文档确认共享（2026-12-24 复核两条官方来源），Desktop 为应用内 Settings > Agent 管理（annotated）；共享 agent 渲染只发两产品都文档化的字段 `name`/`description`/`model`/`tools`/`skills`，CLI 独有 `maxTurns`/`color` 不写入共享目标并计 unmapped（`_QODER_AGENT_COLORS` 移除）；保留 `{slug}.agent.md` 文件名（官方明示文件名不定义名称、`*.md` 合法）；指令约定按官方差异（CLI: AGENTS.md + `.qoder/rules/**/*.md` 加性 + `AGENTS.local.md` 私有、`.qoder/project_rules.md` 非 CLI 来源；IDE: `.qoder/rules/**/*.md` + AGENTS.md 兼容、rules 冲突优先；Desktop 未证实）；Qoder IDE 的 VS Code 二次开发血统来自用户委派陈述，官方已抓取页面仅确认 AI 原生 IDE/Rules/Commands/MCP/Plugins，血统记为 Assumption；CLI 二进制名同时记既有 dated 记录 `qodercli` 与官方文档命令 `qoder`，检查语义以 requires_cli True 为准，二进制名映射归 plan（Q-01）并在文档披露双来源。
- **A-13 Qoder 旧 `qoder` key 迁移裁决**：`qoder` 重新指派为 Desktop，旧 CLI 语义迁移到 `qodercli`，IDE 为 `qoder-ide`；不保留 `qoder`→CLI 隐式别名、不另造 `qoder-desktop`；既有 `.qoder/` 工作区内容在新语义下继续有效且不判为遗留物；`render-agents --ai qoder` 不再合法，迁移说明指导改 `qodercli`/`qoder-ide`；文档迁移说明带生效日期 2026-12-24。
- **A-14 别名与脚本收敛裁决**：受支持别名集 = 根 `AGENTS.md`、`QODER.md`、`HERMES.md`、`.qoder/project_rules.md`、`.qoder/rules/instructions.md` 与 `.codex/skills`、`.hermes/skills`、`.qoder/skills`；移除别名 = `CLAUDE.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md`、`.claude/project_rules.md`、`.github/skills`、`.claude/skills`、`.opencode/skills`；`generate-instructions.sh`、`templates/instructions-template.md`、`shared/workflow/symlink-model.md`、`.specify/instructions.md`、`sanitize-utils.py` 兼容清单、`research-project.sh` 排除清单同步；`templates/vscode-settings.json` 与 `configure_vscode_settings` 保留为通用设施，`claudeignore-template` 移除。
- **A-15 仓库 dogfooding 与镜像裁决**：框架自产的被移除产品 dogfooding 路径删除（见变更记录），非框架自产本地设置 `.claude/settings.local.json`/`.qoder/settings.local.json` 保留；Qoder 产物保留并按新映射重渲染 `.qoder/agents/*.agent.md`（manifest 为记录源，不手改）；框架源改动经 `sync-mirrors.py` 投影 `.specify/` 镜像且 `--check` 零漂移；历史档案与状态脊/主仓不触碰。
- **A-16 文档/词汇表收敛裁决**：支持矩阵与 per-tool 页（新增 DSH/Qoder/Qoder IDE、更新 Codex/Hermes/Qoder CLI、删除三移除页）为文档投影并带来源/日期；README/installation/quickstart/concepts/commands 文档/instructions 模板/`.specify/instructions.md` live 声明收敛；glossary 的 `Qwen Code CLI` 词条当前态支持集陈述按 `.specify/shared/workflow/glossary.md` 协议更新为指向 `AGENT_CONFIG` 或新六键（user 词条冲突时记录不静默覆盖）；历史 dated 正文不回改；删除页面不回缀 `.bak`（git 历史即备份）。
- **A-17 测试 pin 与测试纪律裁决**：FR-017 列举的最小受影响测试集与 `tests/fixtures/` 夹具同趟更新；仅移除特性专用测试删除/改指向；保留行为断言不削弱；新增守卫覆盖六项关键契约；至少一次变异演练；测试经 `scripts/bash/run-tests.sh` 唯一入口（定向 `--serial`/`--workers 4`，requirements 文档型 E3 `not-run-docs-only` 不跑 `--full`）；后续 implement 全量按 136 两槽位（baseline 落 `<spec-dir>/baseline-failed.txt`）。
- **A-18 支持面范围边界裁决**：本特性「支持」指 Spec Kit 官方 agent 集成面（`AGENT_CONFIG` 及其全部投影 + live 文档/模板/仓库自用产物/测试 pin）；`manage-agents` 宿主 CLI 配置技能、`archive-session` 等会话导出器适配器、`scripts/js/better-harness/` 通用分析器与 `docs/reference/history/` 历史记录不属该目录，可保留既有工具适配，但不得被引作官方支持三产品的证据；`shared/workflow/agent-configuration.md` 的 agent 感知指引属 live 支持面必须同步。若后续需要清理这些通用工具适配器，另开 SDD 运行裁决。
- **A-19 外部事实来源与日期**：所有产品事实以 2026-12-24 抓取的官方来源为准，证据落 `test-evidence/external-facts-2026-12-24.txt`；DeepSeek Harness 来源：https://www.deepseek.com/en/harness/ 、https://github.com/deepseek-ai/deepseek-harness 、https://deepseek-harness.github.io/deepseek-harness/en/guide/quickstart 及官方开发参考 subsystems/skills、commands、workspace、config-catalog；Qoder 来源：https://qoder.com/zh/qoder 、https://qoder.com/zh/cli 、https://qoder.com/zh/ide 与 docs.qoder.com 的 /cli/subagent、/extensions/subagent、/cli/commands、/user-guide/commands、/user-guide/rules、/qoder/overview、/qoder/commands、/qoder/custom-agents；官方页面未确认或仅来自用户委派的主张逐条记为 Assumption（A-10/A-12/A-13）；本机研究原型不作权威；文档原创摘要不复制 vendor 正文。
- **A-20 阶段边界与 wrap-up 裁决**：requirements 阶段只产 requirements、checklist、Feature 138 Draft 两载体、test-evidence 与 wrap-up 记录；不实现 CLI/模板/文档/测试修改、不改 plan-owned 文件、不改既有 spec/他线/主仓/状态脊；不切分支/建删 worktree/不 push；wrap-up 按 unit-id `skill:create-requirements`、run-id `r20261224T025726Z-138a` 执行 Run Determination / Exec Quant / Feedback Record / Threshold Notice（非阻塞不外发）/ Token Reflection（不虚构数值）/ Close-out；缺源参数如实 `not_evaluated`；并发读数 requested=24 / effective=1 / effective_reason=single-unit；产物提交与 wrap-up 记录提交按显式路径分组，绝不 `git add -A`/`.`。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CLI 官方支持集契约与初始化/命令/agent/清理引擎（`AGENT_CONFIG` 及派生映射、`init`、`render_agents`、obsolete 决策函数） | in-scope | 本特性 | 不适用（仓内代码交付） | `src/specify_cli/__init__.py` | 六键闭集与 profile 一致、旧/未知 key 写入前拒绝、遗留物清理与 migrate 同源幂等、DeepSeek Harness 与 Qoder 家族三键行为逐项由夹具与守卫验证（SC-001、SC-002、SC-003、SC-004、SC-005、SC-006） | FR-002, FR-003, FR-004, FR-005, FR-007, FR-008, FR-010, FR-011, FR-012, FR-013 | EP-001, EP-006 |
| RS-002 | 指令模板/生成脚本/文档/词汇表与 symlink 兼容模型投影 | in-scope | 本特性 | 不适用（仓内文档与脚本交付） | `scripts/bash/generate-instructions.sh` | 别名集只含受支持面、sanitize/research 清单同步、支持矩阵与三页 Qoder 差异表、DSH 来源/假设表与六键文档口径一致（SC-007、SC-008） | FR-009, FR-014, FR-016 | EP-006 |
| RS-003 | 仓库 dogfooding 产物收敛与 `.specify/` 镜像同步投影 | in-scope | 本特性 | 不适用（仓内工作树与镜像生成） | `scripts/python/sync-mirrors.py` | 被移除 dogfooding 路径移除、Qoder 产物保留并重渲染、非框架本地设置保留、`--check` 零漂移且镜像逐字节一致（SC-007） | FR-015 | EP-004, EP-006 |
| RS-004 | CPython 与 pytest 运行器（守卫收集、执行与基线比较） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（2026-12-24 只读实测）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 更新后的 guard/pin 经唯一入口运行（`--serial` / `--workers 4`），变异演练转红后复原，后续 implement 全量按 136 两槽位失败名相对基线零新增（SC-009） | FR-017 | EP-002, EP-005 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-001（委托原文逐字文本义务）由 SC-011 承载，不消费运行时能力；FR-006（历史只读与支持面范围边界）是治理约束，由 SC-002、SC-008 承载；FR-018（生命周期载体与注册表）是文档/治理交付，由 SC-010 承载；FR-019（requirements 阶段制品/证据/wrap-up）是过程交付，由 SC-009、SC-010 承载；FR-020（范围闭合包含式声明）是完成谓词，由 SC-011 承载；FR-021（非目标与硬边界）是约束，由 SC-005、SC-007、SC-010 承载；FR-022（外部事实核实与假设纪律）是文档/证据约束，由 SC-004、SC-005、SC-008 承载。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 本线 worktree 处于固定 base `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`、工作树干净，仓内既有 CLI/测试/文档/模板路径可读 | § 现状锚点（2026-12-24 实测 `git status --short` 空、分支 138、文件行/字节数记录；`test-evidence/dirty-file-baseline.txt`） | verified | — |
| EP-002 | 可用 CPython（≥3.8）与 pytest 经唯一入口离线运行更新后的守卫，无需新增第三方依赖 | § 现状锚点（`pyproject.toml` `requires-python = ">=3.8"`；`scripts/bash/run-tests.sh` 在位；CLI 依赖不变） | verified | — |
| EP-003 | 官方产品站点与开发文档在 2026-12-24 可访问并返回足够事实用于 DeepSeek Harness 与 Qoder 三产品核实 | § 现状锚点与 `test-evidence/external-facts-2026-12-24.txt`（已抓取官方产品页与 docs.qoder.com/DeepSeek 开发参考页） | verified | — |
| EP-004 | 镜像生成器覆盖 `shared/`、`scripts/` 等触达对子并可 `--check`/写入 | § 现状锚点（`scripts/python/sync-mirrors.py --check` rc 0，`shared/ == .specify/shared/` 153 文件逐字节一致） | verified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集更新后的 guard/pin 套件，且既有失败名可冻结为名字级基线 | 待 plan / implement 实测收集与基线冻结 | unverified | — |
| EP-006 | 现有 CLI、测试、文档、模板、指令脚本与仓库 dogfooding 路径可读写且不触及只读历史档案/主仓 | § 现状锚点（相关路径在位、可读；历史档案与主仓为隔离项） | verified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的既有特性，重点为 022 AI Tools Support 既有支持面、137/136 只读规格树、131/128/124/123 过程纪律、`manage-agents` 宿主配置边界），并按 owner 的三源抽取集逐条处置；022/136/137 规格树与状态只读，不得回溯改写。

## Shared Strings *(optional, recommended when any string-literal is consumed verbatim by tests, contracts, snippets, or source)*

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `deepseek-harness` | FR-002, FR-007 |
| `STR-002` | `.dsh/skills` | FR-008 |
| `STR-003` | `qodercli` | FR-002, FR-012 |
| `STR-004` | `qoder-ide` | FR-002 |
| `STR-005` | `.qoder/` | FR-010, FR-011 |
| `STR-006` | `AGENTS.md` | FR-008, FR-011 |
| `STR-007` | `https://www.deepseek.com/en/harness/` | FR-007 |
| `STR-008` | `https://qoder.com/zh/qoder` | FR-010, FR-012 |
| `STR-009` | `https://qoder.com/zh/cli` | FR-010 |
| `STR-010` | `https://qoder.com/zh/ide` | FR-010 |
| `STR-011` | `.qoder/commands` | FR-010, FR-011 |
| `STR-012` | `.qoder/agents` | FR-010, FR-011 |

**Citation convention**: FR、契约、任务与测试在引用上表字面量时写 `[[STR-NNN]]`，不再复制原文；`/speckit.analyze` 校验 `[[STR-NNN]]` 引用可解析；`AGENT_CONFIG` 与派生表是支持集的唯一 owner，文档矩阵为投影并有守卫对照，不另建字面量表。

## Open Questions

- **Q-01** DeepSeek Harness `SKILL.md` 命令 bundle 的精确渲染变换（frontmatter 除 `name`/`description`/`user-invocable` 外的字段、模板正文中 `$ARGUMENTS` 字样的最终处置、是否附带说明段）与 Qoder 家族共享 agent 渲染的 unmapped 报告细节、`qodercli` CLI 二进制检查名映射如何落定？ **Disposition**: `deferred` — owner `/speckit.plan`；timing plan 阶段按复用-first、既有命令渲染管线与官方技能/代理格式裁定；本规格已固定语义边界（DSH 命令表面为 `.dsh/skills/speckit-<stem>/SKILL.md`、arg 占位无、annotated render；Qoder 共享 `.qoder/agents` 仅共同字段、合法 render 键 qodercli/qoder-ide、requires_cli True 语义），仅余精确渲染与检查名映射归 plan；非阻塞。
- **Q-02** 升级遗留物注册表的精确数据结构（退役模板 legacy digest 的存放、render manifest 条目清理的原子顺序、migrate planner 的对应维度）与全量 Fact Impact Sweep（测试/文档/脚本/glossary 的完整命中集）如何落定？ **Disposition**: `deferred` — owner `/speckit.plan`；timing plan 阶段以实测 Fact Impact Sweep 与既有 obsolete 机制裁定；本规格已固定枚举规则与处置语义（FR-005、FR-017），仅余实现载体与完整命中清单归 plan；非阻塞。
- **Q-03** 若官方来源后续确认 Qoder Desktop 的项目级指令文件约定、DeepSeek Harness 的默认指令候选文件名或项目级 agent/ignore 约定，如何更新？ **Disposition**: `deferred` — owner 后续 `/speckit.clarify` / 新 dated 来源复核；timing 在获得新官方证据时；当前维持保守指定与 Assumption，不阻塞本阶段；非阻塞。

## Architecture

*本章只记录需求级上下文与边界；不定义或重复 FR/SC 条目，具体设计（代码结构、函数签名、注册表数据结构、完整测试清单）归 plan。每条断言可追溯到下方 FR/SC 或显式约束。*

- **参与者（Actors）**：框架维护者与贡献者（维护支持集与文档，FR-002、FR-016）；下游项目用户与 `specify` CLI 调用方（`init`/`render-agents`/`check` 的使用者，FR-004、FR-007、FR-010、FR-012）；升级旧工作区的既有项目（遗留物清理接收方，FR-005）；维护者运行的守卫与测试（FR-017）。
- **组件与边界**：CLI 支持集核心 `src/specify_cli/__init__.py`（`AGENT_CONFIG` owner、profile、命令/agent/清理/指令分支，FR-002…FR-005、FR-007、FR-008、FR-010…FR-013）；模板与文档面（`templates/instructions-template.md`、`docs/reference/cli/`、`docs/reference/skills/`、README/安装/概念页、`.specify/instructions.md`、`.specify/glossary.md`，FR-014、FR-016）；别名与镜像脚本面（`scripts/bash/generate-instructions.sh`、`scripts/python/sanitize-utils.py`、`scripts/bash/research-project.sh`、`scripts/python/sync-mirrors.py`，FR-014、FR-015）；仓库 dogfooding 产物面（`.qoder/` 保留与重渲染、被移除产品产物删除，FR-015）；外部事实证据（`test-evidence/external-facts-2026-12-24.txt` 与文档来源注记，FR-009、FR-022）；规格与生命周期面（`.specify/specs/138-agent-support-rebalance/`、`.specify/features.md`、`.specify/features/138-agent-support-rebalance.md`，FR-018…FR-020）。只读边界：历史 specs/archive/history/memory/session/dated evidence、状态脊、主仓、其他 worktree（FR-006、FR-021）。
- **需求级数据流**：用户经 `specify init --ai <key>` 选择六键之一 → 键校验（未知/被移除即失败，FR-004）→ 按 profile 生成/检查（requires_cli 分支、命令表面、指令别名、skills 链接、agent 渲染或 annotated，FR-007、FR-008、FR-010、FR-011、FR-013）→ upgrade 时按枚举决策清理/归档旧遗留物（FR-005）→ 仓库自身 dogfooding 与框架源经生成器投影到 `.specify/`（FR-014、FR-015）→ 文档/矩阵/词汇表投影与守卫核对（FR-016、FR-017）。
- **约束（Constraints）**：支持集单一 owner，禁止第二支持表（FR-002）；未知/被移除 key 写入前拒绝，无静默回退（FR-004）；cleanup 不删用户内容与目录（FR-005）；历史只读（FR-006）；外部事实官方来源 + Assumption（FR-009、FR-022）；Qoder 共享表面只发共同字段（FR-011）；仓库 dogfooding 两个帽子分清（FR-015）；不 push/不切分支/不写主仓/不写状态脊/不新增依赖（FR-018…FR-021）。

## Clarifications

<!--
This section will be populated by /speckit.clarify command with questions and answers.
Format: - Q: <question> → A: <answer>
-->



