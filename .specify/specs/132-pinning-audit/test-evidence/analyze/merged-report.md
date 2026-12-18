# analyze 合并报告 — 132-pinning-audit

- **Line / stage**: `132-pinning-audit` / `analyze`（6 轮收敛：R1–R5 全量重读 + R6 增量复检；stage-integrator 确定性归并）· run `r20261218T024023Z-132a` · 2026-12-18
- **归并者**: stage-integrator 确定性归并；本报告为 analyze 阶段的唯一合并分析报告（E3 `stage-status` 行见 `test-evidence/analyze.jsonl`）
- **归并规则（确定性）**: 轮次时间序 `R1 → R2 → … → R6`；轮内包序 `a1 → a2 → a3`；节内按 finding id 字典序；跨包/跨轮重复 id 先声明先得（保留指针指向被抑制副本）。**跨包/跨轮重复 finding id 实测 = 0**（105 个 finding 定义 id 全量唯一；`a1` 11 · `a2` 5 · `a3` 6 · `r2-a1` 14 · `r2-a2` 5 · `r2-a3` 8 · `r3-a1` 13 · `r3-a2` 5 · `r3-a3` 6 · `r4-a1` 9 · `r4-a2` 4 · `r4-a3` 6 · `r5-a1` 7 · `r5-a2` 3 · `r5-a3` 3 · `r6-a3` 0）。
- **输入 findings（16 份 + 5 份修复记录，全部只读）**: R1 `a{1,2,3}-findings.md`；R2 `r2-a{1,2,3}-findings.md`；R3 `r3-a{1,2,3}-findings.md`；R4 `r4-a{1,2,3}-findings.md`；R5 `r5-a{1,2,3}-findings.md`；R6（增量复检）`r6-a3-findings.md`；`repair-r{1..5}.md`。
- **输入 verdict（9 份，全 `confirm`）**: R1 3 + R2 2 + R3 1 + R4 2 + R5 1；R6 无 C/H 无验证波（`wp/132-pinning-audit-verify-{a1-f001,a1-f002,a2-f001,r2-a3-f001,r2-a3-f002,r3-a3-f001,r4-a2-f001,r4-a3-f001,r5-a3-f001}.verdict.json`）。
- **输入轮次闸门读数（5 份）**: `test-evidence/repair-r{1..5}-gates.txt`；每轮 analyze 派发、验证波与门判定记录经状态脊 `.specify/state/132-pinning-audit.md`（只读引用，未改写）；R6 复用声明源 `.specify/.tmp/sdd-loop/tmp/132-pinning-audit/analyze-r6-reuse.json`（只读）。
- **四态词表归一**: `fixed` / `resolved` → **已闭合**；`partially` / `partially-resolved` → **部分**；`open` / `unresolved` → **未闭合**；`deferred`（具名延后）→ **具名延后**。
- **前轮 C/H 四态判定依据**: `repair-r{n}.md` 的 `Findings → fixes (closure)`（逐条点名 closed）+ 状态脊各轮 U4 判定 `PASS`（repair-r1..r5 均 PASS）；R6 的 `Round record` 携带 `carried finding disposition`（`r5-a3-F001: fixed`）。R1–R5 为全量重读（不参考前轮 findings 文件）；R6 为增量复检（a1/a2 域按 sha256 声明复用）。
- **归并原则**: 不改变任何输入包内的判定、严重级与四态原文；只做归并、计数与门读数；全部计数可由上述输入逐条复算（16 份 findings 的 `### <id> · <SEVERITY> · <category>` 行机械复算 = 105 条：CRITICAL 0 / HIGH 9 / MEDIUM 49 / LOW 47）。

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 | 包（派发顺序） | 新增 C | 新增 H | 新增 M | 新增 L | 前轮 C/H 四态（已闭合 / 部分 / 未闭合 / 具名延后） | 独立验证波 sent / confirm / downgrade / reject | 修复提交 |
|---|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 0 | 3 | 12 | 7 | n/a（首轮检测） | 3 / 3 / 0 / 0 | `010780aed`（repair-r1：3/3 确认 H 闭合） |
| R2 | r2-a1 → r2-a2 → r2-a3 | 0 | 2 | 12 | 13 | **已闭合 3 · 部分 0 · 未闭合 0 · 具名延后 0**（前 1 轮累计经确认 C/H；repair-r1，U4 PASS） | 2 / 2 / 0 / 0 | `ace1e803e`（repair-r2：2/2 确认 H 闭合） |
| R3 | r3-a1 → r3-a2 → r3-a3 | 0 | 1 | 10 | 13 | **已闭合 5 · 部分 0 · 未闭合 0 · 具名延后 0**（前 2 轮累计经确认 C/H；repair-r1..r2，每轮 U4 PASS） | 1 / 1 / 0 / 0 | `b09922a66`（repair-r3：1/1 确认 H 闭合） |
| R4 | r4-a1 → r4-a2 → r4-a3 | 0 | 2 | 7 | 10 | **已闭合 6 · 部分 0 · 未闭合 0 · 具名延后 0**（前 3 轮累计经确认 C/H；repair-r1..r3，每轮 U4 PASS） | 2 / 2 / 0 / 0 | `c0213df1a`（repair-r4：2/2 确认 H 闭合） |
| R5 | r5-a1 → r5-a2 → r5-a3 | 0 | 1 | 8 | 4 | **已闭合 8 · 部分 0 · 未闭合 0 · 具名延后 0**（前 4 轮累计经确认 C/H；repair-r1..r4，每轮 U4 PASS） | 1 / 1 / 0 / 0 | `3889e3a0e`（repair-r5：1/1 确认 H 闭合） |
| R6（增量复检） | r6-a3 | 0 | 0 | 0 | 0 | **已闭合 9 · 部分 0 · 未闭合 0 · 具名延后 0**（前 5 轮累计经确认 C/H；repair-r1..r5，每轮 U4 PASS） | 0 / 0 / 0 / 0（无 C/H，无验证波） | —（无新增 C/H，无 repair-r6；HEAD 保持 `3889e3a0e`） |
| **合计** | 15 个全量包 + 1 个增量包 | **0** | **9** | **49** | **47** | **已闭合 9 · 部分 0 · 未闭合 0 · 具名延后 0** | **9 / 9 / 0 / 0** | 5 份修复提交（repair-r1..r5） |

**逐包新增计数（检测原始读数，可由各 findings 文件复算）**

| 轮次 | 包 | C | H | M | L | 合计 |
|---|---|---|---|---|---|---|
| R1 | a1 | 0 | 2 | 8 | 1 | 11 |
| R1 | a2 | 0 | 1 | 2 | 2 | 5 |
| R1 | a3 | 0 | 0 | 2 | 4 | 6 |
| R2 | r2-a1 | 0 | 0 | 7 | 7 | 14 |
| R2 | r2-a2 | 0 | 0 | 2 | 3 | 5 |
| R2 | r2-a3 | 0 | 2 | 3 | 3 | 8 |
| R3 | r3-a1 | 0 | 0 | 4 | 9 | 13 |
| R3 | r3-a2 | 0 | 0 | 3 | 2 | 5 |
| R3 | r3-a3 | 0 | 1 | 3 | 2 | 6 |
| R4 | r4-a1 | 0 | 0 | 5 | 4 | 9 |
| R4 | r4-a2 | 0 | 1 | 1 | 2 | 4 |
| R4 | r4-a3 | 0 | 1 | 1 | 4 | 6 |
| R5 | r5-a1 | 0 | 0 | 6 | 1 | 7 |
| R5 | r5-a2 | 0 | 0 | 2 | 1 | 3 |
| R5 | r5-a3 | 0 | 1 | 0 | 2 | 3 |
| R6 | r6-a3（增量复检） | 0 | 0 | 0 | 0 | 0 |
| **合计** | 15 + 1 包 | **0** | **9** | **49** | **47** | **105** |

- **全轮合计** 105 条 finding 定义（R1 22 / R2 27 / R3 24 / R4 19 / R5 13 / R6 0）；新增原始 **C 0 / H 9 / M 49 / L 47**。
- **9 条原始 C/H 的验证后分解**: confirm 9 · downgrade 0 · reject 0 → **经确认 C/H 共 9 条**（全部 HIGH · inconsistency；R1 3 + R2 2 + R3 1 + R4 2 + R5 1；R6 0；无 CRITICAL）。
- **验证波合计**: sent 9 / confirm 9 / downgrade 0 / reject 0（downgrade 率 0/9；reject 率 0/9）。
- **前轮 C/H 四态口径**: 仅统计「经确认 C/H」；R(n) 行统计前 n-1 轮累计经确认 C/H 在该轮判定时点的状态；终态 9/9 已闭合。
- **修复轮确定性门读数（repair-r1..r5，5 份 gates 一致）**: `validate-requirements.py` 0 error / 0 warning（369 lines / 30 definition rows / 8 shared strings）；`validate-tasks.py` PASS 0/0；`pre-analyze-check --stage requirements|plan|tasks` 均 decision=pass errors=0 advisories=129 waived=0；`decomposition-check --mode tasks` decision=proceed（fr_count 20 / task_count 48）；`validate-decision-tensions.py` status ok 0 error / 0 warning（450 lines / 3 record(s)）；`account-clause-coverage.py` claimed clauses 33 / FR 20/20 / uncovered 0 / status ok（1 条既有 `clause-unparsable` 跨 corpus warning，0 error）；R1 另跑 `validate-checklist.py` status ok 0/0（99 lines / 40 items / traceable 40 / ratio 1.0），R2–R5 checklist 未触碰未复跑。

## 2. 最终门判据读数（Final gate reading）

| 判据 | 读数 | 判定 |
|---|---|---|
| ① R6 新增经确认 CRITICAL/HIGH = 0 | R6 增量复检（r6-a3）：新增 C 0 / H 0 / M 0 / L 0 → 无 C/H 可派发验证波（sent 0）→ **经确认 C/H = 0** | **通过** |
| ② 全部前轮经确认 C/H 的 unresolved/partial = 0 | 前轮经确认 C/H 共 **9** 条（R1 3：`a1-F001`、`a1-F002`、`a2-F001` · R2 2：`r2-a3-F001`、`r2-a3-F002` · R3 1：`r3-a3-F001` · R4 2：`r4-a2-F001`、`r4-a3-F001` · R5 1：`r5-a3-F001`）→ 四态 **已闭合 9 · 部分 0 · 未闭合 0 · 具名延后 0** → unresolved/partial = **0** | **通过** |

**门判定：PASS**。

