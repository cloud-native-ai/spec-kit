# Requirements Specification: Implement Declared-Branch Traceability — implement 声明分支追溯（Completion Gate 读数）

**Requirement Branch**: `118-implement-branch-traceability`  
**Created**: 2026-11-30  
**Status**: Draft  
**Flow Class**: execution
**Flow Type**: -
**Input**: User description: "implement 声明分支追溯：implement 的 Completion Gate 要求实现新增的每个行为分支可追溯到 FR / 契约条款 / data-model 分支；不可追溯分支按 NEW test name 同样上送。owner：implement-feature skill。来源：100 REC-W1。稳定优先：只增读数，不改既有完成条件。"

## Related Feature *(mandatory)*

**Feature ID**: 118  
**Feature Name**: Implement Declared-Branch Traceability（实现声明分支追溯）  
**Feature Relation**: standalone——承接 ai-harness 100 REC-W1；本仓特性 114 的自省覆盖表把该项 defer 给 implement 技能 owner，故不并入 114 的驱动范围（绑定记录见 § Clarifications QA-1）。

## Overview

`ai-harness` 特性 100（migrate-skill-prefix）的评审给出 P1 建议 **REC-W1 — Declared-branch check at the implement gate**：实现新增的每个行为分支必须可追溯到 FR、契约条款或 data-model 分支；不可追溯分支按 NEW test name 同样上送。该建议直接来自两条发现：**F2** 契约声明了无条件义务，而引擎实际套用了一个契约从未声明的 release-owned（shipped-equal）豁免——实现引入的规则逃逸了制品链；**F3** 引擎里的 residual-shell archive 分支在 FR / 契约 / data-model / 任务行中都没有对应物。本仓特性 114 在自省覆盖表中把该点显式 **defer** 给 implement 技能 owner——在驱动里实现会与命令的 Completion Gate 重复。

本特性把 REC-W1 落成 implement-feature skill 的一项**新增读数**：implement 收尾的 Completion Gate 重校验产出「声明分支清单」，逐行解析追溯锚；不可追溯分支以与 NEW test name 相同的方式具名上送。底线是「稳定优先」：**只增读数，不改既有完成条件**——既有完成条件（枚举归 FR-006）逐字不变（FR-005 / FR-006）。

**证据锚**：

| 证据 | 事实 | 对应义务 |
|---|---|---|
| ai-harness `.ah/specs/100-migrate-skill-prefix/review.md` §5.3 REC-W1（P1） | 要求 implement 门做声明分支追溯；不可追溯分支按 NEW test name 上送；来源 F2、F3 | FR-001…FR-004 |
| 同文件 §3 F2 | 契约未声明引擎实际套用的 release-owned（shipped-equal）豁免——实现引入的规则在制品链中没有落点 | FR-002、FR-004 |
| 同文件 §3 F3 | 引擎新增 residual-shell archive 分支，FR / 契约 / data-model / 任务行无一覆盖 | FR-001、FR-003 |
| 本仓 `.specify/specs/114-driver-stability-hardening/test-evidence/introspection-coverage.md` | 100 REC-W1 处置为 deferred，owner 为 implement 技能；在驱动中实现会与命令的 Completion Gate 重复 | A-07、FR-007 |

## Assumptions & Decisions *(adjudicated here, not asked)*

