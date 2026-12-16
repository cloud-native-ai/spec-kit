# analyze 合并报告 — 127-deterministic-checklist-gate

- **Line / stage**: `127-deterministic-checklist-gate` / `analyze`（8 轮收敛 + stage-integrator 确定性归并）· run `r20261216T075306Z-127a` · 2026-12-16
- **归并者**: stage-integrator 确定性归并；本报告为 analyze 阶段的唯一合并分析报告（E3 行见 `test-evidence/analyze.jsonl`）
- **归并规则（确定性）**: 轮次时间序 `R1 → R2 → … → R8`；轮内包序 `a1 → a2 → a3`；节内按 finding id 字典序；跨包重复 id 先声明先得（保留指针指向被抑制副本）。**跨包/跨轮重复 finding id 实测 = 0**（328 个 finding 定义 id 全量唯一）。
- **输入 findings（24 份 + 7 份修复记录，全部只读）**: R1 `a{1,2,3}-findings.md`；R2 `r2-a{1,2,3}-findings.md`；R3 `r3-a{1,2,3}-findings.md`；R4 `r4-a{1,2,3}-findings.md`；R5 `r5-a{1,2,3}-findings.md`；R6 `r6-a{1,2,3}-findings.md`；R7 `r7-a{1,2,3}-findings.md`；R8 `r8-a{1,2,3}-findings.md`；`repair-r{1..7}.md`
- **输入 verdict（23 份，全 `confirm`）**: R1 9 + R2 4 + R3 3 + R4 2 + R5 2 + R6 2 + R7 1；R8 无 C/H 无验证波（`wp/127-deterministic-checklist-gate-*.verdict.json`）
- **输入轮次闸门读数（7 份）**: `test-evidence/repair-r{1..7}-gates.txt`；每轮 analyze 派发与门判定记录经状态脊 `.specify/state/127-deterministic-checklist-gate.md`（只读引用，未改写）
- **四态词表归一**: `fixed` / `resolved` → **已闭合**；`partially` / `partially-resolved` → **部分**；`open` / `unresolved` → **未闭合**；`deferred`（具名延后）→ **具名延后**。
- **前轮 C/H 四态判定依据**: `repair-r{n}.md` 的 `Findings closed N/N`（逐条点名）+ 状态脊各轮 U4 判定 `PASS`（repair-r1..r7 均 PASS；R8 U3/U4 门判据行记录「前七轮经确认 C/H 全部已由 repair-r1..r7 闭合且每轮 U4 验证」）；本线各轮均为全量重读，不在 findings 内携带前轮 id 的 residue 行。
- **归并原则**: 不改变任何输入包内的判定、严重级与四态原文；只做归并、计数与门读数；全部计数可由上述输入逐条复算。

## 1. 收敛轨迹（Convergence trajectory）

| 轮次 | 包（派发顺序） | 新增 C | 新增 H | 新增 M | 新增 L | 前轮 C/H 四态（已闭合 / 部分 / 未闭合 / 具名延后） | 独立验证波 sent / confirm / downgrade / reject | 修复提交 |
|---|---|---|---|---|---|---|---|---|
| R1 | a1 → a2 → a3 | 2 | 7 | 20 | 13 | n/a（首轮检测） | 9 / 9 / 0 / 0 | `c019f41e3`（repair-r1：9/9 确认 C/H 闭合） |
| R2 | r2-a1 → r2-a2 → r2-a3 | 1 | 3 | 29 | 13 | **已闭合 9 · 部分 0 · 未闭合 0 · 具名延后 0**（前 1 轮累计经确认 C/H；repair-r1，每轮 U4 PASS） | 4 / 4 / 0 / 0 | `f6aeea58c`（repair-r2：4/4 确认 C/H 闭合） |
| R3 | r3-a1 → r3-a2 → r3-a3 | 1 | 2 | 25 | 14 | **已闭合 13 · 部分 0 · 未闭合 0 · 具名延后 0**（前 2 轮累计经确认 C/H；repair-r1..r2，每轮 U4 PASS） | 3 / 3 / 0 / 0 | `5db624b36`（repair-r3：3/3 确认 C/H 闭合） |
| R4 | r4-a1 → r4-a2 → r4-a3 | 0 | 2 | 23 | 13 | **已闭合 16 · 部分 0 · 未闭合 0 · 具名延后 0**（前 3 轮累计经确认 C/H；repair-r1..r3，每轮 U4 PASS） | 2 / 2 / 0 / 0 | `cc42c6ccf`（repair-r4：2/2 确认 C/H 闭合） |
| R5 | r5-a1 → r5-a2 → r5-a3 | 0 | 2 | 26 | 16 | **已闭合 18 · 部分 0 · 未闭合 0 · 具名延后 0**（前 4 轮累计经确认 C/H；repair-r1..r4，每轮 U4 PASS） | 2 / 2 / 0 / 0 | `6eb93f4bb`（repair-r5：2/2 确认 C/H 闭合） |
| R6 | r6-a1 → r6-a2 → r6-a3 | 0 | 2 | 23 | 13 | **已闭合 20 · 部分 0 · 未闭合 0 · 具名延后 0**（前 5 轮累计经确认 C/H；repair-r1..r5，每轮 U4 PASS） | 2 / 2 / 0 / 0 | `6a652f9fa`（repair-r6：2/2 确认 C/H 闭合） |
| R7 | r7-a1 → r7-a2 → r7-a3 | 0 | 1 | 28 | 13 | **已闭合 22 · 部分 0 · 未闭合 0 · 具名延后 0**（前 6 轮累计经确认 C/H；repair-r1..r6，每轮 U4 PASS） | 1 / 1 / 0 / 0 | `5bccc7b67`（repair-r7：1/1 确认 C/H 闭合） |
| R8 | r8-a1 → r8-a2 → r8-a3 | 0 | 0 | 18 | 18 | **已闭合 23 · 部分 0 · 未闭合 0 · 具名延后 0**（前 7 轮累计经确认 C/H；repair-r1..r7，每轮 U4 PASS） | 0 / 0 / 0 / 0（无 C/H，无验证波） | —（无新增 C/H，无 repair-r8；HEAD 保持 `5bccc7b67`） |
| **合计** | 24 包 | **4** | **19** | **192** | **113** | **已闭合 23 · 部分 0 · 未闭合 0 · 具名延后 0** | **23 / 23 / 0 / 0** | 7 份修复提交（repair-r1..r7） |

**逐包新增计数（检测原始读数，可由各 findings 文件复算）**

| 轮次 | 包 | C | H | M | L | 合计 |
|---|---|---|---|---|---|---|
| R1 | a1 | 0 | 3 | 9 | 3 | 15 |
| R1 | a2 | 0 | 2 | 5 | 6 | 13 |
| R1 | a3 | 2 | 2 | 6 | 4 | 14 |
| R2 | r2-a1 | 0 | 1 | 14 | 5 | 20 |
| R2 | r2-a2 | 0 | 0 | 5 | 4 | 9 |
| R2 | r2-a3 | 1 | 2 | 10 | 4 | 17 |
| R3 | r3-a1 | 0 | 1 | 14 | 4 | 19 |
| R3 | r3-a2 | 0 | 0 | 4 | 5 | 9 |
| R3 | r3-a3 | 1 | 1 | 7 | 5 | 14 |
| R4 | r4-a1 | 0 | 1 | 13 | 3 | 17 |
| R4 | r4-a2 | 0 | 0 | 4 | 6 | 10 |
| R4 | r4-a3 | 0 | 1 | 6 | 4 | 11 |
| R5 | r5-a1 | 0 | 0 | 12 | 5 | 17 |
| R5 | r5-a2 | 0 | 0 | 4 | 5 | 9 |
| R5 | r5-a3 | 0 | 2 | 10 | 6 | 18 |
| R6 | r6-a1 | 0 | 2 | 15 | 3 | 20 |
| R6 | r6-a2 | 0 | 0 | 4 | 4 | 8 |
| R6 | r6-a3 | 0 | 0 | 4 | 6 | 10 |
| R7 | r7-a1 | 0 | 0 | 14 | 4 | 18 |
| R7 | r7-a2 | 0 | 1 | 4 | 4 | 9 |
| R7 | r7-a3 | 0 | 0 | 10 | 5 | 15 |
| R8 | r8-a1 | 0 | 0 | 11 | 11 | 22 |
| R8 | r8-a2 | 0 | 0 | 3 | 2 | 5 |
| R8 | r8-a3 | 0 | 0 | 4 | 5 | 9 |
| **合计** | 24 包 | **4** | **19** | **192** | **113** | **328** |

- **全轮合计** 328 条 finding 定义（R1 42 / R2 46 / R3 42 / R4 38 / R5 44 / R6 38 / R7 42 / R8 36）；新增原始 **C 4 / H 19 / M 192 / L 113**。
- **23 条原始 C/H 的验证后分解**: confirm 23 · downgrade 0 · reject 0 → **经确认 C/H 共 23 条**（R1 9 + R2 4 + R3 3 + R4 2 + R5 2 + R6 2 + R7 1；R8 0）。
- **验证波合计**: sent 23 / confirm 23 / downgrade 0 / reject 0（downgrade 率 0/23；reject 率 0/23）。
- **前轮 C/H 四态口径**: 仅统计「经确认 C/H」；R(n) 行统计前 n-1 轮累计经确认 C/H 在该轮判定时点的状态；终态 23/23 已闭合。
- **修复轮确定性门读数（repair-r1..r7，7 份 gates 一致）**: `validate-requirements.py` 0 error / 0 warning；`validate-tasks.py` PASS 0/0；`pre-analyze-check --stage requirements|plan|tasks` 均 decision=pass errors=0（advisories=72，均为预期 missing-path 类）；`decomposition-check --mode tasks` decision=proceed（fr_count 28 / task_count 48 ≤ 120/160）；`validate-decision-tensions.py` status ok 0 error / 0 warning（3 records）；`account-clause-coverage.py` claimed clauses 42 / FR 28/28 / uncovered beyond baseline 0 / status ok（1 条既有 `clause-unparsable` 跨 corpus warning，0 error）。

## 2. 最终门判据读数（Final gate reading）

| 判据 | 读数 | 判定 |
|---|---|---|
| ① R8 新增经确认 CRITICAL/HIGH = 0 | R8 三包原始检测：C 0 / H 0（r8-a1 0/0、r8-a2 0/0、r8-a3 0/0）→ 无 C/H 可派发验证波（sent 0）→ **经确认 C/H = 0** | **通过** |
| ② 全部前轮经确认 C/H 的 unresolved/partial = 0 | 前轮经确认 C/H 共 **23** 条（9+4+3+2+2+2+1）：R1 9（a1-F001/F002/F003、a2-F001/F002、a3-F001/F002/F013/F014）· R2 4（r2-a1-F001、r2-a3-F001/F002/F003）· R3 3（r3-a1-F001、r3-a3-F001/F002）· R4 2（r4-a1-F001、r4-a3-F001）· R5 2（r5-a3-F001/F002）· R6 2（r6-a1-F001/F002）· R7 1（r7-a2-F001）→ 四态 **已闭合 23 · 部分 0 · 未闭合 0 · 具名延后 0** → unresolved/partial = **0** | **通过** |

**门判定：PASS**。

- 两条读数为真且互不替代（rerun-delta 纪律）：① **新检出干净的复跑**——R8 新增经确认 C/H = 0（R8 原始 C 0 / H 0，无验证波）；② **前轮账已清零**——前轮 23 条经确认 C/H 全部有闭合证据：逐条由 repair-r1..r7 的 `Findings closed N/N` 点名，对应提交 `c019f41e3` / `f6aeea58c` / `5db624b36` / `cc42c6ccf` / `6eb93f4bb` / `6a652f9fa` / `5bccc7b67`，且每轮 U4 判定 PASS。终态四态：已闭合 23 · 部分 0 · 未闭合 0 · 具名延后 0 → unresolved/partial = 0。
- 非门阻塞项：终态开放 M/L **36 条**（18 MEDIUM / 18 LOW，R8 全量重读读数，见 §5）；口径 §7「LOW/MEDIUM only → proceed with suggestions」，转 implement 关注。
- 本线无 downgrade / reject（23/23 verdict `confirm`，severity_after 与原严重级一致）；无 Unvalidated Findings 附录。未改写任何输入判定或严重级。

## 3. 归并主表（经确认 CRITICAL/HIGH · 23 条）+ 逐轮 × 包明细

### 3.1 主表：经确认 CRITICAL/HIGH（23 条，全部已闭合）

