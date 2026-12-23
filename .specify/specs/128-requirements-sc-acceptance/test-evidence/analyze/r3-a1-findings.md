# analyze r3-a1 findings — Feature 128-requirements-sc-acceptance

- line: `128-requirements-sc-acceptance` / run: `r20261216T075252Z-128a` / package: `analyze-r3-a1` / round: analyze round 3（全量重跑；Round 2 修复触碰 3/3 域）
- read domain (read-only): `.specify/specs/128-requirements-sc-acceptance/requirements.md` (Req, 365 行)；`.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md` (CL)；`.specify/specs/128-requirements-sc-acceptance/checklists/requirements-quality-2026-12-16.md` (QCL)；`.specify/features.md` (FI)；`.specify/features/128-requirements-sc-acceptance.md` (FD)；`.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/r2-a1-findings.md`（仅作 Round-2 residue 对照，不作判定对象）
- caliber owner: `.specify/skills/internal/analyze-artifacts/{SKILL.md,references/detection-and-severity.md,references/validation-and-report.md}`
- 域外材料（plan / tasks / contracts / owner 页）一律标 `cross-domain`；仅作指针解析与术语对齐核对，不作域外制品判定依据；本包只读，不修改任何既有文件。

## Round-2 修复点复核（repair-r2：冻结基线参照物与 owner 指针）

- **参照物绑定（r2-a1-F001 原缺口）→ 已闭合**：Req L156（US5 #3）、L216（FR-019）、L249（RS-001）、L271（EP-006）、L287（SC-005）、L300（SC-005 Source）六处一致绑定「冻结基线 = implement 阶段入口（首次实现编辑前）由 implement 阶段执行者经 `scripts/bash/run-tests.sh` 捕获、落盘规格目录下 `baseline-failed.txt`；比较形态 `comm -13 baseline current`；捕获后 MUST NOT 重取；参照状态 = implement 阶段入口未编辑树」。
- **owner 指针可解析（cross-domain 指针核对）**：`.specify/skills/internal/implement-feature/SKILL.md` 存在，L201–209 的 `**Test runs — the runner is the only entry**` 段（本文件 L294 自引 `§ Test runs`）载有 `--names-out <spec-dir>/baseline-failed.txt` 与 `comm -13 baseline current`；`.specify/shared/guidelines/test-execution-efficiency.md` 存在，L76 `## 测量的四个锚点`、L102 `## 测量的取舍：一次执行，一份证据` 两个被引锚点在位。
- **与两槽位测试预算 owner 一致 → 不一致（新发现 r3-a1-F001）**：两槽位预算唯一 owner `.specify/skills/sdd-loop-driver/references/efficiency-model.md` §2 规定 `baseline` 槽位是**全量** `run-tests.sh --full --names-out <spec-dir>/baseline-failed.txt`，并声明 `<spec-dir>/baseline-failed.txt` 拼写的唯一 owner 为 §2 本身；Req 写成「按**定向相关套件**的同一选择（same selection）实测捕获」并把「制品路径」owner 指给 implement-feature § Test runs，且全文未引用 efficiency-model §2。

## Round-2 residue dispositions（23 条）

