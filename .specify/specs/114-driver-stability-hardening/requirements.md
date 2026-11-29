# Requirements Specification: Driver Stability Hardening — 驱动流程稳定性硬化（合并后门、状态门、归属信封与运行期记录卫生）

**Requirement Branch**: `114-driver-stability-hardening`  
**Created**: 2026-11-29  
**Status**: Draft  
**Flow Class**: execution
**Flow Type**: -
**Input**: User description: "稳定性硬化：把 ai-harness 多个特性实现自省出的驱动级摩擦落入 sdd-loop-driver 开发流程，底线「稳定优先」。(1) 合并后、状态翻转前在集成树重测失败名；(2) U1 断点/规格解析歧义即 fail-closed；(3) implement 完成条件包含 Planned→Implemented 状态门；(4) review 载荷携带 implement 记录的评审 base/head 并在记录中点名；(5) 提交按故事/任务切片分组，混合提交具名披露；(6) 运行期记录与合并备份落在受忽略根并定义处置；(7) stage-runner 信封补 run=（向后兼容）；(8) watch 窗口在宿主超时下改用 once/host-monitor 兜底并记录读数。边界：不改阶段序列、哨兵、watcher 判定与退出码、重试/卡死、分解与快车道；不新增存储/派发机制。"

## Related Feature *(mandatory)*

**Feature ID**: 114  
**Feature Name**: Driver Stability Hardening（驱动流程稳定性加固）

## Overview

`ai-harness`（41 个特性、100 个规格、41 个 Ready-for-Review/Sealed 等状态）的近期实现记录显示一类**跨特性复发的驱动级摩擦**：工作树内的绿灯在合并树上变红、状态门与评审区间靠人工补账、运行期记录污染树遍历守卫、以及监听/归属信封与宿主行为不一致。这些摩擦不是某个业务特性的缺陷，而是 **sdd-loop-driver 开发流程**的稳定性缺口。本特性把这些缺口收敛为 8 条可验收的流程义务，并坚持「稳定优先」：**文档与证据义务为主，唯一脚本改动是信封缺陷修复**，不改变任何既有判定语义。

**证据锚（ai-harness 实读，路径相对该仓）**：

| 证据 | 事实 | 对应优化 |
|---|---|---|
| `.ah/specs/099-pre-action-structure-review/review.md` §5.2 REC-A1 / I1 | 守卫在**合并树**上红（102 vs 101 失败名），工作树测量看不见；状态翻转先于重测 | 合并后门重测（FR-001/002） |
| `.ah/specs/099-.../review.md` §5.2 REC-A2 | 合并备份 `*.pre-<slug>-<slice>` 进入树，树遍历守卫误红 | 运行期根与处置（FR-008） |
| `.ah/specs/089-loop-state-interruption-lifecycle/review.md` §5.3 | 评审基准按 `feature-first-commit` 解析，trunk 前进后区间膨胀；规格解析不歧义失败 | 评审 base 携带（FR-005）、U1 fail-closed（FR-003） |
| `.ah/specs/090-loop-state-recovery/review.md` §5.3 REC-W1/REC-W2 | 基线捕获与提交分组依赖人工补账；按切片分组提交可被混合提交绕过 | 前提漂移记录（FR-007）、提交分组（FR-006） |
| `.ah/specs/100-migrate-skill-prefix/review.md` §5.1/§5.3 | 32 行任务在 implement 中补 2 行 re-pin；实现引入的行为分支未回链需求 | 状态门与完成条件（FR-004）、分组/披露（FR-006） |
| 本仓特性 113 运行记录（2026-11-28，review P0 F1） | implement 未落 `Planned → Implemented`，review 以 P0 截获 | 状态门（FR-004） |
| 本仓特性 113 运行观察（框架观察 1/2） | runner 的 pid/status 行无 `run=`，watcher 判 `unattributed`；窗口在宿主超时下被移到后台 | 信封 `run=`（FR-009）、宿主兜底（FR-010） |

