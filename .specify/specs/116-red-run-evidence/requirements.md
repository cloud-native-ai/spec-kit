# Requirements Specification: Red-Run Evidence as a First-Class Record — 红跑证据一等公民（red-run 三元组）

**Requirement Branch**: `116-red-run-evidence`  
**Created**: 2026-11-30  
**Status**: Draft  
**Flow Class**: execution
**Flow Type**: -
**Input**: User description: "red-run 证据一等公民：在 acceptance-hardening § Verification Vocabulary 定义 red-run 三元组（命令、退出码、失败数/失败名），并在任何声称 red-first 的位置要求该三元组；缺失即不可声称 red-first。来源：REC-114-02（Feature 114 review P0；F2/A2）。稳定优先：词表与证据义务为加法；不改既有 smoke 三元组语义。"

## Related Feature *(mandatory)*

**Feature ID**: 116  
**Feature Name**: Red-Run Evidence（红跑证据一等公民）

## Overview

「red-first」是本仓的既有纪律（宪法 IV Red-Green-Refactor；`shared/workflow/acceptance-hardening.md` 的验证词汇；`create-tasks` 的 Tests Mode ON；`implement-feature` 的 TDD 步骤），但它长期只是**可断言**的：报告可以写「10-red state recorded」，而仓里只留下绿色运行。Feature 114 的 review 以 P2/F2 记录了这一形态，并升为 P0 建议 REC-114-02；其修复轮甚至只能**事后重建**红态（`verification.md` § Red-first record 明写原观测未留存）。本特性把红跑观测升级为一等记录：在 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary 定义 **red-run record**（命令、退出码、失败数/失败名三要素），并在任何声称 red-first 的位置要求该记录；缺任一要素即**不可声称 red-first**。词表与证据义务均为**加法**：既有 smoke 三元组、状态词表、门禁条件语义一律不动。

**证据锚（本仓实读）**：

| 证据 | 事实 | 对应义务 |
|---|---|---|
| `.specify/specs/114-driver-stability-hardening/review-r1.md` § F2（P1）与 § 5.4 REC-114-02（P0） | 特性报告声称「10-red state recorded」，仓内只有绿色运行证据；红态在仓库任何位置不可查，且为相邻特性（113 review F2/F15）同类复发的第二次 | FR-001、FR-002、FR-007 |
| `.specify/specs/114-driver-stability-hardening/verification.md` § Red-first record | 修复轮承认原红观测**未留存**，只能对 pre-change 提交重建「10 failed / 2 passed, exit 1」；无失败名清单 | FR-001（失败名要素）、FR-003（禁止事后重建冒充红跑证据） |
| `.specify/glossary.md` → Red-First 取证 | 既有概念：必须确认测试失败因「制品尚不存在」而非「断言写错」；本特性的三元组是**观测记录**，与该判因实践并存而非替代 | FR-001、FR-004 |
| `skills/internal/create-tasks/SKILL.md`（Runtime-evidence landing points） | 已要求 `<spec-dir>/notes/red-first-evidence.md` 记录「命令、真实输出、退出状态」——接近三元组但未点名失败数/失败名，不可机械核对 | FR-011 |
| `skills/internal/implement-feature/SKILL.md`（TDD with failure attribution first；Test runs） | 红观测发生在 implement 执行中；名称级基线用 `--names-out` 的失败名清单表达，计数相等不等于集合相等 | FR-003、FR-011 |
| `scripts/python/run-determination.py` → `--red-first-refs` | 既有消费者把「red-first evidence」作为文件引用并入制品正确性证据；被引用文件当前没有任何内容形态约束 | FR-002、Edge Cases |

**稳定性口径**：本特性只**新增**一份证据词表与相应义务；不改变 smoke 三元组的字段、唯一性与退出码条件，不改变六值验证状态集、五字段测量阶梯、`Planned → Implemented` 四条件与 `Blocked` 迁移，不新增存储、注册表、扫描器或引擎行为。

## Assumptions & Decisions *(adjudicated here, not asked)*

