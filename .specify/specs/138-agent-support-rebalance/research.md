# Research — 138-agent-support-rebalance（Agent Support Set Rebalance / 代理支持集再平衡）

**Feature**: 138-agent-support-rebalance → Feature 138 Agent Support Rebalance（代理支持集再平衡）
**Date**: 2026-12-24
**Scope**: Phase 0 实测研究（只读；所有命令以仓库根为相对基准，实测于 feature worktree `138-agent-support-rebalance`）；本文件只记录事实读数与设计裁决依据，不复制 requirements FR/SC 定义或契约条款正文。权威输入：`.specify/specs/138-agent-support-rebalance/requirements.md`（FR-001…FR-022 / SC-001…SC-011 / Clarifications Session 2026-12-24 CL-01…CL-05 / A-01…A-20 / RS-001…RS-004 / EP-001…EP-006）。

## 0. 方法、范围与证据路径

- **基线工作树**：分支 `138-agent-support-rebalance`，feature base `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`（= master HEAD at U0）；plan 阶段起点 HEAD `4fc43ced1`（clarify 记录提交）；工作树在 plan 写入前干净。
- **方法**：Read/Grep/Glob + 单次只读 Python 批量脚本 + 确定性门只读运行；未派发 Explore 子代理做整文件摘要（本仓代码与文档结构均已由脚本定位，读数可直接复算）。
- **未运行测试**：plan 阶段为文档型阶段，E3 记 `not-run-docs-only`（`test-evidence/plan.jsonl`）；未运行 pytest 套件、未运行 `--full`。
- **完整证据**：
  - 本文件 § M-01…M-16 为实测读数；
  - `test-evidence/fact-impact-sweep.txt` 为 Fact Impact Sweep 的 line-level 原始命中；
  - `test-evidence/plan-measurements.txt` 为只读度量摘要；
  - `test-evidence/overlap-plan.json` 为 `overlap-check.py` 机器输出（裁决落 `feature-ref.md` § Overlap）；
  - 外部事实证据沿用 requirements 阶段 `test-evidence/external-facts-2026-12-24.txt`（本阶段未抓取新官方证据；Q-03 仍 deferred）。

## 1. 实测读数（M-01…M-16）

### M-01 — Worktree、镜像与命令副本基线

- `git rev-parse HEAD` = `4fc43ced1…`（plan 起点）；feature base = `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`。
- `python3 scripts/python/sync-mirrors.py --check` → **rc 0**：
  - `templates/ == .specify/templates/`（23 files, byte-identical）
  - `skills/external/ == .specify/skills/`（540 files）
  - `skills/internal/ == .specify/skills/internal/`（163 files）
  - `agents/ == .specify/agents/templates/`（20 files）
  - `scripts/ == .specify/scripts/`（147 files）
  - `shared/ == .specify/shared/`（153 files）
  - 6 条 `projected[...] ok`（bash-version-guard 3 + python-version-bridge 3）。
- `python3 scripts/python/regen-command-copies.py --check` → **rc 0**（`OK: all per-tool command copies match the source templates.`）。
- MIRROR_PAIRS 实测（`scripts/python/sync-mirrors.py:93-99`）：`templates→.specify/templates`（排除 `commands`）、`skills/external→.specify/skills`（排除 `site`,`internal`）、`skills/internal→.specify/skills/internal`（排除 `site`）、`agents→.specify/agents/templates`、`scripts→.specify/scripts`（strict）、`shared→.specify/shared`。`.specify/templates/commands/` 为已退役镜像面（不在 pair 内）。

### M-02 — CLI 核心符号与行号（`src/specify_cli/__init__.py`，6424 行 / 245,484 字节）

| 符号 | 位置 | 现状 |
|---|---|---|
| `AGENT_CONFIG` | 72–109 | 旧六键 `claude,copilot,hermes,opencode,qoder,codex`；`qoder` = name `Qoder CLI`, folder `.qoder/`, install_url `https://qoder.com/cli`, requires_cli True |
| `NEUTRAL_AGENT_METADATA_KEYS` | 127+ | 9 个 renderable neutral key（name/description/user-invocable/disable-model-invocation/model-tier/capability-tools/skills/run-turn-budget/display-color）+ framework keys |
| `_OPENCODE_THEME_COLORS` / `_QODER_AGENT_COLORS` / `_OPENCODE_COLOR_HEX_MAP` | 388–420 | 旧渲染专用常量（随移除/收窄删除） |
| `_AGENT_METADATA_MAPPING` | 461–578 | qoder/claude/copilot/opencode = render；codex/hermes = annotated；`qoder` 行含 `run-turn-budget→maxTurns`、`display-color→color`（`_QODER_AGENT_COLORS`） |
| `_apply_agent_value_rule` | 423–458 | 通用 value_map/value_enum/value_re/value_int 判值 |
| `render_agents_for_tool` | 648–794 | 当前对 unknown / annotated 均返回零统计 stats；生成 real files、manifest、backup、prune；目标 `.qoder/agents/{slug}.agent.md` |
| `_OFFICIAL_ASSISTANT_KEYS` | 802–809 | 旧六键顺序 `claude,codex,qoder,opencode,hermes,copilot` |
| `_ASSISTANT_COMMAND_DIRS` | 812–819 | 旧六键平文件目录（copilot `.github/prompts`, claude `.claude/commands`, opencode `.opencode/command` 等） |
| `_ASSISTANT_EXTENSIONS` | 822–829 | copilot `prompt.md`；其余 `md` |
| `_ASSISTANT_COMMAND_FRONTMATTER` | 834 | `{"qoder"}` |
| `_ASSISTANT_ARG_FORMATS` | 837–844 | 旧六键均为 `"$ARGUMENTS"` |
| `OBSOLETE-ASSET-REGISTRY` 区域 | 861–983 | `_OBSOLETE_SKILLS` / `_OBSOLETE_SKILL_FILES` / `_OBSOLETE_COMMANDS` / `_OBSOLETE_TEMPLATES`；区域被 legacy-reference guardrail 视为 sanctioned |
| `_SKILLS_SYMLINK_ASSISTANTS` | 1019–1026 | 旧六键全集 |
| `_ASSISTANT_TIERS` | 1030–1037 | 旧 tier1 = claude/codex/qoder/opencode；tier2 = hermes/copilot |
| `get_official_assistants` / `get_assistant_profile` | 1040–1055 | profile 字段 key/name/folder/install_url/requires_cli/tier/command_directory/command_format/arg_format/officially_supported/skills_symlink；profile 目前无 agent metadata 字段（映射另由 `_AGENT_METADATA_MAPPING` 消费） |
| `InitializationResultSummary` | 1058–1150 | 含 `preserved` / `attention_required` / `configured_assistants` / `assistant_tiers` |
| `detect_configured_assistants` | 1241–1249 | 按 `_OFFICIAL_ASSISTANT_KEYS` 顺序，folder 存在即返回；共享 `.qoder/` 当前只返回 `qoder` 单 key |
| `get_canonical_command_stems` | 1257–1265 | `templates/commands/*.md` 排序 stem，当前 33 |
| `get_assistant_generated_commands` / `compute_command_coverage` | 1268–1308 | 只识别 `speckit.` 平文件（`.prompt.md/.md/.toml`）；不识别 `speckit-<stem>/SKILL.md` 目录包 |
| `_IGNORE_FILE_MAP` | 1320–1323 | `{claude: .claudeignore, codex: .codexignore}` |
| `_INSTRUCTIONS_FILE_MAP` | 1325–1332 | 旧六键映射（qoder→AGENTS.md, copilot→.github/copilot-instructions.md, opencode→.opencode/instructions.md, claude→CLAUDE.md, codex→AGENTS.md, hermes→HERMES.md） |
| `_check_instructions` / `_check_ignore_config` / `_check_skills_symlink` | 1350–1379 | 以映射表为准；无条目返回 `missing` |
| `generate_commands` | 1734–1962 | 读模板 frontmatter `description`/`short-description`/`classification`/`sh:`；去 scripts 段、抽取 body、替换 `{SCRIPT}`/`{ARGS}`/`__AGENT__`、`rewrite_paths`；marker 行 `AUTO-GENERATED from templates/commands/<stem>.md — do not edit; edit the source template, then run scripts/python/regen-command-copies.py`（有 classification 时追加 `[classification=...]`）；qoder 系前置 `---\ndescription: ...\n---`；输出固定 `speckit.<stem>.<ext>` |
| `ensure_specify_symlink` | 2075–2112 | 通用目录 symlink 工具，用于 skills links |
| `plan_obsolete_framework_asset_removals` | 2172–2234 | 纯决策函数，返回 `[{path,kind}]`；只覆盖 obsolete skills/files/templates/commands（含 active agent dir + fallback template） |
| `cleanup_obsolete_framework_assets` | 2237–2289 | 依决策执行删除（skill dir 用 `rmtree`；file/command 用 unlink），返回 removed paths；无 preserved 报告 |
| `copy_local_templates` | 2441–2910 | 写盘前未校验 `ai_assistant ∈ AGENT_CONFIG`；命令分支 2589–2648 为 copilot/opencode/qoder/claude/codex/hermes 显式 elif + else 通用 fallback（`copy_tree_with_rewrite` 到 `.specify/templates/commands`）；claude 分支复制 claudeignore 2663–2675、codex 分支复制 codexignore 2676–2685；末尾 cleanup 2853–2858；agent 渲染 2831–2851 仅 render 模式 |
| `detect_migrate_tool_surfaces` | 3487–3494 | 按 `_ASSISTANT_COMMAND_DIRS.items()` 检测存在目录，返回 assistant→rel（共享目录可返回多个 key） |
| `build_client_reference_tree` | 3515–3548 | init copy + 每个 detected surface `generate_commands` |
| `_migrate_obsolete_decisions` | 3803–3812 | 对 detected surfaces 的 assistant 并集调用 `plan_obsolete_framework_asset_removals`，按 path 去重；无 surface 时取 `_OFFICIAL_ASSISTANT_KEYS[0]` |
| `_migrate_obsolete_items` | 3815–3832 | 把 `{path,kind}` 转 `MigrateItem`（`archive`, `mechanism="archive"`） |
| `_migrate_plan_compat_links` | 4095–4153 | 依赖 `sanitize-utils.check_broken_symlinks` 与 `COMPAT_SYMLINKS`；期望目标由 `_migrate_compat_target_path` 推导 |
| `_migrate_plan_templates_generated` / `_migrate_plan_migration_residue` | 3964–3992 / 4173–4222 | 现有 obsolete kinds 分布在 `templates-generated`（obsolete-template/command/template）与 `migration-residue`（obsolete-skill-dir/file）；新 legacy kinds 需接入 |
| `init` 校验与分支 | 6047–6074 | `ai_assistant not in AGENT_CONFIG` → exit 1；错误消息 join `AGENT_CONFIG.keys()`（旧顺序）；交互默认项硬编码 `"claude"`（6060）；`requires_cli` 检查用 `check_tool(selected_ai)`（qodercli key 同名可行）；`--ignore-agent-tools` 仅跳过该检查 |
| `check` | 6250–6290 | 遍历 `AGENT_CONFIG.items()`；`check_tool(agent_key)`；IDE 类 requires_cli False 跳过 |
| `render_agents` | 6293–6327 | 当前 `row = _AGENT_METADATA_MAPPING.get(ai_assistant)`；非 render 报 `BadParameter`，消息 `unknown or non-render tool ...; legal values: ...`（无六键列表/原因/zero-write 断言）；摘要 `unmapped intents on <N> agent(s)` 无 distinct 键名 |