**稳定性口径**：任何新增义务都只作用于**驱动侧的读与记账**（U4 读数、载荷字段、参考文档），不改变阶段内部命令、哨兵字面量、watcher 判定/退出码、卡死处置、分解与快车道语义、测试预算槽位；不新增存储、注册表或派发机制。

## Assumptions & Decisions *(adjudicated here, not asked)*

- **A-01 稳定优先的实现面**：FR-001…FR-008、FR-010 全部落在驱动参考文档与阶段载荷；唯一脚本改动是 FR-009 的 `run=` 字段（向后兼容：缺省为空，watcher 现有判定不变）。
- **A-02 义务归属不搬家**：提交分组归 `shared/workflow/artifact-commit-step.md`、基线捕获归 implement 技能、状态门归 `shared/workflow/acceptance-hardening.md`——驱动只**引用并在 U4 读取/记账**，不复述其规则。
- **A-03 ai-harness 只作证据源**：引用其绝对路径与章节，不成为运行时依赖。
- **A-04 运行期根**：驱动运行期记录与合并备份 MUST 落在 `.specify/.tmp/sdd-loop/` 下（已由 `.specify/.gitignore` 的 `.tmp/` 规则覆盖）；若既有实现把备份落在别处，按 FR-008 迁入并定义处置。
- **A-05 评审 base 解析**：`git-delta-review.sh base --spec` 已 fail-closed（无档退出 2）；驱动无需新解析器，只负责**携带 implement 记录的 base/head**。
- **A-06 U1 解析**：断点探测以「唯一 spec 目录」为准；多于一个匹配或缺失即具名停线，不猜。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 合并后、翻转前重测，合并树红不再逃到下一次评审 (Priority: P1)

驱动在特性线合入 trunk 之后、状态翻转之前，于**集成树**上重跑定向/全量失败名比较；出现新失败名即停线并具名阻断，不翻转状态。

**Why this priority**: ai-harness 099 的唯一 P1 回归只在合并树可见，靠下一次评审才发现；这是最贵的漏检。

**Independent Test**: 在 seeded fixture 中让一个守卫仅于合并树变红 → 驱动在翻转前捕获并阻断，集成记录含比较证据；无新失败名时正常翻转并留证。

**Acceptance Scenarios**:

1. **Given** 一条线已合并到 trunk，**When** 驱动执行整合收尾，**Then** 失败名比较在集成树执行并写入集成记录，且发生在状态翻转之前。
2. **Given** 合并树比较出现新失败名，**When** 驱动继续收尾，**Then** 状态不翻转，线标为 blocked 并点名新失败名。

---

### User Story 2 - 完成条件闭合成状态门与评审区间 (Priority: P1)

implement 阶段的完成条件包含 `Planned → Implemented` 在两载体落账；review 载荷携带 implement 记录的评审 base/head 并在记录中点名；U1 遇到歧义规格目录即 fail-closed。

**Why this priority**: 状态门漏账会被 review 以 P0 截获（本仓 113），评审区间错配会让代码段永远无法 pass（ai-harness 089/099）。

**Independent Test**: 三个夹具——缺状态门的 implement 被 U4 拒绝；缺 base 记录的 review 解析并记录或 fail-closed；歧义规格目录使 U1 具名停线。

**Acceptance Scenarios**:

1. **Given** implement 产物存在但两载体状态仍是 Planned，**When** U4 校验，**Then** 判未完成并点名缺失的载体。
2. **Given** review 载荷携带记录的 base/head，**When** 评审落盘，**Then** 记录中点名区间且与 implement 记录一致；不一致时告警。
3. **Given** 断点探测命中两个候选 spec 目录，**When** 驱动继续，**Then** 具名停线，不择一。

---

### User Story 3 - 运行期记录与归属信封不再污染树与监听 (Priority: P1)