- 两条读数为真且互不替代（rerun-delta 纪律）：① **新检出干净的复检**——R6 新增经确认 C/H = 0（R6 增量复检新增 0 条，无验证波）；② **前轮账已清零**——前轮 9 条经确认 C/H 全部有闭合证据：逐条由 repair-r1..r5 的 `Findings → fixes (closure)` 点名 closed，对应提交 `010780aed` / `ace1e803e` / `b09922a66` / `c0213df1a` / `3889e3a0e`，且每轮 U4 判定 PASS。终态四态：已闭合 9 · 部分 0 · 未闭合 0 · 具名延后 0 → unresolved/partial = 0。
- 非门阻塞项：终态开放 M/L **12 条**（8 MEDIUM / 4 LOW，末轮实际读数：R5 全量 a1/a2 域（R6 声明复用）+ R6 a3 carried，见 §5）；口径 §7「LOW/MEDIUM only → proceed with suggestions」，转 implement 关注。
- 本线无 downgrade / reject（9/9 verdict `confirm`，`severity_after` 与原严重级一致 = HIGH）；无 Unvalidated Findings 附录。未改写任何输入判定或严重级。

## 3. 归并主表（经确认 CRITICAL/HIGH · 9 条）+ 逐轮 × 包明细

### 3.1 主表：经确认 CRITICAL/HIGH（9 条，全部已闭合）

| ID | 轮次 · 包 | Category | propagation_surface | Severity | Location(s) | Summary | Disposition |
|---|---|---|---|---|---|---|---|
| a1-F001 | R1 · a1 | inconsistency | `SC-005 / SC-007 验收判据与既有 pinning 守卫测试（tests/contract/test_pinning_*.py）` | HIGH（validated: confirm） | `.specify/specs/132-pinning-audit/requirements.md:317` (SC-005) · `:319` (SC-007) · `:224` (FR-019) · `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:63` (CHK029) | SC-005 要求「既有 pinning 守卫绿」（绝对绿），而 SC-007 与 FR-019 把同一批守卫的验收判据定为相对冻结基线的零新增失败（`comm -13` 为空）；同一对象存在两条互不相容的验收判据。 | 已闭合 — repair-r1 `010780aed`：SC-005/RS-009/US3 统一为「相对冻结基线零新增失败（失败名 `comm -13` 为空，判据同 SC-007 / FR-019）」；contracts 可追溯性行与 CHK029 引用对齐。 |
| a1-F002 | R1 · a1 | inconsistency | `SC-009 验收判据 / plan.md § Expected Artifact Set / 变更集守卫` | HIGH（validated: confirm） | `.specify/specs/132-pinning-audit/requirements.md:321` (SC-009) · `:365` (clarify) · `:225` (FR-020) · `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:81` (CHK038) | SC-009 的包含性声明以「plan.md § Expected Artifact Set 具名成员 ∪ 本特性规格子树证据类」为允许差异集，未命名/未派生 `checklists/requirements-quality-2026-12-18.md`、`checkpoints/`、`journal.md`、`.specify/features/120-pinning-methodology.md` 等强制产出路径，且「本特性规格子树证据类」为未定义聚合词，允许差异集不能从需求文本机械推导。 | 已闭合 — repair-r1 `010780aed`：SC-009 允许差异集改为 EAS 具名成员 ∪ `.specify/specs/132-pinning-audit/` 路径前缀下全部文件 ∪ `.specify/features/120-pinning-methodology.md`（移除未定义聚合词）；plan/contracts/tasks/checklist 对齐。 |
| a2-F001 | R1 · a2 | inconsistency | `scripts/python/pin-audit.py`（标签发射决策）、`tests/contract/test_pin_audit_engine.py`（标签断言） | HIGH（validated: confirm） | `data-model.md:64` (E-5a) · `:138` (V-03) · `:18` (E-1) · `:77` (E-6) · `:120` (I-01) | 同一谓词「主 `site` 不在 `sites` 内」被两条规则归入两个不同 finding 标签：E-5a 判为 `emphasis-incomplete`，而 E-1 把「含主 `site`」列为 `sites` 字段约束、V-03 判「违规」、E-6/I-01 将字段矩阵违规归为 `invalid-declaration`，二者互不相容。 | 已闭合 — repair-r1 `010780aed`：唯一标签定为 `emphasis-incomplete`；`invalid-declaration` 明确排除该谓词（E-1/E-5a/E-6/I-01/I-02/I-04/V-03/FR-005/Edge/C-02/C-13/T019 对齐）。 |
| r2-a3-F001 | R2 · r2-a3 | inconsistency | `scripts/python/pin-audit.py` 标签发射（T019/T020）与 `tests/contract/test_pin_audit_engine.py` 标签矩阵 fixture（T004） | HIGH（validated: confirm） | `contracts/declaration-and-emphasis.contract.md:11` (C-01) · `:15` (C-03) · `contracts/audit-entry.contract.md:17` (C-13) · `tasks.md:195` (T019) · `:196` (T020) | 对同一情形（声明块的 `site` 标题在目标文件中缺失或重复出现），C-01 邻接性条款归为 `invalid-declaration`（不误报 `stale-pin`），C-03 locator 解析条款归为 `stale-pin`，而 C-13 要求十个标签「不重叠、不遗漏」；契约未规定两条判定的先后或优先级。 | 已闭合 — repair-r2 `ace1e803e`：确立「site locator 解析（C-03）先行于 C-01 邻接性判定；不可解析只记 `stale-pin`、不适用邻接性」；C-01/C-03/C-13、data-model E-6/I-05/V-04/V-05、tasks T019/T020 对齐。 |
| r2-a3-F002 | R2 · r2-a3 | inconsistency | `T042 范围闭包审计输出（test-evidence/scope-closure.txt、verification.md § Scope readings）及其 assert violation count 0 断言` | HIGH（validated: confirm） | `contracts/owner-and-sensors.contract.md:19` (C-25) · `tasks.md:251` (T042) · `:23` (DoD-6) · `:39-88` (Plan-Derived Coverage) | T042 把规格子树允许类枚举为三个证据路径（`test-evidence/`、`notes/`、`coverage-baseline.txt`）且不含 `.specify/features/120-pinning-methodology.md`，与 C-25/DoD-6 的允许差异集（规格子树路径前缀下全部文件 ∪ EAS 具名成员 ∪ 120 文件）不一致；按字面执行会把 `requirements.md`、`checklists/*` 等判为 violation，与 T042 自身 `assert violation count 0` 冲突。 | 已闭合 — repair-r2 `ace1e803e`：T042 分类类改为 EAS 成员 / `.specify/specs/132-pinning-audit/` 路径前缀下全部文件 / `.specify/features/120-pinning-methodology.md` / violation，与 SC-009/C-25/DoD-6 一致。 |
| r3-a3-F001 | R3 · r3-a3 | inconsistency | `scripts/python/pin-audit.py`（`unreadable-carrier` 发射与退出 3 实现）与 `tests/contract/test_pin_audit_engine.py`（不可读载体/不可读目标 fixture 断言） | HIGH（validated: confirm） | `contracts/declaration-and-emphasis.contract.md:15` (C-03) · `contracts/audit-entry.contract.md:17` (C-13) · `:23` (C-16) · `tasks.md:196` (T020) | `unreadable-carrier` 标签与退出 3 的触发条件在两份契约间不一致——C-03 把「载体或目标不可读」都记为 `unreadable-carrier` 并强制退出 3，而 C-13 的标签条件表把它限定为「扫描面文件不可读，每文件一条」并宣称每个标签恰一组条件、不重叠不遗漏，C-16 又把退出 3 表述为「至少一个不可读载体」。 | 已闭合 — repair-r3 `b09922a66`：统一触发域为「扫描面文件或 locator 目标文件不可读（OSError / UnicodeDecodeError）→ `unreadable-carrier`，每不可读路径一条（按解析后的绝对路径去重），line 1，identity `—`，强制退出 3」；C-03/C-13/C-16、data-model E-2/E-6/E-8/I-11/I-13/V-06/V-13、tasks T020/T026 对齐。 |
| r4-a2-F001 | R4 · r4-a2 | inconsistency | `计划 → 任务 / 实现（scripts/python/pin-audit.py 的 finding identity 输出与 tests/contract/test_pin_audit_engine.py 守卫断言）` | HIGH（validated: confirm） | `data-model.md:64` (E-5a) · `:75` (E-6 字段表 `identity`) · `:77` (E-6 标签锚点) | 同一 `emphasis-incomplete` finding 在「`sites` 列出的站点无 pin 声明」情形下的 `identity` 被两处规则赋予互斥取值——E-5a 取该缺失站点条目，E-6 字段表取声明（该 emphasis 声明）的 site locator（E-6 同处又把该情形锚定在 emphasis 声明）。 | 已闭合 — repair-r4 `c0213df1a`：三处统一为锚定 emphasis 声明的 site locator（E-5a/E-6 字段表/E-6 标签锚点），与通用规则「声明类 finding identity = 锚点声明的 site locator」一致。 |
| r4-a3-F001 | R4 · r4-a3 | inconsistency | `tasks.md T025 / T027 → 引擎 scripts/python/pin-audit.py 实现（预算委派子进程调用次数约束）` | HIGH（validated: confirm） | `contracts/audit-entry.contract.md:25` (C-17) · `contracts/declaration-and-emphasis.contract.md:27` (C-09) · `tasks.md:201` (T025) · `:203` (T027) | C-17 把唯一允许的子进程限定为「预算委派对既有 `skill-shape.py` 的一次调用」，而 C-09 要求 `skills` 族载体按 `<carrier>` 逐个委派调用 `skill-shape.py`；存在 ≥2 个携带 inline pin 的 skills 载体时两条约束对同一对象互相排斥。 | 已闭合 — repair-r4 `c0213df1a`：per-carrier 基数统一为「每个携带 inline pin 的 `skills` 族载体恰一次，总次数 = 该等载体数」；C-17/C-09/T025/T027/V-16/R9 对齐。 |
| r5-a3-F001 | R5 · r5-a3 | inconsistency | `任务执行顺序（tasks.md 行级 blockedBy 图 → /speckit.implement 派发顺序）→ T009 红跑证据与 GATE-5 red-run record` | HIGH（validated: confirm） | `tasks.md:175-178` (T010–T013) · `:158` · `:287` · `:95` | US2 的四条事实文件创建行 T010–T013 缺少 `[blockedBy: T009]` 依赖标签，与同文件声明的「T010 起内容编辑 MUST NOT 先于 T009 红跑」及「US2 依赖 T009」相矛盾，也与其余内容编辑行 T017/T030/T035/T044 显式带 `[blockedBy: T009]` 的写法不一致。 | 已闭合 — repair-r5 `3889e3a0e`：T010–T013 各补 `[blockedBy: T009]`；48 行扫描无其他内容编辑行遗漏（T010–T048 全部可达 T009）；`validate-tasks.py` PASS。 |

> 处理出口：9 条全部 `confirm`（无 downgrade 行、无 reject 行）；downgrade 清单 0、reject 清单 0。逐字验证者边界见 §4.3。

### 3.2 逐轮 × 包归并明细（15 个全量包 + 1 个增量包；节内 id 字典序）

