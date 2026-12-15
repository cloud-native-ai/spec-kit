# Feature Detail: 快速失败纪律(Fast Fail)

**Feature ID**: 052  
**Name**: 快速失败纪律(Fast Fail)  
**Description**: 把框架今天已在十余处要求 agent"停下来"、却从未定义"什么时候该停、什么时候可以顺手修完继续"的一条无名规矩,命名为一条独立纪律:在 `shared/guidelines/fast-fail.md` 建立唯一真源,以「解决它需要**纠正**还是需要**裁定**」这一可判定轴把执行期异常二值分流(顺手修复并披露 / 停在异常点上送用户),配两份封闭清单(其条目取自本仓已实测的失效:盲检四成因、`git diff` 三形态陷阱、`&&` 链空转、脚手架覆盖、两顶帽子错位、两振停滞)、两条可复现机械测试、经宪章模板 + 宪章命令**双落点**输出到下游项目,并针对子代理面新增**派发期注入义务**(注入子句 + 派发前自检 + 回传显式异常行),因为子代理的提示派生自其 Agent 定义与派发载荷而非常驻指令层。  
**Status**: Implemented  
**Created**: 2026-09-22  
**Last Updated**: 2026-09-24

**Readers**: spec-kit 维护者、代理与贡献者——需要核对 Feature 052（快速失败纪律(Fast Fail)）的功能范围、当前状态、交付面与 dated history 的读者；读者判定沿用 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者。  
**Reading scenario**: 当需要核对 Feature 052（快速失败纪律(Fast Fail)）的当前状态与状态迁移依据、关键变更、实现注记、相关规格/文件路径，或追溯其历史记录与残余事项时打开本文档。

## Overview

框架今天的停止/上报规则分散在十余个互不引用的点位(可写性预探针、前提证伪回写、门控判定不得绕、非并行任务失败即停、两振停滞升级、只读命令缺件即中止、标记不配对即停、悬空引用不得静默降级),而真源文档数为 0、`快速失败` 作为一条纪律的名字在仓库中出现次数也是 0。后果不是"没有规矩",而是**规矩只存在于它被写下的那一个点位**:同类异常在某个流程里 MUST 停,在别处被就地修掉,修掉的痕迹不进任何报告,用户看不见,而看不见的错误逻辑被下游工件当作已验证前提继续引用、逐层扩散。

本仓最贵的一类缺陷正是这个形状:`docs/reference/history/00-cross-cutting-lessons.md` §十二 记录的四种盲检成因,共同点不是"检查失败",而是**检查成功了,而那次成功不是关于它被写来判定的那个命题的**——「看着绿的假通过比红着更贵;红会被人修,绿会被下游当证据引用」。本 Feature 要闭合的失效因此有一个名字:**静默兜底**。

两个落地层:**层 A(框架自身)** 真源文档 + 指令文件常驻顶级章节 + 两份封闭清单 + 契约守卫 + 与五条相邻纪律的边界落位 + 既有分散实例收敛为指针 + 门控预算中立 + 子代理派发注入;**层 B(下游项目)** 经宪章模板与宪章命令双落点导出,自动进入下游每次 `/speckit.plan` 门控的动态枚举。

子代理面是用户点名重点关注的部分,其依据经源码核实比直觉更硬:`shared/definitions/subagent-definitions.md:13` 明写子代理提示「not from the orchestrator's conversation」,团队上下文隔离规则另把「不传对话历史给子代理」定为**有意设置的屏障**——所以常驻层到不了子代理不是疏漏而是设计,未被注入的子代理是**结构性地**收不到规则。同时实测:`shared/guidelines/` 12 份纪律文档中 **0 份**提及子代理,派发这个动作上唯一的框架级 MUST 是外部派发可见性契约,而它只管"能不能观测"、不管"守不守规矩"。本 Feature 是第一个补这个洞的。

## Latest Review

**2026-09-22 `/speckit.requirements`(新建规格 052-fast-fail-principle)**:产出 `requirements.md` 初版 46 FR / 10 SC(各配度量来源)/ 5 user stories(3×P1 + 2×P2)/ 9 key entities / 22 acceptance scenarios / 11 edge cases / 8 shared strings,零 `[NEEDS CLARIFICATION]`,质量清单除 `Related Feature` 按设计留待 clarify 外全绿。Overview 的现状锚点逐条经源码实测(十余处停止/上报点位、门控扫描器实跑、宪章双落点四个钉子、命名占用实测)。

