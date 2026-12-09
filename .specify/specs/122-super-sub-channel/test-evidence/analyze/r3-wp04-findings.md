# analyze-r3-wp04 findings — 122-super-sub-channel（第 3 轮增量复检）

- line `122-super-sub-channel` / run `r20261209T035636Z-122a` / stage `analyze` / stage_attempt **3** / package `analyze-r3-wp04`
- 读域（文件级）：`.specify/specs/122-super-sub-channel/research.md`（**全量重检**，641 行）；框架 owner 页只读交叉核对：`shared/definitions/superagent-definitions.md`、`shared/definitions/subagent-definitions.md`、`.specify/constitution.md`、`skills/internal/run-agent/SKILL.md`、`skills/internal/run-agent/references/dispatch-preflight.md`、`skills/external/sdd-loop-driver/references/dispatch-recipes.md`、`skills/external/sdd-loop-driver/scripts/stage-runner.sh`、`skills/internal/create-team/scripts/dispatch.sh`
- 唯一写面：本文件；基线：第 2 轮合并报告 `test-evidence/analyze/merged-report-r2.md`（新增 HIGH 15；第 1 轮 C/H → resolved 25 / partially 7 / unresolved 0）+ 第 2 轮本包 `r2-wp04-findings.md`
- 口径 owner：`skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`
- 纪律：只读；未修改任何制品（本文件除外）；未提交、未 push、未派发子代理、未加载驱动技能、未写状态脊

## 0. 统计

### 0.1 第 2 轮归属本读域的 CRITICAL/HIGH 四态计数（门判据口径）

| 判定 | 条数 | ID |
|---|---|---|
| **resolved** | **4** | `F-56`(=r2-wp04-F001)、`F-57`(=F002)、`C-23`(=F003)、`F-58`(=F004) |
| partially-resolved | 0 | — |
| unresolved | 0 | — |
| invalidated-by-change | 0 | — |

### 0.2 本轮新增 findings（按严重级）

| 严重级 | 条数 | ID |
|---|---|---|
| CRITICAL | 0 | — |
| HIGH | 0 | — |
| MEDIUM | **3** | `r3-wp04-F001`（duplication）、`r3-wp04-F002`（inconsistency）、`r3-wp04-F003`（inconsistency） |
| LOW | 0 | — |

### 0.3 第 1 轮承接残留（补充口径；不计入 §0.1）

| 原 ID | 第 2 轮判定 | 第 3 轮判定 | 依据 |
|---|---|---|---|
| `A-10`（wp04-F002，HIGH） | partially-resolved（残留 → `F-56`） | **resolved** | 残留随 `F-56` 修复清除（见 §1 补充行） |
| `A-11`（wp04-F007，HIGH） | partially-resolved（实现阶段义务） | **partially-resolved（未变）** | 框架源本轮未触碰（`git diff --stat 32f4753ee..HEAD -- shared/ skills/ scripts/` 输出为空）；载体 `skills/internal/run-agent/SKILL.md:131-135` 仍逐字列出七字段 |

### 0.4 本轮复检范围与依据

| 载体 | 本轮动作 | 依据 |
|---|---|---|
| `research.md` | **全量重读（641 行）+ `git diff 32f4753ee..HEAD`**（1 file changed，9 insertions / 7 deletions，4 个 hunk：`:171` / `:182` / `:252` / `:300-321` 块） | touched-loci：`4d6177909` 改过该文件；第 2 轮基线提交为 `32f4753ee` |
| `superagent-definitions.md`、`dispatch-preflight.md`、`run-agent/SKILL.md`、`constitution.md`、`dispatch-recipes.md`、`dispatch.sh` | 本轮重读（见 §4） | 交叉核对修复所依据的框架事实 |
| `subagent-definitions.md`、`stage-runner.sh` | **复用第 2 轮读数（具名）** | `git diff --stat 32f4753ee..HEAD -- shared/ skills/ scripts/` 为空（本线未触碰框架源）；本轮无 finding 依赖其正文 |

## 1. 第 2 轮 C/H 逐条判定（本读域 4 条）

