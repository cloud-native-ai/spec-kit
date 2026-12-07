# Contract: hard-gate-obligations（闭合硬门义务）

**Feature**: 115 | **Spec**: `../requirements.md` | **Plan**: `../plan.md`
**性质**: 读数与证据义务契约。增加读数与证据义务，不改变任何判定语义；条款只引用既有 owner，不复述其表、域或阈值。

## 义务 owner（FR-002）

**C-101** `shared/workflow/acceptance-hardening.md` § Feature Status MUST 携带该硬门的唯一定义小节 `### The record-based hard gate at implement close-out`，位置在四 `Blocked` 转换表之后、`### Never regress` 之前；小节 MUST 含四要素：(a) 翻转与完成信号之前，对**将被闭合的确切树**运行既有 closure 判定；(b) 完整载荷经引擎声明的 `--json-out` 写入阶段证据目录的固定文件 `closure-verdict.json`；(c) `block` 裁决禁止两载体写入 `Implemented`、禁止发出完成信号；(d) 退出码 2 是输入缺陷——修复后重跑，永不读作 `accept`。小节 MUST 明示该硬门是对既有确定性判定的读数与证据义务，不是第五条件、第二判据、新状态值或第二计数器。 (FR-002)

**C-102** 该小节 MUST NOT 增删或改写 `Planned → Implemented` 四条件与四条 `Blocked` 转换的既有文本；verdict 所有权、理由集与退出码（owner：§ Closure Verdict）MUST NOT 变化；MUST NOT 新增状态值、转换、第五条件或第二计数器。 (FR-002)

## 执行侧读数（FR-001）

**C-103** 驱动派发的 implement 阶段 MUST 在写入任一状态载体 `Implemented` 之前、发出完成信号 `IMPLEMENT-DONE` 之前，对确切树运行 `scripts/python/closure-acceptance-check.py`，并以 `--json-out` 把完整载荷写入 `EVIDENCE_DIR/closure-verdict.json`；阶段回传 MUST 点名载荷路径与 `verdict`。 (FR-001)

**C-104** 载荷 `verdict` 为 `block` 时，阶段 MUST NOT 在任一载体写入 `Implemented`、MUST NOT 发出 `IMPLEMENT-DONE`，MUST 以行首 `ANOMALY:` 异常行回传载荷指针与引擎发出的 reasons。只含文字声称「checker accept」而阶段证据无载荷文件的收尾不构成读数，MUST NOT 据此闭合。 (FR-001)

**C-105** 退出码 2（输入缺失或不可解析，owner：§ Closure Verdict § The three exit codes）MUST 按输入缺陷处理：修复输入、在同一棵树上重跑；MUST NOT 记录、转述或读作 `accept`；该分支不写载荷文件，MUST NOT 被当作 `block` 裁决。目标固定文件若已存在旧载荷，该旧载荷 MUST NOT 被读作本次收尾的读数——修复后在同一棵树上重跑并以闭合用读数覆盖，方可闭合。陈旧载荷的机械判据是读数身份：本次闭合用读数 MUST 与载荷同批在阶段证据索引（`test-evidence/stage-evidence-index.md`）写入 `CLOSURE_READING_COMMIT=<40-hex>`（读数时刻的 `git rev-parse HEAD`——被测候选收尾树的提交，即收尾提交的第一父提交）、`CLOSURE_READING_TREE_STATE=candidate-close-out-tree` 与 `CLOSURE_READING_AT=<ISO-8601 UTC>`；读数 MUST 在工作树干净（`git status --porcelain` 为空）时进行，使被测树逐字节等于该提交之树；读数与翻转之间 MUST NOT 落入任何提交——载荷、身份行与两载体的翻转 MUST 同批落入 implement 的单一收尾提交；未写出载荷的尝试 MUST NOT 写身份行；身份行缺席、或 `CLOSURE_READING_COMMIT` 不等于被校验收尾提交的第一父提交的载荷即非本次读数。 (FR-001)

**C-106** 确切树（执行侧）= 读数时刻的候选收尾树：全部 implement 产物定稿（任务行、`SC-NNN_status` 行、smoke 记录、阶段证据）、工作树干净、两状态载体尚未写入 `Implemented`，其提交号即 `CLOSURE_READING_COMMIT`；确切树（U4 侧）= implement 收尾提交之树 = 该候选树加上收尾提交自身带入的声明写入（载荷、身份行、两载体翻转）。更早的读数不构成对该树的测量。**被校验的收尾提交** = 两状态载体由 `Planned` 变为 `Implemented` 的那一次提交（`git log --format=%H -- <特性索引> <特性详情>` 中第一父提交仍为 `Planned` 的最新提交）。固定载荷文件承载**最后一次（闭合用）读数**；更早的 `block` 结论留在执行侧回传与阶段证据索引（路径与形态：requirements A-03）中，MUST NOT 静默丢弃。 (FR-001)

## 驱动独立校验（FR-003）

