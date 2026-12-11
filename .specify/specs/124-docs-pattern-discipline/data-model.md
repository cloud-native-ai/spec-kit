# Data Model: 124-docs-pattern-discipline — R1/R2 的逻辑模型

**Feature**: `124-docs-pattern-discipline` → Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律）
**Date**: 2026-12-11

本文件是 R1/R2 判别对象与守卫输入的**逻辑模型**：实体、字段、关系、不变量与校验规则。它是设计投影，不是运行时规则正文——**运行时 owner 仍是 `docs/concepts/documentation-model.md` § R1 / § R2**（FR-017）；本文件与规格同为设计来源（A-12、SC 度量口径例外 (iv)）。模型中出现的具体路径/命令均为判定输入的形态说明，不构成事实的第二 owner。

## 实体

### E-1 Design Pattern（设计模式）

| 字段 | 类型 | 约束 |
|------|------|------|
| `kind` | 封闭域 | `problem` / `approach` / `applicability` / `tradeoff` / `boundary` / `when-not` / `concept` / `navigation` |
| `text` | 文本单元 | 作者自有的论述；无 owner 漂移问题 |

文档的正当内容单元（FR-003）。E-1 单元不要求任何指针。

### E-2 Concrete Fact（具体事实）

| 字段 | 类型 | 约束 |
|------|------|------|
| `fact_class` | 封闭域 | `enumeration` / `count` / `threshold` / `literal` / `version` / `manifest` / `schema` |
| `owner` | 路径或 `none` | 唯一可指认的 owner；`none` 表示指认不出 |
| `drift_sensitive` | 布尔 | owner 变化时该单元是否过时 |

由 FR-004 两问判定：owner 问（唯一可指认 owner 是否存在）+ 漂移问（owner 变化时文本是否过时）。两问皆真 → 具体事实；`owner=none` → 不得入文；任一为假 → 非具体事实（允许）。

### E-3 Source Pointer Line（指针行，[[STR-001]]）

| 字段 | 类型 | 约束 |
|------|------|------|
| `marker` | 字面量 | `Source:`（STR-001），行首（允许 `>` 引用前缀） |
| `path` | 反引号路径 | 恰一个；仓库根相对；MUST 按仓库根解析存在 |
| `anchor` | 可选 `#<anchor>` | SHOULD 指向稳定标题（不宣称机械保证，A-07） |
| `note` | 自由文本 | 非规范内容，可省略 |
| `placement` | 封闭域 | 表格 → 表正前或正后一行；段落/枚举 → 同段末尾；MUST NOT 为表格单元格 |

行文法：单行、恰一个 owner 引用；多 owner → 多行 `Source:`。一行中出现两个反引号路径或路径不可解析 → 违规。

### E-4 Derived Projection（派生投影）

为可读性展示的 E-2 派生表/枚举。字段：`block`（表格或枚举块）+ 相邻的 `source_lines: E-3[]`（≥1）。无相邻 E-3 → 违规（FR-005）。

### E-5 Readers/Purpose Declaration（读者/目的声明）

| 字段 | 类型 | 约束 |
|------|------|------|
| `readers_line` | 行 | `**Readers**:` + 非空值；位于前 40 非空行内 |
| `scenario_line` | 行 | `**Reading scenario**:` + 非空值；同窗口 |
| `window` | 常量 | 40 非空行（复用既有 reader 面基线，`doc-consistency-check.py` 的 `READER_WINDOW`） |

### E-6 Index Entry（索引条目）

| 字段 | 类型 | 约束 |
|------|------|------|
| `index_file` | 路径 | 根入口 `README.md` 或所属区域 `index.md` |
| `target` | 相对链接 | 解析到存在的文档文件（目录链接 ≠ 文件直达） |
| `attached_in_change` | 布尔 | 新增/移动文档 MUST 在同一次变更中挂接（FR-013） |

### E-7 Machine-Readable Index（单一机器可读索引）

`owner = docs root index layer`：根入口 `README.md` 导航（索引全部 `docs/`）+ 各区域 `index.md`；规则 owner = create-docs Desired-State Baseline（按指针）；维护者 = `/speckit.docs` reconcile。`Documentation Map` 角色 = 环境级关键文档指针表，**不是**第二份全量索引。

