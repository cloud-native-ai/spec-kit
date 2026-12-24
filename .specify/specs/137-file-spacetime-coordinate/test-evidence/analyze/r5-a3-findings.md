# Analyze Findings — r5-a3（Feature 137-file-spacetime-coordinate）

- **worker**: a3
- **读域**: `tasks.md`（实测 61 行 T001–T061；派发描述中的「60 任务」为 repair-r1 前旧计数，见 r5-a3-F003）↔ `contracts/`（3 文件 52 条款）↔ `requirements.md`（22 FR / 10 SC）↔ `feature-ref.md`（§ 4 FR→条款、§ 5 SC→证据、§ 7 overlap 裁决、§ 8 生命周期）↔ `plan.md`（Expected Artifact Set 27 成员、Fact Impact Sweep F-1…F-12、Execution Premises EP-007）↔ `data-model.md`（仅用于独立确认 repair-r4 的 E-04 / E-06 与 V-* 闭合）↔ `coverage-baseline.txt` / `test-evidence/coverage-accounting.txt` / `test-evidence/plan-gates.txt` / `test-evidence/overlap-plan.json` / `test-evidence/eas-snapshot-a7e29a69f.txt` / `test-evidence/fact-impact-sweep.txt`；生命周期载体（`.specify/features.md`、`.specify/features/137-file-spacetime-coordinate.md`）仅作范围闭合交叉核对
- **分析时点**: 2026-12-23（worktree HEAD `53c726b74`，branch `137-file-spacetime-coordinate`）
- **并发读数**: requested=24 / effective=1 / effective_reason=single-unit
- **扫描范围摘要**: 机器复算 52 条款 `[green:]` 认领（零重复/全覆盖/每契约行序严格递增）、61 任务 ID 连续性与 `[blockedBy]` 图（无悬空/自环/前向/环；Phase 与 WP 计数一致）、22 FR / 10 SC 任务覆盖与标签位置、合同头尾/追溯表/feature-ref § 4 § 5/plan SC 覆盖的条款集合逐一比对、Plan-Derived Coverage 33 行对 EAS 27 成员与 affected pinned 6 文件的集合与动作核对、EAS 快照 `list_sha256` 复算、Fact Impact Sweep 命中计数与 affected 节点一致性、overlap-plan.json 35 条逐路径/逐 spec 核对、135/136 规格树与两载体相对 base 的只读核对、生命周期计数与引用脚本/CLI 选项可执行性核对。

## repair-r4 闭合确认（独立复核）

- **E-04 成功表 result 约束 — 已闭合**: `data-model.md:45,53,69` 明确 resolve 成功记录与 check 逐项成功记录的 `result` 固定为 `resolved`，失败类别属独立失败记录形状；与 `contracts/engine-interface.contract.md:24`（C-23）、`:26`（C-24）、`:30`（C-26）一致，`data-model.md:182`（V-11）也已指向 E-04 形状。未发现成功记录仍可承载非 `resolved` 字段值的残留措辞。
- **C-32 小写范围 — 已闭合**: `contracts/engine-interface.contract.md:42`（C-32）改为仅「对象标识（commit/blob 等 Git 对象 ID）以规范小写 hex 形式输出」，`filepath/locator/hash` 按 C-03/C-09 原样保真（禁止大小写折叠/Unicode 归一化）；`tasks.md:244`（T034）同步改写。全 spec 无「路径与对象标识均小写」的残留表述。
- **E-06 / C-10 / C-20 hash 动作面拆分 — 已闭合**: `data-model.md:99`（E-06）、`contracts/coordinate-grammar.contract.md:30`（C-10）、`contracts/engine-interface.contract.md:18`（C-20）、`research.md:41`、`tasks.md:225`（T026）一致：`format` 施 C-08 完整小写 40/64 位 `[0-9a-f]` 规范形；`resolve` 施 E-03/C-05 词法且三类时间输入（含大写/混合 hex 属 `mutable-ref`）均合法。
- **E-04 resolve 失败形状 — 已闭合**: `data-model.md:77` 与 `data-model.md:182`（V-11）明确区分 resolve 定位符失败 `{schema_version, action, result, input_form, locator?(仅 text), message}` 与环境失败 `{schema_version, action, result, message}`，与 `contracts/engine-interface.contract.md:24`（C-23）逐字段一致。

