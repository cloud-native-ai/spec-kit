---
id: "introspection-20261216T074125Z"
created: "2026-12-16T07:41:25Z"
status: "confirmed"
scope_filter: "disposition=open --limit 0 --format json (21 entries; framework hat; 5 inbound bundles digested separately)"
scope_entries: ["20261215T073716Z-speckit-team", "20261214T165046Z-skill-sdd-loop-driver", "20261214T164320Z-speckit-review", "20261214T162839Z-speckit-review", "20261214T161811Z-speckit-implement", "20261214T142129Z-speckit-analyze", "20261214T134351Z-skill-create-checklist", "20261214T133917Z-skill-create-tasks", "20261214T133118Z-speckit-plan", "20261214T131020Z-speckit-clarify", "20261214T130306Z-speckit-requirements", "20261211T094318Z-skill-sdd-loop-driver", "20261211T093236Z-speckit-review", "20261211T091052Z-speckit-review", "20261211T070619Z-skill-create-checklist", "20261211T065858Z-skill-create-tasks", "20261211T065057Z-speckit-plan", "20261211T063656Z-speckit-clarify", "20261211T063035Z-speckit-requirements", "20261211T033048Z-skill-manage-feedback", "20261211T033048Z-speckit-feedback"]
supersedes: ""
confirmed_at: "2026-12-16T07:49:39Z"
---

# Introspection Report: introspection-20261216T074125Z

范围: 本地库 21 条 open 条目（全部 kind: internal，external_count: 0）。本仓戴框架帽子，分流恒为 local-sink(...)。按主根因聚类为 7 个 Findings + 2 条 Excluded。

覆盖核算: 7 个 Findings 含 19 条成员，Excluded 含 2 条，合计 21 条且互不重叠。

## Findings

### F-01: driver 派发的阶段提示词未携带 run-determination 源参数，四轴恒 not_evaluated
- **根因**: driver 阶段派发载荷/提示词持有 run 身份与 session 源，却未把 `--session-file/--session-rows/--tool/--elapsed-ms/--token-note` 等传给阶段的 run-determination 调用；阶段只能如实记全轴 not_evaluated。同批次要根因: create-new-requirements.sh 在 driver 预建 branch 时会另推新号并 checkout 不同分支（缺 no-branch/pre-numbered 模式）；clarify 的 bilingual-expression-check `--path` 与 CWD 基准不一致、question cap 与 A-10 复扫行口径未声明。
- **证据锚点**: `templates/commands/analyze.md:65`（source args "when available" 清单）；`skills/external/sdd-loop-driver/references/stage-prompts.md:94`（Wrap-up 记账核验但无 source args 传递）。
- **成员条目**: 20261214T130306Z-speckit-requirements(成立), 20261214T131020Z-speckit-clarify(成立), 20261211T063035Z-speckit-requirements(成立)
- **分流决定**: local-sink(improve-skills / speckit-requirements 按方案归口)
- **优化方案**: driver stage dispatch 载荷传递已有 run/session 源（session-file、rows、tool、elapsed-ms、token-note）或显式声明 unavailable 原因；create-new-requirements.sh 加 no-branch / pre-numbered 模式供 driver 预建线；bilingual-expression-check 规范相对路径基准；clarify SKILL 明确 Feature Linkage 复扫行是否计入 5 问上限。
- **建议处置**: 20261214T130306Z-speckit-requirements:processed, 20261214T131020Z-speckit-clarify:processed, 20261211T063035Z-speckit-requirements:processed

