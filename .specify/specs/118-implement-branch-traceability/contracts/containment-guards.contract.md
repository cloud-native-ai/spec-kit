# Contract: containment-guards（稳定封闭与守卫）

**Feature**: 118 | **Spec**: `../requirements.md`
**性质**: 稳定封闭契约。按 `shared/guidelines/closed-set-claims.md` 的五要件书写：基线参照物、
比较单元（按产物类）、允许差异集的机械来源、补集断言与结构不变量、未定义聚合词清零。

## 条款

**C-301 基线参照物**：比较基线 MUST 是 implement 入口基线——Step 0 写入 `verification.md` 的
`baseline_commit`（`git rev-parse HEAD`），且 `baseline_tree_clean=clean`；驱动状态脊的 `baseline`（E2）
行是测试预算读数，MUST NOT 充当参照物。 (FR-005, A-04)

**C-302 比较单元（按产物类，逐类执行）**：
(a) **框架产品面**：被编辑的三个源文件及其镜像扇出（见 C-303），按字节比较；
(b) **新增测试/夹具**：仅新增、不修改既有测试，按存在性+内容比较；
(c) **运行输出与登记面（在比较域之外，且不是允许项）**：本特性 spec 目录下的 `verification.md`、
`test-evidence/**`，与特性登记 `features.md` / `features/<ID>.md`，是**既有 SDD 流程的输出**——状态翻转归
`templates/feature-details-template.md` § Canonical Status State Machine 与 `/speckit.implement`，运行记录归
implement 的既有步骤；它们不在 FR-005 所列的既有框架产品表面之内，MUST NOT 被当作本特性产品变更的允许项，
也 MUST NOT 被纳入 (a)(b) 的字节比较；除这些既有流程输出外，一切产品面 MUST 落入 (a) 或 (b) 之一。 (FR-005)

**C-303 允许差异集的机械来源（两部分，均须守卫钉住）**：
(a) **镜像闭包（机械派生）**：编辑源 `skills/internal/implement-feature/SKILL.md`、
`templates/verification-log-template.md`、`scripts/python/declared-branch-check.py` 经
`scripts/python/sync-mirrors.py` 的 `MIRROR_PAIRS` 映射到各自 `.specify/` 镜像；守卫 MUST 断言这三个源在
`MIRROR_PAIRS` 下的扇出恰为三个声明的镜像。
(b) **非镜像新增（字面量钉住 + 存在性断言）**：恰两个新测试（`tests/contract/test_declared_branch_traceability.py`、
`tests/contract/test_declared_branch_check.py`）与一个夹具主题目录（`tests/fixtures/declared-branch-traceability/`）；
`MIRROR_PAIRS` 不枚举测试面，故该部分由守卫以字面量钉住，并断言 `tests/` 的实际新增路径集合与之相等——
无遗漏、无夹带。允许集 = (a) ∪ (b)。 (FR-005)

**C-304 补集断言与结构不变量（按文件类表述，机械可判）**：
(a) **范围内未编辑的既有文件**：`skills/`、`scripts/`、`templates/`、`shared/`、`agents/`、`src/` 下除三个编辑源
与三个镜像之外的**每个已跟踪文件**，以及 `tests/` 下除两个新测试与夹具主题之外的每个已跟踪文件，相对
implement 入口基线 MUST 零差异。判定操作：`git diff --name-only <baseline> -- skills scripts templates shared
agents src tests` 的输出 MUST ⊆ 允许集路径；不在允许集内的任何路径即失败。既有完成条件（其枚举归
`../requirements.md` FR-006）、`shared/workflow/feature-integration.md` 与全部命令模板因此均由
「未编辑即零差异」覆盖。
(b) **编辑源内部**：对三个编辑源，`git diff <baseline> -- <file>` MUST 只含**新增行**（`-` 行只允许 `---` 头），
且新增仅落在声明的插入区域（Step 0 入口基线段、Step 8 新读数段；模板 Baseline 槽位与新 reading 节）——零删除、
零改写既有行。判定操作：diff 中无删除/改写行，且新增行的位置落在声明区域。
(c) **结构性不变量（集合之内）**：无未展开占位符；既有哨兵字面量仍在；三连败计数与 void 规则文本保留；
新读数标记在 owner 技能恰出现一次；镜像字节相等。
(d) **证据**：上述 diff 输出与结构断言结果 MUST 留档于 `test-evidence/`。 (FR-005, FR-006)

**C-305 守卫测试**：`tests/contract/test_declared_branch_traceability.py` MUST 钉住——新读数标记在 owner
技能中恰出现一次（删除即转红，SC-005 红相由实现期的临时删除演练留证）；模板读数槽位存在；允许集两部分的
守卫（C-303 的镜像闭包断言与非镜像字面量集合断言）；关键既有字面量仍在（三连败计数、`comm -13` 名称级比较、
closure 调用行）。既有契约/哨兵/退出码/状态机测试 MUST 保持绿。 (FR-005, SC-005, SC-006)

**C-306 单一所有者与镜像纪律**：义务正文 MUST 只在 `skills/internal/implement-feature/SKILL.md` 声明一次；
`templates/verification-log-template.md` 只携带读数槽位并以注释指向 owner；`contracts/`、`plan.md` 与本
契约只以条款引用。镜像 MUST 经 `python3 scripts/python/sync-mirrors.py --write` 再生成，随后
`--check` MUST 报告零漂移（对 2026-11-30 实测洁净基线，见 `test-evidence/plan-mirror-baseline.txt`）；
MUST NOT 手改镜像。 (FR-007, SC-007)

**C-307 零新增面**：MUST NOT 新增第三方依赖（检查器仅用 Python 标准库）、MUST NOT 新增存储根
（`test-evidence/` 为既有载体）、MUST NOT 新增派发/报告机制、MUST NOT 注册新 probe、MUST NOT 编辑命令模板或
`shared/workflow/feature-integration.md`。 (FR-005, FR-006)

**C-308 既有完成条件零变化**：`../requirements.md` FR-006 所枚举的既有完成条件（Completion Gate 项文本与判据、
三连败停线与 void 规则、closure 判定、阶段序列、完成哨兵、watcher 判定与退出码、任务状态符与特性状态机）
MUST 逐字不变；新读数只增加观察与记录，MUST NOT 改写、收紧或放宽既有判定。 (FR-006)

## 可追溯性

| 条款 | FR/SC | 测试（实现期） |
|------|-------|----------------|
| C-301/C-303 | FR-005, SC-005 | `test_declared_branch_traceability.py::test_allowed_set_drift_guard` |
| C-302/C-304 | FR-005, FR-006, SC-005 | 受限 diff 证据 + `test_existing_gate_literals_preserved` |
| C-305 | SC-005, SC-006 | 守卫红/绿演练 + `run-tests.sh --names-out` 名称级比较 |
| C-306 | FR-007, SC-007 | `test_owner_single_declaration_and_mirror_parity` |
| C-307/C-308 | FR-005, FR-006, SC-006 | 既有契约测试保持绿（名称级零新增失败） |