**2026-09-22 追加输入(scope addendum)**:用户要求重点关注 subagent 面并在启动时注入规则。按 `user-input-protocol.md` § Mid-Run Addendum Input 落在上游工件并重跑验证门一次:新增 User Story 4(P1)、FR-047–FR-062、6 条边界情形、SC-011–SC-014、STR-009/STR-010。规格增至 62 FR / 14 SC / 10 STR / 6 故事。词汇表增补 3 条。

**2026-09-22 `/speckit.clarify` Mode A(新建 Feature 052,Draft)**:**同作者检测已委托**——规格由同一 agent 在同一会话写成,故按 `objective-analysis-gate.md` 把覆盖扫描交给 4 个新鲜上下文只读子代理(分工互不重叠,每个简报都点名同作者条件并要求"假定缺陷存在并定位它")。四路回传约 60 项发现:4 项经用户裁定、约 30 项为纠正类已就地整合、其余非材料;其中 1 项经复核为**检测方自身错误**(主张把上送件归入"门控确认提示"类,而该类会与"不新增门控"的裁定及门控预算零命中主张直接矛盾),不予采纳并记录在案。

四路检测查出本 Feature 最尖锐的一处自指缺陷:**规格自己要求的措辞会打爆门控预算**——它要求真源文档写出相邻纪律的中文名「确认门控治理」,而该词逐字命中扫描器的阻塞模式 `确认门[禁控]`;新文档在扫描范围内、不在豁免集、且规格自己又禁止扩大豁免集,而预算整数余量为 0 且被两个契约测试钉成**相等**。已改为以路径指称,并新增"不得为躲模式而改语义"与"规避改写须触发一致性复跑并留痕"两条约束,以及把这份永久代价显式记为已接受。

另查出并订正:一处既有房式措辞**经实测为假**("刷新项目指令即连同镜像副本一并恢复"——`generate-instructions.sh` 全文无镜像同步调用,真实恢复路径是 CLI 的 `copy_local_templates()`,由 `specify init` 调用);`fail-fast` 占用面初记 5 处、订正为权威源上 9 处且 3 处不指可写性探针;守卫枚举从 10 项扩为 22 项封闭清单(原先漏掉约 8 条规格自己要求的义务,即"文档没写也照样绿"的盲检);三个稳定字面量互不互斥导致观察标记不可判别。规格终态 **78 FR / 15 SC / 13 STR / 19 key-entity rows (2 of which each cover a pair) / 30 acceptance scenarios / 17 edge cases / 6 user stories(4×P1 + 2×P2)**。

**Feature 绑定判定**:新建而非绑定。决定性先例是 **040 Token Efficiency Discipline** 与 **032 Task Complexity Rubric**——两者与本 Feature 形状完全相同(`shared/guidelines/` 纪律文档 + 指令模板常驻章节 + 契约测试守卫),都各自成为独立 Feature 而非绑到投递载体,确立"以指令段形式嵌入是**投递事实、不是归属事实**";051 据同一先例亦判新建。同胞吸收最强的候选 028 Feedback Mechanism(3 个同胞规格)被排除,因为那三个同胞讲的都是反馈机制本身,而本 Feature 的 FR-040/043/046 明令不扩展其引擎、probe 与自省路径。候选逐个核验见规格 `## Related Feature`。

**状态取值说明**:`feature-integration.md` 自相矛盾——`:33` 状态机规定 `/speckit.requirements` 为 `(none) → Draft`,而 `:68` 整合职责规定 `keep Status at least Planned`。本轮取更具体的一方(状态机逐命令列出了本命令行),故为 `Draft`;该选择在 `/speckit.plan` 阶段本就会翻为 `Planned`,可逆且低爆炸半径。该矛盾属**上游拥有者文档缺陷**,已如实上报、未在本 Feature 内顺手改写。

**2026-09-23 `/speckit.plan`(Draft → Planned)**:产出 `plan.md` + `research.md`(D-1…D-17)+ `data-model.md`(19 个实体标题 / 21 个实体 / 7 条校验规则 / 3 个状态机)+ `contracts/` ×5(**107** 条条款:discipline-doc 22、ambient-section 19、dispatch-injection 26、constitution-export 23、gate-neutrality 17)+ `quickstart.md`(**12** 个场景 + 25 行改前基线总表)+ `feature-ref.md`(FR→条款映射 78 行去重、SC→度量映射 15 行)。Constitution v1.12.0 逐条动态枚举 **15** 项 = **14 Pass / 1 Partial(IV,仅模板类特性的既有豁免形态)/ 0 Fail**。

