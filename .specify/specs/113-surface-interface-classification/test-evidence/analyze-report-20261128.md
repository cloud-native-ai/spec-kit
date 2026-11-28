分析完成。以下为 analyze 阶段的报告正文。

---

# /speckit.analyze — Feature 113 Surface Interface Classification（表面接口分类）

**Stage**: analyze（只读变体）· **Branch**: `113-surface-interface-classification` · **Entry**: `722268715`
**Authority**: `.specify/specs/113-surface-interface-classification/requirements.md`（18 FR / 6 SC / A-01…A-08 / 3 clarify rulings）
**Analyzed set**: plan.md、research.md（38 M / 14 D）、data-model.md（11 E / 26 I / 6 domains）、contracts ×6（62 clauses）、tasks.md（49 rows）、quickstart.md（8 scenarios）、feature-ref.md、checklists ×2、feature registry
**Read-only**: 未修改任何制品、未提交、未 push；验证波后 `git status --porcelain` 为空。仅 wrap-up 三份记账文件落盘（见文末）。

## 1. 同作者条件与检测方式

**同作者门（objective-analysis-gate）不触发**：被分析制品均由更早阶段的执行体（clarify / plan / tasks / checklist）写入，早于本会话（提交 `a21e9d437` → `722268715`）；独立作者关系已提供门所寻求的新鲜上下文。检测由本会话直接完成；按 §5.5，全部 HIGH 仍经**独立只读验证器**复核（与检测不相交）。

**并发评估（subagent-definitions 义务）**：class = `concurrent-by-default`（skill 执行体）；可分派单元 = 3 个验证 worker；carrier = `dispatch.sh` 只读进程载体（`--tools Read Grep Glob Bash --no-session-persistence`，**未**使用宿主内建子代理/会话 API）；requested=3、effective=3、effective_reason=n/a（并发默认满足）。检测为分析者单趟分析（同作者门未触发）。

## 2. 确定性门（全部通过）

| 门 | 结果 |
|---|---|
| `check-prerequisites.sh --json` | REQUIREMENTS_DIR 解析成功；MODE=C；8 类文档齐备 |
| `account-clause-coverage.py` | `status: ok`；claimed 62；**FR universe 18 / claimed 18 / uncovered 0**；基线外 0；1 warning（`clause-unparsable` 111 文件为全局解析存疑，非本特性错误） |
| `validate-decision-tensions.py` | errors 0 / warnings 0；`## Decision Tensions` 为带逐类理由的 N/A 形式，被接受 |
| `validate-tasks.py` | PASS 0 error / 0 warning |
| `pre-analyze-check.py --stage tasks` | `decision=pass`，errors=0，advisories=97（24 external-clause + 73 planned-path，均预期） |
| `sync-mirrors.py --check` | rc 0（`shared/` 133 files byte-identical） |
| `regen-command-copies.py --check` | rc 0（全部每工具副本与模板一致） |
| `flow-class-check.py --check` | 94 units / 0 findings |
| 占位符扫描（TODO/TKTK/???） | 无未决占位符 |

**注意**：以上机械门全部为“结构/路径”级检查——`validate-tasks.py` 只查 green 悬挂/跨阶段/冲突/路径分歧，**不检查绿点表命名的测试是否被某个编写行创建**；这正是下述 C-01/C-02 能穿过所有门的原因。