| Round-2 | disposition | 理由 / 证据 | Round-3 id |
|---------|-------------|-------------|------------|
| r2-a1-F001 | fixed | Req L156/L216/L249/L271/L287/L300 已绑定基线参照物、比较形态与 owner 指针（见上）；残余口径偏差另立新发现 r3-a1-F001 | —（新 r3-a1-F001） |
| r2-a1-F002 | deferred | 定义点计数未排除镜像，Req L139/L214/L286/L291 未改 | r3-a1-F002 |
| r2-a1-F003 | deferred | `--lookup` vs `--action lookup` 未对账（Req L207 / L272 / L297 / L362） | r3-a1-F003 |
| r2-a1-F004 | deferred | 消费面粒度三写未改（Req L203 / L214 / L291） | r3-a1-F004 |
| r2-a1-F005 | deferred | 非空/`None` 谓词未定义（Req L200 / L179 / L313） | r3-a1-F005 |
| r2-a1-F006 | deferred | 三节标题语法不一致未改（Req L199–L202 / L342–L344） | r3-a1-F006 |
| r2-a1-F007 | deferred | 场景行语法与引用 token 边界未定义（Req L208 / L210 / L185 / L90） | r3-a1-F007 |
| r2-a1-F008 | deferred | 空验证路径/证据失败类与「空场景」谓词未补（Req L208–L209 / L186） | r3-a1-F008 |
| r2-a1-F009 | deferred | 未声明 plan 受检与「类中立」含义未写明（Req L208 / L211 / L285） | r3-a1-F009 |
| r2-a1-F010 | deferred | FR-015 测试矩阵 (a)–(f) 未含三条边界（Req L212 / L184–L186） | r3-a1-F010 |
| r2-a1-F011 | deferred | Open Questions 零问形态/自身 L328 不合字面/Q-NN 空间未改（Req L201 / L326–L328 / L348–L365） | r3-a1-F011 |
| r2-a1-F012 | deferred | 样例判定「清单」身份与记录落点未点名（Req L207 / L284 / L107） | r3-a1-F012 |
| r2-a1-F013 | deferred | FR-002 未载「禁判据表/how-to-decide」禁令（Req L199 / L203） | r3-a1-F013 |
| r2-a1-F014 | deferred | 下游分发验证仍只点名两份模板（Req L215 / L287 vs L52） | r3-a1-F014 |
| r2-a1-F015 | deferred | FR-021 合规读数命令/维度映射未写明（Req L218 / L290 / L303） | r3-a1-F015 |
| r2-a1-F016 | deferred | FR-001/SC-006 逐字范围与 Commission Fidelity 边界未改（Req L8 / L198 / L288 / L311） | r3-a1-F016 |
| r2-a1-F017 | deferred | SC-010「既有规则行为不变」回归 oracle 未定义（Req L292 / L305） | r3-a1-F017 |
| r2-a1-F018 | deferred | FR-016「规则段落」边界与基线参照物未改（Req L213 / L211 / L286 / L223–L226） | r3-a1-F018 |
| r2-a1-F019 | deferred | 「既有标记」字段与声明行头部边界未点名（Req L205 / L200 / L314 / L316 / L107） | r3-a1-F019 |
| r2-a1-F020 | deferred | Architecture 断言可回溯形态与自身 L334–L336 无锚点未改（Req L202 / L330–L336） | r3-a1-F020 |
| r2-a1-F021 | deferred | `ref-resolvable` 与 plan 门禁未定义 SC 归属未分离（Req L208 / L210） | r3-a1-F021 |
| r2-a1-F022 | deferred | CL L31 仍写「具体脚本/节名细化归 plan（FR-014、FR-017）」 | r3-a1-F022 |
| r2-a1-F023 | deferred | FR-009 行号锚未声明 dated/as-of（Req L206 vs L54/L59） | r3-a1-F023 |

残差计数：fixed 1 / deferred 22 / rejected 0。

## Findings

### r3-a1-F001
- id / severity / category: `r3-a1-F001` | HIGH | inconsistency
- artifact: Req L156（US5 #3）、L216（FR-019）、L249（RS-001）、L271（EP-006）、L287（SC-005）、L300（SC-005 Source）；`cross-domain`: `.specify/skills/sdd-loop-driver/references/efficiency-model.md` §2（L83 起；表 L91–L92、L94「证据路径拼写（本节唯一 owner）」）、`.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` L192
- statement: repair-r2 把冻结基线绑为「implement 阶段入口由 implement 阶段执行者经 run-tests.sh 按**定向相关套件**的同一选择（same selection）实测捕获、落盘规格目录下 `baseline-failed.txt`」，并把「捕获旗标 `--names-out`、制品路径与比较形态 `comm -13 baseline current`」的 owner 指为 implement-feature § Test runs；但两槽位测试预算 owner（efficiency-model §2）规定 `baseline` 槽位是**全量**运行 `run-tests.sh --full --names-out <spec-dir>/baseline-failed.txt`（implement 起点、首个任务前）且声明 `<spec-dir>/baseline-failed.txt` 路径拼写的唯一 owner 为 §2 本身；requirements 未引用该 owner，「定向相关套件」与 owner「全量」冲突，路径 owner 归属未对齐——SC-005 的「零新增失败」基线口径与 owner 不一致（round-2 修复引入的新发现）。
- evidence: Req L216 原文「按定向相关套件的同一选择（same selection）实测捕获…制品路径与比较形态 `comm -13 baseline current` 的 owner = `.specify/skills/internal/implement-feature/SKILL.md` § Test runs」；L287/L300 同述「定向相关套件…相对冻结基线」；`grep -n '全量' requirements.md` 无测试基线全量表述，`grep -n 'efficiency-model\|两槽位' requirements.md` 0 命中。cross-domain 核对：efficiency-model.md §2 表 `baseline | implement 起点（首个任务前） | run-tests.sh --full --names-out <spec-dir>/baseline-failed.txt`；同节「证据路径拼写（本节唯一 owner）：两个槽位名单文件的唯一拼写是 `<spec-dir>/baseline-failed.txt` 与 `<spec-dir>/final-failed.txt`」；dispatch-recipes.md L192「`baseline` E2 行…（`run-tests.sh --names-out` 全量、名称级失败名单），implement 内不再运行第二次全量」。
- propagation_surface: `SC-005` 冻结基线 `comm -13` 验收判据 → `plan.md` / `tasks.md` → implement 测试证据与两槽位预算台账/审计

