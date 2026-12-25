# Implementation Plan: Legacy Cleanup Boundaries（遗留清理边界补齐）

**Branch**: `140-legacy-cleanup-boundaries` | **Date**: 2026-12-25 | **Spec**: `.specify/specs/140-legacy-cleanup-boundaries/requirements.md`
**Requirement → Feature**: `140-legacy-cleanup-boundaries` → Feature 140 Legacy Cleanup Boundaries（遗留清理边界补齐）
**Input**: Specification from `.specify/specs/140-legacy-cleanup-boundaries/requirements.md`
**Execution Record**: requested=24 / effective=1 / effective_reason=single-unit（plan 单执行体；同作者只读审计子代理不计写并发）

> **Concurrency obligation（执行义务，按指针抵达）**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This template restates none of their rules.

## Summary

补齐 Feature 138 留下的 removed-product legacy 清理边界：在既有单一决策函数 `_enumerate_legacy_asset_decisions` / `plan_obsolete_framework_asset_removals` 中新增三类框架可证明归属候选——旧式 symlink 分发残留（目录本身或直接子 symlink 规范化落在 `<project>/.specify/agents/` 内，纯词法+路径段边界、目录 symlink 零下降）、未登记框架模板渲染文件（目录命名模式一次剥离 + 28-slug 全历史名册）、普通文件形态指令兼容别名（字节全等于 `<project>/.specify/instructions.md`）；把 `.claudeignore` 历史两版摘要与 `.copilotignore` 历史两版摘要按路径族门控纳入 `removed-ignore-file`；保留 reason 闭集扩展为五值（新增 `unregistered-agent-slug`）。成功处置 legacy 候选后，对成功处置集合 S 的全部严格祖先去重集合 D 做共享 helper 的安全空目录 prune（按深度降序/同深度路径字典序全局排序、每个目录恰好评估一次，共享祖先在全部更深祖先评估完成后才被评估；真实目录且为空、位于 `.claude`/`.github`/`.opencode` 产品根内时 MUST 移除，`rmdir` 失败按跳过语义保留，清到空产品根、项目根永不移除、单个目录失败跳过不影响 D 中其它目录）；该规则显式取代 Feature 138 FR-005 的「仅 unlink 不删目录」限制，其余 138 语义与既有 obsolete kinds 不变。全部字面量单一 owner 归位 `OBSOLETE-ASSET-REGISTRY` 授权区；init 与 migrate 同源、dry-run 零写入、apply archive-first、幂等、保留项闭集非阻塞点名、用户内容零触碰；全局祖先路径安全谓词（自工作区根起祖先段全为真实目录，任一祖先为 symlink 的路径及子树零判定/零触碰/不下降/不入 D）；目录 symlink 前缀 manifest 条目零处置（写入型 `_prune_stale_legacy_render_manifest` 跳过该前缀条目，范围 ① 以 `lstat` 严格 ENOENT 判定且清理先于空祖先 prune）；测试重钉 + 两个新守卫、migrate 参考页同步；不新增平台/注册表/数据文件/依赖。

## Technical Context

**Language/Version**: Python `>=3.8`（`pyproject.toml` 既有 `requires-python`；实测 Python 3.11.11）
**Primary Dependencies**: 无新增第三方依赖；既有 `typer`/`rich`/`httpx[socks]`/`platformdirs`/`readchar`/`truststore` 不变；仅使用标准库 `os`/`pathlib`/`hashlib`/`json`/`shutil` 与既有 CLI 代码
**Storage**: 文件系统 + 既有 render manifest（`.specify/agents/.render-manifest.json`）与 migrate archive/receipt（`.specify/archive/migrate/<run-id>/`、`.specify/migrate/receipts/<run-id>.json`）；无数据库/缓存/持久索引/第二注册表;字面量 owner 为 `src/specify_cli/__init__.py` 的 `OBSOLETE-ASSET-REGISTRY` 授权区
**Testing**: pytest 经唯一入口 `.specify/scripts/bash/run-tests.sh`（定向单文件 `--serial`、小集 `--workers 4`；`--full` 仅限框架两槽位预算：implement 起点 T001 的 baseline 槽位恰一次，closure 槽位在 review 通过后由驱动/独立校验单元执行且不属 implement 调用；任何非槽位调用严禁 `--full`）；plan 阶段为文档型（E3 `not-run-docs-only`）；实现阶段：2 个新契约守卫文件 + 2 个受影响测试文件修改（1 契约 + 1 feature-delivery 夹具；新增行为守卫含双键 manifest 夹具：同一直接子项同时有合法键与非法键，合法命中优先）；文档：1 参考页更新（`docs/reference/commands/migrate.md`）；其余命中 coincidental
**Target Platform**: POSIX/Linux 开发宿主；CLI 跨平台 Python 3.8+；不联网
**Project Type**: single（框架源 `src/specify_cli/__init__.py` + 同仓 `.specify/` 运行时投影，two hats）
**Performance Goals**: 无吞吐指标；确定性/幂等优先（候选与保留列表排序稳定、重复运行零变化、字节比较一次读取、prune O(ancestors)）
**Constraints**: 单一决策函数与单一授权区；纯词法 symlink 判定（无 `realpath`）；目录 symlink 零下降；祖先路径段全为真实目录（祖先 symlink 零穿越）；目录 symlink 前缀 manifest 条目零处置（含写入型 stale 清理跳过，范围 ① `lstat` ENOENT 且清理先于 prune）；prune 只碰 S 严格祖先且止于产品根；用户内容、活动工具目录、设置文件、归档目录、项目根零触碰；archive-first；dry-run 零写入；Python >=3.8；不新增 instructions 顶层节；历史 dated 记录（含 138）只读；不 push/切分支/建删 worktree
**Scale/Scope**: 24 FR / 10 SC / 36 条款 C-01…C-36 / 12 实体 E-01…E-12 / 16 不变量 I-01…I-16 / 20 校验规则 V-01…V-20 / 10 场景 S-1…S-10；代码变更集中 1 个模块、1 个参考页、2 新测试 + 2 测试文件修改、2 生命周期载体；EAS 18 成员

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Core Principles Compliance** (rendered from `.specify/constitution.md` v1.23.0, 26 principles in document order):

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | Specification-Driven Development (SDD) as Foundation | ✅ Pass | FR-001…FR-024 / SC-001…SC-010 全部追溯至 plan + `feature-ref.md` §3/§4 与 contracts C-01…C-36；`research.md` 实测支撑 |
| II | Feature-Centric Development | ✅ Pass | Feature 140 两载体同趟 `Draft → Planned`、`Total Features` 保持 134、他行不动（C-34） |
| III | Intent-Driven Development | ✅ Pass | 6 条承重决策 T-001…T-006 按 decision-tension owner 记录反题、双极约束、二值判别证据、代价与重开条件 |
| IV | Test-First & Contract-Driven Implementation | ✅ Pass | 36 条款先行；C-30/C-31 规定先红后绿、新守卫转红能力、既有断言不删不放宽；实现阶段定向经 run-tests.sh |
| V | AI Agent Integration Standards | ✅ Pass | 不改变六官方支持产品行为/支持集；legacy 判定独立于 `ai_assistant`；移除产品路径只作清理目标（C-24/C-36） |
| VI | Continuous Quality & Observability | ✅ Pass | 单源常量/守卫/变异演练；保留项闭集非阻塞点名；文档同步 migrate 参考页；无 `.bak`、根因修复落决策函数与共享 helper（C-20/C-28/C-32） |
| VII | Specification-Plan-Task-Implementation Workflow | ✅ Pass | 本阶段止于 Planned（C-34）；E3 `not-run-docs-only`；需求复用裁决沿 requirements § Related Feature |
| VIII | Code as the Single Source of Truth | ✅ Pass | 现状以当前 HEAD 源码/测试/文档只读实测（research M-01…M-16）；运行期字面量 owner 为代码授权区 |
| IX | Framework Scope Discipline (No Over-Engineering) | ✅ Pass | 零新平台/调度器/第二数据文件/数据库/服务/持久索引/依赖；复用既有决策/清理/归档/上报引擎（C-36） |
| X | Documentation Naming & Location Conventions | ✅ Pass | 仅更新既有 `docs/reference/commands/migrate.md`；命名与位置遵循既有约定；无嵌套 README/全大写保留名冲突 |
| XI | Dogfooding (Self-Application) | ✅ Pass | 走自身 SDD 链；两顶帽子分清：框架源改 `src/` 与测试，仓库 `.specify/` 仅规格载体/证据；不手改镜像（C-32/C-33） |
| XII | Tool Reuse Over Ad-Hoc Generation | ✅ Pass | 复用既有 `_enumerate_legacy_asset_decisions`、`cleanup_obsolete_framework_assets`、`_migrate_archive_object`、`_prune_stale_legacy_render_manifest`、`run-tests.sh`；不新增脚本体系 |
| XIII | Better-Harness Orientation (Improvement North Star) | ✅ Pass | 强化 Change Validation（可判定闭集/单源守卫/回归保护）与 Reliable Delivery（archive-first/prune 边界）；不加评分系统 |
| XIV | One Source of Truth (Authority & Reference Discipline) | ✅ Pass | 全部清单字面量收归 `OBSOLETE-ASSET-REGISTRY` 授权区（C-02/C-28）；`_LEGACY_ASSET_KINDS` 迁入、其余派生；测试 literal pin 为合法重复 |
| XV | User-Facing Comprehension (No Jargon, With Context) | ✅ Pass | 保留项上报沿用可读行形态 `path (reason)` / `legacy-preserved: ...`；migrate 参考页说明用户可感知行为；不暴露内部实现细节 |
| XVI | Fast Fail (Surface Load-Bearing Anomalies, Repair the Rest) | ✅ Pass | 记录并处置既有测试冲突（research M-14）与读取失败保守语义（C-26）；不静默；子代理派发注入 fast-fail 子句 |
| XVII | Directory Governance (Named, Documented, Ignored When Temporary) | ✅ Pass | 无新顶层目录；临时根 `.specify/.tmp/qs-140-*` 已忽略；spec/evidence 落既有 spec 子树 |
| XVIII | Grounded Naming | ✅ Pass | 新 kind/reason 沿用 requirements 已裁定命名（A-12）；常量名由 plan 依 sibling 风格（`_FRAMEWORK_AGENT_TEMPLATE_SLUGS` 等）并全引用一致 |
| XIX | Self-Explanatory Structure (不言自明) | ✅ Pass | 单一授权区汇集闭集与来源；保留项 reason 闭集让用户直接读懂保留原因；改动聚焦「清理边界补齐」一个维度 |
| XX | Efficient Test Execution (Concurrent by Default) | ✅ Pass | 定向测试经唯一入口 `--serial`/`--workers 4`；不缩选择/不跳过；plan 阶段 docs-only 不运行套件；测试预算遵循 efficiency-model §2.1 两槽位：implement 只消耗 T001 baseline 槽位恰一次 `--full`，closure 槽位由驱动在 review 通过后、合并前执行 |
| XXI | Script Interface Contract (Declared, Zero-Side-Effect) | ✅ Pass | 无新增/修改功能脚本；既有 CLI 入口与 `--help`/`--version` 语义不变（C-36） |
| XXII | Re-Anchoring (不忘初心 · 温故而知新) | ✅ Pass | 本 plan 入口重读规则/状态脊；plan 阶段每步按规则复核并记录 on-track；审计后复检 |
| XXIII | AI-Generated Code Review Policy | ✅ Pass | 变更由 AI 撰写，实现后按 `.specify/workflow/git.md` 的 AI review 流程；本阶段不落实现/不 push |
| XXIV | Surface Interface Classification (表面接口分类) | ✅ Pass | `specify migrate` 保持 external 人类入口、形态不变；不新增 human command/surface；保留项 notes 仅在既有通道出现 |
| XXV | Commission Fidelity (委托保真) | ✅ Pass | `requirements.md` `**Input**` 逐字保留（100 chars / 202 UTF-8 bytes / SHA-256 `94348a6962325f37e7feb7f0c47ba72ab3b13f629957539792fc6df1e98f1aaf`，C-33）；四项点名与两条口径约束逐项落 FR/条款 |
| XXVI | Gitignore Discipline (忽略纪律) | ✅ Pass | 新写入均为已跟踪 spec 子树/证据/载体；临时根用 `.specify/.tmp/`；提交前 `gitignore-gate.py classify`；无未忽略 scratch（C-33/C-35） |

