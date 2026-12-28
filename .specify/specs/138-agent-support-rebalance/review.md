# SDD 评审报告：138-agent-support-rebalance（Agent Support Rebalance / 代理支持集再平衡）— round 2（复评）

REVIEW_BASE=db03723945320b464095f87d82b246b4b2451c6f
REVIEW_HEAD=050b7c23a8c20610fb6d56ced1cb0af3f2089a6e

> **Audience**: spec-kit framework maintainers.
> **Purpose**: 本报告为 `/speckit.review` 的四段评审（过程 → 制品 → 实现 → 代码）与 Acceptance Reality Check（ARC，非第五段）的产出。评审区间 `REVIEW_BASE=db03723945320b464095f87d82b246b4b2451c6f`（commit `db0372394`，不变）→ `REVIEW_HEAD=050b7c23a8c20610fb6d56ced1cb0af3f2089a6e`（commit `050b7c23a`，review-repair-r1 修复提交）。**声明式区间推进**：round 1 的 `REVIEW_HEAD=8fa0823bd7fce9ac8c087cff47d00a51c581429e` 已被修复提交 `050b7c23a` 的超集 delta 取代（非静默漂移）；修复重检子区间 = `1efecc35e36254d111a3dbe4db1c0dbdc633db16..050b7c23a8c20610fb6d56ced1cb0af3f2089a6e`（9 files，+616/-12）。区间内记录/评审提交 `1eed00b0a`（U4 implement 记录）、`8fa0823bd`（implement integrate / round 1 基准头）、`1efecc35e`（review round 1 产物）、`050b7c23a`（review-repair-r1 修复提交）按既有外推口径记录。
>
> **Round 1 superseded verdict（历史块）**：日期 2026-12-24，提交 `1efecc35e`，结论 **blocked / `blocking-unresolved`**；四段分列——process **pass**（P0 0 / P1 6 / P2 5）、artifact **pass**（373/373）、implementation **pass**（59 passed smoke，scope/regression pass）、code segment **blocked**（1 blocking + 2 important + 1 suggestion + 2 praise；`report --summary` `gate=deny`；493 changed / 151 judged / 342 skipped `generated` / 0 gap）；ARC 迁移前 `accept` / `agree`（claimed `Implemented`，final_path 7/7）；`Implemented → Ready for Review` **refused**——条件 (c) 唯一不成立（code blocking 1 条），两载体保持 `Implemented`（Total Features 132）。**该 verdict 已被修复提交 `050b7c23a` 取代**；round 1 原文保留于 git 历史（`git show 1efecc35e:.specify/specs/138-agent-support-rebalance/review.md`），round 1 代码段记录已轮转为 `code-review-20261224T085145Z.md`（sha256 `d5c024879b28b0ced54c930d5837dad5fbf7e43b43607df33117b020b04a8c96`，与 `git show 050b7c23a:.specify/specs/138-agent-support-rebalance/code-review.md` 逐字节一致）。
>
> **本评审结论：PASS（四段分列、不合并、不折算）。** 过程段 `pass`（P0 0 / P1 6 / P2 8——round-1 F1–F11 维持 + 新增 F12–F14 P2）；制品段 `pass`（期望集 373/373 required-present，195/195 声明删除成员确认缺席；0 新发现）；实现段 `pass`（0 开放发现；539 changed files 全在 EAS/spec-subtree/wrap-up 允许集；定向 26 模块 250 passed / 5 failed 全 ∈ 冻结基线 286，`comm -13` 新失败 0；smoke 复跑 62 passed rc 0）；代码段 **`not-evaluated`**（非结论；`gate=allow`、`blocking_entries=0`；receipt 539 changed / 154 judged / 385 skipped `generated` / 0 gap；blocking 0 / important 3 / suggestion 2 / nitpick 0 / question 0 / praise 3；round-1 的 1 blocking + 2 important 全部 **resolved**；3 条新 important 已逐条回应）。ARC 迁移前 `accept` / `agree`（claimed `Implemented`，`final_path` pass 7 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 7）。**`Implemented → Ready for Review` 迁移判定：四条件全真 → executed**；两载体同趟翻转，`Total Features` 保持 132；迁移后 ARC 复跑 `accept` / `agree`（claimed `Ready for Review`）。四段与 ARC 的检测/核验由不带实现作者上下文的 fresh-context 只读子代理执行；新代码 blocking 声明经独立只读验证子代理裁定为 `downgrade(important)`，未阻断本轮 gate。

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 138 |
| Requirement Key | `138-agent-support-rebalance` |
| Requirement Name | Agent Support Rebalance（代理支持集再平衡） |
| Related Feature | 138 Agent Support Rebalance（代理支持集再平衡） |
| Repository | `spec-kit`（worktree 目录 `138-agent-support-rebalance`） |
| Repository URL | `git@github.com:cloud-native-ai/spec-kit.git`（`github` remote）；`origin` 为上游 `git@github.com:github/spec-kit.git`，不持有本线提交 |
| Reachability of COMMIT_SHA | UNRESOLVABLE：`git branch -r --contains HEAD` 为空（未 push），且全部 remote 为 SSH-only，无法渲染 `blob/` URL；引用使用绝对路径与 `git show <sha>:<path>` |
| Branch | `138-agent-support-rebalance` |
| Commit SHA | `050b7c23a8c20610fb6d56ced1cb0af3f2089a6e`（short: `050b7c23a`） |
| Repo Root (absolute) | `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/138-agent-support-rebalance` |
| Review Date | 2026-12-24 |
| Reviewer (Agent) | Qoder（unattended SDD loop driver，review stage，round 2） |
| Environment | Linux 5.10.134-15.2.al8.x86_64；GNU bash 4.4.20；CPython 3.11.11；pytest 8.4.2 with xdist |
| spec-kit Source Snapshot | this repository @ `050b7c23a`；`pyproject.toml` `version = "0.0.22"` |
| Round-1 report / code record | `git show 1efecc35e:.specify/specs/138-agent-support-rebalance/review.md`；`code-review-20261224T085145Z.md`（轮转归档） |
| Round-2 code record | `.specify/specs/138-agent-support-rebalance/code-review.md` |

### Artifact Inventory

