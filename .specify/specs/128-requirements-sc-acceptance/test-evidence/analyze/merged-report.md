# analyze 合并报告 — 128-requirements-sc-acceptance

- **Line / stage**: `128-requirements-sc-acceptance` / `analyze`（4 轮回环收敛 + stage-integrator 确定性归并）· run `r20261216T075252Z-128a` · 2026-12-16
- **归并**: stage-integrator 确定性归并 · 本报告为唯一分析报告产出（E3 行见 `test-evidence/analyze.jsonl`）
- **归并规则**: 轮次时间序 `R1 → R2 → R3 → R4` → 包序 `a1 → a2 → a3`；节内按 finding id 字典序；跨包重复 id 先声明先得（保留指针指向被抑制副本）。**跨包重复 id 实测 = 0**（168 个 finding 定义 id 全轮唯一；无被抑制副本，故无先声明先得指针条目）。
- **输入 findings（12 份 + 3 份修复记录，全部只读）**: `a1-findings.md` · `a2-findings.md` · `a3-findings.md` · `r2-a1-findings.md` · `r2-a2-findings.md` · `r2-a3-findings.md` · `r3-a1-findings.md` · `r3-a2-findings.md` · `r3-a3-findings.md` · `r4-a1-findings.md` · `r4-a2-findings.md` · `r4-a3-findings.md` · `repair-r1.md` · `repair-r2.md` · `repair-r3.md`
- **输入 verdict（7 份：R1 5 + R2 1 + R3 1；R4 无 C/H → 0 份）**: `wp/128-requirements-sc-acceptance-analyze-a1-a1-f001.verdict.json` · `…a1-a1-f002…` · `…a1-a1-f003…` · `…a3-a3-f001…` · `…a3-a3-f002…` · `…r2-a1-r2-a1-f001…` · `…r3-a1-r3-a1-f001…`；`test-evidence/analyze/verifier-dispatch.jsonl` 7 行与 7 份 verdict 1:1
- **输入门读数**: `test-evidence/repair-r1-gates.txt` · `test-evidence/repair-r2-gates.txt` · `test-evidence/repair-r3-gates.txt`；`repair-r1.jsonl` · `repair-r2.jsonl` · `repair-r3.jsonl`
- **四态词表归一**: `fixed` / `resolved` → **已闭合**；`partially` / `partially-resolved` → **部分**；`open` / `unresolved` → **未闭合**；`deferred`（具名延后）→ **具名延后**；`rejected` 不计入经确认 C/H 四态（reject 单列附录，本轮 0 条）。
- **归并原则**: 不改变任何输入包内的判定、严重级与四态原文；只做归并、计数与门读数；全部计数可由上述输入逐条复算。

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 | 包（派发顺序） | 新增 C | 新增 H | 新增 M | 新增 L | 前轮 C/H 四态（归一为 已闭合 / 部分 / 未闭合 / 具名延后） | 独立验证波 sent / confirm / downgrade / reject | 修复提交 |
|---|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 0 | 5 | 23 | 12 | n/a（首轮检测） | 5 / 5 / 0 / 0 | repair-r1：`5f37b766b`（a1-F001..F003）、`bb8678642`（a3-F001/F002）、`314bcf713`（repair-r1 证据与 E3 行） |
| R2 | r2-a1 → r2-a2 → r2-a3 | 0 | 1 | 2 | 3 | **已闭合 5 · 部分 0 · 未闭合 0 · 具名延后 0**（R1 经确认 H 5：`a1-F001`/`a1-F002`/`a1-F003`/`a3-F001`/`a3-F002` 由 repair-r1 修复；R2 residue 复核 a1 fixed 3 / a3 fixed 2） | 1 / 1 / 0 / 0（`r2-a1-F001`） | repair-r2：`e35d7e71f`（r2-a1-F001） |
| R3 | r3-a1 → r3-a2 → r3-a3 | 0 | 1 | 1 | 1 | **已闭合 1 · 部分 0 · 未闭合 0 · 具名延后 0**（R2 经确认 H 1：`r2-a1-F001` 由 repair-r2 修复；R3-a1 residue fixed 1） | 1 / 1 / 0 / 0（`r3-a1-F001`） | repair-r3：`41b17c1ef`（r3-a1-F001） |
| R4 | r4-a1 → r4-a2 → r4-a3 | 0 | 0 | 2 | 0 | **已闭合 1 · 部分 0 · 未闭合 0 · 具名延后 0**（R3 经确认 H 1：`r3-a1-F001` 由 repair-r3 修复；R4-a1 修复点复核/residue fixed 1） | 0 / 0 / 0 / 0（无 C/H，wave 未触发） | 无（R4 无 C/H；门判定 PASS，无回环） |

**逐包计数（检测原始读数，可由各 findings 文件复算）**

| 轮次 | 包 | C | H | M | L | 新增 / carried over | 合计 |
|---|---|---|---|---|---|---|---|
| R1 | a1 | 0 | 3 | 16 | 5 | 首轮（全部新增） | 24 |
| R1 | a2 | 0 | 0 | 2 | 3 | 首轮 | 5 |
| R1 | a3 | 0 | 2 | 5 | 4 | 首轮 | 11 |
| R2 | r2-a1 | 0 | 1 | 17 | 5 | 新增 H1/M1/L0（`r2-a1-F001`/`F002`）；carried 21 | 23 |
| R2 | r2-a2 | 0 | 0 | 3 | 4 | 新增 M1/L1（`r2-a2-F006`/`F007`）；carried 5 | 7 |
| R2 | r2-a3 | 0 | 0 | 5 | 6 | 新增 L2（`r2-a3-F010`/`F011`）；carried 9 | 11 |
| R3 | r3-a1 | 0 | 1 | 17 | 5 | 新增 H1（`r3-a1-F001`）；carried 22 | 23 |
| R3 | r3-a2 | 0 | 0 | 3 | 4 | 新增 0；carried 7 | 7 |
| R3 | r3-a3 | 0 | 0 | 6 | 7 | 新增 M1/L1（`r3-a3-F012`/`F013`）；carried 11 | 13 |
| R4 | r4-a1 | 0 | 0 | 17 | 5 | 新增 0；carried 22 | 22 |
| R4 | r4-a2 | 0 | 0 | 3 | 4 | 新增 0；carried 7 | 7 |
| R4 | r4-a3 | 0 | 0 | 8 | 7 | 新增 M2（`r4-a3-F014`/`F015`）；carried 13 | 15 |
| **合计** | 12 包 | **0** | **7** | **102** | **59** | — | **168** |

- **全轮合计** 168 条 finding 定义（R1 40 / R2 41 / R3 43 / R4 44）；原始严重级 C 0 / H 7 / M 102 / L 59。
- **7 条原始 HIGH 的验证后分解**：confirm 7 · downgrade 0 · reject 0 → **经确认 C/H 共 7 条**（R1 5 + R2 1 + R3 1 + R4 0）。
- **验证波合计**：sent 7 / confirm 7 / downgrade 0 / reject 0（downgrade 率 0/7；reject 率 0/7）。
- **前轮 C/H 四态口径**：仅统计「经确认 C/H」（validator `confirm` 保留 HIGH/CRITICAL；downgraded / rejected 不计入）。R2 行统计 R1 经确认 H 5 条在 R2 判定时的状态；R3 行统计 R2 经确认 H 1 条；R4 行统计 R3 经确认 H 1 条；累计前轮经确认 C/H 7 条全部已闭合（部分 0 / 未闭合 0 / 具名延后 0）。

## 2. 最终门判据读数（Final gate reading）

| 判据 | 读数 | 判定 |
|---|---|---|
| ① R4 新增经确认 CRITICAL/HIGH = 0 | R4 检测各包 C/H = 0（r4-a1 0/0、r4-a2 0/0、r4-a3 0/0；R4 新增仅 2 条 MEDIUM `r4-a3-F014`/`F015`）；R4 无 C/H → 独立验证波未触发（sent 0）→ **经确认 C/H = 0** | **通过** |
| ② 全部前轮经确认 C/H 的 unresolved/partially = 0 | 前轮经确认 C/H 共 **7** 条（R1 5：`a1-F001`、`a1-F002`、`a1-F003`、`a3-F001`、`a3-F002`；R2 1：`r2-a1-F001`；R3 1：`r3-a1-F001`）→ 四态：**已闭合 7 · 部分 0 · 未闭合 0 · 具名延后 0** → unresolved/partially = **0** | **通过** |

**门判定：PASS**。

- 两条读数为真且互不替代（rerun-delta 纪律）：① **新检出干净的复跑**——R4 新增经确认 C/H = 0（R4 全包无 C/H 发现）；② **前轮账已清零**——前轮 7 条经确认 C/H 全部有闭合证据：R1 的 5 条由 repair-r1（`5f37b766b` / `bb8678642`）修复并经 R2 residue 复核 fixed（a1 fixed 3 / a3 fixed 2）；R2 的 1 条由 repair-r2（`e35d7e71f`）修复并经 R3-a1 residue 复核 fixed 1；R3 的 1 条由 repair-r3（`41b17c1ef`）修复并经 R4-a1 修复点复核确认已闭合（residue fixed 1）。
- 非门阻塞项：R4 终态开放 M/L 44 条（28 M / 16 L，见 §5）；口径 §7「LOW/MEDIUM only → proceed with suggestions」，转 implement 关注。
- 无 downgrade（0）；无 reject（0）→ **Unvalidated Findings 附录 = 0 条**（见 §3.14 / §4.4）。
- 复跑增量注记：R3→R4 由 repair-r3 修复 `r3-a1-F001` 后引入 0 条新 C/H（R4 仅新增 2 条 M，均位于 r4-a3 域：C-406 比较单元 `--json` 与 T034 `--summary` 口径缺口、C-301「编号区间」语法未传播到 tasks；非 H）。