**Gates Status**: ✅ 26 Pass + 0 Partial + 0 Fail；无无理由 Fail。

**Re-check after Phase 1**: 2026-12-25 — 设计产物（research M-01…M-16/R-01…R-12、data-model E-01…E-12/I-01…I-16/V-01…V-20、contracts 3 文件 C-01…C-36、quickstart S-1…S-10、feature-ref）落盘后复检同表 26 行：全部仍 Pass；XIV（单 owner）与 XVI（异常披露）以实测为准；Complexity Tracking 无违规行。

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository root. This section lists the field names and points at that file; it MUST NOT restate the criteria table, the rejection list or the threshold table.*

Fields: `decision`, `antithesis`, `binding_constraints` (with `pole_a` and `pole_b`), `discriminating_evidence`, `expected_sacrifice`, `revision_trigger`; record identifier `tension_id` (`T-NNN`).

### T-001 — 闭集常量单一授权区 + 单一决策函数，而不是按关注点拆分常量文件与独立判定器

- **decision**: 七类 kind、五类 reason、28-slug 名册、三条目录命名布局、两族 ignore 摘要、派生指令别名清单与三个产品根全部以常量形式收敛进 `src/specify_cli/__init__.py` 的 `OBSOLETE-ASSET-REGISTRY` 授权区，并且全部判定仍由单一 `_enumerate_legacy_asset_decisions` 产出（C-01/C-02/C-28）。
- **antithesis**: 把新名册/摘要/命名模式放在独立模块或数据文件（例如专门的 registry 模块或 JSON 配置），并把三类新增判定拆成各自独立的判定函数供 init/migrate 分别调用；当单一文件已过载、团队希望按边界分文件管理且可独立单元测试时它更优——模块边界更清晰、合并冲突面更小。
- **binding_constraints**:
  - pole_a: 宪法 XIV 与 requirements FR-002/FR-004/FR-018 要求所有清单字面量只在唯一 sanctioned 授权区、决策只有一处实现；已有 guardrail 测试把 `OBSOLETE-ASSET-REGISTRY` 区间视为唯一合法位置。
  - pole_b: 变更应保持模块边界清晰、改动局部化：新增名册/摘要/判定宜放在独立模块或数据文件按关注点演进，避免单文件继续膨胀与每处修改触发全局回归。
- **discriminating_evidence**: 运行单源守卫测试：选定方案下运行期生产面授权区外零命中（测试 guard pin 与 dated snapshot 除外）、授权区内常量精确等于 requirements dated snapshot 且变异（在临时副本生产源码向区外注入第二份名册/摘要清单或删一 slug）转红；独立模块方案会让授权区外命中 ≥1 或需要放宽既有 guardrail 的 sanctioned 区域 → 结果二值（单源守卫通过且转红有效 / 单源被破坏）。
- **expected_sacrifice**: SC-007 Source ↓ 单一授权区与单函数让 `src/specify_cli/__init__.py` 继续膨胀、改动一处需回归全部 legacy 夹具，不能按关注点独立演进。
- **revision_trigger**: 若授权区所在函数复杂度被测量为阻塞性维护成本（例如连续两次评审指出无法安全修改），或仓库出现新的 sanctioned 注册表机制 → 重开评估拆分模块但保留单一 owner 与守卫（不得产生第二份清单）。

### T-002 — 旧式 agent symlink 纯词法判定且目录 symlink 零下降，而不是 realpath 跟随或按目标内容清理

