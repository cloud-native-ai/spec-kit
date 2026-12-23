# Requirements-Quality Checklist: Pinning Audit（钉住审计）— 审计引擎契约、声明事实与强调语义、owner 两轴与分发守卫的高风险复核

**Purpose**: 检验 Feature 132 需求文本（`requirements.md`）的**写作质量**——委托原文与范围闭合边界是否可复算、只读确定性审计引擎的 CLI / 缺省根 / 退出码 / 只读与确定性判据是否无歧义、扫描面 `source-shadows-runtime` 选边与排除项边界是否可判定、四份声明事实的必填键 / 值域 / 登记形态是否闭合、内联 `<!-- pin` 声明语法与 `path#Heading` locator 及不可读载体的错误边界是否完整、主题身份 / 强调组 / 第二 owner / 双内联冲突的判定口径是否自洽、预算委派与例外输出类是否覆盖 `templates` 族与混合声明、120 owner 语义与两轴区分及两传感器边界是否一致（含 SC-005 与既有基线红项的冲突）、`plan` / `implement` 接线锚点与 fresh-init 分发是否可判定、守卫红 / 绿与冻结基线 / 红先义务是否可复算、SC-009 包含性封闭与阶段证据时效是否自洽。每一条都是对需求文本（或它点名的契约条款 / 假设条目 / 前提行）的提问，**不是**对实现行为的检验：凡只有跑一遍产品才能回答的条目，本身就是本清单的缺陷。
**Created**: 2026-12-18
**Readers**: 按 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者判定——需要决定「本需求集能否从 checklist 放行进 analyze / implement」的框架维护者与 implement 操作者；不新建读者基准。
**Reading scenario**: 复核者打开本文件，决定三件事：(1) 哪几条需求缺陷必须在 implement 之前修掉；(2) 哪些项可登记为「已裁定、由下游承载」（裁判归 Clarifications、plan 的 Decision Tensions T-001…T-003、契约条款或 plan 产物）而放行；(3) 哪些项因判据依赖尚未落地的机制（新引擎、四份事实、守卫模块、冻结基线、fresh-init fixture）而保持观察。按条末的 `FR-…` / `SC-…` 锚回到需求正文逐字核对。
**Feature (Requirement Scope)**: Feature 132 Pinning Audit（钉住审计）— `.specify/features/132-pinning-audit.md`（status: **Planned**）。本清单位于 `/speckit.implement` 之前，按 Feature Integration Protocol（`/speckit.checklist` 仅在 implement 之后才发起 `Implemented → Ready for Review`）不发起状态迁移；状态保持 `Planned`，本阶段只在 registry 两载体追加 checklist 落盘记录。
**Requirements (What)**: [../requirements.md](../requirements.md) — 本轮机械读数（2026-12-18，`validate-requirements.py`，逐字输出见 `../test-evidence/checklist-gates.txt`）：`status: ok`，**369 行 / 30 definition rows / 8 shared strings / 0 error / 0 warning**，`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` / `assumptions-required` 全 pass。程序计数（`../test-evidence/checklist-spec-readings.txt`）：**20 FR**（FR-001…FR-020）、**10 SC**（SC-001…SC-010；`Path: final` 6 / `supporting` 4）、**6 用户故事**、**21 条验收场景**、**15 条 Edge Cases**、**16 条 A 裁定**（A-01…A-16）、**12 行 Runtime Stack**（RS-001…RS-012）、**7 条 Execution Premises**（EP-001…EP-007；需求表 `verified` 5 / `unverified` 2）、**10 条澄清问答行**（两场会话 6 + 4）、**8 个共享字面量**（STR-001…STR-008）。
**Specifications (How, context only)**: [../plan.md](../plan.md)（Constitution Check 26 行 / Decision Tensions T-001…T-003 / PA1…PA10 / Expected Artifact Set 46 成员 / Fact Impact Sweep 13 事实标题，affected 2 / Execution Premises 7 行全部 verified）、[../tasks.md](../tasks.md)（**48** 任务行 T001–T048 / 9 相位 / Tests Mode ON / GATE-1…GATE-5 / DoD-1…DoD-6 / 绿点 33 条款 C-01…C-33 各恰认领一次）、[../contracts/](../contracts/)（**4 文件 / 33 条款**：declaration-and-emphasis C-01…C-09 / audit-entry C-10…C-20 / owner-and-sensors C-21…C-26 / wiring-and-distribution C-27…C-33）、[../data-model.md](../data-model.md)（E-1…E-11 / I-01…I-13 / V-01…V-16）、[../quickstart.md](../quickstart.md)（S-1…S-5）、[../feature-ref.md](../feature-ref.md)（17 交付根 / 镜像映射 / FR→条款 20 行 / SC→证据 10 行）——**只**用于暴露需求的缺口、歧义与冲突，**从不**为它们自身打分。
**Focus / Depth / Audience**: Focus = top 2 relevance clusters（技能 §2 缺省自裁）——簇 A：只读确定性审计引擎 + 四份声明事实 + 声明 / 强调语义（FR-003…FR-012，SC-001…SC-004）；簇 B：120 owner 语义与两传感器边界 + 接线分发 + 守卫与阶段证据闭合（FR-001、FR-002、FR-013…FR-020，SC-005…SC-010）；另按方法论补齐依赖、前提与假设闭合面。Depth = **Standard**（本文件 40 条，在方法论软上限 40 之内）；Audience = **Reviewer**。技能 §2 的三个意图澄清问题（scope refinement / depth calibration / audience framing）已按阶段简报的缺省裁决记录于此，未向用户提问；无用户指定条目需合并。
**Detection path**: same-author 条件**不成立**——`requirements.md`、`plan.md`、`tasks.md`、`contracts/` 由本无人值守 SDD 线内相互独立的阶段执行体（U1–U4）撰写，本执行体未撰写所分析的任何制品；按 `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires 的「制品早于本会话 / 作者不同」分支，门不触发，未派发 fresh-context 检测代理。缺口扫描由本执行体直接完成；可机械核对的前提（FR / SC / US / Edge / A / RS / EP / Q / STR / 条款 / 任务 / PA / EAS / 绿点）均以程序读数当场取证，见 Notes 与 `../test-evidence/checklist-spec-readings.txt`。

**Note**: 由 `/speckit.checklist` 按 `.specify/skills/internal/create-checklist/SKILL.md` 生成；方法论 owner 为 `.specify/shared/guidelines/checklist-methodology.md`，结构模板为 `.specify/templates/checklist-template.md`。勾选一条的唯一依据是**需求文本本身**（或该条目点名的 owner 行 / 契约条款 / 假设条目）给出了答案；答「否」产出的是对 `requirements.md` 的 finding，不是一条实现任务。本文件是 checklist 阶段的**新增 dated 文件**；requirements 阶段的 `checklists/requirements.md` 是历史记录，不被刷新或改写；后续答复按技能规定的 append-only 形态写入新的 `recheck-<date>-<topic>.md`。

## 一、委托原文保真与范围边界 (Requirement Clarity & Traceability)

- [ ] CHK001 - 「派发简报 §1.1」作为逐字比对的 canonical 参照物是否持久可寻——该简报位于受制裁临时根（`.specify/.tmp/sdd-loop/tmp/132-pinning-audit/brief-requirements.md`），临时载体清理后复核者拿不到参照原文；需求是否声明一个持久副本或指纹（哈希 / 字符数摘要）作为复算锚？ [Clarity, Dependency, FR-001, SC-008]
- [ ] CHK002 - 「逐字承载」的比较载荷边界是否写明——`**Input**: User description: "…"` 的前缀、引号、末尾标点与首尾空白是否在被比较的字符窗口之内，「引号内文本是简报原文逐字符子串」的比较方向与窗口如何裁定，Commission Fidelity 下的「转述」面是否覆盖下游概述与假设条目？ [Ambiguity, Measurability, FR-001, SC-008]
- [ ] CHK003 - FR-002 的可复算判据「变更集范围审计与结构化搜索无新增机制」是否给出判定面——哪些路径 / 关键词 / 声明形态构成「第二套钉住机制 / 存储 / 注册表 / 评分器」的正例与反例，「既有 120 闭集成员」与「既有 spec 目录（129 及更早）」的外延是否封闭？ [Ambiguity, Measurability, FR-002, SC-005]

## 二、审计入口 CLI、退出码与只读确定性 (Requirement Clarity & Measurability)

- [ ] CHK004 - `--workspace-root` 显式值的有效性边界是否写全——「已存在目录」是否足以接受不含 `.specify` 或非仓库的工作区、指向文件或符号链接时的行为，`find_repo(<引擎文件路径>)` 返回空值或引擎位于仓外时缺省根如何落定？ [Ambiguity, Edge Cases, FR-003, SC-001]
- [ ] CHK005 - 「只读 / 零写盘」的判定范围是否明确——只测工作树哈希还是覆盖临时目录与字节码缓存位置，「零网络」如何探针化，以及预算委派调用 `skill-shape.py` 这一唯一子进程的只读前提由谁保证？ [Ambiguity, Measurability, FR-003, FR-008, SC-001]
- [ ] CHK006 - 「未声明选项（含裸 `--` 之后的选项）必须在读取任何输入前以退出 2 拒绝」是否覆盖位置参数、短选项与 `--workspace-root=` 空值形态，`-h` / `--help` / `--version` 在与其他选项同现时的优先级是否写明？ [Ambiguity, Edge Cases, FR-003, FR-010, SC-001]
- [ ] CHK007 - 退出码 2 的输出义务是否在需求层写明——「退出 2 不输出读数」只在契约条款成文，错误消息写到 stdout 还是 stderr、是否禁止输出部分读数，需求文本能否独立判定？ [Gap, Clarity, FR-009, SC-001]
- [ ] CHK008 - JSON 顶层键 `exit_scope` 的取值域及其与进程退出码的映射是否在需求文本中定义（FR-009 只列键名，取值 `clean` / `findings` / `unreadable-carrier` 仅见于契约）？ [Gap, Ambiguity, FR-009, SC-001]
- [ ] CHK009 - 「两次运行逐字节相同」的确定性边界是否可判定——排序键 `(path, line, label)` 并列时（同一行同标签多条 finding 或 exception）次级排序或去重规则是否定义，比较是否限定同一工作树与同一环境（不含时间戳 / 绝对路径 / 环境值）？ [Ambiguity, Edge Cases, FR-009, SC-001]

## 三、扫描面与四份声明事实 (Requirement Completeness & Clarity)

- [ ] CHK010 - `source-shadows-runtime` 选边的「存在」口径是否写明——源根以目录存在计还是以目录含 `.md` 计，混合形态（部分族源根存在、部分族仅 runtime 根存在）时 runtime 根与 instruction 面是否仍被扫描？ [Ambiguity, Edge Cases, FR-004, FR-012]
- [ ] CHK011 - 扫描面排除项的边界是否可判定——「测试载体与夹具」「spec 目录下的 dated 记录」「机器再生成镜像副本」在需求层是否有可核对的路径集合或派生规则，排除由扫描面事实声明到何种粒度？ [Ambiguity, Clarity, FR-004, FR-012]
- [ ] CHK012 - 四份事实的字段值域是否在需求层写全——FR-011 列出必填键 `fact` / `kind` / `statement` / `consumers` / `former_carriers`，但 `kind` 的取值域（`closed-set` / `mapping`）、`former_carriers` 空序列、`consumers` 精确值，以及 [[STR-004]] 的 `families` 元素键（`name` / `source` / `runtime`）与 `exclusions` 条目形态是否可由需求本身判定？ [Completeness, Clarity, FR-011, FR-012, SC-002]
- [ ] CHK013 - 「在 `shared/declarations/contract.yaml` 的事实登记块中追加登记」的登记形态是否唯一——flat-key 顶层键（093 / 105 / 110 先例）与 `registered_facts` 序列行两种读法在需求层并存，plan 的 Decision Tension T-001 已裁定取 flat-key；需求文本是否指认该裁决或给出判据？ [Ambiguity, Consistency, FR-011, SC-002]

## 四、声明语法、locator 与错误边界 (Requirement Completeness & Edge Cases)

- [ ] CHK014 - 声明块的字面边界是否写全——首行逐字 [[STR-002]] 与末行逐字 `-->` 是否禁止前导空白（缩进行是否还算声明）、「顶层行」如何定义，块内 `key: value` 两侧空白与值首尾空白是否被允许并如何归一？ [Ambiguity, Edge Cases, FR-005]
- [ ] CHK015 - 邻接性规则中「注释」的范围是否封闭——只算 HTML 注释（`<!-- ... -->`）还是任意注释形态，「最近的非空非注释行」是否包括围栏代码块行、列表标记行或另一声明块的边界行？ [Ambiguity, Edge Cases, FR-005]
- [ ] CHK016 - 违规合并与后续判定是否自洽——同一声明块同时违反块内约束与邻接性规则时是合为一条 `invalid-declaration` 还是两条；被判 `invalid-declaration` 的声明是否仍参与主题分组 / locator / 预算判定（只报一条还是叠加其他 finding）？ [Conflict, Ambiguity, FR-005, FR-007]
- [ ] CHK017 - `kind: emphasis` 的 `sites` 列表约束是否闭合——重复站点条目（如 `a|a`）是否满足「≥2 项」，含重复项是否构成违规，`sites` 的分隔与逐项 strip / 空项判定的口径是否写明？ [Ambiguity, Edge Cases, FR-005, FR-007]
- [ ] CHK018 - locator 的 `path#Heading` 解析口径是否可判定——`path` 以仓库根还是载体文件为基准，标题文本含多个 `#` 时按首个还是末个 `#` 切分，标题比较是否区分大小写与首尾空白，围栏代码块内的 `#` 行是否计入「恰出现一次」？ [Ambiguity, Measurability, FR-006, Edge Cases]
- [ ] CHK019 - `unreadable-carrier` 的报告字段与后续行为是否在需求层完整——`line` / `identity` 的取值（不可读载体与不可读目标是否一致）、不可读目标的声明是否跳过后续判定、同一不可读路径在多处被发现时的去重规则是否定义？ [Gap, Clarity, FR-006, SC-003]

