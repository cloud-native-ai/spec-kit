# Requirements-Quality Checklist: Docs Evidence Gate（文档证据门禁）— 委托保真、证据面散文视图/基线、validate 豁免清单/基线、owner 接线与双身份守卫的高风险复核

**Purpose**: 检验 Feature 129 需求文本（`requirements.md`）的**写作质量**——委托原文与两条 backlog 原文的逐字保真边界是否可复算、行内代码剥离后的散文视图判定与边界是否可机械判定、untracked `HEAD` 基线与无 `HEAD` 降级是否闭合、pointer-only commit token 归一判据是否无歧义、validate 基线存储 `docs/.speckit/validate-baseline.json` 与身份匹配/生命周期/输出退出语义是否可判定、`expression-gates.md` 四条规则句的 OSOT 单一定义点与 `G-plan-structure` / `G-implement-structure` 接线是否可核对、gate-then-commit 顺序与读数三元组是否可测、双身份源+镜像 `sync-mirrors.py` 一致是否闭合、既有边界/值域不变（证据等级三值、六面封闭集、算子 id、`structure-baseline.txt` 不合并）是否封界、守卫红/绿反例完备性与 CLI 契约是否完整、既有测试钉值更新边界是否明确、Closed-Set Claims 五要件是否成立。每一条都是对需求文本（或它点名的契约条款 / 假设条目 / 前提行）的提问，**不是**对实现行为的检验：凡只有跑一遍产品才能回答的条目，本身就是本清单的缺陷。
**Created**: 2026-12-16
**Feature (Requirement Scope)**: Feature 129 Docs Evidence Gate（文档证据门禁）— `.specify/features/129-docs-evidence-gate.md`（status: **Planned**）。本清单位于 `/speckit.implement` 之前，按 Feature Integration Protocol（`/speckit.checklist` 仅在 implement 之后才发起 `Implemented → Ready for Review`）不发起状态迁移、不编辑 registry 两载体。
**Requirements (What)**: [../requirements.md](../requirements.md) — 本轮机械读数（2026-12-16，`validate-requirements.py`，逐字输出见 `../test-evidence/checklist-gates.txt`）：`status: ok`，**352 行 / 30 definition rows / 0 shared strings / 0 error / 0 warning**，`id-contiguous` / `doc-order` / `ref-resolvable` / `marker-count` / `dup-id` / `path-marker` 全 pass。程序计数（`../test-evidence/checklist-spec-readings.txt`）：**20 FR**（FR-001…FR-020）、**10 SC**（SC-001…SC-010；`Path: final` 5 / `supporting` 5）、**6 用户故事**、**14 条 Edge Cases**、**16 条 A 裁定**（A-01…A-16）、**8 行 Runtime Stack**（RS-001…RS-008）、**6 条 Execution Premises**（EP-001…EP-006）、**7 条澄清问答行**、**0 个共享字面量**（validate-requirements 读数）。
**Specifications (How, context only)**: [../plan.md](../plan.md)（Constitution Check 26 行 / Decision Tensions T-001…T-003 / PA1…PA10 / Expected Artifact Set 22 成员 / Fact Impact Sweep 12 事实标题，affected 0 / Execution Premises 6 行：verified 5 + unverified 1〔EP-003〕）、[../tasks.md](../tasks.md)（**35** 任务行 / **9** 相位（Phase 1–9）/ Tests Mode ON / GATE-1…GATE-5 / DoD-1…DoD-6 / 绿点 28 条款认领）、[../contracts/](../contracts/)（**4 文件 / 28 条款体**：evidence-face C-01…C-08 / validate-baseline C-09…C-16 / expression-gates-wiring C-17…C-22 / dual-identity-and-guards C-23…C-28）、[../data-model.md](../data-model.md)（E-1…E-11 / I-01…I-10 / V-01…V-14）、[../quickstart.md](../quickstart.md)（S-1…S-4）、[../feature-ref.md](../feature-ref.md)（FR→条款 20 行 / SC→证据 10 行）——**只**用于暴露需求的缺口、歧义与冲突，**从不**为它们自身打分。
**Readers**: 按 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者判定——需要决定「本需求集能否从 checklist 放行进 implement」的框架维护者与 implement 操作者；不新建读者基准。
**Reading scenario**: 复核者打开本文件，决定三件事：(1) 哪几条需求缺陷必须在 implement 之前修掉；(2) 哪些项可登记为「已裁定、由下游承载」（裁判归 Clarifications 与 plan / 契约）而放行；(3) 哪些项因判据依赖尚未落地的机制（守卫模块、冻结基线、基线声明文件）而保持观察。按条末的 `[Req §…]` / `[C-…]` 锚回到正文逐字核对。
**Focus / Depth / Audience**: Focus = 阶段简报点名的十二簇高风险面——(1) 委托原文保真与两条 backlog 原文逐字；(2) 行内代码剥离散文视图判定与边界；(3) untracked `HEAD` 基线与无 `HEAD` 降级；(4) pointer-only commit token 归一判据；(5) validate 基线存储 `docs/.speckit/validate-baseline.json` 与身份匹配/生命周期/输出退出语义；(6) `expression-gates.md` 四条规则句 OSOT 单一定义点与 `G-plan-structure` / `G-implement-structure` 接线；(7) gate-then-commit 顺序与读数三元组；(8) 双身份源+镜像 `sync-mirrors.py` 一致；(9) 既有边界/值域不变（证据等级三值、六面封闭集、算子 id、`structure-baseline.txt` 不合并）；(10) 守卫红/绿反例完备性与 CLI 契约；(11) 既有测试钉值更新边界；(12) Closed-Set Claims 五要件。Depth = **Standard**（阶段简报固定了覆盖簇、未追加深度；本文件 40 条在方法论软上限 40 之内）；Audience = **Reviewer**。技能 §2 的三个意图澄清问题被阶段简报的显式覆盖清单预答，未再询问；无用户指定条目需合并。
**Detection path**: same-author 条件**不成立**——`requirements.md` / `plan.md` / `tasks.md` / `contracts/` 由本无人值守 SDD 线内相互独立的阶段执行体（U1–U4）撰写，本执行体未撰写所分析的任何制品；按 `.specify/shared/workflow/objective-analysis-gate.md` § When the gate fires 的「制品早于本会话 / 作者不同」分支，门不触发，未派发 fresh-context 检测代理。缺口扫描由本执行体直接完成；可机械核对的前提（FR / SC / 用户故事 / Edge / A / RS / EP / Q / 条款 / 任务 / PA / EAS / 绿点）均以程序读数当场取证，见 Notes 与 `../test-evidence/checklist-spec-readings.txt`。