## 3. 发现（16 项：3 HIGH / 5 MEDIUM / 8 LOW）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation |
|----|----------|--------------------|----------|-------------|---------|----------------|
| C-01 | Coverage gap | T014 验证门 → DoD-3/GATE-3 | **HIGH** | `contracts/surface-interface-checker.contract.md` C-203 及追溯行；`tasks.md` T005、绿点行 C-203、T014 | C-203 的唯一 pinning test `test_finding_kinds_closed` **没有任何任务行编写**；T005（唯一编写该测试文件的行）的 14 项清单恰好漏它；按文件规则 T014 只能只读运行、不能创建测试 | 把该测试名加入 T005 清单，或新增一行测试编写任务 |
| C-02 | Coverage gap | T049 验证门 → DoD-3/GATE-3/GATE-6 | **HIGH** | `contracts/machine-facing-contract.contract.md` C-409 及追溯行；`tasks.md` T027/T034/T039、绿点行 C-409、T049 | C-409 的 pinning test `test_internal_docs_presentation` **没有编写行**；三个编写该声明测试文件的行均不含它 | 加入 T027 或 T034 的清单，或新增一行 |
| C-03 | Coverage gap | SC-002（final）→ GATE-4/DoD-7 | **HIGH** | `requirements.md` SC-002 及 Measurement Sources；`feature-ref.md` §5；`tasks.md` T033/T045/T047、DoD-5/7、GATE-4；`quickstart.md` S-4/S-5；`contracts/human-facing-response.contract.md` C-305/C-307 | SC-002 的「检查器 + 抽样验收」只有机械半条：守卫读**声明文本**而非运行时输出；抽样半条**无任务承接、无样本量/选择规则/判定规则**；feature-ref 声称的“sampled no-arg runs in the batch evidence”在 T045 中不存在 | 在 requirements/plan/tasks 定义抽样协议并落一个执行行，或修订 SC-002 的度量源与判定规则 |
| C-04 | Coverage gap | T015/T016 替换记录 → C-508 文档义务 | MEDIUM | `contracts/marker-migration.contract.md` C-508；`tasks.md` T015/T016/T021；`feature-ref.md` §6 | C-508 的「替换文档 MUST 指明重新初始化路径」半条无任务、无证据；该条款仍由 T015 声称 green，而其测试只覆盖 missing-token 半条 | 在 T016 的替换记录中显式写明 re-initialization 路径，并补一个可检证据 |
| I-01 | Inconsistency | 检查器 finding-kind 实现 + `test_client_mode_agreement` | MEDIUM | `data-model.md` §2 E-5；`contracts/surface-interface-checker.contract.md` C-203/C-208 | E-5 的 `duplicate-classification` 触发词同时包含“client copies of one stem disagree”，而 C-203/C-208 把同一缺陷定为 `copy-disagreement`——同一对象两个 kind | 从 E-5 的 `duplicate-classification` 删除副本半句，保留 `copy-disagreement` |
| I-02 | Inconsistency | inventory 视图 schema（C-205）实现 | MEDIUM | `requirements.md` §Key Entities（Surface 属性）；`data-model.md` §2 E-1；`contracts/surface-interface-checker.contract.md` C-205 | Requirements 的 Surface 属性含「契约所有者」，设计 E-1/C-205 无该字段（“来源”由 `layer`/`path` 承载，可接受） | 在 E-1/C-205 增 `contract_owner`，或回写 Key Entities |
| U-01 | Underspecification | T035/T037 的 `human_entry` 取值 + SC-004 判定 | MEDIUM | `requirements.md` FR-008；`contracts/machine-facing-contract.contract.md` C-403；`tasks.md` T035/T037 | FR-008 要求 fail-closed「指向对应的人读入口」，未授权 `none` 分支；C-403 允许 `human_entry: none`——无入口的 internal 表面在需求原文下不可满足 | 在 requirements 增补 `none` 分支与诚实措辞义务（或回写设计） |
| U-02 | Underspecification | SC-005 替代例外判定 + T016/T045 记录 | MEDIUM | `requirements.md` FR-012/SC-005；`feature-ref.md` §6；`tasks.md` T016/T045 | 「已记录并获批的替代」未定义批准主体/载体；无人值守运行中无批准步骤，SC-005 的例外判定不可判定 | 定义批准载体（例如把本次运行授权视为批准）并写入替换记录 |
| I-03 | Inconsistency | none | LOW | `requirements.md` FR-002；`research.md` M-011；`plan.md` EP-003；`tasks.md` T010/T021 | 旧来源语义的消费者集合描述漂移：需求/研究/计划点名单一消费者或单文件，实测还有共享常量第二定义点与术语表活指针（任务已覆盖并披露） | 把三处描述改为「消费者依赖链（shared 常量 + checker）」或由 requirements 吸收 |
| I-04 | Inconsistency | none | LOW | `tasks.md` T047、§Notes | 计数陈述漂移：T047 写「四个 executed inspections / 四个 disclaimed scenarios」，quickstart 实为 3 executed / 5 disclaimed（S-8 混合）；§Notes 写「四个验证行」却列出 5 行 | 改为程序派生或逐处更正 |
| I-05 | Inconsistency | none | LOW | `requirements.md` §Shared Strings、FR-002 | STR-003/STR-004 的 `Consumed by` 未列 FR-002，而 FR-002 正文引用了它们 | 在 `Consumed by` 补列 FR-002 |
| I-06 | Inconsistency | none | LOW | `requirements.md` FR-010、RS-008；`contracts/human-facing-response.contract.md` C-312 | 派发强度表述不一致：FR-010「MUST NOT 派发**新的**执行体」vs RS-008/C-312「**零**派发」 | 统一为「零派发（既有执行体也不派发）」 |
| I-07 | Inconsistency | none | LOW | `feature-ref.md` §7 B1/B2；`research.md` D-010 | 批次归属重复计数：B1 声称 31 条命令文档面向行，B2 又声称 humanize 文档行；31 份全集被双重归属（任务实际按 30+1 拆分） | B1 改为 30，或注明 humanize 行归 B2 |
| I-08 | Inconsistency | none | LOW | `test-evidence/checklist-stage-2026-11-28.md` §Detector A vs `checklists/surface-interface-2026-11-28.md` | Detector A 19 行的 Checklist landing 列有 **12 行引用错误 CHK**（例：A2→CHK028 应为 CHK029；A5→CHK032 应为 CHK033；A14→CHK025 应为 CHK027）；清单文件本身正确 | 按清单实际编号重算 landing 列 |
| A-01 | Ambiguity | none | LOW | `requirements.md` §Overview vs FR-011 | Overview 写死「31+ / 60+」时点读数且未标日期，与 FR-011「数量由程序派生、不得写死时点数字」不一致 | 改为运行时派生表述或标注 dated reading |
| F-01 | Feature linkage | none | LOW | `.specify/features.md` 行 113；`features/113-…md` Latest Review(plan) vs `test-evidence/plan-stage-2026-11-28.md` | plan 阶段 pre-analyze advisory 记为 41，实际证据为 48（state spine 与 plan-stage 记录均 48） | 更正为 48，或注明 41 为中途读数 |

