# Contract: 概念语义、相邻边界与采用分类（positioning-semantics）

**Feature**: 135-path-time-positioning → Feature 135 Path-Time Positioning（文件路径的时空定位）
**FR 覆盖**: FR-001, FR-002, FR-003, FR-004, FR-013, FR-014, FR-015, FR-017, FR-018, FR-020, FR-022
**载体**: `shared/definitions/path-time-positioning-definitions.md`（[[STR-001]]，框架源；镜像 `.specify/shared/definitions/` 经 `sync-mirrors.py` 生成）；本契约只作设计约束，语义最终只在 owner 文档出现一次。实体见 `data-model.md` E-09 / E-10；相邻 `grammar-and-anchors.contract.md`（C-15…C-33）、`engine-interface.contract.md`（C-34…C-48）、`declaration-and-wiring.contract.md`（C-49…C-62）。

## 条款

- **C-01** (commission fidelity and requirements immutability): `requirements.md` 的 `**Input**` payload MUST 保持逐字不变（114 Unicode 字符 / UTF-8 306 字节 / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`）；本 plan 及其产物 MUST NOT 翻译、改写、概括或替换该原文；任何行动前转述按 Commission Fidelity 纪律记录保真台账（`shared/definitions/commission-fidelity-definitions.md`）。(FR-001; SC-010)

- **C-02** (single concept owner and ownership declaration): 「文件路径的时空定位」概念 MUST 有唯一权威定义点 `shared/definitions/path-time-positioning-definitions.md`（[[STR-001]]）；该页 MUST 在开头声明 single source of truth、其拥有的全部事实面与「其他位置只按路径/节锚引用」义务；`.specify/shared/definitions/` 只作生成镜像（逐字节一致，不手改）；其他文档 MUST NOT 提供第二定义点或复述其闭集、表格或判据。(FR-002; SC-001, SC-009)

- **C-03** (definition and components): owner 页 MUST 定义 Path-Time Positioning（文件路径的时空定位）为**空间组件**（仓库根相对 POSIX 文件路径，可带一个可选内容锚点）与**时间组件**（可解析为恰好一个提交对象 ID 的 Git 版本标识）的结合；二者缺一不可，只有路径是活路径引用/空间-only 引用，只有提交或区间是时间-only 身份/区间引用，均不是时空定位；解析的「明确」以对 Git 对象库的确定性解析为准，不以文件系统当前内容、mtime 或「最新 HEAD」猜测；内容标识是可选独立组件，不构成定位也不替代任一组件；仓库身份不内嵌于定位符，由调用/评估上下文（显式 Git 仓库根）解析。(FR-003; SC-001, SC-004)

- **C-04** (terminology, bilingual canonical term, glossary timing): 规范双语术语 MUST 为 `Path-Time Positioning（文件路径的时空定位）`（可列别名 `spatiotemporal positioning` / `时空定位` / `path-time locator`）；词汇表登记 MUST 在 implement 收尾按既有 glossary 协议以 `origin=auto` / `status=proposed` 落盘（unattended 无用户确认，不使用 `user`/`confirmed`），双语指向 [[STR-001]]，MUST NOT 与 Pinning / Anchor / History / Memory 等既有词条合并同义，MUST NOT 复制 owner 闭集；本 plan/tasks 阶段不写入 `.specify/glossary.md`。(FR-002, FR-022; SC-009)

- **C-05** (live path reference vs time-frozen reference): owner 页 MUST 以可判定判据区分两类引用：**活路径引用**（指向当前 owner/当前文件位置、预期随文件演化继续指向当前内容）MUST 保持空间-only，MUST NOT 被要求、自动改写或追溯冻结；**时间冻结引用**（对某一提交下文件/内容的声明，或 dated 记录载体中的内容主张）MUST 组合空间与时间，且只以两种形态之一表达——(a) 自包含规范定位符（或等价结构化字段）；(b) 同记录或同一明确限定小节内唯一显式不可变或已归一化提交上下文（如 `REVIEW_BASE`/`REVIEW_HEAD`、`baseline_commit`、`stage_base_commit`/`spine_stage_base_commit`、`pinned_commit` 或 dated 记录显式提交字段）；多提交记录（base/head 双区间、多提交范围或同时出现 base 与 head）中每个路径引用 MUST 显式绑定到对应提交；无显式时间上下文而暗示「当前 HEAD」「最新版本」「mtime」的写法 MUST NOT 被接受；冻结记录 MUST NOT 持久化可变 ref、缩写提交或非完整提交 ID；混合载体按字段/行分别归类（当前态字段活引用，dated 内容主张时间冻结）。(FR-013; SC-005)

- **C-06** (adjacent-concept boundary table): owner 页 MUST 提供可判定相邻概念边界表，至少覆盖 requirements `### 相邻概念边界判定` 的 13 行概念并每行给出「概念 / 是否时空定位 / 可判定判据 / 既有 owner 指针」：普通文件路径/Markdown 链接/docs `Source:` pointer、`path#Heading` pinning locator、`path:line`、技能引用、证据指针/`evidenceRefs`、journal 指针与 `commit:<sha>`、提交与区间引用（`commit:<sha>`、`base..head`、`REVIEW_BASE`/`REVIEW_HEAD`）、依赖版本 pin、seal `pinned_commit`、状态脊 `stage_base_commit`/`spine_stage_base_commit`、Anchor/Goal 定义、既有 `git rev-parse`/`git show`/`git blame` 用法、内容标识/内容摘要；该表 MUST NOT 推翻既有 owner 语义或把既有活引用重定义为时空定位。(FR-004; SC-001)