- **A-01 失败名何时必需**：第三次要素 = 失败清单（失败计数 + 失败名）。运行器报告失败名时 MUST 记录失败名；未报告时 MUST 记录该事实及其依据。依据：房式「名字级基线」纪律已判定计数相等可掩盖集合换手（`.specify/glossary.md`），只记计数不足以支撑 red-first 可查。
- **A-02 定义归属**：三元组的**记录 schema** 唯一 owner 是 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary（REC-114-02 指定）；「red-first 取证」的概念语义仍归 glossary，二者是 schema 与词汇锚的分工，不合并、不互写。
- **A-03 落点**：特征级记录落在 `verification.md`（声明式载体，owner 指针）；执行时原始捕获（stdout/stderr 与退出状态）落本特性 `test-evidence/` 目录，`<spec-dir>/notes/red-first-evidence.md` 按 create-tasks 的既有落点承载同一时点的证据条目（三元组 + 门禁引文）；三者通过证据路径相连（块内 [[STR-005]] 指向该捕获文件），均只引用 owner，不复述要素定义。
- **A-04 条件义务而非普遍义务**：义务只在特性**声称 red-first** 时成立（Tests Mode ON 且存在非迁移例外的红先行测试）；Tests Mode OFF、或仅有迁移/回归例外测试的特性不产生记录义务——这是「加法」的具体边界。
- **A-05 可查性实现面**：不新增引擎；可查性由三处既有机制合成——生成的 Completion Gate 项（FR-006）、结构契约测试（SC-001/SC-002/SC-003）与 review/seal 读取纪律（FR-007）。closure checker 的判定语义不变。
- **A-06 重建记录的地位**：对 pre-change 树的事后重建可以留作 **teeth-check 的 dated record**，但 MUST NOT 作为 red-first 的时序证据；两者在记录中必须可区分。
- **A-07 前向适用**：义务前向适用；既有 dated 记录（如 051/081 的 notes）不回溯改写，只作为 dated record 被引用。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 三元组只在一个地方定义，读一次即可判定任何红跑记录 (Priority: P1)

框架维护者或任意 agent 打开 `shared/workflow/acceptance-hardening.md` § Verification Vocabulary，能找到**唯一**一份 red-run record 定义：命令（逐字）、退出码、失败清单（计数 + 运行器报告的失败名），以及「非零退出且失败清单非空才算红跑」的有效性规则。任何声称 red-first 的读者据此即可判定某条记录是否成立，无需再去别处拼装判据。

**Why this priority**: 记录若没有唯一可判定的形态，「red-first 可查」就退化为又一层散文；这是 REC-114-02 的核心交付，也是后续所有义务的判据来源。

**Independent Test**: 对 owner 文档跑结构契约测试：定义存在且要素名齐备、有效性规则在场、同一要素集合在框架源其余表面无第二份定义；对定义做变异（删除或弱化一条要素）守卫转红，复原后转绿。

**Acceptance Scenarios**:

1. **Given** 只读 owner 文档的 § Verification Vocabulary，**When** 读者查找红跑证据义务，**Then** 恰好找到一份 red-run record 定义，含命令、退出码、失败清单三要素与「非零退出且清单非空」的有效性规则。
2. **Given** 任一份声称红跑的记录，**When** 按定义逐要素核对，**Then** 缺任一要素或退出码为 0 或失败清单为空即判无效，声明其有效的 red-first 主张不成立。

---

### User Story 2 - 红跑在发生的那一刻被记录，声称者在收口前被门禁核验 (Priority: P1)

生成与执行面在红跑发生时立即捕获三元组：`create-tasks` 的 red-first 证据义务按三元组表述；`implement-feature` 的红观测在执行时写入命令、退出码、失败数/失败名；特征级记录进入 `verification.md`。凡声称 red-first 的特性，其 Completion Gate 含一项机器可核验的检查，缺记录即阻断收口。

**Why this priority**: F2 的根因不是「没有规则」，而是红态在需要它时已不可恢复；记录必须与红跑同一时刻产生，且必须在收口前被读一次。

**Independent Test**: 在夹具特性上分别放入完整记录、逐要素缺失的记录、退出码 0 的「红跑」与零失败的「红跑」；生成的门禁项对完整记录放行，对其余全部阻断并点名缺失要素。

**Acceptance Scenarios**:

