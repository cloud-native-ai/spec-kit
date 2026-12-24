# Feature Reference: 138-agent-support-rebalance（Agent Support Set Rebalance / 代理支持集再平衡）

**Feature ID**: 138
**Feature Name**: Agent Support Rebalance（代理支持集再平衡）
**Spec**: `.specify/specs/138-agent-support-rebalance/requirements.md`（22 FR / 11 SC / 12 Shared Strings / 20 Assumptions / Clarifications Session 2026-12-24 CL-01…CL-05）
**Bundle**: `.specify/specs/138-agent-support-rebalance/plan.md` + 本文件 + `research.md` + `data-model.md` + `contracts/`（3 文件 48 条款 C-01…C-48）+ `quickstart.md` + `feature-ref.md`
**Date**: 2026-12-24

## 1. 绑定关系（requirements 阶段已裁定；本阶段沿用）

- 独立 Feature 138（`Agent Support Rebalance（代理支持集再平衡）`）；不改绑 022/136/137 等既有 Feature，不改其任何状态/制品。合法依据：`.specify/features.md` 138 行与 `.specify/features/138-agent-support-rebalance.md` 已在 requirements 阶段登记（Draft）；本 plan 阶段两载体同趟 `Draft → Planned`、`Total Features` 保持 132、`Last Updated` 同趟更新；`/speckit.plan` MUST NOT 落 `Implemented`。
- `Feature 138` 的官方支持集六键 owner 仍为 `src/specify_cli/__init__.py` 的 `AGENT_CONFIG` / `_OFFICIAL_ASSISTANT_KEYS`（`AGENT_CONFIG` 与派生表）；022 提供被改造的既有支持集机制但已完成且只读；136 提供效率/测试纪律只读；137 提供文件时空坐标只读。本特性只读引用其边界，不写其规格树/状态/档案。

## 2. 交付根与镜像映射（two hats）

**Baseline（plan 开始，2026-12-24 实测）**：`sync-mirrors.py --check` rc 0（templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 147 / shared 153 files byte-identical + 6 projection ok）；`regen-command-copies.py --check` rc 0。判据为**本 spec 触及的镜像对无 NEW drift**（不写预写绝对通过断言）。

| 源（编辑点） | 镜像/生成副本（必须同样落位） | 生成器 | 核对 |
|---|---|---|---|
| `templates/instructions-template.md` | `.specify/templates/instructions-template.md` | `sync-mirrors.py --write` | 与基线 rc0 比较无 NEW drift；`cmp` 逐字节 |
| `templates/plan-template.md` | `.specify/templates/plan-template.md` | 同上 | 同上 |
| `templates/tools.md` | `.specify/templates/tools.md` | 同上 | 同上 |
| `templates/skills-template.md` | `.specify/templates/skills-template.md` | 同上 | 同上 |
| `templates/claudeignore-template`（删除） | `.specify/templates/claudeignore-template`（删除） | 同上 | 两侧均不存在 |
| `templates/commands/{agents,instructions,tools}.md` | `.qoder/commands/speckit.{agents,instructions,tools}.md`（共享目录，官方顺序首 key `qodercli` 生成；不重建 `.specify/templates/commands/`） | `regen-command-copies.py --write`（共享 dir 去重 + DSH 目录包识别） | `--check` rc 0；其余 `.qoder/commands` 33 副本无 drift |
| `shared/workflow/agent-configuration.md` | `.specify/shared/workflow/agent-configuration.md` | `sync-mirrors.py --write` | 逐字节 |
| `shared/workflow/symlink-model.md` | `.specify/shared/workflow/symlink-model.md` | 同上 | 逐字节 |
| `shared/definitions/agent-definitions.md` | `.specify/shared/definitions/agent-definitions.md` | 同上 | 逐字节 |
| `shared/definitions/tool-definitions.md` | `.specify/shared/definitions/tool-definitions.md` | 同上 | 逐字节 |
| `shared/definitions/prompt-adherence-definitions.md` | `.specify/shared/definitions/prompt-adherence-definitions.md` | 同上 | 逐字节 |
| `shared/definitions/dogfooding-definitions.md` | `.specify/shared/definitions/dogfooding-definitions.md` | 同上 | 逐字节 |
| `scripts/bash/generate-instructions.sh` | `.specify/scripts/bash/generate-instructions.sh`（pair `scripts→.specify/scripts`, strict + bash-version-guard projection） | 同上 | 逐字节；脚本 `--help/--version` 不破坏 |
| `scripts/bash/research-project.sh` | `.specify/scripts/bash/research-project.sh` | 同上 | 逐字节 |
| `scripts/python/sanitize-utils.py` | `.specify/scripts/python/sanitize-utils.py` | 同上 | 逐字节；migrate 引擎同源 |
| `scripts/python/regen-command-copies.py` | `.specify/scripts/python/regen-command-copies.py` | 同上 | 逐字节；canonical copy 拒绝镜像调用语义保持 |
| `scripts/python/seal-utils.py` | `.specify/scripts/python/seal-utils.py` | 同上 | 逐字节（扫描根更新） |
| `scripts/python/surface-interface-check.py` | `.specify/scripts/python/surface-interface-check.py`（python-version-bridge projection） | 同上 | 逐字节；`--help`/`--version` 不破坏 |
| `skills/external/sdd-project-setup/{SKILL.md,references/setup-recipes.md,scripts/logical-framework.py,scripts/mechanism-inventory.py}` | `.specify/skills/{sdd-project-setup/SKILL.md, sdd-project-setup/references/setup-recipes.md, sdd-project-setup/scripts/logical-framework.py, sdd-project-setup/scripts/mechanism-inventory.py}`（external→flat） | 同上 | 逐字节（如需修改：SKILL 目标 AI 工具六键/recipe roster/instruction file 名单同步；若实际无需修改在 implement 记录） |
| `.specify/instructions.md` | 由 `scripts/bash/generate-instructions.sh` 刷新（不手改；`templates/instructions-template.md` → live） | 刷新脚本 | 六键支持清单/受支持别名模型；与模板的 Project Overview 融合保持 |
| `.specify/glossary.md` | 无镜像；既有 user 词条不静默覆盖；冲突记录证据 `test-evidence/glossary-conflict.txt` | `glossary-utils.py detect-conflict` | 证据文件落盘；不新增过时陈述 |
| `.qoder/agents/*.agent.md`（39） + `.specify/agents/.render-manifest.json` | 由 `render_agents_for_tool(..., "qodercli"/"qoder-ide")` 重渲染（非镜像对；仓库 dogfooding 产物） | CLI renderer | 39 文件无 maxTurns/color；manifest 39 entries；双键字节一致 |
| 仓库 dogfooding 删除集（C-25） | 无镜像（直接删除，git 历史即备份） | — | 删除路径不存在；保留路径存在；无 `.bak` |
| `.specify/features/138-agent-support-rebalance.md`、`.specify/features.md`、`.specify/specs/138-agent-support-rebalance/**`、`test-evidence/**` | —（无镜像/无分发义务） | — | 生命周期/证据面登记 |

