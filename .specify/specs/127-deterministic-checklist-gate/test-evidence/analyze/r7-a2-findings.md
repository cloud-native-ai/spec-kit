# analyze-r7-a2 — 127-deterministic-checklist-gate 第 7 轮有界只读分析发现

- line: `127-deterministic-checklist-gate` · run: `r20261216T075306Z-127a` · package: `analyze-r7-a2`
- round: 7（完整重读，不继承前轮结论）
- read domain: `.specify/specs/127-deterministic-checklist-gate/{plan.md,data-model.md,quickstart.md,feature-ref.md,research.md}`
- concurrency: requested=24 / effective=1 / effective_reason=single-unit
- fast-fail: 未发现异常

## Findings

### r7-a2-F001 — `baseline-failed.txt` 落在 spec 根，不在 EAS ∪ EvidenceSinkClass 允许集内（SC-009 包含性封闭缺口）

- id: r7-a2-F001
- severity: HIGH
- category: inconsistency
- artifact: plan.md:65, plan.md:80, plan.md:98, plan.md:122, plan.md:174, plan.md:520, plan.md:683；data-model.md:101-104, data-model.md:121-123；feature-ref.md:94, feature-ref.md:96
- statement: plan 规定 implement 起点用 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 在 **spec 根**冻结失败名基线（Constitution Check VI 行 98、EP-006 行 683），feature-ref SC-007（行 94）的零新增判据也以 `<spec-dir>/baseline-failed.txt` 为参照物；但本线自定的包含性封闭（Constraints 行 65、PA11 行 80、Re-check ④ 行 122、Evidence-sink class 行 520、data-model E-15 行 101-104 / I-12 行 121-123、feature-ref SC-009 行 96）只允许 `EAS ∪ {test-evidence/, checkpoints/, checklists/ 下全部文件} ∪ {spec 根 coverage-baseline.txt}`。`baseline-failed.txt` 既不在 EAS 292 行逐文件枚举中，也不在证据落点类中（该类对 spec 根仅点名 `coverage-baseline.txt`），一旦按 plan 产生即违反「变更集 ⊆ EAS ∪ EvidenceSinkClass」（SC-009/I-12）；同时 plan 行 174 的 spec 目录树只在 spec 根列了 `coverage-baseline.txt`，未列 `baseline-failed.txt`。
- evidence: `grep -n 'baseline-failed' plan.md data-model.md quickstart.md feature-ref.md research.md` 仅命中 plan.md:98、plan.md:683、feature-ref.md:94；`grep -nE '证据落点类|Evidence-sink class|EvidenceSinkClass' plan.md data-model.md feature-ref.md` 命中的允许集条款（plan.md:65/80/122/520，data-model.md:101-104/121-123，feature-ref.md:96）均只含 `test-evidence/`、`checkpoints/`、`checklists/` 与 spec 根 `coverage-baseline.txt`，无 `baseline-failed.txt`；对 plan.md EAS 表解析（`|` 分隔逐行）共 292 成员，无任何成员为 `baseline-failed.txt`。
- propagation_surface: 计划 → 任务 / 实现 / 评审（SC-009 允许差异集闭合、T042 逐路径归类）

### r7-a2-F002 — research.md 的 M 记录缺 M-19（仅 19 条），plan 三处仍把 `M-01…M-20` 记为 research.md 内容

- id: r7-a2-F002
- severity: MEDIUM
- category: inconsistency
- artifact: research.md:5, research.md:153, research.md:158；plan.md:100, plan.md:169, plan.md:719
- statement: research.md 的 M 记录标题从 `M-18`（行 153）直接跳到 `M-20`（行 158），M-01…M-18 与 M-20 共 19 条，全文无 M-19 定义或引用；plan 三处（Constitution Check VIII 证据列行 100「`research.md` M-01…M-20」、Project Structure 树行 169「research.md — Q1–Q8、M-01…M-20、C-D1…C-D6」、Phase 1 摘要行 719「Q1–Q8 + M-01…M-20 + C-D1…C-D6」）把 `M-01…M-20` 归属为 research.md 的内容，声明范围无法从 research.md 正文复算（编号不连续）。
- evidence: `grep -oE 'M-[0-9]{2}' research.md | sort -u` → 19 个：M-01…M-18、M-20；`grep -nE '^\-\s\*\*M-[0-9]{2}' research.md` 显示 M-18 行 153、M-20 行 158；`grep -n 'M-19' plan.md data-model.md quickstart.md feature-ref.md research.md` 在五份域内文件零命中；plan.md:100/169/719 均写 `M-01…M-20`。
- propagation_surface: 计划 → 评审 / 实现（Phase 0 证据编号引用与复算）

