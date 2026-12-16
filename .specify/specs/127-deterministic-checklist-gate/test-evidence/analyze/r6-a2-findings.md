# analyze-r6-a2 Findings — 127-deterministic-checklist-gate

- line: `127-deterministic-checklist-gate` · run: `r20261216T075306Z-127a` · package: `analyze-r6-a2`（round 6，全量重读，不继承前轮结论）
- read domain: `.specify/specs/127-deterministic-checklist-gate/{plan.md,data-model.md,quickstart.md,feature-ref.md,research.md}`
- write surface: 仅本文件（只读分析；未修改任何既有文件）
- concurrency reading: `requested=24` · `effective=1` · `effective_reason=single-unit`
- anomaly: 未发现异常
- findings: 8 条（C=0 / H=0 / M=4 / L=4）

## Findings

### r6-a2-F001 — Scale/Scope 的受钉测试更新计数与 EAS / Fact Impact Sweep 不一致

- id: `r6-a2-F001`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:66`（对照 `:506-515`、`:545`；Project Structure `:198-204`）
- statement: Scale/Scope 写“测试面 3 个新模块 + 6 个受钉测试更新”，但 Expected Artifact Set 的 `pinned-test | modify` 行为 7 个测试文件，Fact Impact Sweep 的 Reading 也写 `affected: 7 test files / 7 fact entries`；同一 plan 内计数相差 1。
- evidence: `sed -n '66p' .specify/specs/127-deterministic-checklist-gate/plan.md` → “3 个新模块 + 6 个受钉测试更新”；`grep -nE '^\| tests/.*\| pinned-test \| modify' .specify/specs/127-deterministic-checklist-gate/plan.md` → 7 行（509–515：`test_compile_propagation_order.py`、`test_feedback_step_reference_form.py`、`test_docs_step_injection.py`、`test_review_p1_recheck_waiver.py`、`test_expression_compatibility.py`、`tests/integration/test_store_layout_migration_us1_us2.py`、`tests/integration/test_store_layout_migration_us3_us6.py`）；`grep -n 'affected: 7 test files' .specify/specs/127-deterministic-checklist-gate/plan.md` → 545；`sed -n '198,204p'` → Project Structure 亦列 7 个 pinned-test 更新行。（仅据 plan.md 自身声明，未读 tests 域外文件）
- propagation_surface: `计划 → 任务 / 实现`

### r6-a2-F002 — research.md 编号缺 M-19，但头部与 plan 三处声明范围为 M-01…M-20

- id: `r6-a2-F002`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/research.md:4-5`（对照 `:11`…`:153`、`:158`；`plan.md:100,169,719`）
- statement: research.md 头部声明原始读数覆盖 `M-01…M-20`，plan 三处（Constitution Check VIII、Project Structure、Phase 1 摘要）也声明 `research.md` 含 `M-01…M-20`，但 research.md 正文只定义 M-01…M-18 与 M-20；M-19 无定义、无引用，编号不连续，声明范围无法从正文复算。
- evidence: `grep -oE 'M-[0-9]{2}' .specify/specs/127-deterministic-checklist-gate/research.md | sort -u | tr '\n' ' '` → `M-01 … M-18 M-20`（无 M-19）；`grep -n 'M-19' .specify/specs/127-deterministic-checklist-gate/{research.md,plan.md,data-model.md,quickstart.md,feature-ref.md}` → 0 命中；M-01 定义见 research.md:11，M-18 见 :153，M-20 见 :158；范围声明见 research.md:5 与 plan.md:100/169/719。
- propagation_surface: `计划 → 任务 / 实现`（Phase 0 证据索引被 Constitution Check VIII 与 Phase 1 摘要引用）

### r6-a2-F003 — EP-003 的 evidence 引用 M-01/M-08，但两条 M 条目均不支撑其前提