## 五、主题身份、强调组、第二 owner 与双内联 (Requirement Clarity & Consistency)

- [ ] CHK020 - 强调组的「第一条」判定序是否写明——同一身份组内第二条及以后的 emphasis 判 `emphasis-incomplete` 时「第一条」按什么排序（`(path, line)` 序？），主 `site` 不在 `sites` 内时 finding 锚在 emphasis 声明还是主站点？ [Ambiguity, FR-007]
- [ ] CHK021 - 「≥2 个不同 owner 权威」是否把 owner 缺失计为一种取值——同逐字 `theme` 组内一条声明带 owner 目标、另一条无 owner 时是否构成 `second-owner`，权威值集合的比较是否对 locator 归一化？ [Ambiguity, FR-007]
- [ ] CHK022 - 「同一站点」的相等口径是否写明——`double-inline-conflict` 与「组内不同站点」按 locator 字符串逐字相等、还是按解析后的 `(path, heading)` 判定，同一目标的不同拼写或路径形态是否视为同一站点？ [Ambiguity, FR-007]
- [ ] CHK023 - 双内联冲突的 priority 语义是否闭合——「全部 priority 非空且互不相同」按整数值比较还是字面串比较，非 `kind: pin` 声明带 `priority` 是否允许、是否影响冲突裁决，≥3 条 inline 无 priority 时的 finding 条数是否明确（每站点一条）？ [Ambiguity, Edge Cases, FR-005, FR-007]