**Note**: 由 `/speckit.checklist` 按 `.specify/skills/internal/create-checklist/SKILL.md` 生成；方法论 owner 为 `.specify/shared/guidelines/checklist-methodology.md`，结构模板为 `.specify/templates/checklist-template.md`。勾选一条的唯一依据是**需求文本本身**（或该条目点名的 owner 行 / 契约条款 / 假设条目）给出了答案；答「否」产出的是对 `requirements.md` 的 finding，不是一条实现任务。本文件是 checklist 阶段的**新增 dated 文件**；requirements 阶段的 `checklists/requirements.md` 是历史记录，不被刷新或改写。预实现 checklist 不发起状态迁移、不改 registry 两载体（状态保持 `Planned`）。

## 一、委托原文保真与两条 backlog 原文逐字 (Requirement Clarity & Traceability)

- [ ] CHK001 - 「派发简报 §1」作为逐字比对的 canonical 参照物是否持久可寻——该简报位于受制裁临时根（`.specify/.tmp/sdd-loop/tmp/129-docs-evidence-gate/brief-requirements.md`），临时载体清理后复核者拿不到参照原文；需求是否声明一个持久副本或指纹（哈希 / 字符数摘要）作为复算锚？ [Clarity, Dependency, Req §FR-001, Req §SC-009, C-28]
- [ ] CHK002 - 「逐字承载」的比较载荷边界是否写明——两条 backlog 原文（含 `证据：` 字面量、反引号路径与原文标点）的比较窗口是 `**Input**` 载荷整串还是引号内的子串，首尾引号 / 空白 / 末尾句点是否在窗口之内，还是依赖 `test-evidence/verbatim-check.txt` 的默契约定？ [Ambiguity, Measurability, Req §FR-001, Req §SC-009, C-28]
- [ ] CHK003 - 委托转述的保真义务面是否划定——FR-001 只要求 `**Input**` 逐字并援引 Commission Fidelity（宪法 XXV），那么其他下游文本（Overview、Edge Cases、Summary）转述委托时是否需要保真台账，或至少必须保留 `pointer-only commit` / `exemption list/baseline` 等原词？ [Coverage, Consistency, Req §FR-001, Req §A-01, C-28]

