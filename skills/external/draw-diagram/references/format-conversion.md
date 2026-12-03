# 格式转换（同一图表在不同输出格式之间）

> 触发：用户给一个**已有图表产物**（`.drawio` / `.mmd` / `.puml` / `.excalidraw` / echarts option / d3js native），
> 要另一种格式。路径 = **产物 → LDM（回抽）→ 目标引擎**，全程在 draw-diagram 内部，不涉及任何外部系统。

## 1. 定位与边界

| 在范围内 | 不在范围内（归目标系统侧） |
|---|---|
| 六引擎产物之间的互转：drawio ↔ mermaid ↔ plantuml ↔ excalidraw ↔ echarts ↔ d3js | 外部系统专有格式 ↔ 引擎格式：钉钉 mxCell JSON ↔ `.drawio`（`dingtalk-workspace/scripts/mxcell-json.py`）、语雀 `diagramData` ↔ `.drawio`（`yuque-workspace/scripts/diagram-drawio.py`）——这些是**目标系统的格式适配器**，本技能只认 `.drawio`，对它们而言本技能是渲染目标 |
| 从产物回抽语义（元素/关系/分区/标签/父级），几何按引擎能力尽量保留 | 从产物推断"作者想表达什么"（补全缺失的关系、合并同义节点）——回抽**只投影产物里有的** |
| 转换后按 quality-gate 四轴验收 | 用转换替代复刻：`fidelity_intent=reproduction` 下不删边、不合并、不虚构 |

## 2. 工作流（接在 SKILL.md Workflow 之后，作为 Step 1 的另一入口）

```
已有产物 ──extract-ldm.py──► LDM（semantic + 可选 geometry）
                                  │
                  ┌───────────────┴───────────────┐
          geometry_available=true          geometry_available=false
          (drawio/excalidraw/d3js)         (mermaid/plantuml/echarts)
          layout_policy=preserve           layout_policy=optimize
                  │                               │
                  └──► Step 2 路由（目标引擎由用户指定或 routing-matrix 定）──► Step 3 分派 ──► Step 4 验收
```

1. **回抽**：`python3 scripts/extract-ldm.py --source <产物> --engine <源引擎> --output <ldm.json>`。
   它调用源引擎自带的 `native-readback.py`（空 semantics），只取其 `actual` 块投影成 LDM，不补任何产物里没有的东西。
   输出 `source.unsupported` / `source.dangling_relations` 必须先看：非空即代表源里有回抽没吃下的结构（见 §4）。
2. **判几何**：`geometry_available` 由源引擎决定（原生格式是否带坐标），**不可手工翻转**。
   - `true` → `layout_policy=preserve`：目标引擎零偏离兑现 box；目标引擎无坐标语义（mermaid/plantuml）时降为 `optimize` 并在回报中声明。
   - `false` → `layout_policy=optimize`：目标引擎按原生图类布局；**不需要**向用户索要布局授权（源本来就没有几何可保留，`fidelity_intent=reproduction` 约束的是语义不是坐标）。
3. **路由**：目标引擎**由用户指定**；未指定时按 [routing-matrix.md](./routing-matrix.md) §2 以 `diagram_class` 取默认引擎，再按 `artifact_intent` tie-break。
   回抽出的 `diagram_class` 恒为 `freeform`（产物不携带图类声明），路由前先按元素/关系形态判一次类（有 diamond+分支 → flowchart；有 swimlane → topology；否则 freeform）。
4. **分派与验收**：按 SKILL.md Step 3/4。验收基线 = **回抽出的 LDM**（不是原始产物）：目标产物的 readback 与 LDM 对照；语义层必须零增删（元素/关系/方向/标签/分区归属逐条对上）。
5. **回报必带**：源引擎 → 目标引擎、`layout_policy`、`source.unsupported` 与 `dangling_relations` 的处置（保留/丢弃/降级）、§3 矩阵里该转换对的"必丢项"。

## 3. 可表达性矩阵（哪对能转、必丢什么）

行 = 源，列 = 目标。✅ 语义+几何可保；◐ 语义可保、几何由目标重排（optimize）；⚠ 语义部分不可表达（见备注）。**必丢项是格式的固有差异，不是实现缺陷，转换前必须告知用户。**