- **A-01 稳定优先的实现面**：本特性只向 implement 门增加读数与记录；「只增读数」的落点是在既有 Completion Gate 中**新增一项读数**，除该新项外既有完成条件零变化。允许变更的产物类限于 implement-feature skill 正文及其安装镜像、验证记录模板 `templates/verification-log-template.md` 的读数槽位与其安装镜像、新增声明分支检查器（源与安装镜像同批）及其测试、守卫与夹具测试。既有完成条件（枚举归 FR-006）MUST 保持逐字不变（FR-005 / FR-006）。
- **A-02 行为分支（本规格引入的新概念）**：框架内无可定位的既有定义，本规格是它当前的定义点——实现相对 implement 入口基线**新增的、改变可观察行为的条件执行路径**，包括代码/脚本中的条件、分支、循环退出、异常处理、守卫与开关构造，以及命令/技能文本中新增的条件规则（when/if/then 形态）。行为保持的移动 / 重命名 / 抽取不是新增；纯测试代码与纯格式调整不计入（测试的追溯由任务行承担）。新增/移动分类 MUST 可对照变更复核，无把握时 MUST 按新增处理。
- **A-03 追溯锚的取值域**：恰三种——本特性 `requirements.md` 的 FR 编号、本特性 `contracts/` 的契约条款编号（语法归 `shared/definitions/contract-clause-definitions.md`）、本特性 `data-model.md` 的分支（实体 / 状态 / 迁移 / 变体等可区分的数据形态路径）。锚 MUST 在本特性的正式制品中解析得到；跨特性编号、任务行、代码注释、提交说明与测试名 MUST NOT 作为锚。**解析按存在性判定**（可机械复核）：FR 编号出现在本特性 FR 定义序列；条款编号按既有条款语法在 `contracts/` 中解析；data-model 分支标识按 `data-model.md` 声明的标识语法解析（语法由 plan 固定）。存在性可解析即计 traced；存在性不等于表达性，故每行 MUST 另写一句锚—分支对应理由供复核者挑战（QA-4）。
- **A-04 基线参照物**：清单与读数相对 **implement 入口基线**计算——implement-feature skill Step 0 在首个任务前捕获**入口基线行**并写入本运行 `verification.md`：入口树的提交 SHA（`git rev-parse HEAD`）与工作树洁净状态；清单差异以该 SHA 为唯一参照物。驱动状态脊的 `baseline`（E2）行是测试预算读数，不是树基线，MUST NOT 充当参照物。捕获缺失或入口树不洁净时按「首次捕获失败」具名上送，MUST NOT 折算为零分支。
- **A-05 「按 NEW test name 同样上送」的形态**：具名（分支位置 + 不可追溯原因 + 所引而不可解析的锚）、计入 untraceable、写入验证记录（`verification.md` 的 DM-006 读数槽位）、作为未闭合门项按既有 Completion Gate 失败语义处理。NEW test name 的名称级比较与上送形态归 implement-feature skill § Test runs 与 `shared/guidelines/fast-fail.md`（指针，不复述）；本特性不新增报告机制——验证记录是上送的唯一载体（本仓无「门址报告」具名制品，该词弃用）。
- **A-06 无 `## Completion Gate` 章节**：读数仍写入 `verification.md`，但不构成完成条件；章节存在时，读数作为该章节的一项被重校验。
- **A-07 单一所有者与镜像**：义务只在 implement-feature skill 正文声明一次；命令模板、验证记录模板等载体只以指针引用。技能源与安装镜像 MUST 一致，镜像以再生成同步，MUST NOT 手改副本。
- **A-08 ai-harness 只作证据源**：引用其路径与章节号，不成为运行时依赖，也不进入任何运行时解析。
- **A-09 读数范围**：只覆盖**本特性的实现变更**（implement 入口基线 → 当前树）；不扫描既有代码库的历史分支，不回补历史特性。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 实现收尾时，每个新增行为分支都能点名并找到出处 (Priority: P1)

维护者在 implement 收尾时读到一份**声明分支清单**：实现相对入口基线新增的每个行为分支一行，写清位置、一句话行为、新增/移动分类与至少一个追溯锚（FR / 契约条款 / data-model 分支）；每个锚都在本特性的正式制品中解析得到。实现引入的规则因此不再能悄悄出现在代码或技能文本里。

**Why this priority**: ai-harness 100 的 F2/F3 是两条真实逃逸（未声明的豁免、无制品覆盖的归档分支），评审只能靠人肉发现；这是本特性要关闭的核心漏检。

**Independent Test**: 一个 seeded fixture 让实现新增 k 个行为分支且每条都引用可解析锚 → implement 收尾的门读数逐行枚举、traced = k、untraceable = 0，并写入验证记录；不依赖其他故事。

**Acceptance Scenarios**:

