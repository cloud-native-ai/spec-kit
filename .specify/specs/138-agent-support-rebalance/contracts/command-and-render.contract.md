# Contract: Command Generation, DeepSeek Skill Bundles and Qoder Shared Agent Rendering（command-and-render）

**Feature**: 138-agent-support-rebalance → Feature 138 Agent Support Rebalance（代理支持集再平衡）
**FR 覆盖**: FR-002, FR-004, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-021, FR-022
**SC 覆盖**: SC-001, SC-002, SC-004, SC-005, SC-006, SC-007, SC-008
**载体**: `src/specify_cli/__init__.py`（`generate_commands`、`copy_local_templates`、`_AGENT_METADATA_MAPPING`、`render_agents_for_tool`、`render_agents`、`get_assistant_generated_commands`、`compute_command_coverage`）；`scripts/python/regen-command-copies.py`；`templates/commands/*`；仓库 `.qoder/` 与 `.specify/agents/.render-manifest.json`；相关守卫。

## 条款

- **C-15** (command generation per six-key mapping): `copy_local_templates` / `generate_commands` MUST 对六个官方 key 各有显式且由映射驱动的行为：`codex`/`qodercli`/`hermes`/`qoder`/`qoder-ide` 生成平文件 `.md` 命令（目录与扩展名按 C-03，`$ARGUMENTS` 占位），`qoder`/`qodercli`/`qoder-ide` 副本 MUST 带 `---\ndescription: <模板 short-description 或 description>\n---` frontmatter；`deepseek-harness` MUST 走专用 SKILL.md 目录包分支（C-16/C-17）；通用兜底分支对未知 provider MUST NOT 可达，未知 key MUST 在触碰任何文件系统对象前抛错；六个官方 key 每个都有显式生成结果。(FR-004, FR-008, FR-013; SC-001, SC-002, SC-004)

- **C-16** (DeepSeek Harness SKILL bundle exact transform): DeepSeek Harness 命令 MUST 为 `.dsh/skills/speckit-<stem>/SKILL.md`，其中 `<stem>` = `templates/commands/<stem>.md` 去 `.md`，且 MUST 匹配 `^[a-z0-9]+(?:-[a-z0-9]+)*$`（不合规 MUST 生成失败，MUST NOT 归一化）；目录名与 frontmatter `name` MUST 逐字为 `speckit-<stem>`；frontmatter MUST 恰含三字段 `name`、`description`、`user-invocable: true`，MUST NOT 写 `disable-model-invocation`、`classification`、`skill_id`、`handoffs`、`scripts`/`agent_scripts` 或其他字段；`description` 唯一来源为模板 frontmatter 的 `short-description`，缺失时回退 `description`，两者皆缺 MUST 生成失败（MUST NOT 合成 `Command for <stem>` 默认文案）；正文 MUST 复用既有生成管线：丢弃模板原 frontmatter、保留 AUTO-GENERATED 标记行（含既有 classification 后缀规则）、`{SCRIPT}` 按既有规则展开、`{ARGS}` 替换为空串（MUST NOT 替换为 `$ARGUMENTS`）、`__AGENT__` 替换为 `deepseek-harness`、执行 `rewrite_paths`；模板正文中的 `$ARGUMENTS` 字面 MUST 原样保留；必须在 marker 行后插入一行固定输入说明，含字面 `$ARGUMENTS` 与“DeepSeek Harness 未文档化运行时替换”语义，建议字面：`Input convention: \`$ARGUMENTS\` denotes the user input supplied with the invocation; DeepSeek Harness documents no runtime substitution.`；重复生成/重复 init MUST 逐字节幂等。(FR-008; SC-004)