### F-02: review 治理残项：Fact Impact Sweep 命中面、GATE-1 手挑派生、review 写面枚举、analyze deferred 无下游核对
- **根因**: Fact Impact Sweep 只按 token/literal、count、wording 搜索，未覆盖 byte-pinned 守卫与 closed wiring sets；GATE-1 用执行者手挑模块清单替代 targeted-set 机械派生；review 派发写面未授权 code-review.md / Latest Review 载体；analyze 的 deferred 项没有下游 disposition 核对。
- **证据锚点**: `skills/internal/create-plan/SKILL.md:145`（Fact Impact Sweep 三类事实）；`skills/external/sdd-loop-driver/references/stage-prompts.md:68`（写面只写 session/feedback 记账）。
- **成员条目**: 20261214T164320Z-speckit-review(成立), 20261214T162839Z-speckit-review(成立), 20261211T093236Z-speckit-review(成立), 20261211T091052Z-speckit-review(成立)
- **分流决定**: local-sink(improve-skills / speckit-requirements 按方案归口)
- **优化方案**: Fact Impact Sweep 增补 byte-pin 与 closed-wiring-set 两类命中；GATE-1 改用机械 targeted-set 派生；review 派发写面枚举 code-review.md 与 Latest Review 归属阶段；analyze deferred 项纳入下游 disposition 核对。附 125 线上游残余（SC-009 allowed-set 字面量、FR-014 --no-index 措辞、C-19/owner §2(c) 显式授权出口）交 requirements/plan owner。
- **建议处置**: 20261214T164320Z-speckit-review:processed, 20261214T162839Z-speckit-review:processed, 20261211T093236Z-speckit-review:processed, 20261211T091052Z-speckit-review:processed

### F-03: driver 阶段派发与收口序列构造缺陷（只读阶段 Wrap-up 缺失、两载体先翻转、U6 收尾序）
- **根因**: 驱动构造的阶段提示词遗漏只读阶段 Wrap-up 记账例外（靠驱动者 WRAPUP-DEFERRED 补跑兜底）；Implement 阶段两载体先于 closure 读数翻转；U6 registry 收尾顺序与 stage sentinel 不一致；另伴随 watch-target 窗口扩展 bug、digest 测试非密闭、GATE-1 模块清单盲区、*.log 不入库观察。
- **证据锚点**: `skills/external/sdd-loop-driver/references/stage-prompts.md:94`（WRAPUP-DEFERRED 时驱动者补跑）；`skills/external/sdd-loop-driver/references/stage-prompts.md:68`（只读阶段 Wrap-up 记账必需）。
- **成员条目**: 20261214T142129Z-speckit-analyze(部分成立), 20261214T161811Z-speckit-implement(部分成立), 20261214T165046Z-skill-sdd-loop-driver(成立)
- **分流决定**: local-sink(improve-skills)
- **优化方案**: driver stage prompt 内置只读阶段 Wrap-up 记账例外；Implement 载体翻转后于 closure 读数；统一 U6 registry 收尾序；修 watch-target 窗口扩展 bug；digest 测试隔离 runs 根；GATE-1 机械派生；明确 *.log 的入库/忽略策略。
- **建议处置**: 20261214T142129Z-speckit-analyze:processed, 20261214T161811Z-speckit-implement:processed, 20261214T165046Z-skill-sdd-loop-driver:processed

