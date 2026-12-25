# Feature Reference: 140-legacy-cleanup-boundaries（遗留清理边界补齐）

**Feature ID**: 140
**Feature Name**: Legacy Cleanup Boundaries（遗留清理边界补齐）
**Spec**: `.specify/specs/140-legacy-cleanup-boundaries/requirements.md`（FR-001…FR-024 / SC-001…SC-010 / A-01…A-15 / Clarifications Session 2026-12-25）
**Bundle**: `.specify/specs/140-legacy-cleanup-boundaries/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/`（3 文件 36 条款 C-01…C-36）+ `quickstart.md` + `feature-ref.md`
**Date**: 2026-12-25

## 1. 绑定关系（requirements 阶段已裁定；本阶段沿用）

- 独立 Feature 140（`Legacy Cleanup Boundaries（遗留清理边界补齐）`）；Feature 138 是直接前序（其 FR-005 目录限制被本特性显式取代，138 文件只读不回改）；Feature 114/139 与本职责无关。requirements 已登记 140 两载体（Draft，`Total Features` 134）；本 plan 阶段两载体同趟 `Draft → Planned`、`Total Features` 保持 134、`Last Updated` 同趟更新；plan MUST NOT 落 `Implemented`。
- 运行期 owner：`src/specify_cli/__init__.py` 的 `OBSOLETE-ASSET-REGISTRY` 授权区拥有全部 legacy 清单字面量；语义 owner：requirements § 清理边界模型。下游只按路径引用，不复制第二份清单。

## 2. 交付根与镜像影响面（two hats）

**Baseline（plan 开始，2026-12-25 实测）**：`sync-mirrors.py --check` rc 0（6 对镜像 byte-identical + 6 projection ok）；`templates/`、`shared/`、`scripts/`、`skills/`、`agents/` 在镜像对中的对应目录本特性均不修改 → **无镜像双写义务、无 NEW drift 预期**。

| 变更面（共享根路径） | 形态 | 镜像/生成副本 | 核对 |
|---|---|---|---|
| `src/specify_cli/__init__.py` | modify（授权区常量 + 决策函数 + prune helper + cleanup/migrate apply + docstring/注释） | 无（不在任何 MIRROR_PAIR 中） | `sync-mirrors.py --check` 维持 rc 0 |
| `docs/reference/commands/migrate.md` | modify（legacy 清理边界说明、空祖先 prune、`legacy-preserved` notes、138 FR-005 取代指针） | 无（命令参考页非生成副本；命令模板与副本本特性不改） | `regen-command-copies.py --check` 维持 rc 0；`test_migrate_distribution_assembly.py` 既有 faces 断言不破 |

**非交付面（只读/不改）**：templates 目录、shared 规则目录、scripts 目录、skills 目录、agents 目录均不改；`.specify/instructions.md` 不加新常驻节；不新增术语（requirements 模型词汇 + 运行期注册表为 owner）；历史 dated 记录（含 Feature 138 全部文件、`.specify/archive/`、`.specify/history/`、docs 下的历史 lessons 目录）只读。

