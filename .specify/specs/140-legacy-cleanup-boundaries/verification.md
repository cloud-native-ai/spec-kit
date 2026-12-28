# Verification — 140-legacy-cleanup-boundaries

**Feature**: 140-legacy-cleanup-boundaries
**Stage**: implement (T052 verification record; T054 GATE-1…GATE-6 readings appended; T056 GATE-7 readings and post-close-out containment reading appended)
**Run ID**: `r20261225T072425Z-140a`
**Date**: 2026-12-25
**Baseline**: base `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`; plan commit `2b81f3339`; approved baseline commit `945dc8421`
**Verification vocabulary owner**: `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary

# -- Baseline (recorded once, BEFORE any /speckit.implement work changes the tree) --

baseline_commit=7db93c5ac47363cfe678ca68d304f549d6929c8c
baseline_date=2026-12-25
baseline_branch=140-legacy-cleanup-boundaries
baseline_tree_clean=clean

# -- Evidence records (bind every `pass` claim to archived evidence) --

sample_id=SC-001
evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/us1-guard-check.txt
evidence_sha256=451a6e3a64ada3028dd717016ba5c546a2c49855bbc24699580d13da1d2c7280
verdict=pass

sample_id=SC-002
evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/us5-guard-check.txt
evidence_sha256=06590e14f8240e90e32d1814fb0541268bd29a2fd90e57855ef9e78f7919de16
verdict=pass

sample_id=SC-003
evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/us2-guard-check.txt
evidence_sha256=4c9828edbe71459ddfb691526adf0003567016e169b937d4afe10c529453922d
verdict=pass

sample_id=SC-004
evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/us3-guard-check.txt
evidence_sha256=091e3c03df8fea87d139889bd4b80de90f96369b64035cb7ead43f22a77eda1c
verdict=pass

sample_id=SC-005
evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/us4-guard-check.txt
evidence_sha256=cd28127ed4988a9c1582c52e2c2b3de20209357e122f59961564fe3a5e581d64
verdict=pass

sample_id=SC-006
evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/test-obligation-check.txt
evidence_sha256=67993a633d42e52e659271a477eae02a1817fad49b4e500e73bbbb26d33e7572
verdict=pass

sample_id=SC-007
evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/supersession-check.txt
evidence_sha256=ce051ad06dcdc808fb8f2f07aad9505354d9d4d5a0f2707270197db38e3458eb
verdict=pass

sample_id=SC-008
evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/verbatim-check.txt
evidence_sha256=801c50d6f0d297aa5086cb12232278b5d6fc9463c1dcfc728f00107b42979529
verdict=pass

sample_id=SC-009
evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/closure-verdict.json
evidence_sha256=97c674600e75ea6db670f09dc7648c39231b03c0c42687c5d6633528f491b968
verdict=pass

sample_id=SC-010
evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/history-verification.txt
evidence_sha256=081db4d9c1866f12ec65ce0f8559fc941b823858409084719db7b0d12a0b307e
verdict=pass

# -- Declared-branch traceability reading --

declared_branch_counts=declared=0 traced=0 untraceable=0
declared_branch_untraceable=none
declared_branch_inventory=none

## Success Criteria

### SC-001 — removed-product agent 残留可判定

**Path**: final
SC-001_status=pass
SC-001_value=新谓词矩阵与优先级可判定：12 节点行为守卫 `tests/contract/test_legacy_cleanup_boundaries_contract.py` 全绿（smoke run `12 passed`, exit 0）；US1 三节点 3/3 pass（目录 symlink 词法/不下降、manifest 优先级与哈希门、未登记名册渲染模式）；pkg4 T030 探针 pass（dir symlink first/no descent、manifest priority + illegal-key protection、dual-key valid manifest wins、ancestor-safety predicate、candidates=5 / preserved=7、互斥唯一排序）；quickstart S-2 3 passed；漏判正例 0、误分类 0、用户文件/目录删除 0；目标 `.specify/agents` 字节不变；记录按 `(path, kind)` / `(path, reason)` 升序
SC-001_note=final path: `tests/contract/test_legacy_cleanup_boundaries_contract.py`; `test-evidence/us1-guard-check.txt`; `test-evidence/us4-guard-check.txt`; `test-evidence/smoke-run.txt`; `notes/quickstart-run.md` § S-2

### SC-002 — ignore 文件摘要门控可判定

**Path**: final
SC-002_status=pass
SC-002_value=`.claudeignore` 历史两摘要（`a2320c30…`、`b3f7e23d…`）与 `.copilotignore` 历史两摘要（`c6e084bf…`、`d8649c3f…`）的普通文件夹具判为 `removed-ignore-file`；内容不符/跨族匹配为 `digest-mismatch`；symlink/目录形态为 `wrong-type`；四摘要字面量全部钉在 `OBSOLETE-ASSET-REGISTRY` 且来源 commit 记录在 `test-evidence/history-verification.txt`；单源守卫 3/3 pass（含临时副本变异演练 red→green）；运行期其它模块第二份摘要清单数 0；quickstart S-3 1 passed；T046 三守卫文件 26 passed
SC-002_note=final path: `tests/contract/test_legacy_cleanup_boundaries_contract.py::test_ignore_digest_families`; `tests/contract/test_legacy_cleanup_single_source_guard_contract.py`; `test-evidence/us5-guard-check.txt` (green; dated pre-fix red `test-evidence/single-source-guard-check.txt`); `test-evidence/mutation-drill.txt`; `test-evidence/us5-guard-check.txt`; `test-evidence/history-verification.txt`; `notes/quickstart-run.md` § S-3

### SC-003 — 普通文件指令别名与 skills 别名边界可判定

**Path**: final
SC-003_status=pass
SC-003_value=四条指令别名普通文件字节等于 `<project>/.specify/instructions.md` 判为 `removed-compat-alias-file`；字节不一致或参考文件缺失/symlink/目录/不可读或别名读取失败判为 `digest-mismatch`；目录形态判为 `wrong-type`；既有七条 symlink 精确目标门控行为零回归；三组 skills 别名非 symlink 形态保留且内容哈希不变（`wrong-type`，零下降）；quickstart S-4 2 passed；US2 三节点 3/3 pass；T046 26 passed
SC-003_note=final path: `tests/contract/test_legacy_cleanup_boundaries_contract.py::test_plain_file_instruction_alias_byte_gate,test_skills_alias_non_symlink_preserved`; `test-evidence/us2-guard-check.txt`; `test-evidence/user-zero-touch-check.txt`; `test-evidence/us5-guard-check.txt`; `notes/quickstart-run.md` § S-4

### SC-004 — 清理后空目录安全 prune 可判定

**Path**: final
SC-004_status=pass
SC-004_value=候选成功处置后因处置变空的祖先目录与空产品根（`.claude` / `.github` / `.opencode`）自底向上 100% 移除（共享 `.claude` 在两个更深祖先移除后评估移除），按全局去重集合 D 深度降序/同深度字典序每目录恰好评估一次；项目根、非空目录、symlink、用户设置（`settings.local.json`）、用户文件、`.qoder/`、`.dsh/` 活动目录、无关既有空目录与归档目录 100% 保留；`rmdir` 失败仅跳过该目录且不递归强制；祖先段 symlink 不入 D、不评估、零删除；越界删除数 0；quickstart S-5 2 passed；US3 三节点 3/3 pass
SC-004_note=final path: `tests/contract/test_legacy_cleanup_boundaries_contract.py::test_empty_ancestor_prune_to_product_root,test_product_root_prune_boundaries_and_failure_stop`; `test-evidence/us3-guard-check.txt`; `test-evidence/failure-semantics-check.txt`; `test-evidence/user-zero-touch-check.txt`; `notes/quickstart-run.md` § S-5

### SC-005 — 同源决策、dry-run 零写入、archive-first 与幂等可判定

**Path**: final
SC-005_status=pass
SC-005_value=同一夹具上 init cleanup 与 migrate planner 候选 `{path, kind}` 集合逐项相等；migrate 多 detected surfaces 按路径去重排序；migrate dry-run 前后树快照零差异、零 prune、无 receipt；apply 退出 0/`applied`，legacy 项 `status=done` 且 `archiveTo` 指向 `.specify/archive/migrate/<run-id>/...`、原件删除、receipt `recover` 可复算；重复 init/migrate 无候选、无树变化；保留非法 manifest 键时重复 apply 维持 `blocked`/exit 3 且 refuse/保留集合稳定；quickstart S-6 1 passed / S-7 1 passed / S-8 2 passed
SC-005_note=final path: `tests/contract/test_legacy_cleanup_boundaries_contract.py::test_migrate_dry_run_zero_write_and_apply_prunes,test_preserved_reasons_and_reporting,test_init_migrate_same_source_and_surface_union,test_init_and_migrate_idempotence`; `test-evidence/us3-guard-check.txt`; `test-evidence/idempotence-check.txt`; `test-evidence/us4-guard-check.txt`; `notes/quickstart-run.md` § S-6/S-7/S-8

### SC-006 — 既有契约不回归且保留项非阻塞点名

**Path**: final
SC-006_status=pass
SC-006_value=T039 既有回归批 7 文件 94 passed / exit 0（含重钉 `test_legacy_asset_cleanup_contract.py`、`test_cleanup_obsolete_assets.py`、`test_migrate_engine_contract.py`、`test_migrate_distribution_assembly.py`、`test_migrate_planner.py`、`test_agent_support_set_contract.py`、`test_qoder_family_render_contract.py`）；T046 三守卫文件 26 passed / exit 0；断言完整性（`test-obligation-check.txt`）：删除/跳过/放宽 0（仅 C-31 允许重钉）；保留项以五值闭集 reason 在 init attention/preserved 与 migrate plan/receipt/notes 非阻塞点名（`legacy-preserved: <path> (<reason>)`），阻塞处置数 0、用户内容修改数 0；新增守卫具备转红能力（T010 红跑三块 + T040 变异演练记录）
SC-006_note=final path: `tests/contract/test_legacy_asset_cleanup_contract.py`; `tests/fixtures/ai_tools_support.py`; `test-evidence/us4-guard-check.txt`; `test-evidence/us5-guard-check.txt`; `test-evidence/test-obligation-check.txt`; `test-evidence/failure-semantics-check.txt`; `notes/red-first-evidence.md`; `test-evidence/mutation-drill.txt`

### SC-007 — 138 FR-005 取代与单一来源闭集可判定

**Path**: final
SC-007_status=pass
SC-007_value=140 规格/契约/feature-ref 显式声明仅取代 138 FR-005 的「仅 unlink 不删目录」限制、其余 138 语义继续有效；`git diff --exit-code 4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c -- .specify/specs/138-agent-support-rebalance/requirements.md` 为空（`138_diff_lines=0`）；运行期名册 28 / 摘要 4 / 布局 3 / kind 7 / reason 5 字面量只在 `OBSOLETE-ASSET-REGISTRY`（单源守卫 3/3 pass，授权区外第二份清单数 0）；受影响契约/文档/测试 pin 同趟更新（`docs/reference/commands/migrate.md` 与三个测试文件 + fixtures）；docs-sync 评估结论有记录（T044 已落，T053 收口评估追加）
SC-007_note=final path: `test-evidence/supersession-check.txt`; `test-evidence/pinned-test-set-check.txt`; `test-evidence/us5-guard-check.txt` (green; dated pre-fix red `test-evidence/single-source-guard-check.txt`); `test-evidence/mutation-drill.txt`; `test-evidence/docs-sync-eval.txt`; `notes/quickstart-run.md` § S-9

### SC-008 — requirements 阶段确定性与委托保真可判定

**Path**: supporting
SC-008_status=pass
SC-008_value=`**Input**` window payload 复算 100 chars / 202 UTF-8 bytes / SHA-256 `94348a6962325f37e7feb7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf` 三项全等（`test-evidence/verbatim-check.txt`、`verbatim-check-closure.txt`）；`validate-requirements.py` status ok 0 error / 0 warning（414 lines / 34 definition rows / 0 shared strings）；`flow-class-check.py --action lookup` execution / - / source=declaration；`pre-analyze-check.py --stage requirements` decision=pass；`decomposition-check.py --mode plan` proceed（fr_count=24）；`overlap-check.py` 记录落地；`requirements.jsonl` E3 `not-run-docs-only` 六字段与 requirements/plan/tasks wrap-up 记录齐全（run_id `r20261225T072425Z-140a`）
SC-008_note=supporting path: `test-evidence/verbatim-check.txt`; `test-evidence/verbatim-check-closure.txt`; `test-evidence/requirements-validator.txt`; `test-evidence/flow-class-lookup.txt`; `test-evidence/pre-analyze.txt`; `test-evidence/decomposition-plan.txt`; `test-evidence/overlap.txt`; `test-evidence/stage-gates-check.txt`; `test-evidence/requirements.jsonl`

### SC-009 — 生命周期载体与阶段边界（包含式声明）

**Path**: supporting
SC-009_status=pass
SC-009_value=基线参照物 base `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`；requirements/plan/tasks 阶段只落规格/载体/证据、两载体保持 `Planned`、`Total Features` 134、其他既有行/状态未动（138/139/114 保持 Ready for Review）；非目标与框架约束全部成立（`non-goals-check.txt`）；`**Input**` 逐字与 requirements 阶段证据可复算（`verbatim-check-closure.txt`）；实现变更限于允许差异集；T055 范围闭合读数与 T056 收口读数见 `scope-closure-check.txt`、`closure-verdict.json`、`closure-verdict-rerun.json`、`stage-evidence-index.md` 及本文 `## Post-close-out containment reading`
SC-009_note=supporting path: `test-evidence/lifecycle-closure-check.txt`; `test-evidence/non-goals-check.txt`; `test-evidence/verbatim-check-closure.txt`; `test-evidence/scope-closure-check.txt`; `test-evidence/closure-verdict.json`; `test-evidence/closure-verdict-rerun.json`; `test-evidence/stage-evidence-index.md`; `test-evidence/implement-gates.txt`

