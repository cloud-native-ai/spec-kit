# Feature Detail: 机器可判定的制品命题(Machine-Decidable Artifact Propositions)

**Feature ID**: 053  
**Name**: 机器可判定的制品命题(Machine-Decidable Artifact Propositions)  
**Description**: 把制品对**自己**或对**兄弟制品**做出的结构性断言(编号连续、引用可解析、计数正确、某条款由哪一行任务转绿、某判据的主体是否被覆盖)从「代理阅读后声明」改为「程序判定后输出」。动机是本仓最贵的一类缺陷形态:检查跑完给出了绿,但那个绿不是关于它被写来判定的那个命题的——一份声称「107/107 条款已覆盖」的 tasks.md 会把一个结构性不可满足的验收条件送进 implement,而没有任何东西会发现。五处缺口同题:① `requirements.md` 无确定性检查器(同型先例 `validate-tasks.py` 已存在于 tasks 侧);② 条款→任务的绿点归属对结构检查器不可见,需在 tasks 模板定义行内归属声明面并给检查器增 WARN 级「绿点跨阶段」检查;③ 机器覆盖核算,其前置缺口是契约条款语法当前**无 owner**;④ goal 判据主体的「目录指代形」,当前靠成员枚举、脆弱且不可程序指代;⑤ `goal-utils.py` 增 `run-checks` action,一次输出团队 run 前置五项检查的机读 verdict。跨切面约束:每个新检查都 MUST 有逆样本(快速失败纪律对机器给出的绿同样成立)、门控预算整数余量为 0 故新增措辞须零命中、`templates/` 保持项目中立、新检查器走 Program-First 的既有归属声明形态。  
**Status**: Implemented  
**Created**: 2026-09-23  
**Last Updated**: 2026-10-04

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 053（机器可判定的制品命题(Machine-Decidable Artifact Propositions)）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 053（机器可判定的制品命题(Machine-Decidable Artifact Propositions)）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

本 Feature 处理的是**证据资格**问题,不是新增功能面。框架今天已把大量结构性命题写成 MUST 并要求代理核验,但核验手段是「读一遍然后声明」——于是错前提可以静默进入下游,而下游把那个声明当证据引用。

判据边界很窄:只做**可机械判定的结构命题**,不做语义正确性判断(某条 FR 写得好不好、某个故事是否真的独立可测仍归 `/speckit.analyze` 与 `/speckit.clarify`)。因此本 Feature 不与任何既有 Feature 争夺语义评审的所有权,它只把已经写成 MUST 的那些命题接上一个会红的程序。

五处缺口来自同一轮 `/speckit.feedback consume` 的自省报告,其中 5 项被路由为「需要新能力而非小编辑」,经 `.specify/memory/feedback/backlog.md` 以 **carried-by-spec-053** 状态移交至此。

## Latest Review

**2026-09-23 `/speckit.requirements`(新建规格 053-machine-decidable-artifacts)**:产出 `requirements.md` —— 48 FR / 12 SC(各配度量来源)/ 5 user stories(2×P1 + 2×P2 + 1×P3)/ 8 key entities / 10 shared strings / 8 edge cases,`## Related Feature` 按模板设计留待 clarify。Overview 的现状锚点逐条经源码实测(`validate-tasks.py` 检查面、110 份契约的条款形态分布、`goal-utils.py` 既有 action 集、门控扫描器预算与三处钉子、五个新标识符的全仓零碰撞、`clarify-taxonomy.md` 的过渡期副本、`requirements-guidelines.md` 的无检查器状态)。质量清单 15/16 通过,唯一未过项即 FR-027 的活动标记。

**2026-09-24 `/speckit.clarify` Mode A(新建 Feature 053,Draft)**:**同作者检测已委托**——规格由同一 agent 在同一会话写成,故按 `objective-analysis-gate.md` 把覆盖扫描交给 **3 个**新鲜上下文只读子代理(12 个分类按 4/4/4 分工互不重叠,问题预算 2/2/1,每个简报都携快速失败派发注入子句并要求回传显式异常行)。三路回传后收敛为 **4 个**用户裁定问题(两个子代理独立查到同一个退出码冲突并给出同一建议,故队列由 5 折叠为 4),全部按推荐项获批。

**本轮共落地 13 项纠正 + 4 项裁定**,其中 5 项是**规格自身的事实缺陷**,由子代理查出并经编排者复跑源码确认:

