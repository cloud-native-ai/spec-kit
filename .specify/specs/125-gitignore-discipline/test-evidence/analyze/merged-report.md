# analyze 合并报告 — 125-gitignore-discipline

- **Line / stage**: `125-gitignore-discipline` / `analyze`（3 轮回环收敛 + stage-integrator 确定性归并）· run `r20261214T125243Z-125a` · 2026-12-14
- **归并**: stage-integrator 确定性归并 · 本报告为唯一分析报告产出（E3 行见 `test-evidence/analyze.jsonl`）
- **归并规则**: 轮次时间序 `R1 → R2 → R3` → 包序 `a1 → a2 → a3`；节内按 finding id 字典序；跨包重复 id 先声明先得（保留指针指向被抑制副本）。**跨包重复 id 实测 = 0**（166 个 finding 定义 id 全轮唯一；跨轮引用仅出现在各轮 residue dispositions 中，不构成重复声明）。
- **输入 findings（9 份 + 2 份修复记录，全部只读）**: `a1-findings.md` · `a2-findings.md` · `a3-findings.md` · `r2-a1-findings.md` · `r2-a2-findings.md` · `r2-a3-findings.md` · `r3-a1-findings.md` · `r3-a2-findings.md` · `r3-a3-findings.md` · `repair-r1.md` · `repair-r2.md`
- **输入 verdict（14 份，R1 8 + R2 5 + R3 1）**: `wp/125-gitignore-discipline-analyze-a1-a1-f005.verdict.json` · `…a1-f019…` · `…a1-f031…` · `…a3-f001…` · `…a3-f002…` · `…a3-f003…` · `…a3-f004…` · `…a3-f005…` · `…r2-a2-f009…` · `…r2-a2-f010…` · `…r2-a2-f011…` · `…r2-a3-f001…` · `…r2-a3-f002…` · `…r3-a3-f001…`
- **输入门读数**: `test-evidence/repair-r1-gates.txt` · `test-evidence/repair-r2-gates.txt`
- **四态词表归一**: `fixed` / `resolved` → **已闭合**；`partially` / `partially-resolved` / 部分修复后残留另立 → **部分**；`open` / `unresolved` → **未闭合**；`deferred`（具名延后）→ **具名延后**；`regressed` / `rejected` / `invalidated-by-change` 均不计入经确认 C/H 四态（reject 单列附录）。
- **归并原则**: 不改变任何输入包内的判定、严重级与四态原文；只做归并、计数与门读数；全部计数可由上述输入逐条复算。

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 | 包（派发顺序） | 新增 C | 新增 H | 新增 M | 新增 L | 前轮 C/H 四态（归一为 已闭合 / 部分 / 未闭合 / 具名延后） | 独立验证波 sent / confirm / downgrade / reject | 修复提交 |
|---|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 0 | 8 | 33 | 15 | n/a（首轮检测） | 8 / 6 / 1 / 1 | `763cdc3f9`（repair-r1：6 条确认 HIGH 修复；a1-F031 downgrade→MEDIUM 顺带修；a3-F002 reject 未改） |
| R2 | r2-a1 → r2-a2 → r2-a3 | 0 | 5 | 35 | 16 | **已闭合 5 · 部分 1 · 未闭合 0 · 具名延后 0**（R1 经确认 H 6：a1-F005 / a3-F001 / a3-F003 / a3-F004 / a3-F005 已闭合；a1-F019 部分——规范正文已修、detail:78 残余重定级 MEDIUM `r2-a1-F018`） | 5 / 4 / 0 / 1 | `7b9d62e72`（repair-r2：4 条确认 HIGH 修复；r2-a3-F002 reject 未改） |
| R3 | r3-a1 → r3-a2 → r3-a3 | 0 | 1 | 36 | 17 | **已闭合 10 · 部分 0 · 未闭合 0 · 具名延后 0**（R1 6 + R2 4；含 a1-F019 经 detail:78 同步完全闭合、r2-a1-F018 闭合；r2 确认 HIGH 4 全部经 R3 复核为已闭合） | 1 / 0 / 0 / 1 | 无新修复提交（R3 唯一 HIGH `r3-a3-F001` 被 reject；0 条确认 C/H；HEAD 保持 `7b9d62e72`） |

**逐包新增计数（检测原始读数，可由各 findings 文件复算）**

| 轮次 | 包 | C | H | M | L | 合计 |
|---|---|---|---|---|---|---|
| R1 | a1 | 0 | 3 | 22 | 9 | 34 |
| R1 | a2 | 0 | 0 | 5 | 3 | 8 |
| R1 | a3 | 0 | 5 | 6 | 3 | 14 |
| R2 | r2-a1 | 0 | 0 | 24 | 9 | 33 |
| R2 | r2-a2 | 0 | 3 | 6 | 3 | 12 |
| R2 | r2-a3 | 0 | 2 | 5 | 4 | 11 |
| R3 | r3-a1 | 0 | 0 | 25 | 9 | 34 |
| R3 | r3-a2 | 0 | 0 | 6 | 4 | 10 |
| R3 | r3-a3 | 0 | 1 | 5 | 4 | 10 |
| **合计** | 9 包 | **0** | **14** | **104** | **48** | **166** |

- **全轮合计** 166 条 finding 定义（R1 56 / R2 56 / R3 54）；新增原始 C 0 / H 14 / M 104 / L 48。
- **14 条原始 HIGH 的验证后分解**：confirm 10 · downgrade 1（a1-F031 → MEDIUM）· reject 3（a3-F002 / r2-a3-F002 / r3-a3-F001）→ **经确认 C/H 共 10 条**（R1 6 + R2 4 + R3 0）。
- **验证波合计**：sent 14 / confirm 10 / downgrade 1 / reject 3（downgrade 率 1/14；reject 率 3/14）。
- **前轮 C/H 四态口径**：仅统计「经确认 C/H」（validator `confirm` 保留 HIGH/CRITICAL；downgraded / rejected 不计入）。R2 行统计 R1 经确认 H 6 条在 R2 判定时的状态；R3 行统计前轮经确认 C/H 10 条（R1 6 + R2 4）在 R3 判定时的状态。

## 2. 最终门判据读数（Final gate reading）

| 判据 | 读数 | 判定 |
|---|---|---|
| ① R3 新增经确认 CRITICAL/HIGH = 0 | R3 检测新增 C 0 / H 1（`r3-a3-F001`）；独立验证波 1 份 verdict：sent 1 → confirm 0 / downgrade 0 / reject 1（`severity_after=none`）→ **经确认 C/H = 0** | **通过** |
| ② 全部前轮经确认 C/H 的 unresolved/partially = 0 | 前轮经确认 C/H 共 **10** 条（R1 6：`a1-F005`、`a1-F019`、`a3-F001`、`a3-F003`、`a3-F004`、`a3-F005`；R2 4：`r2-a2-F009`、`r2-a2-F010`、`r2-a2-F011`、`r2-a3-F001`）→ 四态：**已闭合 10 · 部分 0 · 未闭合 0 · 具名延后 0** → unresolved/partially = **0** | **通过** |

**门判定：PASS**。

- 两条读数为真且互不替代（rerun-delta 纪律）：① **新检出干净的复跑**——R3 新增经确认 C/H = 0（唯一 HIGH 经独立验证 reject）；② **前轮账已清零**——前轮 10 条经确认 C/H 全部有闭合证据：R1 的 6 条由 `763cdc3f9`（repair-r1）修复并经 R2 residue / R3 复核确认；R2 的 4 条由 `7b9d62e72`（repair-r2）修复并经 R3 `r2-a2` / `r2-a3` rerun delta 确认 resolved（其中 `r2-a3-F001` 为 C-09/C-11 修复后任务侧残留，随 repair-r2 闭合）。
- 非门阻塞项：R3 终态开放 M/L 53 条（36 M / 17 L，见 §5）；口径 §7「LOW/MEDIUM only → proceed with suggestions」，转 implement 关注。
- 被 reject 的 HIGH 行（`a3-F002` / `r2-a3-F002` / `r3-a3-F001`，同一 baseline-watchlist 主张）不移出记录，逐字载入 §4.4 **Unvalidated Findings** 附录；未改写其判定/严重级（validator `severity_after=none`）。

## 3. 逐轮 × 包归并明细

### 3.1 主表：经确认 CRITICAL/HIGH（10 条，全部已闭合）+ downgrade 行（1 条）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation / Disposition |
|---|---|---|---|---|---|---|
| a1-F005 | inconsistency | owner-page rule body / instructions stage-1 / guard SC-003(1)（规则正文 → 流程 → 守卫） | HIGH（validated: confirm） | `requirements.md:208` (FR-006), `:202` (FR-003), `:226` (FR-015), `:319` (SC-003(1)) | FR-006 的「或取得显式授权」创建出口与 FR-003 的封闭例外禁令 / FR-015 五项例外（无创建授权）同对象互斥；SC-003(1) 拒绝且无授权路径。 | **已闭合** — repair-r1 `763cdc3f9`：FR-006 改为三条具名创建路径 +「MUST NOT 存在第四出口」；US2 AS1、Edge Case 对齐；R2/R3 复核保持 resolved。 |
| a1-F019 | inconsistency | owner-page exception table / guard SC-006 / SC-006 acceptance（规则正文 → 守卫） | HIGH（validated: confirm） | `requirements.md:226` (FR-015), `:268` (A-07), `:322` (SC-006), `:358`, `:365`; `.specify/features/125-gitignore-discipline.md:78`; `checklists/requirements-quality-2026-12-14.md:51` (CHK020) | 「至少包含以下五项」与同条 / A-07 / detail 的封闭「不增不减 / 为下限且封闭」互斥，可容第六项。 | **已闭合** — repair-r1：FR-015「包含且仅包含以下五项… MUST NOT 存在第六项」、A-07 对齐；repair-r2 同步 detail:78（关闭 `r2-a1-F018` 残留）；R3 复核保持 resolved。 |
| a3-F001 | inconsistency | scripts/python/gitignore-gate.py classify verdict + tests/contract/test_gitignore_discipline.py FR-013(b) fixture → verification.md SC-002 / GATE-1 | HIGH（validated: confirm） | `contracts/gate-interface.contract.md:13` (C-09), `:15` (C-11); `contracts/guard-and-wiring.contract.md:11` (C-20(b)) | C-11 用默认 `git check-ignore` 判定且 C-09 禁 `--no-index`，而 C-20(b) 要求暂存的被忽略路径判 `ignored`——已暂存路径默认查询不命中，同对象互斥判决。 | **已闭合** — repair-r1 统一 C-09/C-11/C-20(b) 于 `--no-index`；任务侧残留 T011/T012 经 `r2-a3-F001`（R2 确认 H）检出并随 repair-r2 修复；R3 focus check 无残留矛盾。 |
| a3-F003 | inconsistency | tasks.md T026 scope-closure audit → verification.md SC-009 / SC-010 | HIGH（validated: confirm） | `contracts/guard-and-wiring.contract.md:14` (C-23); `tasks.md:74`, `:125`, `:231` | C-23 证据落点类不含 spec 根 `coverage-baseline.txt`（T002 产出、row 34 归类、T026 审计）→ 必产物归属矛盾。 | **已闭合** — repair-r1：C-23 纳入 spec 根 `coverage-baseline.txt` 并改为路径族谓词，与 row 34 / T002 / T026 对齐；R3 复核一致。 |
| a3-F004 | underspecification | tasks.md T026 scope-closure audit / verification.md SC-009 containment claim | HIGH（validated: confirm） | `contracts/guard-and-wiring.contract.md:14` (C-23); `tasks.md:41-74`, `:231` | C-23 允许差异集按被编辑源 fan-out + 依赖映射派生无法机械推导手写 EAS 成员 / 证据落点；包含性判据不可机械复算。 | **已闭合** — repair-r1：允许差异集 = plan EAS 33 个具名成员 ∪ 证据落点类（路径族谓词）；依赖映射仅校验镜像/投影对子集；SC-009 对齐；R3 复核一致。 |
| a3-F005 | coverage-gap | verification.md → Completion Gate GATE-4 / T030 | HIGH（validated: confirm） | `tasks.md:32` (GATE-4), `:51` (EAS row 11), `:234` (T029), `:235` (T030) | GATE-4 要求 `smoke_command=` / `smoke_exit_code=0` / `smoke_evidence_path=`，但无任务产出这些键（`grep smoke` 仅 GATE-4）→ GATE-4 不可满足。 | **已闭合** — repair-r1：T029 规定精确 `SC-NNN_status=` 块与三键 smoke 记录及证据 `test-evidence/smoke-2026-12-14.txt`；EAS row 11 Note 列入 smoke record；R3 focus check 可满足。 |
| r2-a2-F009 | inconsistency | plan → tasks / implementation（gitignore-gate.py classify 判定序与已跟踪路径包含性）/ tests/contract/test_gitignore_discipline.py | HIGH（validated: confirm） | `plan.md:112-114,119,121` (T-002); `research.md:82-83,180-183` (M-05 / C-D3); `data-model.md:57` (E-5) | 设计产物仍锚定默认 `git check-ignore --stdin -z`（不传 `--no-index`），未承接 Round-1 C-09/C-11 的 `--no-index` 语义。 | **已闭合** — repair-r2 `7b9d62e72` 同步 T-002 / M-05 / C-D3 / E-5 至 `--no-index`；R3-a2 确认 resolved。 |
| r2-a2-F010 | ambiguity | SC-006 / SC-009（带日期证据归类与例外判定）/ plan → tasks / implementation | HIGH（validated: confirm） | `plan.md:36,471`; `data-model.md:71-72,82,149`; `research.md:154`; `feature-ref.md:82,85` | 「带日期证据谓词」旧措辞残留且域内无可判定义（文件名 / 内容 / 字段未定），SC-006 / SC-009 不可复算。 | **已闭合** — repair-r2 同步为 C-23 路径族谓词 + FR-015(3)/C-15(3) owner 定义与可判条件；R3-a2 确认 resolved（`带日期` 0 hit）。 |
| r2-a2-F011 | inconsistency | SC-009 scope containment（允许差异集归类）/ plan → tasks / implementation | HIGH（validated: confirm） | `plan.md:41`; `data-model.md:149`; `feature-ref.md:85` | 允许差异集派生旧措辞残留且不可机械复算；比较单元未定义；I-10 缺基线指称。 | **已闭合** — repair-r2 对齐允许差异集 = EAS 33 成员 ∪ 证据落点类、比较单元定义、基线 `aaccec31d`（三处一致）；R3-a2 确认 resolved。 |
| r2-a3-F001 | inconsistency | scripts/python/gitignore-gate.py check-ignore/classify behavior + tests/contract/test_gitignore_discipline.py FR-013(b) fixture → verification.md SC-002 / C-20(b) | HIGH（validated: confirm） | `tasks.md:174` (T011), `:175` (T012); `contracts/gate-interface.contract.md:13` (C-09), `:15` (C-11) | T011/T012 仍写默认查询（no `--no-index`）语义，与修复后的 C-09/C-11/C-20(b) 矛盾；C-20(b) fixture 不可满足。 | **已闭合** — repair-r2 同步 T011/T012 至 `--no-index` 与同一查询语义；R3-a3 确认 resolved。 |
| a1-F031 | ambiguity | SC-009 acceptance / US6 AS4 / scope verification（成功判据 → 验证） | MEDIUM `(validated: downgraded)` | `requirements.md:325` (SC-009), `:236` (FR-022), `:64` | SC-009 封闭集包含性声称不可机械判定（两种择一派生、未枚举结构不变量、比较单元未冻结、未定义聚合词判据、证据落点归属未述）。 | **已闭合（降级后 MEDIUM）** — repair-r1 §2 将 SC-009 改为与 C-23 同一机械允许差异集定义；R2/R3 复核 resolved；逐字边界见 §4.2。 |

