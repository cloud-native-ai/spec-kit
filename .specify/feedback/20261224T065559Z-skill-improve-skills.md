---
id: "20261224T065559Z-skill-improve-skills"
unit_id: "skill:improve-skills"
unit_type: "skill"
run_id: "improve-skills-composite-methodology-20261224"
scope: "local"
probe: "skill-improve-skills-wrapup"
kind: "internal"
slice: "skills"
partial: false
created: "2026-12-24T06:55:59Z"
summary: "把 dingtalk-workspace 三层结构+superagent/subagent+overlay 核心设计固化为 improve-skills 内建方法论（非用户输入）：新增 references/composite-skill-optimization.md（Detection 判据/三层坐标系含术语划界/L1-L2-L3 优化流程/执行结构/有界评估-修正/overlay 编写规则/"
---

## Review
把 dingtalk-workspace 三层结构+superagent/subagent+overlay 核心设计固化为 improve-skills 内建方法论（非用户输入）：新增 references/composite-skill-optimization.md（Detection 判据/三层坐标系含术语划界/L1-L2-L3 优化流程/执行结构/有界评估-修正/overlay 编写规则/边界），SKILL.md 步骤2加检测+指针、Resources 登记；同轮瘦身抵偿使 controllable 5816→5792(delta -24)。3 个只读 qodercli 调研子代理并发(Recipe 7)+1 个独立 RED-GREEN 验证者(G1-G7 全 PASS)。契约测试零回归(排除他人预存 feedback-utils 漂移后失败集与 HEAD 基线相同)，improve-skills 镜像 parity 15/15，redline PASS。

## Optimization Points
- 复合技能三层方法论已内建为 improve-skills 默认能力：检测在步骤2、候选冻结前作为 standing candidate 提出；三层是技能内容/职责层(非 agent 派发链,深度仍2;非渐进加载 L0-L3)。token-efficiency：新增方法论正文全落 L2 参考文件,SKILL.md 仅检测一句+指针,且同轮把步骤5下推/步骤7接线两个复述 bullet 压缩为指针抵偿增量(delta -24),满足 pushdown 出口门禁1(预存超预算基线不得增长)。漂移登记用 added_markers 见证本次新增内容,旧 Feature083 marker 由 wiring 测试钉住。
