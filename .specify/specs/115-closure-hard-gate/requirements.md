# Requirements Specification: Closure Hard Gate — 闭合硬门（implement 收尾对将被闭合的确切树运行 closure 判定并把载荷写入阶段证据）

**Requirement Branch**: `115-closure-hard-gate`  
**Created**: 2026-11-30  
**Status**: Draft  
**Flow Class**: execution
**Flow Type**: -
**Input**: User description: "闭合硬门：在 acceptance-hardening § Feature Status 与 sdd-loop-driver 的独立校验中固化——IMPLEMENT-DONE / U4 PASS 之前，必须对**将被闭合的确切树**运行 closure-acceptance-check 并把载荷写入阶段证据；block 裁决禁止状态翻转与完成信号。来源：REC-114-01（Feature 114 review P0；F1/A1/A3/I2，REC-113-01 复发）。稳定优先：只增加读数与证据义务，不改哨兵字面量、退出码、状态机；不得与既有 closure 判定冲突。"

## Related Feature *(mandatory)*

**Feature ID**: 115  
**Feature Name**: Closure Hard Gate（闭合硬门）

## Overview

Feature 114 的评审记录了一个**框架级复发缺口**：implement 阶段把收尾报告为「closure checker `accept`」、两载体翻转 `Planned → Implemented`，但对同一棵树的确定性复跑返回 `block`——阶段从未运行判定，也没有留下任何判定记录；错误读数随后作为「已知证据」进入 review 阶段的派发载荷。同一缺口更早由 REC-113-01 记录，却从未落成硬门。

本特性把 implement 收尾变成一条**记录式硬门**：在发出完成哨兵与写入 `Implemented` 之前，必须对**将被闭合的确切树**运行 `closure-acceptance-check`，并把完整载荷持久化到阶段证据；驱动 U4 从记录载荷与在收尾提交上的独立复跑两个读数校验同一件事。`block` 裁决禁止状态翻转与完成信号。稳定优先：只增加读数与证据义务，不改完成哨兵字面量、判定引擎退出码与状态机；与既有 closure 判定不冲突——既有 owner 仍是唯一裁决者，本特性只要求它的读数被运行、被记录、被读取。

**证据锚（框架源路径，相对本仓）**：

| 证据 | 事实 | 对应义务 |
|---|---|---|
| `.specify/specs/114-driver-stability-hardening/review.md` § 5.4 REC-114-01（P0） | implement 收尾硬门：对将被闭合的确切树运行 closure checker 并把载荷落入阶段证据；`block` 禁止状态翻转与完成信号；目标面为 acceptance-hardening § Feature Status 与驱动 § Independent Verification | FR-001…FR-004 |
| 同上 § 3 F1 | implement 收尾报告为 `accept`、两载体翻转，而同树复跑为 `block`；无任何判定记录；错误读数进入 review 派发载荷 | FR-001、FR-003 |
| 同上 § 2.2 A1 | `verification.md` 缺 smoke 三字段，判定 completeness 条件不成立，`block` 理由 `status-claims-implemented-but-blocked` | FR-001 |
| 同上 § 2.2 A3 | 被评审提交处仍有打开的任务行，而两载体已断言 `Implemented` | FR-001 |
| 同上 § 2.3 I2 | 状态翻转时任务行自己的前置条件（「仅当 closure checker accept；写阶段证据索引」）在同一棵树中未满足，delta 无判定记录 | FR-001、FR-003 |
| `.specify/specs/113-surface-interface-classification/review.md` § 5 REC-113-01 | 同一硬门的首次记录（implement 收尾硬门），当时未落成 | FR-001、FR-002 |
| `.specify/specs/114-driver-stability-hardening/test-evidence/closure-accept.json` + `stage-evidence-index.md`（修复提交 `a89d64114`） | 实例面已以「载荷文件 + 证据索引 + 复跑 accept」闭合；框架门仍未落地 | FR-001、FR-003 |

**稳定性口径**：任何新增义务都只作用于**驱动与 implement 面的读与记账**（判定读数、载荷文件、U4 增补读数、指针），不改变阶段内部命令语义、完成哨兵字面量、判定引擎的退出码 / verdict / 理由集、`Planned → Implemented` 四条件与 `Blocked` 转换、review 的 Acceptance Reality Check、seal 判定；不新增存储、注册表、台账或派发机制。

## Assumptions & Decisions *(adjudicated here, not asked)*

