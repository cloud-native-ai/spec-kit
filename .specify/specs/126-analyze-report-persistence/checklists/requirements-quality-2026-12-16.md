# Requirements-Quality Checklist: Analyze Report Persistence（分析报告持久化）— 持久化载体、stable ID、digest、OSOT、接线与范围闭合的高风险复核

**Purpose**: 检验 Feature 126 需求文本（`requirements.md`）的**写作质量**——委托原文与特性切片逐字保真是否可复算、`<spec-dir>/analyze-reports/` 一等持久化载体与零 finding 显式结论是否封界、stable ID `^[A-Z]-\d{2}$` 与 disposition 封闭词表/必填理由/residue 行/跨轮次沿用是否自洽、digest `locus`/`after_text`/`sha256` 与 match/stale/missing-digest/invalid 判据是否可判定、只读边界与获准写面是否一致、OSOT owner 文档单一定义点与镜像是否封界、`--spec-dir` 7 文件对齐与既有 `--spec` 子串断言保留是否可测、driver 接线与 framework-map 登记是否可追溯、确定性检查器 CLI 与退出码是否封闭、守卫红/绿反例是否完整、segmented-run 范围边界是否可判、自托管双身份与分发是否闭合、Closed-Set Claims / Bilingual / Grounded Naming 是否成立、依赖与前提是否一致。每一条都是对需求文本（或它点名的契约条款 / 假设条目 / 前提行）的提问，**不是**对实现行为的检验：凡只有跑一遍产品才能回答的条目，本身就是本清单的缺陷。
**Created**: 2026-12-16
**Feature (Requirement Scope)**: Feature 126 Analyze Report Persistence（分析报告持久化）— `.specify/features/126-analyze-report-persistence.md`（status: **Planned**）。本清单位于 `/speckit.implement` 之前，按 Feature Integration Protocol（`/speckit.checklist` 仅在 implement 之后才发起 `Implemented → Ready for Review`）不发起状态迁移、不编辑 registry 两载体。
**Requirements (What)**: [../requirements.md](../requirements.md) — 本轮机械读数（2026-12-16，`validate-requirements.py`，逐字输出见 `../test-evidence/checklist-gates.txt`）：`status: ok`，**401 行 / 33 definition rows / 0 shared strings / 0 error / 0 warning**，`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` 全 pass。程序计数（`../test-evidence/checklist-spec-readings.txt`）：**23 FR**（FR-001…FR-023）、**10 SC**（SC-001…SC-010；`Path: final` 3 / `supporting` 7）、**7 用户故事**、**14 条 Edge Cases**、**15 条 A 裁定**（A-01…A-15）、**8 行 Runtime Stack**（RS-001…RS-008）、**6 条 Execution Premises**（EP-001…EP-006）、**14 条澄清问答行**（requirements 8 + clarify 6）、**0 个共享字面量**。
**Specifications (How, context only)**: [../plan.md](../plan.md)（Constitution Check 26 行 / Decision Tensions T-001…T-004 / PA1…PA10 / Expected Artifact Set 35 成员 / Fact Impact Sweep 9 事实标题，affected 0 / Execution Premises 6 行：5 verified + EP-003 unverified）、[../tasks.md](../tasks.md)（**32** 任务行 / 10 相位 / Tests Mode ON / GATE-1…GATE-5 / 绿点 33/33 条款）、[../contracts/](../contracts/)（**5 文件 / 33 条款 C-01…C-33**：persistence-carrier C-01…C-06 / ledger-records C-07…C-15 / digest-and-checker C-16…C-20 / owner-and-wiring C-21…C-27 / guard-and-boundary C-28…C-33）、[../data-model.md](../data-model.md)（E-1…E-14 / I-01…I-18 / V-01…V-16）、[../quickstart.md](../quickstart.md)（S-1…S-4）、[../feature-ref.md](../feature-ref.md)（FR→条款 23 行 / SC→证据 10 行）——**只**用于暴露需求的缺口、歧义与冲突，**从不**为它们自身打分。
**Readers**: 按 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者判定——需要决定「本需求集能否从 checklist 放行进 analyze / implement」的框架维护者与 implement 操作者；不新建读者基准。
**Reading scenario**: 复核者打开本文件，决定三件事：(1) 哪几条需求缺陷必须在 implement 之前修掉；(2) 哪些项可登记为「已裁定、由下游承载」（裁判归 Clarifications 与 plan / 契约）而放行；(3) 哪些项因判据依赖尚未落地的机制（owner 页、检查器、守卫模块、镜像投影）而保持观察。按条末的 `[Req §…]` / `[C-…]` 锚回到正文逐字核对。
**Focus / Depth / Audience**: Focus = 阶段简报点名的十三簇高风险面——(1) 委托原文与切片逐字保真；(2) 一等持久化载体 `<spec-dir>/analyze-reports/` 与零 finding 显式结论；(3) stable ID `^[A-Z]-\d{2}$`、disposition 封闭词表/必填理由/residue 行/跨轮次沿用；(4) digest `locus`/`after_text`/`sha256` 与 match/stale/missing-digest 判据；(5) 确定性检查器 CLI 与退出码；(6) 只读边界与获准写面；(7) OSOT owner 文档单一定义点与镜像；(8) `--spec-dir` 7 文件对齐与既有 `--spec` 子串断言保留；(9) driver 接线与 framework-map 登记；(10) 守卫红/绿反例与唯一测试入口；(11) segmented-run 范围边界；(12) 自托管双身份与分发；(13) Closed-Set Claims / Bilingual / Grounded Naming——另按方法论补一簇依赖、前提与假设闭合（共 14 类）。Depth = **Standard**（阶段简报固定了覆盖簇、未追加深度；本文件 40 条在方法论软上限 40 之内）；Audience = **Reviewer**。技能 §2 的三个意图澄清问题被阶段简报的显式覆盖清单预答，未再询问；无用户指定条目需合并。
**Detection path**: same-author 条件**不成立**——`requirements.md` / `plan.md` / `tasks.md` / `contracts/` 由本无人值守 SDD 线内相互独立的阶段执行体（U1–U4）撰写，本执行体未撰写所分析的任何制品；按 `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires 的「制品早于本会话 / 作者不同」分支，门不触发，未派发 fresh-context 检测代理。缺口扫描由本执行体直接完成；可机械核对的前提（FR / SC / 用户故事 / Edge / A / RS / EP / Q / 条款 / 任务 / PA / EAS / 绿点）均以程序读数当场取证，见 Notes 与 `../test-evidence/checklist-spec-readings.txt`。

**Note**: 由 `/speckit.checklist` 按 `.specify/skills/internal/create-checklist/SKILL.md` 生成；方法论 owner 为 `.specify/shared/guidelines/checklist-methodology.md`，结构模板为 `.specify/templates/checklist-template.md`。勾选一条的唯一依据是**需求文本本身**（或该条目点名的 owner 行 / 契约条款 / 假设条目）给出了答案；答「否」产出的是对 `requirements.md` 的 finding，不是一条实现任务。本文件是 checklist 阶段的**新增 dated 文件**；requirements 阶段的 `checklists/requirements.md` 是历史记录，不被刷新或改写。预实现 checklist 不发起状态迁移、不改 registry 两载体（状态保持 `Planned`）。

## 一、委托原文与切片逐字保真 (Requirement Clarity & Traceability)

- [ ] CHK001 - 「派发简报 §1/§2」作为逐字比对的 canonical 参照物是否持久可寻——该简报位于受制裁临时根（`.specify/.tmp/sdd-loop/tmp/126-analyze-report-persistence/brief-requirements.md`），临时载体清理后复核者拿不到参照原文；需求是否声明一个持久副本或指纹（哈希 / 字符数摘要）作为复算锚？ [Clarity, Dependency, Req §FR-001, Req §SC-010, C-32]
- [ ] CHK002 - 「逐字承载」的比较载荷边界是否写明——`**Input**` 的双引号与 `User description:` 前缀、两段之间的空行以及 `## 特性切片（逐字自派发简报 §2）` 引用块的 `> ` 前缀是否在比对窗口之内；FR-001 之外的下游章节（Overview、US 标题、Edge Cases）转述切片/backlog 原文时是否同样受 Commission Fidelity 约束（须保真台账或保留 `findings JSONL` / `stable IDs+dispositions` 原词）？ [Ambiguity, Coverage, Req §FR-001, Req §A-01, Req §SC-010, C-32]