## 4. HIGH 验证结果（独立只读验证波）

**载具与完整性**：`.specify/skills/internal/create-team/scripts/dispatch.sh` 只读进程，每个发现一个进程、互不可见。首轮启动因我的 shell 组合缺陷只跑起 c01（`&&` 链绑定到首个 `&`），c02/c03 立即以并行脚本补齐；三者的新鲜上下文与相互隔离不受影响。三名验证器均 `exit=0`；写面检查（`git status`）前后不变。

**指标**：发送 3 · `confirm` 3 · `downgrade` 0 · `reject` 0 → **降级率 0%**（被验证集非本会话自写，此读数主要说明检测未过度定级）。

**C-01 — confirm（HIGH 维持）**
> **evidence_supported**:
> - Contract `surface-interface-checker.contract.md:13` defines C-203 as the closed set of eight finding kinds, and its traceability row `:28` pins C-203 to `test_surface_interface_check.py::test_finding_kinds_closed`.
> - `tasks.md:106` copies that pin into the Clause Coverage & Green Partition table with green point **T014**; `tasks.md:211` (T014) indeed carries `[green: contracts/surface-interface-checker.contract.md#C-203]` — a run/record instruction, not an authoring one.
> - `tasks.md:50` and `:88` make this structural: authoring rows do not carry `[green:]`, and verification rows reference the test file as a **read-only target**. T014 therefore cannot create the test by the file's own rules.
> - `tasks.md:202` (T005) is the only row authoring `tests/unit/test_surface_interface_check.py`. Its explicit list contains 14 test names and omits `test_finding_kinds_closed` — exactly one omission.
> - Repo-wide literal search: `test_finding_kinds_closed` occurs **only** at contract line 28 and `tasks.md:106` (both tables). No task row names it, and no test source contains it.
> - Completion impact: DoD-3 (`tasks.md:19`) requires all 62 clauses to turn green at their green-point row and GATE-3 (`tasks.md:31`) requires the partition to hold; as written C-203's designated evidence cannot be produced. HIGH is proportionate: a machine-decidable closed-set clause (FR-004, FR-018) loses its sole planned pinning test.
>
> **evidence_not_supported**:
> - "T014 cannot turn C-203 green" is an inference from the tasks-file rules (lines 50/88), not an observed execution: nothing is implemented, so no run record exists showing the test missing or failing at T014.
> - No artifact establishes whether other planned tests would incidentally cover the closed-set property; the claim does not assert such coverage — severity rests on the named pinning test being the designated evidence.
> - The claim does not address how the omission arose or whether any gate detects it; GATE-1/GATE-3 measure partition completeness and path agreement, not authoring-list completeness.

