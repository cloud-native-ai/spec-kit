# analyze-a2 findings — 127-deterministic-checklist-gate / r20261216T075306Z-127a

**Package**: analyze-a2（只读）· **Line**: 127-deterministic-checklist-gate
**Read domain (judgment surface only)**: `plan.md` · `data-model.md` · `quickstart.md` · `feature-ref.md` · `research.md`
**口径 owner**: `.specify/skills/internal/analyze-artifacts/{SKILL.md,references/detection-and-severity.md,references/validation-and-report.md}`
**Counts**: C=0 · H=2 · M=5 · L=6 · total=13

> All line numbers cite files relative to `.specify/specs/127-deterministic-checklist-gate/`.
> Out-of-domain artifacts (requirements.md, contracts/, constitution.md, tasks.md, .specify/features*) were **not read**;
> where they are mentioned they are marked `cross-domain` and are never used as judgment basis.

---

## HIGH

### a2-F001
- **severity**: HIGH
- **category**: inconsistency（跨制品语义冲突）
- **artifact**: `plan.md:73`（PA4）· `plan.md:141`（T-002 decision；标题 `plan.md:139` 自相张力）· `data-model.md:86-87`（E-12 退出码）· `data-model.md:128-129`（V-03）· `data-model.md:34-35`（E-4）
- **statement**: 同一对象（显式传入的非法 `--repo`）被两份 plan-owned 制品赋予互斥语义：plan 的 PA4 与 T-002 说 `--repo`/仓库根不可解析时仅 `file-line` 检查降级（`degraded` + `repo-unresolvable` warning + `status=degraded`，无 error 时退出 0）；data-model 的 E-12 与 V-03 说 `--repo` 显式非存在目录**退出 2**，只有"默认仓库根不可推导"才降级。实现与契约测试无法同时满足两种判据；且 T-002 标题（「仅仓库根不可解析降级」）与其 decision 正文（「仅 `--repo`/仓库根不可解析时 … 降级」）本身即不一致。
- **evidence**:
  - `plan.md:73`: 「`--repo` 不可解析仅 `file-line` 检查 `degraded` + `repo-unresolvable` warning + 总 `status=degraded`（无 error 时退出 0）」
  - `plan.md:141`: 「仅 `--repo`/仓库根不可解析时 `file-line` 检查降级（`degraded` + `repo-unresolvable` warning + 总 `status=degraded`）」
  - `data-model.md:86-87`: 「退出码：… 2（输入/解析错误：checklist 缺失/… requirements 缺失/不可解析，`--repo` 非目录，`--lint` 非法规则，未知选项）」
  - `data-model.md:128-129`: 「V-03 `--repo` 显式非存在目录 → 退出 2；默认仓库根不可推导 → `file-line` 检查 `degraded` + warning `repo-unresolvable` + 总 `status=degraded`」
  - 复算：`grep -n '`--repo`' plan.md data-model.md` 逐条对照即可复现两种读法。
- **propagation_surface**: 引擎实现 `scripts/python/validate-checklist.py` 的 CLI 退出码/status 语义 + `tests/contract/test_checklist_validator.py` 契约断言（cross-domain：`contracts/engine-interface.contract.md` 未读；若其已裁定，需以同一裁定改齐另一份制品）

