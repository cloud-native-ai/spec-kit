# Requirements-Quality Checklist: Stateful Skills — 有状态的技能

**Purpose**: 检验 Feature 121 需求文本（13 FR / 7 SC / 3 Shared Strings / 12 条 A 裁定）在 plan 与 tasks 之后的**写作质量**——三问判定程序的可判定性、状态种类闭集与示例落点、「状态 ≠ 技能包」与四类 store 边界、SSOT 问题陈述与「无统一方案」裁决、`stateful` 属性与状态声明语法、执行末尾提示规则（触发谓词 / 恰好一行 / 双载体互斥 / 禁自动动作）、感知面封闭名册的逐面义务、分发与单一定义、守卫逆样本与零新增机制、假设与术语消歧。每条都是对需求文本（或它点名的 owner 行 / plan 前提 / 契约条款）的提问，**不是**对实现行为的检验：凡只有跑一遍产品才能回答的条目，本身就是本清单的缺陷。
**Created**: 2026-12-04
**Feature (Requirement Scope)**: `121-stateful-skills` → Feature 013 Skills Command（`.specify/features.md` 013 行维护于 `Implemented`）。本轮位于 `/speckit.implement` **之前**，checklist 的条件发起判据（only when the checklist runs after implement）不成立，**不发起** `Implemented → Ready for Review` 迁移；013 状态保持 `Implemented`。
**Requirements (What)**: [../requirements.md](../requirements.md) — 本轮机械读数（2026-12-04，`validate-requirements.py`，逐字输出见 `../test-evidence/checklist-requirements-validator.txt`）：`status: ok`，**242 行 / 20 definition rows / 3 shared strings / 0 error / 0 warning**；程序计数（`../test-evidence/checklist-spec-readings.txt`）：**13 FR**（FR-001…FR-013）、**7 SC**（SC-001…SC-007）、**3 STR**（STR-001…STR-003）、**12 条 A 裁定**（A-01…A-12）、**4 个用户故事**、**13 条 Edge Cases**、**5 行 Runtime Stack**（RS-001…RS-005）。
**Specifications (How, context only)**: [../plan.md](../plan.md)（10 行 Execution Premises EP-001…EP-010；T-001 载体裁决）、[../data-model.md](../data-model.md)、[../contracts/](../contracts/)（**5 文件 / 57 条款**：owner-page C-001…C-012 / attribute C-020…C-030 / notice C-040…C-053 / consumer C-060…C-066 / distribution C-080…C-092）、[../quickstart.md](../quickstart.md)、[../research.md](../research.md)、[../feature-ref.md](../feature-ref.md)、[../tasks.md](../tasks.md)（35 任务；57 条款逐条恰认领一次）——**只**用于暴露需求的缺口、歧义与冲突，**从不**为它们自身打分。
**Readers**: 按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定——需要决定「本需求集能否放行到 analyze / implement」的框架维护者与技能作者 agent；不新建读者基准。
**Reading scenario**: 复核者打开本文件，决定三件事：(1) 哪几条需求缺陷必须在 analyze / implement 之前修掉；(2) 哪些项可登记为「已裁定、由下游承载」而放行；(3) 哪些项因判据依赖尚未落地的机制（owner 页在实现阶段才落盘）而保持 `not_evaluated`。按条末的 `[Req §…]` / `[contracts §C-NNN]` / `[plan §EP-…]` 锚回到正文逐字核对。
**Focus / Depth / Audience**: Focus = 本阶段简报指定的风险簇（三问判定 · 种类闭集与示例落点 · 状态≠技能包 · 四类 store 边界与相邻 owner 区分 · SSOT 裁决 · 属性与声明语法 · 提示规则 · 感知名册逐面义务 · 分发 · 守卫逆样本 · 容器审计成员集 · 术语与假设）；Depth = **Deep**（简报把这些簇写成必覆盖集并要求逐面可判定，默认 Standard 的 top-2 簇不足以承载）；Audience = **Reviewer**。简报已使意图明确，技能 §2 的三个意图澄清问题按「已预答」跳过，默认值与升深理由记录于此。
**Detection path**: same-author 条件**不成立**——`requirements.md` / `plan.md` / `tasks.md` / `contracts/` 均由本无人值守 SDD 线内的**前序独立阶段执行体**撰写（本阶段开始时全部已落盘，先于本执行体存在），本执行体未曾撰写所分析的任何制品；按 `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires 的「作者不同 / 早于本会话」分支，门不触发，未派发 fresh-context 检测代理。缺口扫描由本执行体直接完成；可机械核对的前提（FR / SC / STR / A / US / Edge Cases / 契约条款 / 任务 / EP 计数）已程序取证于 `../test-evidence/checklist-spec-readings.txt`。

**Note**: 由 `/speckit.checklist` 按 `.specify/skills/internal/create-checklist/SKILL.md` 生成；方法论 owner 为 `.specify/shared/guidelines/checklist-methodology.md`，结构模板为 `.specify/templates/checklist-template.md`。勾选一条的唯一依据是**需求文本本身**（或该条目点名的 owner 行 / plan 前提 / 契约条款）给出了答案；答「否」产出的是对 `requirements.md` 的 finding，不是一条实现任务。

## 一、概念定义与三问判定（Concept definition & tri-question decision）

- [ ] CHK001 - owner 页必须拥有的 (a)–(h) 八个事实面，是否在需求层逐面点名、且每面都能对应到 SC-001 的「逐面变异腿」——使「逐面」可被枚举为 8 条可执行断言，而不是一个形容词？[Completeness, Traceability, Req §FR-001, Req §SC-001]
- [ ] CHK002 - 三问判定的每一问是否都有可判定的输入与判定方式——(1) 能力读取或产生闭集成员、(2) 跨执行持久且落于技能包之外的外部 store、(3) 后续执行的行为或输出可因该数据而异——且「任一不满足即无状态」的否决逻辑与「无需执行即可判定」的依据来源明确？[Clarity, Measurability, Req §FR-002]
- [ ] CHK003 - 四个非状态输入是否各有可判定边界——框架级簿记（wrap-up 反馈条目、运行判定记录、exec-quant 记录）、Execution Subject 身份、分发副本数量、一次性交付产物——尤其「一次性交付产物」的判据是否足以把它与跨执行状态区分？[Clarity, Gap, Req §FR-002, Req §A-10]
- [ ] CHK004 - 「任何其他表面 MUST 以路径（+ 节锚）引用、MUST NOT 复述其闭集、判据或字面量」中的「表面」是否有封闭定义（哪些文件/面受约束），且 requirements 自身作为规则写作源的地位是否被明确排除在「其他表面」之外？[Clarity, Consistency, Req §FR-001, Req §A-07]

## 二、状态种类闭集与状态实例（State kinds & instances）

- [ ] CHK005 - 状态种类闭集的三个成员是否各有「一句可判定的含义 + 至少一个示例落点」，且示例落点只给路径指针而不复述各 store 的 schema、阈值或处置规则？[Completeness, Clarity, Req §FR-003, Req §A-03]
- [ ] CHK006 - 「状态实例 = 某技能在某 store 中的一条持续记录」是否给出「属于某技能」的判定口径（各 store 的归属键或关联方式），还是把归属判定完全留给各 store owner 而未声明这一委托？[Gap, Ambiguity, Req §FR-003, Req §FR-005]
- [ ] CHK007 - 状态种类增删的程序「一次 owner 修订 + 同批更新守卫」是否定义了「同批」的边界（同一提交？同一次变更？）与守卫更新范围，使程序可执行而非口号？[Clarity, Req §FR-003, Req §FR-010]
- [ ] CHK008 - 「状态种类是语义分类、不是路径清单」与「状态实例是持久记录」两个定义，在 FR-002 / FR-003 / Key Entities 与示例落点的用法是否一致，足以避免把示例路径读成种类枚举？[Consistency, Req §FR-003, Req §FR-005, Req §Key Entities]

## 三、状态与技能包边界、四类 store 边界（Package & store boundaries）

- [ ] CHK009 - 「技能包 = `SKILL.md` + `references/` + `scripts/` + `assets/`」是否被写成封闭构成；实仓技能包内还存在 `themes/`（document-utils）、`docs/` 与 `tests/`（draw-diagram）、`templates/`（sdd-loop-driver / create-agent / create-team / create-tools）等子目录——若该枚举是闭集则与实仓不一致，若是示例则「状态数据 MUST NOT 存放在技能目录内」的包边界需要更一般的判据？[Consistency, Clarity, Req §FR-004]
- [ ] CHK010 - FR-004 的三条禁止项——状态数据不入技能目录、技能不得硬编码 store 路径、策略缺失必须停下询问——是否各有验证承接面（守卫断言、契约条款或 review 义务），还是只有原则声明而无 FR-010 / SC 的对应证据行？[Traceability, Gap, Req §FR-004, Req §FR-010]
- [ ] CHK011 - 四条 store/机制边界是否逐条给出 owner 路径、互不重叠，且「history 不是技能状态落点、其存在不使技能有状态」与「feedback 中技能自身条目可以是状态、框架簿记不是」两条读法各自唯一？[Completeness, Consistency, Req §FR-005, Req §A-10]
- [ ] CHK012 - 与相邻机制的区分是否覆盖「观测/评价/方法论」类 owner——probe 观测定义、109 类只读评价机制、120 类钉住方法论、自我优化飞轮运行期数据——且每一处的「不是状态」或「非本特性新增」结论都有路径指针？[Consistency, Coverage, Req §FR-005, Req §FR-012, Req §FR-013, Req §A-12, Req §Clarifications (2026-12-04 clarify)]

## 四、SSOT 问题与「无统一方案」裁决（SSOT problem & non-solution ruling）

- [ ] CHK013 - SSOT 问题的因果链是否完整且每步有依据——同一技能以无状态包分发多份 → 各环境生成不同状态 → 相同技能表现不一致 → 包同步不携带状态因而分歧不会被分发机制消除？[Clarity, Completeness, Req §FR-006]
- [ ] CHK014 - 「不提供统一方案」的封闭否定清单（同步器 / 合并器 / 传输 / 状态 schema / 版本化 / 存储）与 § Out of Scope 第 2 条对九类成员的逐字重复列举，是否与 FR-012「本特性唯一的成员枚举、其他行 MUST 引用不得另行枚举」的自我规则一致——该重复是指针式引用还是规则本意禁止的复制？[Consistency, Conflict, Req §FR-006, Req §FR-012, Req §Out of Scope]
- [ ] CHK015 - 「页面 MAY 描述推荐的人工处置」是否被明确为告知性建议（非流程、非自动机制），且「用户要求自动同步」时的合规替代是否可按需求文本判定——说明不提供统一方案 + 由 agent/用户决定是否与如何同步 + 不静默实现自动同步？[Clarity, Req §FR-006, Req §Edge Cases]

## 五、`stateful` 属性与状态声明语法（Attribute & declaration grammar）

- [ ] CHK016 - 属性的解析边界是否有唯一裁定——闭合值 `true`/`false` 的「原始文本」读法、带引号的 `"true"`、`True`/`yes` 等 YAML 布尔拼写、大小写、空值与重复键——哪些由需求直接规定、哪些显式委托 owner 页或契约（C-020/C-021），需求层是否把这一分界写清？[Clarity, Completeness, Req §FR-007, Req §A-04, Req §Clarifications (2026-12-04 clarify), contracts §C-020, contracts §C-021]
- [ ] CHK017 - 状态声明的需求级义务是否足以机检——「至少一个闭集成员 + 为每个成员点名写入工作流点」的节名、行文法与标题可解析性，是由 owner 页/契约拥有并显式声明，还是需求已承诺其可被 FR-010 的守卫断言？[Gap, Clarity, Req §FR-007, Req §FR-010, Req §A-04]
- [ ] CHK018 - 「写入工作流点」的粒度是否定义到可判定——按小节标题、按步骤还是按动作；「本次执行执行了该写入点」的读法（尝试即算 vs 成功写入才算，失败或部分写入如何处置）是否唯一，并与「状态落点缺失或不可写」的 Edge Case 不冲突？[Ambiguity, Clarity, Req §FR-007, Req §FR-008, Req §A-06, Req §Edge Cases]
- [ ] CHK019 - 属性与既有 frontmatter 面的关系是否完备——四处指针登记面（`skill-anatomy.md`、两份质量清单、`templates/skills-template.md` 注释）逐一点名、`classification` 的取值语义与 checker 不变、无第二分类轴，且登记只引用不复述判据？[Completeness, Consistency, Req §FR-007, Req §A-04]

## 六、执行末尾提示规则（Execution-end notice rule）

- [ ] CHK020 - 触发谓词是否被写成两条件合取（被执行技能声明为有状态 ∧ 本次执行命中至少一个已声明写入点），且「命中」的判定与「有写入但未命中已声明写入点」「无状态技能产生状态样写入」两个 Edge Case 在同一读法下不冲突？[Ambiguity, Consistency, Req §FR-008, Req §A-06, Req §Edge Cases]
- [ ] CHK021 - 「恰好一行」的计量范围是否定义——单次技能执行、一次运行执行多个技能、以及嵌套/转述执行（`run-skills` 转述目标技能的提示）下如何计数，使「恰好一行」与「一次执行至多一条」在两个运行模式下都可机械断言？[Measurability, Clarity, Req §FR-008, Req §FR-009, Req §SC-003, Req §Edge Cases]
- [ ] CHK022 - 两个运行模式的载体是否各有需求级落点与互斥判据——Spec Kit 模式由既有最终小节链（`feedback-step.md` + 编译 `## Wrap-up`）以指针承载一次、standalone 模式由有状态技能正文的自包含块承载——并以 runtime-mode 门控保证一次执行至多一条？[Completeness, Consistency, Req §FR-008, Req §A-05, Req §A-09]
- [ ] CHK023 - 未编译技能形态（新建后尚未编译 `## Wrap-up`、带 `## Feedback` 的模板形态、两者皆无的内部技能）由哪个载体承接提示指针——需求是否点名；plan 的 C-053 以模板 Feedback 纯指针补齐第四格，这是否需要回写为需求层义务或由 plan/contracts 合法承接？[Gap, Coverage, Req §FR-008, Req §FR-009, Req §FR-011, contracts §C-053]
- [ ] CHK024 - 提示的禁令封闭集（不触发同步 / 网络传输 / 新存储 / 引擎调用 / 阻塞等待）与「不改变既有 wrap-up 步骤的顺序或语义」是否都写成可机械断言的形态，且与「告知性」定位一致？[Completeness, Measurability, Req §FR-008, Req §SC-003]

