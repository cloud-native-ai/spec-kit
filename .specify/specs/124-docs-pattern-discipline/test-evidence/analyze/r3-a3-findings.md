# analyze-r3-a3 — 增量复检发现（124-docs-pattern-discipline · 第 3 轮 · a3 读域）

- **Line / Run / Stage / Package / Attempt**: `124-docs-pattern-discipline` / `r20261211T040000Z-124a` / `analyze` / `analyze-r3-a3` / `stage_attempt 3`
- **Date**: 2026-12-11 · **Mode**: bounded read-only detection worker（fresh context；未派发子代理、未提交、未 push、未写状态脊；唯一写面 = 本文件）
- **口径 owner**: `.specify/skills/internal/analyze-artifacts/SKILL.md` + `references/detection-and-severity.md` + `references/validation-and-report.md`；四态词表（本包显式声明）= **resolved / partially-resolved / unresolved / invalidated-by-change**
- **读域（全量重读）**: `.specify/specs/124-docs-pattern-discipline/contracts/`（5 文件 / 23 主 + 8 子 = 31 条款）、`tasks.md`（34 任务行）、`research.md`
- **基线**: 第 2 轮 `r2-a3-findings.md`（本域 C/H = HIGH 1：r2-a3-F001；本域无 deferred C/H；其 C/H 由 `e2e200a55` 处置）；修复基线提交 `e2e200a55`（"analyze 回环2 — plan 重审对齐 + 2 新 HIGH 修复"）
- **域外只读前提核验（不作 a1/a2 域新判定）**: `requirements.md:250`（FR-017）、`:256`（FR-020 评审维度）、`:343`（SC-006 计数对象）、`:344`（SC-008 ⑧）；`docs/concepts/documentation-model.md:22`（保留文件名登记）；`test-evidence/repair-r2-gates.txt:36/:148`
- **复用声明**: a1 域（requirements / checklists / registry）未被 `e2e200a55` 触碰（commit name-only 无这些文件）→ 沿用第 2 轮 `r2-a1` 复检结论，本包不重检；a2 域（plan / data-model / quickstart / feature-ref）被本轮修复全量触碰 → **不可复用**，其复检归 a2 包。

## 0. 头部统计

| 项 | 读数 |
|----|------|
| 第 2 轮本域 C/H | CRITICAL **0** / HIGH **1**（r2-a3-F001） |
| 四态计数 | resolved **0** · **partially-resolved 1** · unresolved 0 · invalidated-by-change 0 |
| 本域具名延后项（非 C/H，源自 MEDIUM r2-a3-F003） | research.md M-04 正文——deferred（§G1 具名），执行侧已钉住 → 状态=partially-resolved |
| 本轮新增 | **HIGH 1**（r3-a3-F001，跨域接口）· **LOW 1**（r3-a3-F002） |
| Verdict | C-17/T012/T016 操作面已自洽（原互斥消除）；但第 2 轮 HIGH 的 remedy 在 requirements 镜像半边未随动 → 原 HIGH 判 **partially-resolved**，残留另立新 HIGH。**不得读作 ready-to-implement**；下一轮须先裁定/修复镜像面并验证。 |

## 1. 增量复检协议字段

**Touched-loci（`e2e200a55` 在本域触及）**: `guard-module.contract.md` § 评审维度 :24–25（+2 项）；`pattern-discipline.contract.md` C-04 :12（核对者改为评审）；`wiring-and-scope.contract.md` C-17 :10（命中作用域 + 必需指称除外 + (α)(β) 结构空行）；`tasks.md` Coverage #2 :42、T002 :82、T016 :158、T024 :177、T027 :180。**未触达**: `input-and-verbatim`、`navigation-index`、`research.md`（hash 不变）。

**本轮文件指纹（sha256）**:

| file | sha256 | vs 第 2 轮 |
|------|--------|-----------|
| `contracts/guard-module.contract.md` | `2fe4e18362cae26ae1656820a0feb5210da8c9d123f10efb581e4605e70d85cc` | changed |
| `contracts/input-and-verbatim.contract.md` | `3310de611e30a1333a6f7b22d0b16f0203facc89fe26a49f127fd23aa89464ec` | unchanged |
| `contracts/navigation-index.contract.md` | `dc89415fb968614297a81fc51e4e43f483aabf5c90d16b227743409a377eafec` | unchanged |
| `contracts/pattern-discipline.contract.md` | `a3a4f9f0874d789162e65106c0a4f17dc6f1529516274bc35923eee45f5aef50` | changed |
| `contracts/wiring-and-scope.contract.md` | `ae083f8819920afe84b44eed2decd0e60155b85bbc32360a4bb4d26cc1197111` | changed |
| `tasks.md` | `47dc1354a906780b4bc0d1fca831957707e26809d632ddee5a6fa590f0b16be9` | changed |
| `research.md` | `5b9e28093290f4258e350a244ec21ece08299877bad1e85b67dfd6d78912cd6c` | unchanged |