## 3. FR → 条款映射（24 行；自契约条款尾标机器派生）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-33 | `contracts/legacy-guards-and-sync.contract.md` |
| FR-002 | C-01, C-09, C-12, C-14, C-21, C-24 | `contracts/legacy-candidate-boundaries.contract.md`、`contracts/legacy-disposal-and-prune.contract.md` |
| FR-003 | C-01, C-13, C-15, C-20 | `contracts/legacy-candidate-boundaries.contract.md`、`contracts/legacy-disposal-and-prune.contract.md` |
| FR-004 | C-02, C-03, C-28 | `contracts/legacy-candidate-boundaries.contract.md`、`contracts/legacy-guards-and-sync.contract.md` |
| FR-005 | C-04, C-06, C-13, C-26 | `contracts/legacy-candidate-boundaries.contract.md`、`contracts/legacy-disposal-and-prune.contract.md` |
| FR-006 | C-07, C-13 | `contracts/legacy-candidate-boundaries.contract.md` |
| FR-007 | C-04, C-05, C-07, C-13, C-27 | `contracts/legacy-candidate-boundaries.contract.md`、`contracts/legacy-disposal-and-prune.contract.md` |
| FR-008 | C-02, C-08, C-24, C-26 | `contracts/legacy-candidate-boundaries.contract.md`、`contracts/legacy-disposal-and-prune.contract.md` |
| FR-009 | C-02, C-08, C-24, C-26 | `contracts/legacy-candidate-boundaries.contract.md`、`contracts/legacy-disposal-and-prune.contract.md` |
| FR-010 | C-09, C-10, C-24, C-26 | `contracts/legacy-candidate-boundaries.contract.md`、`contracts/legacy-disposal-and-prune.contract.md` |
| FR-011 | C-09, C-11, C-23 | `contracts/legacy-candidate-boundaries.contract.md`、`contracts/legacy-disposal-and-prune.contract.md` |
| FR-012 | C-14, C-17, C-18, C-19, C-26 | `contracts/legacy-disposal-and-prune.contract.md` |
| FR-013 | C-18, C-19 | `contracts/legacy-disposal-and-prune.contract.md` |
| FR-014 | C-15, C-16, C-19, C-25, C-26 | `contracts/legacy-disposal-and-prune.contract.md` |
| FR-015 | C-14, C-16, C-22, C-24, C-25, C-27 | `contracts/legacy-disposal-and-prune.contract.md` |
| FR-016 | C-14, C-15, C-20, C-23 | `contracts/legacy-disposal-and-prune.contract.md` |
| FR-017 | C-21, C-22, C-33 | `contracts/legacy-disposal-and-prune.contract.md`、`contracts/legacy-guards-and-sync.contract.md` |
| FR-018 | C-01, C-02, C-28, C-29 | `contracts/legacy-candidate-boundaries.contract.md`、`contracts/legacy-guards-and-sync.contract.md` |
| FR-019 | C-31, C-32 | `contracts/legacy-guards-and-sync.contract.md` |
| FR-020 | C-30, C-31 | `contracts/legacy-guards-and-sync.contract.md` |
| FR-021 | C-33 | `contracts/legacy-guards-and-sync.contract.md` |
| FR-022 | C-34 | `contracts/legacy-guards-and-sync.contract.md` |
| FR-023 | C-35 | `contracts/legacy-guards-and-sync.contract.md` |
| FR-024 | C-23, C-33, C-36 | `contracts/legacy-disposal-and-prune.contract.md`、`contracts/legacy-guards-and-sync.contract.md` |

## 4. SC → 证据/守卫映射（10 行）

