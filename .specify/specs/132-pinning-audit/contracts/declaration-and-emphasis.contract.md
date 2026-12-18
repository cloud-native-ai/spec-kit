# Contract: 声明语法与强调语义（declaration-and-emphasis）

**Feature**: 132-pinning-audit → Feature 132 Pinning Audit（钉住审计）
**FR 覆盖**: FR-005, FR-006, FR-007, FR-008, FR-011
**载体**: `scripts/python/pin-audit.py`（引擎）、`shared/declarations/facts/pinning-declaration-kinds.yaml` / `pinning-forms.yaml` / `pinning-finding-labels.yaml` / `pinning-scan-surface.yaml`（事实）；语义 owner 为 `shared/definitions/pinning-definitions.md` 的审计声明与语义面；实体见 `data-model.md` E-1…E-7。

本契约规定内联声明的语法与键约束、locator 解析、声明种类与声明形态的值域、主题身份与强调组规则、第二 owner、双内联冲突以及预算委派与例外类。它不规定审计入口的 CLI / 退出码 / 读取形态（归 `audit-entry.contract.md`），不规定 owner 页写作与两传感器边界（归 `owner-and-sensors.contract.md`），不规定接线与分发（归 `wiring-and-distribution.contract.md`）。

## 条款

- **C-01** (marker grammar and closed key set): 一条 pin / emphasis 声明 MUST 是 HTML 注释块：首行逐字 `<!-- pin`（[[STR-002]]）、末行逐字 `-->`，块内每行一条 `key: value`；位于围栏代码块（` ``` ` / `~~~`）内的同形行 MUST NOT 被识别为声明。键集封闭为 11 键：`kind`、`form`、`site`、`sites`、`owner`、`theme`、`consumer`、`reason`、`review`、`exception`、`priority`；必填键为 `kind`、`form`、`site`、`theme`、`consumer`、`reason`、`review`。未知键、重复键、块内空白行、空值、缺必填键、未闭合块（首行之后至 EOF 无 `-->`，扫描在该块终止处收束）每项构成违规描述；**一块恰一条** `invalid-declaration` finding，消息 MUST 列出该块的全部违规。声明块与 `site` 点名的标题之间 MUST 只能有空白行或其他注释；**在站点 locator 按 C-03 解析成功之后**，最近的非空非注释行必须是该标题（标题文本相等）且声明所在载体路径 MUST 等于 site 路径，否则同样记 `invalid-declaration`（不误报 `stale-pin`）；站点 locator 解析失败（含标题缺失或重复）时只记 `stale-pin`，邻接性判定不适用。(FR-005)

- **C-02** (per-field constraints and fact-domain membership): `kind` MUST 属于 [[STR-005]] 事实成员、`form` MUST 属于 [[STR-006]] 事实成员；取值超出事实域记 `invalid-declaration`。`form: pointer` MUST 携带 `owner`；`kind: pin` MUST NOT 携带 `sites`；`kind: emphasis` MUST 携带 `sites`（以 `|` 分隔且 ≥2 项、无空项；主 `site` 是否属于 `sites` 归 C-06，越界记 `emphasis-incomplete`，不属字段矩阵违规）；`priority` MUST 为整数。`theme`、`consumer`、`reason`、`review` 为非空单行值；`exception` 可选，非空文本是唯一预算例外载体（无例外注册表）。(FR-005)

- **C-03** (locator grammar and resolution): locator MUST 采用 `path#Heading` 形态（path 与标题文本都非空）；目标文件 MUST 存在（文件而非目录）且标题文本（行首 `#` 运行与一个空格之后逐字相等）在目标文件中恰出现一次。**站点 locator 解析先行于 C-01 的邻接性判定**：目标文件不存在、标题出现 0 次或 >1 次即不可解析，只记 `stale-pin`，不再适用 C-01 邻接性；解析成功后才适用 C-01 邻接性（→ `invalid-declaration`）。在场的 `owner` locator 不可解析 → `dangling-pointer`。载体或目标不可读（OSError / UnicodeDecodeError）MUST NOT 记为解析失败：记 `unreadable-carrier`（path 与 reason 可见；每不可读路径一条，按解析后的绝对路径去重，line 1，identity `—`，触发条件与 C-13 / E-6 同一）并强制退出 3；不可读目标同时进入 `unreadable` 清单并跳过该声明后续判定。(FR-006)

