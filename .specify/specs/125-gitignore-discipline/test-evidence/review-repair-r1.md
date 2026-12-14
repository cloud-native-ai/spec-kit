# Review Repair Round 1 — 125-gitignore-discipline

- Round: review-repair-r1（stage `review-repair-r1`；run `r20261214T125243Z-125a`）
- Date: 2026-12-15 (UTC)
- Inputs: `.specify/specs/125-gitignore-discipline/review.md`（P0 F1 / P1 F2 / P1 F3 / P2 F4–F6）、`code-review.md`、
  `test-evidence/review-new-failures.txt`、`test-evidence/review-targeted.txt`
- Base at start: `6625187c4e0629a21ba7522f6c69c8b17bc9fbf7`（review close-out）
- Scope: F1（P0）必处置、F2（P1）必处置、F3（P1）同轮处置；F4–F6（P2）deferred（见 § Deferred）

## F1 — P0 122 契约守卫转红（具名 dated allowance）

- File: `tests/contract/test_channel_engineering.py`（`test_instructions_pointer_section_untouched`，C-063）
- Problem: 124 起该守卫 `allowed = {INSTRUCTIONS_TEMPLATE_REL}` 且 `path == INSTRUCTIONS_LIVE_REL` 恒命中
  offender，只允许模板；本线按 FR-005 在 live `.specify/instructions.md` 新增合法顶层章节
  `## Gitignore Discipline (忽略纪律)`（纯加法），`review-new-failures.txt` 唯一基线外新失败名即该用例。
- Fix（124 REC_W1 先例，具名 dated allowance，2026-12-15 / Feature 125）:
  - `allowed` 扩为 `{templates/instructions-template.md, .specify/instructions.md}`（其它路径仍为 offender）。
  - live 仅具名放行 125 新章节：正则截取 `## Gitignore Discipline (忽略纪律)` 至下一 `## ` 前的完整节，
    断言该节恰出现 1 次；将 live HEAD 剥离该节后必须与 122 基线 `1b1174e5f:.specify/instructions.md`
    逐字节相等（既有行不得改写/删除）；该节正文必须与模板同名节同文（FR-005 同名同文）。
  - 该节之外的任何 live 改动、节计数变化、模板/live 节文本漂移仍判红；模板既有 allowance 与下方
    `test_instructions_budget_superagent_section.py` 全套断言不变；模块其它测试未改。
- Readings:
  - Before: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_channel_engineering.py`
    → `7 failed, 8 passed in 46.03s`（6 个基线既有失败 + `test_instructions_pointer_section_untouched`）。
  - After: 同命令 + `--names-out /tmp/repair1-chan-names.txt` → `6 failed, 9 passed in 46.05s`（rc 1）。
    - 失败名 6 条（逐名 ∈ 冻结 281 名基线）：
      `tests/contract/test_channel_engineering.py::test_delivery_form_within_prompt_script_doc`,
      `tests/contract/test_channel_engineering.py::test_grounded_naming`,
      `tests/contract/test_channel_engineering.py::test_no_adaptation_promise`,
      `tests/contract/test_channel_engineering.py::test_no_new_directory`,
      `tests/contract/test_channel_engineering.py::test_one_file_per_entry`,
      `tests/contract/test_channel_engineering.py::test_zero_new_machinery_audit`
    - `LC_ALL=C comm -13 <(LC_ALL=C sort baseline-failed.txt) <(LC_ALL=C sort /tmp/repair1-chan-names.txt)`
      → 空（`comm13_lines=0`；反向 `comm -23` 亦 0）。
    - 通过的 9 条含 `test_instructions_pointer_section_untouched`、`test_mirror_consistency`、
      `test_two_hats_framework_source`、budget 全套断言。

## F2 — P1 FR-006 ③ 与 C-19 / owner 页 §2(c) 措辞互斥

- Files touched:
  - `.specify/specs/125-gitignore-discipline/contracts/owner-page-rules.contract.md`（C-19，line 17）
  - `shared/guidelines/gitignore-discipline.md`（§2 第 2 条，lines 34–39）
  - `.specify/shared/guidelines/gitignore-discipline.md`（镜像，由 `sync-mirrors.py --write` 生成）
- Fix: 两处均把「…或取得显式授权 / 三选一 … (c) 取得第 6 节第 (4) 项的显式授权」对齐到 `requirements.md:208`
  FR-006 的封闭三具名路径且 MUST NOT 存在第四出口——(a) 改选已忽略的受制裁根；(b) 先在正确 owner 落忽略规则；
  (c) 依 FR-015 / 第 6 节的封闭例外规则修订 owner 页增补例外；并写明 `git add -f` 授权
  （封闭例外第 (4) 项）仅属暂存覆盖授权，不是未覆盖路径的创建授权。无未具名创建出口残留；
  既有 `显式授权` 创建措辞在两处归零。语义方向不变（minor）。
- Readings:
  - `python3 scripts/python/sync-mirrors.py --write --only shared/guidelines/gitignore-discipline.md` → rc 0（1 file synced）。
  - `python3 scripts/python/sync-mirrors.py --check` → rc 0；`cmp shared/guidelines/gitignore-discipline.md .specify/shared/guidelines/gitignore-discipline.md` → rc 0（byte-identical，零漂移）。
  - `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py`
    → `26 passed in 6.61s`（rc 0；含 owner 页镜像逐字节与结构断言）。

## F3 — P1 GATE-1 契约守卫清单盲区

- File: `.specify/specs/125-gitignore-discipline/tasks.md`（line 29，GATE-1 仅该行变更）
- Fix: GATE-1 的 `run-tests.sh` 模块清单补入 `tests/contract/test_channel_engineering.py`，并具名注记
  「the module list includes the 122 instructions closure guard `tests/contract/test_channel_engineering.py`,
  added in review-repair-r1」。
- Invariants: 30 任务行（30 `[X]`）不变；24 绿点（green claims）不变；`validate-tasks.py` PASS。
- Readings:
  - `python3 scripts/python/validate-tasks.py .specify/specs/125-gitignore-discipline/tasks.md` →
    `PASS … 0 error(s), 0 warning(s)`（rc 0）；green claims = 24。

## Validators & closure readings

```text
$ python3 scripts/python/validate-requirements.py .specify/specs/125-gitignore-discipline/requirements.md
scanned: 368 lines, 33 definition rows, 2 shared strings
0 error(s), 0 warning(s)   # rc 0