1. **Given** Tests Mode ON 且存在新行为测试，**When** tasks 生成落盘 red-first 证据义务，**Then** 义务按 owner 指针引用三元组，并点名 `notes/red-first-evidence.md` 与 `verification.md` 两个落点。
2. **Given** 一条新行为测试在实现前失败，**When** implement 运行记录该红观测，**Then** 记录含逐字命令、实际退出码、失败计数与失败名（运行器报告时），且为执行时捕获而非事后补写。
3. **Given** 某特性声称 red-first，**When** Completion Gate 对当前树重新校验，**Then** 每一条声称都能解析到完整记录；任一缺失或无效即门禁失败、收口阻断。

---

### User Story 3 - 无证据的声称被审计为「不成立」，而不是静默放行 (Priority: P2)

review 与特性详情里出现的 red-first 散文声称，与 `verification.md` 记录对账：能解析到完整记录则成立；否则标为 unsupported 并撤回或改写。重建运行与绿色运行不得充当红跑证据；既有 dated 记录保持原样、只作 dated record 被引用。

**Why this priority**: 声称面是 F2 实际发生的地方（特性详情行 + tasks 行）；若不审计声称，记录义务只覆盖愿意配合的写入者。

**Independent Test**: 检查一份含「red-first」声称的 review 文本：带记录引用时判成立；缺引用、引用绿色运行、引用重建记录三类分别判 unsupported，且给出去向（撤回 / 改标 teeth-check）。

**Acceptance Scenarios**:

1. **Given** 一段 review/特性详情声称 red-first，**When** 审计该声称，**Then** 它必须引用一份完整记录，否则被标为 unsupported 并撤回或改标，不得作为证据被下游读取。
2. **Given** 一次绿色运行或一次 pre-change 重建运行，**When** 有人试图把它当作 red-first 证据，**Then** 判定拒绝；重建最多留作 dated teeth-check 记录。
3. **Given** 一条早于本 schema 的 dated 红跑 note，**When** 新义务生效，**Then** 该 note 不被回溯改写，只作为 dated record 被引用。

---

### Edge Cases

