# Requirements-Quality Checklist: Deterministic Checklist Gate（确定性 checklist 校验门）— 校验器接口、机械 lint、模板缺口、接线与范围闭合的高风险复核

**Purpose**: 检验 Feature 127 需求文本（`requirements.md`）的**写作质量**——委托原文与 STR-001…STR-006 字面边界是否可复算、校验器接口契约（退出码 / help / version / 未知选项 / 零写盘）是否无歧义、四项结构检查与三条 lint 的闭合词汇及 owner 单一定义点是否自洽、`**Overflow**:` soft-cap 语义是否可判定、模板 Readers / Reading scenario 与 `G-checklist-reader` 首跑约束是否闭合、`create-checklist` 接线与 Wrap-up `--feature` 编译传播链（compile-embeds → regen-command-copies → sync-mirrors）是否完整、`sanitize-materials` / `src` / `docs` 的 `[[STR-002]]` 修复入口是否可判定、镜像 / 副本 / init 分发与 fresh-init 验证是否闭合、测试红 / 绿与 7 个受影响钉值同趟更新是否可复算、SC-009 包含性封闭与 Expected Artifact Set 是否自洽、零新机制边界与依赖 / 前提 / 假设是否闭合。每一条都是对需求文本（或它点名的契约条款 / 假设条目 / 前提行）的提问，**不是**对实现行为的检验：凡只有跑一遍产品才能回答的条目，本身就是本清单的缺陷。
**Created**: 2026-12-16
**Feature (Requirement Scope)**: Feature 127 Deterministic Checklist Gate（确定性 checklist 校验门）— `.specify/features/127-deterministic-checklist-gate.md`（status: **Planned**）。本清单位于 `/speckit.implement` 之前，按 Feature Integration Protocol（`/speckit.checklist` 仅在 implement 之后才发起 `Implemented → Ready for Review`）不发起状态迁移、不编辑 registry 两载体。
**Requirements (What)**: [../requirements.md](../requirements.md) — 本轮机械读数（2026-12-16，`validate-requirements.py`，逐字输出见 `../test-evidence/checklist-gates.txt`）：`status: ok`，**402 行 / 37 definition rows / 6 shared strings / 0 error / 0 warning**，`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` 全 pass。程序计数（`../test-evidence/checklist-spec-readings.txt`）：**28 FR**（FR-001…FR-028）、**9 SC**（SC-001…SC-009；`Path: final` 4 / `supporting` 5）、**7 用户故事**、**12 条 Edge Cases**、**15 条 A 裁定**（A-01…A-15）、**13 行 Runtime Stack**（RS-001…RS-013）、**8 条 Execution Premises**（EP-001…EP-008）、**11 条澄清问答行**（两场会话 6 + 5）、**6 个共享字面量**（STR-001…STR-006）。
**Specifications (How, context only)**: [../plan.md](../plan.md)（Constitution Check 26 行 / Decision Tensions T-001…T-003 / PA1…PA12 / Expected Artifact Set 292 成员 / Fact Impact Sweep 13 事实标题 F1…F13，affected 7 test files / 7 fact entries / Execution Premises 8 行全部 verified）、[../tasks.md](../tasks.md)（**48** 任务行 T001–T048 / 10 相位 / Tests Mode ON / GATE-1…GATE-5 / 绿点 42 条款 C-01…C-42）、[../contracts/](../contracts/)（**5 文件 / 42 条款体**：engine-interface C-01…C-07 / check-rules C-08…C-16 / lint-rules C-17…C-23 / template-methodology-wiring C-24…C-32 / adjacent-distribution-guard C-33…C-42）、[../data-model.md](../data-model.md)（E-1…E-15 / I-01…I-12 / V-01…V-15）、[../quickstart.md](../quickstart.md)（S-1…S-4）、[../feature-ref.md](../feature-ref.md)（FR→条款 28 行 / SC→证据 9 行）——**只**用于暴露需求的缺口、歧义与冲突，**从不**为它们自身打分。
**Readers**: 按 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者判定——需要决定「本需求集能否从 checklist 放行进 analyze / implement」的框架维护者与 implement 操作者；不新建读者基准。
**Reading scenario**: 复核者打开本文件，决定三件事：(1) 哪几条需求缺陷必须在 implement 之前修掉；(2) 哪些项可登记为「已裁定、由下游承载」（裁判归 Clarifications 与 plan / 契约）而放行；(3) 哪些项因判据依赖尚未落地的机制（新校验器、守卫测试、fresh init fixture）而保持观察。按条末的 `[Req §…]` / `[C-…]` 锚回到正文逐字核对。
**Focus / Depth / Audience**: Focus = 阶段简报点名的十一簇高风险面——(1) 委托原文逐字与 STR-001…STR-006 字面；(2) 校验器接口契约 / 退出码 / help / version / 未知选项 / 零写盘；(3) `chk-contiguous` / `traceability` / `forbidden-leading` / `file-line` 与三条 lint 闭合词汇及 owner 单一定义点；(4) `**Overflow**:` soft-cap 语义；(5) 模板 Readers / Reading scenario 与 `G-checklist-reader` 首跑；(6) `create-checklist` 接线与 Wrap-up `--feature` 编译传播链（compile-embeds → regen-command-copies → sync-mirrors）；(7) `sanitize-materials` / `src` / `docs` 的 `[[STR-002]]` 修复入口；(8) 镜像 / 副本 / init 分发与 fresh-init 验证；(9) 测试红 / 绿与 7 个受影响钉值同趟更新；(10) SC-009 包含性封闭与 Expected Artifact Set；(11) 零新机制边界——另按方法论补一簇依赖、前提与假设闭合（共 12 类）。Depth = **Standard**（阶段简报固定了覆盖簇、未追加深度；本文件 40 条在方法论软上限 40 之内）。Audience = **Reviewer**。技能 §2 的三个意图澄清问题被阶段简报的显式覆盖清单预答，未再询问；无用户指定条目需合并。
**Detection path**: same-author 条件**不成立**——`requirements.md` / `plan.md` / `tasks.md` / `contracts/` 由本无人值守 SDD 线内相互独立的阶段执行体（U1–U4）撰写，本执行体未撰写所分析的任何制品；按 `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires 的「制品早于本会话 / 作者不同」分支，门不触发，未派发 fresh-context 检测代理。缺口扫描由本执行体直接完成；可机械核对的前提（FR / SC / 用户故事 / Edge / A / RS / EP / Q / 条款 / 任务 / PA / EAS / 绿点）均以程序读数当场取证，见 Notes 与 `../test-evidence/checklist-spec-readings.txt`。

**Note**: 由 `/speckit.checklist` 按 `.specify/skills/internal/create-checklist/SKILL.md` 生成；方法论 owner 为 `.specify/shared/guidelines/checklist-methodology.md`，结构模板为 `.specify/templates/checklist-template.md`。勾选一条的唯一依据是**需求文本本身**（或该条目点名的 owner 行 / 契约条款 / 假设条目）给出了答案；答「否」产出的是对 `requirements.md` 的 finding，不是一条实现任务。本文件是 checklist 阶段的**新增 dated 文件**；requirements 阶段的 `checklists/requirements.md` 是历史记录，不被刷新或改写。预实现 checklist 不发起状态迁移、不改 registry 两载体（状态保持 `Planned`）。

## 一、委托原文逐字与 STR-001…STR-006 字面 (Requirement Clarity & Traceability)

- [ ] CHK001 - 「派发简报 §1.1 / §1.2」作为 FR-001 逐字比对的 canonical 参照物是否持久可寻——简报位于受制裁临时根（`.specify/.tmp/sdd-loop/tmp/127-deterministic-checklist-gate/brief-requirements.md`），临时载体清理后复核者拿不到参照原文；需求是否声明一个持久副本或指纹（哈希 / 字符数摘要）作为复算锚？ [Clarity, Dependency, Req §FR-001, Req §SC-008, C-41]
- [ ] CHK002 - 「逐字承载」的比较载荷边界是否写明——`**Input**: User description: "…"` 的前缀、引号、末尾标点与首尾空白是否在被比较的字符窗口之内，中文全角 / 半角标点与斜杠代码片段是否逐字符比对，还是完全依赖默契约定？ [Ambiguity, Measurability, Req §FR-001, Req §SC-008, C-41]
- [ ] CHK003 - STR-001…STR-006 的字面形态是否一致且无歧义——FR-020 的「`--feature <FEATURE>` 占位」与 STR-003 值 `--feature` 的关系（占位全文是否需独立共享字面）、STR-002 的大小写 / 空格逐字边界，以及模板 / 技能「只按指针引用、不得复制字面」与 `[[STR-NNN]]` 用法之间的边界，需求是否给出唯一读法？ [Consistency, Clarity, Req §FR-015, Req §FR-020, Req §FR-021, Req §SC-004, Req §SC-005, C-24, C-33, C-35]

## 二、校验器接口契约：退出码 / help / version / 未知选项 / 零写盘 (Requirement Clarity & Consistency)

- [ ] CHK004 - 校验器载体与接口面是否在需求层可独立判定——FR-003 的标准库 / Python `>=3.8` / 无网络 / 零写盘与镜像落点，FR-004 的 `--version` 单行格式中 `<script-name>` 取文件名还是模块名、`pyproject.toml` 不可读时的行为，以及 `--requirements` 缺省推导规则（位于 `checklists/` 时取上两级、否则同目录）是否完整写进需求（还是部分只在 C-01 / C-02 / C-03）？ [Completeness, Clarity, Req §FR-003, Req §FR-004, Req §SC-001, C-01, C-02, C-03]
- [ ] CHK005 - 帮助四标签与「零写盘」边界是否可判定——C-02 要求帮助含 usage / options / side-effects / exit-codes 四标签，而 FR-004 只写「经 `script_interface_cli.py` 契约回答」；「零写盘」是否涵盖 `--json` 仅输出到 stdout 而不落文件、`--help` / `--version` 在动作前回答，需求文本自身能否判定这些合规面？ [Traceability, Ambiguity, Req §FR-004, Req §SC-001, C-01, C-02]
- [ ] CHK006 - 退出码与降级 / lint 模式的语义是否自洽——退出码 2 的输入 / 解析错误（含 0 条 item、requirements 不可解析）在 `--json` 下是否输出结构化错误还是仅 stderr、输入错误不得产出假绿报告是否在 FR-004 明文；仓库根不可解析时 `file-line` 判 `degraded` 且总 `status` 非 `ok`，退出码是否明确仍为 0；`--lint` 模式是否沿用同一退出码与 JSON 载荷（FR-010 的指针是否足够）？ [Consistency, Clarity, Req §FR-004, Req §FR-008, Req §FR-010, Req §SC-001, Req §SC-002, C-04, C-05, C-06, C-07, C-23]

## 三、四项结构检查、三条 lint 与闭合词汇 / owner 单一定义点 (Requirement Completeness & Measurability)

- [ ] CHK007 - CHK 条目识别的围栏与畸形边界是否封闭——FR-005 与 Edge Cases 是否写明围栏代码块内的行不参与 item 识别、`- [X]` 大写接受、`scanned.items` 计入格式违规候选行（C-16），以及畸形行（`CHK1` / `CHK0001` / `CHK001a` / 缺空格或 ID）逐项报告不归一化；0 条项退出 2 与「空 / 损坏输入」的边界是否一致？ [Ambiguity, Consistency, Req §FR-005, Req §SC-001, C-08, C-16]
- [ ] CHK008 - 追溯锚语法与 80% 比例口径是否可判定——需求锚各类形态（`US-n` / `User Story n`、`Edge Case` / `Edge Cases`、`C-nnn`、验收场景）与 `TRACE_MARKERS` 闭合集的大小写 / 空白边界是否写明；「≥80%（恰好 80% 判过、79% 判红）」与 C-10 的整数交叉乘法判定是否一致且无四舍五入歧义；逐项 warning 与悬空锚 error 的分工是否自洽？ [Measurability, Clarity, Req §FR-006, Req §SC-001, C-09, C-10]
- [ ] CHK009 - 禁起首的「首个词」判定边界是否与 C-11 对齐——FR-007 只写按词边界、大小写不敏感、`Checklist` 不得误报，而「跳过前导空白与标点后取首个字母 / 词元」与 Markdown 强调 / 反引号包裹（如 `**Verify**`）的处理只在 C-11；需求层文本能否独立判定前导符号场景？ [Consistency, Ambiguity, Req §FR-007, Req §SC-001, C-11]
- [ ] CHK010 - `file:line` 引用语法与解析范围是否封闭——`<仓库相对路径（含扩展名）>:<行号>` 的匹配面（仅代码跨度还是整条 item 文本）、每条 item 多个引用、路径含冒号或尾随句点的解析规则、符号链接 realpath「仍在仓库根内」的判定，以及仓库根不可解析时 `degraded` + `repo-unresolvable` warning + 总 `status` 非 `ok` 是否在需求层完整？ [Completeness, Edge Case, Req §FR-008, Req §SC-001, C-12, C-13]
- [ ] CHK011 - 闭合词汇的单一 owner 与需求内联枚举是否冲突——FR-011 内联列出量词短语集与条件引导词，FR-012 内联列出情态档位，FR-013 内联列出 credential / channel 触发集，而 FR-014 要求唯一机器可读定义点为引擎模块常量「不设第二份副本」且 C-15 常量清单还多出 `QUANTIFIERS` / `CONDITION_LEADERS` / `QUESTION_AUXILIARIES` / `PREDICATE_LEADERS`；需求文本自身是否算允许的叙述副本，FR-014 的常量枚举是否封闭完整？ [Conflict, Consistency, Req §FR-011, Req §FR-012, Req §FR-013, Req §FR-014, Req §SC-002, C-15, C-17]
- [ ] CHK012 - 三条 lint 的判定口径与红 / 绿示例归属是否可判定——`scope-predicate-drift` 的 `Req §...` 锚如何映射到多 FR/SC 章节与 `承载：` 列表的解析文法，`modal-verb-consistency` 对「定义行」的识别以及对含词表自身的 FR 行是否豁免，`credential-channel-cross-reference` 对定义了触发词本身的 FR-013 行是否产生自触发 finding，以及「每条检查 / 每条 lint 至少一对红 / 绿 fixture 示例」的 owner（方法指引 C-27 vs 测试 C-22）是否写明？ [Ambiguity, Edge Case, Req §FR-009, Req §FR-011, Req §FR-012, Req §FR-013, Req §FR-014, Req §FR-017, Req §SC-002, C-18, C-19, C-20, C-21, C-22, C-27]

## 四、`**Overflow**:` soft-cap 语义 (Requirement Ambiguity & Edge Cases)

- [ ] CHK013 - soft-cap 的「无 finding」与告警是否自洽——FR-016 同时写「带该声明的超限 checklist 允许且不产生 finding」与「>40 项而无该声明 MUST 报 `soft-cap-overflow-undeclared` warning」：带声明是否只抑制 soft-cap warning 而其余检查照常产生 finding；「头部 meta 块（首个 `##` 标题之前）」的边界是否在需求层写明（目前只在 C-14），以及 `scanned.items` 与 create-checklist / 命令模板的输出口径是否一致？ [Clarity, Consistency, Req §FR-016, Req §SC-003, C-14, C-26]
- [ ] CHK014 - 溢出声明的内容是否可判定——`**Overflow**:` 后跟「理由与覆盖映射」：校验器是否只检查值非空，覆盖映射是否有可验证格式，「不设第二数字硬顶（扩张以声明中的覆盖映射为界）」由程序还是复核者裁定边界，需求文本是否给出判定口径？ [Ambiguity, Measurability, Req §FR-016, Req §SC-003, C-14, C-26]
- [ ] CHK015 - 「历史已落盘 dated checklist 不被回扫」如何落地——这是调用域约定（A-14）还是校验器输入识别条件；对新引擎运行旧 dated checklist 时按跳过、豁免还是照常判红，「谁列举在册历史文件」与作用域判据是否在需求层写明？ [Ambiguity, Coverage, Req §FR-016, Req §A-14, Req §SC-003, C-14]

