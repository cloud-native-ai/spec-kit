# Research — 140-legacy-cleanup-boundaries（遗留清理边界补齐）

**Feature**: 140-legacy-cleanup-boundaries → Feature 140 Legacy Cleanup Boundaries（遗留清理边界补齐）
**Date**: 2026-12-25
**Scope**: Phase 0 实测研究（只读；命令以仓库根为相对基准，在 worktree `140-legacy-cleanup-boundaries` 实测）。本文件只记录事实读数与设计裁决依据，不复制 requirements FR/SC 定义或契约条款正文；值域 owner 仍是 `.specify/specs/140-legacy-cleanup-boundaries/requirements.md` § 清理边界模型与运行期 `src/specify_cli/__init__.py` 的 `OBSOLETE-ASSET-REGISTRY` 授权区。

## 0. 方法、范围与证据路径

- **基线**：线 base `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`；plan 阶段起点 HEAD `c7704120da653a648f7f49ef4bb4f2aa066c1bfe`（clarify 记录 checkpoint 02）；plan 写入前工作树仅多出 setup 脚本复制的 `plan.md` 脚手架（`git status --porcelain` 1 行 `?? .../plan.md`）。
- **方法**：Read/Grep/Glob + 单次只读 Python 批量脚本 + 确定性门只读运行；代码/测试/文档锚点均以当前 HEAD 实测行号为准。未运行 pytest 套件（本阶段为文档型阶段，E3 记 `not-run-docs-only`，严禁 `--full`）。
- **完整证据**：
  - `test-evidence/fact-impact-sweep.txt`：Fact Impact Sweep 的原始命中（命令、scope、行号、分类）；
  - `test-evidence/plan-gates.txt` / `plan.jsonl` / `plan-audit.md` / `plan-measurements.txt` / `plan-docs-sync-eval.txt` / `overlap-plan.json` / `eas-snapshot-34b3e367.txt` / `plan-gitignore-gate.txt`；
  - requirements 阶段历史核验 `test-evidence/history-verification.txt`（本阶段只读复用，不重新发明读数）。

## 1. 实测读数（M-01…M-16）

### M-01 — Worktree、基线门禁与镜像

- `git rev-parse HEAD` = `c7704120da653a648f7f49ef4bb4f2aa066c1bfe`；线 base = `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`；分支 `140-legacy-cleanup-boundaries`。
- `src/specify_cli/__init__.py`：6,762 行 / 258,788 字节 / SHA-256 `26760e9fef1c08bd1743bfee7c44017e173e7ee5ba611ee9db266d849db1f6be`。
- `python3 .specify/scripts/python/sync-mirrors.py --check` → rc 0；6 对镜像（templates / skills/external / skills/internal / agents / scripts / shared）与 6 条 projection 均 ok。本特性预计不修改任何镜像对。
- `python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:140-legacy-cleanup-boundaries"` → `flow_class=execution`、`flow_type=-`、`source=declaration`、`marker=null`、rc 0。
- `python3 .specify/scripts/python/validate-requirements.py .specify/specs/140-legacy-cleanup-boundaries/requirements.md` → `status: ok`、7 checks pass、0 error / 0 warning、414 lines / 34 definition rows / 0 shared strings、rc 0。

### M-02 — 现有代码锚点与调用链（当前 HEAD 实测）