驱动运行期记录与合并备份落在受忽略根并按保留纪律处置；stage-runner 的 pid/status/heartbeat 信封带 `run=`，watcher 既有归属判定可直接使用；宿主把窗口调用移到后台时改用 once/host-monitor 并记录读数。

**Why this priority**: 树遍历守卫被运行期副本打红（099 I1）、归属判 unattributed、窗口被宿主移后台——三者都让无人值守的绿灯不可信。

**Independent Test**: 一次 fixture 驱动运行后 `git status` 干净、树遍历守卫不命中运行时根；runner 信封含 `run=` 且 watcher 判 `own`；宿主超时场景的读数被记录的 once/host-monitor 兜底。

**Acceptance Scenarios**:

1. **Given** 一次含合并备份的驱动运行，**When** 运行结束，**Then** `git status` 不出现运行期副本，保留纪律的处置路径被点名。
2. **Given** runner 以 `--run <id>` 启动，**When** 读取 pid/status 行，**Then** 行内含 `run=<id>`；旧格式（无 run）仍被接受。
3. **Given** 宿主工具超时把窗口调用移到后台，**When** 驱动续跑，**Then** 使用 once/host-monitor 兜底并在状态脊记录该读数。

---

### User Story 4 - 提交分组与证据口径可读可查 (Priority: P2)

提交按故事/任务切片分组；混合提交在阶段收尾具名披露；基线前提漂移在证据头记录一次。

**Why this priority**: 混合提交与漂移未记录让评审每轮重新推导（089/090/100 复发）。

**Independent Test**: 夹具中的混合提交被 wrap-up 点名；基线 SHA 漂移写入证据头一次。

**Acceptance Scenarios**:

1. **Given** 一次交付提交跨两个切片，**When** 阶段收尾，**Then** wrap-up 具名披露该混合提交与理由。
2. **Given** 基线捕获的参照与实际 SHA 不同，**When** 写下基线行，**Then** 证据头记录一次漂移，不静默。

---

### Edge Cases

- 只读阶段（analyze）合并后重测不适用——重测只属于写线的整合收尾。
- 线从未合并（abandoned）→ 重测步骤跳过并具名说明。
- 旧 runner 输出无 `run=` → watcher 按既有 legacy 归属处理，不回退为失败。
- 宿主无 monitor 能力 → once 快照循环并在状态脊记录 `effective_reason`。
- 提交分组与既有提交纪律冲突 → 以 artifact-commit-step 为 owner，驱动只披露不另立规则。
- 状态门由其他机制（如 review 修复轮）落账 → U4 只校验两载体一致，不限定由哪个命令执行。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: 写线的整合收尾 MUST 在**状态翻转之前**、于集成树执行一次失败名比较（定向集或全量，按线的测试预算），并把比较命令、基线/终态失败名路径与结论写入集成记录与 U6 报告。
- **FR-002**: 合并后比较出现**新增失败名**时，驱动 MUST NOT 翻转特性状态；MUST 把线标为 blocked、点名新增失败名与证据路径，并按快速失败上送。
- **FR-003**: U1 断点探测 MUST 以唯一 spec 目录为准；命中零个或多个候选时 MUST 具名停线，MUST NOT 猜选。
- **FR-004**: implement 阶段的 U4 完成条件 MUST 包含 `Planned → Implemented`（目标值 [[STR-002]]）在特性索引行与详情文件两载体一致落账；缺失或不一致即判未完成并点名。
- **FR-005**: review 阶段载荷 MUST 携带 implement 记录的评审 base/head，评审记录 MUST 点名该区间；记录缺失时评审 MUST 按 code-review 的既有 fail-closed 规则解析并记录，MUST NOT 静默猜基准。
- **FR-006**: 驱动 MUST 在阶段尾要求提交按故事/任务切片分组（owner：`shared/workflow/artifact-commit-step.md`）；混合提交 MUST 在 wrap-up 具名披露与理由，MUST NOT 另立提交规则。
- **FR-007**: 驱动 MUST 在 baseline E2 行记录一次「前提漂移」读数（捕获参照 SHA vs 任务前提 SHA）；漂移存在时写入证据头，MUST NOT 静默。
- **FR-008**: 驱动运行期记录与合并备份 MUST 落在受忽略的运行时根（缺省 [[STR-003]]）；若模板或流程新增运行期目录，MUST 在同一次变更内更新 `.specify/.gitignore` 模板与本仓安装副本，并定义保留/处置路径。
- **FR-009**: `stage-runner.sh` MUST 在 pid/status/heartbeat 信封中写入 [[STR-001]]`<run_id>`（通过显式参数或环境变量传入）；字段缺失时保持旧格式且 watcher 既有判定不变（向后兼容）；MUST 有契约测试。
- **FR-010**: watch 窗口在宿主把有界调用移到后台或工具超时成为限制时，驱动 MUST 使用 once 快照 + 宿主 monitor 作为受支持兜底，并在状态脊记录 `requested/effective/effective_reason` 读数；MUST NOT 改变 watcher 的终止判定与退出码。
- **FR-011**: 本特性 MUST NOT 改变阶段序列、完成哨兵字面量、watcher 判定/退出码、重试与卡死处置、分解与快车道语义、测试预算槽位；MUST NOT 新增存储、注册表或派发机制。
- **FR-012**: 每条新增义务 MUST 落在其所有者参考/命令面，`SKILL.md` 只含指针；MUST NOT 复述 owner 的规则表。
- **FR-013**: 每个优化点 MUST 在本规格或 plan 的可追溯表中指向一条 ai-harness 证据锚（路径 + 章节/发现号）。

