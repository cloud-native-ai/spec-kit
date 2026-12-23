# analyze 合并报告 — 133-loop-state-recovery

- **Line / stage**: `133-loop-state-recovery` / `analyze`（2 轮回环：R1 检测 + 独立验证 + repair-r1 → R2 全量重跑；stage-integrator 确定性归并）· run `r20261218T024000Z-133a` · 2026-12-18
- **归并**: stage-integrator 确定性归并 · 本报告为唯一分析报告产出（E3 行见 `test-evidence/analyze.jsonl`）
- **归并规则**: 轮次时间序 `R1 → R2` → 包序 `a1 → a2 → a3`；节内按 finding id 字典序；跨包重复 id 先声明先得（保留指针指向被抑制副本）。**跨包新声明重复 id 实测 = 0**（91 个 finding 定义 id 全轮唯一：R1 47 + R2 44；R2 文件中对 R1 id 的重复出现均为 closure ledger / carried-over 映射行，以 R1 为先声明，指针指向 `r2-*` 的状态副本）。
- **输入 findings（6 份，全部只读）**: `test-evidence/analyze/a1-findings.md` · `a2-findings.md` · `a3-findings.md` · `r2-a1-findings.md` · `r2-a2-findings.md` · `r2-a3-findings.md`
- **输入修复记录 / 门读数（2 份，全部只读）**: `test-evidence/repair-r1.md` · `test-evidence/repair-r1-gates.txt`
- **输入 verdict（10 份，全 `confirm`）**: `wp/133-loop-state-recovery-a1-a1-F001.verdict.json` … `…-a1-a1-F004…`、`…-a2-a2-F001…`、`…-a3-a3-F001…` … `…-a3-a3-F005…`
- **修复提交**: `1bfd5b04a`（repair-r1：10 条确认 C/H 联合修复，10 files，+230/-57）· R1 前 base = `dc538ccd9` · plan_commit = `2aecb274f` · approved_baseline（rebaseline 后）= `1bfd5b04a`
- **四态词表归一**: `fixed` / `resolved` → **已闭合**；`partially` / `partially-resolved` → **部分**；`open` / `still-open` / `unresolved` → **未闭合**；`deferred`（具名延后）→ **具名延后**；`reject` 单列附录（本线 reject = 0）。
- **归并原则**: 不改变任何输入包内的判定、严重级与四态原文；只做归并、计数与门读数；全部计数可由上述输入逐条复算。

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 | 包（派发顺序） | 新增 C | 新增 H | 新增 M | 新增 L | 前轮 C/H 四态（归一为 已闭合 / 部分 / 未闭合 / 具名延后） | 独立验证波 sent / confirm / downgrade / reject | 修复提交 |
|---|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 2 | 8 | 23 | 14 | n/a（首轮检测） | 10 / 10 / 0 / 0 | `1bfd5b04a`（repair-r1：10 条确认 C/H 联合修复；5 路径 PLAN-EDIT 全 minor） |
| R2 | r2-a1 → r2-a2 → r2-a3 | 0 | 0 | 25 | 19 | **已闭合 10 · 部分 0 · 未闭合 0 · 具名延后 0**（R1 经确认 C/H 10：a1-F001…a1-F004、a2-F001、a3-F001…a3-F005 全 已闭合） | 0 / 0 / 0 / 0（无新增 C/H，不触发验证波） | 无新修复提交（HEAD 保持 `1bfd5b04a`） |

**逐包新增计数（检测原始读数，可由各 findings 文件复算）**

| 轮次 | 包 | C | H | M | L | 合计 |
|---|---|---|---|---|---|---|
| R1 | a1 | 0 | 4 | 14 | 3 | 21 |
| R1 | a2 | 0 | 1 | 4 | 4 | 9 |
| R1 | a3 | 2 | 3 | 5 | 7 | 17 |
| R2 | r2-a1 | 0 | 0 | 16 | 5 | 21 |
| R2 | r2-a2 | 0 | 0 | 4 | 6 | 10 |
| R2 | r2-a3 | 0 | 0 | 5 | 8 | 13 |
| **合计** | 6 包 | **2** | **8** | **48** | **33** | **91** |

- **全轮合计** 91 条 finding 定义（R1 47 / R2 44）；新增原始 C 2 / H 8 / M 48 / L 33。
- **10 条原始 C/H 的验证后分解**：sent 10 → confirm 10（a3-F001、a3-F002 → CRITICAL；a1-F001…a1-F004、a2-F001、a3-F003…a3-F005 → HIGH）· downgrade 0 · reject 0 → **经确认 C/H 共 10 条**（全在 R1；R2 新增 C/H = 0）。
- **验证波合计**：sent 10 / confirm 10 / downgrade 0 / reject 0（downgrade 率 0/10；reject 率 0/10）；R2 无新增 CRITICAL/HIGH → 无验证波。
- **前轮 C/H 四态口径**：仅统计「经确认 C/H」（validator `confirm` 保留原严重级；本线无 downgrade）。R2 行统计 R1 经确认 C/H 10 条在 R2 判定时的状态：10/10 已闭合。
- **修复提交**：`1bfd5b04a`（repair-r1，本线唯一修复提交）；R1 前 base = `dc538ccd9`；`plan_commit` = `2aecb274f`；rebaseline 后 `approved_baseline` = `1bfd5b04a`。

## 2. 最终门判据读数（Final gate reading）

| 判据 | 读数 | 判定 |
|---|---|---|
| ① R2 新增经确认 CRITICAL/HIGH = 0 | R2 检测新增 C 0 / H 0（r2-a1 0/0/16/5 · r2-a2 0/0/4/6 · r2-a3 0/0/5/8）→ 无 C/H 可验证，经确认 C/H = **0** | **通过** |
| ② 全部前轮经确认 C/H（10 条：`a1-F001`…`a1-F004`、`a2-F001`、`a3-F001`…`a3-F005`）R2 判定为 已闭合 | 四态：**已闭合 10 · 部分 0 · 未闭合 0 · 具名延后 0** → unresolved/partial = **0** | **通过** |

**门判定：PASS**。

- 两条读数为真且互不替代（rerun-delta 纪律）：① **新检出干净的复跑**——R2 新增经确认 C/H = 0（三个包均无新增 C/H）；② **前轮账已清零**——R1 10 条经确认 C/H 全部有闭合证据（R2 findings 闭合核对表 + repair-r1 `1bfd5b04a`）。
- **R2 findings 闭合核对表（门判据②的证据）**：
  - `r2-a1-findings.md` § "R1 confirmed C/H closure check (round 2 mandatory)"：`a1-F001`、`a1-F002`、`a1-F003`、`a1-F004` 四行均 `已闭合`（各带当前制品位置证据）。
  - `r2-a2-findings.md` § "R1 经确认 C/H 闭合核对表"：`a2-F001` 一行 `**已闭合**`（`data-model.md:72,82,145-146,221`；`research.md:146,148`）。
  - `r2-a3-findings.md` § "R1 confirmed C/H closure table (a3-F001…a3-F005)"：`a3-F001`、`a3-F002`、`a3-F003`、`a3-F004`、`a3-F005` 五行均 `已闭合`（各带当前制品位置证据）。

**R1 经确认 C/H 闭合核对（10/10 已闭合）**

| R1 经确认 C/H | 严重级 | R2 判定 | R2 闭合核对表指针 | repair-r1 `1bfd5b04a` 闭合证据（摘） |
|---|---|---|---|---|
| `a1-F001` | HIGH | 已闭合 | `r2-a1-findings.md` § R1 confirmed C/H closure check | `requirements.md:210`（`**Input**` 载荷 = 两条 `**Input**` 字段行原文）、`:174`、`:347`、`:359`；`checklists/requirements.md:42` |
| `a1-F002` | HIGH | 已闭合 | `r2-a1-findings.md` § R1 confirmed C/H closure check | `requirements.md:347`（五要件：基线 hash、比较单元、允许差异集、补集+结构不变量、推翻条件+可复算命令）、`:359`；`checklists/requirements.md:18` |
| `a1-F003` | HIGH | 已闭合 | `r2-a1-findings.md` § R1 confirmed C/H closure check | `requirements.md:226`、`:230`、`:228`、`:120`、`:188`、`:292`、`:341` 统一「重分类后的裁决动作」读法；`:404` Clarifications addendum |
| `a1-F004` | HIGH | 已闭合 | `r2-a1-findings.md` § R1 confirmed C/H closure check | `requirements.md:214`（FR-002）与 `:187`（Edge Cases）同一读法：两键 MUST 缺席（不得为 `none`、无残留证据字段） |
| `a2-F001` | HIGH | 已闭合 | `r2-a2-findings.md` § R1 经确认 C/H 闭合核对表 | `data-model.md:72`（⑨ attempt 已知前提 + 未知降级 `retry(attempt-unknown)`）、`:82`（numeric string）、`:145-146`（E-12）、`:221`（V-14）；`research.md:146,148` |
| `a3-F001` | CRITICAL | 已闭合 | `r2-a3-findings.md` § R1 confirmed C/H closure table | `contracts/compatibility-and-tests.contract.md:34`（C-70 两检查点 + owner 指针 + `gitignore-gate.py`）；`tasks.md:84`、`:37`（GATE-6）、`:146`、`:226`、`:297`、`:301`、`:313` 及 9 个 `notes/` 写入行 |
| `a3-F002` | CRITICAL | 已闭合 | `r2-a3-findings.md` § R1 confirmed C/H closure table | `tasks.md:19`（DoD-1 行内 `<!-- deferred: reason -->` + grep 等式）、`:34`（GATE-3 `[~]` 计数=行内标记计数）、`:313`（T052） |
| `a3-F003` | HIGH | 已闭合 | `r2-a3-findings.md` § R1 confirmed C/H closure table | `contracts/interruption-forms.contract.md:10`（C-51 存活证据仅 pid_alive / heartbeat_fresh；watchbeat_fresh 为 065 SN-34 驱动者存在条件）；`tasks.md:175`、`:177`；`research.md` R-07 |
| `a3-F004` | HIGH | 已闭合 | `r2-a3-findings.md` § R1 confirmed C/H closure table | `contracts/recovery-program.contract.md:14`（C-23）、`:22`（C-28）、`:57`（C-48 新增 `path-out-of-stage`/`unmerged-entries`/`attempt-unknown`；`missing-context` 扩展）、`:21`、`:40`；`tasks.md:220`、`:226`、`:244` |
| `a3-F005` | HIGH | 已闭合 | `r2-a3-findings.md` § R1 confirmed C/H closure table | `contracts/recovery-program.contract.md:20`（C-26：dry-run 与 `--apply` 均 `refused(window-unknown)` exit 1 零写）、`:11`、`:12`、`:14`；`tasks.md:219`、`:225` |

- **非经确认 C/H 但已闭合的附注**（不计入门判据②）：`a2-F007`（R1 MEDIUM）经 repair-r1 把 `spine_recovery_attempt` 值域改写为 numeric string 后由 `r2-a2` 判 已闭合；`a3-F010`（R1 MEDIUM，T045 backup carrier）经 repair-r1 改为 git 恢复/受制裁根副本后由 `r2-a3` 列 Resolved since last run；`a1-F006`（R1 MEDIUM）由 `r2-a1` 复核重裁为非缺陷并撤下（FR-006 "三条规则与调用点" 读作规则 (a)–(c) + 调用点 (d)，与 SC-008 四项一致）。
- **非门阻塞项**：R2 终态开放 M/L = **44 条（25 MEDIUM / 19 LOW）**，见 §5；口径 §7「LOW/MEDIUM only → proceed with suggestions」，转 implement 关注。

## 3. 逐轮 × 包归并明细