### a2-F002
- **severity**: HIGH
- **category**: inconsistency（包含性封闭 / containment closure）
- **artifact**: `plan.md:65`（Constraints）· `data-model.md:121-122`（I-12）· `plan.md:519`（Evidence-sink class）· `plan.md:80`（PA11）· `plan.md:175`（Project Structure）
- **statement**: SC-009 包含性封闭的允许集公式为「变更集 ⊆ Expected Artifact Set ∪ 证据落点类」且「允许集之外逐字节一致」，但 PA11 明言 `checklists/` 后续阶段产物「按阶段规则另行计入」——该路径族既不在 EAS（292 行枚举无任何 `checklists/` 成员）也不在 EvidenceSinkClass（`plan.md:519` 只含 `test-evidence/` 与 `checkpoints/` 两个目录）。只要后续阶段在 `checklists/` 下产生或修改文件，变更集即落在公式的允许集之外，与"允许集之外逐字节一致/变更集 ⊆ 允许集"直接冲突；封闭允许集缺少这一显式 carve-out。
- **evidence**:
  - `plan.md:65`: 「变更集 MUST ⊆ Expected Artifact Set ∪ 证据落点类（SC-009 五要件，`contracts/adjacent-distribution-guard.contract.md` C-39；基线 = feature base `3152eaa216f281b881e5df14ca68180fac3e142c`）」
  - `data-model.md:121-122`: 「I-12 范围包含：变更集 ⊆ Expected Artifact Set ∪ EvidenceSinkClass；允许集之外逐字节一致；…」
  - `plan.md:519`: 「Evidence-sink class: `.specify/specs/127-deterministic-checklist-gate/test-evidence/` 与 `.specify/specs/127-deterministic-checklist-gate/checkpoints/` 下全部文件」
  - `plan.md:80`: 「…`checklists/` 后续阶段产物按阶段规则另行计入。」
  - 复算：`grep -n 'checklists' plan.md` → 仅 `L80` 与 `L175`；EAS 表 `plan.md:223-516` 无 `checklists/` 路径。
- **propagation_surface**: SC-009（成功判据）及其变更集归类/逐字节核对记录；下游 `tasks.md` / `verification.md` 的 SC-009 证据（cross-domain：requirements.md 的 SC-009 原文未读，本发现仅依据域内三处条款与 EAS 枚举）

---

## MEDIUM

### a2-F003
- **severity**: MEDIUM
- **category**: inconsistency（闭合常量清单漂移）
- **artifact**: `plan.md:22-24`（Summary）vs `plan.md:72`（PA3）· `data-model.md:52-55`（E-7）· `research.md:54-62`（M-07 / C-D4）
- **statement**: Summary 以「闭合词汇与阈值（…9 项…）为引擎模块级常量唯一定义点」的口径列出 9 个常量，漏列 PA3/E-7/C-D4 明定为引擎模块级常量的 `QUESTION_AUXILIARIES` 与 `PREDICATE_LEADERS`；同一"唯一定义点"清单在 plan 内部两处（Summary vs PA3）成员数 9 vs 11 不一致。research M-07 的清单（L54-55）同样漏列二者，直到 C-D4（L57-62）才补入——与 E-7「每一词表/阈值只在本模块出现一次」及 I-02 的单一定义清册对齐性存疑。
- **evidence**:
  - `plan.md:22-24`: 列 `FORBIDDEN_LEADING / TRACE_MARKERS / MODAL_VERBS / CREDENTIAL_TERMS / CHANNEL_TERMS / QUANTIFIERS / CONDITION_LEADERS / TRACEABILITY_FLOOR_PERCENT / SOFT_CAP_ITEMS`（9 个）
  - `plan.md:72`: 增列 `QUESTION_AUXILIARIES`、`PREDICATE_LEADERS` 后声明「全部为引擎模块级常量」（11 个）
  - `data-model.md:52-55`: E-7 lint 常量含 `QUANTIFIERS、CONDITION_LEADERS、QUESTION_AUXILIARIES、PREDICATE_LEADERS`
  - `research.md:57-62`: C-D4 声明二者「随 `QUANTIFIERS`/`CONDITION_LEADERS` 一并单一定义」
- **propagation_surface**: 方法指引（`shared/guidelines/checklist-methodology.md`）的常量 pointer 引用面 + `scripts/python/validate-checklist.py` 的 E-7 常量实现/评审核对