## 2. 第 2 轮 C/H 四态判定（附证据）

### r2-a3-F001 · HIGH → **partially-resolved**

- **已闭合（操作面三处同句）**: C-17（`wiring-and-scope.contract.md:10`）新增「「命中」的作用域（analyze 回环 2 修复，2026-12-11）」：命中判定只针对**枚举成员名的复制**——(a) 列表/枚举/表格成组（≥2 成员）重述他 owner 枚举；(b) 成员名作所属枚举的代表复列；**规则句自身的必需指称不计入命中**——R2 索引纪律句为定义源集 / 可达性 / 根入口角色而指称 `README.md`、`index.md` 是规则构成要件（明引 C-13 源集定义与 C-15 裁决句）。对照：T012（`tasks.md:132`）「源集 = 根入口 `README.md` 与全部 `index.md`」= 定义源集；T016（`tasks.md:158`）「根入口 `README.md` 分层导航 + 各区域 `index.md`」= 根入口角色——两句均逐字落入除外 → C-17 与 T012/T016 **可同时满足**，第 2 轮的「字面互斥」消除。另新增 (α)(β) 插入点结构空行允让（同一 C-17 句）。
- **未闭合（requirements 镜像半边）**: `requirements.md:250`（FR-017）仍为「**「存量重复不被扩大」的比较单位** = 基线枚举成员名集合，新增节对该集合的命中 MUST 为空」——无作用域限定、无必需指称除外（`grep -c '必需指称' requirements.md` → **0**）；`requirements.md:344`（SC-008 ⑧）仍为「新增行仅限顶部两行声明与文件末尾两个新节」——未载 C-17 新增的结构空行允让。基线登记 `docs/concepts/documentation-model.md:22` 的保留文件名含 `README.md` / `index.md`。
- **为何判 partial 而非 resolved**: 第 2 轮 finding 的 remedy 明写「在 C-17（**及 requirements FR-017 镜像句**）加窄除外……同时明确 C-17 字节级 diff 允许 (α)(β) 处的结构性空行」；修复只做了 C-17，并在 `repair-r2-gates.txt:36` 以「requirements FR-017 的镜像句未改（非本轮写面），C-17 是其「重列」操作判定的实现细化」声明 requirements 无需改。按 **requirements-first** 读法，同一必需句仍被判违规（两读法相反判定依旧）；按「契约细化术语」读法则一致。两者之间的选择属**裁定**（非本层可就地修平），故记 partial 并另立 `r3-a3-F001`。
- **传播面**: owner 页 R2 成文（T012/T016）→ T018 检索（`tasks.md:160`）→ SC-002 / SC-008 ⑧ 评审与 T029 变更集审计（`tasks.md:191`）。

## 3. 本域具名延后项状态（含 deferred）

| 项 | 来源 | 状态 | 证据 |
|----|------|------|------|
| research.md M-04 正文（直达口径；可达 16 / 孤儿 79） | r2-a3-F003（MEDIUM） | **partially-resolved（deferred，具名）** | `research.md:34–39` 仍为直达谓词；执行侧已钉 FR-013 闭包：T002（`tasks.md:82`）、Coverage #2（`tasks.md:42`）；`repair-r2-gates.txt:148` §G1 具名延后（建议 implement 前刷新 research Q4） |
| research.md:30 Q3 结论句（(β) 形候选） | repair-r2 §G1 附带 | 具名开放项（T018 归类、例外 (iii) 候选） | `repair-r2-gates.txt:148`；T018（`tasks.md:160`）逐命中归类 |
| 本域第 2 轮 C/H 的 deferred 项 | — | **无**（a2-F001 / a2-F002 的 deferred HIGH 属 a2 域，归 a2 复检包） | `r2-a2-findings.md` §一 |

## 4. 第 2 轮 M/L 修复确认（非 C/H，不计入四态主表）

