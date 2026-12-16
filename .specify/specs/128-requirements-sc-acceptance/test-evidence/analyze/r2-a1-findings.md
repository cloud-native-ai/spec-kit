# analyze r2-a1 findings — Feature 128-requirements-sc-acceptance

- line: `128-requirements-sc-acceptance` / run: `r20261216T075252Z-128a` / package: `analyze-r2-a1` / round: analyze round 2（全量重跑；Round 1 修复触碰 3/3 域）
- read domain (read-only): `.specify/specs/128-requirements-sc-acceptance/requirements.md` (365 行, 下称 Req); `.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md` (下称 CL); `.specify/specs/128-requirements-sc-acceptance/checklists/requirements-quality-2026-12-16.md` (下称 QCL); `.specify/features.md` (下称 FI); `.specify/features/128-requirements-sc-acceptance.md` (下称 FD); `.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/a1-findings.md` (仅作 Round-1 residue 对照，不作判定对象)
- caliber owner: `.specify/skills/internal/analyze-artifacts/{SKILL.md,references/detection-and-severity.md,references/validation-and-report.md}`
- 域外材料（plan / tasks / contracts / 其他 spec / 派发简报）一律标 `cross-domain`，仅作背景，不作判定依据；本包只读，不修改任何既有文件。

## Round-1 HIGH 修复点复核（全量重跑重点复核）

- a1-F001（FR-018 作用域）→ **fixed**：Req L215 区分 mirror-paired 面（`sync-mirrors.py` 的 `MIRROR_PAIRS` 六对：`templates/`、`skills/external/`、`skills/internal/`、`agents/`、`scripts/`、`shared/`）与非 mirror-paired 面（`docs/`、`tests/`、`src/` 如需，直接仓库源编辑、无镜像投影义务）；与 FR-009（docs/tests 消费面）及 FR-019（tests/contract pin）不再互斥。
- a1-F002（FR-022/SC-009 例外边界）→ **fixed**：Req L219（FR-022）与 L291（SC-009）均把例外扩为「指定新增节、指针加法与 FR-009 指定的消费面行改写——该类改写为唯一既有正文改写面，改写范围逐行限于 FR-009 列出的文件与行」；与 FR-009 必改面一致。
- a1-F003（基线参照物与比较单元）→ **fixed**：Req L215（FR-018：feature base `3152eaa216f281b881e5df14ca68180fac3e142c` 零漂移状态；pair 级 drift 输出集合差）、L217（FR-020：同基线 30 blocking gates / 0 violations，`--summary` 可复算；`--json` gate 集合差 + `violations`（verdict=auto_execute）集合差）、L287（SC-005）、L290（SC-008）、L300/L303（Measurement Sources）、L324（A-14 指向 FR-020）均已绑定。

## Round-1 residue dispositions（24 条）

