# Requirements-Quality Checklist: Gitignore Discipline（忽略纪律）— 规则层、流程、守卫与范围闭合的高风险复核

**Purpose**: 检验 Feature 125 需求文本（`requirements.md`）的**写作质量**——委托原文与 `@.gitignore` 字面的保真边界是否可复算、宪法双落地与计数钉值是否自洽、instructions 四阶段流程是否完整无歧义、owner 页单一定义点与既有 owner 边界是否封界、`gitignore-gate.py` 封闭文法与降级语义是否可判定、封闭五项例外与 `git add -f` 授权四字段是否可判定、守卫红/绿反例集是否完整、镜像/模板/init 分发与自托管是否闭合、既有 owner 零改写与既有守卫不削弱是否可测、Closed-Set Claims 五要件是否成立、依赖与前提是否一致。每一条都是对需求文本（或它点名的契约条款 / 假设条目 / 前提行）的提问，**不是**对实现行为的检验：凡只有跑一遍产品才能回答的条目，本身就是本清单的缺陷。
**Created**: 2026-12-14
**Feature (Requirement Scope)**: Feature 125 Gitignore Discipline（忽略纪律）— `.specify/features/125-gitignore-discipline.md`（status: **Planned**）。本清单位于 `/speckit.implement` 之前，按 Feature Integration Protocol（`/speckit.checklist` 仅在 implement 之后才发起 `Implemented → Ready for Review`）不发起状态迁移、不编辑 registry 两载体。
**Requirements (What)**: [../requirements.md](../requirements.md) — 本轮机械读数（2026-12-14，`validate-requirements.py`，逐字输出见 `../test-evidence/checklist-gates.txt`）：`status: ok`，**368 行 / 33 definition rows / 2 shared strings / 0 error / 0 warning**，`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` 全 pass。程序计数（`../test-evidence/checklist-spec-readings.txt`）：**23 FR**（FR-001…FR-023）、**10 SC**（SC-001…SC-010；`Path: final` 3 / `supporting` 7）、**6 用户故事**、**14 条 Edge Cases**、**14 条 A 裁定**（A-01…A-14）、**10 行 Runtime Stack**（RS-001…RS-010）、**6 条 Execution Premises**（EP-001…EP-006）、**11 条澄清问答行**（两场会话 5 + 6）、**2 个共享字面量**（STR-001 = `git check-ignore`、STR-002 = `git add -f`）。
**Specifications (How, context only)**: [../plan.md](../plan.md)（Constitution Check 25 行 / Decision Tensions T-001…T-003 / PA1…PA10 / Expected Artifact Set 33 成员 / Fact Impact Sweep 12 事实标题，affected 4 test files / 6 fact entries / Execution Premises 6 行全部 verified）、[../tasks.md](../tasks.md)（**30** 任务行 / 9 相位 / Tests Mode ON / GATE-1…GATE-5 / 绿点 24 条款）、[../contracts/](../contracts/)（**5 文件 / 24 条款体**：input-and-verbatim C-01 / governance-landing C-02…C-07 / gate-interface C-08…C-13 / owner-page-rules C-14…C-19 / guard-and-wiring C-20…C-24）、[../data-model.md](../data-model.md)（E-1…E-11 / I-01…I-10 / V-01…V-12）、[../quickstart.md](../quickstart.md)（S-1…S-4）、[../feature-ref.md](../feature-ref.md)（FR→条款 23 行 / SC→证据 10 行）——**只**用于暴露需求的缺口、歧义与冲突，**从不**为它们自身打分。
**Readers**: 按 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者判定——需要决定「本需求集能否从 checklist 放行进 implement」的框架维护者与 implement 操作者；不新建读者基准。
**Reading scenario**: 复核者打开本文件，决定三件事：(1) 哪几条需求缺陷必须在 implement 之前修掉；(2) 哪些项可登记为「已裁定、由下游承载」（裁判归 Clarifications 与 plan / 契约）而放行；(3) 哪些项因判据依赖尚未落地的机制（守卫模块、冻结基线、fresh init fixture）而保持观察。按条末的 `[Req §…]` / `[C-…]` 锚回到正文逐字核对。
**Focus / Depth / Audience**: Focus = 阶段简报点名的十簇高风险面——(1) 委托原文保真与 `@.gitignore` 字面；(2) 宪法双落地与计数钉值；(3) instructions 四阶段流程完整性；(4) owner 页单一定义点与边界；(5) `gitignore-gate.py` 封闭文法 / 退出码 / 降级；(6) 例外封闭五项与 `git add -f` 授权四字段；(7) 守卫红/绿反例完整性；(8) 镜像 / 模板 / init 分发与自托管；(9) 既有 owner 页零改写与既有守卫不削弱；(10) Closed-Set Claims 五要件——另按方法论补一簇依赖、前提与假设闭合（共 11 类）。Depth = **Standard**（阶段简报固定了覆盖簇、未追加深度；本文件 40 条在方法论软上限 40 之内）；Audience = **Reviewer**。技能 §2 的三个意图澄清问题被阶段简报的显式覆盖清单预答，未再询问；无用户指定条目需合并。
**Detection path**: same-author 条件**不成立**——`requirements.md` / `plan.md` / `tasks.md` / `contracts/` 由本无人值守 SDD 线内相互独立的阶段执行体（U1–U4）撰写，本执行体未撰写所分析的任何制品；按 `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires 的「制品早于本会话 / 作者不同」分支，门不触发，未派发 fresh-context 检测代理。缺口扫描由本执行体直接完成；可机械核对的前提（FR / SC / 用户故事 / Edge / A / RS / EP / Q / 条款 / 任务 / PA / EAS / 绿点）均以程序读数当场取证，见 Notes 与 `../test-evidence/checklist-spec-readings.txt`。

**Note**: 由 `/speckit.checklist` 按 `.specify/skills/internal/create-checklist/SKILL.md` 生成；方法论 owner 为 `.specify/shared/guidelines/checklist-methodology.md`，结构模板为 `.specify/templates/checklist-template.md`。勾选一条的唯一依据是**需求文本本身**（或该条目点名的 owner 行 / 契约条款 / 假设条目）给出了答案；答「否」产出的是对 `requirements.md` 的 finding，不是一条实现任务。本文件是 checklist 阶段的**新增 dated 文件**；requirements 阶段的 `checklists/requirements.md` 是历史记录，不被刷新或改写。预实现 checklist 不发起状态迁移、不改 registry 两载体（状态保持 `Planned`）。

## 一、委托原文保真与 `@.gitignore` 字面 (Requirement Clarity & Traceability)

- [ ] CHK001 - 「派发简报 §1」作为逐字比对的 canonical 参照物是否持久可寻——该简报位于受制裁临时根（`.specify/.tmp/sdd-loop/tmp/125-gitignore-discipline/brief-requirements.md`），临时载体清理后复核者拿不到参照原文；需求是否声明一个持久副本或指纹（哈希 / 字符数摘要）作为复算锚？ [Clarity, Dependency, Req §FR-001, Req §SC-008, C-01]
- [ ] CHK002 - 「逐字承载」的比较载荷边界是否写明——`User description: "…"` 的引号与前缀、末尾句点、首尾空白是否在被比较的 182 字符窗口之内，还是完全依赖默契约定？ [Ambiguity, Measurability, Req §FR-001, Req §SC-008, C-01]
- [ ] CHK003 - 委托转述的保真义务面是否划定——FR-001 只要求 `**Input**` 逐字并援引 Commission Fidelity（宪法 XXV），那么其他下游文本（Overview、Edge Cases、摘要）转述委托时是否需要保真台账，或至少必须保留 `@.gitignore` 原词？ [Coverage, Consistency, Req §FR-001, Req §A-01, C-01]

## 二、宪法双落地与计数钉值 (Requirement Clarity & Consistency)

- [ ] CHK004 - 宪法原则的必备要素是否以可判定的封闭清单写明——权威载体、硬禁止、两个校验点、`confirmation-gates` 指针、owner 页路径指针、零新机制句，且显式禁止枚举五项例外与复述规则表——让「只承载原则与指针」的检查不靠推断？ [Clarity, Measurability, Req §FR-002, Req §FR-003, Req §FR-004, Req §SC-001, C-02]
- [ ] CHK005 - 两侧编号与标题的约定是否一致——live `XXVI.` / template `XXV.`、守卫按标题集合 numeral-agnostic 匹配、标题逐字 `Gitignore Discipline (忽略纪律)`（半角括号）——在 FR-002、US1 场景与 Clarifications 之间是否存在任何一处仍允许共用同一编号或全角括号？ [Consistency, Req §FR-002, Req §User Story 1, C-02]
- [ ] CHK006 - 原则块的 house 结构约束（冒号结尾 claim、3–6 条 MUST bullet、行宽 <100 字符、`Rationale:` 1–4 句、`BLOCKING_RE` 零命中）在需求层是义务还是只在契约层成立——若只在契约层，需求文本是否能独立判定「结构合规」？ [Measurability, Req §FR-002, C-03]
- [ ] CHK007 - 钉值更新的范围是穷举还是示例——FR-020 点名 `test_constitution_double_landing.py`、`test_fast_fail_discipline.py` 与 `manage-constitution` MUST-include 清单，但其他已钉断言（如表 / 节计数字面量、MUST-include 计数）也会随本变更失效；谁负责发现剩余受影响钉值，FR-020 的列举是否会被读成封闭集？ [Completeness, Coverage, Req §FR-020, Req §SC-004, C-06]
- [ ] CHK008 - 对既有陈旧钉值的处置是否给出规则——若某钉值在改动前已与 HEAD 事实不一致（如清单计数落后），本线应把它按新事实重钉，还是视为范围外；这种修正是否仍被承认为「既有断言不削弱」？ [Consistency, Ambiguity, Req §FR-020, Req §SC-007, C-24]

## 三、instructions 四阶段流程完整性 (Requirement Completeness & Clarity)

- [ ] CHK009 - 「MUST NOT 复述其他 owner 的规则表 / 阈值 / 枚举」是否有可判定的边界——何种措辞算「摘要」、何种算「复述」，需求文本自身是否给出机械判据（例如 owner 页 `##` 标题不得出现、`BLOCKING_RE` 零命中），还是完全依赖契约的补充？ [Ambiguity, Measurability, Req §FR-005, C-04, C-05]
- [ ] CHK010 - 「所有提交产出流程（命令、无人值守机制与收口）」的成员集合是否封闭或可枚举——哪些命令与机制属于产生提交的流程，一个跳过暂存前门控的流程是否可被判不合规？ [Coverage, Completeness, Req §FR-008, Req §FR-014]
- [ ] CHK011 - 「本次声明的意图交付物集合」在需求层是否有定义——谁在何时以何种载体声明意图交付物，该声明与门控输入选项（`--intended` / `--intended-file`）是什么关系，非脚本调用方如何留下可复核的声明记录？ [Clarity, Gap, Req §FR-006, Req §FR-008, Req §FR-014, C-10]
- [ ] CHK012 - 阶段四的触发边界「工作项结束」是否定义——是按阶段、按提交、按会话还是按运行收口，保留证据时「明确说明保留原因与可被下一回合找到的位置」由谁复核？ [Ambiguity, Req §FR-009, C-16]
- [ ] CHK013 - 四阶段之间的转移语义是否一致——意图交付物是否跳过阶段二写入前校验，被 `.gitignore` 匹配但同时声明为意图交付物的路径是否仍须授权才能暂存（FR-008 两句话与 FR-014 判定序是否给出同一读数）？ [Consistency, Req §FR-005, Req §FR-007, Req §FR-008, C-11, C-19]