## 二、行内代码剥离散文视图判定与边界 (Requirement Clarity, Consistency & Coverage)

- [ ] CHK004 - 「散文视图（prose view）」在需求层是否有可机械判定的定义——行内代码 span 的边界（N 个反引号起止于恰为 N 个反引号）、闭合 span 替换为等长空格保持偏移、未闭合反引号串保持字面——还是这些只在契约 C-01 成文，使 FR-002 自身不足以独立判定「剥离」的语义？ [Clarity, Measurability, Req §FR-002, Req §Edge Cases, C-01]
- [ ] CHK005 - 标记判定的边界情形是否完整列在需求文本——单反引号、多反引号 span、`证据：` 与 `证据:` 两种冒号形态、同行行内代码与散文同时出现标记、围栏代码块继续整段跳过，还是只在 Edge Cases 有部分提及？ [Coverage, Edge Case, Req §FR-002, Req §Edge Cases, C-01]
- [ ] CHK006 - 「标记偏移取自散文视图、字段从该偏移在原始行上解析」的语义是否在需求中写明——否则合法标注内 ``source: `pytest -q` exit 0`` 的行内代码会否被剥离破坏，需求是否会允许「先剥离再解析整行」的读法？ [Consistency, Clarity, Req §FR-002, Req §FR-003, C-02]
- [ ] CHK007 - 五条既有 evidence 规则名、等级封闭三值（实测 / 推断 / 引用）与 `as-of YYYY-MM-DD` / `source:` 必填语义是否在需求层被明确保持（点名或有可解析指针）——还是只在契约 C-02 成文，使 FR-003 的「原样适用」没有可核对的名单？ [Consistency, Measurability, Req §FR-003, Req §FR-015, Req §SC-001, Req §SC-006, C-02]

## 三、untracked HEAD 基线与无 HEAD 降级 (Requirement Clarity & Coverage)

- [ ] CHK008 - untracked 基线的来源、时钟与适用范围是否一次写全——`HEAD` 提交日期（`git log -1 --format=%cs HEAD`）与 tracked 文件 `%cs` 同钟、禁用文件系统 mtime，且覆盖未跟踪 / 已 `git add` 未提交 / 被忽略但经 `--path` 显式指定的 git 工作树内三类路径？ [Clarity, Completeness, Req §FR-004, Req §A-02, Req §Edge Cases, C-04]
- [ ] CHK009 - 三条降级边界是否一致且互斥——git 工作树之外、git 不可用、仓库无任何提交（unborn `HEAD`）都保持 `not-evaluated` 降级、退出 1、绝不算通过，`--allow-degraded` 为唯一显式放宽，且降级记录字段集（face / status / path / line / reason）与 reason 非空的要求是否在需求侧可追溯？ [Consistency, Coverage, Req §FR-005, Req §SC-002, Req §Edge Cases, C-04, C-07]
- [ ] CHK010 - 失败侧语义与读数一致性在需求中是否都可量化——untracked 的 `as-of` 早于定义基线时 MUST 报 `as-of-stale`（`as_of < baseline`，等于为新鲜）而非降级；「同一工作树内容下提交前与同日提交后读数一致」的读数集（退出码、evidence face 状态、finding 集、degradation 集）是否必须等到 FR-012 Q4 才可寻，需求是否应在此处给出定义或显式交叉引用？ [Measurability, Consistency, Req §FR-004, Req §FR-005, Req §FR-012, Req §SC-002, Req §SC-005, C-04]

