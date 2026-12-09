# Requirements-Quality Checklist: Super↔Sub Communication Channel（协议优先 + stdio 回退）

**Purpose**: 检验 `requirements.md` 的**需求质量**——清晰度、完整性、可判定性、一致性——而不是实现行为。每一条都是关于「需求文本是否定义了 / 界定了 / 量化了 / 彼此一致」的问题；任何只能靠运行产品回答的条目都是本清单的缺陷。
**Created**: 2026-12-09
**Feature (Requirement Scope)**: `.specify/specs/122-super-sub-channel/`（Feature 122，状态 `Planned`）
**Requirements (What)**: `.specify/specs/122-super-sub-channel/requirements.md`（407 行为 analyze 第 3 轮复检读数；本轮修复落盘后实测 416 行 / 35 FR / 13 SC / 24 验收场景 / 13 边界条目 / 8 Assumptions / 10 RS 行 / 7 EP 行 / 7 调研问题）
**Specifications (How, context only)**: `plan.md`、`data-model.md`、`contracts/`（6 份 / 82 条款）、`tasks.md`（62 任务行 / 82 绿点）、`feature-ref.md`、`quickstart.md`、`research.md`

**Note**: 本清单由 `/speckit.checklist` 生成，只用于暴露**需求**的缺口、歧义、冲突与可判定性问题。它**不**评审 plan / tasks / contracts 的质量，也**不**验证实现行为；`plan.md` / `tasks.md` / `contracts/` 只作为「需求遗漏了什么」的对照面被读取。本清单**不修改** `requirements.md`，也**不**与既有 `checklists/requirements.md`（requirements 阶段产物）合并或覆盖——两份并存。

**检测条件（Same-author gate）**：本线的全部制品由同一执行体在同一次会话内、跨 requirements → clarify → plan → tasks 四个阶段连续写成，`requirements.md` 至少经三趟改写（初稿 / `repair1` 补两节 / `clarify` 改写 A-01·A-03·A-04、收窄 FR-011·FR-021、新增边界条目与 Binding basis 表）。因此按 `.specify/shared/workflow/objective-analysis-gate.md` 把**检测**派发给四个 fresh-context 只读子代理，作用域互不相交（requirements↔contracts+feature-ref FR 表 / requirements↔plan+data-model / requirements↔tasks+feature-ref / requirements↔research+既有 checklist）。**验证**由本阶段执行体以机械读数（`grep` / 计数 / 引擎复跑）独立复算，未派发验证子代理。降级率：四个检测器共提出约 60 条发现，其中被机械复算**否证 0 条**；本清单收录 40 条，其余按「同一需求侧面的近重复」合并。降级率接近零这一读数本身应被读作：本轮检测要求足够具体（每条带 file:line 与原文引用），且合并发生在成文阶段而非验证阶段。

---

## Requirement Completeness（需求完整性）

- [ ] CHK001 「派发声明」是否被定义为一个具名输入——含字段名、封闭取值域、缺省值与 owner？FR-003 把「能力读数与派发声明」并列为判定规则的两个输入（`requirements.md:169`），US3 的 Independent Test（`:103`）与 SC-004（`:296`）都把「× 派发声明」当作夹具矩阵的一个轴，但全文没有给它取值域、设定者或缺省读法（`grep -c 'channel_preference\|stdio-only\|auto' requirements.md` → 0）。 `[Completeness, Gap, Req §FR-003 / §SC-004]`

- [ ] CHK002 能力读数与失败读法的**机器标识**是否在需求内给出？需求只用中文散文写「支持 / 不支持 / 无法判定」（`:227`），全文对 `supported` / `unsupported` / `undetermined` 的命中数为 0；而下游必须为它们发明机器标识与八个理由值。需求是否应当拥有这些封闭域的成员标识，还是显式声明标识由 owner 页拥有？ `[Completeness, Gap, Req §FR-009 / §Key Entities]`

- [ ] CHK003 需求是否声明「能力读数必须被持久化」——落在哪个既有存储、以什么生命周期（保留期、重试时是否覆写、缺该字段的既有记录如何读）？FR-014 要求回退记录含「能力读数指针」（`:186`），SC-002 要求该指针「可解析」（`:294`），但需求从未说明这个被指向的记录存在、存在哪里。 `[Completeness, Gap, Req §FR-014 / §SC-002]`