### a2-F004
- **severity**: MEDIUM
- **category**: inconsistency（计数不一致）
- **artifact**: `plan.md:66`（Scale/Scope）vs `plan.md:508-514`（EAS pinned-test modify 7 行）· `plan.md:543-544`（Fact Impact Sweep affected）· `plan.md:197-203`（Source Code 树）
- **statement**: Scale/Scope 写「测试面 3 个新模块 + **6** 个受钉测试更新」，但 EAS 表 `pinned-test | modify` 实有 **7** 行（L508–514）、Fact Impact Sweep 阅读列 **7** 个 affected 测试文件（L544）、Source Code 树也逐一列出 7 个受钉更新（L197–203）。"6" 漏计 1 个受钉测试更新（7 个文件为：compile_propagation_order / feedback_step_reference_form / docs_step_injection / review_p1_recheck_waiver / expression_compatibility / store_layout_migration_us1_us2 / store_layout_migration_us3_us6）。
- **evidence**:
  - `plan.md:66`: 「…测试面 3 个新模块 + 6 个受钉测试更新；生命周期载体 2 个。」
  - `plan.md:508-514`: 连续 7 行 `| tests/... | pinned-test | modify | … |`
  - `plan.md:544`: 「affected: 7 test files / 7 fact entries（…7 个文件名…）」
  - 复算：`awk 'NR>=225&&NR<=516' plan.md | grep -c '| pinned-test | modify |'` → 7
- **propagation_surface**: 计划 → 任务 / 实现（`/speckit.tasks` 的 pinned-test 更新清单可能继承"6"而漏排 1 个受钉测试更新）

### a2-F005
- **severity**: MEDIUM
- **category**: inconsistency（Execution Premise 证据与 research M 条目不对应）
- **artifact**: `plan.md:679`（EP-003）vs `research.md:11-14`（M-01）· `research.md:66-70`（M-08）· `research.md:158`（M-20）；附 `plan.md:678`（EP-002）vs `research.md:26-29`（M-04）
- **statement**: EP-003 的 Evidence 列以「M-01/M-08：」引出 `pre-analyze-check.py` L99–103 `STAGES` 三值、L211–216 `_DECLARED_STAGES` 以及 `driver-gate-roster.yaml` stages 三值；但 research.md 的 M-01 只写 validate-requirements/validate-tasks 家族，M-08 只写 run-determination.py/probe-utils.py，两处均不含上述任何读数；research.md 中 `pre-analyze-check.py` 仅在 M-20（L158）以 `declared_dependency_files` 出现，`driver-gate-roster.yaml` 全文未出现。该 premise 标 `verified`，但域内无对应可复算读数。(同表 EP-002 的 `READER_MARKERS` L44–46、`READER_WINDOW = 40` L48 读数也不在 research.md 的 M-04 文本内；若落在原始测量文件应注明出处。)
- **evidence**:
  - `plan.md:679`: 「| EP-003 | `pre-analyze-check.py` 的 `--stage` 花名册为 requirements/plan/tasks（有声明层覆盖入口），当前不接受 `checklist` | M-01/M-08：`pre-analyze-check.py` L99–103 `STAGES` 三值、L211–216 `_DECLARED_STAGES`；声明层 `driver-gate-roster.yaml` stages 同三值 | verified | — |」
  - `research.md:11-14`（M-01）与 `research.md:66-70`（M-08）全文无 `pre-analyze-check.py` / `STAGES` / `driver-gate-roster`
  - 复算：`grep -n 'pre-analyze-check\|STAGES\|_DECLARED_STAGES\|driver-gate-roster' research.md` → 仅 L158（`declared_dependency_files`）
- **propagation_surface**: 计划 → 任务 / 实现（EP-003 支撑"checklist 阶段 deterministic 算子划界"裁定：`plan.md:33,79,80`；前提不可复算则划界裁定缺证据）

