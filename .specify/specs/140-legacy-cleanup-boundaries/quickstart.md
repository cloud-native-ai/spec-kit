# Quickstart — 140-legacy-cleanup-boundaries（遗留清理边界补齐）

**Feature**: 140-legacy-cleanup-boundaries → Feature 140 Legacy Cleanup Boundaries（遗留清理边界补齐）
**Date**: 2026-12-25
**用途**: 实现完成后可复跑的真实验证场景。**Post-Generation Quality Gate 约定**：每个场景显式声明执行路线与前提——
- **route (a)**：本 plan 阶段已真实执行并记录输出（`test-evidence/plan-gates.txt`）；
- **route (b)**：实现尚未落地，本场景由具名契约测试钉住（实现阶段落盘并跑绿）；每例逐条列出依赖的前提（flags、路径、计数、工具行为），供 `/speckit.tasks` 与 `/speckit.implement` 重测而不盲信。
**临时根**：手工夹具统一使用 sanctioned `.specify/.tmp/qs-140-*`（已由 `.specify/.gitignore` 覆盖；首次写入前以 `git check-ignore` 核对）；场景结束按 S-10 teardown 清理。契约测试自身使用 pytest `tmp_path`，不写仓库树。
**通用前提（route (b)）**：实现已落盘且 `PYTHONPATH=src` 可导入 `specify_cli`（或已安装实现后的 `specify` CLI）；唯一测试入口 `.specify/scripts/bash/run-tests.sh` 可运行；不联网；不写主仓/状态脊/历史档案。若任一前提不成立，对应示例不可执行，按异常上报而非猜测。

## S-1 — Plan 阶段只读基线门（route (a)，已执行）

**前提**：当前 worktree 处于 plan 阶段起点 HEAD `c7704120d`；`requirements.md` 已 clarify；flow-class 声明 execution。

```bash
python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:140-legacy-cleanup-boundaries"
python3 .specify/scripts/python/validate-requirements.py .specify/specs/140-legacy-cleanup-boundaries/requirements.md
python3 .specify/scripts/python/sync-mirrors.py --check
```

**期望（实测读数，记录于 `test-evidence/plan-gates.txt`）**：
- flow-class：`flow_class: execution`、`flow_type: -`、`source: declaration`、`marker: null`、rc 0；
- validate-requirements：`status: ok`、7 checks pass、`0 error(s), 0 warning(s)`、`414 lines / 34 definition rows / 0 shared strings`、rc 0；
- sync-mirrors：rc 0（6 对镜像 + 6 projection 全 ok）。
**Teardown**：无（只读）。

## S-2 — 三类新增候选与优先级矩阵（route (b)）

**前提**：(1) 新契约测试 `tests/contract/test_legacy_cleanup_boundaries_contract.py` 已落盘且可运行；(2) 夹具由 `tests/fixtures/ai_tools_support.py` 在 pytest `tmp_path` 构造；(3) 未安装实现时用 `PYTHONPATH=src` 指向本 worktree 实现；(4) `plan_obsolete_framework_asset_removals(root, key)` 与 `plan_obsolete_framework_asset_preservations(root, key)` 可导入；(5) 含双键夹具：同一直接子项同时有合法 manifest 键与词法指向该子项的非法 manifest 键，用于钉住合法命中优先裁定；(6) 含目录 symlink 前缀 manifest 条目夹具（目标缺失的 stale 条目与目标为已存在目录/FIFO 的条目；目录 symlink 保留与已被 `unlink` 后各一例）与祖先段 symlink 夹具（如 `.claude` 指向工作区内/外目录，验证 `.claude/agents` 及其子树零候选/零保留/零删除/零改写/不下降/不入 D）；(7) 含写入型 cleanup/apply 清理夹具（init cleanup 与 migrate apply 后目录 symlink 前缀 manifest 条目仍保留，已存在目录/FIFO 的 manifest 条目保留，真实目录下已移除渲染条目的 stale 条目被清理，removed 产品 agent 目录不存在（前缀非真实目录）的 stale 条目保守保留）。

```bash
PYTHONPATH=src bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "agent_dir_symlink_lexical_and_no_descent or manifest_priority_and_hash_gate or unregistered_agent_render_roster_and_patterns" --serial
```