- **运行器不报告失败名**（如纯崩溃、无 nodeid 的输出）：仍 MUST 记录失败计数与「运行器未报告失败名」的事实及依据；这不豁免三元组。
- **收集/导入错误**（如制品缺失导致的 import 错误）：错误条目计入失败清单，运行器报告其名称时 MUST 记录该名称。
- **Tests Mode OFF** 或仅有迁移/回归例外测试：无 red-first 声称，不产生记录义务。
- **退出码非零但失败清单为空**（如基础设施崩溃）：不是红跑，不得作为 red-first 证据。
- **声称与记录不同批**：红跑记录必须与实现同一特性线、且早于实现落盘；跨切片复用只能引用覆盖同一测试集合的记录。
- **`run-determination --red-first-refs` 引用非合规文件**：该调用的对应证据视为 unsupported（引用文件的形态义务归本 schema，引擎行为不变）。
- **下游项目尚未刷新框架**：在下一次 init/refresh 前不承担新义务；本仓运行时镜像 MUST 与框架源同批携带该义务。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary MUST 定义唯一的 **red-run record**，恰含三要素：(1) 实际执行的命令，逐字；(2) 观测到的退出码；(3) 失败清单——运行器报告的失败/错误计数，以及运行器报告失败名时的失败名（记录失败名时计数 MUST 等于失败名条目数）。三要素到记录字段的映射（本要求集全部计数的基准）：命令→[[STR-001]]、退出码→[[STR-002]]、失败计数→[[STR-003]]、失败名→[[STR-004]]；原始捕获路径为第五个键 [[STR-005]]，不属三要素但同为记录的必备键。退出码为 0 或失败清单为空者 MUST NOT 被记录或接受为红跑。
- **FR-002**: owner 定义 MUST 载明声称规则：red-first 主张仅在引用一份三要素齐备的 red-run record 时成立；缺任一要素即 MUST NOT 声称 red-first，既有声称按 **unsupported** 处理，MUST NOT 被读取、计数或报告为 red-first 证据。
- **FR-003**: red-run record MUST 在红跑发生的那一刻捕获——命令、退出状态与完整失败清单一次留存——MUST NOT 在实现落盘后补写；绿色运行或对已变化树的重跑 MUST NOT 用于制造红跑记录。事后对 pre-change 树的重建 MAY 留作 dated teeth-check 记录，但 MUST NOT 充当 red-first 的时序证据。
- **FR-004**: 每个声称或要求 red-first 证据的表面 MUST 内嵌该记录，或引用一份承载它的记录并给出其落点；对先于任何红跑生成的表面（tasks 生成的义务），引用形态 = owner 指针 + 记录落点。所有表面 MUST 以指针形态（仓库相对路径 + `§ Verification Vocabulary`）抵达 schema，MUST NOT 复述三要素定义。声称面类别为封闭集：(i) tasks 生成的 red-first 证据义务与 Tests Mode ON 排序声称；(ii) implement 运行的红观测与测试运行记录；(iii) 特征 `verification.md` 记录；(iv) review 与特性详情中的散文声称。
- **FR-005**: `templates/verification-log-template.md` MUST 以声明式载体携带机器可读的 red-run 字段并指向唯一 owner：[[STR-001]]、[[STR-002]]、[[STR-003]]、[[STR-004]]，以及指认原始捕获的 [[STR-005]]；该块**恰在**特性声称 red-first 时出现，取值 MUST 满足 FR-001 与 FR-002，失败名按排序去重后以逗号分隔。
- **FR-006**: 当特性声称 red-first（Tests Mode ON，排除声明为迁移/回归例外者），其生成的 Completion Gate MUST 含一项机器可核验的检查：每条 red-first 声称都能解析到含 [[STR-001]]、[[STR-002]]、[[STR-003]]、[[STR-004]]、[[STR-005]] 的完整记录（五键各恰一次，键集与 FR-005/FR-001 的映射一致）；缺失或无效即该项失败并阻断 implement 收口。检查命令 MUST 为项目内存在、可重复运行且不依赖网络的命令。
- **FR-007**: 凡发现 red-first 声称缺少合规记录，工件 MUST 被修正为撤回该声称（标注 unsupported）或改引一份确实存在的记录；review、状态翻转与 seal 读取 MUST NOT 把该声称静默当作证据放行。
- **FR-008**: 本特性 MUST NOT 改变 smoke record 的字段集与唯一性/退出码条件、六值验证状态集、五字段测量阶梯、`Planned → Implemented` 四条件或 `Blocked` 迁移；red-run schema 是独立且纯加法的第二份记录。稳定性判据的基线参照物为 implement 起始冻结的失败名基线（`--names-out` 形态），允许差异集 = 被点名既有契约测试的**零新增失败名**。
- **FR-009**: schema MUST 定义在框架源 `shared/workflow/acceptance-hardening.md` 与其运行时镜像 `.specify/shared/workflow/acceptance-hardening.md`，两树同批写为逐字节一致；载体与声称面按指针抵达；MUST NOT 在任何其他表面存在三要素的第二份定义。「第二份定义」的计量单位（定义 vs 提及的判界，按 `shared/guidelines/one-source-of-truth.md` 的「命名不等于复述」）：定义 = owner（含其镜像）与声明式载体之外，框架源中以锚定形式承载 schema 的行——行首 `red_run_<field>=` 键行或行首 `## Red-run record — ` 块标签行；散文中的要素提及与指针行（路径 + 节锚）不是定义、不计数，但指针行 MUST NOT 携带 owner 的可执行细节（字段取值域、有效性腿），携带此类细节的散文复述由 `review-feature-quality` 的 artifact 段 Internal consistency 维度（同一事实一处拼写、其余以指针抵达）读取并判 finding，本要求不自设判定程序。下游项目经框架源与 init/refresh 获得该义务。
- **FR-010**: 义务前向适用：早于本 schema 的 dated 红跑记录 MUST NOT 被回溯改写以套用新形态；它们只作为 dated record 被引用。
- **FR-011**: 生产侧义务 MUST 在同特性内对账：tasks 生成所要求的 `<spec-dir>/notes/red-first-evidence.md` 条目按三要素（经 owner 指针）表述；`implement-feature` 的 TDD 红观测 MUST 在执行时写入三要素；两处 MUST NOT 复述要素定义。

### Key Entities *(include if requirement involves data)*

- **Red-run record（红跑记录）**：命令、退出码、失败清单（计数 + 失败名）三要素 + 原始捕获路径；三要素与路径映射为五键 STR-001…STR-005（基准句在 FR-001）；有效性由 FR-001 判定；身份由它支撑的 red-first 声称给出。
- **Red-first claim（红先声称）**：四类声称面中的一处陈述，声称某测试在实现之前为红；必须解析到一份 red-run record。
- **Claim surface（声称面）**：FR-004 的封闭四类——tasks、implement、verification、review/detail。
- **Teeth-check record（牙齿检查记录）**：对 pre-change 树的重建运行，dated record，仅证明测试具备转红能力，不证明时序。

