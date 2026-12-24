# Tasks: Agent Support Rebalance（代理支持集再平衡）

**Requirement ID**: 138
**Requirement Key**: `138-agent-support-rebalance`
**Branch**: `138-agent-support-rebalance`
**Related Feature**: Feature 138 Agent Support Rebalance（代理支持集再平衡）— Status `Planned`（tasks 阶段不改状态；`Total Features` 132 不变；022/123/124/128/131/135/136/137 状态与详情不动）
**Input**: Design documents from `.specify/specs/138-agent-support-rebalance/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (3 files, 48 clauses C-01…C-48), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `0bf315d90`（checkpoint 03；EAS 397 成员 + 快照 `test-evidence/eas-snapshot-c4496a62c.txt`；Mirror Obligations 9 行 / 6 mirror pairs；Fact Impact Sweep F-1…F-12 affected 90 测试文件 = 81 modify + 4 create + 5 delete；22 FR / 11 SC / 12 Shared Strings / A-01…A-20 / Clarifications CL-01…CL-05；Decision Tensions T-001…T-005；contracts C-01…C-48 — 14 + 16 + 18）

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md` § Core Principles IV，NON-NEGOTIABLE）要求先写测试再实现；本特性交付被机器执行的 CLI 支持集契约、生成器、清理决策与守卫（非 template-only 豁免）；执行顺序为「改写/新增守卫与受影响测试 → 红跑记录（旧支持集/缺失实现/旧 pin 失败）→ 实现演进 → 转绿」；红跑记录恰为 T017 的两个带 label 块——`new guards (T006–T009)`（4 个新守卫，旧支持集/缺失实现失败）与 `re-pinned tests (T010–T015)`（T010–T015 重钉测试全集，旧 pin 失败）——红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T017），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=1`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理写并发）。

**Organization**: 任务按用户故事分组（US1…US5 对应 requirements.md 五条用户故事；P1 US1/US2/US3 在前、P2 US4/US5 收尾，随后 Polish）。故事顺序保持 requirements 优先级序 US1 → US2 → US3 → US4 → US5；每份契约的 `[green:]` 条款认领在行序上严格递增（support-set-and-profiles C-01…C-14 / command-and-render C-15…C-30 / rejection-cleanup-and-closeout C-31…C-48 各自按编号升序、每条恰一次）。T001 为 implement 起点全量 baseline 槽位（E2，首个任务前执行）；Foundational 的 fixture / 4 个新守卫 / 受影响测试改写与红跑（T005–T018）是一切实现编辑的阻塞前提。4 个新守卫只在 T006–T009 创建一次，其余行只读调用。

## Definition of Done (DoD)

- DoD-1: 所有任务行 `[X]`（无 `[ ]` / `[>]`）；如有 `[~]`，该任务行 MUST 带行内标记 `<!-- deferred: reason -->`（`reason` 非空）且理由同时记录在 `.specify/specs/138-agent-support-rebalance/verification.md` 的 `deferred_tasks=`；可复算检查：`grep -cE '^- \[~\]' .specify/specs/138-agent-support-rebalance/tasks.md` 等于 `grep -cE '^- \[~\] T[0-9]{3}.*<!-- deferred: .+ -->' .specify/specs/138-agent-support-rebalance/tasks.md`
- DoD-2: 六键支持集单一 owner `src/specify_cli/__init__.py`：`AGENT_CONFIG` / `_OFFICIAL_ASSISTANT_KEYS` 同序六键 `codex`、`qodercli`、`deepseek-harness`、`hermes`、`qoder`、`qoder-ide`；`_ASSISTANT_TIERS` tier1 `{codex, qodercli}` / tier2 `{deepseek-harness, hermes, qoder, qoder-ide}`；派生表闭集（命令目录/扩展名/frontmatter/arg format/skills symlink/instructions/ignore）与 `get_assistant_profile` 全字段；被移除三键不在任何 live 表/分支；Qoder 家族共享 `.qoder/` folder 例外；`detect_configured_assistants` `.qoder/` 返回三键、`.dsh/` 返回 `deepseek-harness`、移除目录返回空（C-01…C-08, C-26…C-27）
- DoD-3: 写入前拒绝与零副作用：`specify init --ai <removed|unknown|大小写/空白变体>`（含 `--ignore-agent-tools`）退出 1、消息含输入逐字 + removed/unknown 标记 + 六键规范顺序列表、目标路径零创建；`specify render-agents --ai <removed|unknown|annotated non-render>` 以 `typer.BadParameter` 退出 2、消息含输入 + 原因 + 六键列表 + 合法 render 值 `qodercli`、`qoder-ide`、零写；`get_assistant_profile` 未知 key 抛 `KeyError`；`copy_local_templates` / `render_agents_for_tool` 在触碰文件系统前对 `AGENT_CONFIG` 外 key 抛 `KeyError`；交互默认 `codex`；`specify check` 只遍历六键（C-31…C-33, C-22, C-23, C-26）
- DoD-4: 升级遗留物四类枚举清理/归档：`plan_obsolete_framework_asset_removals` 产生 `removed-command` / `removed-compat-symlink` / `removed-ignore-file`（`.claudeignore` SHA-256 `a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8`）/ `removed-rendered-agent`，排序 `(path,kind)` 且不依赖 `ai_assistant`；`plan_obsolete_framework_asset_preservations` 返回 `{path,reason}` 闭集 `digest-mismatch` / `manifest-hash-mismatch` / `symlink-target-mismatch` / `wrong-type` 排序 `(path,reason)`；init 仅 `unlink` 文件/链接、永不删除目录/用户文件/Qoder 共享面、manifest 条目同步、候选保留项非阻塞点名（非候选用户文件/目录零触碰且不入报告）；migrate 同源、dry-run 零写、apply archive-first、`legacy-preserved: <path> (<reason>)` notes、幂等；既有 obsolete 资产语义不回归（C-34…C-38）
- DoD-5: DeepSeek Harness：`AGENT_CONFIG["deepseek-harness"]` = `{name: DeepSeek Harness, folder: .dsh/, install_url: https://www.deepseek.com/en/harness/, requires_cli: False}`、tier2、arg_format `None`、command_format `SKILL.md`；`.dsh/skills/speckit-<stem>/SKILL.md` 33 个 bundle 精确三字段 frontmatter（`name`、`description` 来自 short-description 回退 description、`user-invocable: true`）、正文 marker + 固定输入说明 + `$ARGUMENTS` 原样 + `{ARGS}` 空串 + `__AGENT__` = `deepseek-harness`；非法 stem 失败；重复生成逐字节幂等；无 `.dsh/commands`/`.dshignore`/`.dsh/skills` symlink；`render-agents --ai deepseek-harness` 拒绝；coverage 100%；文档来源/日期/Assumption/预览声明齐备且不引用研究原型（C-15…C-17, C-28, C-44）
- DoD-6: Qoder 家族三产品：`qoder` = Qoder Desktop（requires_cli False、tier2、annotated、`https://qoder.com/zh/qoder`）、`qodercli` = Qoder CLI（requires_cli True、tier1、render、`https://qoder.com/zh/cli`、探测二进制 `qodercli`）、`qoder-ide` = Qoder IDE（requires_cli False、tier2、render、`https://qoder.com/zh/ide`）；共享 `.qoder/`、`.qoder/commands`、`.qoder/skills`；CLI/IDE 共享 `.qoder/agents/{slug}.agent.md` 只发共同字段 `name`/`description`/`model`/`tools`/`skills`，`maxTurns`/`color` 不写入并计 unmapped（排序去重 + distinct 键名报告、exit 0）；双键逐字节一致、交替幂等、manifest 每文件单条；`--ai qoder` 拒绝；旧 `qoder`=CLI → 新 `qoder`=Desktop 迁移说明与三产品差异表成文（C-06…C-08, C-18…C-23, C-29）
- DoD-7: 别名、仓库 dogfooding 与镜像：`scripts/bash/generate-instructions.sh` 只创建受支持指令别名（根 `AGENTS.md`、`QODER.md`、`HERMES.md`、`.qoder/project_rules.md`、`.qoder/rules/instructions.md`，不创建 skills 目录链接；skills 链接由 CLI 创建）；`sanitize-utils.py` `COMPAT_SYMLINKS` 8 条 / `COMPAT_SYMLINK_EXPECTATIONS` 8 键与 `research-project.sh` 排除清单 6 条；仓库删除被移除产品框架自产 dogfooding 路径（保留 `.claude/settings.local.json`、`.qoder/settings.local.json`、`.qoder/` 产物、根别名）；`.qoder/agents` 39 文件重渲染无 `maxTurns`/`color`、manifest 39 entries；`sync-mirrors.py --check` rc 0、`regen-command-copies.py --check` rc 0（C-09…C-11, C-24, C-25, C-41）
- DoD-8: 文档、模板与 glossary：`docs/reference/cli/` 删 3 页、增 3 页、更新 `codex-cli.md`/`hermes-agent.md`/`qoder-cli.md`/`supported-agent-tools.md`（恰六行矩阵 + Qoder 三产品差异表 + DSH 来源/假设表 + `--ai` 同行序）；`docs/reference/skills/` 删 `claude.md`/`copilot.md`、更新 `qoder.md`/`sdd-project-setup.md`；README/installation/quickstart/concepts/commands/agents 文档与指令模板/`.specify/instructions.md` 六键口径；每条产品事实带官方来源 URL 与 2026-12-24 或 Assumption；`.specify/glossary.md` 既有 `Qwen Code CLI` user 词条冲突记录待确认而不静默覆盖；live 模板旧提及收敛（C-12…C-14, C-28…C-30, C-44, C-45）
- DoD-9: 测试：受影响 pin 同趟重钉（`feature-ref.md` §6：81 modify + 4 create + 5 delete；无被删除行为保留断言被删除/跳过/放宽）；4 个新守卫齐备；至少一次具名变异演练（恢复 removed key / 注入共享目标 `color` / 伪造 `.dsh/commands`）转红后复原转绿，证据落 `test-evidence/mutation-drill.txt`；测试经唯一入口 `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`（单节点/单文件 `--serial`，一般小集 `--workers 4`，implement 仅 T001 一次 `--full`；tasks 阶段 `not-run-docs-only`）（C-39, C-40）
- DoD-10: 生命周期与范围闭合：tasks 阶段两载体保持 `Planned`、`Total Features` 132（132 数据行）不变、其他特性行/详情不动；implement 收口时两载体同趟 `Planned → Implemented`；`**Input**` 310 字符 / 440 UTF-8 字节 / SHA-256 `e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a` 不变；范围闭合相对 base `9c5b6398f784ecbb6fd8066d29ea4b632d539d79` 的变更集逐路径落入允许差异集、外路径数 0；无 push/切分支/建删 worktree/写主仓/写状态脊/回改历史（C-42…C-47）
- DoD-11: 条款覆盖：48 条款（C-01…C-48）逐条由任务行 `[green:]` 认领且互不重复、每契约行序单调不回退（14 + 16 + 18）；`account-clause-coverage.py` 报 claimed clauses 48、FR 22/22、uncovered-beyond-baseline 0、status ok
- DoD-12: Quickstart、verification 与门：`quickstart.md` S-2…S-7 / S-9 实测与 teardown S-10 落 `.specify/specs/138-agent-support-rebalance/notes/quickstart-run.md`；`verification.md` 含 SC-001…SC-011 块（final-path SC-001…SC-007 为 `pass`；supporting SC-008…SC-011 带证据）、三键 smoke 记录、GATE-5 红跑记录块（T017 两个带 label 块：`new guards (T006–T009)` 与 `re-pinned tests (T010–T015)`）、GATE-1…GATE-6 读数与记录式硬门；`test-evidence/docs-sync-eval.txt` 评估落盘
- DoD-13: 复用优先与零第二套：支持集 owner 仍为 `AGENT_CONFIG` 及派生表；无第二支持表/注册表/数据库/服务/调度器/缓存/持久索引/第三方依赖；不新增 `/speckit.*` 命令或常驻 instructions 顶层节；`templates/vscode-settings.json` 与 `templates/codexignore-template` / `.codexignore` 保留、`templates/claudeignore-template` 删除；无 `.bak`/`.backup`/`.orig` 副本

**DoD Status**: pending

## Completion Gate

- GATE-1: Related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_agent_support_set_contract.py tests/contract/test_legacy_asset_cleanup_contract.py tests/contract/test_deepseek_harness_contract.py tests/contract/test_qoder_family_render_contract.py --workers 4` plus the updated pinned-test batches, then `comm -13 .specify/specs/138-agent-support-rebalance/baseline-failed.txt <current failed names>` yields no new name (T001 is the only implement `--full` slot; no second `--full`); evidence: `.specify/specs/138-agent-support-rebalance/notes/` and `verification.md`
- GATE-2: Every mirror obligation from plan.md is verified byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` shows no NEW drift against the T003/pre-edit rc 0 baseline and `cmp` exits 0 for each of the plan Mirror Obligations rows (`templates/instructions-template.md`, `templates/plan-template.md`, `templates/tools.md`, `templates/skills-template.md`, `shared/workflow/{agent-configuration,symlink-model}.md`, `shared/definitions/{agent-definitions,tool-definitions,prompt-adherence-definitions,dogfooding-definitions}.md`, `scripts/bash/{generate-instructions,research-project}.sh`, `scripts/python/{sanitize-utils,regen-command-copies,seal-utils,surface-interface-check}.py`, `skills/external/sdd-project-setup/...` ↔ their `.specify/` mirrors) and `python3 scripts/python/regen-command-copies.py --check` rc 0; `templates/claudeignore-template` absent on both sides; `.specify/templates/commands/` not rebuilt
- GATE-3: No `[ ]` or `[>]` task rows remain, and every `[~]` deferred row carries the inline marker `<!-- deferred: reason -->` — check: `grep -cE '^- \[[ >]\]' .specify/specs/138-agent-support-rebalance/tasks.md` returns 0, and `grep -cE '^- \[~\]' .specify/specs/138-agent-support-rebalance/tasks.md` equals `grep -cE '^- \[~\] T[0-9]{3}.*<!-- deferred: .+ -->' .specify/specs/138-agent-support-rebalance/tasks.md` (a `[~]` row without the inline marker fails this gate; `deferred_tasks=` re-listed in `verification.md`)
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/138-agent-support-rebalance/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003 / SC-004 / SC-005 / SC-006 / SC-007) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row, emitted because this feature claims red-first; over `.specify/specs/138-agent-support-rebalance/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' verification.md` exits 0; (B) `grep -cE '^red_run_exit_code=' verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' verification.md`; (C) `grep -cE '^red_run_failing_count=' verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' verification.md`; (D) every `grep -oE '^red_run_evidence_path=.*' verification.md` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' verification.md` equals `grep -cE '^red_run_command=.+' verification.md`; then RUN→READ: confirm the names/count agreement (or the `none reported:` sentinel with its basis) and that every red-first claim cites a label that exists and covers the same test set, naming the missing or invalid element on failure — a missing or invalid record fails this item and blocks implement closure, never downgraded to a self-disclosure. For this feature the red-first claims resolve only to the two T017 blocks whose labels name the same test sets: `new guards (T006–T009)` covers exactly the four new guard files (old-support-set/missing-implementation claims) and `re-pinned tests (T010–T015)` covers exactly the T010–T015 listed paths (old-pin claims); a claim cites a label that exists and names its set. Condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary
- GATE-6: Gitignore Discipline two checkpoints recorded — check: the T002/T064 pre-write reading and the scope-closure record contain a `python3 .specify/scripts/python/gitignore-gate.py check-ignore` verdict for each first-written scratch/runtime path (or intended-deliverable classification for `notes/`/`test-evidence/`) and a `python3 .specify/scripts/python/gitignore-gate.py classify` reading for every staging/commit candidate set (denied candidates not staged); evidence: `.specify/specs/138-agent-support-rebalance/test-evidence/tasks-gitignore-gate.txt` and the implement evidence

## Plan-Derived Coverage

