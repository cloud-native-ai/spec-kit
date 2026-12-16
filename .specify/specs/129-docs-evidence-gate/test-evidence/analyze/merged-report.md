# analyze 合并报告 — 129-docs-evidence-gate

- **Line / stage**: `129-docs-evidence-gate` / `analyze`（2 轮回环：R1 检测 + 独立验证 + repair-r1 → R2 全量重跑；stage-integrator 确定性归并）· run `r20261216T075246Z-129a` · 2026-12-16
- **归并**: stage-integrator 确定性归并 · 本报告为唯一分析报告产出（E3 行见 `test-evidence/analyze.jsonl`）
- **归并规则**: 轮次时间序 `R1 → R2` → 包序 `a1 → a2 → a3`；节内按 finding id 字典序；跨包重复 id 先声明先得（保留指针指向被抑制副本）。**跨包新声明重复 id 实测 = 0**（40 个 finding 定义 id 全轮唯一：R1 35 + R2 新增 5；R2 文件中对 R1 id 的重复出现均为 closure ledger / residue 行，以 R1 为先声明，指针指向 `r2-*` 的状态副本）。
- **输入 findings（6 份，全部只读）**: `test-evidence/analyze/a1-findings.md` · `a2-findings.md` · `a3-findings.md` · `r2-a1-findings.md` · `r2-a2-findings.md` · `r2-a3-findings.md`
- **输入修复记录 / 门读数（3 份，全部只读）**: `test-evidence/repair-r1-notes.md` · `test-evidence/repair-r1-gates.txt` · `test-evidence/repair-r1-plan-audit.json`
- **输入 verdict（5 份）**: `wp/129-docs-evidence-gate-analyze-a1-a1-F001.verdict.json` · `…-a1-a1-F002…` · `…-a1-a1-F003…` · `…-a2-a2-F001…` · `…-a3-a3-F001…`
- **修复提交**: `62ea611af`（repair-r1：3 条确认 HIGH 联合修复；5 条 PLAN-EDIT 全 minor）· `942980d34`（repair-r1 plan-change audit record）
- **四态词表归一**: `fixed` / `resolved` → **已闭合**；`partially` / `partially-resolved` → **部分**；`open` / `still-open` / `unresolved` → **未闭合**；`deferred`（具名延后）→ **具名延后**；`reject` 单列附录（本线 reject = 0）。
- **归并原则**: 不改变任何输入包内的判定、严重级与四态原文；只做归并、计数与门读数；全部计数可由上述输入逐条复算。

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 | 包（派发顺序） | 新增 C | 新增 H | 新增 M | 新增 L | 前轮 C/H 四态（归一为 已闭合 / 部分 / 未闭合 / 具名延后） | 独立验证波 sent / confirm / downgrade / reject | 修复提交 |
|---|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 0 | 5 | 19 | 11 | n/a（首轮检测） | 5 / 3 / 2 / 0 | `62ea611af`（repair-r1：3 条确认 HIGH 联合修复 + a1-F002 同日措辞顺带对齐；5 条 PLAN-EDIT 全 minor；audit `942980d34`） |
| R2 | r2-a1 → r2-a2 → r2-a3 | 0 | 0 | 2 | 3 | **已闭合 3 · 部分 0 · 未闭合 0 · 具名延后 0**（R1 经确认 H 3：a1-F003 / a2-F001 / a3-F001 全 fixed） | 0 / 0 / 0 / 0（无新增 C/H，不触发验证波） | 无新修复提交（HEAD 保持 `942980d34`；R2 仅判定，未产生修复） |

**逐包新增计数（检测原始读数，可由各 findings 文件复算）**

| 轮次 | 包 | C | H | M | L | 合计 |
|---|---|---|---|---|---|---|
| R1 | a1 | 0 | 3 | 10 | 2 | 15 |
| R1 | a2 | 0 | 1 | 4 | 4 | 9 |
| R1 | a3 | 0 | 1 | 5 | 5 | 11 |
| R2 | r2-a1 | 0 | 0 | 0 | 1 | 1 |
| R2 | r2-a2 | 0 | 0 | 0 | 0 | 0 |
| R2 | r2-a3 | 0 | 0 | 2 | 2 | 4 |
| **合计** | 6 包 | **0** | **5** | **21** | **14** | **40** |

- **全轮合计** 40 条 finding 定义（R1 35 / R2 新增 5）；新增原始 C 0 / H 5 / M 21 / L 14。
- **5 条原始 HIGH 的验证后分解**：confirm 3（a1-F003 / a2-F001 / a3-F001）· downgrade 2（a1-F001 → MEDIUM；a1-F002 → MEDIUM）· reject 0 → **经确认 C/H 共 3 条**（全在 R1；R2 新增 C/H = 0）。
- **验证波合计**：sent 5 / confirm 3 / downgrade 2 / reject 0（downgrade 率 2/5；reject 率 0/5）；R2 无新增 CRITICAL/HIGH → 无验证波。
- **前轮 C/H 四态口径**：仅统计「经确认 C/H」（validator `confirm` 保留 HIGH/CRITICAL；downgraded 不计入）。R2 行统计 R1 经确认 H 3 条在 R2 判定时的状态：3/3 fixed → 已闭合 3。

## 2. 最终门判据读数（Final gate reading）

| 判据 | 读数 | 判定 |
|---|---|---|
| ① R2 新增经确认 CRITICAL/HIGH = 0 | R2 检测新增 C 0 / H 0（r2-a1 0/0/0/1 · r2-a2 0/0/0/0 · r2-a3 0/0/2/2）→ 无 C/H 可验证，经确认 C/H = **0** | **通过** |
| ② 全部前轮经确认 C/H（3 条：a1-F003、a2-F001、a3-F001）R2 判定为 fixed | 四态：**已闭合 3 · 部分 0 · 未闭合 0 · 具名延后 0** → unresolved/partially = **0** | **通过** |

**门判定：PASS**。

- 两条读数为真且互不替代（rerun-delta 纪律）：① **新检出干净的复跑**——R2 新增经确认 C/H = 0（三个包均无新增 C/H）；② **前轮账已清零**——前轮 3 条经确认 C/H 全部有闭合证据：`a1-F003` 经 repair-r1 修正 FR-014/显式排除项/A-04/A-06/A-10/Q5 编辑面后由 `r2-a1` 判 fixed；`a2-F001` 经 repair-r1 把 V-07/E-6 空串限定到 `kind`/`path`/`detail` 后由 `r2-a2` 判 fixed；`a3-F001` 经 repair-r1 写入同日/跨日日轴定义后由 `r2-a3` 判 fixed。
- **非经确认 C/H 但已闭合的附注**：`a1-F001`（downgraded MEDIUM）仍开，转 implement 关注；`a1-F002`（downgraded MEDIUM）经 repair-r1 同日措辞对齐后由 `r2-a1` 判 fixed——两者不计入门判据②（仅统计经确认 C/H）。
- **非门阻塞项**：R2 终态开放 M/L = **36 条（22 MEDIUM / 14 LOW）**，见 §5；口径 §7「LOW/MEDIUM only → proceed with suggestions」，转 implement 关注。

## 3. 逐轮 × 包归并明细