| Round-1 | disposition | 理由 / 证据 | Round-2 id |
|---------|-------------|-------------|------------|
| a1-F001 | fixed | Req L215 作用域已限定 mirror-paired vs 非 mirror-paired 面 | — |
| a1-F002 | fixed | Req L219 / L291 例外已纳入 FR-009 指定消费面行改写 | — |
| a1-F003 | fixed | Req L215/L217/L287/L290/L300/L303/L324 已绑定基线与比较单元 | — |
| a1-F004 | deferred | Req L207 仍写 `--lookup`，L272/L297/L362 仍写 `--action lookup` | r2-a1-F003 |
| a1-F005 | deferred | 三写口径未改（Req L203 / L214 / L291） | r2-a1-F004 |
| a1-F006 | deferred | FR-003 非空/`None` 谓词未定义（Req L200 / L179 / L313） | r2-a1-F005 |
| a1-F007 | deferred | 三节标题语法不一致未改（Req L200-202 / L342-344） | r2-a1-F006 |
| a1-F008 | deferred | 场景行语法/引用 token 边界未定义（Req L208 / L210） | r2-a1-F007 |
| a1-F009 | deferred | 空验证路径/证据失败类与「空场景」谓词未补（Req L208-209） | r2-a1-F008 |
| a1-F010 | deferred | 门禁未声明 plan 归属与「类中立」含义未写明（Req L208/L211） | r2-a1-F009 |
| a1-F011 | deferred | FR-015 测试矩阵 (a)–(f) 仍未含三条边界（Req L212） | r2-a1-F010 |
| a1-F012 | deferred | FR-004 零问空节形态 / 本规格 L328 自身不合字面 / Q-NN 编号空间未定义 | r2-a1-F011 |
| a1-F013 | deferred | 样例判定「清单」身份与记录落点未点名（Req L207/L284） | r2-a1-F012 |
| a1-F014 | deferred | FR-002 未载「禁判据表/how-to-decide」禁令（Req L199） | r2-a1-F013 |
| a1-F015 | deferred | 下游分发验证仍只点名两份模板（Req L215/L287 vs L52） | r2-a1-F014 |
| a1-F016 | deferred | FR-021 合规读数命令/维度映射未写明（Req L218/L290/L303） | r2-a1-F015 |
| a1-F017 | deferred | FR-001/SC-006 逐字范围与简报 §1 张力及 Commission Fidelity 边界未改 | r2-a1-F016 |
| a1-F018 | deferred | SC-010「既有规则行为不变」回归 oracle 未定义（Req L292/L305） | r2-a1-F017 |
| a1-F019 | deferred | FR-016「规则段落」边界与基线参照物未改（Req L213/L286） | r2-a1-F018 |
| a1-F020 | deferred | 「既有标记」字段与声明行头部边界未点名（Req L205/L200/L314） | r2-a1-F019 |
| a1-F021 | deferred | Architecture 断言可回溯形态与本规格 L334-336 无锚点未改 | r2-a1-F020 |
| a1-F022 | deferred | `ref-resolvable` 与 plan 门禁未定义 SC 归属未分离（Req L210/L208） | r2-a1-F021 |
| a1-F023 | deferred | CL L31 仍写「具体脚本/节名细化归 plan（FR-014、FR-017）」 | r2-a1-F022 |
| a1-F024 | deferred | FR-009 行号锚未声明 dated/as-of（Req L206） | r2-a1-F023 |

残差计数：fixed 3 / deferred 21 / rejected 0。
Rerun delta：Resolved = a1-F001, a1-F002, a1-F003；New = r2-a1-F001, r2-a1-F002；Carried over = 21 条（r2-a1-F003…F023）。

## Findings

