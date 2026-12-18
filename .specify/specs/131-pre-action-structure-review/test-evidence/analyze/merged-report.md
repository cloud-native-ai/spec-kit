# analyze 合并报告 — 131-pre-action-structure-review

- **Line / stage**: `131-pre-action-structure-review` / `analyze`（2 轮回环：R1 全量检测 + 独立验证波 + repair-r1 → R2 增量复检；stage-integrator 确定性归并）· run `r20261218T024027Z-131a` · 2026-12-18
- **归并**: stage-integrator 确定性归并 · 本报告为 analyze 阶段唯一合并分析报告（E3 行见 `test-evidence/analyze.jsonl`）
- **归并规则**: 轮次时间序 `R1 → R2` → 轮内包序 `a1 → a2 → a3`；节内按 finding id 字典序；跨包重复 id 先声明先得（保留指针指向被抑制副本）。**跨包新声明重复 id 实测 = 0**（41 个 finding 定义 id 全轮唯一：R1 41 + R2 新增 0；R2 文件中对 R1 id 的重复出现均为 carried disposition / residue 行，以 R1 为先声明，指针指向 `r2-a1-findings.md` 的状态副本）。
- **输入 findings（4 份，全部只读）**: `test-evidence/analyze/a1-findings.md` · `a2-findings.md` · `a3-findings.md` · `r2-a1-findings.md`
- **输入修复记录 / 门读数（2 份，全部只读）**: `test-evidence/repair-r1.md` · `test-evidence/repair-r1-gates.txt`
- **输入 verdict（2 份）**: `wp/131-pre-action-structure-review-analyze-a1-a1-f001.verdict.json` · `wp/131-pre-action-structure-review-analyze-a1-a1-f002.verdict.json`
- **复用域哈希记录（只读引用）**: `.specify/.tmp/sdd-loop/tmp/131-pre-action-structure-review/analyze-r2-reused-domains.json`
- **修复提交**: `d35ab18fd`（repair-r1：唯一确认 HIGH `a1-F002` 修复；requirements.md 4 行 L317/L331/L351/L364）
- **四态词表归一**: `fixed` / `resolved` → **已闭合**；`partially` / `partially-resolved` → **部分**；`open` / `still-open` / `unresolved` → **未闭合**；`deferred`（具名延后）→ **具名延后**；`reject` 单列附录（本线 reject = 1：`a1-F001`）。
- **归并原则**: 不改变任何输入包内的判定、严重级与四态原文；只做归并、计数与门读数；全部计数可由上述输入逐条复算。
- **并发读数**: `requested=24` / `effective=1` / `effective_reason=single-unit`

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 | 包（派发顺序） | 新增 C | 新增 H | 新增 M | 新增 L | 前轮 C/H 四态（归一为 已闭合 / 部分 / 未闭合 / 具名延后） | 独立验证波 sent / confirm / downgrade / reject | 修复提交 |
|---|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 0 | 2 | 22 | 17 | n/a（首轮检测） | 2 / 1 / 0 / 1 | `d35ab18fd`（repair-r1：1 条确认 HIGH `a1-F002` — SC-010 失败名基线定义；requirements.md L317/L331/L351/L364） |
| R2 | r2-a1（增量复检；a2/a3 域复用） | 0 | 0 | 0 | 0 | **已闭合 1 · 部分 0 · 未闭合 0 · 具名延后 0**（前轮经确认 C/H 1：`a1-F002` fixed） | 0 / 0 / 0 / 0（无新增 C/H，不触发验证波） | 无新修复提交（HEAD 保持 `d35ab18fd`；R2 仅判定） |

**逐包新增计数（检测原始读数，可由各 findings 文件复算）**

| 轮次 | 包 | C | H | M | L | 合计 |
|---|---|---|---|---|---|---|
| R1 | a1 | 0 | 2 | 10 | 8 | 20 |
| R1 | a2 | 0 | 0 | 4 | 6 | 10 |
| R1 | a3 | 0 | 0 | 8 | 3 | 11 |
| R2 | r2-a1 | 0 | 0 | 0 | 0 | 0 |
| **合计** | 4 包 | **0** | **2** | **22** | **17** | **41** |

- **全轮合计** 41 条 finding 定义（R1 41 / R2 新增 0）；新增原始 C 0 / H 2 / M 22 / L 17。
- **2 条原始 HIGH 的验证后分解**：confirm 1（`a1-F002`，severity_after=HIGH）· downgrade 0 · reject 1（`a1-F001`，severity_after=none）→ **经确认 C/H 共 1 条**（全在 R1；R2 新增 C/H = 0）。
- **验证波合计**：sent 2 / confirm 1 / downgrade 0 / reject 1（downgrade 率 0/2；reject 率 1/2）；R2 无新增 CRITICAL/HIGH → 无验证波。
- **前轮 C/H 四态口径**：仅统计「经确认 C/H」（validator `confirm` 保留 HIGH/CRITICAL；`reject` 不计入）。R2 行统计 R1 经确认 HIGH 1 条在 R2 判定时的状态：1/1 fixed → 已闭合 1。

## 2. 最终门判据读数（Final gate reading）

| 判据 | 读数 | 判定 |
|---|---|---|
| ① R2 新增经确认 CRITICAL/HIGH = 0 | R2 检测新增 C 0 / H 0 / M 0 / L 0（`r2-a1-findings.md` §新发现）→ 无 C/H 可验证，经确认 C/H = **0** | **通过** |
| ② 全部前轮经确认 C/H（1 条：`a1-F002`）unresolved/partial = 0 | 四态：**已闭合 1 · 部分 0 · 未闭合 0 · 具名延后 0**（`a1-F002` fixed）→ unresolved/partial = **0** | **通过** |