## 二、一等持久化载体与零 finding 显式结论 (Requirement Completeness & Consistency)

- [ ] CHK003 - 持久化载体拼写与字段在需求与 owner 文档之间的分工是否无冲突——FR-002/FR-005/FR-010/FR-012 已把 `<spec-dir>/analyze-reports/round-<NN>/` 四件文件与 `digest.json`/`round.json` 字段枚举写进需求正文，FR-014 与 SC-005 又称完整规范正文归 owner 文档且“全仓定义点计数 MUST = 1”；两处并存时以哪份为准，需求中的具体拼写是否计入定义点计数？ [Consistency, Ambiguity, Req §FR-002, Req §FR-005, Req §FR-010, Req §FR-012, Req §FR-014, Req §SC-005, C-01, C-21]
- [ ] CHK004 - 「报告主表与 ledger 记录集合一致」的判据口径是否统一——FR-003 写“报告主表与 ledger 记录集合 MUST 一致”、SC-001 写“记录集合与报告主表一致”，而 C-02/C-03 写“finding ID 集合 MUST 一致”；一致是指 ID 集合相等还是逐字段相等，仅 ID 相等而字段有出入是否合法？ [Clarity, Consistency, Req §FR-003, Req §SC-001, C-02, C-03]
- [ ] CHK005 - 零 finding 的显式结论与 `sampling` 字段语义是否封界——`verdict: "zero-findings"` 与 ledger 0 行、`verdict: "findings"` 与非空 ledger 是否互为充要（若矛盾是否判校验失败）；FR-010 把 `sampling` 列为 `round.json` 无条件必填字段而语义是“零 finding 抽样/证据范围”，非零 finding 轮该字段必填什么值或可省略？ [Consistency, Gap, Req §FR-005, Req §FR-010, Req §SC-001, C-04, C-14]
- [ ] CHK006 - 不完整载体与畸形轮次目录的行为是否在需求层定义——四件文件缺一、`round.json` 损坏、`analyze-reports/` 下出现不合 `round-NN` 的条目（如 `round-1`、`round-001`、暂存目录）时轮次号如何计算、错误如何显式报告并保留原文件，消费者（driver / 检查器）如何区分“未运行”与“损坏”？ [Edge Cases, Completeness, Req §FR-002, Req §FR-010, C-01]

