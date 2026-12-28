---
id: "20261224T063555Z-skill-improve-skills"
unit_id: "skill:improve-skills"
unit_type: "skill"
run_id: "improve-skills-self-iteration-20261224"
scope: "local"
probe: "skill-improve-skills-wrapup"
kind: "internal"
slice: "skills"
partial: false
created: "2026-12-24T06:35:55Z"
summary: "把 dingtalk-workspace 优化实践的经验落地到上游 spec-kit improve-skills：loop-playbook 新增权威层一致性扫描（7 处漏改实证）、独立验证者证据可达性（内联基线/探测预算/UNVERIFIED 纪律）、锚点 slug 卫生、门禁工具自扫夹具假阳性四条；redline-check.py 新增声明式 scanner-fixture 豁免（带理由、报"
---

## Review
把 dingtalk-workspace 优化实践的经验落地到上游 spec-kit improve-skills：loop-playbook 新增权威层一致性扫描（7 处漏改实证）、独立验证者证据可达性（内联基线/探测预算/UNVERIFIED 纪律）、锚点 slug 卫生、门禁工具自扫夹具假阳性四条；redline-check.py 新增声明式 scanner-fixture 豁免（带理由、报告不静默、--file-only 永不豁免），14/14 回归含 3 个安全反向用例；镜像 byte-identical；契约测试失败集与 HEAD 基线 diff 为零回归。

## Optimization Points
- shape 门禁例外：HEAD 基线已 5818/5000 超预算（slim-recommended），本轮 SKILL.md 净增约 -2 token（5816），细节全部落 L2；上游仓 conftest 需 python3.14（系统 3.9 报 TypeError），契约测试用 /opt/homebrew/bin/python3.14 跑通。