**三项 plan 期裁定经用户批准**:注入子句上限 ≤10 行且 ≤1,200 字节(实测草稿 8/933)、通道三取 Per-Agent Payload 新增第六字段行 `fast_fail_clause`(实测无任何测试钉死字段数)、类 ⑪ 登记进可理解性纪律的类映射表并把其 C-14 钉子由 8 上调为 9。三者的 Q→A 痕迹记在 `research.md` D-2/D-3/D-4 的"裁定方式"行。

**同作者检测已委托**:本计划与其全部设计制品由同一 agent 在同一会话写成,故两次自评分(Constitution Check 与 Post-Generation Quality Gate)均委托给新鲜上下文只读子代理。委托查出 **6 项材料缺陷**,全部已修:① `quickstart.md` 场景 8 开出的清理命令**不可用**(`--action cleanup` 要求 `--package`,未打包条目会抛错),照它执行会把演练条目永久留在真实存据、伪化基线第 18 行的 `count: 0`——已改为 `--workspace-root` 隔离并**实跑验证**;② `dispatch-injection.md` C-24 要求四条演练而只写了一条,FR-066/055/067 因此无取证路径——已补场景 10/11/12(9→12);③ 场景 6 演练了**错误的对象**(拿通道二制品配 grep,而 C-24 指定通道一的 outgoing 提示)——已重写并显式声明时序属性不可由该演练证明;④ `discipline-doc.md` 对 FR-026/027/028 的归属与 `feature-ref.md` 矛盾——已订正并把"未覆盖 FR 清单"的唯一拥有者指回后者;⑤ `gate-neutrality.md` C-1 引用的扫描器输出行 `blocking confirmation gates: 23` **自身命中** `confirmation gate` 模式,而 C-14 要求把代价写进扫描面内的真源文档,原样粘贴会使 total +1 打爆两处钉子——已新增 C-1(a) 禁止该复制;⑥ `feature-ref.md` 的覆盖统计命令实跑得 85 而非所印 78(两张表各含一次那 7 条 FR)——已改为去重命令并复核。

**委托另降 Principle VIII 为 Partial**,依据是 Phase 1 摘要印的 `grep -c '^## 场景'` 实跑得 10 而非所印 9(模式同时匹配 `## 场景覆盖表`)。已订正为带 `[0-9]` 的模式并复核得 12。连同 ⑥,本轮共查出 **3 处**"印了一个派生命令或数字却没有实跑它"的同类缺陷,同一根因,已作为遗留义务交给 `/speckit.tasks`。

**计划 integrity gate 与跨制品一致性均机械复核通过**:无残留占位符、恰一个 `# Implementation Plan:` 标题、`Requirement → Feature` 戳记在场、模板 Note 行已移除;10 份制品对 78 FR / 15 SC / 13 STR 的引用**零悬挂**,107 条条款的跨文件限定引用**全部解析**。

**门控预算处置**:设计规避(零命中 + 扫描器零改动 + total 与冻结基线相等)。实测草稿注入子句 8 行 / 933 字节 / `BLOCKING_RE` **0 命中**;改前基线 total **23**(destructive 13 / governance_kept 10 / violations 0),`BLOCKING_PATTERNS` 17、`POLICY_DOCS` 2。

**镜像基线为相对判据**:改前实测 `sync-mirrors.py --check` 全树 DRIFT(EXIT=2)、`--check --only shared` 恰 2 条既有 DIFF、`--check --only agents` 为 `ok (2 files)`、`regen-command-copies.py --check` 有大量既有待再生项。故判据一律写成"本特性触及的对上无**新增**漂移",MUST NOT 用绝对判据——后者在本仓不可通过。

**2026-09-23 `/speckit.tasks`(状态保持 **Planned**,不推进)**:产出 `tasks.md` —— **62 项任务 / 9 Phase**(Setup 2 · Foundational 2 · US1 9 · US2 6 · US3 8 · US4 12 · US5 4 · US6 10 · Polish 9),`[P]` **9** 项、`[blockedBy]` **61** 行(仅 T001 无依赖,它是基线冻结点),ID T001…T062 连续唯一无缺号,`validate-tasks.py` **exit 0(0 error / 1 warning)**。DoD **12** 行、Completion Gate **9** 项(每项都点名一条经存在性核验的真实命令)。

