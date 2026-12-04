# 标准图例机制（六引擎统一）

颜色、线型、形状等视觉编码若承载业务含义，必须由同一份 `encoding_plan` 声明，并由 `legend_plan` 在图内说明。图例不是 HTML 正文的事后解释，也不允许凭空给原图颜色补业务含义。

## 颜色维度

基础 RGB 语义色板固定为：

| palette | RGB | 示例含义（仅示例，实际含义必须来自输入/用户） |
|---|---|---|
| red | `#D93025` | 写入 |
| blue | `#1A73E8` | 读取 |
| green | `#188038` | 同步 |
| orange | `#F9AB00` | 异步/注意 |
| purple | `#9334E6` | 管理面 |

- **最多 5 个语义色**；一种颜色只表达一个含义，一个含义只用一个颜色。黑/白/灰用于结构与正文，不再承载第六种业务分类。
- “红=写、蓝=读”只是可用示例，不是默认推断；源图只有颜色而没有含义时，保留颜色但不杜撰图例。
- 需要更多类别时合并类别或拆图，不增加相近色。

## 统一声明

```yaml
encoding_plan:
  colors:
    - { id: write, palette: red, meaning: 写入, targets: [relation-id] }
    - { id: read, palette: blue, meaning: 读取, targets: [relation-id] }
  lines:
    - { id: optional, style: dashed, meaning: 可选关系, targets: [relation-id] }
  shapes:
    - { id: external, shape: rounded, meaning: 外部系统, targets: [element-id] }
legend_plan:
  required: true
  title: 图例
  placement: top-right
  entries:
    - { encoding_id: write, label: 写入 }
    - { encoding_id: read, label: 读取 }
    - { encoding_id: optional, label: 可选关系 }
    - { encoding_id: external, label: 外部系统 }
```

每个 encoding id 必须在图例中**恰好出现一次**；图例也不能有声明之外的条目。`targets` 让图例能回查到实际图元，避免图例与图两张皮。

## 六引擎兑现方式

| 引擎 | 首选 | 不支持内嵌时的统一兜底 |
|---|---|---|
| drawio | 在画布内用 shape/edge/text cell 组成图例容器 | 同 figure 放 `legend.svg` |
| excalidraw | 场景内 shape/line/text 元素组成图例分组 | 同上 |
| d3js | SVG 内 `<g data-legend>` | 同上 |
| echarts | 原生 `legend` 表达系列；线型/形状用 `graphic` 补足 | 同上 |
| mermaid | 当前图类支持时用可见子图/注释节点表达 | 同上；源内保留 `legend_plan` 对应注释 |
| plantuml | `legend` 块或图内 note | 同上 |

兜底 SVG 必须和图表放在**同一个 `<figure>`** 中，而不是放到正文段落里。这样序列图、甘特图等不便内嵌图例的图类也有一致的可见说明。`legend.svg` 与 `legend_plan` 随源和导出图同盘交付。

## 生成与校验

```bash
S="scripts/check-visual-encoding.py"
python3 "$S" check --semantics <sds.json> --legend-svg <legend.svg> --output <new-report.json>
python3 "$S" render --semantics <sds.json> --output <new-legend.svg>
```

**说明层（图例+约束+注释）必须与业务图元全维隔离**：形状/填充/边框/字号/位置**全部**不同，且不得复用业务填充色、不得与业务图元同处分区。部分满足等于未满足。判据与校验见 [visual-layering.md §3](./visual-layering.md) + `scripts/check-legend-isolation.py`。

校验：语义色 ≤5、色板合法、一色一义、图例覆盖完整、SVG 非空。渲染器只画已声明条目，不推断含义。视觉验收还须实际检查图例未被裁切、未压住业务图元。