## 四、pointer-only commit token 归一判据 (Requirement Clarity, Consistency & Measurability)

- [ ] CHK011 - pointer-only 的可机械判定定义是否在需求层完整闭合——指针 token 的三类（Markdown 链接目标、URL、含 `/` 的路径引用 token 可带 `#anchor`）、封闭指针框架词/标点、剩余 token 序列逐项相等且指针 token 序列确有变化，需求是把封闭词表交给 owner 成文还是已自含名单？ [Completeness, Clarity, Req §FR-006, Req §A-03, C-05, C-18]
- [ ] CHK012 - 保守侧情形是否穷举且与内容提交同判——文件首次提交（无父版本）、指针与内容混合改动、仅空白/标点改动、`old == new`、首父不存在或 blob 不可读是否全被点名按内容变更提交处理？ [Coverage, Completeness, Req §FR-006, Req §Edge Cases, C-05, C-18]
- [ ] CHK013 - 封闭词表与标点集在澄清 Q2、FR-006 与契约 C-05/C-18 之间是否逐项一致——ASCII 不分大小写（`owner` / `pointer` / `see` / `reference` / `ref` / `path`）vs CJK 精确（`指针` / `路径` / `路径引用` / `见` / `链接`）、封闭标点集（反引号、`:`、`：`、`→`、`->`）、以及「纯数字段形态如日期不算路径 token」的边界是否同一读法？ [Consistency, Clarity, Req §FR-006, Req §A-03, C-05, C-18]
- [ ] CHK014 - 「提交信息措辞不参与判定」与「基线取该文件最近一次非 pointer-only（内容提交）的 `%cs` 日期」两条是否都可判定——前者排除按 message 关键字启发式，后者要求逐提交对首父旧/新全文比较（tracked 基线遍历）在需求层是否点明，且首提交与混合提交的保守侧是否与基线定义一致？ [Measurability, Consistency, Req §FR-006, Req §FR-007, Req §SC-003, C-03, C-05, C-18]

## 五、validate 基线存储、身份匹配、生命周期与输出退出语义 (Requirement Clarity, Consistency & Coverage)

