# Data Model — 140-legacy-cleanup-boundaries（遗留清理边界补齐）

**Feature**: 140-legacy-cleanup-boundaries → Feature 140 Legacy Cleanup Boundaries（遗留清理边界补齐）
**Date**: 2026-12-25
**依据**: `.specify/specs/140-legacy-cleanup-boundaries/requirements.md`（FR-001…FR-024 / SC-001…SC-010 / A-01…A-15 / Clarifications Session 2026-12-25）；实测读数见 `research.md`（M-01…M-16）；行为条款见 `contracts/`（C-01…C-36）。本文件只定义逻辑模型、不变量与校验规则，不定义第二值域；运行期字面量 owner 仍是 `src/specify_cli/__init__.py` 的 `OBSOLETE-ASSET-REGISTRY` 授权区，语义 owner 是 requirements § 清理边界模型。

## 实体（E-01…E-12）

### E-01 — Legacy Candidate Record（候选记录）

**Owner**：`_enumerate_legacy_asset_decisions` 输出的 removals 列表。

| 字段 | 类型 | 约束 |
|---|---|---|
| `path` | string | 工作区相对 POSIX 路径（`/` 分隔，无前导 `/`，无 `..`）；必须能通过 `_workspace_target_rejection` |
| `kind` | enum(7) | `removed-command`、`removed-compat-symlink`、`removed-ignore-file`、`removed-rendered-agent`、`removed-legacy-agent-symlink`、`removed-unregistered-agent-render`、`removed-compat-alias-file`；封闭集 owner `_LEGACY_ASSET_KINDS` |

**排序**：按 `(path, kind)` 升序。**互斥**：同一 `path` 至多一条；不得与 E-02 同路径共存。**不变性**：决策函数只读、不写盘、不依赖 `ai_assistant`。

### E-02 — Preserved Item Record（保留/冲突记录）

**Owner**：`_enumerate_legacy_asset_decisions` 输出的 preservations 列表（`plan_obsolete_framework_asset_preservations` 直接返回）。

| 字段 | 类型 | 约束 |
|---|---|---|
| `path` | string | 同 E-01 |
| `reason` | enum(5) | `digest-mismatch`、`manifest-hash-mismatch`、`symlink-target-mismatch`、`wrong-type`、`unregistered-agent-slug`；封闭集 owner `_LEGACY_PRESERVE_REASONS` |

**排序**：按 `(path, reason)` 升序；同一 `path` 至多一条。**语义映射**：`unregistered-agent-slug` 同时覆盖「名称不符合本目录模式」与「slug 不属于名册」；指令别名内容不符复用 `digest-mismatch`；`wrong-type` 覆盖形态不符（含三组 skills 别名非 symlink 形态）。**不计入**：render manifest 非法键不属于本实体，走 `rejected:` / `refuse` 通道，且其 POSIX `/` 词法规范化后指向的真实 removed 产品 agent 目录直接子项在无合法 manifest 条目时不进入候选谓词或其它形态保留谓词、不产生保留项记录（含 `wrong-type`；`manifest-hash-mismatch` 仅适用于合法 manifest 条目命中项）、不被删除/归档（同一直接子项若另有合法 manifest 条目命中，合法命中优先，见 E-08 2a/C-05）。

### E-03 — Framework Agent Template Roster（框架 Agent 模板名册）

**Owner**：`_FRAMEWORK_AGENT_TEMPLATE_SLUGS`（`OBSOLETE-ASSET-REGISTRY` 授权区，单一常量）。

| 字段 | 类型 | 约束 |
|---|---|---|
| `slugs` | tuple[string]（28） | 按字母序，逐字见 requirements § 框架 Agent 模板名册；来源 `.specify/agents/templates/*.agent.md` 全历史并集（dated 核验读数 `test-evidence/history-verification.txt`） |
| `membership` | 判定 | 大小写敏感精确成员；MUST NOT 前缀/通配/归一化匹配 |

**关系**：仅用于 E-04/C-07 的未登记渲染文件归属判定；不得作为第二份运行期清单出现在其它生产模块/脚本/模板/数据文件（测试 guard pin 与规格 dated snapshot 为合法重复）。

### E-04 — Removed-Product Agent Directory Layout（目录与命名模式）