- id: `r6-a2-F003`
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:680`（EP-003；对照 `research.md:11-14` M-01、`:66-70` M-08、`:158` M-20）
- statement: EP-003（`pre-analyze-check.py --stage` 花名册为 requirements/plan/tasks、当前不接受 `checklist`）的 Evidence 栏引 “M-01/M-08” 并给出 `pre-analyze-check.py` L99–103 `STAGES`、L211–216 `_DECLARED_STAGES` 与 `driver-gate-roster.yaml` stages；但 research.md 的 M-01 是校验器家族形态（validate-requirements/validate-tasks 行数与接口），M-08 是 run-determination 的 `ARG_MANIFEST`/parser 读数，两者都不含 pre-analyze-check 的事实；全篇唯一提及 `pre-analyze-check.py` 的 M 条目是 M-20（仅 `declared_dependency_files`）。该 premise 的 `verified` 判定在本读域内没有对应实测条目。
- evidence: `sed -n '11,14p;66,70p;158p' .specify/specs/127-deterministic-checklist-gate/research.md`（M-01/M-08/M-20 正文）；`grep -n 'pre-analyze' .specify/specs/127-deterministic-checklist-gate/research.md` → 仅 158 行（M-20）；`sed -n '680p' .specify/specs/127-deterministic-checklist-gate/plan.md`。未读域外脚本。
- propagation_surface: `计划 → 任务 / 实现`（PA10 与 quickstart S-1 第 5 步的 checklist 阶段划界/U4 前提依赖该 premise）

### r6-a2-F004 — M-09 的编译单元构成与 E-14 “带 banner = 87” 算术冲突/表述歧义

- id: `r6-a2-F004`
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/127-deterministic-checklist-gate/research.md:71-77`（M-09；对照 `data-model.md:93-96` E-14、`plan.md:245,248,250,256-339` EAS）
- statement: M-09 写“87 个编译单元 = 27 个命令模板（… 无 banner 的 6 个：agents/constitution/decide/feature/humanize/migrate）+ 60 个技能 SKILL.md（18 external + 42 internal；唯一无 banner 的技能：`skills/internal/manage-anchor/SKILL.md`）”。E-14 把编译面定义为“带 AUTO-GENERATED banner 者；实测 87 个”，而 EAS 的 60 个技能编译面恰不含 manage-anchor（18 external + 42 internal = 40 bulk + create-checklist + sanitize-materials）。按字面把 6+1 个无 banner 计入 27+60=87，则带 banner 只有 80，与 87 units / E-14 冲突；需区分总数与编译数（33 命令模板 = 27 编译 + 6 无 banner；技能文件 = 60 编译 + 1 无 banner manage-anchor）。M-09 自身 “4 目录 × 33 = 132” 与 “27×4 = 108” 说明 33 为总数，但 60 一侧未给出总数，无法唯一复算。
- evidence: `sed -n '71,77p' .specify/specs/127-deterministic-checklist-gate/research.md`；`sed -n '93,96p' .specify/specs/127-deterministic-checklist-gate/data-model.md`；`grep -n 'manage-anchor' .specify/specs/127-deterministic-checklist-gate/{plan.md,data-model.md,quickstart.md,feature-ref.md,research.md}` → 仅 research.md:74；EAS 技能编译面枚举：plan.md:282-299（18 external）+ :300-339（40 internal bulk）+ :248 create-checklist + :250 sanitize-materials = 60，manage-anchor 不在其中。
- propagation_surface: `计划 → 任务 / 实现`（87/108/60 fan-out 闭包与 SC-009 计数依据派生自 M-09）

### r6-a2-F005 — plan Summary 的闭合常量枚举遗漏 QUESTION_AUXILIARIES 与 PREDICATE_LEADERS