| Artifact | Lines | Absolute Path | One-line Summary |
|----------|------:|---------------|-------------------|
| requirements.md | 386 | `.specify/specs/138-agent-support-rebalance/requirements.md` | 22 FR / 11 SC / 48 条款 / EP-001…EP-006；round 2 未改 |
| plan.md | 799 | `.specify/specs/138-agent-support-rebalance/plan.md` | EAS 403 成员快照（sha256 `a366a9b9…`）；round 2 未改 |
| tasks.md | 836 | `.specify/specs/138-agent-support-rebalance/tasks.md` | 68 任务全 `[x]`、0 open/deferred；round 2 未改 |
| verification.md | 170 | `.specify/specs/138-agent-support-rebalance/verification.md` | SC-001…SC-011 pass；smoke 三键；GATE-1…GATE-6 PASS；HARD_GATE_BASE/END；round 2 未改 |
| data-model.md / quickstart.md / research.md / feature-ref.md | 229 / 296 / 249 / 240 | `.specify/specs/138-agent-support-rebalance/` | 设计/演练/调研/追溯制品；round 2 未改 |
| contracts/ + checklists/ + notes/ + checkpoints/ | 目录 | `.specify/specs/138-agent-support-rebalance/` | 48 条款契约、2 checklist、3 notes、7 checkpoint；round 2 未改 |
| test-evidence/ | 目录 | `.specify/specs/138-agent-support-rebalance/test-evidence/` | 既有 implement 证据 + repair 证据 + round-1 `review-*` + round-2 `review2-*` |
| code-review.md (round 2) | 2121 | `.specify/specs/138-agent-support-rebalance/code-review.md` | round-2 代码段记录（8 notes + provenance/重要回应 + coverage receipt 539/154/385/0） |
| code-review-20261224T085145Z.md | 1901 | `.specify/specs/138-agent-support-rebalance/code-review-20261224T085145Z.md` | 轮转归档的 round-1 代码段记录（1 blocking / 2 important / 1 suggestion / 2 praise） |

## 1. Process Execution Timeline

Round 1 时间线（事件 1–7）由 `git show 1efecc35e:.specify/specs/138-agent-support-rebalance/review.md` § 1 引用携带；本轮新增事件：

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 8 | U4 implement records：115 读数、HARD_GATE_END_SHA 重写为 close-out B、checkpoint 07 | `1eed00b0a`（7 files：`verification.md`、`implement.jsonl`、`driver-u4-implement-115.json`、`u4-rerun.json`、`implement-u4-115-guard*.txt`、`checkpoints/07-implement.md`） | 记录级偏差见 F12（U4 行 `row_type` 非 `stage-status`） |
| 9 | Review round 1：四段 + ARC 结论 blocked（1 blocking + 2 important），迁移 refused | `1efecc35e`（39 files：review.md、code-review.md、review-* 证据、review.jsonl、Wrap-up 记录） | 按设计 halted（code blocking 1 条） |
| 10 | review-repair-r1：关闭 1 blocking + 2 important（manifest 路径遍历、DSH description、surface-interface DSH bundle） | `050b7c23a`（9 files，+616/-12；7 EAS 成员 + 2 spec-subtree 证据；镜像同步；无 `.bak`；无保护面改动） | 修复提示词含「全绿」与基线失败矛盾（F13）；U4 无证据指针的 driver 复跑声明（F14） |
| 11 | **Review round 2（本次）**：四段增量 + ARC + 迁移；区间 `db0372394..050b7c23a`（539 files）；定向 26 模块 `comm -13` 新失败 0；smoke 62 passed；ARC accept/agree；两载体 Implemented → Ready for Review | 本文件；`code-review.md`；`test-evidence/review2-*`；`review.jsonl`；`review-r1.jsonl`；`review2-arc-postmigration.json` | 无（按 brief 执行；round-1 已知发现维持，新增 P2 见 §3） |

## 2. Findings Summary

Counts below are the **process segment's** findings (§3), in the process skill's `P0`/`P1`/`P2` family. The artifact and implementation segments carry their own rows in §2.2/§2.3 (0 open each); the code segment uses its own six-level family and appears only in §2.1.

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 6 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 8 | Quality-of-life. Compounding gains across many specs. |

P0 = 0（四段与 ARC 均未提出 P0；独立 P0 验证波空满足）。P1 = 过程段 6（round-1 F1–F6 全部维持：F1 verifier-dispatch 行缺失、F2 `model: auto` 派发失败、F3 watch 窗口被 deadline+grace 拉长、F4 无 `worktree_path` 误判 DEAD、F5 47 条 analyze open M/L 无消费载体、F6 脚手架固定编号推导/切分支）。P2 = 过程段 8（round-1 F7–F11 维持 5 条 + 本轮新增 F12–F14 3 条：U4/115 行形态漂移、修复提示词「全绿」矛盾、driver 复跑读数无证据指针）。制品段 0、实现段 0。四段发现保持分列，不折算、不合并。代码段另用其自己的六级家族（blocking 0 / important 3 / suggestion 2 / nitpick 0 / question 0 / praise 3），不进入本表（见 §2.1 与 `code-review.md`）。

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 1 |
| Automation / Scripts | 6 |
| Workflow | 3 |
| Documentation | 4 |

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `db03723945320b464095f87d82b246b4b2451c6f` | `git-delta-review.sh base --spec .specify/specs/138-agent-support-rebalance --since db0372394 --head 050b7c23a --json`（`base_source=explicit`；`test-evidence/review2-base.txt`） |
| Head commit | `050b7c23a8c20610fb6d56ced1cb0af3f2089a6e` | 声明的 `REVIEW_HEAD`（运行开始固定；替代 round 1 的 `8fa0823bd`） |
| Base source | `explicit` | `base` 子命令输出 |
| Renderer mode | `renderer: text` | 代码段记录头标记（非交互 agent 调用，文本模式） |
| Changed / judged / skipped / gap files | `539` / `154` / `385` / `0` | 代码段记录 `<!-- coverage-receipt -->` 块逐字段抄录（`test-evidence/review2-receipt-output.txt`；不重算）；385 个机器生成/镜像/记录/证据文件以法定理由 `generated` 跳过（不计覆盖信用），其余 154 个实质代码/测试/文档/决策文件判读 |
| Segment verdict | `not-evaluated` | 回执：`blocking_entries=0`、`gap_files=0`、`skipped_files=385`（>0 → `not-evaluated`；skips 不计覆盖信用；非结论已披露且不阻断迁移） |
| Gate verdict | `allow` | `report --summary --file .specify/specs/138-agent-support-rebalance/code-review.md` 退出码 `0`：blocking 0 / important 3 / suggestion 2 / nitpick 0 / question 0 / praise 3；`gate=allow`（`test-evidence/review2-report-output.txt` / `review2-report-json.txt`） |
| Reason, when one applies | `not-evaluated`：539 changed files 中 385 个以法定理由 `generated` 跳过（机器生成工具副本 `.claude/*`、`.github/*`、`.opencode/*`、`.qoder/{agents,commands}/*` 与镜像 `.specify/{scripts,shared,skills,templates}/*`；记录类 `.specify/{exec-quant,feedback,retention,session}/*` 与 `test-evidence/*`、`baseline-failed.txt`、`coverage-baseline.txt`）；`triage=run`（`review2-triage.txt`）；`capture: skipped hat=framework basis=root owns framework source directories`（`review2-capture-output.txt`）；round-1 的 1 blocking + 2 important 全部闭合；3 条新 important 已逐条回应；无 blocking | 回执逐文件裁决；`triage` / `capture` 输出 |
| Uncommitted scope | 回执时点 14 个未提交路径（round-2 评审自身产物：`test-evidence/review2-{arc-output.txt,arc.json,base.txt,code-notes.txt,code-start.txt,mirrors.txt,new-failures.txt,receipt-output.txt,smoke.rc,smoke.txt,targeted-failed.txt,targeted.rc,targeted.txt,triage.txt}`；其后写出的 selection/scope/report/capture/wrapup/Wrap-up 记录同属本轮产物，位于 base..head 之外）；已披露、不据此下结论 | 回执 `uncommitted_scope=14`；同句在 `code-review.md` |
| Record | `.specify/specs/138-agent-support-rebalance/code-review.md` | 非交互路径（base / triage=run / start / 8 notes / receipt / report / capture） |
| Archive | `.specify/specs/138-agent-support-rebalance/code-review-20261224T085145Z.md`（sha256 `d5c02487…`，与 `git show 050b7c23a:.../code-review.md` 逐字节一致） | `start` 轮转；`test-evidence/review2-code-start.txt` |

