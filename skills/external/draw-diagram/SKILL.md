---
name: draw-diagram
description: |
  Unified front door and single home of every diagram engine: builds a semantic logical-diagram model (elements, relations, zones, layout/style/artifact/fidelity intent), then renders it through the best-fit engine layer carried inside this skill (d3js / drawio / echarts / excalidraw / mermaid / plantuml) via the routing matrix and exclusivity registry. Formerly six separate draw-* skills, merged with content preserved; the inheritance is re-verifiable via references/merge-provenance.md.
  统一绘图入口:先语义建模,再由本技能内置的引擎层渲染;六个引擎的语法、渲染与坑位归 references/types/<engine>/ 各自承载。
  Use when the user mentions "画图", "绘图", "画个图", "出图", "draw a diagram", "diagram", "图表",
  "架构图", "拓扑图", "流程图", "时序图", "状态图", "类图", "ER图", "甘特", "WBS", "思维导图", "线框图",
  "数据可视化", "复刻图", "图片重绘", or asks to draw/replicate any diagram — including a request that
  names an engine outright: "D3", "d3.js", "data visualization", "交互式图表", "interactive chart",
  "柱状图", "折线图", "散点图", "饼图", "力导向图", "树图", "热力图", "bar chart", "line chart",
  "pie chart", "force graph", "treemap", "heatmap", "面积图", "area chart", "气泡图", "bubble chart",
  "甜甜圈图", "donut chart", "数据仪表板", "dashboard", "SVG图表", "svg chart", "数据图形", "drawio",
  "draw.io", ".drawio", "mxgraph", "mxGraphModel", "mxGraph XML", "ECharts", "Apache ECharts",
  "数据图表", "雷达图", "仪表盘", "漏斗图", "K线图", "桑基图", "旭日图", "关系图", "状态机",
  "state machine", "gauge", "funnel", "sankey", "仪表板", "堆叠图", "stacked chart", "环形图",
  "平行坐标", "箱线图", "boxplot", "excalidraw", "手绘风格图", "手绘图", "手绘风", "白板图", "白板",
  "手绘架构图", "手绘流程图", "sketch style diagram", "hand-drawn diagram", "whiteboard diagram",
  "画个手绘风格的", "用 excalidraw 画", "excalidraw 场景", ".excalidraw 文件", "mermaid 转手绘",
  "mermaid 转 excalidraw", "生成 excalidraw", "excalidraw 渲染", "excalidraw 出图", "mermaid",
  "Mermaid图", "mermaid diagram", "architecture diagram", "UML图", "系统架构图", "画架构", "设计图",
  "组件图", "部署图", "包图", "系统设计", "活动图", "用例图", "状态机图", "模块图", "交互图",
  "sequence diagram", "class diagram", "component diagram", "deployment diagram", "activity diagram",
  "state diagram", "use case diagram", "package diagram", "工作分解结构", "甘特图", "gantt",
  "项目计划图", "进度图", "mindmap", "脑图", "实体关系图", "数据库设计", "数据建模", "表结构", "ERD",
  "entity relationship", "crow's foot", "C4", "C4图", "C4模型", "context diagram",
  "container diagram", "UI原型", "wireframe", "界面原型", "界面草图", "图片转图", "replicate diagram",
  "读取架构图", "读图", "分析现有图", "redraw", "image to diagram", "plantuml", "JSON可视化", "JSON数据图", "json diagram", "YAML可视化",
  "YAML显示", "yaml diagram", "配置可视化", "数据结构图", "salt", "图片转UML", "image to UML".
skill_id: "<SKILL:.specify/skills/draw-diagram/SKILL.md>"
classification: external
---

# 统一绘图入口（draw-diagram）

