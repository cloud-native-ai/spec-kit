# Feature Detail: Speckit 框架可视化（Speckit Framework Visualization）

**Feature ID**: 088
**Name**: Speckit 框架可视化（Speckit Framework Visualization）
**Description**: 把「用户随时掌握当前正在进行的任务」提升为框架的基础特性：新增汇报义务的唯一 owner 文档（周期与覆盖语义、范围谓词、reporter 席位义务、主从汇报义务、停滞阈值判定、当前态摘要契约），发布 reporter 的 agent Template，为 team 创建的 roster 加入 reporter 席位义务并接受显式记录的原因，要求主从／监视结构（含 `skills/external/coaching-skills`）按周期汇报每个子流程状态并在显著状态变化时越周期上报，提供有界「当前态摘要」入口与确定性守卫。缺省 30 秒为**长跑档**，与既有交互档并存且同一运行内不竞争；零新增调度器、守护进程、存储、注册表、状态脊或事件总线。**第二轮修订追加效率维度**：状态行与摘要按单元携带效率信息（耗时／token／调用次数，各带 provenance，缺测记 `not_evaluated`），数据源是既有 `.specify/memory/exec-quant` 存储、本特性只读消费（schema 与写入口径仍归该引擎与其声明）；并新增 `/speckit.measure` 只读确定性命令，按窗口与单元选择分析与汇总该存储（逐单元记录数／耗时／token／调用次数／声明分布统计 + 按原因分类的排除计数）。
**Status**: Completed
**Created**: 2026-11-06
**Last Updated**: 2026-11-22（**plan 修订，`Draft → Planned`** —— 第二轮范围追加的效率维度与 `/speckit.measure` 已落到 plan-owned 设计产物：`plan.md` 新增 S1（效率元素投影/来源/降级）、S2（measure CLI/读取/聚合/退出码）、T-003 承重决策、D13/D14、EP-011…EP-014；Constitution Check 仍 19 行、零 Fail/零 Partial（XIV/IX/XI 三行在修订后重测）；交付面由 28 条增至 40 条（measure 模板 + 四工具副本 + `scripts/python/measure.py` + 镜像 + 三个新测试文件 + 既有 `status-digest.py` 有界编辑）；`data-model.md` 增至 E1–E9 / INV-01…INV-17；`contracts/` 增至 8 文件 72 条款（新增 `measure-report.contract.md` C-53…C-62、`efficiency-element.contract.md` C-63…C-71、`status-digest.contract.md` C-72，既有 C-01…C-52 零重编号）；`quickstart.md` 场景 A–H 增至 A–M（I、M 实测）；`research.md` 增至 RO-01…RO-19（RO-16…RO-19 为 exec-quant 记录面、窗口分区与只读性的实测）。门禁读数：`pre-analyze-check.py --stage plan --repo .` decision=pass（errors=0 / advisories=57 / fr=29 / sc=14）、`validate-decision-tensions.py` status=ok（3 records / 0 error / 0 warning）、`decomposition-check.py --mode plan` decision=proceed（fr_count=29，ceiling 60）、`sync-mirrors.py --check` 六对 ok（`EXIT=0`）、`regen-command-copies.py --check` `OK`；证据 `test-evidence/plan-revision-2026-11-06.txt`。**未宣称 `Implemented`**；implement/review 阶段记录的 `Blocked` 与其 SC-001／SC-002 `partial` 原样保留，待后续 closure 复核。)

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 088（Speckit 框架可视化（Speckit Framework Visualization））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 088（Speckit 框架可视化（Speckit Framework Visualization））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。
**Last Updated (previous)**: 2026-11-06（requirements 修订，用户授权范围追加：**`Blocked → Draft`**。新增两个能力点 —— **S1 效率可视化**（可视化信息中体现效率，各步骤执行时间等，数据源 `.specify/memory/exec-quant`，只读消费）与 **S2 `/speckit.measure`**（专门分析与汇总该存储的只读命令）—— 落为 FR-023…FR-029 与 SC-011…SC-014；既有 FR-001…FR-022、SC-001…SC-010 语义零改动，只做追加。假设增至 A1–A21，`## Out of Scope` 增至十九条，运行时栈增至七行（新增 RS-006 exec-quant 存储只读来源、RS-007 `/speckit.measure` 入口）。**原 `Blocked` 的 SC-001／SC-002 `partial` 判定原样保留**（记录在下方既有条目与 `verification.md` 中），本轮既不解除也不重判，待后续 closure 复核；**未宣称 `Implemented`**。读数：`validate-requirements.py` `status: ok` / 0 error / 0 warning（805 行、43 定义行）；`pre-analyze-check.py --stage requirements` `decision=fail errors=6 advisories=3`，六条 error 全为 `count-claim`（`plan.md`、`feature-ref.md` 与本清单中本就被本轮取代的 `22 FR`／`10 SC` 派生计数），三条 advisory 为既有 `missing-path` 行及其投影 —— 均属上游派生计数滞后，本轮按提交范围约束未改写，读数落 `test-evidence/requirements-revision-2026-11-06.txt`）
**Last Updated (previous)**: 2026-11-06（implement 阶段：**`Planned → Blocked`**。50/50 任务行关闭、smoke 记录通过，但闭合裁决 `closure-acceptance-check.py --spec-dir .specify/specs/088-speckit-visualization --feature-registry .specify/memory/features.md` 返回 `verdict: block` / `EXIT=1`：四条合取完成条件中 `no_open_rows`、`status_row_per_criterion`、`smoke_record_pass` 三项成立，`every_final_path_pass` 不成立 —— `final_path: pass=5 blocked=0 deferred=0 partial=2 fail=0 unknown=0 total=7`，reason 恰为 `final-path-not-pass: SC-001` 与 `SC-002`。两条均为 `partial`：SC-001 的捕获是 4 s 夹具运行（判据要求 >90 s 的 team 运行）；SC-002 的义务 population 在本树内为空（`test-evidence/roster-baseline.txt` 记 13 条全部 outside-the-population），population 半边只能以夹具测定；两者的 ladder 五字段与 unblock 写在 `verification.md`。SC-009 记 `blocked`（本特性无任何行产出真实多分钟 dogfood 运行），属 `supporting` 路径、不构成上述两条阻断理由之一。**未宣称 `Implemented`**。读数：`test-evidence/cl-01-closure.txt` § 6、`verification.md`、`test-evidence/success-criteria.txt`、`test-evidence/smoke.txt`、`test-evidence/us4-guard-verdict.txt` § 5）
**Last Updated (previous)**: 2026-11-06（tasks 阶段：Planned 维持不变。落盘 `tasks.md`（50 行，T001–T046 + T051–T054；七个阶段 Setup 5 / Foundational 5 / US1 11 / US2 10 / US3 5 / US4 7 / Polish 8）+ `coverage-baseline.txt`（`account-clause-coverage.py --freeze`）；`validate-tasks.py` 0 error / 11 warning（全为已裁决的 `green-cross-phase` 与 `green-path-divergence`）、`pre-analyze-check.py --stage tasks` decision=pass（0 error / 0 advisory / fr=22 / sc=10 / tasks=50）；checklist 阶段落盘 `checklists/framework-visualization-2026-11-06.md` 60 条与 `checklist-selfcheck.json`；analyze 首轮报告 `test-evidence/analyze-report-2026-11-06.md` 的 tasks 归属 findings 已按有界修复回写，读数见 `test-evidence/tasks-repair-analyze-loop1.txt`）

