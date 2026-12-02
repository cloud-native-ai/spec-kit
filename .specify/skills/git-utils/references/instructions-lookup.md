# Git Workflow 状态文件定位与写入

本技能把项目声明的分支工作流信息写入独立状态文件 **`${SKILL_WORKDIR}/.specify/workflow/git.md`** 的 Git Workflow 托管块，不写入 instructions 文件，也不生成其他工作流文档（`.specify/instructions.md` 的 `## Git Workflow` 章节只保留指向本文件的指针，由 `/speckit.instructions` 维护）。工作流模型是 **Spec Kit 框架下**的声明（菜单见 SKILL.md 作用域 A）——人类开发者与无人值守机制共同遵循，不是开发者个人 git 习惯；块内首行 `Workflow model` 声明所选模型，其后的行随模型形态而异——下文示例为三层模型的填充形态。

## 目标文件

- 固定路径：`${SKILL_WORKDIR}/.specify/workflow/git.md`；文件不存在时用 `${SKILL_HOME}/assets/git-workflow-block.md` 渲染整文件创建。
- `specify init` 会在目标缺失时先用骨架模板播种该文件（`None yet.` 占位块，见 [observe-hook.md](./observe-hook.md)）；Bootstrap 照常按「只替换标记之间内容」填充，区别仅在于文件头来自骨架模板。
- 不要对 instructions 别名（`CLAUDE.md` / `AGENTS.md` / `QODER.md` 等）做任何写入。
- **独占写入**：该文件由本技能独占写入，`/speckit.instructions` 不读写它；instructions 文件内容不属本技能职责（旧版块迁移除外）。

## 写入规则

```bash
# 判断块是否已存在
grep -q '<!-- GIT_WORKFLOW_START -->' "${SKILL_WORKDIR:-.}/.specify/workflow/git.md" && echo "block present" || echo "block missing"
```

- **文件已存在**：只替换 `<!-- GIT_WORKFLOW_START -->` 与 `<!-- GIT_WORKFLOW_END -->` **之间**的内容；标记本身与块外内容保持字节不变。
- **文件不存在**：读取 `${SKILL_HOME}/assets/git-workflow-block.md`，替换占位符后整文件写入。
- **占位状态**：未建立工作流时 `Workflow model` 声明行保留 `None yet.`——这一行即 Bootstrap 作用域的判定依据。
- **单一数据源**：分支信息只写入该文件。不要写进 instructions 文件，也不要另建 `.specify/git-workflow.md` 或退役容器内的 `git-workflow.md`。
- **更新**：分支改名或 tracking 变化时改托管块对应表格单元并刷新 `Last updated`；新增异常经验追加到 [troubleshooting.md](./troubleshooting.md)。

## 旧版块迁移（升级场景）

早期版本把托管块写在 `.specify/instructions.md` 的 `## Git Workflow` 章节内。检测：

```bash
grep -q '<!-- GIT_WORKFLOW_START -->' "${SKILL_WORKDIR:-.}/.specify/instructions.md" && echo "legacy block in instructions"
```

命中时：先把该块内容原样迁入 `.specify/workflow/git.md`（文件缺失时先创建），再把 instructions 文件中的整个旧 `## Git Workflow` 章节替换为指针句（"分支角色唯一事实源在 `.specify/workflow/git.md`，由 git-workflow 技能机器维护"），并在报告中说明已迁移。遗留 `docs/git-workflow.md`（上一代位置）/ `.specify/git-workflow.md` / 退役容器内的 `git-workflow.md` 仍按 Phase 0 规则处理。

## 块内容

模板见 `${SKILL_HOME}/assets/git-workflow-block.md`。填充后的形态（**三层模型示例**；其他模型以 `Workflow model` 声明行 + 该模型自己的约定行替代角色表）：

