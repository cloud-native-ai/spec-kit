# Data Model — 138-agent-support-rebalance（Agent Support Set Rebalance / 代理支持集再平衡）

**Feature**: 138-agent-support-rebalance → Feature 138 Agent Support Rebalance（代理支持集再平衡）
**Date**: 2026-12-24
**依据**: `.specify/specs/138-agent-support-rebalance/requirements.md`（FR-001…FR-022 / SC-001…SC-011 / 12 Shared Strings / Clarifications Session 2026-12-24 CL-01…CL-05）；实测裁决见 `research.md`（R-01…R-22）；行为条款见 `contracts/`（C-01…C-48）。本文件只定义逻辑模型、不变量与校验规则，不定义第二值域；值域 owner 仍是 `src/specify_cli/__init__.py` 的 `AGENT_CONFIG` / 派生表。

## 实体（E-01…E-12）

### E-01 — Official Support Set（官方支持集）

**Owner**：`src/specify_cli/__init__.py` 的 `AGENT_CONFIG` 与 `_OFFICIAL_ASSISTANT_KEYS`（唯一 owner；其余表/矩阵/测试 pin 是投影）。

| 字段 | 类型 | 约束 |
|---|---|---|
| `ordered_keys` | list[string]（6） | 逐字且顺序为 `codex`、`qodercli`、`deepseek-harness`、`hermes`、`qoder`、`qoder-ide`；`get_official_assistants()` 返回同序列表（FR-002、SC-001） |
| `tier1` | set | 恰 `{codex, qodercli}` |
| `tier2` | set | 恰 `{deepseek-harness, hermes, qoder, qoder-ide}` |
| `removed` | set（不进支持集） | `claude`、`copilot`、`opencode`；仅允许出现在历史 dated、sanctioned obsolete 注册表、拒绝/清理守卫与负向断言（FR-003、FR-006） |

**关系**：E-01 决定 E-02/E-03/E-04/E-05/E-06/E-10 的键域；文档矩阵（E-11）是 E-01 的投影并由守卫对照。

### E-02 — Agent Profile（代理画像）

`get_assistant_profile(key)` 的返回对象；每键必填字段：

| 字段 | 类型 | 来源/约束 |
|---|---|---|
| `key` | string | 六键之一 |
| `name` | string | 唯一；`Codex CLI` / `Qoder CLI` / `DeepSeek Harness` / `Hermes Agent` / `Qoder Desktop` / `Qoder IDE` |
| `folder` | string | `.codex/` / `.qoder/` / `.dsh/` / `.hermes/` / `.qoder/` / `.qoder/`；Qoder 家族共享 `.qoder/` 为唯一允许重复 |
| `install_url` | string \| None | codex `https://github.com/openai/codex`；qodercli `https://qoder.com/zh/cli`；deepseek-harness `https://www.deepseek.com/en/harness/`；hermes `None`；qoder `https://qoder.com/zh/qoder`；qoder-ide `https://qoder.com/zh/ide` |
| `requires_cli` | bool | codex/qodercli/hermes True；deepseek-harness/qoder/qoder-ide False |
| `tier` | string | 与 E-01 tier 集合一致 |
| `command_directory` | string | 见 E-03 |
| `command_format` | string | 五键 `md`；`deepseek-harness` = `SKILL.md`（目录包格式） |
| `arg_format` | string \| None | 五键 `$ARGUMENTS`；`deepseek-harness` 显式 `None` |
| `skills_symlink` | bool | `key in _SKILLS_SYMLINK_ASSISTANTS`（deepseek-harness False，其余五键 True） |
| `officially_supported` | bool | True（六键全部） |

**错误**：未知 key（含 removed/大小写/空白变体）→ `KeyError(key)`（不归一化、不 fallback）。

### E-03 — Command Surface（命令表面，按 key）

| key | dir | format | pattern | frontmatter | arg_format |
|---|---|---|---|---|---|
| `codex` | `.codex/commands` | `md` | `speckit.<stem>.md` | 无 | `$ARGUMENTS` |
| `qodercli` | `.qoder/commands` | `md` | `speckit.<stem>.md` | `description`（必填） | `$ARGUMENTS` |
| `deepseek-harness` | `.dsh/skills` | `SKILL.md` 目录包 | `speckit-<stem>/SKILL.md` | 三字段：`name: speckit-<stem>`, `description`, `user-invocable: true` | `None` |
| `hermes` | `.hermes/commands` | `md` | `speckit.<stem>.md` | 无 | `$ARGUMENTS` |
| `qoder` | `.qoder/commands`（共享） | `md` | `speckit.<stem>.md` | `description` | `$ARGUMENTS`（Spec Kit 既有约定） |
| `qoder-ide` | `.qoder/commands`（共享） | `md` | `speckit.<stem>.md` | `description` | `$ARGUMENTS`（Spec Kit 既有约定） |