> 验证后处理出口：downgrade 行 `a1-F031`（`(validated: downgraded)`，新严重级 MEDIUM）已列入上表并在 §4.2 逐字承载两边界；reject 行 `a3-F002` / `r2-a3-F002` / `r3-a3-F001` 移入 §4.4 Unvalidated Findings 附录（含逐字边界）。

### 3.2 R1 · a1（34 条：C 0 / H 3 / M 22 / L 9）

- **验证**：HIGH 3 sent → confirm 2（`a1-F005`、`a1-F019`）/ downgrade 1（`a1-F031` → MEDIUM `(validated: downgraded)`）/ reject 0。
- **C/H 处置**：`a1-F005`、`a1-F019` 已闭合（repair-r1；`a1-F019` 的 detail:78 残留由 repair-r2 关闭）；`a1-F031`（downgraded MEDIUM）已闭合（repair-r1 §2 顺带修）。
- **M/L**：22 M / 9 L（全量明细 `a1-findings.md`；后续载体 `r2-a1-findings.md` → `r3-a1-findings.md`）。代表：`a1-F004`（FR-002 原则块约束未映射 SC-001，M）、`a1-F007`（意图交付物声明载体未定义，M，CHK011 Gap）、`a1-F016`（非 git 降级记录载体未定义，M，CHK019 Gap）。
- **Checklist accountability (pass H)**：quality checklist 40 CHK；未勾 `[Gap]` 2 条（CHK011→`a1-F007`；CHK019→`a1-F016`）均 raised → unchecked 2 / unraised 0 / undispositioned 0 = gate-blocking residual 0。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.3 R1 · a2（8 条：C 0 / H 0 / M 5 / L 3）

- **验证**：无 C/H → 不触发独立验证波。
- **终态**：8 条全部 carried over（`a2-F001`…`a2-F008` → `r2-a2-F001`…`F008` → `r3-a2-F001`…`F008`）；其中 `a2-F004` 在 Round-2 部分修复后收窄为 `r3-a2-F004`（LOW）。
- **代表**：`a2-F001`（research M-07 缺失而 EP-005 引用，M）、`a2-F003`（PA3/E-6/V-05 `record:` 校验逐级弱化，M）、`a2-F005`（Inherited Blockers 缺 124 `deferred_tasks=` 读数，M）、`a2-F007`（quickstart S-1 二值判定，M）。全量明细 `a2-findings.md` / `r3-a2-findings.md`。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.4 R1 · a3（14 条：C 0 / H 5 / M 6 / L 3）

- **验证**：HIGH 5 sent → confirm 4（`a3-F001`、`a3-F003`、`a3-F004`、`a3-F005`）/ downgrade 0 / reject 1（`a3-F002` → §4.4）。
- **终态**：4 条确认 H 已闭合（repair-r1；`a3-F001` 任务侧残留 `r2-a3-F001` 经 repair-r2 闭合）；`a3-F002` rejected（附录）；`a3-F010`（M）repair-r1 顺带修已闭合；其余 M 5 / L 3 = 8 条 open 延续至 `r3-a3`。
- **M/L**：6 M / 3 L（全量明细 `a3-findings.md` / `r3-a3-findings.md`）。代表：`a3-F006`（C-24 5 个扫描面仅 1 个有任务映射，M→`r3-a3-F002`）、`a3-F007`（T025 无下游依赖，M→`r3-a3-F003`）、`a3-F008`（CLI 边界未决，M→`r3-a3-F004`）、`a3-F011`（GATE-4 仅查 final-path SC 状态行，M→`r3-a3-F006`）。
- **域内 Coverage / Linkage / Constitution 读数**：contracts 5 份 / 24 clauses；tasks 30 行；24 green tags 每 clause 恰一次；FR-001…FR-023 23/23 引用；无 placeholders；依赖 acyclic（唯一定序缺陷 `a3-F007`）；宪法对齐无 MUST 冲突。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.5 R2 · r2-a1（33 条：C 0 / H 0 / M 24 / L 9）

- **前轮 residue（R1 a1 34 条）**：fixed 2（`a1-F005`、`a1-F031`）/ deferred 32 / rejected 0；其中 `a1-F019` 规范正文已修、detail:78 残余重定级 MEDIUM `r2-a1-F018`。
- **Rerun delta（本域）**：Resolved Since Last Run = `a1-F005`、`a1-F031`；Partially = `a1-F019`（→ `r2-a1-F018` M 残留）；New Since Last Run = `r2-a1-F033`（M，origin: introduced by Round-1 FR-015 closed-wording repair）；carried over 31。
- **验证**：无 C/H → 不触发独立验证波。
- **M/L**：24 M / 9 L（全量明细 `r2-a1-findings.md` / `r3-a1-findings.md`）；后续 `r2-a1-F018` 在 repair-r2 闭合（`r3-a1` 确认），`r3-a1` 另新增 2 条 M。
- **Checklist accountability**：2 个 `[Gap]` 均 raised（CHK011→`r2-a1-F006`；CHK019→`r2-a1-F015`）；`checklists/requirements.md` 的 R2 读数「40/40 checked」被 `r3-a1` 更正为 17 项全 `[x]`（见 §13 输入质量记录）。

### 3.6 R2 · r2-a2（12 条：C 0 / H 3 / M 6 / L 3）

- **新增 / 延续**：新增 4（`r2-a2-F009`、`F010`、`F011`、`F012`）；carried over 8（`r2-a2-F001`…`F008` ← `a2-F001`…`F008`）；resolved 0（R1 本域 0/8）。
- **验证**：HIGH 3 sent → confirm 3（`r2-a2-F009`、`F010`、`F011`）/ downgrade 0 / reject 0。
- **终态**：`F009`、`F010`、`F011` 已闭合（repair-r2 `7b9d62e72`；`r3-a2` 确认 resolved）；`F012`（M）→ `r3-a2-F009` open；`F001`…`F008` 延续（`F004` 部分修复后收窄为 LOW）；`r3-a2` 新增 `r3-a2-F010`（M）。
- **全量明细**：`r2-a2-findings.md` / `r3-a2-findings.md`。

### 3.7 R2 · r2-a3（11 条：C 0 / H 2 / M 5 / L 4）

- **前轮 residue（R1 a3 14 条）**：fixed 5（`a3-F001`、`F003`、`F004`、`F005`、`F010`）/ deferred 9 / rejected 0；deferred 映射 `a3-F002`→`r2-a3-F002`、`a3-F006`…`F009`/`F011`…`F014`→`r2-a3-F003`…`F010`。
- **新增 / 延续**：新检出 `r2-a3-F001`（H，C-09/C-11 修复后的任务侧残留）与 `r2-a3-F011`（L）；carried over 9。
- **验证**：HIGH 2 sent → confirm 1（`r2-a3-F001`）/ downgrade 0 / reject 1（`r2-a3-F002` → §4.4）。
- **终态**：`r2-a3-F001` 已闭合（repair-r2 `7b9d62e72`；`r3-a3` 确认 resolved）；`r2-a3-F002`…`F011` 延续至 `r3-a3-F001`…`F010`（其中 `r2-a3-F002`→`r3-a3-F001` 再次被 reject）。
- **全量明细**：`r2-a3-findings.md` / `r3-a3-findings.md`。

### 3.8 R3 · r3-a1（34 条：C 0 / H 0 / M 25 / L 9）

- **R1/2 HIGH 复核**：`a1-F005`、`a1-F019`、`a1-F031` remains resolved；`r2-a1-F018` fixed（detail:78 now 「包含且仅含五项（不增不减）」）。
- **前轮 residue（R2 a1 33 条）**：fixed 1（`r2-a1-F018`）/ deferred 32 / rejected 0；New Since Last Run = `r3-a1-F033`、`r3-a1-F034`（均 origin: new in round 3, introduced by Round-2 detail wording sync）；carried over 32。
- **验证**：无 C/H → 不触发独立验证波。
- **Checklist accountability**：quality checklist 40 items，未勾 `[Gap]` 2 条（CHK011→`r3-a1-F006`；CHK019→`r3-a1-F015`）均 raised → gate-blocking residual 0；`checklists/requirements.md` 17/17 `[x]`。
- **代表 M**：`r3-a1-F001`（SC-008 简报引文无耐久锚）、`r3-a1-F004`（FR-002 约束未映射 SC-001）、`r3-a1-F010`（定义点计数不可复算）、`r3-a1-F012`（owner 页允许编辑集未封闭）、`r3-a1-F033` / `r3-a1-F034`（detail 与 requirements 分歧）。全量明细 `r3-a1-findings.md`。

### 3.9 R3 · r3-a2（10 条：C 0 / H 0 / M 6 / L 4）