**Round 1 代码段发现闭合（本轮 fresh-context 独立复验）**：

1. **BLOCKING（`src/specify_cli/__init__.py:2367`）→ resolved**：统一校验对 `_manifest_key_rejection_reason` / `_workspace_target_rejection` / `_workspace_confined_target`（`src/specify_cli/__init__.py:2308-2350`）拒绝非字符串、空串、NUL、反斜杠、绝对/盘符路径、空段/`.`/`..` 段，并要求父目录解析后位于工作区根内；应用于 `_is_legacy_rendered_agent_path`（:2353）、`_enumerate_legacy_asset_decisions` manifest loop（:2424）、`_prune_stale_legacy_render_manifest`（:2542）、`cleanup_obsolete_framework_assets` 逐 decision 复验与拒绝项报告（:2589-2633）、`_migrate_obsolete_decisions`/`_migrate_obsolete_items` 过滤（:4074/:4085）、`_migrate_plan_migration_residue` 的 `invalid-manifest-path` refuse 项（:4459-4470）、`_migrate_archive_target` key/run_id 校验与 resolved archive-root 边界（:4907-4935）、`_migrate_archive_object` 源路径 containment（:4938-4943）、`_migrate_execute_item` ValueError 处理（:5280）。独立探针确认 `.claude/agents/../../../../outside` 及绝对/盘符/反斜杠/空段/`.`/NUL/非字符串 key 被确定性拒绝，工作区外哨兵文件哈希不变，migrate dry-run 零写、apply 以 `invalid-manifest-path` refuse 并阻断，合法 manifest 键 cleanup/migrate 正路径不退化；新测试断言真实副作用（若回退修复会删除哨兵文件或破坏归档拒绝）。修复范围内无残余 blocking。
2. **IMPORTANT ①（`src/specify_cli/__init__.py:1847`）→ resolved**：`frontmatter_description` 先取 `_frontmatter_scalar(fm, "short-description")`、回退 `_frontmatter_scalar(fm, "description")`、两者皆缺才 raise（:1845-1855；FR-008 / SC-004 / CL-01）；新增 `test_dsh_short_description_only_template_renders` 覆盖仅 `short-description` 夹具，既有 missing-both 拒绝测试保留。
3. **IMPORTANT ②（`scripts/python/surface-interface-check.py:77`）→ resolved**：`TOOL_BUNDLE_DIRS = ((".dsh/skills", "SKILL.md"),)`（:85-87）枚举 `speckit-*/SKILL.md` bundle 并加入 client-install roots（:376-387）；`_marker_window`（:313-328）在前置 YAML frontmatter 之后定位 generated marker、平文件保留前 5 行窗口；FR-008 边界保持（DSH `SKILL.md` 仍恰三字段 frontmatter，分类 token 仅在注释 marker）；镜像 `.specify/scripts/python/surface-interface-check.py` 逐字节一致，`sync-mirrors.py --check` / `regen-command-copies.py --check` 均 rc 0；新增枚举/分歧/缺失 token 测试断言真实行为。

**本轮新发现（3 important + 2 suggestion；0 blocking）**：详见 `code-review.md`。