| SC | 验收场景 | 证据路径 / 守卫 |
|----|----------|-----------------|
| SC-001 | US1 场景 1 | `tests/contract/test_legacy_cleanup_boundaries_contract.py`（目录 symlink/悬空/词法边界/不下降、manifest 优先级、未登记渲染名册、自定义/错误后缀/slug 保留、排序互斥；祖先段 symlink 零候选/零保留/零删除/不入 D；目录 symlink 前缀 manifest 条目零处置（写入型 stale 清理后条目保留）；已存在目录/FIFO 命中项 `wrong-type` 保留且条目不清除）+ 新单源守卫；C-01, C-03, C-04, C-05, C-06, C-07, C-13, C-23, C-26, C-27 |
| SC-002 | US2 场景 1 | `tests/contract/test_legacy_cleanup_boundaries_contract.py`（两族四摘要、跨族不匹配、改内容/形态保留）+ 单源守卫摘要集合；C-02, C-08, C-24, C-26 |
| SC-003 | US2 场景 3 | `tests/contract/test_legacy_cleanup_boundaries_contract.py`（普通文件字节全等/不等/参考无效/目录/skills 非 symlink 保留、七条 symlink 不回归）；C-09, C-10, C-11, C-23, C-24, C-26 |
| SC-004 | US3 场景 1 | `tests/contract/test_legacy_cleanup_boundaries_contract.py`（init/migrate prune 到产品根、共享空祖先按全局去重排序移除、非空/symlink/用户/活动目录/无关空目录/归档目录保留、rmdir 失败仅跳过该目录、D 中其它目录照常、祖先段 symlink 不入 D 不评估、写入型 manifest 清理先于 prune）+ quickstart S-5；C-14, C-17, C-18, C-19, C-23, C-26 |
| SC-005 | US4 场景 1 | `tests/contract/test_legacy_cleanup_boundaries_contract.py`（init/migrate 同源集合相等、多 surface 去重、dry-run 零写入、apply archive-first/recover、幂等（含被保留非法键 refuse 项时重复 apply 维持 `blocked`/exit 3、零变化且 refuse/保留集合稳定）、保留排序）+ `test_legacy_asset_cleanup_contract.py`；C-01, C-14, C-15, C-16, C-17, C-19, C-20, C-25, C-26 |
| SC-006 | US4 场景 4 | `tests/contract/test_legacy_asset_cleanup_contract.py`（重钉后）+ `test_cleanup_obsolete_assets.py`、`test_migrate_engine_contract.py`、`test_migrate_planner.py`、`test_migrate_distribution_assembly.py`、`test_agent_support_set_contract.py`、`test_qoder_family_render_contract.py`（既有断言不改）+ 新增守卫；C-01, C-05, C-09, C-11, C-12, C-14, C-15, C-16, C-20, C-22, C-23, C-24, C-27, C-30, C-31, C-36 |
| SC-007 | US5 场景 1 | `tests/contract/test_legacy_cleanup_single_source_guard_contract.py`（授权区单源/运行期生产面授权区外无第二份（测试 guard pin 与 dated snapshot 除外）/名册 28/摘要 4/kind 7/reason 5/变异转红）+ `git diff 4867a11a5 -- .specify/specs/138-agent-support-rebalance/requirements.md` 为空 + `test-evidence/plan-docs-sync-eval.txt`（docs-sync 评估）；C-01, C-02, C-03, C-21, C-28, C-29, C-32, C-33 |
| SC-008 | US6 场景 1 | requirements 阶段证据：`test-evidence/verbatim-check.txt`（100/202/`94348a69…`）、`requirements-validator.txt`（0/0）、`flow-class-lookup.txt`、`pre-analyze.txt`、`decomposition-plan.txt`、`overlap.txt`、`requirements.jsonl` 与 requirements wrap-up 记录；C-35 |
| SC-009 | US6 场景 2 | requirements 阶段证据：`test-evidence/candidate-binding.txt`（133→134 / Total 匹配）、`requirements-validator.txt`、`dirty-file-baseline.txt`、`gitignore-gate.txt`、`requirements.jsonl` 与 requirements close-out receipt；结构不变量（140 `Draft`、requirements `Status: Draft`、他行不变、历史 diff 0、未 push/切分支/worktree、`PLAN-EDIT: none`）；C-29, C-33, C-34, C-36 |
| SC-010 | US5 场景 2 | `test-evidence/history-verification.txt`（28 名册、9c5b 命名、0d7519521 numstat 5/305、四摘要/来源 commit、旧 symlink 证据、代码锚点）+ `test-evidence/analyze-repair-r1-count-recheck.txt`（0d7519521 移除 75 条 manifest 条目，100 → 25）+ `test-evidence/plan-gates.txt` + `fact-impact-sweep.txt`（零编造、命令可重跑）；C-35 |

## 5. 交付面与 EAS 结构摘要

- **standard-spec-stage（10）**：`plan.md`、`research.md`、`data-model.md`、3 份 `contracts/*.contract.md`、`quickstart.md`、`feature-ref.md`、`tasks.md`（tasks 阶段产出，EAS 标准成员）、`verification.md`（implement 阶段产出，EAS 标准成员）。
- **feature-delivery（3）**：`src/specify_cli/__init__.py`（modify）；`docs/reference/commands/migrate.md`（modify）；`tests/fixtures/ai_tools_support.py`（modify，legacy 夹具扩展）。
- **pinned-test（3）**：`tests/contract/test_legacy_asset_cleanup_contract.py`（modify，闭集 pin + 受取代/新门控断言重钉）；`tests/contract/test_legacy_cleanup_boundaries_contract.py`（create，新谓词矩阵 + prune + migrate 同源/幂等/dry-run）；`tests/contract/test_legacy_cleanup_single_source_guard_contract.py`（create，单源守卫 + 变异演练）。
- **lifecycle-target（2）**：`.specify/features.md`（modify：140 行 Draft→Planned、Last Updated），`.specify/features/140-legacy-cleanup-boundaries.md`（modify：Status Draft→Planned、Status Tracking 追加 plan 行）。
- 完整成员清单（whole-file path）见 `plan.md` § Expected Artifact Set 与 `test-evidence/eas-snapshot-34b3e367.txt`；`test-evidence/` 为日期化阶段证据（不入 EAS 交付成员）。

