# analyze-a1 findings — 134-skill-delegation

- **Package**: analyze-a1 / line `134-skill-delegation` / run `r20261221T070615Z-134a`
- **Read domain (only)**: `.specify/specs/134-skill-delegation/requirements.md` (REQ), `.specify/specs/134-skill-delegation/checklists/requirements.md` (CL1), `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md` (CL2), `.specify/features.md` (IDX, 134 row), `.specify/features/134-skill-delegation.md` (DET); calibration owner files (`analyze-artifacts` SKILL + its two references, fast-fail guideline) used for format/severity only.
- **Write surface**: this file only (`.specify/specs/134-skill-delegation/test-evidence/analyze/a1-findings.md`). No existing file modified; no commit/push/dispatch.
- **Concurrency reading**: `requested=24 / effective=1 / effective_reason=single-unit`
- **Counts**: CRITICAL 0 / HIGH 4 / MEDIUM 12 / LOW 6 / total 22
- **Fast-fail**: 未发现异常（无 ANOMALY: 项；无就地修复）

## Findings

### a1-F001 — 委托原文比较窗口与持久化参照物未钉死（FR-001 / SC-010）
- **id**: a1-F001 · **severity**: HIGH · **category**: underspecification · **propagation_surface**: SC-010 ① → verification gate / 原文逐字符复算
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:18, :234, :384, :203-228`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:18 (CHK001), :20 (CHK003)`
- **statement**: FR-001（`**Input**` 行 MUST 逐字承载派发简报 §1.1 原文）与 SC-010 ①（`**Input**` 行逐字符包含 §1.1 原文）未钉死持久化 canonical 参照物（字符数/指纹/已提交副本）与比较窗口（`User description: "` 前缀、包裹引号、3 处双空格、内嵌引号是否入窗），且两处谓词不一致（逐字承载+不翻译不改写不概括 vs 逐字符包含）；Edge Cases 无逐字义务条目（CHK003 的预设不成立）。
- **evidence**: REQ:18 提取 `User description: "` 与末尾 `"` 之间文本：长度 278、`'  '`×3（offsets 56/150/212）、内嵌 `"`×2（offsets 216/219）；REQ 全文 `278` 出现 0 次，无 hash/committed copy 指向；FR-001(:234) 写「逐字承载…（含原语言、标点、双空格与引号，不翻译、不改写、不概括）」，SC-010(:384) 写「逐字符包含…（含原语言、标点、双空格与引号）」；REQ:205-228 中 `**Input**`/逐字/原文 出现 0 次；CL2:18 记录 brief §1.1 位于 clean-up 后移除的 sanction temp root；SC-010 证据指针 `test-evidence/verbatim-check.txt` 不是 canonical 源文本。
- **recommendation**: 钉住持久化参照（278 字 + 长度/哈希或 committed copy）并定义唯一谓词与窗口（例：引号内文本与已提交原文逐字节相等，前缀/包裹引号显式排除）；SC-010 ① 与 FR-001 统一措辞，补 Edge Case 与复算命令。

### a1-F002 — driver/loop 目标 roster 的单一权威载体冲突（[[STR-001]] vs 最小声明事实）
- **id**: a1-F002 · **severity**: HIGH · **category**: inconsistency · **propagation_surface**: plan → tasks / 实现（owner 文档、声明事实、校验器、守卫）
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:254 (FR-021), :258 (FR-025), :265 (FR-032), :333 (A-12), :452 (Clarification), :455 (Clarification)`; `.specify/features/134-skill-delegation.md:45`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:65 (CHK027)`
- **statement**: 同一 closed set（driver/loop target roster，初值 `sdd-loop-driver`）的单一来源被写成两处互斥的 artifact：FR-021/FR-025/A-08/Clarification:452 指定由 [[STR-001]]（owner 文档）声明；FR-032/A-12/Clarification:455 与 plan 记录指定放入最小声明事实 `shared/declarations/facts/skill-delegation.yaml`，且 Clarification:455 明言「owner 页只留含义与指针」。
- **evidence**: REQ:254/258「driver/loop 目标 roster 由 [[STR-001]] 声明（初值仅 `sdd-loop-driver`…）」；REQ:403 STR-001 值 = `shared/definitions/skill-delegation-definitions.md`；REQ:265/333 把 roster 列入 fact；REQ:455「只承载…driver/loop target roster…owner 页只留含义与指针」；REQ:452 仍重复 STR-001 声明；DET:45 记录 fact `statement` 5 键含 `driver_loop_targets`。
- **recommendation**: 依 FR-002「owner（或其登记的唯一声明事实）」选唯一真源（建议：owner 页写含义/指向 fact，fact 写机器读 roster），改写 FR-021/FR-025/Clarification:452 指向该真源，并在守卫中同步。