**2026-11-06（review 阶段，`/speckit.review` 首轮）**：四段评审 + 验收现实检查完成，状态维持 **`Blocked`**（`Blocked → Ready for Review` 为非法跃迁，且四条合取条件中的第四条本轮不成立，故不翻转、不降级）。报告 `.specify/specs/088-speckit-visualization/review.md`，代码段记录 `.specify/specs/088-speckit-visualization/code-review.md`（base `24cb4edc` → head `0df6f6c6`，`base_source=feature-first-commit`，`renderer: text`，覆盖收据 `changed_files=166 judged_files=166 skipped_files=0 gap_files=0`）。

- **过程段**（`review-sdd-process`）：verdict `fail` —— P0=0 / P1=4 / P2=6；分类 Template 1 / Command Prompt 1 / Automation 3 / Workflow 4 / Documentation 1。P1 为 F1（逐工具 agent 渲染器把 fast-fail 子句区间原样写出、不走 `rewrite_paths`）、F2（`status-digest.py` RO-04 用 `_read_text` 读调用方路径，仓外 roster 一律读作不可读，正好咬住 SC-002 自身的解除路径）、F3（闭合检查未接入改动套件的回归 diff，本特性可在带一条未记录新红的情况下走到 `Blocked`）、F4（索引行不携带机器可读 reason code）。
- **产物段**（`review-feature-quality` 段 A）：verdict `fail` —— 期望集由阶段规则与 `plan.md` § Project Structure 取并集得 7 个成员，实达 7/7，缺失 `none`；四个 finding，P1 为 `tasks.md:21` 的 DoD-5「void，非未达」与本 delta 新增红并存，即被证伪。
- **实现段**（段 B）：verdict `fail` —— smoke `python3 -m pytest -q tests/unit/test_status_digest.py tests/contract/test_coaching_dispatch_contract.py` exit 0，证据 `test-evidence/review-smoke/smoke-run.txt`；但定向跑编辑套件得 `tests/contract/test_fast_fail_discipline.py::test_i11` 为本 delta 引入的新红（`56f3f881` 处绿、HEAD 处红），继承红 `test_g9` 已分离记录。
- **代码段**（`code-review`）：verdict `blocked`（triage `run`）—— `report --summary` 读数 `blocking 0 / important 3 / suggestion 3 / nitpick 1 / question 0 / praise 1`，`gate=allow`；三条 `important` 均已在 `review.md` § 2.1 逐条作答（同意 3／不同意 0）。未提交的工作区改动已在两处载体披露、不据其下任何 pass 结论。
- **验收现实检查**（非第五段）：`closure-acceptance-check.py --spec-dir .specify/specs/088-speckit-visualization --json` 本轮复核仍为 `verdict=block`，逐字抄录 `final_path: pass=5 · blocked=0 · deferred=0 · partial=2 · fail=0 · unknown=0 · total=7`，reason 为 `final-path-not-pass: SC-001` 与 `final-path-not-pass: SC-002`；与宣称 `Blocked` 比对为 `agree`，未触发 `F-ACCEPTANCE`。

