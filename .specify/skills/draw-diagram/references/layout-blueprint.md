# 布局蓝图（复杂图先布局，再连线）

复杂架构图必须把整体布局作为独立设计产物 `layout_blueprint` 写进 SDS，再生成节点与连线几何。它回答“读者先看哪里、区域如何排列、连线走哪条走廊”，不回答引擎语法。

## 何时必填

`diagram_class ∈ topology | uml-component | uml-deployment | freeform`，且满足任一：分区 ≥2、元素 ≥12、关系 ≥15。其它图也建议填写。

## 执行顺序

1. **语义清单**：元素、关系、分区与标签先有出处；不从原图位置反推语义。
2. **整体蓝图**：先定画布方向、区域顺序、阅读顺序、各区域网格列数与槽位、走线方式；**并算走线预算**（分区间缝需求见 [routing-space.md](./routing-space.md)）。
3. **区域与成员几何**：按蓝图放置区域，再在区域内排成员。
4. **连线几何**：最后生成 anchor / via / waypoints；不得先画线再让区域迁就线。

`planned_before_edges: true` 是这一顺序的显式声明；校验器会拒绝缺失。

## 复刻 / 重排 / 新图

| 场景 | `layout_policy` | `source_alignment` | 蓝图要求 |
|---|---|---|---|
| 复刻、默认遵循原图 | `preserve` | `exact` | 保持原区域槽位、相对位置与走线；只修明确偏差 |
| 保留原布局相对关系 | `preserve` | `relative` | 区域相对顺序不变，允许等比缩放/对齐 |
| 用户授权整体重排 | `optimize`（仅用户明示授权） | `authorized-relayout` | 可重排区域槽位与成员网格，语义不变 |
| 无源几何的新图 | `optimize` | `not-applicable` | 先规划阅读顺序和区域槽位，再画连线；不需伪造“原图” |

`optimize` 的授权与几何冻结仍按 [semantic-model.md](./semantic-model.md) § 布局授权 / 几何归属；蓝图不是绕过授权的新通道。

## 字段

```yaml
layout_blueprint:
  canvas: landscape | portrait | square | free
  zone_order: [zone-id]                 # 所有 zone 恰好一次
  reading_order: [zone-id 或 element-id]
  zone_layouts:
    zone-id: { slot: [column, row], columns: 3, gap: 40 }   # 档位见 routing-space.md §2
  routing: orthogonal | straight | engine-default
  routing_budget:                       # 走线预算：先留路再画线，见 routing-space.md
    gutters: [{ between: [zone-id, zone-id], demand: <关系数>, width: <px> }]
    edge_corridors: [corridor-id]       # 专用通道，图元不得占用
  canvas_size: { w: <px>, h: <px> }     # 由内容+预算反推，不先定画布
  source_alignment: exact | relative | authorized-relayout | not-applicable
  planned_before_edges: true
```

- `slot` 是逻辑网格槽位，不是坐标；区域层次仍由 `zones[].parent` 表达。
- 主数据流尽量沿 `reading_order`；跨区长边通过空白走廊，不以删边/加中转业务节点换取“零交叉”。
- 自动布局引擎无法兑现槽位时按 Deviation Declaration 量化声明，不伪称 preserve。

## 验收

`scripts/check-visual-encoding.py check` 会检查复杂图是否有蓝图、区域是否完整且仅出现一次、槽位/列数是否合法、布局权限与 source_alignment 是否匹配，以及是否声明先布局后连线。视觉验收仍须检查区域贴合、成员网格、重叠与走线交叉；走线空间用 `scripts/check-routing-space.py` 量化验收（分区缝/内边距/留白/空白率）。
