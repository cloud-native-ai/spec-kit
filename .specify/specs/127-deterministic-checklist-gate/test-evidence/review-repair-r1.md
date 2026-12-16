# review 修复记录 — review-repair-r1（round 1: P0 F4 + P1 F1/F3；P2 F2 记账）

- **Line**: `127-deterministic-checklist-gate`
- **Stage**: review repair round 1（review-repair-r1）
- **Worktree**: `.specify/.tmp/sdd-loop/worktrees/127-deterministic-checklist-gate`
- **Branch**: `127-deterministic-checklist-gate`（未切分支；不 push）
- **Date**: 2026-12-16
- **Input**: `.specify/specs/127-deterministic-checklist-gate/review.md`（round 1，verdict `blocked` / `blocking-unresolved`；F1 过程 P1 / F2 过程 P2 / F3 制品 P1 / F4 实现 P0）；`code-review.md`（blocking 1 位于 `tests/contract/test_stage_class_wiring.py:176`）
- **Findings closed**: 3/3（F4 P0、F1 P1、F3 P1）；F2（P2）不触碰制品，交由 round 2 驱动锚点消解（见下）
- **Concurrency reading**: `requested=24` / `effective=1` / `effective_reason=single-unit`
- **Deterministic gates**: 全通过，读数见 `test-evidence/review-repair-r1-gates.txt`（validate-requirements 0/0；validate-tasks 0/0；pre-analyze-check --stage tasks pass（errors 0, advisories 7）；decomposition-check proceed（fr 28 / task 48 ≤ 120/160）；validate-decision-tensions 0/0；account-clause-coverage claimed clauses 42 / FR 28/28）

## F4（P0）— 字节钉同趟重测（`tests/contract/test_stage_class_wiring.py`）

- **根因**：`--feature <FEATURE>` 编译扇出（27 个命令模板，含 7 个 stage 模板与 `docs.md`）改写了服务端字节，两个字节钉守卫未同趟重测 → 9 条冻结 285 名基线外失败名。
- **修复**：按该文件既有 re-measure 先例，使用模块自身 `strip_wiring` + `_sha256_text` 重测，**保持 strip/sha 断言强度不变**（`test_stripping_the_card_restores_the_baseline_bytes` 仍断言 strip 后字节等于钉值；`UNCHANGED_SHA256` 仍断言 `docs`/`humanize` 全文字节；`test_clarify_is_inside_and_the_other_entry_points_are_untouched` 不变），并追加 2026-12-16 / Feature 127 `--feature` fan-out 重测注释（沿用 `#:` 既有格式）。
- **`BASELINE_SHA256` 更新（7 行，old → new）**：
  - `requirements`: `2cb26c3e714f56b7e6af40beab720d12d47736cc5ed78b25da6e66a2648f2f75` → `290a8f6131cca61a6f98597a12be77be8c97a09c6f6e5de2c0e57ee84b3fa855`
  - `clarify`: `8e60025769ddbdc317455b4b9f6157065906353f3e4432fce86b310412ca8bcd` → `392e16db981c6a4feafc45e9ba188ead1b28006cdb1430ae9632f05242d3b3d3`
  - `plan`: `0b31723f58f509c51d0b7de72e2fc8442b62d90ec72d40cdcd6f0ba900ccfb17` → `744560506c3e58862833b67fd15bb73031ae6ac29c34d595671475b4c2848549`
  - `tasks`: `f5c50f47ba755ef23e9d61f315806722221536ff93d1a91ffc437fc27ec0dc30` → `402d9331996e4b62886e9e97dc62cfa7bbc5d0e91e266e884bd69cbae1f292b0`
  - `checklist`: `f26a112cfa6a322060d9f6fcc0f09c40ba7258c6a9138f1023bd29a4fcfe0ce8` → `6d9b9f5fe508793eaac5e112093e45c2c77ba430f193fc16be3e3ea1c9f5ea95`
  - `analyze`: `be7cc9a7dcf1dea439f39f7a050b0d4d2e4971c03e691acfb94facf57b89f826` → `4f8fe2ee72018b77d63be25412d23df23a7a6a3af28a6d3d726ea6c8546d22a3`
  - `implement`: `a25cce08287574a898ee13a8d8012974114f7b06f70afc906edf07d57f280131` → `31d3f77de2edb667427e1a206c16ac412885259e630b1e241ea9e37aeefa96c9`
- **`UNCHANGED_SHA256` 更新（docs 行）**：
  - `docs`: `35d5c61db794435cb8864f533b5ad5ea64d8b90bffc3b61061bc7af15143cf38` → `1a7ff9bd338a5d37ae2f227518f229b7c99d035faf1b5ec541e3445b3fea3d57`
  - `humanize`: `0b15f4364eb1319f7daf48a3a2bd86a95e12f8c3b940475537a1f2cbb9d76cc1`（未变，实测相等；`humanize.md` 不在编译命令模板之列）