- [ ] CHK004 是否每一条 FR 都至少被一条 SC 或一条验收场景覆盖？机械读数：SC 段（`:289`–`:321`）对 `FR-001`…`FR-031` 的引用计数为 **0**；`### Runtime Stack & Dependency Ownership` 的 `FR` 列覆盖 28 条，**FR-007 / FR-019 / FR-030** 不在任何 RS 行内。需求内部因此没有 FR→SC 的可追溯映射。 `[Completeness, Gap, Req §Success Criteria / §RS-001…RS-010]`

- [ ] CHK005 「没有任何可采纳的协议载体形态存在」这一情形是否被需求界定为一种一等结果？FR-013 无条件地写「子代理支持协议通道时 MUST 优先使用协议通道」（`:185`），US2 AS1（`:90`）与 US3 AS1（`:107`）都以「支持 → 选中协议通道」为验收场景；若该读数在真实 CLI 上不可达，需求是否说明这些场景由什么证据承载、以及 `protocol` 通道是否必须至少对一个真实 CLI 可达？ `[Completeness, Gap, Req §FR-013 / §US2 AS1 / §US3 AS1]`

- [ ] CHK006 需求是否为每一件被下游门禁测量的证据制品声明义务——冒烟运行记录、名字级失败基线、条款覆盖基线、quickstart 真实运行记录、`verification.md` 的字段集？这些制品在 `requirements.md` 中的命中数为 0（`smoke` / `baseline` / `quickstart` / `verification.md`），但 SC-012（`:304`）与 FR-031（`:209`）把「测试优先 + 唯一入口」定为可测义务。 `[Completeness, Gap, Req §FR-031 / §SC-012]`

- [ ] CHK007 三条只活在 Edge Cases 里的义务是否被提升为 FR，或显式标注为继承自既有 owner？`:151`（中途失效不得推断为取消）、`:152`（父方与子方通道身份记录不一致 → 具名冲突行）、`:153`（重试即新 label，旧读数不得当作当前结果）都是 MUST 语气的义务，但没有任何 FR 承载它们。 `[Completeness, Gap, Req §Edge Cases]`

- [ ] CHK008 两条被声明为「待办」的义务是否各自有 owner、目标阶段与承接位置？`:30`（`095` / `019` 详情文件的反向交叉引用）与 `:224` / `:342`（「通信通道」的词汇表登记）都只写成待办散文，需求未指定由谁、在哪个阶段处置，也未给出「登记落地前由什么规则约束」的过渡判据。 `[Completeness, Gap, Req §Related Feature / §Key Entities / §Clarifications]`

## Requirement Clarity（需求清晰度）

- [ ] CHK009 「零副作用」是否被表述为一个**封闭的元素集**，且每一处复述逐字一致？现有五处复述的元素集互不相同：FR-008 列三项且只禁「常驻进程」（`:177`）、FR-011 加端口占用（`:180`）、A-04 加「常驻**或一次性**进程」（`:236`）、US2 AS1 退回「零写入、零常驻进程」（`:90`）、Edge Case `:158` 写「零副作用且 MUST NOT 占用端口」。 `[Clarity, Conflict, Req §FR-008 / §FR-011 / §A-04 / §US2 AS1]`

- [ ] CHK010 FR-001 的「**封闭**的通道分类」与同句的「MUST **至少**能区分两类」（`:167`）是否被调和？「封闭」要求成员集固定，「至少」允许扩集；同一句里两者并存时，新增成员究竟走 owner 页修订（该句后半段）还是被「至少」自动允许，需求没有给出判据。FR-009 的「至少区分两种」（`:178`）与 SC-004 预设的恰好三值（`:296`）是同型问题。 `[Clarity, Ambiguity, Req §FR-001 / §FR-009 / §SC-004]`