- **C-17** (DeepSeek Harness surfaces and coverage): `deepseek-harness` MUST `requires_cli=False` 使 init 跳过 CLI 存在性检查，MUST NOT 创建 `.dsh/commands` 目录、`.dshignore` 文件或 `.dsh/skills` 符号链接；`_IGNORE_FILE_MAP` 无条目；`_INSTRUCTIONS_FILE_MAP["deepseek-harness"]=="AGENTS.md"`；`_SKILLS_SYMLINK_ASSISTANTS` 不含该 key；`_AGENT_METADATA_MAPPING["deepseek-harness"]` MUST 为 `annotated` 且带 provenance 与 note（「未发现项目级 agent 定义文件约定，静默跳过」），`render-agents --ai deepseek-harness` MUST 按非渲染 `BadParameter` 拒绝（exit 2、零写入，消息含输入、原因、六键列表、合法 render 值 `qodercli`、`qoder-ide`）；`get_assistant_generated_commands` 与 `compute_command_coverage` MUST 识别 `.dsh/skills/speckit-<stem>/SKILL.md` 目录包并达成 100% 覆盖；`get_assistant_profile("deepseek-harness")["arg_format"] is None`；文档 MUST 声明 `$ARGUMENTS` 替换未文档化、无多参数拆分/转发契约。(FR-007, FR-008; SC-004)

- **C-18** (Qoder shared command surface and regenerator dedupe): Qoder 三键共享 `.qoder/commands` 同一生成集（一份 `.md` + `description` frontmatter 服务三者），MUST NOT 出现三份分叉或不同 frontmatter/arg_format；`scripts/python/regen-command-copies.py` MUST 对共享目录按官方 key 顺序去重（仅用首个 key，即 `qodercli`）生成/检查，并同时支持 DSH `SKILL.md` 目录包（`--check` 必须识别 `speckit-*/SKILL.md` 的缺失/漂移/陈旧）；`regen-command-copies.py --check` MUST 在受支持目录上 rc 0；不重建已退役的 `.specify/templates/commands/` 镜像。(FR-010, FR-011, FR-014; SC-005, SC-007)

- **C-19** (Qoder shared agent render common fields): `_AGENT_METADATA_MAPPING` 中 `qodercli` 与 `qoder-ide` MUST 均为 `mode=render`、`target_dir=".qoder/agents"`、`file_naming="{slug}.agent.md"`，且 `fields` 只把共同字段映射到输出：`name→name`、`description→description`、`model-tier→model`、`capability-tools→tools`（list）、`skills→skills`（list）；`user-invocable`、`disable-model-invocation`、`run-turn-budget`（原 `maxTurns`）、`display-color`（原 `color`）MUST 显式映射为 `None`，不写入共享目标；`_QODER_AGENT_COLORS` 等旧常量 MUST 移除；`qodercli` 与 `qoder-ide` 对同一源定义 MUST 输出逐字节一致的 `.qoder/agents/{slug}.agent.md`，输出 frontmatter MUST NOT 含 `maxTurns` 或 `color`（无源值时亦不补默认）；其他 renderable neutral 框架键（`supervisor`、`capacity-scope`、`role-scope`、`project`、`team-scope` 等）MUST 永不渲染。(FR-011; SC-005)

- **C-20** (unmapped intent reporting, non-fatal key-name list): `render_agents_for_tool` 的 `stats["unmapped"]` MUST 为 `{slug: [neutral_key,...]}`，其中每个列表 MUST 按键名排序并去重；任何源 metadata 存在但映射规则为 `None` 的 neutral 键（共享 Qoder 映射下包括 `user-invocable`、`disable-model-invocation`、`run-turn-budget`、`display-color` 当存在时）MUST 进入该报告且不得写入目标；`render-agents` CLI 与 `init` 摘要 MUST 在 `unmapped intents on <N> agent(s)` 计数之外，追加按字母排序的 distinct unmapped 键名（如 `display-color, run-turn-budget, user-invocable`）；该报告 MUST 非致命（退出 0），不告警为错误、不自动回填；源无 metadata 键时不得虚构 unmapped 项。(FR-011; SC-005)

