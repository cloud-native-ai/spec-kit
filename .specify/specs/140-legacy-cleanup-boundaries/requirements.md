# Requirements Specification: Legacy Cleanup Boundaries（遗留清理边界补齐）

**Requirement Branch**: `140-legacy-cleanup-boundaries`
**Created**: 2026-12-25
**Status**: Draft
<!-- `**Status**` 是初始/作者标注（authoring annotation；历史遗留值如 `Draft`/`Planned` 原样保留），
     不是生命周期状态，也不参与任何生命周期转换。Feature 生命周期状态的唯一权威是
     `.specify/features.md` 注册表的 `Status` 列（状态机 owner：`shared/workflow/feature-integration.md`
     § Status State Machine）；本文件不随阶段更新该字段。 -->
**Flow Class**: execution
**Flow Type**: -
**Readers**: spec-kit 维护者、框架代理与贡献者（需要补齐已移除产品遗留物清理边界、核定闭集取值域与处置行为的实现/评审者）、以及核对 Feature 140 的遗留清理边界、目录 prune 范围与阶段证据的下游项目读者；读者基准沿用 `.specify/shared/guidelines/user-facing-comprehension.md` 的全局基准读者
**Reading scenario**: 当需要判定「未登记/旧式分发的 removed-product agent 残留哪些属于框架可证明归属、旧版 claudeignore 与 copilotignore/普通文件别名如何门控、清理后空目录如何安全 prune 到 removed 产品根、138 FR-005 哪部分被取代、哪些用户内容必须零触碰」时打开本规格，据 FR-001…FR-024 与 SC-001…SC-010 决定 clarify / plan / implement 是否放行
**Input**: User description: "补齐清理边界：未登记旧 agent、清理后空目录、旧版 claudeignore、copilotignore/普通文件别名；未登记旧 agent 仅框架可证明归属；空目录清到 removed 产品根。"

## Related Feature *(mandatory)*

**Feature ID**: 140
**Feature Name**: Legacy Cleanup Boundaries（遗留清理边界补齐）