- [ ] CHK015 - 基线存储形态与 schema 定义责任是否单一且闭合——`docs/.speckit/validate-baseline.json`、顶层恰含 `entries`、每条恰含 `kind`/`path`/`detail`（非空字符串）与 `note`（字符串），缺失 / 不可读 / 非法 JSON / 缺键多键 / 空串 / 类型不符一律输入错误（退出 2）而非空基线通过；存储形态与旗标成文于 docs-utils 侧（`--help` + `skills/external/create-docs/references/engine-invocations.md` § Validate），`expression-gates.md` 只按路径指针引用？ [Clarity, Completeness, Req §FR-009, Req §FR-014, Req §SC-007, Req §Edge Cases, C-09, C-13, C-22]
- [ ] CHK016 - 身份匹配规则是否无歧义——`(kind, path, detail)` 三元组精确多重集一对一吸收（匹配数 = min(违规数, 条目数)）、同身份超额计新增、无归一化 / 前缀 / 模糊 / 行号无关匹配、身份任一分量变化即新增，需求文本是否把这些否定面都写明？ [Consistency, Measurability, Req §FR-009, Req §Edge Cases, C-11]
- [ ] CHK017 - `--baseline <FILE>` 的 opt-in、只读与缺省兼容是否写全——不传时不自动加载任何基线且缺省输出/退出逐字不变，传入时 validate 只读（不写基线、不建目录、不暂存提交），路径解析以调用方当前工作目录为基准？ [Consistency, Clarity, Req §FR-008, Req §FR-010, Req §SC-004, C-10, C-16]
- [ ] CHK018 - 带基线时的输出字段与退出码语义是否完整可测——保留全量 `violations` 并增量 `baseline` 对象（`path` / `known` / `new` / `stale` / `counts`），`new` 空 → 0 / 非空 → 1，known / stale 可见但不阻断，畸形输入 → stderr 错误 + 退出 2 且 stdout 无成功 JSON？ [Completeness, Measurability, Req §FR-011, Req §SC-004, C-12, C-13]
- [ ] CHK019 - 基线生命周期是否闭合且可判定——validate 绝不自动写基线；唯一创建/更新入口 `--action update-baseline --root <R> [--baseline <FILE>] [--note <TEXT>] [--allow-special <NAME>…]`；输出 `added` / `removed` / `retained` 并保留留存 `note`；陈旧条目在读取（`baseline.stale`）与更新（`removed`）均可见、不静默丢弃；重复运行幂等？ [Coverage, Clarity, Req §FR-010, Req §Edge Cases, C-14]
- [ ] CHK020 - 与 `--allow-special` 及旗标作用域的关系是否写明——扩展保留名后的违规仍走同一分类流程，且 `--baseline` 仅 validate / update-baseline 消费、`--note` 仅 update-baseline 消费，其他动作传入为输入错误退出 2？ [Consistency, Coverage, Req §FR-009, Req §FR-011, C-11, C-15]

## 六、expression-gates.md 四条规则句 OSOT 单一定义点与算子行接线 (Requirement Consistency & Measurability)

- [ ] CHK021 - 「四条规则句定义点计数 = 1」是否可操作定义——四条规则句在需求里是否被逐一列举（标记判定、untracked 基线、pointer-only 定义与基线、gate-then-commit 顺序/读数），「定义点」以何种判据（标题集合 / 规则句检索）计数，是否写明其他位置只按路径引用？ [Measurability, Ambiguity, Req §FR-012, Req §FR-014, Req §SC-007, C-17, C-22]
- [ ] CHK022 - 两算子行的接线判据是否可判定——`G-plan-structure` 与 `G-implement-structure` 的执行算子命令指向 `--baseline docs/.speckit/validate-baseline.json` 且每个 `--flag` 可被引擎 `--help` 接住，「零新增违规」绑定 `new` 为空（known / stale 可见但不阻断），同时算子 id / 对应面 / 阻断级别 / 行数不变？ [Clarity, Consistency, Req §FR-012, Req §FR-014, Req §SC-007, C-20]
- [ ] CHK023 - `expression-gates.md` 需承载的四处内容是否在需求中完整枚举——(a) 算子表两行接线、(b) § 证据分级与 as-of 三处规则句、(c) § 结构/链接/构建只是必要条件与机制一致、(d) gate-then-commit 顺序与读数，且既有字面量守卫所需措辞被保留？ [Coverage, Traceability, Req §FR-012, Req §SC-007, C-17, C-18, C-19, C-21]
- [ ] CHK024 - 2026-10-24 快照的定位是否无歧义——`violations = 3`（`broken-link` 2 + `note-frontmatter` 1）可保留为 dated record，但 MUST NOT 与机制句冲突或被称为机制基线，这一层级差别在需求文本是否写明？ [Consistency, Clarity, Req §FR-012, Req §SC-007, C-21]
- [ ] CHK025 - 对其他 owner 页的允许编辑面是否封界——`expression-gates.md` 之外的 owner 页只允许必要的指针加法（`skills/external/create-docs/SKILL.md` 至多必要指针加法），不得复述面表、字段、阈值或枚举，该边界是否在需求中可判定？ [Consistency, Measurability, Req §FR-014, Req §FR-019, C-22]