## 三、stable ID、disposition、residue 与跨轮次一致 (Requirement Completeness & Clarity)

- [ ] CHK007 - stable ID 前缀与 `category` 的映射及序号容量是否定义——`^[A-Z]-\d{2}$` 的前缀是“类别首字母”，但 `category` 的取值域未列封闭集或映射规则（`category` 首字母非大写如何处置、`Code` 与 `Consistency` 同首字母是否共享一个 `[A-Z]` 序号空间）；每前缀两位序号上限 99 溢出后的行为是否说明？ [Clarity, Gap, Req §FR-006, Req §FR-007, C-07, C-08]
- [ ] CHK008 - 「同一 finding 跨轮沿用 ID」的同一性判据与唯一性作用域是否写明——round N+1 依据何种可判定规则认定某 finding 与上一轮某 ID 是“同一 finding”（同 locus / 同 claim / 语义判断），位置漂移重定位后是否仍算同一；以及“跨轮次历史全局唯一”是同一 spec-dir、同一仓库还是全仓（不同 spec 各自 `H-01` 是否允许）？ [Ambiguity, Clarity, Req §FR-006, Req §FR-009, Req §Edge Cases, C-07, C-11]
- [ ] CHK009 - `status` 与 `disposition` 的组合约束是否定义——ledger 行同时带 `status`（`new` / `carried` / `residue`）与 `disposition`（`open` / `fixed` / `deferred` / `rejected`）；是否禁止 `status: "residue"` 搭配 `disposition: "fixed"` 或 `status: "new"` 搭配 `fixed`，residue row 的 disposition 必须取何值，非法组合是否判校验失败？ [Consistency, Edge Cases, Req §FR-007, Req §FR-008, C-08, C-10, C-12]
- [ ] CHK010 - 「C/H-only」轮次的触发口径与「关闭门禁」的判定主体是否可判定——FR-008 用 `C/H-only 的 round 2` 而 `mode` 封闭值 `c-h-only` 只在 FR-010 出现，触发条件（只复检 CRITICAL/HIGH 跳过 MEDIUM/LOW）与 round 1 是否可为 `c-h-only` 是否写明；residue 集合缺项时“MUST NOT 被读作关闭门禁”指哪个消费者/判据（driver 门、review 关闭判定或检查器退出码）以什么输出拒绝？ [Ambiguity, Completeness, Req §FR-008, Req §FR-010, Req §SC-002, C-12, C-14]
- [ ] CHK011 - 上一轮 ID 的保留跨度与 `rejected`/`deferred` 的 delta 归类是否定义——FR-009 规定“上一轮 ledger 的每个 ID MUST 在第 N+1 轮 ledger 中出现”，到第 N+2 轮是否需累积保留更早各轮全部 ID，`rejected`/`deferred` 已关闭项是否永久携带；delta 三分类 New / Carried over / Resolved 是否也定义了上一轮 `rejected` / `deferred` ID 在下一轮的归类（三分类之外是否允许第四类）？ [Clarity, Edge Cases, Req §FR-009, Req §SC-002, C-11, C-13, C-15]