### E-8 Frozen Baseline（冻结基线）

| 字段 | 类型 | 约束 |
|------|------|------|
| `section` | 封闭标题 | `[orphans]` / `[no-declaration]` / `[broken-links]`（语料）与镜像/测试失败名（SC-007） |
| `entries` | 路径/名称列表 | 名称级、每行一项；比较为集合差 |
| `captured_at` | 日期 | 编辑前一次性采集 |

### E-9 Guard Finding（守卫判定）

| 字段 | 类型 | 约束 |
|------|------|------|
| `face` | 封闭域 | `link` / `orphan` / `declaration` / `source-pointer` / `owner-landmark` |
| `subject` | 路径 + 行或单元 | 被判定对象 |
| `verdict` | 布尔 | 红/绿；断言只判文档结构与集合，不判运行时行为（FR-020） |

## 关系

```text
E-4 Derived Projection --(≥1, adjacent)--> E-3 Source Pointer Line
E-3 --(resolves to)--> E-2.owner (仓库内路径)
E-1 --(judged by)--> E-2 (无 owner 的 E-2 不得入文)
E-6 --(reaches)--> 文档文件（E-6.index_file ⊆ {README.md} ∪ {区域 index.md}）
E-7 --(composed of)--> E-6*
E-8 --(compared against, set-difference)--> 当前语料读数（E-6 孤儿 / E-5 缺失 / 断链）
E-9 --(derived from)--> E-2/E-3/E-4/E-5/E-6 + E-8
```

## 不变量（I-01…I-08）

- **I-01**：E-3 行恰含一个字面量标记、恰一个反引号仓库根相对路径（可选锚点）；表格单元格不是 E-3 的合法位置。
- **I-02**：E-2 判定为三态函数（具体事实-有 owner / 无 owner / 非具体事实），两问输出与预期一致；两独立复核者结论相同（FR-004）。
- **I-03**：R1 与 R2 的规范正文计数 = 1，落点唯一（`docs/concepts/documentation-model.md`）（SC-001/SC-002）。
- **I-04**：E-5 两行都在前 40 非空行窗口内且值非空；不引入第三声明形式。
- **I-05**：变更集内文档的 E-6 可达性相对 E-8 名称级集合差为空（不新增孤儿）。
- **I-06**：受检文档的相对 markdown 链接全部解析到存在目标；断链由既有 broken-link 语义检出（锚点完整性不在此列）。
- **I-07**：所有基线比较为名称/集合级差，条数相等不构成证据（FR-023）。
- **I-08**：镜像/副本与源逐字节一致（镜像）或再生成零漂移（副本）；编辑只落框架源。

## 校验规则（V-01…V-12，映射守卫五面）

| ID | 规则 | 面（FR-020） | 反例/正例 |
|----|------|--------------|-----------|
| V-01 | 夹具：与 owner 文本共享 ≥40 字符归一化行的单元且无相邻 E-3 → 红 | source-pointer | 红 |
| V-02 | 同一单元带命名该 owner 的相邻 E-3 → 绿 | source-pointer | 绿 |
| V-03 | 纯模式段落（无 owner 近拷贝）→ 绿 | source-pointer | 绿 |
| V-04 | E-3 路径不可解析 → 红 | source-pointer | 红 |
| V-05 | 变更集文档的 E-3 路径全部可解析 | source-pointer | 绿 |
| V-06 | 夹具：无 E-5 的文档 → `reader-declaration-missing` | declaration | 红 |
| V-07 | 变更集文档在 reader 面零 finding | declaration | 绿 |
| V-08 | 夹具：不被根入口/区域 index 直达的文档 → 孤儿红 | orphan | 红 |
| V-09 | 变更集文档与 E-8 孤儿基线做名称级差 → 空 | orphan | 绿 |
| V-10 | 夹具：指向不存在文件的相对链接 → `broken-link` | link | 红 |
| V-11 | 变更集文档的相对链接全部可解析 | link | 绿 |
| V-12 | owner 页 R1 节含两问、恰四项边界、无 owner 句；R2 节含单一索引裁决句与 Map 角色句 | owner-landmark | 绿/红 |

（V 编号连续到 12；表中每一行对应 FR-020 五面中的恰一面。）
