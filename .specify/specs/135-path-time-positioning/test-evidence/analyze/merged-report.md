# analyze 合并报告 — 135-path-time-positioning

- **Line / stage**: `135-path-time-positioning` / `analyze`（2 轮检测：R1 全量 → 独立验证波 → repair-r1 → R2 全量复跑 → a2-R2-F001 降级验证 → stage-integrator 确定性归并）· run `r20221222T101738Z-135a` · 2026-12-22
- **本线类别（四元组）**: `flow_class=execution` · `source=declaration` · `marker=null` · `error=-`
- **归并者**: stage-integrator 确定性归并；本报告为 analyze 阶段的**唯一合并分析报告**（E3 行见 `test-evidence/analyze.jsonl`，`evidence_ptr=test-evidence/analyze/merged-report.md`）
- **归并规则（确定性）**: 轮次时间序 `R1 → R2`；轮内包序 `a1 → a2 → a3`；节内按 finding id 字典序；跨包重复 id 先声明先得（保留指针指向被抑制副本）；**MUST NOT 依赖返回时刻**。跨包/跨轮重复 finding id 实测 = **0**（R1 29 个 id + R2 10 个 id = 39 个 finding 定义 id 全量唯一；R2 新 id 均带 `-R2-` 段，不与 R1 id 冲突）。
- **输入 findings（6 份，全部只读）**: R1 `.specify/specs/135-path-time-positioning/test-evidence/analyze/{a1,a2,a3}-findings.md`；R2 `.../analyze/r2-{a1,a2,a3}-findings.md`
- **输入修复记录与门读数（只读）**: `test-evidence/repair-r1.md`、`repair-r1-gates.txt`、`repair-r1-plan-edits.txt`、`repair-r1-sc010-allowed-delta.txt`（repair-r1 artifact commit `ffc1b5f42`；gates `0a553e14b`；workspace signature `af365be68`）
- **输入 verdict（8 份，全部只读）**: `.specify/.tmp/sdd-loop/tmp/135-path-time-positioning/wp/135-path-time-positioning-analyze-{a1-a1-f001, a1-a1-f002, a1-a1-f003, a3-a3-f001, a3-a3-f002, a3-a3-f003, a3-a3-f004, r2-a2-a2-r2-f001}.verdict.json`（R1 7 份；R2 1 份）
- **既有 `test-evidence/analyze.jsonl`**: 已含 8 行 `row_type=verifier-dispatch`（7 行 R1 + 1 行 R2；driver 写入）——**原样保留**（未改写/未删除/未重排）；本阶段仅 append-only 追加 1 行 E3 `stage-status`
- **状态脊（只读引用，未改写）**: `/storage/project/cloud-native-ai/spec-kit/.specify/state/135-path-time-positioning.md`
- **四态词表归一**: `fixed` / `resolved` → **已闭合**；`partially` / `partially-resolved` → **部分**；`open` / `unresolved` → **未闭合**；`deferred`（具名延后）→ **具名延后**。
- **归并原则**: 不改变任何输入包内的判定、严重级与四态原文；只做归并、计数与门读数；全部计数可由上述输入逐条复算。验证器判定与严重级（含 2 处 `downgrade`）原样引用，不重写。

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 | 包（派发顺序） | 新增 C | 新增 H | 新增 M | 新增 L | 前轮经确认 C/H 四态（已闭合 / 部分 / 未闭合 / 具名延后） | 独立验证波 sent / confirm / downgrade / reject | 修复提交 |
|---|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 0 | 7 | 15 | 7 | n/a（首轮检测；经确认 C/H = 6） | 7 / 6 / 1 / 0（`a3-F003` → LOW） | `ffc1b5f42`（repair-r1：6/6 confirmed HIGH 闭合 + `a1-F004` M + `a3-F005` M；gates `0a553e14b`；workspace `af365be68`） |
| R2 | r2-a1 → r2-a2 → r2-a3 | 0 | 1 | 6 | 3 | **已闭合 6 · 部分 0 · 未闭合 0 · 具名延后 0**（前轮经确认 C/H = 6；R2 carried 表逐条 `fixed`） | 1 / 0 / 1 / 0（`a2-R2-F001` → MEDIUM） | —（无新增经确认 C/H，无 repair-r2；HEAD `af365be68`） |
| **合计** | 6 包 | **0** | **8** | **21** | **10** | **已闭合 6 · 部分 0 · 未闭合 0 · 具名延后 0** | **8 / 6 / 2 / 0** | 1 份修复提交（repair-r1） |

**逐包新增计数（原始检测读数，可由各 findings 文件复算）**

| 轮次 | 包 | C | H | M | L | 合计 |
|---|---|---|---|---|---|---|
| R1 | a1 | 0 | 3 | 5 | 2 | 10 |
| R1 | a2 | 0 | 0 | 4 | 4 | 8 |
| R1 | a3 | 0 | 4 | 6 | 1 | 11 |
| R2 | r2-a1 | 0 | 0 | 2 | 2 | 4 |
| R2 | r2-a2 | 0 | 1 | 1 | 1 | 3 |
| R2 | r2-a3 | 0 | 0 | 3 | 0 | 3 |
| **合计** | 6 包 | **0** | **8** | **21** | **10** | **39** |