### a1-F003 — FR-032 可编辑 owner 清单与 FR-021/A-08/Clarification 落点清单冲突（`superagent-definitions.md` 等）
- **id**: a1-F003 · **severity**: HIGH · **category**: inconsistency · **propagation_surface**: plan → tasks / 实现（改动落点与 scope closure）
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:254 (FR-021), :265 (FR-032), :329 (A-08), :452, :453 (Clarification edit/排除清单)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:47 (CHK018)`
- **statement**: FR-032 将 `superagent-definitions.md`（及 `skill-reference-definitions.md`、`surface-interface-definitions.md`、`stateful-skill-definitions.md`、`agent-definitions.md`、`feedback-step.md`、`artifact-commit-step.md`、`stage-prompts.md` 等）列入「只在边界必需处做最小修订」的既有 owner 集合，与 FR-021/A-08/Clarification:452「`superagent-definitions.md` 不改写、按其指针读」及 Clarification:453 的显式编辑清单/排除项互斥；同一对象存在可编辑 vs 不可改写的冲突条款。
- **evidence**: REQ:265 FR-032 括号内 11 个 owner 名（含 `superagent-definitions.md`）；REQ:254「`superagent-definitions.md` 不改写、按其末尾指向该 owner 的指针读」；REQ:329/452 重复不改写；REQ:453 编辑清单只含 framework-map/subagent-definitions/run-agent/SKILL.md/`.specify/skills.md`/docs/reference/skills/模板/脚手架/create-skills/improve-skills/run-skills/8 技能回填，未含上述 owner；REQ:267 FR-034 与 SC-010 亦限缩范围。
- **recommendation**: FR-032 拆分「指针引用（只读）owner」与「可编辑 owner」两张清单，逐项对齐 Clarification:453；显式标 `superagent-definitions.md` 只读不改写。

### a1-F004 — SC-010 包含性声明不可机械复算（可变 plan 指涉、未提交变更盲区、脏文件无基线）
- **id**: a1-F004 · **severity**: HIGH · **category**: underspecification · **propagation_surface**: SC-010 → verification gate / scope-closure 复算
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:384 (SC-010), :70`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:90 (CHK040)`
- **statement**: SC-010 声称五要件包含性声明，但：(1) 允许差异集引用可变小节 `plan.md § Expected Artifact Set` 且无快照/摘要；(2) 比较单元 `git diff --name-only base..HEAD` 看不到已跟踪文件的工作树（staged/unstaged）变更；(3) 不变量「未提交/还原既有脏文件」没有既有脏文件基线清册；(4)「本阶段注册载体」的「本阶段」未界定（5 个阶段均有记录）。允许集与失败条件不可机械派生。
- **evidence**: REQ:384 SC-010 ② 原文「允许差异集 = `plan.md` § Expected Artifact Set 的具名成员 ∪ … ∪ 本阶段注册载体…」；base=`8dd79206e5d987b89496f2b2e22330daf2b7f5a6`（REQ:384）；比较命令 `git diff --name-only 8dd79206e5d987b89496f2b2e22330daf2b7f5a6..HEAD ∪ git ls-files --others --exclude-standard`（对 base..HEAD 之外的 tracked 工作树改动不可见）；不变量含「未提交/还原既有脏文件」但未给 dirty manifest；REQ:92-96(CL2) 与 DET:92-96 记录 5 个阶段各有独立 stage_base；CL2:90 CHK040 同指此三点。
- **recommendation**: 以摘要/committed snapshot 固定允许差异集（或在 REQ 显式枚举路径）；比较命令纳入工作树（如 `git diff --name-only <base>` + untracked）；冻结开工时 dirty-file 基线清单与远端无 push 检查；用显式阶段枚举取代「本阶段」。

### a1-F005 — SC-010 遗漏「不依赖未落地 delegation-reuse carrier」不变量（Clarification:447 声称已加）
- **id**: a1-F005 · **severity**: MEDIUM · **category**: inconsistency · **propagation_surface**: SC-010 → verification gate
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:447 (Clarification), :384 (SC-010), :265 (FR-032), :267 (FR-034), :381 (SC-007)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:24 (CHK004)`
- **statement**: Clarification:447 明言「FR-032/FR-034/SC-007/SC-010 增加『不修改 131 owner 文档、不依赖未落地载体』的显式约束」，但 SC-010 不变量只写「未修改 131 owner 文档…」，缺少「不依赖/不引用未落地 `delegation-reuse carrier`」这一半；FR-032、FR-034、SC-007 均含两者。
- **evidence**: REQ:447 原文见上；REQ:384 SC-010 中字符串 `delegation-reuse` 出现 0 次、`未落地` 出现 0 次，仅含「未修改 131 owner 文档 `shared/definitions/pre-action-structure-review-definitions.md`」；REQ:265 FR-032、REQ:267 FR-034、REQ:381 SC-007 均同时含 131 不改与未落地 carrier 不得当既有事实；CL2:24 CHK004 提问同一自洽性。
- **recommendation**: 在 SC-010 ② 不变量补充「未引用/未依赖未落地 delegation-reuse carrier（131 owner 文档未改）」并同步证据指针/复算扫描项。