**SC-001／SC-002 裁决**：两条维持 `partial`，**不改判 pass**。SC-001 的捕获是 4 s 夹具运行而判据要求 >90 s 的 team 运行 —— 分母是运行时长这一运行时事件，夹具不能充数；SC-002 的义务 population 在本树内为空（13 条全部 outside-the-population），population 半边只能以夹具测定。最小解除路径：SC-001 需一次 >90 s 的真实 team 运行捕获取证（命令与输出落 `test-evidence/`，走 `verification-log` 槽位）；SC-002 需至少一个经 team 创建入口创建／修改的 roster 后复跑 `validate-roster.py`，而该路径当前被 F2 阻塞 —— 故 REC-A2 是 SC-002 的**前置**而非并列项。

**本轮无 PLAN-EDIT**：评审未修改任何 plan-owned 文件。修复建议 REC-A1／REC-A2／REC-W1…W4／REC-T1／REC-T2／REC-D1 已按 Handoffs 义务在同趟登记 `.specify/memory/register.md`，供驱动路由；本轮不就地修平任何 P0／P1。

## Overview

框架已合入大量并发与异步流程：team 并行派发、外部子代理、阶段执行器、嵌套 SDD 运行、主从监视结构。并发度越大，用户在长跑中越难知道「现在到底在做什么」——会话可能几十分钟没有任何输出，而这段沉默与卡死、跑飞、等待输入完全无法区分。

现状的缺口不是「没有记录」，而是**没有节奏、也没有确定的可见面**：磁盘上已有运行记录与逐条状态文件，外部派发已有 `.live.log` 三元组，进展汇报纪律也已存在——但它以 15 分钟的交互档为缺省，且没有规定「team 必须有一个人负责汇报」「主从结构的主流程必须汇报子流程」这两件事。