## 3. 逐轮 × 包归并明细

### 3.1 主表：经确认 CRITICAL/HIGH（7 条，全部已闭合）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation / Disposition |
|---|---|---|---|---|---|---|
| a1-F001 | inconsistency | `plan.md`（Expected Artifact Set / Mirror Obligations）→ `tasks.md` → 实现与契约测试（SC-005/SC-007） | HIGH（validated: confirm） | `requirements.md:215` (FR-018), `:204` (FR-007), `:206` (FR-009), `:216` (FR-019); `checklists/requirements-quality-2026-12-16.md:62` (CHK028) | FR-018 全称量词要求所有改动落 framework source 并经 `sync-mirrors.py` 同步 `.specify/` 镜像，与 FR-009（docs/）和 FR-019（tests/contract）必改面字面互斥。 | **已闭合** — repair-r1 `5f37b766b`：FR-018 限定 mirror-paired 面（六对 `MIRROR_PAIRS`）并明示 docs/tests/src 为非镜像面；C-404 同步；R2-a1 residue fixed 3 之一。 |
| a1-F002 | inconsistency | `plan.md` 编辑面 → `tasks.md` → 实现（`requirements-guidelines.md` 既有行修改）与 SC-009 验收判据/测试 | HIGH（validated: confirm） | `requirements.md:219` (FR-022), `:291` (SC-009), `:206` (FR-009); `checklists/requirements-quality-2026-12-16.md:36` (CHK014) | FR-022/SC-009 只豁免「指定新增节/指针加法」，与 FR-009 要求改写既有消费面行冲突。 | **已闭合** — repair-r1 `5f37b766b`：FR-022/SC-009 例外扩为「指定新增节、指针加法与 FR-009 指定的消费面行改写（唯一既有正文改写面，逐行限于 FR-009 列出的文件与行）」；C-408 对齐；R2-a1 residue fixed 3 之一。 |
| a1-F003 | underspecification | SC-008 / SC-005 验收判据（裁决门）→ `plan.md` / `tasks.md` → 实现证据与 tests | HIGH（validated: confirm） | `requirements.md:217` (FR-020), `:290` (SC-008), `:303` (SC-008 Source), `:215`/`:287` (FR-018/SC-005), `:289` (SC-007), `:364` (Clarifications) | FR-020/SC-008 与 FR-018/SC-005 的「相对基线零新增」未点名基线参照物与比较单元；SC-007 五要件只覆盖 FR-016/FR-022。 | **已闭合** — repair-r1 `5f37b766b`：绑定 feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c` 零漂移/30 门 0 违规基线，给出 pair 级 drift 集合差与 `--json` gate/violations 集合差；L287/L290/L300/L303/L324、C-404/C-406 同步；R2-a1 residue fixed 3 之一。 |
| a3-F001 | inconsistency | `tasks.md` T016 与 T030/T036 的 scope-closure 审计 → implement（SC-007/SC-009 变更集归类） | HIGH（validated: confirm） | `contracts/tech-agnostic-exception.contract.md:15` (C-205) vs `contracts/scope-and-containment.contract.md:18` (C-408); `tasks.md:223` (T016), `:254`, `:259` (T030), `:287` (T036) | C-205 指定消费面行改写为唯一改写面，与 C-408 只允许新增节/指针加法及 T030/T036 的 byte-unchanged 审计断言互斥。 | **已闭合** — repair-r1 `bb8678642`：C-408 与 T006/T030/T036/Phase 6 Goal 统一例外为「新增节 ∪ 指针加法 ∪ C-205 逐行受限改写面」；`feature-ref.md:44` 对齐；R2-a3 residue fixed 2 之一。 |
| a3-F002 | underspecification / coverage-gap | `tasks.md` T005/T019/T020/T021/T026 → SC-003 证据与门禁实现 | HIGH（validated: confirm） | `contracts/sc-acceptance-coverage-gate.contract.md:11` (C-301), `:12` (C-302), `:17` (C-307); `tasks.md:192` (T005), `:237` (T019), `:238` (T020), `:239` (T021), `:244` (T026) | C-301 的「指向有效验收场景」无可判定定义，且该条件未进入 C-302/C-307/T005/T019/T020/T026。 | **已闭合** — repair-r1 `bb8678642`：C-301 引入可判定谓词（`US(\d+)\s*场景\s*\d+` 解析 `### User Story <n>` 或按序 Given/When/Then 整词），C-302/C-303/C-307(g) 与 T005/T019/T020/T021/T026 及 plan-owned 文档同步；R2-a3 residue fixed 2 之一。 |
| r2-a1-F001 | underspecification | SC-005 验收判据（`comm -13` 失败名集合差）→ `plan.md` / `tasks.md` → implement 证据与 tests | HIGH（validated: confirm） | `requirements.md:156` (US5 #3), `:216` (FR-019), `:249` (RS-001), `:271` (EP-006), `:287` (SC-005), `:300` (SC-005 Source); `checklists/requirements-quality-2026-12-16.md:58` (CHK027) | 支撑 SC-005 的「冻结基线」未绑定参照物（提交/制品/阶段/捕获者）与既有 owner 指针，无法独立复算零新增失败。 | **已闭合** — repair-r2 `e35d7e71f`：FR-019 定义冻结基线绑定（`baseline-failed.txt`、implement 阶段入口、owner implement-feature § Test runs），L150/L156/L249/L271/L287/L300、`plan.md:35`/`:414`、C-405 同步；R3-a1 residue fixed 1（残余口径偏差另立 `r3-a1-F001` 并于 repair-r3 闭合）。 |
| r3-a1-F001 | inconsistency | SC-005 冻结基线 `comm -13` 验收判据 → `plan.md` / `tasks.md` → implement 测试证据与两槽位预算台账/审计 | HIGH（validated: confirm） | `requirements.md:156`, `:216` (FR-019), `:249` (RS-001), `:271` (EP-006), `:287` (SC-005), `:300`; `skills/external/sdd-loop-driver/references/efficiency-model.md:87,91-92,94,96`; `…/dispatch-recipes.md:192`; `skills/internal/implement-feature/SKILL.md:201-209`; `.specify/shared/guidelines/test-execution-efficiency.md:80,121`; commit `e35d7e71f` | repair-r2 把冻结基线绑为「定向相关套件 same selection」并指向 implement-feature § Test runs，与两槽位测试预算 owner（efficiency-model §2：`baseline` 槽位为全量 `--full --names-out <spec-dir>/baseline-failed.txt` 且声明路径拼写唯一 owner）冲突，SC-005 基线口径不一致。 | **已闭合** — repair-r3 `41b17c1ef`：对齐 `baseline` 槽位全量基线 `<spec-dir>/baseline-failed.txt`，owner 分工拆分（efficiency-model §2 拥有槽位时点/全量口径/路径拼写/`comm -13` 形态；implement-feature § Test runs 拥有唯一入口与 `--names-out` 捕获形态；test-execution-efficiency 拥有四锚点与不重取）；L156/L216/L249/L271/L287/L300、`plan.md:35`/`:414`、C-405、`tasks.md:31`/`:179`/`:302` 同步；R4-a1 复核已闭合（residue fixed 1）。 |

### 3.2 R1 · a1（24 条：C 0 / H 3 / M 16 / L 5）

- **验证**：HIGH 3 sent → confirm 3（`a1-F001`、`a1-F002`、`a1-F003`）/ downgrade 0 / reject 0。
- **H 处置**：3 条已闭合 — repair-r1 `5f37b766b`；R2-a1 residue 复核 fixed 3。
- **M/L**：16 M / 5 L（全量明细 `a1-findings.md`；后续载体 `r2-a1-findings.md` → `r3-a1-findings.md` → `r4-a1-findings.md`）。代表：`a1-F004`（`flow-class-check.py` 旗标两写 `--lookup` vs `--action lookup`，M → 现 `r4-a1-F002`）；`a1-F006`（FR-003 非空/`None` 谓词未定义，M → `r4-a1-F004`）；`a1-F007`（三节标题语法不一致，M → `r4-a1-F005`）；`a1-F023`（CL L31 陈旧句，L → `r4-a1-F021`）。
- **Checklist accountability (pass H)**：QCL 40 项未勾 `[Gap]` 6 条全部 dispositioned（CHK004→`a1-F014`；CHK006→`a1-F007`；CHK015→`a1-F013`；CHK018→`a1-F009`；CHK029→`a1-F015`；CHK038→`a1-F016`）→ unchecked + unraised + undispositioned = 0；CL 0 条未勾选。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.3 R1 · a2（5 条：C 0 / H 0 / M 2 / L 3）

- **验证**：无 C/H → 不触发独立验证波。
- **终态**：5 条全部 carried over（`a2-F001`…`F005` → `r2-a2-F001`…`F005` → `r3-a2-F001`…`F005` → `r4-a2-F001`…`F005`）。
- **代表**：`a2-F001`（quickstart Scenario 4 缺 `--write --only scripts`，M → `r4-a2-F001`）；`a2-F002`（plan scripts 行 Verify「同上」失效，M → `r4-a2-F002`）；`a2-F003`（Teardown 分类表述，L → `r4-a2-F003`）；`a2-F004`（Scenario 4 step 2 缺 4 个 pinned-test 模块，L → `r4-a2-F004`）。全量明细 `a2-findings.md` / `r4-a2-findings.md`。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.4 R1 · a3（11 条：C 0 / H 2 / M 5 / L 4）

- **验证**：HIGH 2 sent → confirm 2（`a3-F001`、`a3-F002`）/ downgrade 0 / reject 0。
- **H 处置**：2 条已闭合 — repair-r1 `bb8678642`；R2-a3 residue 复核 fixed 2。
- **其余**：9 条 deferred → `r2-a3-F001`…`F009` → 终态 `r4-a3-F001`…`F009`（5 M / 4 L）。
- **代表**：`a3-F003`（C-305「plan 阶段证据 MUST 记录门禁判决」无认领任务，M → `r4-a3-F001`）；`a3-F004`（US2 任务集不在 T029–T041 闭包内，M → `r4-a3-F002`）；`a3-F005`（`test_expression_gates_doc.py` 无重钉 owner，M → `r4-a3-F003`）；`a3-F007`（GATE-4 仅查 final-path SC 状态行 vs 宪法 Principle VII，M → `r4-a3-F005`）。
- **Checklist accountability (pass H)**：6 条 Gap 均 raised（见 §3.2）。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.5 R2 · r2-a1（23 条：C 0 / H 1 / M 17 / L 5）

- **前轮 residue（R1 a1 24 条）**：fixed 3（`a1-F001`、`a1-F002`、`a1-F003`）/ deferred 21 / rejected 0；映射 `a1-F004`…`a1-F024` → `r2-a1-F003`…`F023`。
- **Rerun delta（本域）**：Resolved Since Last Run = `a1-F001`、`a1-F002`、`a1-F003`；New Since Last Run = `r2-a1-F001`（H：SC-005 冻结基线缺参照物/Owner 指针）、`r2-a1-F002`（M：定义点计数未排除镜像）；carried over 21。
- **验证**：HIGH 1 sent → confirm 1（`r2-a1-F001`）/ downgrade 0 / reject 0。
- **M/L**：17 M / 5 L（全量明细 `r2-a1-findings.md` / `r3-a1-findings.md` / `r4-a1-findings.md`）。代表：`r2-a1-F002`（定义点计数未排除镜像，M → `r4-a1-F001`）；`r2-a1-F003`（`--lookup` vs `--action lookup`，M → `r4-a1-F002`）；`r2-a1-F004`（消费面粒度三写，M → `r4-a1-F003`）。

### 3.6 R2 · r2-a2（7 条：C 0 / H 0 / M 3 / L 4）

- **前轮 residue（R1 a2 5 条）**：fixed 0 / deferred 5 / rejected 0；映射 `a2-F001`…`F005` → `r2-a2-F001`…`F005`。
- **新增 / 延续**：新增 2（`r2-a2-F006` M：plan SC-009 行仍为无条件零改写、与 feature-ref 例外不一致；`r2-a2-F007` L：plan Summary 缺 invalid scenario locator 失败类）；carried over 5。
- **验证**：无 C/H → 不触发独立验证波。
- **全量明细**：`r2-a2-findings.md` / `r3-a2-findings.md` / `r4-a2-findings.md`。

### 3.7 R2 · r2-a3（11 条：C 0 / H 0 / M 5 / L 6）

- **前轮 residue（R1 a3 11 条）**：fixed 2（`a3-F001`、`a3-F002`）/ deferred 9 / rejected 0；映射 `a3-F003`…`a3-F011` → `r2-a3-F001`…`F009`。
- **新增 / 延续**：新增 2（`r2-a3-F010` L：EAS 行 15/19 Owning 漏 T025；`r2-a3-F011` L：T044 无承载）；carried over 9。
- **验证**：无 C/H → 不触发独立验证波。
- **全量明细**：`r2-a3-findings.md` / `r3-a3-findings.md` / `r4-a3-findings.md`。

### 3.8 R3 · r3-a1（23 条：C 0 / H 1 / M 17 / L 5）

- **前轮 residue（R2 a1 23 条）**：fixed 1（`r2-a1-F001`）/ deferred 22 / rejected 0；映射 `r2-a1-F002`…`F023` → `r3-a1-F002`…`F023`。
- **新增**：`r3-a1-F001`（H，repair-r2 `e35d7e71f` 修复引入：冻结基线口径「定向相关套件」与两槽位 owner「全量」冲突、路径 owner 归属未对齐）。
- **验证**：HIGH 1 sent → confirm 1（`r3-a1-F001`）/ downgrade 0 / reject 0。
- **M/L**：17 M / 5 L（全量明细 `r3-a1-findings.md` / `r4-a1-findings.md`）。代表：`r3-a1-F002`（定义点计数未排除镜像，M）；`r3-a1-F005`（FR-003 非空/`None` 谓词未定义，M）；`r3-a1-F006`（三节标题语法不一致，M）。

### 3.9 R3 · r3-a2（7 条：C 0 / H 0 / M 3 / L 4）

- **前轮 residue（R2 a2 7 条）**：fixed 0 / deferred 7 / rejected 0；映射 `r2-a2-F001`…`F007` → `r3-a2-F001`…`F007`；新增 0。
- **验证**：无 C/H → 不触发独立验证波。
- **全量明细**：`r3-a2-findings.md` / `r4-a2-findings.md`。

### 3.10 R3 · r3-a3（13 条：C 0 / H 0 / M 6 / L 7）

- **前轮 residue（R2 a3 11 条）**：fixed 0 / deferred 11 / rejected 0；映射 `r2-a3-F001`…`F011` → `r3-a3-F001`…`F011`。
- **新增**：`r3-a3-F012`（M：US3 尾/US4 链 {T027..T030} 未进入 T041–T045 闭包）；`r3-a3-F013`（L：coverage row 78 Owning 过度包含 T012/T040/T044）。
- **验证**：无 C/H → 不触发独立验证波。
- **全量明细**：`r3-a3-findings.md` / `r4-a3-findings.md`。

### 3.11 R4 · r4-a1（22 条：C 0 / H 0 / M 17 / L 5）

- **前轮 residue（R3 a1 23 条）**：fixed 1（`r3-a1-F001`：repair-r3 `41b17c1ef`）/ deferred 22 / rejected 0；映射 `r3-a1-F002`…`F023` → `r4-a1-F001`…`F022`。
- **新增 0**；22 条全部 carried r3。
- **验证**：无 C/H → 不触发独立验证波。
- **M/L**：17 M / 5 L（全量明细 `r4-a1-findings.md`）。代表：`r4-a1-F001`（定义点计数未排除镜像，M）；`r4-a1-F004`（FR-003 非空/`None` 谓词未定义，M）；`r4-a1-F005`（三节标题语法不一致，M）；`r4-a1-F010`（Open Questions 零问形态/自身 L328 不合字面，M）；`r4-a1-F019`（Architecture 断言无 FR/SC 锚点，M）；`r4-a1-F021`（CL L31 陈旧句，L）。

### 3.12 R4 · r4-a2（7 条：C 0 / H 0 / M 3 / L 4）

- **前轮 residue（R3 a2 7 条）**：fixed 0 / deferred 7 / rejected 0；映射 `r3-a2-F001`…`F007` → `r4-a2-F001`…`F007`。
- **新增 0**；全部 carried r3。
- **验证**：无 C/H → 不触发独立验证波。
- **全量明细**：`r4-a2-findings.md`。

### 3.13 R4 · r4-a3（15 条：C 0 / H 0 / M 8 / L 7）

- **前轮 residue（R3 a3 13 条）**：fixed 0 / deferred 13 / rejected 0；映射 `r3-a3-F001`…`F013` → `r4-a3-F001`…`F013`。
- **新增 2**：`r4-a3-F014`（M：C-406 比较单元 `--json` 集合差 vs T034/T001 仅 `--summary`）；`r4-a3-F015`（M：C-301「编号区间」语法未传播到 T019/T020/T005/T026）。
- **验证**：无 C/H → 不触发独立验证波。
- **全量明细**：`r4-a3-findings.md`。

### 3.14 Unvalidated Findings（附录）

- **0 条**：7 份验证 verdict 全部 `confirm`，无 `downgrade`、无 `reject`；无被驳回或降级行需要移入附录。

## 4. 验证附注（Verification notes）

### 4.1 独立验证波统计

| 轮次 | sent | confirm | downgrade | reject | verdict 文件 | downgrade 率 | reject 率 |
|---|---|---|---|---|---|---|---|
| R1 | 5 | 5 | 0 | 0 | 5 份（`analyze-a1-a1-f001/f002/f003`, `analyze-a3-a3-f001/f002`） | 0/5 | 0/5 |
| R2 | 1 | 1 | 0 | 0 | 1 份（`analyze-r2-a1-r2-a1-f001`） | 0/1 | 0/1 |
| R3 | 1 | 1 | 0 | 0 | 1 份（`analyze-r3-a1-r3-a1-f001`） | 0/1 | 0/1 |
| R4 | 0 | 0 | 0 | 0 | 0 份（无 C/H，wave 未触发） | n/a | n/a |
| **合计** | **7** | **7** | **0** | **0** | 7 份 `wp/*.verdict.json`（`verifier-dispatch.jsonl` 7 行 1:1） | **0/7** | **0/7** |

- 全部验证均为独立 fresh-context read-only validators；验证波覆盖全部 7 条 CRITICAL/HIGH（MEDIUM/LOW 按 §5.5 免验证）。
- **无 downgrade（0 条）、无 reject（0 条）**：7 条 HIGH 全部 `result=confirm`、`severity_after=HIGH`；无降级/驳回率观测。
- 验证波覆盖边界：R1 5 条（a1/a3 两域 HIGH 全覆盖）→ R2 5/5 已闭合；R2 1 条 → 已闭合；R3 1 条 → 已闭合；R4 0 条（0 C/H）。

### 4.2 Confirmed C/H validator evidence boundaries（逐字，按口径 §5.5）

按 `references/validation-and-report.md` §5.5「Every validated row carries the validator's `evidence_supported` / `evidence_not_supported` boundary verbatim」：以下 7 条确认 C/H 的两边界逐字取自对应 verdict 文件的 `checks[]`。

#### `a1-F001` — verdict `pass` · 128-requirements-sc-acceptance-analyze-a1-a1-f001.verdict.json

- **check `a1-F001-C1`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > requirements.md:215 (FR-018) 原文逐字为「所有改动 MUST 落 framework source（`templates/`、`shared/`、`skills/`、`scripts/`、`src/` 如需），并经既有投影机制 `scripts/python/sync-mirrors.py` 同步到 `.specify/` 镜像（逐字节一致，不手改镜像）」，确为全称量词且未附 mirror-paired 限定；requirements.md:206 (FR-009) 无条件要求修改 `docs/reference/commands/requirements.md`（lines 39/70）；requirements.md:216 (FR-019) 明确列举须同趟重钉的 `tests/contract/test_expected_artifact_set_contract.py`、`tests/contract/test_requirements_checker.py` 等；requirements.md:204 (FR-007) 要求模板/校验器变更配契约测试并登记 `tests/contract/test_requirements_checker.py` 的 pin 集合。实测仓库顶层 `docs`、`tests` 与 `templates`/`shared`/`skills`/`scripts`/`src` 并列（均不在 FR-018 列举目录内），且 scripts/python/sync-mirrors.py:93-99 的 MIRROR_PAIRS 仅含 templates、skills/external、skills/internal、agents、scripts、shared，docs/ 与 tests/ 确为 no-mirror 面；requirements.md 全文检索无任何「仅限 mirror-paired 面」之类作用域例外声明（仅 checklist CHK028 于 checklists/requirements-quality-2026-12-16.md:62 就此提出开放疑问），字面读法下 FR-018 与 FR-009/FR-019 的强制改动面互斥，claim 成立。
  - **evidence_not_supported**:
    > 1) claim 中「FR-007 要求新增 `tests/contract/**`」略有外推：FR-007 原文只写「MUST 配契约测试」并点名 `tests/contract/test_requirements_checker.py` 的 pin 集合，未逐字规定新增文件的目录形态，「tests/contract/**」来自仓库测试布局约定；显式列名 tests/contract 文件的是 FR-019（:216）。2) 「互斥判据」仅在 FR-018 的字面全称读法下成立；作者真实意图是否本就拟限定于 mirror-paired 面不可从文本观测（CHK028 本身即表明该作用域仍待澄清），本校验未读取 plan.md 或其它阶段产物确认是否已由后续阶段消解。3) 未观测到实现/运行期后果或违规实例（当前为 requirements 阶段文本矛盾），为何定为 HIGH 而非 MEDIUM 属评审严重度判断，非证据可复算内容。4) 旁注（不属 claim）：MIRROR_PAIRS 还含 FR-018 未列举的 `agents/` 面，但未影响本条判定。

#### `a1-F002` — verdict `pass` · 128-requirements-sc-acceptance-analyze-a1-a1-f002.verdict.json

- **check `verify-a1-F002`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > 被引行号与原文逐字一致：requirements.md:206 (FR-009) 明文要求 templates/requirements-template.md line 138、create-requirements SKILL step 11 (line 119)、shared/guidelines/requirements-guidelines.md 的 checklist 三条 (lines 22/33/44) 与 Quick Rules / Success Criteria Guidelines、docs/reference/commands/requirements.md (lines 39/70) MUST 改为类作用域措辞或指向 owner 例外节的指针 (pointer-not-copy)。实测 requirements-guidelines.md 行 22 ('No implementation details (languages, frameworks, APIs)')、33 ('Success criteria are technology-agnostic (no implementation details)')、44 ('No implementation details leak into specification') 确为既有绝对句，Quick Rules (L100) 与 Success Criteria Guidelines (L134) 节存在。requirements.md:219 (FR-022) 规定 '既有 owner 正文（除指定新增节/指针加法）… MUST NOT 改写'；requirements.md:291 (SC-009) 复述 '既有 owner 页既有正文零改写（除指定新增节与指针加法）'。requirements.md:205 (FR-008)、:214 (FR-017) 与 :52 明确 shared/guidelines/requirements-guidelines.md 就是该 owner 页，故 checklist 三行与 Quick Rules / SC Guidelines 既有句落入 FR-022/SC-009 的 '既有 owner 正文/既有 owner 页既有正文' 范围。括号豁免仅含 '新增节/指针加法'，不覆盖 FR-009 的 '改为类作用域措辞'（改写既有句而非新增节或加指针）；即便选 '指向…指针' 分支，删除/替换既有绝对句也超出 '指针加法' 字面。同一对象（owner 页既有行）确得 MUST 改写 vs MUST NOT 改写相反判据；checklist CHK014 (requirements-quality-2026-12-16.md:36) 亦将其标为 Conflict/Ambiguity，佐证矛盾在制品中被识别。severity HIGH 未见夸大。
  - **evidence_not_supported**:
    > 验证者为 fresh-context 只读复核，仅重读需求/指南/清单文本；claim 不涉及实际实现 diff，无法观察 implement 阶段最终采用何种读法落地（亦未发生）。claim 中 'Quick Rules / Success Criteria Guidelines 等既有句' 的 '等' 属概括，验证仅确认两节存在于 L100/L134，未逐句判定其全部句子构成矛盾。'相反判据' 为对规范文本字面的读解；若后续 clarify/plan 明示 '指定' 改写面涵盖 FR-009 所列文件与行，冲突可在语义层消解，但当前 requirements.md 文本未作此限定。

#### `a1-F003` — verdict `pass` · 128-requirements-sc-acceptance-analyze-a1-a1-f003.verdict.json

- **check `a1-F003-C1`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > 被引工件逐项支持 claim：(1) L217 FR-020 与 L290 SC-008 均写「相对基线零新增 blocking 违规/零新增违规」，条款内未点名基线参照物（取得方式/提交号/状态）与比较单元；L303 SC-008 Source 仅写「`scan-confirmation-gates.py` 相对基线读数」。(2) L215 FR-018 可复算判据与 L287 SC-005 写「`sync-mirrors.py --check` 无新增漂移」，同样未点名基线参照物与比较单元；L300 SC-005 Source 亦未给出漂移基线，且「冻结基线」按 L271 EP-006 为 unverified、待 plan/implement 收集冻结。(3) L289 SC-007 显式列出五要件（基线参照物=feature base 提交 3152eaa216f281b881e5df14ca68180fac3e142c；比较单元=plan 声明的 Expected Artifact Set 产物类+证据落点类等），但承载仅 FR-016、FR-022，不覆盖 FR-018/FR-020。(4) 全文件唯一「基线 30 条 blocking 门 / 0 违规」读数只出现在 L364 的 Clarifications 2026-12-16 clarify 问答叙述（dated record），无命令、提交或证据指针；L273 EP-008 为 unverified。按分级口径（承载成功准则的 containment claim 不可判定 → HIGH），HIGH 严重度成立。
  - **evidence_not_supported**:
    > 未实际运行 `scan-confirmation-gates.py` / `sync-mirrors.py`，故无法判断「30 条 blocking 门 / 0 违规」读数本身是否为真，也无法观测两脚本当前是否确为零新增；「无法独立复算」是从条款文本缺失基线绑定推出的判定——严格说读者仍可自行以 L56/L219/L289 具名的 feature base 提交「3152eaa…」为基线复跑并推断其为共享基线，但契约未将该基线绑定到 FR-018/FR-020/SC-005/SC-008；此外 L266 EP-001 已 verified 记录基线四对镜像 cmp rc 0，为 `sync-mirrors.py` 提供部分基线状态；验证为只读且仅读 requirements.md，未读取 plan 及后续阶段工件，无法观察下游是否另行补充基线定义。

#### `a3-F001` — verdict `pass` · 128-requirements-sc-acceptance-analyze-a3-a3-f001.verdict.json

- **check `verify-a3-F001`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > 被引位置与原文逐字核对一致：tech-agnostic-exception.contract.md:15 (C-205) 将 FR-022/SC-009「既有 owner 正文不改写」限定为「以本条款指定的消费面行为唯一改写面——改写范围逐行限于 FR-009 列出的文件与行，其余既有 owner 正文 MUST 保持零改写」，并要求 shared/guidelines/requirements-guidelines.md 的 checklist 三条与 Quick Rules / For AI Generation / Success Criteria Guidelines、docs/reference/commands/requirements.md 的对应行「MUST 改为类作用域措辞或指向 owner 例外节的指针；不得保留『所有 SC 必须无技术细节』的无条件矛盾句」；scope-and-containment.contract.md:18 (C-408) 写「既有 spec 目录、既有 owner 正文（除指定新增节/指针加法）与仓内既有脏文件 MUST NOT 改写」，其例外仅为增添性的指定新增节/指针加法，未覆盖既有行措辞改写；tasks.md:223 (T016) 明确要求 'rewriting to class-scoped wording plus owner pointer' 并点名改写 shared/guidelines/requirements-guidelines.md checklist three lines (22/33/44) 与 Quick Rules / For AI Generation / Success Criteria Guidelines (lines 134-150) 等既有行；tasks.md:254 (Phase 6 Goal) 写「既有 owner 正文（除指定新增节/指针）零改写」；tasks.md:259 (T030) 断言 'existing owner body is byte-unchanged except designated added sections/pointers'；tasks.md:287 (T036) 要求断言 'existing owner body (beyond designated added sections/pointers) ... untouched'。因 requirements-guidelines.md 即 C-201/C-205 指定的 owner 页，T016 对该页既有行的改写与 C-408/T030/T036 断言的 byte-unchanged except added sections/pointers 判据在文本上互斥，claim 成立且未夸大。
  - **evidence_not_supported**:
    > claim 的 quote 尾部写「T020/T030/T036 原句见 tasks.md」，其中 T020 与被引位置 tasks.md:223 (T016) 不符（T020 位于 tasks.md:238，是 sc-acceptance-coverage 门禁实现任务，与改写冲突无关），应为 T016；claim 正文与 evidence locations 均正确指向 T016，属引文标注笔误而非事实错误。验证者 fresh-context 只读，仅核对被引契约/任务/需求原文，未核对 plan.md 或其他未引用制品是否另有消解条款，也无法观察 implement 阶段最终采用何种读法；若执行者把 C-408 的「指针加法」扩张解释为涵盖既有行改写则可消解冲突，但该扩张无文本依据，C-205 的限定句仅针对「FR-022/SC-009 所称」而未在 C-408 中重述，且 T030/T036 的审计判据未引用 C-205 例外。

#### `a3-F002` — verdict `pass` · 128-requirements-sc-acceptance-analyze-a3-a3-f002.verdict.json

- **check `a3-f002-evidence-recheck`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > 逐行重读与原文比对确认 finding 全部引文属实：contract:11 C-301 来源 (b) 原文为「plan 覆盖表中该 SC 至少一行且场景单元非空并指向有效验收场景（requirements 场景定位或 plan 级 Given/When/Then）」，并含「判决 MUST 确定性、可复跑、无网络、无模型判断」；contract:12 C-302 失败枚举恰为「任一 SC 缺链接、引用未定义 SC、或场景单元为空」+「验证路径/证据单元为空」，无「场景单元未指向有效验收场景」类失败；contract:17 C-307 测试矩阵 (a)-(f) 及附列（仅散文、重复行、无 SC）无场景指向有效性用例；tasks.md:192 T005 恰为 9 组 fixture（covered-source-b, covered-source-a, missing-sc, unknown-sc, empty-scenario, empty-evidence, duplicate-invalid, prose-only, no-sc），无 invalid-scenario-pointer 例；tasks.md:238 T020 行有效性谓词逐字为「a row is valid only for a defined SC with a non-empty scenario cell and a non-empty verification/evidence cell」，其失败枚举与 T026（tasks.md:244）的验证清单同样不含场景指向有效性的判定；tasks.md:237 T019（owner 节任务）亦将来源 (b) 写成「non-empty scenario and verification path/evidence cells」，同样省略该条件。两文件 grep 显示「有效验收场景 / 场景定位」仅出现于 C-301 一处，无任何可判定定义（未定义场景定位语法、何种 Given/When/Then 构成有效靶点、由何检查判定），且全文件对 Given/When/Then 的另一出现（C-306）仅指 requirements 场景行的结构要求，非本条件的可判定口径。全任务 45 条均为未勾选 [ ]。因此该条件在语义 owner（C-301）、失败枚举（C-302/T020）、测试矩阵（C-307/T005/T026）与实现谓词（T020）中系统性缺席且无可判定定义，claim 的每项证据定位均成立。
  - **evidence_not_supported**:
    > finding 中「实现按 T020 落地会在该行判绿」为对尚未执行的实现的前向推断——tasks.md 45 项任务全部未勾选、门禁实现与 fixtures 尚未存在，验证者无法运行代码观察实际判定结果，只能确认 T020 的书面谓词不含该条件（若严格按 T020 谓词实现，非空 scenario 单元格确实不检查指向）。「无可判定定义」的范围仅经契约与 tasks.md 两文件核实（均在读域内），验证者未读取读域外的 requirements.md / plan.md / data-model.md 以排除他处定义；也未验证下游是否会在别处补充该谓词的检查。severity=HIGH 的依据不在 finding 证据中显式展开，验证者认为该缺口位于本特性核心门禁语义（C-301）与其可执行规约（T020/fixture 矩阵）之间的矛盾，且直接削弱「判决确定性」条款，维持 HIGH 合理。

#### `r2-a1-F001` — verdict `pass` · 128-requirements-sc-acceptance-analyze-r2-a1-r2-a1-f001.verdict.json

- **check `r2-a1-F001-C1`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > 重读被引原文逐项复算：requirements.md:156 (US5 #3) 写「失败名集合相对冻结基线 `comm -13` 为空」；:216 (FR-019) 写「定向套件相对冻结基线零新增失败（SC-005）」；:249 (RS-001 Joint acceptance) 写「失败名相对冻结基线零新增（SC-005）」；:271 (EP-006) 写「唯一测试入口 `scripts/bash/run-tests.sh` 可运行新增/受影响契约测试并相对冻结基线比较失败名 | 待 plan/implement 实测收集与基线冻结 | unverified」；:287 (SC-005) 写「定向相关套件相对冻结基线零新增失败」；:300 (SC-005 Source) 只写「经 `scripts/bash/run-tests.sh` 的定向套件输出与 `comm -13` 失败名比较读数」。全文 365 行中 `grep -n '冻结基线'` 恰命中 156/216/249/271/287，无任何一处给出冻结基线的参照提交/制品、冻结阶段或捕获者；同句 SC-005 及 SC-005 Source 仅对 `sync-mirrors.py --check` drift 部分绑定「基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c` 的零漂移状态」，该参照物未延伸至测试失败名集合比较；比较单元（失败名集合差 `comm -13` 为空）已在 L156/L287/L300 给出，基线参照物缺失，故无法据 requirements 原文独立复算「零新增失败」。`grep -n -E 'implement-feature|Test runs|测试运行' requirements.md` 零命中，全文无指向既有测试运行 owner 的指针；而 checklist :58 CHK027 原文明确点出该缺口（「冻结基线的 referent（何阶段冻结、由谁捕获）与比较形态（失败名集合 `comm -13` 为空）是否写明或经指针指向既有 owner（`.specify/skills/internal/implement-feature/SKILL.md` § Test runs）？」），且该 owner 实存：`.specify/skills/internal/implement-feature/SKILL.md:201` 起有「Test runs — the runner is the only entry」节，:207-209 定义基线捕获 `--names-out <spec-dir>/baseline-failed.txt` 与 `comm -13 baseline current`，证明既有 owner 可被指针引用而 requirements 未引用。claim 的 evidence locations、claimed quote 与核心断言逐项核实成立。
  - **evidence_not_supported**:
    > 1) EP-006 (requirements.md:271) 的 Evidence 列写「待 plan/implement 实测收集与基线冻结」，为冻结阶段提供了局部提示（推迟到 plan/implement），并非完全无阶段信息；但它在 Execution Premises 行的证据状态列而非条款/Measurement Sources，且明示 unverified，仍未给出参照提交/制品与捕获者，核心缺口不变。2) fresh-context 只读且读域限于 finding 证据所涉文件，未读 plan.md 或后续阶段制品核实基线是否已在下游被冻结/补齐；若 plan 阶段另行绑定则缺口可在下游消解，但 requirements 层按原文仍缺。3) SC-005 同句的 feature base 提交 `3152eaa21...` 是否可类推为测试基线参照物属读者推断，文本未如此声明，且 EP-006 明示基线冻结尚未发生，不能视作已绑定。4) severity=HIGH 属评审严重度判断（SC-005 验收判据不可独立复算），非本轮可复算文本事实；本校验仅确认 finding 事实成立，severity_after 维持 HIGH。

#### `r3-a1-F001` — verdict `pass` · 128-requirements-sc-acceptance-analyze-r3-a1-r3-a1-f001.verdict.json

- **check `r3-a1-F001-C1`** · result=`confirm` · severity_after=`HIGH`
  - **evidence_supported**:
    > 原文复算确认：(1) requirements.md:216 (FR-019) 将冻结基线绑为「implement 阶段入口（首次实现编辑前）由 implement 阶段执行者经唯一测试入口 scripts/bash/run-tests.sh 按定向相关套件的同一选择（same selection）实测捕获、并落盘为规格目录下 baseline-failed.txt」，并把「捕获旗标 --names-out、制品路径与比较形态 comm -13 baseline current」的 owner 指为 .specify/skills/internal/implement-feature/SKILL.md § Test runs；同口径见 L156 (US5 #3)、L249 (RS-001)、L271 (EP-006)、L287 (SC-005)、L300 (SC-005 Source)，SC-005 判据为「定向套件…失败名集合差 comm -13 相对该冻结基线为空」。(2) 复算 grep：requirements.md 中『全量』仅 L292（SC-010 的 48 份 spec 复跑读数，与测试基线无关），无 efficiency-model / 两槽位 / targeted-set / --full 命中（grep rc=1），即未引用两槽位测试预算 owner。(3) cross-domain owner 原文：efficiency-model.md:87 定义全量测试运行=不带路径/测试过滤器的完整套件；:91 表 `baseline | implement 起点（首个任务前） | run-tests.sh --full --names-out <spec-dir>/baseline-failed.txt`；:92 closure 为全量 + comm -13；:94 implement 内 MUST NOT 再运行第二次全量套件；:96 明写「证据路径拼写（本节唯一 owner）」= <spec-dir>/baseline-failed.txt 与 final-failed.txt；dispatch-recipes.md:192（owner: efficiency-model §2）记 baseline E2 行=run-tests.sh --names-out 全量、中间阶段与 review 只跑 targeted-set-v1、closure=全量 --names-out + comm -13。(4) implement-feature/SKILL.md:201-209 确含 --names-out <spec-dir>/baseline-failed.txt 与 comm -13 baseline current，但无全量/定向选择口径，也无两槽位预算规则。(5) 变更来源：git log -p 确认「按定向相关套件的同一选择（same selection）实测捕获…owner 指针」由 e35d7e71f（fix … r2-a1-F001，repair-r2）引入。因此『定向相关套件』（子集选择）与 owner『全量』（无过滤完整套件）口径冲突、路径拼写唯一 owner 在 §2 与 implement-feature § Test runs 之间未对齐、SC-005 零新增失败基线口径与 owner 不一致均成立。
  - **evidence_not_supported**:
    > 未证实/超出本 finding 证据边界：(1) 两文对路径字面量（<spec-dir>/baseline-failed.txt）与名称级 comm -13 形态本身一致，冲突在「选择范围（定向 vs 全量）」与「路径拼写 owner 归属」，非路径拼写分歧；时点措辞『首次实现编辑前』与 owner『首个任务前』略有不同但未据此判冲突。(2) 未检查 audit-test-budget.py 是否机械拒绝非 --full 的 baseline 槽位行，也未核对 plan/tasks 是否另有消费该基线口径——运行时/审计后果未实测。(3)『round-2 修复引入』仅对冻结基线绑定句与 owner 指针成立（e35d7e71f）；『定向相关套件』措辞在初版 1ea8eff48 已存在，非 r2 首造。(4) 未判定 implement-feature § Test runs 自身对 --names-out/comm -13 的 owner 主张是否构成另一处越权（本 finding 只指 requirements 归属与 §2 唯一 owner 未对齐）；未读取其他 finding 文件或 plan/tasks 制品。

### 4.3 downgrade / reject 观测

- **downgrade = 0**、**reject = 0**（合计 7 sent / 7 confirm）；无降级率/驳回率观测，无 Unvalidated Findings 附录条目。
- **R4 验证波**：0 sent（R4 无 CRITICAL/HIGH；MEDIUM/LOW 按 §5.5 免验证）。

### 4.4 Unvalidated Findings（附录）

- **0 条**（reject 0）。

## 5. 开放 M/L 清单（Open MEDIUM/LOW — 转入 implement 关注）

终态（R4）开放 M/L = **44 条（28 MEDIUM / 16 LOW）**（全轮无 M/L 被修复；7 条 repair 仅处理确认 HIGH）。逐轮逐包计数如下（全量明细见各 findings 文件，本表不复制正文）。

**逐轮逐包开放 M/L 计数（当轮包读数；M/L 无闭合）**

| 轮次 | a1（M/L） | a2（M/L） | a3（M/L） | 轮次合计（M/L） |
|---|---|---|---|---|
| R1 | 16 / 5 | 2 / 3 | 5 / 4 | 23 / 12 |
| R2 | 17 / 5 | 3 / 4 | 5 / 6 | 25 / 15 |
| R3 | 17 / 5 | 3 / 4 | 6 / 7 | 26 / 16 |
| R4 | 17 / 5 | 3 / 4 | 8 / 7 | 28 / 16 |

**终态开放 M/L 按来源轮次 × 包（去重来源计一次）**

| 来源轮次 · 包 | 终态开放 M | 终态开放 L | 小计 | 代表性 id / 一句话 | 全量明细指针 |
|---|---|---|---|---|---|
| R1 · a1 | 16 | 5 | 21 | `r4-a1-F004`（FR-003 非空/`None` 谓词未定义，M）；`r4-a1-F005`（三节标题语法不一致，M）；`r4-a1-F006`（场景行语法/引用 token 边界未定义，M）；`r4-a1-F010`（Open Questions 零问形态/自身 L328 不合字面，M）；`r4-a1-F019`（Architecture 断言无 FR/SC 锚点，M）；`r4-a1-F021`（CL L31 陈旧句，L） | `a1-findings.md` → `r2-a1-findings.md` → `r3-a1-findings.md` → `r4-a1-findings.md` |
| R1 · a2 | 2 | 3 | 5 | `r4-a2-F001`（quickstart Scenario 4 缺 `--write --only scripts`，M）；`r4-a2-F002`（plan scripts 行 Verify「同上」失效，M）；`r4-a2-F003`（Teardown 分类表述，L）；`r4-a2-F004`（Scenario 4 step 2 缺 4 个 pinned-test 模块，L）；`r4-a2-F005`（既有 `.specify/specs/` 目录未限定本特性之外，L） | `a2-findings.md` → `r2-a2-findings.md` → `r3-a2-findings.md` → `r4-a2-findings.md` |
| R1 · a3 | 5 | 4 | 9 | `r4-a3-F001`（C-305「plan 阶段证据 MUST 记录门禁判决」无认领任务，M）；`r4-a3-F002`（US2 任务集不在 T029–T041 闭包内，M）；`r4-a3-F003`（`test_expression_gates_doc.py` 无重钉 owner，M）；`r4-a3-F004`（C-303 开放字面量集合，M）；`r4-a3-F005`（GATE-4 未覆盖全 SC 状态行 vs 宪法 VII，M）；`r4-a3-F011`（T044 无承载，L） | `a3-findings.md` → `r2-a3-findings.md` → `r3-a3-findings.md` → `r4-a3-findings.md` |
| R2 · r2-a1（新增） | 1 | 0 | 1 | `r4-a1-F001` ← `r2-a1-F002`（每条新规则定义点计数未排除 `.specify/` 镜像，M） | `r2-a1-findings.md` / `r4-a1-findings.md` |
| R2 · r2-a2（新增） | 1 | 1 | 2 | `r4-a2-F006`（plan SC-009 行仍为无条件零改写，M）；`r4-a2-F007`（plan Summary 失败类缺 invalid scenario locator，L） | `r2-a2-findings.md` / `r4-a2-findings.md` |
| R2 · r2-a3（新增） | 0 | 2 | 2 | `r4-a3-F010`（EAS 行 15/19 Owning 漏 T025，L）；`r4-a3-F011`（T044 无承载，L） | `r2-a3-findings.md` / `r4-a3-findings.md` |
| R3 · r3-a1（新增） | 0 | 0 | 0 | — | `r3-a1-findings.md` |
| R3 · r3-a2（新增） | 0 | 0 | 0 | — | `r3-a2-findings.md` |
| R3 · r3-a3（新增） | 1 | 1 | 2 | `r4-a3-F012`（{T027..T030} 链未进入 T041–T045 闭包，M）；`r4-a3-F013`（coverage row 78 Owning 过度包含 T012/T040/T044，L） | `r3-a3-findings.md` / `r4-a3-findings.md` |
| R4 · r4-a1（新增） | 0 | 0 | 0 | — | `r4-a1-findings.md` |
| R4 · r4-a2（新增） | 0 | 0 | 0 | — | `r4-a2-findings.md` |
| R4 · r4-a3（新增） | 2 | 0 | 2 | `r4-a3-F014`（C-406 比较单元 `--json` 集合差 vs T034 仅 `--summary`，M）；`r4-a3-F015`（C-301「编号区间」语法未传播到 tasks，M） | `r4-a3-findings.md` |
| **合计** | **28** | **16** | **44** | 全量明细见 12 份 findings 文件（`test-evidence/analyze/*-findings.md`） | — |

- 口径说明：R1 原始检测 M/L = a1 16/5 + a2 2/3 + a3 5/4 = 23 M / 12 L；R2 新增 M/L 2 M / 3 L（`r2-a1-F002`、`r2-a2-F006`、`r2-a2-F007`、`r2-a3-F010`、`r2-a3-F011`）；R3 新增 M/L 1 M / 1 L（`r3-a3-F012`、`r3-a3-F013`）；R4 新增 M/L 2 M / 0 L（`r4-a3-F014`、`r4-a3-F015`）→ 终态 28 M / 16 L = 44。R1–R4 无任何 M/L 被修复（repair-r1/r2/r3 范围均仅限确认 HIGH）。
- R4 终态 44 条中无 HIGH/CRITICAL（全部为 M/L），故无 rejected/downgraded 行需附录；代表项均为 implement 前建议顺手闭合的 MEDIUM/LOW；口径 §7：LOW/MEDIUM only → proceed with suggestions。

## 6. Coverage Summary

| 核对项 | 读数（可由输入复算） | 结论 |
|---|---|---|
| 需求制品 | `requirements.md` 365 行（validator 式换行切分 366 行 / 32 definition rows / 3 shared strings）；22 FR / 10 SC / 6 US / 20 场景 / 15 Edge Cases / 10 显式排除项 / 3 STR / 14 A / 8 RS / 8 EP / 11 Clarification Q；与 CL、QCL 自述一致 | 结构完整 |
| 契约 | 4 份 / 34 clauses（`C-101..C-109`=9、`C-201..C-206`=6、`C-301..C-309`=9、`C-401..C-410`=10），每个 id 恰定义一次；读域无悬空 `C-NNN`；4 份契约 header FR 并集 == clause FR 并集 == traceability FR 行；总并集 = FR-001…FR-022（22/22） | 闭合 |
| 条款覆盖核算 | `account-clause-coverage.py` status ok；claimed clauses 34；`[clause-uncovered]` pass (785，0 beyond frozen baseline)；`[fr-uncovered]` pass (0，22/22)；`[coverage-baseline-delta]` pass (0)；`[clause-unparsable]` fail (103，pre-existing 语料级 warning，0 error / 1 warning，status ok) | 闭合（含既有 warning） |
| 覆盖基线 | `coverage-baseline.txt` 冻结 787 行 / 785 名称（由 tasks 阶段冻结） | 冻结可用 |
| 任务 | 45 行 `T001`…`T045` / 9 相位；34/34 clauses 各被 `[green]` 恰认领一次；FR 22/22 被 ≥1 任务承载；SC 10/10 被提及；`[P]` 组写面互斥（T001–T002、T003–T006、T039–T040）；`blockedBy` 引用全解析且指向更早任务、无环；T007 blockedBy T003–T006，T008+ closure 均含 T007；Tests Mode ON；26 新 fixtures（6 区节 + 18 门禁对 + 2 类样例）、4 新契约模块、4 受影响 pinned tests、7 既有 fixture 更新 | 覆盖闭合；排序/认领缺口记 r4-a3-F001/F002/F003/F010/F011/F012/F013/F014/F015 |
| 计划 / 设计面 | Constitution Check 26 行（I–XXVI）26/26 Pass；Decision Tensions T-001…T-004（validate-decision-tensions status ok，0 error / 0 warning，4 records）；EAS 77 成员 = standard-spec-stage 13 / feature-delivery 58 / pinned-test 4 / lifecycle-target 2（+ row 78 evidence-sink class 非 EAS 成员）；Fact Impact Sweep F1…F10；data-model E-1..E-10 / V-1..V-5 / I-1..I-9；research M-1..M-12 / D-1..D-8 / R-1..R-3；quickstart Scenario 0–5 + Teardown（Scenario 0 读数：32 definition rows、3 shared strings、366 行、30 blocking / 0 violations、flow_class=execution/source=declaration） | 除已记录 M/L 外闭合（plan 侧残留记 r4-a2-F001/F002/F006/F007） |
| 检查清单问责（pass H） | QCL 40 项 CHK001…CHK040 连续唯一、40/40 traceability anchors、主维度 11/6/5/4/4/3/3/2/1/1；未勾 `[Gap]` 6 条全 raised（CHK004→`r4-a1-F012`；CHK006→`r4-a1-F005`；CHK015→`r4-a1-F011`；CHK018→`r4-a1-F007`；CHK029→`r4-a1-F013`；CHK038→`r4-a1-F014`）→ unchecked + unraised + undispositioned = 0；CL 17 项 `[x]` / 0 项未勾选 | 欠账 0 |
| Repair gates（repair-r1 / repair-r2 / repair-r3） | `validate-requirements.py` status ok 0 error / 0 warning（366 行 / 32 definition rows / 3 shared strings）；`pre-analyze-check` stages requirements / plan / tasks 均 decision=pass errors=0 advisories=108 waived=0；`validate-tasks.py` PASS 0 error / 0 warning；`account-clause-coverage.py` status ok claimed clauses 34 FR 22/22 uncovered-beyond-baseline 0（0 error / 1 warning）；repair-r1 Gate 7 只读基线确认 `scan-confirmation-gates.py` 30 blocking gates / 0 violations、`sync-mirrors.py --check` 零漂移；各 gate 文件末含 E3 行记录 | 通过 |
| Zero-finding floor | 各轮均有非零 finding（R1 40 / R2 41 / R3 43 / R4 44），不适用 floor 采样声明 | 不适用 |

## 7. Feature Linkage Summary

| 核对项 | 读数 | 结论 |
|---|---|---|
| 注册表 `.specify/features.md` | Total Features 121 = 121 数据行；row 128 Status=Planned；header Last Updated 与 128 行均含 checklist 阶段记录（2026-12-16）；Related Feature 10 候选 Status 与 FI 对应行实测一致（053/069/123 Implemented；077/117/119/124/125 Ready for Review；081/084 Completed） | 链接在；未发现 linkage drift |
| 详情 `.specify/features/128-requirements-sc-acceptance.md` | Status Planned（= FI row 128）；Last Updated / Status Tracking 含 requirements→clarify→plan→tasks→checklist 五阶段记录；Name / Details / Spec Path 与 req 一致；FD Description 为 FI 摘要扩写、语义无冲突 | 链接在；无 drift |
| `feature-ref.md` | FR 22 行 / SC 10 行；FR 映射条款并集 = 34/34（C-101..C-410），无未映射条款；Counts 节与各表一致 | 域内映射闭合 |
| 标签一致性 | contracts / tasks 域内标签一致（`128-requirements-sc-acceptance`） | 一致 |
| **Feature Linkage %** | 域内可机械计算：FR→clauses 22/22（100%）· SC→evidence 10/10（100%）· 标签一致 · tasks↔FR/SC 22/22、10/10（100%） | **100%**（in-domain）；registry/detail 一致，无新 drift |

## 8. Constitution Alignment Issues

| 核对项 | 读数 |
|---|---|
| CRITICAL 宪法冲突 | **0 条** |
| 各域对齐读数 | 读域内无显式宪法 MUST 冲突；Constitution Check 26 行 I–XXVI 连续且 26/26 Pass；宪法 v1.23.0 / 26 principles |
| Principle VII Pre-Status-Flip Gate | 覆盖缺口记 MEDIUM `r4-a3-F005`（GATE-4 仅断言 final-path SC-001/SC-002/SC-003 + smoke，未覆盖宪法 `.specify/constitution.md:325` 要求的每个 SC 状态行）——category=coverage-gap，非原则冲突 |
| 正向对齐检查 | Principle IV Test-First（Tests Mode ON；T003–T006 先于 T007；T008+ closure 含 T007）；Principle VII（GATE-3 零未决任务、GATE-4 final-path）；Principle XIV OSOT（C-403 单一定义点计数 = 1；pointer-not-copy；C-405 owner 指针）；Principle XVI Fast Fail（T044 停并点名失败门）；Principle XXV Commission Fidelity（C-401 verbatim Input + T002）；Principle XXVI Gitignore（C-407；T032 受制裁 `.specify/.tmp/`）；Principles IX/XXI（C-406 零新机制、无新功能脚本）；Closed-Set Claims（C-405 基线参照物具名、C-409 五要件、C-408 基线全哈希 `3152eaa216f281b881e5df14ca68180fac3e142c`） |
| 结论 | **Constitution Alignment Issues：0 条 CRITICAL 冲突**；1 条覆盖率缺口（`r4-a3-F005`，MEDIUM，与 Principle VII 挂钩，非冲突） |

## 9. Unmapped Tasks

- **Unmapped Tasks = 1（按 requirement 声明口径）**：`T044`（Completion Gate final re-validation）是 45 条任务行中唯一没有 `— 承载 FR-…`（亦无 SC）声明的任务行（`r4-a3-F011`，LOW）；FR 22/22、SC 10/10 仍由其他任务完整承载，条款 34/34 green claims 完整。
- **Advisory / 缺口（非未映射任务）**：`r4-a3-F001`（M，C-305 末句「plan 阶段证据 MUST 记录门禁判决」无认领任务）；`r4-a3-F002`（M，US2 {T015..T018} 不在 T029–T041 blockedBy 闭包内）；`r4-a3-F012`（M，{T027..T030} 未进入 T041–T045 闭包、T030 零引用）；`r4-a3-F010`（L，EAS 行 15/19 Owning 漏 T025）；`r4-a3-F013`（L，row 78 Owning 过度包含 T012/T040/T044）。45/45 任务均有相位归属，所有 `TNNN` 引用可解析，依赖 acyclic。

## 10. Systemic Observations

1. **可判定谓词 / 验收证据形态未闭合簇（cluster）**：4 轮持续存在且占终态开放 M/L 多数——定义点计数未排除镜像（`r4-a1-F001`）、FR-003 非空/`None` 谓词（`r4-a1-F004`）、三节标题语法（`r4-a1-F005`）、场景行语法/token 边界（`r4-a1-F006`）、空证据失败类（`r4-a1-F007`）、flow-class 适用声明（`r4-a1-F008`）、FR-015 测试矩阵缺三条边界（`r4-a1-F009`）、Open Questions 零问形态（`r4-a1-F010`）、「清单」身份（`r4-a1-F011`）、FR-002 禁令（`r4-a1-F012`）、下游分发验证（`r4-a1-F013`）、FR-021 合规维度（`r4-a1-F014`）、逐字范围（`r4-a1-F015`）、SC-010 回归 oracle（`r4-a1-F016`）、FR-016 规则段落边界（`r4-a1-F017`）。→ implement 前按「谓词 + 证据载体」成对补齐；不抬高任何单行 severity。
2. **自指合规缺口仍存**：本规格 `## Open Questions` 唯一 bullet（L328）不满足 FR-004 字面（无 `Q-NN`、无处置字段）；`Architecture` 三条 bullet（L334–L336）无任何 FR/SC 锚点，对 FR-005 回溯要求不可判定（`r4-a1-F010`、`r4-a1-F019`）。
3. **修复波收敛模式**：三轮 repair 均精准闭合其确认 HIGH（R1 5 条、R2 1 条、R3 1 条），无 downgrade/reject、无 M/L 被顺带改动；repair-r2 的冻结基线绑定引入 1 条新 HIGH `r3-a1-F001`（口径「定向相关套件」与两槽位 owner「全量」冲突），由 repair-r3 对齐 `baseline` 槽位全量基线并拆分 owner 后闭合；repair-r3 引入 0 条新 finding。R4 新增 2 条 M（`r4-a3-F014`：C-406 `--json` 集合差 vs T034/T001 仅 `--summary`；`r4-a3-F015`：C-301「编号区间」语法未传播到 tasks）为既有条款口径与 tasks 未同步的缺口，非 repair-r3 新造。→ 修复时同步面应按「requirements / contracts ↔ plan / data-model / research / quickstart / feature-ref / tasks」清单化。
4. **plan / quickstart 镜像 scripts 面对命令缺失与摘要漂移**：`r4-a2-F001`（quickstart Scenario 4 缺 `--write --only scripts`）与 `r4-a2-F002`（plan scripts 行 Verify「同上」失效）同根；`r4-a2-F006`（plan SC-009 行仍无条件零改写 vs feature-ref 例外）与 `r4-a2-F007`（plan Summary 缺 invalid scenario locator 失败类）为 plan 侧未随 repair 同步。→ implement 以 contracts / feature-ref 为准或先补齐 plan 摘要。
5. **tasks 依赖图与覆盖核算缺口**：{T027..T030} 叶子链未进入 T041–T045 闭包（`r4-a3-F012`）、US2 未进入 T029–T041 闭包（`r4-a3-F002`）、C-305 无认领（`r4-a3-F001`）、`test_expression_gates_doc.py` 无重钉 owner（`r4-a3-F003`）、C-303 开放字面量集（`r4-a3-F004`）、EAS 行 15/19 漏 T025（`r4-a3-F010`）、T044 无承载（`r4-a3-F011`）、row 78 过度包含（`r4-a3-F013`）、C-406 `--json` 比较单元无执行者（`r4-a3-F014`）、C-301 区间语法（`r4-a3-F015`）。→ implement 前建议先闭合依赖闭包与门禁执行者缺口。
6. **宪法对齐**：全轮无 CRITICAL/MUST 冲突；唯一与原则挂钩的缺口为 Principle VII 的全 SC 状态行覆盖（`r4-a3-F005`，MEDIUM coverage-gap）。

## 11. Metrics

- **Total Reqs**：22 FR + 10 SC（另 6 US / 20 场景 / 15 Edge / 3 STR / 14 A / 8 RS / 8 EP / 11 Clarification Q；4 契约 34 条款；45 任务 / 9 相位；EAS 77 成员）。
- **Tasks**：45 行 / 9 相位 / 34 green claims（34 distinct clauses）/ Tests Mode ON / 26 新 fixtures / 4 新模块 / 4 pinned tests / 7 既有 fixture 更新。
- **Coverage %**：clauses 34/34 claimed（100%）；FR 22/22（100%）；SC 10/10（100%）；FR→SC 22/22；SC→Acceptance Scenario 10/10；SC→Measurement Sources 10/10；FR/SC 任务引用 22/22、10/10（100%）。
- **Feature Linkage %**：in-domain 100%（0 drift；FI 121 行、row 128 Planned、10 候选状态一致）。
- **Finding 总量（全轮 raw）**：168 条（R1 40 / R2 41 / R3 43 / R4 44）→ **CRITICAL 0 / HIGH 7 / MEDIUM 102 / LOW 59**。
- **R4 终态开放（44 条）**：**CRITICAL 0 / HIGH 0 / MEDIUM 28 / LOW 16**；primary category：ambiguity 14 · inconsistency 15 · underspecification 6 · coverage-gap 9 · duplication 0；constitution-alignment 0 standalone（1 条 coverage-gap 与宪法 Principle VII 挂钩：`r4-a3-F005`）。
- **验证波**：sent 7 → confirm 7 / downgrade 0 / reject 0（downgrade 率 0/7；reject 率 0/7）。
- **门读数**：R4 新增经确认 C/H = 0；前轮经确认 C/H unresolved/partially = 0 → **门判定 PASS**。
- **清单欠账**：0（QCL 6 个 `[Gap]` 全 raised；requirements checklist 17/17 `[x]`）。

## 12. Rerun delta

### 12.1 R1（首轮）

- 无前轮基线；首轮检测 40 条（C 0 / H 5 / M 23 / L 12）。

### 12.2 R2 vs R1（repair-r1 提交 `5f37b766b` / `bb8678642` 后全量重跑）

- **Resolved Since Last Run（5 条）**：
  - `a1-F001` — repair-r1 `5f37b766b`：FR-018 限定 mirror-paired 面（六对 `MIRROR_PAIRS`）、docs/tests/src 为非镜像面；C-404 同步；`r2-a1` residue fixed。
  - `a1-F002` — repair-r1 `5f37b766b`：FR-022/SC-009 例外扩为指定新增节、指针加法与 FR-009 消费面行改写；`r2-a1` residue fixed。
  - `a1-F003` — repair-r1 `5f37b766b`：FR-018/FR-020/SC-005/SC-008 绑定 feature base 提交基线与比较单元；`r2-a1` residue fixed。
  - `a3-F001` — repair-r1 `bb8678642`：C-408/T006/T030/T036/Phase 6 Goal 统一 C-205 消费面行改写例外；`r2-a3` residue fixed。
  - `a3-F002` — repair-r1 `bb8678642`：C-301 引入可判定场景定位谓词并同步 C-302/C-303/C-307(g) 与 T005/T019/T020/T021/T026；`r2-a3` residue fixed。
- **New Since Last Run（6 条）**：`r2-a1-F001`（H：SC-005 冻结基线缺参照物/Owner 指针）、`r2-a1-F002`（M：定义点计数未排除镜像）、`r2-a2-F006`（M：plan SC-009 行无例外 vs feature-ref）、`r2-a2-F007`（L：plan Summary 缺 invalid scenario locator 失败类）、`r2-a3-F010`（L：EAS 行 15/19 漏 T025）、`r2-a3-F011`（L：T044 无承载）。
- **carried over（35 条）**：r2-a1 21（`r2-a1-F003`…`F023` ← `a1-F004`…`F024`）+ r2-a2 5（`r2-a2-F001`…`F005` ← `a2-F001`…`F005`）+ r2-a3 9（`r2-a3-F001`…`F009` ← `a3-F003`…`F011`）。

### 12.3 R3 vs R2（repair-r2 提交 `e35d7e71f` 后全量重跑）

- **Resolved Since Last Run（1 条）**：`r2-a1-F001` — repair-r2 `e35d7e71f` 绑定冻结基线参照物（`baseline-failed.txt`、implement 阶段入口、owner implement-feature § Test runs）并同步 L150/L156/L249/L271/L287/L300、`plan.md:35`/`:414`、C-405；`r3-a1` residue fixed 1（残余口径偏差另立 `r3-a1-F001`）。
- **New Since Last Run（3 条）**：`r3-a1-F001`（H，由 repair-r2 冻结基线绑定引入：口径「定向相关套件」与两槽位 owner「全量」冲突）、`r3-a3-F012`（M：{T027..T030} 未进入 T041–T045 闭包）、`r3-a3-F013`（L：coverage row 78 Owning 过度包含）。
- **carried over（40 条）**：r3-a1 22（`r3-a1-F002`…`F023` ← `r2-a1-F002`…`F023`）+ r3-a2 7（`r3-a2-F001`…`F007`）+ r3-a3 11（`r3-a3-F001`…`F011`）。

### 12.4 R4 vs R3（repair-r3 提交 `41b17c1ef` 后全量重跑）

- **Resolved Since Last Run（1 条）**：`r3-a1-F001` — repair-r3 `41b17c1ef` 对齐 `baseline` 槽位全量基线 `<spec-dir>/baseline-failed.txt` 与 owner 分工（efficiency-model §2 / implement-feature § Test runs / test-execution-efficiency），同步 L156/L216/L249/L271/L287/L300、`plan.md:35`/`:414`、C-405、`tasks.md:31`/`:179`/`:302`；`r4-a1` 修复点复核确认已闭合（residue fixed 1）。
- **New Since Last Run（2 条）**：`r4-a3-F014`（M：C-406 比较单元 `--json` 集合差 vs T034/T001 仅 `--summary`）、`r4-a3-F015`（M：C-301「编号区间」语法未传播到 T019/T020/T005/T026）。
- **carried over（42 条）**：r4-a1 22（`r4-a1-F001`…`F022`）+ r4-a2 7（`r4-a2-F001`…`F007`）+ r4-a3 13（`r4-a3-F001`…`F013`）。
- **Headline**：前轮经确认 C/H 全部清零（7/7 已闭合）与 R4 复跑未见新确认 C/H（0）为两个独立陈述，本报告二者同时成立；R4 新增仅 2 条 MEDIUM。

## 13. 只读声明、输入质量记录与限制

- **唯一写面**：本文件（`.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze/merged-report.md`）与 `.specify/specs/128-requirements-sc-acceptance/test-evidence/analyze.jsonl`（E3 `stage-status` 行）。未修改任何 findings / verdict / repair 记录 / repair gates 输入；未提交、未 push、未改动 tracked 文件、未派发子代理、未加载驱动技能、未写状态脊。
- **输入清单披露**：12 份 findings + 3 份修复记录 + 7 份 verdict（R1 5 + R2 1 + R3 1 = 7，与 `verifier-dispatch.jsonl` 7 行 1:1）+ 3 份 repair gates + 3 份 repair jsonl，全部只读归并。
- **输入质量记录**：
  - 12 份 findings 中 7 份带显式异常行且均为「未发现异常」（a3、r2-a2、r2-a3、r3-a2、r3-a3、r4-a2、r4-a3）；a1、a2、r2-a1、r3-a1、r4-a1 五份未单列异常行，文件内亦未记录异常。
  - 7 份 verdict 顶层 `verdict=pass`、check `result=confirm`、`severity_after=HIGH`；`stage_attempt` 字段分别为 a1-F001/F002/F003=1、a3-F001=1、a3-F002=3（check id `a3-f002-evidence-recheck`）、r2-a1-F001=2、r3-a1-F001=3；`wp_attempt=1`。无 `downgrade`、无 `reject`。
  - `verifier-dispatch.jsonl` 7 行（R1 5 + R2 1 + R3 1），`result=verdict`；R1 各行 `elapsed_s=null`，R2=56s，R3=143s（按记录原样披露）。
  - repair gates：repair-r1 含 8 gates、repair-r2/r3 各 7 gates；三轮均 `validate-requirements` status ok 0 error/0 warning、`pre-analyze-check --stage requirements/plan/tasks` decision=pass errors=0 advisories=108 waived=0、`validate-tasks` PASS 0/0、`account-clause-coverage` status ok（0 error / 1 warning，`clause-unparsable fail (103)` 为 pre-existing 语料级 warning）。
  - findings 的 id / severity / 四态原文未改写；M/L 未经独立验证（按 §5.5 免验）；cross-domain 事项仅作提及，未作判定依据。
- **限制**：各轮包 read domain 为文件级互斥，cross-domain 事项仅作指针解析与背景；归并计数均由输入逐条复算（168 个 finding id 唯一、0 跨包重复；R4 终态 44 = 28 M / 16 L）。

---

_归并完成：2026-12-16 · stage-integrator · 输入 counts: findings 12 份 / repair 3 份 / verdict 7 份 / dispatch 7 行 / repair-gates 3 份 / repair-jsonl 3 份 · 写面 2 文件（merged-report.md + analyze.jsonl）_
