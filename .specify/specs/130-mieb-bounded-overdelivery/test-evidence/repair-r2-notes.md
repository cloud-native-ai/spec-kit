# repair-r2 notes — 130-mieb-bounded-overdelivery (analyze 回环 2 联合修复)

- line: `130-mieb-bounded-overdelivery` / run `r20261218T024002Z-130a` / stage `repair-r2`
- inputs: `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/analyze/r2-a3-findings.md`；verdict `…/130-mieb-bounded-overdelivery-analyze-r2-a3-r2-a3-F001.verdict.json`（confirm / HIGH）
- scope: 确认 HIGH 共 1 条（`r2-a3-F001`）全部处置；Round 2 其余 MEDIUM/LOW（r2-a3-F002…F008）与回环 1 残留行（a3-F004/005/007/008/010/011）未验证、不阻断，具名延后。
- write face: `contracts/declarations-and-projections.contract.md`、`contracts/scenarios-and-guards.contract.md`、`tasks.md`、`test-evidence/repair-r2-gates.txt`、本文件。未触碰 requirements.md、宪法、instructions、模板、源码、其他 spec、journal.md；未提交 `test-evidence/analyze/`。

## 1. r2-a3-F001 处置（确认 HIGH）

共享对象 = cap 变异演练的期望可观测结局。矛盾：C-17（`declarations-and-projections.contract.md:18`）旧句要求「改一个值（阈值或 cap）即改变判决」，其 Red when 含「变异演练未改变判决」；C-41（`scenarios-and-guards.contract.md:12`）已把 cap 腿钉为「`accepted` → `beyond-step-bound`，判决不变」；C-13（`declarations-and-projections.contract.md:14`）把判决定义为 degree 经 `bounded_max_at` 的函数（cap 不参与）；`tasks.md:391` 复述「判决改变」。

统一口径（以 C-41/C-13 为锚）：
- 阈值变异腿：跨 `bounded_max_at-1` → `bounded_max_at` 边界，判决 `small` → `bounded-max`（改变判决）。
- cap 变异腿：跨已接受 → `beyond-step-bound` 边界，对应候选 disposition `accepted` → `beyond-step-bound`，判决不变。

修改位置：
| 位置 | 修改 |
|------|------|
| `contracts/declarations-and-projections.contract.md:18`（C-17 演练句） | 「在条目临时副本中改一个值（阈值或 cap）即改变判决且引擎源码字节不变」→「在条目临时副本中改一个声明值即改变声明的期望结局且引擎源码字节不变——阈值腿跨过 `bounded_max_at-1` → `bounded_max_at` 边界改变判决（`small` → `bounded-max`），cap 腿跨过已接受 → `beyond-step-bound` 边界改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变（见 C-13、C-41）」 |
| `contracts/declarations-and-projections.contract.md:18`（C-17 Red when） | 「变异演练未改变判决或需要改引擎」→「任一腿变异演练未改变该腿期望结局（阈值腿判决未变或 cap 腿候选 disposition 未变）或需要改引擎」 |
| `contracts/declarations-and-projections.contract.md:31`（C-17 追溯行描述） | 「变异演练」→「变异演练（阈值腿改判决、cap 腿改 disposition 而判决不变）」 |
| `contracts/scenarios-and-guards.contract.md:13`（C-42 守卫 roster，`test_mieb_declarations.py` 主题） | 「变异演练」→「变异演练——阈值腿改变判决、cap 腿改变候选 disposition 而判决不变」 |
| `tasks.md:292`（T009 守卫描述） | `mutation drill helper` → `mutation drill helper (threshold leg changes the verdict; cap leg changes the candidate disposition with the verdict unchanged)` |
| `tasks.md:391`（Phase 9 Independent Test） | 「跑 facts 变异演练确认判决改变且引擎源码字节不变」→「跑 facts 变异演练确认声明的期望结局改变（阈值腿判决改变；cap 腿候选 disposition 改变、判决不变）且引擎源码字节不变」 |
| `tasks.md:394`（T039） | cap 腿 `(disposition change)` → `(disposition change, verdict unchanged)`（阈值腿已标注 `verdict change`） |

未改动（已是目标口径）：C-41（`scenarios-and-guards.contract.md:12`）cap 腿「判决不变」；C-13（`declarations-and-projections.contract.md:14`）判决仅由 degree + `bounded_max_at` 导出；`quickstart.md` S-6 仅演示阈值腿（`small → bounded-max`），无 cap 腿期望句。