## 四、owner 页单一定义点与边界 (Requirement Consistency & Measurability)

- [ ] CHK014 - 「完整规则正文的定义点计数 = 1」是否可操作定义——以 owner 页的 `##` 标题集合作为「正文出现」的判据，是否会让不含这些标题的改写式重复绕过计数；需求是否把该口径写明而非只在契约出现？ [Measurability, Ambiguity, Req §FR-010, Req §SC-005, C-05, C-14]
- [ ] CHK015 - clarify 之后 FR-010 的落点措辞是否仍读作开放选项——正文说 owner 页落点「由 clarify/plan 裁定」而 Clarifications 已裁定并固定为 `shared/guidelines/gitignore-discipline.md`；需求是否说明哪段文本对 implement 读者具规范效力？ [Consistency, Ambiguity, Req §FR-010, Req §A-02, C-05]
- [ ] CHK016 - 既有 owner 页的允许编辑集是否封闭且「指针可解析」是否可判——「需要交叉引用时只做指针加法」与「唯一强制的既有 owner 页编辑是 artifact-commit-step.md 一行指针」是否同指一个封闭集合，该行是否必须点名 owner 页路径与门控调用，既有正文零改写是否以字节级为准？ [Conflict, Consistency, Req §FR-011, C-17, C-22]