- **C-04** (closed domains owned by the declaration facts): 声明种类、声明形态与 finding 标签的值域 MUST 由声明层四份事实拥有；引擎启动时 MUST 通过 `scripts/python/declaration_reader.py` 读取三份 closed-set 事实并校验其成员集等于引擎的可发出条件表（`KINDS` / `FORMS` / `LABELS`）；该条件表只是引擎的发射词汇表（emission vocabulary），不是第二值域 owner——事实仍是唯一 owner，失配时引擎失败关闭而不采用自己的表。任何事实缺失、损坏、结构不合或成员集失配 MUST 为输入错误（退出 2，不输出读数），绝不降级为 finding 或静默默认。引擎 MUST 校验每个发出的标签属于 [[STR-007]] 事实成员。(FR-011)

- **C-05** (theme identity and the two groupings): 主题身份 MUST 为存在 `owner` 时的 owner 目标，否则为逐字 `theme` 文本。审计按主题身份分组执行强调规则（C-06）；另按逐字 `theme` 文本分组执行第二 owner 比较（C-07）。两个分组 MUST NOT 互相替代；组内合并 MUST NOT 依据路径邻近或文本相似度；单站点组无需强调声明。(FR-007)

- **C-06** (emphasis completeness and drift): 主题组 ≥2 站点时 MUST 恰存在一个 `kind=emphasis` 声明，位于其主 `site`（MUST 属于 `sites`）邻近，且其 `sites` 列出组的完整站点集合。`sites` 列出的站点无 pin 声明、同一组内第二条及以后的 emphasis 声明、或主 `site` 不在 `sites` 内 MUST 记 `emphasis-incomplete`（锚点为相关 emphasis 声明）；列出站点的 pin 声明主题身份**或逐字 `theme` 文本**与强调声明不一致 MUST 记 `emphasis-drift`（报在列出站点声明）；组内未列入 `sites` 的 pin 成员 MUST 记 `undeclared-duplicate`（每未列站点一条）；组内无 emphasis 声明且 ≥2 个不同站点各持 pin 时，每个成员 MUST 记 `undeclared-duplicate`。(FR-007)

- **C-07** (second owner): 同一逐字 `theme` 文本组内，权威值集合（在场 `owner` 目标或其缺失各计一值）出现 ≥2 个不同值 MUST 记 `second-owner`：每组一条，锚在 `(path, line)` 序首个成员，identity 为该成员 site。同权威的重复文本 MUST 走强调规则而非 `second-owner`；镜像、测试字面量与 dated 记录由扫描面构造排除，不产生该 finding。(FR-007)

- **C-08** (double-inline conflict): 同一站点 ≥2 条 `kind: pin` 且 `form: inline` 的声明 MUST 记 `double-inline-conflict`，除非它们的 `priority` 全部非空且两两不同；规则只覆盖 `kind=pin`（emphasis 声明与 inline pin 共用主站点不算冲突）。每冲突站点一条 finding，锚在 `(path, line)` 序首个 inline 声明，identity 为站点 locator。(FR-007)

- **C-09** (budget delegation and exception presentation): 预算读数 MUST 仅对 `kind: pin` `form: inline` 的声明计入载体。每个携带 `kind: pin` `form: inline` 声明的 `skills` 族载体 MUST 各委派既有 owner `skills/external/improve-skills/scripts/skill-shape.py <carrier> --json` 一次（rc 10 → `over-budget`、rc 0 → `within-budget`、其余或 owner 缺失 → `not-evaluable`）；`instruction` 面 MUST 取声明行之前最近一条 `## ` 节，在该节内解析既有节字节上限 [[STR-008]] 的 `N B` 上限并与节 UTF-8 字节数比较（缺上限 / 无节 / 不可读 → `not-evaluable`）；`templates` 与 `shared` 族载体读 `not-evaluable`，MUST NOT 读为 `within-budget`。超预算载体若含任一带 `exception` 的 inline 声明，则每条带例外声明 MUST 进入 `exceptions` 输出类（`identity` = 站点 locator，`reason` = exception 文本）且 MUST NOT 发 finding；否则 MUST 在首个 inline 声明行发一条 `budget-exceeded`（每载体一条）。MUST NOT 另建例外注册表或静默放行超预算。(FR-008)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-01 / C-02 | FR-005 | 语法与字段矩阵红/绿 fixture：一块一条 `invalid-declaration` 且列全违规；围栏样例不识别 |
| C-03 | FR-006 | locator 红/绿 fixture：缺 `#` / 缺标题 / 重复标题 / 不可读目标 |
| C-04 | FR-011 | 事实读取与启动一致性：缺 / 坏 / 失配事实退出 2；发出标签按事实校验 |
| C-05 / C-06 / C-07 / C-08 | FR-007 | 强调组 / 第二 owner / 双内联冲突矩阵红/绿 fixture |
| C-09 | FR-008 | skills / instruction / shared 三类预算 fixture 与 exception 类 fixture |