## 五、模板 Readers / Reading scenario 与 `G-checklist-reader` 首跑 (Requirement Clarity & Measurability)

- [ ] CHK016 - 模板读者声明的精确语法与中性边界是否可判定——FR-015 复述 `READER_MARKERS` 两正则与 `READER_WINDOW = 40`（是否构成规则副本）、模板现有 HTML 注释行是否计入「前 40 个非空行」，以及模板中性要求「MUST NOT 含 `[[STR-NNN]]` 占位或其它 spec 专有 token」中「其它 spec 专有 token」是否有封闭判据？ [Consistency, Ambiguity, Req §FR-015, Req §SC-003, C-24, C-25]
- [ ] CHK017 - 「由模板生成的最小 checklist」是否定义——最小 checklist 的必需部分、条目数与是否包含示例项由谁决定；删去任一声明行与清空其值两种变异探针是否都判 `reader-declaration-missing` exit 1，前导空白 / 全角冒号等语法容许变体是否清晰？ [Gap, Measurability, Req §FR-015, Req §SC-003, C-25]
- [ ] CHK018 - checklist 阶段另一阻断算子是否被覆盖——需求只点名 `G-checklist-reader`，而 `expression-gates.md` 的 checklist 阶段同时登记 blocking 的 `G-checklist-duplicate`（跨文件手写副本）；需求是否声明该面需满足或显式排除，新 checklist 与既有历史文件 / owner 页的重复面是否纳入声明？ [Coverage, Traceability, Req §FR-015, Req §SC-003, C-25]