本 Feature 把现状可见性变成**框架级义务**，复用既有 owner 而不再造一层：Progress Reporting 继续拥有节奏纪律与四要素内容下限；Subagent Definitions 的 External Dispatch Visibility Contract 继续拥有可见载体；team 存储、agent Template 存储与 line registry 继续拥有被汇报的状态。新增的只有一份 owner 文档、一个 reporter Template、roster 上的一个席位义务、主从结构的一项汇报义务、一个有界摘要入口与一个确定性守卫。

## Latest Review

2026-11-22 implementation audit: reporter Template, roster seat guards, bounded status digest, efficiency elements, and read-only `/speckit.measure` are delivered. The parent Feature is `Completed` from the 2026-11-07 closure acceptance (final_path 10/10); earlier “not yet reviewed” and “current Draft” text is historical. Slice 102 is now `Ready for Review` after its 2026-11-16 review, while the parent remains Completed.

Historical requirements review — 18 FR / 10 SC，运行时栈 5 行，无澄清标记；clarify 阶段完成 Feature 绑定与 5 条闭环裁决，FR 增至 22 条，假设增至 15 条。**2026-11-06 requirements 修订（第二轮，用户授权范围追加）**：新增 7 FR（FR-023…FR-029）与 4 SC（SC-011…SC-014），共 29 FR / 14 SC；新增两个用户故事（US5 效率可视化 P2、US6 measure 分析 P2）与九条边界例；假设增至 21 条（新增 A16–A21），`## Out of Scope` 增至十九条，运行时栈增至 7 行（RS-006／RS-007），`## Boundary and Ownership` 增补五行既有 owner 关系（exec-quant schema／存储布局／记录回收／测量纪律／摘要优先）。本轮不删除、不改写既有条款语义。plan 阶段原有产物（`plan.md`（19 条宪法原则全 Pass，Decision Tensions T-001／T-002，Execution Premises EP-001…EP-010 全 verified（EP-010 = 「无 docker/hugo 套件可 deselect」，round-1 为消解 GATE-1 占位新增，2026-11-06 补记），Inherited Blockers 依赖集 none）、`research.md`（RO-01…RO-15 实测读数，未知裁定 U-1…U-5）、`data-model.md`（E1–E7 + INV-01…INV-12）、`contracts/` ×6 共 52 条款（C-01…C-52，六族前缀 RO／RS／SR／MV／DG／OM）、`quickstart.md`（场景 A–H，E 与 G 带实测输出）、`feature-ref.md`（28 行交付路径名册 + FR→工件映射 + Consuming/Consumed Owners））尚未随新增条款重做。

**2026-11-06（tasks 阶段）**：任务拆解完成 —— `tasks.md` 50 行（T001–T046 + T051–T054），七阶段按用户故事分组（Setup 5 / Foundational 5 / US1 11 / US2 10 / US3 5 / US4 7 / Polish 8）；本阶段同时落盘 `coverage-baseline.txt`（冻结语料豁免名册，使覆盖核算从 `baseline-missing` 转为可比对）；门禁读数 `validate-tasks.py` 0 error / 11 warning（`green-cross-phase` 与 `green-path-divergence` 两类已在 `tasks.md` § WARNING ADJUDICATION 逐类裁决）、`pre-analyze-check.py --stage tasks` decision=pass（errors=0 / advisories=0）。

**2026-11-06（checklist 阶段）**：落盘 `checklists/framework-visualization-2026-11-06.md`（60 条，覆盖需求质量维度）与 `test-evidence/checklist-selfcheck.json`；本阶段不改状态。

**2026-11-06（analyze 首轮）**：`test-evidence/analyze-report-2026-11-06.md` 给出 22 条 findings；按归属阶段分派后，由 requirements／plan／tasks 三阶段分别做有界修复，tasks 侧的回写与读数记在 `test-evidence/tasks-repair-analyze-loop1.txt`。状态仍为 `Planned`：状态跃迁归 `/speckit.implement`，本阶段不得代行。

## Key Changes

