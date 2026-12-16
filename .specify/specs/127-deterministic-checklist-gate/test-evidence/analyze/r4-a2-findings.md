# Analyze r4-a2 Findings — 127-deterministic-checklist-gate

- Package: `analyze-r4-a2` · Line: `127-deterministic-checklist-gate` · Run: `r20261216T075306Z-127a`
- Mode: Round 4 fresh read (no prior-round conclusions carried); strictly read-only.
- Read domain (5 files): `plan.md` (722 行) · `data-model.md` (155 行) · `quickstart.md` (76 行) · `feature-ref.md` (113 行) · `research.md` (197 行)
- 口径 owner: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- Concurrency reading: `requested=24` / `effective=1` / `effective_reason=single-unit`
- 异常行: 未发现异常

## 覆盖与一致性摘要（域内可复算）

- `feature-ref.md` FR→条款映射：28 行（FR-001…FR-028 无重复缺失），覆盖契约条款 42/42（C-01…C-42）；每条条款编号均落在 `plan.md:716` 声明的所属契约区间，逐行契约文件名集合与条款区间一致（脚本比对 0 差异）。
- SC→证据映射：9 行（SC-001…SC-009）；`feature-ref.md:96` 的基线与允许集与 `plan.md:65/80/520` 一致。
- EAS 表：292 行、无重复路径（standard-spec-stage 13 / feature-delivery 267 / pinned-test 10 / lifecycle-target 2）；机械计数：命令模板 27 + 技能 SKILL.md 60 = 87 编译单元、per-tool 副本 108、技能镜像 60；`plan.md:521` 扇出闭包算术自洽（87-3=84；60-2=58）。
- data-model：E-1…E-15（15）、I-01…I-12（12）、V-01…V-15（15）连续无缺号。
- Constitution Check：26 行（I…XXVI）全部 Pass；Decision Tensions：T-001…T-003 均具 6 字段与双极，节序为 Constitution Check → Decision Tensions → Project Structure。
- research：Q1…Q8、C-D1…C-D6 连续；测量编号存在缺口（见 r4-a2-F007）。
- 域外（`requirements.md`、`contracts/`、`tests/`、`.specify/constitution.md` 等）未读，不作判定依据；凡需域外才能闭合处已标 `cross-domain`。

## Findings

### r4-a2-F001
- **id**: r4-a2-F001
- **severity**: MEDIUM
- **category**: 覆盖缺口
- **artifact**: `plan.md:555-561`（Fact Impact Sweep F2）、`research.md:142-143`（M-16 零命中事实）
- **statement**: F2 标题为「新规则名 / 检查标签 / 闭合常量标识符」，但其 pattern 漏列 4 个闭合常量（`QUANTIFIERS`、`CONDITION_LEADERS`、`QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`）及告警 label `repo-unresolvable`（亦未列 `traceability`/`file-line` 两个检查标签）；因此 F2 的「零命中」读数与 M-16「闭合常量…在 tests/**/*.py 均零命中」的断言并不覆盖这些记号。
- **evidence**: `plan.md:557` pattern 含 13 个记号（3 规则名、`chk-contiguous`、`forbidden-leading`、`soft-cap-overflow-undeclared`、7 常量）；`data-model.md:52-57`（E-7）定义结构常量 4 个 + lint 常量 7 个（含被漏的 4 个）与 `LINT_RULES` 三条；`data-model.md:26-27`（E-3）定义结构 label 4 个 + 两个告警 label（含 `repo-unresolvable`）；`plan.md:72`（PA3）与 `research.md:57-62`（C-D4）亦列出被漏常量。可复算：对 `plan.md:557` pattern 字符串做集合差，缺少上述 4 常量 + `repo-unresolvable`（`plan.md:555` 标题明确范围为「闭合常量标识符 / 检查标签」）。
- **propagation_surface**: 计划 → 任务 / 实现（Fact Impact Sweep 决定既有钉值测试的更新清单；漏扫记号可能使受影响断言未进入任务）