### a1-F006 — Q-02 处置未闭合：requirements 仍 `deferred`，plan 已记录裁定，checklist 仍记 deferred
- **id**: a1-F006 · **severity**: MEDIUM · **category**: inconsistency · **propagation_surface**: none（cap MEDIUM；无下游制品继承未决前提）
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:424 (Q-02)`; `.specify/features/134-skill-delegation.md:44-45, :94`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:6, :27 (CHK007), :95`
- **statement**: Q-02 在 requirements Open Questions 仍为 `deferred`（owner `/speckit.plan`）；同域 feature detail 记录 plan 阶段已裁定 Q-02（新单用途只读检查器 + `--action check/--repo/--format`、退出码 0/1/2 + 最小声明事实）；CL2 既引用 plan 产物又把 Q-02 计为 deferred/待 plan authoring，Open Questions 处置在需求制品侧未闭合。
- **evidence**: REQ:424 `**Disposition**: deferred — owner: /speckit.plan`；DET:44「**Q-02 已裁定**：… `scripts/python/skill-delegation-check.py` … `--action check [--repo <root>] [--format text|json]` … 退出码 0/1/2 … C-36…C-38」、DET:45 fact 5 键、DET:94 Status Tracking plan 行「Q-02 裁定」；CL2:6「Q-02 `deferred`」、CL2:27 CHK007「which details stay in plan authoring」、CL2:95 同列 deferred。
- **recommendation**: 将 Q-02 disposition 标为 `resolved` 并指针指向 plan 裁定/C-36…C-38（或记录 dated closure 注记），同步 CL2 Open Questions 读数；保留原 clarify 记录可加日期限定。

### a1-F007 — SC-004 审计 census 范围窄写为「A-11 的 8 个既有技能」，与 FR-025/Clarification 的 61 技能口径不一致
- **id**: a1-F007 · **severity**: MEDIUM · **category**: ambiguity · **propagation_surface**: SC-004 → 验收夹具 / 审计 census
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:378 (SC-004), :258 (FR-025), :454 (Clarification), :64`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:72 (CHK031)`
- **statement**: SC-004 写「A-11 的 8 个既有技能回填后未声明审计 error 数为 0」，可读成只对 8 个技能作 census；FR-025 要求「合法技能（含 A-11 回填后全部既有技能）」error 0，Clarification:454 明言「61 个既有技能」，REQ:64 实测 18 external + 43 internal = 61；SC-004 未明示 census 覆盖两层与 61 个技能。
- **evidence**: REQ:378 SC-004 引文；REQ:258 FR-025 引文；REQ:454 引文；REQ:64 计数 18+43=61；CL2:72 CHK031 问 census scope explicit（all 61 skills across both layers）。
- **recommendation**: 将 SC-004 改写为「external/internal 两层全部 61 个既有技能（含 A-11 的 8 个回填）未声明审计 error 数为 0」或直接引用 FR-025 的「全部既有技能」。