- **important 1** — `src/specify_cli/__init__.py:697`（`render_agents_for_tool`）：仍以原始 manifest key 做前缀检查后直接 `stale = project_path / rel_path` 并 `unlink()`/`_backup()`；`.qoder/agents/../../../../outside` 可删除工作区外文件（匹配 sha 时直接删，不匹配时备份后删），`render-agents --ai qodercli` 与 `init --ai qodercli` 可达。fresh 评审者报为 blocking，**独立只读验证者裁定 `downgrade(important)`**：缺陷真实且已复现，但该循环行与基线 `db0372394` 逐字节相同（feature 040 `5b3773f89`/`e4ab56ae3`），本特性 delta 未触及（仅同函数另两处 hunk），不属本特性 delta 的 blocking。**回应**：同意，修复方向为在 stale join 前复用 `_workspace_target_rejection` 校验 `previous_entries`/`carried_entries`；本轮为只读评审写面，不修，记录为后续有界修复项；不阻断迁移。
- **important 2** — `src/specify_cli/__init__.py:4921`（`_migrate_archive_target`）：只校验 target 相对 `resolved_root`，未校验 `archive_root.resolve()` 位于 workspace 内；`.specify/archive` 为指向工作区外的符号链接时 `migrate --apply` 将合法文件移出工作区（fresh 评审者复现）。**回应**：同意，在 `_migrate_archive_target` 增加 `archive_root.resolve()` 位于 `Path(workspace).resolve()` 内的断言；本轮只读不修，非 manifest key 遍历，记录为后续有界修复项；不阻断迁移。
- **important 3** — `src/specify_cli/__init__.py:4977`/`:4996`/`:2712`（`_migrate_write_copy` / `_migrate_execute_relocate` / `migrate_flat_internal_skills`）：relocate/write 目标缺少 workspace containment，父目录符号链接（`.specify/templates`、`.specify/skills/internal`）可使写出/移出工作区（fresh 评审者复现 22 文件写出、`archive-session` 移出）；原语为基线预存、修复未触及。**回应**：同意，在 planner/executor 对 `item.target`、`_relocate_to`、`internal_dir/flat.name` 父路径应用 `_workspace_target_rejection`；本轮只读不修，记录为后续有界修复项；不阻断迁移。
- **suggestion 1** — `scripts/bash/generate-instructions.sh:148`：round-1 建议沿续（`tools-utils.py` 存在性守卫在 T041/T052/FR-014 声明别名面之外），round 1 有意不修，round 2 无回归。
- **suggestion 2** — `tests/contract/test_legacy_asset_cleanup_contract.py:571`：traversal 夹具仅覆盖 `.claude/.../..` key；建议补 absolute/drive/backslash/NUL/symlink-parent 用例及 `render_agents_for_tool`/archive-root/relocate 守卫（随上述 important 修复）。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 373 required-present 成员（与 round 1 相同：EAS 403 中 required-present 208 成员 = 10 standard-spec + 301 feature-delivery + 90 pinned-test + 2 lifecycle，其中 195 个 declared-deletion 成员按设计缺席；另 165 个 tracked 非 EAS 规格闭包叶片文件；round-2 新增的 repair 证据与 review 产物为记录类，不扩大期望集） | `plan.md` § Project Structure / § Expected Artifact Set；`test-evidence/eas-snapshot-2839deb8e.txt`（403 成员，recomputed sha256 `a366a9b9…`）；review-feature-quality § Segment A |
| Coverage line | `373 / 373` required-present — missing: none（另 195 / 195 declared-deletion 成员确认缺席） | fresh-context 只读制品段子代理独立复核 |
| Missing members | none | — |
| Segment verdict | `pass` | 增量复评：修复 delta 9 文件 = 7 EAS 成员 + 2 spec-subtree 证据（`review-repair-r1-{suite,summary}`），undeclared 0、无 `.bak`/`.orig`/`.backup`；受保护制品（requirements/plan/contracts/tasks/verification/review/code-review/journal/两载体）修复提交零触碰；tasks 68 `[x]` / 0 open / 0 deferred；两载体 Implemented、Total Features 132（132 数据行）；SC final 7/7 `pass`、smoke 三键唯一且证据存在（59 passed，本轮复跑 62 passed rc 0）、GATE-1…GATE-6 与 T067 PASS、`B^==C=dc739dd32`、closure-verdict-rerun accept/Implemented/7/7、EAS sha 一致、镜像 rc 0、ARC 迁移前 accept/agree；修复/round-2 证据无占位符 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| none | — | — | — | 0 条新开放发现（round 1 artifact findings: none；round 1 pass maintained, no new） |

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `db03723945320b464095f87d82b246b4b2451c6f` | `git-delta-review.sh base`（`explicit`；`review2-base.txt`） |
| Head commit | `050b7c23a8c20610fb6d56ced1cb0af3f2089a6e` | 运行开始固定的 `REVIEW_HEAD` |
| Base source | `explicit` | `base` 子命令输出 |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_agent_support_set_contract.py tests/contract/test_deepseek_harness_contract.py tests/contract/test_qoder_family_render_contract.py tests/contract/test_legacy_asset_cleanup_contract.py --workers 4` | `verification.md:125` 逐字 |
| Smoke exit code | `0`（本评审复跑 62 passed in 12.05s；原记录 59 passed, `smoke_exit_code=0`；修复新增 3 测试） | `test-evidence/review2-smoke.txt` / `review2-smoke.rc`；`test-evidence/smoke-2026-12-24.txt`（存在非空，2850 B） |
| Smoke evidence path | `.specify/specs/138-agent-support-rebalance/test-evidence/smoke-2026-12-24.txt` | `verification.md:127` 唯一三键 |
| Scope and regression verdict | **范围 pass / 回归 pass**：区间 539 changed files（28 commits；`db0372394..050b7c23a`）全落在 EAS 成员 / 规格子树证据 / 阶段 wrap-up 记录 / 评审产物；8fa0823bd..050b7c23a 的 55 文件 = eas-member 8 + spec-subtree 34 + wrapup-record 13 + outside **0**；repair 子区间 9 文件 = 7 EAS + 2 spec-subtree；无 `.bak/.orig/.rej`；修复未触碰保护制品/任务行/两载体；tasks 68/68 `[x]`、0 open/deferred；两载体一致 `Implemented`（迁移前）；`HARD_GATE_BASE_SHA=9c5b6398f…`、`HARD_GATE_END_SHA=419b2db1b…`，`git rev-parse 419b2db1b^ == dc739dd32`（`B^==C`）；`closure-verdict.json` accept/Planned/7/7、`closure-verdict-rerun.json` accept/Implemented/7/7；镜像/命令副本 rc 0；ARC 迁移前 accept/agree 7/7。**回归**：定向 26 模块 `--workers 4` → rc 1，5 failed / 250 passed（`review2-targeted.txt`），5 名全 ∈ 冻结基线 286（`baseline-failed.txt`，sha256 `5fcf23e9…`），`LC_ALL=C comm -13` → **0 新失败**（`review2-new-failures.txt` 0 B）；修复 12 模块记录 152 passed / 1 failed baseline、new 0；smoke 复跑 62 passed rc 0。**正确性**：三项修复断言真实（见 §2.1）；合法 manifest cleanup/migrate 与 DSH/Qoder 渲染行为未退化；残余预存代码缺陷移交代码段（§2.1 important 1/3） | `test-evidence/review2-{base,triage,scope,targeted,targeted-failed,targeted.rc,new-failures,smoke,smoke.rc,mirrors,arc.json}.txt`；`verification.md`；`git diff --name-only db0372394..050b7c23a` |
| Segment verdict | `pass` | 正确性/范围/回归三判读成立；0 条本段开放发现（round 1 implementation pass maintained；fresh-context 只读实现段子代理独立判读；残余预存 manifest 遍历点归代码段 important，非本段新增实现缺陷） |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| none | — | — | — | 0 条新开放发现（round 1 implementation findings: none；round 1 pass maintained） |

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Ready for Review`（迁移后；迁移前读数为 `Implemented`，两载体当时一致） | `closure-acceptance-check.py` 读数（`test-evidence/review2-arc.json` 迁移前；`test-evidence/review2-arc-postmigration.json` 迁移后） |
| `final_path` record, copied verbatim (7/7) | pass 7 · blocked 0 · deferred 0 · partial 0 · fail 0 · unknown 0 · total 7 | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/138-agent-support-rebalance --repo . --json --json-out .specify/specs/138-agent-support-rebalance/test-evidence/review2-arc.json`（迁移前，退出 0；`review2-arc-output.txt`） |
| Comparison verdict | `agree`（迁移前：`accept` vs `Implemented`；迁移后：`accept` vs `Ready for Review`） | 检查器 `verdict=accept` 与 claim 一致 |
| Failed condition, on refusal | none（ARC 自身不拒绝；迁移四条件全真） | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：迁移前 `review2-arc.json`：`verdict=accept`、`claimed_status=Implemented`、`reasons=[]`、`waived=[]`、`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）、`tasks` 68 closed / 0 deferred / 0 in_progress / 0 open、`smoke.records=1`（`exit_code=0`，`evidence_exists=true`）、`flow_class=execution`、`final_path` pass 7 / total 7。迁移后复跑：`verdict=accept`、`claimed_status=Ready for Review`、同一 `final_path` 7/7、comparison `agree`（`review2-arc-postmigration.json`）。`final` 路径 7 条 = SC-001…SC-007（全 `pass`）；SC-008…SC-011 为 supporting（全 `pass`，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次，位于四段与 ARC 之后）**：四条件合取——(a) tasks 0 个 `[~]`/`[ ]`/`[>`（68 `[x]`）**成立**；(b) 评审证据已产出（round-2 `review.md` + `code-review.md` + `test-evidence/review2-*` + `review.jsonl` E3 行）**成立**；(c) round-2 `code-review.md` 无 `blocking`（`report --summary --file` exit 0、`blocking_entries=0`、`gate=allow`）**成立**；(d) `final` 路径无 blocked/deferred/fail（SC-001…SC-007 = 7/7 `pass`，`waived=[]`）**成立**。四条件全真且 ARC `accept`/`agree` → 按 brief **迁移 executed**：同趟将两载体 `Implemented → Ready for Review`（`.specify/features.md` 138 数据行 Status 与 `.specify/features/138-agent-support-rebalance.md` `**Status**`；`Total Features` 保持 132，其他行不动；detail 追加 Status Tracking 行），复跑 ARC 得 `review2-arc-postmigration.json`（claimed `Ready for Review` → `agree`）；「上一等级验证」留痕见本 § 与 `review2-arc-postmigration-output.txt`。