## 七、感知面封闭名册与逐面义务（Consumer-surface roster）

- [ ] CHK025 - 封闭名册是否列全 8 个成员（create-skills / improve-skills / merge-skills / run-skills / 模板与脚手架 / 形状门 / `/speckit.skills` 命令模板 / 执行末尾链）并逐面给出可判定义务；两个不入册成员（coaching-skills、命令面）的不入册理由是否可核对；名册增删程序（owner 修订 + 同批守卫更新）是否与 FR-003 的同类程序同形？[Completeness, Consistency, Req §FR-009, Req §FR-003, Req §Clarifications (2026-12-04 requirements)]
- [ ] CHK026 - create-skills 的义务是否四项齐全且一一可验——判定（FR-002）、登记（FR-007）、按结果写入状态声明与提示步骤（FR-008）、质量清单新增检查项——且判定结果须写入运行报告？[Completeness, Measurability, Req §FR-009, Req §User Story 2, contracts §C-026]
- [ ] CHK027 - improve-skills 的「每次优化重新判定 + 同批更新属性/声明/提示块」是否与 Edge Cases 的有↔无状态迁移（移除属性/声明/standalone 块；历史状态留在原 store、不迁移不静默删除）及形状门 exit 0 的义务一致？[Consistency, Coverage, Req §FR-009, Req §Edge Cases, Req §User Story 2]
- [ ] CHK028 - 形状门兼容性是否有可判定的验证输入——「合规的有状态声明 MUST NOT 改变 `skill-shape.py` 判定结果」以什么夹具或样例证明，且「不得向形状门新增 frontmatter 规则」的边界与 A-11 一致？[Measurability, Req §FR-009, Req §A-11]

