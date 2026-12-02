# Bootstrap 调谐命令序列

Phase 0（遗留配置迁移）与 Phase 1（模型选择、分支检测、创建、`.gitexcludes` 初始化、写入 Git Workflow 块）的完整命令序列。SKILL.md 保留阶段骨架（Bootstrap / Maintain / Execute 与进入条件），此处承载操作细节与交互决策逻辑。**本页 Phase 1 命令默认三层模型**（建层分支、层间 upstream）；用户选定其他模型时，仅迁移检测与分支检测通用，建分支/写块按该模型形态执行（命令同型，分支参数来自该模型的约定确认）。

## 遗留配置迁移

分支信息现在只存在于专用状态文件 `${SKILL_WORKDIR}/.specify/workflow/git.md` 的 Git Workflow 托管块中（写入规则见 [instructions-lookup.md](./instructions-lookup.md)），本技能**不再生成独立工作流文档**。执行任何模式前，若检测到任一遗留来源，把其分支映射提取出来填入托管块：

```bash
# 任一 store 形态目录中的旧 `git-workflow.md`：退役容器的旧位置是其中之一（见框架地图墓碑行）
for legacy in "${SKILL_WORKDIR}/.specify/"*"/git-workflow.md" "${SKILL_WORKDIR}/.specify/git-workflow.md" "${SKILL_WORKDIR}/docs/git-workflow.md"; do
  [ -f "$legacy" ] || continue
  echo "legacy config found: $legacy"
  sed -n '/^---$/,/^---$/p' "$legacy" \
    | grep -E '^(main_branch|pre_branch|dev_branch|last_updated):' \
    | sed 's/"//g'
done
```

把提取到的 `main_branch` / `pre_branch` / `dev_branch` 写入块的 `Workflow model` 声明行（三层）与 MAIN / PRE / DEV 行，并刷新 `Last updated`（旧格式块无声明行，迁移时补上）。

- 迁移完成后，遗留文件即为**冗余数据源**：在报告中列出其路径并建议用户删除或归档，**不要自动删除**（可能含用户手写的补充内容，删除不可逆）。
- 旧版 instructions.md 内联的 `## Git Workflow` 块也是遗留来源：把其中分支表迁入 `.specify/workflow/git.md` 托管块后，将 instructions.md 中该节替换为指向新文件的指针句（由 `/speckit.instructions` 收敛，不要手改整份文件）。
- 若 instructions 文件的 Documentation Map 仍有指向 `.specify/git-workflow.md` 或退役容器内 `git-workflow.md` 的引用行，删除该行——已无独立文档可引用。

## 分支检测

```bash
git branch -a --format='%(refname:short)'
```

## 交互式确认分支名（三层模型）

逐一向用户确认（每次只问一个问题），不臆造分支名：

1. **主干分支 `MAIN`**：推荐远端常见候选（`main`/`master`），询问选择或自定义。
2. **预发分支 `PRE`**：询问是否存在；不存在则建议命名（`staging`/`release`/`prepub`）。
3. **开发分支 `DEV`**：同上逻辑，推荐命名（`dev`/`develop`）。

## 创建缺失分支

若用户确认需要新建某个层级分支：

```bash
git checkout -b <PRE> origin/<MAIN>
git push -u origin <PRE>

git checkout -b <DEV> origin/<PRE>
git push -u origin <DEV>
```

## 初始化 .gitexcludes

`.gitexcludes` 机制详见 [gitexcludes-subroutine.md](./gitexcludes-subroutine.md) 的设计原则。此处仅列出初始化命令。

询问用户：每个分支是否有「仅属于本分支、不应同步到其他分支」的目录或文件。示例提问：「是否有某些目录/文件只属于特定分支？例如 `.github/`、`.claude/`、`.vscode/` 只保留在开发分支，不同步到主干？」

`.gitexcludes` 机制说明：

- 项目根目录的 `.gitexcludes` 文件定义**本分支专属文件**，语法与 `.gitignore` 完全一致。
- 每个分支各自维护自己的 `.gitexcludes`，内容可以不同。
- 无论向哪个分支同步代码（rebase 或 merge），目标分支的 `.gitexcludes` 匹配的文件/目录都会被保护，不被源分支覆盖。
- `.gitexcludes` 文件本身也隐含被排除（不会被其他分支的版本覆盖）。

若用户提供排除列表，为各分支创建对应的 `.gitexcludes`：

```bash
# 示例：在开发分支创建 .gitexcludes（DEV 分支通常不需要排除，因为它接收所有代码）
git checkout <DEV>
echo '# DEV branch: no exclusions (receives all code)' > .gitexcludes
git add .gitexcludes && git commit -m "chore: init .gitexcludes for DEV"

# 在 MAIN 分支创建 .gitexcludes
git checkout <MAIN>
cat > .gitexcludes << 'EOF'
# Files exclusive to dev branches, not synced to main
.github/
.claude/
.vscode/
.qoder/
EOF
git add .gitexcludes && git commit -m "chore: init .gitexcludes for MAIN"

# 在 PRE 分支创建 .gitexcludes（根据需要配置）
git checkout <PRE>
cat > .gitexcludes << 'EOF'
# Files exclusive to dev branches, not synced to pre-release
.vscode/
EOF
git add .gitexcludes && git commit -m "chore: init .gitexcludes for PRE"
```

若用户不需要排除规则，创建空 `.gitexcludes` 文件（留备后续使用）。

## 写入 Git Workflow 块

用 `${SKILL_HOME}/assets/git-workflow-block.md` 填充分支名、tracking 与日期，整文件渲染写入 `${SKILL_WORKDIR}/.specify/workflow/git.md`。文件不存在时按模板创建（含文件头说明 + 托管块）；标记内替换规则与读取命令：见 [instructions-lookup.md](./instructions-lookup.md)。

`.specify/workflow/git.md` 位于文档空间根层——它是机器维护的状态文件而非文档页，不要在文档空间再添加引用行或副本。

## 工作流模型选择

先于一切分支问题，按[模型菜单](./workflow-models.md#工作流模型菜单)向用户推荐并确认**工作流模型**（每次只问一个问题；结合项目形态给推荐与理由，如 SDD 项目通常推荐「临时分支」）。

- 选三层：继续三层实例化（分支检测 → 分支名确认 → 创建缺失分支 → 写块）。
- 选其他模型：按该模型形态确认其分支约定——单分支仅确认主干名；双分支确认两条长期分支的名字与角色分工；临时分支确认主干名与特性分支命名惯例——随后同样写入托管块（含 `Workflow model` 声明行）。
- `.gitexcludes` 仅在模型存在长期并行层（如三层）时初始化。