| 轮·包 | 计数 C/H/M/L（合计） | C/H 验证与处置 | M/L 代表（字典序首个 M / L，各一句） | 明细指针 |
|---|---|---|---|---|
| R1 · a1 | 0/2/8/1 (11) | 2H → confirm 2 → 已闭合（repair-r1 `010780aed`）<br>IDs: a1-F001, a1-F002 | `a1-F003`：FR-012 扫描面含 `templates` 族，但 FR-008/Edge/SC-004 只给出 `skills`/`instruction`/`shared` 的预算读数，`templates` 族 inline 载体预算读数无规则。<br>`a1-F010`：Feature 120 详情 Related Specifications 仍把 spec 132 标注为 `Draft`，与注册表/132 详情的 `Planned` 不一致。 | `a1-findings.md` |
| R1 · a2 | 0/1/2/2 (5) | 1H → confirm 1 → 已闭合（repair-r1 `010780aed`）<br>IDs: a2-F001 | `a2-F002`：基线已知红项枚举不一致——research.md:31 只列 `test_pinning_distribution.py` 两测，M-10/plan F-10 另记录 `test_stateful_skill_surfaces.py::test_container_audit_zero_new_members` 基线已红。<br>`a2-F003`：research R4 启动校验条件「`instruction_surface` 在场」不在 data-model V-14 校验枚举中。 | `a2-findings.md` |
| R1 · a3 | 0/0/2/4 (6) | 无 C/H（不触发验证波） | `a3-F001`：C-02 把「主 `site` 不在 `sites` 内」列为字段约束（落入 C-13 `invalid-declaration`），C-06/C-13 又要求记 `emphasis-incomplete`，未声明优先级。<br>`a3-F003`：audit-entry 可追溯性表第 39 行漏 FR-014、第 40 行漏 FR-009。 | `a3-findings.md` |
| R2 · r2-a1 | 0/0/7/7 (14) | 无 C/H（不触发验证波） | `r2-a1-F001`：FR-009 只列 JSON 顶层键 `exit_scope`，需求文本未定义其取值域及与退出码 0/1/2/3 的映射。<br>`r2-a1-F004`：退出 2 只规定「不输出读数」，错误消息写 stdout 还是 stderr 未写明。 | `r2-a1-findings.md` |
| R2 · r2-a2 | 0/0/2/3 (5) | 无 C/H（不触发验证波） | `r2-a2-F001`：同一 SC-004 证据条目在两份映射表中把预算夹具描述为不同面组（“三族预算” vs “skills / instruction / shared 预算”），与 E-4/E-7 的“三族”定义不一致。<br>`r2-a2-F003`：`priority` 字段适用域在 E-1 表被限定为“同站点两条”，而 E-6/V-10 覆盖“同一站点 ≥2 条”。 | `r2-a2-findings.md` |
| R2 · r2-a3 | 0/2/3/3 (8) | 2H → confirm 2 → 已闭合（repair-r2 `ace1e803e`）<br>IDs: r2-a3-F001, r2-a3-F002 | `r2-a3-F003`：`.specify/instructions.md` 多 `## ` 节含 inline pin 声明时，C-09 最近节规则与 C-14/C-13 每载体唯一 budget 读数之间的归并规则未定义。<br>`r2-a3-F006`：audit-entry 可追溯性表两行缺 FR-014 / FR-009。 | `r2-a3-findings.md` |
| R3 · r3-a1 | 0/0/4/9 (13) | 无 C/H（不触发验证波） | `r3-a1-F001`：`exit_scope` 取值域及其与退出码的映射未在需求文本定义。<br>`r3-a1-F005`：退出 2 的输出义务只出现在 US1 AS3，FR-009/FR-010 未承载该义务，错误消息流向未写明。 | `r3-a1-findings.md` |
| R3 · r3-a2 | 0/0/3/2 (5) | 无 C/H（不触发验证波） | `r3-a2-F001`：`unreadable-carrier` 触发域三处不一致——E-6 限定「扫描面文件不可读」，E-2/V-06 另把 locator 目标文件不可读列为同一标签触发源。<br>`r3-a2-F003`：Fidelity ledger `target_span` 称本 Summary「五条交付面」，实际列出六条加粗条目。 | `r3-a2-findings.md` |
| R3 · r3-a3 | 0/1/3/2 (6) | 1H → confirm 1 → 已闭合（repair-r3 `b09922a66`）<br>IDs: r3-a3-F001 | `r3-a3-F002`：C-17 把唯一允许的子进程写作对 `skill-shape.py`「一次调用」，而 C-09 要求按 `<carrier>` 逐载体委派，多载体场景调用次数有两种读法。<br>`r3-a3-F004`：audit-entry 可追溯性表两行缺 FR-014 / FR-009。 | `r3-a3-findings.md` |
| R4 · r4-a1 | 0/0/5/4 (9) | 无 C/H（不触发验证波） | `r4-a1-F001`：`templates` 族 inline 载体预算读数在需求层没有定义。<br>`r4-a1-F005`：Shared Strings 表 `Consumed by` 列漏列消费者——`STR-001` 未列 FR-011、`STR-003` 未列 FR-019。 | `r4-a1-findings.md` |
| R4 · r4-a2 | 0/1/1/2 (4) | 1H → confirm 1 → 已闭合（repair-r4 `c0213df1a`）<br>IDs: r4-a2-F001 | `r4-a2-F002`：`.specify/features/120-pinning-methodology.md` 是本特性 clarify 绑定已修改的非共享根文件，但 plan EAS 成员表与 feature-ref「非共享根」清单都没有该文件行。<br>`r4-a2-F003`：基线已知红项枚举遗漏第三个基线红测。 | `r4-a2-findings.md` |
| R4 · r4-a3 | 0/1/1/4 (6) | 1H → confirm 1 → 已闭合（repair-r4 `c0213df1a`）<br>IDs: r4-a3-F001 | `r4-a3-F002`：T010–T013 标记 `[P]` 且无 `blockedBy: T009`，与 Phase 2 门禁「T010 起内容编辑 MUST NOT 先于 T009 红跑」及 US2 依赖 T009 矛盾。<br>`r4-a3-F003`：Plan-Derived Coverage 第 12 行漏列 T018、第 10 行列 T044 为 `verification.md` owning task。 | `r4-a3-findings.md` |
| R5 · r5-a1 | 0/0/6/1 (7) | 无 C/H（不触发验证波） | `r5-a1-F001`：预算委派规则与验收判据只覆盖 `skills`/`instruction`/`shared`，漏掉 `templates` 族。<br>`r5-a1-F006`：退出码 2 路径输出契约未写全（stdout/stderr、错误载荷）。 | `r5-a1-findings.md` |
| R5 · r5-a2 | 0/0/2/1 (3) | 无 C/H（不触发验证波） | `r5-a2-F001`：`research.md`「基线已知红项」汇总段与 plan PA7 只列两测并称「二者」，遗漏 M-10/F-10 记录的第 3 个基线红测。<br>`r5-a2-F003`：Constitution Check 行 XXV 把 fidelity ledger 封闭字段枚举为三项，台账条目实际携带五项封闭集。 | `r5-a2-findings.md` |
| R5 · r5-a3 | 0/1/0/2 (3) | 1H → confirm 1 → 已闭合（repair-r5 `3889e3a0e`）<br>IDs: r5-a3-F001 | `无 M`<br>`r5-a3-F002`：T048 是全文件唯一未标注「承载 FR-NNN」的任务行。 | `r5-a3-findings.md` |
| R6 · r6-a3（增量复检） | 0/0/0/0 (0) | 无 C/H（不触发验证波） | 新增 0 条；`carried`：`r5-a3-F001` fixed；`r5-a3-F002` / `r5-a3-F003`（LOW）carried / open（不在 repair-r5 修复范围、未被触碰，以 `r5-a3-findings.md` 为准）。 | `r6-a3-findings.md` |

## 4. 验证附注（Verification notes）

### 4.1 独立验证波统计

| 轮次 | sent | confirm | downgrade | reject | verdict 文件 | downgrade 率 | reject 率 |
|---|---|---|---|---|---|---|---|
| R1 | 3 | 3 | 0 | 0 | 3 份（verify-a1-f001、verify-a1-f002、verify-a2-f001） | 0/3 | 0/3 |
| R2 | 2 | 2 | 0 | 0 | 2 份（verify-r2-a3-f001、verify-r2-a3-f002） | 0/2 | 0/2 |
| R3 | 1 | 1 | 0 | 0 | 1 份（verify-r3-a3-f001） | 0/1 | 0/1 |
| R4 | 2 | 2 | 0 | 0 | 2 份（verify-r4-a2-f001、verify-r4-a3-f001） | 0/2 | 0/2 |
| R5 | 1 | 1 | 0 | 0 | 1 份（verify-r5-a3-f001） | 0/1 | 0/1 |
| R6 | 0 | 0 | 0 | 0 | 无（R6 增量复检新增 0 条，无 C/H，无验证波） | — | — |
| **合计** | **9** | **9** | **0** | **0** | 9 份 `wp/132-pinning-audit-verify-*.verdict.json` | 0/9 | 0/9 |

- 全部验证均为独立 fresh-context read-only validators（一 finding 一验证器）；覆盖全部 CRITICAL/HIGH（MEDIUM/LOW 按 §5.5 免验证）；9/9 verdict 顶层 `verdict=pass` 且 `result=confirm`，均携带 `evidence_supported` 与 `evidence_not_supported` 两边界字段（无缺失），`severity_after` 均为 `HIGH`（与原严重级一致）。
- R1 验证波 attempt 1 在派发前失败（`--no-session-persistence` CLI 错误），以 attempt 2（label 后缀 `-r2`）为计数派发（`analyze.jsonl` 前 3 行 `note` 记录）；R2 起按既有 cli_args 直接派发。
- `analyze.jsonl` 现有 5 行 `verifier-dispatch` 记录（R1 3 行 + R2 2 行，`result=verdict`、`cause=na`、`fallback=na`）；R3–R5 的验证波记录经状态脊（U2/U3/U4 行）与 verdict 文件承载，未在 analyze.jsonl 追加 dispatch 行（本归并 append-only，不补写历史行）。R6 无验证派发。
- **downgrade 清单**：**0 条**（本线无 downgrade）。
- **reject 清单**：**0 条**（本线无 reject；无 Unvalidated Findings 附录）。
- downgrade 率 0/9 · reject 率 0/9。

### 4.2 验证者边界披露要点

