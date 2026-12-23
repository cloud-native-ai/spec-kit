# analyze 合并报告 — 130-mieb-bounded-overdelivery

- **Line / stage**: `130-mieb-bounded-overdelivery` / `analyze`（4 轮回环：R1 检测 + 独立验证 + repair-r1 → R2 全量重跑 + 独立验证 + repair-r2 → R3 增量复检 + 独立验证 + repair-r3 → R4 增量复检；stage-integrator 确定性归并）· run `r20261218T024002Z-130a` · 2026-12-18
- **归并**: stage-integrator 确定性归并 · 本报告为唯一分析报告产出（E3 行见 `test-evidence/analyze.jsonl`）
- **归并规则**: 轮次时间序 `R1 → R2 → R3 → R4` → 包序（`a1 → a2 → a3`；R3/R4 仅 `a1`）→ 节内按 finding id 字典序；跨包/跨轮重复 id 先声明先得（保留指针指向被抑制副本）。**跨包新声明重复 id 实测 = 0**：R1 45 条（a1 22 + a2 12 + a3 11）、R2 检测新增 17 条 id（`r2-a1-F014…F018` 5 + `r2-a2-F001…F004` 4 + `r2-a3-F001…F008` 8；其中 `r2-a2-F001` 显式 `carried_from: a2-F012`，为同一对象的 residue 再登记）、R3 新增 1 条（`r3-a1-F001`）、R4 新增 0 条；全轮 63 个 id / 62 个唯一 finding 对象。R2 `r2-a1-F001…F013` 为 `a1-F006…F022` 的 carried 状态副本（先声明为 R1 `a1-*`，指针指向 `r2-*` 状态副本）；R3/R4 carried disposition 行复述 R2 与 R1 的 id，均为状态副本，非新声明。
- **输入 findings（8 份，全部只读）**: `test-evidence/analyze/a1-findings.md` · `a2-findings.md` · `a3-findings.md`（R1）· `r2-a1-findings.md` · `r2-a2-findings.md` · `r2-a3-findings.md`（R2）· `r3-a1-findings.md`（R3）· `r4-a1-findings.md`（R4）
- **输入修复记录 / 门读数（6 份，全部只读）**: `test-evidence/repair-r1-notes.md` · `repair-r1-gates.txt` · `repair-r2-notes.md` · `repair-r2-gates.txt` · `repair-r3-notes.md` · `repair-r3-gates.txt`
- **输入 verdict（14 份，全部只读）**: `wp/130-mieb-bounded-overdelivery-analyze-a1-a1-F001.verdict.json` … `…-a1-a1-F006…`（6）· `…-a2-a2-F001…` … `…-a2-a2-F004…`（4）· `…-a3-a3-F001…` · `…-a3-a3-F002…`（2）· `…-r2-a3-r2-a3-F001…`（1）· `…-r3-a1-r3-a1-F001…`（1）。**数量口径校正（如实披露）**：派发描述记「13 份：R1 12 + R2 1 + R3 1 → 实为 14 份」（字面相加即 14，描述数字 13 为笔误）；目录实读 14 份（R1 12 + R2 1 + R3 1 = 14），无缺失、无多余。
- **修复提交**: `4adcd6221`（repair-r1：11 条确认 C/H 联合修复 + 14 条 M/L 顺带闭合）· `4bb76c5e1`（repair-r2：`r2-a3-F001`）· `a789286b3`（repair-r3：`r3-a1-F001`）
- **四态词表归一**: `fixed` / `resolved` → **已闭合**；`partially` / `partially-resolved` → **部分**；`open` / `still-open` / `unresolved` → **未闭合**；`deferred`（具名延后）→ **具名延后**；`reject` 单列附录（本线 reject = 0）。
- **归并原则**: 不改变任何输入包内的判定、严重级与四态原文；只做归并、计数与门读数；全部计数可由上述输入逐条复算。

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 | 包（派发顺序） | 新增 C | 新增 H | 新增 M | 新增 L | 前轮确认 C/H 四态（归一为 已闭合 / 部分 / 未闭合 / 具名延后） | 独立验证波 sent / confirm / downgrade / reject | 修复提交 |
|---|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 1 | 11 | 24 | 9 | n/a（首轮检测） | 12 / 11 / 1 / 0 | `4adcd6221`（repair-r1：11 条确认 C/H 联合修复 + 14 条 M/L 顺带闭合（10 M + 4 L）；9 条 PLAN-EDIT 全 minor；audit `classification=declared`） |
| R2 | r2-a1 → r2-a2 → r2-a3 | 0 | 1 | 8 | 8 | **已闭合 11 · 部分 0 · 未闭合 0 · 具名延后 0**（R1 确认 11 全 fixed） | 1 / 1 / 0 / 0 | `4bb76c5e1`（repair-r2：`r2-a3-F001`；2 条 PLAN-EDIT 全 minor；audit `classification=declared`） |
| R3 | r3-a1 | 0 | 1 | 0 | 0 | **已闭合 1 · 部分 0 · 未闭合 0 · 具名延后 0**（`r2-a3-F001` fixed） | 1 / 1 / 0 / 0 | `a789286b3`（repair-r3：`r3-a1-F001`；无 plan-owned 触碰 → audit `classification=none`） |
| R4 | r4-a1 | 0 | 0 | 0 | 0 | **已闭合 2 · 部分 0 · 未闭合 0 · 具名延后 0**（`r3-a1-F001` fixed；`r2-a3-F001` still fixed） | 0 / 0 / 0 / 0（无新增 C/H，不触发验证波） | 无新修复提交（HEAD 保持 `a789286b3`；R4 无新发现） |

**逐包新增计数（检测原始读数，可由各 findings 文件复算）**

| 轮次 | 包 | C | H | M | L | 合计 | 说明 |
|---|---|---|---|---|---|---|---|
| R1 | a1 | 0 | 6 | 14 | 2 | 22 | a1-F001…F022 |
| R1 | a2 | 0 | 4 | 3 | 5 | 12 | a2-F001…F012 |
| R1 | a3 | 1 | 1 | 7 | 2 | 11 | a3-F001…F011 |
| R2 | r2-a1 | 0 | 0 | 4 | 1 | 5 | 新增 id `r2-a1-F014…F018`；另 13 条 carried residue 行（`r2-a1-F001…F013` 对应 `a1-F006…F022`），文件声明总数 18（M15 / L3） |
| R2 | r2-a2 | 0 | 0 | 0 | 4 | 4 | `r2-a2-F001…F004`（`F001` `carried_from: a2-F012`，唯一新增对象 3） |
| R2 | r2-a3 | 0 | 1 | 4 | 3 | 8 | `r2-a3-F001…F008` 新增；另 6 条 R1 residue 行（`a3-F004/005/007/008/010/011`）；文件 open carried 计 M8 / L5 |
| R3 | r3-a1 | 0 | 1 | 0 | 0 | 1 | `r3-a1-F001`（增量复检 1 包） |
| R4 | r4-a1 | 0 | 0 | 0 | 0 | 0 | 增量复检 0 新发现 |
| **合计** | 8 包 | **1** | **13** | **32** | **17** | **63 id / 62 唯一对象** | R2 去重 `r2-a2-F001↔a2-F012` 后唯一对象 62（C1 / H13 / M32 / L16） |

- **原始 C/H 的验证后分解**：R1 原始 C/H 12 = confirm 11（1 CRITICAL `a3-F001` + 10 HIGH：`a1-F001…F005`、`a2-F001…F004`、`a3-F002`）+ downgrade 1（`a1-F006` → MEDIUM）+ reject 0；R2 原始 H 1 = confirm 1（`r2-a3-F001`）；R3 原始 H 1 = confirm 1（`r3-a1-F001`）→ **经确认 C/H 共 13 条（1 CRITICAL + 12 HIGH），全部 fixed（已闭合 13）**。
- **验证波合计**：sent 14 / confirm 13 / downgrade 1 / reject 0（downgrade 率 1/14；reject 率 0/14）；R4 无新增 CRITICAL/HIGH → 无验证波。
- **前轮 C/H 四态口径**：仅统计「经确认 C/H」（validator `confirm` 保留 HIGH/CRITICAL；downgraded 不计入）。R2 行统计 R1 经确认 C/H 11 条在 R2 判定时全 fixed；R3 行统计 `r2-a3-F001` fixed；R4 行统计 `r3-a1-F001` fixed 且 `r2-a3-F001` still fixed。

## 2. 最终门判据读数（Final gate reading）

| 判据 | 读数 | 判定 |
|---|---|---|
| ① R4 新增经确认 CRITICAL/HIGH = 0 | R4 检测新增 C0 / H0 / M0 / L0（`r4-a1`：0 新发现）→ 无 C/H 可验证，经确认 C/H = **0**（R4 无验证波） | **通过** |
| ② 全部前轮经确认 C/H（R1 confirm 11 + R2 `r2-a3-F001` + R3 `r3-a1-F001` = 13 条）在后继轮判定为 fixed | R2 判 R1 11 条全 fixed；R3 判 `r2-a3-F001` fixed（R4 仍 fixed）；R4 判 `r3-a1-F001` fixed → 四态：**已闭合 13 · 部分 0 · 未闭合 0 · 具名延后 0** → unresolved/partially = **0** | **通过** |

**门判定：PASS**。

- 两条读数为真且互不替代（rerun-delta 纪律）：① **新检出干净的复跑**——R4 对 SC-002 两 loci + 一跳邻居的增量复检无新发现（0 条，且无 open CRITICAL/HIGH）；② **前轮账已清零**——13 条经确认 C/H 全部有闭合证据：R1 11 条经 repair-r1 `4adcd6221` 由 `r2-a1` / `r2-a2` / `r2-a3` 判 fixed；`r2-a3-F001` 经 repair-r2 `4bb76c5e1` 由 `r3-a1` 判 fixed（`r4-a1` still fixed）；`r3-a1-F001` 经 repair-r3 `a789286b3` 由 `r4-a1` 判 fixed。
- **宪法 CRITICAL 注记**：R1 发现并经独立验证 confirm 的 1 条宪法 CRITICAL（`a3-F001`，Principle XXI vs C-21/T017 裸 `--` 后未声明选项）已由 repair-r1 `4adcd6221` 修复并由 R2 判 fixed；R4 复核（SC-002 两 loci + 一跳邻居）无宪法冲突（Principle IV / XIV / XXI 维持），终态开放 CRITICAL = 0。
- **非经确认 C/H 的附注**：`a1-F006`（downgraded MEDIUM）仍开，carried as `r2-a1-F001`，转 implement 关注；`a3-F003` / `a2-F005` / `a3-F006` / `a3-F009` 等 14 条 M/L 经 repair-r1 顺带闭合（不计入门判据②）。
- **非门阻塞项**：终态开放 M/L = **35 条（23 MEDIUM / 12 LOW）**，见 §5；口径 §7「LOW/MEDIUM only → proceed with suggestions」，转 implement 关注。

## 3. 逐轮 × 包归并明细