### M-03 — 现状命令/指令/agent 映射事实

- 旧官方六键：`_OFFICIAL_ASSISTANT_KEYS` 顺序 `claude,codex,qoder,opencode,hermes,copilot`；`AGENT_CONFIG` 字典顺序 `claude,copilot,hermes,opencode,qoder,codex`。
- `qoder` 单 key 现状：name `Qoder CLI`、folder `.qoder/`、install_url `https://qoder.com/cli`、requires_cli True、tier1、render 目标 `.qoder/agents`、`{slug}.agent.md`，字段含 `maxTurns`/`color`（`_QODER_AGENT_COLORS` 闭集）。
- 已删除三键现状：`claude` (CLAUDE.md / `.claudeignore` / `.claude/commands` / `.claude/agents/{slug}.md` / `.claude/skills`), `copilot` (`.github/prompts/*.prompt.md` / `.github/agents/*.agent.md` / `.github/copilot-instructions.md` / `.github/skills` / 根 `.copilotignore`, requires_cli False), `opencode` (`.opencode/command` / `.opencode/instructions.md` / `.opencode/skills`, render `.opencode/agents/{slug}.md`).
- 实测试验符号：`_INSTRUCTIONS_FILE_MAP` 旧 6 keys → 5 distinct files（codex/qoder 共享 AGENTS.md）；`_SKILLS_SYMLINK_ASSISTANTS` 旧 6 keys；`_ASSISTANT_TIERS` 旧 6 entries。
- `templates/commands/` 当前 33 个 canonical stems（全部 kebab-case，无下划线/大写；用于 DSH 正则验证与 legacy command 枚举基数 33 ∪ `_OBSOLETE_COMMANDS` 4 = 37）。

### M-04 — 指令别名与脚本现状

- `scripts/bash/generate-instructions.sh`（491 行）在 T010 段只创建**指令别名**（不创建 skills 目录链接）：`.github/copilot-instructions.md`（line 453）、`.qoder/project_rules.md`（462）、`.qoder/rules/instructions.md`（465）、`.claude/project_rules.md`（471）、`.opencode/instructions.md`（477）、根 `CLAUDE.md`（481）、`QODER.md`（482）、`AGENTS.md`（483）、`HERMES.md`（484）。skills 目录链接由 CLI `copy_local_templates` 按 `_SKILLS_SYMLINK_ASSISTANTS` 经 `ensure_specify_symlink` 创建（`src/specify_cli/__init__.py:2780-2825` 旧六键分支）；`sanitize-utils.py` 的 `COMPAT_SYMLINKS` 同时登记指令别名与 skills 链接（`.qoder/skills`/`.claude/skills`/`.github/skills`）。
- `scripts/python/sanitize-utils.py`（1160 行）`COMPAT_SYMLINKS`（115–119）当前 = `CLAUDE.md, QODER.md, AGENTS.md, .github/copilot-instructions.md, .github/skills, .qoder/skills, .claude/skills`；`COMPAT_SYMLINK_EXPECTATIONS`（122–130）= 各 link 所属 tool dir / `.specify/instructions.md`；`check_broken_symlinks`（554–575）用两张表 + 形形态检查。
- `scripts/bash/research-project.sh` 排除清单（104–108）含 `CLAUDE.md`, `QODER.md`, `AGENTS.md`, `.github/copilot-instructions.md`, `.specify/instructions.md`。
- `scripts/python/regen-command-copies.py`（164 行）`_tool_dirs` 当前遍历 `_ASSISTANT_COMMAND_DIRS.items()`，每个已存在目录一个 key；新 Qoder 三键共享 `.qoder/commands` 后同一 dir 会出现三个 key → 需按 resolved dir 去重（取官方顺序首 key，即 `qodercli`），并处理 DSH `SKILL.md` 目录包输出/漂移检查（当前 `glob("speckit.*")` 仅平文件；DSH 需要在专属分支/命中 `speckit-*` 目录包）。
- `scripts/python/seal-utils.py:302-307` `FACTORY_DOC_ROOTS` 与 `scripts/python/surface-interface-check.py:77-82` `TOOL_COPY_DIRS` 当前仍列 `.claude/commands` / `.github/prompts` / `.opencode/command`；两者是只读扫描根，随支持面收敛同步为当前已有目录（`.qoder/commands`；DSH 目录包不在 repo dogfooding 中出现，不影响 repo 扫描；其扫描逻辑跳过不存在目录）。
- `scripts/python/history-utils.py` (STORE_RESOLVERS claude/copilot/opencode 等)、`scripts/python/evidence-utils.py`、`scripts/python/exec-quant.py`、`scripts/python/execution-config.py`、`scripts/js/better-harness/*`、`skills/internal/archive-session/*`、`skills/internal/manage-agents/*` 均属**非支持集适配器**（FR-006/A-18）：保留其既有工具适配，不作为官方支持三产品的证据；本特性不修改其行为（记录于 feature-ref § overlap/边界）。

