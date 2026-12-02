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
  "redraw", "image to diagram", "plantuml", "JSON可视化", "JSON数据图", "json diagram", "YAML可视化",
  "YAML显示", "yaml diagram", "配置可视化", "数据结构图", "salt", "图片转UML", "image to UML".
skill_id: "<SKILL:.specify/skills/draw-diagram/SKILL.md>"
classification: external
---

# 统一绘图入口（draw-diagram）

> **Concurrency obligation（执行义务，按指针抵达）**: this skill is an execution body — before the first real action, run the one-shot assessment (class → carrier → partition), default to concurrent execution for two or more independent units, and when serial name a reason code and record the `requested` / `effective` / `effective_reason` reading. Authored text: `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; class table: `shared/declarations/facts/concurrency-class.yaml`; reason codes: `shared/declarations/facts/serial-reason.yaml`; reading fields: `shared/declarations/facts/effective-concurrency.yaml`. This body restates none of their rules.

## Goal

- 用户只面对一个绘图入口；引擎差异由路由矩阵吸收
- 六个引擎层各自强调**独特能力**（独占图种、产物形态），不再追求全面性
- 产物可对照 LDM 验收（元素/关系/分组/产物形态覆盖）

## Dispatch Contract

前门层不维护任何引擎细节：语法、渲染脚本、schema、坑位全部归各引擎层自有。前门只持有：语义建模、
路由（含独占登记）、分派、覆盖验收。**两层各自编辑、互不复制**——这条边界不因两层现在同处一个
技能而消失：引擎层的文档不得上抄路由判据，前门不得下抄引擎语法。

**例外——共享渲染后端（环境特定）**：六引擎共用的渲染服务（`xuanji-render.aliyun-inc.com:9696-9701`）
是**跨引擎共享基础设施**，不属于任何单一引擎层，因此其**可用性 preflight 与自部署回退**由前门统一持有
（见 Step 2.5 + [./references/self-deploy-render-service.md](./references/self-deploy-render-service.md)）。
前门仍**不渲染**——请求经 `scripts/render-client.py` 发出（客户端契约见 quality-gate.md § 共享渲染访问）。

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
每个引擎层内部自带 `references/`（L5）、`scripts/`、`assets/`，相对路径与自定位脚本按引擎层根目录解释。
一次绘图请求按 L1→L5 五层推进，**每层只读它需要的那一层**（五层定义与当前落地状态见 [./references/progressive-disclosure.md](./references/progressive-disclosure.md)）。

## Workflow

### Step 1:  intake 与语义建模

1. 按 [semantic-model.md § 构建纪律](./references/semantic-model.md) 建模：带出处的上下文摘要先行，LDM 只从摘要与用户意图构建（**不臆造元素**）；schema 与覆盖检查见该文件 § Schema
2. 含多层结构的图**必须填 `weight_plan`**（档位与语义见该文件 § Visual Weights）；`interactivity_intent` 按 § 交互语义与验收落为 level + forms
3. 几何归属按 `layout_policy` 分流（owner：该文件 § 几何归属）；构图按 § 构图与样式五则
4. 复刻类请求保持 `fidelity_intent=reproduction`；`layout_policy` 与它独立（缺省 `preserve`，授权与冻结验收见该文件 § 布局授权）。不得改用 `fresh` 绕开语义保真，`optimize` 也不得改变复刻语义

### Step 2: 路由

1. **比较/探索模式先行**：用户要求「多引擎比较 / 各引擎各画一版 / 探索风格」→ 按 [routing-matrix.md](./references/routing-matrix.md) §5 的固定执行序进比较模式
2. **单引擎**：按 [routing-matrix.md](./references/routing-matrix.md) §0.3 的固定执行序（§0 轴剪枝 → §1 独占登记 → §2 图类矩阵 → §3 tie-break → §4 红线）；§1 命中即定引擎，不再比较
3. 仍歧义 → 一轮 `AskUserQuestion`（≤4 问）附推荐项；不得静默猜
4. **Preflight**：选定引擎（比较模式下为每个引擎）的入口文档存在（`references/types/<engine>/<engine>.md`）；缺失即响亮失败并列出可用引擎，不得即兴自渲染

### Step 2.5: 共享渲染后端 preflight 与自部署回退（环境特定）

> **⚠️ 环境特定**：本节的后端只存在于特定执行环境（消费方契约名 `xuanji-render.aliyun-inc.com`），**并非所有执行环境都能访问**；完整契约（端口、endpoint、preflight）、部署形态分析与逐步自部署流程的 owner：
> [./references/self-deploy-render-service.md](./references/self-deploy-render-service.md) § 2 / § 3，本节不复述。

> **硬规则（用户裁定 2026-11-27）：禁止公网渲染。** 任何引擎不得把图源、渲染请求或交付页资源发往公网：
> 渲染后端只允许 `xuanji-render.aliyun-inc.com`、私有地址或 localhost；共享后端不可达时唯一出路是自部署。
> 拒绝与禁用规则的执行细节见 self-deploy-render-service.md § 11。

1. 委派引擎渲染前按 [./references/self-deploy-render-service.md](./references/self-deploy-render-service.md) § 2 的单条 preflight 命令探测（比较模式逐引擎）；**纯 HTML 交互交付不经此后端**（交付契约 § D7.2）。
2. **可用** → 进入 Step 3；**不可用** → 按 § 2 提示并中断渲染委派，附「要不要考虑自部署?」；自部署按 § 3 选型、§ 8 写 hosts 收尾，此后从 preflight 直接命中。

### Step 3: 分派到引擎层

- 读选定引擎的入口文档 `references/types/<engine>/<engine>.md`，按其自身流程渲染；交接 payload = **SDS 文件路径** + 目标/输出要求 + **交付契约** + **质量门**（[delivery-contract.md](./references/delivery-contract.md) / [quality-gate.md](./references/quality-gate.md)），尽量 file-path-only handoff。**`weight_plan` 与 `interactivity_intent` 随 SDS 传递**（`level: none` 零交互义务），由引擎「强弱实现 / 交互实现」小节落地
- `layout_policy=optimize` 的 SDS **不带元素 box**；生成、冻结回填（注明引擎与版本）与 `preserve` 零偏离兑现见 [semantic-model.md § 几何归属](./references/semantic-model.md)
- 引擎脚本路径形如 `${SKILL_HOME}/references/types/<engine>/scripts/<script>`；交付三元组（**原生源** + **真实导出图** + **结果 manifest**）与 manifest 判据 owner：quality-gate.md；交付前跑 `python3 "${SKILL_HOME}/scripts/check-manifest.py" --manifest <交付目录>/manifest.json`，退出 0 才算 manifest 合格
- 比较模式按引擎单元各自执行（[routing-matrix.md](./references/routing-matrix.md) §5）；前门不渲染、不手改引擎产物、不改引擎脚本（**只加载选定引擎那一层**，不把其它引擎层文档读进上下文）

### Step 4: 验收与回报

1. **四轴分开验收，任一轴的 pass 不得代替另一轴**（最小检查集、硬失败、partial 返修上限与 manifest 的 owner：[quality-gate.md](./references/quality-gate.md) § 轴①–④ / § 最小质量门 / § 硬失败与返修）
2. **对照交付契约做验收**（[delivery-contract.md](./references/delivery-contract.md) 的 D6 自检表逐项；任一项不过 = 不覆盖）
3. 回报：产物路径、**选定引擎层** + 路由理由、LDM 摘要、**运行时条件**（未提供写「未提供」，不猜、不读凭据）；**manifest 未过 `check-manifest.py` 不得声称交付完成**
4. **执行记录与验收分轴**（denial 保留 `blocked_by_permission`）：运行记录用 `scripts/check-run-record.py` 校验，引擎回读入口用 `scripts/check-readback-contract.py` 验证（记录轴契约 owner：quality-gate.md § 执行记录与验收分离）

> **Fast Fail 实例指针**:本文件中"即停 / 即中止 / 不得静默降级"一类规则是快速失败纪律的既有**实例**;其判据与两份清单的唯一真源是 `.specify/shared/guidelines/fast-fail.md`(本文件引用它,MUST NOT 复述它)。

## Document Map

| 问题 | 读哪里 |
|------|--------|
| 独占登记 / 图类矩阵 / tie-break / 比较模式 | [./references/routing-matrix.md](./references/routing-matrix.md) |
| LDM schema / 构建纪律 / `weight_plan` / 构图五则 / 覆盖检查 | [./references/semantic-model.md](./references/semantic-model.md) |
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

- Canonical owner: `skills/external/draw-diagram/`（镜像 `.specify/skills/draw-diagram/` 由 sync-mirrors 生成，不手改）
- Own-run observation: 每次分派的路由命中（独占/矩阵/tie-break/问用户）、验收覆盖结果、重渲染次数
- Mutation route: `improve-skills`（路由错配、矩阵缺口、LDM 字段不足、引擎层语法/坑位均走此路由修订本技能）
- Validation route: 路由判定用 arena 账本历史案例回放；纪律类修订按 create-skills 压力测试法 RED-GREEN；
  **合并无损性**用 `references/merge-provenance.md` 首行的复核命令（退出 0 = 六引擎能力与事实仍在本技能内）
- Comparison signal: 同类请求的"问用户次数 ↓、重渲染次数 ↓、验收一次通过率 ↑"
- Escalation boundary: 引擎渲染缺陷不再外移到独立技能——记入 `skill:draw-diagram` 反馈单元，
  并在条目中**点名引擎层**（如 `engine: plantuml`），以便处置时定位到 `references/types/<engine>/`

## Evaluation Form(绘制评价单)

**定位与边界。** 本节承载用户对**已交付渲染结果**的 Evaluation Form(绘制评价单)，只处理用户主动给出的绘制评价；它不是 `## Feedback`，也不替代或改变该节的 agent 自省（完整边界与**引擎维度由条目内引擎名承载**的规则见 [./references/evaluation-form.md](./references/evaluation-form.md) § 定位与边界）。