### 3.1 主表：经确认 CRITICAL/HIGH（10 条，全部已闭合）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Disposition |
|---|---|---|---|---|---|---|
| a1-F001 | inconsistency | `plan → tasks / implementation (SC-010 verbatim-check & acceptance)` | HIGH `(validated: confirm)` | `requirements.md:10-11,174,210,347`; `checklists/requirements.md:42` | `**Input**` 载荷边界未定义（第二条原文位于 `**Input (follow-up, same commission, verbatim)**` 标签行），SC-010 逐字符比对判读不可唯一决定。 | **已闭合** — repair-r1 `1bfd5b04a`：FR-001 定义 `**Input**` 载荷 = 两条 `**Input**` 字段行原文（含标签前缀与引号）；US6-3/SC-010 引用同一定义；`checklists/requirements.md:42` 对齐；`r2-a1` 闭合核对表 已闭合 |
| a1-F002 | inconsistency | `plan → tasks / implementation (SC-010 acceptance & change-set audit)` | HIGH `(validated: confirm)` | `requirements.md:347,359,59`; `checklists/requirements.md:18` | SC-010 包含性声明缺基线参照物/比较单元/允许差异集/推翻条件（闭环五要件缺陷），checklist l.18 虚绿。 | **已闭合** — repair-r1 `1bfd5b04a`：SC-010 按闭环五要件重写（基线 hash `3ee961a1…`、比较单元、允许差异集 = EAS ∪ 规格子树证据类、补集+结构不变量、推翻条件+可复算命令）；Source :359 重复；`checklists/requirements.md:18` 对齐；`r2-a1` 已闭合 |
| a1-F003 | inconsistency | `plan → tasks / implementation (CLI flag validation, action ladder, SC-004)` | HIGH `(validated: confirm)` | `requirements.md:226,230,120,188,401` | `--salvage` 合法性条款循环冲突（FR-007 仅当裁决动作 `resume` 合法；FR-009/US3-3 在唯一需 salvage 场景 pre-flag 动作为 `retry`）。 | **已闭合** — repair-r1 `1bfd5b04a`：统一单一读法「重分类后的裁决动作」；FR-007/FR-008/FR-009/US3-3/Edge/A-09/SC-004 对齐；Clarifications 追加 dated addendum（l.404）；`r2-a1` 已闭合 |
| a1-F004 | inconsistency | `plan → tasks / implementation (check-spine validation matrix & tests, SC-001)` | HIGH `(validated: confirm)` | `requirements.md:214,187` | 未声称 salvage 时两个辅助键「必须缺席」与「缺席或为 `none`」两读并存（FR-002 vs Edge Cases）。 | **已闭合** — repair-r1 `1bfd5b04a`：Edge Cases 改为与 FR-002 同一读法（MUST 缺席，不得为 `none`、无残留证据字段）；`r2-a1` 已闭合 |
| a2-F001 | inconsistency | `plan → tasks / implementation (resume 判定、spine_recovery_attempt 写入与提交消息断言)` | HIGH `(validated: confirm)` | `data-model.md:72,82,146`; `research.md:148` | `resume` attempt 未知时判据自相矛盾（阶梯 ⑨ 前提 vs 句末降级条款 vs R-12 `unknown` 字面量；`spine_recovery_attempt` 值域不可判定）。 | **已闭合** — repair-r1 `1bfd5b04a`：E-05 ⑨ `resume` 仅当 attempt 已知，未知则降级 `retry(attempt-unknown)`（C-48）；E-06 numeric string（缺失按 0、不写空串/`unknown`）；E-12/V-14/R-12/C-27/C-28/C-37/C-48 对齐；`r2-a2` 已闭合 |
| a3-F001 | constitution-conflict | `implement-stage flow T001..T052 (all written/staged paths) + T049 scope-closure audit; Completion Gate GATE-1..GATE-5` | CRITICAL `(validated: confirm)` | `.specify/constitution.md:679-696` (XXVI) vs `tasks.md:143,157,172,192,193,216,241,263,294` | 宪法 XXVI 两条 ignore-state 检查点未落入流程与契约（首次写入前 check-ignore、staging/commit 前候选路径门控、`gitignore-discipline.md` 指针全缺）。 | **已闭合** — repair-r1 `1bfd5b04a`：C-70 补入 owner 指针 + 两检查点 + `gitignore-gate.py check-ignore`/`classify`；`tasks.md:84` 全局两检查点段、`:37` GATE-6、T001/T022/T045/T049 及 9 个 `notes/` 写入行读数、T052 引 GATE-1…GATE-6；`r2-a3` 已闭合 |
| a3-F002 | constitution-conflict | `completion-gate acceptance of any future [~] row (DoD-1 / GATE-3 / T052; verification.md)` | CRITICAL `(validated: confirm)` | `.specify/constitution.md:326` (VII) vs `tasks.md:19,34,310` | 宪法 VII 的 `[~]` 行内 `<!-- deferred: reason -->` 标记未被 DoD-1/GATE-3/T052 强制（仅 `deferred_tasks=`）。 | **已闭合** — repair-r1 `1bfd5b04a`：DoD-1 要求 `[~]` 行 MUST 带行内 `<!-- deferred: reason -->` 并给可复算 grep 等式；GATE-3 增补 `[~]` 计数 = 行内标记计数门控；T052 收口复验同步；`r2-a3` 已闭合 |
| a3-F003 | inconsistency | `skills/external/sdd-loop-driver/scripts/loop-state.py snapshot lifecycle detector (T008) + tests/unit/test_loop_state_spine_recovery.py (T006) + references/state-awareness.md (T035)` | HIGH `(validated: confirm)` | `contracts/interruption-forms.contract.md:10` (C-51) vs `:18` (C-53(c)), `:19` (C-54) | watchbeat 新鲜度跨条款矛盾（C-51 列为存活证据 vs C-53(c)/C-54 禁止参与存活判定）。 | **已闭合** — repair-r1 `1bfd5b04a`：C-51 把存活证据限定为 `pid_alive` / `heartbeat_fresh`，`watchbeat_fresh` 保留为 065 SN-34 驱动者存在条件并明确不列入存活证据；C-53(c)/C-54 原文保留；T006/T008/T033/T034/R-07 同步；`r2-a3` 已闭合 |
| a3-F004 | inconsistency | `loop-state.py recover resume refusal path (T022) + tests (T018/T019/T027)` | HIGH `(validated: confirm)` | `contracts/recovery-program.contract.md:14` (C-23), `:22` (C-28), `:57` (C-48) | `resume` 拒绝条件在封闭词表 C-48 中无 `reason` 码（越界/绝对/`..` 路径、未合并条目/冲突、repo/spec_dir 未解析）。 | **已闭合** — repair-r1 `1bfd5b04a`：C-48 新增具名 `path-out-of-stage` / `unmerged-entries` / `attempt-unknown`，`missing-context` 定义扩展；C-28/C-23/C-27/C-37、E-12/V-14/R-12、T019/T022/T027 对齐（残余 T031 传播缺口另立 `r2-a3-F005`）；`r2-a3` 已闭合 |
| a3-F005 | inconsistency | `loop-state.py recover watch evaluation/dry-run (T021) + tests (T018) + verification.md SC-003 readings` | HIGH `(validated: confirm)` | `contracts/recovery-program.contract.md:20` (C-26) vs `:12` (C-21), `:14` (C-23), `:11` (C-20) | watch dry-run 窗口未知两读并存（C-26 只报告计划 vs C-21/C-23/C-20 输入拒绝 exit 1 零写）。 | **已闭合** — repair-r1 `1bfd5b04a`：C-26 改为 dry-run 与 `--apply` 均 `result=refused` / `reason=window-unknown` / exit 1 / 零写；对齐 C-20/C-21/C-23、data-model §2.2/V-18、research R-10/R-16b、T018/T021；`r2-a3` 已闭合 |

> 验证后处理出口：downgrade 行 = 0；reject 行 = 0（§4.4 记「无」）；10 条经确认 C/H 全部保留原严重级（2 CRITICAL + 8 HIGH）并全部已闭合。

### 3.2 R1 · a1（21 条：C 0 / H 4 / M 14 / L 3）

- **验证**：HIGH 4 sent → confirm 4（`a1-F001`…`a1-F004`）/ downgrade 0 / reject 0。
- **C/H 处置**：4/4 已闭合（repair-r1 `1bfd5b04a`；`r2-a1` 闭合核对表 4/4 已闭合）。
- **M/L**：14 M / 3 L（全量明细 `a1-findings.md` → `r2-a1-findings.md`，不复制正文）。R2 复核：carried 16（13 M：`a1-F005`/`a1-F007`…`a1-F018` → `r2-a1-F001`…`r2-a1-F013`；3 L：`a1-F019`…`a1-F021` → `r2-a1-F017`…`r2-a1-F019`）· 重裁撤下 1（`a1-F006` M，非缺陷）· 新增 5（3 M + 2 L：`r2-a1-F014`/`F015`/`F016`、`F020`/`F021`）。
- **代表（carried）**：`r2-a1-F001`（`[[STR-NNN]]` 引用约定 vs FR 正文逐字复制；fence end marker 无 STR id，M）；`r2-a1-F002`（`spine_state=running` 下非终态非 RUNNING 判定空白，M）；`r2-a1-F003`（`--window` 范围两读 + `--break-lock` 无 `--apply` 行为未定，M）；`r2-a1-F005`（缺失/占位 `run_id` 谓词未闭 + `state_dir`/`stage` 缺失行为未定义，M）；`r2-a1-F017`（065 SC 计数 17 vs 10 漂移，L）。
- **Checklist accountability (pass H)**：quality checklist 40 条 `CHK001`…`CHK040`（未勾，非 `[Gap]` 标签）；unchecked `[Gap]` = 1（`CHK016`）→ raised-as-finding `a1-F010`（R2 `r2-a1-F005`）；`unchecked + unraised + undispositioned = 1 + 1 + 0 → 0`；`checklists/requirements.md` 19/19 `[x]`（0 unchecked）；两处检查项虚绿（l.18 → `a1-F002`；l.42 → `a1-F001`）经 repair-r1 对齐（preservation-claim 漂移另立 `r2-a1-F020` L）。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.3 R1 · a2（9 条：C 0 / H 1 / M 4 / L 4）

- **验证**：HIGH 1 sent → confirm 1（`a2-F001`）/ downgrade 0 / reject 0。
- **C/H 处置**：`a2-F001` 已闭合（repair-r1 `1bfd5b04a`；`r2-a2` 已闭合）。
- **M/L**：4 M / 4 L（全量明细 `a2-findings.md` → `r2-a2-findings.md`）。R2 复核：carried 7（3 M：`a2-F002`/`a2-F005`/`a2-F006` → `r2-a2-F001`…`r2-a2-F003`；4 L：`a2-F003`/`a2-F004`/`a2-F008`/`a2-F009` → `r2-a2-F005`…`r2-a2-F008`）· 已闭合 1（`a2-F007` M，repair-r1 把 `spine_recovery_attempt` 值域改为 numeric string）· 新增 3（1 M `r2-a2-F004` + 2 L `r2-a2-F009`/`F010`）。
- **代表**：`r2-a2-F001`（SC-003 条款映射 plan vs feature-ref 差集 {C-62}，M）；`r2-a2-F002`（Constitution Check 行 III 证据「R-01…R-16 每项含被否方案」与 R-16 实文不符，M）；`r2-a2-F003`（E-01 未建模 `spine_retry_reason`/`spine_stall_reason`，M）；`r2-a2-F005`（plan 声称 5 条只读命令 vs quickstart 实为 6 条，L）。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.4 R1 · a3（17 条：C 2 / H 3 / M 5 / L 7）