### M-05 — 仓库 dogfooding 产物与 .qoder 状态

- 跟踪路径统计（`git ls-files`）：
  - `.claude/` 61：`.claude/agents/` 25、`.claude/commands/` 33、`.claude/project_rules.md` (symlink)、`.claude/skills` (symlink)、`.claude/settings.local.json`。
  - `.github/` 60：`.github/agents/` 25、`.github/prompts/` 33、`.github/copilot-instructions.md` (symlink)、`.github/skills` (symlink)。（无 workflows；`.github` 其余跟踪项为 0。）
  - `.opencode/` 60：`.opencode/agents/` 25、`.opencode/command/` 33、`.opencode/instructions.md` (symlink)、`.opencode/skills` (symlink)。
  - `.qoder/` 76：`.qoder/agents/` 39、`.qoder/commands/` 33、`.qoder/project_rules.md`、`.qoder/rules/instructions.md`、`.qoder/skills` (symlink)、`.qoder/settings.local.json`。根 `AGENTS.md`、`CLAUDE.md`、`HERMES.md`、`QODER.md` 均 symlink → `.specify/instructions.md`；`.claudeignore` tracked（实测 562 字节，digest `b3f7e23d…`，与 base 退役模板摘要 `a2320c30…`/822 bytes **不同**）；`.copilotignore` tracked（实测 479 字节，Copilot 索引排除文件）。
- `.qoder/agents/` 39 文件均含 `maxTurns:` 和/或 `color:` 字段（实测 `withmax/color 39`）；`.specify/agents/.render-manifest.json` 当前 `version 1, tool qoder, rendered_at 20261215T042152Z, entries 28`（全部 `.qoder/agents/*`）；**11 个 unlisted observer agent（126…136）**在 `.qoder/agents/` 存在但不在 manifest，重渲染后将由 manifest 记录（39 entries）。
- `.qoder/commands/` 33 个文件均由旧 `qoder` key 生成，带 `---\ndescription: ...\n---` frontmatter + marker。若模板变化，重生成只改有对应模板变化的 copy（本 plan 只改 `agents.md`/`instructions.md`/`tools.md` 三个模板 → 对应 3 个 `.qoder/commands/speckit.{agents,instructions,tools}.md` 变化；`regen-command-copies.py --check` 必须对全部 33 通过）。
- `.claude/settings.local.json` 与 `.qoder/settings.local.json` 是 tracked 本地设置文件，不属框架自产模板，清理时保留（FR-005/FR-015）。
- base `templates/claudeignore-template` 摘要实测 = `a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8`（822 bytes；`git show 9c5b6398:... | sha256sum` 同值）；`.claudeignore` 当前 repo 文件 digest `b3f7e23d845c38f47a4fc92b62ce5393a7f86e72b85048e624c096ac608cdb55` → init cleanup 对 repo 现文件会判 `digest-mismatch` 保留；repo dogfooding 侧按 FR-015 直接删除该框架自产文件（两个帽子区分，见 R-14）。

### M-06 — 文档/模板/共享源现状（支持面声明与差异表缺口）

- `docs/reference/cli/` 当前 7 页（最终 live 仍 7 页：4 修改 + 3 新增，删 3；per-tool 6 页）：`claude-code.md`、`codex-cli.md`、`github-copilot.md`、`hermes-agent.md`、`opencode.md`、`qoder-cli.md`、`supported-agent-tools.md`。
  - `supported-agent-tools.md`（65 行）旧矩阵 6 行（claude/codex/qoder/opencode/hermes/copilot 旧 key/name/tier/URL），仅有 Qoder 一条 2026-10-08 surface note；`--ai` 语法行列旧六键。
  - `qoder-cli.md` 声明 `qoder` key 指向 CLI、`https://qoder.com/cli`；有 "Qoder CLI ≠ Qoder IDE" 段但无三产品差异表/Desktop/IDE 页。
  - `codex-cli.md` / `hermes-agent.md` 一致（FR-016 要求同趟核对/更新支持面引用）。
  - 缺 `deepseek-harness.md`、`qoder.md`、`qoder-ide.md`。
- `README.md`（60 行）line 48 旧支持列表 "Claude Code · Codex CLI · Qoder CLI · opencode · Hermes Agent · GitHub Copilot"；`docs/tutorials/installation.md`（190 行）line 9/37-42/64/135 旧支持与 symlink 说明；`docs/tutorials/quickstart.md` line 31-36/45/59-62/278/304/315 旧支持与路径；`docs/concepts/overview.md`（494 行）多处旧支持（22/46/92/115/176/201/202/243/326-328/383）；`docs/reference/commands/instructions.md` 别名与 support 描述（12/15/29/70-81）。
- 其他 live docs 支持声明：`docs/reference/commands/agents.md` 126–129 旧 agent format 清单；`docs/reference/agents/command-and-skills.md` 119-120/127 旧 render dirs + approved providers；`docs/reference/agents/templates-and-agents.md` 172-175 旧 agent dirs；`docs/reference/commands/tools.md` 23 术语示例；`docs/reference/skills/claude.md`、`copilot.md` 待删；`docs/reference/skills/qoder.md` 键名 `qoder` 待改 `qodercli`；`docs/reference/skills/sdd-project-setup.md` 21 目标 AI 工具旧六键。
- `docs/concepts/vibe-coding.md` 的 GitHub Copilot 提及为外部技术示例（非 Spec Kit 支持声明）→ 记录为 coincidental 保留；`docs/concepts/spec-driven.md` 无旧支持声明；`docs/concepts/prompt-to-graph.md` / `security.md` 的 Claude 为外部研究/安全来源引用 → 保留。
- `docs/reference/commands/history.md` / `session.md` 的 claude/opencode/copilot 是 `/speckit.history` `/speckit.session` 的宿主存储适配器表（FR-006 非支持集适配器）→ 保留并在 feature-ref 注明范围；`docs/reference/commands/tools.md` 术语示例将更新为当前示例。
- `templates/commands/` 旧提及（grep）：`agents.md:15` VS Code Copilot format 指令；`instructions.md:44` `.copilotignore`；`tools.md:30` Claude Code 示例；`session.md:20/31/50` host adapter 列表（保留并注明宿主适配器范围，FR-006）；`templates/plan-template.md:192` 旧 per-tool copy 示例；`templates/tools.md:9` / `templates/skills-template.md:64` 旧示例/路径。
- `templates/instructions-template.md` line 298 Supported Agents 旧列表；line 317 symlink 别名列表旧；`.specify/instructions.md` line 2 / 333 同文同步（live 自用文件，需经刷新/生成器更新）。
- `shared/workflow/agent-configuration.md`（旧 Claude/Copilot/opencode 检测与 per-agent 指引）；`shared/workflow/symlink-model.md`（旧别名与 Qoder shared 说明）；`shared/definitions/agent-definitions.md`（line 60/95/103 Host Registration Surface 旧 render 工具名与示例）；`shared/definitions/tool-definitions.md:31` 旧 AI agent CLI 列表；`shared/definitions/prompt-adherence-definitions.md:22` 旧兼容别名列表；`shared/definitions/dogfooding-definitions.md:134` 旧 `CLAUDE.md` 示例（以上为 live 语义文档，均随支持面收敛）。
- `docs/reference/skills/` 当前 13 文件（含 claude/copilot 待删、qoder.md 待改、sdd-project-setup.md 待改）。
- `shared/declarations/facts/executor-enumeration-roots.yaml` 的 `excluded_layers` 仍列旧生成目录：判定为**非支持声明**的历史排除路径（在升级工作区仍可能存在的旧产物应继续被排除于并发枚举之外），保持不动；`shared/definitions/subagent-definitions.md`/`external-dispatch-recipes.md`/`better-harness.md` 中的 claude 为外部宿主/派发适配示例，非支持集声明，保留不动（FR-006 非支持适配器边界）。