### a2-F006
- **severity**: MEDIUM
- **category**: inconsistency（研究读数编号覆盖缺口）
- **artifact**: `research.md:5,153,158` · `plan.md:100,169,718`
- **statement**: 多处声明 research.md 携带 `M-01…M-20`（二十条）读数，但 research.md 正文实有 M-01…M-18 后直接跳到 M-20（L153→L158），唯独缺 **M-19**；`plan.md:100` 还把「`research.md` M-01…M-20」用作宪法原则 VIII 的合规证据，`plan.md:169/718` 重复该范围声明。
- **evidence**:
  - `research.md:5`: 「…`test-evidence/research-measurements-2026-12-16.txt`（M-01…M-20）。」
  - `research.md:153` = M-18 条；`research.md:158` = M-20 条（相邻无 M-19）
  - 复算：`grep -oE 'M-[0-9]{2}' research.md | sort -u` → 01–18、20（无 19）
  - `plan.md:100/169/718` 均写 M-01…M-20
- **propagation_surface**: 计划 → 评审/实现证据链（研究读数登记表不闭合；若 M-19 即 EP-003 对应读数，应与 a2-F005 一并修复）

### a2-F007
- **severity**: MEDIUM
- **category**: underspecification
- **artifact**: `data-model.md:32-36`（E-4）· `data-model.md:132-133`（V-06）· `data-model.md:138-139`（V-09）· `data-model.md:128-129`（V-03）
- **statement**: E-4 对 `CheckResult.status` 只定义三种情形：`count == 0 → pass`；存在该 label 的 error finding → `fail`；`file-line` 在仓库根不可解析 → `degraded`。但 V-06 允许 `traceability` 检查仅产出 warning 而无 error（每 item 无追溯元素给 warning，而追溯率仍 ≥ floor）——此时该检查 `count > 0`、无 error、非 file-line，`status` 无规则可判。另 E-4 未说明非四项检查标签的告警（`soft-cap-overflow-undeclared`，V-09 L138-139）是否/如何归属某个 `CheckResult.count`。
- **evidence**:
  - `data-model.md:33-35`: 「字段：`label`…、`status`（`pass` / `fail` / `degraded`）、`count`（该检查产出的 finding 数）。语义：`count == 0` → `pass`；存在该 label 的 error finding → `fail`；`file-line` 检查在仓库根不可解析时 → `degraded`…」
  - `data-model.md:132`: 「V-06 每 item 无追溯元素 → warning finding + 行号；追溯率低于 `TRACEABILITY_FLOOR_PERCENT` → error finding」
  - 可复现样例：10 items、9 traceable（90% ≥ 80%，无比例 error）、1 item 无追溯元素 → `traceability` label 产出 count=1 的 warning，无 error；按 E-4 判定不出 pass/fail/degraded。
- **propagation_surface**: 引擎实现（`checks[]` 状态派生）+ `tests/contract/test_checklist_validator.py` 的 JSON schema/契约断言 + `--json` 下游消费者

---

## LOW

### a2-F008
- **severity**: LOW
- **category**: inconsistency（交叉引用错配）
- **artifact**: `plan.md:108`（Constitution Check 行 XVI）vs `research.md:168`（C-D2 定义）· `research.md:133-134`（M-16）· `plan.md:77`（PA8）
- **statement**: Constitution Check 行 XVI 的 Evidence 把「陈旧尺寸注释」标为 `（C-D2）`；域内 C-D2 的定义是「manifest 变更的全量扇出」（`research.md:168`），陈旧尺寸注释实际由 M-16（`research.md:133-134`）与 PA8（`plan.md:77`）承载。引用了错误的冲突消歧编号。
- **evidence**: `plan.md:108` 原文「…陈旧尺寸注释（C-D2）…」；`research.md:168`「C-D2 — manifest 变更的全量扇出」；`research.md:133-134` 描述 L39 `~2135 B` / L163 `~1777 B` 陈旧注释。
- **propagation_surface**: none