## 3. FR → 条款映射（22 行；从条款尾标机器派生）

| FR | 条款 | 契约文件 |
|----|------|----------|
| FR-001 | C-47 | `contracts/rejection-cleanup-and-closeout.contract.md` |
| FR-002 | C-26, C-31, C-01, C-02 | `contracts/command-and-render.contract.md`、`contracts/rejection-cleanup-and-closeout.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-003 | C-48, C-03, C-04 | `contracts/rejection-cleanup-and-closeout.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-004 | C-15, C-22, C-23, C-26, C-31, C-32, C-33, C-01 | `contracts/command-and-render.contract.md`、`contracts/rejection-cleanup-and-closeout.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-005 | C-34, C-35, C-36, C-37, C-38, C-48 | `contracts/rejection-cleanup-and-closeout.contract.md` |
| FR-006 | C-30, C-43, C-11, C-14 | `contracts/command-and-render.contract.md`、`contracts/rejection-cleanup-and-closeout.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-007 | C-17, C-22, C-23, C-28, C-02, C-05 | `contracts/command-and-render.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-008 | C-15, C-16, C-17, C-28 | `contracts/command-and-render.contract.md` |
| FR-009 | C-28, C-45, C-12 | `contracts/command-and-render.contract.md`、`contracts/rejection-cleanup-and-closeout.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-010 | C-18, C-22, C-23, C-29, C-02, C-06, C-07 | `contracts/command-and-render.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-011 | C-18, C-19, C-20, C-21, C-22, C-23, C-29, C-06, C-08 | `contracts/command-and-render.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-012 | C-29, C-07 | `contracts/command-and-render.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-013 | C-15, C-27, C-02, C-03, C-04, C-05, C-08 | `contracts/command-and-render.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-014 | C-18, C-30, C-41, C-09, C-10, C-11 | `contracts/command-and-render.contract.md`、`contracts/rejection-cleanup-and-closeout.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-015 | C-21, C-24, C-25, C-41, C-48 | `contracts/command-and-render.contract.md`、`contracts/rejection-cleanup-and-closeout.contract.md` |
| FR-016 | C-27, C-30, C-45, C-48, C-11, C-12, C-13 | `contracts/command-and-render.contract.md`、`contracts/rejection-cleanup-and-closeout.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-017 | C-39, C-40 | `contracts/rejection-cleanup-and-closeout.contract.md` |
| FR-018 | C-42, C-47 | `contracts/rejection-cleanup-and-closeout.contract.md` |
| FR-019 | C-40, C-47 | `contracts/rejection-cleanup-and-closeout.contract.md` |
| FR-020 | C-45, C-46 | `contracts/rejection-cleanup-and-closeout.contract.md` |
| FR-021 | C-30, C-43, C-14 | `contracts/command-and-render.contract.md`、`contracts/rejection-cleanup-and-closeout.contract.md`、`contracts/support-set-and-profiles.contract.md` |
| FR-022 | C-28, C-29, C-44 | `contracts/command-and-render.contract.md`、`contracts/rejection-cleanup-and-closeout.contract.md` |

## 4. SC → 证据/守卫映射（11 行）

| SC | 验收场景 | 证据路径 / 守卫 |
|----|----------|-----------------|
| SC-001 | US1 场景 1 | `tests/contract/test_agent_support_set_contract.py`（六键闭集/顺序/profile/派生表/folder 例外）+ 既有 `tests/unit/test_ai_tools_support_matrix.py`、`test_tier_classification.py`；EAS/`contracts/support-set-and-profiles` C-01…C-05 |
| SC-002 | US1 场景 2 | `tests/contract/test_agent_support_set_contract.py`（init/render 拒绝/默认/`--ignore-agent-tools`/零写/消息元素/help/check）+ `test_agent_render.py`、`test_render_trigger_cli.py`；C-01, C-22, C-26, C-31…C-33 |
| SC-003 | US1 场景 3 | `tests/contract/test_legacy_asset_cleanup_contract.py`（四类候选/保留 reason/排序/幂等/migrate 同源/archive-first/notes）+ `test_cleanup_obsolete_assets.py`、`test_migrate_planner.py`、`test_migrate_engine_contract.py`；C-34…C-38 |
| SC-004 | US2 场景 1 | `tests/contract/test_deepseek_harness_contract.py`（config/init/SKILL bundle/frontmatter/description 来源/正文说明/`$ARGUMENTS` 原样/arg None/无伪造目录/annotated/render 拒绝/幂等/coverage）+ docs 守卫；C-05, C-15…C-17, C-28；C-02 |
| SC-005 | US3 场景 1 | `tests/contract/test_qoder_family_render_contract.py`（三键 profile/detect/共享 render 共同字段/无 maxTurns·color/unmapped/manifest/双键字节一致/幂等/`--ai qoder` 拒绝/差异表）+ `test_agent_render*.py`、`test_agent_surface_docs.py`；C-06, C-08, C-18…C-23, C-29 |
| SC-006 | US3 场景 3 | `tests/contract/test_qoder_family_render_contract.py` / `test_agent_support_set_contract.py`（迁移说明、无别名、`--ai qoder` skip CLI、`--ai qodercli` 二进制检查、`.qoder/` 检测三键、folder 例外、`.qoder/` 产物不清理）+ `test_qoder_bootstrap.py`；C-06…C-08, C-29 |
| SC-007 | US4 场景 1 | `tests/contract/test_agent_support_set_contract.py`（生成器别名闭集、sanitize/research 清单、dogfooding 路径存在性、`.qoder/agents` 无旧字段、`.specify/instructions.md` 六键、`sync-mirrors --check` rc0）+ `test_proactive_trigger_section.py`、`test_sanitize_checks_*`、`test_tools_domain.py`；C-04, C-09…C-11, C-24, C-25, C-41 |
| SC-008 | US1 场景 4 | docs 守卫（`tests/contract/test_agent_support_set_contract.py` 文档投影节 + `test_agent_surface_docs.py` + 新 `test_deepseek_harness_contract.py`/`test_qoder_family_render_contract.py` 文档断言）：矩阵六行/差异表/来源假设表/删页/glossary 冲突/历史只读/无新增常驻节；C-11…C-14, C-27…C-30, C-44, C-45 |
| SC-009 | US4 场景 3 | `scripts/bash/run-tests.sh`（定向 `--serial`/`--workers 4`）新守卫 + 受影响 pin 更新清单 + 变异演练记录（`test-evidence/mutation-*.txt`）+ `test-evidence/plan.jsonl` E3 `not-run-docs-only`；C-39, C-40 |
| SC-010 | US5 场景 1 | `test-evidence/plan-gates.txt` + 两载体字段读取 + `tests/contract/test_registry_completeness.py::test_c3_features_header_count_matches_rows` 口径 + git 状态基线；C-42, C-43, C-47 |
| SC-011 | US5 场景 2 | `test-evidence/verbatim-check.txt`（310/440/e7a4…）+ `test-evidence/eas-snapshot-<sha>.txt` + `test-evidence/dirty-file-baseline.txt` + 变更集归类/结构不变量脚本输出（quickstart S-9）；C-45, C-46, C-47 |

