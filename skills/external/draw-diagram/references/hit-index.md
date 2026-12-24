# 语义与症状命中索引（draw-diagram 前门）

> 语义卡确认后使用：选**正向策略指针 + 反向约束/坑**。这里只存路由，不复制知识正文；未命中不预读全量 `references/`。实际失败按真实症状补读下表对应段。表内 `scripts/…` 均相对本技能根（`${SKILL_HOME}/scripts/…`）；`references/types/<engine>/scripts/…` 相对该引擎层根。

## 高频语义命中

| 语义信号（结合上下文，不只看关键词） | 正向 recipe / 策略 | 反向约束 / 坑 | 命中依据示例 |
|---|---|---|---|
| 新建架构/部署/流程拓扑，要可编辑或工程观感 | [semantic-model.md](./semantic-model.md) 构建纪律 · [layout-blueprint.md](./layout-blueprint.md) · [routing-matrix.md](./routing-matrix.md) §1/§2 | 包含优先于连线（嵌套>相邻>连线）；语义色 ≤5 一色一义；先布局后连线 | 无源图的新图，且要交付或后续编辑 |
| 复刻既有图（像素级 / 保真） | [diagram-reading.md](./diagram-reading.md)（DRM）· [layout-probe.md](./layout-probe.md) §5 · `references/types/<engine>/` | 不得从位置反推语义；`preserve` 默认；`reproduction` 不得偷换 `fresh` | 用户给了原图并要求一致 |
| 在已有源文件上改图 | [diagram-reading.md](./diagram-reading.md) 或 [format-conversion.md](./format-conversion.md) 回抽 → 目标引擎 | 未完整读取不得保真复刻；`preserve` 保留源几何与走线 | 用户给了 `.drawio`/`.mmd`/`.puml` 等源文件并要修改 |
| 数据可视化（柱/线/饼/散点/仪表板/联动） | [types/echarts/echarts.md](./types/echarts/echarts.md) + `best-practices/` + `pitfalls.md` | 无交互诉求默认静态；vendor 本地落盘、不得回退 CDN；图例与系列同源 | 数据驱动系列图或需要 toolbox/联动 |
| 可编辑白板 / 手绘美学 | [types/excalidraw/excalidraw.md](./types/excalidraw/excalidraw.md) + `best-practices/` | 场景 JSON 是唯一可续编白板源；渲染经自部署服务 | 用户要手绘/白板或拖回继续编辑 |
| 严格 UML（组件/部署/时序/类/ER/WBS/甘特/思维导图/JSON/YAML/Salt） | [types/plantuml/plantuml.md](./types/plantuml/plantuml.md) + `references/{document,guide}/` | 自动布局须 Deviation Declaration 量化声明；不得把复刻路由到自动布局引擎 | 标准 UML 或植物专属图种 |
| 文本进仓库 / diff 友好 / 流程图状态机 | [types/mermaid/mermaid.md](./types/mermaid/mermaid.md) + `references/howto/` | 不得把自由版面或动态图表路由到 mermaid；行内声明回抽有边界（format-conversion §4） | 文本即产物、仓库原生渲染 |
| 标准工程制图 / `.drawio` / 官方 CLI 导出 | [types/drawio/drawio.md](./types/drawio/drawio.md) + `references/{mxgraph-format,render-and-export}.md` | 未压缩 mxGraph；`architectureRole` 识别分区；写后跑 check-preset/zorder/routes/... | 用户点名 drawio 或要 CLI 无头导出 |
| bespoke 交互 / 像素级自定义 D3 | [types/d3js/d3js.md](./types/d3js/d3js.md) + `references/sds-realization.md` | 绝对坐标 SVG、无布局引擎；vendor-first，禁公网 CDN | 目录外交互或精确像素控制 |
| 人↔事归属 / 责任矩阵（RACI） | [semantic-model.md](./semantic-model.md) § 责任矩阵预设 + `scripts/check-ownership.py` | 零边、marks 逐格对账、留白是语义；每行至少一个标记 | 要按人查事、按事查人 |
| 多引擎比较 / 探索 | [routing-matrix.md](./routing-matrix.md) §5 + `scripts/handoff.py` | 语义先冻结、几何不共享、不做跨引擎样式统一或排名 | 用户要各引擎各画一版 |
| 已有产物换格式 | [format-conversion.md](./format-conversion.md) + `scripts/extract-ldm.py` | 回抽只投影产物里有的；必丢项转换前告知；`unsupported`/`dangling_relations` 先看 | 输入是已有图表产物、目标是另一引擎 |
| 交互式网页交付（hover/click/filter/联动） | [semantic-model.md](./semantic-model.md) § 交互语义与验收 · [delivery-contract.md](./delivery-contract.md) § D7 | JS 资产三选一并声明；纯 HTML 交互交付不经共享渲染后端 preflight | 用户表达交互诉求，`level ≠ none` |
| 交付要“双击就能看” / 对外发布 | [delivery-contract.md](./delivery-contract.md) D1/D2/D6/D8 · [quality-gate.md](./quality-gate.md) 最小质量门 | 交付包与源码包分离（D8）；过程信息禁入交付物（D5）；manifest 未过不得声称交付 | 成品交付或进入文档/汇报 |