## 六、`create-checklist` 接线与 Wrap-up `--feature` 编译传播链 (Requirement Consistency & Dependency)

- [ ] CHK019 - FR-018 的校验器调用命令是否与 `--json` 义务一致——FR-018 引用的命令 `validate-checklist.py <新 checklist> --requirements <requirements.md>` 不带 `--json`，同一句又要求把「该次 `--json` 输出」写入证据文件，而 C-28 写的是带 `--json` 的命令；两处命令形态以何者为 canonical，需求是否只有一份定义？ [Conflict, Consistency, Req §FR-018, Req §SC-004, C-28]
- [ ] CHK020 - 证据文件名与写入责任是否定义——`<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json` 中 `<checklist-stem>` 是完整日期文件名 stem 还是去日期；退出码 1 修复重跑与退出码 2 停下报告时是否仍写该 JSON；写入由 create-checklist 执行者还是调用方完成（FR-018 与 C-28 / C-30 是否同指）？ [Ambiguity, Clarity, Req §FR-018, Req §SC-004, C-28, C-30]
- [ ] CHK021 - 退出码 1 的修复循环边界是否定义——若 error finding 来自需求侧真实缺陷（无法在 checklist 内修复），是否存在显式停下 / 豁免路径，还是「重跑至退出 0」成为不可满足的门；报告是否允许登记未解 finding 并说明？ [Coverage, Edge Case, Req §FR-018, Req §SC-004, C-28]
- [ ] CHK022 - `--feature <FEATURE>` 编译传播链是否可复算——占位格式 `<FEATURE>` 与运行时 requirement key 的绑定在哪定义（模板只渲染占位，driver U4 比对运行时值）；「全量 87 编译单元 + 108 per-tool 副本 + 60 技能镜像」是快照读数还是需求约束（仓库结构变化时的口径）；`MAX_SECTION_BYTES = 2500` 与余量及受影响钉值同趟更新义务是否只在 FR-025 / C-34 / C-38 而无需求锚？ [Clarity, Dependency, Req §FR-020, Req §FR-023, Req §FR-025, Req §SC-004, Req §SC-006, C-32, C-33, C-34, C-38]
- [ ] CHK023 - checklist 阶段确定性算子边界是否可判定——FR-019 的划界裁定（`pre-analyze --stage` 保持 requirements / plan / tasks 三值不变）是否在需求正文可独立判定；driver `stage-prompts.md` § Deterministic Gates 的「一行 checklist U4 指针」与复跑命令（exit 0 且 `status=ok`）的内容和位置是否钉为可判定格式，还是「一行指针」留白过宽？ [Clarity, Measurability, Req §FR-019, Req §SC-004, C-30]