### M-07 — 测试 pin 实测（详见 Fact Impact Sweep 与 feature-ref）

- 测试树 `tests/` 含 2,459 tracked 文件（含 fixture/证据数据）；F-1…F-12 搜索命中摘要（F-10/F-11/F-12 为补齐的裸 key / split-dir / 支持 API 结构依赖组，见事实文件）：
  - F-1 官方 roster/tier/render 集合 pin：17 行 / 4 文件（`tests/fixtures/ai_tools_support.py`、`tests/unit/test_ai_tools_support_matrix.py`、`tests/unit/test_tier_classification.py`、`tests/contract/test_tool_mapping.py`）。
  - F-2 keyed helper 调用旧键：57 行 / 21 文件（含 4 个待删测试与多个待改写集成测试）。
  - F-3 旧 dogfooding 路径/别名期望：145 行 / 41 文件（其中约 25 个测试文件直接读取/断言旧 per-tool 副本或旧别名；其余为临时 fixture/resource-id/JS 分析器/历史 frozen diff 等 coincidental）。
  - F-4 旧 Qoder render 字段（maxTurns/color/unmapped/`--ai qoder`）：24 行 / 6 文件；affected 4（`test_agent_render.py`、`test_agent_render_migration.py`、`test_render_trigger_cli.py`、`test_agent_chain_guards.py`），`test_neutral_metadata_schema.py` / `test_roster_reporter_seat.py` 为 neutral key 词表 coincidental。
  - F-5 per-tool 副本计数/映射形状 pin：25 行 / 12 文件；affected 6（`test_status_digest.py`、`test_proactive_trigger_section.py`、`test_fast_fail_discipline.py`、`test_feedback_two_path_routing.py`、`test_migrate_distribution_assembly.py`、`test_migrate_engine_contract.py`；`test_checklist_gate.py` 的命中列 F-2/F-10/F-11），其余为注释/宿主配置 coincidental。
  - F-6 计数/Total Features：10 行 / 5 文件，均 coincidental（`len(_OFFICIAL_ASSISTANT_KEYS)==6` 仍成立；Total Features 断言为动态正则/临时夹具；无硬编码 132）。
  - F-7 新 token（`deepseek-harness` / `Qoder Desktop` / `.dsh/skills` / `qoder-ide`）：1 命中 / 1 文件（JS temp dir 前缀 `qoder-ide-`，coincidental）；前三个为零命中（显式 zero-hit reading）。
  - F-8 wording（Qoder CLI/Qoder Desktop/GitHub Copilot/Claude Code）：4 行 / 3 文件（`ai_tools_support.py` seed 文案、`test_initialization_result_summary.py` attention 字符串、`test_qoder_bootstrap.py` name 断言）；affected 2/3（fixture seed + qoder bootstrap name；summary 字符串 coincidental/可选更新）。
  - F-9 render-agents CLI 参数：8 行 / 2 文件（`test_render_trigger_cli.py`、`test_agent_chain_guards.py`）均 affected。
  - F-10 removed key 裸字面量：151 行 / 55 文件（affected 35 / coincidental 20；完整分类见 plan F-10）。
  - F-11 split-dir 组件：150 行 / 48 文件（affected 32 / coincidental 16；完整分类见 plan F-11）。
  - F-12 render/support API 与共享 surface 依赖：101 行 / 40 文件（affected 34 / coincidental 6；补齐零旧 token 的结构性 pin；完整分类见 plan F-12）。
- **受影响测试文件全集**（modify 81 / create 4 / delete 5）见 `feature-ref.md` § Pinned-test 影响面 与 `plan.md` EAS；每个文件的 current pin → expected re-pin 见 `test-evidence/fact-impact-sweep.txt` 与 feature-ref。
- 5 个仅覆盖被移除行为的测试：`tests/unit/test_claude_command_generation.py`、`tests/unit/test_claude_ignore_policy.py`、`tests/unit/test_copilot_layout.py`、`tests/integration/test_claude_refresh.py`、`tests/integration/test_claude_validation.py` → 本 plan 裁决删除（`test_claude_validation` 的 qoder CLI surface 行为迁入新守卫；保留行为由改写后的 `test_ai_tools_refresh_isolation.py` / `test_qoder_bootstrap.py` / 新守卫覆盖）。
- `tests/contract/test_tools_domain.py` 现断言 `claudeignore-template` 与 `codexignore-template` 均释放 store roots；删模板后需改为仅 codex 模板 + 显式断言 `claudeignore-template` 不存在（保留行为不削弱）。
- `tests/contract/test_status_digest.py` / `test_checklist_gate.py` / `test_closure_hard_gate.py` / `test_proactive_trigger_section.py` / `test_migrate_engine_contract.py` / `test_sanitize_checks_*` / `test_migrate_planner.py` 均含硬编码旧副本列表/旧映射数量；全部需重钉。

### M-08 — `regen-command-copies.py` 与 DSH 目录包兼容性实测

- `_tool_dirs()` 返回 `{agent: Path}`（每 key 一项）；共享 `.qoder/commands` 时 qodercli/qoder/qoder-ide 三 key 指向同一目录，`_generate_all` 在 temp 下分三目录生成（相同内容），live 写入循环会写同一目录三次（当前模板无 `__AGENT__` 引用，3 次输出相同；若未来 `__AGENT__` 出现会漂移）。→ 设计：按唯一 dir 去重并保留官方顺序首个 key（qodercli），`--check` 期望目录集合唯一。
- `generate_commands` 的平文件命名 `speckit.<stem>.<ext>` 不能承载 DSH `speckit-<stem>/SKILL.md` 目录包 → 需 DSH 专属分支（`ext == "SKILL.md"` 或专用函数）。
- `get_assistant_generated_commands` / `compute_command_coverage` 只识别 `speckit.` 前缀平文件 → 需对 `_ASSISTANT_EXTENSIONS[key] == "SKILL.md"` 识别子目录 `speckit-<stem>/SKILL.md`，否则 coverage 0%（FR-008 要求 100%）。
- `detect_migrate_tool_surfaces` / `build_client_reference_tree` / `_migrate_plan_templates_generated` 会遍历 `_ASSISTANT_COMMAND_DIRS`：DSH 加入后 `.dsh/skills` 存在时将触发 `generate_commands(..., "SKILL.md", ...)`，故上述 DSH 分支必须覆盖 migrate 侧参考树生成；`_migrate_regen_copy_items` 依赖 `regen-command-copies.py --check`，其 `_tool_dirs` 去重须处理共享目录。
- `surface-interface-check.py`/`seal-utils.py` 的旧 copy 目录常量：仅扫描根目录；不存在目录被跳过，但按支持面收敛更新为 `.qoder/commands`（并保留 `.dsh/skills` 若未来 repo dogfooding 出现—写入契约时明确仅当前 present dirs）。`tests/unit/test_surface_interface_check.py` 用临时 `.claude/commands` fixture 测试扫描器，不受 repo 删除影响；若修改常量需同步其 fixture 或保持临时 fixture 机制（可保留 scanner 对任意目录的容错）。

