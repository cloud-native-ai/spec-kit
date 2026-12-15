---
status: active
created: 2026-12-15
updated: 2026-12-15
binding:
  owner: human
  owner_id: human
  origin: null
---

# Anchor: summarize-project-optimizer

## Objective

反复迭代优化 skills/summarize-project 技能定义（SKILL.md + references/），使其对真实项目生成的 总结报告达到用户预期——文本综述与 PlantUML 可视化图表并重、可溯源、单文件自包含。以 spec-kit 项目自身（.specify/ 工件）为基准输入，每代由最新技能定义在非交互模式下重新生成报告并加权评分 （图表质量 0.40 / 内容忠实 0.25 / 叙述质量 0.20 / 一致合规 0.15），达到 ≥ 0.85 即视为该轮达标； 最多 5 代，连续 2 代无提升则中止。图表质量优先级最高（当前主要痛点在可视化效果）。 胜出改动落回 skills/summarize-project/ 并双写同步 .specify/skills/summarize-project/。

## Success Criteria

1. **优化分类**：持续优化 + 淘汰（elimination）策略。单次 run 到阈值/上限即停；作为可复用团队多轮 re-run 逐代累积改进。改进落在 `skills/summarize-project/` 并双写同步 `.specify/skills/summarize-project/`。

## History

- 2026-12-15 — created.