一致性复验：
- `grep -rn '改变判决' contracts tasks.md` 仅命中 `declarations-and-projections.contract.md:18`（阈值腿）与 `scenarios-and-guards.contract.md:13`（阈值腿）——均只描述阈值腿；无「cap 腿亦改变判决」残留读法。
- `grep -rn '判决不变' contracts tasks.md` 命中 C-17（`:18`）、C-17 追溯行（`:31`）、C-41（`scenarios-and-guards.contract.md:12`）、C-42（`:13`）、`tasks.md:391`；`verdict unchanged` 命中 `tasks.md:292`、`:394`——两腿口径一致。
- 条款集合与范围未变：35 条款定义（C-40… 等 35 条）、29 FR、11 SC、4 份契约 `**FR 覆盖**` 头与 35 行追溯 FR/SC 标注均未改；无 `**Input**` / Flow Class 行改动。

## 2. PLAN-EDIT 声明（approved_baseline_commit=4adcd6221）

- PLAN-EDIT: .specify/specs/130-mieb-bounded-overdelivery/contracts/declarations-and-projections.contract.md — C-17 变异演练句与 Red-when 改为按 C-41/C-13 区分阈值腿（改判决）与 cap 腿（改候选 disposition、判决不变），并同步 C-17 追溯行描述；分类=minor
- PLAN-EDIT: .specify/specs/130-mieb-bounded-overdelivery/contracts/scenarios-and-guards.contract.md — C-42 守卫 roster 中 `test_mieb_declarations.py` 变异演练主题补两腿期望（阈值腿改判决、cap 腿改 disposition 而判决不变）；分类=minor

（`tasks.md` 不属于 PLAN CONSTRAINT 列名的 plan-owned 集合；其 T009/T039/Phase 9 Independent Test 为任务描述同步，同类一致性修正。）

## 3. 门读数摘要（详见 `repair-r2-gates.txt`）

- validate-requirements：status ok，0 error / 0 warning（461 lines / 40 def rows / 7 shared strings）。
- validate-tasks：PASS，0 error / 0 warning。
- pre-analyze-check：requirements / plan / tasks 三阶段均 decision=pass，errors=0，advisories=426（全为预期 missing-path，同回环 1 基线）。
- decomposition-check --mode tasks：decision=proceed（fr_count 29 / task_count 51）。
- account-clause-coverage：status=ok；claimed clauses 35；FR universe 29 / FR claimed 29 / FR uncovered 0；uncovered beyond baseline 0。
- sync-mirrors --check：rc=0（全部 ok，未产生镜像漂移）。

## 4. 具名延后（deferred，不阻断本轮）

- r2-a3-F002（MEDIUM，12 个任务行 `承载 FR` 与 green-claimed 条款 FR 并集漂移）— deferred（未验证；全局 FR 覆盖仍 29/29）。
- r2-a3-F003（MEDIUM，T001 基线未捕获 `sync-mirrors.py --check`，T016/T044/GATE-2 引用的 T001 baseline 悬空）— deferred。
- r2-a3-F004（MEDIUM，GATE-4 仅检查 final 路径 SC-001…SC-007 的 status 行，未覆盖 SC-008…SC-011）— deferred。
- r2-a3-F005（MEDIUM，C-16 与 C-22 对越域 projection item `state` 的降级理由归属冲突）— deferred。
- r2-a3-F006（LOW，`tasks.md:14` 声称每个相位有 Checkpoint，Phase 1/2/11 无）— deferred。
- r2-a3-F007（LOW，C-21/C-28 未定义非选项位置参数处理）— deferred。
- r2-a3-F008（LOW，Plan-Derived Coverage 行 10 的 owning T001 属多余）— deferred。
- 回环 1 残留：a3-F004（`per_run_cap` 界未在条款单列）、a3-F005（候选 `class` 越域无失败模式）、a3-F007（临时目录纪律/`.gitignore` 前置）、a3-F008（新目录 directory-map 登记）、a3-F010（T008/T016/T044 缺 `blockedBy: T001`）、a3-F011（`explicit_decisions` 成员 schema）— 均维持 deferred。
- `requirements.md:363/377` SC-002 同族措辞（「改动条目中一个值即改变判决」「改动条目一个值并观察判决变化」）未区分阈值/cap 腿 — 不在本轮写面（requirements.md 不可写表面；保持 FR/SC 定义集合与范围不变），deferred；契约层已由 C-17/C-41/C-13 明确两腿期望，建议后续 requirements 修订时对齐阈值腿表述。

## 5. 假设 / 自裁决

- 本轮为纠正而非裁定：C-41（cap 腿判决不变）+ C-13（判决仅 degree/阈值函数）已唯一确定期望，C-17 与 `tasks.md:391` 只是回环 1 部分编辑遗留的兄弟点位（r2-a3-F001 verdict 已确认该读法）。
- 不扩围修改 requirements.md / plan.md / data-model.md / quickstart.md / research.md / feature-ref.md：其余文件无相互矛盾的变异演练期望句；requirements SC-002 同族措辞记为延后并披露。
- 未提交 `test-evidence/analyze/`（保持未跟踪）；未动仓库既有脏文件。
