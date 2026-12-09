# Logical Diagram Model（LDM）schema 与覆盖检查

> 前门与下层之间的交接契约：委派传 LDM + 目标/输出要求；验收按覆盖检查执行。

## Schema

```yaml
diagram_class: topology | uml-component | uml-deployment | uml-sequence | uml-class
               | flowchart | state | er | gantt | wbs | mindmap | dataviz | wireframe
               | ownership | freeform
ownership_matrix:    # diagram_class=ownership 必填；行=事、列=人、格=角色标记。契约见 § 责任矩阵预设
  people: [{ id, label }]        # 列轴（人）
  tasks:  [{ id, label, band }]  # 行轴（事）；band 引用 zones 中的行带
  marks:  [{ task, person, role }]   # role 引用 encoding_plan.colors 的 id；未列出的格=无职责，留白
  unowned: { task-id: 理由 }        # 可选；整行无「主责角色」标记的例外行（如跨团队挂名行），须显式声明理由
  band_header: 事项               # 行带列头文字；人列表头=people.label
elements:            # 节点/组件/步骤
  - { id, label, kind: node|service|data|actor|step, zone? }
component_notes: {}  # 可选；业务 ID → 带出处的说明。不拼回 label，交付时按 ID 生成配套正文。
relations:           # 有向边
  - { from, to, kind: depends|flows|calls|contains, label?, }
zones:               # 分区/分组/泳道
  - { id, label, members: [id], layout: equal-height|stack|grid|free }
layout_intent:   scattered | columns | hierarchical | cycle | grid | free
layout_blueprint:  # 复杂架构图必填；先区域/阅读顺序，后连线几何。契约见 references/layout-blueprint.md
  canvas: landscape | portrait | square | free   # 可扩展为 {orientation, w, h}，见 routing-space.md §4
  zone_order: [zone-id]
  reading_order: [zone-id 或 element-id]
  zone_layouts: { zone-id: { slot: [column,row], columns: N, gap: N } }
  routing: orthogonal | straight | engine-default
  source_alignment: exact | relative | authorized-relayout | not-applicable
  planned_before_edges: true
auto_layout_intent:   # auto-layout 引擎降级意图（无法兑现精确 x/y 时的逼近依据；可选，建议 geometry 类 SDS 填写）
  fallback_rank_order: { <zone-id>: [label] }   # 每 zone 内元素的降级秩序（rank 逼近顺序）
  routing_intent: straight-segments            # 直线段优先，禁止 zigzag elbow
  equal_height_priority: low | medium | high   # 分区等高优先于元素精确位置
style_intent:    monochrome | hand-drawn | theme-color | brand
encoding_plan:   # 颜色/线型/形状承载业务含义时必填；色板与 ≤5 色约束见 references/legend-mechanism.md
  colors: [{ id, palette: red|blue|green|orange|purple, meaning, targets: [id] }]
  # 自定义架构记号必须声明 stroke_axis（全图统一或一个有据的分类维度；含边框与关系；见 legend-mechanism）。
  lines:  [{ id, style: solid|dashed, meaning, targets: [id] }]  # 标准记号按其规范
  shapes: [{ id, shape, meaning, targets: [id] }]
legend_plan:     # 有 encoding_plan 时 required=true；每个 encoding id 恰好一个 entries 项
  required: true | false
  title: 图例
  placement: top-right | bottom-right | top-left | bottom-left
  entries: [{ encoding_id, label }]
weight_plan:     # 语义视觉强弱（注意力层级）：大模块边界 > 小模块边界 > 数据流
  tiers:         # 粗细+深浅编码权重；色相只编码语义路径（≤5 种、一色一义，§ 构图与样式五则），不编码权重
    - { t: T1, targets: zone-borders }        # 大区/顶层分区边界：最粗最深
    - { t: T2, targets: submodule-and-leaf-borders }   # 子模块/组件/叶元素边界
    - { t: T3, targets: flows }               # 数据流/依赖连线：最细最浅
    - { t: T4, targets: annotations }         # 注释/副标题：最浅
  key_paths: [relation-id]   # 关键路径在 T3 内用色相抬升；粗细封顶 = T2，不得反压结构
artifact_intent: static-embed | interactive-html | editable-whiteboard | repo-text | pixel-reproduction
fidelity_intent: reproduction | fresh        # 复刻既有图 vs 新建
layout_policy: preserve | optimize        # 缺省 preserve；几何写入者随它分流，见 § 几何归属
interactivity_intent:    # 交互语义规约（不是备注字段）——形式分类/档位/默认值/验收判据 owner：本文件 § 交互语义与验收
  level: none | basic | rich
  forms: [hover | click | filter | expand-collapse | zoom-pan | brush | linked-highlight | dashboard]   # 可多选；level=none 时为空
editability_intent:   none | whiteboard-edit | text-edit
```