### M-09 — `copy_local_templates` 校验/副作用现状

- 当前 `copy_local_templates` 在入口处 `project_path.mkdir()`（非 is_current_dir）与 `.specify` mkdir 后才在命令分支处理 `ai_assistant`；未知 key 会走 `else` fallback 复制命令模板到 `.specify/templates/commands`（静默支持）→ 新设计必须在任何 mkdir/写盘前校验 `ai_assistant ∈ AGENT_CONFIG`，抛 `KeyError`（与 `get_assistant_profile` 对齐），并移除/封死 fallback 对未知 key 的可达性（六键各有显式行为；DSH 分支；无 else 静默回退）。
- `cleanup_obsolete_framework_assets` 目前无摘要报告；`init` 仅传 tracker（无 summary）。设计新增 preserved 查询/报告面（见 data-model E-07 / 契约 C-34…C-38），且 `copy_local_templates` 保持旧返回类型与旧调用方兼容（新增可选 `summary` 参数，默认 None）。

### M-10 — `render_agents_for_tool` 现状与共享目标风险

- 当前对 `_AGENT_METADATA_MAPPING.get(tool)` 缺失或 mode!=render 直接返回零统计（unknown 与 annotated 不可区分）→ 需在触碰文件系统前对 `tool not in AGENT_CONFIG` 抛 `KeyError`；仅 supported annotated 返回零统计。
- 当前 stats["unmapped"] = `{slug: [key,...]}`（append 顺序，未去重/未排序）；`render_agents` 摘要只报 `unmapped intents on <N> agent(s)`，无 distinct 键名 → 需在 CLI/init 摘要追加 sorted distinct 键名（非致命，exit 0）。
- 当前 manifest 为单文件 `entry` 按 rel path；`tool`/`rendered_at` 每次渲染覆盖；qodercli/qoder-ide 共享 `.qoder/agents` 时需按 rel path 单条且不重复登记；无真实变更时重渲染不创建 backup（仅当 `previous.sha256 != current sha256` 时 backup）；共享目标逐字节幂等需确保 `rendered_at`/`tool` 不进入输出文件内容。
- 当前 qoder 映射输出 `maxTurns`/`color`；新共享映射置 None 后需放进 `stats["unmapped"]` 并通过 distinct 键名报告；`_QODER_AGENT_COLORS` 等常量删除。

### M-11 — 遗留物决策与迁移同源现状

- `plan_obsolete_framework_asset_removals` 已作为 init/migrate 共用函数（`_migrate_obsolete_decisions` 调用），返回 `{path,kind}`，按 path 排序（dict seen setdefault，后排序）。新 legacy 四类需在同一函数扩展；保留项需要 companion pure query（`plan_obsolete_framework_asset_preservations`）与排序（path, reason）。`cleanup_obsolete_framework_assets` 需移除/归档对应 manifest 条目并清理 stale entries（文件不存在静默清理）；migrate `_migrate_plan_migration_residue` 接入四类 legacy kind（archive mechanism），preserved notes 进 `ctx.notes` 并在 receipt `notes` 体现；dry-run 零写；apply archive-first；幂等。
- 现有 obsolete 删除范围：`_OBSOLETE_SKILLS` / `_OBSOLETE_SKILL_FILES` / `_OBSOLETE_TEMPLATES` / `_OBSOLETE_COMMANDS`（含 active assistant cmd dir + fallback `.specify/templates/commands/<stem>.md`），语义保持不变；新 DSH 目录包避免被现有 obsolete-command 平文件公式误拼 `speckit.<stem>.SKILL.md`（需按 ext 分支处理）。
- `.claudeignore` 退役模板摘要 `a2320c…` 来自 base `9c5b6398` 的 `templates/claudeignore-template`；repo 当前 `.claudeignore` digest 为 `b3f7e23d…`（差 `!.specify/memory/` 等行）→ repo 删除由 FR-015 显式执行，init cleanup 对 digest-mismatch 保留并上报（两条语义不冲突、须测试分别覆盖）。
- 兼容别名 7 条路径与期望目标：`CLAUDE.md`、`.claude/project_rules.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md` → `<project>/.specify/instructions.md`；`.github/skills`、`.claude/skills`、`.opencode/skills` → `<project>/.specify/skills`。要点：规范化相对链接父目录后比较，悬空但指向 canonical 的链接也算候选。

### M-12 — 文档与模板生成/刷新机制现状

- `generate-instructions.sh` 负责 `.specify/instructions.md` 刷新、备份、别名创建、`.gitignore` 追加、`.specify/tools/*.json` 生成；本次修改别名段与模板后需在仓库运行刷新/同步更新 `.specify/instructions.md`（并保持 `.specify/templates/instructions-template.md` 与源模板逐字节一致）。
- `docs/` 为项目文档空间（不随 init 分发）；`README.md` 为根入口；`.specify/glossary.md` 为唯一词表（user 词条 Qwen Code CLI 过时支持句不得覆盖；用 `glossary-utils.py --action detect-conflict` 记录冲突与拟议替换，写入证据 `test-evidence/glossary-conflict.txt` 或 wrap-up 报告；不新增逐产品词条）。
- `templates/commands/*` 修改后 `regen-command-copies.py --write` 会刷新存在目录的副本；当前 repo 仅 `.qoder/commands` 在支持面内（删除旧三目录后）。
- `docs/reference/cli/` 新增/删除页的守卫 `test_agent_surface_docs.py` 与文档矩阵守卫（新守卫）将检查 `.qoder/agents`、frontmatter、`~/.qoder/agents`、三页与差异表；`docs/reference/skills/qoder.md` 的键名改为 `qodercli`。

### M-13 — 外部事实与假设边界（沿用 requirements dated evidence）

- `test-evidence/external-facts-2026-12-24.txt` 记录 DeepSeek Harness 官方产品页/开发文档（`.dsh/skills` rank 100、kebab-case、目录包/平文件、`user-invocable`/`disable-model-invocation` 默认 true、commands 插件注册表无项目命令目录、config `DSH_HOME` or `~/.dsh`、AGENTS.md 风格指令）与 Qoder 三产品官方页/docs.qoder.com（CLI agents `.qoder/agents/*.md`、IDE agents `${project}/.qoder/agents/<name>.md` 字段 name/description/model/tools/skills/mcpServers、Desktop Settings > Agent、共享 `.qoder/commands`、rules/AGENTS 差异、历史/记忆分离等）。
- 假设边界（保留，不新增官方抓取）：DSH 默认指令候选、项目级 agent 定义/ignore/命令目录未证实；Qoder Desktop 项目级指令约定未证实；Qoder IDE VS Code 血统来自用户委托；Qoder CLI 官方示例命令名 `qoder` vs 探测二进制 `qodercli` 的命名差异记录为文档差异，探测名裁决 `qodercli`。Q-03 触发条件保持不变（新官方证据入新 dated 记录；冲突 fast-fail）。

### M-14 — 未证实/未解决事项与对待方式

