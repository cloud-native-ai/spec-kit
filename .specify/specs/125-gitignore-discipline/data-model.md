# Data Model: 125-gitignore-discipline — 忽略纪律的逻辑模型

**Feature**: `125-gitignore-discipline` → Feature 125 Gitignore Discipline（忽略纪律）
**Date**: 2026-12-14

本文件是忽略纪律的门控对象与守卫输入的**逻辑模型**：实体、字段、关系、不变量与校验规则。
它是设计投影，不是运行时规则正文——**运行时 owner 是 `shared/guidelines/gitignore-discipline.md`**
（FR-010），门控行为的事实 owner 是脚本 `scripts/python/gitignore-gate.py`（代码先于文档，宪法 VIII）。
本文件与规格/契约同为设计来源（A-12）。

## 实体

### E-1 Ignore Authority（忽略权威）

| 字段 | 类型 | 约束 |
|------|------|------|
| `layers` | 集合 | git 适用的全部 ignore 层：根 `.gitignore`、嵌套 `.gitignore`、`.specify/.gitignore`、`.git/info/exclude`、全局 excludes |
| `matcher` | 常量 | 唯一 oracle = git 自身匹配语义（`git check-ignore`）；MUST NOT 自造第二匹配器 |
| `negation` | 布尔 | `!` 否定与父目录排除按 git 语义求值（实测 M-05） |

权威载体（FR-002）。项目关于「什么不得进入版本控制」的意志由它承载；框架与 agent 只查询、不解释。

### E-2 Intended Deliverable（意图交付物）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 字符串 | 仓库根相对 POSIX 路径（无前导 `/`、无 `..` 分量） |
| `declared_in` | 集合 | 本次运行声明的意图交付物集合（`classify --intended` / `--intended-file`） |
| `tracked_or_new` | 布尔 | 应被版本控制跟踪；既可已跟踪也可为未忽略新文件 |

### E-3 Scratch / Transient（临时物）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 字符串 | 仓库根相对路径或仓外受制裁根路径 |
| `ignore_required_at_create` | 布尔 | 仓库内临时物 MUST 在创建前已被 E-1 覆盖 |
| `cleanup_at` | 枚举 | `work-item-end`；必要时显式说明保留原因与可找到位置 |

### E-4 Candidate Path Set（候选路径集）

| 字段 | 类型 | 约束 |
|------|------|------|
| `paths` | 非空列表 | 仓库根相对 POSIX 路径；来自显式路径或 stdin NUL 分隔（`--stdin`）；空集 / 绝对路径 / 越界路径 → 输入错误 exit 2 |
| `source` | 封闭域 | `positional` / `stdin-z`（二者恰一） |

暂存/提交前门控的输入：流程驱动提交取显式候选（如 `git diff --cached --name-only -z` 等）。

### E-5 Gate Verdict（门控判决）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 字符串 | 与候选路径逐字对应 |
| `verdict` | 封闭四值 | `intended`（放行）/ `ignored-authorized`（放行）/ `ignored`（拒绝）/ `unignored-undeclared`（拒绝） |

判定序（确定性）：

1. 路径在 `git check-ignore --no-index --stdin -z`（C-09/C-11 同一查询语义；已跟踪/已暂存路径同样按 `.gitignore` 规则报告命中）的忽略集合中 → 有有效 E-6 授权记录则 `ignored-authorized`，否则 `ignored`；
2. 否则（未被忽略）→ 在 E-2 意图集合中则 `intended`，否则 `unignored-undeclared`。

判决由程序给出；两次同输入运行输出逐字节一致（无模型判断、无网络）。

### E-6 Authorization Record（强制添加授权记录）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 字符串 | 仓库根相对路径；与候选路径逐字匹配 |
| `reason` | 字符串 | 非空覆盖原因 |
| `authority` | 字符串 | 仅接受 `user: <非空引文/指针>` 或 `record:<已存在仓库内 .md 路径>#<具名裁定>`（裁定字面须出现在该文件）；`agent` / `self` / 空值等自我授权非法 |
| `recorded_at` | 字符串 | ISO-8601 UTC：`^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,9})?Z$` |

承载：当前运行既有的记录面（本 spec 子树 `test-evidence/`、`notes/` 证据落点类文件——按 C-23 路径族谓词为两子树下全部文件加 spec 根 `coverage-baseline.txt`——或运行 session / closeout 记录），
JSON Lines，一项一记录；不新建存储。字段封闭四项（多出或缺少任一字段 → 整条无效）。
重复 `path` 的 records 全部判无效。无效记录按「无授权」处理（候选 `ignored` 拒绝）；
文件不可读或 JSON 不可解析 → 输入错误 exit 2。