- **decision**: 链接目标只用 `abspath`+`normpath` 纯词法规范化（绝对与相对目标同法：绝对路径经 `normpath` 折叠 `.`/`..`/重复 `/`，相对路径与链接父目录拼接后 `abspath`+`normpath`；不 `realpath`、不要求目标存在，悬空链接按链接文本判定），按路径段边界判定是否落在 `<project>/.specify/agents` 内；agent 目录本身是 symlink 时（仅当其祖先段均通过全局祖先路径安全谓词；`.claude` 等祖先为 symlink 时零判定/零触碰/不下降）把该链接作为唯一判定对象、绝不下降枚举内容；其前缀 manifest 条目零候选零处置（不当作候选、不入保留项、不删除或改写目标文件、不按候选规则考察；写入型 `_prune_stale_legacy_render_manifest` 跳过该前缀条目，无论链接保留或已 `unlink`，条目保留在 manifest）；stale 清理范围 ① 以 `lstat` 严格 ENOENT 且 removed 产品 agent 目录前缀为真实目录为界（已存在目录/FIFO/设备等不是 stale，保留项条目不动）；既有 `_preserved_fixture` 在 :163 写入 `.opencode/agents/gone.md` 陈旧条目前须先创建真实 `.opencode/agents/` 目录（使既有 :347 静默清理断言在 C-27 真实目录前缀语义下继续成立、断言不改），并新增前缀非真实目录（目录缺失或目录 symlink）时条目保守保留在 manifest 的反例（C-04/C-06/C-13/C-27）。
- **antithesis**: 用 `realpath` 解析到真实目标后按目标目录归属判定，或在目录为 symlink 时仍递归检查子项/按 manifest 清理目标侧文件；当目标侧存在嵌套符号链接链或挂载点差异、且用户希望「实际落在框架 agents 目录」的链接都能被识别时它更优——判定更贴近最终落点。
- **binding_constraints**:
  - pole_a: 词法确定性与安全边界优先：判定只用 `abspath`+`normpath` 且绝不穿过 symlink 下降或触碰目标；`..`/悬空/兄弟目录在词法层一次判清。
  - pole_b: 归属判定应对最终落点准确：经多级 symlink 链或挂载点最终落到 `.specify/agents` 内的旧式残留也应被识别为框架自产，否则残留无法收敛。
- **discriminating_evidence**: 夹具构造目录/子项 symlink 目标为绝对路径（含点段如 `/ws/x/../.specify/agents`）、相对 `../`、悬空、`.specify/agents-other`、指向项目外与含多级 symlink 链的路径：选定方案对落入词法前缀者判候选且仅 `unlink` 链接本身，对兄弟目录/项目外判 `symlink-target-mismatch`，目录 symlink + manifest 条目夹具中目标侧文件哈希/mtime 不变、manifest 条目零候选且在 init cleanup 与 migrate apply 的写入型 stale 清理后仍保留（链接保留与被 `unlink` 后各验一次）；祖先段 symlink（如 `.claude` 指向工作区内/外目录）夹具零候选/零保留/零删除/零改写/不下降/不入 D；目标为已存在目录/FIFO 的 manifest 命中项保留 `wrong-type` 且条目不被清理；既有 `_preserved_fixture` 先创建真实 `.opencode/agents/` 目录后 :347 仍断言 `.opencode/agents/gone.md` 条目被清理，另验证前缀缺失/目录 symlink 时 stale 条目保守保留；realpath 方案会把指向 `agents-other` 经链解析到 `.specify/agents` 的情形误判或反向漏判，或下降触碰目标。结果二值（纯词法分类全对且目标零触碰 / 出现误判或目标被删）。
- **expected_sacrifice**: SC-001 Source ↓ 经由间接 symlink 链最终落到 `.specify/agents`、但词法文本不落在其内的残留不会被自动识别，需要用户手工清理；纯词法判定对路径拼接边界更敏感。
- **revision_trigger**: 若真实升级夹具中大量框架自产旧式 symlink 采用间接链且被保留到不可接受，或用户明确要求跟随链判定 → 新建 dated 证据并重开 clarify 修订归属判据（仍须保持目标零删除与目录 symlink 不下降）。

### T-003 — 空祖先 prune 由 S 去重祖先集合 + 共享 helper 实现，而不是递归清扫或完全不 prune

- **decision**: 新增共享 helper `_prune_legacy_empty_ancestors(project_path, disposed_paths)`；输入集合 S 只含本次成功处置的 legacy 候选路径，将其全部严格祖先去重构成目录集合 D（排除项目根），按深度降序/路径字典序全局排序、D 中每个目录恰好评估一次（全局去重集合一次排序，非按候选祖先链分别遍历的「试过即弃」；共享祖先在全部更深祖先评估完成后才被评估），D 生成与评估 MUST 过滤任一祖先段为 symlink（或非真实目录）的目录（不入 D、不评估；防御竞态），写入型 `_prune_stale_legacy_render_manifest` 清理先于 helper 执行，仅真实目录且为空、首段属于 `.claude`/`.github`/`.opencode` 的路径 MUST 被移除（含空产品根；`rmdir` 失败按跳过语义保留），单个目录失败不影响 D 中其它目录、不递归强制（C-17/C-18/C-19；legacy kind 处置 unlink-only 限定不含此祖先空目录 prune carve-out）。
- **antithesis**: 处置后按 removed 产品根递归清扫所有空目录（或在 `.claude/`/`.github/`/`.opencode/` 下 `find -empty -delete` 式清理），或完全不 prune 仅保留 138 现状；当用户希望一次回收所有历史空目录且认为产品根下空目录均属框架时递归清扫更简单彻底，而完全不 prune 最保守。
- **binding_constraints**:
  - pole_a: 升级后目录状态应完全收敛：removed 产品根下所有空目录（含历史遗留、非本次产生的空目录）都应被回收，避免目录噪声长期残留。
  - pole_b: 删除范围必须可由本次处置证据链证明最小：只碰本次成功处置集合 S 的严格祖先，不扫描/不删除 S 链之外任何空目录，活动目录/用户设置/项目根永不动。
- **discriminating_evidence**: 夹具含仅由候选填充的 `.claude/commands`、`.github/prompts`、`.opencode/command` + 一个预先存在的无关空目录 + `.claude/settings.local.json` + `.qoder/`/`.dsh/`：选定方案移除空祖先与空产品根、保留无关空目录与全部用户/活动/设置路径，`rmdir` 失败夹具以 monkeypatch `os.rmdir` 对目标祖先注入 `OSError`（POSIX 权限取决于父目录；不依赖目标目录自身只读）保留目录且 D 中其它目录继续评估；祖先段为 symlink 的目录不入 D、不评估；写入型 manifest 清理先于 prune（目录 symlink 前缀条目保留、真实目录 stale 条目清理）；递归清扫方案会删除无关空目录而判红，完全不 prune 方案会让空产品根存在而判红。结果二值（仅 S 祖先链为空者被删 / 多删或漏删）。
- **expected_sacrifice**: SC-004 Source ↓ 处置前已存在但不在本次 S 祖先链上的空目录不会顺带回收，用户若要清理需另行处理；prune 不能作为通用空目录清理器使用。
- **revision_trigger**: 若实测出现大量「旧版本已删文件但空目录长期残留、且不在 S 链上」导致升级后目录噪声不可接受 → 经 dated 证据与用户裁定重开，评估显式授权的独立清理入口（不得把全局扫描静默并入 init/migrate）。

### T-004 — 指令别名普通文件采用全量字节相等 + ignore 按路径族双摘要集合，而不是哈希参考/前缀/跨族共享集合

- **decision**: `.claudeignore` 与 `.copilotignore` 各自只比对本路径族两摘要（不跨族、共用一个 kind 由 path 区分），读取失败按 `digest-mismatch`；四条指令别名普通文件以 `<project>/.specify/instructions.md`（须 lstat 普通文件可读）做全量逐字节相等比较，无大小上限、不截断、不做换行/编码归一化，参考无效或读取失败保留 `digest-mismatch`（C-08/C-10/C-26）。
- **antithesis**: 用 `instructions.md` 的 SHA-256 与别名文件哈希比较（或只比较去空白的语义文本/截断前 N KB），ignore 摘要也可合并成一个集合做单次成员判定；当 instructions 文件很大或平台换行差异导致语义等价内容被保留时哈希/归一化比较更宽容、实现更省 IO。
- **binding_constraints**:
  - pole_a: 内容门控必须精确且成本可预测：按路径族比对固定摘要、按全量字节逐字节比较，不做语义归一化、截断或跨族匹配。
  - pole_b: 语义等价即应归属且大文件应高效处理：仅换行/格式差异的等价别名或等价 ignore 也应清理，用参考哈希或规范化比较省去整文件读取与误留。