### a2-F009
- **severity**: LOW
- **category**: ambiguity
- **artifact**: `data-model.md:121-122`（I-12）· `plan.md:65` · `plan.md:122`
- **statement**: I-12 句尾标注「（SC-009 五要件）」，但该句按顶层分号并列仅 4 项（变更集 ⊆ 允许集 / 允许集外逐字节一致 / 允许集内结构不变量 / 无未定义聚合词）；若把括号内三项结构不变量拆开计数则为 6 项——两种读法都复算不出「五」。SC-009 权威要件清单在 requirements.md（`cross-domain`，未读，不作判定依据），域内复述与标注数量不对齐，按 I-12 文本无法核对 "五要件" 闭环。
- **evidence**: `data-model.md:121-122` 原文；`plan.md:65` 与 `plan.md:122` 均复述「SC-009 五要件」而无要件枚举。
- **propagation_surface**: SC-009（成功判据）核对说明 / 评审

### a2-F010
- **severity**: LOW
- **category**: ambiguity
- **artifact**: `plan.md:544` vs `plan.md:546-669`（F1–F13）
- **statement**: Fact Impact Sweep 的 Reading 写「affected: 7 test files / 7 fact entries」，但同节共 13 条 fact entry（F1–F13），其中含 affected 行的只有 F5/F6/F7/F8/F10（另 F12 交叉注明「经 F10 计入」）。「fact entries」的计数单位未定义：7 只能对应 (F 节 × affected 文件) 的 affected 行数（2+2+1+1+1），既不是 fact 节数（5 或 6）也不是总数（13）；可被误读为 7 条 fact 节受影响。
- **evidence**: `plan.md:544` 原文；affected 行见 `plan.md:584,585,597,609,610,621,639,661`（8 行含 1 行交叉注明）；F1–F13 标题依次在 `plan.md:546,554,562,570,578,590,603,615,624,633,643,651,663`。
- **propagation_surface**: none（阅读摘要口径，不改变 re-pin 集合）

### a2-F011
- **severity**: LOW
- **category**: ambiguity
- **artifact**: `research.md:72-74`（M-09）· `plan.md:281-338,447-504`（EAS 技能枚举）· `data-model.md:95`（E-14）
- **statement**: M-09 写作「60 个技能 SKILL.md（18 external + 42 internal；唯一无 banner 的技能：`skills/internal/manage-anchor/SKILL.md`）」。按字面 manage-anchor 属于这 60 个技能之一却无 banner，与「编译单元 = 带 AUTO-GENERATED banner 者」（E-14）矛盾；实际 plan EAS 逐文件枚举的 60 个编译技能为 18 external + 42 internal 且不含 manage-anchor（`grep -n manage-anchor plan.md` 无命中）。措辞未交代技能总数为 61、其中 60 个有 banner 被编译、manage-anchor 排除在外的关系。
- **evidence**: `research.md:72-74` 原文；EAS 技能行统计：internal SKILL 42 行（含 `create-checklist` L247、`sanitize-materials` L249）+ external SKILL 18 行 = 60，无 manage-anchor 行。
- **propagation_surface**: none（研究措辞歧义；EAS 枚举可机械闭合）

### a2-F012
- **severity**: LOW
- **category**: feature-linkage / inconsistency（跨特性边界成员漂移）
- **artifact**: `feature-ref.md:98-107`（跨特性边界表；125 在 L107）· `plan.md:690-696`（依赖声明块 5 项）· `research.md:153`（M-18 依赖声明集 5 项）
- **statement**: feature-ref 的跨特性边界表列 6 个特性（003/010/114/115/119/125），而 plan Inherited Blockers 的 dependency artifacts 声明块与 research M-18 的依赖声明候选集只列 5 个（无 125）。125 是仅作先例引用，还是应进入依赖声明/阻断抽取，域内制品未说明；两制品对"跨特性边界 / 依赖"成员面不一致。
- **evidence**: `feature-ref.md:102-107` 六行；`plan.md:692-696` 五条声明；`research.md:153`「依赖声明集…：`003` / `010` / `114` / `115` / `119`」。
- **propagation_surface**: 特性链接/评审（Inherited Blockers 抽取集合）