## 六、预算委派与例外 (Requirement Completeness & Measurability)

- [ ] CHK024 - `instruction` 面的预算节边界与上限解析是否可判定——「声明行之前最近的 `## ` 节」的结束边界是下一个 `## ` 还是任意级别更高标题或 EOF，节内多个 `N B` 上限标记取哪一个，字节数与上限的计量是否含标题行本身？ [Ambiguity, Edge Cases, FR-008, SC-004]
- [ ] CHK025 - 各族预算读数是否覆盖完整——FR-008 点名 `skills` 族、`instruction` 面与 `shared` 族，未提 `templates` 族的 inline 载体读数（data-model 与契约把它定为 `not-evaluable`）；`templates` 族是遗漏还是应归入未列即不评估，需求是否给出封闭读法？ [Gap, Completeness, FR-008, SC-004]
- [ ] CHK026 - 超预算载体存在混合声明时例外语义是否自洽——同一载体既有带 `exception` 又有不带 `exception` 的 inline 声明时，`budget-exceeded` 是否被整体抑制、未带例外的声明如何披露，「若无任何带 exception 的 inline 声明」的判定边界是否明确？ [Ambiguity, Conflict, FR-008, SC-004]

## 七、Owner 语义、两轴与两传感器边界 (Requirement Consistency & Coverage)