**门判定：PASS**。

- 两条读数为真且互不替代（rerun-delta 纪律）：① **新检出干净的复检**——R2 增量复检（touched-loci + one-hop neighbors）新增 C/H = 0；② **前轮账已清零**——前轮唯一经确认 HIGH（`a1-F002`）已由 repair-r1 `d35ab18fd` 修复并经 `r2-a1` 判 fixed（重读 L317/L331/L351/L364 + 邻域 + owner 锚点可解析 + 确定性门 0 error / 0 warning）。
- **附注（非经确认 C/H，不计入门判据②）**：`a1-F001` 经独立验证器 **reject**（`result: reject`、`severity_after: none`），计入 reject 统计（§4.1）并移入附录 §4.3（never silently dropped）。
- **非门阻塞项**：终态开放 M/L = **39 条（22 MEDIUM / 17 LOW）**，见 §5；口径「LOW/MEDIUM only → proceed with suggestions」，转 implement 关注。

## 3. 逐轮 × 包归并明细

### 3.1 主表：经确认 CRITICAL/HIGH（1 条，已闭合）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation / Disposition |
|---|---|---|---|---|---|---|
| a1-F002 | underspecification（欠指定） | `SC-010 → 全量套件实现闭门（verification gate）→ tasks/implement` | HIGH `(validated: confirm)` | `requirements.md` L351 (SC-010), L364 (SC-010 Source), L331 (EP-005) | SC-010 的遏制性断言 "zero new failed test names against the baseline" 缺基线参照物与采集/冻结定义 → 成功判据不可判定（closed-set claim 缺基线参照物）。 | **已闭合** — repair-r1 `d35ab18fd`：L317/L331/L351/L364 绑定冻结失败名基线 `<spec-dir>/baseline-failed.txt`（implement 起点未编辑树 baseline 槽位全量 `--names-out` 捕获并冻结；名称级 `comm -13` 差集为空；owner 指针至 efficiency-model §2 / implement-feature § Test runs / test-execution-efficiency）；`r2-a1` 判 fixed |

> 验证后处理出口：reject 行 `a1-F001` 移入附录 §4.3（Unvalidated Findings，never silently dropped）；downgrade 行 = 0；确认行边界逐字见 §4.2。

### 3.2 R1 · a1（20 条：C 0 / H 2 / M 10 / L 8）

- **验证**：HIGH 2 sent → confirm 1（`a1-F002`，severity_after=HIGH）/ downgrade 0 / reject 1（`a1-F001`，severity_after=none）。
- **C/H 处置**：`a1-F002` 已闭合（repair-r1 `d35ab18fd`；`r2-a1` fixed）；`a1-F001` rejected（§4.3）。
- **M/L**：10 M / 8 L（`a1-F003`…`a1-F020`；全量明细 `a1-findings.md` → `r2-a1-findings.md` residue 表，不复制正文）。代表：`a1-F003`（降级 factual 码未具名，M）、`a1-F006`（事实条目顶层 schema 缺失，M）、`a1-F010`（判定面输入错误退出 2 面未闭合，M）、`a1-F011`（FR-025 两判据未给量尺，M）、`a1-F012`（canonical 委托原文不持久，M）。邻域触及 SC-010 的 `a1-F011`、`a1-F012` 复读后仍成立。
- **Checklist accountability (pass H)**：quality checklist 40 条 `- [ ] CHK###`（tags 非 `[Gap]`）；两 checklist 文件 `[Gap]` 标签 = 0；unchecked `[Gap]` 0 → `unchecked(0) + unraised(0) + undispositioned(0) = 0`。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.3 R1 · a2（10 条：C 0 / H 0 / M 4 / L 6）

- **验证**：无 HIGH → 不触发独立验证波。
- **M/L**：4 M / 6 L（`a2-F001`…`a2-F010`）。代表：`a2-F001`（plan.md vs feature-ref.md SC→契约映射 10 行有 5 行不一致，M）、`a2-F002`（I-04「具名该形态」无判定谓词，M）、`a2-F003`（I-06「有且至少一条」措辞/多行语义欠指定，M）、`a2-F004`（`class_evidence`/`graph_digest` 类型失败映射未闭合，M）。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.4 R1 · a3（11 条：C 0 / H 0 / M 8 / L 3）

- **验证**：无 HIGH → 不触发独立验证波。
- **M/L**：8 M / 3 L（`a3-F001`…`a3-F011`）。代表：`a3-F001`（FR/SC Coverage 表与任务行脚注两枚举互不一致，M）、`a3-F002`（T024 缺 T025 依赖、相位顺序矛盾，M）、`a3-F004`（`record-missing`/`record-unreadable` 两 token 无条款赋值，M）、`a3-F007`/`a3-F008`（C-07 / C-24 义务无承载任务，M）。
- **Constitution（a3 in-domain）**：0 条 CRITICAL 宪法冲突（§9）。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.5 R2 · r2-a1（增量复检：新增 0 条；carried：`a1-F001` rejected / `a1-F002` fixed / 39 M/L residue deferred）

- **范围与复用**：touched-loci = requirements.md L317/L331/L351/L364（repair-r1 `d35ab18fd`）+ one-hop neighbors；a2/a3 两域具名复用（§6）。
- **验证**：无新增 C/H → 不触发独立验证波。
- **新发现**：**C 0 / H 0 / M 0 / L 0**（复检证据见 `r2-a1-findings.md` §新发现 1–5）。
- **carried dispositions**：`a1-F001` rejected；`a1-F002` fixed；residue 39 行（`a1-F003`…`a1-F020`、`a2-F001`…`a2-F010`、`a3-F001`…`a3-F011`）全部 `status=open` / `disposition=deferred`。
- **终态开放（本包来源）**：CRITICAL 0 / HIGH 0 / MEDIUM 22 / LOW 17（全部为 R1 residue）。