### 3.1 主表：经确认 CRITICAL/HIGH（3 条，全部已闭合）+ downgrade 行（2 条）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation / Disposition |
|---|---|---|---|---|---|---|
| a1-F001 | underspecification | `SC-009 acceptance criterion → plan/tasks → verbatim evidence (verbatim-check.txt) / implement verification` | MEDIUM `(validated: downgraded)` | `requirements.md:195` (FR-001), `:325` (SC-009), `:10` (`**Input**`); `checklists/requirements-quality-2026-12-16.md:17-18` (CHK001, CHK002) | FR-001/SC-009 要求 `**Input**` 逐字含「派发简报 §1 两条 backlog 原文」，但未记录耐久副本/哈希/字符数指纹，也未定义比较窗口；brief 仅在受制裁临时路径。 | **未闭合（residue MEDIUM）** — `r2-a1` 判 STILL-OPEN；转 implement 关注；两边界逐字见 §4.2 |
| a1-F002 | inconsistency | `SC-002 / SC-005 acceptance criteria → FR-013 end-to-end guard → gate-then-commit implementation` | MEDIUM `(validated: downgraded)` | `requirements.md:204` (FR-004), `:221` (FR-012 Q4), `:345` (Q1), `:348` (Q4), `:318` (SC-002), `:321` (SC-005) | FR-004 无条件声明提交前/后读数 MUST 一致，而 untracked 基线 = HEAD 提交日期——跨日提交且 `as-of ∈ [HEAD 日, 提交日)` 时由 pass 翻转为 `as-of-stale`；SC-002/SC-005 无日期前提。 | **已闭合（降级后 MEDIUM）** — repair-r1 `62ea611af` 重写 requirements L185/L204/L221/L266/L321/L345/L348 定义「同日」与跨日 `as-of-stale`；`r2-a1` 判 fixed（残留措辞另立 `r2-a1-F001` LOW）；两边界逐字见 §4.2 |
| a1-F003 | inconsistency | `plan Expected Artifact Set / SC-010 allowed-delta → tasks edit scope` | HIGH `(validated: confirm)` | `requirements.md:226` (FR-014), `:243` (显式排除项), `:215` (FR-009), `:265` (A-04), `:267` (A-06), `:271` (A-10), `:349` (Q5) | FR-009/FR-010/FR-011 与 Q5 使 `engine-invocations.md` § Validate 成为基线 schema/旗标成文 owner，而 FR-014 与显式排除项只允许其余 owner 页「必要的指针加法」——同一文件互斥编辑面，限定 plan 编辑范围与 SC-010 允许差异集。 | **已闭合** — repair-r1 `62ea611af`：FR-014 L226 / L243 / A-04 / A-06 / A-10 / Q5 明确 engine-invocations.md § Validate 允许并 MUST 新增/更新基线 schema 与旗标小节，指针限制仅及剩余 owner 页（含 `SKILL.md`）；`r2-a1` 判 fixed |
| a2-F001 | inconsistency | `data-model V-07 → contracts/validate-baseline.contract.md → tasks.md / implement` | HIGH `(validated: confirm)` | `data-model.md:143` (V-07) vs `:74` (E-7 `note`), `:93` (E-9 `added`), `:146` (V-10) | V-07 把无限定「空串」列为基线文件/条目 schema 闭合的 exit 2 输入错误，与 E-7/E-9/V-10 允许 `note` 为空串互斥（刚写出的合法基线会被 validate 拒绝）。 | **已闭合** — repair-r1 `62ea611af`：V-07/E-6 空串限定到 `kind`/`path`/`detail`（`note` 允许空串，与 E-7/E-9/V-10 一致），C-09 可追溯性行对齐；`r2-a2` 判 fixed |
| a3-F001 | inconsistency | `plan.md → tasks.md T004(b)/(e) · T009 · T013 · T021 → shared/workflow/expression-gates.md 规则句 → guard C-25(b)/(e)` | HIGH `(validated: confirm)` | `contracts/evidence-face.contract.md:14,15,20` (C-03/C-04/C-05); `contracts/expression-gates-wiring.contract.md:15` (C-19) | 提交前/后读数一致 MUST（C-04/C-19）与基线推进 MUST（C-03/C-05）在 `as-of ∈ [旧基线日, 提交日)` 时不可同时满足；「同日」无日轴参照物。 | **已闭合** — repair-r1 `62ea611af` 定义日轴（同日 = 新内容提交 `%cs` 与提交前基线同日；跨日 `[旧基线日, 新提交日)` 翻转为允许的确定性行为），同步 C-03/C-04/C-05/C-17(b)/C-19、E-10 `same_day` 与 requirements 最小措辞；`r2-a3` 判 fixed（C-04 tracked 分支残留括号另立 `r2-a3-F001` MEDIUM） |

> 验证后处理出口：downgrade 行 `a1-F001`、`a1-F002`（新严重级 MEDIUM `(validated: downgraded)`）已入本表并在 §4.2 逐字承载两边界；reject 行 = 0（§4.4 记「无」）。

### 3.2 R1 · a1（15 条：C 0 / H 3 / M 10 / L 2）

- **验证**：HIGH 3 sent → confirm 1（`a1-F003`）/ downgrade 2（`a1-F001`、`a1-F002` → MEDIUM `(validated: downgraded)`）/ reject 0。
- **C/H 处置**：`a1-F003` 已闭合（repair-r1 `62ea611af`；`r2-a1` fixed）；`a1-F001`（downgraded MEDIUM）仍开 residue；`a1-F002`（downgraded MEDIUM）经 repair-r1 同日措辞对齐后 `r2-a1` 判 fixed。
- **M/L**：10 M / 2 L（全量明细 `a1-findings.md` → `r2-a1-findings.md`，不复制正文）。代表：`a1-F004`（「剥离行内代码后的散文视图」剥离机制未定义，M）、`a1-F005`（「读数三元组」vs 四项读数基数不一致，M）、`a1-F013`（feature detail/index 记 8 相位而枚举为 9，M）。
- **Checklist accountability (pass H)**：quality checklist 40 条 `- [ ] CHK###`（tags 非 `[Gap]`）；两 checklist 文件 `[Gap]` 标签 = 0；unchecked `[Gap]` 0 → `unchecked(0) + unraised(0) + undispositioned(0) = 0`。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.3 R1 · a2（9 条：C 0 / H 1 / M 4 / L 4）

- **验证**：HIGH 1 sent → confirm 1（`a2-F001`）/ downgrade 0 / reject 0。
- **C/H 处置**：`a2-F001` 已闭合（repair-r1 `62ea611af`；`r2-a2` fixed）。
- **M/L**：4 M / 4 L（全量明细 `a2-findings.md` → `r2-a2-findings.md`）。代表：`a2-F002`（「读数三元组」vs E-10 四项读数，M）、`a2-F003`（C-25 八类用例 vs 9 个 SC id 且 C-25(f)…(h) 无映射，M）、`a2-F005`（Constitution Check 行 IX 证据与设计相抵，M）。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.4 R1 · a3（11 条：C 0 / H 1 / M 5 / L 5）

- **验证**：HIGH 1 sent → confirm 1（`a3-F001`）/ downgrade 0 / reject 0。
- **C/H 处置**：`a3-F001` 已闭合（repair-r1 `62ea611af`；`r2-a3` fixed）。
- **M/L**：5 M / 5 L（全量明细 `a3-findings.md` → `r2-a3-findings.md`）。代表：`a3-F002`（C-18 漏 C-05 四个机械限定词，M）、`a3-F003`（C-05 tokenization 正则未定，M）、`a3-F004`（7 任务行 `承载` FR 列表 ≠ green-claimed clause FR 并集，M）、`a3-F005`（SC-009 无自动守卫类，M）、`a3-F006`（GATE-4 只验 SC-001…SC-005 状态行，M）。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.5 R2 · r2-a1（新增 1 条：C 0 / H 0 / M 0 / L 1；R1 闭合 fixed 2 + residue 13）

- **验证**：无新增 C/H → 不触发独立验证波。
- **R1 闭合**：fixed 2（`a1-F002`、`a1-F003`）；residue 13（MEDIUM 11：`a1-F001` + `a1-F004`…`a1-F013`；LOW 2：`a1-F014`、`a1-F015`）全部 STILL-OPEN / residue。
- **新增**：`r2-a1-F001`（LOW · inconsistency）——FR-013 L222 与 US5 #3 L151 仍写提交后无条件「仍退出 0 / 每次门禁退出 0」，未带「同日」限定；跨日提交且 `as-of ∈ [旧基线, 新提交日)` 时提交后合法报 `as-of-stale`，字面上与修复后的跨日规则冲突（FR-013 可复算判据指回 SC-005 / FR-012 Q4，冲突为措辞级且有界）。
- **终态开放（本包来源）**：CRITICAL 0 / HIGH 0 / MEDIUM 11 / LOW 3（源：R1 residue 13 + 新增 1）。