| 符号 / 区域 | 行号 | 当前形态（实测） |
|---|---|---|
| `OBSOLETE-ASSET-REGISTRY` 授权区 | :791–:946 | `# OBSOLETE-ASSET-REGISTRY:START`（:791）至 `# OBSOLETE-ASSET-REGISTRY:END`（:946）；含 `_OBSOLETE_SKILLS`、`_OBSOLETE_SKILL_FILES`、`_OBSOLETE_COMMANDS`、`_OBSOLETE_TEMPLATES`、`_REMOVED_ASSISTANT_KEYS`（:915）、`_LEGACY_COMMAND_LAYOUTS`（:918）、`_LEGACY_COMPAT_SYMLINKS`（:925，7 条）、`_OBSOLETE_CLAUDEIGNORE_SHA256`（:936，仅 1 个摘要）、`_LEGACY_RENDERED_AGENT_DIRS`（:941，3 个带尾斜杠前缀） |
| `_LEGACY_ASSET_KINDS` | :2267–:2272 | **位于授权区之外**，当前 4 值 `removed-command` / `removed-compat-symlink` / `removed-ignore-file` / `removed-rendered-agent` |
| `_normalised_link_destination` | :2282–:2287 | 纯词法：绝对路径经 `normpath(abspath(...))`（`abspath` 对绝对路径为恒等，`normpath` 折叠 `.`/`..`/重复 `/`），相对路径 `join(link.parent, link_text)` 后 `normpath(abspath(...))`；不做 `realpath`、不要求目标存在 |
| `_is_legacy_rendered_agent_path` | :2353–:2356 | `any(rel.startswith(prefix) for prefix in _LEGACY_RENDERED_AGENT_DIRS)` |
| `_rejected_legacy_manifest_entries` | :2359–:2365 | 对每个 manifest key 做 `_workspace_target_rejection`，非法键进 `rejected` 通道 |
| `_enumerate_legacy_asset_decisions` | :2370–:2445 | 唯一内部枚举：① commands 三布局精确路径；② 七条 compat symlink；③ `.claudeignore` 单摘要；④ manifest 登记 legacy 渲染 agent；输出排序 `(path, kind)` / `(path, reason)` |
| `plan_obsolete_framework_asset_removals` | :2447–:2512 | 既有 obsolete kinds + `_enumerate_legacy_asset_decisions` 的 removals；排序返回 |
| `plan_obsolete_framework_asset_preservations` | :2514–:2524 | 直接返回 `_enumerate_legacy_asset_decisions` 的 preservations |
| `_prune_stale_legacy_render_manifest` | :2526–:2558 | 删除 manifest 中非法键与 legacy dir 下陈旧 entry；不改其它 entry（140 细化 C-16/C-27：合法 legacy 条目仅在其 agent 目录前缀为真实目录（`lstat` 非 symlink）且目标路径 `lstat` 严格不存在（ENOENT）时移除；已存在目录/FIFO/设备/symlink/普通文件不是 stale，保留项条目不动；目录本身为 symlink 分支前缀下条目无论链接保留或已被 `unlink` 均零处置保留在 manifest；非法键仅在词法靶向不能形成既存工作区路径时移除，靶向存在则保留条目以维持 C-05/C-13 保护与幂等；清理先于空祖先 prune 执行） |
| `cleanup_obsolete_framework_assets` | :2560–:2647 | 消费 `plan_obsolete_framework_asset_removals` 与 preservations；legacy 分支 :2614–:2616 仅 `target.unlink()`；`obsolete-skill-file` 有界 prune 既有逻辑 :2605–:2611；随后 `_prune_stale_legacy_render_manifest`（:2621）与 preserved/rejected 上报（:2623–:2633） |
| init 调用点 | :3121 | `cleanup_obsolete_framework_assets(project_path, ai_assistant, tracker)`（不传 summary；注释仍写 “four removed-product legacy candidate kinds”） |
| `MIGRATE-ENGINE` 固定段 | :3160–:5818 | 097 契约测试扫描段 |
| `MIGRATE_DIMENSIONS` | :3163–:3170 | 6 维，无新增维度需求 |
| `_migrate_obsolete_decisions` | :4066–:4078 | 对 detected surfaces（空则默认 `_OFFICIAL_ASSISTANT_KEYS[0]`）取 `plan_obsolete_framework_asset_removals` 并集，按 path 去重排序 |
| `_migrate_obsolete_items` | :4080–:4099 | 按 kinds 过滤，构造 `migration-residue` / archive / mechanism archive 的 `MigrateItem`，evidence 携带 `src/specify_cli/__init__.py#plan_obsolete_framework_asset_removals:<kind>` |
| `_migrate_plan_migration_residue` | :4444–:4502 | 组合 legacy residue、flat duplicates、`_migrate_obsolete_items(ctx, "migration-residue", ("obsolete-skill-dir", "obsolete-skill-file") + _LEGACY_ASSET_KINDS)`（:4457）、manifest 非法键 refuse（:4459–:4470）、preserved notes（:4472–:4476，`legacy-preserved: <path> (<reason>)`） |
| `_migrate_store_prune_empty_dirs` | :4609–:4618 | store 维度既有 bottom-up rmdir（仅 store 根内），不归本规则 |
| `_migrate_archive_target` / `_migrate_archive_object` | :4907–:4935 / :4938–:4972 | archive-first：目标 `.specify/archive/migrate/<run-id>/<rel>`，`shutil.move` 后记录 `archiveTo`/digest，status=`done`；symlink 相对链接文本重写 |
| `_migrate_execute_item` | :5238–:5282 | archive/relocate/refuse 执行；捕获 `(OSError, ValueError)` → status=`failed` + reason（非阻塞） |
| `_migrate_plan_and_run` | :5692–:5755 | dry-run 分支直接返回（零写入）；apply 分支 `_migrate_execute_anchor` → `_migrate_execute_mirror` → `_migrate_execute_store_layout` → 逐项 `_migrate_execute_item` → `_prune_stale_legacy_render_manifest(ctx.workspace)`（:5721） |