1. `validate-tasks.py` 的检查面印为 **5** 项,实为 **6** 项——漏掉 `dod-format`,而该项由 `b4fb16cb`(2026-09-11)落地,**早于本规格自陈的实测日期 12 天**。
2. 该脚本的契约钉子印为 **0 个**,实为 **2 处**(`EXPECTED_CHECKS` 标签集钉 `:75-82` 由 `:314` 断言到脚本实际发出的标签集,加退出码表钉 `test_c5_exit_code_table` `:346`)。二者落在 `46760e37`,而经 `git merge-base --is-ancestor` 验证该提交是本规格提交 `7c5598c0` 的**祖先**⇒「零钉子」在写下那一刻就是假的。FR-046 的义务因此从「从零补钉」改写为「新增检查项的同一提交内扩充既有两处钉子」。
3. FR-027 的分母印为「既有 52 个 spec」,实为 **44** 个 spec 目录(其中 42 个含 `contracts/`);52 是 `features.md` 的 `Total Features`,两个计数被混用。
4. FR-028 断言 10 份 `.yaml` 契约可「解析其 operations」——实测这 10 份分属**两种**语法:**9** 份 OpenAPI(条款全集 = `paths:` 下的 HTTP 方法键,共 **39** 个;文件内**无**字面 `operations:` 键,故 MUST NOT 以该键名作探测条件)与 **1** 份 `assertions[].id` 结构化断言(**6** 条,文件名却是 `.openapi.yaml`)。
5. US2 验收场景 2 要求「exit 码为『有 WARN 无 ERROR』对应的那一档」——**该档不存在**。`test_c5_exit_code_table:353,356` 钉住的是「无 ERROR → 0(警告不单独成档)」「有 ERROR → 1」两档。已改写为 exit **0**,SC-004 同步写死 1 vs 0。

另有 8 项纠正:术语归一(`校验器` 20 处 → 已登记的 Key Entity 名 `检查器`;第 6 行的 `**Input**` 逐字记录按「日期化记录不作为当前现实被引用」豁免保留);两处对 `fast-fail.md` 的引用**指向不存在的条款名**(「机器绿条款」在 owner 里零命中,真名为 `§ 判据同样覆盖机器给出的绿`)与一处对已登记术语 `盲检 (Blind Check)` 另造 `假绿`;Shared Strings 的 `Consumed by` 列有 **7** 处「点名了某 FR/SC 但该处并未写出 `[[STR-NNN]]` 引用」,其中 2 处是把字面量**重打**了一遍(SC-008 的 `not-evaluated`、SC-007 的 `run-checks`),正是模板引用公约明令禁止的形态——已全部改为引用形,并双向复核(forward 悬挂 0 / reverse 不符 0);A-2 的「不接入 CI 之外的任何自动触发面」暗示 CI 是许可通道,与 FR-048 的封闭两通道集矛盾且实测本仓无任何 CI 配置,已改写为与 FR-048 同一枚举;STR-004 标注为**新造字面量**(实测在 `goal-utils.py` 零命中,故有效词表是 STR-006 ∪ {STR-004})而 STR-006 的 7 个字面量逐个实测命中;补 2 条边界情形(检查器从镜像副本被调用时的自定位自匹配、「可解析但抽出零条款」);FR-022 补落点约束(`SCAN_DIRS` 含 `shared`,故新建在 `shared/definitions/` 下的 owner 文档从第一稿起就在零余量门控预算内)。

**一处编排者自身缺陷已订正**:整合第 4 个裁定时先写成 `FR-003a`,而本规格的边界情形明令「编号带字母后缀 MUST 判为形态违例」——即规格违反了自己的规则。已折叠进 FR-003 本体并复核残留为 0。

**Feature 绑定判定**:新建而非绑定。决定性先例 `features/040.md:57-63`(051 判新建),沿用 052 的「投递载体 ≠ 归属事实」。逐候选排除理由记在规格 `## Related Feature`。

**状态取值说明**:`feature-integration.md` 的状态机规定 `/speckit.requirements` 为 `(none) → Draft`,且 `/speckit.clarify` 不在状态机表内(即维持状态)。本轮 Feature 行在 clarify 阶段才建立,故取 `Draft`——这是 requirements 阶段本应落下的值。(052 曾记录该文件 `:33` 与 `:68` 自相矛盾;该矛盾已于 2026-09-23 在本仓修正,本轮无此障碍。)

**2026-10-02 `/speckit.plan`(Draft → Planned)**:产出 `plan.md` + `research.md`(**18** 条决策 D-1…D-18、**6** 条上送异常 A-1…A-6)+ `data-model.md`(**8** 个实体标题 + **3** 个派生实体 = 11 个,**40** 条校验规则 V-1…V-40)+ `contracts/` ×**7**(**182** 条条款:139 制品类 + 43 行为类,逐文件 id 连续、0 条未标注)+ `quickstart.md`(**12** 个场景,10 个含改前已实跑的真实输出、7 处逐例前提清单、0 处文件级免责)+ `feature-ref.md`(FR→条款 **48/48**、SC→条款 **12/12**,未覆盖均为 0;交付面 **26** 行)。Constitution v1.13.0 动态枚举 **16** 项 = **16 Pass / 0 Partial / 0 Fail**,Complexity Tracking 为 **N/A**。

**三项 plan 期裁定经用户批准**:① 条款语法 owner 取「新建一份 `shared/definitions/contract-clause-definitions.md`」而非同时新建 contracts 模板、也不由脚本 docstring 拥有(探查已证全仓无任何既有 owner,故 FR-022 的「指认既有文档」一条路实际不可用);② `.yaml` 取「手写两个最小行级抽取器」,**不引入 PyYAML**——实测它不是本仓声明依赖、全部 `scripts/python/*.py` 零 `import yaml`,先例是 `gate-check.py:48` 的手写解析,为 45 个条款 id 加一个框架级依赖很可能构成 Principle IX 违例;③ FR-018 取「两个命题都机械化」。三者的 Q→A 痕迹记在 `research.md` D-1/D-2/D-3 的「裁定方式」行。