## 5. 交付面与 EAS 结构摘要

- **standard-spec-stage（10）**：`plan.md`、`research.md`、`data-model.md`、3 份 `contracts/*.contract.md`、`quickstart.md`、`feature-ref.md`、`tasks.md`（tasks 阶段产出，本阶段不创建，EAS 成员）、`verification.md`（implement 产出，EAS 成员）。
- **feature-delivery**：
  - 源码/脚本：`src/specify_cli/__init__.py`、`scripts/bash/generate-instructions.sh`、`scripts/bash/research-project.sh`、`scripts/python/{sanitize-utils,regen-command-copies,seal-utils,surface-interface-check}.py` + `.specify/scripts/` 镜像；`skills/external/sdd-project-setup/{SKILL.md,references/setup-recipes.md,scripts/logical-framework.py,scripts/mechanism-inventory.py}` + `.specify/skills/` 镜像。
  - 模板/镜像：`templates/{instructions-template,plan-template,tools,skills-template}.md`（+ `.specify/templates/` 镜像）；`templates/commands/{agents,instructions,tools}.md`（+ `.qoder/commands/` 对应副本）；`templates/claudeignore-template` 与镜像删除；`.specify/instructions.md`。
  - shared/镜像：`shared/workflow/{agent-configuration,symlink-model}.md`、`shared/definitions/{agent-definitions,tool-definitions,prompt-adherence-definitions,dogfooding-definitions}.md`（+ `.specify/shared/` 镜像）。
  - 文档：`README.md`、`docs/tutorials/{installation,quickstart}.md`、`docs/concepts/overview.md`、`docs/reference/cli/{supported-agent-tools,qoder-cli,codex-cli,hermes-agent}.md` 修改；`docs/reference/cli/{deepseek-harness,qoder,qoder-ide}.md` 新增；`docs/reference/cli/{claude-code,github-copilot,opencode}.md` 删除；`docs/reference/skills/{qoder,sdd-project-setup}.md` 修改；`docs/reference/skills/{claude,copilot}.md` 删除；`docs/reference/commands/{instructions,agents,tools}.md`、`docs/reference/agents/{templates-and-agents,command-and-skills}.md` 修改。
  - 仓库 dogfooding：删除 183 路径（6 目录 174 文件 + 9 根/别名/ignore），保留 `.claude/settings.local.json`/`.qoder/settings.local.json`/Qoder 产物/受支持根别名；修改 `.qoder/agents/*.agent.md`（39）与 `.specify/agents/.render-manifest.json`；修改 `.qoder/commands/speckit.{agents,instructions,tools}.md`。
  - 证据：`.specify/specs/138-agent-support-rebalance/test-evidence/`（规格子树证据类，含 `glossary-conflict.txt`、`plan-gates.txt`、`plan-measurements.txt`、`plan-audit.md`、`plan.jsonl`、`fact-impact-sweep.txt`、`eas-snapshot-<sha>.txt`、`overlap-plan.json`、`*gitignore-gate*`、后续 implement 变异证据）。
- **pinned-test（86 modify + 4 create + 5 delete）**：见 § 6。
- **lifecycle-target（2）**：`.specify/features/138-agent-support-rebalance.md`、`.specify/features.md`。
- 完整成员清单（逐个 whole-file path）见 `plan.md` § Expected Artifact Set 与 `test-evidence/eas-snapshot-<sha>.txt`（含 `list_sha256`）。

## 6. Pinned-test 影响面（86 modify / 4 create / 5 delete）

> 重钉基线来自 `plan.md` § Fact Impact Sweep 与 `test-evidence/fact-impact-sweep.txt`；每项均保留既有行为断言，仅更新 pin 值/路径/键集合；删除项仅限纯被移除行为测试。旧三键/旧路径精确列表见 F-1…F-12。
> **closure-repair（2026-12-24）**：138 有意变更 shared 定义/模板中性/旧键输入后，追加 5 个 pinned-test 文件重钉/适配（见 § 6.7）；`pinned-test` 面 81 modify → 86 modify（总计 95），EAS 403 → 408（closure-repair minor PLAN-EDIT）。