### M-03 — 现有保留 reason 与行为边界

- 现 reason 字面量 4 值：`digest-mismatch`、`manifest-hash-mismatch`、`symlink-target-mismatch`、`wrong-type`；散落在 `_enumerate_legacy_asset_decisions` 内，无授权区常量。
- 现有 legacy 候选移除只 `unlink()` 文件/符号链接，不删目录（`cleanup_obsolete_framework_assets` :2614–:2616；`_migrate_execute_item` 归档后原位移除）。
- 现有 compat symlink 分支 :2388–:2404：symlink 目标比较为 `normpath(abspath(project_path / expected_rel))`；非 symlink 存在即 `wrong-type`——这使四条指令别名的普通文件形态目前一律 `wrong-type`（FR-010 要改为内容门控）。
- 现有 `.claudeignore` 分支 :2406–:2417 单摘要比较，普通文件不匹配 → `digest-mismatch`，symlink/其它类型 → `wrong-type`；无 `.copilotignore`。
- 现有 manifest 分支 :2419–:2441 遍历所有 manifest entries；对 `.claude/agents/` 为 symlink 的目录，`target = project_path / rel` 会穿过目录 symlink 看见目标文件并可能误判为候选/删除目标文件——这是 FR-005 必须封堵的实测缺口。

### M-04 — 现有测试与固定断言

| 文件 | 行数 | 与 140 的关系 |
|---|---|---|
| `tests/contract/test_legacy_asset_cleanup_contract.py` | 691 | 138 legacy 契约主守卫：`LEGACY_KINDS` 4 值（:32–:37）、`PRESERVE_REASONS` 4 值（:38–:43）、`RETIRED_DIGEST` 单值（:44）、`_removal_fixture` 15 项（:85–:134）、`_preserved_fixture` 6 项（:137–:187）、init cleanup 断言 `container directories stay`（:297–:299）、migrate dry-run/apply/notes（:472–:568）、manifest 遍历键拒绝（:571–:684）。需扩展闭集并重钉受 138 取代影响的目录保留与别名 reason 断言 |
| `tests/contract/test_cleanup_obsolete_assets.py` | 219 | 既有 obsolete kinds（skill/template/command/skill-file）清理与用户内容保留；唯一 legacy 用例 `test_removes_legacy_removed_commands_and_keeps_user_files`（:186）留 `my-custom.md` 使 `.claude/commands` 非空，prune 后仍通过（coincidental） |
| `tests/contract/test_migrate_engine_contract.py` | 289 | `MIGRATE-ENGINE` 段五项源码守卫（:83–:157）+ init/migrate 同源等价（:256–:289）；fixture `build_legacy_project` 仅既有 obsolete 构造，不含 removed-product 候选，断言不变（coincidental） |
| `tests/unit/test_migrate_planner.py` | 372 | `_migrate_archive_target` 合法形状（含 `.claude/agents/old.md` :325）与非法形状拒绝（:331–:343）；路径形状不变（coincidental） |
| `tests/contract/test_migrate_distribution_assembly.py` | 165 | migrate 模板/副本/doc 页 required faces、baseline 33、regen `--check`；更新 `docs/reference/commands/migrate.md` 文本不破坏既有断言（coincidental） |
| `tests/contract/test_cleanup_idempotency.py` | 257 | 实为 goal-utils cleanup 幂等，与 legacy 无关（coincidental） |
| `tests/contract/test_legacy_removal.py` | 43 | 旧 agent 模板删除守卫，与 legacy 清理无关（coincidental） |
| `tests/fixtures/ai_tools_support.py` | 396 | legacy 夹具家庭：`RETIRED_CLAUDEIGNORE_SHA256`/`CONTENT`（:25–:77）、`LEGACY_COMMAND_SPECS`（:82–:86）、`LEGACY_COMPAT_SYMLINKS`（:88–:96）、`write_legacy_command/compat_symlink/claudeignore/rendered_agent`（:194–:288）；需扩展 `.copilotignore` 与 agent 目录/名册/别名普通文件夹具 |
| `tests/fixtures/migrate-097/builders.py` | — | `build_legacy_project` 只构造 anchor/skill/command/duplicate/missing-link/edit；不触 140 新谓词 |
| `tests/contract/test_agent_support_set_contract.py` | 1026 | 六键支持集与 repo dogfooding 路径存在性（:941–:1010）；与 140 文字/路径命中仅 coincidental（`.claudeignore`/`.copilotignore` 等作为已移除路径断言） |
| `tests/contract/test_qoder_family_render_contract.py` | — | :458–:475 调 `plan_obsolete_framework_asset_removals`/`cleanup_obsolete_framework_assets` 断言 `.qoder/` 零触碰；prune 不触 `.qoder/`（coincidental） |