- **A-01 稳定优先的交付面**：本特性只新增读数与证据义务——两个框架源文档（判定义务 owner 与驱动 U4 读取面）及其 `.specify/` 镜像、为满足 FR-004 而落的消费面指针行（含其既有生成器副本）、新增契约测试；**不改任何脚本**（含判定引擎本体）、哨兵字面量与声明、退出码、状态机、watcher 判定、阶段序列、分解与快车道。
- **A-02 执行侧与校验侧两个读数**：implement 执行侧在翻转与完成信号之前运行判定并持久化载荷；驱动 U4 读取记录载荷并在收尾提交的确切树上独立复跑。两个读数互不替代：执行侧记录让「没有运行就没有闭合」可判定，U4 复跑让「记录必须与确切树一致」可判定。
- **A-03 载荷落点与形态**：落点为既有阶段证据目录 `EVIDENCE_DIR`（driver 骨架既有定义）下的固定文件 [[STR-004]]；内容为判定引擎以其声明的输出口 `--json-out` 写出的完整 JSON 载荷（含 `verdict`、`reasons`、`final_path`、`completion_conditions`、`waived` 等引擎字段，字段集归引擎与其 owner，本规格不复述）。不新增存储机制；修复后的重跑以固定文件承载**最后一次（闭合用）读数**，更早读数的结论在执行侧回传与阶段证据索引（`<spec-dir>/test-evidence/stage-evidence-index.md`，形态同 114 先例实例 `.specify/specs/114-driver-stability-hardening/test-evidence/stage-evidence-index.md`）中留痕；本次闭合用读数的身份行（`CLOSURE_READING_COMMIT` / `CLOSURE_READING_TREE_STATE` / `CLOSURE_READING_AT`，见 FR-001）与该读数同批记入该索引——`CLOSURE_READING_COMMIT` 取读数时刻的 `git rev-parse HEAD`（被测候选收尾树的提交，即 implement 收尾提交的第一父提交）；读数 MUST 在工作树干净时进行，读数与翻转之间 MUST NOT 落入任何提交。
- **A-04 豁免复现**：判定引擎的 `--waive` 语义不变；若记录载荷的 `waived` 非空，U4 复跑 MUST 采用与载荷记录的相同豁免集（否则两个读数不可比）；`waived` 为空时复跑即无豁免调用。
- **A-05 镜像与提交纪律**：框架源修改 MUST 同批同步 `.specify/` 镜像（既有 `scripts/python/sync-mirrors.py`，镜像逐字节一致）；提交按既有切片分组纪律，只含本特性产物。
- **A-06 范围边界**：review 的 Acceptance Reality Check、seal 判定与 `Implemented → Ready for Review` 条件不在本特性；REC-114-02 / REC-114-03 / REC-114-04（red-run 证据、评审区间、收尾写集时序）也不在本特性。与既有 closure 判定冲突时以既有 owner 为准——本特性只增加读数与证据，不引入第二判据。
- **A-07 术语**：**完成信号** = implement 阶段的完成哨兵（字面量与模板 owner：`shared/declarations/facts/driver-completion-sentinels.yaml`）；**将被闭合的确切树** = 执行侧：全部 implement 产物（任务行、验证状态行、smoke 记录、阶段证据）定稿、工作树干净、两状态载体尚未写入 `Implemented` 的候选收尾树，其提交号即 `CLOSURE_READING_COMMIT`；U4 侧：implement 收尾提交之树 = 该候选树加上收尾提交自身带入的声明写入（载荷、身份行、两载体翻转）；**implement 收尾提交** = 两状态载体由 `Planned` 变为 `Implemented` 的那一次提交；**翻转** = 在特性索引行与详情文件两载体写入 `Implemented`。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 没有记录就没有闭合：执行侧对确切树运行判定并落载荷 (Priority: P1)

驱动派发的 implement 阶段在收尾时更新两状态载体并发出完成信号。本故事要求：除非判定引擎**已在该次收尾的确切树上实际运行**、载荷已写入阶段证据、且 verdict 允许，否则闭合不得发生——阶段不得以文字声称「checker accept」代替一次真实运行。

**Why this priority**: 这正是 F1 的直接根因——判定被声称而未运行，错误读数随后作为「已知证据」传播进 review 阶段；不先修执行侧，U4 再严也只是事后拦截。

**Independent Test**: 三态夹具——accept 树、block 树（如缺 smoke 记录）、只有文字声称而无载荷的树。accept 树正常闭合且载荷在场；后两者不产生翻转与完成信号，block 树载荷含 block 理由；仅有声称的树在阶段证据中查无载荷。

**Acceptance Scenarios**:

1. **Given** 候选收尾树全部产物定稿且两状态载体仍为 `Planned`，**When** implement 收尾准备翻转与发出完成信号，**Then** 判定引擎在该树运行、完整载荷经 `--json-out` 写入 [[STR-004]]，执行侧回传点名载荷路径与 `verdict`，且只有 [[STR-002]] 才继续翻转与完成信号。
2. **Given** 判定引擎在该树返回 [[STR-003]]，**When** implement 收尾尝试闭合，**Then** 两载体不写入 `Implemented`、不发出完成信号 [[STR-001]]，以显式异常行回传载荷指针与理由；线的后续处置归驱动既有停线程序。
3. **Given** 收尾报告只含「closure checker accept」的文字声称而阶段证据无载荷文件，**When** U4 校验（见 US2），**Then** 该声称不构成通过，阶段判未完成。

