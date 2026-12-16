---
name: git-utils
description: |
  Unified git workspace governance skill — one reconcile family across FOUR scopes: (A) single-repo branch workflow governance (the project's declared branch model — single-branch / dual-branch / temp-branch (trunk + short-lived feature branches) / MAIN-PRE-DEV three-tier — recorded in `.specify/workflow/git.md`; sync/merge discipline, selective merge, `.gitexcludes`); (B) multi-environment coordination of one developer's many checkouts plus the inter-repo dependency graph and dependency-first sequencing; (C) disciplined submodule editing (project-named branches + ledgered gitlink bumps); (D) plain-SSH server provisioning into a git server (git user, bare repos, authorized keys, ssh config Host entry). Formerly four separate skills (git-workflow, git-fleet, git-server-init, git-submodule-edit), merged with content preserved. Host-platform-agnostic and free of personal/environment-specific data — host names, absolute paths, and inventories all come from caller-provided parameters; code-hosting-platform automation (GitHub/Gitee/Aone Code) is deliberately out of scope. Runs as a single **reconcile engine** (see `.specify/shared/patterns/reconcile-pattern.md`): the desired state is the declared branch model + sync relations + per-branch `.gitexcludes` rules; every invocation observes the current repo state, diffs, and converges — bootstrap (model selection + interactive branch naming + creation + .gitexcludes init when the block is absent or unfilled), health-check (structure/sync/.gitexcludes observation + residual report), and directed convergence (rebase sync, merge, and safe push with automatic .gitexcludes enforcement) are the same engine under different inputs. Covers pre-checks, rebase synchronization, conflict resolution, force-with-lease push strategies, and per-branch file exclusion via `.gitexcludes`. Use this when the user mentions ["git workflow", "branch sync", "rebase sync", "分支同步", "git rebase", "force-with-lease", "发布流程", "分支策略", "主干分支", "预发分支", "开发分支", "three-tier git", "git workflow setup", "创建git工作流", "工作流维护", "workflow health check", "工作流检查", "selective merge", "选择性合并", "排除文件", "忽略配置文件", "分支排除", "branch-exclusive", ".gitexcludes", "开发专属文件", "merge filter", "工作流模型", "分支模型", "trunk-based", "单分支开发", "双分支开发", "临时分支", "短命特性分支", "调谐工作流", "git 调谐", "git workspace", "git-utils", "工作区治理", "multi-machine git", "跨机器 git", "多环境 git", "环境 × 仓库", "git fleet", "依赖图", "dependency graph", "受影响消费方", "affected consumers", "依赖优先顺序", "topological order", "checkout inventory", "git server", "git 服务器", "搭建git服务", "bare repository", "裸仓库", "创建git用户", "配置git远程", "edit submodule", "子模块修改", "submodule branch", "gitlink bump"]
skill_id: "<SKILL:.specify/skills/git-utils/SKILL.md>"
classification: external
---

# git-utils

> **Concurrency obligation（执行义务，按指针抵达）**: this skill is an execution body — before the first real action, run the one-shot assessment (class → carrier → partition), default to concurrent execution for two or more independent units, and when serial name a reason code and record the `requested` / `effective` / `effective_reason` reading. Authored text: `.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation; class table: `.specify/shared/declarations/facts/concurrency-class.yaml`; reason codes: `.specify/shared/declarations/facts/serial-reason.yaml`; reading fields: `.specify/shared/declarations/facts/effective-concurrency.yaml`. This body restates none of their rules.

## Overview

一个调谐（Reconcile）家族的 **git 工作区治理**技能，覆盖四个作用域：

| 作用域 | 覆盖 | 细节入口 |
|--------|------|----------|
| **A — Spec Kit 框架下的 git workflow** | 框架级 git workflow 治理、四模型可选、同步/合并与强推纪律、选择性合并、`.gitexcludes`；状态面 `.specify/workflow/git.md` 托管块 | 本文件 Workflow + references |
| **B — 多环境协调** | 跨机器巡检、危险分级、依赖图与依赖优先排序 | `fleet-*` 五页 + `scripts/git_fleet.py` |
| **C — 子模块编辑** | 子模块改码纪律（`project-<PARENT_SLUG>/*`）+ gitlink 抬升台账 | `submodule-*` 两页 + `scripts/record-bump.sh` + `assets/ledger-template.md` |
| **D — 服务器置备** | 纯 SSH → Git 服务器（D1–D4 四期望态） | `server-*` 四页 + `scripts/provision-git-server.sh` / `ssh_config_insert.py` |

跨作用域硬约束：① 环境无关——主机名/绝对路径一律由调用方 inventory 或参数提供；② 高影响动作（写远端、强推等）的分级确认以本文件下方确认表与各作用域规则为准；③ 数据源唯一——分支信息只在 `.specify/workflow/git.md` 托管块，子模块台账只在 `${SKILL_WORKDIR}/submodule-edits.md`。

> **边界：本技能不承载代码托管平台（GitHub/Gitee/Aone Code）自动化。** 只管本地 git 状态与自建 git 服务器，不含个人/环境私有数据；托管平台侧对象操作属另一独立本地技能。

### 作用域 A — Spec Kit 框架下的 git workflow（模型可选）

单仓 Git 开发工作流管理。**Git 工作流是项目级建议项，不是普适强制**；不同项目采用不同模型，本技能维护托管块**所声明的那个模型**，不把任何单一模型强加给项目。

**工作流模型菜单**（单分支 / 双分支 / 临时分支 / 三层 MAIN-PRE-DEV；形态、分支角色与声明规则见 [`references/workflow-models.md`](./references/workflow-models.md#工作流模型菜单)）：Bootstrap 时推荐并确认，声明后写入托管块 `Workflow model` 行。

**只有一个运行模式——调谐（Reconcile）**，遵循 [`.specify/shared/patterns/reconcile-pattern.md`](../../shared/patterns/reconcile-pattern.md)：期望态 = 托管块声明的模型 + 分支结构 + 同步/合并关系 + `.gitexcludes` 就位且排除路径未被跟踪 + 本次指令；当前态 = 仓库实况；调谐 = 观测 → diff → 收敛 → 校验。定义与判定表见 [instructions-lookup.md#调谐语义](./references/instructions-lookup.md#调谐语义)。

**具名操作 `closeout`（收口）**：定向收敛里的一个具名操作（块已填写 + 传入 `closeout` 参数），不是第二个引擎、也不是第四个作用域；序列按托管块声明的模型推导，一次运行结束时执行——判据、拒绝结果与策略归属见 [`references/closeout-commands.md`](./references/closeout-commands.md)。

**容忍带**：同步 `0 0`、`.gitexcludes` 语义等价、块与分支名一致 →「已一致（容忍）」；实质偏离才进收敛建议（判定见 [health-check-commands.md#维护报告模板](./references/health-check-commands.md#维护报告模板)）。

**分级确认门禁**：
> Gate probe: gate-git-workflow-tiered-mode — after the user decision, record firing evidence per confirmation-gates.md §门控观察协议 (non-blocking).

| 动作类 | 门禁 |
|--------|------|
| 只读观测、体检报告、本地分支创建 | 自动执行 |
| 写远端（push / 建远端分支）、直接 merge 入 PRE/MAIN | **停下确认**（外部权威源） |
| 共享分支 force-with-lease 强推 | **停下确认** + 团队同步窗口 + 回滚预案 |

---

## Workflow

### Phase 0: 调谐作用域判定

1. **版本漂移探测**：加载文本与当前检出的 `${SKILL_HOME}/SKILL.md` 不一致时以当前检出为准、重读后再判定；漂移未排除前不得写入状态文件。无条件探测 `.specify/workflow/git.md` 托管块，命中即以该块为数据源（约定与处置见 [instructions-lookup.md#版本漂移状态文件位置约定](./references/instructions-lookup.md#版本漂移状态文件位置约定)）。
2. 遗留数据源（`docs/git-workflow.md`、`.specify/git-workflow.md`、退役容器内的 `git-workflow.md`、旧版 instructions 内联 `## Git Workflow` 块）：先迁入 `.specify/workflow/git.md` 托管块，再报告「已冗余，待用户确认处理」——**不自动删除**（命令见 [bootstrap-commands.md#遗留配置迁移](./references/bootstrap-commands.md#遗留配置迁移)，旧块迁移见 [instructions-lookup.md](./references/instructions-lookup.md)）。
3. 检查托管块是否已填写（不是 `None yet.` 占位行）。
4. 检查是否有操作参数——未填 → Bootstrap；已填 + 无参数 → 全维度体检；已填 + 有参数 → 定向收敛。

### Bootstrap 调谐（Setup）— 建立工作流

当托管块缺失或仍是占位行时进入：期望态 = 用户选定模型的工作流骨架（不预设任何模型，尤其不得默认三层），经最少必要问题（逐一确认，不臆造模型与分支名）+ 自动探测补齐信息。步骤顺序：模型选择 → 分支检测 → 分支名确认 → 创建分支 → 写块；`.gitexcludes` 初始化仅限存在长期并行层的模型。命令与写块规则见 [bootstrap-commands.md](./references/bootstrap-commands.md) / [instructions-lookup.md](./references/instructions-lookup.md)，排除机制见 [gitexcludes-subroutine.md](./references/gitexcludes-subroutine.md)。

---

### 全维度体检（Maintain）— 观测 + diff + 残差汇报

当托管块已填写且无操作参数时进入。只观测与 diff，不自动收敛；收敛建议列入报告尾部待用户确认。步骤顺序：加载配置 → 分支结构 → 同步状态 → `.gitexcludes` → 托管块一致性 → 维护报告。数据源与读取见 [instructions-lookup.md#读取体检与定向收敛的数据源](./references/instructions-lookup.md#读取体检与定向收敛的数据源)；检查项与报告模板见 [health-check-commands.md](./references/health-check-commands.md)。

---

### 定向收敛（Execute）— 执行工作流

当托管块已填写且有操作参数时进入：用户指令并入期望态，按下列操作收敛；写远端/直接合入遵循 Overview 的分级确认门禁。命令见 [execute-commands.md](./references/execute-commands.md)。
> Gate probe: gate-git-workflow-remote-ops — after the user decision, record firing evidence per confirmation-gates.md §门控观察协议 (non-blocking).

#### 3.1 加载配置

数据源 = 托管块（读取命令见 [instructions-lookup.md](./references/instructions-lookup.md)）。

#### 3.2 前置校验

命令见 [execute-commands.md#前置校验](./references/execute-commands.md#前置校验)。

> **Gate**：`git status --short` 必须为空，才能继续执行。

#### 3.3 通用排除处理子程序（.gitexcludes Subroutine）

所有同步/合并操作均自动调用此子程序。设计原则（谁接收代码、谁的 `.gitexcludes` 说了算，方向无关；`.gitexcludes` 本身是固定排除项，各分支独立维护、永不被覆盖）与前置/后置、打印要求见 [gitexcludes-subroutine.md](./references/gitexcludes-subroutine.md)。

#### 3.4 解析并执行操作

根据用户指令匹配预定义操作。**操作 A–C 是三层模型的预定义操作**（声明模型为三层时使用）；其他模型按托管块声明的同步/合并关系理解指令，走操作 E 的通用拆解路径。命令、推送策略与 PR 流程见 [execute-commands.md](./references/execute-commands.md) 同名小节。

| 操作 | 触发词 |
|------|--------|
| A 代码同步（MAIN → PRE → DEV） | 同步、sync、拉取上游更新 |
| B 提交到预发（DEV → PRE） | 提交到预发、合入预发、merge to pre、提测 |
| C 提交到主干（PRE → MAIN） | 提交到主干、合入主干、merge to main、发布 |
| D 基于指定分支 rebase | rebase、变基 |
| E 自定义操作 | 无匹配项时：按 Security 底线与托管块声明的分支关系拆解为安全序列 |
| F 管理 `.gitexcludes` | 排除规则、gitexcludes、配置排除、分支专属文件 |
| G 验证排除效果 | 验证排除、检查排除状态 |

**安全检查**：禁止跳过 `<PRE>` 直接把 `<DEV>` 合入 `<MAIN>`；操作 A 仅 ahead 正常推送，ahead + behind 需确认同步窗口后 `--force-with-lease`（Security 3-4）。

---

### 作用域 B — 多环境协调（原 git-fleet）

目标、容忍带、危险分级与依赖图证据分级见 `references/fleet-workflow.md` 与其子页；环境集合、transport、roots 来自调用方 inventory。引擎：

```bash
python3 "${SKILL_HOME}/scripts/git_fleet.py" --inventory <inventory.yaml> --state-dir <state> <scan|report|plan|sync>
```

只读巡检 → 处置编排（`plan` 标 SAFE/GATED；`sync` 默认干跑、`--apply` 收敛）；退出码与模式见 `fleet-workflow.md`。

### 作用域 C — 子模块编辑（原 git-submodule-edit）

两条纪律：① 子模块内每次编辑都在 `project-<PARENT_SLUG>/<topic>` 分支上（自当前 gitlink 检出，绝不 detached HEAD / main）；② 父仓 gitlink 抬升追加一行到 `${SKILL_WORKDIR}/submodule-edits.md` 台账。全流程、台账字段与命令见 `references/submodule-workflow.md` / `submodule-command-recipes.md`；助手 `scripts/record-bump.sh`。

### 作用域 D — 服务器置备（原 git-server-init）

把只有 SSH 的服务器置备成 Git 服务器——四期望态 D1 git 用户 / D2 裸仓库 / D3 授权公钥 / D4 本机 ssh config Host 条目与可移植契约（MUST NOT 内嵌主机清单/IP/内部主机名/绝对用户目录）见 `references/server-workflow.md`；`first-match-wins` 陷阱见 `server-ssh-config-entry.md`；脚本 `scripts/provision-git-server.sh` / `ssh_config_insert.py`。

---

## Security / 安全底线

1. `<MAIN>` 禁止直接 push 未审查代码。
2. 禁止跳过 `<PRE>` 直接把 `<DEV>` 合入 `<MAIN>`。
3. 禁止 `git push -f`，仅允许 `git push --force-with-lease`。
4. 对共享分支执行强推前，必须完成"通知 + 同步窗口 + 回滚预案"。
5. 同步/合并后必须验证 `.gitexcludes` 匹配的路径未被意外修改。
6. `.gitexcludes` 文件本身是**固定排除项**，各分支独立维护，永不被其他分支版本覆盖。
7. 排除子程序的前置和后置必须打印明确的文件清单，供用户确认哪些文件被保护/移除。

## Git Workflow 块维护

- **创建与更新**：Bootstrap 用 `${SKILL_HOME}/assets/git-workflow-block.md` 渲染托管块（`specify init` 已播种时只替换标记内内容）；分支改名或 tracking 变化时改对应表格单元并刷新 `Last updated`；异常经验追加到 [troubleshooting.md](./references/troubleshooting.md)。
- **观测钩子**：注册表行 `h-git-workflow-observe` 每回合 assess 后只刷新块后的 `Observed facts (machine, dated)` 小节；声明只经 Bootstrap + 用户确认变更——机制见 [observe-hook.md](./references/observe-hook.md)。
- **数据源与边界**：托管块是分支名的**唯一**数据源，各分支 `.gitexcludes` 是排除规则的数据源；`.specify/instructions.md` 只保留指针。该文件由本技能独占写入（见 [instructions-lookup.md](./references/instructions-lookup.md)）。
- **概念**：该块声明的是 **Spec Kit 框架下**的 git workflow——人类开发者与无人值守机制共同遵循，不是某位开发者个人 git 习惯的记录。

## Resource ID

- Canonical ID: `<SKILL:.specify/skills/git-utils/SKILL.md>`
- Canonical Path: `.specify/skills/git-utils/SKILL.md`

## Path Conventions

- `${SKILL_HOME}/<relative-path>` — Skill-owned resources.
- `${SKILL_WORKDIR}/<relative-path>` — runtime/user-facing paths.

## Resources

### References (`${SKILL_HOME}/references/`)
- `workflow-models.md` — 工作流模型菜单、分支角色与 rebase 链。
- `instructions-lookup.md` — 状态文件定位/写入、调谐语义、版本漂移。
- `observe-hook.md` — 观测钩子、初始化模板、`observe` 面与观测语义。
- `gitexcludes-subroutine.md` — `.gitexcludes` 子程序（设计原则、前置/后置）。
- `bootstrap-commands.md` — Bootstrap 命令序列（迁移、模型选择、分支、写块）。
- `health-check-commands.md` — 体检命令序列、检查清单与报告模板。
- `execute-commands.md` — 定向收敛命令序列（前置校验、操作 A-G）。
- `closeout-commands.md` — `closeout` 命令面（声明读取、四模型序列、推送目标、失败纪律、报告）。
- `troubleshooting.md` — 异常与应对。
- `fleet-workflow.md` / `fleet-inventory-schema.md` / `fleet-hazard-taxonomy.md` / `fleet-coordination-playbook.md` / `fleet-dependency-model.md` — B。
- `submodule-workflow.md` / `submodule-command-recipes.md` — C。
- `server-workflow.md` / `server-ssh-config-entry.md` / `server-reference-architecture.md` / `server-troubleshooting.md` — D。
- `merge-provenance.md` + `merge-provenance/` — 四来源合并审计。

### Assets (`${SKILL_HOME}/assets/`)
- `git-workflow-block.md` — `.specify/workflow/git.md` 整文件模板（占位符与标记）。
- `ledger-template.md` — 子模块台账模板。

### Scripts (`${SKILL_HOME}/scripts/`)
- `git_fleet.py` — 多环境巡检/报告/编排引擎（B）。
- `provision-git-server.sh` — 远端 D1–D3 观察/收敛（D）。
- `ssh_config_insert.py` — 本机 ssh config D4 收敛（D）。
- `record-bump.sh` — 子模块 gitlink 抬升记账（C）。

## Default Response
- `no_args` (session-or-status-summary): 以自然语言给出「Unified git workspace governance skill — one reconcile family across FOUR scopes: (A) sing」的当前状态或可执行结果摘要；没有可汇总内容时如实说明；不打印 usage 矩阵。
- `unclear_input` (one-clarifying-question): 只提出一个能区分意图的具体问题（目标或范围二选一），不猜测执行；回答后按本技能声明的入口继续。
- `unattended` (honest-stop): 无人值守时如实说明缺少的输入与已完成范围后停止，不阻塞等待、不代为回答。

## Wrap-up

<!-- AUTO-GENERATED by probe-utils.py --action compile-embeds — truth source: .specify/shared/definitions/probe-definitions.md (## Handler / ## HandlerBinding) — fingerprint: 92309d9f2697 — do not edit; edit the registry, then recompile -->

**Runtime-mode gate.** If `${SKILL_WORKDIR}/.specify/` does not exist, this skill is running in standalone mode (a non–Spec Kit deployment, e.g. a global agent skills directory) — skip this entire Wrap-up step: no engine call, no feedback entry.

1. Run Determination — `python3 .specify/scripts/python/run-determination.py --action determine --unit-id "skill:git-utils" --unit-type skill --run-id <RUN_ID> --complexity <COMPLEXITY>`；source args when available: `--session-file <SESSION_FILE> --session-rows <SESSION_ROWS> --tool <TOOL> --proxy-paths <PROXY_PATHS> --token-note <TOKEN_NOTE> --elapsed-ms <ELAPSED_MS> --elapsed-note <ELAPSED_NOTE> --names-current <NAMES_CURRENT> --names-baseline <NAMES_BASELINE> --declared-check <DECLARED_CHECK> --green-check <GREEN_CHECK> --red-first-refs <RED_FIRST_REFS> --collected <COLLECTED> --prev-user-turn-class <PREV_USER_TURN_CLASS> --unresolved-red <UNRESOLVED_RED> --red-source <RED_SOURCE> --feature <FEATURE>`
   尖括号为本轮运行时值——代入后照抄执行(占位 = 参数名去 --、转下划线、全大写;渲染集 = 引擎 manifest required + source,身份对已带实值)
2. Exec Quant — `python3 .specify/scripts/python/exec-quant.py --action collect --unit-id "skill:git-utils" --unit-type skill`；source args when available: `--run-id <RUN_ID>`
3. Feedback Record — `python3 .specify/scripts/python/feedback-utils.py --action record --unit-id "skill:git-utils" --unit-type skill --run-id <RUN_ID> --review <REVIEW> --points <POINTS>`
4. Threshold Notice — `.specify/shared/workflow/feedback-step.md` § "Threshold prompt protocol (canonical semantics for step 6)"
5. Token Reflection — `.specify/shared/workflow/feedback-step.md` § "Reflection procedure (the embedded step points here)"
6. Closeout — `.specify/shared/workflow/artifact-commit-step.md` § "The `## Close-out` step"
7. State Sync Notice — `.specify/shared/definitions/stateful-skill-definitions.md` § "State-Sync Notice at Execution End"