| ID | Category | propagation_surface | Severity | Location(s) | Summary | Disposition |
|---|---|---|---|---|---|---|
| a1-F001 | inconsistency | plan contracts（校验器常量/规则清单）→ `shared/guidelines/checklist-methodology.md` 与 `scripts/python/validate-checklist.py` 的定义分工 → 守卫测试与 SC-002 验收 | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/requirements.md:229` (FR-014) · `:317` (RS-010) · `:348` (SC-002) | 闭合词汇/阈值的单一定义点归属矛盾：FR-014/FR-017（引擎模块级常量）vs SC-002/RS-010（方法指引单一定义点）。 | 已闭合 — repair-r1 `c019f41e3`：SC-002/RS-010/US3 叙述对齐 FR-014/FR-017（规则叙述与示例归方法指引 owner 页，闭合词汇/阈值只按路径+常量名引用引擎常量）。 |
| a1-F002 | inconsistency | `skills/internal/create-checklist/SKILL.md` 调用点 → tasks 的实施行 → `tests/contract/test_checklist_gate.py` 守卫与 `test-evidence/checklist-validator-*.json` 证据契约 | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/requirements.md:239` (FR-018) · `:240` (FR-019) · `checklists/requirements-quality-2026-12-16.md:50` (CHK019) | FR-018 调用命令串缺 `--json`，同句却要求写入该次 `--json` 输出，且与 FR-019 的 U4 复跑命令形态不一致。 | 已闭合 — repair-r1：FR-018 命令串补 `--json`，与 FR-019 一致。 |
| a1-F003 | coverage-gap | SC-009 验收门（含结构不变量与违规计数）→ plan EAS 类目 → implement 范围闭合检查/tasks 证据 | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/requirements.md:258` (FR-028) · `:355` (SC-009) · `checklists/requirements-quality-2026-12-16.md:77` (CHK034) | SC-009/FR-028 允许差异集未覆盖 `checklists/` 下 dated checklist 产物类（已产出 `requirements-quality-2026-12-16.md`），包含性判据不闭合。 | 已闭合 — repair-r1：FR-028/SC-009 比较单元显式纳入 `checklists/` 下后续阶段 dated checklist 产物类。 |
| a2-F001 | inconsistency（跨制品语义冲突） | 引擎实现 `scripts/python/validate-checklist.py` 的 CLI 退出码/status 语义 + `tests/contract/test_checklist_validator.py` 契约断言（cross-domain：`contracts/engine-interface.contract.md` 未读；若其已裁定，需以同一裁定改齐另一份制品） | HIGH（validated: confirm） | `plan.md:73`（PA4）· `plan.md:141`（T-002 decision；标题 `plan.md:139` 自相张力）· `data-model.md:86-87`（E-12 退出码）· `data-model.md:128-129`（V-03）· `data-model.md:34-35`（E-4） | 显式非法 `--repo` 语义互斥：plan PA4/T-002（仅 `file-line` 降级、无 error 退出 0）vs data-model E-12/V-03（退出 2）。 | 已闭合 — repair-r1：按 C-04 对齐 —— 显式给出且非存在目录的 `--repo` → 退出 2；未给 `--repo` 且默认仓库根不可解析 → `file-line` degraded + `repo-unresolvable` warning + 总 `status=degraded`（无 error 退出 0）；plan/data-model 同步。 |
| a2-F002 | inconsistency（包含性封闭 / containment closure） | SC-009（成功判据）及其变更集归类/逐字节核对记录；下游 `tasks.md` / `verification.md` 的 SC-009 证据（cross-domain：requirements.md 的 SC-009 原文未读，本发现仅依据域内三处条款与 EAS 枚举） | HIGH（validated: confirm） | `plan.md:65`（Constraints）· `data-model.md:121-122`（I-12）· `plan.md:519`（Evidence-sink class）· `plan.md:80`（PA11）· `plan.md:175`（Project Structure） | SC-009 包含性封闭允许集不含 `checklists/` 后续阶段产物（PA11 写「按阶段规则另行计入」），与闭合公式互斥。 | 已闭合 — repair-r1：`checklists/` 纳入 Evidence-sink class / 证据落点类（plan Constraints/PA11/Re-check/目录树/Evidence-sink class、data-model E-15/I-12、feature-ref SC-009）。 |
| a3-F001 | coverage-gap | `tests/unit/test_validate_checklist.py` + `tests/contract/test_checklist_validator.py` → T006 red run, T021/T022 verification, C-22/C-37, FR-009–FR-013 | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/tasks.md:180` (T003), `:181` (T004), `:218` (T021), `:219` (T022); `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:14` (C-22); `.specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md:12` (C-37) | 无任务编写三条 lint 规则（`scope-predicate-drift` / `modal-verb-consistency` / `credential-channel-cross-reference`）的红/绿 fixture 与 lint-mode parity 子集；T021/T022 校验未指派子集。 | 已闭合 — repair-r1：T003 增三条 lint fixture 授权，T004 增 `--lint <RULES>` parity 断言，T021/T022 与覆盖行同步引用（任务总数仍 48，42 green claims 不变）。 |
| a3-F002 | underspecification | `scripts/python/validate-checklist.py` (`scope-predicate-drift`) + unit/contract fixtures → C-17/C-37, FR-011 | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:9` (C-17); `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:16` (C-15); `.specify/specs/127-deterministic-checklist-gate/tasks.md:200` (T014), `:215` (T018) | 闭合常量 `QUESTION_AUXILIARIES` 与 `PREDICATE_LEADERS` 被命名但契约内从未枚举成员集，确定性 `subject` 提取欠定。 | 已闭合 — repair-r1：C-17 补齐 `QUESTION_AUXILIARIES` 16 项与 `PREDICATE_LEADERS` 24 项，C-15 补闭合成员集指针。 |
| a3-F013 | constitution-conflict | entire implement flow writes/staging/commit (T001–T048), T042 scope-closure audit | CRITICAL（validated: confirm） | `.specify/constitution.md:684-694` (Principle XXVI); `.specify/specs/127-deterministic-checklist-gate/tasks.md:169` (T001), `:232` (T024), `:280` (T039), `:294` (T042), `:387` (commit granularity) | 宪法 XXVI 两个校验点义务缺失：任务流要求写入、创建 scratch 与提交，但未携带「首次写入前 ignore 检查」与「staging/commit 前候选路径门控」。 | 已闭合 — repair-r1：T001/T024/T039/T042 与 C-42 补入 `gitignore-gate.py check-ignore` / `classify` 两个校验点义务与 owner 指针（宪法 XXVI）。 |
| a3-F014 | constitution-conflict | feature lifecycle status carriers (`.specify/features.md`, `.specify/features/127-deterministic-checklist-gate.md`) + GATE-1…GATE-5 / T048 | CRITICAL（validated: confirm） | `.specify/constitution.md:322-327` (Principle VII Pre-Status-Flip Gate); `.specify/specs/127-deterministic-checklist-gate/tasks.md:308` (T047), `:309` (T048) | 任务顺序颠倒宪法 VII Pre-Status-Flip Gate：T047 先更新状态载体，T048 才做 Completion Gate 终验（应终验先于翻转）。 | 已闭合 — repair-r1：交换 T047/T048 内容与依赖 —— T047 Completion Gate 终验 → T048 收口后翻转；Coverage 行与 Phase 叙述同步。 |
| r2-a1-F001 | inconsistency — scope contradiction | `plan/tasks 变更范围（Expected Artifact Set）与 SC-009 允许集判定（实现门禁）` | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/requirements.md:211` (FR-002), `:241` (FR-020), `:245` (FR-021), `:262` (Out of Scope), `:264` | FR-002 变更范围闭集未包含 FR-020/FR-021 强制要求编辑的路径（`scripts/python/run-determination.py`、`src/specify_cli/__init__.py`、`docs/reference/commands/migrate.md`）。 | 已闭合 — repair-r2 `f6aeea58c`：FR-002 允许集补齐上述路径族，并对称修 MUST NOT 清单与 Out-of-scope。 |
| r2-a3-F001 | inconsistency | T042 scope-closure audit（L294）与 SC-009 包含性声明的允许差异集；实现/验收阶段的范围闭合判定 | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md:14`（C-39） vs `.specify/specs/127-deterministic-checklist-gate/tasks.md:90,97,294,385` | 证据落点类归属不一致：C-39 仅 `test-evidence/` + `checkpoints/` 两目录，tasks.md row 50/T042/Format/Notes 写三目录（含 `checklists/`）。 | 已闭合 — repair-r2 `f6aeea58c`：C-39 证据落点类补齐为三目录闭合集，与 plan PA11 / data-model E-15 / tasks 对齐。 |
| r2-a3-F002 | coverage_gap | T042（L294）与 SC-009 范围闭合审计；`coverage-baseline.txt` 的允许集归属 | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/tasks.md:170`（T002） vs `:54-90`（Plan-Derived Coverage）与 `contracts/adjacent-distribution-guard.contract.md:14`（C-39） | T002 在 spec 根写出的 `coverage-baseline.txt` 不在 Plan-Derived Coverage 与证据落点类/C-39 允许集内。 | 已闭合 — repair-r2 `f6aeea58c`：将 spec 根 `coverage-baseline.txt` 显式纳入证据落点类（C-39/plan/data-model/tasks/feature-ref），EAS 292 不变。 |
| r2-a3-F003 | constitution | 宪法 VII 工作流门（Pre-Status-Flip）+ T047/T048 任务执行序列 + registry 状态翻转 | CRITICAL（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/tasks.md:308-309`（T047/T048）与 `.specify/constitution.md:325`（Principle VII Pre-Status-Flip Gate） | Pre-Status-Flip Gate 循环前提：T047 校验「zero open `[ ]`」时 T048 自身仍为 `[ ]`，而 T048 又被 `blockedBy: T047`。 | 已闭合 — repair-r2 `f6aeea58c`：T047 为 Completion Gate 终验（豁免收口行 T047/T048），T048 收口行全 `[X]` 后确认 literal zero-open 再翻转状态；Phase 10 叙述同步。 |
| r3-a1-F001 | inconsistency | plan 契约 C-19/C-20 → 引擎 `--lint modal-verb-consistency` 实现与红/绿 fixture 测试 → methodology owner 页规则叙述 | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/requirements.md:227` (FR-012); `:347–355` (SC-001…SC-009); `:196` (Edge Case lint 误报边界) | `modal-verb-consistency` 在本规格 canonical 输入必然自触发：9/9 SC 定义行无规范情态动词，FR-012 行内含反引号示例 `must`/`Should`，未声明 SC/自含词表行豁免。 | 已闭合 — repair-r3 `5db624b36`：FR-012/Edge/US3/Clarifications 明确排除行内代码跨度与围栏代码块、缺失检查仅 FR 定义行、SC 描述式豁免、档位冲突双端条件；C-19/V-12/tasks 同步。 |
| r3-a3-F001 | constitution-conflict | tasks → implementation order / verification.md red-run evidence (GATE-5) → implement stage | CRITICAL（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/tasks.md:279` (T038), `:10` (Tests Mode), `:183` (T006), `:278` (T037); `.specify/constitution.md:283` (Principle IV) | 宪法 IV Test-First：T038 在实现后更新 7 个既有受钉测试的新行为断言，缺实现前红先证人。 | 已闭合 — repair-r3 `5db624b36`：T005 Phase 2 预写 5 个受影响既有测试新行为断言/allowance，T006 红跑扩为 8 模块，T038 保留 `[blockedBy: T037,T005]` 复跑。 |
| r3-a3-F002 | inconsistency | tasks → implementation execution order → guard verification (T037/T038/T042) | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/tasks.md:324` (Phase Dependencies), `:278` (T037), `:214–235` (T017–T027) | US3/US4 链无出边到 US7：T037（跑全部新守卫）仅 `[blockedBy: T033,T036]`，可提前执行。 | 已闭合 — repair-r3 `5db624b36`：T037 `blockedBy` 补 `T022,T024,T027`（连同 T033,T036），祖先闭包覆盖 US3/US4；依赖叙述同步。 |
| r4-a1-F001 | inconsistency | `plan → contracts (check-rules / soft-cap) → tasks → validate-checklist.py verdict & SC-003 acceptance fixtures` | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/requirements.md:234` (FR-016), `:198` (Edge Cases — soft cap 边界), `:349` (SC-003), `:290` (A-05) | FR-016/Edge/SC-003/A-05 的「允许且不产生 finding / 判过」未限定到 soft-cap 维度，与仍须接受四项结构检查/三条 lint 冲突。 | 已闭合 — repair-r4 `cc42c6ccf`：四处统一限定为 soft-cap 检查维度判过且不产生 `soft-cap-overflow-undeclared` warning/finding，不豁免其它 error findings；退出码仍由总 error 数决定；下游制品同步。 |
| r4-a3-F001 | inconsistency | `tasks.md T008/T013/T003 → scripts/python/validate-checklist.py + tests/contract/test_checklist_validator.py` | HIGH（validated: confirm） | `contracts/engine-interface.contract.md:19` (C-07) ↔ `contracts/check-rules.contract.md:15` (C-14); also `contracts/template-methodology-wiring.contract.md:11` (C-27), `contracts/engine-interface.contract.md:17` (C-05), `tasks.md:194` (T008), `tasks.md:199` (T013), `tasks.md:18` (DoD-1) | C-07 默认模式「仅运行四项结构检查」vs C-14 超限无声明 MUST 报 `soft-cap-overflow-undeclared` warning；`checks[]` 缺 soft-cap 条目与 `count`/`status` 语义。 | 已闭合 — repair-r4 `cc42c6ccf`：默认结构模式定为五项检查（四项结构 + `soft-cap`，固定顺序），`checks[]` 补 `count`/`status` 语义；C-05/C-07/C-14/C-26/C-27 与 data-model/plan/research/quickstart/tasks 同步。 |
| r5-a3-F001 | inconsistency | `scripts/python/validate-checklist.py` (status derivation), `tests/unit/test_validate_checklist.py`, `tests/contract/test_checklist_validator.py`, SC-001/SC-002 验证 | HIGH（validated: confirm） | `contracts/engine-interface.contract.md:16` (C-04), `contracts/engine-interface.contract.md:18` (C-06), `contracts/check-rules.contract.md:14` (C-13), `tasks.md:194` (T008), `tasks.md:198` (T012) | 顶层 `status` 在同一情形（仓库根不可解析且另有 error finding）被赋予互斥取值：C-04/C-13/T012 要求 `degraded`，C-06 要求 `error`。 | 已闭合 — repair-r5 `6eb93f4bb`：C-06 确立唯一优先级 `error` > `degraded` > `ok`；C-04/C-13/data-model E-6/I-04/V-03/plan PA4/T-002/tasks T008/T012/requirements Edge 条件化同步。 |
| r5-a3-F002 | inconsistency | `requirements.md` Input (commission canonical text), T044/SC-008 验证, T042 范围闭合审计 | HIGH（validated: confirm） | `contracts/adjacent-distribution-guard.contract.md:16` (C-41), `tasks.md:53` (Plan-Derived Coverage row 13), `tasks.md:296` (T044) | Plan-Derived Coverage row 13 给 `requirements.md` 的 action 为 `update`（失败时就地修复 Input），与 C-41 / T044「Input 五段引文任何后续阶段不改写」互斥。 | 已闭合 — repair-r5 `6eb93f4bb`：row 13 改 `verify` 只读/核验（失败停报、不得改写），T044 补明只读与失败停报，Notes 增委托原文保护。 |
| r6-a1-F001 | inconsistency | `plan → tasks → 测试执行与验证命令路径` | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/requirements.md:257`（FR-027）；`:221`（FR-009）；`:347`（SC-001）；`:353`（SC-007）；`:308`（RS-001）；`:296`（A-11）；`:335`（EP-006） | 测试执行唯一入口路径字面互斥：FR-027 写 `.specify/scripts/bash/run-tests.sh`，其余 10 处写 `scripts/bash/run-tests.sh`。 | 已闭合 — repair-r6 `6a652f9fa`：FR-027 统一为 `scripts/bash/run-tests.sh`，残留检索零命中。 |
| r6-a1-F002 | inconsistency | `SC-007 验收门与定向测试基线比较（verification gate）` | HIGH（validated: confirm） | `.specify/specs/127-deterministic-checklist-gate/requirements.md:353`（SC-007）、`:365`（SC-007 Source）、`:252`（FR-025）、`:335`（EP-006）；对照 `:258`（FR-028）/`:355`（SC-009） | SC-007/FR-025「相对冻结基线失败名 `comm -13` 为空」缺具名基线参照物（路径/冻结时机/owner/比较命令），`script-interface-check.py` 基线面未钉住，不可机械复算。 | 已闭合 — repair-r6 `6a652f9fa`：具名 `<spec-dir>/baseline-failed.txt` + 冻结命令 + owner（E2 台账 / implement U4）+ `comm -13` 比较式 + feature base 基线面；requirements/plan/tasks/C-38/feature-ref 同步。 |
| r7-a2-F001 | inconsistency | 计划 → 任务 / 实现 / 评审（SC-009 允许差异集闭合、T042 逐路径归类） | HIGH（validated: confirm） | plan.md:65, plan.md:80, plan.md:98, plan.md:122, plan.md:174, plan.md:520, plan.md:683；data-model.md:101-104, data-model.md:121-123；feature-ref.md:94, feature-ref.md:96 | plan 规定 implement 起点在 spec 根产出并冻结 `baseline-failed.txt`，但该路径不在 EAS ∪ EvidenceSinkClass 允许集内（SC-009 包含性封闭缺口）。 | 已闭合 — repair-r7 `5bccc7b67`：与 `coverage-baseline.txt` 同口径将 spec 根 `baseline-failed.txt` 纳入证据落点类/允许集（C-39/plan/data-model/tasks/feature-ref）；EAS 292 不变，requirements.md 未改。 |

> 处理出口：23 条全部 `confirm`（无 downgrade 行、无 reject 行）；downgrade 清单 0、reject 清单 0。逐字验证者边界见 §4.3。

### 3.2 逐轮 × 包归并明细（24 包；节内 id 字典序）

| 轮·包 | 计数 C/H/M/L（合计） | C/H 验证与处置 | M/L 代表（字典序首个 M / L，各一句） | 明细指针 |
|---|---|---|---|---|
| R1 · a1 | 0/3/9/3 (15) | 3H → confirm 3 → 已闭合（repair-r1 `c019f41e3`）<br>IDs: a1-F001, a1-F002, a1-F003 | `a1-F004`：FR-025 以「至少含」列举受影响既有钉值测试，可数出的文件条目为 4 个具名文件 + `tests/integration/test_stor…<br>`a1-F012`：Shared Strings 表的 `Consumed by` 列与实际 `[[STR-NNN]]` 引用不一致（列表不完整）：STR-001 仅… | `a1-findings.md` |
| R1 · a2 | 0/2/5/6 (13) | 2H → confirm 2 → 已闭合（repair-r1 `c019f41e3`）<br>IDs: a2-F001, a2-F002 | `a2-F003`：Summary 以「闭合词汇与阈值（…9 项…）为引擎模块级常量唯一定义点」的口径列出 9 个常量，漏列 PA3/E-7/C-D4 明定为引擎模块…<br>`a2-F008`：Constitution Check 行 XVI 的 Evidence 把「陈旧尺寸注释」标为 `（C-D2）`；域内 C-D2 的定义是「man… | `a2-findings.md` |
| R1 · a3 | 2/2/6/4 (14) | 2C + 2H → confirm 4 → 已闭合（repair-r1 `c019f41e3`）<br>IDs: a3-F001, a3-F002, a3-F013, a3-F014 | `a3-F003`：The explicit `[blockedBy]` graph omits the US3 and US4 tasks from the clo…<br>`a3-F009`：Plan-Derived Coverage owning-task lists are incomplete for several entrie… | `a3-findings.md` |
| R2 · r2-a1 | 0/1/14/5 (20) | 1H → confirm 1 → 已闭合（repair-r2 `f6aeea58c`）<br>IDs: r2-a1-F001 | `r2-a1-F002`：FR-027 names the unique test entry as `.specify/scripts/bash/run-tests.sh…<br>`r2-a1-F004`：the requirements-stage checklist records "7 个用户故事共 18 条 Given/When/Then" … | `r2-a1-findings.md` |
| R2 · r2-a2 | 0/0/5/4 (9) | 无 C/H（不触发验证波） | `r2-a2-F001`：`Scale/Scope` 写“测试面 3 个新模块 + **6** 个受钉测试更新”，但 EAS 表 `pinned-test \| modif…<br>`r2-a2-F004`：EP-002 的 Evidence 把 `READER_MARKERS` L44–46、`READER_WINDOW = 40` L48 记在 `… | `r2-a2-findings.md` |
| R2 · r2-a3 | 1/2/10/4 (17) | 1C + 2H → confirm 3 → 已闭合（repair-r2 `f6aeea58c`）<br>IDs: r2-a3-F001, r2-a3-F002, r2-a3-F003 | `r2-a3-F004`：`blockedBy` 图未编码 US3/US4 的验证前置：T037（“Verify all new guards green”，跑三个新测试模…<br>`r2-a3-F012`：调度标记与并行声明不一致：Phase 1 说明与 Parallel Opportunities 明言 T001 与 T002 写不同证据文件可并行… | `r2-a3-findings.md` |
| R3 · r3-a1 | 0/1/14/4 (19) | 1H → confirm 1 → 已闭合（repair-r3 `5db624b36`）<br>IDs: r3-a1-F001 | `r3-a1-F002`：`scope-predicate-drift` 的确定性提取依赖未闭合的自然语言判定点：`subject` 用「首个规范情态动词之前的主体短语」与…<br>`r3-a1-F016`：两处 STR 引用卫生漂移：(a) Shared Strings `Consumed by` 列不完整——STR-001 实被 FR-003、FR… | `r3-a1-findings.md` |
| R3 · r3-a2 | 0/0/4/5 (9) | 无 C/H（不触发验证波） | `r3-a2-F001`：research.md 头部与 plan 三处声称 Phase 0 读数为 `M-01…M-20`（20 条），但 research.md 实际只…<br>`r3-a2-F003`：Constitution Check 行 XVI 的 Pass 证据写“陈旧尺寸注释（C-D2）”，但 research.md 的 C-D2 是「… | `r3-a2-findings.md` |
| R3 · r3-a3 | 1/1/7/5 (14) | 1C + 1H → confirm 2 → 已闭合（repair-r3 `5db624b36`）<br>IDs: r3-a3-F001, r3-a3-F002 | `r3-a3-F003`：T040 verifies mirror parity “against the T001 pre-edit baseline” but decl…<br>`r3-a3-F008`：C-27 mandates methodology narration of “四项结构检查（C-08…C-12）”, a clause rang… | `r3-a3-findings.md` |
| R4 · r4-a1 | 0/1/13/3 (17) | 1H → confirm 1 → 已闭合（repair-r4 `cc42c6ccf`）<br>IDs: r4-a1-F001 | `r4-a1-F002`：The requirements-stage self-check records "7 个用户故事共 18 条 Given/When/Then"…<br>`r4-a1-F006`：FR-024/SC-006 require fresh `specify init` fixture verification but do no… | `r4-a1-findings.md` |
| R4 · r4-a2 | 0/0/4/6 (10) | 无 C/H（不触发验证波） | `r4-a2-F001`：F2 标题为「新规则名 / 检查标签 / 闭合常量标识符」，但其 pattern 漏列 4 个闭合常量（`QUANTIFIERS`、`CONDIT…<br>`r4-a2-F002`：Summary 把「闭合词汇与阈值」以括号列举 9 个常量并称其为引擎模块级常量唯一定义点，遗漏了 `QUESTION_AUXILIARIES` … | `r4-a2-findings.md` |
| R4 · r4-a3 | 0/1/6/4 (11) | 1H → confirm 1 → 已闭合（repair-r4 `cc42c6ccf`）<br>IDs: r4-a3-F001 | `r4-a3-F002`：C-05 fixes each `checks` entry to `{label, status, count}` but defines ne…<br>`r4-a3-F008`：Row 14 (`scripts/python/validate-checklist.py`, produce) lists owning tas… | `r4-a3-findings.md` |
| R5 · r5-a1 | 0/0/12/5 (17) | 无 C/H（不触发验证波） | `r5-a1-F001`：FR-001/SC-008 的「可复算判据」把逐字符比对的 canonical 参照物指向派发简报 §1.1/§1.2（临时根下的临时文件），需求…<br>`r5-a1-F012`：requirements-stage checklist 的计数读数与当前 requirements/dated checklist 不一致：称「… | `r5-a1-findings.md` |
| R5 · r5-a2 | 0/0/4/5 (9) | 无 C/H（不触发验证波） | `r5-a2-F001`：Scale/Scope 写“测试面 3 个新模块 + 6 个受钉测试更新”，但 Expected Artifact Set 的 `pinned-t…<br>`r5-a2-F004`：Constitution Check 行 XVI 的 Evidence 把“陈旧尺寸注释”标注为 `C-D2`，但 research.md 中 `… | `r5-a2-findings.md` |
| R5 · r5-a3 | 0/2/10/6 (18) | 2H → confirm 2 → 已闭合（repair-r5 `6eb93f4bb`）<br>IDs: r5-a3-F001, r5-a3-F002 | `r5-a3-F003`：`[P]` 标记与正文声明的可并行机会不一致：Phase 1 与 Parallel Opportunities 均称 T001 与 T002 写不…<br>`r5-a3-F013`：覆盖导语称「编译面 / per-tool 副本 / 技能镜像 255 个成员按 plan … 以四个机械扇出闭包组行归属，逐文件成员名以 plan… | `r5-a3-findings.md` |
| R6 · r6-a1 | 0/2/15/3 (20) | 2H → confirm 2 → 已闭合（repair-r6 `6a652f9fa`）<br>IDs: r6-a1-F001, r6-a1-F002 | `r6-a1-F003`：requirements.md 仍把 Feature 127 的 Feature Status 写作 `Draft`（含 state 值域指针的「…<br>`r6-a1-F006`：checklists/requirements.md 的 `[x]` 自检计数与 requirements.md 实际结构不符：称 7 个用户故事… | `r6-a1-findings.md` |
| R6 · r6-a2 | 0/0/4/4 (8) | 无 C/H（不触发验证波） | `r6-a2-F001`：Scale/Scope 写“测试面 3 个新模块 + 6 个受钉测试更新”，但 Expected Artifact Set 的 `pinned-t…<br>`r6-a2-F005`：Summary 把“闭合词汇与阈值”列为 9 个常量（`FORBIDDEN_LEADING`、`TRACE_MARKERS`、`MODAL_VER… | `r6-a2-findings.md` |
| R6 · r6-a3 | 0/0/4/6 (10) | 无 C/H（不触发验证波） | `r6-a3-F001`：`Fact Impact Sweep` 记账自相矛盾：头部两处称 affected 为「7 test files / 7 fact entries…<br>`r6-a3-F003`：扇出闭包行的 Owning task(s) 归属不一致： | `r6-a3-findings.md` |
| R7 · r7-a1 | 0/0/14/4 (18) | 无 C/H（不触发验证波） | `r7-a1-F002`：自检清单断言"每条 FR 被至少一个 Acceptance Scenario 或 SC 承载"，但 FR-026 与 FR-027 在 7 条 U…<br>`r7-a1-F001`：requirements 阶段自检清单的两项计数声明与当前 requirements.md 实测不一致：声称 7 个用户故事共 18 条 Give… | `r7-a1-findings.md` |
| R7 · r7-a2 | 0/1/4/4 (9) | 1H → confirm 1 → 已闭合（repair-r7 `5bccc7b67`）<br>IDs: r7-a2-F001 | `r7-a2-F002`：research.md 的 M 记录标题从 `M-18`（行 153）直接跳到 `M-20`（行 158），M-01…M-18 与 M-20 共 …<br>`r7-a2-F006`：Summary 行 22-24 以括号穷举「闭合词汇与阈值」为 9 个常量（FORBIDDEN_LEADING、TRACE_MARKERS、MOD… | `r7-a2-findings.md` |
| R7 · r7-a3 | 0/0/10/5 (15) | 无 C/H（不触发验证波） | `r7-a3-F001`：The Fact Impact Sweep summary classifies F1–F13 into 7 `coincidental` ent…<br>`r7-a3-F003`：The Plan-Derived Coverage provenance note claims the 255 compiled/per-too… | `r7-a3-findings.md` |
| R8 · r8-a1 | 0/0/11/11 (22) | 无 C/H（不触发验证波） | `r8-a1-F003`：已勾选项宣称「每条 FR 被至少一个 Acceptance Scenario 或 SC 承载」，实测 FR-026 与 FR-027 未出现在任何…<br>`r8-a1-F001`：已勾选项宣称「7 个用户故事共 18 条 Given/When/Then」，与 requirements.md 实有 20 条验收场景不符。 | `r8-a1-findings.md` |
| R8 · r8-a2 | 0/0/3/2 (5) | 无 C/H（不触发验证波） | `r8-a2-F001`：plan.md:66 声称「测试面 3 个新模块 + 6 个受钉测试更新」，但 Expected Artifact Set 枚举了 7 条 `pi…<br>`r8-a2-F004`：行 XVI 写「plan 实测发现既存 069a 归档路径缺陷（C-D1）与陈旧尺寸注释（C-D2）」，但 research.md 的 C-D2 … | `r8-a2-findings.md` |
| R8 · r8-a3 | 0/0/4/5 (9) | 无 C/H（不触发验证波） | `r8-a3-F001`：The header and coverage-table preamble both claim "Fact Impact Sweep affe…<br>`r8-a3-F005`：C-29 requires pointer convergence for three named surfaces/categories — `… | `r8-a3-findings.md` |

