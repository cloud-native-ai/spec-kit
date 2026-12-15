# Feature Detail: 项目文档的 SDD 接入（特性级类别与文档型阶段门禁）

**Feature ID**: 077
**Name**: 项目文档的 SDD 接入（特性级类别与文档型阶段门禁）
**Description**: 把项目文档的开发接入 SDD 阶段链：在 `requirements.md` 声明特性线类别（`flow_class`），七个阶段命令按类切换门禁算子；表达类的 plan 产出可核对的文档结构（章节树 / 基准读者 / 证据清单 / 事实 owner 清单），implement 按结构落文并过四面门禁；`sdd-loop-driver` 携带类别、按类校验门禁证据，并把两槽位测试预算在表达类下换成两个文档门禁槽位
**Status**: Ready for Review
**Created**: 2026-10-30
**Last Updated**: 2026-10-30（review 修复轮：P1-a 落一条合成表达类试点线、P1-b 修 `quickstart.md` S2、代码段三条 `important` 逐条答复并落地（exit-2 标签与类别值、plan 模板 STR 指针），P2 全部登记；状态保持 `Ready for Review`。此前 review：`/speckit.review` 两段跑完，状态由 `Implemented` 推进为 `Ready for Review`——三条门条件全满足：零 `[~]` / `review.md` 与 `code-review.md` 已产出 / `code-review.md` 无 `blocking`。过程段 0 P0 · 2 P1 · 4 P2，代码段 blocking 0 · important 3 · suggestion 4 · nitpick 2 · question 1 · praise 2。此前 implement：`tasks.md` 28/28 闭合；P4 收尾段 T023–T028 落两态等价、069 不变量、两份 owner 的追加取证、quickstart S1–S7 实跑、四条收尾门禁与 plan 模板骨架。状态由 `/speckit.implement` 从 `Planned` 推进为 `Implemented`，依据 Constitution VII 的 Pre-Status-Flip Gate：`tasks.md` 零 `[ ]` + `verification.md` 对 8 条 SC 各一行状态。）

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 077（项目文档的 SDD 接入（特性级类别与文档型阶段门禁））的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 077（项目文档的 SDD 接入（特性级类别与文档型阶段门禁））的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

框架已有「执行 / 表达」分类轴（Feature 069，`Implemented`）：判据、唯一所有者、79 行逐流程台账、六面文档型门禁与八阶段算子表都在位，`/speckit.docs`、`/speckit.humanize` 两个入口也已接线。但这条轴**只到流程单元为止**：

- 台账回答的是「这个命令 / 技能属于哪类」，没有任何位置回答「**这条特性线**属于哪类」；特性索引与详情都没有该字段。
- 七个阶段命令（requirements / clarify / plan / tasks / checklist / analyze / implement）对 `flow_class` 零命中——**表达类特性线跑的还是代码型门禁**，八阶段一个不少，但每阶段仍在要测试与覆盖率。
- `sdd-loop-driver` 同样零命中：阶段提示词不带类别，U4 只校验哨兵与产物，两槽位测试预算按代码型设计。文档型线即便手工声明了类别，也无人据此放行或拦截。

069 的规格把这件事明确划到后续特性（其 Out of Scope：「不新建表达类专用命令集……属后续特性」）。本特性承接的正是**接线**而非再定义：把「类别可查」变成「类别被真正读取并改变门禁算子集」，并把用户对「项目文档要像代码一样有严密结构与逻辑」的要求落成能红能绿的判定。

三件事互为支撑：

1. **特性级类别**：一条特性线在 `requirements.md` 头部声明类，经既有引擎解析（同形记录、同退出码语义、未声明按默认并可见标注），索引与详情不复述。
2. **阶段命令按类切换**：七个模板在门禁判定前读一次类别，执行门禁 owner 的阶段算子行；执行类零行为变化，降级可见且不得当通过。
3. **文档结构与逻辑硬约束 + 驱动接入**：plan 产出四项结构、implement 过四面门禁；驱动携带类别、校验门禁证据、把两槽位换成两个文档门禁槽位。

## Latest Review