## 七、gate-then-commit 顺序与读数三元组 (Requirement Clarity & Consistency)

- [ ] CHK026 - 顺序是否唯一确定——「写入/编辑（工作树）→ 门禁（对工作树内容判定，不要求先有提交）→ 提交 → 提交后复跑同一命令」，且「门禁 MUST 可在提交存在之前完成判定（不得要求先提交后过门禁）」是否明确写出？ [Clarity, Consistency, Req §FR-012, Req §A-05, C-19]
- [ ] CHK027 - 「提交后复跑一致」的读数集是否精确——退出码、evidence face 状态（`pass` / `fail` / `not-evaluated`）、finding `(rule, path, line)` 集、degradation `(status, path, line, reason)` 集四项全部相同，且 FR-012 Q4 的「读数三元组」措辞是否已说明其实指四项集合以免误读？ [Measurability, Ambiguity, Req §FR-012, Req §SC-005, C-19]
- [ ] CHK028 - 失败侧与跨日边界是否完整——过期/畸形标注或基线外新增违规仍必须阻断（非零退出），同日提交不翻转、跨日按既有 as-of 语义（早于新基线 → `as-of-stale`）是否写明？ [Coverage, Consistency, Req §FR-013, Req §Edge Cases, Req §SC-005, C-19]
- [ ] CHK029 - 端到端场景的步骤序列是否逐步可判定——新文档完整新鲜标注 → 提交前门禁退出 0 → 提交 → 提交后复跑 0 → pointer-only 提交 → 复跑 0，加上过期/畸形/基线外违规触发非零退出，每一步的断言对象是否明确？ [Completeness, Measurability, Req §FR-013, Req §SC-005, C-19]

## 八、双身份源 + 镜像 sync-mirrors.py 一致 (Requirement Coverage & Consistency)

- [ ] CHK030 - 框架源与镜像对子清单是否闭合且与 plan 一致——四个触达源（`scripts/python/doc-consistency-check.py`、`skills/external/create-docs/scripts/docs-utils.py`、`shared/workflow/expression-gates.md`、`skills/external/create-docs/references/engine-invocations.md`）经既有 `sync-mirrors.py`（`scripts → .specify/scripts` strict、`skills/external → .specify/skills` 扁平、`shared → .specify/shared`）生成 `.specify/` 镜像，且镜像 MUST NOT 手改？ [Consistency, Coverage, Req §FR-016, Req §SC-008, C-23, C-24]
- [ ] CHK031 - 「源与镜像两形态行为一致」是否有可判定的比对面——同一 fixture 分别以框架源与镜像形态执行两个引擎，比较退出码与指定的 JSON 字段（`faces` / `findings` / `degradations` 或 `violations` / `baseline` / `added` / `removed` / `retained`），而不是笼统的「一致」？ [Measurability, Clarity, Req §FR-016, Req §FR-018, Req §SC-008, C-24]
- [ ] CHK032 - 下游分发路径与零漂移基线是否可追溯——「下游项目经既有镜像/init 分发收到修正」的断言是否有可复算的 `sync-mirrors.py --check` 零新增漂移判据，且编辑前基线（全对 rc 0，M-02）在需求或 plan 的何处可寻？ [Clarity, Dependency, Req §FR-016, Req §SC-008, C-23]

## 九、既有边界 / 值域不变 (Requirement Consistency & Scope)