**第 ③ 项扩大了 FR-018 的范围,故按 `/speckit.plan` 的上游优先规则先改 `requirements.md`**:FR-018 改写为覆盖 (a) 同条款同区间 与 (b) 同测试路径且绿点不同、并 MUST 分列;US2 增验收场景 6(正反两向);`## Clarifications` 新增 `### Session 2026-10-02` 小节按追加记入。FR 仍 **48**、SC 仍 **12**,编号未变故无需重编号;清单第 ③ 轮复验 **16/16**。该项不是范围蔓延——`templates/commands/tasks.md:197` 已逐字要求那个自检,而 glossary 的「条款分区 (Clause Partition)」条目本身即写明「生成期 MUST 机械核算」,US2 恰好在建它所需的全部解析数据。

**同作者检测已委托(两次,子代理互不相交)**:规格与全部设计制品由同一 agent 在同一会话写成,故 Constitution Check 评分与 Post-Generation Quality Gate 均按 `objective-analysis-gate.md` 委托。Phase 0 的代码库探查另委托 **3** 个新鲜上下文只读子代理(US1 / US2+US3 / US4+US5),每个简报携快速失败派发注入子句并要求回传显式异常行;**子代理回传的每个承重实测值均由编排者重新导出后才进入制品**——该纪律本轮抓到 2 项子代理误判(`.yaml` 形态、「三处钉子」的站点数)与 1 项编排者自身的假测量。

**委托评分查出本特性自己的两处自指缺陷(均已订正)**:① **SC-006 的反空真哨兵曾是自我证伪的**——初版写成「两者之和等于字面 **110**」,而本特性自己的 7 份契约就在被扫描面内,落盘后同一命令的总数变为 **117**;一份声称「110/110」的核算在分母已变成 117 时**依然报绿**,这正是本特性要消灭的缺陷形态出现在它自己的规格里。已改为关系式(可解析数 + 点名数 == 本次实扫总数),并把逐形态计数的唯一拥有者收敛到 `notes/clause-form-census.md`(该文件现有可跑的普查命令、一张区分「可安全引用的字面量」与「MUST 现场重导的量」的稳定性列,并注明命令 MUST 从仓根运行——从 spec 目录运行会静默返回 `(0,0)` 而不报错)。② **`feature-ref.md` 映射表的生成器有两个互相抵消的缺陷**——把反引号包裹的**示例** `` `FR-7` `` 与 `` `FR-007` `` 当成对 FR-007 的两次引用(该行印出 `C-6,C-6`),以及用「单反引号奇偶」近似代码跨度而在正文含**行内围栏标记**处反相、把行尾真实的 `(FR-020)` 吞掉(FR-020 一度显示为零覆盖);**两个错误在总数上恰好抵消**,只看总数完全看不出来,只有按 `(文档, C-N)` 对去重后逐行核对才暴露。已修,并把规则升为契约条款 `requirements-checker.md` C-28(代码跨度 MUST 按 CommonMark 的 N-反引号串解析)与 C-29(先判提及/引用、再判代码跨度,顺序不可交换;计数 MUST 按对去重)。

**第一轮评分的 2 Fail + 3 Partial 与第二轮的 1 Fail + 1 Partial 全部订正而非论证**,逐项处置记在 `plan.md` § Constitution Check 的两轮历史表:XII(`.specify/memory/tools/goal-utils.py.md:39` 只列 6 个 subcommand 而二进制实有 9 个,053 再加第 10 个,而该 Tool 记录不在任何交付面)→ 交付面新增一行;VI(`run-checks.md` C-27 要求 `docs/reference/commands/team.md` 与两份 `skills/create-team/references/*` 保持一致却无落点行)→ 新增两行;XIII(全套制品对 better-harness 零引用)→ 本文件 § Implementation Notes 增归因行;XV(新 owner 文档无 UFC 指针义务、新检查器 verdict **词汇**无约束)→ `clause-coverage.md` C-1 与 `checker-form.md` C-33;XIV(镜像义务表在 4 处重复且已分叉、普查计数在 ~10 处被当作当前现实复写、`plan.md` 复写交付面行数、`feature-ref.md` 抄录规格度量来源原文)→ 全部收敛为单一拥有者 + 引用;VIII(普查文件要求「数字 MUST 由命令重导」却没给命令,且其印的当前值已被自己追加的条款推翻)→ 补命令 + 稳定性列。

**全量测试出现 2 条新增失败,均归因于断言侧而非被测物**:① `test_specify_script_paths.py::test_review_prerequisite_flags_are_supported` 的 exit-0 臂断言 `tasks.md` 必在 `AVAILABLE_DOCS` 里,而该数组只列**实际存在**的制品——于是它在每一个 `/speckit.plan` → `/speckit.tasks` 窗口内都会红,与其自身 docstring 声明的命题(「旗标被接受」)无关;已改为「`plan.md`/`tasks.md` 出现在列表里当且仅当其在盘上存在」,并做变异演练(把 `--include-plan` 改名 → 该断言转红 → 精确复原 → `diff -q` BYTE-IDENTICAL、7 passed、残留 0)。② `test_goal_migration.py::test_no_live_face_file_retains_the_old_path` 转红,因为 `research.md` 为报告 A-2 的路径冲突而**抄录了被守卫禁止的旧路径字面量**——与 clarify 轮那个「为描述不可解析引用而裸写 `[[STR-014]]`,于是它自己成了一个不可解析引用」是同一类;已改为只给坐标,并把该类推广成规则记在 A-2 末尾(报告一个被禁形态时 MUST 给坐标而不是给实例)。修复后名字级 `comm -13` **双向为空**(65 failed / 2927 passed,与 052 冻结基线同名同 md5)。

