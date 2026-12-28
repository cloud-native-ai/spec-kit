# Gitignore Discipline (忽略纪律)

**本文档是忽略纪律(Gitignore Discipline)的唯一真源(single source of truth)**，拥有以下事实的唯一
定义点：权威载体(authoritative carrier)、四阶段流程(four-stage flow)、门控判决(gate verdicts)、
封闭例外(closed exceptions)、授权记录(authorization record)、违反处置(violation handling)与相邻
owner 边界(adjacent-owner boundary)。其他文档、模板、契约与测试只以「摘要 + 路径」引用本文件，
MUST NOT 复制本文件的规则正文；既有 owner 页的既有正文 MUST NOT 被改写（唯一例外是
`.specify/shared/workflow/artifact-commit-step.md` 暂存步前的一行指针加法）。

**读者**：框架维护者、命令与技能作者、在本仓库落盘或暂存任何路径的 agent；**阅读场景**：创建新
路径前分类、首次写入前的忽略校验、暂存/提交前门控、工作项结束时清理，以及判断某一临时形态是否
属于封闭例外时打开对应章节核对。

## 1. 权威载体与硬约束(Authority Carrier and Hard Constraint)

- 项目 `.gitignore` 及其中的 pattern 是项目意志关于「什么不得进入版本控制」的权威载体
  (authoritative carrier)，覆盖全部 git 适用 ignore 层：仓库根 `.gitignore`、嵌套 `.gitignore`、
  `.specify/.gitignore`、`.git/info/exclude` 与全局 excludes。其解释与匹配语义逐字采用 git 自身
  语义（含 `!` 否定与父目录排除），唯一查询原语(single oracle)是 `git check-ignore`
  ([[STR-001]])；MUST NOT 另造第二匹配器或自定义解释。
- **硬约束(hard constraint)**：除第 6 节封闭例外集外，agent 与框架流程 MUST NOT 在仓库内创建、
  遗留、暂存或提交任何未被 `.gitignore` 覆盖且不是本次工作意图交付物(intended deliverable)的
  文件。
- **两个校验点(two checkpoints)**：首次写入前查询忽略状态（第 3 节）；暂存/提交前运行门控
  （第 4 节）。违反时 MUST 呈现路径与原因并阻断暂存/提交（第 7 节）。
- `.specify/.gitignore` 是框架自有的运行期忽略规则载体，MUST 与源模板
  `.specify/templates/gitignore-specify-template` 及已安装副本同趟一致；项目自有路径的忽略规则落在项目
  `.gitignore`。框架新增运行期目录时对应规则 MUST 同趟落入两处，不新增未覆盖的运行期目录。

## 2. 阶段一：创建前分类(Stage 1: Create/Generate-Time Classification)

- 在仓库内任何路径落盘前，先归类为意图交付物(intended deliverable)或临时/scratch/运行期产物
  (scratch/transient/runtime artifact)。
- 临时/scratch/运行期产物 MUST 在创建前已被适用 `.gitignore` 覆盖；未覆盖时 MUST NOT 创建，仅
  允许以下三条具名创建路径且 MUST NOT 存在第四出口：(a) 改选已忽略的受制裁根（见
  `.specify/shared/guidelines/temp-directory-discipline.md`）；(b) 先在正确 owner 落忽略规则——框架自有
  `.specify/` 运行期规则同趟落 `.specify/templates/gitignore-specify-template` 与已安装副本，项目路径落
  项目 `.gitignore`；(c) 依第 6 节的封闭例外规则修订本 owner 页增补例外。`git add -f` 授权
  （第 6 节第 (4) 项）仅属暂存覆盖授权，不是创建授权。
- 目录创建同时受 `.specify/shared/guidelines/directory-governance.md` 约束：目录命名、登记与运行期根
  归其所有，本纪律不复述其规则。
- 意图交付物可以是已跟踪文件或未忽略的新文件；声明为意图交付物不豁免 `.gitignore`：被忽略
  pattern 命中的路径仍走第 4 节判决序与第 6 节例外。

## 3. 阶段二：落盘前忽略校验(Stage 2: Pre-Write Ignore Check)

- 对仓库内临时/scratch/运行期路径的首次写入前，MUST 以 `git check-ignore` 为唯一 oracle
  (single oracle) 查询全部 git 适用 ignore 层；机械入口是
  `.specify/scripts/python/gitignore-gate.py check-ignore`（位置参数或 NUL 分隔 `--stdin`）。
- 查询结果为 `ignored` 才可写入；`not-ignored` 时必须先落规则或改用受制裁根再写入，
  MUST NOT 在校验通过前写入。非 git 上下文的 `non-git` 结果按第 7 节显式降级处理。
- 该动作只读、确定性、零写盘、无网络，不伪造「已忽略」读数。

## 4. 阶段三：暂存/提交前门控(Stage 3: Pre-Staging/Pre-Commit Gate)

