---
id: "20261127T160745Z-skill-improve-skills"
unit_id: "skill:improve-skills"
unit_type: "skill"
run_id: "r20261128t0007z-draw-diagram-composition"
scope: "local"
probe: "skill-improve-skills-wrapup"
kind: "internal"
slice: "skills"
disposition: "processed"
partial: false
created: "2026-11-27T16:07:45Z"
summary: "改进 draw-diagram：用户五条绘图心得落为前门 owner（semantic-model 构图与样式五则 + 构建纪律 6 + 质量门 7），镜像同步、契约测试 64 绿、形状门既有超预算记例外（7415→7530）。观察：证据栈 collect 可用，但 39 条里构图相关仅 1 条且 Unobserved，证据不足以独立支撑缺陷，用户要求是唯一驱动；框架仓 git hook 反复打印"
disposition_reason: "intake:no-actionable-point (digest 2026-12-11)"
---

## Review
改进 draw-diagram：用户五条绘图心得落为前门 owner（semantic-model 构图与样式五则 + 构建纪律 6 + 质量门 7），镜像同步、契约测试 64 绿、形状门既有超预算记例外（7415→7530）。观察：证据栈 collect 可用，但 39 条里构图相关仅 1 条且 Unobserved，证据不足以独立支撑缺陷，用户要求是唯一驱动；框架仓 git hook 反复打印 daemon terminated（环境噪音，不影响提交）。

## Optimization Points
- 建议 improve-skills Step 3 补一句：用户显式给规则时证据栈只作旁证，候选以用户要求为主，避免为了凑证据把 Unobserved 当缺陷。token-efficiency：按摘要优先只读 evidence 的 summary/lane/state，未注入 lanes 原文。