---

### User Story 2 - U4 用记录与复跑两个读数校验确切树 (Priority: P1)

驱动对 implement 的独立校验（U4）增加关闭面读数：读取阶段证据中的判定载荷，并在 implement 收尾提交的确切树上独立复跑同一判定引擎；任一读数缺失、为 block 或彼此 verdict 不一致，阶段即判未完成，不派发下一阶段。

**Why this priority**: Feature 114 的 U4 只读取了两载体状态而未读判定记录，`block` 的树因此通过了 U4；记录式硬门必须同时被独立校验读取。

**Independent Test**: 驱动 U4 段为全部拒绝分支各写具名判定——载荷缺失、为空、不可解析或读数身份缺失 / 与被校验收尾提交的第一父提交不匹配；载荷非 `accept`；复跑非 `accept`；两读数 `verdict` 不一致；`waived` 无法复现；收口后包含性读数缺失或非绿——并写明放行条件与 U4 读数留痕义务；由 C-107/C-108/C-112 的契约测试在文本级钉住（本特性的可测形态为段落文本一致，不设行为夹具）。

**Acceptance Scenarios**:

1. **Given** implement 回传完成且阶段证据含 [[STR-002]] 载荷，**When** U4 在收尾提交上复跑判定引擎，**Then** 复跑亦为 [[STR-002]] 才放行；U4 读数（命令、退出码、verdict、载荷指针）按既有 `stage-status` 行约定留痕（owner：`skills/external/sdd-loop-driver/references/efficiency-model.md` § 2.4；行落 `EVIDENCE_DIR`）。
2. **Given** 载荷缺失、为空、不可解析或 verdict 为 [[STR-003]]，**When** U4 校验，**Then** 阶段判未完成并点名缺失项或理由，下一阶段不派发。
3. **Given** 载荷为 [[STR-002]] 但复跑为 [[STR-003]]（树已漂移），**When** U4 校验，**Then** 判未完成并同时点名两个读数与载荷指针。

---

### User Story 3 - 单一所有者与零判定变更：既有 closure 判定不被改写 (Priority: P2)

硬门义务只定义在判定状态机的 owner 页；驱动参考只携带 U4 读数程序并以路径加章节锚指向 owner；既有四条件、四转换、哨兵字面量、退出码与理由集、review 的 Acceptance Reality Check、seal 判定零变更，既有契约测试失败名零新增（相对冻结基线）。

**Why this priority**: 稳定优先——114 已多轮固化的判定面不能被本特性改写；单一所有者是义务可维护、可复核的前提。

**Independent Test**: 重复扫描（义务定义只出现一次）、字节比较（引擎与哨兵声明不变）、既有判定面契约测试经唯一入口运行且失败名零新增（相对冻结基线）。

**Acceptance Scenarios**:

1. **Given** 本特性变更落地，**When** 扫描 owner 页与各消费面，**Then** 硬门义务的定义只在 `shared/workflow/acceptance-hardening.md` § Feature Status 出现一次，驱动参考只含 U4 读数程序与指针，implement 命令面只含指针。
2. **Given** 既有判定面契约测试，**When** 经 `scripts/bash/run-tests.sh` 运行，**Then** 失败名零新增（相对冻结基线；既有失败名与成因具名披露），判定引擎与哨兵声明的文件字节与基线一致。

---

### Edge Cases