1. **汇报义务 owner 单点化**：新增 `shared/guidelines/reporting-obligations.md`（框架源 + `.specify` 镜像），承载范围谓词、reporter 席位义务、主从汇报义务、停滞判定引用与当前态摘要契约；`shared/guidelines/progress-reporting.md` 保留其既有条款的所有权，新文档以节锚点引用，不复述。
2. **双档周期与唯一缺省值**：长跑档缺省 30 秒，交互档沿用既有 progress-reporting 缺省；两档由「本次运行是否存在活的汇报接收方（reporter 席位或主从结构主流程）」这一条声明性条件选择，同一运行内不竞争。
3. **reporter 的 agent Template**：发布在框架 agent Template 源目录（`agents/`，`specify init` 安装到 `.specify/agents/templates/`），能力面足以读状态、写自身流工件，不含派发／授权／重试／终止权。
4. **roster 的 reporter 席位义务**：team 创建入口必须带一个绑定该 Template 的 reporter 席位并声明其领地；校验把缺席位报为具名缺陷，接受显式记录的原因；全部 lane 由当前会话执行且预计在一个周期内结束时，允许运行期省略但必须记录原因。
5. **主从汇报义务与 `coaching-skills` 修订**：主从结构按周期汇报每个被派发子流程的身份／状态／最后活动龄期，按既有阈值表区分「慢」与「停滞」，显著状态变化越周期上报；`skills/external/coaching-skills` 的 `## Dispatch Payload` 闭集必须增补汇报字段（保持闭集不变量，不做「任意字段」放宽）。
6. **当前态摘要入口 + 确定性守卫**：一个 `speckit.*` 瘦命令 + 一个确定性脚本，共用同一读状态路径；摘要按声明的上限截断并报出省略条数、对陈旧条目显示龄期、无运行时报「无正在运行」并以声明退出码退出。
7. **效率维度（第二轮修订）**：状态行与摘要对每个已列单元携带**一个**有界效率元素（单元标识 + 耗时，记录携带时加 token 与调用次数），每项按记录所载 provenance 标注，缺测显式渲染「未评估」而非 `0` 或省略；元素是既有行/摘要的内容，受既有条目上限约束，不新增行、不新增第三可见面（FR-023、A17）。
8. **exec-quant 只读消费（第二轮修订）**：效率维度与 measure 报告的唯一数据源是 `.specify/memory/exec-quant/`，经其既有引擎（`scripts/python/exec-quant.py` 的记录目录、遗留流兼容路径与 `shared/declarations/facts/quant-record-schema.yaml` 的 schema 声明）只读读取；不建第二存储、不改写／迁移／压缩记录、不新增采集器或计时钩子；存储缺失或为空时显式「无量化数据」降级（FR-024、FR-025、A16）。
9. **`/speckit.measure`（第二轮修订）**：一个 `speckit.*` 瘦命令 + 一个 stdlib-only、只读、确定性的分析引擎 + 四工具命令副本；按声明窗口与单元选择汇总逐单元记录数、耗时／token／调用次数及声明分布统计，并报出按原因分类的排除计数与实际使用的窗口；两次同输入运行输出逐字节一致；动作集与退出码集封闭（FR-026…FR-029、A18、A19、A20）。

## Implementation Notes