- **2026-10-30 requirements**: `/speckit.requirements` 落 `requirements.md`（25 FR / 8 SC / 4 用户故事；Shared Strings 条数以 `validate-requirements.py` 输出为准，不在本文件复述）与 `checklists/requirements.md`；三条确定性门禁实跑——`validate-requirements.py` `status: ok`（五项全 pass；行数 / 定义行 / 字符串数以 `validate-requirements.py` 输出为准，本文件不复述——派生计数不落登记面）、`pre-analyze-check.py --stage requirements` `decision=pass`（errors=0 / advisories=0 / fr=25 / sc=8）、`decomposition-check.py --mode plan` `decision=proceed`（fr_count=25 ≤ 30）。绑定新建 Feature 077，并对 069 / 069a / 069b / 058 / 067 / 062 / 074 / 076 做 reuse-first 复核。三条裁决记录在规格 § Assumptions：声明位置（requirements 头部字段）、声明单位（特性线，多切片各自声明）、接线面（七个模板，纠正派发文本「六个」与枚举七个的计数不一致）。
- **2026-10-30 plan**: `/speckit.plan` 落 `plan.md` + Phase 1 产物——`research.md`（13 条形制裁决 + 7 项实测基线 + 3 条披露）、`data-model.md`（E1…E9 九实体 + 9 行校验规则）、`contracts/`（6 份 / 77 条款，全部 `md-bold-closed`）、`quickstart.md`（7 场景，S1–S6 带实测输出）、`feature-ref.md`（25 FR + 8 SC 映射）。门禁：`pre-analyze --stage plan` `decision=pass`（errors=0 / advisories=13，全部是「五个 red-first 测试文件尚不存在」的 missing-path）；`validate-decision-tensions` `status: ok`（3 记录 / 六标签全 pass）；FR 车道 `FR uncovered: 0`（25/25）；`sync-mirrors --check` / `regen-command-copies --check` 相对基线零新增漂移。Constitution Check 18 项全 Pass，Complexity Tracking N/A。**规划期发现的连带义务**：七模板接线会让既有 069a 闭合集守卫 `test_a6_wiring_set_is_closed` 转红（mutation 实证），须在同一改动内把七模板并入已接线名册、分母不变。

- **2026-10-30 tasks**: `/speckit.tasks` 落 `tasks.md`（28 任务 T001–T028；19 个 `[green:]` 认领行覆盖 **77 条款**；无 `[P]` 行，是对单写点与串行依赖的实测结论而非省略）。提交 `ab288aab`（tasks + 77 条款分区 + `coverage-baseline.txt` 冻结，base-sha `06c31b1d`）与 `45b6b732`（tasks 收尾记账）。门禁：`validate-tasks.py` PASS（0 error / 0 warning）；`pre-analyze-check.py --stage tasks` `decision=pass`（errors=0 / advisories=32，全部是「五个 red-first 测试文件尚不存在」的 missing-path）；`account-clause-coverage.py` `status: ok`（claimed=77 / beyond baseline=0 / FR uncovered=0，25/25）；`decomposition-check.py --mode tasks` `decision=proceed`（28 ≤ 40）。状态保持 `Planned`（`Implemented` 由 `/speckit.implement` 拥有，tasks 阶段不推进状态机）。

- **2026-10-30 implement**: 28/28 任务闭合（T001–T008 → `29b515b4`；T009–T015 → `a401db98`；T016–T022 → `0fb8a2bf` + `f5835e0e`；T023–T028 见本次提交）。定向集：五个 077 套件 **174 passed**（`test-evidence/tasks-closing-suites.txt`）；四条收尾门禁全 exit 0——`validate-tasks.py` PASS（0/0）、`decomposition-check.py --mode tasks` `proceed`（28 ≤ 40）、`pre-analyze-check.py --stage tasks` `pass`（errors=0 / advisories=3，其余 29 条随五套件落盘而消失）、`account-clause-coverage.py` `status: ok`（claimed 77 / FR 25/25）。零新增机制复测：命令 27=27、依赖 6=6、进程 19=19、服务空集、阻断确认门 27=27、`--faces` 仍四面。镜像六对 `ok`、四工具命令副本 `OK`。**SC 判定 4 pass / 4 partial**（partial 均为「需要实跑的表达类试点线」——本仓无表达类线可试跑，详见 `verification.md`），`partial` 是宪法允许的合法状态，未记 pass 代替。