## 4. 验证附注（Verification notes）

### 4.1 独立验证波统计

| 轮次 | sent | confirm | downgrade | reject | verdict 文件 | downgrade 率 | reject 率 |
|---|---|---|---|---|---|---|---|
| R1 | 9 | 9 | 0 | 0 | 9 份（analyze-a1-a1-f001/f002/f003、analyze-a2-a2-f001/f002、analyze-a3-a3-f001/f002/f013/f014） | 0/9 | 0/9 |
| R2 | 4 | 4 | 0 | 0 | 4 份（verify-r2-a1-f001、verify-r2-a3-f001/f002/f003） | 0/4 | 0/4 |
| R3 | 3 | 3 | 0 | 0 | 3 份（verify-r3-a1-f001、verify-r3-a3-f001/f002） | 0/3 | 0/3 |
| R4 | 2 | 2 | 0 | 0 | 2 份（verify-r4-a1-f001、verify-r4-a3-f001） | 0/2 | 0/2 |
| R5 | 2 | 2 | 0 | 0 | 2 份（verify-r5-a3-f001/f002） | 0/2 | 0/2 |
| R6 | 2 | 2 | 0 | 0 | 2 份（verify-r6-a1-f001/f002） | 0/2 | 0/2 |
| R7 | 1 | 1 | 0 | 0 | 1 份（verify-r7-a2-f001） | 0/1 | 0/1 |
| R8 | 0 | 0 | 0 | 0 | 无（R8 无 C/H，无验证波） | — | — |
| **合计** | **23** | **23** | **0** | **0** | 23 份 `wp/127-deterministic-checklist-gate-*.verdict.json` | 0/23 | 0/23 |

- 全部验证均为独立 fresh-context read-only validators（一 finding 一验证器）；覆盖全部 CRITICAL/HIGH（MEDIUM/LOW 按 §5.5 免验证）；23/23 verdict 顶层 `verdict=pass` 且 `result=confirm`，均携带 `evidence_supported` 与 `evidence_not_supported` 两边界字段（无缺失）。
- **downgrade 清单**：**0 条**（本线无 downgrade）。
- **reject 清单**：**0 条**（本线无 reject；无 Unvalidated Findings 附录）。
- downgrade 率 0/23 · reject 率 0/23。

### 4.2 验证者边界披露要点

- `a1-F001` — 仅证实 findings 引文内 requirements.md 文本层面的定义点归属矛盾；未观察传播面（plan contracts / 引擎 / 守卫测试）、作者意图；HIGH 属影响面判断。
- `a1-F002` — 未打开传播面所列下游文件（create-checklist 技能 / tasks / 守卫 / 证据契约）；未读 C-28 原文；仅确认 FR-018/FR-019 调用形态冲突。
- `a1-F003` — 未打开下游（tasks / 范围闭合 / 守卫）；未读更广规则文本；仅确认被引文本的允许集未覆盖 `checklists/` 产物类。
- `a2-F001` — 指出 finding「T-002 标题与 decision 严格冲突」属夸大（标题可广义读作涵盖 `--repo` 仓库根）；真实冲突在 plan 与 data-model 之间；实读合约 C-04/C-06 与 data-model 同侧；实现/测试尚不存在。
- `a2-F002` — 冲突为条件式；被引证据未枚举后续哪个阶段写 `checklists/`；修复方向（补 carve-out vs 冻结/排除）不属校验范围；实读 SC-009 与主张一致（超出原证据范围）。
- `a3-F001` — T004 承载行含 FR-010 且有 `--lint` / 退出码 2 覆盖，非「绝对为零」；完整 lint-mode parity 子集仍无明文指派；T003 承载行含 FR-014/SC-002 可读作隐含覆盖但正文 fixture 枚举不含三条 lint；实现者行为不可观察。
- `a3-F002` — 契约内成立；契约外 `research.md` Q3/C-D4 已枚举 `QUESTION_AUXILIARIES` 16 项（并给 `PREDICATE_LEADERS` 23 个带「如」示例词干），故「never enumerated」外推到契约外不成立；`PREDICATE_LEADERS` 闭合仍欠定；HIGH 维持理由为触及相关确定性核心。
- `a3-F013` — 仅证任务/契约制品缺失两个校验点，不证实际执行必然违规、无具体未忽略文件被暂存/提交；CRITICAL 依据 MUST 级宪法冲突分类。
- `a3-F014` — Principle VII 字面只写翻转前提（zero open + 每 SC status line），未逐字点名 GATE-1..5 或「终验必须先于翻转」；该顺序义务出自 owner 规则（tasks GATE-3、feature-integration、acceptance-hardening）与 blockedBy 链；仅计划层结构顺序，T047/T048 未执行、verification.md 未创建；不影响 CRITICAL。
- `r2-a1-F001` — `doc-consistency-check.py` 点属列举不对称/不完整而非相反集合；允许集「scripts/python/」的位置限定存在宽读边缘，但主项非新校验器/lint 引擎故结论成立；未读 plan/tasks/SC-009 正文。
- `r2-a3-F001` — 无法确定修复方向（C-39 补目录 vs tasks 收窄）；无运行期误判（T042 未执行）；考虑「C-39 括号可导入 PA11」辩护性读法，但括号为字面闭合枚举、无开放性措辞，不消解矛盾。
- `r2-a3-F002` — 行号引文不精确（EAS 成员行实际 L41–L89 而非 L54–L88），实质主张成立（全表 L41–L90 无 `coverage-baseline.txt` 行）；静态声明矛盾非 T042 实测结果；另观察 C-39 缺 `checklists/`（超出本 finding 范围）。
- `r2-a3-F003` — 「无法在任何时点成立」略宽（T048 勾自身 `[x]` 后技术上可成立），但翻转按 T048 字面在其体内 gate 之后，核心矛盾成立；修复方向未定；无运行期误判证据。
- `r3-a1-F001` — 运行期行为不可观察（引擎未落盘）；自触发主张由 9/9 SC 定义行支持；传播面未读取。
- `r3-a3-F001` — 「七个既有受钉测试新增断言」夸大：仅 5 个获断言/allowance 变更，2 个仅注释尺寸刷新；部分行为 T005 已预写；最干净成立的缺口是 manifest-source `--feature` 断言等。
- `r3-a3-F002` — 「48 个 blockedBy 标签」实为 43 标签 / 48 依赖项（4 个多依赖标签）；「T017–T027 零 blockedBy」字面不成立（链内 11 引用），成立的是无链外下游引用（无出边）；lint fixtures 归属 T003 而非 T018–T020；实际执行是否提前不可观察。
- `r4-a1-F001` — 下游传播未检视；「互斥」仅对同时带 Overflow 声明且存在 FR-005…FR-008 error 的 checklist 成立（干净 41+ 声明 checklist 无冲突）；实现者上下文消解属判断。
- `r4-a3-F001` — C-14 本身未声明模式/闭集，冲突源于 C-07 封闭集 + C-14 无条件 MUST；设计记录（research C-D5、data-model E-3/E-4/V-09）把 soft-cap 归告警 label 而非 checks 行是已记录设计选择但未回写契约；grep 引文行号有偏差。
- `r5-a3-F001` — C-06 字面仅写对齐、未明文推导优先级（显式优先级见 T008 与 data-model）；C-04/T012 有辩护性限定读法，但 C-13 vs T008 核心矛盾成立；实现/测试未落盘，传播为前瞻推断。
- `r5-a3-F002` — T044 字面未显式规定失败处置（「仅」为缺席失败分支的推断）；T042 传播关联更弱；pre-implementation 未发生实际改写；row 13 `update` 沿袭 plan EAS `modify` 未提及但不消解互斥。
- `r6-a1-F001` — artifact `:353` 不含测试入口字样（实际命中 `:365`），位置指针不精确；「互斥」略强（两路径可能是同一逻辑入口两种投影，但规范未写明等价且当前工作树两文件实测不同）；传播面未观察。
- `r6-a1-F002` — 「全文基线 8 行」实为 10 行（漏计 RS-005:312 的编译面基线，与失败名基线无关）；核心结论不变；无法观察 plan.md / 后续阶段是否另行钉住。
- `r7-a2-F001` — 无实现期实测违规（`baseline-failed.txt` 尚未产出）；不排除未检索的其它工件；修复方向未验证；HIGH 属判断但支持（抵触 normative MUST 并阻断 T042 闭合审计）。

### 4.3 Confirmed C/H validator evidence boundaries（逐字，按口径 §5.5）

以下 23 条确认 C/H 的边界逐字取自对应 verdict 文件的 `checks[]`（不改写；按 §3.1 顺序）。

#### `a1-F001` — verdict `pass` · 127-deterministic-checklist-gate-analyze-a1-a1-f001.verdict.json