**C-02 — confirm（HIGH 维持）**
> **evidence_supported**:
> - `machine-facing-contract.contract.md:19` defines C-409 (documentation of internal surfaces MUST state machine-facing nature and human entry/`none`; FR-015). Its traceability row at `:34` names `test_surface_interface_declarations.py::test_internal_docs_presentation`; `tasks.md:134` assigns green point T049; `tasks.md:317` shows T049 carrying `[green: …#C-409]`.
> - **No authoring row exists.** `tasks.md:263` (T027) authors 7 named tests; `tasks.md:286` (T034) authors exactly 3 named tests; `tasks.md:307` (T039) authors only `test_docs_projection_drift`, scoped to command docs — none contains `test_internal_docs_presentation`.
> - The name appears only as a claim (contract `:34`, `tasks.md:134`); the test file does not exist.
> - The file's own rules make the chain broken as written (`tasks.md:50`, `:88`): a green claim presupposes an authoring row, which C-409 lacks. This claim backs DoD-3, GATE-3/GATE-6.
> - C-409 is an isolated break: every other declaration-file pin traces to an explicit authoring list.
> - Mechanical validation does not cover this: validate-tasks enumerates only green-dangling, green-cross-phase, green-clause-collision and green-path-divergence.
>
> **evidence_not_supported**:
> - T049's prose does not name the test; the mapping comes from the two tables, not T049's wording.
> - "Cannot turn green" is a plan-level conclusion, not an observed execution; an implementer could add the test ad hoc, but that bypasses the declared red-first authoring rows.
> - Intent is unobservable: whether the contract owner meant `test_docs_projection_drift` to also discharge C-409 cannot be established; the artifacts indicate otherwise.
> - Severity grading itself is a rubric judgment, not a machine fact.