- **2026-10-30 review**: `/speckit.review` 两段按固定顺序跑完（过程段先、代码段后），两段结论各自落盘、不合并、不互换严重度词汇。
  - **过程段** → `.specify/specs/077-doc-sdd-integration/review.md`：**0 P0 / 2 P1 / 4 P2**（Template 1 · Automation 1 · Workflow 1 · Documentation 3）。P0 独立校验空集（"No P0 findings raised; the P0 independent-validation pass is vacuously satisfied"）。两条 P1 是「四条 `partial` SC 指向同一条不存在的表达类试点线，而本特性自声明 `execution`」与「`quickstart.md` S2 交付已知跑不通的命令、DoD-9 的 `PLAN-EDIT` 通道原地未用」。四条 SC 的 `partial` **判定为诚实**：每条写明测了什么、没测什么，且 6 份 `evidence_sha256` 本次逐一重算全部相符。
  - **代码段** → `.specify/specs/077-doc-sdd-integration/code-review.md`：triage=`run`（base `c1cd4600` · head `794a7f2b` · base_source `feature-first-commit` · `renderer: text`，本机无 `git-delta`）。覆盖率回执 `changed 177 / judged 23 / skipped 154 / gap 0`（skipped = 28 份工具命令副本 + 9 份 `.specify/` 镜像，`generated`；117 份 spec 制品与证据转录，`non-code-file`）；段裁决 `not-evaluated`（跳过不计覆盖信用，不记 `pass` 代充）· 合入门禁 `allow`（`blocking_entries=0`）。六级计数：**blocking 0 · important 3 · suggestion 4 · nitpick 2 · question 1 · praise 2**。三条 `important`（exit-2 标签与派发载荷值域不符 / exit-2 记录仍带 `flow_class` 与 C-003 冲突 / plan 模板的 `[[STR-NNN]]` 指针在下游项目不可解）**待实现方逐条答复**（同意或不同意 + 理由）；按状态机条件 4，`important` 不阻断推进，但每条须答复。
  - **状态门**：三条件全满足 → `Implemented → Ready for Review`（本 Run 判定一次，且在两段都完成后判定）。

- **2026-10-30 review 修复轮**（`Ready for Review` 保持；不新增 blocking，不改已批准的范围）：
  - **P1-a 一条试点线**：新增 `tests/fixtures/expression_line/{requirements,plan,doc}.md` 与 `tests/integration/test_expression_line_pilot.py`——一条**真实声明 `**Flow Class**: expression`** 的夹具线跑完八条阶段算子（S1 类别读取 / S2 `validate-requirements` / S3 `--action structure` / S4 四面 `--action verify` / S5 `validate-decision-tensions` / S6 七模板接线在场 / S7 `docs-utils.py --action validate` / S8 `docs-gate-full` 两槽位），8/8 `pass`、0 `not-evaluated`，三个 mutation 控制各自把对应行转红。**定性：synthetic fixture pilot（gate-level real execution），不是客户线**——证据文件头与 § 7 逐字写明。效果：SC-003 `partial → pass`；SC-005 的槽位半段在试点线上重测；SC-002 与 SC-008 保持 `partial` 并写明剩余缺口（执行类七阶段回放、analyze/review 2/2）。
  - **P1-b `quickstart.md` S2**：改为可跑通形态（临时树补 `shared/definitions/` 的 owner 文档、更新 Premises 与裸树形态实测、Pinned by 增指试点测试），按 DoD-9 在 `plan.md` 登记 `PLAN-EDIT: quickstart.md — fix S2 to the runnable form; 分类=minor`，并实跑复现三例。
  - **代码段三条 `important` 全部答复并落地**（逐条答复见 `code-review.md` § Author Responses）：① exit-2 的 spec 输入缺失改报 `owner-unavailable`（值域保持 `{owner-unavailable, -}`，U4 无需第三分支）；② 同路径 `flow_class` 改 `null`（C-003 执行到位；owner 不可解析的降级形态仍带默认类别，两种形态在规格里写清）；③ `templates/plan-template.md` 去掉 `[[STR-002]]…[[STR-006]]`，改逐字标题 + 检查器常量 owner。规格面同步 `requirements.md` FR-003/FR-004/FR-018/FR-019(c)、`data-model.md` E2/E3/E9、`contracts/class-resolution.md`、`contracts/driver-integration.md`、`stage-prompts.md`。
  - **P2 全部登记**：analyze #3 的 13 项处置进 `checklists/readiness-2026-10-30.md` 第 30–42 行（覆盖范围句改为「#1–#3」）；状态脊的「5 MEDIUM」按 `review.md` 更正为 3 MEDIUM 并留日期注记；本文件与 `features.md` 的「analyze 两轮」改「三轮」；框架级字面量 owner（过程报告 F6 / REC_T1）记为 roadmap，不在本轮改。