### E-7 Exception（封闭例外）

| 键 | 条件 | 判定后果 |
|----|------|----------|
| `atomic-write-temp` | 与目标同目录、点号前缀或临时后缀，且同一操作内 rename/删除 | 清理即不成为候选；残留按 scratch 判违规 |
| `library-os-temp` | `tempfile.TemporaryDirectory()`、构建工具 staging、第三方运行目录 | 不进入候选集；`.gitignore` 不适用 |
| `dated-record` | 按 owner 定义（FR-015(3) / C-15(3)）：evidence / verification / review / history 等有意跟踪记录；可判条件 = 路径属证据落点类（C-23 路径族谓词）或经 `--intended` / `--intended-file` 声明为意图交付物 | 不被忽略规则隐藏；作为意图交付物且未忽略判 `intended` 放行；被宽 pattern 命中须修正规则或走 `git add -f` 授权（无授权判 `ignored`） |
| `force-add-authorized` | 有 E-6 有效授权记录的显式 `git add -f` | 被忽略候选判 `ignored-authorized` 放行；无记录/无效记录判 `ignored` 拒绝 |
| `out-of-repo` | `~/tmp/<project>/<purpose>/` 等仓外路径 | 不在任何 git 仓库内，`.gitignore` 不适用；不进入门控候选（绝对/越界路径 exit 2） |

例外集合封闭：恰五项；无隐含例外；增补 MUST 修订 owner 页。

### E-8 Finding（发现项）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 字符串 | 仓库根相对路径 |
| `kind` | 封闭域 | `untracked-unignored-outside-candidates` / `tracked-ignored` |

- 候选集之外、未跟踪且未忽略的文件 → 仅报告 finding，**不阻断**无关合法提交（exit 码不变）。
- 已跟踪且命中忽略 pattern 的文件 → 报告 `tracked-ignored`，**不** `git rm --cached`、**不**删除。
- findings 按 `(path, kind)` 字典序排序；结果键序固定 `results` 在前 `findings` 在后。

### E-9 Rule Body Definition Point（规则正文定义点）

| 字段 | 类型 | 约束 |
|------|------|------|
| `owner_path` | 路径 | `shared/guidelines/gitignore-discipline.md`（镜像 `.specify/shared/guidelines/gitignore-discipline.md`） |
| `heading_set` | 列表 | owner 页全部 `## ` 标题行；作为「是否复制正文」的机械判据 |
| `definition_count` | 常量 | 1（宪法/instructions 只含摘要与指针；既有 owner 页不复制） |

### E-10 Gate Invocation（门控调用接口）

| 字段 | 类型 | 约束 |
|------|------|------|
| `action` | 封闭域 | `check-ignore` / `classify` |
| `repo` | 可选路径 | `--repo PATH`，默认当前目录 |
| `paths` | 输入 | 位置参数或 `--stdin`（NUL 分隔，互斥，非空） |
| `intended` | 可选集合 | `--intended PATH` 可重复 / `--intended-file FILE`（JSON 字符串数组） |
| `authorization_file` | 可选路径 | `--authorization-file FILE`（JSON Lines） |

退出码（两动作共用封闭域）：0 全部放行/已忽略；1 存在拒绝/未忽略；2 非 git 上下文或输入/环境错误。
输出：stdout 单行 JSON（`ensure_ascii=False`、紧凑分隔、键序固定）；错误信息在 stderr。
`check-ignore` 判决封闭三值：`ignored` / `not-ignored` / `non-git`；`classify` 四值见 E-5。

### E-11 Projection Surface（投影/双落地面）

| 面 | 载体 | 约束 |
|----|------|------|
| 宪法模板 | `templates/constitution-template.md`（`XXV.`） | 与 live 标题逐字一致；块结构合规 |
| live 宪法 | `.specify/constitution.md`（`XXVI.`，v1.23.0） | Sync Impact Report 置顶；版本钉值同步 |
| instructions 模板/live | `templates/instructions-template.md` / `.specify/instructions.md` | 同名顶层节；生成器按节注入 |
| MUST-include 清单 | `skills/internal/manage-constitution/SKILL.md` | `  - **Gitignore Discipline (忽略纪律)** — …`（18 条） |
| 镜像 | `.specify/templates/`、`.specify/shared/`、`.specify/scripts/`、`.specify/skills/internal/` | 由 `sync-mirrors.py` 生成、逐字节一致 |
| 守卫钉值 | 双落地/ fast-fail / pinning-distribution / 脚本接口契约四个测试文件 | 同趟重钉，既有断言不削弱 |

## 关系