## Run Record — targeted tests, status transition, records

- **Review interval**: `REVIEW_BASE=db03723945320b464095f87d82b246b4b2451c6f`（不变）；`REVIEW_HEAD=050b7c23a8c20610fb6d56ced1cb0af3f2089a6e`（替代 round 1 的 `8fa0823bd`）；539 changed files（147 A / 195 D / 197 M，28 commits）；修复重检子区间 `1efecc35e..050b7c23a`（9 files，+616/-12）。
- **定向测试（round 2，`targeted-set-v1`，stage_base=db0372394，26 模块，`--workers 4`）**：命令见 `test-evidence/review.jsonl` E3 行 / `review2-selection.txt`（`review2-selected-paths.txt` 26 项）；`rc=1`；`5 failed, 250 passed in 7.58s`（255 collected，0 skipped）；失败名 `review2-targeted-failed.txt`（5）；冻结基线 `baseline-failed.txt`（286 名，sha256 `5fcf23e9…`）；5 名逐条 `grep -Fx` ∈ 基线，`LC_ALL=C sort -u` 后 `comm -13` → **0 行**（`review2-new-failures.txt` 0 B）；未跑全量（closure 槽位归 driver U6）。
- **Smoke 复跑**：4 新守卫 `--workers 4` → `62 passed in 12.05s`，rc 0（`review2-smoke.txt` / `review2-smoke.rc`），与 `verification.md:125-127` 三键一致（`smoke_exit_code=0`，`smoke-2026-12-24.txt` 存在非空）。
- **Mirrors**：`python3 .specify/scripts/python/sync-mirrors.py --check` rc 0；`python3 scripts/python/regen-command-copies.py --check` rc 0（`review2-mirrors.txt`）。
- **ARC**：迁移前 `review2-arc.json` → `verdict=accept`、`claimed_status=Implemented`、`final_path pass=7 / total=7`、comparison `agree`；迁移后 `review2-arc-postmigration.json` → `verdict=accept`、`claimed_status=Ready for Review`、`final_path pass=7 / total=7`、comparison `agree`。
- **代码段**：base（explicit）/ triage=run / start（archive=`code-review-20261224T085145Z.md`）/ 8 notes（3 praise + 3 important + 2 suggestion）/ receipt（539 changed / 154 judged / 385 skipped `generated` / 0 gap；lines +8102/-1713；`blocking_entries=0`；`verdict=not-evaluated`）/ report（`gate=allow`，退出 0）/ capture（`skipped hat=framework`）。
- **状态迁移**：**executed**。四条件全真（见 §2.4）；两载体同趟 `Implemented → Ready for Review`，`Total Features` 132 不变（132 数据行）。
- **E3 证据**：`test-evidence/review.jsonl` 保留全文件恰 1 条 `row_type=stage-status`、`stage=review` 行（round 2，`status=ran`、`rc=1`、`passed=250`、`failed=5`、`selected_paths` 26 项、`new_failures=[]`），并追加 1 条 `row_type=verifier-dispatch` 行（独立只读验证子代理对 C-NEW-1 的 `downgrade(important)` 裁定）；round 1 原行保留为 `test-evidence/review-r1.jsonl`（未覆盖）。
- **记录形态**：round-1 证据保持 `review-*` 前缀不覆盖；round-2 新证据使用 `review2-*` 前缀；round-1 `review-arc.json` 保留，round-2 用 `review2-arc*.json`。
- **PLAN-EDIT: none**；round-2 评审只读：requirements/plan/contracts/tasks 任务行/code/tests/mirrors/glossary/journal.md 零修改（repair 的授权改动已在 `050b7c23a` 落盘）；无 push；不切分支；主仓与其他线未触。