### M-05 — 现有 fixture 断言将受闭集扩展/138 取代影响的具体行

- `tests/contract/test_legacy_asset_cleanup_contract.py:32–:37` `LEGACY_KINDS`（4 值）→ 7 值；`:38–:43` `PRESERVE_REASONS`（4 值）→ 5 值；`:223` `set(kind)==set(LEGACY_KINDS)` 要求 `_removal_fixture` 至少各含一个新 kind。
- `:297–:299` 注释 “legacy kinds only unlink files/symlinks; container directories stay” 与 `.github/prompts` / `.opencode/command` 存在断言 → 按 § 空目录安全 prune 规则改为「仅剩用户内容目录保留、空祖先/空产品根移除」断言。
- `:180` `.claude/project_rules.md` 普通文件（内容 `"not a symlink\n"`）当前期望 `wrong-type` → 普通文件形态进入内容门控，字节不等于 `.specify/instructions.md` → 期望重钉为 `digest-mismatch`。
- `:149–:151` `CLAUDE.md` symlink 指向 `other.md` 仍 `symlink-target-mismatch`；`_preserved_fixture` 其它项不变。
- `:460–:470` `test_migrate_decisions_share_init_source_without_detected_surfaces` 期望 `_removal_fixture` 列表一致 → 随 fixture 扩展同步。

### M-06 — 测试夹具与历史事实（复用 requirements 证据，不重造）

- 28-slug 名册与来源 `.specify/agents/templates/*.agent.md` 全历史并集（`test-evidence/history-verification.txt`：`slug_roster_count=28`、`slug_roster_matches_brief=True`；来源路径纠正复核 `test-evidence/analyze-repair-r4-roster-source-recheck.txt`）。
- 9c5b6398f 三类 removed 产品 agent 目录各 25 文件：`.claude/agents/<slug>.md`、`.github/agents/<slug>.agent.md`、`.opencode/agents/<slug>.md`；该树 manifest 对三目录 0 条（28 条全属 `.qoder/agents/`）。
- 四摘要与来源 commit：`.claudeignore` `a2320c30…`（9c5b 模板 822 B）、`b3f7e23d…`（`29cfe0f4b` 初版 562 B）；`.copilotignore` `c6e084bf…`（`a3052a81d` 472 B）、`d8649c3f…`（`67d96a5c7` 479 B）；全历史 blob 枚举各恰 2 个不同摘要。
- `5b3773f89^` 旧式 per-file/whole-dir symlink 分发实现证明残留目标形态；`0d7519521` 删除 75 条 manifest 条目（100 → 25，三 removed 产品目录各 25 条；`--numstat` 5/305 为增删行数）。

### M-07 — 文档与分发表面

- `docs/reference/commands/migrate.md`（98 行）是 `specify migrate` 的命令参考页；当前只说 “obsolete residue is archived (recoverable)”，未说明 removed-product legacy 候选类别、空祖先 prune 或 `legacy-preserved` notes；`tests/contract/test_migrate_distribution_assembly.py::test_command_doc_page_carries_the_required_faces` 只钉 options/outcomes/receipt/archive/init/sanitize 字符串，新增说明段落不破坏断言。Q-02 裁定：更新该页（外部可感知行为变化的 owner），其余升级/安装文档不改。
- `templates/commands/migrate.md`（薄投影）列出 6 维与 store-layout 细节，无 legacy 候选细则；本特性不新增维度、不改变模板委派边界 → 不改模板、不触发 `regen-command-copies.py`。
- `docs/reference/agents/templates-and-agents.md:177–178` 描述的是受支持工具的 render 替换 legacy symlink，与本特性 removed-product 清理边界不同面，不改。
- `shared/`、`skills/`、`scripts/`：无本特性需要修改的规则/脚本；不新增 instructions 顶层节、不新增 glossary 术语（术语保留在 requirements § 清理边界模型 与运行期注册表）。