### 6.1 核心支持集/配置/渲染（FR-017 最小集合 + 补充）
- `tests/fixtures/ai_tools_support.py` — `_OFFICIAL_ASSISTANTS` 改新六键；seed 文案六键；移除 claudeignore 模板创建（或改为 legacy 夹具参数）；DSH/Qoder 夹具辅助补齐。
- `tests/unit/test_ai_tools_support_matrix.py` — 六键 set 改新；folder 唯一性改为 Qoder 家族例外；`copilot`/`claude` requires_cli 测试改 `deepseek-harness`/`qodercli` 等。
- `tests/unit/test_tier_classification.py` — `TIER1_KEYS={codex,qodercli}`、`TIER2_KEYS={deepseek-harness,hermes,qoder,qoder-ide}`。
- `tests/contract/test_tool_mapping.py` — `RENDER_TOOLS={qodercli,qoder-ide}`、`ANNOTATED_TOOLS={codex,hermes,qoder,deepseek-harness}`、`EXPECTED_TARGET_DIRS` 改；保留 m1…m7 语义。
- `tests/unit/test_qoder_bootstrap.py` — `qoder` 断言改 Desktop（name/url/requires_cli False）；`.qoder/commands`/`.qoder/skills` 生成行为保留并补 `qodercli`/`qoder-ide` 共享验证。
- `tests/contract/test_qoder_command_frontmatter.py` — 保留 `.qoder/commands` 全覆盖断言；追加三 Qoder key 共享同一生成集/描述来源一致。
- `tests/contract/test_agent_render.py` — 参数化工具/目录改 `qodercli`/`qoder-ide`（共享 `.qoder/agents`）；qoder 输出断言改为仅共同字段、无 maxTurns/color、unmapped 排序去重；移除 claude/opencode/copilot 专有测试，保留 R-1…R-10/C6 适用于共享目标语义。
- `tests/contract/test_agent_render_migration.py` — 渲染调用改 `qodercli`/`qoder-ide`；R7 工具切换改为共享目标/其余 tool 语义（或 qodercli↔qoder-ide 幂等/保留）；保留 backup/prune/instance-wins/real files。
- `tests/contract/test_render_trigger_cli.py` — 合法 key 改 `qodercli`/`qoder-ide`；`--ai qoder`、`codex`、`hermes`、`deepseek-harness`、removed/unknown 拒绝断言与消息元素；unmapped 摘要；保留原有团队/seat 测试（改合法 key）。
- `tests/contract/test_agent_chain_guards.py` — `_render` 默认 `qodercli`/`qoder-ide`；移除 `maxTurns` 断言改共同字段/tools；保留 seat/foreign 检验。
- `tests/contract/test_agent_surface_docs.py` — 保留 `.qoder/agents`/frontmatter/`~/.qoder/agents`/owner pointer 断言；追加 qodercli/qoder-ide 共享声明与三页检查。
- `tests/contract/test_capability_matrix_contract.py` — `copilot` 断言改 `deepseek-harness`（或 hermes + 新键）。
- `tests/contract/test_cleanup_obsolete_assets.py` — 既有 obsolete 行为保留（qoder 用例）；`copilot` 扩展测试改 legacy 命令/或删除并转新 cleanup 守卫；新增四类 legacy 正反/保留用例（或移入新守卫）。
- `tests/contract/test_codex_init_contract.py` / `test_hermes_init_contract.py` — 保留 profile 断言；补六键序/被移除键缺席/共享 maps 断言（同趟重钉）。
- `tests/contract/test_status_digest.py` — `EXPECTED_COPIES` 改 `.qoder/commands/speckit.status.md` 单条（共享目录），`_agent_for` 适配首个 key；"four copies" 断言改当前副本集合。
- `tests/contract/test_checklist_gate.py` — `copy_local_templates` claude→codex；live dirs 断言改 `.qoder/commands`；fanout 循环适配共享 key 去重。
- `tests/contract/test_closure_hard_gate.py` — `DECLARED_COPIES` 移除旧三副本、保留 `.qoder/commands/speckit.implement.md`（derived 会随 `_ASSISTANT_COMMAND_DIRS` 自动一致）。
- `tests/contract/test_fast_fail_discipline.py` — `AGENT_TREES` 改 `.qoder/agents` 单树（保留 clause 逐字节断言）。
- `tests/contract/test_proactive_trigger_section.py` — `EXTRA_LINKS` 改 QODER.md/.qoder aliases（移除 `.claude/project_rules.md`）；`EXPECTED_LINK_COUNT` 按新闭集重钉（5）；`_INSTRUCTIONS_FILE_MAP` 断言 5 keys / 2 distinct files。
- `tests/contract/test_tools_domain.py` — 仅检 `codexignore-template` store-root release；断言 `claudeignore-template` 不存在。
- `tests/contract/test_sdd_diffusion.py` / `test_line_registration_wiring.py` / `test_agent_dispatch_mechanism.py` — 兼容别名列表（`COMPATIBILITY_PATHS`/`LINKS`/`CLAUDE_FILES`）改受支持别名（`AGENTS.md`,`QODER.md`,`HERMES.md` 等）；保留 symlink/指向断言；`test_agent_dispatch_mechanism` 的未用常量更新。
- `tests/contract/test_mirror_root_guard.py` — render 调用改 `qodercli`；保留 `.specify` 根拒绝断言。
- `tests/integration/test_init_agents.py` — `TOOL_DIRS` 改 render 工具 `qodercli`/`qoder-ide`（共享 `.qoder/agents`）与 naming；保留真实文件/非 symlink 断言。
- `tests/integration/test_persistent_agent_lifecycle.py` — 渲染调用改 `qodercli`/`qoder-ide`；断言路径 `.qoder/agents/system-designer.agent.md` 保留。
- `tests/integration/test_ai_tools_init_all_assistants.py` — `ext_map` 更新六键；DSH 断言目录包而非平文件（`speckit-<stem>/SKILL.md`）；保留核心目录/>=3 命令断言。
- `tests/integration/test_ai_tools_multi_assistant_coexistence.py` — profile 映射改六键 folders；全部六键共存 init；保留共享 core 完整断言。
- `tests/contract/test_skills_symlink_regression.py` — 保留 `.qoder`/supported；移除 `.github`/`.claude`/`.opencode` 测试；补 `.codex`/`.hermes`/`.qoder`（及 qodercli/qoder-ide 共享）断言。
- `tests/unit/test_ensure_symlink.py` — 通用 helper 测试示例目录改 `.ko?` -> 使用 `.codex`/`.qoder` 等受支持目录（保留 helper 行为断言）。

