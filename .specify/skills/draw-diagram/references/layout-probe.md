# 布局探针（layout probe）：用 PlantUML 的真实布局给阶段 2 做几何输入

> 阶段 1 的产物从"纯数据的 LDM/SDS"升级为"**LDM/SDS + 一张真渲染的 UML 图 + 由它抽出的布局探针**"。
> 阶段 2 不再从零规划坐标，而是**继承布局引擎算出来的结构几何**，再做目标引擎的改造。

## 1. 为什么不用人工规划坐标

人工排 `box{x,y,w,h}` 有三个结构性缺陷：
1. **层次靠猜**：分区该套几层、谁包含谁，人要先想清楚才能写坐标；布局引擎天然按 containment 排。
2. **交叉靠调**：线交叉了只能改坐标试，而引擎的图布局算法（dot 等）本就在做交叉最小化。
3. **一致性无据**：每张图重新拍脑袋，同类图形态不一致。

PlantUML 的 graphviz 后端把这些算好了。**先让它排一遍，再照它的结构改**，比空手规划可靠。

## 2. 流程位置

```
阶段 1（语义）                             阶段 2（风格/改造）
─────────────────────────────────────     ─────────────────────────────
素材 → LDM → 语义清单 → 确认门
              ↓
     ① 写骨架 .puml（把 LDM 映射成 UML）
              ↓
     ② render-plantuml.sh 渲染 SVG
              ↓
     ③ extract-svg-layout.py → layout-probe.json
              ↓
     semantic-freeze.json（含 probe 路径 + layout_source）
                                    →  继承 probe 几何
                                       按目标图表类型改造（drawio/d3js/echarts…）
                                       过六项视觉契约门禁
                                       产出原生源 + 导出图 + manifest
```

**关键**：①②③ 属于阶段 1（语义阶段），因为它们决定"结构长什么样"；不是风格。
阶段 2 只做"在既定结构上换引擎、换样式、换尺寸制度"。

## 3. 骨架 .puml 怎么写

不是"随便画个图"，而是**把 LDM 无损映射成 UML**：

| LDM | PlantUML 写法 |
|---|---|
| `zones[]`（分区，可嵌套） | `package "名称" { ... }` 嵌套 |
| `elements[]`（叶子） | `[名称]`（component） |
| `relations[]`（关系） | `[A] --> [B]`；异步/授权用 `..>` |
| `elements[].layer=interface` | 放在 package 内的**靠外**顺序（先声明） |
| 语义色 | 暂不表达（阶段 2 才上色）；骨架只求结构 |

**要求**：骨架必须覆盖 LDM 的全部 zone 与 element，不得为了"排得好看"删元素——
删了就失去了该结构的布局依据。

## 4. layout probe 的 schema

由 `scripts/extract-svg-layout.py` 产出：

```json
{
  "schemaVersion": "1.0",
  "kind": "draw-diagram.layout-probe",
  "source": {"svg": "...", "puml": "...", "engine": "plantuml"},
  "canvas": {"w": 6137.0, "h": 6175.0},
  "entities": [
    {"id": "ent0003", "qualified_name": "A ....A1", "text": "客户端",
     "box": {"x": 4162.0, "y": 800.0, "w": 1332.6, "h": 864.6}}
  ],
  "clusters": [
    {"id": "ent0002", "qualified_name": "A .", "text": "用户侧",
     "box": {"x": 2500.0, "y": 75.0, "w": 3162.0, "h": 1788.0}}
  ],
  "links": [
    {"id": "lnk7", "from": "ent0003", "to": "ent0006", "type": "dependency",
     "endpoints": {"start": [2712.5, 1666.1], "end": [2712.5, 2809.5]}}
  ],
  "counts": {"entities": 7, "clusters": 3, "links": 5}
}
```

坐标是 SVG 用户单位（与 `viewBox` 同尺度）。

## 5. 阶段 2 怎么消费

`layout_source` 决定几何来源：

| 值 | 几何来源 | 适用 |
|---|---|---|
| `probe`（**新默认**） | `layout-probe.json` 的 entity/cluster box | 新建图、`layout_policy=optimize` |
| `manual` | SDS 里的人工 `box{x,y,w,h}` | 复刻（`reproduction`）、用户指定精确布局 |
| `none` | 由目标引擎自动布局 | 引擎本身是 auto-layout（mermaid/plantuml 目标） |

### 探针必须真正被消费（否则等于没做）

**最容易发生的失效**：阶段 1 跑了探针、存了 `layout-probe.json`，但阶段 2 的生成器
根本不读它 —— 探针沦为形式。实测反例：某生成器全文件 `grep probe` 命中 0 次，
说明所谓"继承了 PlantUML 布局"完全没发生。

必须做**结构对账**（不是坐标对账）：

```bash
python3 "${SKILL_HOME}/scripts/probe-conformance.py" \
  --probe layout-probe.json --drawio final.drawio --report conform.json
```

四条判据：C1 最终叶子数覆盖探针实体数、C2 容器数与 cluster 同量级、
C3 边数不少于探针跨区关系数、C4 顶层分区数 ≥5。

**不要照抄 probe 坐标**（见下）。graphviz 的自由布局与人类阅读的架构图形态差异极大：
实测同一骨架，graphviz 给出 `206050×23087` 的横条（加 `left to right` 则是
`46900×99537` 的竖条），而架构图需要的是分区分层堆叠。

**继承而非复制**：probe 的坐标是"结构参照"，不是最终坐标。阶段 2 要做的是：

1. **保留结构关系**：cluster 的嵌套层次、entity 的相对次序与聚集（谁和谁近）。
2. **按目标引擎的尺寸制度重算**：drawio 要过 `grid-and-size`（同层等宽/等高/槽位），
   probe 的原始像素尺寸通常不符合档位，需吸附到档位后再排。
3. **按视觉契约改造**：线宽四档、说明层隔离、走线空间按需、线线不重叠。
4. **允许偏离但要声明**：probe 布局若与目标引擎的尺寸制度冲突（如 probe 里三列不等高，
   但目标要求等高），按目标制度改，并在 manifest 记 `layout_deviations`。

## 6. 与既有规则的关系

| 规则 | 在新流程中的角色 |
|---|---|
| `visual-layering` / `grid-and-size` / `routing-space` / `style-preset` | **阶段 2 的改造规则**，作用在 probe 几何之上 |
| `layout-blueprint` 的嵌套优先级 | 阶段 1 写骨架 .puml 时就要遵守（包含 > 相邻 > 连线） |
| `semantic-model` 的 S1/S2/S3 | 阶段 1 定 `layout_guidance`，写进 .puml 的声明顺序 |
| `quality-gate` | 阶段 2 出口，不变 |

## 7. 局限与降级

- **PlantUML 布局不保证符合目标图的审美**：它只给结构，不给"漂亮"。阶段 2 仍需按档位重排。
- **graphviz 对超大规模图会退化**（节点 >200 时布局质量下降且耗时长）；
  超大图可只用 probe 的**分区层次**，实体坐标由目标引擎重算。
- **服务端渲染不可用时**：跳过探针，退回 `layout_source=manual`，并在 manifest 记
  `probe_skipped: <原因>`。不得伪称走过探针。
- 探针只有结构，**不含语义色/图标/线型**——那些仍由阶段 2 的 `encoding_plan` 决定。