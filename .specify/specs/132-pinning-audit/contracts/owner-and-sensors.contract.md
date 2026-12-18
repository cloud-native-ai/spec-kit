# Contract: Owner 语义与两传感器边界（owner-and-sensors）

**Feature**: 132-pinning-audit → Feature 132 Pinning Audit（钉住审计）
**FR 覆盖**: FR-001, FR-002, FR-013, FR-014, FR-018, FR-020
**载体**: `shared/definitions/pinning-definitions.md`（120 owner 页，审计声明与语义面）；邻近 owner：`shared/definitions/prompt-adherence-definitions.md`（109，只读引用）；`shared/guidelines/pinning-guidelines.md` 与 `shared/patterns/pinning-pattern.md`（只按指针引用，不复制定义）；`shared/declarations/facts/prompt-adherence-*.yaml`（5 份，零字节差）；`tests/contract/test_pinning_owner_page.py`（同趟扩展）。

本契约规定 120 owner 页必须成文的审计语义、两轴区分与既有闭集保护、两传感器边界与诚实纪律、范围闭合与写作纪律、依赖纪律。它不规定声明键约束与审计引擎行为（分别归 `declaration-and-emphasis.contract.md` 与 `audit-entry.contract.md`），不规定接线与分发（归 `wiring-and-distribution.contract.md`）。

## 条款

- **C-21** (120 owner page owns audit semantics): `shared/definitions/pinning-definitions.md`（其 `.specify/shared/` 镜像 MUST byte-identical）MUST 成为 pin audit 语义的唯一定义点：Owner Declaration 面清单由 11 面扩为 12 面（新增「审计声明与语义」面），并新增 `## Audit Declaration and Semantics(审计声明与语义)` 一节，至少成文：(a) 内联声明块语法与 11 键闭集 / 7 必填键 / 键间约束；(b) `path#Heading` locator 形态与解析规则（文件存在、标题恰出现一次、邻接性）；(c) 声明种类（`pin` / `emphasis`）与声明形态（`pointer` / `inline`）的含义；(d) 主题身份与强调组判定语义（含第二 owner 与双内联冲突）；(e) 10 个 finding 标签各自的含义与触发条件；(f) 扫描面（族、source-shadows-runtime 规则、排除项）与五条不可观测面的诚实边界；(g) 缺席陈述「声明缺席既非遵从也非缺陷；本审计只观测交付面」。其余位置 MUST 以路径 / 命名指针引用 owner，不得产生第二份功能定义；`pinning-guidelines.md` 与 `pinning-pattern.md` MUST 只按指针引用、不复制定义。事实名（[[STR-004]]…[[STR-007]]）与引擎路径（[[STR-001]]）MUST 以命名或指针出现。(FR-013)

- **C-22** (two axes disambiguated; existing closed sets and counting unit intact): owner 页 MUST 显式区分两条轴：「Declaration Form（声明形态）」∈ {`pointer`, `inline`}（来自 [[STR-006]]，声明载荷形态）与既有「Pin Forms（钉形态）」四成员闭集（`pointer` / `contract-line` / `executable-pin` / `regenerated-copy`，放置形态、带 rank）不是同一轴；两处 `pointer` 各按所属轴读取、不互为别名。owner 页 MUST NOT 重定义既有三张闭集表（层令牌 7 令牌 / 4 族、钉形态 4 成员、反模式 AP-01…AP-05）及其计量单位（三张表锚定键格；双语概念行不参与计量）；新增说明表 MUST 使用与三条已声明表头行不同的表头；新增文本 MUST NOT 引入阈值字面量。若 owner 页新增面影响既有计量 / 表头 / 计数守卫，相关守卫 MUST 在同一变更中扩展且不削弱（`tests/contract/test_pinning_owner_page.py` 的 `FACES` 11→12，既有 11 面断言保留）。(FR-013, FR-014)

