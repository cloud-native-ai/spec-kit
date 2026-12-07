# Requirements-Quality Checklist: Closure Hard Gate — 闭合硬门（implement 收尾的记录式硬门）

**Purpose**: 检验 Feature 115 需求文本（6 FR / 5 SC / 4 Shared Strings / 7 条 A 裁定 / 3 个用户故事 / 8 条边界案例）在 plan 与 tasks 之后的**写作质量**——硬门四要素与 U4 两读数的封闭性、「确切树」与「定稿」的可判定性、夹具类别与失败模式的一致性覆盖、单一所有者与指针边界、稳定边界与包含性声明的完备、退出码 2 两个分支的证据语义、以及每条 FR/SC 的可追溯性。每条都是对需求文本（或它点名的 owner 行 / plan 前提）的提问；凡只有跑一遍产品才能回答的条目，本身就是本清单的缺陷。
**Created**: 2026-11-30
**Feature (Requirement Scope)**: `115-closure-hard-gate` → Feature 115 Closure Hard Gate（[feature detail](../../../features/115-closure-hard-gate.md)；index 行 115 当前 `Planned`；本阶段不推进生命周期）
**Requirements (What)**: [../requirements.md](../requirements.md) — 本轮机械读数（2026-11-30，`validate-requirements.py`，逐字输出见 `../test-evidence/checklist-requirements-validator.txt`）：`status: ok`，**175 行 / 11 definition rows / 4 shared strings / 0 error / 0 warning**；程序计数（`../test-evidence/checklist-spec-readings.txt`）：**6 FR**（FR-001…FR-006）、**5 SC**（SC-001…SC-005）、**4 STR**（STR-001…STR-004）、**7 条 A 裁定**（A-01…A-07）、**3 个用户故事**、**8 条 Given/When/Then**、**8 条 Edge Cases**、**4 行 Runtime Stack**（RS-001…RS-004，全部 signed-contract）、**2 段 Clarifications 会话**。
**Specifications (How, context only)**: [../plan.md](../plan.md)（EP-001…EP-008；24 条宪法行）、[../research.md](../research.md)（22 measurements / 8 design decisions）、[../data-model.md](../data-model.md)（7 实体 E-1…E-7 / 12 不变量 I-1…I-12）、[../contracts/](../contracts/)（**2 文件 / 20 条款**：C-101…C-112 与 C-201…C-208）、[../quickstart.md](../quickstart.md)（S-1…S-6 + teardown）、[../tasks.md](../tasks.md)（24 任务；20/20 条款各恰认领一次）、[../feature-ref.md](../feature-ref.md)（FR/SC 追溯表）——**只**用于暴露需求的缺口、歧义与冲突，**从不**为它们自身打分。
**Readers**: 按 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者判定——需要决定「本需求集能否放行到 analyze / implement」的框架维护者与驱动操作者；不新建读者基准。
**Reading scenario**: 复核者打开本文件，决定三件事：(1) 哪几条需求缺陷必须在 analyze / implement 之前修掉；(2) 哪些项可登记为「已裁定、由下游承载」而放行；(3) 哪些项因判据依赖尚未落地的测量而保持开放。按条末的 `[Req §…]` / `[contracts §C-NNN]` / `[plan §…]` / `[tasks §…]` 锚回到正文逐字核对。
**Focus / Depth / Audience**: Focus = 前两个相关簇——① **记录式硬门与两读数语义**（FR-001 / FR-003 / SC-001 / SC-002；A-02…A-04、A-07；8 条边界案例）；② **稳定边界与单一所有者**（FR-002 / FR-004 / FR-005 / FR-006；SC-003…SC-005）。Depth = **Standard**（默认；清单已达 40 条软上限，按风险优先级取舍）。Audience = **Reviewer**。无人值守自裁决（不访谈）：技能的三个意图澄清问题由阶段简报与默认值预答——Depth Standard / Audience Reviewer / Focus 上述两簇——记录于此，不再提问。
**Detection path**: same-author 条件**不成立**——`requirements.md` / `plan.md` / `tasks.md` 及各设计产物由本无人值守 SDD 线内的独立阶段执行体在此前会话中撰写（提交链 `74534bd7a…ac88781dd`），本执行体未参与任何被分析制品的撰写；按 `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires 的「制品先于本次会话 / 作者不同」分支，门不触发，未派发 fresh-context 检测代理。缺口扫描由本执行体直接完成（有界直读）；可机械核对的前提（FR / SC / STR / A / US / 场景 / 边界 / RS / 条款 / 任务计数）均以程序读数当场取证，见 Notes。

**Note**: 由 `/speckit.checklist` 按 `.specify/skills/internal/create-checklist/SKILL.md` 生成；方法论 owner 为 `.specify/shared/guidelines/checklist-methodology.md`，结构模板为 `.specify/templates/checklist-template.md`。本清单是**测量器械**：每条是问句，`[ ]` 表示等待下游判定；判读义务不属于本阶段（owner：驱动 `references/dispatch-recipes.md` § Recipe 4 的 checklist 门——条目满足判定由 implement 的 checklist 豁免门接管）。答「否」产出的是对 `requirements.md` 的 finding，不是一条实现任务。

## 一、义务完整性（Completeness）

- [ ] CHK001 - 需求是否把 owner 页硬门义务的四要素逐项写全并各自有 FR 锚——(a) 翻转与完成信号之前对**将被闭合的确切树**运行判定、(b) 完整载荷经引擎声明的 `--json-out` 写入阶段证据固定文件、(c) `block` 禁止两载体写入 `Implemented` 且禁止完成信号、(d) 退出码 2 是输入缺陷、永不读作 `accept`——外加「读数与证据义务而非第五条件」的非声明句；有无任一要素只存在于契约而不在需求正文？[Completeness, Req §FR-001/§FR-002, contracts §C-101]
- [ ] CHK002 - U4 增补读数是否以**封闭集**写全——载荷读取（缺失 / 为空 / 不可解析）、载荷 verdict、独立复跑、豁免复现、仅 verdict 比较、读数留痕——且每种失败形态都写明后果（判未完成、点名缺失项或读数、下一阶段不派发）？[Completeness, Req §FR-003, §A-02/§A-04, contracts §C-107/§C-108]
- [ ] CHK003 - 与闭合相邻的全部既有载体是否各自被点名到 **owner 指针**而非复述内容——特性索引行与详情文件两载体、完成哨兵字面量、smoke 记录、阶段证据——使「写入 `Implemented`」与「发出完成信号」在执行侧无歧义？[Completeness/Traceability, Req §A-07, §FR-006, §Shared Strings]
- [ ] CHK004 - 载荷的「证据而非存储」定位是否写出与稳定边界相关的后果——不新增存储 / 注册表 / 台账、固定文件承载最后一次（闭合用）读数、更早结论不静默丢弃——并与 FR-006 的零新增声明同读一致？[Completeness, Req §A-03/§FR-006, contracts §C-106]
- [ ] CHK005 - 需求是否要求执行侧回传点名载荷路径与 verdict，并把「执行侧回传」界定为阶段返回面（而非 review 派发载荷或其它记录面）？[Completeness, Req §FR-001, §US1 场景 1, contracts §C-103]

## 二、表述清晰与可判定（Clarity & Decidability）

- [ ] CHK006 - 「全部 implement 产物定稿」是否被量化为可判定谓词（任务行状态、`SC-NNN_status` 行、smoke 三字段、阶段证据条目），还是「确切树」边界依赖一条未写出的完整性规则？[Clarity, Req §A-07/§FR-001, contracts §C-106]
- [ ] CHK007 - 「相同豁免集」是否给出机器可判定的同一性（取自载荷的哪个字段、元素语法、集合相等还是序列相等），且「无法复现」被限定为可判定条件？[Clarity/Measurability, Req §A-04, §Edge Cases, contracts §C-112]
- [ ] CHK008 - U4 读数四元组（命令、退出码、verdict、载荷指针）所依据的「既有阶段状态记录约定」是否点名到可定位的 owner，还是只能由读者反推？[Clarity/Traceability, Req §FR-003, driver § efficiency-model §2.3]
- [ ] CHK009 - 驱动参考被允许携带的「U4 读数程序」与 FR-004 禁止的「复述」之间边界是否可判定——载荷路径、`block` / 非 `accept` 的失败处置、豁免复现三项各属哪一侧？[Ambiguity, Req §FR-003/§FR-004, contracts §C-107/§C-109]
- [ ] CHK010 - FR-002 的「保持既有结构不变」是否给出可判定的内容边界（哪些文本 / 表格必须逐字不动），新增小节的落点是被约束还是被明确委托给 plan？[Clarity, Req §FR-002, contracts §C-101/§C-102]
- [ ] CHK011 - 「阶段证据索引」（更早 `block` 结论的留存处）是否是框架内已定义的产物——路径、形态、owner、写入义务——还是仅 Feature 114 的实例文件、框架面无定义？[Ambiguity/Dependency, Req §A-03, §FR-001, §Edge Cases, contracts §C-106]

## 三、一致性（Consistency）

- [ ] CHK012 - SC-001 的三类夹具（缺记录 / 载荷 `block` / 载荷取自更早的树）是否与 § Measurement Sources 的三次读数（accept / block / 无记录）一致——「载荷陈旧」这一类是否真有申报的测量来源？[Consistency/Gap, Req §SC-001, §Measurement Sources, §US1 Independent Test]
- [ ] CHK013 - SC-002 的四类夹具是否覆盖 FR-003 的全部未完成条件——特别是空载荷 / 不可解析载荷、豁免无法复现、以及 U4 复跑以退出码 2 结束——还是只覆盖其点名的四类？[Coverage/Consistency, Req §SC-002/§FR-003/§A-04]
- [ ] CHK014 - 仅按 verdict 比较的规则是否只出现一次且无矛盾——`claimed_status` 的预期差异有解释、`waived` 只作为可比性前提而非比较轴、`reasons` 不被暗中比较？[Consistency, Req §FR-003, §Edge Cases]
- [ ] CHK015 - `block` 的后果在 FR-001、FR-002 的 owner 页要素、US1 场景 2 与 § Edge Cases 之间是否逐处一致——是否存在一条落 `Blocked` 却仍发出完成信号的路径？[Consistency, Req §FR-001/§FR-002, §US1, §Edge Cases, contracts §C-104]
- [ ] CHK016 - clarify 裁决 2 的手工路径豁免是否与 SC-001「发信号**或**写 `Implemented`」的触发读法一致，且不隐含第二条手工路径义务？[Consistency, Req §Clarifications, §SC-001/§FR-001]

## 四、可测量性与验收质量（Measurability & Acceptance Quality）

- [ ] CHK017 - SC-001 是否逐夹具可判——「不翻转」与「不发完成信号」各由什么可观察量证明、每次读数落在哪个证据产物？[Measurability, Req §SC-001, §Measurement Sources]
- [ ] CHK018 - SC-002 是否可执行——U4 是提示词层面的程序，测量器械（文本守卫还是真实 U4 演练）是否被申报，还是 SC-002 的措辞依赖一个不可观察的运行时行为？[Measurability, Req §SC-002, §Measurement Sources]
- [ ] CHK019 - SC-003 的字节比较是否点名 `base`（当前只写 `git diff <base>..HEAD -- <path>` 占位），冻结失败名基线的冻结时点与模块集是否被声明为封闭且按名称级比较？[Measurability, Req §SC-003, §Measurement Sources, contracts §C-202]
- [ ] CHK020 - SC-004 的「定义出现一次」在需求层是否给出可判定的匹配规则，还是整体委托给一条由 FR-005 才要求创建的新契约测试（该委托本身是否被声明为测量器械）？[Measurability, Req §SC-004/§FR-004, contracts §C-203]
- [ ] CHK021 - SC-005 的包含性声明是否完整（基线参照物、受判区间、允许差异类、集合外逐字节一致、集合内结构不变量），并点名每次闭合都会产生的阶段记账记录（session / feedback / exec-quant / state / knowledge / retention）？[Measurability/Gap, Req §SC-005, contracts §C-204/§C-205, tasks §Surfaced Anomalies]
- [ ] CHK022 - FR-005 的「红先绿后」是否是可观察的记录义务（命令、真实输出、退出码、逐测红因），而不是一句顺序声明；唯一测试入口是否写明？[Measurability, Req §FR-005, contracts §C-206]

## 五、场景与边界覆盖（Scenario & Edge-Case Coverage）

- [ ] CHK023 - U4 复跑以退出码 2 结束时的处置是否被定义（直接判未完成，还是修复后重跑），并与执行侧退出码 2 规则和 § Edge Cases「从不是 accept」一致？[Gap, Req §FR-001/§FR-003, §Edge Cases]
- [ ] CHK024 - 「载荷陈旧」是否给出可观察的同一性测试——树身份标识还是仅 verdict 相等——并说明其检测上限（陈旧载荷与新树复跑 verdict 相同即不可区分）？[Coverage/Clarity, Req §Edge Cases/§A-03, §SC-001]
- [ ] CHK025 - 载荷退化态（缺失 / 为空 / 不可解析 / 非 `accept`）是否只定义一次，并在 owner 页与 U4 程序之间同名同义使用？[Coverage/Consistency, Req §FR-001/§FR-003]
- [ ] CHK026 - `Planned → Blocked` 路径与本门的关系是否写明——不发完成信号、无载荷义务、既有转换不变——且 SC-001 的触发语（发信号**或**写 `Implemented`）确实不对它施加义务？[Edge Case/Consistency, Req §Edge Cases, §SC-001]
- [ ] CHK027 - 非驱动手工路径是否被保持在载荷与 U4 义务之外，同时命令侧「先运行判定、后写状态」的既有义务仍在；有无文本意外把驱动义务扩展到手工路径？[Coverage, Req §Clarifications, §Edge Cases, §A-01/§FR-001]
- [ ] CHK028 - expression 类特性线的行为是否定死——不新增类别分支、按引擎既有 final 路径规则——且与驱动面对类别线的 U4 增补不冲突？[Edge Case/Consistency, Req §Edge Cases, §A-06]
- [ ] CHK029 - 执行侧退出码 2 分支的载荷语义是否写明——该分支不写载荷、已存在的旧文件不得被读作本次读数、错误证据落在何处——使「从不是 accept」在证据面可判？[Edge Case/Completeness, Req §FR-001, §Edge Cases, contracts §C-105]

## 六、非功能与依赖（Non-Functional & Dependencies）

- [ ] CHK030 - 非功能边界是否闭合且可追溯——零新增依赖、既有 CPython 基线、不新增存储 / 注册表 / 台账 / 派发机制、阶段序列与 watcher 不变——每条都能指到 FR-006 或 RS 行？[NFR/Dependency, Req §FR-006, §RS-002…§RS-004, contracts §C-111]
- [ ] CHK031 - `EVIDENCE_DIR` 是否以 owner 指针钉住（driver 骨架的既有定义），且「阶段证据目录」这一称谓与它的一特性一目录、跨阶段共享语义一致（固定文件名的重跑覆盖行为可判）？[Dependency, Req §A-03/§FR-001, plan §Project Structure]
- [ ] CHK032 - RS-001 的前提「既有契约测试现存且通过（实测）」是否仍然成立——plan 期读数已证伪（16 个既有失败名，EP-007）——若否，需求正文是否应显式承载 SC-003 的冻结基线回落判据？[Assumption/Conflict, Req §RS-001/§SC-003, plan §EP-007]
- [ ] CHK033 - 镜像与生成副本义务是否以 owner 指针表达——哪些副本必须与源逐字节一致、由哪个既有工具再生成——而不复述工具规则？[Dependency, Req §A-05, plan §Mirror Obligations]
- [ ] CHK034 - 每条 SC 的 Measurement Source 是否都给出可执行的读数（命令或夹具 + 证据路径），且不存在无来源的 SC 或有来源却不对应任何 SC 的测量？[Dependency/Measurability, Req §Measurement Sources, §SC-001…§SC-005]

## 七、可追溯与单一所有者（Traceability & Single Ownership）

- [ ] CHK035 - FR 与 SC 的双向映射是否无孤儿——每条 FR 至少落到一条 SC 或验收场景，每条 SC 至少回指一条 FR？[Traceability, Req §FR-001…§FR-006, §SC-001…§SC-005]
- [ ] CHK036 - 「既有闭合消费面」的集合是否封闭——FR-004 的「等」与 plan 声明的恰两个指针面（implement 命令 + implement 技能）——使指针落点集可从需求判定？[Ambiguity/Traceability, Req §FR-004, plan §Project Structure]
- [ ] CHK037 - 固定文件名普查规则（框架源恰两处；消费面指针行不得携带该名）是否可追溯到需求，还是纯设计判据？[Traceability, Req §FR-004/§SC-004, contracts §C-110]
- [ ] CHK038 - 全部 `[[STR-NNN]]` 引用是否可解析、`Consumed by` 行是否准确——包括 FR-002 的 owner 页要素是否消费固定名（STR-004）、驱动段是否为 STR-002 / STR-003 的消费者？[Traceability, Req §Shared Strings/§FR-002/§FR-003]
- [ ] CHK039 - SC-005 的基线参照物身份是否无歧义——需求写「本特性 requirements 收尾提交」，而 plan / 契约记录的 `6a8757bea` 在 git 历史中是 clarify 阶段的记账提交（requirements 阶段的提交为 `74534bd7a` / `4b940ceec`）？[Conflict/Traceability, Req §SC-005, plan §Mirror Obligations, contracts §C-204]
- [ ] CHK040 - 载荷字段集是否真正委托给引擎与其 owner（需求不复述字段清单），且「引擎字段可变」不被需求冻结——同时 `verdict` / `waived` 这两个被本特性消费的字段有稳定的语义锚？[Dependency, Req §A-03, §Key Entities, §FR-001/§FR-003]

## Notes

- **勾选与判读**：`[ ]` 是本阶段的默认形态——本阶段交付测量器械，不裁决条目满足；逐条作答属于 analyze / review 的判定职责，implement 的 checklist 豁免门（G5 纪律）读取本清单。答「否」即对 `requirements.md` 的 finding。
- **计数（footer）**：共 **40 条**，CHK001…CHK040；**40/40（100%）** 携带至少一个追溯锚（`[Req §…]` / `[contracts §C-NNN]` / `[plan §…]` / `[tasks §…]` / `[Gap]` 等），满足 ≥80% 下限；soft cap 40 未超出；CHK 编号唯一且顺序连续；无 `Verify` / `Test` / `Confirm` / `Check` 开头的实现检验式条目；无仅能靠运行产品回答的条目。程序读数见 `../test-evidence/checklist-selfcheck.txt`。
- **维度计数（按每条的主维度）**：Completeness **5**、Clarity **4**、Ambiguity **3**、Consistency **4**、Coverage **4**、Measurability **6**、Gap **1**、Edge Case **3**、NFR **1**、Dependency **4**、Assumption **1**、Traceability **3**、Conflict **1** ＝ **40**。
- **章节计数**：一 5（CHK001–CHK005）/ 二 6（CHK006–CHK011）/ 三 5（CHK012–CHK016）/ 四 6（CHK017–CHK022）/ 五 7（CHK023–CHK029）/ 六 5（CHK030–CHK034）/ 七 6（CHK035–CHK040）＝ **40**。
- **覆盖矩阵（FR，6/6；程序读数，字面 ID 命中）**：FR-001 CHK001,CHK005,CHK006,CHK011,CHK015,CHK016,CHK023,CHK025,CHK027,CHK029,CHK031,CHK035,CHK040；FR-002 CHK001,CHK010,CHK015,CHK038；FR-003 CHK002,CHK008,CHK009,CHK013,CHK014,CHK023,CHK025,CHK038,CHK040；FR-004 CHK009,CHK020,CHK036,CHK037；FR-005 CHK020,CHK022；FR-006 CHK003,CHK004,CHK030,CHK035。
- **覆盖矩阵（SC，5/5；程序读数，字面 ID 命中）**：SC-001 CHK012,CHK016,CHK017,CHK024,CHK026,CHK034,CHK035；SC-002 CHK013,CHK018；SC-003 CHK019,CHK032；SC-004 CHK020,CHK037；SC-005 CHK021,CHK034,CHK035,CHK039。
- **引用条款（17/20，非完备性声明）**：C-101 CHK001,CHK010；C-102 CHK010；C-103 CHK005；C-104 CHK015；C-105 CHK029；C-106 CHK004,CHK006,CHK011；C-107 CHK002,CHK009；C-108 CHK002；C-109 CHK009；C-110 CHK037；C-111 CHK030；C-112 CHK007；C-202 CHK019；C-203 CHK020；C-204 CHK021,CHK039；C-205 CHK021；C-206 CHK022。C-201 / C-207 / C-208 未在条目中引用（其守卫对象由 tasks 的 20/20 认领覆盖，不在本清单的计量单位内）。
- **机械读数（2026-11-30，本阶段当场取证）**：`validate-requirements.py` → `status: ok`，**175 行 / 11 definition rows / 4 shared strings / 0 error / 0 warning**（`../test-evidence/checklist-requirements-validator.txt`）；程序计数（`../test-evidence/checklist-spec-readings.txt`）：6 FR / 5 SC / 4 STR / 7 A / 3 US / 8 场景 / 8 Edge Cases / 4 RS / 2 Clarifications 会话；`contracts/` 2 文件 20 条款（12 + 8）；`plan.md` 8 EP；`tasks.md` 24 任务行。
- **same-author 检测门**：不成立（见 Detection path——制品先于本次会话、由独立阶段执行体撰写）；检测路径为直接有界读，未委派 fresh-context 代理，不以委托路径冒充直接读。
- **本阶段无 plan-owned 改动**：本文件位于 `checklists/`；`plan.md` / `data-model.md` / `contracts/` / `quickstart.md` / `research.md` / `feature-ref.md` 未被触碰。
- **新增而非覆盖**：本文件为 checklist 阶段**新增**清单；requirements 阶段产出的 `checklists/requirements.md` 保持原样（未被覆盖、未刷新）。同轮不生成 recheck 文件（本阶段无「回答早前条目」的动作）。
- **待下游裁定的观察（不阻塞本阶段）**：`[Gap]` / `[Ambiguity]` / `[Conflict]` / `[Assumption]` 条目指出的候选确认点——SC-001 夹具类与测量来源的错位（CHK012）、SC-002 与 FR-003 失败模式的覆盖差（CHK013）、「阶段证据索引」无框架 owner（CHK011）、U4 复跑退出码 2 未定义（CHK023）、执行侧退出码 2 的载荷语义（CHK029）、SC-003 的 `<base>` 占位（CHK019）、SC-005 未含阶段记账类（CHK021）、RS-001 已被证伪的前提（CHK032）、FR-004「等」的开放集（CHK036）、基线参照物身份（CHK039）、载荷字段集 owner（CHK040）——由 `/speckit.analyze` 或实现阶段按判据取证，不在本阶段预先裁定。
- **Feature 状态**：本轮位于 `/speckit.implement` 之前，按 Feature Integration Protocol，checklist 不发起 `Implemented → Ready for Review` 迁移，仅产出清单；`.specify/features.md` 行 115 维持 `Planned`。