**日期戳订正**:本轮产物的 `Date:` 字段初版取自会话上下文(2026-09-24)而非机器时钟,实测机器时钟为 **2026-10-02**(该 run 跨了两天的时钟:clarify 轮及其提交确为 09-24)。已订正 11 处戳记并在 `plan.md` 加「Date span」说明:文中 `2026-09-24` **只**指称 clarify 轮的裁定与「本特性契约落盘**之前**」的那组改前基线,凡本轮实测一律标 `2026-10-02`。一个错的日期戳会让下游把今天的实测当成八天前的实测来判断其是否仍成立,与本特性要消灭的假命题同类。

**Feature 列表复审(本命令的义务)**:本计划**未引入新 Feature、未废弃或合并任何既有 Feature**。识别出两个**候选**新 Feature 但未登记(无规格、无绑定,登记即为空壳行):① 退出码表在仓内**无 owner**——`derive-utils.py` / `goal-utils.py` / `interview-utils.py` / `trigger-utils.py` 各自重复定义同一张 `EXIT_*` 表,而 `shared/`、`templates/`、`docs/` 三处对该表的命中数为 **0**,`skills/internal/create-team/scripts/build-summary-input.py` 另有第五套且 3/4 语义相左;② 无任何机器可辨条款形态的 `.md` 契约的收敛(规模随 owner 覆盖面而变)。二者与另外两笔欠账(`Consumed by` 列的反向检查全仓无守卫;`命题` 实体的「恰有一个判定者」无 FR 强制)一并记在 § Future Evolution Suggestions。

**2026-10-02 `/speckit.tasks`(状态保持 **Planned**,不推进)**:产出 `tasks.md` —— **49 项任务 / 8 Phase**(Setup 2 · Foundational 4 · US1 10 · US2 7 · US3 6 · US4 8 · US5 6 · Polish 6),`[P]` **18** 项、`[blockedBy]` **36** 行,ID T001…T049 连续唯一无缺号,`validate-tasks.py` **exit 0(0 error / 0 warning)**。DoD **9** 行、Completion Gate **10** 项(每项点名一条经存在性核验的真实命令)。
**Tests Mode = ON**:Principle IV 由确定性关键字扫描命中(`constitution.md:73`);Principle VII 的 template-only 豁免**不适用**——本特性交付真实可执行 Python(两份新脚本 + 两个改脚本),故按全强度要求 red-first 契约测试与纯函数单元测试。7 份契约各配一个专属测试文件(checker-form 33 / requirements-checker 29 / green-point-claim 27 / clause-coverage 27 / run-checks 28 / criterion-subject 19 / neutrality-budget 19 = 182 条条款全部有钉),一契约一文件使「同一测试文件被多阶段核验行认领」的分区问题**在本 spec 里根本不出现**(除 neutrality-budget 的 Polish 单行,其认领对象是既有状态而非增量)。
**生成期自查抓出并修好三处自身缺陷**:① T018 的行内散文引用了带方括号的 blockedBy 标记字面量,被**当前**解析器(尚不区分提及/引用——正是本特性 FR-009 要机械化的规则)当成了真引用并报 dangling ERROR;改为坐标引用后绿。② T007/T008 两行 [P] 因共同提到 red-first 证据落盘文件而报并行冲突(真冲突:二者都追加同一文件),去掉 T008 的 [P] 序列化解决;并把「pinning ... of <契约路径>」改为「against」治理词,使路径分类器不再把纯阅读对象当写入目标。③ 自查脚本自己也踩了一个反例:按冒号截断 Phase 名后再判断是否故事阶段,把 Phase 3–7 误标 NON-STORY——与本轮 Note 里记的形态陷阱同类,已在此列第四例。
**跨故事文件冲突已编码**:`scripts/python/goal-utils.py` 同时被 T031(US4)与 T040(US5)编辑 → T040 显式 `[blockedBy: T031]` 串行化(共享文件使 `[P]` 失效,按房子惯例序列化的理由写进了依赖节)。
**自举义务落成了任务**:T045 由 feature-ref.md 的映射表机械生成**本特性全部契约条款**的认领写回本 `tasks.md`(条数由该文件的 § 覆盖统计 拥有,本行不复写);**(2026-10-03 第二轮 `/speckit.analyze` 订正:原文此处还写着「+ 48 条 FR 认领」,该半句已被 F-05 的裁定废除——FR 不是 `[green:]` 的认领目标,FR 侧覆盖由核算器按 FR-026 的第二全集独立判定)**。T046 用本特性自己的两个新工具验收本文件(DoD-7)——**(2026-10-03 订正:原文写「053 的条款是 FR-027 基线*之后*的新增」,该说法为假:基线在 US3 冻结、认领在 Polish 落地,冻结永远早于认领,故不存在「之后」;现行规则是基线面**排除本特性自己的 spec 目录**(FR-027 § 基线面 + T026 + `notes/clause-form-census.md`),053 的条款因此恒在基线之外,只能被认领、不能被豁免)**。GATE-6 把 052 曾 void 的窗口问题写死为「BASE SHA 于开工时记入 pre-change-measurements.md」。
**Feature 列表复审(tasks 轮义务)**:未新增、未废弃、未合并任何 Feature;两个候选(退出码表 owner、契约迁移波)仍停在 § Future Evolution。