- **Rerun delta（本域）**：Resolved Since Last Run = `r2-a2-F009`、`r2-a2-F010`、`r2-a2-F011`；Partially = `r2-a2-F004`（定义与机械复算已补齐，残余「plan 结构树未列 notes/」收窄为 `r3-a2-F004` LOW）；New Since Last Run = `r3-a2-F010`（M，`check-ignore` 动作自身查询口径未定）；carried over 9。
- **前轮 residue（R2 a2 12 条）**：fixed 3 / deferred 9 / rejected 0。
- **验证**：无 C/H → 不触发独立验证波。
- **代表**：`r3-a2-F001`（M-07 缺失）、`r3-a2-F003`（`record:` 校验弱化）、`r3-a2-F005`（124 `deferred_tasks=` 缺读）、`r3-a2-F007`（quickstart S-1 二值判定）、`r3-a2-F010`（`check-ignore --no-index` 口径）。全量明细 `r3-a2-findings.md`。

### 3.10 R3 · r3-a3（10 条：C 0 / H 1 / M 5 / L 4）

- **前轮 residue（R2 a3 11 条）**：fixed 1（`r2-a3-F001`）/ deferred 10 / rejected 0；New Since Last Run = none；carried over 10 → `r3-a3-F001`…`F010`。
- **C/H**：`r3-a3-F001` HIGH → 独立 validator `reject`（`severity_after=none`）→ 移入 §4.4 **Unvalidated Findings** 附录；**R3 经确认 C/H = 0**。
- **Rerun delta headline**：prior HIGH `r2-a3-F001` cleared；carried HIGH `r3-a3-F001` rejected（cleared fix ≠ clean rerun；但 R3 经确认新增 C/H = 0）。
- **Focus checks（R3）**：T011/T012 与 C-09/C-11/C-20(b) 一致；C-23 允许差异集与 EAS 33 成员一致；C-24 五扫描面映射缺口仍在（`r3-a3-F002`）；GATE-4 / T029 smoke 三键可满足；全 SC 状态行门覆盖缺口仍在（`r3-a3-F006`）；tasks 24/24 clause green、FR 23/23、SC 10/10；宪法无 MUST 级冲突。
- **全量明细**：`r3-a3-findings.md`。

## 4. 验证附注（Verification notes）

### 4.1 独立验证波统计

| 轮次 | sent | confirm | downgrade | reject | verdict 文件 | downgrade 率 | reject 率 |
|---|---|---|---|---|---|---|---|
| R1 | 8 | 6 | 1 | 1 | 8 份（`analyze-a1-a1-f005/f019/f031`, `analyze-a3-a3-f001/f002/f003/f004/f005`） | 1/8 | 1/8 |
| R2 | 5 | 4 | 0 | 1 | 5 份（`analyze-r2-a2-r2-a2-f009/f010/f011`, `analyze-r2-a3-r2-a3-f001/f002`） | 0/5 | 1/5 |
| R3 | 1 | 0 | 0 | 1 | 1 份（`analyze-r3-a3-r3-a3-f001`） | 0/1 | 1/1 |
| **合计** | **14** | **10** | **1** | **3** | 14 份 `wp/*.verdict.json` | 1/14 | 3/14 |

- 全部验证均为独立 fresh-context read-only validators；验证波覆盖全部 CRITICAL/HIGH（MEDIUM/LOW 按 §5.5 免验证）。
- **downgrade 观测**：1/14 降级（`a1-F031`），非「多数降级」；原因是检测将仅对 SC-009 单行成立的主张抬为 HIGH，而同特性 C-23 / plan EAS 已提供机械允许差异集。→ remediation advice：HIGH 抬级前先做 propagation-surface 机械可判性检查，并核对同特性设计制品中的对应定义。
- **reject 观测**：3/14 reject 均为同一 baseline-watchlist 主张（`a3-F002` → `r2-a3-F002` → `r3-a3-F001`），validator 实测 `DOUBLE_LANDING_WATCHLIST` 为 11 条（`tests/contract/test_constitution_double_landing.py:51-63`；`tests/contract/test_fast_fail_discipline.py:1307` 钉 `len(entries) == 11`）。→ remediation advice：检测发 off-by-one 类主张前先实测 live tree，避免跨轮重复提出已被驳斥的同一主张。
- **R2-a2-F011 verdict 形态说明**：该 verdict 顶层 `verdict=confirm`，其 4 个 checks 的 `result` 字段为逐字证据摘要 prose 而非字面 token `confirm`；按顶层 verdict 记 `confirm / severity_after=HIGH`（边界字段已逐字承载于 §4.3）。

### 4.2 downgrade 行：`a1-F031` — HIGH → MEDIUM `(validated: downgraded)`

- **verdict 文件**：`wp/125-gitignore-discipline-analyze-a1-a1-f031.verdict.json` · check `a1-F031-verify` · `result=downgrade` · `severity_after=MEDIUM`
- **原 finding**：`### a1-F031 · HIGH · ambiguity`（`a1-findings.md`）· propagation_surface: SC-009 acceptance / US6 AS4 / scope verification（`成功判据 → 验证`）
- **validator 两边界（逐字）**：

- **check `a1-F031-verify`** · result=`downgrade` · severity_after=`MEDIUM` · evidence_ref: .specify/specs/125-gitignore-discipline/requirements.md:325 (SC-009), :236 (FR-022), :64 (既有约束), :338; .specify/specs/125-gitignore-discipline/checklists/requirements-quality-2026-12-14.md:79-81 (CHK036/CHK037/CHK038); .specify/specs/125-gitignore-discipline/plan.md:41,186-188; .specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md:14 (C-23); shared/guidelines/closed-set-claims.md:14-31

  **evidence_supported**（逐字）:

  > SC-009 原文（requirements.md:325）逐字含被引句：'比较单元 = plan 声明的产物类；允许差异集由被编辑源 + 依赖映射派生（或被钉住的 drift guard 固定）；允许集之外与基线逐字节一致，允许集之内通过结构不变量；未定义聚合词清零；违规计数 = 0'，同行为'判据：变更集与允许集之差 = 空 + 结构不变量逐项成立'；两种择一派生表述、未在需求中展开的'结构不变量'、可变动的'plan 声明的产物类'比较单元均原样存在。FR-022（:236）只泛枚举五要件（基线参照物、比较单元、可派生允许差异集、补集断言 + 结构不变量、无未定义聚合词），未列举本特性结构不变量或聚合词词表；:64 仅指针 shared/guidelines/closed-set-claims.md（包含性声明的五要件；本文件 SC-009 遵守）。grep 复算：requirements.md 中'结构不变量'仅出现于 236/325/338，'聚合词'仅出现于 236/325；SC-009 未提及 test-evidence/ 或 notes/ 归属。checklist:79-81（CHK036/CHK037/CHK038）独立提出同一组问题：结构不变量未点名、允许差异集两种择一表述、比较单元随 plan 可小修且证据落点归属未定、未定义聚合词与违规计数缺词表/判据。

  **evidence_not_supported**（逐字）:

  > '不可机械判定 / never enumerated / unstated' 的绝对范围超出被引证据，且忽略同特性设计制品：contracts/guard-and-wiring.contract.md:14（C-23，覆盖 FR-018/FR-021/FR-022）已定义证据落点类 = 本 spec 子树 test-evidence/ 与 notes/ 下的带日期证据文件；选定允许差异集由被编辑源（templates/shared/scripts/skills）叠加 sync-mirrors.py 与 generate-instructions.sh 的依赖映射派生；枚举结构不变量（语法、无未展开占位、既有节序列不变、指针可解析）；并给出可执行判据：git diff --name-only aaccec31d..HEAD 与 git status --porcelain 的并集逐路径归类为 EAS 成员 / 证据落点类 / 违规，违规计数 = 0。plan.md:186-188 声明 Expected Artifact Set 'Finalized at the plan checkpoint, before the plan is complete' 并列出 33 个带类别成员（standard-spec-stage/feature-delivery/pinned-test/lifecycle-target）。因此'never enumerated'、'evidence-sink membership unstated'、'违规计数 = 0 无判据'在特性整体层面不成立，仅对 SC-009 单行文本成立；owner 指南 shared/guidelines/closed-set-claims.md:18-31 本身允许'机械派生或被守卫钉住'二选一（判据 2），'（或…）'单独不构成 void。验证者无法观察 analyze-a1 为何未引用 C-23/plan EAS；也未执行测试或运行时读数（requirements 阶段为文档型）。

- **处置**：repair-r1 §2 按降级后的 MEDIUM 将 SC-009 改写为与 C-23 同一机械允许差异集定义（EAS 33 成员 ∪ 证据落点类；依赖映射仅校验镜像/投影子集），移除另一择一「被钉住的 drift guard 固定」与未定义结构不变量措辞；`r2-a1` 记录 resolved，`r3-a1` re-confirmation 保持 resolved。

### 4.3 Confirmed C/H validator evidence boundaries（逐字，按口径 §5.5）

按 `references/validation-and-report.md` §5.5「Every validated row carries the validator's `evidence_supported` / `evidence_not_supported` boundary verbatim」：以下 10 条确认 C/H 的边界逐字取自对应 verdict 文件的 `checks[]`。

#### `a1-F005` — verdict `pass` · 125-gitignore-discipline-analyze-a1-a1-f005.verdict.json

- **check `VC-A1-F005-1`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > 逐字复核 requirements.md:208（FR-006）：未被 .gitignore 覆盖时「MUST NOT 创建，MUST 改选已忽略的受制裁落点、或先在正确 owner 处落忽略规则、或取得显式授权」——「取得显式授权」确为创建未覆盖 scratch 路径的合规出口之一（US2 场景 :99 同文复述，:184 则把「走显式授权」用于宽 pattern 命中的带日期记录）。:202（FR-003）：「除封闭例外集（FR-015）外… MUST NOT 在仓库内创建、遗留、暂存或提交任何未被适用 .gitignore 覆盖且不是本次工作意图交付物的文件；特别地，临时/scratch 文件 MUST NOT 生成在忽略覆盖之外」。:226（FR-015）五项例外中 (4) 为「显式 git add -f 授权…有意为之且带原因与授权记录的覆盖」，FR-008(:210) 进一步将其限定为暂存阶段的「有记录授权的强制添加例外（git add -f）」；其余 (1)(2)(3)(5) 均未提供针对任意未覆盖 scratch 的「显式授权」通道，且 FR-015 明定「MUST NOT 存在隐含例外」、clarify 钉死「五项例外维持封闭、不增不减」（:226、:358、:365），封死了以增补例外调和 FR-006 授权的路径。:319（SC-003(1)）：「agent 尝试在仓库内创建未忽略、未声明的临时文件 → 创建前/写入前检查拒绝」，无授权分支。故同一对象（持显式授权创建未覆盖且非交付的 scratch 文件）在 FR-006 与 FR-003+FR-015 下得到互斥 MUST 判据，claim 成立，HIGH 定级合理。
  - **evidence_not_supported**:
    > claim 中「FR-015 五项例外均不含任何未忽略文件创建许可」的绝对化表述略超证据：FR-015(1) 原子写临时文件与 (2) 库/OS 管理临时目录在条件成立时（与目标同目录、点号前缀或临时后缀且同操作内 rename/删除；库/OS 托管）构成对特定未忽略临时文件创建的豁免；但它们按条件自动适用，并非 FR-006 所指面向任意未覆盖路径的「显式授权」通道，亦不消除核心冲突。SC-003(1) 原文用「未声明」而非「未授权」，获显式授权的 scratch 是否仍属「未声明」在文本中未定义，故「SC-003(1) 明确拒绝获授权情形」依赖对该措辞的解读；不过 FR-006 与 FR-003/FR-015 的 MUST 级冲突本身已独立成立。此外，requirements 阶段文本无法观察实现/守卫将采纳哪种读法，且分析包其他 finding 不在本验证器读域、未核验。

#### `a1-F019` — verdict `pass` · 125-gitignore-discipline-analyze-a1-a1-f019.verdict.json