- **C-21** (shared render idempotence, manifest and backups): `render_agents_for_tool` 对同一源定义重复渲染或 `qodercli`↔`qoder-ide` 交替渲染 MUST 逐字节幂等；`.specify/agents/.render-manifest.json` MUST 保持单文件、`entries` 按工作区相对路径每文件一条、共享目标不重复登记并被后续渲染保留（不被另一 key 清空）；信封字段 `tool`/`rendered_at` 反映最近一次调用且 MUST NOT 计入逐字节幂等断言；仅当目标文件哈希与 manifest 记录不一致（用户手改）时走既有 backup-then-refresh 语义，MUST NOT 产生虚假 backup；stale 输出裁剪/legacy symlink 替换/instance 优先/真实文件非 symlink 语义保持。(FR-011, FR-015; SC-005)

- **C-22** (render-agents CLI rejection and zero write): `specify render-agents --ai <v>` MUST 仅接受 `qodercli`、`qoder-ide` 两个合法 render 值；对 `claude`/`copilot`/`opencode`（removed）、任意 unknown 以及 `qoder`/`codex`/`hermes`/`deepseek-harness`（supported annotated non-render）MUST 抛 `typer.BadParameter`（退出码 2）且零文件系统写；错误消息 MUST 含传入值逐字、原因分类（removed / unknown / annotated non-render 语义）、六键规范顺序列表、合法 render 值 `qodercli`、`qoder-ide`；`--ai` 帮助文本 MUST 列合法 render 值并反映新支持集；成功渲染摘要 MUST 报告 rendered/backups/unmapped（含 C-20 distinct 键名）。(FR-004, FR-007, FR-010, FR-011; SC-002, SC-004, SC-005)

- **C-23** (render_agents_for_tool validation and fs boundary): `render_agents_for_tool(project_path, tool)` MUST 在触碰任何文件系统对象前校验 `tool ∈ AGENT_CONFIG`：对 AGENT_CONFIG 外的 key（含 removed/大小写变体）MUST 抛 `KeyError`（消息含 key），MUST NOT 返回零统计或回退；对受支持的 `annotated` key（`codex`、`hermes`、`qoder`、`deepseek-harness`）MUST 返回零统计（rendered=0、unmapped={}）且不创建目标目录；对 `.specify` 命名项目根 MUST 保留既有 `AgentMetadataError` 拒绝守卫；对 `qodercli`/`qoder-ide` MUST 正常渲染并写 manifest；`copy_local_templates` 同样在 `mkdir`/模板复制前对未知 key 抛 `KeyError`。(FR-004, FR-007, FR-010, FR-011; SC-002, SC-004, SC-005)

- **C-24** (repo dogfooding Qoder re-render and manifest): 仓库自身 `.qoder/agents/*.agent.md`（39 文件）MUST 经 `render_agents_for_tool`（`qodercli` 或 `qoder-ide`）按共享字段重渲染，39 文件 MUST 均不含 `maxTurns`/`color`；`.specify/agents/.render-manifest.json` MUST 记录全部 39 文件 entries（含原 unlisted observer 126…136）、hash 与实际渲染输出一致、`tool` 为 qodercli/qoder-ide 之一；`.qoder/commands/` 保留 33 副本且对修改的模板（`agents.md`/`instructions.md`/`tools.md`）经 `regen-command-copies.py` 刷新、`--check` rc 0；`.qoder/project_rules.md`、`.qoder/rules/instructions.md`、`.qoder/skills`、`.qoder/settings.local.json` 保留；不得手改 `.qoder/agents` 作为第二真源。(FR-015; SC-007)