## 五、`gitignore-gate.py` 封闭文法、退出码与降级 (Requirement Clarity & Consistency)

- [ ] CHK017 - 候选路径的输入有效条件（非空、仓库根相对 POSIX、无前导 `/`、无 `..`、不以 `/` 结尾）是否进入需求文本——若只在 plan 契约中，FR-014 的「输入错误退出 2」是否有一个需求可追溯的错误集合？ [Completeness, Traceability, Req §FR-014, C-10, C-13]
- [ ] CHK018 - 两动作的调用面与退出码域是否在需求层封界且可区分——动作 / 选项封闭集与只读零写盘形态（含「具体旗标拼写由 plan 定稿」的授权边界）是否允许实现阶段增删动作而不回改需求；非 git 显式降级（`non-git` / exit 2）与其他输入或环境错误同用 exit 2，调用方如何从契约输出区分两者，是否明确两者都不得在 stdout 产生放行判决？ [Consistency, Ambiguity, Req §FR-014, Req §FR-017, C-08, C-09, C-10, C-13]
- [ ] CHK019 - 非 git 降级后的流程行为是否定义——当 `check-ignore` / `classify` 以 exit 2 降级时，流程是阻断暂存 / 提交还是继续按「仅使用受制裁根 / 声明规则」推进，降级声明应落在什么载体上（stderr、session 记录还是阶段证据）？ [Coverage, Gap, Req §FR-017, Req §SC-006, C-13]