## 布局授权

`layout_policy: preserve | optimize` 与 `fidelity_intent` 独立；缺省 `preserve` 保留源几何、相对位置与走线。仅用户明确允许优化时设 `optimize`，并在本次 SDS 交接记录中保留授权依据；元素、关系方向/标签、分区归属及源图实测权重仍须保真，不删边、不合并不同关系、不虚构网关。优化后的最终几何必须冻结并回读，源与导出同源；结构通过不代表字体或视觉通过。

## 几何归属（who writes the box）

| layout_policy | 前门交给引擎的 | 几何由谁生成 | 验收 |
|---|---|---|---|
| `preserve` | 语义 + 完整几何（canvas / box / zone box / anchor / gap） | 前门：复刻测量源图，新建先规划网格 | 引擎零偏离兑现；不可兑现项按 Deviation Declaration 声明 |
| `optimize` | 语义 + 布局意图与约束（分区成员、方向/宽高比、weight_plan、key_paths、阅读顺序、不得穿越/合并的硬约束）；**不含元素 box** | 引擎按其原生图类生成；冻结后回填 SDS（注明引擎与版本） | 回填几何回读零偏差 + quality-gate.md 四轴 |

- `optimize` 里前门**不预先固定 box，也不以 box 冻结挡住风格探索**；但空间语义仍是前门决策，引擎只决定「怎么画」。
- 回填的几何就是本次 SDS 的冻结几何，源与导出必须同源于它；改动几何须新起一轮并保留旧版，不在导出时移动。
- `preserve` 下引擎的布局/路由 pass 不得移动 box（drawio 的 ELK/libavoid 见该引擎条目的执行面约束）。
- 两种模式都不得删边、合并关系或增加中转业务实体；复刻类缺省 `preserve`，`optimize` 也不得把 `reproduction` 偷换成 `fresh`。

### 固定几何架构 JSON（drawio 编译子集）

这是完整 SDS 的显式投影，不是自动将通用 LDM 猜成引擎输入。调用方保留完整语义模型，以此固定 JSON 交给 drawio 编译器；未知字段拒绝而非静默丢弃：

```text
title, canvas:{w,h}, fidelity_intent:"reproduction", layout_policy:"preserve"|"optimize",
zones:[{id,label,parent?,box:{x,y,w,h},fill?,fontSize?}],
elements:[{id,label,zone,box:{x,y,w,h},fontSize?,bold?}],
relations:[{id,from,to,label?,color?,source_side?,target_side?,via?:[{x,y}],label_position?:{x,offset:{x,y}}}],
uncertain?:[...], style?:{...}
```