### r4-a2-F002
- **id**: r4-a2-F002
- **severity**: LOW
- **category**: 内部不一致
- **artifact**: `plan.md:22-24`（Summary 闭合词汇枚举）对照 `plan.md:72`（PA3）、`data-model.md:52-57`（E-7）、`research.md:57-62`（C-D4）
- **statement**: Summary 把「闭合词汇与阈值」以括号列举 9 个常量并称其为引擎模块级常量唯一定义点，遗漏了 `QUESTION_AUXILIARIES` 与 `PREDICATE_LEADERS`；PA3 / E-7 / C-D4 均把二者列为引擎模块级闭合常量。
- **evidence**: `plan.md:22-24` 列出 `FORBIDDEN_LEADING`、`TRACE_MARKERS`、`MODAL_VERBS`、`CREDENTIAL_TERMS`、`CHANNEL_TERMS`、`QUANTIFIERS`、`CONDITION_LEADERS`、`TRACEABILITY_FLOOR_PERCENT`、`SOFT_CAP_ITEMS`（9 个）；`plan.md:72` 与 `data-model.md:53-55` 另列 `QUESTION_AUXILIARIES`、`PREDICATE_LEADERS`（共 11 个）。差集可机械复算。
- **propagation_surface**: `none`

### r4-a2-F003
- **id**: r4-a2-F003
- **severity**: MEDIUM
- **category**: 内部不一致
- **artifact**: `plan.md:108`（Constitution Check 行 XVI）对照 `research.md:168-171`（C-D2）、`research.md:78-85`（M-10）、`research.md:133-135`（M-16）、`plan.md:604-614`（F7）
- **statement**: Constitution Check 原则 XVI 的 Evidence 把「陈旧尺寸注释」标为 `C-D2`，但 `research.md` 的 C-D2 是「manifest 变更的全量扇出」；陈旧尺寸注释（`~2135 B` / `~1777 B`）实际记录在 M-10/M-16 与 Fact Impact Sweep F7，并不存在对应的 C-D 编号。
- **evidence**: `plan.md:108` 原文「既存 069a 归档路径缺陷（C-D1）与陈旧尺寸注释（C-D2）」；`research.md:168` 标题「C-D2 — manifest 变更的全量扇出」；`research.md:133-135` 与 `plan.md:610-611` 记录 `~2135 B` → `~2409 B`、`~1777 B` → `~2028 B` 的陈旧注释刷新。
- **propagation_surface**: `none`

### r4-a2-F004
- **id**: r4-a2-F004
- **severity**: MEDIUM
- **category**: 欠指定
- **artifact**: `data-model.md:32-36`（E-4 CheckResult）、`data-model.md:43-49`（E-6 ValidationReport）、`data-model.md:135-136`（V-06）
- **statement**: E-4 的 `status` 语义只定义了 `count == 0 → pass`、存在该 label 的 error finding → `fail`、`file-line` 默认仓库根不可解析 → `degraded` 三种触发；当某项检查只产出 warning 且 `count > 0`（V-06 允许：存在无追溯元素的 item 但追溯率仍 ≥ `TRACEABILITY_FLOOR_PERCENT`）时，`checks[].status`（值域仅 `pass`/`fail`/`degraded`）无定义，E-6/I-04 也未消歧。
- **evidence**: `data-model.md:32-36` 三条状态规则穷举不覆盖 warning-only count>0；`data-model.md:135` V-06 明确「每 item 无追溯元素 → warning finding + 行号」与「追溯率低于 floor → error finding」可分离（例如 4/5 项可追溯：1 条 warning、比率 80% 恰过）；`data-model.md:44`（E-6 `checks` 为 E-4 数组）与 `data-model.md:114`（I-04 仅约束 status=ok 条件）未给出该情形。`cross-domain`：`contracts/engine-interface.contract.md` / `check-rules.contract.md` 未在本域读取，若契约另有规定需以此复核。
- **propagation_surface**: 计划 → 任务 / 实现（引擎 status 派生与 `--json` schema 契约测试）