| id | 严重级 | 状态 | 证据 |
|----|--------|------|------|
| r2-a3-F002 | MEDIUM | **fixed** | C-04（`pattern:12`）核对者改评审、守卫面 5 只解析两问地标；guard § 评审维度 :24–25 补入两项并具名执行者；T027（`tasks.md:180`）六项自查。FR-020（`requirements:256`）五项中「表存在」原嵌于 R1 语义项，现拆分表述——内容同集，非集合扩张 |
| r2-a3-F003 | MEDIUM | **fixed（执行侧）+ deferred（正文）** | T002 :82 闭包谓词 + M-04 历史记录注记；Coverage #2 :42 同注；§G1 具名延后 research 正文 |
| r2-a3-F004 | LOW | **fixed** | T024（`tasks.md:177`）四类反例（含目录路径）+ 围栏内同形行不计 |
| r2-a3-F005 | LOW | **fixed** | T016（`tasks.md:158`）分层 = 作者核对表、正文只落一裁决句一角色句；与 C-15（`navigation:14`）强制句集合一致 |

## 5. 本轮新增发现

### r3-a3-F001 · HIGH · inconsistency（cross-domain interface）· F — C-17 的「命中」收窄未镜像到 requirements（FR-017 / SC-008 ⑧），同一必需句在两读法下相反判定

- **artifact**: `contracts/wiring-and-scope.contract.md:10`（C-17，修复后的收窄）· 镜像：`requirements.md:250`（FR-017）、`requirements.md:344`（SC-008 ⑧）· 基线登记 `docs/concepts/documentation-model.md:22` · 受影响任务：`tasks.md:132`（T012）、`:158`（T016）、`:191`（T029）
- **statement**: 修复在 C-17 中把「命中」限定为枚举成员名复制、豁免规则句必需指称、允许结构空行；requirements 的两处镜像句未随动（修复记录声明 requirements 非本轮写面、C-17 为实现细化）。requirements 是规范链上游：按字面读 FR-017「新增节对该集合的命中 MUST 为空」与 SC-008 ⑧「新增行仅限顶部两行声明与文件末尾两个新节」时，T012/T016 必需的 `README.md`/`index.md` 指称与实现侧的分节空行仍构成违规；按 C-17 的细化读则合规。同一交付 diff 获得相反判定——第 2 轮 HIGH 的「两读法相反判定」形态在权威层残留。
- **evidence（可复算）**: C-17 :10 原文（必需指称除外 + 结构空行允让）；FR-017 :250 原文（无条件命中为空）；`grep -c '必需指称' requirements.md` → **0**；SC-008 ⑧ :344 原文；`documentation-model.md:22` 保留文件名登记含 `README.md`、`index.md`；`repair-r2-gates.txt:36` 自述镜像句未改。
- **propagation_surface**: owner 页 R2 成文（T012/T016）→ T018 计数检索与 SC-002 评审；SC-008 ⑧ 结构不变量 → T029 变更集审计与评审。**非 none**，不适用 MEDIUM 封顶。
- **裁定边界（offer，不自动应用）**: 若编排者 / requirements owner 追认 C-17 为「命中」术语的权威操作定义（或把镜像对齐纳入下一授权 pass），本项可降为 MEDIUM 并随追认/对齐关闭；追认前按 HIGH 计。remedy：在 FR-017 加与 C-17 同文的必需指称除外与结构空行允让（或追加「命中按 C-17 操作判定」的追认句）；SC-008 ⑧ 同步。
- **cross-domain**: **yes**（镜像锚点属 a1 域 requirements）；修复侧锚点在本域 C-17。

### r3-a3-F002 · LOW · inconsistency · F — T006 的验证措辞「git diff 仅含新增两行」未随 C-17 的结构空行允让同步

- **artifact**: `tasks.md:104`（T006 验证句）· `contracts/wiring-and-scope.contract.md:10`（C-17 新增「(α)(β) 插入点处由 Markdown 分节所需的空行视为该增量的一部分，不另计新增行」）
- **statement**: C-17 本轮新增结构空行允让，但 T006 自检口径仍为「git diff 仅含新增两行」。若作者按 C-17 使用分节空行（该条称其「由 Markdown 分节所需」），T006 自检将误红；若严格两行落文，则 C-17 的允让不可用。两处均可满足（仓库无 markdownlint / MD022 门强制标题前后空行；ATX 标题可中断段落），故不升 MEDIUM，但验证口径应同源。
- **evidence**: T006 :104 原文；C-17 :10 原文；仓库根无 markdownlint/remark 配置（`ls`/`grep` 实测零命中）。
- **propagation_surface**: T006 自检 → owner 页顶部声明落文；无下游制品继承（C-17 权威判定在 :10，T006 仅自检）。
- **remedy（offer）**: T006 验证句改为「git diff 仅含新增两行声明（(α)(β) 插入点的分节空行按 C-17 不计入）」。