### 6.2 旧键调用/集成行为改写（保留行为，不改语义）
- `tests/integration/test_ai_tools_instruction_preservation.py` — 改写为受支持配对（codex/deepseek-harness/qoder/hermes），保留 instructions/features/CLAUDE 式自定义保护断言（改用受支持别名）。
- `tests/integration/test_ai_tools_refresh_isolation.py` — 改用 codex/qodercli/deepseek-harness 等；保留刷新不覆盖/不删其他 root/用户文件断言。
- `tests/integration/test_ai_tools_repeat_run_idempotence.py` — 改用受支持 key；保留重复/多 assistant 幂等断言。
- `tests/integration/test_ai_tools_validation_summary.py` — 改用受支持 key；detection 期望含 `.qoder/`→三键、`.dsh/`→deepseek-harness。
- `tests/integration/test_ai_tools_partial_core_repair.py` — `copilot`→`codex`（或受支持 key）；保留核心资产修复/保留断言。
- `tests/integration/test_hermes_init.py` — 第 54 行 `claude`→`codex`；保留 hermes profile/core preservation。
- `tests/integration/test_shared_dir_install.py` — `copy_local_templates` key 改 `codex`（或 qodercli）；保留 shared dir 安装断言。
- `tests/integration/test_specify_gitignore_install.py` — 同上。
- `tests/contract/test_upgrade_end_state.py` — 同上（key 改受支持）。
- `tests/contract/test_git_workflow_observe.py` — 同上（3 处）。
- `tests/contract/test_surface_interface_contract.py` — `generate_commands("claude")`→受支持 key（如 codex）；保留 marker/frontmatter/surface 分类断言。
- `tests/unit/test_cli_toml_command_render.py` — `generate_commands("claude","toml")`→`codex`（toml 格式能力保留）。
- `tests/unit/test_initialization_result_summary.py` — 示例值改受支持 key（copilot/claude 字符串改 codex/qodercli；断言不变）。
- `tests/unit/test_init_summary_tiers.py` — assistant 示例改 `qodercli`/`codex`/`deepseek-harness`，tier 期望更新。
- `tests/unit/test_core_workspace_asset_preservation.py` — detection 用 `.qoder`（返回三键）、`.dsh`、`.codex`、`.hermes` 断言；移除 `.github`/`.claude` 旧期望。

### 6.3 旧 dogfooding 副本/别名/映射直接消费者
- `tests/contract/test_analyze_report_persistence.py` — `ANALYZE_FACES` 改 `.qoder/commands/speckit.analyze.md`（移除旧三）；`EXPECTED_EAS_MEMBERS` 等本特性自身 EAS 断言保留（属于 126 plan）。
- `tests/contract/test_anchor_command_surface.py` — `COPIES` 改 `.qoder/commands/speckit.anchor.md`。
- `tests/contract/test_agents_run_command_contract.py` — `COPIES` 改 `.qoder/commands/speckit.agents.md`。
- `tests/contract/test_decision_batch_contract.py` — `PER_TOOL_COPIES` 改 `.qoder/commands/speckit.decide.md`。
- `tests/contract/test_feedback_command_template.py` — `TOOL_COPIES` 改 `.qoder/commands/speckit.feedback.md`。
- `tests/contract/test_feedback_two_path_routing.py` — `COPIES` 改 `.qoder/commands/speckit.feedback.md`。
- `tests/contract/test_glossary_mechanism.py` — 副本列表改 `.qoder/commands/speckit.<cmd>.md`。
- `tests/contract/test_goal_migration.py` — `LIVE_SURFACES` 改 `.qoder/commands/speckit.team.md`（保留不存在 residual 断言）；`GUARD_FILES` 等不变。
- `tests/contract/test_goal_targets_engine.py` — `GOAL_PER_TOOL_COPIES` 改 `.qoder/commands/speckit.goal.md`。
- `tests/contract/test_path_time_positioning_engine.py` — `NO_NEW_COMMAND` 目录列表改 `.qoder/commands`（保留无新增断言）。
- `tests/contract/test_path_time_positioning_wiring.py` — `PER_TOOL_COPIES` 改 `.qoder/commands/speckit.{stem}.md`；host dirs 循环改 `.qoder/agents`（保留不受编辑断言）。
- `tests/contract/test_pin_audit_wiring.py` — `PER_TOOL_COPIES` 改 `.qoder/commands/speckit.{plan,implement}.md`。
- `tests/contract/test_session_command_surface.py` — copies 列表改 `.qoder/commands/speckit.session.md`。
- `tests/contract/test_stateful_skill_surfaces.py` — `COPY_DIRS` 改 `.qoder/commands/speckit.skills.md`。
- `tests/contract/test_summary_trigger.py` — `PER_TOOL_COPIES` 改 `.qoder/commands/speckit.team.md`。
- `tests/contract/test_team_command_routing.py` — `_COPY_CANDIDATES` 改 `.qoder/commands/speckit.team.md`。
- `tests/contract/test_team_view_command.py` — `COPY_PATHS` 改 `.qoder/commands/speckit.team.md`。
- `tests/contract/test_run_checks.py` — `PER_TOOL_COPIES` 改 `.qoder/commands/speckit.team.md`。
- `tests/contract/test_derive_command_surface.py` — `PER_TOOL_COPIES` 改 `.qoder/commands/speckit.derive.md`；保留 copy 存在/生成断言。
- `tests/contract/test_humanize_command_surface.py` — `COPIES` 改 `.qoder/commands/speckit.humanize.md`；`wc05` 等基于 COPIES 的断言保留。
- `tests/contract/test_expression_gate_wiring.py` — `COPY_LAYOUTS` 改 `.qoder/commands`（移除旧三布局）；保留 A7 断言。
- `tests/contract/test_sanitize_template.py` / `test_sanitize_renumber_lane.py` / `test_sanitize_retention_lane.py` — `COPIES` 改 `.qoder/commands/speckit.sanitize.md`；保留 content/lane 断言。
- `tests/contract/test_teaching_surfaces.py` — `AGENTS_COMMAND_COPIES` 改 `.qoder/commands/speckit.agents.md`；skill copies 不变。
- `tests/contract/test_client_improve_loop.py` — `TOOL_COPIES` 改 `.qoder/commands/speckit.improve.md`。
- `tests/contract/test_migrate_distribution_assembly.py` — `COPIES` 改 `.qoder/commands/speckit.migrate.md`；qoder copy description 断言改当前唯一副本。
- `tests/contract/test_migrate_engine_contract.py` — `guard_second_link_roster` 注入样本改用受支持别名（如 `AGENTS.md`,`QODER.md`）以保持 mutation 可触发；既有 097/105 断言保留。
- `tests/integration/test_path_time_positioning_init.py` — `ASSISTANT_COMMANDS` 改受支持 key/DSH 目录包（或仅 qodercli/qoder 共享）；保留 fresh init/projection 断言。
- `tests/unit/test_docs_obligation_reuse.py` — copies 列表改 `.qoder/commands/speckit.docs.md`。
- `tests/unit/test_migrate_planner.py` — `detect_migrate_tool_surfaces` 断言改当前 dir→keys（`.qoder/commands`→三 Qoder keys）；compat 样本 `CLAUDE.md`→受支持别名（`AGENTS.md`/`QODER.md`）；保留排序/plan/reference tree 等断言。
- `tests/unit/test_sanitize_checks_migration.py` — C-10 测试改 `.codex`/`.hermes`/`.qoder`/`deepseek-harness` 支持面与受支持 compat 期望；保留 migration 行为断言。
- `tests/unit/test_sanitize_checks_index.py` — `CLAUDE.md` compat 测试改 `AGENTS.md`/`QODER.md`；保留缺失/断链/形态漂移三态断言。
- `tests/integration/test_sanitize_us2.py` — broken-symlink fixture 改受支持 tool surfaces（`.qoder`/`.codex`/`.hermes`），保留四类别断言。
- `tests/conftest.py` — 移除 `claude_minimal_resource_path`/`claude_support_surface_files`（若无引用）；`qoder_minimal_resource_path` 更新/保留；新增 DSH/Qoder 夹具辅助按需；`qoder_support_surface_files` 若保留路径更新为当前有效文件。