## 八、分发、单一定义与术语（Distribution, single definition & terms）

- [ ] CHK029 - 分发义务是否逐项可判定——框架源与 `.specify/` 镜像逐字节一致、`framework-map` 登记行、命令副本经既有再生成与模板一致、fresh-init 夹具携带 owner 页与「模板/清单接线」——其中「模板/清单接线」是否枚举到具体文件，否则 fresh-init 的断言对象不清？[Clarity, Completeness, Req §FR-011, Req §SC-004]
- [ ] CHK030 - 镜像判据是否唯一——SC-004(a) 的「本特性改动的每个有镜像文件与其副本逐字节一致」与 plan 的「相对基线无新漂移」是同一判据的两种表述还是两个判据；FR-011 的「不新增 store / 运行时目录、不新增 `.gitignore` 规则或交付面」是否与 FR-012 的成员集一致而非重复设限？[Consistency, Clarity, Req §FR-011, Req §FR-012, Req §SC-004]
- [ ] CHK031 - 双语概念名 `Stateful Skill（有状态的技能）`、六个近邻消歧与词汇表提案（`origin=auto` / `status=proposed`、含义指向 [[STR-001]]）是否每项都有可解析指针；词汇表已存在同名 `auto/proposed` 提案（2026-12-04）时，「登记」是否读作维持/校正既有条目而非新建第二条；「不同含义的状态/记忆/知识字面不得合并为同义」是否有可判定的合规判据（什么算合并、什么算指针）？[Completeness, Traceability, Req §FR-013, Req §A-02]
- [ ] CHK032 - 「本特性新增的全部指针 100% 解析成功」的指针集合是否可枚举（owner 页内、创作面、命令模板、模板/清单、framework-map、词汇表提案），且植入死指针使守卫转红的逆样本有确定的植入面，使 SC-007 可复算？[Measurability, Traceability, Req §SC-007, Req §FR-011, Req §FR-013]