- **C-25** (repo dogfooding removal list and preservation): 仓库工作树 MUST 删除以下框架自产的 removed 产品 dogfooding 路径：`CLAUDE.md`、`.claudeignore`、`.copilotignore`、`.claude/agents/`（25 文件）、`.claude/commands/`（33）、`.claude/project_rules.md`、`.claude/skills`、`.github/agents/`（25）、`.github/prompts/`（33）、`.github/copilot-instructions.md`、`.github/skills`、`.opencode/agents/`（25）、`.opencode/command/`（33）、`.opencode/instructions.md`、`.opencode/skills`；MUST 保留 `.claude/settings.local.json`、`.qoder/settings.local.json`、`.qoder/` 全部产物、根 `AGENTS.md`/`QODER.md`/`HERMES.md`；删除 MUST 不留 `.bak`/`.orig` 副本（git 历史即备份）；仓库自身 `.claudeignore`（虽与退役模板 digest 不同）与 `.copilotignore` 按 FR-015 作为框架自产文件直接删除（与 C-34/C-35 的 `digest-mismatch` 保留语义分别覆盖，不矛盾）；仓库路径守卫 MUST 断言上述删除路径（含 `.copilotignore`）不存在、保留路径存在（未移除或误删即转红）。(FR-015; SC-007)

- **C-26** (CLI help, docstring, defaults and check surfaces): `init` 的 `--ai` 帮助文本、`--ignore-agent-tools` 帮助文本、docstring 示例与 next-steps 提示 MUST 更新为六键新口径（不再列 removed 键或 claude 专有提示）；交互选择默认项 MUST 为 `codex`（`_OFFICIAL_ASSISTANT_KEYS[0]`）；`specify check` MUST 只遍历/展示六键（`AGENT_CONFIG` / `_OFFICIAL_ASSISTANT_KEYS`）并保留 requires_cli False 的 skip 语义；CLI `--ai` 语法接受六键、拒绝其余；不新增/删除 CLI 子命令或参数名（保持既有参数语法兼容）。(FR-002, FR-004; SC-002)

- **C-27** (profile consistency and documentation matrix guard): 守卫 MUST 交叉断言 `AGENT_CONFIG`/`get_assistant_profile` 与派生表/文档支持矩阵一致（六键闭集、顺序、唯一名称、Qoder 家族 folder 例外、逐列 Key/Name/Tier/folder/CLI required/Official source 投影）；文档矩阵 MUST 由守卫对照 owner，不得反向成为第二真源；`tests/unit/test_ai_tools_support_matrix.py`、`test_tier_classification.py`、`test_tool_mapping.py`、`test_capability_matrix_contract.py` 等须重钉并保留派生/动态断言方式；守卫对新增 key/移除 key/改变 order 必须转红。(FR-013, FR-016; SC-001, SC-008)

- **C-28** (DeepSeek Harness documentation facts, sources and assumptions): `docs/reference/cli/deepseek-harness.md`、`supported-agent-tools.md` 矩阵行/来源表与 README/installation/指令模板引用 MUST 记录：key `deepseek-harness`、name `DeepSeek Harness`、`.dsh/`、官方产品页 URL、requires_cli False、tier2、`.dsh/skills/speckit-<stem>/SKILL.md` 命令表面、AGENTS.md 风格指令、无 ignore、无 skills link、agent annotated；每条产品事实 MUST 标官方来源 URL 与 `verified 2026-12-24` 或 Assumption 标记；MUST 声明 DeepSeek Harness 为 public preview（能力/约定可能演进）；所有未证实默认值（默认指令候选文件名、项目级 agent 定义/ignore/项目级命令文件目录、`$ARGUMENTS` 替换）MUST 标为 Assumption；MUST NOT 引用本机研究原型仓库为权威；MUST NOT 复制 vendor 文档正文；官方后续变化按 Q-03 触发条件新建 dated 记录更新，不改写历史记录。(FR-007, FR-008, FR-009, FR-022; SC-004, SC-008)