- `a1-F001` — 不相容性依赖被引行之外的基线红项事实（research.md:31 / plan.md:48，经 checklist:63 转述）；未重跑 `test_pinning_distribution.py` 独立证实基线即红；未裁定以哪条判据为准。
- `a1-F002` — `.specify/features.md` 本身是 EAS 具名成员（行级范围注记只点名 132 行与表头）；checkpoints/、journal.md、dated checklist 是否落入「本特性规格子树证据类」恰因该词未定义而不可判定；worktree 中尚无钉住允许集的守卫。
- `a2-F001` — 仅证实 data-model.md 文本层的规则不相容；下游契约 / tasks / 引擎实现是否已解决未观察；V-03 只说「违规」未点名标签，映射到 `invalid-declaration` 是推断。
- `r2-a3-F001` — 「缺失或重复」略宽：标题重复仅在邻接同时失败（非紧邻）时重叠成立；C-01 括注「不误报 `stale-pin`」可读作优先级表述，但与 C-03 的无条件 `stale-pin` 冲突而非排序。
- `r2-a3-F002` — 无已执行的 scope-closure 运行；矛盾是静态文本后果（执行者可能宽读 T042 括注）；finding 未枚举额外受影响路径（checkpoints/*、journal.md）。
- `r3-a3-F001` — 仅文本层；未运行引擎/测试（pin-audit.py 与守卫测试在 worktree 尚不存在）；未证明 locator 目标总在扫描面外（但 C-03 目标可指向扫描面外任意文件）；粒度 / identity 未定义属未定义而非已证矛盾；同张力也存于 data-model E-2/E-6/V-06。
- `r4-a2-F001` — 无引擎实现可观察运行时 identity 输出；仅工件文本；未确立缺失站点永不等于 emphasis 声明 site（对差异站点场景成立即可）；finding 只主张 identity。
- `r4-a3-F001` — 无 fixture / 实测 ≥2 个 skills 载体场景（由扫描面与 per-carrier 规则推导）；互斥结论依赖 C-17「一次」按 run-wide count cap 读法（若宽读为种类限制则消解为歧义）；T027 复述未重复「一次」；未运行实现/测试。
- `r5-a3-F001` — 未执行/检查 `implement-feature` 的 tasks.md parser / 拓扑执行顺序以测量运行时后果；未检查 plan.md/requirements.md/quickstart.md 是否独立重述 T009 前置；未检查 git 历史；未对引用行之外的其它任务行作断言。

### 4.3 Confirmed C/H validator evidence boundaries（逐字，按口径 §5.5）

以下 9 条确认 C/H 的边界逐字取自对应 verdict 文件的 `checks[]`（不改写；按 §3.1 顺序）。

#### `a1-F001` — verdict `pass` · 132-pinning-audit-verify-a1-f001.verdict.json

- **check `a1-F001-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/132-pinning-audit/requirements.md:317,319,224; .specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:63"
  - **evidence_supported**:
    > SC-005 (requirements.md:317, Path: final) 字面要求「既有 pinning 守卫绿」且无基线限定；「既有 pinning 守卫」在 requirements.md:48 定义为 tests/contract/test_pinning_distribution.py (11 tests) 与 tests/contract/test_pinning_owner_page.py (30 tests)。SC-007 (requirements.md:319) 与 FR-019 (requirements.md:224) 把同一守卫集的验收判据定为「失败名相对冻结基线 `comm -13` 为空」（FR-019 注明基线在 implement 起点槽位冻结）。清单 CHK029 (checklists/requirements-quality-2026-12-18.md:63) 已把两处文本并列记录为冲突候选，并载明 research 与 plan 记录 test_pinning_distribution.py 两条测试基线即红、问题悬于「零新增失败」还是「修复既有红项」。上下文重读佐证基线状态：research.md:31 记录 test_framework_map_rows 与 test_container_audit_empty_delta 在 plan 起点基线即红且不计入本特性回归；plan.md:48 (PA7) 明写这两条基线红项不修复、不新增失败名。在该已记录基线下，绝对「守卫绿」判据与相对「comm -13 为空」判据对同一对象不能同时成立，claim 成立；按 detection-and-severity.md「conflicting requirement / untestable acceptance criterion」且 SC-005 为 Path: final（非 none 传播面上限），HIGH 适当。
  - **evidence_not_supported**:
    > 被引的 requirements.md 行本身并未记录既有 pinning 守卫在基线即红——不相容性只在引入被引位置之外的基线事实（research.md:31 / plan.md:48，经 checklist:63 转述）后才成立；若无基线红项，两条判据仅构成口径张力/歧义而非可证的不相容。验证器为只读工件重读，未重跑 tests/contract/test_pinning_distribution.py 独立证实「基线即红」这一实测事实（采自 research/plan 的记录）。被引工件也未裁定以哪条判据为准或应改哪一侧文本（SC-005 改写为相对判据还是修复既有红项），该裁决缺口本身仍开放（CHK029 亦未作答）。

#### `a1-F002` — verdict `pass` · 132-pinning-audit-verify-a1-f002.verdict.json

- **check `a1-F002-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/132-pinning-audit/requirements.md:321,365,225; .specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:81"
  - **evidence_supported**:
    > requirements.md:321 (SC-009) verbatim sets 允许差异集 = plan.md § Expected Artifact Set 具名成员 ∪ 本特性规格子树证据类, and in the same line requires 未定义聚合词清零. The phrase 本特性规格子树证据类 occurs only once in requirements.md (line 321) with no definition there; plan.md:433 associates it only with test-evidence/. plan.md § Expected Artifact Set (lines 187-241, 46 members) names no checklists/ entry (not checklists/requirements.md per FR-020 nor the dated checklists/requirements-quality-2026-12-18.md), no checkpoints/, no journal.md, and no .specify/features/120-pinning-methodology.md. requirements.md:365 (clarify session) mandates updating .specify/features.md rows 132 and 120 plus .specify/features/120-pinning-methodology.md (file exists and carries 2026-12-18 clarify binding notes at lines 23, 81, 111); requirements.md:225 (FR-020) mandates checklists/requirements.md; the checklist stage produced .specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md, checkpoints/01..05, and journal.md (all present in tree). checklists/requirements-quality-2026-12-18.md:81 (CHK038) explicitly flags the gap. Per .specify/shared/guidelines/closed-set-claims.md § 判据/处置, a containment claim whose allowed difference set cannot be mechanically re-derived and that relies on an undefined aggregate term is void, and when it carries an SC it is judged HIGH — so severity HIGH is aligned with the owner's severity rule, not overstated.
  - **evidence_not_supported**:
    > The finding lists .specify/features.md 120 行 among paths not named/derived, but .specify/features.md is itself a named Expected Artifact Set member (plan.md:240), so a change within that named file path is inside the allowed set by path membership (only the row-level scope note names just the 132 row and header). Whether checkpoints/, journal.md, or the dated checklist could fall under a broad reading of 本特性规格子树证据类 is undecidable from requirements text precisely because the term is undefined; no guard pinning the allowed set exists yet in the worktree (the clause 由守卫钉住 is prospective). The validator did not inspect other findings, detection reasoning, or assess any dimension beyond the cited artifacts.

#### `a2-F001` — verdict `pass` · 132-pinning-audit-verify-a2-f001.verdict.json

- **check `a2-F001-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/132-pinning-audit/data-model.md:64,138,18,77,120"
  - **evidence_supported**:
    > All five cited lines say what the claim states: data-model.md:64 (E-5a) explicitly routes '主 site 不在 sites 内' to emphasis-incomplete; data-model.md:18 (E-1 field matrix) lists '含主 site' as a `sites` field constraint; data-model.md:138 (V-03) treats '`kind=emphasis` ... 主 site 不在 sites' as a 违规; data-model.md:77 (E-6) defines invalid-declaration as '语法/字段矩阵违规，一块一条、消息列全部违规' and emphasis-incomplete as 'E-5a 三种情形'; data-model.md:120 (I-01) requires '畸形约束合并为恰一条 invalid-declaration'. Thus the same predicate is assigned to two different finding labels (emphasis-incomplete vs invalid-declaration) by rules within the same artifact, with no tiebreaker in the cited lines.
  - **evidence_not_supported**:
    > The cited artifact does not show whether another artifact (plan.md, tasks.md, contracts, tests) or the engine implementation (scripts/python/pin-audit.py) already resolves or documents which label wins, nor any actual emitted finding or runtime behavior; the validator only re-read data-model.md, so downstream propagation and implementation resolution are unobserved. V-03 itself says only '违规' without naming a label — the mapping to invalid-declaration follows from E-6's definition of invalid-declaration as 字段矩阵违规 and I-01, as the claim itself notes; the incompatibility is an inference from the rule text, not from an observed engine output.

#### `r2-a3-F001` — verdict `pass` · 132-pinning-audit-verify-r2-a3-f001.verdict.json

- **check `r2-a3-F001-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md:11,15; .specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:17; .specify/specs/132-pinning-audit/tasks.md:195,196"
  - **evidence_supported**:
    > declaration-and-emphasis.contract.md:11 (C-01) 无条件要求『最近的非空非注释行必须是该标题（标题文本相等）且声明所在载体路径 MUST 等于 site 路径，否则同样记 invalid-declaration（不误报 stale-pin）』，未写『站点 locator 解析成功』前置条件；declaration-and-emphasis.contract.md:15 (C-03) 要求标题文本在目标文件中恰出现一次并规定『站点 locator 不可解析 → stale-pin』。因此当 site 点名的标题在目标文件中缺失时（载体路径=site 路径），同一输入同时落入 C-01 的邻接失败分支（→ invalid-declaration，不误报 stale-pin）与 C-03 的不可解析分支（→ stale-pin），同一谓词被归到两个不同标签。audit-entry.contract.md:17 (C-13) 明写十个标签的触发条件『每个标签恰一组条件，不重叠、不遗漏』，并把 invalid-declaration（语法/字段/邻接性）与 stale-pin（site 不可解析）列为两组独立条件——按契约原文两者重叠。tasks.md:195 (T019) 复述『…carrier path equals site path else invalid-declaration』、tasks.md:196 (T020) 复述『unresolvable site → stale-pin』，均未给出先后/优先级，也未带 data-model.md:33 (E-2) 的『站点 locator 解析成功但…』限定语（data-model.md:33 与 :124 I-05 只在模型层隐含解析先行；契约 C-01 和 T019 缺失该限定，且 C-01 的『不误报 stale-pin』与 C-03 的无条件 stale-pin 互不引用、未形成先后规则）。契约条文未规定两条判定的先后或优先级，成立；按 detection-and-severity.md:134『conflicting requirement』判据且传播面为 tasks.md T019/T020（非 none），HIGH 成立。
  - **evidence_not_supported**:
    > 两点超出：其一，『缺失或重复出现』作为同一情形被概括略宽——标题重复但声明块紧邻其中一处标题（最近非空非注释行文本相等且路径相等）时 C-01 邻接条件通过，不产生 invalid-declaration，仅 C-03 的 stale-pin 适用；两条款的重叠对『标题缺失』是无条件成立，对『标题重复』仅在邻接同时失败（非紧邻）时成立。其二，C-01 括注『不误报 stale-pin』可被读作一道针对邻接失败分支的优先级表述，故『契约完全未规定优先级』略有措辞张力；但该括注与 C-03 的无条件 stale-pin 条款冲突而非排序，且 data-model.md:33 的前置条件（解析成功）未写进契约 C-01/T019，故冲突与无显式先后仍被引文支撑。validator 无法从被引行观察到任何其他消除该重叠的条款；severity 本身为判据映射，不在被引条文内。

#### `r2-a3-F002` — verdict `pass` · 132-pinning-audit-verify-r2-a3-f002.verdict.json

- **check `r2-a3-F002-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/132-pinning-audit/contracts/owner-and-sensors.contract.md:19; .specify/specs/132-pinning-audit/tasks.md:251,23,39-88"
  - **evidence_supported**:
    > tasks.md:251 (T042) enumerates the spec-subtree allowed class as exactly three paths (.specify/specs/132-pinning-audit/test-evidence/, .specify/specs/132-pinning-audit/notes/, .specify/specs/132-pinning-audit/coverage-baseline.txt) and gives no class for .specify/features/120-pinning-methodology.md. C-25 (contracts/owner-and-sensors.contract.md:19), DoD-6 (tasks.md:23) and SC-009 (requirements.md:321) instead define the allowed delta set as EAS named members ∪ all files under the .specify/specs/132-pinning-audit/ path prefix ∪ .specify/features/120-pinning-methodology.md. plan.md:187-240 EAS's 46 members (mirrored by tasks.md:39-88 rows 1-46) include plan/research/data-model/4 contracts/quickstart/feature-ref/verification/tasks but NOT requirements.md, checklists/*, checkpoints/*, journal.md, or .specify/features/120-pinning-methodology.md. git diff --name-only 3ee961a1..HEAD shows the change set contains .specify/features/120-pinning-methodology.md, requirements.md, checklists/requirements.md, checklists/requirements-quality-2026-12-18.md, checkpoints/01-requirements.md…05-checklist.md, and journal.md — so literal execution of T042's taxonomy would classify all of these as violation even though SC-009/C-25/DoD-6 permit them, directly contradicting T042's own 'assert violation count 0'. Severity HIGH matches the containment-claims rule (the row backs DoD-6/SC-009 verification gate).
  - **evidence_not_supported**:
    > No executed scope-closure run or test-evidence/scope-closure.txt exists yet (T042 is unchecked), so the predicted violation outcome is a static text consequence, not an observed failed audit; and the artifacts do not show whether an implementer would read T042's parenthetical list as exhaustive vs. deferring to the C-25 reference in the same row — the contradiction is at the literal-instruction level only. The claim also does not enumerate the additional affected paths (checkpoints/*, journal.md) beyond 'requirements.md、checklists/* 等'.

#### `r3-a3-F001` — verdict `pass` · 132-pinning-audit-verify-r3-a3-f001.verdict.json

- **check `r3-a3-F001-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md:15; .specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:17,23"
  - **evidence_supported**:
    > C-03（contracts/declaration-and-emphasis.contract.md:15）：载体或目标不可读（OSError / UnicodeDecodeError）MUST NOT 记为解析失败：记 `unreadable-carrier`（path 与 reason 可见）并强制退出 3；不可读目标同时进入 `unreadable` 清单并跳过该声明后续判定。C-13（contracts/audit-entry.contract.md:17）：10 个标签条件 MUST 与 data-model.md E-6 一致（每个标签恰一组条件，不重叠、不遗漏），且 `unreadable-carrier`（扫描面文件不可读，每文件一条，identity `—`）。C-16（contracts/audit-entry.contract.md:23）：退出 3 = 至少一个不可读载体。旁证：data-model.md:33（E-2）复述目标文件不可读 → `unreadable-carrier` 且退出码 3；data-model.md:77（E-6）与 C-13 同限「扫描面文件不可读」；data-model.md:141（V-06）把不可读目标记入 `unreadable` 并跳过后续判定；requirements.md:175,199 将「不可读载体 / 不可读目标」统归于 `unreadable-carrier` 且退出码 3。据此同一标签的触发域（C-03 含 locator 目标 vs C-13 仅扫描面文件）与退出 3 触发条件（C-03 载体或目标不可读 vs C-16 至少一个不可读载体）确实不一致，且违背 C-13 的「恰一组条件、不重叠、不遗漏」封闭声明。
  - **evidence_not_supported**:
    > 仅证实工件文本层的触发域冲突；未运行引擎/测试（pin-audit.py 与 tests/contract/test_pin_audit_engine.py 在 worktree 中尚不存在），未观察任何运行时发射或退出码行为。未证明 locator 目标在所有情形都落在扫描面之外（若目标恰为扫描面 `*.md`，两读法可局部重合），但 C-03 的「目标」可指向扫描面之外的任意文件，冲突仍成立。C-03 未规定不可读目标 finding 的粒度（每文件 vs 每声明）与 identity，此点属未定义而非已证矛盾。finding 称「两份契约间」，实际同一张力也存在于 data-model.md E-2/E-6/V-06 之间并与 requirements.md FR-006 表述并存。把 C-16「不可读载体」广义化理解可缓解退出码措辞冲突，但无法消解 C-13 的「扫描面文件」限定与其不重叠/不遗漏声称，故不构成 reject 或 downgrade 依据。

#### `r4-a2-F001` — verdict `pass` · 132-pinning-audit-verify-r4-a2-f001.verdict.json

- **check `r4-a2-F001-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/132-pinning-audit/data-model.md:64,75,77"
  - **evidence_supported**:
    > data-model.md:64 (E-5a) explicitly assigns `identity = 该缺失站点条目` to the emphasis-incomplete case '`sites` 列出的站点无 pin 声明'; data-model.md:75 (E-6 identity field) states declaration-class finding identity = 声明 site locator with no exception recorded; data-model.md:77 (E-6) anchors all three emphasis-incomplete cases, explicitly including '列出站点无 pin 声明', at '相关 emphasis 声明'. Since that anchor declaration is the emphasis declaration, line 75 yields its site locator as identity — a value mutually exclusive with the missing site entry from line 64 whenever the missing listed site differs from the emphasis declaration's own site (e.g. sites={A,B}, emphasis at A, B has no pin declaration → line 64 gives B, line 75+77 give A). Context corroboration: contracts/declaration-and-emphasis.contract.md:21 (C-06) also anchors the missing-site case at the emphasis declaration, and contracts/audit-entry.contract.md:17 (C-13) says declaration-level findings use the reported declaration's site as identity — same divergence against E-5a's identity override.
  - **evidence_not_supported**:
    > No engine implementation exists in the worktree (scripts/python/pin-audit.py absent) to observe runtime identity output; the verdict rests solely on artifact text, not on executed behavior. The artifact states no tie-breaker or exception resolving which identity wins, and the finding does not claim anything about path/line or message for this case — only identity. It is also not established that the missing site can never equal the emphasis declaration's site; the contradiction holds for the general/differing-site case, which is sufficient.

#### `r4-a3-F001` — verdict `pass` · 132-pinning-audit-verify-r4-a3-f001.verdict.json

- **check `r4-a3-F001-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:25; .specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md:27; .specify/specs/132-pinning-audit/tasks.md:201,203"
  - **evidence_supported**:
    > audit-entry.contract.md:25 (C-17) literally bounds the sole allowed subprocess to '预算委派对既有 skill-shape.py 的一次调用（C-09）' — 一次 is a cardinality word, admitting a run-wide count-capped reading of exactly one invocation. declaration-and-emphasis.contract.md:27 (C-09) mandates per-carrier delegation with the <carrier> parameter ('skills 族载体 MUST 委派既有 owner skills/external/improve-skills/scripts/skill-shape.py <carrier> --json'); data-model.md:83,87 (E-7) defines budget[].path per carrier ('承载至少一条 kind=pin form=inline 声明的仓库相对路径') and audit-entry.contract.md:21 (C-15) sorts budget by path, implying multiple per-carrier entries. skills/external/improve-skills/scripts/skill-shape.py:288 accepts exactly one positional skill_md (no nargs/batch mode), so per-carrier delegation inherently requires one subprocess invocation per skills carrier. The scan surface (audit-entry.contract.md:15 C-12; tasks.md:194 T018) recursively scans all skills-family *.md carriers and no clause limits the number of inline-pinned skills carriers to one; requirements.md:179 likewise delegates for 'skills 族载体' (carriers, plural). tasks.md:201 (T025) repeats per-carrier <carrier> delegation; tasks.md:203 (T027) implements C-17. Hence with >=2 inline-pinned skills carriers the two normative clauses are mutually exclusive on the same object (budget-delegation subprocess invocation) under the literal reading — a conflicting-requirement HIGH per the analyze severity heuristic; propagation surface is contracts -> tasks -> engine/tests (not 'none', so no MEDIUM cap).
  - **evidence_not_supported**:
    > The cited artifacts contain no fixture, test, or observed instance exhibiting >=2 skills carriers with inline pins; that scenario is derived from the scan-surface and per-carrier rules, not measured. The mutual-exclusion conclusion holds when C-17's '一次调用' is read as a run-wide count cap; if read loosely as a kind restriction ('the only permitted subprocess is the budget delegation calling skill-shape.py'), the conflict dissolves into ambiguity — no artifact contains a clause adjudicating between the two readings. tasks.md:203 (T027) restates C-17 as 'sole subprocess is the budget owner call' without repeating '一次', so the count-cap wording exists only in C-17's contract sentence. The validator did not run any implementation or test, so whether an existing guard test already exercises this scenario was not observed.

#### `r5-a3-F001` — verdict `pass` · 132-pinning-audit-verify-r5-a3-f001.verdict.json

- **check `r5-a3-F001-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/132-pinning-audit/tasks.md:175-178,158,287"
  - **evidence_supported**:
    > Re-read confirms every cited fact: (1) tasks.md:175-178, T010–T013 rows carry only `[P] [US2]` and no `[blockedBy: T009]` tag; (2) tasks.md:158 declares '任何事实 / 引擎 / owner 文档 / 模板内容编辑（T010 起）MUST NOT 先于 T009 的红跑发生'; (3) tasks.md:287 declares 'US2 (Phase 3): 依赖 T009；四份事实文件（T010–T013）可并行'; (4) the other content-editing rows cited by the finding all carry `[blockedBy: T009]` — T017 (tasks.md:193, `[blockedBy: T009,T010,T011,T012,T013]`), T030 (tasks.md:217, `[blockedBy: T009]`), T035 (tasks.md:233, `[blockedBy: T009]`), T044 (tasks.md:264, `[blockedBy: T009]`); (5) tasks.md:95 states explicit dependencies use blockedBy tags with concrete task numbers, so the omission is inconsistent with the file's own stated convention; `[P]` does not excuse the omission (T045 at tasks.md:274 carries both `[P]` and `[blockedBy: T042]`), and T014's `[blockedBy: T010,T011,T012,T013]` chain inherits the missing T009 edge.
  - **evidence_not_supported**:
    > Did not execute or inspect implement-feature's tasks.md parser / topological execution order to measure the actual runtime consequence of the missing tags; did not check whether plan.md, requirements.md, or quickstart.md independently repeat the T009 prerequisite; did not inspect git history for earlier versions of T010–T013; makes no claim about whether any other task rows beyond the cited ones are also missing dependency tags.

## 5. 开放 M/L 清单（转入 implement 关注）

**终态开放 M/L = 12 条（8 MEDIUM / 4 LOW）** — 按末轮每包实际读数汇总：a1 域 = R5 全量读数（R6 声明复用，sha256 `54a8d257…fef71`）；a2 域 = R5 全量读数（R6 声明复用，sha256 `b5442d4f…a8f6`）；a3 域 = R6 增量复检读数（新增 0，carried `r5-a3-F002` / `r5-a3-F003` 维持 open，以 `r5-a3-findings.md` 为准）。R1–R5 为全量重读、不继承前轮 id；前轮 M/L 无逐条 disposition 记录，其是否仍存续以末轮实际读数为准。

### 5.1 逐轮逐包 M/L 检测计数（原始读数）

| 轮次 · 包 | M | L | 小计 | 终态口径 | 全量明细指针 |
|---|---|---|---|---|---|
| R1 · a1 | 8 | 1 | 9 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以末轮为准） | `test-evidence/analyze/a1-findings.md` |
| R1 · a2 | 2 | 2 | 4 | 历史轮次读数（同上） | `test-evidence/analyze/a2-findings.md` |
| R1 · a3 | 2 | 4 | 6 | 历史轮次读数（同上） | `test-evidence/analyze/a3-findings.md` |
| R2 · r2-a1 | 7 | 7 | 14 | 历史轮次读数（同上） | `test-evidence/analyze/r2-a1-findings.md` |
| R2 · r2-a2 | 2 | 3 | 5 | 历史轮次读数（同上） | `test-evidence/analyze/r2-a2-findings.md` |
| R2 · r2-a3 | 3 | 3 | 6 | 历史轮次读数（同上） | `test-evidence/analyze/r2-a3-findings.md` |
| R3 · r3-a1 | 4 | 9 | 13 | 历史轮次读数（同上） | `test-evidence/analyze/r3-a1-findings.md` |
| R3 · r3-a2 | 3 | 2 | 5 | 历史轮次读数（同上） | `test-evidence/analyze/r3-a2-findings.md` |
| R3 · r3-a3 | 3 | 2 | 5 | 历史轮次读数（同上） | `test-evidence/analyze/r3-a3-findings.md` |
| R4 · r4-a1 | 5 | 4 | 9 | 历史轮次读数（同上） | `test-evidence/analyze/r4-a1-findings.md` |
| R4 · r4-a2 | 1 | 2 | 3 | 历史轮次读数（同上） | `test-evidence/analyze/r4-a2-findings.md` |
| R4 · r4-a3 | 1 | 4 | 5 | 历史轮次读数（同上） | `test-evidence/analyze/r4-a3-findings.md` |
| R5 · r5-a1 | 6 | 1 | 7 | 末轮实际读数（a1 域复用；终态开放） | `test-evidence/analyze/r5-a1-findings.md` |
| R5 · r5-a2 | 2 | 1 | 3 | 末轮实际读数（a2 域复用；终态开放） | `test-evidence/analyze/r5-a2-findings.md` |
| R5 · r5-a3 | 0 | 2 | 2 | 末轮实际读数（carried in R6；终态开放） | `test-evidence/analyze/r5-a3-findings.md` |
| R6 · r6-a3 | 0 | 0 | 0 | 增量复检：新增 0；carried LOW 2 计入 r5-a3 行 | `test-evidence/analyze/r6-a3-findings.md` |
| **合计** | **49** | **47** | **96** | 其中终态开放 **8 / 4 = 12** | 16 份 findings 文件 |

### 5.2 终态开放 M/L（12 条 = 8 M / 4 L）

| 来源包（轮次） | M | L | 全部开放 id / 一句话（不改判定） | 明细指针 |
|---|---|---|---|---|
| r5-a1（R5 · a1 域，R6 复用） | 6 | 1 | `r5-a1-F001`（M · underspecification · `templates` 族 inline 载体预算读数在需求层缺失）· `r5-a1-F002`（M · inconsistency · `exceptions` 字段 `identity`/`reason` 缺排序键 `path`/`line`）· `r5-a1-F003`（M · ambiguity · 超预算载体混合带/不带 exception 声明时 `budget-exceeded` 抑制语义两种读法）· `r5-a1-F004`（M · underspecification · `exit_scope` 取值域及与退出码映射未定义）· `r5-a1-F005`（M · underspecification · `unreadable-carrier` 的 `line`/`identity` 取值与不可读目标后续判定未定义）· `r5-a1-F007`（M · feature-linkage · 两处 live 特性载体仍把 spec 132 记为 `Draft`）· `r5-a1-F006`（L · underspecification · 退出码 2 路径输出契约未写全：stdout/stderr、错误载荷） | `r5-a1-findings.md` |
| r5-a2（R5 · a2 域，R6 复用） | 2 | 1 | `r5-a2-F001`（M · inconsistency · 基线已知红项汇总段与 PA7 只列两测，遗漏 M-10/F-10 记录的第 3 个基线红测）· `r5-a2-F002`（M · underspecification · data-model V-14 校验列表缺 closed-set 成员集相等断言失配与三份 closed-set 事实缺失/损坏/结构不合的退出 2 条件）· `r5-a2-F003`（L · inconsistency · Constitution Check 行 XXV 把 fidelity ledger 封闭字段枚举为三项，台账条目实际携带五项封闭集） | `r5-a2-findings.md` |
| r5-a3（R5 · a3 域，R6 增量复检 carried） | 0 | 2 | `r5-a3-F002`（L · coverage-gap · T048 是全文件唯一未标注「承载 FR-NNN」的任务行）· `r5-a3-F003`（L · inconsistency · Plan-Derived Coverage 第 10 行把 T044 列为 `verification.md` 的 owning task，而 T044 不触碰该文件） | `r5-a3-findings.md` |
| **合计** | **8** | **4** | 全量 12 条明细见上表与三份 R5 findings 文件（本节不复制正文） | — |

- 开放 M/L 类别计数（末轮实际读数）：underspecification 5 · inconsistency 4 · ambiguity 1 · feature-linkage 1 · coverage-gap 1；duplication 0 · constitution-conflict 0。
- 口径 §7：LOW/MEDIUM only → proceed with suggestions。

## 6. 报告面：Coverage Summary / Feature Linkage / Constitution Alignment / Metrics

> 以下读数均取自各轮 findings 的既有读数（并可由其复算）；既有 findings 未覆盖的字段写 `not_evaluated` 并注明原因。

### 6.1 Coverage Summary

| 核对项 | 读数（可由输入复算） | 结论 |
|---|---|---|
| 需求制品 | `requirements.md`：369 lines（validate-requirements 口径）/ 30 definition rows / 8 shared strings；20 FR（FR-001…FR-020）/ 10 SC（`Path: final` 6 · `supporting` 4）/ 6 US / 21 验收场景 / 15 Edge Cases / A-01…A-16（16）/ RS-001…RS-012（12）/ EP-001…EP-007（7：verified 5 · unverified 2）/ Clarifications Q 10 / Shared Strings STR-001…STR-008（8）/ 显式排除项 8；`validate-requirements.py` status ok，0 error / 0 warning | 结构完整 |
| 契约 | 4 份 / 33 clauses C-01…C-33（连续唯一；declaration-and-emphasis 9 · audit-entry 11 · owner-and-sensors 6 · wiring-and-distribution 7）；条款级 `[green: contracts/<file>#<C-NN>]` 认领 33/33，每 clause 恰一次（同契约内升序） | 闭合 |
| 条款覆盖核算 | `account-clause-coverage.py`（只读，未带 `--freeze`）status ok；claimed clauses 33；FR universe 20 / claimed 20 / uncovered 0；`[fr-uncovered] pass (0)`；`[clause-uncovered] pass (785)`（0 beyond frozen baseline）；`[coverage-baseline-delta] pass (0)`；scanned 434 files（parsed 331 + named-unparseable 103）；clause universe 3400；`[clause-unparsable] fail (103)` 为既有跨 corpus 基线告警（0 error / 1 warning） | 闭合 |
| 覆盖基线 | `coverage-baseline.txt` 787 lines（2 header + 785 names）；header base-sha `0e22d9cd7175`；frozen-from 430 files（parsed 327 + named 103）；`LC_ALL=C sort -c` 通过、无重复/空行、不含 132 条款条目（R6 复核自 tasks 提交 `a28241f47` 后零改动） | 冻结可用 |
| 任务 | 48 rows `T001…T048` / 33 `[green:]` claims 33/33 unique；47/48 行携带 `承载 FR-…`（唯一缺行 T048 → 开放 LOW `r5-a3-F002`）；Plan-Derived Coverage 48 行（46 expected-artifact + 2 affected-pinned-test，全部有 owning task，无表外 task id）；`[blockedBy]` 目标全部存在且无环，T010–T048 全部可达 T009（R6 依赖图复核 0 缺路径）；Tests Mode ON（T009 红跑先于 T010 起内容编辑，GATE-5）；DoD 6 / GATE-1…GATE-5；tasks↔SC 覆盖计数 `not_evaluated`（既有 findings 未记录该读数） | 覆盖闭合；残余见 §5 |
| 计划 / 设计面 | plan.md Constitution Check 26 行（I–XXVI）全 Pass；Decision Tensions `T-001…T-003`（3 records，`validate-decision-tensions` status ok 0/0，450 lines，channel `HIGH-or-0` high=0）；EAS 46 成员；data-model E 11 / I 13 / V 16；research M-01…M-18（18）/ R1…R10（10）；feature-ref FR 20 行 / SC 10 行 / 17 delivery roots / 7 mirror rows / 5 cross-feature rows；quickstart S-1…S-5（5 scenarios） | 除已记录 M/L 外闭合 |
| 检查清单问责（pass H） | quality checklist 40 items（CHK001…CHK040，全部未勾选 `- [ ]`，40/40 traceability anchor，ratio 1.0，5 checks pass）；带 `[Gap]` 6 条（CHK007/008/019/025/034/038）全部有处置：R1 6/6 raised-as-finding；R2 5 raised + 1 covered-by；R4 3 raised + 3 covered-by；R5 4 raised + 2 covered-by；`unchecked + unraised + undispositioned` 残差 = 0；`checklists/requirements.md` 19/19 `[x]` | 欠账 0 |
| Repair gates（repair-r1..r5） | 5 轮一致全通过：validate-requirements 0/0；validate-tasks PASS 0/0；pre-analyze requirements/plan/tasks 均 pass（errors=0，advisories=129，waived=0）；decomposition-check proceed（fr 20 / task 48）；validate-decision-tensions 0/0（3 records）；account-clause-coverage claimed 33 / FR 20/20 / uncovered 0 / status ok（0 error / 1 warning）；R1 另跑 validate-checklist 0/0（40 items / ratio 1.0） | 通过 |
| Zero-finding floor | R6 为增量复检轮（新增 0，范围 = repair-r5 loci + 一跳邻居 + a3 域全量；a1/a2 域按 sha256 声明复用、未重采样）→ 全量三包零发现地板 `not_evaluated`（原因：R6 非全量轮；最近一次全量轮 R5 非零 13 条，无需零发现地板）；R6 的确定性门全量复跑：validate-tasks PASS、pre-analyze tasks pass、account-clause-coverage ok | 不适用（增量轮） |

### 6.2 Feature Linkage Summary

| 核对项 | 读数 | 结论 |
|---|---|---|
| 注册表 `.specify/features.md` | 124 data rows / `**Total Features**: 124`；132 行在 `:140`，Status `Planned`；120 行 Status `Ready for Review`；header Last Updated 记录至 checklist 阶段（2026-12-18） | 链接在；状态 `Planned` |
| 详情 `.specify/features/132-pinning-audit.md` | Feature ID 132 / 名称 / 描述；`**Status**: Planned`（与 features.md 一致）；Latest Review / Related Files / Status Tracking 记录至 checklist 阶段；Overview `:15` 残留 `Draft` 措辞（开放 M `r5-a1-F007`） | 链接在；状态一致（残留 live 措辞见 §5） |
| `feature-ref.md` | FR→条款 20 行（FR-001…FR-020 无重复缺号）；SC→证据 10 行（SC-001…SC-010）；33 条款 C-01…C-33 全覆盖、无越界映射；共享交付根 17 条；镜像映射 7 行；跨特性边界 5 行（r2-a2 E pass / r2-a2 抽样复算） | 域内映射闭合 |
| 标签一致性 | 两注册载体 feature id/name 一致；requirements `Related Feature` 绑定 120 与注册载体一致（r3-a1 G pass）；features.md `Planned` == detail `Planned`；120 详情 `:81` 残留 `Draft` 引用（同 `r5-a1-F007`） | 一致（残留 live 措辞见 §5） |
| **Feature Linkage %** | 域内可机械计算 100%：FR→clauses 20/20（100%）· SC→evidence 10/10（100%）· clause 覆盖 33/33（100%）；tasks↔SC 计数 `not_evaluated`（既有 findings 未记录） | **100%**（in-domain，附 stale-status 提示） |

### 6.3 Constitution Alignment Issues

| 核对项 | 读数 |
|---|---|
| **终态开放 CRITICAL 宪法冲突** | **0 条**（本线无 CRITICAL finding，无开放宪法冲突） |
| 历轮检出并经确认的 CRITICAL 宪法冲突 | **0 条**（9 条经确认 C/H 全为 HIGH · inconsistency；a3 域 D pass 各轮均未发现冲突） |
| a3 域宪法核验（R1–R5 全量 + R6 增量） | R1：IV Test-First（红先 T009）/ VII 门（GATE-3/GATE-4）/ XIV 引用纪律 / XXI 脚本接口（C-11）/ XXV 委托保真（C-25）/ XXVI 忽略纪律与规格子树证据类无冲突；R2：IV/VII/XIV/XVI/XXI/XXIV（skipped，无新 surface）/XXV/XXVI 无冲突；R5：同口径无冲突；R6：修复强化 Principle IV 红先义务（T009 红跑由图强制阻塞 T010–T013 内容编辑），D 0，未见任何 MUST 原则冲突 |
| a1 / a2 域（pass D） | 宪法正文对 a1/a2 读域为 cross-domain；无域内宪法冲突 finding |
| 结论 | **Constitution Alignment Issues（开放）= 0 条**；无原则违背级 open finding |

### 6.4 Unmapped Tasks

- **Unmapped Tasks = 0**：48/48 任务行均有相位归属；47/48 携带 `承载 FR-…` 归属（唯一缺行 T048 已在 Plan-Derived Coverage 第 10 行以 owning task 出现，非源映射空缺 → 开放 LOW `r5-a3-F002`）；33/33 条款各被唯一 `[green:]` 任务认领；46 expected-artifact + 2 affected-pinned-test 全部有 owning task，无表外 task id（a3 R1 E / r2-a3 E）；`[blockedBy]` 端点全部存在且无环（R6 依赖图复核）。
- Advisory（不造成未映射任务）：`r5-a3-F002`（T048 缺 `承载 FR-`）、`r5-a3-F003`（coverage 第 10 行把 T044 列为 `verification.md` owning task）、`r4-a3-F003` 同主题（第 12 行漏列 T018）等开放 M/L 见 §5。

### 6.5 Systemic Observations

1. **「需求层欠指定 / 歧义」簇（cluster，不抬高任何单行 severity）**：跨轮重复出现的 M/L 主题——`exit_scope` 取值域（`a1-F004` → `r2-a1-F001` → `r3-a1-F001` → `r4-a1-F002` → `r5-a1-F004`）、`unreadable-carrier` 字段与后续判定（`a1-F006` → `r2-a1-F002` → `r3-a1-F003` → `r4-a1-F003` → `r5-a1-F005`）、`templates` 族预算读数（`a1-F003` → `r2-a1-F003` → `r3-a1-F002` → `r4-a1-F001` → `r5-a1-F001`）、fresh-init fixture 定义（`a1-F007` → `r2-a1-F005` → `r3-a1-F006`）、`invalid-declaration` 后续参与（`a1-F008` → `r2-a1-F010` → `r4-a1-F004`）、退出 2 输出契约（`a1-F005` → `r2-a1-F004` → `r3-a1-F005` → `r5-a1-F006`）、`exceptions` 字段/混合 exception 语义（`r5-a1-F002/F003`）。
2. **「契约 / 数据模型 / 任务同步漂移」簇**：多轮修复反复体现为跨载体语义对齐——SC-005/SC-007 判据（`a1-F001` → repair-r1）· SC-009 允许差异集（`a1-F002` → repair-r1；`r2-a3-F002` → repair-r2）· 标签归类冲突（`a2-F001`、`a3-F001` → `r2-a3-F001` → repair-r1/r2）· `unreadable-carrier` 触发域（`r3-a3-F001` → repair-r3）· identity 规则（`a2-F004`、`r4-a2-F001` → repair-r4）· 子进程基数（`r3-a3-F002` → `r4-a3-F001` → repair-r4）· T010–T013 blockedBy（`r2-a3-F005` → `r3-a3-F003` → `r4-a3-F002` → `r5-a3-F001` → repair-r5）；仍开放的同簇残留为追溯表/承载 FR 遗漏（`a3-F003`、`r2-a3-F006`、`r3-a3-F004`、`r4-a3-F004`、`r2-a3-F007`、`r4-a3-F005`、`r5-a3-F002`）与基线红项枚举（`a2-F002` → `r3-a2-F002` → `r4-a2-F003` → `r5-a2-F001`）。
3. **「特性元数据 live 措辞残留」簇**：两处 live 特性载体仍写 Feature 132 为 `Draft`（`a1-F010` → `r2-a1-F007` → `r3-a1-F009` → `r4-a1-F006` → `r5-a1-F007`，终态为开放 M）。
4. **宪法规训轨迹**：全 6 轮无 CRITICAL、无宪法冲突；R6 的修复强化 Principle IV 红先义务（T009 红跑经 blockedBy 图阻塞 T010–T013）。
5. **验证者边界一致**：9/9 验证者均确认「被引文本层矛盾成立」，同时一致披露未观察实现/运行期后果（pre-implementation，`pin-audit.py` 与守卫测试尚不存在）；个别夸大表述被收窄（见 §4.2）；本线无 downgrade / reject。

### 6.6 Metrics

- **Total Reqs**: 20 FR + 10 SC（另 6 US / 21 验收场景 / 15 Edge / 16 Assumptions / 12 RS / 7 EP / 10 Clarifications / 8 Shared Strings STR-001…STR-008）。
- **Tasks**: 48 行（T001…T048）/ 33 `[green:]` claims（33 distinct clauses）/ DoD 6 / GATE-5；47/48 行携带 `承载 FR-…`。
- **Coverage %**: clauses 33/33 claimed（100%）；FR claimed 20/20（100%）；FR→clauses 20/20（100%）；SC→evidence 10/10（100%）；tasks↔SC `not_evaluated`。
- **Feature Linkage %**: in-domain 100%（FR 20/20 + SC 10/10 映射完整；两注册载体绑定一致）。
- **Finding 总量（全轮 raw）**: 105 条（R1 22 / R2 27 / R3 24 / R4 19 / R5 13 / R6 0）→ **CRITICAL 0 / HIGH 9 / MEDIUM 49 / LOW 47**。
- **经确认 C/H**: 9 条（全部 HIGH；confirm 9 / downgrade 0 / reject 0）；全部已闭合（repair-r1..r5）。
- **末轮实际读数（终态开放 12 条，全为 M/L）类别计数**: underspecification 5 · inconsistency 4 · ambiguity 1 · feature-linkage 1 · coverage-gap 1 · duplication 0 · constitution-conflict 0；**CRITICAL 0 / HIGH 0**；MEDIUM 8 / LOW 4。
- **Metrics（§6 报告面计数，末轮开放读数）**: Ambiguity 1 · Duplication 0 · Inconsistency 4 · Critical 0。
- **验证波**: sent 9 → confirm 9 / downgrade 0 / reject 0（downgrade 率 0/9；reject 率 0/9）。
- **门读数**: R6 新增经确认 C/H = 0；前轮经确认 C/H unresolved/partially = 0 → **门判定 PASS**。
- **清单欠账**: 0（quality checklist 6 个 `[Gap]` 全部有处置 → unchecked+unraised+undispositioned = 0；requirements checklist 19/19 勾选）。

## 7. Rerun delta

**口径**: R1–R5 每轮为全量重读（不继承前轮结论、不复用前轮 finding id）；R6 为增量复检（re-check scope = repair-r5 loci + 一跳邻居 + a3 域；a1/a2 域按 sha256 声明复用；`r6-a3-findings.md` 的 Round record 具名 touched-loci / reused domains / carried disposition）。因此：
- **Resolved Since Last Run** = 上一轮经确认 C/H 经 `repair-r{n}.md` 闭合（逐条点名 closed + 提交 + U4 PASS）；前轮 M/L 无逐条 disposition 记录，不按 id 声明 resolved。
- **New Since Last Run** = 当轮新发 finding（id 均新发；经确认 C/H 列名）。
- **carried over（按 id）= 0** —— R1–R5 全量重读下无跨轮 id 继承（同主题再现以后轮新 id 计，见 §6.5 主题簇）；R6 的 carried disposition 针对上轮 a3 域 3 条 finding（`r5-a3-F001` fixed；`r5-a3-F002`/`r5-a3-F003` carried/open），逐条见 7.6。

### 7.1 R1（首轮）
- 无前轮基线；首轮检测 22 条（C 0 / H 3 / M 12 / L 7）；经确认 C/H 3 条（`a1-F001`、`a1-F002`、`a2-F001`；3/3 confirm）→ repair-r1 `010780aed` 闭合。

### 7.2 R2 vs R1（修复提交 `010780aed` 后全量重读）
- **Resolved Since Last Run（3 条）**: `a1-F001`、`a1-F002`、`a2-F001` — repair-r1 `010780aed`（closed 3/3；U4 PASS）。
- **New Since Last Run（27 条新发：C 0 / H 2 / M 12 / L 13）** — 经确认 C/H 2 条：`r2-a3-F001`、`r2-a3-F002`（2/2 confirm） → repair-r2 `ace1e803e` 闭合。
- **Partially / 未闭合 / 具名延后**: 0 / 0 / 0；**carried over（按 id）**: 0（全量重读）。

### 7.3 R3 vs R2（修复提交 `ace1e803e` 后全量重读）
- **Resolved Since Last Run（2 条）**: `r2-a3-F001`、`r2-a3-F002` — repair-r2 `ace1e803e`（closed 2/2；U4 PASS）。
- **New Since Last Run（24 条新发：C 0 / H 1 / M 10 / L 13）** — 经确认 C/H 1 条：`r3-a3-F001`（1/1 confirm） → repair-r3 `b09922a66` 闭合。
- **Partially / 未闭合 / 具名延后**: 0 / 0 / 0；**carried over（按 id）**: 0（全量重读）。

### 7.4 R4 vs R3（修复提交 `b09922a66` 后全量重读）
- **Resolved Since Last Run（1 条）**: `r3-a3-F001` — repair-r3 `b09922a66`（closed 1/1；U4 PASS）。
- **New Since Last Run（19 条新发：C 0 / H 2 / M 7 / L 10）** — 经确认 C/H 2 条：`r4-a2-F001`、`r4-a3-F001`（2/2 confirm） → repair-r4 `c0213df1a` 闭合。
- **Partially / 未闭合 / 具名延后**: 0 / 0 / 0；**carried over（按 id）**: 0（全量重读）。

### 7.5 R5 vs R4（修复提交 `c0213df1a` 后全量重读）
- **Resolved Since Last Run（2 条）**: `r4-a2-F001`、`r4-a3-F001` — repair-r4 `c0213df1a`（closed 2/2；U4 PASS）。
- **New Since Last Run（13 条新发：C 0 / H 1 / M 8 / L 4）** — 经确认 C/H 1 条：`r5-a3-F001`（1/1 confirm） → repair-r5 `3889e3a0e` 闭合。
- **Partially / 未闭合 / 具名延后**: 0 / 0 / 0；**carried over（按 id）**: 0（全量重读）。

### 7.6 R6 vs R5（修复提交 `3889e3a0e` 后增量复检）
- **Resolved Since Last Run（1 条）**: `r5-a3-F001` — repair-r5 `3889e3a0e`（`tasks.md:175–178` 四行现均带 `[blockedBy: T009]`；依赖图 T010–T048 全部可达 T009；`validate-tasks.py` PASS；round-6 复检未复现）。
- **New Since Last Run（0 条：C 0 / H 0 / M 0 / L 0）** — R6 增量复检（修复 loci + 一跳邻居 + a3 域整域复核）未发现新的有实据 finding；无新增 C/H（无验证波）。
- **touched-loci set（round 5 修复 loci；四行各插入 `[blockedBy: T009]`）**:
  - `.specify/specs/132-pinning-audit/tasks.md:175`（T010 → `[P] [US2] [blockedBy: T009]`）
  - `.specify/specs/132-pinning-audit/tasks.md:176`（T011 → `[P] [US2] [blockedBy: T009]`）
  - `.specify/specs/132-pinning-audit/tasks.md:177`（T012 → `[P] [US2] [blockedBy: T009]`）
  - `.specify/specs/132-pinning-audit/tasks.md:178`（T013 → `[P] [US2] [blockedBy: T009]`）
  - one-hop neighbors re-checked：US2 章节 `tasks.md:169–183`（T014 `:179` / T015 `:180` / T016 `:181`）；依赖行 T009 `:165`、T017 `:193`；coverage 行引用 T010–T013 `tasks.md:54/56/58/60`（Plan-Derived Coverage 行 14/16/18/20）；声明行 `tasks.md:158` / `:287`；同句近邻 `:286` / `:288` / `:306` / `:95`。
- **reused domains（未触碰，按声明复用；源 `.specify/.tmp/sdd-loop/tmp/132-pinning-audit/analyze-r6-reuse.json`）**:
  - **a1**（6 paths，sha256=`54a8d257bd197f0a5c444983afbf573a86df2bcd1cc146a2d5e9b8100ecfef71`）：`.specify/features.md` · `.specify/features/120-pinning-methodology.md` · `.specify/features/132-pinning-audit.md` · `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md` · `.specify/specs/132-pinning-audit/checklists/requirements.md` · `.specify/specs/132-pinning-audit/requirements.md`
  - **a2**（5 paths，sha256=`b5442d4fb80094a4ef0b4e3982daba06fd9ca3ee3078856436a4f6bd6367a8f6`）：`.specify/specs/132-pinning-audit/data-model.md` · `.specify/specs/132-pinning-audit/feature-ref.md` · `.specify/specs/132-pinning-audit/plan.md` · `.specify/specs/132-pinning-audit/quickstart.md` · `.specify/specs/132-pinning-audit/research.md`
  - **a3** 域本轮被触碰（`tasks.md` 在修复 loci 内）→ 已整域重读（7 路径：4 份 contracts + `tasks.md` + `coverage-baseline.txt` + `constitution.md`），不复用（`analyze-r6-reuse.json` 中 a3 哈希为复检前基线 `86f6807c…c22b`）。
- **carried finding disposition**: `r5-a3-F001` → **fixed**；`r5-a3-F002`（LOW）→ carried / open；`r5-a3-F003`（LOW）→ carried / open。
- **Partially / 未闭合 / 具名延后（经确认 C/H）**: 0 / 0 / 0。

**Headline**: 前轮 9 条经确认 C/H 全部清零（已闭合，逐条附闭合证据）与 R6 增量复检未见新确认 C/H（0）为两个独立陈述；本报告二者同时成立。

## 8. 只读声明、输入质量记录与限制

- **唯一写面**: 本文件（`.specify/specs/132-pinning-audit/test-evidence/analyze/merged-report.md`）、`.specify/specs/132-pinning-audit/test-evidence/analyze.jsonl`（append-only 追加 E3 `stage-status` 行；既有 5 行 `verifier-dispatch` 原样保留）、`/speckit.analyze` Wrap-up 记账（Run Determination `.specify/session/<ts>-run-determination-speckit-analyze-r20261218t024023z-132a.md`；Exec Quant `.specify/exec-quant/records/<ts>-<id>.json`；Feedback 条目 `.specify/feedback/<ts>-speckit-analyze.md`；close-out receipt `.specify/retention/closeout/<ts>-r20261218T024023Z-132a-132-pinning-audit-analyze.md`，具体文件名见 receipt 本体）与本次 analyze records 提交。未修改任何 findings / verdict / repair 记录 / repair gates 输入；未改写 `requirements.md` / `plan.md` / `data-model.md` / `contracts/` / `tasks.md` / features 两载体 / 状态脊；未改 `.specify/constitution.md`；未 push；未派发子代理；未写 `journal.md`。
- **输入异常/质量记录**:
  - 16 份 findings 的异常行：**1 份**带显式 `ANOMALY:` 行——`a3-findings.md`（corrected-in-passing、non-blocking：派发命令把 `account-clause-coverage.py` 参数写作 `--spec`，按工具 `--help` 与 tasks.md T002 同形命令改用 `--spec-dir .specify/specs/132-pinning-audit` 只读运行 exit 0，无待裁定事项，其余未发现异常）；**6 份**明确声明 `anomaly: 未发现异常`（`a1`、`a2`、`r2-a1`、`r2-a2`、`r2-a3`、`r5-a2`）；**9 份**未单列异常行且文件内未记录异常（`r3-a1`、`r3-a2`、`r3-a3`、`r4-a1`、`r4-a2`、`r4-a3`、`r5-a1`、`r5-a3`、`r6-a3`）。
  - 5 份 repair 记录均带 `Anomaly line: 未发现异常`（repair-r{1..5}.md）。
  - 9 份 verdict 全 `verdict=pass`、`result=confirm`，均含 `evidence_supported` / `evidence_not_supported` 两边界字段（无缺失、无忽略），`severity_after` 均为 `HIGH`；verdict 文件名 `wp/132-pinning-audit-verify-<id>.verdict.json`（与状态脊派发一致）。
  - `analyze.jsonl` 现有 5 行 `verifier-dispatch`（R1 3 + R2 2）；R3–R5 的验证波未在 analyze.jsonl 追加 dispatch 行（经状态脊与 verdict 文件承载）；本归并仅 append E3 `stage-status` 行，不改写既有行。
  - **跨包/跨轮重复 finding id 实测 = 0**（105 个 id 全量唯一）；各包计数与 findings 文件 `Severity Summary` 一致（机械复算吻合）。
  - `checklists/requirements.md` 19 项全 `[x]`（0 `[ ]`、0 `[Gap]`）；quality checklist 40 项未勾选，其中 6 条 `[Gap]` 全部有处置。
- **限制**:
  - 全量轮各包 read domain 为文件级互斥（a1/a2/a3）；cross-domain 事项仅作提及、未作判定依据。
  - M/L 未经独立验证（按 §5.5 免验）；前轮 M/L 无逐条 disposition，终态开放 M/L 以末轮实际读数（R5 全量 a1/a2 域 + R6 a3 carried）为准。
  - **R6 增量例外**: R6 为增量复检而非全量三包重跑——re-check scope = repair-r5 loci + 一跳邻居 + a3 域；a1/a2 域按 sha256 声明复用；全量三包零发现地板对 R6 不适用（`not_evaluated`），最近一次全量轮 R5 非零（13 条）。
  - 9 条确认 C/H 全部为 HIGH · inconsistency（无 CRITICAL）；VERDICT / findings 的原始判定与严重级未被本归并改写；全部逐条明细保留在各 `*-findings.md` 与 `repair-r{1..5}.md`。
  - 既有 findings 未记录的字段标 `not_evaluated`（tasks↔SC 覆盖计数；R6 全量零发现地板）。
  - `analyze.jsonl` 的 verifier-dispatch 行不含 R3–R5 波次（历史事实，本步不补写）。

---