*Every affected pinned test and every expected-artifact-set member maps to at least one owning task row. This map consumes exactly the plan's two declarations — the `## Fact Impact Sweep` affected entries (F-1…F-12: 90 affected test files = 81 modify + 4 create + 5 delete) and the `### Expected Artifact Set` 397 members — and introduces no third enumeration.*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/138-agent-support-rebalance/plan.md` | produce | T002, T004 | plan-stage artifact; read-only baseline for tasks/implement |
| 2 | expected-artifact | `.specify/specs/138-agent-support-rebalance/research.md` | produce | T002 | M-01…M-16 / R-01…R-22 design input; re-measured at generation time |
| 3 | expected-artifact | `.specify/specs/138-agent-support-rebalance/data-model.md` | produce | T002 | E-01…E-12 / I-01…I-16 / V-01…V-20 drive fixtures and guards |
| 4 | expected-artifact | `.specify/specs/138-agent-support-rebalance/contracts/support-set-and-profiles.contract.md` | produce | T002, T004 | C-01…C-14 green-point partition |
| 5 | expected-artifact | `.specify/specs/138-agent-support-rebalance/contracts/command-and-render.contract.md` | produce | T002, T004 | C-15…C-30 green-point partition |
| 6 | expected-artifact | `.specify/specs/138-agent-support-rebalance/contracts/rejection-cleanup-and-closeout.contract.md` | produce | T002, T004 | C-31…C-48 green-point partition |
| 7 | expected-artifact | `.specify/specs/138-agent-support-rebalance/quickstart.md` | produce | T064 | S-2…S-7/S-9 rehearsal writes notes/quickstart-run.md |
| 8 | expected-artifact | `.specify/specs/138-agent-support-rebalance/feature-ref.md` | produce | T002 | delivery roots / mirrors / FR→clause / SC→evidence / overlap adjudication |
| 9 | expected-artifact | `.specify/specs/138-agent-support-rebalance/tasks.md` | produce | T002, T068 | tasks-stage artifact; row states close during implement |
| 10 | expected-artifact | `.specify/specs/138-agent-support-rebalance/verification.md` | produce | T065 | SC blocks, smoke record, red-run block, gate readings |
| 11 | expected-artifact | `src/specify_cli/__init__.py` | update | T019, T020, T021, T022, T023, T024, T025, T026, T027, T028, T031, T033, T035, T036, T037, T038, T039, T048 | support-set owner, generation, render, cleanup, validation, CLI strings |
| 12 | expected-artifact | `templates/instructions-template.md` | update | T044, T050, T052 | six-key Supported Agents + alias model |
| 13 | expected-artifact | `.specify/templates/instructions-template.md` | update | T055 | mirror (sync-mirrors.py) |
| 14 | expected-artifact | `templates/plan-template.md` | update | T052 | per-tool copy path example convergence |
| 15 | expected-artifact | `.specify/templates/plan-template.md` | update | T055 | mirror (sync-mirrors.py) |
| 16 | expected-artifact | `templates/tools.md` | update | T052 | AI agent CLI example convergence |
| 17 | expected-artifact | `.specify/templates/tools.md` | update | T055 | mirror (sync-mirrors.py) |
| 18 | expected-artifact | `templates/skills-template.md` | update | T052 | removed-product path example convergence |
| 19 | expected-artifact | `.specify/templates/skills-template.md` | update | T055 | mirror (sync-mirrors.py) |
| 20 | expected-artifact | `templates/claudeignore-template` | update | T052, T063 | delete (git history is backup) |
| 21 | expected-artifact | `.specify/templates/claudeignore-template` | update | T055, T063 | delete (mirror sync) |
| 22 | expected-artifact | `templates/commands/agents.md` | update | T052 | Copilot format guidance convergence |
| 23 | expected-artifact | `.qoder/commands/speckit.agents.md` | update | T052, T055 | command copy regenerated by regen-command-copies.py --write |
| 24 | expected-artifact | `templates/commands/instructions.md` | update | T052 | `.copilotignore`/alias wording convergence |
| 25 | expected-artifact | `.qoder/commands/speckit.instructions.md` | update | T052, T055 | command copy regenerated |
| 26 | expected-artifact | `templates/commands/tools.md` | update | T052 | removed-product example convergence |
| 27 | expected-artifact | `.qoder/commands/speckit.tools.md` | update | T052, T055 | command copy regenerated |
| 28 | expected-artifact | `scripts/bash/generate-instructions.sh` | update | T041 | supported alias closed set |
| 29 | expected-artifact | `.specify/scripts/bash/generate-instructions.sh` | update | T041, T055 | mirror (strict + bash-version-guard) |
| 30 | expected-artifact | `scripts/bash/research-project.sh` | update | T042 | exclusion list convergence |
| 31 | expected-artifact | `.specify/scripts/bash/research-project.sh` | update | T042, T055 | mirror |
| 32 | expected-artifact | `scripts/python/sanitize-utils.py` | update | T042 | COMPAT_SYMLINKS/EXPECTATIONS closed sets |
| 33 | expected-artifact | `.specify/scripts/python/sanitize-utils.py` | update | T042, T055 | mirror |
| 34 | expected-artifact | `scripts/python/regen-command-copies.py` | update | T034 | shared-dir dedupe + DSH bundle recognition |
| 35 | expected-artifact | `.specify/scripts/python/regen-command-copies.py` | update | T034, T055 | mirror |
| 36 | expected-artifact | `scripts/python/seal-utils.py` | update | T052 | FACTORY_DOC_ROOTS convergence |
| 37 | expected-artifact | `.specify/scripts/python/seal-utils.py` | update | T052, T055 | mirror |
| 38 | expected-artifact | `scripts/python/surface-interface-check.py` | update | T052 | TOOL_COPY_DIRS convergence |
| 39 | expected-artifact | `.specify/scripts/python/surface-interface-check.py` | update | T052, T055 | mirror (python-version-bridge) |
| 40 | expected-artifact | `shared/workflow/agent-configuration.md` | update | T043 | six-key detection/guidance |
| 41 | expected-artifact | `.specify/shared/workflow/agent-configuration.md` | update | T043, T055 | mirror |
| 42 | expected-artifact | `shared/workflow/symlink-model.md` | update | T043 | supported aliases + Qoder shared surfaces |
| 43 | expected-artifact | `.specify/shared/workflow/symlink-model.md` | update | T043, T055 | mirror |
| 44 | expected-artifact | `shared/definitions/agent-definitions.md` | update | T043 | Host Registration Surface six-key |
| 45 | expected-artifact | `.specify/shared/definitions/agent-definitions.md` | update | T043, T055 | mirror |
| 46 | expected-artifact | `shared/definitions/tool-definitions.md` | update | T043 | AI agent CLI support list six keys |
| 47 | expected-artifact | `.specify/shared/definitions/tool-definitions.md` | update | T043, T055 | mirror |
| 48 | expected-artifact | `shared/definitions/prompt-adherence-definitions.md` | update | T043 | compat alias list convergence |
| 49 | expected-artifact | `.specify/shared/definitions/prompt-adherence-definitions.md` | update | T043, T055 | mirror |
| 50 | expected-artifact | `shared/definitions/dogfooding-definitions.md` | update | T043 | alias example convergence |
| 51 | expected-artifact | `.specify/shared/definitions/dogfooding-definitions.md` | update | T043, T055 | mirror |
| 52 | expected-artifact | `skills/external/sdd-project-setup/SKILL.md` | update | T042 | target AI tool six-key wording |
| 53 | expected-artifact | `.specify/skills/sdd-project-setup/SKILL.md` | update | T042, T055 | mirror (external→flat) |
| 54 | expected-artifact | `skills/external/sdd-project-setup/references/setup-recipes.md` | update | T042 | `--ai all` roster six keys |
| 55 | expected-artifact | `.specify/skills/sdd-project-setup/references/setup-recipes.md` | update | T042, T055 | mirror |
| 56 | expected-artifact | `skills/external/sdd-project-setup/scripts/logical-framework.py` | update | T042 | instruction-file candidate supported aliases |
| 57 | expected-artifact | `.specify/skills/sdd-project-setup/scripts/logical-framework.py` | update | T042, T055 | mirror |
| 58 | expected-artifact | `skills/external/sdd-project-setup/scripts/mechanism-inventory.py` | update | T042 | instruction-file inventory supported aliases |
| 59 | expected-artifact | `.specify/skills/sdd-project-setup/scripts/mechanism-inventory.py` | update | T042, T055 | mirror |
| 60 | expected-artifact | `README.md` | update | T029, T032, T044, T050 | Supported AI Agents six-key + migration note |
| 61 | expected-artifact | `docs/tutorials/installation.md` | update | T029, T032, T044, T050 | support list / `--ai` examples / agent surfaces |
| 62 | expected-artifact | `docs/tutorials/quickstart.md` | update | T044 | support list / examples / agent paths |
| 63 | expected-artifact | `docs/concepts/overview.md` | update | T044 | support set / architecture examples / test wording |
| 64 | expected-artifact | `docs/reference/cli/supported-agent-tools.md` | update | T029, T044, T050, T051 | six-row matrix + Qoder difference table + DSH source/assumption table + `--ai` row |
| 65 | expected-artifact | `docs/reference/cli/qoder-cli.md` | update | T032, T044, T051 | key qodercli / URL / migration note / three-product differences |
| 66 | expected-artifact | `docs/reference/cli/codex-cli.md` | update | T044 | support-surface cross-reference check |
| 67 | expected-artifact | `docs/reference/cli/hermes-agent.md` | update | T044 | support-surface cross-reference check |
| 68 | expected-artifact | `docs/reference/cli/deepseek-harness.md` | produce | T029, T050 | new DSH per-tool page (sources/date/Assumption) |
| 69 | expected-artifact | `docs/reference/cli/qoder.md` | produce | T044, T051 | new Qoder Desktop per-tool page |
| 70 | expected-artifact | `docs/reference/cli/qoder-ide.md` | produce | T044, T051 | new Qoder IDE per-tool page |
| 71 | expected-artifact | `docs/reference/cli/claude-code.md` | update | T044 | delete (git history is backup) |
| 72 | expected-artifact | `docs/reference/cli/github-copilot.md` | update | T044 | delete |
| 73 | expected-artifact | `docs/reference/cli/opencode.md` | update | T044 | delete |
| 74 | expected-artifact | `docs/reference/skills/qoder.md` | update | T044, T051 | key name qoder -> qodercli |
| 75 | expected-artifact | `docs/reference/skills/sdd-project-setup.md` | update | T044 | target AI tools six keys / owner pointer |
| 76 | expected-artifact | `docs/reference/skills/claude.md` | update | T044 | delete |
| 77 | expected-artifact | `docs/reference/skills/copilot.md` | update | T044 | delete |
| 78 | expected-artifact | `docs/reference/commands/instructions.md` | update | T044 | alias/support wording six keys |
| 79 | expected-artifact | `docs/reference/commands/agents.md` | update | T044 | agent format/dir list convergence |
| 80 | expected-artifact | `docs/reference/commands/tools.md` | update | T044 | term example without removed products |
| 81 | expected-artifact | `docs/reference/agents/templates-and-agents.md` | update | T044 | render dir example convergence |
| 82 | expected-artifact | `docs/reference/agents/command-and-skills.md` | update | T044 | approved providers/agent dir convergence |
| 83 | expected-artifact | `.specify/instructions.md` | update | T055 | refreshed by generate-instructions.sh (six keys + supported aliases) |
| 84 | expected-artifact | `.specify/agents/.render-manifest.json` | update | T046 | 39 entries (28→39) + tool/rendered_at updated |
| 85 | expected-artifact | `.qoder/agents/dogfood-executor.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 86 | expected-artifact | `.qoder/agents/framework-engineer.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 87 | expected-artifact | `.qoder/agents/reporter.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 88 | expected-artifact | `.qoder/agents/sdd-analysis-worker.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 89 | expected-artifact | `.qoder/agents/sdd-checklist-worker.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 90 | expected-artifact | `.qoder/agents/sdd-clarify-analyzer.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 91 | expected-artifact | `.qoder/agents/sdd-debt-fixer.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 92 | expected-artifact | `.qoder/agents/sdd-debt-governor.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 93 | expected-artifact | `.qoder/agents/sdd-implement-coordinator.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 94 | expected-artifact | `.qoder/agents/sdd-implement-executor.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 95 | expected-artifact | `.qoder/agents/sdd-observer-103-team-view.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 96 | expected-artifact | `.qoder/agents/sdd-observer-104-agents-run.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 97 | expected-artifact | `.qoder/agents/sdd-observer-122-super-sub-channel.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 98 | expected-artifact | `.qoder/agents/sdd-observer-123-commission-fidelity.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 99 | expected-artifact | `.qoder/agents/sdd-observer-125-gitignore-discipline.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 100 | expected-artifact | `.qoder/agents/sdd-observer-126-analyze-report-persistence.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 101 | expected-artifact | `.qoder/agents/sdd-observer-127-deterministic-checklist-gate.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 102 | expected-artifact | `.qoder/agents/sdd-observer-128-requirements-sc-acceptance.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 103 | expected-artifact | `.qoder/agents/sdd-observer-129-docs-evidence-gate.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 104 | expected-artifact | `.qoder/agents/sdd-observer-130-mieb-bounded-overdelivery.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 105 | expected-artifact | `.qoder/agents/sdd-observer-131-pre-action-structure-review.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 106 | expected-artifact | `.qoder/agents/sdd-observer-132-pinning-audit.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 107 | expected-artifact | `.qoder/agents/sdd-observer-133-loop-state-recovery.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 108 | expected-artifact | `.qoder/agents/sdd-observer-134-skill-delegation.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 109 | expected-artifact | `.qoder/agents/sdd-observer-135-path-time-positioning.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 110 | expected-artifact | `.qoder/agents/sdd-observer-136-sdd-loop-efficiency.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 111 | expected-artifact | `.qoder/agents/sdd-observer.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 112 | expected-artifact | `.qoder/agents/sdd-plan-coordinator.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 113 | expected-artifact | `.qoder/agents/sdd-plan-executor.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 114 | expected-artifact | `.qoder/agents/sdd-requirement-analyzer.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 115 | expected-artifact | `.qoder/agents/sdd-review-coordinator.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 116 | expected-artifact | `.qoder/agents/sdd-review-executor.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 117 | expected-artifact | `.qoder/agents/sdd-setup-executor.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 118 | expected-artifact | `.qoder/agents/sdd-stage-integrator.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 119 | expected-artifact | `.qoder/agents/sdd-stage-verifier.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 120 | expected-artifact | `.qoder/agents/sdd-task-coordinator.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 121 | expected-artifact | `.qoder/agents/sdd-task-executor.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 122 | expected-artifact | `.qoder/agents/skill-verifier.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 123 | expected-artifact | `.qoder/agents/structure-adjuster.agent.md` | update | T046 | re-render shared fields (no maxTurns/color; manifest entry) |
| 124 | expected-artifact | `.claude/agents/dogfood-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 125 | expected-artifact | `.claude/agents/framework-engineer.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 126 | expected-artifact | `.claude/agents/reporter.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 127 | expected-artifact | `.claude/agents/sdd-analysis-worker.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 128 | expected-artifact | `.claude/agents/sdd-checklist-worker.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 129 | expected-artifact | `.claude/agents/sdd-clarify-analyzer.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 130 | expected-artifact | `.claude/agents/sdd-debt-fixer.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 131 | expected-artifact | `.claude/agents/sdd-debt-governor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 132 | expected-artifact | `.claude/agents/sdd-implement-coordinator.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 133 | expected-artifact | `.claude/agents/sdd-implement-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 134 | expected-artifact | `.claude/agents/sdd-observer-103-team-view.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 135 | expected-artifact | `.claude/agents/sdd-observer-104-agents-run.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 136 | expected-artifact | `.claude/agents/sdd-observer.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 137 | expected-artifact | `.claude/agents/sdd-plan-coordinator.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 138 | expected-artifact | `.claude/agents/sdd-plan-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 139 | expected-artifact | `.claude/agents/sdd-requirement-analyzer.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 140 | expected-artifact | `.claude/agents/sdd-review-coordinator.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 141 | expected-artifact | `.claude/agents/sdd-review-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 142 | expected-artifact | `.claude/agents/sdd-setup-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 143 | expected-artifact | `.claude/agents/sdd-stage-integrator.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 144 | expected-artifact | `.claude/agents/sdd-stage-verifier.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 145 | expected-artifact | `.claude/agents/sdd-task-coordinator.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 146 | expected-artifact | `.claude/agents/sdd-task-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 147 | expected-artifact | `.claude/agents/skill-verifier.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 148 | expected-artifact | `.claude/agents/structure-adjuster.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 149 | expected-artifact | `.claude/commands/speckit.agents.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 150 | expected-artifact | `.claude/commands/speckit.analyze.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 151 | expected-artifact | `.claude/commands/speckit.anchor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 152 | expected-artifact | `.claude/commands/speckit.checklist.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 153 | expected-artifact | `.claude/commands/speckit.clarify.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 154 | expected-artifact | `.claude/commands/speckit.constitution.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 155 | expected-artifact | `.claude/commands/speckit.decide.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 156 | expected-artifact | `.claude/commands/speckit.derive.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 157 | expected-artifact | `.claude/commands/speckit.docs.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 158 | expected-artifact | `.claude/commands/speckit.feature.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 159 | expected-artifact | `.claude/commands/speckit.feedback.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 160 | expected-artifact | `.claude/commands/speckit.goal.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 161 | expected-artifact | `.claude/commands/speckit.history.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 162 | expected-artifact | `.claude/commands/speckit.humanize.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 163 | expected-artifact | `.claude/commands/speckit.implement.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 164 | expected-artifact | `.claude/commands/speckit.improve.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 165 | expected-artifact | `.claude/commands/speckit.instructions.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 166 | expected-artifact | `.claude/commands/speckit.interview.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 167 | expected-artifact | `.claude/commands/speckit.measure.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 168 | expected-artifact | `.claude/commands/speckit.migrate.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 169 | expected-artifact | `.claude/commands/speckit.plan.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 170 | expected-artifact | `.claude/commands/speckit.requirements.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 171 | expected-artifact | `.claude/commands/speckit.research.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 172 | expected-artifact | `.claude/commands/speckit.review.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 173 | expected-artifact | `.claude/commands/speckit.sanitize.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 174 | expected-artifact | `.claude/commands/speckit.seal.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 175 | expected-artifact | `.claude/commands/speckit.session.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 176 | expected-artifact | `.claude/commands/speckit.skills.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 177 | expected-artifact | `.claude/commands/speckit.status.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 178 | expected-artifact | `.claude/commands/speckit.tasks.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 179 | expected-artifact | `.claude/commands/speckit.team.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 180 | expected-artifact | `.claude/commands/speckit.todo.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 181 | expected-artifact | `.claude/commands/speckit.tools.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 182 | expected-artifact | `.claude/project_rules.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 183 | expected-artifact | `.claude/skills` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 184 | expected-artifact | `.claudeignore` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 185 | expected-artifact | `.github/agents/dogfood-executor.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 186 | expected-artifact | `.github/agents/framework-engineer.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 187 | expected-artifact | `.github/agents/reporter.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 188 | expected-artifact | `.github/agents/sdd-analysis-worker.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 189 | expected-artifact | `.github/agents/sdd-checklist-worker.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 190 | expected-artifact | `.github/agents/sdd-clarify-analyzer.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 191 | expected-artifact | `.github/agents/sdd-debt-fixer.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 192 | expected-artifact | `.github/agents/sdd-debt-governor.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 193 | expected-artifact | `.github/agents/sdd-implement-coordinator.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 194 | expected-artifact | `.github/agents/sdd-implement-executor.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 195 | expected-artifact | `.github/agents/sdd-observer-103-team-view.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 196 | expected-artifact | `.github/agents/sdd-observer-104-agents-run.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 197 | expected-artifact | `.github/agents/sdd-observer.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 198 | expected-artifact | `.github/agents/sdd-plan-coordinator.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 199 | expected-artifact | `.github/agents/sdd-plan-executor.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 200 | expected-artifact | `.github/agents/sdd-requirement-analyzer.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 201 | expected-artifact | `.github/agents/sdd-review-coordinator.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 202 | expected-artifact | `.github/agents/sdd-review-executor.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 203 | expected-artifact | `.github/agents/sdd-setup-executor.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 204 | expected-artifact | `.github/agents/sdd-stage-integrator.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 205 | expected-artifact | `.github/agents/sdd-stage-verifier.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 206 | expected-artifact | `.github/agents/sdd-task-coordinator.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 207 | expected-artifact | `.github/agents/sdd-task-executor.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 208 | expected-artifact | `.github/agents/skill-verifier.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 209 | expected-artifact | `.github/agents/structure-adjuster.agent.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 210 | expected-artifact | `.github/copilot-instructions.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 211 | expected-artifact | `.github/prompts/speckit.agents.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 212 | expected-artifact | `.github/prompts/speckit.analyze.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 213 | expected-artifact | `.github/prompts/speckit.anchor.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 214 | expected-artifact | `.github/prompts/speckit.checklist.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 215 | expected-artifact | `.github/prompts/speckit.clarify.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 216 | expected-artifact | `.github/prompts/speckit.constitution.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 217 | expected-artifact | `.github/prompts/speckit.decide.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 218 | expected-artifact | `.github/prompts/speckit.derive.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 219 | expected-artifact | `.github/prompts/speckit.docs.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 220 | expected-artifact | `.github/prompts/speckit.feature.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 221 | expected-artifact | `.github/prompts/speckit.feedback.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 222 | expected-artifact | `.github/prompts/speckit.goal.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 223 | expected-artifact | `.github/prompts/speckit.history.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 224 | expected-artifact | `.github/prompts/speckit.humanize.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 225 | expected-artifact | `.github/prompts/speckit.implement.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 226 | expected-artifact | `.github/prompts/speckit.improve.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 227 | expected-artifact | `.github/prompts/speckit.instructions.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 228 | expected-artifact | `.github/prompts/speckit.interview.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 229 | expected-artifact | `.github/prompts/speckit.measure.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 230 | expected-artifact | `.github/prompts/speckit.migrate.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 231 | expected-artifact | `.github/prompts/speckit.plan.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 232 | expected-artifact | `.github/prompts/speckit.requirements.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 233 | expected-artifact | `.github/prompts/speckit.research.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 234 | expected-artifact | `.github/prompts/speckit.review.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 235 | expected-artifact | `.github/prompts/speckit.sanitize.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 236 | expected-artifact | `.github/prompts/speckit.seal.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 237 | expected-artifact | `.github/prompts/speckit.session.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 238 | expected-artifact | `.github/prompts/speckit.skills.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 239 | expected-artifact | `.github/prompts/speckit.status.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 240 | expected-artifact | `.github/prompts/speckit.tasks.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 241 | expected-artifact | `.github/prompts/speckit.team.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 242 | expected-artifact | `.github/prompts/speckit.todo.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 243 | expected-artifact | `.github/prompts/speckit.tools.prompt.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 244 | expected-artifact | `.github/skills` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 245 | expected-artifact | `.opencode/agents/dogfood-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 246 | expected-artifact | `.opencode/agents/framework-engineer.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 247 | expected-artifact | `.opencode/agents/reporter.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 248 | expected-artifact | `.opencode/agents/sdd-analysis-worker.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 249 | expected-artifact | `.opencode/agents/sdd-checklist-worker.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 250 | expected-artifact | `.opencode/agents/sdd-clarify-analyzer.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 251 | expected-artifact | `.opencode/agents/sdd-debt-fixer.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 252 | expected-artifact | `.opencode/agents/sdd-debt-governor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 253 | expected-artifact | `.opencode/agents/sdd-implement-coordinator.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 254 | expected-artifact | `.opencode/agents/sdd-implement-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 255 | expected-artifact | `.opencode/agents/sdd-observer-103-team-view.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 256 | expected-artifact | `.opencode/agents/sdd-observer-104-agents-run.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 257 | expected-artifact | `.opencode/agents/sdd-observer.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 258 | expected-artifact | `.opencode/agents/sdd-plan-coordinator.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 259 | expected-artifact | `.opencode/agents/sdd-plan-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 260 | expected-artifact | `.opencode/agents/sdd-requirement-analyzer.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 261 | expected-artifact | `.opencode/agents/sdd-review-coordinator.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 262 | expected-artifact | `.opencode/agents/sdd-review-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 263 | expected-artifact | `.opencode/agents/sdd-setup-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 264 | expected-artifact | `.opencode/agents/sdd-stage-integrator.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 265 | expected-artifact | `.opencode/agents/sdd-stage-verifier.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 266 | expected-artifact | `.opencode/agents/sdd-task-coordinator.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 267 | expected-artifact | `.opencode/agents/sdd-task-executor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 268 | expected-artifact | `.opencode/agents/skill-verifier.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 269 | expected-artifact | `.opencode/agents/structure-adjuster.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 270 | expected-artifact | `.opencode/command/speckit.agents.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 271 | expected-artifact | `.opencode/command/speckit.analyze.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 272 | expected-artifact | `.opencode/command/speckit.anchor.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 273 | expected-artifact | `.opencode/command/speckit.checklist.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 274 | expected-artifact | `.opencode/command/speckit.clarify.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 275 | expected-artifact | `.opencode/command/speckit.constitution.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 276 | expected-artifact | `.opencode/command/speckit.decide.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 277 | expected-artifact | `.opencode/command/speckit.derive.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 278 | expected-artifact | `.opencode/command/speckit.docs.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 279 | expected-artifact | `.opencode/command/speckit.feature.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 280 | expected-artifact | `.opencode/command/speckit.feedback.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 281 | expected-artifact | `.opencode/command/speckit.goal.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 282 | expected-artifact | `.opencode/command/speckit.history.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 283 | expected-artifact | `.opencode/command/speckit.humanize.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 284 | expected-artifact | `.opencode/command/speckit.implement.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 285 | expected-artifact | `.opencode/command/speckit.improve.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 286 | expected-artifact | `.opencode/command/speckit.instructions.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 287 | expected-artifact | `.opencode/command/speckit.interview.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 288 | expected-artifact | `.opencode/command/speckit.measure.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 289 | expected-artifact | `.opencode/command/speckit.migrate.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 290 | expected-artifact | `.opencode/command/speckit.plan.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 291 | expected-artifact | `.opencode/command/speckit.requirements.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 292 | expected-artifact | `.opencode/command/speckit.research.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 293 | expected-artifact | `.opencode/command/speckit.review.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 294 | expected-artifact | `.opencode/command/speckit.sanitize.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 295 | expected-artifact | `.opencode/command/speckit.seal.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 296 | expected-artifact | `.opencode/command/speckit.session.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 297 | expected-artifact | `.opencode/command/speckit.skills.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 298 | expected-artifact | `.opencode/command/speckit.status.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 299 | expected-artifact | `.opencode/command/speckit.tasks.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 300 | expected-artifact | `.opencode/command/speckit.team.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 301 | expected-artifact | `.opencode/command/speckit.todo.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 302 | expected-artifact | `.opencode/command/speckit.tools.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 303 | expected-artifact | `.opencode/instructions.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 304 | expected-artifact | `.opencode/skills` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 305 | expected-artifact | `CLAUDE.md` | update | T047 | delete repo dogfooding removed-product artifact (FR-015; git history is backup) |
| 306 | expected-artifact | `tests/fixtures/ai_tools_support.py` | update | T005 | six-key fixture set, seed text, legacy/DSH/Qoder fixture helpers |
| 307 | expected-artifact | `tests/unit/test_ai_tools_support_matrix.py` | execute re-pin | T010 | core support-set batch A re-pin |
| 308 | expected-artifact | `tests/unit/test_tier_classification.py` | execute re-pin | T010 | core support-set batch A re-pin |
| 309 | expected-artifact | `tests/integration/test_ai_tools_init_all_assistants.py` | execute re-pin | T011 | integration ai-tools batch B re-pin |
| 310 | expected-artifact | `tests/integration/test_ai_tools_multi_assistant_coexistence.py` | execute re-pin | T011 | integration ai-tools batch B re-pin |
| 311 | expected-artifact | `tests/integration/test_ai_tools_instruction_preservation.py` | execute re-pin | T011 | integration ai-tools batch B re-pin |
| 312 | expected-artifact | `tests/contract/test_agent_render.py` | execute re-pin | T013 | Qoder render batch D re-pin |
| 313 | expected-artifact | `tests/contract/test_agent_render_migration.py` | execute re-pin | T013 | Qoder render batch D re-pin |
| 314 | expected-artifact | `tests/contract/test_agent_surface_docs.py` | execute re-pin | T013 | Qoder render batch D re-pin |
| 315 | expected-artifact | `tests/contract/test_capability_matrix_contract.py` | execute re-pin | T010 | core support-set batch A re-pin |
| 316 | expected-artifact | `tests/contract/test_cleanup_obsolete_assets.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 317 | expected-artifact | `tests/contract/test_render_trigger_cli.py` | execute re-pin | T013 | Qoder render batch D re-pin |
| 318 | expected-artifact | `tests/contract/test_tool_mapping.py` | execute re-pin | T010 | core support-set batch A re-pin |
| 319 | expected-artifact | `tests/contract/test_codex_init_contract.py` | execute re-pin | T010 | core support-set batch A re-pin |
| 320 | expected-artifact | `tests/contract/test_hermes_init_contract.py` | execute re-pin | T010 | core support-set batch A re-pin |
| 321 | expected-artifact | `tests/unit/test_qoder_bootstrap.py` | execute re-pin | T013 | Qoder render batch D re-pin |
| 322 | expected-artifact | `tests/contract/test_qoder_command_frontmatter.py` | execute re-pin | T013 | Qoder render batch D re-pin |
| 323 | expected-artifact | `tests/unit/test_init_summary_tiers.py` | execute re-pin | T010 | core support-set batch A re-pin |
| 324 | expected-artifact | `tests/contract/test_skills_symlink_regression.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 325 | expected-artifact | `tests/unit/test_ensure_symlink.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 326 | expected-artifact | `tests/unit/test_sanitize_checks_migration.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 327 | expected-artifact | `tests/unit/test_sanitize_checks_index.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 328 | expected-artifact | `tests/unit/test_migrate_planner.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 329 | expected-artifact | `tests/contract/test_migrate_engine_contract.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 330 | expected-artifact | `tests/contract/test_sdd_diffusion.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 331 | expected-artifact | `tests/contract/test_line_registration_wiring.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 332 | expected-artifact | `tests/contract/test_agent_dispatch_mechanism.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 333 | expected-artifact | `tests/integration/test_init_agents.py` | execute re-pin | T013 | Qoder render batch D re-pin |
| 334 | expected-artifact | `tests/integration/test_persistent_agent_lifecycle.py` | execute re-pin | T013 | Qoder render batch D re-pin |
| 335 | expected-artifact | `tests/contract/test_mirror_root_guard.py` | execute re-pin | T013 | Qoder render batch D re-pin |
| 336 | expected-artifact | `tests/conftest.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 337 | expected-artifact | `tests/unit/test_core_workspace_asset_preservation.py` | execute re-pin | T010 | core support-set batch A re-pin |
| 338 | expected-artifact | `tests/integration/test_hermes_init.py` | execute re-pin | T011 | integration ai-tools batch B re-pin |
| 339 | expected-artifact | `tests/integration/test_ai_tools_refresh_isolation.py` | execute re-pin | T011 | integration ai-tools batch B re-pin |
| 340 | expected-artifact | `tests/integration/test_ai_tools_repeat_run_idempotence.py` | execute re-pin | T011 | integration ai-tools batch B re-pin |
| 341 | expected-artifact | `tests/integration/test_ai_tools_validation_summary.py` | execute re-pin | T011 | integration ai-tools batch B re-pin |
| 342 | expected-artifact | `tests/integration/test_ai_tools_partial_core_repair.py` | execute re-pin | T011 | integration ai-tools batch B re-pin |
| 343 | expected-artifact | `tests/contract/test_status_digest.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 344 | expected-artifact | `tests/contract/test_fast_fail_discipline.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 345 | expected-artifact | `tests/contract/test_proactive_trigger_section.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 346 | expected-artifact | `tests/contract/test_tools_domain.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 347 | expected-artifact | `tests/contract/test_analyze_report_persistence.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 348 | expected-artifact | `tests/contract/test_anchor_command_surface.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 349 | expected-artifact | `tests/contract/test_closure_hard_gate.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 350 | expected-artifact | `tests/contract/test_decision_batch_contract.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 351 | expected-artifact | `tests/contract/test_feedback_command_template.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 352 | expected-artifact | `tests/contract/test_feedback_two_path_routing.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 353 | expected-artifact | `tests/contract/test_glossary_mechanism.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 354 | expected-artifact | `tests/contract/test_goal_migration.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 355 | expected-artifact | `tests/contract/test_goal_targets_engine.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 356 | expected-artifact | `tests/contract/test_path_time_positioning_engine.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 357 | expected-artifact | `tests/contract/test_path_time_positioning_wiring.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 358 | expected-artifact | `tests/contract/test_pin_audit_wiring.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 359 | expected-artifact | `tests/contract/test_session_command_surface.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 360 | expected-artifact | `tests/contract/test_stateful_skill_surfaces.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 361 | expected-artifact | `tests/contract/test_summary_trigger.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 362 | expected-artifact | `tests/contract/test_team_command_routing.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 363 | expected-artifact | `tests/unit/test_docs_obligation_reuse.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 364 | expected-artifact | `tests/integration/test_path_time_positioning_init.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 365 | expected-artifact | `tests/contract/test_checklist_gate.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 366 | expected-artifact | `tests/contract/test_surface_interface_contract.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 367 | expected-artifact | `tests/unit/test_cli_toml_command_render.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 368 | expected-artifact | `tests/integration/test_shared_dir_install.py` | execute re-pin | T011 | integration ai-tools batch B re-pin |
| 369 | expected-artifact | `tests/integration/test_specify_gitignore_install.py` | execute re-pin | T011 | integration ai-tools batch B re-pin |
| 370 | expected-artifact | `tests/contract/test_upgrade_end_state.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 371 | expected-artifact | `tests/contract/test_git_workflow_observe.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 372 | expected-artifact | `tests/unit/test_initialization_result_summary.py` | execute re-pin | T012 | cleanup/migrate/helper batch C re-pin |
| 373 | expected-artifact | `tests/contract/test_client_improve_loop.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 374 | expected-artifact | `tests/contract/test_derive_command_surface.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 375 | expected-artifact | `tests/contract/test_expression_gate_wiring.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 376 | expected-artifact | `tests/contract/test_humanize_command_surface.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 377 | expected-artifact | `tests/contract/test_run_checks.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 378 | expected-artifact | `tests/contract/test_sanitize_renumber_lane.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 379 | expected-artifact | `tests/contract/test_sanitize_retention_lane.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 380 | expected-artifact | `tests/contract/test_sanitize_template.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 381 | expected-artifact | `tests/contract/test_teaching_surfaces.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 382 | expected-artifact | `tests/contract/test_team_view_command.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 383 | expected-artifact | `tests/contract/test_migrate_distribution_assembly.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 384 | expected-artifact | `tests/integration/test_claude_validation.py` | update | T016 | delete removed-only test |
| 385 | expected-artifact | `tests/integration/test_sanitize_us2.py` | execute re-pin | T015 | dogfooding/sanitize/migrate batch F re-pin |
| 386 | expected-artifact | `tests/contract/test_agent_chain_guards.py` | execute re-pin | T013 | Qoder render batch D re-pin |
| 387 | expected-artifact | `tests/contract/test_agents_run_command_contract.py` | execute re-pin | T014 | dogfooding copy/alias batch E re-pin |
| 388 | expected-artifact | `tests/contract/test_agent_support_set_contract.py` | produce | T006, T049 | new guard: six-key support set, rejection, aliases, docs matrix projection |
| 389 | expected-artifact | `tests/contract/test_legacy_asset_cleanup_contract.py` | produce | T007 | new guard: four legacy kinds, preserve reasons, init/migrate same source |
| 390 | expected-artifact | `tests/contract/test_deepseek_harness_contract.py` | produce | T008 | new guard: DSH config/init/SKILL bundle/coverage/docs facts |
| 391 | expected-artifact | `tests/contract/test_qoder_family_render_contract.py` | produce | T009 | new guard: Qoder three-key profiles/shared render/unmapped/manifest/reject |
| 392 | expected-artifact | `tests/unit/test_claude_command_generation.py` | update | T016 | delete removed-only test |
| 393 | expected-artifact | `tests/unit/test_claude_ignore_policy.py` | update | T016 | delete removed-only test |
| 394 | expected-artifact | `tests/unit/test_copilot_layout.py` | update | T016 | delete removed-only test |
| 395 | expected-artifact | `tests/integration/test_claude_refresh.py` | update | T016 | delete removed-only test |
| 396 | expected-artifact | `.specify/features/138-agent-support-rebalance.md` | update | T056, T068 | detail: implement record, then close-out Planned→Implemented |
| 397 | expected-artifact | `.specify/features.md` | update | T056, T068 | 138 row: implement record, then close-out status flip; Total Features 132 |
| 398 | affected-pinned-test | `tests/fixtures/ai_tools_support.py` | execute re-pin | T005 | F-1, F-3, F-8, F-10 — re-pin current→expected per feature-ref §6 |
| 399 | affected-pinned-test | `tests/contract/test_agent_support_set_contract.py` | produce | T006, T049 | new guard (F-1…F-12 coverage) — new guard created to cover the affected fact classes |
| 400 | affected-pinned-test | `tests/contract/test_legacy_asset_cleanup_contract.py` | produce | T007 | new guard (F-2, F-3, F-5, F-10, F-11) — new guard created to cover the affected fact classes |
| 401 | affected-pinned-test | `tests/contract/test_deepseek_harness_contract.py` | produce | T008 | new guard (F-1…F-12 coverage) — new guard created to cover the affected fact classes |
| 402 | affected-pinned-test | `tests/contract/test_qoder_family_render_contract.py` | produce | T009 | new guard (F-1, F-4, F-7, F-9, F-12) — new guard created to cover the affected fact classes |
| 403 | affected-pinned-test | `tests/unit/test_ai_tools_support_matrix.py` | execute re-pin | T010 | F-1, F-6, F-8, F-10, F-12 — re-pin current→expected per feature-ref §6 |
| 404 | affected-pinned-test | `tests/unit/test_tier_classification.py` | execute re-pin | T010 | F-1, F-6, F-8, F-10, F-12 — re-pin current→expected per feature-ref §6 |
| 405 | affected-pinned-test | `tests/contract/test_tool_mapping.py` | execute re-pin | T010 | F-1, F-6, F-8, F-10, F-12 — re-pin current→expected per feature-ref §6 |
| 406 | affected-pinned-test | `tests/contract/test_capability_matrix_contract.py` | execute re-pin | T010 | F-1, F-6, F-8, F-10, F-12 — re-pin current→expected per feature-ref §6 |
| 407 | affected-pinned-test | `tests/contract/test_codex_init_contract.py` | execute re-pin | T010 | F-1, F-6, F-8, F-10, F-12 — re-pin current→expected per feature-ref §6 |
| 408 | affected-pinned-test | `tests/contract/test_hermes_init_contract.py` | execute re-pin | T010 | F-1, F-6, F-8, F-10, F-12 — re-pin current→expected per feature-ref §6 |
| 409 | affected-pinned-test | `tests/unit/test_init_summary_tiers.py` | execute re-pin | T010 | F-1, F-6, F-8, F-10, F-12 — re-pin current→expected per feature-ref §6 |
| 410 | affected-pinned-test | `tests/unit/test_core_workspace_asset_preservation.py` | execute re-pin | T010 | F-1, F-6, F-8, F-10, F-12 — re-pin current→expected per feature-ref §6 |
| 411 | affected-pinned-test | `tests/integration/test_ai_tools_init_all_assistants.py` | execute re-pin | T011 | F-2, F-3, F-8, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 412 | affected-pinned-test | `tests/integration/test_ai_tools_multi_assistant_coexistence.py` | execute re-pin | T011 | F-2, F-3, F-8, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 413 | affected-pinned-test | `tests/integration/test_ai_tools_instruction_preservation.py` | execute re-pin | T011 | F-2, F-3, F-8, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 414 | affected-pinned-test | `tests/integration/test_ai_tools_refresh_isolation.py` | execute re-pin | T011 | F-2, F-3, F-8, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 415 | affected-pinned-test | `tests/integration/test_ai_tools_repeat_run_idempotence.py` | execute re-pin | T011 | F-2, F-3, F-8, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 416 | affected-pinned-test | `tests/integration/test_ai_tools_validation_summary.py` | execute re-pin | T011 | F-2, F-3, F-8, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 417 | affected-pinned-test | `tests/integration/test_ai_tools_partial_core_repair.py` | execute re-pin | T011 | F-2, F-3, F-8, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 418 | affected-pinned-test | `tests/integration/test_hermes_init.py` | execute re-pin | T011 | F-2, F-3, F-8, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 419 | affected-pinned-test | `tests/integration/test_shared_dir_install.py` | execute re-pin | T011 | F-2, F-3, F-8, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 420 | affected-pinned-test | `tests/integration/test_specify_gitignore_install.py` | execute re-pin | T011 | F-2, F-3, F-8, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 421 | affected-pinned-test | `tests/contract/test_cleanup_obsolete_assets.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 422 | affected-pinned-test | `tests/contract/test_checklist_gate.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 423 | affected-pinned-test | `tests/contract/test_tools_domain.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 424 | affected-pinned-test | `tests/contract/test_migrate_engine_contract.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 425 | affected-pinned-test | `tests/unit/test_migrate_planner.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 426 | affected-pinned-test | `tests/contract/test_skills_symlink_regression.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 427 | affected-pinned-test | `tests/unit/test_ensure_symlink.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 428 | affected-pinned-test | `tests/contract/test_surface_interface_contract.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 429 | affected-pinned-test | `tests/unit/test_cli_toml_command_render.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 430 | affected-pinned-test | `tests/unit/test_initialization_result_summary.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 431 | affected-pinned-test | `tests/contract/test_upgrade_end_state.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 432 | affected-pinned-test | `tests/contract/test_git_workflow_observe.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 433 | affected-pinned-test | `tests/conftest.py` | execute re-pin | T012 | F-2, F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 434 | affected-pinned-test | `tests/contract/test_agent_render.py` | execute re-pin | T013 | F-2, F-4, F-9, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 435 | affected-pinned-test | `tests/contract/test_agent_render_migration.py` | execute re-pin | T013 | F-2, F-4, F-9, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 436 | affected-pinned-test | `tests/contract/test_render_trigger_cli.py` | execute re-pin | T013 | F-2, F-4, F-9, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 437 | affected-pinned-test | `tests/contract/test_agent_chain_guards.py` | execute re-pin | T013 | F-2, F-4, F-9, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 438 | affected-pinned-test | `tests/contract/test_agent_surface_docs.py` | execute re-pin | T013 | F-2, F-4, F-9, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 439 | affected-pinned-test | `tests/unit/test_qoder_bootstrap.py` | execute re-pin | T013 | F-2, F-4, F-9, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 440 | affected-pinned-test | `tests/contract/test_qoder_command_frontmatter.py` | execute re-pin | T013 | F-2, F-4, F-9, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 441 | affected-pinned-test | `tests/integration/test_init_agents.py` | execute re-pin | T013 | F-2, F-4, F-9, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 442 | affected-pinned-test | `tests/integration/test_persistent_agent_lifecycle.py` | execute re-pin | T013 | F-2, F-4, F-9, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 443 | affected-pinned-test | `tests/contract/test_mirror_root_guard.py` | execute re-pin | T013 | F-2, F-4, F-9, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 444 | affected-pinned-test | `tests/contract/test_analyze_report_persistence.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 445 | affected-pinned-test | `tests/contract/test_anchor_command_surface.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 446 | affected-pinned-test | `tests/contract/test_agents_run_command_contract.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 447 | affected-pinned-test | `tests/contract/test_decision_batch_contract.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 448 | affected-pinned-test | `tests/contract/test_feedback_command_template.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 449 | affected-pinned-test | `tests/contract/test_feedback_two_path_routing.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 450 | affected-pinned-test | `tests/contract/test_glossary_mechanism.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 451 | affected-pinned-test | `tests/contract/test_goal_migration.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 452 | affected-pinned-test | `tests/contract/test_goal_targets_engine.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 453 | affected-pinned-test | `tests/contract/test_path_time_positioning_engine.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 454 | affected-pinned-test | `tests/contract/test_path_time_positioning_wiring.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 455 | affected-pinned-test | `tests/contract/test_pin_audit_wiring.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 456 | affected-pinned-test | `tests/contract/test_session_command_surface.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 457 | affected-pinned-test | `tests/contract/test_stateful_skill_surfaces.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 458 | affected-pinned-test | `tests/contract/test_summary_trigger.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 459 | affected-pinned-test | `tests/contract/test_team_command_routing.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 460 | affected-pinned-test | `tests/contract/test_status_digest.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 461 | affected-pinned-test | `tests/contract/test_fast_fail_discipline.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 462 | affected-pinned-test | `tests/contract/test_proactive_trigger_section.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 463 | affected-pinned-test | `tests/contract/test_closure_hard_gate.py` | execute re-pin | T014 | F-3, F-5, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 464 | affected-pinned-test | `tests/unit/test_sanitize_checks_migration.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 465 | affected-pinned-test | `tests/unit/test_sanitize_checks_index.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 466 | affected-pinned-test | `tests/contract/test_sdd_diffusion.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 467 | affected-pinned-test | `tests/contract/test_line_registration_wiring.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 468 | affected-pinned-test | `tests/contract/test_agent_dispatch_mechanism.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 469 | affected-pinned-test | `tests/contract/test_client_improve_loop.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 470 | affected-pinned-test | `tests/contract/test_derive_command_surface.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 471 | affected-pinned-test | `tests/contract/test_expression_gate_wiring.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 472 | affected-pinned-test | `tests/contract/test_humanize_command_surface.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 473 | affected-pinned-test | `tests/contract/test_run_checks.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 474 | affected-pinned-test | `tests/contract/test_sanitize_renumber_lane.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 475 | affected-pinned-test | `tests/contract/test_sanitize_retention_lane.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 476 | affected-pinned-test | `tests/contract/test_sanitize_template.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 477 | affected-pinned-test | `tests/contract/test_teaching_surfaces.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 478 | affected-pinned-test | `tests/contract/test_team_view_command.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 479 | affected-pinned-test | `tests/contract/test_migrate_distribution_assembly.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 480 | affected-pinned-test | `tests/integration/test_sanitize_us2.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 481 | affected-pinned-test | `tests/unit/test_docs_obligation_reuse.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 482 | affected-pinned-test | `tests/integration/test_path_time_positioning_init.py` | execute re-pin | T015 | F-2, F-3, F-10, F-11, F-12 — re-pin current→expected per feature-ref §6 |
| 483 | affected-pinned-test | `tests/unit/test_claude_command_generation.py` | update | T016 | F-2, F-10, F-11 (removed-only delete) — delete removed-only test |
| 484 | affected-pinned-test | `tests/unit/test_claude_ignore_policy.py` | update | T016 | F-2, F-10, F-11 (removed-only delete) — delete removed-only test |
| 485 | affected-pinned-test | `tests/unit/test_copilot_layout.py` | update | T016 | F-2, F-10, F-11 (removed-only delete) — delete removed-only test |
| 486 | affected-pinned-test | `tests/integration/test_claude_refresh.py` | update | T016 | F-2, F-10, F-11 (removed-only delete) — delete removed-only test |
| 487 | affected-pinned-test | `tests/integration/test_claude_validation.py` | update | T016 | F-2, F-10, F-11 (removed-only delete) — delete removed-only test |

- **Sources**: exactly the plan's `## Fact Impact Sweep` affected entries (F-1…F-12 → 90 affected test files = 81 modify + 4 create + 5 delete) and the plan's `### Expected Artifact Set` 397 members (standard 10 + feature-delivery 295 + pinned-test 90 + lifecycle 2). No row names an entry the plan does not carry.
- **Actions**: `produce` the artifact, `update` it, `execute re-pin` for an affected pinned test, or `verify` only for standard-spec-stage members produced by an earlier stage or consumed at baseline/closure.
- Every affected entry and every member is claimed by at least one row whose owning task performs that action; an unclaimed entry or uncovered member blocks completion and the remedy is a row, never dropping the entry.
- **Distribution note**: the 182 repo dogfooding removal paths (`.claude/agents` 25 / `.claude/commands` 33 / `.github/agents` 25 / `.github/prompts` 33 / `.opencode/agents` 25 / `.opencode/command` 33 + 8 root/alias/ignore/skills entries) and the 39 `.qoder/agents/*.agent.md` re-renders each carry their own row; the 3 Qoder keys share one `.qoder/commands` generation set.

