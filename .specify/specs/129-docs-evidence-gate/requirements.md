# Requirements Specification: Docs Evidence Gate（文档证据门禁）

**Requirement Branch**: `129-docs-evidence-gate`
**Created**: 2026-12-16
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -
**Readers**: spec-kit 维护者、代理与下游文档/门禁使用者——需要核对 Feature 129（Docs Evidence Gate（文档证据门禁））的问题范围、需求契约与验收判据的读者；读者基准不新建，按 `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议 的全局基准读者判定
**Reading scenario**: 当需要判定 doc-consistency evidence 面与 docs-utils validate 的缺陷范围、规则归属、豁免/基线机制、gate-then-commit 读数与接口兼容边界时打开本规格，据 FR-001…FR-020 与 SC-001…SC-010 决定 clarify 与后续阶段是否放行
**Input**: User description: "doc-consistency evidence face: 任意行含 `证据：` 即当注解行(未剥离行内代码); untracked 文件 not-evaluated; pointer-only commit 重置 as-of 基线 | `scripts/python/doc-consistency-check.py`；docs-utils validate 无 exemption list/baseline(上游快照 violations 每次重复); pointer-only commit 重置 as-of 基线 | `skills/external/create-docs/scripts/docs-utils.py`, `shared/workflow/expression-gates.md`"

## Related Feature *(mandatory)*

**Feature ID**: 129
**Feature Name**: Docs Evidence Gate（文档证据门禁）

**Binding basis**（requirements 阶段按派发简报 §0 建立固定身份；`/speckit.clarify` 若运行 MUST 按 reuse-first 门复扫并裁定保留或改绑，见 A-08）：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 扫描 `.specify/features.md` 与 `.specify/features/*.md`，读数为：

| 候选 | Status | 它拥有的东西 | 与本特性的关系 | 裁定 |
|------|--------|--------------|----------------|------|
| `037` Docs Command | Implemented | docs 空间的收敛引擎（create-docs / improve-docs、docs-utils 动作面、审计与链接修复） | 本线修正 docs-utils `validate` 动作本身并新增可复用基线机制；`037` 的既有动作、收敛循环与审计不被重写 | 不改绑 |
| `069` 执行/表达二元分类与文档型 SDD 同构 | Implemented | 执行/表达分类轴、文档型门禁算子集与六面封闭集 | 本线只在 owner 文档补规则句与接线，不改六面、算子 id 或阶段集合 | 不改绑 |
| `077` 项目文档的 SDD 接入（特性级类别与文档型阶段门禁） | Ready for Review | 特性线类别声明、逐阶段门禁算子表与 `expression-gates.md` 调用面 | 本线在 `expression-gates.md` 增补证据面规则句与结构算子接线，不新增阶段/算子 | 不改绑 |
| `124` Documentation Pattern Discipline（文档模式化与索引纪律） | Ready for Review | 文档空间 R1/R2 内容与索引纪律 | 正交：`124` 管 docs 内容形态与导航；本线管 evidence 面与 validate 的确定性判定机制 | 不改绑 |
| `125` Gitignore Discipline（忽略纪律） | Ready for Review | `.gitignore` 尊重流程与提交前门控 | 正交：`125` 管忽略纪律；本线管文档证据门禁与豁免基线 | 不改绑 |

裁定理由：无候选 Feature 以「doc-consistency evidence 面三处判定缺陷修正 + docs-utils validate 豁免清单/基线 + `expression-gates.md` 接线 + gate-then-commit 流程」为范围。本特性需要修正两个框架源引擎（`scripts/python/doc-consistency-check.py`、`skills/external/create-docs/scripts/docs-utils.py`）、修订共享门禁 owner 文档（`shared/workflow/expression-gates.md`），并新增确定性守卫；注册义务：`.specify/features.md` 的 `129` 行与 `.specify/features/129-docs-evidence-gate.md` 已在本阶段建立，状态读数为 `Draft`（值域与迁移归 `.specify/shared/workflow/acceptance-hardening.md` § Feature Status，本文件不另立状态表）。

**Clarify 复扫（2026-12-16）**：按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules 复扫候选 `037`（Implemented）/ `069`（Implemented）/ `077`（Ready for Review）/ `124`（Ready for Review）/ `125`（Ready for Review），无候选以本特性范围（evidence 面三处修正 + validate 豁免/基线 + `expression-gates.md` 接线 + gate-then-commit）为职责；裁定**维持绑定 Feature 129（Draft），不改绑**（§ Clarifications Session 2026-12-16 Q6；A-08）。

## Overview

用户授权（本轮，逐字）：`处理所有的feedback,对于较大的改动可以使用并发的子代理执行sdd-loop-driver技能进行完整的sdd流程`。本线切片来自 2026-12-16 feedback 消化（backlog 行 374 + 391，原文逐字承载于 `**Input**`），主题是 **doc-consistency 证据面修正 + docs-utils validate 豁免清单/基线**。

今天两个文档门禁引擎与它们的门禁 owner 已存在，但各有一组确定性判定缺陷（本仓实测见 § 现状锚点）：

- **`scripts/python/doc-consistency-check.py` 的 `evidence` 面**：
  1. **注解行判定未剥离行内代码**：`check_evidence` 对任何包含 `证据：` / `证据:` 字面量的行调用 `parse_annotation`——即使该字面量只出现在行内代码 span 里（例如一篇解释注记语法的文档在反引号中写标记，或 `shared/workflow/expression-gates.md` 自身的规则句），也会被当成带标注的断言行而报 `grade-asof-unpaired` 等 finding。
  2. **untracked 文件落成 `not-evaluated`**：`last_commit_date` 用 `git log -1 --format=%cs -- <path>` 取文件最后提交日期；尚无提交历史的新文件（untracked 或已暂存未提交）返回 `no commit history for <name>`，触发 `not-evaluated` 降级，而 `not-evaluated` 是阻断失败（退出 1）——于是「写入 → 门禁 → 提交」的 gate-then-commit 流程被死锁：提交前新文件永远过不了门禁，不提交门禁又永远不通过。
  3. **pointer-only commit 重置 as-of 基线**：`as-of-stale` 以「该文件最后一次提交日期」为基线；一次只改指针/引用（不改变断言内容）的提交会推进该日期，使既有合法 `as-of` 标注全部变 stale，触发无意义的批量重盖。
- **`skills/external/create-docs/scripts/docs-utils.py --action validate`**：没有可复用的 exemption list / baseline 机制（只有扩展保留名的 `--allow-special`），每次运行都重复报告既有（上游快照）违规，调用方（`expression-gates.md` 的 `G-plan-structure` / `G-implement-structure` 以「零新增违规」为判据）只能各自外挂比较逻辑；同时 `expression-gates.md` 仍以一行 2026-10-24 快照（`violations = 3`）描述结构基线，未与可复用机制衔接。

本特性把上述缺陷收敛为可判定、可复算的需求：evidence 面按剥离行内代码后的散文视图判定注解行；untracked 文件获得确定性、git 派生的基线（不外挂 mtime）；pointer-only commit 不重置 as-of 基线（基线取最近一次非 pointer-only 提交）；docs-utils validate 引入可复用的豁免清单/基线（存储形态、身份匹配、生命周期、输出与退出码语义、`expression-gates.md` 接线）；明确 gate-then-commit 的「写入 → 门禁 → 提交」顺序与读数；保持 CLI/JSON 接口契约与 OSOT 归属；修正落在框架源并经既有 `sync-mirrors.py` 同步到 `.specify/` 镜像（本仓 self-hosting 双身份）。

明确不做（详见 § 显式排除项）：不新增守护进程/服务/登记系统/新命令；不改证据等级封闭三值与注记语法（除标记判定外）；不改六面封闭集、算子 id 或确认门控判据；不批量重写既有文档的证据标注；不改写既有 spec 目录；不把 docs-utils 基线与 `--action structure` 的 `structure-baseline.txt` 合并。实现形态细节（旗标拼写、基线文件命名、pointer-only diff 判据的 token 归一形态）已在 clarify 阶段裁定（见 § Clarifications Session 2026-12-16；A-11），MUST NOT 改变本规格的语义与判据。

## 现状锚点（2026-12-16 本仓实测；dated record，仅作可行性输入，非运行时保证）

- **`scripts/python/doc-consistency-check.py`**：1756 行；`FACES = ("reader", "evidence", "duplicate", "count")`（line 42）；`GRADE_MARKERS = ("证据：", "证据:")`（line 50）；`iter_lines` 跳过围栏代码块（lines 300–316）；`check_evidence` 在 lines 464–553 对 `any(m in raw for m in GRADE_MARKERS)` 的每一行调用 `parse_annotation(raw)`（line 480，未剥离行内代码）；`last_commit_date`（lines 406–439）执行 `git log -1 --format=%cs -- <name>`，无输出返回 `no commit history for <name>`；lines 520–530 把 `commit is None` 记作 `not-evaluated` 降级；lines 531–541 用 `as_of < commit` 判 `as-of-stale`。
- **探针 1（行内代码误判）**：受检文档第 6 行仅含行内代码 `` `证据：` ``（无真实标注）→ `evidence: fail`，finding `grade-asof-unpaired`，退出码 1（命令与完整输出见 `test-evidence/measurements-2026-12-16.txt`）。
- **探针 2（untracked 降级）**：`git init` 仓库内新建未跟踪文档（完整标注：实测 / as-of 2026-12-16 / source），运行 `--faces evidence` → `faces.evidence = not-evaluated`，degradation `reason = "no commit history for newdoc.md"`，退出码 1。
- **探针 3（pointer-only 提交重置基线）**：文档以 2026-12-15 日期提交（`as-of 2026-12-15`）→ `evidence: pass` rc 0；随后一次只追加指针引用（owner 路径）的提交（2026-12-16）→ `as-of-stale`，rc 1；`git log --format='%cs %s' -- doc.md` 显示 `2026-12-16 pointer-only` 覆盖了基线。
- **`skills/external/create-docs/scripts/docs-utils.py`**：1008 行；`--action` 取值集合 `scan` / `expire` / `clean` / `archive-check` / `stats` / `validate` / `fix-links` / `audit` / `obligation`；`cmd_validate`（lines 221–289）签名只接收 `root` 与 `extra_special`（无基线/豁免输入）；`main` 对 validate 只额外接受 `--allow-special`（repeatable）；validate 输出 `{"violations": [...]}`，非空即退出 1、为空退出 0（lines 831–905 区间实测）。
- **本仓当前 validate 读数**：`docs-utils.py --action validate --root .` → `{"violations": []}` rc 0（2026-12-16 实测；上游快照违规因项目而异，机制必须在任何项目上可判定）。
- **`shared/workflow/expression-gates.md`**：190 行；`## 证据分级与 as-of`（lines 75–87）定义标记/等级/as-of/source 语法与 `as-of-stale`（「早于该文件最后一次提交日期」，line 85）；阶段算子表 `G-plan-structure`（line 49）与 `G-implement-structure`（line 56）判据写作「零新增违规」，但未点名任何基线/豁免调用形态；`## 结构/链接/构建只是必要条件`（lines 89–93）保留 2026-10-24 快照基线 `violations = 3`（broken-link 2 + note-frontmatter 1）；`## 三项基线`（lines 108–121）是表达类特性的收尾对照基线，与 validate 基线不是同一物。
- **镜像关系**：`scripts/python/sync-mirrors.py` 的 `MIRROR_PAIRS` 含 `scripts → .specify/scripts`（strict）、`skills/external → .specify/skills`（扁平）、`shared → .specify/shared`；三份触达文件与镜像 `cmp` 一致（`scripts/python/doc-consistency-check.py` ↔ `.specify/scripts/python/doc-consistency-check.py`、`skills/external/create-docs/scripts/docs-utils.py` ↔ `.specify/skills/create-docs/scripts/docs-utils.py`、`shared/workflow/expression-gates.md` ↔ `.specify/shared/workflow/expression-gates.md`；2026-12-16 实测）。
- **既有守卫（行数 / `def test_` 计数）**：`tests/contract/test_doc_consistency_checker.py` 704 / 28；`tests/contract/test_docs_utils_cli.py` 210 / 11；`tests/unit/test_doc_consistency_rules.py` 323 / 14；`tests/contract/test_expression_gates_doc.py` 793 / 21；`tests/contract/test_expression_gate_wiring.py` 618 / 16；`tests/integration/test_expression_line_pilot.py` 601 / 12（2026-12-16 实测）。
- **环境**：`git version 2.43.5`；worktree 分支 `129-docs-evidence-gate`；feature base 提交 `3152eaa21`；`.specify/specs/129-docs-evidence-gate` 由本阶段手工 scaffold；`requirements.md` 在本阶段之前不存在（`flow-class-check.py --action lookup --unit-id "spec:129-docs-evidence-gate"` 返回 `owner-unavailable` rc 2，见 `test-evidence/flow-class-lookup-before.txt`）。

## 既有约束（按指针引用）

- **宪法**：XIV One Source of Truth（owner / 指针纪律）、XXV Commission Fidelity（委托原文逐字承载）、XXI Script Interface Contract（`-h`/`--help`/`--version`/未声明选项）、XVI Fast Fail、XVII Directory Governance、XXVI Gitignore Discipline（scratch 落受制裁根）、XI Dogfooding（两顶帽子）、IX Framework Scope Discipline（零过度工程）、VI Continuous Quality & Observability（根因修复、症状抑制不是修复）、IV Test-First & Contract-Driven——`.specify/constitution.md` § Core Principles 各条。
- **OSOT 与写作纪律**：`.specify/shared/guidelines/one-source-of-truth.md`；`.specify/shared/guidelines/closed-set-claims.md`；`.specify/shared/guidelines/bilingual-expression.md`；`.specify/shared/guidelines/user-facing-comprehension.md`。
- **脚本与分类契约**：`.specify/shared/definitions/script-interface-definitions.md`；`.specify/shared/definitions/flow-class-definitions.md`。
- **验收与门禁**：`.specify/shared/workflow/acceptance-hardening.md`（Runtime Stack & Dependency Ownership、Execution Premises、Inherited Blockers、Closure Verdict / SC `Path`）；`.specify/shared/workflow/expression-gates.md`；`.specify/shared/guidelines/confirmation-gates.md`。
- **证据与临时物**：`.specify/shared/workflow/evidence-step.md`（七态，非本面对象）；`.specify/shared/guidelines/single-run-evidence.md`；`.specify/shared/guidelines/temp-directory-discipline.md`；`.specify/shared/guidelines/directory-governance.md`。
- **双身份与分发**：`.specify/shared/definitions/dogfooding-definitions.md` § 2.1（framework source vs client runtime）；`scripts/python/sync-mirrors.py`（唯一镜像生成器，禁止手改镜像）。
- **测试与提交**：AGENTS.md § Testing（唯一入口 `scripts/bash/run-tests.sh`）；`.specify/shared/guidelines/test-execution-efficiency.md`；`.specify/shared/workflow/artifact-commit-step.md`。
- **既有守卫不回退**：§ 现状锚点 列出的六个既有测试模块与其它相关守卫并存；本线 MUST NOT 削弱既有断言（仅允许按 FR-017 把钉住缺陷行为的断言更新为修正后的行为）。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 行内代码中的 `证据：` 不再被误判为注记行 (Priority: P1)

文档作者在解释注记语法或引用标记字面量时会在行内代码（反引号 span）里写 `证据：`；evidence 面必须剥离行内代码后再判定该行是否为带标注的断言行，只有散文里真正出现标记的行才进入五条证据规则。

**Why this priority**: 这是 backlog 行 374 的第一处缺陷；当前任何在行内代码里提及标记的文档（包括 `expression-gates.md` 自身的语法句）都会被判 `grade-asof-unpaired` 而阻断。

**Independent Test**: 构造仅含行内代码标记的行、散文带标记的行、合法标注（source 为行内代码命令）三类 fixture，运行 `doc-consistency-check.py --faces evidence` 检查 finding 集合与退出码。

**Acceptance Scenarios**:

1. **Given** 一行仅含行内代码（单反引号或多反引号 span）里的 `证据：` 或 `证据:` 标记且散文中无标记，**When** 运行 evidence 面，**Then** 该行不产生任何 evidence finding、门禁退出 0（承载：FR-002；SC-001）。
2. **Given** 一行散文中出现 `证据：` 标记但缺 as-of / 等级非法 / 缺 source，**When** 运行 evidence 面，**Then** 既有对应 finding（`grade-asof-unpaired` / `grade-invalid` / `source-missing` 等）照常触发（承载：FR-003；SC-001）。
3. **Given** 一条完整标注的 `source:` 值是行内代码命令（如 `` `pytest -q` exit 0 ``），**When** 运行 evidence 面，**Then** source 被正确解析、不产生 `source-missing`（承载：FR-003；SC-001）。

---

### User Story 2 - untracked 新文件可确定性判定，gate-then-commit 不再被阻断 (Priority: P1)

开发者在提交前对新写入的文档运行 evidence 门禁；新文件尚无提交历史，但 evidence 面应给出确定性的 as-of 判定而不是降级成 `not-evaluated`，从而使「写入 → 门禁 → 提交」可顺序完成。

**Why this priority**: 这是 backlog 行 374 的第二处缺陷，并直接造成 gate-then-commit 死锁；untracked 新文件必须能在提交前被评估。

**Independent Test**: 在 git fixture 仓库中新建未跟踪文档，对完整标注 / 过期 as-of / 非 git 三种情形运行 evidence 面，断言 face 状态、finding、降级与退出码，并验证提交前后读数一致。

**Acceptance Scenarios**:

1. **Given** git 工作树内一份未跟踪（无提交历史）文档，带完整标注且 `as-of` 不早于定义基线，**When** 提交前运行 evidence 面，**Then** `evidence: pass`、退出 0、不出现 `not-evaluated` 降级（承载：FR-004；SC-002、SC-005）。
2. **Given** 同样未跟踪但 `as-of` 早于定义基线，**When** 运行 evidence 面，**Then** 报告 `as-of-stale` 而非降级（承载：FR-004、FR-005；SC-002）。
3. **Given** 文档位于非 git 目录或 git 不可用，**When** 运行 evidence 面，**Then** 保持 `not-evaluated` 降级、退出 1（`--allow-degraded` 仍是唯一显式放宽）（承载：FR-005；SC-002）。
4. **Given** 未跟踪文档在提交前通过门禁并随后被提交（同日），**When** 提交后复跑 evidence 面，**Then** 读数仍为 pass（同一工作树内容不因提交动作翻转）（承载：FR-004、FR-013；SC-005）。

---

### User Story 3 - pointer-only commit 不重置 as-of 基线 (Priority: P1)

一次只修改指针/引用（如 owner 路径、链接目标）而不改断言内容的提交不应使文件里既有的合法 `as-of` 标注变 stale；只有真正改变断言内容的提交才推进基线。

**Why this priority**: 这是 backlog 行 374 与 391 共同指出的缺陷；指针化（OSOT pointer-not-copy）是本仓常态编辑，若每次 pointer-only 提交都重置基线，证据标注会被反复批量重盖。

**Independent Test**: 在 git fixture 中按「内容提交 → pointer-only 提交 → 内容变更提交」序列提交同一文件并逐步运行 evidence 面，断言 `as-of-stale` 只在内容变更提交后触发。

**Acceptance Scenarios**:

1. **Given** 文档已以 `as-of` 等于内容提交日期通过 evidence 面，**When** 之后一次提交只改动指针/链接记号（pointer-only commit），**Then** 复跑 evidence 面仍 pass、不产生 `as-of-stale`（承载：FR-006、FR-007；SC-003）。
2. **Given** 之后一次提交改变了断言内容（非 pointer-only），**When** 复跑 evidence 面，**Then** 基线推进到该提交日期，早于新基线的 `as-of` 报告 `as-of-stale`（承载：FR-006、FR-007；SC-003）。
3. **Given** 阅读 `shared/workflow/expression-gates.md` § 证据分级与 as-of，**When** 查找 pointer-only 的定义与基线规则，**Then** 可定位到可机械判定的定义句与「不重置基线」规则句（承载：FR-006、FR-012、FR-014；SC-003、SC-007）。

---

### User Story 4 - docs-utils validate 拥有可复用豁免清单/基线 (Priority: P2)

项目对 docs 空间运行 `docs-utils.py --action validate` 时，可以声明一份基线/豁免清单来记录已知的既有（上游快照）违规；validate 把违规分类为已知与新增，新增为零即通过，已知违规继续可见而不重复阻断。

**Why this priority**: 这是 backlog 行 391 的第一处缺陷；「零新增违规」判据今天无法由引擎直接给出，调用方（`expression-gates.md` 的 `G-plan-structure` / `G-implement-structure` 等）只能各写 diff 逻辑。

**Independent Test**: 在 fixture 文档空间中构造既有违规与新增违规，分别以带基线/无基线/畸形基线运行 validate，断言退出码、输出分类与生命周期读数。

**Acceptance Scenarios**:

1. **Given** 文档空间存在既有违规且提供了覆盖它们的基线声明，**When** 重复运行 validate，**Then** 新增违规为 0、退出 0，既有违规在输出中作为已知/豁免可见（承载：FR-008、FR-009、FR-011；SC-004）。
2. **Given** 同样的基线声明下出现一条不在基线内的新违规，**When** 运行 validate，**Then** 退出 1 且该违规被列为新增（承载：FR-008；SC-004）。
3. **Given** 某条既有违规的身份（如 detail/path/kind）发生变化或已被修复，**When** 运行 validate，**Then** 身份变化的条目被视为新增而不被旧基线吞掉；已修复违规的旧条目被报告为陈旧/已解决（承载：FR-009、FR-010；SC-004）。
4. **Given** 未提供基线声明（缺省调用）或基线文件畸形/不可读，**When** 运行 validate，**Then** 缺省调用保持既有行为（报告全部违规、非空退出 1）；畸形/不可读基线为输入错误（非零退出，不得当作空基线通过）（承载：FR-009、FR-011；SC-004）。

---

### User Story 5 - owner 接线与 gate-then-commit 读数可跑通 (Priority: P2)

`shared/workflow/expression-gates.md` 作为规则与门禁 owner 承载新增规则句并完成 `G-plan-structure` / `G-implement-structure` 的基线调用接线；gate-then-commit 的顺序与读数在 owner 中定义，端到端 fixture 可跑通。

**Why this priority**: brief §3 要求明确与 `expression-gates.md` 的接线与 OSOT 归属，并把「写入/门禁/提交」的顺序与读数定义清楚。

**Independent Test**: 检查 owner 文档的章节与算子行命令可被引擎 `--help` 接住；在 git fixture 中完整走「写入 → 提交前门禁 → 提交 → 复跑 → pointer-only 提交 → 复跑」场景。

**Acceptance Scenarios**:

1. **Given** `expression-gates.md` 的阶段算子表，**When** 读取 `G-plan-structure` / `G-implement-structure` 行，**Then** 其执行算子命令可解析、参数形态可被引擎 `--help` 接住，且指向可复用基线的调用形态（承载：FR-009、FR-012、FR-014；SC-007）。
2. **Given** `expression-gates.md` § 证据分级与 as-of，**When** 查找标记判定、untracked 基线、pointer-only 基线规则句，**Then** 三处规则句均在 owner 内可定位，其他位置只按路径引用（承载：FR-002、FR-004、FR-006、FR-014；SC-007）。
3. **Given** git fixture 中的新文档（完整新鲜标注），**When** 依次执行写入 → 提交前 evidence 门禁 → 提交 → 提交后复跑 → pointer-only 提交 → 复跑，**Then** 每次门禁退出 0；将标注改旧或加入基线外结构违规后，门禁非零退出（承载：FR-012、FR-013、FR-017；SC-005）。

---

### User Story 6 - 双身份源+镜像一致与接口兼容 (Priority: P2)

修正必须落框架源并经既有镜像机制到达 `.specify/` 运行时副本（本仓 self-hosting），源与镜像两形态行为一致；两个引擎的 CLI 与既有 JSON 输出契约保持兼容。

**Why this priority**: brief §2/§3 要求源+镜像落点清单与 CLI/接口契约保持；只改 `.specify/` 副本不会到达下游项目。

**Independent Test**: `sync-mirrors.py --check` 对触达对子零漂移；同一 fixture 在源形态与镜像形态运行结果一致；两脚本的 `-h`/`--help`/`--version`/未声明选项与既有 JSON 字段断言通过。

**Acceptance Scenarios**:

1. **Given** 框架源中的三份触达文件已修改，**When** 运行 `sync-mirrors.py --write` 与 `--check`，**Then** 触达对子（`scripts`、`skills/external`、`shared`）镜像与源一致且零漂移；镜像由生成器产出而非手改（承载：FR-016；SC-008）。
2. **Given** 同一 fixture 分别用源形态与镜像形态的引擎执行，**When** 比较输出与退出码，**Then** 行为一致（承载：FR-016、FR-018；SC-008）。
3. **Given** 两个脚本的 CLI，**When** 运行 `-h` / `--help` / `--version` 或传入未声明选项，**Then** 按 Script Interface Contract 应答（零副作用、单行身份、未声明选项非零退出），既有 action / faces / finding 规则名 / JSON 字段保持（承载：FR-011、FR-015、FR-018；SC-006）。
4. **Given** 既有守卫（含 reader / duplicate / count 面与 docs-utils 其他 action），**When** 经唯一入口 `scripts/bash/run-tests.sh` 运行，**Then** 相对冻结基线零新增失败、断言未被削弱（承载：FR-015、FR-017；SC-006、SC-010）。

---

### Edge Cases

- **行内代码形态**：单反引号 `` `证据：` ``、多反引号 code span（``` ``证据：`` ``` 等）、同一行行内代码与散文都出现标记（按散文标记判为注记行）；围栏代码块（``` / ~~~）继续整段跳过。
- **注记字段内含行内代码**：合法标注的 `source:` 经常是反引号命令（如 `` `pytest -q` exit 0 ``）；用于标记判定的行内代码剥离不得破坏 source/as-of 的解析。
- **`证据:` 半角冒号形态**：两种冒号形态都在 `GRADE_MARKERS` 中，剥离与判定对两者一致。
- **untracked 的多种「无提交历史」情形**：完全未跟踪文件、已 `git add` 未提交文件、被忽略但被显式 `--path` 指定检查的文件——都落在 FR-004 的无提交历史基线规则内；不得因 `git log` 空输出降级。
- **无任何提交的仓库**：仓库没有任何 `HEAD` 可比基线时，不得凭空捏造通过——保持显式 `not-evaluated` 降级（不接受空基线或 mtime；澄清裁定 Q1，A-02）。
- **非 git 上下文 / git 不可用**：保持既有 `not-evaluated` 降级（退出 1，绝不判通过；`--allow-degraded` 是唯一显式放宽）。
- **pointer-only 判定的边界**：提交同时包含指针改动与内容改动 → 视为内容变更提交（推进基线）；连续多次 pointer-only 提交 → 基线不变；提交信息措辞不参与判定；初次提交（内容提交）建立基线；仅空白/标点改动或无指针 token 变化 → 内容变更提交（保守，澄清裁定 Q2）。
- **路径含空格/非 ASCII**：git 查询与基线判定须正确引用路径，不因分词误判。
- **validate 基线的身份漂移**：同一路径的违规 `detail` 变化（如行号/目标文本变化）视为不同身份 → 新增（身份键 = `(kind, path, detail)` 精确多重集匹配，澄清裁定 Q3）；`--allow-special` 扩展后仍按同一分类流程判定。
- **validate 基线的缺失与畸形**：显式 `--baseline` 声明但文件缺失/不可读 → 输入错误（stderr 错误 + 退出 2）；格式非法或条目畸形 → 输入错误；不得静默按空基线通过；validate 缺省不自动加载任何基线文件。
- **validate 基线的生命周期**：validate 只读、绝不自动写基线；陈旧条目在读取时（`baseline.stale`）与更新时（`removed`）均可见，不得无声累积；更新经显式 `--action update-baseline` 输出 `added` / `removed` / `retained`；豁免项在输出中可见（不是通过、不是静默省略）。
- **gate-then-commit 跨日**：`as-of` 语义保持既有规则（等于基线日期为新鲜，早于基线为 stale）；同日提交后复跑不得翻转（「同日」= 新内容提交 `%cs` 与提交前基线同日，基线未推进；跨日提交推进基线，`as-of` 落在两基线之间时按既有 as-of 语义报 `as-of-stale`，属允许翻转）。
- **gate-then-commit 的失败侧**：过期 `as-of`、畸形标注、基线外新增结构违规仍必须阻断（非零退出）。
- **CLI 新旗标与 `--`**：新增旗标需进入脚本声明的选项词表（否则被当作未声明选项拒绝）；`--` 之后出现的未声明选项同样被拒绝（Script Interface Contract）。

## Requirements *(mandatory)*

### Functional Requirements

#### 委托承载

- **FR-001**: 本规格的 `**Input**` 字段 MUST 逐字承载派发简报 §1 的特性切片原文（backlog 行 374 与行 391 两条原文，含 `证据：` 标记、英文术语与反引号路径原样，不增删改、不翻译、不概括）；任何对委托的转述 MUST 遵守 Commission Fidelity（宪法 XXV，owner `shared/definitions/commission-fidelity-definitions.md`）。**可复算判据**：`**Input**` 引文包含两条原文字符串的逐字符子串（SC-009）。

#### 证据面注解行判定（US1）

- **FR-002**: `scripts/python/doc-consistency-check.py` 的 `evidence` 面 MUST 在**剥离行内代码后的散文视图**上判定一行是否为带标注的断言行：一行中 `证据：` / `证据:` 标记只出现于行内代码 span（单反引号或多反引号代码段）时，该行 MUST NOT 被视为带标注的断言行、MUST NOT 产生 evidence finding；围栏代码块按既有规则继续跳过。该语法句 MUST 落在唯一 owner `shared/workflow/expression-gates.md` § 证据分级与 as-of。**可复算判据**：仅含行内代码标记的行 → 0 finding、`evidence: pass`（SC-001）。
- **FR-003**: 当标记确实出现在散文中（行内代码之外）时，既有的五条证据规则与语法 MUST 原样适用（`grade-asof-unpaired` / `grade-invalid` / `as-of-malformed` / `as-of-stale` / `source-missing`；等级封闭三值 实测 / 推断 / 引用；`as-of YYYY-MM-DD`；`source:` 必填）；用于标记判定的行内代码剥离 MUST NOT 破坏合法标注字段中的行内代码（如 `` source: `pytest -q` exit 0 `` 的 source 值仍被正确解析）。**可复算判据**：五条既有规则的 fixture 全部维持原判；带反引号 source 的完整标注仍 pass（SC-001、SC-006）。

#### untracked 文件读数（US2）

- **FR-004**: 对位于 git 工作树内、尚无提交历史的受检 Markdown 路径（untracked、已 `git add` 未提交、或被忽略但经 `--path` 显式指定），`evidence` 面的 as-of 新鲜度判定 MUST 给出确定性评估，MUST NOT 仅因无提交历史就把该行降级为 `not-evaluated`；基线来源 MUST 来自 git 状态且确定性、可复算——**澄清裁定（Q1，2026-12-16）**：基线取 `HEAD` 提交日期（`git log -1 --format=%cs HEAD`，与 tracked 文件的 `%cs` 提交日期同钟），MUST NOT 使用文件系统 mtime 作为基线；对同一工作树内容，门禁（提交前，基线 = `HEAD` 日期）与**同日提交**后复跑的读数 MUST 一致（「同日」= 新内容提交的 `%cs` 与提交前基线同日，即 untracked 下与 `HEAD` 提交日期同日，基线未推进）；跨日提交推进基线，`as-of` 早于新基线 MUST 报 `as-of-stale`（既有 as-of 语义）。**可复算判据**：git 仓库内新建未跟踪文档（完整标注、as-of ≥ 基线）→ `evidence: pass`、退出 0、无 `not-evaluated` 降级（SC-002、SC-005）。
- **FR-005**: untracked 判定 MUST 保留失败信号与既有降级边界：未跟踪文件的 `as-of` 早于定义基线时 MUST 报告 `as-of-stale`；位于 git 工作树之外、git 不可用、或仓库尚无任何提交（unborn `HEAD`，无可比基线）时 MUST 保持既有 `not-evaluated` 降级（退出 1，绝不算通过，不伪造通过）。**可复算判据**：untracked + 过期 as-of → `as-of-stale`；非 git 目录 / 无 `HEAD` 仓库 → `not-evaluated`（SC-002）。

#### pointer-only commit 与 as-of 基线（US3）

- **FR-006**: `shared/workflow/expression-gates.md` § 证据分级与 as-of MUST 定义 **pointer-only commit（指针提交）**：针对某文件的、只改动指针/引用记号（如 owner 路径指针、Markdown 链接目标、路径引用）而不改动断言内容的提交；并 MUST 声明此类提交 MUST NOT 重置 as-of 基线——基线 MUST 取该文件最近一次非 pointer-only（内容变更）提交的日期。定义 MUST 可机械判定（对提交 diff 可判定），不得依赖提交信息措辞或人工标注。**澄清裁定（Q2，2026-12-16）**：机械判据 = 对提交相对首父的该文件旧/新全文做确定性 token 归一——去掉**指针 token**（Markdown 链接目标的 target、URL、含 `/` 的路径引用 token（可带 `#anchor`））与封闭的**指针框架词/标点**后，新旧剩余 token 序列逐项相等 **且** 指针 token 序列确有变化 → pointer-only；否则为内容变更提交；混合改动（指针+内容）、文件首次提交（无父版本）、仅空白/标点改动均按内容变更提交（保守侧，不误放内容改动）；封闭框架词集由 owner 成文。**可复算判据**：定义句在 owner 章节可定位且给出判定形态；fixture 见 SC-003。
- **FR-007**: `scripts/python/doc-consistency-check.py` 的 `evidence` 面 MUST 按 FR-006 的基线实现：一次 pointer-only commit MUST NOT 使既有完整标注被判 `as-of-stale`；一次内容变更提交 MUST 仍推进基线，早于新基线的 `as-of` MUST 仍报 `as-of-stale`。基线判定 MUST 由 git 历史确定性复算，MUST NOT 引入人工时间戳文件。**可复算判据**：pointer-only 提交后 `evidence: pass`；内容变更提交后旧 as-of → `as-of-stale`（SC-003）。pointer-only 的 diff 判据取 FR-006 的澄清裁定形态（token 归一，见 Q2）；该判据 MUST NOT 放宽「指针提交不重置基线、内容提交推进基线」两条。

#### docs-utils validate 豁免清单/基线（US4）

- **FR-008**: `skills/external/create-docs/scripts/docs-utils.py --action validate` MUST 支持可复用的 exemption list / baseline（豁免清单/基线）机制：validate 接受一个显式声明的基线/豁免输入（非交互、确定性），把每条违规按稳定身份分类为已记录（baseline/exempted）或新增（new）；已记录的既有违规 MUST NOT 作为新增违规重复阻断，未匹配的新增违规 MUST 仍使 validate 失败（退出 1）。未提供基线/豁免输入时，默认 validate 行为 MUST 保持不变（报告全部违规、非空即退出 1）。**可复算判据**：带基线时只有已知违规 → 退出 0 且新增为 0；出现基线外新违规 → 退出 1 且列为新增（SC-004）。
- **FR-009**: 豁免/基线的存储形态与匹配 MUST 由 `skills/external/create-docs/scripts/docs-utils.py`（及其随技能分发的引用文档 `skills/external/create-docs/references/engine-invocations.md` § Validate）拥有并成文：存储为仓库内单一、确定性、机器可读的 JSON 声明文件 `docs/.speckit/validate-baseline.json`（缺省落于 docs 机器区，**澄清裁定 Q3**），顶层对象含 `entries` 数组，每条目含稳定违规身份 `kind` / `path` / `detail`（非空字符串）与记录说明/依据字段 `note`（字符串）；匹配 MUST 为精确身份匹配——身份键 = `(kind, path, detail)` 三元组，按多重集计数一对一吸收（同身份违规超出基线条目数即计为新增；无归一化、无前缀/模糊匹配；身份变化的违规视为新增，不被旧条目吞掉）；文件缺失/不可读/格式非法/条目畸形 MUST 作为输入错误（非零退出，MUST NOT 静默当作空基线通过）。`shared/workflow/expression-gates.md` MUST 只按路径指针引用该形态，不复述其字段/格式。**可复算判据**：畸形/不可读基线 → 输入错误退出；身份变化的违规 → 新增而非豁免（SC-004、SC-007）。
- **FR-010**: 豁免/基线的生命周期 MUST 明确且可判定：validate 自身 MUST 保持只读（MUST NOT 自动写基线）；基线只能经显式更新/冻结入口创建或更新——**澄清裁定（Q3，2026-12-16）**：显式更新入口为 `--action update-baseline --root <R> [--baseline <FILE>] [--note <TEXT>] [--allow-special <NAME>…]`（缺省写 `<root>/docs/.speckit/validate-baseline.json`），输出 `added` / `removed` / `retained` 条目变化并保留留存条目的 `note`，MUST NOT 静默丢弃条目；已不存在违规的基线条目 MUST 被报告为陈旧/已解决（validate 输出的 `baseline.stale` 与 update 输出的 `removed` 均可见），不得静默堆积；豁免项在输出中 MUST 保持可见（不得静默省略；豁免不是通过）。**可复算判据**：重复 validate 不写盘；已修复违规的旧条目被报告为陈旧；豁免项出现在输出中（SC-004）。
- **FR-011**: validate 的输出与 CLI 契约：JSON 输出 MUST 保留既有的 `violations` 列表与键（缺省调用语义不变）；新增分类（已知/豁免 vs 新增、计数、基线路径）MUST 以增量字段呈现并文档化；既有动作集合与 `--allow-special` 语义不变；任何新增旗标/动作 MUST 满足 Script Interface Contract（`-h`/`--help`、`--version`、未声明选项非零退出）。**澄清裁定（Q3，2026-12-16）**：读取旗标拼写为 `--baseline <FILE>`（validate 缺省不自动加载基线；传入时保留 `violations` 全量列表并增量输出 `baseline` 对象：`path` / `known` / `new` / `stale` / `counts`）；带基线时退出码 = `new` 非空 → 1、`new` 为空 → 0（`known` / `stale` 可见但不阻断）；基线文件缺失/不可读/格式非法 → 输入错误（stderr 错误 + 退出 2，不输出成功 JSON）；新增动作 `update-baseline` 与新增旗标（`--baseline`、`--note`）进入声明选项词表并由 `--help` 可见。**可复算判据**：既有 `test_docs_utils_cli.py` 断言不削弱；新旗标被 `--help` / `--version` / 未声明选项契约覆盖（SC-004、SC-006、SC-008）。

#### expression-gates.md 接线与 gate-then-commit（US5）

- **FR-012**: `shared/workflow/expression-gates.md` MUST 完成接线与读数定义：(a) 阶段算子表 `G-plan-structure` 与 `G-implement-structure` 行的「零新增违规」判据 MUST 指向可复用基线/豁免的调用形态（命令与参数可被引擎 `--help` 接住），而非让调用方各自外挂 diff；(b) `## 证据分级与 as-of` MUST 承载 FR-002 / FR-004 / FR-006 的规则句；(c) `## 结构/链接/构建只是必要条件` MUST 与可复用基线机制一致（2026-10-24 快照可保留为 dated 记录，但不得与机制句冲突）；(d) 文件 MUST 定义 gate-then-commit 顺序与读数：写入/编辑 → 门禁（对工作树内容判定）→ 提交，且门禁 MUST 可在提交存在之前完成判定（不得要求先提交后过门禁）。**澄清裁定（Q4，2026-12-16）**：顺序固定为「写入/编辑（工作树）→ 门禁（对工作树内容判定，不要求先有提交）→ 提交 → 提交后复跑同一命令」；「提交后复跑一致」= 同一工作树内容下提交前与提交后的读数三元组相同：退出码、evidence face 状态、finding `(rule, path, line)` 集与 degradation `(status, path, line, reason)` 集；同日提交不翻转（「同日」= 新内容提交的 `%cs` 与提交前基线同日，基线未推进）；跨日提交推进基线，`as-of` 早于新基线 → `as-of-stale`（既有 as-of 语义，两基线之间的 `as-of` 允许翻转）。**可复算判据**：owner 文档可定位上述四处；算子行命令形态经既有算子表守卫成立（SC-005、SC-007）。
- **FR-013**: gate-then-commit 端到端流程 MUST 可在 git fixture 仓库跑通：写入带完整新鲜证据标注的新文档 → 提交前运行 evidence 门禁退出 0 → 提交 → 提交后复跑仍退出 0；随后 pointer-only 提交后复跑仍退出 0；任一过期/畸形标注、或 validate 基线外新增违规 MUST 阻断（非零退出）。**可复算判据**：端到端 fixture 场景逐步断言成立（SC-005）；提交前后读数一致的定义见 FR-012 Q4。

#### OSOT 归属与值域保持

- **FR-014**: OSOT 归属 MUST 保持单一定义点：证据语法与 as-of / untracked 基线 / pointer-only 基线 / gate-then-commit 规则句归 `shared/workflow/expression-gates.md`；evidence 面机械判定归 `scripts/python/doc-consistency-check.py`；validate 引擎、豁免/基线存储形态与旗标归 `skills/external/create-docs/scripts/docs-utils.py`（及其技能引用文档 `skills/external/create-docs/references/engine-invocations.md` § Validate，`--help` 为旗标词表 owner）——`engine-invocations.md` § Validate 是该事实的 owner 文档，允许并 MUST 新增/更新基线 schema 与旗标说明的成文小节；其余既有 owner 页（`skills/external/create-docs/SKILL.md` 及 `engine-invocations.md` § Validate 之外的引用文档）只允许必要的指针加法；其他位置（命令模板、其他技能文档、特性文档）MUST 以路径指针引用，MUST NOT 复述面表、阈值或枚举。**澄清裁定（Q5，2026-12-16）**：四条规则句唯一定义点 = `shared/workflow/expression-gates.md`（§ 证据分级与 as-of 及其同文件 gate-then-commit 规则句）；`expression-gates.md` 只按路径指针引用 validate 基线形态、不复述字段/格式。**可复算判据**：各规则定义点计数为 1；指针可解析（SC-007）。
- **FR-015**: 既有边界与值域 MUST 保持不变：证据等级封闭三值、注记语法（除标记判定外）、`doc-consistency-check.py --action structure` 的 `structure-baseline.txt` 机制、`shared/workflow/evidence-step.md` 的七态与 `shared/guidelines/single-run-evidence.md` 的值域、六面封闭集与算子 id、`shared/guidelines/confirmation-gates.md` 判据 MUST NOT 被重定义、合并或放宽。**可复算判据**：相关既有断言与结构守卫不回退（SC-006、SC-010）。

#### 双身份落点、接口兼容与守卫（US6）

- **FR-016**: 自托管双身份落点 MUST 明确：全部行为与规则修正 MUST 先落框架源（`scripts/python/doc-consistency-check.py`、`skills/external/create-docs/scripts/docs-utils.py`、`shared/workflow/expression-gates.md` 及随技能/共享分发的引用文档）；`.specify/` 运行时镜像 MUST 由既有 `scripts/python/sync-mirrors.py` 生成（不得手改），触达的对子（`scripts → .specify/scripts` 严格对子、`skills/external → .specify/skills` 扁平投影、`shared → .specify/shared`）MUST 与源一致；源与镜像两种形态行为一致；下游项目经既有镜像/init 分发收到修正。**可复算判据**：`sync-mirrors.py --check` 对触达对子零漂移；两形态执行结果一致（SC-008）。
- **FR-017**: 自动化守卫 MUST 覆盖全部修正行为，且经唯一测试入口 `scripts/bash/run-tests.sh` 运行、确定性、无网络：至少包含行内代码标记（红/绿）、untracked 基线（pass / stale / 非 git）、pointer-only 提交与内容提交（pass / stale）、validate 基线分类与生命周期（已知 / 新增 / 畸形 / 陈旧）、gate-then-commit 端到端、两脚本 CLI 接口契约。既有测试若钉住了缺陷行为，仅可将其断言更新为修正后的行为；MUST NOT 削弱任何既有断言；既有相关测试相对冻结基线零新增失败。**可复算判据**：守卫红/绿用例逐项成立；失败名基线差 `comm -13` 为空（SC-001…SC-006、SC-010）。
- **FR-018**: CLI 与输出接口契约 MUST 兼容：两个脚本 MUST 保持 Script Interface Contract（`-h`/`--help` 零副作用、`--version` 单行身份、未声明选项非零退出含 `--` 之后）；`doc-consistency-check.py` 既有 action（`verify` / `structure`）、faces（`reader` / `evidence` / `duplicate` / `count`）、verify JSON 字段（`action` / `checked_at` / `scope` / `faces` / `findings` / `count_check` / `degradations`）与五条 evidence 规则名 MUST 保持；新增字段 MUST 为增量（或给出明确迁移说明）；退出码语义 0/1/2 保持。**可复算判据**：`test_doc_consistency_checker.py` 与 `test_docs_utils_cli.py` 既有断言保持通过（除按 FR-017 更新为修正行为的条目）；CLI 契约守卫通过（SC-006、SC-008）。
- **FR-019**: 边界与非目标：MUST NOT 新增守护进程、常驻服务、linter 服务、第二登记/分类数据文件或新 `/speckit.*` 命令；MUST NOT 改写既有 spec 目录、历史记录或无关 owner 页；MUST NOT 批量重写/重盖既有文档的证据标注；MUST NOT 更改既有违规 kind、结构基线值或既有门禁阈值；MUST NOT 修改工作树未暂存状态或执行自动提交；MUST NOT 引入网络依赖。**可复算判据**：变更集范围审计与结构化搜索无新增机制（SC-010）。
- **FR-020**: 新增/修改的规范正文 MUST 满足写作纪律：在 `shared/` 定义处的核心概念与章节标题按 Bilingual Expression 双语形态；面向人的消息遵守 User-Facing Comprehension；任何包含性/稳定性声明按 Closed-Set Claims 五要件书写（基线参照物、比较单元、可派生允许差异集、补集断言与结构不变量、无未定义聚合词）——本规格 SC-010 按其书写。**可复算判据**：守卫/评审抽查；SC-010 可判定。

### 显式排除项（Out of Scope）

- **不新增服务或机制**：不新增守护进程、常驻服务、linter 服务、登记/跟踪系统、第二分类数据文件或新 `/speckit.*` 命令（FR-019，宪法 IX）。
- **不改证据等级与注记语法**：等级封闭三值、`as-of`/`source:` 语法与五条规则名不变；只修注解行判定（行内代码剥离）与基线来源（untracked / pointer-only）（FR-003、FR-015）。
- **不合并两套基线**：`doc-consistency-check.py --action structure` 的 `structure-baseline.txt` 与 `docs-utils.py --action validate` 的豁免/基线是不同主题的不同机制，不合并、不互替（FR-015、A-14）。
- **不批量重盖既有证据标注**：既有文档的 `as-of` 标注不因本线批量重写；`pointer-only` 规则只改变基线计算（FR-007、FR-019）。
- **不改写既有 spec 与无关 owner 页**：既有 spec 目录不被改写；`engine-invocations.md` § Validate 作为豁免/基线存储形态与旗标的 owner 文档允许成文（新增/更新）schema 与旗标说明小节；其余 `expression-gates.md` 之外的 owner 页（如 `skills/external/create-docs/SKILL.md`）仅允许必要的指针加法（FR-014、FR-019）。
- **不改六面/算子/确认门控**：六面封闭集、算子 id、阶段集合、`confirmation-gates.md` 判据与阈值不变（FR-015）。
- **不自动提交/不改工作树状态**：门禁与 validate 只读；不自动暂存、提交或清理（FR-010、FR-019）。
- **requirements 阶段不跑测试**：本阶段为文档型阶段，测试预算 `status=not-run-docs-only`（A-07）。

### Key Entities

- **Annotated Assertion Line（带标注断言行）**：散文中出现 `证据：` / `证据:` 标记的行；判定在剥离行内代码后的散文视图上完成（FR-002）。
- **Inline Code Span（行内代码 span）**：单反引号或多反引号代码段；其中出现的标记字面量不构成注记行（FR-002）。
- **Evidence Face（证据面）**：`doc-consistency-check.py` 的 `evidence` 面，产出五条规则的 finding 与 `not-evaluated` 降级（FR-002…FR-005）。
- **As-of Baseline（as-of 基线）**：用于判定 `as-of-stale` 的日期基线；tracked 文件取最近一次非 pointer-only 提交日期，untracked 文件取确定性 git 派生基线（FR-004、FR-006、FR-007）。
- **Pointer-only Commit（指针提交）**：只改动指针/引用记号而不改断言内容的提交；不重置 as-of 基线（FR-006、FR-007）。
- **Exemption / Baseline Store（豁免/基线存储）**：docs-utils validate 消费的仓库内机器可读声明文件，记录按稳定身份匹配的既有违规（FR-008…FR-010）。
- **Zero-new-violation Reading（零新增违规读数）**：validate 把违规分类为已知/豁免与新增后的读数；新增为零即通过（FR-008、FR-012）。
- **Gate-then-commit Flow（写入→门禁→提交流程）**：写入/编辑 → 对工作树内容运行门禁 → 提交 → 复跑一致的顺序与读数（FR-012、FR-013）。
- **Source / Mirror Projection（源/镜像投影）**：框架源经 `sync-mirrors.py` 投影到 `.specify/` 运行时副本的双身份关系（FR-016）。

### Assumptions（对开放点的缺省裁决，clarify 阶段可推翻）

- **A-01 委托原文与语言**：派发简报 §1 的两条 backlog 原文即委托切片，逐字进入 `**Input**`（FR-001）；原文及其语言为 canonical；FR/SC 是对委托的可判定解读，不替代原文。
- **A-02 untracked 基线口径（clarify 裁定 Q1）**：untracked／已 `git add` 未提交／被忽略但显式 `--path` 的 git 工作树内文件以 `HEAD` 提交日期（`git log -1 --format=%cs HEAD`）为 as-of 基线（git 派生、确定性、可复算；不使用文件系统 mtime）；仓库无任何提交（unborn `HEAD`）时保持显式 `not-evaluated` 降级而不伪造通过；口径由 `shared/workflow/expression-gates.md` § 证据分级与 as-of 成文（FR-004、FR-005）。
- **A-03 pointer-only 判据形态（clarify 裁定 Q2）**：机械判据 = 旧/新全文 token 归一后比较——去掉指针 token（链接目标、URL、路径引用）与封闭指针框架词/标点后剩余 token 序列相等且指针 token 有变化 → pointer-only；混合改动、首次提交、仅空白/标点改动按内容变更；token 归一词法与框架词封闭集由 owner 成文；不得改变「指针提交不重置基线、内容提交推进基线」（FR-006、FR-007）。
- **A-04 validate 基线存储形态（clarify 裁定 Q3）**：单一声明文件 `docs/.speckit/validate-baseline.json`（JSON 对象 `entries[]`，条目字段 `kind` / `path` / `detail` / `note`）；读取旗标 `--baseline <FILE>`（validate 缺省不自动加载）；显式更新入口 `--action update-baseline --root <R> [--baseline <FILE>] [--note <TEXT>]`；身份键 `(kind, path, detail)` 精确多重集匹配；存储形态/schema 成文于 docs-utils 侧（`--help` + `skills/external/create-docs/references/engine-invocations.md` § Validate；后者为 owner 成文面，允许新增/更新基线 schema 与旗标小节）（FR-008、FR-009、FR-010）。
- **A-05 gate-then-commit 顺序（clarify 裁定 Q4）**：写入/编辑 → 门禁（对工作树内容判定，不要求先提交）→ 提交 → 提交后复跑同一命令；「一致」= 退出码、evidence face 状态、finding `(rule, path, line)` 集与 degradation `(status, path, line, reason)` 集相同（「同日」= 新内容提交 `%cs` 与提交前基线同日 → 不翻转；跨日提交推进基线 → 既有 as-of 语义，`as-of` 早于新基线 → `as-of-stale`）（FR-012、FR-013）。
- **A-06 owner 归属（clarify 裁定 Q5）**：四条规则句（标记判定、untracked 基线、pointer-only 定义与基线、gate-then-commit 顺序/读数）归 `shared/workflow/expression-gates.md`；evidence 面机械判定归 `scripts/python/doc-consistency-check.py`；validate 引擎、豁免/基线存储形态与旗标归 `skills/external/create-docs/scripts/docs-utils.py` 与其 `references/engine-invocations.md` § Validate（该 § Validate 为 owner 成文面，允许新增/更新基线 schema 与旗标小节）；其余既有 owner 页（如 `skills/external/create-docs/SKILL.md`）仅允许必要的指针加法；`expression-gates.md` 只按路径指针引用基线形态、不复述字段/格式（FR-014）。
- **A-07 测试与证据**：守卫与场景证据在后续阶段采集；requirements 阶段为文档型阶段，E3 记录 `status=not-run-docs-only`（六字段）。
- **A-08 特性绑定（clarify 裁定 Q6）**：固定身份 129 按派发简报 §0 建立；Feature 129 注册为 `Draft`；clarify 按 reuse-first 门复扫候选 037/069/077/124/125（Implemented ×2 + Ready for Review ×3），无候选以本特性为职责 → **保留绑定 129、不改绑**（§ Related Feature、§ Clarifications Session 2026-12-16）。
- **A-09 注册时机**：`.specify/features.md` 的 129 行（`**Total Features**` 120 → 121）与 `.specify/features/129-docs-evidence-gate.md` 在本阶段同趟建立。
- **A-10 本线范围**：只改框架源 + 本仓 live 副本 + 本特性产物；既有 spec、历史特性行与无关既有 owner 页正文不重写（`engine-invocations.md` § Validate 的 owner 成文小节、指针加法与守卫钉值除外）。
- **A-11 细节定稿（clarify 裁定 Q2/Q3）**：旗标拼写（`--baseline`、`--note`）、基线文件名（`docs/.speckit/validate-baseline.json`）、pointer-only diff 判据形态与 `update-baseline` 入口已由 clarify 定稿（见 § Clarifications）；plan 只可细化实现落点，MUST NOT 改变 FR-002…FR-013 的语义与可判定判据。
- **A-12 非 git 降级**：非 git 工作树或 git 不可用时，evidence 面保持既有 `not-evaluated` 降级（FR-005）。
- **A-13 上游快照违规的含义**：validate 基线解决的是「项目既有（上游快照）违规不被每次重复当作新增」；本仓当前 `--action validate --root .` 实测 `violations = []`（2026-12-16），机制须对任意项目成立（FR-008）。
- **A-14 两套基线不合并**：`structure-baseline.txt` 与 validate 基线存储互不替代（FR-015）。
- **A-15 旧测试钉值（clarify 裁定 Q7）**：复核现有守卫——仅非 git 上下文的 `not-evaluated` 断言在位（`test_c04_evidence_asof_stale_not_evaluated_outside_git`、`test_c08_not_evaluated_is_never_a_pass`、`test_asof_staleness_outside_git_is_not_evaluated_with_reason`），修订后仍成立、MUST NOT 改动；未发现「git 仓库内无提交历史 → not-evaluated」的既有断言（`grep 'no commit history' tests/` 零命中）、也未发现 pointer-only/行内代码标记的缺陷钉值。仅当实现时发现断言钉住缺陷行为时，才可按 FR-017 将该断言更新为修正后的行为并披露；其他断言不得削弱（FR-017）。
- **A-16 无新增外部依赖**：修正与守卫只依赖 CPython 标准库、pytest 与 git CLI（见 Runtime Stack）。

### Runtime Stack & Dependency Ownership

*Owner: `shared/workflow/acceptance-hardening.md` § Runtime Stack & Dependency Ownership（列集按列名读取；`Form` 封闭域为 `in-scope` / `signed-contract` / `user-waived`）。本特性为 `execution` 类，节与数据行均必填；`Premises` 列引用的 `EP-NNN` 见下一节。*

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython 与 `pytest` 运行器（守卫收集与执行） | signed-contract | CPython / pytest 上游；本仓既有唯一入口只消费 | `pyproject.toml` 既有 `requires-python = ">=3.8"`（实测 2026-12-16）；零新增第三方依赖 | `scripts/bash/run-tests.sh` | 守卫经唯一入口运行，失败名相对冻结基线零新增（SC-001…SC-006、SC-010） | FR-017, FR-018 | EP-003 |
| RS-002 | Git CLI 历史、状态与 diff（`git log` / `git status` / `git show`） | signed-contract | Git 上游；本环境实测可用 | `git --version` 实测 `2.43.5`（2026-12-16）；零新增依赖 | `scripts/bash/common.sh` | untracked 与 pointer-only 基线判定在 fixture 中确定性复算一致（SC-002、SC-003、SC-005） | FR-004, FR-005, FR-006, FR-007, FR-013 | EP-002, EP-006 |
| RS-003 | 镜像同步（框架源 → `.specify/` 镜像） | signed-contract | 本仓既有脚本（只消费，零改动） | `scripts/python/sync-mirrors.py` 在位（实测 2026-12-16） | `scripts/python/sync-mirrors.py` | `--check` 对触达对子零漂移；镜像由生成器产出（SC-008） | FR-016 | EP-004 |
| RS-004 | evidence 面引擎（`doc-consistency-check.py` 的 `evidence` 面） | in-scope | 本特性 | 不适用（仓内脚本交付） | — | 行内代码标记 / untracked 基线 / pointer-only 基线行为由守卫逐项验证（SC-001、SC-002、SC-003） | FR-002, FR-003, FR-004, FR-005, FR-007, FR-018 | EP-001 |
| RS-005 | docs-utils validate 引擎与豁免/基线存储 | in-scope | 本特性 | 不适用（仓内脚本与引用文档交付） | — | 基线分类/生命周期/CLI 契约由守卫验证；存储形态成文（SC-004、SC-006、SC-007） | FR-008, FR-009, FR-010, FR-011 | EP-001 |
| RS-006 | 门禁 owner 规则句与接线（`expression-gates.md`） | in-scope | 本特性 | 不适用（仓内共享文档交付） | — | owner 章节与算子行可定位、命令可被 `--help` 接住、单一定义点（SC-007） | FR-006, FR-012, FR-014, FR-015 | EP-001, EP-005 |
| RS-007 | 确定性守卫与端到端场景（pytest 契约/单元/场景测试） | in-scope | 本特性 | 不适用（仓内测试交付） | — | 红/绿用例逐项成立、确定性、无网络、经唯一入口运行（SC-001…SC-006、SC-010） | FR-013, FR-017 | EP-003, EP-005 |
| RS-008 | 技能/共享镜像运行形态（`.specify/skills` / `.specify/shared`） | signed-contract | 本仓既有生成器（只消费，零改动） | `scripts/python/sync-mirrors.py` 在位（实测 2026-12-16） | `scripts/python/sync-mirrors.py` | 源形态与镜像形态执行同一 fixture 结果一致（SC-008） | FR-016 | EP-004 |

**不占 RS 行的 FR 及可判定的不适用理由**（本段是这些 FR 的「无运行时能力」判据）：FR-001（`**Input**` 字段的逐字文本义务）、FR-010 与 FR-019 的范围/生命周期约束中不消费运行时能力的部分（文档与流程纪律义务）、FR-020（写作合规）不消费运行时能力；它们的验收分别由 SC-009、SC-004、SC-010 承载。按 owner 的列集语义（`Capability` = 本特性消费或交付的运行时能力），这些 FR 不占 RS 行；任何后续把其中之一接到运行时能力上的变更，MUST 同时补一行 RS 并补该行的 `Joint acceptance`。

### Execution Premises

*Owner: `shared/workflow/acceptance-hardening.md` § Execution Premises（列集、`Status` 封闭域 `verified` / `unverified` / `falsified`、`Decision` 仅在 `falsified` 时必填）。本节在 `requirements.md` 中只声明本特性所站立的 `EP-NNN` 及其陈述；这些 id 的 `Evidence` / `Status` / `Decision` 权威读数由 plan 阶段的 `plan.md` § Execution Premises 拥有并测量。*

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| EP-001 | `expression-gates.md` 与两个引擎可被修正，且既有结构/算子/CLI 守卫允许同趟更新与新增断言 | § 现状锚点（三文件在位、190/1756/1008 行；2026-12-16 实测） | verified | — |
| EP-002 | Git CLI 可提供提交历史与 diff，从而可确定性计算 untracked 与 pointer-only 基线 | § 现状锚点探针 2/3（`git log --format=%cs` / 提交序列读数；git 2.43.5；2026-12-16 实测） | verified | — |
| EP-003 | 唯一测试入口 `scripts/bash/run-tests.sh` 能收集新增守卫，且既有失败名可冻结为名字级基线 | 待 plan/implement 实测收集与基线冻结 | unverified | — |
| EP-004 | `sync-mirrors.py` 的镜像对子覆盖三份触达文件的源与镜像投影，并可 `--check`/`--write` | § 现状锚点（`MIRROR_PAIRS` 与三份 `cmp` 一致；2026-12-16 实测） | verified | — |
| EP-005 | 既有相关守卫模块在位且允许扩展与同趟更新缺陷钉值 | § 现状锚点（六模块合计 102 个 `def test_`；2026-12-16 实测） | verified | — |
| EP-006 | pytest `tmp_path` + `git init` 可稳定构造 untracked / pointer-only / 提交日期 fixture | § 现状锚点探针 2/3（本阶段已在受制裁临时根实测；2026-12-16） | verified | — |

### Inherited Blockers

本节是 plan 侧表，owner 为 `shared/workflow/acceptance-hardening.md` § Inherited Blockers；`requirements.md` 不建表、不抽取、不处置。plan 阶段 MUST 在 `plan.md` 的该节以 owner 的声明标记写出依赖集（候选为本规格 § Related Feature 列出的 `037` / `069` / `077` / `124` / `125`），并按 owner 的三源抽取集逐条处置。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 证据面注解行判定修正可验证：仅行内代码含 `证据：` / `证据:` 的行（含多反引号 span）→ 0 finding、`evidence: pass`、退出 0；散文含标记的行 → 既有五条规则照常触发；合法标注中 `` source: `...` `` 内的行内代码仍被正确解析（承载：FR-002、FR-003；判据：fixture 守卫断言逐项成立；证据指针：守卫测试输出） **Path**: final
- **SC-002**: untracked 文件可确定性判定且边界不变：git 工作树内无提交历史的文档（完整标注、as-of 不早于基线）→ `evidence: pass`、退出 0、无 `not-evaluated` 降级；同文件 as-of 早于基线 → `as-of-stale`；非 git 上下文 → 仍 `not-evaluated`、退出 1 且 `--allow-degraded` 为唯一显式放宽（承载：FR-004、FR-005；判据：三种 fixture 的 face 状态、findings、degradations 与退出码；证据指针：守卫测试输出与对比读数） **Path**: final
- **SC-003**: pointer-only commit 不重置 as-of 基线：fixture 中内容提交（as-of = 提交日）→ `evidence: pass`；随后 pointer-only 提交（仅改指针/链接）→ 仍 `evidence: pass`、无 `as-of-stale`；随后内容变更提交 → 旧 as-of 报 `as-of-stale`（承载：FR-006、FR-007；判据：提交序列 × 三次门读数；证据指针：fixture 提交日志与门输出） **Path**: final
- **SC-004**: docs-utils validate 豁免/基线机制可判定：已有违规 + 基线声明 → validate 重复运行新增为 0、退出 0，已知违规在输出中可见（不计新增）；出现基线外新违规 → 退出 1 且列为新增；身份变化的违规 → 新增；已修复违规的基线条目被报告为陈旧；畸形/不可读基线 → 输入错误非零退出；缺省（无基线）调用行为与既有断言一致（承载：FR-008、FR-009、FR-010、FR-011；判据：各场景退出码与 JSON 分类字段；证据指针：守卫测试输出） **Path**: final
- **SC-005**: gate-then-commit 端到端可跑通：git fixture 中新文档完整标注 → 提交前 evidence 门禁退出 0 → 同日提交（「同日」= 新提交 `%cs` 与提交前基线同日，基线未推进）→ 提交后复跑退出 0；跨日提交按既有 as-of 语义（`as-of` 早于新基线 → `as-of-stale`，两基线之间的 `as-of` 允许翻转）；pointer-only 提交后仍退出 0；过期/畸形标注或基线外新增违规仍非零退出（承载：FR-004、FR-012、FR-013、FR-017；判据：端到端场景逐步断言；证据指针：场景测试输出） **Path**: final
- **SC-006**: CLI 与接口兼容：两脚本 `-h`/`--help` 零副作用、`--version` 单行身份、未声明选项非零退出；既有 action / faces / finding 规则名 / JSON 字段 / 退出码语义保留；新字段为增量或已文档化迁移；既有契约测试（除按 FR-017 更新为修正行为者）保持通过；既有相关守卫相对冻结基线零新增失败（承载：FR-003、FR-011、FR-015、FR-017、FR-018；判据：CLI 契约守卫输出、既有测试输出与基线 `comm -13` 为空；证据指针：契约测试输出与基线比较读数） **Path**: supporting
- **SC-007**: OSOT 单定义点与接线：标记判定、untracked 基线、pointer-only 基线、gate-then-commit 顺序/读数四条规则句各只有一个定义点且落在 `shared/workflow/expression-gates.md`；validate 存储形态/旗标定义点只有一个且落在 docs-utils 侧；`G-plan-structure` / `G-implement-structure` 接线命令可被引擎 `--help` 接住；其他位置仅指针（承载：FR-006、FR-009、FR-012、FR-014；判据：定义点检索计数、指针解析、算子表守卫输出；证据指针：检索命令输出与守卫输出） **Path**: supporting
- **SC-008**: 双身份源与镜像一致：触达的框架源文件与 `.specify/` 镜像经 `sync-mirrors.py --check` 零漂移、镜像由生成器产出（不手改）；源形态与镜像形态执行同一 fixture 结果一致（承载：FR-011、FR-016、FR-018；判据：`--check` 输出、`cmp`/投影校验、两形态执行输出；证据指针：镜像检查记录与双形态执行输出） **Path**: supporting
- **SC-009**: 委托原文逐字承载：`**Input**` 引文包含派发简报 §1 两条 backlog 原文的逐字符子串（含 `证据：` 与反引号路径原样，无改写/摘要/翻译）；证据记录在 `test-evidence/`（承载：FR-001；判据：逐字符比对差为空；证据指针：`test-evidence/verbatim-check.txt`） **Path**: supporting
- **SC-010**: 范围闭合与写作合规（closed-set-claims 五要件）：基线参照物 = feature base 提交 `3152eaa21`；比较单元 = `plan.md` 声明的产物类（框架源脚本、共享规则文档、技能引用文档、测试模块、特性产物/证据类）；允许差异集 = `plan.md` § Expected Artifact Set 的具名成员（按被编辑源经依赖映射派生，或由守卫测试钉住）∪ 本特性规格子树证据类；允许集之外与基线逐字节一致；允许集之内通过结构不变量（语法、无未展开占位、既有节/算子表序不变、指针可解析）；未定义聚合词清零；新增机制/服务/数据文件为零（承载：FR-015、FR-017、FR-019、FR-020；判据：变更集与允许集之差为空 + 搜索/扫描读数 + 结构不变量；证据指针：变更集清单与扫描输出） **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 守卫测试中三类 fixture 的 evidence 面输出（findings、faces、退出码）；逐项红/绿断言。
- **SC-002 Source**: git fixture 中 untracked（新鲜/过期）与非 git 三种情形的 JSON payload（faces、degradations、退出码）。
- **SC-003 Source**: fixture 仓库的提交序列日志（`git log --format='%cs %s'`）与各节点 evidence 面输出。
- **SC-004 Source**: docs-utils validate 在基线/新违规/身份变化/已修复/畸形/缺省场景的 JSON 输出与退出码。
- **SC-005 Source**: 端到端 gate-then-commit 场景测试的分步输出与退出码。
- **SC-006 Source**: CLI 契约守卫输出（`--help`/`--version`/未声明选项）；既有测试模块输出与冻结失败名基线 `comm -13` 读数。
- **SC-007 Source**: 定义点检索命令输出、指针解析记录、`test_expression_gates_doc.py` / `test_expression_gate_wiring.py` 输出。
- **SC-008 Source**: `sync-mirrors.py --check` 输出、`cmp`/投影校验记录、源/镜像两形态执行输出。
- **SC-009 Source**: 派发简报 §1 与 `**Input**` 引文的逐字符比对命令与输出（`test-evidence/verbatim-check.txt`）。
- **SC-010 Source**: 相对 `3152eaa21` 的变更集清单与逐文件归类、`plan.md` 的 Expected Artifact Set、结构化搜索与扫描读数。

## Clarifications

### Session 2026-12-16（无人值守 clarify 阶段，Mode A，自行裁决并记录）

- Q: untracked／无提交历史文件的 as-of 基线取什么 git 派生读数，无 HEAD 仓库与 git 外部的降级边界如何裁定？ → A: 基线取 `HEAD` 提交日期（`git log -1 --format=%cs HEAD`，与 tracked 文件的 `%cs` 提交日期同钟）；适用于未跟踪、已 `git add` 未提交、被忽略但显式 `--path` 指定的 git 工作树内路径；不使用文件系统 mtime。仓库无任何提交（unborn `HEAD`）、非 git 目录或 git 不可用一律保持 `not-evaluated` 降级（退出 1，`--allow-degraded` 为唯一显式放宽）。提交前（untracked，基线 = HEAD 日期）与同日提交后（tracked，最近内容提交日为同日）读数一致（「同日」= 新内容提交 `%cs` 与 HEAD 提交日期同日，基线未推进）（FR-004、FR-005、SC-002、SC-005；A-02）。
- Q: pointer-only commit 的机械 diff 判据（token 归一形态）如何界定「只改指针/引用记号而不改断言内容」并避免误放内容改动？ → A: 对提交相对首父的该文件旧/新全文做确定性 token 归一：去掉**指针 token**（Markdown 链接目标的 target、URL、含 `/` 的路径引用 token（可带 `#anchor`））与封闭的**指针框架词/标点**（由 owner 成文，至少覆盖 `owner` / `指针` / `pointer` / `路径` / `路径引用` / `见` / `see` / `reference` / `ref` / `链接` / `path` 等引导词）后，新旧剩余 token 序列逐项相等 **且** 指针 token 序列确有变化 → pointer-only；否则为内容变更提交。混合改动（指针+内容）、文件首次提交（无父版本）、仅空白/标点改动均按内容变更提交（保守侧，不误放内容改动）；不读提交信息措辞。基线取该文件最近一次非 pointer-only（内容变更）提交的 `%cs` 日期（FR-006、FR-007、SC-003；A-03）。
- Q: docs-utils validate 豁免/基线的存储形态、文件名、旗标拼写、身份匹配键、显式更新入口与输出/退出语义如何裁定？ → A: 存储 = `docs/.speckit/validate-baseline.json` 单一声明文件（JSON 对象 `entries[]`，每条 `kind` + `path` + `detail` + `note`；前三者非空字符串，`note` 为字符串）；读取旗标 `--baseline <FILE>`（validate 缺省不自动加载——不传时输出与退出码逐字不变）；身份键 = `(kind, path, detail)` 精确多重集一对一匹配（无归一化/模糊；同身份超出条目数计新增）；显式更新入口 = 新动作 `--action update-baseline --root <R> [--baseline <FILE>] [--note <TEXT>] [--allow-special <NAME>…]`（缺省写 `<root>/docs/.speckit/validate-baseline.json`，输出 `added` / `removed` / `retained` 条目变化，保留留存条目的 `note`，移除已修复条目但显式列出）。validate 只读（不写盘）；带基线输出保留 `violations` 原键并新增 `baseline` 对象（`path` / `known` / `new` / `stale` / `counts`）；退出码 = `new` 非空 → 1、`new` 为空 → 0（`known` / `stale` 可见但不阻断）；基线文件缺失/不可读/格式非法/条目畸形 → 输入错误（stderr 错误 + 退出 2，不当作空基线通过）；`stale` 基线条目读取时报告（`baseline.stale`）、更新时列为 `removed`，不静默堆积（FR-008…FR-011、SC-004、SC-006；A-04、A-11）。
- Q: gate-then-commit 的顺序与「提交后复跑一致」的读数定义如何裁定？ → A: 顺序固定为「写入/编辑（工作树）→ 门禁（对工作树内容判定，不要求先有提交）→ 提交 → 提交后复跑同一命令」；「一致」= 同一工作树内容下提交前与提交后的读数三元组完全相同：退出码、evidence face 状态（`pass` / `fail` / `not-evaluated`）、finding `(rule, path, line)` 集与 degradation `(status, path, line, reason)` 集；同日提交不翻转（「同日」= 新内容提交的 `%cs` 与提交前基线同日：untracked 即与 HEAD 提交日期同日，提交前基线 = HEAD 日期、提交后基线 = 同一日期；tracked 内容改动即与该文件最近内容提交日同日），跨日提交推进基线并按既有 as-of 语义重判（`as-of` 早于新基线 → `as-of-stale`；`as-of` 落在两基线之间、常规即 `[旧基线日, 新提交日)` 时由提交前新鲜翻转为提交后 stale 属允许的确定性行为）。pointer-only 提交后复跑仍退出 0；过期/畸形标注或基线外新增结构违规仍非零退出（FR-012、FR-013、SC-005；A-05）。
- Q: 规则 owner 与 OSOT 单一定义点如何切分（`expression-gates.md` / `doc-consistency-check.py` / docs-utils 侧）？ → A: 四条规则句（标记判定 = 剥离行内代码后的散文视图、untracked 基线、pointer-only 定义与基线、gate-then-commit 顺序/读数）唯一定义点 = `shared/workflow/expression-gates.md`（§ 证据分级与 as-of 及其同文件 gate-then-commit 规则句）；evidence 面机械判定归 `scripts/python/doc-consistency-check.py`；validate 引擎与基线存储形态/schema/旗标/身份/生命周期归 `skills/external/create-docs/scripts/docs-utils.py` 及其随技能分发的 `skills/external/create-docs/references/engine-invocations.md` § Validate（`--help` 为旗标词表 owner；该 § Validate 作为 owner 文档允许成文/更新基线 schema 与旗标小节）；`expression-gates.md` 只按路径指针引用基线形态、不复述字段/格式；其他位置只按路径引用，`skills/external/create-docs/SKILL.md` 仅允许必要指针加法（FR-012、FR-014、SC-007；A-06）。
- Q: Feature 绑定的 reuse-first 复扫（A-08）结果——保留绑定 129 还是改绑到候选 037/069/077/124/125？ → A: **保留绑定 Feature 129（新建，Draft），不改绑**。复扫读数（2026-12-16，`.specify/features.md`）：`037` Docs Command = Implemented（docs 空间收敛引擎与审计；本线不重写其动作）；`069` 执行/表达二元分类与文档型 SDD 同构 = Implemented（六面/算子集；本线不改六面与算子 id）；`077` 项目文档 SDD 接入 = Ready for Review（阶段门禁表与调用面；本线只增量接线）；`124` Documentation Pattern Discipline = Ready for Review（docs 内容/索引纪律，正交）；`125` Gitignore Discipline = Ready for Review（忽略纪律，正交）；无候选以「evidence 面三处修正 + validate 豁免/基线 + expression-gates 接线 + gate-then-commit」为范围；129 行与详情文件已在位（Draft）（FR-014、§ Related Feature；A-08）。
- Q: 既有测试钉值的更新边界（尤其「无提交历史 → not-evaluated」类断言）如何裁定？ → A: 复核现有守卫：`tests/contract/test_doc_consistency_checker.py` 与 `tests/unit/test_doc_consistency_rules.py` 中仅非 git 上下文的 `not-evaluated` 断言在位（`test_c04_evidence_asof_stale_not_evaluated_outside_git`、`test_c08_not_evaluated_is_never_a_pass`、`test_asof_staleness_outside_git_is_not_evaluated_with_reason`），钉住的是修订后仍成立的边界（非 git 保持降级），MUST NOT 改动；仓内 git fixture 的现有 evidence 测试都先提交（content commit）→ 基线语义不变；未发现「git 仓库内无提交历史 → not-evaluated」的既有断言（`grep 'no commit history' tests/` 零命中）。仅当实现时发现断言钉住缺陷行为（无历史降级、pointer-only 重置基线、行内代码标记误判）时，才可按 FR-017 把该断言更新为修正后的行为并在提交说明披露；其余既有断言一律不得削弱（SC-006、SC-010；A-15）。
