# repair-r3 notes — 130-mieb-bounded-overdelivery (analyze 回环 3 定点修复)

- line: `130-mieb-bounded-overdelivery` / run `r20261218T024002Z-130a` / stage `repair-r3`
- inputs: `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/analyze/r3-a1-findings.md`（Round 3）；verdict `…/130-mieb-bounded-overdelivery-analyze-r3-a1-r3-a1-F001.verdict.json`（confirm / HIGH）
- scope: 确认 HIGH 共 1 条（`r3-a1-F001`）处置；Round 3 其余 carried deferred 行（r2-a3-F002…F008、a3-F004/005/007/008/010/011、r2-a1-*、r2-a2-*）未验证、不阻断，维持 deferred。
- write face: `requirements.md`（SC-002 与 SC-002 Source）、`test-evidence/repair-r3-gates.txt`、本文件。未触碰 plan.md / data-model.md / contracts/ / quickstart.md / research.md / feature-ref.md / 宪法 / instructions / 模板 / 源码 / 其他 spec 目录 / journal.md；未改 `**Input**` / confirmed selection / Flow Class 行；未提交 `test-evidence/analyze/`。

## 1. r3-a1-F001 处置（确认 HIGH）

共享对象 = 单值 facts 条目变异演练的期望可观测结局。矛盾：`requirements.md:363`（SC-002, Path: final）旧句无条件写「改动条目中一个值即改变判决」；`:377`（SC-002 Source）旧句写「改动条目一个值并观察判决变化的变异演练」——均无「阈值」限定词。而 repair-r2 已把契约侧钉为两腿（C-17 `contracts/declarations-and-projections.contract.md:18`、C-41 `contracts/scenarios-and-guards.contract.md:12`，以 C-13 `:14` 为锚）：阈值腿跨 `bounded_max_at-1` → `bounded_max_at` 边界改变判决（`small` → `bounded-max`）；cap 腿跨已接受 → `beyond-step-bound` 边界改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变。按 SC-002 字面，改 cap 值也须改变判决，与 C-13/C-41 互斥。

修改位置：
| 位置 | 修改 |
|------|------|
| `requirements.md:363`（SC-002） | 「改动条目中一个值即改变判决且无需改引擎源码（变异演练；…）」→「改动条目声明值即改变声明的期望结局且无需改引擎源码——阈值腿跨过 `bounded_max_at-1` → `bounded_max_at` 边界改变判决（`small` → `bounded-max`），cap 腿跨过已接受 → `beyond-step-bound` 边界改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变（变异演练；…）」 |
| `requirements.md:377`（SC-002 Source） | 「改动条目一个值并观察判决变化的变异演练（命令行与输出捕获）。」→「改动条目声明值并观察声明的期望结局改变的变异演练——阈值腿改变判决（`small` → `bounded-max`），cap 腿改变对应候选 disposition（`accepted` → `beyond-step-bound`）而判决不变（命令行与输出捕获）。」 |

未改动（已是目标口径 / 不构成矛盾）：
- `plan.md:121`（T-001 discriminating_evidence）已限定为「一处判定值（如阈值）…观察判决随之改变」，未宣称 cap 改动改判决。
- `plan.md:498`（SC-002 Acceptance Coverage）与 `feature-ref.md:81`（SC-002 行）只写「变异演练捕获」，未复述判决改变措辞，无需改。
- `data-model.md:143`（I-10）「改变候选、或增删/重复一个同 key 的 user item 绝不改变判决或 degree」与 C-13 一致，非本轮同族句。
- `requirements.md` 其余 `grep -n '改变判决\|判决变化\|观察判决\|一个值\|改一个'` 命中：仅 `:251`（FR-005「改一个指令元素」，非判决语义）、`:363`、`:377`；`:193/:199/:283/:285/:333` 的「变异演练」均指种子红/守卫非空真，非 facts 单值演练判决期望。逐处核对无其它矛盾。