### 状态翻转(2026-10-04,`/speckit.implement` 的 Pre-Status-Flip Gate;`Planned → Implemented`)

翻转所依据的证据全部为**本轮实跑输出**,落点 `specs/053-machine-decidable-artifacts/verification.md`(结构化计数)、`notes/quickstart-run.md`(12 个场景的真实输出)、`notes/red-first-evidence.md`(六个套件的先红证据)、`notes/pre-change-measurements.md`(改前一侧):

- **交付面**:3 份新脚本(`validate-requirements.py`、`clause_extract.py`、`account-clause-coverage.py`)+ 2 份改脚本(`validate-tasks.py`、`goal-utils.py`)+ 7 个新契约测试套件,`goal-utils.py` 的 action 由 **9** → **10**(新增 `run-checks`)、退出码常量由 **4** → **5**(新增 `EXIT_BLOCKED = 5`)、`validate-tasks.py` 的检查标签由 **6** → **10**(新增四个 `green-*`)。
- **十项 Completion Gate 对当前树逐项重跑**(而非采信「任务都打勾了」的状态),全部 pass。其中三项的判据形态值得单列,因为它们是本特性自己主张的那类命题:**GATE-1** 名字级 `comm -13` 新增 **0** / 治好 **0**(基线 65 条,md5 `02177c0e6e5961c880f73d932007df92`;全量 65 failed / 3165 passed / 2 skipped;本特性十个专属套件 267 passed / 0 failed / 0 skipped);**GATE-6** 门控扫描 total 仍 **23** / violations **0**,且 `git diff ad190d46..HEAD -- scripts/python/scan-confirmation-gates.py` **为空**(0 行)——即预算未靠改扫描器达成;**GATE-8** 关系式哨兵成立(可解析 64 + 点名不可解析 53 == 实扫 117)、`LC_ALL=C comm -13` delta **0** 且 stderr 为空、**配对伴随量** 182 > 0(反空真)、FR 侧 48/48 未覆盖 0、`status: ok` EXIT=0。
- **GATE-9(逆样本)按「新增子集」为分母逐受物核算**:21 个单元 / 25 个逆样本,五个受物各自达到或超过其下限,且**无一**用自身 docstring 的全量计数当分母(那会把既有检查项算成本轮成果)。
- **四次变异演练**(弄坏 → 变红 → 精确反向复原 → 恢复绿 → 该文件 `git diff` 为空),覆盖负面命题守卫的两条腿(模板中立、门控预算)与 FR 侧、提及规则各一条;演练残留探针 **0**,且**正向对照先跑**(1 → 0),以证明探针本身能红。
- **SC 12 条:11 `pass`、SC-007 如实记 `partial`**。仓内唯一 goal(`draw-two-layer-structure`)处于 `active`,故「对已终态 goal 的团队跑」这一档**无真实样本可用**;该档在临时副本里构造并**如实标注为构造**,未编造真实输出——这正是 `run-checks.md` C-28 预设的处置。同一 SC 判据里的「输入错误档」实测落 not-found `3` 而非 input-error `2`(引用既不匹配 target 文法也不匹配 slug 文法时属"找不到"),亦如实记入而非改判据凑绿。
- **DoD 9/9 达成**;49 项任务全部 `[X]`,`deferred_tasks=` 为空(与 `[~]` 行数 **0** 双向核对)。DoD-8 的四个文档落点里有两个(`docs/reference/commands/requirements.md`、`docs/reference/commands/tasks.md`)**不属于任何任务行**,在 DoD 扫描时被发现已过时并在收尾轮补齐——该行**没有**靠它点名的那两个文件就宣称达成,这是翻转门禁止的「把一个 void 行静默折算成 met」。

**七项继承前提被执行证伪,逐项写回上游而非绕过**(本特性存在的理由正是让这类事情可机械发现):① 条款普查 id 总数 508 → **507**(只有行首标记与表格**首列**声明条款);② quickstart 场景 3 的首个坏副本删 FR-023,而另两行以散文引用它,构成**交叉掩蔽**,改用实测零非定义提及的 FR-030;③ T022 断言「今日 exit 0 不可能」,实测为 **PASS(0 error / 0 warning)**且该行的推理方向反了,已在行上注解;④ quickstart 场景 5 把逆样本放在 `<spec-dir>/notes/samples/`,与 checker-form C-17 冲突,改 `mktemp -d`;⑤ FR-020 只写"围栏代码块"而 FR-009 的提及规则同时覆盖**行内代码跨度**——T018 的行必须**点名**该标记才能定义它,首版实现把那个提及解析成了对一个字面名为 `<contract>` 的文件的认领,于是**本特性自己的 tasks.md 撞坏本特性自己的 GATE-7**;FR-020、C-8 与一条 Session 2026-10-04 澄清被修订,两个方向都钉住;⑥ 普查的逐形态 id 列自加为 508 而其自身订正后的总数写 507,`md-bold-closed` 是 **311** 不是 312,该行已划线并列出算式;⑦ E-4 把 `test_paths` 定义成"全部写入目标"却叫这个名字,而 FR-018(b)、C-16 与起源散文都说**测试路径**——按 E-4 的字面实现,在 T045 落下认领的那一刻就对本特性自己的 tasks.md 产出 **3 条假** `green-path-divergence`(三行共同追加同一份证据日志),已收窄到测试路径并配正向对照,两份制品同步订正。