- [ ] CHK027 - 「相关守卫 MUST 在同一变更中更新且不削弱」的受影响钉值是否具名——需求未列 `FACES` 11→12、`len(keys) == 16` 计量、阈值字面量守卫与 dated 记录清单等钉点（仅 plan 与 tasks 点名）；需求层是否给出可复算清单或指认 plan 为其 owner？ [Completeness, Measurability, FR-013, SC-005]
- [ ] CHK028 - 新增说明表如何避开既有计量单位与阈值字面量守卫是否上升为需求约束——「不改写既有闭集与计量单位」是否涵盖「新表 MUST 使用与三张既有表不同的表头」与「新增文本不引入阈值字面量」，该判据目前只在契约条款成文？ [Clarity, Consistency, FR-013, SC-005]
- [ ] CHK029 - SC-005 的「既有 pinning 守卫相对冻结基线零新增失败（失败名 `comm -13` 为空）」与 FR-019 / SC-007 的「失败名相对冻结基线 `comm -13` 为空」是否一致——research 与 plan 记录 `test_pinning_distribution.py` 的两条测试在基线即红；SC-005 是否读作「零新增失败」而非要求修复既有红项（后者与 FR-002 不改写 120 规格目录矛盾）？（repair-r1：已一致，冲突消除） [Conflict, Consistency, FR-019, SC-005, SC-007]
- [ ] CHK030 - prompt-adherence 互引的「至多一条指针行」是否可判定——该指针行可落在哪一份载体（109 owner 文档 / 引擎 / 5 份事实中的哪一个）、由谁裁定「确需互引」，默认零字节差与例外批准方式是否写明？ [Ambiguity, Consistency, FR-014, SC-005]
- [ ] CHK031 - 「无第二注册表 / 持久存储 / 评分器 / pin 生命周期状态域」的判定面是否可复算——哪些文件、字段或持久状态会被判为违反（如 `exceptions` 输出类与「无例外注册表」的边界、finding 投影与生命周期状态的边界）？ [Ambiguity, Measurability, FR-002, FR-014, SC-005]