## 4. 验证附注（Verification notes）

### 4.1 独立验证波统计

| 轮次 | sent | confirm | downgrade | reject | verdict 文件 | downgrade 率 | reject 率 |
|---|---|---|---|---|---|---|---|
| R1 | 2 | 1 | 0 | 1 | 2 份（`131-pre-action-structure-review-analyze-a1-a1-f001` = reject / severity_after=none；`…-a1-a1-f002` = confirm / severity_after=HIGH） | 0/2 | 1/2 |
| R2 | 0 | 0 | 0 | 0 | 无（无新增 C/H，不触发验证波） | — | — |
| **合计** | **2** | **1** | **0** | **1** | 2 份 `wp/*.verdict.json` | **0/2** | **1/2** |

- 全部验证均为独立 fresh-context read-only validators；验证波覆盖全部 CRITICAL/HIGH（本线原始 HIGH 共 2 条：`a1-F001`、`a1-F002`）；MEDIUM/LOW 按 §5.5 免验证。
- **verdict 形态**：2 份 verdict 顶层均为 `verdict=pass`，唯一 check 的 `result` 为 `reject`（`a1-F001`，`severity_after=none`）或 `confirm`（`a1-F002`，`severity_after=HIGH`）；每份均带 `evidence_supported` 与 `evidence_not_supported` 两边界字段（完整）。
- **判死读数（U3/U4 记录）**：墙钟上限 720s；两派发 elapsed 161s（verify-a1-f001）/ 71s（verify-a1-f002），均 verdict 返回，cause=na（fallback_line=na）；逐派发行见 `test-evidence/analyze.jsonl`（`row_type=verifier-dispatch` 2 行，原样保留）。
- **downgrade 观测**：0/2（无降级）。
- **reject 观测**：1/2（`a1-F001`）→ 附录 §4.3；reject 理由摘要：降级类字面量 `not_evaluated` 经指针定义于 `effective-concurrency.yaml` 的 `not_evaluated_literal`（L22 实测 `not_evaluated_literal: not_evaluated`），FR-008/FR-017/FR-018/FR-020 已闭合该读法，非「两读互斥」。

### 4.2 Confirmed C/H validator evidence boundary（逐字，按口径 §5.5）

#### `a1-F002` — verdict `pass` · `131-pre-action-structure-review-analyze-a1-a1-f002.verdict.json`

- **check** `a1-F002-check-1` · result=`confirm` · severity_after=`HIGH` · evidence_ref: `.specify/specs/131-pre-action-structure-review/requirements.md L351 (SC-010), L364 (SC-010 Source), L331 (EP-005), L422 (FR-021 byte baseline only), L323, L317, L58/L68/L385`

  **evidence_supported**（逐字）:

  > L351 SC-010 原文末尾确为 'the full suite through `scripts/bash/run-tests.sh` reports zero new failed test names against the baseline'，'the baseline' 在该判据内无所指定义；L364 SC-010 Source 仅重复 'the canonical runner's captured full output compared against the baseline failure names'，无采集方法。全篇 grep（baseline|基线|failed test|failure name|失败名|test names|名字级）在失败名语境仅命中 L317 (RS-010)、L331 (EP-005)、L351 (SC-010)、L364 (SC-010 Source)：L331 EP-005 的 Premise 为「可收集新增守卫并冻结名字级基线」，Evidence 为「待 plan/implement 实测收集与基线冻结」，Status 列为 unverified；L422 的「基线 = implement 入口提交（git rev-parse HEAD，plan 记录）」限定于「FR-021 字节一致核验」；L58/L68/L385 仅以 3ee961a171565325fbab611b25f612746aa9c0ed 作缺口/现状实测的 feature base 提交。全文无失败名基线指向的提交、文件、采集命令或冻结方式定义；字节比对基线（L422）之外无失败名基线定义。所引三点证据逐条与原文一致。

  **evidence_not_supported**（逐字）:

  > 「该成功判据不可判定」是评价性推断：直接证实的是 requirements.md 文本层缺少失败名基线的参照物与采集/冻结定义；验证者未读取被引证据之外的下游工件（plan.md/tasks.md 等不在本 finding 引用内），无法观察下游是否会补齐该基线定义。且同一工件 L323 明言 Execution Premises 的 Evidence/Status 权威读数由 plan 阶段 plan.md 拥有并测量、L331 EP-005 已将该基线冻结登记为待 plan/implement 的 unverified 前提，故该缺口是已登记但未冻结的欠指定，而非被证伪的事实错误。severity HIGH 的影响面（全量套件实现闭门门禁）属 finding 判断；A-11 表明 requirements 阶段为文档型阶段（E3 status=not-run-docs-only），本核验无法观察任何实际运行时失败。

### 4.3 Unvalidated Findings（附录 — reject 行 `a1-F001`）

#### `a1-F001` — HIGH → **rejected**（`severity_after=none`）

