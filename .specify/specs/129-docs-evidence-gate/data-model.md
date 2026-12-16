# Data Model: 129-docs-evidence-gate — 文档证据门禁的逻辑模型

**Feature**: 129-docs-evidence-gate → Feature 129 Docs Evidence Gate（文档证据门禁）
**Date**: 2026-12-16

本文件是证据面判定与 validate 基线机制的对象与输入的**逻辑模型**：实体、字段、关系、不变量与校验规则。
它是设计投影，不是运行时规则正文——规则语义 owner 是 `shared/workflow/expression-gates.md`（§ 证据分级与 as-of），
evidence 面行为事实 owner 是 `scripts/python/doc-consistency-check.py`，validate 与基线存储形态 owner 是
`skills/external/create-docs/scripts/docs-utils.py` 及其 `references/engine-invocations.md` § Validate（宪法 VIII）。

## 实体

### E-1 Annotated Assertion Line（带标注断言行）

| 字段 | 类型 | 约束 |
|------|------|------|
| `raw` | 字符串 | 原始行全文（含行内代码） |
| `prose_view` | 字符串 | 与 `raw` 等长的掩码视图：每个闭合行内代码 span 替换为等长空格 |
| `marker` | 枚举 | 散文视图中最早出现的 `证据：` 或 `证据:`；两者都不在散文中 → 该行不是带标注断言行 |
| `grade` | 枚举 | 标记后在原始行上的首个 token，封闭三值 `实测` / `推断` / `引用` |
| `as_of` | 日期串 | 原始行上的 `as-of YYYY-MM-DD` |
| `source` | 字符串 | 原始行上的 `source: <文本>`，必填非空；行内代码值原样保留 |

### E-2 Inline Code Span & Prose View（行内代码 span 与散文视图）