### r3-a1-F002
- id / severity / category: `r3-a1-F002` | MEDIUM | ambiguity（carried r2-a1-F002）
- artifact: Req L139（US4 #2）、L214（FR-017）、L286（SC-004）、L291（SC-009）vs L215（FR-018）；QCL L72（CHK032）
- statement: 「每条新规则仓内定义点计数 = 1」以「仓内 / 全仓检索」为判据，但未排除 FR-018 强制投影的 `.specify/` 镜像（源 + 镜像天然 ≥ 2），也未定义「定义点」检索范围，SC-004/SC-009 的定义点计数判据不可判定。
- evidence: Req L139「全仓检索…每条新规则定义点计数 = 1」；L214「每条新规则仓内定义点计数 = 1」；L286、L291 同述；L215「同步到 `.specify/` 镜像（逐字节一致，不手改镜像）」；`grep -n '定义点' requirements.md` 无排除镜像语句；QCL CHK032（L72）同述。
- propagation_surface: SC-004 / SC-009 定义点检索判据 → `plan.md` → `tasks.md` 与守卫测试

### r3-a1-F003
- id / severity / category: `r3-a1-F003` | MEDIUM | inconsistency（carried r2-a1-F003）
- artifact: Req L207（FR-010）vs L272（EP-007）、L297（SC-002 Source）、L362（Clarifications）
- statement: 同一引擎 `flow-class-check.py` 的调用旗标写两种形态：FR-010 写 `--lookup`，EP-007 / SC-002 Source / Clarifications 写 `--action lookup`；未对账，按 FR-010 字面撰写测试可能调用不存在旗标。
- evidence: `grep -n 'flow-class-check.py' requirements.md` → L207（`--lookup`）、L254/L336 仅点名脚本、L272/L297/L362（`--action lookup`）；逐字对照 L207 与 L272。
- propagation_surface: `plan.md` → `tasks.md` → 类别解析调用点实现与 SC-002 证据

### r3-a1-F004
- id / severity / category: `r3-a1-F004` | MEDIUM | inconsistency（carried r2-a1-F004）
- artifact: Req L203（FR-006）、L214（FR-017）、L291（SC-009）；QCL L36（CHK014）、L73（CHK033）
- statement: 同一对象「消费面正文」的允许粒度三写：FR-006 允许「指针或简短摘要引用 owner，MUST NOT 复制别处规则正文」；FR-017 要求「以路径引用，不复制规则表或枚举」；SC-009 要求「只引用 owner 路径」；「简短摘要」是否允许及其边界未定义。
- evidence: Req L203、L214、L291 原文；QCL CHK014（L36）、CHK033（L73）。
- propagation_surface: `plan.md` 消费面编辑清单 → `tasks.md` → SC-009 文本相似/指针断言

### r3-a1-F005
- id / severity / category: `r3-a1-F005` | MEDIUM | ambiguity（carried r2-a1-F005）
- artifact: Req L200（FR-003）、L179（Edge Cases）、L313（A-03）；QCL L24（CHK005）
- statement: FR-003 判据「至少含一条非空条目，或显式写 `None`」未定义可判定谓词：何谓「非空」（纯空白行、HTML 注释、围栏代码块是否剥离）、`None` 是否必须独占（能否与条目并存、大小写、列表前缀 `- None` 是否接受）、空节判定是否剥离注释/代码块。
- evidence: Req L200「且至少含一条非空条目，或显式写 `None`」；L179、L313 同述；QCL CHK005（L24）。
- propagation_surface: `scripts/python/validate-requirements.py` 实现与 `tests/contract` fixture → SC-001 / SC-010