## 七、`sanitize-materials` / `src` / `docs` 的 `[[STR-002]]` 修复入口 (Requirement Completeness & Consistency)

- [ ] CHK024 - `sanitize-materials` 修复入口的语境是否可判定——FR-021 要求与 layout lane L1–L4 及 archive-not-delete 一致，C-35 只要求「可检索处并由守卫测试断言」；仅在无关段落出现字面量 [[STR-002]] 是否算满足，修复入口的读者（agent / 人）如何据此行动，需求是否给出「语境正确」判据？ [Ambiguity, Measurability, Req §FR-021, Req §SC-005, C-35]
- [ ] CHK025 - `src` / `docs` 对齐范围是否封闭——A-08 只许两处 `unknown-residue` 拒绝理由与 migrate 文档对应行做纯文本对齐，保持零删除 / 保留容器 / exit 3 语义及既有测试断言不变；哪些邻近文案或行为属于禁区，需求是否点名既有断言面（F5 的两类 store-layout migration 测试）？ [Clarity, Consistency, Req §FR-021, Req §SC-005, C-36, C-40]
- [ ] CHK026 - 修复入口的下游可见性是否说明——`src` 报文随 CLI 分发而 `docs/reference/commands/migrate.md` 是开发文档不随框架分发；需求是否说明下游项目在 `unknown-residue` 拒绝时如何看到修复入口（并经 init 收到含字面量的 `sanitize-materials` 技能），以及 `docs` 行的验收读者是谁？ [Coverage, Dependency, Req §FR-021, Req §FR-024, Req §SC-005, Req §SC-006, C-35, C-36]