**闭集**：`_ASSISTANT_COMMAND_DIRS`、`_ASSISTANT_EXTENSIONS`、`_ASSISTANT_COMMAND_FRONTMATTER={qoder,qodercli,qoder-ide}`、`_ASSISTANT_ARG_FORMATS`（五键 `$ARGUMENTS` + deepseek-harness None）；`get_assistant_generated_commands`/`compute_command_coverage` 识别平文件与 DSH 目录包；DSH 覆盖 100%。

### E-04 — DeepSeek Skill Bundle（DeepSeek Harness 命令包）

`<project>/.dsh/skills/speckit-<stem>/SKILL.md`，`<stem>` = `templates/commands/<stem>.md` 去 `.md`，必须匹配 `^[a-z0-9]+(?:-[a-z0-9]+)*$`（不合规生成失败，不做归一化）。

| 分量 | 约束 |
|---|---|
| 目录名 / `name` | 逐字 `speckit-<stem>` |
| frontmatter | 恰 3 字段：`name: speckit-<stem>`、`description: <short-description 优先；缺失回退 description；两者皆缺生成失败，不合成默认文案>`、`user-invocable: true`；不得含 `disable-model-invocation`、`classification`、`skill_id`、`handoffs`、`scripts`/`agent_scripts` 等 |
| marker 行 | 既有 `<!-- AUTO-GENERATED from templates/commands/<stem>.md — do not edit; edit the source template, then run scripts/python/regen-command-copies.py -->`（有 classification 时按既有规则追加） |
| 固定输入说明 | marker 行后紧随一行：`Input convention: \`$ARGUMENTS\` denotes the user input supplied with the invocation; DeepSeek Harness documents no runtime substitution.` |
| 正文 | 丢弃模板原 frontmatter；保留 `$ARGUMENTS` 字面原样（不替换）；`{ARGS}` 替换为空串（非 `$ARGUMENTS`）；按既有规则展开 `{SCRIPT}`；`__AGENT__` → `deepseek-harness`；`rewrite_paths` |
| 幂等 | 重复生成/重复 init 逐字节一致；不创建 `.dsh/commands`、`.dshignore`、`.dsh/skills` symlink |

### E-05 — Agent Metadata Mapping（agent 元数据映射与 render stats）

`_AGENT_METADATA_MAPPING` 恰覆盖六键，`mode ∈ {render, annotated}`：

- **render**：`qodercli`（provenance `https://docs.qoder.com/cli/subagent`）与 `qoder-ide`（provenance `https://docs.qoder.com/extensions/subagent`）同一映射：`target_dir=.qoder/agents`, `file_naming={slug}.agent.md`, `fields` 覆盖全部 9 个 renderable neutral keys：
  - `name→name`, `description→description`, `model-tier→model`, `capability-tools→tools (style list)`, `skills→skills (style list)`
  - `user-invocable`, `disable-model-invocation`, `run-turn-budget`, `display-color` → `None`（不写入，进入 unmapped）
- **annotated**：`codex`、`hermes`、`qoder`（Desktop，应用内 Settings > Agent，note 未发现项目级 agent 定义约定）、`deepseek-harness`（未发现项目级 agent 定义文件约定）；每行必须有 `provenance` 与 `note`。
- **移除的常量**：`_OPENCODE_THEME_COLORS`、`_OPENCODE_COLOR_HEX_MAP`、`_QODER_AGENT_COLORS`；移除 claude/copilot/opencode 行。

**stats 形状**：`{"tool", "rendered", "backups", "unmapped"}`；`unmapped`：slug → 排序去重后的 neutral key 名列表；CLI/init 摘要在 `unmapped intents on <N> agent(s)` 之外追加排序 distinct 键名（非致命，退出 0）。

### E-06 — Render Manifest Entry（渲染清单）

`.specify/agents/.render-manifest.json`（单文件）：`{"version":1,"tool":<last key>,"rendered_at":<stamp>,"entries":{<workspace-relative path>:{"source":<definition source>,"sha256":<hash>}}}`。