### a2-F013
- **severity**: LOW
- **category**: ambiguity / coverage gap
- **artifact**: `quickstart.md:16-18`（S-1 step 2）vs `data-model.md:33-35`（E-4）· `data-model.md:86-87`（E-12）· `data-model.md:128-129`（V-03）
- **statement**: quickstart S-1 step 2 描述结构校验输出为「逐项给出 pass/fail 与计数；退出码 0 = 无 error」，未提 E-4 定义的第三态 `degraded`（仓库根不可解析时 `file-line` 为 degraded、总 `status=degraded`，退出码仍为 0 且允许 warning）。按此流程推演，读者会把退出 0 误读为全绿；而 S-1 step 5 的 U4 判定条件恰是「exit 0 且 `status=ok`」，其与 exit 0 的差别在 S-1 step 2 不可见。
- **evidence**: `quickstart.md:16-18` 原文；`data-model.md:34-35`（file-line 降级）、`data-model.md:86`（「退出码：0（无 error，允许 warning/degraded）」）、`data-model.md:128-129`（V-03）。
- **propagation_surface**: 使用者流程推演 / 评审（文档面；无既有下游制品被改）

---

## Domain verification summary（本域已核对、未成 finding 的事实）

- **FR→条款覆盖**：`feature-ref.md:55-82` 28 行，FR-001…FR-028 无缺无重；引用条款并集恰为 C-01…C-42（42/42），且每条条款归属的契约文件与其条款号段（engine C-01…C-07 / check-rules C-08…C-16 / lint-rules C-17…C-23 / wiring C-24…C-32 / guard C-33…C-42，`plan.md:715`）一致。
- **SC→证据**：`feature-ref.md:88-96` 9 行，SC-001…SC-009 全覆盖。
- **Decision Tensions**：`plan.md:124-159` 的 `## Decision Tensions` 紧邻 `## Constitution Check` 与 `## Project Structure` 之间；T-001…T-003 标识唯一递增；每条含 decision / antithesis / binding_constraints(pole_a,pole_b) / discriminating_evidence / expected_sacrifice / revision_trigger 且非空。expected_sacrifice 的「SC-002/SC-001/SC-004 Source ↓」解析目标属 requirements.md（`cross-domain`，未读）。
- **EAS 封闭枚举计数（复算）**：`plan.md:223-516` 表共 292 行（standard-spec-stage 13 / feature-delivery 267 / pinned-test 10（3 create + 7 modify）/ lifecycle-target 2），无重复 member 路径；编译面 87 = 27 命令模板行 + 60 技能 SKILL 行（27 命令含 `checklist.md` L244；技能含 `create-checklist` L247、`sanitize-materials` L249 及 58 行 L281-338）；108 per-tool 副本行 = 27×4（L339-446）；60 技能镜像 = 58 行 L447-504 + 2 行 L248/L250；5 非编译源镜像（L239/241/243/246/252）。`plan.md:520` 的「余 84 个」= 87−3 与枚举一致。
- **Mirror Obligations / baseline**：`plan.md:524-537` 与 `feature-ref.md:36-49`、`quickstart.md:56-64`、`research.md:102-110` 的基线读数（87 units / 23 / 540 / 163 / 20 / 140 / 140）一致；`templates` 对排除 `commands`、`scripts` strict、`.specify/templates/commands/` 已退役与 M-12 一致。
- **字节余量算术**：2389+20=2409 < 2500，2008+20=2028；2500−2389=111；704×2=1408（T-001 revision trigger）——均可复算成立。
- **占位符**：五份文件无 TODO/TKTK/???/FIXME/TBD/XXX。
- **未发现**域内可判定的宪法冲突（`.specify/constitution.md` 为 `cross-domain` 未读；Constitution Check 26 行内部计数 I–XXVI 自洽）。
- **交叉域说明（仅标注，不作判定依据）**：requirements.md（SC-009 五要件、clarifications、EP/RS 计数）、`contracts/*.md`（C-01…C-42 正文）、`.specify/constitution.md`、`.specify/features*.md`、`tasks.md`、`test-evidence/*` 原始测量文件、`research-measurements-2026-12-16.txt`。
