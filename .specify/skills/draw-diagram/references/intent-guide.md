# 意图消歧与语义卡（draw-diagram 前门）

> 本文承载 SKILL.md Step 0 的 L2 细则：语义卡四槽、意图分类速查、用户后续输入与二次纠正的处置。路由判据 owner 是 [routing-matrix.md](./routing-matrix.md)；验收判据 owner 是 [quality-gate.md](./quality-gate.md)；本文件不复写。

## 语义卡（Step 0 产出，四槽）

| 槽 | 写什么 | 判据 |
|---|---|---|
| **目标** | 用户真实要的图或变更（新建 / 改图 / 复刻 / 比较 / 格式转换） | 能用一句话复述；含混时先问，不猜 |
| **对象与范围** | 要表达的系统/流程/数据范围、素材来源（文档/代码/已有图）、明确排除项 | 排除项与包含项同样明确；素材不足先补再建模 |
| **禁止项** | 用户明示不得触碰/不得采取的路径（如不得改语义、不得改已确认结构、不得换宿主） | 禁止项优先于后续任何路由或风格决策 |
| **可验收条件** | 逐条含 id、可观察结果与证据来源（manifest 轴、脚本报告、回读字段） | **退出码 0 本身不是验收**；验收由 [quality-gate.md](./quality-gate.md) 四轴兑现 |

- 必填语义（画什么、对象范围、是否有既有图/源文件）无法安全确定时，只问一个能区分意图的具体问题，不猜测；已知答案或已有素材可证实的不问。
- 语义卡在 Step 0 形成后随路由进入 LDM；阶段 1 末的 `semantic-freeze.json` 是它的冻结形态（[two-phase-loop.md](./two-phase-loop.md) §3）。

## 意图分类与易混淆速查

| 用户说的 | 容易误判为 | 实际路径 | 判断依据 |
|---|---|---|---|
| “把这张 drawio 转成 mermaid / 给现有图换个格式” | 重画一张新图 | [format-conversion.md](./format-conversion.md)：产物 → 回抽 LDM → 目标引擎 | 输入是已有产物；回抽只投影产物里有的，必丢项先告知 |
| “按这张图复刻一版 / 像素级一致” | 新建（fresh） | `fidelity_intent=reproduction` + `layout_policy=preserve`；先 [diagram-reading.md](./diagram-reading.md) 出 DRM | 有复刻源；`reproduction` 不得偷换成 `fresh` |
| “各引擎各画一版 / 比较一下哪种表达好” | 单引擎选型 | [routing-matrix.md](./routing-matrix.md) §5 比较模式（语义先冻结、几何不共享） | 用户明确要多引擎比较；单引擎请求不自动升级 |
| “优化一下排版 / 调好看点” | 自动获得重排授权 | `layout_policy=optimize` 仅在用户**明示授权**时成立；否则 `preserve`。**「优化一下排版 / 调好看点」本身不构成明示授权**——须用户明确表示可重排 / 可改布局才算 | [semantic-model.md](./semantic-model.md) § 布局授权；风格自治不是重排授权 |
| “画个甘特图，还要能自由拖版面” | 挑一个引擎硬画 | 诉求矛盾（plantuml 独占甘特 × 无自由版面）→ 一轮 `AskUserQuestion` 并列呈现 | [routing-matrix.md](./routing-matrix.md) §0.3 规则 4：冲突不静默 |
| “在钉钉文档里画一张可编辑流程图” | 本技能渲染并写入宿主 | 产物（如 `.drawio`）+ 宿主交接；宿主可编辑卡片由 `dingtalk-workspace` / `yuque-workspace` 写入与验收 | [two-phase-loop.md](./two-phase-loop.md) §5；本技能不操作宿主 |
| “做个能点击/筛选/联动的图表” | 默认静态图 | `interactivity_intent` 按 [semantic-model.md](./semantic-model.md) § 交互语义与验收取值；交付形态见 [delivery-contract.md](./delivery-contract.md) § D7 | 用户表达交互诉求；未表达则 `level: none` |
| “画一张员工分工 / RACI 表” | 架构拓扑 + 连线 | `diagram_class=ownership` + `ownership_matrix`（零边、双向索引）+ `check-ownership.py` | [semantic-model.md](./semantic-model.md) § 责任矩阵预设 |
| “颜色要表达含义 / 带图例” | 自由配色 | `encoding_plan`（≤5 语义色、一色一义）+ `legend_plan` 逐项覆盖 | [legend-mechanism.md](./legend-mechanism.md)；[semantic-model.md](./semantic-model.md) § 构图与样式五则 |
| “在已有源文件上改几处” | 全新绘制 | 改图：先读现有图/源，`preserve` 默认保留源几何与走线 | [diagram-reading.md](./diagram-reading.md)；[two-phase-loop.md](./two-phase-loop.md) §1 冻结契约 |

## 用户后续输入与二次纠正

同一会话里用户在本轮之后的补充、纠正、认可或拒收，都属于**当前意图的一部分**：先更新语义卡（目标 / 对象与范围 / 禁止项 / 验收条件），再决定是否重做或重新路由；不得沿用旧路由、旧参数或旧授权继续。

| 用户后续输入 | 判定 | 处置 |
|---|---|---|
| 补充素材/范围、补充已知路径、收紧格式 | 同一目标 | 更新语义卡与验收条件；已冻结语义需退回阶段 1 更新 `semantic-freeze.json` 再进阶段 2 |
| 否定/纠正上一结果（“不是这个”“语义错了”“别动 X”） | 同一目标 + 新禁止项 | 禁止项优先写入语义卡；结果降级为未完成（已有 manifest 时把被否定项写入 `unresolved`、对应轴不得写 `pass`；未出 manifest 则回执 `status` 不得为 `complete`）；不得用近似图或近似对象替代 |
| 认可结果并追加下一步（“按这版再出一张…”） | 目标扩展 | 前一步真实产物路径作后一步输入，按新意图从 Step 0 进入 |
| 换目标/换对象/新增渲染后端使用/扩大授权 | 新意图 | 重新路由；`optimize` 授权不继承、不外推；需要新的用户确认时先确认 |
| 明确验收拒收 | 结果未达预期 | 不宣称完成；按 quality-gate 硬失败 / partial 返修规则处置；可复用教训经 `improve-skills` 修订 |

判定依据与落点：语义卡见 [SKILL.md](../SKILL.md) Step 0；问题时刻命中见 [hit-index.md](./hit-index.md)；路由重选见 [routing-matrix.md](./routing-matrix.md)；验收见 [quality-gate.md](./quality-gate.md)。