**C-107** `skills/external/sdd-loop-driver/references/stage-prompts.md` § Independent Verification MUST 增加 `**阶段增补读数（115）**` 段，携带 implement 的 U4 读数程序：(1) 读取 `$EVIDENCE_DIR/closure-verdict.json` 与其读数身份行（阶段证据索引中的 `CLOSURE_READING_COMMIT` / `CLOSURE_READING_TREE_STATE` / `CLOSURE_READING_AT`；载荷缺失、为空或不可解析，或身份行缺失、不可解析、`CLOSURE_READING_COMMIT` 不等于被校验收尾提交的第一父提交（`git rev-parse <收尾提交>^`），即判未完成并具名）；(2) 载荷 `verdict` 非 `accept` 即判未完成，具名 reasons 与载荷指针；(3) 在 implement 收尾提交的确切树（该提交之树，两载体已为 `Implemented`）上独立复跑同一判定引擎，载荷 `waived` 非空时以相同豁免集复现（C-112）；复跑 `verdict` 非 `accept` 即判未完成；复跑 MUST NOT 以 `--json-out` 指向固定文件 `closure-verdict.json`——其读数捕获通道为独立路径（如 `$EVIDENCE_DIR/u4-rerun.json`）或标准输出，MUST NOT 覆盖执行侧载荷；(4) 读数身份匹配是可比性前置条件；身份匹配后，两读数只在 `verdict` 上要求一致——`claimed_status` 的执行侧 `Planned` 与 U4 侧 `Implemented` 是预期差异；(5) U4 读数（命令、退出码、`verdict`、载荷指针）按既有 `stage-status` 行约定留痕（owner：`skills/external/sdd-loop-driver/references/efficiency-model.md` § 2.4；行落 `EVIDENCE_DIR`）；(6) **收口后包含性读数（一次性有界）**：收尾提交落账之后，U4 MUST 先把 `verification.md` 的 `HARD_GATE_END_SHA` 行由实现阶段写入的收尾前值重写为被校验收尾提交本身并提交该记录行，再运行本特性声明的扇出包含性守卫（`tests/contract/test_closure_hard_gate.py`），由守卫读取 `HARD_GATE_BASE_SHA` / `HARD_GATE_END_SHA` 判定 `base..end`（C-204），并把读数（判定条目数、派生集合规模、逐类结构不变量）落入 `EVIDENCE_DIR`；END 行缺失、不可重写或守卫非绿即判未完成。该读数的判定范围恰为 `base..end`——`end` 之后的任何提交（含本次 END 重记录提交、U4 读数转录、Wrap-up 记账与此后任何特性或仓库变更）不在本门判定范围内，后续变更不受本门约束。该段 MUST 以路径 + 章节锚指向 C-101 的小节。 (FR-003)

**C-108** U4 任一读数缺失、为空、不可解析、读数身份缺失或与被校验收尾提交的第一父提交不匹配、非 `accept`，或两读数 `verdict` 不一致，或收口后包含性读数缺失 / 非绿时，阶段 MUST 判未完成并点名缺失项或读数与载荷指针；下一阶段 MUST NOT 派发。 (FR-003)

## 指针纪律（FR-004）

**C-109** 硬门义务的定义 MUST 只出现在 C-101 的小节；驱动参考（C-107）只携带 U4 读数程序与 owner 指针；`templates/commands/implement.md` 与 `skills/internal/implement-feature/SKILL.md` 各 MUST 新增恰一行指针，以路径 + 章节锚抵达 owner，MUST NOT 复述条件表、理由集、阈值或退出码取值。 (FR-004)

**C-110** 固定文件名 `closure-verdict.json` 在框架源扫描域（`shared/`、`skills/`、`templates/`）MUST 只出现在其声明的两个落点——C-101 的 owner 小节与 C-107 的驱动 U4 段；消费面指针行 MUST NOT 携带该文件名。 (FR-004)

## 稳定边界与豁免复现（FR-006 / A-04）

**C-111** 本特性 MUST NOT 修改：判定引擎 `scripts/python/closure-acceptance-check.py` 与其退出码 / verdict / 理由集；哨兵声明 `shared/declarations/facts/driver-completion-sentinels.yaml` 与完成哨兵字面量；四条件与四转换；阶段序列；watcher 判定 / 退出码；Acceptance Reality Check；seal 判定；MUST NOT 新增存储、注册表、台账或派发机制。 (FR-006)

**C-112** 记录载荷的 `waived` 非空时，U4 复跑 MUST 采用与载荷记录的相同豁免集（逐条 `--waive CODE:TARGET`）；`waived` 为空时复跑即无豁免调用；无法复现时两读数不可比，阶段判未完成并点名。 (FR-001, FR-003)

## 可追溯性

| 条款 | FR | 守卫测试（`tests/contract/test_closure_hard_gate.py`，实现期） |
|------|----|----------------------------------------------------------------|
| C-101, C-102 | FR-002 | `test_owner_subsection_present_with_four_elements`, `test_owner_four_conditions_and_transitions_untouched`, `test_owner_states_not_a_fifth_condition` |
| C-103, C-104, C-105, C-106 | FR-001 | `test_execution_side_obligations_present`, `test_block_forbids_flip_and_signal_clause` |
| C-107, C-108, C-112 | FR-003 | `test_u4_additive_readings_present`, `test_u4_failure_modes_named`, `test_waiver_reproduction_clause` |
| C-109, C-110 | FR-004 | `test_pointer_lines_reach_owner_anchor`, `test_fixed_name_site_census`, `test_payload_fixed_name_at_declared_sites` |
| C-111 | FR-006 | `test_engine_and_sentinel_byte_identity`, `test_zero_change_boundary_names` |