### r3-a1-F006
- id / severity / category: `r3-a1-F006` | MEDIUM | inconsistency（carried r2-a1-F006）
- artifact: Req L199–L202（FR-002..FR-005）、L342–L344（STR-001..STR-003）；QCL L25（CHK006）
- statement: 三节标题语法不一致：FR-003 与 FR-004 定义「H2 或 H3 标题，标题文本以 … 开头」，FR-005（Architecture）无任何标题层级/前缀规则；Shared Strings 钉住的 canonical 字面量均为 H2，H3 变体与「以…开头」同义扩展关系未定义，模板结构断言无法按同一规则覆盖三节。
- evidence: Req L200「（H2 或 H3 标题，标题文本以 `Assumptions` 开头）」；L201 同构（`Open Questions`）；L202 无层级/前缀字样；L342–L344 字面量均为 `## …`；QCL CHK006（L25）。
- propagation_surface: 模板结构断言/测试 → `plan.md` → `tasks.md` / 实现与评审

### r3-a1-F007
- id / severity / category: `r3-a1-F007` | MEDIUM | ambiguity（carried r2-a1-F007）
- artifact: Req L208（FR-011）、L210（FR-013）、L185（Edge Cases）、L90（US1 #3）；QCL L42（CHK017）
- statement: 覆盖来源 (a)「`**Acceptance Scenarios**` 块中某条场景行显式引用该 `SC-NNN`」未定义场景行语法、引用 token 边界（`SC-0010` 误命中、反引号/括号包裹、一行多引用如 `SC-001、SC-002`）与多块定位；确定性门禁判决依赖这些解析选择（本规格自身场景行即含多引用形态）。
- evidence: Req L208 原文；L210「要求场景行显式引用其所覆盖的 `SC-NNN`」；L185「仅散文提及…不构成结构性覆盖链接」；L90 同述；本规格 L138–L139、L170–L172 场景行含「判据：SC-…、SC-…」多引用；QCL CHK017（L42）。
- propagation_surface: plan 阶段门禁解析规则 → `pre-analyze-check.py` 实现与 fixture 测试（SC-003）

### r3-a1-F008
- id / severity / category: `r3-a1-F008` | MEDIUM | underspecification（carried r2-a1-F008）
- artifact: Req L208（FR-011）、L209（FR-012）、L186（Edge Cases）；QCL L43（CHK018）
- statement: FR-012 把「验证路径/证据」列为映射行第三列，但 FR-011 / FR-012 / Edge Cases 只枚举「空场景 / 未知 SC / 遗漏 SC」为失败类，未把「验证路径/证据单元为空」列为 blocking 失败类；「空场景」可判定谓词（纯空白、`-` / `--` / `—` 占位符）亦未定义。
- evidence: Req L209「…→ 验证路径/证据；空场景、未知 SC、遗漏 SC 均为可判定失败」；L208 失败类仅列「SC 缺链接、引用未定义 SC、或场景为空」；L186「任一行空场景/未知 SC 判失败」；QCL CHK018（L43）。
- propagation_surface: plan 阶段门禁实现与 fixture → SC-003 验收证据

### r3-a1-F009
- id / severity / category: `r3-a1-F009` | MEDIUM | ambiguity（carried r2-a1-F009）
- artifact: Req L208（FR-011）、L211（FR-014）、L285（SC-003）；QCL L45（CHK020）
- statement: FR-011 将门禁适用写成「对所有声明类（execution 与 expression）同等适用」，FR-014 无条件接入 `pre-analyze-check.py --stage plan`；未声明 `**Flow Class**` 的新 plan（按 FR-008(d) 默认 execution）是否受检未写明；「类中立」是「不读类别」还是「读类别后套同规则」亦未定义。
- evidence: Req L208「并对所有声明类（execution 与 expression）同等适用」；L211 无类别条件；L285「execution 与 expression 两类 plan 均判」；QCL CHK020（L45）。
- propagation_surface: 门禁作用域实现与测试 fixture → SC-003