- **discriminating_evidence**: 夹具分别放置：两族各两摘要普通文件、跨族摘要内容（`.claudeignore` 写入 `.copilotignore` 摘要文本）、内容仅多一个换行/空格的别名普通文件、超大（>1MB）但全等的别名文件、参考为 symlink/缺失/不可读、别名读取失败：选定方案下改换行/超大不等者保留、全等超大者候选、参考无效保留 `digest-mismatch`、跨族不匹配；哈希比较方案会把「仅换行不同」判为相等或需要额外归一化规则，跨族共享集合方案会把跨族摘要误判候选。结果二值（每例分类符合 C-08/C-10 / 出现误删或误留）。
- **expected_sacrifice**: SC-003 Source ↓ 全量字节比较会完整读取大 instructions 文件（每次枚举 4 次比较），且仅换行/格式差异的等价内容会被视为不一致而保留，用户需手工处理。
- **revision_trigger**: 若实测 instructions 文件高频超大造成可感知性能退化，或出现大量仅换行差异的框架别名被保留 → 经 dated 测量重开评估流式分块比较或显式规范化规则（不得放宽到忽略内容差异）。

### T-005 — 测试面扩展既有 legacy 契约 + 新增行为/单源两份守卫，而不是只改既有文件或单一巨测试

- **decision**: 修改 `tests/contract/test_legacy_asset_cleanup_contract.py`（闭集 pin 与受取代/新门控断言重钉）、扩展 `tests/fixtures/ai_tools_support.py`（夹具 helper），并新增 `tests/contract/test_legacy_cleanup_boundaries_contract.py`（新谓词矩阵/prune/同源/幂等/失败语义）与 `tests/contract/test_legacy_cleanup_single_source_guard_contract.py`（授权区单源 + 变异演练）（C-30/C-31）。
- **antithesis**: 只扩展既有 `test_legacy_asset_cleanup_contract.py`（单文件覆盖全部新行为与单源守卫），或为每个新谓词各建独立测试文件；当希望最小化文件数与维护面、或希望每谓词完全隔离运行时它更优——测试发现与定位更简单。
- **binding_constraints**:
  - pole_a: 测试文件面应保持最小并沿用既有 family 组织：尽量集中在既有 legacy 契约文件与少量 helper，降低收集时间与维护成本。
  - pole_b: 失败归因必须清晰、责任隔离：行为矩阵、单源漂移与变异演练应各有独立守卫面，便于 tasks/implement 逐项认领与定位。
- **discriminating_evidence**: 运行定向测试与变异演练：选定方案下既有契约重钉集中在 1 文件 5 处已知点（含 `_preserved_fixture` stale 条目真实目录前缀修正）、行为矩阵在独立文件逐条失败可定位、单源守卫在注入重复名册时唯一转红；单文件方案下守卫与行为失败混在同一模块难以区分且文件超千行；逐谓词拆文件会放大维护面且与既有 legacy 家庭惯例不符。结果二值（定向测试通过且变异演练转红 / 断言丢失或守卫无判别力）。
- **expected_sacrifice**: SC-006 Source ↓ 新增两份测试文件与夹具 helper 增加了维护面与收集时间，且需在两处同步更新闭集字面量 pin（测试字面量为合法重复）。
- **revision_trigger**: 若后续 legacy 清理相关守卫超过三个文件或夹具 helper 出现跨文件漂移 → 重开评估合并守卫文件或抽取共享 fixture 模块（不得删除转红演练）。

### T-006 — 外部行为文档只更新 migrate 命令参考页，而不是同步改升级教程、命令模板或新增 instructions 节

- **decision**: 仅更新 `docs/reference/commands/migrate.md`（说明 legacy 清理候选类别、空祖先 prune 与 `legacy-preserved` notes、138 FR-005 取代边界）并更新源码过时 docstring/注释；`templates/commands/migrate.md`、安装/升级教程与 `.specify/instructions.md` 不改（C-32）。
- **antithesis**: 同步更新 `docs/tutorials/installation.md` 升级说明、命令模板（并重生成副本）及在 instructions 增加常驻说明节；当希望用户在升级教程入口就能看到新清理行为、且命令模板自带完整行为叙述时它更优——发现路径更直接。
- **binding_constraints**:
  - pole_a: 文档应保持单一 owner 与薄投影：行为说明只留在 `specify migrate` 的参考页，命令模板与教程不复制细则，避免第二说明点漂移。
  - pole_b: 升级入口应可发现：用户在安装/升级教程入口就应看到新的自动清理与空目录 prune 行为，而不是必须翻到命令参考页。
- **discriminating_evidence**: 检索文档面：选定方案下行为说明只出现在 migrate 参考页 + 源码注释，`regen-command-copies.py --check` 维持 rc 0、`test_migrate_distribution_assembly.py` 既有 faces 断言通过；扩面方案会修改模板并要求副本重生成、或新增 instructions 顶层节触发 instructions 守卫/预算测试。结果二值（仅参考页变化且相关守卫保持绿 / 多面同步导致额外守卫或漂移）。
- **expected_sacrifice**: SC-007 Source ↓ 只看安装/升级教程的用户不会得知新的自动清理与 prune 行为，发现依赖命令参考页或 CLI 输出，文档可达性下降。
- **revision_trigger**: 若后续用户反馈或评审指出升级入口缺少说明导致行为误解，或仓库升级指南新增清理章节 → 经 dated 记录重开评估在教程添加指针（仍不复制细则、不加 instructions 常驻节）。

## Project Structure

### Documentation (this spec)

```text
.specify/specs/140-legacy-cleanup-boundaries/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output — M-01…M-16 / R-01…R-12
├── data-model.md        # Phase 1 output — E-01…E-12 / I-01…I-16 / V-01…V-20
├── quickstart.md        # Phase 1 output — S-1…S-10（逐例 route/前提/teardown）
├── contracts/           # Phase 1 output — 3 文件 C-01…C-36
├── feature-ref.md       # Phase 1 output — binding/mirror/FR→C/SC→证据/pinned-test/overlap/scope closure
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
├── verification.md      # Implementation output (/speckit.implement command)
├── checklists/          # requirements 阶段产出（requirements 质量清单）
├── checkpoints/         # 驱动阶段检查点记录
└── test-evidence/       # 阶段证据（gate 读数、Fact Impact Sweep、审计、E3 plan.jsonl、EAS 快照）
```

### Source Code (repository root)

```text
src/specify_cli/          # __init__.py：授权区常量归位 + 决策函数扩展 + 共享 prune helper + cleanup/migrate apply
docs/reference/commands/  # migrate.md：迁移清理边界、空 prune、legacy-preserved notes 说明
tests/contract/           # 既有 legacy 契约重钉 + 2 个新守卫契约测试
tests/fixtures/           # ai_tools_support.py：legacy 夹具 helper 扩展
.specify/features/        # 140 legacy-cleanup-boundaries 详情载体（Draft → Planned）
.specify/features.md      # 140 行 + Last Updated + Total Features 134
```

**Structure Decision**: 延续既有单模块 CLI 结构（`src/specify_cli/__init__.py`）与 `tests/contract/` 契约守卫惯例；不新建顶层目录、不新增运行时模块或数据文件。文档面只触既有 `docs/reference/commands/migrate.md`；规格面落既有 `.specify/specs/140-legacy-cleanup-boundaries/` 子树。

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies. This declaration MUST NOT be deferred to review or to implementation.*