**运行模式门。** 若 `${SKILL_WORKDIR}/.specify/` 不存在（standalone 模式）：本节保留交付时的一次性非阻塞征询与「无评价 = 未评价」规则，但**跳过全部反馈引擎读写**——不执行本节 probe 记录与 `--action list` 查询，用户评价仅保留在当次运行报告中；Spec Kit 项目模式按本节原文执行。

**触发与一次性征询。** 仅在 Step 4 已验收并回报实际交付的产物路径、选定引擎层、路由理由和 LDM 摘要之后，随该次交付附上一句非阻塞征询：`已交付渲染结果（引擎:<engine>）；如愿意，请评价这张结果是否准确、清晰且适合用途，或说明希望调整之处。` 不得在路由、渲染开始或中间结果时征询；不得等待回复、重复询问或因沉默降低交付结果。

**无评价 = 未评价。** 用户没有给出评价时，本次绘制的「用户评价」维度记为**未评价**——不得推导为满意、不创建评价条目、不调用反馈引擎，也不在后续回合追问；客观质量以 Step 4 的四轴结果为准。

**有评价。** 用户一旦主动给出评价，保留其原意，将 review 内容标为 `## Evaluation Form`，**在 review 首行记明 `engine: <engine>`**（这是评价结论回用到对应引擎层的定位依据，缺失即无法回用），并从评价中提取至少一条评价要点；随后以本节的 probe 记录（不是以 `wrap-up` probe 记录）把评价条目写入 `.specify/feedback/`（命令形态与 probe 语义见 [./references/evaluation-form.md](./references/evaluation-form.md)）。不得把本节记录与同次运行的 `## Feedback` 自省共用 `run_id`，也不得把用户评价改写为 agent 自评。

