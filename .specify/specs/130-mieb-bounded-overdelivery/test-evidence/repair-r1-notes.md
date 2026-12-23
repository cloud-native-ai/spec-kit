# repair-r1 notes — 130-mieb-bounded-overdelivery (analyze 回环 1 联合修复)

- line: `130-mieb-bounded-overdelivery` / run `r20261218T024002Z-130a` / stage `repair-r1`
- inputs: `test-evidence/analyze/a1-findings.md`、`a2-findings.md`、`a3-findings.md`；12 份 verdict（`130-…-analyze-*.verdict.json`）
- scope: confirmed C/H 11 条全部处置；a1-F006 验证降级 MEDIUM（顺手未修，具名延后）；其余 MEDIUM/LOW 未验证，除列出的顺手修复外均具名延后。
- write face: `requirements.md` / `plan.md` / `data-model.md` / `contracts/` (4) / `tasks.md` / `quickstart.md` / `feature-ref.md` / `research.md` / `test-evidence/repair-r1-gates.txt` / 本文件。未触碰宪法、instructions、模板、源码、checklists、journal、129 及更早 spec。

## 1. 11 条确认 C/H 的处置

| ID | 处置 | 修改位置 |
|----|------|----------|
| a1-F001 | 在需求层授予 fail-closed 降级词汇豁免：facts 条目自身缺失/不可读/不完整/越域而不能提供理由集时，`FALLBACK_STATE` / `FALLBACK_FACTS_REASONS` 两行词汇块命名 `not_evaluated` 与四条 `facts-*` 理由，绝不咨询于已评估路径；与 PA4 / C-17 / I-12 / T009/T021 对齐（同步修掉「仅"不可读"」的窄化措辞）。 | requirements FR-011、FR-014、SC-002；contracts C-13/C-16/C-17；data-model I-12/E-2；plan PA4；tasks T009/T020/T021；research D-4；quickstart S-6 |
| a1-F002 | 统一 `duplicate-element` 触发域为「先前接受占用」：仅先前候选已被接受时后者被拒；先前被拒候选不占用元素、不触发 `duplicate-element`；同步 Edge Cases / FR-018 / SC-006 / C-23 / E-9 / 任务措辞。 | requirements Edge Cases L225、FR-018、SC-006；contracts C-23；data-model E-9 行 5；tasks T023 |
| a1-F003 | FR-029 声明目标集补齐：新增 `.specify/instructions.md`（生成器重生成实况；兼容文件为符号链接无独立路径）、生命周期载体两处（`.specify/features.md` 130 行与详情，仅状态迁移/注记）、明确 `tests/` 含五个新增守卫 + `tests/fixtures/mieb/` + Fact Impact Sweep 的 3 个 affected 既有钉值测试；C-46 同步加入 `.specify/instructions.md`；SC-010/SC-007/FR-019 引用对齐。 | requirements FR-029、FR-019、SC-007、SC-010；contracts C-46；plan Expected Artifact Set 已含对应成员（无需改动成员集） |
| a1-F004 | SC-011 改为状态机措辞（建立时 `Draft`，随后按 owner 状态机迁移；当前 `Planned`，实现完成时 `Implemented`）；FR-002 与 US8 验收场景同变。状态载体现值与 plan/tasks 现有陈述一致。 | requirements FR-002、US8 场景 3/摘要、SC-011 |
| a1-F005 | 定义降级读数一致形态：封闭七键全在位，`verdict`/`degree` 为 `null`、`grounding_evidence`/`candidates` 为空数组、`disclosure.applied_deltas` 为空数组、`disclosure.no_over_delivery` 为 `null`；FR-014 由「不携带判决与 degree」改为「不携带判决值或 degree 数值，键在位取 null」。同步修掉 C-16 的扁平行/缺 `grounding_evidence`（a3-F003）。 | requirements FR-013、FR-014、FR-017、SC-008；contracts C-16、C-26；data-model I-1；tasks T020、T030；quickstart S-6 |
| a2-F001 | T-001 重述真实互斥极点：pole_a = FR-015 零落盘/不联网；pole_b = 历史读数可独立打开/渲染独立演进所要求的读数落盘（与 FR-015 互斥）。所选方案满足 pole_a、放弃 pole_b；六字段与 SC-008 Source 映射保持。 | plan T-001 |
| a2-F002 | T-002 重述互斥极点：pole_a = FR-009 不可改写；pole_b = 可轮换协议配置须归 facts 条目（与不可改写互斥）。所选方案满足 pole_a、放弃 pole_b；六字段与 SC-004 Source 映射保持。 | plan T-002 |
| a2-F003 | T-003 重述互斥极点：pole_a = FR-019/A-12 同趟抬升预算常量；pole_b = 共享编辑面约束（生成器与 7 条既有特性共享，应经独立裁定修改，与同趟抬升互斥）。所选方案满足 pole_a、放弃 pole_b；六字段与 SC-007 Source 映射保持。 | plan T-003 |
| a2-F004 | 闭合候选行值域：`accepted` 行 `reason = null` 且 `bound_index ∈ 1…n`（按接受序）；`rejected` 行 `reason` 为 E-9 拒绝令牌之一且 `bound_index = null`；同步 I-8、E-9、E-10、候选行十键、FR-017/018、SC-008、C-23/C-26、quickstart、tasks。 | data-model E-9/E-10/I-8；requirements FR-017、FR-018、SC-008；contracts C-23、C-26；quickstart S-1；tasks T023、T030 |
| a3-F001 | 按宪法 Principle XXI 第 2 条改写：未声明选项（含裸 `--` 之后）MUST 在任何动作前以非零（退出码 2）被拒、绝不静默忽略、绝不进入主动作。按 `script-interface-definitions.md` §4「`--` 之后的参数按脚本声明的约定处理」，本引擎声明的约定 = `--` 之后的未声明 `-*` token 同样按未声明选项拒绝；引擎须在共享 helper 的 `--` 终止扫描之外补充检查。 | contracts C-21（含 Red when 与追溯行）；tasks T017、T010；requirements Edge Cases L234、FR-016、SC-003；plan Summary、Constitution Check XXI |
| a3-F002 | 采用「成员集合与封闭域不一致 → `facts-invalid`」读法：C-16 明确 `*-incomplete` 仅限结构缺陷（必需键缺失/为空/错类型或顶层形状不符），`facts-invalid` 覆盖未知/多余成员、非整数、越界阈值/上限以及声明成员集合与封闭域不一致（缺失必需成员或含多余成员，如两/四成员判决列表）。C-41/T039/T004/plan 既有 `facts-invalid` 期望保持不变并显式对齐。 | contracts C-16、C-41；data-model E-2 verdicts 行、I-12、E-12；requirements FR-011、FR-014；tasks T004、T039、T020/T021；quickstart S-6；plan EAS 既有陈述已一致 |