### 3.1 主表：经确认 CRITICAL/HIGH（13 条，全部已闭合）+ downgrade 行（1 条）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Recommendation / Disposition |
|---|---|---|---|---|---|---|
| a1-F001 | inconsistency | `FR-011 / FR-014 engine degradation contract → plan contracts (engine-and-report) → tasks → engine source + guards` | HIGH `(validated: confirm)` | `requirements.md:263` (§FR-011), `:266` (§FR-014), `:268` (§FR-016), `:363` (§SC-002) | 引擎字面量禁令与 fail-closed 降级要求冲突：facts 条目缺失/不可读/不完整时须输出 `not_evaluated` 并附带声明封闭理由集成员，但 FR-011 未给理由 token 回退词表或扫描豁免，降级路径无一致可实现读法。 | **已闭合** — repair-r1 `4adcd6221`：FR-011/FR-014/SC-002 授予 `FALLBACK_STATE` / `FALLBACK_FACTS_REASONS` 两行词块为字面量禁令唯一降级豁免（绝不咨询于已评估路径），并同步 C-13/C-16/C-17、data-model I-12/E-2、plan PA4、tasks T009/T020/T021、research D-4、quickstart S-6；`r2-a1` 判 fixed |
| a1-F002 | inconsistency | `SC-006 / FR-018 disposition rule → plan contracts → fixtures expected.json dispositions → tests` | HIGH `(validated: confirm)` | `requirements.md:270` (§FR-018), `:225` (Edge Cases), `:367` (§SC-006) | `duplicate-element` 触发域两读法冲突：FR-018/SC-006 规定该 element 已被先前接受占用才拒；Edge Cases 规定同一运行两候选命名同一元素即拒（未限定先前已被接受）；先前被拒候选是否占用元素无裁定。 | **已闭合** — repair-r1 `4adcd6221`：统一为 accepted-only occupancy（仅先前接受占用；先前被拒候选不占用、不触发 `duplicate-element`），同步 Edge:225 / FR-018:270 / SC-006:367 / C-23 / E-9 / T023；`r2-a1` 判 fixed |
| a1-F003 | inconsistency | `FR-029 / SC-010 scope-containment gate → tasks → implement change-set` | HIGH `(validated: confirm)` | `requirements.md:290` (§FR-029), `:245` (§FR-002), `:274` (§FR-019), `:372` (§SC-011), `:368` (§SC-007) | FR-029 封闭「声明目标集」与其它条款强制要求的编辑冲突：缺生命周期载体（`.specify/features.md` 130 行与详情）、FR-019 强制重生成的 `.specify/instructions.md`，且 affected 既有守卫测试范围不明；「目标集之外即范围违规」会把合法编辑判违规。 | **已闭合** — repair-r1 `4adcd6221`：FR-029 目标集补齐 `.specify/instructions.md`、生命周期两载体、三个 affected 既有钉值测试、五守卫模块 + `tests/fixtures/mieb/`；C-46 同步加入 `.specify/instructions.md`；FR-019/SC-007/SC-010 对齐；`r2-a1` 判 fixed（残差 `r2-a1-F017` M 开放） |
| a1-F004 | feature-linkage | `SC-011 acceptance criterion → analyze / implement acceptance gate; features.md + feature detail carriers` | HIGH `(validated: confirm)` | `requirements.md:372` (§SC-011), `:245` (§FR-002), `.specify/features.md:140`, `.specify/features/130-mieb-bounded-overdelivery.md:6,95-96` | SC-011 把验收判据钉死为 Status `Draft`，而域内两注册载体现读 `Planned`（plan 已合法执行 `Draft → Planned`）；SC-011 字面判据当前已假。 | **已闭合** — repair-r1 `4adcd6221`：FR-002、SC-011、US8 场景改为状态机措辞（建立时 `Draft` → 当前 `Planned` → 实现完成 `Implemented`，值域与迁移归 acceptance-hardening § Feature Status）；`r2-a1` 判 fixed |
| a1-F005 | inconsistency | `FR-017 / SC-008 schema validation + SC-003 degraded reading → plan contracts → tests` | HIGH `(validated: confirm)` | `requirements.md:266` (§FR-014), `:269` (§FR-017), `:369` (§SC-008), `:265` (§FR-013) | 降级读数形态自相矛盾：FR-014 称降级读数「不携带判决与 degree」，FR-017 封闭 schema 却把 `verdict`、`degree` 列为固定字段且缺失即 incomplete-reading 拒绝渲染；null/省略形态未定义。 | **已闭合** — repair-r1 `4adcd6221`：定义降级读数七键全在位、`verdict`/`degree` 为 `null`、`grounding_evidence`/`candidates`/`disclosure.applied_deltas` 为空数组、`disclosure.no_over_delivery` 为 `null`；同步 C-16/C-26、data-model I-1、tasks T020/T030、quickstart S-6；`r2-a1` 判 fixed |
| a1-F006 | underspecification | `SC-008 acceptance criterion → report-face guards / plan contracts → tests` | **MEDIUM** `(validated: downgraded)` | `requirements.md:269` (§FR-017), `:369` (§SC-008), `:456` (Clarification) | 「出格读数拒绝渲染」路径在需求层无注入/接缝：SC-008 以「缺陷读数调用读数」为验收判据，但合规引擎不会产出出格读数；plan PA7 / tasks T010/T032 已以变异引擎副本提供构造法。 | **未闭合（residue MEDIUM）** — validator downgrade HIGH→MEDIUM；repair-r1 未修；carried as `r2-a1-F001`（deferred，转 implement 关注）；两边界逐字见 §4.2 |
| a2-F001 | decision-tension | `计划 → 任务 / 实现` | HIGH `(validated: confirm)` | `plan.md:103-112`（T-001；`decision` L105、`pole_a` L108、`pole_b` L109） | T-001 的两个极点约束被所选方案同时满足，张力不成立，违反 `decision-tension.md` 可采纳判据第 3 条。 | **已闭合** — repair-r1 `4adcd6221`：重述为真实互斥极点（`pole_b` = 历史读数落盘可独立打开，与 FR-015 零落盘互斥）；六字段与 SC-008 Source 映射保持；`r2-a2` 判 fixed（`validate-decision-tensions` 六标签全 pass） |
| a2-F002 | decision-tension | `计划 → 任务 / 实现` | HIGH `(validated: confirm)` | `plan.md:114-123`（T-002；`decision` L116、`pole_a` L119、`pole_b` L120） | T-002 的 `pole_b` 是支持所选方案的事实陈述，与 `pole_a` 同为所选方案所满足的约束；`decision` 同时满足两极，张力不成立。 | **已闭合** — repair-r1 `4adcd6221`：重述互斥极点（`pole_b` = 可轮换协议配置须归 facts 条目拥有并由引擎读取，与 FR-009 不可改写互斥）；`r2-a2` 判 fixed |
| a2-F003 | decision-tension | `计划 → 任务 / 实现` | HIGH `(validated: confirm)` | `plan.md:125-134`（T-003；`decision` L127、`pole_a` L130、`pole_b` L131） | T-003 的 `pole_b`（FR-029 只编辑声明目标集）在 `decision` 把 `scripts/bash/generate-instructions.sh` 声明为目标后也被满足；两极同时满足。 | **已闭合** — repair-r1 `4adcd6221`：重述共享编辑面约束（`pole_b` = 共享常量应经独立裁定、不随内容特性同趟改动，与 FR-019 同趟抬升互斥）；`r2-a2` 判 fixed |
| a2-F004 | inconsistency | `计划 → 任务 / 实现` | HIGH `(validated: confirm)` | `data-model.md:88,90-99,117,141`；`quickstart.md:70` | I-8 要求「每个 disposition 恰携 E-9 一个理由令牌」，但 E-9 只为拒绝定义理由（8 令牌全为拒绝谓词）；accepted 行无可用理由令牌，`reason` 与 rejected 行 `bound_index` 的值域未定义。 | **已闭合** — repair-r1 `4adcd6221`：闭合候选行值域（accepted `reason=null`、`bound_index=1…n` 接受序；rejected `reason∈E-9 令牌`、`bound_index=null`），同步 E-9/E-10/I-8、FR-017/018、SC-008、C-23/C-26、quickstart、tasks；`r2-a2` 判 fixed |
| a3-F001 | constitution-conflict + inconsistency | `engine CLI parser (scripts/python/mieb-assessment.py), tests/contract/test_mieb_engine.py CLI/exit legs, shared script_interface_cli.py usage, contract C-21 text` | **CRITICAL** `(validated: confirm)` | `contracts/engine-and-report.contract.md:12` (C-21); `tasks.md:319` (T017); `.specify/constitution.md:566-567` (Principle XXI, bullet 2) | C-21/T017 称「`--` 之后的 token 不是未知选项」，与宪法 XXI「未声明选项（含裸 `--` 之后）MUST 非零拒绝、绝不静默忽略、绝不进入主动作」在同一对象上互斥；宪法冲突自动 CRITICAL，只能改契约/任务、不得重释原则。 | **已闭合** — repair-r1 `4adcd6221`：C-21 改为未声明选项（含裸 `--` 之后的未声明 `-*` token）在任何动作前退出码 2 拒绝；声明按 `script-interface-definitions.md` §4 约定、不依赖共享 helper 的 `--` 终止扫描；同步 T017/T010、C-42、requirements Edge:234/FR-016/SC-003、plan Constitution Check XXI；`r2-a3` 判 fixed；R4 复核无冲突 |
| a3-F002 | inconsistency | `engine facts-entry validation (scripts/python/mieb-assessment.py), tests/contract/test_mieb_declarations.py + test_mieb_scenarios.py mutation legs, tests/fixtures/mieb/mutations/` | HIGH `(validated: confirm)` | `contracts/declarations-and-projections.contract.md:17` (C-16); `contracts/scenarios-and-guards.contract.md:12` (C-41); `tasks.md:394` (T039), `:156` (coverage row 116) | 共享对象 = `tests/fixtures/mieb/mutations/verdicts-two.yaml` 的期望 not-evaluated 理由：C-41/T039 要求两成员与四成员判决列表均 `facts-invalid`；C-16 将结构缺陷映到 `*-incomplete`、`facts-invalid` 只留给越域声明成员——两成员列表缺必需成员属结构缺陷读法，互斥。 | **已闭合** — repair-r1 `4adcd6221`：将「声明成员集合与封闭域不一致（缺失必需成员或含多余成员，如两成员/四成员判决列表）」纳入 `facts-invalid`，C-16 明确 `*-incomplete` 仅限结构缺陷；C-41/T039/T004/data-model/plan 对齐；`r2-a3` 判 fixed |
| r2-a3-F001 | inconsistency | `tests/contract/test_mieb_declarations.py mutation-drill leg (T009), test_mieb_scenarios.py drill leg (T039), C-17 entry-reading discipline (T021), spec evidence us7-mutations.txt` | HIGH `(validated: confirm)` | `contracts/declarations-and-projections.contract.md:18` (C-17), `:14` (C-13); `contracts/scenarios-and-guards.contract.md:12` (C-41); `tasks.md:391` (Phase 9 Independent Test), `:394` (T039) | 共享对象 = cap 变异演练的期望可观测结局：C-17 / `tasks.md:391` 要求改 cap 也「改变判决」，而修复后的 C-41/C-13 规定 cap 腿跨 accepted → `beyond-step-bound` 只改候选 disposition、判决不变；同一对象互斥期望。 | **已闭合** — repair-r2 `4bb76c5e1`：C-17 演练句与 Red-when 改为两腿（阈值腿跨 `bounded_max_at-1`→`bounded_max_at` 改判决 `small`→`bounded-max`；cap 腿改对应候选 disposition `accepted`→`beyond-step-bound` 而判决不变），同步 C-17 追溯行 `:31`、C-42 `:13`、T009 `:292`、Phase 9 IT `:391`、T039 `:394`；`r3-a1` 判 fixed（`r4-a1` still fixed；requirements SC-002 同族措辞另立 `r3-a1-F001`） |
| r3-a1-F001 | inconsistency | `SC-002 final-path acceptance criterion → plan.md:498 SC-002 Acceptance Coverage / tasks.md:292 (T009), :394 (T039) / tests/contract/test_mieb_declarations.py drill assertion / test-evidence/us7-mutations.txt` | HIGH `(validated: confirm)` | `requirements.md:363` (SC-002, **Path**: final), `:377` (SC-002 Source); `contracts/declarations-and-projections.contract.md:14` (C-13), `:18` (C-17); `contracts/scenarios-and-guards.contract.md:12` (C-41) | SC-002 仍无条件宣称「改动条目中一个值即改变判决」，SC-002 Source 仍写「改动条目一个值并观察判决变化」，与修复后 C-13/C-17/C-41 的两腿语义（cap 腿判决不变）互斥；为 repair-r2 已披露的 deferred locus。 | **已闭合** — repair-r3 `a789286b3`：SC-002 判据句与 Source 对齐两腿口径（阈值腿跨边界改变判决 `small`→`bounded-max`；cap 腿改变对应候选 disposition `accepted`→`beyond-step-bound` 而判决不变），旧无条件措辞 0 命中（grep rc=1）；一跳邻居 C-13/C-17/C-41/C-42、T009/Phase 9 IT/T039、plan/feature-ref/quickstart/data-model/research 一致；`r4-a1` 判 fixed |

> 验证后处理出口：downgrade 行 `a1-F006`（新严重级 MEDIUM `(validated: downgraded)`）已入本表并在 §4.2 逐字承载两边界；reject 行 = 0（§4.4 记「无」）。

### 3.2 R1 · a1（22 条：C 0 / H 6 / M 14 / L 2）

- **验证**：HIGH 6 sent → confirm 5（`a1-F001`…`a1-F005`）/ downgrade 1（`a1-F006` → MEDIUM `(validated: downgraded)`）/ reject 0。
- **C/H 处置**：`a1-F001`…`a1-F005` 已闭合（repair-r1 `4adcd6221`；`r2-a1` 判 fixed）；`a1-F006`（downgraded MEDIUM）未闭合 residue，carried as `r2-a1-F001`。
- **顺手闭合的 M/L（4 条，repair-r1）**：`a1-F008`（`bound_index` / accepted `reason` 值域随 a2-F004 闭合）、`a1-F009`（退出码 2 定义含出格读数拒绝/输入错误状态）、`a1-F010`（raise rule 指代与重钉集合固定为 Feature 113 raise rule + 三 affected 钉值测试）、`a1-F012`（`evaluation_states` 入 facts 条目所有权域）。
- **开放 M/L（终态 18 条 = 15 M / 3 L：R1 residue 13 + R2 新增 5）**：全量明细 `a1-findings.md` → `r2-a1-findings.md`。代表：`r2-a1-F001`（出格读数拒绝路径需求层无接缝，M，downgraded residue）、`r2-a1-F002`（八类拒绝理由无优先序，M）、`r2-a1-F003`（Runtime Stack 表 FR-005/008/009 覆盖缺口，M）、`r2-a1-F014`（字面量扫描面/豁免边界不可机械判定，M）、`r2-a1-F015`（降级理由令牌集需求层未闭合，M）、`r2-a1-F016`（候选评估顺序未定义，M）、`r2-a1-F017`（两个 instructions 守卫测试是否须编辑，M）、`r2-a1-F012`（Feature 详情 Future Evolution 过期建议，L）。
- **Checklist accountability (pass H)**：quality checklist 40 条 `- [ ] CHK###`（非 `[Gap]` 标签）；unchecked `[Gap]` 5 — CHK013 (CQ:38)、CHK017 (CQ:45)、CHK018 (CQ:49)、CHK020 (CQ:51)、CHK038 (CQ:84)；raised-as-finding 5 / unraised 0 / undispositioned 0 → `unchecked + unraised + undispositioned = 0`（residual blocking count 0）。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.3 R1 · a2（12 条：C 0 / H 4 / M 3 / L 5）

- **验证**：HIGH 4 sent → confirm 4（`a2-F001`…`a2-F004`）/ downgrade 0 / reject 0。
- **C/H 处置**：`a2-F001`…`a2-F004` 已闭合（repair-r1 `4adcd6221`；`r2-a2` 判 fixed）。
- **顺手闭合的 M/L（7 条，repair-r1）**：`a2-F005`（E-11 `no_over_delivery` 键在场 null，无「缺席」二义）、`a2-F006`（feature-ref 增条款覆盖说明：C-48 仅绑 SC，34+1=35）、`a2-F007`（I-10 degree 限定在 `evaluated` 状态）、`a2-F008`（PA6 锚点改 E-9/E-10）、`a2-F009`（PA1…PA12 → PA1…PA13）、`a2-F010`（D-10 F-5/F-6/F-7 命中，F-4 零命中）、`a2-F011`（Re-check 标签层级改候选行十键/已应用增量行七键）。
- **开放 M/L（终态 4 条 = 0 M / 4 L：R1 residue 1 [`a2-F012`→`r2-a2-F001`] + R2 新增对象 3）**：全量明细 `a2-findings.md` → `r2-a2-findings.md`。代表：`r2-a2-F001`（F-4 pattern 仅含 3/8 拒绝令牌，L）、`r2-a2-F002`（plan Summary 枚举漏 `evaluation_states`，L）、`r2-a2-F003`（degraded 夹具 slug 与 reason 令牌不一致，L）、`r2-a2-F004`（feature-ref SC→证据载体少于 plan 两类，L）。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.4 R1 · a3（11 条：C 1 / H 1 / M 7 / L 2）

- **验证**：CRITICAL 1 + HIGH 1 sent → confirm 2（`a3-F001` confirm CRITICAL；`a3-F002` confirm HIGH）/ downgrade 0 / reject 0。
- **C/H 处置**：`a3-F001`（CRITICAL 宪法冲突）已闭合（repair-r1 `4adcd6221`；`r2-a3` 判 fixed；R4 复核无冲突）；`a3-F002` 已闭合（repair-r1 `4adcd6221`；`r2-a3` 判 fixed）。
- **顺手闭合的 M/L（3 条，repair-r1）**：`a3-F003`（降级读数嵌套形态 + `grounding_evidence` 补齐）、`a3-F006`（四份契约 `**FR 覆盖**` 头补齐至正文 citation 并集）、`a3-F009`（C-41 cap 腿改期望结局两腿口径）。
- **开放 M/L（终态 6 条 = 4 M / 2 L，均为 R1 residue）**：`a3-F004`（`small_step.per_run_cap` 取值界未在条款单列，M）、`a3-F005`（候选 `class` 越出 `{correction, decision}` 无失败模式，M）、`a3-F007`（T010/T032/T039 临时目录纪律与 `.gitignore` 前置缺失，M）、`a3-F008`（新目录 directory-map 登记缺失，M）、`a3-F010`（T008/T016/T044 缺 `[blockedBy: T001]`，L）、`a3-F011`（`explicit_decisions` 成员 schema 未定义，L）。全量明细 `a3-findings.md` → `r2-a3-findings.md` → `r4-a1-findings.md`。
- **Rerun delta**：R1 首轮（无前轮）。

### 3.5 R2 · r2-a1（新增 5 条：C 0 / H 0 / M 4 / L 1；文件总 18 条 = 13 carried + 5 new；R1 闭合 fixed 9 + residue 13）

- **验证**：无新增 C/H → 不触发独立验证波。
- **R1 闭合**：fixed 9（`a1-F001`…`a1-F005` 确认 HIGH + `a1-F008`/`a1-F009`/`a1-F010`/`a1-F012` 顺带 M）；residue 13（MEDIUM 11：`a1-F006`→`r2-a1-F001` 及其余 10 条 M 映射 `r2-a1-F002…F011`；LOW 2：`r2-a1-F012`/`r2-a1-F013`），全部 deferred / carried over。
- **新增**（按 id 字典序）：`r2-a1-F014`（字面量禁令扫描面与豁免边界不可机械判定，M）、`r2-a1-F015`（降级理由令牌集在需求层未闭合，M）、`r2-a1-F016`（候选评估顺序未定义，M）、`r2-a1-F017`（两个 instructions 既有守卫测试不在 FR-029 目标集内，M）、`r2-a1-F018`（输入 `id` 与候选行键 `candidate` 映射未声明，L）。
- **终态开放（本包来源）**：CRITICAL 0 / HIGH 0 / MEDIUM 15 / LOW 3（R1 residue 13 + 新增 5）。

### 3.6 R2 · r2-a2（新增 4 条 id：C 0 / H 0 / M 0 / L 4，其中 `r2-a2-F001` = `a2-F012` carried_from；唯一新增对象 3；R1 闭合 fixed 11 + residue 1）