### F-04: 阶段门禁噪声与模板面摩擦（intentionally-absent 路径无豁免清单、overlap 过采集、占位符触发 advisory）
- **根因**: pre-analyze-check 对计划内未存在路径反复报 advisory，缺 spec 声明的 intentionally-absent waiver 清单；overlap-check 将 feature-ref 全部反引号路径当交付声明（非交付标注亦被算入）；tasks 模板 Format 段方括号占位符被读成非具名 blockedBy token；plan 阶段派生 pin、stale pin、clause-ref 解析精度不足。
- **证据锚点**: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:99`（STAGES 与检查面）；`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:1360`（apply_waivers 仅逐 finding key 的 --waive）；`skills/external/sdd-loop-driver/scripts/overlap-check.py:79`（declared_paths 收集）。
- **成员条目**: 20261211T063656Z-speckit-clarify(成立), 20261211T065057Z-speckit-plan(成立), 20261211T065858Z-skill-create-tasks(成立), 20261214T133118Z-speckit-plan(成立), 20261214T133917Z-skill-create-tasks(成立)
- **分流决定**: local-sink(improve-skills / speckit-requirements 按方案归口)
- **优化方案**: 引入 spec 声明的 intentionally-absent waiver 清单（或 checker 跳过 Format 段）；overlap-check 只读 delivery-roots 声明；tasks 模板占位符改写；FIS sweep hint 前移 + stale-pin 定期检查；plan/clarify 工具路径规范化；次要根因保留 run-determination 源参数缺失（见 F-01）。
- **建议处置**: 20261211T063656Z-speckit-clarify:processed, 20261211T065057Z-speckit-plan:processed, 20261211T065858Z-skill-create-tasks:processed, 20261214T133118Z-speckit-plan:processed, 20261214T133917Z-skill-create-tasks:processed

### F-05: checklist 阶段工具链缺口（pre-analyze 无 checklist operator、anchor 预检缺失、冻结基线方向未写明）
- **根因**: pre-analyze-check 的 `--stage` 只接受 requirements/plan/tasks，checklist 阶段无 operator（usage error）；checklist 写作依赖人工锚点预检；frozen-baseline 的差集方向（after minus baseline）未在 FR/SC 侧写明。
- **证据锚点**: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:1475`（stage choices）；`skills/external/sdd-loop-driver/scripts/pre-analyze-check.py:99`（STAGES 无 checklist）。
- **成员条目**: 20261214T134351Z-skill-create-checklist(成立), 20261211T070619Z-skill-create-checklist(成立)
- **分流决定**: local-sink(improve-skills)
- **优化方案**: 将 checklist 纳入 pre-analyze operator 或在阶段派发/技能正文写明工具覆盖边界；checklist 技能增写前 anchor pre-check；requirements 模板写明基线差集方向。次要: token-efficiency 计数程序化、same-author detection 说明。
- **建议处置**: 20261214T134351Z-skill-create-checklist:processed, 20261211T070619Z-skill-create-checklist:processed

### F-06: driver 自迭代观察：tier 可比性 / 基线漏检慢测
- **根因**: 两槽位 tier 不一致使基线漏检慢测红；无 tier 可比性读数与守卫。
- **证据锚点**: `skills/external/sdd-loop-driver/scripts/audit-test-budget.py`（grep 无 tier 读数）；`scripts/bash/run-tests.sh`（tier 选择）。
- **成员条目**: 20261211T094318Z-skill-sdd-loop-driver(成立)
- **分流决定**: local-sink(improve-skills)
- **优化方案**: audit-test-budget 增 tier 可比性读数 + 守卫；统一两槽位 tier；其余观察（验证器 verdict 路径、review 写面、observer disabled）按 spine 逐条处置。
- **建议处置**: 20261211T094318Z-skill-sdd-loop-driver:processed

### F-07: five-layer-alignment 团队运行与 goal-utils binding 缺口
- **根因**: goal-utils `create_goal` 不写 binding block，`_resident_definitions` 只 glob `*/goal.md` 漏 `anchor.md`（backfill-bindings 修不到 anchor）；团队运行 reporter seat 未派发、summary refresh 被时间盒跳过、S3 记录 3 条异常（per-finding reopening 缺列、cleanup --check obstruction 未入册、D3-F004 子计数不准）。
- **证据锚点**: `scripts/python/goal-utils.py:2589`（_resident_definitions glob */goal.md）；`scripts/python/goal-utils.py:1178`（create_goal 不写 binding）；`.specify/studies/five-layer-alignment/remediation-status.md`。
- **成员条目**: 20261215T073716Z-speckit-team(成立)
- **分流决定**: local-sink(improve-skills / speckit-requirements 按方案归口)
- **优化方案**: goal-utils create/backfill 覆盖 anchor.md 的 binding 写入（或 bind 支持缺失补齐）；团队运行把 reporter seat 与 summary refresh 纳入时间盒；S3 异常补列 per-finding reopening condition、cleanup --check obstruction、子计数口径。
- **建议处置**: 20261215T073716Z-speckit-team:processed

## Excluded

- 20261211T033048Z-skill-manage-feedback — 消化运行记录（仅 backlog 计数观察，无待办缺陷）
- 20261211T033048Z-speckit-feedback — 消化运行记录（本条自述无可执行点）