### 3.6 R2 · r2-a2（新增 0 条；R1 闭合 fixed 1 + residue 8）

- **验证**：无新增 C/H → 不触发独立验证波。
- **R1 闭合**：fixed 1（`a2-F001`）；residue 8（MEDIUM 4：`a2-F002`…`a2-F005`；LOW 4：`a2-F006`…`a2-F009`），`disposition: deferred`（repair-r1 notes 列为 Deferred 清单，本轮未触碰）。
- **修复引入复检**：`data-model.md` E-6/E-10/V-07 与 `quickstart.md` S-1 第 4 步改动与 E-7/E-9/V-10、plan、feature-ref、research 无新增矛盾（`r2-a2` 声明 0 条新发现）。
- **终态开放（本包来源）**：CRITICAL 0 / HIGH 0 / MEDIUM 4 / LOW 4（全部为 R1 residue）。

### 3.7 R2 · r2-a3（新增 4 条：C 0 / H 0 / M 2 / L 2；R1 闭合 fixed 1 + residue 10）

- **验证**：无新增 C/H → 不触发独立验证波。
- **R1 闭合**：fixed 1（`a3-F001`）；residue 10（MEDIUM 5：`a3-F002`…`a3-F006`；LOW 5：`a3-F007`…`a3-F011`）still-open（carried over）。
- **新增**（按 id 字典序）：
  - `r2-a3-F001`（MEDIUM · inconsistency）——C-04 tracked 内容改动分支中「此时提交前（基线 = `HEAD` 日期）」括号仍固定 HEAD 日期，与 C-03（文件最近内容提交 `%cs`）矛盾；HEAD 因其它文件前进时二者不同。
  - `r2-a3-F002`（MEDIUM · inconsistency）——T011 `承载 FR-…` 漏 C-17 声明的 `FR-002`（`a3-F004` 同类新实例，该类现跨 8 任务行）。
  - `r2-a3-F003`（LOW · inconsistency）——Plan-Derived Coverage row 11 owning-task 列表（`T001, T034`）与 Note 不符，GATE-3 检查由 T035 执行（`a3-F011` 同类）。
  - `r2-a3-F004`（LOW · underspecification）——C-14 `update-baseline` 显式相对 `--baseline <FILE>` 的路径解析基准未声明（只有 C-10 对 validate 声明了调用方 CWD）。
- **终态开放（本包来源）**：CRITICAL 0 / HIGH 0 / MEDIUM 7 / LOW 7（R1 residue 10 + 新增 4）。

## 4. 验证附注（Verification notes）

### 4.1 独立验证波统计

| 轮次 | sent | confirm | downgrade | reject | verdict 文件 | downgrade 率 | reject 率 |
|---|---|---|---|---|---|---|---|
| R1 | 5 | 3 | 2 | 0 | 5 份（`129-docs-evidence-gate-analyze-a1-a1-F001` / `a1-F002` / `a1-F003`、`…-a2-a2-F001`、`…-a3-a3-F001`） | 2/5 | 0/5 |
| R2 | 0 | 0 | 0 | 0 | 无（无新增 C/H，不触发验证波） | — | — |
| **合计** | **5** | **3** | **2** | **0** | 5 份 `wp/*.verdict.json` | 2/5 | 0/5 |

- 全部验证均为独立 fresh-context read-only validators；验证波覆盖全部 CRITICAL/HIGH（本线原始 HIGH 共 5 条）；MEDIUM/LOW 按 §5.5 免验证。
- **verdict 形态**：5 份 verdict 顶层均为 `verdict=pass`，唯一 check 的 `result` 为 `confirm`（3：a1-F003、a2-F001、a3-F001）或 `downgrade`（2：a1-F001、a1-F002），`severity_after` 分别为 `HIGH` / `MEDIUM`；每份均带 `evidence_supported` 与 `evidence_not_supported` 两边界字段（完整）。
- **downgrade 观测**：2/5 降级（`a1-F001`、`a1-F002`，HIGH → MEDIUM）。→ remediation advice：HIGH 抬级前先核对同文件既有 normative clarifications（Q1/Q4）与需求侧同源措辞，并把「原文未限定」的宣称范围限定在被引条款，勿外推到同文件已澄清的表述。
- **reject 观测**：0 条 → 无 Unvalidated Findings 附录条目（§4.4）。
- **验证波重试记录（环境 504s，非 finding 失败；U5 记）**：`verify-a1-F001` / `verify-a1-F002` / `verify-a2-F001` / `verify-a3-F001` 首尝试失败（环境 504s）；`-r2` 一批三成；`verify-a1-F002-r3` 成。最终 5 份 verdict 全量到位，条数与原始 HIGH 数（5）一致，无缺失。

### 4.2 downgrade 行：`a1-F001` · `a1-F002` — HIGH → MEDIUM `(validated: downgraded)`

#### `a1-F001` — HIGH → MEDIUM `(validated: downgraded)`

- **verdict 文件**：`wp/129-docs-evidence-gate-analyze-a1-a1-F001.verdict.json` · 顶层 `verdict=pass` · check `verify-a1-F001` · `result=downgrade` · `severity_after=MEDIUM`
- **原 finding**：`### a1-F001 — HIGH — underspecification`（`a1-findings.md`）· propagation_surface: `SC-009 acceptance criterion → plan/tasks → verbatim evidence (verbatim-check.txt) / implement verification`
- **处置**：未闭合（residue MEDIUM）——`r2-a1` 判 STILL-OPEN；转 implement 关注（§5）。

- **check `verify-a1-F001`** · result=`downgrade` · severity_after=`MEDIUM` · evidence_ref: .specify/specs/129-docs-evidence-gate/requirements.md:10,17,195,262,269,325,338; .specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:17-18; .specify/specs/129-docs-evidence-gate/test-evidence/verbatim-check.txt:3-15; /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/129-docs-evidence-gate/brief-requirements.md (exists, 7445 bytes)

  **evidence_supported**（逐字）:

  > FR-001 (requirements.md:195) and SC-009 (:325, Source :338) require `**Input**` to contain character-for-character substrings of 派发简报 §1 two backlog originals. The brief exists at sanctioned-temp path .specify/.tmp/sdd-loop/tmp/129-docs-evidence-gate/brief-requirements.md (main repo, 7445 bytes) and CHK001 (checklist:17) names that path. In requirements.md, grep '派发简报' returns only references (L17, L195, L262, L269, L325, L338) with no embedded copy; grep '指纹|哈希' returns 0 hits; L10 `**Input**` is one concatenated quote. No comparison-window definition exists in requirements.md: recomputation shows payload length 355 = q1(161) + '；' + q2(193), outer double quotes excluded, split at '；' (not '|'), boundaries only implicit. CHK001/CHK002 remain unchecked at checklist:17-18. The brief path is absent from the worktree's .specify/.tmp/sdd-loop/tmp/129-docs-evidence-gate/.

  **evidence_not_supported**（逐字）:

  > The claim's final clause 'After temp cleanup SC-009 is not recomputable from the spec subtree' is overstated: .specify/specs/129-docs-evidence-gate/test-evidence/verbatim-check.txt is git-tracked (commit 1a4f85e7b) inside the spec subtree and embeds both quote texts verbatim (L7 chars=161, L9 chars=193) plus input_payload_chars=355 (L5); recomputation confirms q1 and q2 are substrings of **Input** and payload == q1 + '；' + q2. Thus the substring/char-count check IS recomputable from the spec subtree; what is not independently verifiable after temp cleanup is that the embedded strings equal the brief §1 originals (authoritative copy gone), and requirements.md itself never normatively declares the compared slice boundary nor names verbatim-check.txt as a durable anchor. Also, the claim's self-flagged cross-domain uncertainty ('whether test-evidence/verbatim-check.txt embeds the originals was not read/verified') is now verified: it does embed them. Verifier cannot observe future temp cleanup behavior or whether later stages re-verify against the brief.


