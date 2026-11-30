# Contract: verifier-dispatch-death（验证器派发判死）

**Feature**: 119 | **Spec**: `../requirements.md`
**性质**: 驱动义务契约。判死只作用于验证器子派发；不进入 watcher 判定，不杀进程。

**C-301** `skills/external/sdd-loop-driver/references/stage-prompts.md` § Independent Verification MUST 新增一段与「阶段增补读数（114）」同形的加粗引导段落，声明两项验证器子派发判死读数：单次派发墙钟上限（取值落在 10–15 分钟，精确值在该段声明一次）与「连续 N 个验证器事件无 verdict」（N 为正整数，在该段声明一次）。「验证器事件」的单位、verdict 事件的定义、事件流来源与墙钟起点 MUST 在同一段一并声明一次（本契约不复述其定义）。 (FR-009)

**C-302** 该段 MUST 把两项读数限定在验证器子派发层，并明写 watcher 判定/退出码以及 § U5 的阶段 deadline 与重试上限不变（取值归 U5 owner，本契约不复述）。 (FR-009/FR-013)

**C-303** 该段 MUST NOT 复述回退行形态的 owner（规范 owner 为 `skills/internal/analyze-artifacts/references/validation-and-report.md` § 5.5；`skills/internal/review-sdd-process/SKILL.md` § 5 为评审侧同形引用）；两处 owner 的括注只覆盖 `subagent unavailable`、没有开放原因槽，驱动只引用基础短语 [[STR-002]]，判死原因 `wall-clock` / `no-progress` 记录在派发行的 `cause` 字段（C-306），MUST NOT 声称由 owner 括注承载。 (FR-011)

**C-304** 任一触发时，驱动 MUST 判该次派发死亡并直接进入既有 U5 停环动作（状态脊 `stalled` + 四要素上送件；其余动作归 § U5 owner）；该停线 MUST NOT 消耗阶段重试计数，U5 步骤 1–2 对既有终止判定的重试路由不变；`Registry blocked` 是 closure 判定的落点状态、不在 U5 停环动作内，本契约不授予该转态；MUST NOT 新增状态脊监听字段。 (FR-010)

**C-305** 驱动 MUST NOT 向验证器进程发出任何 kill/terminate 信号；owner 文本 MUST 显式携带该禁令。该义务的证据 MUST 是包含性读数而非禁令记号在场，按 SC-003 钉死的调用面判定单位（发信号形态调用）执行：扫描 `skills/external/sdd-loop-driver/references/` 下全部参考文件，`kill -0` 存活探针（信号 0，不发出信号）与禁令句本身显式排除，读数 MUST 为零且扫描器 MUST 以合成阴性对照自证可红。 (FR-010)

**C-306** 该段 MUST 声明每次派发的读数载体：验证器每次子派发在该阶段的证据记录文件 `test-evidence/<stage>.jsonl` 中追加一行 `row_type: verifier-dispatch`（沿用既有 E3 文件命名；不改变预算审计的 E3 完整性成员集；E3 成员集不含 implement 时，implement 的 U4 同样落该文件），携带请求的墙钟上限、实际经过时间、自上次 verdict 起的事件数、结果（`verdict` / `dead`）、原因（`wall-clock` / `no-progress` / `na`）、死亡时的回退行与证据指针。 (FR-011/FR-012)

**C-313** 判死后驱动 MUST 以直接重读完成该次验证（由 U4 执行者在该次判死处置内、停线上送之前完成，结论经证据指针随上送件呈现），并记录基础短语 [[STR-002]] 与派发行 `cause` 字段（`wall-clock` / `no-progress`）；该回退是行为义务，不只是记录字段。 (FR-011)

**C-307** fallback 率 MUST 可由这些行复算：判死并回退的派发数 / 验证器派发总数；分母为零时 MUST 记字面量 `not_evaluated`，MUST NOT 写 0 或估计值。 (FR-012)

**C-308** 无进展判死 MUST 只消费验证器子派发自身的 verdict 事件流，MUST NOT 提升为 watcher 输入，也 MUST NOT 改写为阶段级 stream 增长规则；`skills/external/sdd-loop-driver/references/watch-model.md` § 3 的「进度与 raw 增长不参与判定」不变量逐字保留。 (FR-013)

**C-309** 宿主无法派发子代理的路径（`driver-u4` / `host-no-subagent`）MUST 留在本判死之外，不触发本读数。 (边界)

**C-310** 恰在墙钟边界返回的 verdict 以先到者为序：已持有 verdict 的派发 MUST NOT 被判死。 (边界)

**C-311** 结构契约测试 MUST 断言该段的关键记号（两项读数在场、墙钟值落在区间、N 为正整数、四项事件模型声明各在场一次（验证器事件单位、verdict 事件定义、事件流来源、墙钟起点）、U5 停环动作指针与不消耗阶段重试、no-kill 禁令、回退基础短语与派发行 `cause` 字段、`not_evaluated` 字面量），保持既有四条件逐字不变，并对段落唯一标记做散落守卫；并 MUST 含 C-305 的包含性断言（按钉死的调用面与排除项扫描全部驱动参考：零命中 + 合成阴性对照可红）；一个 seeded 验证器事件 fixture 与该测试 MUST 按已声明规则演示判死算术（原因与比率）。 (FR-022)

**C-312** `stage-prompts.md` 的源与 `.specify` 镜像 MUST 字节一致。 (FR-021)

## 可追溯性

| 条款 | FR | 测试（实现期） |
|------|----|----------------|
| C-301/C-302/C-303 | FR-009/FR-013 | 新结构契约测试 `test_verifier_dispatch_death.py`：段抽取 + 记号断言 + 四条件逐字 + 散落守卫 |
| C-304/C-305/C-306 | FR-010/FR-011 | 同测试：U5 指针、no-kill 包含性断言（发信号形态零命中 + 排除项 + 阴性对照）、读数载体声明 |
| C-307 | FR-012 | seeded 事件流 fixture + 比率/`not_evaluated` 算术 |
| C-308 | FR-013 | watch-model 不变量逐字断言 |
| C-309/C-310 | 边界 | 同测试的边界记号断言 |
| C-311 | FR-022 | 测试即证据行（含包含性断言） |
| C-312 | FR-021 | 镜像 parity 套件 |