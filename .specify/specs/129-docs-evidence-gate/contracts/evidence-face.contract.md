# Contract: evidence 面判定机制（evidence-face）

**Feature**: 129-docs-evidence-gate → Feature 129 Docs Evidence Gate（文档证据门禁）
**FR 覆盖**: FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-015, FR-018, FR-019
**载体**: `scripts/python/doc-consistency-check.py`（镜像 `.specify/scripts/python/doc-consistency-check.py`）；设计来源契约，不是第二 owner（行为事实 owner 是脚本代码，规则语义 owner 是 `shared/workflow/expression-gates.md` § 证据分级与 as-of）

本契约固定 `evidence` 面的机械判定：注解行散文视图、as-of 基线解析、pointer-only 提交判据，以及必须保持不变的既有接口与边界。
所有输出与退出码 MUST 由程序给出，MUST NOT 由模型判断。

## 条款

- **C-01** (prose view before marker detection): `evidence` 面 MUST 在剥离行内代码后的散文视图上判定一行是否为带标注的断言行。行内代码 span 按 CommonMark 反引号串规则识别——一段开始的 N 个连续反引号（N ≥ 1）止于其后第一个**恰为 N 个**连续反引号的串；每个闭合 span 连同其反引号被替换为等长空格（偏移保持不变），未闭合的反引号串保持字面。围栏代码块（``` / ~~~）继续按 `iter_lines` 既有规则整段跳过、不改。仅当 `证据：` 或 `证据:` 出现在散文视图中（行内代码之外）时，该行才被视为带标注的断言行并进入既有五条证据规则；标记只出现于行内代码 span 的行 MUST NOT 产生任何 evidence finding，`evidence` 面判 `pass`、退出 0。(FR-002; SC-001)
- **C-02** (annotation field preservation): 标记位置 MUST 取自散文视图（在 `证据：` 与 `证据:` 两种标记中取散文视图内最早出现的那个字符偏移）；grade / `as-of` / `source` 的解析 MUST 在原始行上从该偏移之后开始，从而保留合法标注字段中的行内代码（例如 `source: \`pytest -q\` exit 0` 的 `source` 值被正确解析、不产生 `source-missing`）。既有五条规则名（`grade-asof-unpaired` / `grade-invalid` / `as-of-malformed` / `as-of-stale` / `source-missing`）、等级封闭三值（实测 / 推断 / 引用）、`as-of YYYY-MM-DD` 形态与 `source:` 必填语义 MUST 保持不变（注记语法除标记判定外不变）。(FR-002, FR-003, FR-015; SC-001, SC-006)
- **C-03** (tracked baseline walks content commits): 对存在提交历史的受检路径，`as-of` 基线 MUST 是**该文件最近一次内容提交**的 `%cs` 提交日期；实现 MUST 以 `git -C <path 父目录> -c core.quotepath=off log --format=%H%x00%cs -- <name>` 取该路径提交序列（新→旧），按 C-05 对每个提交相对其首父的该文件旧/新全文做分类，跳过 pointer-only 提交并返回首个内容提交的 `%cs` 日期。路径含空格或非 ASCII 字符时，git 查询 MUST 使用 argv 列表与 `--` 分隔符，不得做 shell 分词；`git show <rev>:<repo-rel-path>` 的仓库根相对路径 MUST 由 `git rev-parse --show-toplevel` 与路径解析差推导。该返回日期即该路径提交前的 as-of 基线；一次内容提交把基线推进到该提交自身的 `%cs`（提交前后同日/跨日的读数一致判据见 C-04 与 C-19）。(FR-006, FR-007; SC-003)
- **C-04** (untracked / non-git baseline boundaries): 当 C-03 的 `git log … -- <path>` 返回码为 0 且输出为空（untracked、已 `git add` 未提交、或被忽略但经 `--path` 显式指定的 git 工作树内路径），`as-of` 基线 MUST 取 `git -C <path 父目录> log -1 --format=%cs HEAD` 的 `HEAD` 提交日期（与 tracked 文件 `%cs` 同钟）；文件系统 mtime MUST NOT 被用作基线。该文件 `as-of` 早于基线时 MUST 报告 `as-of-stale`。仓库无任何提交（unborn `HEAD`）、位于 git 工作树之外或 git 不可用时，MUST 保持既有 `not-evaluated` 降级（退出 1，绝不算通过；`--allow-degraded` 是唯一显式放宽）。同一工作树内容的提交前后读数一致判据（日轴参照物 = 提交的 `%cs` 提交日期与 as-of 基线的比较）：**同日** = 新内容提交的 `%cs` 与提交前 as-of 基线同日（untracked 即与 `HEAD` 提交日期同日；tracked 内容改动即与该文件最近内容提交 `%cs` 同日；等价于基线未推进）——此时提交前（基线 = `HEAD` 日期）与提交后（基线 = 该提交 `%cs` = 同一日期）的四项读数（退出码、face 状态、finding 集、degradation 集）MUST 一致、不因提交动作翻转；**跨日**（新提交 `%cs` 与提交前基线不同日）时基线推进到新提交 `%cs`，按既有 as-of 语义以新基线重判：`as-of` 早于新基线 MUST 报 `as-of-stale`（`as-of` 落在两基线之间、常规推进方向即 `[旧基线日, 新提交日)` 时，由提交前新鲜翻转为提交后 `as-of-stale` 属允许且确定性的翻转）；仅当 `as-of` 位于两基线的同一侧（`as-of < min(旧基线日, 新提交日)` 两边皆 stale，或 `as-of ≥ max(旧基线日, 新提交日)` 两边皆新鲜）时提交前后读数仍一致。pointer-only 提交不推进基线、跨日亦不翻转（C-05）。(FR-004, FR-005; SC-002, SC-005)
- **C-05** (pointer-only commit mechanical criterion): 对某提交 C 与其首父（`C^1`）的该文件旧/新全文，判定 MUST 为确定性 token 归一比较，不读提交信息措辞、不依赖人工标注：
  - **指针 token 提取**：Markdown 链接/图片目标（`[label](target)` / `![alt](target)` 的 target 部分，标签文本仍按散文 token 参与内容比较）、URL（`http://` / `https://` / `ftp://` / `mailto:` 开头）、路径引用 token（含 `/` 的空白分隔 token 核心，可带 `#anchor` 与前导 `./` / `../`，且至少一个路径段含 ASCII 字母——纯数字段形态如日期 `2026/10/24` 不算路径 token）。指针 token 依出现顺序收集为序列。
  - **剩余内容 token**：从文本移除指针 token 后按确定性正则切分为 token（ASCII 词含内部 `-` / `_` / `'`、CJK 连续段、`->`、其余非空白单字符标点），并丢弃封闭的指针框架词（ASCII 不分大小写：`owner` / `pointer` / `see` / `reference` / `ref` / `path`；CJK 精确：`指针` / `路径` / `路径引用` / `见` / `链接`）与封闭的指针框架标点（反引号 `` ` ``、`:`、`：`、`→`、`->`）；空白不构成 token。
  - **分类**：`pointer-only` 当且仅当旧/新内容 token 序列逐项相等 **且** 指针 token 序列确有变化（两者不等）；否则为内容变更提交。
  - **保守条款**：文件首次提交（无首父）、文件在首父中不存在或任一 blob 不可读、`old == new`、指针与内容同时改动的混合提交、仅空白或标点改动的提交，均 MUST 按内容变更提交处理。基线 MUST 取该文件最近一次非 pointer-only 提交的 `%cs` 日期；一次 pointer-only 提交 MUST NOT 使既有完整标注被判 `as-of-stale`；一次内容变更提交 MUST 仍推进基线到该提交的 `%cs`（早于新基线的 `as-of` 仍报 `as-of-stale`）；同日/跨日的读数一致判据与日轴参照物见 C-04 与 C-19（同日 = 新提交 `%cs` 与提交前基线同日；跨日推进时两基线之间的 `as-of` 翻转属允许）。(FR-006, FR-007; SC-003)
- **C-06** (command & JSON contract unchanged): `doc-consistency-check.py` 的 CLI 合约 MUST 保持：`--action verify|structure`、四面（`reader` / `evidence` / `duplicate` / `count`）、verify JSON 字段（`action` / `checked_at` / `scope` / `faces` / `findings` / `count_check` / `degradations`）、五条 evidence 规则名与退出码语义 0/1/2；`-h` / `--help` 零副作用、`--version` 单行身份、未声明选项（含 `--` 之后）非零退出。本线 MUST NOT 为该脚本新增 CLI 旗标；除 `--json-out` 外 MUST 保持只读。(FR-015, FR-018; SC-006)
- **C-07** (degradation record shape): `not-evaluated` 降级记录 MUST 保持既有字段集 `face` / `status` / `path` / `line` / `reason`，`reason` 为非空字符串并点名原因（如 `not a git working tree or unreadable history: …`、`no HEAD commit date for <name> …`）；既有非 git 降级断言 MUST NOT 被削弱。(FR-005, FR-018; SC-002)
- **C-08** (value-domain boundaries preserved): `shared/workflow/evidence-step.md` 的七态、`shared/guidelines/single-run-evidence.md` 的取值域、`doc-consistency-check.py --action structure` 的 `structure-baseline.txt` 机制、六面封闭集与算子 id MUST NOT 被重定义、合并或放宽；本线 MUST NOT 批量重写既有文档的证据标注。(FR-015, FR-019; SC-010)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-01 / C-02 | FR-002, FR-003, FR-015 | 行内代码标记（单/多反引号）→ 0 finding / pass；散文标记五规则照常；带反引号 source 仍解析 |
| C-03 / C-05 | FR-006, FR-007 | 提交序列内容→pointer-only→内容：第三条触发 `as-of-stale`，第二条不触发 |
| C-04 | FR-004, FR-005 | untracked 新鲜 pass / 过期 stale / 非 git 与 unborn → `not-evaluated`；同日提交前后读数一致（跨日按既有 as-of 语义） |
| C-06 / C-07 | FR-015, FR-018 | CLI 契约守卫 + 既有 JSON/规则名断言通过（不削弱） |
| C-08 | FR-015, FR-019 | 既有值域与结构基线机制不变；零新机制 |