## Format

`- [ ] Tnnn [P?] [USn?] description with file path — 承载 FR-xxx, SC-xxx [green: contracts/<file>#<C-NN>]` 加可选方括号 blockedBy 依赖标签，单行（含文件路径），任务 ID 按执行序顺序编号；`[green: contracts/<file>#<C-NN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用方括号 blockedBy 列表标签（括号形态归模板 § Format）；故事标签 `[USn]` 仅出现于用户故事阶段行（Setup / Foundational / Polish 为零）；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有唯一测试入口 `scripts/bash/run-tests.sh` + 本地 git CLI），故无 Environment Prerequisites 节。

**双身份与镜像纪律**：框架源在 `src/`、`templates/`、`shared/`、`scripts/`、`skills/`、`docs/`、`README.md`；`.specify/` 下为运行时投影，只由 `scripts/python/sync-mirrors.py --write` 生成（禁止手改镜像）；per-tool 副本只由 `scripts/python/regen-command-copies.py --write` 生成（共享 `.qoder/commands` 去重后取官方序首 key `qodercli`；不重建 `.specify/templates/commands/`）。读面：`requirements.md` / `plan.md` / `research.md` / `data-model.md` / `contracts/` / `quickstart.md` / `feature-ref.md` 只读消费（PLAN CONSTRAINT：任何 plan-owned 改动只允许 minor 并以 `PLAN-EDIT:` 声明；本阶段零 plan-owned 改动）；规格子树证据落 `.specify/specs/138-agent-support-rebalance/`（`test-evidence/`、`notes/`、`coverage-baseline.txt`、`verification.md`）。

**测试唯一入口**：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh <路径/参数>`（单节点/单文件 `--serial`、一般小集 `--workers 4`、全量仅按 136 两槽位约定，本阶段文档型不运行测试）；本阶段 E3 `stage-status` 行记 `status=not-run-docs-only`（`test-evidence/tasks.jsonl`）；红跑、守卫与变异演练在 implement 阶段经该入口执行。

