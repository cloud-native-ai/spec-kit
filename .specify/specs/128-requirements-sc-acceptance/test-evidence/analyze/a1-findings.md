# analyze-a1 findings — Feature 128-requirements-sc-acceptance

- line: `128-requirements-sc-acceptance` / run: `r20261216T075252Z-128a` / package: `analyze-a1` / round: analyze round 1
- read domain (read-only): `.specify/specs/128-requirements-sc-acceptance/requirements.md` (365 行, 下称 Req); `.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md` (下称 CL); `.specify/specs/128-requirements-sc-acceptance/checklists/requirements-quality-2026-12-16.md` (下称 QCL); `.specify/features.md` (下称 FI); `.specify/features/128-requirements-sc-acceptance.md` (下称 FD)
- caliber owner: `.specify/skills/internal/analyze-artifacts/{SKILL.md,references/detection-and-severity.md,references/validation-and-report.md}`; 其中按指针引用的 owner 规则页（closed-set-claims / one-source-of-truth / feature-integration）仅作方法论依据，不作为 finding 证据。
- 域外材料（plan.md / tasks.md / contracts / 其他 spec / 派发简报）一律标 `cross-domain`，仅作背景提及，不作判定依据。
- write surface: 仅本文件。

## Findings

### a1-F001
- id: a1-F001
- severity: HIGH
- category: inconsistency
- artifact: Req L215 (FR-018) vs Req L204 (FR-007) / L206 (FR-009) / L216 (FR-019)；QCL L62 (CHK028)
- statement: FR-018 以全称量词要求「所有改动 MUST 落 framework source（`templates/`、`shared/`、`skills/`、`scripts/`、`src/` 如需）」并「经既有投影机制 `scripts/python/sync-mirrors.py` 同步到 `.specify/` 镜像（逐字节一致，不手改镜像）」，但 FR-009 要求编辑 `docs/reference/commands/requirements.md`（不在所列举目录），FR-007/FR-019 要求新增与同趟重钉 `tests/contract/**`（不在所列举目录、非 mirror-paired 面）。字面读法下同一对象（本特性变更集）得到互斥判据，且 FR-018 未声明仅限 mirror-paired 面的作用域例外。
- evidence: Req L215 原文「所有改动 MUST 落 framework source（`templates/`、`shared/`、`skills/`、`scripts/`、`src/` 如需），并经既有投影机制 `scripts/python/sync-mirrors.py` 同步到 `.specify/` 镜像（逐字节一致，不手改镜像）」；Req L206 必改面含 `docs/reference/commands/requirements.md`；Req L216 必改面含 `tests/contract/test_expected_artifact_set_contract.py` 等；`grep -n '所有改动 MUST 落 framework source' requirements.md` → 215。QCL CHK028 (L62) 记录同一悬问。
- propagation_surface: `plan.md`（Expected Artifact Set / Mirror Obligations）→ `tasks.md` → 实现与契约测试（SC-005 判据、SC-007 允许集）

### a1-F002
- id: a1-F002
- severity: HIGH
- category: inconsistency
- artifact: Req L219 (FR-022)、L291 (SC-009) vs Req L206 (FR-009)、L203 (FR-006)；QCL L36 (CHK014)
- statement: FR-022 规定「既有 owner 正文（除指定新增节/指针加法）…… MUST NOT 改写」，SC-009 复述为「既有 owner 页既有正文零改写（除指定新增节与指针加法）」；但 FR-009 明确要求把 `shared/guidelines/requirements-guidelines.md` 的既有 checklist 三条（lines 22 / 33 / 44）与 Quick Rules / Success Criteria Guidelines 等既有句「改为类作用域措辞或指向 owner 例外节的指针」。将既有句改写为「类作用域措辞」不属于括号豁免的「新增节/指针加法」，同一对象（owner 页既有行）得到相反判据。
- evidence: Req L206「MUST 改为类作用域措辞或指向 owner 例外节的指针（pointer-not-copy）」；Req L219「既有 spec 目录、既有 owner 正文（除指定新增节/指针加法）与仓内既有脏文件 MUST NOT 改写」；Req L291「既有 owner 页既有正文零改写（除指定新增节与指针加法）」。QCL CHK014 (L36) 记录同一冲突。
- propagation_surface: `plan.md` 编辑面 → `tasks.md` → 实现（`requirements-guidelines.md` 既有行修改）与 SC-009 验收判据/测试