## 八、镜像 / 副本 / init 分发与 fresh-init 验证 (Requirement Coverage & Dependency)

- [ ] CHK027 - 镜像同步的判据面是否明确——「对触碰镜像零新增漂移且逐字节一致」是否区分 strict（`scripts`）与 lenient 镜像对、定义「触碰镜像」集合的派生方式以及既有漂移存在时的处置；`compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write` 顺序是否在需求层只按指针引用且有失败 / 重跑语义？ [Ambiguity, Consistency, Req §FR-023, Req §SC-006, C-32]
- [ ] CHK028 - fresh `specify init` fixture 的构成是否定义——所选 agent / 平台 / 脚本壳、临时根与清理、逐字节验收对象（模板两行、方法指引、新校验器脚本）是否写明；FR-024 的「signed-contract 消费既有 init 分发能力」是否同时声明不得改 init 引擎语义及 `copy_tree_with_rewrite` 既有路径？ [Gap, Dependency, Req §FR-024, Req §SC-006, C-31]
- [ ] CHK029 - 口径指针化与命令副本再生的验收是否可判定——FR-022「删去数值副本，只指向方法指引 owner 与引擎常量」是否给出「数值副本」判据（如 `40` / `80%` 字面出现即违规，还是仅阈值语境）；命令模板变更时 §5 的 append-only recheck 形态（`recheck-<date>-<topic>.md` / `NEW file` / `MUST NOT refresh in place`）必须原样保留是否在需求层可见？ [Clarity, Measurability, Req §FR-022, Req §SC-003, Req §SC-006, C-29]