## 六、例外封闭五项与 `git add -f` 授权四字段 (Requirement Consistency & Coverage)

- [ ] CHK020 - 「封闭的五项例外」与「至少包含以下五项」是否自相矛盾——「至少」是否允许在 owner 页之外再增第六项，clarify 的「不增不减」是否已把该词收起，需求文本的规范读法应当唯一？ [Conflict, Consistency, Req §FR-015, C-15]
- [ ] CHK021 - 原子写临时文件的判据是否可判定——「点号前缀或临时后缀」是否有封闭清单，「同一操作内」的边界如何判定，且「未清理的残留即违规」是指残留一经存在即违规（即使未入暂存），还是仅当其成为暂存候选时按普通路径判决？ [Ambiguity, Consistency, Req §FR-015, Req §Edge Cases, C-13, C-15]
- [ ] CHK022 - 例外 (2)「库 / OS 管理的临时目录（含构建工具 staging）」与 Edge Cases「构建产物与缓存目录 MUST 被 `.gitignore` 覆盖」是否冲突——仓内未被忽略的构建 staging 目录适用哪一条？ [Conflict, Coverage, Req §FR-015, Req §Edge Cases, C-13, C-15]
- [ ] CHK023 - 「带日期 / 版本化的记录（evidence、verification、review、history 等）」的成员判据是否封界——判定依据是文件名日期、目录位置还是内容标记，「等」是否打开封闭集；被宽 pattern 误伤时「修正规则或走授权」由谁选择？ [Clarity, Completeness, Req §FR-015, C-15]
- [ ] CHK024 - 授权记录的效力门槛是否可判定——「有权裁定」除可解析路径 + 字面出现外还有什么条件，`user:` 授权是否必须引用可复核的用户原文 / 指针，同一 `path` 多条记录是否有效？ [Ambiguity, Measurability, Req §FR-015, Req §A-08, C-12]