**期望（route (b)，钉住于 `test_legacy_cleanup_boundaries_contract.py`）**：目录本身 symlink 指向 `.specify/agents` → `removed-legacy-agent-symlink`，指向 `.specify/agents-other`/项目外/不可读 → `symlink-target-mismatch` 且零下降、其前缀 manifest 条目零候选零处置（写入型 stale 清理跳过该前缀条目，无论链接保留或已被 `unlink`，条目保留在 manifest、目标文件零删除/改写）；祖先段为 symlink（如 `.claude` 指向工作区内/外目录）的路径及子树零候选/零保留/零删除/零改写/不下降/不入 D；目标规范化对绝对与相对目标统一 `abspath`+`normpath`（绝对路径 `normpath` 折叠 `.`/`..`/重复 `/`）；真实目录内有 manifest 哈希相符 → `removed-rendered-agent`，哈希不符/缺 sha → `manifest-hash-mismatch`（即使 slug 在名册），manifest 命中项为 symlink/目录/FIFO/设备 → `wrong-type` 且其 manifest 条目保留（`lstat` 存在即非 stale，不清理）；无合法 manifest 条目且非非法键词法靶向的子 symlink 指向 `.specify/agents` 内（含悬空）→ `removed-legacy-agent-symlink`；同前提下普通文件按目录后缀一次剥离且 slug ∈ 28 名册 → `removed-unregistered-agent-render`，自定义/名称不符/错误目录后缀 → `unregistered-agent-slug`；同前提下真实子目录 → `wrong-type`；全部记录按 `(path, kind)` / `(path, reason)` 升序且同路径互斥；若 render manifest 含非法键且其 POSIX `/` 词法规范化后指向某直接子项，则在无合法 manifest 条目时该子项不进入候选/保留、不被删除或归档（非法键走 `rejected:`/refuse 通道）；同一直接子项同时有合法键与非法键时合法命中优先（如哈希相符→`removed-rendered-agent`），非法键仍走 `rejected:`/refuse 通道。
**Teardown**：pytest `tmp_path` 自动清理（S-10 无残留）。

## S-3 — `.claudeignore` / `.copilotignore` 摘要族（route (b)）

**前提**：(1) 同上测试文件与夹具；(2) 夹具分别写入四摘要原样内容（夹具常量 `RETIRED_CLAUDEIGNORE_CONTENT` 等）与改内容/错族/symlink/目录样本；(3) 夹具创建 `.specify/instructions.md` 作为参考。

```bash
PYTHONPATH=src bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "ignore_digest_families" --serial
```

**期望（route (b)）**：两族四摘要普通文件 → `removed-ignore-file`；普通文件改内容 → `digest-mismatch`；symlink/目录 → `wrong-type`；`.claudeignore` 写入 copilotignore 摘要（或反之）不多匹配、按本族 `digest-mismatch`；四摘要字面量均位于 `OBSOLETE-ASSET-REGISTRY` 授权区。
**Teardown**：pytest `tmp_path` 自动清理。

## S-4 — 普通文件指令别名与 skills 别名边界（route (b)）

**前提**：(1) 同上夹具；(2) 夹具写入四条指令别名的普通文件（字节等于/不等于 `.specify/instructions.md`、参考缺失/为 symlink/不可读、目录形态）；(3) 三组 skills 别名为真实目录/普通文件的样本。

```bash
PYTHONPATH=src bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "plain_file_instruction_alias_byte_gate or skills_alias_non_symlink_preserved" --serial
```

**期望（route (b)）**：字节全等 → `removed-compat-alias-file`；字节不等、参考缺失/symlink/目录/不可读、别名读取失败 → `digest-mismatch`；别名目录 → `wrong-type`；既有七条 symlink 正确/错误/悬空目标行为不变；三组 skills 非 symlink 形态一律 `wrong-type` 保留且目录内容哈希不变。
**Teardown**：pytest `tmp_path` 自动清理。

## S-5 — 清理后空目录 prune 到 removed 产品根（route (b)）

**前提**：(1) 三组夹具均由 `tests/fixtures/ai_tools_support.py` 在 pytest `tmp_path` 构造：夹具 A 在 `.claude/commands`、`.claude/agents`、`.github/prompts`、`.opencode/command` 只放可处置 legacy 候选，并含根级 `CLAUDE.md`/`.claudeignore`/`.copilotignore` 候选与一个预先存在的无关空目录；夹具 B 在候选之外另含 `.claude/settings.local.json`、用户文件、`.qoder/`、`.dsh/`；夹具 C 构造普通空祖先链并以测试内 monkeypatch 令 `os.rmdir` 仅对该目标祖先抛 `OSError` 以确定性演练 `rmdir` 失败（不得把目标目录自身设为只读——POSIX `rmdir` 权限取决于父目录而非目标目录自身；若改用父目录只读变体须在 teardown 恢复写权限）；(2) init 清理经 `cleanup_obsolete_framework_assets(root, key)` 调用；migrate 经 CLI 或 `_migrate_plan_and_run` 调用；(3) 断言运行前后树快照与 monkeypatch/权限复原。