## 九、守卫、逆样本与零新增机制（Guards, inverse samples & zero-new-mechanism）

- [ ] CHK033 - FR-010 的断言清单是否覆盖其自称的全部面（owner 页自声明、两个闭集、属性+声明、创作面指针、提示字面量+两载体、分发三件套、无第二定义、零新增机制），且「每个新检查 MUST 带逆样本」的「每个」可被枚举为确定集合而非开放集合？[Completeness, Measurability, Req §FR-010]
- [ ] CHK034 - SC-002 的正向腿是否非真空——现有技能 frontmatter 尚无 `stateful` 声明（EP-006 记该键为全新占用），而 SC-002 只点名非法值夹具；是否需要在 SC-002 或其 Measurement Source 点名一个合规有状态夹具，来证明「`stateful: true` 携带声明」而非仅靠否定腿？[Gap, Measurability, Req §SC-002, Req §User Story 2, plan §EP-006]
- [ ] CHK035 - 「锚定定义计量单位」由 owner 页自己声明、又被 SC-006 用来判「第二份功能定义数 = 0」——该计量单位是否存在自证循环风险，需求是否给出独立锚（例如测试内钉住计量单位并对 owner 页做变异）使 SC-006 不依赖被检对象自述？[Ambiguity, Conflict, Req §FR-001, Req §SC-006]
- [ ] CHK036 - 容器审计的九类成员是否各有可判定的成员判据（命令 / 技能 / store / 扫描器 / 采集点 / 评分面 / 网络面 / 调度器 / 运行时目录），且「比较单元与基线归实现阶段契约、允许差异集为空」留有可复算路径——SC-005 的「冻结基线」指认到哪个文件或提交？[Clarity, Measurability, Req §FR-012, Req §SC-005]