| 源 \ 目标 | drawio | excalidraw | d3js | mermaid | plantuml | echarts |
|---|---|---|---|---|---|---|
| **drawio** | — | ✅ | ✅ | ◐ | ◐ | ◐ |
| **excalidraw** | ✅ | — | ✅ | ◐ | ◐ | ◐ |
| **d3js** | ✅ | ✅ | — | ◐ | ◐ | ◐ |
| **mermaid** | ◐ | ◐ | ◐ | — | ◐ | ◐ |
| **plantuml** | ◐ | ◐ | ◐ | ◐ | — | ◐ |
| **echarts** | ⚠ | ⚠ | ◐ | ⚠ | ⚠ | — |

按目标引擎的**必丢 / 必变项**（源有任何自定义时都适用）：
- → **mermaid**：自定义样式串、精确坐标、连线走向、边标签偏移全部丢失；分区只能一层 `subgraph` 嵌套（深层嵌套压平）；`kind` 之外的语义（actor/use-case/database 形状）压成节点形状枚举。
- → **plantuml**：同上；但 UML 语义（actor/use-case/数据库）反而更可表达——若源是 UML 类，优先选 plantuml 而非 mermaid。
- → **echarts**：只接受 series/graph 数据模型，分区与嵌套基本不可表达（⚠）；坐标可表达但语义是"数据点"不是"框"。
- → **drawio / excalidraw / d3js**：几何与分区可完整保真（源有几何时）；丢的是源引擎的**运行时特性**（mermaid 的 `click` 交互、echarts 的 toolbox）。
- **任何方向都丢**：颜色/线宽/字体等样式（回抽不抽取，`style_intent` 重置为 `monochrome`，由前门按构图五则重新决定）；边标签的精确几何偏移。

## 4. 回抽的已知边界（如实记录）

- **mermaid**：源引擎 readback 只解析「节点声明与边声明分行」的规范 `.mmd`（它自己 `compose-flowchart.py` 的产物形态）。`A[开始] --> B` 这种行内声明会被记 `unparsed-line`，**该行不进 LDM**——遇到时先把源整理成规范形态（节点/边分行）再回抽，不要绕过。stadium `([ ])` 等少数形状的 label 以原文到达，`extract-ldm.py` 只剥一层括号，双层（`[[ ]]`、`(( ))`）保留原样。
- **plantuml / echarts**：回抽路径已接通（走各引擎 readback），但本轮未用真实产物实跑，标记为**待运行时验证**；首次使用时先用一个引擎自产的小样本走通再上真实图。
- **dangling_relations 非空**：边的端点不在元素集合里（源里引用了未声明节点或被 unsupported 吃掉的节点）——这些边保留在 LDM 但目标引擎可能拒绝，转换前决定丢弃还是补节点（补节点 = 改语义，需用户确认）。
- **源有 `unsupported`**：readback 明确报了不认的结构（如 drawio 的 `UserObject` 元数据、mermaid 的 `classDef`）。按 §3 处置并在回报中逐条列出，不得静默。

## 5. 与其他脚本的关系

| 脚本 | 角色 |
|---|---|
| `scripts/extract-ldm.py`（本文） | 产物 → LDM；复用各引擎 `native-readback.py` 的 `actual`，不解析产物本身 |
| `references/types/<engine>/scripts/native-readback.py` | 产物 ↔ 期望语义对照（验收器）；转换时作**目标产物**的验收，以及被 extract-ldm 复用作**源产物**的抽取器 |
| `scripts/handoff.py` | LDM → 引擎前的语义冻结/几何剥离（`optimize` 模式）；转换得到的 LDM 同样经它交接 |
| `scripts/canonicalize-readback.py` | 统一各引擎 readback 报告形态；extract-ldm 读的是原始报告，验收目标产物时用它归一 |

## 6. 验收口径

转换的 quality-gate 四轴里，**语义轴的基线是回抽 LDM**（元素/关系/分区/标签/父级零增删）；视觉轴按目标引擎常规验收；
工程复现轴额外要求：**源产物 + LDM + 目标产物三者同盘**，且 LDM 的 `source.readback_report` 指向可复核的回抽证据。
