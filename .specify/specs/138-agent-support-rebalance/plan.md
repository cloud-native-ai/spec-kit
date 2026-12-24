# Implementation Plan: Agent Support Set Rebalance（代理支持集再平衡）

**Branch**: `138-agent-support-rebalance` | **Date**: 2026-12-24 | **Spec**: `.specify/specs/138-agent-support-rebalance/requirements.md`
**Requirement → Feature**: `138-agent-support-rebalance` → Feature 138 Agent Support Rebalance（代理支持集再平衡）
**Input**: Specification from `.specify/specs/138-agent-support-rebalance/requirements.md`
**Execution Record**: requested=24 / effective=1 / effective_reason=single-unit（plan 单执行体；内部同作者只读审计子代理不计写并发）

> **Concurrency obligation（执行义务，按指针抵达）**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This template restates none of their rules.

## Summary

将 Spec Kit 官方代理支持集从旧六键（claude/codex/qoder/opencode/hermes/copilot）再平衡为新六键 `codex`、`qodercli`、`deepseek-harness`、`hermes`、`qoder`、`qoder-ide`（Tier1：codex/qodercli；Tier2：其余四键）：移除 opencode/GitHub Copilot/Claude 并在所有入口写入前拒绝旧键或未知 key；以枚举式框架自产规则清理/归档升级遗留物（四类 legacy，init 与 migrate 同源，四类候选仅按门控 unlink 文件/链接（不删目录/候选外用户文件；既有 obsolete kinds 语义不变），候选保留项按 path+reason 非阻塞上报，非候选用户文件/目录零触碰且不进入报告）；按官方来源与显式假设边界新增 DeepSeek Harness（`.dsh/`、requires_cli False、`.dsh/skills/speckit-<stem>/SKILL.md` user-invocable bundle、arg_format None、annotated）；显式支持 Qoder 家族三产品（`qoder`=Qoder Desktop annotated、`qodercli`=Qoder CLI render/CLI 检查二进制 `qodercli`、`qoder-ide`=Qoder IDE render），共享 `.qoder/`、`.qoder/commands`、`.qoder/skills` 与 CLI/IDE 共享 `.qoder/agents`（仅共同字段 `name`/`description`/`model`/`tools`/`skills`，CLI 独有 `maxTurns`/`color` 计 unmapped）；收敛指令别名/镜像/文档/glossary/测试 pin/仓库 dogfooding 与范围闭合。设计以 `AGENT_CONFIG`/派生表为唯一 owner，复用既有 generate_commands / render_agents_for_tool / plan_obsolete_framework_asset_removals 引擎，不新增第二支持表、服务或依赖。

## Technical Context

**Language/Version**: Python `>=3.8`（`pyproject.toml` 既有 `requires-python`；实测 Python 3 可用）；主源码 `src/specify_cli/__init__.py` 6424 行 / 245,484 字节。
**Primary Dependencies**: 无新增第三方依赖；既有 `typer`/`rich`/`httpx[socks]`/`platformdirs`/`readchar`/`truststore` 不变；复用 `scripts/python/sync-mirrors.py`、`regen-command-copies.py`、`sanitize-utils.py`、`tests/` 唯一入口 `scripts/bash/run-tests.sh`。
**Storage**: 文件系统/项目模板与 JSON render manifest（`.specify/agents/.render-manifest.json`）；无数据库/缓存/持久索引/第二注册表；legacy 注册表常量钉在 sanctioned `OBSOLETE-ASSET-REGISTRY` 区域。
**Testing**: pytest 经唯一入口 `SPECKIT_PYTHON=<python> bash scripts/bash/run-tests.sh`；定向单节点/文件 `--serial`、一般小集 `--workers 4`，严禁 plan/requirements 阶段 `--full`；plan 阶段 docs-only E3 `not-run-docs-only`；新增 4 守卫 + 86 pinned-test 修改 + 5 删除 + 变异演练。
**Target Platform**: POSIX/Linux 开发宿主（CLI 跨平台 Python 3.8+）；目标项目表面跨 macOS/Windows/Linux 文档口径；不联网运行时。
**Project Type**: single（框架源 + 同仓 `.specify/` 运行时投影，two hats；发布物 `templates/`/`shared/`/`scripts/`/`skills/`/`src/`）。
**Performance Goals**: 无吞吐指标；确定性/幂等优先（重复 init/render 逐字节一致、排序列表、零网络、CLI 校验零写）。
**Constraints**: 写入前拒绝（精确大小写敏感、不归一化）；四类新增 legacy 候选 cleanup 仅 unlink 文件/链接（绝不删目录/候选外用户文件，永不新增 `.qoder/` 清理；既有 obsolete kinds 含目录删除语义不变）；唯一 owner `AGENT_CONFIG`/派生表；镜像不手改；历史 dated 档案只读；不 push/不切分支/不建删 worktree/不写主仓/不写状态脊；Python >=3.8 与既有 CLI 语法兼容；文档事实带官方来源/2026-12-24 或 Assumption；文档不复制 vendor 正文、不引入新常驻 instructions 顶层节。
**Scale/Scope**: 22 FR / 11 SC / 12 Shared Strings / 20 Assumptions / 3 contracts 48 clauses / 12 entities / 16 invariants / 20 validation rules / 10 quickstart scenarios；六键支持集；模板 3 修改 + canonical 33 stems（DSH 33 bundles）；文档 CLI 7→7 页（4 修改 + 3 新增，删 3；per-tool 6 页）+ skills 13→11 + 其他 ~12 页；仓库 dogfooding 删除 183 路径 + `.qoder/agents` 39 重渲染 + `.qoder/commands` 3 重生成 + manifest 28→39 entries；测试 86 modify/4 create/5 delete；镜像 shared 153 / scripts 147 / templates 23 / skills 540+163 / agents 20 对。

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Core Principles Compliance** (rendered from `.specify/constitution.md` v1.23.0, 26 principles in document order):

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | 全部 22 FR / 11 SC 追溯至本 plan + `feature-ref.md` §3/§4 与 contracts C-01…C-48；`research.md` 实测支撑 |
| II | Feature-Centric Development | ✅ Pass | Feature 138 既有行/详情同趟 `Draft → Planned`、Total Features 132 不变；022/136/137 等只读不改（C-42） |
| III | Intent-Driven Development | ✅ Pass | 5 条承重决策 T-001…T-005（三产品键/DSH bundle/旧键拒绝/枚举清理/共享字段）按 decision-tension owner 记录反题、证据、代价与重开条件 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 3 契约 C-01…C-48 先行；4 新守卫 + 86 pin 同趟更新 + 5 删除 + 变异演练（C-39/C-40）；实现先红后绿 |
| V | AI Agent Integration Standards | ✅ Pass | 官方支持集关闭为六键（C-01/C-02）；`AGENT_CONFIG` 是唯一 owner 且覆盖旧名册（原则自身规定 code 优先）；未知/removed 拒绝（C-31…C-33） |
| VI | Continuous Quality & Observability | ✅ Pass | 版本/迁移说明/文档更新；无 `.bak`（C-48）；根因修复落在生成器/引擎/守卫（C-09/C-18/C-39）；不加投机功能（C-43） |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 本阶段止于 Planned（不落 Implemented，C-42）；E3 `not-run-docs-only`；Pre-Status-Flip 未触发；既有行不回退 |
| VIII | Code as the Single Source of Truth | ✅ Pass | 现状以只读源码/测试/镜像实测（research M-01…M-16）为准；文档矩阵为投影并由守卫对照 owner（C-27） |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 复用既有 CLI/生成器/清理函数/镜像脚本；零新服务/调度器/存储/依赖/第二支持表（C-43） |
| X | Documentation Naming & Location Conventions | ✅ Pass | 新页命名 `deepseek-harness.md`/`qoder.md`/`qoder-ide.md` 遵循 sibling 约定；工具强制名（`SKILL.md`/`*.agent.md`/保留文件名）保留；无嵌套 README（C-12/C-16） |
| XI | Dogfooding (Self-Application) | ✅ Pass | 走自身 SDD 链；两顶帽子分清：框架源改 `src/`/`templates/`/`shared/`/`scripts/`/`skills/`，镜像由 `sync-mirrors.py` 生成；仓库 dogfooding 按 FR-015 清理/重渲染（C-24/C-25/C-41） |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用既有引擎 `generate_commands`/`render_agents_for_tool`/`plan_obsolete_framework_asset_removals`/`cleanup_obsolete_framework_assets`/`sync-mirrors.py`/`regen-command-copies.py`；不新增 Tool/脚本体系 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 提升 Task Understanding（三产品差异表/DSH 来源假设）与 Change Validation（封闭支持集/拒绝/清理守卫/变异）；不加评分/报告系统 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | `AGENT_CONFIG`/派生表唯一 owner；契约/文档/矩阵按指针/投影引用；glossary 用户词条不静默覆盖（C-13/C-27/C-45） |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 拒绝消息含输入值+原因+六键+合法 render 值（C-31/C-32）；文档带来源/前提/Assumption；输出不泄内部实现细节 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 实测校正：repo `.claudeignore` digest 与退役模板不同（M-05/M-11）、manifest 28 vs 39 unlisted（M-05）均在 research/契约披露；决策异常按契约停止；子代理注入 fast-fail 子句 |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 无新顶层目录（`.dsh/` 为工具强制目标目录，运行期项目表面）；临时 root 用已忽略 `.specify/.tmp/`（quickstart S-10）；`.specify/specs/138-.../` 既有子树 |
| XVIII | Grounded Naming | ✅ Pass | 键名/产品名来自用户委托与 requirements（`deepseek-harness`/`qodercli`/`qoder-ide`/`Qoder Desktop`/`Qoder CLI`/`Qoder IDE`）；文档页名遵循 sibling 约定；改名跨引用同趟（C-02/C-12/C-29） |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 用户视图：`specify init --ai <key>` 六键清楚；错误消息列六键/合法 render 值；差异表/来源表让差异可读；单次改进聚焦支持集再平衡一个维度 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 定向测试经唯一入口 `--serial`/`--workers 4`；不缩选择/不跳过；E3 docs-only 不运行套件；实现全量按 136 两槽位（C-40） |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 修改的 scripts 保留 `-h/--help`、`--version`、未声明选项非零、零副作用边界；不新增功能脚本；`script-interface-check.py` 无新增违规（C-41） |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本 plan 入口重读规则/状态脊；research/plan 记录按规则修订轨迹；checkpoint/wrap-up direction audit 记录 on-track |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 本变更由 AI 撰写，实施后按 `.specify/workflow/git.md` 的 AI review 流程（直合 trunk + 读合并历史 AI review）；本阶段不落实现/不 push |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | CLI 命令保持 external 人类入口；不新增 human command/surface；内部引擎/生成器契约不变；help/文档更新保持可读（C-22/C-26） |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | `requirements.md` `**Input**` 逐字保留（310 chars / 440 UTF-8 bytes / SHA-256 `e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a`，C-47）；三诉求（移除三产品/新增 DSH/三 Qoder 产品与差异）逐项落 FR/契约 |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 新写入均在已跟踪规格子树/载体/证据；临时 root 用 `.specify/.tmp/`（已忽略）；提交前 `gitignore-gate.py classify`；无未忽略 scratch；不创建新 runtime dir（C-47） |