- **验证**：无新增 C/H → 不触发独立验证波。
- **R1 闭合**：fixed 11（`a2-F001`…`a2-F004` 确认 HIGH + `a2-F005`…`a2-F011` 顺带 M/L 7 条）；residue 1（`a2-F012` → `r2-a2-F001` LOW deferred）。
- **新增 / residue（按 id 字典序）**：`r2-a2-F001`（LOW，`carried_from: a2-F012` — F-4 pattern 仅含 3/8 拒绝令牌）、`r2-a2-F002`（plan Summary 枚举漏 `evaluation_states`，L）、`r2-a2-F003`（degraded 夹具 slug 与 reason 令牌漂移，L）、`r2-a2-F004`（feature-ref SC→证据载体缺两类验证载体，L）。
- **终态开放（本包来源）**：CRITICAL 0 / HIGH 0 / MEDIUM 0 / LOW 4（均 deferred）。

### 3.7 R2 · r2-a3（新增 8 条：C 0 / H 1 / M 4 / L 3；R1 闭合 fixed 5 + residue 6；文件 open carried 计 C0/H1/M8/L5）

- **验证**：新增 HIGH 1（`r2-a3-F001`）sent → confirm 1 / downgrade 0 / reject 0。
- **R1 闭合**：fixed 5（`a3-F001` CRITICAL、`a3-F002` HIGH、`a3-F003` M、`a3-F006` M、`a3-F009` M）；residue 6（MEDIUM 4：`a3-F004`/`a3-F005`/`a3-F007`/`a3-F008`；LOW 2：`a3-F010`/`a3-F011`），全部 deferred。
- **新增**（按 id 字典序）：`r2-a3-F001`（HIGH — cap 变异演练期望 C-17/tasks:391 vs C-41/C-13 矛盾；经 confirm，repair-r2 `4bb76c5e1` 修复）、`r2-a3-F002`（12 个任务行 `承载 FR` 与 green-claimed 条款 FR 并集漂移，M）、`r2-a3-F003`（T001 未捕获 `sync-mirrors.py --check` 基线，T016/T044/GATE-2 引用悬空，M）、`r2-a3-F004`（GATE-4 仅检查 final 路径 SC-001…SC-007 状态行，SC-008…SC-011 无门检查，M）、`r2-a3-F005`（C-16 与 C-22 对越域 projection item `state` 降级理由归属冲突，M）、`r2-a3-F006`（`tasks.md:14` 称每相位有 Checkpoint 而 Phase 1/2/11 无，L）、`r2-a3-F007`（C-21/C-28 未定义非选项位置参数处理，L）、`r2-a3-F008`（Plan-Derived Coverage 行 10 的 owning `T001` 属多余，L）。
- **终态开放（本包来源）**：CRITICAL 0 / HIGH 0 / MEDIUM 8 / LOW 5（新增中 7 条开放 + a3 residue 6 条）。

### 3.8 R3 · r3-a1（新增 1 条：C 0 / H 1 / M 0 / L 0；R2 闭合 `r2-a3-F001` fixed；其余 35 条 M/L carried deferred）

- **验证**：新增 HIGH 1（`r3-a1-F001`）sent → confirm 1 / downgrade 0 / reject 0。
- **R2 闭合**：`r2-a3-F001` fixed（repair-r2 `4bb76c5e1`；两腿口径与 C-13/C-17/C-41/C-42、T009/Phase 9 IT/T039 一致）。
- **新增**：`r3-a1-F001`（HIGH — `requirements.md:363` SC-002 与 `:377` Source 仍无条件「改一个值即改变判决」，与 C-13/C-17/C-41 两腿语义矛盾；repair-r2 notes 已披露为 deferred locus）。
- **增量复检记录**：触碰域 `contracts/` + `tasks.md` + `constitution.md` 修复 loci + 一跳邻居；a1/a2 域具名哈希复用（sha256 与 R2 申报值一致，不重检）；结构复算 35 条款 / 35 追溯 / 35 `[green:]` / 29 FR / 51 任务 / 11 相位一致。
- **终态开放（本包来源）**：无新增 M/L；继承 35 条 M/L（23 M / 12 L）。

### 3.9 R4 · r4-a1（新增 0 条：C 0 / H 0 / M 0 / L 0；carried：`r3-a1-F001` fixed、`r2-a3-F001` still fixed；全部开放 M/L deferred）

- **验证**：无新增 C/H → 不触发独立验证波。
- **carried 闭合**：`r3-a1-F001` fixed（repair-r3 `a789286b3`）；`r2-a3-F001` still fixed（契约/tasks 哈希与 R3 一致，两腿口径在位）。
- **carried 开放**：`r2-a3-F002`…`F008`、`a3-F004`/`F005`/`F007`/`F008`/`F010`/`F011`、`r2-a1-F001`…`F018`、`r2-a2-F001`…`F004` — 均 deferred（终态 35 条 = 23 M / 12 L）。
- **增量复检记录**：范围 = SC-002 两 loci（`requirements.md:363` 判据句 + `:377` Source）+ 一跳邻居（契约 C-13/C-17/C-41/C-42、tasks T009/Phase 9 IT/T039、plan/feature-ref/quickstart/data-model/research）；其余域具名复用（16 个文件 sha256 复核一致）；旧无条件措辞 `grep` 0 命中；结构计数与 R3 一致（35 条款 / 29 FR / 11 SC / 51 任务 / 11 相位）。

## 4. 验证附注（Verification notes）

### 4.1 独立验证波统计

| 轮次 | sent | confirm | downgrade | reject | verdict 文件 | downgrade 率 | reject 率 |
|---|---|---|---|---|---|---|---|
| R1 | 12 | 11（1 CRITICAL `a3-F001` + 10 HIGH） | 1（`a1-F006` → MEDIUM） | 0 | 12 份（`a1-F001…F006`、`a2-F001…F004`、`a3-F001…F002`） | 1/12 | 0/12 |
| R2 | 1 | 1（`r2-a3-F001` HIGH） | 0 | 0 | 1 份（`r2-a3-F001`） | 0/1 | 0/1 |
| R3 | 1 | 1（`r3-a1-F001` HIGH） | 0 | 0 | 1 份（`r3-a1-F001`） | 0/1 | 0/1 |
| R4 | 0 | 0 | 0 | 0 | 无（无新增 C/H，不触发验证波） | — | — |
| **合计** | **14** | **13** | **1** | **0** | 14 份 `wp/130-mieb-bounded-overdelivery-analyze-*.verdict.json` | 1/14 | 0/14 |

- 全部验证均为独立 fresh-context read-only validators；验证波覆盖全部原始 CRITICAL/HIGH（本线原始 C/H = 14 条：1 CRITICAL + 13 HIGH；14 份 verdict 一一对应）；MEDIUM/LOW 按 §5.5 免验证。
- **verdict 形态**：14 份 verdict 顶层均为 `verdict=pass`；`a1-F005` 含 2 个 check（`a1-F005-c1`、`a1-F005-c2`）均为 `confirm` / `HIGH`，其余 13 份各 1 个 check；每份 verdict 的每个 check 均带完整的 `evidence_supported` 与 `evidence_not_supported` 两边界字段（全部 15 个 check 均为单行完整字符串）。
- **verifier 完成读数**：14 个 verifier status 文件均 `exit=0 sentinel=1`（`verify-a1-f001…f006`、`verify-a2-f001…f004`、`verify-a3-f001…f002`、`verify-r2-a3-f001`、`verify-r3-a1-f001`）；driver log 未记本线验证器重试/失败。
- **downgrade 观测**：1/14 降级（`a1-F006`，HIGH → MEDIUM）。→ remediation advice：对「验收腿不可构造」类 HIGH 抬级前先核对下游 plan/tasks/contracts 是否已提供构造途径（本例 plan PA7 / T010 / T032 的变异引擎副本已给出可构造方法），并把宣称限定在被引需求文本范围内，勿外推为下游完全无解。
- **reject 观测**：0 条 → 无 Unvalidated Findings 附录条目（§4.4）。
- **验证波与 findings 对照**：R1 12 条 C/H（a1 6 + a2 4 + a3 2）→ 12 verdict；R2 1 条 H（`r2-a3-F001`）→ 1 verdict；R3 1 条 H（`r3-a1-F001`）→ 1 verdict；无缺失、无多余。

### 4.2 downgrade 行：`a1-F006` — HIGH → MEDIUM `(validated: downgraded)`

- **verdict 文件**：`wp/130-mieb-bounded-overdelivery-analyze-a1-a1-F006.verdict.json` · 顶层 `verdict=pass` · check `a1-F006-verify` · `result=downgrade` · `severity_after=MEDIUM`
- **原 finding**：`### a1-F006 — HIGH — underspecification`（`a1-findings.md`）· propagation_surface: `SC-008 acceptance criterion → report-face guards / plan contracts → tests`
- **处置**：未闭合（residue MEDIUM）——`r2-a1` carried as `r2-a1-F001`（deferred）；转 implement 关注（§5）。

#### `a1-F006` — HIGH → MEDIUM `(validated: downgraded)` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a1-a1-F006.verdict.json

- **check `a1-F006-verify`** · result=`downgrade` · severity_after=`MEDIUM` · evidence_ref: REQ:269 (requirements.md:269, FR-017); REQ:369 (requirements.md:369, SC-008); REQ:456 (requirements.md:456, Clarification); supporting REQ:166, REQ:268 (FR-016), REQ:383 (SC-008 Source); mitigation plan.md:48 (PA7), tasks.md:293 (T010), tasks.md:364 (T030), tasks.md:366 (T032), contracts/engine-and-report.contract.md:17 (C-26), contracts/scenarios-and-guards.contract.md:13 (C-42)

  **evidence_supported**（逐字）:

  > REQ:269 (FR-017) 写明报告面即引擎自身的只读输出路径（缺省人类可读面、--json 机器面），渲染前按该封闭 schema 校验读数；读数离开封闭 schema 是 incomplete-reading 缺陷：报告面 MUST 拒绝渲染、在 stderr 点名违规字段、以输入错误状态退出、绝不强行规整进 schema。REQ:456 (Clarification) 固定 scripts/python/mieb-assessment.py 单脚本即评估引擎兼只读报告面，渲染前按封闭 schema 校验（键集、键序与判决/degree 配对一致性），违规在 stderr 点名字段并以退出码 2 退出；三输入为 user projection、agent projection、candidates。REQ:268 (FR-016) 的已声明 CLI 选项面封闭（--user-projection / --agent-projection / --candidates / --json / --repo / -h / --help / --version），未声明选项以非零退出被拒且不进入主动作——需求未定义任何向报告面输入读数、注入缺陷读数或暴露待校验读数的选项/接缝。REQ:369 (SC-008) 与 REQ:383 (SC-008 Source) 确以『缺陷读数调用读数』/『缺陷读数调用输出』为验收判据；REQ:166 (US5 场景 3) 亦以『一条携带封闭 schema 之外字段的读数』为 Given 而未说明其产生途径。结合 FR-014（畸形输入降级为合法的 not_evaluated 读数）与 FR-013（判决/degree 配对不变量），合规引擎经合法输入不会产出出格读数。故『需求层未定义出格读数的构造/注入途径、SC-008 该验收腿在需求层不可达/不可观测』有据。

  **evidence_not_supported**（逐字）:

  > claim 的绝对结论『该验收腿无法构造』超出被引证据：同树下游已给出可构造方法——plan.md:48 (PA7)『出格读数由变异副本验证：…守卫在临时目录以变异引擎副本（注入额外键）观测该路径，绝不 import 引擎』；tasks.md:293 (T010) 与 tasks.md:366 (T032) 要求 out-of-schema reading refusal 腿经临时目录中的变异引擎副本执行；contracts/engine-and-report.contract.md:17 (C-26) 钉住拒绝渲染行为、contracts/scenarios-and-guards.contract.md:13 (C-42) 将『出格读数拒绝』列入 test_mieb_engine.py 守卫 roster。因此该验收腿在 plan/tasks 层可构造，缺口仅剩需求层未指定接缝，且 SC-008 标 **Path**: supporting——不构成 HIGH（untestable acceptance criterion），建议降为 MEDIUM。验证者无法观察（本阶段亦不存在）：最终守卫实现能否稳健地在引擎源码副本上注入额外键（引擎与 tests/fixtures/mieb 尚未落盘，实测 absent，EP-009）。

### 4.3 Confirmed C/H validator evidence boundaries（逐字，按口径 §5.5）

按 `references/validation-and-report.md` §5.5「Every validated row carries the validator's `evidence_supported` / `evidence_not_supported` boundary verbatim」：以下 13 条确认 C/H（含 1 条 CRITICAL）的边界逐字取自对应 verdict 文件的 `checks[]`（`a1-F005` 含 2 个 check，均逐字承载）。

#### `a1-F001` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a1-a1-F001.verdict.json

- **check `a1-F001-reread`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/130-mieb-bounded-overdelivery/requirements.md#L263 (§FR-011),#L266 (§FR-014),#L268 (§FR-016),#L363 (§SC-002); .specify/specs/130-mieb-bounded-overdelivery/plan.md#L45 (PA4); .specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md#C-15,C-16,C-17

  **evidence_supported**（逐字）:

  > 被引四条需求行逐字核对无误且共同支持 claim：(1) REQ:263 (§FR-011) 规定 facts 条目是封闭 reading/rejection/not-evaluated 理由集的单一 owner，引擎 MUST 不含这些成员 token 集的字面量副本，唯一被点名的协议常量只有命名唯一 degree 算法的度量标识 [[STR-007]] 与 FR-009 固定句（不含 not-evaluated 理由 token 或 not_evaluated 状态 token）；(2) REQ:266 (§FR-014) 规定 facts 条目缺失/不可读/结构不完整时引擎 MUST 报告 [[STR-005]]（not_evaluated）并伴随『声明封闭 not-evaluated 理由集中的一个理由』；(3) REQ:268 (§FR-016) 规定不可解析或结构缺失的输入按 FR-014 以对应的 `*-unreadable` / `*-incomplete` 理由降级；(4) REQ:363 (§SC-002) 明确『源码不含判决/状态/类/disposition/理由 token 集或上限值的字面量副本』。facts 条目缺失/不可读时引擎无法从条目读取其归属的 not-evaluated 理由集，却仍须发射该集合的一个成员 token，而 requirements.md 全文检索（扫描/豁免/回退词/fallback）无任何降级理由回退词表或引擎源码扫描范围豁免条款；因此被禁的字面量副本与必须发射的降级理由在同一对象（引擎源码）上互相冲突，claim 成立。plan 侧仅以 PA4（plan.md:45）与 C-17 自创两行 `FALLBACK_STATE` / `FALLBACK_FACTS_REASONS` 作为『唯一豁免』收口（tasks.md T009/T021 继承），该豁免并非 FR-011 所授予——反而佐证 requirements 层缺口跨到 plan 仍不一致。严重级 HIGH 符合 analyze 判据『conflicting requirement』，且 propagation_surface 非 none（plan → tasks → 引擎源码与守卫），不触发 MEDIUM 上限。

  **evidence_not_supported**（逐字）:

  > claim 括号中『扫描范围（注释/help/docstring）豁免』点名的具体豁免机制在 requirements 中从未被讨论——requirements 对 SC-002 的引擎源码扫描未规定任何扫描范围，应读作『扫描范围未指定』而非『明示不豁免注释/help/docstring』；claim 未提及 plan 已记录 PA4/C-17（两行 fallback 词汇块作为唯一豁免）给出 plan 层的可实施读法，故『该降级路径无一致可实现的读法』仅对被引 requirements 文本成立（且该 plan 豁免越出 FR-011 点名的两处协议常量，跨产物仍是未获规格授权的补丁），不等于下游完全无既定处理；验证者只读 requirements/plan/contracts/tasks，实现物 scripts/python/mieb-assessment.py、shared/declarations/facts/mieb-activation.yaml 尚未存在，无法观察真实引擎源码是否或如何触犯该禁令；未读取其他 findings 文件。

#### `a1-F002` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a1-a1-F002.verdict.json