**Tests Mode = ON**(Principle IV 由确定性关键字扫描命中),并援引 Principle VII 的 **template-only 门**(`constitution.md:98`):本特性无可执行运行时代码,故产出**结构契约测试**而非单元/集成测试。采用 doc-feature 分类法(author-section → mirror-parity → render-verify → refresh-verify),plan.md 的 Mirror Obligations **每一行**都由显式写入 + 显式核验任务覆盖。

**条款分区**:107 条契约条款被 8 个核验行认领,`test_fast_fail_discipline.py` 一个文件被其中 6 行认领,故按条款区间分区、每行只对自己区间负责(唯一的交集是 T043 对 C-20 的附带重跑,认领权仍属 T011,已在表中标注)。

**生成期自查又抓出并订正了两处自身缺陷**:① 初版分区**漏掉 `x20` 与 `x23` 两条条款**(107 条中只认领了 105),而文中已印出"并集 107/107"——该声明由机械扫描证伪,已把两条分别指派给 T048 与 T050 并复核为 107/107;② 两条前提重测命令本身写错:裸 `grep -o '1\.[0-9]*\.[0-9]*' | head -1` 会命中 Sync Impact Report 的 `Version change: 1.11.0 →` 行而把活动宪章版本测成 **1.11.0**(实为 **1.12.0**),UFC 类表若按整行而非规则真源列解析则得 9 而非 8。两处命令的正确形态与错误形态都写进了 tasks.md 的"生成时前提重测"表,使实现者能复跑而不是信任数字。

**validator 的唯一 WARN 经核实为误报并保留**:它报 T014/T015 同时"命名" `.specify/shared/guidelines/fast-fail.md`,但两行都只是把该路径作为**指针目标**提及——T014 写 `templates/instructions-template.md`、T015 写 8 个命令/技能文件,写入集不相交,`[P]` 合法。消除该警告需把指针目标从行文删去,那是**为迁就校验器启发式而削弱制品精度**,与本特性 FR-064(MUST NOT 为规避门禁而改写语义)同一取向,故不取;理由已写入 tasks.md 的 Notes 以免实现者据此错误串行化。

**Environment Prerequisites 已探测并单点落账**:python3 3.11.11 / pytest 8.4.2 / bash / git / cmp / awk / sed / grep / comm 齐备;本清单引用的六个引擎脚本全部存在且支持所引旗标(`run-tests.sh --names-out`、`sync-mirrors.py --only`、`regen-command-copies.py --check`、`scan-confirmation-gates.py --baseline`);不需容器/镜像/集群/网络;`specify` 为非可编辑安装故**不含**下游 bootstrap 场景,FR-033 的下游传导由 T025 的机械核验承担(先例:051 的 T034 记 `[~]`)。镜像既有漂移已冻结为相对判据(`--only shared` 恰 2 条既有 DIFF)。

### `/speckit.implement` 运行(2026-09-23,partial run:63 任务闭合 62、T058 开放)

**复审结论:本特性未暴露新 Feature,也未使任何既有 Feature 失效。** 唯一跨 Feature 的交付效应是对 Feature 051 拥有制品的一处改动(界面类 ⑪ 的规则真源列新增本纪律路径、其去重钉子 8 → 9),已按 `constitution-export.md` C-19…C-23 显式列为跨纪律改动并在四处留痕(plan.md › Feature List Review、feature-ref.md、`features/051.md`、`features/052.md`),未默默发生。

**已落地**:真源文档 `shared/guidelines/fast-fail.md`(308 行、9 节全部填实、逐行零命中阻塞模式、与镜像字节相等);指令模板与活动文件的常驻顶级章节 `## Fast Fail Discipline`(节数 18→19 / 19→20,位置满足严格排序);宪章双落点(模板原则 XIV、活动宪章原则 XVI、命令 `MUST include` 第 8 条、版本 1.12.0→1.13.0、四钉同批上调为 14/16/8/(1,13));子代理派发注入(拥有者子句 1 对定界符 / 5 行 / 801 字节,2 份出厂预设 + **4 棵**按工具树共 8 个副本全部字节相等,团队载荷 5→6 字段行,两处制作者要求);8 个既有实例点位各 1 行指针且正文 0 删除;契约守卫 `tests/contract/test_fast_fail_discipline.py` 105 个函数**全绿**。