- 每个输出文件恰一条 entry（workspace-relative POSIX path）；共享 `.qoder/agents` 不重复登记；`qodercli`/`qoder-ide` 渲染同一文件逐字节一致、交替/重复幂等、无虚假 backup（仅当与 manifest 记录哈希不一致即用户手改时 backup-then-refresh）。
- `tool`/`rendered_at` 为信封字段，不计入逐字节幂等断言；渲染输出内容不含二者。
- 当移除/归档 legacy rendered agent 时删除对应 entry；文件已不存在的陈旧 entry 在写入型 cleanup/apply 静默清理；候选路径被保留（哈希不符或形态不符）的 rendered agent 文件 entry 保留。
- Repo dogfooding 现状：28 entries（`.qoder/agents/*` 28）；39 个定义文件重渲染后 39 entries（新增 11 个 unlisted observer 126…136）。

### E-07 — Legacy Artifact & Decision Report（升级遗留物与决策报告）

四类枚举候选（kind 闭集）：

| kind | 候选路径/条件 | 移除条件 | 保留 reason（闭集） |
|---|---|---|---|
| `removed-command` | `.claude/commands/speckit.<stem>.md`、`.github/prompts/speckit.<stem>.prompt.md`、`.opencode/command/speckit.<stem>.md`；`<stem>` ∈ canonical stems ∪ `_OBSOLETE_COMMANDS` | 普通文件且非 symlink | `wrong-type`（symlink/目录/非普通文件；无内容/摘要门控） |
| `removed-compat-symlink` | 恰七条：`CLAUDE.md`、`.claude/project_rules.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md`（→ `<project>/.specify/instructions.md`）；`.github/skills`、`.claude/skills`、`.opencode/skills`（→ `<project>/.specify/skills`） | 当前为 symlink 且规范化相对目标 == 期望 canonical（悬空但指向 canonical 也计入） | `symlink-target-mismatch`（symlink 他处）、`wrong-type`（非 symlink 存在） |
| `removed-ignore-file` | `<project>/.claudeignore` | 普通文件非 symlink 且 SHA-256 == `a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8`（base `9c5b6398` `templates/claudeignore-template` 机械复算） | `digest-mismatch`（内容不同）、`wrong-type`（symlink/目录） |
| `removed-rendered-agent` | manifest entries 中路径位于 `.claude/agents/`、`.github/agents/`、`.opencode/agents/` | 普通文件非 symlink 且 SHA-256 == manifest entry hash | `manifest-hash-mismatch`（手改）、`wrong-type`（symlink/非普通文件）；文件已不存在→陈旧 entry 静默清理 |

**记录形态**：
- 移除候选：`{"path": <workspace-relative POSIX>, "kind": <四值之一>}`，按 `(path, kind)` 升序；新增 legacy 候选不依赖当前 `ai_assistant`。
- 保留/冲突（仅四类候选路径/类别中未通过各自门控的存在项）：`{"path": ..., "reason": <digest-mismatch|manifest-hash-mismatch|symlink-target-mismatch|wrong-type>}`，按 `(path, reason)` 升序。
- 两列表由同一内部枚举派生；`plan_obsolete_framework_asset_removals` 返回移除列表（沿用既有 obsolete kinds + 新 legacy kinds）；`plan_obsolete_framework_asset_preservations` 返回保留列表。
- 候选枚举之外的范围：四类枚举候选路径之外的任意用户文件与目录（如 `.claude/settings.local.json`、自定义命令文件、容器目录）MUST NOT 被枚举、删除或上报（零触碰、保留/冲突报告零条目；无 reason 可报）。保留/冲突报告仅覆盖候选路径/类别未过门控项：`removed-command` 仅形态门控（无内容/摘要门控，按 FR-005(1) 精确路径普通文件视为框架自产）；`removed-ignore-file` 内容门控为 `digest-mismatch`；`removed-rendered-agent` 哈希门控为 `manifest-hash-mismatch`；`removed-compat-symlink` 目标门控为 `symlink-target-mismatch`。

### E-08 — Obsolete Asset Registry Constants（遗留物注册表常量）

位于 `OBSOLETE-ASSET-REGISTRY:START…END` sanctioned 区域：`_OBSOLETE_SKILLS`、`_OBSOLETE_SKILL_FILES`、`_OBSOLETE_COMMANDS`、`_OBSOLETE_TEMPLATES`（既有不变）；新增 `_REMOVED_ASSISTANT_KEYS`（`claude`,`copilot`,`opencode`）、legacy command dirs/exts、legacy alias expectations（7 组 path→expected canonical）、`_OBSOLETE_CLAUDEIGNORE_SHA256`、legacy rendered agent dirs。不得在区域外定义第二份名单；legacy-reference guardrail 允许该区域的旧名。

### E-09 — Instruction Alias Set & Symlink Map（指令别名与符号链接映射）