- [ ] CHK011 「具名回退理由」是否被赋予**必需的判别力**——即它必须能区分探测侧的哪一类具名原因？需求只要求理由「具名」（FR-014 `:186`），而 SC-002 的证据指针是单条派发记录（`:294`）；若通道侧理由域比探测侧理由域粗（例如把「没有协议面」「载体与完成判定路径冲突」「需要端口」压成同一个值），读者是否仍能满足 SC-002 与 SC-004 的判据？ `[Clarity, Ambiguity, Req §FR-014 / §SC-002 / §SC-004]`

- [ ] CHK012 「可解析」是否被量化到解析深度（文件存在 / 可解析为结构 / 必备字段在场），并给出目标缺失时的读法？SC-002（`:294`）与 FR-014（`:186`）都用「可解析」作为判据词，未指明解析对象、解析器或失败读法。 `[Clarity, Ambiguity, Req §SC-002 / §FR-014]`

- [ ] CHK013 FR-004 的「既有记录格式零改动」（`:170`）读作「已写出的记录文件不被改写」还是「记录 schema 不变」？同一句既要求通道身份作为**附加字段**落入既有载体记录（必然改变 schema），又要求格式零改动；EP-007（`:283`）复述了同一个未决读法。需求是否指名一个 schema 校验者来裁决？ `[Clarity, Ambiguity, Req §FR-004 / §EP-007]`

- [ ] CHK014 「功能性脚本」（FR-023 `:198` / SC-011 `:303`）是否按脚本接口契约 owner 的豁免集定义？owner 页把「只读脚本」列为 `--help` / `--version` **推荐而非必备**（basis `optional-read-only`），而本特性的探测脚本被需求自身描述为只读；SC-011 的「每个新增或修改的功能性脚本」因此没有可判定的成员集。 `[Clarity, Dependency, Req §FR-023 / §SC-011]`

## Requirement Consistency（需求一致性）

- [ ] CHK015 § Clarifications 第一场会话的 `:329` 是否被标记为已被取代？该行仍写「只由确定性探测**或既有 owner 声明的事实**判定」，与 A-03（`:235`「读数**只来自确定性探测**…MUST NOT 单独构成「支持」读数」）、FR-011（`:180`）和第二场会话的 `:340` 直接相反——同一文件内两条互斥读法并存。 `[Consistency, Conflict, Req §Clarifications:329 vs §A-03 / §FR-011]`

- [ ] CHK016 § Clarifications 第一场会话的 `:327` 与 RS-007（`:266`）是否也被标记为已被取代？`:327` 写「本阶段只裁决「恰有一个 owner」，**不指定具体页**…plan 阶段**优先**在既有…内扩展」，RS-007 的 Pin 格写「owner 页由 plan 阶段按 A-01 **指定**」；而 A-01（`:233`）与 `:338` 已裁定为「既有 `shared/definitions/superagent-definitions.md` 就地扩展，MUST NOT 新建平行定义页」。 `[Consistency, Conflict, Req §Clarifications:327 / §RS-007 vs §A-01]`

- [ ] CHK017 A-04（`:236`）把「MUST NOT 占用端口、MUST NOT 启动任何常驻或一次性进程」标注为 `（FR-011）`，但 FR-011（`:180`）只禁「跨运行的能力缓存、能力 registry、守护进程或端口占用」——一次性进程禁令不在被引用的条款内。需求内的引用是否指向真正承载该义务的条款？ `[Consistency, Conflict, Req §A-04 vs §FR-011]`

- [ ] CHK018 「完成判定路径」在需求内是否有**唯一**枚举？FR-015（`:187`）在同一段里给出两个不同的成员集——前半句的六项（哨兵字面量与最后非空行、watcher 判定与退出码、阶段 deadline、卡死处置、结算值域与每值正证据、确认门）与后半句的三项（哨兵字面量 + 最后非空行 + 退出记录）；SC-006（`:298`）给出第三个（去掉结算值域与每值正证据）。 `[Consistency, Conflict, Req §FR-015 / §SC-006]`