| 字段 | 类型 | 约束 |
|------|------|------|
| `span` | 区间 | 起点 N 个连续反引号（N ≥ 1），止于其后第一个恰为 N 个连续反引号的串 |
| `masked` | 布尔 | 闭合 span 连同反引号被替换为等长空格（偏移不变）；未闭合反引号串保持字面 |
| `fence` | 布尔 | 围栏代码块（``` / ~~~）由 `iter_lines` 整段跳过，不进入行扫描 |

### E-3 Evidence Baseline（as-of 基线）

| 字段 | 类型 | 约束 |
|------|------|------|
| `kind` | 枚举 | `tracked-content-date`（存在提交历史时的最近内容提交日期）或 `head-date`（无提交历史路径的 `HEAD` 提交日期） |
| `date` | 日期串 | `YYYY-MM-DD`，与 tracked 文件的 `%cs` 同钟；MUST NOT 取文件系统 mtime |
| `source_path` | 字符串 | 受检路径的 git 仓库根相对路径（由 `rev-parse --show-toplevel` 推导） |
| `unavailable_reason` | 字符串或空 | 非 git / unborn HEAD / git 不可用时的显式降级原因（非空则记 `not-evaluated`） |

### E-4 Pointer-aware Token Split（指针感知 token 切分）

| 字段 | 类型 | 约束 |
|------|------|------|
| `pointer_tokens` | 序列 | Markdown 链接/图片目标、URL、含 `/` 且至少一段含 ASCII 字母的路径引用 token（可带 `#anchor`、前导 `./`/`../`）；保持出现顺序 |
| `content_tokens` | 序列 | 移除指针 token 后按 token 正则切分（ASCII 词、CJK 连续段、`->`、单字符标点），并丢弃封闭框架词与封闭指针框架标点；空白不构成 token |
| `frame_words` | 封闭集 | ASCII 不分大小写：`owner` / `pointer` / `see` / `reference` / `ref` / `path`；CJK 精确：`指针` / `路径` / `路径引用` / `见` / `链接` |
| `frame_punct` | 封闭集 | 反引号 `` ` ``、`:`、`：`、`→`、`->` |

### E-5 Commit Classification（提交分类）

| 字段 | 类型 | 约束 |
|------|------|------|
| `commit` | 标识 | 该文件历史中的一个提交（新→旧）；判定相对首父 `C^1` 的旧/新全文 |
| `verdict` | 枚举 | `content` 或 `pointer-only` |
| `rule` | 判据 | `pointer-only` 当且仅当旧/新 `content_tokens` 逐项相等且 `pointer_tokens` 序列确有变化 |
| `conservative_cases` | 封闭集 | 首提交（无首父）、父版本缺失或 blob 不可读、`old == new`、混合改动、仅空白/标点改动 → `content`；不读提交信息措辞 |

### E-6 Validate Baseline Store（validate 基线存储）

| 字段 | 类型 | 约束 |
|------|------|------|
| `path` | 路径 | 缺省 `<root>/docs/.speckit/validate-baseline.json`；单一声明文件 |
| `entries` | 数组 | 顶层唯一键；每条为 E-7；规范序列化 `indent=2`、`ensure_ascii=False`、尾随换行 |
| `schema_closed` | 布尔 | 顶层仅 `entries`；条目恰含四键；任何缺失/多余/类型错误或 `kind`/`path`/`detail` 空串 → 输入错误退出 2（`note` 允许空串） |

### E-7 Baseline Entry & Violation Identity（基线条目与违规身份）

| 字段 | 类型 | 约束 |
|------|------|------|
| `kind` | 非空字符串 | 违规类别（如 `broken-link`、`note-frontmatter`、`reserved-name-misuse`） |
| `path` | 非空字符串 | 违规所在路径（与 validate 违规元素的 `path` 逐字相同） |
| `detail` | 非空字符串 | 违规详情（与 validate 违规元素的 `detail` 逐字相同）；身份匹配无归一化 |
| `note` | 字符串 | 记录说明/依据，可为空串；更新时留存条目原样保留 |
| `identity` | 三元组 | `(kind, path, detail)`，精确多重集一对一吸收 |

### E-8 Validate Classification Reading（validate 基线分类读数）

| 字段 | 类型 | 约束 |
|------|------|------|
| `violations` | 数组 | 既有全量违规列表（缺省语义不变，元素 `kind`/`path`/`detail`） |
| `baseline.path` | 字符串 | 基线文件显示路径（根内相对 POSIX，否则绝对 POSIX） |
| `baseline.known` | 数组 | 被基线吸收的违规元素，保持 `violations` 顺序 |
| `baseline.new` | 数组 | 未匹配的新增违规，保持 `violations` 顺序 |
| `baseline.stale` | 数组 | 未被匹配的基线条目（含 `note`），保持文件顺序 |
| `baseline.counts` | 对象 | 整数键 `violations` / `known` / `new` / `stale` |
| `exit` | 整数 | 带基线：`new` 非空 → 1，`new` 为空 → 0；缺省行为不变；畸形基线 → 2 |

### E-9 Update-Baseline Lifecycle Reading（基线更新生命周期读数）

| 字段 | 类型 | 约束 |
|------|------|------|
| `added` | 数组 | 新增或超额条目的完整 E-7 对象；`note` 取 `--note` 或 `""` |
| `removed` | 数组 | 被吸收且已无对应违规的旧条目完整对象（含旧 `note`），显式列出 |
| `retained` | 数组 | 留存旧条目完整对象（`note` 原样保留），按 C-14 确定性写出顺序 |
| `path` | 字符串 | 写出基线文件的显示路径（同 E-8） |

### E-10 Gate-then-commit Reading Set（写入→门禁→提交读数）

| 字段 | 类型 | 约束 |
|------|------|------|
| `order` | 序列 | 写入/编辑（工作树）→ 门禁（工作树内容，不要求先提交）→ 提交 → 提交后复跑同一命令（`requirements.md` FR-012 Q4 称「读数三元组」，对应下列四项） |
| `exit_code` | 整数 | 四项读数之一：提交前与提交后一致 |
| `face_status` | 枚举 | 四项读数之一：`evidence` 面 `pass` / `fail` / `not-evaluated` 一致 |
| `finding_set` | 集合 | 四项读数之一：finding `(rule, path, line)` 集一致 |
| `degradation_set` | 集合 | 四项读数之一：degradation `(status, path, line, reason)` 集一致 |
| `same_day` | 布尔 | 「同日」= 新内容提交 `%cs` 与提交前 as-of 基线同日（untracked：与 `HEAD` 提交日期同日；tracked 内容改动：与该文件最近内容提交 `%cs` 同日；基线未推进）→ 提交前后四项读数不翻转；跨日（基线推进到新提交 `%cs`）按既有 as-of 语义：`as-of` 早于新基线 → `as-of-stale`（两基线之间的 `as-of` 允许翻转） |

### E-11 Mirror Projection Pair（源/镜像投影对子）

| 字段 | 类型 | 约束 |
|------|------|------|
| `source` | 路径 | 框架源（本线四份：引擎两份、owner 一份、技能引用文档一份） |
| `mirror` | 路径 | `.specify/` 运行时投影（`scripts` strict、`skills/external` 扁平、`shared` 同构） |
| `generator` | 命令 | `python3 scripts/python/sync-mirrors.py --write`；不得手改 |
| `parity` | 判据 | `--check` 零新增漂移；源/镜像 byte-identical；双形态运行同一 fixture 输出一致 |

## 不变量（Invariants）

| ID | 不变量 |
|----|--------|
| I-01 | 标记判定只在 E-2 的散文视图上进行；`parse_annotation` 的字段读取从散文视图标记偏移起在原始行上进行（偏移保持） |
| I-02 | 五条 evidence 规则名、等级封闭三值、`as-of` 形态、`source:` 必填语义不变；围栏代码块仍整段跳过 |
| I-03 | 基线日期只来自 git（内容提交 `%cs` 或 `HEAD` `%cs`）；mtime 永不参与 |
| I-04 | 非 git、unborn HEAD、git 不可用均显式 `not-evaluated`，绝不伪造 `pass`；`--allow-degraded` 是唯一放宽 |
| I-05 | pointer-only 判定是旧/新全文 token 归一的确定性函数；不读提交信息；保守条款不可被绕过 |
| I-06 | validate 基线缺省不加载、validate 只读、基线只能经 `update-baseline` 写入 |
| I-07 | 身份键精确多重集一对一匹配；身份变化视为新增；陈旧条目在读取与更新两侧均可见 |
| I-08 | 畸形/不可读基线是输入错误（退出 2），绝不当作空基线通过 |
| I-09 | 四条规则句定义点计数 = 1（`shared/workflow/expression-gates.md`）；docs-utils 侧只按路径指针引用基线形态 |
| I-10 | 触达源与镜像 byte-identical；`--check` 零新增漂移；两份引擎的既有 CLI/JSON 契约不变 |

## 校验规则（Validation Rules）

| ID | 规则 |
|----|------|
| V-01 | 行内代码 span 为单反引号或多反引号闭合串；未闭合反引号串不掩码 |
| V-02 | 散文视图含标记且缺 as-of / 等级非法 / 缺 source → 既有对应 finding，不因掩码丢失 |
| V-03 | 一个行内代码 span 早于散文标记出现时，标记偏移仍指向散文标记（取散文视图最早出现） |
| V-04 | `git log --format=%H%x00%cs -- <path>` 空输出且 `HEAD` 存在 → `HEAD` 日期；`HEAD` 不存在 → `not-evaluated` |
| V-05 | 提交序列中每个提交须能被分类；首个内容提交即基线；根提交/新增文件天然为内容提交 |
| V-06 | 路径含空格/非 ASCII 时 git 调用使用 argv 列表与 `--`，不得分词误判 |
| V-07 | 基线文件顶层/条目 schema 闭合校验：缺失、多键、`kind`/`path`/`detail` 空串、错误类型 → exit 2 + stderr 错误、无成功 JSON（`note` 允许空串，与 E-7/E-9/V-10 一致） |
| V-08 | 违规与基线条目按 `(kind, path, detail)` 计数归一：`known = min(v, b)`；`new = v - known`；`stale = b - known` |
| V-09 | 带基线退出码：`new` 非空 1 / 空 0；无基线：`violations` 非空 1 / 空 0 |
| V-10 | `update-baseline` 缺省路径 `<root>/docs/.speckit/validate-baseline.json`；保留留存条目 `note`；新增条目 `note` = `--note` 或 `""`；幂等 |
| V-11 | `--baseline` 仅被 validate / update-baseline 消费；`--note` 仅被 update-baseline 消费；其他动作传入 → exit 2 |
| V-12 | 新旗标 `--baseline`、`--note` 与新动作 `update-baseline` 进入声明选项词表与 `--help`；未知选项（含 `--` 后）非零退出 |
| V-13 | 算子表 `G-plan-structure` / `G-implement-structure` 命令中的每个 `--flag` 都在 `docs-utils.py --help` 中出现 |
| V-14 | 四条规则句检索计数为 1；validate schema/旗标检索只命中 docs-utils 侧；镜像对子 `cmp` 一致 |