1. **Given** 一个实现新增 k 个行为分支且每条引用可解析锚，**When** implement 在 Completion Gate 重校验，**Then** 读数枚举 k 行，三计数一致（declared = traced + untraceable），untraceable = 0。
2. **Given** 清单相对 implement 入口基线派生，**When** 复核者按记录重算，**Then** 得到同一分支集合与同一计数（不依赖记忆或计划）。

---

### User Story 2 - 不可追溯分支与 NEW test name 同栏上送 (Priority: P1)

当某个新增分支没有任何可解析锚（或它引用的锚解析不到），运行像对待 NEW test name 一样把它**具名上送**：位置、原因、所引锚（若有）与计数写入验证记录；门项不得读绿，绝不静默吸收。

**Why this priority**: 与 NEW test name 同一纪律——新增的名字不得被静默吞掉；缺了这一条，清单就是橡皮图章，F2 那类豁免仍会在无人注意时进入实现。

**Independent Test**: 一个 seeded fixture 新增一个无锚分支 → 读数点名该分支（位置 + 原因）、untraceable = 1、门项不通过；给同一夹具补上锚后读数转绿。

**Acceptance Scenarios**:

1. **Given** 一个不可追溯的新增分支，**When** 门重校验，**Then** 读数点名该分支与原因、untraceable 计数递增、门项不通过，运行不得声明完成。
2. **Given** 分支引用的锚编号在本特性制品中不存在（悬空锚 / 跨特性编号），**When** 解析，**Then** 按无锚处理，并以上送同样的形态点名。
3. **Given** 同一分支在技能源与安装镜像中各出现一次，**When** 计数，**Then** 按源计一次；镜像一致性由既有镜像守卫判定，不重复计入。

---

### User Story 3 - 稳定封闭：新读数不改任何既有完成条件 (Priority: P2)

维护者以本特性 implement 入口基线为参照核对：本次变更只增加读数。允许差异集由被编辑的源机械派生（含镜像扇出与守卫测试钉住的声明集合），集合之外的既有表面逐字节一致；既有完成条件（枚举归 FR-006）零变化。

**Why this priority**: 输入明确「稳定优先：只增读数，不改既有完成条件」；这是把新读数并入既有门而不动摇门语义的验收底线。

**Independent Test**: 以声明的比较单元做基线/当前对照；从 owner 技能删除新读数时守卫测试转红；既有哨兵/退出码/状态机契约测试保持绿。

**Acceptance Scenarios**:

1. **Given** 机械派生的允许差异集，**When** 对 implement 入口基线比较，**Then** 集合之外逐字节一致，集合之内通过结构不变量（无未展开占位符、既有项文本不变）。
2. **Given** 从 owner 技能删除新读数，**When** 运行守卫测试，**Then** 守卫转红；既有 Completion Gate / 哨兵 / 退出码 / 状态机的契约测试保持绿。

---

### Edge Cases