**Declaration form**: standard

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| `.specify/specs/140-legacy-cleanup-boundaries/plan.md` | standard-spec-stage | create | 本文件（in-place 填充） |
| `.specify/specs/140-legacy-cleanup-boundaries/research.md` | standard-spec-stage | create | Phase 0 实测 M-01…M-16 / R-01…R-12 |
| `.specify/specs/140-legacy-cleanup-boundaries/data-model.md` | standard-spec-stage | create | E-01…E-12 / I-01…I-16 / V-01…V-20 |
| `.specify/specs/140-legacy-cleanup-boundaries/contracts/legacy-candidate-boundaries.contract.md` | standard-spec-stage | create | C-01…C-13 |
| `.specify/specs/140-legacy-cleanup-boundaries/contracts/legacy-disposal-and-prune.contract.md` | standard-spec-stage | create | C-14…C-27 |
| `.specify/specs/140-legacy-cleanup-boundaries/contracts/legacy-guards-and-sync.contract.md` | standard-spec-stage | create | C-28…C-36 |
| `.specify/specs/140-legacy-cleanup-boundaries/quickstart.md` | standard-spec-stage | create | S-1…S-10（逐例 route/前提/期望/teardown） |
| `.specify/specs/140-legacy-cleanup-boundaries/feature-ref.md` | standard-spec-stage | create | binding/mirror/FR→C/SC→证据/pinned-test/overlap/scope closure |
| `.specify/specs/140-legacy-cleanup-boundaries/tasks.md` | standard-spec-stage | create | tasks 阶段产出（本阶段不创建；EAS 标准成员） |
| `.specify/specs/140-legacy-cleanup-boundaries/verification.md` | standard-spec-stage | create | implement 阶段产出（本阶段不创建；EAS 标准成员） |
| `src/specify_cli/__init__.py` | feature-delivery | modify | 授权区常量归位、决策函数三类新候选/门控扩展、共享 prune helper、cleanup/migrate apply 接线、docstring/注释 |
| `docs/reference/commands/migrate.md` | feature-delivery | modify | legacy 清理候选、空祖先 prune、`legacy-preserved` notes、138 FR-005 取代边界 |
| `tests/fixtures/ai_tools_support.py` | feature-delivery | modify | legacy 夹具 helper：`.copilotignore`、agent 布局/名册、普通文件别名 |
| `tests/contract/test_legacy_asset_cleanup_contract.py` | pinned-test | modify | 闭集 pin 4→7/4→5、夹具扩展、受取代/新门控断言重钉（C-31） |
| `tests/contract/test_legacy_cleanup_boundaries_contract.py` | pinned-test | create | 新谓词矩阵/prune/同源/幂等/dry-run/archive-first 守卫 |
| `tests/contract/test_legacy_cleanup_single_source_guard_contract.py` | pinned-test | create | 授权区单源守卫 + 变异演练 |
| `.specify/features/140-legacy-cleanup-boundaries.md` | lifecycle-target | modify | Status `Draft → Planned` + Status Tracking plan 行 |
| `.specify/features.md` | lifecycle-target | modify | 140 行 Draft→Planned、Last Updated 同趟、Total Features 保持 134 |

**Lifecycle target**: present — Feature 140 的两载体（`.specify/features.md` 140 行 + `.specify/features/140-legacy-cleanup-boundaries.md`）按 `.specify/shared/workflow/feature-integration.md` 状态机同趟推进 `Draft → Planned`；`Total Features` 保持 134；其他既有行不改。

**Omitted standard members**: none（10 个 standard-spec-stage 成员全部列出；`test-evidence/*` 为日期化阶段证据，不计入 EAS 交付成员）。

### Mirror Obligations *(mandatory when any changed file has mirrors or generated copies)*

**Baseline measured（2026-12-25，plan 起点）**：`python3 .specify/scripts/python/sync-mirrors.py --check` rc 0（6 对镜像 byte-identical + 6 projection ok）；`python3 scripts/python/regen-command-copies.py --check` 预期 rc 0（本特性不改命令模板，实施时以实测复核）。

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| `src/specify_cli/__init__.py` | 无镜像/无生成副本（不在任何 MIRROR_PAIR 中） | `sync-mirrors.py --check` 维持基线 rc 0，无 NEW drift |
| `docs/reference/commands/migrate.md` | 无镜像/无生成副本（命令参考页非 regen 产物；命令模板不改） | `regen-command-copies.py --check` 维持基线 rc 0；`test_migrate_distribution_assembly.py` 既有 faces 断言保持绿 |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here; this section MUST NOT be deferred to review or to implementation. A feature that changes no pinnable fact still lists its candidate fact classes with explicit zero-hit readings.*

**Record shape**: this section carries one instance of the fact-impact-sweep record; `data-model.md` E-12 defines the per-fact and per-hit field set (`C-35` owns gate evidence, not this shape). Do not define a second shape.

**Scope**: `tests/`（逐事实命令带 `--include=*.py` 过滤；F-5/F-7/F-11/F-12 按各自命令范围扫描 docs/templates/shared/skills/scripts 面；排除 `.git`、本 spec 目录、dated 记录 `.specify/specs/138-*` 与 `docs/reference/history`）。原始输出与计数见 `test-evidence/fact-impact-sweep.txt`。
**Reading**: hits — `affected: 3 unique paths / 8 fact classes`（unique paths: `tests/contract/test_legacy_asset_cleanup_contract.py`、`tests/fixtures/ai_tools_support.py`、`docs/reference/commands/migrate.md`；affected classes: F-1…F-6, F-11, F-12）

### F-1 — token: legacy 候选 kind 字面量（闭集 4 → 7）

- **pattern**: `removed-command|removed-compat-symlink|removed-ignore-file|removed-rendered-agent`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'removed-command|removed-compat-symlink|removed-ignore-file|removed-rendered-agent' tests/ --include='*.py'`
- **reading**: hits
- **hits**:
  - affected `tests/contract/test_legacy_asset_cleanup_contract.py`（29 行）— current: `LEGACY_KINDS` 4 值（:32–:37）、`_removal_fixture` 15 项仅覆盖旧四类、header docstring “four enumerated legacy candidate kinds” — expected re-pin: `LEGACY_KINDS` 7 值、fixture 增补 `removed-legacy-agent-symlink` / `removed-unregistered-agent-render` / `removed-compat-alias-file` 正例、docstring 改 seven
  - affected `tests/fixtures/ai_tools_support.py`（3 行，:200/:212/:277 帮助函数 docstring）— current: 仅含旧三类 helper 说明 — expected re-pin: 保留旧 helper 并新增三类新候选夹具 helper（`.copilotignore`、agent 目录/名册、普通文件别名）

- **note**: 新 kind 字面量（`removed-legacy-agent-symlink` 等）在 live 面零命中 → 见 F-7

### F-2 — token: 保留 reason 字面量（闭集 4 → 5）

- **pattern**: `digest-mismatch|manifest-hash-mismatch|symlink-target-mismatch|wrong-type`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'digest-mismatch|manifest-hash-mismatch|symlink-target-mismatch|wrong-type' tests/ --include='*.py'`
- **reading**: hits
- **hits**:
  - affected `tests/contract/test_legacy_asset_cleanup_contract.py`（17 行）— current: `PRESERVE_REASONS` 4 值（:38–:43）、`_preserved_fixture` 期望 `.claude/project_rules.md` → `wrong-type`（:180）— expected re-pin: `PRESERVE_REASONS` 5 值、`.claude/project_rules.md` 普通文件内容不符 → `digest-mismatch`、新增 `unregistered-agent-slug` 例（同一 `_preserved_fixture` 的 stale 条目夹具修正见 F-4/F-6）
  - coincidental `tests/contract/test_docs_evidence_gate.py` — reason: `wrong-type-note` / `wrong-type-kind` 为 docs evidence JSON 字段名，与 legacy reason 无关
  - coincidental `tests/contract/test_mieb_engine.py` — reason: 注释 "wrong-typed fields" 为通用英文短语
  - coincidental `tests/contract/test_structure_review_judgement.py` — reason: `digest-mismatch` 为 structure-review 引擎 finding code，与 legacy 无关
  - coincidental `tests/contract/test_structure_review_scenarios.py` — reason: 同上，场景名列表中的引擎 finding code
  - coincidental `tests/unit/test_docs_utils_obligation.py` — reason: `render-digest-mismatch` 为 docs render 状态码，与 legacy 无关

### F-3 — token: 退役 ignore 摘要、常量与夹具 helper

- **pattern**: `a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8|b3f7e23d845c38f47a4fc92b62ce5393a7f86e72b85048e624c096ac608cdb55|c6e084bf6a2e5959e86ccfd53adee5ad0376e2480743f5130ea3163247295590|d8649c3f2027ba42c66152d1a8b673db018c1e79971be72952274cf518ff8c04|_OBSOLETE_CLAUDEIGNORE_SHA256|RETIRED_CLAUDEIGNORE_CONTENT|legacy_claudeignore`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8|b3f7e23d845c38f47a4fc92b62ce5393a7f86e72b85048e624c096ac608cdb55|c6e084bf6a2e5959e86ccfd53adee5ad0376e2480743f5130ea3163247295590|d8649c3f2027ba42c66152d1a8b673db018c1e79971be72952274cf518ff8c04|_OBSOLETE_CLAUDEIGNORE_SHA256|RETIRED_CLAUDEIGNORE_CONTENT|legacy_claudeignore' tests/ --include='*.py'`
- **reading**: hits
- **hits**:
  - affected `tests/contract/test_legacy_asset_cleanup_contract.py`（5 行）— current: 仅钉旧摘要 `RETIRED_DIGEST = a2320c30…` 与 `.claudeignore` — expected re-pin: 增至两族四摘要 pin（新增 `.claudeignore` 历史初版与 `.copilotignore` 两版摘要）并覆盖跨族不匹配
  - affected `tests/fixtures/ai_tools_support.py`（7 行）— current: 仅 `RETIRED_CLAUDEIGNORE_SHA256`/`CONTENT` 与 `write_legacy_claudeignore` — expected re-pin: 保持既有常量不变，新增 copilotignore 内容/摘要与 agent/别名夹具 helper