- **C-23** (two sensors, no cross-extrapolation, no second mechanism): pin audit MUST 只是静态披露（交付面）传感器——声明存在性、可解析性、站点完整性、预算；它 MUST NOT 观测或表述运行时是否遵守规则（运行时遵从读数归 109 prompt-adherence，owner `shared/definitions/prompt-adherence-definitions.md`）。两传感器互不外推；声明缺席既非遵从也非缺陷。MUST NOT 存在第二注册表、持久存储、评分器、排名或 pin 生命周期状态域（缺陷一律投影为 finding）；MUST NOT 新增 `/speckit.*` 命令、守护进程或后台服务；变更集 MUST NOT 修改 `shared/definitions/prompt-adherence-definitions.md`、`scripts/python/prompt-adherence.py` 或 5 份 `shared/declarations/facts/prompt-adherence-*.yaml`（字节差为零）。审计只读、离线、零写盘。(FR-002, FR-014)

- **C-24** (no pinning-equals-adherence assertion): owner 页与本次声明的交付面 MUST 说明钉住改善的是交付面、规则是否被遵守仍由运行时传感器读取，MUST NOT 包含「钉住导致遵守 / pinning equals adherence」一类断言；审计输出 MUST NOT 出现 adherence / violation 结论。静态读数可用观察式措辞（declared and resolvable — effect unobserved），不得据此声称有效性。(FR-014)

- **C-25** (scope closure, verbatim commission and writing discipline): `requirements.md` 的 `**Input**` MUST 逐字承载派发简报 §1.1 委托原文（`和 /storage/project/cloud-native-ai/ai-harness 项目进行一次全面的对账,查缺补漏.`，原语言 / 标点 / 空格不变；SC-008 判据为逐字符子串；证据 `test-evidence/verbatim-check.txt`），任何转述 MUST 遵守 Commission Fidelity（宪法 XXV）。变更集 MUST ⊆ `requirements.md` SC-009 的允许差异集（`plan.md` § Expected Artifact Set 具名成员 ∪ 本特性规格子树 `.specify/specs/132-pinning-audit/` 路径前缀下全部文件 ∪ `.specify/features/120-pinning-methodology.md`）；MUST NOT 引入第二套钉住机制 / 存储 / 注册表 / 评分器，MUST NOT 改写既有 spec 目录（129 及更早）或既有 120 闭集成员，MUST NOT 观测或推断运行时遵从度。新增 / 修改规范正文 MUST 满足写作纪律：`shared/` 定义处核心概念双语、面向人的消息遵守 User-Facing Comprehension、包含性 / 稳定性声明按 Closed-Set Claims 五要件书写（`requirements.md` SC-009）。(FR-001, FR-002, FR-018, FR-020)

- **C-26** (zero new dependencies): 引擎与守卫 MUST 仅依赖 CPython 标准库与既有仓内 helper（`scripts/python/script_interface_cli.py`、`scripts/python/declaration_reader.py`），MUST NOT 新增第三方依赖，MUST 保持 `pyproject.toml` 的 `requires-python = ">=3.8"` 兼容；不新增打包依赖或构建步骤。(FR-018)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| C-21 / C-22 | FR-013, FR-014 | owner 页定位检索（语法 / keys / locator / 主题 / 标签 / 不可观测面 / 两轴句）；既有闭集与计量守卫相对冻结基线零新增失败；`FACES` 12 守卫绿 |
| C-23 / C-24 | FR-002, FR-014 | 109 owner / 引擎 / 5 事实基线字节差为零；输出与 owner 文本缺席陈述与边界断言 |
| C-25 | FR-001, FR-002, FR-018, FR-020 | 变更集 ⊆ SC-009 允许差异集（EAS ∪ 规格子树 ∪ 120 绑定注记）；`**Input**` 逐字符比对；结构化搜索零新增机制；写作抽查 |
| C-26 | FR-018 | 依赖审计：stdlib + helper only；`requires-python` 不变 |