- **判定引擎退出码 2**（输入缺失或不可解析）：这是产物或调用的输入缺陷，**从不是** `accept`；修复后重跑；无法修复时以异常行回传载荷/错误指针，不翻转、不发完成信号。该分支不写载荷与读数身份，目标固定文件若已有旧载荷，该旧载荷（连同其旧身份）不得被读作本次读数。退出码语义仍归既有 owner。
- **载荷陈旧**（取自更早的树）：机械判据是读数身份——U4 先要求身份行在场、`CLOSURE_READING_COMMIT` 等于被校验收尾提交的第一父提交（`git rev-parse <收尾提交>^`）、树状态与时间戳可解析，任一不成立即判载荷非本轮读数（SC-002 载荷读取分支）；身份匹配后，U4 在收尾提交上复跑，若复跑与载荷 verdict 不一致即判未完成。SC-001 不为该类设独立夹具；检测即本行与 SC-002 的读数身份判据及 verdict 不一致判据。
- **载荷 `claimed_status` 差异**：执行侧读数发生在翻转前（`Planned`），U4 读数发生在收尾提交（`Implemented`）——这是预期差异，不构成不一致；读数身份匹配后，比较只在 verdict 上进行。
- **`waived` 非空**：U4 按 A-04 复现相同豁免集；无法复现时两读数不可比，判未完成并点名。
- **收尾按既有行为落 `Blocked`**：`Planned → Blocked` 是既有允许转换，本特性不改；但该路径仍不得发出完成信号。
- **expression 类特性线**：判定引擎按其既有类别规则处理 final 路径（该类 final 路径为空集时规则为空真），本门不新增类别分支。
- **非驱动路径手工运行 implement**：命令侧「先运行判定、后写状态」的既有义务不变；U4 读数只存在于驱动路径。
- **修复后重跑**：固定载荷文件承载最后一次闭合用读数；更早的 block 结论留在执行侧回传与阶段证据索引中，不静默丢弃。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: implement 阶段的收尾 MUST 在写入 `Implemented`（两状态载体）与发出完成信号 [[STR-001]] 之前，对**将被闭合的确切树**运行 closure 判定引擎，并以引擎声明的 `--json-out` 输出口把完整载荷写入阶段证据目录的固定文件 [[STR-004]]；执行侧回传 MUST 点名载荷路径与 `verdict`，并把该读数的身份行与载荷同批写入阶段证据索引：`CLOSURE_READING_COMMIT=<40-hex>`（读数时刻的 `git rev-parse HEAD`——被测候选收尾树的提交，即 implement 收尾提交的第一父提交）、`CLOSURE_READING_TREE_STATE=candidate-close-out-tree`（全部 implement 产物定稿、工作树干净、两载体仍为 `Planned` 的候选收尾树）、`CLOSURE_READING_AT=<ISO-8601 UTC>`；读数 MUST 在工作树干净（`git status --porcelain` 为空）时进行，读数与翻转之间 MUST NOT 落入任何提交——载荷、身份行与两载体翻转 MUST 同批落入 implement 的单一收尾提交；未写出载荷的尝试（含退出码 2）MUST NOT 写身份行。确切树（执行侧）= 全部 implement 产物定稿、工作树干净、两载体尚未写入 `Implemented` 的候选收尾树；确切树（U4 侧）= implement 收尾提交之树；更早的读数不构成对该树的测量。载荷 `verdict` 为 [[STR-003]] 时，MUST NOT 在任一载体写入 `Implemented`、MUST NOT 发出 [[STR-001]]，MUST 以显式异常行回传载荷指针与理由。退出码 2 MUST 按输入缺陷修复后重跑，MUST NOT 读作 [[STR-002]]；退出码 2 的尝试不写载荷，目标固定文件若已有旧载荷，该旧载荷 MUST NOT 被读作本次收尾的读数——其判据是旧载荷的读数身份缺失，或其 `CLOSURE_READING_COMMIT` 不等于本次收尾提交的第一父提交。本门的读数与包含性判定止于 implement 收尾提交：该提交之后的变更不在本门判定范围内。
- **FR-002**: `shared/workflow/acceptance-hardening.md` § Feature Status MUST 成为该硬门义务的唯一 owner：写明「记录式运行 + 载荷持久化 + `block` 禁止翻转与完成信号 + 退出码 2 是输入缺陷」的硬门读数，并保持既有结构不变——`Planned → Implemented` 四条件与四条 `Blocked` 转换 MUST NOT 增删或改写；verdict 所有权、理由集与退出码 MUST NOT 变化；MUST NOT 新增状态值、转换、第五条件或第二计数器。该硬门是既有确定性判定的**读数与证据义务**，不是第二判据。
- **FR-003**: `skills/external/sdd-loop-driver/references/stage-prompts.md` § Independent Verification MUST 增加 implement 的 U4 增补读数：读取 [[STR-004]] 载荷与其读数身份（载荷缺失、为空或不可解析，或身份行缺失、不可解析、`CLOSURE_READING_COMMIT` 不等于被校验收尾提交的第一父提交，即判未完成并具名）；载荷 `verdict` 为 [[STR-003]] 或非 [[STR-002]] 即判未完成并点名理由；并在 implement 收尾提交的确切树（该提交之树，两载体已为 `Implemented`）上独立复跑同一判定引擎（载荷 `waived` 非空时按 A-04 复现同一豁免集），复跑 `verdict` 为 [[STR-003]] 或非 [[STR-002]] 即判未完成。读数身份匹配后，两读数只在 verdict 上要求一致；任一不成立即判阶段未完成、下一阶段不派发。**收口后包含性读数**：收尾提交落账之后，U4 MUST 先把 `verification.md` 的 `HARD_GATE_END_SHA` 行由实现阶段写入的收尾前值重写为被校验收尾提交本身并提交该记录行，再运行本特性声明的扇出包含性守卫读取 `HARD_GATE_BASE_SHA` / `HARD_GATE_END_SHA` 判定 `base..end`（SC-005 / C-204），并把读数落入阶段证据；END 行缺失、不可重写或守卫非绿即判未完成。U4 读数（命令、退出码、verdict、载荷指针）MUST 按既有 `stage-status` 行约定留痕（owner：`skills/external/sdd-loop-driver/references/efficiency-model.md` § 2.4；行落 `EVIDENCE_DIR`）。
- **FR-004**: 新增义务的定义 MUST 只出现在 owner 页（FR-002）；驱动参考（FR-003）只携带 U4 读数程序并以路径 + 章节锚指向 owner；implement 命令/技能等既有闭合消费面 MUST 以指针抵达（可新增一行指针，MUST NOT 复述条件表、理由集、阈值或退出码取值）。
- **FR-005**: 新增义务 MUST 有契约测试守卫：owner 页硬门段的关键子句、驱动 U4 增补读数、载荷固定定位名 [[STR-004]]、以及稳定边界（判定引擎脚本与哨兵声明文件字节不变；四条件与四转换在 owner 中保持原样；review 的 Acceptance Reality Check 行为不变）。测试先于实现（红先绿后）并经 `scripts/bash/run-tests.sh` 唯一入口运行；守卫的包含性判定 MUST 是一次性有界判定（`base..end`，两界均为记录于 `verification.md` 的具名 SHA），MUST NOT 以 `HEAD` 或任何未记录的上界为判定边界，MUST NOT 对 `end` 之后的提交作包含性断言。
- **FR-006**: 本特性 MUST NOT 修改：完成哨兵字面量 [[STR-001]] 与声明（owner：`shared/declarations/facts/driver-completion-sentinels.yaml`）、判定引擎的退出码 / verdict / 理由集（owner：§ Closure Verdict）、`Planned → Implemented` 四条件与 `Blocked` 转换（owner：§ Feature Status）、判定引擎脚本本体、阶段序列、watcher 判定、Acceptance Reality Check 与 seal 判定；MUST NOT 新增存储、注册表、台账或派发机制；唯一新增**运行时**产物是既有阶段证据目录内的载荷文件；FR-005 的契约测试模块（`tests/contract/test_closure_hard_gate.py`）与红腿记录（`notes/red-first-evidence.md`）是验证载体，位于运行时产物面之外，不在此限；本门的一次性有界包含性判定不约束 `end` 之后的任何变更——后续特性与仓库变更不受本门约束，守卫 MUST NOT 因它们变红。