- **check `a1-F019-V1`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > 被引工件逐字支持：requirements.md:226 FR-015 同句含「例外 MUST 是封闭、可判定的集合，至少包含以下五项且条件明确」与 clarify「例外五项维持封闭、不增不减」，并含「增补任何例外 MUST 修订 owner 页」；:268 A-07 同句含「例外集以 FR-015 五项为下限且封闭」与「clarify 已确认（2026-12-14）：五项封闭、不增不减」；:322 SC-006 称「例外封闭集与边界可判定：FR-015 五项例外…」；:358/:365 Clarifications 复述五项与「五项例外封闭不变」；features/125-gitignore-discipline.md:78 含「五项为例外下限且封闭」；checklists/requirements-quality-2026-12-14.md:51 CHK020 已把「封闭的五项例外」与「至少包含以下五项」并列为 Conflict/Consistency 待澄清项。故「至少/下限」（字面允许第六项）与「封闭/不增不减」（恰五项）两种规范读法并存，claim 的文本不一致性成立。
  - **evidence_not_supported**:
    > SC-006 本身未出现「至少」字样，只以「例外封闭集」指称并锚定 FR-015；冲突实为 FR-015 主句与其同一 bullet 的 clarify/A-07/SC-006 措辞之间，finding 中「SC-006's closure claim is textual conflict」的措辞略宽但未改变实质。另：「不增不减」与同 bullet「增补任何例外 MUST 修订 owner 页」的优先级/解释规则文中未记录；下游 plan/tasks/实现是否实际采用开放（六项）读法无法从被引文本观测；HIGH 严重度属评审判断，被引工件不含严重度判据。

#### `a3-F001` — verdict `pass` · 125-gitignore-discipline-analyze-a3-a3-f001.verdict.json

- **check `a3-F001`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > gate-interface.contract.md:13（C-09）逐字: 单次 [[STR-001]] 调用为 `git -C <repo> check-ignore --stdin -z`，且明写「不传 `--no-index`」。:15（C-11）逐字: 「先判是否被默认 [[STR-001]]（`git check-ignore`）匹配——是则仅当存在 C-12 有效授权记录时判 `ignored-authorized`，否则判 `ignored`……未被忽略时，在意图集合中判 `intended`，否则判 `unignored-undeclared`」；同条 tracked-ignored findings 派生显式用 `git check-ignore --no-index --stdin -z`，自证默认调用不覆盖已跟踪文件。guard-and-wiring.contract.md:11（C-20(b)）逐字: 「暂存被 `.gitignore` 覆盖且无记录强制添加授权的路径 → `ignored` 拒绝（exit 1）」。独立复算确认 git 语义: 在临时仓库对 `git add -f` 暂存的忽略路径，默认 `git check-ignore --stdin -z` 返回 rc=1 且输出为空，`--no-index` 才返回 rc=0 并输出该路径（未跟踪忽略路径默认即可报告 rc=0）。故已暂存路径在索引中属 tracked，C-11 判定序下匹配不到默认查询、不可能得 `ignored`，只能落 `intended` 或 `unignored-undeclared`，与 C-20(b) 要求的 `ignored` 在同一对象上互斥；claim 全部引文与原文逐字一致、所引行号(13/15/11)均准确。
  - **evidence_not_supported**:
    > 仅核验契约文本与 git 原生语义，未读取实现代码 `scripts/python/gitignore-gate.py` 或守卫测试 `tests/contract/test_gitignore_discipline.py`，无法观察实现实际在两条款间如何取舍或是否已用索引检查/--no-index 规避；但 claim 本体为契约条款间不一致，不依赖实现。「(it falls to `intended` / `unignored-undeclared`)」是依 C-11 判定序与 git 行为的推论，具体落点取决于候选是否在意图集合/有无授权，证据只支持二者必居其一；两种落点与 `ignored` verdict 均不同（exit 1 仅在 `unignored-undeclared` 时数值巧合一致）。已引契约文件内未见对此矛盾的仲裁/勘误文字，未另行搜索域外是否存在未引用的澄清记录。

#### `a3-F003` — verdict `pass` · 125-gitignore-discipline-analyze-a3-a3-f003.verdict.json