- **无新增官方证据**：Q-03 仍 deferred；本 plan 不把假设升级为事实；DSH/Qoder Desktop 未证实约定在文档中标注 Assumption。
- **仓库 `.claudeignore` digest 与退役模板不同**：按两顶帽子区分（repo 清理直接删、init cleanup 语义保留 digest-mismatch），写入契约 C-34/C-35/C-37 与 quickstart。
- **`.qoder/agents` 有 11 个 unlisted observer 文件**：重渲染将记录 39 entries（manifest 28→39）；plan/EAS 列出全 39 文件修改与 manifest 修改。
- **legacy cleanup 报告载体**：现有 init 无 summary 输出；设计新增可选 `summary`/stdout 行与纯查询函数，避免破坏既有返回类型（`cleanup_obsolete_framework_assets` 返回 list 保持不变）。
- **migrate 侧 legacy 维度**：四类新 legacy 归 `migration-residue` 归档项（evidence 标明 `#plan_obsolete_framework_asset_removals:<kind>`），preserved 进 `notes`；不新增 dimension（保持 MRIGRATE_DIMENSIONS 封闭集与现有测试）。
- **测试未运行**：E3 `not-run-docs-only`；EP-005 在 plan 保持 `unverified`（待 implement 冻结基线）。

### M-15 — `overlap-check.py` 最终读数与重叠裁决

- 写 `feature-ref.md` 前 clarify 阶段读数为 `current_paths=0`/`decision=clear`（无 delivery 声明）；本阶段写完设计 bundle 后重跑（`overlap-check.py --spec-dir ... --repo . --json-out .../test-evidence/overlap-plan.json`）得 `decision=overlap`、`checked_specs=120`、`current_paths=19`、`overlaps=132`（same-path 93 / nested-path 39，涉及 58 个既有 spec；最高频 `089` 13、`105` 8、`027`/`033`/`067`/`093` 各 6、`088` 5、`006`/`056`/`113` 各 4 等；完整逐条见 `test-evidence/overlap-plan.json`）。
- `current_paths` 19 为共享根路径（`src/specify_cli/__init__.py`、`templates/*.md`、`shared/*.md`、`scripts/{bash,python}/*`、`docs/concepts/overview.md`；其中 `scripts/bash/run-tests.sh` 仅作为文档引用的复用唯一入口，不在 EAS 修改面）；与 022/136/137 及 58 个历史 spec 的边界逐条裁决写入 `feature-ref.md` §7（historical dated reference / shared infrastructure / read-only predecessor，无静默）。

### M-16 — 计划阶段外部事实与范围读数

- requirements 现状锚点 line 66 的 `.qoder/` 计数「45 agents」为笔误（45+33+4 算术不符）：本 plan 实测/采用 `git ls-files .qoder/agents` = 39（39+33+4=76）；按 requirements 只读不改，在此记录勘误。
- requirements-validator 既有 dated evidence `requirements-validator.txt` 记为 clarify 前 385 行（当前 requirements.md 387 行）；本 plan 以当前 387 行为准并保留日期化原证据。
- requirements 原文逐字：310 chars / 440 UTF-8 bytes / SHA-256 `e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a`（plan 不改 requirements）。
- `validate-requirements.py`：status ok（0 error / 0 warning；387 lines / 33 definition rows / 12 shared strings）。
- `flow-class-check.py --action lookup --unit-id "spec:138-agent-support-rebalance"`：`flow_class=execution`, `flow_type=-`, `source=declaration`, `marker=null`, rc 0。
- `sync-mirrors.py --check` rc 0；`regen-command-copies.py --check` rc 0（plan 写入前基线）。
- 生命周期两载体：`.specify/features.md` 138 行现状 Draft、`Total Features: 132`；`.specify/features/138-agent-support-rebalance.md` `**Status**: Draft`；022/123/124/128/131/135/136/137 等既有行状态不动。

## 2. 设计裁决（R-01…R-22）