- **verdict 文件**：`wp/131-pre-action-structure-review-analyze-a1-a1-f001.verdict.json` · 顶层 `verdict=pass` · check `a1-F001-verify` · `result=reject` · `severity_after=none`
- **原 finding**：`### a1-F001 — HIGH — 内部不一致`（`a1-findings.md`）· propagation_surface: `plan → contracts → 判定引擎 class-shape 检查 + degraded-not-evaluated 夹具 → implementation/verification`
- **reject 理由（据 verdict `evidence_not_supported`）**：① 「降级读数 `structure_block.class` 取值未定义」不成立——`requirements.md` :276（降级类字面量 `not_evaluated` 按指针读自 `shared/declarations/facts/effective-concurrency.yaml` 的 `not_evaluated_literal`，实测 :22 为 `not_evaluated_literal: not_evaluated`）+ :246 FR-018 + :245 FR-017 + :248 FR-020 + :247 FR-019 已把降级时 class 字段取值定义为指针拥有的 `not_evaluated` 字面量；② 「与封闭四成员类域冲突」「两读互斥」不成立——:224 FR-008 同 bullet 尾句明写「声明值越域时评估降级 not_evaluated（FR-018），绝不回落缺省分类」，:246 FR-018 明写「绝不记录猜测的分类」，:420 明列降级类分支，读法 (ii) 被被引工件自身排除；读法 (i) 是规格显式裁定的降级例外态（哨兵字面量，非第五个结构分类），`structure_classes` 四域仍封口，无冲突；③ 其传播面不在被引证据内，未观察。
- **处置**：不重报；不计入门判据②；计入 reject 统计（sent 2 / reject 1）。

- **check** `a1-F001-verify` · result=`reject` · severity_after=`none` · evidence_ref: `.specify/specs/131-pre-action-structure-review/requirements.md:224 (FR-008),246 (FR-018),247 (FR-019),248 (FR-020),265,270,276,420; shared/declarations/facts/effective-concurrency.yaml:22`

  **evidence_supported**（逐字）:

  > 复算证实的部分：requirements.md:265 的 structure_classes 确为 must-not-decompose → trivial → decomposable → standard 四 token（域长 4），不含 not_evaluated；:270 的 structure_block.fields 含 class、class_evidence、degradation_reason 等九字段，无降级类取值成员；:224（FR-008）首句要求从封闭四成员域恰指派一个结构分类；:246（FR-018）要求降级时记录 not_evaluated 并附一个 degradation_reasons 理由、作为恰好一个串行 unit、绝不记录猜测的分类；:276 称 not_evaluated 为『降级类字面量』并声明其不在本条目重声明、按指针读自 shared/declarations/facts/effective-concurrency.yaml 的 not_evaluated_literal（实测该文件 :22 为 not_evaluated_literal: not_evaluated）；:420 类-形态规则确有『降级类须恰 1 unit』且 degradation_reason 仅降级类必现。即被引工件支持『降级类字面量 not_evaluated 不在 structure_classes 四 token 域内，且由指针取自另一 owner』这一事实观察。

  **evidence_not_supported**（逐字）:

  > 不被支持的部分：①『降级读数 structure_block.class 取值未定义』——被引工件经 :276（降级类字面量 not_evaluated 按指针读自 effective-concurrency.yaml 的 not_evaluated_literal）+ :246 FR-018（记录 not_evaluated + 一个 degradation_reason + 恰一个串行 unit）+ :245 FR-017（class 属必填块字段、degradation_reason 恰在降级时出现）+ :248 FR-020（LITERAL_FACT_SLUG = "effective-concurrency" 专读该降级字面量）+ :247 FR-019（退出 0 含忠实渲染的降级读数）已把降级时 class 字段取值定义为指针拥有的 not_evaluated 字面量。②『与封闭四成员类域冲突』与『两种读法互斥』——:224 FR-008 同一 bullet 尾句明写『声明值越域时评估降级 not_evaluated（FR-018），绝不回落缺省分类』，:246 FR-018 明写『绝不记录猜测的分类』，:420 明列降级类分支（降级类须恰 1 unit；degradation_reason 仅降级类必现且 ∈ degradation_reasons），故读法 (ii)（class 只能取四域之一）被被引工件自身排除；读法 (i) 是规格显式裁定的降级例外态（哨兵字面量，非第五个结构分类），structure_classes 四域仍封口，工件从未无条件要求 class ∈ structure_classes，无冲突。③ 其声称的传播面（plan → contracts → 判定引擎 class-shape 检查 + degraded-not-evaluated 夹具）不在被引证据内，本只读校验未观察；pre-action-structure-review.yaml 事实条目在 analyze 阶段尚未落盘，亦未观察。

## 5. 开放 M/L 清单 / residue 行（转入 implement 关注）

| 来源包 | residue 条数 | M | L | id 区间 | status | disposition |
|---|---|---|---|---|---|---|
| a1 | 18 | 10 | 8 | `a1-F003`…`a1-F020`（M: F003–F012；L: F013–F020） | 全部 `open` | 全部 `deferred` |
| a2 | 10 | 4 | 6 | `a2-F001`…`a2-F010`（M: F001–F004；L: F005–F010） | 全部 `open` | 全部 `deferred` |
| a3 | 11 | 8 | 3 | `a3-F001`…`a3-F011`（M: F001–F008；L: F009–F011） | 全部 `open` | 全部 `deferred` |
| **合计** | **39** | **22** | **17** | — | **39/39 open** | **39/39 deferred** |

- 逐条 residue 行（含每行 `reason`）位于 `test-evidence/analyze/r2-a1-findings.md` § Residue rows（39 行表）；本报告不复制全部正文，按指针可逐条复核。
- **统一 disposition 理由**：**analyze 门仅 CRITICAL/HIGH 阻挡**；非阻塞 M/L 全部 `deferred`，**转 implement 关注**。
- **R2 增量新发现**：C 0 / H 0 / M 0 / L 0（无新增 M/L 行）。
- **邻域触及复读的两条**：`a1-F011`、`a1-F012` 在 SC-010 邻域复读后仍成立（residue 行 reason 记录）。
- **代表性 id（转 implement 优先关注）**：`a1-F003`、`a1-F006`、`a1-F010`、`a1-F011`、`a1-F012`、`a2-F001`、`a2-F002`、`a3-F001`、`a3-F002`、`a3-F004`、`a3-F005`、`a3-F007`、`a3-F008`。