> **Concurrency obligation（执行义务，按指针抵达）**: this skill is an execution body — before the first real action, run the one-shot assessment (class → carrier → partition), default to concurrent execution for two or more independent units, and when serial name a reason code and record the `requested` / `effective` / `effective_reason` reading. Authored text: `.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation; class table: `.specify/shared/declarations/facts/concurrency-class.yaml`; reason codes: `.specify/shared/declarations/facts/serial-reason.yaml`; reading fields: `.specify/shared/declarations/facts/effective-concurrency.yaml`. This body restates none of their rules.

## Goal

- 六引擎统一路由；现有图先读，成图对照 LDM。
- PlantUML 初稿只提供语义、相对布局与走线依据，不作终稿视觉模板。

## Existing Diagram Reading（现有图读取）

- 已有图先产出并校验 `diagram-reading.json`（DRM），再构建 LDM；模型统一承载元素、关系、分组、几何、样式、证据、置信度与覆盖率。
- 六种原生格式用 `scripts/read-diagram.py`；图片、视觉型 SVG/PDF、原生失败或 partial 走多模态候选兜底。
- 不确定项只进 `ambiguities`；完整读取未通过不得保真复刻。契约、格式矩阵与命令见 [diagram-reading.md](./references/diagram-reading.md)。

## Dispatch Contract

前门层不维护任何引擎细节：语法、渲染脚本、schema、坑位全部归各引擎层自有。前门只持有：语义建模、
路由（含独占登记）、分派、覆盖验收。**两层各自编辑、互不复制**——这条边界不因两层现在同处一个
技能而消失：引擎层的文档不得上抄路由判据，前门不得下抄引擎语法。

**例外——共享渲染后端（环境特定）**：六引擎共用的渲染服务（`xuanji-render.aliyun-inc.com:9696-9701`）
是**跨引擎共享基础设施**，不属于任何单一引擎层，因此其**可用性 preflight 与自部署回退**由前门统一持有
（见 Workflow Step 2 preflight + [./references/self-deploy-render-service.md](./references/self-deploy-render-service.md)）。
前门仍**不渲染**——请求经 `.specify/scripts/render-client.py` 发出（客户端契约见 quality-gate.md § 共享渲染访问）。

## Engine Layers（六个内置引擎层）

| 引擎层 | 入口文档（L4） |
|--------|----------------|
| `d3js` | [./references/types/d3js/d3js.md](./references/types/d3js/d3js.md) |
| `drawio` | [./references/types/drawio/drawio.md](./references/types/drawio/drawio.md) |
| `echarts` | [./references/types/echarts/echarts.md](./references/types/echarts/echarts.md) |
| `excalidraw` | [./references/types/excalidraw/excalidraw.md](./references/types/excalidraw/excalidraw.md) |
| `mermaid` | [./references/types/mermaid/mermaid.md](./references/types/mermaid/mermaid.md) |
| `plantuml` | [./references/types/plantuml/plantuml.md](./references/types/plantuml/plantuml.md) |

各引擎层的独占长处与选型判据（独占登记、图类矩阵、tie-break）见 [./references/routing-matrix.md](./references/routing-matrix.md)；
每个引擎层内部自带 `references/`（L5）、`.specify/scripts/`、`assets/`，相对路径与自定位脚本按引擎层根目录解释。
一次绘图请求按 L1→L5 五层推进，**每层只读它需要的那一层**（五层定义与当前落地状态见 [./references/progressive-disclosure.md](./references/progressive-disclosure.md)）。

## Workflow

顶层五段：意图识别 → 素材收集 →（可选）选型 → 两阶段绘制 → 最终输出；绘制段两阶段多迭代，细则见 [two-phase-loop.md](./references/two-phase-loop.md)。

### Step 0: 意图识别 + 迭代预算

1. 判意图（新建/改图/复刻/比较）与宿主；缺目标先问一句。
2. **开工即规划迭代预算**：用户指定直接遵循，否则按复杂度×重要度选 preset（quick/medium/deep）并报一句；轮次上限/提前收敛/用尽即停见 two-phase-loop §2。

### Step 1: 素材收集

1. 现有图先 [读图](#existing-diagram-reading现有图读取) 校验 DRM；文档素材先抽摘要。
2. 素材不足先补再建模，不臆造。

### Step 2:（可选）选型与路由

1. **比较/探索模式先行**：独占登记不排斥比较；多引擎比较按 [routing-matrix.md](./references/routing-matrix.md) §5 执行。
2. **单引擎**：按同文件 §0.3 固定执行序；§1 命中即定引擎。
3. 仍歧义 → 一轮 `AskUserQuestion`（≤4 问）附推荐项；不得静默猜。
4. **Preflight**：引擎入口文档必须存在；缺失即响亮失败。共享渲染后端 preflight 见 [self-deploy-render-service.md](./references/self-deploy-render-service.md)（仅内部地址，禁公网渲染）。

### Step 3: 阶段 1 · 语义（带确认门）

1. 依 [构建纪律](./references/semantic-model.md) 从素材建 LDM。架构图：框只命名、边标动作；说明按 ID 外置；复杂文件树不入图。
2. 多层填 `weight_plan`，复杂图填 [`layout_blueprint`](./references/layout-blueprint.md)。颜色及框线/连线的虚实按[同一图例](./references/legend-mechanism.md)冻结。
3. 每轮产出可检查的语义清单（元素/关系/分组+来源），**间隙把语义问题合并成一次提问**；不为美观改语义。
   **阶段末跑布局探针**（骨架 .puml→渲染→抽 probe，见 [layout-probe](./references/layout-probe.md)）。
4. **阶段末确认门**：汇总未决语义问题向用户确认，全部解决后写 `semantic-freeze.json` 才进阶段 2（two-phase-loop §3）。

### Step 4: 阶段 2 · 风格（自治）

1. 分派引擎：读 `references/types/<engine>/<engine>.md`，以 **SDS+[交付契约](./references/delivery-contract.md)+[质量门](./references/quality-gate.md)** 分派；只加载该引擎层。
2. 按目标引擎重排网格、字号、配色、箭头与留白。继承已确认的结构和路由意图，不描摹初稿；按 preset 自主迭代。
3. `layout_policy`：`preserve`（默认保留原图）/ `optimize`（仅用户明示授权）；复刻不得改语义。
4. **视觉契约**：样式/层序/说明层隔离/同层对齐/走线空间（demand 须实测）/线线不重叠——见 [Document Map](#document-map)。
5. 交付三元组 = 原生源 + 导出图 + manifest；`check-manifest.py` 见质量门。

### Step 5: 验收与回报 + 宿主交接

1. 按 [./references/quality-gate.md](./references/quality-gate.md) 四轴、架构三项和 D6 验收；不以数量通过代替实物回读。
2. 回报：产物路径、选定引擎层 + 路由理由、LDM 摘要、运行时条件；manifest 未过不得声称交付完成。
3. **宿主交接**：产物交 `dingtalk-workspace`/`yuque-workspace` 写原生可编辑卡片（网页更新由 profiles-browsers）；本技能不操作宿主，验收归宿主技能。

> **Fast Fail 实例指针**:本文件中"即停 / 即中止 / 不得静默降级"一类规则是快速失败纪律的既有**实例**;其判据与两份清单的唯一真源是 `.specify/shared/guidelines/fast-fail.md`(本文件引用它,MUST NOT 复述它)。

## Document Map

| 问题 | 读哪里 |
|------|--------|
| 两阶段迭代与确认门 | [two-phase-loop.md](./references/two-phase-loop.md) |
| **布局探针**（PlantUML 布局→阶段 2 输入） | [layout-probe.md](./references/layout-probe.md) + `extract-svg-layout.py` |
| 默认样式·图层·说明层·对齐·走线·**线不重叠** | [style-preset.md](./references/style-preset.md)(含 `line.minGap`/`labelFill`)·[visual-layering.md](./references/visual-layering.md)·[grid-and-size.md](./references/grid-and-size.md)·[routing-space.md](./references/routing-space.md)；校验 scripts/ 下同名 check-*.py |
| 现有图读取 / 视觉兜底 | [./references/diagram-reading.md](./references/diagram-reading.md) + `scripts/read-diagram.py` |
| 独占登记 / 图类矩阵 / tie-break / 比较模式 | [./references/routing-matrix.md](./references/routing-matrix.md) |
| LDM schema / 构建纪律 / `weight_plan` / 构图六则 / **结构布局指导(S1 交互邻近·S2 接口外置/实现内收·S3 减少交叉)** | [./references/semantic-model.md](./references/semantic-model.md) |
| 人↔事分工 / 责任矩阵（RACI）预设 | [./references/semantic-model.md](./references/semantic-model.md) § 责任矩阵预设 + `scripts/check-ownership.py` |
| 复杂图布局蓝图；跨引擎颜色语义与标准图例 | [./references/layout-blueprint.md](./references/layout-blueprint.md)；[./references/legend-mechanism.md](./references/legend-mechanism.md) + `scripts/check-visual-encoding.py` |
| 可交互图表；交付形态与面向用户的文字规则 | [./references/semantic-model.md](./references/semantic-model.md) § 交互语义与验收；[./references/delivery-contract.md](./references/delivery-contract.md) |
| 质量门（四轴 / 硬失败 / manifest / 记录 / 回读 / 传输） | [./references/quality-gate.md](./references/quality-gate.md) |
| 渲染后端 preflight / 自部署（环境特定） | [./references/self-deploy-render-service.md](./references/self-deploy-render-service.md) |
| 引擎语法、渲染、坑位、脚本 | `references/types/<engine>/`（入口 `<engine>.md`） |
| 能力继承与无损证据 | [./references/merge-provenance.md](./references/merge-provenance.md) |
| 五层定义与落地状态 | [./references/progressive-disclosure.md](./references/progressive-disclosure.md) |
| 评价单命令形态 | [./references/evaluation-form.md](./references/evaluation-form.md) |
| 路由证据 | `${SKILL_WORKDIR}/.specify/knowledge/visualization-skill-selection.md` |

## Boundary Between the Two Internal Layers

- 公共部分（intake 摘要纪律、语义建模、路由、验收）只在前门层维护一份；引擎层正文强调独特能力与独占图种，路由判据由前门回答，引擎层不自行声明
- 新增引擎层的落点与联动清单：见 [./references/progressive-disclosure.md](./references/progressive-disclosure.md) § 新增引擎时
- 引擎层不得再声明自己的 `## Feedback` / `## Evaluation Form` / `skill_id`：这些是**技能级**生命周期面，
  合并后只有本技能一份（见下两节），引擎维度的信号由评价单与反馈条目内的**引擎名**承载