- **check `a1-F001-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/requirements.md:229,235,317,348
  - **evidence_supported**:
    > 原文核实：FR-014 L229 规定规则名称、闭合词汇（FORBIDDEN_LEADING/TRACE_MARKERS/MODAL_VERBS 与档位/CREDENTIAL_TERMS/CHANNEL_TERMS）与数值阈值（TRACEABILITY_FLOOR_PERCENT=80、SOFT_CAP_ITEMS=40）的唯一机器可读定义点 MUST 为引擎 scripts/python/validate-checklist.py 的模块级常量，方法指引 shared/guidelines/checklist-methodology.md 为规则叙述/溢出声明语法/红绿示例 owner 页，按路径+常量名引用引擎常量且不复述第二份词表/阈值；FR-017 L235 同样只让方法指引承载规则说明并指向引擎闭合标签集与常量（不复述第二份词表/阈值）。但 SC-002 L348 写「规则名称、闭合词汇（引擎单一常量）与红/绿示例落方法指引单一定义点且其它载体只按指针引用」；RS-010 L317（Capability 即方法指引 owner 页）Joint acceptance 写「校验器/lint 规则与闭合词汇落此单一定义点（SC-002、SC-003）」。同一对象（规则名称、闭合词汇）在 FR-014/FR-017 与 SC-002/RS-010 之间被派往引擎模块级常量与方法指引两个不同的单一定义点，文本层面的定义点归属矛盾成立；SC-002 同句内「（引擎单一常量）」与「落方法指引单一定义点」亦自相拉扯。
  - **evidence_not_supported**:
    > 被引工件 requirements.md 仅支持上述文本层面的定义点归属矛盾；不提供 propagation_surface 所涉 plan contracts、实际 validate-checklist.py / checklist-methodology.md 实现分工与守卫测试的观察（当前阶段不在被引证据中，无法证实已发生的传播后果）。也无法从文本证明作者意图（笔误还是有意区分机器可读定义点与文档 owner 页），此裁定超出证据；severity HIGH 属对需求矛盾影响面的评审判断，不是工件可观测事实，但该矛盾直接触及 FR-014/FR-017/SC-002/RS-010 的核心单一来源约束，维持 HIGH 合理。

#### `a1-F002` — verdict `pass` · 127-deterministic-checklist-gate-analyze-a1-a1-f002.verdict.json

- **check `a1-f002-evidence-recheck`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/requirements.md:239 (FR-018) · .specify/specs/127-deterministic-checklist-gate/requirements.md:240 (FR-019) · .specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:50 (CHK019) · .specify/specs/127-deterministic-checklist-gate/requirements.md:216 (FR-004)
  - **evidence_supported**:
    > 逐字复核确认：requirements.md:239 (FR-018) 规范调用串为 `python3 .specify/scripts/python/validate-checklist.py <新 checklist> --requirements <requirements.md>`，不含 `--json`，而同一句随后 MUST 把「该次 `--json` 输出写入 `<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json`」；requirements.md:240 (FR-019) 以「同一命令复跑」表述给出的 U4 命令为 `python3 .specify/scripts/python/validate-checklist.py <新 checklist> --requirements <spec-dir>/requirements.md --json`，明确带 `--json`；FR-004 (requirements.md:216) 把 `--json` 定义为可选开关，默认输出为人类可读摘要、仅 `--json` 才产出同构 JSON 载荷，故 FR-018 字面命令无法产生同句所要求的 `--json` 输出；checklists/requirements-quality-2026-12-16.md:50 (CHK019) 原文确实以 [Conflict] 标出同一命令形态分歧（并援引 C-28 带 `--json` 的命令）。finding 的 statement 与 evidence 与上述原文一致，无拼凑或误引。
  - **evidence_not_supported**:
    > 验证者未打开 propagation_surface 所列下游文件（skills/internal/create-checklist/SKILL.md、tasks.md、tests/contract/test_checklist_gate.py、test-evidence/checklist-validator-*.json），故对其现状不作断言；未读取 CHK019 所援引的 C-28 原文（不在本 finding 被引证据内）；未评估是否存在其他工件（如 plan / clarify 记录）已对 canonical 形态作出裁定，如需判定可能需另行核对；severity=HIGH 的档位分级依据未在本 finding 证据中给出，验证者仅确认冲突本身真实且涉及 MUST 级接口契约与证据链。

#### `a1-F003` — verdict `pass` · 127-deterministic-checklist-gate-analyze-a1-a1-f003.verdict.json

- **check `a1-f003-evidence-recheck`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/requirements.md:258 (FR-028) · .specify/specs/127-deterministic-checklist-gate/requirements.md:355 (SC-009) · .specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:77 (CHK034) · .specify/specs/127-deterministic-checklist-gate/plan.md:80 (PA11) · .specify/specs/127-deterministic-checklist-gate/plan.md:217-520 (Expected Artifact Set, 292 成员) · .specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md:14 (C-39)
  - **evidence_supported**:
    > 逐字复核确认：requirements.md:258 (FR-028) 原文为「比较单元 = plan 声明的 Expected Artifact Set 产物类与证据落点类；允许差异集由 plan 具名……允许集之外逐字节一致」；requirements.md:355 (SC-009) 原文为「比较单元 = plan 声明的 Expected Artifact Set 产物类 + 证据落点类；允许集之外与基线逐字节一致……」。checklists/requirements-quality-2026-12-16.md:77 (CHK034) 原文确实写明「允许集 = plan Expected Artifact Set（292 成员）+ 证据落点类（test-evidence/、checkpoints/）；`checklists/` 下本阶段及后续阶段新增的 dated checklist 不在两者之列，PA11 只说『按阶段规则另行计入』；包含性声明是否缺了 checklist 产出类，需求层能否判定放行？」。事实复算一致：该 dated checklist 实际存在且已提交（b29078b3e），位于 `.specify/specs/127-deterministic-checklist-gate/checklists/` 下，相对 feature base `3152eaa216...` 为新增文件；plan.md Expected Artifact Set 表恰 292 个成员行且无任何 `checklists/` 路径成员；PA11 (plan.md:80) 与 EAS 的 Evidence-sink class (plan.md:519)、C-39 (contracts:14) 一致地把证据落点类限定为 `test-evidence/` 与 `checkpoints/`，PA11 仅以「`checklists/` 后续阶段产物按阶段规则另行计入」笼统旁置、未将其具名纳入允许差异集。故该 dated checklist 确实不属于 FR-028/SC-009 允许集并集的两类，SC-009 判据（变更集与允许集之差 = 空、违规计数 = 0）对该产物的归类（允许差异还是违规）无法判定，覆盖缺口成立；该缺口直接使一个 Path: supporting 的验收门在已产出的阶段产物上不可判定，且流经 implement 范围闭合检查，severity=HIGH 不夸大。
  - **evidence_not_supported**:
    > 验证者未打开 propagation_surface 所列下游文件（tasks.md、implement 范围闭合检查/tasks 证据、tests/contract/test_checklist_gate.py），对其现状不作断言；未读取超过 finding 引文的更广规则文本（如 shared/workflow/acceptance-hardening.md 对『产物类』或『按阶段规则另行计入』的潜在定义），无法排除需求外另有机制可覆盖 checklists/ 产物类，故仅确认被引工件文本层面允许集未覆盖该产物类；未对其他 checklist 产出（如 checklists/requirements.md）是否同受覆盖缺口影响作 finding 级判定；severity 档位无外部分级量表可核，验证者仅确认该缺口真实且使 SC-009 判据对已产出产物不可判定。

#### `a2-F001` — verdict `pass` · 127-deterministic-checklist-gate-analyze-a2-a2-f001.verdict.json

- **check `a2-f001-evidence-recheck`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/plan.md:73 (PA4) · .specify/specs/127-deterministic-checklist-gate/plan.md:139 (T-002 标题) · .specify/specs/127-deterministic-checklist-gate/plan.md:141 (T-002 decision) · .specify/specs/127-deterministic-checklist-gate/data-model.md:86-87 (E-12 退出码) · .specify/specs/127-deterministic-checklist-gate/data-model.md:128-129 (V-03)
  - **evidence_supported**:
    > 逐字复核确认两种互斥语义指向同一对象（显式传入的非法 `--repo`）：plan.md:73 (PA4) 原文「`--repo` 不可解析仅 `file-line` 检查 `degraded` + `repo-unresolvable` warning + 总 `status=degraded`（无 error 时退出 0）」；plan.md:141 (T-002 decision) 原文「仅 `--repo`/仓库根不可解析时 `file-line` 检查降级（`degraded` + `repo-unresolvable` warning + 总 `status=degraded`）」；而 data-model.md:86-87 (E-12) 把「`--repo` 非目录」列入退出 2，data-model.md:128-129 (V-03) 明确「`--repo` 显式非存在目录 → 退出 2；默认仓库根不可推导 → `file-line` 检查 `degraded` …」。两份 plan-owned 制品就显式非法 `--repo` 的退出码/status 语义互斥，实现与契约测试不可能同时满足两种判据；grep 复算逐行命中，无拼凑或误引。额外只读复核（超出 finding 自证证据、仅作方向佐证）：requirements.md:195/216/220 与 contracts/engine-interface.contract.md C-04/C-06、tasks.md T004/T007 均与 data-model 一致（显式 `--repo` 非目录退出 2），plan PA4/T-002 为离群读法，冲突真实且为 HIGH。
  - **evidence_not_supported**:
    > ① finding 附带称「T-002 标题（仅仓库根不可解析降级）与其 decision 正文本身即不一致」属夸大：标题的「仓库根不可解析」可广义读作涵盖 `--repo` 提供之仓库根不可解析，只是压缩省略了 `--repo`/默认的区分，不构成与 decision 正文的严格语义冲突（正文本身与 PA4 一致）；真实冲突仅在 plan 对 data-model 之间。② finding 的 propagation_surface 提到 contracts/engine-interface.contract.md 未读：其证据本身未覆盖该合约与 requirements.md，不支撑「若其已裁定」的悬置表述；验证者实读后确认合约 C-04/C-06 与 data-model 同侧，此事实超出 finding 自足证据范围。③ 验证者实查工作树：scripts/python/validate-checklist.py 与 tests/contract/test_checklist_validator.py 均尚不存在（plan 阶段、tasks T004/T007 未执行），故「实现与契约测试无法同时满足两种判据」是冲突制品导致的逻辑必然推断，而非对既有实现/测试行为的实测观察；severity 档位分级依据未在 finding 证据内给出，但冲突涉及 MUST 级行为与可执行契约断言，HIGH 档位成立。

#### `a2-F002` — verdict `pass` · 127-deterministic-checklist-gate-analyze-a2-a2-f002.verdict.json

- **check `a2-f002-evidence-recheck`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/plan.md:65 (Constraints) · .specify/specs/127-deterministic-checklist-gate/data-model.md:121-122 (I-12) · .specify/specs/127-deterministic-checklist-gate/plan.md:519 (Evidence-sink class) · .specify/specs/127-deterministic-checklist-gate/plan.md:80 (PA11) · .specify/specs/127-deterministic-checklist-gate/plan.md:175 (Project Structure) · .specify/specs/127-deterministic-checklist-gate/plan.md:225-516 (EAS 292 member rows) · .specify/specs/127-deterministic-checklist-gate/data-model.md:103-104 (EvidenceSinkClass) · .specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md:14 (C-39)
  - **evidence_supported**:
    > Every cited location matches verbatim. plan.md:65 Constraints asserts the closed formula '变更集 MUST ⊆ Expected Artifact Set ∪ 证据落点类' (baseline = feature base 3152eaa216f281b881e5df14ca68180fac3e142c); data-model.md:121-122 (I-12) repeats '变更集 ⊆ Expected Artifact Set ∪ EvidenceSinkClass；允许集之外逐字节一致'; plan.md:519 and data-model.md:103-104 define EvidenceSinkClass as only .specify/specs/127-deterministic-checklist-gate/test-evidence/ and .../checkpoints/; contracts/adjacent-distribution-guard.contract.md:14 (C-39) restates the same union with no checklists/ member; plan.md:80 (PA11) states verbatim '`checklists/` 后续阶段产物按阶段规则另行计入'; plan.md:175 lists checklists/ as an existing directory. Recomputed: grep -n 'checklists' plan.md hits only L80 and L175; the EAS table plan.md:223-516 (1 header + 1 separator + 292 data rows) contains zero checklists/ entries; grep across the spec dir finds no carve-out admitting checklists/ into the allowed set. Cross-check: at base 3152eaa216f281b881e5df14ca68180fac3e142c the spec directory is absent, and git diff base..HEAD for checklists/ returns two added tracked files (requirements.md, requirements-quality-2026-12-16.md), so the conflict is already materialized in the feature change set, not merely hypothetical. Hence any file produced/modified under checklists/ lies outside EAS ∪ EvidenceSinkClass, directly conflicting with the containment formula and the 'outside the allowed set byte-identical' assertion, with no explicit carve-out.
  - **evidence_not_supported**:
    > The finding phrases the conflict conditionally ('只要后续阶段在 checklists/ 下产生或修改文件'); its own cited evidence does not enumerate which later stages write checklists/ (the already-present dated checklist file under checklists/ was observed by this verifier via ls/git, not cited in the finding). The evidence does not settle the intended remediation (add a checklists/ carve-out to the allowed set vs. freeze/exclude the path family) — that is an adjudication the quoted clauses do not resolve. requirements.md SC-009/FR-028 were marked cross-domain/unread by the finding; this verifier checked SC-009 (requirements.md:355) and it aligns with the claim, but that lies outside the finding's own evidence list. Any reviewer-side carve-out in shared/workflow/acceptance-hardening.md § Review Composition was not observed; based on the cited artifacts alone no carve-out exists.

#### `a3-F001` — verdict `pass` · 127-deterministic-checklist-gate-analyze-a3-a3-f001.verdict.json

- **check `a3-f001-verify`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/tasks.md:78-79,180-181,218-219; .specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:14; .specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md:12
  - **evidence_supported**:
    > tasks.md:180 (T003) 枚举的红/绿 fixture 覆盖 chk-contiguous、traceability、forbidden-leading、file-line、soft-cap-overflow-undeclared 与 interface probes、模块常量单一定义，全文未出现 scope-predicate-drift / modal-verb-consistency / credential-channel-cross-reference 的 fixture；其承载行列为 FR-003、FR-004、FR-005、FR-006、FR-007、FR-008、FR-009、FR-014、SC-001、SC-002、SC-003，不含 FR-010…FR-013。tasks.md:181 (T004) 在 CLI surface 列出 `--lint <RULES>` 且含 invalid `--lint` rule 退出 2 的入口错误，但未列出任何 lint-mode parity 断言（无 repeatable/comma/all 去重、无 rule-name label 断言）。tasks.md:218 (T021)、:219 (T022) 均为 Verify 任务，分别要求运行只读 tests/unit/test_validate_checklist.py 的 lint fixture 子集与 tests/contract/test_checklist_validator.py 的 lint-mode 子集，预设这些测试已存在；全任务检索确认只有 T003/T004 是这两个测试文件的 Author/唯一 produce 所有者（tasks.md:78-79 rows 38/39，produce，T003/T004），T021/T022 及 T016/T037 仅为运行/验证，无任何任务为三条 lint 编写红/绿 fixture 或 lint-mode parity 断言。lint-rules.contract.md:14 (C-22) 要求三条 lint 各自至少一对红/绿 fixture 经 scripts/bash/run-tests.sh 运行；adjacent-distribution-guard.contract.md:12 (C-37) 要求 tests/unit/test_validate_checklist.py 覆盖 FR-004…FR-013 的红/绿 fixture、接口契约与常量单一定义；requirements.md FR-010（:225）与 FR-014（:229）及 SC-002（:348）亦要求每条 lint 至少一对红/绿 fixture。该 coverage-gap 真实成立，且涉及 MUST 契约条款与验证任务/C-22 绿点的可执行性，HIGH 未见夸大。
  - **evidence_not_supported**:
    > T004 的承载行含 FR-010 且 surface 列了 `--lint <RULES>` 与 invalid `--lint` rule 退出 2，故合同测试侧的 lint 接口覆盖并非绝对为零（存在部分通用 CLI/退出码覆盖的解读空间）；C-22/C-37 所指的完整 lint-mode parity 子集（repeatable/comma/all 去重、rule-name labels）仍无任务明文指派。另 T003 承载行含 FR-014 与 SC-002（其文本提及每条 lint 需红/绿 fixture），可被读作隐含覆盖，但 T003 任务正文的 fixture 枚举明确不含三条 lint，属正文与承载映射的缺口而非显式指派。验证者只读检查 tasks.md/契约文本，无法观察实现者是否会主动补写这些 fixture。

#### `a3-F002` — verdict `pass` · 127-deterministic-checklist-gate-analyze-a3-a3-f002.verdict.json

- **check `a3-f002-evidence-recheck`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md:9 (C-17) · .specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md:16 (C-15) · .specify/specs/127-deterministic-checklist-gate/tasks.md:200 (T014) · .specify/specs/127-deterministic-checklist-gate/tasks.md:215 (T018)
  - **evidence_supported**:
    > 逐行复核确认：lint-rules.contract.md:9（C-17）对 QUANTIFIERS 与 CONDITION_LEADERS 给出完整成员枚举，但对 subject 仅写「问句项取首助动词 `QUESTION_AUXILIARIES` 之后至首个 `PREDICATE_LEADERS` 词之前的主体短语」，未列任一集合成员；check-rules.contract.md:16（C-15）把 `QUESTION_AUXILIARIES`、`PREDICATE_LEADERS` 仅列为引擎模块级常量名称，无取值；tasks.md:200（T014）与 tasks.md:215（T018）同样只引用常量名。C-15「引擎模块为唯一定义点」不替代契约成员枚举——契约本身已对 QUANTIFIERS、CONDITION_LEADERS、MODAL_VERBS 与档位、CREDENTIAL_TERMS、CHANNEL_TERMS、FORBIDDEN_LEADING、TRACE_MARKERS 明文枚举成员。全 contracts 目录 grep 显示仅 C-15/C-17 出现这两个常量名且均无成员表；requirements.md:226（FR-011）亦仅写「首助动词之后至首个动词前的主体短语」。因此按契约实现时 subject 提取边界（哪些助动词、哪些谓词词干触发截断）不受约束，两个契约一致实现可产生不同 subject 集合与不同 scope-predicate-drift 判定，基于契约编写的 fixtures/tests 无法钉死成员；claim 与 evidence 定位均属实。
  - **evidence_not_supported**:
    > finding 的 statement 仅限「in the contracts」故完全成立；但验证观察到契约之外的设计产物已有部分覆盖：research.md:57-62（Q3/C-D4）完整枚举了 QUESTION_AUXILIARIES 16 项（Are/Is/Do/Does/Did/Can/Could/Will/Would/Should/Shall/May/Must/Has/Have/Had），对 PREDICATE_LEADERS 给出带「如」字的 23 个示例词干（defined/…/listed）并指向 methodology Required Patterns；plan.md:72 与 data-model.md:52-55 仅按常量名/指针引用。故若将「never enumerated」外推至契约之外的工件则不成立。shared/guidelines/checklist-methodology.md:109-116 的 Required Patterns 只有斜杠式示例词组，不构成闭合枚举，PREDICATE_LEADERS 即使并入 research.md 仍因「如」字与词干派生口径而欠定。验证者未读取 propagation_surface 所列测试文件（scripts/python/validate-checklist.py 当前不存在，实际实现分歧未观察）；severity=HIGH 的档位依据未在 finding 证据中显式给出，验证者确认该缺口直接触及 P1 lint 规则 FR-011/SC-002 的确定性核心，维持 HIGH 合理。

#### `a3-F013` — verdict `pass` · 127-deterministic-checklist-gate-analyze-a3-a3-f013.verdict.json

- **check `a3-F013-c1`** · result=`confirm` · severity_after=`CRITICAL` · evidence_ref: ['.specify/constitution.md:684-694', '.specify/constitution.md:686', '.specify/constitution.md:692-694', '.specify/specs/127-deterministic-checklist-gate/tasks.md:169', '.specify/specs/127-deterministic-checklist-gate/tasks.md:232', '.specify/specs/127-deterministic-checklist-gate/tasks.md:280', '.specify/specs/127-deterministic-checklist-gate/tasks.md:294', '.specify/specs/127-deterministic-checklist-gate/tasks.md:387', '.specify/specs/127-deterministic-checklist-gate/tasks.md:29-33', '.specify/specs/127-deterministic-checklist-gate/contracts/*.md']
  - **evidence_supported**:
    > constitution.md:684-694 carries Principle XXVI as quoted: L684-687 Authority ('flows MUST query state with `git check-ignore` and MUST NOT build a second matcher') and L692-694 Two checkpoints ('flows MUST check ignore state before the first write and MUST gate candidate paths before staging or committing; a violation MUST show the path and the reason, and stays governed through `.specify/shared/guidelines/confirmation-gates.md`'). tasks.md mandates writes before any implement edit (L169 T001 writes test-evidence/pre-change-measurements.md; L170 T002 writes coverage baseline/accounting), scratch directory creation under .specify/.tmp/ (L232 T024; L280 T039), and committing (L387 '提交粒度：按故事/任务切片分组；不 push；仓库既有脏文件不提交不还原；只提交本特性产物'). T042 (L294) only audits the change set after the fact via `git diff --name-only` union `git status --porcelain` classification. Recomputed grep: case-insensitive 'gitignore|git check-ignore' returns 0 matches in tasks.md and each of the 5 contracts (0/0/0/0/0/0); no pointer to `.specify/shared/guidelines/gitignore-discipline.md` (file exists, 13687 B) in tasks.md or contracts; GATE-1..GATE-5 (tasks.md:29-33) and Notes (tasks.md:381-388) carry no ignore-state or candidate-path gate; remaining keyword hits are unrelated (tasks.md:10 cites Principle IV test-first; tasks.md:134 quoted template 'raw candidate items'; tasks.md:201 'item candidate rows'; contracts/check-rules.contract.md:17 'item 候选行'). The omission of both mandatory checkpoints from the tasks flow and contracts is therefore directly verified.
  - **evidence_not_supported**:
    > The finding does not show that the actual implement execution will violate Principle XXVI — only that the tasks/contracts artifacts omit the two checkpoints; whether downstream carriers (e.g. implement-feature skill or driver prompts) independently impose ignore-state/candidate-path checks outside the cited files is not observable from this evidence scope. It also identifies no concrete unignored path actually staged or committed (the conflict is at flow-specification level); T001/T024/T039 target evidence/temp paths whose ignore status is not tested here. Severity CRITICAL rests on the MUST-level constitution-conflict classification, not on an observed commit of an unignored file.

#### `a3-F014` — verdict `pass` · 127-deterministic-checklist-gate-analyze-a3-a3-f014.verdict.json

- **check `a3-f014-evidence-recheck`** · result=`confirm` · severity_after=`CRITICAL` · evidence_ref: .specify/constitution.md:322-327,325 · .specify/specs/127-deterministic-checklist-gate/tasks.md:308,309,31,326 · .specify/features.md:137 · .specify/features/127-deterministic-checklist-gate.md:6 · .specify/shared/workflow/feature-integration.md:63-78 · .specify/shared/workflow/acceptance-hardening.md:41-49,65-70
  - **evidence_supported**:
    > 逐字复核成立：constitution.md:325（Principle VII Workflow Gates，NON-NEGOTIABLE 块 :322-327）原文为“**Pre-Status-Flip Gate** (Planned→Implemented): requires zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`”。tasks.md:308 T047（blockedBy: T046）指示更新 `.specify/features/127-deterministic-checklist-gate.md`（Status Tracking implement row、Key Changes、Last Updated）与 `.specify/features.md` 127 行（implementation readings + Last Updated; status per implement closure reading），即生命周期状态载体的状态写入；tasks.md:309 T048（blockedBy: T047）才是 Completion Gate final re-validation（运行 GATE-1…GATE-5 check commands 并记录 readings）。tasks.md:326 明定 Polish 顺序 `T045 → T046 → T047 → T048` 且 T048 blockedBy T047，故 T047 写状态时 T048 仍是未关闭的 `[ ]` 任务行，翻转时“零 open `[ ]` tasks”条件不成立，门未满足即执行 Planned→Implemented 状态翻转。两个载体当前均为 Planned（features.md:137 Status=Planned；features/127-deterministic-checklist-gate.md:6 `**Status**: Planned`），证实 T047 即状态翻转步。旁证 owner 规则：feature-integration.md:63-78 § Pre-Status-Flip Gate 第 2 步零 open-task 检查、第 5 步翻转前跑 closure-acceptance-check、第 6 步“Only if ALL checks pass: advance status”；acceptance-hardening.md:41-49 四合一条件、:65-70 翻转前对 exact tree 跑 closure-acceptance-check 且两载体仍 Planned；GATE-3（tasks.md:31）要求 tasks.md 无 `[ ]`/`[>]` 任务行。核心 claim（状态载体写入先于 T048 完成与终验，违反 Pre-Status-Flip Gate 的零 open 任务前提）被证据支持。
  - **evidence_not_supported**:
    > 两项超出被引证据之处：(1) Principle VII:325 字面只规定翻转前提为“zero open `[ ]` tasks AND a status line for every SC in verification.md”，并未逐字点名 Completion Gate GATE-1…GATE-5 或明文规定 T048 的终态复验必须先于翻转；finding 将“Completion Gate final re-validation 必须先行”直接归为 Principle VII 的明文 mandate 有轻微拉伸——该顺序义务出自 owner 规则（tasks.md:31 GATE-3、feature-integration.md:63-78 第 2/5/6 步、acceptance-hardening.md:41-49/65-70，外加 tasks.md:308-309 的 blockedBy 链本身）。(2) finding 描述的是 tasks.md 计划层面的结构顺序：T047/T048 当前均为未执行的 `[ ]` 行，verification.md 尚未创建，GATE-1…GATE-5 尚未在 implement 中产出 readings，执行者是否实际据此顺序落盘、单次 close-out commit 与 closure-verdict.json 纪律是否满足均不可观察，不能据此声称已发生实际执行违规。以上两点不影响核心 claim 成立，NON-NEGOTIABLE 门条款冲突与 CRITICAL 相称，无需降级。