## 6. R2 增量复检记录字段（round record fields）

### 6.1 touched-loci（R1 修复点，commit `d35ab18fd`；父 `1ff1964cb`）

- `.specify/specs/131-pre-action-structure-review/requirements.md` **L317**（RS-010）、**L331**（EP-005）、**L351**（SC-010）、**L364**（SC-010 Source）——修复 `a1-F002`（失败名基线的参照物 / 采集 / 冻结 / 比较定义）。
- 可复算：`git show --numstat --format='' d35ab18fd -- requirements.md` → `4\t4`（4 行替换、0 行增删）；`wc -l` = **424**（行数不变）；`git diff --name-only 1ff1964cb..HEAD` 仅 `requirements.md` + `test-evidence/repair-r1.md` + `test-evidence/repair-r1-gates.txt`。
- one-hop neighbors（同域）：引用 SC-010（L184–L185、L255–L256、L309–L310、L319、L380）、「基线 / 失败名」（L206 字节基线、L256/L422 FR-021 字节一致基线、L385 feature base `3ee961a17`、L58 缺口实测基线，均不同参照物）与清单条目（CHK001/002/011/027/029/036–040；`[Gap]` 0 命中）逐条复读——无冲突、无新发现。

### 6.2 reused domains（未触碰域，复用并具名 + 内容哈希；本轮**不复检**）

- **a2 域**（5 文件）：`plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`、`research.md`
  - digest_sha256：`b0291a6c8893efcd1ca07f8658c30e0589148ac0bc1f214fe5b67d4ba30429ce`
- **a3 域**（6 文件）：`contracts/engine-and-cli.contract.md`、`contracts/owner-and-declarations.contract.md`、`contracts/reading-and-degree.contract.md`、`contracts/scenarios-and-guards.contract.md`、`tasks.md`、`.specify/constitution.md`
  - digest_sha256：`4de6101d1bc54623139c9840a8193ff2814220b3452a79c9f0a3aec5005dcc53`
- 来源：`.specify/.tmp/sdd-loop/tmp/131-pre-action-structure-review/analyze-r2-reused-domains.json`（只读引用）。逐文件 sha256（11 文件）见 `r2-a1-findings.md` 头部（本轮只读实测；orchestrator digest 原样引用，未改 JSON）。
- 未触碰证据：`git diff --name-only 1ff1964cb..HEAD` 不含任一域文件；`git log -1 -- <域>` 止于 `e72ff3f9b`（plan 设计 bundle）/ `e50bc3ff8`（tasks）/ `46434d912`（constitution），均早于 repair `d35ab18fd`。

### 6.3 carried finding dispositions（前轮 findings 逐条处置）

| id | R1 severity | disposition | 核验证据 / 理由 |
|---|---|---|---|
| a1-F001 | HIGH | **rejected**（severity_after=none） | R1 验证器 verdict=`reject`（`…a1-f001.verdict.json`：result reject / severity_after none）；降级类字面量经指针定义（`requirements.md` L276 → `effective-concurrency.yaml` L22 `not_evaluated_literal: not_evaluated`），FR-008/FR-017/FR-018/FR-020 已闭合该读法，非「两读互斥」；不重报。 |
| a1-F002 | HIGH | **fixed** | 重读 `requirements.md` L351 现定义冻结失败名基线（参照物 / 命令 / 落盘 `<spec-dir>/baseline-failed.txt` / 比较单元 / 空允许差异集 / `comm -13` 判定 / owner 指针），L364 Source、L331 EP-005、L317 RS-010 对齐；closed-set-claims 要件齐备；owner 锚点全部可解析；`validate-requirements.py` 0 error / 0 warning；R1 缺口不再复现 → 闭合。 |
| 39 M/L（a1 18 / a2 10 / a3 11） | M 22 / L 17 | **deferred**（status=open） | 非阻塞 M/L；a2/a3 域复用未复检，a1 除 SC-010 邻域外未复检；analyze 门仅 CRITICAL/HIGH 阻挡；转 implement 关注。 |

## 7. Coverage Summary

- **Requirements inventory**：25 FR（FR-001…FR-025）· 10 SC（SC-001…SC-010；7 final / 3 supporting）· 6 User Stories · 28 Given/When/Then 验收场景 · 16 Edge Cases · 17 Assumptions（A-01…A-17）· 10 RS 行（RS-001…RS-010）· 6 EP（EP-001…EP-006）· 1 Q-01（resolved）· 4 Shared Strings（STR-001…STR-004）· 9 Clarification Q→A（CL-01…CL-09 约定锚，见 residue `a1-F014`）。
- **需求侧核验（a1 verified-consistent）**：FR 25/25 带 `**可复算判据**` 与 ≥1 SC 引用；每个 SC 被 ≥1 验收场景引用；每个 SC 有 `Path` 标签与 Measurement Source 行；`**Input**` 两段引文为 `**Input**` 行字节子串；`[[STR-NNN]]` 引用可解析。
- **契约 / 任务覆盖（a3 checked-consistent）**：contracts 4 文件 24 条款 `C-01…C-24`（owner 7 / engine 6 / reading 7 / scenarios 4）各定义一次、无重复；每条款 `(FR-…; SC-…)` 与 §可追溯性 行一致；4 契约头 union = FR-001…FR-025 与 SC-001…SC-010；tasks 38 行 `T001–T038` / 9 相位、全 `[ ]`、`[blockedBy:]` 可解析且依赖图无环；`[green:]` 24 claims 每条款恰一次、契约内任务号单调递增；EAS 77 members；夹具算术 17 records + 5 mutations + 26 scenarios = 48；Plan-Derived Coverage 79 行（77 EAS + 1 受影响 pin 测试 + 1 证据汇点类行）；Tests Mode ON + red-first T011 + GATE-5 机械可判。
- **覆盖口径读数**：clauses 24/24 claimed（100%）；FR 25/25、SC 10/10（Coverage 表与任务脚注两套枚举均覆盖全量，但逐任务归属互不一致 → residue `a3-F001` M）。
- **覆盖缺口 / 不一致（开放 M/L，转 implement）**：`a3-F001`（两套覆盖率枚举分歧，M）、`a3-F002`（T024 缺 T025 依赖，M）、`a3-F003`（T031/T032 无 blockedBy，M）、`a3-F007`（C-07 义务无承载任务，M）、`a3-F008`（C-24 全量套件义务无承载任务，M）、`a2-F007`（quickstart S-2 仅 4 场景 vs EAS 11 场景，L）、`a1-F012`（canonical 委托原文不持久，M）。
- **Checklist accountability (pass H)**：quality checklist 40 items（CHK001…CHK040）0 个 `[Gap]` 标签 → unchecked [Gap] 0 → `unchecked(0) + unraised(0) + undispositioned(0) = 0`；legacy checklist 19/19 勾选。
- **Unmapped Tasks**：0（38/38 任务行分属 9 个相位；24/24 条款各有唯一 green claim；无孤儿任务）。