## 发现（Findings）

### r5-a3-F001
- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/tasks.md:86`（另对照 `plan.md:202`、`tasks.md:65`、`test-evidence/eas-snapshot-a7e29a69f.txt:29`）
- **Evidence**:
  - `tasks.md:86`: 「**Allowed-delta note**: `.specify/glossary.md`（既有 tracked 项目级词汇表）**不是 EAS 成员，不在上 33 行映射内**；其原地词条更新由 T016 负责……」
  - `plan.md:202`（Expected Artifact Set）: 「`| .specify/glossary.md | feature-delivery | modify | 既有 proposed 词条原地更新为主术语与别名 |`」
  - `tasks.md:65`（Plan-Derived Coverage 第 19 行）: 「`| 19 | expected-artifact | .specify/glossary.md | update | T016 | existing proposed entry updated in place (no second entry) |`」
  - `test-evidence/eas-snapshot-a7e29a69f.txt:29`: 成员列表第 19 行 `.specify/glossary.md`（`member_count: 27`，`list_sha256: a7e29a69f1e5…` 复算一致）
- **Description**: `tasks.md:86` 的 Allowed-delta note 事实错误：`.specify/glossary.md` 是 EAS 第 19 个成员（plan EAS 行 + 冻结快照 + tasks 覆盖表第 19 行），且明确「在上 33 行映射内」由 T016 认领。实际覆盖不缺（行 19 在表内，EAS 27 成员集合与快照一致），但该 note 与同一任务文件的映射行及 plan EAS 直接矛盾，读者若据 note 做范围闭合记账会把 glossary 误归到非 EAS 类别。
- **Recommendation**: 删除/改写 `tasks.md:86` 的「不是 EAS 成员，不在上 33 行映射内」表述，改为「`.specify/glossary.md` 为 EAS 第 19 成员，由 T016 更新，已由覆盖表第 19 行认领；EAS 快照 27 成员与 `list_sha256` 不变」。

### r5-a3-F002
- **Severity**: MEDIUM
- **Location**: `.specify/specs/137-file-spacetime-coordinate/feature-ref.md:107`（另对照 `feature-ref.md:105`、`test-evidence/overlap-plan.json`、`test-evidence/plan-gates.txt:125`）
- **Evidence**:
  - `feature-ref.md:107`: 「**归属结论**：4 个共享交付根均由本特性（作为 135 的原地演进）修改；**除 135 外无任何既有 spec 对这些文件主张 same-path 交付**——全部 20 条 `framework-map.md` same-path 历史行级声明（含 135 自身）……均已逐条裁决」
  - `feature-ref.md:105`: framework-map 行读数为「same-path 20（048/073/078/084/089/095/097/100/105/107/109/110/111/112/113/120/121/132/134/135）」
  - `test-evidence/overlap-plan.json` 复算：framework-map same-path 20 条，其中 **19 条来自非 135 spec**（19 个不同 spec：048/073/078/084/089/095/097/100/105/107/109/110/111/112/113/120/121/132/134）；全部 4 路径的 same-path 非 135 重叠共 19 条（全部落在 framework-map）；owner/fact/engine 除 135 外无 same-path 声明
  - `test-evidence/plan-gates.txt:125`: `decision=overlap checked=118 current_paths=4 overlaps=35 same_path=23 nested_path=12`
- **Description**: 归属结论句声称「除 135 外无任何既有 spec 对这些文件主张 same-path 交付」，与同段紧邻枚举的 20 条 framework-map same-path（19 条非 135）自相矛盾；只有 owner/fact/engine 三路径满足「除 135 外无其他 same-path 声明」。逐条裁决本身完整（表 7.1 四行覆盖全部 35 条、overlap-plan.json 35 条全量列出、无静默），缺陷仅在结论句的范围表述错误，可能让复核者误判 framework-map 的实际重叠归属。
- **Recommendation**: 把结论句收窄为「owner/fact/engine 三路径除 135 外无其他 spec 的 same-path 声明」；并明确「framework-map 的 20 条 same-path 含 19 个非 135 spec 的历史行级声明（+135），均已逐条裁决为共享注册表既有行所有权、不构成同文件交付冲突」。

### r5-a3-F003
- **Severity**: MEDIUM
- **Location**: `.specify/features/137-file-spacetime-coordinate.md:8,71` 与 `.specify/features.md:6,146`（对照 `tasks.md:156-163`、`test-evidence/repair-r4-gates.txt:921,927`）
- **Evidence**:
  - `.specify/features/137-file-spacetime-coordinate.md:8`（Last Updated）与 `:71`（Status Tracking 行）: 「`tasks.md` **60 任务落盘（Setup 3** / Foundational 9 / US1 5 / US2 5 / US3 5 / US4 10 / US5 14 / US6 4 / Polish 5）……decomposition proceed（fr=22 **task=60**）……pre-analyze --stage tasks pass（……**tasks=60** … **files=11**）」
  - `.specify/features.md:146`（137 行）: 「tasks 2026-12-23 落账：tasks.md **60 任务** …… decomposition proceed（fr=22 **task=60**）」；`:6`（Last Updated）同含该 tasks 记录
  - 当前 `tasks.md` 实测：`grep -cE '^- \[.\] T[0-9]{3}\b' .specify/specs/137-file-spacetime-coordinate/tasks.md` = **61**（T001–T061）；Phase 1 Setup 为 **T001–T004（4 行）**，Phase 2 Foundational T005–T013（9），……，Phase 9 T057–T061（5）
  - `test-evidence/repair-r4-gates.txt:921`: `{"mode": "tasks", "decision": "proceed", "measured": {"fr_count": 22, "task_count": 61, ...}}`；`:927`: `"summary": {..., "tasks": 61, "clauses": 52, "files": 12}`
  - 该漂移源于 repair-r1（commit `c37ec947a`）在 tasks.md 插入 T001 baseline 槽位并把 T061 close-out B 加入，全部任务重编号 60→61；两生命周期载体未随修复追加记录。
- **Description**: 两份生命周期载体仍记录 repair-r1 之前的 tasks-stage 读数（60 任务 / Setup 3 / task=60 / tasks=60 / files=11），与当前 `tasks.md`（61 任务，Setup 4）以及 repair-r4 重新采集的 validate-tasks / decomposition-check / pre-analyze（task_count=61、files=12）不一致。tasks.md 自身内部一致（WP 表 12+11+5+10+14+9=61、依赖图 61 节点），故为历史载体记录漂移而非覆盖缺口，不阻断 implement；但作为范围闭合/生命周期审计面会显示不一致。
- **Recommendation**: 在两载体追加 analyze-repair 记录（或在 T056 更新时同步）把 tasks-stage 读数校正为 61 任务（Setup 4 / Foundational 9 / US1 5 / US2 5 / US3 5 / US4 10 / US5 14 / US6 4 / Polish 5；decomposition task=61；pre-analyze files=12），不改动 135/136 行与状态。

### r5-a3-F004
- **Severity**: LOW
- **Location**: `.specify/specs/137-file-spacetime-coordinate/plan.md:395`（EP-007）与 `.specify/specs/137-file-spacetime-coordinate/feature-ref.md:12`
- **Evidence**:
  - `plan.md:395`: EP-007 Evidence 列写「`research.md` M-06；`test-evidence/fact-impact-sweep.txt` **F-4/F-5**（16 源 grep 命中 16 条纯指针、零旧字面量；`contract.yaml` 登记不变见 F-5）」
  - `feature-ref.md:12`: 「16 个既有接线源实测纯指针、零改动（见 `plan.md` § Fact Impact Sweep **F-4/F-5**）」
  - 实际 `plan.md` F-4（`plan.md:278`）为 `result_categories|RESULT_CATEGORIES` 结果类别常量，F-5 为 `contract.yaml` 登记/行数；16 源 grep 原始读数在 `test-evidence/fact-impact-sweep.txt:715`「`## Additional 16 wiring-source measurement (outside tests/; read-only)`」（命中 `:717-732`，16 源 + `efficiency-model.md` 既有 git 用法 1 条）
  - `contracts/declaration-and-wiring.contract.md:30`（C-47）与 `tasks.md:270`（T049）本身已列全 16 源并重测，故无覆盖缺口
