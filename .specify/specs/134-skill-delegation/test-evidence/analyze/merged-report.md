# analyze 合并报告 — 134-skill-delegation

- **Line / stage**: `134-skill-delegation` / `analyze`（2 轮检测：R1 全量 → 独立验证波 → repair-r1 → R2 全量复跑 + stage-integrator 确定性归并）· run `r20261221T070615Z-134a` · 2026-12-21
- **归并者**: stage-integrator 确定性归并；本报告为 analyze 阶段的唯一合并分析报告（E3 行见 `test-evidence/analyze.jsonl`）
- **归并规则（确定性）**: 轮次时间序 `R1 → R2`；轮内包序 `a1 → a2 → a3`；节内按 finding id 字典序；跨包重复 id 先声明先得（保留指针指向被抑制副本）。**跨包/跨轮重复 finding id 实测 = 0**（R1 45 个 id + R2 21 个 id = 66 个 finding 定义 id 全量唯一；R2 的 `a2-R2-F001…F009` / `a3-R2-F001…F010` 为 carried-over 的再检出条目，各自携带 `carried_from` 映射，不复用/不覆盖 R1 id）。
- **输入 findings（6 份 + 6 份修复/快照证据，全部只读）**: R1 `a{1,2,3}-findings.md`；R2 `r2-a{1,2,3}-findings.md`；`repair-r1.md`、`repair-r1-gates.txt`、`repair-r1-plan-edits.txt`、`eas-snapshot-896b3f05d.txt`、`dirty-file-baseline.txt`、`verbatim-check.txt`
- **输入 verdict（7 份，8 个 check 全 `confirm`）**: `.specify/.tmp/sdd-loop/tmp/134-skill-delegation/wp/134-skill-delegation-analyze-{a1-a1-f001, a1-a1-f002, a1-a1-f003, a1-a1-f004, a2-a2-f001, a3-a3-f001, a3-a3-f002}.verdict.json`；R2 无新增 C/H，无 R2 验证波
- **输入轮次闸门读数**: `test-evidence/repair-r1-gates.txt`；状态脊 `.specify/state/134-skill-delegation.md`（只读引用，未改写）
- **四态词表归一**: `fixed` / `resolved` → **已闭合**；`partially` / `partially-resolved` → **部分**；`open` / `unresolved` → **未闭合**；`deferred`（具名延后）→ **具名延后**。
- **前轮 C/H 四态判定依据**: `repair-r1.md` 的 `Findings closed 7/7`（逐条点名）+ 状态脊 U4 判定 PASS（修复 commit `9be09ff18`；gates commit `9afc0a81b`）+ R2 全量复跑的 carried dispositions 表逐条 `fixed`（a1-F001…F004、a2-F001、a3-F001、a3-F002）。
- **归并原则**: 不改变任何输入包内的判定、严重级与四态原文；只做归并、计数与门读数；全部计数可由上述输入逐条复算。

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 | 包（派发顺序） | 新增 C | 新增 H | 新增 M | 新增 L | 前轮 C/H 四态（已闭合 / 部分 / 未闭合 / 具名延后） | 独立验证波 sent / confirm / downgrade / reject | 修复提交 |
|---|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 0 | 7 | 21 | 17 | n/a（首轮检测） | 7 / 7 / 0 / 0 | `9be09ff18`（repair-r1：7/7 确认 HIGH 闭合；gates `9afc0a81b`） |
| R2 | r2-a1 → r2-a2 → r2-a3 | 0 | 0 | 0 | 2 | **已闭合 7 · 部分 0 · 未闭合 0 · 具名延后 0**（前 1 轮累计经确认 C/H = 7；repair-r1，U4 PASS；R2 carried 表逐条 fixed） | 0 / 0 / 0 / 0（无新增 C/H，无验证波） | —（无新增 C/H，无 repair-r2；HEAD 保持 `9afc0a81b`） |
| **合计** | 6 包 | **0** | **7** | **21** | **19** | **已闭合 7 · 部分 0 · 未闭合 0 · 具名延后 0** | **7 / 7 / 0 / 0** | 1 份修复提交（repair-r1） |

**逐包新增计数（检测原始读数，可由各 findings 文件复算）**

| 轮次 | 包 | C | H | M | L | 合计 |
|---|---|---|---|---|---|---|
| R1 | a1 | 0 | 4 | 12 | 6 | 22 |
| R1 | a2 | 0 | 1 | 3 | 6 | 10 |
| R1 | a3 | 0 | 2 | 6 | 5 | 13 |
| R2 | r2-a1 | 0 | 0 | 0 | 2 | 2 |
| R2 | r2-a2 | 0 | 0 | 0 | 0 | 0（另 9 条 carried-over 再检出，non-new，全部 deferred） |
| R2 | r2-a3 | 0 | 0 | 0 | 0 | 0（另 10 条 carried-over 再检出，non-new，全部 deferred） |
| **合计** | 6 包 | **0** | **7** | **21** | **19** | **47** |

- **全轮合计** 47 条新增 finding 定义（R1 45 / R2 2）；新增原始 **C 0 / H 7 / M 21 / L 19**。R1 合计 45 = a1 22 / a2 10 / a3 13。
- **7 条原始 H 的验证后分解**: confirm 7 · downgrade 0 · reject 0 → **经确认 C/H 共 7 条**（全部在 R1；R2 新增经确认 C/H = 0，R2 无 C/H 需验证波）。
- **验证波合计**: sent 7 / confirm 7 / downgrade 0 / reject 0（downgrade 率 0/7；reject 率 0/7）。
- **carried dispositions 合计（R1 45 条，R2 复核）**: **fixed 9**（a1 5：`a1-F001`–`a1-F004` + `a1-F014`；a2 1：`a2-F001`；a3 3：`a3-F001`、`a3-F002`、`a3-F008`）/ **deferred 36**（a1 17 / a2 9 / a3 10）/ **rejected 0**。其中 repair-r1 的修复目标为 7 条经确认 HIGH，另顺带闭合 2 条 MEDIUM（`a1-F014`、`a3-F008`）。
- **修复轮确定性门读数（repair-r1，`test-evidence/repair-r1-gates.txt`）**: `validate-requirements.py` status ok 0 error / 0 warning（465 lines / 44 definition rows / 15 shared strings）；`pre-analyze-check --stage requirements|plan|tasks` 均 decision=pass errors=0 advisories=181 waived=0（fr=34 sc=10 tasks=91 clauses=60 files=13，advisories 全为 missing-path）；`validate-tasks.py` PASS 0 error / 0 warning；`validate-decision-tensions.py` status ok 0 error / 0 warning（566 lines / 3 records）；`audit-plan-changes.py --base 896b3f05d --head 9be09ff18` classification=declared / undeclared=false / touched 7 plan-owned paths（7 条声明全 `minor`）；`validate-checklist.py` status ok 0 error / 0 warning（104 lines / 40 items / traceable 40 / ratio 1.0）；`flow-class-check.py --action lookup` → execution / - / source=declaration。E4 PLAN REBASELINE：`prev_baseline=896b3f05d` → `new_baseline=9be09ff18`；FR 34 / SC 10 定义集合与数量不变。

## 2. 最终门判据读数（Final gate reading）

| 判据 | 读数 | 判定 |
|---|---|---|
| ① R2 新增经确认 CRITICAL/HIGH = 0 | R2 三包原始新增检测：C 0 / H 0（r2-a1 新增 2 LOW；r2-a2 / r2-a3 新增 0；carried-over 再检出 19 条均为 M/L）→ 无 C/H 可派发验证波（sent 0）→ **经确认 C/H = 0** | **通过** |
| ② 全部前轮经确认 C/H 的 unresolved/partial = 0 | 前轮经确认 C/H 共 **7** 条（`a1-F001`、`a1-F002`、`a1-F003`、`a1-F004`、`a2-F001`、`a3-F001`、`a3-F002`）→ repair-r1 `Findings closed 7/7`（commit `9be09ff18`；gates `9afc0a81b`；U4 PASS）+ R2 carried dispositions 表逐条 `fixed` → 四态 **已闭合 7 · 部分 0 · 未闭合 0 · 具名延后 0** → unresolved/partial = **0** | **通过** |

**门判定：PASS**。

- 两条读数为真且互不替代（rerun-delta 纪律）：① **新检出干净的复跑**——R2 新增经确认 C/H = 0（R2 原始新增 C 0 / H 0，无验证波）；② **前轮账已清零**——R1 7 条经确认 HIGH 全部有闭合证据（逐条 closure 表见 §2.1）。
- 非门阻塞项：终态开放 M/L **38 条**（36 条 carried-over open residue + 2 条 R2 新 LOW；19 MEDIUM / 19 LOW，见 §5）；口径 §7「LOW/MEDIUM only → proceed with suggestions」，转 implement 关注。
- 本线无 downgrade / reject（7/7 verdict `confirm`，severity_after 与原严重级一致）；无 Unvalidated Findings 附录。未改写任何输入判定或严重级。

### 2.1 R1 7 条经确认 HIGH 的 closure 证据（R2 carried 表逐条 fixed）