#### `r2-a1-F001` — verdict `pass` · 127-deterministic-checklist-gate-verify-r2-a1-f001.verdict.json

- **check `r2-a1-F001`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/requirements.md:211 (FR-002); :241 (FR-020); :245 (FR-021); :262 (Out of Scope); :264; .specify/specs/127-deterministic-checklist-gate/checklists/requirements-quality-2026-12-16.md:84 (CHK038)
  - **evidence_supported**:
    > 逐字重读确认：FR-002 (:211) 以「变更范围 MUST 限定在」列出 7 项表面（新校验器/lint 引擎、checklist 模板与方法指引、create-checklist 与 sanitize-materials 技能、checklist 阶段/工作流接线及必要的 driver 引用、定向测试与守卫、特性产物与注册表、上述源对应的镜像/命令副本/编译面），均不含 src/specify_cli/__init__.py、docs/reference/commands/migrate.md 或既有脚本 scripts/python/run-determination.py（程序子串复核四词均 NOT_IN_FR002）。FR-020 (:241) MUST 要求在 scripts/python/run-determination.py 的 ARG_MANIFEST["determine"]["source"] 增列 --feature；FR-021 (:245) MUST 要求 src/specify_cli/__init__.py 两处 unknown-residue 拒绝理由与 docs/reference/commands/migrate.md 的 unknown-residue 行同步指向 [[STR-002]]；:264 亦把 src/specify_cli/__init__.py 记为 FR-021 的 unknown-residue 报文文本对齐点。FR-002 的 MUST NOT 清单仅列 validate-requirements.py/validate-tasks.py/pre-analyze-check.py，未含 doc-consistency-check.py，而 Out-of-scope :262 明列 doc-consistency-check.py 的既有规则、标签集与门禁阈值不改。checklist CHK038 (:84) 确实提出范围列举闭包可否判定的问题。核心 claim（FR-002 封闭允许集与 FR-020/FR-021 强制编辑点矛盾，scope contradiction 成立）获全部被引证据支持。
  - **evidence_not_supported**:
    > 1) 「Two clauses thus classify the same edits into opposite sets」对 doc-consistency-check.py 不严格成立：FR-002 的封闭允许集本身也不含该脚本（隐含不改），该点属 FR-002 MUST NOT 清单与 Out-of-scope 清单的列举不对称/不完整，而非同一编辑被归入相反集合；相反集合矛盾仅在 FR-002「MUST 限定在」与 FR-020/FR-021 MUST 编辑点之间成立。2) 将 scripts/python/run-determination.py 排除出允许集依赖字面读法：允许集条目为「新校验器/lint 引擎（scripts/python/）」，括号是位置限定而非目录授权；存在将其宽读为 scripts/python/ 目录授权的边缘读法，但清单主项是「新校验器/lint 引擎」，run-determination.py 非新校验器/lint 引擎，故结论仍成立。3) propagation_surface 所指 plan/tasks Expected Artifact Set 与 SC-009 允许集的实际判定后果不在本次只读核验范围（未读 plan.md/tasks.md/SC-009 正文），仅确认需求层文本矛盾本身。

#### `r2-a3-F001` — verdict `pass` · 127-deterministic-checklist-gate-verify-r2-a3-f001.verdict.json