### r2-a1-F001
- id: r2-a1-F001
- severity: HIGH
- category: underspecification
- artifact: Req L156 (US5 #3)、L216 (FR-019)、L249 (RS-001)、L271 (EP-006)、L287 (SC-005)、L300 (SC-005 Source)；QCL L58 (CHK027)
- statement: 支撑 SC-005 验收的稳定性/包含性声明「定向相关套件相对冻结基线零新增失败（失败名集合差 `comm -13` 为空）」在条款与 Measurement Sources 中均未绑定「冻结基线」的基线参照物（哪个提交/哪份制品、何阶段冻结、由谁捕获），亦无指针指向既有 owner（如 implement 测试运行规则）；比较单元（失败名集合差）已具，基线参照物缺失，无法独立复算「零新增」。
- evidence: `grep -n '冻结基线' requirements.md` → L156（US5 #3）、L216（FR-019 可复算判据）、L249（RS-001 Joint acceptance）、L271（EP-006：「…相对冻结基线比较失败名 | 待 plan/implement 实测收集与基线冻结 | unverified」）、L287（SC-005）；全文无定义「冻结基线」的参照物/阶段/owner；L300 SC-005 Source 只写「`comm -13` 失败名比较读数」。QCL CHK027 (L58) 记录同一悬问。
- propagation_surface: SC-005 验收判据（`comm -13` 失败名集合差）→ `plan.md` / `tasks.md` → implement 证据与 tests

### r2-a1-F002
- id: r2-a1-F002
- severity: MEDIUM
- category: ambiguity
- artifact: Req L139 (US4 #2)、L214 (FR-017)、L286 (SC-004)、L291 (SC-009) vs L215 (FR-018)；QCL L72 (CHK032)
- statement: 「每条新规则仓内定义点计数 = 1」以「仓内 / 全仓检索」为判据，但 FR-018 强制 mirror-paired 面的 owner 正文（`shared/` 规则页等）经 `sync-mirrors.py` 逐字节投影到仓内 `.specify/` 镜像；requirements.md 未定义「定义点」的检索范围、也未把机器再生镜像排除在计数之外——按字面「仓内检索」，源 + 镜像天然 ≥ 2，SC-004/SC-009 的定义点计数判据不可判定。
- evidence: Req L139「全仓检索…每条新规则定义点计数 = 1」；L214「每条新规则仓内定义点计数 = 1」；L286「每项新规则（三节契约、例外、SC 覆盖门禁）仓内定义点计数 = 1」；L291「定义点计数 = 1」；L215「…同步到 `.specify/` 镜像（逐字节一致，不手改镜像）」；`grep -n '定义点' requirements.md` 无一处排除镜像。QCL CHK032 (L72) 记录同一悬问。
- propagation_surface: SC-004 / SC-009 定义点检索判据 → `plan.md` → `tasks.md` 与守卫测试

### r2-a1-F003
- id: r2-a1-F003
- severity: MEDIUM
- category: inconsistency
- artifact: Req L207 (FR-010) vs Req L272 (EP-007)、L297 (SC-002 Source)、L362 (Clarifications)（carried: a1-F004）
- statement: 同一引擎 `flow-class-check.py` 的调用旗标写了两种形态：FR-010 写 `--lookup`，EP-007 / SC-002 Source / Clarifications 均写 `--action lookup`；未对账，按 FR-010 字面撰写测试可能调用不存在的 `--lookup`。
- evidence: `grep -n 'flow-class-check.py' requirements.md` → L207（`--lookup`）、L272 / L297 / L362（`--action lookup`）；逐字对照 L207 与 L272。
- propagation_surface: `plan.md` → `tasks.md` → 类别解析调用点实现与 SC-002 证据

### r2-a1-F004
- id: r2-a1-F004
- severity: MEDIUM
- category: inconsistency
- artifact: Req L203 (FR-006)、L214 (FR-017)、L291 (SC-009)；QCL L36 (CHK014)、L73 (CHK033)（carried: a1-F005）
- statement: 同一对象「消费面正文」的允许粒度三写：FR-006 允许「指针或简短摘要引用 owner，MUST NOT 复制别处规则正文」；FR-017 要求「以路径引用，不复制规则表或枚举」；SC-009 要求「只引用 owner 路径」；「简短摘要」是否允许及其与「不复制规则表或枚举」的边界未定义。
- evidence: Req L203「消费面 MUST 以指针或简短摘要引用 owner，MUST NOT 复制别处规则正文」；L214「技能/命令/清单/文档以路径引用，不复制规则表或枚举」；L291「模板/技能/清单/文档只引用 owner 路径」。
- propagation_surface: `plan.md` 消费面编辑清单 → `tasks.md` → SC-009 文本相似/指针断言

### r2-a1-F005
- id: r2-a1-F005
- severity: MEDIUM
- category: ambiguity
- artifact: Req L200 (FR-003)、L179 (Edge Cases)、L313 (A-03)；QCL L24 (CHK005)（carried: a1-F006）
- statement: FR-003 判据「至少含一条非空条目，或显式写 `None`」未定义可判定谓词：何谓「非空」（纯空白行、HTML 注释、围栏代码块、标题下仅注释是否剥离）、`None` 是否必须独占（能否与条目并存、大小写、列表前缀 `- None` 是否接受）、空节判定是否剥离注释/代码块。
- evidence: Req L200「且至少含一条非空条目，或显式写 `None`」；L179「必须显式写 `None` 或至少一条非空条目；空节/节缺失在声明类 spec 判红」；L313（A-03 同述）。
- propagation_surface: `scripts/python/validate-requirements.py` 实现与 `tests/contract` fixture → SC-001 / SC-010

### r2-a1-F006
- id: r2-a1-F006
- severity: MEDIUM
- category: inconsistency
- artifact: Req L199-202 (FR-002..FR-005)、L342-344 (Shared Strings STR-001..003)；QCL L25 (CHK006)（carried: a1-F007）
- statement: 三节标题语法不一致：FR-003 与 FR-004 定义「H2 或 H3 标题，标题文本以 … 开头」，FR-005（Architecture）无任何标题层级/前缀规则；Shared Strings 钉住的 canonical 字面量均为 H2，H3 变体与 canonical 字面量的关系（「以…开头」是否允许同义扩展）未定义，模板结构断言无法按同一规则覆盖三节。
- evidence: Req L200「（H2 或 H3 标题，标题文本以 `Assumptions` 开头）」；L201 同构规则（`Open Questions`）；L202 无标题层级/前缀字样；L342-344 三行字面量均为 `## …`。
- propagation_surface: 模板结构断言/测试 → `plan.md` → `tasks.md` / 实现与评审

### r2-a1-F007
- id: r2-a1-F007
- severity: MEDIUM
- category: ambiguity
- artifact: Req L208 (FR-011)、L210 (FR-013)、L185 (Edge Cases)、L90 (US1 #3)；QCL L42 (CHK017)（carried: a1-F008）
- statement: 覆盖来源 (a)「`**Acceptance Scenarios**` 块中某条场景行显式引用该 `SC-NNN`」未定义场景行语法、引用 token 边界（`SC-0010` 误命中、反引号/括号包裹、一行多引用如 `SC-001、SC-002`）与多块定位（多个 Acceptance Scenarios 块时取哪些）；确定性门禁判决依赖这些解析选择（本规格自身场景行即含「判据：SC-004、SC-007」多引用形态）。
- evidence: Req L208 来源 (a) 原文；L210「要求场景行显式引用其所覆盖的 `SC-NNN`（作为判据承载）并保持 Given/When/Then 结构」；L185「仅散文提及 SC … 不构成结构性覆盖链接」；本规格 L139/L138 场景行含多 SC 引用。
- propagation_surface: plan 阶段门禁解析规则 → `pre-analyze-check.py` 实现与 fixture 测试（SC-003）

### r2-a1-F008
- id: r2-a1-F008
- severity: MEDIUM
- category: underspecification
- artifact: Req L208 (FR-011)、L209 (FR-012)、L186 (Edge Cases)；QCL L43 (CHK018)（carried: a1-F009）
- statement: FR-012 把「验证路径/证据」列为映射行第三列，但 FR-011 / FR-012 / Edge Cases 只枚举「空场景 / 未知 SC / 遗漏 SC」为失败类，未把「验证路径/证据单元为空」列为 blocking 失败类；「空场景」的可判定谓词（纯空白、`-` / `--` / `—` 占位符）亦未定义。
- evidence: Req L209「…→ 验证路径/证据；空场景、未知 SC、遗漏 SC 均为可判定失败」；L208 失败类仅列「SC 缺链接、引用未定义 SC、或场景为空」；L186「同一 SC 多行均须指向有效场景；任一行空场景/未知 SC 判失败」。
- propagation_surface: plan 阶段门禁实现与 fixture → SC-003 验收证据

### r2-a1-F009
- id: r2-a1-F009
- severity: MEDIUM
- category: ambiguity
- artifact: Req L208 (FR-011)、L211 (FR-014)、L285 (SC-003)；QCL L45 (CHK020)（carried: a1-F010）
- statement: FR-011 将门禁适用写成「对所有声明类（execution 与 expression）同等适用」，FR-014 无条件接入 `pre-analyze-check.py --stage plan`；未声明 `**Flow Class**` 的新 plan（按 FR-008(d) 默认 execution）是否受检未写明；「类中立」是「不读类别」还是「读类别后套同规则」亦未定义。
- evidence: Req L208「并对所有声明类（execution 与 expression）同等适用」；L211 无类别条件；L285「execution 与 expression 两类 plan 均判」。
- propagation_surface: 门禁作用域实现与测试 fixture → SC-003

### r2-a1-F010
- id: r2-a1-F010
- severity: MEDIUM
- category: coverage-gap
- artifact: Req L212 (FR-015)、L184-186 (Edge Cases)、L208 (FR-011)；QCL L44 (CHK019)（carried: a1-F011）
- statement: FR-015 最低测试矩阵 (a)–(f) 未覆盖 FR-011 / Edge Cases 已声明的三条规范边界：无 SC 定义时零未覆盖项（不虚构失败）、仅散文提及不构成链接、同一 SC 多行均须有效（任一行无效即失败）；这些行为是否属强制测试义务从 FR-015 不可判定。
- evidence: Req L212「至少覆盖 (a)…(f)」；L184「门禁对空 SC 集不产生未覆盖项（不虚构失败）」；L185「仅散文提及 … 仍判未覆盖」；L186「同一 SC 多行均须指向有效场景；任一行空场景/未知 SC 判失败」。
- propagation_surface: 守卫测试矩阵 → `tasks.md` → 实现证据（SC-003）

### r2-a1-F011
- id: r2-a1-F011
- severity: MEDIUM
- category: inconsistency
- artifact: Req L201 (FR-004)、L326-328 (Open Questions)、L348-365 (Clarifications)；QCL L28 (CHK009)（carried: a1-F012）
- statement: FR-004 要求 Open Questions「存在时条目 MUST 带稳定 ID（`Q-NN`）与处置（`deferred` 附归属/时机，或 `resolved` 指向 `## Clarifications` 行）」，但未定义零问题的空节形态（对比 Assumptions 有显式 `None`）；本规格自身 `## Open Questions` 唯一 bullet（L328）无 `Q-NN`、无处置字段，按 FR-004 字面及拟增清单项「每条带处置」无法判定该节合规；`Q-NN` 编号空间与 `## Clarifications` 裸 `Q:` 行（L352-365）是否共用亦未定义。
- evidence: Req L201 原文；L328「无阻塞项：本阶段全部开放点已在 § Assumptions 裁决；… 若有非阻塞后续问题可登记于此节（带 ID 与处置）。」；L352-365 为 `- Q: … → A: …` 裸行。
- propagation_surface: 模板结构断言 / 要求质量清单 / 评审规则；本规格自身 SC-001 验收

### r2-a1-F012
- id: r2-a1-F012
- severity: MEDIUM
- category: underspecification
- artifact: Req L207 (FR-010)、L284 (SC-002)、L107 (US2 #3)；QCL L37 (CHK015)（carried: a1-F013）
- statement: FR-010 / SC-002 要求「execution 类样例按清单判通过、expression 类样例按清单判不通过」，但未点名所指「清单」是哪一份、由哪一条判据决定通过与否、判定记录落在何处（证据指针仅写「测试输出与评审记录」）；测试承担结构断言还是人工判定亦未明确。
- evidence: Req L207「一个 execution 类样例（SC 含路径/命令载体）按清单判通过，一个 expression 类样例（SC 含框架实现细节）按清单判不通过（语义项由 checklist/评审判定并在测试/评审记录留证）」；L284 同述；L107 同述。
- propagation_surface: 契约测试与评审证据 → `tasks.md` → SC-002 验收

### r2-a1-F013
- id: r2-a1-F013
- severity: MEDIUM
- category: underspecification
- artifact: Req L199 (FR-002)、L203 (FR-006)；QCL L23 (CHK004)（carried: a1-F014）
- statement: FR-002 对新增模板指引的禁令只写「不预填真实内容、不删除或改写既有章节标题」；保住 `test_flow_class_spec_declaration.py` 模板中立性 pin 所需的「不得含判据表 / how-to-decide 文字」禁令在需求正文缺位，只能从 FR-006「既有契约测试…… MUST 保留」间接推断，读者无法凭需求正文判定新指引内容是否违禁。
- evidence: Req L199 原文；L203「既有契约测试钉住的步骤/措辞（… `test_flow_class_spec_declaration.py` 的声明行位置/占位形态 …）MUST 保留」。
- propagation_surface: 模板指引文本与结构测试 → `tasks.md` → SC-001 证据

### r2-a1-F014
- id: r2-a1-F014
- severity: MEDIUM
- category: coverage-gap
- artifact: Req L215 (FR-018)、L287 (SC-005)、L52 (Overview)；QCL L63 (CHK029)（carried: a1-F015）
- statement: FR-018 / SC-005 的下游分发验证只点名两份更新模板进入 fresh `specify init` fixture；其余被触碰的镜像面（`shared/` 规则页与 workflow、`skills/`、`scripts/`、声明层 fact）是否也在下游分发义务内、以何种 fixture/断言验证均未写明，与 Overview L52「经既有镜像与分发机制到达下游与 live 副本」的宽表述不对称。
- evidence: Req L215「更新后的 `templates/requirements-template.md` 与 `templates/plan-template.md` 经既有 `specify init` 复制路径到达下游项目」；L287「fresh `specify init` fixture 收到更新后的两份模板」；L52「经既有镜像与分发机制到达下游与 live 副本」。
- propagation_surface: 分发 fixture / 验证任务 → `tasks.md` → SC-005 证据

### r2-a1-F015
- id: r2-a1-F015
- severity: MEDIUM
- category: underspecification
- artifact: Req L218 (FR-021)、L290 (SC-008)、L303 (SC-008 Source)；QCL L81 (CHK038)（carried: a1-F016）
- statement: FR-021 把双语表述、用户可理解性、Grounded Naming、Closed-Set Claims、临时目录/gitignore、无未展开占位符、无 active 澄清标记并列为合规维度，但「可复算判据」只写「扫描/校验读数 + 评审检查」，未指明每个读数的产出命令、哪些维度可由确定性扫描覆盖、哪些留评审；「未展开占位符」如何量化（模板骨架是否豁免）亦未定义。
- evidence: Req L218 原文；L290「新增规范正文满足双语/用户可理解性/Grounded Naming 且无 active 澄清标记或未展开占位符（… 判据：扫描输出 + 检索 + 评审；证据指针：扫描读数与评审记录）」；L303。
- propagation_surface: SC-008 验收证据 → `tasks.md` → 测试/评审

### r2-a1-F016
- id: r2-a1-F016
- severity: MEDIUM
- category: ambiguity
- artifact: Req L8 (Input)、L198 (FR-001)、L288 (SC-006)、L311 (A-01)；QCL L18 (CHK002)（carried: a1-F017）
- statement: FR-001 / SC-006 只把「用户授权原文与两条 backlog 切片原文」列为逐字承载对象，未显式声明派发简报 §1 其余行（QCL CHK002 记录 §1 另有「用户本轮已确认选择：启动 4 个并发 SDD……」一行，`cross-domain` 仅作记录）不属于承载范围；而 SC-006 判据写成「与派发简报 §1 逐字符一致」，与 FR-001 子集列举存在范围张力。同时「任何后续转述履行 Commission Fidelity」未给出可判定边界（适用对象、owner 页指针、ledger 形态、转述 vs 改写/概括的区分）。
- evidence: Req L8/L13/L16；L198「逐字承载派发简报 §1 的用户授权原文与两条 backlog 切片原文 … 任何后续转述履行 Commission Fidelity（宪法 XXV，owner `shared/definitions/commission-fidelity-definitions.md`）」；L288「与派发简报 §1 逐字符一致」；L311。
- propagation_surface: SC-006 逐字比对检查 / 评审 → `plan.md` → 证据 `test-evidence/verbatim-check.txt`

### r2-a1-F017
- id: r2-a1-F017
- severity: MEDIUM
- category: underspecification
- artifact: Req L292 (SC-010)、L305 (SC-010 Source)；QCL L85 (CHK039)（carried: a1-F018）
- statement: SC-010 断言「`path-marker`、closure verdict 与 Runtime Stack 既有规则行为不变」，但未定义回归面/比较单元（由哪些既有测试或输出作为 oracle）；SC-010 Source 仅写「既有规则回归输出」，无法复算「行为不变」。
- evidence: Req L292 原文；L305「对 48 份声明类 spec 的新校验复跑输出；未声明 legacy spec 抽样/检索；diff 检查；既有规则回归输出。」
- propagation_surface: SC-010 验收证据 / 回归测试选择 → `tasks.md` → 实现证据

### r2-a1-F018
- id: r2-a1-F018
- severity: MEDIUM
- category: underspecification
- artifact: Req L213 (FR-016)、L211 (FR-014)、L286 (SC-004)、L223-226 (显式排除项)；QCL L67 (CHK030)、L68 (CHK031)（carried: a1-F019）
- statement: FR-016 要求「本特性 diff MUST NOT 修改这些相邻点的规则段落」，但「规则段落」边界/比较单元未定义：同文件内既禁改 `create-plan/SKILL.md` 的 Phase 1 段落（L223），又须按 FR-014 编辑该文件步骤（L211）；且「零改动」的基线参照物 FR-016 未点名，SC-004 自身亦未点名基线（仅跨节取 SC-007）。
- evidence: Req L213「本特性 diff MUST NOT 修改这些相邻点的规则段落（`skills/internal/create-plan/SKILL.md` 的 Phase 1 段落、…）」；L211「`skills/internal/create-plan/SKILL.md` 步骤与 `templates/plan-template.md` MUST 在定稿前要求运行该门禁」；L286「对应 owner 规则段落零改动 … 判据：变更集检查」；L223。
- propagation_surface: 实现 diff 范围检查 / SC-004 判据 → `plan.md` → `tasks.md` 与测试

### r2-a1-F019
- id: r2-a1-F019
- severity: LOW
- category: ambiguity
- artifact: Req L205 (FR-008(d))、L200 (FR-003)、L314 (A-04)、L316 (A-06)、L107 (US2 #3)；QCL L26 (CHK007)、L35 (CHK013)（carried: a1-F020）
- statement: 两类作用域谓词缺精确定义：(1) 未声明类别按默认 `execution`「并带既有标记」中的「既有标记」未点名到具体 owner 字段/输出；(2)「声明 `**Flow Class**` 的 spec」依赖「只读声明行 / 与 `path-marker` 同口径」，但声明行的头部边界与声明值非法（如拼写错误）时算受检还是按 legacy 豁免未写明。
- evidence: Req L205「未声明按默认 `execution` 并带既有标记」；L200「任何声明 `**Flow Class**` 的 spec（execution 或 expression）」；L314「（只读声明行，与既有 `path-marker` 同口径）」；L316 / L107 同述。
- propagation_surface: `flow-class-check.py` / `validate-requirements.py` 作用域判定与 fixture → SC-002 / SC-010

### r2-a1-F020
- id: r2-a1-F020
- severity: LOW
- category: ambiguity
- artifact: Req L202 (FR-005)、L330-336 (Architecture)；QCL L29 (CHK010)（carried: a1-F021）
- statement: FR-005 要求 Architecture 的每条断言可回溯到 FR 或 SC 或显式约束，但未说明是否必须显式 ID 引用或允许评审判定；本规格自身 Architecture 三条 bullet（L334-336）无任何 FR/SC 锚点，是否满足 FR-005 无法判定。
- evidence: Req L202「若出现 Architecture 节，每条断言可回溯到 FR 或 SC 或显式约束」；L334-336 三条 bullet 无 FR-/SC- 编号。
- propagation_surface: 要求质量清单/评审判定与模板指引 → `plan.md` → 评审

### r2-a1-F021
- id: r2-a1-F021
- severity: LOW
- category: ambiguity
- artifact: Req L208 (FR-011)、L210 (FR-013)；QCL L47 (CHK022)（carried: a1-F022）
- statement: FR-013 规定 `validate-requirements.py` 的 `ref-resolvable`「MUST 覆盖场景中的 SC 引用（既有能力保持）」，FR-011 又规定 plan 门禁对「引用未定义 SC」判 blocking；二者对「requirements 场景中的未定义 SC 引用」的归属/重叠未分离。
- evidence: Req L210「既有 `validate-requirements.py` 的引用可解析检查（`ref-resolvable`）MUST 覆盖场景中的 SC 引用（既有能力保持）」；L208「引用未定义 SC … MUST 判 blocking」。
- propagation_surface: 校验器/门禁职责划分 → `plan.md` → `tasks.md` / 测试

### r2-a1-F022
- id: r2-a1-F022
- severity: LOW
- category: inconsistency
- artifact: CL L31 vs Req L209 (FR-012)、L211 (FR-014)、L317 (A-07)（carried: a1-F023）
- statement: `checklists/requirements.md` L31 仍写「具体脚本/节名细化归 plan（FR-014、FR-017）」；但 clarify 后 FR-012 已定稿节名 `## Success Criteria Acceptance Coverage`、FR-014 已定稿检查名 `sc-acceptance-coverage` 并接入 `pre-analyze-check.py`，A-07 明言「plan 阶段只定实现细节，不再决定节名或检查名」；该 checklist 句未同步。
- evidence: CL L31 原文；Req L209「节名定稿为 `## Success Criteria Acceptance Coverage`」；L211「检查名定稿为 `sc-acceptance-coverage`」；L317「plan 阶段只定实现细节，不再决定节名或检查名」。
- propagation_surface: none

### r2-a1-F023
- id: r2-a1-F023
- severity: LOW
- category: ambiguity
- artifact: Req L206 (FR-009)、L59 (现状锚点)；QCL L36 (CHK014)（carried: a1-F024）
- statement: FR-009 把 `templates/requirements-template.md` L138、`create-requirements` step 11 L119、`requirements-guidelines.md` L22/33/44、`docs/reference/commands/requirements.md` L39/70 的行号写进 MUST 条款，但未声明这些行号是 dated/as-of 锚（现状锚点节标了 dated，FR-009 未标）；上游文件在实现前变动会使条款锚点失效，且判定口径（按行号还是按内容句）不明（FR-022/SC-009 修订后进一步把改写范围「逐行限于 FR-009 列出的文件与行」绑定到这些未标 dated 的锚）。
- evidence: Req L206 原文（含全部行号）；L54/L59 的 dated 标注仅在现状锚点节；L219/L291 新措辞引用 FR-009 列出的文件与行。
- propagation_surface: `plan.md` / `tasks.md` 的编辑定位与验收扫描

## H-pass：未勾选 `[Gap]` 项处置（QCL 40 项全为 `- [ ]`；CL 0 条未勾选）

CHK004 disposition: raised-as-finding r2-a1-F013
CHK006 disposition: raised-as-finding r2-a1-F006
CHK015 disposition: raised-as-finding r2-a1-F012
CHK018 disposition: raised-as-finding r2-a1-F008
CHK029 disposition: raised-as-finding r2-a1-F014
CHK038 disposition: raised-as-finding r2-a1-F015
H-pass count: unchecked + unraised + undispositioned = 0

## Summaries

- Coverage（域内可复算）：FR 22/22 各带「可复算判据」；FR→SC 承载 22/22；SC→Acceptance Scenario 判据 10/10（20 场景均有 SC 引用，10 个 SC 均被引用）；SC→Measurement Sources 10/10；未解析引用 0；计数 6 US / 20 场景 / 15 Edge Cases / 10 显式排除项 / 3 STR / 14 A / 8 RS / 8 EP / 11 Clarification Q，与 CL、QCL 自述一致。
- Feature linkage（FI + FD）：FI L7 `Total Features: 121` = 121 数据行（末行 128）；FI L137 行 128 Status=Planned = FD L6 Planned，Name / Details / Spec Path 与 Req L20-21/L40 一致；FI 表头与 128 行、FD Last Updated / Status Tracking 均含 requirements→clarify→plan→tasks→checklist 五阶段记录；Related Feature L27-36 的 10 候选 Status 与 FI 对应行实测一致（053/069/123 Implemented；077/117/119/124/125 Ready for Review；081/084 Completed）。未发现 linkage drift。
- Checklists：QCL 40 项 CHK001…CHK040 连续、40/40 追溯锚、FR 22/22、SC 10/10、条款 34/34、primary 维度计数与 footer 一致（Clarity 11/Measurability 6/Ambiguity 5/Consistency 4/Gap 4/Completeness 3/Coverage 3/Traceability 2/Dependency 1/Conflict 1）、Gap 项 6 条已全处置；CL 17 项 `[x]` / 0 项未勾选。唯一陈旧句为 r2-a1-F022。
- Findings：23 条 — C 0 / H 1（r2-a1-F001）/ M 17（r2-a1-F002…F018）/ L 5（r2-a1-F019…F023）。
- Systemic observations：(1) 既有 MEDIUM 簇仍集中在「可判定谓词 / 验收证据形态未闭合」；(2) Round-2 新发现 r2-a1-F001 与 Round-1 已闭合的 a1-F003 同属「稳定性声明缺基线参照物」家族，说明修复只覆盖了被点名的两条声明；(3) 单一定义点声明（r2-a1-F002）与 FR-018 镜像义务的相互作用未在需求层澄清，属生成面与验收面的口径缺口。
- Verifier layer：不适用（本包为分析包，非验证器）；r2-a1-F001（HIGH）的独立验证留待编排者按口径派发。