**Gates Status**: ✅ 26 Pass + 0 Partial + 0 Fail；无无理由 Fail。

**Re-check after Phase 1**: 2026-12-24 — 设计产物（research M-01…M-16/R-01…R-22、data-model E-01…E-12/I-01…I-16/V-01…V-20、contracts 3 文件 C-01…C-48、quickstart S-1…S-10、feature-ref）落盘后复检同表 26 行：全部仍 Pass；XIV（单 owner）与 XVI（异常披露）以实测为准；Complexity Tracking 无违规行。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file; it MUST NOT restate the criteria table, the rejection list or the threshold table.*

Fields: `decision`, `antithesis`, `binding_constraints` (with `pole_a` and `pole_b`), `discriminating_evidence`, `expected_sacrifice`, `revision_trigger`; record identifier `tension_id` (`T-NNN`).

### T-001 — 三产品独立 key 与共享 `.qoder/` 家族例外，而不是保留单 key

- **decision**: Qoder 家族以三个独立官方 key `qoder`（Desktop）/`qodercli`（CLI）/`qoder-ide`（IDE）登记，各自拥有 name/URL/requires_cli/tier/agent 模式；三者共享 `.qoder/` 并由 folder 唯一性守卫显式允许家族例外；旧 `qoder` key 语义按产品名重新指派为 Desktop（C-06、C-07、C-08）。
- **antithesis**: 保留单一 `qoder` key 作为 CLI 目标，仅在文档中附加 Desktop/IDE 的说明或另设不参与支持表的说明条目；当团队只需要 CLI 且希望最小化 key 数量/升级迁移时它更优——既有 `--ai qoder` 调用与 folder 唯一性守卫无需改动，支持表面积更小。
- **binding_constraints**:
  - pole_a: requirements FR-010/FR-011/SC-005 要求三产品均为显式支持 key 且各有 profile、入口 URL、CLI 检查语义、文档页与矩阵行，同时官方 sources 证实三者共享 `.qoder/`（2026-12-24 证据）。
  - pole_b: 支持集必须保持单一 owner/最小闭集与既有兼容语义（旧 `qoder`=CLI），folder 唯一性守卫与既有用户 `--ai qoder` 调用不应被破坏。
- **discriminating_evidence**: 以含 `.qoder/` folder 的夹具执行 `get_official_assistants()`、三键 `get_assistant_profile()` 与 `detect_configured_assistants()`：三 key 方案返回三个不同 profile（name/URL/requires_cli/tier 各异）且检测恰返回 `["qodercli","qoder","qoder-ide"]`（folder 例外通过）；单 key 方案只能返回一个 profile，无法同时表达三个明确支持目标且检测只返回一个 key。结果二值（三 profile + 三键检测通过 / 单 profile 无法满足）。
- **expected_sacrifice**: SC-005 Source ↓ 旧 `qoder` key 从 CLI 语义改为 Desktop，既有 `--ai qoder` CLI 用户必须迁移到 `--ai qodercli`，`render-agents --ai qoder` 从合法变拒绝；folder 唯一性守卫需引入唯一家族例外，测试/文档/迁移说明同步改造成本增加。
- **revision_trigger**: 若官方 Qoder 文档改为三产品使用互不相同的项目目录，或连续两个发布周期出现旧 `--ai qoder` 迁移造成的显著用户失败且无文档修正路径 → 重开评估是否需要独立目录/迁移别名（不静默改判）。

### T-002 — DeepSeek Harness 命令以 `.dsh/skills/speckit-<stem>/SKILL.md` user-invocable bundle 承载，而不是伪造 `.dsh/commands`

- **decision**: DeepSeek Harness 命令表面采用项目级 user-invocable skill 目录包 `.dsh/skills/speckit-<stem>/SKILL.md`（frontmatter 恰三字段 `name`/`description`/`user-invocable: true`，`arg_format` 为 `None`，正文保留 `$ARGUMENTS` 字面并插入固定无运行时替换输入说明），不创建或宣称 `.dsh/commands` 项目级命令目录（C-16、C-17）。
- **antithesis**: 仿照其他 CLI 工具创建 `.dsh/commands/speckit.<stem>.md` 平文件命令表面并声明 `$ARGUMENTS` 替换；当 DSH 后续文档提供项目级命令文件目录、或用户期望与 Codex/Qoder 相同的 slash 命令文件布局时它更优——生成器可直接复用现有 `speckit.<stem>.<ext>` 平文件路径与 `$ARGUMENTS` 约定。
- **binding_constraints**:
  - pole_a: 官方 DSH 文档（2026-12-24 证据）仅记载项目技能发现根 `<projectRoot>/.dsh/skills` 与 `dsh-commands` 插件注册表，未文档化项目级自定义命令文件目录与 `$ARGUMENTS` 替换；FR-008/FR-009 要求不臆造未证实约定、能力缺口保持保守/annotated。
  - pole_b: 命令表面必须能在官方已证实的发现机制内被用户触发且与既有生成/覆盖统计/镜像生成管线一致，便于 init 与测试验证。
- **discriminating_evidence**: 读取 `test-evidence/external-facts-2026-12-24.txt` 的官方 subsystems/skills 与 subsystems/commands 摘要并运行生成夹具：选定方案产出 `.dsh/skills/speckit-plan/SKILL.md`（三字段 frontmatter、`user-invocable: true`、含固定输入说明）且 `.dsh/commands` 不存在；伪造方案会生成官方文档从未定义的项目目录并声明 `$ARGUMENTS` 替换。结果二值（官方技能根存在且无伪造命令目录通过 / 出现伪目录或无法引用官方发现根）。
- **expected_sacrifice**: SC-004 Source ↓ DSH 用户没有与其它工具同形的 `.dsh/commands` 平文件 slash 命令与 `$ARGUMENTS` 运行时替换契约，只能按 DSH skill 调用方式使用；覆盖统计/生成器/测试需新增 `SKILL.md` 目录包识别与验证复杂度。
- **revision_trigger**: 官方 DSH 文档发布项目级自定义命令文件目录或 `$ARGUMENTS` 替换语义（Q-03 触发条件）→ 新建 dated 外部证据文件记录 URL/日期/摘要，重开 clarify/plan 变更决定是否新增原生命令表面并保留/迁移现有 bundle；新证据与已钉死裁决冲突时按 fast-fail 停在异常点。

### T-003 — 旧键/未知 provider 在写入前显式拒绝，而不是保留别名或迁移 shim

- **decision**: 任何不在 `AGENT_CONFIG` 的 `--ai` 值（含 `claude`/`copilot`/`opencode`、大小写/空白变体与其他未知字符串）在所有入口以精确大小写敏感成员校验在任何写盘/模板复制/分支创建/CLI 检查前拒绝：init 退出 1、render-agents 以 `BadParameter` 退出 2、写盘 helper 抛 `KeyError`；不保留别名、自动映射或通用 fallback（C-31、C-32、C-33）。
- **antithesis**: 为旧 key 保留弃用别名/迁移 shim（例如把 `claude`/`copilot`/`opencode` 映射到某个当前受支持 key 或通用命令复制并打印 warning），当存在大量既有脚本/CI 仍调用旧 `--ai` 值需要平滑升级窗口时它更优——短期内不中断既有调用方。
- **binding_constraints**:
  - pole_a: 用户委托与 FR-002/FR-004 要求移除三键支持、支持集关闭为恰六键、无半支持或静默回退；旧键必须被显式拒绝且消息指出支持六键。
  - pole_b: 旧工作区升级与既有 CLI 调用方需要可预测的错误与迁移指引，不能因宽泛 fallback 生成错误的命令/agent 资产或留下隐性支持。
- **discriminating_evidence**: 在空目标路径执行 `specify init <tmp> --ai claude --no-git --ignore-agent-tools`：选定方案退出非零且目标目录/`.specify` 不存在；别名 shim 方案退出 0 并生成项目/命令文件（或静默改写到其他 key）。再执行 `specify render-agents --ai qoder`：选定方案退出 2 且零写入，shim 方案会渲染或接受。结果二值（退出非零且零写入 / 有写入或接受）。
- **expected_sacrifice**: SC-002 Source ↓ 被移除 key 的既有自动化调用将立即失败并需迁移；旧 `render-agents --ai qoder` 工作流也被拒绝；错误消息/文档/测试需覆盖每种拒绝路径。
- **revision_trigger**: 若下游发布政策要求弃用窗口或官方用户请求兼容 shim，且已有日期化记录裁决 → 重开评估带过期时间的显式告警别名（仍保持 owner 六键闭集与测试），不得改为静默映射。

### T-004 — 枚举式门控的框架自产清理（四类 legacy 候选仅 unlink 文件/链接、不删目录/候选外用户文件），而不是宽泛清扫或仅交给用户

- **decision**: 升级遗留物仅在既有 obsolete 决策函数中按四类枚举候选（`removed-command`/`removed-compat-symlink`/`removed-ignore-file`/`removed-rendered-agent`）与严格条件（普通文件/期望 symlink 目标/退役模板摘要/ manifest 哈希）判定，对四类 legacy 候选 init 只 unlink 文件/链接、migrate archive-first（既有 obsolete kinds 保持既有语义，含 `obsolete-skill-dir` 目录删除）；落在四类候选路径/类别但未通过各自门控的保留/冲突项（摘要不符/清单哈希不符/链接目标不符/形态不符）按闭集 reason 上报，枚举候选路径之外的任意用户文件/目录零触碰且不进入报告；init 与 migrate 共用同源决策（C-34…C-38、C-48）。
- **antithesis**: 宽泛按目录/后缀清扫（删除整个 `.claude/`、`.github/prompts`、`.opencode/` 或所有 `speckit.*` 文件），或完全不做自动清理而只给手动迁移指南；当旧目录被相信完全由框架产生且希望一步清空时宽泛方案更简单，或当担心误删时手动方案最安全。
- **binding_constraints**:
  - pole_a: FR-005/SC-003 要求升级时旧框架产物被清理/归档而不留半支持，且候选保留/冲突项在 init attention/preserved 与 migrate plan/receipt 点名；不能静默遗漏。
  - pole_b: 候选路径未过门控项、枚举候选之外的任意用户内容与目录本身、以及 Qoder 共享 `.qoder/` 表面（新增 legacy 清理范围）必须零触碰，既有 obsolete kinds 按 C-36 保持既有范围与语义；任何删除都不能超出枚举的框架自产范围（宪法质量/安全边界）。
