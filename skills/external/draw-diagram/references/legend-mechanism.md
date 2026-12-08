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

以下是通用图类的声明片段，「可选关系」不是架构图所有虚线的默认含义。架构图的完整框/边映射见下一节。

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

## 架构图虚实的源文件验收

仅对采用自定义记号的架构图启用 `encoding_plan.stroke_axis`。它管全图的**框和边**，不是边的局部样式。先用素材确定各对象属于哪一类；不能把「框＝确定性、边＝调用方式」包装成同一个维度。标准 UML（含用原生记号绘制的组件/部署图）、时序、ER 等沿用各自规范；不要按引擎名或 `diagram_class` 批量启用。

**单一线型**：`stroke_axis: {mode: uniform, style: solid}` 即可，`lines` 为空；也允许统一为 `dashed`。每个有描边的语义对象都须与所选线型相同，无须虚线或额外线型图例。若有无框文字，加 `no_stroke: {说明文字ID: 无框注释}`。

**用虚实分类**：在原有语义模型中放入下列计划片段。`p/a/b` 是已有 zone/element ID，`r` 是 relation ID，`k1/k2` 是图内专用样张；实际输入是 JSON。

```yaml
encoding_plan:
  stroke_axis: {mode: semantic, dimension: 采纳状态, no_stroke: {note: 无框说明文字}}
  lines:
    - {id: adopted, style: solid, meaning: 已采用, targets: [p, a]}
    - {id: candidate, style: dashed, meaning: 候选, targets: [b, r]}
legend_plan:
  required: true
  entries:
    - {encoding_id: adopted, label: 已采用, sample_cell: k1}
    - {encoding_id: candidate, label: 候选, sample_cell: k2}
```

- 一种线型、一个共同含义、一组目标，不接受 `scope` 或按边/框另写映射。`lines` 只列实际使用的类别。样张的原生描边和纯文本 `value` 必须分别等于声明的 `style`、`meaning`。两种载体可有对应读法，但它们是否真的回答同一个业务问题，须对照素材人工确认。
- **双向覆盖**：源中每个 vertex/edge 必须是模型中的对象、图例样张，或逐 ID 说明原因的 `no_stroke` 顶点；反向检查每个声明 ID 都存在且载体正确。技术框、容器、分区不豁免。非语义对象（文字、组、图例外框等）一律规范成显式 `strokeColor=none`；不得把实际有描边的辅助框记成「例外」，也不得隐藏业务边。图例样张是编码示范，不是业务目标。
- **结构角色不是线型类别**：新 drawio 显式标 `architectureRole`，包括实线分区和独立说明区（外框 `zone`、说明项 `annotation`）。它不改变外观，不豁免有描边对象，也不代替无描边声明或图例样张。角色优先和旧图回退见 [visual-layering.md](./visual-layering.md#drawio-用结构角色识别分区不用描边识别)。
- **回读口径**：`dashed=1` 为虚，`0` 或默认缺省为实；只有 `dashPattern` 不算开虚线。`strokeColor=none` 表示没有描边，不是第三类；颜色和粗细不用于推断业务含义。关系标签不参与归类。调用方提供的语义模型和计划须来自素材，不得从待验 XML 的虚实反抄期望值。

```bash
python3 scripts/check-visual-encoding.py check --semantics sds.json --drawio actual.drawio --output new-report.json
```

支持单页未压缩的 drawio（普通 `mxCell`、内联样式）。内嵌线型图例按上述 `sample_cell` 校验；若用外置图例，去掉 `sample_cell`，用既有 `render` 子命令生成 `legend.svg`，检查时另传 `--legend-svg legend.svg`，按生成内容核对。复杂样式、其他外置图例和其他引擎需人工回读实际源与导出图，不把仅计划校验的退出 0 当作通过。退出 0 且报告 `ok: true`、`stroke_readback: verified` 才表示 drawio 源文件核对通过；1＝计划/源不符或源不支持，2＝用法/IO 错。未传源的计划检查不提供此证明。导出后还需人工核对裁切、图例可见性及自由文本是否另作矛盾解释。

回归方法：固定源自业务资料的语义计划，单独翻转一个框、一条边或一个图例样张的虚实；三者均须按 cell ID 报错。同一计划不能因改了分区外观而改变成员归属。没有分类需求的统一实线图应通过。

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