## 3. Findings (Process segment — problems & improvement targets)

> Round 2 过程段复评（fresh-context 只读子代理独立判读）：round 1 的 F1–F11 全部维持（引用面未被修复提交改动，逐条重测）；本轮新增 F12–F14（P2）来自新的 U4/修复回环步骤。过程段 P0 = 0（无 P0 验证义务）。

**Round-1 process findings 维持（逐条重测）**：

| ID | Sev | Category | Round-2 status / re-measured basis |
|----|-----|----------|-------------------------------------|
| F1 | P1 | Workflow | Maintained — `implement.jsonl` 仍 0 条 `verifier-dispatch`（3 rows: baseline / stage-status / u4-implement-115）；7 包 verifier dispatch 未落行；修复未触及 |
| F2 | P1 | Automation | Maintained — `.qoder/agents/*.agent.md` 39/39 仍 `model: auto`；20/20 templates `model-tier: auto`；`src/specify_cli/__init__.py:447` 映射未变；round-1 日志 20× `Model 'auto' is unavailable` |
| F3 | P1 | Automation | Maintained — `watch-target.sh:811-818` 仍 `[ "$window_end" -lt "$grace_end" ] && window_end=$grace_end`；文件未改 |
| F4 | P1 | Automation | Maintained — `watch-target.sh:613-617` 仍对空 `REG_WORKTREE` 置 `branch-mismatch`、`:712-714` 置 `DEAD`；`line-registry.py` 未改 |
| F5 | P1 | Workflow | Maintained — `analyze-reports/round-03/findings.jsonl` 59 行、47 open（全 MEDIUM/LOW），无处置载体；修复未触及 |
| F6 | P1 | Automation | Maintained — `scripts/bash/create-new-requirements.sh` 及镜像未改，编号推导/切分支逻辑不变 |
| F7 | P2 | Automation | Maintained — `stage-runner.sh` 未改，相对 prompt 路径行未改 |
| F8 | P2 | Documentation | Maintained — 状态脊 :173/:177/:244/:248 仍倒置；**修复回环新增同根实例**：U2 repair 记 `08:48Z` vs 实际 dispatch 08:43:38Z；U3/U4 repair 记 `08:55Z` 而 commit 为 08:48:30Z、sentinel 08:48:50Z、脊文件 mtime 为 08:49:40Z（标题时间超前写入 ~5m20s） |
| F9 | P2 | Documentation | Maintained — 状态脊 :81 仍记 `source.json = 9c5b6398f… / 20261224T024741Z`；worktree `.specify/source.json` 仍 `5d79f883c… / 20261124T122737Z` |
| F10 | P2 | Automation | Maintained — `.specify/scripts/python/validate-requirements.py:518` 与 `scripts/python/validate-requirements.py:518` 仍 `len(text.split("\n"))` |
| F11 | P2 | Documentation | Maintained — 状态脊 :188 仍 `checkpoint 06（见 commit）`；实际应为 `db0372394` |

### F12 — U4/115 ledger row uses non-prescribed `row_type` and omits row-level command/exit/verdict

- **Severity**: P2
- **Category**: Workflow
- **Location**: `.specify/specs/138-agent-support-rebalance/test-evidence/implement.jsonl:3`（`1eed00b0a` 提交）；规则 owner `.specify/skills/sdd-loop-driver/references/stage-prompts.md:105`
- **Evidence** (verbatim quote):

  ```
  U4 读数（命令、退出码、`verdict`、载荷指针）按既有 `stage-status` 行约定留痕（owner：`../sdd-loop-driver/references/efficiency-model.md` § 2.4；行落 `EVIDENCE_DIR`）
  ```

  vs 实际行：

  ```
  {"seq": 3, "row_type": "u4-implement-115", "stage": "implement", "status": "pass", "at": "2026-12-24T08:25:00Z", "payload": "...closure-verdict.json", "rerun": "...u4-rerun.json", "guard": {"passed": 14, "failed": 2, "new_vs_baseline": 0}, "evidence_ptr": "...driver-u4-implement-115.json"}
  ```

- **Why it's a problem**: 规则要求按既有 `stage-status` 行约定携带命令/退出码/verdict/载荷指针；实际行使用未定义 `row_type` 且无行级 command/exit/verdict（只在被引用 JSON 内），按 `row_type == "stage-status"` 过滤的读者/工具（如 `audit-test-budget.py`）不会识别该 U4 读数；且其 `at`/`reading_at_utc` 08:25:00Z 晚于所在提交 `1eed00b0a`（08:24:00Z）1 分钟。与 136 先例（`row_type: "stage-status"` + command/exit/verdict）漂移。
- **Proposed fix**: 将 U4/115 读数落为 `row_type: "stage-status"`（或在 efficiency-model §2.4 正式定义并验证 `u4-reading` 行类型），行级携带 command/exit/verdict/evidence_ptr；加守卫/校验。

### F13 — Repair prompt demands "全绿" while listing a baseline-failing module

- **Severity**: P2
- **Category**: Command Prompt
- **Location**: `.specify/.tmp/sdd-loop/tmp/138-agent-support-rebalance/prompt-138-agent-support-rebalance-review-repair-r1.md:40`（external — driver tmp prompt，不在仓库可提交面）
- **Evidence** (verbatim quote):

  ```
  至少运行含新增/修改守卫与相关契约的定向集（如 `tests/contract/test_legacy_asset_cleanup_contract.py`、…、`tests/contract/test_surface_interface_declarations.py`、…，可加相关模块），全绿；`comm -13` 对 `baseline-failed.txt`(286) 新增失败 = 0；
  ```

  vs 修复证据 `test-evidence/review-repair-r1-suite.txt`：

  ```
  # rc: 1 (153 collected: 152 passed, 1 failed)
  # failed: tests/contract/test_surface_interface_declarations.py::test_docs_projection_drift
  # baseline comparison: baseline-failed.txt has 286 entries and contains that test at line 186
  ```