- 行为保持型重构（移动 / 重命名 / 抽取）：记录为「移动」，不要求锚；分类无把握时按新增处理，MUST NOT 借分类逃逸。
- 纯测试代码中的分支：不入清单（其追溯由任务行承担）；读数只覆盖产品/运行时与命令/技能行为面。
- 零新增分支（纯格式调整等）：读数以 declared = traced = untraceable = 0 在场，不是缺席。
- 无 `## Completion Gate` 章节：读数写入 `verification.md`，不新增完成条件（A-06）。
- implement 入口基线缺失或入口树不洁净：按首次捕获失败具名上送，MUST NOT 当作零分支（A-04）。
- 锚指向本特性自己的新增 FR / 条款 / data-model 分支：正常路径；指向其他特性或不存在编号：不可解析。
- 已存在分支的行为被修改（不是新增）：本读数不覆盖；该边界以本规格 § Out of Scope 为具名载体（读数不设备注键），MUST NOT 被静默当作已覆盖。
- 本特性自身：读数引入的新条件规则（门缺席分支、移动分类）MUST 有自己的锚（自应用，FR-008）。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: implement 运行 MUST 为其实现产出一份**声明分支清单**：相对 implement 入口基线新增的每个行为分支一行，行内至少含分支位置（文件路径 + 可复核的位置标识）、一句话行为描述、新增/移动分类与追溯锚；清单 MUST 由基线到当前树的实现变更派生，MUST NOT 仅凭记忆或计划列举；派生 MUST 由确定性检查器枚举候选集（基线到当前树的差异范围），运行 MUST 对每个候选记录分类与一句话理由，检查器 MUST 校验每条候选携带分类、MUST NOT 静默丢弃候选。行为分支的判定按 A-02。
- **FR-002**: 清单的每个「新增」行 MUST 至少引用一个可解析的追溯锚，锚的取值域恰为 A-03 声明的三种（本特性 FR 编号、契约条款编号、data-model 分支）；解析按 A-03 的存在性语义，锚在本特性正式制品中解析不到即按无锚处理，且 MUST 在该行具名标注、不静默丢弃；每个可解析行 MUST 另携一句锚—分支对应理由（存在性判定不升级为表达性判定）。任务行、代码注释、提交说明与测试名 MUST NOT 作为锚。
- **FR-003**: implement 的 Completion Gate 重校验 MUST 含一项**声明分支追溯读数**：对当前树重新派生清单、逐行解析锚、报告三计数（declared / traced / untraceable，对「新增」行满足 declared = traced + untraceable；移动行单列、不参与三计数）；MUST NOT 信任早前回合或计划期的清单与读数。清单 MUST 由检查器写入本运行 `test-evidence/` 下的声明分支清单文件（机器可读；文件名与格式由 plan 固定，重推导时整份再生成），作为读数的证据；读数（三计数、untraceable 具名列表与清单文件路径）MUST 写入本运行的 `verification.md`，使读者不打开清单也能判断结果。`tasks.md` 无 `## Completion Gate` 章节时，读数仍写入 `verification.md`，但不构成完成条件（A-06）。
- **FR-004**: 不可追溯分支 MUST 以与 NEW test name 相同的方式具名上送：逐条点名分支位置、不可追溯原因与所引而不可解析的锚（若有），计入 untraceable，出现在验证记录中（DM-006 读数的 untraceable 具名列表），并在 `## Completion Gate` 章节存在时作为未闭合门项处理（A-06 的缺席情形除外）；MUST NOT 静默吸收、MUST NOT 折算为通过。上送形态的 owner 指针见 A-05。
- **FR-005**: 稳定性封闭（containment）：相对 implement 入口基线，允许变化的产物类 MUST 由被编辑源机械派生（owner 技能正文与其安装镜像、验证记录模板 `templates/verification-log-template.md` 的读数槽位与其安装镜像、新增声明分支检查器及其安装镜像、守卫/夹具测试），并由守卫测试钉住声明的集合；集合之外的既有表面（既有完成条件，其枚举归 FR-006）MUST 与基线逐字节一致，集合之内 MUST 通过结构不变量。本声明 MUST 按 `shared/guidelines/closed-set-claims.md` 的五要件书写与验算，MUST NOT 以未定义聚合词承载比较。
- **FR-006**: 本特性 MUST NOT 改变任何既有完成条件：既有 Completion Gate 项文本与判据、三连败停线与 void 规则、closure 判定、阶段序列、完成哨兵、watcher 判定与退出码、任务状态符与特性状态机 MUST 保持逐字不变；新增读数只增加观察与记录，MUST NOT 改写、收紧或放宽既有判定。
- **FR-007**: 本义务 MUST 在其唯一所有者 implement-feature skill 正文声明一次；命令模板、验证记录模板与其他载体 MUST 以指针引用，MUST NOT 复述规则。技能源 `skills/internal/implement-feature/SKILL.md` 与其安装镜像 `.specify/skills/internal/implement-feature/SKILL.md` MUST 保持一致，镜像以再生成方式同步，MUST NOT 手改副本。
- **FR-008**: 本特性自身的 implement 运行 MUST 按新读数自应用：其实现新增的每个行为分支（含读数引入的条件规则）MUST 有本特性的锚，收尾时 untraceable MUST 为 0；不可追溯项 MUST 先经上游制品补锚（requirements / contracts / data-model 修订）闭合，MUST NOT 以静默或豁免方式收尾。

### Key Entities *(include if requirement involves data)*