## 四、digest locus/after_text/sha256 与 match/stale/missing-digest 判据 (Requirement Clarity & Measurability)

- [ ] CHK012 - locus 指向“一行”还是“一行/区间”是否一致——US3 验收场景 1 写“可定位到被分析产物中的一行/区间”，而 FR-011 / C-09 定义 `<repo-relative-path>:<line>` 单行文法（按最后一个冒号切分）；区间形态是否被支持或明确不支持，路径含冒号或非正整数行号的错误归属（`stale` 还是 `invalid`）是否写明？ [Consistency, Ambiguity, Req §FR-011, Req §User Story 3, Req §SC-003, C-09]
- [ ] CHK013 - `invalid` verdict 的触发条件是否在需求正文可独立判定——FR-013 只列 `missing-digest` / `stale` / `match`，`invalid` 仅在 FR-021 的 CLI verdict 枚举中被提到，其触发条件（条目缺 `locus`/`after_text`/`sha256` 任一键、locus 不合文法、sha256 非 64 位小写 hex）只在契约 C-18 中定义；脱离契约时需求是否能判定该 verdict 的边界？ [Traceability, Completeness, Req §FR-013, Req §FR-021, Req §SC-003, C-18, C-19]
- [ ] CHK014 - digest `entries` 与 ledger 的交叉一致性规则是否定义——`entries` 出现 ledger 中不存在的 ID（孤儿条目）、对非 `fixed` finding 提供 digest 条目是否合法或须报错；`fixed` 使用的 digest 条目是否限定同轮 `round-<NN>` 同 ID（跨轮借用或合并是否允许）？ [Coverage, Edge Cases, Req §FR-012, Req §FR-013, C-16, C-18]
- [ ] CHK015 - `after_text` 与 `sha256` 的比较语义是否逐字可判定——`\n` 与 `\r\n` 是否都视为行终止符被剥离、保留首尾空白的比较是否对非 UTF-8 内容有规则、`sha256` 复算是否明确为 `after_text` UTF-8 字节的小写 hex；FR-013 的“当前行文本与 `after_text` 逐字相等且 `sha256` 等于 `sha256(after_text)`”与 FR-012 的定义是否同一口径？ [Clarity, Consistency, Req §FR-012, Req §FR-013, C-17, C-18]

## 五、确定性检查器 CLI 与退出码 (Requirement Clarity & Consistency)

- [ ] CHK016 - `--round <NN>` 的文法与默认轮次/相对轮校验面是否封界——`<NN>` 是否必须两位零填充（`1` 拒绝还是归一化）；默认 `--round` 取最大 `round-NN` 时 `analyze-reports/` 为空/不存在与目标轮次不存在的退出码是否都归 2；round 1（无上一轮）时“上一轮 ID 无静默丢失”“residue 集合完整”两项是否跳过，`mode` 是否只从 `round.json` 读取？ [Clarity, Edge Cases, Req §FR-008, Req §FR-021, C-19, C-20]
- [ ] CHK017 - `--repo` 缺省解析失败与边界路径的行为是否定义——默认取 `<spec-dir>` 最近的含 `.specify/` 祖先；不存在这样的祖先且未传 `--repo` 时是 exit 2 还是回退 cwd，工作树/符号链接路径下如何解析（已知“路径解析陷阱”是否被考虑）？ [Completeness, Edge Cases, Req §FR-021, C-19]
- [ ] CHK018 - `--json` 结构化输出与 verdict→退出码的映射是否写全——SC-003/FR-021 称判决“由程序退出码/结构化输出给出”，但 `--json` 的顶层键与逐条 verdict 的承载结构未在需求正文出现（只在 C-19 概括）；`missing-digest` / `stale` / `invalid` 是否都映射 exit 1，空 ledger 或零 `fixed` 是否可 exit 0，非 digest 类校验失败（如 residue 缺项）是否同用 exit 1？ [Clarity, Measurability, Req §FR-013, Req §FR-021, Req §SC-003, C-19, C-20]