## 九、测试红 / 绿与 7 个受影响钉值同趟更新 (Requirement Completeness & Coverage)

- [ ] CHK030 - 新测试模块命名与守卫断言面是否一致——FR-025 写「`tests/unit/test_validate_checklist.py` 或 `tests/contract/test_checklist_validator.py`，最终文件名由 plan 定」，而 PA1 定名两者并存（共 3 个新模块）；FR-025 / C-37 的守卫清单（接口契约、schema、确定性、变异探针、fresh init 分发）是否逐项对齐？ [Consistency, Traceability, Req §FR-025, Req §SC-007, C-37]
- [ ] CHK031 - 受影响钉值是封闭集还是开放集——FR-025 写「至少含」并列举 6 个文件（`test_compile_propagation_order.py`、`test_feedback_step_reference_form.py`、`test_docs_step_injection.py`、`test_review_p1_recheck_waiver.py`、两类 `test_store_layout_migration_*`），未提 `test_expression_compatibility.py`，而 C-38 与 Fact Impact Sweep 计 7 个受影响 test files；「至少含」是否让受影响钉值可漏改，需求是否把 7 个同趟更新钉成可复算清单？ [Completeness, Consistency, Req §FR-025, Req §SC-007, C-38]
- [ ] CHK032 - 冻结基线参照物是否具名——SC-007「定向 / 相关套件相对冻结基线失败名 `comm -13` 为空」的基线文件路径、冻结时机与 owner 在需求中未点名（只见于 tasks / implement 约定）；`script-interface-check.py` 零新增违规的基线面与检查入口是否可复算？ [Measurability, Dependency, Req §FR-009, Req §FR-025, Req §SC-007, C-37]
- [ ] CHK033 - 红先与「不削弱断言」是否可判定——FR-025 只说既有受钉测试「不削弱断言」，需求层是否要求先红后绿（Tests Mode ON 只见于 tasks），以及「不削弱」以测试名集合、断言计数还是 diff 形态判定；SC-001 / SC-002 的「经测试验证」是否涵盖红先义务？ [Coverage, Ambiguity, Req §FR-025, Req §SC-001, Req §SC-002, Req §SC-007, C-22, C-37, C-38]