## 2. 顺手闭合的 MEDIUM/LOW（未验证发现，仅与修复面同域、零扩围）

- a1-F008（`bound_index` / accepted `reason` 值域）：随 a2-F004 闭合。
- a1-F009（「输入错误状态」与退出码 2 映射未闭合）：FR-016 把退出码 2 明确定义为「降级评估、出格读数拒绝或用法错误（统称输入错误状态）」；C-28、SC-003 同步。
- a1-F010（FR-019 raise rule 移动指代 / 重钉集合）：FR-019 与 A-12 改「按生成器记录的 Feature 113 raise rule」，并点名 3 个 affected 既有钉值测试；SC-007 同变。
- a1-F012（`evaluation_states` 所有权缺位）：FR-011 的 facts 条目域列表加入「求值状态域（`evaluation_states`）」。
- a2-F005（E-11 `no_over_delivery`「否则缺席」）：改为「否则为 `null`（键在位，不缺席）」；C-06 同句改为「否则不发射（`disclosure.no_over_delivery` 为 `null`，键在位）」。
- a2-F006（C-48 在 feature-ref 不可观测）：feature-ref SC 表后加「条款覆盖说明」（C-48 仅绑 SC-009/SC-005，无 FR 绑定；34+1=35）。
- a2-F007（I-10「degree 仅是 agent 投影的函数」）：限定在 `evaluated` 状态，降级时 null；C-13 同步。
- a2-F008（PA6 锚点）：改为 `data-model.md` E-9 / E-10。
- a2-F009（PA1…PA12 陈旧区间）：改为 PA1…PA13。
- a2-F010（D-10 把 F-4 列为命中）：改为 F-5/F-6/F-7（F-4 零命中）。
- a2-F011（Re-check 标签层级）：改为「候选行十键、已应用增量行七键」。
- a3-F003（降级形态嵌套/字段缺失）：随 a1-F005 的 C-16/C-26/T020 同步闭合。
- a3-F006（契约头部 FR 覆盖低于正文）：四份契约 `**FR 覆盖**` 头部补齐至与正文 citation 并集一致（owner+FR-018；declarations+FR-005；engine+FR-004/005/006/007/023）。
- a3-F009（C-41 cap 腿称「观察判决改变」）：改为「观察期望结局改变——阈值腿判决改变（small → bounded-max），cap 腿 disposition 改变（accepted → beyond-step-bound），判决不变」；T039 同步。

## 3. 具名延后（deferred，不阻断本轮）

