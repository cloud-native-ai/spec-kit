# Contract: owner 页规则正文（owner-page-rules）

**Feature**: 125-gitignore-discipline → Feature 125 Gitignore Discipline（忽略纪律）
**FR 覆盖**: FR-004, FR-006, FR-007, FR-009, FR-010, FR-011, FR-012, FR-015, FR-016, FR-017, FR-018, FR-021, FR-022
**载体**: `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md`）；本契约是设计来源，不是第二 owner

本契约规定 owner 页必须承载的规则正文结构、封闭例外条件、违反处置与相邻 owner 边界。运行时正文
以 owner 页为准；本契约不得被实现为第二个规则定义点。

## 条款

- **C-14** (owner page ownership and structure): `shared/guidelines/gitignore-discipline.md` MUST 在开头数行声明其为「忽略纪律」的唯一真源（中英双语），并点名其所拥有的事实范围（权威载体、四阶段流程、门控判决、封闭例外、授权记录、违反处置、相邻边界）。页面 MUST 以 `##` 节（顺序稳定）承载：1 权威载体与硬约束；2 阶段一创建前分类；3 阶段二落盘前忽略校验；4 阶段三暂存/提交前门控；5 阶段四清理；6 封闭例外与授权记录；7 违反处置与降级；8 与相邻 owner 边界；9 门控接口摘要。页面 MUST 以 `##` 标题集合作为「正文复制」的机械判据，且这些标题 MUST NOT 出现在宪法/instructions/既有 owner 页中。(FR-010, FR-011)
- **C-15** (closed exception set — five items): owner 页 MUST 以封闭五项成文例外且逐项可判定、不增不减：(1) 原子写临时文件——与目标同目录、点号前缀或临时后缀，且在同一操作内被 rename 或删除；未清理残留即按 scratch 判违规；(2) 库/OS 管理的临时目录——如 `tempfile.TemporaryDirectory()`、构建工具 staging、第三方工具运行目录；(3) 带日期/版本化的记录——evidence、verification、review、history 等有意被跟踪的记录不是 scratch，MUST NOT 被 `.gitignore` 隐藏；若被宽泛 pattern 误伤须修正规则或走 (4) 授权；(4) 显式 [[STR-002]]（`git add -f`）授权——有意为之且带原因与授权记录的覆盖；一项一记录落在当前运行既有的带日期记录面（阶段 `test-evidence/` 文件或运行 session / closeout 记录，不新建存储），字段封闭四项 `path` / `reason` / `authority` / `recorded_at`；`authority` 仅接受 `user: <非空引文/指针>` 或 `record:<仓库根相对 .md 路径>#<非空具名裁定>`（路径可解析且裁定字面出现），agent 自我判定不是合法值；门控经 `--authorization-file` 读取并由程序校验四字段齐全与合法性，缺记录、字段不全或自我授权一律按无授权拒绝；(5) 仓外路径——如 `~/tmp/<project>/<purpose>/`，不在任何 git 仓库内，`.gitignore` 不适用。页面 MUST 声明例外集合封闭、MUST NOT 存在隐含例外、增补任何例外 MUST 修订 owner 页。(FR-015)
- **C-16** (violation handling, cleanup, tracked files and non-git degradation): owner 页 MUST 规定：违规 MUST 呈现路径与原因并阻断暂存/提交；临时/scratch 物 MUST 在工作项结束时清理，需要保留为证据时 MUST 明确说明保留原因与可被下一回合找到的位置；可逆清理 MUST 按 `shared/guidelines/confirmation-gates.md` 自动执行并报告，破坏性或治理保留动作（`git rm`、强制添加、推送等）保留其既有治理；已跟踪文件命中忽略 pattern 时 `.gitignore` 不解除跟踪，流程 MUST 报告 finding/异常并由显式处置决定，MUST NOT 静默 `git rm --cached` 或删除；非 git 上下文或 git 不可用时忽略查询不可用，流程 MUST 显式声明降级（仅用受制裁根/声明规则），MUST NOT 伪造「已通过检查」；工作树中候选集之外的未跟踪未忽略文件只报告 finding，不阻断无关合法提交。(FR-004, FR-009, FR-016, FR-017)
- **C-17** (boundary with existing owners — pointer-not-copy): owner 页 MUST 显式声明与既有 owner 的边界且不冲突：`shared/guidelines/temp-directory-discipline.md` 继续拥有临时目录落点根/清理/例外；`shared/guidelines/directory-governance.md` 继续拥有目录命名/登记/运行期根；`shared/workflow/artifact-commit-step.md` 继续拥有提交暂存步骤与 deletion-surface 审计；`shared/guidelines/confirmation-gates.md` 继续拥有门控判据与清单；`scripts/python/scan-temp-usage.py` 继续拥有框架临时用法扫描。既有 owner 页既有正文 MUST NOT 被改写以复制新规则正文；需要交叉引用时只做指针加法（本特性唯一强制的既有 owner 页编辑是 `artifact-commit-step.md` 暂存步前一行指针）。生成物/依赖缓存按 `directory-governance.md` 的既有豁免登记，但仍 MUST 被 `.gitignore` 覆盖。既有非流程驱动的宽暂存引用（如 git-utils 保存命令）不在本线改写范围。(FR-011, FR-012, FR-018)
- **C-18** (writing compliance and zero new mechanisms): 新规范正文的核心概念与关键流程 MUST 按 Bilingual Expression 在定义处双语呈现（标题形态 `Gitignore Discipline (忽略纪律)` 使用半角括号）；面向人的消息遵守 User-Facing Comprehension；任何包含性/稳定性声明 MUST 满足 Closed-Set Claims 五要件；新增/修改文本 MUST 对 confirmation-gate 扫描器 `BLOCKING_RE` 零新增命中，且 MUST NOT 出现双语守卫的专有字面量。本特性 MUST NOT 新增守护进程、常驻服务、linter 服务、登记/跟踪系统或第二套分类数据文件；MUST NOT 修改 `confirmation-gates.md` 判据、`scan-temp-usage.py` 规则或削弱既有守卫；MUST NOT 收敛仓内既有未忽略脏文件。(FR-021, FR-022)
- **C-19** (stage 1 and stage 2 rules in body): owner 页 MUST 规定阶段一的创建/生成前分类：写入仓库内任何路径前先归类为意图交付物或临时/scratch/运行期产物；归类为临时物时路径 MUST 在创建前已被适用 `.gitignore` 覆盖，未覆盖 MUST NOT 创建，仅允许以下三条具名创建路径且 MUST NOT 存在第四出口：① 改选已忽略的受制裁根；② 先在正确 owner 落忽略规则（框架自有 `.specify/` 运行期规则同趟落 `templates/gitignore-specify-template` 与已安装副本；项目路径进项目 `.gitignore`，见 FR-007）；③ 依 FR-015 的封闭例外规则修订 owner 页增补例外；`git add -f` 仅属暂存覆盖授权（C-15 第 (4) 项），不是创建授权。阶段二 MUST 规定对仓库内临时/scratch/运行期路径首次写入前使用 [[STR-001]]（`git check-ignore`）单一 oracle 查询全部 git 适用 ignore 层，失败时先落规则或改用受制裁根再写入，MUST NOT 在校验前写入。(FR-006, FR-007, FR-012)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-14 | FR-010, FR-011 | owner 页开头声明 + 节结构；标题集合不出现在其他投影面 |
| C-15 | FR-015 | 五项例外逐项条件与授权四字段可定位、可判定 |
| C-16 | FR-004, FR-009, FR-016, FR-017 | 违反处置/已跟踪 finding/非 git 降级断言 |
| C-17 | FR-011, FR-012, FR-018 | 既有 owner 边界表与零改写（仅一行指针） |
| C-18 | FR-021, FR-022 | 双语/措辞/零机制扫描读数 |
| C-19 | FR-006, FR-007, FR-012 | 阶段一/二规则文本与指针可定位 |