| ID | Severity | 闭合证据（repair-r1 改动 + R2 复核） |
|---|---|---|
| a1-F001 | HIGH | repair-r1：`requirements.md` FR-001 / SC-010 ① 统一唯一窗口（`**Input**` 行 `User description: "` 与行末闭引号之间 payload，前缀/闭引号排除）+ canonical 278 字符 / UTF-8 704 字节 / SHA-256 `26290ce8…0ad` + 已提交快照 `verbatim-check.txt` + REQ:229 第 25 条 Edge Case。R2 复核 `fixed`：复算输出 `278 704 26290ce8…` 一致（double-space 56/150/212；embedded quote 216/219）。 |
| a1-F002 | HIGH | repair-r1：FR-021/FR-025/Clarifications 改为 roster 机器读单一真源 = fact `shared/declarations/facts/skill-delegation.yaml` 的 `driver_loop_targets`（初值仅 `sdd-loop-driver`；owner 页只留含义与指针）；冲突的「由 [[STR-001]] 声明」roster 语句移除。R2 复核 `fixed`：全文无残留 roster 声明语句。 |
| a1-F003 | HIGH | repair-r1：FR-032 拆分为「可编辑既有 owner/接入面清单」与「只读指针引用 owner 清单（MUST NOT 改写）」；`superagent-definitions.md` 仅在只读清单。R2 复核 `fixed`：可编辑清单与 Clarification 落点一致（a1-R2-F002 仅为 `contract.yaml` 未列的小项，记为 LOW）。 |
| a1-F004 | HIGH | repair-r1：SC-010 ②③④ 固定 EAS 快照 `eas-snapshot-896b3f05d.txt`（69 成员，`list_sha256 269f456ec8fcc188b615e6a347cdb34673d8984649502a8fef2bed62dfa6dcb0`）+ 工作树包含比较命令 `git diff --name-only 8dd79206…` ∪ `git ls-files --others --exclude-standard` + dirty-file 基线 `dirty-file-baseline.txt` + 显式 8 阶段枚举。R2 复核 `fixed`：快照/命令/基线/枚举逐项在位且自洽。 |
| a2-F001 | HIGH | repair-r1：范围闭合公式收敛到 `requirements.md` SC-010 单一 owner（`变更集 ⊆ EAS ∪ 规格子树证据类 ∪ wrap-up 记录类`，EAS 成员由快照固定）；`plan.md:88`（XXVI）、`plan.md:92`（Re-check ⑤）、`data-model.md:192`（I-14）、`feature-ref.md:137`（§8）四处改为指针。R2 复核 `fixed`：全读域检索无互斥复制残留。 |
| a3-F001 | HIGH | repair-r1：`tasks.md:324`（T046）改 `25-member closed list per C-40`（C-40 `recursion-and-declaration.contract.md:29` 25 tokens = 19 EN + 6 ZH，复核一致）。R2 复核 `fixed`：域内 `24-member` 0 命中。 |
| a3-F002 | HIGH | repair-r1：C-46/C-48/C-55（`postprocessing-and-delivery.contract.md:8,:10,:23`）与 T050/T041/T006/T060/T087/DoD-4 统一 shipped 指针为安装态路径 `.specify/shared/definitions/skill-delegation-definitions.md`。R2 复核 `fixed`：残余 `shared/definitions/…` 仅出现在框架源创建/镜像/登记语境（C-01/C-05/C-07/C-10/C-54/C-57、T010/T040/T073/T084），非 shipped client 指针。 |

## 3. 归并主表（经确认 CRITICAL/HIGH · 7 条）+ 逐轮 × 包明细

### 3.1 主表：经确认 CRITICAL/HIGH（7 条，全部已闭合）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Disposition |
|---|---|---|---|---|---|---|
| a1-F001 | underspecification | SC-010 ① → verification gate / 原文逐字符复算 | HIGH（validated: confirm） | `requirements.md:18, :234, :384, :203-228`; `checklists/requirements-quality-2026-12-21.md:18` (CHK001), `:20` (CHK003) | 委托原文比较窗口与持久化参照物未钉死（FR-001 / SC-010）：未钉死 canonical 参照物与比较窗口，两处谓词措辞不一致。 | 已闭合 — repair-r1 `9be09ff18`（唯一窗口 + 278 字符/704 字节/SHA-256 `26290ce8…0ad` + committed snapshot `verbatim-check.txt` + 第 25 条 Edge Case）；R2 `fixed`。 |
| a1-F002 | inconsistency | plan → tasks / 实现（owner 文档、声明事实、校验器、守卫） | HIGH（validated: confirm） | `requirements.md:254` (FR-021), `:258` (FR-025), `:265` (FR-032), `:333` (A-12), `:452`, `:455`; `.specify/features/134-skill-delegation.md:45`; `checklists/requirements-quality-2026-12-21.md:65` (CHK027) | driver/loop 目标 roster 的单一权威载体冲突：[[STR-001]]（owner 文档）声明 vs 最小声明事实 `driver_loop_targets`。 | 已闭合 — repair-r1 `9be09ff18`（单一机器读真源 = fact `driver_loop_targets`；owner 页只留含义与指针）；R2 `fixed`。 |
| a1-F003 | inconsistency | plan → tasks / 实现（改动落点与 scope closure） | HIGH（validated: confirm） | `requirements.md:254` (FR-021), `:265` (FR-032), `:329` (A-08), `:452`, `:453`; `checklists/requirements-quality-2026-12-21.md:47` (CHK018) | FR-032 可编辑 owner 清单与 FR-021/A-08/Clarification 落点清单冲突（`superagent-definitions.md` 等可编辑 vs 不可改写）。 | 已闭合 — repair-r1 `9be09ff18`（FR-032 拆分可编辑/只读两张清单，`superagent-definitions.md` 仅只读）；R2 `fixed`。 |
| a1-F004 | underspecification | SC-010 → verification gate / scope-closure 复算 | HIGH（validated: confirm） | `requirements.md:384` (SC-010), `:70`; `checklists/requirements-quality-2026-12-21.md:90` (CHK040) | SC-010 包含性声明不可机械复算（可变 plan 指涉、未提交变更盲区、脏文件无基线、「本阶段」未界定）。 | 已闭合 — repair-r1 `9be09ff18`（EAS committed 快照 69 成员 + 工作树包含命令 + dirty-file 基线 + 显式 8 阶段枚举）；R2 `fixed`。 |
| a2-F001 | inconsistency | SC-007 / SC-010 范围闭合验收与 plan re-check ⑤（计划 → 任务 / 实现） | HIGH（validated: confirm） | `data-model.md:192` (I-14); `plan.md:88` (XXVI), `:92` (Re-check ⑤); `feature-ref.md:137` (§8); `plan.md:188-258` (EAS) | 范围闭合「变更集」允许集三处公式互斥（data-model I-14 / plan XXVI+⑤ / feature-ref §8）。 | 已闭合 — repair-r1 `9be09ff18`（收敛到 SC-010 单一公式 owner，四处改指针）；R2 `fixed`。 |
| a3-F001 | inconsistency | tasks → implementation (`skill-delegation.yaml` fact content + validator guard exact-count assertions) | HIGH（validated: confirm） | `contracts/recursion-and-declaration.contract.md:29` (C-40) · `tasks.md:324` (T046) | C-40 钉 `execution_context_verbs` 为 25 成员闭集，T046 写 24-member，数值矛盾。 | 已闭合 — repair-r1 `9be09ff18`（T046 → 25-member；C-40 未改）；R2 `fixed`。 |
| a3-F002 | inconsistency | shipped `templates/skills-template.md` + `scripts/bash/create-new-skill.sh` → downstream client projects | HIGH（validated: confirm） | `contracts/owner-and-boundaries.contract.md:18` (C-08) · `contracts/postprocessing-and-delivery.contract.md:8` (C-46) · `tasks.md:328` (T050) · `tasks.md:319` (T041) | shipped pointer 路径约定冲突：C-08 要求安装态路径，C-46/T050 指框架源路径；安装态只有 `.specify/shared/…`。 | 已闭合 — repair-r1 `9be09ff18`（C-46/C-48/C-55 + T050/T041/T006/T060/T087/DoD-4 统一安装态路径）；R2 `fixed`。 |

> 处理出口：7 条全部 `confirm`（无 downgrade 行、无 reject 行）；downgrade 清单 0、reject 清单 0。逐字验证者边界见 §4.3。

### 3.2 逐轮 × 包归并明细（6 包；节内 id 字典序）