## 六、只读边界与获准写面 (Requirement Consistency & Measurability)

- [ ] CHK019 - 只读对象集合是否封闭且完整——FR-004 / C-05 列举的只读对象为 requirements、plan、tasks、checklists、feature registry、`constitution.md`；同一 spec 目录下的 `research.md`、`data-model.md`、`contracts/`、`quickstart.md`、`feature-ref.md`、`verification.md` 是否也在只读之列，还是该枚举是穷举（允许写这些文件）？ [Completeness, Consistency, Req §FR-004, Req §SC-004, C-05]
- [ ] CHK020 - 只读证明的载体与复算口径是否定义——FR-004 要求 validation wave 的 `git status --porcelain` 证明先于持久化落盘，但是否要求把证明输出/快照落盘为证据（落在哪、何格式）、落盘后是否必须复跑证明，还是仅作流程时序要求？ [Clarity, Measurability, Req §FR-004, Req §A-07, C-06]
- [ ] CHK021 - 获准写面的边界是否封闭——“既有 Wrap-up 记账（Run Determination / Exec Quant / Feedback Record）”之外的运行日志/会话记录/驱动运行时临时文件（`.specify/.tmp/` 等）是否允许 analyze 写入；spec 目录内的 `test-evidence/` 写入是被禁止还是惯例允许，违反写面的判定由谁执行？ [Clarity, Coverage, Req §FR-004, C-05, C-06]

## 七、OSOT owner 文档单一定义点与镜像 (Requirement Consistency & Measurability)

- [ ] CHK022 - 「全仓定义点计数 = 1」的计数判据是否可操作——什么算“规范正文”的定义点（按 owner 页 `##` 标题集合、字段枚举字面量还是语义判断）；spec 自身的 `contracts/` 与 `data-model.md` 也完整枚举字段与封闭词表，它们是否被明文排除在计数之外、依据哪句文本？ [Measurability, Consistency, Req §FR-014, Req §SC-005, C-21, C-22]
- [ ] CHK023 - 消费面清单是否封闭且「不复述规则表/词表/字段枚举」的边界可判定——FR-014 列出的六个消费面是否穷举（`shared/definitions/framework-map.md`、README、driver 其它参考是否也受约束）；何种措辞算“摘要 + 指针”、何种算“复述规则表”，需求文本是否给出可机械检查的判据？ [Coverage, Ambiguity, Req §FR-014, Req §SC-005, C-22]
- [ ] CHK024 - 「最小指针加法」与既有测试钉值保留是否可判定——FR-015 要求对 SKILL.md sanctioned exception 句与 validation-and-report.md §6 “No file writes.” 句做“最小指针对齐”，但未列出必须保留的既有钉值字面量（如 `strictly read-only on artifacts`、`wrap-up engine entries`、`read-only **on artifacts**`、`no artifact writes`、`sanctioned bookkeeping exception`）；允许原句改写还是只许追加指针，“不破坏既有钉值”的判定锚在需求内是否可查？ [Clarity, Measurability, Req §FR-015, Req §SC-005, C-23]

## 八、`--spec-dir` 7 文件对齐与既有 `--spec` 子串断言保留 (Requirement Consistency & Traceability)

