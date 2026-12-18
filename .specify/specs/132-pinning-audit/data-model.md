# Data Model — 132-pinning-audit（Pinning Audit / 钉住审计）

**Feature**: `132-pinning-audit` → Feature 132 Pinning Audit（钉住审计）
**Date**: 2026-12-18
**Status**: design model — post-implementation meanings live in `shared/definitions/pinning-definitions.md`（120 owner 页新增的审计声明与语义面）, machine domains in the four `shared/declarations/facts/pinning-*.yaml` facts; this file records the entity set, invariants and validation rules that contracts and guards enforce.

## Entities

### E-1 — Pin Declaration（钉住声明）

一条声明由单个 HTML 注释块承载；身份由载体路径 + 行号派生，不新铸 id。

| Field | Required | Domain / rule |
|-------|----------|---------------|
| `kind` | yes | [[STR-005]] fact: `pin` \| `emphasis` |
| `form` | yes | [[STR-006]] fact: `pointer` \| `inline` |
| `site` | yes | locator `path#Heading`（E-2）；声明块所在位置紧邻的标题 |
| `sites` | iff `kind=emphasis` | `\|` 分隔的 ≥2 个 locator，无空项；`kind=pin` 禁止（主 `site` 是否在 `sites` 内归 E-5a，越界记 `emphasis-incomplete`，不属字段矩阵违规） |
| `owner` | iff `form=pointer`（`inline` 可选） | locator `path#Heading`，指向被钉内容的权威 |
| `theme` | yes | 单行逐字摘录；无 `owner` 时为身份键；第二 owner 与漂移比较的逐字半边 |
| `consumer` | yes | 非空 token，命名必须到达被钉内容的读者 |
| `reason` | yes | 非空单行；证据指针或声明的高代价规则 |
| `review` | yes | 非空单行；复核 / 停止条件 |
| `exception` | no | 非空文本；唯一的预算例外载体（无例外注册表） |
| `priority` | no | 整数；仅用于同站点两条 `kind=pin` `form=inline` 的裁决 |

物理形态：首行逐字 [[STR-002]]、末行逐字 `-->`、块内每行一条 `key: value`；键集封闭（11 键：`kind` / `form` / `site` / `sites` / `owner` / `theme` / `consumer` / `reason` / `review` / `exception` / `priority`），必填 7 键（`kind` / `form` / `site` / `theme` / `consumer` / `reason` / `review`）。围栏代码块（` ``` ` / `~~~`）内的同形行不是声明；声明块与 `site` 点名标题之间只能有空白行或其他注释。**无 pin 生命周期状态字段**——陈旧与其他缺陷一律投影为 finding（E-6）。

**关系**：E-1 → E-2（site）/ E-3（声明事实）/ E-5（主题组）/ E-6（findings）/ E-7（预算与例外）。

### E-2 — Locator & Site Resolution（定位符与站点解析）

`<repo-relative path>#<heading text>`：path 与标题文本都非空；目标文件存在且恰有一个标题文本（行首 `#` 运行与一个空格之后逐字相等）等于该标题。`site` 不可解析 → `stale-pin`；`owner` 不可解析 → `dangling-pointer`；载体或目标文件不可读（OSError / UnicodeDecodeError）→ `unreadable-carrier`（path + reason；每不可读路径一条，见 E-6）且退出码 3，不得当作解析失败。站点 locator 解析成功但声明块最近的非空非注释行标题不等于 `site` 标题、或声明所在载体路径不等于 site 路径 → `invalid-declaration`（不误报 `stale-pin`）。

### E-3 — Declaration Facts（声明事实）

四份事实落 `shared/declarations/facts/`，一份事实一个文件，路径即身份；在 `shared/declarations/contract.yaml` 以 flat-key 追加登记（R2）。必填键：`fact` / `kind` / `statement` / `consumers`（`scripts/python/pin-audit.py`）/ `former_carriers`。

| Fact file (slug) | Kind | Owns |
|------------------|------|------|
| `pinning-declaration-kinds.yaml`（[[STR-005]]） | `closed-set` | `pin` / `emphasis` |
| `pinning-forms.yaml`（[[STR-006]]） | `closed-set` | `pointer` / `inline`（pointer 携带 owner 目标；inline 在裁决点携带被钉文本） |
| `pinning-finding-labels.yaml`（[[STR-007]]） | `closed-set` | 10 个标签：`invalid-declaration` / `dangling-pointer` / `emphasis-incomplete` / `emphasis-drift` / `undeclared-duplicate` / `second-owner` / `stale-pin` / `double-inline-conflict` / `budget-exceeded` / `unreadable-carrier` |
| `pinning-scan-surface.yaml`（[[STR-004]]） | `mapping` | `rule` = [[STR-003]]、3 族 source/runtime、`instruction_surface` = `.specify/instructions.md`、至少 3 条 `exclusions`、5 条 `non_observable` |

