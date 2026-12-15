---
status: active
created: 2026-12-15
updated: 2026-12-15
binding:
  owner: human
  owner_id: human
  origin: null
---

# Anchor: cws-workspace-cluster

## Objective

以 `/cws_work/spec-kit`（用户自己的 Harness 项目，快速迭代中）为受益方，对 workspace `folders` 中除 spec-kit 外的全部参考仓库做持续的只读分析：每 cycle 由 subAgent 并行分析各参考项目的 定位、架构特点与独到机制，产出①每仓特点档案 ②与 spec-kit 的能力对照 ③可采纳改进点清单 （每条注明来源仓库+证据路径+建议落点 spec-kit 的具体位置+采纳成本档位）④增量视角（相对上轮 新增/变化的洞察）。成功标准：四项产出齐全；每条改进点附来源证据路径且指向 spec-kit 的具体 落点；对全部被分析仓库零写入。

## Success Criteria

1. *成功标准**：四项齐全；每条改进点附来源证据路径且指向 spec-kit 具体落点；对全部被分析仓库**零写入**

## History

- 2026-12-15 — created.