## 8. Feature Linkage Summary

| 核对项 | 读数 | 结论 |
|---|---|---|
| 注册表 `.specify/features.md` | `**Total Features**` = 124 = 124 唯一数据行；131 行（L140）Status `Planned`，row 唯一，Detail / Spec 路径存在 | 链接在；状态与 requirements 头 `**Status**: Draft`（L5/L29）漂移 → residue `a1-F018`（L） |
| 详情 `.specify/features/131-pre-action-structure-review.md` | Status `Planned`；Related Feature 候选 093 Blocked、060/064/070/122 Implemented、094/095 Ready for Review 与注册表一致；detail L29「四形态映射既有词表六码」实列 5 码（`budget-reserve` 被 FR-016 排除）→ residue `a1-F016`（L） | 链接在（计数漂移以 residue 记） |
| `feature-ref.md` | FR→条款 25/25、SC→证据 10/10 映射覆盖；与 `plan.md` SC→契约映射 10 行有 5 行不一致（SC-002/004/005/006/009）→ residue `a2-F001`（M） | 映射漂移（residue） |
| 标签一致性 | contracts 与 tasks 均为 `131-pre-action-structure-review` | 一致 |
| **Feature Linkage %** | 域内可机械计算：FR→clauses 25/25（100%）· SC→contracts 10/10（100%）· 注册表/详情/路径链接在 · task 承载两枚举不一致（`a3-F001` residue，不丢覆盖） | **域内机械 trace 闭合（100%）；漂移以 residue 记** |

## 9. Constitution Alignment Issues

| 核对项 | 读数 |
|---|---|
| CRITICAL 宪法冲突 | **0 条**（本线无 CRITICAL 宪法冲突；a1 类别计数「宪法冲突 0」） |
| a3 / r2-a3 域（in-domain check） | 无 MUST 冲突：IV（T003–T010 测试先于 T012+，T011 red gate）、VII（workflow gates；无 `[~]` 延后行；无状态回退）、IX（stdlib-only 只读引擎，无新服务）、XIV（contracts 声明为 design-source 非第二 owner）、XX（唯一入口 `scripts/bash/run-tests.sh`）、XXI（引擎 CLI 为只读脚本需求超集）、XXIII（tasks 无冲突）、XXIV（无新命令/skill 面）、XXV（`**Input**` 逐字经 C-07/T002/T037 保全）、XXVI（临时输出在 `.specify/.tmp/`，T006/T031 清理） |
| 原则违背级 finding | 0 条（无原则违背级 finding；有 1 条 MEDIUM 覆盖缺口类 residue 未被抬级为原则冲突） |
| **结论** | **Constitution Alignment Issues：0 条 CRITICAL 冲突** |

## 10. Unmapped Tasks

- **Unmapped Tasks = 0**：38/38 任务行 `T001–T038` 分属 9 个相位；24 条款各有唯一 `[green:]` 任务点；`[blockedBy:]` 全部可解析且依赖图无环（a3 checked-consistent）。
- **Advisory（residue，不造成未映射）**：`a3-F001`（覆盖率表与任务脚注不一致）、`a3-F002`（T024 缺 T025 依赖）、`a3-F003`（T031/T032 无 `blockedBy`）、`a3-F007`/`a3-F008`（C-07/C-24 义务无承载任务）。

## 11. Systemic Observations