$ python3 scripts/python/validate-tasks.py .specify/specs/125-gitignore-discipline/tasks.md
PASS: .specify/specs/125-gitignore-discipline/tasks.md — 0 error(s), 0 warning(s)   # rc 0

$ for st in requirements plan tasks:
    python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --stage $st \
      --spec-dir .specify/specs/125-gitignore-discipline --repo .
pre-analyze-check: stage=requirements decision=pass errors=0 advisories=4 waived=0   # rc 0
pre-analyze-check: stage=plan         decision=pass errors=0 advisories=4 waived=0   # rc 0
pre-analyze-check: stage=tasks        decision=pass errors=0 advisories=4 waived=0   # rc 0

$ python3 scripts/python/closure-acceptance-check.py \
    --spec-dir .specify/specs/125-gitignore-discipline --repo . --json
verdict=accept; claimed_status=Implemented; final_path={pass:3, blocked:0, deferred:0,
partial:0, fail:0, unknown:0, total:3}; tasks={closed:30, deferred:0, in_progress:0, open:0};
smoke.exit_code=0; reasons=[]   # rc 0

$ python3 scripts/python/sync-mirrors.py --check
rc 0 (all pairs byte-identical; zero drift)
```

## PLAN-EDIT

PLAN-EDIT: `.specify/specs/125-gitignore-discipline/contracts/owner-page-rules.contract.md` — F2 措辞对齐 FR-006 三具名创建路径（去掉未具名「显式授权」创建出口；`git add -f` 仅属暂存覆盖授权）；分类=minor

## Deferred（未在本轮处置）

- F4 (P2): SC-009 字面允许差异集 35 路径 — 需修订 requirements SC-009/plan/C-23 允许集定义或在字面口径下取得豁免；本轮写面不含 requirements.md / plan-owned 语义修订，且禁止改判 SC 状态。
- F5 (P2): FR-014 clarify 措辞滞后（`--no-index`）— 需改 requirements.md FR-014 裁决与 Clarifications 行；Clarifications 为 append-only 且本轮写面不含 requirements.md。
- F6 (P2): review 派发写面枚举与组合规则冲突 — 目标 `skills/external/sdd-loop-driver/references/stage-prompts.md`，不在本轮写面。
- （code-review suggestions 2 条：OSOT 定义点计点、非对象 JSON Lines 边界 — 属源码/需求边界，不在本轮写面，未处置。）

## Status carriers

- `.specify/features.md`、`.specify/features/125-gitignore-discipline.md` 保持 `Implemented`（未改）；
  `verification.md` SC 状态读数未改；requirements FR/SC 语义未改；未写 feature detail `## Latest Review`。