- **两顶帽子**：owner 文档、Template、席位义务与守卫须落在框架源（`shared/`、`agents/`、`skills/`、`scripts/`、`templates/`），并同步到本仓 `.specify/` 运行时镜像；只改 `.specify/` 不会到下游项目。
- **不新增机制**：无定时器、无守护进程、无第三方依赖、无新持久化存储、无第二注册表／状态脊／账本；节奏由运行中的流程在自身步骤之间执行，与既有 progress-reporting 的机制口径一致。
- **状态来源只读**：摘要与守卫的**机器可读来源**是 line registry（owner：`skills/external/sdd-loop-driver/scripts/line-registry.py`；条目按其引擎的解析顺序落在 `$SPECIFY_LINE_REGISTRY_DIR` → `$XDG_STATE_HOME/spec-kit/lines` → `~/.local/state/spec-kit/lines`）；`.specify/state/` 的状态脊仅供人读，不用于回填 registry 已携带的字段。不新建「流程状态注册表」。
- **载体记录不新增工件**：每条汇报的接收载体记在发出方**既有**的运行记录里（team run report / 派发记录 / 监视记录），不为汇报新造落盘工件。
- **停滞数值不复制**：数值阈值归既有 team pattern 的阈值表；owner 文档引用而不再定义一套。
- **执行类**：本线 `flow_class=execution`，验收以运行时可观察行为为准（到点无行、子流程从汇报中消失、摘要无界、席位缺失而守卫仍绿）。
- **效率元素的边界（第二轮修订）**：效率信息只落在本特性已拥有的两个面上（周期状态行、当前态摘要），作为每个已列单元的一个元素；不新增第三面、不新增测量专用周期。`not_evaluated` 必须显式，缺测不得填 `0` 或均值（与 run-determination 的「测量而非印象」同向）。
- **measure 不是 watcher（第二轮修订）**：`/speckit.measure` 调用即读、读毕即退，与摘要入口同形；它不轮询、不常驻、不导指标。既有引擎的 `list-records` 与 `aggregate` 语义不变，`aggregated/` 层仍属 feedback 的收包汇总通道，不被本特性挪用。
- **趋势是读取期比较（第二轮修订）**：趋势＝调用方选定的两个窗口在读取时比较，不落盘基线序列（落盘即第二存储），也不下「太慢」阈值裁决（阈值 owner 不属本特性）。

## Future Evolution Suggestions

- 若后续引入 web/dashboard 渲染面，应作为摘要入口的**消费者**接入，而非第二套状态源。
- 若更多技能实现自身的主从结构，可把「主从汇报义务」的接入点收敛为一个共享的派发载荷片段，避免逐技能重述字段。
- 停滞阈值若需按场景差异化，应在既有阈值表内扩展维度，而不是引入第二个阈值 owner。
- 效率若需按场景差异化（例如按模型／配置分组），应在既有权重的 `config_id` 快照维度上展开读取，而不是新增采集字段或第二份记录。
- 若 measure 的固定窗口选择成为常用动作，可考虑把常用窗口作为命令输入侧的命名预设（读取期映射，仍不落盘基线）。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/088-speckit-visualization.md
- Spec: `.specify/specs/088-speckit-visualization/requirements.md`

### Related Specifications

- `.specify/specs/088-speckit-visualization/requirements.md`（本 Feature 的首个规格）
- `.specify/specs/102-line-registry-registration/requirements.md`（2026-11-16 `/speckit.clarify` 绑定为 slice 行 102：向本 Feature owns 的 `reporting-obligations.md` § 九 追加「长任务必须登记 line」判据并交付 `line-run.sh` 载体与扫描器；父行状态不回退（仍 Completed），102 行以 Draft 登记）
- `.specify/specs/102-line-registry-registration/plan.md` (+ `research.md` / `data-model.md` / `contracts/` ×3 / `quickstart.md` / `feature-ref.md`) — 2026-11-16 `/speckit.plan` 产出的设计产物面：owner § 九 判据、`line-run.sh` 包装器契约（19 条款）、只读扫描器契约（17 条款）、四表面接线契约（16 条款）；Constitution Check 23/23 Pass（T-001/T-002 承重决策记录）、EP-001…EP-005 全 verified、Dependency set none、pre-analyze plan decision=pass（errors=0）；102 行 `Draft → Planned`，父行状态保持 `Completed`。
- `.specify/specs/102-line-registry-registration/tasks.md` — 2026-11-16 `/speckit.tasks` 的任务分解面：57 行（Setup 5 / US1 包装器 13 / US2 扫描器 9 / US3 owner+指针面 11 / US4 run-team 接线 8 / Polish 11），Tests Mode ON（宪法 Principle IV），`validate-tasks.py` 0 error / 0 warning、`decomposition-check --mode tasks` proceed（57 ≤ 160）、`pre-analyze-check --stage tasks` pass（errors=0）；本切片 Status 维持 Planned，父行保持 `Completed`。
- `.specify/specs/102-line-registry-registration/verification.md` — 2026-11-16 `/speckit.implement` 的实现与验证面（六包 T001–T057）：`scripts/bash/line-run.sh`（register → 执行 → close；fail-closed；A-24 双失败退出优先级）、`scripts/python/line-registration-scan.py`（A-21 单一有序谓词；四常量 owner；只读）、owner `reporting-obligations.md` § 九 + § 9.2、`templates/commands/status.md` 的 Single source 一句、`templates/instructions-template.md` 的指针 bullet（经 `/speckit.instructions` 落到 live 文件）、`skills/internal/run-team/SKILL.md` §5/§6/§7；四对镜像与四份 status 命令副本由既有生成器同步；五份新测试经唯一入口一次跑齐 153 passed / 0 failed（rc 0，5.49s），`comm -13` 对 241 名基线零新增；SC 9 条全有状态行（final 3/3 pass，SC-009 supporting `partial` 并附五段阶梯：4 路径归因 D-102-01，0 未解释）；closure verdict `accept`；本切片 `Planned → Implemented`，父行保持 `Completed`（证据：引用，as-of 2026-12-15，source: `test-evidence/polish-gates.txt`、`polish-targeted-suite.txt`、`polish-zero-machinery.txt`）。