### M-08 — 镜像与依赖面

- `sync-mirrors.py MIRROR_PAIRS`（:93–:99）：`templates→.specify/templates`（排除 commands）、`skills/external→.specify/skills`、`skills/internal→.specify/skills/internal`、`agents→.specify/agents/templates`、`scripts→.specify/scripts`（strict）、`shared→.specify/shared`。本特性改动面（`src/specify_cli/__init__.py`、`docs/reference/commands/migrate.md`、tests、规格树、生命周期载体）均不在镜像对中 → 无镜像双写义务；仍留 `sync-mirrors --check` 基线 rc 0 证据。
- 依赖特性：Feature 138 的 requirements/detail/verification 只读（FR-005 被取代但 138 文件不回改）；138 verification 全 `pass`、`deferred_tasks=` 为空、detail 无 `## Deferred` → Inherited Blockers 抽取零行。114/139 与本职责无关，不纳入依赖集。

### M-09 — 确定性门与工具基线

- `pre-analyze-check.py --stage plan --spec-dir .specify/specs/140-legacy-cleanup-boundaries --repo .`：本阶段须 `decision=pass`（0 error；允许预期 missing-path advisory，如新建测试文件）。
- `validate-decision-tensions.py --spec .specify/specs/140-legacy-cleanup-boundaries`：要求 `## Constitution Check` → `## Decision Tensions` → `## Project Structure` 相邻、六字段/极点/`T-NNN` 递增、`expected_sacrifice` 绑定 requirements 的 `**SC-NNN Source**`。
- `clause_extract.py`：本契约采用 `md-bold-closed`，条款形如 `- **C-NN** (title): ... (FR-xxx; SC-yyy)`；跨文件编号必须连续 `C-01…C-36`（`pre-analyze` 将引用本 spec 契约中不存在的 C 编号判 `dangling-id` error，因此不引用 138 的条款编号）。
- `overlap-check.py` 读 `feature-ref.md` 的 backticked shared-root 交付路径（`feature-ref.md` 存在时不回落 tasks/plan）；当前交付路径应为 `src/specify_cli/__init__.py` 与 `docs/reference/commands/migrate.md` 两条，overlap 逐条在 `feature-ref.md` §7 裁决。
- 测试唯一入口 `.specify/scripts/bash/run-tests.sh`；本阶段不运行套件，E3 `plan.jsonl` 记 `not-run-docs-only` 六字段（`stage_base` = 提交前 HEAD）。

### M-10 — Wrap-up 与取证接口

- `run-determination.py --action determine --unit-id "skill:create-plan" --unit-type skill --run-id r20261225T072425Z-140a --complexity complex --feature 140-legacy-cleanup-boundaries --feature-id 140`（session/token/elapsed 无源时如实 `not_evaluated`）。
- `exec-quant.py --action collect --unit-id "skill:create-plan" --unit-type skill --run-id r20261225T072425Z-140a`。
- `feedback-utils.py --action record --unit-id "skill:create-plan" --unit-type skill --run-id r20261225T072425Z-140a --review ... --points ...`。
- `gitignore-gate.py classify` 候选清单须全 intended 且无候选外未忽略文件；close-out receipt 写 `.specify/retention/closeout/<timestamp>-r20261225T072425Z-140a-140-legacy-cleanup-boundaries-plan.md`。

### M-11 — 相关门禁脚本与读法

- `flow-class-check` 本阶段只读一次（已读，结果复用）：`execution` / `-` / `source=declaration`。
- `validate-requirements.py` 在 plan 阶段复跑确认 requirements 未被改动（0 error / 0 warning）。
- `pre-analyze-check` 的 `check_counts` 会扫描本 spec 全部 formal 文件中的 `<N> FR` / `<N> SC` 计数声明；本 plan 统一写 `24 FR` / `10 SC`（实测一致）。
- `pre-analyze-check` 的 `check_paths` 对 `PATH_ROOTS` 下 backticked 路径做存在性 advisory；新建测试文件路径会如实产生 missing-path advisory（本阶段预期、非阻断）。

### M-12 — 测试与文档同步面结论（Q-01 / Q-02 处置）