### r4-a2-F005
- **id**: r4-a2-F005
- **severity**: MEDIUM
- **category**: 内部不一致
- **artifact**: `plan.md:680`（EP-003）对照 `research.md:11-18`（M-01）、`research.md:66-70`（M-08）、`research.md:158-160`（M-20）
- **statement**: Execution Premise EP-003 的 Evidence 标注为 `M-01/M-08`，但 M-01 是校验器家族形态、M-08 是 `run-determination.py` 生成源；两者均不含 `pre-analyze-check.py` 的 `--stage` 花名册（L99–103 `STAGES`、L211–216 `_DECLARED_STAGES`、`driver-gate-roster.yaml` stages）测量。`research.md` 中唯一提及 `pre-analyze-check.py` 的 M-20 只涉及依赖声明块格式。该前提的实测依据在 research 测量台账中缺失/错挂。
- **evidence**: `plan.md:680` 原文「M-01/M-08：`pre-analyze-check.py` L99–103 `STAGES` 三值、L211–216 `_DECLARED_STAGES`；声明层 `driver-gate-roster.yaml` stages 同三值」；`research.md:11-14` M-01 内容为 `validate-requirements.py` / `validate-tasks.py`；`research.md:66-70` M-08 内容为 `run-determination.py` / `probe-utils.py`；`research.md:158-160` M-20 内容为 `declared_dependency_files`。可复算：在 `research.md` 全文检索 `pre-analyze-check` 仅命中 M-20。
- **propagation_surface**: 计划 → 任务 / 实现（PA10 checklist 阶段边界裁定依赖该前提）

### r4-a2-F006
- **id**: r4-a2-F006
- **severity**: LOW
- **category**: 内部不一致
- **artifact**: `plan.md:66`（Scale/Scope）对照 `plan.md:198-204`（Source Code 列表）、`plan.md:509-515`（EAS pinned-test 行）、`plan.md:545`（Fact Impact Sweep Reading）
- **statement**: Scale/Scope 写「测试面 3 个新模块 + 6 个受钉测试更新」，但 Source Code 列表、EAS 中 `pinned-test | modify` 行均逐文件列出 7 个被测文件、Fact Impact Sweep Reading 也记「affected: 7 test files」。若「6」意在排除仅补强断言的 `test_compile_propagation_order.py`，该口径未在文中声明，计数口径不可判定。
- **evidence**: `plan.md:66` 原文；`plan.md:198-204` 列 7 个既有测试（compile_propagation_order、feedback_step_reference_form、docs_step_injection、review_p1_recheck_waiver、expression_compatibility、store_layout_migration_us1_us2、store_layout_migration_us3_us6）；`plan.md:509-515` 为 7 行 `pinned-test | modify`；`plan.md:545` 为 7 个 affected 文件。7 ≠ 6。
- **propagation_surface**: 计划 → 任务 / 实现

### r4-a2-F007
- **id**: r4-a2-F007
- **severity**: LOW
- **category**: 内部不一致
- **artifact**: `research.md:5`（头部范围 `M-01…M-20`）、`research.md:126-160`（M-16…M-18、M-20）；对照 `plan.md:100`、`plan.md:169`、`plan.md:719`
- **statement**: research 头部与 plan 三处均声称测量编号范围 `M-01…M-20`，但 `research.md` 实际仅有 M-01…M-18 与 M-20，M-19 缺失；编号不连续，声明范围与实际条目数不符。
- **evidence**: 对 `research.md` 提取 `M-\d{2}` 唯一集合 = {M-01…M-18, M-20}（19 个）；无任何 `M-19` 文本；`plan.md:100`「research.md M-01…M-20 + …」、`plan.md:169`、`plan.md:719`「M-01…M-20」均声明 20 条。可复算：`grep -oE 'M-[0-9]{2}' research.md | sort -u`。
- **propagation_surface**: `none`