#### `a1-F002` — HIGH → MEDIUM `(validated: downgraded)`

- **verdict 文件**：`wp/129-docs-evidence-gate-analyze-a1-a1-F002.verdict.json` · 顶层 `verdict=pass` · check `verify-a1-F002` · `result=downgrade` · `severity_after=MEDIUM`
- **原 finding**：`### a1-F002 — HIGH — inconsistency`（`a1-findings.md`）· propagation_surface: `SC-002 / SC-005 acceptance criteria → FR-013 end-to-end guard → gate-then-commit implementation`
- **处置**：已闭合（降级后 MEDIUM）——repair-r1 `62ea611af` 重写 requirements L185/L204/L221/L266/L321/L345/L348；`r2-a1` 判 fixed；残留无条件下措辞另立 `r2-a1-F001`（LOW）。

- **check `verify-a1-F002`** · result=`downgrade` · severity_after=`MEDIUM` · evidence_ref: .specify/specs/129-docs-evidence-gate/requirements.md:204 (FR-004), :221 (FR-012 Q4), :266 (A-05), :102 (US2 #4), :185 (Edge Case), :318 (SC-002), :321 (SC-005), :345 (Clarifications Q1), :348 (Clarifications Q4), :209/:210 (FR-006/FR-007), :346 (Q2)

  **evidence_supported**（逐字）:

  > L204 FR-004 defines the untracked as-of baseline as HEAD commit date (`git log -1 --format=%cs HEAD`) and contains the sentence '对同一工作树内容，门禁（提交前）与提交后复跑的读数 MUST 一致（同日提交不翻转）'. L321 SC-005 says '提交 → 提交后复跑退出 0' with no date precondition; L318 SC-002 also carries no date precondition. L209 FR-006/Q2 L346 classify a file's first commit as a content-change commit, and L210 FR-007 sets the tracked baseline to the latest non-pointer-only commit date. Therefore the arithmetic holds: with HEAD=2026-12-10 and an untracked doc `as-of 2026-12-10`, pre-commit baseline is 2026-12-10 (fresh, pass); after a 2026-12-16 commit the tracked baseline becomes 2026-12-16 and `as-of 2026-12-10` reports `as-of-stale` — a flip caused solely by the commit. Grep confirms '同日提交不翻转' occurs at L204, L221, L266, L348 and '跨日' at L185, L221, L266, L348.

  **evidence_not_supported**（逐字）:

  > The claim that FR-004 'states unconditionally' is overstated: L204's own MUST sentence carries the parenthetical '（同日提交不翻转）', and normative clarifications already scope the no-flip guarantee to same-day commits (L345 Q1 '同日提交后（tracked，最近内容提交日为同日）读数一致'; L348 Q4 '同日提交不翻转（提交前基线 = HEAD 日期，提交后基线 = 同一日期），跨日按既有 as-of 语义（as-of 早于新基线 → as-of-stale）'; L266 A-05; L185 edge case; L102 US2 #4 '（同日）'). SC-002 L318 makes no post-commit rerun claim at all, so citing it as a universal post-commit-consistency claim is an overreach; the unqualified wording is confined to FR-004's main clause and SC-005 L321. The verifier cannot observe implementation/tests (requirements stage only), so the flip exists only at spec-text/arithmetic level and whether SC-005 fails depends on fixture date construction. Because the inconsistency is locally resolvable from the same document's normative Q1/Q4 clarifications and only triggers on cross-day commits with as-of in [HEAD date, commit date), HIGH is exaggerated; suggested severity MEDIUM (fix FR-004 main clause and SC-005 to state the same-day precondition explicitly).


### 4.3 Confirmed C/H validator evidence boundaries（逐字，按口径 §5.5）

按 `references/validation-and-report.md` §5.5「Every validated row carries the validator's `evidence_supported` / `evidence_not_supported` boundary verbatim」：以下 3 条确认 HIGH 的边界逐字取自对应 verdict 文件的 `checks[]`。

#### `a1-F003` — verdict `pass` · 129-docs-evidence-gate-analyze-a1-a1-F003.verdict.json

- **check `a1-F003-c1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/129-docs-evidence-gate/requirements.md:215,216-217,226,243,265,267,349; .specify/specs/129-docs-evidence-gate/checklists/requirements-quality-2026-12-16.md:56; skills/external/create-docs/references/engine-invocations.md:20-23

  **evidence_supported**（逐字）:

  > requirements.md:215 (FR-009) 明文规定豁免/基线的存储形态与匹配 MUST 由 docs-utils.py 及其随技能分发的引用文档 `skills/external/create-docs/references/engine-invocations.md` § Validate “拥有并成文”，并给出具体 schema（`docs/.speckit/validate-baseline.json`、顶层 `entries` 数组、条目 `kind`/`path`/`detail`/`note`）与精确多重集匹配规则；requirements.md:216-217 (FR-010/FR-011) 规定生命周期与输出/CLI 契约，Q3/A-04 (L265、L347) 将存储形态/schema 成文落点写为 docs-utils 侧（`--help` + engine-invocations.md § Validate）；requirements.md:226 (FR-014) 首句把“validate 引擎、豁免/基线存储形态与旗标”归 docs-utils.py 及其技能引用文档 engine-invocations.md § Validate（`--help` 为旗标词表 owner），同一句尾句又写“既有 owner 页（如 `skills/external/create-docs/SKILL.md` 与引用文档）只允许必要的指针加法”；requirements.md:243（显式排除项）写“`expression-gates.md` 之外的 owner 页仅允许必要的指针加法”；requirements.md:267 (A-06) 与 L349 (Q5) 重述存储形态/schema/旗标/身份/生命周期归 engine-invocations.md § Validate，且 Q5 仅点名 `SKILL.md` 限必要指针加法；checklist L56 (CHK025) 处于未勾选状态且其措辞复述“expression-gates.md 之外的 owner 页只允许必要的指针加法”。现文 engine-invocations.md L20-23 § Validate 仅陈述 finding kinds，不含基线 schema/字段，因此在该文件成文新 schema/字段只能是实质性内容新增，不是指针加法。两条规范性条款对同一文件施加互斥编辑面，且直接限定 plan 编辑范围与 SC-010 (requirements.md:326 绑定 plan.md § Expected Artifact Set) 的允许差异集，claim 成立。

  **evidence_not_supported**（逐字）:

  > FR-010/FR-011 正文（requirements.md:216-217）本身未点名 engine-invocations.md；“生命周期/旗标归该文档”的归属实际来自 FR-014 首句与 Q5/A-04 (L226、L265、L349)，claim 开头的并列归属表述略有压缩。claim 关于 plan 编辑范围与 SC-010 允许差异集受影响的部分是条件性推论：本次未读取 plan.md（不在所引证据范围），无法确认 plan 已实际越界或 SC-010 已失败。此外 Q5 L349 可被读作已把意图裁定为 engine-invocations.md 可实质性成文（指针限制仅及 SKILL.md），故残余的 FR-014 L226 尾句与 L243 属未修订的冲突表述而非行为不确定；条款保留在 MUST 文本中仍构成可判定的规范冲突，但“以 Q5 覆盖旧句”还是“旧句仍约束”需编排/规格层裁定，证据本身不能替其定论。


#### `a2-F001` — verdict `pass` · 129-docs-evidence-gate-analyze-a2-a2-F001.verdict.json

- **check `a2-F001-evidence-recheck`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/129-docs-evidence-gate/data-model.md:143 (V-07); :74 (E-7 note); :71-73 (E-7 kind/path/detail); :93 (E-9 added); :146 (V-10); :65 (E-6 schema_closed)

  **evidence_supported**（逐字）:

  > data-model.md:143 V-07 原文「基线文件顶层/条目 schema 闭合校验：缺失、多键、空串、错误类型 → exit 2 + stderr 错误、无成功 JSON」，其中「空串」未限定字段；同文件 :71-73 将 kind/path/detail 定义为「非空字符串」，:74 明确 note 为「字符串，可为空串」；:93 E-9 规定 added 的 note 取 --note 或 ""；:146 V-10 规定新增条目 note = --note 或 ""。另 :65 E-6 schema_closed 的闭合校验只列「缺失/多余/类型错误 → 输入错误退出 2」而未列空串，进一步印证 V-07 的无限定「空串」与 note 合法空串取值在字面上互斥，且将「空串」限定到 kind/path/detail 三项与 E-7:71-73 的定义一致。claim 引用的 grep 行号（:74/:93/:143/:146）与原文逐条复算一致。

  **evidence_not_supported**（逐字）:

  > 未运行或读取任何实现引擎（docs-utils.py 等），「刚由 update-baseline 写出的基线再交给 validate --baseline 会因空串被 exit 2 拒绝」是由字面规则推导的后果而非实测运行时行为；data-model.md 文本本身未显式说明 V-07 的「空串」是指字段值还是空文件内容（claim 采用字段值这一在 schema 闭合语境下最自然的读法）；finding 不涉及也无法从被引工件观察到实现层的实际校验逻辑。


#### `a3-F001` — verdict `pass` · 129-docs-evidence-gate-analyze-a3-a3-F001.verdict.json

- **check `a3-F001-c1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md:14,15,20; .specify/specs/129-docs-evidence-gate/contracts/expression-gates-wiring.contract.md:15; .specify/specs/129-docs-evidence-gate/requirements.md:185,221,266,348

  **evidence_supported**（逐字）:

  > The cited texts support the claim. evidence-face.contract.md:14 (C-03) defines tracked baseline as the path's most recent content commit `%cs`; :15 (C-04) defines untracked baseline as HEAD commit date and states the parity MUST only as "同一工作树内容下提交前（基线 = HEAD 日期）与同日提交后（基线 = 最近内容提交日）的读数 MUST 一致…不因提交动作翻转" with no definition of 同日 and no 跨日 clause (keyword 跨日=False); :20 (C-05 保守条款) requires a content commit to advance the baseline and an earlier as-of to report as-of-stale, and counts a file's first commit as a content commit. expression-gates-wiring.contract.md:15 (C-19) states the unconditional four-item equality "提交前与提交后的四项读数全部相同" followed by "同日提交不翻转，跨日按既有 as-of 语义" without naming the day axis. requirements.md:185 confirms stale iff as-of < baseline (equal is fresh). Arithmetic reproduces the counterexample: HEAD 2026-12-10 + untracked doc as-of 2026-12-15 read pre-commit → baseline 2026-12-10 → fresh/pass/exit 0; same content committed 2026-12-16 → baseline (first content commit %cs) 2026-12-16 → 2026-12-15 < 2026-12-16 → as-of-stale/exit 1, and the same flip occurs for a tracked file with an uncommitted content change (pre-commit baseline = previous content commit date). So under the natural reading 同日 = gate-read day == commit day (read and commit both 2026-12-16), C-04/C-19 parity and C-03/C-05 advancement are mutually unsatisfiable whenever old baseline date <= as-of < commit date, and neither C-04 nor C-19 states the resolving precondition (HEAD day == commit day, or as-of == commit day).

  **evidence_not_supported**（逐字）:

  > Not fully supported: "同日 has no defined day-axis referent" is overstated across all artifacts — requirements.md:348 (Clarifications Q4) carries the parenthetical "（提交前基线 = HEAD 日期，提交后基线 = 同一日期）", which expresses the intended baseline-equality reading (HEAD-commit day == new commit day), although it is absent from FR-012 (requirements.md:221), A-05 (:266), data-model.md:107, quickstart.md:19 and both contracts, and it does not fix a calendar-day label or resolve the read-day reading. Also the claim's "cannot be satisfied" is conditional: under the baseline-equality reading (or when as-of is outside [old baseline date, commit date)) C-03/C-04/C-05/C-19 are mutually consistent, so this is an under-specified/ambiguous MUST contradiction rather than an impossibility under every reading; the "only if" enumeration omits the trivial agreement when as-of < HEAD date or as-of >= commit date. No runtime behavior was observed: this is a read-only text-level contract check (implementation is not part of the cited evidence). HIGH retained: normative contradiction between MUST clauses on a core acceptance criterion (SC-002/SC-005 reading parity vs baseline advancement) that can flip exit 0<->1 for identical working-tree content, with the resolving precondition absent from C-04/C-19 and from the formal FR/A-05 text.


### 4.4 Unvalidated Findings（附录）

- **无 reject 行**：5 份 verdict 中 reject = 0；本线无被驳回 finding，无附录条目。

## 5. 开放 M/L 清单（Open MEDIUM/LOW — 转入 implement 关注）

终态开放 M/L = **36 条（22 MEDIUM / 14 LOW）**；按来源逐轮逐包计数如下（重复项按「来源轮次」计一次；明细全文见各 findings 文件，本表不复制正文）。

| 来源轮次 · 包 | 终态开放 M | 终态开放 L | 小计 | 代表性 id / 一句话 | 全量明细指针 |
|---|---|---|---|---|---|
| R1 · a1（residue） | 11 | 2 | 13 | `a1-F001`（SC-009 派发简报引文无耐久锚/比较窗口，M，downgraded）；`a1-F004`（散文视图剥离机制未定，M）；`a1-F005`（「读数三元组」vs 四项读数，M）；`a1-F013`（feature detail/index 记 8 相位 vs 枚举 9，M）；`a1-F014`（requirements 仍记 Draft vs registry Planned，L） | `a1-findings.md` → `r2-a1-findings.md` |
| R1 · a2（residue） | 4 | 4 | 8 | `a2-F002`（「读数三元组」vs E-10 四项读数，M）；`a2-F003`（C-25 八类 vs 9 SC id 且 (f)…(h) 无映射，M）；`a2-F005`（Constitution Check 行 IX 证据与设计相抵，M）；`a2-F006`（research Q7「四项」vs 6 条 D，L） | `a2-findings.md` → `r2-a2-findings.md` |
| R1 · a3（residue） | 5 | 5 | 10 | `a3-F002`（C-18 漏 C-05 四个机械限定词，M）；`a3-F003`（C-05 tokenization 正则未定，M）；`a3-F004`（7 任务行承载 FR 漂移，M）；`a3-F005`（SC-009 无自动守卫类，M）；`a3-F006`（GATE-4 只验 SC-001…SC-005 状态行，M）；`a3-F007`（traceability 行丢 FR-005/FR-007，L） | `a3-findings.md` → `r2-a3-findings.md` |
| R2 · r2-a1（新增） | 0 | 1 | 1 | `r2-a1-F001`（FR-013 L222 / US5 #3 L151 未限定「仍退出 0」，L） | `r2-a1-findings.md` |
| R2 · r2-a2（新增） | 0 | 0 | 0 | — | `r2-a2-findings.md` |
| R2 · r2-a3（新增） | 2 | 2 | 4 | `r2-a3-F001`（C-04 tracked 分支「提交前（基线 = HEAD 日期）」仍钉 HEAD，M）；`r2-a3-F002`（T011 漏 FR-002，M）；`r2-a3-F003`（coverage row 11 owner 列表，L）；`r2-a3-F004`（C-14 相对 `--baseline` 解析基准未定，L） | `r2-a3-findings.md` |
| **合计** | **22** | **14** | **36** | 全量明细见 6 份 findings 文件（`test-evidence/analyze/*-findings.md`） | — |

- **开放 id 全量索引**：M（22）= `a1-F001`, `a1-F004`, `a1-F005`, `a1-F006`, `a1-F007`, `a1-F008`, `a1-F009`, `a1-F010`, `a1-F011`, `a1-F012`, `a1-F013`, `a2-F002`, `a2-F003`, `a2-F004`, `a2-F005`, `a3-F002`, `a3-F003`, `a3-F004`, `a3-F005`, `a3-F006`, `r2-a3-F001`, `r2-a3-F002`；L（14）= `a1-F014`, `a1-F015`, `a2-F006`, `a2-F007`, `a2-F008`, `a2-F009`, `a3-F007`, `a3-F008`, `a3-F009`, `a3-F010`, `a3-F011`, `r2-a1-F001`, `r2-a3-F003`, `r2-a3-F004`。
- **residue 行 disposition（R1 仍开 M/L = 31 条：20 M / 11 L）**：全部 **`deferred`（具名延后）**——`repair-r1-notes.md` § Deferred 逐条列名（unverified MEDIUM/LOW; not blocking this repair）；R2 各包复判仍开（`r2-a2` residue 行显式 `disposition: deferred`；`r2-a1` / `r2-a3` 记为 STILL-OPEN residue），carried over 至 implement 关注。
- **口径说明**：R1 原始检测 M/L = a1 10/2 + a2 4/4 + a3 5/5 = 19 M / 11 L；`a1-F001` / `a1-F002` 由 HIGH downgrade 为 MEDIUM（不改变原始 M/L 计数，两者之后：`a1-F001` 仍开、`a1-F002` 由 R2 关闭）；R2 新增 2 M / 3 L → 终态 22 M / 14 L = 36。
- 代表项均为 implement 前建议顺手闭合的 MEDIUM/LOW；口径 §7：LOW/MEDIUM only → proceed with suggestions。

## 6. Coverage Summary

| 核对项 | 读数（可由输入复算） | 结论 |
|---|---|---|
| 需求制品 | `requirements.md`：20 FR / 10 SC（5 final + 5 supporting）/ 21 Given-When-Then 场景 / 14 Edge Cases / 16 Assumptions / 8 RS / 6 EP / 7 Clarification Q 行；0 占位符；20/20 FR 有 `可复算判据`；10/10 SC 有 `证据指针`；每 FR 被 ≥1 SC 引用；`validate-requirements.py` status ok，0 error / 0 warning，352 lines / 30 definition rows / 0 shared strings | 结构完整 |
| 契约 | 4 份 / 28 clauses `C-01`…`C-28`（每 id 恰一次，各带 `(FR…; SC…)` 标注）；FR union = `FR-001`…`FR-020`（20/20）；SC union = `SC-001`…`SC-010`（10/10）；每文件 `FR 覆盖` 头 = 该文件 clauses 的 FR 并集（4/4）；`feature-ref.md` FR→条款映射覆盖 28/28 | 闭合（traceability 行 2 处 FR 漂移记 `a3-F007` LOW） |
| 条款覆盖核算（只读复算，未传 `--freeze`） | `account-clause-coverage.py .specify/specs/129-docs-evidence-gate`：status ok；claimed clauses 28；FR universe 20 / claimed 20 / uncovered 0；`clause-uncovered` pass（785，baseline-internal，0 beyond baseline）；`coverage-baseline-delta` pass (0)；`clause-unparsable` fail (103，corpus-wide pre-existing 同 tasks 阶段)；errors 0 / warnings 1；baseline `coverage-baseline.txt` 785 names | 闭合 |
| 任务 | 35 行 `T001`…`T035` / **9 相位（机械复算 `## Phase 1`…`## Phase 9`；registry 两载体记 8 相位 → `a1-F013` M）**；28 个 `[green: contracts/…#C-NN]` 真 claims 跨 22 行，每 clause 恰认领一次；`[P]` 7 行（T001/T002/T003/T028/T029/T032/T033）；`[blockedBy:]` 31 行全解析、无环、T006+ 传递依赖 T005；tests mode ON（tasks.md:10）；GATE-1…GATE-5（:29–33）；DoD-1…DoD-6（:18–23）；task `承载` FR union 20/20（无承载 = T002、T035）；`承载` vs green-claimed clause FR 漂移 8 行（`a3-F004` 7 + `r2-a3-F002` T011 1）；Plan-Derived Coverage 22 行（row 10 / row 11 漂移 `a3-F011` / `r2-a3-F003`） | 覆盖闭合；漂移记 M/L |
| 检查清单问责（pass H） | quality checklist 40 items `CHK001`…`CHK040`（40 未勾，非 `[Gap]` 标签）；两 checklist 文件 `[Gap]` 标签 0 条 → `unchecked [Gap] 0 + unraised 0 + undispositioned 0 = 0`；`checklists/requirements.md` 17/17 `[x]`（0 `[ ]`） | 欠账 0 |
| Repair gates（repair-r1） | `validate-requirements.py` 0 error / 0 warning；`validate-tasks.py` PASS 0/0；`pre-analyze-check` requirements / plan / tasks 均 decision=pass errors=0（advisories 37 waived=0，全部 pre-existing missing-path 类）；`decomposition-check --mode tasks` decision=proceed（fr 20，tasks 35；ceilings 120/160）；`validate-decision-tensions.py` status ok（0/0；419 lines / 3 records；六标签全 pass；channel high 0）；repair self-check greps 通过；plan-change audit `classification=declared`（5 条 PLAN-EDIT 全 minor） | 通过 |
| Zero-finding floor | 本轮非零 finding（R1 35 + R2 新增 5），不适用 floor 采样声明；R2 为全量重跑（三包声明 reuse = none） | 不适用 |

## 7. Feature Linkage Summary

| 核对项 | 读数 | 结论 |
|---|---|---|
| 注册表 `.specify/features.md` | `**Total Features**` = 121 = 121 唯一数据行；129 row at `:137`，Status `Planned`；表头与数据行同趟编辑（记录 requirements/clarify/plan/tasks 读数）；129 行记「35 任务行 / 8 相位」 | 链接在；相位计数 8 vs 9 记 `a1-F013`（M） |
| 详情 `.specify/features/129-docs-evidence-gate.md` | Status `Planned`；`Last Updated` 含 requirements/clarify/plan/tasks；Related Feature 候选 037 Implemented、069 Implemented、077/124/125 Ready for Review 与注册表行一致；detail `Related Files` 路径（11 distinct）全部存在；name/description 与索引一致 | 链接在；requirements.md 仍记 Draft → `a1-F014`（L） |
| `feature-ref.md` | FR→条款 20 行（FR-001…FR-020）；SC→证据 10 行（SC-001…SC-010）；FR→条款映射覆盖 `C-01`…`C-28` 28/28；每 FR 行条款的文件归属零错配；Mirror Obligations 4 组 source→mirror + 1 组 no-mirror 与 plan.md 路径逐字一致；镜像基线计数四文件一致（23/540/163/20/140/140 + 六条 projection ok） | 域内映射闭合 |
| 标签一致性 | contracts 与 tasks 均为 `129-docs-evidence-gate` / `129 Docs Evidence Gate（文档证据门禁）` | 一致 |
| **Feature Linkage %** | 域内可机械计算：FR→clauses 20/20（100%）· SC→evidence 10/10（100%）· 标签一致 · task `承载` FR 20/20（100%，含 8 行 attribution drift advisory） | **100%**（in-domain）；registry/detail 为 cross-domain 未作新判定 |

## 8. Constitution Alignment Issues

| 核对项 | 读数 |
|---|---|
| CRITICAL 宪法冲突 | **0 条**（本线无 CRITICAL 宪法冲突） |
| 结构读数 | plan `## Constitution Check` 26 行 I…XXVI 按序、`26/26 rows Pass`（plan.md:90）；live constitution `**Version**: 1.23.0`（Last Amended 2026-12-14） |
| a3 / r2-a3 域（in-domain check） | II / X / XIV / XV / XVII / XXI / XXV / XXVI 无新冲突；C-22（OSOT 单一定义点）、C-28（verbatim Input / scope closure / Closed-Set Claims 五要件 / writing discipline）、C-06/C-15/C-27（Script Interface Contract）、T032 对齐相应原则；registry 面（II）为 cross-domain 未作判定依据 |
| 原则 IV（Test-First） | residue `a3-F005` MEDIUM：SC-009 仅证据记录、无自动守卫类（覆盖缺口，非原则违背级 finding） |
| 原则 VII（Workflow Gates） | residue `a3-F006` MEDIUM：GATE-4 仅验 final-path SC-001…SC-005 状态行；T034 要求 SC-001…SC-010 全量块（coverage-gap） |
| 原则 IX（Framework Scope Discipline） | 无冲突：C-28/T032 禁新 daemon/service/linter/第二分类数据文件/新命令；`a2-F005`（M）为 plan 行 IX 证据措辞 vs 设计的不一致，非原则冲突 |
| 原则 XIV（OSOT） | residue `a3-F009` LOW：「六面封闭集」无指称/owner 路径；C-22 现授予 engine-invocations.md § Validate 成文面，与 C-09 一致 |
| 结论 | **Constitution Alignment Issues：0 条 CRITICAL 冲突**；无原则违背级 finding；2 条 MEDIUM 覆盖缺口（`a3-F005`、`a3-F006`）+ 1 条 LOW（`a3-F009`）已记入开放 M/L |

## 9. Unmapped Tasks

- **Unmapped Tasks = 0**：35/35 任务行均有相位归属；28 个条款各有唯一 `[green]` 任务点；task `承载` FR union = 20/20（无承载行 = T002、T035，其职责为基线冻结与闭合验证）。
- **Advisory**：`a3-F004` + `r2-a3-F002`（8 任务行 `承载` FR 列表 vs green-claimed clause FR 并集漂移，不丢 FR 覆盖）；`a3-F011`（coverage row 10 owning-task 列表与 Note 不符）+ `r2-a3-F003`（row 11 同类）；`a3-F007`（contracts traceability 行丢 FR-005 / FR-007）。均不造成未映射任务。

## 10. Systemic Observations

1. **投影副本漂移族（projection-copy drift）**：`a3-F004`（7 行 `承载` FR 列表）、`r2-a3-F002`（T011 同型 → 类扩至 8 行）、`a3-F007`（traceability 行丢 FR-005/FR-007）、`a3-F011`（coverage row 10）、`r2-a3-F003`（row 11）、`a2-F003`（feature-ref SC→证据链 C-25(f)…(h) 断开）——手写投影副本与条款标注不同步。→ 建议从 clause annotations 机械派生 traceability / `承载` 列表。
2. **修复残余措辞族（one-token-class residual）**：repair-r1 修好 3 条确认 HIGH 主句，但从属措辞残留被 R2 检出——`r2-a1-F001`（FR-013/US5 #3 未带「同日」）、`r2-a3-F001`（C-04 tracked 分支括号仍钉 HEAD 日期）、`a1-F005`/`a2-F002`（「读数三元组」vs 四项，跨 requirements/plan/data-model 声明）。→ 修复同步面应把同一语义的所有从属句与投影副本列成清单一次扫清。
3. **需求层机械边界未定族**：`a1-F004` 散文视图剥离、`a1-F006` pointer-only token 归一、`a1-F008`/`a1-F009` baseline schema/lifecycle、`a1-F012` 镜像比较面、`a1-F011` 封闭集判据、`a3-F003` C-05 tokenization 正则、`a3-F002` C-18 限定词缺失、`r2-a3-F004` C-14 相对路径解析基准。→ implement 前统一谓词可判定性检查（每条均配 unchecked CHK）。
4. **覆盖 / 门禁缺口族**：`a3-F005`（SC-009 无自动守卫类，原则 IV）、`a3-F006`（GATE-4 仅验 SC-001…005 状态行，原则 VII）、`a1-F007`（unborn-HEAD 缺 SC-002/FR-017 fixture）、`a3-F008`（C-05 保守分支无强制测试腿）、`a3-F009`（六面封闭集无指称）。→ implement 前汇总 guard/gate 断言覆盖。
5. **登记 / 元数据残留**：`a1-F013`（8 vs 9 相位）、`a1-F014`（Draft vs Planned）、`a2-F005`（行 IX 证据措辞）、`a2-F006`（「四项」vs 6 条）、`a2-F007`（M-05/M-07 无 research 锚点）、`a2-F008`（quickstart S-3 不可复算）、`a2-F009`/`a1-F015`（数据文件禁令措辞）。
6. **已证正向读数**：Decision Tensions 确定器 ok（3 records、六标签 pass、channel high 0）；26/26 Constitution Check pass；28/28 clauses 单次认领；镜像基线四文件一致；无 CRITICAL 宪法冲突。

（以上为 cluster 级观察，不抬高任何单行 severity。）

## 11. Metrics

- **Total Reqs**：20 FR + 10 SC（另 21 场景 / 14 Edge / 16 A / 8 RS / 6 EP / 7 Clarifications）。
- **Tasks**：35 行 / 9 相位 / 28 green claims（28 distinct clauses）/ DoD 6 / Gates 5。
- **Coverage %**：clauses 28/28 claimed（100%）；FR 20/20（100%）；SC→evidence 10/10（100%）；FR→clauses 100%；task `承载` FR 20/20（100%）。
- **Feature Linkage %**：in-domain 100%。
- **Finding 总量（全轮 raw）**：40 条（R1 35 / R2 新增 5）→ **CRITICAL 0 / HIGH 5 / MEDIUM 21 / LOW 14**。
- **验证后 / 修复后终态**：原始 H 5 → confirm 3（全 fixed：已闭合 3）· downgrade 2（a1-F001 仍开、a1-F002 fixed）· reject 0；R2 新增 5（M2 / L3，C0 / H0）；**终态开放 36 条 = MEDIUM 22 / LOW 14 / HIGH 0 / CRITICAL 0**。
- **终态开放类别计数**：inconsistency 14 · underspecification 12 · coverage-gap 5 · ambiguity 5 · duplication 0 · constitution 0 · feature-linkage 0。
- **验证波**：sent 5 → confirm 3 / downgrade 2 / reject 0（downgrade 率 2/5；reject 率 0/5）。
- **门读数**：R2 新增经确认 C/H = 0；前轮经确认 C/H unresolved/partially = 0 → **门判定 PASS**。
- **清单欠账**：0（`[Gap]` 0 条；requirements checklist 17/17 勾选）。

## 12. Rerun delta

### 12.1 R1（首轮）

- 无前轮基线；首轮检测 35 条（C 0 / H 5 / M 19 / L 11）；验证波 sent 5 → confirm 3 / downgrade 2 / reject 0；repair-r1 `62ea611af` 修复 3 条确认 HIGH（并顺带对齐 `a1-F002` 同日措辞；5 条 PLAN-EDIT 全 minor，audit `942980d34`）。

### 12.2 R2 vs R1（修复提交 `62ea611af` 后全量重跑）

- **修复基线**：`62ea611af`；3/3 读域被触碰（a1：`requirements.md`；a2：`data-model.md`、`quickstart.md`；a3：3 份 contract 文件）→ 按增量复检协议强制全量重跑（r2-a1 / r2-a2 / r2-a3 均声明 full rerun，reuse = none）。
- **Resolved Since Last Run（4 条）**：
  - `a1-F003`（确认 HIGH）— repair-r1：FR-014 L226（engine-invocations.md § Validate 为 owner 成文面，允许并 MUST 新增/更新基线 schema 与旗标小节；剩余 owner 页含 `SKILL.md` 只允许必要的指针加法）、显式排除项 L243、A-04 L265、A-06 L267、A-10 L271、Q5 L349；`r2-a1` 判 fixed（`grep '指针加法'` L226/243/267/271/349 无不限制 § Validate 的措辞）。
  - `a1-F002`（downgraded MEDIUM）— repair-r1：FR-004 L204 / FR-012 Q4 L221 / A-05 L266 / SC-005 L321 / Q1 L345 / Q4 L348 / Edge Case L185 定义「同日」与跨日 `as-of-stale`；`r2-a1` 判 fixed；残留无条件下措辞另立 `r2-a1-F001`（LOW）。
  - `a2-F001`（确认 HIGH）— repair-r1：V-07（data-model.md:143）空串限定 `kind`/`path`/`detail`（`note` 允许空串，与 E-7/E-9/V-10 一致）；E-6 `schema_closed`（:65）同句同步；C-09 可追溯性行对齐；`r2-a2` 判 fixed。
  - `a3-F001`（确认 HIGH）— repair-r1：日轴写入 evidence-face C-03/C-04/C-05、expression-gates C-17(b)/C-19、data-model E-10 `same_day`、requirements 最小措辞、quickstart S-1 第 4 步；`r2-a3` 判 fixed（C-04 tracked 分支残留括号另立 `r2-a3-F001` MEDIUM）。
- **New Since Last Run（5 条，全部 C0 / H0）**：`r2-a1-F001`（LOW — FR-013/US5 #3 未带「同日」）、`r2-a3-F001`（MEDIUM — C-04 tracked 分支基线括号仍钉 HEAD 日期）、`r2-a3-F002`（MEDIUM — T011 漏 FR-002）、`r2-a3-F003`（LOW — coverage row 11 owner 列表）、`r2-a3-F004`（LOW — C-14 相对 `--baseline` 解析基准未定）。
- **carried over（31 条）**：a1 13（`a1-F001` + `a1-F004`…`a1-F015`；M11 / L2）+ a2 8（`a2-F002`…`a2-F009`；M4 / L4）+ a3 10（`a3-F002`…`a3-F011`；M5 / L5）。
- **Headline**：前轮确认 HIGH 全部清零（3/3 已闭合）与 R2 复跑未见新确认 C/H（0）为两个独立陈述，本报告二者同时成立 → **门判定 PASS**。

## 13. 只读阶段证据摘录（repair-r1 gates + plan-change audit）

来源：`test-evidence/repair-r1-gates.txt`、`test-evidence/repair-r1-plan-audit.json`（均只读引用）。

| 门 | 命令 / 文件 | 读数 | 判定 |
|---|---|---|---|
| Gate 1 | `validate-requirements.py requirements.md` | `status: ok`；六项检查全 pass（id-contiguous / doc-order / ref-resolvable / marker-count / dup-id / path-marker）；352 lines / 30 definition rows / 0 shared strings；**0 error(s), 0 warning(s)**；rc=0 | 通过 |
| Gate 2 | `validate-tasks.py tasks.md` | **PASS** — 0 error(s), 0 warning(s)；rc=0 | 通过 |
| Gate 3 | `pre-analyze-check.py --stage {requirements, plan, tasks}` | **decision=pass** ×3；errors=0；advisories=37；waived=0（全部 expected missing-path：`docs/.speckit/validate-baseline.json` 消费项目运行时数据路径、`tests/contract/test_docs_evidence_gate.py` implement 交付物）；rc=0 | 通过 |
| Gate 4 | `decomposition-check.py --mode tasks` | **decision=proceed**；`measured: {fr_count: 20, task_count: 35, fr_ceiling: 120, task_ceiling: 160}`；reasons `[]`；rc=0 | 通过 |
| Gate 5 | `validate-decision-tensions.py --spec … --json` | `status: ok`；errors 0 / warnings 0；六标签（dtr-anchor / dtr-section-missing / dtr-record-incomplete / dtr-tension-id / dtr-rejected-form / expected-sacrifice-unmapped）全 pass；scanned 419 lines / 3 records；channel `{value_domain: HIGH-or-0, high: 0}`；findings `[]`；rc=0 | 通过 |
| Gate 6 | repair self-check greps | `读数三元组` 2；owner 成文面命中 8；V-07 行含「`note` 允许空串，与 E-7/E-9/V-10 一致」；C-04/C-19 命中 7 | 通过 |
| Plan-change audit | `repair-r1-plan-audit.json` | base `4f63659c8ac0…` → head `62ea611afc5c…`；plan_owned = plan.md / data-model.md / contracts / quickstart.md / research.md / feature-ref.md；touched_paths 5（contracts ×3、data-model.md、quickstart.md）；uncommitted_paths `[]`；declaration_lines 5 条，全部 `PLAN-EDIT … 分类=minor`；`undeclared: false`；`classification: declared`；diff_stats 5 文件（+4/-4、+3/-3、+2/-2、+3/-3、+2/-2） | 已声明（declared） |
| 提交 | `62ea611af` / `942980d34` | `62ea611af`：8 files，+161/-27（6 个规格制品 + repair-r1-gates.txt + repair-r1-notes.md）；`942980d34`：`repair-r1-plan-audit.json` 1 file | 已落盘 |

## 14. 只读声明、输入质量记录与限制

- **写面**：本文件（`.specify/specs/129-docs-evidence-gate/test-evidence/analyze/merged-report.md`）与 `.specify/specs/129-docs-evidence-gate/test-evidence/analyze.jsonl`（E3 `stage-status` 行）；另按「Wrap-up 记账例外」写 run-determination / exec-quant / feedback 记录与 close-out receipt。未修改任何 findings / verdict / repair 记录 / repair gates 输入；未提交、未 push、未派发子代理、未加载驱动技能、未写状态脊、未改 tracked 文件。
- **输入清单披露**：findings 6 份（R1 3 + R2 3）；repair 记录 3 份（`repair-r1-notes.md` / `repair-r1-gates.txt` / `repair-r1-plan-audit.json`）；verdict 5 份（`wp/129-docs-evidence-gate-analyze-a1-a1-F001/F002/F003`、`…-a2-a2-F001`、`…-a3-a3-F001`），与派发描述「5 份」一致，无缺失、无多余。
- **输入质量记录**：
  - findings 6 份异常行：2 份带显式 `ANOMALY: 未发现异常`（`a3-findings.md`、`r2-a3-findings.md`）；1 份带 `fast-fail: 未发现异常`（`r2-a2-findings.md`）；`a1-findings.md`、`a2-findings.md`、`r2-a1-findings.md` 未单列异常行，文件内亦未记录异常。
  - `r2-a1` / `r2-a2` 复述 R1 finding id 的条目为 closure ledger / residue 行（非新声明）；按「先声明先得」，R1 定义保留，`r2-*` 指针指向状态副本；跨包新声明重复 id = 0。
  - 机械复算校正（归并者读数，如实披露）：`tasks.md` 相位头 = **9**（`## Phase 1`…`## Phase 9`；registry 两载体记 8 → `a1-F013`）；`[blockedBy:]` 任务行 = **31**（R1 `a3` 记 23 为低计，R2 `r2-a3` 记 31 与复算一致，采用 31）；`[P]` 任务行 = 7（T001/T002/T003/T028/T029/T032/T033）；data-model `E-` 11 / `I-` 10 / `V-` 14；`[green]` claims 28；task `承载` FR union 20/20。
  - 5 份 verdict 顶层 `verdict=pass`，`checks[0].result` 为 LITERAL `confirm` / `downgrade`（非 prose 形态）；所有两边界字段均为完整单行字符串，已逐字承载于 §4.2 / §4.3。
  - 验证波重试记录（环境 504s，非 finding 失败；U5 记）：`verify-a1-F001` / `verify-a1-F002` / `verify-a2-F001` / `verify-a3-F001` 首尝试失败；`-r2` 三成；`verify-a1-F002-r3` 成。
  - 归并者调用记录（纠正类，已披露）：run-determination 首次调用误带一个未声明旗标，被引擎以参数错误拒绝（未落盘任何记录）；随即以规范参数重跑并落盘 `20261216T090558Z` 记录。
- **限制**：各包 read domain 为文件级互斥，cross-domain 事项仅作提及、未作判定依据；M/L 未经独立验证（按 §5.5 免验）；VERDICT / findings 的原始判定与严重级未被本归并改写；本阶段为只读阶段，未运行任何测试（E3 `status=not-run-docs-only`）；覆盖核算为归并者只读复算一次（未传 `--freeze`）。

---

_归并完成：2026-12-16 · stage-integrator · 输入 counts: findings 6 份 / repair 记录 3 份 / verdict 5 份 · 写面 2 文件（merged-report.md + analyze.jsonl）+ wrap-up 记账与本收据_