**Owner**：`_LEGACY_AGENT_DIR_LAYOUTS`。

| 目录（含尾 `/`） | 后缀 | `<slug>` 提取 | 示例 |
|---|---|---|---|
| `.claude/agents/` | `.md` | 去一次 `.md` | `.claude/agents/reporter.md` → `reporter` |
| `.github/agents/` | `.agent.md` | 去一次 `.agent.md` | `.github/agents/reporter.agent.md` → `reporter` |
| `.opencode/agents/` | `.md` | 去一次 `.md` | `.opencode/agents/reporter.md` → `reporter` |

**派生**：`_LEGACY_RENDERED_AGENT_DIRS = tuple(d for d, _ in _LEGACY_AGENT_DIR_LAYOUTS)` 供既有 manifest 前缀判定使用，不另立第二份目录字面量。**约束**：后缀匹配大小写敏感、仅剥离一次；其余部分整体作为 slug（`.github/agents/<slug>.md` 不匹配 `.agent.md`）。

### E-05 — Retired Ignore Digest Families（退役 ignore 摘要族）

**Owner**：`_OBSOLETE_IGNORE_SHA256`。

| 路径族 | 退役摘要（SHA-256） | 来源 commit 注释 |
|---|---|---|
| `.claudeignore` | `a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8`、`b3f7e23d845c38f47a4fc92b62ce5393a7f86e72b85048e624c096ac608cdb55` | `9c5b6398f` 模板；`29cfe0f4b` 初版、`45d2ffdd9` 之前 |
| `.copilotignore` | `c6e084bf6a2e5959e86ccfd53adee5ad0376e2480743f5130ea3163247295590`、`d8649c3f2027ba42c66152d1a8b673db018c1e79971be72952274cf518ff8c04` | `a3052a81d`；`67d96a5c7`（9c5b 内容） |

**约束**：两族独立成员判定，不交叉匹配；两文件共用 kind `removed-ignore-file`，由 `path` 区分。普通文件读取失败按无法建立匹配处理 → `digest-mismatch`。

### E-06 — Compat Alias Model（兼容别名模型）

**Owner**：`_LEGACY_COMPAT_SYMLINKS`（7 条路径→期望目标）+ 派生 `_LEGACY_COMPAT_ALIAS_FILE_PATHS`（目标为 `.specify/instructions.md` 的四条指令别名）。

| 类别 | 路径 | symlink 形态 | 非 symlink 形态 |
|---|---|---|---|
| 指令别名（4） | `CLAUDE.md`、`.claude/project_rules.md`、`.github/copilot-instructions.md`、`.opencode/instructions.md` | 规范化目标 == `<project>/.specify/instructions.md`（含悬空）→ `removed-compat-symlink`；否则 `symlink-target-mismatch` | 普通文件且字节 == `<project>/.specify/instructions.md` → `removed-compat-alias-file`；普通文件不等/读取失败/参考无效 → `digest-mismatch`；目录等其它 → `wrong-type` |
| skills 别名（3） | `.github/skills`、`.claude/skills`、`.opencode/skills` | 规范化目标 == `<project>/.specify/skills`（含悬空）→ `removed-compat-symlink`；否则 `symlink-target-mismatch` | 一律保留 `wrong-type`，不下降、不删除 |

**参考文件规则**：`.specify/instructions.md` MUST 为 lstat 普通文件且可读（非 symlink/非目录）；比较为全量逐字节相等（无大小上限、不截断、无编码/换行归一化、无最小长度门槛）。**优先级**：symlink 分支先于普通文件分支。

### E-07 — Empty-Directory Prune Record（成功处置集合 S 与去重祖先集合）

**Owner**：共享 helper `_prune_legacy_empty_ancestors(project_path, disposed_paths)`。