**其中四项由自举(DoD-7)查出**——包括 ⑤「本特性自己的定义行撞坏本特性自己的门」这一条。本特性 182 条契约条款**恒在** `coverage-baseline.txt` 之外(基线面排除本特性自己的 spec 目录),故只能被认领、不能被豁免,而 182 条全部由钉住它们的七行认领(T007/T008/T017/T024/T030/T038/T044,一契约一行、每条款恰好一次)。这是"它所主张的命题为真"的最强可得证据。

**三项上送而非就地修**(修法都在 FR-022…FR-048 声明范围之外,且会改动本特性不拥有的东西):**A-7** FR 侧是否需要自己的跨仓基线(实现取了全部下游制品已然预设的那个读法:FR 全集 = 本 spec 目录的 `requirements.md`,该读法不排斥日后增加跨仓视图);**A-8** owner 的 `yaml-openapi` 形态以 HTTP 方法键为条款名,而 8 份语料文件在多个 path 下声明同一方法,故 689 个抽出 id 里有 **24** 个同名、名字集会折叠它们——核算器现在**两个数都印**并说明成因,owner 文档记录该非唯一性,取何种限定 id 形留给语法 owner;**A-9** `goal-utils.py` 的共享父解析器**并不**使 `--json`/`--repo-root` 位置无关(argparse 让子解析器的默认值覆盖顶层值,故 `--json list` 静默输出人读形)——修它会改变全部十个 action 的旗标优先级,故只订正源码里那条假注释与 Tool 记录里那行假陈述、在 C-11 内联注解被证伪的前提、并把两个方向都钉住。另实测出两项**仓内既有状态**并刻意不修:`.specify/teams/viz-skill-arena` 声明的 `goal_slug` 无对应定义(一个在 `run-checks` 存在之前无人枚举过的悬空绑定),以及 44 份 spec 中 **18** 份携 requirements 侧既有债务(新检查器现在会报)——按 FR-027 的哲学不要求既有 spec 追溯改造,故记录而非修复。

**一处流程偏差已披露并单独成提交(`26bd2feb`)**:Phase 1、2 在首次编辑**前**跑了 `gate-check.py`,Phase 3 却在编辑**之后**才跑。回溯裁定为 6/6 `allow`、EXIT=0,故未写入任何门本会拦下的东西,但**顺序本身错了**。Phase 4–8 均在首次编辑前跑门,且每阶段的裁定回显在该阶段的首份进度报告里(4: 5/5、5: 6/6、6: 11/11、7: 8/8、8: 4/4,全 `allow`)。

**翻转提交**:本小节与该提交同时落盘——一个提交无法含自身 SHA,故此处不写字面 SHA(052 为此多花了一个 `b3238f49` 补录提交)。取回命令:`git log --oneline -S'### 状态翻转' -- .specify/.specify/features/053-machine-decidable-artifacts.md`。同一提交同时更新本详情文件的 `**Status**` 字段与 `features.md` 索引行的 Status 单元格,二者不可分处两个提交(052 的教训:正文结论与 Status 字段互相矛盾时,任何按正文判断的后续运行都会得出相反结论)。

**本节的存在理由是宪法第二条**:翻转是一次特性变更,其证据 MUST 记入 Feature 详情,而不能只留在索引行与 `verification.md` 里。

## Key Changes
- **2026-10-04 状态翻转 `Planned → Implemented`**(Pre-Status-Flip Gate):十项 Completion Gate 对当前树逐项重跑全绿(名字级基线新增失败为空、门控扫描器源码 diff 为空、覆盖核算 delta 0 且反空真伴随量 182 > 0),49 项任务全 `[X]`、`deferred_tasks` 归零、DoD 9/9;SC-007 如实记 `partial`(仓内无已终态 goal 的真实样本)。七项继承前提被证伪并写回上游,四项由自举查出;三项上送(A-7/A-8/A-9);一处 Phase 3 门序偏差已披露并单独成提交。证据见 § 状态翻转 与 `specs/053-machine-decidable-artifacts/verification.md`。