closed set（FR-014）：
- 指令别名：根 `AGENTS.md`（codex/qodercli/qoder-ide/deepseek-harness 的 AGENTS 风格入口）、`QODER.md`、`HERMES.md`、`.qoder/project_rules.md`、`.qoder/rules/instructions.md`（Qoder 家族共享别名）。
- skills 目录链接：`.codex/skills`、`.hermes/skills`、`.qoder/skills`。
- 禁止创建/期望：`CLAUDE.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md`、`.claude/project_rules.md`、`.github/skills`、`.claude/skills`、`.opencode/skills`。
- 同步载体：`scripts/bash/generate-instructions.sh`、`scripts/python/sanitize-utils.py` `COMPAT_SYMLINKS`/`COMPAT_SYMLINK_EXPECTATIONS`、`scripts/bash/research-project.sh` 排除清单、`templates/instructions-template.md`、`.specify/instructions.md`、`shared/workflow/symlink-model.md`。
- 指令文件映射：`_INSTRUCTIONS_FILE_MAP` 恰 `{codex: AGENTS.md, qodercli: AGENTS.md, deepseek-harness: AGENTS.md, hermes: HERMES.md, qoder-ide: AGENTS.md}`（qoder 无条目）；`_IGNORE_FILE_MAP` 恰 `{codex: .codexignore}`。

### E-10 — Rejection Result（拒绝结果与消息契约）

| 入口 | 条件 | 退出码/异常 | 消息元素 |
|---|---|---|---|
| `specify init --ai <v>` | `<v> ∉ AGENT_CONFIG` | exit 1；零写入/零模板/零分支/零 CLI 检查 | 传入值逐字、removed（三键）或 unknown/unsupported 标记、六键规范顺序列表 `codex, qodercli, deepseek-harness, hermes, qoder, qoder-ide`；`--ignore-agent-tools` 不改变 |
| `specify render-agents --ai <v>` | removed / unknown / annotated non-render | `typer.BadParameter` → exit 2；零写入 | 传入值逐字、原因（removed/unknown/annotated non-render）、六键列表、合法 render 值 `qodercli`、`qoder-ide` |
| `copy_local_templates(project, v, ...)` | `<v> ∉ AGENT_CONFIG` | `KeyError`（触碰 fs 前） | 含 key；不创建目录/文件、不 fallback |
| `render_agents_for_tool(project, v)` | `<v> ∉ AGENT_CONFIG` | `KeyError`（触碰 fs 前）；supported annotated 返回零统计（不触碰目标） | 含 key；不静默返回空统计 |
| `get_assistant_profile(v)` | 未知 | `KeyError` | 含 key |
| 交互选择（init 无 `--ai`） | 默认项 | 默认 `_OFFICIAL_ASSISTANT_KEYS[0]` = `codex`；选项只列六键 | `select_with_arrows` 默认 `codex` |
| `specify check` | — | 只遍历六键 | `AGENT_CONFIG` 六键 |

### E-11 — Documentation Projection（文档投影）

- `docs/reference/cli/supported-agent-tools.md`：支持矩阵恰 6 行，列 `Key | Name | Tier | Agent folder | CLI required | Official source`，顺序 E-01；含 Qoder 三产品差异表（产品形态、官方入口/安装、requires_cli/检查语义、Tier、项目目录、命令表面、指令/规则、Agent 定义表面、共享 agent 渲染、skills、历史与记忆、旧 key 语义；带来源与 2026-12-24 捕获日期/Assumption）与 DSH 来源/假设表；`--ai` 语法行按六键顺序。
- Per-tool CLI 页：保留更新 `codex-cli.md`、`hermes-agent.md`、`qoder-cli.md`；新增 `deepseek-harness.md`、`qoder.md`、`qoder-ide.md`；删除 `claude-code.md`、`github-copilot.md`、`opencode.md`。
- `docs/reference/skills/`：删除 `claude.md`、`copilot.md`；更新 `qoder.md`（key `qodercli`）、`sdd-project-setup.md`（六键或 owner 指针）。
- 每条 per-tool 页/矩阵/差异表/来源表产品事实 MUST 带官方来源 URL 与 `verified 2026-12-24` 或 Assumption 标记（C-12/C-28/C-29）。
- 其他 live 文档（README/installation/quickstart/overview/commands instructions/agents/tools/agents reference/instructions template/.specify/instructions）：不再把三键列为当前支持或格式指引；历史 dated 文档/词条正文不改；glossary 既有 `Qwen Code CLI` user 词条冲突记录待确认（不静默覆盖、不新增过时陈述）。
- 非支持适配器列表（`history`/`session`/`manage-agents`/`archive-session`/better-harness）中的旧工具名仅作宿主适配器列表明示范围保留。