| 字段 | 类型 | 约束 |
|---|---|---|
| `S` | set[string] | 本次运行实际成功处置的 legacy 候选路径；init：legacy kind 且 `unlink` 成功；migrate `--apply`：`dimension=="migration-residue"`、`mechanism=="archive"`、`disposition=="archive"`、`status=="done"` 且 evidence 指向 `#plan_obsolete_framework_asset_removals:<kind>`（`kind ∈ _LEGACY_ASSET_KINDS`）；去重；失败/拒绝项不入 S |
| `D` | ordered list[string] | S 的全部严格祖先去重构成的祖先目录集合（工作区相对 POSIX，排除项目根 `.`），按 `(-段数, 路径字符串)` 全局排序；每个目录恰好评估一次（全局去重集合一次排序，非按候选祖先链分别遍历的「试过即弃」；共享祖先深度较浅，必在全部更深祖先评估完成后才被评估）；不扫描 D 之外任何目录；D 生成与评估 MUST 应用祖先路径安全谓词：任一祖先段为 symlink（或非真实目录）的目录不入 D、不评估（正常情形下 S 候选已通过该谓词；该过滤防御竞态）；写入型 `_prune_stale_legacy_render_manifest` 清理先于本 helper 执行 |
| `product_roots` | tuple(3) | `_LEGACY_PRODUCT_ROOT_DIRS = (".claude", ".github", ".opencode")`；仅 `a` 的首段属于该集合才尝试（含产品根本身） |

**算法（伪代码，唯一实现）**：

```text
disposed = sorted(set(non-empty disposed_paths))
ancestors = set()
for s in disposed:
    for parent in Path(s).parents:
        rel = parent.as_posix()
        if rel not in ("", "."):
            ancestors.add(rel)
for rel in sorted(ancestors, key=lambda r: (-len(Path(r).parts), r)):
    if Path(rel).parts[0] not in _LEGACY_PRODUCT_ROOT_DIRS or not ancestors_are_real_dirs(project_path, rel):
        continue
    target = project_path / rel
    if target.is_symlink() or not target.is_dir():
        continue
    try:
        os.rmdir(target)
    except OSError:
        continue
```

**语义**：排序按深度降序/同深度字典序；`rmdir` 是空目录原子检查；满足首段属于产品根、真实目录且为空时 MUST 移除（`rmdir` 原子尝试），非空、symlink、权限/竞态失败 → 跳过并保留（其祖先因仍含它而自然保留）；单个目录失败不影响 D 中其它目录的评估；共享祖先深度较浅，必在全部更深祖先评估完成后才被评估，兄弟分支清空后空祖先/空产品根随之被移除；项目根永不在 D 内；归档目录 `.specify/...` 首段不属产品根，天然排除。`ancestors_are_real_dirs(project_path, rel)` 检查自工作区根至 `rel` 末段之前的每个祖先段 `lstat` 为真实目录（非 symlink）；任一祖先段为 symlink（或非真实目录）即不进入 D、不评估（与 requirements § 记录形态与排序 的祖先路径安全谓词一致）。写入型 `_prune_stale_legacy_render_manifest` 清理 MUST 先于空祖先 prune 执行（使真实目录前缀下已移除渲染条目的 stale 清理仍见真实目录）；legacy kind 处置的 unlink-only 限定（C-14）不含本节祖先空目录 prune（独立 carve-out）。POSIX `rmdir` 的权限取决于父目录写+执行权限而非目标目录自身只读；夹具以测试内 monkeypatch `os.rmdir` 仅对目标祖先抛 `OSError` 确定性演练失败（或把目标父目录设为只读并在 teardown 恢复），不得依赖把目标目录自身设为只读。

### E-08 — Decision Priority State Machine（判定状态机）

**Owner**：`_enumerate_legacy_asset_decisions`。