- **C-29** (Qoder three-product difference table and per-tool pages): `docs/reference/cli/qoder-cli.md`、`qoder.md`、`qoder-ide.md` 与 `supported-agent-tools.md` MUST 给出覆盖产品形态（Desktop 桌面版 agent / CLI 命令行 agent / IDE AI 原生 IDE）、官方入口/安装 URL、requires_cli/CLI 检查语义、Tier、项目目录、命令表面、指令/规则、Agent 定义表面、共享 agent 渲染、skills、历史与记忆、旧 key 语义的差异表；每条共享/差异主张 MUST 带官方来源与 2026-12-24 捕获日期或 Assumption；Desktop 的指令约定、IDE 的 VS Code 派生血统、CLI 命令名 `qoder` vs 探测名 `qodercli` 差异 MUST 按 Assumption/记录处理；`docs/reference/skills/qoder.md` 键名改为 `qodercli`；MUST 在至少一处明示旧 `qoder`=CLI → 新 `qoder`=Desktop 迁移。(FR-010, FR-011, FR-012, FR-022; SC-005, SC-006, SC-008)

- **C-30** (live template and command-copy convergence): `templates/commands/agents.md` 的 VS Code Copilot 格式指引、`templates/commands/instructions.md` 的 `.copilotignore` 引用、`templates/plan-template.md` 的旧 per-tool 路径示例、`templates/tools.md`/`templates/commands/tools.md`/`templates/skills-template.md` 的 removed 产品示例 MUST 收敛为当前支持面/中性表述（不新增支持声明）；`templates/commands/session.md` 的宿主会话适配器列表与 `docs/reference/commands/{history,session}.md` 的同类列表 MAY 保留（FR-006 非支持适配器边界），但不得被表述为 Spec Kit 官方支持声明；修改后的 `templates/commands/*` MUST 由 `regen-command-copies.py` 投影到 `.qoder/commands/` 且 `--check` rc 0；模板镜像 `.specify/templates/*` MUST 由 `sync-mirrors.py` 逐字节同步；不得引入新的常驻 instructions 顶层节。(FR-006, FR-014, FR-016, FR-021; SC-007, SC-008)

## 可追溯性

| 条款 | FR | SC | 判定 |
|------|----|----|------|
| C-15 | FR-004, FR-008, FR-013 | SC-001, SC-002, SC-004 | 六键命令生成分支/six-key 显式行为 |
| C-16 | FR-008 | SC-004 | DSH bundle 精确内容断言 |
| C-17 | FR-007, FR-008 | SC-004 | DSH 表面/拒绝/coverage 断言 |
| C-18 | FR-010, FR-011, FR-014 | SC-005, SC-007 | 共享命令集/生成器去重断言 |
| C-19 | FR-011 | SC-005 | 共同字段/旧字段缺失断言 |
| C-20 | FR-011 | SC-005 | unmapped 排序去重/distinct 键名断言 |
| C-21 | FR-011, FR-015 | SC-005 | 幂等/共享 manifest/backup 断言 |
| C-22 | FR-004, FR-007, FR-010, FR-011 | SC-002, SC-004, SC-005 | render-agents 拒绝消息/退出码/零写断言 |
| C-23 | FR-004, FR-007, FR-010, FR-011 | SC-002, SC-004, SC-005 | helper KeyError/annotated 零统计断言 |
| C-24 | FR-015 | SC-007 | repo `.qoder` 重渲染/manifest 39 断言 |
| C-25 | FR-015 | SC-007 | dogfooding 删除/保留清单断言 |
| C-26 | FR-002, FR-004 | SC-002 | help/default/check 断言 |
| C-27 | FR-013, FR-016 | SC-001, SC-008 | 守卫交叉/矩阵投影断言 |
| C-28 | FR-007, FR-008, FR-009, FR-022 | SC-004, SC-008 | DSH 文档来源/假设断言 |
| C-29 | FR-010, FR-011, FR-012, FR-022 | SC-005, SC-006, SC-008 | Qoder 差异表/三页断言 |
| C-30 | FR-006, FR-014, FR-016, FR-021 | SC-007, SC-008 | 模板收敛/命令副本/镜像断言 |