### a1-F003
- id: a1-F003
- severity: HIGH
- category: underspecification
- artifact: Req L217 (FR-020)、L290 (SC-008)、L303 (SC-008 Source)、L215/L287 (FR-018/SC-005) vs L289 (SC-007)、L364 (Clarifications)
- statement: 承载 SC-008 / SC-005 的包含性声明——「`scan-confirmation-gates.py` 相对基线零新增 blocking 违规」（FR-020/SC-008）与「`sync-mirrors.py --check` 无新增漂移」（FR-018/SC-005）——未在条款或 `### Measurement Sources & Collection Methods` 中点名基线参照物（取得方式/提交号/状态）与比较单元；SC-007 的五要件框架只承载 FR-016、FR-022（L289），不覆盖 FR-018/FR-020；唯一读数「基线 30 条 blocking 门 / 0 违规」只出现在 Clarifications 问答叙述（L364，dated record），未绑定基线状态或来源，无法独立复算「零新增」。
- evidence: Req L217「新增/修改文本 MUST 使 `scripts/python/scan-confirmation-gates.py` 相对基线零新增 blocking 违规」；Req L290「新增/修改文本使 `scan-confirmation-gates.py` 相对基线零新增违规」；Req L303「`scan-confirmation-gates.py` 相对基线读数」；Req L289「承载：FR-016、FR-022」；Req L364「`scan-confirmation-gates.py` 基线 30 条 blocking 门 / 0 违规不变」。grep 全文件，基线提交号只出现在 L219/L289（均只绑定变更集包含性）。
- propagation_surface: SC-008 / SC-005 验收判据（裁决门）→ `plan.md` / `tasks.md` → 实现证据与 tests

### a1-F004
- id: a1-F004
- severity: MEDIUM
- category: inconsistency
- artifact: Req L207 (FR-010) vs Req L272 (EP-007)、L297 (SC-002 Source)、L362 (Clarifications)
- statement: 同一引擎的调用形态写了两种：FR-010 写 `flow-class-check.py --lookup`，EP-007 / SC-002 Source / Clarifications 均写 `flow-class-check.py --action lookup`。两种旗标形态未对账；按 FR-010 字面撰写测试/实现可能调用不存在的 `--lookup`。
- evidence: `grep -n 'flow-class-check.py' requirements.md` → L64/L205/L207(`--lookup`)/L254/L272(`--action lookup`)/L297/L336/L362；对照 L207 与 L272、L297、L362 逐字。
- propagation_surface: `plan.md` → `tasks.md` → 测试/实现（类别解析调用点）与 SC-002 证据

### a1-F005
- id: a1-F005
- severity: MEDIUM
- category: inconsistency
- artifact: Req L203 (FR-006)、L214 (FR-017)、L291 (SC-009)；QCL L36 (CHK014)、L73 (CHK033)
- statement: 同一对象「消费面正文（模板/技能/清单/文档）」的允许粒度三写：FR-006 允许「以指针或简短摘要引用 owner，MUST NOT 复制别处规则正文」；FR-017 要求「以路径引用，不复制规则表或枚举」；SC-009 要求「只引用 owner 路径」。「简短摘要」是否允许、及其与「不复制规则表或枚举」的边界未定义，同一文档按 FR-006 可通过、按 SC-009 可判失败。
- evidence: Req L203「消费面 MUST 以指针或简短摘要引用 owner，MUST NOT 复制别处规则正文」；Req L214「技能/命令/清单/文档以路径引用，不复制规则表或枚举」；Req L291「模板/技能/清单/文档只引用 owner 路径」；QCL CHK014/CHK033 记录同一边界问题。
- propagation_surface: `plan.md` 消费面编辑清单 → `tasks.md` → 实现与 SC-009 测试（文本相似/指针断言）