### SC-010 — 历史与来源证据记录完整且零编造

**Path**: supporting
SC-010_status=pass
SC-010_value=`test-evidence/history-verification.txt` 记录并复核 28 个 slug 名册（与 brief 逐项相等）、9c5b6398f 三类目录各 25 文件与渲染命名、该树 manifest 对三目录 0 条目（28 条全属 `.qoder/agents/`）、四摘要及来源 commit（`29cfe0f4b`/`45d2ffdd9`/`a3052a81d`/`67d96a5c7`/`9c5b6398f`）、旧式 symlink 实现证据与当前代码锚点；`test-evidence/analyze-repair-r1-count-recheck.txt` 复测 `0d7519521` 删除 75 条 manifest 条目（100 → 25，三目录各 25；`--numstat` 5/305 为增删行数而非条目数）与 `test-evidence/analyze-repair-r4-roster-source-recheck.txt` 来源复核；`test-evidence/docs-sync-eval.txt` 记录文档同步结论；所有数字均有可复算来源，无编造或估算值
SC-010_note=supporting path: `test-evidence/history-verification.txt`; `test-evidence/analyze-repair-r1-count-recheck.txt`; `test-evidence/analyze-repair-r4-roster-source-recheck.txt`; `test-evidence/docs-sync-eval.txt`; `test-evidence/verbatim-check-closure.txt`