- **C-07** (framework surface adoption classification): owner 页 MUST 提供框架面采用分类表并覆盖 requirements `### 采用分类判据与面类映射` 的 14 个面类行（每行：面类 / 分类 / 判据 / 义务 MUST/MAY/MUST NOT / 既有 owner 指针），包含判据的固定判定顺序（①活路径 → ②时间冻结 → ③混合载体按字段/行 → ④无显式时间上下文拒绝）与检验问句（文件后续变化后该陈述是否仍陈述旧内容）；分类表 MUST NOT 与 FR-013 矛盾、MUST NOT 要求冻结活引用、MUST NOT 禁止时间敏感面使用上下文绑定形态、MUST NOT 重定义任何既有指针前缀/文法或发明第二套指针文法。(FR-014; SC-005)

- **C-08** (compatibility, migration and non-rewrite): 既有载体与指针文法（`verification.md` `baseline_commit` 与 SC 行、`review.md` `REVIEW_BASE`/`REVIEW_HEAD`、状态脊 `stage_base_commit`/`spine_stage_base_commit`、seal `pinned_commit`、journal `persistent:`/`runtime:` 与封闭 `pointer_kinds`、证据 `findings.json`/`evidenceRefs`、feature 注册表列结构、history/memory 布局、docs `Source:` pointer、pinning `path#Heading`、`path:line`、技能引用、`base..head`）MUST 保持原义与格式；MUST NOT 对既有 spec/docs/features/history/memory/evidence/journal 与 dated 记录做全仓重写或回溯回填；新义务只适用于新建或修改的内容；既有 `base..head` 区间语义与 review/acceptance 归属不变。(FR-015, FR-017; SC-005, SC-006)

- **C-09** (explicit non-goals): owner 页 MUST 明示非目标：不新增第二套存储、注册表、数据库、常驻服务、调度器、队列、缓存、持久索引/账本、运行时平台或第三方依赖；不访问网络、不自动 fetch、不修改 Git 历史、不 push；不新增 `/speckit.*` 命令或技能、不加守护进程、不设新的强制工作流门；不回溯重写既有记录；不改变既有 owner 语义；不接受区间/相对 revision 表达式作为单文件时间组件、不跟随重命名历史、不做 `git blame` 语义、不做语言特定符号解析、不以 mtime/最新 HEAD 作时间定位；不强迫冻结活路径；内容哈希不替代定位。(FR-018; SC-007)

- **C-10** (owner page chapter anchors and required fact groups): owner 页 MUST 按 data-model E-09 的 11 个 H2 章节固定顺序成文（Owner Declaration / Definition and Components / Live Path Reference vs Time-Frozen Reference / Canonical Form, Variants and Escaping / Content Anchors and Content Identity / Time, Object and Repository Semantics / Resolution and Validation Semantics / Adjacent Concept Boundaries / Framework Surface Adoption Classification / Compatibility, Migration and Non-Goals / Declarations and Engine Pointers），各事实面只在该页出现一次；定义、组成、活/冻结区分、边界表、采用表、兼容与非目标、声明事实与引擎指针（[[STR-002]]、[[STR-003]]）均须可从章节锚定位。(FR-002, FR-003, FR-004; SC-001)