### r3-a1-F010
- id / severity / category: `r3-a1-F010` | MEDIUM | coverage-gap（carried r2-a1-F010）
- artifact: Req L212（FR-015）、L184–L186（Edge Cases）、L208（FR-011）；QCL L44（CHK019）
- statement: FR-015 最低测试矩阵 (a)–(f) 未覆盖 FR-011 / Edge Cases 已声明的三条规范边界：无 SC 定义时零未覆盖项（不虚构失败）、仅散文提及不构成链接、同一 SC 多行均须有效（任一行无效即失败）；这些行为是否属强制测试义务从 FR-015 不可判定。
- evidence: Req L212「至少覆盖 (a)…(f)」；L184「门禁对空 SC 集不产生未覆盖项（不虚构失败）」；L185「仅散文提及…仍判未覆盖」；L186「同一 SC 多行均须指向有效场景；任一行空场景/未知 SC 判失败」；QCL CHK019（L44）。
- propagation_surface: 守卫测试矩阵 → `tasks.md` → 实现证据（SC-003）

### r3-a1-F011
- id / severity / category: `r3-a1-F011` | MEDIUM | inconsistency（carried r2-a1-F011）
- artifact: Req L201（FR-004）、L326–L328（Open Questions）、L348–L365（Clarifications）；QCL L28（CHK009）
- statement: FR-004 要求 Open Questions「存在时条目 MUST 带稳定 ID（`Q-NN`）与处置（`deferred` 附归属/时机，或 `resolved` 指向 `## Clarifications` 行）」，但未定义零问题的空节形态（对比 Assumptions 有显式 `None`）；本规格自身 `## Open Questions` 唯一 bullet（L328）无 `Q-NN`、无处置字段，按 FR-004 字面及拟增清单项「每条带处置」无法判定合规；`Q-NN` 编号空间与 `## Clarifications` 裸 `Q:` 行（L352–L365）是否共用亦未定义。
- evidence: Req L201 原文；L328「无阻塞项：本阶段全部开放点已在 § Assumptions 裁决；… 若有非阻塞后续问题可登记于此节（带 ID 与处置）。」；L352–L365 为 `- Q: … → A: …` 裸行；QCL CHK009（L28）。
- propagation_surface: 模板结构断言 / 要求质量清单 / 评审规则；本规格自身 SC-001 验收

### r3-a1-F012
- id / severity / category: `r3-a1-F012` | MEDIUM | underspecification（carried r2-a1-F012）
- artifact: Req L207（FR-010）、L284（SC-002）、L107（US2 #3）；QCL L37（CHK015）
- statement: FR-010 / SC-002 要求「execution 类样例按清单判通过、expression 类样例按清单判不通过」，但未点名所指「清单」是哪一份、由哪一条判据决定通过与否、判定记录落在何处（证据指针仅写「测试输出与评审记录」）；测试承担结构断言还是人工判定亦未明确。
- evidence: Req L207「一个 execution 类样例…按清单判通过…（语义项由 checklist/评审判定并在测试/评审记录留证）」；L284、L107 同述；QCL CHK015（L37）。
- propagation_surface: 契约测试与评审证据 → `tasks.md` → SC-002 验收

### r3-a1-F013
- id / severity / category: `r3-a1-F013` | MEDIUM | underspecification（carried r2-a1-F013）
- artifact: Req L199（FR-002）、L203（FR-006）；QCL L23（CHK004）
- statement: FR-002 对新增模板指引的禁令只写「不预填真实内容、不删除或改写既有章节标题」；保住 `test_flow_class_spec_declaration.py` 模板中立性 pin 所需的「不得含判据表 / how-to-decide 文字」禁令在需求正文缺位，只能从 FR-006「既有契约测试…… MUST 保留」间接推断，读者无法凭需求正文判定新指引内容是否违禁。
- evidence: Req L199 原文；L203「既有契约测试钉住的步骤/措辞（… `test_flow_class_spec_declaration.py` 的声明行位置/占位形态 …）MUST 保留」；QCL CHK004（L23）。
- propagation_surface: 模板指引文本与结构测试 → `tasks.md` → SC-001 证据

