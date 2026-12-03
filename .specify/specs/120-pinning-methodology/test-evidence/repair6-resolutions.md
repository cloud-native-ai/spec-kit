# Repair 6 — Resolutions and Adjudication Notes (dated 2026-12-03)

**Stage**: repair6（裁定 #2 后的 analyze 修复回环 6；阶段链 analyze → implement）
**Inputs**: `test-evidence/analyze6-report.md`（0C / 2H：E-01 / C-01）；状态脊 `## USER ADJUDICATION #2 — 2026-12-03T11:49Z`；brief `brief-repair6.md`
**性质**: defect corrections consistent with the approved intent; no scope change, no SC/FR weakening, no new mechanism.

## Dated adjudication note — ANOMALY-1 (ii)（旧 repair5 记录不改写）

- 用户裁定（verbatim reading, 2026-12-03T11:49Z）：**short one-line definition glosses at the prohibition loci are ACCEPTED as the contract-line pin form (FR-004)**; they are not violations of FR-007(5)'s pointer rule.
- 因此 repair5 在注册面写的 "pointer-only" 措辞失准：7 个位点中有 5 个位点（EC3 / FR-012 / C-06 / C-18(a) / data-model AP-05）携带的是**短定义复述**（pointer + one-line gloss），其余（US2-AS2 / quickstart S-5）为修复形态。该失准以本 dated 条目更正；**旧 repair5 收据保持原样、永不回溯改写**（append-only correction，non-disposable discipline）。
- 处置：禁令位点的 gloss 一律不删（A-01 / G-01 随裁定关闭）；不新增任何位点改动。

## Dated adjudication note — ANOMALY-2 (ii)

- 用户裁定（2026-12-03T11:49Z）：**SC-004 不字面承载「两处技能面」断言**；`requirements.md` A-08 与 clarify 裁决行（Session 2026-12-02（clarify），FR-015 问题行）改述为——两处技能面入口指针的断言形态 = 在场 + 路径可解析，**可解析性由 SC-007 承载**（指针解析 owner），避免同一事实的第二定义点（XIV）。
- 处置：SC-004 正文（(a)–(e)）不改；requirements A-08 与 clarify 行已改述（同一修复批）；C-02 随裁定关闭。

## Repair6 closure map（对应 analyze6 findings）

| ID | 处置 | 落点 |
|---|---|---|
| E-01 (HIGH) | fixed — 规范正文同批同步进断言面：C-06 / C-18 的追溯行与守卫义务、data-model V-07 / V-12、tasks T010 / T014 均按修复后口径断言/执行（「散文钉」经 FR-007(5) 定义指针形态在场且不重复定义；AP-05 修复方向 = L3 可执行钉 + 至多契约行+指针，Pattern A / D） | `contracts/owner-page.contract.md`（C-06 追溯行 + 守卫义务）；`contracts/guidance-patterns.contract.md`（C-18 追溯行 + 守卫义务）；`data-model.md` V-07 / V-12；`tasks.md` T010 / T014 |
| C-01 (HIGH) | fixed — T008 补生成器腿逆样本（红腿：在 `tmp_path` 源树副本中从 instructions 模板移除 `## Pinning (钉住)` 常驻节后重新生成 → 生成器腿断言红；复原 → 绿），满足 C-38 per-check 判读 | `tasks.md` T008 |
| A-01 (M) | resolved-by-adjudication（ANOMALY-1 (ii)） | 本文件上述 dated 条目 |
| C-02 (M) | resolved-by-adjudication（ANOMALY-2 (ii)） | `requirements.md` A-08 / clarify 行；本文件上述 dated 条目 |
| F-01 (M) | fixed — T014 / T010 随 E-01 同批同步（补 FR-007(5) 指针与 AP-05 修复方向） | `tasks.md` T010 / T014 |
| G-01 (M) | resolved-by-adjudication — repair5 "pointer-only" 记录以本 dated 条目更正（旧记录不改写） | 本文件上述 dated 条目 |
| C-03 (L) | fixed — STR-001 Consumed-by 补 FR-009 | `requirements.md` Shared Strings 表 STR-001 行 |
| F-02 (L) | rejected（C-14 已合名 4 形态单成员；维持 analyze6 处置） | 无改动 |
| F-03 (L) | fixed — V-13 补 non-applicability（C-20 权威四要素） | `data-model.md` V-13 |
| G-02 (L) | fixed — `features.md` 行 120 的 `tests//test-evidence//notes/` 双斜杠改为分隔枚举 | `.specify/features.md` |

## Scope discipline

- 未删除或弱化任何 SC / FR；未新增机制；plan-owned 改动全部为 minor（逐条 PLAN-EDIT 在阶段回传中声明并以 `audit-plan-changes` 复核）。
- 既有脏文件 `.specify/trigger/index.json` 不提交、不还原。
- 无 push。