### E-12 — Lifecycle & Scope Closure（生命周期载体与范围闭合）

- `.specify/features.md` 第 138 数据行：Status `Draft → Planned`（本阶段），Spec Path `.specify/specs/138-agent-support-rebalance/requirements.md`，Feature Details `.specify/features/138-agent-support-rebalance.md`，Last Updated 同趟；`**Total Features**: 132` 与 132 数据行一致；其他行（022/123/124/128/131/135/136/137 等）状态不动。
- `.specify/features/138-agent-support-rebalance.md`：`**Status**: Draft → Planned`，Latest Review/Status Tracking 追 plan 记录。
- 范围闭合（FR-020/SC-011）：基线 `9c5b6398…`；比较单元 `git diff --name-only <base>` ∪ `git ls-files --others --exclude-standard`；允许集 = EAS 快照 ∪ 规格子树证据类 ∪ 生命周期目标类 ∪ 阶段 wrap-up 记录类 ∪ plan 声明既有文件更新/删除/新增类；允许集外路径数 0；结构不变量（六键单 owner、无第二支持表、无伪造 DSH 目录/ignore、共享 Qoder agent 无 maxTurns/color、镜像未手改、历史未改、主仓/他线未触碰、无 push）；推翻条件与复算命令见 `feature-ref.md` / quickstart。

## 不变量（I-01…I-16）

| ID | 不变量 | 关联 |
|---|---|---|
| I-01 | 官方支持集是且仅是 E-01 六键有序闭集，`AGENT_CONFIG` 与 `_OFFICIAL_ASSISTANT_KEYS` 同序；移除三键不在任何支持表/生成映射/官方结果中 | FR-002, FR-003, SC-001, SC-002 |
| I-02 | 六键 profile 全字段与六键支持矩阵/派生表逐项一致；`officially_supported` 对六键为 True；未知 key 查 profile 抛 KeyError | FR-013, SC-001 |
| I-03 | folder 唯一性对非 Qoder 键成立；Qoder 家族三键同 `.qoder/` 是唯一允许例外 | FR-011, FR-013, SC-001, SC-005 |
| I-04 | 任何不在 `AGENT_CONFIG` 的 `--ai` 值在写盘前拒绝（精确大小写敏感，不归一化）；`--ignore-agent-tools` 不绕过；交互默认 `codex`；`check` 只遍历六键 | FR-004, SC-002 |
| I-05 | DSH 命令表面仅为 `.dsh/skills/speckit-<stem>/SKILL.md` 目录包；frontmatter 恰三字段；description 来源唯一；正文 `$ARGUMENTS` 原样 + 固定说明；无伪造 `.dsh/commands`/`.dshignore`/`.dsh/skills` link；arg_format None；重复生成逐字节幂等；coverage 100% | FR-007, FR-008, SC-004 |
| I-06 | Qoder `qodercli`/`qoder-ide` 共享 `.qoder/agents` 渲染仅共同字段 `name`/`description`/`model`/`tools`/`skills`；`maxTurns`/`color` 不写入并计 unmapped；unmapped 键名排序去重报告；双键输出逐字节一致、交替/重复幂等、manifest 每文件一条 | FR-010, FR-011, SC-005 |
| I-07 | `render-agents` 合法值恰 `{qodercli,qoder-ide}`；`qoder`/`codex`/`hermes`/`deepseek-harness` 以及 removed/unknown 以 BadParameter exit 2 拒绝且零写；`render_agents_for_tool` 仅对 supported annotated 零统计跳过；unknown 抛错 | FR-004, FR-007, FR-010, FR-011, SC-002, SC-004 |
| I-08 | 遗留物候选恰为 E-07 四类枚举；移除列表 `{path,kind}` 与保留列表 `{path,reason}` 按路径确定性排序且不依赖 ai_assistant；候选路径未过各自门控项（摘要不符/清单哈希不符/链接目标不符/形态不符）一律保留并按闭集 reason 上报；枚举候选之外的用户文件/目录零触碰且不进入报告；Qoder 共享面在新增 legacy 候选枚举中零触碰（不新增 `.qoder/` 候选）；既有 obsolete kinds 含目录删除语义按 C-36 不变 | FR-005, SC-003 |
| I-09 | init 与 migrate 共用同一决策函数；migrate dry-run 零写、apply archive-first、候选保留项非阻塞点名（path+reason）、幂等；既有 obsolete 资产范围/语义不变 | FR-005, SC-003 |
| I-10 | 指令别名闭集仅含受支持面（E-09）；旧别名不创建/不期望；sanitize/research 清单同步；别名目标为 canonical `.specify/instructions.md` / `.specify/skills` | FR-014, SC-007 |
| I-11 | 仓库 dogfooding 删除集仅框架自产旧产品产物；保留 `.claude/settings.local.json`/`.qoder/settings.local.json`/Qoder 产物/受支持根别名；`.qoder/agents` 重渲染无旧字段且 manifest 完整；`.specify/instructions.md` 六键口径；镜像零漂移且不手改 | FR-015, SC-007 |
| I-12 | 文档矩阵恰六行且按官方顺序，列齐全；每篇 per-tool 页产品事实均带官方来源 URL 与 2026-12-24 日期或 Assumption；Qoder 差异表/DSH 来源假设表存在并带来源日期；被移除产品页/模板/资产/测试专用文件删除；历史 dated 文档未改；glossary 用户词条不静默覆盖 | FR-009, FR-016, FR-022, SC-008 |
| I-13 | 受影响 testing pin 同趟重钉且既有保留行为断言未被删除/跳过/放宽；新守卫覆盖六键闭集、拒绝、清理、Qoder render、DSH、别名/文档矩阵；至少一次具名变异演练转红后复原；测试经唯一入口 | FR-017, SC-009 |
| I-14 | 生命周期两载体同趟 Draft→Planned，Total Features 132 不变，其他特性行状态不动；plan 不落 Implemented | FR-018, SC-010 |
| I-15 | 原文逐字不变（310 chars / 440 bytes / SHA-256 e7a4…）且范围闭合允许集之外路径数 0；禁止 push/切分支/建删 worktree/写主仓/写状态脊/回改历史 | FR-001, FR-006, FR-020, FR-021, SC-010, SC-011 |
| I-16 | 单 owner 与零第二机制：支持集只有 `AGENT_CONFIG`/派生表；无第二支持表/服务/依赖/常驻 instructions 新节；Python >=3.8；现有 CLI 语法兼容 | FR-002, FR-013, FR-021 |

