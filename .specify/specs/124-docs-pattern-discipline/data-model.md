# Data Model: 124-docs-pattern-discipline — R1/R2 的逻辑模型

**Feature**: `124-docs-pattern-discipline` → Feature 124 Documentation Pattern Discipline（文档模式化与索引纪律）
**Date**: 2026-12-11

本文件是 R1/R2 判别对象与守卫输入的**逻辑模型**：实体、字段、关系、不变量与校验规则。它是设计投影，不是运行时规则正文——**运行时 owner 仍是 `docs/concepts/documentation-model.md` § R1 / § R2**（FR-017）；本文件与规格同为设计来源（A-12）。模型中出现的具体路径/命令均为判定输入的形态说明，不构成事实的第二 owner。**SC-006 计数口径（analyze 回环 2 修复，2026-12-11）**：本文件不主张例外集成员身份（requirements § 度量口径的例外集 (iv) 枚举不含本文件）；把本文件移出计数对象的是**句式**——通篇不写「正面把某命名面指派为全量机器可读索引 / 其唯一 owner」的句子（E-7 为纯指针表述），故例外集 (iv) 按封闭或开放读法，SC-006 的计数均不受本文件影响。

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
| `owner` | 路径 / `not-found` / `undecidable` | 问 1 的三值结果；后两者分别落 S2 / S3（均 MUST NOT 入文） |
| `drift_sensitive` | 布尔 | owner 变化时该单元是否过时（问 2 仅在问 1 = 找到时求值） |

由 FR-004 的**唯一三态判定表**判定（analyze 回环 2 修复：消除 owner=none 的双归属）：问 1（Owner question，按 OSOT 次序取三值：找到 / 不存在 / 无法判定；带日期的记录不是 owner）与问 2（Drift question）。**S1**（找到 ∧ 是）→ 具体事实，只可指针引用或携带 [[STR-001]] 指针的派生投影；**找到 ∧ 否** → 非具体事实（允许）；**S2**（不存在）→ MUST NOT 入文；**S3**（无法判定）→ MUST NOT 入文（保守，评审裁定后重判）。表体与复核程序归 requirements FR-004，本文件不复述。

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
| `target` | 相对链接 | 解析到存在的文档文件；目录链接 / 纯锚点 / 外部 URL 不产生到达边（C-13） |
| `attached_in_change` | 布尔 | 新增/移动文档 MUST 在同一次变更中挂接（FR-013） |

### E-7 Machine-Readable Index（单一机器可读索引）

索引面的逻辑视图：由 E-6 索引条目按索引链组合（根索引层 = 根入口与各区域索引节点的集合；根入口以分层导航经索引链覆盖全部 `docs/`）。该面的所有权裁决、`Documentation Map` 的角色边界与维护义务，**唯一规范表达**在 `docs/concepts/documentation-model.md` R2 节（按指针；分层口径读 requirements FR-015 / C-15）；本文件是投影，**不复述、不指派、不构成第二声明**。（analyze 回环 2 修复：删除原 `owner = …` 正面指派句——它属 SC-006 计数对象的 (β) 句式而本文件不在例外集枚举内；改为纯指针句后，无论例外集 (iv) 按封闭还是开放读法，计数均 = 1。）

### E-8 Frozen Baseline（冻结基线）

| 字段 | 类型 | 约束 |
|------|------|------|
| `section` | 封闭标题 | `[orphans]` / `[no-declaration]` / `[broken-links]`（语料）与镜像失败对（SC-007）/ 测试失败名（SC-010） |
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
- **I-02**：E-2 判定为 FR-004 三态判定表的函数（**S1** 具体事实（找到 ∧ 漂移=是）/ **S2** 不存在 / **S3** 无法判定）；问 2 仅在问 1 = 找到时求值；两独立复核者结论相同，不一致按 S3 处置（FR-004）。
- **I-03**：R1 与 R2 的规范正文计数 = 1，落点唯一（`docs/concepts/documentation-model.md`）（SC-001/SC-002）。
- **I-04**：E-5 两行都在前 40 非空行窗口内且值非空；不引入第三声明形式。
- **I-05**：变更集内文档的 E-6 可达性相对 E-8 名称级集合差为空（不新增孤儿；**方向 = `current − baseline`**——基线条目转合规属改善、不计回归）。
- **I-06**：受检文档的相对 markdown 链接全部解析到存在目标；断链由既有 broken-link 语义检出（锚点完整性不在此列）。
- **I-07**：所有基线比较为名称/集合级差且方向一律单向 `current − baseline`，条数相等不构成证据（FR-023）。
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
| V-08 | 夹具：不在索引链传递闭包 R 内的文档（C-13 源集与孤儿谓词）→ 孤儿红 | orphan | 红 |
| V-09 | 变更集文档与 E-8 孤儿基线做名称级差（方向 `current − baseline`）→ 空 | orphan | 绿 |
| V-10 | 夹具：指向不存在文件的相对链接 → `broken-link` | link | 红 |
| V-11 | 变更集文档的相对链接全部可解析 | link | 绿 |
| V-12 | owner 页 R1 节含两问、恰四项边界、无 owner 句；R2 节含单一索引裁决句与 Map 角色句 | owner-landmark | 绿/红 |

（V 编号连续到 12；表中每一行对应 FR-020 五面中的恰一面。）