- **全轮新增 finding 定义**：39 条（R1 29 / R2 10）；原始严重级 **C 0 / H 8 / M 21 / L 10**（R1：C0/H7/M15/L7；R2：C0/H1/M6/L3）。
- **验证后分解**：R1 7 条原始 HIGH → `confirm` 6 条（HIGH）+ `downgrade` 1 条（`a3-F003` → LOW）+ `reject` 0 → **经确认 C/H = 6 条**；R2 1 条原始 HIGH（`a2-R2-F001`）→ `downgrade` → MEDIUM（0 confirm / 0 reject）→ **R2 新增经确认 C/H = 0**。
- **repair-r1（`ffc1b5f42`）闭合 6/6 confirmed HIGH**：`a1-F001`、`a1-F002`、`a1-F003`、`a3-F001`、`a3-F002`、`a3-F004`；可选同源 `a1-F004`（MEDIUM）与附带 `a3-F005`（MEDIUM）同趟闭合；其余 R1 M/L 未修（`repair-r1.md:81-84`）。
- **repair-r1 确定性门读数（`test-evidence/repair-r1-gates.txt`）**：`validate-requirements.py` status ok 0 error / 0 warning（462 lines / 33 definition rows / 6 shared strings）；`pre-analyze-check --stage requirements|plan|tasks` 均 decision=pass errors=0 advisories=179 waived=0（fr 23 / sc 10 / tasks 90 / clauses 62 / files 13，advisories 全为 missing-path）；`validate-tasks.py` PASS 0 error / 0 warning；`validate-decision-tensions.py` status ok 0 error / 0 warning（534 lines / 4 records）；`clause_extract.py` 4 files 62 clauses（14/19/15/14）；`account-clause-coverage.py` status ok（claimed 62 / FR 23/23 / FR uncovered 0 / uncovered beyond baseline 0）；`audit-plan-changes.py --base 366986a26 --head ffc1b5f42` classification=declared / undeclared=false / 5 plan-owned paths all `minor`；`validate-checklist.py` status ok 0 error / 0 warning（104 lines / 40 items / 40 traceable / ratio 1.0）；`flow-class-check.py --action lookup` → `execution` / `-` / `source=declaration`；verbatim recompute 114 chars / 306 bytes / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d`。
- **carried dispositions（R1 29 条，R2 复核）**：a1 fixed 4（`a1-F001`–`F004`）/ deferred 6（`a1-F005`–`F010`）/ rejected 0；a2 fixed 0 / deferred 8（`a2-F001`–`F008`）/ rejected 0；a3 fixed 4（`a3-F001`、`a3-F002`、`a3-F004`、`a3-F005`）/ deferred 7（`a3-F003`、`a3-F006`–`F011`）/ rejected 0；合计 **fixed 8 / deferred 21 / rejected 0**。
- **residue 计数（复算）**：carried open prior M/L = **21**（a1 6 = M4/L2；a2 8 = M4/L4；a3 7 = M5/L2；合计 M13 / L8）；R2 新 M/L = **10**（a1 4 = M2/L2；a2 3 = M2/L1〔含降级后 `a2-R2-F001` MEDIUM〕；a3 3 = M3/L0；合计 M7 / L3）；**终态开放 M/L 合计 = 31 条（20 MEDIUM / 11 LOW），全部 disposition=`deferred`**（见 §4）。

### 1.1 逐轮 × 包归并明细（6 包；节内 id 字典序）

| 轮·包 | 计数 C/H/M/L（合计） | C/H 验证与处置 | M/L 代表（字典序首个 M / L，各一句） | 明细指针 |
|---|---|---|---|---|
| R1 · a1 | 0/3/5/2 (10) | 3H → confirm 3 → 已闭合（repair-r1 `ffc1b5f42`）<br>IDs: `a1-F001`, `a1-F002`, `a1-F003`（另 `a1-F004` M 同趟闭合） | `a1-F005`：路径安全封闭词汇「控制字符」「反斜杠形态」未量化且「等」枚举开放；`a1-F009`：FR-004/FR-014 枚举项数与 13/14 行展开表不一致且未声明映射。 | `analyze/a1-findings.md` |
| R1 · a2 | 0/0/4/4 (8) | 无 C/H（不触发验证波） | `a2-F001`：EP-002/003/006 的 Evidence 锚点与 research.md 实测记录不一致；`a2-F005`：EAS 未列 test-evidence/ 制品却声明 Omitted none。 | `analyze/a2-findings.md` |
| R1 · a3 | 0/4/6/1 (11) | 4H → confirm 3（`a3-F001`, `a3-F002`, `a3-F004` → 已闭合）+ downgrade 1（`a3-F003` → LOW，residue）；`a3-F005` M 附带闭合 | `a3-F006`：Plan-Derived Coverage 的 owning-task 与任务行动作不一致；`a3-F011`：T059 未标 `[P]` 与并行声明不一致。 | `analyze/a3-findings.md` |
| R2 · r2-a1 | 0/0/2/2 (4) | 无 C/H（不触发验证波） | `a1-R2-F001`：US-2 叙事与验收场景仍把「识别并归一化」合在「解析」上；`a1-R2-F003`：大写/混合 hex 归类已定义但 SC-002/SC-004/FR-021 夹具未覆盖。 | `analyze/r2-a1-findings.md` |
| R2 · r2-a2 | 0/1/1/1 (3) | 1H（`a2-R2-F001`）→ downgrade 1 → MEDIUM（不进入经确认 C/H） | `a2-R2-F001`：input_category 词法分段重叠（repair-r1 新引入，降级 MEDIUM）；`a2-R2-F003`：quickstart S-3 route (b) 条款括号漏列 C-19 与 C-46。 | `analyze/r2-a2-findings.md` |
| R2 · r2-a3 | 0/0/3/0 (3) | 无 C/H（不触发验证波） | `a3-R2-F001`：US5 验证行未依赖其被验证内容的写入任务；`a3-R2-F002`：C-43 确定性来源未涵盖 refs/HEAD、索引、工作树。 | `analyze/r2-a3-findings.md` |

## 2. 最终门判据读数（Final gate reading）

| 判据 | 读数 | 判定 |
|---|---|---|
| ① R2 新增经确认 CRITICAL/HIGH = 0 | R2 三包原始新增检测：C 0 / H 1（`a2-R2-F001`）/ M 6 / L 3 → 仅该 1 条 HIGH 派发独立验证（R2 sent 1）→ validator `verdict=downgrade` / `severity_after=MEDIUM`（0 confirm / 0 reject）→ **经确认 C/H = 0** | **通过** |
| ② 全部前轮经确认 C/H 的 unresolved/partial = 0 | 前轮经确认 C/H 共 **6** 条（`a1-F001`、`a1-F002`、`a1-F003`、`a3-F001`、`a3-F002`、`a3-F004`）→ repair-r1 `Findings closed 6/6`（commit `ffc1b5f42`；gates `0a553e14b`；workspace `af365be68`）+ R2 carried dispositions 表逐条 `fixed` → 四态 **已闭合 6 · 部分 0 · 未闭合 0 · 具名延后 0** → unresolved/partial = **0** | **通过** |

**门判定：PASS**。

- 两条读数为真且互不替代（rerun-delta 纪律）：① **新检出干净的复跑**——R2 新增经确认 C/H = 0（R2 原始新增 C0/H1/M6/L3，唯一 HIGH 经独立验证降级 MEDIUM）；② **前轮账已清零**——R1 6 条经确认 HIGH 全部有闭合证据（逐条 closure 表见 §2.1）。
- **降级记录（不重写验证器判定/严重级）**: `a2-R2-F001` 经 R2 独立验证 **downgrade → MEDIUM**（validator：shorthand 措辞歧义而非跨工件实质冲突；FR-006 `:248` 与 C-19 已无歧义定义小写 hex 形状，HIGH 定级夸大）；`a3-F003` 经 R1 独立验证 **downgrade → LOW**（validator：C-45/C-46/C-31/FR-009 已唯一给出 `not-a-git-repo` exit 2，C-28 为措辞范围缺口而非行为矛盾）。两者按验证器输出原样保留在开放 M/L 残留中（`a2-R2-F001` MEDIUM、`a3-F003` LOW）。
- 非门阻塞项：终态开放 M/L **31 条**（20 MEDIUM / 11 LOW，见 §4）；口径 §7「LOW/MEDIUM only → proceed with suggestions」，转 implement 关注。
- 本线无 `reject`（8 sent / 0 reject）；无 Unvalidated Findings 附录。未改写任何输入判定或严重级。

### 2.1 R1 6 条经确认 HIGH 的 closure 证据（R2 carried 表逐条 fixed）

| ID | Severity | 闭合证据（repair-r1 改动 + R2 复核） |
|---|---|---|
| `a1-F001` | HIGH | repair-r1：`requirements.md` FR-005/FR-006/FR-007/FR-008/FR-009 + SC-002/SC-003 + Edge Cases `:235` + A-05/A-09 + Clarifications Q/A 3/7 统一：`format` 非法锚点按封闭集归 `invalid-locator`、不使用 `anchor-unresolvable`，`unsafe-path` 保持纯路径作用域；下游 `plan.md` PA6、`research.md` R-04、`data-model.md` E-04/V-17、`contracts/grammar-and-anchors.contract.md` C-27、`contracts/engine-interface.contract.md` C-37/C-39、`tasks.md` T005/T020/T022 同步（5 条 PLAN-EDIT 均 minor）。R2 复核 `fixed`：`requirements.md:247/248/249/250/251/391/392/235/338/342/454/458` 一致，全文无「format 非法锚点→unsafe-path」残留。 |
| `a1-F002` | HIGH | repair-r1：畸形结构化输入封闭为 schema 级集合（非 JSON/非 JSON 对象/未知键/类型错误/缺必填/`format` 携带 `content_identity`）；`resolve` 仅内容标识具名例外 → `invalid-locator` exit 1；`format` 携带 `content_identity` → 畸形 exit 2；FR-005/FR-006/FR-008/FR-009 + SC-003 + Edge `:229` + A-05/A-08/A-09 + Clarifications 7/9 + C-25/C-27/C-45 + E-06/V-17 + R-04 + PA6 + T020。R2 复核 `fixed`（摘要句动作限定残留另立 `a1-R2-F002` MEDIUM）。 |
| `a1-F003` | HIGH | repair-r1：FR-006 增无仓库词法分类表（`full-commit` = 恰 40/64 位小写 ASCII hex；`abbreviated-commit` = 长度 ≥4 且非 40/64 位小写 hex；`mutable-ref` = 其余可接受输入含大写/混合大小写 hex）；`parse` 只分类不归一化，归一化归 `resolve`/`check`（FR-010）；SC-002 措辞改为 parse 识别类别 / resolve-check 归一化；Edge `:214`、A-05/A-06/A-09、Clarifications 3/6/7/9、C-19/C-20/C-26、E-03/V-08、R-04、PA6、T005/T019/T020/T021 同步。同趟关闭同源 MEDIUM `a1-F004`（大写/混合 hex：parse 披露 `mutable-ref` 候选、resolve/check 仅按 ref 解析、无同名 ref → `revision-unresolvable`、format 拒 `invalid-locator`）。R2 复核 `fixed`（US-2 措辞残留 `a1-R2-F001`、SC/夹具追溯 `a1-R2-F003`、shorthand 重叠 `a2-R2-F001` 另立新 finding）。 |
| `a3-F001` | HIGH | repair-r1：`tasks.md` 补齐显式 `[blockedBy:]` 依赖：T004–T009 加 `T001,T002,T003`；T013 改 `T010,T011`；T018 加 `T012`；T082 改 `T075,T077,T081,T017,T024,T040,T041,T045,T053`；Phase 叙述同步；闭包复算无环（T082 closure 78 / T083 82 / T084 83 / T085 84 / T090 89）。附带关闭 MEDIUM `a3-F005`。R2 复核 `fixed`：`tasks.md` 重算无环，T090 closure 覆盖全部 89 个更早任务。 |
| `a3-F002` | HIGH | repair-r1：SC-010 允许差异集与 T088 allowed-delta 增具名 **glossary term update class**（仅 `.specify/glossary.md`，本特性 implement 收尾词条）、DoD-8 交叉引用、Plan-Derived Coverage allowed-delta note（T087 owning task）、SC-010 Source 增 `test-evidence/glossary-proposal.txt` 证据指针；EAS 冻结快照（74 成员 / `list_sha256 758415ad484580784f364f83856a526a263cdfdff403cccbafcb9fc0c50837b9`）未改写（`test-evidence/repair-r1-sc010-allowed-delta.txt`）。R2 复核 `fixed`；条件分支 docs-sync 落点残留另立 `a3-R2-F003`（MEDIUM）。 |
| `a3-F004` | HIGH | repair-r1：T001 预写读数覆盖 notes path 与每个首次写入 scratch 路径（含 `.specify/.tmp/`，verdicts 入 `notes/pre-change-measurements.md`）；T082 在写 `.specify/.tmp/` 变异演练备份前跑 `check-ignore` 并记入 `mutation-drill-owner.txt`/`mutation-drill-fact.txt`；T085 首次写入 `.specify/.tmp/` 夹具路径前跑 `check-ignore` 并记入 `notes/quickstart-run.md`；T088 scope-closure 纳入 `.specify/.tmp/` 首次写入路径的 `check-ignore` 判定（GATE-6 未改）。R2 复核 `fixed`：GATE-6 两载体按字面可复算。 |

## 3. 验证附注（Verification notes）

### 3.1 独立验证波统计

| 波次 | sent | confirm（severity_after） | downgrade（severity_after） | reject | 备注 |
|---|---|---|---|---|---|
| R1 | 7 | 6（HIGH ×6：`a1-F001`、`a1-F002`、`a1-F003`、`a3-F001`、`a3-F002`、`a3-F004`） | 1（`a3-F003` → LOW） | 0 | 7 份 verdict，每份 1 check；均 `verdict=pass` |
| R2 | 1 | 0 | 1（`a2-R2-F001` → MEDIUM） | 0 | 1 份 verdict（1 check）；`verdict=pass` |
| **合计** | **8** | **6** | **2** | **0** | **downgrade 率 2/8（25%）· reject 0/8（0%）** |

- 全部验证均为独立 fresh-context read-only validators（一 finding 一验证器，与检测包分离）；覆盖全部 CRITICAL/HIGH（MEDIUM/LOW 按 §5.5 免验证）；8/8 verdict 顶层 `verdict=pass`，8/8 checks 均携带 `evidence_supported` 与 `evidence_not_supported` 两边界字段（无缺失）。
- **downgrade 清单（2 条）**：`a3-F003`（HIGH → LOW，R1；C-28 单条判定顺序措辞 vs C-45/C-46/C-31 全局顺序；validator 判定完整条款集唯一预期 `not-a-git-repo` exit 2，措辞范围缺口）；`a2-R2-F001`（HIGH → MEDIUM，R2；data-model/research 的 `abbreviated-commit` shorthand 未显式写小写 hex 形状约束，validator 判定 FR-006/C-19 已无歧义、属措辞歧义且建议收紧谓词方向正确）。
- **reject 清单**：0 条（无 Unvalidated Findings 附录）。
- **verdict 文件指针（状态目录 `.specify/.tmp/sdd-loop/tmp/135-path-time-positioning/wp/`）**：
  - `a1-F001` → `135-path-time-positioning-analyze-a1-a1-f001.verdict.json`（wp_id `135-path-time-positioning-analyze-a1-a1-f001`；check `a1-F001-independent-reread`；`confirm` / `HIGH`）
  - `a1-F002` → `135-path-time-positioning-analyze-a1-a1-f002.verdict.json`（wp_id `…-a1-a1-f002`；check `a1-F002-check-1`；`confirm` / `HIGH`）
  - `a1-F003` → `135-path-time-positioning-analyze-a1-a1-f003.verdict.json`（wp_id `…-a1-a1-f003`；check `a1-F003-check-1`；`confirm` / `HIGH`）
  - `a3-F001` → `135-path-time-positioning-analyze-a3-a3-f001.verdict.json`（wp_id `…-a3-a3-f001`；check `verify-a3-F001`；`confirm` / `HIGH`）
  - `a3-F002` → `135-path-time-positioning-analyze-a3-a3-f002.verdict.json`（wp_id `…-a3-a3-f002`；check `a3-F002-check-1`；`confirm` / `HIGH`）
  - `a3-F003` → `135-path-time-positioning-analyze-a3-a3-f003.verdict.json`（wp_id `…-a3-a3-f003`；check `a3-F003-check-1`；`downgrade` / `LOW`）
  - `a3-F004` → `135-path-time-positioning-analyze-a3-a3-f004.verdict.json`（wp_id `…-a3-a3-f004`；check `a3-F004-recheck`；`confirm` / `HIGH`）
  - `a2-R2-F001` → `135-path-time-positioning-analyze-r2-a2-a2-r2-f001.verdict.json`（wp_id `…-r2-a2-a2-r2-f001`；check `check-1`；`downgrade` / `MEDIUM`）

### 3.2 verifier-dispatch 与判死边界读数（elapsed、events）

`test-evidence/analyze.jsonl` 既有 8 行 `row_type=verifier-dispatch`（7 行 R1 + 1 行 R2；本阶段原样保留，未改写/未删除/未重排）：

| verifier_id | finding_id | elapsed_s | events_since_last_verdict | result | cause | fallback_line | verdict 文件 |
|---|---|---|---|---|---|---|---|
| `verify-a1-f001` | `a1-F001` | 55 | 49 | verdict | na | na | `135-path-time-positioning-analyze-a1-a1-f001.verdict.json` |
| `verify-a1-f002` | `a1-F002` | 63 | 50 | verdict | na | na | `135-path-time-positioning-analyze-a1-a1-f002.verdict.json` |
| `verify-a1-f003` | `a1-F003` | 50 | 60 | verdict | na | na | `135-path-time-positioning-analyze-a1-a1-f003.verdict.json` |
| `verify-a3-f001` | `a3-F001` | 128 | 62 | verdict | na | na | `135-path-time-positioning-analyze-a3-a3-f001.verdict.json` |
| `verify-a3-f002` | `a3-F002` | 55 | 55 | verdict | na | na | `135-path-time-positioning-analyze-a3-a3-f002.verdict.json` |
| `verify-a3-f003` | `a3-F003` | 210 | 90 | verdict | na | na | `135-path-time-positioning-analyze-a3-a3-f003.verdict.json` |
| `verify-a3-f004` | `a3-F004` | 47 | 49 | verdict | na | na | `135-path-time-positioning-analyze-a3-a3-f004.verdict.json` |
| `verify-a2-r2-f001` | `a2-R2-F001` | 129 | 67 | verdict | na | na | `135-path-time-positioning-analyze-r2-a2-a2-r2-f001.verdict.json` |

- **判死边界读数 1 — elapsed_s**：8 行范围 **47–210s**，全部 `requested_wall_clock_s=720` 内（最大 210s = `a3-F003`，余量 510s）；无超时/判死。
- **判死边界读数 2 — events_since_last_verdict**：8 行范围 **49–90**（最小 49 = `a1-F001`/`a3-F004`，最大 90 = `a3-F003`）；无零事件/停滞。
- 8 行全部 `result=verdict`、`cause=na`、`fallback_line=na` → **无判死 / 无回退**。每行 `evidence_ptr` 指向上述状态目录 verdict 文件。

### 3.3 Validator evidence boundaries（逐字，按 calibrated §5.5）

#### `a1-F001` — verdict `pass` · `135-path-time-positioning-analyze-a1-a1-f001.verdict.json`

- **check**: `a1-F001-independent-reread` · **result**: `confirm` · **severity_after**: `HIGH`
- **evidence_supported** (verbatim): All cited clauses verified verbatim in requirements.md: FR-006:248 ('format MUST 只接受规范时间组件并拒绝缩写提交、大写/混合大小写十六进制、HEAD/branch/tag、非法路径或非法锚点（分别归 invalid-locator / unsafe-path，退出 1）'), FR-009:251 ('format 对非规范时间组件、非法路径或非法锚点的拒绝分别落 invalid-locator/unsafe-path'), SC-003:392 ('format 拒绝非规范时间/非法路径/非法锚点并归 invalid-locator/unsafe-path'), Clarifications:454 ('拒绝缩写/可变 ref/大写十六进制（invalid-locator）与非法路径/锚点（unsafe-path）') and :458 (same mapping). FR-008:250 defines unsafe-path solely as decoded-path normalization/containment violations ('绝对路径、前导 /、前导 ./、./.. 段、空段、尾斜杠、反斜杠形态、NUL/控制字符等') with no anchor clause, while its invalid-locator list contains anchor syntax violations (未知锚点种类、缺 =、多个锚点、空锚点值) plus only 'format 收到的非规范时间组件'; FR-005:247 assigns anchor syntax violations to invalid-locator and non-empty semantic/unique-hit failures to anchor-unresolvable; FR-008:250 likewise defines anchor-unresolvable for syntax-legal anchors. CHK013 at checklists/requirements-quality-2026-12-22.md:39 is an unchecked open item describing the same parse-vs-format asymmetry, and :104 lists it among open findings. Propagation into plan/contracts/tasks is also present read-only: plan.md:51 PA6, C-27 grammar-and-anchors.contract.md:33 maps illegal anchor (未知种类/空值/line 非 [1-9][0-9]*/symbol 非 ASCII 标识符) to unsafe-path, C-37 engine-interface.contract.md:17 places 'invalid canonical anchor' under unsafe-path templates, tasks.md:253 T022 repeats 'illegal path or illegal anchor -> unsafe-path'. No countervailing clause resolving the asymmetry was found in requirements.md (no action-dependent classification table or exception). Severity HIGH is not overstated: the contradiction sits in the normative closed result-category set and propagates to plan/contracts/tasks/guards, so no downgrade criterion applies (and it is not a constitution finding).
- **evidence_not_supported** (verbatim): The propagation_surface claim 'implementation + tests/fixtures' inherits the asymmetry is not observable at analyze stage: scripts/python/path-time-positioning.py and tests/contract/test_path_time_positioning_engine.py do not exist yet (ls errors), so downstream inheritance is a projection from plan/contracts/tasks only. FR-008 itself does not explicitly assign 'format' illegal anchor to any category; the 'same predicate falls into two mutually exclusive closed categories' statement is an implication of combining FR-006/FR-009/SC-003/Clarifications with FR-008's closed definitions and FR-005's parse mapping, not a single verbatim assertion. Minor labeling inaccuracy: Clarifications cited as 'Q/A 3/7' correspond to lines 454/458 (3rd and 7th bullets, Q3/Q7), content matches. The choice between remediation options (a) vs (b), and any plan/contract/fixture edits (including plan_constraint minor-vs-substantive classification of C-27/C-37/plan PA6 changes), are beyond the cited evidence and not determined by this validation.

#### `a1-F002` — verdict `pass` · `135-path-time-positioning-analyze-a1-a1-f002.verdict.json`

- **check**: `a1-F002-check-1` · **result**: `confirm` · **severity_after**: `HIGH`
- **evidence_supported** (verbatim): 被引行号与原文全部命中且逐字相符：requirements.md:247(FR-005)「结构化输入只提供内容标识而无空间+时间组件时不构成定位（按 `invalid-locator` 拒绝）」；:250(FR-008) 的 `invalid-locator` 定义明确列入「仅含内容标识而无空间+时间组件的输入」，同条末尾又规定「畸形结构化输入与格式非法内容标识不走结果类别而按输入错误退出 2」；:251(FR-009) 把 `invalid-locator` 归入退出 1 的定位符级失败、把「畸形结构化输入含格式非法内容标识」归入退出 2；:229(Edge Cases)、:341(A-08)、:460(Clarifications) 重复同一 invalid-locator 归类。另一方面，requirements.md:248(FR-006) 规定结构化字段形态为「必填时间组件与路径字段，可选单一锚点对象……可选内容标识字段」，:338(A-05) 复述「结构化等价字段形态并存（必填时间+路径、可选锚点、可选独立内容标识）」。全篇检索确认「畸形结构化输入」没有任何封闭定义（仅出现于退出 2 语境：:249 FR-007 format、:250 FR-008 尾句、:251 FR-009、:342 A-09、:392 SC-003、:458 Clarifications，加上 :229/:247 的「格式非法内容标识属结构化输入错误退出 2」），因此「仅含内容标识（缺必填时间+路径字段）」的结构化输入在显式 invalid-locator 归类与未定义的「畸形结构化输入」退出 2 之间确有未封口的归类/退出码重叠（1 vs 2）。checklists/requirements-quality-2026-12-22.md:64(CHK026) 正是以开放问题形式提出「whether content-identity-only structured input is the `invalid-locator` (exit 1) exception rather than malformed-structured-input (exit 2)」，佐证该边界未被现有需求闭合。severity 依据 detection-and-severity.md「Duplicate or conflicting requirement」→ HIGH，且 propagation_surface 非 none（plan → contracts → tasks → implementation + tests/fixtures），无 MEDIUM 封顶；不涉及宪法冲突，不触发不得降级条款。
- **evidence_not_supported** (verbatim): claim 中「FR-006 规定必填字段 → 缺必填字段即落入 FR-008/FR-009 的『畸形结构化输入…退出 2』」属于推论而非原文直接规则：requirements.md 从未写明「缺必填字段 = 畸形结构化输入」，也未定义「畸形结构化输入」的范围；若采取另一种合理读法（畸形仅指无法解析/类型错/未知键等 schema 级错误），则 FR-005/FR-008/:229/:341/:460 的显式 invalid-locator 规则可作为特别规定压过一般条款而不产生直接矛盾，剩余缺陷只是术语边界欠指定——finding 本身也承认「需求未定义『畸形结构化输入』的封闭边界」，故「同一输入同时满足两条互斥归类」的强表述仅在把缺必填字段读入畸形结构化输入时成立。另：finding 的 evidence 行列举的 grep 命中「229, 247, 250, 251, 460」准确但不完整，复算同一模式还命中 requirements.md:342(A-09)、:392(SC-003)、:458(Clarifications)（同属退出 2 语境，进一步佐证歧义而非矛盾）；被校验 finding 未引用这些行，但不影响 claim。下游传播面（plan.md → contracts → tasks.md → implementation + tests/fixtures / SC-003 fixture 行为）在本只读验证的读域内不可观察——本阶段在读工件仅为 requirements.md 与 checklist，传播面属于预测而非已核实内容；severity 系按检测与严重度规则推导，后续 plan/contracts 是否实际继承该歧义未验证。

#### `a1-F003` — verdict `pass` · `135-path-time-positioning-analyze-a1-a1-f003.verdict.json`

- **check**: `a1-F003-check-1` · **result**: `confirm` · **severity_after**: `HIGH`
- **evidence_supported** (verbatim): requirements.md:248 (FR-006) defines accepted time variants as full lowercase hex commit ID (SHA-1 40 / SHA-256 64), unambiguous abbreviated commit ID (lowercase hex shorter than the current repository object format full ID), HEAD, branch, tag; :249 (FR-007) requires `parse` to preserve raw time text and disclose input category while not accessing any repository and not deciding ref/object/anchor resolvability; :252 (FR-010) closes the input categories (full-commit, abbreviated-commit, mutable-ref), binds full-ID length to repository object format (40/64) and abbreviated resolution to object-library uniqueness; :214 (Edge Case) states a full-ID-shaped hex whose length mismatches the repository object format (e.g., 40-hex in a SHA-256 repo) is `revision-unresolvable` with no fallback to abbreviation/ref; :391 (SC-002) says time variants are recognized and normalized 'at parsing/resolution time' (解析时归一化); checklist line 56 (CHK021) records exactly the unresolved question of how repo-less `parse` categorises 40- vs 64-hex IDs. Re-read of plan/contracts shows the gap was NOT closed downstream: contracts/grammar-and-anchors.contract.md:17 (C-19) still defines abbreviated-commit relative to current repo object format, :19 (C-20) reads object format via read-only Git query, :31 (C-26) requires `parse` to return `input_category` with no repository access and specifies no lexical classification rule; plan.md:353 (F-5) lists the closed token set; data-model.md:18,49 leave `input_category` definition repo-relative; tasks.md:251-252 carry the same unresolved wording into T020/T021. Absence of a lexical parse classification rule confirmed by grep: `输入类别` occurs only in FR-007/FR-010/SC-004/A-06/A-09/FR-019/T-notes and never gives parse-time lexical mapping for 40/64/41-63 hex or hex-shaped branch names. Severity HIGH is consistent with the rubric ('untestable acceptance criterion' / conflicting requirements with propagation_surface plan -> contracts -> tasks -> implementation + tests/fixtures; not a constitution finding, no downgrade).
- **evidence_not_supported** (verbatim): The SC-002 '解析时归一化' wording-mix subclaim is weaker than stated: in requirements.md the Chinese term 解析 is used for the `resolve` action (FR-010:252 '解析 MUST 将任一可接受输入归一化'; FR-007:249 resolve '归一化解析结果'), so SC-002's normalization can be read as resolve-time normalization owned by FR-010/SC-004 rather than a parse obligation; the ambiguity is terminological, not a demonstrated contradiction. The finding's concrete examples (40-hex in SHA-256 repo, 64-hex in SHA-1 repo, hex-shaped branch name) are inferred edge cases rather than explicit requirements statements, and the finding's artifact list names `checklists/requirements.md` without a line citation (the cited CHK021 is actually in checklists/requirements-quality-2026-12-22.md:56). Actual downstream implementation and test/fixture behavior cannot be observed at analyze stage because no engine/tests exist yet; only the plan/contracts/tasks text was observable and it confirms the gap persists.

#### `a3-F001` — verdict `pass` · `135-path-time-positioning-analyze-a3-a3-f001.verdict.json`

- **check**: `verify-a3-F001` · **result**: `confirm` · **severity_after**: `HIGH`
- **evidence_supported** (verbatim): tasks.md's explicit [blockedBy:] graph omits real phase prerequisites and contradicts its own narrative and critical sequencing rules. Recomputed transitive closures: T084 ([blockedBy: T083]) has exactly 48 prerequisite tasks and misses T001-T003, T016, T017, T021-T045 (all 25 engine-chain rows incl. T040/T041/T045), T049-T053; T082 ([blockedBy: T075,T077,T081]) has closure 41 and does not depend on T012 or T021-T045, while its L354 text requires tampering shared/declarations/facts/path-time-positioning.yaml (authored at T012) and running the engine --action parse (implemented T021-T044) plus all 6 guard modules; T085 ([blockedBy: T084,T045]) has closure 72 and misses T001-T003, T016, T017, T023, T024, T049-T053; no task row in the 90-row file has a blockedBy edge to T001-T003 (only the format-example line 135 carries placeholder T001,T002). Narrative L378 states T011 depends on T010 and T012 on T011 with 'BLOCKS all implementation edits from T012 onward' and L215 states any owner-doc/engine/wiring/re-pin edit from T012 onward MUST NOT precede T010 red run and T011 baseline freeze, yet T013 has [blockedBy: T010] only (L233); L380 says Phase 4 depends on T015 and T012 yet T018's chain omits T012/T011; L384 says Phase 8 US6 depends on T048 and T012 yet T054-T077 depend only on T048's chain (which lacks T012/T011); L385 says Phase 9 depends on all prior story phases yet T085's closure omits US1/US2/US5 verification rows T017, T023, T024, T049-T053 and Setup T001-T003; L401 says 'Story complete before moving to next priority'. Thus the explicit graph allows verification/closure tasks to be scheduled before prerequisites in contradiction to the prose dependencies. HIGH severity is supported by the propagation surface into implementation execution order and stage gates (mutation drills, quickstart, Completion Gate), not capped (surface is not none) and not a constitution finding.
- **evidence_not_supported** (verbatim): Two evidence-detail inaccuracies do not overturn the claim: (1) the literal command `grep -oE '\[blockedBy: [^]]*\]' tasks.md | grep -c 'T001\|T002\|T003'` returns 2, not 0, because format-example line 135 contains the placeholder [blockedBy: T001,T002] twice; the substantive fact (zero task rows depend on T001-T003) holds; (2) the parenthetical attaching '含 T012 事实' to T084's missing prerequisites is inaccurate because T012 IS in T084's transitive closure via T078/T079/T080 ([blockedBy: T012]); T012 is absent only from T082's closure as separately stated. Also, the claim that these tasks 'can start before' prerequisites is established only for the explicit [blockedBy:] graph; the standard implement-feature carrier also enforces 'Phase-by-phase; complete each before next' and phase/topological ordering (SKILL.md L122-L134; tasks-template.md L123 'Tasks without the tag follow phase order only'), so actual out-of-order execution under that carrier could not be observed and is not demonstrated; the finding's severity is therefore based on the graph-vs-narrative contradiction and downstream graph-driven dispatch/gate surfaces, not on an observed runtime failure.

#### `a3-F002` — verdict `pass` · `135-path-time-positioning-analyze-a3-a3-f002.verdict.json`

- **check**: `a3-F002-check-1` · **result**: `confirm` · **severity_after**: `HIGH`
- **evidence_supported** (verbatim): C-04 (positioning-semantics.contract.md L15) and C-61 (declaration-and-wiring.contract.md L33) require the glossary entry to land at implement wrap-up via the existing glossary protocol with origin=auto/status=proposed, bilingual, pointing to [[STR-001]], not merged with Pinning/Anchor/History/Memory, no closed-set copy; DoD-7 (tasks.md L25) and T087 (tasks.md L366) name .specify/glossary.md as the write target. Recompute confirms Plan-Derived Coverage (tasks.md L47-L126) has 80 rows (rows 1-74 expected-artifact, rows 75-80 affected-pinned-test) with 0 'glossary' hits; plan.md Expected Artifact Set has 74 members with 0 'glossary' hits; frozen eas-snapshot-366986a26.txt (member_count: 74, list_sha256 758415ad...) contains no .specify/glossary.md and no docs/ path. T088 (tasks.md L367) enumerates allowed-delta as exactly four classes: EAS snapshot members, spec-subtree evidence class, stage wrap-up records, declared existing-guard updates. SC-010 (requirements.md L399) defines the allowed-delta set as a closed formula: frozen EAS members union spec-subtree evidence class (paths under .specify/specs/135-path-time-positioning/: test-evidence/, notes/, checklists/, checkpoints/, journal.md, verification.md, coverage-baseline.txt, requirements.md) union stage wrap-up records (new session/feedback/exec-quant/retention closeout files from a stage) union declared existing-guard updates (plan-named dated guard updates only). .specify/glossary.md is a tracked pre-existing project-wide file (confirmed via git ls-files) that belongs to none of the four classes, and glossary-utils.py L36 targets .specify/glossary.md; therefore a T087-mandated glossary edit would appear in git diff --name-only <base> outside the allowed-delta set, against SC-010's requirement that out-of-set paths equal 0. The secondary note holds structurally too: C-14 (positioning-semantics.contract.md L35) anticipates no docs/ change, but if implement evidence required a docs/ record, docs/ is absent from the EAS snapshot and from all four allowed-delta classes.
- **evidence_not_supported** (verbatim): The asserted runtime consequence that SC-010 scope closure '会把强制改动判为越界' is a forward-looking design-time inference: implement has not executed, so no actual T088 scope-closure reading or SC-010 verdict for .specify/glossary.md exists to observe; only the static classification formula and the task/contract obligations are directly verifiable. The docs-sync branch of the claim is conditional/hypothetical (C-14's expected conclusion is '无需记录', no docs/ change required). The choice of remediation locus (amend EAS/plan vs SC-010/requirements vs T088, noting the EAS snapshot is frozen at plan commit 366986a26 and does not follow later plan.md edits) is not determined by the cited evidence.

#### `a3-F003` — verdict `pass` · `135-path-time-positioning-analyze-a3-a3-f003.verdict.json`

- **check**: `a3-F003-check-1` · **result**: `downgrade` · **severity_after**: `LOW`
- **evidence_supported** (verbatim): 所引条款文字属实：C-28（grammar-and-anchors.contract.md:35）确有“单条判定顺序固定为语法/路径安全 → 仓时解析 → 路径存在/对象类型 → 锚点 → 内容标识，失败取首个类别”且该句未重述仓库上下文校验前置；C-31（:41）确有“多值冲突优先级 MUST 为 2 > 1 > 0”；C-45（engine-interface.contract.md:33）确有“解析顺序 MUST 为：usage/选项矩阵 → 事实加载 → 结构化输入形状校验 → 仓库上下文校验（not-a-git-repo/unreadable exit 2 优先）→ … → 逐条定位符判定”；C-46（:35）确有“环境错误 MUST 在逐条定位符判定之前发生”。T025（tasks.md:265）复述 C-28 的无前置限定顺序，T036/T037（:277/:278）复述 C-45/C-46 的全局顺序；C-28 的“单条判定”五项全部是定位符级阶段（语法/路径安全、仓时解析、路径存在/对象类型、锚点、内容标识），可嵌套于 C-45 末段“逐条定位符判定”之内。
- **evidence_not_supported** (verbatim): 不支持“两套顺序给出不同退出码与结果类别”的断言：C-45 明确把仓库上下文校验放在逐条定位符判定之前并标注“exit 2 优先”，C-46 明确环境错误先于逐条定位符判定，C-31 与 FR-009 规定冲突优先级 2>1>0，故 `--action resolve --locator "no-colon" --repo /non-git` 在完整条款集下唯一预期结果为 not-a-git-repo（exit 2）；C-28 的“失败取首个类别”仅约束该条款列出的五类定位符级失败，并未规定语法检查先于全局仓库上下文校验。因此该 finding 将一个措辞范围缺口夸大为 HIGH 级行为矛盾与分歧退出码/结果类别。另：实际守卫断言当前不可观察（tests/contract/test_path_time_positioning_engine.py 与 scripts/python/path-time-positioning.py 均不存在，T006/T036/T037/T041 未勾选），下游守卫分歧仅为推断。

#### `a3-F004` — verdict `pass` · `135-path-time-positioning-analyze-a3-a3-f004.verdict.json`

- **check**: `a3-F004-recheck` · **result**: `confirm` · **severity_after**: `HIGH`
- **evidence_supported** (verbatim): GATE-6 (tasks.md L39) literally requires that 'the T001 pre-write reading and the T088 scope-closure record contain a python3 .specify/scripts/python/gitignore-gate.py check-ignore verdict for each first-written scratch/runtime path (or intended-deliverable classification for notes//test-evidence/)'. T001 (L205) records only 'the Gitignore Discipline check-ignore reading for the notes path' plus the baseline-path pointer; it does not cover .specify/.tmp/. T082 (L354) directs two mutation-drill backups into .specify/.tmp/ and T085 (L364) directs real temporary fixtures under .specify/.tmp/ (or pytest tmp_path), neither asking for any check-ignore reading. T088 (L367) performs only the gitignore-gate.py classify reading for staging/commit candidate sets into test-evidence/scope-closure.txt, with no scratch check-ignore record. A grep of tasks.md for check-ignore/gitignore/.tmp/ finds no other task assigning a check-ignore record for .specify/.tmp/; Format L141 states the pre-write check-ignore obligation but assigns no record carrier. .specify/.tmp/ is a repo-internal scratch path (ignored at .specify/.gitignore:30 '.tmp/'; gitignore-gate.py check-ignore .specify/.tmp/backup.md returns verdict ignored, rc 0), so it falls under GATE-6's 'each first-written scratch/runtime path' language. The coverage gap between GATE-6's designated carriers (T001/T088) and any task producing the required verdict is substantiated; severity HIGH follows the verification-gate propagation surface (detection-and-severity.md Containment claims: a claim backing a verification gate is HIGH).
- **evidence_not_supported** (verbatim): The claim that implementation will in fact fail GATE-6 or leave a non-compliant record is prospective: tasks are not yet executed and no missing evidence file exists yet. The validator could not determine from the artifacts whether a reader would treat the sanctioned root .specify/.tmp/ as pre-exempt from per-path check-ignore recording (GATE-6's literal wording says otherwise). Whether tasks beyond T082/T085/L470 will also first-write scratch paths at implement time is not established; and 'first write' ordering relative to prior loop activity in the worktree cannot be fully verified from tasks.md alone.

#### `a2-R2-F001` — verdict `pass` · `135-path-time-positioning-analyze-r2-a2-a2-r2-f001.verdict.json`

- **check**: `check-1` · **result**: `downgrade` · **severity_after**: `MEDIUM`
- **evidence_supported** (verbatim): 所引文字逐字属实：data-model.md:19 与 research.md:34 均写「`abbreviated-commit` = ≥4 位且非 40/64 位小写 hex」，且 quickstart.md:106-110（S-4）钉住 `HEAD:src/app.py` 的 resolve 期望 `input_category: "mutable-ref"`；plan.md:51（PA6）仅列三个类别名并声明「按 FR-006 无仓库词法规则披露」；git show ffc1b5f42 证实该 shorthand 由 repair-r1 新写入 data-model.md/research.md（并同步于契约 C-19/C-26 的同一 shorthand）。若把「非」理解为作用于整个「40/64 位小写 hex」短语，则长度 ≥4 且非 40/64 位小写 hex 的 token（含 4 字符 `HEAD`、branch/tag 名、大写/混合大小写 hex）会满足 abbreviated-commit 谓词，与同句「含大写/混合大小写 hex」的 mutable-ref 分支、E-03 尾句「大写/混合大小写十六进制不属提交 ID 类」及 S-4 的 `input_category: "mutable-ref"` 冲突；该 shorthand 确未显式写出「小写 hex 形状」约束，存在可导致实现误读的措辞歧义，收紧谓词的 fix 方向正确。
- **evidence_not_supported** (verbatim): finding 将「同一谓词被两条子句分入两个封闭成员」表述为既成的封闭集分类冲突，但该短语存在更自然且与相邻分支并列的读法：与前一分支「恰 40/64 位小写 hex」共享核心词「小写 hex」，即「小写 hex：长度 ≥4 且非 40/64 位」；此读法下 `HEAD`、branch/tag 名、大写/混合大小写 hex 均不属「小写 hex」，不落入 abbreviated-commit，与 mutable-ref 分支无重叠。且 requirements.md:248（FR-006）已无歧义定义「`abbreviated-commit` 形状 = 长度 ≥4 且非 40/64 位的小写 ASCII 十六进制」，contracts/grammar-and-anchors.contract.md:17（C-19 首句）亦明确「缩写提交 ID 形状（长度 ≥4 且非 40/64 位的小写十六进制）」，同句与 C-19/C-20/C-26 均明确大写/混合大小写 hex 不属提交 ID 类、按 mutable-ref 候选处理；plan.md:51（PA6）明确回指 FR-006，不是独立冲突源。因此本项实为数据模型/研究/契约 shorthand 的措辞歧义（underspecified wording），而非跨工件实质需求冲突，HIGH 定级夸大，建议降为 MEDIUM；另外实现行为在 plan 阶段尚未落地、不可观察（引擎与守卫测试未实现）。

## 4. 开放 M/L 残留清单 / residue 行（转入 implement 关注）

**终态开放 M/L = 31 条（20 MEDIUM / 11 LOW）** = 21 条 R1 carried open residue（a1 6 / a2 8 / a3 7，按 `r2-a*-findings.md` carried/residue 表复算）+ 10 条 R2 新 M/L（a1 4 / a2 3 / a3 3；含降级后的 `a2-R2-F001` MEDIUM）。**全部 disposition = `deferred`**（理由：analyze 门仅 CRITICAL/HIGH 阻挡；M/L 不阻断门，转 implement 关注）；**无 `rejected`**；已 `fixed` 项不重复计入（`a1-F001`–`F004`、`a3-F001`、`a3-F002`、`a3-F004`、`a3-F005`）。

### 4.1 逐轮逐包 M/L 计数（原始检测 → 终态开放）

| 轮次 · 包 | 原始 C/H/M/L（合计） | 已闭合（fixed） | 终态开放 M/L（deferred） | 复算说明 |
|---|---|---|---|---|
| R1 · a1 | 0/3/5/2 (10) | 4（`a1-F001`–`a1-F003` H + `a1-F004` M） | 6 = M4 / L2 | residue `a1-F005`–`F008`（M）×4、`a1-F009`–`F010`（L）×2 |
| R1 · a2 | 0/0/4/4 (8) | 0 | 8 = M4 / L4 | 全部 `a2-F001`–`F008` deferred |
| R1 · a3 | 0/4/6/1 (11) | 4（`a3-F001`、`a3-F002`、`a3-F004` H + `a3-F005` M） | 7 = M5 / L2 | `a3-F003` 经 R1 验证降级 HIGH→LOW（计 1 LOW）；`a3-F006`–`F010`（M）×5、`a3-F011`（L）×1 |
| R1 合计 | 0/7/15/7 (29) | 8（6 confirmed HIGH + 2 MEDIUM） | **21 = M13 / L8** | carried residue 行见 `r2-a1/a2/a3-findings.md` residue 表 |
| R2 · r2-a1 | 0/0/2/2 (4) | 0 | 4 = M2 / L2 | `a1-R2-F001`/`F002`（M）、`a1-R2-F003`/`F004`（L） |
| R2 · r2-a2 | 0/1/1/1 (3) | 0 | 3 = M2 / L1 | `a2-R2-F001` 经 R2 验证降级 HIGH→MEDIUM + `a2-R2-F002`（M）、`a2-R2-F003`（L） |
| R2 · r2-a3 | 0/0/3/0 (3) | 0 | 3 = M3 / L0 | `a3-R2-F001`–`F003`（M） |
| R2 合计 | 0/1/6/3 (10) | 0 | **10 = M7 / L3** | R2 新增经确认 C/H = 0（唯一 raw H 已降级） |
| **总计** | **0/8/21/10 (39)** | **8** | **31 = M20 / L11** | carried 21 + new 10；无重复计入；无 rejected |

**逐包终态开放 M/L 小计**：a1 = **10**（M6 / L4：carried 6 + new 4）；a2 = **11**（M6 / L5：carried 8 + new 3）；a3 = **10**（M8 / L2：carried 7 + new 3）。

### 4.2 终态开放 M/L residue 行（31 条；`disposition=deferred`；按包 → id 字典序）

| finding_id | severity_now | 来源 | 开放位置 / 一句话（不复制全文；明细见 findings 文件与 `repair-r1.md:83`） |
|---|---|---|---|
| `a1-F005` | MEDIUM | R1 residue | `requirements.md:213,250,254,347` — 控制字符/反斜杠形态未量化、开放「等」枚举与 Edge `:213` 的 `.` 段漏列 |
| `a1-F006` | MEDIUM | R1 residue | `requirements.md:249,262,392,396,419` — 「自身条件表」张力与事实加载仓库未定 |
| `a1-F007` | MEDIUM | R1 residue | `requirements.md:216` vs `:248,:252` — Edge 拒绝 `rev:path` 组合与 `<accepted-time>:<path>` 合法输入冲突 |
| `a1-F008` | MEDIUM | R1 residue | `requirements.md:249,251,392` — 批量 `check` 在退出 2 环境/输入错误下的逐项输出与检查次序未定 |
| `a1-F009` | LOW | R1 residue | `requirements.md:246,257,272-284,292-305` — FR-004/FR-014 枚举与 13/14 行表映射未明示 |
| `a1-F010` | LOW | R1 residue | `requirements.md:399,412; features/135-path-time-positioning.md:71; checklists/requirements.md:18` — `eas-snapshot-<sha>` 占位未绑定 |
| `a1-R2-F001` | MEDIUM | R2 new | `requirements.md:124,133` — US-2 叙事与验收场景 2 仍把「识别并归一化」合在「解析」上 |
| `a1-R2-F002` | MEDIUM | R2 new | `requirements.md:229,247,251,341,342,392` — 内容标识-only 具名例外的动作作用域（`format` 退出 1 vs 2）未限定 |
| `a1-R2-F003` | LOW | R2 new | `requirements.md:248,252,214,391,393,264,348` — 大写/混合大小写 hex 归类已定义但 SC-002/SC-004 与 FR-021 夹具未覆盖 |
| `a1-R2-F004` | LOW | R2 new | `requirements.md:376` — EP-002 Evidence 单元截断、括号未闭合 |
| `a2-F001` | MEDIUM | R1 residue | `plan.md:446,447,450` vs `research.md:16,19,20,21,26` — Execution Premises 证据锚点漂移（EP-002/003/006 无源） |
| `a2-F002` | MEDIUM | R1 residue | `research.md:45,22`; `plan.md:18,503` — R-08/C-54「代理模板实测排除」所引 M-11 不含该实测 |
| `a2-F003` | MEDIUM | R1 residue | `plan.md:42` — Scale/Scope 仍声明退役的 `templates → .specify/templates` 投影且计数漏 1 项 scripts 镜像（50 vs 51） |
| `a2-F004` | MEDIUM | R1 residue | `data-model.md:72` — E-12 变异演练下限「至少一次」与 plan/R-10/SC-008「两项」不一致 |
| `a2-F005` | LOW | R1 residue | `plan.md:211,294,217-290,516` — EAS 未列 `test-evidence/` 制品却声明 `Omitted standard members: none` |
| `a2-F006` | LOW | R1 residue | `plan.md:315,337-343,345-351` — Fact Impact Sweep 的 token 覆盖不完整（F-3 漏 2/7 键，F-4 漏 2/11 结果类别） |
| `a2-F007` | LOW | R1 residue（部分修复） | `data-model.md:19,103,104`; `research.md:34` — 大写/混合 hex 归类已改但 V-01…V-28 仍无对应行 |
| `a2-F008` | LOW | R1 residue | `plan.md:29,79`, `research.md`, `data-model.md`, `quickstart.md`, `feature-ref.md` — 5 个设计制品均无显式 Readers / Reading scenario 声明 |
| `a2-R2-F001` | MEDIUM（validated: downgraded from HIGH） | R2 new | `data-model.md:19`; `research.md:34`; `plan.md:51` vs `quickstart.md:106-110`（S-4） — input_category 词法分段 shorthand 重叠（需收紧为小写 hex 形状） |
| `a2-R2-F002` | MEDIUM | R2 new | `data-model.md:109,111`（V-12/V-14） vs `:23`（E-04）/:114（V-17） — 未限定动作范围：`format` 非法 line/symbol 锚点同时落入 `anchor-unresolvable` 与 `invalid-locator` |
| `a2-R2-F003` | LOW | R2 new | `quickstart.md:67` — S-3 route (b) 条款括号漏列 C-19 与 C-46（示例自引） |
| `a3-F003` | LOW（validated: downgraded from HIGH） | R1 residue | `contracts/grammar-and-anchors.contract.md:35`（C-28）vs `contracts/engine-interface.contract.md:33,35`（C-45/C-46）; C-31 `:41` — 判定顺序措辞未重述仓库上下文前置 |
| `a3-F006` | MEDIUM | R1 residue | `tasks.md:50,64-65,130` vs `:207,281-282` — Plan-Derived Coverage owning-task 与任务行动作不一致（row 4 漏 T003；rows 18–19 多列 T040） |
| `a3-F007` | MEDIUM | R1 residue | C-51 `declaration-and-wiring.contract.md:13` vs C-53 `:17`; `tasks.md:326-328` vs `:330-344` — 共享 workflow 指针句双字面（带/不带 `.specify/`） |
| `a3-F008` | MEDIUM | R1 residue | `contracts/engine-interface.contract.md:15,17`（C-36/C-37/C-35）; `tasks.md:268-269` — 输出/诊断 schema 与非法参数值/组合模板未固定 |
| `a3-F009` | MEDIUM | R1 residue | `tasks.md:138,368,370` — 无任务审计 plan-owned 工件的 PLAN CONSTRAINT 实质差异；T088 allowed-delta 未隔离 EAS 内 plan-owned 成员 |
| `a3-F010` | MEDIUM | R1 residue | C-58 `declaration-and-wiring.contract.md:27`; `tasks.md:222-223,355,366,26` — T008/T009 无红 fixture 具名；DoD-8 mutation drill 记录未纳入 verification.md |
| `a3-F011` | LOW | R1 residue | `tasks.md:330` vs `:408` — T059 未标 `[P]` 与三者并行声明不一致 |
| `a3-R2-F001` | MEDIUM | R2 new | `tasks.md:311,314,315`（T049/T052/T053）vs `:282`（T040）/:326-344（T055–T072） — US5 验证行未依赖其被验证内容的写入任务 |
| `a3-R2-F002` | MEDIUM | R2 new | C-43 `contracts/engine-interface.contract.md:29` vs C-20 `grammar-and-anchors.contract.md:19`/C-32 `:43`/C-42 `:27` — 确定性来源未涵盖 refs/HEAD、索引、工作树；`tasks.md:276,296`（T034/T043）随之摇摆 |
| `a3-R2-F003` | MEDIUM | R2 new | C-14 `positioning-semantics.contract.md:35`; C-61 `declaration-and-wiring.contract.md:33`; `tasks.md:26,132,367,368`（DoD-8/T087/T088） — docs-sync 条件分支落点不在 T088 allowed-delta/DoD-8 具名类别 |

**残留类别计数（复算）**：inconsistency 14 · ambiguity 5 · coverage gap 5 · underspecification 4 · traceability 3（合计 31）；严重级 MEDIUM 20 / LOW 11；**CRITICAL 0 / HIGH 0**。**disposition=deferred 理由**：analyze 门判据仅统计 CRITICAL/HIGH（R2 新增经确认 C/H = 0；前轮 confirmed C/H unresolved/partial = 0），M/L 不阻断门；全部残留转 implement 关注，实施者可对照 §7 的优先建议处理。

## 5. 轮次记录字段（Round records）

- **R1 域（三个文件级互斥读域，首轮全量检测，无复用域）**：
  - a1 = `requirements.md`、`checklists/requirements.md`、`checklists/requirements-quality-2026-12-22.md`、`.specify/features.md`（135 行及表头/计数）、`.specify/features/135-path-time-positioning.md`；
  - a2 = `plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`；
  - a3 = 4 份 `contracts/*.contract.md`、`tasks.md`、`coverage-baseline.txt`、`.specify/constitution.md`。
- **R1 repair 触碰（repair-r1 `ffc1b5f42` + gates `0a553e14b` + workspace `af365be68`）**：触碰 **3/3 域** —
  - a1 域：`requirements.md`、`checklists/requirements-quality-2026-12-22.md`（tasks 行数 472→473 过期计数同步）、`.specify/features.md`（135 行 Last Updated）、`.specify/features/135-path-time-positioning.md`（Last Updated）；
  - a2 域：`plan.md`（PA6）、`research.md`（R-04）、`data-model.md`（E-03/E-04/E-06/V-08/V-17）；
  - a3 域：`contracts/grammar-and-anchors.contract.md`（C-19/C-20/C-25/C-26/C-27）、`contracts/engine-interface.contract.md`（C-37/C-39/C-45）、`tasks.md`（T001/T004–T009/T013/T018/T020–T022/T082/T085/T088 + DoD-8 + coverage note + Phase 叙述）；
  - 证据/快照：`test-evidence/{repair-r1.md, repair-r1-gates.txt, repair-r1-plan-edits.txt, repair-r1-sc010-allowed-delta.txt, workspace-repair-r1.json}`、`analyze/{a1,a2,a3}-findings.md`、`analyze.jsonl`（7 行 R1 verifier-dispatch）；5 条 `PLAN-EDIT` 声明全 `minor`（`audit-plan-changes.py`：`classification=declared`、`undeclared=false`、touched 5 plan-owned paths）。
- **R2 全量复跑原因**：repair-r1 触碰 **3/3 声明域**（> 半数遍历域）+ 修复跨制品类改变契约面（requirements FR-005…FR-010/SC-002/SC-003/SC-010、plan/research/data-model、contracts、tasks、checklists）→ incremental re-check 协议的 **full-rerun 强制条件成立**；R2 对 3 个域全量重检（非增量、非抽样）。
- **R2 复用声明**：**无 untouched-domain 复用**（3/3 域均被触碰并全量重检）；**reused domains = 空集（∅）**，无声明路径哈希复用。
- **R2 touched-loci 集（repair-r1 触碰点及其一跳邻域）**：requirements —— FR-005/FR-006/FR-007/FR-008/FR-009/FR-010、SC-002/SC-003/SC-010（含 Source）、Edge Cases `:214/:229/:235`、A-05/A-06/A-08/A-09、Clarifications Q/A 3/6/7/9，及一跳邻域 US-2 `:124/:133`、EP-002 `:376`；plan —— PA6 `:51`（及 EP-002/003/006 证据锚点复读）；research —— R-04 `:34`；data-model —— E-03/E-04/E-06/V-08/V-17（及 V-12/V-14 复读）；contracts —— grammar-and-anchors C-19/C-20/C-25/C-26/C-27、engine-interface C-37/C-39/C-45（及 C-28/C-31/C-36/C-43 复读）；tasks —— T001/T004–T009/T013/T018/T020–T022/T082/T085/T088、DoD-8、Plan-Derived Coverage allowed-delta note、Phase 2/3/8 叙述（及 T049/T052/T053 复读）；checklists —— `requirements-quality-2026-12-22.md` tasks 行数；quickstart —— S-3/S-4 复读（未被改动）；feature-ref —— 未改动。
- **R2 域**：与 R1 相同的三个文件级互斥读域，并各自附加 R1 findings 与 repair 记录（r2-a1 另读 `a1-findings.md`、`repair-r1.md`；r2-a2 另读 `a2-findings.md`；r2-a3 另读 `a3-findings.md`）。
- **R2 carried disposition（逐项复算）**：a1 **fixed 4**（`a1-F001`、`a1-F002`、`a1-F003`、`a1-F004`）/ **deferred 6**（`a1-F005`–`F010`）/ **rejected 0**；a2 **fixed 0** / **deferred 8**（`a2-F001`–`F008`）/ **rejected 0**；a3 **fixed 4**（`a3-F001`、`a3-F002`、`a3-F004`、`a3-F005`）/ **deferred 7**（`a3-F003`、`a3-F006`–`F011`）/ **rejected 0**；**合计 fixed 8 / deferred 21 / rejected 0**。
- **residue 计数（逐项复算）**：carried residue **21**（a1 6：M4/L2；a2 8：M4/L4；a3 7：M5/L2；合计 M13/L8）+ R2 new M/L **10**（a1 4：M2/L2；a2 3：M2/L1；a3 3：M3/L0；合计 M7/L3）= **31 条开放 M/L（20 M / 11 L）**。
- **R2 全量机械复核（a3，通过项）**：62 条款 C-01…C-62 各恰一次（14+19+15+14），条款尾标与追溯表逐行一致，并集 FR-001…FR-023（23）与 SC-001…SC-010（10）；`tasks.md` 90 任务 T001…T090 连续、62 `[green:]` 无重复、28 `[P]` 写域互斥、`[blockedBy:]` 全部指向更早任务且无环、T090 closure 覆盖全部 89 更早任务、80 覆盖行 owning task 存在、GATE 6 / DoD 10 / 6 US 相位、23 FR / 10 SC 均出现在承载行、GATE-1 与 T011 同名 24 测试模块；`coverage-baseline.txt` 787 行 / `LC_ALL=C sort -c` clean / 排除 135；宪法 v1.23.0 26 原则无 CRITICAL 冲突；repair-r1 未引入依赖环、green 点丢失或新 CRITICAL/HIGH。

## 6. 报告面：Coverage / Feature Linkage / Constitution / Metrics

### 6.1 Coverage Summary

| 维度 | 读数（复算） | 判定 |
|---|---|---|
| **FR 覆盖** | **23/23**（FR-001…FR-023；每条有 MUST 判据、被至少一条 SC 引用、出现在验收任务承载行） | 100% |
| **SC 覆盖** | **10/10**（SC-001…SC-010；`Path: final` 6 / `supporting` 4；Measurement Sources 10/10） | 100% |
| **契约条款** | **62/62**（C-01…C-62 各恰一次：positioning-semantics 14 / grammar-and-anchors 19 / engine-interface 15 / declaration-and-wiring 14；条款尾标与追溯表逐行一致；并集 FR 23/23 + SC 10/10） | 一致 |
| **Tasks / 覆盖行** | **90/90**（T001…T090；`[green:]` 62 条款各唯一；Plan-Derived Coverage 80 行 = 74 EAS + 6 affected-pinned-test；GATE-1…GATE-6 = 6；DoD-1…DoD-10 = 10；6 US 相位；28 `[P]` 写域互斥；`[blockedBy:]` 无环，T090 closure 89/90） | 通过 |
| **EAS 成员** | **74 成员** = 11 standard-spec-stage + 51 feature-delivery + 10 pinned-test + 2 lifecycle-target；冻结快照 `test-evidence/eas-snapshot-366986a26.txt`（`list_sha256 758415ad484580784f364f83856a526a263cdfdff403cccbafcb9fc0c50837b9`）未改写 | 一致 |
| **coverage-baseline** | **787 行**（2 header + 785 names；base-sha `fac9960e4413`；排除 135；`LC_ALL=C sort -c` clean）；`account-clause-coverage.py` status ok（claimed 62 / FR 23/23 / FR uncovered 0 / uncovered beyond baseline 0，`[clause-unparsable]` 103 为全语料基线项） | 通过 |
| **需求与设计结构（实测）** | FR 23 / SC 10 / 6 US / 27 验收场景 / 26 Edge Cases / A-01…A-17（17）/ RS-001…RS-008（8）/ EP-001…EP-006（6；verified 5 / unverified 1〔EP-005〕）/ Open Questions 4（Q-01/Q-02 deferred；Q-03/Q-04 resolved）/ Clarifications 9 / Shared Strings 6 / 边界表 13 行 / 采用表 14 行 / 排除项 9 / Key Entities 8；data-model 12 E / 17 I / 28 V；quickstart S-1…S-9（9）；checklist 40 条 CHK001…CHK040（40/40 traceable，12 类高风险面，104 lines / 40 items / ratio 1.0） | 通过 |
| **确定性校验器（repair-r1 gates）** | `validate-requirements.py` status ok 0 error / 0 warning（462 lines / 33 definition rows / 6 shared strings）；`validate-checklist.py` status ok 0 error / 0 warning（104 lines / 40 items / 40 traceable / ratio 1.0）；`validate-tasks.py` PASS 0 error / 0 warning；`validate-decision-tensions.py` status ok 0 error / 0 warning（534 lines / 4 records）；`clause_extract.py` 4 files 62 clauses；`flow-class-check.py` `execution` / `-` / `source=declaration`；verbatim 114 chars / 306 bytes / SHA-256 `ee0372b287d6eb3aa0614c32402ac2d2d6e0a94dca9cf07f16e71840c5c3a22d` | 通过 |
| **Checklist 账实** | 两份 checklist 均无 `[Gap]` 标签；旧 `checklists/requirements.md` 19 项全 `[x]`；dated 质量清单 40 条 `[ ]`（原始态）；**unchecked + unraised + undispositioned = 0** | 通过 |
| **analyze.jsonl** | **8 行 `row_type=verifier-dispatch`**（7 行 R1 + 1 行 R2；原样保留）+ 本阶段 append-only 追加 1 行 E3 `stage-status`（`stage=analyze`、`status=not-run-docs-only`、`evidence_ptr=test-evidence/analyze/merged-report.md`）= 9 行 | 通过 |
| **零发现声明边界（R2 新增经确认 C/H）** | **R2 新增经确认 CRITICAL/HIGH = 0** 是有证据的读数：R2 全量复跑覆盖 **3/3 域**（全量机械复核，非抽样）+ 1 条 raw HIGH 经独立验证 `downgrade→MEDIUM` + repair-r1 确定性门全绿（`repair-r1-gates.txt`）；该声明**仅**针对 R2 新增经确认 C/H，不等于整套制品无 finding（全轮 raw 39 条；开放 M/L 31 条） | 成立 |

### 6.2 Feature Linkage Summary

| 核对项 | 读数 | 判定 |
|---|---|---|
| Feature ID / Name | **135** / **Path-Time Positioning（文件路径的时空定位）**；`requirements.md` Related Feature、`.specify/features.md:144` 135 行、`.specify/features/135-path-time-positioning.md:4-5` 三处一致 | 一致 |
| 两注册载体 | `.specify/features.md:144`：Status **Planned**、Detail `.specify/features/135-path-time-positioning.md`、Spec Path `.specify/specs/135-path-time-positioning/requirements.md`、Last Updated 含 `analyze repair-r1` 注记；详情文件 line 6 **Status: Planned**、line 8 Last Updated 含同注记 | 一致 |
| 注册表计数 | `.specify/features.md:7` **Total Features: 128**；数据行 128、ID 唯一 128（最大 135）；135 行唯一 | 无漂移 |
| 生命周期 | analyze 不发起状态迁移；两载体保持 `Planned`（状态上限 `Planned`，不得 `Implemented`）；`requirements.md` `**Status**: Draft` 为作者标注（`:6-9` 注释声明非生命周期状态，权威在 features.md Status 列） | 一致（不构成漂移） |
| **Feature Linkage %** | in-domain 100%：FR 23/23→条款、SC 10/10→证据、62/62 条款覆盖、任务↔FR/SC 23/23 与 10/10、ID/Name/路径/状态绑定一致 | **100%**（in-domain） |

### 6.3 Constitution Alignment Issues

| 核对项 | 读数 |
|---|---|
| **终态开放 CRITICAL 宪法冲突** | **0 条**（全轮无 CRITICAL 宪法冲突；无开放原则违背级 finding） |
| 全原则扫描（26 条全扫） | a3 域对 `.specify/constitution.md`（v1.23.0）全量扫描 **26 条原则 I–XXVI**（R1 全扫 + R2 全量复跑再扫）：**0 confirmed conflicts**；honored 读数：IV（Tests Mode ON；T004–T010 红先、T082 变异演练）、VII（GATE-3/GATE-4/DoD-1/DoD-8/T086 SC 状态块）、IX（零新运行时/守护/依赖）、XIV（单一 owner/fact/engine；镜像生成）、XVI（fast-fail 条款随派发注入）、XXI（C-44 + T035 script interface）、XXV（C-01 Input 保真 + T003/T088）、XXVI（Gitignore 两检查点 / GATE-6 / T001/T082/T085/T088）；plan Constitution Check 26 行 = 25 Pass + 1 Partial（XIV，`plan.md:78`）↔ Complexity Tracking 唯一行 ↔ Decision Tension T-002 三处互指一致 |
| a1 / a2 域（pass D） | 宪法正文对 a1/a2 读域为 cross-domain，未作为判定依据；域内无宪法冲突 finding（a1 D pass 仅基于域内「既有约束」指针文本） |
| 结论 | **Constitution Alignment Issues（开放）= 0 条** |

### 6.4 Unmapped Tasks

- **Unmapped Tasks = 0**：90/90 任务行均有相位归属与验收锚；23/23 FR 与 10/10 SC 出现在任务承载行；62/62 条款各被唯一 `[green:]` 任务认领；`[blockedBy:]` 端点全部存在且无环（R2 复算 T090 closure = 89/90）；GATE-1 与 T011 同名 24 测试模块。
- Advisory（不造成未映射任务）：开放 M/L 中 `a3-F006`（Plan-Derived Coverage owning-task 集合）、`a3-F009`（plan-owned 审计缺失）、`a3-F010`（红 fixture/记录缺口）、`a3-R2-F001`（US5 验证前置依赖）等与任务/守卫覆盖相关，见 §4 / §7。

### 6.5 Systemic Observations

1. **Cluster A（measurement provenance，`a2-F001` + `a2-F002`，residue）**：research M-01…M-16 缺少被引用的环境/代理实测读数并锚点漂移；簇级观察，不提升任一单行严重级。
2. **Cluster B（scope/count drift，`a2-F003`–`a2-F007`，residue）**：叙述性摘要/次要表与权威表（Mirror Obligations、EAS、SC-008、E-08/V 表）存在局部漂移；均为 MEDIUM/LOW。
3. **Cluster C（repair-r1 introduced，`a2-R2-F001` + `a2-R2-F002`，new）**：词法分类 shorthand 重叠（唯一 raw HIGH，经验证降级 MEDIUM）与 V 表未限定动作的规则冲突；属修复面内部新引入，与 carried 集合分开计。
4. **需求文本边界与措辞簇（a1 residue + new）**：控制字符/反斜杠闭集（`a1-F005`）、FR-019 条件表/事实加载仓库（`a1-F006`）、Edge `rev:path`（`a1-F007`）、批量 `check` 退出 2 顺序（`a1-F008`）、US-2 措辞（`a1-R2-F001`）、内容标识例外动作限定（`a1-R2-F002`）等。
5. **tasks/契约残留簇（a3 residue + new）**：依赖图/验证前置（`a3-R2-F001`、`a3-F006`）、确定性来源（`a3-R2-F002`）、输出/诊断 schema（`a3-F008`）、红 fixture 与 mutation drill 记录（`a3-F010`）、docs-sync 允许差异（`a3-R2-F003`）、plan-owned 审计（`a3-F009`）。
6. **验证与修复轨迹**：R1 7 sent → 6 confirm HIGH + 1 downgrade LOW；repair-r1 6/6 confirmed HIGH 闭合（并同趟闭合 2 条 M：`a1-F004`、`a3-F005`）；R2 全量复跑新增 10 条（raw H1 降级 MEDIUM → 0 经确认 C/H）；**downgrade 率 2/8** 提示检测阶段对两处「措辞/范围缺口」定级偏高（`a3-F003`、`a2-R2-F001`）——修订建议：对仅涉及措辞而非行为/契约冲突的 finding 收紧 propagation-surface 定级依据（不吸收本次降级为检测准确）。

### 6.6 Metrics

- **Total Reqs**: 23 FR + 10 SC（6 final / 4 supporting），6 US / 27 验收场景 / 26 Edge Cases / 17 A / 8 RS / 6 EP / 4 Q / 9 Clarifications / 6 Shared Strings。
- **Tasks**: 90 行（T001…T090），9 相位（Setup 3 / Foundational 9 / US1 5 / US2 7 / US3 17 / US4 4 / US5 8 / US6 31 / Polish 6），62 `[green:]` claims，80 覆盖行，GATE 6，DoD 10，28 `[P]`。
- **Coverage %**: clauses 62/62（100%）；FR 23/23（100%）；SC 10/10（100%）；FR→clauses 23/23；SC→evidence 10/10；tasks FR 23/23、SC 10/10；EAS 74；coverage-baseline 787。
- **Feature Linkage %**: in-domain 100%（ID/Name/Status/路径/绑定一致；Total Features 128）。
- **Finding 总量（全轮 raw 新增）**: **39 条**（R1 29 / R2 10）→ **CRITICAL 0 / HIGH 8 / MEDIUM 21 / LOW 10**；类别：inconsistency 19 · ambiguity 6 · coverage gap 6 · underspecification 5 · traceability 3。
- **经确认 C/H**: **6 条**（全部 HIGH，均在 R1；confirm 6 / downgrade 2 / reject 0 across 8 sent）；6/6 已闭合（repair-r1）。**R2 新增经确认 C/H = 0**（1 raw HIGH 经独立验证 downgrade → MEDIUM）。
- **Carried dispositions（R1 29 条）**: fixed 8 / deferred 21 / rejected 0。
- **终态开放 M/L（31 条）类别计数**: inconsistency 14 · ambiguity 5 · coverage gap 5 · underspecification 4 · traceability 3；**CRITICAL 0 / HIGH 0**；MEDIUM 20 / LOW 11；全部 `deferred`。
- **Metrics（§6 报告面计数，终态开放读数）**: Ambiguity 5 · Duplication 0 · Inconsistency 14 · Critical 0（另 Coverage gap 5 · Underspecification 4 · Traceability 3）。
- **验证波**: R1 7 / 6 / 1 / 0；R2 1 / 0 / 1 / 0；**总计 sent 8 / confirm 6 / downgrade 2 / reject 0**（downgrade 率 2/8 = 25%；reject 率 0/8 = 0%）。
- **门读数**: R2 新增经确认 C/H = 0；前轮经确认 C/H unresolved/partial = 0 → **门判定 PASS**。
- **清单欠账**: 0（quality checklist `[Gap]` 0 条 → unchecked + unraised + undispositioned = 0）。
- **Rerun delta 摘要**: Resolved Since Last Run = **8**（`a1-F001`–`F004`、`a3-F001`、`a3-F002`、`a3-F004`、`a3-F005`）；New Since Last Run = **10**（raw C0/H1/M6/L3；经确认 C/H 0）；carried over：confirmed C/H 0 unresolved（6/6 fixed）· open M/L residue 21（deferred）· rejected 0；**终态开放 M/L residue 31**。

## 7. Residual suggestions for implement（仅建议；本归并者不修改任何规格制品）

> 以下为面向 implement 的关注项与指针（均来自 R2 carried 表与 R2 new findings）；修复归属 implement 或上游阶段，本归并者不自动编辑。analyze 门判定 PASS 不受 M/L 影响。

- **词法谓词收紧（`a2-R2-F001`，MEDIUM〔validated: downgraded from HIGH〕）**：将 `abbreviated-commit` 谓词收紧为「≥4 位小写 hex 且非 40/64 位完整 ID 形状」，明确大写/混合大小写 hex 单属 `mutable-ref`；同步 `data-model.md:19`（E-03）、`research.md:34`（R-04）、`plan.md:51`（PA6），并回核 `contracts/grammar-and-anchors.contract.md` C-19/C-20/C-26；validator 已确认 FR-006 `:248` 与 C-19 语义无歧义，避免过度重写。指针 `analyze/r2-a2-findings.md`。
- **V-12/V-14 动作限定（`a2-R2-F002`，MEDIUM）**：为 `data-model.md:109`（V-12）/`:111`（V-14）加动作范围限定（如「非 `format`」或注「`format` 见 V-17 / E-04」）；同表 V-13 一并核对动作边界。指针 `analyze/r2-a2-findings.md`。
- **US-2 措辞（`a1-R2-F001`，MEDIUM）**：`requirements.md:124`（US-2 叙事）与 `:133`（US-2 Acceptance Scenario 2）改为与封闭动作名一致（`parse` 识别并披露类别；`resolve`/`check` 归一化）。指针 `analyze/r2-a1-findings.md`。
- **内容标识例外动作限定（`a1-R2-F002`，MEDIUM）**：在 `requirements.md:229,247,251,341,342,392`（FR-005/FR-009/SC-003/Edge/A-08/A-09）统一加 `resolve` 限定或明文「仅 `resolve` 享此例外；任何 `format` 携带 `content_identity` 的输入均属畸形结构化输入（退出 2）」；明确 `check` 的结构化内容标识输入归类。指针 `analyze/r2-a1-findings.md`。
- **tasks 依赖（`a3-R2-F001`，MEDIUM）**：为 T049（及经 T049 继承的 T053）补 `T040` 依赖，或令 US5 写入/验证链经 US3 章节写入任务；将 T052 的 16 接线源扫描移至 US6 T055–T072 之后（或显式依赖），同步 `tasks.md` L384–L385 相位说明。指针 `analyze/r2-a3-findings.md`。
- **确定性来源（`a3-R2-F002`，MEDIUM）**：修订 C-43（`contracts/engine-interface.contract.md:29`）确定性来源为显式输入 + 引擎事实 + 目标仓只读状态（对象库、refs/HEAD、索引、工作树；与 C-32/C-42 术语对齐），或区分对象派生字段与工作区观察字段来源；同步 T034/T043 与 T006 守卫说明。指针 `analyze/r2-a3-findings.md`。
- **docs-sync allowed-delta（`a3-R2-F003`，MEDIUM）**：在 T088 allowed-delta / DoD-8 增补具名 docs-sync 记录类（以 T087 披露与 docs-step 结论为条件），或将 C-14/T087 收紧为固定「无需记录」并说明理由；保持 C-14、C-61、T087、T088、DoD-8 同源。指针 `analyze/r2-a3-findings.md`。
- **shipped 路径统一（`a3-F007`，MEDIUM）**：C-51（`declaration-and-wiring.contract.md:13`）固定唯一客户端可解析字面（建议 `.specify/shared/definitions/path-time-positioning-definitions.md`，与 C-53/C-56 一致），同步 T055–T057，并在 T008/T075 守卫与 T009/T076 集成测试中断言该字面及其可解析性。指针 `analyze/a3-findings.md`。
- **引擎输出/诊断 schema（`a3-F008`，MEDIUM）**：C-36 明确 `parse` 失败完整键集、所有 `--format text` 行固定文法、三类锚点 `line` 字段规则；C-37 补齐非法参数值/非法组合/重复选项的固定诊断模板（对齐 C-35）；同步 T027/T028/T006。指针 `analyze/a3-findings.md`。
- **需求残留（MEDIUM 优先）**：`a1-F005`（控制字符码位闭集与反斜杠形态定义、闭合「等」枚举、对齐 Edge `:213` 中间 `.` 段）；`a1-F006`（定义「自身条件表」允许内容；规定 [[STR-002]] 从引擎安装框架源/运行时镜像加载而非目标 `--repo`）；`a1-F007`（Edge `:216` 限定为仅拒绝左侧不在封闭时间域内的 revision 表达式，显式允许 `<accepted-time>:<path>`）；`a1-F008`（批量 `check` 在退出 2 环境/输入错误下是否输出逐项行与检查先后顺序）。指针 `analyze/a1-findings.md`、`repair-r1.md:83`。
- **plan 度量溯源与范围漂移（MEDIUM）**：`a2-F001`（EP-002/003/006 证据锚点：补记 `python3 --version`/requires-python/脚本只读运行实测或改锚，修正 EP-003/EP-006）；`a2-F002`（R-08/C-54「代理模板实测排除」补 M 行实测或降为设计判断）；`a2-F003`（Scale/Scope 去掉退役 `templates → .specify/templates` 投影；计数补 `.specify/scripts/python/path-time-positioning.py` 镜像）；`a2-F004`（`data-model.md:72` E-12 改为「至少两项变异演练」，对齐 C-58/SC-008）。指针 `analyze/a2-findings.md`。
- **tasks/守卫残留（MEDIUM）**：`a3-F006`（Plan-Derived Coverage row 4 补 T003；rows 18–19 移除 T040 或改 T040 文本/重划 green 点）；`a3-F009`（增 plan-constraint 审计行/纳入 T088/T090/GATE，隔离 EAS 内 plan-owned 成员）；`a3-F010`（T008/T009 增具名红 fixture 或明确 C-58 豁免；T082/T086 指定 mutation drill 记录入 verification.md 或同步 DoD-8 文本）。指针 `analyze/a3-findings.md`。
- **LOW 级关注（不阻断）**：`a1-F009`/`a1-F010`（枚举↔表映射；SC-010 `<sha>` 绑定）；`a1-R2-F003`/`a1-R2-F004`（大写/混合 hex 的 SC-002/SC-004/FR-021 夹具覆盖；EP-002 证据单元截断补全）；`a2-F005`–`a2-F008`（EAS 漏 test-evidence；FIS token 覆盖；V 表非小写 hex 行；Readers/Reading scenario 声明）；`a2-R2-F003`（quickstart S-3 route (b) 括号补 C-19、C-46）；`a3-F003`（C-28 顺序措辞与 C-45/C-46/C-31 对齐，LOW〔downgraded〕）；`a3-F011`（T059 补 `[P]` 或同步并行声明）。

## 8. 输入边界和自检

### 8.1 确定性排序 / 去重说明与计数复算方式

- **排序**: R1（a1 → a2 → a3）→ R2（r2-a1 → r2-a2 → r2-a3）；节内 finding id 字典序；**不使用任何返回时刻/文件 mtime 排序**。跨包重复 id 先声明先得（保留指针指向被抑制副本）；实测重复 id = **0**（R1 29 + R2 10 = 39 个 finding id 全量唯一）。
- **计数复算命令 / 方式**（全部只读，可由任意复核者重放）：
  1. findings 计数：对 6 份 `*-findings.md` 以 `^### ` 切分 finding 块，取块首 id（`(?:a\d|a\d-R2)-F\d+`）与 `**severity**:` / `- severity:` 字段计数 → R1 `a1 0/3/5/2 (10)`、`a2 0/0/4/4 (8)`、`a3 0/4/6/1 (11)`；R2 `r2-a1 0/0/2/2 (4)`、`r2-a2 0/1/1/1 (3)`、`r2-a3 0/0/3/0 (3)`；合计 39（C0/H8/M21/L10）。复算脚本形态：`python3 -` 读取 6 文件，`re.split(r'^### ', text, flags=re.M)` + `re.search(r'\*\*severity\*\*\s*:\s*(CRITICAL|HIGH|MEDIUM|LOW)')`（a2 用 `- severity:` 形态）；输出与 §1 表逐项相等。
  2. verdict 统计：读取 `.specify/.tmp/sdd-loop/tmp/135-path-time-positioning/wp/*.verdict.json` 的 `verdict` 与 `checks[].result` / `severity_after` → 8 份全 `verdict=pass`，8 checks：`confirm HIGH` ×6（a1-F001/F002/F003、a3-F001/F002/F004）、`downgrade LOW` ×1（a3-F003）、`downgrade MEDIUM` ×1（a2-R2-F001）；`reject` 0。
  3. verifier-dispatch 统计：逐行 `json.loads` 读取 `test-evidence/analyze.jsonl` → `row_type=verifier-dispatch` 8 行；`elapsed_s` min/max = 47/210（< `requested_wall_clock_s` 720）；`events_since_last_verdict` min/max = 49/90（> 0）；8/8 `result=verdict`、`cause=na`、`fallback_line=na`。
  4. 处置与残留复算：按 `r2-a{1,2,3}-findings.md` 的 carried disposition 表与 residue 表逐条汇总 → fixed 4/0/4，deferred 6/8/7，rejected 0/0/0；carried residue 21（a1 6、a2 8、a3 7；M13/L8）；R2 new findings 10 条（M/L 10 条，含 1 条降级 M；M7/L3）；开放 M/L 合计 31（20 M / 11 L），与 §4 逐项表 31 行一致。
  5. 门读数复算：R2 新增经确认 C/H = R2 新增 raw H（1）− downgrade（1）= 0；前轮经确认 C/H（6）− fixed（6）= 0 unresolved/partial。
  6. 结构读数复算：FR 23/23、SC 10/10、62 条款（`clause_extract.py` 14/19/15/14）、EAS 74（`eas-snapshot-366986a26.txt`）、coverage-baseline 787 行、analyze.jsonl 8 verifier-dispatch 行——取自 `repair-r1-gates.txt` 与 R2 findings 的机械复核读数，与 §6.1 一致。
- **零发现声明边界**：本报告中的零发现声明**只针对 R2 new confirmed C/H = 0**（证据：R2 全量复跑覆盖 3/3 域 + 唯一 raw HIGH 经独立验证降级 + repair-r1 确定性门全绿）；它不是「全轮无 finding」的声明——全轮 raw 新增 39 条，开放 M/L 31 条，前轮 6 条经确认 HIGH 全部已闭合。
- **不得改写输入**: 本归并者未改写/未删除/未重排任何输入 findings、verdict、repair 记录与既有 8 行 `verifier-dispatch`；`analyze.jsonl` 仅 append-only 追加 1 行 E3 `stage-status`。

### 8.2 只读声明、输入质量记录与限制

- **唯一写面**: 本报告 `.specify/specs/135-path-time-positioning/test-evidence/analyze/merged-report.md`；`.specify/specs/135-path-time-positioning/test-evidence/analyze.jsonl`（保留既有 8 行 `verifier-dispatch` 原样，append-only 追加 1 行 E3 `stage-status`）；特性注册两载体 `Last Updated` 的 analyze 注记（`.specify/features/135-path-time-positioning.md`、`.specify/features.md` 135 行；Status 保持 `Planned`，Total 128 不变）；Wrap-up 记账（Run Determination `.specify/session/…`；Exec Quant `.specify/exec-quant/records/…`；Feedback `.specify/feedback/…`；close-out receipt `.specify/retention/closeout/…`）。未修改任何规格制品（requirements / plan / tasks / contracts / checklists / data-model / quickstart / research / feature-ref 零触碰；repair-r1 的改动已提交于 `ffc1b5f42`）；未写 `journal.md`；未写状态脊；未派发；未加载驱动技能；未切分支；未 push；测试唯一入口 `scripts/bash/run-tests.sh` 未被触发（docs-only 阶段）。
- **输入异常 / 质量记录**:
  - 6 份 findings 中仅 `a2-findings.md:157`（`Fast-fail: ANOMALY: 未发现异常`）与 `r2-a2-findings.md:106`（`ANOMALY: 未发现异常`）带显式 fast-fail 行；`a1-findings.md`、`a3-findings.md`、`r2-a1-findings.md`、`r2-a3-findings.md` 未单列异常行且文件内未记录异常；`repair-r1.md` 无 `ANOMALY:` 行；输入中无 `ANOMALY:` 异常项。
  - 8 份 verdict 全部 `verdict=pass`，每份 1 个 check，均含 `evidence_supported` 与 `evidence_not_supported` 两边界字段（无缺失）；6 `confirm` / 2 `downgrade` / 0 `reject`；无 reject 附录。
  - 8 行 verifier-dispatch 的 `elapsed_s` 与 `events_since_last_verdict` 两判死边界读数正常（见 §3.2）；无判死/回退（`cause=na`、`fallback_line=na`）。
  - R2 a1 的 carried/residue 表保留 R1 id；R2 a2/a3 以新 `-R2-` id 记录新发现；归并计数按「新增」与「carried 处置」分列，不重复计入。
- **限制**:
  - 三包 read domain 为文件级互斥；cross-domain 事项仅作指针、未作判定依据；宪法正文仅在 a3 读域内全量扫描（a1/a2 的 D pass 仅基于域内指针文本）。
  - M/L 按 §5.5 免独立验证；终态开放 M/L 以 R2 全量复跑 + carried/residue 表为准；修复与残余的最终落地归 implement 阶段。
  - 实现行为当前不可观察（`scripts/python/path-time-positioning.py` 与 `tests/contract/test_path_time_positioning_engine.py` 等尚未实现）；本报告全部 finding/边界均基于 analyze 阶段可读的规格制品文本与验证器读数。
  - 验证器判定与严重级（含 2 处 `downgrade`）原样引用，未在归并层重判。

---

_归并完成：2026-12-22 · stage-integrator · 输入 counts: findings 6 份 / repair 记录与快照 4 份 / verdict 8 份（8 checks）/ 既有 verifier-dispatch 行 8 行 · 写面 2 文件（merged-report.md + analyze.jsonl）+ 注册两载体注记 + Wrap-up 记账_