### a1-F008 — FR-011 必需输入字段集开放（「至少包含」 vs 缺任一必需字段阻断）及快速失败重复列举
- **id**: a1-F008 · **severity**: MEDIUM · **category**: ambiguity · **propagation_surface**: SC-003 → 验收夹具 / plan 契约
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:244 (FR-011), :128 (US3-AS1), :377 (SC-003)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:37 (CHK011)`
- **statement**: FR-011 用「至少包含」列举载荷字段，同时用「任一必需字段缺失即阻断派发」要求固定必需集，却未标明哪些字段属必需、哪些可选；并把快速失败重复列举（「快速失败条款与四注入（快速失败、并发义务、报告义务、再锚定锚摘要）」），导致 SC-003 的「所列必需语义字段…缺任一必需字段」无法机械判定。
- **evidence**: REQ:244 全文见上（含「至少包含」与上述括号）；REQ:128 US3 场景 1「任一必需字段缺失即阻断派发，且不存在第二套载荷 schema」；REQ:377 SC-003「隔离形态输入载荷含 FR-011 所列必需语义字段…缺任一必需字段阻断派发」；CL2:37 CHK011。
- **recommendation**: 输出关闭的必需字段清单（逐项标必需/可选，规定额外字段是否允许而不构成第二 schema），删除重复的快速失败列举或改指四注入之一。

### a1-F009 — FR-013 回传必需项缺值域/解析规则（返回者身份、`harness=<解析路径>`/`absent`、记录位置）
- **id**: a1-F009 · **severity**: MEDIUM · **category**: underspecification · **propagation_surface**: SC-003 → 验收夹具
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:246 (FR-013), :129 (US3-AS2), :377 (SC-003), :260 (FR-027)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:38 (CHK012)`
- **statement**: FR-013 的必需回传项「返回者身份」无格式/值域且未链接 FR-027 的 `skill:<name>` / `/speckit.<cmd>` / `custom:<owner>/<name>` 身份集；`harness=<解析路径>` 的解析算法/owner 与 `harness=absent` 含义未定义；各必需项记录位置未指明；SC-003 缺项夹具与「缺项判不完整」不可稳定判定。
- **evidence**: REQ:246 原文（「返回者身份；隔离形态另 MUST 携带 `harness=<解析路径>`（或 `harness=absent`）回执…」）；REQ:260 FR-027 给出三种身份形态但 FR-013 未引用；REQ 中 `harness=<解析路径>` 仅见 :246，无解析定义；REQ:129/377；CL2:38 CHK012。
- **recommendation**: 为每个回传项定义值域/格式/载体（返回者身份复用 FR-027 形态；指名 harness 路径解析 owner 与 `absent` 语义），并把字面量纳入 Shared Strings 或 owner 指针。

### a1-F010 — 内联理由与已触发委派的记录语义不闭合（多理由优先级未定、无具名载体字段）
- **id**: a1-F010 · **severity**: MEDIUM · **category**: ambiguity · **propagation_surface**: SC-002 → 验收夹具 / 调用者回传记录
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:239 (FR-006), :241 (FR-008), :242 (FR-009), :246 (FR-013), :257 (FR-024), :376 (SC-002)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:32 (CHK009), :53 (CHK021)`
- **statement**: FR-009「仅以封闭理由集之一的具名理由成立并记录于调用者结果」未规定多个封闭理由同时成立时只记一个还是可记多个及选择优先级；FR-006/FR-009/FR-024 要求把形态/理由码/已触发委派记录在「调用者结果/报告/传回载体」，但 FR-013 的必需回传项没有任何具名 form/reason/delegation-record 字段，SC-002 的「记录理由码」无可断言载体。
- **evidence**: REQ:242 FR-009；REQ:239 FR-006「在调用者结果/回传中记录所选的形态取值」；REQ:257 FR-024「（目标、形态、理由码或条件依据）MUST 记录在调用者既有的结果/报告/回传载体中」；REQ:246 FR-013 必需项列表不含形态/理由字段；REQ:376 SC-002；CL2:32/53。
- **recommendation**: 钉死多理由规则（单主理由 + 优先级，或允许并列且有格式）并在 FR-013/FR-024 指名承载字段（或对既有载体节锚引用）。

### a1-F011 — `inline-session` 委派是否计入「委派边」（深度/循环）未定义
- **id**: a1-F011 · **severity**: MEDIUM · **category**: ambiguity · **propagation_surface**: SC-005 → 验收夹具 / plan 契约
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:238 (FR-005), :249 (FR-016), :250 (FR-017), :251 (FR-018), :285-296 (matrix), :379 (SC-005)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:44 (CHK015)`
- **statement**: 「委派边」在深度/循环计数中对两形态的适用性未定义：FR-005 说 `inline-session` 不形成派发边但保留链身份，FR-016 说「每次委派」深度 +1（链根=0），FR-018 上限为「最多 2 条委派边」，FR-017 禁止回到祖先/活动技能；矩阵写内联「会话内链受深度/循环与写域约束」，混合链（inline/isolated）的 depth/cycle 判定不唯一。
- **evidence**: REQ:238「`inline-session` 形态不形成派发边（无独立 Execution 与角色边），但 MUST 携带用于后处理归属的链身份」；REQ:249「深度位置（链根执行=0，每层 +1）」；REQ:251「自链根执行（depth 0）起最多 2 条委派边」；REQ:296 矩阵内联「会话内链受深度/循环与写域约束」；REQ:379 SC-005；CL2:44 CHK015。
- **recommendation**: 明确定义「委派边」是否含 `inline-session`（建议任何 skill→skill 委派调用步骤均计 +1，否则显式给 inline 单独 depth 上限）并统一 FR-005/016/017/018/SC-005/matrix。