- **声明分支行（Declared Branch Row）**: 一个新增行为分支的记录单元——位置、行为描述、新增/移动分类、追溯锚与解析结论；一个分支一行。
- **声明分支清单（Declared-Branch Inventory）**: 一个 implement 运行的全部声明分支行，相对 implement 入口基线派生；清单的完整性由变更派生而非记忆列举保证。
- **声明分支追溯读数（Declared-Branch Traceability Reading）**: 清单的判定结果——对新增行的 declared / traced / untraceable 三计数、untraceable 具名列表与证据路径（移动行单列）；写入 `verification.md`。
- **追溯锚（Traceability Anchor）**: 指向本特性正式制品的引用——FR 编号、契约条款编号或 data-model 分支；按解析结果分为可解析与不可解析。
- **implement 入口基线**: 读数与清单的参照物——implement 入口树的提交 SHA 与工作树洁净状态，由 implement-feature skill Step 0 捕获并记录于 `verification.md` 的入口基线行（A-04）。

### Runtime Stack & Dependency Ownership

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | pytest 运行器（唯一入口 `scripts/bash/run-tests.sh`） | signed-contract | pytest 上游（本仓只消费） | 既有声明；零新增依赖 | `scripts/bash/run-tests.sh` | 新增守卫/夹具测试经该入口通过，名称级比较零新增失败 | FR-005, FR-008 | EP-001 |
| RS-002 | implement-feature 技能文本与其安装镜像 | in-scope | `skills/internal/implement-feature/SKILL.md`（镜像 `.specify/skills/internal/implement-feature/SKILL.md`） | 不适用（文本义务） | 两文件 | 规则单点声明；镜像逐字节一致 | FR-007 | EP-002 |
| RS-003 | 既有 Completion Gate 与验证记录载体 | in-scope | `shared/workflow/feature-integration.md` § Pre-Status-Flip Gate、`templates/verification-log-template.md` | 不适用（引用，不复制） | 两文件 | 读数写入 `verification.md`；既有判据不改写 | FR-003, FR-006 | EP-003 |
| RS-004 | 声明分支检查器（候选枚举 + 锚存在性解析 + 计数） | in-scope | 新增确定性检查器（落点由 plan 固定；框架脚本层与其 `.specify` 安装镜像必须同批一致） | 不适用（仓库内首方程序；零新增第三方依赖） | 检查器接口契约（脚本接口契约：`-h`/`--version` 零副作用） | 夹具红/绿两相与同树重放经唯一测试入口通过 | FR-001, FR-003 | EP-002, EP-004, EP-005, EP-006 |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: seeded fixture 中新增一个无锚行为分支时，门读数点名该分支、untraceable ≥ 1 且门项不通过；同一夹具补上锚后读数转绿（untraceable = 0）；红/绿两相可复现。 — **Path**: final
- **SC-002**: 本特性自身的 implement 收尾 `verification.md` 含该读数，三计数一致（declared = traced + untraceable）且 untraceable = 0（自应用）。 — **Path**: final
- **SC-003**: 同一树上的读数可重算：复核者按记录重放得到同一点名集合与同一计数（读数确定性）。 — **Path**: supporting
- **SC-004**: 不可追溯分支的上送三要素齐备——具名（位置 + 原因 + 所引不可解析锚（若有））、计数、记录路径；夹具与自应用中静默吸收为零。 — **Path**: supporting
- **SC-005**: 稳定性封闭按 `shared/guidelines/closed-set-claims.md` 五要件可判定：允许差异集之外逐字节一致、之内结构不变量通过；从 owner 技能删除新读数时守卫测试转红。 — **Path**: supporting
- **SC-006**: 既有完成条件零变化：既有 Completion Gate / 哨兵 / 退出码 / 状态机相关契约测试经唯一入口运行，名称级比较零新增失败。 — **Path**: supporting
- **SC-007**: 单一所有者与镜像一致：义务在 owner 技能出现一次、镜像逐字节一致、其余载体仅指针；重复检查为零。 — **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: `tests/` 中的 seeded fixture（无锚分支）与其补锚对照；两次门读数输出（红/绿）留证于 `test-evidence/`。
- **SC-002 Source**: 本特性 `verification.md` 的读数槽位与夹具运行记录。
- **SC-003 Source**: 同一树两次重算的读数 diff（程序重放），留证于 `test-evidence/`。
- **SC-004 Source**: 夹具与自应用读数中的 untraceable 行（位置 + 原因）与记录路径；静默吸收计数为零。
- **SC-005 Source**: 基线/当前按声明比较单元的逐字节比较输出 + 守卫测试红/绿两相。
- **SC-006 Source**: 受影响契约测试经 `scripts/bash/run-tests.sh` 运行后的名称级比较（`comm -13` 零新增）。
- **SC-007 Source**: owner 技能与镜像的 `diff`；指针/复述扫描（重复计数为零）。

