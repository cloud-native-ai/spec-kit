# 逐级披露五层定义与当前落地状态（draw-diagram）

> Owner：本文件。承载 draw-diagram 的 L1–L5 分层定义与合并落地状态；SKILL.md 只保留「每层只读它需要的那一层」纪律与指向本文件的指针。

## 五层定义

一次绘图请求按下面五层推进；**每层只读它需要的那一层**，不越层取内容、不把下层内容上抄。
两层同处一个技能**不改变**这条纪律：内置化改的是层的**载体**（从各自注册的技能目录改为
`references/types/<engine>/` 子树），不是层的**边界**，因此按需加载与 token 效率照旧成立。

| 层 | 承载面 | 这一层做什么 |
|----|--------|-------------|
| **L1** | `.specify/skills/draw-diagram/SKILL.md` | 分析语义逻辑，构建 LDM；几何层按 `layout_policy` 由前门（preserve）或引擎（optimize）产出，形成**整体逻辑图表设计**（阶段 1 · 语义） |
| **L2** | `.specify/skills/draw-diagram/references/*.md` | 语义卡与意图消歧（`intent-guide.md`）、问题时刻命中（`hit-index.md`）、选型与判据分析：路由矩阵 / 独占登记 / tie-break / 能力轴 / 比较模式（Step 2）、LDM/SDS schema 与覆盖检查、**交付契约**（交付形态 + 面向用户的文字规则）、**质量门**（四轴验收与 manifest）、派发/回执契约（`execution-receipt.md`）、自身改进（`self-improvement.md`） |
| **L3** | 分派决策本身 | 选定后读入对应引擎层入口文档，传 SDS 路径 + `weight_plan` + 交付契约 + 质量门（阶段 2 · 风格） |
| **L4** | `references/types/<engine>/<engine>.md` | 针对**自身图表类型**做引擎侧逻辑设计：「SDS 实现与强弱落地」小节把语义档位落实为本引擎的绝对线宽/字号，并声明几何兑现义务 |
| **L5** | `references/types/<engine>/references/*.md` | 各层面完善并输出最终图表：语法/格式、渲染与导出、引擎指南与坑位 |

## 当前落地状态（如实记录，不粉饰）

- L1–L5 五层均已在盘：六个引擎层于 2026-10-12 由原 `draw-{d3js,drawio,echarts,excalidraw,mermaid,plantuml}`
  六个独立技能整体内置而来，内容无损、形式按本技能惯例重表达，各引擎层的 `references/`、`scripts/`、
  `best-practices/` 等子树（部分层另含 `assets/`、`server/`）原样保留（其内部相对链接与自定位脚本随子树整体迁移，未打断）。
- 跨引擎**同名的 47 个 `.md` 文件经哈希比对无一内容相同**，全部已分化——实测口径（勿凭文件名判定重复）：
  `12-gantt-diagram.md` 在 mermaid 是 73 行、在 plantuml 是 1708 行；`layout.md` 是 69 行 vs 471 行；
  `content.md` 是 61 行 vs 345 行。因此它们**不是可去重的副本，而是同一主题的两份引擎专属实现**，
  各留在自己引擎层的 `references/{howto,guide,document}/` 内。
- 其中确有一部分是引擎无关的语义内核（如 GRASP 原则、建模方法论），**须逐文件 diff 才能分离**，
  不得按文件名批量搬移或合并；该分离与上移仍是**待办**，未完成前语义专章须到对应引擎层就地查阅，
  **不得据同名文件各自演化**（One Source Of Truth 风险已登记）。
- 本次内置的**能力继承与无损证据已落盘且可复核**：`references/merge-provenance.md`（逐引擎能力继承表）
  + `references/merge-provenance/<engine>.baseline.txt`（冻结事实基线），复核命令见该记录首行。

## 新增引擎时

- 新增引擎时：先补 routing-matrix 独占/矩阵行，再在 `references/types/<new-engine>/` 建引擎层，并在 SKILL.md 的 Engine Layers 表与其 description 补触发词