### a1-F012 — `## Delegation Declaration` 文法边界缺口（重复 H2 节无 finding/行为、注释定义、malformed vs 空条件优先级、`/name` 语境未入 FR-023）
- **id**: a1-F012 · **severity**: MEDIUM · **category**: ambiguity · **propagation_surface**: SC-004 → 校验器行为 / 验收夹具
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:256 (FR-023), :258 (FR-025), :378 (SC-004), :449 (Clarification), :455 (Clarification)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:51 (CHK019), :52 (CHK020)`
- **statement**: FR-023 规定「至多一个 H2 节」但 FR-025 的 7 个 finding 码无重复节码、也未定义出现多个 `## Delegation Declaration` 节时的判定/审计行为；「仅含空行/HTML 注释」未界定注释语法与跨行范围；同一畸形行可能同时命中 [[STR-015]]（不合规行）与 [[STR-014]]（空条件）而无优先级；另 Clarification:455 钉死的声明语境 invocation 与「`/name` 不强行转 command-surface」规则未落入 FR-023。
- **evidence**: REQ:256；REQ:258 finding 集（STR-007/009/011..015）无 duplicate-section 码；REQ:449 同；REQ:455 归一化规则（「声明语境为 invocation；`/name` 不强行转 command-surface」）；REQ:378 SC-004「至多一节」；REQ:250-258 无 malformed 优先级；CL2:51/52。
- **recommendation**: 为重复 H2 节指定 finding 码或拒绝/取首节行为；定义 comment 词法与 malformed-shape 优先于空条件（或反向）；把 invocation 语境与 `/name` 归一化规则写入 FR-023。

### a1-F013 — 相邻概念边界表 11 行 vs 记录类区分缺行（FR-031 / 记录类 12 行契约）
- **id**: a1-F013 · **severity**: MEDIUM · **category**: coverage-gap · **propagation_surface**: plan C-03 → tasks / 实现（boundary table 行集）
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:237 (FR-004), :269-283 (11 行表), :264 (FR-031), :375 (SC-001)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:31 (CHK008), :95`
- **statement**: FR-004 展开边界表仅 11 个数据行（9 个「否」+2 个「是」），未纳入 131 结构评估读数记录与逐单元 Wrap-up 记账记录分属不同记录类的边界（FR-031 已声明该区分）；CL2:31/:95 记录 plan C-03 要求该表为 12 行（cross-domain: plan contracts C-03，未直接读取），FR-004「至少以下」未闭合行集，SC-001 也只列 9 个边界行。
- **evidence**: REQ:273-283 表体 11 行；REQ:264 FR-031「pre-action 结构审视读数记录…与逐单元 Wrap-up 记账记录分属不同记录类…MUST NOT 写第二份结构评估读数记录」；REQ:237「至少以下」；REQ:375 SC-001 列举 9 个概念边界行；CL2:31/95「requirements 边界表 11 行（plan C03 要求 12 行）」。
- **recommendation**: 在 FR-004 表中补第 12 行（或显式声明该边界由 FR-031 承载、不在 FR-004 表内）并与 plan C-03 对齐。

### a1-F014 — 技能指南指针只点名运行时 `.specify/skills.md`，未点名框架源 `templates/skills.md`
- **id**: a1-F014 · **severity**: MEDIUM · **category**: coverage-gap · **propagation_surface**: plan → 实现（双身份源/镜像）
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:259 (FR-026), :265 (FR-032), :383 (SC-009), :381 (SC-007)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:71 (CHK030)`
- **statement**: FR-026 要求 `.specify/skills.md` 与 `docs/reference/skills/` 以指针登记声明面，FR-032 泛称 `skills.md`；未点名框架源 `templates/skills.md`（与 `.specify/skills.md` 双写/镜像关系，cross-domain: `templates/skills.md`，据 CL2:71 记录）；而 SC-007 要求「镜像未手改」、SC-009 要求双身份字节一致，只改运行时副本将违反镜像纪律。
- **evidence**: REQ:259「`.specify/skills.md` 与 `docs/reference/skills/` 以指针登记本声明面」；REQ:265 owner 列表「…`skills.md` 及参考文档…」；REQ:381 SC-007「镜像未手改且 `sync-mirrors.py --check` 零漂移」；REQ:383 SC-009「…被修订的既有 owner 两树一致」；CL2:71 CHK030 记录 `templates/skills.md` 为 framework-source counterpart。
- **recommendation**: 在 FR-026/FR-032 同时点名 `templates/skills.md` 与 `.specify/skills.md`（或声明源→镜像生成路径，不手改镜像）。