## 八、接线、双身份分发与守卫不回退 (Requirement Coverage & Dependency)

- [ ] CHK032 - 两命令模板的接线锚点是否精确可判定——「`## Skill Delegation` 节内 `**Outputs**` 条目之后」是紧邻下一行还是节内任意位置之后，新增条目是否要求「恰一条」，per-tool 副本的再生判据是否与模板逐字节对齐？ [Ambiguity, FR-015, FR-016, SC-006]
- [ ] CHK033 - 消费侧「树携带 pin 声明时运行一次」的触发判定是否可判定——由谁检测（`grep` 记号还是先运行引擎）、以什么信号判定「携带」，树不含声明时跳过与「运行一次得 0 声明」两种读法是否等价？ [Ambiguity, Measurability, FR-016, SC-006]
- [ ] CHK034 - fresh `specify init` 分发的验收 fixture 是否定义——所选 agent / 平台 / 脚本壳、临时根、复制入口（`specify_cli` 资产复制）与逐字节比较的产物清单是否写明，`specify init` 引擎自身是否声明为零改动消费？ [Gap, Measurability, FR-017, SC-006]
- [ ] CHK035 - 「既有测试断言不得削弱」的判据是否可复算——以测试名集合、断言计数还是 diff 复查判定，「仅允许按新结构同趟更新并披露」的披露落点（证据文件或提交说明）是否具名？ [Ambiguity, Measurability, FR-018, SC-007]