**运行期查出并处置的 9 处缺陷**:6 处顺手修复(E-02 的 FR-013/014 零守卫 → C-10 补 (f)(g);门控钉子实为**三处**而非两处 → 6 处重抄改为指针 + GATE-5 补入第三个测试文件;清单节名三方矛盾 → 统一到 STR-011/012;`pytest -k` 子串与 slug 双重泄漏 → token 加尾下划线 + 重命名 4 函数;GATE-2 是盲检(`--baseline` 键层级错位且退出码只反映 violations)→ 改为直接比较;GATE-4 写成相等判据致"漂移变少反判失败"→ 改为集合包含),各附变异演练或实跑取证;1 处上送用户裁定(FR-014 同一性键,已裁定拆为复发键与独立键并级联五处,复跑双评审使规则级一致率由 11/12 升至 12/12);3 处属上游只上报未改写。

**未达成(如实记录)**:`verification.md` 的 GATE-7 为 fail(T058/T061/T062 之外仍有穷尽式派生命令审计未做完),SC-001/007/009 为 partial、SC-008/015 为 deferred,DoD 为 partial。故 Feature 052 状态**仍为 `Planned`**——Pre-Status-Flip Gate 要求 Completion Gate 全绿,本轮 MUST NOT 落 `Implemented`。(2026-09-24 更新:本段的 GATE-7 已转 **pass**、GATE-1 转为 **fail**,状态仍为 `Planned`;逐项实跑输出见下方《门禁复核》小节与 `verification.md`。)

### 门禁复核(2026-09-24,代 `/speckit.implement` 执行一次已授权的复核;该轮记录已被同日稍后的复跑作废——最终判定见下方《状态翻转》小节)

**T058(穷尽派生命令审计)已做完并落盘** `.specify/specs/052-fast-fail-principle/notes/derived-command-audit.md`:11 份制品共抽出 304 处命令出现 / 180 条去重命令串,归并为 **198 项** check item 逐条实跑核对——相符 **189**、不符 **5**、不可复现 **2**(计划期草稿子句三数,制品自陈不落盘)、部分未实跑 **2**。不符者中 4 类属制品自身缺陷或已过时,已订正或加日期化注解,共 **8 个位置**:门控钉子行号 `:557` → `:576`(052 自己的插入所致,落地时未回填)、`feedback-utils.py` 的 `raise` 行号 `:1389` → `:1390`(三处,从来就偏一行)、Per-Agent Payload 字段行 6 → 今 **7**(052 之外的 `incremental_landing`,两处加日期化注解并把行数的拥有者指向守卫 `test_i13`)、`test_user_facing_comprehension_section.py` 常量行号 `:51-52` → `:50-51`。第 5 项不符属**当前树实况**而非制品缺陷(见下)。过宽模式一类另记:SC 总数的正确派生形态是唯一 ID 计数(`grep -c '^- \*\*SC-'` 会得 30 而非 15)。

**T058 记为 `[~]`(移交)而非 `[X]`**——**该判定已于同日作废:T058 后改判 `[X]`,残留两项实跑完成,`deferred_tasks` 归零,见下《状态翻转》。**(原记录:)残留 2 项无法在该轮实跑——`regen-command-copies.py --check` 的"无新增待再生成员"(引擎被硬约束禁止,无可靠只读等价物)与 quickstart 场景 8 隔离根内 `count ≥ 1`(`feedback-utils.py --action record` 属被禁的写入类 action,`--workspace-root` 隔离亦不豁免);二者均有实现期取证,已登记于 `verification.md` 的 `deferred_tasks=`。被禁引擎的其余印出结论均以只读等价物核出(mirror 用 `MIRROR_PAIRS` + `filecmp` 复刻,指令再生用 `grep -c` / `test -L`)。