- **Q-01**：扩展 `tests/contract/test_legacy_asset_cleanup_contract.py`（闭集 pin + 受取代/新门控影响的既有断言重钉）、扩展 `tests/fixtures/ai_tools_support.py`（新夹具 helper）、新增 `tests/contract/test_legacy_cleanup_boundaries_contract.py`（新谓词矩阵 + prune + 幂等 + dry-run/apply）与 `tests/contract/test_legacy_cleanup_single_source_guard_contract.py`（闭集/名册/摘要/模式单源守卫 + 变异转红）。
- **Q-02**：更新 `docs/reference/commands/migrate.md`；`templates/commands/migrate.md`、安装/升级教程、agent 文档不改；`src/specify_cli/__init__.py` 内 docstring/注释同趟更新（cleanup 的 “four kinds / unlinked files only” 陈述已过时）。

### M-13 — 历史 dated 记录只读面（列明且判不改）

- `.specify/specs/138-agent-support-rebalance/requirements.md`（含 FR-005 原文）、`plan.md`、`contracts/`、`verification.md`、`test-evidence/` 全部只读不动；140 只声明取代其目录限制。
- `.specify/specs/139-*`、`.specify/archive/`、`.specify/history/`、`.specify/session/` 既有记录、`.specify/knowledge/`、`.specify/feedback/` 既有条目、`docs/reference/history/` 只读不改。
- 主仓 `/storage/project/cloud-native-ai/spec-kit` 与状态脊 `/storage/project/cloud-native-ai/spec-kit/.specify/state/140-legacy-cleanup-boundaries.md` 只读不写。

### M-14 — 已知既有断言冲突清单（plan 处置）

1. `test_cleanup_removes_four_legacy_kinds_without_deleting_dirs_or_user_files` → 重命名/重钉为按 prune 规则断言空祖先与空产品根移除、非空用户目录保留（仅此断言按 138 FR-005 取代关系重钉）。
2. `_preserved_fixture` 的 `.claude/project_rules.md` reason `wrong-type` → `digest-mismatch`（FR-010 内容门控）。
3. 闭集 pin `LEGACY_KINDS` / `PRESERVE_REASONS` 扩展并同步 fixture 正反例（FR-003、FR-018）。
4. 其余命中（支持集 dogfooding、archive 路径形状、模板/文档投影、obsolete-kind 清理）经分类为 coincidental，不改断言；5. `_preserved_fixture`（`tests/contract/test_legacy_asset_cleanup_contract.py:137–163`）未创建 `.opencode/agents` 真实目录却在 `:163` 登记 `.opencode/agents/gone.md` 陈旧条目，`:347` 断言该条目被静默清理；按 C-27（目标 `lstat` 严格 ENOENT 且 removed 产品 agent 目录前缀为真实目录）该断言会翻转为保守保留 → 重钉：fixture 先创建真实 `.opencode/agents/` 目录使原断言继续成立（不删/不放宽），并新增前缀非真实目录（缺失/目录 symlink）时条目保守保留反例。

### M-15 — 数据模型与算法前置核验

- 纯词法路径判定可实现为：`project_root = os.path.normpath(os.path.abspath(str(project_path)))`、`agents_root = os.path.normpath(os.path.abspath(str(project_path / ".specify" / "agents")))`；`_normalised_link_destination(link, os.readlink(link))` 复用既有 helper；「位于其下」用 `actual == agents_root or actual.startswith(agents_root + os.sep)` 实现路径段边界；目录 symlink 检查用 `Path.is_symlink()`（lstat）。
- 空祖先 prune 输入集合 D 由 S 去重后每个候选的 `Path(rel).parents` 严格祖先相对项目根得到并去重（排除 `.`）；按 `(-len(Path(rel).parts), rel)` 全局排序；对 D 中每个目录恰好评估一次（共享祖先在全部更深祖先评估完成后才被评估）：要求 `lstat` 真实目录（`not is_symlink()` 且 `is_dir()`）并调用 `os.rmdir` 捕获 `OSError` 后跳过、继续评估 D 中其它目录；首段 ∈ `{".claude", ".github", ".opencode"}` 才尝试；`rmdir` 失败测试确定性构造见 quickstart S-5 / data-model E-07（monkeypatch `os.rmdir` 抛 `OSError`；POSIX 权限取决于父目录，目标目录自身只读不触发失败）；D 生成与评估前 MUST 以 `lstat` 检查每个目录自工作区根起的祖先段均为真实目录（非 symlink），任一祖先段为 symlink/非真实目录的目录不入 D、不评估（防御竞态）；写入型 `_prune_stale_legacy_render_manifest` 清理先于该 helper 执行。
- migrate `--apply` 成功处置集合 S 的识别：`plan.items` 中 `dimension=="migration-residue"`、`mechanism=="archive"`、`disposition=="archive"`、`status=="done"`，且 evidence 任一串以 `src/specify_cli/__init__.py#plan_obsolete_framework_asset_removals:` 开头且尾段 ∈ `_LEGACY_ASSET_KINDS`；现有 evidence 形态（:4093–:4096）已实测确认可解析。