## 九、守卫、基线冻结与红先义务 (Requirement Measurability & Dependency)

- [ ] CHK036 - 「失败名相对冻结基线 `comm -13` 为空」的基线落点与采集形态是否具名——冻结时机（implement 起点槽位）、基线文件路径、`--names-out` 采集形态与比较命令是否在需求层给出指针或写明归 implement-feature 技能所有？ [Dependency, Measurability, FR-019, SC-007]
- [ ] CHK037 - 新增守卫的「红 fixture 与绿 fixture」「反例样本」粒度与红先义务是否可判定——「每项检查」指每个测试函数、每条契约条款还是每个断言面，「先红后绿」与红跑记录是否为需求义务（tasks 的 GATE-5 才引入）？ [Ambiguity, Coverage, FR-019, SC-007]

## 十、成功判据、范围闭合与阶段证据 (Requirement Measurability & Traceability)

- [ ] CHK038 - SC-009 的允许差异集是否覆盖全部本线产物——`plan.md` 的 Expected Artifact Set 与 `.specify/specs/132-pinning-audit/` 路径前缀下全部文件（含 `checklists/` 下本阶段新增 dated checklist、`checkpoints/`、`journal.md`、`test-evidence/`）及 `.specify/features/120-pinning-methodology.md` 的绑定注记是否均已明示；包含性声明能否放行这些路径？（repair-r1：SC-009 已显式命名上述路径） [Gap, Completeness, FR-002, SC-009]
- [ ] CHK039 - SC-009 的「未定义聚合词清零」与「结构不变量」是否可判定——哪些词属于「未定义聚合词」的封闭清单、由什么扫描判定，「允许集之内的结构不变量」（无占位、既有闭集与表头不变、指针可解析）是否在需求层列举或指认 owner？ [Ambiguity, Measurability, FR-018, SC-009]
- [ ] CHK040 - FR-020 与 SC-010 的 requirements 阶段钉值是否声明时效——`stage_base=3ee961a171565325fbab611b25f612746aa9c0ed` 与六项固定证据清单仅对 requirements 阶段成立（后续 clarify / plan / tasks / checklist 阶段各自以本阶段 `stage_base` 记 E3），需求是否明示该条范围与 A-14「本阶段」的时效？ [Consistency, Clarity, FR-020, SC-010]

## Notes