- [ ] CHK019 完成判定路径是**绝对冻结**还是**可经一次有据 owner 页修订改动**？FR-015（`:187`）在「MUST 零改动」之后紧接「任何一项改动 MUST 作为一次有据修订记录」，而 FR-028（`:206`）写「本特性 MUST NOT 改阶段链、哨兵字面量、watcher 退出码与确认门」，Edge Case `:157` 写「会移除或替换该路径的协议形态 MUST NOT 被采用」，SC-006（`:298`）要求「读数差异为空」。哪一句管辖？ `[Consistency, Conflict, Req §FR-015 / §FR-028 / §Edge Cases / §SC-006]`

- [ ] CHK020 FR-015 的管辖边界句「完成判定路径…与通道无关」（`:187`）是否与「某个协议载体因与该路径冲突而不可采纳」这一读法自洽？若路径与通道无关，则没有载体能与它冲突；若能冲突，则管辖句需要限定。需求是否把「通道管辖什么、绝对不管辖什么」写成可判定边界？ `[Consistency, Conflict, Req §FR-015]`

- [ ] CHK021 「零新增机制」的成员集是否被表述为**一处封闭枚举**并由 SC-007 引用？现有六处复述的成员集互不相同：Overview（`:36`，无 ownership 模型）、FR-021（`:196`，含第二 ownership 模型）、FR-028（`:206`，无常驻服务与调度器）、Out of Scope（`:216`，含第二渲染器、无 ownership）、调研问题 5（`:248`，无 ownership）、EP-005（`:281`，无 ownership）、SC-007（`:299`，含 ownership、无渲染器）、SC-007 Source（`:315`）。 `[Consistency, Conflict, Req §SC-007 / §FR-021 / §FR-028 / §Out of Scope]`

- [ ] CHK022 目录义务是「不得新建目录」还是「新建目录须登记」？FR-024（`:199`）写「新目录 MUST 有文档化含义并在**同一变更中登记**」——这是一条可准入路径；而下游把它读成绝对禁止。需求是否指名登记目标（哪个文件、哪个注册表），并说明两种读法中哪一种管辖？ `[Consistency, Conflict, Req §FR-024]`

- [ ] CHK023 需求内出现的「通道」是否**每一种词义**都被消歧？本规格至少承载三种：通信通道（本特性）、反馈通道（`.specify/glossary.md:174`，特性 068）、以及 `:42` 从 owner 页 § Zero Second Mechanism 引入的「transport 或通知通道」。消歧规则只覆盖前两种（`:224` / `:342`），第三种未被登记。 `[Consistency, Conflict, Req §现状锚点:42 / §Key Entities:224]`

- [ ] CHK024 术语边界（通信通道 MUST NOT 与反馈通道混同）是否被表述为一条带 owner 与验收判据的**需求**，而不是只作为 Key Entities 的散注（`:224`）与 Clarifications 的一条「非提问的规范化动作」（`:342`）？FR-025（`:200`）只规定命名来源顺序与协议名官方写法，不承载该边界。 `[Consistency, Gap, Req §FR-025 / §Key Entities / §Clarifications:342]`

- [ ] CHK025 FR-013 的无条件协议优先（`:185`）是否与「派发声明可以覆盖该优先级」这一读法一致？需求把派发声明列为判定输入（`:169`）却未说明它能否压制一个 `支持` 读数；若能，FR-013 的 MUST 需要限定条件；若不能，派发声明为何是输入。 `[Consistency, Conflict, Req §FR-013 / §FR-003]`

## Acceptance Criteria Quality（验收判据质量）

- [ ] CHK026 每一条「计数 = 1 / 计数 = 0 / diff 为空」类判据是否在需求内给出**计数单位、扫描范围与基线 referent**？SC-001（`:293`「定义性正文计数为 1」）、SC-006（`:298`「变更前后的读数差异为空」）、SC-007（`:299`「变更集…计数全为 0」）、SC-008（`:300`「副本计数 = 0」）、SC-009（`:301`「diff 为空」）都缺其中至少一项；「变更集」本身未定义（相对什么 diff、是否含未跟踪文件）。 `[Measurability, Gap, Req §SC-001 / §SC-006 / §SC-007 / §SC-008 / §SC-009]`