**处置、回用与传递边界。** 该条目进入既有的 `record→threshold→package→manual→mark-submitted` 链路，并由既有 feedback 处置流程持续标记为 `processed` 或 `ignored`；`processed` 时在 `disposition_reason` 中保留可执行结论。后续执行本技能前，查询本技能已处置的评价单并将适用结论用于语义建模、路由或验收（**含按引擎名筛选**；命令形态见 [./references/evaluation-form.md](./references/evaluation-form.md)）。

本节绝不自动发送任何内容。若记录结果的既有 threshold 机制要求提示，只能按既有协议给出一次非阻塞的手动打包/提交提示；本节自身的评价征询始终只有交付时的一次。

## Default Response
- `no_args` (session-or-status-summary): 以自然语言给出「Unified front door and single home of every diagram engine: builds a semantic logical-diag」的当前状态或可执行结果摘要；没有可汇总内容时如实说明；不打印 usage 矩阵。
- `unclear_input` (one-clarifying-question): 只提出一个能区分意图的具体问题（目标或范围二选一），不猜测执行；回答后按本技能声明的入口继续。
- `unattended` (honest-stop): 无人值守时如实说明缺少的输入与已完成范围后停止，不阻塞等待、不代为回答。

## Wrap-up

<!-- AUTO-GENERATED by probe-utils.py --action compile-embeds — truth source: .specify/shared/definitions/probe-definitions.md (## Handler / ## HandlerBinding) — fingerprint: 2845f5641171 — do not edit; edit the registry, then recompile -->

**Runtime-mode gate.** If `${SKILL_WORKDIR}/.specify/` does not exist, this skill is running in standalone mode (a non–Spec Kit deployment, e.g. a global agent skills directory) — skip this entire Wrap-up step: no engine call, no feedback entry.

1. Run Determination — `python3 .specify/scripts/python/run-determination.py --action determine --unit-id "skill:draw-diagram" --unit-type skill --run-id <RUN_ID> --complexity <COMPLEXITY>`；source args when available: `--session-file <SESSION_FILE> --session-rows <SESSION_ROWS> --tool <TOOL> --proxy-paths <PROXY_PATHS> --token-note <TOKEN_NOTE> --elapsed-ms <ELAPSED_MS> --elapsed-note <ELAPSED_NOTE> --names-current <NAMES_CURRENT> --names-baseline <NAMES_BASELINE> --declared-check <DECLARED_CHECK> --green-check <GREEN_CHECK> --red-first-refs <RED_FIRST_REFS> --collected <COLLECTED> --prev-user-turn-class <PREV_USER_TURN_CLASS> --unresolved-red <UNRESOLVED_RED> --red-source <RED_SOURCE>`
   尖括号为本轮运行时值——代入后照抄执行(占位 = 参数名去 --、转下划线、全大写;渲染集 = 引擎 manifest required + source,身份对已带实值)
2. Exec Quant — `python3 .specify/scripts/python/exec-quant.py --action collect --unit-id "skill:draw-diagram" --unit-type skill`；source args when available: `--run-id <RUN_ID>`
3. Feedback Record — `python3 .specify/scripts/python/feedback-utils.py --action record --unit-id "skill:draw-diagram" --unit-type skill --run-id <RUN_ID> --review <REVIEW> --points <POINTS>`
4. Threshold Notice — `.specify/shared/workflow/feedback-step.md` § "Threshold prompt protocol (canonical semantics for step 6)"
5. Token Reflection — `.specify/shared/workflow/feedback-step.md` § "Reflection procedure (the embedded step points here)"
6. Closeout — `.specify/shared/workflow/artifact-commit-step.md` § "The `## Close-out` step"