```text
removed-product agent dirs（.claude/agents/ .github/agents/ .opencode/agents/；先应用祖先路径安全谓词：任一祖先段为 symlink 的路径及子树零判定/零触碰/不下降）
  1. dir 本身 symlink（仅祖先段均真实目录）? ──目标在 .specify/agents 内──▶ candidate removed-legacy-agent-symlink
                        └─否则──────────────────────▶ preserve symlink-target-mismatch   [不下降，其前缀 manifest 条目零处置/不考察，写入型 stale 清理跳过]
  2. dir 真实目录（且祖先段均真实目录），直接子项：
       a. 有合法 manifest entry?
            - 普通文件 且 sha256 == 记录 ──▶ candidate removed-rendered-agent
            - 哈希不符/缺失 sha256 ───────▶ preserve manifest-hash-mismatch
            - symlink/非普通文件 ─────────▶ preserve wrong-type
            （命中即止，不回退 symlink/名册规则）
       a'. 无合法 manifest entry 且被非法 manifest 键词法靶向?
            - 是（非合法键经 POSIX `/` 词法规范化 == 本直接子项）──▶ 保护：不候选、不保留、不删除/归档；非法键走 rejected:/refuse 通道；写入型清理仅在词法靶向不能形成既存工作区路径时移除该非法键条目，靶向存在则保留条目
       b. 无合法 manifest entry 且非非法键靶向且 symlink ──目标在 .specify/agents 内──▶ candidate removed-legacy-agent-symlink
                                       └─否则──────────────────────▶ preserve symlink-target-mismatch
       c. 无合法 manifest entry 且非非法键靶向且普通文件 ──名称符合本目录模式且 slug ∈ 名册──▶ candidate removed-unregistered-agent-render
                                       └─否则──────────────────────────▶ preserve unregistered-agent-slug
       d. 无合法 manifest entry 且非非法键靶向的其它非普通非 symlink 形态 ────▶ preserve wrong-type（不递归）
  3. dir 不存在 ──▶ 无候选、无保留
```

其余候选族：commands（既有）→ compat symlinks（既有，C-09）→ 指令别名普通文件（C-10）→ 三组 skills 非 symlink 保留（C-11）→ ignore 摘要族（C-08）；全部族先应用祖先路径安全谓词（任一祖先段为 symlink 的路径及子树不入候选/保留、不删除/改写、不下降；参考文件 `.specify/instructions.md` 祖先段含 symlink 亦按参考无效），manifest 条目遍历与写入型清理跳过目录 symlink 前缀条目（零处置，条目保留）。全局最后按 `(path, kind)` / `(path, reason)` 排序。

### E-09 — Preservation Reporting Surface（保留项上报面）

| 面 | 形态 | 排序 | 备注 |
|---|---|---|---|
| init `summary.preserved` + 终端 | `"<path> (<reason>)"` | `(path, reason)` 升序 | init 入口 MUST 创建 `InitializationResultSummary` 并经 `copy_local_templates(..., summary=...)` 线程化传入 `cleanup_obsolete_framework_assets`；`summary` 参数保持可选以兼容既有直接调用；不阻塞清理 |
| init attention / 终端（非法 manifest 键） | `"<path> (rejected: <reason>)"` | 既有顺序 | 不进 reason 闭集、不计入保留项计数 |
| migrate plan `notes` + receipt `notes` | `"legacy-preserved: <path> (<reason>)"` | `(path, reason)` 升序 | 不新增 receipt 字段；保留项不阻塞/不置 blocked（render manifest 非法键 refuse 项不属保留项；含被保留非法键时 migrate `--apply` outcome=blocked/exit 3 见 E-10/V-15/C-25） |
| migrate refuse items（非法 manifest 键） | `MigrateItem(disposition=refuse)`，reason 含 `invalid-manifest-path` | 既有排序 | 不进 reason 闭集 |

### E-10 — Manifest Entry Lifecycle（manifest 条目边界）

| 情形 | 处置 | 依据 |
|---|---|---|
| legacy 候选（`removed-rendered-agent`）成功移除/归档 | 写入型路径 `_prune_stale_legacy_render_manifest` 删除对应 entry（目录 symlink 前缀条目按零处置保留除外） | C-16/C-27 |
| 保留项（`manifest-hash-mismatch`/`wrong-type`，含 manifest 命中目录/FIFO/设备） | entry 保留（`lstat` 存在即非 stale） | C-05/C-27 |
| 目标 `lstat` 严格不存在（ENOENT）且 removed 产品 agent 目录前缀为真实目录的陈旧 legacy entry | 写入型 cleanup/apply 静默清理，不入报告；前缀非真实目录或 `lstat` 其它失败保守保留 | C-27 |
| 目录本身为 symlink 的前缀下 entry | 不当作候选、不入保留项、不删除/改写目标文件、不按候选规则考察；该前缀 manifest 条目零处置（写入型清理 MUST 跳过，无论链接保留或已被 `unlink` 致前缀不存在，条目保留在 manifest） | C-04/C-13/C-27 |
| 非法 manifest key（绝对/含 `..`/含 `\\`/空段等） | `rejected:` attention / `refuse`（`invalid-manifest-path`），不删目标；其 POSIX `/` 词法规范化后指向的真实 removed 产品 agent 目录直接子项在无合法 manifest 条目时不进入 C-06/C-07 候选谓词、不删除/归档，不产生保留项记录（同一直接子项若另有合法 manifest 条目命中，合法命中优先按 E-08 2a/C-05 判定）；写入型清理仅在词法靶向不能形成既存工作区路径（无法规范化、越出工作区或目标不存在）时移除该键条目，靶向存在则保留条目以维持 C-05/C-13 保护与跨轮幂等（含该被保留非法键的 migrate `--apply` 每轮 outcome 维持 `blocked`/exit 3，refuse 集合稳定、零文件/目录变化） | C-15/C-20/C-27 |
| 非 legacy 路径 entry | 不触碰 | C-27 |