## 十、SC-009 包含性封闭与 Expected Artifact Set (Requirement Measurability & Traceability)

- [ ] CHK034 - SC-009 允许差异集是否覆盖 checklist 产出——允许集 = plan Expected Artifact Set（292 成员）+ 证据落点类（`test-evidence/`、`checkpoints/`）；`checklists/` 下本阶段及后续阶段新增的 dated checklist 不在两者之列，PA11 只说「按阶段规则另行计入」；包含性声明是否缺了 checklist 产出类，需求层能否判定放行？ [Conflict, Completeness, Req §FR-028, Req §SC-009, C-39]
- [ ] CHK035 - SC-009 的结构不变量与聚合词清零是否可判定——SC-009 未逐条列出「允许集之内结构不变量」的内容（data-model I-12 列「无未展开占位、既有节序列不变、指针可解析」），「未定义聚合词」按什么词表识别，「违规计数 = 0」的分母与分类口径是什么？ [Clarity, Measurability, Req §FR-028, Req §SC-009, C-39]
- [ ] CHK036 - SC-009 基线与比较单元是否冻结——基线固定为 feature base `3152eaa216f281b881e5df14ca68180fac3e142c`，比较单元却是仍可被 plan 小修修改的 EAS；两者是否在声明时刻冻结，带日期证据落点（本阶段新增证据文件）属允许差异成员还是在比较单元之外？ [Consistency, Ambiguity, Req §FR-028, Req §SC-009, C-39, C-42]

## 十一、零新机制边界 (Requirement Consistency & Scope)

- [ ] CHK037 - 「第二套规则副本」与测试钉值的张力是否化解——FR-002 / FR-014 禁止第二套规则副本，但守卫测试必须断言词表 / 阈值字面（如 `FORBIDDEN_LEADING` 集合）；需求是否说明测试内钉住字面属允许的重复（OSOT 三例外：机器再生副本 / 测试钉值 / dated 记录）而不违反 FR-002 / FR-014？ [Conflict, Consistency, Req §FR-002, Req §FR-014, Req §SC-002, Req §SC-009, C-15, C-40]
- [ ] CHK038 - 范围列举的封闭性是否可判定——FR-002 的「必要的 driver 引用」「定向测试与守卫」「特性产物与注册表」以及 C-40 的既有校验器规则 / 标签集不改中，「必要的」「不动」边界如何判定（如 `stage-prompts.md` 一行指针是否属于 necessary driver 引用、`doc-consistency-check.py` 如何确认零改动）；「零新守护进程 / 服务 / 登记系统 / 第二套规则副本」是否有可复算检测面？ [Ambiguity, Measurability, Req §FR-002, Req §FR-019, Req §SC-009, C-39, C-40]

## 十二、依赖、前提与假设闭合 (Dependencies, Assumptions & Consistency)

- [ ] CHK039 - requirements 与 plan 两侧 Execution Premises 的 Status 是否一致——需求表把 EP-006 / EP-007 记为 `unverified`，plan 已实测全 8 条 `verified`；需求表是否标注为 dated 快照 / 读数权威归 plan，且 RS-001…RS-013 与「不占 RS 行的 FR」判据是否可复算（FR-003 的 Python 下限与 `script_interface_cli` helper 归属）？ [Consistency, Dependency, Req §EP-006, Req §EP-007, Req §Execution Premises, Req §FR-003, C-01, C-42]
- [ ] CHK040 - 阶段钉值是否仅限 requirements 阶段与假设落点是否闭合——FR-027 把 `stage_base=3152eaa216...` 与六字段形态钉在需求正文，而后续阶段（clarify / plan / tasks）E3 行已各自使用自己的 `stage_base`，需求是否声明该条仅限 requirements 阶段；A-01…A-15 与 11 条 Clarifications 裁定（含 A-05 / A-12 / A-13 / A-14 / A-15 的时效表述）是否都已回写正文并与当前状态（`Planned`）一致？ [Consistency, Ambiguity, Req §FR-026, Req §FR-027, Req §A-05, Req §A-12, Req §A-13, Req §A-14, Req §A-15, Req §SC-009, C-42]