## 6. 测试面影响（feature-delivery fixture 1 modify + pinned-test 1 modify + pinned-test 2 create；其余命中 coincidental）

> 重钉基线来自 `plan.md` § Fact Impact Sweep 与 `test-evidence/fact-impact-sweep.txt`；每项保留既有行为断言，仅更新闭集 pin 或 138 FR-005 取代所必需的重钉。

- **modify `tests/contract/test_legacy_asset_cleanup_contract.py`**：
  - `LEGACY_KINDS` 4→7（C-01）；`PRESERVE_REASONS` 4→5（C-01）；header docstring 同步；
  - `_removal_fixture` 增补新 kind 正例（至少 `removed-legacy-agent-symlink`、`removed-unregistered-agent-render`、`removed-compat-alias-file`）与 `.copilotignore` 命中例，期望列表同步；
  - `_preserved_fixture` 中 `.claude/project_rules.md` 普通文件 reason `wrong-type` → `digest-mismatch`（C-10）；新增 `unregistered-agent-slug` 保留例；`_preserved_fixture` 在写入 :163 `.opencode/agents/gone.md` 陈旧条目前先创建真实 `.opencode/agents/` 目录，使既有 :347 静默清理断言在 C-27 真实目录前缀语义下继续成立（断言不删/不放宽），并新增前缀非真实目录（缺失/目录 symlink）时 stale 条目保守保留在 manifest 的反例；
  - `test_cleanup_removes_four_legacy_kinds_without_deleting_dirs_or_user_files`：改名/重钉为按 C-17…C-19 断言空祖先与空产品根移除、仅剩用户内容的容器目录保留、项目根与用户内容零触碰（仅此目录保留断言按 138 FR-005 取代关系重钉）；
  - `test_migrate_dry_run_zero_write_and_apply_archive_first_with_notes` 与 `test_migrate_decisions_share_init_source_without_detected_surfaces` 随 fixture 期望同步。