### r7-a2-F003 — Scale/Scope 记「6 个受钉测试更新」，EAS 与 Project Structure 实列 7 个 pinned-test modify

- id: r7-a2-F003
- severity: MEDIUM
- category: inconsistency
- artifact: plan.md:66 vs plan.md:198-204, plan.md:509-515, plan.md:545
- statement: Technical Context 的 Scale/Scope 写「测试面 3 个新模块 + 6 个受钉测试更新」（行 66）；但同文件 Project Structure（行 198-204）列 7 个 pinned-test 修改文件（compile_propagation_order、feedback_step_reference_form、docs_step_injection、review_p1_recheck_waiver、expression_compatibility、store_layout_migration_us1_us2、store_layout_migration_us3_us6），EAS 的 pinned-test 行为 3 create + 7 modify（行 506-515），Fact Impact Sweep 读数也记「affected: 7 test files」（行 545）。同一范围内计数 6 与 7 相差 1。
- evidence: 解析 plan.md EAS 表按 Category 计数得 pinned-test=10（行 506-508 三条 create，行 509-515 七条 modify）；`sed -n '66p' plan.md` 含「6 个受钉测试更新」；`sed -n '545p' plan.md` 含「affected: 7 test files / 7 fact entries」并逐一列出上述 7 个文件。
- propagation_surface: none

### r7-a2-F004 — Constitution Check XVI 把「陈旧尺寸注释」误引为 C-D2（C-D2 实为 manifest 全量扇出）

- id: r7-a2-F004
- severity: MEDIUM
- category: inconsistency
- artifact: plan.md:108；research.md:133-135, research.md:168-171；plan.md:604-614
- statement: plan.md:108（原则 XVI 证据格）写「plan 实测发现既存 069a 归档路径缺陷（C-D1）与陈旧尺寸注释（C-D2）均已披露并给出边界处置」。research.md 中 C-D2 的定义是「manifest 变更的全量扇出」（87 编译单元 + 108 副本 + 60 镜像 = 255 扇出成员，行 168-171），与陈旧尺寸注释无关；陈旧尺寸注释（`~2135 B` / `~1777 B`）记录在 M-16（行 133-135）与 plan 的 Fact Impact Sweep F7（行 604-614），不存在对应的 C-D 条目。该引用把读者指向错误编号。
- evidence: research.md:168 标题为「C-D2 — manifest 变更的全量扇出」，全文 C-D1…C-D6 六条定义（`grep -oE 'C-D[0-9]' research.md | sort -u` → C-D1…C-D6）中无「陈旧尺寸注释」；「陈旧」仅见 research.md:133-135（M-16）与 plan.md:610/611（F7）；plan.md:108 逐字含「陈旧尺寸注释（C-D2）」。
- propagation_surface: none

### r7-a2-F005 — EP-003 的 Evidence 引用 M-01/M-08，但二者均不测量 pre-analyze-check STAGES 花名册，research.md 亦无该测量

- id: r7-a2-F005
- severity: MEDIUM
- category: inconsistency
- artifact: plan.md:680（EP-003）；research.md:11-14（M-01）, research.md:66-70（M-08）, research.md:158-160（M-20）
- statement: EP-003 声明 `pre-analyze-check.py --stage` 花名册为 requirements/plan/tasks 且当前不接受 `checklist`，其 Evidence 列写「M-01/M-08：`pre-analyze-check.py` L99–103 `STAGES` 三值、L211–216 `_DECLARED_STAGES`；声明层 `driver-gate-roster.yaml` stages 同三值」，Status 为 `verified`。但 research.md 的 M-01 只覆盖 validate-requirements/validate-tasks 家族形态与 checklist 校验器缺席（行 11-14），M-08 只覆盖 run-determination ARG_MANIFEST/parser 与 probe-utils 渲染（行 66-70）；research.md 全文提及 `pre-analyze-check` 仅 M-20 一行（`declared_dependency_files`，行 158），没有 STAGES/`_DECLARED_STAGES`/`driver-gate-roster.yaml` 的测量记录。该前提的「verified」缺少域内可复算的测量锚点。
- evidence: `grep -nE 'pre-analyze|STAGES|roster|花名册' research.md` → 仅 research.md:158（M-20，`pre-analyze-check.py` `declared_dependency_files`）；读 M-01（行 11-14）与 M-08（行 66-70）全文均无 `pre-analyze-check`/STAGES 字样；plan.md:680 的 Evidence 原文见该行。
- propagation_surface: 计划 → 实现 / 评审（Execution Premises 执行前提前提的核验）

### r7-a2-F006 — Summary 的闭合常量清单漏列 QUESTION_AUXILIARIES 与 PREDICATE_LEADERS