- **验证**：C/H 5 sent（`a3-F001`…`a3-F005`）→ confirm 5 / downgrade 0 / reject 0。
- **C/H 处置**：5/5 已闭合（repair-r1 `1bfd5b04a`；`r2-a3` 闭合核对表 5/5 已闭合）。
- **M/L**：5 M / 7 L（全量明细 `a3-findings.md` → `r2-a3-findings.md`）。R2 复核：carried 11（4 M：`a3-F006`…`a3-F009` → `r2-a3-F001`…`r2-a3-F004`；7 L：`a3-F011`…`a3-F017` → `r2-a3-F006`…`r2-a3-F012`）· 已闭合 1（`a3-F010` M，T045 backup carrier 改为 git 恢复/受制裁根副本）· 新增 2（1 M `r2-a3-F005` + 1 L `r2-a3-F013`）。
- **代表**：`r2-a3-F001`（`state-awareness.md` 违规码表 vs 指针义务矛盾 C-55/C-56/C-63，M）；`r2-a3-F002`（C-53(b) 漏 `spine_stall_reason`，与 C-07/C-09 冲突，M）；`r2-a3-F003`（C-52 的 C-47 引用碰撞，M）；`r2-a3-F004`（C-04 裸键 `state` 优先级未定，M）；`r2-a3-F006`（C-06「若非在」畸形缩合，L）。
- **确定性结构读数（r2-a3 复算）**：clauses 70 = 16+32+9+13 连续唯一、`md-bold-closed`；tasks 52 行连续、52 open；`[green:]` 70 refs / 70 unique clauses；`[blockedBy:]` 0 violations；FR 20/20 claimed。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.5 R2 · r2-a1（21 条：C 0 / H 0 / M 16 / L 5）

- **验证**：无新增 C/H → 不触发独立验证波。
- **R1 闭合**：已闭合 4（`a1-F001`…`a1-F004`）；R1 M/L：carried 16（13 M + 3 L；映射见 §3.2）· 重裁撤下 `a1-F006`；新增 5。
- **新增**（按 id 字典序）：
  - `r2-a1-F014`（MEDIUM · ambiguity）——多形态裁决称「按固定优先级」/「按 I1–I8 固定序」，但 requirements 从未枚举 I1–I8 序也无 owner 指针，共存时无法确定性适用或测试。
  - `r2-a1-F015`（MEDIUM · ambiguity）——修复后 FR-007 使 `--salvage` 在重分类后动作 `resume` 时合法；末行哨兵在场时 pre-flag 动作已是 `resume`，字面合法，而 FR-009 把 salvage 记录/写入限定在无哨兵场景，哨兵在场组合行为未定。
  - `r2-a1-F016`（MEDIUM · inconsistency）——FR-006(b) 要求结束前写 `stalled`/`reentry-required`「含阶段、已试次数、最近判定与证据指针」，遗漏 FR-002 对 `stalled` 必填的 `spine_stall_reason`。
  - `r2-a1-F020`（LOW · inconsistency）——三处载体称 requirements 阶段 `checklists/requirements.md` 原样保留，但 repair-r1 改写了 l.18/l.42，保留声明作为当前树陈述已失效。
  - `r2-a1-F021`（LOW · inconsistency）——quality checklist 头部 l.3 称「Feature 133」而 l.5 与 clarify 绑定裁定为 Feature 065，术语漂移。
- **终态开放（本包来源）**：CRITICAL 0 / HIGH 0 / MEDIUM 16 / LOW 5（carried 16 + new 5）。
- **零 C/H floor**：本包 0 C/H；全轮零 C/H 抽样由 `r2-a3` 执行（见 §6）。

### 3.6 R2 · r2-a2（10 条：C 0 / H 0 / M 4 / L 6）

- **验证**：无新增 C/H → 不触发独立验证波。
- **R1 闭合**：`a2-F001` 已闭合（确认 C/H）；R1 M `a2-F007` 已闭合（repair-r1，非确认 C/H）；R1 M/L carried 7（3 M + 4 L）。
- **新增**（按 id 字典序）：
  - `r2-a2-F004`（MEDIUM · inconsistency）——repair-r1 把 research R-16b、data-model §2.2/V-18 统一为「dry-run 与 `watch --apply` 均 `refused(window-unknown)` exit 1 零写」，但 `plan.md:406` Requirement wording adjudications (b) 未同步，仍写「dry-run 只报告计划、不写入」并只把拒绝挂于 `--apply`。
  - `r2-a2-F009`（LOW · underspecification）——`refused(missing-context)` 的 dry-run vs `--apply` 适用范围在 data-model 同行两读并存。
  - `r2-a2-F010`（LOW · underspecification）——`--salvage` 重分类为 `resume` 与 attempt-unknown 降级的先后顺序与取值未定义。
- **终态开放（本包来源）**：CRITICAL 0 / HIGH 0 / MEDIUM 4 / LOW 6（carried 7 + new 3）。

### 3.7 R2 · r2-a3（13 条：C 0 / H 0 / M 5 / L 8）

- **验证**：无新增 C/H → 不触发独立验证波。
- **R1 闭合**：`a3-F001`…`a3-F005` 已闭合（确认 C/H）；`a3-F010` 已闭合（R1 M）；R1 M/L carried 11（4 M + 7 L）；均见 `r2-a3` Rerun delta。
- **新增**（按 id 字典序）：
  - `r2-a3-F005`（MEDIUM · inconsistency）——T031（携带 `[green: …#C-48]` 的闭集任务）仍枚举 6 个旧 recover reason，漏掉 repair-r1 新增的 `attempt-unknown`、`path-out-of-stage`、`unmerged-entries`（部分传播缺口）。
  - `r2-a3-F013`（LOW · duplication）——C-70 与 `tasks.md:84` 近乎逐字重复 gitignore 两检查点程序（同命令/同条件/同指针），且措辞已分叉。
- **零 C/H floor 抽样（§5.5 重读，`r2-a3`）**：single-task-row FR coverage = 0（最小认领重数 2：FR-020 → T040/T049；FR-001/FR-005/FR-009/FR-010/FR-011 = 3 行）；抽样 FR-020 行（T040:289、T049:301）与 FR-011 行（T025:229、T019:220、T026:230）——声明与行内容相符；outcome：无新增覆盖 finding。
- **终态开放（本包来源）**：CRITICAL 0 / HIGH 0 / MEDIUM 5 / LOW 8（carried 11 + new 2）。

## 4. 验证附注（Verification notes）

### 4.1 独立验证波统计

| 轮次 | sent | confirm | downgrade | reject | verdict 文件 | downgrade 率 | reject 率 |
|---|---|---|---|---|---|---|---|
| R1 | 10 | 10 | 0 | 0 | 10 份（`133-loop-state-recovery-a1-a1-F001`…`F004`、`…-a2-a2-F001`、`…-a3-a3-F001`…`F005`） | 0/10 | 0/10 |
| R2 | 0 | 0 | 0 | 0 | 无（无新增 C/H，不触发验证波） | — | — |
| **合计** | **10** | **10** | **0** | **0** | 10 份 `wp/*.verdict.json` | 0/10 | 0/10 |

- 验证波覆盖全部原始 CRITICAL/HIGH（10 条：R1 C 2 + H 8）；MEDIUM/LOW 按 §5.5 免验证。
- **verdict 形态**：10 份 verdict 顶层均为 `verdict=pass`，唯一 check 的 `result` 为 `confirm`，`severity_after` 与原严重级一致（CRITICAL 2：`a3-F001`、`a3-F002`；HIGH 8：`a1-F001`…`a1-F004`、`a2-F001`、`a3-F003`…`a3-F005`）；每份均带完整 `evidence_supported` 与 `evidence_not_supported` 两边界字段。
- **只读证明**（验证波 U3/U4 记录）：波后 `git status --porcelain` 仅新增 `test-evidence/analyze/`（未跟踪），既有文件零改动 → 波有效。
- **downgrade 清单**：**0 条**（本线无 downgrade；downgrade 率 0/10）。
- **reject 清单**：**0 条**（本线无 reject；无 Unvalidated Findings 附录条目）。
- **边界披露要点**（逐条两边界 verbatim 见 §4.3）：
  - 多份 verdict 的 `evidence_not_supported` 声明传播面为前瞻性/未观察：`loop-state.py` 尚无 recover/形态检测，相关单元/契约/集成测试与 `verification.md` 尚未存在；下游实现取值不可观察。
  - `a3-F001`：验证者指出「NON-NEGOTIABLE」标签在 cited artifact 不被支持（仅 VII 标 NON-NEGOTIABLE），并明确「按 analyze 宪法 carve-out，确认的原则冲突保留 CRITICAL」；同时指出实现流在 133 规格之外还有通用 gitignore 检查步骤（`implement-feature/SKILL.md`、`artifact-commit-step.md`），但静态上不可观察其是否覆盖 T022 的运行时 git add/commit 路径。
  - `a3-F002`：当前 `tasks.md` 中 `[~]` 行数为 0，缺陷为门控遗漏（prospective），且 `tasks.md` 并不禁止行内标记。
  - `a2-F001`：`unknown` 字面量的可达路径（`--salvage` 重分类）未被被引工件写明；065 owner `state-awareness.md`/既有 `loop-state.py` 已有确定性行为，但 133 计划工件本身未记录。
  - `a1-F001`：精确定义下「逐字 `**Input**` 字段比对找不到第二条原文」成立；宽读（标签以 `**Input` 开头的两行）则两条都在，委托原文保真无缺失。
  - `a1-F004`：可证的是 check-spine 校验判定与夹具（l.214、l.187、SC-001）冲突；「recover 写入规则受影响」属推断。
  - `a3-F003`：行为上冲突有界（C-51/FR-005/065 SN-34 给出同一布尔式），矛盾在「存活证据」伞词与 C-54「永不参与」的读法；窄读法可调和。
  - `a3-F005`：严格缺陷是冲突/欠定而非显式双向矛盾；验证者指出 finding 漏引 C-39（会加强其主张）。
  - `a3-F004`：「绝对/`..` 路径」字面出自 C-27 而非 C-28（转述），T027 未枚举 resume 路径拒绝（仅 T019 为实际缺口载体）。

### 4.2 downgrade / reject 清单

- **downgrade：0 条** — 10 份 verdict 全部 `result=confirm`，无 `severity_after` 变更。
- **reject：0 条** — 无被驳回 finding，无 Unvalidated Findings 附录条目（§4.4）。

### 4.3 Confirmed C/H validator evidence boundaries（逐字，按口径 §5.5）

按 `references/validation-and-report.md` §5.5「Every validated row carries the validator's `evidence_supported` / `evidence_not_supported` boundary verbatim」：以下 10 条经确认 C/H 的边界逐字取自对应 verdict 文件的 `checks[0]`。

#### `a1-F001` — verdict `pass` · `133-loop-state-recovery-a1-a1-F001.verdict.json`