- **R-01 六键闭集与顺序**：`AGENT_CONFIG` 与 `_OFFICIAL_ASSISTANT_KEYS` 同序六键 `codex, qodercli, deepseek-harness, hermes, qoder, qoder-ide`；`_ASSISTANT_TIERS` 按 tier1 {codex,qodercli} / tier2 其余四键；`AGENT_CONFIG` dict 顺序同官方序（错误消息/交互选择/check 遍历稳定）。移除三键不在任何支持表/分支；`_REMOVED_ASSISTANT_KEYS` 仅在 sanctioned `OBSOLETE-ASSET-REGISTRY` 区域登记供拒绝消息分类。
- **R-02 档案与映射闭集**：逐键 profile 字段 = 六键支持矩阵；`_ASSISTANT_COMMAND_DIRS` = {codex:.codex/commands, qodercli:qoder:qoder-ide:.qoder/commands, deepseek-harness:.dsh/skills, hermes:.hermes/commands}；`_ASSISTANT_EXTENSIONS` = 平文件 `md` ×5 + `deepseek-harness: SKILL.md`；`_ASSISTANT_COMMAND_FRONTMATTER={qoder,qodercli,qoder-ide}`；`_ASSISTANT_ARG_FORMATS` 五键 `$ARGUMENTS` + `deepseek-harness: None`；`_SKILLS_SYMLINK_ASSISTANTS={codex,hermes,qoder,qodercli,qoder-ide}`；`_INSTRUCTIONS_FILE_MAP={codex:AGENTS.md,qodercli:AGENTS.md,deepseek-harness:AGENTS.md,hermes:HERMES.md,qoder-ide:AGENTS.md}`（qoder 无）；`_IGNORE_FILE_MAP={codex:.codexignore}`。
- **R-03 Qoder 家族三产品**：`qoder`=Qoder Desktop（name `Qoder Desktop`, `.qoder/`, https://qoder.com/zh/qoder, requires_cli False, tier2, annotated）；`qodercli`=Qoder CLI（name `Qoder CLI`, `.qoder/`, https://qoder.com/zh/cli, requires_cli True, tier1, render）；`qoder-ide`=Qoder IDE（name `Qoder IDE`, `.qoder/`, https://qoder.com/zh/ide, requires_cli False, tier2, render）；共享 `.qoder/`、`.qoder/commands`、`.qoder/skills`；CLI/IDE 共享 `.qoder/agents` 仅共同字段；Desktop annotated。旧 `qoder` 语义迁移到 `qodercli`，无隐式别名；`.qoder/` 既有工作区不判 legacy；检测 `.qoder/` 返回三家族键。
- **R-04 Qoder 共享 agent 渲染**：`_AGENT_METADATA_MAPPING` qodercli/qoder-ide 同 render 行：target `.qoder/agents`, naming `{slug}.agent.md`, fields name/description/model/tools/skills，四项 neutral 键（user-invocable/disable-model-invocation/run-turn-budget/display-color）→ None；删除 `_QODER_AGENT_COLORS` 等旧常量；`render_agents_for_tool` 对 both 输出逐字节一致、幂等、无虚假 backup、manifest 单条；`stats["unmapped"]` 排序去重 neutral 键名；CLI/init 摘要追加 distinct 键名；`--ai qoder`/`codex`/`hermes`/`deepseek-harness` 以 BadParameter exit 2 拒绝（消息含输入、原因、六键列表、合法 render 值）。
- **R-05 旧 Qoder 迁移与 folder 共享例外**：`test_agent_config_folder_uniqueness` 更新为允许 Qoder 家族共享 `.qoder/`、其余键互异；`detect_configured_assistants` 按官方顺序过滤存在 folder 的 key（`qodercli,qoder,qoder-ide` 当 `.qoder/` 存在；`.dsh/`→deepseek-harness）；用户文档迁移说明旧 `--ai qoder`→`--ai qodercli`、`render-agents --ai qoder`→`qodercli`/`qoder-ide`。
- **R-06 DeepSeek Harness 支持**：key `deepseek-harness`, name `DeepSeek Harness`, folder `.dsh/`, install_url `https://www.deepseek.com/en/harness/`, requires_cli False, tier2, command dir `.dsh/skills`, ext `SKILL.md`, arg_format None, instructions AGENTS.md, no ignore, no skills symlink, agent annotated（provenance + note）；init 跳过 CLI/agent 渲染；render-agents 拒绝。
- **R-07 DSH SKILL bundle 生成**：新增专用生成分支（`generate_commands` ext==`SKILL.md` 或独立函数）复用既有 frontmatter/script/rewrite 管线：stem kebab `^[a-z0-9]+(?:-[a-z0-9]+)*$` 不合规抛错（不归一化）；输出 `.dsh/skills/speckit-<stem>/SKILL.md`；frontmatter 恰三字段 `name: speckit-<stem>`, `description: <short-description|description>`（缺失两者抛错，不合成默认），`user-invocable: true`；保留 marker 行 + 固定输入说明行 `Input convention: \`$ARGUMENTS\` denotes the user input supplied with the invocation; DeepSeek Harness documents no runtime substitution.`；正文中 `$ARGUMENTS` 原样、`{ARGS}` 替换空串、`{SCRIPT}` 展开、`__AGENT__`→`deepseek-harness`、`rewrite_paths`；重复生成逐字节幂等；不创建 `.dsh/commands`/`.dshignore`/`.dsh/skills` 链接；coverage 识别目录包达 100%。
- **R-08 拒绝契约**：全入口 `AGENT_CONFIG` 精确大小写敏感成员校验（不 trim/lower/别名）；`init --ai <invalid>` exit 1 消息含传入值逐字 + removed/unknown 标记 + 六键规范顺序列表；`--ignore-agent-tools` 不绕过；交互默认 `_OFFICIAL_ASSISTANT_KEYS[0]`=`codex`、选项仅六键；`render-agents` BadParameter exit 2 消息含输入/原因（removed/unknown/annotated non-render）/六键列表/合法 render 值 `qodercli, qoder-ide` 且零写入；keyed helper `get_assistant_profile` 未知 KeyError、`copy_local_templates`/`render_agents_for_tool` 未知在任何 fs 操作前抛 KeyError；`copy_local_templates` fallback 对未知不可达；`render_agents_for_tool` 仅 supported annotated 返回零统计静默跳过。
- **R-09 遗留物四类枚举**：在 sanctioned `OBSOLETE-ASSET-REGISTRY` 区新增常量（`_REMOVED_ASSISTANT_KEYS`、legacy command dirs/stems、7 条 alias targets、`_OBSOLETE_CLAUDEIGNORE_SHA256="a2320c…"`、removed agent dirs）；`plan_obsolete_framework_asset_removals` 增加四类 `{path,kind}`：`removed-command`、`removed-compat-symlink`、`removed-ignore-file`、`removed-rendered-agent`，按 `(path,kind)` 排序；legacy 候选不依赖 ai_assistant；既有 obsolete kinds 语义保持；DSH ext 不做平文件误拼。
- **R-10 遗留物保留/冲突报告**：新增纯查询 `plan_obsolete_framework_asset_preservations(project_path, ai_assistant)` 返回 `[{path,reason}]`（reason 闭集 `digest-mismatch`/`manifest-hash-mismatch`/`symlink-target-mismatch`/`wrong-type`），按 `(path,reason)` 排序；init cleanup 输出 `<path> (<reason>)` 非阻塞行（可写 `InitializationResultSummary.preserved/attention_required`）；migrate plan/receipt 以 `notes` 行 `legacy-preserved: <path> (<reason>)` 点名；保留项不产生 MigrateItem/不 blocked；stale manifest entries 静默清理；manifest entry 在移除/归档后删除。
- **R-11 init/migrate 同源**：`cleanup_obsolete_framework_assets` 调用 `plan_obsolete_framework_asset_removals`；migrate `_migrate_obsolete_decisions` 共用并 union surfaces；新 legacy kinds 接入 `migration-residue` archive 项；dry-run 零写；apply archive-first；重复 init/apply 幂等；已有 obsolete 资产范围不变。
- **R-12 别名生成器与 sanitize/research 清单**：`scripts/bash/generate-instructions.sh` 只创建受支持指令别名（根 `AGENTS.md`、`QODER.md`、`HERMES.md` 与 `.qoder/project_rules.md`、`.qoder/rules/instructions.md`），不再创建 `CLAUDE.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md`、`.claude/project_rules.md`；skills 目录链接由 CLI `copy_local_templates` 按 `_SKILLS_SYMLINK_ASSISTANTS` 经 `ensure_specify_symlink` 仅创建 `.codex/skills`、`.hermes/skills`、`.qoder/skills`（不创建 `.github/skills`、`.claude/skills`、`.opencode/skills`）。`scripts/python/sanitize-utils.py` 的两张表精确为：`COMPAT_SYMLINKS = ["AGENTS.md", "QODER.md", "HERMES.md", ".qoder/project_rules.md", ".qoder/rules/instructions.md", ".codex/skills", ".hermes/skills", ".qoder/skills"]`；`COMPAT_SYMLINK_EXPECTATIONS = {"AGENTS.md": ".specify/instructions.md", "QODER.md": ".qoder", "HERMES.md": ".hermes", ".qoder/project_rules.md": ".qoder", ".qoder/rules/instructions.md": ".qoder", ".codex/skills": ".codex", ".hermes/skills": ".hermes", ".qoder/skills": ".qoder"}`（`check_broken_symlinks` 的 owner-surface 期望语义保持：期望值存在才检查对应 link）。`scripts/bash/research-project.sh` 的文档排除清单精确为：`AGENTS.md`、`QODER.md`、`HERMES.md`、`.qoder/project_rules.md`、`.qoder/rules/instructions.md`、`.specify/instructions.md`（删除 `CLAUDE.md` 与 `.github/copilot-instructions.md` 条目）。
- **R-13 共享文档/模板收敛**：`shared/workflow/agent-configuration.md` 改为六键检测/per-agent guidance（移除 removed agents）；`shared/workflow/symlink-model.md` 改为 supported aliases + Qoder family shared surface + CLI/IDE shared agents；`shared/definitions/agent-definitions.md` Host Registration Surface 改为 render-mode tools `qodercli`/`qoder-ide`（qoder/codex/hermes/deepseek-harness annotated）并保留 shared surface provenance；`tool-definitions.md` 更新 AI agent CLI 行；`prompt-adherence-definitions.md` 更新 alias list；`dogfooding-definitions.md` 示例改用 retained alias；`templates/instructions-template.md` 支持列表/别名模型；`templates/plan-template.md` 旧路径示例改用当前 per-tool 副本示例；`templates/commands/{agents,instructions,tools}.md` 与 `templates/tools.md`/`skills-template.md` 旧格式/示例收敛；修改后 `regen-command-copies.py --write` 刷新 `.qoder/commands` 对应副本并校验全量 --check。
- **R-14 仓库 dogfooding 两顶帽子**：删除 root `CLAUDE.md`、`.claudeignore`、`.copilotignore`、`.claude/{agents,commands,project_rules.md,skills}`、`.github/{agents,prompts,copilot-instructions.md,skills}`、`.opencode/*`（保留 `.claude` 仅 `settings.local.json`；`.github`/`.opencode` 无剩余跟踪项）；保留 `AGENTS.md`,`QODER.md`,`HERMES.md`、`.qoder/` 全部产物、`.claude/settings.local.json`、`.qoder/settings.local.json`；`.qoder/agents` 经 `render_agents_for_tool("qodercli")`（或 qoder-ide）重渲染 39 文件（无 maxTurns/color），manifest 28→39 entries 且 tool/envelope 更新；`.qoder/commands` 经 regen 刷新变化模板副本；`.specify/instructions.md` 经 generate-instructions 刷新；仓库 `.claudeignore`（digest 虽不匹配退役模板）与 `.copilotignore` 按 FR-015 直接删除（git 历史即备份）。镜像全部由 `sync-mirrors.py --write` 生成，不手改。
- **R-15 docs/词汇表收敛**：按 FR-016/CL-05 精确页集（删 3 cli + 2 skills；新增 3 cli；更新 codex/hermes/qoder-cli/supported-agent-tools 及 skills qoder/sdd-project-setup；更新 README/installation/quickstart/overview/commands instructions/agents/agents docs/tools/reference agents docs/templates/instructions/.specify instructions）；`docs/reference/cli/supported-agent-tools.md` 重写六行矩阵（列 Key/Name/Tier/Agent folder/CLI required/Official source，顺序 codex,qodercli,deepseek-harness,hermes,qoder,qoder-ide）+ Qoder 三产品差异表 + DSH 来源/假设表 + `--ai` 语法；per-tool 页每条事实带官方 URL 与 2026-12-24 日期或 Assumption；历史 dated 文档与 glossary user 词条正文不改；glossary 冲突按协议记录待确认、不新增逐产品词条；不复制 vendor 正文。
- **R-16 tests pin 与守卫**：全部 affected test 文件同趟重钉（feature-ref § Pinned-test 清单）；删除 4 个仅移除行为测试；新增 4 个守卫模块（support set / cleanup / DSH / Qoder render）覆盖 CL-01…CL-05 与 FR-017；保留行为断言不得删除/跳过/放宽；至少一次具名变异演练（恢复被移除 key、向共享目标注入 color、伪造 `.dsh/commands`）转红后复原；测试经唯一入口 `scripts/bash/run-tests.sh`（`--serial`/`--workers 4`；严禁 plan/requirements 阶段 `--full`）。
- **R-17 生成器/扫描器兼容**：`regen-command-copies.py` 共享目录去重（按 `_OFFICIAL_ASSISTANT_KEYS` 顺序首 key=qodercli）并支持 DSH `SKILL.md` 目录包（check/write 均识别 `speckit-*/SKILL.md`）；`surface-interface-check.py` TOOL_COPY_DIRS、`seal-utils.py` FACTORY_DOC_ROOTS 同步当前目录（保留不存在目录容错与旧 test fixture 形式）；`get_assistant_generated_commands`/`compute_command_coverage` 识别 DSH 目录包；`plan_obsolete_framework_asset_removals` DSH 不生成伪平文件路径。
- **R-18 DSH/Qoder 文档假设与来源**：采用 `external-facts-2026-12-24.txt` 现有证据，不加新抓取；假设字段标注在 per-tool pages/Assumptions；Q-03 deferred 触发条件保留；研究原型不引用为权威。
- **R-19 命令模板与副本镜像**：本 plan 修改的 command template 仅 `templates/commands/{agents,instructions,tools}.md`（加 templates plan/instructions/tools/skills 但不生成命令副本）；对应 `.qoder/commands/speckit.{agents,instructions,tools}.md` 经 generator 更新；`regen-command-copies --check` rc0 相对新基线；`templates/commands/session.md` host adapter 列表保留（不作为官方支持声明）并在 feature-ref 明列。
- **R-20 EAS / 范围闭合**：EAS 覆盖 standard spec stage、feature-delivery（源码/模板/共享源/脚本/文档/新增/删除）、pinned-test（81 modify + 4 create + 5 delete）、lifecycle-target（2 载体）；dogfooding 删除与重渲染逐文件列入；生命周期两载体同趟 `Draft → Planned`、`Total Features` 保持 132、既有行不动；`test-evidence/eas-snapshot-<sha>.txt` 冻结成员集合与 `list_sha256`；SC-011 五要件允许集之外的路径数为 0。
- **R-21 报告与证据纪律**：`plan-gates.txt` 记录各确定性门原始输出；`plan-audit.md` 记录同作者双审计发现与处置；`plan.jsonl` E3 `not-run-docs-only` 六字段（stage_base=plan 起点 HEAD `4fc43ced1…`）；`plan-measurements.txt` 记录度量；`gitignore-gate.py classify` 预提交；不提交运行时缓存。
- **R-22 非目标与边界**：不 push/不切分支/不建删 worktree/不写主仓/不写状态脊/不还原主仓 426 脏文件；不新增第七 key；不新增第二支持表/服务/依赖；不改变非支持适配器行为；不改历史 dated 档案/既有 feature 行状态；不引入常驻 instructions 新顶层节；保持 Python >=3.8 与 CLI 参数语法兼容；`templates/vscode-settings.json` 与 `codexignore-template` 保留，`claudeignore-template` 删除。