所有 box/via 为画布绝对坐标；`parent` 只引用 zone，元素 `zone` 必填；省略 zone.parent 表示默认层。边可连接元素或 zone，ID 全局唯一且不占用结构 ID `0`/`1`。side 为 `left|right|top|bottom`。`uncertain` 仅随报告携带，不推断成边。style 的支持项、端口和 preserve 走线条件归 [drawio 工具入口](types/drawio/drawio.md#本地编译与回读校验)。

## 构建纪律

1. **带出处摘要先行**：富上下文（文档/代码/目标图）先产出摘要（组件、关系、分区、核心流程，逐条标出处），LDM 只从摘要 + 用户意图构建
2. **不臆造**：摘要没有的元素/关系不得进入 LDM；目标图看不清的结构标 `uncertain` 并在委派时声明。架构图先冻结图内 `label`（实体名称／动作），再按稳定 ID 将原文、角色、实现、版本及型号映射到配套说明；校验标签与说明合起来保留原意。复杂目录树归独立文件视图，不进架构图。例见 [交付契约 D3](./delivery-contract.md)。
3. **语义保真与布局权限分离**：`fidelity_intent=reproduction` 不因版面优化改变；独立 `layout_policy` 的授权、缺省与验收以本文件「布局授权」为准
4. **产物意图显式**：用户没说的 artifact_intent 按 tie-break 默认并在回报中声明假设
5. **强弱计划必做**：含多层结构的图（zones 非空或元素 >15）必须填 `weight_plan`——委派前把每个 zone/子容器/叶元素/边族分配到 T1–T4；**前门只决定「什么该更显眼」，引擎技能决定「怎么画粗」**（各引擎「强弱实现」小节）
6. **层级先于布局**：先确定 zones 的包含/并列与上下游层级，再规划几何；构图纪律（层级 → 框架填满 → 网格 → 颜色 → 虚实/图标）见下文 § 构图与样式五则；全图单一线宽/单一边框粗细判不合格
7. **复杂图先布局后连线**：复杂架构图先填 `layout_blueprint`（区域槽位、阅读顺序、区域网格、走线），再生成 anchor/via；复刻默认遵循原图，新图同样先整体布局后连线，契约见 [layout-blueprint.md](./layout-blueprint.md)
8. **视觉编码与图例同源**：颜色/线型/形状的业务含义写入 `encoding_plan`，`legend_plan` 逐项覆盖；最多 5 个基础 RGB 语义色，跨引擎图例按 [legend-mechanism.md](./legend-mechanism.md) 兑现，不在 HTML 正文补解释

## 责任矩阵预设（ownership —— 人↔事双向查找）

**适用判据**：信息本质是「谁负责什么」且要求双向索引——通过事找到人、通过人找到其全部事
（团队分工、RACI、接口人台账、值班表）。这类信息**不是架构拓扑**：没有依赖/调用/数据流关系，
用卡片堆叠+框内标注人名会丢失列向索引（2026-12-09 分工图反馈实证）。命中即 `diagram_class: ownership`，
路由见 [routing-matrix.md](./routing-matrix.md) §2 责任分工行。

**结构契约**（`ownership_matrix`，schema 见上）：

1. **行=事、列=人**：每个 task 一行（按 band 分带，band 即 zones），每个 person 一列；
   一格 = 一个 (task, person) 职责断言，格内放角色标记（如 主责/参与/挂名/支撑），
   角色语义由 `encoding_plan.colors` 声明并进图例——一格一角色，多角色拆格注记不叠色。
2. **双向查找由结构承载，不由连线承载**：`relations` 必须为空（零边）；
   顺行读=事找人，顺列读=人找事。禁止用二分图连线替代（>20 格即不可读）。
3. **未声明的格=无职责**：留白是语义，不是遗漏；marks 覆盖必须与素材逐条对账，不臆造职责。
   每行至少一个标记；整行无主责角色的例外行（跨团队挂名等）用 `unowned` 显式声明理由，不静默留空。
   主责角色 = `encoding_plan.colors` 中 `kind: owner` 的条目（缺省 id=owner）。
4. **格 ID 规约**：`m-{task}-{person}`；行标签 cell ID = task id、列头 cell ID = person id、
   行带 cell ID = band id——三者都进 `shared-semantics.json` 供回读。空白格**不单独造 cell**：
   格线由标记格/行标签格的边框与行带底色承载（网格纸观感），避免计划外元件污染回读。
5. **几何**：固定网格，行高一致、列宽一致；行带用 swimlane 或首列合并标签；
   `weight_plan`：T1=表头与行带边界，T2=格线，T4=注记。色相只编码角色（≤5），不编码人。
   表头/行带/格线用黑白灰结构色；标记格用白底+角色色文字与边框（保持全图填充色 ≤5 的样式底线）。
   **样式偏离声明（随交付记录）**：矩阵格线天然相邻（间隙 0），P1 最小间隙对本图类不适用；
   T1 行带边框按 weight_plan 可 >2pt（P2 记 warn）。二者须在验收回报中显式声明，不静默豁免。
6. **样式默认**：表头深底白字；格线浅灰细线（结构线，不承载语义）；角色标记用色块/圆点+文字；
   人名列头含花名与真名。人数 >8 或事项 >30 时改交互形态（echarts hover/click 双向高亮），
   静态矩阵不再可读——此为预设的规模上限判据。
7. **验收增项**：除四轴外，`check-ownership.py` 校验 marks↔格标记一一对应、
   每行至少一个标记、角色全部有图例、relations 为空；视觉验收须逐行顺读+逐列顺读各一遍。

## 交互语义与验收（interactivity_intent —— 可交互图表的前门规约）

`interactivity_intent` 把「图表随用户输入做出调整」落为**可验收的语义规约**。本节拥有**形式分类、
档位、默认值、验收判据**；要求交互时 `artifact_intent` 同步取 `interactive-html`。交付形态（JS 资产策略 / 与共享渲染后端的解耦 / 浏览器验收）归
[delivery-contract.md](delivery-contract.md) § D7；各 form 在引擎内的实现归引擎层「交互实现」小节
（当前 d3js / echarts 设有）。三层互不复制。

### 形式分类（forms，8 类；粒度以「一次输入 → 一次可见变化」可判定为准）

| form | 用户输入 | 图的可见变化（判定点） |
|------|---------|----------------------|
| `hover` | 指针悬停图元 | 出现提示/高亮，移开消失 |
| `click` | 点击图元或图例项 | 选中态/详情出现，或可见集合开关 |
| `filter` | 操作筛选控件（图例/下拉/输入） | 可见元素或数据集合随之增减 |
| `expand-collapse` | 折叠/展开操作 | 分区/子树可见性切换（布局收拢或重排） |
| `zoom-pan` | 滚轮/捏合/拖拽画布 | 同一数据的视口缩放或平移 |
| `brush` | 框选范围 | 范围内图元高亮或筛选生效 |
| `linked-highlight` | 在任一面板交互 | 其他面板出现对应高亮/筛选 |
| `dashboard` | 工具栏/跨图操作 | 多图作为整体响应同一输入（toolbox/联动） |

### 档位（level）

| 档位 | 判据 |
|------|------|
| `none` | `forms` 为空：静态交付，零交互义务（用户未表达交互诉求时的默认值；既有静态路径不变式） |
| `basic` | `forms` 恰含 `hover` 或 `click` 之一（单形式最小交互） |
| `rich` | `forms` ≥ 2，或含任一「改图类」形式（`filter` / `expand-collapse` / `brush` / `linked-highlight` / `dashboard`） |

### 默认值（用户没说全时按此取值，并在回报中声明假设——构建纪律 4 同规）

- 用户**未表达交互诉求** → `level: none`，不默认添加交互。
- 用户要求**可交互**但未点名形式 → `level: rich` + `forms: [hover, click, filter]`，`artifact_intent` 同步取 `interactive-html`；回报声明假设。
- 用户点名**仪表板/联动** → `forms` 含 `dashboard`；点名任意具体形式 → `forms` 照抄点名，未点名的维度不添加。
- 边界：**动画/动图/视频不是交互形式**——forms 分类里没有它们的位置，不得作为任何 form 的实现。

### 验收判据（Step 4 / 覆盖检查「交互」维度的判定规则）

1. **逐 form 复现**：每个声明 form 复现一次「输入 → 可见变化」即通过；任一声明 form 无法复现 → 该维度不覆盖。
2. **动画不算交互**：过渡/动效只是反馈的形态；无输入驱动的自动播放不满足任何 form。
3. **控件在而无效不算实现**：事件未绑定、状态未更新、点了没反应 = 未实现。
4. **代码证据口径**：无法亲自操作的验收环境（无头/静态检查），以「事件绑定 → 状态更新 → 渲染更新」闭合链路的代码证据替代逐项复现，并在回报中注明所用口径。
5. **未声明的交互不构成缺陷**；已交付的交互须在说明中列出（交付契约 § D7.3）。
6. `level: none`：零交互义务，不因缺交互判不覆盖。

## 覆盖检查（Step 4 验收）

| 维度 | 通过判据 |
|------|---------|
| 元素 | 数量与标签集合一致（`uncertain` 项已声明） |
| 关系 | 边集合一致且方向一致（hub-spoke 的扇出数一致） |
| 分组 | zone 成员与层级一致；`preserve` 保留边界与相对位置语义，`optimize` 对照已授权并冻结的几何验收 |
| 产物形态 | 与 artifact_intent 匹配（可编辑/交互/文本/静态） |
| 强弱 | `weight_plan` 层级在产物中可辨：边框粗细/深浅按 T1>T2>T3 递减、流线最细最浅；关键路径仅色相抬升且粗细 ≤ T2；全图单一线宽判不合格 |
| 风格 | 与 style_intent 匹配（monochrome 复刻不得引入彩色主题） |
| 交互 | `level ≠ none` 时逐声明 form 可复现一次「输入 → 可见变化」（判据见 § 交互语义与验收）；`level = none` 零交互义务 |

## Geometry（几何层 —— 空间语义归语义层，精确坐标的写入者按 § 几何归属 分流）

```yaml
canvas: { w: <px>, h: <px> }          # SDS 声明的画布尺寸
elements:
  - { id, box: { x, y, w, h } }       # 每图元目标位置与大小(px, 左上角原点)
zones:
  - { id, box: { x, y, w, h }, layout: equal-height|stack|grid|free }
relations:
  - { from, to, anchor: edge-midpoint|corner|auto, gap: <px> }
```

纪律：
1. 分清两层：**空间语义**（谁和谁同区、谁居中、分区等高、列错位、方向/宽高比、阅读顺序）始终是语义决策，由 draw-diagram 决定；**精确坐标**（每图元 box、via、anchor）的写入者随 `layout_policy` 变化——`preserve` 由前门测量/规划后写 SDS，`optimize` 由引擎生成并冻结回填（§ 几何归属）
2. 复刻类先测量源几何；默认照抄，只有 `layout_policy=optimize` 才按授权改由引擎规划。检查元素/分区重叠、包含、标题占位、正交与穿框；交叉/共线量化报告，不以估算文本宽度声称视觉验收通过
3. 新建类请求（`preserve` 下）：先规划网格（列宽/行高/间距/枢纽居中/上下游排布），再落坐标；文本宽度按 CJK≈fontSize×字数、ASCII≈fontSize×0.6×字数 预留

## 构图与样式五则（引擎无关的构图纪律 —— 用户绘图心得，2026-11-27）

前门在 Step 1 决定「怎么排、用哪个维度编码」；各引擎层只决定绝对色值、线型与图标集的实现。五则是构图纪律，不是风格偏好；复刻类（`fidelity_intent=reproduction`）按源图保留，偏离须在结果清单中声明。

| # | 规则 | 落到的 LDM 字段 | 可检查的判据 |
|---|------|-----------------|-------------|
| 1 | **层级先行**：先弄清元素之间的层级（谁包含谁、谁并列、谁在上游/下游），再谈布局；层级来自带出处摘要，不从位置反推 | `zones`（嵌套/并列）、`layout_intent`、`relations.kind=contains` | 每个 zone 的父子关系与并列关系在 SDS 中显式；没有「画在一起但无层级说明」的元素 |
| 2 | **最外层框架填满画布**：顶层分区盒铺满整张图（边缘对齐画布、分区之间无大块空白），分区边界对齐成整齐的行/列 | `canvas`、顶层 `zones[].box`、`layout_policy` | 顶层 zone 盒并集覆盖 ≥ 画布的 95%（留边距）；相邻顶层 zone 的边共线 |
| 3 | **内部元素上网格**：同一分区内元素按同一列宽/行高与等距间隙排布，大小相近（只有语义权重或标签长度需要时才允许差异），对齐方式一致 | `zones[].layout: grid/columns/stack`、`elements[].box`、`auto_layout_intent` | 同一分区内元素宽高极差 ≤ 20%（最长标签除外）；中心线或边缘落在同一网格线 |
| 4 | **颜色是一个信息维度**：每种颜色只代表一种含义（语义类别或路径），全图语义颜色 **≤ 5**，从基础 RGB 色板 red/blue/green/orange/purple 取值；超过即拆图或合并类别，不得用相近色制造新维度 | `encoding_plan.colors`、`legend_plan.entries` | 语义色可数且 ≤ 5；每个语义色在图例中有且只有一个含义；无含义来源时不臆造 |
| 5 | **虚实与图标只做大类区分**：虚线/实线与图标风格各自只能表达一个粗粒度类别（如「逻辑边界 vs 部署边界」「外部 vs 自建」），不得用来表达精确含义（数值、顺序、版本），也不得一个通道承载两种类别 | `encoding_plan.stroke_axis` / `lines`（自定义架构图框与边共用）、`elements[].kind`（图标实现） | 每种线型/图标族在图例中只对应一个类别标签；同一图内不出现「虚线既表示可选又表示外部」 |
| 6 | **语义定位置，几何只是兑现**：结构关系先决定"谁挨着谁、谁在里谁在外"，再算坐标。三条结构性指导见下节 § 结构布局指导 | `relations[].kind`、`zones[].parent`、`elements[].layer(interface/impl)` | 每条 relation 能回答"为什么这两个元素相邻"；对外接口元素位于容器边界层，内部实现元素在其内侧 |

## 结构布局指导（语义阶段必须产出，不只"画什么"还要"怎么摆"）

阶段 1 除了元素/关系清单，**必须给出结构性布局意图**。这三条是判据，不是建议：

### S1 交互邻近（coupling proximity）

**交互频繁的组件要靠近。** 若 A 与 B 之间有多条 relation（调用、数据流、授权），
它们应在同一容器内或相邻槽位；不要一个放最左一个放最右再拉长线。

- 判据：同一对元素的 relation 数 ≥2 时，二者距离应小于"该容器内平均元素间距"。
- 落地字段：`relations[].kind` 计数 → `zones[].layout` 的槽位安排。

### S2 接口外置、实现内收（interface out, implementation in）

**对外接口放在容器边界层，内部实现收在内部。** 外部系统需要触碰的入口
（API 网关、Service API、CNI 插件入口、Device Plugin 接口）排在容器外沿；
只为内部服务的实现（内部代理、辅助组件、私有实现）排在靠里的位置。

- 判据：`elements[].layer = interface | impl` 必填；同一容器内 interface 元素的
  边界坐标应比 impl 更靠外（按容器主轴判断）。
- 效果：外部调用线只扫过容器外沿，不深入内部，交叉数量显著下降。
- 与本条配套：见 [layout-blueprint](./layout-blueprint.md) § 表达优先级（嵌套 > 相邻 > 连线）。

### S3 减少交叉（crossing minimization）

**交叉是布局问题，不是走线问题。** 先按 S1/S2 排位，再画线；
若仍大量交叉，说明结构意图没落实，不要靠调线掩盖。

- 判据：`check-edge-overlap.py` 的 `crossings` 计数应在结构重排后明显下降；
  同区内部交叉数 > 该区元素数 × 0.5 时，判定布局需重排而非调线。

### 三条指导的产出形态

在 SDS 里显式写出（示例）：

```yaml
layout_guidance:
  coupling_pairs:                       # S1
    - { a: terway, b: cni-service, relations: 3, place: adjacent }
  interface_elements: [unified-webhook, cni-service]   # S2 外沿
  impl_elements: [terway-ctrlplane, terway-热插]        # S2 内收
  expected_max_crossings: 40            # S3 期望值，验收时对照实测
```

第 2/3 则在 `layout_policy=optimize` 下作为约束交给引擎、冻结后回读验收；第 4/5 则的绝对色值与线型由各引擎「强弱实现 / 样式实现」小节落实，前门只声明语义。

## Visual Weights / weight_plan（视觉权重语义 —— "应该画多显眼"，不是"怎么画"）

有序档位表（与 SKILL.md `weight_plan` 术语对齐；多层结构图必填）：

| 档位 | 语义角色 | 默认相对线宽 |
|------|---------|-------------|
| T1 | 大模块/分区边界（结构强弱关系的"强"） | 3.0 |
| T2 | 小模块/组件/叶元素边界；关键路径仅色相抬升、线宽 ≤ T2 | 2.0 |
| T3 | 数据流/依赖连线（"弱"） | 1.5 |
| T4 | 注释/副标题 | 1.0 |

1. 语义层只声明**档位与相对层级**（如"组件边界应比数据流线更显眼，以突出结构强弱关系"→ T1>T3）
2. 语法层在各引擎「强弱实现」小节把相对层级落实为绝对线宽/颜色/虚实（"如何画粗线且画好粗线"）
3. typography 层级同构：zone-title > element-label > annotation（相对字号由语义层声明，绝对字号由语法层落实）

## Deviation Declaration（语法层偏离声明规则）

1. 绝对坐标引擎（d3js / echarts layout:'none' / excalidraw 场景 JSON / drawio mxGraph 几何）：MUST 精确实现 SDS 几何与权重，预期零偏离
2. 自动布局引擎（mermaid / plantuml）：以脚手架/skinparam **逼近** SDS 几何；无法兑现项（如精确 x/y、等高分区）MUST 在结果清单中**量化声明**（偏离维度 + 幅度 + 原因）
3. 未声明的偏离 → 按 semantic-fidelity 扣分；已声明的偏离 → 计入该引擎语法实现质量，不计为语义层缺陷
4. **超界判据**：声明偏离超出 SDS 给定 bound（如 ±150px）时——SDS 含 `auto_layout_intent` 而引擎未利用 → 计**语法层**缺陷；SDS 缺该意图 → 计**语义层**缺陷（建模方漏声明降级秩序）

任一维度不通过 → 带 delta 说明再委派一次（上限 1 次）；仍不通过 → 如实回报产物与缺口，不粉饰。