```bash
PYTHONPATH=src bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "empty_ancestor_prune_to_product_root or product_root_prune_boundaries_and_failure_stop" --serial
```

**期望（route (b)）**：夹具 A 中空祖先与空产品根（`.claude`/`.github`/`.opencode`）满足逐目录判据时 MUST 自底向上被移除（含共享产品根 `.claude`：其在 `.claude/commands` 与 `.claude/agents` 两个更深祖先均移除后被评估移除），根级候选移除后项目根不被 prune，预先存在的无关空目录保留；夹具 B 中 `.claude`（因 `settings.local.json`）、任何非空产品根、用户文件、`.qoder/`、`.dsh/`、`.specify/archive/migrate/<run-id>/` 全部保留，prune 在非空层跳过并保留；夹具 C 中注入的 `os.rmdir` `OSError` 使目标祖先保留目录且不递归强制，仅跳过该目录，D 中其它目录照常成功；祖先段为 symlink 的目录不入 D、不评估、零删除；写入型 manifest 清理先于 prune（真实目录前缀下已移除渲染条目的 stale 条目被清理，目录 symlink 前缀条目零处置保留，removed 产品 agent 目录不存在（前缀非真实目录）的 stale 条目保守保留在 manifest）。
**Teardown**：pytest `tmp_path` 自动清理。

## S-6 — migrate dry-run 零写入与 apply archive-first（route (b)）

**前提**：(1) 实现后的 CLI 或 `PYTHONPATH=src` 可导入 `specify_cli.app`（Typer 入口），由契约测试经 `typer.testing.CliRunner` 调用 `specify migrate --workspace <tmp> --format json`（dry-run）与 `specify migrate --workspace <tmp> --apply --format json`；(2) 夹具由 `tests/fixtures/ai_tools_support.py` 在 pytest `tmp_path` 构造完整工作区（含 `.specify/instructions.md`、`.claude/commands/speckit.plan.md`、`.claudeignore` 摘要内容、`CLAUDE.md` symlink → `.specify/instructions.md`、`.github/agents/reporter.agent.md` 未登记普通文件、`.opencode/agents/reporter.md` 未登记普通文件、保留项 `.claude/agents/edited.md` 哈希不符与 `.claude/commands/my-custom.md` 用户文件）；(3) 以树快照比较 dry-run 前后状态。

```bash
PYTHONPATH=src bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "migrate_dry_run_zero_write_and_apply_prunes" --serial
```

**期望（route (b)，钉住于 `test_legacy_cleanup_boundaries_contract.py::test_migrate_dry_run_zero_write_and_apply_prunes`）**：dry-run `outcome=planned`、退出 1、工作区树快照零差异、无 prune、无 receipt 文件；apply 退出 0/`applied`，legacy 项 `status=done` 且有 `archiveTo` 指向 `.specify/archive/migrate/<run-id>/...`、原件原位已删、空祖先/空产品根已 prune（`.github` 与 `.opencode` 移除；`.claude/commands/my-custom.md` 仍存在故 `.claude/commands` 与 `.claude` 保留、`.claude/agents/edited.md` 保留故 `.claude/agents` 保留），保留项在 `notes` 以 `legacy-preserved: <path> (<reason>)` 非阻塞点名，归档目录完整。
**Teardown**：pytest `tmp_path` 自动清理（S-10 无残留）。

## S-7 — 保留项上报、闭集 reason 与排序（route (b)）

**前提**：(1) 夹具同时含 manifest 哈希不符、自定义 slug、错误名称模式、内容不符 ignore/别名、错误 symlink 目标、目录形态冲突，以及一个 render manifest 非法键（如含 `..` 的键；若该键经词法规范化指向某一真实 removed 产品 agent 目录的直接子项且该子项无合法 manifest 条目，则该子项须被保护：不进入候选/保留、不被删除/归档；同一直接子项若另有合法 manifest 条目命中，合法命中优先）；(2) 分别经 init 路径（`copy_local_templates(..., summary=summary)` 线程化 `InitializationResultSummary` 或等价 init 入口）与 migrate dry-run 调用；(3) 两个子用例：仅保留项（无候选、无非法键）与保留项 + 可处置候选（+ 可选非法键）。