```markdown
<!-- GIT_WORKFLOW_START -->
<!-- Workflow model is a framework-level declaration under Spec Kit (menu: single-branch / dual-branch / temp-branch / MAIN-PRE-DEV three-tier); the declaration below records THIS project's choice, followed by its operating rules. -->
- **Workflow model**: MAIN/PRE/DEV 三层
| Role | Branch | Tracking | Purpose |
|------|--------|----------|---------|
| MAIN | `master` | `origin/master` | 上游主干，只接收已通过版本验证的代码 |
| PRE | `xuanji/prepub` | `origin/xuanji/prepub` | 预发发布分支，用于版本集成与环境验证 |
| DEV | `xuanji/hanzhi` | `origin/xuanji/hanzhi` | 本地开发分支，所有新改动先在此开发与自测 |

- **Sync chain (rebase)**: `master -> xuanji/prepub -> xuanji/hanzhi`
- **Merge chain (PR)**: `master <- xuanji/prepub <- xuanji/hanzhi`
- **Last updated**: 2026-08-10
<!-- GIT_WORKFLOW_END -->
```

## 读取（体检与定向收敛的数据源）

```bash
# 提取三层模型的分支名（Branch 列反引号内的值；仅声明模型为三层时使用）
awk '/<!-- GIT_WORKFLOW_START -->/,/<!-- GIT_WORKFLOW_END -->/' "${SKILL_WORKDIR:-.}/.specify/workflow/git.md" \
  | awk -F'|' '$2 ~ /MAIN|PRE|DEV/ {gsub(/[ `]/, "", $2); gsub(/[ `]/, "", $3); print $2"="$3}'
```

输出形如 `MAIN=master` / `PRE=xuanji/prepub` / `DEV=xuanji/hanzhi`，供后续 git 操作使用。若文件缺失、或某行的 Branch 为空 / 仍是 `None yet.`，视为块未填写 → 进入 Bootstrap。

## 调谐语义

- **期望态（spec）** = `.specify/workflow/git.md` 的 Git Workflow 托管块（`<!-- GIT_WORKFLOW_START -->` … `<!-- GIT_WORKFLOW_END -->`）声明的**工作流模型 + 该模型的分支结构**（如三层模型要求 MAIN/PRE/DEV 存在且 tracking 正确）+ 该模型声明的同步/合并关系（无积压分叉）+ 各分支 `.gitexcludes` 规则就位且被排除路径未被跟踪 + 本次用户操作指令。
- **当前态（status）** = 仓库实际分支结构、同步状态、`.gitexcludes` 分布。
- **调谐** = 观测 → diff（过容忍带）→ 收敛（分级确认）→ 校验。

同一调谐引擎在不同输入下表现为三种作用域：

| 输入 | 作用域 | 行为 |
|------|--------|------|
| `.specify/workflow/git.md` 缺失，或其托管块仍是 `None yet.` 占位行 | **Bootstrap** | 交互选择工作流模型与分支名、创建分支、初始化 `.gitexcludes`、写入 Git Workflow 块 |
| 块已填写 且 无操作参数 | **全维度体检** | R1 观测 + R3 diff + 残差汇报，不自动收敛 |
| 块已填写 且 有操作参数 | **定向收敛** | 用户指令并入期望态，执行具体 git 操作（自动尊重 `.gitexcludes`） |

## 版本漂移（状态文件位置约定）

本技能随分支版本化。状态文件位置约定：本技能约定 `.specify/workflow/git.md`；上一代位置 `docs/git-workflow.md`，更早的 `.specify/git-workflow.md` 与退役容器内的 `git-workflow.md`（见框架地图墓碑行）均为旧约定。

若会话开始时在旧分支加载了旧版技能文本、或会话中途切换过分支，加载文本可能与当前检出的 `${SKILL_HOME}/SKILL.md` 不一致。命中漂移时：以当前检出为准，重新读取本技能与 references 后再继续判定；漂移未排除前不得写入任何状态文件，避免按旧约定重复建文档。无论加载文本约定哪个位置，均无条件探测最新位置 `.specify/workflow/git.md` 的托管块，命中即直接以该块为数据源。
