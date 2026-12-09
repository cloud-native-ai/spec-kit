# Contract: 载体证据与结算语义（carrier-and-settlement）

**Feature**: 122-super-sub-channel → Feature 122 Super↔Sub Communication Channel（协议优先 + stdio 回退）
**FR 覆盖**: FR-004, FR-005, FR-006, FR-016, FR-017, FR-020, FR-027
**载体**: `shared/definitions/superagent-definitions.md` § Carrier Evidence / § Termination（**本特性零改动**）；`scripts/python/role-edge-check.py`（**本特性零改动**）

本契约规定通道维度**不触碰**既有载体证据与结算语义的可判定边界，并规定实现阶段证明「零改动」所需的读数。

## 条款

- **C-045** (无新载体): 本特性 MUST NOT 引入新的回传载体。通道维度只对既有载体形态分类；协议通道在本特性中**没有实现**，因此不存在需要登记的新载体。 (FR-005, FR-020)

- **C-046** (载体表零改动): `shared/definitions/superagent-definitions.md` 的 § Carrier Evidence 封闭表 MUST 零改动——该表的行集、列集与全部单元格均不变（行 ID 与列名按路径到该节读，本契约不复述）。 (FR-005, FR-006)

- **C-047** (结算契约零改动): 同一 owner 页的 § Termination MUST 零改动——该节的全部内容（结算值域、每值正证据、结算时刻规则、反应、版本与 legacy 规则、违例种类）均不变；本契约按路径引用该节，不复述其成员名与计数。 (FR-005, FR-016)

- **C-048** (判定引擎零改动): `scripts/python/role-edge-check.py` MUST 零改动——动作集、退出码与违例种类集合零新增；`tests/contract/test_role_edge_engine.py` MUST 零改动。 (FR-016)

- **C-049** (附加字段被引擎忽略): 通道附加字段写入既有 attempt 记录后，判定引擎 MUST 仍能读取该记录并给出与变更前一致的结算读数。判据：同一 attempt 记录在加入附加字段前后，引擎 `--action settle` 的结算值与所需正证据类型逐值一致。 (FR-004, FR-016, FR-020)

- **C-050** (不建第二份副本): 全仓 MUST NOT 出现第二份载体表或第二份结算副本；通道节与本特性的一切制品 MUST 按路径引用 owner 页的既有节。 (FR-005, FR-006)

- **C-051** (上行回传要素与消息类同义): 上行回传要素与消息类封闭集在两条通道下 MUST 语义相同；协议通道 MUST NOT 使未分类进度上行，MUST NOT 绕过显式异常行。缺任一要素即回传不完整，父方 MUST NOT 消费结论、MUST NOT 补填。**本线的落地判据是定义源唯一性**：变更集内上行回传要素与消息类封闭集的第二份定义性正文文件计数 = 0（与 `requirements.md` SC-005 的度量一致；两个 owner 集合的成员名与计数由 `shared/definitions/superagent-definitions.md` 拥有，本契约不复述）。**条件义务**：协议侧的验证（含「未分类进度不得上行」「显式异常行不得被绕过」的行为性判据）只在承载协议通道的特性中触发；本线协议通道不实现，MUST NOT 以夹具替身验证。 (FR-017)

- **C-052** (结算读数逐值一致): 同一夹具在 **stdio 通道**执行一次结算，结算值与所需正证据类型 MUST 与变更前逐值一致。**跨通道逐值比对属承载协议通道的后续特性的义务**——本线协议通道不实现，MUST NOT 以夹具替身冒充真实协议通道来满足它。 (FR-016, FR-017)

- **C-053** (既有记录与 legacy 不改写): 变更前产生的既有记录与 legacy 记录 MUST NOT 被改写，仍可读，且按既有 legacy 规则处理；没有通道字段的 legacy 记录 MUST NOT 被据此推断通道。 (FR-027)

- **C-054** (既有 runner 继续可判): 既有 runner（`skills/external/sdd-loop-driver/scripts/stage-runner.sh`、`skills/external/sdd-loop-driver/scripts/run-stage.sh`、`skills/internal/create-team/scripts/dispatch.sh`）与既有线 MUST 在通道维度引入后继续可读可判，完成判定读数与变更前一致。 (FR-027)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-045 | FR-005, FR-020 | `test_carrier_and_settlement.py::test_no_new_carrier_and_engine_untouched` |
| C-046 | FR-005, FR-006 | `::test_carrier_evidence_table_unchanged` |
| C-047 | FR-005, FR-016 | `::test_termination_section_unchanged` |
| C-048 | FR-016 | `::test_engine_action_set_unchanged` |
| C-049 | FR-004, FR-016, FR-020 | `::test_additive_fields_ignored_by_engine` |
| C-050 | FR-005, FR-006 | `::test_no_second_carrier_or_settlement_copy` |
| C-051 | FR-017 | `::test_uplink_and_message_classes_identical` |
| C-052 | FR-016, FR-017 | `::test_settlement_readings_identical_on_both_channels` |
| C-053 | FR-027 | `::test_legacy_records_untouched` |
| C-054 | FR-027 | `::test_existing_runners_still_judge` |

## 守卫义务

- C-046 / C-047 / C-048 的零改动以**实现入口的基线读数**比对：实现阶段开始时把三个对象的字节读数落 `test-evidence/`，实现后逐项 diff 为空。基线 MUST 在实现前采集，MUST NOT 用实现后的读数自证。
- C-049 的判据是同一 attempt 记录加/不加附加字段两次跑引擎的结算读数逐值一致；逆样本：把附加字段写进引擎要求的三个必备字段之一 → 红。
- C-050 的计数单位是「载体表行与结算值表的定义性正文」的全仓计数；除 owner 页外计数为 0。
- C-053 的判据是变更集内标记为 modify 的既有记录文件与 legacy 记录文件在 `BASELINE..HEAD` 区间的 `git diff` 为空；比较区间按 `requirements.md` § Success Criteria 的度量口径（`BASELINE` 是本规格首次落盘提交的第一父提交），MUST NOT 用裸 `git diff`（工作树 vs 暂存区 vs 某提交）。「标记为 modify 的既有记录文件」的认定来源按同一度量口径——`plan.md` § Expected Artifact Set 的 `Action` 列中 `Action = modify` 且类别为既有记录（attempt / sidecar / status 记录）的成员行，该交集 MUST 为空。
- C-054 的判据是既有 runner 的一次完成判定读数在变更前后一致（读数由既有 watcher 与引擎产生，本特性不修改其判定）。