- **Deterministic validator run**: `python3 .specify/scripts/python/validate-checklist.py .specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md --requirements .specify/specs/132-pinning-audit/requirements.md --json` → exit 0，`status: ok`，0 error / 0 warning（四项结构检查 + soft-cap 全部 pass；`scanned: 40 items, 40 traceable, ratio 1.0`）；逐字输出见 `../test-evidence/checklist-gates.txt`，同一 JSON 载荷写入 `../test-evidence/checklist-validator-requirements-quality-2026-12-18.json`。
- **Requirements checker run**: `python3 .specify/scripts/python/validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` → `status: ok`，0 error / 0 warning（369 lines / 30 definition rows / 8 shared strings，七项检查全 pass）；逐字输出见 `../test-evidence/checklist-gates.txt`。
- **Reader / duplicate face run**: `python3 .specify/scripts/python/doc-consistency-check.py --faces reader,duplicate --path .specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md` → `faces: reader=pass duplicate=pass`，0 findings，rc 0；本清单头部按模板携带非空 `**Readers**:` 与 `**Reading scenario**:` 两行（位于前 40 个非空行内）。
- **Structural readings**: FR=20、SC=10（final 6 / supporting 4）、用户故事=6、验收场景=21、Edge Cases=15、A=16、RS=12、EP=7（需求表 verified 5 / unverified 2；plan 表全 verified）、Q=10、共享字面量=8；contracts=4 文件 / 33 条款（9 / 11 / 6 / 7）；plan：T=3、PA=10、Expected Artifact Set=46 成员、Fact Impact Sweep=13 事实标题（affected 2）、EP=7；tasks=48 行 / 9 相位 / DoD=6 / GATE=5 / 绿点 33 条款各恰认领一次；registry 132 行与详情文件状态均 `Planned`，`Total Features` 124 不变。命令与输出留档于 `../test-evidence/checklist-spec-readings.txt`。
- **Self-check**: 程序核对结果留档于 `../test-evidence/checklist-selfcheck.txt`——40 条、CHK001…CHK040 连续且唯一、40/40 携带追溯锚（FR / SC 锚或 `[Gap]` / `[Ambiguity]` / `[Conflict]` 标记）、40/40 携带质量维度标签、零违禁起手式；条目直接引用 20/20 条 FR 与 10/10 条 SC。本清单刻意不引用契约条款 `C-NN` 锚（`validate-checklist.py --requirements` 会把它按需求文件内的条款记号解析而判悬空），契约条款仅以文字「契约条款」提及。
- **Concurrency reading**: class `concurrent-by-default`；`requested=24 / effective=not_evaluated / effective_reason=single-unit`——本阶段写目标是单一新 checklist 文件与其证据，缺口扫描依赖同一份需求通读，属单一串行单元；无独立并行单元，无 dispatch / settle 区间读数。
- **Same-author detection**: 门不触发（所分析制品由本线 U1–U4 的独立阶段执行体撰写，早于本会话）；依据与理由见头部 `Detection path` 行。
- **Stage gate**: `pre-analyze-check.py` 的动作域只有 requirements / plan / tasks，没有 checklist 阶段算子——本次调用以 exit 2 的 usage error 留存为工具覆盖读数（`../test-evidence/checklist-gates.txt`），不作为对本制品的失败判定。`flow-class-check.py --action lookup --unit-id "spec:132-pinning-audit"` → `flow_class=execution` / `flow_type=-` / `source=declaration` / `marker=null`。
- **Traceability coverage**: 40/40 条（100%）携带至少一个可解析的 `FR-nnn` / `SC-nnn` 追溯锚，满足方法论 ≥80% 的要求；无条目以「跑一遍产品」才能回答。
- **Test budget**: 本阶段为文档型阶段（docs-only），按 targeted-set-v1 在 `../test-evidence/checklist.jsonl` 记录 E3 `stage-status` 行（`status=not-run-docs-only`、`stage_base=eda2cd8d2`），未运行测试套件、未调用裸 pytest。
- **Checklist history**: requirements 阶段的 `checklists/requirements.md`（2026-12-18，验证性质、全勾选）保持不动；本文件是本阶段新增的 dated 文件，其未勾选行原样留存，后续答复按技能规定的 append-only 形态写入新的 `recheck-<date>-<topic>.md`。
- **Open findings posture**: 高影响条目集中在委托参照物与比较窗口（CHK001–CHK002）、退出码 2 输出与 `exit_scope` 取值域的需求层缺口（CHK007–CHK008）、`source-shadows-runtime` 与排除项边界（CHK010–CHK011）、事实结构值域与登记形态（CHK012–CHK013）、声明语法 / 邻接 / locator 边界（CHK014–CHK019）、强调组与双内联口径（CHK020–CHK023）、`templates` 族预算遗漏与例外抑制（CHK025–CHK026）、SC-005「既有 pinning 守卫绿」与基线红项冲突（CHK029）、接线锚点与触发信号（CHK032–CHK033）、基线冻结 / 红先粒度（CHK036–CHK037）、SC-009 允许集缺 checklist / checkpoints 等产物类（CHK038）；放行判定由复核者在 implement 之前作出，本清单本身不构成放行结论。

