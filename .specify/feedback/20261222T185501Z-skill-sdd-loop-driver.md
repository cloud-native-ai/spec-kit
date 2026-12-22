---
id: "20261222T185501Z-skill-sdd-loop-driver"
unit_id: "skill:sdd-loop-driver"
unit_type: "skill"
run_id: "r20261222T154500Z-136a"
scope: "local"
probe: "skill-sdd-loop-driver-cli-profile"
kind: "internal"
slice: "skills"
feature: "136-sdd-loop-efficiency"
feature_id: "136"
partial: false
created: "2026-12-22T18:55:01Z"
summary: "136-sdd-loop-efficiency completed full unattended chain requirements->clarify->plan->tasks->checklist->analyze->implement->review + U6 local merge to master (no push). Driver used bounded 240s watch w"
---

## Review
136-sdd-loop-efficiency completed full unattended chain requirements->clarify->plan->tasks->checklist->analyze->implement->review + U6 local merge to master (no push). Driver used bounded 240s watch windows with --deadline-grace 0 (zero host delivery-lag stalls, no auto-compaction), ran implement as 9 work packages with worktree-isolated parallel waves (effective=2) and 9 independent fresh-context verifiers, resolved 1 review-blocked loop (C-82 threshold label collision) and 135 cross-feature merge guards cleanly. Closure full suite new 0 / fixed 3, budget audit status=ok.

## Optimization Points
- 1. Driver 上下文卫生与监听窗口（token-efficiency）：本线 driver 全程把单次 watcher 工具输出限制在 2 行摘要（--window 240 --deadline-grace 0 使窗口严格按 240s 返回 RUNNING，避免 watch-target.sh 因 deadline-grace>0 扩展 window_end 至 deadline+grace 而被宿主工具超时转后台/延迟交付——这是 134 在 912k–932k 上下文遇到 35m40s+20m06s 监听交付滞后的直接工程诱因之一）。全程无 auto-compact 触发的延迟交付，监听空转约 0 分钟。
- 2. 并发写包与 verifier 流水（token-efficiency）：implement 对写域文件级不相交的写包在独立 child worktree+branch 用 fork stage-runner.sh 并行派发（Wave 1 wp02+wp03 与 Wave 2 wp04+wp06 实测进程重叠 effective=2），并在任一写包完成后立即启动其独立 fresh-context verifier 与下一包重叠（wp04 verifier 与 wp06 尾部重叠），相比 135 shared-tree 10 包串行 + 逐包串行 verifier 显著压缩关键路径。不并发但可流水重叠的验证窗口是低成本高回报的调度纪律。
- 3. 跨特性并行合入的测试交互（教训）：并行线 135 先合入 master 时带来了对共享文件/目录全快照钉住的新守卫（10 个 SKILL.md 只允许新增 135 指针句、agents/ 全目录字节摘要、非 135 spec 目录不得出现 owner 文件名字符串）。与 136 修改同一批 SKILL.md 和 agent 模板合法交叉。后续多线并行时，driver 应在 implement 前用 git worktree/merge-tree 预检 master 增量带来的全快照守卫，并在测试证据文件中避免原样转储含敏感文件名字面（OWNER_FILENAME）的失败堆栈到 .specify/specs/ 下（改为存放到已忽略的运行时 tmp 根），防止测试输出文件自身触发字符串扫描守卫。
- 4. 记录式硬门 no_open_rows 顺序（token-efficiency）：closure-acceptance-check 的 completion_conditions 要求被复跑树 tasks.md open=0，因此 close-out 任务行必须在候选树 C 提交前就标 [x]（C/B 两树同状态），本线首次在 C/B 后勾导致 115 U4 复跑 block 并无损 reset --keep 重落 C/B。建议在 implement 阶段骨架测试预算/收尾块中写明此顺序。
- 5. 派发前确定性护栏（token-efficiency）：driver 本地辅助脚本曾因内联 Python 变量名笔误在提示词文件未写出时调用 runner，造成 2 次 runner 立即 exit 1 空尝试（未消耗模型调用但多耗 watcher 轮次）；在本地脚本加入 prompt 文件存在非空断言（PROMPT_PREFLIGHT_ASSERT）后完全拦截。同理，flow-class-check.py 应按 worktree 内脚本路径调用，否则用主仓脚本查 worktree 新建 spec 会误报 owner-unavailable。
- 6. 驱动技能自身优化建议（scope: local）：sdd-loop-driver 手册可在 U3 监听参数处显式写明『同时传 --deadline-epoch 时给 --deadline-grace 0 以使 --window 按期返回，宽限观察由驱动在 TIMEOUT 后显式执行』，避免各线反复踩 window_end 被 grace_end 拉长的坑（134/本线均实测确认源码第 812 行条件）。