- **check `verify-a1-F002`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/130-mieb-bounded-overdelivery/requirements.md:225,270,367 (full-file grep sweep for duplicate/重复/占用/唯一)

  **evidence_supported**（逐字）:

  > REQ:270（FR-018）将 duplicate-element 定义为「该 element 已被先前的接受占用」，并写明每个已接受增量在运行内对指令元素唯一、重复以 duplicate-element 拒绝；REQ:367（SC-006）将「重复已接受元素」列入以声明理由被拒的候选；REQ:225（Edge Cases）写「同一运行两个候选命名同一指令元素：重复被拒绝（duplicate-element），绝不静默合并；每个已应用增量对元素唯一」，未限定先前候选已被接受。对 requirements.md 全文 grep（duplicate|重复|占用|唯一）无其他裁定行（225/270/367 之外仅 115/160/189/420/455，均不涉及先前被拒候选的占用语义），也无候选评估顺序规则；故被引文本确实构成 FR-018/SC-006 的「先前接受占用」条件与 Edge Cases 无限定「两候选同名即拒」的两种读法，且先前被拒候选是否占用 element 无裁定。REQ:143 要求越权场景为每个拒绝类播种候选，SC-006 为 Path: final，该触发域分歧直接影响 plan 契约、夹具 expected.json 的 disposition 与测试预期。

  **evidence_not_supported**（逐字）:

  > 被引证据仅覆盖 requirements.md 文本：claim 的 propagation_surface 所及 plan contracts、fixtures expected.json 与 tests 的实际内容及是否分歧未在证据中，也未经本次只读校验核实（读域仅被引 evidence 文件），属推断而非已观察事实。REQ:367（SC-006）只是把「重复已接受元素」列为被拒类别，字面并未写「才拒」，排他性条件仅由 REQ:270 的括注承载；REQ:225 也可被善意解读为默认先前候选已获接受，故这是真实的两读法/欠裁定张力，而非已证实的字面直接矛盾。

#### `a1-F003` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a1-a1-F003.verdict.json

- **check `verify-a1-F003`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: REQ:290 (§FR-029), REQ:245 (§FR-002), REQ:274 (§FR-019), REQ:372 (§SC-011), REQ:368 (§SC-007); plan.md:195 (§Expected Artifact Set .specify/instructions.md), plan.md:297-301 (pinned-test 与 lifecycle-target 成员); tasks.md:161-162,379-382,411-413 (T035/T036/T045/T047); sync-mirrors.py:124-125; generate-instructions.sh:65,131,441-472; checklist 行 7/94

  **evidence_supported**（逐字）:

  > REQ:290（FR-029）原文枚举封闭声明目标集：owner 文档 `shared/definitions/mieb-definitions.md`、facts 条目 `shared/declarations/facts/mieb-activation.yaml`、`scripts/python/` 下的引擎、其 `tests/` 下的测试与夹具、`templates/instructions-template.md`、`scripts/bash/generate-instructions.sh`（仅预算常数钉值）、`scripts/python/sync-mirrors.py` 生成的 `.specify/` 镜像、本 spec 目录的文档与证据；并写明『feature diff 的变更文件集 MUST 不含声明目标集之外的路径』『声明集之外必须改动的路径是上报的范围缺陷，绝不是静默扩围』。该枚举确实不含 `.specify/features.md`、`.specify/features/130-mieb-bounded-overdelivery.md` 与 `.specify/instructions.md`。REQ:245（FR-002）要求两载体建立且 Status 为 Draft（值域与迁移归 acceptance-hardening § Feature Status）；REQ:372（SC-011）要求两载体在位、Spec Path 指向本规格；plan.md Expected Artifact Set 将 `.specify/features.md` 与 `.specify/features/130-mieb-bounded-overdelivery.md` 列为 lifecycle-target modify，tasks.md T047 要求实现阶段更新两载体（实现事实与 implement-closure 状态读数），故实现阶段对两载体的编辑为必需且不在 FR-029 枚举内。REQ:274（FR-019）要求经既有 instructions 流（`scripts/bash/generate-instructions.sh`）重生成『实况 `.specify/instructions.md` 与各工具兼容文件』并同趟更新既有 instructions 守卫钉值；REQ:368（SC-007）要求 ambient 节抵达实况与兼容副本且守卫绿。实测 `scripts/bash/generate-instructions.sh:65` 的 TARGET_FILE 为 `.specify/instructions.md`（git 跟踪），`scripts/python/sync-mirrors.py:124-125` 仅配对 `scripts/bash/generate-instructions.sh` 的 bash-version-guard 投影、不生成 `.specify/instructions.md`，故 `.specify/instructions.md` 不属于 FR-029 枚举的『sync-mirrors 生成的 `.specify/` 镜像』，却是 feature diff 中必被修改的路径（plan.md Expected Artifact Set 列为 `.specify/instructions.md` | feature-delivery | modify）。三个既有钉值测试（test_fast_fail_discipline.py:785-786 TPL_EXPECTED=43/LIVE_EXPECTED=44；test_pinning_distribution.py:194-195,534-535；test_decision_governance_contracts.py:634 TOTAL_CAP_BYTES=43008）按 Fact Impact Sweep（plan.md:297-299、tasks.md:163-167、checklist 行 7/94 记 affected 3 pinned-test 文件）必须在实现阶段重钉，而 FR-029『其 `tests/` 下的测试与夹具』未界定是否涵盖被修改的既有测试，存在歧义。旁证：contracts/scenarios-and-guards.contract.md C-46 将声明目标集改写为 plan EAS 成员并显式列入 lifecycle 载体与 3 个 affected pinned-test 文件，表明下游已察觉 FR-029 原文枚举不足，但 requirements.md FR-029 原文仍未修订，且 C-46 自身枚举亦未点名 `.specify/instructions.md`。

  **evidence_not_supported**（逐字）:

  > ①『各工具兼容文件』不构成额外变更路径：实测 AGENTS.md、CLAUDE.md、QODER.md、HERMES.md、.github/copilot-instructions.md、.qoder/rules/instructions.md 均为指向 `.specify/instructions.md` 的符号链接（generate-instructions.sh:441-472 以 ln -sf 建立），重生成 live 文件后不产生独立 diff 条目，冲突的实际路径仅为 `.specify/instructions.md`。②『既有 instructions 守卫测试（被要求更新钉值）』的指名不精确：FR-019 点名的两个守卫中，tests/contract/test_instructions_size_budget.py 从生成器动态解析 INSTRUCTIONS_BUDGET_BYTES（_BUDGET_RE，无字面量钉值），test_instructions_section_propagation.py 仅做模板-实况节标题存在性与机制断言（无节数钉值）；真正需字面量重钉的是 Fact Impact Sweep 的三个既有测试文件。③时点归因：FR-002 的『两载体在本阶段建立且 Status 为 Draft』与 SC-011 的 Draft 判据字面属 requirements 阶段义务（当前两载体已为 Planned，SC-011 字面冲突另属 a1-F004），实现阶段编辑两载体的义务来自 Feature Status 状态机与 plan EAS/T047 而非 FR-002 建立条款。④验证者无法观察下游范围闭合门是否会实际按 FR-029 字面判违规；contract C-46 与 plan EAS 已把 lifecycle 载体、3 个 pinned-test 与 `.specify/instructions.md` 纳入声明目标集/制品集，对实现阶段构成部分缓解，但那是对 requirements 的下游重新解释，未消除 FR-029 原文与 FR-019/生命周期义务的文本冲突。

#### `a1-F004` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a1-a1-F004.verdict.json

- **check `a1-F004-c1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/130-mieb-bounded-overdelivery/requirements.md:245,372; .specify/features.md:7,140; .specify/features/130-mieb-bounded-overdelivery.md:6,95,96; .specify/specs/130-mieb-bounded-overdelivery/checklists/requirements-quality-2026-12-18.md:5,83; .specify/specs/130-mieb-bounded-overdelivery/tasks.md:161-162; templates/feature-details-template.md:74-110 (esp. 83); .specify/shared/workflow/feature-integration.md:33-36; .specify/shared/workflow/acceptance-hardening.md:35-58

  **evidence_supported**（逐字）:

  > 逐条核实：requirements.md:372（SC-011）字面要求『Status 为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status）』与『`**Total Features**` 与数据行计数一致（本阶段 124 = 123 + 1）』，并以 `**Path**: supporting` 结束；requirements.md:245（FR-002）写『两载体在本阶段建立且 Status 为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本规格不另立状态表）』。现状载体现读 `Planned`：.specify/features.md:7 为 `**Total Features**: 124`（实测 `grep -c '^| [0-9]'` = 124 数据行），第 140 行 130 条的 Status 列解析为 `Planned`；.specify/features/130-mieb-bounded-overdelivery.md:6 为 `**Status**: Planned`；同文件 :95 plan 行记录 `Draft → Planned`、:96 tasks 行记录『状态保持 Planned』；checklists/requirements-quality-2026-12-18.md:5 亦记『status: **Planned**』，其 :83（CHK037）独立提出同一冲突问题（SC-011 的 `Status 为 Draft` 在 plan 的 `Planned` 迁移后是否与状态机冲突）。迁移合法性经状态机确认：templates/feature-details-template.md:83 规定 `Draft → Planned` 归 `/speckit.plan`，feature-integration.md:34-35 规定 `/speckit.plan` 执行 `Draft → Planned`、`/speckit.tasks` 维持 `Planned`，tasks.md:161-162 亦写『status stays `Planned` at tasks stage』。故 SC-011 字面判据『Status 为 `Draft`』对两载体当前读数确已为假，且与其自身/FR-002 声明的状态机 owner 指针及 FR-002 的『不另立状态表』相矛盾；finding 的 claim 与所引位置逐条吻合，行号与引文属实，判据需按阶段/状态机措辞的诊断成立；HIGH 严重级未见夸大。

  **evidence_not_supported**（逐字）:

  > claim 的 propagation_surface 把该缺陷指向『analyze / implement acceptance gate』，但被引证据不足以证明其会阻断任何门禁：SC-011 自身标注 `**Path**: supporting`（requirements.md:372），而模板 :103-110 与 acceptance-hardening § Feature Status 规定 `Planned → Implemented` 四条件只要求 `final`-path 判据 `pass`，`supporting` 判据非 `pass` 不能拒绝迁移；被引工件内也没有任何 verification.md 或实际验收门运行读数显示已发生门禁失败（implement 阶段尚未发生，当前处于 analyze 阶段）。此外，cited artifacts 只证明字面判据现假与文本矛盾，未量化下游验收影响；『判据需按阶段/状态机措辞』是修复建议而非证据证明的唯一必选措辞；FR-002 指向 acceptance-hardening § Feature Status 作为值域与迁移 owner 是其原文事实，但完整迁移表物理载于 templates/feature-details-template.md § Canonical Status State Machine（声明载体）这一分工未被 finding 讨论，验证者亦未对被引范围外的其他 SC-011 子句（其他 Feature 行与 129 及更早 spec 目录未改写等）做全量 diff 复验。

#### `a1-F005` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a1-a1-F005.verdict.json

- **check `a1-F005-c1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: REQ:265 (FR-013), REQ:266 (FR-014), REQ:269 (FR-017), REQ:369 (SC-008)

  **evidence_supported**（逐字）:

  > requirements.md:266 (FR-014) 原文『降级读数不携带判决与 degree』，并把 [[STR-005]]/`not_evaluated` 定义为状态而非第四个判决；:269 (FR-017) 原文规定报告面人类可读输出与机器可读面 MUST 携带同一封闭字段集（含 `evaluation_state`、`verdict`、`degree`、`reason`、`grounding_evidence`、`candidates`、`disclosure`），且『读数字段集离开封闭 schema（缺失、多余或次序不符）是 incomplete-reading 缺陷：报告面 MUST 拒绝渲染、在 stderr 点名违规字段、以输入错误状态退出』；:265 (FR-013) 原文『有判决无 degree 或有 degree 无判决是 incomplete-reading 缺陷（按 FR-017 拒绝）』；:369 (SC-008) 原文复述人类面/机器面/披露携带同一封闭字段集、封闭 schema 之外读数被拒绝渲染。对同一对象（降级读数/报告面封闭字段集）两条要求互斥：省略 `verdict`/`degree` 键即触发 FR-017 的 schema 缺失拒绝，携带两键又与 FR-014『不携带判决与 degree』冲突。

  **evidence_not_supported**（逐字）:

  > 被引行未规定降级读数中 `verdict`/`degree` 的合法表示（无 null 或省略形态的规范定义）；验证者仅做文本校验，未观察到运行时引擎或测试行为（实现尚未存在）；claim 未主张具体修法（应取 null 还是独立降级 schema），被引证据也不足以在两种修法间裁定。

- **check `a1-F005-c2`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: REQ:269, REQ:443, REQ:228

  **evidence_supported**（逐字）:

  > requirements.md 全文检索显示：`null` 仅在 :269 用于 `no_over_delivery`（『为固定句或 null』），其余无降级读数 `verdict`/`degree` 取 null 的规定；:443 澄清复述『读数不带判决与 degree』；:228 边缘案例规定『读数携带封闭 schema 之外字段』为 incomplete-reading 缺陷（报告面拒绝渲染、以输入错误状态退出），未设降级读数豁免。『null/省略形态未定义』这一子claim得到支持。

  **evidence_not_supported**（逐字）:

  > 检索范围仅限 requirements.md（被引证据所属文件）；plan/data-model/contracts 中的下游形态不在被引证据内，验证者不对其作规范裁定。

#### `a2-F001` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a2-a2-F001.verdict.json