- **check `verify-a1-F001-check`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/133-loop-state-recovery/requirements.md:10-11,29,174,210,347 · .specify/specs/133-loop-state-recovery/checklists/requirements.md:42 · .specify/specs/133-loop-state-recovery/checklists/requirements-quality-2026-12-18.md:17-18 (CHK001-CHK002) · .specify/specs/133-loop-state-recovery/test-evidence/verbatim-check.txt:1-16 · .specify/specs/133-loop-state-recovery/tasks.md:145 (T003) · .specify/specs/133-loop-state-recovery/plan.md:20-23,436 · .specify/.tmp/sdd-loop/tmp/133-loop-state-recovery/brief-requirements.md:15-18,36

  **evidence_supported**（逐字）:

  > 逐字复核确认：requirements.md:10 为 `**Input**: User description: "和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏."`，仅含第一条原文；:11 为 `**Input (follow-up, same commission, verbatim)**: User description: "按仓内 SDD 流程为 ai-harness 领先的缺口建线；建议先取 G11 loop-state recovery、G2 Pre-Action Structure Review、G1 MIEB、G3 pin-audit 等优先级最高项"`，标签不是 `**Input**`。:210 FR-001 原文要求「本规格的 `**Input**` 字段 MUST 逐字承载派发简报 §1.1 的两条委托原文（第一行「…」与 follow-up 确认选择句…）」并以「`**Input**` 载荷包含两条原文的逐字符子串（SC-010）」为可复算判据；:347 SC-010 原文为「`**Input**` 包含派发简报 §1.1 两条原文的逐字符子串」；:174 US6-3 写「比对 `**Input**` 载荷」；:29 也把「逐字承载于 `**Input**`」只挂在第一条原文上。brief §1.1（brief-requirements.md:15-18）确有两条委托原文，与上述两行引文逐字符一致；brief:36 亦写「`Input` 行」。Python 复算：精确 `**Input**` 单字段（l.10 标签后取值）命中 q1、不命中 q2；l.11 不以 `**Input**:` 开头（以 `**Input (` 开头）；只有两行拼接或整文件才同时命中 q1/q2；requirements.md 全文未定义「`**Input**` 载荷」边界（grep 载荷/payload 仅 l.174、l.210 两处松散用法）。checklists/requirements.md:42 原文括注「brief §1.1 两条原文均逐字符命中 `**Input**` 载荷，clarify 未改 `**Input**`」，延续同一松散读法；test-evidence/verbatim-check.txt 方法行也只写 "vs requirements.md **Input** payload"，并把 l.10、l.11 两条都列为 "Observed Input lines" 后判两条 PASS——证据本身用了未写明的两行/整块 haystack。dated 质量清单 requirements-quality-2026-12-18.md:17-18 的 CHK001/CHK002 中，CHK002（l.18）已原文点名同一歧义（「『逐字承载』的比较载荷边界是否写明……两行分别承载一条原文，而 FR-001 只写『`**Input**` 字段 MUST 逐字承载 … 两条委托原文』；比较窗口是两行字段的载荷拼接、各自引号内的子串还是整行……」），且为未勾选 `[ ]` 项。传播面有具体抓手：tasks.md:145 T003 指示把两条原文作为逐字符子串对照 requirements.md `**Input**` 比对（并要求比对失败时只就地修 `**Input**` 引文）；plan.md:20-23,436 亦沿用 `**Input**` 松散指代。按仓内 detection-and-severity.md 定级表与 objective-analysis-gate 传播面规则：claim 直指验收判据（SC-010 逐字符比对）并使该判据判读不可唯一决定 → untestable acceptance criterion = HIGH，且传播面非 none，HIGH 定级成立、不夸大。

  **evidence_not_supported**（逐字）:

  > 验证者依派发约束未打开 analyze-a1 的其他 finding 文件，无法判断是否另有 finding 重复此点；未发现/未检查外部工具或后续已实现产物对 `**Input**` 载荷提取算法是否有既定定义（verbatim-check.txt 只有描述性方法行、无实现代码；plan/tasks 尚未实现）。claim 中「A literal `**Input**`-field comparison cannot find the second original」仅在精确标签 `**Input**:` 提取下成立；若按「标签以 `**Input` 开头的两行均属载荷」的宽读则两条原文都在——两条原文逐字在场且 verbatim-check.txt 记录两条 PASS，故不存在委托原文缺失/改写的事实，finding 指向的是标签与载荷边界歧义而非保真失败。另「label/quote prefix and whitespace inclusion」部分：在「逐字符子串命中」判据下，引文前后缀与空白不影响子串是否命中（实质缺口只在 haystack 窗口未定义），该表述略显泛化。finding 证据行「checklist CHK001–CHK002 (lines 17–18)」未写文件名，实际位于 checklists/requirements-quality-2026-12-18.md:17-18；artifact 行所引 checklists/requirements.md:17-18 是另外两条已勾选项，定位需靠内容匹配消歧。验证者未运行任何 SC-010 验收实现（尚不存在）；severity 档位按仓内 detection-and-severity.md 规则判断，非外部量表。

#### `a1-F002` — verdict `pass` · `133-loop-state-recovery-a1-a1-F002.verdict.json`