## Notes

- **Checker run**: `python3 .specify/scripts/python/validate-requirements.py .specify/specs/127-deterministic-checklist-gate/requirements.md` → `status: ok`，0 error / 0 warning（402 lines / 37 definition rows / 6 shared strings，六项检查全 pass）；逐字输出 `../test-evidence/checklist-gates.txt`。
- **Reader face run**: `python3 .specify/scripts/python/doc-consistency-check.py --faces reader --path .specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md` → `faces: reader=pass`，0 findings，rc 0（`G-checklist-reader` 首跑；模板缺口在 implement 修复，本清单头部已按 `READER_MARKERS` 既有语法携带非空 `**Readers**:` / `**Reading scenario**:` 两行）；逐字输出 `../test-evidence/checklist-gates.txt`。
- **Structural readings**: FR=28、SC=9（final 4 / supporting 5）、用户故事=7、Edge Cases=12、A=15、RS=13、EP=8、Q=11、共享字面量=6；contracts=5 文件 / 42 条款体（7 / 9 / 7 / 9 / 10）；plan：T=3、PA=12、Expected Artifact Set=292 成员、Fact Impact Sweep=13 事实标题（affected 7 test files / 7 fact entries）、EP=8（全部 verified）；tasks=48 行 / 10 相位 / DoD=6 / GATE=5 / 绿点 42 条款（去重条款 id 恰 42）；registry 127 行与详情文件状态均 `Planned`。命令与输出逐条留档于 `../test-evidence/checklist-spec-readings.txt`。
- **Self-check**: 程序核对结果留档于 `../test-evidence/checklist-selfcheck.txt`——40 条、CHK001…CHK040 连续且唯一、40/40 携带追溯锚（`[Req §…]` / `[C-…]`）、40/40 携带质量维度标签、零违禁起手式。条目直接引用 28/28 条 FR（FR-001…FR-028）、9/9 条 SC（SC-001…SC-009）、42/42 条契约条款（C-01…C-42）；复核者可依同型条目扩展核对。
- **Concurrency reading**: class `concurrent-by-default`；`requested=24 / effective=not_evaluated / effective_reason=single-unit`——本阶段写目标是单一新 checklist 文件与其证据，缺口扫描依赖同一份需求通读，属单一串行单元；无独立并行单元，无 dispatch / settle 区间读数。
- **Same-author detection**: 门不触发（所分析制品由本线 U1–U4 的独立阶段执行体撰写，早于本会话），未派发检测代理；依据与理由见头部 `Detection path` 行。
- **Stage gate**: `pre-analyze-check.py` 的动作域只有 requirements / plan / tasks，没有 checklist 阶段算子——本次调用以 exit 2 的 usage error 留存为工具覆盖读数（`../test-evidence/checklist-gates.txt`），不作为对本制品的失败判定。`flow-class-check.py --action lookup` → `flow_class=execution` / `flow_type=-` / `source=declaration` / `marker=null`。
- **Traceability coverage**: 40/40 条（100%）携带至少一个 `[Req §…]` / `[C-…]` 追溯锚，满足方法论 ≥80% 的要求；无条目以「跑一遍产品」才能回答。
- **Checklist history**: requirements 阶段的 `checklists/requirements.md`（2026-12-16，验证性质、全勾选）保持不动；本文件是本阶段新增的 dated 文件，其未勾选行原样留存，后续答复按技能规定的 append-only 形态写入新的 `recheck-<date>-<topic>.md`。
- **Open findings posture**: 高影响条目集中在委托参照物与比较边界（CHK001–CHK002）、接口/退出码需求层缺口（CHK004–CHK006）、lint 闭合词汇与自指/配对口径（CHK011–CHK012）、soft-cap 声明判据（CHK013–CHK015）、模板读者语法/中性（CHK016–CHK017）、`--feature` 调用与传播口径（CHK019–CHK022）、STR-002 语境与范围（CHK024–CHK025）、镜像/init 口径（CHK027–CHK029）、FR-025 的「或/至少」与被漏列受影响钉值（CHK030–CHK031）、SC-009 允许集缺 checklist 产出与结构不变量（CHK034–CHK036）、规则副本与测试钉值张力（CHK037）；放行判定由复核者在 implement 之前作出，本清单本身不构成放行结论。