### Runtime Stack & Dependency Ownership

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | CPython `>=3.8` 标准库（结构契约测试与确定性校验） | signed-contract | CPython 上游（本仓只消费） | `pyproject.toml` 既有 `requires-python`；零新增第三方依赖 | `pyproject.toml` | 新增测试与校验在 `>=3.8` 解释器上经唯一入口通过 | FR-001, FR-005, FR-006 | 无新增执行前提（既有解释器） |
| RS-002 | `pytest` 测试运行器（唯一入口 `scripts/bash/run-tests.sh`） | signed-contract | pytest 上游（本仓只消费） | `pyproject.toml` 既有声明；零新增依赖 | `scripts/bash/run-tests.sh` | 新增/受影响测试经该入口运行，失败名零新增 | FR-006, FR-008 | 无新增执行前提（既有入口） |
| RS-003 | POSIX `bash`（唯一测试入口） | signed-contract | bash 上游 / 运行环境（本仓只消费） | 不新增版本下限；本特性不改入口 | `scripts/bash/run-tests.sh` | 新增测试全部经该入口执行 | FR-006, FR-008 | 无新增执行前提（既有入口） |
| RS-004 | 验证词汇 owner 文档与 `verification.md` 载体 | in-scope | 本特性扩展的 owner 与载体 | 不适用（仓内实现） | `shared/workflow/acceptance-hardening.md`、`templates/verification-log-template.md` | 三要素只存在一处；载体仅指针；smoke 语义不变 | FR-001, FR-002, FR-005, FR-009 | 无 |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: owner 文档的 § Verification Vocabulary 恰含一份 red-run record 定义，三要素与有效性规则齐备；结构契约测试对其断言，变异演练（移除或弱化一条要素）使守卫转红、复原后转绿。 — **Path**: final
- **SC-002**: 声称夹具全部判对：完整记录被接受；逐要素缺失记录、退出码 0 的「红跑」、零失败的「红跑」全部被拒绝并点名缺失/无效要素；误接受数为 0。 — **Path**: final
- **SC-003**: FR-004 的四类声称面全部以指针抵达 owner（class (iv) 的成员为 review 与特性详情，二者以 review 的 Acceptance honesty 指针为 class 级载体）；按 FR-009 的计量单位扫描框架源（锚定定义形式 = 行首 `red_run_<field>=` 键行与 `## Red-run record — ` 标签行，排除 owner/镜像/声明式载体；散文提及与指针行不计），三要素重复定义数为 0。 — **Path**: supporting
- **SC-004**: 加法性成立：被点名的既有契约测试（smoke 记录、四条件、六值状态集相关）相对 implement 起始冻结的失败名基线零新增失败名；smoke 记录的三字段逐条仍在，按行/键行级计量各出现一次（owner 字段表每字段恰一行、载体每键恰一行键定义；子串出现次数不作计量单位）；唯一性规则与退出码规则逐条仍在，以语句在场断言（规则不按行/键行计量）。 — **Path**: supporting
- **SC-005**: 分发一致：本特性改动的每个 `shared/`、`templates/` 与 `skills/internal/` 文件在框架源与 `.specify` 运行时镜像两树逐字节一致。 — **Path**: supporting
- **SC-006**: 自用（dogfooding）：本特性自身对结构契约测试的 red-first 声称由一份满足三要素的 red-run record 支撑，且该记录的原始捕获落在本特性 `test-evidence/` 目录内。 — **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 结构契约测试的退出码与断言输出；变异演练的前后两次运行记录（红→绿）落在 `test-evidence/`。
- **SC-002 Source**: 夹具测试逐例的断言结果与失败消息（拒绝时必须点名要素）；测试经 `scripts/bash/run-tests.sh` 运行。
- **SC-003 Source**: 指针扫描命令输出（owner 路径 + 节锚命中数——含 class (iv) 的 review 指针；按 FR-009 计量单位的重复定义命中数——锚定键行与标签行，排除 owner/镜像/载体，散文提及不计），落 `test-evidence/`。
- **SC-004 Source**: implement 起始冻结的失败名基线文件与收口时受影响集合的 `comm -13` 名称级 diff；owner/载体的结构断言输出（三字段的行/键行级计数 + 唯一性/退出码规则的语句在场断言）。
- **SC-005 Source**: 对每个改动文件运行 `diff -rq <框架源> <.specify 镜像>` 或既有 mirror-parity 检查的输出。
- **SC-006 Source**: 本特性 `verification.md` 的 red-run 字段（[[STR-001]]…[[STR-005]]）与 `test-evidence/red-first-guard-run.txt` 原始捕获（`notes/red-first-evidence.md` 承载同一时点的证据条目）。