- **modify（feature-delivery fixture）`tests/fixtures/ai_tools_support.py`**：保持 `RETIRED_CLAUDEIGNORE_SHA256`、`RETIRED_CLAUDEIGNORE_CONTENT` 与 `LEGACY_COMPAT_SYMLINKS` 不变；新增 `.copilotignore` 夹具内容/写入 helper、removed 产品 agent 目录布局与名册夹具 helper、普通文件别名 helper。
- **create `tests/contract/test_legacy_cleanup_boundaries_contract.py`**：至少包含并由 quickstart 选择器钉住的节点：`test_agent_dir_symlink_lexical_and_no_descent`、`test_manifest_priority_and_hash_gate`、`test_unregistered_agent_render_roster_and_patterns`、`test_ignore_digest_families`、`test_plain_file_instruction_alias_byte_gate`、`test_skills_alias_non_symlink_preserved`、`test_empty_ancestor_prune_to_product_root`、`test_product_root_prune_boundaries_and_failure_stop`、`test_preserved_reasons_and_reporting`、`test_init_migrate_same_source_and_surface_union`、`test_migrate_dry_run_zero_write_and_apply_prunes`、`test_init_and_migrate_idempotence`；覆盖 FR-004…FR-016 新谓词矩阵、init summary 线程化路径、同源去重、dry-run 零写入、apply archive-first/recover、幂等、manifest 清理边界、manifest 优先级双键夹具（同一直接子项同时有合法键与非法键：合法命中优先）、用户内容零触碰；`test_init_and_migrate_idempotence` 同时覆盖含被保留非法 manifest 键 refuse 项时重复 apply 维持 `blocked`/exit 3 且零变化、refuse/保留集合稳定（C-25/C-27）。
- **create `tests/contract/test_legacy_cleanup_single_source_guard_contract.py`**：读取 `OBSOLETE-ASSET-REGISTRY` 授权区断言 kind 7 / reason 5 / 名册 28 / 布局 3 / 摘要 2×2 / 产品根 3；断言运行期生产面授权区外无第二份名册/摘要/模式/闭集清单（声明的测试 guard pin 与规格 dated snapshot 除外）；变异演练（临时副本生产源码注入重复名册/摘要清单或删 slug 转红，复原转绿）。
- **coincidental（不改断言）**：`tests/contract/test_cleanup_obsolete_assets.py`、`tests/contract/test_migrate_engine_contract.py`、`tests/unit/test_migrate_planner.py`、`tests/contract/test_migrate_distribution_assembly.py`、`tests/contract/test_agent_support_set_contract.py`、`tests/contract/test_qoder_family_render_contract.py`、`tests/contract/test_coaching_wiring_contract.py`、`tests/integration/test_migrate_us3_crossversion.py` 等全部 F-2/F-4/F-5/F-6/F-8/F-9/F-10 coincidental 命中；完整路径与理由以 `plan.md` § Fact Impact Sweep 为准。

## 7. Overlap 裁决

**机器读数**：`overlap-check.py --spec-dir .specify/specs/140-legacy-cleanup-boundaries --repo . --json-out .../test-evidence/overlap-plan.json` → `decision=overlap`、`checked=122`、`current_paths=2`（`docs/reference/commands/migrate.md`、`src/specify_cli/__init__.py`）、`overlaps=28`（same-path 21 / nested-path 7）；全部逐条裁决如下，无未裁决行。

| Current path | Other spec | Relation | Other path | 裁决与理由 |
|---|---|---|---|---|
| `docs/reference/commands/migrate.md` | 056-probe-handler-system | nested-path | `docs/reference` | 允许 — 目录级历史声明（docs/reference 下文件）；140 只编辑 commands/migrate.md 一个文件，不改其它文档 |
| `docs/reference/commands/migrate.md` | 085-sdd-temporary-goal-team | nested-path | `docs/reference` | 允许 — 目录级历史声明（docs/reference 下文件）；140 只编辑 commands/migrate.md 一个文件，不改其它文档 |
| `docs/reference/commands/migrate.md` | 089-script-interface-contract | nested-path | `docs/reference` | 允许 — 目录级历史声明（docs/reference 下文件）；140 只编辑 commands/migrate.md 一个文件，不改其它文档 |
| `docs/reference/commands/migrate.md` | 097-speckit-migrate-command | same-path | `docs/reference/commands/migrate.md` | 允许 — 同一命令参考页的前序 owner（097/105/127）；140 仅追加 legacy 清理候选、空祖先 prune 与 legacy-preserved notes 说明，既有 required faces 断言保持 |
| `docs/reference/commands/migrate.md` | 105-runtime-store-layout | same-path | `docs/reference/commands/migrate.md` | 允许 — 同一命令参考页的前序 owner（097/105/127）；140 仅追加 legacy 清理候选、空祖先 prune 与 legacy-preserved notes 说明，既有 required faces 断言保持 |
| `docs/reference/commands/migrate.md` | 127-deterministic-checklist-gate | same-path | `docs/reference/commands/migrate.md` | 允许 — 同一命令参考页的前序 owner（097/105/127）；140 仅追加 legacy 清理候选、空祖先 prune 与 legacy-preserved notes 说明，既有 required faces 断言保持 |
| `src/specify_cli/__init__.py` | 006-add-qoder-support | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 009-claude-code-support | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 018-cli-priority-support | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 023-agent-framework-redesign | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 025-agent-skill-enablement | nested-path | `src/specify_cli` | 允许 — 目录级历史声明（该特性触碰 src/specify_cli 内文件）；140 只编辑 __init__.py 的 140 范围，无跨文件冲突 |
| `src/specify_cli/__init__.py` | 027-feedback-mechanism | nested-path | `src/specify_cli` | 允许 — 目录级历史声明（该特性触碰 src/specify_cli 内文件）；140 只编辑 __init__.py 的 140 范围，无跨文件冲突 |
| `src/specify_cli/__init__.py` | 028-sdd-workflow-refactor | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 033-docs-command | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 040-agent-metadata-portability | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 043-init-commit-stamp | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 048-derive-command | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 049-docs-reconcile | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 061-subagent-cli-config | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 067-loop-efficiency-hardening | nested-path | `src/specify_cli` | 允许 — 目录级历史声明（该特性触碰 src/specify_cli 内文件）；140 只编辑 __init__.py 的 140 范围，无跨文件冲突 |
| `src/specify_cli/__init__.py` | 078-coaching-skills | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 080-humanize-run-output | nested-path | `src/specify_cli` | 允许 — 目录级历史声明（该特性触碰 src/specify_cli 内文件）；140 只编辑 __init__.py 的 140 范围，无跨文件冲突 |
| `src/specify_cli/__init__.py` | 081-acceptance-hardening | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 097-speckit-migrate-command | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 105-runtime-store-layout | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 113-surface-interface-classification | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 127-deterministic-checklist-gate | same-path | `src/specify_cli/__init__.py` | 允许 — 单模块 CLI 的顺序扩展：140 仅改 140 拥有的 legacy 清理常量/函数与 prune helper，不改该特性行为；其产物已在 base 落地 |
| `src/specify_cli/__init__.py` | 138-agent-support-rebalance | same-path | `src/specify_cli/__init__.py` | 允许 — 直接前序：140 在 base 上扩展 138 已落地的 legacy 决策函数并取代其 FR-005 目录限制；138 文件只读不改；既有语义保留 |

