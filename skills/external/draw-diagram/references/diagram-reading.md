# Existing Diagram Reading — 现有图结构化读取

## 目的与边界

把现有图先读成 **Diagram Reading Model（DRM）**，再进入 LDM/SDS。DRM 记录观察事实，不承担引擎选择，也不把颜色/位置猜成业务语义。原生文件优先；视觉模型只补齐无法原生读取的图，不覆盖可核实的原生事实。

## 统一模型

产物为 `diagram-reading.json`：

| 字段 | 内容 |
|---|---|
| `source` | 原路径、格式、SHA-256、`reading_mode=native|visual` |
| `canvas` | 可读时为 `{w,h}`，否则 `null` |
| `groups` | group/zone/frame/subgraph/package，保留父子与成员 |
| `elements` | 节点、文本、未绑定连接线等可见元素；`bounds` 为绝对坐标或 `null` |
| `relations` | `from/to`、方向、标签、样式、绝对 `via` |
| `visual_encodings` | 原始颜色/线型/形状；没有出处时 `meaning` 留空 |
| `ambiguities` | 不明确的标签、端点、归属与含义 |
| `coverage` | 原生单元数、已提取数、warnings、complete/partial |

每个 group/element/relation 必须有稳定 `id`、`evidence:{source,locator}`、`confidence`。原生事实为 1.0；视觉观察必须小于 1.0。ID 全局唯一，关系端点必须存在；源文件变化后 SHA-256 校验失败。

## 格式与读取路径

| 输入 | 原生读取 | 视觉兜底 |
|---|---|---|
| drawio / mxGraph XML | 通用 mxCell、任意根/图层 ID、嵌套坐标、group/zone、边与 waypoint | XML 损坏或无法提取时 |
| Excalidraw JSON | 元素、frame/group、绑定文本、绑定 arrow/line、样式与坐标 | 未绑定关系或复杂场景需确认时 |
| Mermaid | flowchart/graph 的节点、subgraph、关系；sequence 的 participant/message | 未识别语句触发 partial |
| PlantUML | 常见 component/node/package 等声明、分组与关系 | 未识别语句触发 partial |
| ECharts | JSON option；graph/sankey 节点和 links，其他 series 记录类型与数据量 | JS option 先渲染，再读图 |
| D3 | 原生 `{nodes,links}` JSON，含已有坐标 | JavaScript 先渲染，再读图 |
| PNG/JPEG/WebP/GIF/BMP | 无原生语义 | 多模态整图读取 |
| SVG/PDF | 不把 path 猜成业务关系 | SVG 直接视觉读；PDF 先用本地文档工具逐页渲染为图片 |

文本解析器是**有覆盖率声明的子集**，不是完整语言实现。出现未识别语句时默认进入视觉兜底；只有显式 `--allow-partial-native` 才保留部分原生读取。视觉候选必须声明是否检查了整张图；否则 `coverage.status=partial`。

## 命令

```bash
python3 scripts/read-diagram.py read --source existing.drawio --output diagram-reading.json
python3 scripts/read-diagram.py validate --reading diagram-reading.json --require-complete
```

需要视觉兜底时，命令退出 `4` 并生成 `<output-stem>.visual-request.json`。Agent 用当前环境的多模态工具读取实际图片，按请求中的 response contract 写出候选，再执行：

```bash
python3 scripts/read-diagram.py read --source existing.png \
  --visual-candidate visual-candidate.json --output diagram-reading.json --require-complete
```

输出不得覆盖已有文件。视觉候选的 `source` 字段由工具根据真实输入重建，防止候选冒称其他来源。脚本本身不调用或冒充多模态模型。

## 读取顺序

1. 按内容与扩展名识别格式，计算源 SHA-256。
2. 原生解析，保留原始 ID、标签、层级、几何、样式和关系；不先压成 LDM。
3. 检查 native/extracted 覆盖；失败或 partial 时进入视觉请求。
4. 视觉候选必须逐元素带证据与置信度；看不清的端点、归属和颜色含义写 `ambiguities`。
5. 运行 validate；需要完整读取时加 `--require-complete`。
6. 用通过校验的 DRM 生成带出处摘要和 LDM。`uncertain` 不得变成新边，颜色含义没有证据不得进入 encoding_plan。

## 与既有能力的关系

- `extract-ldm.py` 是 DRM → LDM 之外的旧有直接投影入口，适合已确认兼容的引擎子集；复杂图优先使用本页的 DRM 流程。
- 各引擎 `native-readback.py` 继续负责**生成后产物与语义对照**，不替代对任意现有图的首次完整读取。
- 重绘时 `layout_policy=preserve` 使用 DRM 的绝对几何；视觉估算的几何必须标为近似并单独验收，不能伪装成原生零偏离。