- id: `r6-a2-F005`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:22-24`（对照 `plan.md:72` PA3、`data-model.md:51-54` E-7、`research.md:57-62` C-D4）
- statement: Summary 把“闭合词汇与阈值”列为 9 个常量（`FORBIDDEN_LEADING`、`TRACE_MARKERS`、`MODAL_VERBS`、`CREDENTIAL_TERMS`、`CHANNEL_TERMS`、`QUANTIFIERS`、`CONDITION_LEADERS`、`TRACEABILITY_FLOOR_PERCENT`、`SOFT_CAP_ITEMS`），遗漏 `QUESTION_AUXILIARIES` 与 `PREDICATE_LEADERS`；后者在 PA3、data-model E-7 与 research C-D4 均已确立为引擎模块级单一定义常量。属修复后未同步的陈旧枚举（PA3/E-7 权威清单完整）。
- evidence: `sed -n '22,24p;72p' .specify/specs/127-deterministic-checklist-gate/plan.md`；`grep -n 'QUESTION_AUXILIARIES\|PREDICATE_LEADERS' .specify/specs/127-deterministic-checklist-gate/{plan.md,data-model.md,research.md}` → plan.md:72、data-model.md:53、research.md:58-59，均不在 plan.md:22-24。
- propagation_surface: `none`

### r6-a2-F006 — M-11 / EP-008 将既有断言一概说成 “子串检查”，与 F5 记录的等值断言不符

- id: `r6-a2-F006`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/research.md:94-95`（M-11）与 `plan.md:685`（EP-008），对照 `plan.md:586`（F5）
- statement: research M-11 称既有测试（含 `us3_us6.py:169,171,284`）断言 `"unknown-residue" in reason`，plan EP-008 称“既有断言只检查子串 `unknown-residue`”；但 plan F5 记录 `us3_us6.py:169` 的当前断言是等值 `container["current"] == "unknown-residue"`。该差异不推翻“不依赖旧修复入口措辞”的结论，但两处证据描述与 F5 的实测记录不一致。
- evidence: `sed -n '94,95p' .specify/specs/127-deterministic-checklist-gate/research.md`；`sed -n '586p;685p' .specify/specs/127-deterministic-checklist-gate/plan.md`（F5 同批列 `container["current"] == "unknown-residue"` / `"unknown-residue" in reason` / `"unknown-residue" in container["reason"]`）。
- propagation_surface: `none`

### r6-a2-F007 — Constitution Check XVI 把“陈旧尺寸注释”误记为 C-D2

- id: `r6-a2-F007`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/plan.md:108`（对照 `research.md:164-171` C-D1/C-D2、`research.md:78-82` M-10、`plan.md:77` PA8、`plan.md:604-614` F7）
- statement: Constitution Check 行 XVI 写“plan 实测发现既存 069a 归档路径缺陷（C-D1）与陈旧尺寸注释（C-D2）均已披露”；但 research 的 C-D2 是“manifest 变更的全量扇出”，陈旧尺寸注释的实测与处置在 M-10、PA8 与 Fact Impact Sweep F7，不在 C-D2。交叉引用编号错位。
- evidence: `sed -n '108p' .specify/specs/127-deterministic-checklist-gate/plan.md`；`sed -n '164,171p' .specify/specs/127-deterministic-checklist-gate/research.md`（C-D1=069a 归档漂移；C-D2=manifest 全量扇出）；`sed -n '78,82p' .specify/specs/127-deterministic-checklist-gate/research.md`（M-10 陈旧尺寸注释）。
- propagation_surface: `none`

### r6-a2-F008 — E-12 与 V-02/V-03/PA4/T-002 对退出 2 输入类的枚举措辞漂移

- id: `r6-a2-F008`
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/127-deterministic-checklist-gate/data-model.md:84-85`（E-12），对照 `data-model.md:127-130`（V-01…V-03）与 `plan.md:73,141`（PA4、T-002）
- statement: 退出码 2 的输入错误枚举在两处不一致：E-12 写 “`--repo` 非目录” 与 “requirements 缺失/不可解析”（未含不可读）；V-02/V-03（及 PA4/T-002）写 “requirements 显式或推导缺失/不可读/不可解析” 与 “`--repo` 显式非存在目录”。对“存在但非目录”的 `--repo` 路径，V-03/PA4/T-002 的“非存在目录”表述未明确涵盖（E-12 按“非目录”应退 2）；requirements 不可读在 E-12 枚举中缺失（V-02 已覆盖）。
- evidence: `sed -n '84,85p;127,130p' .specify/specs/127-deterministic-checklist-gate/data-model.md`；`sed -n '73p;141p' .specify/specs/127-deterministic-checklist-gate/plan.md`。
- propagation_surface: `计划 → 任务 / 实现`

## Counts

- CRITICAL: 0
- HIGH: 0
- MEDIUM: 4（F001, F002, F003, F004）
- LOW: 4（F005, F006, F007, F008）