### Key Entities *(include if requirement involves data)*

- **Closure 载荷（closure verdict payload）**：判定引擎对一棵确切树输出的完整 JSON 记录（verdict、reasons、final_path、completion_conditions、waived 等引擎字段）；由执行侧写入 [[STR-004]]，由 U4 读取；字段语义归引擎与 `shared/workflow/acceptance-hardening.md` § Closure Verdict。
- **U4 closure 读数**：驱动在收尾提交上复跑得到的（命令、退出码、verdict、载荷指针）四元记录；按 FR-003 点名的 `stage-status` 行约定留痕，不是第二台账。
- **硬门义务条目**：owner 页 § Feature Status 中的单一定义段；消费面以路径 + 章节锚为指针。

### Runtime Stack & Dependency Ownership

| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |
|----|------------|------|-------|-----|----------|------------------|----|----------|
| RS-001 | Closure 判定引擎与其 `--json-out` 载荷输出口 | signed-contract | 既有框架判定面（Feature 081 交付，本特性只消费、不改） | 既有契约测试 `tests/contract/test_closure_acceptance_check.py` 现存；判据为冻结失败名基线 + 名称级比较、失败名零新增（EP-007 fallback；本机既有失败名与成因在 `verification.md` 具名披露） | `.specify/scripts/python/closure-acceptance-check.py` | 新增契约测试 + 既有判定契约测试经 `scripts/bash/run-tests.sh` 运行、失败名零新增 | FR-001, FR-003, FR-006 | 引擎调用面（`--spec-dir` / `--json-out` / 退出码）与既有契约一致，无新增调用形态 |
| RS-002 | CPython `>=3.8` 标准库（契约测试与引擎运行） | signed-contract | CPython 上游（本仓只消费） | `pyproject.toml` 既有 `requires-python`；零新增依赖 | `pyproject.toml` | 新增契约测试经唯一入口通过 | FR-003, FR-005 | 无新增依赖 |
| RS-003 | `pytest` 运行器（唯一入口 `scripts/bash/run-tests.sh`） | signed-contract | pytest 上游（本仓只消费） | 既有声明；零新增依赖 | `scripts/bash/run-tests.sh` | 新增与既有判定面测试经该入口运行，失败名零新增 | FR-005, FR-006 | 入口不变 |
| RS-004 | POSIX `bash`（驱动 U4 读数与阶段派发环境） | signed-contract | bash 上游 / 运行环境（本仓只消费） | 不新增版本下限 | `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | 驱动以既有 runner 运行，U4 复跑命令与载荷指针留痕 | FR-003 | 既有脚本，无新依赖 |

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 记录式运行在场：任一 implement 收尾若发出完成信号或写入 `Implemented`，阶段证据中 MUST 存在对同一确切树的载荷 [[STR-004]] 且 `verdict` 为 [[STR-002]]；无记录（只有文字声称而阶段证据无载荷文件）与载荷 [[STR-003]] 两类负面夹具均不得产生翻转或完成信号。取自更早树的载荷不设独立夹具——其检测归 SC-002 的读数身份判据与两读数 `verdict` 一致性判据（§ Edge Cases「载荷陈旧」行）。 — **Path**: final
- **SC-002**: U4 拒绝面文本一致：驱动 U4 段 MUST 为全部拒绝分支各写具名判定——载荷读数无效（缺失、为空、不可解析，或读数身份缺失 / `CLOSURE_READING_COMMIT` 与被校验收尾提交的第一父提交不匹配）；载荷非 [[STR-002]]（含 [[STR-003]]）；复跑非 [[STR-002]]（含 [[STR-003]]）；两读数 `verdict` 不一致；`waived` 无法复现；收口后包含性读数缺失或非绿（`HARD_GATE_END_SHA` 行缺失 / 不可重写 / 守卫红）——且放行条件（两读数均为 [[STR-002]] 且收口后包含性读数绿）与 U4 读数留痕义务同时在场；判据由契约测试对段落文本作确定性断言（C-107/C-108/C-112），不依赖行为夹具。 — **Path**: final
- **SC-003**: 既有判定零变更：判定引擎脚本与哨兵声明文件相对基线逐字节一致；四条件与四转换、退出码与理由集、Acceptance Reality Check 的既有契约测试以冻结失败名基线做名称级比较、失败名零新增（基线参照物：冻结的失败名基线文件，路径记录于 `verification.md`；不要求绝对全绿——既有失败名与成因在 `verification.md` 具名披露，EP-007 fallback）。 — **Path**: supporting
- **SC-004**: 单一所有者：硬门义务的定义在 owner 页出现一次；驱动参考只含 U4 读数程序与指针；implement 命令/技能消费面只含指针（契约测试断言指针可解析、无第二定义段）。 — **Path**: supporting
- **SC-005**: 稳定性包含性（树级）：被判定范围为 `base..end`——`base` = 本特性 clarify 收尾提交（`HARD_GATE_BASE_SHA`，记录于 `verification.md`），`end` = `HARD_GATE_END_SHA`（implement 收尾提交：两状态载体由 `Planned` 变为 `Implemented` 的那一次提交，同时带入载荷与读数身份行；该行由实现阶段先写入收尾前值供前哨读数，驱动 U4 在收尾提交落账后 MUST 重写为收尾提交本身，判定读数取重写后的值）；tracked 变更集 MUST 恰为 plan 声明的扇出类别：被编辑源、其派生镜像与生成副本、本特性 spec 目录、本特性新增的契约测试文件、两状态载体，以及阶段记账类；逐类成员与派生等式由 plan 的合同声明（C-204/C-205）并由一条漂移守卫测试钉住——镜像/副本类 MUST 等于映射引擎对被编辑源的机械推导集合，记账类 MUST 等于 `shared/declarations/facts/runtime-store-layout.yaml` 声明的 store 根集加 `.specify/state/`（派生成员不在本规格逐字枚举）。集合之外（含判定引擎脚本与哨兵声明文件）逐字节一致；集合之内 MUST 逐类通过结构不变量：镜像与源逐字节一致；四个 per-tool 副本与 `regen-command-copies.py` 对 `templates/commands/implement.md` 的生成输出逐字节相等（「生成且在场」不构成内容相等）；owner 段四条件与四转换原样存在；消费面新增内容仅为指针；驱动参考 `skills/external/sdd-loop-driver/references/stage-prompts.md` 在范围内的变更保留 `四条件同时成立` 字面量、不出现 `三条件同时成立`，且新增内容仅为 U4 段与 owner 指针行；新增测试类恰为 `tests/contract/test_closure_hard_gate.py` 一个模块，其测试函数名集合逐名等于两份契约「可追溯性」表声明的守卫测试名集合，且不修改任何既有测试或夹具；状态载体只改动本门治理的 Feature 115 状态面：`.specify/features.md` 的变更只涉及 115 一行且行内仅 Status 与 Last Updated 两格变化；`.specify/features/115-closure-hard-gate.md` 的 `**Status**` 取值 MUST 落在 `.specify/templates/feature-details-template.md` § Canonical Status State Machine 的封闭状态域，其 `### Canonical Status State Machine` 投影块逐字节不变、既有 H2 小节 MUST NOT 被删除；implement 切片内该详情文件的变更只允许 `**Status**` / `**Last Updated**` 行值、`## Latest Review` 的追加与 `## Status Tracking` 记项的更新；本特性 spec 目录的变更只落在其声明制品上（`requirements.md`、`plan.md`、`research.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`、`tasks.md`、`verification.md`、`coverage-baseline.txt` 与 `checklists/`、`contracts/`、`notes/`、`test-evidence/` 四个目录前缀；零删除、零重命名、零声明外路径），且 implement 切片（`HARD_GATE_IMPLEMENT_ENTRY_SHA`..`HARD_GATE_END_SHA`；前者由 implement 起点的测量行——`git rev-parse HEAD`——记录于 `notes/pre-change-measurements.md`，缺失即守卫响亮失败）内只允许 `verification.md`、`coverage-baseline.txt`、`notes/`、`test-evidence/` 与 `tasks.md` 的变更，其中 `tasks.md` 的变更只允许任务行标记变化（`- [ ]` → `- [X]` / `- [>]` / `- [~]`）与 `[~]` 行尾的 `<!-- deferred: <reason> -->` 注释追加——逐变更行剥离标记与该注释后 MUST 与基线行逐字节相同，且 MUST NOT 新增或删除任务行、不得改写任务描述、条款引用、阶段结构、DoD / Completion Gate 条目或 `## ` 标题；阶段记账类的每条新增记录可解析为其声明形状（单条目、非空，JSON store 记录经 `json.load` 可解析，Markdown/YAML store 记录以既有记录同形首部起文，且不命中该 store 声明的 `non_content` 名单）。本包含性主张是**一次性、有界**的：**`end` 绑定义务**——`verification.md` 记录的 `HARD_GATE_END_SHA` MUST 是那一次收尾提交本身，其第一父提交（`end^`）MUST 逐字等于 `EVIDENCE_DIR/stage-evidence-index.md` 记录的 `CLOSURE_READING_COMMIT`（被测量的候选树），且该收尾提交 MUST 携带载荷、阶段证据索引与两状态载体；`end^` 与读数身份行不相等、或收尾提交缺上述任一文件，即判未完成并点名两值（该合取的条款 authority 为 C-204，守卫 MUST 断言之，MUST NOT 因前哨读数已绿而跳过）。被判定范围恰为 `base..end` 这一闭区间（`end` = 本 close-out 的收口提交，其捕获点在收口之后）；`end` 之后的任何提交（END 重记录提交、U4 读数转录、Wrap-up 记账，以及此后任何特性或仓库变更）MUST NOT 被本门判定，本规格对其不作任何包含性主张——**后续变更不受本门约束**；守卫模块自身（`tests/contract/test_closure_hard_gate.py`）与其实现期转录落在 `base..end` 之内，由范围定义包含。 — **Path**: supporting
- **SC-006**: 守卫在场与红先记录：新增契约测试模块 `tests/contract/test_closure_hard_gate.py` 在场并携带 FR-005 声明的守卫组，经唯一入口 `scripts/bash/run-tests.sh` 运行全绿；红腿记录（命令、真实输出、退出码、逐测红因）先于任何源编辑留存于阶段证据。 — **Path**: supporting