- [ ] CHK025 - 陈旧形态清零的文件集合是否封闭且读数一致——FR-016 写“所有 analyze 面（SKILL.md、其镜像、analyze.md 及其 per-tool 副本）”，Clarifications 行写“6 个 analyze 面（源技能/镜像/命令模板/3 份 per-tool 副本）”，plan/research 实测为 7 文件 / 4 份副本（含 `.github/prompts/speckit.analyze.prompt.md`、C-D1/C-D2）；需求正文是否以可枚举集合给出 7 文件范围，避免 dated Clarifications 读数被误读为规范？ [Consistency, Clarity, Req §FR-016, Req §Clarifications, Req §SC-006, C-24]
- [ ] CHK026 - 守卫如何校核“记录的命令参数形态可被引擎解析”是否定义——FR-016 要求确定性守卫校核参数形态“可被引擎解析（非 exit 2 参数错误）”：是在守卫中实际调用 `account-clause-coverage.py`（只读）还是静态解析其 argparse 声明，“解析”是否仅要求非 exit 2 即可还是要求执行结果合法？ [Ambiguity, Measurability, Req §FR-016, Req §SC-006, C-24]
- [ ] CHK027 - 既有 `--spec` 子串断言与“不改写不削弱”的判据是否写明——FR-016 点名 `test_clause_coverage.py::test_c5_analyze_skill_runs_the_accountant_as_a_fixed_read_only_step` 的 `--spec` 子串断言与 `--freeze` 禁止断言 MUST NOT 被改写；“不削弱”以测试文件字节不变、断言集合不变还是运行结果比较判定，该文件其余断言及其它相关守卫是否也在保护集内？ [Measurability, Consistency, Req §FR-016, Req §SC-006, C-24]

## 九、driver 接线与 framework-map 登记 (Requirement Coverage & Traceability)

- [ ] CHK028 - 无轮次目录时 driver 产物核验的行为是否定义——FR-017 要求 driver 的 analyze 产物核验指向最新 `round-NN/` 的 `report.md` 与 `findings.jsonl`；当 `<spec-dir>/analyze-reports/` 不存在或没有任何 `round-NN/`（analyze 未运行或零落盘）时，driver 判 stage 失败（缺产物）还是跳过/降级，是否有显式判据？ [Edge Cases, Gap, Req §FR-017, Req §SC-007, C-25]
- [ ] CHK029 - driver 文案“阶段日志为补充”的措辞边界是否可判定——FR-017 说阶段日志“可保留为补充而不再是唯一产物”，SC-007 要求“非 log-only”；判定某文案仍属“log-only 唯一产物”是否给出禁用短语/否定断言清单（如 `findings 报告正文`、`只读命令，不产新提交`），以及 driver 文案“MUST NOT 复述 ledger schema 或字段枚举”如何机械检查？ [Clarity, Measurability, Req §FR-017, Req §SC-007, C-25]
- [ ] CHK030 - 新建目录种类的登记义务是否在需求层可追溯——`<spec-dir>/analyze-reports/` 按 `shared/guidelines/directory-governance.md` §3 须同趟登记 `shared/definitions/framework-map.md` 的 Feature specs 行（+镜像），该义务只出现在契约 C-21 与 plan/tasks，requirements 的 FR-014/FR-015 及全文未提及 framework-map 或目录登记；需求是否漏写这条交付义务，以及 FR-015“既有 owner 页正文不被改写（只允许指针加法）”是否覆盖该类行内注记？ [Traceability, Gap, Req §FR-014, Req §FR-015, C-21, C-23]

## 十、守卫红 / 绿反例与唯一测试入口 (Acceptance Criteria Quality & Coverage)

- [ ] CHK031 - FR-020 (a)–(e) 的“红/绿”预期判决是否逐项写明——每簇“红”是否定义为缺主体时失败、补齐后转绿，负例（如 dup-id 复用、C/H-only residue 缺一项、stale/sha256 矛盾、孤儿 digest 条目、陈旧 `--spec` 残留）是否在需求层给出预期判决；确定性/无网络的判据（无随机、无时间依赖、fixture 隔离、静态还是运行期断网）是否点名？ [Completeness, Measurability, Req §FR-020, Req §SC-008, C-28]
- [ ] CHK032 - 「唯一测试入口」与「既有守卫断言不削弱」是否可判定——FR-020/SC-008 要求经 `scripts/bash/run-tests.sh` 运行是否含“MUST NOT 直接调用解释器级测试命令”的否定义务；“既有守卫断言 MUST NOT 被削弱”未点名受保护守卫集合（plan/tasks 列 8 个相关测试文件），也未说明以断言数、测试名集合还是失败名基线 `comm -13` 比较来判定，冻结基线由谁何时产出？ [Measurability, Dependency, Req §FR-020, Req §SC-008, C-28, C-31]

## 十一、segmented-run 范围边界 (Requirement Consistency & Scope)