### a1-F015 — 「合格单元」未定义或无 owner 指针
- **id**: a1-F015 · **severity**: MEDIUM · **category**: underspecification · **propagation_surface**: SC-006 → 验收夹具
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:260 (FR-027), :380 (SC-006), :171 (US6), :336 (A-15), :451 (Clarification)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:76 (CHK032)`
- **statement**: FR-027/SC-006 以「每个运行时可达的合格单元」为记账义务主体，但 requirements 未定义「合格单元」构成条件，也未把该定义指向 owner 节锚（FR-027 仅把 `feedback-step.md` § Nesting rule 与 review 四单元先例列为复用来源）。
- **evidence**: REQ:260「委派链中每个运行时可达的合格单元…」；REQ:380「链上每个运行时可达合格单元…」；REQ:171/336/451 使用同词；REQ 中无「合格单元」定义句或指向定义的小节锚；CL2:76 CHK032。
- **recommendation**: 定义「合格单元」（如运行时实际执行并到达 wrap-up 的载体）或加 `feedback-step.md` § Nesting rule 节锚指针，统一 FR-027/SC-006/US6/A-15 用词。

### a1-F016 — FR-030「按同一规则具权的调用者」与补跑指针位置未定义
- **id**: a1-F016 · **severity**: MEDIUM · **category**: ambiguity · **propagation_surface**: SC-006 → 验收夹具 / plan
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:263 (FR-030), :380 (SC-006)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:78 (CHK034)`
- **statement**: FR-030 允许「既有 owner（驱动者 U4 或按同一规则具权的调用者）」在放行/消费前补跑三步并「写入指针」，但「按同一规则具权」无定义或 owner 指针，「指针」存放位置/格式/字段未定义；SC-006 重复同一表述，WRAPUP-DEFERRED 后谁补跑、在哪留痕不可判定。
- **evidence**: REQ:263「既有 owner（驱动者 U4 或按同一规则具权的调用者）MUST 在放行/消费前补跑三步并写入指针」；REQ:380 SC-006「…并由既有 owner 放行前补跑」；REQ 中「具权」仅见 :263，无规则/节锚；`WRAPUP-DEFERRED: <原因>` 位置见 :263（最后一行）但 backfill 指针位置缺失；CL2:78 CHK034。
- **recommendation**: 以 owner 节锚指名「具权调用者」判定规则，并定义 backfill 指针的载体/格式/落点（或指向 stage-prompts 既有规则）。

### a1-F017 — 未声明审计扫描面与检查器非功能义务未在需求层载明（plan T-003 已裁 SM-only）
- **id**: a1-F017 · **severity**: LOW · **category**: underspecification · **propagation_surface**: plan → 实现（校验器扫描面/契约）
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:258 (FR-025), :378 (SC-004)`; `.specify/features/134-skill-delegation.md:47`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:57 (CHK022), :59 (CHK024)`
- **statement**: FR-025/SC-004 未声明未声明审计的扫描面（仅 `SKILL.md` 正文 vs 含 `references/**/*.md`），也未载明仅标准库/无网络/重复输出逐字节一致等检查器义务；DET:47 记录 plan T-003 已裁定审计扫描面不含 references（references-inclusive 9 条噪声/候选），但需求文本未载明，单凭需求的符合性检查器可能审计 references。
- **evidence**: REQ:258 排除项 (a)-(g) 无 reference 文件；REQ:378 SC-004 不误报列表无 references；DET:47「T-003 审计扫描面不含 references（实测 references-inclusive 9 条噪声/候选；`test-evidence/m04-audit-probe.txt`）」；CL2:57/59。
- **recommendation**: 在 FR-025/SC-004 写死扫描面（`SKILL.md` body only，references 排除）与非功能义务，或加显式指针到 plan 契约并同步测试。