事实是这些值域与扫描面的唯一机器 owner；语义含义归 120 owner 页（E-9）。引擎的可发出条件表只是发射词汇表（启动时与事实成员集做相等断言，失配即退出 2），不构成第二值域 owner。事实缺失 / 损坏 / 结构不合 / 与引擎条件表失配 → 退出 2，绝不降级为 finding（E-8）。

### E-4 — Scan Surface（扫描面）

由 [[STR-004]] 的 `statement` 拥有，引擎不持有根列表：

- 族 `skills`：source `skills` / runtime `.specify/skills`；
- 族 `templates`：source `templates` / runtime `.specify/templates`；
- 族 `shared`：source `shared` / runtime `.specify/shared`；
- 规则 [[STR-003]]（`source-shadows-runtime`）：某族 source 根存在时选 source 并遮蔽其 runtime 根，否则取存在的 runtime 根；仅当**没有任何** source 族目录存在时，才把 instruction 面（`.specify/instructions.md`）纳入扫描；
- 扫描对象为选中根下全部 `*.md`（递归、按路径排序）；
- 排除项（至少 3 条；实现事实含 3 条）由构造不落入扫描面：扫描源的机器再生成镜像副本、测试载体与夹具、spec 目录下的 dated 记录；
- 不可观测面（恰 5 条）：某段文本是否本应被钉住；某条钉住是否改善运行时遵守；运行时遵守读数本身（归 prompt-adherence 引擎）；某条钉住的理由是否成立；强调是否改善注意力。

### E-5 — Theme Identity & Theme Group（主题身份与主题组）

主题身份 = 存在 `owner` 时为 owner 目标，否则为逐字 `theme` 文本。审计按主题身份分组执行强调规则（E-5a）；另按逐字 `theme` 文本分组执行第二 owner 比较（E-5b）。两个分组回答不同问题，互不替代；单站点组无需强调声明。

- **E-5a Emphasis group**：组内恰一个 `kind=emphasis` 声明（置于主 `site` 邻近，`site` ∈ `sites`），其 `sites` 列出全组站点。组内第二个及以后的 emphasis → `emphasis-incomplete`；主 `site` 不在 `sites` 内 → `emphasis-incomplete`（唯一标签；不记 `invalid-declaration`）；`sites` 列出的站点无 pin 声明 → `emphasis-incomplete`（锚在相关 emphasis 声明；identity = 该 emphasis 声明的 site locator，见 E-6）；列出站点的 pin 声明身份或逐字 `theme` 与强调声明不一致 → `emphasis-drift`（报在该站点声明）；组内未列入 `sites` 的 pin 成员 → `undeclared-duplicate`；组内无 emphasis 声明且 ≥2 个不同站点各持 pin → 每个成员一条 `undeclared-duplicate`。
- **E-5b Second owner**：同一逐字 `theme` 文本组内，权威值集合（`owner` 目标或其缺失各计一值）≥2 个不同值 → `second-owner`（每组一条，报在首个成员，identity = 该成员 site）。

### E-6 — Finding（审计发现）

| Field | Content |
|-------|---------|
| `label` | [[STR-007]] 事实成员（每个发出的标签都按事实校验） |
| `path` | 仓库相对载体路径（声明所在文件，或不可读文件） |
| `line` | 1 起的声明标记行（不可读文件为 1） |
| `message` | 一句陈述性句子，点名被违反的规则 |
| `identity` | 声明类 finding 为锚点声明的 site locator；`unreadable-carrier` 为 `—` |