### a1-F006
- id: a1-F006
- severity: MEDIUM
- category: ambiguity
- artifact: Req L200 (FR-003)、L179 (Edge Cases)、L313 (A-03)；QCL L24 (CHK005)
- statement: FR-003 的确定性判据「至少含一条非空条目，或显式写 `None`」未定义可判定谓词：何谓「非空」（纯空白行、HTML 注释、围栏代码块、标题下仅注释）、`None` 是否必须独占（能否与条目并存、大小写、`- None` 列表前缀是否接受）、空节判定是否剥离注释/代码块。两个实现者可对同一 fixture 得到不同 verdict。
- evidence: Req L200「至少含一条非空条目，或显式写 `None`」；Req L179「必须显式写 `None` 或至少一条非空条目；空节/节缺失在声明类 spec 判红」；Req L313（A-03 同述）。QCL CHK005 (L24) 记录操作化定义不在需求正文（其提及 contract C-103 / 数据模型为 cross-domain，不作本判定依据）。
- propagation_surface: `scripts/python/validate-requirements.py` 实现与 `tests/contract` fixture → SC-001/SC-010

### a1-F007
- id: a1-F007
- severity: MEDIUM
- category: inconsistency
- artifact: Req L199-202 (FR-002..FR-005)、L342-344 (Shared Strings STR-001..003)；QCL L25 (CHK006)
- statement: 三节标题语法不一致：FR-003（Assumptions）与 FR-004（Open Questions）定义「H2 或 H3 标题，标题文本以 … 开头」，FR-005（Architecture）未给任何标题层级/前缀规则；同时 Shared Strings 钉住的 canonical 字面量均为 H2（`## Assumptions` / `## Open Questions` / `## Architecture`），H3 变体与 canonical 字面量的关系（「以…开头」是否允许同义扩展）未定义，模板结构断言无法按同一规则覆盖三节。
- evidence: Req L200「（H2 或 H3 标题，标题文本以 `Assumptions` 开头）」；Req L201 同构规则（`Open Questions`）；Req L202 无标题层级/前缀字样；Req L342-344 Shared Strings 三行字面量均为 `## …`。QCL CHK006 (L25) 记录同一缺口。
- propagation_surface: 模板结构断言/测试 → `plan.md` → `tasks.md` / 实现与评审