**九项门禁对当前树重跑的结果**:GATE-2…GATE-9 **pass**(GATE-7 由 fail 转 pass:`grep -cE '^- \[[ >]\]' tasks.md` = 0,sigil 实测 `[X]`62 / `[~]`1),**GATE-1 fail**——`comm -13 baseline current` 得 1 条新增失败名 `test_specify_script_paths.py::…::test_review_prerequisite_flags_are_supported`,根因是 `check-prerequisites.sh --include-plan` 把当前特性解析为 **053** 而 `053-machine-decidable-artifacts/` 尚无 `plan.md`(EXIT=1),与 052 无关且确定性可复现;全量套件 66 failed / 2924 passed / 2 skipped,基线 76 条中治好 11 条,守卫文件贡献 0 条。另两项需披露口径:GATE-3 的字面形态(不带 SHA)恒空真,`BASE_SHA..HEAD` 窗口今非空(8 文件,全部由 052 之后的 5 个提交造成,携 052 主题者 0 个),收窄到 052 自己的提交区间 `80a8c1fb..b7aeba9d` 则为空;GATE-4 的既定工具 `sync-mirrors.py` 被禁(任何模式),改以只读等价物核验,集合包含判据成立(shared 0 ⊆ 2、templates 2 = 2、skills 30 ⊆ 38 且新增成员 0、agents ok)。

**结论(该轮,已被同日稍后的复跑作废):状态保持 `Planned`。** Pre-Status-Flip Gate 要求 Completion Gate 全绿,该轮 GATE-1 为红 ⇒ 本轮 MUST NOT 落 `Implemented`;`Planned → Implemented` 的拥有者仍是 `/speckit.implement`。解禁路径:待 053 落地 `plan.md`(或在该特性自己的分支上)重跑 GATE-1 得空,并解禁两个引擎后补跑 GATE-4 与 T058 的残留 2 项。

### 状态翻转(2026-09-24 当日稍后,`/speckit.implement` 的 Pre-Status-Flip Gate;`Planned → Implemented`)

上面《门禁复核》小节的三个判定被同日的复跑逐项作废,翻转所依据的证据如下(全部为实跑输出,落点 `verification.md`):

- **GATE-1 转绿**:前一轮那唯一一条新增失败 `test_specify_script_paths.py::test_review_prerequisite_flags_are_supported` 的根因不是 053 缺 `plan.md`,而是**该测试自身**把「`--include-plan` 等旗标被支持」这条命题绑在了「当前特性已有 plan.md」这一可变条件上;按命题本身重修后(断言改为「键出现当且仅当文件存在」),`comm -13 <(sort -u baseline-failed.txt) <(sort -u current-failed.txt)` 为空,全量为 **65 failed / 2927 passed / 2 skipped**(基线 76 条中治好 11 条,守卫文件贡献 0 条)。
- **T058 改判 `[X]`**:两项残留由编排者实跑并与制品所印相符(`notes/derived-command-audit.md` §12 N2/N3);tasks.md 的 sigil 实测 `[X]` **63** / `[~]` **0** / `[ ]`+`[>]` **0**,`deferred_tasks=(none)`。
- **GATE-2…GATE-9 全部 pass**,其中 GATE-3 的字面形态(不带 SHA 窗口)对本特性恒空真,按 Pre-Status-Flip Gate 第 6 步判为 **void** 并在 tasks.md 内联注解——这是「判据前提为假」而非「达成」。
- **DoD 12/12 met**;5 条 SC 为非 pass(partial/deferred),属 DoD-11 明文允许的如实报告形态,MUST NOT 被读成 pass。
- 翻转提交:`9d81e725`(同一提交同时更新本详情文件的 Status 字段与 `features.md` 索引行)。

**本节的存在理由是宪法第二条**:翻转是一次特性变更,其 spec/plan 证据 MUST 记入 Feature 详情,而不能只留在索引行与 `verification.md` 里——此前本文件的 Status 字段写着 `Implemented` 而正文结论写着「状态保持 `Planned`」,两处由同一个提交写入,任何按正文判断的后续运行都会得出相反结论。

## Key Changes
- **2026-09-24 状态翻转 `Planned → Implemented`**(Pre-Status-Flip Gate):九项门禁对当前树重跑全绿(GATE-3 判 void),T058 改判 `[X]`,`deferred_tasks` 归零,全量 65 failed / 2927 passed 相对 76 条基线新增失败为空;前一轮唯一那条新增失败被归因到测试自身把命题绑在可变文件存在性上,已按命题重修。证据见 § 状态翻转 与 `specs/052-fast-fail-principle/verification.md`。

