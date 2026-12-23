# Contract: Delegation forms, selection criteria, input and output contracts（C-13…C-24）

**Scope**: 两种封闭实现形态 [[STR-002]]/[[STR-003]] 与选择判据、内联理由码闭集与拒绝语义、两形态等价/差异矩阵、复用既有信封的输入载荷边界、持久化落点、结构化回传与失败传播、内联保留义务，以及「不得另起第二载荷 schema」的判定。
**Owner note**: 术语与闭集含义的 owner 是 `shared/definitions/skill-delegation-definitions.md`；本契约把 requirements FR-006…FR-015 落为可判定条款。角色协议、快速失败、确认门、结算值集与 STATE-SYNC 语义均按既有 owner 指针读取，不复述。

## 1. 两种形态与选择判据

- **C-13**: 委派形态闭集恰为 [[STR-002]]（`isolated-subagent`，通常形态）与 [[STR-003]]（`inline-session`，当前 agent 与当前 session 内直接调用形态），大小写敏感、逐字记录于调用者结果/回传；每次委派恰选其一并记录所选形态；MUST NOT 发明第三形态或隐含形态；两值 MUST NOT 由任何技能或配置扩展。owner 文档单一声明并解释两值。(FR-006, SC-002)
- **C-14**: 通常形态 [[STR-002]] MUST 以独立子代理调用被委派技能：一次新的、隔离上下文的 Agent Execution，以目标技能的 `SKILL.md` 为唯一有界任务权威；经既有派发承载落地（同族 fork 承载 / 异构 subprocess 承载；native 仅按既有单派发规则；宿主 in-process subagent 路径 MUST NOT 作为并发承载；session-creation API 不是承载）；载荷携带七字段下行、四注入与 workdir harness 三件套；父层按既有 Termination 契约结算该次尝试并仅消费完整回传；MUST NOT 新增派发机制、调度器或队列。(FR-007, SC-002, SC-003)
- **C-15**: 形态选择规则可判定：当职责可由有界载荷表达且存在合法隔离承载时 MUST 选择 [[STR-002]]；仅当至少一个封闭理由成立时才 MAY 选择 [[STR-003]]；「省事 / 更快 / 简单 / 成本」或闭合集之外的理由、或无理由编码的内联选择 MUST 被拒绝并具名为非法内联理由，不得静默降级为内联；`no-isolated-carrier` MUST 以既有载体能力探针或宿主能力读数为据（不凭断言）；被拒绝的内联请求 MUST NOT 被静默降级或改写成合法理由。owner 文档给出可判定选择规则与非法理由拒绝语义。(FR-008, SC-002)
- **C-16**: 特殊形态 [[STR-003]] 的封闭理由集恰为 [[STR-004]]（`session-bound-context`）、[[STR-005]]（`no-isolated-carrier`）、[[STR-006]]（`interactive-continuity`）三者，仅在至少一个理由成立时成立并记录于调用者结果；该形态在当前 agent/session 内同步读取并遵照被委派技能 `SKILL.md` 执行，无独立上下文、无并发、共享会话预算与写作用域；MUST NOT 承载 N≥2 并发或 SDD 运行；MUST NOT 伪造派发边、结算值或 harness 回执；理由码与形态 MUST 可在复核时重新判定；两闭集 MUST NOT 由任何技能或配置扩展；`no-isolated-carrier` 沿用既有 virtual 降级语义并以既有载体能力探针/宿主能力读数为据；`inline-session` 严格串行、永不计入并发承载、并发槽位或 reserve。(FR-009, SC-002)
- **C-17**: owner 文档含两形态等价面与差异面矩阵：等价面至少覆盖委派语义定义、输入/输出契约义务、身份与归属（后处理记账）、失败与异常传播、声明与动态触发、后处理责任（六项，两形态相同）；差异面至少逐项声明上下文继承、权限与写范围、可见性、失败回传通道、记账身份、并发、嵌套约束（七维），取值与 requirements § 两形态等价面与差异面表一致（隔离=独立上下文/声明 workdir 或独立 worktree/既有派发记录或产物三元组/Termination 结算与 uplink/独立 `unit_id`+共享 run/可作并发单元且 N≥2 须合法进程承载/角色边链；内联=共享当前会话上下文与预算/调用者会话作用域不得越界/会话内联活动/直接返回 fail-closed 无结算边/同链单元身份+共享 run/严格串行不计并发/会话内链）。消费者按指针引用矩阵、不复述。(FR-010, SC-002)