## 校验规则（V-01…V-20）

| ID | 规则 | 判定 | 关联 |
|---|---|---|---|
| V-01 | 六键闭集/顺序断言：`set(AGENT_CONFIG) == set(_OFFICIAL_ASSISTANT_KEYS) == {codex,qodercli,deepseek-harness,hermes,qoder,qoder-ide}` 且 `list(...) == 官方顺序`；removed 三键缺席 | 守卫 | FR-002, SC-001 |
| V-02 | profile 全字段逐键断言（name/folder/install_url/requires_cli/tier/command_directory/command_format/arg_format/skills_symlink/officially_supported）；DSH arg_format is None；`command_format == "SKILL.md"` | 守卫 | FR-013, SC-001 |
| V-03 | 派生映射闭集断言：`_ASSISTANT_COMMAND_DIRS` / `_ASSISTANT_EXTENSIONS` / `_ASSISTANT_COMMAND_FRONTMATTER` / `_ASSISTANT_ARG_FORMATS` / `_SKILLS_SYMLINK_ASSISTANTS` / `_INSTRUCTIONS_FILE_MAP` / `_IGNORE_FILE_MAP` / `_AGENT_METADATA_MAPPING` 精确键集与值；removed 键零出现 | 守卫 | FR-003, FR-013, SC-001, SC-002 |
| V-04 | 拒绝：init removed/unknown/大小写/空白/带 `--ignore-agent-tools` 退出 1，stderr/stdout 含输入值+removed/unknown+六键列表，目标路径零文件创建；render-agents removed/unknown/annotated 退出 2（BadParameter），消息含输入+原因+六键+`qodercli, qoder-ide`，零写；helper unknown 抛 KeyError | 守卫 | FR-004, SC-002 |
| V-05 | 默认项与 help/check：`_OFFICIAL_ASSISTANT_KEYS[0]=="codex"`；select_with_arrows default; `specify check` 输出仅六键；`--ai` help 不含 removed 键 | 守卫 | FR-002, FR-004, SC-002 |
| V-06 | DSH 生成 bundle：每个 canonical stem 生成 `.dsh/skills/speckit-<stem>/SKILL.md`；frontmatter 恰 3 字段且 description 来自 short-description/description；非法 stem 失败；正文 marker+输入说明+`$ARGUMENTS` 原样；`{ARGS}` 空串；`__AGENT__` deepseek-harness；重复生成字节一致；无 `.dsh/commands`/`.dshignore`/`.dsh/skills`；coverage 100% | 守卫 + 夹具 | FR-007, FR-008, SC-004 |
| V-07 | Qoder 共享 render：源 metadata 含 user-invocable/disable-model-invocation/run-turn-budget/display-color 时 qodercli/qoder-ide 输出不含 maxTurns/color/对应字段；`stats["unmapped"][slug]` 排序去重键名；CLI/init 输出 distinct 键名；退出 0；双键输出字节一致；重复/交替无新增 backup；manifest 每文件一条 | 守卫 | FR-011, SC-005 |
| V-08 | 遗留物枚举：构造四类候选 + 候选保留冲突项 + 非候选用户文件/目录夹具，断言 removals 排序 `{path,kind}` 四 kind、preserved 排序 `{path,reason}` 四 reason 且仅覆盖候选路径未过门控项（非候选用户文件/目录零触碰且不入报告）、不存在/陈旧 manifest entry 清理、Qoder 共享面无新增候选、既有 obsolete kinds 语义不变 | 守卫 | FR-005, SC-003 |
| V-09 | init/migrate 同源与幂等：同一夹具上 init 删除集合 == migrate dry-run 计划集合（legacy 四类，archive-first）；apply 后 dry-run clean；二次 init removed 空；候选保留项持续上报且不 blocked（非候选用户文件/目录不变且不入报告）；migrate 无 detected surface 时 legacy 仍产生 | 守卫 + 集成 | FR-005, SC-003 |
| V-10 | 别名闭集：临时项目运行 generate-instructions，恰创建受支持指令别名、不创建 removed 别名、不创建 skills 目录链接（`_SKILLS_SYMLINK_ASSISTANTS` 链接由 CLI 创建）；sanitize COMPAT 期望/research 排除清单等于 E-09；broken-symlink 检查按新清单工作 | 守卫 | FR-014, SC-007 |
| V-11 | 仓库 dogfooding：被移除路径不存在；保留路径存在；`.qoder/agents` 39 文件无 maxTurns/color 且 manifest entries 覆盖全部；`.specify/instructions.md` 六键；镜像 `sync-mirrors --check` rc0；无旧 alias 符号链接 | 守卫 + 仓库检查 | FR-015, SC-007 |
| V-12 | 文档投影：矩阵六行顺序/列与 owner 对照；全部 per-tool 页事实来源/日期（2026-12-24）或 Assumption 标记断言；差异表/DSH 来源假设表关键事实断言；被移除 pages 不存在；新增 pages 存在；glossary user 词条未被改写且冲突证据存在 | 守卫 | FR-009, FR-016, FR-022, SC-008 |
| V-13 | 历史只读：`git diff 9c5b6398 -- .specify/specs/<旧编号> .specify/archive .specify/history .specify/session .specify/knowledge docs/reference/history` 对历史既有路径为空（排除本 spec 子树与允许的 wrap-up 记录新增类；session/knowledge 仅允许本线新建的 wrap-up 记录，既有历史文件不得修改）；features 既有行状态未变 | 证据/守卫 | FR-006, FR-021, SC-002, SC-010 |
| V-14 | 测试 pin 更新：81 modify 文件断言按 feature-ref 表重钉；5 removed-only 测试删除；4 new 守卫存在并覆盖；既有保留行为断言未删除/跳过/放宽（diff 审核）；唯一入口运行（`--serial`/`--workers 4`） | 守卫 + 证据 | FR-017, SC-009 |
| V-15 | 测试效率与预算：plan/requirements 不跑套件（E3 not-run-docs-only，六字段）；implement 定向 `--workers 4`/`--serial`，全量按 136 两槽位；无 `--full` 于 plan | E3/证据 | FR-017, SC-009 |
| V-16 | 变异演练：恢复 removed key/注入共享 color/伪造 `.dsh/commands` 至少各使具名守卫转红后复原并转绿 | 证据 | FR-017, SC-009 |
| V-17 | 生命周期：features.md 138 行 Planned、Total Features=132、数据行=132；detail Planned；其他行状态不变；`test_registry_completeness` 通过 | 门/守卫 | FR-018, SC-010 |
| V-18 | 范围闭合：EAS 快照含 list_sha256；变更集逐路径归类；允许集外路径数 0；允许集内结构不变量扫描（无 maxTurns/color、无 `.dsh/commands`/`.dshignore`、无第二支持表） | 证据/脚本 | FR-020, SC-011 |
| V-19 | 原文逐字：`**Input**` payload 310 chars/440 bytes/SHA-256 e7a4…；比较窗口仅引号内 payload | 证据 | FR-001, SC-011 |
| V-20 | 非目标守卫：无 push/分支/worktree/主仓/状态脊改动；无新 key/依赖/服务；版本 Python >=3.8；无 `.bak`；`vscode-settings.json`/`codexignore-template` 保留 | 证据/审查 | FR-021, SC-010 |