**Gitignore Discipline（宪法 XXVI；owner：`.specify/shared/guidelines/gitignore-discipline.md`）两检查点**：① 首次写入仓库内 scratch/运行期路径前运行 `python3 .specify/scripts/python/gitignore-gate.py check-ignore <path>`，`ignored` 才可写；`not-ignored` 时先落 ignore 规则或改用受制裁根 `.specify/.tmp/`（`notes/`、`test-evidence/` 属意图交付物/dated record，按其类目放行）；② 每次 staging/commit 前运行 `python3 .specify/scripts/python/gitignore-gate.py classify --intended <explicit paths> -- <candidate paths>` 门控候选路径（调用点接线 `.specify/shared/workflow/artifact-commit-step.md`）。

## Premise Verification (generation-time measurements, 2026-12-24)

```text
$ git rev-parse HEAD
0bf315d90d859a9cbe238682bde1156fe8db1688   # stage_base for tasks.jsonl; feature base 9c5b6398f784ecbb6fd8066d29ea4b632d539d79
$ grep -cE '^- \*\*FR-[0-9]{3}\*\*:' .specify/specs/138-agent-support-rebalance/requirements.md
22
$ grep -cE '^- \*\*SC-[0-9]{3}\*\*:' .specify/specs/138-agent-support-rebalance/requirements.md
11
$ grep -cE '^\| `STR-[0-9]{3}`' .specify/specs/138-agent-support-rebalance/requirements.md
12
# Naive occurrence count `grep -oE 'STR-[0-9]{3}' | wc -l` = 85 references, not definitions; definition denominator is the 12 table rows.
$ python3 .specify/scripts/python/clause_extract.py .specify/specs/138-agent-support-rebalance/contracts/*.contract.md
command-and-render.contract.md	form=md-bold-closed	clauses=16
rejection-cleanup-and-closeout.contract.md	form=md-bold-closed	clauses=18
support-set-and-profiles.contract.md	form=md-bold-closed	clauses=14
# 48 clauses = 14 + 16 + 18 (C-01…C-48 contiguous); naive `grep -oE 'C-[0-9]+' contracts/*.md` over-counts prose references.
$ awk '/^### Expected Artifact Set/,/^### Mirror Obligations/' .specify/specs/138-agent-support-rebalance/plan.md | grep -c '^| `'
397
$ ls templates/commands/*.md | wc -l
33
$ git ls-files .qoder/agents | wc -l ; git ls-files .qoder/commands | wc -l
39
33
$ python3 -c "import json;print(len(json.load(open('.specify/agents/.render-manifest.json'))['entries']))"
28
$ grep -nE 'maxTurns|^color:' .qoder/agents/*.agent.md | wc -l
76
$ git ls-files CLAUDE.md .claudeignore .claude/agents .claude/commands .claude/project_rules.md .claude/skills .github/agents .github/prompts .github/copilot-instructions.md .github/skills .opencode/agents .opencode/command .opencode/instructions.md .opencode/skills | wc -l
182
$ grep -c '^| 138 ' .specify/features.md ; grep -oE '^\*\*Total Features\*\*: [0-9]+' .specify/features.md ; grep -cE '^\| [0-9]{3} ' .specify/features.md
1
**Total Features**: 132
132
$ python3 - <<'PY'  # Input verbatim window: payload between `User description: "` and closing quote
chars=310 bytes=440 sha256=e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a
PY
$ python3 .specify/scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (147 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/{check-prerequisites,generate-instructions,run-tests}.sh <- scripts/bash/...: ok
projected[python-version-bridge] .specify/scripts/python/{script-interface-check,script_interface_cli,sync-mirrors}.py <- scripts/python/...: ok
ok    shared/ == .specify/shared/ (153 files, byte-identical)
rc=0
$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
rc=0
```

- 全部 EAS 成员存在性：397 成员中 388 已存在；9 为待创建成员（`tasks.md`、`verification.md`、`docs/reference/cli/{deepseek-harness,qoder,qoder-ide}.md`、4 个新守卫 `tests/contract/test_{agent_support_set_contract,legacy_asset_cleanup_contract,deepseek_harness_contract,qoder_family_render_contract}.py`）：`tasks.md` 由本 tasks 阶段产出，`verification.md` 由 T065，3 篇文档页由 T029/T044，4 个新守卫由 T006–T009 产出。
- `requirements.md` 386 行 / `plan.md` 793 行 / `feature-ref.md` 240 / `quickstart.md` 206 / `data-model.md` 228 / `research.md` 249；**Input** 逐字不变（310 字符 / 440 字节 / SHA-256 `e7a4aa7e…`）；datestamp 2026-12-24。
- 完整读数与命令输出另存 `test-evidence/tasks-measurements.txt`、`test-evidence/tasks-baseline-mirrors.txt`。

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 在 implement 起点先执行唯一一次全量 baseline 槽位（E2），再冻结测量、条款覆盖基线与委托逐字复核；四条 Setup 行写目标互不相交。

- [ ] T001 Execute the implement-start full-suite baseline slot (E2; the only full run in implement — closure slot belongs to driver/integrator): before any other task run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/138-agent-support-rebalance/baseline-failed.txt`; record command, exit code, passed/failed counts and failed-names path `.specify/specs/138-agent-support-rebalance/baseline-failed.txt` (unique two-slot spelling owned by `skills/external/sdd-loop-driver/references/efficiency-model.md` §2) in `.specify/specs/138-agent-support-rebalance/notes/pre-change-measurements.md`; the E2 baseline row recording follows the driver-owned two-slot protocol — 承载 FR-017, SC-009
- [ ] T002 [P] [blockedBy: T001] Create `.specify/specs/138-agent-support-rebalance/notes/` and record pre-change measurements in `.specify/specs/138-agent-support-rebalance/notes/pre-change-measurements.md` (task-generation readings in `.specify/specs/138-agent-support-rebalance/test-evidence/tasks-measurements.txt`): re-derive with their commands the counts on read-only `.specify/specs/138-agent-support-rebalance/requirements.md` (22 FR / 11 SC / 12 shared strings), read-only `.specify/specs/138-agent-support-rebalance/contracts/*.contract.md` (48 clauses = 14 + 16 + 18, `md-bold-closed`), EAS 397 members (awk over read-only `.specify/specs/138-agent-support-rebalance/plan.md`), `templates/commands/*.md` 33 stems, `.qoder/agents` 39 files (76 `maxTurns`/`color:` lines), `.qoder/commands` 33 files, `.specify/agents/.render-manifest.json` 28 entries, 182 repo dogfooding removal paths, `sync-mirrors.py --check` rc 0 and `regen-command-copies.py --check` rc 0; run `python3 .specify/scripts/python/gitignore-gate.py check-ignore` on the first-written scratch probe path `.specify/.tmp/probe-138-check` before creating any temp fixture — 承载 FR-017, FR-020, SC-009, SC-011
- [ ] T003 [P] [blockedBy: T001] Confirm/re-freeze the clause coverage baseline in `.specify/specs/138-agent-support-rebalance/coverage-baseline.txt` via `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/138-agent-support-rebalance --freeze > .specify/specs/138-agent-support-rebalance/coverage-baseline.txt` (tasks stage froze 787 lines = 2 header + 785 names, `base-sha: 0bf315d90d85`, files 466) and record the claim-time accounting run `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/138-agent-support-rebalance` (claimed 48 / FR 22/22 / uncovered-beyond-baseline 0 / status ok) in `.specify/specs/138-agent-support-rebalance/test-evidence/coverage-accounting.txt` — 承载 FR-017, SC-009
- [ ] T004 [P] [blockedBy: T001] Re-verify the commission `**Input**` payload of read-only `.specify/specs/138-agent-support-rebalance/requirements.md` byte-for-byte against the persistent canonical reference (310 Unicode chars; UTF-8 440 bytes; SHA-256 `e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a`; window = payload between `User description: "` prefix and closing quote; snapshot read-only `.specify/specs/138-agent-support-rebalance/test-evidence/verbatim-check.txt`), record the comparison in `.specify/specs/138-agent-support-rebalance/test-evidence/verbatim-check-tasks.txt`; confirm the plan-owned artifacts (`plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, `feature-ref.md`) carry zero tasks-stage diff — 承载 FR-001, FR-018, SC-010, SC-011

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: fixture 与 4 个新守卫创建、受影响 pin 测试改写及红跑（T005–T018）是一切实现编辑的阻塞前提。改写后的新守卫在 `new guards (T006–T009)` 红跑块对当前旧支持集/缺失实现判红，重钉测试在 `re-pinned tests (T010–T015)` 红跑块对旧 pin 判红。

**⚠️ CRITICAL**: 任何实现编辑（T019 起）MUST NOT 先于 T017 的红跑记录；基线槽位已在 T001 落盘（唯一拼写 `.specify/specs/138-agent-support-rebalance/baseline-failed.txt`），T018 复核其指针并记录 GATE-1 比较形式；4 个新守卫只在 T006–T009 创建一次。

- [ ] T005 [blockedBy: T002,T003,T004] Rewrite fixture `tests/fixtures/ai_tools_support.py` for the six-key support set: `_OFFICIAL_ASSISTANTS = ["codex","qodercli","deepseek-harness","hermes","qoder","qoder-ide"]`; seed constitution text lists the six products (Codex CLI, Qoder CLI, DeepSeek Harness, Hermes Agent, Qoder Desktop, Qoder IDE); remove eager `claudeignore-template` creation (keep legacy fixture parameterisation for `.claudeignore` digest fixtures); add DeepSeek Harness/Qoder fixture helpers (`.dsh/skills/speckit-<stem>/SKILL.md`, shared `.qoder/agents`, four-kind legacy candidate builders); keep every fixture surface path existence-checked — 承载 FR-017, SC-009
- [ ] T006 [P] [blockedBy: T005] Create contract guard module `tests/contract/test_agent_support_set_contract.py` (new behavior, red-first): six-key closed set/order `get_official_assistants`, `AGENT_CONFIG` entry fields, derived-table closed sets/removed-key absence, profile fields, folder uniqueness Qoder family exception, `.qoder/` detection three keys / `.dsh/` detection / removed dirs no keys; `specify init --ai` removed/unknown/case/whitespace plus `--ignore-agent-tools` exit 1 zero-write message elements and six-key list; `specify render-agents --ai` legal values and rejection exit 2 zero-write; default `codex`; `specify check` six keys; alias generator closed set; sanitize/research lists; docs six-row matrix projection + differences + DSH source/assumption tables + deleted pages + glossary conflict; historical read-only and structural invariants — 承载 FR-002, FR-003, FR-004, FR-007, FR-009, FR-010, FR-011, FR-013, FR-014, FR-016, FR-017, FR-021, SC-001, SC-002, SC-005, SC-006, SC-007, SC-008
- [ ] T007 [P] [blockedBy: T005] Create contract guard module `tests/contract/test_legacy_asset_cleanup_contract.py` (red-first): four legacy candidate kinds (`removed-command`, `removed-compat-symlink`, `removed-ignore-file` digest `a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8`, `removed-rendered-agent`), preserve reasons closed set (`digest-mismatch`, `manifest-hash-mismatch`, `symlink-target-mismatch`, `wrong-type`), sorting `(path,kind)`/`(path,reason)`, key-independence, init/migrate same-source, idempotence, non-candidate user/dir/Qoder zero-touch and unreported, candidate preserved items reported with closed reasons, manifest entry sync/stale cleanup, migrate dry-run zero-write/apply archive-first/notes `legacy-preserved`, existing obsolete regression — 承载 FR-005, FR-017, SC-003, SC-009
- [ ] T008 [P] [blockedBy: T005] Create contract guard module `tests/contract/test_deepseek_harness_contract.py` (red-first): `AGENT_CONFIG["deepseek-harness"]`/profile (`arg_format` None, `command_format` "SKILL.md", tier2, instructions `AGENTS.md`, no ignore/skills link/agent annotated), init skips CLI check, `.dsh/skills/speckit-<stem>/SKILL.md` 33 bundles with exact three-field frontmatter (`name`, `description` from short-description fallback description, `user-invocable: true`), illegal stem failure, body marker + fixed input convention line + `$ARGUMENTS` literal + `{ARGS}` empty + `__AGENT__` + `rewrite_paths`, repeat idempotence, no `.dsh/commands`/`.dshignore`/`.dsh/skills` symlink, annotated render reject, coverage 100%, docs sources/assumption/prototype exclusion — 承载 FR-007, FR-008, FR-009, FR-017, FR-022, SC-004, SC-009
- [ ] T009 [P] [blockedBy: T005] Create contract guard module `tests/contract/test_qoder_family_render_contract.py` (red-first): three-key profiles/URLs/requires_cli/tier/annotated-render, shared `.qoder/commands` single set, shared `.qoder/agents/{slug}.agent.md` common fields (`name`/`description`/`model`/`tools`/`skills`) no `maxTurns`/`color`, unmapped sorted deduped + distinct key names report, single manifest entry, dual-key byte-identical/alternating idempotence, `--ai qoder` reject exit 2 zero-write, folder exception/detect three keys, migration docs, difference table — 承载 FR-010, FR-011, FR-012, FR-017, SC-005, SC-006, SC-009
- [ ] T010 [P] [blockedBy: T005] Re-pin core support-set pinned tests batch A to the six-key contract: `tests/unit/test_ai_tools_support_matrix.py`, `tests/unit/test_tier_classification.py`, `tests/contract/test_tool_mapping.py`, `tests/contract/test_capability_matrix_contract.py`, `tests/contract/test_codex_init_contract.py`, `tests/contract/test_hermes_init_contract.py`, `tests/unit/test_init_summary_tiers.py`, `tests/unit/test_core_workspace_asset_preservation.py` (update pins only; keep every retained-behavior assertion) — 承载 FR-013, FR-017, SC-001, SC-002, SC-009
- [ ] T011 [P] [blockedBy: T005] Re-pin integration ai-tools pinned tests batch B: `tests/integration/test_ai_tools_init_all_assistants.py`, `tests/integration/test_ai_tools_multi_assistant_coexistence.py`, `tests/integration/test_ai_tools_instruction_preservation.py`, `tests/integration/test_ai_tools_refresh_isolation.py`, `tests/integration/test_ai_tools_repeat_run_idempotence.py`, `tests/integration/test_ai_tools_validation_summary.py`, `tests/integration/test_ai_tools_partial_core_repair.py`, `tests/integration/test_hermes_init.py`, `tests/integration/test_shared_dir_install.py`, `tests/integration/test_specify_gitignore_install.py` — 承载 FR-004, FR-013, FR-017, SC-001, SC-002, SC-009
- [ ] T012 [P] [blockedBy: T005] Re-pin cleanup/migrate/helper pinned tests batch C: `tests/contract/test_cleanup_obsolete_assets.py`, `tests/contract/test_checklist_gate.py`, `tests/contract/test_tools_domain.py`, `tests/contract/test_migrate_engine_contract.py`, `tests/unit/test_migrate_planner.py`, `tests/contract/test_skills_symlink_regression.py`, `tests/unit/test_ensure_symlink.py`, `tests/contract/test_surface_interface_contract.py`, `tests/unit/test_cli_toml_command_render.py`, `tests/unit/test_initialization_result_summary.py`, `tests/contract/test_upgrade_end_state.py`, `tests/contract/test_git_workflow_observe.py`, `tests/conftest.py` — 承载 FR-005, FR-014, FR-017, SC-003, SC-007, SC-009
- [ ] T013 [P] [blockedBy: T005] Re-pin Qoder render pinned tests batch D: `tests/contract/test_agent_render.py`, `tests/contract/test_agent_render_migration.py`, `tests/contract/test_render_trigger_cli.py`, `tests/contract/test_agent_chain_guards.py`, `tests/contract/test_agent_surface_docs.py`, `tests/unit/test_qoder_bootstrap.py`, `tests/contract/test_qoder_command_frontmatter.py`, `tests/integration/test_init_agents.py`, `tests/integration/test_persistent_agent_lifecycle.py`, `tests/contract/test_mirror_root_guard.py` — 承载 FR-010, FR-011, FR-017, SC-005, SC-006, SC-009
- [ ] T014 [P] [blockedBy: T005] Re-pin dogfooding copy/alias consumer tests batch E: `tests/contract/test_analyze_report_persistence.py`, `tests/contract/test_anchor_command_surface.py`, `tests/contract/test_agents_run_command_contract.py`, `tests/contract/test_decision_batch_contract.py`, `tests/contract/test_feedback_command_template.py`, `tests/contract/test_feedback_two_path_routing.py`, `tests/contract/test_glossary_mechanism.py`, `tests/contract/test_goal_migration.py`, `tests/contract/test_goal_targets_engine.py`, `tests/contract/test_path_time_positioning_engine.py`, `tests/contract/test_path_time_positioning_wiring.py`, `tests/contract/test_pin_audit_wiring.py`, `tests/contract/test_session_command_surface.py`, `tests/contract/test_stateful_skill_surfaces.py`, `tests/contract/test_summary_trigger.py`, `tests/contract/test_team_command_routing.py`, `tests/contract/test_status_digest.py`, `tests/contract/test_fast_fail_discipline.py`, `tests/contract/test_proactive_trigger_section.py`, `tests/contract/test_closure_hard_gate.py` — 承载 FR-014, FR-015, FR-017, SC-007, SC-009
- [ ] T015 [P] [blockedBy: T005] Re-pin dogfooding copy/alias/sanitize/migrate tests batch F: `tests/unit/test_sanitize_checks_migration.py`, `tests/unit/test_sanitize_checks_index.py`, `tests/contract/test_sdd_diffusion.py`, `tests/contract/test_line_registration_wiring.py`, `tests/contract/test_agent_dispatch_mechanism.py`, `tests/contract/test_client_improve_loop.py`, `tests/contract/test_derive_command_surface.py`, `tests/contract/test_expression_gate_wiring.py`, `tests/contract/test_humanize_command_surface.py`, `tests/contract/test_run_checks.py`, `tests/contract/test_sanitize_renumber_lane.py`, `tests/contract/test_sanitize_retention_lane.py`, `tests/contract/test_sanitize_template.py`, `tests/contract/test_teaching_surfaces.py`, `tests/contract/test_team_view_command.py`, `tests/contract/test_migrate_distribution_assembly.py`, `tests/integration/test_sanitize_us2.py`, `tests/unit/test_docs_obligation_reuse.py`, `tests/integration/test_path_time_positioning_init.py` — 承载 FR-014, FR-015, FR-017, SC-007, SC-009
- [ ] T016 [P] [blockedBy: T005] Delete the five removed-behavior-only tests (git history is the backup, no `.bak`/`.orig`): `tests/unit/test_claude_command_generation.py`, `tests/unit/test_claude_ignore_policy.py`, `tests/unit/test_copilot_layout.py`, `tests/integration/test_claude_refresh.py`, `tests/integration/test_claude_validation.py` (its qoder CLI surface behaviour is carried into the new guards) — 承载 FR-017, SC-009
- [ ] T017 [blockedBy: T006,T007,T008,T009,T010,T011,T012,T013,T014,T015,T016] Red run before any implementation edit — record two labeled red-run blocks (each with all five `red_run_*` keys) in `.specify/specs/138-agent-support-rebalance/notes/red-first-evidence.md` per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary: (1) label `new guards (T006–T009)` — run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_agent_support_set_contract.py tests/contract/test_legacy_asset_cleanup_contract.py tests/contract/test_deepseek_harness_contract.py tests/contract/test_qoder_family_render_contract.py --workers 4`, confirm failures are the expected old-support-set/missing-implementation failures; (2) label `re-pinned tests (T010–T015)` — run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_ai_tools_support_matrix.py tests/unit/test_tier_classification.py tests/contract/test_tool_mapping.py tests/contract/test_capability_matrix_contract.py tests/contract/test_codex_init_contract.py tests/contract/test_hermes_init_contract.py tests/unit/test_init_summary_tiers.py tests/unit/test_core_workspace_asset_preservation.py tests/integration/test_ai_tools_init_all_assistants.py tests/integration/test_ai_tools_multi_assistant_coexistence.py tests/integration/test_ai_tools_instruction_preservation.py tests/integration/test_ai_tools_refresh_isolation.py tests/integration/test_ai_tools_repeat_run_idempotence.py tests/integration/test_ai_tools_validation_summary.py tests/integration/test_ai_tools_partial_core_repair.py tests/integration/test_hermes_init.py tests/integration/test_shared_dir_install.py tests/integration/test_specify_gitignore_install.py tests/contract/test_cleanup_obsolete_assets.py tests/contract/test_checklist_gate.py tests/contract/test_tools_domain.py tests/contract/test_migrate_engine_contract.py tests/unit/test_migrate_planner.py tests/contract/test_skills_symlink_regression.py tests/unit/test_ensure_symlink.py tests/contract/test_surface_interface_contract.py tests/unit/test_cli_toml_command_render.py tests/unit/test_initialization_result_summary.py tests/contract/test_upgrade_end_state.py tests/contract/test_git_workflow_observe.py tests/conftest.py tests/contract/test_agent_render.py tests/contract/test_agent_render_migration.py tests/contract/test_render_trigger_cli.py tests/contract/test_agent_chain_guards.py tests/contract/test_agent_surface_docs.py tests/unit/test_qoder_bootstrap.py tests/contract/test_qoder_command_frontmatter.py tests/integration/test_init_agents.py tests/integration/test_persistent_agent_lifecycle.py tests/contract/test_mirror_root_guard.py tests/contract/test_analyze_report_persistence.py tests/contract/test_anchor_command_surface.py tests/contract/test_agents_run_command_contract.py tests/contract/test_decision_batch_contract.py tests/contract/test_feedback_command_template.py tests/contract/test_feedback_two_path_routing.py tests/contract/test_glossary_mechanism.py tests/contract/test_goal_migration.py tests/contract/test_goal_targets_engine.py tests/contract/test_path_time_positioning_engine.py tests/contract/test_path_time_positioning_wiring.py tests/contract/test_pin_audit_wiring.py tests/contract/test_session_command_surface.py tests/contract/test_stateful_skill_surfaces.py tests/contract/test_summary_trigger.py tests/contract/test_team_command_routing.py tests/contract/test_status_digest.py tests/contract/test_fast_fail_discipline.py tests/contract/test_proactive_trigger_section.py tests/contract/test_closure_hard_gate.py tests/unit/test_sanitize_checks_migration.py tests/unit/test_sanitize_checks_index.py tests/contract/test_sdd_diffusion.py tests/contract/test_line_registration_wiring.py tests/contract/test_agent_dispatch_mechanism.py tests/contract/test_client_improve_loop.py tests/contract/test_derive_command_surface.py tests/contract/test_expression_gate_wiring.py tests/contract/test_humanize_command_surface.py tests/contract/test_run_checks.py tests/contract/test_sanitize_renumber_lane.py tests/contract/test_sanitize_retention_lane.py tests/contract/test_sanitize_template.py tests/contract/test_teaching_surfaces.py tests/contract/test_team_view_command.py tests/contract/test_migrate_distribution_assembly.py tests/integration/test_sanitize_us2.py tests/unit/test_docs_obligation_reuse.py tests/integration/test_path_time_positioning_init.py --workers 4` covering exactly the 80 re-pinned paths listed in T010–T015 (79 test modules + `tests/conftest.py`), confirm failures are the expected old-pin failures; no implementation edit lands before both records — 承载 FR-017, FR-019, SC-009
- [ ] T018 [blockedBy: T017] Confirm the implement-start baseline slot and GATE-1 comparison pointer: verify `.specify/specs/138-agent-support-rebalance/baseline-failed.txt` (captured by T001) exists and is the only failure-name baseline file; do not run a second full suite; record baseline path, `--full --names-out` flag and name-level comparison form per `skills/external/sdd-loop-driver/references/efficiency-model.md` §2 in `.specify/specs/138-agent-support-rebalance/notes/red-first-evidence.md` — 承载 FR-017, SC-009

---

## Phase 3: User Story 1 - 移除 opencode / GitHub Copilot / Claude 的支持且不留半支持 (Priority: P1) 🎯 MVP 成员

**Goal**: 官方支持集关闭为六键并移除三键的全部 live 支持面；任何旧键/未知 key 在写入前被显式拒绝（init exit 1、render-agents exit 2、keyed helper 抛 KeyError）；升级遗留物按四类枚举在 init 清理、在 migrate archive-first 归档，用户内容/目录/Qoder 共享面零触碰，候选保留项非阻塞上报（非候选用户文件/目录零触碰且不入报告）。

**Independent Test**: 运行 `tests/contract/test_agent_support_set_contract.py` 与 `tests/contract/test_legacy_asset_cleanup_contract.py` 的六键闭集/拒绝/零写/清理夹具节点，以及重钉后的 `tests/unit/test_ai_tools_support_matrix.py`、`tests/contract/test_cleanup_obsolete_assets.py`、`tests/contract/test_migrate_engine_contract.py`；删去旧键或放宽保留 reason 时具名守卫转红。

- [ ] T019 [US1] [blockedBy: T018] Rebuild the support-set owner in `src/specify_cli/__init__.py`: `AGENT_CONFIG` and `_OFFICIAL_ASSISTANT_KEYS` in official order `codex`, `qodercli`, `deepseek-harness`, `hermes`, `qoder`, `qoder-ide` with exact entry fields/URLs/requires_cli; `_ASSISTANT_TIERS` tier1 `{codex, qodercli}` / tier2 `{deepseek-harness, hermes, qoder, qoder-ide}`; exact derived maps `_ASSISTANT_COMMAND_DIRS`/`_ASSISTANT_EXTENSIONS` (`deepseek-harness: SKILL.md`)/`_ASSISTANT_COMMAND_FRONTMATTER` (`qoder`, `qodercli`, `qoder-ide`)/`_ASSISTANT_ARG_FORMATS` (`deepseek-harness: None`)/`_SKILLS_SYMLINK_ASSISTANTS`/`_INSTRUCTIONS_FILE_MAP`/`_IGNORE_FILE_MAP`; remove `claude`/`copilot`/`opencode` entries and their colour constants (`_OPENCODE_THEME_COLORS`, `_OPENCODE_COLOR_HEX_MAP`) from live tables; `get_official_assistants`/`get_assistant_profile` full fields; `_check_instructions`/`_check_ignore_config`/`_check_skills_symlink` behavior for the maps — 承载 FR-002, FR-003, FR-007, FR-010, FR-013, SC-001, SC-002, SC-004, SC-005 [green: contracts/support-set-and-profiles.contract.md#C-01] [green: contracts/support-set-and-profiles.contract.md#C-02] [green: contracts/support-set-and-profiles.contract.md#C-03] [green: contracts/support-set-and-profiles.contract.md#C-04] [green: contracts/support-set-and-profiles.contract.md#C-05]
- [ ] T020 [US1] [blockedBy: T019] Implement pre-write membership validation and rejection in `src/specify_cli/__init__.py` (`init`): exact case-sensitive `AGENT_CONFIG` membership check before any filesystem object creation/template copy/branch creation/CLI check; `init --ai <invalid>` exit 1 with input verbatim plus `removed` (claude/copilot/opencode) or unknown/unsupported marker plus six-key ordered list `codex, qodercli, deepseek-harness, hermes, qoder, qoder-ide`; `--ignore-agent-tools` never bypasses key validation; interactive selection lists six keys with default `codex` (`_OFFICIAL_ASSISTANT_KEYS[0]`, no hardcoded `claude`); `check` iterates six keys with requires_cli False skip semantics; `--ai` help/docstring examples six-key — 承载 FR-002, FR-004, SC-002 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-31]
- [ ] T021 [US1] [blockedBy: T019] Implement pre-write rejection for the `render-agents` entry path in `src/specify_cli/__init__.py`: a shared rejection helper classifies input verbatim as removed / unknown / annotated non-render and formats the six-key ordered list plus legal render values; `render-agents --ai <invalid>` raises `typer.BadParameter` exit 2 before any write (zero files/dirs/manifest); `--ignore-agent-tools` does not bypass key validation; success summary reports rendered/backups/unmapped including sorted distinct unmapped key names (exit 0) — 承载 FR-004, FR-007, FR-010, FR-011, SC-002, SC-004, SC-005 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-32]
- [ ] T022 [US1] [blockedBy: T019] Implement keyed-helper rejection before filesystem in `src/specify_cli/__init__.py`: `get_assistant_profile(key)` unknown raises `KeyError`; `copy_local_templates(project_path, ai_assistant, ...)` and `render_agents_for_tool(project_path, tool)` validate membership against `AGENT_CONFIG` before any `mkdir`/directory creation/template copy/write and raise `KeyError` (message contains key); `render_agents_for_tool` returns zero stats only for supported annotated keys without creating target dirs; the generic fallback branch is unreachable for unknown providers — 承载 FR-004, SC-002 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-33]
- [ ] T023 [US1] [blockedBy: T022] Extend `plan_obsolete_framework_asset_removals` and the sanctioned `OBSOLETE-ASSET-REGISTRY` region in `src/specify_cli/__init__.py` with the four enumerated legacy kinds: `removed-command` (`.claude/commands/speckit.<stem>.md`, `.github/prompts/speckit.<stem>.prompt.md`, `.opencode/command/speckit.<stem>.md`, `<stem>` in canonical stems ∪ `_OBSOLETE_COMMANDS`, regular file non-symlink), `removed-compat-symlink` (seven exact aliases resolved against canonical `.specify/instructions.md`/`.specify/skills`, dangling-canonical counts), `removed-ignore-file` (`.claudeignore` regular file with SHA-256 `a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8`), `removed-rendered-agent` (manifest-registered under removed agent dirs, regular non-symlink, hash matches); candidates `{path,kind}` sorted `(path,kind)` and independent of `ai_assistant`; the DeepSeek Harness `SKILL.md` extension is never mis-joined as flat `speckit.<stem>.SKILL.md` — 承载 FR-005, FR-015, SC-003, SC-007 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-34]
- [ ] T024 [US1] [blockedBy: T023] Add pure query `plan_obsolete_framework_asset_preservations(project_path, ai_assistant)` in `src/specify_cli/__init__.py` returning `{path, reason}` with closed reasons `digest-mismatch`, `manifest-hash-mismatch`, `symlink-target-mismatch`, `wrong-type`, sorted `(path,reason)`, covering edited `.claudeignore`, hand-edited rendered agents, symlinks pointing elsewhere and wrong-type candidates (report covers only candidate-path conflicts; non-candidate user files/dirs are zero-touch and unreported); stale manifest entries (file absent) are cleaned silently on write paths and never reported; candidate preserved items are non-blocking (never set blocked, never non-zero exit) — 承载 FR-005, SC-003 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-35]
- [ ] T025 [US1] [blockedBy: T023,T024] Ensure legacy removal/preservation decisions are derived from one internal enumeration with deterministic order in `src/specify_cli/__init__.py`: repeated calls byte/order identical; new legacy candidates never depend on the selected assistant key; existing obsolete kinds (`obsolete-skill-dir`, `obsolete-skill-file`, `obsolete-template`, `obsolete-command`, `obsolete-command-template`) keep scope and semantics; both plan queries write nothing — 承载 FR-005, SC-003 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-36]
- [ ] T026 [US1] [blockedBy: T025] Implement init cleanup semantics and reporting in `src/specify_cli/__init__.py` (`cleanup_obsolete_framework_assets` and its `copy_local_templates` call site): take candidates from `plan_obsolete_framework_asset_removals`; `unlink` files/symlinks only (never delete directories, non-candidate user files, or Qoder `.qoder/` surfaces); sync manifest for `removed-rendered-agent` (remove entries for removed files, keep preserved entries, silently drop stale); report candidate preserved items as non-blocking `<path> (<reason>)` stdout lines and/or `InitializationResultSummary.preserved`/`attention_required` (non-candidate user files/dirs unreported); idempotent on repeat init; keep the returned removed-paths list shape for existing callers; existing obsolete cleanup unchanged — 承载 FR-005, FR-015, SC-003, SC-007 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-37]
- [ ] T027 [US1] [blockedBy: T026] Implement migrate same-source, archive-first and reporting in `src/specify_cli/__init__.py`: `_migrate_obsolete_decisions` unions detected assistant surfaces and dedups by path (legacy candidates still produced with no detected surface); the four legacy kinds land in `migration-residue` archive items with evidence `#plan_obsolete_framework_asset_removals:<kind>`; dry-run zero write and lists the same set; apply archive-first with receipt recover path and manifest cleanup; candidate preserved items appear in plan/receipt `notes` as `legacy-preserved: <path> (<reason>)` non-blocking (non-candidate user files/dirs unreported); apply then dry-run clean; no new `MIGRATE_DIMENSIONS` — 承载 FR-005, SC-003 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-38]

**Checkpoint**: US1 独立可验——六键 owner/拒绝/零写/四类 legacy 清理与 migrate 同源齐备；`test_agent_support_set_contract.py` 与 `test_legacy_asset_cleanup_contract.py` 相应节点转绿。

---

## Phase 4: User Story 2 - 新增 DeepSeek Harness 支持并有证据边界 (Priority: P1) 🎯 MVP 成员

**Goal**: `deepseek-harness` 作为六键之一有完整映射：`.dsh/skills/speckit-<stem>/SKILL.md` 精确三字段 bundle、`arg_format: None`、`AGENTS.md` 风格指令、无 ignore、无 skills symlink、agent annotated、`render-agents` 拒绝、coverage 100%；文档区分官方已核实事实与 Assumption 并声明公开预览。

**Independent Test**: 运行 `tests/contract/test_deepseek_harness_contract.py` 与重钉后的 `tests/integration/test_ai_tools_init_all_assistants.py` DSH 节点；核对 `.dsh/skills/speckit-plan/SKILL.md` frontmatter/正文说明/`$ARGUMENTS` 原样/重复幂等，检索无 `.dsh/commands`/`.dshignore`/`.dsh/skills` symlink 与文档来源/假设标记。

- [ ] T028 [US2] [blockedBy: T027] Implement DeepSeek Harness command generation, surfaces and coverage in `src/specify_cli/__init__.py`: dedicated `.dsh/skills/speckit-<stem>/SKILL.md` branch (stem from `templates/commands/<stem>.md`, must match `^[a-z0-9]+(?:-[a-z0-9]+)*$` else fail without normalizing; directory and frontmatter `name` exactly `speckit-<stem>`; frontmatter exactly `name`/`description`/`user-invocable: true`; description from template `short-description` fallback `description`, missing both fails; body reuses pipeline: drop template frontmatter, keep AUTO-GENERATED marker with classification rule, expand `{SCRIPT}`, `{ARGS}` to empty string, `__AGENT__` to `deepseek-harness`, `rewrite_paths`; template `$ARGUMENTS` literal preserved; fixed input convention line after marker: `Input convention: \`$ARGUMENTS\` denotes the user input supplied with the invocation; DeepSeek Harness documents no runtime substitution.`; repeat generation byte-idempotent); explicit mapping-driven flat branches for `codex`/`qodercli`/`hermes`/`qoder`/`qoder-ide` with description frontmatter only for the Qoder family; unknown key raises before touching fs; never create `.dsh/commands`/`.dshignore`/`.dsh/skills` symlink; `get_assistant_profile("deepseek-harness")["arg_format"] is None`; `_AGENT_METADATA_MAPPING["deepseek-harness"]` annotated with provenance/note; `get_assistant_generated_commands`/`compute_command_coverage` recognize `speckit-<stem>/SKILL.md` bundles and reach 100% — 承载 FR-004, FR-007, FR-008, FR-010, FR-013, SC-001, SC-002, SC-004 [green: contracts/command-and-render.contract.md#C-15] [green: contracts/command-and-render.contract.md#C-16] [green: contracts/command-and-render.contract.md#C-17]
- [ ] T029 [US2] [blockedBy: T028] Author the DeepSeek Harness per-tool page and live references: create `docs/reference/cli/deepseek-harness.md` with official source URLs plus `verified 2026-12-24` or Assumption markers (public preview; official product page/guide/GitHub; `.dsh/skills/speckit-<stem>/SKILL.md` surface; AGENTS.md-style instructions; no ignore; no skills link; agent annotated; unverified defaults as Assumption; prototype not authoritative; no vendor text copied); add the DSH row and source/assumption table to `docs/reference/cli/supported-agent-tools.md`; update `README.md`, `docs/tutorials/installation.md`, `templates/instructions-template.md` support lists — 承载 FR-007, FR-008, FR-009, FR-016, FR-022, SC-004, SC-008
- [ ] T030 [US2] [blockedBy: T028,T029] Verify US2 guards green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_deepseek_harness_contract.py --workers 4` plus the DSH-relevant nodes of read-only `tests/contract/test_agent_support_set_contract.py`; confirm no `.dsh/commands`/`.dshignore`/`.dsh/skills` symlink; record the run readings in `.specify/specs/138-agent-support-rebalance/notes/quickstart-run.md` (S-4 sample) — 承载 FR-007, FR-008, FR-009, SC-004

**Checkpoint**: US2 独立可验——DSH config/init/SKILL bundle/coverage/annotated reject 与文档来源假设齐备。

---

## Phase 5: User Story 3 - Qoder 家族三产品显式支持并说清差异 (Priority: P1) 🎯 MVP 成员

**Goal**: `qoder`（Qoder Desktop, annotated）、`qodercli`（Qoder CLI, render, tier1, 二进制探测名 `qodercli`）、`qoder-ide`（Qoder IDE, render）三键显式登记共享 `.qoder/`、`.qoder/commands`、`.qoder/skills`；CLI/IDE 共享 `.qoder/agents` 只发共同字段，`maxTurns`/`color` 计 unmapped 且摘要报 distinct 键名；双键逐字节一致/幂等/manifest 单条；旧 `qoder`=CLI → 新 `qoder`=Desktop 迁移与差异表成文；folder 唯一性家族例外与 `.qoder/` 检测三键。

**Independent Test**: 运行 `tests/contract/test_qoder_family_render_contract.py`、`tests/contract/test_render_trigger_cli.py`、`tests/contract/test_agent_render.py`、`tests/contract/test_agent_render_migration.py`；对照 `.qoder/agents/{slug}.agent.md` frontmatter 无 `maxTurns`/`color`、双键输出 diff 为空、manifest 每文件单条；检索文档迁移与差异表。

- [ ] T031 [US3] [blockedBy: T030] Implement Qoder family configuration and CLI-check semantics in `src/specify_cli/__init__.py`: `qoder` = Qoder Desktop (`name` "Qoder Desktop", `.qoder/`, `https://qoder.com/zh/qoder`, requires_cli False, tier2, annotated), `qodercli` = Qoder CLI (`name` "Qoder CLI", `.qoder/`, `https://qoder.com/zh/cli`, requires_cli True, tier1, render, binary probe name `qodercli`: missing exits 1 with install URL and `--ignore-agent-tools` hint, `--ignore-agent-tools` skips only existence check), `qoder-ide` = Qoder IDE (`name` "Qoder IDE", `.qoder/`, `https://qoder.com/zh/ide`, requires_cli False, tier2, render); all three registered in `AGENT_CONFIG`/official keys/tiers/command-instruction-agent maps/capability matrix; shared `.qoder/`, `.qoder/commands`, `.qoder/skills`; no hidden `qoder`→CLI alias or `qoder-desktop` second naming — 承载 FR-010, FR-011, FR-013, SC-005, SC-006 [green: contracts/support-set-and-profiles.contract.md#C-06]
- [ ] T032 [US3] [blockedBy: T031] Author Qoder key migration statements dated 2026-12-24 in `README.md`, `docs/tutorials/installation.md`, and `docs/reference/cli/qoder-cli.md`: `qoder`=Desktop, `qodercli`=CLI, `qoder-ide`=IDE; old `--ai qoder` (CLI semantics) migrates to `--ai qodercli`; old `render-agents --ai qoder` migrates to `qodercli`/`qoder-ide`; no implicit alias; existing `.qoder/` workspace content remains valid and is not legacy — 承载 FR-010, FR-012, SC-005, SC-006 [green: contracts/support-set-and-profiles.contract.md#C-07]
- [ ] T033 [US3] [blockedBy: T031] Implement folder uniqueness family exception and detection in `src/specify_cli/__init__.py` (guard assertions live in read-only `tests/contract/test_agent_support_set_contract.py` nodes written by T006/T049): allow Qoder family keys to share `.qoder/` while non-family folders stay unique; `detect_configured_assistants` filters existing folders in official key order — `.qoder/` returns exactly `qodercli`, `qoder`, `qoder-ide` (no subdirectory guessing), `.dsh/` returns `deepseek-harness`, `.claude/`/`.github/`/`.opencode/` return no keys; existing `.qoder/` workspace content not treated as legacy — 承载 FR-011, FR-013, FR-015, SC-001, SC-005, SC-006, SC-007 [green: contracts/support-set-and-profiles.contract.md#C-08]
- [ ] T034 [US3] [blockedBy: T033] Implement Qoder shared command surface and regenerator dedupe: in `src/specify_cli/__init__.py` the Qoder three keys share one `.qoder/commands` generated set (one `.md` plus `description` frontmatter, no divergence); update `scripts/python/regen-command-copies.py` to dedupe shared directories by official key order (first key `qodercli`), recognize DeepSeek Harness `speckit-*/SKILL.md` bundles for `--check`/`--write` (missing/drift/stale), and not rebuild `.specify/templates/commands/` — 承载 FR-010, FR-011, FR-014, SC-005, SC-007 [green: contracts/command-and-render.contract.md#C-18]
- [ ] T035 [US3] [blockedBy: T034] Implement Qoder shared agent rendering common fields in `src/specify_cli/__init__.py`: `_AGENT_METADATA_MAPPING` for `qodercli` and `qoder-ide` both `mode=render`, `target_dir=".qoder/agents"`, `file_naming="{slug}.agent.md"`, `fields` mapping only `name→name`, `description→description`, `model-tier→model`, `capability-tools→tools` (list), `skills→skills` (list); `user-invocable`, `disable-model-invocation`, `run-turn-budget` (`maxTurns`), `display-color` (`color`) mapped to `None`; remove `_QODER_AGENT_COLORS` and old constants; never render other framework keys; dual-key output byte-identical with no `maxTurns`/`color` — 承载 FR-011, SC-005 [green: contracts/command-and-render.contract.md#C-19]
- [ ] T036 [US3] [blockedBy: T035] Implement unmapped intent reporting in `src/specify_cli/__init__.py`: `stats["unmapped"]` is `{slug: sorted unique neutral keys}` for any source metadata key whose rule is `None`; `render-agents` CLI and init summary append alphabetically sorted distinct unmapped key names beyond the `unmapped intents on <N> agent(s)` count; non-fatal exit 0, no fabricated entries when source has no metadata — 承载 FR-011, SC-005 [green: contracts/command-and-render.contract.md#C-20]
- [ ] T037 [US3] [blockedBy: T036] Implement shared render idempotence, manifest and backup semantics in `src/specify_cli/__init__.py`: repeated and alternating `qodercli`↔`qoder-ide` renders byte-idempotent; `.specify/agents/.render-manifest.json` single file with one entry per workspace-relative path, shared targets never duplicated and preserved across later renders; envelope `tool`/`rendered_at` excluded from byte-idempotence; backup-then-refresh only on hash mismatch from user edits (no false backups); keep stale pruning/legacy symlink replacement/instance-wins/real-file semantics — 承载 FR-011, FR-015, SC-005, SC-007 [green: contracts/command-and-render.contract.md#C-21]
- [ ] T038 [US3] [blockedBy: T035] Complete the `render-agents` CLI contract in `src/specify_cli/__init__.py`: legal render values exactly `qodercli`, `qoder-ide`; reject removed/unknown/supported-annotated (`qoder`, `codex`, `hermes`, `deepseek-harness`) with `typer.BadParameter` exit 2 and zero writes; error message contains input verbatim, reason class, six-key ordered list and legal render values; `--ai` help text lists legal render values and reflects the six-key support set; success summary reports rendered/backups/unmapped with distinct key names — 承载 FR-004, FR-007, FR-010, FR-011, SC-002, SC-004, SC-005 [green: contracts/command-and-render.contract.md#C-22]
- [ ] T039 [US3] [blockedBy: T038] Complete `render_agents_for_tool` validation and fs boundary in `src/specify_cli/__init__.py`: validate `tool ∈ AGENT_CONFIG` before touching any filesystem object (`KeyError` with key for out-of-set incl. removed/case variants); supported annotated keys return zero stats (`rendered=0`, `unmapped={}`) without creating target dirs; preserve the `.specify`-named project root `AgentMetadataError` guard; `qodercli`/`qoder-ide` render and write manifest; `copy_local_templates` raises `KeyError` before `mkdir`/template copy — 承载 FR-004, FR-007, FR-010, FR-011, SC-002, SC-004, SC-005 [green: contracts/command-and-render.contract.md#C-23]
- [ ] T040 [US3] [blockedBy: T039] Verify US3 guards green: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_qoder_family_render_contract.py tests/contract/test_render_trigger_cli.py tests/contract/test_agent_render.py tests/contract/test_agent_render_migration.py --workers 4`; confirm no `maxTurns`/`color` in `.qoder/agents`; record readings in `.specify/specs/138-agent-support-rebalance/notes/quickstart-run.md` (S-5 sample) — 承载 FR-010, FR-011, SC-005, SC-006