**C-03 — confirm（HIGH 维持）**（验证器附带两条 `ANOMALY:`，已分别吸收为 I-04 与 I-08）
> **evidence_supported**:
> - SC-002 is a `final`-path criterion measured by “检查器 + 抽样验收” (`requirements.md:172`); its only source is `requirements.md:181` — no sample size, selection rule, or operational judgement rule is given. The zero target exists; the sampling protocol does not.
> - The mechanical limb is declaration-level, not runtime: C-305's pin is `test_no_bare_usage_default`; the guard duty reads the checker's inventory and declaration blocks; the planned checker's closed finding set contains no default-output kind.
> - No task performs or records a sampled runtime no-arg run over the external surfaces: T045's complete batch-evidence obligation list has no sampling step; T046/T049 close on checker zero-findings + guards + one smoke record; DoD-5/7 and GATE-4 require only `pass` + smoke.
> - `feature-ref.md:71` claims “sampled no-arg runs in the batch evidence” while T045 contains no such step — the promised evidence has no owning task.
> - Runtime external-surface evidence is humanize-only (S-4/S-5; fixtures in T031/T033) — 1 of 51 external surfaces, not a sample.
> - The generic smoke record cannot supply the missing definition (one smoke command per feature over the main flow).
>
> **evidence_not_supported**:
> - “The only runtime humanize runs are S-4/S-5” is slightly absolute: T031/T033 also exercise humanize through fixtures; this does not weaken the finding — all evidence remains humanize-only.
> - “The mechanical half is declaration-level” is an inference about planned tests, not observed behavior (tests unwritten).
> - “Not defined anywhere” is a universal negative; verified across the cited artifacts and the framework/shared/templates/docs/skills/scripts trees, but not provable over every file.
> - SC-002 does state the high-level pass target; what is absent is the operational sampling/judgement protocol.

**Unvalidated Findings 附录**：无（MEDIUM/LOW 按规则跳过验证；未被 reject 的行）。

## 5. 覆盖摘要

| 维度 | 总数 | 覆盖 | 备注 |
|------|------|------|------|
| FR | 18 | 18 / 18（100%） | 每条 FR 至少一个带标签的实现行；单行依赖抽样（FR-006、FR-013 经 T028；FR-017 经 T006/T024）已逐条核对正文 |
| SC | 6 | 6 / 6 映射 | SC-002（final）的抽样腿无承接 → C-03 |
| 契约条款 | 62 | 62 认领 / **60 编写可得** | C-203、C-409 的 pinning 测试无编写行 → C-01/C-02 |
| 任务 | 49 | 44 FR 标签行 + 5 验证行 | 验证行（T014/T015/T033/T038/T049）以 `[green:]` 映射条款，非未映射 |
| 检查清单 | 39 | 6 成立 / 33 开放（全部处置） | 见 §9；`checklists/requirements.md` 无未勾选项 |

## 6. Feature Linkage 摘要

| 字段 | 值 |
|------|-----|
| Feature | 113 Surface Interface Classification（表面接口分类） |
| 索引行 | `.specify/features.md:122`，Status `Planned`，Last Updated 2026-11-28（plan/tasks/checklist 均记录） |
| 详情文件 | `.specify/features/113-surface-interface-classification.md`；Latest Review 含 clarify/plan/tasks/checklist 四条，Status `Planned` |
| 绑定一致性 | requirements 的 Feature ID / Name / Spec Path 与索引、详情一致 |
| 阶段记录职责 | 实际到达的最新阶段 = checklist；两个载体均已记录（feature-integration § Core Protocol steps 2–3） |
| 置信度 | 高；一处计数失真（F-01） |

## 7. 宪法一致性

- 实读 23 条原则（I…XXIII）；plan 的 Constitution Check 23 行全 Pass，无 Fail/Partial；**无 CRITICAL 发现**。
- **Principle IV（Test-First，NON-NEGOTIABLE）**：红先顺序成立（测试行先于实现行）；C-01/C-02 使两条契约条款的唯一计划 pinning test 失去编写归属——这是验证证据链缺口，不是 MUST 违反，按 HIGH 报告。
- **Principle VII（Workflow Gates）**：状态上限 `Planned`、无回退；延期归 `tasks.md` 所有。Pass。
- **Principle XIV（One Source of Truth）**：所有者页为唯一权威，设计投影自述为投影，无第二份分类数据文件。I-02/I-05 为投影缺口，非所有者违反。Pass。
- **Principle XXI（Script Interface Contract）**：新检查器 `-h/--help/--version` 经共享守卫、只读、拒绝未声明选项。Pass。