### r4-a2-F008
- **id**: r4-a2-F008
- **severity**: LOW
- **category**: 歧义
- **artifact**: `plan.md:136`（T-001）、`plan.md:147`（T-002）、`plan.md:158`（T-003）expected_sacrifice 字段
- **statement**: 三条 Decision Tension 的 `expected_sacrifice` 均以 `SC-00N Source ↓` 起首（SC-002 / SC-001 / SC-004）；记号 `Source ↓` 在五份读域文件中无任何定义或说明，无法从本域判定其是否为目标 owner 可解析的「声明测量源」格式，或仅为残留文本。
- **evidence**: `plan.md:136`「**expected_sacrifice**: SC-002 Source ↓ …」、`plan.md:147`「SC-001 Source ↓ …」、`plan.md:158`「SC-004 Source ↓ …」；对五份域文件检索 `Source`/`↓`，无定义或解释（`plan.md:182`/`527` 的 Source 为无关表头）；`detection-and-severity.md:111` 的 `expected-sacrifice-unmapped` 判据以「解析到声明测量源」为准。`cross-domain`：`.specify/shared/guidelines/decision-tension.md` 为记录形态 owner，未在本域读取。
- **propagation_surface**: `none`

### r4-a2-F009
- **id**: r4-a2-F009
- **severity**: LOW
- **category**: 歧义
- **artifact**: `research.md:144-145`（M-17）对照 `plan.md:22-28/37/41`、`data-model.md:80`、`quickstart.md:15-20`、`feature-ref.md:15-24`
- **statement**: M-17 记录 `test_bilingual_expression.py`「对三个 STR 字面量做唯一消费点扫描」，但五份域制品共引用 6 个不同 STR 记号（STR-001…STR-006）；「三个」未指明是哪三个，也未说明 STR-004/005/006 是否在该测试扫描面内，疑似修复新增 STR-004…006 后该读数未同步。
- **evidence**: `research.md:145` 原文「`test_bilingual_expression.py` 对三个 STR 字面量做唯一消费点扫描」；域内出现的 STR 集合 = {STR-001, STR-002, STR-003, STR-004, STR-005, STR-006}（`plan.md:16,25,28,37,41`；`data-model.md:80`；`quickstart.md:15,16,20`；`feature-ref.md:15,16,23,24`）；`research.md` 自身仅出现 STR-001/002/006。可复算：`grep -rhoE 'STR-[0-9]{3}' <5 files> | sort -u`。
- **propagation_surface**: `none`

### r4-a2-F010
- **id**: r4-a2-F010
- **severity**: LOW
- **category**: 歧义
- **artifact**: `feature-ref.md:104`（跨特性边界 114 行）对照 `plan.md:152-157`（T-003）、`research.md:71-77`（M-09）、`research.md:168-171`（C-D2）
- **statement**: 跨特性边界表对 114 的约束写「只修 `create-checklist` 生成面 `--feature`（manifest 来源）」，未提及 manifest 源变更会重写全部 87 编译单元 + 108 per-tool 副本 + 60 技能镜像；字面易被读为只触及 create-checklist 单面，与 plan T-003/EAS 的全量扇出事实存在表述歧义。
- **evidence**: `feature-ref.md:104` 原文；`plan.md:152-156` T-003 decision/pole_b 明列 87 编译单元、108 副本、60 镜像；`plan.md:521` 扇出闭包；`research.md:71-77` M-09 传播面实测（27×4=108 副本、60 技能镜像）。可复算：对照 feature-ref 边界行与 EAS feature-delivery 行数（compiled faces 27 命令+60 技能）。
- **propagation_surface**: 计划 → 实现（边界声明可能低估评审/合并面）

## 按严重级统计

- CRITICAL: 0
- HIGH: 0
- MEDIUM: 4（r4-a2-F001, F003, F004, F005）
- LOW: 6（r4-a2-F002, F006, F007, F008, F009, F010）

## 说明

- 本包为只读分析包，未修改任何既有文件；未派发子系统、未写状态脊、未提交。
- `cross-domain` 引用：`contracts/`、`requirements.md`、`tests/`、`.specify/constitution.md`、`.specify/shared/guidelines/decision-tension.md` 均未作判定依据。