- [ ] CHK027 SC-001 的「无第二份枚举」是否附带**允许的例外集**？需求自身就含有通道分类的定义性正文（`:36`、`:224`–`:226`），而 One-Source-Of-Truth 纪律允许「钉在测试里的字面量」与「机器再生成的副本」两类重复；不声明例外集时，判据无法区分违规重复与合规重复。 `[Measurability, Ambiguity, Req §SC-001]`

- [ ] CHK028 SC-003 的逐字节比较对象是否被指名，且时间戳类字段是否被排除？判据写「输出与退出码逐字节相同」（`:295`），但「输出」没有指名对象；若它是探测记录，则记录形态里的时间戳字段使逐字节相同按构造不可达。 `[Measurability, Ambiguity, Req §SC-003]`

- [ ] CHK029 SC-003 的工作树判据是「探测前后无变化（delta）」还是「探测前后均为空」？同一句里两者并存（`:295`：「探测前后工作树无新增或改动文件」+ 判据「`git status --porcelain` 探测前后均为空」）；在任何已有状态的工作树里，后者按字面不可满足。需求是否指名探测前的基线读数？ `[Measurability, Conflict, Req §SC-003 / §FR-008]`

- [ ] CHK030 SC-002 的抽样框是否被定义？「**任取一条**本特性引入后产生的派发记录」（`:294`）没有说明总体、抽样条数、是否必须覆盖两条通道，也没有指名由谁判定「可解析」；而判据依赖的字段名在需求内不存在（见 CHK002）。 `[Measurability, Gap, Req §SC-002]`

- [ ] CHK031 条件式成功判据（SC-008 `:300`「**若**引入新回传载体…」）在其前件不成立时的**裁定**是否被定义？需求未说明「前件不成立」记为 pass、not-applicable 还是 vacuous；SC-005（`:297`）要求「同一夹具在两条通道下各执行一次结算」，而需求从未授权用夹具替代真实协议通道来满足一条 `final` 路径判据。 `[Measurability, Gap, Req §SC-005 / §SC-008]`

- [ ] CHK032 SC-010 的「镜像一致性检查**通过**」（`:302`）是绝对谓词还是相对基线的允许增量？需求未指名基线 referent；「变更集内 `.specify/` 运行时副本的改动**均有对应框架源改动或由既有同步命令产生**」这一析取式也使判据接近不可否证（任何运行时改动都可被归因为同步命令产生）。 `[Measurability, Ambiguity, Req §SC-010]`

- [ ] CHK033 SC-013 的计数单位是否被定义，且日期腿是否允许占位值满足？判据要求「每条外部事实带 URL、发布/更新日期与访问日期」（`:305`），但需求未说明「来源未标注日期」这一占位写法是否满足日期腿，也未说明「逐条对应」在调研问题被拆成子小节时如何判。 `[Measurability, Ambiguity, Req §SC-013]`

## Scenario Coverage（场景覆盖）

- [ ] CHK034 「探测手段缺失」与「探测命令不存在」是否被区分为两种具名读法？US2 AS3（`:92`）把「探测超时、输出不可解析或**探测手段缺失**」一律读作「无法判定」，而 Edge Case `:148` 把「**探测命令不存在**、CLI 不暴露任何协议面」读作「不支持」；两者都涉及「缺失」，需求未给出判别规则。 `[Coverage, Conflict, Req §US2 AS3 / §Edge Cases]`

- [ ] CHK035 「协议面已声明但载体形态不可采纳」这一实际会发生的情形是否被需求覆盖？Edge Cases 只预期「不支持」与「无法判定」两种失败（`:148`–`:149`），没有一条边界条目覆盖「有协议面、但其载体形态在本框架约束下不可采纳」；而这正是本线真实读数所属的类别。 `[Coverage, Gap, Req §Edge Cases]`

- [ ] CHK036 需求是否为「探测读数为 `支持` 但派发时协议面不可用」（`:150`）与「协议通道在运行中途失效」（`:151`）给出与既有结算契约的衔接判据？两条边界条目都要求「按既有结算契约判定」，但未指名被引用的既有节或判定引擎动作。 `[Coverage, Gap, Req §Edge Cases:150-151]`

## Edge Case Coverage（边界覆盖）