## Smoke record

smoke_command=PYTHONPATH=src SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh tests/contract/test_legacy_cleanup_boundaries_contract.py --serial
smoke_exit_code=0
smoke_evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/smoke-run.txt

## Red-run record — tests/contract/test_legacy_cleanup_boundaries_contract.py (new guard T007)
red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh tests/contract/test_legacy_cleanup_boundaries_contract.py --serial
red_run_exit_code=1
red_run_failing_count=11
red_run_failing_names=tests/contract/test_legacy_cleanup_boundaries_contract.py::test_agent_dir_symlink_lexical_and_no_descent,tests/contract/test_legacy_cleanup_boundaries_contract.py::test_empty_ancestor_prune_to_product_root,tests/contract/test_legacy_cleanup_boundaries_contract.py::test_ignore_digest_families,tests/contract/test_legacy_cleanup_boundaries_contract.py::test_init_and_migrate_idempotence,tests/contract/test_legacy_cleanup_boundaries_contract.py::test_init_migrate_same_source_and_surface_union,tests/contract/test_legacy_cleanup_boundaries_contract.py::test_manifest_priority_and_hash_gate,tests/contract/test_legacy_cleanup_boundaries_contract.py::test_migrate_dry_run_zero_write_and_apply_prunes,tests/contract/test_legacy_cleanup_boundaries_contract.py::test_plain_file_instruction_alias_byte_gate,tests/contract/test_legacy_cleanup_boundaries_contract.py::test_preserved_reasons_and_reporting,tests/contract/test_legacy_cleanup_boundaries_contract.py::test_product_root_prune_boundaries_and_failure_stop,tests/contract/test_legacy_cleanup_boundaries_contract.py::test_unregistered_agent_render_roster_and_patterns
red_run_evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/red-run-boundaries-t007.txt