- **check `a2-F001-c1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/130-mieb-bounded-overdelivery/plan.md:103-112 (decision L105, pole_a L108, pole_b L109, expected_sacrifice L111, antithesis L106); .specify/shared/guidelines/decision-tension.md:61-70 (criterion 3 at L66-67); .specify/specs/130-mieb-bounded-overdelivery/requirements.md:267 (FR-015), :269 (FR-017), :284 (FR-026); shared/guidelines/decision-tension.md byte-identical to .specify mirror (cmp OK)

  **evidence_supported**（逐字）:

  > plan.md:105 decision = 同一引擎一次求值、机器面/人读面/披露块均从同一份内存读数派生、不持久化任何读数；plan.md:108 pole_a 仅引 FR-015（恰一个确定性只读引擎、不写任何存储/缓存/历史/日志/索引/渲染产物、不联网，requirements.md:267 原文一致）；plan.md:109 pole_b 仅引 FR-017 的「人读与机器两形态同一封闭字段集且重复调用字节相同」与 FR-026 的「场景可观察读数+披露」（requirements.md:269、284 原文一致），且 FR-017 原文（requirements.md:269）明写「任何调用不得持久化任何东西」，不要求任何持久化。所选 decision 同时满足 pole_a 与 pole_b，两极之间不存在互斥点；真正被牺牲的「历史读数无法被独立打开」只写在 expected_sacrifice（plan.md:111），未出现在 pole_b。decision-tension.md:66-67 判据 3 明写「被选方案不同时满足两极——能同时满足时该张力不成立，MUST 改写为双赢解或降级为普通取舍，MUST NOT 保留为记录」，故 T-001 违反可采纳判据第 3 条，claim 成立，HIGH 未见夸大。

  **evidence_not_supported**（逐字）:

  > 精确认知（均不推翻 claim）：(1) claim 措辞「与 L108-109 文本」若按 decision-tension.md 读取指向的是消费者表（L108-110），极点文本实际在 plan.md:108-109；(2)「真正的取舍只出现在 expected_sacrifice L111」略强——antithesis（plan.md:106）的「事后离线检查历史读数」更优条件也承载同一拉力，但确不在 pole_b（L109）；(3) claim 将 pole_a 概括为「只要求只读、零落盘、不联网」，FR-015 另含确定性逐字节一致输出与退出码条款，均不与 pole_b 冲突、不影响结论；(4) 验证者无法从被引证据判定 T-001 是否属承重决策四类触发及应采用「改写为双赢解」还是「降级为普通取舍」的修复形态，也无法观察任务/实现阶段的实际传播后果；严重级分级表不在本次只读证据域内，未独立复核 HIGH 在分级表中的档位。

#### `a2-F002` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a2-a2-F002.verdict.json

- **check `a2-F002-C1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/130-mieb-bounded-overdelivery/plan.md:114-123; .specify/shared/guidelines/decision-tension.md:61-70

  **evidence_supported**（逐字）:

  > plan.md:114-123 的 T-002 原文支持 claim 全部要点：decision（L116）把原句定为协议常量（owner 文档证据门章节声明 + 引擎唯一散文常量 + 契约测试把 requirements Shared Strings / owner 文本 / 引擎常量三方逐字钉住），并明言『它不作为事实条目的值域』；pole_a（L119）只用 FR-009 约束原句 MUST NOT 被改写、把不可变原句放进可改声明会违背不可改写意图；pole_b（L120）只陈述 FR-011 的值域枚举与 SC-002 引擎字面量扫描范围（判决/状态/类别/类/disposition/理由与 cap 值），并以『原句不在这些域里，条目不是它的声明处』收尾，是支持所选方案的事实陈述而非与 pole_a 互斥的约束；被放弃的可改配置轮换一侧只出现在 antithesis（L117）与 expected_sacrifice（L122）。decision-tension.md:66-67 判据 3 明定『两个极点约束均非空，且被选方案不同时满足两极——能同时满足时该张力不成立，MUST 改写为双赢解或降级为普通取舍，MUST NOT 保留为记录』；此处 decision 同时满足 pole_a（原句不改写、三方钉住）与 pole_b（原句不作为事实条目值域），两极无互斥，故 T-002 按判据 3 不成立、不可采纳为记录。

  **evidence_not_supported**（逐字）:

  > 被引位置只支持 T-002 自身不满足可采纳判据第 3 条：不涉及 T-001/T-003 等其余张力记录或整份 plan 的可采纳性；不裁定正确修复形态（判据 3 只给出『改写为双赢解或降级为普通取舍』二选一，证据不指定哪一种）；无法从被引证据观察 propagation_surface『计划 → 任务 / 实现』所指下游 tasks/实现是否已实际继承该缺陷；未验证 discriminating_evidence 的可执行性、expected_sacrifice 的测量来源映射与修订触发等其他判据项。

#### `a2-F003` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a2-a2-F003.verdict.json

- **check `a2-F003-c1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/130-mieb-bounded-overdelivery/plan.md:125-134,159,195,200,317; .specify/specs/130-mieb-bounded-overdelivery/feature-ref.md:19,40; .specify/specs/130-mieb-bounded-overdelivery/requirements.md:274,290; shared/guidelines/decision-tension.md:61-70

  **evidence_supported**（逐字）:

  > plan.md:125-134 逐字载有 T-003：decision（L127）自述 `scripts/bash/generate-instructions.sh` 的 `INSTRUCTIONS_BUDGET_BYTES`「是本特性声明的编辑目标」并在同一改动中抬高该常量并追加 raise record；pole_a（L130）引 FR-019 要求新节落地 MUST 同趟以钉形式更新既有指令守卫钉（含生成器尺寸预算常量）；pole_b（L131）引 FR-029 要求实现阶段只编辑声明目标集、集外必须变化的路径属上报的范围缺陷。plan.md:159/195/200/317 与 feature-ref.md:19/40 确实把 `scripts/bash/generate-instructions.sh` 列入源码编辑清单、Expected Artifact Set（feature-delivery / modify，仅预算常量钉值 + raise record）与镜像映射；requirements.md:290（FR-029）本身已把 `scripts/bash/generate-instructions.sh`（仅预算常数钉值）写入声明目标集，requirements.md:274（FR-019）亦明定同趟更新该预算常量为钉值并留 Raise record。shared/guidelines/decision-tension.md:66-67（判据 3）规定：被选方案能同时满足两极时该张力不成立，MUST 改写为双赢解或降级为普通取舍，MUST NOT 保留为记录。据此，同一 decision 既满足 pole_a（同趟抬升常量 + raise record）又满足 pole_b（编辑落在已声明目标集内），两极同时满足，判据 3 不满足，T-003 被作为张力记录保留违反 MUST；finding 的 claim 与所引证据一致，行号逐条核实无误，HIGH 严重级未见夸大。

  **evidence_not_supported**（逐字）:

  > finding 措辞「在 decision 把该路径声明为本特性编辑目标后被同时满足」把目标集纳入归因于 decision 文本，略有偏差：requirements.md:290（FR-029）在需求阶段已把 `scripts/bash/generate-instructions.sh`（仅预算常数钉值）列入声明目标集（这进一步证伪 antithesis 的「集外路径」前提，与结论方向一致而非相反）。证据也不能确定修复形态（改写为双赢解、降级为普通取舍还是删除记录）以及是否另有成立的张力；实现阶段是否实际遵循声明目标集与 raise rule 在 analyze 阶段不可观察，也不在被引证据范围内。

#### `a2-F004` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a2-a2-F004.verdict.json

- **check `a2-F004-check-1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/130-mieb-bounded-overdelivery/data-model.md:28,88,90-99,110-112,117,139,141; .specify/specs/130-mieb-bounded-overdelivery/quickstart.md:70

  **evidence_supported**（逐字）:

  > data-model.md:141 的 I-8 字面要求「每个 disposition 恰携 E-9 一个理由令牌」；E-9（:86-101）标题为「Disposition 与拒绝理由」，:88 明言「拒绝恰携一个理由」，:90-99 的 8 个理由令牌全为拒绝谓词（decision-not-eligible、outside-delta-set、not-in-user-scope、reverses-explicit-decision、duplicate-element、no-grounding-evidence、beyond-category-allowance、beyond-step-bound），:28 亦将其封闭为 rejection_reasons；accepted 行没有任何可用的 E-9 理由令牌。:117 候选行「封闭十键」无条件包含 reason 与 bound_index。E-9/E-10 均未定义 accepted 行的 reason 值（:110 的 reason 是读数级 reading_reasons/not_evaluated_reasons，非候选行字段）；rejected 行的 bound_index 取值同样未定义（I-6 :139 仅定义已接受的 bound_index 按接受顺序为 1…n）。quickstart.md:70 对 accepted 候选行只给 disposition: accepted 与 bound_index: 1，未给 reason 值；全文 grep 未发现任何 accepted 理由令牌或 rejected 行 bound_index 的定义。

  **evidence_not_supported**（逐字）:

  > 「引擎 schema 与契约测试对 accepted 行无从判定该键的值域」是对尚未存在的实现/测试工件（implement 阶段交付）的推断，现阶段不可直接观察，可观察的仅是设计记录 data-model.md 未定义该值域；severity=HIGH 属裁定性判断，证据确立的是设计记录中的字面矛盾与值域缺口，而非运行时失败。另 evidence 所标 L90-99 实为表头（L90-91）+ 八行令牌（L92-99），不改变结论。

#### `a3-F001` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a3-a3-F001.verdict.json

- **check `a3-F001-check-1`** · result=`confirm` · severity_after=`CRITICAL` · evidence_ref: .specify/constitution.md:566-567,581-590; .specify/specs/130-mieb-bounded-overdelivery/contracts/engine-and-report.contract.md:12; .specify/specs/130-mieb-bounded-overdelivery/tasks.md:319; shared/definitions/script-interface-definitions.md:146; scripts/python/script_interface_cli.py:78-79; .specify/skills/internal/analyze-artifacts/SKILL.md:65-71,205; .specify/skills/internal/analyze-artifacts/references/validation-and-report.md:26-29

  **evidence_supported**（逐字）:

  > 三处被引位置逐字命中且行号正确：① .specify/constitution.md:566-567（Principle XXI bullet 2）原文为 'An undeclared option MUST be rejected with a non-zero exit and a recognizable error, never silently ignored and never allowed to reach the main action, including after a bare `--`.'，且 :581-590 明言 standalone points 是 'the non-delegable core'，owner 文档只提供 full definition 且 MUST be referenced, not restated；② contracts/engine-and-report.contract.md:12（C-21）载有 '未声明选项 MUST 在任何动作前以非零（退出码 2）被拒、绝不进入主动作，`--` 之后的 token 不是未知选项（依 shared/definitions/script-interface-definitions.md 与 scripts/python/script_interface_cli.py 的 owner 定义）'；③ tasks.md:319（T017）载有 'undeclared options rejected exit 2 before any action, tokens after a bare `--` are not unknown options'。C-21 与 T017 对同一对象（裸 `--` 之后的未声明选项 token）给出与宪法 MUST 句互斥的判据：宪法要求无论是否在裸 `--` 之后仍必须拒绝且不得进入主动作，C-21/T017 则声明该位置 token 不是未知选项、不适用未知选项拒绝规则。C-21 所引 owner 文档 shared/definitions/script-interface-definitions.md:146 确有 '`--` 之后的参数按脚本声明的约定处理,不被视为未知选项'，scripts/python/script_interface_cli.py:78-79 亦有 'The only token that ends option scanning (C-9: a token after it is NOT an unknown option). SEPARATOR = "--"'，证明 C-21/T017 确实引入了该 owner 规则、并非误引。git log -L 显示宪法该句与 owner 该句同出自 commit f7e3b9a92（feat(089): land the script-interface contract on the current trunk），不存在新旧版本调和路径。analyze-artifacts SKILL.md:65-71 Constitution Authority 明言 constitution conflict 自动 CRITICAL 且靠调整 spec/plan/tasks 解决、绝不稀释或重释原则；SKILL.md:205 与 validation-and-report.md:26-29 明言宪法违例永不 downgrade。requirements.md:268 的 FR-016 本身未含 `--` 豁免，该豁免仅由 C-21/T017 从 owner 定义引入。故 claim 的证据与 CRITICAL 判定均成立。

  **evidence_not_supported**（逐字）:

  > ① propagation_surface 所列 scripts/python/mieb-assessment.py 与 tests/contract/test_mieb_engine.py 在核验时点均不存在（属 implement 阶段交付物），传播面当前只有 C-21/T017 文本可观察，运行时 CLI 行为不可观察；② 'Both clauses govern the same object' 的严格适用范围存在文本张力：宪法 XXI 开头将 MUST 条文限定于 'Every functional, non-read-only script'，bullet 4 将 read-only script 置于 REQUIRED set 之外，而 C-20/C-27 明言本引擎是只读脚本，宪法该 MUST 是否直接约束本引擎不能仅由被引文本判定（但 C-21/T017 文本与宪法非可委托核心句的字面互斥属实，且 Constitution Authority 禁止以重释原则化解）；③ 'Constitution conflict automatically CRITICAL / 永不重释' 来自 analyze 技能治理规则，不是被引工件自身内容；④ 原 finding 自注 owner 两文件 'not read — cross-domain pointer only'，验证者已实际读取并确认其 `--` 规则与宪法冲突，此为补强而非否证；无 downgrade 依据（validation-and-report.md:26-29 constitution carve-out）。

#### `a3-F002` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-a3-a3-F002.verdict.json

- **check `a3-F002-check-1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md:17 (C-16); .specify/specs/130-mieb-bounded-overdelivery/contracts/scenarios-and-guards.contract.md:12 (C-41); .specify/specs/130-mieb-bounded-overdelivery/tasks.md:394 (T039); .specify/specs/130-mieb-bounded-overdelivery/tasks.md:278 (T004); .specify/specs/130-mieb-bounded-overdelivery/tasks.md:156 (coverage row 116); .specify/specs/130-mieb-bounded-overdelivery/plan.md:295-296; .specify/specs/130-mieb-bounded-overdelivery/requirements.md:263 (FR-011); .specify/specs/130-mieb-bounded-overdelivery/data-model.md:22-23,145 (I-12)

  **evidence_supported**（逐字）:

  > 被引证据全部复算一致：C-41（contracts/scenarios-and-guards.contract.md:12）原文『tests/fixtures/mieb/mutations/ 的两份候选条目副本（两成员与四成员判决列表）MUST 降级 `facts-invalid` 而非被接受』；T039（tasks.md:394）与 T004（tasks.md:278）重复两份变异夹具降级 `facts-invalid`；plan.md:295-296 把 verdicts-two.yaml 钉为『两成员判决域 → facts-invalid』、verdicts-four.yaml 钉为『四成员判决域 → facts-invalid』；tasks.md:156 第 116 行确为 verdicts-two.yaml。C-16（contracts/declarations-and-projections.contract.md:17）逐字映射『结构缺陷报 `*-incomplete`，越域声明成员报 `facts-invalid`』，其事由枚举为条目声明未知成员、非整数或越界阈值/上限；FR-011（requirements.md:263）、C-13（contracts/declarations-and-projections.contract.md:14）、FR-005（requirements.md:251）与 data-model.md:22-23 把 facts-invalid 系于越域阈值/上限、未知度量标识、非整数或越域/未声明成员；data-model.md:145（I-12）把未知/缺失声明成员配对到 `facts-invalid`/`facts-incomplete`。故仅含已知判决令牌、缺一个必需成员的两成员判决列表在 C-16 下归结构缺陷/结构不完整 → `facts-incomplete`，而 C-41/T039/T004/plan 对同一共享对象（verdicts-two.yaml 的期望 not-evaluated 理由）钉 `facts-invalid`：跨条款矛盾成立，HIGH 与 F 类（跨条款矛盾、点名共享对象）相符，不降级。

  **evidence_not_supported**（逐字）:

  > 夹具 tests/fixtures/mieb/mutations/、引擎 scripts/python/mieb-assessment.py 与守卫 tests/contract/test_mieb_declarations.py / test_mieb_scenarios.py 在当前 analyze 树均不存在（test -e 全部 absent），propagation_surface 是前瞻落点；verdicts-two.yaml 具体含哪两个判决令牌未被任何被引原文逐字写明，『仅含已知令牌、缺一必需成员』是对『两成员判决列表』的解读。C-16 原文并未字面写出 non-integer / out-of-range threshold-cap（该触发见于 FR-011/FR-005/C-13/data-model.md:22-23），claim 将其并入 C-16 属压缩表述。FR-011 的『未声明域成员』存在另一读法（可读作未被声明的域成员→缺失成员→facts-invalid），若采该读法冲突转为 FR-011 与 C-16 的术语冲突，仍需裁定；data-model I-12 的斜杠配对亦未明确裁定两成员情形；两成员副本是否保留三键 category_allowance 及跨域校验是否将其判为越域成员，无条款规定，验证者无法观测实现路径。

#### `r2-a3-F001` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-r2-a3-r2-a3-F001.verdict.json

- **check `r2-a3-F001-check-1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md:18 (C-17); .specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md:14 (C-13); .specify/specs/130-mieb-bounded-overdelivery/contracts/scenarios-and-guards.contract.md:12 (C-41); .specify/specs/130-mieb-bounded-overdelivery/tasks.md:391 (Phase 9 Independent Test); .specify/specs/130-mieb-bounded-overdelivery/tasks.md:394 (T039); .specify/specs/130-mieb-bounded-overdelivery/tasks.md:292 (T009); .specify/specs/130-mieb-bounded-overdelivery/tasks.md:323 (T021); .specify/specs/130-mieb-bounded-overdelivery/requirements.md:363,377 (SC-002 同族措辞); commit 4adcd6221 diff

  **evidence_supported**（逐字）:

  > 被引原文逐条复算一致。C-17（contracts/declarations-and-projections.contract.md:18）逐字：『变异演练 MUST 证明：在条目临时副本中改一个值（阈值或 cap）即改变判决且引擎源码字节不变』，其 Red when 含『变异演练未改变判决或需要改引擎』。C-13（同文件:14）逐字：『判决由 degree 经条目的整型阈值 `bounded_max_at`（MUST ≥ 2）导出：degree 0 → `off`；1 … `bounded_max_at - 1` → `small`；`degree >= bounded_max_at` → `bounded-max`』且『在评估成立的 `evaluated` 状态下仅是 agent 投影的函数』——判决是 degree 与 `bounded_max_at` 的函数，cap 不参与。C-41（contracts/scenarios-and-guards.contract.md:12）逐字：『cap 腿跨过已接受 → `beyond-step-bound` 边界（对应候选 disposition 由 `accepted` 变为 `beyond-step-bound`，判决不变）』。tasks.md:391 逐字：『跑 facts 变异演练确认判决改变且引擎源码字节不变』。在 spec 目录下 grep -rn '改变判决' contracts tasks.md 恰只命中 declarations-and-projections.contract.md:18 与 tasks.md:391 两处；grep -rn '判决不变' contracts tasks.md 只命中 scenarios-and-guards.contract.md:12。propagation_surface 行号全部在位：tasks.md:292（T009『mutation drill helper』）、tasks.md:394（T039，措辞已为 observe the expected outcome change 并标注 threshold『verdict change』与 cap『disposition change』）、tasks.md:323（T021 入口读取纪律）、tasks.md:394 点名 us7-mutations.txt 捕获。git show 4adcd6221 核实：回环1 修复把 C-41 由『观察判决改变』改为『观察期望结局改变…判决不变』、把 T039 由 observe the verdict change 改为 observe the expected outcome change 并补注两腿差异，而 C-17 的变异演练句在修复前后逐字节未变、tasks.md:391 未动——与『修了 C-41/T039 两处、遗留兄弟点位』的叙述一致。矛盾成立：同一共享对象（cap 变异演练的期望可观测结局）上，C-17 把 cap 列为可改值之一并要求『即改变判决』，其 Red when『变异演练未改变判决』在合规的 cap 腿（C-41 规定判决不变）上会被字面触发；C-41 规范钉死 cap 腿判决不变，C-13 从定义上排除 cap 对判决的影响——两方对同一对象施加互斥期望，属跨条款矛盾，与 F 类（跨条款矛盾、点名共享对象）相符，HIGH 不降级。

  **evidence_not_supported**（逐字）:

  > 1) 对『Repair-r1 fixed the C-41/T039 loci of a3-F009』中 a3-F009 的内容/编号指认未独立验证——按派发读域约束不得读取其他 finding 文件，仅以 git show 4adcd6221 复核了仓库侧事实（C-41/T039 被改、C-17/tasks.md:391 未改）。2) 『the contradiction is localized』仅在对给定作用域（contracts tasks）内成立；同一『改一个值即改变判决』措辞还出现在 requirements.md:363（SC-002『改动条目中一个值即改变判决且无需改引擎源码』）与 requirements.md:377（SC-002 Source『改动条目一个值并观察判决变化』），是该矛盾的同族未列点位。3) 传播面中的 tests/fixtures/mieb、scripts/python/mieb-assessment.py、tests/contract/test_mieb_declarations.py、tests/contract/test_mieb_scenarios.py、shared/declarations/facts/mieb-activation.yaml 与 test-evidence/us7-mutations.txt 在当前 analyze 树 test -e 全部 ABSENT，属前瞻落点，非可观察实现事实。4) C-17 的『（阈值或 cap）即改变判决』存在宽泛读法（把判决当作结局/读数的口语用法），但 C-41 已明确区分『期望结局改变』与『判决不变』、C-13 又精确定义判决为 degree+阈值函数，文本内无消解机制；作者本意是否只保证 threshold 腿改变判决，验证者无法从工件观察，需由 analyze/编辑层裁定。