**Binding basis（requirements 阶段按派发 brief 固定身份 140 / slug `legacy-cleanup-boundaries` 登记；宪法 VII feature reuse-first 裁决）**：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md`（2026-12-25 实测 133 数据行、`**Total Features**: 133`、最大 ID 139，140 尚未占用）与 `.specify/features/*.md`；Feature ID 与 spec 编号是不同命名空间，绑定裁决只认 Feature 行名与职责，不按 spec 编号推断。

| 候选 Feature | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `138` Agent Support Rebalance（代理支持集再平衡） | Ready for Review | 移除 claude/copilot/opencode 三键、四类 legacy 候选枚举清理、init/migrate 同源决策与 archive-first、FR-005 的 legacy 清理边界 | 本特性的**直接前序**：140 扩展其 legacy 候选闭合集合与闭集 reason、新增空目录 prune，并显式取代其 FR-005 中「四类 legacy 候选仅 unlink 不删目录」的限制 | 不绑回、不改状态（保持 Ready for Review）；只在 140 文档中按指针引用 138 为前序 |
| `114` Driver Stability Hardening（驱动流程稳定性加固） | Ready for Review | 驱动流程稳定性义务 | 与遗留清理边界无关 | 不绑定 |
| （无既有 Feature 拥有本职责） | — | — | 四类清理边界缺口（未登记/旧式分发 agent 残留、清理后空目录 prune、旧版 claudeignore 摘要、copilotignore/普通文件别名）及相应闭集扩展不由任何既有 Feature 拥有；绑到 138 会超载一个 Ready for Review 的特性并模糊显式取代关系 | 新建独立 Feature 140 |

**绑定裁定与登记**：按 brief 固定身份新建独立 Feature 140（`.specify/features.md` 140 行 `Status: Draft` + `.specify/features/140-legacy-cleanup-boundaries.md`；`Total Features` 与数据行同趟编辑）；不修改 138/114 等既有行状态。clarify 阶段如按 reuse-first 门复扫须保持这一裁决（除非用户显式改判）。

## Overview

用户委托（逐字承载于 `**Input**`）要求「补齐清理边界」，并点名四项范围与两条口径约束：未登记旧 agent、清理后空目录、旧版 claudeignore、copilotignore/普通文件别名；未登记旧 agent 仅框架可证明归属；空目录清到 removed 产品根。

背景：Feature 138 已移除 claude / copilot / opencode 三产品支持，并把四类 legacy 候选（`removed-command` / `removed-compat-symlink` / `removed-ignore-file` / `removed-rendered-agent`）接入 `plan_obsolete_framework_asset_removals` / `_enumerate_legacy_asset_decisions` 与 `specify migrate`（archive-first）。2026-12-25 调研确认主链路已集成，但真实历史工作区仍存在四类清理边界缺口，用户选择全部补齐。本规格把委托收敛为六条可判定主线：

1. **框架可证明归属的未登记/旧式分发 removed-product agent 残留**：三类 removed 产品 agent 目录（`.claude/agents/`、`.github/agents/`、`.opencode/agents/`）中，旧式 symlink 分发残留（目录本身 symlink，或真实目录内无合法 manifest 条目且非非法 manifest 键词法靶向的 symlink，规范化后落在 `<project>/.specify/agents/` 内）与未登记但 slug 命中历史/当前框架 Agent 模板名册的普通渲染文件视为框架自产遗留候选；manifest 哈希不符、自定义 slug、非普通文件等一律保留并点名（FR-004…FR-007、SC-001）。
2. **清理后空目录安全 prune（清到 removed 产品根）**：处置成功后，仅对因候选移除而变空的祖先目录自底向上 `rmdir`，可越过 `.claude` / `.github` / `.opencode` 这层 removed 产品根，不越过项目根；非空、symlink、用户文件、活动工具目录与无关空目录零触碰；显式取代 138 FR-005 的不删目录限制（FR-012、FR-013、FR-017、SC-004、SC-005）。
3. **旧版 `.claudeignore` 摘要补齐**：除 base `9c5b6398f` 模板摘要外，纳入历史初版模板摘要（`29cfe0f4b` 引入、`45d2ffdd9` 之前的版本），两摘要都钉在授权区域并记录来源 commit（FR-008、SC-002）。
4. **`.copilotignore` 与普通文件形态兼容别名**：`.copilotignore` 以历史两版内容摘要门控纳入 `removed-ignore-file`；四条指令别名若为普通文件且字节与 `<project>/.specify/instructions.md` 完全一致则作为框架遗留候选清理/归档，否则保留并点名；三组 skills 别名的非 symlink 形态一律保留（FR-009…FR-011、SC-002、SC-003）。
5. **单一决策源、闭集与处置语义**：新旧候选枚举全部落在同一决策函数，init cleanup 与 migrate planner 同源，migrate 对 detected surfaces 取并集去重；字面量清单只在 `OBSOLETE-ASSET-REGISTRY` 授权区维护；init 删除、migrate dry-run 零写入、apply archive-first、重复执行幂等、保留/冲突项闭集 reason 点名、用户内容零触碰（FR-002、FR-003、FR-014…FR-016、FR-018、SC-005…SC-007）。
6. **阶段边界与生命周期**：requirements 阶段只落规格、生命周期载体与证据；历史 dated 记录只读；回改限制只通过 140 规格声明取代 138 FR-005，不改写 138 文件；文档/测试同步归下游 plan/implement 交付面（FR-019…FR-024、SC-008…SC-010）。

**委托保真台账（Commission Fidelity, 宪法 XXV）**：

- **范围量词/点名项**「未登记旧 agent」→ 不是全部未登记 agent，严格限定为框架可证明归属的两类：旧式 symlink 分发残留与名册 slug 命中的未登记框架模板渲染文件（FR-004…FR-007）。
- **质量约束**「仅框架可证明归属」→ 归属证明有且只有两类判据（symlink 目标落在 `<project>/.specify/agents/` 内；slug 属于历史/当前框架模板名册）；其余一律保留并上报，用户内容零触碰（FR-005…FR-007、FR-011、FR-016、SC-001、SC-003）。
- **点名项**「清理后空目录」+「空目录清到 removed 产品根」→ 仅祖先目录、仅真实目录且已空、自底向上、可越过 `.claude` / `.github` / `.opencode` 产品根、但不越过项目根，且仅因本次候选处置而变空（FR-012、FR-013、SC-004）。
- **点名项**「旧版 claudeignore」→ 历史两版模板摘要集合，非当前单一摘要；来源与 commit 记录（FR-008、SC-002）。
- **点名项**「copilotignore/普通文件别名」→ `.copilotignore` 摘要门控 + 四条指令别名普通文件内容门控；skills 别名非 symlink 形态保留（FR-009…FR-011、SC-002、SC-003）。
- **回译校验**：据本规格执行文本回译委托，五项点名项与两项口径约束均一一落 FR/SC；无丢弃项（dropped = 0）；「清到 removed 产品根」按「空产品根也被移除、项目根永不移除」承载，未弱化。

## 现状锚点（2026-12-25 本仓只读实测；dated record，仅作可行性输入，非运行时保证）

- **Base / branch / worktree**：`git rev-parse HEAD` = `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`；当前分支 `140-legacy-cleanup-boundaries`；requirements 阶段起始工作树 `git status --porcelain` 0 行（见 `test-evidence/dirty-file-baseline.txt`）；主仓 `/storage/project/cloud-native-ai/spec-kit` 为隔离项（只读引用状态脊，不写入）。
- **生命周期注册表**：`.specify/features.md` 恰 133 数据行、`**Total Features**: 133`、最大 ID 139；140 未占用（见 `test-evidence/candidate-binding.txt`）；138/139 均为 Ready for Review，未动。
- **代码锚点（`src/specify_cli/__init__.py`；行号 2026-12-25 实测）**：`OBSOLETE-ASSET-REGISTRY` 授权区 :791–:946，含 `_REMOVED_ASSISTANT_KEYS`（:915）、`_LEGACY_COMMAND_LAYOUTS`（:918）、`_LEGACY_COMPAT_SYMLINKS`（:925，七条精确别名）、`_OBSOLETE_CLAUDEIGNORE_SHA256`（:936，当前仅 1 个摘要）、`_LEGACY_RENDERED_AGENT_DIRS`（:941，三个 removed 产品 agent 目录）；`_LEGACY_ASSET_KINDS`（:2267）当前四值；`_enumerate_legacy_asset_decisions`（:2370）、`plan_obsolete_framework_asset_removals`（:2447）、`plan_obsolete_framework_asset_preservations`（:2514）、`_prune_stale_legacy_render_manifest`（:2526）、`cleanup_obsolete_framework_assets`（:2560，legacy 分支 :2614 仅 `target.unlink()`）、`_migrate_obsolete_decisions`（:4066，跨 detected surfaces 并集去重）、`_migrate_obsolete_items`（:4080）、`_migrate_plan_migration_residue`（:4444，纳入 `("obsolete-skill-dir", "obsolete-skill-file") + _LEGACY_ASSET_KINDS`）、`_migrate_store_prune_empty_dirs`（:4609，仅 store 维度既有行为）、`_migrate_archive_object`（:4938）、`_migrate_execute_item`（:5238）、apply 后 `_prune_stale_legacy_render_manifest`（:5721）。
- **既有行为边界（实测）**：当前 legacy 保留 reason 闭合四值 `digest-mismatch` / `manifest-hash-mismatch` / `symlink-target-mismatch` / `wrong-type`；当前 legacy 候选清理仅 unlink 文件/符号链接，不删除任何目录；migrate dry-run 不写盘；migrate apply 走 archive-first（`_migrate_archive_object` 移入 `.specify/archive/migrate/<run-id>/` 并记录 recover 目标）；当前 manifest 登记且哈希相符的 `removed-rendered-agent`、精确路径的 `removed-command`、七条精确目标的 `removed-compat-symlink`、现行摘要门控的 `removed-ignore-file` 均按 138 契约工作。
- **历史核验读数（可复核；完整输出见 `test-evidence/history-verification.txt`）**：
  - 名册：`.specify/agents/templates/*.agent.md` 全历史并集恰 **28** 个 slug（`knowledge-manager`、`module-designer`、`qa-engineer`、`reporter`、`requirements-analyst`、`sdd-analysis-worker`、`sdd-checklist-worker`、`sdd-clarify-analyzer`、`sdd-debt-fixer`、`sdd-debt-governor`、`sdd-executor`、`sdd-implement-coordinator`、`sdd-implement-executor`、`sdd-observer`、`sdd-plan-coordinator`、`sdd-plan-executor`、`sdd-requirement-analyzer`、`sdd-review-coordinator`、`sdd-review-executor`、`sdd-stage-integrator`、`sdd-stage-verifier`、`sdd-task-coordinator`、`sdd-task-executor`、`skill-verifier`、`structure-adjuster`、`system-designer`、`test-engineer`、`ux-analyst`），与 brief 列表逐项相等。
  - 渲染命名：`9c5b6398f`（138 前最后树）下 `.claude/agents/` 25 文件为 `<slug>.md`、`.github/agents/` 25 文件为 `<slug>.agent.md`、`.opencode/agents/` 25 文件为 `<slug>.md`；该树 `.specify/agents/.render-manifest.json` 28 条全部属 `.qoder/agents/`、三个 removed 产品 agent 目录条目数 0。
  - manifest 历史：`0d7519521`（2026-11-26）一次旧版 qoder 渲染删除 75 条其它工具 manifest 条目（条目数 100 → 25：`.claude/agents`、`.github/agents`、`.opencode/agents` 各移除 25 条，`.qoder/agents` 保留 25 条；`--numstat` 5/305 为增删行数而非条目数，75 条条目各占 4 行；复测见 `test-evidence/analyze-repair-r1-count-recheck.txt`）。
  - 摘要：`.claudeignore` 历史两版摘要 `a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8`（base `9c5b6398f` 模板，822 字节）与 `b3f7e23d845c38f47a4fc92b62ce5393a7f86e72b85048e624c096ac608cdb55`（`29cfe0f4b` 2026-05-14 引入、`45d2ffdd9` 2026-11-25 之前的版本，562 字节）；`.copilotignore` 历史两版摘要 `c6e084bf6a2e5959e86ccfd53adee5ad0376e2480743f5130ea3163247295590`（`a3052a81d` 2025-10-30，472 字节）与 `d8649c3f2027ba42c66152d1a8b673db018c1e79971be72952274cf518ff8c04`（`67d96a5c7` 2026-01-29，9c5b 内容，479 字节）；全历史 blob 枚举确认两类各恰 2 个不同摘要。
  - 旧式 symlink 分发：`5b3773f89^`（Feature 040 之前）含 `ensure_per_file_agent_links`（逐文件 `templates/`/`instances/` symlink）及 whole-directory symlink 迁移分支，证明旧式残留指向 `.specify/agents/` 层。
  - 既有裁决：`.specify/specs/138-agent-support-rebalance/requirements.md` FR-005 规定四类 legacy 候选清理「仅 unlink 文件/符号链接（不删除目录…）」；本规格在 § 清理边界模型 → § 138 FR-005 取代边界 显式取代该目录限制（历史文件只读不回改）。
- **本阶段门禁与产物（2026-12-25）**：`validate-requirements.py`、`flow-class-check.py --action lookup`、`pre-analyze-check.py --stage requirements`、`decomposition-check.py --mode plan`、`overlap-check.py` 输出均落 `test-evidence/`；E3 `not-run-docs-only`（`test-evidence/requirements.jsonl`）；`PLAN-EDIT: none`。

## 既有约束（按指针引用）

- 宪法 `.specify/constitution.md`：Specification-Driven Development、Feature-Centric、Test-First & Contract-Driven、One Source of Truth（XIV）、Closed-Set Claims 纪律、Commission Fidelity（XXV）、Fast Fail（XVI）、Root-Cause Problem Solving、Framework Scope Discipline（IX）、Efficient Test Execution（XX）、Gitignore Discipline（XXVI）、Grounded Naming（XVIII）、Self-Explanatory Structure（XIX）、Re-Anchoring（XXII）。
- 类别与验收：`.specify/shared/definitions/flow-class-definitions.md`、`.specify/shared/workflow/acceptance-hardening.md`（§ Feature Status、§ Closure Verdict）、`.specify/shared/declarations/facts/success-criterion-path-values.yaml`。
- 写作与判定纪律：`.specify/shared/guidelines/requirements-guidelines.md`、`one-source-of-truth.md`、`bilingual-expression.md`、`closed-set-claims.md`、`token-efficiency.md`、`fast-fail.md`、`gitignore-discipline.md`、`test-execution-efficiency.md`、`user-facing-comprehension.md`、`directory-governance.md`。
- 生命周期与收口：`.specify/shared/workflow/feature-integration.md`（§ Feature Binding Rules、§ Status State Machine）、`.specify/shared/workflow/glossary.md`（项目词汇表 `.specify/glossary.md`）、`.specify/shared/workflow/artifact-commit-step.md`、`feedback-step.md`、`docs-step.md`、`symlink-model.md`。
- 测试与并发：`.specify/scripts/bash/run-tests.sh`（唯一测试入口）、`test-execution-efficiency.md`；本阶段为单单元文档型执行（`requested=24` / `effective=1` / `effective_reason=single-unit`，按既有并发声明指针 `effective-concurrency.yaml` 与 `serial-reason.yaml`）。
- 前序特性（只读）：`.specify/specs/138-agent-support-rebalance/requirements.md`（FR-005 既有裁决与四类 legacy 契约）、`.specify/features/138-agent-support-rebalance.md`、`.specify/features/139-efficiency-retrospective.md`（同为 SDD 线固定身份 requirements 落账先例）。

## 清理边界模型（闭集取值域与判定优先级；本规格是这些契约值的唯一声明 owner，运行期字面量 owner 为 `OBSOLETE-ASSET-REGISTRY`）

本节是本特性候选 kind、保留 reason、框架 Agent 模板 slug 名册、渲染命名模式、ignore/别名摘要集合、判定优先级与空目录 prune 规则的可判定契约。下游 plan/tasks/implement 与测试 MUST 以路径引用本节；运行期清单字面量 MUST 只落在 `src/specify_cli/__init__.py` 的 `OBSOLETE-ASSET-REGISTRY` 授权区，测试以字面量钉住以检测漂移（宪法 XIV 三类合法重复之二：测试钉住 / 日期化记录）。

### 候选类型（kind）封闭集

| kind | 含义 | 识别依据（门控） | 状态 |
|------|------|------------------|------|
| `removed-command` | 已移除产品的生成命令文件 | 既有规则不变：三目录精确路径 + `<stem>` ∈ canonical stems ∪ `_OBSOLETE_COMMANDS` + 普通文件非 symlink | 既有，语义不变 |
| `removed-compat-symlink` | 已移除产品的七条兼容别名 symlink | 既有规则不变：恰七条路径、symlink 且规范化目标等于期望 canonical（`.specify/instructions.md` 或 `.specify/skills`） | 既有，语义不变 |
| `removed-ignore-file` | 已移除产品的退役框架自产 ignore 文件 | 普通文件且 SHA-256 ∈ 退役摘要集合：`.claudeignore` 历史两版摘要（FR-008）与 `.copilotignore` 历史两版摘要（FR-009） | 既有 kind，摘要集合扩展 |
| `removed-rendered-agent` | render manifest 登记的已移除产品渲染 agent | 既有规则不变：manifest 注册路径 + 普通文件 + SHA-256 与 manifest 记录相符 | 既有，语义不变 |
| `removed-legacy-agent-symlink` | Feature 040 之前旧式 symlink 分发残留 | 三类 removed 产品 agent 目录本身为 symlink，或真实目录内无合法 manifest 条目且非非法 manifest 键词法靶向的直接子项为 symlink，且规范化目标落在 `<project>/.specify/agents/` 内（含悬空链接）；manifest 命中项为 symlink 时归 `wrong-type` 而不归本 kind（FR-005、FR-007） | 新增 |
| `removed-unregistered-agent-render` | 未登记的框架 Agent 模板渲染文件 | 真实（非 symlink）removed 产品 agent 目录内的普通文件：无合法 manifest 条目且非非法 manifest 键词法靶向、文件名符合该目录模式、提取 slug ∈ 框架模板名册（FR-004、FR-006） | 新增 |
| `removed-compat-alias-file` | 普通文件形态的指令兼容别名 | 四条指令别名之一为普通文件（非 symlink、非目录），且字节与 `<project>/.specify/instructions.md` 完全一致 | 新增 |

**不在本扩展内**：既有 obsolete kinds（`obsolete-skill-dir`、`obsolete-skill-file`、`obsolete-template`、`obsolete-command`、`obsolete-command-template` 等）的清理范围与语义保持不变（含 `obsolete-skill-dir` 目录删除、`obsolete-skill-file` 既有有界目录 prune 与 store 维度 `_migrate_store_prune_empty_dirs`）；本规格只扩展 removed-product legacy 候选集合与 legacy 处置后的空目录 prune。

### 保留原因（reason）封闭集

| reason | 适用情形（确定性；removed 产品 agent 目录直接子项仅合法 manifest 条目命中项适用本表 `manifest-hash-mismatch`/`wrong-type` 行；无合法 manifest 条目且被非法 manifest 键词法靶向的直接子项不进入保留谓词、不产生保留项记录，非法键走 `rejected:`/refuse 通道） |
|--------|--------------------|
| `digest-mismatch` | 普通文件内容未命中所属路径族的退役摘要集合（`.claudeignore` / `.copilotignore`，两族不交叉匹配）；指令别名普通文件字节与 `<project>/.specify/instructions.md` 不一致，或参考文件缺失/为 symlink/为目录/不可读，或别名文件读取失败（FR-010） |
| `manifest-hash-mismatch` | 合法 manifest 条目命中渲染 agent 路径，但文件实际 SHA-256 与记录不符或记录缺失 SHA-256（即使 slug 在名册内也必须保留） |
| `symlink-target-mismatch` | symlink 目标规范化后不在 `<project>/.specify/agents/` 内（agent 目录/子项），或七条兼容别名 symlink 目标不等于期望 canonical，或链接文本不可判定 |
| `wrong-type` | 形态不符：普通文件门控路径（`.claudeignore`、`.copilotignore`、`removed-command` 路径等）为 symlink/目录/其它非普通文件；symlink-only 路径（三组 skills 别名 `.github/skills`、`.claude/skills`、`.opencode/skills`）的非 symlink 存在形态（普通文件/真实目录/其它，保留并上报）；四条指令别名普通文件形态为目录/其它非普通非 symlink（其普通文件形态按 FR-010 字节门控判 `removed-compat-alias-file` 或 `digest-mismatch`，不归本 reason）；removed 产品 agent 目录内非普通且非 symlink 的直接子项（目录等，不下降）；manifest 命中项为 symlink 或非普通文件 |
| `unregistered-agent-slug` | 真实 removed 产品 agent 目录内无合法 manifest 条目且非非法 manifest 键词法靶向、非 symlink 的普通文件，其名称不符合该目录模式（大小写敏感、仅剥离规定后缀一次）或提取 slug 不属于框架模板名册（大小写敏感精确成员；自定义/instance 渲染文件一律保留上报） |

**记录形态与排序**：可处置候选记 `{path, kind}`，保留/冲突项记 `{path, reason}`；路径为工作区相对路径（POSIX 分隔）；`kind` 与 `reason` MUST 取各自封闭集成员；候选按 `(path, kind)` 升序排序，保留项按 `(path, reason)` 升序排序；同一路径在保留集合中至多一条、在候选集合中至多一条（优先级规则保证互斥）。保留原因表 `wrong-type` / `manifest-hash-mismatch` 的 removed 产品 agent 目录直接子项适用情形均以合法 manifest 条目命中为准（`manifest-hash-mismatch` 仅适用于合法 manifest 条目命中项）；无合法 manifest 条目且被非法 manifest 键词法靶向的直接子项 MUST NOT 进入任何保留谓词（含 `wrong-type`）、MUST NOT 产生保留项记录。候选枚举路径之外的用户文件/目录 MUST NOT 进入候选也 MUST NOT 被删除（按 § 空目录安全 prune 规则被移除的祖先空目录例外 carve-out 除外），且不产生上报（无候选路径谓词命中即非候选）。**祖先路径安全谓词（全局，先于一切候选/保留判定、参考文件读取与 prune 评估）**：任一工作区相对路径 P 的祖先段（自工作区根起、P 末段之前的每个目录段；直接位于工作区根的路径中间祖先段为空集）MUST 均为真实目录（`lstat` 存在、为目录、非 symlink）；任一祖先段为 symlink（或非真实目录）时，P 及其子树 MUST NOT 进入候选谓词或保留谓词、MUST NOT 被删除/改写/归档、MUST NOT 被下降遍历；对 prune，此类 P MUST NOT 进入祖先目录集合 D、不评估、不 `rmdir`。目录本身为 symlink 的专门分支（§ Removed-product agent 目录 判定优先级分支 1）仅允许 `.claude/agents`、`.github/agents`、`.opencode/agents` 目标目录自身末段为 symlink，其祖先段（如 `.claude`）仍 MUST 为真实目录，祖先为 symlink 时该路径及子树零判定、零触碰、不下降。参考文件 `<project>/.specify/instructions.md` 的读取同样 MUST 满足祖先段全为真实目录（`.specify` 为 symlink/非真实目录时参考无效 → 保留 `digest-mismatch`，MUST NOT 穿越）。

**保留/冲突项上报、reason 复用与闭集 owner**：`unregistered-agent-slug` 同时覆盖「名称不符合本目录模式」与「提取 slug 不属于名册」两种情形（同用该 reason，不另设原因码）；指令别名普通文件内容不符复用既有 `digest-mismatch`（不新增第二个 reason），故 reason 闭集维持五值；`kind`/`reason` 闭集字面量与名册、摘要、命名模式同归 `OBSOLETE-ASSET-REGISTRY` 授权区单一维护——现位于授权区外的 `_LEGACY_ASSET_KINDS` 在实施时纳入该区，`reason` 闭集常量同区定义（常量命名与分组归 plan）；保留项复用既有上报通道与形态：init 每条 `"<path> (<reason>)"` 进入 `summary.preserved` 与终端输出，migrate 每条 `"legacy-preserved: <path> (<reason>)"` 进入 plan `notes` 与 receipt `notes`（不新增 receipt 字段），两者均按 `(path, reason)` 升序；render manifest 非法键不属于该 reason 闭集，沿用既有 `rejected:` attention / refuse（`invalid-manifest-path`）通道，不产生保留项记录也不计入保留计数；非法 manifest 键经 POSIX `/` 词法规范化（折叠 `.`、重复 `/` 与不越出工作区的 `..`）后若恰指向真实 removed 产品 agent 目录的直接子项，则在无合法 manifest 条目时该子项 MUST NOT 进入候选谓词或其它形态保留谓词、MUST NOT 产生保留项记录、MUST NOT 被删除或归档（同一直接子项若另有合法 manifest 条目命中，合法命中优先；见 § Removed-product agent 目录 判定优先级）；写入型 cleanup/apply 的 `_prune_stale_legacy_render_manifest` 清理范围仅限（本段为唯一范围 owner）：① 目标路径经 `lstat` 严格不存在（`ENOENT`；`lstat` 其它失败按非 stale 保守保留）且其 removed 产品 agent 目录前缀为真实目录（`lstat` 非 symlink）的合法 legacy 渲染条目——已存在的目录、FIFO、设备、symlink 或普通文件均不是 stale（`lstat` 存在），对应保留情形（`wrong-type` / `manifest-hash-mismatch` 等）的 manifest 条目 MUST 保留；目录本身为 symlink 分支前缀下的 manifest 条目（无论该目录 symlink 在当次运行中保留还是被作为 `removed-legacy-agent-symlink` 候选成功 `unlink` 致前缀不存在/非真实目录）MUST NOT 被清理或改写（零处置，条目保留在 manifest）；② 非法 manifest 键中其 POSIX `/` 词法规范化不能在工作区内形成既存路径（无法规范化、越出工作区或目标不存在）的条目；非法 manifest 键经 POSIX `/` 词法规范化后指向工作区内既存路径（尤其其中恰为真实 removed 产品 agent 目录直接子项者）的条目 MUST 保留在 manifest 中（每轮继续走 `rejected:` / refuse 通道并维持靶向保护与跨轮幂等；含此类被保留非法键的 migrate `--apply` 每轮 outcome 维持 `blocked`（exit 3），refuse 与保留集合稳定、零文件/目录变化即 C-25 幂等读数）；该清理只改 manifest 本身，MUST NOT 删除或改写任何目标文件，保留项对应 manifest 条目与非 legacy 路径条目 MUST NOT 被改写；写入型 manifest 清理 MUST 先于空祖先 prune 执行（FR-015）。

### 框架 Agent 模板名册（FR-004 的取值；2026-12-25 核验的 dated snapshot）

- **名册内容（恰 28 个 slug，按字母序）**：`knowledge-manager`、`module-designer`、`qa-engineer`、`reporter`、`requirements-analyst`、`sdd-analysis-worker`、`sdd-checklist-worker`、`sdd-clarify-analyzer`、`sdd-debt-fixer`、`sdd-debt-governor`、`sdd-executor`、`sdd-implement-coordinator`、`sdd-implement-executor`、`sdd-observer`、`sdd-plan-coordinator`、`sdd-plan-executor`、`sdd-requirement-analyzer`、`sdd-review-coordinator`、`sdd-review-executor`、`sdd-stage-integrator`、`sdd-stage-verifier`、`sdd-task-coordinator`、`sdd-task-executor`、`skill-verifier`、`structure-adjuster`、`system-designer`、`test-engineer`、`ux-analyst`。
- **来源**：`.specify/agents/templates/*.agent.md` 全历史并集（本仓 git 历史只读枚举；复核读数 `test-evidence/history-verification.txt`：`slug_roster_count=28`、`slug_roster_matches_brief=True`；来源路径纠正复核见 `test-evidence/analyze-repair-r4-roster-source-recheck.txt`）。
- **唯一运行期 owner**：必须作为单一常量钉在 `src/specify_cli/__init__.py` 的 `OBSOLETE-ASSET-REGISTRY` 授权区（建议名 `_FRAMEWORK_AGENT_TEMPLATE_SLUGS`，最终命名归 plan）；MUST NOT 在其它运行期生产模块、脚本、模板或第二份运行期数据文件复制该名册（测试 guard pin 与本 spec dated snapshot 为合法重复）；测试以字面量钉住并以重复守卫核对单一来源。本节的 28 项列表是 dated 核验快照（合法重复：日期化记录），不构成第二份运行期名册。

### Removed-product agent 目录：路径模式与判定优先级（FR-005…FR-007 展开）

| 目录 | 旧式渲染文件命名模式（`<slug>` 提取） | 备注 |
|------|------------------------------------------|------|
| `.claude/agents/` | `<slug>.md`（去 `.md` 后缀得 slug） | 9c5b 实测 25 文件 |
| `.github/agents/` | `<slug>.agent.md`（去 `.agent.md` 后缀得 slug） | 9c5b 实测 25 文件 |
| `.opencode/agents/` | `<slug>.md`（去 `.md` 后缀得 slug） | 9c5b 实测 25 文件 |

判定 MUST 按以下顺序进行，命中即止（保证候选与保留互斥）；判定前 MUST 先应用 § 记录形态与排序 的祖先路径安全谓词：任一祖先段为 symlink 的路径（连同其子树）不进入任何分支、不产生候选或保留项、不删除/改写、不下降（目录本身为 symlink 的分支 1 仅豁免目标目录自身末段，其祖先段仍 MUST 为真实目录）：

1. **目录本身为 symlink**（`.claude/agents`、`.github/agents`、`.opencode/agents` 之一；仅当其祖先段通过祖先路径安全谓词时进入本分支，`.claude` 等祖先为 symlink 时不进入）：规范化链接目标（绝对路径按 POSIX `normpath` 折叠 `.`、`..` 与重复 `/`；相对链接父目录拼接后 `abspath`+`normpath`；悬空链接按链接文本同法规范化判定）等于 `<project>/.specify/agents` 或位于其下（`<project>/.specify/agents/…`）→ 候选 `removed-legacy-agent-symlink`；否则保留 `symlink-target-mismatch`。规范化与比较 MUST 对绝对与相对目标统一纯词法（`abspath`+`normpath`，不做 `realpath`、不要求目标存在；项目根与前缀按给定 `project_path` 以同一词法计算；`.`、`..` 与重复 `/` 按词法折叠，越出项目根即不属其内）；「位于其下」按路径段边界判定（同前缀兄弟目录如 `<project>/.specify/agents-other` 不属其内）。此分支 MUST NOT 下降枚举目录内容，也 MUST NOT 把该前缀下的 manifest 条目当作候选或删除目标文件（防止穿过 symlink 删除 `.specify/agents/` 内框架文件；即使 manifest 条目存在，也不按 `removed-rendered-agent` / `removed-unregistered-agent-render` 判候选）；该前缀 manifest 条目零处置（不入保留项、不按候选规则考察、不删除或改写目标文件），且写入型 `_prune_stale_legacy_render_manifest` MUST 跳过该前缀条目（无论链接在当次运行中保留或已被 `unlink` 致目录不存在，条目保留在 manifest）；链接本身被移除时只 `unlink` 链接，不触碰目标。
2. **目录是真实目录**（且祖先段通过祖先路径安全谓词）：只考察其直接子项（不递归；每个子项同样 MUST 通过祖先路径安全谓词，任一祖先段为 symlink 时零判定、零触碰、不下降）；对每个直接子项：
   1. **manifest 条目优先**：若路径在 render manifest 有登记（仅对合法工作区相对键）——普通文件且实际 SHA-256 等于记录 → 候选 `removed-rendered-agent`（既有）；记录不符或记录缺失 SHA-256 → 保留 `manifest-hash-mismatch`；symlink 或非普通文件 → 保留 `wrong-type`。manifest 命中分支 MUST NOT 再按名册/symlink 规则判为其它候选：哈希不符即使 slug 在名册内也保持 `manifest-hash-mismatch`，manifest 命中项为 symlink 时判 `wrong-type` 而 MUST NOT 判 `removed-legacy-agent-symlink`。**非法 manifest 键靶向保护**：非合法工作区相对键的 manifest 键不构成 manifest 命中；若某非法键经 POSIX `/` 词法规范化（折叠 `.`、重复 `/` 与不越出工作区的 `..`；绝对前缀/含 `\`/NUL/越出工作区的键不构成工作区内直接子项靶向）后恰为某直接子项的工作区相对路径，则该直接子项 MUST NOT 进入第 2/3/4 项候选或保留谓词、MUST NOT 产生保留项记录、MUST NOT 被删除或归档；非法键本身沿用 `rejected:` attention / refuse（`invalid-manifest-path`）通道上报，不进入 reason 闭集、不计入保留项；同一直接子项若另有合法 manifest 条目命中，合法命中按本项优先判定；该非法键条目在写入型 cleanup/apply 后 MUST 保留在 manifest 中（清理范围与保留谓词见 FR-015），使该靶向保护跨运行持续且重复运行幂等。上述保留项（`manifest-hash-mismatch` / `wrong-type`）对应 manifest 条目 MUST 保留，不属 `_prune_stale_legacy_render_manifest` 清理范围；已存在目录/FIFO/设备/symlink 等 `lstat` 存在的形态不是 stale（FR-015）。
   2. **无合法 manifest 条目且非非法 manifest 键靶向且子项为 symlink**（含悬空）：规范化目标落在 `<project>/.specify/agents/` 内 → 候选 `removed-legacy-agent-symlink`；否则 → 保留 `symlink-target-mismatch`。只 `unlink` 链接本身。
   3. **无合法 manifest 条目且非非法 manifest 键靶向且子项为普通文件**：名称符合本目录模式（大小写敏感、仅剥离本目录规定后缀一次：`.claude/agents/` 与 `.opencode/agents/` 剥离 `.md`、`.github/agents/` 剥离 `.agent.md`；其余部分整体作为 slug，如 `.github/agents/<slug>.md` 不匹配本目录模式）且提取 slug 属于名册（大小写敏感精确成员）→ 候选 `removed-unregistered-agent-render`；否则（名称不符合模式或 slug 不在名册，含自定义/instance 渲染）→ 保留 `unregistered-agent-slug`。
   4. **无合法 manifest 条目且非非法 manifest 键词法靶向的其它形态**（目录、设备、FIFO 等）：保留 `wrong-type`，MUST NOT 下降或递归。
3. **目录不存在**：无候选、无保留项。

### Ignore 文件与兼容别名（FR-008…FR-011 展开）

| 路径族 | 形态门控 | 内容/目标门控 | 命中 → 候选 kind | 未命中/形态不符 → 保留 reason |
|--------|----------|----------------|-------------------|-------------------------------|
| `.claudeignore` | 普通文件 | SHA-256 ∈ {`a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8`, `b3f7e23d845c38f47a4fc92b62ce5393a7f86e72b85048e624c096ac608cdb55`}（仅本路径族摘要集合，不与 `.copilotignore` 集合交叉匹配） | `removed-ignore-file` | 普通文件内容不符 → `digest-mismatch`；symlink/目录/其它 → `wrong-type` |
| `.copilotignore` | 普通文件 | SHA-256 ∈ {`c6e084bf6a2e5959e86ccfd53adee5ad0376e2480743f5130ea3163247295590`, `d8649c3f2027ba42c66152d1a8b673db018c1e79971be72952274cf518ff8c04`}（仅本路径族摘要集合，不与 `.claudeignore` 集合交叉匹配） | `removed-ignore-file` | 普通文件内容不符 → `digest-mismatch`；symlink/目录/其它 → `wrong-type` |
| 四条指令别名：`CLAUDE.md`、`.claude/project_rules.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md` | symlink（既有） | 规范化目标等于 `<project>/.specify/instructions.md`（含指向该目标的悬空链接） | `removed-compat-symlink`（既有不变） | 目标不符 → `symlink-target-mismatch` |
| 同上四条指令别名 | 普通文件（新增） | 字节与 `<project>/.specify/instructions.md` 完全一致（参考文件须为 lstat 普通文件且可读，非 symlink/非目录；全量逐字节比较：无大小上限、不截断、不做编码/换行归一化、无最小长度门槛） | `removed-compat-alias-file` | 字节不一致、参考缺失/为 symlink/为目录/不可读，或别名文件读取失败 → `digest-mismatch`；目录/其它非普通非 symlink → `wrong-type` |
| 三条 skills 别名：`.github/skills`、`.claude/skills`、`.opencode/skills` | symlink（既有不变） | 规范化目标等于 `<project>/.specify/skills`（含悬空） | `removed-compat-symlink`（既有不变） | 目标不符 → `symlink-target-mismatch` |
| 同上三条 skills 别名 | 非 symlink 存在形态（普通文件/真实目录） | **一律保留（用户内容零触碰）** | — | `wrong-type`（保留并上报，既有行为；MUST NOT 删除或下降其内容） |

**摘要来源（全部钉在 `OBSOLETE-ASSET-REGISTRY`，并注释记录来源）**：`.claudeignore` 历史两版来自 `29cfe0f4b`（2026-05-14 初版模板，早于 `45d2ffdd9` 2026-11-25）与 `9c5b6398f`（138 前最后树模板）；`.copilotignore` 历史两版来自 `a3052a81d`（2025-10-30）与 `67d96a5c7`（2026-01-29，9c5b 内容）。全历史 blob 枚举已确认两类各恰 2 个不同摘要，无其它历史版本（见 `test-evidence/history-verification.txt`）。七条兼容别名的精确目标门控与四条指令别名的 symlink 分支 MUST 保持不变。

**路径族与摘要 owner 说明**：两个退役摘要集合按路径族独立成员判定（`.claudeignore` 只比对 claudeignore 两摘要、`.copilotignore` 只比对 copilotignore 两摘要）；两文件共用 `removed-ignore-file` kind，记录以 `{path, kind}` 的 `path` 区分；摘要集合与来源 commit 注释同钉 `OBSOLETE-ASSET-REGISTRY` 授权区（常量命名/分组归 plan）。

### 空目录安全 prune 规则（FR-012、FR-013 展开）

- **触发点与输入集合**：仅在 init cleanup 删除候选成功后，或 migrate `--apply` 处置（archive）候选成功后；成功处置集合 S 取本次运行实际成功处置的 legacy 候选路径（init：实际成功 unlink 的 legacy 候选；migrate `--apply`：本次 apply 中 `status=done` 的 legacy `migration-residue` archive 条目）；在该次处置阶段结束后对 S 去重并统一计算一次；migrate dry-run MUST NOT 触发、MUST 零写入。处置失败或被拒绝的候选不在 S 内，其目录因仍非空而自然保留。
- **范围集合**：仅「因本次成功处置的 legacy 候选（既有四类 + 本规格新增三类）而变空的祖先目录」；对 S 去重后收集每个候选的全部严格祖先，构成去重祖先目录集合 D（工作区相对路径，排除项目根），按深度降序（同深度按路径字典序）全局排序并对 D 中每个目录恰好评估一次（全局去重集合一次排序、非按候选祖先链分别遍历的「试过即弃」语义：共享祖先深度较浅，必在全部更深祖先评估完成后才被评估，兄弟目录清空后空祖先随之可移除）；不做任何其它扫描。「因本次操作而变空」等价于「位于 S 的严格祖先链上且此刻为空」：候选存在时其任一严格祖先必非空，因此无需也不得扫描 S 祖先链之外的既有空目录。生成 D 时 MUST 应用 § 记录形态与排序 的祖先路径安全谓词：任一祖先段为 symlink（或非真实目录）的目录 MUST NOT 进入 D、不评估、不 `rmdir`（正常情形下 S 中每个候选已通过该谓词，其全部严格祖先均为真实目录；该过滤防御竞态）。
- **逐目录判据（全部满足时 MUST 移除）**：对 D 中每个目录按全局排序逐个评估：当前路径是真实目录（`lstat` 非 symlink）且当前为空（以 `rmdir` 原子检查）；当前路径位于某一个 removed 产品根 `.claude` / `.github` / `.opencode` 之内（含产品根本身）；全部满足时 MUST 执行并成功移除（`rmdir` 失败按停止语义保留目录）；任一条件不满足即跳过该目录并保留、继续评估 D 中下一个目录；产品根的下一个父目录（项目根）不在允许范围内，MUST NOT 进入 D 且永不被移除；每个被评估目录的祖先段同样 MUST 满足祖先路径安全谓词（任一祖先段为 symlink 的目录不入 D 不评估）。
- **停止边界**：对非空目录、symlink、`rmdir` 失败或产品根之上的路径（含项目根）只跳过该目录并保留，不递归、不强制删除，且不影响 D 中其它目录的评估；项目根 MUST NOT 被移除；`.qoder/`、`.dsh/` 等活动工具目录、其它用户目录与无关空目录 MUST NEVER 进入范围；不扫描/删除与已处置候选祖先无关的空目录。
- **产品根示例**：`.claude/commands/speckit.plan.md` 被移除 → `.claude/commands/` 空则移除 → `.claude/` 空则移除（产品根被越过/移除）；共享祖先（如 `.claude`）深度较浅，必在全部更深祖先评估完成后才被评估：`.claude/agents/a.md` 与 `.claude/commands/speckit.plan.md` 同次处置时，`.claude/agents` 与 `.claude/commands` 先依次移除，随后空 `.claude` 被评估并移除；若 `.claude/settings.local.json` 存在则 `.claude/` 非空，prune 跳过并保留该目录；根级 `CLAUDE.md` 的父目录是项目根 → 不 prune；`.github/skills` symlink 移除后若 `.github` 为空可移除，但其目标 `.specify/skills` 内容不受影响；`.specify/archive/migrate/<run-id>/` 下的归档件不在祖先 pruning 范围（是迁移目标位置，不是候选原位祖先）；祖先段为 symlink 的路径（如 `.claude` 为 symlink 时的 `.claude/agents`）不进入候选也不进入 D，不评估、不删除。
- **失败/竞态安全**：prune MUST 只做空目录 `rmdir`，任何非空、symlink 或移除失败（如权限/竞态新增文件）MUST 跳过该目录并保留，MUST NOT 递归/强制删除；单个目录失败不影响 D 中其它目录的评估。归档目录位于 `.specify/` 下，不属 removed 产品根范围，永不受 prune 影响。

### 138 FR-005 取代边界（显式声明）

本特性显式取代 `.specify/specs/138-agent-support-rebalance/requirements.md` FR-005 中「本特性新增四类 legacy 候选的清理仅 `unlink` 文件/符号链接（不删除目录……）」这一目录限制：自 Feature 140 起，legacy 候选（既有四类 + 本规格新增三类）成功处置后，其祖先空目录（含 `.claude` / `.github` / `.opencode` removed 产品根）按 § 空目录安全 prune 规则处理。138 FR-005 的其余语义（四类既有候选门控、`{path,kind}`/`{path,reason}` 闭集与排序、用户内容零触碰、init/migrate 同源、幂等、非阻塞点名）继续有效并被本规格继承；138 既有 obsolete kinds 语义与既有 store 维度目录清理不变。138 的 requirements 文件为历史 dated 记录，只读不回改；取代关系只由本规格与下游 140 契约/测试声明。受该取代影响的既有 138 契约测试断言仅限「legacy 容器目录保留」一类（改为按 § 空目录安全 prune 规则断言空祖先/空产品根移除）；用户内容零触碰、保留项上报、候选判定等既有断言保持不变（FR-020、SC-006）。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 框架可证明归属的未登记/旧式分发 removed-product agent 残留清理 (Priority: P1)

作为升级旧工作区的项目维护者，我希望 init 刷新与 `specify migrate` 能识别并处置框架自产的旧式 symlink 分发残留与未登记框架模板渲染文件，同时把无法由框架证明归属的自定义 agent、手改文件和错误形态一律保留并点名，从而在不误删用户内容的前提下补齐 agent 清理边界。

**Why this priority**: 这是「未登记旧 agent 仅框架可证明归属」的直接承载；缺它则旧版本升级后 `.claude/agents` / `.github/agents` / `.opencode/agents` 残留无法收敛，或误删用户自定义 agent。

**Independent Test**: 在以夹具构造的三类 removed 产品 agent 目录上运行 `specify init`（清理路径）与 `specify migrate` 计划/应用，断言候选 kind/路径集合、保留 reason 集合、symlink 目录不下降、manifest 优先级与用户内容零触碰。

**Acceptance Scenarios**:

1. **Given** 一个夹具工作区同时含 `.claude/agents` 为指向 `.specify/agents` 的 symlink、`.github/agents` 内含指向 `.specify/agents/templates/<slug>.agent.md` 的 symlink（含悬空目标）、无合法 manifest 条目且未被非法 manifest 键词法靶向、但 slug 在名册内的 `<slug>.md` / `<slug>.agent.md`、slug 不在名册的自定义文件、名称不符合目录模式的文件与真实子目录，**When** 运行 init 清理或 migrate 计划，**Then** 正例分别被识别为 `removed-legacy-agent-symlink` 或 `removed-unregistered-agent-render`，自定义/未知 slug 与名称不符文件保留并报 `unregistered-agent-slug`，目录子项保留并报 `wrong-type`，且 symlink 目录分支不下降（SC-001）。
2. **Given** 工作区 `.claude/agents` 为指向工作区外用户目录的 symlink，且 render manifest 中恰有 `.claude/agents/<slug>.md` 条目、目标用户目录内存在同名文件，**When** 运行 init 清理或 migrate 计划，**Then** 该目录 symlink 被保留并报 `symlink-target-mismatch`，该前缀下的 manifest 条目不被当作候选，目标用户文件与目录零触碰、零删除；写入型 stale 清理后该前缀 manifest 条目仍原样保留（零处置）；另以 `.claude` 为指向工作区内/外目录 symlink 的祖先路径夹具验证：`.claude/agents` 及其子树因祖先为 symlink 不进入候选/保留、零删除/改写、不下降、不进入 D（SC-001）。
3. **Given** 一个真实 `.claude/agents` 目录，其中 `edited.md` 有 manifest 条目但哈希不符且 slug 在名册内、`custom.md` 与 `framework-engineer.md` 均无合法 manifest 条目且未被非法 manifest 键词法靶向且 slug 不在名册，**When** 运行候选枚举，**Then** `edited.md` 保留并报 `manifest-hash-mismatch`（不得因 slug 在名册内而删除），`custom.md` 与 `framework-engineer.md` 保留并报 `unregistered-agent-slug`，三项均非阻塞点名（SC-001）。
4. **Given** 三类 removed 产品 agent 目录中分别有符合各自命名模式且 slug 属于 28 项名册、且 render manifest 无条目的普通文件，**When** 运行候选枚举与处置，**Then** 三类均被识别为 `removed-unregistered-agent-render`，而未按该目录模式命名的同 slug 文件（例如 `.github/agents/<slug>.md`）保留并报 `unregistered-agent-slug`（SC-001）。

---

### User Story 2 - 旧版 `.claudeignore`、`.copilotignore` 与普通文件形态兼容别名清理 (Priority: P1)

作为升级旧工作区的项目维护者，我希望历史两版 `.claudeignore` 与历史两版 `.copilotignore` 都能按内容摘要被清理/归档，且四条指令别名在普通文件形态下仅在字节与 `.specify/instructions.md` 完全一致时才被清理/归档，其余保留并点名；skills 别名的非 symlink 形态一律保留。

**Why this priority**: 这是「旧版 claudeignore」「copilotignore/普通文件别名」的直接承载；内容门控防止误删用户自改内容，skills 保留保护用户目录。

**Independent Test**: 用夹具分别放入两版摘要的 `.claudeignore`/`.copilotignore`、改过内容的同名文件、symlink/目录形态、四条指令别名的普通文件等同/不等参考文件、三组 skills 别名真实目录，断言候选与保留 reason 及用户内容零触碰。

**Acceptance Scenarios**:

1. **Given** 一个工作区含两份 `.claudeignore` 夹具（分别命中 `a2320c30…` 与 `b3f7e23d…`）、一份被修改内容的 `.claudeignore`、一个 symlink 形态 `.claudeignore` 与一个目录形态 `.claudeignore`，**When** 运行候选枚举，**Then** 两份命中摘要的普通文件为 `removed-ignore-file` 候选，改内容者保留报 `digest-mismatch`，symlink 与目录保留报 `wrong-type`（SC-002）。
2. **Given** 一个工作区含 `.copilotignore` 的两个历史摘要版本、一份被修改内容的 `.copilotignore` 与 symlink 形态 `.copilotignore`，**When** 运行候选枚举，**Then** 两版摘要普通文件为 `removed-ignore-file` 候选，改内容者保留报 `digest-mismatch`，symlink 保留报 `wrong-type`（SC-002）。
3. **Given** 四条指令别名（`CLAUDE.md`、`.claude/project_rules.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md`）分别为普通文件且字节与 `<project>/.specify/instructions.md` 一致，另有别名普通文件字节不同、另有一处 `<project>/.specify/instructions.md` 缺失或不可读的夹具与一处目录形态别名，**When** 运行候选枚举，**Then** 内容一致者为 `removed-compat-alias-file` 候选，字节不同或参考不可读者保留报 `digest-mismatch`，目录形态保留报 `wrong-type`（SC-003）。
4. **Given** 上述四条指令别名以既有 symlink 形态存在（正确目标、错误目标、指向正确目标的悬空链接），且 `.github/skills`、`.claude/skills`、`.opencode/skills` 以真实目录或普通文件（非 symlink）形态存在，**When** 运行候选枚举与处置，**Then** 七条 symlink 精确目标门控行为不变（正确目标为 `removed-compat-symlink`，错误目标报 `symlink-target-mismatch`），三组 skills 别名的非 symlink 形态一律保留并报 `wrong-type`，其目录内容零触碰（SC-003、SC-006）。

---

### User Story 3 - 清理后空目录安全 prune 到 removed 产品根 (Priority: P1)

作为升级旧工作区的项目维护者，我希望候选被删除/归档后，因本次清理而变空的祖先目录被自底向上安全移除，且空产品根（`.claude` / `.github` / `.opencode`）也会被移除，但非空目录、symlink、用户设置、活动工具目录与无关空目录永不被触碰。

**Why this priority**: 这是「清理后空目录」「空目录清到 removed 产品根」的直接承载；也是 138 FR-005 目录限制被显式取代的部分。

**Independent Test**: 在夹具工作区放入候选文件填充 `.claude/commands`、`.claude/agents`、`.github/prompts`、`.opencode/command` 并运行 init/migrate apply，断言空祖先与空产品根被移除、非空/用户/设置/活动工具/无关空目录保留；dry-run 零写入。

**Acceptance Scenarios**:

1. **Given** 夹具工作区中 `.claude/commands`、`.claude/agents`、`.github/prompts`、`.opencode/command` 仅含可处置 legacy 候选，且另有一个预先存在的无关空目录（不在任何候选祖先链上），**When** 运行 init 清理（或 migrate `--apply`），**Then** 候选删除/归档后空祖先目录与空产品根（含共享产品根 `.claude`：其在 `.claude/commands` 与 `.claude/agents` 两个更深祖先均评估并移除后被评估移除）自底向上被移除，预先存在的无关空目录保留，项目根保留；祖先段为 symlink 的路径不进入候选或 D、零触碰（SC-004）。
2. **Given** 夹具工作区中 `.claude/` 除 legacy 候选外还含 `settings.local.json`、某 `.github/` 子目录含用户文件、`.opencode/` 含非空子目录，且工作区存在 `.qoder/` 与 `.dsh/` 活动目录，**When** 运行清理与 prune，**Then** 非空目录保留、`settings.local.json` 与用户文件零触碰、`.qoder/` 与 `.dsh/` 零触碰，prune 在非空层停止（SC-004）。
3. **Given** 夹具工作区存在根级 `CLAUDE.md` 普通文件与一个指向 `.specify/agents` 的 `.claude/agents` symlink，**When** 运行清理与 prune，**Then** `CLAUDE.md` 被移除但项目根不被 prune（父目录不在产品根范围内），symlink 被 unlink 后 `.claude` 若变空可移除，而 `.specify/agents/` 目标内容零触碰，且该目录 symlink 前缀 manifest 条目仍保留在 manifest（零处置，无论链接保留或已被 unlink）（SC-004）。
4. **Given** 同一夹具分别运行 migrate dry-run 与 migrate `--apply`（apply 归档目标位于 `.specify/archive/migrate/<run-id>/`），**When** 比较文件系统前后状态，**Then** dry-run 零写入且不执行 prune，apply 先归档后删除原位并 prune 空祖先，归档目录完整保留（SC-004、SC-005）。

---

### User Story 4 - 同源决策、空目录/归档语义、幂等与保留项非阻塞点名 (Priority: P2)

作为框架维护者与评审者，我希望 init cleanup 与 migrate planner 共用同一决策函数、migrate 对 detected surfaces 取并集去重、dry-run 零写入、apply archive-first 可恢复、重复执行幂等，且所有保留/冲突项以闭集 reason 确定性点名。

**Why this priority**: 保证新边界不产生第二套枚举、不破坏 archive-first 与幂等契约，并让保留项可见而不阻塞。

**Independent Test**: 对同一夹具分别调用 init cleanup 与 migrate 计划，比较决策集合；对 migrate dry-run/apply/重跑与 init 重跑检查归档可恢复、无变化、退出语义（无 refused/blocked/failed 项成功退出；含被保留非法 manifest 键 refuse 项时 migrate `--apply` 维持 `blocked`/exit 3 且零变化）与集合稳定；核对保留项在 init attention/preserved 与 migrate plan/receipt/notes 的 path+reason 排序与闭集性。

**Acceptance Scenarios**:

1. **Given** 同一夹具工作区被分别交给 init cleanup 与 migrate planner，且 migrate 检测到多个工具表面（detected surfaces），**When** 比较两者的可处置候选 `{path,kind}` 集合，**Then** 集合逐项一致、migrate 结果按路径去重且 sorted，无重复候选；决策函数只有一处，新增名册/摘要/模式字面量仅出现在 `OBSOLETE-ASSET-REGISTRY`（SC-005、SC-007）。
2. **Given** 一个含多类保留/冲突项的夹具（manifest 哈希不符、自定义 slug、内容不符 ignore、错误 symlink 目标、directory-in-place），**When** 运行 init 与 migrate，**Then** 保留项以 `{path,reason}` 在 init attention/preserved 与 migrate plan/receipt/notes 中非阻塞点名，reason 全取闭集、按 `(path,reason)` 升序、不阻塞处置也不删除用户内容（SC-006）。
3. **Given** 夹具先执行 init 清理或 migrate `--apply` 完成一次处置，**When** 再次执行同一命令，**Then** 无任何候选、无目录或文件变化且保留项上报稳定（幂等）；无 refused/blocked/failed 项（无被保留的非法 manifest 键）的已收敛工作区重复运行退出成功，含被保留的非法 manifest 键 refuse 项时 migrate `--apply` outcome 维持 `blocked`（exit 3）且 refuse/保留集合稳定、零变化，archive 件仍在 `.specify/archive/migrate/<run-id>/` 可按 receipt 的 recover 路径找回（SC-005）。
4. **Given** 既有行为契约（`removed-command`、七条 `removed-compat-symlink`、现行摘要 `removed-ignore-file`、manifest 匹配 `removed-rendered-agent` 与既有 obsolete kinds）的夹具与守卫测试，**When** 在本次扩展后运行，**Then** 既有候选判定/删除/归档/幂等/保留 reason 行为不回归；仅当闭集扩展需重钉时更新 pin，既有断言不得削弱（SC-006）。

---

### User Story 5 - 138 FR-005 取代、单一来源闭集与文档/测试同步 (Priority: P2)

作为框架维护者与后续特性作者，我希望取代 138 FR-005 的目录限制有明确记录、所有字面量清单只有一个运行期 owner、受影响契约/文档/测试同趟更新，并且历史 dated 记录保持只读。

**Why this priority**: 避免旧裁决与新边界冲突被静默解读，避免名册/摘要出现第二份会漂移的副本。

**Independent Test**: 检查 140 规格与下游契约对取代关系的声明；搜索运行期生产面在 `OBSOLETE-ASSET-REGISTRY` 之外是否出现第二份名册/摘要/模式清单（测试 guard pin 与 dated snapshot 除外）；运行文档/契约同步与守卫测试（经 `run-tests.sh`）。

**Acceptance Scenarios**:

1. **Given** 140 规格、后续 plan 契约与测试，**When** 检索「138 FR-005」与目录删除/空目录 prune 条款，**Then** 取代关系被显式声明（仅取代「不删目录」限制，其余 138 语义继续有效），138 的 requirements 文件保持原文未改，既有 obsolete kinds 语义保持不变（SC-007）。
2. **Given** 框架源中的名册、摘要、命名模式与闭集 reason/kind 定义，**When** 运行单一来源守卫与文档/契约同步检查，**Then** 运行期生产源码中的字面量只出现在 `OBSOLETE-ASSET-REGISTRY` 授权区（名册另由测试字面量钉住；测试 guard pin 与 dated snapshot 为合法重复），第二份清单数 0；受影响的契约、文档与测试 pin 同趟更新，文档同步评估落记录（SC-007、SC-010）。
3. **Given** 历史 dated 记录（既有 `.specify/specs/` 档案、`.specify/archive/`、138 文件、docs/reference/history/）与 140 本阶段文档，**When** 对比基线 `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`，**Then** 历史 dated 记录零修改；140 的取代声明只出现在 140 规格/下游交付物中（SC-007、SC-009）。

---

### User Story 6 - requirements 阶段交付、确定性门禁与生命周期载体 (Priority: P2)

作为 SDD 线驱动者与后续阶段消费者，我希望 requirements 阶段逐字承载用户委托、通过全部确定性门禁、正确落账 Feature 140 的两载体与 `Total Features`，并留下完整证据与 wrap-up 记录。

**Why this priority**: 保证阶段产物可验证、委托保真与生命周期状态正确，为 clarify/plan 提供可放行输入。

**Independent Test**: 复算 `**Input**` 三项读数；运行 requirements 五道确定性门；核对 `.specify/features.md` 与详情状态、计数与包含式差异；核对 wrap-up 记录与提交。

**Acceptance Scenarios**:

1. **Given** 落盘后的 `requirements.md` 与 brief §1 原文，**When** 提取 `**Input**` 引号内 payload 并复算长度/字节/SHA-256，**Then** 三项分别为 100 chars / 202 UTF-8 bytes / `94348a6962325f37e7feb7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf` 全等，摘要另含；`validate-requirements.py` 0 error/0 warning、`flow-class-check` 得 `execution`/`-`/`source=declaration`、`pre-analyze-check --stage requirements` pass、`decomposition-check --mode plan` proceed、`overlap-check` 记录落地，E3 行 `not-run-docs-only` 与 wrap-up 记录齐全（SC-008）。
2. **Given** base `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c` 与阶段产物，**When** 对比仓库路径变更集与 `.specify/features.md`，**Then** 变更只在允许差异集内（140 spec 目录、140 feature 详情、`.specify/features.md` 的 Last Updated 表头/140 行/`Total Features`、本运行新增且携带 run_id `r20261225T072425Z-140a` 的 wrap-up 记录文件；基线已存在的 wrap-up 存储条目归补集逐字节不变）；`.specify/features.md` 恰 134 数据行、`**Total Features**: 134`、140 行为 `Draft`、其他既有行与状态不变；requirements.md 保持 `Status: Draft`；未 push/切分支/建删 worktree；`PLAN-EDIT: none`（SC-009）。

### Edge Cases

- **目录本身为 legacy symlink 且 manifest 恰有该前缀条目**：目录 symlink 只按目标判定一次，不下降、不把 manifest 条目当候选、不触碰目标文件；该前缀 manifest 条目零处置（写入型 stale 清理同样跳过该前缀条目，条目保留；无论链接保留或已被 unlink）；祖先路径段（`.claude`/`.github`/`.opencode`/`.specify`）任一为 symlink 时，该路径及其子树不进入候选/保留谓词或 D、不删除/改写、不下降（参考文件 `.specify/instructions.md` 亦按参考无效 `digest-mismatch`）（FR-005、FR-007）。
- **悬空 symlink**：目标不存在时仍按链接文本规范化判定落在 `.specify/agents/` 内则为候选，否则保留 `symlink-target-mismatch`（FR-005）。
- **名册 slug 用了错误目录后缀**：例如 `.github/agents/<slug>.md` 不符合 `.github/agents/<slug>.agent.md`，保留 `unregistered-agent-slug`（FR-006）。
- **manifest 条目哈希不符但 slug 在名册内**：必须保留 `manifest-hash-mismatch`，不得落入 `removed-unregistered-agent-render`（FR-007）；非法 manifest 键经词法规范化后若指向真实 agent 目录的直接子项，则在无合法 manifest 条目时该子项不进入候选/保留、不被删除或归档（同一直接子项若另有合法 manifest 条目命中，合法命中优先），非法键走 `rejected:`/refuse 通道；写入型 cleanup/apply 的 manifest 清理仅移除词法靶向不能形成既存工作区路径的非法键条目，词法靶向存在的非法键条目保留在 manifest 中以维持该保护与跨轮幂等，目标文件零删除/改写；含该被保留非法键的 migrate `--apply` 每轮 outcome 维持 `blocked`（exit 3）、refuse/保留集合稳定且零文件/目录变化（幂等读数）（FR-007、FR-015、FR-016）。
- **指令别名参考文件 `.specify/instructions.md` 缺失/不可读**：普通文件别名无法建立字节相等，保留 `digest-mismatch`（A-08、FR-010）。
- **根级 `CLAUDE.md` 被移除后项目根变空或仅剩它**：项目根永不被 prune；父目录不属于 removed 产品根（FR-013）。
- **`.claude/` 仅有 `settings.local.json` 与已移除候选**：候选移除后 `.claude/` 非空，prune 停止，设置文件零触碰（FR-012、FR-013）。
- **活动工具目录 `.qoder/`、`.dsh/` 或其它用户目录为空**：不在候选祖先链上，永不被 prune（FR-012、FR-013）。
- **只读或权限受限目录**：`rmdir` 失败时保留目录、不递归强制删除，不把失败当成功（FR-012）。
- **migrate dry-run 与 apply 之间文件被改动**：apply 仍按当次决策与 archive-first 执行；dry-run 零写入；失败项非阻塞点名（FR-014）。
- **旧工作区只含部分新增形态**：例如只有 `.copilotignore` 或只有普通文件指令别名；每类门控独立生效，其余无候选（FR-008…FR-011）。
- **名册/摘要重复副本被引入**（运行期生产面）：单一来源守卫应转红；规范修复是删除第二份清单而非改写措辞（测试 guard pin 与 dated snapshot 属合法重复；FR-018、SC-007）。
- **历史档案含同名旧路径引用**：不受 140 清理与取代声明影响，历史 dated 记录只读（FR-017、FR-021）。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `**Input**` 行 MUST 逐字承载用户委托原文：唯一比较窗口为 `**Input**` 行中 `User description: "` 前缀与其后闭环引号 `"` 之间的 payload（前缀与闭引号排除在窗口外）；该 payload MUST 与 brief §1 canonical 原文逐字节相等——100 个 Unicode 字符（UTF-8 202 字节）、SHA-256 `94348a6962325f37e7feb7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf`；复算读数 MUST 落入 `test-evidence/verbatim-check.txt`（三项全等）；原文的标点、措辞、空白 MUST NOT 被改写
- **FR-002**: 遗留候选枚举 MUST 保持单一实现同源：既有四类与本规格新增三类 legacy 候选的全部枚举 MUST 落在同一决策函数 `plan_obsolete_framework_asset_removals` / `_enumerate_legacy_asset_decisions`（`src/specify_cli/__init__.py`）；init `cleanup_obsolete_framework_assets` 与 migrate planner `_migrate_obsolete_decisions` / `_migrate_plan_migration_residue` MUST 消费同一决策函数；migrate MUST 对 detected surfaces 取并集并按路径去重；MUST NOT 新增第二份枚举函数或常量清单；名册、摘要、命名模式、kind/reason 闭集等字面量 MUST 只在 `OBSOLETE-ASSET-REGISTRY` 授权区维护；既有 `removed-command`、`removed-compat-symlink`、`removed-ignore-file`、`removed-rendered-agent` 的行为语义 MUST NOT 回归（仅按 FR-008/FR-009/FR-010 扩展门控集合）
- **FR-003**: 候选与保留记录 MUST 取封闭域并确定性排序：候选 `{path, kind}` 的 kind ∈ § 清理边界模型 → § 候选类型（kind）封闭集 的七值（既有 `removed-command` / `removed-compat-symlink` / `removed-ignore-file` / `removed-rendered-agent` + 新增 `removed-legacy-agent-symlink` / `removed-unregistered-agent-render` / `removed-compat-alias-file`）；保留 `{path, reason}` 的 reason ∈ § 保留原因（reason）封闭集 的五值（既有 `digest-mismatch` / `manifest-hash-mismatch` / `symlink-target-mismatch` / `wrong-type` + 新增 `unregistered-agent-slug`）；路径 MUST 为工作区相对 POSIX 路径；候选按 `(path, kind)` 升序、保留项按 `(path, reason)` 升序；同一路径 MUST 至多落入候选集合或保留集合之一；候选枚举路径之外的用户文件/目录 MUST NOT 进入候选、MUST NOT 被删除（按 § 空目录安全 prune 规则被移除的祖先空目录例外 carve-out 除外）、MUST NOT 产生保留上报
- **FR-004**: 框架 Agent 模板 slug 名册 MUST 由单一来源授权常量拥有：名册 MUST 钉在 `src/specify_cli/__init__.py` 的 `OBSOLETE-ASSET-REGISTRY` 授权区（单一常量，命名归 plan），来源 MUST 记录为 `.specify/agents/templates/*.agent.md` 全历史并集（28 个 slug：见 § 清理边界模型 → § 框架 Agent 模板名册 的 dated snapshot 与 `test-evidence/history-verification.txt`）；MUST NOT 在其它运行期生产模块、脚本、模板或第二份运行期数据文件复制该名册（测试 guard pin 与本 spec dated snapshot 为合法重复）；测试 MUST 以字面量钉住名册并含单一来源/重复守卫；requirements 阶段 MUST 独立复核该名册与来源并留读数（已复核：`slug_roster_count=28`、`slug_roster_matches_brief=True`）
- **FR-005**: 旧式 symlink 分发残留 MUST 按框架可证明归属分类：涉及且仅涉及 `.claude/agents/`、`.github/agents/`、`.opencode/agents/` 三个 removed 产品 agent 目录；若目录本身为 symlink，或在真实目录内其直接子项为 symlink（含悬空链接）且该直接子项无合法 render manifest 条目且非非法 manifest 键词法靶向，且链接目标经词法规范化（绝对路径按 POSIX `normpath` 折叠 `.`、`..` 与重复 `/`；相对链接父目录拼接后 `abspath`+`normpath`；悬空链接按链接文本同法规范化）等于 `<project>/.specify/agents` 或位于其下（`<project>/.specify/agents/…`），则 MUST 判为候选 `removed-legacy-agent-symlink`；manifest 命中项为 symlink 时 MUST 按 FR-007 保留并报 `wrong-type` 而 MUST NOT 判本 kind；规范化与比较 MUST 对绝对与相对目标统一纯词法（`abspath`+`normpath`，不做 `realpath`、不要求目标存在，项目根与前缀按给定工作区路径同法计算），`.`、`..` 与重复 `/` 按词法折叠，越出项目根即不属其内，「位于其下」按路径段边界判定（同前缀兄弟目录如 `<project>/.specify/agents-other` 不属其内）；目标落在该根之外、越出项目根或链接文本不可判定 MUST 保留并报 `symlink-target-mismatch`；目录本身为 symlink 时 MUST NOT 下降枚举其内容、MUST NOT 把该前缀下的 manifest 条目当作候选或删除目标文件（即使 manifest 条目存在也不按 `removed-rendered-agent` / `removed-unregistered-agent-render` 判候选）；处置 symlink 候选 MUST 只 `unlink` 链接本身而 MUST NOT 触碰目标内容；本节判定 MUST 先通过 § 记录形态与排序 的祖先路径安全谓词（任一祖先段为 symlink 时该路径及子树零判定、零触碰、不下降；目录本身 symlink 分支仅豁免目标目录自身末段，其祖先段仍 MUST 为真实目录）；目录本身为 symlink 分支时其前缀 manifest 条目零处置（不当作候选、不入保留项、不删除或改写目标文件、不按候选规则考察），且写入型 `_prune_stale_legacy_render_manifest` MUST 跳过该前缀条目（无论链接保留或已被 `unlink`，条目保留在 manifest）
- **FR-006**: 未登记的框架模板渲染文件 MUST 按目录相对路径/文件名模式与名册门控：三类目录的旧式渲染命名模式 MUST 钉死为 `.claude/agents/<slug>.md`、`.github/agents/<slug>.agent.md`、`.opencode/agents/<slug>.md`，匹配 MUST 大小写敏感且仅剥离本目录规定后缀一次（`.claude/agents/` 与 `.opencode/agents/` 剥离 `.md`、`.github/agents/` 剥离 `.agent.md`；其余部分整体为 slug，如 `.github/agents/<slug>.md` 不匹配 `.github/agents/` 模式）；仅当 removed 产品 agent 目录为真实目录（非 symlink）、直接子项为普通文件、无合法 render manifest 条目且非非法 manifest 键词法靶向、文件名符合本目录模式且提取 `<slug>` 经大小写敏感精确成员判定属于 28 项名册时，MUST 判为候选 `removed-unregistered-agent-render`；名称不符合模式或 slug 不在名册（自定义/instance 渲染）的普通文件 MUST 保留并报 `unregistered-agent-slug`；枚举 MUST NOT 递归下降子目录，且目录不是 symlink 的分支 MUST NOT 越界删除目录外路径
- **FR-007**: manifest 条目与非普通文件 MUST 按固定优先级判定且不回退：对 removed 产品 agent 目录下的直接子项，若路径在 render manifest 有登记（合法工作区相对键）——普通文件且实际 SHA-256 等于记录 → 既有候选 `removed-rendered-agent`；哈希不符或记录缺失 SHA-256 → 保留并报 `manifest-hash-mismatch`（即使 slug 在名册内也 MUST NOT 删除或改判为 `removed-unregistered-agent-render`）；symlink 或非普通文件 → 保留并报 `wrong-type`（manifest 命中项为 symlink 的形态 MUST 判 `wrong-type` 而 MUST NOT 判 `removed-legacy-agent-symlink`）；无合法 manifest 条目且非非法 manifest 键词法靶向时按 FR-005（symlink）→ FR-006（普通文件）→ 其它非普通形态保留 `wrong-type` 的顺序判定；非法 manifest 键（非合法工作区相对键）经 POSIX `/` 词法规范化（折叠 `.`、重复 `/` 与不越出工作区的 `..`）后若恰指向某直接子项，则在无合法 manifest 条目时该直接子项 MUST NOT 进入 FR-005/FR-006 的候选谓词或其它非普通形态 `wrong-type` 保留谓词、MUST NOT 产生保留项记录、MUST NOT 被删除或归档（同一直接子项若另有合法 manifest 条目命中，合法命中优先；非法键沿用拒绝通道，不进入 reason 闭集、不计入保留项）；目录本身为 symlink 时该前缀下的 manifest 条目 MUST NOT 被当作候选、删除或按此处规则考察（按 FR-005 目录 symlink 分支）；任何非普通形态 MUST NOT 被下降/递归；§ 记录形态与排序 的祖先路径安全谓词先于本条款所有优先级分支（任一祖先段为 symlink 的路径及子树不进入任何分支、零删除/改写、不下降）；目录本身为 symlink 时该前缀下 manifest 条目零处置（不当作候选、不删除或改写目标文件、不按此处规则考察，且写入型 `_prune_stale_legacy_render_manifest` MUST 跳过该前缀条目）；manifest 命中项为已存在目录/FIFO/设备等非普通且非 symlink 形态时保留 `wrong-type`，其 manifest 条目 MUST 保留（`lstat` 存在即非 stale，不属清理范围）
- **FR-008**: `.claudeignore` MUST 以历史两版退役模板摘要门控：退役摘要集合 MUST 含 `a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8`（`9c5b6398f` 模板）与 `b3f7e23d845c38f47a4fc92b62ce5393a7f86e72b85048e624c096ac608cdb55`（`29cfe0f4b` 2026-05-14 初版、`45d2ffdd9` 2026-11-25 之前）；两摘要 MUST 钉在 `OBSOLETE-ASSET-REGISTRY` 并记录来源 commit；`<project>/.claudeignore` 为普通文件且 SHA-256 命中任一摘要 → 候选 `removed-ignore-file`；普通文件未命中 → 保留 `digest-mismatch`；symlink/目录/其它形态 → 保留 `wrong-type`；摘要匹配 MUST 只在 `.claudeignore` 路径族内进行（不与 `.copilotignore` 摘要集合交叉匹配）
- **FR-009**: `.copilotignore` MUST 以历史退役内容摘要集合门控并复用 `removed-ignore-file`：摘要集合 MUST 含 `c6e084bf6a2e5959e86ccfd53adee5ad0376e2480743f5130ea3163247295590`（`a3052a81d` 2025-10-30）与 `d8649c3f2027ba42c66152d1a8b673db018c1e79971be72952274cf518ff8c04`（`67d96a5c7` 2026-01-29、9c5b 内容）；两摘要 MUST 钉在 `OBSOLETE-ASSET-REGISTRY` 并记录来源 commit；`<project>/.copilotignore` 为普通文件且 SHA-256 命中 → 候选 `removed-ignore-file`；普通文件未命中 → 保留 `digest-mismatch`；symlink/目录/其它形态 → 保留 `wrong-type`；摘要匹配 MUST 只在 `.copilotignore` 路径族内进行（不与 `.claudeignore` 摘要集合交叉匹配）；`.copilotignore` 与 `.claudeignore` 共用 `removed-ignore-file` kind，由 `{path, kind}` 的 path 区分
- **FR-010**: 普通文件形态的指令兼容别名 MUST 以内容字节门控：四条指令别名 `CLAUDE.md`、`.claude/project_rules.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md` 若为普通文件（非 symlink、非目录）且其字节与 `<project>/.specify/instructions.md` 完全一致，MUST 判为候选 `removed-compat-alias-file`；参考文件 MUST 为 lstat 普通文件且可读（非 symlink/非目录；缺失、为 symlink、为目录或不可读均无法建立内容相等）；比较 MUST 为全量字节逐字节相等（无大小上限、不截断、不做编码/换行归一化、无最小长度门槛）；普通文件字节不一致、参考缺失/为 symlink/为目录/不可读或别名文件读取失败 → 保留 `digest-mismatch`；目录/其它非普通非 symlink 形态 → 保留 `wrong-type`；既有 symlink 分支 MUST 保持不变（规范化目标等于 `.specify/instructions.md` 的 symlink，含指向该目标的悬空链接 → `removed-compat-symlink`；否则 `symlink-target-mismatch`）且 symlink 分支优先于普通文件分支；七条兼容别名的既有精确目标门控 MUST 不变；上述判定 MUST 先通过 § 记录形态与排序 的祖先路径安全谓词：参考 `<project>/.specify/instructions.md` 的祖先段含 symlink（如 `.specify` 为 symlink）时按参考无效保留 `digest-mismatch`，别名路径祖先段含 symlink 时该路径零判定、零触碰、不下降
- **FR-011**: 三组 skills 别名的非 symlink 形态 MUST 一律保留（用户内容零触碰）：`.github/skills`、`.claude/skills`、`.opencode/skills` 若为普通文件、真实目录或其它非 symlink 存在形态，MUST NOT 判为候选、MUST NOT 删除或下降其内容，并 MUST 以 `wrong-type` 保留上报（既有行为保持一致）；其 symlink 形态仍按既有精确目标 `.specify/skills` 门控（命中 → `removed-compat-symlink`，不符 → `symlink-target-mismatch`）
- **FR-012**: 清理后空目录 MUST 按安全 prune 规则处理：仅在 init cleanup 删除候选成功或 migrate `--apply` 处置候选成功之后，对成功处置的 legacy 候选（既有四类 + 新增三类）的祖先目录自底向上 prune；成功处置集合 S 取本次运行实际成功处置的 legacy 候选路径（init：实际成功移除的 legacy 候选；migrate `--apply`：本次 apply 中 `status=done` 的 legacy `migration-residue` archive 条目），在该次处置阶段结束后对 S 去重并收集全部严格祖先生成去重祖先目录集合 D（工作区相对路径，排除项目根），按深度降序（同深度按路径字典序）全局排序，对 D 中每个目录恰好评估一次（全局去重集合一次排序、非按候选祖先链分别遍历的「试过即弃」语义；共享祖先在其全部更深祖先评估完成后才被评估，兄弟目录清空后空祖先随之移除）；「因本次操作而变空」等价于「位于 S 的严格祖先链上且此刻为空」，MUST NOT 扫描或删除 S 祖先链之外的任何空目录；仅当当前路径为真实目录（非 symlink）且已空（`rmdir` 原子检查）且位于 `.claude` / `.github` / `.opencode` 某个 removed 产品根之内（含产品根本身）时 MUST 移除（`rmdir` 失败时按停止语义保留目录）；遇到非空目录、symlink、`rmdir` 失败或产品根之上的路径 MUST 跳过该目录并保留（不影响 D 中其它目录的评估）；处置失败或被拒绝的候选不在 S 内；`.qoder/`、`.dsh/` 等活动工具目录、用户目录/文件与用户设置（如 `settings.local.json`）MUST NOT 被触碰
- **FR-013**: Prune 边界 MUST 不越过项目根且不影响归档：项目根 MUST NOT 被移除；根级候选（`CLAUDE.md`、`.claudeignore`、`.copilotignore`）的父目录为项目根，其处置 MUST NOT 触发任何目录 prune；位于 `.specify/archive/migrate/<run-id>/` 的归档件与归档目录 MUST NOT 受 prune 影响；`rmdir` 失败或竞态新增内容 MUST 保留目录、MUST NOT 递归或强制删除；migrate dry-run MUST NOT 执行 prune 且 MUST 零写入；祖先路径安全谓词适用于 D 与每个被评估目录：任一祖先段为 symlink（或非真实目录）的目录 MUST NOT 进入 D、不评估、不 `rmdir`（含产品根本身为 symlink 时其下路径）
- **FR-014**: migrate 处置语义 MUST 保持 archive-first、dry-run 零写入与幂等：migrate dry-run MUST 零写入并按同一并集去重决策集合列出候选（含新增三类）；`--apply` MUST 先归档到 `.specify/archive/migrate/<run-id>/` 并在 receipt 记录可 recover 的归档路径与原位置摘要，归档成功后再删除原位并执行 FR-012 的 prune；重复执行同一 init/migrate 命令 MUST 幂等（无候选、无新增文件/目录变更，保留项与 refuse 集合稳定；重复 init cleanup 与无 refused/blocked/failed 项的已收敛工作区重复 migrate `--apply` MUST 退出成功，存在被保留的非法 manifest 键 refuse 项时 migrate `--apply` MUST 维持 outcome=`blocked`（exit 3）而非成功，零变更即幂等读数）；保留/冲突项 MUST 以 `{path, reason}` 在 migrate plan/receipt/notes 非阻塞点名且确定性排序
- **FR-015**: init 与 migrate MUST 在重复运行与 manifest 清理上保持一致且不回归：init `cleanup_obsolete_framework_assets` 成功后与 migrate `--apply` 后 MUST 维持 `_prune_stale_legacy_render_manifest` 的写入型清理行为（清理范围与保留谓词见 § 清理边界模型 的「保留/冲突项上报、reason 复用与闭集 owner」段）：仅清理 ① 目标路径经 `lstat` 严格不存在（`ENOENT`；其它 `lstat` 失败按非 stale 保守保留）且其 removed 产品 agent 目录前缀为真实目录（`lstat` 非 symlink）的合法 legacy 渲染条目（已存在目录/FIFO/设备/symlink/普通文件不是 stale，对应条目 MUST 保留；目录本身为 symlink 分支前缀下条目无论链接保留或已被 `unlink` 均零处置保留，MUST NOT 被清理或改写）与 ② 非法 manifest 键中其 POSIX `/` 词法规范化不能在工作区内形成既存路径（无法规范化、越出工作区或目标不存在）的条目；非法 manifest 键经 POSIX `/` 词法规范化后指向工作区内既存路径（尤其其中恰为真实 removed 产品 agent 目录直接子项、受 FR-007 保护者）的条目 MUST 保留在 manifest 中（每轮继续走 `rejected:` / refuse 通道并维持 FR-007 靶向保护），使 FR-007 保护跨运行保持且重复运行幂等成立；该清理只改 manifest、MUST NOT 删除或改写任何目标文件，保留项对应 manifest 条目与非 legacy 路径条目 MUST NOT 被改写；写入型 manifest 清理 MUST 先于空祖先 prune 执行；重复运行 MUST 不产生新候选或新变更且保留项上报稳定；既有 `removed-command`、`removed-compat-symlink`、`removed-ignore-file`、`removed-rendered-agent` 与既有 obsolete kinds（`obsolete-skill-dir` 等）的处置、幂等与保留 reason 行为 MUST NOT 回归
- **FR-016**: 保留/冲突项 MUST 非阻塞点名且闭集表达：init 的 attention/preserved 报告与 migrate plan/receipt/notes MUST 为每个保留/冲突项输出 `path + reason`（reason 取自 § 保留原因（reason）封闭集），按 `(path, reason)` 确定性排序；上报复用既有通道与形态——init 每条 `"<path> (<reason>)"` 进入 `summary.preserved` 与终端输出，migrate 每条 `"legacy-preserved: <path> (<reason>)"` 进入 plan `notes` 与 receipt `notes`（不新增 receipt 字段）；指令别名内容不符复用 `digest-mismatch`，自定义/名称不符 slug 统一 `unregistered-agent-slug`；render manifest 非法键不属于该 reason 闭集，沿用既有 `rejected:` attention / refuse 通道，且其词法靶向的真实 removed 产品 agent 目录直接子项在无合法 manifest 条目时不进入候选谓词或其它形态保留谓词（含 `wrong-type` 与 `manifest-hash-mismatch`）、不产生保留项记录、不被删除或归档（同一直接子项若另有合法 manifest 条目命中，合法命中优先；FR-007）；保留项 MUST NOT 阻塞处置流程，MUST NOT 被删除或改写（render manifest 非法键 refuse 项不属保留项；含被保留非法键时 migrate `--apply` outcome 维持 `blocked`（exit 3）由 FR-014 限定，非保留项所致）；用户内容（自定义 agent slug、手改 rendered agent、内容不符的 ignore/alias、非空目录、活动工具目录、用户设置）MUST 零触碰；保留项对应 manifest 条目 MUST NOT 被改写，目录 symlink 分支前缀 manifest 条目按零处置保留在 manifest
- **FR-017**: 138 FR-005 的取代关系 MUST 被显式声明且范围受限：本规格 § 清理边界模型 → § 138 FR-005 取代边界 显式取代 `.specify/specs/138-agent-support-rebalance/requirements.md` FR-005 中「四类 legacy 候选仅 unlink、不删目录」的目录限制；138 FR-005 的其余语义（既有四类门控、`{path,kind}`/`{path,reason}` 闭集与排序、用户内容零触碰、init/migrate 同源、幂等、非阻塞点名）继续有效；既有 obsolete kinds（含 `obsolete-skill-dir` 目录删除与 `_migrate_store_prune_empty_dirs` 的 store 维度行为）语义 MUST 保持不变；138 的 requirements 文件为历史 dated 记录，MUST NOT 被改写
- **FR-018**: 闭集与封闭清单声明 MUST 可判定且单一来源：名册、摘要、命名模式、kind、reason 的运行期字面量 MUST 只在 `OBSOLETE-ASSET-REGISTRY` 授权区（仅测试钉住与本规格 dated snapshot 为合法重复）——现位于授权区外的 `_LEGACY_ASSET_KINDS` 在实施时 MUST 纳入该区，`kind`/`reason` 闭集常量与名册、摘要、命名模式同区定义（常量命名/分组归 plan）；MUST NOT 在其它运行期生产模块/脚本/模板/数据文件出现第二份清单（测试 guard pin 与规格 dated snapshot 除外）；凡声明「仅在某集合内变化」「其余不变」的包含性声明 MUST 按 `.specify/shared/guidelines/closed-set-claims.md` 给基线参照物、比较单元、允许差异集来源、补集断言与结构不变量，void 声明 MUST NOT 作为完成依据
- **FR-019**: 文档与契约同步 MUST 在下游实现阶段交付：plan 阶段 MUST 通过 Fact Impact Sweep 识别并列出受影响的契约、测试 pin 与文档（含升级/迁移文档，如适用）；implement 阶段 MUST 同趟更新受影响的契约/文档与测试 pin；docs-sync 评估结论 MUST 落入阶段证据；MUST NOT 新增常驻 instructions 顶层节；新增项目术语如出现 MUST 按 `.specify/shared/workflow/glossary.md` 协议处理
- **FR-020**: 测试与守卫义务 MUST 按 Test-First 覆盖全部新谓词：下游实现 MUST 先写/更新测试（宪法 IV），覆盖 FR-004…FR-016 的每一项正例、反例、优先级、幂等、dry-run 零写入、archive 可恢复、用户内容零触碰与 prune 边界；测试执行唯一入口 MUST 为 `.specify/scripts/bash/run-tests.sh`（定向单元/小集按 `--serial` / `--workers 4` 约定；requirements 阶段不跑测试套件且严禁 `--full`；implement 阶段仅 T001 起点全量 baseline 槽位恰一次 `--full`，其余非槽位调用严禁（closure 全量槽位在 review 通过后由驱动/独立校验单元执行，不属 implement））；既有断言 MUST NOT 被删除/跳过/放宽，仅当闭集扩展或 FR-017 取代关系确需重钉时更新 pin（如既有 legacy 清理测试的「容器目录保留」断言改为按 prune 规则断言空祖先/空产品根移除，用户内容零触碰与保留项断言保持不变）；新增守卫 MUST 具备转红能力并留下验证记录（如变异演练/red-first）；requirements 阶段证据 E3 MUST 记 `not-run-docs-only`
- **FR-021**: requirements 阶段范围边界 MUST 成立：本阶段只落规格、检查清单、生命周期载体与阶段证据，MUST NOT 修改 `src/`、`templates/`、`scripts/`、`skills/`、`tests/` 或任何实现代码/模板/脚本/技能/测试；历史 dated 记录（既有 `.specify/specs/` 档案、`.specify/archive/`、`.specify/history/`、`.specify/session/`、`.specify/knowledge/`、`.specify/feedback/` 既有条目、`docs/reference/history/` 与只读状态脊）MUST NOT 被改写；唯一写工作区为本线 worktree，主仓 `/storage/project/cloud-native-ai/spec-kit` 为禁止写入路径；MUST NOT push、切分支或建删 worktree；MUST NOT 提交运行时缓存（gitignore-gate classify 先行）
- **FR-022**: 生命周期载体 MUST 正确落账：`.specify/features.md` MUST 新增 140 数据行（`Status: Draft`、Feature Details 指向 `.specify/features/140-legacy-cleanup-boundaries.md`、Spec Path 指向 `.specify/specs/140-legacy-cleanup-boundaries/requirements.md`、Last Updated 为 2026-12-25 本阶段记录），`.specify/features/140-legacy-cleanup-boundaries.md` MUST 新建且 `Status: Draft`，`**Total Features**` MUST 133 → 134 且表头 `**Last Updated**` 与数据行同趟编辑；其他既有特性行/详情/状态 MUST NOT 被改动（138/139 保持 Ready for Review、114 保持 Ready for Review、093 保持其既有状态）；`Related Feature` MUST 绑定 Feature 140 并记录宪法 VII feature reuse-first 裁决表与新建理由；requirements.md 的 `Status: Draft` 保持为 authoring annotation（非生命周期状态）
- **FR-023**: requirements 阶段确定性门与 wrap-up MUST 全部执行并留证据：`validate-requirements.py` MUST 0 error / 0 warning；`flow-class-check.py --action lookup --unit-id "spec:140-legacy-cleanup-boundaries"` MUST 在声明行写入后读取并复用（`execution` / `-` / `source=declaration`）；`pre-analyze-check.py --stage requirements --spec-dir .specify/specs/140-legacy-cleanup-boundaries --repo .` MUST pass；`decomposition-check.py --mode plan --requirements .specify/specs/140-legacy-cleanup-boundaries/requirements.md` MUST proceed；`overlap-check.py --spec-dir .specify/specs/140-legacy-cleanup-boundaries --repo .` MUST 记录落地；输出与 `requirements.jsonl`（E3 `not-run-docs-only` 六字段）MUST 落 `test-evidence/`；wrap-up MUST 包含 Run Determination / Exec Quant / Feedback Record / Threshold Notice（非阻塞、不外发）/ Token Reflection（不虚构数值）/ Docs Sync Eval / Close-out（含 gitignore-gate classify 与 `.specify/retention/closeout/` receipt），run_id `r20261225T072425Z-140a`、unit-id `skill:create-requirements`；提交 MUST 显式路径 `git add`、MUST NOT 使用 `git add -A`/`.`，按规定提交消息落地
- **FR-024**: 非目标与框架约束 MUST 保持：不新增运行时平台、调度器、第二套注册表/数据文件、数据库、服务、持久索引、评分系统或第三方运行依赖（宪法 IX）；不改变六个官方支持产品（`codex`、`qodercli`、`deepseek-harness`、`hermes`、`qoder`、`qoder-ide`）的行为或界面，不触碰 `.qoder/`、`.dsh/` 等活动工具目录与用户设置；不自动删除候选枚举之外的用户内容（按 § 空目录安全 prune 规则被移除的祖先空目录例外 carve-out 除外）；不联网、不引入外部事实；保持 Python `>=3.8` 与既有 CLI 参数语法兼容；不回溯改写历史 dated 记录（含 138 文件）；不弱化既有 obsolete cleanup 语义

### Key Entities *(include if requirement involves data)*

- **Legacy Candidate（遗留候选）**：可处置的框架自产遗留物记录 `{path, kind}`；`kind` 取七值封闭集（既有四类 + `removed-legacy-agent-symlink` / `removed-unregistered-agent-render` / `removed-compat-alias-file`）；按 `(path, kind)` 升序（FR-002、FR-003、FR-005…FR-011）。
- **Preserved Item（保留/冲突项）**：候选路径上未通过门控或非候选形态的记录 `{path, reason}`；`reason` 取五值封闭集；在 init attention/preserved 与 migrate plan/receipt/notes 非阻塞点名（FR-003、FR-007、FR-016）。
- **Framework Agent Template Roster（框架 Agent 模板名册）**：28 个历史/当前模板 slug 的封闭集合；运行期 owner 为 `OBSOLETE-ASSET-REGISTRY` 授权区常量，来源为 `.specify/agents/templates/*.agent.md` 全历史并集；仅用于未登记渲染文件归属判定（FR-004、FR-006）。
- **Retired Ignore Digest Set（退役 ignore 摘要集合）**：`.claudeignore` 历史两版摘要与 `.copilotignore` 历史两版摘要；钉在授权区并记录来源 commit；用于 `removed-ignore-file` 内容门控（FR-008、FR-009）。
- **Legacy Symlink Residue（旧式 symlink 分发残留）**：Feature 040 之前分发到 removed 产品 agent 目录的 symlink（目录本身或目录内条目），目标规范化后落在 `<project>/.specify/agents/` 内；只 unlink 链接不触碰目标；目录本身为 symlink 分支时其前缀 manifest 条目零处置（写入型 stale 清理跳过，条目保留）（FR-005）。
- **Compat Alias（兼容别名）**：七条既有精确目标 symlink 别名 + 四条指令别名普通文件形态内容门控 + 三组 skills 别名非 symlink 形态一律保留（FR-010、FR-011）。
- **Empty Directory Prune Record（空目录 prune 记录）**：因本次成功处置 legacy 候选而变空的祖先目录（真实目录、已空、位于 removed 产品根内）按全局去重祖先集合 D（深度降序、同深度路径字典序，每个目录评估一次）逐个评估并移除；项目根与归档目录永不移除（祖先段含 symlink 的目录不入 D、不评估；FR-012、FR-013）。
- **History Verification Record（历史核验记录）**：`test-evidence/history-verification.txt` 与复测记录 `test-evidence/analyze-repair-r1-count-recheck.txt`、来源路径复核 `test-evidence/analyze-repair-r4-roster-source-recheck.txt`，记录 28 项名册核验、9c5b 渲染命名与 manifest 读数、0d7519521 删除 75 条 manifest 条目（100 → 25；`--numstat` 5/305 为行数）、四摘要与来源 commit、旧 symlink 实现证据与当前代码锚点（FR-004、FR-008、FR-009、FR-017）。
- **Feature Carriers（生命周期载体）**：`.specify/features.md` 140 行（Draft）与 `.specify/features/140-legacy-cleanup-boundaries.md`（Draft），`Total Features` 134（FR-022）。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 框架可证明归属的 removed-product agent 残留可判定：在覆盖全部正反例的夹具中，正例候选（目录本身 symlink→`.specify/agents`、目录内无合法 manifest 条目且非非法 manifest 键词法靶向的 symlink/悬空 symlink→`.specify/agents` 内、manifest 哈希相符普通文件、三类目录中名册 slug 未登记普通文件）被正确分类为 `removed-legacy-agent-symlink` / `removed-rendered-agent` / `removed-unregistered-agent-render`，反例（目标在根外 symlink、manifest 命中项为 symlink（含指向 `.specify/agents` 内的 symlink）→ `wrong-type`、manifest 哈希不符且 slug 在名册内、自定义/instance slug、错误目录后缀、真实子目录）被保留并报 `symlink-target-mismatch` / `manifest-hash-mismatch` / `unregistered-agent-slug` / `wrong-type`，被非法 manifest 键经 POSIX `/` 词法规范化后靶向且无合法 manifest 条目的直接子项不进入候选/保留、不被删除或归档（非法键走 `rejected:`/refuse 通道）；漏判正例数 0、误分类数 0、用户文件/目录被删除数 0；symlink 目录分支零下降且其 manifest 条目零处置；记录按 `(path, kind)` / `(path, reason)` 升序 **Path**: final
- **SC-002**: ignore 文件摘要门控可判定：`.claudeignore` 历史两摘要（`a2320c30…`、`b3f7e23d…`）与 `.copilotignore` 历史两摘要（`c6e084bf…`、`d8649c3f…`）的普通文件夹具 100% 判为 `removed-ignore-file` 候选；内容不符普通文件 100% 保留报 `digest-mismatch`；symlink/目录形态 100% 保留报 `wrong-type`；四摘要字面量全部钉在 `OBSOLETE-ASSET-REGISTRY` 且来源 commit 记录在案，运行期其它模块中第二份摘要清单数 0 **Path**: final
- **SC-003**: 普通文件指令别名与 skills 别名边界可判定：四条指令别名普通文件且字节等于 `<project>/.specify/instructions.md` 时 100% 判为 `removed-compat-alias-file` 候选；字节不一致或参考文件缺失/不可读时 100% 保留报 `digest-mismatch`；目录形态 100% 保留报 `wrong-type`；三组 skills 别名的非 symlink 形态 100% 保留且内容零修改、报 `wrong-type`；既有七条 symlink 精确目标门控行为零回归 **Path**: final
- **SC-004**: 清理后空目录安全 prune 可判定：候选成功处置后，因本次处置而变空的祖先目录与空产品根（`.claude` / `.github` / `.opencode`）自底向上 100% 被移除（按全局去重祖先集合 D 评估且满足逐目录判据时 MUST 执行并成功移除，共享空祖先在其兄弟目录清空后仍被评估移除；`rmdir` 失败按停止语义保留目录）；项目根、非空目录、symlink、用户设置（如 `settings.local.json`）、用户文件、`.qoder/`、`.dsh/` 等活动工具目录、与候选祖先无关的既有空目录、`.specify/archive/migrate/<run-id>/` 归档目录 100% 保留；越界删除数 0；`rmdir` 失败不导致强制递归删除；祖先段为 symlink 的路径不进入 D、不评估、零删除 **Path**: final
- **SC-005**: 同源决策、dry-run 零写入、archive-first 与幂等可判定：同一夹具上 init cleanup 与 migrate planner 的候选 `{path,kind}` 集合逐项相等（差异数 0）；migrate 对多 detected surfaces 去重后重复候选数 0；migrate dry-run 前后文件系统快照零差异且零 prune；apply 后每个归档件存在于 `.specify/archive/migrate/<run-id>/` 且 receipt 记录可复算 recover 路径、原位已删除；重复运行 init/migrate 无候选、无文件系统变化；无 refused/blocked/failed 项的已收敛工作区重复运行退出成功，含被保留的非法 manifest 键 refuse 项时 migrate `--apply` 维持 `blocked`（exit 3）且 refuse 与保留集合稳定（零变化幂等读数）；保留/冲突项在 init 与 migrate 报告中的 `(path,reason)` 集合相等且排序稳定 **Path**: final
- **SC-006**: 既有契约不回归且保留项非阻塞点名：既有 `removed-command`、七条 `removed-compat-symlink`、现行摘要 `removed-ignore-file`、manifest 匹配 `removed-rendered-agent` 与既有 obsolete kinds（`obsolete-skill-dir` 等）的既有契约测试全部通过（仅允许因闭集扩展或 138 FR-005 取代关系重钉 pin，既有断言删除/跳过/放宽数 0）；保留/冲突项以闭集 reason 在 init attention/preserved 与 migrate plan/receipt/notes 非阻塞点名，阻塞处置数 0、用户内容修改数 0；新增守卫具备转红能力并留有验证记录 **Path**: final
- **SC-007**: 138 FR-005 取代与单一来源闭集可判定：140 规格与下游契约显式声明取代「四类 legacy 候选仅 unlink 不删目录」限制且其余 138 语义继续有效；138 的 requirements 文件相对 base 逐字节一致（diff 0）；名册、摘要、命名模式、kind/reason 运行期字面量仅在 `OBSOLETE-ASSET-REGISTRY`（重复清单数 0，测试钉住与 dated snapshot 除外）；受影响契约/文档/测试 pin 同趟更新，docs-sync 评估结论有记录 **Path**: final
- **SC-008**: requirements 阶段确定性与委托保真可判定：`**Input**` window payload 与原文逐字节相等（100 字符 / 202 UTF-8 字节 / SHA-256 `94348a6962325f37e7feb7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf`，复算见 `test-evidence/verbatim-check.txt`）；`validate-requirements.py` 0 error / 0 warning；`flow-class-check.py --action lookup` 得 `execution` / `-` / `source=declaration`；`pre-analyze-check.py --stage requirements` decision=pass；`decomposition-check.py --mode plan` decision=proceed；`overlap-check.py` 输出落地；`requirements.jsonl` 含 E3 `not-run-docs-only` 六字段与 wrap-up 记录齐全（run_id `r20261225T072425Z-140a`） **Path**: supporting
- **SC-009**: 生命周期载体与阶段边界（包含式声明）：基线参照物为 base 提交 `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`；比较单元为仓库根相对路径变更集（`git diff --name-only <base>` ∪ `git ls-files --others --exclude-standard`，逐路径归类）；允许差异集为机械可枚举类别：`.specify/specs/140-legacy-cleanup-boundaries/**`（规格、检查清单与阶段证据）、`.specify/features/140-legacy-cleanup-boundaries.md`、`.specify/features.md`（仅表头 `**Last Updated**` 行、140 数据行与 `**Total Features**` 计数）与本运行新增且路径或内容携带 run_id `r20261225T072425Z-140a` 的 wrap-up 记录文件（仅新增文件；基线已存在的 `.specify/session/`、`.specify/exec-quant/records/`、`.specify/feedback/`、`.specify/retention/closeout/` 条目归补集 MUST 逐字节不变）；集合之外 MUST 与基线逐字节一致（实现代码/模板/脚本/技能/测试与历史 dated 记录 diff 为 0）；集合之内 MUST 通过结构不变量：`.specify/features.md` 恰 134 数据行、`**Total Features**: 134`、140 行 `Status: Draft`、其它既有行与状态不变、requirements.md 为 `Status: Draft`、validator 0 error / 0 warning；未 push/切分支/建删 worktree；`PLAN-EDIT: none` **Path**: supporting
- **SC-010**: 历史与来源证据记录完整且零编造：`test-evidence/history-verification.txt` 记录并复核 28 个 slug 名册（与 brief 逐项相等）、9c5b6398f 三类目录各 25 文件与渲染命名、该树 manifest 对三目录 0 条目（28 条全属 `.qoder/agents/`）、四摘要及来源 commit、旧式 symlink 实现证据与当前代码锚点；`test-evidence/analyze-repair-r1-count-recheck.txt` 复测 `0d7519521` 删除 75 条 manifest 条目（100 → 25，`.claude/agents`/`.github/agents`/`.opencode/agents` 各 25 条；`--numstat` 5/305 为增删行数而非条目数）；`docs-sync-eval.txt` 记录本阶段文档同步结论；所有数字均有可复算来源，无编造或估算值 **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 新增/更新的遗留清理守卫测试夹具与断言输出（经 `.specify/scripts/bash/run-tests.sh` 运行，定向用 `--serial` / `--workers 4`）；候选/保留集合由决策函数在夹具目录读取后断言。
- **SC-002 Source**: 同上 ignore 夹具测试输出；摘要集合从 `OBSOLETE-ASSET-REGISTRY` 读取并与 `test-evidence/history-verification.txt` 的历史摘要比对；重复清单搜索（授权区外命中计数）。
- **SC-003 Source**: 四条指令别名与三组 skills 别名夹具测试输出；参考文件 `<project>/.specify/instructions.md` 字节比较结果；七条 symlink 既有守卫输出。
- **SC-004 Source**: prune 夹具测试输出（运行前后目录树快照、`find`/`ls` 读数）；空目录移除清单与保留清单；`git status`/归档目录内容检查。
- **SC-005 Source**: init 与 migrate 决策集合比较脚本输出；migrate dry-run 前后文件系统快照 diff；apply 后归档目录与 receipt 内容；重复运行幂等测试输出；migrate 多表面去重断言。
- **SC-006 Source**: 既有契约与守卫测试运行输出（`tests/contract/test_legacy_asset_cleanup_contract.py`、`tests/contract/test_cleanup_obsolete_assets.py`、`tests/contract/test_migrate_engine_contract.py`、`tests/contract/test_migrate_distribution_assembly.py`、`tests/unit/test_migrate_planner.py` 等实际命中集）+ 新增守卫；保留项报告输出核对；变异/red-first 验证记录。
- **SC-007 Source**: 140 规格/下游契约文本检索；`git diff <base> -- .specify/specs/138-agent-support-rebalance/requirements.md` 为空；单一来源守卫输出；docs-sync 评估记录与镜像检查（如受影响）。
- **SC-008 Source**: `test-evidence/verbatim-check.txt`、`requirements-validator.txt`、`flow-class-lookup.txt`、`pre-analyze.txt`、`decomposition-plan.txt`、`overlap.txt`、`requirements.jsonl` 与 wrap-up 记录文件。
- **SC-009 Source**: `git diff --name-only 4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`、`git ls-files --others --exclude-standard`、`git status --short`；`.specify/features.md` 行数与内容核对；`.specify/features/140-legacy-cleanup-boundaries.md` 核对；历史路径 diff 检查。
- **SC-010 Source**: `test-evidence/history-verification.txt` 的复算命令输出（git 只读命令）；`test-evidence/docs-sync-eval.txt`；本规格 § 现状锚点 引用的读数。

## Assumptions

- **A-01（Flow Class 判定理由）**：本特性的主交付物是 `specify init` / `specify migrate` 的遗留清理决策与处置行为（候选/保留集合、文件/目录/归档结果、幂等与 receipt 均为机器可观测面），其缺陷在运行行为、生成物/目录状态或下游测试复算面暴露；验收 oracle 是行为/复算面（`behavior-oracle`），故按 `.specify/shared/definitions/flow-class-definitions.md` 判为 `execution`；`Flow Type` 对执行类无意义，写 `-`。
- **A-02**：固定身份 140 / slug `legacy-cleanup-boundaries` 来自 brief；活 worktree 分支已为 140，直接运行 `create-new-requirements.sh` 会把编号推到 141 并尝试切分支，故在无 `.git` 的 gitignored 沙箱视图（最大 specs 编号 139）运行同一脚本得到 `BRANCH_NAME=140-legacy-cleanup-boundaries` / `FEATURE_NUM=140`，未切分支未建分支（读数见 `test-evidence/scaffold.txt`）。
- **A-03**：28 项名册是 2026-12-25 对 `.specify/agents/templates/*.agent.md` 全历史并集的 dated 核验快照；运行期唯一 owner 是 `OBSOLETE-ASSET-REGISTRY` 授权区常量，本规格列表是日期化记录而非第二份运行期名册。
- **A-04**：`.claudeignore` 与 `.copilotignore` 的历史摘要集合按全历史 blob 枚举取全部不同摘要（各恰 2 个），无其它历史版本；来源 commit 与字节数记入证据；若未来发现遗漏历史版本，按新特性/明确变更扩展并保留本 dated 记录。
- **A-05**：symlink 目标规范化采用纯词法规范化（绝对路径按 POSIX `normpath` 折叠 `.`、`..` 与重复 `/`；相对路径相对链接父目录拼接后 `abspath`+`normpath`；悬空链接按文本同样判定），不做 `realpath`、不要求目标存在；项目根与 `<project>/.specify/agents` 前缀按给定工作区路径同法计算；`..` 按词法折叠，越出项目根即不属其内；目标「落在 `<project>/.specify/agents/` 内」定义为规范化路径等于 `<project>/.specify/agents` 或按路径段边界以其为前缀（同前缀兄弟目录如 `<project>/.specify/agents-other` 不属其内）。这与既有 `_normalised_link_destination` 语义一致。祖先路径安全谓词（§ 记录形态与排序）为独立全局门控：只做 `lstat` 祖先段真实目录检查，不改变本词法规范化规则。
- **A-06**：removed 产品 agent 目录本身为 symlink 时，该目录 symlink 是唯一判定对象；不下降枚举、不把其下 manifest 条目当候选，避免穿过 symlink 删除 `.specify/agents/` 目标文件；其前缀 manifest 条目零处置（不删除/改写目标文件与 manifest 条目；写入型 stale 清理跳过该前缀条目，无论链接保留或已被 `unlink`）；本分支仅豁免目标目录自身末段，祖先段（如 `.claude`）为 symlink 时按全局祖先路径安全谓词零判定、零触碰。
- **A-07**：空目录 prune 仅作用于成功处置集合 S（init 实际成功移除的 legacy 候选；migrate `--apply` 中 `status=done` 的 legacy `migration-residue` archive 条目）的全部严格祖先构成的去重目录集合 D（工作区相对路径，排除项目根），在处置阶段结束后按深度降序（同深度按路径字典序）全局排序并对 D 中每个目录恰好评估一次（全局去重集合一次排序、非按候选祖先链分别遍历的「试过即弃」语义；共享祖先在全部更深祖先评估完成后才被评估）；单个目录遇 `rmdir` 失败或非空/symlink 只跳过该目录并保留，不影响 D 中其它目录；可越过并移除 removed 产品根（`.claude` / `.github` / `.opencode` 含其本身），项目根永不在 D 内且永不移除；根级候选父目录为项目根不进入 D、不触发 prune；既有 `obsolete-skill-file` 的有界 prune 与 store 维度 prune 属既有行为、不归本规则。D 生成与评估 MUST 应用祖先路径安全谓词：任一祖先段为 symlink（或非真实目录）的目录不入 D、不评估；写入型 manifest 清理 MUST 先于空祖先 prune 执行。
- **A-08**：指令别名普通文件内容门控以 `<project>/.specify/instructions.md` 为参考，参考 MUST 为 lstat 普通文件且可读（非 symlink/非目录）；比较为全量字节逐字节相等（无大小上限、不截断、不做编码/换行归一化、无最小长度门槛）；参考缺失/为 symlink/为目录/不可读或别名文件读取失败按无法建立内容相等处理，保留 `digest-mismatch`。参考文件与别名路径均 MUST 先通过祖先路径安全谓词：参考祖先段（`.specify`）含 symlink 时按参考无效保留 `digest-mismatch`，别名路径祖先段含 symlink 时零判定、零触碰。
- **A-09**：用户内容零触碰包含自定义 agent slug、手改 rendered agent、内容不符 ignore/alias、非空目录、`.qoder/`、`.dsh/`、`settings.local.json` 等用户设置；祖先段为 symlink 的路径（及其子树）零触碰；历史 dated 记录只读。
- **A-10**：requirements 阶段为文档型阶段（docs-only），不改实现代码/模板/脚本/技能/测试、不跑测试套件（E3 记 `not-run-docs-only`）、`PLAN-EDIT: none`；本阶段单单元执行（`requested=24` / `effective=1` / `effective_reason=single-unit`）。
- **A-11**：本阶段不联网、不引入外部事实；所有历史核验读数来自本 worktree 的本地 git 对象与代码只读检查；主仓状态脊仅只读引用。
- **A-12**：新增 kind 字面量 `removed-legacy-agent-symlink`、`removed-unregistered-agent-render`、`removed-compat-alias-file` 与新增 reason 字面量 `unregistered-agent-slug` 是作者按既有命名风格（`removed-*` / `*-mismatch` / `wrong-type`）作出的口径裁决；既有 kind/reason 字面量保持不变；kind 闭集维持七值、reason 闭集维持五值（指令别名内容不符复用 `digest-mismatch`，不另创 reason）；下游不得另创别名或近义串。
- **A-13**：140 对 138 FR-005 的取代仅限「仅 unlink、不删目录」限制；138 其余语义保持；138 文件只读不回改，取代声明只在 140 规格与下游 140 交付物中表达。
- **A-14**：Feature ID 与 spec 编号是不同命名空间；Feature 138/139/114 等既有行与详情不改动；140 为新建独立 Feature（reuse-first 裁决见 § Related Feature）。
- **A-15**：早期历史分发证据以 `5b3773f89^` 的旧 symlink 实现与 `9c5b6398f` 渲染树为准；`9c5b` 三类目录各 25 文件包含策略模板与非名册 instance 渲染（如 `dogfood-executor` / `framework-engineer`），后者按名册门控属保留项，不在本特性要求清理。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用 `EP-NNN` 见下一节，其最终复核以 plan 阶段 `plan.md` § Execution Premises 为准。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | 遗留清理决策与处置引擎（`OBSOLETE-ASSET-REGISTRY` 闭集字面量、`_enumerate_legacy_asset_decisions`、`plan_obsolete_framework_asset_removals`、init cleanup、migrate planner/apply/prune） | in-scope | 本特性 | 不适用（仓内代码交付） | — | 新旧候选与保留 reason 按 § 清理边界模型 可判定、同源去重、dry-run 零写入、archive-first、幂等、prune 边界与用户内容零触碰均经夹具与守卫验证（SC-001…SC-007） | FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015, FR-016, FR-017, FR-018 | EP-001, EP-002, EP-003 |
| RS-002 | 测试运行器与守卫执行面（`run-tests.sh`、pytest 既有环境） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（2026-12-25 只读实测）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 新增守卫与既有契约测试经唯一入口运行（`--serial` / `--workers 4`），无新增失败、转红能力已验证（SC-006） | FR-020 | EP-004, EP-005 |
| RS-003 | 文档与契约同步面（受影响契约、升级/迁移文档、测试 pin 与 docs-sync 记录） | in-scope | 本特性 | 不适用（仓内文档/契约交付） | — | 受影响契约/文档/测试 pin 同趟更新且 docs-sync 评估有记录（SC-007、SC-010） | FR-018, FR-019 | EP-004, EP-006 |
| RS-004 | CPython 与 git 只读环境（历史 blob 枚举、门禁脚本与证据复算） | signed-contract | CPython 上游 / git 上游；本仓既有环境只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（2026-12-25 只读实测）；git 只读本地对象 | `pyproject.toml` | 本阶段各门禁与历史核验命令离线可复算得到同一读数（SC-008、SC-010） | FR-001, FR-004, FR-008, FR-009, FR-023 | EP-002, EP-005 |

**不占 RS 行的 FR 及可判定的不适用理由**：FR-021（requirements 阶段范围与边界）是过程/治理约束，由 SC-009 承载；FR-022（生命周期载体）是文档/治理交付，由 SC-009 承载；FR-024（非目标与框架约束）是约束，由 SC-006/SC-009 承载。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（`Status` 封闭域 `verified` / `unverified` / `falsified`）。本节在 `requirements.md` 中声明本特性所站立的 `EP-NNN` 及其陈述；`Evidence` / `Status` / `Decision` 的最终复核以 plan 阶段 `plan.md` § Execution Premises 的测量为准。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 本线 worktree 处于固定 base `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`、起始工作树干净（`git status --porcelain` 0 行） | `test-evidence/dirty-file-baseline.txt`；`git rev-parse HEAD` | verified | — |
| EP-002 | 既有遗留清理引擎与锚点存在且在 base 可读（授权区 :791–:946、决策函数、init/migrate 入口、archive 与 manifest prune） | `test-evidence/history-verification.txt` 的当前代码锚点读数 | verified | — |
| EP-003 | 138 FR-005 四类 legacy 候选契约与既有 kind/reason 行为在 base 可用，可作为不回归基线 | `.specify/specs/138-agent-support-rebalance/requirements.md`；`src/specify_cli/__init__.py` 只读检查 | verified | — |
| EP-004 | 受影响契约、测试 pin 与文档可在当前仓库枚举并同趟更新；plan Fact Impact Sweep 能给出完整受影响集合 | 待 plan 阶段 Fact Impact Sweep 测量 | unverified | — |
| EP-005 | 门禁脚本、历史只读 git 命令与测试运行器可在当前环境离线执行并复算同一读数 | 本阶段 `validate-requirements` / `flow-class-check` 运行与 `test-evidence/history-verification.txt`；`.specify/scripts/bash/run-tests.sh` 存在 | verified | — |
| EP-006 | 历史 dated 记录与主仓状态脊在 requirements/plan/implement 期间保持只读且不被改写 | base 只读记录；`test-evidence/dirty-file-baseline.txt`；主仓隔离约束 | verified | — |

## Open Questions

- **Q-01**：受影响的契约/文档/测试 pin 的精确文件清单与新增守卫落点（例如新增独立契约测试文件或扩展既有 `tests/contract/test_legacy_asset_cleanup_contract.py`）尚未在 requirements 阶段枚举；**处置**：`deferred`，owner = plan 阶段 Fact Impact Sweep / Project Structure，timing = plan 落盘 `## Fact Impact Sweep` 与 `## Project Structure` 时；不阻断本规格定稿。
- **Q-02**：本特性新增 kind/reason 字面量是否需要在未来升级/迁移用户文档中给出逐项说明，取决于 plan 认定哪些文档承载遗留清理行为说明；**处置**：`deferred`，owner = plan 阶段文档影响评估与 implement 文档同步，timing = plan Fact Impact Sweep 与 docs-sync 评估时；不阻断本规格定稿。
- **clarify 复核（2026-12-25）**：Q-01、Q-02 均维持 `deferred`（plan-owned，owner 与 timing 如上）；clarify 阶段不预填 plan 交付面，授权区新常量的命名与分组等配置细节归 plan，不阻断本规格定稿。

## Architecture

以下为 requirement-level 上下文，仅陈述与 FR/SC 的关系，不定义或重复 FR/SC 条目；详细设计由 plan 负责。

- **角色与边界**：框架维护者/贡献者维护闭集字面量与决策函数（FR-004、FR-008、FR-009、FR-018）；升级旧工作区的项目用户经 `specify init` 清理或 `specify migrate` 计划/应用接收候选处置与非阻塞点名（FR-014、FR-016、FR-022）；测试与守卫验证每个谓词和边界（FR-020、SC-001…SC-007）。
- **数据流**：工作区遗留物（removed 产品 agent 目录 symlink/渲染文件、`.claudeignore`、`.copilotignore`、四条指令别名、七条 symlink 别名）→ 单一决策函数 `_enumerate_legacy_asset_decisions` / `plan_obsolete_framework_asset_removals` → `{path,kind}` 候选与 `{path,reason}` 保留项 → init 删除 / migrate dry-run 零写入 / migrate apply archive-first → legacy 处置后空祖先目录 prune（FR-002、FR-012…FR-016）。
- **约束**：字面量单一 owner 在 `OBSOLETE-ASSET-REGISTRY`，禁止运行期生产面第二份名册/摘要/清单（测试 guard pin 与 dated snapshot 除外；FR-004、FR-018）；用户内容零触碰与活动工具目录保留是硬边界（FR-011、FR-012、FR-016、FR-024）；138 FR-005 仅目录限制被取代（FR-017）；requirements 阶段零实现改动（FR-021、SC-009）。
- **验收面**：可判定的夹具集合、目录树快照、决策集合比较、receipt/归档可恢复性、测试守卫与单源检查构成机器可观测验收面（SC-001…SC-007），requirements 阶段门禁构成过程验收面（SC-008…SC-010）。

## Clarifications

### Session 2026-12-25

- Q: 未登记/旧式分发 removed-product agent 判定的剩余边界如何钉死（symlink 目标词法规范化的 `..`/跨出项目根/同前缀兄弟目录，目录 symlink 与目录内 symlink 的优先级，slug 模式大小写与后缀，以及 manifest 条目与名册候选并存时的优先级/reason）？ → A: 无人值守自裁决（依据既有 `_normalised_link_destination` / `_enumerate_legacy_asset_decisions` 语义与 brief §2.1）：规范化与比较纯词法（`abspath`+`normpath`、不做 `realpath`、不要求目标存在，项目根与前缀按给定工作区路径同法计算），`..` 按词法折叠，越出项目根即不属其内；「位于 `<project>/.specify/agents` 之下」按路径段边界判定（等于 `<project>/.specify/agents` 或其子路径计入，同前缀兄弟目录如 `<project>/.specify/agents-other` 不属其内 → `symlink-target-mismatch`）；目录本身为 symlink 优先且 MUST NOT 下降（其前缀下 manifest 条目不被考察/处置），目录内 symlink 仅在无 manifest 条目时判定；无 manifest 条目的普通文件按本目录模式精确大小写匹配、仅剥离规定后缀一次（`.claude/agents/` 与 `.opencode/agents/` 为 `.md`，`.github/agents/` 为 `.agent.md`；`.github/agents/<slug>.md` 不匹配）后以大小写敏感精确成员判定 slug 属于 28 项名册；manifest 条目优先于名册候选（哈希不符/缺失 SHA-256 → `manifest-hash-mismatch`，即使 slug 在名册内也不得改判；manifest 命中项为 symlink/非普通文件 → `wrong-type` 而不判 `removed-legacy-agent-symlink`）；自定义或名称不符 slug → `unregistered-agent-slug`（FR-005、FR-006、FR-007、SC-001 同步）；祖先路径安全谓词先于所有分支（任一祖先段为 symlink 的路径及子树零判定、零触碰、不下降；目录本身 symlink 分支仅豁免目标目录自身末段）；目录 symlink 前缀 manifest 条目零处置（写入型 stale 清理跳过该前缀条目，无论链接保留或已被 `unlink`）。
- Q: 清理后空目录 prune 的输入集合、执行时点、逐目录判据与失败语义如何钉死（含 init 与 migrate apply 是否同以「移除后变空」为唯一判据、dry-run 证据）？ → A: 无人值守自裁决（依据 brief §2.2 与 138 FR-005 取代边界）：成功处置集合 S 取本次运行实际成功处置的 legacy 候选路径——init 为实际成功 unlink 的 legacy 候选，migrate `--apply` 为本次 apply 中 `status=done` 的 legacy `migration-residue` archive 条目；在该次处置阶段结束后统一计算一次，对 S 去重并收集全部严格祖先生成去重祖先目录集合 D（工作区相对路径，排除项目根），按深度降序（同深度按路径字典序）全局排序并对 D 中每个目录恰好评估一次、不做其它扫描（全局去重集合一次排序、非按候选祖先链分别遍历的「试过即弃」语义：共享祖先深度较浅，必在全部更深祖先评估完成后才被评估，兄弟目录清空后空祖先随之移除）；「因本次操作而变空」等价于「位于 S 的严格祖先链上且此刻为空」（候选存在时任一严格祖先必非空），既有无关空目录永不在范围；逐目录判据为当前路径 `lstat` 真实目录（非 symlink）且 `rmdir` 成功（空目录原子检查）且位于 `.claude` / `.github` / `.opencode` removed 产品根之内（含产品根本身）；遇非空/symlink/`rmdir` 失败（权限/竞态）只跳过该目录并保留、不递归强制、不影响 D 中其它目录；产品根之上的下一父目录（项目根）不在范围内；处置失败/拒绝的候选不在 S 内；migrate dry-run 零写入且绝不 prune；归档目录在 `.specify/` 下永不受影响；既有 138 契约测试中仅「legacy 容器目录保留」断言按取代关系重钉，用户内容零触碰与保留项断言不变（FR-012、FR-013、FR-017、FR-020、SC-004、SC-005、SC-006 同步）；D 生成与评估应用祖先路径安全谓词（任一祖先段为 symlink/非真实目录的目录不入 D、不评估）；写入型 manifest 清理先于空祖先 prune 执行。
- Q: ignore 与兼容别名的内容/形态门控细节如何钉死（两 ignore 文件共用 kind 的摘要族边界、普通文件指令别名的参考文件形态与比较边界、skills 别名保留 reason）？ → A: 无人值守自裁决（依据 brief §2.3–§2.4 与全历史摘要核验）：`.claudeignore` 与 `.copilotignore` 各自只比对本路径族的退役摘要集合（各两摘要，不跨族匹配），共用 `removed-ignore-file` kind 并以 `{path, kind}` 的 path 区分，摘要集合与来源 commit 注释同钉 `OBSOLETE-ASSET-REGISTRY` 授权区；四条指令别名普通文件门控的参考 `<project>/.specify/instructions.md` MUST 为 lstat 普通文件且可读（非 symlink/非目录），比较为全量字节逐字节相等（无大小上限、不截断、不做编码/换行归一化、无最小长度门槛），参考缺失/为 symlink/为目录/不可读或别名读取失败 → 保留 `digest-mismatch`，别名目录/其它非普通非 symlink → `wrong-type`，symlink 分支优先且既有精确目标门控不变；三组 skills 别名的非 symlink 形态（普通文件/真实目录等）一律保留并报 `wrong-type`、内容零触碰且不下降（FR-008、FR-009、FR-010、FR-011、SC-002、SC-003 同步）；参考文件与别名路径均先通过祖先路径安全谓词（`.specify` 等祖先段为 symlink 时参考无效保留 `digest-mismatch`，别名路径零判定、零触碰）。
- Q: 保留/冲突项的 reason 闭合集归属、owner、排序与上报字段如何钉死（自定义 slug、别名内容不符是否新增 reason；init attention 与 migrate notes/receipt 的字段形态）？ → A: 无人值守自裁决（依据既有契约测试 `tests/contract/test_legacy_asset_cleanup_contract.py` 与同一决策函数排序）：reason 闭集维持五值（既有 `digest-mismatch` / `manifest-hash-mismatch` / `symlink-target-mismatch` / `wrong-type` + 新增 `unregistered-agent-slug`），指令别名内容不符复用 `digest-mismatch` 不另创 reason，自定义/名称不符 slug 统一用 `unregistered-agent-slug`；`kind`/`reason` 闭集字面量与名册、摘要、模式同归 `OBSOLETE-ASSET-REGISTRY` 授权区单一维护（现授权区外的 `_LEGACY_ASSET_KINDS` 在实施时纳入该区，`reason` 闭集常量同区定义，常量命名/分组归 plan）；保留项复用既有通道与形态：init 每条 `"<path> (<reason>)"` 进入 `summary.preserved` 与终端输出，migrate 每条 `"legacy-preserved: <path> (<reason>)"` 进入 plan `notes` 与 receipt `notes`（不新增 receipt 字段），两者均按 `(path, reason)` 升序且同一路径至多一条；render manifest 非法键不属该闭集，沿用既有 `rejected:` attention / refuse（`invalid-manifest-path`）通道且不计入保留计数（FR-003、FR-016、FR-018、SC-006 同步）。
- Q: clarify 阶段自身的变更边界、证据与门禁如何钉死（需求回写后的门禁复跑、E3 六字段与 `stage_base`、wrap-up 与提交纪律）？ → A: 无人值守自裁决（依据 clarify-artifact 技能与派发要求）：本阶段只改 `.specify/specs/140-legacy-cleanup-boundaries/requirements.md` 与 clarify 证据/wrap-up 记录，不改 plan-owned 文件、不跑测试套件（不 `--full`）、不写主仓/他线/状态脊、不 push/切分支/建删 worktree，`PLAN-EDIT: none`；`flow-class-check.py --action lookup --unit-id "spec:140-legacy-cleanup-boundaries"` 本阶段只读一次并复用（`execution` / `-` / `source=declaration`）；需求回写后复跑并留证 `validate-requirements.py`（0 error / 0 warning）、`pre-analyze-check.py --stage requirements`（pass）、`overlap-check.py --spec-dir .specify/specs/140-legacy-cleanup-boundaries --repo .`（必须 `decision=clear`）；`**Input**` 保持逐字（读数见 FR-001 / SC-008，复算入 `test-evidence/clarify-verbatim-check.txt`）；E3 `test-evidence/clarify.jsonl` 记 `not-run-docs-only` 六字段（`stage` / `row_type` / `status` / `selection_basis` / `changed_paths` / `evidence_ptr`，`stage_base` = 提交前 HEAD `8e67f49cf2a7942660bec348abdef580d6422a34`）；wrap-up 记录 Run Determination / Exec Quant / Feedback Record / Threshold Notice（非阻塞、不外发）/ Token Reflection（不虚构数值）/ Docs Sync Eval / Close-out（含 gitignore-gate classify 与 receipt）；并发读数 `requested=24` / `effective=1` / `effective_reason=single-unit`；Q-01、Q-02 维持 `deferred`（plan-owned）。