- **C-11** (existing-owner immutability and pointer-only additive boundary): 既有 owner 的名称、节锚与语义 MUST 保持不变：pinning 方法论与 `path#Heading` locator、`pin-audit.py` 及 pinning 事实/finding 集；`skill-reference-definitions.md`；`evidence-step.md` / `evidence-contract.md` / `evidence-utils.py` 与 `evidenceRefs` 合同；`journal-format.yaml` / `journal-utils.py` 指针文法与 `pointer_kinds`；`seal-utils.py` `pinned_commit`；`docs/concepts/documentation-model.md` § Source Pointer Grammar；`checklist-methodology.md` § file-line；`feedback-utils.py` / `run-determination.py` / `exec-quant.py` / `feedback-step.md`；SDD 阶段链与状态脊 owner（`stage-prompts.md` / `state-awareness.md` / `loop-state.py`）；observer/journal（096 owner）；本特性仅允许在既有面增补最小 additive 指针句并同步镜像与守卫，MUST NOT 重定义或复述其规则。(FR-020; SC-006, SC-007)

- **C-12** (writing discipline and instructions boundary): 新增规范正文 MUST 遵守 Bilingual Expression、User-Facing Comprehension 与 Closed-Set Claims 纪律（术语双语定义于 owner 页，读者可按路径抵达 owner，闭集主张可判定）；新增 shipped 文本 MUST 客户端中性（不含 `Feature NNN` / `.specify/specs/NNN-` / 具体本仓 spec 路径），且不得引入 confirmation-gate `BLOCKING_RE` 命中或 `.specify/memory` 退役字面量；除非 plan/implement 证据表明必要并同步更新既有字节/节计数守卫，否则 MUST NOT 新增常驻 instructions 节（`.specify/instructions.md` / `templates/instructions-template.md` 保持原样）。(FR-022; SC-009)

- **C-13** (single pointer grammar and no second definition): 其他位置 MUST 只按路径/节锚引用 owner，MUST NOT 复制其闭集、表格或判据；既有指针前缀与文法（`path`、`path#Heading`、`path:line`、`evidenceRefs`、`commit:<sha>`、`runtime:*`、`persistent:*`、`Source:` pointer、技能引用）MUST 保持原样、MUST NOT 被重定义或复制为第二套文法。(FR-002, FR-014, FR-020; SC-001, SC-005)

- **C-14** (docs-sync evaluation and glossary ownership): docs-sync 评估 MUST 按既有 `shared/workflow/docs-step.md` 流程在 implement 收尾执行并记录结论（预期 `无需记录`：框架内部机制已由 owner 页与 framework-map 承载，不改 `docs/` 开发文档；若 implement 证据要求记录，按 docs-step 规则落地并披露）；glossary 词条落点、`origin`/`status` 与指向 owner 的义务按 C-04 执行，不在本阶段写入词汇表。(FR-022; SC-009)

## 可追溯性

| 条款 | FR | SC | 判定 |
|------|----|----|------|
| C-01 | FR-001 | SC-010 | `**Input**` SHA-256 复算 / requirements 未改 diff |
| C-02 | FR-002 | SC-001, SC-009 | owner 页存在/单一定义点/镜像一致断言 |
| C-03 | FR-003 | SC-001, SC-004 | 定义与组成/单组件否定/解析明确性断言 |
| C-04 | FR-002, FR-022 | SC-009 | 术语/glossary 提案与指向 owner 断言 |
| C-05 | FR-013 | SC-005 | 活/冻结夹具判定与两形态断言 |
| C-06 | FR-004 | SC-001 | 相邻概念边界表 13 行与 owner 指针解析断言 |
| C-07 | FR-014 | SC-005 | 采用分类表 14 行/判据顺序/既有文法不变断言 |
| C-08 | FR-015, FR-017 | SC-005, SC-006 | 既有载体格式与无回溯重写断言 |
| C-09 | FR-018 | SC-007 | 非目标/范围闭合检索 |
| C-10 | FR-002, FR-003, FR-004 | SC-001 | owner 11 章节与事实组可定位断言 |
| C-11 | FR-020 | SC-006, SC-007 | 既有 owner 名称/节锚/语义边界断言 |
| C-12 | FR-022 | SC-009 | 写作纪律/客户端中性/无新 instructions 节断言 |
| C-13 | FR-002, FR-014, FR-020 | SC-001, SC-005 | 指针-only 与第二文法/第二定义点扫描 |
| C-14 | FR-022 | SC-009 | docs-sync 评估记录与 glossary 归属断言 |