#### `r3-a1-F001` — verdict `pass` · 130-mieb-bounded-overdelivery-analyze-r3-a1-r3-a1-F001.verdict.json

- **check `r3-a1-F001-reread`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/130-mieb-bounded-overdelivery/requirements.md#L363 (§SC-002, Path: final),#L377 (§SC-002 Source); .specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md#L14 (C-13),#L18 (C-17),#L31 (C-17 traceability); .specify/specs/130-mieb-bounded-overdelivery/contracts/scenarios-and-guards.contract.md#L12 (C-41),#L13 (C-42),#L26 (C-41 traceability); .specify/specs/130-mieb-bounded-overdelivery/test-evidence/repair-r2-notes.md#L60; .specify/specs/130-mieb-bounded-overdelivery/plan.md#L121,#L498; .specify/specs/130-mieb-bounded-overdelivery/tasks.md#L292,#L391,#L394

  **evidence_supported**（逐字）:

  > 被引工件逐字核对全部与 claim 一致，且共同支持跨层矛盾：(1) requirements.md:363（SC-002, Path: final）逐字含「改动条目中一个值即改变判决且无需改引擎源码（变异演练；判据：条目结构断言 + 引擎源码扫描 + 变异前后读数；证据指针：守卫输出与 `test-evidence/`）」——无「阈值」限定词；requirements.md:377（SC-002 Source）逐字为「facts 条目读取；引擎源码 token 字面量扫描；改动条目一个值并观察判决变化的变异演练（命令行与输出捕获）。」——同样不区分阈值/cap 腿。(2) contracts/declarations-and-projections.contract.md:14（C-13）把判决定义为仅由 degree 经条目整型阈值 `bounded_max_at` 导出（degree 0 → off；1…bounded_max_at-1 → small；>= → bounded-max），cap 不参与判决；:18（C-17）把变异演练钉为两腿「阈值腿跨过 `bounded_max_at-1` → `bounded_max_at` 边界改变判决（`small` → `bounded-max`），cap 腿跨过已接受 → `beyond-step-bound` 边界改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变（见 C-13、C-41）」，其追溯行 :31 与 C-42（scenarios-and-guards.contract.md:13）同口径。(3) scenarios-and-guards.contract.md:12（C-41）逐字含「cap 腿跨过已接受 → `beyond-step-bound` 边界（对应候选 disposition 由 `accepted` 变为 `beyond-step-bound`，判决不变）」，且其追溯行 :26 将 C-41 钉到 SC-002，即该 cap 腿属于 SC-002 的符合性演练；按 SC-002/SC-002 Source 字面（改条目一个值 / 观察判决变化，无限定词），cap 腿改值却不改判决的直接冲突成立。(4) plan.md:121 使用已限定同族措辞「改事实条目中的一处判定值（如阈值）…观察判决随之改变」，反证限定读法存在而 SC-002 未采用之。(5) test-evidence/repair-r2-notes.md:60 由 repair-r2 自行披露该残留：「`requirements.md:363/377` SC-002 同族措辞（「改动条目中一个值即改变判决」「改动条目一个值并观察判决变化」）未区分阈值/cap 腿 — 不在本轮写面（requirements.md 不可写表面…），deferred；契约层已由 C-17/C-41/C-13 明确两腿期望，建议后续 requirements 修订时对齐阈值腿表述」。(6) 传播面核对：plan.md:498 SC-002 Acceptance Coverage、tasks.md:292（T009 两腿 mutation drill helper）、tasks.md:391（Phase 9 Independent Test 两腿）、tasks.md:394（T039 两腿）均实存且为两腿口径；`git log` 显示 requirements.md 自 clarify 提交 0614fb8bb 后未再修改，契约在 repair-r2 提交 4bb76c5e1 被统一，印证需求侧该句为未同步残留。(7) 严重级同族平价：同一措辞在 C-17 曾经 r2-a3-F001 判为 confirm/HIGH 并修复，SC-002 为 final 路径验收判据且被 C-41/C-17/C-42 追溯引用，HIGH 与先例一致。

  **evidence_not_supported**（逐字）:

  > (1) 运行时/实现层后果不可观察：implementation 尚未执行（T008/T009/T039 均为未勾选），`tests/contract/test_mieb_declarations.py` 与 `test-evidence/us7-mutations.txt` 在树上不存在——finding 将其列为传播面属前瞻，非当前实存证据。(2) claim 中「不存在与 C-41/C-13 一致的已限定读法」含解释性判断：若把「改动条目中一个值即改变判决」读作存在性/充分条件（存在某个单值改动可使判决变化，如阈值），可辩称与 C-41 不矛盾；但该弱读法仍无法消除 SC-002 Source 对演练的无差别描述（「改动条目一个值并观察判决变化」）与 C-41 两腿演练（含判决不变的 cap 腿、且追溯至 SC-002）之间的字面张力，故不足以 reject。(3) HIGH 严重级属分析裁决而非可测量事实：finding 证据支持「final 路径验收判据与契约对同一共享对象互斥」，但未度量实际实现偏差；鉴于与 r2-a3-F001 同类措辞先例（判 HIGH）及 final 路径传播面，不构成降级至 MEDIUM 的依据。

### 4.4 Unvalidated Findings（附录）

- **无 reject 行**：14 份 verdict 中 reject = 0；本线无被驳回 finding，无附录条目。

## 5. 开放 M/L 清单（Open MEDIUM/LOW — 转入 implement 关注）

终态开放 M/L = **35 条（23 MEDIUM / 12 LOW）**；按来源轮次 × 包逐条计数如下（`r2-a1` / `r2-a2` / `r2-a3` 的最终 ID 形态；重复项按唯一对象计一次；明细全文见各 findings 文件，本表不复制正文）。

| 来源轮次 · 包 | 终态开放 M | 终态开放 L | 小计 | 代表性 id / 一句话 | 全量明细指针 |
|---|---|---|---|---|---|
| R1 residue · a1（→ `r2-a1-F001…F013`） | 11 | 2 | 13 | `r2-a1-F001`（出格读数拒绝路径需求层无接缝，M，downgraded residue）；`r2-a1-F002`（八类拒绝理由无优先序，M）；`r2-a1-F003`（RS 表 FR-005/008/009 覆盖缺口，M）；`r2-a1-F012`（Future Evolution 过期建议，L） | `a1-findings.md` → `r2-a1-findings.md` |
| R1 residue · a2（→ `r2-a2-F001`） | 0 | 1 | 1 | `r2-a2-F001`（F-4 pattern 仅含 3/8 拒绝令牌，L = `a2-F012`） | `a2-findings.md` → `r2-a2-findings.md` |
| R1 residue · a3 | 4 | 2 | 6 | `a3-F004`（`per_run_cap` 界未单列，M）；`a3-F005`（候选 `class` 越域无失败模式，M）；`a3-F007`（临时目录纪律/`.gitignore` 前置缺失，M）；`a3-F008`（directory-map 登记缺失，M）；`a3-F010`（缺 `[blockedBy: T001]`，L）；`a3-F011`（`explicit_decisions` 成员 schema，L） | `a3-findings.md` → `r2-a3-findings.md` → `r4-a1-findings.md` |
| R2 new · r2-a1（`r2-a1-F014…F018`） | 4 | 1 | 5 | `r2-a1-F014`（字面量扫描面/豁免边界不可机械判定，M）；`r2-a1-F015`（降级理由令牌集需求层未闭合，M）；`r2-a1-F016`（候选评估顺序未定义，M）；`r2-a1-F017`（两个 instructions 守卫测试是否须编辑，M）；`r2-a1-F018`（`candidate↔id` 映射未声明，L） | `r2-a1-findings.md` |
| R2 new · r2-a2（`r2-a2-F002…F004`） | 0 | 3 | 3 | `r2-a2-F002`（plan Summary 枚举漏 `evaluation_states`，L）；`r2-a2-F003`（degraded slug vs reason 令牌漂移，L）；`r2-a2-F004`（feature-ref SC→证据载体少于 plan 两类，L） | `r2-a2-findings.md` |
| R2 new · r2-a3（`r2-a3-F002…F008`） | 4 | 3 | 7 | `r2-a3-F002`（12 行承载 FR 漂移，M）；`r2-a3-F003`（T001 未捕获 `sync-mirrors` 基线，M）；`r2-a3-F004`（GATE-4 仅检查 final 路径 SC 状态行，M）；`r2-a3-F005`（C-16/C-22 越域 `item.state` 归属冲突，M）；`r2-a3-F006`（Phase 1/2/11 无 Checkpoint，L）；`r2-a3-F007`（非选项位置参数未定义，L）；`r2-a3-F008`（coverage row 10 owner 多余 `T001`，L） | `r2-a3-findings.md` |
| **合计** | **23** | **12** | **35** | 全量明细见 8 份 findings 文件（`test-evidence/analyze/*-findings.md`） | — |

- **开放 id 全量索引**：
  - **M（23）**：`r2-a1-F001`, `r2-a1-F002`, `r2-a1-F003`, `r2-a1-F004`, `r2-a1-F005`, `r2-a1-F006`, `r2-a1-F007`, `r2-a1-F008`, `r2-a1-F009`, `r2-a1-F010`, `r2-a1-F011`, `r2-a1-F014`, `r2-a1-F015`, `r2-a1-F016`, `r2-a1-F017`, `r2-a3-F002`, `r2-a3-F003`, `r2-a3-F004`, `r2-a3-F005`, `a3-F004`, `a3-F005`, `a3-F007`, `a3-F008`。
  - **L（12）**：`r2-a1-F012`, `r2-a1-F013`, `r2-a1-F018`, `r2-a2-F001`, `r2-a2-F002`, `r2-a2-F003`, `r2-a2-F004`, `r2-a3-F006`, `r2-a3-F007`, `r2-a3-F008`, `a3-F010`, `a3-F011`。
- **residue 行 disposition 汇总**：全部 35 条开放 M/L **disposition = `deferred`（具名延后）**——R4 carried dispositions 逐条 `deferred`；R3 carried 逐条 `deferred`；R2 各包 residue 行（`r2-a2` 显式 `disposition: deferred`，`r2-a1` / `r2-a3` 记 STILL-OPEN residue）；repair-r1/r2/r3 notes 的 Deferred 清单逐条列名。**deferred 计数 = 35**（23 M / 12 L）。
- **修复 round 曾顺手关闭的 M/L（具名）**：repair-r1 `4adcd6221` §2 关闭 14 条（**10 M + 4 L**）：`a1-F008`, `a1-F009`, `a1-F010`, `a1-F012`（M）；`a2-F005`, `a2-F006`, `a2-F007`（M）；`a3-F003`, `a3-F006`, `a3-F009`（M）；`a2-F008`, `a2-F009`, `a2-F010`, `a2-F011`（L）。repair-r2 `4bb76c5e1` 与 repair-r3 `a789286b3` 未顺手关闭任何 M/L（均定点修复单条确认 HIGH）。
- **口径说明**：R1 原始 M/L = 24 M / 9 L；repair-r1 顺带关闭 14（10 M + 4 L）→ R1 residue = 14 M + 5 L + downgraded `a1-F006`（M）= 15 M / 5 L = 20。R2 唯一新增对象 M/L = 8 M / 7 L = 15（17 个新 id 去重 `r2-a2-F001↔a2-F012` 与 1 条 H）。20 + 15 = 35 = 23 M / 12 L。
- 代表项均为 implement 前建议顺手闭合的 MEDIUM/LOW；口径 §7：LOW/MEDIUM only → proceed with suggestions。

## 6. Coverage Summary