## 8. 未映射任务

无。T014、T015、T033、T038、T049 为验证行（不带 FR 标签），以 `[green:]` 认领契约条款，属正常结构。

## 9. 检查清单问责（H 关卡）

`checklists/surface-interface-2026-11-28.md`：39 项，6 成立、33 开放；`checklists/requirements.md`：全勾选，无 open 项。
**计数：unchecked = 33，unraised = 0，undispositioned = 0**（以下 33 行逐项处置；7 个 `[Gap]` 项：CHK002/003/004/006/007/012/016 均在内）。

```
CHK002 disposition: covered-by contracts/surface-classification.contract.md#C-111 + contracts/rollout-zero-regression.contract.md#C-604
CHK003 disposition: covered-by contracts/surface-interface-checker.contract.md#C-203
CHK004 disposition: covered-by contracts/surface-interface-checker.contract.md#C-204
CHK005 disposition: covered-by data-model.md §2 E-2 + contracts/surface-interface-checker.contract.md#C-205
CHK006 disposition: covered-by contracts/machine-facing-contract.contract.md#C-404
CHK007 disposition: raised-as-finding U-01
CHK008 disposition: raised-as-finding C-04
CHK009 disposition: covered-by contracts/rollout-zero-regression.contract.md#C-601
CHK010 disposition: covered-by contracts/marker-migration.contract.md#C-503 + #C-506
CHK011 disposition: raised-as-finding I-02
CHK012 disposition: covered-by contracts/human-facing-response.contract.md#C-307 + contracts/rollout-zero-regression.contract.md#C-604
CHK014 disposition: covered-by plan.md § Plan Assumptions PA6 + research.md M-003
CHK015 disposition: covered-by contracts/rollout-zero-regression.contract.md#C-604
CHK016 disposition: covered-by contracts/machine-facing-contract.contract.md#C-407
CHK017 disposition: covered-by contracts/human-facing-response.contract.md#C-301 + #C-310
CHK018 disposition: covered-by contracts/human-facing-response.contract.md#C-301 + #C-302
CHK019 disposition: covered-by contracts/human-facing-response.contract.md#C-303 + data-model.md §2 E-11
CHK020 disposition: raised-as-finding C-03
CHK021 disposition: covered-by contracts/machine-facing-contract.contract.md#C-402
CHK023 disposition: raised-as-finding U-02
CHK024 disposition: covered-by contracts/human-facing-response.contract.md#C-311 + #C-312
CHK026 disposition: covered-by contracts/surface-classification.contract.md#C-109 + #C-110 + #C-111 + #C-112 + contracts/human-facing-response.contract.md#C-309
CHK027 disposition: raised-as-finding I-05
CHK029 disposition: raised-as-finding C-03
CHK030 disposition: covered-by contracts/machine-facing-contract.contract.md#C-401 + #C-409
CHK031 disposition: covered-by tests/contract/test_surface_interface_contract.py::test_vocabulary_closed_and_equivalence_once + tasks.md T017/T022
CHK032 disposition: covered-by tasks.md T002 + T044
CHK033 disposition: covered-by research.md M-021/EP-006 + tests/contract/test_migration_distribution.py + flow-class 94-unit ledger
CHK034 disposition: covered-by contracts/surface-interface-checker.contract.md#C-204 + data-model.md §2 E-10
CHK035 disposition: covered-by requirements.md FR-012 + contracts/machine-facing-contract.contract.md#C-408
CHK036 disposition: raised-as-finding A-01
CHK038 disposition: raised-as-finding I-03
CHK039 disposition: covered-by plan.md § Execution Premises EP-001…EP-011
```