### Measurement Sources & Collection Methods

- **SC-001 Source**: accept 与 block 两类夹具各取一次引擎读数（quickstart S-1/S-2，记录命令与退出码）；无记录类不产生引擎读数，由 owner 条款守卫（C-104「只有文字声称而阶段证据无载荷文件的收尾不构成读数」的契约测试）钉住；退出码 2 的输入缺陷读数及其读数身份判据作为 C-105 证据一并记录，不属 SC-001 夹具类。
- **SC-002 Source**: 驱动 U4 段文本与契约测试断言的逐分支对应（`test_u4_additive_readings_present`、`test_u4_failure_modes_named`、`test_waiver_reproduction_clause`）；分支清单与 C-105/C-107/C-108/C-112 一一对应，不断言运行时行为。
- **SC-003 Source**: `tests/contract/test_closure_acceptance_check.py`、`tests/contract/test_gate_wiring_081.py`、`tests/contract/test_acceptance_review_composition.py`、`tests/contract/test_sealed_status_domain.py`、`tests/contract/test_acceptance_schema_ownership.py` 与 `tests/unit/test_loop_state_engine.py`（六模块集）经唯一入口运行；失败名按 `--names-out` 与冻结基线做名称级比较；字节比较用 `git diff <base>..<end> -- <path>` 为空判定，其中 `base` 与 SC-005 同一 `HARD_GATE_BASE_SHA`、`end` 同一 `HARD_GATE_END_SHA`（两行均记录于 `verification.md`，任一行缺失即响亮失败），`<path>` 为判定引擎脚本与哨兵声明文件。
- **SC-004 Source**: 重复扫描（owner 段关键子句的规范化匹配计数）与契约测试断言。
- **SC-005 Source**: `git diff --name-only <base>..<end>` 与漂移守卫测试的输出；`base` = 本特性 clarify 收尾提交（`HARD_GATE_BASE_SHA`）、`end` = implement 收尾提交（`HARD_GATE_END_SHA`），两行均记录于 `verification.md`，任一行缺失即响亮失败，MUST NOT 退化为 `base..HEAD` 判定。
- **SC-006 Source**: 守卫模块全绿 transcript 与红腿记录（`notes/red-first-evidence.md`）；逐测红因、命令与退出码在同一记录中。