| 核对项 | 读数（可由输入复算） | 结论 |
|---|---|---|
| 需求制品 | `requirements.md`：**29 FR**（FR-001…FR-029）/ **11 SC**（SC-001…SC-011；7 final + 4 supporting）/ 8 US / 16 Edge Cases / 16 A / 12 RS / 10 EP（verified 9 / unverified 1 EP-002）/ 17 Q / 7 STR；0 占位符；`validate-requirements.py` status ok 0 error / 0 warning（461 lines / 40 definition rows / 7 shared strings） | 结构完整；RS 表 FR 覆盖缺口 FR-005/008/009 记 `r2-a1-F003`（M deferred） |
| 契约 | 4 份 / **35 条款**：owner C-01…C-08（8）· declarations C-10…C-17（8）· engine C-20…C-29（10）· scenarios C-40…C-48（9）；35 追溯行与 clause 尾部 `(FR…, SC…)` 标注 0 mismatch；FR union = 29/29；SC union = SC-001…SC-010（SC-011 仅 requirements，既有 cross-domain 注记）；4 份 `**FR 覆盖**` 头 = 各自 inline FR 并集（repair-r1 补齐，r2-a3/r3-a1/r4-a1 复核 0 drift） | 闭合（C-48 仅绑 SC-009/SC-005） |
| 条款覆盖核算 | `account-clause-coverage.py`：status ok；claimed clauses **35**；FR universe 29 / claimed 29 / uncovered 0；`uncovered beyond baseline: 0`；1 warning `[clause-unparsable] 103` 为 corpus-wide 既有（非本特性）；`clause-uncovered` pass (785 baseline-internal)；`fr-uncovered` pass (0)；`coverage-baseline-delta` pass (0) | 闭合 |
| 任务 | `tasks.md`：**51 任务行** T001…T051（51 open）/ **11 相位** / 13 `[P]` / 39 `[blockedBy:]`（全部解析、无前向引用/环）/ **35 `[green: contracts/…#C-NN]` 认领**（唯一 35，每条款恰一次；唯一其他 `[green:]` 为 Format 示例 `tasks.md:173`）/ 125 coverage 行（122 expected-artifact + 3 affected-pinned-test）/ Tests Mode ON；task `承载` FR union 29/29（无承载 = T002、T051）；`validate-tasks.py` PASS 0/0 | 覆盖闭合；漂移记 M/L（`r2-a3-F002` 12 行 attrib drift、`r2-a3-F008` row 10、`a3-F010` blockedBy、`r2-a3-F006` checkpoint） |
| 检查清单问责（pass H） | quality checklist 40 items `CHK001`…`CHK040`（40 未勾，非 `[Gap]` 标签，advisory）；两 checklist 文件 `[Gap]` 标签 = 0；R1 unchecked `[Gap]` = 5（CHK013/017/018/020/038）全部 raised-as-finding（5/5）→ `unchecked [Gap] 0 + unraised 0 + undispositioned 0 = 0`；`checklists/requirements.md` 19/19 `[x]`（0 `[ ]`） | 欠账 0 |
| Repair gates（见 §13） | 3 轮 repair 门全绿：`validate-requirements` 0/0 ×3；`validate-tasks` PASS 0/0 ×3；`pre-analyze-check` ×3 pass ×3 轮；`decomposition-check` proceed ×3；`validate-checklist` ok（R1/R3）；`validate-decision-tensions` ok（R1/R3）；`account-clause-coverage` ok（FR 29/29 / clauses 35）；`sync-mirrors --check` rc 0 ×3 | 通过 |
| Zero-finding floor | 全轮非零 finding（63 id / 62 唯一对象）；R4 为增量复检（SC-002 loci + one-hop；其余域哈希复用），非全量首检，不适用 zero-finding floor 采样；R4 记录复用域 sha256（requirements 之外全部一致）与 one-hop 逐项核对 | 不适用 |

## 7. Feature Linkage Summary

| 核对项 | 读数 | 结论 |
|---|---|---|
| 注册表 `.specify/features.md` | `**Total Features**` = **124** = 124 唯一数据行；130 row at `:140`，Status `Planned`；Feature Details / Spec Path 指向详情与 requirements；表头与数据行同趟编辑 | 链接在；状态值域与迁移 `Draft → Planned → Implemented` 已由 repair-r1（`a1-F004`）改为状态机措辞 |
| 详情 `.specify/features/130-mieb-bounded-overdelivery.md` | Status `Planned`；`Related Feature` 12 个候选行的 Status 与 clarify 复扫行（REQ:40、:453）一致；绑定维持 130 不改绑 | 链接在 |
| `feature-ref.md` | FR→条款 29 行（FR-001…FR-029）；SC→证据 11 行（SC-001…SC-011）；FR→条款表 34 个 distinct 条款 + 新增条款覆盖说明 C-48（仅绑 SC-009/SC-005，无 FR 绑定）= 35；5 个声明交付根；overlap 44 关系已裁定（same-path 32 + nested-path 12） | 域内映射闭合；SC→证据载体少于 plan 两类记 `r2-a2-F004`（L）；Future Evolution 过期建议记 `r2-a1-F012`（L） |
| 标签一致性 | contracts 与 tasks 均为 `130-mieb-bounded-overdelivery` / `130 MIEB Bounded Over-Delivery（Make It Even Better · 我可以做的更好）` | 一致 |
| **Feature Linkage %** | 域内可机械计算：FR→clauses 29/29（100%）· SC→evidence 11/11（100%）· 标签一致 · task `承载` FR 29/29（100%，含 `r2-a3-F002` 12 行 attribution drift advisory） | **100%**（in-domain）；registry/detail 已由 `r2-a1` 域内实读确认，无跨域未决 |

## 8. Constitution Alignment Issues

| 核对项 | 读数 |
|---|---|
| CRITICAL 宪法冲突 | **0 条开放**。R1 发现并经验证 confirm 的 1 条 CRITICAL：`a3-F001` — Principle XXI bullet 2（未声明选项含裸 `--` 之后 MUST 非零拒绝）vs C-21/T017（「`--` 之后的 token 不是未知选项」）；repair-r1 `4adcd6221` 修复（C-21 全文改写 + T017/T010/C-42/requirements/plan 对齐），`r2-a3` 判 fixed；R4 复核（SC-002 loci + one-hop）无冲突（Principle IV / XIV / XXI 维持） |
| 结构读数 | plan `## Constitution Check` 26 行 I…XXVI 按序，26/26 rows Pass；live constitution `**Version**: 1.23.0`；`validate-decision-tensions` status ok（3 records，六标签全 pass，channel high 0） |
| 域内检查（R2/R3/R4） | R2 a3 域：XXI 冲突闭合；XIV/IV/VII/XVII 记录 residue（见下）；R3/R4：repair-r2/r3 未引入冲突（Principle IV 种子红与守卫先于主体仍成立；XIV 值域仍只在 facts 条目、引擎无字面量副本；XXI 接口面未动；无 CRITICAL） |
| 开放原则相关 MEDIUM | `r2-a3-F004`（Principle VII — GATE-4 仅验 final 路径 SC-001…SC-007 状态行，SC-008…SC-011 无门检查）；`a3-F007`（Principle XVII — 临时目录未点名受制裁根/`.gitignore` 前置）；`a3-F008`（Principle XVII — 新目录 directory-map 登记缺失）；`r2-a3-F005`（C-16/C-22 降级理由归属冲突，classification 不一致） |
| 结论 | **Constitution Alignment Issues：开放 CRITICAL 0 条；R1 的 1 条 CRITICAL（`a3-F001`）已修复经复核无冲突**；开放 M/L 中含 3 条原则相关（`r2-a3-F004`、`a3-F007`、`a3-F008`）已记入 §5 转 implement 关注 |

## 9. Unmapped Tasks

- **Unmapped Tasks = 0**：51/51 任务行均有相位归属；35 条款各有唯一 `[green]` 任务点；task `承载` FR union = 29/29（无承载行 = T002、T051，其职责为基线核算与闭合验证）。
- **Advisory**：`r2-a3-F002`（12 行 `承载` FR 列表 vs green-claimed clause FR 并集漂移，不丢 FR 覆盖）；`r2-a3-F008`（coverage row 10 owning-task 列表含多余 `T001`）；`a3-F010`（T008/T016/T044 缺 `[blockedBy: T001]`）；`r2-a3-F006`（Phase 1/2/11 无 Checkpoint 声明）。均不造成未映射任务。

## 10. Systemic Observations

1. **修复残差同族漂移（partial-edit sibling residue）**：repair-r1 修好 `a3-F009` 的 C-41/T039 侧却留下 C-17/tasks:391 兄弟点位 → R2 检出 `r2-a3-F001`（H）；repair-r2 修好契约/tasks 侧却把 requirements SC-002 同族措辞留为 deferred → R3 检出 `r3-a1-F001`（H）。→ 修复同步面应把同一语义的所有兄弟句列清单一次扫清（并配 grep 残留扫描）。
2. **手写投影 / 追溯副本漂移族**：`r2-a3-F002`（12 任务行 `承载 FR`）、`r2-a3-F008`（coverage row 10）、`r2-a3-F003`（T001 未捕获 sync-mirrors 基线 → 引用悬空）、`r2-a3-F004`（GATE-4 覆盖 vs T050 要求）、`r2-a2-F002`（plan Summary 枚举漏 `evaluation_states`）、`r2-a2-F003`（degraded slug vs reason 令牌）、`r2-a2-F004`（feature-ref SC→证据载体缺口）。→ 建议从 clause annotations 机械派生 traceability / `承载` 列表。
3. **需求层机械判据未定族**：`r2-a1-F001`（出格读数接缝）、`r2-a1-F002`（拒绝理由优先序）、`r2-a1-F004`（`ah-` 扫描范围）、`r2-a1-F007`（两面同字段集）、`r2-a1-F008`（OSOT 边界）、`r2-a1-F009`（聚合词）、`r2-a1-F011`（逐字比对窗口）、`r2-a1-F014`（字面量扫描面/豁免边界）、`r2-a1-F015`（降级理由令牌集）、`r2-a1-F016`（候选评估顺序）、`r2-a1-F018`（candidate↔id）、`a3-F005`（class 越域）、`a3-F011`（`explicit_decisions` schema）。
4. **夹具 / 红线 / 退出映射边界族**：`r2-a1-F005`（上下文红线 vs 自由文本字段）、`r2-a1-F006`（夹具落点 FR-025 vs FR-026 冲突）、`r2-a1-F003`（RS 表 FR 覆盖）、`r2-a1-F010`（Clarifications 旧裁定未标 superseded）。
5. **覆盖 / 门禁 / 目录治理残留族**：`r2-a3-F004`（GATE-4 仅 final SC 状态行，原则 VII）、`a3-F007`（临时目录纪律，原则 XVII）、`a3-F008`（directory-map 登记，原则 XVII）、`r2-a3-F005`（C-16/C-22 分类冲突）。
6. **已证正向读数**：4 轮收敛至 0 新发现；13/13 经确认 C/H 全闭合（含 1 CRITICAL 宪法冲突）；确定性门全绿（validate-requirements / validate-tasks / pre-analyze ×3 / decomposition / validate-checklist / validate-decision-tensions / account-clause-coverage / sync-mirrors）；35 条款各恰认领一次；FR 29/29；35 行追溯 0 mismatch；R4 复用域哈希复核一致。

（以上为 cluster 级观察，不抬高任何单行 severity。）

## 11. Metrics

- **Total Reqs**：29 FR + 11 SC（另 8 US / 16 Edge Cases / 16 A / 12 RS / 10 EP / 17 Q / 7 STR）。
- **Tasks**：51 行 / 11 相位 / 13 `[P]` / 39 `[blockedBy:]` / 35 clause `[green]` claims / 125 coverage 行 / GATE 5 / DoD 6。
- **Coverage %**：clauses 35/35 claimed（100%）；FR 29/29（100%）；SC→evidence 11/11（100%）；FR→clauses 100%；task `承载` FR 29/29（100%）。
- **Feature Linkage %**：in-domain 100%。
- **Finding 总量（全轮 raw id）**：63 个 id / 62 个唯一对象 → **CRITICAL 1 / HIGH 13 / MEDIUM 32 / LOW 17**（id 计；唯一对象 L 16）。
- **验证后 / 修复后终态**：原始 H 13 → confirm 12（全 fixed）· downgrade 1（`a1-F006` → MEDIUM 仍开）· reject 0；原始 CRITICAL 1 → confirm 1（fixed）；R2 新增 M8/L8（H1 已 fixed）；R3 新增 H1（已 fixed）；R4 新增 0；**终态开放 35 条 = MEDIUM 23 / LOW 12 / HIGH 0 / CRITICAL 0**。
- **终态开放类别计数（主类别）**：inconsistency 13 · underspecification 9 · ambiguity 8 · coverage-gap 2 · constitution-alignment 2 · feature-linkage 1；duplication 0。
- **验证波**：sent 14 → confirm 13 / downgrade 1 / reject 0（downgrade 率 1/14；reject 率 0/14）。
- **门读数**：R4 新增经确认 C/H = 0；前轮经确认 C/H unresolved/partially = 0 → **门判定 PASS**。
- **清单欠账**：0（quality checklist `[Gap]` 0 条、unchecked `[Gap]` 5 全 raised-as-finding；requirements checklist 19/19 勾选）。
- **修复提交与 rebaseline**：`4adcd6221`（repair-r1）· `4bb76c5e1`（repair-r2）· `a789286b3`（repair-r3）；approved_baseline_commit `4adcd6221` → `a789286b3`（见 §13）。

## 12. Rerun delta

### 12.1 R1（首轮）

- 无前轮基线；首轮检测 45 条（C 1 / H 11 / M 24 / L 9）；验证波 sent 12 → confirm 11（1 C + 10 H）/ downgrade 1（`a1-F006` → MEDIUM）/ reject 0；repair-r1 `4adcd6221` 修复 11 条确认 C/H 并顺带闭合 14 条 M/L（10 M + 4 L）。

### 12.2 R2 vs R1（修复提交 `4adcd6221` 后全量重跑）

- **修复基线**：`4adcd6221`；3/3 读域被触碰（a1：`requirements.md`；a2：`plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`、`research.md`；a3：4 份 contract 文件 + `tasks.md`）→ 按增量复检协议强制全量重跑（`r2-a1` / `r2-a2` / `r2-a3` 均声明 full rerun，reuse = none）。
- **Resolved Since Last Run（确认 C/H 11 条，全部 fixed）**：
  - `a1-F001`（确认 HIGH）— repair-r1：FR-011/FR-014/SC-002 授予两行 fail-closed 降级词汇块豁免；`r2-a1` 判 fixed（残差另立 `r2-a1-F014` M）。
  - `a1-F002`（确认 HIGH）— repair-r1：Edge/FR-018/SC-006 统一 accepted-only occupancy；`r2-a1` 判 fixed。
  - `a1-F003`（确认 HIGH）— repair-r1：FR-029 目标集补齐 + C-46/SC-007/SC-010/FR-019 对齐；`r2-a1` 判 fixed（残差另立 `r2-a1-F017` M）。
  - `a1-F004`（确认 HIGH）— repair-r1：FR-002/SC-011/US8 改状态机措辞；`r2-a1` 判 fixed。
  - `a1-F005`（确认 HIGH）— repair-r1：降级读数七键 null 形态 + C-16/C-26/I-1/T020/T030/quickstart 同步；`r2-a1` 判 fixed。
  - `a2-F001`（确认 HIGH）— repair-r1：T-001 真实互斥极点；`r2-a2` 判 fixed。
  - `a2-F002`（确认 HIGH）— repair-r1：T-002 真实互斥极点；`r2-a2` 判 fixed。
  - `a2-F003`（确认 HIGH）— repair-r1：T-003 真实互斥极点；`r2-a2` 判 fixed。
  - `a2-F004`（确认 HIGH）— repair-r1：accepted/rejected 行 `reason`/`bound_index` 值域闭合 + E-9/E-10/I-8 等同步；`r2-a2` 判 fixed。
  - `a3-F001`（确认 CRITICAL）— repair-r1：C-21 改写（裸 `--` 后未声明选项同样拒绝）+ T017/T010/C-42/requirements/plan 对齐；`r2-a3` 判 fixed。
  - `a3-F002`（确认 HIGH）— repair-r1：成员集合与封闭域不一致纳入 `facts-invalid` + C-16/C-41 对齐；`r2-a3` 判 fixed。
  - **另（非确认 C/H，顺带闭合 M/L 14 条）**：`a1-F008`/`a1-F009`/`a1-F010`/`a1-F012`/`a2-F005`/`a2-F006`/`a2-F007`/`a3-F003`/`a3-F006`/`a3-F009`（M）与 `a2-F008`/`a2-F009`/`a2-F010`/`a2-F011`（L）。