- **discriminating_evidence**: 构造夹具含通过各自门控的四类 legacy 候选（含内容手改但形态合规的 `removed-command` 仍按精确路径自产）、候选路径上手改 rendered agent 与形态/目标不符项、枚举候选之外的任意用户文件与目录、以及 Qoder 产物，执行 init cleanup 或 migrate dry-run/apply：选定方案只移除/归档通过各自门控的枚举项，候选保留/冲突项以 `digest-mismatch`/`manifest-hash-mismatch`/`symlink-target-mismatch`/`wrong-type` 出现在报告，非候选用户文件/目录与 Qoder 产物不变且不入报告；宽泛清扫方案会把用户文件或目录/手改文件删除（夹具断言红）。结果二值（候选保留项完整且报告含 path+reason、非候选零触碰且零报告 / 误删或漏报）。
- **expected_sacrifice**: SC-003 Source ↓ 摘要/哈希门控类中一些实际由框架产生但内容被修改的遗留物（如仓库自身 `.claudeignore` 与退役模板摘要不一致）会被 init 保留、需显式清理；实现/测试需维护四类枚举、摘要常量与双报告列表，复杂度高于宽泛删除。
- **revision_trigger**: 若实测升级中大量框架自产遗留物因摘要/形态不符被保留导致旧支持残留不可接受，或官方迁移政策允许更强清理 → 经 dated 证据修订 `OBSOLETE-ASSET-REGISTRY` 枚举清单（可新增摘要/精确路径），不得退回通配/目录删除。

### T-005 — 共享 `.qoder/agents` 只发共同字段、CLI 独有字段计 unmapped，而不是按 CLI 全量渲染

- **decision**: `qodercli`/`qoder-ide` 的 render 映射共享 `.qoder/agents/{slug}.agent.md`，只发 CLI 与 IDE 都文档化的共同字段 `name`/`description`/`model`/`tools`/`skills`；`run-turn-budget`（`maxTurns`）与 `display-color`（`color`）映射为 `None`，不写入目标并进入 `stats["unmapped"]` 与 distinct 键名摘要（非致命），双键输出逐字节一致/幂等（C-19、C-20、C-21）。
- **antithesis**: 为 `qodercli` 保留全量 CLI 字段渲染（输出 `maxTurns`/`color`），而为 `qoder-ide` 使用共同字段子集（同一共享目录两套映射），或仅在 qodercli 调用时写入额外字段；当 CLI 用户依赖 per-agent 回合上限/颜色且 IDE 能忽略未知字段时它更优——保留 CLI 功能不丢失。
- **binding_constraints**:
  - pole_a: 官方 CLI/IDE 文档都确认 `.qoder/agents/` 共享且 IDE 文档字段集只列 name/description/model/tools/skills/mcpServers；FR-011/SC-005 要求共享目标只发共同字段、双键字节一致、CLI 独有字段计 unmapped。
  - pole_b: neutral 元数据中的 `run-turn-budget`/`display-color` 仍是有价值意图，不能静默丢弃；需要可见的 unmapped 报告与退出 0 非致命语义。