## Shared Strings

| String ID | Value (verbatim) | Consumed by |
|-----------|------------------|-------------|
| `STR-001` | `IMPLEMENT-DONE` | FR-001, FR-006, 契约测试 |
| `STR-002` | `accept` | FR-001, FR-003, 契约测试 |
| `STR-003` | `block` | FR-001, FR-003, 契约测试 |
| `STR-004` | `closure-verdict.json` | FR-001, FR-003, 契约测试 |

## Clarifications

### Session 2026-11-30（requirements 自裁决，无提问）

- 本阶段未向用户提问：特性输入已指名来源（REC-114-01）、目标面与稳定边界；关键取值按 § Assumptions & Decisions 裁决（载荷落点、两读数分离、豁免复现、确切树定义）。`/speckit.clarify` 可在此追加。

### Session 2026-11-30（clarify；自裁决，无提问）

- Q: Feature 绑定——绑定既有特性还是新建？ → A: 新建 standalone Feature 115「Closure Hard Gate（闭合硬门）」。候选复核（按 `.specify/shared/workflow/feature-integration.md` § Feature Binding Rules）：114 Driver Stability Hardening（Ready for Review；只覆盖驱动稳定性面，且明示 `shared/workflow/acceptance-hardening.md` 为只引用不改写的 owner——本特性恰要在该页定义义务；无既有兄弟 spec 的承接先例）；081 Stricter Acceptance & Artifact Review（Completed legacy——新工作不得落入 Completed）；007 Implement Command（Completed legacy）。无候选覆盖「owner 页 + 驱动 U4 + implement 指针」的跨面写集；注册形态同 109/113 的 standalone 先例，索引行落 Draft，`Draft → Planned` 留待 `/speckit.plan`。
- Q: FR-001 的载荷记录义务是否延伸到非驱动手工 implement 路径？ → A: 否——记录式硬门作用于驱动派发的 implement 收尾（「完成信号」[[STR-001]] 是驱动哨兵，A-07）；手工路径维持命令侧既有「先运行判定、后写状态」义务不变（Edge Cases「非驱动路径」行）；U4 读数仅驱动路径。SC-001 的「发出完成信号**或**写入 `Implemented`」覆盖驱动收尾中单个闭合事件缺失/不完整的缺陷形态（翻转未发哨兵、发哨兵未翻转），不构成第二路径义务。