## Red-run record — tests/contract/test_legacy_cleanup_single_source_guard_contract.py (new guard T008)
red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh tests/contract/test_legacy_cleanup_single_source_guard_contract.py --serial
red_run_exit_code=1
red_run_failing_count=3
red_run_failing_names=tests/contract/test_legacy_cleanup_single_source_guard_contract.py::test_mutation_drill_flips_red_and_restores_green,tests/contract/test_legacy_cleanup_single_source_guard_contract.py::test_no_second_registry_literal_in_production_surface,tests/contract/test_legacy_cleanup_single_source_guard_contract.py::test_registry_region_constants_and_source_pins
red_run_evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/red-run-single-source-t008.txt

## Red-run record — tests/contract/test_legacy_asset_cleanup_contract.py (re-pinned test T009)
red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh tests/contract/test_legacy_asset_cleanup_contract.py --serial
red_run_exit_code=1
red_run_failing_count=7
red_run_failing_names=tests/contract/test_legacy_asset_cleanup_contract.py::test_cleanup_removes_seven_legacy_kinds_and_prunes_empty_ancestors,tests/contract/test_legacy_asset_cleanup_contract.py::test_cleanup_reports_preserved_candidates_and_cleans_stale_manifest_entries,tests/contract/test_legacy_asset_cleanup_contract.py::test_migrate_decisions_share_init_source_without_detected_surfaces,tests/contract/test_legacy_asset_cleanup_contract.py::test_migrate_dry_run_zero_write_and_apply_archive_first_with_notes,tests/contract/test_legacy_asset_cleanup_contract.py::test_non_real_prefix_stale_manifest_entries_are_retained,tests/contract/test_legacy_asset_cleanup_contract.py::test_preserved_candidates_use_closed_reasons_and_sorted_shape,tests/contract/test_legacy_asset_cleanup_contract.py::test_seven_legacy_kinds_are_enumerated_sorted_and_key_independent
red_run_evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/red-run-asset-cleanup-t009.txt