## 七、守卫红 / 绿反例完整性 (Acceptance Criteria Quality & Coverage)

- [ ] CHK025 - 守卫最小集与 Edge Cases 的关系是否写明——否定模式、嵌套 `.gitignore`、`.git/info/exclude`、含空格 / 非 ASCII 路径、worktree / submodule（`.git` 为文件）是 FR-013 的必需断言，还是仅为无追溯义务的备注？ [Coverage, Traceability, Req §FR-013, Req §Edge Cases, C-20, C-21]
- [ ] CHK026 - 「确定性」是否有可复算判据——同输入两次运行输出一致、无网络、无写盘、不依赖时间或随机值，这些在需求层是否点名，还是只在契约中成立？ [Measurability, Req §FR-013, C-21]
- [ ] CHK027 - 红 / 绿用例是否逐项给出预期判决与退出码——FR-013 (a)–(e) 与 clarify 追加的例外 / 边界 / 结构断言是否覆盖已跟踪命中（FR-016）、无效授权 / 自我授权等负例，缺失的组合是否被声明为有意豁免？ [Completeness, Consistency, Req §FR-013, Req §FR-016, Req §SC-002, Req §SC-003, C-20, C-21]
- [ ] CHK028 - 「既有守卫断言不削弱」与「相对冻结基线零新增失败」是否可判定——「不削弱」以测试名集合、断言计数还是 diff 形态判定，冻结基线是哪份制品、何时冻结、由哪个 owner 拥有，是否在需求里点名？ [Measurability, Dependency, Req §FR-012, Req §FR-020, Req §FR-023, Req §SC-007, C-24]

## 八、镜像 / 模板 / init 分发与自托管 (Requirement Coverage & Consistency)

- [ ] CHK029 - 框架源落地集合是否封闭——FR-019 列举模板、owner 页源与「必要的 gitignore 模板调整」，但本线同样编辑的 `shared/workflow/artifact-commit-step.md` 与 `skills/internal/manage-constitution/SKILL.md` 是否仅由 FR-011 / FR-020 约束，FR-019 的破折号列举应读作穷举还是示例？ [Coverage, Consistency, Req §FR-019, Req §FR-011, Req §FR-020]
- [ ] CHK030 - 「必要的 `templates/gitignore-specify-template` 调整」的触发条件是否定义——只在新增运行期目录时触发，还是既有规则需收紧时也触发；模板与已安装 `.specify/.gitignore` 的同趟 byte-identical 义务是否在该条内一并写明？ [Clarity, Ambiguity, Req §FR-019, Req §FR-012, C-07]
- [ ] CHK031 - 「fresh init fixture 项目收到 … owner 页（或指向）」是否可判定——什么形态的「指向」足以满足接收义务，SC-004 与 FR-019 对同一措辞的宽严是否一致（是否会因「或指向」而弱化为可选项）？ [Ambiguity, Consistency, Req §FR-019, Req §SC-004, C-06]
- [ ] CHK032 - 自托管闭合的检查面是否完整——FR-023 要求 live 宪法与 instructions 同源 / 镜像一致，是否也覆盖 live 侧 `manage-constitution` 技能与 shared 镜像的一致；刷新不得丢失既有节的判据是否写明？ [Completeness, Coverage, Req §FR-023, Req §FR-005, Req §FR-019, C-24]