- **note**: 两摘要字面量 `b3f7e23d…` / `c6e084bf…` / `d8649c3f…` 在 tests 中当前零命中 → 随 F-3 新夹具 pin 加入

### F-4 — token: legacy 决策 API 名称与同源消费点

- **pattern**: `plan_obsolete_framework_asset_removals|plan_obsolete_framework_asset_preservations|cleanup_obsolete_framework_assets|_migrate_obsolete_decisions|_prune_stale_legacy_render_manifest|_enumerate_legacy_asset_decisions`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'plan_obsolete_framework_asset_removals|plan_obsolete_framework_asset_preservations|cleanup_obsolete_framework_assets|_migrate_obsolete_decisions|_prune_stale_legacy_render_manifest|_enumerate_legacy_asset_decisions' tests/ --include='*.py'`
- **reading**: hits
- **hits**:
  - affected `tests/contract/test_legacy_asset_cleanup_contract.py`（19 行）— current: 四类候选集合与容器目录保留断言；`_preserved_fixture`（:137–:163）未创建 `.opencode/agents` 真实目录却在 :163 登记 `.opencode/agents/gone.md`，:347 断言该陈旧条目被静默清理 — expected re-pin: 按 C-01/C-31 扩展闭集与 prune 断言；`_preserved_fixture` 在 :163 前先创建真实 `.opencode/agents/` 目录使既有 :347 清理断言继续成立（不删/不放宽），并新增前缀非真实目录（目录缺失或目录 symlink）时 stale 条目保守保留在 manifest 的反例
  - coincidental `tests/contract/test_cleanup_obsolete_assets.py`（8 行）— reason: 既有 obsolete kinds 用例；其 legacy 用例保留 `my-custom.md` 使 `.claude/commands` 非空，prune 无变化
  - coincidental `tests/contract/test_migrate_engine_contract.py`（4 行）— reason: 同源等价断言针对 `build_legacy_project` 既有 obsolete 构造，不含 removed-product 候选
  - coincidental `tests/contract/test_qoder_family_render_contract.py`（3 行）— reason: 断言 `.qoder/` 零候选零触碰；prune 不触 `.qoder/`
  - coincidental `tests/contract/test_coaching_wiring_contract.py`（2 行）— reason: 只测 obsolete skill 目录清理，无 legacy 候选
  - coincidental `tests/integration/test_migrate_us3_crossversion.py`（1 行）— reason: 断言既有 obsolete 决策集合，扩展后仍一致

### F-5 — wording: “仅 unlink / 容器目录保留”断言

- **pattern**: `container director|only .unlink.|only unlink|without_deleting_dirs|directories stay|directory was wrongly deleted|不删目录|仅 .unlink.|不删除目录`
- **scope**: `tests/ docs/ templates/ shared/ skills/ scripts/`（`--include=*.py --include=*.md --include=*.sh --exclude-dir=138-agent-support-rebalance`）
- **command**: `grep -rnE 'container director|only .unlink.|only unlink|without_deleting_dirs|directories stay|directory was wrongly deleted|不删目录|仅 .unlink.|不删除目录' tests/ docs/ templates/ shared/ skills/ scripts/ --include='*.py' --include='*.md' --include='*.sh' --exclude-dir=138-agent-support-rebalance`
- **reading**: hits
- **hits**:
  - affected `tests/contract/test_legacy_asset_cleanup_contract.py`（:283/:297/:299）— current: `test_cleanup_removes_four_legacy_kinds_without_deleting_dirs_or_user_files` 断言 `.claude/commands`、`.github/prompts`、`.opencode/command` 均为目录 — expected re-pin: 仅空祖先/空产品根移除断言 + 仅剩用户内容的 `.claude/commands` 保留；用例改名并保留用户内容零触碰断言
  - coincidental `docs/reference/skills/memory.md:55` — reason: 描述 memory 系统无 shared container directory，与 legacy 清理无关

### F-6 — token: removed 产品 agent 目录路径

- **pattern**: `\.claude/agents|\.github/agents|\.opencode/agents`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE '\.claude/agents|\.github/agents|\.opencode/agents' tests/ --include='*.py'`
- **reading**: hits
- **hits**:
  - affected `tests/contract/test_legacy_asset_cleanup_contract.py`（32 行）— current: legacy 渲染夹具与期望列表，含 :163 `_preserved_fixture` 的 `.opencode/agents/gone.md` 陈旧条目登记（未创建真实 `.opencode/agents` 目录）与 :347 断言该条目被静默清理 — expected re-pin: 保留既有三类旧渲染用例并新增目录 symlink/未登记渲染/保留 slug 用例；`_preserved_fixture` 先创建真实 `.opencode/agents/` 目录以保留 :347 原断言，并新增前缀非真实目录（缺失/目录 symlink）保守保留反例
  - coincidental `tests/contract/test_agent_support_set_contract.py`（3 行，:946/:950/:954）— reason: repo dogfooding 的 removed_paths 存在性断言，方向为「不存在」，不受清理新增影响
  - coincidental `tests/unit/test_migrate_planner.py`（6 行，:325–:343）— reason: `_migrate_archive_target` 路径形状合法性断言，`.claude/agents/old.md` 仍为合法归档形状
  - coincidental `tests/integration/test_agents_creation.py`（4 行，:41–:65）— reason: 断言模板不直接指向 `.github/agents/`，与清理无关

### F-7 — token: 新增 kind/reason/常量名（预期零命中）

- **pattern**: `removed-legacy-agent-symlink|removed-unregistered-agent-render|removed-compat-alias-file|unregistered-agent-slug|_FRAMEWORK_AGENT_TEMPLATE_SLUGS|_OBSOLETE_IGNORE_SHA256|_LEGACY_PRESERVE_REASONS|_LEGACY_AGENT_DIR_LAYOUTS|_LEGACY_PRODUCT_ROOT_DIRS|_LEGACY_COMPAT_ALIAS_FILE_PATHS`
- **scope**: `tests/ src/ scripts/ templates/ shared/ skills/ docs/`（`--include=*.py --include=*.md --include=*.sh --include=*.yaml`）
- **command**: `grep -rnE 'removed-legacy-agent-symlink|removed-unregistered-agent-render|removed-compat-alias-file|unregistered-agent-slug|_FRAMEWORK_AGENT_TEMPLATE_SLUGS|_OBSOLETE_IGNORE_SHA256|_LEGACY_PRESERVE_REASONS|_LEGACY_AGENT_DIR_LAYOUTS|_LEGACY_PRODUCT_ROOT_DIRS|_LEGACY_COMPAT_ALIAS_FILE_PATHS' tests/ src/ scripts/ templates/ shared/ skills/ docs/ --include='*.py' --include='*.md' --include='*.sh' --include='*.yaml'`
- **reading**: no hits
- **hits**:
  - no hits（0 行）— 显式零命中读数：证明 live 面不存在既有第二份新字面量清单；本 spec 文档（`.specify/specs/140-*`）与 dated 138 记录不在该 scope 内

### F-8 — wording: `legacy-preserved` notes 形态