**交集面结论**：除 `src/specify_cli/__init__.py` 与 `docs/reference/commands/migrate.md` 两处共享根交付路径外，本特性不声明其它共享根路径；28 条重叠全部为同文件/目录级历史共享，属顺序扩展且与 138 的边界已显式声明（继承+取代 FR-005 目录限制），无静默冲突。

## 8. Scope Closure

- **允许差异集（机械定义）**：本 spec 设计 bundle + 阶段证据（`.specify/specs/140-legacy-cleanup-boundaries/**`）、两生命周期载体（`.specify/features.md` 的 140 行/表头 Last Updated/Total Features、`.specify/features/140-legacy-cleanup-boundaries.md`）、本运行新增且路径或内容携带 run_id `r20261225T072425Z-140a` 的 wrap-up 记录文件（仅新增文件；对上述四目录内相对基线的新增路径按该 run_id 过滤机械派生并在 T045 证据记录枚举，基线已存在的 `.specify/session/`、`.specify/exec-quant/records/`、`.specify/feedback/`、`.specify/retention/closeout/` 条目归补集 MUST 逐字节不变）；实现阶段再加 `src/specify_cli/__init__.py`、`docs/reference/commands/migrate.md` 与 §6 四个测试文件。
- **补集断言**：上述之外的文件相对 base `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c` 逐字节一致（含基线已存在的 `.specify/session/`、`.specify/exec-quant/records/`、`.specify/feedback/`、`.specify/retention/closeout/` 条目）；历史 dated 记录与非 140 特性行零修改；Feature 138 requirements 相对 base diff 为空。
- **结构不变量**：`.specify/features.md` 数据行 = 134 = `**Total Features**: 134`；140 两载体同为 Planned；requirements validator 0 error / 0 warning；`**Input**` 逐字（100 chars / 202 UTF-8 bytes / SHA-256 `94348a6962325f37e7feb7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf`）。
- **封闭取值域**：7 kind / 5 reason / 28 roster / 2×2 digests / 3 layouts / 3 product roots；全部 owner 在 `OBSOLETE-ASSET-REGISTRY` 授权区，测试以字面量钉住（测试 literal pin 与 dated snapshot 为合法重复）。