## 十、可测量性、追溯、边界案例与假设（Measurability, traceability, edges & assumptions）

- [ ] CHK037 - Shared Strings 的 `Consumed by` 列是否与实际引用一致——FR-001(d) 引用 [[STR-003]]、FR-001(f) 引用 [[STR-002]]，但两行的 `Consumed by` 均未列 FR-001；该列应补 FR-001，还是明确它只收录「值消费方」而 FR-001 属「载体归属方」？[Traceability, Consistency, Req §Shared Strings, Req §FR-001]
- [ ] CHK038 - SC-003 的四象限是否每格都有可执行剧本——尤其「无状态技能 × 命中剧本」：无状态技能按定义没有已声明写入点，该格应定义为「产生状态样写入」还是别的输入形态，使四象限不出现空集合？[Ambiguity, Req §SC-003, Req §Edge Cases]
- [ ] CHK039 - SC-004(e) 的「被触达 `SKILL.md` 形状门 exit 0（或按 gate owner 记录例外）」是否给定了例外的判据与记录形态，避免「或例外」成为不可判定的逃逸口？[Ambiguity, Measurability, Req §SC-004]
- [ ] CHK040 - 13 条 Edge Cases、12 条假设（A-01…A-12）与 5 行 Runtime Stack（RS-001…RS-005）是否逐条有需求锚与验证状态——尤其 A-08 的可达性论证、A-07 的 Two Hats 口径、RS-004/RS-005 的 joint acceptance（Contract 列为「—」）与 RS-001 的「`>=3.8` 静态承接」——没有任何条目只以前提身份悬空？[Assumption, Dependency, Coverage, Req §Edge Cases, Req §Assumptions & Decisions, Req §Runtime Stack, plan §EP-005]