### 6.4 新增守卫（4 create）
- `tests/contract/test_agent_support_set_contract.py` — 六键闭集/顺序/profile/派生表/文件夹例外/检测；init & render-agents 拒绝/消息/exit/零写/`--ignore-agent-tools`/默认 `codex`/help/check；别名生成器闭集；sanitize/research 清单；docs 六行矩阵投影/差异表/来源表/删页/glossary 冲突；历史只读与结构不变量。
- `tests/contract/test_legacy_asset_cleanup_contract.py` — 四类 legacy 移除/候选保留项按闭集 reason 上报/排序/不依赖 key/幂等；非候选用户文件/目录零触碰且不入报告；Qoder 共享产物在新增 legacy 清理下保留；manifest 清理/陈旧条目；init 输出与 migrate dry-run/apply archive-first/notes 同源；既有 obsolete 行为回归。
- `tests/contract/test_deepseek_harness_contract.py` — config/profile/init 跳过检查；`SKILL.md` 三字段/description 来源回退/非法 stem/正文 marker+固定输入说明/`$ARGUMENTS` 原样/`{ARGS}` 空串/`__AGENT__`/rewrite_paths/重复幂等；无伪造目录/ignore/symlink；arg_format None；annotated render 拒绝；coverage 100%；docs 来源/假设/原型排除。
- `tests/contract/test_qoder_family_render_contract.py` — 三键 profile/URL/requires_cli/tier/annotated-render；共享 `.qoder/commands`；共享 `.qoder/agents` 共同字段/无 maxTurns·color/unmapped 排序去重与 distinct 报告/共享 manifest 单条/双键字节一致/交替幂等/`--ai qoder` 拒绝；folder 例外/检测三键/迁移文档/差异表。

### 6.5 删除的纯移除行为测试（5 delete）
- `tests/unit/test_claude_command_generation.py` — 仅测试 claude 命令生成；删除（保留行为由 `test_ai_tools_init_all_assistants.py` 等覆盖）。
- `tests/unit/test_claude_ignore_policy.py` — 仅测试 claudeignore 生成/模板；删除（`codexignore-template` 保留行为由 `test_tools_domain.py` 等覆盖）。
- `tests/unit/test_copilot_layout.py` — 仅测试 copilot `.github/prompts`/skills 布局；删除。
- `tests/integration/test_claude_refresh.py` — 仅测试 claude 刷新/技能链接；删除（保留刷新隔离由改写后的 `test_ai_tools_refresh_isolation.py`/`test_qoder_bootstrap.py` 覆盖）。
- `tests/integration/test_claude_validation.py` — 合并自 claude/qoder 的 `specify check` CLI surface 测试；按 requirements 变更记录列为移除类，删除该文件；其保留的 qoder CLI surface 行为由新守卫 `tests/contract/test_qoder_family_render_contract.py` / `test_agent_support_set_contract.py`（`specify check` 六键/CLI 名称断言）承载。

### 6.6 不修改的 coincidental / 非支持适配器测试（记录理由）
- `tests/contract/test_agent_env_config_contract.py`、`test_agent_env_apply.py`、`test_agent_env_targeting.py` — `manage-agents` 宿主 CLI 配置技能（非支持集适配器，FR-006/A-18）。
- `tests/contract/test_execution_config_engine.py`、`test_export_skill_rework.py`、`test_sanitize_checks_migration.py` 之外 host/history/evidence/execution-config 路径 — 非支持集适配器，行为不变。
- `tests/contract/test_client_guard_sweep.py`、`test_agents_run_scope_contract.py`、`test_no_organize_agents_refs.py` — 历史冻结 diff/文档注释，不读取当前被删路径（不产生失败）。
- `tests/contract/test_resource_id_*`、`tests/unit/test_resource_id_helpers.py`、`tests/unit/test_skills_utils_layout.py`、`tests/integration/test_skill_install_layout_integration.py`、`tests/integration/test_skills_resource_ids.py`、`tests/integration/test_resource_id_resolution.py` — 临时 fixture 使用任意 `.github/skills` 路径，不依赖仓库 dogfooding。
- `tests/js/agent-*.test.mjs`、`tests/js/session-analysis*.test.mjs` — better-harness 通用分析器适配（非支持集声明）；`qoder-ide` 命中为 temp dir 前缀。
- `tests/contract/test_neutral_metadata_schema.py`、`test_roster_reporter_seat.py` — neutral 元数据词表测试，display-color 仍是合法 neutral key（映射为 None 属 Qoder 渲染层，不影响词表）。
- `tests/contract/test_user_facing_comprehension_pointers.py`、`test_user_facing_comprehension_doc.py` — 仅豁免目录/提示消息中的旧目录名；regen check 仍通过。
- `tests/contract/test_migration_distribution.py`、`test_anchor_command_surface.py` 等 docstring/注释中的 “four per-tool copies” 文案若无断言可保留（实现可顺带校正注释，不计入必改）。`tests/contract/test_migrate_template.py` 的 `.qoder/commands` 指针仍成立。