1. **`requirements.md` 侧**:新增一个与 `validate-tasks.py` 同形的确定性检查器,检查面为 FR/SC 编号连续且按**文档出现序**、`FR-\d+` / `SC-\d+` / `[[STR-\d+]]` 三类引用可解析、活动标记计数只数「带冒号且未被反引号包裹」的实例。`/speckit.requirements` 在写完规格后调用它,报任一 ERROR 即**停止**且 MUST 原样呈现输出。
2. **偿还一笔既有债务**:`shared/constants/clarify-taxonomy.md` 里 2026-09-23 刚加入的过渡期 awk 抽取式与「Until that validator ships」一句 MUST 被移除,该处文档序不变量改为指向新检查器——留一份过渡副本就是留第二份真相。
3. **`tasks.md` 侧**:模板定义行内归属声明面 `[green: <contract>#<clause>]`,`validate-tasks.py` 增两项 WARN 级检查(绿点跨阶段、同条款同区间被两行认领)与一项 ERROR 级检查(悬空归属)。归属声明与既有行形态检查**正交**,且围栏代码块内的形态 MUST NOT 被当作真实声明。
4. **覆盖核算**:先给契约**条款语法**指定唯一 owner(实测契约里至少 **6** 种机器可辨形态、当前无任何 owner;逐形态计数由该 spec 的 `notes/clause-form-census.md` 唯一拥有,本行不复写——它是会随本特性自己的契约落盘而变动的量),再以**集合差**表达核算结果并印出未覆盖集;既有 spec 取**冻结名字级基线**判据,只阻断新增未覆盖项。
5. **`goal-utils.py` 侧**:增 `run-checks` action 一次输出五项检查的机读 verdict,退出码沿用该二进制既有的 `EXIT_*` 四码原义并为 `blocked` 取空闲码 5;`shared/definitions/goal-definitions.md` 定义可由程序解析的**判据主体指代形**,使主体集合在解析那一刻被导出而非取自判据文本里的成员枚举。

## Implementation Notes

- **量化词辖域已固定**(FR-003 尾部):**形态类**要求(docstring 体例、机读输出键集)只辖本特性**新增**的检查器;既有 `validate-tasks.py` MUST NOT 因本特性被要求迁移其 JSON 形态,只受 FR-046 的钉子扩充义务与 FR-017/FR-018 的新增检查项约束。**安全类**要求(FR-005 只读性)普遍适用于全部检查器。这一不对称是刻意的:只读性是安全不变量,不是形态约定。
- **门控预算是硬约束,只能靠措辞回避**:`scan-confirmation-gates.py` total 为 **23**,cap = 93 × 0.25 = 23.25,**整数余量 0**,且该上限由三处不同形态的断言钉住。故 MUST NOT 放宽被扫描文档集、调高上限或修改任何基线数据。新建在 `shared/definitions/` 下的 owner 文档从第一稿起就在扫描面内(`SCAN_DIRS` 含 `shared`)。
- **钉子的形态已被既有先例决定**:检查项集合的钉子 MUST 以**标签集**表达而非计数,退出码表 MUST 单独被钉——仓内唯一先例 `EXPECTED_CHECKS` 正是这个形态。计数形态的钉子会在新增一项检查时打破一个与语义无关的数字。
- **每个新检查都 MUST 有逆样本**,断言「某集合为空」的检查 MUST 配反空真哨兵,守卫负面命题的检查 MUST 有一次变异演练(弄坏→变红→精确复原→恢复绿)且演练临时产物残留计数为 0。这是 `fast-fail.md` § 判据同样覆盖机器给出的绿 的直接适用,不是本特性的额外要求。
- **Better-Harness 归因(Constitution Principle XIII)**:本特性强化的是 Agent Work Loop 的**验证/证据**维度——把「代理阅读后声明已核验」换成「程序给出一个被守物真坏时会红的判定」。它不新增工具、步骤或存据,而是给既有的 feedforward 侧(模板与命令步骤)配上一个 feedback 侧的机械判据,故属该纪律的 **Operationalize** 轨。证据形态遵循其「配置了 ≠ 用了」的判据:每个新检查项都要有逆样本与实跑输出,而不是仅有代码在场。详见 `docs/concepts/better-harness.md` 与 `.specify/shared/guidelines/better-harness.md`(本行只引用,不复写其维度表)。
- **自定位陷阱**:本仓同时是框架源与自己的客户运行时,「向上找最近含 `.specify/` 的祖先」式自定位在本仓**自匹配**。新检查器 MUST 只在自身已解析路径含字面 `.specify` 组件时才允许自定位,且 MUST 为**否定情形**配断言——该缺陷的表现是工作区状态被写进框架仓,而不是一个失败的测试。

## Future Evolution Suggestions