```bash
PYTHONPATH=src bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "preserved_reasons_and_reporting" --serial
```

**期望（route (b)）**：每个保留项以 `{path, reason}` 出现且 `reason` ∈ 五值闭集；init 路径的 `summary.preserved` 含 `"<path> (<reason>)"`、终端输出同形；migrate plan 与 receipt `notes` 含 `"legacy-preserved: <path> (<reason>)"`；按 `(path, reason)` 升序；同路径至多一条；保留项本身不置 blocked/refuse（仅有保留项且无候选时 dry-run 为 `clean`/退出 0；有可处置候选的 dry-run 为 `planned`/退出 1）；render manifest 非法键只在 `rejected:` / `refuse` 通道出现且不计入保留计数（其词法靶向的直接子项在无合法 manifest 条目时不进入候选/保留、不被删除或归档，同一直接子项若另有合法 manifest 条目命中则合法命中优先；写入型 cleanup/apply 仅移除词法靶向不能形成既存工作区路径的非法键条目，靶向存在的非法键条目与目标子项保留）（含非法键时 dry-run 至少 `planned`/退出 1，apply 后 `blocked`/退出 3 属既有非法键通道，非保留项所致；若非法键被保留在 manifest（词法靶向既存路径），重复 apply 仍维持 `blocked`/退出 3、零变化且 refuse 集合稳定）。
**Teardown**：pytest `tmp_path` 自动清理。

## S-8 — 同源决策、去重与幂等（route (b)）

**前提**：(1) 同一夹具分别交给 `cleanup_obsolete_framework_assets` 与 `_migrate_obsolete_decisions`（多 detected surfaces）；(2) migrate dry-run/apply 后再次 dry-run 与再跑 init cleanup；(3) dry-run 零写入断言由 S-6 的迁移用例覆盖。

```bash
PYTHONPATH=src bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_boundaries_contract.py \
  -k "init_migrate_same_source_and_surface_union or init_and_migrate_idempotence" --serial
```

**期望（route (b)）**：init 与 migrate 的可处置候选 `{path, kind}` 集合逐项相等；migrate 多 surface 结果按路径去重且 sorted；apply 后再次 dry-run 无 legacy 候选条目（被保留非法键 refuse 项按 C-15 持续出现、集合稳定）；二次 init/migrate 无候选、无树变化；无 refused/blocked/failed 项的已收敛工作区退出成功，含被保留的非法 manifest 键 refuse 项时 migrate `--apply` 维持 `blocked`（exit 3）、零树变化且 refuse 与保留上报稳定（幂等读数）。
**Teardown**：pytest `tmp_path` 自动清理。

## S-9 — 单源守卫、变异演练与历史只读（route (a) + (b)）

**前提**：(1) 单源守卫文件 `tests/contract/test_legacy_cleanup_single_source_guard_contract.py` 落盘；(2) 本阶段只读命令可执行。

```bash
python3 - <<'PY'
import subprocess
out = subprocess.run(
    ["git", "diff", "--name-only", "4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c", "--",
     ".specify/specs/138-agent-support-rebalance/requirements.md"],
    capture_output=True, text=True, check=True)
print("138_diff_lines=%d" % len(out.stdout.strip().splitlines()))
PY
PYTHONPATH=src bash .specify/scripts/bash/run-tests.sh \
  tests/contract/test_legacy_cleanup_single_source_guard_contract.py --serial
```

**期望**：`138_diff_lines=0`（route (a)，已执行并记入 `test-evidence/plan-gates.txt`）；单源守卫测试全绿且变异演练（在临时副本的生产源码向授权区外注入第二份名册/摘要清单或删一个 slug；测试 guard pin 与 dated snapshot 不计为第二份清单）使守卫转红、复原后转绿（route (b)，钉住于该测试文件；不得修改真实源树）。
**Teardown**：无（只读；变异在临时副本中进行并清理）。

## S-10 — 临时根统一清理（teardown-only；route (a) 只读核对已执行）

**前提**：本阶段未创建 `.specify/.tmp/qs-140-*` 夹具；实现/手工场景结束后执行清理。route (a) 只读核对命令不修改任何文件。

```bash
ls -d .specify/.tmp/qs-140-* 2>/dev/null | wc -l
```

**期望（route (a) 实测读数）**：输出 `0`（无残留临时目录；`plan-gates.txt` 记录同读数）。**Teardown**：在实现/手工场景结束后执行 `rm -rf .specify/.tmp/qs-140-*`（清理动作本身非只读，仅在 teardown 时运行）。