- **Description**: EP-007 与 feature-ref § 1 的 16 接线源实测引用指向 `Fact Impact Sweep F-4/F-5`，但 F-4/F-5 不含该测量；原始证据实际位于 `fact-impact-sweep.txt` 的 Additional 16 wiring-source measurement 节。按引用路径查找会落空（不改变结论，属证据指针对不上）。
- **Recommendation**: 将 EP-007 与 feature-ref § 1 的指针改为 `test-evidence/fact-impact-sweep.txt` § Additional 16 wiring-source measurement（并以 C-47 / T049 为规则与重测落点）。

## 校验通过项（无发现）

- **52 条款 `[green:]` 认领**: 契约定义 52 条（16+21+15）；tasks 恰 52 个 `[green:]` 标记，目标 52/52 唯一、无重复、无越界（C-01…C-52 连续）；每份契约内行序严格递增（coordinate 1→16、engine 17→37、declaration 38→52）；引用文件名与条款所属契约 100% 匹配。
- **Plan-Derived Coverage**: 27 个 EAS 成员全部被覆盖（集合/顺序与 plan EAS 完全一致；快照 27 行 `list_sha256` 复算 = `a7e29a69f1e5…`）；6 个 affected pinned-test 文件全部 `execute re-pin` 并由 T005–T010 拥有；33 行 owning task 均存在且在任务行内出现对应路径/文件名。除 F001 的 note 外，EAS 33 行映射与 plan/快照一致。
- **任务依赖图**: 61 任务 T001–T061 连续无缺号；所有 `[blockedBy:]` 引用存在、无自环、无前向引用（全部 `< 本任务 ID`）、无环；非 T001 任务无空依赖；最大链深经 T011→T012→T013→T014…→T061 闭环；Phase 1…9 起止/计数（4/9/5/5/5/10/14/4/5）与 WP 表（12/11/5/10/14/9=61）一致；`[P]` 仅 T002–T004、T005–T010、T016–T017（写面互斥）；`[USn]` 仅出现于 US1…US6 阶段（Setup/Foundational/Polish 为零）。
- **Tests Mode ON 先红后绿**: T005–T010 原地重写 6 守卫（blockedBy T002–T004）→ T011 红跑（blockedBy T005–T010）→ T012 复核基线指针 → T013 演进 fact（blockedBy T012）→ T014 起实现编辑；DoD-5/GATE-5 与 T011/T058 的 `verification.md` red-run 五键块与模板词表一致（`red_run_command/exit_code/failing_count/failing_names/evidence_path`）。
- **FR/SC 覆盖与追溯**: 22 FR 与 10 SC 均至少被一条任务行 `承载`；契约 `**FR 覆盖**` / `**SC 覆盖**` 头与条款尾标集合完全一致（0 diff）；契约追溯表与条款尾标完全一致（52/52）；feature-ref § 4 FR→条款（22 行）与 § 5 SC→条款（10 行）相对条款尾标机器抽取 0 mismatch；plan § Success Criteria Acceptance Coverage 与 feature-ref § 5 条款集合 0 mismatch；feature-ref § 5 证据路径与任务落点一致。
- **Fact Impact Sweep 与不修改裁决**: 6 个 affected pinned-test 文件与 tasks 覆盖行 28–33 的 F 组/行数/节点清单一致（含 F-10/F-11 并集计数 engine 215 / grammar 109 与 F-12 未命中 37 行 = grammar 22 / engine 15）；3 个声明消费者守卫（`test_declaration_facts.py` / `test_structure_review_declarations.py` / `test_skill_delegation_surfaces_contract.py`）实测 coincidental、非 EAS 成员，由 T052 验证不修改（C-50 一致）；F-4 declarations 6 行、F-6 13 行、F-11 line 312 等均与 sweep 原始命中一致。
- **overlap 裁决**: `overlap-plan.json` `checked_specs=118`、`current_paths=4`、`overlaps=35`（same-path 23 / nested-path 12、26 个其他 spec）；feature-ref § 7.1 四行逐路径读数（owner 1+1 / yaml 1+3 / engine 1+7 / framework-map 20+1）与 JSON 完全一致；全部 35 条均被列名并给出裁决，无静默（仅结论句措辞见 r5-a3-F002）。
- **范围闭合 / 135·136 只读**: `git diff 2e4bfa60a -- .specify/specs/135-path-time-positioning .specify/specs/136-sdd-loop-efficiency` 为空；`.specify/features.md` 135/136 行与 135/136 详情 `Status` 保持 `Ready for Review`、相对 base 无 diff；137 两载体 `Status: Planned`；`Total Features` 130 = 130 数据行；`shared/declarations/contract.yaml` 122 行、末行登记原样；`**Input**` verbatim-check PASS（195/423/`08479d9b…0898`）；未见第二套协议/owner/fact/engine/命令/技能/依赖。
- **任务可立即执行性**: 任务引用的脚本/模板/指针均存在（`scripts/bash/run-tests.sh`、`.specify/scripts/python/{gitignore-gate,declaration_reader,script-interface-check,account-clause-coverage,flow-class-check,validate-requirements}.py`、`scripts/python/{sync-mirrors,regen-command-copies,closure-acceptance-check,doc-consistency-check,pin-audit,script_interface_cli}.py`、`tests/contract/test_closure_hard_gate.py` 等）；所用 CLI 选项受支持（`sync-mirrors --write --only`、`declaration_reader --action get`、`run-tests.sh --full --names-out/--serial/--workers 4`、`account-clause-coverage --freeze`、`gitignore-gate check-ignore/classify`）；任务引用的 19 个 `tests/...::node` 中除计划重命名 `test_adjacent_concept_boundary_table_14_rows`（由 T005 在 T046 之前改名）外均存在于当前测试文件；`[green:]`/`[blockedBy:]` 标签顺序符合 Format（blockedBy 先于 green）。

## 汇总

- **CRITICAL**: 0
- **HIGH**: 0
- **MEDIUM**: 3（r5-a3-F001、r5-a3-F002、r5-a3-F003）
- **LOW**: 1（r5-a3-F004）
- **零发现声明**:
  - 无 CRITICAL / HIGH：未发现 R4 之后的契约/需求语义不一致或关键覆盖缺口。
  - 52 条款认领/覆盖/单调性、任务依赖闭包与无环、Tests Mode 先红后绿顺序、Plan-Derived Coverage 对 EAS 27 + affected pinned 6 的覆盖（除 F001 的 note 文字外）、Fact Impact Sweep 重钉/不修改裁决、overlap 35 条逐条无静默、135/136 只读与不并置第二套、任务可立即执行性：均无阻断性缺陷。
  - repair-r4 的 2 HIGH（E-04 成功表 result 约束 / C-32 小写范围）+ 2 sibling（E-06/C-10/C-20 hash 动作面 / E-04 resolve 失败形状）：独立确认已闭合。