## Key Changes

1. **类别载体**：`requirements.md` 头部一行类别字段（`**Flow Class**`，封闭取值 `execution` / `expression`）；特性索引与详情至多留指针，第二处声明即缺陷。
2. **解析入口**：复用唯一读取引擎 `scripts/python/flow-class-check.py --action lookup`，新增特性线键族，返回与单元同形的记录；不新增第二份分类数据文件、不新增第二条读取路径。
3. **七阶段接线**：`requirements` / `clarify` / `plan` / `tasks` / `checklist` / `analyze` / `implement` 七个模板在门禁判定前读一次类别，执行门禁 owner 的阶段算子行；模板只带调用与 owner 指针，不带算子表副本。
4. **文档结构硬约束**：表达类 plan 产 `## Document Structure`（章节树 / 基准读者与阅读场景 / 证据清单 / 事实 owner 清单）；implement 两向比对章节、逐断言证据三件套、事实唯一 owner，四面门禁 blocking。
5. **驱动类别感知**：阶段提示词携带类别（本地与远端同规）；U4 对表达类校验门禁证据；两槽位测试预算换成两个文档门禁槽位（时点不变，不得静默跳过或记 0）。
6. **不变量**：八阶段集合、门禁数量、P0/P1 定义、analyze/review 100% 调用率一律不动；不新增命令、不引入运行时。

## Implementation Notes

- **现状锚点（2026-10-30 实测）**：`flow-class-check.py --action check` = 79 单元 / 0 finding（27 命令 + 52 技能）；`lookup --unit-id "/speckit.implement"` = `execution` / `mixed-oracle` / `source: ledger`；`lookup --unit-id "feature:077"` = `invalid unit id` + exit 2（特性的键族是新增对象，不是既有别名）。`isomorphism` = 8 阶段 / 6 面 / 0 finding；`faces` = 6 面 / 0 finding。
- **声明位置为什么是 requirements 而不是索引或详情**：requirements 是链上第一个阶段，也是第一个做门禁判定的阶段；绑定时点（clarify）晚于它，若声明落在 Feature 详情，第一个阶段必然在错误门禁集下运行再翻转——正是要禁的静默切换。其次，七个阶段命令与驱动都以 spec 目录为输入，声明与产物同目录零额外查找；而在 76 行手维护宽表上加列会让每行出现空值，把「未声明」变成默认态。
- **声明单位是特性线，不是 Feature 编号**：多切片特性的切片可以有不同类别（069a 交付引擎、069b 交付映射文档即此类），注册表汇总成一个取值必然错一半；类别按线解析也顺带封住「进程级全局值跨线泄漏」这一并发缺陷。
- **与 069 的关系是承接不是复制**：069 交付「类别存在且可查」「映射存在且可核」；本特性交付「命令与驱动按类别执行」。069 与两个切片均 `Implemented`，其状态与正文 MUST NOT 被本特性改写。
- **对 058 / 067 的边界**：`sdd-loop-driver` 的载体归 058，两槽位测试预算的时点与审计口径归 067（规格实存、索引未登记，属既有缺口，不在本特性范围）。本特性只在它们的 owner 文件中增加**类别分支**，`execution` 分支逐字不变。

### 实现期落点（2026-10-30，逐条可核）