10 个标签的触发条件与锚点：`invalid-declaration`（语法/字段矩阵违规（不含主 `site` 不在 `sites` 内，见 E-1 / V-03），一块一条、消息列全部违规；或站点 locator 解析成功但邻接性不符，见 E-2 / V-04；锚在该声明）；`dangling-pointer`（`owner` 不可解析；锚在该声明）；`stale-pin`（`site` 不可解析，含目标文件不存在、标题 0 次或 >1 次；解析先行于邻接性判定，解析失败只记本标签、不再判邻接性；锚在该声明）；`emphasis-incomplete`（E-5a 三种情形：第二条 emphasis、主 `site` 不在 `sites` 内、列出站点无 pin 声明；锚在相关 emphasis 声明，identity 为该 emphasis 声明的 site locator）；`emphasis-drift`（锚在列出站点声明）；`undeclared-duplicate`（锚在未列入成员声明）；`second-owner`（每组一条，锚在首个成员）；`double-inline-conflict`（同一站点 ≥2 条 `kind=pin` `form=inline` 且非全部 priority 非空且两两不同；每站点一条，锚在首个 inline）；`budget-exceeded`（超预算载体无 exception；每载体一条，锚在首个 inline 声明）；`unreadable-carrier`（扫描面文件或 locator 目标文件不可读（OSError / UnicodeDecodeError），不得当作解析失败；每不可读路径一条，按解析后的绝对路径去重，line 1，identity `—`；不可读目标同时进入 `unreadable` 清单并跳过该声明后续判定）。

### E-7 — Budget Reading & Exception（预算读数与例外）

| Field | Content |
|-------|---------|
| `budget[].path` | 承载至少一条 `kind=pin` `form=inline` 声明的仓库相对路径 |
| `budget[].kind` | 载体所属扫描族（`skills` / `templates` / `shared`）或 `instruction` |
| `budget[].reading` | `within-budget` / `over-budget` / `not-evaluable`（三值封闭） |

委派规则：`skills` 族 → 既有 `skill-shape.py <carrier> --json`（rc 10 → `over-budget`、rc 0 → `within-budget`、其余 / owner 缺失 → `not-evaluable`）；`instruction` 面 → 声明行之前最近 `## ` 节的字节数 vs [[STR-008]] 声明的 `N B` 上限（缺节 / 缺上限 / 不可读 → `not-evaluable`）；`templates` / `shared` 族 → `not-evaluable`。超预算：有任一带 `exception` 的 inline 声明时每条带例外声明进入 `exceptions` 输出类（`identity` + `reason`），不发 finding；否则发 `budget-exceeded`。`exception` 字段是唯一例外记录，无例外注册表；`exceptions` 是输出类，不是 finding label。

### E-8 — Audit Reading（审计读数）

读时派生、零持久化。`--json` 顶层键固定：`workspace_root`（仓库相对；与宿主仓库根重合时为 `.`）、`families`（已扫描族名，按事实声明序）、`scanned`（实际扫描根，仓库相对，同序，按路径排序写在根内载体）、`declarations`（每项 `path`/`line`/`site`/`kind`/`form`，按 `(path,line)` 排序）、`findings`（E-6，按 `(path,line,label)` 排序）、`budget`（E-7，按 `path` 排序）、`exceptions`（每项 `identity`/`reason`，按内部 `(path,line)` 排序）、`unreadable`（每项 `path`/`reason`，按路径排序）、`not_observable`（[[STR-004]] 的 5 条）、`exit_scope`（`clean` / `findings` / `unreadable-carrier`，与进程退出码匹配）。文本形态含 `scope:`、`declarations:`、`findings:`、`budget:`、`exceptions:`、`unreadable:`、`not observable:` 清单与固定缺席陈述（同时含英文句与中文句 `声明缺席既非遵从也非缺陷；本审计只观测交付面`）。两形态同 finding 集；无 score / ranking / coverage% / adherence 结论。同树两跑逐字节一致。

退出码封闭四态：0 干净（exceptions 可呈现）；1 至少一条 finding；2 用法或输入错误（未声明选项含 `--` 之后、缺失/非法 workspace root、声明事实缺失/损坏/结构不合/失配）；3 至少一个 `unreadable-carrier` 触发（载体或目标不可读；findings 仍打印，3 优先于 1）。`--workspace-root` 缺省经 `declaration_reader.find_repo(<引擎路径>)`，返回 `.specify` 时取其 parent；显式值必须是已存在目录。

### E-9 — Owner Semantics & Two Axes（owner 语义与两轴）

`shared/definitions/pinning-definitions.md` 是 pin audit 语义的唯一定义点（新增第 12 面「审计声明与语义」）：声明语法/键集/必填/键间约束、`path#Heading` locator、声明种类与声明形态含义、主题身份与强调组规则、10 个标签含义、扫描面与 5 条不可观测面的诚实边界、两传感器边界与「声明缺席既非遵从也非缺陷」陈述。