## 九、既有 owner 页零改写与既有守卫不削弱 (Requirement Consistency & Scope)

- [ ] CHK033 - 「流程驱动」与「非流程驱动」的边界是否可判定——FR-018 以「如 git-utils 保存命令文档、todo/implement 待确认命令文本」举例并声称 `artifact-commit-step.md` 是提交步骤唯一 owner；豁免面与受约束面是穷举清单，还是留待按例判断？ [Ambiguity, Clarity, Req §FR-018, Req §FR-021, C-17, C-23]
- [ ] CHK034 - 「第二套分类数据文件」「linter 服务」「登记系统」是否定义到可结构化搜索——新增测试夹具数据、白名单表或规则表是否会被计入禁止面，零新机制的验收判据在需求里是否可复算？ [Clarity, Measurability, Req §FR-021, Req §SC-010, C-18, C-23]
- [ ] CHK035 - 「MUST NOT 修改既有判据 / 扫描规则」与「既有守卫不回退」的集合是否封闭——既有 owner 页可否接受纯指针加法而不算违规，SC-007 点名的五组相关守卫与 FR-020 点名的受钉守卫是否是全部受影响面、会不会漏掉受钉测试？ [Consistency, Clarity, Req §FR-012, Req §FR-021, Req §FR-023, Req §SC-007, C-07, C-24]

## 十、Closed-Set Claims 五要件 (Requirement Measurability & Traceability)

- [ ] CHK036 - SC-009 是否把 Closed-Set Claims 五要件写到可判定——五要件在 FR-022 有枚举，但 SC-009 的「结构不变量」未点名内容，允许差异集又有「由被编辑源 + 依赖映射派生」或「由钉住的 drift guard 固定」两种择一表述；本特性适用哪一种，结构不变量由谁列举？ [Completeness, Clarity, Req §SC-009, Req §FR-022, C-23]
- [ ] CHK037 - 包含性声明的基线与比较单元是否稳定——基线固定为 feature base `aaccec31d`，比较单元却是「plan 声明的产物类」（plan 仍可小修），两者是否都冻结在声明时刻；带日期的证据落点（`test-evidence/`、`notes/`）是允许差异集成员还是在比较单元之外？ [Consistency, Ambiguity, Req §SC-009, Req §FR-022, C-23]
- [ ] CHK038 - 「未定义聚合词清零」与「违规计数 = 0」如何判定——聚合词（如「相关文件」「全部调整」）按什么词表或判据识别，违规是否仅指变更集中不属于允许集的路径，需求是否给判定口径？ [Measurability, Clarity, Req §FR-022, Req §SC-009, Req §SC-010, C-23]

## 十一、依赖、前提与假设闭合 (Dependencies, Assumptions & Consistency)

- [ ] CHK039 - Execution Premises 在需求与 plan 两个载体中的 Status 是否保持一致——需求表把 EP-003 / EP-004 / EP-006 记为 `unverified` 而 plan 已实测为 `verified`；需求虽声明 plan 拥有读数权威，需求侧残留的旧状态是否会误导读者，是否标注为 dated 快照？ [Consistency, Req §EP-003, Req §EP-004, Req §EP-006, Req §Execution Premises]
- [ ] CHK040 - 运行时依赖的下限是否声明——RS-002 把实测 git 2.43.5 作为 dated 测量（非下限），下游项目若使用较旧 git 可能不支持所需的 `git check-ignore --stdin -z` 语义；需求是否给出支持的最低 git 版本或兼容策略，RS-001 的 Python 下限与 RS-002 的 git 下限是否同等对待？ [Dependency, Clarity, Req §RS-001, Req §RS-002, Req §EP-002]

