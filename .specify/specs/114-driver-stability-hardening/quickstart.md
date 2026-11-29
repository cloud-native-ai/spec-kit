# Quickstart — Driver Stability Hardening（6 scenarios）

1. **合并树红 → 翻转前阻断**：seeded 仓中守卫仅于合并树变红；运行整合收尾 → 集成记录 `verdict=blocked`，`new_failures` 点名，状态不翻转。
2. **状态门缺失 → U4 拒绝**：implement 产物存在但详情仍 `Planned` → U4 判未完成，点名两载体当前值。
3. **评审区间缺失 → fail-closed**：review 无记录 base/head → `git-delta-review.sh base --spec` 退出 2 的读数入记录，不猜基准。
4. **U1 歧义 → 具名停线**：两个候选 spec 目录 → 停线并列出候选，不择一。
5. **运行期记录卫生**：一次含合并备份的运行结束 → `git status --porcelain` 为空；备份位于 `.specify/.tmp/sdd-loop/` 且处置路径被点名。
6. **归属信封**：`stage-runner.sh --run-id r...` → pid/status/heartbeat 含 `run=`，watcher `attribution=own`；不带 `--run-id` → 旧格式，既有 watcher 测试不变。