### 6.7 closure-repair 追加（5 modify，2026-12-24）
- `tests/contract/test_mieb_owner.py` — BASELINE_PINS 重钉 `shared/definitions/prompt-adherence-definitions.md`（`3e74fa66…`；138 更新支持指令别名，re-measured；守卫结构与其他条目不动）。
- `tests/contract/test_pin_audit_owner.py` — PROMPT_ADHERENCE_BASELINE 重钉同文件同 hash（`3e74fa66…`；date-and-reason 注释）。
- `tests/contract/test_skill_delegation_owner_contract.py` — READ_ONLY_OWNER_HASHES 重钉 `shared/definitions/agent-definitions.md`（`efa8c9e3…`；138 更新 render-mode/支持 CLI 示例；token/owner 断言不动）。
- `tests/contract/test_structure_review_owner.py` — `AMBIENT_BASELINE_SHA` 推进到 closure-repair 提交（138 更新 ambient instructions surfaces；H2 45/44 与 budget 45056 不变）。
- `tests/contract/test_self_explanatory_distribution.py` — C-26 `specify init --ai` 输入由已移除键 `claude` 改为受支持键 `qodercli`（保留三文档分发测试意图）。

## 7. Overlap Adjudication（`overlap-check.py` 结果与逐条裁决）

**实测**（`python3 skills/external/sdd-loop-driver/scripts/overlap-check.py --spec-dir .specify/specs/138-agent-support-rebalance --repo . --json-out .specify/specs/138-agent-support-rebalance/test-evidence/overlap-plan.json`，2026-12-24）：`decision=overlap`、`checked_specs=120`、`current_paths=19`、`overlaps=132`（`same-path=93` / `nested-path=39`，涉及 58 个既有 spec，最高频 `089` 13、`105` 8、`027`/`033`/`067`/`093` 各 6、`088` 5、`006`/`056`/`113` 各 4 等；完整逐条见 `test-evidence/overlap-plan.json`）。
- 共享交付路径（`current_paths` 19；其中 `scripts/bash/run-tests.sh` 仅为文档引用的复用唯一入口，不在 EAS 修改面）：`src/specify_cli/__init__.py`、`templates/{instructions-template,plan-template,skills-template,tools}.md`、`shared/workflow/{agent-configuration,symlink-model}.md`、`shared/definitions/{agent-definitions,dogfooding-definitions,prompt-adherence-definitions,tool-definitions}.md`、`scripts/bash/{generate-instructions,research-project,run-tests}.sh`、`scripts/python/{regen-command-copies,sanitize-utils,seal-utils,surface-interface-check}.py`、`docs/concepts/overview.md`；命中的 132 条均为历史 spec/plan 对同一共享路径的文档提及或既有多 spec 演进共享根（非同时修改历史档案）；逐类裁决如下（无静默）：

| 重叠对象 | 证据 | 裁决 | 理由/边界 |
|---|---|---|---|
| Feature 022（AI Tools Support） | 022 规格/详情（只读）；本特性改 `src/specify_cli/__init__.py` 支持集表/分支、新增守卫与文档 | **intentional evolution / read-only predecessor** | 022 提供支持集机制且已完成（Implemented）；138 独立演进支持集，不回改 022 spec/feature/status；新旧行为差异由 138 契约与守卫接管。 |
| Feature 136（SDD Loop Efficiency） | 136 驱动/测试效率规则（只读）；138 只改支持集/文档/测试 pin，不改 136 制品 | **no conflict / compliance reference** | 138 遵守 136 批读/定向测试/两槽位纪律；不继承/不改写 136 状态。 |
| Feature 137（File Space-Time Coordinate） | 137 规格树/证据只读；本特性不改 137 资产；但 `tests/contract/test_path_time_positioning_engine.py`/`_wiring.py`/`tests/integration/test_path_time_positioning_init.py` 是 137 守卫且引用旧 dogfooding 副本（F-3/F-2/F-4），138 需更新其副本路径期望 | **dependent test surface update (read-only spec, guard pin sync)** | 137 规格/状态/实现产物只读；138 因删除旧工具副本必须同步 137 守卫中的硬编码路径/目录列表（保留 137 协议断言不变），在 § 6.3 逐项列明；不修改 137 spec/feature/verification。 |
| 006-add-qoder-support / 009-claude-code-support / 018 / 023 / 040 等支持集历史 spec | `overlap-check` same-path/nested-path 命中（`src/specify_cli/__init__.py`、`templates/instructions-template.md`、`scripts/bash/generate-instructions.sh` 等 132 条 / 58 specs） | **historical dated reference / no action（共享根由当前 owner 演进）** | 历史 specs/plan 为 dated 记录只读，不因路径交集修改；支持集唯一 owner 仍是当前 `AGENT_CONFIG`/派生表；138 只在其 own spec 子树新增制品，不回改历史规格。 |
| 089/105/027/033/067/093 等共享基础设施 spec | `overlap-check` 命中 `scripts/*`、`shared/definitions/*`、`templates/plan-template.md` 等共享路径（具体 132 条见 overlap-plan.json） | **shared infrastructure path / no conflict** | 138 仅在这些既有 owner/脚本上做支持集再平衡所需的最小修改；不改变其既有契约/维度/语义，不新增第二机制；实现时按各 owner 既有守卫与镜像流程核对。 |
| `.specify/features.md`、`.specify/features/<other>.md`（边界说明，不在 overlap-plan.json 命中内） | overlap-plan.json 无 `.specify/` 路径命中；生命周期登记仍属 single-owner consequence | **lifecycle registry single-owner consequence（boundary note）** | 仅新增/更新 138 行/详情（Draft→Planned）与 Total 计数；其他行状态/内容不动（C-42/C-43）。 |
| 非支持集适配器路径（manage-agents、archive-session、better-harness、execution-config/history/evidence） | 旧产品名保留（FR-006/A-18） | **out of support set / retained** | 不作为 138 支持声明证据；138 不改其行为；后续若需清理另开 SDD。 |
| `.specify/specs/138-agent-support-rebalance/` 内 requirements/clarify 证据 | 138 own subtree | **same-feature evolution** | requirements/clarify 为前置阶段产物；spec 子树证据类纳入 SC-011 允许集；本 plan 不改 requirements 实质内容。 |

