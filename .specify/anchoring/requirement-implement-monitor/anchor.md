---
status: active
created: 2026-12-15
updated: 2026-12-15
binding:
  owner: human
  owner_id: human
  origin: null
---

# Anchor: requirement-implement-monitor

## Objective

对指定的目标需求（run 输入：requirement key，如 034-evidence-infra；缺省时自动探测活跃需求或询问）， 持续监控其从规格到实现收官的整体过程。每 cycle 产出四项：①阶段进度判定（SDD 工件链 + 任务 勾选/DoD，附证据路径）②问题/偏离清单（约束违反、范围蔓延、工件失同步）③遗漏项清单 ④可操作建议。成功标准：四项产出齐全；High-Priority 误报率 < 20%（Post-Run Critique 累计）； 本 loop 对监控对象零写入（仅写本团队目录）。

## Success Criteria

None provided.

## History

- 2026-12-15 — created.