| 落点 | 形态 | 证据 |
|------|------|------|
| 类别声明面 | `templates/requirements-template.md` 的 `**Flow Class**:` 行（本线取值 `execution`，按 A6 自用） | `templates/requirements-template.md` |
| 解析键族 | 既有 `scripts/python/flow-class-check.py` 新增 `spec:<spec 目录名>`（第三键族，记录与单元键逐字段同形、四错码 + advisory `declaration-absent`、退出码 0/1/2） | `tests/unit/test_flow_class_spec_key.py`、`tests/contract/test_flow_class_spec_declaration.py` |
| 七阶段接线 | `requirements` / `clarify` / `plan` / `tasks` / `checklist` / `analyze` / `implement` 各一个接线子节（标题唯一登记处 = 规格 `research.md` R-9），子节内一次 lookup + 两条 owner 指针 + 分支句 + 降级句 + 退出码 1 停止句 | `tests/contract/test_stage_class_wiring.py`；两态等价 `test-evidence/tasks-distribution-two-state.txt`（35/35 剥离后与 `c1cd4600` 逐字相同） |
| 两份 owner 的类条件追加 | `shared/definitions/flow-class-definitions.md`（+10 行）与 `shared/workflow/expression-gates.md`（+18 行），既有条款零删除零改写、台账仍 79 行 `gaps=0` | `test-evidence/tasks-owner-append-delta.txt` |
| 文档结构门禁 | 既有 `scripts/python/doc-consistency-check.py` 的新增动作 `--action structure`（四族码集、`not-applicable` 显式、两向比对只在追加既有 `--path` 时执行） | `tests/contract/test_document_structure_gate.py` |
| 驱动类别感知 | `skills/external/sdd-loop-driver/` 三文件——`SKILL.md`（Hard Requirement 13）、`references/stage-prompts.md`（派发载荷四元组 + U4 四项）、`references/efficiency-model.md`（§2.8 `docs-gate-full` 槽位内容）；阶段序列、哨兵、退出码与 analyze/review 调用率不动 | `tests/contract/test_docs_gate_driver.py` |
| plan 模板产出侧 | `templates/plan-template.md` 新增 `## Document Structure` 骨架（四子节标题逐字取 Shared Strings、三张表列名取检查器常量、写明「表达类 MUST 产出该章节、执行类 MUST NOT 被要求产出」） | `tests/contract/test_document_structure_gate.py::test_plan_template_carries_the_document_structure_skeleton` + 两个 mutation 探针（`test-evidence/tasks-plan-template-skeleton.txt`） |

### 实现期留痕（承接边只在此侧）

- **承接边**：本特性是 **069 的新建承接 Feature**，不是 069 的新切片——069 与 069a/069b 的正文与 `Implemented` 状态零改动（`test-evidence/tasks-069-invariants.txt` § 5 实测 `git status` / `git diff` 皆空），承接关系只记在本文件与 requirements § Related Feature。
- **不变量复测**：八阶段集合 8→8、六面 section 与基线逐字相同、`--faces` 仍四面、P0/P1 定义所在三文件 diff 为空、`analyze`/`review` 100% 条款逐字未动。
- **SC 判定**（review 修复轮后）：**5 pass**（SC-001 / SC-003 / SC-004 / SC-006 / SC-007）+ **3 partial**（SC-002 / SC-005 / SC-008）。SC-003 由试点线关闭（一条表达类夹具线跑完八条阶段算子，含三个 mutation 控制）。三条 partial 的剩余缺口逐条写明、不再同指一件事：SC-002 缺「执行类七阶段回放」（试点线是表达类，不能替代）；SC-005 缺 U4 在真驱动上的执行（U4 是驱动提示词规则，测试跑不了）；SC-008 缺试点线上的 analyze/review 2/2 调用。每条的实际完成部分与未测部分写在 `verification.md` 的 `SC-NNN_value` / `SC-NNN_note` 里，未以 `pass` 代填。
- **已知红未触碰**：`tests/contract/test_fast_fail_discipline.py::test_g9_total_equals_frozen_baseline` 属 39 条既有基线失败之一（`baseline-failed.txt` 第 12 行，069 的确认门预算），本特性不修不掩。

## Future Evolution Suggestions

- **roadmap · 框架级字面量的 owner 归位（`/speckit.review` 过程报告 F6 / REC_T1，本轮不改）**：`### 类别读取与文档型门禁` 与 `## Document Structure` 四子节标题目前由「特性规格的 R-9 / Shared Strings + 检查器常量」两头登记；`templates/commands/*.md` 与 `templates/plan-template.md` 是**随 `specify init` 下发**的文件，其字面量的 owner 应落在框架文件（最简为 `scripts/python/doc-consistency-check.py` 的常量，模板只引用常量名），规格侧降级为带日期的测量记录。本轮只把 plan 模板的**下游可解析形态**修好（不再引用 `[[STR-NNN]]`），未搬 owner。触发条件：下一次要改这些标题字面量、或本规格归档时守卫需要跨仓读数。
- **carry-over · SC-008 的 analyze/review 2/2 仍待一次真驱动**（owner：`sdd-loop-driver` 的下一次无人值守运行；建议窗口：2026-11-15 前）。要证的是「一条表达类线在驱动下把 analyze 与 review 各调用一次、0 阶段被跳过」，而试点线是测试驱动的，跑不了这两条命令。届时只需在状态脊与 `verification.md` 各补一行读数，不改代码；在此之前 SC-008 保持 `partial`，MUST NOT 记 `pass`。
- 类别声明从「作者写一行」升级为「作者写 + 机器给出建议」的辅助模式（本特性明确排除自动推断模型）。
- 文档结构产物的章节树与既有 `create-docs` 基准结构对齐，让「计划结构」与「站点结构」共用一套节名。
- 表达类三项基线（门禁调用次数、人工确认次数、requirements→analyze 墙钟）在试点线上积累后，回看 069 的下降目标是否达成。
- 项目侧自建流程的类别声明面（069 显式推迟、本特性亦未建）——届时需与特性线声明共用同一判据。