| 原 ID | 第 2 轮严重级 | 判定 | 证据（当前 `research.md` 行号；对照框架页） |
|---|---|---|---|
| `F-56` / r2-wp04-F001 | HIGH | **resolved** | `:15`、`:164` 自述保留且 `:164` 收紧为「每行只写…可表示性判断，读者按路径到 owner 页读成员集」；`:171`（Q2.a）与 `:182`（Q2.b）重写为无成员名的可表示性句——两行均带「（具体成员按指针到 owner 页读取）」。机械复核：消息类四令牌（`ack` / `answer` / `result` / `attention-escalation`）全文 0 命中；上行要素散文短语（`证据指针` / `并发读数` / `显式异常行` / `result or deliverable`）0 命中；owner 页 `shared/definitions/superagent-definitions.md:48` 五要素在读域内无复述。协议侧槽位名（`Artifact` / `metadata` / `TaskStatus.message` / `session/update` / stop reason）属 A2A/ACP 事实，不在自述禁复述范围内。 |
| `F-57` / r2-wp04-F002 | HIGH | **resolved** | `:313` 重写：能力探测为「**独立附加段（独立判定）**」「**不是**五族前置检查的第五族或表内成员项」；通则「以五族表项为范围、本特性零改动它」；探测读数非 ok 时「落 `stdio` 通道并具名回退，**不停线派发**，也不改变五族任一族的既有失败处置」。交叉核对 preflight：`:3` 通则原文、`:5`「五族前置检查」节标题、`:9-15` ①–⑤ 检查表、`:17-24` 失败处置链、`:24`「本表是 preflight 的唯一权威落点」——该文件仅一张检查表，「任一项」指向该表项，scope 读法成立。证据边界：scope 裁定落在 research.md，owner 文件本轮未改；持续有效性依赖同行为探测段登记的撰写义务（实现阶段把该段写成非门禁输入）。`:313` 另引 C-006 / C-028 / FR-009（`cross-domain`，内容未核）。 |
| `C-23` / r2-wp04-F003 | HIGH | **resolved** | `:307` 现为六个选择记录字段逐一给出定义 / 值域指针 / 落点：`channel`（值域 `protocol` / `stdio`；`data-model.md` E-3 / E-1 + `channel-owner.contract.md` C-006）、`channel_reason`（封闭四值；同上）、`capability_reading` / `capability_reason`（E-2；选择记录取值 MUST 与所引用探测记录 E-4 的同名读数一致）、`channel_preference`（派发声明输入；两值 / 缺省；owner = `requirements.md` FR-003；落点 E-3 附加字段或派发配方）、`capability_probe_ref`（E-4 的仓库相对路径；非空且 MUST 可解析；形态归 E-3 / E-4）。旧矛盾（六者全落 attempt/sidecar vs `capability_*` 为探测记录读数）以「两种记录上的同名读数一致」调和。证据边界：FR-003、E-1…E-4、C-006 内容属 `cross-domain` 未核；该行的修复方式另引入 `r3-wp04-F001/F002/F003`（见 §2）。 |
| `F-58` / r2-wp04-F004 | HIGH | **resolved** | `:303` 新增段：本特性在 owner 页「**新增恰一节** `## Communication Channel (通信通道)`」，位置为 § The super↔sub Protocol 之后、§ Termination 之前；「下表各行的「否，零改动」判定只指**既有节**」。`:310` 的边界声明义务改挂「**新增的** `## Communication Channel (通信通道)` 节（见本节首段）」。owner 页核对：`superagent-definitions.md` 现有 10 个节标题（`:5` 起）不含 Communication Channel；标题形制（英文 + 中文括注）与既有节一致；位置有效（§ The super↔sub Protocol 在 `:42`，§ Termination 在 `:62`）。「零改动 vs MUST 新增」互斥已由作用域切分消除。 |

补充行（第 1 轮承接，不计入 §0.1 四态计数）：

| 原 ID | 判定 | 证据 |
|---|---|---|
| `A-10`（wp04-F002，HIGH） | **resolved** | `:318` 重写为「结算值域、每值正证据要求与其独立验证机制的封闭成员集均由该节拥有，本节不复述」——第 2 轮记录的 `completed` 与「封闭四机制」计数复述已移除；与 owner 页 `superagent-definitions.md:64-79`（§ Termination 拥有值集 / 每值证据 / 封闭四机制）逐项对应。其「上行要素散文复述」残留同 `F-56` 证据已清。 |
| `A-11`（wp04-F007，HIGH） | **partially-resolved（未变）** | 本轮重读 `skills/internal/run-agent/SKILL.md:131-135`：仍逐字列出 `parent_identity` … `return_channel` 七标识符并称「never copied here」；框架源本线未写（diff 空）。`research.md:314` 仍登记「实现阶段 MUST 转引用」义务。任务侧认领属 `cross-domain`（`tasks.md` 不在本包读域）。 |