| 轮·包 | 计数 C/H/M/L（合计） | C/H 验证与处置 | M/L 代表（字典序首个 M / L，各一句） | 明细指针 |
|---|---|---|---|---|
| R1 · a1 | 0/4/12/6 (22) | 4H → confirm 4 → 已闭合（repair-r1 `9be09ff18`）<br>IDs: a1-F001, a1-F002, a1-F003, a1-F004 | `a1-F005`：SC-010 遗漏「不依赖未落地 delegation-reuse carrier」不变量（Clarification 声称已加）；`a1-F017`：未声明审计扫描面与检查器非功能义务未在需求层载明。 | `a1-findings.md` |
| R1 · a2 | 0/1/3/6 (10) | 1H → confirm 1 → 已闭合（repair-r1 `9be09ff18`）<br>IDs: a2-F001 | `a2-F002`：T-003 证据计数「11 条」与同节及 PA3/M-04「9 条」冲突；`a2-F005`：Project Structure 注释「8 技能中的 7 个外部技能声明回填」计数错误。 | `a2-findings.md` |
| R1 · a3 | 0/2/6/5 (13) | 2H → confirm 2 → 已闭合（repair-r1 `9be09ff18`）<br>IDs: a3-F001, a3-F002 | `a3-F003`：同一闭集事实在多份契约中重复复述（duplication）；`a3-F009`：C-56 写 `test_evidence/` 而 tasks 用 `test-evidence/`。 | `a3-findings.md` |
| R2 · r2-a1 | 0/0/0/2 (2) | 无 C/H（不触发验证波） | 新增 L 2：`a1-R2-F001`（CL2 事实同步后仍指向未刷新的 `checklist-gates.txt` 证据文件）；`a1-R2-F002`（FR-032 严格清单未列 `shared/declarations/contract.yaml` append-only 登记）。carried dispositions：fixed 5 / deferred 17 / rejected 0；residue 17。 | `r2-a1-findings.md` |
| R2 · r2-a2 | 0/0/0/0（0 新增；9 条 carried-over 再检出） | 无 C/H（不触发验证波） | carried-over open M/L 9（M3/L6）代表：`a2-R2-F001`↔a2-F002（T-003 11 vs 9）；`a2-R2-F004`↔a2-F005（Project Structure 注释计数）。 | `r2-a2-findings.md` |
| R2 · r2-a3 | 0/0/0/0（0 新增；10 条 carried-over 再检出） | 无 C/H（不触发验证波） | carried-over open M/L 10（M5/L5）代表：`a3-R2-F001`↔a3-F003（跨契约复述 duplication）；`a3-R2-F006`↔a3-F009（C-56 `test_evidence/` 拼写）。 | `r2-a3-findings.md` |

## 4. 验证附注（Verification notes）

### 4.1 独立验证波统计

| 轮次 | sent | confirm | downgrade | reject | verdict 文件 | downgrade 率 | reject 率 |
|---|---|---|---|---|---|---|---|
| R1 | 7 | 7 | 0 | 0 | 7 份 `wp/134-skill-delegation-analyze-*.verdict.json`（a1-a1-f001、a1-a1-f002、a1-a1-f003、a1-a1-f004、a2-a2-f001、a3-a3-f001、a3-a3-f002） | 0/7 | 0/7 |
| R2 | 0 | 0 | 0 | 0 | 无（R2 新增 C/H = 0，无验证波） | — | — |
| **合计** | **7** | **7** | **0** | **0** | 7 份 verdict（8 个 check，全 `confirm` / `HIGH`） | **0/7** | **0/7** |

- 全部验证均为独立 fresh-context read-only validators（一 finding 一验证器）；覆盖全部 CRITICAL/HIGH（MEDIUM/LOW 按 §5.5 免验证）；7/7 verdict 顶层 `verdict=pass`，8/8 checks `result=confirm`、`severity_after=HIGH`，均携带 `evidence_supported` 与 `evidence_not_supported` 两边界字段（无缺失）。
- **downgrade 清单**：**0 条**（本线无 downgrade）。
- **reject 清单**：**0 条**（本线无 reject；无 Unvalidated Findings 附录）。
- **verifier-dispatch 行**: `test-evidence/analyze.jsonl` 既有 7 行 `row_type=verifier-dispatch`（`verify-a1-f001`…`verify-a3-f002`；wall_clock_start 1797841778–1797841780；elapsed 27–170s < 720s；result=verdict）原样保留，未改写/未删除/未重排。
- **verdict 文件指针（状态目录 `.specify/.tmp/sdd-loop/tmp/134-skill-delegation/wp/`）**:
  - `a1-F001` → `134-skill-delegation-analyze-a1-a1-f001.verdict.json`（check `a1-F001-validation`）
  - `a1-F002` → `134-skill-delegation-analyze-a1-a1-f002.verdict.json`（checks `a1-F002-C1`、`a1-F002-C2`）
  - `a1-F003` → `134-skill-delegation-analyze-a1-a1-f003.verdict.json`（check `a1-F003-verify`）
  - `a1-F004` → `134-skill-delegation-analyze-a1-a1-f004.verdict.json`（check `c1`）
  - `a2-F001` → `134-skill-delegation-analyze-a2-a2-f001.verdict.json`（check `a2-F001`）
  - `a3-F001` → `134-skill-delegation-analyze-a3-a3-f001.verdict.json`（check `a3-F001-check-1`）
  - `a3-F002` → `134-skill-delegation-analyze-a3-a3-f002.verdict.json`（check `a3-F002-verify`）

### 4.2 验证者边界披露要点

- `a1-F001` — 确认 278 字符/704 字节/offset 与两处谓词措辞差异；收窄：双空格与引号已显式入窗（真正未钉死的是前缀/包裹引号与「逐字承载 vs 逐字符包含」口径），两处谓词为措辞差异而非逻辑冲突，brief 移除为条件性前瞻，「无 committed copy」仅限 requirements 读域。
- `a1-F002` — 两个 check（证据复核 + 严重级评估）均 confirm HIGH；收窄：A-08 假设正文无 roster 句（该句实为 Clarification 452/454），「互斥」为规范文本解读（规划交付物尚 ABSENT），并补记 Clarification 454 同样重复 STR-001 声明；严重级评估确认 propagation_surface 非 none、不触发 MEDIUM 封顶，HIGH 与影响面相称。
- `a1-F003` — 确认 FR-032 括号 11 个 owner 与 FR-021/A-08/Clarification 452「superagent-definitions.md 不改写」冲突；收窄：「互斥」为强化措辞（存在条件性调和读法），FR-034 仅部分佐证，SC-010 字面未列举/排除该 owner，下游消解未观察。
- `a1-F004` — 四项子主张均被复算/原文支持（SC-010 ②④原文、EAS 69 行、git 比较盲区、无快照/摘要、无 dirty 基线）；收窄：finding 所引「REQ:92-96 / DET:92-96 的 5 阶段 stage_base」按字面不解析（改由其他证据复核成立），CHK040 只部分同指（未提工作树盲区与「本阶段」），子主张 (4) 部分缓和（注册载体已在括号内具名）。
- `a2-F001` — 四处引文逐字核对吻合、EAS 69 成员不含证据/记录类；收窄：「互斥」对称方向不成立（三式为嵌套关系；越界仅发生于以较窄公式为判据时），SC-007 未定义独立允许集（冲突位于 `plan.md:88/92` 与 `feature-ref.md:137`），implement/review 实际采用哪一式未观察。
- `a3-F001` — 确认 C-40 恰 25 tokens（19 EN + 6 ZH 唯一）而 T046 字面 24-member；收窄：传播面「validator guard exact-count」未观察（所引文件未含该测试），意图值（25 或 24）未从 requirements 侧核验。
- `a3-F002` — 确认 C-08/T041 vs C-46/T050 四处字面；收窄：「安装态指向不存在路径」仅对 `templates/skills-template.md` 成立，`scripts/bash/create-new-skill.sh` 经安装期 `rewrite_paths` 会重写 `shared/` → `.specify/shared/`；背景限定：既有模板已带裸 `shared/definitions` 指针（旧约定），宪法 XIX/XXI 字面管辖各自 owner 文档，两守卫测试尚不存在。

### 4.3 Confirmed C/H validator evidence boundaries（逐字，按口径 §5.5）

以下 7 条确认 HIGH 的边界逐字取自对应 verdict 文件的 `checks[]`（不改写；按 §3.1 顺序）。

#### `a1-F001` — verdict `pass` · 134-skill-delegation-analyze-a1-a1-f001.verdict.json