- **Why it's a problem**: 同一句列出的示例模块本身含已知基线失败（`baseline-failed.txt:186`），"全绿"不可满足，而句尾只要求 `new failures = 0`；修复代理被迫在无人值守中暂停并自行重释「全绿」，可能触发伪 ANOMALY/停顿或无效重跑。
- **Proposed fix**: 将「全绿」改为「相对 `baseline-failed.txt`(286) 无新增失败（selected set 允许包含已知基线失败）」，或将「全绿」限定为非基线失败。

### F14 — Repair U4 "driver independent rerun 3 modules 36 passed" has no evidence pointer

- **Severity**: P2
- **Category**: Documentation
- **Location**: `/storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md:302`（external — 状态脊位于 worktree 外）；规则 `.specify/skills/sdd-loop-driver/references/stage-prompts.md:120`
- **Evidence** (verbatim quote):

  ```
  驱动独立定向复跑 3 模块 **36 passed** rc0
  ```

  and rule:

  ```
  校验结论含逐项证据指针，可被第二位复核者独立复现。
  ```

- **Why it's a problem**: 修复 U4 PASS 的一部分依赖 driver 侧读数，但未记录 3 个模块名、命令与输出文件；第二位复核者无法重建（`grep -rn "36 passed"` 仅命中 round-2 prompt 复述与不相关旧日志）。与 round-1 F7 的「仅脊散文披露」同类。
- **Proposed fix**: 记录 rerun 命令/模块清单并把输出持久化到 `test-evidence/`（如 `review-repair-r1-driver-rerun.txt`），在脊 U4 行加指针；或删除不可验证声明，仅依赖已落盘的 12 模块 suite 与 round-2 独立复跑。

## 4. What Worked — Preserve (Brief)

- Round-1 blocking 根因被最小词面修复：单一 manifest key/containment 校验对被复用覆盖 legacy cleanup/prune/migrate planner/refuse/archive/execute 全链；对抗 key 全拒绝、工作区外哨兵不动、合法键正路径保持、新测试断言真实副作用。
- 两条 important 修复精准且带真实守卫：DSH `short-description` 优先+回退+皆缺 raise；surface-interface 枚举 `.dsh/skills/speckit-*/SKILL.md` 且 marker 在前置 frontmatter 后定位，镜像同趟字节一致（rc 0），FR-008 分类 frontmatter 边界未被破坏。
- 回归证据诚实且可复算：26 模块定向 5 failed / 250 passed 全 ∈ 冻结基线 286（`comm -13` 0），smoke 复跑 62 passed rc 0（含 repair 新增 3 测试），无 weakening/skip/xfail；未消耗第二全量槽位。
- ARC 与状态机纪律：迁移前 accept/agree 7/7、四条件全真同趟翻转两载体（Total Features 132 不变）、迁移后复跑 accept/agree（claimed `Ready for Review`）；SC/GATE/T067/HARD_GATE/B^==C 未退化。
- 独立复核有效：fresh-context 评审者与独立验证者捕获并复现了修复范围外的同源 manifest 遍历点，验证者按 delta 归属将其裁定为 important（不阻断 gate），新发现逐条回应并留证。
- 记录轮转与证据保留：round-1 `code-review.md` 逐字节归档为 `code-review-20261224T085145Z.md`，round-1 `review-*` 证据未覆盖、`review.jsonl` 原行保留为 `review-r1.jsonl`，round-2 E3 行恰 1 条；无 push、主仓未触。

## 5. spec-kit / SDD Improvement Recommendations

### 5.1 Template Improvements

- **Concrete default model for host-dispatched agents** — Target: `.specify/agents/templates/*.agent.md`（20 files，`model-tier: auto`）与 `src/specify_cli/__init__.py:447` 渲染映射。Change: 为宿主派发代理选择具体默认值或 `none`，不再渲染 `model: auto`。Source: F2. Expected impact: fresh-context executor 可启动。
- **U4/115 ledger row shape** — Target: `.specify/skills/sdd-loop-driver/references/stage-prompts.md:105` / `.specify/shared/workflow/acceptance-hardening.md`（115 约定）。Change: 规定 U4 读数使用 `stage-status`（或新增并校验 `u4-reading` 行类型）并强制 command/exit/verdict/evidence_ptr。Source: F12. Expected impact: 机器可过滤、可复算。

### 5.2 Command Prompt Improvements

- **Watch flags recipe matches bounded-window semantics** — Target: `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md:136-137`. Change: 当 `--deadline-epoch` 远于窗口时不要配默认 `--deadline-grace 120`，或声明交互。Source: F3.
- **Register recipe requires worktree_path with branch** — Target: `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md:266-269`. Change: 使用 `--branch` 时将 `--worktree-path` 移出可选组。Source: F4.
- **Enforce verifier-dispatch rows in implement stage** — Target: `.specify/skills/sdd-loop-driver/references/stage-prompts.md:104`. Change: 明确要求 implement 包 verifier fork 追加 `verifier-dispatch` 行并持久化 verdict JSON。Source: F1.
- **Baseline-aware repair prompt wording** — Target: driver repair prompt template / `.specify/skills/sdd-loop-driver/references/stage-prompts.md`. Change: 用「相对 baseline 无新增失败（selected set 允许包含已知基线失败）」替代不可满足的「全绿」。Source: F13.

### 5.3 Automation / Script Improvements