- **New Since Last Run（17 个新 id；唯一对象 16；C0 / H1 / M8 / L8）**：`r2-a1-F014`（M）、`r2-a1-F015`（M）、`r2-a1-F016`（M）、`r2-a1-F017`（M）、`r2-a1-F018`（L）；`r2-a2-F001`（L，`carried_from: a2-F012`）、`r2-a2-F002`（L）、`r2-a2-F003`（L）、`r2-a2-F004`（L）；`r2-a3-F001`（H）、`r2-a3-F002`（M）、`r2-a3-F003`（M）、`r2-a3-F004`（M）、`r2-a3-F005`（M）、`r2-a3-F006`（L）、`r2-a3-F007`（L）、`r2-a3-F008`（L）。
- **carried over（20 条唯一 R1 M/L residue，全部 deferred）**：a1 13（`r2-a1-F001…F013`；M11 / L2，含 downgraded `a1-F006`）+ a2 1（`r2-a2-F001` = `a2-F012`，L1）+ a3 6（`a3-F004`/`F005`/`F007`/`F008`/`F010`/`F011`；M4 / L2）。
- **Headline**：前轮确认 C/H 全部清零（11/11 已闭合）与 R2 复跑未见新确认 C/H（0 新增确认；1 条新 HIGH 经 confirm 由 repair-r2 处理）为两个独立陈述；R2 门未过 → 进入 repair-r2。

### 12.3 R3 vs R2（修复提交 `4bb76c5e1` 后增量复检；触碰域 a3 + one-hop；a1/a2 域哈希复用）

- **Resolved Since Last Run（确认 C/H 1 条）**：`r2-a3-F001`（确认 HIGH）— repair-r2 `4bb76c5e1`：C-17 演练句/Red-when 改为两腿（阈值腿改判决，cap 腿改 disposition 而判决不变）+ C-17 追溯行/C-42/T009/Phase 9 IT/T039 同步；`r3-a1` 判 fixed。
- **New Since Last Run（1 条）**：`r3-a1-F001`（HIGH — `requirements.md:363` SC-002 与 `:377` Source 仍无条件「改一个值即改变判决」，与 C-13/C-17/C-41 两腿语义矛盾；repair-r2 notes 显式披露的 deferred locus）。验证波 sent 1 → confirm 1。
- **carried over（35 条 M/L，全部 deferred）**：`r2-a3-F002…F008`、`a3-F004`/`F005`/`F007`/`F008`/`F010`/`F011`、`r2-a1-F001…F018`、`r2-a2-F001…F004`。
- **Headline**：R2 修复闭合 + R3 新 HIGH（确认后由 repair-r3 处理）；R3 门未过 → 进入 repair-r3。

### 12.4 R4 vs R3（修复提交 `a789286b3` 后增量复检；SC-002 两 loci + one-hop；其余域哈希复用）

- **Resolved Since Last Run（确认 C/H 1 条）**：`r3-a1-F001`（确认 HIGH）— repair-r3 `a789286b3`：SC-002 判据句与 Source 对齐两腿口径（阈值腿跨 `bounded_max_at-1`→`bounded_max_at` 改变判决 `small`→`bounded-max`；cap 腿跨 accepted→`beyond-step-bound` 改变对应候选 disposition 而判决不变）；旧无条件措辞 `grep` 0 命中；一跳邻居 C-13/C-17/C-41/C-42、T009/Phase 9 IT/T039、plan/feature-ref/quickstart/data-model/research 一致；`r4-a1` 判 fixed。`r2-a3-F001` still fixed。
- **New Since Last Run（0 条）**：C0 / H0 / M0 / L0 — 增量复检范围（touched loci + 一跳邻居）无新发现。
- **carried over（35 条 M/L，全部 deferred）**：`r2-a3-F002`…`F008`、`a3-F004`/`F005`/`F007`/`F008`/`F010`/`F011`、`r2-a1-F001`…`F018`、`r2-a2-F001`…`F004`（终态 23 M / 12 L）。
- **Headline**：前轮确认 C/H 全部清零（13/13 已闭合）与 R4 复检未见新确认 C/H（0）为两个独立陈述，本报告二者同时成立 → **门判定 PASS**。

## 13. 只读阶段证据摘录（repair gates ×3 + audit-plan-changes + rebaseline）

来源：`test-evidence/repair-r1-gates.txt`、`test-evidence/repair-r2-gates.txt`、`test-evidence/repair-r3-gates.txt`、`test-evidence/analyze/r4-a1-findings.md`（gate backstop 引用）、driver state spine 读数（只读引用）。

| 门 | repair-r1（`4adcd6221`） | repair-r2（`4bb76c5e1`） | repair-r3（`a789286b3`） | R4 复核（backstop） |
|---|---|---|---|---|
| `validate-requirements.py` | `status: ok`；461 lines / 40 definition rows / 7 shared strings；0 error / 0 warning；rc=0 | `status: ok`；461 lines / 40 rows / 7 shared strings；0/0；rc=0 | `status: ok`；461 lines / 40 rows / 7 shared strings；0/0；rc=0 | ok 0 error / 0 warning |
| `validate-tasks.py` | **PASS** 0 error / 0 warning；rc=0 | **PASS** 0/0；rc=0 | **PASS** 0/0；rc=0 | PASS 0/0 |
| `pre-analyze-check.py --stage {requirements, plan, tasks}` | ×3 **decision=pass**；errors=0；advisories=426；waived=0（fr 29 / sc 11 / tasks 51 / clauses 35 / files 13）；rc=0 | ×3 **decision=pass**；errors=0；advisories=426；waived=0（fr 29 / sc 11 / tasks 51 / clauses 35 / files 13）；rc=0 | ×3 **decision=pass**；errors=0；advisories=426；waived=0（fr 29 / sc 11 / tasks 51 / clauses 35 / files 13）；rc=0 | requirements \| plan \| tasks 均 pass（fr 29 / sc 11 / tasks 51 / clauses 35） |
| `decomposition-check.py` | `--mode tasks` **decision=proceed**（fr 29 / task 51；ceilings 120/160）；rc=0 | `--mode tasks` **decision=proceed**（fr 29 / task 51）；rc=0 | `--mode plan` **proceed**（fr 29）+ `--mode tasks` **proceed**（fr 29 / task 51）；rc=0 | plan \| tasks 均 proceed（fr 29 / task 51） |
| `validate-checklist.py` | `status: ok`；errors 0 / warnings 0；items 40 / traceable 40 / ratio 1.0；rc=0 | 未在该轮 gates 文件中重跑（不在该轮记录） | `status: ok`；errors 0 / warnings 0；items 40 / traceable 40 / ratio 1.0；rc=0 | ok |
| `validate-decision-tensions.py --spec` | `status: ok`；errors 0 / warnings 0；507 lines / 3 records；六标签全 pass；channel high 0；rc=0 | 未在该轮 gates 文件中重跑（不在该轮记录） | `status: ok`；0 error / 0 warning；507 lines / 3 records；六标签全 pass；channel high 0；rc=0 | 0 error |
| `account-clause-coverage.py` | `status: ok`；claimed clauses 35；FR universe 29 / claimed 29 / uncovered 0；`uncovered beyond baseline: 0`；`[clause-uncovered] pass (785)`；`[fr-uncovered] pass (0)`；1 warning `[clause-unparsable] 103`（corpus-wide 既有）；rc=0 | `status: ok`；claimed clauses 35；FR 29/29 / uncovered 0；`uncovered beyond baseline: 0`；1 warning 既有；rc=0 | `status: ok`；claimed clauses 35；FR 29/29 / uncovered 0；`uncovered beyond baseline: 0`；1 warning 既有；rc=0 | ok（FR 29/29、claimed clauses 35） |
| `sync-mirrors.py --check` | rc=0；全部 ok（无镜像漂移；六条 projection ok） | rc=0；全部 ok | rc=0；全部 ok | rc=0 |
| 残留措辞检查 | 见 repair-r1 notes（FR/SC 定义集合不变；无 `**Input**` 改动） | grep `改变判决` 仅命中阈值腿（C-17 `:18`、C-42 `:13`）；`判决不变`/`verdict unchanged` 命中两腿口径 | grep `改动条目中一个值\|改动条目一个值` → rc=1（无命中）；`改变判决\|判决不变\|观察判决` → 仅 `:363`、`:377` 两腿口径；rc=0 | 旧无条件措辞 0 命中 |
| `audit-plan-changes` | base `a2661c190` → head `4adcd6221`；touched **9**；declarations 9 行（PLAN-EDIT 全 minor）；undeclared=false；**classification=declared** | base `4adcd6221` → head `4bb76c5e1`；touched **2**；declarations 2 行（PLAN-EDIT 全 minor）；undeclared=false；**classification=declared** | base `4bb76c5e1` → head `a789286b3`；touched **[]**；**classification=none**（无 PLAN-EDIT） | base `4bb76c5e1` → `a789286b3`：touched=[] / classification=none |
| 提交 | `4adcd6221`：13 files，+358/-80（11 规格制品 + repair-r1-gates.txt + repair-r1-notes.md） | `4bb76c5e1`：5 files，+148/-6（3 制品 + repair-r2-gates/notes） | `a789286b3`：3 files，+230/-2（requirements.md + repair-r3-gates/notes） | HEAD 保持 `a789286b3` |

**Rebaseline 记录（E4；state spine 登记，只读引用）**：

- `plan_constraint` 初始：`plan_commit=ee3db0db1`；`approved_baseline_commit=ee3db0db1`。
- `rebaseline_events[0]`（trigger = analyze repair-r1 `4adcd6221` 修改 `requirements.md`；at=2026-12-18T03:53:00Z）：prev_baseline=`ee3db0db1` → new_baseline=`4adcd6221`；FR/SC 定义集合无增删（29 FR / 11 SC 不变），仅矛盾消除与措辞对齐 → `approved_baseline_commit=4adcd6221`。
- repair-r2（`4bb76c5e1`）未改 `requirements.md` → 无新增 E4 事件，`approved_baseline_commit` 维持 `4adcd6221`。
- `rebaseline_events[1]`（trigger = analyze repair-r3 `a789286b3` 修改 `requirements.md`；at=2026-12-18T04:09:00Z）：prev_baseline=`4adcd6221` → new_baseline=`a789286b3`；FR/SC 定义集合无增删（29 FR / 11 SC 不变），仅 SC-002 判据由「改任一个值即改变判决」收窄为两腿语义 → `approved_baseline_commit=a789286b3`。
- **净读数**：`approved_baseline 4adcd6221 → a789286b3`（中间由 `4adcd6221` 承接 `ee3db0db1`）；R2 轮无事件。

## 14. 只读声明、输入质量记录与限制

- **写面**：本文件（`.specify/specs/130-mieb-bounded-overdelivery/test-evidence/analyze/merged-report.md`）与 `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/analyze.jsonl`（E3 `stage-status` 行）；另按「Wrap-up 记账例外」写 Run Determination 记录（`.specify/session/20261218T041553Z-run-determination-speckit-analyze-r20261218t024002z-130a.md`）、Exec Quant 记录（`.specify/exec-quant/records/20261218T041602678220Z-ebd9434b.json`）、Feedback 记录（`.specify/feedback/20261218T041602Z-speckit-analyze.md`）与 close-out receipt（`.specify/retention/closeout/<stamp>-r20261218T024002Z-130a-130-mieb-bounded-overdelivery-analyze.md`）。未修改任何 findings / verdict / repair 记录 / repair gates 输入；未提交、未 push、未派发子代理、未加载驱动技能、未写状态脊、未写 `journal.md`、未改 tracked 文件。
- **输入清单披露**：findings 8 份（R1 3 + R2 3 + R3 1 + R4 1）；repair 记录 6 份（`repair-r{1,2,3}-notes.md` + `repair-r{1,2,3}-gates.txt`）；verdict 14 份（R1 12 + R2 1 + R3 1），与目录实读一致（派发描述「13 份」数字笔误已按实读 14 份报告），无缺失、无多余。
- **输入质量记录**：
  - findings 8 份异常行：`a1-findings.md` 带 `anomalies: 未发现异常`；`a2-findings.md` 带 `异常行: 未发现异常`；`a3-findings.md` 未单列异常行、文件内亦未记录异常；`r2-a1-findings.md` 带 `anomalies: 制品状态未发现异常（派发写面路径口径差异见回传 ANOMALY 行）`；`r2-a2-findings.md` 带行首 `ANOMALY: (corrected, disclosed) 派发 Assignment 的「唯一写面」字面为 test-evidence/analyze/r2-r2-a2-findings.md…已纠正落盘为 r2-a2-findings.md`；`r2-a3-findings.md` 带行首 `ANOMALY: 派发 prompt 的“唯一写面”行写为 test-evidence/analyze/r2-r2-a3-findings.md…按纠正处置…写入该文件`；`r3-a1-findings.md` 带 `Anomalies: 未发现异常.`；`r4-a1-findings.md` 带 `Anomalies: 未发现异常`。
  - **派发写面双前缀缺陷（上游派发异常，already disclosed）**：repair/analyze R2 提示词替换链产生 `r2-r2-a{1,2,3}-findings.md`；a2/a3 按唯一一致读法纠正落盘 `r2-a{2,3}-findings.md` 并在回传披露 ANOMALY；a1 按字面落盘 `r2-r2-a1-findings.md`，驱动按唯一一致读法重命名为 `r2-a1-findings.md`（仅纠正路径，内容未改）；本归并只读处理，不改写输入。归并者本阶段未发现其他异常。
  - repair notes 异常行：`repair-r1-notes.md` / `repair-r2-notes.md` 未单列异常行、文件内未记录异常；`repair-r3-notes.md` 记「门全绿，无 ANOMALY」。
  - 重复 id 处理：跨包新声明重复 id = 0；`r2-a1-F001…F013` 为 `a1-F006…F022` 的 carried 状态副本（先声明为 R1 `a1-*`，指针指向 `r2-*`）；`r2-a2-F001` 为 `a2-F012` 的 carried 副本；R3/R4 carried 表复述既有 id，不产生新声明。
  - 机械复算（归并者，如实披露，未改写输入判定/严重级）：FR 29（`^- \*\*FR-`）、SC 11、契约 35 条款、tasks 51 行 / 11 相位 / 35 `[green:]` claims（+1 Format 示例）/ 13 `[P]` / 39 `[blockedBy:]`；Feature registry 124 数据行 / Total Features 124 / 130 行 `Planned` / 详情 `Planned`；`checklists/requirements.md` 19 `[x]` / 0 `[ ]`；quality checklist 40 未勾非 Gap / `[Gap]` 0。
  - verdict 形态：14 份 verdict 顶层 `verdict=pass`；14 个 finding 的 checks 中 `result` 为 LITERAL `confirm`（13 个 finding，其中 a1-F005 两 check 均 confirm）或 `downgrade`（a1-F006）；所有 `evidence_supported` / `evidence_not_supported` 均为完整单行字符串，已逐字承载于 §4.2 / §4.3。
  - 验证器完成读数：14 个 verifier status 文件均 `exit=0 sentinel=1`；driver log 未记重试/失败。
- **限制**：各包 read domain 为文件级互斥，cross-domain 事项仅作提及、未作判定依据；M/L 未经独立验证（按 §5.5 免验）；VERDICT / findings 的原始判定与严重级未被本归并改写；本阶段为只读阶段，未运行任何测试（E3 `status=not-run-docs-only`）；覆盖核算引用 repair gates 读数，未重新 `--freeze`。

---

_归并完成：2026-12-18 · stage-integrator · 输入 counts: findings 8 份 / repair 记录 6 份 / verdict 14 份 · 写面 2 文件（merged-report.md + analyze.jsonl）+ wrap-up 记账与本收据_