## 6. 确定性门读数（本轮只读复跑）

- `python3 .specify/scripts/python/validate-tasks.py .specify/specs/124-docs-pattern-discipline/tasks.md` → `PASS — 0 error(s), 0 warning(s)`，exit 0。
- 结构计数: 任务行 34（T001–T034）；`[green:]` 32（31 条款各恰 1 + 模板示例 1；`sort | uniq -c` 全为 1）；无 C-24+ / T035+；条款定义 31（23+8）。
- 占位符扫描（contracts/ tasks.md/ research.md）: 1 命中 = C-21 的禁止性用语「另建 TODO/parked-idea 工件」，非未决占位符。
- 前提读数: FR-017 :250 无除外（`必需指称` 0 命中）；SC-008 ⑧ :344 无空行允让；SC-006 计数对象 :343；FR-020 :256 评审维度 5 项（表存在内嵌）/ guard 与 T027 6 项（拆分表述、内容同集）；research M-04 :34–39 直达口径仍在；owner 页首部结构 = 标题 / 引文 / 空行 / 首个 `##`（分节空行语境成立）、文末无尾随空行。
- 域外前提核验文件: requirements 指定段（:250 / :256 / :343 / :344）、`docs/concepts/documentation-model.md:22`、`repair-r2-gates.txt:36/:148`。

## 7. Cross-domain notes（不作本包判定）

- a1 域未被 `e2e200a55` 触碰 → 沿用 `r2-a1` 复检结论，本包不重检；本包对 requirements 的读取仅作前提核验（§2/§5 的镜像证据除外——其判定归 requirements owner / a1 复检包）。
- a2 域被本轮修复全量触碰 → 不可复用；`a2-F001` / `a2-F002`（deferred HIGH）与 `r2-a2-F001`（HIGH）的四态归 a2 复检包。
- `r2-a1-F001`（HIGH 候选）等 a1 域 C/H 的处置不在本包。
- 已排除候选（噪声控制）: ① guard/T027 六项 vs FR-020 五项 = 拆分表述而非集合扩张；② C-17 的 (b) 代表复列与保留的 MUST NOT 句不冲突（前者属「存量扩大」判据、后者属「重列」禁令）；③ research.md 的 (β) 候选句与 M-04 口径滞后均为 §G1 具名项，不另立新发现；④ `navigation-index` / `input-and-verbatim` hash 未变且本轮无针对它们的新增发现。

## 8. Anomalies

ANOMALY: requirements FR-017:250 镜像句未随 C-17 的「命中」作用域收窄（无必需指称除外；`grep '必需指称'` → 0），也未见 requirements-owner 追认记录；按 requirements-first 读法，T012/T016 必需内容仍被判违规——需编排者裁定「镜像对齐 vs C-17 细化具权威性」（r3-a3-F001）。
ANOMALY: requirements SC-008 ⑧:344 仍为「新增行仅限顶部两行声明与文件末尾两个新节」，未载 C-17 新增的 (α)(β) 结构空行允让；同一交付 diff 的两份判据不同（r3-a3-F001）。
ANOMALY: tasks.md:104（T006）验证口径「git diff 仅含新增两行」与 C-17:10 结构空行允让不齐；属局部纠正但本包无 tasks 写面，未就地修（r3-a3-F002）。

## 9. Metrics / 只读声明

- 第 2 轮本域 C/H 四态: resolved 0 / **partially-resolved 1** / unresolved 0 / invalidated-by-change 0。
- 本域具名延后项: 1（research M-04 正文，deferred）+ 1 附带候选（research:30，T018 归类）。
- 本轮新增: **HIGH 1 / LOW 1**；第 2 轮 M/L 修复确认 4 条（fixed 3 / fixed+deferred 1）。
- 读数: 条款 31（23+8，编号未变）/ 任务 34（T001–T034）/ 绿点 32 / validate-tasks PASS（0/0）。
- 只读证明: 除本文件外未创建或修改任何文件；未提交、未 push、未派发子代理、未写状态脊；域外读取仅作前提核验。