## 状态转换

### S1 — 支持集生命周期（模型层，非运行时状态机）

`旧六键支持集` →（实施本特征）→ `新六键闭集`（`AGENT_CONFIG`/派生表/分支/文档/测试/dogfooding 同趟）。不存在中间半支持态：三键从所有表移除且拒绝；新键按逐键裁决在所有表同步登记（无条目者按 C-04/FR-013 显式保留无条目）。

### S2 — init / render / refusal 转换

| 输入 | 校验前 | 校验后/结果 | 副作用 |
|---|---|---|---|
| `init --ai <removed/unknown>` | 解析项目路径 | exit 1，消息含输入+removed/unknown+六键 | 零文件系统写（不创建目标目录/不复制/不建分支/不查 CLI）；`--ignore-agent-tools` 同 |
| `init --ai <valid six>` | 通过校验 | 按 profile：requires_cli 检查（或跳过）→ 模板/命令/指令/ignore/skills link/渲染（render 模式）→ 清理 obsolete + legacy 报告 → 写 source stamp | 正常写入；不触碰四类 legacy 候选路径之外的用户文件/目录（既有 obsolete kinds 按 C-36 不变）；候选保留项非阻塞上报 |
| `render-agents --ai <removed/unknown/annotated>` | — | exit 2 BadParameter 消息含输入+原因+六键+合法 render | 零写；不创建 `.qoder/agents` |
| `render-agents --ai qodercli|qoder-ide` | — | 成功渲染 `.qoder/agents/{slug}.agent.md`，unmapped + distinct 键名报告，exit 0 | 仅写目标/清单/必要时 backup；幂等 |
| `copy_local_templates(unknown)` | — | KeyError 前抛 | 零 mkdir/复制 |
| `render_agents_for_tool(unknown)` | — | KeyError 前抛 | 零写 |
| `render_agents_for_tool(supported annotated)` | — | 零统计返回 | 零写 |