### E-11 — Registry Constant Owner（授权区常量表）

| 常量 | 值域 | 用途 |
|---|---|---|
| `_LEGACY_ASSET_KINDS` | 7 值 tuple | kind 闭集（迁入授权区） |
| `_LEGACY_PRESERVE_REASONS` | 5 值 tuple | reason 闭集 |
| `_FRAMEWORK_AGENT_TEMPLATE_SLUGS` | 28 slug tuple | 名册 |
| `_LEGACY_AGENT_DIR_LAYOUTS` | 3×`(目录, 后缀)` | 目录命名模式 |
| `_LEGACY_RENDERED_AGENT_DIRS` | 由布局派生 | manifest 前缀判定 |
| `_OBSOLETE_IGNORE_SHA256` | 2 族×2 摘要 dict | ignore 内容门控 |
| `_LEGACY_COMPAT_SYMLINKS` | 7 条映射（既有） | 兼容别名目标门控 |
| `_LEGACY_COMPAT_ALIAS_FILE_PATHS` | 由 `_LEGACY_COMPAT_SYMLINKS` 派生 4 条 | 指令别名普通文件门控 |
| `_LEGACY_PRODUCT_ROOT_DIRS` | 3 值 tuple | prune 产品根边界 |

**规则**：以上字面量 MUST 只在 `OBSOLETE-ASSET-REGISTRY:START`–`END` 之间定义；运行期生产源码中授权区外的派生逻辑只读引用常量，不复制字面量集合（测试 guard pin 与规格 dated snapshot 为合法重复）。既有 `_OBSOLETE_CLAUDEIGNORE_SHA256`（单摘要）MUST 由 `_OBSOLETE_IGNORE_SHA256` 取代并删除，运行期生产源码中不得在授权区内外保留重复摘要字面量（测试 guard pin 与规格 dated snapshot 为合法重复）。

### E-12 — Fact Impact Sweep Record（事实影响记录形态）

每个事实类记录：

| 字段 | 类型 | 约束 |
|---|---|---|
| `fact_id` | string | `F-<n>` 递增 |
| `fact_class` | enum | `token` / `count` / `wording` / `structural` |
| `fact` | string | 一句话描述被改变的事实 |
| `pattern` | string | 可重跑搜索模式（引号包裹） |
| `scope` | string | 仓库相对测试树/面范围 + 过滤（如 `--include=*.py`） |
| `command` | string | 实际执行的完整命令（仓库根可重跑） |
| `hits` | list | 每项 `{path, node_or_line, classification, current, expected_repin | reason}`；classification ∈ `affected` / `coincidental`；零命中写显式 `no hits` |
| `reading` | enum | `hits` / `no hits` |

每个 hit 恰好归类一次；`affected` 必带当前 pin 文本与期望重钉；`coincidental` 必带具名理由。

## 不变量（I-01…I-16）