- E-4 候选路径集 × E-1（`git check-ignore` 查询）× E-2 意图集合 × E-6 授权记录 → E-5 逐路径判决 + E-8 findings。
- E-7 封闭例外限定 E-3/E-2 的边界；E-6 是 `force-add-authorized` 的唯一授权载体。
- E-9 定义点由 E-11 各投影面以指针到达；E-10 是 E-5/E-8 的服务接口。

## 不变量（I）

- **I-01** 定义点计数：E-9 的规则正文定义点 = 1（owner 页）；宪法与 instructions 不复述 owner `##` 标题。
- **I-02** 唯一 oracle：忽略判定只由 git 给出（E-1），不实现第二匹配器。
- **I-03** 判决封闭：E-5 恰四值；`check-ignore` 恰三值；脚本退出码恰 0/1/2。
- **I-04** 授权完备：`ignored` 路径仅在 E-6 四字段齐全且 `authority` 合法时得 `ignored-authorized`；自我授权永不放行。
- **I-05** 非 git 不假绿：非 git 上下文 `check-ignore` 输出 `non-git` 且 exit 2，`classify` exit 2 并显式声明；不得产生 `intended`/`ignored-authorized`。
- **I-06** 只报不除：`tracked-ignored` 只进入 E-8 findings；脚本不调用 `git rm --cached`、不删除、不写盘。
- **I-07** 不阻断无辜：E-4 之外的未跟踪未忽略文件只进 findings，不改变 exit 码；已忽略未跟踪 scratch 不构成候选。
- **I-08** 例外封闭：E-7 恰五项；增补走 owner 页修订。
- **I-09** 确定性：同输入两次运行的 stdout 逐字节一致；无网络、无随机、无时间戳字段（除输入携带的 `recorded_at` 外不生成时间）。
- **I-10** 范围闭合：比较单元 = plan 声明的产物类（Expected Artifact Set 四类 + 证据落点类）；证据落点类 = 本 spec 子树 `.specify/specs/125-gitignore-discipline/test-evidence/` 与 `.specify/specs/125-gitignore-discipline/notes/` 下的全部文件，加 spec 根 `.specify/specs/125-gitignore-discipline/coverage-baseline.txt`（C-23 路径族谓词）；变更集 ⊆ Expected Artifact Set ∪ 证据落点类 ⊆ 允许差异集；允许差异集 = `plan.md` § Expected Artifact Set 的 33 个具名成员 ∪ 证据落点类（机械复算）；`sync-mirrors.py` / `generate-instructions.sh` 依赖映射仅用于校验镜像/投影对子集，不用于推导其余成员；基线 = feature base `aaccec31d`；允许集之外逐字节一致、之内通过结构不变量；零新机制/服务/第二分类数据文件；既有 owner 正文零改写（仅指针加法）。

## 校验规则（V）

- **V-01** 候选路径非空、仓库根相对 POSIX、无 `..`/前导 `/`；违反 → exit 2。
- **V-02** `--stdin` 与位置参数互斥；同时给出或都缺 → exit 2。
- **V-03** `--intended` 与 `--intended-file` 可并用（并集）；`--intended-file` 必须为 UTF-8 JSON 字符串数组，读取失败或形态不符 → exit 2。
- **V-04** E-6 JSONL 每行必须为恰含四键的对象；字段校验失败不中止运行，该路径按无授权拒绝。
- **V-05** `authority` 的 `record:` 形态必须解析到仓库内存在的文件且裁定字面出现；`user:` 形态引文非空；其他形态非法。
- **V-06** `recorded_at` 必须匹配 ISO-8601 UTC 封闭正则。
- **V-07** 重复 `path` 的 E-6 记录全部判无效。
- **V-08** 结构断言：live/template 原则块存在且标题逐字；instructions 节存在且指针可解析；owner 页及镜像 byte-identical。
- **V-09** 既有 owner 边界：除 `artifact-commit-step.md` 一行指针外，既有 owner 页字节不变；守卫断言不削弱。
- **V-10** 钉值一致：TEMPLATE_COUNT=25 / LIVE_COUNT=26 / COMMAND_COUNT=18 / watchlist=12；live 版本 1.23.0；instructions 节 43/44；原则行 26/25。
- **V-11** 写作合规：新规范正文核心概念/关键流程双语呈现；`BLOCKING_RE` 零新增命中；不出现双语守卫的三个专有字面量。
- **V-12** 自托管闭环：mirror `--check` 对触碰镜像无新增漂移；`generate-instructions.sh` 使 live 带新节；fresh init fixture 收到原则/流程/owner 页/`.specify/.gitignore`。