- [ ] CHK033 - 保持不变的值域集合是否封闭可查——证据等级封闭三值、注记语法（除标记判定外）、六面封闭集与算子 id、`evidence-step.md` 七态、`single-run-evidence.md` 值域、`confirmation-gates.md` 判据，逐项「不得重定义 / 合并 / 放宽」是否在需求文本同一句法下可核对？ [Completeness, Consistency, Req §FR-015, Req §SC-010, C-08, C-22]
- [ ] CHK034 - 两套基线机制的分离是否无冲突——docs-utils validate 基线存储与 `doc-consistency-check.py --action structure` 的 `structure-baseline.txt` 互不合并、互不替代，是否在 FR-015、显式排除项与契约 C-16 给同一读法？ [Consistency, Ambiguity, Req §FR-015, Req §A-14, Req §显式排除项, C-08, C-16]
- [ ] CHK035 - 「不新增机制」与「不改写既有物」的禁止面是否可结构化搜索——不新增守护进程 / 常驻服务 / linter 服务 / 第二分类数据文件 / 新 `/speckit.*` 命令；不改写既有 spec 目录、历史记录或无关 owner 页；不批量重盖既有证据标注；不更改既有违规 kind、结构基线值或门禁阈值；不自动提交、无网络依赖？ [Clarity, Measurability, Req §FR-019, Req §SC-010, C-28]

## 十、守卫红/绿反例完备性与 CLI 契约 (Acceptance Criteria Quality & Coverage)

- [ ] CHK036 - 守卫最小覆盖面是否逐项给出红/绿预期——契约 C-25(a)–(h) 八类（行内代码标记、untracked 三态、pointer-only 与内容序列、validate 基线生命周期、gate-then-commit 端到端、两脚本 CLI 契约、OSOT 定义点计数、镜像与双形态执行）是否在需求层可追溯，且唯一入口 `scripts/bash/run-tests.sh` / 确定性 / 无网络是否点名？ [Coverage, Completeness, Req §FR-017, Req §SC-001, Req §SC-002, Req §SC-003, Req §SC-004, Req §SC-005, Req §SC-006, Req §SC-007, Req §SC-008, Req §SC-010, C-25]
- [ ] CHK037 - CLI 与输出接口兼容契约是否写全——两脚本 `-h`/`--help` 零副作用、`--version` 单行身份、未声明选项（含 `--` 之后）非零退出，既有 action / faces / 五条 finding 规则名 / verify JSON 字段 / 退出码 0/1/2 保持，新增 `--baseline` / `--note` / `update-baseline` 进入声明词表且 `--help` 可见、新字段增量或给出迁移说明？ [Completeness, Measurability, Req §FR-018, Req §SC-006, C-06, C-15, C-27]

## 十一、既有测试钉值更新边界 (Requirement Consistency & Assumptions)

- [ ] CHK038 - 既有测试钉值的更新边界是否可判定——只有钉住缺陷行为（无历史降级、pointer-only 重置基线、行内代码标记误判）的断言才可按 FR-017 更新为修正后行为并在提交说明披露，「不削弱」以测试名集合 / 断言计数 / diff 形态中的哪一判据裁定，冻结失败名基线的路径与 `comm -13` 比较形态由哪个 owner 拥有？ [Ambiguity, Measurability, Req §FR-017, Req §A-15, Req §SC-006, Req §SC-010, C-26]

## 十二、Closed-Set Claims 五要件 (Requirement Measurability & Traceability)

- [ ] CHK039 - SC-010 是否把 Closed-Set Claims 五要件写到可判定——基线参照物（feature base 提交 `3152eaa21`）、比较单元（`plan.md` 声明的产物类）、可派生允许差异集（Expected Artifact Set 具名成员 ∪ 规格子树证据类）、补集断言与结构不变量（语法、无未展开占位、既有节/算子表序不变、指针可解析）、未定义聚合词清零，五项是否逐项可核对？ [Completeness, Clarity, Req §FR-020, Req §SC-010, C-28]
- [ ] CHK040 - SC-010 的允许差异集读法是否唯一、写作义务的验证判据是否可判定——「按被编辑源经依赖映射派生」与「由守卫测试钉住」两种表述是择一还是并列，带日期的证据落点（`test-evidence/`、`notes/`）是允许差异集成员还是在比较单元之外；FR-020 的「守卫/评审抽查」是否是可判定的验证判据？ [Ambiguity, Consistency, Req §FR-020, Req §SC-010, C-28]

## Notes