- a1-F006（MEDIUM，降级：出格读数拒绝路径的需求层接缝未定义；plan PA7/T010/T032 已以变异引擎副本可构造）— deferred。
- a1-F007（八类拒绝理由优先序未在 requirements 层写明；data-model E-9 / C-23 已声明顺序）— deferred。
- a1-F011（Runtime Stack 表 FR 覆盖）：FR-005/008/009 未入 RS 行或例外行 — deferred。
- a1-F013（`ah-` 前缀 / ai-harness 路径字面量扫描范围）— deferred。
- a1-F014（上下文红线与自由文本字段适用边界）— deferred。
- a1-F015（场景夹具落点 FR-025 vs FR-026）— deferred。
- a1-F016（人读面格式与「同一封闭字段集」机械判定）— deferred。
- a1-F017（OSOT「义务陈述 vs 第二声明点」机械判据）— deferred。
- a1-F018（「修复类」「五个边界」聚合词）— deferred。
- a1-F019（Clarifications 旧裁定未标 superseded）— deferred（历史记录保留）。
- a1-F020（委托原文比对窗口与持久参照物）— deferred。
- a1-F021（Feature 详情 Future Evolution 过期建议）— deferred（不在本轮写面）。
- a1-F022（历史质量清单笔记计数）— deferred（checklist 不在本轮写面）。
- a2-F012（F-4 pattern 仅含 3/8 拒绝令牌）— deferred（需重跑 Fact Impact Sweep）。
- a3-F004（`per_run_cap` 界未在契约条款单列；data-model 已写 <1 为 `facts-invalid`）— deferred。
- a3-F005（候选 `class` 越域无失败模式）— deferred。
- a3-F007（tasks 临时目录纪律未点名受制裁根/`.gitignore` 前置）— deferred。
- a3-F008（新目录未配 directory-map 登记任务）— deferred。
- a3-F010（T008/T016/T044 未显式 blockedBy T001）— deferred。
- a3-F011（`explicit_decisions` 成员形态未定义）— deferred。

## 4. 假设 / 自裁决

- a1-F002：选择 accepted-only occupancy（与 FR-018 原文、E-9 行 5、C-23 步骤 6、over-reach 夹具不变量一致）。
- a3-F002：选择 `facts-invalid` 一侧：把「声明成员集合与封闭域不一致」纳入声明值域越域，`*-incomplete` 严格保留给结构缺陷（键缺失/为空/错类型/顶层形状）。理由：两成员/四成员列表是声明域本身错误而非结构解析失败，且 C-41/T004/T039/plan 既有期望与夹具 id 均钉 `facts-invalid`。
- a3-F001：按 `script-interface-definitions.md` §4 的「按脚本声明的约定处理」读法，本引擎声明「`--` 之后未声明 `-*` token 同样拒绝」，满足宪法 XXI 第 2 条；共享 helper 的终止扫描不构成豁免。
- a1-F005：选择 null 形态（七键全在位，`verdict`/`degree` 为 `null`），与 data-model E-10/I-1 及 quickstart 既有示例一致，不改封闭七键 schema。
- a2-F001..003：保留 3 条记录与 `T-001..T-003` 编号（不改计数声明）；按 owner 判据 3 重述为真实互斥极点，所选方案各满足 pole_a、放弃 pole_b。

## 5. FR/SC 定义集合与语义差异摘要（供 E4 rebaseline 登记）

- 定义集合：29 FR（FR-001…FR-029）+ 11 SC（SC-001…SC-011）无增删、无编号变化、无 `Path` 变化、7 个 Shared Strings 不变。
- 语义差异：全部为矛盾消除/措辞对齐，未新增或删除需求范围：
  - FR-011/FR-014/SC-002：新增 fail-closed 降级词汇豁免；`evaluation_states` 入条目所有权；成员集合不一致归 `facts-invalid`。
  - FR-013/FR-014/FR-017/SC-008：降级读数七键在位、`verdict`/`degree = null`；候选行 accepted `reason=null` / rejected `bound_index=null`。
  - FR-016/SC-003：未声明选项含裸 `--` 之后；退出码 2 定义涵盖出格读数拒绝（输入错误状态）。
  - FR-017/FR-018/SC-006/Edge Cases：`duplicate-element` 仅由先前接受占用触发；先前被拒候选不占用。
  - FR-019/FR-029/SC-007/SC-010：目标集补齐 `.specify/instructions.md` + 生命周期载体 + affected pinned tests；raise rule 指代固定为 Feature 113。
  - FR-002/SC-011/US8：状态判据改为状态机/阶段措辞（建立时 Draft → 当前 Planned → 实现完成 Implemented）。
- 无 `**Input**` / confirmed selection / Flow Class 声明行改动。

## 6. 门读数摘要（详见 `repair-r1-gates.txt`）

- validate-requirements：status ok，0 error / 0 warning（461 lines / 40 def rows / 7 shared strings）。
- validate-tasks：PASS，0 error / 0 warning。
- pre-analyze-check：requirements / plan / tasks 三阶段均 decision=pass，errors=0（426 advisories 全为预期 missing-path）。
- decomposition-check --mode tasks：decision=proceed（fr_count 29 / task_count 51）。
- validate-decision-tensions：status=ok，0 error / 0 warning（records 3，六 label 全 pass）。
- validate-checklist：status=ok，findings []，traceable 40/40（ratio 1.0）。
- account-clause-coverage：status=ok；claimed clauses 35；FR universe 29 / FR claimed 29 / FR uncovered 0。
- sync-mirrors --check：rc=0（六对 ok，六条 projection ok）。