## 2. 输入契约

- **C-18**: 委派输入 MUST 由既有信封组成、不得另起第二套载荷 schema；至少包含：目标技能引用（经 `skill-reference-definitions.md` 归一化）、有界职责与任务边界、权威文档/简报、参数与上下文、调用者与链身份（C-25）、写线/写域与并发声明、回传契约与返回通道、适用的决策块（`decision-definitions.md` § 传递与实施）、快速失败条款与四注入（快速失败、并发义务、报告义务、再锚定锚摘要），以及隔离形态的 workdir harness 三件套；语义组成为既有阶段三段骨架（背景与权威文档 / 执行要求 / 完成尾标与回传契约）与命令→技能模板 `Inputs`/`Outputs` 字段的等价组合；任一必需字段缺失即阻断派发。owner 文档的输入字段表逐字段给出其既有 owner 指针。(FR-011, SC-003)
- **C-19**: 持久化输入/输出与临时文件 MUST 落在既有受制裁位置（目标项目 workdir、spec 目录、证据目录、受制裁临时根等），MUST NOT 新建存储根、第二状态面或把状态数据放进技能包；临时材料遵守临时目录纪律（已忽略的受制裁根）与 gitignore 纪律；技能状态与 policy 边界沿用 `stateful-skill-definitions.md` 与 `mechanism-policy-definitions.md`。owner 文档给出该落点规则。(FR-012, SC-003)
- **C-20**: 「无第二载荷 schema」可判定：owner 文档输入载荷的每一语义字段 MUST 指向既有信封字段（三段骨架 / 命令→技能模板字段 / 七字段下行 / 四注入 / workdir harness 三件套 / 决策块），且 MUST NOT 定义新的载荷 schema 文件、键集清单或第二信封；守卫以 owner 文档字段表的 owner 指针覆盖断言（每行至少一个既有 owner 指针）并在变更集中扫描不存在新 schema 文件或第二载荷定义。(FR-011, FR-032, SC-003, SC-007)

## 3. 输出、失败传播与内联保留

- **C-21**: 委派回传 MUST 为结构化结果并至少携带：结果或交付物路径、证据指针、显式异常行（无异常时明确写「未发现异常」）、并发读数三元组（`requested` / `effective` / `effective_reason`，缺区间时用既有 `not_evaluated` 字面量而非 `0` 或估算）、返回者身份；隔离形态另 MUST 携带 `harness=<解析路径>`（或 `harness=absent`）回执与既有 Termination 契约要求的结算证据；缺任一必需项即判回传不完整，父层 MUST NOT 消费结论、MUST NOT 补填缺失字段。(FR-013, SC-003)
- **C-22**: 委派失败与异常 MUST 按既有分类与集合传播：快速失败二元分诊（修正 vs 决策）与显式异常行 `ANOMALY: <一句话事实>` 沿用 `shared/guidelines/fast-fail.md`；确认门控沿用 `shared/guidelines/confirmation-gates.md`，不新增门；隔离形态结算值沿用 `superagent-definitions.md` § Termination 的既有封闭值集，MUST NOT 新增或自创取值；失败与非完整回传 MUST 逐层原样上送父层，禁止伪装成功、静默重试或静默修复；反应仍按既有 report / retry / stop。(FR-014, SC-003)
- **C-23**: 内联形态的输入/输出 MUST 与隔离形态保持同一语义合同（仅省去派发专属字段：角色边七字段、workdir harness 三件套与结算证据）；调用者 MUST 原样保留被委派技能产出中的显式异常行与 STATE-SYNC 提示行（不吞掉、不伪造，沿用 `run-skills` 转述保留先例）；失败 MUST fail-closed；MUST NOT 编造派发边、结算值或 harness 回执；owner 文档单一声明该保留义务。(FR-015, SC-003)
- **C-24**: 记账身份等价面（A-07）：内联形态与隔离形态的同一被委派技能共享同一单元身份 `skill:<name>` 与共享 run 身份，内联 MUST NOT 产生新单元类型；即使内联不形成派发边，其链身份（C-25）仍逐层携带用于后处理归属；owner 文档在「等价面与差异面」与「后处理归属」两处一致声明该身份口径，且与 `feedback-step.md` § Nesting rule 的四单元先例一致（命令 `/speckit.<cmd>`、技能 `skill:<name>`、自定义 `custom:<owner>/<name>`）。(FR-005, FR-010, FR-027, SC-002, SC-006)