**两轴显式区分**：Declaration Form（声明形态）∈ {`pointer`, `inline`}（来自 [[STR-006]]，声明载荷形态）与 Pin Forms（钉形态）四成员闭集 {`pointer`, `contract-line`, `executable-pin`, `regenerated-copy`}（既有放置形态，带 rank）不是同一轴；两处 `pointer` 各按所属轴读取、不互为别名。既有三张闭集表（层令牌 7 令牌 / 4 族、钉形态 4 成员、反模式 AP-01…AP-05）与计量单位（三表锚定键格）保持不变。两传感器：静态披露传感器（本审计：存在性、可解析性、站点完整性、预算）与运行时遵从传感器（109 prompt-adherence，owner `shared/definitions/prompt-adherence-definitions.md`）互不外推；109 的 owner 文档、引擎与 5 份事实零字节差。

### E-10 — Wiring & Distribution Surface（接线与分发面）

| Carrier | Change | Rule |
|---------|--------|------|
| `templates/commands/plan.md` | 在 `## Skill Delegation` 内 `- **Outputs**:` 之后新增 `- **Pinning (author side)**:` 指针 bullet | 非阻断；指向 120 owner 文档；plan 为其点名契约内联块 / 钉住标题的 pinning artifact；不复制判据 |
| `templates/commands/implement.md` | 同锚点新增 `- **Pinning (consumer side)**:` 指针 bullet | 收尾时树携带 pin 声明才运行 `python3 .specify/scripts/python/pin-audit.py --workspace-root <repo>` 一次；findings / exceptions 非阻断披露；退出 3 如实报告为不可读 |
| per-tool copies（4 工具 × 2 命令 = 8 文件） | `regen-command-copies.py` 再生 | `.claude/commands/speckit.{plan,implement}.md`、`.github/prompts/speckit.{plan,implement}.prompt.md`、`.qoder/commands/speckit.{plan,implement}.md`、`.opencode/command/speckit.{plan,implement}.md` |
| `shared/definitions/framework-map.md` | 新增引擎 1 行 + 四份事实各 1 行；owner-page 行同行补注 | 路径可解析；不改既有 `.specify/shared/...` 计数断言 |
| mirrors | `sync-mirrors.py --write` 生成 | `scripts → .specify/scripts`（strict）、`shared → .specify/shared`；`--check` 无新增漂移 |

### E-11 — Existing Guard Extensions（既有守卫同趟扩展）

| Guard | Pinned fact | Same-trip change |
|-------|-------------|------------------|
| `tests/contract/test_pinning_owner_page.py` | `FACES` 元组 11 面 + `assert len(FACES) == 11`（line 233） | 加第 12 面名、断言改 `12`；既有 11 面文本与三张闭集/计量断言不改 |
| `tests/contract/test_declaration_facts.py` | `set(contract) - PRE_EXISTING_CONTRACT_KEYS == {...}`（line 463-466） | 新增 `POST_132_FACT_KEYS` 并入允许并集；不删除既有键、不放宽断言 |

## Invariants

- **I-01** — 一块一条声明；畸形约束（语法 / 字段矩阵，不含主 `site` 不在 `sites` 内）合并为恰一条 `invalid-declaration`，消息列出全部违规；主 `site` 不在 `sites` 内归 E-5a 记 `emphasis-incomplete`。
- **I-02** — `kind=pin` 禁止 `sites`；`kind=emphasis` 必带 `sites`（≥2，无空项；主 `site` 在 `sites` 内归 E-5a 判定，越界记 `emphasis-incomplete`）。
- **I-03** — `theme` 恒必填；`form=pointer` 必须带 `owner`，`form=inline` 可选；二者相互独立。
- **I-04** — 主题组 ≥2 站点需恰一个完整 emphasis 声明且主 `site` 在 `sites` 内（越界记 `emphasis-incomplete`，见 E-5a）。
- **I-05** — 每条声明的 `site` locator 先解析（解析先行于邻接性）；失败为 `stale-pin`（不再判邻接性）；解析成功后邻接不符为 `invalid-declaration`。
- **I-06** — 每个在场的 `owner` 目标解析（路径 + 标题恰一次）；失败为 `dangling-pointer`。
- **I-07** — 同文本单权威：逐字 theme 文本组内 ≥2 个不同权威值为 `second-owner`；同权威的重复走强调规则。
- **I-08** — 发出标签只能来自 [[STR-007]] 事实；声明内的未知 token 是 `invalid-declaration`，事实内未知/缺失成员是退出 2。
- **I-09** — 内联 pin 计入既有预算 owner；每个带 inline pin 的载体恰一条 `budget` 读数；超预算无例外 → `budget-exceeded`，带例外 → `exceptions`；不可读预算源 / 缺指令上限 / `templates` 与 `shared` 载体 → `not-evaluable`。
- **I-10** — 输出确定性：固定排序、仓库相对路径、无时间戳/绝对路径；同树两跑逐字节一致。
- **I-11** — 审计零写盘、零网络、无索引；不可读载体或 locator 目标报 `unreadable-carrier`（每不可读路径一条，见 E-6）并强制退出 3，不折叠为 clean。
- **I-12** — 扫描根只来自 [[STR-004]]；镜像、测试与 dated 记录由构造在扫描面之外（三类合法重复不会产生 finding）。
- **I-13** — 存在 `unreadable-carrier`（载体或目标不可读）时退出 3 优先于 1；findings 仍完整打印；绝不报告为零 finding 或 clean。