### r3-a1-F014
- id / severity / category: `r3-a1-F014` | MEDIUM | coverage-gap（carried r2-a1-F014）
- artifact: Req L215（FR-018）、L287（SC-005）、L52（Overview）；QCL L63（CHK029）
- statement: FR-018 / SC-005 的下游分发验证只点名两份更新模板进入 fresh `specify init` fixture；其余被触碰的镜像面（`shared/` 规则页与 workflow、`skills/`、`scripts/`、声明层 fact）是否也在下游分发义务内、以何种 fixture/断言验证均未写明，与 Overview L52「经既有镜像与分发机制到达下游与 live 副本」的宽表述不对称。
- evidence: Req L215「更新后的 `templates/requirements-template.md` 与 `templates/plan-template.md` 经既有 `specify init` 复制路径到达下游项目」；L287「fresh `specify init` fixture 收到更新后的两份模板」；L52「经既有镜像与分发机制到达下游与 live 副本」；QCL CHK029（L63）。
- propagation_surface: 分发 fixture / 验证任务 → `tasks.md` → SC-005 证据

### r3-a1-F015
- id / severity / category: `r3-a1-F015` | MEDIUM | underspecification（carried r2-a1-F015）
- artifact: Req L218（FR-021）、L290（SC-008）、L303（SC-008 Source）；QCL L81（CHK038）
- statement: FR-021 把双语表述、用户可理解性、Grounded Naming、Closed-Set Claims、临时目录/gitignore、无未展开占位符、无 active 澄清标记并列为合规维度，但「可复算判据」只写「扫描/校验读数 + 评审检查」，未指明每个读数的产出命令、哪些维度可由确定性扫描覆盖、哪些留评审；「未展开占位符」如何量化（模板骨架是否豁免）亦未定义。
- evidence: Req L218 原文；L290「…判据：扫描输出 + 检索 + 评审；证据指针：扫描读数与评审记录」；L303；QCL CHK038（L81）。
- propagation_surface: SC-008 验收证据 → `tasks.md` → 测试/评审

### r3-a1-F016
- id / severity / category: `r3-a1-F016` | MEDIUM | ambiguity（carried r2-a1-F016）
- artifact: Req L8（Input）、L198（FR-001）、L288（SC-006）、L311（A-01）；QCL L18（CHK002）
- statement: FR-001 / SC-006 只把「用户授权原文与两条 backlog 切片原文」列为逐字承载对象，未显式声明派发简报 §1 其余行（QCL CHK002 记录 §1 另有「用户本轮已确认选择：启动 4 个并发 SDD……」一行，`cross-domain` 仅作记录）不属于承载范围；SC-006 判据写成「与派发简报 §1 逐字符一致」，与 FR-001 子集列举存在范围张力；「任何后续转述履行 Commission Fidelity」未给出可判定边界（适用对象、owner 页指针、ledger 形态、转述 vs 改写/概括区分）。
- evidence: Req L8/L13/L16；L198 原文；L288 原文；L311 原文；QCL CHK002（L18）。
- propagation_surface: SC-006 逐字比对检查 / 评审 → `plan.md` → 证据 `test-evidence/verbatim-check.txt`

### r3-a1-F017
- id / severity / category: `r3-a1-F017` | MEDIUM | underspecification（carried r2-a1-F017）
- artifact: Req L292（SC-010）、L305（SC-010 Source）；QCL L85（CHK039）
- statement: SC-010 断言「`path-marker`、closure verdict 与 Runtime Stack 既有规则行为不变」，但未定义回归面/比较单元（由哪些既有测试或输出作为 oracle）；SC-010 Source 仅写「既有规则回归输出」，无法复算「行为不变」。
- evidence: Req L292 原文；L305「对 48 份声明类 spec 的新校验复跑输出；未声明 legacy spec 抽样/检索；diff 检查；既有规则回归输出。」；QCL CHK039（L85）。
- propagation_surface: SC-010 验收证据 / 回归测试选择 → `tasks.md` → 实现证据