## 症状命中（执行中按真实返回补读）

| 观察到的症状 | 先读 | 关键约束 |
|---|---|---|
| 渲染后端不可达 / preflight 非 0 / 需要自部署 | [self-deploy-render-service.md](./self-deploy-render-service.md) §2/§3/§11 · [quality-gate.md](./quality-gate.md) § 共享渲染访问 | 提示用户并中断，不静默降级本地自渲染；纯 HTML 交互交付不经此后端（D7.2）；**禁公网渲染** |
| 连线穿框 / 压容器标题栏 | [visual-layering.md](./visual-layering.md) §4.1 + `scripts/route-edges.py` + `scripts/check-routes.py --title-only` | 障碍集排除分区框与源/靶祖先链；布线失败保留原走线，不清空 waypoint |
| 横段或竖段共线重叠 / 两线贴太近 | [style-preset.md](./style-preset.md) § 共线车道拆分 + `scripts/split-collinear-lanes.py` + `scripts/check-edge-overlap.py` | `line.minGap` 默认 1pt；偏移后配对检查穿框/标题；退出码非 0 即门禁失败 |
| 分区缝太窄 / 走线无路 / 画布密度过高 | [routing-space.md](./routing-space.md) §2–§6 + `scripts/measure-lateral.py` + `scripts/check-routing-space.py` | `demand_lateral` 必须实测（两遍法），不得手填；先留路再放图元 |
| 文字溢出 / 同层尺寸参差 / 槽位未对齐 | [grid-and-size.md](./grid-and-size.md) §2–§3/§5 + `scripts/check-grid.py` | G7 溢出应升档位或 `full` 通栏，不压字；同层同档；无子元素的 swimlane 也查 |
| 图例与业务图元混淆 / 缺图例 / 语义色 >5 | [visual-layering.md](./visual-layering.md) §3 · [legend-mechanism.md](./legend-mechanism.md) + `scripts/check-legend-isolation.py` / `check-visual-encoding.py` | 说明层六维全部满足；每个 encoding 恰好一项图例；≤5 语义色 |
| 虚实/线宽/边框口径不一 / `stroke_readback` 未 verified | [legend-mechanism.md](./legend-mechanism.md) § 架构图虚实的源文件验收 · [visual-layering.md](./visual-layering.md) §2 + `scripts/check-preset.py` | 单一 stroke_axis；`strokeWidth ≤ 2`；`dashed=1` 才是虚；计划检查退出 0 不等于源文件核对 |
| 标签压容器标题 / 同一行塞满字 / 标签错归关系 | [visual-layering.md](./visual-layering.md) §4 · [quality-gate.md](./quality-gate.md) § 硬失败与返修 | 标签不得落标题带、不得白底盖线（`labelFill=none`）；错归关系是硬失败 |
| z-order 错乱（连线被框压 / 框盖成员） | [visual-layering.md](./visual-layering.md) §1 + `scripts/check-zorder.py` | 四段顺序：分区框→容器→叶子→连线/标签；图例在分区上、连线下 |
| 原生回读不符 / partial / unsupported / 输入回显 | [quality-gate.md](./quality-gate.md) § 最小质量门 / 原生回读入口契约 + `scripts/check-readback-contract.py` + `scripts/check-manifest.py` + `references/types/<engine>/scripts/native-readback.py` | `ldm_sha256 == source.sha256` 直接拒绝；`unsupported` 不是 pass 也不是损坏；退出码 0 不是验收 |
| 布局探针不可用 / 超大图（>200 节点） | [layout-probe.md](./layout-probe.md) §7 · [two-phase-loop.md](./two-phase-loop.md) §3.5 | 退回 `layout_source=manual`；写 `probe_skipped` 与 `unresolved`；不伪称走过探针 |
| 现有图读取 native partial / 未识别语句 | [diagram-reading.md](./diagram-reading.md) § 格式与读取路径 | 默认视觉兜底；仅 `--allow-partial-native` 保留部分；视觉候选须声明整图检查 |
| 回抽产物缺结构 / `dangling_relations` 非空 | [format-conversion.md](./format-conversion.md) §4 + `scripts/extract-ldm.py` | 先看 `source.unsupported`/`dangling_relations`；补节点=改语义须用户确认 |
| 交互已声明但控件无效 / 动画冒充交互 | [semantic-model.md](./semantic-model.md) § 交互语义与验收 · [delivery-contract.md](./delivery-contract.md) § D7.3 | 逐 form 复现「输入 → 可见变化」；无头环境以代码证据口径并注明；动画不算交互 |
| 用户评价 / 需要回用已处置评价单 | [evaluation-form.md](./evaluation-form.md) § 处置与回用 · [SKILL.md](../SKILL.md) `## Evaluation Form` | 无评价=未评价；不自动发送；评价记录不与 `## Feedback` 共用 run_id |
| 某引擎语法/渲染报错 / 已知限制未回应 | 该引擎若有 `references/types/<engine>/best-practices/pitfalls.md` 读之（drawio 层无此目录），否则读 `references/types/<engine>/<engine>.md`「已知限制与返修判据」 | 只加载选定引擎层；引擎渲染缺陷记入 `skill:draw-diagram` 反馈并点名 `engine` |
| 输出落点/归档位置不明 | [quality-gate.md](./quality-gate.md) § 结果 manifest | 落点由调用方/用户决定，本技能不硬编码；manifest 路径相对交付目录，拒绝绝对路径与 `..` |
| 路由错配 / 矩阵缺口 / 技能自身待改进 | [self-improvement.md](./self-improvement.md) · `improve-skills` | 不手改运行态；合并无损性复核见 [merge-provenance.md](./merge-provenance.md) 开头 Re-verify 段 |

## 命中与更新纪律

1. **先语义后症状**：先按语义卡选正向策略；执行中出现错误，再按真实症状补读对应段，不把所有坑提前灌入。
2. **一行依据**：命中时写明“为什么命中”（例如“跨区边共线 → 必跑共线车道拆分”），不只写文件名。
3. **用户纠正优先**：当前轮次的补充/否定先更新语义卡与命中（见 [intent-guide.md](./intent-guide.md)），不沿用旧路由。
4. **反馈落点**：语义误判写回 `intent-guide.md` 或本索引；实测行为写回对应 reference / 引擎 pitfalls；均经 `improve-skills` 修订，不手改运行态。