deferred_tasks=

## Runtime Stack joint acceptance

RS-001_joint_acceptance=pass（新旧候选与保留 reason 按 requirements § 清理边界模型 可判定、同源去重、dry-run 零写入、archive-first、幂等、prune 边界与用户内容零触碰均经夹具与守卫验证（SC-001…SC-007）；行为守卫 12/12 pass（smoke-run.txt）、US1–US4 各守卫节点与回归批 94 passed、单源守卫 3/3 pass、quickstart S-2…S-9 全绿；evidence: `test-evidence/smoke-run.txt`, `test-evidence/us1-guard-check.txt`, `test-evidence/us4-guard-check.txt`, `test-evidence/us5-guard-check.txt`, `notes/quickstart-run.md`）
RS-003_joint_acceptance=pass（受影响契约/文档/测试 pin 同趟更新且 docs-sync 评估有记录（SC-007、SC-010）：`docs/reference/commands/migrate.md` 追加 legacy 清理候选/空祖先 prune/legacy-preserved notes/138 FR-005 取代边界且既有 faces 保留；`templates/commands/migrate.md` 与命令副本未改；`sync-mirrors.py --check` rc 0、`regen-command-copies.py --check` rc 0；docs-sync 评估记录于 `test-evidence/docs-sync-eval.txt`；evidence: `test-evidence/supersession-check.txt`, `test-evidence/pinned-test-set-check.txt`, `test-evidence/docs-sync-eval.txt`）

## Completion Gate readings