## 8. Scope Closure（FR-020 / SC-011 五要件）

1. **基线参照物**：feature base `9c5b6398f784ecbb6fd8066d29ea4b632d539d79`。
2. **比较单元**：仓库根相对路径变更集 = `git diff --name-only 9c5b6398…` ∪ `git ls-files --others --exclude-standard`（逐路径归类）。
3. **允许差异集来源**（机械导出）：plan Expected Artifact Set 固定快照 `test-evidence/eas-snapshot-<sha>.txt`（含 `member_count` 与 `list_sha256`）∪ 规格子树证据类（`.specify/specs/138-agent-support-rebalance/` 下 `requirements.md`、`checklists/`、`test-evidence/`（含 `closure-*`）、`notes/`、`checkpoints/`、`journal/`、`analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}`、`verification.md`、`coverage-baseline.txt`、`baseline-failed.txt`、`final-failed*.txt`、`review.md`、`code-review.md`、`code-review-*.md`（轮转归档的代码段评审记录，如 `code-review-20261224T085145Z.md`；review round 2 已裁决为评审产物类））∪ 生命周期目标类（`.specify/features.md` 138 行与总数、`.specify/features/138-agent-support-rebalance.md`）∪ 阶段 wrap-up 记录类（`.specify/session/`、`.specify/feedback/`、`.specify/exec-quant/records/`、`.specify/retention/closeout/` 下本线新建）∪ plan EAS 声明的既有文件更新/删除/新增类（源码、模板、shared、scripts、skills、docs、README、tests、仓库 dogfooding 删除/重渲染、`.specify/` 镜像与 `.specify/instructions.md`、`.qoder/` 重渲染产物、`.specify/agents/.render-manifest.json` 等，精确逐文件列于 EAS 快照）。允许集之外变更路径数 MUST 为 0。
4. **结构不变量**：六键闭集单一 owner；无第二支持表/注册表；无伪造 `.dsh/commands`/`.dshignore`；共享 `.qoder/agents` 不含 `maxTurns`/`color`；镜像未手改且 `sync-mirrors --check` rc0；历史 dated 档案/既有 feature 行未改；主仓/他线/状态脊未触碰；无 push；未运行 `--full`。
5. **推翻/失败条件与复算**：窗口提取失败、payload 长度/哈希/逐字节比对失败（310 chars / 440 bytes / e7a4…）、出现允许集外路径、结构化扫描命中禁止项（旧键出现在官方表、`maxTurns`/`color` 在共享 `.qoder/agents`、`.dsh/commands`/`.dshignore` 存在、镜像手改、历史改动）。复算命令见 `quickstart.md` S-8/S-9：`validate-requirements.py`、`validate-decision-tensions.py`、`clause_extract.py`、`pre-analyze-check --stage plan`、`sync-mirrors.py --check`、`regen-command-copies.py --check`（S-8）、`git diff --name-only 9c5b6398…` + EAS snapshot `awk`/`sha256sum` + `Input` payload 310/440/e7a4… 复算 + 允许集逐路径归类（S-9 route (a)）、结构不变量扫描与 `test_registry_completeness.py::test_c3_features_header_count_matches_rows`（S-9 route (b)，实现阶段）。逐路径归类 MUST 按固定顺序执行：① EAS 快照成员（`awk` 导出集合）→ ② 规格子树证据类（上列枚举路径，含 `analyze-reports/round-<NN>/{report.md,findings.jsonl,digest.json,round.json}`、`test-evidence/closure-*`、`final-failed*.txt`、`review.md`、`code-review.md`）→ ③ 生命周期目标类 → ④ 阶段 wrap-up 记录类（前缀 `.specify/session/`、`.specify/feedback/`、`.specify/exec-quant/records/`、`.specify/retention/closeout/` 且本线新建）→ ⑤ plan EAS 声明的既有文件更新/删除/新增类 → 否则记 outside；outside 数 MUST 为 0。

## 9. 生命周期载体与证据

- `.specify/features.md` 138 行：`Status: Planned`、Last Updated 2026-12-24（plan 要点），`**Total Features**: 132` 不变，其他行不动。
- `.specify/features/138-agent-support-rebalance.md`：`**Status**: Planned`，Latest Review/Status Tracking 追加 plan 记录（设计 bundle 产物/门读数/审计/证据）。
- 本阶段证据：`test-evidence/plan-gates.txt`、`plan-measurements.txt`、`plan-audit.md`、`plan.jsonl`、`fact-impact-sweep.txt`、`eas-snapshot-<sha>.txt`、`overlap-plan.json`、`plan-gitignore-gate.txt`、`glossary-conflict.txt`（implement 阶段亦可补）、`mutation-*.txt`（implement 阶段）。
- Wrap-up：unit-id `skill:create-plan`、run_id `r20261224T025726Z-138a`；Run Determination / Exec Quant / Feedback Record / Threshold Notice（非阻塞不外发）/ Token Reflection（不虚构）/ Docs Sync Eval / Close-out（`.specify/retention/closeout/` receipt + gitignore-gate classify）；提交按显式路径，不 `git add -A`/`.`，不 push/不切分支/不建删 worktree。