- **pattern**: `legacy-preserved`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'legacy-preserved' tests/ --include='*.py'`
- **reading**: hits
- **hits**:
  - coincidental `tests/contract/test_legacy_asset_cleanup_contract.py`（:512/:538/:566 三行）— reason: 既有 notes 形态断言（`legacy-preserved: <path> (<reason>)`）保持不变；新 reason/kind 由新增守卫覆盖，本行无需重钉

### F-9 — token: `OBSOLETE-ASSET-REGISTRY` 标记与 `_LEGACY_ASSET_KINDS`

- **pattern**: `OBSOLETE-ASSET-REGISTRY|_LEGACY_ASSET_KINDS`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rnE 'OBSOLETE-ASSET-REGISTRY|_LEGACY_ASSET_KINDS' tests/ --include='*.py'`
- **reading**: hits
- **hits**:
  - coincidental `tests/contract/test_coaching_wiring_contract.py`（4 行）— reason: 通用 sanctioned 区扫描，新常量位于区内合规
  - coincidental `tests/contract/test_no_organize_agents_refs.py`（2 行）— reason: 通用 sanctioned 区扫描，不限制区内新增
  - coincidental `tests/unit/test_sanitize_checks_mirror.py`（2 行）— reason: 合成 fixture 的 `-START/-END` 形态，与真实 registry 常量无关
  - coincidental `tests/unit/test_sanitize_checks_migration.py`（2 行）— reason: 同上合成 fixture
  - coincidental `tests/integration/test_zero_sdd_workflow_references.py`（2 行）— reason: 通用 sanctioned 区扫描
  - coincidental `tests/integration/test_sanitize_us2.py`（2 行）— reason: 合成 fixture 的区标记

### F-10 — count: `Total Features` 计数 pin

- **pattern**: `Total Features`
- **scope**: `tests/`（`--include=*.py`）
- **command**: `grep -rn 'Total Features' tests/ --include='*.py'`
- **reading**: hits
- **hits**:
  - coincidental `tests/contract/test_registry_completeness.py` — reason: 断言 header 计数 == 数据行数；状态推进不改行数（134）
  - coincidental `tests/contract/test_analyze_report_persistence.py` — reason: 读 frozen fixtures/历史副本的 header 正则
  - coincidental `tests/contract/test_anchor_layout_migrate.py` — reason: 合成 anchor merge 夹具的计数 2/3
  - coincidental `tests/integration/test_migrate_us2_safety.py` — reason: 合成迁移安全夹具的计数 2

### F-11 — wording: “four enumerated / four legacy” 文案

- **pattern**: `four (legacy|enumerated|removed-product)|四类 legacy`
- **scope**: `tests/ docs/`（`--include=*.py --include=*.md --exclude-dir=138-agent-support-rebalance --exclude-dir=history`）
- **command**: `grep -rniE 'four (legacy|enumerated|removed-product)|四类 legacy' tests/ docs/ --include='*.py' --include='*.md' --exclude-dir=138-agent-support-rebalance --exclude-dir=history`
- **reading**: hits
- **hits**:
  - affected `tests/contract/test_legacy_asset_cleanup_contract.py`（:3 header docstring、:352 注释）— current: “four enumerated legacy candidate kinds” / “four enumerated categories” — expected re-pin: “seven enumerated legacy candidate kinds” / “seven enumerated categories”，同步用例名

- **note**: dated 138 记录（不在 scope、判不改）：138 的 requirements/contracts 含 “四类” 表述，按只读纪律不动

### F-12 — wording: migrate 文档/模板的 legacy 清理叙述

- **pattern**: `obsolete residue|legacy|claudeignore|copilotignore|legacy-preserved`
- **scope**: `docs/reference/commands/migrate.md templates/commands/migrate.md tests/contract/test_migrate_distribution_assembly.py`
- **command**: `grep -rnE 'obsolete residue|legacy|claudeignore|copilotignore|legacy-preserved' docs/reference/commands/migrate.md templates/commands/migrate.md tests/contract/test_migrate_distribution_assembly.py`
- **reading**: hits
- **hits**:
  - affected `docs/reference/commands/migrate.md`（9 行：:6/:52/:58/:62–:66/:77）— current: 仅泛述 “obsolete residue is archived”，无 removed-product legacy 类别/prune/`legacy-preserved` 说明 — expected re-pin: 追加清理边界段落（候选类别、S 祖先 prune 到产品根、`legacy-preserved` notes、138 FR-005 取代指针），保持既有 options/outcome/receipt/archive faces 原文不变（feature-delivery 文档更新，非测试 pin）
  - coincidental `templates/commands/migrate.md`（0 命中）— reason: 薄投影模板无 legacy 细则，本特性不改模板、不触发副本重生成
  - coincidental `tests/contract/test_migrate_distribution_assembly.py`（0 命中）— reason: 测试只钉 required faces 字符串，不匹配上述词；新增段落不破坏断言

### Delivery-surface sweep（非测试面；补充全仓扫描）

| 面 | 命中 / 读数 | 分类与处置 |
|---|---|---|
| `src/specify_cli/__init__.py` | 授权区 :791–:946、`_LEGACY_ASSET_KINDS` :2267、`_enumerate_legacy_asset_decisions` :2370、cleanup :2560、`_migrate_*` :4066/:4080/:4444/:5238/:5721 等（见 research M-02） | affected — 本特性实现主面（迁入常量、扩展决策/cleanup/migrate apply、共享 prune helper、更新过时 docstring/注释） |
| `docs/reference/commands/migrate.md` | 9 行 legacy 叙述（F-12） | affected — 追加清理边界说明，保持既有 faces 不变 |
| `docs/reference/agents/templates-and-agents.md` | :177–:178 描述受支持工具 render 替换 legacy symlink | coincidental — 不同表面（受支持工具渲染），不改 |
| `docs/tutorials/installation.md` | 无 legacy 清理行为章节（0 命中） | coincidental — 不改（T-006 裁定，参考页为外部 owner） |
| `templates/commands/migrate.md`、`templates/` 其余 | 0 命中（模板薄投影） | 不改；无镜像/副本重生成 |
| `shared/`、`skills/`、`scripts/` | 0 命中（无本特性需改规则/脚本） | 不改；不新增 instructions 顶层节 |
| `.specify/features.md`、`.specify/features/140-legacy-cleanup-boundaries.md` | 140 行 Draft / Total Features 134 | affected — lifecycle-target 同趟 Draft → Planned |
| `test-evidence/` | 本阶段证据新增 | dated 记录（不入 EAS） |
| historical dated 记录 | `.specify/specs/138-agent-support-rebalance/**`（含 FR-005 原文）、`.specify/archive/**`、`.specify/history/**`、`docs/reference/history/**` 存在 | 只读不改；138 requirements 相对 base diff 为 0（C-21/C-33） |

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this skeleton carries the column set and nothing else.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | 本线 worktree 立于固定 base `4867a11a58f6f41f7b0cc8b83cf4bf19e0b1eb4c`，plan 起点 HEAD `c7704120d`，写入前仅多出 setup 复制之 `plan.md` 脚手架 | `git rev-parse HEAD`；`git status --porcelain`（1 行 `?? .../plan.md`）；`test-evidence/plan-measurements.txt` | verified | — |
| EP-002 | 既有遗留清理引擎与锚点（授权区、决策函数、cleanup、migrate 入口、archive、manifest prune）在当前 HEAD 可读 | `research.md` M-02（行号实测表）；`test-evidence/history-verification.txt` 当前代码锚点 | verified | — |
| EP-003 | Feature 138 FR-005 四类 legacy 契约与既有 kind/reason 行为在 base 可用，可作不回归基线；138 文件只读 | `.specify/specs/138-agent-support-rebalance/requirements.md`；`research.md` M-04/M-13 | verified | — |
| EP-004 | 受影响契约、测试 pin 与文档可在当前仓库枚举并同趟更新；Fact Impact Sweep 已给出完整受影响集合 | `plan.md` § Fact Impact Sweep（F-1…F-12，`affected: 3 unique paths / 8 fact classes`）；`test-evidence/fact-impact-sweep.txt` | verified | — |
| EP-005 | 门禁脚本、历史只读 git 命令与测试运行器可在当前环境离线执行并复算同一读数；plan 阶段不运行测试套件 | `research.md` M-01/M-09；`.specify/scripts/bash/run-tests.sh` 在位；`test-evidence/plan-gates.txt` | verified | — |
| EP-006 | 历史 dated 记录与主仓状态脊在 requirements/plan/implement 期间保持只读且不被改写 | base 只读记录；`test-evidence/dirty-file-baseline.txt`；主仓隔离约束；本阶段只读复核 | verified | — |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else.