## 2. 本轮新增 findings（修复引入）

### r3-wp04-F001 — MEDIUM — duplication

- **id**: `r3-wp04-F001`
- **severity**: MEDIUM
- **category**: duplication（One Source of Truth 复制；由 `C-23` 修复引入）
- **artifact**: `.specify/specs/122-super-sub-channel/research.md:307`
- **statement**: 修复在 Q6 § The super↔sub Protocol 行内一边声明唯一 owner、一边把 owner 拥有的枚举成员名、计数与缺省值直接复述——`channel`（`protocol` / `stdio`）、`channel_reason`（封闭四值）、`channel_preference`（封闭两值 `auto` / `stdio-only`、缺省 `auto`）；同句已分别把值域 owner 指给 `data-model.md` E-3 / E-1、`contracts/channel-owner.contract.md` C-006 与 `requirements.md` FR-003。该复述不属于 One Source of Truth 允许的三种合法副本（机器再生成 / 测试钉住字面量 / 不被引作现状的带日期记录），owner 变更时此处静默漂移。
- **evidence**: `:307` 原文「`channel`（`protocol` / `stdio`）与 `channel_reason`（封闭四值）的值域与落点见 `data-model.md` E-3 / E-1 与 `contracts/channel-owner.contract.md` C-006」「封闭两值 `auto` / `stdio-only`、缺省 `auto`，其具名定义与设定者的唯一 owner 是 `requirements.md` FR-003」；修复前该行只枚举六个字段名、无值域内容（`git diff 32f4753ee..HEAD` 旧行）；`.specify/constitution.md:345-353`（XIV One Source of Truth，合法重复仅三种）；同文件既有同值副本 `:254`、`:310`（`protocol` / `stdio`）说明该值域已多份复制；同类先例第 2 轮 `A-14`（tasks 在指针句内硬编码 owner 计数，MEDIUM）。
- **propagation_surface**: research → contracts → tasks / 实现（owner 值域变更时 research 侧副本不随动，下游无法判断哪份现行）

### r3-wp04-F002 — MEDIUM — inconsistency

- **id**: `r3-wp04-F002`
- **severity**: MEDIUM
- **category**: inconsistency（同一事实的 owner 归属互斥且未声明投影链；由修复引入）
- **artifact**: `.specify/specs/122-super-sub-channel/research.md:252`、`:303`、`:307`
- **statement**: 同一对象（`channel` / `channel_reason` 值域）被三处归属给不同 owner 且未声明优先 / 投影链：`:252`「值域归 owner 页新增的 `## Communication Channel (通信通道)` 节」；`:303`「（该新增节）内容与义务归 `contracts/channel-owner.contract.md` C-001…C-019 与 C-080」；`:307`「值域与落点见 `data-model.md` E-3 / E-1 与 `contracts/channel-owner.contract.md` C-006」。实现阶段撰写新节时按 `:252` 须把值域放进节内、按 `:303` / `:307` 值域又归契约与 data-model——两种读法分别导致重复 owner 或 `:252` 失实；同时 `:310` 只要求该节写「一句显式边界声明」，与 `:252` 赋予该节的值域职责不一致。
- **evidence**: 三处引文如上（`:252`、`:303`、`:307` 原文）；`:252` 旧文为「值域归本线通道节」悬空指针（第 2 轮 `E-34`），修复替换指针目标时与同批新增的 `:303` / `:307` 归属未对齐；`.specify/constitution.md:345-353`（事实须有唯一 owner）；第 2 轮先例 `A-13`（两套词表未规定谁 governs，MEDIUM）。
- **propagation_surface**: research → contracts → 实现（owner 页新节与 C-006 条款实现可能各自成为第二 owner）

### r3-wp04-F003 — MEDIUM — inconsistency