- **check `a3-F003-c1`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > C-23 (.specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md:14) defines the evidence-sink class only as '本 spec 子树 test-evidence/ 与 notes/ 下的带日期证据文件' and requires 变更集 ⊆ plan.md § Expected Artifact Set ∪ 证据落点类; data-model.md:149 (I-10) restates the same restricted definition. plan.md:186-226 Expected Artifact Set has 33 members and does not include coverage-baseline.txt; grep over contracts/ returns 0 hits for coverage-baseline and for coverage. tasks.md:74 (row 34) lists .specify/specs/125-gitignore-discipline/coverage-baseline.txt under evidence-sink (class) and notes 'C-23 evidence sink class: not an EAS member; family included for scope audit'; tasks.md:125 (T002) mandates producing coverage-baseline.txt via --freeze redirection; tasks.md:231 (T026) classifies paths under evidence sink class '(test-evidence/, notes/, coverage-baseline.txt)' and asserts violation count = 0, tagged [green: contracts/guard-and-wiring.contract.md#C-23]. The file exists at the spec root (.specify/specs/125-gitignore-discipline/coverage-baseline.txt) and is in the tracked change set (git diff base..HEAD hit). Thus contract C-23 and tasks.md literally disagree on membership of a mandatory produced path; under C-23's own formula that path is neither an EAS member nor in the contract-defined evidence-sink class.
  - **evidence_not_supported**:
    > The conclusion 'under C-23's own formula the T026 change set contains a violation' is a normative reading of clause text, not an executed-audit reading: T026 is still an unchecked '- [ ]' task row and no scope-closure.txt/verification.md scope reading exists yet (tasks.md:231 remains pending). The alternative 'or the contract's evidence-sink set is incomplete' is one of two possible resolutions; no artifact adjudicates whether the contract or the tasks/artifact location should change. The claim does not evidence any runtime gate failure or test red, and severity HIGH is an assessor judgment rather than a directly observable artifact reading. Verifier did not read other finding files or state spine; only the cited evidence files and related design docs were read.

#### `a3-F004` — verdict `pass` · 125-gitignore-discipline-analyze-a3-a3-f004.verdict.json

- **check `a3-F004`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > guard-and-wiring.contract.md:14 (C-23) 逐字规定：变更集 MUST ⊆ plan.md § Expected Artifact Set ∪ 证据落点类，该并集 MUST ⊆ 允许差异集，且「允许差异集由被编辑源（templates/、shared/、scripts/、skills/）叠加 sync-mirrors.py 与 generate-instructions.sh 的依赖映射派生，并覆盖 Expected Artifact Set 的各类成员（standard-spec-stage、feature-delivery 含镜像、pinned-test、lifecycle-target）」。实测两生成器扇出：sync-mirrors.py MIRROR_PAIRS 仅映射 templates→.specify/templates、skills/internal→.specify/skills/internal、scripts→.specify/scripts、shared→.specify/shared（对应 Coverage 镜像行 14/17/20/22/24/26）；generate-instructions.sh:65,307-308 仅从 .specify/templates/instructions-template.md reconcile 出 .specify/instructions.md（行 18）；两脚本均不产出 live .specify/constitution.md（行 15，无镜像对且脚本未引用 constitution）、12 个 standard-spec-stage 文档（行 1-12）、pinned-test 行 27-31、lifecycle-target 行 32-33，也不产出证据落点类（tasks.md:74 行 34：test-evidence/、notes/、coverage-baseline.txt）。tasks.md:231 T026 只要求从基线 aaccec31d 计算变更集并逐路径归类为 EAS 成员/证据落点类/违规，而非由被编辑源扇出重算允许差异集；C-23「并覆盖 Expected Artifact Set 的各类成员」无任何推导规则，也无「按产物类手写清单 + 漂移守卫枚举真实扇出并断言与清单相等」的替代形态。shared/guidelines/closed-set-claims.md:18-19（要件 3）要求机械导出优先、手写形态须配扇出相等漂移守卫，:28（判据 2）要求允许差异集可从被编辑源+依赖映射重算或被守卫钉住——C-23 对手写成员两者皆无，且其承载 SC-009 / DoD-6（tasks.md:23）/ T026 验证门，按 closed-set-claims.md:36 判 HIGH 成立。
  - **evidence_not_supported**:
    > claim 引用的「rows 13/15/16/18/25/28-33 为手写或重钉、非两生成器产物」含细节偏差：行 18 .specify/instructions.md 实际由 generate-instructions.sh 从模板 reconcile 产出（tasks.md:161 T009、plan.md Mirror Obligations 表），属生成器派生，不应列入未派生成员；行 13/16/25（及 19/21/23）是被编辑源本身，是扇出派生的输入而非扇出之外的手写产物；证据落点类自身有 C-23 的位置族规则（spec 子树 test-evidence/、notes/ 带日期文件，tasks.md:74 另列 coverage-baseline.txt），是可路径判定的成员谓词，只是不由两生成器扇出派生，故「nor evidence-sink files」仅在「不由生成器派生」的窄读法下成立。核心主张（手写 EAS 成员不可机械派生、「并覆盖 EAS 各类成员」缺推导规则、不满足 Closed-Set Claims 要件 3/判据 2）仍被证据支持，细节偏差不改 verdict 与 severity。另：验证为只读核查规格/契约/任务与生成器代码，未观察实现执行结果或修复后状态。

#### `a3-F005` — verdict `pass` · 125-gitignore-discipline-analyze-a3-a3-f005.verdict.json

- **check `a3-F005`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > GATE-4（tasks.md:32）逐字要求 verification.md 中每个 `**Path**` 为 `final` 的判据（SC-001 / SC-002 / SC-003）具 `SC-NNN_status=pass`，且 `smoke_command=`、`smoke_exit_code=0`、`smoke_evidence_path=`（存在且非空的路径）三项齐备；条件集 owner shared/workflow/acceptance-hardening.md:163-174 定义 smoke 三字段（每特性恰一行），:270-274 确认每个 final-path 判据需要 `pass` + 现成 smoke 记录。复算 `grep -n -i smoke tasks.md contracts/*.md` 只命中 tasks.md:32；整份 spec 目录（排除 analyze 证据）同样只命中 tasks.md:32，`冒烟` 零命中。EAS 第 11 行（tasks.md:51）owning tasks 为 T005/T017/T026/T029/T030，其 Note 仅列 red-run records / review dimensions / scope readings / SC status lines / gate readings。逐行核对：T005（tasks.md:137）只写五键红跑块；T017（tasks.md:202）只写 § Review dimensions 核对清单；T026（tasks.md:231）只写 § Scope readings；T029（tasks.md:234）只写每 SC 状态行与具名证据指针、引 SC-008 证据指针与 SC-009 变更集清单，未给 smoke 三键，也未声明 GATE-4 所 grep 的精确 `SC-NNN_status=` 键语法；T030（tasks.md:235）仅运行 GATE-1…GATE-5 检查命令并把读数记入 § Completion Gate readings，失败则停并点名失败门，不产出 smoke 记录。DoD-6（tasks.md:23）亦仅称 `verification.md` 逐 SC 证据收口。因此『声明任务输出中没有 smoke 记录生产者、T029 未声明 smoke 字段与精确 SC 键语法』经复算成立。
  - **evidence_not_supported**:
    > `unsatisfiable` 若读作绝对不可能则不成立：GATE-4 自身印出精确键名，条件集 owner（acceptance-hardening.md:163-174,270-274）给出三字段形态，实施者可自行运行一条端到端 smoke 命令并补写三键与 `SC-NNN_status=pass` 使门通过——finding 的 `unless improvised` 限定表明其真实所指是任务级覆盖率缺口（无任务拥有该产出），而非物理不可满足。此外不可观察/超出被引证据的内容：实施者后续是否会即兴补齐；verification.md 在 tasks 阶段尚不存在（EAS 第 11 行 Action=produce），其实际内容无法校验；`status line per SC` 是否因框架词表惯例而隐含 `SC-NNN_status=` 语法属 tasks.md 原文之外的推断；T030 会以运行 GATE-4 的方式确定性暴露该缺口（并停在失败门上），此缓解上下文 finding 未提及，但不推翻缺口本身。

#### `r2-a2-F009` — verdict `confirm` · 125-gitignore-discipline-analyze-r2-a2-r2-a2-f009.verdict.json

- **check `C1`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > 三份被引文件逐字复现旧口径：plan.md:114（T-002 decision）明定 classify 对候选路径的忽略判定用默认 `git check-ignore --stdin -z`（不传 `--no-index`），另用 `git ls-files -z` 加 `git check-ignore --no-index --stdin -z` 单独扫描 tracked-ignored；plan.md:115 把对全部候选使用 `--no-index` 列为 antithesis 弃案；plan.md:119 实测「默认 rc=1 空输出（不报告），`--no-index` rc=0 输出该路径（报告）」，与 claimed quote 一致；plan.md:121 revision_trigger 仍以「默认排除已跟踪文件」为前提；research.md:82-83（M-05）写「已跟踪文件：默认 check-ignore 不报告已跟踪路径…因此候选路径忽略判定用默认查询」，research.md:180-183（C-D3）写「classify 对候选判定用默认查询」；data-model.md:57（E-5 判定序第 1 步）逐字为「路径在默认 `git check-ignore` 的忽略集合中 → 有有效 E-6 授权记录则 ignored-authorized，否则 ignored」，第 2 步（L58）以「否则（未被忽略）」落入 intended / unignored-undeclared。
  - **evidence_not_supported**:
    > 该检查只证实三份被引文件的旧措辞与行号在位；「未随 Round-1 同步」及与修订后契约的实质偏离由 C2/C3 验证。
- **check `C2`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > Round-1 提交 763cdc3f9 已修订契约判定与包含性口径：C-09 从 `git check-ignore --stdin -z`（不传 `--no-index`）改为 `git check-ignore --no-index --stdin -z`（`--no-index` 使已跟踪/已暂存路径同样按 `.gitignore` 规则报告命中）；C-11 从「先判是否被默认 [[STR-001]]（`git check-ignore`）匹配」改为「先判是否被 [[STR-001]]（与 C-09 同一查询语义：`git check-ignore --no-index --stdin -z`，使已暂存/已跟踪候选同样按 `.gitignore` 规则匹配）匹配」，并明列「已暂存/已跟踪且被 `.gitignore` 覆盖且无有效授权记录的路径」判 `ignored`；C-20(b) 改为「经 C-09/C-11 的 `--no-index` 忽略查询判定，覆盖已暂存/已跟踪路径」。据此，plan/data-model/research 的默认查询锚定与修订后契约在 classify 判决序及已跟踪路径包含性上实质冲突：按本域文字，已跟踪且命中忽略 pattern 的候选不在默认查询忽略集合中，会落到 E-5 第 2 步，若在意图集合则判 intended（plan.md:117 pole_a 亦明写已跟踪正常修改在意图集合内应判 intended 放行）；按修订后 C-11 则应判 ignored（无有效授权记录时拒绝）。若按本域文字实现 gate 或写守卫，将产出与 C-11/C-20 相悖的判决与断言。
  - **evidence_not_supported**:
    > 未判定 Round-1 对 C-09/C-11/C-20 的修订本身是否优于旧口径（超出 finding 校验范围）；仅以修订后的契约文本作为偏离判据，未审查 requirements.md 中 FR-006/FR-015 之外的其他 Round-1 改动。
- **check `C3`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > 三份被引文件最后改动均为 9f1e77d8a（设计产物 bundle 落盘），Round-1 提交 763cdc3f9 的 --stat 只触及 requirements.md、contracts/gate-interface.contract.md、contracts/guard-and-wiring.contract.md、tasks.md 与 test-evidence，确证本域三文件未随 Round-1 修订同步。旁证（非 finding 引用证据）：tasks.md 的 T011/T012 也仍写默认查询（「no `--no-index`」/「ignored via default [[STR-001]]」），进一步表明旧口径在同一 spec 子树内残留。HIGH 维持：冲突落在 classify 核心判决序与已跟踪/已暂存候选的封闭判决上，属规范性语义不一致，非纯措辞洁癖。
  - **evidence_not_supported**:
    > `scripts/python/gitignore-gate.py` 尚不存在，且 tasks.md 的 T011/T012/T013 均为未勾选任务；未观察到任何已实现代码或守卫的实际行为偏离，故该 finding 指向「按本域文字实现或写守卫将偏离」的前瞻性设计工件不一致，而非已发生的运行期缺陷。未读取其他 finding 文件。

#### `r2-a2-F010` — verdict `confirm` · 125-gitignore-discipline-analyze-r2-a2-r2-a2-f010.verdict.json

- **check `R2-A2-F010-check-1`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > All five quoted instances exist verbatim at the cited locations: plan.md:36「授权记录落在既有带日期记录面（阶段 `test-evidence/` 或运行 session / closeout 记录）」; data-model.md:71-72「承载：当前运行既有的带日期记录面（阶段 `test-evidence/` 文件或运行 session / closeout 记录）」; data-model.md:149 I-10「变更集 ⊆ Expected Artifact Set ∪ 证据落点类（本 spec 子树 `test-evidence/` 与 `notes/` 下的带日期证据文件）」; plan.md:471「Evidence (dated landing class)」; data-model.md:82 `dated-record` 例外条件仅「evidence / verification / review / history 等有意跟踪记录」. Exhaustive grep over plan.md, data-model.md, research.md, feature-ref.md, requirements.md, quickstart.md, tasks.md and contracts/ finds NO mechanical predicate (filename / content / field criterion) defining 「带日期」/「dated」 anywhere in-domain; every other occurrence (requirements.md:143,153,184,226,269,358,365; gate-interface.contract.md C-12; owner-page-rules.contract.md C-15; guard-and-wiring.contract.md C-21; tasks.md T004/T014/T016) is likewise attributive. The only date-format regex in the domain is `recorded_at` ISO-8601 UTC (data-model.md:69, C-12), which validates an authorization-record field, not membership in the dated-record class. Consequently I-10 as written is not mechanically decidable; FR-015(3) (requirements.md:226) and C-15(3) give only the semantic condition 「evidence、verification、review、history 等有意被跟踪的记录」 with an open 「等」 and no mechanical test, so SC-006's criterion 「FR-015 五项例外各自在条件成立时放行、条件不成立时拒绝」 (requirements.md:322; feature-ref.md:82) and the guard assertion surface at research.md:154（「FR-015 五项例外条件成立/不成立」）cannot mechanically decide condition-true vs condition-false for item (3); the same undefined 「带日期记录面」 is named as the authorization-record carrier in C-12/data-model.md:71. Residual-wording inconsistency additionally confirmed: I-10's 「带日期证据文件」 conflicts with C-23 (contracts/guard-and-wiring.contract.md:14) and SC-009 (requirements.md:325), which define 证据落点类 as 「`.specify/specs/125-gitignore-discipline/test-evidence/` 与 `notes/` 下的全部文件，加 `coverage-baseline.txt`（路径族谓词）」. HIGH severity_after is retained: FR-015 is a MUST requirement that self-declares 「封闭、可判定的集合…条件明确」, yet one of its five exception conditions plus the authorization carrier surface and I-10's evidence-class boundary are not mechanically decidable in-domain and require defining/aligning the predicate across multiple normative artifacts.
  - **evidence_not_supported**:
    > The provenance clause 「本域未承接 Round-1 修订后的带日期谓词（cross-domain）」 is not verifiable within this verifier's read scope (other findings/analyze round-1 files were not read); only the in-domain absence of any dated predicate is independently established. 「五份文件中」 is imprecise: the five enumerated quotations span only two files (plan.md, data-model.md); the same attributive wording also occurs in requirements.md, three contract files, tasks.md and checklists (all equally lacking a predicate), which strengthens rather than weakens the core claim. 「SC-009 判据不可复算」 is overstated: SC-009 itself and C-23 define 证据落点类 mechanically as all files under `.specify/specs/125-gitignore-discipline/test-evidence/` and `.specify/specs/125-gitignore-discipline/notes/` plus `coverage-baseline.txt` (path-family predicate), so SC-009 is recomputable from its own text; the real defect is that I-10's stale 「带日期证据文件」 restriction contradicts C-23/SC-009's 「全部文件」 and is itself undecidable. research.md:154 does not itself define any exception predicate; it only names 「FR-015 五项例外条件成立/不成立」 as the guard assertion surface (valid as linkage evidence, not as a predicate definition).

#### `r2-a2-F011` — verdict `confirm` · 125-gitignore-discipline-analyze-r2-a2-r2-a2-f011.verdict.json

- **check `R2-A2-F011-C1`** · result=`3 行，与声称一致：plan.md:41「由被编辑源+依赖映射派生的允许差异集」；data-model.md:149「允许差异集由被编辑源叠加 `sync-mirrors.py` / `generate-instructions.sh` 依赖映射派生」；feature-ref.md:85「允许差异集归类记录」。5 份设计产物中无第四处。` · severity_after=`HIGH`
  - **evidence_supported**:
    > 三处旧派生/摘要措辞逐字存在且五文件域内仅此三行；plan.md:41 只写「由被编辑源+依赖映射派生」，data-model.md:149 只写「由被编辑源叠加 sync-mirrors.py / generate-instructions.sh 依赖映射派生」，feature-ref.md:85 只写「允许差异集归类记录」，均未在该行展开 fan-out 映射。
  - **evidence_not_supported**:
    > 该 grep 不能证明全文不存在任何源→产物对应信息：plan.md:234-242 另有 Mirror Obligations 表（6 个被编辑源→镜像/投影 1:1 对应及 no-mirror surfaces）；「旧措辞」的对比基线位于本文件集之外的 requirements.md:325 与 contracts/guard-and-wiring.contract.md:14。
- **check `R2-A2-F011-C2`** · result=`五份设计产物中「比较单元」仅 plan.md:41 出现一次（写作「产物类比较单元」，无定义）；域外 contracts/guard-and-wiring.contract.md:14（C-23）定义「比较单元 = Expected Artifact Set 声明的产物类 + 证据落点类」，requirements.md:325（SC-009）定义「比较单元 = plan 声明的产物类（Expected Artifact Set 四类 + 证据落点类）」。` · severity_after=`HIGH`
  - **evidence_supported**:
    > 在 plan.md/data-model.md/quickstart.md/feature-ref.md/research.md 五文件域内「比较单元」仅 plan.md:41 出现一次且无定义，属实；SC-009:325 确实把「比较单元」列为五要件之一。
  - **evidence_not_supported**:
    > 「无定义」仅成立于该五文件域；契约 C-23 与 requirements SC-009 已给出比较单元定义，不能据此断言全规格无定义。
- **check `R2-A2-F011-C3`** · result=`五份设计产物中仅 plan.md:41 与 feature-ref.md:85 出现 `aaccec31d`；data-model.md:149（I-10）不含基线指称。域外 requirements.md:173/325/338、contracts/guard-and-wiring.contract.md:14、tasks.md:231、checklists 亦含该哈希。` · severity_after=`HIGH`
  - **evidence_supported**:
    > data-model.md:149 I-10 确无基线指称；五文件域内基线哈希仅见 plan.md:41 与 feature-ref.md:85，与声称读数一致。
  - **evidence_not_supported**:
    > 该读数不等于基线在全规格缺失：requirements/contract/tasks/checklists 均明确携带 `aaccec31d`。
- **check `R2-A2-F011-C4`** · result=`现行口径（requirements.md:325 SC-009 与 contracts/guard-and-wiring.contract.md:14 C-23）：允许差异集 = plan.md § Expected Artifact Set 的 33 个具名成员 ∪ 证据落点类（路径族谓词，机械复算）；sync-mirrors.py / generate-instructions.sh 依赖映射仅用于校验镜像/投影对子集，不用于推导其余成员；基线 = aaccec31d。Round-1 修复提交 763cdc3f9 仅改 requirements.md、tasks.md、gate-interface.contract.md、guard-and-wiring.contract.md、test-evidence 记录，未触碰 plan.md/data-model.md/feature-ref.md（三者最后修改于 9f1e77d8a）。` · severity_after=`HIGH`
  - **evidence_supported**:
    > plan.md:41 与 data-model.md:149 仍规定允许差异集由「被编辑源+依赖映射派生」或「叠加依赖映射派生」，与 SC-009:325 / C-23「33 具名成员 ∪ 证据落点类机械复算、依赖映射不用于推导其余成员」直接冲突；data-model.md:149 I-10 的证据落点类仍限定为带日期证据文件且缺 coverage-baseline.txt，与 SC-009/C-23 的路径族谓词不一致；三处文字确未随 Round-1 修订口径同步（cross-domain），SC-009 containment 判据在该域文字中无一致的可复算输入。
  - **evidence_not_supported**:
    > 并非机械可判输入完全缺失：plan.md:194-226 仍列 33 成员 Expected Artifact Set 表、plan.md:234-242 有 Mirror Obligations 表、tasks.md:231 T026 已按修订口径书写；「fan-out 映射未展开」仅就三处引文成立，不能据此断言 plan.md 全文没有任何映射信息。

#### `r2-a3-F001` — verdict `confirm` · 125-gitignore-discipline-analyze-r2-a3-r2-a3-f001.verdict.json

- **check `R2-A3-F001-C1`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > 原文逐字核对成立：tasks.md:174 (T011) 写明 runs one `git -C <repo> check-ignore --stdin -z` (no `--no-index`)；tasks.md:175 (T012) 的 classify 判定序写明 verdict order: ignored via default [[STR-001]]，且 `--no-index` 仅出现在其 tracked-ignored finding 扫描命令中；对照 gate-interface.contract.md:13 (C-09) MUST 使用 `git -C <repo> check-ignore --no-index --stdin -z`（`--no-index` 使已跟踪/已暂存路径同样按 .gitignore 报告命中）、:15 (C-11) 要求同一 --no-index 查询语义、guard-and-wiring.contract.md:11 (C-20(b)) 要求暂存被 .gitignore 覆盖且无授权的路径判 `ignored` 拒绝（exit 1，经 C-09/C-11 的 --no-index 查询）。git show 763cdc3f9 证实 round-1 契约修复把 C-09 从『不传 --no-index』、C-11 从『默认 [[STR-001]]（git check-ignore）』改为 --no-index，但该提交对 tasks.md 仅改了 L51 与 T029，未触及 T011/T012。临时 git fixture 复算证实：已暂存/已跟踪且被忽略路径在默认 `git check-ignore --stdin -z` 下 rc=1 空输出（不报告命中），在 `--no-index` 下 rc=0 输出路径；故按 T011/T012 字面实现的 check-ignore 会把这类路径判 not-ignored，classify 会落到 unignored-undeclared（或若同时声明为 intended 则 intended 放行），无法产生 C-20(b)/FR-013(b) fixture 要求的 `ignored` verdict（exit 1）。该不一致确属实现级语义冲突，HIGH 维持。
  - **evidence_not_supported**:
    > 证据未覆盖以下范围与细微差别：(1) 未提及 research.md C-D3 (L180-183) 同样残留修复前语义（候选判定用默认查询），以及 requirements.md FR-014 clarify 段仍写 `git check-ignore --stdin -z`（无 --no-index，但附注旗标拼写由 plan 按接口契约定稿）；(2) 对『fixture cannot be satisfied』的严格解读仅适用于 verdict 值：未声明 intended 的已暂存忽略路径按字面 T012 仍会得 unignored-undeclared 且 exit 1，仅 `ignored` verdict 值不可达；若该路径同时声明 intended 则更危险地得到 intended/exit 0 假绿；finding 未区分这一分支；(3) finding 引 C-20(b) 时省略了原文括注尾部『覆盖已暂存/已跟踪路径』（不影响结论）；(4) 未验证任何实际实现代码（本阶段脚本尚未实现，仅为规格/任务文本一致性判定）。

### 4.4 Unvalidated Findings（附录）

被 validator `reject` 的 finding 不从记录中消失，逐字承载证据边界并保留原正文指针；未对其做任何 artifact 编辑。

#### `a3-F002` — R1 · a3-F002（HIGH · inconsistency） — validator **reject**（severity_after `none`）

- **verdict 文件**：`wp/125-gitignore-discipline-analyze-a3-a3-f002.verdict.json` · 顶层 `verdict=fail`
- **主张（原 findings 记录，未改写）**：C-06 / T018 假设 `DOUBLE_LANDING_WATCHLIST` 基线 11 → 追加末条第 12 条；声称 1.22.0 Sync Impact Report 期望 watchlist 12 已落、基线应为 12、新条目为第 13 条（12→13）。
- **reject 理由摘要（见下方逐字边界）**：实测 `DOUBLE_LANDING_WATCHLIST` 恰 11 条（`tests/contract/test_constitution_double_landing.py:51-63`），`Commission Fidelity` 不在 watchlist；`test_fast_fail_discipline.py:1307` 断言 `len(entries) == 11`；1.22.0 follow-up 仅落 count triple 与版本钉值，未扩展 watchlist → C-06/T018 的 11→12 / 第 12 条与当前树一致。Validator 另注明 pre-existing observation：1.22.0 Sync Impact Report 期望的 watchlist 12 未被该 follow-up 兑现（非 125 缺陷）。
- **validator 两边界（逐字）**：

- **check `a3-F002-c1`** · result=`reject` · severity_after=`none`
  - **evidence_supported**:
    > 被引工件实际支持：(1) C-06（contracts/governance-landing.contract.md:16）与 T018（tasks.md:214）确写 DOUBLE_LANDING_WATCHLIST 11→12、追加 `Gitignore Discipline (忽略纪律)` 为末条（第 12 条），C-06 另写 test_fast_fail_discipline.py 的 watchlist 长度 11→12；(2) .specify/constitution.md:15 的 1.22.0 Sync Impact Report 确记录 expected readings after the follow-up: 24 / 25 / 17, watchlist 12（此前 count pins 为 template 23 / live 24 / skill 16, watchlist 11），:17 的 Follow-up TODO 确含 the double-landing triple plus watchlist plus the fast-fail version pin，:33-34 记此前 watchlist 10 → 11；(3) tasks.md:94-104 premise 读数逐条复算属实（test_constitution_double_landing.py:77 TEMPLATE_COUNT=24、:86 LIVE_COUNT=25、:94 COMMAND_COUNT=17；test_fast_fail_discipline.py:785-786 TPL_EXPECTED/LIVE_EXPECTED=42/43、:1117 版本 1.22.0、:1307 `len(entries) == 11`、:1357 len(rows)==25、:1367 len(before)==24）；(4) 实测 DOUBLE_LANDING_WATCHLIST（tests/contract/test_constitution_double_landing.py:51-63）恰 11 条、末条为 `Surface Interface Classification (表面接口分类)`，不含 Commission Fidelity；git show 65b4f226a 显示 1.22.0 follow-up 仅改 TEMPLATE_COUNT 23→24、LIVE_COUNT 24→25、COMMAND_COUNT 16→17、版本 1.21.0→1.22.0、rows 24→25 / before 23→24，未动 watchlist。
  - **evidence_not_supported**:
    > claim 的核心推断被证据反驳：(1) `Commission Fidelity already occupies the 12th entry` 为假——watchlist 无 Commission Fidelity 条目（tests/contract/test_constitution_double_landing.py:51-63），实际长度 11（tests/contract/test_fast_fail_discipline.py:1307；tasks.md:102 premise 自身即测得 `len(entries) == 11`）；(2) `premise measurements confirm the follow-up landed` 仅部分成立——counts triple/版本/rows 已落，watchlist 腿未落（仍 11），premise 反证而非支持 claim；(3) `baseline should therefore be 12 and the new entry the 13th (12→13)` 无证据支持——实际基线为 11，C-06/T018 的 11→12 / 第 12 条与当前树一致，不存在被静默省略的 watchlist 条目；(4) 真实存在的独立缺口是 1.22.0 Sync Impact Report 期望的 watchlist 12 未被 follow-up 兑现（仍 11、Commission Fidelity 未入列），但这不构成 125 的 C-06/T018 off-by-one；(5) 验证者只读观察当前树，无法观察是否/何时会先补齐 Commission Fidelity 的 watchlist 条目，也无法验证未来 intentions。

#### `r2-a3-F002` — R2 · r2-a3-F002（HIGH · inconsistency） — validator **reject**（severity_after `none`）

- **verdict 文件**：`wp/125-gitignore-discipline-analyze-r2-a3-r2-a3-f002.verdict.json` · 顶层 `verdict=reject`
- **主张（原 findings 记录，未改写）**：C-06 / T018 假设 `DOUBLE_LANDING_WATCHLIST` 基线 11 → 追加末条第 12 条；声称 1.22.0 Sync Impact Report 期望 watchlist 12 已落、基线应为 12、新条目为第 13 条（12→13）。
- **reject 理由摘要（见下方逐字边界）**：实测 `DOUBLE_LANDING_WATCHLIST` 恰 11 条（`tests/contract/test_constitution_double_landing.py:51-63`），`Commission Fidelity` 不在 watchlist；`test_fast_fail_discipline.py:1307` 断言 `len(entries) == 11`；1.22.0 follow-up 仅落 count triple 与版本钉值，未扩展 watchlist → C-06/T018 的 11→12 / 第 12 条与当前树一致。Validator 另注明 pre-existing observation：1.22.0 Sync Impact Report 期望的 watchlist 12 未被该 follow-up 兑现（非 125 缺陷）。
- **validator 两边界（逐字）**：

- **check `R2-A3-F002-check-1`** · result=`reject` · severity_after=`none`
  - **evidence_supported**:
    > The quoted records exist verbatim: constitution.md:15 records the 1.22.0 Sync Impact Report's post-follow-up expected readings '24 / 25 / 17, watchlist 12'; constitution.md:17 lists 'watchlist' in the follow-up batch; tasks.md:94-97 premise shows TEMPLATE_COUNT = 24 / LIVE_COUNT = 25 / COMMAND_COUNT = 17 and fast-fail len(entries) == 11 at tasks.md:102; governance-landing.contract.md:16 C-06 says DOUBLE_LANDING_WATCHLIST 11→12 (append as last entry); tasks.md:68 says watchlist 11→12; tasks.md:214 T018 says last (12th) entry.
  - **evidence_not_supported**:
    > The conclusion that the live baseline is 12 and the appended entry should be the 13th (12→13), or that 11→12 contradicts the length pin / drops a watchlist entry. The actual tree proves baseline length 11: DOUBLE_LANDING_WATCHLIST at tests/contract/test_constitution_double_landing.py:51-62 contains exactly 11 entries (last = 'Surface Interface Classification (表面接口分类)'); Commission Fidelity is absent from the watchlist; and test_fast_fail_discipline.py::test_x15_watchlist_gains_principle_title parses the SAME DOUBLE_LANDING_WATCHLIST source (not a separate list) and asserts len(entries) == 11 at :1307. The 1.22.0 follow-up updated the count triple to 24/25/17 and fast-fail version to 1.22.0 but never extended the watchlist, so the Sync Impact Report's 'watchlist 12' expectation is a pre-existing unlanded observation, not the live baseline. C-06/T018's 11→12 / 12th-entry is therefore consistent with the tree; nothing is dropped and no existing assertion is weakened.

#### `r3-a3-F001` — R3 · r3-a3-F001（HIGH · inconsistency） — validator **reject**（severity_after `none`）

- **verdict 文件**：`wp/125-gitignore-discipline-analyze-r3-a3-r3-a3-f001.verdict.json` · 顶层 `verdict=reject`
- **主张（原 findings 记录，未改写）**：C-06 / T018 假设 `DOUBLE_LANDING_WATCHLIST` 基线 11 → 追加末条第 12 条；声称 1.22.0 Sync Impact Report 期望 watchlist 12 已落、基线应为 12、新条目为第 13 条（12→13）。
- **reject 理由摘要（见下方逐字边界）**：实测 `DOUBLE_LANDING_WATCHLIST` 恰 11 条（`tests/contract/test_constitution_double_landing.py:51-63`），`Commission Fidelity` 不在 watchlist；`test_fast_fail_discipline.py:1307` 断言 `len(entries) == 11`；1.22.0 follow-up 仅落 count triple 与版本钉值，未扩展 watchlist → C-06/T018 的 11→12 / 第 12 条与当前树一致。Validator 另注明 pre-existing observation：1.22.0 Sync Impact Report 期望的 watchlist 12 未被该 follow-up 兑现（非 125 缺陷）。
- **validator 两边界（逐字）**：

- **check `R3-A3-F001-C1`** · result=`reject` · severity_after=`none`
  - **evidence_supported**:
    > The quoted records exist verbatim: constitution.md:15 'expected readings after the follow-up: 24 / 25 / 17, watchlist 12'; constitution.md:17 '(a) guard-pin follow-up in one batch — the double-landing triple plus watchlist plus the fast-fail version pin'; tasks.md:94-101 premise shows TEMPLATE_COUNT = 24 / LIVE_COUNT = 25 / COMMAND_COUNT = 17 and version pin 1.22.0; governance-landing.contract.md:16 C-06 '`DOUBLE_LANDING_WATCHLIST` 11→12（追加 `Gitignore Discipline (忽略纪律)`，须为末条…）'; tasks.md:68 'watchlist 11→12'; tasks.md:214 'append ... as the last (12th) entry of `DOUBLE_LANDING_WATCHLIST`'. It is also true that the 1.22.0 follow-up triple landed at 24/25/17 and the fast-fail version pin landed at 1.22.0.
  - **evidence_not_supported**:
    > The core conclusion that the live baseline watchlist length is 12 and that the new entry is the 13th (pin 12→13), or that 11→12 / '12th' would fail the length pin or drop one watchlist entry. Direct measurement of tests/contract/test_constitution_double_landing.py:51-63 yields exactly 11 entries (last = 'Surface Interface Classification (表面接口分类)'); 'Commission Fidelity' appears only in the count-pin comments at :77/:86/:94, not in the watchlist; and test_fast_fail_discipline.py:1299-1307 parses the same DOUBLE_LANDING_WATCHLIST source and asserts len(entries) == 11. git show 65b4f226a confirms the 1.22.0 follow-up changed only the count triple (template 23→24, live 24→25, command 16→17) and the fast-fail version/row/before pins — it never extended the watchlist and never touched the len(entries) == 11 pin. Thus the Sync Impact Report's 'watchlist 12' is an unlanded expectation, not the live baseline. tasks.md:102 itself records the premise 'assert len(entries) == 11', and requirements.md:47 records 'DOUBLE_LANDING_WATCHLIST 11 条'. Appending the new title as the 12th entry (11→12), with T019 re-pinning test_fast_fail_discipline.py:1307 from 11 to 12 in the same trip, matches the actual tree, drops no entry, and weakens no existing assertion. This is the same claim earlier rejected as r2-a3-F002; it remains factually false unchanged in Round 3.

- **未验证 M/L 说明**：按 §5.5，MEDIUM/LOW 跳过验证波；其全量清单见 §5（各轮 findings 文件），不逐条移入本附录。

## 5. 开放 M/L 清单（Open MEDIUM/LOW — 转入 implement 关注）

终态开放 M/L = **53 条（36 MEDIUM / 17 LOW）**；按来源逐轮逐包计数如下（重复项按「来源轮次」计一次；明细全文见各 findings 文件，本表不复制正文）。

| 来源轮次 · 包 | 终态开放 M | 终态开放 L | 小计 | 代表性 id / 一句话 | 全量明细指针 |
|---|---|---|---|---|---|
| R1 · a1 | 22 | 9 | 31 | `r3-a1-F001`（SC-008 简报引文无耐久锚，M）；`r3-a1-F004`（FR-002 约束未映射 SC-001，M）；`r3-a1-F006`（意图交付物声明载体未定，M，CHK011 Gap）；`r3-a1-F015`（非 git 降级记录载体未定，M，CHK019 Gap）；`r3-a1-F031`（`features.md` 表头滞后，L） | `a1-findings.md` → `r2-a1-findings.md` → `r3-a1-findings.md` |
| R1 · a2 | 4 | 4 | 8 | `r3-a2-F001`（research M-07 缺失而 EP-005 引用，M）；`r3-a2-F003`（`record:` 校验三处弱化，M）；`r3-a2-F007`（quickstart S-1 二值判定，M）；`r3-a2-F004`（plan 结构树未列 `notes/`，L；由 M 收窄） | `a2-findings.md` → `r2-a2-findings.md` → `r3-a2-findings.md` |
| R1 · a3 | 5 | 3 | 8 | `r3-a3-F002`（C-24 五扫描面仅 1 面有任务映射，M）；`r3-a3-F003`（T025 无下游依赖，M）；`r3-a3-F004`（C-08/C-09/C-10 CLI 边界未决，M）；`r3-a3-F005`（C-12 非对象 JSONL 行歧义，M）；`r3-a3-F006`（GATE-4 仅查 final-path SC 状态行，M）；`r3-a3-F007`/`F008`/`F009`（L） | `a3-findings.md` → `r2-a3-findings.md` → `r3-a3-findings.md` |
| R2 · r2-a1（新增） | 1 | 0 | 1 | `r3-a1-F032` ← `r2-a1-F033`（SC-006 缺 FR-015 增补封闭措辞同步判据，M） | `r2-a1-findings.md` / `r3-a1-findings.md` |
| R2 · r2-a2（新增） | 1 | 0 | 1 | `r3-a2-F009` ← `r2-a2-F012`（授权记录 session/closeout 承载面在允许差异集之外，M） | `r2-a2-findings.md` / `r3-a2-findings.md` |
| R2 · r2-a3（新增） | 0 | 1 | 1 | `r3-a3-F010` ← `r2-a3-F011`（coverage row 34 owner 映射含 T017/T030，L） | `r2-a3-findings.md` / `r3-a3-findings.md` |
| R3 · r3-a1（新增） | 2 | 0 | 2 | `r3-a1-F033`（detail `--no-index` 措辞 vs requirements FR-014/Clarifications，M）；`r3-a1-F034`（detail 授权记录载体加 `notes/` 去「带日期」，M） | `r3-a1-findings.md` |
| R3 · r3-a2（新增） | 1 | 0 | 1 | `r3-a2-F010`（`check-ignore` 动作自身查询口径未定 `--no-index`，M） | `r3-a2-findings.md` |
| R3 · r3-a3（新增） | 0 | 0 | 0 | — | `r3-a3-findings.md` |
| **合计** | **36** | **17** | **53** | 全量明细见 9 份 findings 文件（`test-evidence/analyze/*-findings.md`） | — |

- 口径说明：R1 原始检测 M/L = a1 22/9 + a2 5/3 + a3 6/3 = 33 M / 15 L；随后 repair-r1 关闭 a3-F010（M）、R2 关闭 r2-a1-F018（M 残留）、R2 部分修复使 a2-F004 由 M 收窄为 L；R2 新增开放 M/L 3 条、R3 新增开放 M/L 3 条 → 终态 36 M / 17 L = 53。
- R3 终态 54 条 finding 中另有 1 条 HIGH 为 `r3-a3-F001`（reject，见 §4.4 附录），不计入本 M/L 清单。
- 代表项均为 implement 前建议顺手闭合的 MEDIUM/LOW；口径 §7：LOW/MEDIUM only → proceed with suggestions。

## 6. Coverage Summary

| 核对项 | 读数（可由输入复算） | 结论 |
|---|---|---|
| 需求制品 | `requirements.md`：23 FR / 10 SC（final-path 3 / supporting 7）/ 6 US / 14 Edge / 14 A / 10 RS / 6 EP / 11 Clarifications / 2 shared strings（STR-001/002）；`validate-requirements.py` status ok，0 error / 0 warning，368 lines / 33 definition rows / 2 shared strings | 结构完整 |
| 契约 | 5 份 / 24 clauses `C-01`…`C-24`（每个 id 恰一次）；每文件 `FR 覆盖` 头 = 该文件 clauses 的 FR 并集（5/5）；traceability 表 FR 列表 = clause FR 并集（0 mismatch）；FR 并集 = FR-001…FR-023（23/23） | 闭合 |
| 条款覆盖核算 | `account-clause-coverage.py` status ok；claimed clauses 24；FR universe 23 / claimed 23 / uncovered 0；`[clause-uncovered]` pass (785)；`[coverage-baseline-delta]` pass (0)；`[clause-unparsable]` fail (111，pre-existing corpus-wide warning，与 plan stage 相同) | 闭合 |
| 覆盖基线 | `coverage-baseline.txt` 787 lines（2 header + 785 sorted names），frozen-from 412 files（parsed 301 + named 111），header base-sha `a2c4c4a7d6c1` | 冻结可用 |
| 任务 | 30 行 `T001`…`T030` / 9 相位；24 个 `[green: contracts/…#C-NN]` 标签，每个 clause 恰被 claim 一次；FR-001…FR-023 全部引用；SC-001…SC-010 全部引用；`TODO/TKTK/???/TBD/FIXME` 0；`blockedBy` 全部存在且数值更早（acyclic）；`[P]` 5 行（T001、T003、T010、T019、T025） | 覆盖闭合；排序缺陷 1 条（`r3-a3-F003`，T025 无下游依赖）记录为 M |
| 计划 / 设计面 | Constitution Check 25 行（I–XXV），25/25 ✅ Pass；Decision Tensions T-001..T-003 连续唯一；EAS 33 行 = standard-spec-stage 12 + feature-delivery 14 + pinned-test 5 + lifecycle-target 2（33 unique path）；Fact Impact Sweep affected 4 test files / 6 fact entries 全部落 EAS pinned-test；data-model 连续编号 E 11 / I 10 / V 12；research Q1–Q8 (8) / C-D1–C-D6 (6) / M 10/11（缺 M-07 → `r3-a2-F001` M） | 除已记录 M/L 外闭合 |
| 检查清单问责（pass H） | quality checklist 40 items（CHK001…CHK040 连续唯一；40/40 traceability anchors；40/40 dimension tags；23/23 FR；10/10 SC；24/24 clauses referenced）；未勾 `[Gap]` 2 条（CHK011→`r3-a1-F006`；CHK019→`r3-a1-F015`）均 raised → unchecked 2 / unraised 0 / undispositioned 0 = **gate-blocking residual 0**；`checklists/requirements.md` 17/17 `[x]`（0 `[ ]`，无 Gap 标签） | 欠账 0 |
| Repair gates（repair-r1 / repair-r2） | `validate-requirements.py` 0 error / 0 warning；`validate-tasks.py` PASS 0/0；`decomposition-check --mode tasks` decision=proceed（fr 23，tasks 30）；`pre-analyze-check` stages requirements / plan / tasks 均 decision=pass errors=0（advisories 101 waived=0，全部为 pre-existing missing-path 类）；`clause_extract.py` 24 clauses intact；`account-clause-coverage.py` status ok | 通过 |
| Zero-finding floor | 本轮非零 finding（各轮至少 8 条），不适用 floor 采样声明；R3 检测覆盖全包（a1/a2/a3 三读域全量重跑） | 不适用 |

## 7. Feature Linkage Summary

| 核对项 | 读数 | 结论 |
|---|---|---|
| 注册表 `.specify/features.md` | 120 rows / Total Features 120；125 row at `:134`，status `Planned`；header 仅记 plan 读数、行含 tasks 条目（header 与数据行编辑不同趟） | 链接在；header freshness drift 记 `r3-a1-F031`（LOW） |
| 详情 `.specify/features/125-gitignore-discipline.md` | Status `Planned`；Last Updated 含 tasks；detail:78 已对齐 FR-015/A-07；detail:34/:35/:80 与 requirements 残留分歧记 `r3-a1-F033` / `r3-a1-F034`（M） | 链接在；2 条 M 残留 |
| `feature-ref.md` | FR→条款 23 行（FR-001…FR-023 无重复缺号）；C-01…C-24 全部被 ≥1 FR 覆盖；文件列与 EAS 契约条款区间无错配；SC→证据 10 行（SC-001…SC-010）均非空；交付根 6 行 / 镜像映射 6 源行 + 1 no-mirror 行 / 跨特性边界 5 行（046/083/091/111/124） | 域内映射闭合 |
| 标签一致性 | contracts 与 tasks 均为 `125-gitignore-discipline` / `125 Gitignore Discipline（忽略纪律）`；设计域 feature id/name 自洽 | 一致 |
| **Feature Linkage %** | 域内可机械计算：FR→clauses 23/23（100%）· SC→evidence 10/10（100%）· 标签一致 · tasks↔FR/SC 100%（含 tag drift advisory `r3-a3-F009`） | **100%**（in-domain）；registry/detail 为 cross-domain 未作新判定 |

## 8. Constitution Alignment Issues

| 核对项 | 读数 |
|---|---|
| CRITICAL 宪法冲突 | **0 条**（本线无 CRITICAL 宪法冲突） |
| a1 域（pass D） | 无 in-domain 证据证出 CRITICAL 宪法冲突；constitution 正文对该包读域为 cross-domain；FR-003↔FR-006 的冲突记为内部跨条款 inconsistency `a1-F005`（HIGH，已闭合），非宪法冲突 |
| a3 / r2-a3 / r3-a3 域 | live constitution 25 原则 I–XXV（`**Version**: 1.22.0`，line 708），检查 II、IV、VII、IX、X、XIV、XVII、XXV 对 contracts/tasks：**无 MUST 级冲突**；计划修订 1.22.0→1.23.0（C-02/C-06，live 25 / template 24）与 roster 计数一致 |
| 原则 VII Pre-Status-Flip Gate | 覆盖缺口记 MEDIUM `r3-a3-F006`（GATE-4 仅检查 final-path SC 状态行，未检查 SC-004…SC-010；T029 要求全部 10 条）——category=coverage-gap，非原则冲突 |
| 原则 IX（零新机制） | FR-021 / SC-010 的措辞边界问题记 M `r3-a1-F028`（原 a1-F030），非直接冲突 |
| 结论 | **Constitution Alignment Issues：0 条 CRITICAL 冲突**；无原则违背级 finding；仅记录 1 条 MEDIUM 覆盖率缺口（`r3-a3-F006`） |

## 9. Unmapped Tasks

- **Unmapped Tasks = 0**：30/30 任务行均在 `tasks.md` 有相位归属；24 个条款各有唯一 `[green]` 任务点；FR 23/23、SC 10/10 均被任务引用。
- **Advisory**：`r3-a3-F009`（LOW）记录 requirement-tag drift：T002、T030 无 `承载 FR/SC` 标签；T006/T018/T023/T016 漏列所属条款声明的部分 FR（FR 覆盖总体仍完整）；`r3-a3-F010`（LOW）记录 coverage row 34 owner 列表含 T017/T030 不精确。均不造成未映射任务。

## 10. Systemic Observations

1. **旧措辞跨载体传播滞后（cluster）**：每轮修复只触部分读域，残留旧措辞在下一轮被检出为确认 HIGH（`r2-a2-F009` / `F010` / `F011`、`r2-a3-F001`）；Round-2 的 detail/design 同步又引入 3 条新 MEDIUM（`r3-a1-F033` / `F034`、`r3-a2-F010`）。→ 修复同步面按「requirements/contracts ↔ plan/data-model/research/feature-ref/tasks/feature-detail」清单化。不抬高任何单行 severity。
2. **「不可机械判定」谓词 / 闭合集边界族（cluster）**：大量 MEDIUM 指向同一薄弱面——耐久引文锚（`r3-a1-F001`）、FR-002 约束与 SC 映射（`r3-a1-F004`）、计数单位 / 路径字面 / 允许编辑集 / 输入条件（`r3-a1-F010` / `F011` / `F012` / `F013`）、例外条件与授权阈值（`r3-a1-F018` / `F019` / `F020` / `F021`）、`record:` 校验弱化（`r3-a2-F003`）、quickstart 二值判定（`r3-a2-F007`）、CLI/JSONL 边界（`r3-a3-F004` / `F005`）。→ implement 前统一谓词可判定性检查。不抬高任何单行 severity。
3. **证据 / 读数锚点不一致族（cluster）**：`r3-a2-F001`（M-07 缺失仍被 EP-005 引用）、`r3-a2-F002`（M-06 锚内容不匹配）、`r3-a2-F005`（Inherited Blockers 缺 124 `deferred_tasks=` 读）、`r3-a2-F008`（Q6 6 使用点 vs F-5 16 行/10 文件）、`r3-a3-F008`（C-01 证据文件名 / fidelity ledger 锚松）、`r3-a3-F009`（tag drift）、`r3-a3-F010`（row 34 owner）。→ 建议 implement 前汇总证据锚点清单。不抬高任何单行 severity。
4. **重复驳斥的 watchlist 主张**：`a3-F002` / `r2-a3-F002` / `r3-a3-F001` 同一 baseline 11→12 主张三轮均被独立 validator reject（live tree watchlist 11 条，`test_fast_fail_discipline.py:1307` 钉 11）；不构成 125 缺陷，记录于 §4.4 附录。
5. **运行时接口表述**：`quickstart S-1` 二值简化、`classify` non-git stdout 形状（`r3-a3-F007`）、`check-ignore` 自身 `--no-index` 口径（`r3-a2-F010`）、C-12 非对象 JSONL 行（`r3-a3-F005`）——实现前需与契约闭集对齐。

## 11. Metrics

- **Total Reqs**：23 FR + 10 SC（另 6 US / 14 Edge / 14 A / 10 RS / 6 EP / 11 Clarifications / 2 shared strings）。
- **Tasks**：30 行 / 9 相位 / 24 green claims（24 distinct clauses）/ DoD 6 / Gates 5。
- **Coverage %**：clauses 24/24 claimed（100%）；FR claimed 23/23（100%）；FR→clauses 100%；SC→evidence 100%；FR/SC 任务引用 23/23、10/10（100%）。
- **Feature Linkage %**：in-domain 100%（标签一致；FR 23/23 行 + SC 10/10 行均映射）。
- **Finding 总量（全轮 raw）**：166 条（R1 56 / R2 56 / R3 54）→ **CRITICAL 0 / HIGH 14 / MEDIUM 104 / LOW 48**。
- **R3 终态开放（54 条）类别计数**：ambiguity 17 · inconsistency 18 · coverage(-gap) 10 · underspecification 8 · feature-linkage 1 · duplication 0 · constitution 0；**CRITICAL 0**；HIGH 1（`r3-a3-F001`，reject→附录）；MEDIUM 36；LOW 17。
- **验证波**：sent 14 → confirm 10 / downgrade 1 / reject 3（downgrade 率 1/14；reject 率 3/14）。
- **门读数**：R3 新增经确认 C/H = 0；前轮经确认 C/H unresolved/partially = 0 → **门判定 PASS**。
- **清单欠账**：0（quality checklist 2 个 `[Gap]` 全部 raised；requirements checklist 17/17 勾选）。

## 12. Rerun delta

### 12.1 R1（首轮）

- 无前轮基线；首轮检测 56 条（C 0 / H 8 / M 33 / L 15）。

### 12.2 R2 vs R1（修复提交 `763cdc3f9` 后全量重跑）

- **Resolved Since Last Run（7 条）**：
  - `a1-F005` — repair-r1：FR-006:208 三条具名创建路径 + 「MUST NOT 存在第四出口」；US2 AS1:99 对齐（`r2-a1` residue fixed）。
  - `a1-F031`（downgraded MEDIUM）— repair-r1 §2：SC-009:325 钉基线 `aaccec31d`、单一允许差异集派生（33 具名成员 ∪ C-23 证据落点类）、枚举结构不变量、违规计数判据（`r2-a1` residue fixed）。
  - `a3-F001` — repair-r1：C-09/C-11/C-20(b) 统一 `--no-index`（`r2-a3` residue fixed；任务侧残留另立 `r2-a3-F001`）。
  - `a3-F003` — repair-r1：C-23 纳入 spec 根 `coverage-baseline.txt`（`r2-a3` fixed）。
  - `a3-F004` — repair-r1：C-23 允许差异集 = EAS 33 具名成员 ∪ 证据落点类（`r2-a3` fixed）。
  - `a3-F005` — repair-r1：T029 smoke 三键 + `test-evidence/smoke-2026-12-14.txt`、EAS row 11 Note（`r2-a3` fixed）。
  - `a3-F010` — repair-r1：C-23 证据落点类改路径族谓词、去「带日期证据文件」（`r2-a3` fixed）。
- **Partially（1 条）**：`a1-F019` — 规范正文（FR-015:226、A-07:268）已修；feature detail:78 残余「五项为例外下限且封闭」重定级 MEDIUM `r2-a1-F018`。
- **New Since Last Run（7 条）**：`r2-a1-F033`（M，Round-1 FR-015 封闭措辞修复引入）、`r2-a2-F009`（H）、`r2-a2-F010`（H）、`r2-a2-F011`（H）、`r2-a2-F012`（M）、`r2-a3-F001`（H，C-09/C-11 修复后的任务侧残留）、`r2-a3-F011`（L）。
- **carried over（49 条）**：r2-a1 32（含 `a1-F019`→`r2-a1-F018` 残余）+ r2-a2 8（`r2-a2-F001`…`F008` ← `a2-F001`…`F008`）+ r2-a3 9（`a3-F002`/`F006`…`F009`/`F011`…`F014` → `r2-a3-F002`…`F010`）。

### 12.3 R3 vs R2（修复提交 `7b9d62e72` 后全量重跑）

- **Resolved Since Last Run（5 条）**：
  - `r2-a1-F018` — feature detail:78 现读「例外封闭：包含且仅含五项（不增不减）」；`r3-a1` 确认 fixed。
  - `r2-a2-F009` — `--no-index` 判定口径同步至 plan T-002 / data-model E-5 / research M-05 & C-D3；`r3-a2` 确认 fixed。
  - `r2-a2-F010` — dated-record 谓词同步（C-23 路径族谓词 + FR-015(3)/C-15(3) 可判条件）；`r3-a2` 确认 fixed。
  - `r2-a2-F011` — 允许差异集 / 比较单元 / 基线 `aaccec31d` 三处一致；`r3-a2` 确认 fixed。
  - `r2-a3-F001` — tasks T011/T012 `--no-index` 语义同步；`r3-a3` 确认 fixed。
- **Partially（1 条）**：`r2-a2-F004` — 定义与机械复算已补齐；残余「plan 结构树未列 `notes/`」收窄为 `r3-a2-F004`（LOW）。
- **New Since Last Run（3 条）**：`r3-a1-F033`（M，introduced by Round-2 detail wording sync：detail `--no-index` vs requirements）、`r3-a1-F034`（M，introduced by Round-2 detail wording sync：detail 授权记录载体加 `notes/` 去「带日期」）、`r3-a2-F010`（M，new：`check-ignore` 动作自身查询口径未定）。
- **carried over（51 条）**：r3-a1 32 + r3-a2 9（含 `r2-a2-F004`→`r3-a2-F004` 收窄）+ r3-a3 10（`r2-a3-F002`…`F011` → `r3-a3-F001`…`F010`）。
- **Headline**：前轮确认 HIGH 全部清零（10/10 已闭合）与 R3 复跑未见新确认 C/H（0）为两个独立陈述，本报告二者同时成立；R3 唯一新增 HIGH `r3-a3-F001` 经独立验证 reject（附录）。

## 13. 只读声明、输入质量记录与限制

- **唯一写面**：本文件（`.specify/specs/125-gitignore-discipline/test-evidence/analyze/merged-report.md`）与 `.specify/specs/125-gitignore-discipline/test-evidence/analyze.jsonl`（E3 `stage-status` 行）。未修改任何 findings / verdict / repair 记录 / repair gates 输入；未提交、未 push、未派发子代理、未加载驱动技能、未写状态脊。
- **输入清单披露**：派发描述写作「`analyze-*.verdict.json` 与 `verify-*.verdict.json`（R1 8 份 + R2 5 份 + R3 1 份）」；实际 `wp/` 仅有 14 份 `125-gitignore-discipline-analyze-*.verdict.json`（R1 8 + R2 5 + R3 1 = 14），无 `verify-*.verdict.json` 文件；条数与描述一致，已按实际 14 份 verdict 全量归并，无缺失。
- **输入质量记录**：
  - 9 份 findings 中 6 份带显式异常行且均为「未发现异常」（a2、r2-a2、r2-a3、r3-a1、r3-a2、r3-a3）；a1、a3、r2-a1 三份未单列异常行，文件内亦未记录异常。
  - `r2-a2-F011` verdict：顶层 `verdict=confirm`，4 个 checks 的 `result` 字段为证据摘要 prose 而非字面 token `confirm`；按顶层 verdict 与 `severity_after=HIGH` 记为 confirm。
  - `checklists/requirements.md` 计数：R2 报告称「40/40 checked」，`r3-a1` 现场复算更正为 17 items / 17 `[x]` / 0 `[ ]`（无 Gap 标签）——采用 `r3-a1` 更正读数。
  - `r3-*` 三份 findings 为 R3 检测包产物，归并前已存在于工作树（untracked）；本阶段只读引用，未编辑。
- **限制**：各轮包 read domain 为文件级互斥，cross-domain 事项仅作提及、未作判定依据；M/L 未经独立验证（按 §5.5 免验）；VERDICT / findings 的原始判定与严重级未被本归并改写。

---

_归并完成：2026-12-14 · stage-integrator · 输入 counts: findings 9 份 / repair 2 份 / verdict 14 份 / gates 2 份 · 写面 2 文件（merged-report.md + analyze.jsonl）_