### Session 2026-12-07（repair6；**用户裁定：简化范围**，无提问）

- 触发：`test-evidence/analyze4-report.md` 的唯一 HIGH **N-01**——repair5 为替换 I-17 的过小范围而引入的尾段断言 `end..HEAD`（守卫运行时）作为包含性声明是**空洞的**：其上界 `HEAD` 不是具名基线参照物（`closed-set-claims.md` 要件 1），两次独立执行给出不同裁决（判据 1）；且它被钉在永久契约测试中（`test_declared_fanout_containment`），使守卫模块在**第一个无关提交**之后永久变红（实测：一个真实后续特性的变更集 95 条路径中 **53** 条落在 115 的类别谓词之外）。
- **用户裁定（2026-12-07）**：不再做「全过程尾部仍受包含」类断言——把包含性声明**缩减为本 spec 自身终态判据可判定的有界集合**。据此：(1) **完整移除**该无界尾段断言（SC-005 / C-204 / C-107(6) / E-4 / E-7 / I-11 / T005 / T022 / U4 节 / quickstart S-6 全部同步）；(2) 判定范围定为 `base..end`（`end` = 本 close-out 的收口提交，捕获点在收口之后由驱动 U4 重写该行），一次性、有界；(3) in-set 类别与逐类结构不变量**原样保留**（repair5 刚使其为真）；(4) 放弃「此后所有提交仍受包含」类主张，改以一次性有界判定 + 「**后续变更不受本门约束**」的显式声明（SC-005 / FR-001 / FR-005 / FR-006）；(5) 守卫自身的写入（新增测试模块与其实现期转录）落在 `base..end` 之内，由范围定义包含，无需尾段。
- 本轮**不**新增机制：N-02（无断言把已提交的 `end` 绑定到翻转提交）与其余 MEDIUM / LOW 漂移行**不在本次裁定范围内**，留待后续修复轮；本轮只做范围简化与尾段移除，不引入新判据、不新增条款、不改任务拓扑。

## Out of Scope

- review 的 Acceptance Reality Check、seal 判定与 `Implemented → Ready for Review` 条件——不改、不复述。
- REC-114-02（red-run 证据）、REC-114-03（评审区间双侧在场）、REC-114-04（收尾写集时序/冻结）——各自独立。
- 改写判定引擎、其退出码 / verdict / 理由集，或新增第五个 `Planned → Implemented` 条件。
- 新增存储、注册表、台账、派发机制或第二计数器。
- 修复 Feature 114 的具体实例缺陷——实例面已由修复提交 `a89d64114` 关闭；本特性只落框架门。