- [ ] CHK037 需求是否声明「并发写者各自产生通道记录必须落在不同路径」（`:156`）的**验证义务**？该边界条目只写「必须落在不同路径；派生索引即读即建」，未说明由什么读数证明（模拟两个写者的测试？路径集合不相交的断言？），因此 FR-022（`:197`）的并发安全义务没有可判定出口。 `[Edge Cases, Gap, Req §FR-022 / §Edge Cases:156]`

- [ ] CHK038 「既有 runner 不支持该形态」（`:154`）的两种处置是否被需求择一？该条目写「不得为此新建第二 runner；按回退处理并记录，**或**按 owner 页修订扩展既有 runner（由 plan 阶段裁定）」——一个 MUST NOT 之后跟一个由下游裁定的二选一，需求本身没有给出裁定规则。 `[Edge Cases, Ambiguity, Req §Edge Cases:154]`

- [ ] CHK039 「legacy 记录没有通道字段」（`:155`）与「同一次派发被重试」（`:153`）两条边界是否给出可判定的读法？`:155` 只写「按既有 legacy 规则处理，不得改写，也不得据此推断通道」，未指名既有 legacy 规则的 owner；`:153` 只写「新 label 即新尝试」，未说明旧尝试的通道记录是否必须保留、保留多久。 `[Edge Cases, Ambiguity, Req §Edge Cases:153-155]`

## Non-Functional Requirements（非功能需求）

- [ ] CHK040 探测的**时间上界**与能力读数的**假阴性容忍度**是否被量化？FR-009（`:178`）要求每种失败读法有具名结果，Edge Case `:149` 提到「探测超时」，但需求未给出时间上界的数值、owner 或缺省；需求也未声明「可执行文件里存在协议标记」与「协议握手可用」哪一种构成 `支持`，以及由此产生的假阴性是否可接受。 `[Non-Functional, Gap, Req §FR-008 / §FR-009 / §Edge Cases:149]`

---

## Notes

- **本清单与 `checklists/requirements.md` 并存**：后者是 requirements 阶段的自检产物（21 项全部 `[x]`），本清单是 checklist 阶段的新增产物，两者不合并、不互相覆盖。本清单**不**回答任何条目；回答按 `create-checklist` 技能的 recheck 形态另开 `checklists/recheck-<date>-<topic>.md`，原清单的未勾选行保留为历史。
- **一条与既有 checklist 相关的需求侧观察（不作为本清单条目，因为它是对既有清单产物的判读而非对需求文本的提问）**：`checklists/requirements.md:7` 声明其全部计数来自一次 `validate-requirements.py` 运行并记 `scanned: 281 lines`，同时声明「no clarification write-back landed afterwards, so no re-run was required」；同一命令在本次运行读数为 `scanned: 343 lines, 44 definition rows`。`:24` 的「9 条边界」列出了 8 个名字，而需求实际有 12 条边界条目（`:148`–`:159`）。这意味着该清单的 `[x]` 是在 clarify 改写之前的文本上判定的。
- **范围外观察（不作为清单条目）**：`plan.md` § Phase 1 记 `research.md` 承载「43 条来源」，与 `research.md` `## 来源清单` 的 43 条编号条目一致；全文唯一 URL 数为 50（含「抓取失败」与「仅搜索结果摘要」两组明确标注为不作为证据的条目）。该差异属 plan 产物的表述精度，不属需求质量。
- **本阶段为文档型阶段**：TEST BUDGET 记 `not-run-docs-only`（`test-evidence/checklist.jsonl`）。本阶段未写实现代码、未写测试、未改 `requirements.md` 的 FR/SC 语义、未触碰任何 plan 产物（`PLAN-EDIT` 声明为空）。
- 本清单的条目数 40（软上限 40），可追溯率 100%——每条都带 `[Req §…]` 或 `[Gap]` / `[Conflict]` / `[Ambiguity]` / `[Dependency]` 标记。
- Items marked incomplete require spec updates before `/speckit.analyze` / `/speckit.implement` — 本清单条目仍全部为未完成项（保持全未勾；条目行号锚点形成于旧版正文，使用前须按当前 `requirements.md` 重定位）。
