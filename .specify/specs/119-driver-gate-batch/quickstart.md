# Quickstart — Driver Gate Batch（10 scenarios）

Each scenario states the intended observable outcome after implementation; no scenario embeds an executable command, so this file ships no unexecuted command example. The stated outcomes are acceptance intent for later verification, not measured readings of a run.

1. **门① plan 尾 advisory**：seeded fixture（一份 `md-none` 契约 + 一份遗留命名空间契约）跑 plan 阶段预检 → 两条 `clause-form` advisory，分别点名路径、形态与条款数；decision 仍为 `pass`、exit 0；干净 `C-` 契约零 advisory。
2. **门① strict 不阻挡**：同一 fixture 以 `--strict` 运行 → `clause-form` 仍不阻挡（decision `pass`、exit 0），既有 `missing-path` 的 strict 升级行为不变。
3. **门① namespace 缺口**：含遗留两字母前缀形态条款的契约 → advisory 命名为 namespace 读取缺口并指向 `REC-080-03`，不报成「无条款形态」；`--stage requirements` 完全不扫描 contracts。
4. **门① 逐行豁免**：对一条 advisory 使用预检引擎既有的逐行豁免语法（CHECK:path:line 形态）→ 发现被豁免、waived 计入摘要，无新通道。
5. **门② TDD 切段**：结构契约测试抽取 `dispatch-recipes.md` 预算与分段节 → 新规则只在该节出现；阶段级 `run-turn-budget` 常数、包边界字面量与分解检查更严格上限的 owner 不变；脚本与 agent 模板零改动；源与 `.specify` 镜像字节一致。
6. **门③ 墙钟判死**：seeded 验证器事件流超过声明墙钟 → 该次派发判死（cause=wall-clock），契约测试断言段落声明的 U5 停环动作（状态脊 `stalled` + 四要素上送件；不消耗阶段重试）在场，回退行按基础短语 [[STR-002]] + 派发行 `cause` 字段入账（原因 wall-clock），无任何 kill/terminate 调用面（禁令断言 + 包含性：调用面按 SC-003 钉为发信号形态调用，`kill -0` 探针与禁令句排除，阴性对照可红）。
7. **门③ 无进展判死**：事件流自上次 verdict 起连续 N 个事件无 verdict → 同一判死生效（cause=no-progress）；恰在边界返回 verdict 的派发不判死。
8. **门③ 比率与零分母**：一个阶段内两次派发、一次判死 → fallback 率 = 1/2 且可由阶段记录复算；无任何验证器派发 → 率记 `not_evaluated`，不是 0。
9. **门④ 授权序列**：预算记录围栏内两条不同范围的授权（严格递增 seq）→ 审计按最新一条判定；只有遗留单值时读作一条隐式授权且裁决不变；缺日期/范围/槽位集、或 seq 重复/倒序的成员被点名，不静默忽略。
10. **门⑤ 复发计数**：同一观察出现在第二个检查点 → 该条目 `recurrence:` 为 2 且带 `promoted`/`parked` 处置；无计数的遗留检查点读作 1、历史文件未改；recurrence ≥2 无处置 → 下一次 U4 报违规并点名该观察。

## Containment check（贯穿全部场景）

闭合期的包含性判定按 `contracts/stability-containment.contract.md`：(a) 七项具名守卫套件测试文件（C-603 按路径枚举）与特性起始提交 `1d6a6a8e9` 逐字节一致；(b) 允许差异集按 C-602 由被编辑 owner 面机械导出并在六个源根下比对；(c) `tests/` 下只允许新增文件与声明的单一非守卫编辑 `tests/unit/test_pre_analyze_check.py`（C-604(c)）。整棵 tests 树全等不是闭合义务（EP-007 是规划期前提）。implementation 在代码改动前冻结名字级失败基线；闭合时 `run-tests.sh --names-out` 的名字级比较为零新增失败名。