- **check `a1-F002-verify-1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/133-loop-state-recovery/requirements.md:59,347,359; .specify/specs/133-loop-state-recovery/checklists/requirements.md:18; .specify/shared/guidelines/closed-set-claims.md:14-21,36; .specify/specs/133-loop-state-recovery/plan.md:163

  **evidence_supported**（逐字）:

  > Recomputed: 'Expected Artifact Set' occurs 0 times in requirements.md; base commit 3ee961a171565325fbab611b25f612746aa9c0ed occurs exactly once in requirements.md, at line 59 (§ 现状锚点, self-labeled 'dated record，仅作可行性输入，非运行时保证'); SC-010 at requirements.md:347 asserts the containment claim '变更集限于框架源 + 运行时镜像 + owner 文档/引用 + 测试 + 规格产物' with no baseline commit reference, no per-artifact-class comparison caliber (byte vs structural), no named/derivable allowed-delta set, and no complement assertion or structural-invariant half; 'allowed-delta'/'允许差异集'/'基线参照物' occur 0 times in requirements.md; SC-010 Source at requirements.md:359 says '相对 feature base 的变更集清单' without the hash; checklists/requirements.md:18 is marked [x] claiming 'SC-010 按五要件书写' and cites baseline/comparison-unit/Expected-Artifact-Set facts that are absent from requirements.md and SC-010 (plan.md is a cross-domain artifact; it now exists and defines Expected Artifact Set at plan.md:163). Closed-set-claims.md:14-21 requires the five elements for a decidable containment claim and line 36 sets HIGH severity ('不可测的验收标准') when the claim carries an SC; SC-010 is an SC (Path: supporting), so HIGH severity is rule-backed.

  **evidence_not_supported**（逐字）:

  > The evidence does not show whether the checklist's [x] was produced by a deterministic checker or manual edit, nor whether plan.md's Expected Artifact Set table existed at requirements/checklist authoring time (observed only in the current tree; even if it did, it does not put the baseline/comparison-unit/allowed-delta elements inside SC-010). 'Without a baseline referent' holds strictly 'inside the criterion': the document as a whole does carry the hash once at l.59, which the finding itself notes; resolving 'feature base' via that dated, non-runtime-guarantee record does not make SC-010 decidable per closed-set-claims.md:25-31. Downstream propagation claims (plan -> tasks / implementation change-set audit) were not verified (outside this check's read scope).

#### `a1-F003` — verdict `pass` · `133-loop-state-recovery-a1-a1-F003.verdict.json`

- **check `a1-F003-c1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/133-loop-state-recovery/requirements.md:226,188,202,401;230,120,292,341;274

  **evidence_supported**（逐字）:

  > Verbatim confirmed at cited lines: l.226 FR-007 "`--salvage` 仅当裁决动作为 `resume` 且至少携带一个 `--evidence` 引用时合法（非 `resume` 带 `--salvage` exit 2…）" and FR-007 reuses the snapshot's closed action adjudication ("复用快照的封闭动作裁决"); l.188 Edge Case "`--salvage` 仅当裁决动作为 `resume` 时合法，非 `resume` 动作带 `--salvage` 为参数错误（exit 2）"; l.401 Q-04 "`--salvage` 仅裁决动作 `resume` 且至少一个 `--evidence`（非 resume exit 2…）"; l.202 repeats "`--salvage`/`--evidence` 仅 `resume`". Conversely l.230 FR-009: artifacts complete but no last-line completion sentinel + no recorded valid salvage → "动作 MUST 为 `retry`", while "以 `--salvage --evidence <ref>` 显式记录时…`--apply` 先写 `spine_salvage: accepted` / `spine_salvage_evidence` / `spine_salvage_at` 再提交"; l.120 US3-3 repeats the same Given/When/Then (pre-flag action `retry`; `--salvage --evidence <locatable>` writes spine then commits); l.292 A-09 and l.341 SC-004 repeat it too. l.274 defines Recovery Decision as deterministically mapped from loop_state, artifact completeness, interruption forms and attempt count — CLI flags are not inputs — so the adjudicated action in the only salvage-needing scenario is `retry`, making `--salvage` exit 2 as literally written, while flag-driven retry→resume reclassification order is nowhere specified (circular/unreachable path). All quoted evidence matches the finding; no exaggeration; HIGH stands (P1 core flow, cross-clause conflict touching FR-007/FR-009, US3-3, SC-004 and the declared salvage-gate mutation drill).

  **evidence_not_supported**（逐字）:

  > FR-009 l.230 does not literally use the word `resume` for the post-`--salvage` branch — the finding's parenthetical "(`resume`)" is an inference from the described write-then-commit behavior (FR-008 makes resume the committing action; SC-004 l.341 groups salvage under the "`resume` / salvage 契约"). The claim's propagation_surface (plan → tasks / implementation: CLI flag validation, action ladder, SC-004) is a forecast and was not observed: no plan.md, tasks.md or implementation file was read (read domain limited to the finding's requirements.md evidence); downstream propagation is unverified here.

#### `a1-F004` — verdict `pass` · `133-loop-state-recovery-a1-a1-F004.verdict.json`

- **check `a1-F004`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/133-loop-state-recovery/requirements.md:214,187

  **evidence_supported**（逐字）:

  > requirements.md:214 (FR-002) 原文「未声称（缺席或 `none`）时两者必须缺席」：未声称 salvage（spine_salvage 缺席或 none）时 `spine_salvage_evidence` 与 `spine_salvage_at` 两者 MUST 缺席；requirements.md:187 (Edge Cases「salvage 声称一致性」) 原文「未声称 salvage 时两个键必须缺席或为 `none` 且不得有残留证据字段」：同一未声称条件允许两个键为 `none`。两处对同一校验谓词（未声称时两个 salvage 辅助键是否可为 `none`）给出不同合法形态分类，check-spine 校验规则与 SC-001「salvage 声称不一致」夹具必须二选一；全文件检索 salvage/spine_salvage（含 l.230 FR-009、l.292 A-09、l.338 SC-001、l.401-402 clarify Q/A）无其他条款消解该冲突。

  **evidence_not_supported**（逐字）:

  > (1) finding statement 中「the recover write rule cannot be satisfied by one implementation」的 recover 写入面缺直接证据：l.187 与 FR-009(l.230) 未规定未声称时 recover 写入 `none`，FR-009 只规定 `--salvage` 时写 `spine_salvage: accepted` / evidence / at；可由证据直接证实的是 check-spine 校验判定与夹具（l.214、l.187、SC-001 l.338）的冲突，recover 写入规则受影响属推断。(2) l.187「两个键」未显式列名（上下文最自然指 `spine_salvage_evidence` 与 `spine_salvage_at`，但尾句「且不得有残留证据字段」与该指称存在内部张力；即便读作 `spine_salvage` + `spine_salvage_at`，`spine_salvage_at: none` 仍与 l.214「两者必须缺席」冲突）。(3) propagation_surface 所涉 plan/tasks/implementation 未在只读读域内读取，其实际传导未独立观察。(4) 下游是否已有实现或测试择一读法不可观察。

#### `a2-F001` — verdict `pass` · `133-loop-state-recovery-a2-a2-F001.verdict.json`

- **check `a2-F001-C1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/133-loop-state-recovery/data-model.md:72,82,146; .specify/specs/133-loop-state-recovery/research.md:148; .specify/specs/133-loop-state-recovery/contracts/recovery-program.contract.md:21,57; .specify/specs/065-loop-interruption-recovery/contracts/recovery-actions.md:10 (RC-03 AD-7); skills/external/sdd-loop-driver/references/state-awareness.md:153; skills/external/sdd-loop-driver/scripts/loop-state.py:1957-1968,2011-2015

  **evidence_supported**（逐字）:

  > 复算命中与 finding 一致：data-model.md:72 同段既写 ⑨「`resume`（产物齐备 ∧ 末行非 `ANOMALY:` ∧（末行哨兵 ∨ 完整 salvage 记录）∧ attempt 已知）」又写句末「与 `resume` 无 attempt 降级 `retry`」，且降级 retry 未指定 C-48 reason（C-48 词表 recovery-program.contract.md:57 无该分支映射；133 data-model/research/contracts 无 `attempt-unknown`/`blocked_by` 规则；仅 owner references/state-awareness.md:153 与既有 loop-state.py:1959-1968,2011-2015 给出确定性行为：降级 retry 保留候选 reason `salvage-accepted`/`artifacts-uncommitted` 并记 blocked_by `attempt-unknown`）；按 ⑨ 字面前提该降级条款不可达或触发路径未定义。research.md:148 逐字写「attempt 未知写字面量 `unknown`」，与 contracts/recovery-program.contract.md:21（C-27「attempt 缺失写字面量 `unknown`」）一致，但 data-model.md:146（E-12 提交模板）仅含 `attempt=<n>`、未写缺失/未知分支，二者不一致。data-model.md:82 逐字写 `spine_recovery_attempt` 类型 `int/string`「当前 attempt（缺失可写空串，按实现约定一致）」，缺失值留给实现约定，未与 research.md:148 的 `unknown` 或 data-model.md:146 的 `attempt=<n>` 对齐（C-37 亦未固定缺失取值）。

  **evidence_not_supported**（逐字）:

  > 「互斥判据」的严格定性属解读：⑨ 的「attempt 已知」与句末降级条款也可读作同一 owner 规则（065 RC-03 AD-7 无 attempt 前提；C-47 降级）的重复/错位表述，而非两条有意互斥规则；工件未记录作者意图，可证的是字面不可达/触发路径未定义。R-12 的 `unknown` 字面量不必然与 ⑨ 矛盾：唯一可解释其可达的路径是 `--salvage` 重分类（research.md:131 R-10a / C-30：retry(salvage-not-recorded)→resume(salvage-accepted)）下 attempt 缺失的 resume，但被引工件未写明该指向，重分类后的 resume 是否也受句末降级条款约束亦未规定。「实现者无法唯一判定」对 snapshot 侧有缓解：data-model.md:72 自称规则 owner 为 065 RC 契约，而 owner state-awareness.md:153 与既有 loop-state.py 已给出确定行为；但 133 计划工件本身未记录该行为，且重分类 resume 的脊字段取值（空串 vs unknown）与提交消息断言在 133 工件中仍未闭合。验证者无法观察未来实现/测试实际取值与作者意图。

#### `a3-F001` — verdict `pass` · `133-loop-state-recovery-a3-a3-F001.verdict.json`

- **check `a3-F001-c1`** · result=`confirm` · severity_after=`CRITICAL` · evidence_ref: .specify/constitution.md:679-705,322; .specify/specs/133-loop-state-recovery/tasks.md:32-36,126-127,143,157,172,192,193,216,223,241,263,294,298,308,393; .specify/specs/133-loop-state-recovery/contracts/recovery-program.contract.md:21; .specify/shared/guidelines/gitignore-discipline.md

  **evidence_supported**（逐字）:

  > Verified in place. (1) .specify/constitution.md:679-705 XXVI exists verbatim: hard prohibition :688-691 ('outside the closed exception set, agents and framework flows MUST NOT create, leave behind, stage or commit any repository file that is neither covered by the applicable .gitignore nor an intended deliverable of the work item; scratch MUST be ignored before creation.'); two checkpoints :692-694 ('flows MUST check ignore state before the first write and MUST gate candidate paths before staging or committing; a violation MUST show the path and the reason...'); single-owner pointer :698-700 to .specify/shared/guidelines/gitignore-discipline.md (file exists). (2) tasks.md:143 (T001) explicitly says 'create the notes/ directory in the same trip' and writes notes/pre-change-measurements.md; premise ls at :126-127 lists no notes; current tree also has no notes/ and all task rows remain [ ] (not yet executed); notes writes at :157/:172/:192/:193/:216/:241/:263 (notes/red-first-evidence.md) and :308 (notes/quickstart-run.md); T045 :294 backup+restore+sha256 with no location or ignore instruction; T022 :223 stages/commits via git add/git commit under contract C-27 (contracts/recovery-program.contract.md:21); T049 :298 scope-closure audit. (3) Recomputed grep -niE 'gitignore|check-ignore' over tasks.md and all 4 contracts/*.md exits 1 with 0 lines; broader ignore grep hits only tasks.md:198 ('blank/# ignored', unrelated); GATE-1..GATE-5 (tasks.md:32-36) contain no ignore-state reading; git check-ignore -v on notes/pre-change-measurements.md exits 1 (currently unignored). The asserted textual absence in tasks.md/contracts of both XXVI checkpoints and of the gitignore-discipline.md pointer is factual and constitutes a constitution-alignment gap ('Missing mandated sections or quality gates', analyze pass D).

  **evidence_not_supported**（逐字）:

  > (1) The label 'NON-NEGOTIABLE constitution principle' is not supported by the cited artifact: constitution.md marks only Principle VII 'Workflow Gates (NON-NEGOTIABLE)' at :322 (single grep hit); XXVI carries MUST obligations but no NON-NEGOTIABLE marker. (2) The hard-prohibition cite (:688-691) does not by itself establish a violation for notes/: those files are explicitly named intended deliverables (tasks.md:143,157,etc.; Notes :393), which the prohibition excepts, and no task has executed yet (all rows [ ]), so no unignored file has actually been created, left behind, staged, or committed. (3) 'Missing quality gate' is supported only within the 133 spec artifacts (tasks.md, 4 contracts, GATE-1..5); the executing flow also carries generic checks outside those files: .specify/skills/internal/implement-feature/SKILL.md:102-109 (Step 4: verify ignore rules with git check-ignore on a representative expected path) and .specify/shared/workflow/artifact-commit-step.md:33 (pre-staging gate pointer), while requirements.md:68 cites gitignore-discipline.md and plan.md:83 marks XXVI Pass; whether those generic skill steps cover T022's runtime loop-state.py git add/commit path is not observable statically and implement has not started. (4) Actual placement of T045 backups and behavior of the T049 audit are implementation-time facts not observable now. Per the analyze constitution carve-out, a confirmed principle conflict keeps CRITICAL (downgrade does not apply).

#### `a3-F002` — verdict `pass` · `133-loop-state-recovery-a3-a3-F002.verdict.json`

- **check `verify-a3-F002`** · result=`confirm` · severity_after=`CRITICAL` · evidence_ref: .specify/constitution.md:322,326; .specify/specs/133-loop-state-recovery/tasks.md:19,34,310

  **evidence_supported**（逐字）:

  > constitution.md:326 (under §VII Workflow Gates NON-NEGOTIABLE, :322) verbatim requires deferred work be marked `[~]` with `<!-- deferred: reason -->`. tasks.md:19 (DoD-1) names only verification.md `deferred_tasks=` as the `[~]` reason carrier, with no inline-marker mention. tasks.md:34 (GATE-3) grep `^- \[[ >]\]` matches only `[ ]`/`[>]`; re-run on a synthetic `[~]` row returned 0, confirming blindness to `[~]` rows and their marker. tasks.md:310 (T052) accepts `[~]` 'with recorded reason' without requiring the inline marker. Recomputed `grep -nE 'deferred|\[~\]' tasks.md` hits only lines 19 and 310 (neither names the inline marker); `grep -n '<!-- deferred' tasks.md` has no match; `grep -cE '^- \[~\]' tasks.md` = 0 (no `[~]` row exists today).

  **evidence_not_supported**（逐字）:

  > No current violation: tasks.md contains zero `^- [~]` rows, so the failure scenario is prospective (a future deferred row), as the finding's own propagation_surface states. tasks.md does not forbid the inline marker — the defect is a gate omission, not an explicit prohibition. verification.md's actual content (`deferred_tasks=` key behavior) was not read, only tasks.md's reference to it. Other artifacts (plan.md, checklists, templates) were not examined for an inline-marker requirement. Actual future implementer/gate-acceptance behavior is unobservable from the cited text.

#### `a3-F003` — verdict `pass` · `133-loop-state-recovery-a3-a3-F003.verdict.json`

- **check `verify-a3-F003`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/133-loop-state-recovery/contracts/interruption-forms.contract.md:10 (C-51), :18 (C-53(c)), :19 (C-54); .specify/specs/133-loop-state-recovery/tasks.md:172 (T006), :267 (T034)

  **evidence_supported**（逐字）:

  > All cited quotes match verbatim at the cited lines (re-read). interruption-forms.contract.md:10 (C-51) defines lifecycle-spine-violation as '当且仅当 `spine_state == "running"` 且无任何存活证据（`pid_alive is not True` 且 `heartbeat_fresh is not True` 且 `watchbeat_fresh is not True`）…' and adds '任一存活证据存在时（pid 存活、心跳新鲜或 watchbeat 新鲜）不报该形态（排除条件优先）' — watchbeat_fresh is a load-bearing predicate of the 'no liveness evidence (存活证据)' clause and 'watchbeat 新鲜' is explicitly classified as '存活证据'. The same contract :18 (C-53(c)) says '该标记只证驱动者存在，不参与完成/存活判定' and :19 (C-54) says 'watchbeat 永不参与 `loop_state`、`DONE`、存活判定、attempt 计数或任何 watcher 判定' — with no carve-out for C-51's clause. tasks.md:172 (T006) contains 'any live evidence excludes' beside 'no live pid/fresh heartbeat/fresh watchbeat', and tasks.md:267 (T034) contains 'proves driver presence only and never decides completion/liveness', so the task layer inherits both classifications. Corroborating context (not cited by the finding): 065 SN-28 (snapshot-and-interruptions.md:51) defines live evidence as 'pid alive or heartbeat fresh' without watchbeat and SN-34 (:57) lists 'no live evidence, no fresh watchbeat' separately; 065 SP-25/SP-27 call watchbeat 'not a completion or liveness signal' and 'never participates in … liveness'; 133 requirements.md:220 (FR-005) and :182 (Edge Cases) also list '无存活进程、无新鲜心跳、无新鲜 watchbeat' without the 存活证据 umbrella. The literal cross-clause collision on the shared predicate watchbeat_fresh (liveness evidence in C-51 vs forbidden from liveness determination in C-53(c)/C-54) is textually real and matches the analyze F-class definition of a cross-clause contradiction. HIGH severity is proportionate: the conflict lives in the normative contract that drives T006 tests, T008 implementation and T034/T035 docs (non-empty propagation surface), and it is a conflicting-requirement class per the analyze severity heuristic.

  **evidence_not_supported**（逐字）:

  > Two interpretive steps in the claim cannot be established from the cited text alone. (1) 'Neither reading can be settled while its opposite stands' is contestable: 133 never defines '存活判定' or scopes C-54 to stage liveness; a narrow reading (liveness determination = the four-piece pid/status/log/heartbeat judgment behind loop_state/DONE, per watch-model.md §2 and 065 SN-28) would reconcile behavior and reduce the defect to a mislabeled umbrella ('存活证据') plus terminology drift; author intent is unobservable. (2) Behaviorally the conflict is bounded: C-51/FR-005/065 SN-34 state the same concrete boolean formula (pid_alive is not True AND heartbeat_fresh is not True AND watchbeat_fresh is not True), so an implementer following the formula produces identical behavior; divergence appears only if C-54's '永不参与' is read to forbid the watchbeat_fresh exclusion. The propagation surface is prospective, not observed in the current tree: skills/external/sdd-loop-driver/scripts/loop-state.py keeps FORMS_065A only and has no lifecycle-spine-violation/heartbeat-stalled detector (comment at :1777 says 065b's to detect; watchbeat_fresh is used only in the 065a unwatched detection), tests/unit/test_loop_state_spine_recovery.py does not exist, and references/state-awareness.md still carries the 065a '065b 保留' placeholder rows (lines 67-68); no implementation/test/doc contradiction exists in the tree yet.

#### `a3-F004` — verdict `pass` · `133-loop-state-recovery-a3-a3-F004.verdict.json`

- **check `verify-a3-F004`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/133-loop-state-recovery/contracts/recovery-program.contract.md:14,22,57; .specify/specs/133-loop-state-recovery/tasks.md:217,223

  **evidence_supported**（逐字）:

  > C-28 (recovery-program.contract.md:22) verbatim requires 整次 result=refused、exit 1 for 候选路径落在 Stage Artifact Map 之外、spec 目录不可解析在 repo 之下、存在未合并条目（git ls-files -u 非空）或未解决冲突、或 repo/spec_dir 未解析, and assigns no reason value. C-23 (:14) classifies 未合并条目/非阶段路径 under refused without naming a reason. C-48 (:57) declares the reason vocabulary closed (MUST NOT 使用词表外 reason); its recover-side result reasons are exactly no-run-identity / window-unknown / action-changed / salvage-evidence-not-locatable / implement-code-uncommitted / missing-context, with missing-context defined only for state_dir 或 stage 未解析. None of the path-out-of-stage, absolute/.., unmerged-entry, or unresolved-conflict refusal conditions has an assigned reason; grep across .specify/specs/133-loop-state-recovery/contracts/*.md found no other clause supplying one (C-21/C-22/C-26/C-30/C-40 cover only run-identity, salvage-evidence-not-locatable, window-unknown, action-changed). tasks.md:217 (T019: 'resume explicit-path commit set / refusals (out-of-scope, absolute, .., unmerged entries, conflicts, no partial commit)') and tasks.md:223 (T022: 'reject absolute / .. / out-of-stage / unmerged entries (git ls-files -u non-empty) / unresolved conflicts / unresolved repo or spec_dir -> whole action refused exit 1') reproduce the refusal conditions with no reason pinned. Therefore the implementer of T022 must either emit an out-of-vocabulary reason (violating C-48) or pick an arbitrary in-vocabulary reason, and T019 cannot assert a deterministic reason value. Claim core, cited line numbers, and verbatim quotes were independently reproduced.

  **evidence_not_supported**（逐字）:

  > Minor scope paraphrase: 'absolute/.. paths' is literally stipulated in C-27 (recovery-program.contract.md:21) and T022 (tasks.md:223), not in C-28's own line (:22 says 候选路径落在 Stage Artifact Map 之外、spec 目录不可解析在 repo 之下); the statement's attribution of that phrase to C-28 is a paraphrase, though the quoted C-28 evidence text is verbatim and the refusal set is correctly drawn from C-27+C-28. T027 (tasks.md:241) is scoped to locks/concurrency/atomic write/idempotency and never enumerates resume path refusals, so 'T019/T027 cannot pin it' is true only vacuously for T027 (T019 is the actual gap carrier). The claim that an implementer 'must' emit an out-of-vocabulary reason or pick an unspecified in-vocabulary one is a contract-level deduction, not runtime-observed: T022 is unchecked [ ] and the recover resume path is not yet implemented in skills/external/sdd-loop-driver/scripts/loop-state.py, so no emitted reason value could be executed/observed. The verifier cannot observe whether a later stage closes the vocabulary or which in-vocabulary reason an implementer would choose. No hidden clause assigning a reason to these refusals was found.

#### `a3-F005` — verdict `pass` · `133-loop-state-recovery-a3-a3-F005.verdict.json`

- **check `a3-F005-evidence-recheck`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/133-loop-state-recovery/contracts/recovery-program.contract.md:20 (C-26), :12 (C-21), :14 (C-23), :11 (C-20), :45 (C-39); .specify/specs/133-loop-state-recovery/tasks.md:216 (T018), :222 (T021)

  **evidence_supported**（逐字）:

  > All quoted lines match verbatim. recovery-program.contract.md:20 (C-26) scopes the refusal (`result=refused`, `reason=window-unknown`, exit 1) explicitly to `--apply` and describes dry-run separately as 'dry-run 只报告计划（含解析到的窗口值；未知时 `steps` 说明拒绝原因且不写）' without pinning dry-run result/exit. :12 (C-21) says input refusals behave identically in dry-run and `--apply` (`result=refused`, exit 1, zero write); :14 (C-23) includes '窗口未知' in the `refused` class; :11 (C-20) pins any `result=refused` to exit 1. Uncited :45 (C-39) additionally names '窗口未知' among '输入拒绝'. tasks.md:216 (T018) pins 'unknown window refused(window-unknown) exit 1' with no dry-run/--apply split, and tasks.md:222 (T021) contains both 'refused reason window-unknown exit 1' and 'dry-run reports plan only', repeating the same tension. Thus the dry-run result value and exit code for unknown window are genuinely conflicted/underdetermined: reading C-26's dry-run clause as a plan report yields result=dry-run/exit 0, while C-21+C-23+C-20+C-39 yield result=refused/exit 1. HIGH severity is proportionate for a normative contract conflict affecting observable result/exit semantics, contract tests, and implementation.

  **evidence_not_supported**（逐字）:

  > The phrase '— a plan report, not a refusal' is an interpretation: C-26 does not literally state result=dry-run or exit 0 for dry-run unknown window, so the strict defect is conflict/underdetermination rather than an explicit two-way contradiction. The propagation_surface beyond the contract/tasks text is not observable in the current tree: skills/external/sdd-loop-driver/scripts/loop-state.py has no do_recover/--window/window-unknown references yet, tests/contract/test_loop_state_recovery_contract.py and tests/integration/test_loop_state_recovery_matrix.py do not exist, and .specify/specs/133-loop-state-recovery/verification.md does not exist; any divergence in implementation/verification readings is prospective, not observed. The finding also omits C-39 (:45), which would have reinforced its claim.

### 4.4 Unvalidated Findings（附录）

- **无 reject 行**：10 份 verdict 中 reject = 0；本线无被驳回 finding，无附录条目。

## 5. 开放 M/L 清单（Open MEDIUM/LOW — 转入 implement 关注）

终态开放 M/L = **44 条（25 MEDIUM / 19 LOW）**；按来源逐轮逐包计数如下（重复项按「来源轮次」计一次；明细全文见各 findings 文件，本表不复制正文）。

| 来源轮次 · 包 | 终态开放 M | 终态开放 L | 小计 | 代表性 id / 一句话 | 全量明细指针 |
|---|---|---|---|---|---|
| R1 · a1（carried residue） | 13 | 3 | 16 | `r2-a1-F001`（STR 引用约定 vs 正文复制，M）；`r2-a1-F002`（running 与非终态判定空白，M）；`r2-a1-F003`（`--window` 范围两读，M）；`r2-a1-F005`（占位 `run_id` 谓词未闭，M）；`r2-a1-F017`（065 SC 计数漂移，L） | `a1-findings.md` → `r2-a1-findings.md` |
| R1 · a2（carried residue） | 3 | 4 | 7 | `r2-a2-F001`（SC-003 条款映射 {C-62}，M）；`r2-a2-F002`（Constitution Check 行 III 证据 vs R-16，M）；`r2-a2-F003`（E-01 漏 retry/stall reason 字段，M）；`r2-a2-F005`（5 vs 6 条命令，L） | `a2-findings.md` → `r2-a2-findings.md` |
| R1 · a3（carried residue） | 4 | 7 | 11 | `r2-a3-F001`（C-55/C-56 表 vs 指针，M）；`r2-a3-F002`（C-53(b) 漏 `spine_stall_reason`，M）；`r2-a3-F003`（C-47 引用碰撞，M）；`r2-a3-F004`（C-04 裸键优先级，M）；`r2-a3-F006`（C-06 畸形缩合，L） | `a3-findings.md` → `r2-a3-findings.md` |
| R2 · r2-a1（新增） | 3 | 2 | 5 | `r2-a1-F014`（I1–I8 序未枚举，M）；`r2-a1-F015`（哨兵在场 `--salvage` 行为未定，M）；`r2-a1-F016`（FR-006(b) 漏 `spine_stall_reason`，M）；`r2-a1-F020`（保留声明失效，L）；`r2-a1-F021`（Feature 133 术语漂移，L） | `r2-a1-findings.md` |
| R2 · r2-a2（新增） | 1 | 2 | 3 | `r2-a2-F004`（plan:406 (b) 与 dry-run 窗口未知冲突，M）；`r2-a2-F009`（missing-context dry-run/apply 两读，L）；`r2-a2-F010`（salvage 重分类 × attempt-unknown 先后未定，L） | `r2-a2-findings.md` |
| R2 · r2-a3（新增） | 1 | 1 | 2 | `r2-a3-F005`（T031 reason 枚举漏 3 新码，M）；`r2-a3-F013`（C-70 ↔ tasks.md:84 重复，L） | `r2-a3-findings.md` |
| **合计** | **25** | **19** | **44** | 全量明细见 6 份 findings 文件（`test-evidence/analyze/*-findings.md`） | — |

- **开放 id 全量索引**：
  - M（25）= `r2-a1-F001`…`r2-a1-F016`（16 条）· `r2-a2-F001`…`r2-a2-F004`（4 条）· `r2-a3-F001`…`r2-a3-F005`（5 条）。
  - L（19）= `r2-a1-F017`…`r2-a1-F021`（5 条）· `r2-a2-F005`…`r2-a2-F010`（6 条）· `r2-a3-F006`…`r2-a3-F013`（8 条）。
- **R1 M/L 处置口径**（37 条：23 M + 14 L）：已闭合 2（`a2-F007`、`a3-F010`）· 重裁撤下 1（`a1-F006`）· carried 34（20 M + 14 L，全部开放至 implement 关注）。
- **代表项**均为 implement 前建议顺手闭合的 MEDIUM/LOW；口径 §7：LOW/MEDIUM only → proceed with suggestions。

## 6. Coverage Summary

| 核对项 | 读数（可由输入复算） | 结论 |
|---|---|---|
| 需求制品 | `requirements.md`：20 FR / 10 SC（`Path: final` 7 + `supporting` 3）/ 6 US / 27 场景 / 22 Edge / 16 Assumptions A-01…A-16 / 7 RS / 6 EP（5 verified / EP-003 unverified）/ 8 Shared Strings STR-001…STR-008 / Clarifications 5 Q&A + 1 addendum（l.404）；30 definition rows；20/20 FR 带 `**可复算判据**`；`validate-requirements.py` status ok，0 error / 0 warning（405 lines / 30 definition rows / 8 shared strings） | 结构完整 |
| FR↔SC | 全部 20 FR 被 ≥1 SC 载体具名（SC-001: FR-002/003/013；SC-002: FR-004/005；SC-003: FR-007/012/014；SC-004: FR-008/009；SC-005: FR-010；SC-006: FR-011；SC-007: FR-013/014/015；SC-008: FR-006/017/019；SC-009: FR-016/018；SC-010: FR-001/016/020）；每个 SC 具名 ≥1 承载 FR；RS-exclusion note 误引 SC-009 记 `r2-a1-F011`（M） | 闭合；1 处载体笔误记 M |
| 契约 | 4 份 / 70 clauses `C-01`…`C-70`（check-spine C-01…C-16 16 · recovery-program C-17…C-48 32 · interruption-forms C-49…C-57 9 · compatibility-and-tests C-58…C-70 13）；连续、唯一、`md-bold-closed`；每 clause 被 tasks `[green:]` 认领 70/70（无重复无缺口）；FR union 20/20 | 闭合 |
| 条款覆盖核算（只读复算，未传 `--freeze`） | `account-clause-coverage.py --spec-dir .specify/specs/133-loop-state-recovery`：status ok；claimed clauses 70；FR universe 20 / claimed 20 / uncovered 0；`clause-uncovered` pass（785，baseline-internal，0 beyond baseline）；`fr-uncovered` pass(0)；`clause-unparsable` fail(103，corpus-wide pre-existing)；`coverage-baseline-delta` pass(0)；0 error / 1 warning；baseline 785 names | 闭合 |
| 任务 | 52 行 `T001`…`T052`（52 open `[ ]`）；9 相位；`[P]` 仅 T001–T003；`[USn]` 仅 Phase 3–8；`[green:]` 70 refs / 70 unique clauses；`[blockedBy:]` 全部解析、严格在前（0 violations；无 blockedBy = T001–T004）；Tests Mode ON（`tasks.md:11`）；GATE-1…GATE-6；DoD-1…DoD-8；task `承载` FR union 20/20；SC-001…SC-010 均被引用（SC-009 via range `T051:312`）；R2 M/L 漂移记 `r2-a3-F002`、`r2-a3-F005`、`r2-a3-F008` | 覆盖闭合；漂移记 M/L |
| 检查清单问责（pass H） | quality checklist 40 items `CHK001`…`CHK040`（40 未勾，12 类，40/40 追溯锚 + 维度标签）；unchecked `[Gap]` = 1（`CHK016`）→ raised-as-finding `r2-a1-F005`；`unchecked + unraised + undispositioned = 1 + 1 + 0 → 0`；`checklists/requirements.md` 19/19 `[x]`（0 unchecked；l.18/l.42 两处曾虚绿项经 repair-r1 对齐；preservation-claim 漂移记 `r2-a1-F020` L） | 欠账 0 |
| Repair gates（repair-r1） | `validate-requirements.py` 0 error / 0 warning（405 lines / 30 definition rows / 8 shared strings）；`validate-tasks.py` PASS 0/0；`pre-analyze-check` requirements/plan/tasks 均 decision=pass errors=0 advisories=124 waived=0（fr=20 sc=10 tasks=52 clauses=70 files=13）；`decomposition-check --mode tasks` decision=proceed（fr 20 / task 52，ceilings 120/160）；`validate-decision-tensions.py` status ok（0/0；437 lines / 2 records；channel high 0）；`validate-checklist.py` status ok（40 items，traceable 40/40，0/0）；`doc-consistency-check` reader=pass 0 findings；硬约束复验：Input L10/L11 identical True/True、FR/SC 30 定义行（20/10）、条款连续 16/32/9/13 | 通过 |
| Zero-finding floor（§5.5） | R2 无 C/H → `r2-a3` 零 C/H 抽样重读：single-task-row FR coverage = 0（最小认领重数 2：FR-020 → T040/T049；FR-001/FR-005/FR-009/FR-010/FR-011 = 3 行）；抽样 FR-020 行（T040:289、T049:301）与 FR-011 行（T025:229、T019:220、T026:230）——声明与行内容相符 → 无新增覆盖 finding | 采样完成，0 新发现 |

## 7. Feature Linkage Summary

| 核对项 | 读数 | 结论 |
|---|---|---|
| 注册表 `.specify/features.md` | Feature 065 行 at `:77`，Status `Planned`；Last Updated 携带 2026-12-18 四条（clarify / plan / tasks / checklist）；`grep '^| 133 '` = 0 hits（无 Feature 133 行） | 链接在（绑定 065） |
| 详情 `.specify/features/065-loop-interruption-recovery.md` | `**Status**: Planned`；Latest Review l.21–27 同四条；Related Specifications l.103–109 列 133 spec / checklists / plan / tasks / gates | 链接在 |
| requirements § Related Feature | lines 13–25 声明 Feature ID 065 与 clarify 绑定裁定（不新建 133 行/详情）；与两载体一致 | 一致 |
| 漂移（LOW，不构成硬 linkage finding） | `r2-a1-F017`（065 SC 计数 17 vs 10，L）；`r2-a1-F020`（requirements checklist 原样保留声明失效，L）；`r2-a1-F021`（quality checklist 头部 "Feature 133" 术语漂移，L） | 记开放 M/L |
| **Feature Linkage %** | in-domain 可机械计算：FR→SC 20/20（100%）· SC→FR 10/10（100%）· task `承载` FR 20/20（100%）· registry/detail 绑定一致 | **100%**（in-domain） |

## 8. Constitution Alignment Issues

| 核对项 | 读数 |
|---|---|
| CRITICAL 宪法冲突（终态） | **0 条**（R1 检出的 2 条 CRITICAL 宪法型 finding `a3-F001`/`a3-F002` 经独立验证 confirm、repair-r1 `1bfd5b04a` 闭合、R2 判定 已闭合） |
| 结构读数 | plan `## Constitution Check` 26 行 I…XXVI 全 Pass（0 Fail/Partial，r2-a2 复算）；constitution v1.23.0 |
| R2 域内 | `r2-a3` 复核（in-domain）：clauses 70 连续唯一；`r2-a3` findings 中 constitution-conflict 类 = 0 条 |
| 残余关联观察（非原则冲突级 finding） | `r2-a3-F011`（LOW，duplication）：C-48 内联重述 15 词快照既有 reason 枚举，未指 owner 路径（XIV reference-not-copy 观察）；`r2-a3-F013`（LOW，duplication）：C-70 与 `tasks.md:84` 近乎逐字重复 gitignore 两检查点程序 |
| 结论 | **Constitution Alignment Issues：0 条 CRITICAL 冲突**；无原则违背级 finding |

## 9. Unmapped Tasks

- **Unmapped Tasks = 0**：52/52 任务行均有相位归属；70 个条款各有唯一 `[green]` 任务点；task `承载` FR union = 20/20；SC-001…SC-010 均被引用（SC-009 via range `T051:312`）；52 行全部带 ≥1 `承载 FR-` claim。
- **Advisory（不造成未映射任务）**：`r2-a3-F002`（C-53(b)/T034 漏 `spine_stall_reason`，M）· `r2-a3-F005`（T031 reason 闭集枚举漏 repair-r1 新增 3 码，M）· `r2-a3-F008`（T030 行重复 `承载 FR-014`，L）。

## 10. Systemic Observations

1. **修复残余传播族（partial-propagation residue）**：repair-r1 关闭 10 条确认 C/H 主句，但同语义从属面残留被 R2 检出——`r2-a3-F005`（T031 reason 闭集未同步新增 3 码）、`r2-a2-F004`（plan:406 (b) 未同步 dry-run 窗口未知读法）、`r2-a1-F015`（FR-007 重分类 × 哨兵在场未定）、`r2-a1-F016` 与 `r2-a3-F002`（FR-006(b)/C-53(b)/T034 漏 `spine_stall_reason`，requirements 与 contracts 镜像同缺）、`r2-a1-F020`（preservation claim 失效）。→ 修复同步面应把同语义所有从属句与投影副本列成清单一次扫清。
2. **澄清细节外置族（delegation-layer）**：多处判定细节仅存于 Assumptions/Clarifications，FR/SC/Edge 自身不自足——`r2-a1-F002`、`F004`、`F009`、`F010`、`F014`；`I1–I8` 固定序无枚举/owner（`r2-a1-F014`）。
3. **Shared-literal 卫生族**：`r2-a1-F001`（`[[STR-NNN]]` 约定与 FR 正文逐字复制并存；fence end marker 无 STR id）；`r2-a3-F011`（C-48 内联 15 词枚举）；`r2-a3-F013`（C-70 ↔ tasks.md:84 重复）。
4. **契约交叉引用/优先级族**：`r2-a3-F001`（C-55/C-56 表 vs 指针）、`r2-a3-F003`（C-52 的 C-47 引用碰撞）、`r2-a3-F004`（C-04 裸键优先级）、`r2-a3-F006`（C-06 "若非在" 畸形缩合）、`r2-a3-F007`（C-14 重述 C-01）。
5. **数据模型覆盖/分支族**：`r2-a2-F003`（E-01 未建模 `spine_retry_reason`/`spine_stall_reason`）、`r2-a2-F008`（缺 `--salvage`/`--evidence` 参数错误 exit 分支）、`r2-a2-F009`（`missing-context` dry-run/apply 两读）、`r2-a2-F010`（salvage 重分类 × attempt 未知先后未定）、`r2-a1-F005`/`F006`/`F012`。
6. **plan/provenance 漂移族**：`r2-a2-F001`（SC-003 条款映射 {C-62}）、`r2-a2-F002`（Constitution Check 行 III 证据 vs R-16）、`r2-a2-F005`/`F006`/`F007`（计数/EAS/声明块 LOW）。
7. **已证正向读数**：10/10 确认 C/H 已闭合；70/70 条款连续且唯一认领；52/52 任务、FR 20/20 认领；26/26 Constitution Check Pass；R2 无新增 C/H；account-clause-coverage status ok（uncovered beyond baseline 0）。

（以上为 cluster 级观察，不抬高任何单行 severity。）

## 11. Metrics

- **Total Reqs**：20 FR + 10 SC（另 6 US / 27 场景 / 22 Edge / 16 A / 7 RS / 6 EP / 8 STR / 5 Q&A + 1 addendum）。
- **Tasks**：52 行 / 9 相位 / 70 green claims（70 distinct clauses）/ DoD-8 / Gates GATE-1…GATE-6 / Tests Mode ON。
- **Coverage %**：clauses 70/70 claimed（100%）；FR 20/20（100%）；SC 引用 10/10（100%）；FR→SC 100%；task `承载` FR 20/20（100%）。
- **Feature Linkage %**：in-domain 100%。
- **Finding 总量（全轮 raw）**：91 条（R1 47 / R2 新增 44）→ **CRITICAL 2 / HIGH 8 / MEDIUM 48 / LOW 33**。
- **验证后 / 修复后终态**：原始 C/H 10 → confirm 10（全 已闭合）· downgrade 0 · reject 0；R2 新增 44（M25 / L19，C0 / H0）；**终态开放 44 条 = MEDIUM 25 / LOW 19 / HIGH 0 / CRITICAL 0**。
- **终态开放类别计数**：inconsistency 17 · ambiguity 15 · underspecification 5 · duplication 4 · coverage-gap 3 · constitution 0 · feature-linkage 0。
- **验证波**：sent 10 → confirm 10 / downgrade 0 / reject 0（downgrade 率 0/10；reject 率 0/10）。
- **门读数**：R2 新增经确认 C/H = 0；前轮经确认 C/H unresolved/partially = 0 → **门判定 PASS**。
- **清单欠账**：0（`[Gap]` 1 条已 raised-as-finding；requirements checklist 19/19 勾选）。

## 12. Rerun delta

### 12.1 R1（首轮）

- 无前轮基线；首轮检测 47 条（C 2 / H 8 / M 23 / L 14）；验证波 sent 10 → confirm 10 / downgrade 0 / reject 0；repair-r1 `1bfd5b04a` 联合修复 10 条确认 C/H（10 files，+230/-57；5 路径 PLAN-EDIT 全 minor；plan 约束审计 classification=declared；rebaseline 2aecb274f → `1bfd5b04a`）。

### 12.2 R2 vs R1（修复提交 `1bfd5b04a` 后全量重跑）

- **修复基线**：`1bfd5b04a`；3/3 读域被触碰（a1：`requirements.md`、`checklists/requirements.md`；a2：`data-model.md`、`research.md`；a3：3 份 contract 文件、`tasks.md`）→ 按增量复检协议强制全量重跑（r2-a1 / r2-a2 / r2-a3 均为 full rerun）。
- **Resolved Since Last Run（R1 经确认 C/H 10 条 + 非确认 M/L 2 条）**：
  - `a1-F001`（确认 HIGH）— repair-r1：FR-001 定义 `**Input**` 载荷为两条 `**Input**` 字段行原文；US6-3/SC-010/Source/checklists l.42 对齐；`r2-a1` 判 已闭合。
  - `a1-F002`（确认 HIGH）— repair-r1：SC-010 五要件重写（基线 hash、比较单元、允许差异集、补集+结构不变量、推翻条件+命令）；Source :359 重复；checklists l.18 对齐；`r2-a1` 判 已闭合。
  - `a1-F003`（确认 HIGH）— repair-r1：`--salvage` 合法性统一为「重分类后的裁决动作」；FR-007/FR-008/FR-009/US3-3/Edge/A-09/SC-004 对齐 + Clarifications addendum l.404；`r2-a1` 判 已闭合。
  - `a1-F004`（确认 HIGH）— repair-r1：Edge Cases l.187 与 FR-002 同一读法（两键 MUST 缺席，不得为 `none`）；`r2-a1` 判 已闭合。
  - `a2-F001`（确认 HIGH）— repair-r1：E-05 ⑨ attempt 已知前提 + 未知降级 `retry(attempt-unknown)`；E-06 numeric string；E-12/V-14/R-12/C-27/C-28/C-37/C-48 对齐；`r2-a2` 判 已闭合。
  - `a3-F001`（确认 CRITICAL）— repair-r1：C-70 补两检查点 + owner 指针 + `gitignore-gate.py`；tasks.md 全局段/GATE-6/T001/T022/T045/T049/T050/T052 及 9 个 `notes/` 写入行；`r2-a3` 判 已闭合。
  - `a3-F002`（确认 CRITICAL）— repair-r1：DoD-1 行内 `<!-- deferred: reason -->` + grep 等式；GATE-3 `[~]` 计数门控；T052 同步；`r2-a3` 判 已闭合。
  - `a3-F003`（确认 HIGH）— repair-r1：C-51 存活证据仅 pid_alive / heartbeat_fresh；watchbeat_fresh 为 065 SN-34 驱动者存在条件、不参与存活判定；T006/T008/T033/T034/R-07 同步；`r2-a3` 判 已闭合。
  - `a3-F004`（确认 HIGH）— repair-r1：C-48 新增 `path-out-of-stage`/`unmerged-entries`/`attempt-unknown`；`missing-context` 扩展；C-23/C-27/C-28/C-37、E-12/V-14/R-12、T019/T022/T027 对齐；`r2-a3` 判 已闭合。
  - `a3-F005`（确认 HIGH）— repair-r1：C-26 dry-run 与 `--apply` 均 `refused(window-unknown)` exit 1 零写；C-20/C-21/C-23、data-model §2.2/V-18、R-10/R-16b、T018/T021 对齐；`r2-a3` 判 已闭合。
  - `a2-F007`（R1 MEDIUM）— repair-r1：`spine_recovery_attempt` 值域改为 numeric string（缺失按 0，不写空串/`unknown`）；`r2-a2` 判 已闭合。
  - `a3-F010`（R1 MEDIUM）— repair-r1：T045 backup 改为 `git stash`/`git restore` 或受制裁根副本 + `gitignore-gate.py check-ignore`，禁 `.bak`/`.backup`/`.orig`；`r2-a3` 列 Resolved since last run。
- **重裁撤下（1 条，非缺陷）**：`a1-F006`（R1 MEDIUM）由 `r2-a1` 复核重裁为非缺陷并撤下——FR-006 l.222「三条规则与调用点」读作规则 (a)–(c) + 调用点 (d)，与 SC-008 四项一致。
- **New Since Last Run（10 条，全部 C0 / H0）**：
  - `r2-a1-F014`（MEDIUM — I1–I8 固定序未枚举/无 owner）、`r2-a1-F015`（MEDIUM — 末行哨兵在场时 `resume` + `--salvage` 行为未定）、`r2-a1-F016`（MEDIUM — FR-006(b) 漏 `spine_stall_reason`）、`r2-a1-F020`（LOW — requirements checklist 原样保留声明在 repair-r1 后失效）、`r2-a1-F021`（LOW — quality checklist 头部 "Feature 133" 术语漂移）；
  - `r2-a2-F004`（MEDIUM — plan:406 (b) 与 research/data-model dry-run 窗口未知读法冲突）、`r2-a2-F009`（LOW — `refused(missing-context)` dry-run/apply 两读）、`r2-a2-F010`（LOW — `--salvage` 重分类 × attempt-unknown 先后/取值未定义）；
  - `r2-a3-F005`（MEDIUM — T031 stale recover-reason 枚举漏 3 新码）、`r2-a3-F013`（LOW — C-70 ↔ tasks.md:84 近重复 gitignore 程序）。
- **carried over（34 条，20 M + 14 L）**：a1 16（`r2-a1-F001`…`F013` M 13 + `r2-a1-F017`…`F019` L 3）+ a2 7（`r2-a2-F001`…`F003` M 3 + `r2-a2-F005`…`F008` L 4）+ a3 11（`r2-a3-F001`…`F004` M 4 + `r2-a3-F006`…`F012` L 7）。
- **Headline**：前轮确认 C/H 全部清零（10/10 已闭合）与 R2 复跑未见新确认 C/H（0）为两个独立陈述，本报告二者同时成立 → **门判定 PASS**。

## 13. 只读阶段证据摘录（repair-r1 gates + repair 记录）

来源：`test-evidence/repair-r1-gates.txt`、`test-evidence/repair-r1.md`（均只读引用）。

| 门 | 命令 / 文件 | 读数 | 判定 |
|---|---|---|---|
| Gate 1 | `validate-requirements.py requirements.md` | `status: ok`；7 项检查全 pass（id-contiguous / doc-order / ref-resolvable / marker-count / dup-id / path-marker / assumptions-required）；405 lines / 30 definition rows / 8 shared strings；**0 error(s), 0 warning(s)**；rc=0 | 通过 |
| Gate 2 | `validate-tasks.py tasks.md` | **PASS** — 0 error(s), 0 warning(s)；rc=0 | 通过 |
| Gate 3 | `pre-analyze-check.py --stage {requirements, plan, tasks}` | **decision=pass** ×3；errors=0；advisories=124；waived=0；fr=20 sc=10 tasks=52 clauses=70 files=13；rc=0 | 通过 |
| Gate 4 | `decomposition-check.py --mode tasks` | **decision=proceed**；`{fr_count: 20, task_count: 52, fr_ceiling: 120, task_ceiling: 160}`；reasons `[]`；rc=0 | 通过 |
| Gate 5 | `validate-decision-tensions.py --spec …` | `status: ok`；0 error / 0 warning；六标签全 pass；scanned 437 lines / 2 records；channel `{value_domain: HIGH-or-0, high: 0}`；rc=0 | 通过 |
| Gate 6 | `account-clause-coverage.py --spec-dir …` | claimed clauses 70；baseline 785 names；uncovered beyond baseline 0；FR 20/20；`clause-uncovered` pass(785) · `fr-uncovered` pass(0) · `clause-unparsable` fail(103，corpus-wide pre-existing) · `coverage-baseline-delta` pass(0)；0 error / 1 warning；status ok；rc=0 | 通过 |
| Gate 7 | `doc-consistency-check.py --faces reader --path checklists/requirements-quality-2026-12-18.md` | `faces: reader=pass`；files_scanned 1；findings 0；rc=0 | 通过 |
| Gate 8 | `validate-checklist.py … --requirements requirements.md --json` | `status=ok errors=0 warnings=0 lines=101 items=40 traceable=40 ratio=1.0`；五项检查全 pass；rc=0 | 通过 |
| Hard-constraint | repair-r1 内联复验 | Input L10 identical: True · Input L11 identical: True；Flow Class execution / Flow Type -；FR/SC 定义行 30（20/10）；check-spine 16 连续、compatibility-and-tests 13 连续、interruption-forms 9 连续、recovery-program 32 连续 | 通过 |
| Repair 记录 | `repair-r1.md` | Findings closure 10/10（逐条写明 what changed / where）；5 条 PLAN-EDIT 声明（`interruption-forms` C-51 · `recovery-program` C-23/C-26/C-27/C-28/C-30/C-37/C-48 · `compatibility-and-tests` C-70 · `data-model` E-05/E-06/E-12/§2.2/V-14/V-18 · `research` R-07/R-10/R-12/R-16a/R-16b）；`plan.md`/`quickstart.md`/`feature-ref.md` 零改动；FR/SC 定义集不变（20 FR / 10 SC，无语义范围扩张）；Anomalies 未发现异常 | 已声明 |
| 提交 / 基线 | `1bfd5b04a`（10 files，+230/-57） | 含 8 个规格制品 + `repair-r1.md` + `repair-r1-gates.txt`；plan 约束审计 base=`dc538ccd9` head=`1bfd5b04a`，touched_paths 5（contracts×3、data-model.md、research.md），undeclared=false，classification=declared（minor ×5）；rebaseline 事件：prev_baseline=`2aecb274f` → new_baseline=`1bfd5b04a`，`approved_baseline_commit=1bfd5b04a` | 已落盘 |

## 14. 只读声明、输入质量记录与限制

- **写面**：本文件（`.specify/specs/133-loop-state-recovery/test-evidence/analyze/merged-report.md`）与 `.specify/specs/133-loop-state-recovery/test-evidence/analyze.jsonl`（E3 `stage-status` 行）；另按「Wrap-up 记账例外」写 run-determination / exec-quant / feedback 记录与 close-out receipt。未修改任何 findings / verdict / repair 记录 / repair gates 输入；未提交、未 push、未派发子代理、未加载驱动技能、未写状态脊、未写 `journal.md`、未改 tracked 文件。
- **输入清单披露**：findings 6 份（R1 3 + R2 3）；repair 记录 2 份（`repair-r1.md` / `repair-r1-gates.txt`）；verdict 10 份（`wp/133-loop-state-recovery-a1-a1-F001`…`F004`、`…-a2-a2-F001`、`…-a3-a3-F001`…`F005`），与派发描述「R1 10 份，全 confirm」一致，无缺失、无多余。
- **输入质量记录**：
  - findings 6 份异常行：`a1-findings.md`（l.8 / l.239）与 `r2-a1-findings.md`（l.9 / l.207）带显式 `Execution anomalies: 未发现异常`；`a2-findings.md`（l.9）与 `r2-a2-findings.md`（l.11）带 `anomaly: 未发现异常（无就地修复…）`；`a3-findings.md` / `r2-a3-findings.md` 未单列异常行，文件内亦未记录异常；`repair-r1.md` 记 `**Anomalies**: 未发现异常`。
  - `r2-a1` / `r2-a2` / `r2-a3` 复述 R1 finding id 的条目为 closure ledger / carried-over 映射行（非新声明）；按「先声明先得」，R1 定义保留，`r2-*` 指针指向状态副本；跨包新声明重复 id = 0。
  - 10 份 verdict 顶层 `verdict=pass`，`checks[0].result` 为字面 `confirm`，`severity_after` 与原严重级一致（2 CRITICAL + 8 HIGH）；所有两边界字段均为完整单行字符串，已逐字承载于 §4.3。
  - 归并者机械复算（如实披露，未改写任何输入判定/严重级/四态原文）：R1 = 47（a1 21 / a2 9 / a3 17；C2/H8/M23/L14）；R2 = 44（r2-a1 21 / r2-a2 10 / r2-a3 13；C0/H0/M25/L19）；终态开放 44 = M25/L19；开放类别计数 inconsistency 17 · ambiguity 15 · underspecification 5 · duplication 4 · coverage-gap 3；归并者另跑一次只读 `account-clause-coverage.py --spec-dir .specify/specs/133-loop-state-recovery` 复算（status ok，claimed 70，FR 20/20，uncovered beyond baseline 0，0 error / 1 warning `clause-unparsable 103`，未传 `--freeze`）。
- **限制**：各包 read domain 为文件级互斥，cross-domain 事项仅作提及、未作判定依据；M/L 未经独立验证（按 §5.5 免验）；findings / verdict 的原始判定与严重级未被本归并改写；本阶段为只读阶段，未运行任何测试（E3 `status=not-run-docs-only`）。

---

_归并完成：2026-12-18 · stage-integrator · 输入 counts: findings 6 份 / repair 记录 2 份 / verdict 10 份 · 写面 2 文件（merged-report.md + analyze.jsonl）+ wrap-up 记账与 close-out receipt_