- **Stop emitting `model: auto` in Qoder agent renders** — Target: `src/specify_cli/__init__.py:447` + `.qoder/agents/*.agent.md` + guard test. Change: `"auto"` 时不 emit `model` 或映射合法默认值，增加 `^model: auto` 守卫。Source: F2.
- **Fix watch-target window extension** — Target: `.specify/skills/sdd-loop-driver/scripts/watch-target.sh:811-818`（及 `:112`）。Change: 仅当 deadline(+grace) 落在请求窗口内时才扩展 `window_end`；同步自检 7d。Source: F3.
- **Treat missing `worktree_path` as unverified, not branch-mismatch** — Target: `watch-target.sh:613-617,712-714` + `line-registry.py:633-640`. Change: 回落到 `project_dir`/`repo_root` 做 branch 检查或拒绝无 `worktree_path` 注册。Source: F4.
- **Scaffold adopts the current numbered branch** — Target: `scripts/bash/create-new-requirements.sh:357-391,523-529`（镜像同改）。Change: 当前分支匹配 `^([0-9]+)-` 时采用其编号/slug 并跳过 `checkout -b`，或加 `--number`/`--no-branch`。Source: F6.
- **Absolutize stage-runner prompt path before cd** — Target: `.specify/skills/sdd-loop-driver/scripts/stage-runner.sh:193,309-312,381,394,438`. Change: 启动时把 `PROMPT_FILE` 解析为绝对路径并校验可读。Source: F7.
- **Line count convention in validate-requirements** — Target: `.specify/scripts/python/validate-requirements.py:518`（镜像同改）。Change: 用 `len(text.splitlines())`。Source: F10.
- **Manifest containment follow-ups (round-2 important)** — Target: `src/specify_cli/__init__.py:697`（`render_agents_for_tool` stale-prune）、`:4921`（`_migrate_archive_target` archive_root）、`:4977`/`:4996`/`:2712`（relocate/write 目标）。Change: 复用 `_workspace_target_rejection` 校验 manifest key 与目标父路径，并断言 archive_root 解析于 workspace 内。Source: `code-review.md` round-2 important 1–3. Expected impact: 关闭残留/预存路径遍历与符号链接越界类。
- **U4 row shape validator** — Target: `audit-test-budget.py` / driver stage ledger. Change: 校验 U4 行类型与字段。Source: F12.

### 5.4 Workflow Improvements

- **Disposition carrier for analyze open MEDIUM/LOW residue** — Target: `.specify/skills/internal/analyze-artifacts/` + `.specify/scripts/python/analyze-report-check.py`. Change: 要求每条 open MEDIUM/LOW 带 disposition（deferred/accepted-risk/follow-up）。Source: F5.
- **Spine append discipline (verifier rows + monotonic timestamps + evidence pointers)** — Target: driver U4/spine append path（`.specify/skills/sdd-loop-driver/`）。Change: 强制 verifier-dispatch 行、机器时钟单调事件时间、逐项证据指针（含 driver rerun 输出持久化）。Source: F1, F8, F14.
- **Repair loop baseline-aware gate** — Target: driver repair prompt generation + `audit-test-budget.py`. Change: 修复提示词明确基线失败许可；避免「全绿」矛盾。Source: F13.

### 5.5 Documentation Improvements

- **Correct state spine records** — Target: `/storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md`（lines 81, 173/177/244/248, 188 + repair 回环 296/299/302 — external）。Change: 修正倒置/未来时间戳（含 repair 回环 08:48Z/08:55Z）、preflight 逐字回显 `.specify/source.json`、替换 checkpoint-06 占位、为 driver rerun 补证据指针。Source: F8, F9, F11, F14.
- **Document watch window/deadline interaction** — Target: `.specify/skills/sdd-loop-driver/references/watch-model.md:28,72-73` + `watch-target.sh:112`. Change: 说明 deadline/grace 扩展条件与 `--deadline-grace 0` 行为。Source: F3.

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | Concrete default model for host-dispatched agents | `.specify/agents/templates/*.agent.md` / `src/specify_cli/__init__.py:447` | F2 |
| P1 | Fix watch-target window extension to deadline+grace | `.specify/skills/sdd-loop-driver/scripts/watch-target.sh` | F3 |
| P1 | Treat missing `worktree_path` as unverified | `watch-target.sh` / `line-registry.py` | F4 |
| P1 | Disposition carrier for analyze open MEDIUM/LOW residue | analyze-artifacts skill / `analyze-report-check.py` | F5 |
| P1 | Scaffold adopts current numbered branch | `scripts/bash/create-new-requirements.sh` | F6 |
| P1 | Implement verifier-dispatch rows in stage ledger | `stage-prompts.md` / driver U4 append path | F1 |
| P2 | Absolutize stage-runner prompt path | `stage-runner.sh` | F7 |
| P2 | Monotonic spine timestamps + correct records + rerun pointer | `.specify/state/138-agent-support-rebalance.md` | F8, F9, F11, F14 |
| P2 | Line count convention | `scripts/python/validate-requirements.py` | F10 |
| P2 | U4/115 row shape (`stage-status` + command/exit/verdict) | `stage-prompts.md` / `efficiency-model.md` §2.4 | F12 |
| P2 | Baseline-aware repair prompt wording | driver repair prompt / `stage-prompts.md` | F13 |
| — | Carried code-segment important follow-ups (non-blocking): manifest-key containment in `render_agents_for_tool`; archive_root under workspace; relocate/write target containment | `src/specify_cli/__init__.py:697,4921,4977,4996,2712` | `code-review.md` round-2 important 1–3 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason. （本报告未新造 `REC-…` 标识符，沿用 134/136 round-2 先例的具名建议标题，故无 register 登记义务；状态脊路径与 driver tmp prompt 路径标注 `external`。）
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file. （round-1 F1–F11 由 status 表引用其既有报告；round-2 新增 F12–F14 带逐字引文。）
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document. （round 1 superseded 报告已注明可用 `git show 1efecc35e:...` 复原。）
- [x] No placeholder tokens remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: **No P0 findings were raised in round 2; the P0 independent-validation pass is vacuously satisfied.** Round 1 had zero P0 process findings; round-1 code blocking + 2 important were closed and independently re-verified in §2.1; the new code blocking claim (`render_agents_for_tool` manifest traversal) was validated by an independent read-only validator as `downgrade(important)` because its lines are unchanged from base `db0372394`. The code segment uses its own six-level family and now has 0 blocking / 3 important (all answered).

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.

## Post-review closure-repair disclosure (2026-12-28 remediation)

`REVIEW_HEAD` in this report is `050b7c23a` (round 2). After that head, closure-repair commits `de8684e56`, `bf3b737b9`, `5fb7285aa` and U6 commits `c46377d50` / `feae9889b` changed the instructions template, pinned tests, plan/EAS, tasks, verification and feature-ref. The report body's counts (plan 799 / EAS 403 / tasks 836 / verification 170 / feature-ref 240) remain the reviewed-head snapshot; the current tree is 804 / 408 / 846 / 178 / 248. These post-head changes were not re-reviewed; their closure and post-merge gate evidence is recorded in `verification.md` and the closure/post-merge attribution records. Status remains Ready for Review. On 2026-12-28 the three important follow-ups were implemented in `src/specify_cli/__init__.py` (render stale-prune manifest-key validation, archive-root workspace containment, relocate/write target containment); existing render/legacy/migrate contract tests pass.