- **discriminating_evidence**: 用含 `run-turn-budget: 12`、`display-color: blue` 的同一源定义依次运行 `render_agents_for_tool(root,"qodercli")` 与 `(root,"qoder-ide")`：选定方案两输出字节相同、frontmatter 无 `maxTurns`/`color`、`stats["unmapped"][slug]` 含排序去重键名；全量 CLI 方案两输出不等或含 IDE 未文档化字段（diff 非空/字段出现）。结果二值（字节一致且字段缺失+unmapped 报告 / 输出不一致或字段出现）。
- **expected_sacrifice**: SC-005 Source ↓ CLI 用户的项目级共享 agent 失去 `maxTurns`/`color` 的自动投影能力（可通过 CLI 内置/用户级配置或未来专用表面处理）；文档/守卫需解释 unmapped 语义且不能静默丢弃字段。
- **revision_trigger**: 若官方 Qoder 文档新增 CLI 专用项目级 agent 目录或 IDE 文档接受这些字段，或实测 CLI 用户必须有该字段 → 新建 dated 证据，重开映射以拆分目标/扩展字段同时保持共享目标幂等（不得静默写入 IDE 不认字段）。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/138-agent-support-rebalance/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (M-01…M-16 / R-01…R-22)
├── data-model.md        # Phase 1 output (E-01…E-12 / I-01…I-16 / V-01…V-20)
├── quickstart.md        # Phase 1 output (S-1…S-10; per-example premises & route a/b)
├── contracts/           # Phase 1 output: support-set-and-profiles (C-01…C-14), command-and-render (C-15…C-30), rejection-cleanup-and-closeout (C-31…C-48)
├── feature-ref.md       # Phase 1 output (binding, delivery roots, mirrors, FR/SC maps, pinned-test surface, overlap, scope closure)
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
├── verification.md      # Implementation output (/speckit.implement command - NOT created by /speckit.plan)
├── checklists/          # requirements checklist (created by requirements stage)
└── test-evidence/       # stage evidence: requirements/clarify/plan gates, measurements, audit, EAS snapshot, raw sweep
```

### Source Code (repository root)

```text
src/specify_cli/__init__.py                  # support set owner, profile/derived tables, generate_commands, render, cleanup, CLI validation
templates/                                   # instructions/plan/tools/skills templates + templates/commands/{agents,instructions,tools}.md; claudeignore-template deleted
.specify/templates/                          # mirror of templates/ (sync-mirrors.py); claudeignore-template mirror deleted
shared/workflow/{agent-configuration,symlink-model}.md      # live support/alias docs (mirror .specify/shared/workflow/)
shared/definitions/{agent-definitions,tool-definitions,prompt-adherence-definitions,dogfooding-definitions}.md  # live support/alias docs (mirror .specify/shared/definitions/)
scripts/bash/{generate-instructions,research-project}.sh    # alias generator / research exclusion list (mirror .specify/scripts/bash/)
scripts/python/{sanitize-utils,regen-command-copies,seal-utils,surface-interface-check}.py  # compat roster, copy regen, scanners (mirror .specify/scripts/python/)
skills/external/sdd-project-setup/           # support target list / instruction file inventory (mirror .specify/skills/)
docs/reference/cli/                          # 7 live pages (delete 3, add 3, update 4 incl support matrix/differences; live total stays 7)
docs/reference/skills/                       # delete claude/copilot, update qoder.md/sdd-project-setup.md
docs/{tutorials,concepts,reference/commands,reference/agents}/  # live support/alias statements converged
README.md                                    # supported agents list six-key
.specify/instructions.md                     # generated live instructions six-key aliases
.qoder/agents/                               # 39 rendered agent files re-rendered shared fields (no maxTurns/color)
.qoder/commands/                             # shared 33 command copies; 3 regenerated from changed templates
.specify/agents/.render-manifest.json        # 39 entries after re-render
.claude/settings.local.json, .qoder/settings.local.json  # retained local settings
# removed dogfooding roots: CLAUDE.md, .claudeignore, .copilotignore, .claude/{agents,commands,project_rules.md,skills}, .github/{agents,prompts,copilot-instructions.md,skills}, .opencode/*
tests/                                       # 86 pinned-test updates + 4 new guards + 5 removed-only deletes; fixtures/conftest
.specify/features/138-agent-support-rebalance.md  # lifecycle carrier Draft -> Planned
.specify/features.md                         # 138 row Draft -> Planned; Total Features 132 unchanged
```

**Structure Decision**: 沿用框架既有单模块 CLI + 模板/共享/脚本/技能/文档 + 同仓 `.specify/` 运行时投影的两顶帽子结构做原地演进：支持集 owner 仍在 `src/specify_cli/__init__.py`；不新建顶层目录/第二引擎/服务；项目表面新增的 `.dsh/skills/` 由生成分支按工具约定创建（非仓库顶层目录）；镜像面经 `sync-mirrors.py` 投影、命令副本经 `regen-command-copies.py` 投影；仓库 dogfooding 只保留 Qoder 家族产物与受支持根别名并删除 removed 产品产物。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies. This declaration MUST NOT be deferred to review or to implementation.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/138-agent-support-rebalance/plan.md` | standard-spec-stage | create | 本文件（in-place 填充） |
| `.specify/specs/138-agent-support-rebalance/research.md` | standard-spec-stage | create | Phase 0 实测 M-01…M-16 / R-01…R-22 |
| `.specify/specs/138-agent-support-rebalance/data-model.md` | standard-spec-stage | create | E-01…E-12 / I-01…I-16 / V-01…V-20 |
| `.specify/specs/138-agent-support-rebalance/contracts/support-set-and-profiles.contract.md` | standard-spec-stage | create | C-01…C-14 |
| `.specify/specs/138-agent-support-rebalance/contracts/command-and-render.contract.md` | standard-spec-stage | create | C-15…C-30 |
| `.specify/specs/138-agent-support-rebalance/contracts/rejection-cleanup-and-closeout.contract.md` | standard-spec-stage | create | C-31…C-48 |
| `.specify/specs/138-agent-support-rebalance/quickstart.md` | standard-spec-stage | create | S-1…S-10（逐例前提与 route a/b） |
| `.specify/specs/138-agent-support-rebalance/feature-ref.md` | standard-spec-stage | create | 绑定/镜像/FR→C/SC→证据/测试影响面/overlap/scope closure |
| `.specify/specs/138-agent-support-rebalance/tasks.md` | standard-spec-stage | create | tasks 阶段产出（本阶段不创建；EAS 标准成员） |
| `.specify/specs/138-agent-support-rebalance/verification.md` | standard-spec-stage | create | implement 阶段产出（本阶段不创建；EAS 标准成员） |
| `src/specify_cli/__init__.py` | feature-delivery | modify | 支持集 owner/派生表/生成/render/清理/校验/帮助字符串 |
| `templates/instructions-template.md` | feature-delivery | modify | Supported Agents 六键 + 别名模型 |
| `.specify/templates/instructions-template.md` | feature-delivery | modify | 镜像（sync-mirrors.py） |
| `templates/plan-template.md` | feature-delivery | modify | per-tool copy 旧路径示例收敛 |
| `.specify/templates/plan-template.md` | feature-delivery | modify | 镜像（同上） |
| `templates/tools.md` | feature-delivery | modify | AI agent CLI 示例去 removed 产品 |
| `.specify/templates/tools.md` | feature-delivery | modify | 镜像（同上） |
| `templates/skills-template.md` | feature-delivery | modify | copilot skill 路径示例收敛 |
| `.specify/templates/skills-template.md` | feature-delivery | modify | 镜像（同上） |
| `templates/claudeignore-template` | feature-delivery | modify | 删除（git 历史即备份） |
| `.specify/templates/claudeignore-template` | feature-delivery | modify | 删除（镜像同步） |
| `templates/commands/agents.md` | feature-delivery | modify | Copilot format 指引收敛 |
| `.qoder/commands/speckit.agents.md` | feature-delivery | modify | 命令副本再生成（regen-command-copies） |
| `templates/commands/instructions.md` | feature-delivery | modify | `.copilotignore`/别名表述收敛 |
| `.qoder/commands/speckit.instructions.md` | feature-delivery | modify | 命令副本再生成 |
| `templates/commands/tools.md` | feature-delivery | modify | 示例去 removed 产品 |
| `.qoder/commands/speckit.tools.md` | feature-delivery | modify | 命令副本再生成 |
| `scripts/bash/generate-instructions.sh` | feature-delivery | modify | 受支持指令别名闭集（不创建 removed 别名，不创建 skills 目录链接） |
| `.specify/scripts/bash/generate-instructions.sh` | feature-delivery | modify | 镜像（strict + bash-version-guard） |
| `scripts/bash/research-project.sh` | feature-delivery | modify | 文档排除清单收敛 |
| `.specify/scripts/bash/research-project.sh` | feature-delivery | modify | 镜像 |
| `scripts/python/sanitize-utils.py` | feature-delivery | modify | COMPAT_SYMLINKS/EXPECTATIONS 闭集更新 |
| `.specify/scripts/python/sanitize-utils.py` | feature-delivery | modify | 镜像 |
| `scripts/python/regen-command-copies.py` | feature-delivery | modify | 共享目录去重 + DSH 目录包识别 |
| `.specify/scripts/python/regen-command-copies.py` | feature-delivery | modify | 镜像 |
| `scripts/python/seal-utils.py` | feature-delivery | modify | FACTORY_DOC_ROOTS 收敛 |
| `.specify/scripts/python/seal-utils.py` | feature-delivery | modify | 镜像 |
| `scripts/python/surface-interface-check.py` | feature-delivery | modify | TOOL_COPY_DIRS 收敛 |
| `.specify/scripts/python/surface-interface-check.py` | feature-delivery | modify | 镜像（python-version-bridge） |
| `shared/workflow/agent-configuration.md` | feature-delivery | modify | 六键检测/指引（FR-006） |
| `.specify/shared/workflow/agent-configuration.md` | feature-delivery | modify | 镜像 |
| `shared/workflow/symlink-model.md` | feature-delivery | modify | 受支持别名 + Qoder 共享面 |
| `.specify/shared/workflow/symlink-model.md` | feature-delivery | modify | 镜像 |
| `shared/definitions/agent-definitions.md` | feature-delivery | modify | Host Registration Surface 六键口径 |
| `.specify/shared/definitions/agent-definitions.md` | feature-delivery | modify | 镜像 |
| `shared/definitions/tool-definitions.md` | feature-delivery | modify | AI agent CLI 支持列表六键 |
| `.specify/shared/definitions/tool-definitions.md` | feature-delivery | modify | 镜像 |
| `shared/definitions/prompt-adherence-definitions.md` | feature-delivery | modify | 兼容别名列表收敛 |
| `.specify/shared/definitions/prompt-adherence-definitions.md` | feature-delivery | modify | 镜像 |
| `shared/definitions/dogfooding-definitions.md` | feature-delivery | modify | 示例别名收敛 |
| `.specify/shared/definitions/dogfooding-definitions.md` | feature-delivery | modify | 镜像 |
| `skills/external/sdd-project-setup/SKILL.md` | feature-delivery | modify | 目标 AI 工具六键口径（如需） |
| `.specify/skills/sdd-project-setup/SKILL.md` | feature-delivery | modify | 镜像（external→flat） |
| `skills/external/sdd-project-setup/references/setup-recipes.md` | feature-delivery | modify | `--ai all` roster 六键（如需） |
| `.specify/skills/sdd-project-setup/references/setup-recipes.md` | feature-delivery | modify | 镜像 |
| `skills/external/sdd-project-setup/scripts/logical-framework.py` | feature-delivery | modify | 指令文件候选集受支持别名（如需） |
| `.specify/skills/sdd-project-setup/scripts/logical-framework.py` | feature-delivery | modify | 镜像 |
| `skills/external/sdd-project-setup/scripts/mechanism-inventory.py` | feature-delivery | modify | 指令文件清单受支持别名（如需） |
| `.specify/skills/sdd-project-setup/scripts/mechanism-inventory.py` | feature-delivery | modify | 镜像 |
| `skills/external/sdd-house-keeping/scripts/logical-framework.py` | feature-delivery | modify | 与 sdd-project-setup 副本 parity（instruction 候选集六键收敛） |
| `.specify/skills/sdd-house-keeping/scripts/logical-framework.py` | feature-delivery | modify | 镜像（external→flat） |
| `skills/external/sdd-house-keeping/scripts/mechanism-inventory.py` | feature-delivery | modify | 与 sdd-project-setup 副本 parity（compat 清单受支持别名收敛） |
| `.specify/skills/sdd-house-keeping/scripts/mechanism-inventory.py` | feature-delivery | modify | 镜像（external→flat） |
| `README.md` | feature-delivery | modify | Supported AI Agents 六键 |
| `docs/tutorials/installation.md` | feature-delivery | modify | 支持列表/`--ai` 示例/agent surface 描述 |
| `docs/tutorials/quickstart.md` | feature-delivery | modify | 支持列表/示例/初始化说明/agent 路径 |
| `docs/concepts/overview.md` | feature-delivery | modify | 支持集/架构示例/测试说明六键 |
| `docs/reference/cli/supported-agent-tools.md` | feature-delivery | modify | 六行矩阵 + Qoder 差异表 + DSH 来源/假设表 + `--ai` 行 |
| `docs/reference/cli/qoder-cli.md` | feature-delivery | modify | key `qodercli`/URL/迁移说明/三产品差异 |
| `docs/reference/cli/codex-cli.md` | feature-delivery | modify | 支持面交叉引用核对更新 |
| `docs/reference/cli/hermes-agent.md` | feature-delivery | modify | 支持面交叉引用核对更新 |
| `docs/reference/cli/deepseek-harness.md` | feature-delivery | create | 新增 DSH per-tool 页（来源/日期/Assumption） |
| `docs/reference/cli/qoder.md` | feature-delivery | create | 新增 Qoder Desktop per-tool 页（差异/共享/Assumption） |
| `docs/reference/cli/qoder-ide.md` | feature-delivery | create | 新增 Qoder IDE per-tool 页（差异/共享/Assumption） |
| `docs/reference/cli/claude-code.md` | feature-delivery | modify | 删除（git 历史即备份） |
| `docs/reference/cli/github-copilot.md` | feature-delivery | modify | 删除 |
| `docs/reference/cli/opencode.md` | feature-delivery | modify | 删除 |
| `docs/reference/skills/qoder.md` | feature-delivery | modify | 键名 `qoder -> qodercli` |
| `docs/reference/skills/sdd-project-setup.md` | feature-delivery | modify | 目标 AI 工具六键或 owner 指针 |
| `docs/reference/skills/claude.md` | feature-delivery | modify | 删除 |
| `docs/reference/skills/copilot.md` | feature-delivery | modify | 删除 |
| `docs/reference/commands/instructions.md` | feature-delivery | modify | 别名/support 说明六键 |
| `docs/reference/commands/agents.md` | feature-delivery | modify | agent format/dir 清单收敛 |
| `docs/reference/commands/tools.md` | feature-delivery | modify | 术语示例去 removed 产品 |
| `docs/reference/agents/templates-and-agents.md` | feature-delivery | modify | render 目录/dir 示例收敛 |
| `docs/reference/agents/command-and-skills.md` | feature-delivery | modify | approved providers/agent dir 收敛 |
| `.specify/instructions.md` | feature-delivery | modify | 生成/刷新（六键 + 受支持别名模型） |
| `.specify/agents/.render-manifest.json` | feature-delivery | modify | 39 entries（28→39）+ tool/rendered_at 更新 |
| `.specify/agents/instances/dogfood-executor.agent.md` | feature-delivery | modify | dogfood source wording cleanup（去除旧 maxTurns 字段提法；重渲染前置） |
| `.qoder/agents/dogfood-executor.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/framework-engineer.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/reporter.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-analysis-worker.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-checklist-worker.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-clarify-analyzer.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-debt-fixer.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-debt-governor.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-implement-coordinator.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-implement-executor.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-103-team-view.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-104-agents-run.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-122-super-sub-channel.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-123-commission-fidelity.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-125-gitignore-discipline.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-126-analyze-report-persistence.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-127-deterministic-checklist-gate.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-128-requirements-sc-acceptance.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-129-docs-evidence-gate.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-130-mieb-bounded-overdelivery.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-131-pre-action-structure-review.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-132-pinning-audit.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-133-loop-state-recovery.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-134-skill-delegation.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-135-path-time-positioning.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer-136-sdd-loop-efficiency.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-observer.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-plan-coordinator.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-plan-executor.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-requirement-analyzer.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-review-coordinator.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-review-executor.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-setup-executor.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-stage-integrator.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-stage-verifier.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-task-coordinator.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/sdd-task-executor.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/skill-verifier.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.qoder/agents/structure-adjuster.agent.md` | feature-delivery | modify | 重渲染共享字段（无 maxTurns/color；manifest 记录） |
| `.claude/agents/dogfood-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/framework-engineer.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/reporter.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-analysis-worker.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-checklist-worker.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-clarify-analyzer.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-debt-fixer.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-debt-governor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-implement-coordinator.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-implement-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-observer-103-team-view.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-observer-104-agents-run.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-observer.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-plan-coordinator.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-plan-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-requirement-analyzer.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-review-coordinator.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-review-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-setup-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-stage-integrator.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-stage-verifier.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-task-coordinator.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/sdd-task-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/skill-verifier.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/agents/structure-adjuster.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.agents.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.analyze.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.anchor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.checklist.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.clarify.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.constitution.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.decide.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.derive.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.docs.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.feature.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.feedback.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.goal.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.history.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.humanize.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.implement.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.improve.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.instructions.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.interview.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.measure.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.migrate.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.plan.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.requirements.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.research.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.review.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.sanitize.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.seal.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.session.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.skills.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.status.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.tasks.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.team.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.todo.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/commands/speckit.tools.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/project_rules.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claude/skills` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.claudeignore` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.copilotignore` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/dogfood-executor.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/framework-engineer.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/reporter.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-analysis-worker.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-checklist-worker.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-clarify-analyzer.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-debt-fixer.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-debt-governor.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-implement-coordinator.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-implement-executor.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-observer-103-team-view.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-observer-104-agents-run.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-observer.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-plan-coordinator.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-plan-executor.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-requirement-analyzer.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-review-coordinator.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-review-executor.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-setup-executor.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-stage-integrator.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-stage-verifier.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-task-coordinator.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/sdd-task-executor.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/skill-verifier.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/agents/structure-adjuster.agent.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/copilot-instructions.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.agents.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.analyze.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.anchor.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.checklist.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.clarify.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.constitution.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.decide.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.derive.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.docs.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.feature.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.feedback.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.goal.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.history.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.humanize.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.implement.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.improve.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.instructions.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.interview.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.measure.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.migrate.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.plan.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.requirements.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.research.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.review.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.sanitize.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.seal.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.session.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.skills.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.status.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.tasks.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.team.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.todo.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/prompts/speckit.tools.prompt.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.github/skills` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/dogfood-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/framework-engineer.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/reporter.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-analysis-worker.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-checklist-worker.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-clarify-analyzer.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-debt-fixer.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-debt-governor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-implement-coordinator.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-implement-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-observer-103-team-view.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-observer-104-agents-run.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-observer.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-plan-coordinator.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-plan-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-requirement-analyzer.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-review-coordinator.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-review-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-setup-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-stage-integrator.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-stage-verifier.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-task-coordinator.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/sdd-task-executor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/skill-verifier.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/agents/structure-adjuster.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.agents.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.analyze.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.anchor.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.checklist.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.clarify.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.constitution.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.decide.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.derive.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.docs.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.feature.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.feedback.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.goal.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.history.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.humanize.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.implement.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.improve.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.instructions.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.interview.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.measure.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.migrate.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.plan.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.requirements.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.research.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.review.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.sanitize.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.seal.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.session.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.skills.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.status.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.tasks.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.team.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.todo.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/command/speckit.tools.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/instructions.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `.opencode/skills` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `CLAUDE.md` | feature-delivery | modify | 删除（repo dogfooding 框架自产遗留物，FR-015；git 历史即备份） |
| `tests/fixtures/ai_tools_support.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_ai_tools_support_matrix.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_tier_classification.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_ai_tools_init_all_assistants.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_ai_tools_multi_assistant_coexistence.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_ai_tools_instruction_preservation.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_agent_render.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_agent_render_migration.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_agent_surface_docs.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_capability_matrix_contract.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_cleanup_obsolete_assets.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_render_trigger_cli.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_tool_mapping.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_codex_init_contract.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_hermes_init_contract.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_qoder_bootstrap.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_qoder_command_frontmatter.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_init_summary_tiers.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_skills_symlink_regression.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_ensure_symlink.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_sanitize_checks_migration.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_sanitize_checks_index.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_migrate_planner.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_migrate_engine_contract.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_sdd_diffusion.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_line_registration_wiring.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_agent_dispatch_mechanism.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_init_agents.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_persistent_agent_lifecycle.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_mirror_root_guard.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/conftest.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_core_workspace_asset_preservation.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_hermes_init.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_ai_tools_refresh_isolation.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_ai_tools_repeat_run_idempotence.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_ai_tools_validation_summary.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_ai_tools_partial_core_repair.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_status_digest.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_fast_fail_discipline.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_proactive_trigger_section.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_tools_domain.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_analyze_report_persistence.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_anchor_command_surface.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_closure_hard_gate.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_decision_batch_contract.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_feedback_command_template.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_feedback_two_path_routing.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_glossary_mechanism.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_goal_migration.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_goal_targets_engine.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_path_time_positioning_engine.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_path_time_positioning_wiring.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_pin_audit_wiring.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_session_command_surface.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_stateful_skill_surfaces.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_summary_trigger.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_team_command_routing.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_docs_obligation_reuse.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_path_time_positioning_init.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_checklist_gate.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_surface_interface_contract.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_cli_toml_command_render.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_shared_dir_install.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_specify_gitignore_install.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_upgrade_end_state.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_git_workflow_observe.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/unit/test_initialization_result_summary.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_client_improve_loop.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_derive_command_surface.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_expression_gate_wiring.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_humanize_command_surface.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_run_checks.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_sanitize_renumber_lane.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_sanitize_retention_lane.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_sanitize_template.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_teaching_surfaces.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_team_view_command.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_migrate_distribution_assembly.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/integration/test_claude_validation.py` | pinned-test | modify | 删除（仅被移除行为专用测试；qoder CLI surface 行为迁入新守卫） |
| `tests/integration/test_sanitize_us2.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_agent_chain_guards.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_agents_run_command_contract.py` | pinned-test | modify | 受影响 pin/守卫重钉（见 feature-ref §6） |
| `tests/contract/test_mieb_owner.py` | pinned-test | modify | 138 closure-repair 重钉/适配（见 feature-ref §6） |
| `tests/contract/test_pin_audit_owner.py` | pinned-test | modify | 138 closure-repair 重钉/适配（见 feature-ref §6） |
| `tests/contract/test_skill_delegation_owner_contract.py` | pinned-test | modify | 138 closure-repair 重钉/适配（见 feature-ref §6） |
| `tests/contract/test_structure_review_owner.py` | pinned-test | modify | 138 closure-repair 重钉/适配（见 feature-ref §6） |
| `tests/contract/test_self_explanatory_distribution.py` | pinned-test | modify | 138 closure-repair 重钉/适配（见 feature-ref §6） |
| `tests/contract/test_agent_support_set_contract.py` | pinned-test | create | 新增守卫（FR-017/CL-01…CL-05） |
| `tests/contract/test_legacy_asset_cleanup_contract.py` | pinned-test | create | 新增守卫（FR-017/CL-01…CL-05） |
| `tests/contract/test_deepseek_harness_contract.py` | pinned-test | create | 新增守卫（FR-017/CL-01…CL-05） |
| `tests/contract/test_qoder_family_render_contract.py` | pinned-test | create | 新增守卫（FR-017/CL-01…CL-05） |
| `tests/unit/test_claude_command_generation.py` | pinned-test | modify | 删除（仅被移除行为专用测试） |
| `tests/unit/test_claude_ignore_policy.py` | pinned-test | modify | 删除（仅被移除行为专用测试） |
| `tests/unit/test_copilot_layout.py` | pinned-test | modify | 删除（仅被移除行为专用测试） |
| `tests/integration/test_claude_refresh.py` | pinned-test | modify | 删除（仅被移除行为专用测试） |
| `.specify/features/138-agent-support-rebalance.md` | lifecycle-target | modify | 详情：`Draft → Planned` + plan 记录 |
| `.specify/features.md` | lifecycle-target | modify | 138 行 `Draft → Planned` + Last Updated（Total Features 132 不变） |

- **Lifecycle target**: present — `.specify/features/138-agent-support-rebalance.md` 详情与 `.specify/features.md` 索引 138 行；登记规则由 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 拥有，本节不复述。

**Omitted standard members**: none.

### Mirror Obligations *(mandatory when any changed file has mirrors or generated copies)*

**Baseline measured before the edit**（2026-12-24，`research.md` M-01）：`python3 scripts/python/sync-mirrors.py --check` → rc 0（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 147 / shared 153 files byte-identical + 6 projection ok）；`python3 scripts/python/regen-command-copies.py --check` → rc 0。判据为**本 spec 触及的镜像对无 NEW drift**（不写预写绝对通过断言）。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `templates/instructions-template.md`、`templates/plan-template.md`、`templates/tools.md`、`templates/skills-template.md` | `.specify/templates/` 同名 4 文件（pair `templates → .specify/templates`） | 与基线 rc0 比较无 NEW drift；`cmp` 逐字节 |
| `templates/claudeignore-template`（删除） | `.specify/templates/claudeignore-template`（删除） | 两侧均不存在 |
| `templates/commands/{agents,instructions,tools}.md` | `.qoder/commands/speckit.{agents,instructions,tools}.md`（共享目录按官方序首 key `qodercli` 生成；不重建 `.specify/templates/commands/`） | `regen-command-copies.py --check` rc 0；其余 30 副本无 drift；DSH 分支 `--check` 识别目录包 |
| `shared/workflow/{agent-configuration,symlink-model}.md`、`shared/definitions/{agent-definitions,tool-definitions,prompt-adherence-definitions,dogfooding-definitions}.md` | `.specify/shared/` 对应 6 文件（pair `shared → .specify/shared`） | 逐字节；`--check` 无 NEW drift |
| `scripts/bash/{generate-instructions,research-project}.sh`、`scripts/python/{sanitize-utils,regen-command-copies,seal-utils,surface-interface-check}.py` | `.specify/scripts/` 对应 6 文件（pair `scripts → .specify/scripts` strict；含 bash-version-guard / python-version-bridge projections） | 逐字节；`--check` rc 0；脚本 `--help/--version` 维持 |
| `skills/external/sdd-project-setup/{SKILL.md,references/setup-recipes.md,scripts/logical-framework.py,scripts/mechanism-inventory.py}` | `.specify/skills/sdd-project-setup/...` 对应 4 文件（pair `skills/external → .specify/skills`） | 逐字节 |
| `templates/instructions-template.md` → live | `.specify/instructions.md`（经 `scripts/bash/generate-instructions.sh` 刷新） | 六键支持清单/受支持别名；不手改不一致 |
| scaffold/迁移/副本再生成器影响 | `regen-command-copies.py --write` 生成 `.qoder/commands` 变化副本；`sync-mirrors.py --write` 重建全部受影响镜像；`.specify/agents/.render-manifest.json` 由 renderer 重写 | 两脚本 `--check` rc 0；无手改镜像 |
| `.specify/glossary.md`、`tests/`、规格子树、`.specify/features/138-agent-support-rebalance.md`、`.specify/features.md`、`test-evidence/` | —（无镜像 / 无分发义务；glossary 不静默改写 user 词条） | 登记 no-mirror surfaces；冲突证据落 `test-evidence/glossary-conflict.txt` |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here; this section MUST NOT be deferred to review or to implementation.*

**Record shape**: one instance of the fact-impact-sweep record; `contracts/` 与 `data-model.md` 不复写该形状。
**Scope**: `tests/`（`--include=*.py --include=*.mjs`）——既有钉住断言与测试 pin 的宿主树；所有命令以仓库根为相对基准、可复算；完整 line-level 原始命中有序落于 `test-evidence/fact-impact-sweep.txt`。
**Reading**: hits — 12 个事实类（F-1…F-12），`affected` 测试文件见下及 `feature-ref.md` §6（86 modify + 4 create + 5 delete，全部被 F-1…F-12 至少一类命中；closure-repair 追加 5 个 pinned-test 文件：`test_mieb_owner.py`/`test_pin_audit_owner.py`/`test_skill_delegation_owner_contract.py`/`test_structure_review_owner.py`/`test_self_explanatory_distribution.py`，其中前两者原列 coincidental 因 138 共享定义 pin/模板中性/旧键输入适配纳入 affected；F-10/F-11/F-12 为补齐的裸 key / split-dir / 支持 API 结构依赖组）；`coincidental` 项逐组点名理由；零命中类（F-7 的 `deepseek-harness`/`Qoder Desktop`/`.dsh/skills`）保留显式零命中读数。

### F-1 — token: 旧官方六键 roster / tier / render-annotated 集合

- **pattern**: `'_OFFICIAL_ASSISTANTS|TIER1_KEYS|TIER2_KEYS|RENDER_TOOLS|ANNOTATED_TOOLS|six_official_assistants|_OFFICIAL_ASSISTANT_KEYS\) == 6'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "_OFFICIAL_ASSISTANTS|TIER1_KEYS|TIER2_KEYS|RENDER_TOOLS|ANNOTATED_TOOLS|six_official_assistants|_OFFICIAL_ASSISTANT_KEYS\) == 6" tests/ --include=*.py --include=*.mjs`
- **hits**（17 行 / 4 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-1）:
  - affected `tests/fixtures/ai_tools_support.py` — current `_OFFICIAL_ASSISTANTS = ["claude","codex","qoder","copilot","opencode","hermes"]` — expected re-pin 六键 `["codex","qodercli","deepseek-harness","hermes","qoder","qoder-ide"]`。
  - affected `tests/unit/test_ai_tools_support_matrix.py` — current set 旧六键 / `len==6` / copilot/claude requires_cli 样例 — expected re-pin 新六键集合与 `deepseek-harness`/`qodercli` profile 断言。
  - affected `tests/unit/test_tier_classification.py` — current `TIER1_KEYS={claude,codex,qoder,opencode}`、`TIER2_KEYS={hermes,copilot}` — expected `TIER1_KEYS={codex,qodercli}`、`TIER2_KEYS={deepseek-harness,hermes,qoder,qoder-ide}`。
  - affected `tests/contract/test_tool_mapping.py` — current `RENDER_TOOLS={qoder,claude,copilot,opencode}`、`ANNOTATED_TOOLS={codex,hermes}`、旧 target dirs — expected `RENDER_TOOLS={qodercli,qoder-ide}`、`ANNOTATED_TOOLS={codex,hermes,qoder,deepseek-harness}`、target `.qoder/agents` only。
  - coincidental: 无（4 文件全部 affected）。

### F-2 — token: 旧 key 传入支持集 API（copy/generate/render/cleanup/profile）

- **pattern**: `copy_local_templates\([^\n]*["'](claude|copilot|opencode)["']|generate_commands\(\s*["'](claude|copilot|opencode)["']|render_agents_for_tool\([^\n]*["'](claude|copilot|opencode)["']|cleanup_obsolete_framework_assets\([^\n]*["'](claude|copilot|opencode)["']|get_assistant_profile\(["'](claude|copilot|opencode)["']`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "copy_local_templates\([^\n]*[\"'](claude|copilot|opencode)[\"']|generate_commands\(\s*[\"'](claude|copilot|opencode)[\"']|render_agents_for_tool\([^\n]*[\"'](claude|copilot|opencode)[\"']|cleanup_obsolete_framework_assets\([^\n]*[\"'](claude|copilot|opencode)[\"']|get_assistant_profile\([\"'](claude|copilot|opencode)[\"']" tests/ --include=*.py --include=*.mjs`
- **hits**（57 行 / 21 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-2）:
  - affected（删除）`tests/unit/test_claude_command_generation.py`、`tests/unit/test_claude_ignore_policy.py`、`tests/unit/test_copilot_layout.py`、`tests/integration/test_claude_refresh.py` — 仅覆盖 removed 行为，删除。
  - affected（改写为受支持 key/工具）`tests/contract/test_agent_render.py`、`test_agent_render_migration.py`、`test_checklist_gate.py`、`test_cleanup_obsolete_assets.py`、`test_git_workflow_observe.py`、`test_surface_interface_contract.py`、`test_upgrade_end_state.py`、`tests/integration/test_ai_tools_instruction_preservation.py`、`test_ai_tools_partial_core_repair.py`、`test_ai_tools_refresh_isolation.py`、`test_ai_tools_repeat_run_idempotence.py`、`test_ai_tools_validation_summary.py`、`test_hermes_init.py`、`test_shared_dir_install.py`、`test_specify_gitignore_install.py`、`tests/unit/test_ai_tools_support_matrix.py`、`test_cli_toml_command_render.py` — expected re-pin 见 `feature-ref.md` §6.1/6.2（key 改 `codex`/`qodercli`/`qoder-ide`/`deepseek-harness` 等，保留原断言语义）。
  - coincidental: 无（全部 affected）。

### F-3 — token: 旧 dogfooding 副本目录 / 兼容别名 / 退役模板路径

- **pattern**: `'\.claude/commands|\.github/prompts|\.opencode/command|\.claude/agents|\.github/agents|\.opencode/agents|CLAUDE\.md|copilot-instructions|\.claude/project_rules|claudeignore-template'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "\.claude/commands|\.github/prompts|\.opencode/command|\.claude/agents|\.github/agents|\.opencode/agents|CLAUDE\.md|copilot-instructions|\.claude/project_rules|claudeignore-template" tests/ --include=*.py --include=*.mjs`
- **hits**（145 行 / 41 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-3）:
  - affected（读取/断言旧路径或旧别名，需重钉到 `.qoder/commands`/`.qoder/agents`/受支持别名）：`tests/conftest.py`、`test_agent_dispatch_mechanism.py`、`test_agent_render.py`、`test_analyze_report_persistence.py`、`test_anchor_command_surface.py`、`test_cleanup_obsolete_assets.py`、`test_closure_hard_gate.py`、`test_decision_batch_contract.py`、`test_fast_fail_discipline.py`、`test_feedback_command_template.py`、`test_glossary_mechanism.py`、`test_goal_migration.py`、`test_goal_targets_engine.py`、`test_line_registration_wiring.py`、`test_migrate_engine_contract.py`、`test_path_time_positioning_wiring.py`、`test_pin_audit_wiring.py`、`test_proactive_trigger_section.py`、`test_sdd_diffusion.py`、`test_session_command_surface.py`、`test_stateful_skill_surfaces.py`、`test_summary_trigger.py`、`test_team_command_routing.py`、`test_tool_mapping.py`、`test_tools_domain.py`、`tests/fixtures/ai_tools_support.py`、`tests/integration/test_ai_tools_instruction_preservation.py`、`tests/integration/test_init_agents.py`、`tests/integration/test_path_time_positioning_init.py`、`tests/unit/test_claude_ignore_policy.py`（删除）、`tests/unit/test_docs_obligation_reuse.py`、`tests/unit/test_initialization_result_summary.py`、`tests/unit/test_migrate_planner.py`、`tests/unit/test_sanitize_checks_index.py`、`tests/unit/test_sanitize_checks_migration.py`（以及 `tests/unit/test_claude_command_generation.py`/`test_copilot_layout.py`/`tests/integration/test_claude_refresh.py` 由 F-2 覆盖删除）；expected re-pin 见 feature-ref §6。
  - affected（路径清单来自 F-3 raw 之外的同批读取测试：`test_agents_run_command_contract.py`、`test_agent_chain_guards.py`、`test_checklist_gate.py`、`test_client_improve_loop.py`、`test_derive_command_surface.py`、`test_expression_gate_wiring.py`、`test_feedback_two_path_routing.py`、`test_humanize_command_surface.py`、`test_path_time_positioning_engine.py`、`test_run_checks.py`、`test_sanitize_renumber_lane.py`、`test_sanitize_retention_lane.py`、`test_sanitize_template.py`、`test_teaching_surfaces.py`、`test_team_view_command.py`、`test_migrate_distribution_assembly.py` 的旧副本/常量/文案；均在 feature-ref §6 列出并按“改 `.qoder` 副本/保留 frozen/文案”裁决）。
  - coincidental（明确理由）：`tests/contract/test_client_guard_sweep.py`（frozen 072 baseline diff，不读当前被删路径）；`tests/contract/test_agents_run_scope_contract.py`（frozen 104 span fixture，不读当前文件）；`tests/contract/test_no_organize_agents_refs.py`（docstring 列表）；`tests/integration/test_agents_creation.py`（仅断言模板不指向 `.github/agents`，仍成立）；`tests/integration/test_skill_install_layout_integration.py`、`test_skills_resource_ids.py`、`test_resource_id_resolution.py`、`tests/unit/test_resource_id_helpers.py`、`test_skills_utils_layout.py`（临时 fixture 任意 `.github/skills` 路径）；`tests/js/agent-*.test.mjs`（better-harness 分析器 fixture）；`tests/unit/test_claude_ignore_policy.py` 已列删除（不重复计）。

### F-4 — token: 旧 Qoder render 字段（maxTurns/color）与 unmapped/`--ai qoder`

- **pattern**: `maxTurns|color: blue|display-color|stats\["unmapped"\]|["']render-agents["'],\s*["']--ai["'],\s*["']qoder["']`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "maxTurns|color: blue|display-color|stats\[\"unmapped\"\]|[\"']render-agents[\"'],\s*[\"']--ai[\"'],\s*[\"']qoder[\"']" tests/ --include=*.py --include=*.mjs`
- **hits**（24 行 / 6 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-4）:
  - affected `tests/contract/test_agent_render.py`（`test_qoder_output_uses_qoder_fields`/color enum 等改共同字段 + unmapped；移除 claude/opencode 专测）、`test_agent_render_migration.py`（qoder 调用改 qodercli/qoder-ide）、`test_render_trigger_cli.py`（`--ai qoder` 拒绝 + 合法值 + unmapped 摘要）、`test_agent_chain_guards.py`（默认 render tool/`maxTurns` 断言改共同字段）。
  - coincidental: `tests/contract/test_neutral_metadata_schema.py`（neutral key 词表定义含 display-color/maxTurns 非法 tool 键示例；词表不变）、`tests/contract/test_roster_reporter_seat.py`（neutral key 列表清单，不含渲染输出断言）。

### F-5 — count/wording: per-tool 副本数量、指令映射形状与 compat roster 期望

- **pattern**: `'EXPECTED_LINK_COUNT|EXTRA_LINKS|len\(_INSTRUCTIONS_FILE_MAP\)|four per-tool|four-tool|EXPECTED_COPIES|COMPAT_SYMLINK|test_c42_the_four'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "EXPECTED_LINK_COUNT|EXTRA_LINKS|len\(_INSTRUCTIONS_FILE_MAP\)|four per-tool|four-tool|EXPECTED_COPIES|COMPAT_SYMLINK|test_c42_the_four" tests/ --include=*.py --include=*.mjs`
- **hits**（25 行 / 12 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-5）:
  - affected `tests/contract/test_proactive_trigger_section.py`（`EXPECTED_LINK_COUNT 9→5`、`EXTRA_LINKS` 去 `.claude/project_rules.md`、`_INSTRUCTIONS_FILE_MAP` 6→5 keys / 5→2 distinct）、`test_status_digest.py`（`EXPECTED_COPIES` 4→1 `.qoder/commands`、`test_c42_the_four...` 重命名/断言）、`test_fast_fail_discipline.py`（"four per-tool trees" 断言改 `.qoder/agents` 单树）、`test_feedback_two_path_routing.py`（COPIES 4→1）、`test_migrate_distribution_assembly.py`（COPIES 4→1 + qoder copy index）、`test_migrate_engine_contract.py`（`COMPAT_SYMLINKS` 注入样本改受支持别名）。（`test_checklist_gate.py` 的旧 key/dirs 命中列于 F-2/F-10/F-11，不重复计入 F-5。）
  - coincidental: `tests/contract/test_agent_env_config_contract.py`（manage-agents 四工具 host 环境范围，非支持集）、`test_anchor_command_surface.py`（docstring 文案）、`test_decision_batch_contract.py`（docstring 文案）、`test_migration_distribution.py`（注释文案）、`test_user_facing_comprehension_pointers.py`（错误消息文案，regen check 仍通过）、`tests/fixtures/migrate-097/builders.py`（`MISSING_COMPAT_LINK=".qoder/skills"` 仍在新 COMPAT 清单中，动态断言保持）。

### F-6 — count: 支持集长度与生命周期 Total Features 计数

- **pattern**: `'len\(_OFFICIAL_ASSISTANT_KEYS\) == 6|Total Features|len\(_OFFICIAL_ASSISTANTS\)'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "len\(_OFFICIAL_ASSISTANT_KEYS\) == 6|Total Features|len\(_OFFICIAL_ASSISTANTS\)" tests/ --include=*.py --include=*.mjs`
- **hits**（10 行 / 5 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-6）:
  - coincidental `tests/unit/test_ai_tools_support_matrix.py`（`len(_OFFICIAL_ASSISTANT_KEYS)==6` 仍为真；集合成员变更已由 F-1 覆盖）
  - coincidental `tests/contract/test_analyze_report_persistence.py`、`tests/contract/test_registry_completeness.py`（Total Features 动态正则校验 header==rows，不硬编码 132/131）、`tests/contract/test_anchor_layout_migrate.py`、`tests/integration/test_migrate_us2_safety.py`（临时夹具 Total Features=2/3，与本特征无关）。

### F-7 — token: 新支持 token 零命中 / 同形 coincidental（deepseek-harness、Qoder Desktop、`.dsh/skills`、qoder-ide）

- **pattern**: `'deepseek-harness|Qoder Desktop|\.dsh/skills|qoder-ide'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "deepseek-harness|Qoder Desktop|\.dsh/skills|qoder-ide" tests/ --include=*.py --include=*.mjs`
- **hits**（1 行 / 1 文件；`deepseek-harness`、`Qoder Desktop`、`.dsh/skills` 均为显式零命中）:
  - coincidental `tests/js/session-analysis-qoder-adopted.test.mjs:17`（`mkdtemp(path.join(os.tmpdir(), "qoder-ide-"))` temp 前缀，非支持集断言）。
  - 零命中读数：`deepseek-harness` = 0 行；`Qoder Desktop` = 0 行；`.dsh/skills` = 0 行（新守卫将新增正反断言，当前无既有 pin 需要重钉）。

### F-8 — wording: 产品名/支持面文案（Qoder CLI、Qoder Desktop、GitHub Copilot、Claude Code）

- **pattern**: `'Qoder CLI|Qoder Desktop|GitHub Copilot|Claude Code'`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "Qoder CLI|Qoder Desktop|GitHub Copilot|Claude Code" tests/ --include=*.py --include=*.mjs`
- **hits**（4 行 / 3 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-8）:
  - affected `tests/fixtures/ai_tools_support.py:90` — current seed constitution 文案 `Supported: Claude Code, Codex CLI, GitHub Copilot, Hermes Agent, opencode, Qoder` — expected re-pin 六键产品名/支持集。
  - affected `tests/unit/test_qoder_bootstrap.py:8` — current `qoder["name"] == "Qoder CLI"` — expected `qoder["name"] == "Qoder Desktop"`，CLI 断言移 `qodercli`。
  - coincidental `tests/unit/test_initialization_result_summary.py:44-45`（attention 示例字符串 `"Claude Code CLI not found"` 为任意测试数据，不断言支持集；实现可选改用受支持产品名）。

### F-9 — token/wording: `render-agents` CLI 参数与合法值集合

- **pattern**: `["']render-agents["']|--ai["',\s]+qoder`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "[\"']render-agents[\"']|--ai[\"',\s]+qoder" tests/ --include=*.py --include=*.mjs`
- **hits**（8 行 / 2 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-9）:
  - affected `tests/contract/test_render_trigger_cli.py` — current `_invoke(["render-agents","--ai","qoder"])` 合法/渲染/拒绝多节点及 `legal values ("qoder","claude","copilot","opencode")` — expected 合法 `qodercli`/`qoder-ide`；`qoder` 及其他 annotated/removed/unknown 拒绝，消息含六键+合法 render 值。
  - affected `tests/contract/test_agent_chain_guards.py` — `_render`/`_invoke` 使用 `--ai qoder` 及 `maxTurns` 断言 — expected 改 `qodercli`/`qoder-ide` + 共同字段断言。

### F-10 — token: removed key 裸字面量（map/ext_map/profile/字符串参数等，补齐 F-1…F-9 漏掉的裸 key 形态）

- **pattern**: `["'](claude|copilot|opencode)["']`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "[\"'](claude|copilot|opencode)[\"']" tests/ --include=*.py --include=*.mjs`
- **hits**（151 行 / 55 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-10）:
  - affected（35 文件，全部在 feature-ref §6；含 `tests/fixtures/ai_tools_support.py`、`test_ai_tools_support_matrix.py`、`test_tier_classification.py`、`test_agent_render.py`、`test_agent_render_migration.py`、`test_capability_matrix_contract.py`、`test_checklist_gate.py`、`test_cleanup_obsolete_assets.py`、`test_git_workflow_observe.py`、`test_render_trigger_cli.py`、`test_surface_interface_contract.py`、`test_tool_mapping.py`、`test_upgrade_end_state.py`、`tests/integration/{test_ai_tools_init_all_assistants,test_ai_tools_instruction_preservation,test_ai_tools_multi_assistant_coexistence,test_ai_tools_partial_core_repair,test_ai_tools_refresh_isolation,test_ai_tools_repeat_run_idempotence,test_ai_tools_validation_summary,test_claude_refresh,test_claude_validation,test_hermes_init,test_init_agents,test_path_time_positioning_init,test_shared_dir_install,test_specify_gitignore_install}.py`、`tests/unit/{test_ai_tools_support_matrix,test_claude_command_generation,test_claude_ignore_policy,test_cli_toml_command_render,test_copilot_layout,test_core_workspace_asset_preservation,test_init_summary_tiers,test_initialization_result_summary,test_migrate_planner,test_tier_classification}.py`） — current: 裸 key 字面量出现在 maps/`ext_map`/parametrize/profile 断言；expected re-pin 见 feature-ref §6（改六键/受支持 key 或删除 removed-only 测试）。
  - coincidental（20 文件）：`tests/contract/{test_agent_env_config_contract,test_execution_config_engine,test_export_skill_rework,test_sdd_loop_driver_cli_profiles}.py`、`tests/integration/{test_agent_env_apply,test_agent_env_targeting}.py`（manage-agents/execution-config/session-export/CLI profiles 非支持集适配器）；`tests/contract/{test_channel_engineering,test_evidence_utils_cli,test_exec_quant_dispatch,test_research_artifact,test_run_determination_engine,test_self_explanatory_distribution}.py`、`tests/integration/test_acceptance_smoke.py`、`tests/unit/{test_cli_frontmatter_body,test_database_utils_config_routing}.py`（历史/宿主/通用测试字符串或非支持面引用）；`tests/js/{agent-asset-baseline,agent-customize,agent-lint,session-analysis-opencode,session-analysis-providers}.test.mjs`（better-harness 通用分析器 fixture）。

### F-11 — token: split-dir 形态（`".claude" / "commands"` 等拆分路径组件）

- **pattern**: `["']\.(claude|github|opencode)["']`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "[\"']\.(claude|github|opencode)[\"']" tests/ --include=*.py --include=*.mjs`
- **hits**（150 行 / 48 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-11）:
  - affected（32 文件：`tests/contract/{test_agent_render,test_agent_render_migration,test_agents_run_command_contract,test_checklist_gate,test_cleanup_obsolete_assets,test_client_improve_loop,test_derive_command_surface,test_expression_gate_wiring,test_feedback_two_path_routing,test_humanize_command_surface,test_migrate_distribution_assembly,test_path_time_positioning_engine,test_run_checks,test_sanitize_renumber_lane,test_sanitize_retention_lane,test_sanitize_template,test_skills_symlink_regression,test_status_digest,test_teaching_surfaces,test_team_view_command}.py`、`tests/integration/{test_ai_tools_instruction_preservation,test_ai_tools_refresh_isolation,test_ai_tools_repeat_run_idempotence,test_claude_refresh,test_sanitize_us2}.py`、`tests/unit/{test_claude_command_generation,test_copilot_layout,test_core_workspace_asset_preservation,test_ensure_symlink,test_migrate_planner,test_sanitize_checks_index,test_sanitize_checks_migration}.py`） — current: 拆分路径组件指向 removed dogfooding 目录/fixture surface；expected re-pin 见 feature-ref §6（改 `.qoder/commands`／受支持 tool dirs 或删除 removed-only 测试）。
  - coincidental（16 文件）：`tests/contract/{test_export_skill_rework,test_neutrality_budget,test_resource_id_generation,test_resource_id_resolution}.py`、`tests/integration/{test_agent_env_apply,test_agent_env_targeting,test_resource_id_resolution,test_session_description,test_skill_install_layout_integration,test_skills_resource_ids}.py`、`tests/unit/{test_resource_id_helpers,test_surface_interface_check}.py`（任意 temp fixture/resource-id/宿主适配器路径，不依赖仓库 dogfooding）；`tests/js/{agent-asset-baseline,agent-customize,agent-lint,session-analysis-providers}.test.mjs`（better-harness 分析器 fixture）。

### F-12 — structural: render/support API 与共享 `.qoder` 表面依赖（含零旧 token 的结构性 pin）

- **pattern**: `render_agents_for_tool\([^\n]*["'](qoder|codex|hermes|deepseek-harness)["']|ensure_specify_symlink\([^\n]*["']|get_assistant_profile\(|\.qoder/agents|\.qoder/commands|supported-agent-tools`
- **scope**: `tests/`（`--include=*.py --include=*.mjs`）
- **command**: `grep -rnE "render_agents_for_tool\([^\n]*[\"'](qoder|codex|hermes|deepseek-harness)[\"']|ensure_specify_symlink\([^\n]*[\"']|get_assistant_profile\(|\.qoder/agents|\.qoder/commands|supported-agent-tools" tests/ --include=*.py --include=*.mjs`
- **hits**（101 行 / 40 文件；完整 raw 见 `test-evidence/fact-impact-sweep.txt` § F-12）:
  - affected（34 文件：`tests/contract/{test_agent_render,test_agent_render_migration,test_agent_surface_docs,test_analyze_report_persistence,test_anchor_command_surface,test_cleanup_obsolete_assets,test_closure_hard_gate,test_codex_init_contract,test_decision_batch_contract,test_fast_fail_discipline,test_feedback_command_template,test_glossary_mechanism,test_goal_migration,test_goal_targets_engine,test_hermes_init_contract,test_mirror_root_guard,test_path_time_positioning_wiring,test_pin_audit_wiring,test_qoder_command_frontmatter,test_session_command_surface,test_skills_symlink_regression,test_stateful_skill_surfaces,test_summary_trigger,test_team_command_routing,test_tool_mapping}.py`、`tests/integration/{test_ai_tools_init_all_assistants,test_init_agents,test_path_time_positioning_init,test_persistent_agent_lifecycle}.py`、`tests/unit/{test_ai_tools_support_matrix,test_docs_obligation_reuse,test_ensure_symlink,test_migrate_planner,test_tier_classification}.py`） — current: `get_assistant_profile`/`render_agents_for_tool(...,"qoder")`/`.qoder/agents`/`.qoder/commands`/docs surface 断言；expected re-pin 见 feature-ref §6（`qoder -> qodercli/qoder-ide`、profile 六键、共享 surface 断言、docs 页/矩阵更新；无旧 token 命中的 `test_agent_surface_docs`/`test_codex_init_contract`/`test_hermes_init_contract`/`test_qoder_command_frontmatter`/`test_persistent_agent_lifecycle`/`test_mirror_root_guard` 属结构性依赖，按 FR-017/C-39 同趟重钉/扩展并保留原断言）。
  - coincidental（6 文件）：`tests/contract/{test_agents_run_scope_contract,test_client_guard_sweep}.py`（frozen 104/072 历史 diff fixture，不读当前被删路径；其中 `test_agents_run_scope_contract.py` 归 coincidental/不修改，不是 affected）；`tests/contract/{test_coaching_wiring_contract,test_mieb_owner,test_migrate_template}.py`（`.qoder/agents`/`.qoder/commands` 作为受支持 Qoder 表面的既有断言/指针，仍成立；如实现顺手校正注释不计必改）；`tests/integration/test_prompt_adherence_init.py`（fresh init 的 `.qoder/commands` 产物断言仍成立）。

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this skeleton carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 本线 worktree 处于固定 base `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`，工作树干净（base 时点），仓内既有 CLI/测试/文档/模板路径可读 | `research.md` M-01/M-16（feature base `9c5b6398…`；plan 起点 HEAD `4fc43ced1`；`test-evidence/dirty-file-baseline.txt` 记录 base 干净；本阶段仅新增规格子树 plan 产物） | verified | — |
| EP-002 | 可用 CPython（≥3.8）与 pytest 经唯一入口离线运行更新后的守卫，无需新增第三方依赖 | `pyproject.toml` `requires-python = ">=3.8"`；`scripts/bash/run-tests.sh` 在位；`research.md` M-01 只读运行 python 脚本成功；依赖表未变 | verified | — |
| EP-003 | 官方产品站点与开发文档在 2026-12-24 可访问并返回足够事实用于 DeepSeek Harness 与 Qoder 三产品核实 | `test-evidence/external-facts-2026-12-24.txt` 已落盘（官方产品页与 docs.qoder.com/DeepSeek 开发参考页抓取摘要）；本 plan 未抓取新证据，沿用 dated 基线 | verified | — |
| EP-004 | 镜像生成器覆盖 `shared/`、`scripts/`、`templates/`、`skills/`、`agents/` 等触达对子并可 `--check`/写入；命令副本生成器可覆盖共享目录 | `research.md` M-01（`sync-mirrors.py --check` rc 0：templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 147 / shared 153；`regen-command-copies.py --check` rc 0） | verified | — |
| EP-005 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集更新后的 guard/pin 套件，且既有失败名可冻结为名字级基线 | 待 implement 实测收集与基线冻结（plan 为 docs-only，E3 `test-evidence/plan.jsonl` `not-run-docs-only`，未运行测试套件） | unverified | — |
| EP-006 | 现有 CLI、测试、文档、模板、指令脚本与仓库 dogfooding 路径可读写且不触及只读历史档案/主仓 | `research.md` M-02/M-05/M-06/M-12（相关路径在位可读；历史档案与主仓为隔离项；tests/fixtures 可写；M-09 校验点确认） | verified | — |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else.

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `022`: `.specify/features/022-ai-tools-support.md`（022 spec 目录不在本仓 `.specify/specs/`；无 verification.md，detail `## Deferred` 无条目）
- `123`: `.specify/features/123-commission-fidelity.md`, `.specify/specs/123-commission-fidelity/verification.md`
- `124`: `.specify/features/124-docs-pattern-discipline.md`, `.specify/specs/124-docs-pattern-discipline/verification.md`
- `128`: `.specify/features/128-requirements-sc-acceptance.md`, `.specify/specs/128-requirements-sc-acceptance/verification.md`
- `131`: `.specify/features/131-pre-action-structure-review.md`, `.specify/specs/131-pre-action-structure-review/verification.md`
- `135`: `.specify/features/135-path-time-positioning.md`, `.specify/specs/135-path-time-positioning/verification.md`
- `136`: `.specify/features/136-sdd-loop-efficiency.md`, `.specify/specs/136-sdd-loop-efficiency/verification.md`
- `137`: `.specify/features/137-file-spacetime-coordinate.md`, `.specify/specs/137-file-spacetime-coordinate/verification.md`

依赖集依据：requirements § Related Feature 的候选边界（022 提供既有支持集机制但只读；136/137 只读；123/124/128/131 过程纪律 owner）；三源抽取读数（2026-12-24 实测）：8 个详情文件 `## Deferred` 均无条目；verification 状态行抽取 4 条（partial），逐条处置如下；022 无 verification.md（仅 detail，无 Deferred）；131/136/137 verification 无 blocked/deferred/partial 与 `deferred_tasks=`。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `123:SC-007_status` | not-applicable | — | this-slice | `.specify/specs/123-commission-fidelity/verification.md:100` SC-007 `partial`（123 自身范围闭合记账口径边界）；138 只读引用 commission fidelity 规则，不继承该测量、不改 123 状态/制品 |
| 2 | `124:SC-008_status` | not-applicable | — | this-slice | `.specify/specs/124-docs-pattern-discipline/verification.md:311` SC-008 `partial`（docs Source pointer 验收口径）；138 按指针遵守 docs 纪律，不继承该测量、不改 124 制品 |
| 3 | `128:SC-007_status` | not-applicable | — | this-slice | `.specify/specs/128-requirements-sc-acceptance/verification.md:54` SC-007 `partial`（128 自身 supporting 路径读数）；138 的 SC 验收映射自持，不改 128 |
| 4 | `135:SC-010_status` | not-applicable | — | this-slice | `.specify/specs/135-path-time-positioning/verification.md:73` SC-010 `partial`（135 历史范围闭合读数）；138 只读其时空坐标协议边界，不改 135 档案/状态 |

依赖集零行说明：022（detail 无 Deferred、无 verification.md）、131、136、137 无 blocked/deferred/partial 行与非空 `deferred_tasks=`。

## Complexity Tracking

N/A — Constitution Check 26 行全部 Pass，无违规需要理由化。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed (counts measured from the written files, 2026-12-24; 读数与 `test-evidence/plan-gates.txt` 一致):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | [`data-model.md`](./data-model.md) | 12 entities（E-01…E-12）+ 16 invariants（I-01…I-16）+ 20 validation rules（V-01…V-20） |
| Contracts | [`contracts/`](./contracts/) | 3 files, 48 clauses（C-01…C-48）：`support-set-and-profiles`（C-01…C-14, 14）、`command-and-render`（C-15…C-30, 16）、`rejection-cleanup-and-closeout`（C-31…C-48, 18） |
| Quickstart | [`quickstart.md`](./quickstart.md) | 10 scenarios（S-1/S-8/S-10 已执行 route (a)；S-2…S-7 route (b) 逐例前提/契约测试钉；S-9 route (a)/(b)） |
| Feature reference | [`feature-ref.md`](./feature-ref.md) | binding + 23 mirror/delivery rows + FR→clause 22 rows + SC→evidence 11 rows + pinned-test surface（86 modify / 4 create / 5 delete）+ overlap adjudication + scope closure |
| Research | [`research.md`](./research.md) | M-01…M-16 + R-01…R-22 + 影响量化摘要 |
| Evidence（spec-subtree evidence class） | `test-evidence/` | `plan-gates.txt` / `plan-measurements.txt` / `plan-audit.md` / `plan.jsonl` / `fact-impact-sweep.txt` / `overlap-plan.json` / `eas-snapshot-<sha>.txt` / `plan-gitignore-gate.txt` |
| Expected Artifact Set | `plan.md` | 完整成员见 § Expected Artifact Set 与 `test-evidence/eas-snapshot-<sha>.txt`（standard 10 + feature-delivery + pinned-test 95 + lifecycle 2；closure-repair minor PLAN-EDIT 403→408 +5 pinned-test） |

契约形态读数（2026-12-24，`python3 .specify/scripts/python/clause_extract.py .specify/specs/138-agent-support-rebalance/contracts/*.contract.md` 复算，读数见 `test-evidence/plan-gates.txt`）：3 份契约均为 `md-bold-closed`，条款数 14 / 16 / 18，ID 连续 C-01…C-48（48 unique）；`pre-analyze-check --stage plan` 门读数见 `test-evidence/plan-gates.txt`（以实际读数为准）。

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | US1 场景 1 | `tests/contract/test_agent_support_set_contract.py` + `tests/unit/test_ai_tools_support_matrix.py` + `test_tier_classification.py` + `test_tool_mapping.py`（六键闭集/顺序/profile/派生表/文件夹例外；C-01…C-05, C-27） |
| SC-002 | US1 场景 2 | `tests/contract/test_agent_support_set_contract.py` + `test_render_trigger_cli.py` + `test_agent_render.py`（拒绝/退出码/消息元素/零写/`--ignore-agent-tools`/默认 `codex`/help/check；C-01, C-22, C-26, C-31…C-33） |
| SC-003 | US1 场景 3 | `tests/contract/test_legacy_asset_cleanup_contract.py` + `test_cleanup_obsolete_assets.py` + `test_migrate_planner.py` + `test_migrate_engine_contract.py`（四类候选/候选保留项闭集 reason 上报（非候选用户文件/目录零触碰且不入报告）/排序/幂等/migrate 同源/archive-first/notes；C-34…C-38） |
| SC-004 | US2 场景 1 | `tests/contract/test_deepseek_harness_contract.py` + docs 守卫（DSH config/init/SKILL bundle 精确 frontmatter/description 来源/正文说明/`$ARGUMENTS` 原样/arg None/无伪造目录/annotated 拒绝/幂等/coverage 100%；C-02, C-05, C-15…C-17, C-28） |
| SC-005 | US3 场景 1 | `tests/contract/test_qoder_family_render_contract.py` + `test_agent_render.py` + `test_agent_render_migration.py` + `test_agent_surface_docs.py`（三键 profile/共享 render 共同字段/无 maxTurns·color/unmapped/manifest/双键字节一致/幂等/`--ai qoder` 拒绝/差异表；C-06, C-08, C-18…C-23, C-29） |
| SC-006 | US3 场景 3 | `tests/contract/test_qoder_family_render_contract.py` + `tests/unit/test_qoder_bootstrap.py` + `test_init_agents.py` + `test_persistent_agent_lifecycle.py`（迁移说明/无别名/`--ai qoder` 不检查 CLI/`--ai qodercli` 负检查；`.qoder/` 检测三键；folder 例外；既有 `.qoder/` 不清理；C-06…C-08, C-29） |
| SC-007 | US4 场景 1 | `tests/contract/test_agent_support_set_contract.py` + `test_proactive_trigger_section.py` + `test_sanitize_checks_*` + `test_tools_domain.py` + `sync-mirrors.py --check` + 仓库路径检查（别名闭集/sanitize/research/dogfooding 删除与保留/Qoder 重渲染无旧字段/instructions 六键/镜像 rc0；C-04, C-09…C-11, C-24, C-25, C-41） |
| SC-008 | US1 场景 4 | `tests/contract/test_agent_support_set_contract.py`（文档投影节）+ `test_agent_surface_docs.py` + `test_deepseek_harness_contract.py` + `test_qoder_family_render_contract.py` + glossary 冲突证据（矩阵六行/差异表/来源假设表/删页/glossary 冲突待确认/历史只读/无新增常驻节；C-11…C-14, C-27…C-30, C-44, C-45） |
| SC-009 | US4 场景 3 | `scripts/bash/run-tests.sh` 定向运行（`--serial`/`--workers 4`）新守卫与更新 pin + 变异演练证据 `test-evidence/mutation-*.txt` + `test-evidence/plan.jsonl` E3 `not-run-docs-only`（C-39, C-40） |
| SC-010 | US5 场景 1 | `test-evidence/plan-gates.txt` + 两载体字段读取 + `tests/contract/test_registry_completeness.py::test_c3_features_header_count_matches_rows` 口径 + `git status` 基线（C-42, C-43, C-47） |
| SC-011 | US5 场景 2 | `test-evidence/verbatim-check.txt` + `test-evidence/eas-snapshot-<sha>.txt`（`list_sha256`）+ `test-evidence/dirty-file-baseline.txt` + 变更集归类/结构不变量脚本输出（quickstart S-9；C-45, C-46, C-47） |
