# Contract: Assessment Engine and the Report Faces（engine-and-report）

**Feature**: 130-mieb-bounded-overdelivery → Feature 130 MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）
**FR 覆盖**: FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-011, FR-014, FR-015, FR-016, FR-017, FR-018, FR-023, FR-025, FR-026
**载体**: 引擎 `scripts/python/mieb-assessment.py`（镜像 `.specify/scripts/python/mieb-assessment.py`）；接口规则 owner `shared/definitions/script-interface-definitions.md`；共享 helper `scripts/python/script_interface_cli.py`；声明读取入口 `scripts/python/declaration_reader.py`

本契约固定单一引擎的 CLI 与接口面、三份输入文档的结构规则、候选评估顺序、证据解析、披露块、封闭报告 schema、只读与退出码。

## 条款

- **C-20** (one documented engine, no wrapper): 入口 MUST 是 `scripts/python/mieb-assessment.py`（镜像 `.specify/scripts/python/mieb-assessment.py`），单文件 Python ≥3.8 标准库只读脚本。旗标面：`--user-projection PATH`、`--agent-projection PATH`、`--candidates PATH`（三者必需）、`--json`、`--repo PATH`、`-h` / `--help`、`--version`；MUST NOT 交付 `/speckit.*` 命令或 skill 包装。`--repo` 缺省取 `declaration_reader.find_repo` 解析的仓库根，使框架源形状（`shared/…`）、本仓镜像形状（`.specify/shared/…`）与安装后的项目形状各自读到自己的声明层。**Red when**: 出现第二入口或包装；旗标集不同；引擎需要手工拼装查询或 LLM 步骤。(FR-011, FR-016)
- **C-21** (script interface contract satisfied): `-h` 与 `--help` MUST 输出逐字相同的帮助体，携带 usage、options、副作用（`none; reads the three input documents, the facts entry and evidence paths only; writes nothing`）与退出码含义；`--version` MUST 打印一行机器可读身份行，经 `scripts/python/script_interface_cli.py` 在运行期派生（源码无版本字面量）；每个旗标必须在任何读取之前作答；未声明选项 MUST 在任何动作前以非零（退出码 2）被拒、绝不静默忽略、绝不进入主动作——包括裸 `--` 之后的未声明选项（宪法 Principle XXI 第 2 条；按 `shared/definitions/script-interface-definitions.md` §4「`--` 之后的参数按脚本声明的约定处理」，本引擎声明的约定是 `--` 之后的未声明 `-*` token 同样按未声明选项拒绝，不依赖共享 helper `scripts/python/script_interface_cli.py` 在 `--` 处的扫描终止放行）；帮助体声明封闭退出映射 0 / 2 / 1 不用。**Red when**: 缺少必需帮助标签；版本字面量写进源码；未知选项（含裸 `--` 之后）进入动作、被静默忽略或以 0 退出。(FR-016, SC-003)
- **C-22** (the three input documents and their structural rules): `--user-projection` 携带 JSON 对象 `items` + `explicit_decisions`；`--agent-projection` 携带 JSON 对象 `items`；`--candidates` 携带候选对象 JSON 数组，候选对象字段恰为 `id`、`category`、`class`、`element`、`change`、`evidence`（仓库相对路径字符串数组，可为空）、`bearing`（除 `evidence` 外为非空字符串）。item 对象携带 `key`、`source`、`state`。未知键被忽略；缺失、空或错类型的必需字段、非数组顶层、重复候选 `id`、item 状态不在条目声明域内 MUST 判为结构缺陷 → 匹配的 `*-incomplete` 降级、退出 2。`element` 是否属于用户陈述范围在评估期判定（C-23），绝不作结构缺陷。畸形候选绝不成为拒绝。**Red when**: 缺失或错类型字段产出部分读数；额外键改变判定；重复 id 通过。(FR-016, FR-014, FR-018)
- **C-23** (deterministic evaluation order and dispositions): 候选 MUST 按输入顺序评估，首条匹配规则决定（1）结构良构（整轮降级，C-16）；（2）`class` 为 decision → `decision-not-eligible`；（3）category 在条目类别全域之外 → `outside-delta-set`；（4）element 不是 user 投影 items 的 key → `not-in-user-scope`；（5）element 列于 `explicit_decisions` → `reverses-explicit-decision`；（6）element 已被本运行内先前的接受占用 → `duplicate-element`（先前被拒候选不占用 element）；（7）无证据指针通过可解析谓词 → `no-grounding-evidence`；（8）category 不在该判决允许量内 → `beyond-category-allowance`；（9）已接受计数到达 cap → `beyond-step-bound`；否则 `accepted` 并按接受顺序带 `bound_index` 1…n。每个候选恰得一个 disposition（来自条目 `dispositions` 封闭集）；候选行值域闭合：`accepted` 行 `reason = null` 且 `bound_index` 按接受顺序为 `1…n`；`rejected` 行 `reason` 为上述一个拒绝令牌且 `bound_index = null`。已接受元素两两不同；超限候选被拒而非丢弃。**Red when**: 顺序或理由漂移；候选得到两个或零个 disposition；重复元素被静默合并；计数超过 cap。(FR-004, FR-005, FR-006, FR-007, FR-018)
- **C-24** (evidence resolution per candidate): 候选的 `evidence` 指针是仓库相对路径，逐个按 C-06 的单一可解析谓词判定；可解析者保留（排序去重），绝对路径、逃逸根、不可解析或不可读指针被丢弃。部分可解析列表 MUST 只保留可解析指针，且至少保留一个时被接受；被丢弃指针绝不回显。披露与 `grounding_evidence` 只携带保留指针。引擎只判可解析性；`bearing` 理由逐字回显并可评审，引擎不判其语义。**Red when**: 不可解析指针被回显为证据；零保留指针的候选被接受；混合列表被整体拒绝或被计入已丢弃指针；引擎尝试语义判定。(FR-008, FR-017)
- **C-25** (the disclosure block): 引擎 MUST 从读数派生并发射 `disclosure` 块：`applied_deltas`（每个已接受增量一行，按 `bound_index` 排序，字段 `candidate`、`category`、`element`、`change`、`evidence`、`bound_index`、`bearing`）与 `no_over_delivery`（恰在运行应用零增量且至少一个候选被拒 `no-grounding-evidence` 时为固定句 [[STR-001]]，否则为 null）。零已接受增量的读数携带空数组；该句不是错误态。运行自身的散文披露复用同一字段词汇。**Red when**: 已应用增量缺字段；固定句在非匹配运行形态出现或被转述；匹配形态缺固定句；披露与 disposition 不一致。(FR-009, FR-017, SC-004)
- **C-26** (one closed field set across both report faces): 缺省人读面与 `--json` 机器面 MUST 渲染同一封闭字段集：顶层键按序 `evaluation_state`、`verdict`、`degree`、`reason`、`grounding_evidence`、`candidates`、`disclosure`；每候选行键 `candidate`、`disposition`、`reason`、`category`、`class`、`element`、`change`、`evidence`、`bound_index`、`bearing`（`accepted` 行 `reason = null` 且 `bound_index` 为接受序 `1…n`；`rejected` 行 `reason` 为拒绝令牌之一且 `bound_index = null`）；披露键 `applied_deltas`、`no_over_delivery`；已应用增量行键 `candidate`、`category`、`element`、`change`、`evidence`、`bound_index`、`bearing`。`not_evaluated` 降级读数携带同一七键封闭字段集：`verdict` 与 `degree` 在位且为 `null`、`grounding_evidence` 与 `candidates` 为空数组、`disclosure.applied_deltas` 为空数组、`disclosure.no_over_delivery` 为 `null`。二次调用同输入 MUST 逐字节一致；任何调用不得持久化任何东西。人读面 MUST 按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者写作，字段标签沿用本封闭 schema 的键名。携带封闭 schema 之外字段（缺失、多余或次序不符）的读数，或 verdict/degree 配对与降级状态矛盾的读数，是 incomplete-reading 缺陷：报告面 MUST 拒绝渲染、在 stderr 点名称违规字段并以退出码 2 退出，绝不强行规整进 schema。**Red when**: 两面字段或值不一致；重复运行字节不同；写出报告文件或缓存；额外字段出现或被静默丢弃；出格读数被渲染。(FR-017, SC-008)
- **C-27** (deterministic, read-only, offline): 输出 MUST 不含时间戳、主机值、绝对路径或环境相关令牌；JSON 键有序且证据列表排序；引擎只读三份输入、facts 条目、证据路径与版本身份源；不写任何东西（无 store、缓存、历史、日志、索引或渲染产物）；不开 socket；跨工作目录与重复运行确定。**Red when**: 运行写出任何文件；打开 socket；两次运行不同；输出泄漏主机或绝对路径。(FR-015, FR-023, SC-003)
- **C-28** (exit codes): `0` 用于任何完成评估（不论判决与拒绝数）；`2` 用于降级评估、出格读数拒绝与用法错误（即输入错误状态）；`1` 刻意不用——机制无 finding 类，拒绝是 disposition 不是 finding。帮助体声明该封闭映射。**Red when**: 完成评估非零退出；降级评估退出 0；用法错误退出 1 或 0；帮助体与行为矛盾。(FR-016, FR-014, FR-015)
- **C-29** (scenario-observable output): 每个种子场景的可观测结局 MUST 是引擎读数加披露块：判决与 degree 读自读数，已应用增量行与无超量交付固定句读自披露；越权场景另须断言没有已拒候选落地改动（被拒候选不出现在 `applied_deltas`，且夹具 `user.json` 字节运行前后不变）。场景输入输出位于 `tests/fixtures/mieb/` 或批准的临时根 / 测试临时目录；任何场景不创建 store、缓存或历史条目。**Red when**: 场景断言散文而非读数字段；期望值从夹具而非引擎读数读出；场景写入夹具或临时根之外。(FR-025, FR-026)

## 可追溯性

| 条款 | FR / SC | 判定 |
|------|---------|------|
| C-20 | FR-011, FR-016 | 单入口单文件；旗标集；`--repo` 三形状解析 |
| C-21 | FR-016, SC-003 | 接口契约：help 体 / version / 未知选项 2（含裸 `--` 之后） |
| C-22 | FR-016, FR-014, FR-018 | 三输入结构规则；结构缺陷 → `*-incomplete` |
| C-23 | FR-004, FR-005, FR-006, FR-007, FR-018 | 九步评估顺序；一 disposition；唯一元素；不截断 |
| C-24 | FR-008, FR-017 | 可解析谓词；部分列表只留可解析；不回显被弃指针 |
| C-25 | FR-009, FR-017, SC-004 | 披露七字段；固定句二进制运行级规则 |
| C-26 | FR-017, SC-008 | 封闭字段集两面一致；出格读数拒绝并点名 |
| C-27 | FR-015, FR-023, SC-003 | 确定性、只读、离线；无路径/主机泄漏 |
| C-28 | FR-016, FR-014, FR-015 | 退出码 0 / 2，1 不用 |
| C-29 | FR-025, FR-026 | 场景可观测结局 = 读数 + 披露；越权零落地 |
