# analyze-wp04 findings — 122-super-sub-channel

- line: `122-super-sub-channel` | run: `r20261209T035636Z-122a` | stage: `analyze` | wp: `analyze-wp04` | attempt: `wp04-a1-w1`
- 读域（文件级）: `.specify/specs/122-super-sub-channel/research.md`；框架 owner 页只读交叉核对：`shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`.specify/constitution.md`、`skills/internal/run-agent/SKILL.md`、`skills/internal/run-agent/references/dispatch-preflight.md`、`skills/external/sdd-loop-driver/references/dispatch-recipes.md`、`skills/external/sdd-loop-driver/scripts/stage-runner.sh`、`skills/internal/create-team/scripts/dispatch.sh`
- 严重级统计: CRITICAL 1 / HIGH 6 / MEDIUM 10 / LOW 2 = 19
- 读域外引用一律标 `cross-domain`，本包不下结论。

## 0. 本包特有核对项的结论（可复算）

| 核对项 | 结论 | 读数 |
|--------|------|------|
| 外部事实三元组（URL / published-updated / accessed） | **部分缺失** | 全文 `[source:` 98 处、`accessed: 2026-12-09` 98 处、`published/updated:` 99 处（多出 1 处为 § 来源清单 行内形态）。缺口集中在 § 冲突（11 条，0 条带完整内联三元组）与 Q4 逐条来源（2 处）→ wp04-F012 / F013 / F014 / F018 |
| A2A / ACP「同名不同物」是否分清 | **分清** | Q1.b（Agent Client Protocol，Zed/JetBrains）vs Q1.c（Agent Communication Protocol，IBM/BeeAI），`:156` 引官方消歧原文；Q2 映射只覆盖 A2A + ACP-Client → 见 wp04-F008 |
| 与 `requirements.md`「不落调研结论」边界是否一致 | **未判定（cross-domain）** | `requirements.md` 不在本包读域；见 § 4 ANOMALY |
| owner 页三节是否存在 | **全部存在** | `superagent-definitions.md:42` § The super↔sub Protocol、`:62` § Termination、`:114` § Carrier Evidence |
| 本线是否复制 owner 页的表 | **复制 1 处（CRITICAL）+ 部分复述 1 组（HIGH）** | 四消息类令牌全量逐字复制 `research.md:170`；七字段/五要素/七结算值部分复述 `research.md:168-171,179-182`；C1–C6 仅以区间名引用（`:293`），**未复制表** → wp04-F001 / F002 |
| 本机实测读数可复算性 | **全部复算一致** | 二进制 210405552 B；ACP 11 项标记计数、A2A 6 项、其它 9 项逐项相同；三次扫描 SHA-256 `4719e457…68191` 相同；`--help` 两次 SHA-256 `e35022bc…c71070` 相同；`--help` 中 `acp`/`agent client` 命中 0；`--help` 长选项 47 项与 `:336` 声明逐项相同、子命令 16 项逐项相同；`shared/ skills/ .specify/shared/ .specify/skills/` 协议面 grep = 0 |

## 1. Findings

### wp04-F001 — CRITICAL — 重复定义（宪法 XIV MUST）
- artifact: `.specify/specs/122-super-sub-channel/research.md:170`（对照自述 `:13`、`:162`）
- statement: `research.md` 在 Q2.a 映射表行首逐字复制了 `superagent-definitions.md:50` 拥有的四消息类封闭令牌全集，而同文件两处自述「不复制这些表」。
- evidence: `:170` 行首为 ``四类消息（`ack` / `answer` / `result` / `attention-escalation`）``，四个令牌与 owner 页 § Message classes 的封闭集完全一致；`:13`「本文件按路径引用 … 四类消息 … **不复制这些表**」、`:162`「本节不复制这些表」；该行论点是「A2A 没有这四个令牌的封闭分类」，论证不需要令牌本身。
- category: 重复定义（宪法 XIV「MUST NOT restate the owner's table, threshold literal, or enumeration」）
- propagation_surface: research → plan → contracts → tasks → 实现（令牌集一旦漂移即静默分叉）

### wp04-F002 — HIGH — 重复定义
- artifact: `.specify/specs/122-super-sub-channel/research.md:168,169,171,179,180,182`
- statement: Q2 两张映射表以中文散文复述了 owner 页的下行七字段、上行五要素与结算七值三组封闭枚举，并附带「六个概念」「三个 A2A 没有的值」两处计数断言。
- evidence: `:168`/`:179` 列「父/子身份、角色声明、派发义务、深度、授权引用、回传通道」= owner 页 `:44` 七字段中的 7 项（合并两项）+ 计数「六个概念」；`:169`/`:180` 列「结果/交付路径、证据指针、显式异常行、并发读数三元组、返回执行体身份」= owner 页 `:48` 五要素全集；`:171`/`:182` 点名 `anomaly`/`silent-end`/`unknown` 三值并称「三个 A2A 没有的值」。三组均为 owner 页封闭枚举的副本，且计数可与 owner 页独立漂移。
- category: 重复定义
- propagation_surface: research → plan → contracts → tasks

### wp04-F003 — HIGH — 内部不一致
- artifact: `.specify/specs/122-super-sub-channel/research.md:223` 与 `:283`（对 `:295`）
- statement: 探测「不写盘」与「探测记录是既有派发日志目录下的逐件文件」两句对同一对象（能力探测）给出互斥判据。
- evidence: `:223`「探测只**读**一个文件 … 不与目标 CLI 建立任何会话、不写盘」；`:283`「探测只读一个文件 … 不写盘。因此探测零副作用与不占用端口两条硬边界**同时**满足」；`:295`「探测记录是既有派发日志目录下的逐件文件」。逐件文件落地即写盘。两句均未声明「由调用方而非探测脚本写记录」这一调和读法。
- category: 内部不一致（跨条款矛盾，共享对象 = 能力探测的副作用边界）
- propagation_surface: contracts（C-022 零副作用）→ tasks → 探测脚本实现；若按「写盘」实现，则该脚本不再是只读脚本，宪法 XXI 的 `-h`/`--version`/未声明选项拒绝义务随之适用

### wp04-F004 — HIGH — 覆盖缺口
- artifact: `.specify/specs/122-super-sub-channel/research.md:214-219,276`（对 `skills/internal/run-agent/references/dispatch-preflight.md:7,13`）
- statement: 新增的 CLI 能力探测在框架既有前置检查唯一权威落点中没有声明落点，其记录面也与该落点声明的记录面不同。
- evidence: `dispatch-preflight.md:3`「本表是 preflight 的唯一权威落点——三技能侧仅存引用」，`:7` 规定结论「以**每项 ≤3 行摘要**写入调用方的状态脊/派发凭证的前置检查段」，`:13` 检查③已覆盖「子代理 CLI 可用性与版本」（`<cli> --version`）。`research.md:276` 把交付形态定为「一个只读探测脚本、既有脚本/配方的附加字段写入」，`:295` 把探测记录定为「既有派发日志目录下的逐件文件」——与 preflight 的状态脊/凭证记录面不同；`:291-297` 的 owner 页修订表**不含** `dispatch-preflight.md`。
- category: 覆盖缺口（前置检查族缺第⑥项；记录面第二处）
- propagation_surface: research → plan → contracts → tasks → 派发前置链

### wp04-F005 — HIGH — 歧义
- artifact: `.specify/specs/122-super-sub-channel/research.md:231-238`（对 `shared/definitions/superagent-definitions.md:44`、`skills/internal/run-agent/SKILL.md:131-135`）
- statement: 新增的 `channel` / `channel_reason` 字段与既有下行七字段的第七项 `return_channel` 同名不同义，`research.md` 未声明两者关系。
- evidence: `superagent-definitions.md:44` 下行七字段第七项为 `return_channel`；`run-agent/SKILL.md:131-135` 在派发载荷中承载该七字段；`research.md:168`/`:179` 自己把「回传通道」列为七字段之一。`research.md:237-238` 的探测读数表新增 `channel` = `stdio`、`channel_reason` = `capability-unsupported`。同一派发链上两个 `channel` 词根字段，值域与语义均未对照声明。
- category: 歧义（宪法 XVIII Grounded Naming）
- propagation_surface: research → plan → contracts → tasks → attempt/载荷实现

### wp04-F006 — HIGH — 歧义
- artifact: `.specify/specs/122-super-sub-channel/research.md:231-238,278`（对 `skills/internal/create-team/scripts/dispatch.sh:173`、`shared/definitions/superagent-definitions.md:120-125`）
- statement: 新增的 `carrier_shape` 与既有 attempt 记录的 `carrier` 字段构成两组近名封闭词表落在同一条记录上，关系未声明。
- evidence: `dispatch.sh:173` 写 `"carrier": "c2-subprocess"`；`superagent-definitions.md:122`/`:123` 另有 `c3-team-seat` / `c4-native`——`carrier` 是 C1–C6 派生词表。`research.md:278` 引入 `carrier_shape` 值域 `stdio-protocol` / `http-port-protocol` / `local-socket-protocol`（`:233` 读数 `stdio-protocol`）。两个词表近名、值域不交、是否正交未声明。
- category: 歧义
- propagation_surface: research → plan → contracts → tasks → attempt 记录实现

### wp04-F007 — HIGH — 重复定义
- artifact: `skills/internal/run-agent/SKILL.md:131-135`
- statement: 该块逐字列出下行七字段全部标识符，同时在同一句中声明「never copied here」，构成自相矛盾的第二份枚举。
- evidence: `:132-133` 列出 `parent_identity`、`child_label`、`role_declaration`、`dispatch_duty`、`depth_position`、`authority_ref`、`return_channel` 七项，与 `superagent-definitions.md:44` 全集一致；`:135` 结尾为「are never copied here」。owner 页 `:44` 是唯一所有者。`research.md:276` 声明本线交付形态含「既有脚本/配方的附加字段写入」，该文件在改动面内。
- category: 重复定义（框架层既存副本；本线改动面覆盖该文件）
- propagation_surface: 派发载荷构造 → 任何读取该清单的下游

### wp04-F008 — MEDIUM — 覆盖缺口
- artifact: `.specify/specs/122-super-sub-channel/research.md:143-156`（对 `:160-188`、`:592`、`:594`）
- statement: Q1 调研了三种协议，但 Q2 的 super↔sub 语义映射只覆盖两种，IBM ACP（Agent Communication Protocol）既无映射行也无「不在描述符集内」的处置句。
- evidence: Q1.a = A2A、Q1.b = ACP（Agent Client Protocol）、Q1.c = ACP（Agent Communication Protocol）；Q2 只有 `Q2.a`（`:164`）与 `Q2.b`（`:175`），`:188` 结论写「两种协议」。对照 `:592`（ANP / AG-UI「只做事实记录」，理由已给）与 `:594`（MCP「不在描述符集内」，理由已给）——IBM ACP 无对应处置句。`cross-domain`：描述符集本身由 `contracts/channel-owner.contract.md` C-009 表一拥有。
- category: 覆盖缺口
- propagation_surface: research → plan（协议面描述符集）

### wp04-F009 — MEDIUM — 覆盖缺口
- artifact: `.specify/specs/122-super-sub-channel/research.md:197,336`（对 `:207`、`:218`）
- statement: `qodercli` 自身的 `--remote` / `--remote-session` / `remote-control`（daemon 子命令）被 `research.md` 记为「官方文档声明的协议面」，但既无处置句也无本机实测读数。
- evidence: `:197` 在「### Q3.a — 官方文档声明的协议面」下列出 `--remote` / `--remote-session`；`:336` 的 `--help` 全文清单含 `--remote-session`、`--remote-control`、`--remote`，子命令含 `remote-control`（本机 `--help` 原文为 `remote-control [options]  Start the remote-control daemon`）。`:207`（实测要点 3）只测 A2A 标记、`:208`（要点 4）只测 MCP 面。`:218` 的阶梯把「零个协议命中」判为 `unsupported` / `no-protocol-surface-declared`——对只暴露 `--remote` 的 CLI 该读数会是一个假陈述。
- category: 覆盖缺口
- propagation_surface: research → plan → 探测描述符集 → 探测读数语义

### wp04-F010 — MEDIUM — 歧义
- artifact: `.specify/specs/122-super-sub-channel/research.md:218`（对 `:210`、`:429`）
- statement: 理由码 `no-protocol-surface-declared` 以「声明面」命名，而本线已判定声明面读取不可用作探测。
- evidence: `:210`「任何基于**声明面读取**（`--help`）的探测都会把 `qodercli` 读成「未声明协议面」，与事实相反。因此探测必须是**对可执行文件的确定性静态标记扫描**」；`:429`「声明面读取本身是确定性的——但它**读不到 `--acp`**，因此不能作为探测」；`:218` 阶梯第 3 步的读数仍命名为 `no-protocol-surface-declared`。`cross-domain`：理由码封闭集由 C-009 表二 / C-024 拥有。
- category: 歧义（宪法 XVIII Grounded Naming）
- propagation_surface: research → contracts → 探测读数字段命名

### wp04-F011 — MEDIUM — 欠指定
- artifact: `.specify/specs/122-super-sub-channel/research.md:172,173,280`（对照 `:236`、`:281`）
- statement: A2A 的 `capability_reason` 从未落成单一理由码，三处给出三种互不相同的成立理由；ACP 则有一致理由码。
- evidence: `:172`「采用 A2A 承载即引入新的回传载体，必须走一次 owner 页修订」；`:173`「落在 FR-015」；`:280`「`http-port-protocol` 落在 `envelope-requires-port`（`unsupported`）」。ACP 侧 `:236` 读数 `transport-conflicts-completion-path` 与 `:281` 一致。`cross-domain`：封闭理由码集由 C-009 表二拥有。
- category: 欠指定
- propagation_surface: research → contracts → 探测实现（无法确定 A2A 命中时的读数）

### wp04-F012 — MEDIUM — 内部不一致
- artifact: `.specify/specs/122-super-sub-channel/research.md:446-508`（对 `:10`、`:307`）
- statement: § 冲突 的 11 条冲突条目无一携带 § 0 与 § Q7 自述的完整内联三元组，其中 4 条连 URL 都没有。
- evidence: `:10`「每条**外部**事实带三元组：`[source: <URL> | published/updated: <日期或「来源未标注日期」> | accessed: 2026-12-09]`」；`:307`「每条外部事实以 `[source: …]` 结尾」。§ 冲突（`:446`–`:508`）11 条中，冲突 2（`:454-456`）、冲突 3（`:461-462`）、冲突 4（`:466-467`）、冲突 11（`:506-508`）无 URL、无发布/更新日期、无访问日期；冲突 1/6/7/9/10 有 URL 但无内联发布/更新日期；仅冲突 5（`:471-472`）与冲突 8（`:488-490`）带日期。冲突 9（`:492-496`）被 `:496` 称为「本特性把探测形态从「声明面读取」改为「静态标记扫描」的直接依据」——承重结论的证据形态不合自述规则。
- category: 内部不一致（证据形态）
- propagation_surface: research → plan（探测方法决策的依据）

### wp04-F013 — MEDIUM — 内部不一致
- artifact: `.specify/specs/122-super-sub-channel/research.md:251`（对 `:582`）
- statement: Q4 表把 `@openai/codex-sdk` 作为已核实事实陈述，而 § 来源清单把该包页面明确列为「仅搜索结果摘要、未实际抓取，不作为已核实事实」。
- evidence: `:251`「Codex SDK（TypeScript，`@openai/codex-sdk`）」，行内无任何标注；`:582`「`https://www.npmjs.com/package/@openai/codex-sdk`（`@openai/codex-sdk` 0.172.0）」位于「### 仅搜索结果摘要、未实际抓取（明确标注，不作为已核实事实）」段下。`:261` 的 `codex` 仓库来源未提及 SDK 包名。
- category: 内部不一致
- propagation_surface: research → plan（宿主 CLI 事实表）

### wp04-F014 — MEDIUM — 覆盖缺口
- artifact: `.specify/specs/122-super-sub-channel/research.md:251`（对 `:260-261`）
- statement: Q4 表中 `codex exec` 的引文在「逐条来源」段没有对应来源。
- evidence: `:251`「`codex exec`「stream[s] structured output for logs」（确切标志名未取得权威证据）」；`:260` 的 `codex` 来源只覆盖 App Server 与 MCP server 两句引文（`https://openai.com/index/unlocking-the-codex-harness/`，2026-02-04），`:261` 为仓库页。该引文无 URL、无发布/更新日期、无访问日期。
- category: 覆盖缺口（证据三元组缺失）
- propagation_surface: research → plan（宿主 CLI 事实表）

### wp04-F015 — MEDIUM — 欠指定
- artifact: `.specify/specs/122-super-sub-channel/research.md:291-297`（对 `shared/definitions/superagent-definitions.md:85,104,187`）
- statement: Q6 对 § Termination / § Carrier Evidence / § Zero Second Mechanism 三节断言「零改动」，但未处理三处与本线设计直接相邻的 owner 条款。
- evidence: (a) `superagent-definitions.md:104` § Contract Version and Legacy 规定「Every new settlement-bearing record carries the additive field `settlement_version`（`1` in this page's first version）」——向既有 `<label>.attempt` 追加字段是否仍属 `settlement_version: 1` 形状未裁定；(b) `:85` 只把 `<label>.attempt` 具名为「permitted additive evidence」，`:121` C2 证据列具名 `.live.log`/`.jsonl`/`.status` + `<label>.attempt`/`<label>.end` + 可选 `<label>.settlement`——`:295` 的「探测记录」这一新文件种类是否属许可的附加证据未裁定；(c) `:187` § Zero Second Mechanism 写「adds no … transport or notification channel」——本线新增字段字面名为 `channel`，`:295` 的理由（「本身不是 transport」）未落成 owner 页上的一句显式边界。
- category: 欠指定
- propagation_surface: research → plan → owner 页修订面 → tasks

### wp04-F016 — MEDIUM — 覆盖缺口
- artifact: `.specify/specs/122-super-sub-channel/research.md:291-297`（对 `shared/definitions/superagent-definitions.md:42-46`）
- statement: Q6 的 owner 页修订表不含 § The super↔sub Protocol，而该节把下行封闭在七个角色字段并显式保留「第八个角色字段」这一概念。
- evidence: `superagent-definitions.md:44` 下行七字段；`:46`「the block is never an eighth role field and changes none of the seven fields or four injections above」。`research.md:291-297` 的表只列 § Carrier Evidence、§ Termination、§ Zero Second Mechanism、`role-edge-check.py`、契约测试五行。`research.md` 从未裁定 `channel` / `channel_reason` / `capability_reading` 落在**派发载荷**还是**attempt 记录**：`:295` 只说「通道身份是既有载体记录上的附加字段」，未排除载荷面。若落载荷面即第八个角色字段。
- category: 覆盖缺口
- propagation_surface: research → plan → owner 页修订面 → tasks → 派发载荷实现

### wp04-F017 — MEDIUM — 覆盖缺口（cross-domain）
- artifact: `.specify/specs/122-super-sub-channel/research.md:10,305-311`（对 `contracts/` 目录）
- statement: `research.md` 自建证据三元组纪律，而同一 spec 目录存在未被引用的 `research.contract.md`；Q6 / Q3.d / Q5 讨论的对象另有未被引用的契约文件。
- evidence: `contracts/` 实存 6 个文件：`capability-probe.contract.md`、`carrier-and-settlement.contract.md`、`channel-owner.contract.md`、`channel-selection.contract.md`、`engineering-discipline.contract.md`、`research.contract.md`。`research.md` 只引用 `capability-probe.contract.md`（C-022 / C-024）、`channel-owner.contract.md`（C-009 / C-014）、`engineering-discipline.contract.md`（C-055 / C-056）；`research.contract.md`、`carrier-and-settlement.contract.md`、`channel-selection.contract.md` 零引用，而 `:10` 与 `:305-311` 正是自述证据形态规则。`cross-domain`：三个契约文件内容不在本包读域。
- category: 覆盖缺口（One Source of Truth：纪律自建而非引用）
- propagation_surface: research → plan → contracts

### wp04-F018 — LOW — 内部不一致
- artifact: `.specify/specs/122-super-sub-channel/research.md:152,153`
- statement: Q1.c 的两条否定性结论只给检索词，未指向支撑「未找到」的已抓取来源清单条目。
- evidence: `:152`「鉴权：**未找到权威证据**（检索「Agent Communication Protocol authentication security scheme」；已抓取的 IBM Research 页、仓库 README 与 run-lifecycle 页均未描述鉴权方案）」、`:153` 同型。§ 来源清单 `:541-544`（条目 20–23）确为这四个来源，但两条否定结论未给出该指针，读者需自行推断证据边界。
- category: 内部不一致（证据形态，弱）
- propagation_surface: research → plan

### wp04-F019 — LOW — 重复定义
- artifact: `skills/internal/create-team/scripts/dispatch.sh:173`（对 `shared/definitions/superagent-definitions.md:121`）
- statement: `dispatch.sh` 写入的 `carrier` 字面量 `c2-subprocess` 在 owner 页 C2 行没有对应声明，而 C3 / C4 行各有具名字面量。
- evidence: `superagent-definitions.md:121` C2 行「external CLI subprocess」，证据形态列与形态 owner 列均未给 `carrier` 字面量；`:122` C3 行写 `carrier c3-team-seat`、`:123` C4 行写 `carrier c4-native`。`dispatch.sh:170-178` 的 attempt 载荷写 `"carrier": "c2-subprocess"`。本线将在同一条 attempt 记录上追加 `carrier_shape`（见 wp04-F006），该无主字面量会与新词表并列。
- category: 重复定义（框架层既存；本线改动面内）
- propagation_surface: attempt 记录 → 判定引擎读取面

## 2. 本线设计需要修订的 owner 页节（brief 指定项）

三节均存在（`superagent-definitions.md:42` / `:62` / `:114`）。逐节结论：

| owner 页节 | 与本线设计是否冲突 | 需修订的具体点与理由 |
|-----------|------------------|---------------------|
| § The super↔sub Protocol（`:42-60`） | **未裁定，且 Q6 修订表未列该节** | 该节把下行封闭在七个角色字段（`:44`）并显式保留「第八个角色字段」概念（`:46`）。本线新增 `channel` / `channel_reason` / `capability_reading` 落点未裁定（载荷 vs attempt 记录）。**需修订或显式豁免**：要么声明这些字段不是角色字段并给出与 `return_channel` 的边界，要么按第八字段修订该节 → wp04-F005 / F016 |
| § Carrier Evidence（`:114-127`） | **Q6 断言「零改动」缺论证** | C2 证据列（`:121`）与 § Termination 的「permitted additive evidence」（`:85`）都逐项具名证据文件；`:295` 的「探测记录」是新文件种类。**需修订或显式裁定**：把它登记进 C1/C2/C3/C4 的证据形态列，或裁定其不属判定面读取的证据因而不入表 → wp04-F015(b) |
| § Termination（`:62-139`） | **Q6 断言「零改动」缺论证** | § Contract Version and Legacy（`:104`）以 `settlement_version` 判定版本承载；向既有 attempt 形状追加字段是否仍属 `1` 未裁定。另 § Settlement Violations（`:129-139`）的「carrier-private judgment copy」禁令与新增探测记录的关系未裁定。**需修订或显式裁定** → wp04-F015(a)(c) |
| § Zero Second Mechanism（`:185-193`，Q6 额外列入） | **Q6 断言「零改动」缺论证** | `:187`「adds no … transport or notification channel」；本线新增字段字面名为 `channel`、新增一个只读探测脚本。**需一句显式边界**说明通道维度分类不是 transport、探测脚本不是第二个判定面 → wp04-F015(c) |
| `skills/internal/run-agent/references/dispatch-preflight.md`（Q6 修订表**未列**） | **潜在第二前置机制** | `:3` 自述「本表是 preflight 的唯一权威落点」，`:13` 检查③已覆盖 CLI 可用性与版本。新增能力探测若不入该表即第二前置检查。**需新增第⑥行或显式裁定其落点** → wp04-F004 |
| `skills/internal/run-agent/SKILL.md:131-135`（Q6 修订表**未列**） | **既存自相矛盾副本** | 七字段标识符全集逐字列出同时声明「never copied here」。本线改动面覆盖该文件。**需转为引用** → wp04-F007 |

## 3. 读过的文件清单

- `.specify/specs/122-super-sub-channel/research.md`（594 行，全文）
- `shared/definitions/superagent-definitions.md`（207 行，全文）
- `shared/definitions/subagent-definitions.md`（204 行，全文）
- `.specify/constitution.md`（675 行；Sync Impact Report 块 + 原则 I–XXIV 相关节）
- `skills/internal/run-agent/SKILL.md`（418 行；§ Role-edge downlink、§ C4 native settlement、§ Pre-dispatch probe、§ Boundaries）
- `skills/internal/run-agent/references/dispatch-preflight.md`（28 行，全文）
- `skills/external/sdd-loop-driver/references/dispatch-recipes.md`（414 行；Preflight、Recipe 0、并发承载、analyze 波）
- `skills/external/sdd-loop-driver/scripts/stage-runner.sh`（402 行；`--help` 探测 `:310`、stream-json 启动 `:342`、四件套 `:210-216`、status 行 `:400`）
- `skills/internal/create-team/scripts/dispatch.sh`（244 行，全文）
- 方法论 owner（brief 指定）：`agents/sdd-analysis-worker.agent.md`、`skills/internal/analyze-artifacts/SKILL.md`、`skills/internal/analyze-artifacts/references/detection-and-severity.md`
- 复算对象（只读）：`/home/agent/.qoder/bin/qodercli/qodercli-1.1.108`（静态标记扫描、`--help` 输出哈希）；`shared/ skills/ .specify/shared/ .specify/skills/` 协议面 grep

## 4. 边界与未判定项

- `cross-domain`（本包不下结论，具名交归并者）：`requirements.md`（`research.md:5` 的「31 FR / 13 SC」计数、`:173`/`:240` 的 FR-015、`:268` 的 FR-029、`:283` 的 A-04、`:438` 的「§ 现状锚点」）；`plan.md` / `tasks.md`；`contracts/*.contract.md` 全部 6 个文件（C-009 / C-014 / C-022 / C-024 / C-055 / C-056 的实际条款内容、协议面描述符集、载体形态表、理由码封闭集）；`scripts/python/role-edge-check.py` 与 `tests/contract/test_role_edge_engine.py`（`research.md:296-297` 的「只要求三字段、其余 `payload.get(...)` 取用」断言）。
- 读域纪律：`research.md` 的外部事实三元组与本机实测读数已在本域内复算；本包未修改任何文件、未提交、未派发子代理。