- `.specify/specs/102-line-registry-registration/review.md` — 2026-11-16 `/speckit.review` 完成四段与 ARC，slice 102 `Implemented → Ready for Review`；父 Feature 088 保持 `Completed`，此前“Planned → Implemented”记录是上一阶段历史。

### Consuming / Consumed Owners

| 关系 | 文档 | 说明 |
|------|------|------|
| owns | `.specify/shared/guidelines/reporting-obligations.md`（规划期落地） | 汇报义务范围谓词、长跑档缺省周期、reporter 席位义务、主从汇报义务、停滞判定引用、当前态摘要契约 |
| consumes | `.specify/shared/guidelines/progress-reporting.md` | 节奏纪律、四要素内容下限、补报规则、非确认门、数字可溯源、派发载荷通道（以节锚点引用，不复述） |
| consumes | `.specify/shared/definitions/subagent-definitions.md` § External Dispatch Visibility Contract / § Three Execution Modes | 可见载体三元组、活性监视、三种执行模式 |
| consumes | `.specify/shared/definitions/agent-definitions.md` | Template / Instance / Execution 三层与 Template 存储位置 |
| consumes | `.specify/shared/guidelines/fast-fail.md` § 子代理派发注入 | 派发载荷注入通道（本条不变量不变） |
| consumes | `.specify/shared/guidelines/user-facing-comprehension.md` | 对外汇报行属受约束界面类 |
| amends | `skills/external/coaching-skills/SKILL.md` § Dispatch Payload | 闭集增补汇报字段（FR-019）；唯一被修改的既有 owner 文档 |
| consumes | `skills/internal/create-team/references/patterns.md` | 既有停滞阈值表（数值唯一定义处） |
| consumes | line registry（owner：`skills/external/sdd-loop-driver/scripts/line-registry.py`；`$SPECIFY_LINE_REGISTRY_DIR` → `$XDG_STATE_HOME/spec-kit/lines` → `~/.local/state/spec-kit/lines`） | 摘要与守卫的机器可读只读输入 |
| consumes | `.specify/state/`（状态脊） | 仅供人读；不作为摘要回填字段的来源 |
| consumes | `.specify/memory/exec-quant/`（owner：`scripts/python/exec-quant.py` 的 `storage_dir`／`records_dir`；schema owner：`shared/declarations/facts/quant-record-schema.yaml#/statement`） | 效率维度与 measure 报告的**唯一只读**数据源（FR-024、RS-006）；本特性不写、不建子目录、不迁移遗留流 |
| owns | `/speckit.measure` 入口（命令模板 + 确定性只读分析脚本 + 四工具副本） | 规划期落地；FR-026…FR-029、RS-007 |
| consumes | `scripts/python/record-retention.py` 与 `shared/declarations/facts/memory-retention-thresholds.yaml#/statement` | 记录回收／收据门不归本特性；measure 不做删除／迁移动作 |
| consumes | `.specify/shared/guidelines/single-run-evidence.md`「测量而非印象」与 exec-quant 记录的 provenance 纪律 | 效率元素与报告原样携带 provenance，缺测记 `not_evaluated` |

### Neighbouring Features (binding decision record)

