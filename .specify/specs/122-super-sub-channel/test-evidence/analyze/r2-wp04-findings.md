# analyze-r2-wp04 findings — 122-super-sub-channel（第 2 轮增量复检）

- line `122-super-sub-channel` / run `r20261209T035636Z-122a` / stage `analyze` / stage_attempt **2** / package `analyze-r2-wp04` / attempt `r2-wp04-a2-w1` → `r2-wp04-a2-w2`（原地修订）
- 读域（文件级）: `.specify/specs/122-super-sub-channel/research.md`（本轮**全量重检**，639 行）；框架 owner 页只读交叉核对：`shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`.specify/constitution.md`、`skills/internal/run-agent/SKILL.md`、`skills/internal/run-agent/references/dispatch-preflight.md`、`skills/external/sdd-loop-driver/references/dispatch-recipes.md`、`skills/external/sdd-loop-driver/scripts/stage-runner.sh`、`skills/internal/create-team/scripts/dispatch.sh`
- 基线：第 1 轮 `merged-report.md`（CRITICAL 1 / HIGH 31 / MEDIUM 58 / LOW 16）+ `wp04-findings.md`（19 条）
- 口径 owner：`skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md`（§ Severity assignment / § Propagation surface governs the cap）+ `references/validation-and-report.md`
- 纪律：只读；未修改任何制品；未提交；未派发子代理；读域外一律标 `cross-domain`

## 0. 严重级统计

| 项 | CRITICAL | HIGH | MEDIUM | LOW | 合计 |
|---|---|---|---|---|---|
| **本轮新增**（`r2-wp04-F001`…`F010`） | 0 | 4 | 5 | 1 | **10** |
| 第 1 轮本域 C/H 判定 | — | — | — | — | 7 条（见 §1） |

> **a2-w2 修订后统计**：与 a2-w1 相同（0 / 4 / 5 / 1 = 10；第 1 轮本域 C/H 判定 7 条）——`A-10` 证据子句修订与 `E-18` 指针修正均不变更任何 finding 的主张、判定值或严重级；无新增、无删除。

### 第 1 轮归属本读域的 CRITICAL/HIGH 判定计数

| 判定 | 条数 | 原 ID |
|---|---|---|
| `resolved` | **5** | `A-09`(=wp04-F001)、`F-30`(=wp04-F003)、`E-18`(=wp04-F004)、`B-18`(=wp04-F005)、`B-19`(=wp04-F006) |
| `partially-resolved` | **2** | `A-10`(=wp04-F002)、`A-11`(=wp04-F007) |
| `unresolved` | **0** | — |
| `invalidated-by-change` | **0** | — |

### 本轮复检范围与读数来源声明

| 载体 | 本轮动作 | 依据 |
|---|---|---|
| `research.md` | **全量重读 + 与 `670e51165` 做逐行 diff**（76 插入 / 31 删除） | touched-loci：`e14962e04` 改过该文件 |
| `shared/definitions/superagent-definitions.md` | 本轮重读全文（207 行） | 交叉核对需要 |
| `skills/internal/run-agent/references/dispatch-preflight.md` | 本轮重读全文（28 行） | 交叉核对需要 |
| `skills/internal/run-agent/SKILL.md` | 本轮重读 `:125-140`（下行七字段块） | 交叉核对需要 |
| `skills/internal/create-team/scripts/dispatch.sh` | 本轮重读 `:165-180`（attempt 载荷） | 交叉核对需要 |
| `shared/definitions/subagent-definitions.md`、`.specify/constitution.md`、`skills/external/sdd-loop-driver/**` | **复用第 1 轮读数** | **本线未触碰该文件**（`git diff --stat master...HEAD` 对该组路径为空） |
| `research.md` § 本机实测（`:330-453`） | **复用第 1 轮读数** | 本轮 diff 显示该节零改动；第 1 轮已逐项复算一致（二进制 210405552 B、ACP 11 项 / A2A 6 项 / 其它 9 项标记计数、三次扫描 SHA-256 `4719e457…68191`、`--help` SHA-256 `e35022bc…c71070`） |

## 1. 第 1 轮 CRITICAL/HIGH 逐条判定（本读域 7 条）

| 原 ID | 第 1 轮严重级 | 判定 | 证据（当前 `research.md` 行号） |
|---|---|---|---|
| `A-09` / wp04-F001 | CRITICAL | **resolved** | 四消息类令牌在 `research.md` 全文已零命中（grep `` `ack` `` / `` `answer` `` / `` `result` `` / `attention-escalation` = 0）。`:170` 现为「消息类封闭集（该页 § Message classes）…没有与该封闭集对应的分类」，`:171`/`:182` 的处置列改为「异常行映射为该页 § Message classes 中承载异常升级的那一类」。自述 `:15`/`:164` 同步收紧为「不复制这些表，也不复述其成员或计数」。 |
| `A-10` / wp04-F002 | HIGH | **partially-resolved** | 已清除：下行角色字段块（`parent_identity`…`return_channel` 七标识符全文仅剩 `:252`/`:305`/`:309` 的边界与读取面引用，无枚举）、消息类封闭集（令牌 0 命中）；两处计数断言「六个概念」「三个 A2A 没有的值」已消失。**a2-w2 证据修订**（verdict `refuted-evidence`）：原第三组「结算值域（本框架七值 0 命中，剩余 `completed`/`failed`/`cancelled`/`unknown` 命中全部属协议侧枚举）」的清除结论经直接重读证伪——`:316`「§ Termination 的每值正证据表可能需要说明该载体如何提供 `completed` 的独立验证机制（是否落入封闭四机制之一）」中 `completed` 属框架侧结算值（owner 页 `:66-79` 七值集），非协议侧枚举，且同句复述「封闭四机制」计数；该行是否构成 `:15`（C-074）文件级「不复述其成员或计数」下的残留，需 `contracts/research.contract.md` C-074 原文裁定（`cross-domain`，本包未登记为残留）。**残留**：上行回传要素仍以中文散文复述 4/5 成员（`:171`、`:182`）→ 残留缺口即 `r2-wp04-F001`。 |
| `F-30` / wp04-F003 | HIGH | **resolved** | `:229` 新增「**「不写盘」的主语是探测动作本身**：探测脚本不写任何文件；探测**记录**…由**调用方**在派发前写入既有派发日志目录（…C-022 拥有该分工）。因此…不矛盾——前者约束探测动作，后者约束调用方的记录动作」；`:295` 同步改为「**探测动作本身不写盘**（探测记录由调用方写入，见 § Q3.c 的分工句）」。两句不再互斥，调和读法已显式落盘。 |
| `E-18` / wp04-F004 | HIGH | **resolved** | Q6 修订表新增 `skills/internal/run-agent/references/dispatch-preflight.md` 行（`:311`），落点定为「该表的一个**附加段**」，并声明记录面统一为「同一读数的两种粒度，MUST NOT 被读作两个记录面」。经本轮复核，该行对 preflight 的三项引用全部准确：`:24` 的「唯一权威落点」自述（a2-w2 指针修正，原记 `:3`——`:3` 实为「上收落点」）、`:7` 的「每项 ≤3 行摘要」记录面、`:13` 的检查③、`:5` 的「五族前置检查」标题与 ①–⑤ 行集。（该行同时引入新冲突 → `r2-wp04-F002`，不影响本条判定。） |
| `B-18` / wp04-F005 | HIGH | **resolved** | § Q3.d 新增「新增字段与既有同名字段的边界」第 1 组（`:252`）：逐字声明 `channel`/`channel_reason` 落 attempt/sidecar 附加字段、`return_channel` 落派发载荷，两者词根同语义不同，并写明「MUST NOT 进入下行角色字段块，也 MUST NOT 改名或覆盖 `return_channel`——否则该块即成为…禁止的「第八个角色字段」」。 |
| `B-19` / wp04-F006 | HIGH | **resolved** | § Q3.d 第 2 组（`:253`）：声明 `carrier_shape` 值域为 C-009 表二载体形态描述符、`carrier` 值域为 owner 页 § Carrier Evidence 的 C1–C6 派生词表，「两者**正交**…两值域不交，同一条 attempt 记录上可并存，MUST NOT 互相覆盖或互作默认值」。本轮复核 `dispatch.sh:173` 仍写 `"carrier": "c2-subprocess"`，与该声明一致。 |
| `A-11` / wp04-F007 | HIGH | **partially-resolved** | Q6 修订表新增 `skills/internal/run-agent/SKILL.md` 行（`:312`）：登记「是，转引用」+「实现阶段 MUST 把该块改为按路径引用 owner 页 § The super↔sub Protocol，并保留「never copied here」的语义」+「本阶段不改该文件（框架源在本阶段写域之外）」。**残留**：载体本身未改——本轮重读 `skills/internal/run-agent/SKILL.md:131-135`，七字段标识符仍逐字列出且同句仍声明「are never copied here」，重复定义仍在框架源中。消除义务落在实现阶段；该义务是否已被 `tasks.md` 认领属 `cross-domain`（`tasks.md` 不在本包读域）。 |

## 2. 第 1 轮 MEDIUM/LOW 逐条判定（附加复检，本轮不计入 C/H 计数）

| 原 ID | 严重级 | 判定 | 证据 |
|---|---|---|---|
| wp04-F008 / `E-19` | MEDIUM | **resolved** | `:639` 新增「**IBM ACP（Agent Communication Protocol）不在描述符集内**」段：给出理由（2025-08 归档并并入 A2A）+ 明确「不建立描述符行、不做映射行」+ `contracts/research.contract.md` C-078 引用 + 将来建行须走 owner 页修订。与 `:635`（ANP/AG-UI）、`:637`（MCP）同型。 |
| wp04-F009 / `E-20` | MEDIUM | **resolved** | `:203` 新增「`--remote` / `--remote-session` / `remote-control` 的处置」段：明确「不在 C-009 表一的协议面描述符集内，本特性不为它们建立描述符行」，给出两条理由（本机 `--help` 原文「Start the remote-control daemon」；守护进程形态落在 FR-021「零新增机制」封闭成员集内）。该段另引入 `r2-wp04-F008`。 |
| wp04-F010 / `B-20` | MEDIUM | **resolved** | `:225` 新增「理由码 `no-protocol-surface-declared` 的读法」段：语义重定义为「可执行文件中没有任何**描述符集内**的协议面标记命中」，判定输入是文件字节而非 `--help`，并写明「MUST NOT 被读作「CLI 的 `--help` 声明」」+ 改名留待后续特性及其理由。 |
| wp04-F011 / `C-15` | MEDIUM | **partially-resolved** | `:292` 新增「**A2A 命中时的探测理由码唯一为 `envelope-requires-port`（读数 `unsupported`）**」+ 把 § Q2.a 的两句豁免为「设计处置理由…MUST NOT 被读作第二个理由码」。**残留**：消歧句自称只覆盖 § Q2.a，§ Q2.b 的同型句子未豁免 → `r2-wp04-F005`。 |
| wp04-F012 / `F-31` | MEDIUM | **resolved** | `:461-485` 新增 23 行三元组表，冲突 1–11 全部带 source / published-updated / accessed；第 1 轮指出「连 URL 都没有」的冲突 2/3/4/11 已全部补齐。`:459` 声明表粒度规则，`:324` 指向该表。表粒度实操偏差另计 `r2-wp04-F009`。 |
| wp04-F013 / `F-32` | MEDIUM | **resolved** | `:263` Q4 `codex` 行 SDK 入口格已改为「Codex SDK（TypeScript，`@openai/codex-sdk`；**包名与版本仅见于搜索结果摘要、未实际抓取**，见 § 来源清单 的「仅搜索结果摘要」段，不作为已核实事实）」。 |
| wp04-F014 / `E-21` | MEDIUM | **resolved** | `:263` 同行「结构化输出形态」格已改为「`codex exec`「stream[s] structured output for logs」（**该引文无来源三元组**：确切标志名与出处未取得权威证据，本行不作为已核实事实）」。 |
| wp04-F015 / `C-16` | MEDIUM | **resolved** | Q6 表 § Termination（`:307`）、§ Carrier Evidence（`:306`）、§ Zero Second Mechanism（`:308`）三行均新增「**裁定**」句，逐条覆盖：(a) `settlement_version` 加性、既有与新增记录仍带 `1`；(b) 探测记录不入证据形态列、不构成第二份载体证据；(c) `channel` 一词指通信通道分类成员、与该节禁止的「transport 或通知通道」不同对象。三行另引入 `r2-wp04-F007` / `r2-wp04-F004`。 |
| wp04-F016 / `E-22` | MEDIUM | **resolved** | Q6 表新增 § The super↔sub Protocol 行（`:305`），含「MUST NOT 进入派发载荷的下行角色字段块，MUST NOT 成为第八个角色字段」显式裁定。该行另引入 `r2-wp04-F003`。 |
| wp04-F017 / `E-23` | MEDIUM | **partially-resolved** | `research.contract.md` 已引用 3 处（`:10`、`:322`、`:639`）。**残留**：`contracts/carrier-and-settlement.contract.md` 与 `contracts/channel-selection.contract.md` 仍**零引用**（本轮 grep 计数：capability-probe 4 / channel-owner 6 / engineering-discipline 1 / research 3 / 另两份 0），而 `:252` 的通道值域与 `:305-307` 的载体/结算裁定正是这两份契约的对象。 |
| wp04-F018 / `F-33` | LOW | **resolved** | `:154`、`:155` 两条否定结论均新增「证据边界 = § 来源清单 的条目 20–23（`lfaidata.foundation` 博文 / `github.com/i-am-bee/acp` / `research.ibm.com` 项目页 / `agentcommunicationprotocol.dev` run-lifecycle 页）」与「证据边界同上」指针。 |
| wp04-F019 / `A-12` | LOW | **unresolved** | 本轮重读 `skills/internal/create-team/scripts/dispatch.sh:173` 仍写 `"carrier": "c2-subprocess"`；`shared/definitions/superagent-definitions.md:121` C2 行仍无该字面量（`:122` C3 写 `carrier c3-team-seat`、`:123` C4 写 `carrier c4-native`）。`:253` 只声明「`carrier` 的字面量归 owner 页 § Carrier Evidence 与既有写入方，本线不改它」，未登记该无主字面量的处置。框架源本线未触碰。 |

## 3. 本轮新增 Findings（修复引入）

### r2-wp04-F001 — HIGH — 内部不一致
- propagation_surface: research → plan → contracts → tasks（下游据「不复述」为真而不再复核该组枚举）
- artifact: `.specify/specs/122-super-sub-channel/research.md:15,164`（对 `:171,182`；对照 `shared/definitions/superagent-definitions.md:48`）
- statement: 本轮修复新增的自述「不复述其成员名或成员计数」被同文件 Q2.a / Q2.b 的「上行回传要素」行违反——该组 5 个成员中仍有 4 个以中文散文复述。
- evidence: `:15`「**不复制这些表，也不复述其成员或计数**（C-074）」、`:164`「本节**不复制这些表，也不复述其成员名或成员计数**」；`:171`「`Artifact` 可承载结果与交付路径；`metadata` 可承载证据指针与并发读数；`TaskStatus.message` 可承载异常文本」+ 缺口列「显式异常行没有协议级原语」；`:182` 同型（「结果文本」/「证据指针」/「终止类别」/「显式异常行」/「并发读数」）。对照 owner 页 `:48` 上行要素：the result or deliverable path、evidence pointer(s)、an explicit anomaly line、the concurrency reading triple、the returning executor's identity。
- category: 内部不一致（自述规则 vs 自身内容）

### r2-wp04-F002 — HIGH — 内部不一致
- propagation_surface: research → plan → contracts → tasks → 派发前置链（实现后每个无协议面的 CLI 派发都会被前置检查拦停）
- artifact: `.specify/specs/122-super-sub-channel/research.md:311`（对 `skills/internal/run-agent/references/dispatch-preflight.md:3,7`）
- statement: 把能力探测定为 preflight 的「附加段」并声明失败处置链零改动，但该文件的通则是「任一项不通过 MUST NOT 进入派发」，与本线「探测读数非 ok → 回退 stdio 并照常派发」的设计直接冲突。
- evidence: preflight `:3`「检查先于派发：任一项不通过，MUST NOT 进入派发。」、`:7`「任一项无法自动核验或核验结果不确定时，停在前置阶段、提示用户补充或按失败分类处置。」；`research.md:311`「能力探测 MUST 作为该表的一个**附加段**落在这里…既有五族表的行集、族编号、族名与失败处置链零改动」；`:221-223` 探测读数 `unsupported` / `undetermined`（`cli-not-found` / `surface-unreadable` / `surface-timeout` / `no-protocol-surface-declared` / `envelope-unverifiable`）全部非 ok；`:243-244` 设计响应为 `channel: stdio` + `channel_reason: capability-unsupported`，即照常派发。`qodercli` 本机读数恰为 `unsupported`（`:241`），按 preflight 通则将停线。
- category: 内部不一致（跨载体通则冲突）

### r2-wp04-F003 — HIGH — 欠指定
- propagation_surface: research → plan → contracts → tasks → attempt / 派发载荷实现
- artifact: `.specify/specs/122-super-sub-channel/research.md:305`（对 `:237-244,254,306`）
- statement: Q6 新增的 § The super↔sub Protocol 裁定枚举六个字段名，其中 `channel_preference` 与 `capability_probe_ref` 在本文件与读域内无任何定义；且该裁定称六者「全部落在既有 attempt / sidecar 记录的附加字段上」，与本文件把 `capability_reading` / `capability_reason` 定为探测记录读数的写法矛盾。
- evidence: `:305` 列举 `channel` / `channel_reason` / `channel_preference` / `capability_reading` / `capability_reason` / `capability_probe_ref`；全文 grep 显示 `channel_preference` 与 `capability_probe_ref` **仅出现在 `:305`**（无值域、无落点、无 owner 指针、未进入 `:237-244` 探测读数表、未进入 § Q3.d 三组边界）；`:241-242` 把 `capability_reading` / `capability_reason` 列为探测读数，`:306` 把探测记录定为 `<label>.channel-probe.json`；`:254` 却写「本线的字段只出现在派发 attempt / sidecar 记录与**探测记录**中」。`channel_preference` 的语义（协议优先 + stdio 回退的偏好）最接近下行指令，正是该裁定要排除的「第八个角色字段」风险面，却恰无定义。
- category: 欠指定（规范枚举含未定义成员 + 落点与既有读数矛盾）

### r2-wp04-F004 — HIGH — 内部不一致
- propagation_surface: research → plan → tasks → owner 页修订面
- artifact: `.specify/specs/122-super-sub-channel/research.md:308`（对 `:305-309`、`shared/definitions/superagent-definitions.md` 全部节标题）
- statement: Q6 一方面把 owner 页每一节判为「否，零改动」，另一方面在同一表内要求「实现阶段在 owner 页通道节 MUST 写一句显式边界声明」；owner 页不存在该节，两条义务互斥。
- evidence: `:305`/`:306`/`:307`/`:308` 四行均写「**否，零改动**」；`:308`「实现阶段在 owner 页通道节 MUST 写一句显式边界声明，使该消歧在 owner 页上可读」；`superagent-definitions.md` 节标题全集为 The Relative Role / Role Edges / Role Depth / The super↔sub Protocol / Termination / Role-Transition Injection / State Synchronization & Recovery / Visualization & Tracking / Zero Second Mechanism / Terminology Boundaries —— **无「通道节」**；`shared/definitions/` 与 `skills/internal/run-agent/` 全文 grep「通道节」命中 0。
- category: 内部不一致（零改动 vs MUST 新增节）

### r2-wp04-F005 — MEDIUM — 内部不一致
- propagation_surface: research → contracts → 探测实现（ACP 命中时的读数可被读成两个理由码）
- artifact: `.specify/specs/122-super-sub-channel/research.md:292`（对 `:185,186`）
- statement: 「设计处置理由不是探测理由码」的消歧句自称只覆盖 § Q2.a，而 § Q2.b 中结构完全相同的两句未被豁免，ACP 侧仍可被读作第二理由码。
- evidence: `:292`「§ Q2.a 中「引入新载体须走 owner 页修订」「落在 FR-015」等句子是**设计处置理由**…MUST NOT 被读作第二个理由码」；`:185`（Q2.b 载体证据行）「**判为不可表示而不采用**：引入即新载体，须走 owner 页修订」、`:186`（Q2.b 完成判定路径行）「**判为不可表示而不采用**：落在 FR-015」；ACP 侧唯一理由码在 `:246` 与 `:293` 均为 `transport-conflicts-completion-path`。
- category: 内部不一致（消歧作用域不对称）

### r2-wp04-F006 — MEDIUM — 覆盖缺口
- propagation_surface: research → plan → contracts → 通道字段值域
- artifact: `.specify/specs/122-super-sub-channel/research.md:252`（对 `:308`、`contracts/channel-selection.contract.md`）
- statement: 「值域归本线通道节」指向一个读域内不存在、且被 Q6 判为「零改动」而不会创建的节；同名契约文件存在却零引用。
- evidence: `:252`「前者是本次派发**选中的通道身份**与其理由（值域归本线通道节）」；`:308` 表明该节要到实现阶段才写；`superagent-definitions.md` 无该节，`shared/definitions/` 与 `skills/internal/run-agent/` grep「通道节」= 0，`research.md` 全文亦无；`contracts/channel-selection.contract.md` 实存但在本文件零引用（grep 计数 0）。`channel` / `channel_reason` 的值域因此在本文件内无 owner。
- category: 覆盖缺口（悬空指针）

### r2-wp04-F007 — MEDIUM — 欠指定
- propagation_surface: research → plan → contracts → 探测记录命名 → 结算引擎读取面
- artifact: `.specify/specs/122-super-sub-channel/research.md:306`（对 `shared/definitions/superagent-definitions.md:121`）
- statement: 「探测记录不干扰结算」的承重裁定完全依赖 `scripts/python/role-edge-check.py` 的 `LOG_RECORD_SUFFIXES` 白名单内容，而本文件既未记录该白名单的成员或出处行号，又在同一行引入了一个新后缀 `.channel-probe.json`；后缀匹配下 `.json` 与该表既有成员 `.jsonl` 的关系不可从本文件判定。
- evidence: `:306`「判定引擎按其已知后缀白名单扫描该目录时不会匹配到它（`scripts/python/role-edge-check.py` 的 `LOG_RECORD_SUFFIXES` 白名单读数）」——括注只有「白名单读数」四字，无成员、无行号、无复算命令；同行新引入文件名 `<label>.channel-probe.json`；owner 页 `:121` C2 证据列具名 `.live.log` / `.jsonl` / `.status` + `<label>.attempt` / `<label>.end` + `<label>.settlement`。**升级条件**：若 `LOG_RECORD_SUFFIXES` 不存在，或 `.json` 属其成员，则该裁定使探测记录成为结算引擎读取的证据文件，本条升为 HIGH。`cross-domain`：`scripts/python/role-edge-check.py` 不在本包读域，符号存在性与白名单成员未复算。
- category: 欠指定（未证断言）

### r2-wp04-F008 — MEDIUM — 内部不一致
- propagation_surface: research → plan（调研完整性读法）
- artifact: `.specify/specs/122-super-sub-channel/research.md:203`（对 `:229`、`:334-370`）
- statement: 新增的 `--remote` 处置段把「未对这三项发起任何会话」归因于「探测零副作用边界」，但 § 本机实测 本身启动进程并建立会话，不受探测的零副作用约束；该括注误用了边界。
- evidence: `:203`「本机实测未对这三项发起任何会话（探测零副作用边界，见 § Q3.c）」；§ Q3.c 的零副作用论证（`:229`）主语是**探测脚本**——「探测只**读**一个文件…不执行目标 CLI」；而 § 本机实测（`:334-370`）实际执行了 `qodercli --version`、`--help`、`--__bogus_flag__` 与 `qodercli --acp`（建立 ACP 会话并取得 `initialize` 响应）。「未测 `--remote`」是调研范围选择，不是探测边界的推论。
- category: 内部不一致（边界误用）

### r2-wp04-F009 — LOW — 内部不一致
- propagation_surface: research → plan
- artifact: `.specify/specs/122-super-sub-channel/research.md:459,473-475,484,485,487`
- statement: § 冲突 的三元组表自述「每条冲突的每一侧各一行」，但冲突 10 把两个 URL 压进一格、冲突 11 两侧合为一行。
- evidence: `:459`「本节各条所引外部事实的三元组统一登记在下表（每条冲突的每一侧各一行…）」；`:484` 冲突 10「实际抓取页」格内含 `https://agentclientprotocol.com/get-started/introduction ；https://agentclientprotocol.com/protocol/v1/overview` 两个 URL 共用一个 published/accessed；冲突 11 两侧（`--remote` 行与 `--plugin-dir` 行）只有 `:485` 一行，`:487` 脚注说明「两侧引文同出一页…其三元组相同」。对照冲突 6 的三侧三行（`:473-475`）。
- category: 内部不一致（证据形态，弱）

### r2-wp04-F010 — MEDIUM — 覆盖缺口（cross-domain）
- propagation_surface: research → plan → contracts → tasks
- artifact: `.specify/specs/122-super-sub-channel/research.md:5,10,13-15,203,308,311,322,639`
- statement: 本轮修复新增多处对读域外制品的**承重引用**（契约条款区间与逐条条款号、`requirements.md` 的 FR 计数 / FR-021 / Key Entities 条目），本包无法复算其存在性与内容；其中 `:308` 把「`requirements.md` § Key Entities 的 Channel 条目已登记三对象消歧」当作裁定证据。
- evidence: `:10`「义务归 `contracts/research.contract.md` 的 C-071…C-079」（区间声明；其中 C-073 / C-075 在本文件内无使用点）；逐条引用 C-072（`:12`、`:322`）、C-074（`:15`）、C-076（`:14`）、C-077（`:13`）、C-078（`:639`）；`:311`「`contracts/channel-owner.contract.md` C-016 / `contracts/capability-probe.contract.md` C-031 / C-032」；`:203`「`requirements.md` FR-021 的「零新增机制」封闭成员集」；`:308`「`requirements.md` § Key Entities 的 Channel 条目已登记三对象消歧」；`:5`「（35 FR / 13 SC）」。`cross-domain`：`contracts/*.contract.md`、`requirements.md`、`data-model.md`（`:229`/`:311` 的 E-4）均不在本包读域。
- category: 覆盖缺口（跨域引用未复算）

## 4. 边界与未判定项

- `cross-domain`（本包不下结论，具名交归并者）：`requirements.md`（`:5` 的 FR/SC 计数、`:203` 的 FR-021、`:308` 的 Key Entities Channel 条目、`:175`/`:186`/`:246`/`:292` 的 FR-015、`:280` 的 FR-029、`:295` 的 A-04、`:453` 的「§ 现状锚点」）；`plan.md` / `tasks.md` / `data-model.md`；`contracts/*.contract.md` 全部 6 份（C-009 / C-014 / C-016 / C-022 / C-024 / C-031 / C-032 / C-055 / C-056 / C-071…C-079 的实际条款内容、协议面描述符集、载体形态表、理由码封闭集）；`scripts/python/role-edge-check.py`（`:306` 的 `LOG_RECORD_SUFFIXES`、`:309` 的三字段读取断言）与 `scripts/python/validate-decision-tensions.py`（`:254` 的 `channel` 报告键）与 `tests/contract/test_role_edge_engine.py`（`:310`）。
- 第 1 轮未触碰、本轮复用的框架读数已在 § 0 具名并给出依据。
- 本包未修改任何文件、未提交、未推送、未派发子代理、未加载驱动/循环技能、未写状态脊。

## Rerun delta (attempt r2-wp04-a2-w2)

- **删除**：无——verdict 未证伪任何 finding 的主张本身（`A-10` 的判定值 `partially-resolved` 经 verdict 明示成立，被证伪的仅是其中一条证据子句）。
- **补强 / 证据修订**：`A-10` / wp04-F002（verdict `refuted-evidence`，severity_after HIGH，修订前后同为 HIGH）。判定值 `partially-resolved` 与残留缺口指向 `r2-wp04-F001` 均保留。被证伪的证据子句「结算值域（本框架七值 0 命中，剩余 `completed`/`failed`/`cancelled`/`unknown` 命中全部属协议侧枚举）」已按 verdict 的 `evidence_ref` 替换为直接重读读数：`research.md:316`「§ Termination 的每值正证据表可能需要说明该载体如何提供 `completed` 的独立验证机制（是否落入封闭四机制之一）」中 `completed` 属框架侧结算值（`shared/definitions/superagent-definitions.md:66-79` 七值集，非协议侧枚举），且同句复述「封闭四机制」计数；该行是否构成 `:15`（C-074）文件级「不复述其成员或计数」下的残留，需 `contracts/research.contract.md` C-074 原文裁定（`cross-domain`，本包不登记为新残留）。
- **修正指针**：`E-18` / wp04-F004（verdict `confirmed-with-pointer-defect`，HIGH 不变）。§1 该行「唯一权威落点」自述的行号指针由 preflight `:3` 修正为 `:24`（`:3` 实为「上收落点」）；主张、`resolved` 判定与严重级均不变。
- **其余 18 条逐字保留声明**：verdict 的 18 条 `confirmed` 检查〔`r2-wp04-F001`…`F010` 十条；round-1 判定 `A-09`、`F-30`、`B-18`、`B-19`、`A-11` 五条；声明检查「research.md 全量重检 + diff 76/31」「复用第 1 轮读数仅限本线未触碰文件」「无越域结论」三条〕对应的本文件文本逐字保留，未重写、未重跑分析。
- **逐字保留核对方式**：修订前（a2-w1，142 行，全文 SHA-256 `f9ffe8f885b97a6e746b4cbd0c9783a206c547c2e8261eb7cedabbe353387eec`）对未触及区段以 `sed -n` 取块哈希，修订后按行号位移逐块复算，全部一致——`h01-02`（1–2 行）`9b973286…328959a`、`h04-14`（4–14 行）`a20dbaab…52f4a57`、`h15-41`（原 15–41 → 新 17–43）`fb5e2f31…dc5cd89`、`hL43`（原 43 → 新 45）`6bcb5ecd…51154fb`、`h45-142`（原 45–142 → 新 47–144）`62dbbffb…3cf2b2` 均与修订前哈希相同；全文改动仅限 4 处：头部 attempt 行、§0 统计注记（插入 2 行）、§1 的 `A-10` 行、§1 的 `E-18` 行。
- **修订后严重级统计**：本轮新增 CRITICAL 0 / HIGH 4 / MEDIUM 5 / LOW 1（合计 10，不变）；第 1 轮本域 C/H 判定 7 条（`resolved` 5 / `partially-resolved` 2 / `unresolved` 0 / `invalidated-by-change` 0，不变）。