- **`test_humanize_command_surface.py`**：经复核无独立字节钉值；其 `test_wc13_stage_class_pin_remeasured` 仅复断言 `test_stage_class_wiring.py` 的 `UNCHANGED_SHA256["humanize"]` 与 `BASELINE_SHA256` 7 行并校验 pin 注释行（`"humanize re-measured 2026-10-31 (079"` 保留未动），随 F4 重测转绿。
- **聚焦复跑**：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_stage_class_wiring.py tests/contract/test_humanize_command_surface.py` → 169 passed / 3 failed；3 条失败名（`test_c06_registry_rows_resolve`、`test_wc10_feature_062_status_held`、`test_wc11_feature_row_name_description`）均在冻结基线 `baseline-failed.txt` 内（既有）；原 9 条失败名全部消失。

## F1（P1）— GATE-1 / related-suite 清单与 Fact Impact Sweep affected 记账

- **`tasks.md`**：
  - § Completion Gate **GATE-1** 命令模块清单由 10 模块扩为 12 模块（追加 `tests/contract/test_stage_class_wiring.py`、`tests/contract/test_humanize_command_surface.py`）。
  - **T041** 命令描述同步为「三个新模块 + 七个复钉模块 + 两个字节钉守卫模块（12 模块）」并点名两个模块。
  - **T038** 描述补入同趟重测两个字节钉守卫模块（断言强度不变）；**DoD-4** 同步。
  - **Fact Impact Sweep affected 记账**：Basis / Plan-Derived Coverage Sources 计数由 `7 test files / 7 fact entries` 改为 `9 test files / 9 fact entries`；Plan-Derived Coverage 表新增两行 affected-pinned-test（`tests/contract/test_stage_class_wiring.py`、`tests/contract/test_humanize_command_surface.py`，Action `execute re-pin`，Owning tasks `T038, T041`），原 #48–#50 顺延为 #50–#52；表下 Fact Impact Sweep 摘要补齐 F7 两个字节钉模块与 F12 归属说明（经 F10 计入同一文件）。
  - **不变量**：48 任务编号（T001–T048）不变；42 条款 `[green:]` 认领不变（42/42）；`validate-tasks.py` 0/0；`decomposition-check` proceed（fr 28 / task 48 ≤ 120/160）。
- **`plan.md`**（plan-owned，minor 一致性补齐）：Fact Impact Sweep **F7** pattern/command 扩展纳入字节钉守卫 token（`BASELINE_SHA256|UNCHANGED_SHA256`），补记两个 affected 命中，Reading 计数/枚举由 `7 test files / 7 fact entries` 改为 `9 test files / 9 fact entries`；未改已批准 FR/SC 范围、架构方向与契约语义。

PLAN-EDIT: .specify/specs/127-deterministic-checklist-gate/plan.md — Fact Impact Sweep F7 pattern 增加 BASELINE_SHA256|UNCHANGED_SHA256 字节钉命中面、补记两个 affected 模块并把 Reading 更新为 9 test files / 9 fact entries（review-repair-r1）；分类=minor

## F3（P1）— verification.md SC-007 证据面改写 + wider related suite 证据

- **wider related suite（12 模块 = 原 10 + `tests/contract/test_stage_class_wiring.py` + `tests/contract/test_humanize_command_surface.py`）**，经唯一入口、定向（未跑全量）：
  - Command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py tests/contract/test_compile_propagation_order.py tests/contract/test_feedback_step_reference_form.py tests/contract/test_docs_step_injection.py tests/contract/test_review_p1_recheck_waiver.py tests/contract/test_expression_compatibility.py tests/integration/test_store_layout_migration_us1_us2.py tests/integration/test_store_layout_migration_us3_us6.py tests/contract/test_stage_class_wiring.py tests/contract/test_humanize_command_surface.py --names-out .specify/.tmp/127-review-repair-r1-names.txt`
  - Reading: `rc=1`；**584 passed / 10 failed**（10 failed 全部 ∈ 冻结 `baseline-failed.txt` 的 285 名；7 条 `test_expression_compatibility.py` + 3 条 `test_humanize_command_surface.py` 既有基线失败）；`LC_ALL=C comm -13 <(sort baseline-failed.txt) <(sort names-out)` = **空**（`new_failures_count=0`）。
  - 完整捕获与 comm 读数：`test-evidence/review-repair-r1-guard-run.txt`。
- **`verification.md`**：
  - `SC-007_status=pass`（基线相对判定：零新失败名）；`SC-007_value` 改写为 12 模块 wider related suite 读数（584 passed / 10 failed 全在基线内、`comm -13` 空）+ 字节钉同趟重测（7 条 `BASELINE_SHA256` + `docs` `UNCHANGED_SHA256`；断言强度不变）；`SC-007_evidence` 补入 `test-evidence/review-repair-r1-guard-run.txt`。
  - § Completion Gate readings 保留既有 GATE-1 记录行不删，追加 review-repair-r1 读数块（GATE-1 模块清单更新为 12 模块 + 读数 + `comm -13` 空）。

## F2（P2）— 制品零触碰；round 2 驱动锚点

- 本轮不改制品。下次 review（round 2）由驱动将 `targeted-set-v1` 的 `stage_base` 锚定为 `REVIEW_BASE`（`a5627d6b7`），使选择锚定评审 delta（而非 `REVIEW_HEAD` 之后的记录提交）。

## 状态与提交

- 两载体状态保持 `Implemented`（未翻转）；`requirements.md` 零改动（`**Input**` 五段零 diff）；`journal.md` 未写；未 push。
- 提交：`docs(127-deterministic-checklist-gate): review-repair-r1 — re-measure stage-class/docs byte pins + widen related-suite evidence (F4/F1/F3)`（仅本特性产物，显式路径）。