## Notes

- **Checker run**: `python3 .specify/scripts/python/validate-requirements.py .specify/specs/125-gitignore-discipline/requirements.md` → `status: ok`，0 error / 0 warning（368 lines / 33 definition rows / 2 shared strings，六项检查全 pass）；逐字输出 `../test-evidence/checklist-gates.txt`。
- **Structural readings**: FR=23、SC=10（final 3 / supporting 7）、用户故事=6、Edge Cases=14、A=14、RS=10、EP=6、Q=11、共享字面量=2；contracts=5 文件 / 24 条款体（1 / 6 / 6 / 6 / 5）；plan：T=3、PA=10、Expected Artifact Set=33 成员、Fact Impact Sweep=12 事实标题（affected 4 test files / 6 fact entries）、EP=6（全部 verified）；tasks=30 行 / 9 相位 / DoD=6 / GATE=5 / 绿点 24 条款（去重条款 id 恰 24）；registry 125 行与详情文件状态均 `Planned`。命令与输出逐条留档于 `../test-evidence/checklist-spec-readings.txt`。
- **Self-check**: 程序核对结果留档于 `../test-evidence/checklist-selfcheck.txt`——40 条、CHK001…CHK040 连续且唯一、40/40 携带追溯锚（`[Req §…]` / `[C-…]`）、40/40 携带质量维度标签、零违禁起手式。条目直接引用 23/23 条 FR（FR-001…FR-023）、10/10 条 SC（SC-001…SC-010）、24/24 条契约条款（C-01…C-24）；复核者可依同型条目扩展核对。
- **Concurrency reading**: class `concurrent-by-default`；`requested=24 / effective=not_evaluated / effective_reason=single-unit`——本阶段写目标是单一新 checklist 文件与其证据，缺口扫描依赖同一份需求通读，属单一串行单元；无独立并行单元，无 dispatch/settle 区间读数。
- **Same-author detection**: 门不触发（所分析制品由本线 U1–U4 的独立阶段执行体撰写，早于本会话），未派发检测代理；依据与理由见头部 `Detection path` 行。
- **Stage gate**: `pre-analyze-check.py` 的动作域只有 requirements / plan / tasks，没有 checklist 阶段算子——本次调用以 exit 2 的 usage error 留存为工具覆盖读数（`../test-evidence/checklist-gates.txt`），不作为对本制品的失败判定。`flow-class-check.py --action lookup` → `flow_class=execution` / `flow_type=-` / `source=declaration` / `marker=null`。
- **Traceability coverage**: 40/40 条（100%）携带至少一个 `[Req §…]` / `[C-…]` 追溯锚，满足方法论 ≥80% 的要求；无条目以「跑一遍产品」才能回答。
- **Checklist history**: requirements 阶段的 `checklists/requirements.md`（2026-12-14，验证性质、全勾选）保持不动；本文件是本阶段新增的 dated 文件，其未勾选行原样留存，后续答复按技能规定的 append-only 形态写入新的 `recheck-<date>-<topic>.md`。
- **Open findings posture**: 高影响条目集中在委托参照物与比较边界（CHK001–CHK002）、钉值范围与陈旧钉值（CHK007–CHK008）、流程触发边界与声明载体（CHK010–CHK013）、既有 owner 编辑集封闭（CHK016）、非 git 降级后续行为（CHK019）、例外「至少」与封闭张力（CHK020–CHK022）、授权权威门槛（CHK024）、Edge Cases 的守卫义务（CHK025）、框架源落地集合与「或指向」（CHK029、CHK031）、SC-009 结构不变量与证据落点归属（CHK036–CHK037）、前提状态一致性（CHK039）；放行判定由复核者在 implement 之前作出，本清单本身不构成放行结论。