1. **欠指定族（可判定谓词 / 边界未闭合）**：`a1-F003`（降级 factual 码）、`a1-F004`（「实质变化」触发）、`a1-F005`（拒绝理由 token→判据映射）、`a1-F006`（事实条目顶层 schema）、`a1-F009`（粒度理由行字段封闭面）、`a1-F010`（输入错误退出 2 面）、`a1-F011`（FR-025 两判据量尺）、`a2-F002`（I-04「具名」谓语）、`a2-F003`（I-06 多行语义）、`a2-F004`（标量类型失败映射）、`a3-F004`（`record-missing`/`record-unreadable` 无赋值）、`a3-F010`（非映射行错误码）。
2. **条款—任务投影漂移族**：`a3-F001`（Coverage 表 vs 任务脚注）、`a3-F002`（依赖缺失）、`a3-F003`（T031/T032 无 blockedBy）、`a3-F005`（C-09 vs C-10 退出码分类张力）、`a3-F006`（C-08 自相矛盾字面量规则）、`a3-F007`/`a3-F008`（C-07/C-24 义务无承载）、`a3-F011`（T030 检查 reach 盲点）。
3. **计划文档内部不一致族**：`a2-F001`（plan vs feature-ref SC→契约 5/10 不一致）、`a2-F005`（PA4 F-1…F-7 vs F-8）、`a2-F006`（E-8 基线「plan 记录」不存在）、`a2-F008`（research 量化断言无 M 行背书）、`a2-F010`（`evidence_form` 无消费者）、`a2-F009`（写域互斥 / verifier 相异未定义）。
4. **状态 / 元数据残留**：`a1-F013`（三条 CHK 前提陈旧）、`a1-F014`（CL-NN 不可解析）、`a1-F015`（RS 表脚注 FR-022）、`a1-F016`（六码 vs 5 码）、`a1-F017`（legacy checklist 缺 Readers）、`a1-F018`（Draft vs Planned）、`a1-F019`（clarify 值域三处重复）、`a1-F020`（STR 引用约定被绕过）、`a2-F007`（quickstart 场景覆盖）。
5. **已证正向读数**：0 宪法冲突；24/24 条款单次认领；FR 25/25 可复算判据；48 夹具算术闭合；Tests Mode ON + GATED red-first 机械可判；checklist 40 条 0 `[Gap]`；`**Input**` 两段原文为字节子串；repair-r1 后 `validate-requirements` 0 error / 0 warning。

（以上为 cluster 级观察，不抬高任何单行 severity。）

## 12. Metrics

- **Total Reqs**：25 FR + 10 SC（7 final / 3 supporting）；6 US / 28 scenarios / 16 Edge / 17 A / 10 RS / 6 EP / 1 Q resolved / 4 STR / 9 clarifications。
- **Tasks**：38 行 / 9 相位 / Tests Mode ON / 24 clause green claims（24/24）/ EAS 77 / Plan-Derived Coverage 79 / fixtures 48（17+5+26）。
- **Coverage %**：clauses 24/24 claimed（100%）；FR 25/25（100%；两枚举归属漂移 `a3-F001`）；SC 10/10（100%）。
- **Feature Linkage %**：in-domain 机械 100%（FR 25/25 → clauses、SC 10/10 → contracts；注册表/详情链接在），漂移以 residue 记。
- **Finding 总量（全轮 raw）**：41 条（R1 41 / R2 新增 0）→ **CRITICAL 0 / HIGH 2 / MEDIUM 22 / LOW 17**。
- **原始类别计数**：inconsistency / 内部不一致 12 · underspecification / 欠指定 13 · ambiguity / 歧义 8 · coverage gap / 覆盖缺口 5 · feature linkage / 特性链接 2 · duplication / 重复定义 1 · constitution / 宪法冲突 0（合计 41）。
- **验证后 / 修复后终态**：原始 H 2 → confirm 1（`a1-F002`，fixed / 已闭合）· downgrade 0 · reject 1（`a1-F001`，severity_after=none）；R2 新增 0；**终态开放 39 条 = MEDIUM 22 / LOW 17 / HIGH 0 / CRITICAL 0**。
- **终态开放类别计数**：inconsistency 11 · underspecification 12 · ambiguity 8 · coverage gap 5 · feature linkage 2 · duplication 1（合计 39；即原 41 减去 2 条 HIGH）。
- **验证波**：sent 2 → confirm 1 / downgrade 0 / reject 1（downgrade 率 0/2；reject 率 1/2）。
- **门读数**：R2 新增经确认 C/H = 0；前轮经确认 C/H unresolved/partial = 0 → **门判定 PASS**。
- **清单欠账**：0（`[Gap]` 0 条；legacy checklist 19/19 勾选）。

## 13. Rerun delta

### 13.1 R1（首轮）

- 无前轮基线；首轮检测 41 条（C 0 / H 2 / M 22 / L 17）；验证波 sent 2 → confirm 1 / downgrade 0 / reject 1；repair-r1 `d35ab18fd` 修复唯一确认 HIGH（`a1-F002`）。

### 13.2 R2 vs R1（修复提交 `d35ab18fd` 后增量复检）

- **修复基线**：`d35ab18fd`（父 `1ff1964cb`）；touched-loci = requirements.md L317/L331/L351/L364（a1 域）；a2/a3 两域未触碰 → 具名复用（§6.2）；增量复检协议适用（非全量重跑）。
- **Resolved Since Last Run（1 条）**：
  - `a1-F002`（confirmed HIGH）— repair-r1 `d35ab18fd`：requirements.md L351 SC-010 追加冻结失败名基线的参照物 / 采集命令 / 落盘文件 `<spec-dir>/baseline-failed.txt` / 比较单元 / 空允许差异集 / `comm -13` 判定 / owner 指针；L364 Source、L331 EP-005、L317 RS-010 对齐；`r2-a1` 判 fixed（重读证据 + owner 锚点可解析 + `validate-requirements.py` 0 error / 0 warning）。
- **New Since Last Run（0 条）**：无（C 0 / H 0 / M 0 / L 0）——包括修复自身引入的新发现也为 0。
- **carried over（39 条）**：a1 18（`a1-F003`…`a1-F020`；M 10 / L 8）+ a2 10（`a2-F001`…`a2-F010`；M 4 / L 6）+ a3 11（`a3-F001`…`a3-F011`；M 8 / L 3），全部 `status=open` / `disposition=deferred`。
- **Headline**：前轮确认 HIGH 已清零（1/1 已闭合）与 R2 复检未见新确认 C/H（0）为两个独立陈述，本报告二者同时成立 → **门判定 PASS**。

## 14. 只读阶段证据摘录（repair-r1 gates）

来源：`test-evidence/repair-r1-gates.txt`（只读引用；另 `r2-a1-findings.md` 记录确定性门 backstop 只读复跑）。