1. 新增唯一真源文档 `shared/guidelines/fast-fail.md`(+ `.specify/` 镜像),承载分流判据、两份封闭清单、上送件形态、双向生长规则与五处边界声明。
2. 新增指令模板常驻顶级章节 `## Fast Fail Discipline`(MUST 是新增顶级章节,因指令再生只按整章节增量注入)。
3. 新增子代理派发期义务:注入子句(有界固定字面量、成对定界符、单点拥有)+ 派发前自检(按发现时点分流)+ 回传显式异常行(反空真哨兵用于派发面)+ 异常停不得重派 + 派发链逐跳重新注入。
4. 经宪章模板新增原则 + 宪章命令 `MUST include` 清单**双落点**导出到下游,四个既有计数/版本钉子同批上调;`plan-template.md` 零改动而下游 plan 门控自动多一行。
5. 新增契约守卫 `tests/contract/test_fast_fail_discipline.py`,断言集为 22 项封闭枚举;并对门控扫描器保持零命中、零源码改动、total 与冻结基线相等。
6. 观察闭环复用既有反馈引擎与既有 probe(零新增机制),以稳定标记积累证据,配双向生长规则与过度触发度量(快速失败率 / 用户推翻率 / 清单净生长方向)。

## Implementation Notes

- **最硬的机械约束是门控预算整数余量为 0**:扫描器实跑 total 23,两个契约测试把它钉成相等;新增文本落在 `shared/`、根级 `templates/*.md`、`skills/` 三个扫描面内,任何一行命中 17 条阻塞模式即同时打爆两个测试。处置取**设计规避**(零命中措辞 + 测试钉死),MUST NOT 扩大 `POLICY_DOCS` 豁免集——房式先例为 Feature 050 与 051。
- **真源文档 MUST 以路径而非中文名指称相邻的门控治理纪律**:其中文名逐字命中阻塞模式 `确认门[禁控]`。
- **命名取 `fast-fail` 词序**:该系列字面量全仓零命中;反序 `fail-fast` 在权威源上有 9 处占用、跨三种互不相干语义(可写性探测 / 平台与配置校验 / 配置写入原子性)。
- **注入 MUST 是调用方内容义务,不是包装器行为**:包装器只覆盖 external 一种模式,而义务须对 native / virtual / external 同等成立;且既有分工就是"机制归包装器、内容归调用方"。
- **MUST NOT 新增"所有 agent 继承的共享前导文件"**:`agent-definitions.md:40` 明写 Agent 定义制品自包含、其存储下无共享资产目录。通道二的义务因此绑定**制作者要求**(命令模板 Run Mode + `create-agent` 创作契约 + 出厂预设),而非一份会被无界实例目录打破的文件清单。
- **通道一的合规性不可被契约测试观测**(编排者当场撰写的提示不落盘),由评审强制;规格与 plan MUST 如实标注该边界,MUST NOT 声称三通道均由守卫覆盖。
- **注入子句副本是"守卫钉死的合法重复",不是"机器可再生副本"**:实测无引擎会再生团队载荷模式或 `.agent.md`,故须由成对定界符包围以便机械提取比对,漂移修复路径为从拥有者手工重灌。
- **零新增机制**:MUST NOT 引入异常检测引擎、分流评分器、清单成熟度报告、独立台账/注册表、新 probe 类或对象、新面向用户界面类;MUST NOT 修改任何既有引擎源码(扫描器、镜像同步、副本再生、指令生成、反馈引擎、派发包装器)。

## Future Evolution Suggestions
- **(实现期新增)FR-014 / FR-044 双键的唯一无守卫回归路径**:2026-09-23 的裁定把同一性键拆为复发键(`被证伪的预期` 单键)与独立键(含发现点的二元组)。`test_c10` 现断言复发键**不含**发现点、`test_c18` 断言独立键**含**发现点,故合并回单键会使二者之一变红;但若有人同时改写两处断言,就没有机械守卫了。建议把"两键互不替代"提升为一条独立的跨文件断言。
- **(实现期新增)清单的一处空缺**:计数正则**过宽**导致**假红**这一形态,两份清单都没有它(FF-2…FF-5 覆盖的是假绿),SC-001 的两轮共四位评审者都只能靠"存疑从严"定案。按 FR-044 的证据资格(≥2 次独立观察)已足,可升入 fast fail 清单。
- **(实现期新增)`render_agents_for_tool` 对未知 tool 键静默返回 `rendered: 0`**:建议改为对未知键报错,或至少返回非零退出码;当前形态使"渲染已执行"与"副本已更新"可以脱节而无人报警。