## Related Files

- Feature Index: `.specify/features.md`
- Feature Detail: `.specify/features/077-doc-sdd-integration.md`
- Requirements: `.specify/specs/077-doc-sdd-integration/requirements.md`
- Flow Class Declaration: 本条特性线的类别只写在 `.specify/specs/077-doc-sdd-integration/requirements.md` 头部区的 `**Flow Class**` 行；本文件与本特性索引至多留此指针，不复制取值（单一真源，`contracts/class-declaration.md` C-007）
- Quality Checklist: `.specify/specs/077-doc-sdd-integration/checklists/requirements.md`
- Gate Evidence: `.specify/specs/077-doc-sdd-integration/test-evidence/`

## Related Specifications/Requirements

- `.specify/specs/077-doc-sdd-integration/requirements.md`（本 Feature 首个规格）
- 前序（只引用不改写）：`.specify/specs/069-execution-expression-sdd/requirements.md`（分类轴 owner 的规格，Out of Scope 显式推迟阶段命令接线）、`069a-flow-classification-docs-gates`、`069b-isomorphism-migration-metrics`
- 契约 owner（被引用）：`shared/definitions/flow-class-definitions.md`（判据 / 取值 / 台账）、`shared/workflow/expression-gates.md`（六面 / 阶段算子表 / 调用点）
- 载体 owner（被扩展）：`skills/external/sdd-loop-driver/`（归属 Feature 058）

## Status Tracking

- **Draft**: requirements 落盘并绑定本 Feature（2026-10-30）；`Related Feature` 已在本阶段完成绑定（偏离默认的 clarify 时点，见规格 § Assumptions A8）。
- **Planned**（2026-10-30）：plan 落盘，Constitution Check 18 项全 Pass，Phase 1 产物齐备；`Implemented` 由 `/speckit.implement` 拥有，本阶段未落该状态。
- **Implemented**（2026-10-30）：`tasks.md` 28/28 闭合（零 `[ ]`）、`verification.md` 对 8 条 SC 各一行状态（4 pass / 4 partial）——Constitution VII 的 Pre-Status-Flip Gate 两个条件同时成立后翻转。
- **Planned / Implemented / Ready for Review / Completed**: 状态迁移的权威定义归 `.specify/shared/workflow/feature-integration.md` § Status State Machine；本文件不复述迁移表。

## Extension 077a — Flow Type and automatic classification (2026-10-30)

- **What changed**: `/speckit.requirements` now performs the semantic classification itself and
  writes **both** declaration lines into the new spec — `**Flow Class**` plus `**Flow Type**`.
  `Flow Type` is a subordinate attribute of `expression` lines with a closed set
  (`technique-document` / `user-manual` / `reference` / `runbook` / `design-note` / `-`), owned by
  `shared/definitions/flow-class-definitions.md` § 文档类型. The resolution record grows from nine to
  ten fields (`flow_type`), and the engine gains five author-error codes
  (`flow-type-duplicate` / `flow-type-misplaced` / `flow-type-malformed` / `invalid-flow-type` /
  `flow-type-mismatch`), all exit 1.
- **Why**: the class marker must not depend on the author remembering to type it; and the type is
  the structured slot future subdivisions (technical doc vs user manual vs runbook …) will hang on.
- **Files**: `templates/commands/requirements.md` (§ 语义分类), `templates/requirements-template.md`
  (the `**Flow Type**` line), `scripts/python/flow-class-check.py` (`parse_spec_flow_type`, ten-field
  record), `shared/definitions/flow-class-definitions.md` (§ 文档类型), the two declaration test
  files, and the 077 spec's E2 / C-004 (nine → ten fields).
- **Status**: unchanged at `Ready for Review` (extension slices never regress a Feature's status).