### a1-F018 — FR-028 `--feature-id` 条件与 Clarification 不一致、`已登记` 无指涉、重复子句
- **id**: a1-F018 · **severity**: LOW · **category**: inconsistency · **propagation_surface**: 调用方记账参数（feedback / run-determination）
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:261 (FR-028), :451 (Clarification), :180 (US6-AS2)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:77 (CHK033)`
- **statement**: FR-028 写「存在特性上下文时…并在已登记时传 `--feature-id <ID>`」，Clarification:451 与 US6 场景 2 写「有特性上下文时传 `--feature`/`--feature-id`」，触发条件不一致且「已登记」无指涉；FR-028 内同一重复键约束（「同一技能在一次 run 内被多次委派时该键至多一条…」）重复出现两次。
- **evidence**: REQ:261 逐字包含「并在已登记时传 `--feature-id <ID>`」，且句末再次出现「同一技能在一次 run 内被多次委派时该键至多一条记录」（前文已有「…至多一条条目」）；REQ:451「有特性上下文时传 `--feature`/`--feature-id`」；REQ:180「有特性上下文时每条记录携带 `--feature` 与 `--feature-id`」；CL2:77。
- **recommendation**: 统一条件（建议：有特性上下文时传 `--feature`，feature 在 `.specify/features.md` 已登记时同传 `--feature-id`），定义「已登记」指涉，删除重复子句。

### a1-F019 — 最小声明事实 5 statement keys vs FR-032 三类枚举
- **id**: a1-F019 · **severity**: LOW · **category**: inconsistency · **propagation_surface**: plan → 实现（fact schema / 校验器）
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:265 (FR-032), :258 (FR-025), :455 (Clarification)`; `.specify/features/134-skill-delegation.md:45`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:64 (CHK026)`
- **statement**: FR-032 把最小声明事实的机器读封闭值域枚举为三类（校验器 finding 码、声明行文法 token、driver/loop roster），而 DET:45 记录 plan 的 fact `statement` 为 5 键，新增 `execution_context_verbs` 与 `audit_exclusion_markers`；FR-032 未把 FR-025 的 plan 词表委派/排除项作为这二键的授权来源，按 FR-032 字面形成闭集缺口。
- **evidence**: REQ:265 括号内 3 类；DET:45「`statement` 5 键：`finding_labels` / `declaration_grammar` / `driver_loop_targets` / `execution_context_verbs` / `audit_exclusion_markers`」；REQ:258 FR-025 将「静态执行引用识别器的闭合指令词表」归 plan 并给 (a)-(g) 排除项；REQ:455 同列 fact 值域；CL2:64 CHK026。
- **recommendation**: 在 FR-032 注明 fact 值域含 FR-025 授权的指令词表/排除标记键（或引用 FR-025 节锚/plan 契约），消除 3 类 vs 5 键的闭集读数冲突。

### a1-F020 — 需求正文直接复制 Shared Strings 闭集字面量，违反 Citation convention
- **id**: a1-F020 · **severity**: LOW · **category**: duplication · **propagation_surface**: none（文本层冗余，无下游制品继承）
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:419`（Citation convention）及正文行 `:30, :36, :53, :96, :103, :137, :145, :208, :238, :241, :242, :254, :256, :258, :259, :275, :276, :327, :329, :376, :378, :433, :449, :450, :452`
- **statement**: Citation convention（:419）规定引用 Shared Strings 字面量写 `[[STR-NNN]]`、不再复制原文，但 REQ 正文（Shared Strings 表外）仍大量复制闭集字面量，部分行无 `[[STR-NNN]]` 伴随，形成第二定义点与漂移风险。
- **evidence**: 表外字面量计数：`isolated-subagent` 13（行 30,36,53,96,103,238,254,259,275,329,450,452；仅 :450 同行带 token），`inline-session` 7（53,103,238,242,276,450），`no-isolated-carrier` 5（241,242,325,376,450），`## Delegation Declaration` 12（137,145,208,254,256,258,259,327,378,433,449），`malformed-delegation-declaration` 1（256）；例：FR-005(:238)、FR-021(:254)、FR-026(:259)、边界表(:275-276) 为纯字面量。
- **recommendation**: 将正文闭集字面量改为 `[[STR-NNN]]` 引用（或修订 convention 明确允许说明性副本并加守卫防漂移）。