## Self-Improvement Contract

- Canonical owner: `.specify/skills/draw-diagram/`（镜像 `.specify/skills/draw-diagram/` 由 sync-mirrors 生成，不手改）
- Own-run observation: 每次分派的路由命中（独占/矩阵/tie-break/问用户）、验收覆盖结果、重渲染次数
- Mutation route: `improve-skills`（路由错配、矩阵缺口、LDM 字段不足、引擎层语法/坑位均走此路由修订本技能）
- Validation route: 路由判定用 arena 账本历史案例回放；纪律类修订按 create-skills 压力测试法 RED-GREEN；
  **合并无损性**用 `references/merge-provenance.md` 首行的复核命令（退出 0 = 六引擎能力与事实仍在本技能内）
- Comparison signal: 同类请求的"问用户次数 ↓、重渲染次数 ↓、验收一次通过率 ↑"；语义确认一次通过率、阶段 2 语义零变化率、迭代预算遵守率
- Escalation boundary: 引擎渲染缺陷不再外移到独立技能——记入 `skill:draw-diagram` 反馈单元，
  并在条目中**点名引擎层**（如 `engine: plantuml`），以便处置时定位到 `references/types/<engine>/`

## Evaluation Form(绘制评价单)

**定位与边界。** 本节只处理用户对已交付渲染结果的主动评价；不是 `## Feedback`、不替代 agent 自省；引擎维度由条目内引擎名承载（边界详见 [./references/evaluation-form.md](./references/evaluation-form.md) § 定位与边界）。