- **退出码表缺 owner(本 Feature 范围外,已实测)**:`scripts/python/` 下 `derive-utils.py` / `goal-utils.py` / `interview-utils.py` / `trigger-utils.py` 四个脚本各自重复定义同一张 `EXIT_OK=0 / [EXIT_USAGE=1] / EXIT_INPUT_ERROR=2 / EXIT_NOT_FOUND=3 / EXIT_INVALID=4` 表,而 `shared/`、`templates/`、`docs/` 三处对该表的命中数均为 **0**——即无任何 owner 文档。`skills/internal/create-team/scripts/build-summary-input.py` 另有第五套(`3=NO_MATERIAL / 4=SERIALIZED`),与四脚本的 3/4 语义相左。本 Feature 只在 FR-033 局部回避了冲突,未解决无 owner 本身。
- **无任何机器可辨条款形态的 `.md` 契约**(数量由该 spec 的 `notes/clause-form-census.md` 拥有):本 Feature 以冻结名字级基线把这笔欠账留档可见,但收敛机制不在范围内。若要让覆盖率真正趋近 100%,需要一个独立的迁移特性(定义最小可解析子集并逐批改造),其规模随 owner 声明的覆盖面而变,两个端值见该普查文件。
- **单个 bullet 内部的逐字重复无任何检查覆盖**:本轮 `requirements.md` 的 FR-003 里「量化词辖域」整段被逐字写了两次(clarify 轮折叠 `FR-003a` 时先做替换、又做追加,两步都写了同一段)。它逃过了当时**全部**结构核验——FR 计数、编号连续性、STR 双向可解析、活动标记计数、H2 序都与「bullet 内部的重复」无关。US1 检查器当前的 FR-006…FR-011 亦未覆盖它。候选检查项:同一定义行内出现长度 ≥ N 的逐字重复子串即报警。
- **一个数出现在多处、或被自己的后续编辑推翻**:本轮**连续三轮**委托评审都查出这一类实例(第一轮 5 处、第二轮 5 处、第三轮 6 处),其中一处是「文件印出的当前值被该文件自己追加的两条条款推翻**两次**」。三轮人工评审才收敛,说明这一类需要机械守卫——它与 US3 的覆盖核算、US1 的引用可解析检查同族,值得在 US1 的检查面里显式增一项「同一数值字面量出现在多份制品且无唯一拥有者声明」。
- **`Consumed by` 列的反向检查**:本轮实测该列有 7 处「点名了却未引用」,而模板的引用公约只保证**正向**可解析(`[[STR-NNN]]` → 表内一行)。反向(表内点名 → 该处确有引用)在全仓无任何守卫,本 Feature 的 US1 检查器是它最自然的落点,但未纳入 FR 以免扩大范围。
- **`命题 (Proposition)` 实体的唯一判定者关系**:Key Entities 声明「一个命题恰有一个判定者」,但无 FR 强制该唯一性;两个判定者对同一命题给出不同 verdict 时的裁决顺序亦无记录。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/053-machine-decidable-artifacts.md

## Status Tracking

- **Draft**: 规格 `requirements.md` 已产出并经 `/speckit.clarify` Mode A 解析 Feature 绑定与关键裁定;质量清单除已解析项外全绿。
- **Planned**: `/speckit.plan` 产出 `plan.md` + 设计产物(含条款语法 owner 文档的落点与形态、`run-checks` 的输出契约、覆盖核算的基线文件),宪章门控逐条通过或带论证。
- **Implemented**: 新检查器与 `run-checks` 落地并各对一份真实仓内制品只读跑通留下真实输出;`clarify-taxonomy.md` 的过渡副本已移除;每个新检查项逐项有逆样本、每个负面命题检查逐项有一次变异演练;门控扫描 total 仍为 23、violations 为 0;全量测试相对开工时冻结的名字级基线新增失败集为空。**← 当前状态**
- **Ready for Review**: `/speckit.review` 或等价评审完成,发现项已处置或已记录。
- **Completed**: 上述全部达成且无未决裁定。

## Related Specifications/Requirements

- Specification: .specify/specs/053-machine-decidable-artifacts/requirements.md
  Quality Checklist: .specify/specs/053-machine-decidable-artifacts/checklists/requirements.md

### 交叉引用(消费关系,不构成归属)

本 Feature 消费下列 Feature 拥有的既有权威,均**只引用不改写**;归属仍在各自 Feature:

| Feature | 本 Feature 与其关系 |
|---|---|
| 032 Task Complexity Rubric / 040 Token Efficiency Discipline | **归属判定的决定性先例**:同为经既有载体投递却自成 Feature,确立「投递事实 ≠ 归属事实」;040 另为本 Feature 提供 Program-First 归属声明形态(规格 STR-008 钉的字面量即其真源路径 `shared/guidelines/token-efficiency.md`) |
| 052 快速失败纪律(Fast Fail) | 消费其 `§ 判据同样覆盖机器给出的绿` 作为 FR-039/040/041 与 SC-011 的判据来源,并消费其「冻结名字级基线 + `comm -13` 差集为空」的取证形态(SC-010/SC-012,FR-027 经裁定沿用同形)。**FR-014 要求移除的是 052 期间加入 `clarify-taxonomy.md` 的过渡副本**,属偿还债务而非改写其真源 |
| 051 User-Facing Comprehension | 消费其界面类封闭集:检查器的人读输出归 **⑪ 失败如实报告**。规格全文对该纪律真源零命中,故不构成新增界面类,MUST NOT 向其封闭集增行 |
| 046 Confirmation Gate Governance | 受其门控预算约束(FR-045:total 23、整数余量 0)。本 Feature MUST NOT 新增门控停等点(FR-048)、MUST NOT 放宽被扫描文档集或调高上限 |
| 041 Goal Registry | 消费 `goal-utils.py` 的既有解析函数与 `EXIT_*` 常量(FR-030 明令不重写第二套文法、FR-033 明令复用常量原义),并在 `shared/definitions/goal-definitions.md` 增指代形。**注意**:`features/041.md:57` 声明该文件非 041 所拥有,故 US5 的改动归属本 Feature 而非 041——这正是排除「绑到 041」的实测理由之一 |
| 028 Feedback Mechanism | 本 Feature 的五处缺口由一轮 `/speckit.feedback consume` 的自省报告路由而来,经 `.specify/memory/feedback/backlog.md` 以 **carried-by-spec-053** 状态移交;FR-048 明令不新增门控停等点、不改变阶段划分或状态机,故不扩展其引擎 |