## Shared Strings

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `red_run_command=` | FR-005, FR-006, 结构契约测试, Completion Gate 检查命令 |
| `STR-002` | `red_run_exit_code=` | FR-005, FR-006, 结构契约测试, Completion Gate 检查命令 |
| `STR-003` | `red_run_failing_count=` | FR-005, FR-006, 结构契约测试, Completion Gate 检查命令 |
| `STR-004` | `red_run_failing_names=` | FR-005, FR-006, 结构契约测试, Completion Gate 检查命令 |
| `STR-005` | `red_run_evidence_path=` | FR-005, 结构契约测试 |

## Clarifications

### Session 2026-11-30（requirements；自裁决，无提问）

- Q: 失败名是否总是必需？ → A: 运行器报告失败名时必需；否则记录计数 + 「未报告失败名」的事实与依据（A-01）。
- Q: 是否存在「计时外」的合法红跑记录（事后重建）？ → A: 重建只作 dated teeth-check，不充当 red-first 时序证据（A-06 / FR-003）。
- Q: 义务覆盖哪些声称面？ → A: FR-004 的四类封闭集；run-determination 的引用按 FR-002 的有效性规则处理，不改引擎（Edge Cases）。

### Session 2026-11-30（clarify；自裁决，无提问）

- Q: Feature Linkage — 新建 Feature 还是绑定既有 Feature？ → A: 新建 **Feature 116「Red-Run Evidence（红跑证据）」**，状态落 Draft。依据：既有 Feature 中无主题匹配者（114 的范围是驱动稳定性义务，REC-114-02 是其 review 的建议而非其切片；114 状态保持 `Ready for Review` 不回归）；ID 采用 spec/分支命名空间 116，115 已被并行线 `115-closure-hard-gate` 占用；注册行、详情文件与本 spec 的互指随本会话同批落盘。

### Session 2026-12-01（analyze 修复轮 2；自裁决，无提问）

- Q: 封闭声称面 class (iv) 的成员是否包含「阶段摘要」？ → A: 不包含。框架源与本仓均无可定位的「阶段摘要」artifact、section 或格式（analyze 轮 2 A-01 验证为确认项）；class (iv) 的成员集收敛为 **review 与特性详情**，二者以 `review-feature-quality` 的 Acceptance honesty 指针（C-18）按 class 级承载，SC-003 的 class (iv) leg 以该指针为计量单位。删除该成员不改变其余三类的定义与义务。
- Q: 本特性自身 red-first 记录的原始捕获落点？ → A: 原始捕获（stdout/stderr 与退出状态）落本特性 `test-evidence/`（实现时即 `test-evidence/red-first-guard-run.txt`）；`notes/red-first-evidence.md` 按 create-tasks 既有落点承载同一时点的证据条目（三元组 + 门禁引文）；`verification.md` 块内的 [[STR-005]] 指向该捕获文件（A-03 已同步修订）。
- Q: FR-009 的「散文复述携带可执行细节」由谁判定？ → A: 由 `review-feature-quality` artifact 段的 Internal consistency 维度读取并判 finding；FR-009 不自设判定程序（analyze 轮 2 U-06 关闭）。

## Out of Scope

- 修改 smoke 三元组、六值状态集、测量阶梯、四条件、`Blocked` 迁移或 closure checker 的判定语义。
- 新增存储、扫描服务、调度器或任何自动重跑红态以补证的机制。
- 修改 `run-determination.py` 的参数集、退出码或记录 schema（其 `--red-first-refs` 行为不变）。
- 回溯改写既有 dated 红跑 note；对下游项目的强制升级（随 init/refresh 自然生效）。
- 重新定义「red-first 取证」的概念语义（仍归 glossary）与 051 的判因实践。