**运行模式门。** 若 `${SKILL_WORKDIR}/.specify/` 不存在（standalone 模式）：本节保留交付时的一次性非阻塞征询与「无评价 = 未评价」规则，但**跳过全部反馈引擎读写**——不执行本节 probe 记录与 `--action list` 查询，用户评价仅保留在当次运行报告中；Spec Kit 项目模式按本节原文执行。

**触发与一次性征询。** 仅在 Step 5 已验收并回报实际交付的产物路径、选定引擎层、路由理由和 LDM 摘要之后，随该次交付附上一句非阻塞征询：`已交付渲染结果（引擎:<engine>）；如愿意，请评价这张结果是否准确、清晰且适合用途，或说明希望调整之处。` 不得在路由、渲染开始或中间结果时征询；不得等待回复、重复询问或因沉默降低交付结果。

**无评价 = 未评价。** 用户没有给出评价时，本次绘制的「用户评价」维度记为**未评价**——不得推导为满意、不创建评价条目、不调用反馈引擎，也不在后续回合追问；客观质量以 Step 4 的四轴结果为准。

**有评价。** 用户一旦主动给出评价，保留其原意，将 review 内容标为 `## Evaluation Form`，**在 review 首行记明 `engine: <engine>`**（这是评价结论回用到对应引擎层的定位依据，缺失即无法回用），并从评价中提取至少一条评价要点；随后以本节的 probe 记录（不是以 `wrap-up` probe 记录）把评价条目写入 `.specify/feedback/`（命令形态与 probe 语义见 [./references/evaluation-form.md](./references/evaluation-form.md)）。不得把本节记录与同次运行的 `## Feedback` 自省共用 `run_id`，也不得把用户评价改写为 agent 自评。