一致性复验：
- `grep -n '改动条目中一个值\|改动条目一个值' requirements.md` → 无命中（rc=1；旧无条件措辞已清除）。
- `grep -n '改变判决\|判决不变\|观察判决' requirements.md` → 仅 `:363`、`:377`，均为两腿口径（阈值腿改判决 + cap 腿改 disposition 而判决不变）；与 C-17/C-41/C-42/C-13、tasks T009/T039/Phase 9 IT 逐字一致。
- 需求结构未变：29 FR（FR-001…FR-029）、11 SC（SC-001…SC-011）定义集合不变；仅 SC-002 判据句与 SC-002 Source 措辞对齐，无范围增删。

## 2. FR/SC 定义集合与语义差异摘要（供驱动登记 E4 rebaseline）

- 定义集合：FR 29/29 不变；SC 11/11 不变（SC-001…SC-010 契约并集 + SC-011 requirements-only，同前）；无 id 增删改名，无 `**Path**` 变化（SC-002 仍 `final`）。
- 语义差异：SC-002 变异演练判据由「改任一个值即改变判决」收窄为「改声明值即改变声明的期望结局」，并显式分腿——阈值腿改变判决（`small` → `bounded-max`）、cap 腿改变候选 disposition（`accepted` → `beyond-step-bound`）而判决不变；SC-002 Source 同步。范围不变，仅消除与 C-13/C-17/C-41 的矛盾。
- 未改 `**Input**` / confirmed selection / Flow Class 行；未触碰任何 plan-owned 文件 → 无 PLAN-EDIT 声明（plan-owned 集合：plan.md / data-model.md / contracts/ / quickstart.md / research.md / feature-ref.md 均未改）。

## 3. 门读数摘要（详见 `repair-r3-gates.txt`）

- validate-requirements：status ok，0 error / 0 warning（461 lines / 40 def rows / 7 shared strings）。
- validate-tasks：PASS，0 error / 0 warning。
- pre-analyze-check：requirements / plan / tasks 三阶段均 decision=pass，errors=0，advisories=426，waived=0（fr 29 / sc 11 / tasks 51 / clauses 35 / files 13）。
- decomposition-check --mode plan：decision=proceed（fr_count 29）；--mode tasks：decision=proceed（fr_count 29 / task_count 51）。
- validate-checklist（requirements-quality-2026-12-18.md --json）：status ok，errors 0 / warnings 0，items 40 / traceable 40（ratio 1.0）。
- validate-decision-tensions --spec：status ok，0 error / 0 warning（3 records）。
- account-clause-coverage：status ok；claimed clauses 35；FR universe 29 / FR claimed 29 / FR uncovered 0；uncovered beyond baseline 0（1 warning 为既有 `[clause-unparsable]`，非本特性）。
- sync-mirrors --check：rc=0（全部 ok，无镜像漂移）。
- 门全绿，无 ANOMALY。

## 4. 具名延后（deferred，不阻断本轮）

- Round 3 carried deferred 行（Round 3 报告列出、本轮未验证未改动）：r2-a3-F002…F008、a3-F004/005/007/008/010/011、r2-a1-F001…F018、r2-a2-F001…F004 —— 均维持 deferred；Round 3 新发现仅 `r3-a1-F001` 一条，已本轮回环修复。

## 5. 假设 / 自裁决

- 本轮为纠正而非裁定：C-13/C-17/C-41 已唯一确定两腿期望，SC-002 与 SC-002 Source 为 repair-r2 明确披露的未同步残留（`repair-r2-notes.md:60`），本轮仅按同一读法对齐措辞。
- 取「改动条目声明值即改变声明的期望结局」总起 + 两腿展开口径，与 C-17 逐字同构，避免「改任何值都改变判决」的残余读法。
- 未触碰 plan-owned 文件：`plan.md` / `feature-ref.md` 的 SC-002 行不含互斥措辞，无需为一致改动。
- 未提交 `test-evidence/analyze/`（保持未跟踪）；未动仓库既有脏文件；未 push、未切分支、未写状态脊、未写 journal.md。