- **GATE-1** — related guard suite zero NEW failures vs recorded baseline: targeted batch `SPECKIT_PYTHON=/usr/bin/python3 bash .specify/scripts/bash/run-tests.sh tests/contract/test_legacy_cleanup_boundaries_contract.py tests/contract/test_legacy_cleanup_single_source_guard_contract.py tests/contract/test_legacy_asset_cleanup_contract.py tests/fixtures/ai_tools_support.py --workers 4 --names-out .specify/specs/140-legacy-cleanup-boundaries/test-evidence/final-targeted-failed.txt` → exit 0, `26 passed` (18.86s), failed-name list 0 entries (`final-targeted-run.txt`); updated pinned-test regression batch (7 files, `--workers 4 --names-out final-regression-failed.txt`) → exit 0, `94 passed` (6.87s), failed-name list 0 entries (`final-regression-run.txt`); baseline `baseline-failed.txt` 291 entries; `comm -13` (default-locale sorted baseline) → 0 lines for both lists; sorted-both comparison also 0 lines; note `LC_ALL=C comm` warns baseline order (sorted under default locale, `sort -c` rc 0; final lists are empty so NEW failures = 0). Verdict: **PASS** (no second `--full`).
- **GATE-2** — every mirror obligation verified byte-identical: `python3 .specify/scripts/python/sync-mirrors.py --check` rc 0 (6 pairs + 6 projections ok); `python3 scripts/python/regen-command-copies.py --check` rc 0; `tests/contract/test_migrate_distribution_assembly.py --serial` 7 passed exit 0; `src/specify_cli/__init__.py` and `docs/reference/commands/migrate.md` in no mirror pair / generated copy; `templates/commands/migrate.md` and command copies unchanged vs base. Verdict: **PASS**.
- **GATE-3** — zero open task rows and every deferred row marked: `grep -cE '^- \[[ >]\]' tasks.md` = 0; `grep -cE '^- \[~\]'` = 0 equals marker-form count = 0; closed rows 56/56; `deferred_tasks=` empty (`verification.md` line 109); close-out rows marked `[X]` before reading (candidate-tree-C preparation). Verdict: **PASS**.
- **GATE-4** — every `final`-path criterion is `pass` and smoke record present: SC-001…SC-007 all `SC-NNN_status=pass` (7/7); SC-008…SC-010 `pass` (supporting); exactly one each of `smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/smoke-run.txt` (exists, 1221 bytes, non-empty; smoke run `12 passed in 27.39s`, exit 0); read-only closure precheck `closure-acceptance-check.py --json` → `verdict=accept`, `claimed_status=Planned`, `final_path pass=7 total=7`, `tasks closed=56 open=0`, `reasons=[]`, rc 0. Verdict: **PASS**.
- **GATE-5** — red-run record complete and valid: (A) awk block scan exits 0 (3 labeled blocks, each with all five keys exactly once; no `red_run_` key outside a block); (B) exit-code key count 3 == non-zero count 3 (all 1); (C) failing-count key count 3 == positive count 3 (11, 3, 7); (D) all 3 evidence paths resolve to existing non-empty files (28849 / 7654 / 13315 bytes); (E) command key count 3 == non-empty count 3; RUN→READ agreement: T007 11==11 names, T008 3==3 names, T009 7==7 names, all sorted/unique and under the label's test file; labels cover the same test sets as the red-first claims. Verdict: **PASS**.
- **GATE-6** — Gitignore Discipline two checkpoints recorded: pre-write `gitignore-gate.py check-ignore .specify/.tmp/qs-140-rehearsal` → ignored, rc 0 (before first scratch write; `notes/quickstart-run.md` § S-10 teardown residual 0); `gitignore-gate.py classify` readings for every pkg6 staging/commit candidate set (A–D) recorded in `test-evidence/implement-pkg6-gitignore-gate.txt` (all intended, denied 0, rc 0; none staged otherwise). Verdict: **PASS**.
- **GATE-7** — record-based hard gate readings and post-close-out containment: (1) pre-flip reading on candidate close-out tree C `38eb8139a7caa3e1dc732ae6a18c05fbc128844b` (2026-12-25T12:41:39Z; `git status --porcelain` empty; both carriers `Planned`; `**Total Features**: 134`): `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/140-legacy-cleanup-boundaries --repo . --json-out .specify/specs/140-legacy-cleanup-boundaries/test-evidence/closure-verdict.json` → exit 0, `verdict=accept`, `claimed_status=Planned`, `reasons=[]`, `waived=[]`, `final_path pass=7/7 total=7` (blocked 0 / deferred 0 / fail 0 / partial 0 / unknown 0), `tasks closed=56 open=0 in_progress=0 deferred=0`, `completion_conditions` all true, smoke present/exit 0/evidence exists; payload `test-evidence/closure-verdict.json`; identity rows in `test-evidence/stage-evidence-index.md` (`CLOSURE_READING_COMMIT=38eb8139a7caa3e1dc732ae6a18c05fbc128844b`, `CLOSURE_READING_TREE_STATE=candidate-close-out-tree`, `CLOSURE_READING_AT=2026-12-25T12:41:39Z`). (2) Single implement close-out commit = `40e2b54ee17bd48fb00dfe44b0e50cbb28809ed6`; `git rev-parse 40e2b54ee^` = `38eb8139a7caa3e1dc732ae6a18c05fbc128844b` == recorded `CLOSURE_READING_COMMIT` (no commit landed between the reading and the flip); payload + identity rows + close-out receipt + implement-feature wrap-up records + both carriers `Planned → Implemented` (`**Total Features**` kept 134; 138/139/114 Ready for Review; other rows/details untouched) landed in the same single commit. (3) Independent post-close-out rerun on the exact close-out tree (2026-12-25T12:43:25Z): `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/140-legacy-cleanup-boundaries --repo . --json-out .specify/specs/140-legacy-cleanup-boundaries/test-evidence/closure-verdict-rerun.json` → exit 0, `verdict=accept`, `claimed_status=Implemented` (`claimed_status_source=<worktree>/.specify/features.md`, payload verbatim), `reasons=[]`, `waived=[]`, `final_path pass=7/7 total=7`, `tasks closed=56 open=0`, `completion_conditions` all true; payload `test-evidence/closure-verdict-rerun.json` (execution-side `closure-verdict.json` not overwritten; still `accept`/`Planned`). Verdict: **PASS**.