## Validation Rules

- **V-01** — 声明块首行必须逐字为 [[STR-002]]、末行逐字 `-->`；块内每行必须匹配 `key: value` 且不得含空白行（空白行构成违规）；键必须在 11 键闭集内且不重复；必填 7 键非空；`priority` 为整数；未闭合块记 `invalid-declaration` 并在块终止处收敛扫描。
- **V-02** — `kind` / `form` 必须属于 [[STR-005]] / [[STR-006]] 事实成员；超域归 `invalid-declaration`。
- **V-03** — `form=pointer` 缺 `owner` → 违规（`invalid-declaration`）；`kind=pin` 带 `sites` → 违规（`invalid-declaration`）；`kind=emphasis` 缺 `sites` / `sites` 少于 2 项 / 含空项 → 违规（`invalid-declaration`）；主 `site` 不在 `sites` 内 → `emphasis-incomplete`（E-5a），不计入字段矩阵违规。
- **V-04** — 在 `site` locator 按 V-05 解析成功之后，声明块最近的非空非注释行必须是其 `site` 点名标题（标题文本相等）且载体路径等于 site 路径；否则 `invalid-declaration`（解析失败只记 `stale-pin`）。
- **V-05** — locator 缺 `#` / 缺 path / 标题为空 / 文件不存在 / 标题出现次数 ≠ 1 → 不可解析（`stale-pin` 或 `dangling-pointer`）；站点 locator 不可解析时只记 `stale-pin`，不再适用 V-04 邻接性。
- **V-06** — 写入 `unreadable` 的路径以解析后的绝对路径去重，每条不可读路径（扫描面载体或 locator 目标）恰一条 `unreadable-carrier`（见 E-6）；不可读目标同时记入 `unreadable` 并跳过该声明后续判定。
- **V-07** — 主题身份与分组只用 `owner` 目标或逐字 `theme`；不按路径邻近/相似度合并。
- **V-08** — `sites` 以 `|` 分割并逐项 strip；空项违规；组内比较用逐字相等（不做大小写折叠或归一化）。
- **V-09** — 第二 owner 仅在逐字 `theme` 文本组上计算；权威值含 `owner` 目标或缺席两态。
- **V-10** — 双内联冲突仅计 `kind=pin` 的 `form=inline`；全部 priority 非空且互不相同则不冲突；每站点一条 finding，锚首个 inline。
- **V-11** — 预算委派仅对 `kind=pin` 且 `form=inline`；`skills` 族 rc 10/0/其余映射；指令节按声明行之前最近 `## ` 节取字节数与 `N B` 上限比较；其余 `not-evaluable`。
- **V-12** — 超预算载体的例外：仅该载体带 `exception` 的 inline 声明进入 `exceptions`（identity=site，reason=exception 文本）；否则发一条 `budget-exceeded`。
- **V-13** — finding / exception / declaration / budget / unreadable 排序键固定；`unreadable-carrier` finding 行号为 1、identity 为 `—`。
- **V-14** — 事实加载与结构校验在审计前完成：缺键 / `rule` 非 [[STR-003]] / 家族为空 / 家族行缺 `name`/`source`/`runtime` / `exclusions` 少于 3 条 / `non_observable` ≠ 5 → 退出 2 且不输出读数。
- **V-15** — CLI：`-h`/`--help` 零副作用；`--version` 单行身份；任何未声明选项（含裸 `--` 之后）在读取前退出 2；`--workspace-root` 显式值必须为已存在目录否则退出 2。
- **V-16** — 零写盘：无文件/目录写入（含字节码缓存）、无网络、无索引/缓存/锁；唯一允许的子进程为预算 owner 委派调用，每个携带 inline pin 的 `skills` 族载体恰一次（总次数 = 载体数，见 C-09 / C-17）。
