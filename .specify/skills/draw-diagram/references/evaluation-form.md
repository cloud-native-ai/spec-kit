# Evaluation Form（绘制评价单）——记录与查询命令形态

> Owner：命令形态与 probe 语义 + 处置/回用完整链路（§ 处置与回用）。行为规则（定位与边界、运行模式门、触发与一次性征询、「无评价 = 未评价」、不自动发送）owner 仍是 SKILL.md `## Evaluation Form`；本文件不复写。

## 定位与边界

本节是交付结果后的 Evaluation Form(绘制评价单)，专门承载用户对本次**已交付的渲染结果**的评价；它不是 `## Feedback`，也不替代或改变该节的 agent 自省。`## Feedback` 保持其既有的「不向用户征询」规则，本节只处理用户主动给出的绘制评价；**引擎维度由条目内的引擎名承载**。

## 处置与回用（完整链路）

评价条目进入既有的 `record→threshold→package→manual→mark-submitted` 链路，由既有 feedback 处置流程持续标记为 `processed` 或 `ignored`；`processed` 时在 `disposition_reason` 中保留可执行结论。后续执行本技能前，查询本技能已处置的评价单并将适用结论用于语义建模、路由或验收（含按引擎名筛选；命令形态见下）。本节绝不自动发送任何内容；threshold 机制要求提示时只按既有协议给一次非阻塞的手动打包/提交提示。

## 记录（有评价时）

随后以本节的 probe 记录（不是以 `wrap-up` probe 记录）：

```bash
python3 "${SKILL_WORKDIR:-.}/.specify/scripts/python/feedback-utils.py" --action record \
  --unit-id "skill:draw-diagram" --unit-type skill \
  --lifecycle-point evaluation-form \
  --run-id "<drawing-run-id>:evaluation-form" --feature "<feature-key-if-any>" \
  --review-file "<evaluation-form-review-file>" \
  --points-file "<evaluation-form-points-file>"
```

这会经 `skill-draw-diagram-evaluation-form` probe 把评价条目写入 `.specify/feedback/`。

## 查询（后续执行前）

```bash
python3 "${SKILL_WORKDIR:-.}/.specify/scripts/python/feedback-utils.py" --action list \
  --unit-id "skill:draw-diagram" --disposition processed --contains "Evaluation Form"
```