### M-16 — Fact Impact Sweep 汇总与基线

- 原始命中与逐条分类见 `test-evidence/fact-impact-sweep.txt`；计划内落 `plan.md` § Fact Impact Sweep（F-1…F-12）。
- affected 测试面：`tests/contract/test_legacy_asset_cleanup_contract.py`（modify）、`tests/fixtures/ai_tools_support.py`（modify，feature-delivery fixture）、新增两份契约守卫（create）；其余命中全部 coincidental 并具名理由。
- 新字面量（三类新 kind、新 reason、新常量名）在 tests/src/scripts/templates/shared/skills/docs 实测零命中（F-7），证明没有第二份既有清单。

## 2. 设计裁决依据（R-01…R-12）

- **R-01（常量命名与归位）**：`_LEGACY_ASSET_KINDS`（7 值）与新增 `_LEGACY_PRESERVE_REASONS`（5 值）、`_FRAMEWORK_AGENT_TEMPLATE_SLUGS`（28）、`_LEGACY_AGENT_DIR_LAYOUTS`（3 条 `(目录, 后缀)`）、`_OBSOLETE_IGNORE_SHA256`（路径族→2 摘要）、`_LEGACY_PRODUCT_ROOT_DIRS`（3）全部放进 `OBSOLETE-ASSET-REGISTRY` 授权区；`_LEGACY_RENDERED_AGENT_DIRS` 由布局元组派生，`_LEGACY_COMPAT_ALIAS_FILE_PATHS` 由 `_LEGACY_COMPAT_SYMLINKS` 中目标为 `.specify/instructions.md` 的键派生（避免第二份字面量表）；摘要与名册的来源 commit 以注释记在同一区域（FR-004/008/009/018、C-02/C-03）。
- **R-02（决策函数形态）**：仍由单一 `_enumerate_legacy_asset_decisions` 产出 `(removals, preservations)`；在其内部按族拆分私有 helper（兼容别名 symlink/普通文件、ignore 摘要族、agent 目录优先级），不新增对外决策入口；init 与 migrate 只消费 `plan_obsolete_framework_asset_removals`/`plan_obsolete_framework_asset_preservations`（FR-002，C-01）。
- **R-03（词法判定 helper）**：复用 `_normalised_link_destination`；新增 `_legacy_link_within_agents(project_path, link) -> bool`（捕获 `OSError`；仅当 `readlink` 成功且规范化目标等于 `agents_root` 或按路径段边界位于其下时返回 `True`，读取失败/越界返回 `False`），目标读取失败按 `symlink-target-mismatch` 保留；目录 symlink 判定先于所有子项规则且不下降（FR-005/007，C-04/C-13）；祖先路径安全谓词以 `lstat` 检查工作区相对路径自工作区根起末段之前的每个祖先段均为真实目录（非 symlink），先于全部候选/保留判定与参考文件读取（目录自身 symlink 分支仅豁免目标目录末段，祖先段仍须真实目录；任一祖先段为 symlink 时该路径及子树零判定、零触碰、不下降）。
- **R-04（目录 symlink 与 manifest 交互）**：构造 `dir_symlink_prefixes` 集合；manifest 遍历遇到落在该前缀的 entry 直接 `continue`（不成候选、不保留、不按候选规则考察、不删/不改写目标文件）；`_prune_stale_legacy_render_manifest` 仅清理 (a) removed 产品 agent 目录前缀为真实目录（`lstat` 非 symlink）且目标路径 `lstat` 严格不存在（ENOENT）的合法 legacy 条目（已存在目录/FIFO/设备/symlink/普通文件不是 stale，保留项条目 MUST 保留），与 (b) 词法靶向不能形成既存工作区路径的非法键条目；目录本身为 symlink 分支前缀下条目无论链接保留或已被 `unlink`（前缀不存在/非真实目录）均零处置保留在 manifest（MUST 跳过、不清理/不改写）；词法靶向存在的非法键条目保留在 manifest（保护与幂等持续），函数不解析/删除/改写任何目标文件；写入型 manifest 清理先于空祖先 prune 执行（FR-005/007/015，C-04/C-05/C-16/C-27）。
- **R-05（未登记渲染文件）**：对三个真实目录（且祖先段均通过祖先路径安全谓词）用 `os.scandir`/`sorted(iterdir)` 只看直接子项；有合法 manifest 键的子项按 manifest 分支判定并命中即止（合法命中优先，不回退）；无合法 manifest 条目时被非法 manifest 键词法靶向的子项同样跳过候选谓词且不删除/归档（非法键走拒绝通道）；无合法 manifest 且非非法键靶向的 symlink 按 R-03；无合法 manifest 且非非法键靶向的普通文件按目录后缀大小写敏感剥离一次后精确查 `_FRAMEWORK_AGENT_TEMPLATE_SLUGS`；无合法 manifest 且非非法键靶向的其余形态 `wrong-type` 且不递归（FR-006/007，C-06/C-07）。
- **R-06（ignore 摘要族）**：按 `_OBSOLETE_IGNORE_SHA256` 顺序遍历两个路径族；普通文件读取失败视为无法建立摘要匹配 → `digest-mismatch`（与 FR-010 别名读取失败同口径，保守零删除）；两族集合互不交叉（FR-008/009，C-08/C-26）。
- **R-07（指令别名普通文件门控）**：symlink 分支优先不变；非 symlink 且是普通文件时，只对 `_LEGACY_COMPAT_ALIAS_FILE_PATHS` 四条做参考文件比较（参考必须 lstat 普通文件且可读，非 symlink/非目录，读取失败或不全等 → `digest-mismatch`，别名读取失败同样）；目录/其它非普通非 symlink → `wrong-type`；skills 别名非 symlink 一律 `wrong-type` 保留（FR-010/011，C-09/C-10/C-11）；参考文件 `.specify/instructions.md` 与别名路径先通过祖先路径安全谓词（`.specify` 等祖先段为 symlink 时参考无效 → `digest-mismatch`，别名路径祖先段含 symlink 时零判定、零触碰）。
- **R-08（prune helper 共享）**：新增私有 helper `_prune_legacy_empty_ancestors(project_path, disposed_paths)`（放在 legacy 决策 helper 邻近、`MIGRATE-ENGINE` 段之外，供 init cleanup 与 `_migrate_plan_and_run` 调用）；不新增维度、不改 receipt 字段；init 在循环后且先执行 `_prune_stale_legacy_render_manifest` 再调用，migrate 在 apply 项执行与 manifest prune 后调用（FR-012/013/014，C-17/C-18/C-19）。
- **R-09（S 集合推导）**：init：仅在 `kind in _LEGACY_ASSET_KINDS` 且 `target.unlink()` 成功后 append rel；migrate：从 `plan.items` 按 R/M-15 条件筛出 `target` 列表后去重；失败/拒绝候选天然不在 S（FR-012/014，C-17/C-26）。
- **R-10（preserve 上报不变 + init summary 线程化）**：保留项仍由 `plan_obsolete_framework_asset_preservations` 返回；init 入口创建 `InitializationResultSummary` 并经 `copy_local_templates(..., summary=...)` 线程化传入 `cleanup_obsolete_framework_assets`（参数保持可选），使真实 init 路径行 `<path> (<reason>)` 进 `summary.preserved` 与终端；migrate 行 `legacy-preserved: <path> (<reason>)` 进 `plan.notes` 与 receipt `notes`；排序 `(path, reason)`；非法 manifest 键走 `rejected:` / `refuse`（`invalid-manifest-path`）不进 reason 闭集、不计入保留计数（FR-016，C-14/C-20）。
- **R-11（文档与测试落点）**：`docs/reference/commands/migrate.md` 加一段迁移清理边界说明（候选类别、空祖先 prune、`legacy-preserved` notes、138 FR-005 取代指针不引用条款号）；更新 `src/specify_cli/__init__.py` 中 `cleanup_obsolete_framework_assets` docstring 与 init 注释；测试按 M-12 落点，重钉按 M-14 清单（FR-019/020，C-31/C-32）。
- **R-12（历史与证据）**：不动 138 任何文件；不新增平台/数据文件/依赖；所有门读数落 `test-evidence/`；Fact Impact Sweep 逐条记录命令、scope、pattern、命中与分类（FR-017/018/021/023/024，C-28/C-29/C-33/C-35/C-36）。