- **check `a1-F001-validation`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/134-skill-delegation/requirements.md:18,234,384,203-228; .specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:18(CHK001),20(CHK003); .specify/specs/134-skill-delegation/test-evidence/verbatim-check.txt; /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/134-skill-delegation/brief-requirements.md:17,19 (§1.1, via verbatim-check.txt brief_path); .specify/.gitignore:30; .specify/skills/internal/analyze-artifacts/references/detection-and-severity.md:147-157"
  - **evidence_supported**:
    > 全部数值与措辞证据复算命中：requirements.md:18 在 'User description: "' 与末尾 '"' 之间提取文本长度 278（与 brief-requirements.md:17 §1.1 引文逐字符相等，brief 引文长度同为 278），双空格 '  '×3 于 offsets 56/150/212、内嵌 '"'×2 于 offsets 216/219（0-based，相对提取文本），行 18 恰为 prefix+278 字符+包裹引号；requirements.md 全文 '278' 出现 0 次，sha1/sha256/md5/hash/指纹/已提交/committed copy 均 0 次；FR-001(:234) 实文为「**Input** 行 MUST 逐字承载派发简报 §1.1 的用户委托原文（含原语言、标点、双空格与引号，不翻译、不改写、不概括）…」，SC-010(:384) ①实文为「**Input** 行逐字符包含派发简报 §1.1 原文（含原语言、标点、双空格与引号）」，与 finding 引述一致且两处谓词措辞确有差异（逐字承载+不翻译不改写不概括 vs 逐字符包含）；Edge Cases 行 205-228 中 **Input**/逐字/原文 各出现 0 次（CHK003 预设 Edge Cases 陈述逐字义务不成立）；checklist requirements-quality-2026-12-21.md:18 CHK001 与 :20 CHK003 存在且内容如 finding 所述；SC-010 证据指针 test-evidence/verbatim-check.txt 为检查日志（记录 brief_path、quote_count: 278 chars、quote_present_in_input_line: True、PASS 及从 requirements.md 抄录的 observed line），并非 canonical 源文本；brief_path 指向工作树外 /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/134-skill-delegation/brief-requirements.md，.specify/.gitignore:30 忽略 .tmp/，全仓检索（排除 .git 与 test-evidence/analyze）仅 requirements.md 与 verbatim-check.txt 命中该原文，无独立于被测行的已提交 canonical 副本；因此 FR-001/SC-010 ① 未在 requirements 文本内钉死 278 字数/指纹/已提交 canonical 参照，比较口径（prefix/包裹引号是否入窗、提取相等 vs 行内子串包含）亦未完全定义。propagation_surface=SC-010 ① → verification gate/原文逐字符复算（非 none）；按 detection-and-severity.md § Propagation surface governs the cap（行 147-157）承载成功准则/验证门的 claim 若在持久工件上不可独立复算属 untestable acceptance criterion → HIGH，severity_after 维持 HIGH。
  - **evidence_not_supported**:
    > 部分子断言超出证据或与实读不符：(1)「比较窗口（3 处双空格、内嵌引号是否入窗）未钉死」不成立——FR-001 与 SC-010 ① 均明写「含原语言、标点、双空格与引号」，双空格与引号已显式纳入逐字内容；真正未钉死的仅是 `User description: "` 前缀与包裹引号是否属窗口，以及提取式相等 vs 行内子串包含的口径（『逐字符包含』字面更接近子串包含）；(2)「两处谓词不一致」为措辞差异而非逻辑冲突：逐字符包含原文在语义上已排除翻译/改写/概括，与 FR-001 的「逐字承载+不翻译不改写不概括」兼容，不构成 conflicting requirement；(3)「CL2:18 记录 brief §1.1 位于 clean-up 后移除的 sanction temp root」仅复述 CHK001 的预设问题；验证时 brief-requirements.md 仍在原路径存在（mtime 15:09），『移除』为前瞻/条件性而非已观测事实，验证者无法观察后续 housekeeping 是否清理该文件；(4)「无 committed copy 指向」若理解为整个 spec 包则超出证据：plan.md:26、contracts/owner-and-boundaries.contract.md:25(C-12)、tasks.md:217/393 已钉 '278 chars'，且 verbatim-check.txt 已提交（tracked，commit 5159733f6）并含 observed line 原文与 quote_count 278，可作后续改动比对的已提交观测副本（但系从 requirements.md 抄录、非独立 canonical 源文本）；(5) 验证者未检索会话存储/其他分支是否存在原文留存（按读域未读驱动状态与会话文件）。上述超出项不否定核心缺口（SC-010 ① 的 canonical 参照物仅落在 gitignored 临时根、requirements 文本无 278/指纹/独立已提交副本），故不降级。

#### `a1-F002` — verdict `pass` · 134-skill-delegation-analyze-a1-a1-f002.verdict.json

- **check `a1-F002-C1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/134-skill-delegation/requirements.md:254(FR-021),:258(FR-025),:265(FR-032),:333(A-12),:403(STR-001),:452,:454,:455; .specify/features/134-skill-delegation.md:45; .specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:65(CHK027); .specify/specs/134-skill-delegation/plan.md:20; .specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:13(C-30),:20(C-34),:29(C-40); .specify/specs/134-skill-delegation/tasks.md:299(T034),:316(T038),:324(T046)"
  - **evidence_supported**:
    > 被引工件原文支持该冲突：requirements.md:254(FR-021)与:258(FR-025)写「driver/loop 目标 roster 由 [[STR-001]] 声明（初值仅 `sdd-loop-driver`…）」且:403 把 STR-001 钉为 shared/definitions/skill-delegation-definitions.md，:452（及 :454）Clarification 重复同一 STR-001 声明；同文件:265(FR-032)、:333(A-12)把 driver/loop roster 列入最小声明事实 shared/declarations/facts/skill-delegation.yaml 的机器读封闭值域，:455 Clarification 明言该 fact「只承载…driver/loop target roster」且「owner 页只留含义与指针」。features/134-skill-delegation.md:45 记录 plan fact statement 5 键含 driver_loop_targets；checklists/requirements-quality-2026-12-21.md:65(CHK027) 已同题记录该冲突。传播属实：plan.md:20 与 contracts/recursion-and-declaration.contract.md:29(C-40) 把 driver_loop_targets 落入 fact（初值恰 sdd-loop-driver），同时 :13(C-30)/:20(C-34) 仍写 roster 由 owner 文档声明/owner 声明、机器读自 fact；tasks.md:299(T034) 要求在 owner 文档声明 roster，而 tasks.md:316(T038)/:324(T046) 从 fact driver_loop_targets 读取并在 fact 中创建初值 sdd-loop-driver——两处载体并存且 Clarification:455「owner 页只留含义与指针」与 T034 直接冲突。
  - **evidence_not_supported**:
    > 两处收窄：(1) finding statement 的「A-08 指定由 [[STR-001]] 声明」归因不准——A-08 假设正文（requirements.md:329）未含 roster 句，含该句的是 Clarification:452（以 A-08 为题）及 :454（FR-025 题）；(2) 「互斥」是规范文本解读而非运行时观察——被规划交付物 shared/definitions/skill-delegation-definitions.md、shared/declarations/facts/skill-delegation.yaml、scripts/python/skill-delegation-check.py 在工作树中均尚不存在（ABSENT），无法观察实际双写漂移或守卫失败。另：finding 未提 Clarification:454 同样重复 STR-001 声明，但该点增强而非削弱 claim。

- **check `a1-F002-C2`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/skills/internal/analyze-artifacts/references/validation-and-report.md:6-72; .specify/specs/134-skill-delegation/plan.md:20; .specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:13,:20,:29; .specify/specs/134-skill-delegation/tasks.md:299,:316,:324"
  - **evidence_supported**:
    > §5.5 的降级/封顶判据中，仅 propagation_surface=none 才封顶 MEDIUM；本 finding 的 propagation_surface 为 plan → tasks / 实现（owner 文档、声明事实、校验器、守卫），非 none，不触发封顶，且非宪法发现（无 Principle 冲突引用），故可判 downgrade 但无依据。实际传播已确认：冲突文本同时进入 plan（C-30/C-34/C-40、plan.md:20）与 tasks（T034 与 T038/T046 相反指向），直接影响 owner 文档内容、fact 初值、校验器 forbidden-delegation-target 数据源与守卫钉值，影响面与 HIGH 相称，不属夸大。
  - **evidence_not_supported**:
    > 未能观察实现后行为（相关 owner 文档、fact、校验器均 ABSENT），严重度评估仅基于需求/计划/任务的规范文本与传播面；未读取其他 finding 文件或分析报告，因此不判断该 finding 与其他 findings 的相对定级。

#### `a1-F003` — verdict `pass` · 134-skill-delegation-analyze-a1-a1-f003.verdict.json

- **check `a1-F003-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/134-skill-delegation/requirements.md:254(FR-021),265(FR-032),267(FR-034),301,307(Out of Scope),329(A-08),333(A-12),384(SC-010),452,453(Clarification); .specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:47(CHK018)"
  - **evidence_supported**:
    > REQ:265 (FR-032) 的括号名单实含 11 个既有 owner（`superagent-definitions.md`、`subagent-definitions.md`、`skill-reference-definitions.md`、`surface-interface-definitions.md`、`stateful-skill-definitions.md`、`agent-definitions.md`、`feedback-step.md`、`artifact-commit-step.md`、`stage-prompts.md`、`framework-map.md`、`skills.md` 及参考文档），谓语为「只在边界必需处做最小修订（反嵌套边界句、framework-map 登记行、技能指南/参考文档指针、技能模板与接入面）」；而 REQ:254 (FR-021)、REQ:329 (A-08)、REQ:452 (Clarification) 三处逐字写「`superagent-definitions.md` 不改写、按其（末尾）指针读」。REQ:453 (Clarification) 的显式编辑清单仅含 framework-map.md、subagent-definitions.md（仅 A-08 additive 边界）、run-agent/SKILL.md、.specify/skills.md 与 docs/reference/skills/ 指针、模板/脚手架/create-skills/improve-skills/run-skills、8 技能回填，不含 superagent-definitions.md 及另外 7 个 FR-032 列名 owner（逐名匹配确认，`agent-definitions.md` 的命中系 `subagent-definitions.md` 子串误报）；REQ:333 (A-12) 的接线清单同样不含这 8 个 owner；REQ:301 与 REQ:307 说明 superagent 角色模型（095/122）仅 FR-021 反嵌套边界句修订、stateful/skill-reference/surface-interface 三 owner「仅按指针引用」；checklist:47 (CHK018) 独立记录了同一冲突。因此「同一对象存在可编辑（最小修订）vs 不可改写」条款冲突的事实成立。
  - **evidence_not_supported**:
    > （1）「互斥」是强化措辞：FR-032 带「只在边界必需处」限定且括号内枚举的修订类型无一对应 superagent-definitions.md，存在「该条件对其不成立、故不授权编辑」的调和读法；文本未裁定哪种读法优先，故属真实冲突/歧义而非逻辑上不可能共存。（2）REQ:267 (FR-034) 只禁止「改写既有 owner 的闭集与计量」，不禁止一切最小修订，只能部分佐证，且它未被列入 finding 的 evidence 行（finding 只引 REQ:267 作为限缩）。（3）SC-010 (REQ:384) 把允许变更集绑定到尚不存在的 `plan.md` § Expected Artifact Set，其自身未列举或排除 `superagent-definitions.md`，「SC-010 亦限缩范围」超出该条字面。（4）验证者未读取 plan/tasks/实现阶段产物，无法观察该冲突是否已在下游被消解；propagation_surface「plan → tasks / 实现（改动落点与 scope closure）」为前瞻性判断，不可由被引 requirements/checklist 工件直接观测。