### S3 — legacy cleanup / migrate 状态转换

- 候选判定：候选路径存在且满足移除条件 → `removal`；候选路径存在但不满足 → `preserved(reason)`；不存在 → 无记录（manifest entry 存在且文件不存在 → 陈旧条目清理）；非候选路径的用户文件/目录不进入候选枚举（零触碰、零报告）。
- init：对四类 legacy 候选仅 `unlink` 文件/symlink，不删除目录/候选路径之外的用户文件，不新增 Qoder `.qoder/` 清理；既有 obsolete kinds 按既有语义（含 `obsolete-skill-dir` 目录删除）不变；输出候选 preserved 行；二次运行 removals 为空。
- migrate dry-run：同一决策集生成 `archive` items（dimension `migration-residue` 等），不写盘；候选 preserved 进 `notes`；无 detected surface 仍产出 legacy 候选。
- migrate apply：archive-first（记录 recover 路径），移除 manifest entries；候选保留项不 blocked；apply 后 dry-run 无 legacy item（候选 preserved 仍上报/或按 notes 保留）。
- 幂等：重复执行同一候选集结果稳定、无重复条目；排序确定。

## FR / SC 对应（摘要）

| 区域 | 实体 | 不变量 | 校验 | FR | SC |
|---|---|---|---|---|---|
| 支持集/画像/派生表 | E-01, E-02, E-03 | I-01…I-03, I-16 | V-01…V-03 | FR-002, FR-003, FR-013 | SC-001, SC-002 |
| 拒绝与零副作用 | E-10 | I-04 | V-04, V-05 | FR-004 | SC-002 |
| DSH | E-03, E-04, E-05 | I-05 | V-06 | FR-007, FR-008, FR-009, FR-022 | SC-004 |
| Qoder 家族/共享 render | E-02, E-05, E-06 | I-03, I-06, I-07 | V-02, V-07 | FR-010, FR-011, FR-012 | SC-005, SC-006 |
| 遗留物清理/迁移 | E-07, E-08 | I-08, I-09 | V-08, V-09 | FR-005 | SC-003 |
| 别名/镜像/dogfooding | E-06, E-09 | I-10, I-11 | V-10, V-11 | FR-014, FR-015 | SC-007 |
| 文档/模板/glossary | E-11 | I-12 | V-12, V-13 | FR-006, FR-009, FR-016, FR-022 | SC-002, SC-008 |
| 测试/生命周期/范围闭合 | E-12 | I-13…I-15 | V-13…V-20 | FR-001, FR-017…FR-021 | SC-009, SC-010, SC-011 |