**Checkpoint**: US3 独立可验——三键 profile/共享命令/共享 render 共同字段/unmapped/manifest/拒绝/迁移与差异表齐备。

---

## Phase 6: User Story 4 - 指令别名、仓库自用产物与镜像/文档一致收敛 (Priority: P2)

**Goal**: 指令生成器只创建受支持别名，sanitize/research 清单同步；仓库删除被移除产品框架自产 dogfooding（保留用户本地设置与 Qoder 产物）并将 `.qoder/agents` 39 文件重渲染、manifest 28→39；共享文档、live 文档页/六行矩阵/差异表/来源表/模板/命令副本与镜像全部零漂移收敛；glossary user 词条冲突只记录不静默覆盖；受影响测试 pin/守卫与变异演练收口。

**Independent Test**: 运行 `tests/contract/test_agent_support_set_contract.py`、`test_qoder_family_render_contract.py`、`test_agent_surface_docs.py`、`test_sanitize_checks_*`、`test_proactive_trigger_section.py`；检索 workspace 删除/保留路径；`sync-mirrors.py --check` rc 0、`regen-command-copies.py --check` rc 0；仓库 `.qoder/agents` 无 `maxTurns`/`color` 且 manifest 39 entries。

- [ ] T041 [US4] [blockedBy: T040] Update `scripts/bash/generate-instructions.sh` alias generator closed set: create/keep only supported aliases root `AGENTS.md`, `QODER.md`, `HERMES.md`, `.qoder/project_rules.md`, `.qoder/rules/instructions.md` (no removed aliases `CLAUDE.md`, `.github/copilot-instructions.md`, `.opencode/instructions.md`, `.claude/project_rules.md`, `.github/skills`, `.claude/skills`, `.opencode/skills`; skills dir links created by CLI `copy_local_templates` per `_SKILLS_SYMLINK_ASSISTANTS`); targets point to canonical `.specify/instructions.md`; keep existing flags/backup/append-`.gitignore`/zero-side-effect conventions — 承载 FR-014, SC-007 [green: contracts/support-set-and-profiles.contract.md#C-09]
- [ ] T042 [US4] [blockedBy: T041] Update `scripts/python/sanitize-utils.py` (`COMPAT_SYMLINKS` exact 8 entries; `COMPAT_SYMLINK_EXPECTATIONS` exact targets) and `scripts/bash/research-project.sh` exclusion list exact 6 entries (`AGENTS.md`, `QODER.md`, `HERMES.md`, `.qoder/project_rules.md`, `.qoder/rules/instructions.md`, `.specify/instructions.md`); keep `check_broken_symlinks` three-state semantics; migrate `compat-links` consumes the same single roster; update `skills/external/sdd-project-setup/{SKILL.md,references/setup-recipes.md,scripts/logical-framework.py,scripts/mechanism-inventory.py}` target AI tool lists and instruction candidate sets — 承载 FR-014, SC-007, SC-008 [green: contracts/support-set-and-profiles.contract.md#C-10]
- [ ] T043 [US4] [blockedBy: T042] Update shared live support docs: `shared/workflow/agent-configuration.md` six-key detection/guidance; `shared/workflow/symlink-model.md` supported aliases plus Qoder shared surfaces plus CLI/IDE shared `.qoder/agents`; `shared/definitions/agent-definitions.md` Host Registration Surface render-mode tools `qodercli`/`qoder-ide` (others annotated) with official provenance; `shared/definitions/tool-definitions.md`, `shared/definitions/prompt-adherence-definitions.md`, `shared/definitions/dogfooding-definitions.md` converge live support/alias statements to six-key/supported aliases — 承载 FR-006, FR-014, FR-016, SC-007, SC-008 [green: contracts/support-set-and-profiles.contract.md#C-11]
- [ ] T044 [US4] [blockedBy: T043] Converge the live docs page set and support matrix: `docs/reference/cli/` keep/update `codex-cli.md`, `hermes-agent.md`, `qoder-cli.md`, `supported-agent-tools.md`, add `deepseek-harness.md`, `qoder.md`, `qoder-ide.md`, delete `claude-code.md`, `github-copilot.md`, `opencode.md`; matrix exactly six rows in official order with columns Key/Name/Tier/Agent folder/CLI required/Official source plus Qoder difference table and DSH sources/assumption table plus `--ai` syntax row; `docs/reference/skills/` delete `claude.md`/`copilot.md`, update `qoder.md` key to `qodercli`, update `sdd-project-setup.md`; update `README.md`, `docs/tutorials/installation.md`, `docs/tutorials/quickstart.md`, `docs/concepts/overview.md`, `docs/reference/commands/{instructions,agents,tools}.md`, `docs/reference/agents/{templates-and-agents,command-and-skills}.md` live support/alias statements; each product fact carries official URL plus 2026-12-24 or Assumption; no vendor text copied — 承载 FR-006, FR-009, FR-016, FR-022, SC-002, SC-008 [green: contracts/support-set-and-profiles.contract.md#C-12]
- [ ] T045 [US4] [blockedBy: T044] Record the glossary user-entry conflict without overwriting: run conflict detection per `.specify/shared/workflow/glossary.md` §3/§4 on the existing `Qwen Code CLI` user entry (outdated "AGENT_CONFIG 只含…" statement) in `.specify/glossary.md`; record conflict plus proposed replacement in `.specify/specs/138-agent-support-rebalance/test-evidence/glossary-conflict.txt`; do not silently overwrite the user entry; add no per-product glossary entries and no outdated support statements — 承载 FR-016, SC-008 [green: contracts/support-set-and-profiles.contract.md#C-13]
- [ ] T046 [US4] [blockedBy: T044] Re-render repo dogfooding Qoder agents and refresh manifest: re-render all 39 `.qoder/agents/*.agent.md` through `render_agents_for_tool` (`qodercli` or `qoder-ide`) so they carry only common fields (no `maxTurns`/`color`) and write `.specify/agents/.render-manifest.json` with 39 entries (including previously unlisted observers 126…136), hashes matching output, `tool` qodercli/qoder-ide; refresh changed `.qoder/commands/` copies via `regen-command-copies.py`; retain `.qoder/project_rules.md`, `.qoder/rules/instructions.md`, `.qoder/skills`, `.qoder/settings.local.json`; never hand-edit `.qoder/agents` as a second source — 承载 FR-011, FR-015, SC-005, SC-007 [green: contracts/command-and-render.contract.md#C-24]
- [ ] T047 [US4] [blockedBy: T046] Remove repo dogfooding artifacts of removed products: delete `CLAUDE.md`, `.claudeignore`, `.claude/agents/` (25 files), `.claude/commands/` (33), `.claude/project_rules.md`, `.claude/skills` (symlink), `.github/agents/` (25), `.github/prompts/` (33), `.github/copilot-instructions.md`, `.github/skills`, `.opencode/agents/` (25), `.opencode/command/` (33), `.opencode/instructions.md`, `.opencode/skills`; preserve `.claude/settings.local.json`, `.qoder/settings.local.json`, all `.qoder/` artifacts, root `AGENTS.md`/`QODER.md`/`HERMES.md`; leave no `.bak`/`.orig` copies (git history is the backup) — 承载 FR-015, SC-007 [green: contracts/command-and-render.contract.md#C-25]
- [ ] T048 [US4] [blockedBy: T047] Complete CLI help, docstring, defaults and check surfaces in `src/specify_cli/__init__.py`: `init --ai` help text, `--ignore-agent-tools` help, docstring examples and next-steps reflect six keys; interactive selection default `codex`; `specify check` iterates only six keys and keeps requires_cli False skip; `--ai` accepts six keys and rejects others; no new/removed CLI subcommands or parameter names — 承载 FR-002, FR-004, SC-002 [green: contracts/command-and-render.contract.md#C-26]
- [ ] T049 [US4] [blockedBy: T048] Complete profile consistency and documentation matrix guard: ensure guards cross-assert `AGENT_CONFIG`/`get_assistant_profile` against derived tables and the docs support matrix (six-key closed set, order, unique names, Qoder family folder exception, per-column projection) in `tests/contract/test_agent_support_set_contract.py` and `tests/contract/test_agent_surface_docs.py`; docs matrix is a projection guarded against the owner, never a second source; new key/removed key/order change must turn the guard red — 承载 FR-013, FR-016, SC-001, SC-008 [green: contracts/command-and-render.contract.md#C-27]
- [ ] T050 [US4] [blockedBy: T049] Complete DeepSeek Harness documentation facts, sources and assumptions in `docs/reference/cli/deepseek-harness.md`, `docs/reference/cli/supported-agent-tools.md`, `README.md`, `docs/tutorials/installation.md`, `templates/instructions-template.md`: record key `deepseek-harness`, name `DeepSeek Harness`, `.dsh/`, official product page URL, requires_cli False, tier2, `.dsh/skills/speckit-<stem>/SKILL.md` surface, AGENTS.md-style instructions, no ignore, no skills link, agent annotated; every product fact marked with official source URL plus `verified 2026-12-24` or Assumption; public preview statement; unverified defaults (instruction candidate name, project agent/ignore/command dir, `$ARGUMENTS` substitution) marked Assumption; prototype not cited as authority; no vendor text copied; Q-03 trigger note — 承载 FR-007, FR-008, FR-009, FR-022, SC-004, SC-008 [green: contracts/command-and-render.contract.md#C-28]
- [ ] T051 [US4] [blockedBy: T050] Complete Qoder three-product difference table and per-tool pages: update `docs/reference/cli/qoder-cli.md`, `docs/reference/cli/qoder.md`, `docs/reference/cli/qoder-ide.md`, `docs/reference/cli/supported-agent-tools.md` with differences covering product form, official URLs, requires_cli/CLI check semantics, tier, project dir, command surface, instructions/rules, agent definition surface, shared agent render, skills, history/memory, legacy key semantics; each claim carries official source plus 2026-12-24 or Assumption; Desktop instruction convention, IDE VS Code lineage, CLI command name `qoder` vs probe `qodercli` handled as Assumption/record; `docs/reference/skills/qoder.md` key `qodercli`; explicit old `qoder`=CLI → new `qoder`=Desktop migration — 承载 FR-010, FR-011, FR-012, FR-022, SC-005, SC-006, SC-008 [green: contracts/command-and-render.contract.md#C-29]
- [ ] T052 [US4] [blockedBy: T051] Converge live templates and command copies: update `templates/commands/agents.md` (VS Code Copilot format guidance), `templates/commands/instructions.md` (`.copilotignore` reference), `templates/plan-template.md` (old per-tool path examples), `templates/tools.md`, `templates/commands/tools.md`, `templates/skills-template.md` (removed-product examples), `templates/instructions-template.md` (six-key Supported Agents plus alias model), delete `templates/claudeignore-template`; keep `templates/commands/session.md` host-adapter list (may retain, never an official support claim); keep `templates/vscode-settings.json` plus `configure_vscode_settings` and `templates/codexignore-template`; update `scripts/python/seal-utils.py` `FACTORY_DOC_ROOTS` and `scripts/python/surface-interface-check.py` `TOOL_COPY_DIRS` to current dirs; no new resident instructions top-level section — 承载 FR-006, FR-014, FR-016, FR-021, SC-007, SC-008 [green: contracts/command-and-render.contract.md#C-30]
- [ ] T053 [US4] [blockedBy: T052] Verify affected pinned tests updated in the same pass: confirm all re-pinned test files carry the current→expected updates from `feature-ref.md` §6 (81 modify + 4 new guards + 5 deletions), no retained-behavior assertion was deleted/skipped/weakened (`git diff` audit), and existing obsolete/cleanup behavior assertions remain — 承载 FR-017, SC-009 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-39]
- [ ] T054 [US4] [blockedBy: T053] Run the mutation drill and new-guard coverage audit: execute at least one named mutation drill (restore a removed key in `src/specify_cli/__init__.py`, or inject `color` into the shared `.qoder/agents` target, or fabricate `.dsh/commands` in a temp `.specify/.tmp/` project), confirm a named guard turns red, restore the source and re-run to green; record command/exit/failing names in `.specify/specs/138-agent-support-rebalance/test-evidence/mutation-drill.txt`; run the 4 new guards plus updated tests via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh ... --workers 4` and record; confirm the drill is reversible and no scratch remains — 承载 FR-017, FR-019, SC-009 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-40]
- [ ] T055 [US4] [blockedBy: T054] Regenerate mirrors and command copies with zero drift: run `python3 scripts/python/sync-mirrors.py --write` (templates/shared/scripts/skills/agents mirrors incl. `.specify/templates/instructions-template.md`, `plan-template.md`, `tools.md`, `skills-template.md`, deleted `claudeignore-template`, `.specify/scripts/*`, `.specify/shared/*`, `.specify/skills/sdd-project-setup/*`) and `python3 scripts/python/regen-command-copies.py --write` (shared `.qoder/commands`, DeepSeek Harness bundles where present); refresh `.specify/instructions.md` via `scripts/bash/generate-instructions.sh`; confirm `sync-mirrors.py --check` rc 0, `regen-command-copies.py --check` rc 0, no manual mirror edits, no `.specify/templates/commands/` rebuild — 承载 FR-014, FR-015, SC-007, SC-008 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-41]

**Checkpoint**: US4 独立可验——别名闭集/sanitize/research、dogfooding 删除与保留、Qoder 重渲染、六行矩阵/差异表/来源表/glossary 冲突记录、模板收敛与镜像零漂移齐备。

---

## Phase 7: User Story 5 - 需求阶段保真、范围闭合与生命周期正确落账 (Priority: P2)

**Goal**: 委托原文逐字可复算；范围闭合以可判定包含式声明（base `9c5b6398…`、比较单元、机械导出允许差异集、结构不变量、推翻条件与复算命令）成立；历史档案只读与非支持适配器边界守住；生命周期两载体在 tasks 阶段保持 `Planned`、`Total Features` 132 不变，implement 收口时同趟 `Planned → Implemented`；硬非目标与隔离边界可验证；外部事实/Q-03、单 owner/闭集/中性表述、删除保留边界与无 `.bak` 可判定。

**Independent Test**: 重算 `**Input**` 310 字符 / 440 字节 / SHA-256 `e7a4aa7e…`；按 SC-011 五要件归类变更集（允许集外路径 0）；检查 `.specify/features.md` 138 行 `Planned`、`Total Features` 132 与 132 数据行、其他行状态不变；`git diff 9c5b6398…` 对历史 archive 为空；确认无 push/主仓/状态脊改动。

- [ ] T056 [US5] [blockedBy: T055] Record implement progress on both lifecycle carriers while keeping status `Planned` (tasks stage does not advance status; `Planned → Implemented` belongs to the implement close-out): update `.specify/features/138-agent-support-rebalance.md` Status Tracking and Last Updated and `.specify/features.md` 138 row Last Updated plus header Last Updated; `**Total Features**` stays 132 with 132 data rows; Spec Path/Feature Details pointers unchanged; 022/123/124/128/131/135/136/137 rows and details untouched — 承载 FR-018, SC-010 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-42]
- [ ] T057 [US5] [blockedBy: T056] Verify historical records read-only and non-support adapter scope: `git diff 9c5b6398f784ecbb6fd8066d29ea4b632d539d79 -- .specify/specs/<old> .specify/specs/.archive .specify/archive .specify/history .specify/knowledge docs/reference/history` empty (excluding this spec subtree and this-line wrap-up records); removed three keys appear only in dated records, the sanctioned obsolete registry, and negative guards; non-support adapters (`skills/internal/manage-agents/`, `skills/internal/archive-session/`, `scripts/js/better-harness/`, `scripts/python/{history-utils,evidence-utils,exec-quant,execution-config}.py`, `shared/declarations/facts/executor-enumeration-roots.yaml` historical exclusions) retain behaviour and are not presented as official support evidence — 承载 FR-006, FR-021, SC-002, SC-008 [green: contracts/support-set-and-profiles.contract.md#C-14]
- [ ] T058 [US5] [blockedBy: T057] Verify hard non-goals and isolation boundaries: no push, no branch switch, no worktree create/delete, no writes to main repo/other worktrees/state spine; no seventh official key, no half-support/implicit alias for removed keys; no second support table/registry/database/service/scheduler/cache/persistent index/third-party dependency; non-support adapter behaviour unchanged; no historical rewrite; no unrelated docs rewrite; no `/speckit.*` template semantics/section change; no new resident instructions top-level section; no runtime network; Python >=3.8 and CLI syntax compatibility preserved — 承载 FR-006, FR-021, SC-010 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-43]
- [ ] T059 [US5] [blockedBy: T058] Verify external facts discipline and Q-03 trigger: all product facts sourced from `.specify/specs/138-agent-support-rebalance/test-evidence/external-facts-2026-12-24.txt` official URLs with 2026-12-24 dates; docs mark URL/date/verified vs Assumption; Q-03 stays `deferred` with trigger (new dated evidence file `test-evidence/external-facts-<YYYY-MM-DD>.txt` on official updates; conflict → fast-fail reopen, no silent re-judgement); no fabricated facts; prototype not authoritative — 承载 FR-022, SC-004, SC-008 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-44]
- [ ] T060 [US5] [blockedBy: T059] Verify One Source of Truth, closed sets and client-neutral writing: support set/maps/counts owned by `AGENT_CONFIG` and derived tables only; docs matrix/difference tables/guards are projections checked against the owner; new/modified text obeys OST (pointer not copy), Bilingual Expression, Closed-Set Claims (decidable, no undefined aggregates), User-Facing Comprehension (errors/docs readable, bounded jargon), client-neutral, Directory Governance (no unregistered top-level dir); glossary handled per C-13 — 承载 FR-009, FR-016, FR-020, SC-008, SC-011 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-45]
- [ ] T061 [US5] [blockedBy: T060] Execute scope closure containment and recompute: base `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`; changed set = `git diff --name-only <base>` ∪ `git ls-files --others --exclude-standard`; classify each path against the allowed delta set (EAS snapshot `test-evidence/eas-snapshot-c4496a62c.txt` members plus `list_sha256`, spec-subtree evidence class, lifecycle target class, stage wrap-up record class, plan-declared updates/deletes/adds); outside-allowed count 0; structural invariants scan (no second support table, no `.dsh/commands`/`.dshignore`, shared `.qoder/agents` no `maxTurns`/`color`, mirrors not hand-edited, historical archives unchanged, main repo/other worktrees/state spine untouched, no push); record failure conditions and recompute commands in `.specify/specs/138-agent-support-rebalance/verification.md` — 承载 FR-020, SC-011 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-46]
- [ ] T062 [US5] [blockedBy: T061] Preserve requirements verbatim and stage evidence/wrap-up custody: re-verify the `**Input**` payload 310 chars / 440 bytes / SHA-256 `e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a`; confirm plan-stage evidence and tasks-stage evidence files present; run tasks-stage wrap-up (Run Determination / Exec Quant / Feedback Record / Threshold Notice non-blocking / Token Reflection / Docs Sync Eval / Close-out receipt; unit-id `skill:create-tasks`, run_id `r20261224T025726Z-138a`, missing sources `not_evaluated`); commit by explicit paths only, no push — 承载 FR-001, FR-018, FR-019, SC-010, SC-011 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-47]
- [ ] T063 [US5] [blockedBy: T062] Verify deleted/retained asset boundary and no `.bak`: removed templates/docs/test-only files deleted without `.bak`/`.backup`/`.orig`; `templates/vscode-settings.json` and `configure_vscode_settings` retained; `templates/codexignore-template` and `.codexignore` retained; `templates/claudeignore-template` and its mirror deleted; `docs/reference/cli/{claude-code,github-copilot,opencode}.md` and `docs/reference/skills/{claude,copilot}.md` deleted; repo `.claudeignore`, `CLAUDE.md`, old dogfooding dirs deleted per C-25; deletion did not touch user local settings, Qoder artifacts, supported aliases, or historical dated records — 承载 FR-003, FR-005, FR-015, FR-016, SC-002, SC-007, SC-008 [green: contracts/rejection-cleanup-and-closeout.contract.md#C-48]

**Checkpoint**: US5 独立可验——委托逐字、范围闭合、历史只读、硬非目标、外部事实/Q-03、单 owner/中性表述、删除保留边界与生命周期契约可判定。

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: quickstart 实测与 teardown、verification/SC 状态与 smoke 记录、docs-sync 评估、Completion Gate GATE-1…GATE-6 与记录式硬门终态读数、两载体收口。

- [ ] T064 [P] [blockedBy: T063] Quickstart rehearsal: execute `.specify/specs/138-agent-support-rebalance/quickstart.md` S-2, S-3, S-4, S-5, S-6, S-7, S-9 commands in sanctioned temp roots `.specify/.tmp/qs-138-*` (run `python3 .specify/scripts/python/gitignore-gate.py check-ignore` before the first temp write), capture real outputs and teardown S-10 in `.specify/specs/138-agent-support-rebalance/notes/quickstart-run.md` — 承载 FR-017, FR-020, SC-009, SC-011
- [ ] T065 [blockedBy: T064] Emit `.specify/specs/138-agent-support-rebalance/verification.md`: SC-001…SC-011 blocks (Path final/supporting, status, evidence; final SC-001…SC-007), smoke record (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=`), red-run record blocks for the two T017 labels `new guards (T006–T009)` and `re-pinned tests (T010–T015)` with all five `red_run_*` keys, deferred_tasks if any, GATE-1…GATE-6 readings — 承载 FR-017, SC-001, SC-002, SC-003, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009, SC-010, SC-011
- [ ] T066 [blockedBy: T065] Execute docs-sync evaluation per `.specify/shared/workflow/docs-step.md` and record the conclusion in `.specify/specs/138-agent-support-rebalance/test-evidence/docs-sync-eval.txt`; confirm `sync-mirrors.py --check` rc 0 and `regen-command-copies.py --check` rc 0 — 承载 FR-014, FR-016, SC-007, SC-008
- [ ] T067 [blockedBy: T066] Re-validate Completion Gate GATE-1…GATE-6 and the recorded hard gate (`closure-acceptance` per the 115 rules) against the current tree; record readings; no second `--full` run beyond the T001 slot — 承载 FR-017, FR-019, SC-009
- [ ] T068 [blockedBy: T067] Close-out: flip `.specify/features.md` 138 row and `.specify/features/138-agent-support-rebalance.md` `Planned → Implemented` in the same trip (`**Total Features**` stays 132; other rows untouched); write the close-out receipt in `.specify/retention/closeout/<timestamp>-r20261224T025726Z-138a-138-agent-support-rebalance-tasks.md` and `.specify/specs/138-agent-support-rebalance/test-evidence/close-out-receipt.txt`; run `gitignore-gate.py classify` on the close-out candidate set; single close-out commit; no push — 承载 FR-018, FR-020, SC-010, SC-011

---

## Parallel Example: Setup and Foundational

```bash
# Implement-start full-suite baseline slot (E2, before any other task):
Task: "T001 full-suite baseline slot (--full --names-out .specify/specs/138-agent-support-rebalance/baseline-failed.txt)"

# Setup (disjoint write faces, after T001):
Task: "T002 pre-change measurements + notes/ + check-ignore readings"
Task: "T003 freeze/confirm coverage-baseline + claim-time accounting"
Task: "T004 re-verify commission **Input** payload + plan-owned read-only custody"

# Foundational test wave (write-disjoint files, after T005 lands):
Task: "T005 rewrite tests/fixtures/ai_tools_support.py"
Task: "T006 create tests/contract/test_agent_support_set_contract.py"
Task: "T007 create tests/contract/test_legacy_asset_cleanup_contract.py"
Task: "T008 create tests/contract/test_deepseek_harness_contract.py"
Task: "T009 create tests/contract/test_qoder_family_render_contract.py"
Task: "T010-T015 re-pin the six affected-test batches (disjoint files)"
Task: "T016 delete the five removed-only tests"
# Red-run barrier (T017) then baseline pointer (T018) before any implementation edit.
```

## Implementation Strategy

### MVP First

**MVP scope rule**: the MVP is the smallest set of **same-priority** user stories whose checkpoints are each independently testable. Here all three P1 stories (US1 removal/rejection/cleanup → US2 DeepSeek Harness → US3 Qoder family) form the minimum valuable increment; US4 (aliases/dogfooding/mirrors/docs) and US5 (fidelity/closure/lifecycle) follow as P2 convergence and closure.

1. Complete Phase 1 Setup and Phase 2 Foundational (fixture, 4 guards, affected-test re-pin, red run).
2. Complete US1 → US2 → US3 in phase order; each checkpoint is independently testable via the named guard nodes and committed quickstart samples.
3. **STOP and VALIDATE**: run the 4 new guards + updated pinned tests via `scripts/bash/run-tests.sh`.
4. Complete US4 + US5 + Polish; run GATE-1…GATE-6 and the recorded hard gate; close out both carriers `Planned → Implemented`.

### Incremental Delivery

1. Setup + Foundational → red-first evidence recorded (two labeled blocks: `new guards (T006–T009)` fails on the old support set, `re-pinned tests (T010–T015)` fails on old pins), baseline-failed frozen.
2. US1 → six-key owner tables, pre-write rejection, four-kind legacy cleanup/migrate same-source green.
3. US2 → DeepSeek Harness SKILL bundle generation, coverage 100%, annotated reject, source/assumption docs green.
4. US3 → Qoder three keys, shared commands/agents render, unmapped reporting, manifest/idempotence, migration docs green.
5. US4 → alias generator/sanitize/research, dogfooding re-render and removal, docs matrix/differences, templates, mirrors zero drift, mutation drill green.
6. US5 + Polish → scope closure, historical read-only, external facts, lifecycle, quickstart run, verification + smoke, gates, close-out.

---

## Work Package Suggestions (for implement scheduling)

*Advice only — actual dispatch belongs to the implement driver. Partitioned by write faces; each package holds at most sixteen task rows (target about ten).*

| WP | Task range | Count | Primary write faces | Parallelism |
|----|------------|-------|---------------------|-------------|
| WP-1 Setup & test wave A | T001–T012 | 12 | `notes/`, `coverage-baseline.txt`, `test-evidence/`, `tests/fixtures/ai_tools_support.py`, 4 new guards, pinned batches A–C | T001 serial full-suite baseline slot (E2); T002–T004 parallel; once T005 lands, T006–T012 write-disjoint test files → parallel (`write_isolation=worktree`) |
| WP-2 test waves B/C + US1 | T013–T027 | 15 | remaining pinned tests; then `src/specify_cli/__init__.py` (shared serial spine) | T013–T016 write-disjoint test files → parallel after T005; T017–T018 red-run barriers; T019–T027 serial on `src/specify_cli/__init__.py` |
| WP-3 US2 + US3 | T028–T040 | 13 | `src/specify_cli/__init__.py`, `scripts/python/regen-command-copies.py`, DSH/Qoder docs pages + migration text | serial (shared `src/specify_cli/__init__.py` and docs); T030/T040 verify rows read-only on tests |
| WP-4 US4 surfaces & docs | T041–T052 | 12 | `scripts/bash/*`, `scripts/python/*`, `shared/*`, `docs/*`, `README.md`, `.qoder/agents/*`, `.qoder/commands/*`, `.specify/agents/.render-manifest.json`, dogfooding deletion paths, `templates/*` | serial (shared docs/templates/.qoder surfaces); deletion set T047 is disjoint from edits but sequenced after `.qoder` re-render |
| WP-5 US4 convergence + US5 | T053–T063 | 11 | test-evidence, mirrors (`.specify/*`), `features.md`, feature detail, `verification.md` evidence | serial (mirrors and lifecycle carriers are shared files) |
| WP-6 Polish & close-out | T064–T068 | 5 | `notes/quickstart-run.md`, `verification.md`, `test-evidence/docs-sync-eval.txt`, close-out receipt, both carriers | T064 `[P]` after T063; T065–T068 serial |

- **Write-disjoint packages that may run in parallel**: only inside WP-1 / WP-2 test waves (T002–T004; T005 once landed then T006–T016 across disjoint test files; `write_isolation=worktree`). No two full WPs are pairwise write-disjoint: WP-2…WP-3 share `src/specify_cli/__init__.py`; WP-3/WP-4 share docs pages and `.qoder` surfaces; WP-5/WP-6 share `verification.md` and both lifecycle carriers.
- **Serial by shared file**: all edits to `src/specify_cli/__init__.py` are one serial chain (T019–T028, T031, T033, T035–T039, T048); `.specify/features.md` and `.specify/features/138-agent-support-rebalance.md` are written by T056 and T068 only; mirrors/command copies are written by T055 (and `.qoder/commands` refreshed in T046) only.
- **Optional packing**: WP-2 (15 rows) stays under the sixteen-row cap; WP-1 (12) and WP-3 (13) cannot merge (25 rows and shared src spine). Do not split T019–T027 (one serial src chain).

---

## Notes

- `[P]` 仅表示可并行；带 `[blockedBy:]` 的行必须在被列任务全部 `[X]` 后开始；`[green:]` 认领每条恰好一次且不随行序回退（`validate-tasks.py` 零 warning 校验）。4 个新守卫及受影响测试只在 Foundational 改写一次（T006–T016），后续故事行只读调用，不重复写入测试文件。
- Tests Mode ON：红跑 T017 在 T019 任何实现编辑之前记录（`notes/red-first-evidence.md`，两个带 label 块：`new guards (T006–T009)` 与 `re-pinned tests (T010–T015)`），并在 implement 阶段以 GATE-5 格式成块落入 `verification.md`；至少一项具名变异演练（恢复 removed key / 注入共享目标 `color` / 伪造 `.dsh/commands`）由 T054 执行、转红后复原转绿，证据落 `test-evidence/mutation-drill.txt`。
- 48 条款 `[green:]` 认领按三条契约各自升序分区：support-set-and-profiles C-01…C-05（T019）、C-06…C-08（T031–T033）、C-09…C-13（T041–T045）、C-14（T057）；command-and-render C-15…C-17（T028）、C-18…C-23（T034–T039）、C-24…C-30（T046–T052）；rejection-cleanup-and-closeout C-31…C-38（T020–T027）、C-39…C-41（T053–T055）、C-42…C-48（T056–T063）。
- Plan-Derived Coverage 487 行 = 397 Expected Artifact Set 成员（standard 10 + feature-delivery 295 + pinned-test 90 + lifecycle 2）+ 90 affected pinned-test 文件（F-1…F-12，81 modify + 4 create + 5 delete）。EAS 成员/affected 条目无一遗漏、无孤儿行；实现与测试改写按本表 owning task 收口。
- 两顶帽子与镜像纪律：框架源在 `src/`、`templates/`、`shared/`、`scripts/`、`skills/`、`docs/`、`README.md`；`.specify/` 镜像只由 `scripts/python/sync-mirrors.py --write` 生成，per-tool 副本只由 `scripts/python/regen-command-copies.py --write` 生成（共享 `.qoder/commands` 去重后取官方序首 key `qodercli`；不重建 `.specify/templates/commands/`）；禁止手改镜像。
- 既有 owner 只读边界：`requirements.md`、`plan.md`、`research.md`、`data-model.md`、`contracts/`、`quickstart.md`、`feature-ref.md` 只读消费（tasks 阶段零 plan-owned 改动）；历史 `.specify/specs/<旧编号>/`、archive、history、session 既有文件、knowledge、`docs/reference/history/` 只读不改；状态脊、主仓、其他 worktree 不触碰。
- 不 push、不切分支、不建删 worktree、不写主仓、不还原既有脏文件、不修改历史档案、不改变 `**Input**`；临时探针只落受制裁根 `<worktree>/.specify/.tmp/`（首写前 `gitignore-gate.py check-ignore`）并在结束前清理（Gitignore Discipline 两检查点见 § Format）。
- 测试唯一入口：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`（单节点/单文件 `--serial`、一般小集 `--workers 4`、全量仅按 136 两槽位约定：implement 仅 T001 一次 `--full --names-out .specify/specs/138-agent-support-rebalance/baseline-failed.txt`）；tasks 阶段文档型 E3 `test-evidence/tasks.jsonl` 记 `status=not-run-docs-only`（六字段，`stage_base=0bf315d90d859a9cbe238682bde1156fe8db1688`），未运行 pytest / 未 `--full`。
- `pre-analyze-check --stage tasks` 的 `missing-path` advisory 在实现前属预期（新增/待演进交付与示例路径尚未创建）；`error` 必须为 0。
- 阶段 wrap-up（tasks 阶段已完成）：unit-id `skill:create-tasks`、run_id `r20261224T025726Z-138a`、feature `138-agent-support-rebalance`；Run Determination / Exec Quant / Feedback Record / Threshold Notice（非阻塞、不外发）/ Token Reflection（不虚构） / Docs Sync Eval（`无需记录`）/ Close-out（`.specify/retention/closeout/` receipt + `gitignore-gate.py classify`）；提交按显式路径，不 `git add -A`/`.`，不 push/不切分支/不建删 worktree。
- PLAN-EDIT: none（tasks 阶段零 plan-owned 改动；requirements/plan/contracts 语义未改）。并发读数：requested=24 / effective=1 / effective_reason=single-unit。