**Dependency artifacts (declared, never implied)** — the checker reads only the paths in this block:

- `.specify/features/138-agent-support-rebalance.md`（前序特性详情；无 `## Deferred`）
- `.specify/specs/138-agent-support-rebalance/requirements.md`（FR-005 原文；只读）
- `.specify/specs/138-agent-support-rebalance/verification.md`（11 条状态行均 `pass`；`deferred_tasks=` 为空）

依赖集依据：Feature 138 是本特性的直接前序与 FR-005 取代对象（requirements § Related Feature）；114（驱动稳定性）与 139（效率回顾）与本职责无关，不纳入依赖集。三源抽取读数（2026-12-25）：138 详情无 `## Deferred` 条目；138 verification 11 条 `pass`、无 blocked/deferred/partial、`deferred_tasks=` 为空 → 抽取零行。

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| 1 | `(none)` | not-applicable | — | this-slice | declared dependency set yields zero blocked/deferred/partial records; 138 FR-005 的目录限制由本 spec C-21 显式取代，138 文件只读不改 |

## Complexity Tracking

N/A — Constitution Check 26 行全部 Pass，无违规需要理由化。

## Phase 1: Design Artifacts Summary

Backfilled after the artifacts landed on disk (2026-12-25; counts measured from written files and `clause_extract.py`):

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| Data model | [`data-model.md`](./data-model.md) | 12 entities（E-01…E-12）+ 16 invariants（I-01…I-16）+ 20 validation rules（V-01…V-20） |
| Contracts | [`contracts/`](./contracts/) | 3 files, 36 clauses（C-01…C-36 连续，`md-bold-closed`）：`legacy-candidate-boundaries` C-01…C-13（13）、`legacy-disposal-and-prune` C-14…C-27（14）、`legacy-guards-and-sync` C-28…C-36（9） |
| Quickstart | [`quickstart.md`](./quickstart.md) | 10 scenarios（S-1/S-9/S-10 route (a) 已执行；S-2…S-8 route (b) 逐例前提 + 契约测试钉住） |
| Feature reference | [`feature-ref.md`](./feature-ref.md) | binding + mirror（2 交付根）+ FR→clause 24 行 + SC→证据 10 行 + EAS 摘要 + pinned-test 影响面（2 modify + 2 create）+ 28 条 overlap 裁决 + scope closure |
| Research | [`research.md`](./research.md) | M-01…M-16 + R-01…R-12 |
| Evidence（dated） | `test-evidence/` | `plan-gates.txt` / `plan.jsonl` / `plan-audit.md` / `plan-measurements.txt` / `plan-docs-sync-eval.txt` / `fact-impact-sweep.txt` / `overlap-plan.json` / `eas-snapshot-34b3e367.txt` / `plan-gitignore-gate.txt` |
| Expected Artifact Set | `plan.md` | 18 members（standard 10 + feature-delivery 3 + pinned-test 3 + lifecycle-target 2），declaration form `standard`；完整清单见 § Expected Artifact Set 与 `test-evidence/eas-snapshot-34b3e367.txt` |

契约形态读数（2026-12-25，`clause_extract.py` 复算）：3 份契约均为 `md-bold-closed`，条款数 13 / 14 / 9 = 36，ID 连续 `C-01…C-36`（36 unique）；`validate-decision-tensions.py` 6 records；`pre-analyze-check.py --stage plan` 门读数见 `test-evidence/plan-gates.txt`。

## Success Criteria Acceptance Coverage

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| SC-001 | US1 场景 1 | `tests/contract/test_legacy_cleanup_boundaries_contract.py`（新增）：目录/子项 symlink 词法归属与不下降、manifest 优先级（含双键夹具：同一直接子项同时有合法 manifest 键与非法 manifest 键，合法命中优先；无合法条目时非法键靶向子项受保护且不删除/归档）、未登记渲染名册、自定义/错误后缀/slug 保留、排序互斥；祖先段 symlink 零触碰（零候选/零保留/零删除/不入 D）、目录 symlink 前缀 manifest 条目零处置（写入型 stale 清理后条目保留）、已存在目录/FIFO 命中项 `wrong-type` 保留且条目不清除；C-01, C-03, C-04, C-05, C-06, C-07, C-13, C-23, C-26, C-27 |
| SC-002 | US2 场景 1 | `tests/contract/test_legacy_cleanup_boundaries_contract.py`（新增）+ `test_legacy_cleanup_single_source_guard_contract.py`（摘要集合 pin）：两族四摘要、跨族不匹配、改内容/symlink/目录保留；C-02, C-08, C-24, C-26 |
| SC-003 | US2 场景 3 | `tests/contract/test_legacy_cleanup_boundaries_contract.py`（新增）：普通文件字节全等/不等/参考无效/目录/skills 非 symlink 保留、七条 symlink 不回归；C-09, C-10, C-11, C-23, C-24, C-26 |
| SC-004 | US3 场景 1 | `tests/contract/test_legacy_cleanup_boundaries_contract.py`（新增）：init/migrate prune 到产品根、非空/symlink/用户/活动目录/无关空目录/归档目录保留、`rmdir` 失败即停（S-5 夹具以 monkeypatch `os.rmdir` 注入确定性 `OSError`）；quickstart S-5；C-14, C-17, C-18, C-19, C-23, C-26 |
| SC-005 | US4 场景 1 | `tests/contract/test_legacy_cleanup_boundaries_contract.py`（新增）+ `test_legacy_asset_cleanup_contract.py`（重钉后）：同源集合相等、多 surface 去重、dry-run 零写入、apply archive-first/recover、幂等（含被保留非法键 refuse 项时 migrate `--apply` 维持 `blocked`/exit 3、零变化且 refuse/保留集合稳定）、保留排序；C-01, C-14, C-15, C-16, C-17, C-19, C-20, C-25, C-26 |
| SC-006 | US4 场景 4 | `tests/contract/test_legacy_asset_cleanup_contract.py`（重钉后）+ `test_cleanup_obsolete_assets.py`、`test_migrate_engine_contract.py`、`test_migrate_planner.py`、`test_migrate_distribution_assembly.py`、`test_agent_support_set_contract.py`、`test_qoder_family_render_contract.py`（断言不改）+ 新守卫；C-01, C-05, C-09, C-11, C-12, C-14, C-15, C-16, C-20, C-22, C-23, C-24, C-27, C-30, C-31, C-36 |
| SC-007 | US5 场景 1 | `tests/contract/test_legacy_cleanup_single_source_guard_contract.py`（新增，单源 + 变异演练）+ `git diff 4867a11a5 -- .specify/specs/138-agent-support-rebalance/requirements.md` 为空 + `test-evidence/plan-docs-sync-eval.txt`（docs-sync 评估）；C-01, C-02, C-03, C-21, C-28, C-29, C-32, C-33 |
| SC-008 | US6 场景 1 | requirements 阶段证据：`test-evidence/verbatim-check.txt`（100/202/`94348a69…` 三项全等）、`requirements-validator.txt`（0/0）、`flow-class-lookup.txt`（execution/-/declaration）、`pre-analyze.txt`（pass）、`decomposition-plan.txt`（proceed）、`overlap.txt`、`requirements.jsonl`（E3 `not-run-docs-only` 六字段）与 requirements wrap-up 记录；C-35 |
| SC-009 | US6 场景 2 | requirements 阶段证据：`test-evidence/candidate-binding.txt`（133→134 行、`Total Features` 匹配）、`requirements-validator.txt`、`dirty-file-baseline.txt`、`gitignore-gate.txt`、`requirements.jsonl` 与 requirements close-out receipt；结构不变量（140 行 `Draft`、requirements.md `Status: Draft`、他行状态不变、历史 dated 记录 diff 0、未 push/切分支/worktree、`PLAN-EDIT: none`）；C-29, C-33, C-34, C-36 |
| SC-010 | US5 场景 2 | `test-evidence/history-verification.txt`（28 名册、9c5b 命名、0d7519521 numstat 5/305、四摘要/来源 commit、旧 symlink 证据、代码锚点）+ `test-evidence/analyze-repair-r1-count-recheck.txt`（`0d7519521` 移除 75 条 manifest 条目，100 → 25）+ `test-evidence/plan-gates.txt` + `test-evidence/fact-impact-sweep.txt`（零编造、命令可重跑）；C-35 |