## 3. 待澄清项与假设

- **未知项**：无 `[NEEDS CLARIFICATION]`（requirements 阶段 Q-01/Q-02 resolved，Q-03 deferred with trigger）。
- **假设沿用**：A-01…A-20（特别是 DSH 未证实约定、Qoder Desktop 指令约定/VS Code 血统、Qoder CLI 命令名与二进制名差异、公开预览、研究原型排除）。
- **未运行项**：测试套件（E3 docs-only）；EP-005 `unverified`（implement 冻结基线）；无新增外部抓取（M-13）。

## 4. 影响量化摘要

| 维度 | 实测值 |
|---|---|
| CLI 主文件 | 6424 行 / 245,484 字节；本次触及核心常量/函数约 20+ 处（M-02） |
| 支持键 | 旧 6 → 新 6（成员全换 5 + qoder 语义变）；删除 3 键、新增 1 键（DSH）、新增 2 键（qodercli/qoder-ide） |
| 命令模板 | 33 canonical stems；修改 3 个模板（agents/instructions/tools）→ 3 个 `.qoder/commands` 副本变化；DSH 生成 33 个 `speckit-<stem>/SKILL.md` bundle |
| 文档页 | `docs/reference/cli/` 7 → 7 live（4 修改 + 3 新增；删 3；per-tool 6 页）；`docs/reference/skills/` 13 → 11（删 2）；其余 README/安装/quickstart/概念/命令/代理/参考页 ~12 个 |
| 模板资产 | 修改 instructions/plan/tools/skills + 3 commands；删除 `claudeignore-template`（镜像同步删除）；保留 `vscode-settings.json`/`codexignore-template` |
| 共享/脚本源 | shared 6 文档（agent-configuration/symlink-model + 4 定义 doc；+镜像 6）；scripts 6 个（generate-instructions/research-project/sanitize/regen-copies/seal-utils/surface-interface-check）+ 镜像 |
| 仓库 dogfooding | 删除 6 目录 174 文件 + 9 项根/别名/ignore；`.qoder/agents` 39 文件重渲染；`.qoder/commands` 3 个变化；`.specify/agents/.render-manifest.json` 28→39 entries；`.specify/instructions.md` 刷新；`.claude/settings.local.json`/`.qoder/settings.local.json` 保留 |
| 测试 | 2459 tracked test files；affected pinned-test 81 modify + 4 create + 5 delete（详见 feature-ref）；新增守卫 4 文件；变异演练 ≥1 次 |
| 外部事实 | 沿用 2026-12-24 dated evidence（DSH + Qoder 官方页/docs）；无新增抓取 |
| 镜像/命令副本基线 | sync-mirrors --check rc0（153 shared / 147 scripts / 23 templates / 540+163 skills / 20 agents）；regen-command-copies --check rc0 |