- **Checker run**: `python3 .specify/scripts/python/validate-requirements.py .specify/specs/129-docs-evidence-gate/requirements.md` → `status: ok`，0 error / 0 warning（352 lines / 30 definition rows / 0 shared strings，六项检查全 pass）；逐字输出 `../test-evidence/checklist-gates.txt`。
- **Structural readings**: FR=20、SC=10（final 5 / supporting 5）、用户故事=6、Edge Cases=14、A=16、RS=8、EP=6、Q=7、共享字面量=0；contracts=4 文件 / 28 条款体（8 / 8 / 6 / 6：C-01…C-28）；plan：T=3、PA=10、Expected Artifact Set=22 成员、Fact Impact Sweep=12 事实标题（F-1 / F-2 / F-2b / F-3…F-11，affected 0）、EP=6（verified 5 / unverified 1〔EP-003〕）；tasks=35 行 / 9 相位 / DoD=6 / GATE=5 / 绿点 28 条款认领（去重条款 id 恰 28）；registry 129 行与详情文件状态均 `Planned`。命令与输出逐条留档于 `../test-evidence/checklist-spec-readings.txt`。
- **Self-check**: 程序核对结果留档于 `../test-evidence/checklist-selfcheck.txt`——40 条、CHK001…CHK040 连续且唯一、40/40 携带追溯锚（`[Req §…]` / `[C-…]`）、40/40 携带质量维度标签、零违禁起手式。条目直接引用 20/20 条 FR（FR-001…FR-020）、10/10 条 SC（SC-001…SC-010）、28/28 条契约条款（C-01…C-28）；复核者可依同型条目扩展核对。
- **Concurrency reading**: class `concurrent-by-default`；`requested=24 / effective=not_evaluated / effective_reason=single-unit`——本阶段写目标是单一新 checklist 文件与其证据，缺口扫描依赖同一份需求通读，属单一串行单元；无独立并行单元，无 dispatch/settle 区间读数。
- **Same-author detection**: 门不触发（所分析制品由本线 U1–U4 的独立阶段执行体撰写，早于本会话），未派发检测代理；依据与理由见头部 `Detection path` 行。
- **Stage gate**: `pre-analyze-check.py` 的动作域只有 requirements / plan / tasks，没有 checklist 阶段算子——本次调用以 exit 2 的 usage error 留存为工具覆盖读数（`../test-evidence/checklist-gates.txt`），不作为对本制品的失败判定。`flow-class-check.py --action lookup --unit-id spec:129-docs-evidence-gate` → `flow_class=execution` / `flow_type=-` / `source=declaration` / `marker=null`。
- **Traceability coverage**: 40/40 条（100%）携带至少一个 `[Req §…]` / `[C-…]` 追溯锚，满足方法论 ≥80% 的要求；无条目以「跑一遍产品」才能回答。
- **Checklist history**: requirements 阶段的 `checklists/requirements.md`（2026-12-16，验证性质、全勾选）保持不动；本文件是本阶段新增的 dated 文件，其未勾选行原样留存，后续答复按技能规定的 append-only 形态写入新的 `recheck-<date>-<topic>.md`。
- **Open findings posture**: 高影响条目集中在委托参照物与比较边界（CHK001–CHK002）、散文视图定义与字段保留（CHK004、CHK006）、untracked 读数集与降级边界（CHK008–CHK010）、pointer-only 词表一致与保守侧（CHK011–CHK014）、validate schema 严格性与生命周期可见性（CHK015、CHK018–CHK020）、owner 定义点计数与算子接线（CHK021–CHK025）、读数三元组措辞（CHK027）、镜像比对面与下游基线（CHK031–CHK032）、值域不变与两套基线分离（CHK033–CHK035）、守卫覆盖面与 CLI 契约（CHK036–CHK037）、既有测试钉值「不削弱」判据（CHK038）、SC-010 允许差异集读法与验证判据（CHK040）；放行判定由复核者在 implement 之前作出，本清单本身不构成放行结论。