## Notes

- **勾选与判读**：`[x]` 表示该问题已依据需求文本（或点名的 owner 行 / plan 前提 / 契约条款）得到回答；答「否」即对 `requirements.md` 的 finding，不是一条实现任务。本阶段交付的是清单器械；逐条作答属于 analyze / review 的判定职责。
- **计数（footer）**：共 **40 条**，CHK001…CHK040；**40/40（100%）** 携带至少一个追溯锚（`[Req §…]` / `[contracts §C-NNN]` / `[plan §EP-…]`），满足 ≥80% 下限；soft cap 40 未超出；CHK 编号唯一且顺序连续；无 `Verify` / `Test` / `Confirm` / `Check` 开头的实现检验式条目；无仅能靠运行产品回答的条目。程序读数见 `../test-evidence/checklist-selfcheck.txt`。
- **维度计数（按每条的主维度=维度括号首标签，程序读数）**：Completeness **10**、Clarity **9**、Consistency **6**、Ambiguity **5**、Gap **4**、Measurability **3**、Traceability **2**、Assumption **1** ＝ 40；逐条归属见 `../test-evidence/checklist-selfcheck.txt`。
- **章节计数**：一 4（CHK001–CHK004）/ 二 4（CHK005–CHK008）/ 三 4（CHK009–CHK012）/ 四 3（CHK013–CHK015）/ 五 4（CHK016–CHK019）/ 六 5（CHK020–CHK024）/ 七 4（CHK025–CHK028）/ 八 4（CHK029–CHK032）/ 九 4（CHK033–CHK036）/ 十 4（CHK037–CHK040）＝ **40**。
- **覆盖矩阵（FR，13/13）**：FR-001 CHK001,CHK004,CHK035,CHK037；FR-002 CHK002,CHK003；FR-003 CHK005,CHK006,CHK007,CHK008,CHK025；FR-004 CHK009,CHK010；FR-005 CHK006,CHK008,CHK011,CHK012；FR-006 CHK013,CHK014,CHK015；FR-007 CHK016,CHK017,CHK018,CHK019；FR-008 CHK018,CHK020,CHK021,CHK022,CHK023,CHK024；FR-009 CHK021,CHK023,CHK025,CHK026,CHK027,CHK028；FR-010 CHK007,CHK010,CHK017,CHK033；FR-011 CHK023,CHK029,CHK030,CHK032；FR-012 CHK012,CHK014,CHK030,CHK036；FR-013 CHK012,CHK031,CHK032。
- **覆盖矩阵（SC，7/7）**：SC-001 CHK001；SC-002 CHK034；SC-003 CHK021,CHK024,CHK038；SC-004 CHK029,CHK030,CHK039；SC-005 CHK036；SC-006 CHK035；SC-007 CHK032。
- **机械读数（2026-12-04，本阶段当场取证）**：`validate-requirements.py` → `status: ok`，**242 行 / 20 definition rows / 3 shared strings / 0 error / 0 warning**（`../test-evidence/checklist-requirements-validator.txt`）；程序计数（`../test-evidence/checklist-spec-readings.txt`）：13 FR / 7 SC / 3 STR / 12 A / 4 US / 13 Edge Cases / 5 RS；`contracts/` 5 文件 57 条款（12+11+14+7+13）；`plan.md` 10 EP；`tasks.md` 35 任务行。
- **清单自检**：`../test-evidence/checklist-selfcheck.txt` 记录本文件的程序读数（条目数、追溯锚覆盖、FR/SC 覆盖、禁用开头、编号连续性、章节与维度计数）。
- **same-author 检测门**：不成立（见 Detection path）；未派发 fresh-context 检测代理，检测路径如实记录，不以委托路径冒充直接读。
- **本阶段无 plan-owned 改动**：本文件位于 `checklists/`；`plan.md` / `data-model.md` / `contracts/` / `quickstart.md` / `research.md` / `feature-ref.md` / `tasks.md` 未被触碰，故无 `PLAN-EDIT:` 声明。
- **新增而非覆盖**：本文件为 checklist 阶段**新增**清单；requirements 阶段产出的 `checklists/requirements.md` 保持原样（未被覆盖、未刷新）。同轮不生成 recheck 文件（本阶段无「回答早前条目」的动作）。
- **待下游裁定的观察（不阻塞本阶段）**：本清单的 `[Gap]` / `[Ambiguity]` / `[Conflict]` 条目指出的候选确认点——一次性交付产物的判据（CHK003）、状态实例归属口径（CHK006）、「同批」边界（CHK007）、技能包构成与实仓偏差（CHK009）、FR-004 禁止项的验证承接（CHK010）、FR-012 单枚举与 Out of Scope 重复（CHK014）、属性解析边界委托（CHK016）、声明语法与机检承诺（CHK017）、写入点粒度与失败语义（CHK018）、提示计量的复合/嵌套读法（CHK021）、未编译技能载体（CHK023）、「模板/清单接线」枚举（CHK029）、镜像判据（CHK030）、指针集合与死指针逆样本（CHK032）、SC-002 正向夹具（CHK034）、计量单位自证循环（CHK035）、容器审计冻结基线（CHK036）、STR `Consumed by` 漏列（CHK037）、无状态×命中剧本（CHK038）、SC-004(e) 例外判据（CHK039）、A/RS 悬空检查（CHK040）——由 `/speckit.analyze` 或实现阶段按判据取证，不在本阶段预先裁定。
- **Feature 状态**：本轮位于 `/speckit.implement` 之前，按 Feature Integration Protocol，checklist 不发起 `Implemented → Ready for Review` 迁移，仅产出清单；`.specify/features.md` 013 行维持 `Implemented`，本阶段未编辑注册表。
- **Test budget**：本阶段变更集为 spec 文档与证据（新增清单 + `test-evidence/` 读数），无可执行面变更；E3 `stage-status` 行以 `not-run-docs-only` 六项缩减字段记录于 `../test-evidence/checklist.jsonl`（`stage_base=822b9bcf9`）。