### Key Entities *(include if requirement involves data)*

- **Integration re-measure record（合并后重测记录）**：集成树上的失败名比较命令、基线/终态路径、结论；U6 报告引用。
- **Stage gate reading（阶段门读数）**：状态门两载体一致性、评审 base/head、提交分组披露的 U4 读数。
- **Runtime root（运行期根）**：驱动记录与合并备份的受忽略落点及处置路径。
- **Attribution envelope（归属信封）**：pid/status/heartbeat 行上的 `line=/run=/stage=/event=` 字段。
- **Host watch fallback（宿主监听兜底）**：once 快照 + monitor 的读数与原因。

### Runtime Stack & Dependency Ownership

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | POSIX `bash`（runner 与 watcher） | signed-contract | bash 上游 / 运行环境（本仓只消费） | 不新增版本下限；FR-009 只加可选字段 | `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | 信封含 `run=` 时 watcher 判 `own`；缺省时旧路径不变 | FR-009, FR-010 | 既有脚本，无新依赖 |
| RS-002 | CPython `>=3.8` 标准库（契约测试与度量脚本） | signed-contract | CPython 上游（本仓只消费） | `pyproject.toml` 既有 `requires-python`；零新增依赖 | `pyproject.toml` | 新增契约测试经唯一入口通过 | FR-009, FR-011 | 无新增依赖 |
| RS-003 | `pytest` 运行器（唯一入口 `scripts/bash/run-tests.sh`） | signed-contract | pytest 上游（本仓只消费） | 既有声明；零新增依赖 | `scripts/bash/run-tests.sh` | 新增/受影响测试经该入口运行，失败名零新增 | FR-009, FR-011 | 入口不变 |
| RS-004 | 既有状态门与提交纪律 owner 文档 | in-scope | `shared/workflow/acceptance-hardening.md`、`shared/workflow/artifact-commit-step.md` | 不适用（引用，不复制） | 两文件 | 驱动只引用；无第二份规则表 | FR-004, FR-006 | 指针形态 |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 写线整合收尾的集成记录 100% 含合并后失败名比较（命令、基线/终态路径、结论），且时间戳先于状态翻转。 — **Path**: final
- **SC-002**: seeded fixture 中「仅合并树变红」的守卫被驱动在翻转前捕获，状态不翻转（阻断路径可复现）。 — **Path**: final
- **SC-003**: 缺状态门/缺 base 记录/歧义 spec 目录三类夹具分别被 U4/U1 拒绝并点名，零静默通过。 — **Path**: supporting
- **SC-004**: 一次含合并备份的 fixture 运行后 `git status` 零运行期副本；树遍历守卫不命中运行时根。 — **Path**: supporting
- **SC-005**: runner 信封 `run=` 契约测试红绿可复现；缺省旧格式下既有 watcher 测试全绿（向后兼容）。 — **Path**: supporting
- **SC-006**: 稳定性封闭：阶段序列/哨兵/退出码/分解/快车道相关的既有契约测试差异为零。 — **Path**: supporting
- **SC-007**: 文档单一所有者：每条新增义务在其 owner 页面出现一次，`SKILL.md` 仅指针（重复检查为零）。 — **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: 集成记录/U6 报告中的比较行与状态翻转提交时间；按 fixture 与真实运行各取一次读数。
- **SC-002 Source**: `tests/` 中的 seeded fixture（合并树红）与其驱动读取；红/绿两相输出留证。
- **SC-003 Source**: 三类夹具测试的退出码与点名文本。
- **SC-004 Source**: fixture 运行后的 `git status --porcelain` 与守卫扫描输出。
- **SC-005 Source**: 新增契约测试 + 既有 watcher 测试集经 `scripts/bash/run-tests.sh` 的名称级比较。
- **SC-006 Source**: 受影响契约测试的前后失败名 diff（零新增）。
- **SC-007 Source**: 文档重复检查（同一规则出现次数）与 `SKILL.md` 指针扫描。

## Shared Strings

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `run=` | FR-009, 契约测试, watcher 归属判定 |
| `STR-002` | `Implemented` | FR-004, 状态门夹具 |
| `STR-003` | `.specify/.tmp/sdd-loop/` | FR-008, 运行期根夹具 |

## Clarifications

### Session 2026-11-29（clarify；自裁决，无提问）

- Q: 合并后重测用什么比较？ → A: 复用测试预算 owner 既有的 `--names-out` 名称级比较（baseline/final），在**集成树**执行，先于状态翻转；结果写入集成记录与 U6 报告（QA-1）。
- Q: review 的 base/head 从哪来？ → A: 从 implement 记录的 E2 baseline 行与 closure 行字段携带（baseline commit / final commit）；记录缺失时按 code-review 既有 fail-closed 解析并记录，不猜（QA-2）。
- Q: 运行期根与合并备份落哪？ → A: 保持 `.specify/.tmp/sdd-loop/` 为受忽略根；合并备份迁入其下，处置走保留纪律；模板与安装副本的 `.gitignore` 同批更新（QA-3）。
- Q: `run=` 如何传入且如何兼容？ → A: `stage-runner.sh` 接受显式参数或环境变量；缺省时不写该字段，旧格式与既有 watcher 测试不变（QA-4）。
- Q: 宿主窗口超时的兜底是否改 watcher？ → A: 不改 watcher 判定/退出码；驱动改用 once 快照 + 宿主 monitor，并在状态脊记录 `requested/effective/effective_reason`（QA-5）。
- Q: 状态门与提交分组由谁执行？ → A: 状态门归 `shared/workflow/acceptance-hardening.md`、提交分组归 `shared/workflow/artifact-commit-step.md`；驱动只读取/披露，不另立规则（QA-6）。

## Out of Scope

- 重写阶段命令内部流程、watcher 判定或退出码、卡死/重试、分解与快车道语义。
- 新增运行时服务、注册表、存储或派发机制。
- 修复 ai-harness 自身的业务缺陷；只吸收其驱动级教训。
- 评审工具（code-review）基准解析算法本身的改动——沿用其既有 fail-closed 行为。