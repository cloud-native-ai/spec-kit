---
status: active
created: 2026-12-15
updated: 2026-12-15
binding:
  owner: human
  owner_id: human
  origin: null
---

# Anchor: draw-plantuml-optimizer

## Objective

持续提升 skills/draw-plantuml 技能对「复杂大型图表」的绘制质量——结构清晰、美观明确、 降低用户处理信息的心智负担。以 docs/diagrams/05-detailed.puml 为基准测试图，令加权评分 （美观 0.40 / 结构清晰 0.30 / 正确 0.20 / 心智负担 0.10）达到 ≥ 0.85 即视为该轮达标； 对复杂大图，美观度优先级高于其他维度。持续机制：可复现、可复盘，多轮 re-run 累积改进。

## Success Criteria

1. **持续性（continuous）**：这是一个**持续优化**目标。单次 run 到阈值/上限即停；作为可复用团队多轮 re-run，逐代累积改进技能指南。改进落在 `skills/draw-plantuml/references/guide/`（layout / style / content / syntax-reference），并同步到 `.specify/skills/draw-plantuml/`。

## History

- 2026-12-15 — created.