### a1-F021 — Shared Strings `Consumed by` 列遗漏 9 处实际引用
- **id**: a1-F021 · **severity**: LOW · **category**: inconsistency · **propagation_surface**: none
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:401-417`（表头/行 :401, :403, :404, :405, :406-408, :409）
- **statement**: Shared Strings 表 `Consumed by` 列不是完整消费清单：与 REQ 内 FR/SC 实际 `[[STR-NNN]]` 引用比对有 9 处遗漏，影响「单一引用点」可追溯性。
- **evidence**: STR-001(:403 列 FR-002,FR-032) 漏 FR-021(:254), FR-025(:258), SC-001(:375), SC-007(:381)；STR-002(:404 列 FR-006,FR-007) 漏 FR-008(:241), SC-002(:376)；STR-003(:405 列 FR-006,FR-009) 漏 FR-008(:241), SC-002(:376)；STR-004/005/006(:406-408 列 FR-009) 均漏 SC-002(:376)；STR-007(:409 列 FR-017,FR-025,SC-005) 漏 SC-004(:378)；全量复算：REQ/CL1/CL2/DET 中 15 个 STR 引用均可解析（0 unresolved）。
- **recommendation**: 由 `[[STR-NNN]]` 出现位置机械重生成 `Consumed by` 列，或把该列声明为示例性非穷尽。

### a1-F022 — 静态/运行时 finding 码边界未声明（[[STR-007]] 双角色、静态 >2 边链无码）
- **id**: a1-F022 · **severity**: LOW · **category**: ambiguity · **propagation_surface**: SC-004/SC-005 → 校验器输出语义
- **artifact**: `.specify/specs/134-skill-delegation/requirements.md:250 (FR-017), :251 (FR-018), :258 (FR-025), :378 (SC-004), :379 (SC-005)`; `.specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:45 (CHK016), :58 (CHK023)`
- **statement**: FR-025 的 finding 集包含 [[STR-007]]（含静态声明环）但不含 [[STR-008]]（FR-018 定义的运行时深度拒绝理由）；需求未声明静态声明链超过 2 条委派边时校验器是否报 finding/用何码，也未声明同一码可作静态 finding 与运行时拒绝理由的双重角色。
- **evidence**: REQ:258 finding 集（STR-011..015、STR-007、STR-009）；REQ:251「超过上限的委派 MUST 被拒绝并具名理由 [[STR-008]]」；REQ:378 SC-004 码集无 STR-008；REQ:379 SC-005；CL2:45/58。
- **recommendation**: 明确静态深度违纪的 finding 策略（无码/新增码/按 STR-008 报）与 STR-007 双角色，并同步 SC-004/SC-005 与校验器契约。

## Coverage / Verification Summary

- **Mechanical checks (recomputable on read domain)**: REQ 34 FR（FR-001…FR-034，连续，全部含 MUST）、10 SC（SC-001…SC-010；Path final 6 / supporting 4）、15 STR（STR-001…STR-015）、16 A、6 RS、6 EP、4 Q、7 US、28 验收场景、24 Edge Cases、11 行边界表、8 行等价/差异矩阵、8 条显式排除、8 条 Key Entities、11 条 Clarifications（:446-456）；REQ 无 `TODO`/`TKTK`/`???`；REQ 内 `C-NN` token 数 = 0。全部 `[[STR-NNN]]` 在 REQ/CL1/CL2/DET 可解析；全部 34 FR 被至少一个 SC「承载」列出；10 SC 均有 Measurement Source；25 FR 被 RS 引用 + 9 FR 在不占 RS 行清单 = 34（EP-006 未被 RS 行引用，属 standing premise，非缺口判定）。
- **Checklists self-consistency**: CL2 40 条 CHK001…CHK040 连续、0 勾选、40/40 带追溯锚、40/40 带维度标签、引用 FR 34/34 + SC 10/10；CHK 条目内 44 个不重复 `Cnn` 契约引用（与 :97 声明一致）；`[Gap]` 标记 0 条 ⇒ unchecked+unraised+undispositioned=0（H 门满足）；CL2 结构读数（464 行 / 44 definition rows / 15 shared strings、104 行 / 40 items、Total Features 127）与域内文件一致（464 = `split('\n')` 长度；`wc -l`=463 因末尾换行）。Reader 声明在 REQ:16-17、CL2:8-9、DET:10-11 均在前 40 非空行内；CL1 为 requirements 阶段历史 checklist，无 Readers/Reading scenario（未提升为 finding，CL2:14 声明其原样保留）。
- **Feature linkage**: IDX `Total Features`=127 且数据行=127；134 行 Status=Planned、Details/ Spec Path 与 DET、REQ 一致；DET Status=Planned，Status Tracking requirements Draft → clarify Draft → plan Planned → tasks Planned → checklist Planned；REQ `**Status**: Draft` 由 :6-9 HTML 注记声明为非生命周期作者标注，REQ:42 为 clarify 时段记录；IDX:6 Last Updated、IDX:143、DET:8/:96 均含 134 checklist 落账；Related Feature 12 候选与 A-03/Q-01/Clarification:446 一致；未发现特性链接漂移（其它注册行 cross-domain 未读）。
- **Clarifications 11 条**: 已逐条对照 FR/SC/Assumptions/Edge Cases/Open Questions/Shared Strings；Q-01/Q-03/Q-04 与 Q/A/SC/Edge Cases 对齐；不一致点已入 F002/F005/F006/F007/F018/F019/F020/F022。Open Questions：Q-01/Q-03/Q-04 `resolved`；Q-02 未闭合见 F006。
- **Constitution**: `.specify/constitution.md` 不在读域内，未作为判定依据；域内引用的宪章原则/指针未见内部文字冲突（无 constitution-conflict finding）。
- **Checklist open items mapping (high-signal)**: CHK001/003→F001；CHK004→F005；CHK007→F002/F005/F006/F007/F018/F019/F022；CHK008→F013；CHK009/021→F010；CHK011→F008；CHK012→F009；CHK015→F011；CHK016/023→F022；CHK018→F003；CHK019/020→F012；CHK022/024→F017；CHK026→F019；CHK027→F002；CHK030→F014；CHK031→F007；CHK032→F015；CHK033→F018；CHK034→F016；CHK040→F001/F004。
- **Fast-fail / discipline reading**: 只读分析；本文件是唯一写入；既有文件零改动；未提交、未 push、未派发、未创建/切换分支；`未发现异常`；无就地修复。