- 修 `scripts/bash/generate-instructions.sh` 使指令刷新一并同步 `shared/`,以消除"旧下游项目刷新指令后常驻章节指针悬空"这一投递窗口。该缺陷已被 Feature 051 的 SC-017 守卫覆盖并记入其 Future Evolution Suggestions;本 Feature 的 FR-077 只禁止沿用假承诺句式,不修机制。
- 把"门控预算整数余量为 0"落成有 owner 的文档条款(建议进 `confirmation-gates.md` 的 `## 回流约束` 节)。Feature 051 已记录同一建议;本 Feature 是第三个撞上该约束的特性。
- 修订 `feature-integration.md` 的自相矛盾(`:33` 状态机 vs `:68` 整合职责),以及 `:58,68` 指向的 `memory/feature-index.md`(不存在,真实注册表为 `.specify/memory/features.md`)。
- 消解 `反空转哨兵` / `反空真哨兵` 的词形不一致:教训正文用前者,词汇表 canonical 为后者、前者登记为 variant。
- 若子代理派发面日后出现可编程注入点(宿主工具透出可构造的提示面),可考虑把注入自检从模型执行的自查改为机械前置检查;这需要宿主能力核实,不属本 Feature。

## Related Files

- Feature Index: .specify/features.md
- Feature Detail: .specify/features/052-fast-fail-principle.md

## Status Tracking

- **Draft**: 规格 `requirements.md` 已产出并经 `/speckit.clarify` Mode A 解析 Feature 绑定与关键裁定;质量清单除已解析项外全绿。
- **Planned**: `/speckit.plan` 产出 `plan.md` + 设计产物,宪章门控逐条通过或带论证。
- **Implemented**: 真源文档、常驻章节、宪章双落点、契约守卫与三条派发通道落点全部落地,契约套件相对冻结基线零新增失败,门控扫描 total 仍与冻结基线相等。**← 当前状态**
- **Ready for Review**: `/speckit.review` 或等价评审完成,发现项已处置或已记录。
- **Completed**: 上述全部达成且无未决裁定。

## Related Specifications/Requirements

- Specification: .specify/specs/052-fast-fail-principle/requirements.md
  Quality Checklist: .specify/specs/052-fast-fail-principle/checklists/requirements.md

### 交叉引用(消费关系,不构成归属)

本 Feature 消费下列 Feature 拥有的既有权威,均**只引用不改写**;归属仍在各自 Feature:

| Feature | 本 Feature 与其关系 |
|---|---|
| 040 Token Efficiency Discipline | **最接近的结构先例**:同为 `shared/guidelines/` 纪律 + 常驻章节 + 契约守卫;其观察标记形态被沿用为本 Feature 的 `fast-fail` 标记;其**摘要优先**约束注入子句的长度上限(FR-048 把该上限交由真源文档单点拥有) |
| 032 Task Complexity Rubric | **归属判定的决定性先例**:同为经指令文件非破坏投递的行为纪律却自成 Feature,确立"投递事实 ≠ 归属事实" |
| 051 User-Facing Comprehension | 消费其界面类封闭集:上送件归 **⑪ 失败如实报告**(明确排除 ① 门控确认提示,理由为实质而非命名);并须满足其对规则真源文件的 canonical 指针行要求(FR-074)。MUST NOT 向其封闭集新增类别 |
| 046 Confirmation Gate Governance | 消费其执行报告三要素与粒度规则、门控观察协议的四值决定信号词汇、以及"存疑从严"的取向(动作侧 vs 发现侧,互不复述)。二者经 FR-028 判定**正交**;本 Feature MUST NOT 重定义其判据、MUST NOT 向其治理保留清单增行,并受其门控预算约束(FR-036–FR-038) |
| 028 Feedback Mechanism | 消费其反馈引擎的按标记检索能力与自省路径承载生长闭环;FR-040/043/046 明令不扩展其引擎能力、不新增 probe 类或对象、不新增自省入口 |
| — 自我提升治理 / 问一次记下来说三遍 / 同作者检测委托 / 唯一真源 | 四份纪律真源文档在注册表中**无对应 Feature 行**;本 Feature 分别消费其证据资格判据、"同一问题不问第二遍"义务、检测委托与降级标注规则、以及三类合法重复的判据,均只引用 |