### r3-a1-F018
- id / severity / category: `r3-a1-F018` | MEDIUM | underspecification（carried r2-a1-F018）
- artifact: Req L213（FR-016）、L211（FR-014）、L286（SC-004）、L223–L226（显式排除项）；QCL L67（CHK030）、L68（CHK031）
- statement: FR-016 要求「本特性 diff MUST NOT 修改这些相邻点的规则段落」，但「规则段落」边界/比较单元未定义：同文件内既禁改 `create-plan/SKILL.md` 的 Phase 1 段落（L223），又须按 FR-014 编辑该文件步骤（L211）；「零改动」的基线参照物 FR-016 未点名，SC-004 亦未点名基线（仅跨节取 SC-007）。
- evidence: Req L213「…（`skills/internal/create-plan/SKILL.md` 的 Phase 1 段落、…）」；L211「`skills/internal/create-plan/SKILL.md` 步骤与 `templates/plan-template.md` MUST 在定稿前要求运行该门禁」；L286；L223；QCL CHK030（L67）、CHK031（L68）。
- propagation_surface: 实现 diff 范围检查 / SC-004 判据 → `plan.md` → `tasks.md` 与测试

### r3-a1-F019
- id / severity / category: `r3-a1-F019` | LOW | ambiguity（carried r2-a1-F019）
- artifact: Req L205（FR-008(d)）、L200（FR-003）、L314（A-04）、L316（A-06）、L107（US2 #3）；QCL L26（CHK007）、L35（CHK013）
- statement: 两类作用域谓词缺精确定义：(1) 未声明类别按默认 `execution`「并带既有标记」中的「既有标记」未点名到具体 owner 字段/输出；(2)「声明 `**Flow Class**` 的 spec」依赖「只读声明行 / 与 `path-marker` 同口径」，但声明行的头部边界与声明值非法（如拼写错误）时算受检还是按 legacy 豁免未写明。
- evidence: Req L205「未声明按默认 `execution` 并带既有标记」；L200；L314「（只读声明行，与既有 `path-marker` 同口径）」；L316、L107 同述；QCL CHK007（L26）、CHK013（L35）。
- propagation_surface: `flow-class-check.py` / `validate-requirements.py` 作用域判定与 fixture → SC-002 / SC-010

### r3-a1-F020
- id / severity / category: `r3-a1-F020` | LOW | ambiguity（carried r2-a1-F020）
- artifact: Req L202（FR-005）、L330–L336（Architecture）；QCL L29（CHK010）
- statement: FR-005 要求 Architecture 的每条断言可回溯到 FR 或 SC 或显式约束，但未说明是否必须显式 ID 引用或允许评审判定；本规格自身 Architecture 三条 bullet（L334–L336）无任何 FR/SC 锚点，是否满足 FR-005 无法判定。
- evidence: Req L202「若出现 Architecture 节，每条断言可回溯到 FR 或 SC 或显式约束」；L334–L336 三条 bullet 无 FR-/SC- 编号；QCL CHK010（L29）。
- propagation_surface: 要求质量清单 / 评审判定与模板指引 → `plan.md` → 评审

### r3-a1-F021
- id / severity / category: `r3-a1-F021` | LOW | ambiguity（carried r2-a1-F021）
- artifact: Req L208（FR-011）、L210（FR-013）；QCL L47（CHK022）
- statement: FR-013 规定 `validate-requirements.py` 的 `ref-resolvable`「MUST 覆盖场景中的 SC 引用（既有能力保持）」，FR-011 又规定 plan 门禁对「引用未定义 SC」判 blocking；二者对「requirements 场景中的未定义 SC 引用」的归属/重叠未分离。
- evidence: Req L210「既有 `validate-requirements.py` 的引用可解析检查（`ref-resolvable`）MUST 覆盖场景中的 SC 引用（既有能力保持）」；L208「引用未定义 SC … MUST 判 blocking」；QCL CHK022（L47）。
- propagation_surface: 校验器/门禁职责划分 → `plan.md` → `tasks.md` / 测试

### r3-a1-F022
- id / severity / category: `r3-a1-F022` | LOW | inconsistency（carried r2-a1-F022）
- artifact: CL L31 vs Req L209（FR-012）、L211（FR-014）、L317（A-07）
- statement: `checklists/requirements.md` L31 仍写「具体脚本/节名细化归 plan（FR-014、FR-017）」；但 clarify 后 FR-012 已定稿节名 `## Success Criteria Acceptance Coverage`、FR-014 已定稿检查名 `sc-acceptance-coverage` 并接入 `pre-analyze-check.py`，A-07 明言「plan 阶段只定实现细节，不再决定节名或检查名」；该 checklist 句未同步。
- evidence: CL L31 原文；Req L209、L211、L317 原文。
- propagation_surface: none