### a1-F008
- id: a1-F008
- severity: MEDIUM
- category: ambiguity
- artifact: Req L208 (FR-011)、L210 (FR-013)、L185 (Edge Cases)、L90 (US1 #3)；QCL L42 (CHK017)
- statement: 覆盖来源 (a)「`**Acceptance Scenarios**` 块中某条场景行显式引用该 `SC-NNN`」未定义场景行语法、引用 token 边界（如 `SC-0010` 误命中、反引号/括号包裹、一行多引用 `SC-001、SC-002`）与多块定位（多个 `**Acceptance Scenarios**` 块时取哪些）。确定性门禁的判决依赖这些解析选择。
- evidence: Req L208 来源 (a) 原文；Req L210「要求场景行显式引用其所覆盖的 `SC-NNN`（作为判据承载）并保持 Given/When/Then 结构」（未给文法）；Req L185「仅散文提及 SC … 不构成结构性覆盖链接」；QCL CHK017 (L42)。
- propagation_surface: plan 阶段门禁解析规则 → `pre-analyze-check.py` 实现与 fixture 测试（SC-003）

### a1-F009
- id: a1-F009
- severity: MEDIUM
- category: underspecification
- artifact: Req L208 (FR-011)、L209 (FR-012)、L186 (Edge Cases)；QCL L43 (CHK018)
- statement: FR-012 把「验证路径/证据」列为映射行第三列，但 FR-011 / FR-012 / Edge Cases 只枚举「空场景 / 未知 SC / 遗漏 SC」为失败类，未把「验证路径/证据单元为空」列为 blocking 失败类（需求层缺位）；「空场景」的可判定谓词也未定义（纯空白、`-` / `--` / `—` 占位符是否算空）。
- evidence: Req L209「`SC-NNN` → acceptance scenario … → 验证路径/证据；空场景、未知 SC、遗漏 SC 均为可判定失败」；Req L208 失败类仅列「SC 缺链接、引用未定义 SC、或场景为空」；Req L186；QCL CHK018 (L43，其提及 contract C-302 为 cross-domain 对照，需求正文自身未载)。
- propagation_surface: plan 阶段门禁实现与 fixture → SC-003 验收证据

### a1-F010
- id: a1-F010
- severity: MEDIUM
- category: ambiguity
- artifact: Req L208 (FR-011)、L211 (FR-014)、L285 (SC-003)；QCL L45 (CHK020)
- statement: FR-011 将门禁适用写成「对所有声明类（execution 与 expression）同等适用」，FR-014 则无条件接入 `pre-analyze-check.py --stage plan`；未声明 `**Flow Class**` 的新 plan（按 FR-008(d) 默认 execution）是否受检未写明；「类中立」是「不读类别」还是「读类别后套同规则」亦未定义。
- evidence: Req L208「并对所有声明类（execution 与 expression）同等适用」；Req L211「必须接入既有 plan 阶段门禁入口（`pre-analyze-check.py --stage plan` …）」（无类别条件）；Req L285「execution 与 expression 两类 plan 均判」；QCL CHK020 (L45)。
- propagation_surface: 门禁作用域实现与测试 fixture → SC-003

### a1-F011
- id: a1-F011
- severity: MEDIUM
- category: coverage-gap
- artifact: Req L212 (FR-015)、L184-186 (Edge Cases)、L208 (FR-011)；QCL L44 (CHK019)
- statement: FR-015 的最低测试矩阵 (a)–(f) 未覆盖 FR-011 / Edge Cases 已声明的三条规范边界：无 SC 定义时零未覆盖项（不虚构失败）、仅散文提及不构成链接、同一 SC 多行均须有效（任一行无效即失败）。这些行为是否属强制测试义务从 FR-015 不可判定。
- evidence: Req L212「至少覆盖 (a)…(f)」；Req L184「门禁对空 SC 集不产生未覆盖项（不虚构失败）」；Req L185「仅散文提及 … 仍判未覆盖」；Req L186「同一 SC 多行均须指向有效场景；任一行空场景/未知 SC 判失败」；QCL CHK019 (L44)。
- propagation_surface: 守卫测试矩阵 → `tasks.md` → 实现证据（SC-003）

### a1-F012
- id: a1-F012
- severity: MEDIUM
- category: inconsistency
- artifact: Req L201 (FR-004)、L326-328 (Open Questions)、L348-365 (Clarifications)；QCL L28 (CHK009)
- statement: FR-004 要求 Open Questions「存在时条目 MUST 带稳定 ID（`Q-NN`）与处置（`deferred` 附归属/时机，或 `resolved` 指向 `## Clarifications` 行）」，但未定义零问题的空节形态（对比 Assumptions 有显式 `None`）；本规格自身 `## Open Questions` 唯一 bullet（L328）无 `Q-NN`、无处置字段，按 FR-004 字面及 QCL 拟增清单项「每条带处置」无法判定该节合规；`Q-NN` 编号空间与 `## Clarifications` 中裸 `Q:` 行（L352-365）是否共用亦未定义。
- evidence: Req L201 原文；Req L328「无阻塞项：本阶段全部开放点已在 § Assumptions 裁决；… 若有非阻塞后续问题可登记于此节（带 ID 与处置）。」；Req L352-365 为 `- Q: … → A: …` 裸行；QCL CHK009 (L28)。
- propagation_surface: 模板结构断言 / 要求质量清单 / 评审规则；本规格自身 SC-001 验收

### a1-F013
- id: a1-F013
- severity: MEDIUM
- category: underspecification
- artifact: Req L207 (FR-010)、L284 (SC-002)、L107 (US2 #3)；QCL L37 (CHK015)
- statement: FR-010 / SC-002 要求「execution 类样例按清单判通过、expression 类样例按清单判不通过」，但未点名所指「清单」是哪一份（`requirements-guidelines.md` § Create Spec Quality Checklist 还是评审清单）、由哪一条判据决定通过/不通过、判定记录落在何处（证据指针仅写「测试输出与评审记录」）；测试承担结构断言还是人工判定也仅以「语义项由 checklist/评审判定」一句带过。
- evidence: Req L207「一个 execution 类样例 … 按清单判通过，一个 expression 类样例 … 按清单判不通过（语义项由 checklist/评审判定并在测试/评审记录留证）」；Req L284 同述；Req L107 同述；QCL CHK015 (L37)。
- propagation_surface: 契约测试与评审证据 → `tasks.md` → SC-002 验收

### a1-F014
- id: a1-F014
- severity: MEDIUM
- category: underspecification
- artifact: Req L199 (FR-002)、L203 (FR-006)；QCL L23 (CHK004)
- statement: FR-002 对新增模板指引的禁令只写「不预填真实内容、不删除或改写既有章节标题」；保住 `test_flow_class_spec_declaration.py` 模板中立性 pin 所需的「不得含判据表 / how-to-decide 文字」禁令在需求正文缺位，只能从 FR-006「既有契约测试…… MUST 保留」间接推断——读者无法凭需求正文判定新指引内容是否违禁。
- evidence: Req L199 原文；Req L203「既有契约测试钉住的步骤/措辞（… `test_flow_class_spec_declaration.py` 的声明行位置/占位形态 …）MUST 保留」；QCL CHK004 (L23)。
- propagation_surface: 模板指引文本与结构测试 → `tasks.md` → SC-001 证据

### a1-F015
- id: a1-F015
- severity: MEDIUM
- category: coverage-gap
- artifact: Req L215 (FR-018)、L287 (SC-005)、L52 (Overview)；QCL L63 (CHK029)
- statement: FR-018 / SC-005 的下游分发验证只点名两份更新模板进入 fresh `specify init` fixture；其余被触碰的镜像面（`shared/` 规则页与 workflow、`skills/`、`scripts/`、声明层 fact）是否也在下游分发义务内、以何种 fixture/断言验证均未写明，与 Overview L52「经既有镜像与分发机制到达下游与 live 副本」的宽表述不对称。
- evidence: Req L215「更新后的 `templates/requirements-template.md` 与 `templates/plan-template.md` 经既有 `specify init` 复制路径到达下游项目」；Req L287「fresh `specify init` fixture 收到更新后的两份模板」；Req L52「经既有镜像与分发机制到达下游与 live 副本」；QCL CHK029 (L63)。
- propagation_surface: 分发 fixture / 验证任务 → `tasks.md` → SC-005 证据

### a1-F016
- id: a1-F016
- severity: MEDIUM
- category: underspecification
- artifact: Req L218 (FR-021)、L290 (SC-008)、L303 (SC-008 Source)；QCL L81 (CHK038)
- statement: FR-021 把双语表述、用户可理解性、Grounded Naming、Closed-Set Claims、临时目录/gitignore、无未展开占位符、无 active 澄清标记并列为合规维度，但「可复算判据」只写「扫描/校验读数 + 评审检查」，未指明每个读数的产出命令、哪些维度可由确定性扫描覆盖、哪些留评审；「未展开占位符」如何量化（模板骨架是否豁免）亦未定义。
- evidence: Req L218 原文；Req L290「新增规范正文满足双语/用户可理解性/Grounded Naming 且无 active 澄清标记或未展开占位符（… 判据：扫描输出 + 检索 + 评审；证据指针：扫描读数与评审记录）」；Req L303；QCL CHK038 (L81)。
- propagation_surface: SC-008 验收证据 → `tasks.md` → 测试/评审

### a1-F017
- id: a1-F017
- severity: MEDIUM
- category: ambiguity
- artifact: Req L8 (Input)、L198 (FR-001)、L288 (SC-006)、L311 (A-01)；QCL L18 (CHK002)
- statement: FR-001 / SC-006 只把「用户授权原文与两条 backlog 切片原文」列为逐字承载对象，未显式声明派发简报 §1 其余行不属于承载范围（QCL CHK002 记录 §1 另有「用户本轮已确认选择：启动 4 个并发 SDD……」一行；该简报为 cross-domain，仅作记录）；而 SC-006 判据写成「与派发简报 §1 逐字符一致」，与 FR-001 的子集列举存在范围张力。同时「任何后续转述履行 Commission Fidelity」未给出可判定边界（适用对象、owner 指针、ledger 形态、转述 vs 改写/概括的区分）。
- evidence: Req L8 仅一条用户描述 + L13/L16 两 backlog 段；Req L198「逐字承载派发简报 §1 的用户授权原文与两条 backlog 切片原文 … 任何后续转述履行 Commission Fidelity（宪法 XXV，owner `shared/definitions/commission-fidelity-definitions.md`）」；Req L288「与派发简报 §1 逐字符一致」；Req L311；QCL CHK002 (L18)。
- propagation_surface: SC-006 逐字比对检查 / 评审 → `plan.md` → 证据 `test-evidence/verbatim-check.txt`

### a1-F018
- id: a1-F018
- severity: MEDIUM
- category: underspecification
- artifact: Req L292 (SC-010)、L305 (SC-010 Source)；QCL L85 (CHK039)
- statement: SC-010 断言「`path-marker`、closure verdict 与 Runtime Stack 既有规则行为不变」，但未定义回归面/比较单元（由哪些既有测试或输出作为 oracle）；SC-010 Source 仅写「既有规则回归输出」，读者无法复算「行为不变」的判据（稳定性声明缺少可比对象）。
- evidence: Req L292 原文；Req L305「对 48 份声明类 spec 的新校验复跑输出；未声明 legacy spec 抽样/检索；diff 检查；既有规则回归输出。」；QCL CHK039 (L85)。
- propagation_surface: SC-010 验收证据 / 回归测试选择 → `tasks.md` → 实现证据

### a1-F019
- id: a1-F019
- severity: MEDIUM
- category: underspecification
- artifact: Req L213 (FR-016)、L211 (FR-014)、L286 (SC-004)、L223-226 (显式排除项)；QCL L67 (CHK030)、L68 (CHK031)
- statement: FR-016 要求「本特性 diff MUST NOT 修改这些相邻点的规则段落」，但「规则段落」边界/比较单元未定义：同文件内既禁改 `create-plan/SKILL.md` 的 Phase 1 段落（L223），又必须按 FR-014 编辑该文件步骤（L211）；且「零改动」的基线参照物 FR-016 未点名，只能跨节取 SC-007（承载含 FR-016），SC-004 自身未点名基线。
- evidence: Req L213「本特性 diff MUST NOT 修改这些相邻点的规则段落（`skills/internal/create-plan/SKILL.md` 的 Phase 1 段落、…）」；Req L211「`skills/internal/create-plan/SKILL.md` 步骤与 `templates/plan-template.md` MUST 在定稿前要求运行该门禁」；Req L286「对应 owner 规则段落零改动 … 判据：变更集检查」；Req L223；QCL CHK030/CHK031。
- propagation_surface: 实现 diff 范围检查 / SC-004 判据 → `plan.md` → `tasks.md` 与测试

### a1-F020
- id: a1-F020
- severity: LOW
- category: ambiguity
- artifact: Req L205 (FR-008(d))、L200 (FR-003)、L314 (A-04)、L316 (A-06)、L107 (US2 #3)；QCL L26 (CHK007)、L35 (CHK013)
- statement: 两类作用域谓词缺精确定义：(1) 未声明类别按默认 `execution`「并带既有标记」中的「既有标记」未点名到具体 owner 字段/输出（如 `flow-class-check.py` 的 `source`/`marker` 字段）；(2)「声明 `**Flow Class**` 的 spec」依赖「只读声明行 / 与 `path-marker` 同口径」，但声明行的头部边界（前 N 行 / 首个 H2 前）与声明值非法（如拼写错误）时算受检还是按 legacy 豁免未写明。
- evidence: Req L205「未声明按默认 `execution` 并带既有标记」；Req L200「任何声明 `**Flow Class**` 的 spec（execution 或 expression）」；Req L314「声明 `**Flow Class**` 的 spec（只读声明行，与既有 `path-marker` 同口径）」；Req L316 / L107 同述；QCL CHK007/CHK013。
- propagation_surface: `flow-class-check.py` / `validate-requirements.py` 的作用域判定与 fixture → SC-002/SC-010

### a1-F021
- id: a1-F021
- severity: LOW
- category: ambiguity
- artifact: Req L202 (FR-005)、L330-336 (Architecture)；QCL L29 (CHK010)
- statement: FR-005 要求 Architecture 的每条断言可回溯到 FR 或 SC 或显式约束，但未说明是否必须显式 ID 引用或允许评审判定；本规格自身 Architecture 三条 bullet（L334-336）无任何 FR/SC 锚点，是否满足 FR-005 无法判定。
- evidence: Req L202「若出现 Architecture 节，每条断言可回溯到 FR 或 SC 或显式约束」；Req L334-336 三条 bullet 无 FR-/SC- 编号；QCL CHK010 (L29)。
- propagation_surface: 要求质量清单/评审判定与模板指引 → `plan.md` → 评审

### a1-F022
- id: a1-F022
- severity: LOW
- category: ambiguity
- artifact: Req L208 (FR-011)、L210 (FR-013)；QCL L47 (CHK022)
- statement: FR-013 规定 `validate-requirements.py` 的 `ref-resolvable`「MUST 覆盖场景中的 SC 引用（既有能力保持）」，FR-011 又规定 plan 门禁对「引用未定义 SC」判 blocking；二者对「requirements 场景中的未定义 SC 引用」的归属/重叠未分离（requirements 校验器负责哪类、plan 门禁负责哪类未写明）。
- evidence: Req L210「既有 `validate-requirements.py` 的引用可解析检查（`ref-resolvable`）MUST 覆盖场景中的 SC 引用（既有能力保持）」；Req L208「引用未定义 SC … MUST 判 blocking」；QCL CHK022 (L47)。
- propagation_surface: 校验器/门禁职责划分 → `plan.md` → `tasks.md` / 测试

### a1-F023
- id: a1-F023
- severity: LOW
- category: inconsistency
- artifact: CL L31 vs Req L209 (FR-012)、L211 (FR-014)、L317 (A-07)
- statement: `checklists/requirements.md` L31 仍写「具体脚本/节名细化归 plan（FR-014、FR-017）」；但 clarify 后 FR-012 已定稿节名 `## Success Criteria Acceptance Coverage`、FR-014 已定稿检查名 `sc-acceptance-coverage` 并接入 `pre-analyze-check.py`，A-07 明言「plan 阶段只定实现细节，不再决定节名或检查名」。该 checklist 句在 clarify 回写（CL L41 自述已回写）后未同步。
- evidence: CL L31 原文；Req L209「节名定稿为 `## Success Criteria Acceptance Coverage`」；Req L211「检查名定稿为 `sc-acceptance-coverage`」；Req L317「plan 阶段只定实现细节，不再决定节名或检查名」；CL L41 记录 clarify 回写。
- propagation_surface: none

### a1-F024
- id: a1-F024
- severity: LOW
- category: ambiguity
- artifact: Req L206 (FR-009)、L59 (现状锚点)；QCL L36 (CHK014)
- statement: FR-009 把 `templates/requirements-template.md` L138、`create-requirements` step 11 L119、`requirements-guidelines.md` L22/33/44、`docs/reference/commands/requirements.md` L39/70 的行号写进 MUST 条款，但未声明这些行号是 dated/as-of 锚（现状锚点节标了 dated，FR-009 未标）；上游文件在实现前变动会使条款锚点失效，且判定口径（按行号还是按内容句）不明。
- evidence: Req L206 原文（含全部行号）；Req L54/L59 的 dated record 标注只在现状锚点节；QCL CHK014 (L36) 问「行号锚是否声明为 dated 锚」。
- propagation_surface: `plan.md` / `tasks.md` 的编辑定位与验收扫描

## H-pass：未勾选 `[Gap]` 项处置（QCL 全部 40 项为 `- [ ]`）

CHK004 disposition: raised-as-finding a1-F014
CHK006 disposition: raised-as-finding a1-F007
CHK015 disposition: raised-as-finding a1-F013
CHK018 disposition: raised-as-finding a1-F009
CHK029 disposition: raised-as-finding a1-F015
CHK038 disposition: raised-as-finding a1-F016
H-pass count: unchecked + unraised + undispositioned = 0（QCL 6 条 Gap 标签项全部 dispositioned；CL 0 条未勾选项）

## Summaries

- Coverage（域内可复算）：FR 22/22 各带「可复算判据」；FR→SC 承载 22/22；SC→Acceptance Scenario 判据 10/10；FR→Acceptance Scenario 承载 22/22；SC→Measurement Sources 10/10；未定义 FR/SC/RS/EP 引用 0；6 故事 / 20 场景 / 15 Edge Cases / 3 STR / 14 A / 8 RS / 8 EP 计数与 CL、QCL 自述一致。
- Feature linkage（FI + FD）：FI L137 行 128 Status=Planned、Name/Spec Path 与 Req L20-21/L40 一致；FD L6 Status=Planned、L96-100 Status Tracking 含 requirements/clarify/plan/tasks/checklist 五阶段；FI L7 `**Total Features**: 121` = 数据行 121（唯一 121）；FI L6 / L137 与 FD L8 均含 checklist 阶段记录（2026-12-16，stage_base=82140bea2）；Related Feature L27-36 的 10 个候选 Status 与 FI 对应行实测一致（053/069 Implemented；077/117/119/124/125 Ready for Review；081/084 Completed；123 Implemented）。未发现 linkage drift。
- Checklists vs requirements：计数与 QCL footer 自洽（40 项、40/40 追溯锚、primary 维度 11/6/5/4/4/3/3/2/1/1 = 40 复算一致）；唯一陈旧句为 a1-F023。
- Findings：共 24 条 — C 0 / H 3（a1-F001..F003）/ M 16（a1-F004..F019）/ L 5（a1-F020..F024）。
- Round 1：域内无前次 analyze 报告（无 rerun delta）。
- Systemic observations：(1) MEDIUM 簇集中在「可判定谓词 / 验收证据形态未闭合」（F006/F008/F009/F010/F013/F015/F016/F018/F019），建议回修时以「谓词 + 证据载体」成对补齐；(2) 包含性/稳定性声明的基线参照物在 FR-018/FR-020/SC-008 未闭合（F003），与 SC-007 已齐五要件的写法形成对照；(3) 跨条款措辞冲突两处（F001/F002）落在同一主题「既有面零改写 vs 必改面」，回修需先裁定豁免边界。
- Verifier layer：不适用（本包为分析包，非验证器）。C/H 独立验证留待编排者按口径派发。