**处置与回用。** 条目走既有 `record→threshold→package→manual→mark-submitted` 链路，处置标记 `processed`/`ignored`（`processed` 须在 `disposition_reason` 留可执行结论）；后续执行前查询已处置评价单并按引擎名筛选回用（命令见 [./references/evaluation-form.md](./references/evaluation-form.md)）。

本节绝不自动发送任何内容。若记录结果的既有 threshold 机制要求提示，只能按既有协议给出一次非阻塞的手动打包/提交提示；本节自身的评价征询始终只有交付时的一次。

## Default Response
- `no_args` (session-or-status-summary): 以自然语言给出「Unified front door and single home of every diagram engine: builds a semantic logical-diag」的当前状态或可执行结果摘要；没有可汇总内容时如实说明；不打印 usage 矩阵。
- `unclear_input` (one-clarifying-question): 只提出一个能区分意图的具体问题（目标或范围二选一），不猜测执行；回答后按本技能声明的入口继续。
- `unattended` (honest-stop): 无人值守时如实说明缺少的输入与已完成范围后停止，不阻塞等待、不代为回答。

## 产出物规则

源码≠交付物：交付物只呈现主题，源码/过程/待决说明入源码包，说明另出独立文档 → [D8/D5](./references/delivery-contract.md)。

## Wrap-up

<!-- AUTO-GENERATED by probe-utils.py --action compile-embeds — truth source: .specify/shared/definitions/probe-definitions.md (## Handler / ## HandlerBinding) — fingerprint: 92309d9f2697 — do not edit; edit the registry, then recompile -->

**Runtime-mode gate.** If `${SKILL_WORKDIR}/.specify/` does not exist, this skill is running in standalone mode (a non–Spec Kit deployment, e.g. a global agent skills directory) — skip this entire Wrap-up step: no engine call, no feedback entry.

1. Run Determination — `python3 .specify/scripts/python/run-determination.py --action determine --unit-id "skill:draw-diagram" --unit-type skill --run-id <RUN_ID> --complexity <COMPLEXITY>`；source args when available: `--session-file <SESSION_FILE> --session-rows <SESSION_ROWS> --tool <TOOL> --proxy-paths <PROXY_PATHS> --token-note <TOKEN_NOTE> --elapsed-ms <ELAPSED_MS> --elapsed-note <ELAPSED_NOTE> --names-current <NAMES_CURRENT> --names-baseline <NAMES_BASELINE> --declared-check <DECLARED_CHECK> --green-check <GREEN_CHECK> --red-first-refs <RED_FIRST_REFS> --collected <COLLECTED> --prev-user-turn-class <PREV_USER_TURN_CLASS> --unresolved-red <UNRESOLVED_RED> --red-source <RED_SOURCE> --feature <FEATURE>`
   尖括号为本轮运行时值——代入后照抄执行(占位 = 参数名去 --、转下划线、全大写;渲染集 = 引擎 manifest required + source,身份对已带实值)
2. Exec Quant — `python3 .specify/scripts/python/exec-quant.py --action collect --unit-id "skill:draw-diagram" --unit-type skill`；source args when available: `--run-id <RUN_ID>`
3. Feedback Record — `python3 .specify/scripts/python/feedback-utils.py --action record --unit-id "skill:draw-diagram" --unit-type skill --run-id <RUN_ID> --review <REVIEW> --points <POINTS>`
4. Threshold Notice — `.specify/shared/workflow/feedback-step.md` § "Threshold prompt protocol (canonical semantics for step 6)"
5. Token Reflection — `.specify/shared/workflow/feedback-step.md` § "Reflection procedure (the embedded step points here)"
6. Closeout — `.specify/shared/workflow/artifact-commit-step.md` § "The `## Close-out` step"
7. State Sync Notice — `.specify/shared/definitions/stateful-skill-definitions.md` § "State-Sync Notice at Execution End"