| 门 | 命令 / 文件 | 读数 | 判定 |
|---|---|---|---|
| Gate 1 | `validate-requirements.py requirements.md` | `status: ok`；七项 check 全 pass（id-contiguous / doc-order / ref-resolvable / marker-count / dup-id / path-marker / assumptions-required）；scanned 425 lines, 35 definition rows, 4 shared strings；**0 error(s), 0 warning(s)**；rc=0 | 通过 |
| Gate 2 | `pre-analyze-check.py --stage requirements` | **decision=pass** errors=0 advisories=317 waived=0；edited-line findings (requirements.md L317/331/351/364)=`[]`；rc=0 | 通过 |
| Gate 3 | `pre-analyze-check.py --stage plan` | **decision=pass** errors=0 advisories=317 waived=0；rc=0 | 通过 |
| Gate 4 | `pre-analyze-check.py --stage tasks` | **decision=pass** errors=0 advisories=317 waived=0；rc=0 | 通过 |
| Gate 5 | `audit-plan-changes.py --base 1ff1964cb --head HEAD`（声明文件空） | `touched_paths=[]`、`uncommitted_paths=[]`、`undeclared=false`、`classification=none`、`diff_stats=[]`；rc=0 | 通过 |
| Gate 6 | `validate-tasks.py tasks.md` | **PASS** — 0 error(s), 0 warning(s)；rc=0 | 通过 |
| 提交 | `d35ab18fd` | 3 files（requirements.md + repair-r1-gates.txt + repair-r1.md），+109/-4（requirements.md 8 行 diff = 4 行替换） | 已落盘 |
| R2 backstop（只读复跑，r2-a1） | `validate-requirements` / `validate-checklist` / `pre-analyze-check --stage requirements` | validate-requirements status ok 0/0 rc 0；validate-checklist status ok 0/0 40 items / 40 traceable；pre-analyze-check decision=pass errors=0 advisories=317 waived=0 | 通过 |

## 15. 输入质量记录、只读声明与限制

- **写面**：本文件（`.specify/specs/131-pre-action-structure-review/test-evidence/analyze/merged-report.md`）与 `.specify/specs/131-pre-action-structure-review/test-evidence/analyze.jsonl`（保留既有 2 行 `verifier-dispatch` 原样，追加恰一条 E3 `row_type=stage-status` 行）；另按「Wrap-up 记账例外」写 run-determination / exec-quant / feedback 记录与 close-out receipt；按派发指令把 analyze 记录（findings R1–R2 + merged-report + analyze.jsonl + wrap-up 记账）一次显式路径提交，未提交其他文件。
- **只读边界**：未修改任何 findings / verdict / repair 记录 / repair gates 输入；未触碰任何规格制品（requirements / plan / tasks / contracts / checklists 零触碰，requirements.md 的 4 行改动属 repair-r1 `d35ab18fd` 已提交内容）；未写 `journal.md`、未写状态脊、未派发子代理、未加载驱动技能、未 push、未切分支。
- **输入清单披露**：findings 4 份（a1 / a2 / a3 / r2-a1）；repair 记录 2 份（`repair-r1.md` / `repair-r1-gates.txt`）；verdict 2 份（`…-analyze-a1-a1-f001.verdict.json` / `…-a1-a1-f002.verdict.json`）；reused-domains 记录 1 份（`analyze-r2-reused-domains.json`）——与派发描述一致，无缺失、无多余。
- **输入质量记录**：
  - findings 异常行：`a2-findings.md` 带 `Anomaly line: 未发现异常（无就地修复）`；`a3-findings.md` 带 `anomaly line: 未发现异常`；`a1-findings.md` 未单列异常行（文件内亦无异常记录）；`r2-a1-findings.md` 带 2 条显式 `ANOMALY:` 行（均已由 worker 就地纠正，集成层照录并采纳 39 条）：① 派发文本称 residue「共 36 条」实为 39 条（10+8+4+6+8+3=39），worker 逐条枚举全部 39 条；② 派发文本称 reused-domains JSON 含逐文件 sha256（实际仅 digest + 文件路径集），worker 只读实测 11 文件 sha256 记入 findings 头部，未改 JSON。
  - `r2-a1` 复述 R1 finding id 的条目为 carried disposition / residue 行（非新声明）；按「先声明先得」，R1 定义保留，`r2-a1` 指针指向状态副本；跨包新声明重复 id = 0。
  - 机械复算（归并者只读复算，与输入一致）：41 finding 定义 = R1 41 + R2 0；residue 39 = 22 M + 17 L（a1 18 / a2 10 / a3 11；逐行 `status=open` / `disposition=deferred`）；verdict 2 份 `checks[0].result` = `reject` / `confirm`（`severity_after` = `none` / `HIGH`）；`git show --numstat d35ab18fd -- requirements.md` = `4 4`；reused-domains JSON digest 与派发一致。
  - 状态脊 `.specify/state/131-pre-action-structure-review.md` 位于主仓（worktree 内无 `.specify/state/`），只读引用其 analyze 各 U2/U3/U4 记录；未写。
- **限制**：各包 read domain 文件级互斥，cross-domain 事项仅作提及、未作判定依据；M/L 未经独立验证（按 §5.5 免验）；VERDICT / findings 的原始判定与严重级未被本归并改写；本阶段为只读阶段，未运行任何测试（E3 `status=not-run-docs-only`）。

---

_归并完成：2026-12-18 · stage-integrator · 输入 counts: findings 4 份 / repair 记录 2 份 / verdict 2 份 / reused-domains 记录 1 份 · 写面 2 文件（merged-report.md + analyze.jsonl）+ wrap-up 记账 + 收据_