- [ ] CHK033 - “不修改预算 owner / 不新增全量套件运行”是否可被变更集机械判定——FR-022/SC-009 说“不修改该 owner 或新增全量套件运行”，该义务靠变更集路径检查还是运行记录检查；本特性自身 implement/review 阶段按两槽位预算进行的全量运行是否不在此禁令内，边界措辞是否给出区分？ [Consistency, Measurability, Req §FR-022, Req §SC-009, C-29]
- [ ] CHK034 - FR-022 的括号内容是否复述测试预算 owner 规则——FR-022 摘写（baseline = implement 起点；closure = review 后；implement 内禁止第二次全量；中间阶段用 `targeted-set-v1`），这些是 owner `efficiency-model.md` §2.1 的规则正文；该摘要与 FR-015/FR-023 的 OSOT pointer-not-copy 纪律是否冲突，还是视为允许的指针式摘要？ [Consistency, Conflict, Req §FR-022, Req §FR-023, C-29, C-30]

## 十二、自托管双身份与分发 (Requirement Coverage & Measurability)

- [ ] CHK035 - FR-018 的分发复制面是否完整且与契约一致——FR-018 写 `specify init` 既有复制路径“（templates / skills / shared）”，而检查器落在 `scripts/python/` 且契约 C-26 / research M-04 的复制路径含 `scripts`；需求是否漏列 scripts 复制面，fresh init 断言是否必须覆盖检查器镜像与 owner 页？ [Consistency, Completeness, Req §FR-018, Req §SC-007, C-26]
- [ ] CHK036 - 镜像“不手改/byte-identical/无新增漂移”与 live/docs 收尾判据是否可复算——FR-018 要求镜像与 per-tool 副本由既有生成器产生且 byte-identical、不手改，`docs/reference/commands/analyze.md` 与守卫模块为 no-mirror surfaces；SC-007 的“无新增漂移”以什么基线（编辑前 `--check` 输出）比较、“表述与 owner 对齐”与“既有 spec 目录不被改写”是否有可判定谓词（禁用旧短语 + 含 owner 指针 / git diff 路径检查）？ [Clarity, Measurability, Req §FR-018, Req §FR-019, Req §SC-007, Req §SC-010, C-26, C-27]

## 十三、Closed-Set Claims / Bilingual / Grounded Naming (Requirement Measurability & Traceability)

- [ ] CHK037 - SC-009 的 Closed-Set Claims 五要件是否写全到可判定——SC-009 给出基线参照物 `3152eaa21` 与允许差异集散文描述，但“比较单元”（按哪条命令/范围派生变更集）未在 SC 行内点名、“可派生允许差异集”是等于 plan EAS 具名成员加 126 spec 证据路径族还是散文类别、“结构不变量”具体指哪些，是否只在契约 C-33 中完整成立？ [Completeness, Clarity, Req §SC-009, Req §FR-023, C-33]
- [ ] CHK038 - Bilingual / User-Facing Comprehension / Grounded Naming 的适用面与判据是否可判定——FR-023 要求“核心概念与关键流程 MUST 按 Bilingual Expression 在定义处双语呈现”，但未枚举哪些术语/流程算核心概念；面向人消息（owner 页、docs 页、检查器输出）的适用面是否点名；“计数、路径与行号 MUST 以实测为准并标注日期”的日期格式与落点是否写明；命名（`analyze-reports`、`report.md`、`findings.jsonl`、`digest.json`、`round.json`、`analyze-report-check.py`）是否与 Key Entities / clarify 定稿字样一致？ [Clarity, Coverage, Req §FR-023, Req §SC-010, C-30]

## 十四、依赖、前提与假设闭合 (Dependencies, Assumptions & Consistency)

- [ ] CHK039 - Execution Premises 在需求与 plan 两个载体中的 Status 是否一致且标明 dated 快照——需求表把 EP-004 / EP-006 记为 `unverified` 而 plan 已实测为 `verified`（EP-003 两表同为 `unverified`）；需求虽声明 plan 拥有 Status/Decision 权威，需求侧残留的旧状态是否会误导读者，是否标注为 dated 快照？ [Consistency, Req §EP-003, Req §EP-004, Req §EP-006, Req §Execution Premises]
- [ ] CHK040 - 阶段性条文与外部接口依赖是否给出通用规则与重裁条件——FR-023 把“requirements 阶段为文档型阶段，测试预算记 `not-run-docs-only`”这一 dated 阶段事实写进 FR，它是仅描述 requirements 阶段还是对后续文档型阶段（clarify/plan/tasks/checklist）的通用义务（A-15）；RS-002 以 `account-clause-coverage.py` argparse 为唯一接口事实源而需求未钉引擎版本/行为变更时的重裁条件（若 argparse 移除 `--spec-dir` 怎么办）？ [Consistency, Dependency, Req §FR-023, Req §A-15, Req §RS-002]