- id: r7-a2-F006
- severity: LOW
- category: inconsistency
- artifact: plan.md:22-24 vs plan.md:72；data-model.md:51-53；research.md:57-62, research.md:175-176
- statement: Summary 行 22-24 以括号穷举「闭合词汇与阈值」为 9 个常量（FORBIDDEN_LEADING、TRACE_MARKERS、MODAL_VERBS、CREDENTIAL_TERMS、CHANNEL_TERMS、QUANTIFIERS、CONDITION_LEADERS、TRACEABILITY_FLOOR_PERCENT、SOFT_CAP_ITEMS），未含 `QUESTION_AUXILIARIES` 与 `PREDICATE_LEADERS`；而 PA3（行 72）与 data-model E-7（行 51-53）把这两个常量也列为引擎模块级闭合常量（research C-D4 行 57-62/175-176 亦将其定义为随引擎单一定义的封闭常量）。两处枚举不一致。
- evidence: 比较 plan.md:22-24 的布尔括号名单（`grep -n 'QUESTION_AUXILIARIES' plan.md` 仅命中行 72，行 22-24 无）；data-model.md:51-53 含 `QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`；research.md:58-62/175-176 含二者定义。
- propagation_surface: none

### r7-a2-F007 — PA3 中的 `methodogy` 拼写错误

- id: r7-a2-F007
- severity: LOW
- category: inconsistency
- artifact: plan.md:72
- statement: PA3 写「`PREDICATE_LEADERS` 为 methodogy Required Patterns 谓词的封闭集合（Q3）」，`methodogy` 为 `methodology` 的拼写错误，与 owner 页名 `checklist-methodology.md` 及 research Q3 的 `methodology Required Patterns` 不一致。
- evidence: `grep -n 'methodogy' plan.md data-model.md quickstart.md feature-ref.md research.md` → 仅 plan.md:72 一处命中；对应 owner 路径见 data-model.md:5 与 plan.md:28。
- propagation_surface: none

### r7-a2-F008 — data-model E-12 的退出码 2 枚举漏掉 requirements「不可读」，与 V-02 / PA4 / T-002 / C-D6 不一致

- id: r7-a2-F008
- severity: LOW
- category: underspecification
- artifact: data-model.md:84-85（E-12）vs data-model.md:128（V-02）；plan.md:73（PA4）；plan.md:141（T-002）；research.md:181-183（C-D6）
- statement: E-12 的退出码 2 输入/解析错误枚举写「requirements 缺失/不可解析」，未列「不可读」；而 V-02 明确「requirements 显式或推导缺失/不可读/不可解析 → 退出 2」，PA4、T-002 decision 与 research C-D6 也均为「缺失/不可读/不可解析」。实体退出码定义与校验规则对该同一输入的分类枚举不一致（不可读文件的退出码边界在 E-12 缺席）。
- evidence: data-model.md:84-85 原文含「requirements 缺失/不可解析」；data-model.md:128 含「缺失/不可读/不可解析」；plan.md:73 含「requirements 缺失/不可读/不可解析一律退出 2」；plan.md:141 与 research.md:181-183 同。
- propagation_surface: 计划 → 实现（CLI 输入失败语义）

### r7-a2-F009 — quickstart S-1 把逐检查状态写成 pass/fail 二值，遗漏 E-4 的 `degraded`

- id: r7-a2-F009
- severity: LOW
- category: inconsistency
- artifact: quickstart.md:16-18 vs data-model.md:32-34（E-4）, data-model.md:41-45（E-6）, data-model.md:129-130（V-03）
- statement: quickstart S-1 步骤 2 写默认结构模式五项检查「逐项给出 pass/fail 与计数」（行 18），只给二值状态；而 data-model E-4 定义检查 `status ∈ {pass, fail, degraded}`，其中 `file-line` 在未给 `--repo` 且默认仓库根不可解析时为 `degraded`（V-03 同时要求总 `status=degraded`）。quickstart 的流程描述漏掉一个可达状态。
- evidence: quickstart.md:18 原文「逐项给出 pass/fail 与计数」；data-model.md:33-34 定义 `status`（`pass` / `fail` / `degraded`）与 file-line 的 degraded 条件；data-model.md:129-130（V-03）同。
- propagation_surface: none

## 汇总

- findings: 9 条（r7-a2-F001…F009）
- 按严重级：CRITICAL=0 / HIGH=1 / MEDIUM=4 / LOW=4
- 只读范围声明：全部判定仅基于读域内五份文件（口径 owner 三份文档仅用于格式/严重级口径）；域外事实一律未作判定依据；未修改任何既有文件。