## Post-close-out containment reading

- **Tree**: close-out commit `40e2b54ee17bd48fb00dfe44b0e50cbb28809ed6` (first parent = candidate tree C `38eb8139a7caa3e1dc732ae6a18c05fbc128844b` = `CLOSURE_READING_COMMIT`); working tree at reading contains the post-close-out rerun payload `test-evidence/closure-verdict-rerun.json` (untracked at reading, inside the 140 spec subtree) and the post-close-out evidence append files.
- **Baseline / comparison unit**: base `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`; repo-relative changed path set = `git diff --name-only <base>` (198 tracked) ∪ `git ls-files --others --exclude-standard` (1 untracked) = 199 paths; allowed difference set = 140 spec subtree (163) + two lifecycle carriers (2) + 6 EAS delivery members (6) + newly added run_id `r20261225T072425Z-140a` wrap-up records (28: 24 prior-stage + implement-feature session `20261225T124222Z-…`, exec-quant `20261225T124225099077Z-b1a01251.json`, feedback `20261225T124229Z-skill-implement-feature.md`, closeout receipt `20261225T124259Z-r20261225T072425Z-140a-140-legacy-cleanup-boundaries-implement.md`); outside paths = **0**.
- **Complement readings**: baseline-present four wrap-up stores (`session/`, `exec-quant/records/`, `feedback/`, `retention/closeout/`) modified/deleted/renamed entries = 0 (diff vs base contains only `A` entries); historical dated paths diff = 0; non-140 spec paths changed = 0; `138-agent-support-rebalance/requirements.md` diff = 0; docs/framework diff vs base = only `M docs/reference/commands/migrate.md`; no `.bak`/`.backup`/`.orig`.
- **Structural invariants**: `.specify/features.md` data rows 134 == `**Total Features**: 134`; 140 row `Implemented`; other rows status changed = 0; 138/139/114 remain `Ready for Review`; `.specify/features/140-legacy-cleanup-boundaries.md` `**Status**: Implemented` with 4 Status Tracking rows (requirements/plan/tasks/implement); `requirements.md` unchanged (`**Input**` 100 chars / 202 UTF-8 bytes / SHA-256 `94348a6962325f37e7feb7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf`; validate-requirements 0 error / 0 warning); branch `140-legacy-cleanup-boundaries` unchanged; no push, no branch/worktree operation, no main-repo or status-spine write; `PLAN-EDIT: none`.
- **Reading verdict**: PASS — zero outside paths, zero historical dated diffs, carriers consistent `Implemented`, Total Features 134, allow-list complete.

## Recorded bounds

- Close-out identity: candidate tree C = `38eb8139a7caa3e1dc732ae6a18c05fbc128844b`; close-out commit = `40e2b54ee17bd48fb00dfe44b0e50cbb28809ed6` (`40e2b54ee^ == CLOSURE_READING_COMMIT`); post-close-out rerun payload = `test-evidence/closure-verdict-rerun.json` (`accept` / `Implemented`); execution-side payload = `test-evidence/closure-verdict.json` (`accept` / `Planned`, never overwritten).