- **check `r2-a3-F001`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md:14; .specify/specs/127-deterministic-checklist-gate/tasks.md:90,97,294,385; .specify/specs/127-deterministic-checklist-gate/plan.md:65,80,122,519; .specify/specs/127-deterministic-checklist-gate/requirements.md:258,355
  - **evidence_supported**:
    > 逐字复读确认：contracts/adjacent-distribution-guard.contract.md:14（C-39）证据落点类括号内仅列 `.specify/specs/127-deterministic-checklist-gate/test-evidence/` 与 `checkpoints/` 下全部文件（两目录），且全 contracts/*.md 中 `checklists` 仅命中 engine-interface.contract.md:15（C-03 的目录名），C-39 不含 `checklists/`；tasks.md:90（row 50）明写 `test-evidence/`、`checkpoints/` 与 `checklists/` 三目录并自称「C-39 证据落点类」，:97（Format）、:294（T042 分类闭集）、:385（Notes）同为三目录；plan.md:65,80,122,519（PA11）与 requirements.md:258（FR-028）、:355（SC-009）亦将 `checklists/`（后续阶段 dated checklist 产物类）纳入允许集。同一「证据落点类」在 C-39 与 tasks.md（及其引用的 plan PA11 / requirements SC-009）中存在真实闭合枚举不一致，`checklists/` 下变更在一侧被放行、在 C-39 字面侧落在允许集外。claim 引证位置与原文均核对一致，未见夸大。
  - **evidence_not_supported**:
    > 被引工件无法确定修复方向（应由哪一侧改写：将 C-39 补入 `checklists/`，或把 tasks.md/plan/requirements 收窄为两目录）——属编排者/修复阶段的裁定，不在只读校验范围；也无运行期证据表明已发生实际范围闭合误判（T042 未执行，影响为文本推导）。此外 finding 未讨论一种辩护性读法：C-39 开头「plan 声明的 Expected Artifact Set ∪ 证据落点类」或可导入 plan PA11 的三目录定义而括号仅作简写，但 C-39 括号为字面闭合枚举、无「等/例如」开放性措辞，该读法不足以消解字面矛盾，不影响 confirm。

#### `r2-a3-F002` — verdict `pass` · 127-deterministic-checklist-gate-verify-r2-a3-f002.verdict.json

- **check `verify-r2-a3-f002`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/tasks.md:170 (T002), :41-90 (Plan-Derived Coverage rows #1-#50), :294 (T042); .specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md:14 (C-39); .specify/specs/127-deterministic-checklist-gate/plan.md:80 (PA11), :519 (Evidence-sink class), :217-521 (Expected Artifact Set 292 rows); .specify/specs/127-deterministic-checklist-gate/requirements.md:355 (SC-009)
  - **evidence_supported**:
    > plan.md Expected Artifact Set (L217-L521) mechanically recounted = 292 members (13 standard-spec-stage / 267 feature-delivery / 10 pinned-test / 2 lifecycle-target) with no 'baseline' or 'coverage-baseline' row; plan.md:80 (PA11) and plan.md:519 define the Evidence-sink class as only the three directory families test-evidence/, checkpoints/, checklists/; tasks.md:170 (T002) redirects the freeze output to .specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt (spec root); tasks.md Plan-Derived Coverage rows #1-#49 (L41-L89, 292 folded members) contain no row covering that path and row #50 (L90) lists only the three directory families; tasks.md:294 (T042) requires classifying every change-set path as EAS member / three-directory evidence-sink class / violation and asserting violation count 0; requirements.md:355 (SC-009) asserts 违规计数 = 0; contracts/adjacent-distribution-guard.contract.md:14 (C-39) limits the evidence-sink class to test-evidence/ and checkpoints/; `git diff --name-only 3152eaa216f281b881e5df14ca68180fac3e142c..HEAD` already includes .specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt (introduced by tasks commit d7de991cb), so the file is in the feature-base change set and outside both EAS and evidence-sink class, hence under T042's three-way classification it can only be a violation — matching the finding's conflict with SC-009's violation-count-0 assertion.
  - **evidence_not_supported**:
    > (1) The finding's evidence line-range citation 'L54-L88 的 49 行 EAS 成员' is imprecise: EAS member rows #1-#49 actually span tasks.md L41-L89 (and the artifact header ':54-90' skips rows #1-#13 at L41-L53); L54-L88 covers rows #14-#48 (35 lines), though the substantive claim (no row among all 50 covers coverage-baseline.txt) holds across the full table L41-L90. (2) The SC-009 conflict is a static declaration contradiction, not an observed T042 run result — implementation has not started, T042 has not executed, and the verifier cannot observe its actual classification output. (3) Adjacent facts observed outside this finding's claim: C-39's evidence-sink text omits checklists/ (while plan.md:80/:519 and tasks.md:90 include it), and journal.md is likewise outside EAS and the three-directory class; neither is asserted by this finding and neither changes its result.

#### `r2-a3-F003` — verdict `pass` · 127-deterministic-checklist-gate-verify-r2-a3-f003.verdict.json

- **check `r2-a3-F003`** · result=`confirm` · severity_after=`CRITICAL` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/tasks.md:308-309; .specify/constitution.md:325; .specify/specs/127-deterministic-checklist-gate/tasks.md:31
  - **evidence_supported**:
    > 逐字复读确认：tasks.md:308（T047，行首 `- [ ]`，`[blockedBy: T046]`）要求运行 GATE-1…GATE-5、记录读数，并「confirm `verification.md` carries a `SC-NNN_status=` line for every SC-001…SC-009 and zero open `[ ]` task rows remain」；tasks.md:309（T048，行首 `- [ ]`，`[blockedBy: T047]`）要求「after the Pre-Status-Flip Gate passes (T047 gate readings recorded, every-SC status lines in `verification.md`, zero open task rows)」再更新 `.specify/features/127-deterministic-checklist-gate.md` 与 `.specify/features.md` 两载体（状态翻转在 T048 体内）；constitution.md:325 原文为「**Pre-Status-Flip Gate** (Planned→Implemented): requires zero open `[ ]` tasks AND a status line for every Success Criterion in `verification.md`」；tasks.md:31 的 GATE-3 给出机械读法「No `[ ]` or `[>]` task rows remain — check: `grep -cE '^- \[[ >]\]' .../tasks.md` returns 0」。因 T048 被 `[blockedBy: T047]` 排在 T047 之后，T047 校验时 T048 必为未勾选的 `[ ]` 行（T047 自身在执行完成前亦为 `[ ]`），GATE-3 的 grep 此时至少返回 2 而非 0，T047 的 zero-open 确认无法成立；T048 的执行前提同样要求 gate 已通过（含 zero open task rows），而 T048 自身执行前仍为 `[ ]` 行，循环无法在任务序任一规定门校验时点满足。git show c019f41e3 证实 repair-r1 对调了原 T047（载体同步）/T048（Completion Gate）顺序并在两条新增 zero-open 前提，finding 的历史陈述属实。当前 analyze 阶段实测 grep 计数为 48（含 T047/T048），无 `[~]` 延期豁免，矛盾不是措辞歧义。
  - **evidence_not_supported**:
    > 被引工件无法支持「无法在任何时点成立」的全称措辞严格为真：T048 完成并将自身行勾为 `[x]` 之后，zero-open 在技术上可以成立；但状态翻转按 T048 字面要求发生在 gate 通过之「后」且就在 T048 体内，故该措辞仅在最终勾行时点略宽，不改变矛盾实质，不支持降级。工件亦无法确定修复方向（调整任务序使收口任务先闭合、或澄清 gate 对收口任务行的例外口径），属编排者/修复阶段的裁定，不在只读校验范围；是否存在未写明的执行约定（如 GATE-3 计数排除 T047/T048、或先勾行后翻转）无法从被引原文观察——原文无任何此类豁免。该矛盾为文本推导，尚无运行期误判证据（任务尚未执行）。

#### `r3-a1-F001` — verdict `pass` · 127-deterministic-checklist-gate-verify-r3-a1-f001.verdict.json

- **check `r3-a1-F001-check`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/requirements.md:196,227,347-355,382-396
  - **evidence_supported**:
    > requirements.md:227 (FR-012) mandates modal-verb-consistency check FR/SC definition lines and report finding when missing normative modal verbs or using lowercase/mixed-case variants (如 `must`、`Should`); requirements.md:396 (Clarifications) repeats the same rule; requirements.md:196 (Edge Case lint 误报边界) exempts only 无规范情态动词的纯叙述行与问题式 checklist 项. Recompute over requirements.md:347-355 shows all 9 SC definition lines (SC-001…SC-009) have 0 matches for MUST NOT|MUST|SHALL NOT|SHALL|SHOULD NOT|SHOULD|MAY (9/9 empty). requirements.md:227 contains the lowercase/mixed-case code-span tokens `must` and `Should`. No clause anywhere in requirements.md exempts SC definition lines, definition lines containing the rule's own vocabulary, or question-form/descriptive SCs. Therefore, under FR-012's literal rule, all 9 SC definition lines of this spec's canonical requirements.md deterministically self-trigger the missing-modal-verb finding.
  - **evidence_not_supported**:
    > Runtime finding counts cannot be observed: scripts/python/validate-checklist.py does not exist yet in this worktree (implementation is downstream), so the actual engine behavior (e.g., whether an implementation strips code spans before checking `must`/`Should` in FR-012's own line, or special-cases SC lines/word-list lines) is unobserved and not fixed by the cited text. The propagation_surface claims (plan C-19/C-20, fixtures, methodology owner page) were not read/verified in this pass; only requirements.md was cited and checked. The claim that the rule '必然自触发' on the spec's own canonical input is supported specifically via the 9 SC definition lines; the FR-012-line code-span trigger additionally depends on the unspecified question of whether quoted backticked examples count as '使用' variants.

#### `r3-a3-F001` — verdict `pass` · 127-deterministic-checklist-gate-verify-r3-a3-f001.verdict.json

- **check `r3-a3-F001-check`** · result=`confirm` · severity_after=`CRITICAL` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/tasks.md:10,33,180-183,250-252,264-266,278-279; .specify/constitution.md:281,283
  - **evidence_supported**:
    > tasks.md:279 T038 carries [blockedBy: T037] and adds new assertions in existing pinned tests: test_compile_propagation_order.py manifest `--feature` and compiled-face `--feature <FEATURE>` propagation assertions; test_review_p1_recheck_waiver.py validator call assertion; test_expression_compatibility.py authored ALLOWED_POST_BASELINE_CHANGES entry with new content markers; test_store_layout_migration_us1_us2.py and test_store_layout_migration_us3_us6.py repair-entry literal assertion (the remaining two files are comment-only size refreshes). tasks.md:278 T037 [blockedBy: T033,T036]; :252 T033 [blockedBy: T032]; :251 T032 [blockedBy: T031]; :250 T031 (manifest `--feature` + compile/regen/sync propagation) [blockedBy: T029,T030] with T029<-T028<-T016<-...<-T007; :264-266 T034 [blockedBy: T006] -> T035 -> T036; implementation rows T007-T027 at :193-234; therefore T038 is downstream of implementation T007-T035. tasks.md:183 T006 red run executes only tests/unit/test_validate_checklist.py, tests/contract/test_checklist_validator.py and tests/contract/test_checklist_gate.py, not the seven re-pinned modules. tasks.md:10 Tests Mode ON claims red-first recorded by T006 and GATE-5; tasks.md:33 GATE-5 validates only the five-key red-run record shape/contents in verification.md. T003/T004/T005 (:180-182) contain no assertion for ARG_MANIFEST `--feature` source propagation or the create-checklist validator invocation (T005 covers only the compiled Wrap-up `--feature <FEATURE>`, sanitize literal, refusal/migrate row, template/methodology/driver/init/fanout), so those new-behavior assertions have no pre-implementation red witness. constitution.md:281/283 Principle IV MUST: 'Write or update tests BEFORE implementing new behavior (Red-Green-Refactor)'.
  - **evidence_not_supported**:
    > The phrase 'adds/updates new-behavior assertions in seven existing pinned tests' overstates the file count: only 5 of the 7 receive assertion/allowance changes, while tests/contract/test_feedback_step_reference_form.py and tests/contract/test_docs_step_injection.py receive comment-only size refreshes (tasks.md:279). The finding also does not separate the partially covered behaviors: T005 (:182) already asserted, pre-implementation, the compiled-face `--feature <FEATURE>`, sanitize SKILL.md literal and migrate/refusal literal (red-run by T006), so red-first coverage exists elsewhere for those two; the missing pre-implementation witness is cleanest for the manifest-source `--feature` assertion (T031 behavior) and the create-checklist validator-call assertion (T028 behavior). Whether tasks-stage ordering alone amounts to a runtime violation, and how implement actually executes (e.g. inserting a red run before implementation), is unobservable at this verify point: verification.md/GATE-5 runtime records and implement-stage behavior do not yet exist. Applying Principle IV's MUST to supplemental post-implementation re-pins of pinned tests is the finding's interpretive reading of the constitution wording.

#### `r3-a3-F002` — verdict `pass` · 127-deterministic-checklist-gate-verify-r3-a3-f002.verdict.json

- **check `verify-r3-a3-f002-c1`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/tasks.md:214-235,278,324; .specify/templates/tasks-template.md:123; .specify/skills/internal/implement-feature/SKILL.md:121-123,134
  - **evidence_supported**:
    > tasks.md:278 T037 的唯一标签是 [blockedBy: T033,T036]（仅等待 US5 验证 T033 与 US6 验证 T036）。对 tasks.md 全量复算（43 个 [blockedBy: ...] 标签 / 48 条依赖项）：T037 祖先闭包 23 个任务不含 T017–T027；反向引用显示 T022/T024/T027 无任何引用者，T017–T026 仅被 US3/US4 链内后继引用（T018←T017、T019←T018、T020←T019、T021←T020、T022←T021、T024←T023、T026←T025、T027←T026），链外零引用（无出边）；T048 祖先闭包恰缺 {T001,T002,T017..T027}，与 finding 所列完全一致；US5/US6 链起点 T028[blockedBy:T016]、T030[blockedBy:T006]、T034[blockedBy:T006] 均不经过 US3/US4，故 T033/T036 可在 T017–T027 未完成时置 [X]，T037 随之合法未阻塞。tasks.md:214–235 完整覆盖 T017–T027 各行；tasks.md:324 文本声明“US7 (Phase 8): 依赖 US3/US4/US5/US6 全部内容编辑完成（T033/T036）”，而 T033/T036 只代表 US5/US6，US3/US4 无对应任务号——声明的依赖与 blockedBy 标签图缺边相互矛盾。T037 运行三个新测试模块（tests/unit/test_validate_checklist.py、tests/contract/test_checklist_validator.py、tests/contract/test_checklist_gate.py），其通过前置为 T018–T020 的 lint 实现（fixture 代码在 T003，tasks.md:180）与 T023/T025/T026 的模板/方法指引编辑；按 tasks.md:278 语义 T037 会在这些实现/验证（T021/T022/T027）缺席时被允许执行。语义依据：.specify/templates/tasks-template.md:123 定义 [blockedBy] 为机器可检显式依赖（所列每个任务 [X] 前 MUST NOT start）；.specify/skills/internal/implement-feature/SKILL.md:122-123 的拓扑规则同义（带 [blockedBy] 的行在所列 blocker 全部 [X] 前 MUST NOT start）。
  - **evidence_not_supported**:
    > 计数/措辞微差（不影响结论）：(1) finding 称“48 [blockedBy] tags”，实为 43 个 [blockedBy: ...] 标签、48 条依赖项（差额来自 T006/T031/T037/T041 四个多依赖标签）；(2) “grep blockedBy: yields zero hits on T017–T027”按字面不成立——US3/US4 链内有 11 条引用（T018←T017…T022←T021、T024←T023、T026←T025、T027←T026），成立的只是链外无任何任务引用 T017–T027（无出边）；(3) “lint fixtures (authored T018–T020)”归属略偏——lint 红/绿 fixture 测试代码在 T003 编写（tasks.md:180），T018–T020 实现被其检验的规则。超出工件可观察范围：真实执行中 T037 是否真的提前运行取决于执行器策略——implement-feature SKILL.md:134 同时要求 Phase-by-phase（US3/US4 位于 Phase 4/5，先于 Phase 8），严格相位串行时缺边未必立即致错，但按 blockedBy 拓扑规则 T037 在 T033/T036 为 [X] 后即合法未阻塞（多代理/按依赖图推进的执行器可提前执行）；本验证为只读重读与图复算，未运行测试文件，未观察任何真实执行或 T037 的执行结果；HIGH 严重度属分级判断，不是工件中记录的事实。

#### `r4-a1-F001` — verdict `pass` · 127-deterministic-checklist-gate-verify-r4-a1-f001.verdict.json

- **check `r4-a1-F001-check`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/requirements.md:198,216-220,234,290,349
  - **evidence_supported**:
    > L234 (FR-016) contains verbatim 「带该声明的超限 checklist 允许且不产生 finding」 with no scope qualifier; L198 (Edge Cases — soft cap 边界) contains 「41+ 项且头部 meta 块带非空 [[STR-006]] 溢出声明（`**Overflow**:` 后跟理由与覆盖映射）判过且无 finding」; L349 (SC-003) contains 「41+ 带 [[STR-006]] 溢出声明判过」; L290 (A-05) contains 「…方允许；无声明超限报 `soft-cap-overflow-undeclared` warning」. L216 (FR-004) states 「退出码语义 MUST 为 0 = 无 error（允许 warning）、1 = 至少一个 error、2 = 输入/解析错误」. L217–L220 (FR-005…FR-008) impose MUST-report error findings for malformed/non-contiguous CHK numbering, traceability below floor or dangling anchors, forbidden leading word, and invalid file:line, with no exemption for >40-item Overflow-declared checklists. Therefore, on the same checklist object that carries a non-empty `**Overflow**:` declaration and any FR-005…FR-008 defect, the unqualified 「不产生 finding」/「判过」 claims conflict with the MUST error-finding rules and FR-004's exit-1 rule; the pass/no-finding wording is not textually restricted to the soft-cap-overflow-undeclared warning or soft-cap dimension (L198's parenthetical 「不改变由 error 决定的退出码」 attaches only to the no-declaration warning clause, not to the declared clause).
  - **evidence_not_supported**:
    > Downstream propagation (plan, contracts check-rules/soft-cap, tasks, validate-checklist.py verdict, SC-003 acceptance fixtures) was not inspected or verified: those artifacts are outside the cited evidence and the engine is not yet implemented at this requirements stage. The claim of 'mutually exclusive outcomes' is supported specifically for a checklist that both carries the Overflow declaration and has any FR-005…FR-008 error; an otherwise-clean 41+ Overflow-declared checklist yields no conflict (no findings / exit 0 under both clauses). Whether an implementer would contextually resolve the passage as soft-cap-dimension-only is a judgment not decidable from the artifact text. Additionally, A-05 (L290) states only 「方允许」 and does not itself contain 「判过」/「无 finding」, so listing A-05 as a source of the no-finding/pass wording is slightly over-attributed.

#### `r4-a3-F001` — verdict `pass` · 127-deterministic-checklist-gate-verify-r4-a3-f001.verdict.json

- **check `r4-a3-F001-check`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: contracts/engine-interface.contract.md:17,19; contracts/check-rules.contract.md:15; contracts/template-methodology-wiring.contract.md:11; tasks.md:18,180,194,199,214; research.md:172-179; data-model.md:25-36,141-142
  - **evidence_supported**:
    > 被引条款原文核实准确：engine-interface.contract.md:19（C-07）原文「不带 `--lint` 时仅运行四项结构检查；带 `--lint` 时仅运行所选 lint 规则，其规则名作为 `checks[].label` 与 `findings[].label`」；template-methodology-wiring.contract.md:11（C-27）原文「MUST 承载四项结构检查（C-08…C-12）、三条 lint（C-17…C-21）」；check-rules.contract.md:15（C-14）原文「超限而无有效声明 MUST 报 `label=soft-cap-overflow-undeclared`、`severity=warning` 的 finding」，全句未限定运行模式；该 label 不在 C-07 封闭规则名（scope-predicate-drift / modal-verb-consistency / credential-channel-cross-reference / all）内，也不在 DoD-1（tasks.md:18）点名的四项结构检查 label（chk-contiguous / traceability / forbidden-leading / file-line）内；engine-interface.contract.md:17（C-05）只定义 checks[] 元素形状 {label, status, count}，未定义承载 soft-cap 的 checks[] 条目；tasks.md:194（T008）报告装配未提 soft-cap，tasks.md:199（T013）要求超限无声明时发 label=soft-cap-overflow-undeclared、severity=warning 的 finding，tasks.md:180（T003）要求对应红/绿 fixture，tasks.md:214（T017）重复同一封闭集表述。复算 grep 确认 contracts 内无 soft-cap 的 checks[] label 定义。因此 C-07/C-27 的默认模式封闭集（四项结构检查）与 C-14 无模式限定的 MUST 发射要求之间存在真实冲突/缺口：soft-cap 既非四项结构检查也非 lint 规则。
  - **evidence_not_supported**:
    > 超出被引证据或需限定的部分：(1) 「the two clauses classify the same object into incompatible closed sets」措辞略强：C-14 本身未声明模式或闭集，冲突来自 C-07 的封闭集措辞与 C-14 无条件 MUST 的组合，而非两条款各自显式分类同一集合。(2) 「C-05/C-14 never define a checks[] entry」对契约文本属实，但设计记录 research.md:177-179（C-D5）明言 soft-cap「不是 checks 数组中的独立检查行（checks 在结构模式恒为四项）」，data-model.md:25-36（E-3/E-4）与 :141-142（V-09）也把 soft-cap-overflow-undeclared 归为独立告警 label 而非检查 label——无 checks[] 条目是已记录的设计选择；不过这些设计记录未回写契约，且未消解 C-07「仅运行四项结构检查」与 soft-cap warning 必须发射之间的字面冲突（也未明说 --lint 模式是否抑制 soft-cap）。(3) 被引 grep 证据与复算不符：grep -n "soft-cap" contracts/*.md 实际命中 check-rules.contract.md:1（标题）、:15（C-14）、template-methodology-wiring.contract.md:10（C-26），并非 C-15/C-27；但「契约无 soft-cap checks[] label」的结论仍成立。(4) 传播面 scripts/python/validate-checklist.py 与 tests/unit/test_validate_checklist.py、tests/contract/test_checklist_validator.py 当前均不存在（pre-implementation），实现/测试层传播不可观察，仅由 tasks 文本支持。

#### `r5-a3-F001` — verdict `pass` · 127-deterministic-checklist-gate-verify-r5-a3-f001.verdict.json

- **check `r5-a3-F001-check`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: contracts/engine-interface.contract.md:16 (C-04); contracts/engine-interface.contract.md:18 (C-06); contracts/check-rules.contract.md:14 (C-13); tasks.md:194 (T008); tasks.md:198 (T012); supporting: data-model.md:45 (E-6 status derivation)
  - **evidence_supported**:
    > 五处被引行号与原文逐字核实（sed 实跑复算）：(1) engine-interface.contract.md:16（C-04）「…仓库根不可解析（非 git 工作树且未给 `--repo`）时 `file-line` 检查判 `degraded` 并报 `label=repo-unresolvable`、`severity=warning` 的 finding，总 `status=degraded`（非 `ok`），不得静默通过，无 error 时退出码仍为 0」——总 status=degraded 的赋值句无条件，仅对退出码附加「无 error 时」限定。(2) engine-interface.contract.md:18（C-06）「1 = 至少一个 error finding…；`status=error` 与退出码 1 对齐」——构造用例含至少一个 error finding ⇒ 退出码 1 ⇒ status=error 对齐。(3) check-rules.contract.md:14（C-13）「总 `status` 为 `degraded`（非 `ok`），该检查不得显示为 `pass`」——无条件且无任何 error 限定语。(4) tasks.md:194（T008）「`status` derivation (`error` if any error finding, else `degraded` if file-line degraded, else `ok`)」——显式 error > degraded > ok 优先级，构造用例判 error。(5) tasks.md:198（T012）「unresolvable repo root → … and total `status=degraded` (exit 0 when no error)」——与 C-04 同表述，括号仅限定退出码。额外同向核对：data-model.md:45（E-6）「`status` 派生：任一 error finding → `error`；否则 `file-line` 检查 `degraded` → `degraded`；否则 `ok`」与 T008 一致。构造用例可达性核实：默认结构模式（C-07）同时运行 traceability 与 file-line 检查；仓库根不可解析只降级 file-line，不影响 traceability 追溯率低于 80% 产出 error finding（C-10），两条件可同时成立。顶层 `status` 为单值，`degraded` 与 `error` 互斥，故按字面三类条款不可同时成立；finding 的 statement 与引证与原文一致。
  - **evidence_not_supported**:
    > 超出被引证据或无法观察的部分：(1) C-06 字面仅写「`status=error` 与退出码 1 对齐」（对应关系），未明文规定「存在 error finding 时总 status MUST 为 error」的推导规则；显式优先级只由 T008（及未被引用的 data-model.md:45）给出，finding 将 C-06 列为对立方属合理但略强的解读。(2) C-04/T012 的括号「无 error 时退出码仍为 0」/「(exit 0 when no error)」可被辩护性解读为整段降级叙述隐含限定于无 error 情形；采该读法时 C-04/T012 退化为「缺 error 情形说明」而非直接矛盾——但 C-13 完全无此限定且 C-04 的状态赋值句无条件，核心矛盾（C-13 vs T008）仍成立。(3) 实现与测试尚不存在（scripts/python/validate-checklist.py 未落盘，tasks.md 条目全部未勾选），propagation_surface 所列脚本/测试/SC-001/SC-002 影响为前瞻性推断，非运行期已观察缺陷。(4) 未核查 requirements.md 层（FR-008 仅要求总 status 非 ok，兼容两值），因其不在被引证据内；该层是否另有直接矛盾不影响被引五处的判定。

#### `r5-a3-F002` — verdict `pass` · 127-deterministic-checklist-gate-verify-r5-a3-f002.verdict.json

- **check `r5-a3-F002-check`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: contracts/adjacent-distribution-guard.contract.md:16 (C-41); tasks.md:53 (Plan-Derived Coverage row 13); tasks.md:296 (T044); plan.md:80 (PA11); plan.md:238 (EAS requirements.md row)
  - **evidence_supported**:
    > 三处被引原文逐字核实：(1) adjacent-distribution-guard.contract.md:16（C-41）原文「`requirements.md` 的 `**Input**` 五段引文（§1.1 授权行 + §1.2 四条 backlog 原文块）保持逐字承载且在任何后续阶段不被改写」——绝对禁止性规范，覆盖 tasks/implement 等一切后续阶段。(2) tasks.md:53（Plan-Derived Coverage row 13）原文「| 13 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/requirements.md` | update | T044 | 仅当逐字复验失败时就地修复 Input；否则只读 |」——Action 列为 `update` 并授权「复验失败时就地修复 Input」。(3) tasks.md:296（T044）原文「compare the five `**Input**` quotes … character-by-character … (diff must be empty), confirm requirements.md FR/SC/Input unchanged; record the reading …」——只要求确认不变、差为空并记录，无任何修复分支。三者组合在复验失败场景下给出互斥处置：C-41 禁止改写、T044 只命令确认不变并留证、row 13 授权就地改写受保护原文；且 row 13 的 `update` 动作与 plan.md:80（PA11「`requirements.md` 在 plan 阶段只读（不改 FR/SC/Input）」）及 plan.md:238（EAS 行「requirements.md | standard-spec-stage | modify | … plan 阶段只读，不改 FR/SC/Input」）的只读立场也不一致（同表其余 plan 阶段产物行 1–11 均为 `verify`）。finding 的 claim 与 propagation_surface 中「requirements.md Input / T044 / SC-008 验证」均有原文支撑（SC-008 见 requirements.md:354 要求五段引文逐字节一致），属真实矛盾而非表述夸张。
  - **evidence_not_supported**:
    > 超出被引证据或无法观察的部分：(1) 「若复验失败，T044 要求仅确认不变并记录」中的「仅」是对 T044 缺席失败分支（未写任何修复或停机程序）的推断，T044 字面并未显式规定失败时的处置条款；不过它确实不含任何修复授权。(2) propagation_surface 中的「T042 范围闭合审计」仅为间接关联：T042（tasks.md:294）审计的是变更集 ⊆ 允许集，requirements.md 本身在 EAS 内，改写 Input 不必然触发 T042 违规，该传播面比 finding 表述更弱。(3) 当前为 pre-implementation 状态（tasks 全部未勾选），尚未发生对 requirements.md Input 的实际改写；该矛盾目前停留在规范文本层，行为层后果不可观察。(4) row 13 的 `update` 动作直接沿袭 plan EAS 的 `modify` 动作，finding 未提及这一来源，但这不消解「仅当失败时修复」备注与 C-41/T044 的字面互斥。

#### `r6-a1-F001` — verdict `pass` · 127-deterministic-checklist-gate-verify-r6-a1-f001.verdict.json

- **check `r6-a1-F001-check`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/requirements.md:257 (FR-027); :221 (FR-009); :296 (A-11); :308 (RS-001); :335 (EP-006); :347 (SC-001); :61; :185; :252 (FR-025); :359 (SC-001 Source); :365 (SC-007 Source); repo paths: scripts/bash/run-tests.sh 与 .specify/scripts/bash/run-tests.sh（均 git 跟踪、内容不同）
  - **evidence_supported**:
    > 独立复算与原文核实：(1) grep 命中 11 行——行 61/185/221/252/296/308/335/347/359/365 共 10 处 `scripts/bash/run-tests.sh`（无 `.specify/` 前缀）与行 257 一处 `.specify/scripts/bash/run-tests.sh`，两集合不相交，与 finding evidence 逐项一致。(2) 原文：行 257 FR-027「验证与提交纪律 MUST 遵守：测试执行唯一入口为 `.specify/scripts/bash/run-tests.sh`」；行 221 FR-009「校验器 MUST 配有经唯一测试入口 `scripts/bash/run-tests.sh` 运行的测试」；行 61 现状锚点「测试入口：唯一入口 `scripts/bash/run-tests.sh`」；行 296 A-11「后续阶段经唯一入口 `scripts/bash/run-tests.sh` 取证」；行 308 RS-001「本仓既有唯一入口只消费」+ Contract 列 `scripts/bash/run-tests.sh` + Joint acceptance「经唯一入口运行」；行 335 EP-006「唯一测试入口 `scripts/bash/run-tests.sh`」；行 347 SC-001「全部经 `scripts/bash/run-tests.sh` 运行」；行 185 验收场景 3、行 252 FR-025「所有测试经 `scripts/bash/run-tests.sh` 运行」、行 359/365 均写 `scripts/bash/run-tests.sh`。同一对象「测试执行唯一入口」在 requirements.md 内被两个不相交字面路径同时称为「唯一」，且 FR-027 与 FR-009 均为 MUST 级条款——文本内部不一致成立。(3) 仓库侧补证：两路径是 worktree 内两个独立且均 git 跟踪的文件（scripts/bash/run-tests.sh 19001 B、mode 755；.specify/scripts/bash/run-tests.sh 22043 B、mode 600），cmp rc=1（自 byte 23, line 2 起不同），确为两个不同实际文件而非同一路径的两种书写；requirements.md 全文无任何条款声明两路径等价或指定测试入口取哪一侧（`.specify/scripts/` 其余出现行 200/239/240/250/294/399 均为镜像对或技能调用语境，未调和本条冲突）。
  - **evidence_not_supported**:
    > 超出被引证据或无法观察的部分：(1) finding artifact 头把 `:353`（SC-007 定义行）列为被引位置，但行 353 本身不含任一测试入口路径字样（无 `run-tests`）；SC-007 相关命中实际在行 365（SC-007 Source）。属位置指针不精确，不影响核心 claim（10+1 处命中已逐行复核）。(2) 「互斥」的定性略强于原文：requirements.md 未说明两路径是二选一的替代实现，也未说明是否有意区分框架源（scripts/）与运行时投影（.specify/scripts/）；FR-023（行 250）与 A-09（行 294）声明 scripts 为 strict 镜像对（两侧应逐字节一致），若镜像严格成立可辩护为同一逻辑入口的两种投影写法——但规范文本未写明等价，且当前工作树两文件实测不同（cmp rc=1），故字面冲突仍成立，不构成 reject/downgrade。(3) propagation_surface（plan → tasks → 测试执行与验证命令路径）无法在本验证中观察：plan.md/tasks.md 不在本 finding 读域，未读取；本验证只复算 requirements.md 文本并检查两脚本路径的存在性/分立性，未实际运行任一测试入口，也未裁定两脚本内容差异的成因（该差异属仓库现状观察，非 finding 所引证据）。

#### `r6-a1-F002` — verdict `pass` · 127-deterministic-checklist-gate-verify-r6-a1-f002.verdict.json

- **check `r6-a1-F002-check`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: .specify/specs/127-deterministic-checklist-gate/requirements.md:353 (SC-007); :365 (SC-007 Source); :252 (FR-025); :335 (EP-006); :258 (FR-028); :355 (SC-009); :179/:185 (US7); :308 (RS-001); :312 (RS-005)
  - **evidence_supported**:
    > requirements.md 全文逐行复算支持核心 claim：(1) :353 SC-007 写「定向/相关套件相对冻结基线失败名 `comm -13` 为空（零新增失败）；新脚本在既有 `script-interface-check.py` 下不产生新增违规」，判据为「失败名差为空 + 新守卫通过 + script-interface 读数零新增」，证据指针为「定向测试输出、基线比较读数与检查器输出」——均未具名基线文件路径、冻结提交/时机或 owner。(2) :365 SC-007 Source 写「相对冻结基线的失败名 `comm -13` 比较读数、`script-interface-check.py` 输出」，同样无基线参照物。(3) :252 FR-025 结尾写「失败名相对冻结基线零新增」，未具名基线。(4) :335 EP-006 的 Evidence=「待 plan/implement 实测收集与基线冻结」、Status=`unverified`，证实基线冻结尚未发生、工件内不存在已命名基线。(5) 对照 :258 FR-028 与 :355 SC-009 均明确给出「基线参照物 = feature base 提交 `3152eaa216f281b881e5df14ca68180fac3e142c`」，而 SC-007/FR-025 只写「冻结基线」，构成同文档内基线参照物写法不一致。(6) 全文检索 `基线` 共 10 行（179/185/252/258/308/312/335/353/355/365），无任何基线文件路径、无 latin `baseline` 命中、无冻结 owner；`:353` 的 `script-interface-check.py` 零新增违规未钉住比较基线面（既有违规清单/基线文件均未具名）。引用的所有行号（353/365/252/335/258/355/179/185/308）与原文精确对应。
  - **evidence_not_supported**:
    > 唯一的证据偏差是计数而非主张：finding 声称「全文 `基线` 命中 8 行」，实测 `grep -c '基线'` 为 10 行（finding 枚举 8 个具名行 + 正文另提 EP-006:335，但漏计同样含「基线」的 RS-005:312「基线 `compile-embeds --check` = 87 units zero drift」，该行属编译面基线，与测试失败名基线无关）；此偏差不影响「SC-007/FR-025 缺基线参照物」的核心结论。另：EP-006:335 的「待 plan/implement 实测收集与基线冻结」提供了粗粒度阶段线索（基线将在 plan/implement 冻结），但未给出具体冻结时机/提交/owner，不足以否定「未具名」；「无法机械复算」仅就已核定域的 requirements.md 文本成立，验证者无法观察 plan.md 或后续阶段是否另行钉住基线文件路径与 owner（超出本次读域，未读取）。

#### `r7-a2-F001` — verdict `pass` · 127-deterministic-checklist-gate-verify-r7-a2-f001.verdict.json

- **check `r7-a2-F001`** · result=`confirm` · severity_after=`HIGH` · evidence_ref: plan.md:65, plan.md:80, plan.md:98, plan.md:122, plan.md:174, plan.md:520, plan.md:683; data-model.md:101-104, data-model.md:121-123; feature-ref.md:94, feature-ref.md:96; contracts/adjacent-distribution-guard.contract.md:13-14 (C-38/C-39); tasks.md:90, tasks.md:294 (T042)
  - **evidence_supported**:
    > 1) plan.md:98 (Constitution Check VI) 与 plan.md:683 (EP-006) 明文要求 implement 起点经 `scripts/bash/run-tests.sh --full --names-out .specify/specs/127-deterministic-checklist-gate/baseline-failed.txt` 在 spec 根产出并冻结名字级失败基线；feature-ref.md:94 (SC-007) 的零新增判据以 `<spec-dir>/baseline-failed.txt` 为比较参照物（tasks.md:21/29/276/282/384 与 contract C-38 同）。2) 允许集条款逐字复算：plan.md:65 (Constraints)、plan.md:80 (PA11)、plan.md:122 (Re-check ④)、plan.md:520 (Evidence-sink class)、data-model.md:101-104 (E-15 EvidenceSinkClass)、data-model.md:121-123 (I-12)、feature-ref.md:96 (SC-009) 均只允许 EAS ∪ {test-evidence/, checkpoints/, checklists/ 下全部文件} ∪ {spec 根 coverage-baseline.txt}（contract C-39 行 14 与 tasks.md:90 / T042 行 294 同），无 baseline-failed.txt。3) 机械解析 plan.md EAS 表（行 224 起，表头+分隔行除外）得 292 个成员行（与 finding 所述 292 一致），无任何成员为 baseline-failed.txt；EAS 中 spec 根直系文件仅 8 份规格文档（plan/research/data-model/quickstart/feature-ref/tasks/verification/requirements，行 226-238）。4) plan.md:174 的 spec 目录树在 spec 根仅列 coverage-baseline.txt，未列 baseline-failed.txt。5) 该文件当前不存在于 spec 目录，且 git check-ignore rc=1（未被忽略）——按 plan 一旦产出即进入 T042 的变更集计算（`git diff --name-only base..HEAD` ∪ untracked），被 T042 的归类清单判为 violation，直接抵触 SC-009/I-12/C-39 的 MUST 包含性封闭。结论：证据支持 claim，severity HIGH 成立（规范级自相矛盾，违反 MUST 且波及 T042 闭合审计）。
  - **evidence_not_supported**:
    > 1) 无实现阶段的实测违规事实：baseline-failed.txt 尚未产出（implement 阶段产物），当前仓库无变更集违规实测，矛盾是 plan/任务/契约文本层的规范不一致，而非已观测的文件系统或测试读数失败；未实际执行 `run-tests.sh --full --names-out` 验证其写出行为（M-14 只验证 `--collect-only` 与 `--help`）。2) 未证明存在任何未检索到的允许条款为该路径背书——已检索 plan.md/data-model.md/feature-ref.md/tasks.md/contracts/ 全部 `baseline-failed` 与允许集命中，均无授权，但不覆盖未引用的其它工件（如 .specify/state 状态脊、requirements.md 以外文档），验证者未读取这些以遵守读域。3) 该 finding 未主张也未验证修复方向（将 baseline-failed.txt 纳入证据落点类/目录树 vs. 改写到 test-evidence/ 下），此属裁定不由本校验承担。4) 精确 severity 分级（HIGH vs MEDIUM）属判断；现有证据表明其抵触 normative MUST 并会使 T042 闭合审计无法通过，支持 HIGH 而非夸大。

## 5. 开放 M/L 清单（转入 implement 关注）

**终态开放 M/L = 36 条（18 MEDIUM / 18 LOW）** — 以 R8 全量重读三包为终态读数（R8 新增 C 0 / H 0）。各轮为全量重读、不继承前轮 id；前轮（R1–R7）M/L 无逐条 disposition 记录，其是否仍存续以 R8 全量重读为准。

### 5.1 逐轮逐包 M/L 检测计数（原始读数）

| 轮次 · 包 | M | L | 小计 | 终态口径 | 全量明细指针 |
|---|---|---|---|---|---|
| R1 · a1 | 9 | 3 | 12 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/a1-findings.md` |
| R1 · a2 | 5 | 6 | 11 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/a2-findings.md` |
| R1 · a3 | 6 | 4 | 10 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/a3-findings.md` |
| R2 · r2-a1 | 14 | 5 | 19 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r2-a1-findings.md` |
| R2 · r2-a2 | 5 | 4 | 9 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r2-a2-findings.md` |
| R2 · r2-a3 | 10 | 4 | 14 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r2-a3-findings.md` |
| R3 · r3-a1 | 14 | 4 | 18 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r3-a1-findings.md` |
| R3 · r3-a2 | 4 | 5 | 9 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r3-a2-findings.md` |
| R3 · r3-a3 | 7 | 5 | 12 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r3-a3-findings.md` |
| R4 · r4-a1 | 13 | 3 | 16 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r4-a1-findings.md` |
| R4 · r4-a2 | 4 | 6 | 10 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r4-a2-findings.md` |
| R4 · r4-a3 | 6 | 4 | 10 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r4-a3-findings.md` |
| R5 · r5-a1 | 12 | 5 | 17 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r5-a1-findings.md` |
| R5 · r5-a2 | 4 | 5 | 9 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r5-a2-findings.md` |
| R5 · r5-a3 | 10 | 6 | 16 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r5-a3-findings.md` |
| R6 · r6-a1 | 15 | 3 | 18 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r6-a1-findings.md` |
| R6 · r6-a2 | 4 | 4 | 8 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r6-a2-findings.md` |
| R6 · r6-a3 | 4 | 6 | 10 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r6-a3-findings.md` |
| R7 · r7-a1 | 14 | 4 | 18 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r7-a1-findings.md` |
| R7 · r7-a2 | 4 | 4 | 8 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r7-a2-findings.md` |
| R7 · r7-a3 | 10 | 5 | 15 | 历史轮次读数（修复轮仅闭合经确认 C/H；是否仍存续以 R8 全量重读为准） | `test-evidence/analyze/r7-a3-findings.md` |
| R8 · r8-a1 | 11 | 11 | 22 | 终态开放（转入 implement） | `test-evidence/analyze/r8-a1-findings.md` |
| R8 · r8-a2 | 3 | 2 | 5 | 终态开放（转入 implement） | `test-evidence/analyze/r8-a2-findings.md` |
| R8 · r8-a3 | 4 | 5 | 9 | 终态开放（转入 implement） | `test-evidence/analyze/r8-a3-findings.md` |
| **合计** | **192** | **113** | **305** | 其中 R8 终态开放 **18 / 18 = 36** | 24 份 findings 文件 |

### 5.2 终态开放 M/L（R8 · 36 条 = 18 M / 18 L）

| 来源包 | M | L | 代表性 id / 一句话 | 明细指针 |
|---|---|---|---|---|
| r8-a1 | 11 | 11 | `r8-a1-F003`（M · FR-026/FR-027 缺 Acceptance Scenario/SC 承载）；`r8-a1-F004`（M · FR-014 常量枚举缺 4 个闭集常量）；`r8-a1-F010`（M · 「由模板生成的最小 checklist」未定义）；`r8-a1-F012`（M · 未定义聚合词/违规计数缺判据）；`r8-a1-F022`（M · scope-predicate 提取文法未闭合）；`r8-a1-F001`（L · 18 vs 20 验收场景计数不符）；`r8-a1-F018`（L · 追溯锚语法未闭合） | `r8-a1-findings.md` |
| r8-a2 | 3 | 2 | `r8-a2-F001`（M · plan Scope 6 vs EAS 7 pinned-test）；`r8-a2-F002`（M · EP-003 Evidence 引 M-01/M-08 不支撑）；`r8-a2-F003`（M · research.md 缺 M-19）；`r8-a2-F004`（L · 行 XVI 误引 C-D2）；`r8-a2-F005`（L · Summary 常量枚举漏 2 个） | `r8-a2-findings.md` |
| r8-a3 | 4 | 5 | `r8-a3-F001`（M · Fact Impact Sweep 7 entries vs 6 distinct）；`r8-a3-F002`（M · T027 blockedBy 缺模板链前提）；`r8-a3-F003`（M · 缺 ID 行的候选行边界未定义）；`r8-a3-F004`（M · `C-nnn` 契约锚解析源未定义）；`r8-a3-F005`（L · C-29 指针收敛缺 description/forbidden-leading 承载）；`r8-a3-F006`（L · row 50 owning tasks 漏 T039/T040）；`r8-a3-F009`（L · C-15 vs C-29 指针目标集不一致） | `r8-a3-findings.md` |
| **合计** | **18** | **18** | 全量 36 条明细见三份 R8 findings 文件（本节不复制正文） | — |

- 代表项均为 implement 前建议顺手闭合的 MEDIUM/LOW；口径 §7：LOW/MEDIUM only → proceed with suggestions。
- 终态开放 M/L 类别计数（R8）：inconsistency 16 · underspecification 9 · ambiguity 7 · coverage-gap 4；duplication 0 · constitution 0 · feature-linkage 0。

## 6. 报告面：Coverage Summary / Feature Linkage / Constitution Alignment / Metrics

### 6.1 Coverage Summary

| 核对项 | 读数（可由输入复算） | 结论 |
|---|---|---|
| 需求制品 | `requirements.md`：402 lines（validate-requirements 口径；wc -l 401）/ 37 definition rows / 6 shared strings；28 FR（FR-001…FR-028 连续唯一）/ 9 SC（Path final 4 · supporting 5）/ 7 US / 20 验收场景 / 12 Edge Cases / 15 A / 13 RS / 8 EP / 11 Clarifications（6+5）；`validate-requirements.py` status ok，0 error / 0 warning | 结构完整 |
| 契约 | 5 份 / 42 clauses C-01…C-42（连续唯一）；每文件 header FR 覆盖 = clause 级 FR tag union；42 个 `[green: contracts/<file>#<C-NN>]` claims 每 clause 恰一次（42/42 unique、合同内升序） | 闭合 |
| 条款覆盖核算 | `account-clause-coverage.py` status ok；claimed clauses 42；FR universe 28 / claimed 28 / uncovered 0；[fr-uncovered] pass (0)；[clause-uncovered] pass (785，0 beyond frozen baseline)；[coverage-baseline-delta] pass (0)；scanned files 422（parsed 319 + named-unparseable 103）；clause universe 3305；[clause-unparsable] fail (103) 为既有跨 corpus 基线告警（0 error / 1 warning） | 闭合 |
| 覆盖基线 | `coverage-baseline.txt` 787 lines（2 header + 785 sorted names）；header base-sha `a0f2403d59f1`；frozen-from 417 files（parsed 314 + named 103） | 冻结可用 |
| 任务 | 48 rows `T001…T048` / 10 phases；42 `[green:]` claims 42/42 unique；28/28 FR、9/9 SC 出现在任务 `承载`；`[blockedBy]` 全存在且无环；Tests Mode ON（T003–T005 先于 T006 红跑）；DoD 6 / GATE 5 | 覆盖闭合；残余见 §5 |
| 计划 / 设计面 | Constitution Check 26 行（I–XXVI）全 Pass；Decision Tensions T-001…T-003 连续；EAS 292 行 = standard-spec-stage 13 + feature-delivery 267 + pinned-test 10 + lifecycle-target 2（无重复路径）；Fact Impact Sweep affected 7 test files / 7 entries（内部计数残留见 r8-a2-F001、r8-a3-F001）；data-model E-1…E-15 / I-01…I-12 / V-01…V-15 连续；research Q1…Q8 / C-D1…C-D6 / M-01…M-18 + M-20（M-19 缺口 → r8-a2-F003） | 除已记录 M/L 外闭合 |
| 检查清单问责（pass H） | quality checklist 40 items（CHK001…CHK040 连续唯一；40/40 traceability anchor；40/40 dimension tags；28/28 FR、9/9 SC、42/42 clauses 被引）；未勾 `[Gap]` 2 条（CHK017→`r8-a1-F010`；CHK028→`r8-a1-F011`）均 raised → `unchecked_gap=2 / unraised=0 / undispositioned=0` → 和 = 0（gate-blocking residual 0）；`checklists/requirements.md` 17/17 `[x]`（0 `[ ]`、0 `[Gap]`） | 欠账 0 |
| Repair gates（repair-r1..r7） | 7 轮一致全通过：validate-requirements 0/0；validate-tasks 0/0；pre-analyze requirements/plan/tasks 均 pass（errors=0, advisories=72, waived=0）；decomposition-check proceed（fr 28 / task 48）；validate-decision-tensions 0/0（3 records）；account-clause-coverage claimed 42 / FR 28/28 / uncovered beyond baseline 0 / status ok | 通过 |
| Zero-finding floor | R8 非零 finding（36 条 M/L；C/H 0）→ 无验证波；R8 三包以全量机械覆盖核算取代抽样：r8-a3 复核 5 contracts / 42 clauses / 48 tasks / 42 green claims / FR 28/28 / SC 9/9；r8-a1 复核 requirements 计数、40 CHK 引用（28/28 FR、9/9 SC、42/42 C）与两注册载体一致。R8 三包未另记抽样大小（全量核对非抽样） | 不适用（覆盖核算全量执行） |

### 6.2 Feature Linkage Summary

| 核对项 | 读数 | 结论 |
|---|---|---|
| 注册表 `.specify/features.md` | 121 data rows / `**Total Features**: 121`；127 row at `:137`，Status `Planned`，detail/spec 路径互指；header Last Updated 记录至 tasks 阶段（requirements→clarify→plan→tasks 读数） | 链接在；状态 `Planned` |
| 详情 `.specify/features/127-deterministic-checklist-gate.md` | Feature ID 127 / Name / Description；Status `Planned`（与 features.md 一致）；Last Updated 2026-12-16 记录至 tasks 阶段；Readers/Reading scenario 声明非空 | 链接在；状态一致 |
| `feature-ref.md` | FR→条款 28 行（FR-001…FR-028 无重复缺号）；SC→证据 9 行（SC-001…SC-009）；42 条款 C-01…C-42 全覆盖、无越界映射；共享交付根 10 条；跨特性边界 6 行 | 域内映射闭合 |
| 标签一致性 | 两注册载体 feature id/name 一致；requirements § Related Feature/A-12 绑定 127 与注册载体一致（r8-a1 复核）；features.md `Planned` == detail `Planned` | 一致 |
| **Feature Linkage %** | 域内可机械计算 100%：FR→clauses 28/28（100%）· SC→evidence 9/9（100%）· clause 覆盖 42/42（100%）· tasks↔FR/SC 28/28、9/9（100%）· 标签/绑定一致 | **100%**（in-domain） |

### 6.3 Constitution Alignment Issues

| 核对项 | 读数 |
|---|---|
| **终态开放 CRITICAL 宪法冲突** | **0 条**（本线无开放 CRITICAL 宪法冲突） |
| 历轮检出并经确认的 CRITICAL 宪法冲突 | 4 条，均已闭合（未改级）：`a3-F013`（宪法 XXVI / tasks 缺两校验点 → repair-r1）· `a3-F014`（宪法 VII Pre-Status-Flip 顺序 → repair-r1）· `r2-a3-F003`（宪法 VII / T047/T048 循环前提 → repair-r2）· `r3-a3-F001`（宪法 IV Test-First / 既有受钉测试新行为缺红先证人 → repair-r3）；闭合证据见 §3.1 主表 |
| R8 复核 | r8-a3 机械核验：Principles IV / VII / IX / XIV / XXI / XXVI 与 workflow gates 无冲突（Tests Mode ON 合理；single-source constant ownership；script-interface via `script_interface_cli.py`；gitignore 两校验点；Pre-Status-Flip 顺序对齐） |
| a1 / a2 域（pass D） | 宪法正文对 a1/a2 读域为 cross-domain；无域内宪法冲突 finding |
| 结论 | **Constitution Alignment Issues（开放）= 0 条**；无原则违背级 open finding |

### 6.4 Unmapped Tasks

- **Unmapped Tasks = 0**：48/48 任务行均有相位归属与 `承载` 段；28/28 FR 与 9/9 SC 出现在任务 `承载`；42/42 条款各被唯一 `[green:]` 任务认领；`[blockedBy]` 端点全部存在且无环（r8-a3 机械复核）。
- Advisory（不造成未映射任务）：`r8-a3-F002`（T027 `blockedBy` 缺模板链前提）、`r8-a3-F006`（row 50 owning tasks 漏 T039/T040、多 T046/T047）、`r8-a3-F007`（[P] 标记与并行声明不一致）、`r8-a3-F001`（Fact Impact Sweep 记账不一致）等开放 M/L 见 §5。

### 6.5 Systemic Observations

1. **「未闭合判据 / 欠指定」簇（cluster，不抬高任何单行 severity）**：跨轮重复出现的 M/L 主题——「由模板生成的最小 checklist」构成、fresh `specify init` fixture 形态、可复算基线参照物、闭合常量/词表枚举、追溯锚语法、scope-predicate 提取文法、未定义聚合词/违规计数判据（`a1-F007/F008/F009/F010` → `r3-a1-F002` → `r5-a1-F001/F002` → `r6-a1-F004/F005` → `r8-a1-F004/F010/F012/F017/F022`）。
2. **「计数 / 簿记不一致」簇**：18 vs 20 验收场景、13 vs 12 Edge bullet、6 vs 7 pinned-test 更新、research 缺 M-19、Fact Impact Sweep 7 entries vs 6 distinct、row 50 owning-task 清单与并行 `[P]` 标记不一致（`r8-a1-F001/F002/F008/F013/F014` · `r8-a2-F001/F003` · `r8-a3-F001/F006/F007`）。
3. **「契约 / 任务 / 计划同步漂移」簇**：多轮修复反复体现为跨载体同步（C-39 两 vs 三目录、`coverage-baseline.txt` / `baseline-failed.txt` 允许集归属、C-07/C-14 soft-cap 归位、顶层 `status` 优先级、测试入口字面统一等）；R8 残余 `r8-a3-F002/F003/F004/F009` 仍属此类。
4. **宪法规训轨迹**：R1–R3 确认的 4 条 CRITICAL 宪法冲突（XXVI / VII / VII / IV）全部闭合；R3 之后无新增 CRITICAL；R8 机械核验无宪法冲突。
5. **验证者边界一致**：23/23 验证者均确认「被引文本层矛盾成立」，同时一致披露未观察实现/运行期后果（pre-implementation），并对个别夸大表述给出收窄（见 §4.2）；本线无 downgrade / reject。

### 6.6 Metrics

- **Total Reqs**: 28 FR + 9 SC（另 7 US / 20 验收场景 / 12 Edge / 15 A / 13 RS / 8 EP / 11 Clarifications / 6 shared strings STR-001…STR-006）。
- **Tasks**: 48 行（T001…T048）/ 10 相位 / 42 `[green:]` claims（42 distinct clauses）/ DoD 6 / GATE 5。
- **Coverage %**: clauses 42/42 claimed（100%）；FR claimed 28/28（100%）；FR→clauses 28/28；SC→evidence 9/9；FR/SC 任务引用 28/28、9/9（100%）。
- **Feature Linkage %**: in-domain 100%（FR 28/28 + SC 9/9 映射完整；两注册载体绑定一致）。
- **Finding 总量（全轮 raw）**: 328 条（R1 42 / R2 46 / R3 42 / R4 38 / R5 44 / R6 38 / R7 42 / R8 36）→ **CRITICAL 4 / HIGH 19 / MEDIUM 192 / LOW 113**。
- **经确认 C/H**: 23 条（C 4 / H 19；confirm 23 / downgrade 0 / reject 0）；全部已闭合（repair-r1..r7）。
- **R8 终态（36 条，全为 M/L）类别计数**: inconsistency 16 · underspecification 9 · ambiguity 7 · coverage-gap 4 · duplication 0 · constitution 0 · feature-linkage 0；**CRITICAL 0 / HIGH 0**；MEDIUM 18 / LOW 18。
- **Metrics（§6 报告面计数）**: Ambiguity 7 · Duplication 0 · Inconsistency 16 · Critical 0（R8 终态开放读数）。
- **验证波**: sent 23 → confirm 23 / downgrade 0 / reject 0（downgrade 率 0/23；reject 率 0/23）。
- **门读数**: R8 新增经确认 C/H = 0；前轮经确认 C/H unresolved/partially = 0 → **门判定 PASS**。
- **清单欠账**: 0（quality checklist 2 个 `[Gap]` 全部 raised → unchecked+unraised+undispositioned = 0；requirements checklist 17/17 勾选）。

## 7. Rerun delta

**口径**: 本线每轮为全量重读（不继承前轮结论、不复用前轮 finding id）。因此：
- **Resolved Since Last Run** = 上一轮经确认 C/H 经 `repair-r{n}.md` 闭合（`Findings closed N/N` + 提交 + U4 PASS）；前轮 M/L 无逐条 disposition 记录，不按 id 声明 resolved。
- **New Since Last Run** = 当轮三包全部新发 finding（id 均新发；经确认 C/H 列名）。
- **carried over（按 id）= 0** —— 全量重读下无跨轮 id 继承；同主题再现以后轮新 id 计（见 §6.5 主题簇）。

### 7.1 R1（首轮）
- 无前轮基线；首轮检测 42 条（C 2 / H 7 / M 20 / L 13）；经确认 C/H 9 条（9/9 confirm）→ repair-r1 `c019f41e3` 闭合。

### 7.2 R2 vs R1（修复提交 `c019f41e3` 后全量重读）
- **Resolved Since Last Run（9 条）**: `a1-F001`、`a1-F002`、`a1-F003`、`a2-F001`、`a2-F002`、`a3-F001`、`a3-F002`、`a3-F013`、`a3-F014` — repair-r1 `c019f41e3`（closed 9/9；U4 PASS）。
- **New Since Last Run（46 条新发：C 1 / H 3 / M 29 / L 13）** — 经确认 C/H 4 条：`r2-a1-F001`、`r2-a3-F001`、`r2-a3-F002`、`r2-a3-F003`（4/4 confirm） → repair-r2 `f6aeea58c` 闭合。
- **Partially / 未闭合 / 具名延后**: 0 / 0 / 0；**carried over（按 id）**: 0（全量重读）。

### 7.3 R3 vs R2（修复提交 `f6aeea58c` 后全量重读）
- **Resolved Since Last Run（4 条）**: `r2-a1-F001`、`r2-a3-F001`、`r2-a3-F002`、`r2-a3-F003` — repair-r2 `f6aeea58c`（closed 4/4；U4 PASS）。
- **New Since Last Run（42 条新发：C 1 / H 2 / M 25 / L 14）** — 经确认 C/H 3 条：`r3-a1-F001`、`r3-a3-F001`、`r3-a3-F002`（3/3 confirm） → repair-r3 `5db624b36` 闭合。
- **Partially / 未闭合 / 具名延后**: 0 / 0 / 0；**carried over（按 id）**: 0（全量重读）。

### 7.4 R4 vs R3（修复提交 `5db624b36` 后全量重读）
- **Resolved Since Last Run（3 条）**: `r3-a1-F001`、`r3-a3-F001`、`r3-a3-F002` — repair-r3 `5db624b36`（closed 3/3；U4 PASS）。
- **New Since Last Run（38 条新发：C 0 / H 2 / M 23 / L 13）** — 经确认 C/H 2 条：`r4-a1-F001`、`r4-a3-F001`（2/2 confirm） → repair-r4 `cc42c6ccf` 闭合。
- **Partially / 未闭合 / 具名延后**: 0 / 0 / 0；**carried over（按 id）**: 0（全量重读）。

### 7.5 R5 vs R4（修复提交 `cc42c6ccf` 后全量重读）
- **Resolved Since Last Run（2 条）**: `r4-a1-F001`、`r4-a3-F001` — repair-r4 `cc42c6ccf`（closed 2/2；U4 PASS）。
- **New Since Last Run（44 条新发：C 0 / H 2 / M 26 / L 16）** — 经确认 C/H 2 条：`r5-a3-F001`、`r5-a3-F002`（2/2 confirm） → repair-r5 `6eb93f4bb` 闭合。
- **Partially / 未闭合 / 具名延后**: 0 / 0 / 0；**carried over（按 id）**: 0（全量重读）。

### 7.6 R6 vs R5（修复提交 `6eb93f4bb` 后全量重读）
- **Resolved Since Last Run（2 条）**: `r5-a3-F001`、`r5-a3-F002` — repair-r5 `6eb93f4bb`（closed 2/2；U4 PASS）。
- **New Since Last Run（38 条新发：C 0 / H 2 / M 23 / L 13）** — 经确认 C/H 2 条：`r6-a1-F001`、`r6-a1-F002`（2/2 confirm） → repair-r6 `6a652f9fa` 闭合。
- **Partially / 未闭合 / 具名延后**: 0 / 0 / 0；**carried over（按 id）**: 0（全量重读）。

### 7.7 R7 vs R6（修复提交 `6a652f9fa` 后全量重读）
- **Resolved Since Last Run（2 条）**: `r6-a1-F001`、`r6-a1-F002` — repair-r6 `6a652f9fa`（closed 2/2；U4 PASS）。
- **New Since Last Run（42 条新发：C 0 / H 1 / M 28 / L 13）** — 经确认 C/H 1 条：`r7-a2-F001`（1/1 confirm） → repair-r7 `5bccc7b67` 闭合。
- **Partially / 未闭合 / 具名延后**: 0 / 0 / 0；**carried over（按 id）**: 0（全量重读）。

### 7.8 R8 vs R7（修复提交 `5bccc7b67` 后全量重读）
- **Resolved Since Last Run（1 条）**: `r7-a2-F001` — repair-r7 `5bccc7b67`（closed 1/1；U4 PASS）。
- **New Since Last Run（36 条新发：C 0 / H 0 / M 18 / L 18）** — 无新增 C/H（无验证波）。
- **Partially / 未闭合 / 具名延后**: 0 / 0 / 0；**carried over（按 id）**: 0（全量重读）。

**Headline**: 前轮 23 条经确认 C/H 全部清零（已闭合，逐条附闭合证据）与 R8 全量重读未见新确认 C/H（0）为两个独立陈述；本报告二者同时成立。

## 8. 只读声明、输入质量记录与限制

- **唯一写面**: 本文件（`.specify/specs/127-deterministic-checklist-gate/test-evidence/analyze/merged-report.md`）、`.specify/specs/127-deterministic-checklist-gate/test-evidence/analyze.jsonl`（E3 `stage-status` 行）、Wrap-up 记账（Run Determination 记录 `.specify/session/20261216T104351Z-run-determination-speckit-analyze-r20261216t075306z-127a.md`；Exec Quant 记录 `.specify/exec-quant/records/20261216T104353737408Z-a821aa6a.json`；Feedback 条目 `.specify/feedback/20261216T104357Z-speckit-analyze.md`；close-out receipt `.specify/retention/closeout/20261216T104518Z-r20261216T075306Z-127a-127-deterministic-checklist-gate-analyze.md` 见 receipt 本体）。未修改任何 findings / verdict / repair 记录 / repair gates 输入；未提交、未 push、未派发子代理、未加载驱动技能、未写状态脊、未写 `journal.md`。
- **输入异常/质量记录**:
  - 24 份 findings 中 15 份带显式异常行且均为「未发现异常」；9 份未单列异常行（`a1`、`a2`、`r3-a2`、`r4-a1`、`r5-a1`、`r5-a3`、`r6-a1`、`r6-a3`、`r8-a1`），文件内亦未记录异常；7 份 repair 记录中无 `ANOMALY:` 行（`repair-r5` 仅提及「异常」字样，未记录异常）。
  - `r3-a1` 首次派发为伪完成（哨兵被反引号包裹，sentinel=0）→ 以新 label `analyze-r3-a1-r2` 重试后覆写 `r3-a1-findings.md`；本归并采用重试版（19 条：H 1 / M 14 / L 4）。状态脊 U3 摘记写「合计 20 条」，与 findings Summary（Total 19）及机械复算（1+14+4=19）不一致；按 findings 文件取 19 并披露该输入记录差异（不改变经确认 C/H 计数 3 与门读数）。
  - 23 份 verdict 全 `verdict=pass`、`result=confirm`，均含 `evidence_supported` / `evidence_not_supported` 两边界字段（无缺失、无忽略）；`verdict` 文件名前缀 R1 为 `analyze-*`、R2–R7 为 `verify-*`（与状态脊派发一致）。
  - `checklists/requirements.md` 17 项全 `[x]`（0 `[ ]`、0 `[Gap]`）。
- **限制**:
  - 各轮包 read domain 为文件级互斥；cross-domain 事项仅作提及、未作判定依据。
  - M/L 未经独立验证（按 §5.5 免验）；前轮 M/L 无逐条 disposition，终态开放 M/L 以 R8 全量重读为准。
  - R8 无 C/H → 无验证波；R8 覆盖核算为全量机械核算（非抽样）。
  - VERDICT / findings 的原始判定与严重级未被本归并改写；全部逐条明细保留在各 `*-findings.md` 与 `repair-r{1..7}.md`。

---

_归并完成：2026-12-16 · stage-integrator · 输入 counts: findings 24 份 / repair 7 份 / verdict 23 份 / gates 7 份 · 写面 2 文件（merged-report.md + analyze.jsonl）+ Wrap-up 记账_