- **id**: `r3-wp04-F003`
- **severity**: MEDIUM
- **category**: inconsistency（同格全集声明与例外互斥；由修复引入）
- **artifact**: `.specify/specs/122-super-sub-channel/research.md:307`
- **statement**: 同一行内「六者全部落在**既有 attempt / sidecar 记录的附加字段**上」与 `channel_preference` 的「落点同为 E-3 的既有记录附加字段（**或派发配方**）」互斥——「派发配方」是命令形态手册而非派发记录，若取该备选落点则六字段全集声明为假；该歧义决定 `channel_preference` 是否必须持久化进 E-3 记录并被记录侧测试断言。
- **evidence**: `:307` 两句原文；`skills/external/sdd-loop-driver/references/dispatch-recipes.md:3`（配方 = 阶段派发操作手册 / 命令形态，非记录载体）与 `:5`（单一事实落点声明）；修复前旧行有「六者全部落在…附加字段上」而无「（或派发配方）」（`git diff 32f4753ee..HEAD`）；`data-model.md` E-3 schema 及其测试属 `cross-domain`，本包不判现状。
- **propagation_surface**: research → `data-model.md` E-3 schema → 记录校验测试 / 实现（是否持久化两种读法并存）

## 3. 第 2 轮本域 MEDIUM/LOW 处置（补充；不参与 C/H 门判据）

| 原 ID | 严重级 | 处置 | 读数 |
|---|---|---|---|
| `F-59` / r2-wp04-F005 | MEDIUM | **open（未变）** | `:292` 消歧句、`:185` / `:186` 未豁免句均未改动（diff 未触及该区） |
| `E-34` / r2-wp04-F006 | MEDIUM | **partially addressed** | `:252` 指针目标改为已声明的新节（悬空指针半已闭）；`contracts/channel-selection.contract.md` 在 research.md 仍零引用（grep 0 命中）；归属歧义另立 `r3-wp04-F002` |
| `C-24` / r2-wp04-F007 | MEDIUM | **open（未变）** | `:308` 行文本未变：`LOG_RECORD_SUFFIXES` 仍无成员、行号与复算命令（`cross-domain`） |
| `F-60` / r2-wp04-F008 | MEDIUM | **open（未变）** | `:203` 未变（`--remote` 处置段对零副作用边界的误用仍在） |
| `E-35` / r2-wp04-F010 | MEDIUM（`cross-domain`） | **open（范围扩大）** | 未变且本批新增更多跨域承重引用（E-1…E-4、FR-003、C-006 / C-028、C-001…C-019 / C-080） |
| `F-61` / r2-wp04-F009 | LOW | **open（未变）** | `:459`、`:484-489` 三元组表粒度偏差未改 |

## 4. 本轮读的文件与复用声明

本轮重读：

1. `.specify/specs/122-super-sub-channel/research.md`（全量 641 行 + `git diff 32f4753ee..HEAD`，9+/7-，4 个 hunk）
2. `shared/definitions/superagent-definitions.md`（全文 207 行）
3. `skills/internal/run-agent/references/dispatch-preflight.md`（全文 28 行）
4. `skills/internal/run-agent/SKILL.md`（`:100-159`）
5. `.specify/constitution.md`（全文 675 行）
6. `skills/external/sdd-loop-driver/references/dispatch-recipes.md`（`:1-30` + 关键词 grep）
7. `skills/internal/create-team/scripts/dispatch.sh`（`carrier` grep → `:173` 仍为 `c2-subprocess`，与 `:253` 声明一致）
8. 基线：`test-evidence/analyze/merged-report-r2.md`、`test-evidence/analyze/r2-wp04-findings.md`
9. 口径 owner：`skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`

复用第 2 轮读数（具名；依据：`git diff --stat 32f4753ee..HEAD -- shared/ skills/ scripts/` 为空 = 本线未触碰框架源）：`shared/definitions/subagent-definitions.md`（并发义务指针；本轮无 finding 依赖其正文）、`skills/external/sdd-loop-driver/scripts/stage-runner.sh`（本轮无 finding 依赖其正文）。

## 5. 边界与异常行

- `cross-domain`（本包不判定，具名交归并者）：`requirements.md`（FR-003、FR-009、FR-021、§ Key Entities、`:5` 的 35 FR / 13 SC）、`plan.md`、`data-model.md`（E-1…E-4）、`contracts/*`（C-001…C-019 / C-080 / C-006 / C-016 / C-028 / C-031 / C-032 / C-071…C-079 的实际内容）、`tasks.md`（`A-11` 转引用义务的认领）、`scripts/python/role-edge-check.py`（`LOG_RECORD_SUFFIXES`）、`.specify/features*`。
- 本轮新增 0 条 CRITICAL/HIGH → 按 owner §5.5 无需新增验证波（MEDIUM 跳过验证）；§1 的判定与证据指针供归并者复核。
- 本文件是唯一写面；未越域作判定，未修改任何制品。
- **异常行：未发现异常。**