#### `a1-F004` — verdict `pass` · 134-skill-delegation-analyze-a1-a1-f004.verdict.json

- **check `c1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/134-skill-delegation/requirements.md:384 (SC-010), :70, :267 (FR-034), :306, :335 (A-14); .specify/specs/134-skill-delegation/plan.md:182-258 (Expected Artifact Set, 69 members), :190, :257-258, :35; .specify/specs/134-skill-delegation/checklists/requirements-quality-2026-12-21.md:90 (CHK040); .specify/specs/134-skill-delegation/tasks.md:9, :27 (DoD-9), :149; .specify/specs/134-skill-delegation/test-evidence/{requirements,clarify,plan,tasks,checklist}.jsonl (stage_base records); .specify/specs/134-skill-delegation/test-evidence/{clarify-gates,tasks-gates,checklist-gates}.txt; .specify/shared/guidelines/closed-set-claims.md:14-36; .specify/skills/internal/analyze-artifacts/references/detection-and-severity.md:154-157"
  - **evidence_supported**:
    > 四项子主张均被被引工件与复算支持。① requirements.md:384 SC-010 ② 原文确写「允许差异集 = `plan.md` § Expected Artifact Set 的具名成员 ∪ … ∪ 本阶段注册载体（…）」；plan.md:182-258 的 EAS 为 69 行具名表（awk 计数=69），plan.md 自身亦是 EAS 成员（plan.md:190），spec 子树内未发现对 EAS 成员集合的快照/摘要/漂移守卫（grep sha256/digest/snapshot/摘要 无命中；仅 tasks.md:9、tasks.md:149 的 69 成员计数，计数不钉住成员身份）。② requirements.md:384 ④ 比较命令确为 `git diff --name-only 8dd79206e5d987b89496f2b2e22330daf2b7f5a6..HEAD` 并入 `git ls-files --others --exclude-standard`；前者按 git 语义只比较两提交树，后者只列未跟踪且未忽略文件，二者均看不到已跟踪文件的 staged/unstaged 工作树改动（实测 diff base..HEAD 76 路径、untracked 3 文件、当前 porcelain 仅未跟踪 analyze 目录）。③ SC-010 ② 不变量确含「未提交/还原既有脏文件」（另见 requirements.md:267 FR-034、:306、:335 A-14），但 spec 子树内无既有脏文件基线清册（workspace-*.json 仅含 branch/refs/specs 签名，非脏文件清单；checkpoints 仅记录各阶段末 porcelain 空）。④「本阶段注册载体」中的「本阶段」在 requirements.md 内无定义，且 requirements/clarify/plan/tasks/checklist 五个阶段的 stage-status/门记录各带独立 stage_base（requirements.jsonl=8dd79206e5d987b89496f2b2e22330daf2b7f5a6、clarify=32724fe5f、plan.md:35=00357b04b、tasks=5e2d87eb3、checklist=1b05a1336），五阶段 changed_paths 均含 `.specify/features.md` 与 `.specify/features/134-skill-delegation.md`。按 closed-set-claims.md:14-31/36（五要件、判据与 void 处置）与 detection-and-severity.md:154-157（承载 SC/DoD/验证门的包含性声明按不可测验收标准判 HIGH），SC-010 承载范围闭合验证门（tasks.md:27 DoD-9 以 SC-010 包含性声明判定），HIGH 严重度成立、未夸大。
  - **evidence_not_supported**:
    > 以下超出被引工件或本验证器可观察范围：① finding evidence 中的「REQ:92-96(CL2) 与 DET:92-96 记录 5 个阶段各有独立 stage_base」按字面无法解析——requirements.md:92-96 是 US1 验收场景，且「DET」在所引文件集中无对应 stage_base 记录；五阶段 stage_base 事实改由 test-evidence/*.jsonl、plan.md:35、clarify-gates/tasks-gates/checklist-gates.txt 复核成立。②「CL2:90 CHK040 同指此三点」仅部分成立：requirements-quality-2026-12-21.md:90 的 CHK040 明示可变 plan 小节指涉与脏文件基线（并含无 push 可判定性），但未提 git 工作树盲区，也未提「本阶段」未界定。③ 子主张(4) 有部分缓和：「本阶段注册载体」括号内已具名 `.specify/features/134-skill-delegation.md` 与 `.specify/features.md` 134 行，且两者亦列入 EAS lifecycle-target（plan.md:257-258），实际路径面较可辨，仅阶段限定词无定义。④「可变 plan 指涉」的实际漂移不可观察：plan.md 自 plan 提交 896b3f05d 后未再改动（git log 仅 1 条），可变性系于对可变更文档的引用属性而非已发生漂移。⑤ 工作树盲区按 git 语义与该时点仓库状态核实（只读验证，未构造脏工作树实测）。⑥ spec 子树之外（如编排器状态）是否存在另行记录的脏文件基线不在本验证读域内，无法观察；finding 的「无 push 检查」属推荐项而非 statement 四项主张。

#### `a2-F001` — verdict `pass` · 134-skill-delegation-analyze-a2-a2-f001.verdict.json

- **check `a2-F001`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: "data-model.md:192 (I-14); plan.md:88 (Constitution Check XXVI); plan.md:92 (Re-check after Phase 1 ⑤); feature-ref.md:137 (§8 复核规则); plan.md:190-258 (EAS 69 members); requirements.md:384 (SC-010); contracts/owner-and-boundaries.contract.md:25 (C-12); contracts/postprocessing-and-delivery.contract.md:26 (C-58)"
  - **evidence_supported**:
    > 1) 四处引文逐字核对吻合：data-model.md:192「变更集 ⊆ Expected Artifact Set ∪ 规格子树证据类 ∪ 注册载体 ∪ wrap-up 记录类」；plan.md:88「变更集只含 EAS 与规格子树证据类」；plan.md:92「⑤ 变更集 ⊆ Expected Artifact Set ∪ 规格子树证据类，无未定义聚合词」；feature-ref.md:137「implement 阶段的变更集必须 ⊆ `plan.md` § Expected Artifact Set（不再扩大既有文件编辑面）」。2) EAS 表（plan.md:190-258）逐行计数为 69 个成员，且该区间内检索 test-evidence/wrap-up/run-determination/exec-quant/feedback 命中 0；EAS 仅在第 257-258 行含两个 lifecycle-target 注册载体（.specify/features/134-skill-delegation.md、.specify/features.md），故「注册载体」已由 EAS 承载，而 test-evidence/ 与 wrap-up 记录确不在 EAS 中。3) 三式确非同一集合：对 test-evidence/ 类，data-model I-14 与 plan 两处允许、feature-ref §8 不允许；对 wrap-up 记录类，data-model I-14 允许（与 requirements.md:384 SC-010、C-12、C-58 的完整允许集一致）而 plan 两处与 feature-ref §8 不允许。4) 冲突落在 SC-007/SC-010 范围闭合验收与 implement 复核判据上（feature-ref.md:137 明写 implement 阶段，而 SC-007/SC-010 要求产出的 test-evidence 证据文件不在 EAS 中），具备向计划→任务/实现传播的验证门面，按 containment-claims 规则维持 HIGH。
  - **evidence_not_supported**:
    > 1)「互斥」及「任一公式作为 SC-007/SC-010 闭合判据都会把另一公式下的合法产物判为越界」在对称方向上不成立：三式为嵌套关系（feature-ref ⊆ plan ⊆ data-model/SC-010 完整公式），以 data-model I-14 / SC-010 为判据不会把 plan 或 feature-ref 下的合法产物判为越界；越界仅发生于以较窄公式为判据时（plan.md:88/92 拒 wrap-up 记录；feature-ref.md:137 拒规格子树证据文件）。2) SC-007 正文（requirements.md:381）未定义独立允许集；SC-010 自身（requirements.md:384）与 C-12/C-58 的允许集与 data-model I-14 一致，故不能断言 requirements 层 SC 文本本身自相矛盾——冲突位于 plan.md:88/92 的摘要语句与 feature-ref.md:137 的复核规则。3) 验证者无法观察 implement/review 阶段实际采用哪一式作为闭合判据，也无法观察下游产物是否真的会被判越界；该影响为基于已引文本的推断。

#### `a3-F001` — verdict `pass` · 134-skill-delegation-analyze-a3-a3-f001.verdict.json

- **check `a3-F001-check-1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/134-skill-delegation/contracts/recursion-and-declaration.contract.md:29 (C-40); .specify/specs/134-skill-delegation/tasks.md:324 (T046)"
  - **evidence_supported**:
    > Contract C-40 at recursion-and-declaration.contract.md:29 pins `execution_context_verbs` as a closed sequence containing exactly 25 backticked tokens: 19 English (delegate, delegates, delegated, delegation, invoke, invokes, invoked, dispatch, dispatches, dispatched, apply, applies, applied, call, calls, called, execute, executes, executed) + 6 Chinese (委派, 委托, 调用, 派发, 驱动, 执行), all unique (recomputed count=25). Task T046 at tasks.md:324 literally reads `execution_context_verbs` (24-member closed list per C-40) and carries the back-reference [green: contracts/recursion-and-declaration.contract.md#C-40], so the task states a member count (24) that contradicts the clause it cites as owner (25).
  - **evidence_not_supported**:
    > The claim's propagation-surface characterization to 'validator guard exact-count assertions' is beyond the cited evidence: the cited files do not show tests/contract/test_skill_delegation_validator_contract.py, so no exact-count assertion was observed. Which value (25 or 24) is intended by the requirements/owner side was not verified (requirements.md and other artifacts not read); only the contract-vs-task count disagreement is substantiated. Current implementation state of shared/declarations/facts/skill-delegation.yaml was not observed (read domain limited to cited evidence files).

#### `a3-F002` — verdict `pass` · 134-skill-delegation-analyze-a3-a3-f002.verdict.json

- **check `a3-F002-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: ".specify/specs/134-skill-delegation/contracts/owner-and-boundaries.contract.md:18 (C-08); .specify/specs/134-skill-delegation/contracts/postprocessing-and-delivery.contract.md:8 (C-46),23 (C-55); .specify/specs/134-skill-delegation/tasks.md:319 (T041),328 (T050); .specify/constitution.md:520-523 (XIX),584-588 (XXI); src/specify_cli/__init__.py:1620-1653,2537-2540,2551-2561,2761-2771; tests/contract/test_shared_reference_rewrite.py:9-12"
  - **evidence_supported**:
    > All four cited locations match verbatim: C-08 (owner-and-boundaries.contract.md:18) requires templates/skills.md and .specify/skills.md pointer sentences to be written with install-state path `.specify/shared/definitions/skill-delegation-definitions.md`; T041 (tasks.md:319) repeats 'using install-state path `.specify/shared/definitions/skill-delegation-definitions.md`'. C-46 (postprocessing-and-delivery.contract.md:8) requires templates/skills-template.md HTML-comment pointer to point at `shared/definitions/skill-delegation-definitions.md` and create-new-skill.sh header comment to carry the same pointer registration; T050 (tasks.md:328) repeats 'pointing at `shared/definitions/skill-delegation-definitions.md`'. Both templates/ and scripts/ are shipped roots (C-11, owner-and-boundaries.contract.md:24), so the same feature prescribes two incompatible path conventions for the same owner-doc pointer. Constitution XIX (constitution.md:520-523) and XXI (constitution.md:584-588) both record that the framework source copy `shared/definitions/...` 'MUST NOT be the path a downstream project is told to open' (their install-state form is `.specify/shared/...`). Install-state check: specify init copies shared/ to `.specify/shared/` (src/specify_cli/__init__.py:2761-2771), while top-level template files are copied with plain shutil.copy2 without rewrite_paths (src/specify_cli/__init__.py:2551-2561), so a `shared/definitions/...` pointer in templates/skills-template.md lands verbatim in a client project's `.specify/templates/skills-template.md`, where root `shared/` does not exist — the pointer resolves to a nonexistent path in install state. Severity rubric supports HIGH: detection-and-severity.md:134 assigns HIGH to 'Duplicate or conflicting requirement', and propagation_surface is downstream client projects (not `none`), so the MEDIUM cap does not apply; C-55 (postprocessing-and-delivery.contract.md:23) names both guard functions cited in the recommendation.
  - **evidence_not_supported**:
    > The propagation sub-claim 'pointer resolves to a nonexistent path in install state' holds only for templates/skills-template.md, not for scripts/bash/create-new-skill.sh: scripts/ is copied via copy_tree_with_rewrite (src/specify_cli/__init__.py:2537-2540) and rewrite_paths rewrites bare `shared/` to `.specify/shared/` (src/specify_cli/__init__.py:1620-1653), so the installed `.specify/scripts/bash/create-new-skill.sh` pointer would resolve. Background qualifier: existing templates/skills-template.md already carries bare `shared/definitions/...` pointers (lines 8, 13, 82) and tests/contract/test_shared_reference_rewrite.py:9-12 documents a root-relative `shared/<type>/<f>.md` template convention claiming install-time rewrite upgrades them (which top-level template files do not undergo) — so the defect is a normative conflict among this feature's C-08/T041 vs C-46/T050 (and a mismatch with actual install behavior), not a first-time code defect introduced by C-46. The literal sentences of Constitution XIX/XXI each scope their MUST-NOT rule to their own owner docs (self-explanatory-definitions.md, script-interface-definitions.md) and do not literally name skill-delegation-definitions.md; they are invoked as the general path convention. The two planned guard tests (test_template_and_scaffold_default_no_declaration, test_authoring_and_runtime_integration_pointers) do not yet exist at analyze stage, so which literal path form they will pin is unobservable.


## 5. 开放 M/L 清单（转入 implement 关注）

**终态开放 M/L = 38 条（19 MEDIUM / 19 LOW）** — 36 条 R2 carried-over open residue（a1 17 / a2 9 / a3 10，按 `r2-a*-findings.md` 的 carried/residue 表）+ 2 条 R2 新 LOW（`a1-R2-F001`、`a1-R2-F002`）。**disposition = `deferred`**（理由：analyze 门仅 CRITICAL/HIGH 阻挡；转 implement 关注）。无 `rejected`。

### 5.1 逐轮逐包 M/L 检测计数（原始读数）

| 轮次 · 包 | M | L | 小计 | 终态口径 | 明细指针 |
|---|---|---|---|---|---|
| R1 · a1 | 12 | 6 | 18 | 1 fixed（`a1-F014` MEDIUM）+ residue 11 M / 6 L = 17 | `test-evidence/analyze/a1-findings.md` |
| R1 · a2 | 3 | 6 | 9 | residue 3 M / 6 L = 9（全部 deferred） | `test-evidence/analyze/a2-findings.md` |
| R1 · a3 | 6 | 5 | 11 | 1 fixed（`a3-F008` MEDIUM）+ residue 5 M / 5 L = 10 | `test-evidence/analyze/a3-findings.md` |
| R2 · r2-a1 | 0 | 2 | 2 | 2 新增 LOW open（deferred） | `test-evidence/analyze/r2-a1-findings.md` |
| R2 · r2-a2 | 0 | 0 | 0 | 9 条 carried-over 再检出（non-new，映射 residue 9） | `test-evidence/analyze/r2-a2-findings.md` |
| R2 · r2-a3 | 0 | 0 | 0 | 10 条 carried-over 再检出（non-new，映射 residue 10） | `test-evidence/analyze/r2-a3-findings.md` |
| **合计** | **21** | **19** | **40 raw M/L** | 终态开放 **19 M / 19 L = 38**（36 residue + 2 新 LOW） | 6 份 findings 文件 |

### 5.2 终态开放 M/L（38 条 = 19 M / 19 L）

| 来源包 | M | L | 代表性 id / 一句话 | 明细指针 |
|---|---|---|---|---|
| a1 residue（17） | 11 | 6 | `a1-F005`（M · SC-010 缺「不依赖未落地 delegation-reuse carrier」不变量）；`a1-F006`（M · Q-02 仍 deferred vs plan 已裁定）；`a1-F008`（M · FR-011 必需字段开放）；`a1-F012`（M · 声明文法边界缺口）；`a1-F017`（L · 审计扫描面/非功能义务未入需求）；`a1-F020`（L · Citation convention 被正文闭集字面量复制违反） | `r2-a1-findings.md`（carried/residue 表）· `a1-findings.md`（正文） |
| a1 R2 new（2） | 0 | 2 | `a1-R2-F001`（L · CL2 证据指针仍指向未刷新的 `checklist-gates.txt`）；`a1-R2-F002`（L · FR-032 严格清单未列 `shared/declarations/contract.yaml` append-only 登记） | `r2-a1-findings.md` |
| a2 residue（9） | 3 | 6 | `a2-R2-F001`↔a2-F002（M · T-003 11 vs 9 计数）；`a2-R2-F002`↔a2-F003（M · R-06 13 vs 20）；`a2-R2-F003`↔a2-F004（M · 归一化类型域/比较键）；`a2-R2-F004`↔a2-F005（L · Project Structure 注释计数）；`a2-R2-F007`↔a2-F008（L · `--repo` 缺省规则） | `r2-a2-findings.md`（Residue Rows 表） |
| a3 residue（10） | 5 | 5 | `a3-R2-F001`↔a3-F003（M · 跨契约复述 duplication）；`a3-R2-F003`↔a3-F005（M · client-install/树模式不可判定无 fixture）；`a3-R2-F004`↔a3-F006（M · inbound/negation 排除组无夹具）；`a3-R2-F006`↔a3-F009（L · C-56 `test_evidence/` 拼写）；`a3-R2-F010`↔a3-F013（L · baseline header 悬空指针） | `r2-a3-findings.md`（Residue rows 表） |
| **合计** | **19** | **19** | 全量 38 条明细见上述 findings 文件（本节不复制正文） | — |

### 5.3 终态开放 M/L 类别计数与 disposition

- **按类别（38 条）**: inconsistency 18 · ambiguity 10 · underspecification 5 · coverage-gap 3 · duplication 2 · constitution 0 · feature-linkage 0。
  - 其中 residue 36 条：inconsistency 16 · ambiguity 10 · underspecification 5 · coverage-gap 3 · duplication 2；R2 新 LOW 2 条：inconsistency 2。
- **按严重级**: MEDIUM 19 / LOW 19（residue 36 = 19 M / 17 L；新 LOW 2）。
- **disposition**: 全部 `deferred`（理由：analyze 门仅 CRITICAL/HIGH 阻挡；转 implement 关注）；`rejected` 0。
- 口径 §7：LOW/MEDIUM only → proceed with suggestions。

## 6. 报告面：Coverage Summary / Feature Linkage / Constitution Alignment / Metrics

### 6.1 Coverage Summary

| 核对项 | 读数（可由输入复算；R2 复核读数） | 结论 |
|---|---|---|
| 需求制品 | `requirements.md` 465 lines（validate-requirements 口径）/ 44 definition rows / 15 shared strings；FR **34**（FR-001…FR-034 连续唯一，全部含 MUST）/ SC **10**（Path final 6 · supporting 4）/ 15 STR（STR-001…STR-015）/ A 16 / RS 6 / EP 6（verified 5 / unverified 1〔EP-005〕）/ Q 4 / US 7 / 验收场景 28 / Edge Cases 25 / 边界表 11 行（9 否 + 2 是）/ 矩阵 8 行 / 显式排除 8 条 / Key Entities 8 条 / Clarifications 11 条；`validate-requirements.py` status ok 0 error / 0 warning；`TODO/TKTK/???` 0；`[[STR-NNN]]` 124 处全部可解析；**34/34 FR** 被 SC 行列出；25 FR 被 RS 引用 + 9 FR 在不占 RS 行清单 = 34；10 条 Measurement Source 齐备 | 结构完整 |
| 契约 | 4 文件 / **60 条款 C-01…C-60**（连续唯一；per-file 12/12/15/21 与标题范围一致）；全部 md-bold-closed 形式；FR-001…FR-034 与 SC-001…SC-010 全被引用且零越界；STR-001…STR-015 全被引用 | 闭合 |
| 条款覆盖 / 任务 | **91 rows T001–T091** 连续唯一；**60 个 `[green:]` claims 每条款恰一次（60/60 unique，合同内升序，DoD-8 满足）**；34/34 FR、10/10 SC 出现在任务 `承载`；`[blockedBy]` 全部指向更早存在任务且无环；`[P]` 集文件互斥；`[USn]` 仅在 story 相位；Tests Mode ON（T004–T007 先于 T008 红跑）；守卫清单 31 函数（11+12+4+4）落于 T004–T007 且由 T080 计数；2 mutation drills ↔ C-55/T081；6 个受钉既有测试文件 ↔ T074–T079 1:1；覆盖表 76 行 = 69 expected-artifact + 7 affected-pinned-test；`coverage-baseline.txt` 785 unique entries、base-sha `5e2d87eb3bfa`、零 134 条目；`validate-tasks.py` PASS 0/0 | 覆盖闭合；残余见 §5 |
| 检查清单问责（pass H） | quality checklist 40 items（CHK001…CHK040 连续唯一；0 勾选；40/40 追溯锚；40/40 维度标签；FR 34/34 + SC 10/10；**44 个不重复 Cnn 契约条款引用**）；`[Gap]` 0 条 ⇒ unchecked + unraised + undispositioned = 0；`checklists/requirements.md` 历史清单原样保留；`validate-checklist.py` ok 0/0（104 lines / 40 items / traceable 40 / ratio 1.0） | 欠账 0 |
| 计划 / 设计面 | Constitution Check 26 行（I–XXVI）= 25 Pass + 1 Partial（XIV）+ 0 Fail；Decision Tensions T-001…T-003 六字段齐全；EAS 69 成员 = 11 standard-spec-stage + 46 feature-delivery + 10 pinned-test + 2 lifecycle-target；EAS 快照 `eas-snapshot-896b3f05d.txt` member_count 69 / `list_sha256 269f456e…` 复算一致；Mirror Obligations 11 行（10 镜像 + 1 no-mirror）；FIS affected 6 个既有测试文件；data-model E-01…E-13 / I-01…I-14 / V-01…V-20；quickstart S-1…S-11 | 除已记录 M/L 外闭合 |
| Repair gates（repair-r1） | 全部通过（读数见 §1 末条与 `repair-r1-gates.txt`） | 通过 |
| Zero-finding floor | R2 非零 finding（2 新 LOW + 36 carried residue；C/H 0）→ 无验证波；R2 三包以全量机械复核取代抽样：r2-a1 复核 requirements/checklist 结构计数与 34 FR/10 SC/44 Cnn 引用；r2-a3 全量复核 4 contracts/60 clauses/91 tasks/60 green claims/FR 34/34/SC 10/10；r2-a2 全读域复核（无新发现） | 不适用（全量机械复核非抽样） |

### 6.2 Feature Linkage Summary

| 核对项 | 读数 | 结论 |
|---|---|---|
| 注册表 `.specify/features.md` | `Total Features` 127 且数据行 127；134 行 Status `Planned`、Details `.specify/features/134-skill-delegation.md`、Spec Path `.specify/specs/134-skill-delegation/requirements.md`；含 requirements/clarify/plan/tasks/checklist 五段 dated 记录 | 链接在；状态 `Planned` |
| 详情 `.specify/features/134-skill-delegation.md` | Feature ID 134；Status `Planned`（与 features.md 一致）；Status Tracking requirements → clarify → plan → tasks → checklist 一致；Last Updated 含 checklist 记录；Readers/Reading scenario 在文首 | 链接在；状态一致 |
| 绑定与候选 | requirements Related Feature 候选 12（013/019/027/028/058/060/083/095/096/122/123/131）全「不改绑」，与 A-03/Q-01/Clarification 一致；两注册载体 feature id/name 一致 | 一致 |
| 备注 | repair-r1/analyze 记录尚未写入 IDX/DET 阶段阶梯属进行中的 analyze 阶段（不判 finding） | — |
| **Feature Linkage %** | in-domain 可机械计算 100%：FR→clauses 34/34 · SC→evidence 10/10 · clause 覆盖 60/60 · tasks↔FR/SC 34/34、10/10 · 标签/绑定一致 | **100%**（in-domain） |

### 6.3 Constitution Alignment Issues

| 核对项 | 读数 |
|---|---|
| **终态开放 CRITICAL 宪法冲突** | **0 条**（本线无 CRITICAL 宪法冲突；无开放原则违背级 finding） |
| 全原则扫描 | a3（contracts + tasks + constitution 读域）全量扫描 **26 条原则 I–XXVI**：0 confirmed conflicts；注记：IV red-first 保持（T004–T008）；XIV 的跨契约复述（a3-R2-F001）为 duplication 风险而非三重复规则违规；XIX/XXI 安装态路径已对齐（a3-F002 闭合）；XXV 委托保真窗口/SHA 在 C-12/T003/T087 钉住；XXVI gitignore 两校验点在 Format + GATE-6 |
| a1 / a2 域（pass D） | 宪法正文对 a1/a2 读域为 cross-domain，未作为判定依据；无域内宪法冲突 finding |
| 结论 | **Constitution Alignment Issues（开放）= 0 条** |

### 6.4 Unmapped Tasks

- **Unmapped Tasks = 0**：91/91 任务行均有相位归属与 `承载` 段；34/34 FR 与 10/10 SC 出现在任务 `承载`；60/60 条款各被唯一 `[green:]` 任务认领；`[blockedBy]` 端点全部存在且无环（r2-a3 机械复核）。
- Advisory（不造成未映射任务）：开放 M/L 中的 C-55/C-44 守卫覆盖缺口（a3-R2-F003/F004）与 DoD-9 记录位置（a3-R2-F009）等，见 §5。

### 6.5 Systemic Observations

1. **跨契约复述与同步漂移簇（cluster，不抬高任何单行 severity）**: C-10/C-54/C-59 引擎保护键复述（C-54 较窄）、C-12/C-58 范围闭合基准复述（repair-r1 已部分收敛）、跨制品计数漂移（a2-R2-F001 11 vs 9、a2-R2-F002 13 vs 20、a2-R2-F004 7 vs 5+2、a2-R2-F005 10 vs 11）。
2. **「欠指定 / 边界未闭合」簇**: FR-011 必需字段开放、FR-013 返回者身份/`harness` 解析、FR-009 多理由优先级、`inline-session` 是否计入委派边、声明文法边界（重复 H2/注释/malformed 优先级）、「合格单元」「具权调用者」定义、a2-R2-F003 归一化比较键、a2-R2-F007 `--repo` 缺省、a3-R2-F008 `--action` 缺省。
3. **「守卫覆盖缺口」簇**: C-36/C-37 的 `client-install` / 树模式不可判定无 fixture（a3-R2-F003）；C-41 五排除组 vs C-44 `(a)…(g)` 夹具（a3-R2-F004）；DoD-9 mutation drill 记录位置（a3-R2-F009）。
4. **路径/拼写字面漂移簇**: `test_evidence/` vs `test-evidence/`（a2-R2-F006、a3-R2-F006）、baseline header 悬空指针（a3-R2-F010）、CL2 滞后证据指针（a1-R2-F001）、`contract.yaml` 未入 FR-032 严格清单（a1-R2-F002）。
5. **修复与验证轨迹**: R1 7 HIGH 全部 confirm 并由 repair-r1 7/7 闭合（无 downgrade/reject），顺带闭合 2 条 MEDIUM（a1-F014、a3-F008）；R2 全量复跑新增 0 C/H/M、仅 2 条新 LOW；全部残余 M/L 转 implement 关注。

### 6.6 Metrics

- **Total Reqs**: 34 FR + 10 SC（另 7 US / 28 验收场景 / 25 Edge Cases / 16 A / 6 RS / 6 EP / 4 Q / 15 shared strings STR-001…STR-015 / 11 Clarifications）。
- **Tasks**: 91 行（T001…T091）/ 10 相位（Phase 1–10）/ 60 `[green:]` claims（60 distinct clauses）/ DoD 10 / GATE 6 / 25 `[P]` 任务（T001–T003、T004–T007、T051–T058、T060–T062、T074–T079、T088；a3 R2 复核）。
- **Coverage %**: clauses 60/60 claimed（100%）；FR claimed 34/34（100%）；FR→clauses 34/34；SC→evidence 10/10；FR/SC 任务引用 34/34、10/10（100%）；quality checklist 契约条款引用 44 个不重复 Cnn。
- **Feature Linkage %**: in-domain 100%（FR 34/34 + SC 10/10 映射完整；两注册载体绑定一致）。
- **Finding 总量（全轮新增 raw）**: 47 条（R1 45 / R2 2）→ **CRITICAL 0 / HIGH 7 / MEDIUM 21 / LOW 19**。
- **经确认 C/H**: 7 条（全部 HIGH；confirm 7 / downgrade 0 / reject 0）；全部已闭合（repair-r1）。
- **Carried dispositions（R1 45 条）**: fixed 9 / deferred 36 / rejected 0。
- **终态开放 M/L（38 条）类别计数**: inconsistency 18 · ambiguity 10 · underspecification 5 · coverage-gap 3 · duplication 2 · constitution 0 · feature-linkage 0；**CRITICAL 0 / HIGH 0**；MEDIUM 19 / LOW 19。
- **Metrics（§6 报告面计数，终态开放读数）**: Ambiguity 10 · Duplication 2 · Inconsistency 18 · Critical 0。
- **验证波**: sent 7 → confirm 7 / downgrade 0 / reject 0（downgrade 率 0/7；reject 率 0/7）。
- **门读数**: R2 新增经确认 C/H = 0；前轮经确认 C/H unresolved/partial = 0 → **门判定 PASS**。
- **清单欠账**: 0（quality checklist `[Gap]` 0 条 → unchecked+unraised+undispositioned = 0）。
- **Rerun delta 摘要**: Resolved Since Last Run = 9（fixed 9）；New Since Last Run = 2（C0/H0/M0/L2）；carried over：confirmed C/H 0 unresolved（7/7 fixed）· open M/L residue 36（deferred）。

## 7. Rerun delta

**口径**: R2 为全量复跑（repair-r1 触碰 3/3 声明域 + 跨制品类契约面变更，incremental 的 full-rerun 强制条件成立）。R2 的 carried-over 项：a1 在 carried/residue 表中保留 R1 id（无新 R2 id）；a2/a3 以新 R2 id 再检出并携带 `carried_from` 映射；全部 carried disposition 取自 `r2-a*-findings.md` 的 carried/residue 表。

### 7.1 R1（首轮）
- 无前轮基线；首轮检测 45 条（C 0 / H 7 / M 21 / L 17：a1 22 / a2 10 / a3 13）；经确认 C/H 7 条（7/7 confirm）→ repair-r1 `9be09ff18` 闭合（7/7；另顺带闭合 2 条 M：a1-F014、a3-F008）。

### 7.2 R2 vs R1（修复提交 `9be09ff18` 后全量复跑）
- **Resolved Since Last Run（9 条）**: `a1-F001`、`a1-F002`、`a1-F003`、`a1-F004`、`a1-F014`、`a2-F001`、`a3-F001`、`a3-F002`、`a3-F008` — repair-r1 `9be09ff18`（closed 7/7 确认 HIGH + 2 条 M 顺带闭合；U4 PASS）；R2 carried dispositions 表逐条 `fixed`。
- **New Since Last Run（2 条新发：C 0 / H 0 / M 0 / L 2）**: `a1-R2-F001`、`a1-R2-F002`；无新增 C/H → 无验证波。
- **carried over（确认 C/H）**: 7 条全部 `fixed`（unresolved 0 / partial 0）；**carried over open M/L（residue）**: 36 条（a1 17 / a2 9 / a3 10），全部 `deferred`；**rejected**: 0。

**Headline**: 前轮 7 条经确认 HIGH 全部清零（已闭合，逐条附闭合证据）与 R2 全量复跑未见新确认 C/H（0）为两个独立陈述；本报告二者同时成立。

## 8. 轮次记录字段、只读声明、输入质量记录与限制

### 8.1 轮次记录（Round records）

- **R1 域（三个文件级互斥读域）**: a1 = `requirements.md`、`checklists/requirements.md`、`checklists/requirements-quality-2026-12-21.md`、`.specify/features.md`（134 行）、`.specify/features/134-skill-delegation.md`；a2 = `plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`；a3 = `contracts/`、`tasks.md`、`coverage-baseline.txt`、`.specify/constitution.md`。首轮全量检测，无复用域。
- **R1 repair 触碰（repair-r1 `9be09ff18` + gates `9afc0a81b`）**: 触碰 **3/3** 声明域 — a1 域：`requirements.md`、`checklists/requirements-quality-2026-12-21.md`、`checklists/requirements.md`；a2 域：`plan.md`、`research.md`、`data-model.md`、`feature-ref.md`；a3 域：`contracts/{owner-and-boundaries,recursion-and-declaration,postprocessing-and-delivery}.contract.md`、`tasks.md`。证据/快照：`verbatim-check.txt`、`eas-snapshot-896b3f05d.txt`、`dirty-file-baseline.txt`、`repair-r1-plan-edits.txt`、`repair-r1.md`、`repair-r1-gates.txt`；7 条 PLAN-EDIT 声明全 `minor`（audit `classification=declared`）。
- **R2 全量复跑原因**: repair-r1 触碰 3/3 声明域（> 半数遍历域）+ 修复跨制品类改变了契约面（requirements FR/SC、plan/data-model/contracts、tasks/checklists）→ incremental re-check 协议的 **full-rerun 强制条件成立**；R2 对 3 个域全量重检。
- **R2 复用声明**: **无 untouched-domain 复用**（3/3 域均被触碰并全量重检；无声明路径哈希复用）。
- **R2 域**: 与 R1 相同的三个读域，并各自附加 R1 findings 与 repair/快照证据（r2-a1 另读 `a1-findings.md`、`repair-r1.md`、`eas-snapshot-896b3f05d.txt`、`dirty-file-baseline.txt`、`verbatim-check.txt`；r2-a2 另读 `a2-findings.md`；r2-a3 另读 `a3-findings.md`）。
- **R2 carried disposition（逐条汇总）**: a1：fixed 5（`a1-F001`–`F004`、`a1-F014`）/ deferred 17 / rejected 0；a2：fixed 1（`a2-F001`）/ deferred 9 / rejected 0；a3：fixed 3（`a3-F001`、`a3-F002`、`a3-F008`）/ deferred 10 / rejected 0；合计 **fixed 9 / deferred 36 / rejected 0**。

### 8.2 只读声明、输入质量记录与限制

- **唯一写面**: 本文件（`.specify/specs/134-skill-delegation/test-evidence/analyze/merged-report.md`）、`.specify/specs/134-skill-delegation/test-evidence/analyze.jsonl`（保留既有 7 行 `verifier-dispatch` 原样，append-only 追加 1 行 E3 `stage-status`）、Wrap-up 记账（Run Determination 记录 `.specify/session/…`；Exec Quant 记录 `.specify/exec-quant/records/…`；Feedback 条目 `.specify/feedback/…`；close-out receipt `.specify/retention/closeout/…`）。未修改任何 findings / verdict / repair 记录 / 规格制品；未提交其他文件；未 push；未派发；未加载驱动技能；未写 `journal.md`；未写状态脊。
- **输入异常/质量记录**:
  - 6 份 findings 中 `a1-findings.md`、`r2-a1-findings.md` 带「未发现异常」fast-fail 行；`a2-findings.md`、`a3-findings.md`、`r2-a3-findings.md` 未单列异常行且文件内未记录异常；`r2-a2-findings.md` 带「异常行：未发现异常」。6 份均无 `ANOMALY:` 项。
  - `repair-r1.md` 无 `ANOMALY:` 行；状态脊 U3 记录「异常行：无（Findings closed 7/7）」。
  - 7 份 verdict 全 `verdict=pass`，8 个 check 全 `result=confirm`、`severity_after=HIGH`，两边界字段完整；`a1-F002` 含 2 个 check（C1 证据复核 + C2 严重级评估），其余 6 份各 1 个 check。
  - R2 a2/a3 的 findings 标题使用新 R2 id 并标注 `carried over` / `carried_from` 映射；归并计数按“新增”与“carried-over 再检出”分列，不重复计入新增。
- **限制**:
  - 三包 read domain 为文件级互斥；cross-domain 事项仅作提及、未作判定依据。
  - M/L 未经独立验证（按 §5.5 免验）；终态开放 M/L 以 R2 全量复跑读数 + residue/carried 表为准。
  - R2 无 C/H → 无验证波；R2 覆盖核算为全量机械复核（非抽样）。
  - VERDICT / findings 的原始判定与严重级未被本归并改写；全部逐条明细保留在各 `*-findings.md` 与 `repair-r1.md`。

---

_归并完成：2026-12-21 · stage-integrator · 输入 counts: findings 6 份 / repair 记录与快照 6 份 / verdict 7 份（8 checks）/ gates 1 份 · 写面 2 文件（merged-report.md + analyze.jsonl）+ Wrap-up 记账_
