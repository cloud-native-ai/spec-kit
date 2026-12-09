# Contract: 协议优先与具名回退（channel-selection）

**Feature**: 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**FR 覆盖**: FR-013, FR-014, FR-018, FR-019
**载体**: `skills/internal/run-agent/SKILL.md`（派发面选择与记录）；`skills/internal/create-team/scripts/dispatch.sh` 与 `skills/external/sdd-loop-driver/scripts/stage-runner.sh`（附加字段写入）

本契约规定「支持则协议优先、不支持则回退 stdio」的判定链落地形态，以及回退作为**具名降级**的记录义务。判定规则本身的语义归 `channel-owner.contract.md` C-005 / C-006。

## 条款

- **C-035** (协议优先): 子代理能力读数为 `supported` 且派发声明为 `auto` 时 MUST 选中协议通道；MUST NOT 因成本、习惯或提示词措辞改走 stdio。 (FR-013)

- **C-036** (回退是具名降级): 每一次回退 MUST 留下可判定记录——通道身份、具名回退理由与能力读数指针。回退 MUST NOT 表现为失败，MUST NOT 静默发生。 (FR-014)

- **C-037** (零静默回退): MUST NOT 存在「通道为 `stdio` 且 `channel_reason` 缺失或为空」的派发记录。判据：该形态的记录计数为 0。 (FR-014)

- **C-038** (夹具矩阵穷尽): 通道选择 MUST 在「能力读数（`supported` / `unsupported` / `undetermined`）× 派发声明（`auto` / `stdio-only`）」的完整六格夹具矩阵上逐格可判定；每格选中的通道与记录的理由字段 MUST 一致且非空。 (FR-013, FR-014)

- **C-039** (选择与实际不符的披露): 探测读数为 `supported` 但派发时协议面不可用时，MUST 具名披露该不一致（按既有显式异常行形态），MUST NOT 静默改判为完成或失败，也 MUST NOT 把通道身份静默改写为 `stdio`。 (FR-014, FR-015)

- **C-040** (中途失效): 协议通道在运行中途失效（连接断开）时 MUST NOT 把断连推断为取消；MUST 按既有结算契约从既有证据判定（结算值域与每值正证据归 `shared/definitions/superagent-definitions.md` § Termination）。 (FR-015, FR-016)

- **C-041** (通道不改完成判定): 任一条通道上的一次执行，完成判定依据（完成哨兵字面量 + 「最后非空行」判定 + 退出记录）、结算值域与每值正证据要求 MUST 与变更前同一套；协议通道 MUST NOT 构成第二套判定。 (FR-015, FR-016)

- **C-042** (派发注入同样在场): 通道选择与回退 MUST NOT 削弱并发义务、报告义务、快速失败注入与重锚定锚点；既有派发注入在两条通道下 MUST 同样物理在场。 (FR-018)

- **C-043** (反嵌套与许可链不变): 协议通道 MUST NOT 改变反嵌套与许可链纪律：派发载荷 MUST NOT 引用驱动/循环技能、MUST NOT 指示加载技能、MUST NOT 含循环逻辑；协议通道 MUST NOT 成为绕过派发前自检的路径。 (FR-019)

- **C-044** (通道身份不建第二面): 通道身份与回退记录 MUST 落在既有载体记录的附加字段上（`data-model.md` E-3）；MUST NOT 新建第二状态面、第二 registry、第二存储根或通道专用日志根。 (FR-004, FR-014, FR-021)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-035 | FR-013 | `test_channel_selection.py::test_supported_selects_protocol` |
| C-036 | FR-014 | `::test_fallback_record_complete` |
| C-037 | FR-014 | `::test_no_silent_fallback` |
| C-038 | FR-013, FR-014 | `::test_selection_matrix_exhaustive` |
| C-039 | FR-014, FR-015 | `::test_divergence_is_disclosed` |
| C-040 | FR-015, FR-016 | `test_carrier_and_settlement.py::test_disconnect_is_not_cancellation` |
| C-041 | FR-015, FR-016 | `::test_completion_path_identical_on_both_channels` |
| C-042 | FR-018 | `test_channel_selection.py::test_injections_present_on_both_channels` |
| C-043 | FR-019 | `::test_anti_nesting_unchanged` |
| C-044 | FR-004, FR-014, FR-021 | `test_communication_channel.py::test_additive_fields_only` |

## 守卫义务

- C-038 的夹具矩阵是六格（3 读数 × 2 声明）；每格断言选中通道与 `channel_reason` 的对应关系与 `channel-owner.contract.md` C-006 表一致。逆样本：把 `auto` + `undetermined` 格的期望通道改成 `protocol` → 红。
- C-037 的计数单位是「派发记录中 `channel = stdio` 且 `channel_reason` 缺失或空」的条数；夹具必须包含一条故意缺失理由的记录，断言检查会红（证明检查不盲）。
- C-041 的判据是同一夹具在两条通道下各跑一次结算，得到的结算值与所需正证据类型逐值一致；本特性因未实现协议承载，协议通道格以**夹具载体**提供，不引入真实协议实现。
- C-042 / C-043 的判据是派发载荷的既有注入字面量在场断言，与通道取值无关（两条通道下同一断言）。