### r3-a1-F023
- id / severity / category: `r3-a1-F023` | LOW | ambiguity（carried r2-a1-F023）
- artifact: Req L206（FR-009）、L59（现状锚点）；QCL L36（CHK014）
- statement: FR-009 把 `templates/requirements-template.md` L138、`create-requirements` step 11 L119、`requirements-guidelines.md` L22/33/44、`docs/reference/commands/requirements.md` L39/70 的行号写进 MUST 条款，但未声明这些行号是 dated/as-of 锚（现状锚点节 L54/L59 标了 dated，FR-009 未标）；上游文件在实现前变动会使条款锚点失效，且判定口径（按行号还是按内容句）不明（FR-022/SC-009 又将改写范围逐行限于 FR-009 列出的文件与行）。
- evidence: Req L206 原文（含全部行号）；L54/L59 的 dated 标注仅在现状锚点节；L219/L291 引用 FR-009 所列文件与行；QCL CHK014（L36）。
- propagation_surface: `plan.md` / `tasks.md` 的编辑定位与验收扫描

## H-pass：未勾选 `[Gap]` 项处置（QCL 40 项全为 `- [ ]`；CL 0 条未勾选）

CHK004 disposition: raised-as-finding r3-a1-F013
CHK006 disposition: raised-as-finding r3-a1-F006
CHK015 disposition: raised-as-finding r3-a1-F012
CHK018 disposition: raised-as-finding r3-a1-F008
CHK029 disposition: raised-as-finding r3-a1-F014
CHK038 disposition: raised-as-finding r3-a1-F015
H-pass count: unchecked + unraised + undispositioned = 0

## Summaries

- Coverage（域内可复算）：FR 22/22 各带「可复算判据」且均引用至少一个 SC；FR→SC 22/22；SC→Acceptance Scenario 10/10（20 场景均有 SC 引用，10 SC 均被引用）；SC→Measurement Sources 10/10；STR 3/3 定义且 `[[STR-NNN]]` 无未解析引用；FR/SC id 唯一连续（22/22、10/10）；计数 6 US / 20 场景 / 15 Edge Cases / 10 显式排除项 / 3 STR / 14 A / 8 RS / 8 EP / 11 Clarification Q，与 CL、QCL 自述一致（`requirements.md` wc -l 365；validator 式换行切分 366 行，非冲突）。
- Feature linkage（FI + FD）：FI L7 `Total Features: 121` = 121 数据行（末行 128）；FI L137 行 128 Status=Planned = FD L6 Planned；Name / Details / Spec Path 与 Req L20–L21/L40 一致；FI 表头 Last Updated、128 行与 FD Last Updated / Status Tracking 均录至 checklist 阶段；Related Feature L27–L36 的 10 候选 Status 与 FI 对应行实测一致（053/069/123 Implemented；077/117/119/124/125 Ready for Review；081/084 Completed）。未发现 linkage drift。
- Checklists：QCL 40 项 CHK001…CHK040 连续、40/40 `- [ ]`、6 条 Gap 项全处置；CL 17 项 `[x]` / 0 项未勾选。唯一陈旧句为 r3-a1-F022。
- Findings：23 条 — C 0 / H 1（r3-a1-F001，Round-3 新发现：repair-r2 与两槽位测试预算 owner 不一致）/ M 17（r3-a1-F002…F018，均 carried r2）/ L 5（r3-a1-F019…F023，均 carried r2）。
- Round-2 residue：fixed 1（r2-a1-F001）/ deferred 22（r2-a1-F002…F023）/ rejected 0。
- Systemic observations：(1) repair-r2 补齐了「冻结基线参照物」，但未把要求文本对齐到该对象真正的口径 owner（两槽位测试预算），形成 owner/口径冲突；(2) 既有 MEDIUM 簇仍集中在「可判定谓词 / 验收证据形态未闭合」（定义点计数、标题语法、token 边界、空单元谓词）；(3) 自指合规缺口仍在（本规格 Open Questions L328 对 FR-004 字面不合规；Architecture L334–L336 对回溯要求无锚点）。
- Verifier layer：不适用（本包为分析包，非验证器）；r3-a1-F001（HIGH）的独立验证留待编排者按口径派发。