- 暂存或提交前，对显式候选路径集运行 `.specify/scripts/python/gitignore-gate.py classify`；意图交付物
  集合经 `--intended`（可重复）与 `--intended-file`（UTF-8 JSON 字符串数组）声明的并集提供；
  显式 [[STR-002]] 覆盖经 `--authorization-file` 提供。提交步骤的暂存前调用点接线在
  `.specify/shared/workflow/artifact-commit-step.md`；暂存 MUST 按显式路径，MUST NOT `git add -A`。
- **判决序(deterministic verdict order)**：先按与 `git check-ignore --no-index --stdin -z`
  相同的查询语义判定是否被 `.gitignore` 覆盖（已暂存/已跟踪候选同样按规则匹配）——命中者仅当
  存在第 6 节有效授权记录时判 `ignored-authorized`（放行），否则判 `ignored`（拒绝，含在意图
  集合中但被忽略且无授权的路径）；未命中者若在意图集合中判 `intended`（放行），否则判
  `unignored-undeclared`（拒绝）。
- 候选路径集 MUST 为非空仓库根相对 POSIX 路径（无前导 `/`、无 `..` 分量、非空、非以 `/` 结尾）；
  违反或空集 MUST exit 2。位置参数与 `--stdin` 互斥。
- **findings**：候选集之外、未跟踪且未忽略的文件经
  `git ls-files --others --exclude-standard -z` 派生，kind 为
  `untracked-unignored-outside-candidates`；命中忽略 pattern 的已跟踪文件经 `git ls-files -z`
  与 `git check-ignore --no-index --stdin -z` 派生，kind 为 `tracked-ignored`。findings 按
  `(path, kind)` 字典序，仅报告，MUST NOT 改变退出码；已忽略且未跟踪的 scratch 不构成候选，
  也不产生违规。
- 退出码封闭(closed exit codes)：0 全部候选放行；1 任一候选拒绝；2 输入/环境错误或非 git 上下文
  （非 git 时 stdout 不输出放行判决，stderr 明示 `non-git`）。同一输入两次运行的 stdout 逐字节
  一致且不写盘。

## 5. 阶段四：清理(Stage 4: Cleanup)

- 临时/scratch 物 MUST 在工作项结束时清理；需要保留为证据时 MUST 明确说明保留原因与下一回合
  可找到的位置（清理落点与根归 `.specify/shared/guidelines/temp-directory-discipline.md` 所有）。
- 可逆清理按 `.specify/shared/guidelines/confirmation-gates.md` 自动执行并报告；破坏性或治理保留动作
  （`git rm`、强制添加、推送等）保留其既有判据与清单，本纪律不新增门控机制。
- 清理是删除 scratch，不是归档；与 reconcile 的 archive-not-delete 不冲突。

## 6. 封闭例外与授权记录(Closed Exceptions and Authorization Record)

例外集合封闭为五项；MUST NOT 存在隐含例外；增补或修改任何例外 MUST 修订本 owner 页。

| 例外 | 条件(condition) | 判定后果 |
|---|---|---|
| `atomic-write-temp` | 原子写临时文件：与目标同目录、点号前缀或临时后缀，且在同一操作内被 rename 或删除 | 清理后不成为候选；未清理残留按普通 scratch 候选判定（未忽略且未声明 → `unignored-undeclared` 拒绝） |
| `library-os-temp` | 库/OS 管理的临时目录：如 `tempfile.TemporaryDirectory()`、构建工具 staging、第三方工具运行目录 | 不进入候选集；`.gitignore` 不适用 |
| `dated-record` | 带日期/版本化的记录：evidence、verification、review、history 等有意被跟踪的记录不是 scratch，MUST NOT 被 `.gitignore` 隐藏；被宽泛 pattern 误伤时 MUST 修正规则或走第 (4) 项授权 | 作为意图交付物且未忽略 → `intended` 放行；被忽略且无授权 → `ignored` 拒绝（不得静默隐藏） |
| `force-add-authorized` | 显式 [[STR-002]]（`git add -f`）授权：有意为之、带原因与授权记录；一项一记录落在当前运行既有的带日期记录面（阶段 `test-evidence/` 文件或运行 session / closeout 记录），不新建存储 | 存在有效授权记录 → `ignored-authorized` 放行；无记录、字段不全、重复 `path` 或自我授权 → 按无授权判 `ignored` 拒绝 |
| `out-of-repo` | 仓外路径：如 `~/tmp/<project>/<purpose>/`，不在任何 git 仓库内 | `.gitignore` 不适用；不进入门控候选，绝对路径或越界（`~`、`..`、前导 `/`）输入 exit 2 |

**授权记录(authorization record)** 字段封闭四项：`path`（仓库根相对 POSIX 路径，与候选路径
逐字匹配）、`reason`（非空覆盖原因）、`authority`（授权来源）、`recorded_at`（ISO-8601 UTC
时间戳）。字段缺失或多余、任一字段为空、时间戳不匹配正则
`^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,9})?Z$`，或自授权，均使该记录无效并按「无授权」
处理（不中止运行）；同一 `path` 出现多条记录 MUST 全部判无效。`authority` 仅接受两种形态：