判定说明：CHK005、CHK021、CHK035、CHK026 在清单阶段被列为“设计宽化/未授权”，本轮判定为设计在需求地板之上的合法收口或已有契约承载（`unclassified` 仅为视图字面量、四字段契约是加强而非冲突、双用途表面的程序路径由既有文档保留、五条无 SC 的 FR 均有具名契约测试与任务行）。CHK033 的“无独立 oracle”不成立：`test_migration_distribution.py`（33/61）与 flow-class 账本（94）构成独立旁证。

## 10. 系统性观察（不抬高单行严重级）

1. **验证声明完整性**：绿点表与追溯表是“断言”而非证据。所有机械门都绿，却有两处 pinning test 无编写行（C-01/C-02）、一条 final SC 的抽样腿无主（C-03）。`validate-tasks.py` 的四项 green 检查只验分区结构，不验“命名的测试是否被编写”。
2. **设计宽化而需求未改**：`unclassified` 字面量、`human_entry: none`、四字段契约、声明块、完成判据等均由设计新增并自洽，但需求原文未回写（U-01、I-02 及 CHK005/007/012/021 一族）。设计多数是正确取舍，风险是“双权威”长期漂移。
3. **记录计数卫生**：41 vs 48、4/4 vs 3/5、“四个验证行”列五行、Detector A landing 12/19 行错位——均为手写计数在编辑后未重算。建议此类计数改为程序派生。
4. **检查清单问责健康**：33 个开放项全部获得处置，7 个 `[Gap]` 项无一遗漏；问题集中在需求文本层，而非检查流程。

## 11. 指标

- Total Reqs：18 FR + 6 SC + 4 STR；Tasks：49；契约条款：62。
- Coverage：FR 100%（18/18）；SC 映射 100%（6/6）；**条款编写可得 96.8%（60/62）**；检查清单处置 100%（33/33）。
- Feature Linkage：高置信；1 处元数据失真（F-01）。
- 计数：Critical 0；High 3；Medium 5；Low 8；Duplication 0；Inconsistency 8；Ambiguity 1；Underspecification 2；Coverage gap 4；Feature 1。
- 验证：发送 3 / confirm 3 / downgrade 0 / reject 0（降级率 0%）。

## 12. 复检增量（Rerun delta）

本特性**首次** analyze，无前次报告：Resolved / New / carried-over 三段均为 N/A。

## 13. 结论与下一步

**结论：当前制品集尚不可直接进入 `/speckit.implement`**——3 项 HIGH 未关闭前，“可实施”的声明不成立（先清 backlog ≠ 本轮干净）。

- **必须先修（HIGH）**：C-01、C-02（各把一个测试名补进编写行）、C-03（定义抽样协议并落执行行，或修订 SC-002 的度量源）。
- **建议在实施前裁定（MEDIUM）**：U-01、U-02、I-01、I-02、C-04——多数是需求回写或一句设计更正。
- **可随实施处理（LOW）**：I-03…I-08、A-01、F-01（记录/措辞修正，不改变执行顺序）。

需要我为 Top 3（C-01/C-02/C-03）出具具体修复文本吗？我不会自动应用——修复属于 `/speckit.requirements` / `/speckit.plan` / `/speckit.tasks` 的职责。

## 14. Wrap-up 记账（只读变体唯一写面）

- Run Determination：`.specify/session/20261128T024345Z-run-determination-speckit-analyze-r20261128t024345z-113-anal.md`（token not_evaluated / elapsed not_comparable / artifact not_evaluated / satisfaction pending；trigger_feedback=false）。
- Exec Quant：`.specify/exec-quant/records/20261128T024349106943Z-25103ec7.json`。
- Feedback：`.specify/feedback/20261128T024359Z-speckit-analyze.md`（feature 113 已绑定；should_prompt=true，但路由位=false，按组合规则不产生提示）。
- 未提交、未 push；工作树仅新增上述 3 份记账文件（本轮授权写面）。

ANALYZE-DONE