- **I-01（单一决策源）**：所有 legacy 候选/保留判定只由 `_enumerate_legacy_asset_decisions` 产生；init 与 migrate 共用。
- **I-02（闭集）**：`kind` ∈ 7 值，`reason` ∈ 5 值；不得出现集合外字面量。
- **I-03（互斥）**：同一 `path` 至多命中候选或保留之一，且各自列表至多一条。
- **I-04（确定性排序）**：候选 `(path, kind)` 升序；保留 `(path, reason)` 升序；同一输入重复计算顺序一致。
- **I-05（键无关）**：legacy 判定独立于 `ai_assistant` 与 detected surfaces。
- **I-06（纯函数）**：`plan_obsolete_framework_asset_removals` / `plan_obsolete_framework_asset_preservations` 不写盘。
- **I-07（词法路径）**：symlink 目标规范化纯词法（`abspath`+`normpath`，无 `realpath`、不要求存在）；路径段边界判定归属。祖先路径安全谓词另以 `lstat` 检查祖先段真实目录，先于全部判定。
- **I-08（不下降）**：目录 symlink 分支零下降；非普通子项不递归；skills 非 symlink 目录不下降；祖先段为 symlink 的路径及子树零判定、零触碰、不下降。
- **I-09（零触碰目标）**：处置 symlink 候选只 `unlink` 链接；不得删除链接目标（含 `.specify/agents/` 内容）；目录 symlink 前缀 manifest 条目零处置（写入型 stale 清理跳过，条目保留）。
- **I-10（字节全等）**：指令别名普通文件仅在字节与 `.specify/instructions.md` 完全相等时候选。
- **I-11（prune 输入闭包）**：仅 S 的全部严格祖先去重集合 D 可被评估（D 过滤祖先段为 symlink/非真实目录的路径；全局排序、每个目录恰好评估一次）；不做全局空目录扫描；项目根不在祖先集合；写入型 manifest 清理先于 prune 执行。
- **I-12（prune 安全）**：真实目录、为空且位于产品根内时 MUST 移除（`rmdir` 原子检查）；非空/symlink/`rmdir` 失败即停并保留；不递归强制。
- **I-13（归档免疫）**：`.specify/archive/migrate/<run-id>/` 永不受 prune 影响；归档先于原位删除。
- **I-14（dry-run 零写入）**：migrate dry-run 零文件系统变化、零 prune、不写 receipt 文件。
- **I-15（幂等）**：重复 init cleanup / migrate `--apply` 无候选、无文件/目录变化、保留上报稳定；在无 refused/blocked/failed 项的已收敛工作区退出成功，存在被保留的非法 manifest 键 refuse 项时 migrate `--apply` outcome 维持 `blocked`（exit 3）且 refuse/保留集合稳定（零变化幂等读数）。
- **I-16（单源授权）**：运行期生产源码中 E-11 字面量只出现在 `OBSOLETE-ASSET-REGISTRY` 授权区；测试以字面量钉住以检测漂移（测试 guard pin 与规格 dated snapshot 为合法重复）。

## 校验规则（V-01…V-20）