## Clarifications

### Session 2026-11-30（clarify；自裁决，无提问）

- Q: 本特性绑定到既有 Feature 还是新建？ → A: 新建独立 Feature 118「Implement Declared-Branch Traceability（实现声明分支追溯）」，状态 Draft。证据：114 的自省覆盖表把 100 REC-W1 明确 defer 给 implement 技能 owner，并声明在驱动侧实现会与命令的 Completion Gate 重复——114 的 Feature 范围（驱动稳定性）不承接本义务；既有 Feature（007 Implement Command 为 legacy Completed 记录、004 Clarify Command 等）均无声明分支追溯的同类范围；binding-precedent 启发式未见可承接的兄弟规格（QA-1）。
- Q: implement 入口基线由谁捕获、记录在哪？ → A: 由 implement-feature skill Step 0 在首个任务前捕获**入口基线行**并写入本运行 `verification.md`——入口树的提交 SHA（`git rev-parse HEAD`）与工作树洁净状态；清单差异以该 SHA 为唯一参照物。驱动状态脊的 `baseline`（E2）行是测试预算读数，不是树基线，MUST NOT 充当参照物；原 A-04 的「既有捕获 / verification.md 的 E2 行」表述据此更正。捕获缺失或入口树不洁净 → 首次捕获失败具名上送，不折算零分支（QA-2）。
- Q: 清单派生与锚解析用什么机制——纯技能文本流程，还是确定性检查器？ → A: 采用**确定性检查器 + 逐候选记录分类**的混合机制：检查器从基线到当前树的差异枚举候选、解析锚存在性并计数；运行对每个候选记录分类（新增/移动/非分支）与一句话理由，检查器校验每条候选携带分类（MUST NOT 静默丢弃）。这是 SC-001 红/绿夹具与 SC-003 同树重放可自动化的前提；代价是允许变更产物类新增「声明分支检查器（源与安装镜像同批）及其测试」，已在 A-01/FR-005 同批写入，并新增 RS-004 承载其 owner 与联合验收。检查器落点、接口与清单文件格式由 plan 固定（QA-3）。
- Q: 锚的「可解析」按存在性还是表达性判定？ → A: 按**存在性**判定（FR 定义序列 / 契约条款语法 / data-model 标识语法，可机械复核），存在性可解析计 traced；同时每行 MUST 另写一句锚—分支对应理由——存在性不等于表达性，理由供复核者挑战，表达性争议按 fast-fail 处理，不改写读数计数（QA-4）。
- Q: 声明分支清单本身落在哪？ → A: 清单由检查器写入本运行 `test-evidence/` 下的一份机器可读清单文件（文件名与格式由 plan 固定，重推导时整份再生成），作为读数的证据；`verification.md` 只承载读数（三计数、untraceable 具名列表与清单路径），使读者不打开清单也能判断结果。`test-evidence/` 是既有证据载体，不新增存储根（QA-5）。

## Out of Scope

- 新增阶段、命令、派发机制或报告机制；修改阶段序列、哨兵、watcher 判定/退出码、重试/卡死、分解与快车道、状态机。
- 扫描或回补既有代码库与历史特性的分支（只覆盖本特性的实现变更）。
- 覆盖「已存在分支的行为修改」（只覆盖新增分支；边界以本条为具名载体，读数不设备注键）。
- 跨仓库或外部命名空间的锚解析；ai-harness 仅为证据源。
- 自动改写上游制品以补锚（补锚是上游修订，不是读数动作）。