## Notes

- **Checker run**: `python3 .specify/scripts/python/validate-requirements.py .specify/specs/126-analyze-report-persistence/requirements.md` → `status: ok`，0 error / 0 warning（401 lines / 33 definition rows / 0 shared strings，六项检查全 pass）；逐字输出 `../test-evidence/checklist-gates.txt`。
- **Structural readings**: FR=23、SC=10（final 3 / supporting 7）、用户故事=7、Edge Cases=14、A=15、RS=8、EP=6、Q=14（requirements 8 + clarify 6）、共享字面量=0；contracts=5 文件 / 33 条款体（6 / 9 / 5 / 7 / 6，C-01…C-33 连续）；plan：T=4、PA=10、Constitution Check 26 行、Expected Artifact Set=35 成员、Fact Impact Sweep=9 事实标题（affected 0）、EP=6（5 verified / 1 unverified — EP-003）；tasks=32 行 / 10 相位 / DoD=6 / GATE=5 / 绿点 33/33 条款；data-model=E 14 / I 18 / V 16；quickstart=S 4；registry 126 行与详情文件状态均 `Planned`（Total Features 121 / 121 数据行）。命令与输出逐条留档于 `../test-evidence/checklist-spec-readings.txt`。
- **Self-check**: 程序核对结果留档于 `../test-evidence/checklist-selfcheck.txt`——40 条、CHK001…CHK040 连续且唯一、40/40 携带追溯锚（`[Req §…]` / `[C-…]`）、40/40 携带质量维度标签、零违禁起手式。条目直接引用 23/23 条 FR（FR-001…FR-023）、10/10 条 SC（SC-001…SC-010）、33/33 条契约条款（C-01…C-33）；复核者可依同型条目扩展核对。
- **Concurrency reading**: class `concurrent-by-default`；`requested=24 / effective=not_evaluated / effective_reason=single-unit`——本阶段写目标是单一新 checklist 文件与其证据，缺口扫描依赖同一份需求通读，属单一串行单元；无独立并行单元，无 dispatch/settle 区间读数。
- **Same-author detection**: 门不触发（所分析制品由本线 U1–U4 的独立阶段执行体撰写，早于本会话），未派发检测代理；依据与理由见头部 `Detection path` 行。
- **Stage gate**: `pre-analyze-check.py` 的动作域只有 requirements / plan / tasks，没有 checklist 阶段算子——本次调用以 exit 2 的 usage error 留存为工具覆盖读数（`../test-evidence/checklist-gates.txt`），不作为对本制品的失败判定。`flow-class-check.py --action lookup` → `flow_class=execution` / `flow_type=-` / `source=declaration` / `marker=null`。
- **Traceability coverage**: 40/40 条（100%）携带至少一个 `[Req §…]` / `[C-…]` 追溯锚，满足方法论 ≥80% 的要求；无条目以「跑一遍产品」才能回答。
- **Checklist history**: requirements 阶段的 `checklists/requirements.md`（2026-12-16，验证性质、全勾选）保持不动；本文件是本阶段新增的 dated 文件，其未勾选行原样留存，后续答复按技能规定的 append-only 形态写入新的 `recheck-<date>-<topic>.md`。
- **Open findings posture**: 高影响条目集中在委托参照物与比较边界（CHK001–CHK002）、需求正文与 owner 文档的定义点张力（CHK003、CHK022）、记录集合一致口径（CHK004）、`sampling` 语义与畸形载体（CHK005–CHK006）、ID 前缀映射与同一性判据（CHK007–CHK008）、status×disposition 与 C/H-only/residue 门禁（CHK009–CHK011）、`invalid` verdict 与 `--json` 契约（CHK013、CHK018）、只读对象集合封闭性（CHK019）、钉值字面量保留（CHK024）、7 文件 vs Clarifications “6 面/3 副本”（CHK025）、framework-map 登记缺口（CHK030）、FR-018 漏列 scripts 复制面（CHK035）、SC-009 五要件与 FR-022 复述张力（CHK034、CHK037）、前提状态快照（CHK039）；放行判定由复核者在 implement 之前作出，本清单本身不构成放行结论。