| Candidate | Status | Scope | Why not bound |
|-----------|--------|-------|---------------|
| 070 驱动子代理的任务拆解与配合机制 | Implemented | 任务如何拆解、如何配对派发 | 主体是**分工**，不涉及向用户汇报现状 |
| 074 Goal/Team/Agent 与 SDD 开发流程统一 | Ready for Review | 层级与流程统一 | 主体是**层级治理**，不涉及可见性 |
| 085 SDD 临时 Goal/Team 与多 Agent 并发 | Ready for Review | 并发度与隔离 | 主体是「并行多少」，本 Feature 是「用户看见什么」 |
| 062/080 Humanize / Run Output | Implemented / Ready for Review | 收尾时把输出改写成人类友好报告 | 都是**收尾处一次性**改写，不是运行中的周期性节奏 |

## Status Tracking

- **Completed** (current): 2026-11-07 closure `accept`（final_path 10/10）；SC-001/SC-002 已解除，第二切片 SC-011…SC-014 pass，本地 master 快进合并，未 push。Slice 102 于 2026-11-16 进入 `Ready for Review`，父状态保持 Completed。
- **Draft** (historical):（2026-11-06，requirements 修订，用户授权范围追加）—— 由 `Blocked` 按本轮授权改记 `Draft`：requirements 阶段新增 S1 效率可视化与 S2 `/speckit.measure` 两个能力点（FR-023…FR-029 / SC-011…SC-014）。**变更理由**：用户在本轮明确追加了两个功能点，属范围扩展，须回到 requirements 阶段补齐条款；`Draft` 是 requirements 阶段所落的状态（A21）。**保留项**：原 `Blocked` 的 SC-001／SC-002 `partial` 判定与闭合裁决 `final-path-not-pass: SC-001`／`SC-002` 原样保留在下方条目与 `verification.md` 中，本轮既不解除也不重判，待后续 closure 复核。首次登记于 2026-11-06（`/speckit.clarify` Feature 绑定）；requirements 成形（29 FR / 14 SC）
- **Planned**: 已完成（2026-11-06）—— `/speckit.plan` 落 `Draft → Planned`（requirements 获批，`plan.md`／`data-model.md`／`contracts/`／`quickstart.md` 齐备且 Constitution Check 无未论证 Fail 行）；`/speckit.tasks` 与 `/speckit.checklist` 均**维持** Planned（二者都不拥有该跃迁）。**注**：本轮修订回到 requirements，plan 及下游产物尚未随新增 7 FR / 4 SC 重做
- **Blocked**: 曾于 2026-11-06（`/speckit.implement`）成立，**本轮按用户授权的范围追加改记 `Draft`**，判定事实本身保留：`tasks.md` 50/50 关闭（0 deferred），`verification.md` 覆盖全部 10 条 SC，smoke 记录 `smoke_exit_code=0` 且证据档非空；阻断原因为封闭原因集的 `final-path-not-pass: SC-001` 与 `final-path-not-pass: SC-002`（`closure-acceptance-check.py` 的 `verdict: block`，**不是**模型判断）。解除条件逐条写在两行的 `SC-001_unblock=` / `SC-002_unblock=`：SC-001 需一次 >90 s 的真实 team 运行捕获，SC-002 需至少一个经 team 创建入口创建／修改的 roster 再复跑 `validate-roster.py`。**该解除条件不因本轮修订而改变，也未因此失效**
- **Implemented**: 不成立 —— 上一轮四条合取条件中 `every_final_path_pass` 未满足；本轮新增 SC 后更不成立。本阶段**未宣称**该状态
- **Ready for Review**: 未进入（须先经 `Implemented`）

- 2026-11-06: 范围追加（效率信息 + `/speckit.measure`）实现、证据与 delta review 完成；closure verdict `block`（SC-001/SC-002 partial），状态如实 `Blocked`，不合并。

- 2026-11-07: closure `accept`（final_path 10/10）；SC-001（真实 >90 秒 dogfood run + 20 条 30 秒节奏行）与 SC-002（entry 创建的 reporter roster + guard RO-04 pass）解除；第二切片 SC-011…SC-014 pass；本地 master 快进合并；未 push。