- `user: <非空引文/指针>`——`user:` 之后的引文或指针 MUST 非空；
- `record:<仓库根相对 .md 路径>#<非空具名裁定>`——该 `.md` 路径 MUST 在仓库内存在且具名裁定的
  字面 MUST 出现在该文件中。

`agent`、`self`、`model` 等自我授权不是合法 `authority`；门控经 `--authorization-file` 读取
JSON Lines（空行忽略），并由程序逐条校验四字段齐全与合法性；MUST NOT 由模型判定。授权记录
落在当前运行既有的带日期记录面，不新建存储。

## 7. 违反处置与降级(Violation Handling and Degradation)

- 违规 MUST 呈现路径与原因，并阻断暂存/提交。
- 已跟踪文件命中忽略 pattern 时，`.gitignore` 不解除跟踪；流程 MUST 报告 finding/异常
  （kind `tracked-ignored`）并由显式处置决定，MUST NOT 静默 `git rm --cached` 或删除文件。
- 非 git 上下文或 git 不可用时，忽略查询不可用；流程 MUST 显式声明降级（仅使用受制裁根与
  声明规则），MUST NOT 伪造「已通过检查」（no false green）。`check-ignore` 对全部路径输出
  `non-git` 判决并 exit 2；`classify` exit 2、stderr 明示 `non-git` 且 stdout 不输出放行判决。
- 候选集之外、未跟踪且未忽略的文件只报告 finding，不阻断无关合法提交。
- 本纪律 MUST NOT 新增守护进程、常驻服务、linter 服务、登记/跟踪系统或第二套分类数据文件；
  MUST NOT 修改 `.specify/shared/guidelines/confirmation-gates.md` 判据或 `.specify/scripts/python/scan-temp-usage.py`
  扫描边界，MUST NOT 收敛仓内既有未忽略脏文件。

## 8. 与相邻所有者边界(Boundary with Adjacent Owners)

本纪律对相邻 owner 只做指针引用，不复述其规则正文；既有 owner 页既有正文 MUST NOT 被改写
（唯一强制编辑是 `artifact-commit-step.md` 暂存步前的一行指针）。

| 相邻 owner | 继续拥有的规则 | 与本纪律的关系 |
|---|---|---|
| `.specify/shared/guidelines/temp-directory-discipline.md` | 临时目录落点根、写入前检查、清理与例外 | 本纪律只管 `.gitignore` 覆盖与暂存/提交门控；落点根归其所有 |
| `.specify/shared/guidelines/directory-governance.md` | 目录命名、登记与运行期根 | 本纪律不复述目录治理；生成物/依赖缓存按其既有豁免登记，但仍 MUST 被 `.gitignore` 覆盖 |
| `.specify/shared/workflow/artifact-commit-step.md` | 提交暂存步骤与 deletion-surface 审计 | 本特性在该文件 `## The step` 暂存步前只加一行指针接入 `classify` |
| `.specify/shared/guidelines/confirmation-gates.md` | 确认门判据与两级清单 | 违规处置与清理不得改写其判据；只以指针引用 |
| `.specify/scripts/python/scan-temp-usage.py` | 框架临时用法扫描边界 | 扫描边界/白名单不变 |

既有非流程驱动的宽暂存引用（如 git-utils 保存命令）不在本线改写范围。零新机制：MUST NOT 新增
守护进程、常驻服务、linter 服务、登记系统或第二分类数据文件。

## 9. 门控接口摘要(Gate Interface Summary)

- 载体：`.specify/scripts/python/gitignore-gate.py`（只读、确定性、单进程、零写盘、无网络、仅 Python
  `>=3.8` 标准库、仅只读 git 子命令）；镜像由 `sync-mirrors.py --write` 生成并逐字节一致。
- 动作封闭为 `check-ignore` 与 `classify`；选项封闭为 `--repo PATH`（默认当前目录）、
  `--stdin`、`--intended PATH`、`--intended-file FILE`、`--authorization-file FILE` 与
  `-h`/`--help`/`--version`；未知选项或未知动作 MUST exit 2，标志在场时先回答再执行动作。
- 输出为单行 JSON（`ensure_ascii=False`、紧凑分隔、固定键序）：`check-ignore` 输出
  `{"results":[...]}`，判决封闭为 `ignored` / `not-ignored` / `non-git`，exit 0/1/2 分别对应
  全部忽略 / 任一未忽略 / 非 git 或输入环境错误；`classify` 输出
  `{"results":[...],"findings":[...]}`，判决封闭为 `intended` / `ignored-authorized` /
  `ignored` / `unignored-undeclared`，exit 0/1/2 分别对应全部放行 / 任一拒绝 / 输入环境错误或
  非 git 上下文。
- 帮助回答 `-h` / `--help`（两端等价，输出含 `usage` / `options` / `side-effects` /
  `exit-codes` 四标签）；`--version` 输出单行 `<script-name> <framework-version>`，版本从
  `pyproject.toml` 有界读取。动作行为事实 owner 是脚本代码本身（宪法 VIII）。