- **V-01**：`plan_obsolete_framework_asset_removals(root, key)` 对所有官方 key 返回同一 legacy 候选集合（键无关）。
- **V-02**：全部候选/保留记录 `kind`/`reason` 属于闭集且列表有序。
- **V-03**：目录 symlink 指向 `.specify/agents` / 其子路径（含 `../` 归一化与悬空）→ `removed-legacy-agent-symlink`；指向 `.specify/agents-other`、项目外或不可读文本 → `symlink-target-mismatch`；其前缀 manifest 条目零候选、零处置、目标文件零删除；写入型 stale 清理后该前缀条目仍保留在 manifest（链接保留或已被 `unlink` 两种情形）；祖先段为 symlink 的路径零判定、零触碰、不进入 D。
- **V-04**：真实目录内 manifest 哈希相符 → `removed-rendered-agent`；哈希不符/缺 sha → `manifest-hash-mismatch`（即使 slug 在名册）；manifest 命中项为 symlink/目录 → `wrong-type`；非法 manifest 键词法规范化后指向的直接子项在无合法 manifest 条目时不进入候选/保留、不被删除/归档（同一直接子项若另有合法 manifest 条目命中，合法命中优先：哈希相符→`removed-rendered-agent`、不符/缺 sha→`manifest-hash-mismatch`、symlink/非普通→`wrong-type`；非法键走 `rejected:`/`refuse` 通道）。
- **V-05**：无合法 manifest 条目且非非法 manifest 键词法靶向的子 symlink 按 V-03 判定；同条件下普通文件按目录后缀一次剥离：名册成员 → `removed-unregistered-agent-render`，否则 → `unregistered-agent-slug`；同条件下其它非普通非 symlink 形态（目录、设备、FIFO 等）→ `wrong-type` 且不递归，其 manifest 条目（若存在）因 `lstat` 存在而非 stale、MUST 保留。
- **V-06**：`.claudeignore` 两摘要、`.copilotignore` 两摘要普通文件必为 `removed-ignore-file`；不跨族匹配（用另一族摘要写入 → `digest-mismatch`）；改内容 → `digest-mismatch`；symlink/目录 → `wrong-type`。
- **V-07**：四条指令别名普通文件等于 `.specify/instructions.md` → `removed-compat-alias-file`；不等、参考缺失/symlink/目录/不可读、别名读取失败 → `digest-mismatch`；目录形态 → `wrong-type`。
- **V-08**：七条 symlink 精确目标行为不变（正确目标含悬空 → `removed-compat-symlink`；错误 → `symlink-target-mismatch`）；三组 skills 非 symlink 形态 → `wrong-type` 保留且内容零修改。
- **V-09**：init cleanup 移除候选后，空祖先与空产品根被移除；非空目录、用户文件、`settings.local.json`、`.qoder/`、`.dsh/`、无关空目录保留；项目根保留；祖先段为 symlink 的路径不进入候选或 D、零触碰；写入型 manifest 清理先于 prune。
- **V-10**：migrate dry-run 前后树快照零差异；apply 后归档件存在于 `.specify/archive/migrate/<run-id>/`，receipt `recover` 可复算，原位已删且空祖先已 prune。
- **V-11**：S 仅含成功处置候选；失败/拒绝项不入 S，其目录保留。
- **V-12**：prune 遇非空/symlink/`rmdir` 失败仅跳过该目录、不递归、D 中其它目录照常评估；归档目录完整；祖先段为 symlink 的目录不入 D、不评估。
- **V-13**：保留项在 init `summary.preserved`/终端与 migrate plan/receipt `notes` 以闭集 reason 非阻塞点名、`(path, reason)` 升序；非法 manifest 键走 `rejected:`/`refuse` 且不计入保留计数。
- **V-14**：init 与 migrate 决策集合逐项相等；migrate 多 detected surfaces 去重无重复。
- **V-15**：重复运行 init/migrate 幂等（无新候选、无变化、保留与 refuse 集合稳定；无 refused/blocked/failed 项时退出成功，含被保留非法 manifest 键 refuse 项时 migrate `--apply` 维持 `blocked`/exit 3）；apply 后再次 dry-run 无 legacy 候选条目（被保留非法键 refuse 项按 C-15 持续出现、集合稳定）。
- **V-16**：manifest 陈旧条目清理仅限目标 `lstat` 严格不存在（ENOENT）且 removed 产品 agent 目录前缀为真实目录的合法 legacy 条目；保留项条目（含 manifest 命中目录/FIFO/设备）保留，非 legacy 条目不变；目录 symlink 前缀条目零处置保留（链接保留或已 `unlink` 两种情形）；非法键条目仅在词法靶向不能形成既存工作区路径时清理，靶向存在则保留以维持 C-05/C-13 保护与幂等；清理先于空祖先 prune 执行。
- **V-17**：既有四类 legacy 与既有 obsolete kinds 回归测试通过（仅 C-31 列明 pin 重钉）。
- **V-18**：单源守卫转绿；在临时副本生产源码向授权区外注入第二份名册/摘要/清单或删去名册成员时守卫转红（变异演练）。
- **V-19**：feature 138 的 requirements 文件相对 base 逐字节一致（`git diff <base> -- ...138.../requirements.md` 为空）。
- **V-20**：两个生命周期载体同趟 `Draft → Planned`、`Total Features` 保持 134、其他行状态不变；plan 阶段不落 `Implemented`；implement 收口在精确收口树取得 `closure-acceptance-check.py` `verdict=accept`（`test-evidence/closure-verdict.json` 载荷与 `test-evidence/stage-evidence-index.md` 身份行）后同趟 `Planned → Implemented`。
