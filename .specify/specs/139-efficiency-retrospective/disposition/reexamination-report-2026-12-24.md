# Re-examination Report — Efficiency Retrospective（2026-12-24）

**Feature**: 139-efficiency-retrospective
**Segment**: C（处置交付物 — 流程再审视报告）
**Date**: 2026-12-24
**status**: triggered
**feasibility**: viable-with-conditions
**conditions**: （1）采纳 5 条可维修失效的维修需求（`disposition/repair-requirements/`，F_rep=5）；（2）采纳 `093-concurrency-by-default#M-03` 的有界结构重设计路径；（3）采纳 24 条 `not_evaluated` 证据缺口的补齐路线，并在补齐前持续披露 gap_count=24。
**Input (B only)**: `verdict/verdict-summary.md` + `verdict/routing.json`（B 段携带的 A 段机制记录指针、汇总读数与证据缺口摘要；本报告不绕过 B 直接消费 A 段原始记录）

## (a) 实测成本分布与证据

本节只消费 B 段记录：判定/失配/可维修性分布见 `verdict/verdict-summary.md` § 1–§ 3，分流输入与分支见 `verdict/routing.json`，成本与运行读数见 `verdict/verdict-summary.md` § 5（缺口摘要）与 § 8（携带的 A 段运行证据指针与读数）。

| 成本域（SDD 阶段/门禁/派发/上下文/测试） | 实测读数（carried by B） | B 证据指针 | 记录判定 |
|-------------------------------------------|---------------------------|------------|----------|
| 测试执行并行（D4） | parallel 19 failed / 7533 passed / 7 skipped in 206.12s；same-selection serial 687.41s；ratio 30% of serial wall clock | `verdict/verdict-summary.md` § 8 — `086-efficient-test-execution#M-01` | effective |
| 套件提速并行（D4） | parallel wall 73.42s vs serial wall 692.15s；ratio 0.1061 ≤ 0.50；collected 8582 both；union node-id set difference 0 | `verdict/verdict-summary.md` § 8 — `098-suite-speed-optimizations#M-01` | effective |
| 缓存与去固定等待（D4） | cache before 45s / after 16s（both 2 failed, 62 passed）；event waits 8.42s → 3.63s（16 passed both）；parallel/serial names差 0（160/160） | `verdict/verdict-summary.md` § 8 — `098-suite-speed-optimizations#M-02`, `M-03`, `M-04` | effective |
| 全量槽位墙钟与预算（D4/D2） | wall_seconds 553 ≤ 600；exit 1 with 14 pre-existing-debt failures and no new names；budget audit exit=0 slots=baseline:1 closure:1 reruns=0 exceptions=0 unknown=0 stages=6 complete=6 | `verdict/verdict-summary.md` § 8 — `067-loop-efficiency-hardening#M-03`, `075-sdd-loop-efficiency#M-02` | effective |
| 并发吞吐（D3） | requested 24 / team_effective 18；actual_concurrency_max > 1 for 3 stages；wave effective=2（requested=2 wave / requested=24 run-level, reason=write-domain-disjoint-worktree）；WP05 serial effective=1 reason=dependency-edge | `verdict/verdict-summary.md` § 8 — `085-sdd-temporary-goal-team#M-03`, `093-concurrency-by-default#M-01`, `136-sdd-loop-efficiency#M-03` | effective |
| 并发有效读数（D3） | per-dispatch requested=1, effective=not_evaluated, effective_reason=single-unit while U0 declared requested 24 / effective 5；real cause team max_parallel=1 not expressible | `verdict/verdict-summary.md` § 7 — `093-concurrency-by-default#M-03` | partially_effective（non_repairable） |
| 验证器派发（D2） | 12 verifier-dispatch rows in analyze.jsonl；requested_wall_clock_s=720；elapsed_s 34–107；events_since_last_verdict=0；fallback rate 0/12 | `verdict/verdict-summary.md` § 8 — `119-driver-gate-batch#M-02` | effective |
| 执行量化覆盖（D7） | 895 records：elapsed_ms carried 212 / not_evaluated 683；tokens carried 4 / not_evaluated 891；satisfaction not_evaluated 895；exit_code not_evaluated 895；1551 aggregated files；measures/projection readable with provenance | `verdict/verdict-summary.md` § 8 — `059-exec-quant-recording#M-02`, `068-exec-quant-feedback-channel#M-01`, `088-speckit-visualization#M-01` | effective |
| 执行量化一致性（D7） | 895 schema-v2 records；894 unique (unit_id, run_id) pairs；one duplicate pair present in two files | `verdict/verdict-summary.md` § 7 — `059-exec-quant-recording#M-01` | partially_effective（repairable） |
| 派发 agent 量化（D7） | 895 records：unit_type skill 388 / command 502 / custom-unit 5 / agent 0；config fields not_evaluated in all records；no collect-dispatch caller | `verdict/verdict-summary.md` § 7 — `061-subagent-cli-config#M-02`；§ 8 — `061-subagent-cli-config#M-02` | not_effective（repairable） |
| 进程内配置解析（D7） | qodercli resolve emitted --model DeepSeek-Flash rejected as Ambiguous model（exit 1）；driver bypassed with explicit unique-key workaround | `verdict/verdict-summary.md` § 7 — `061-subagent-cli-config#M-01` | partially_effective（repairable） |
| 按条存储与工作区隔离（D8/D3） | 1014 feedback entries across 1022 md files, index.json absent；983 session md files, index.json absent；write_isolation worktree, disjoint owned_paths, conflict=false | `verdict/verdict-summary.md` § 8 — `055-conflict-free-stores#M-01`, `M-02`, `064-subagent-concurrency#M-02`, `070-subagent-task-teams#M-01` | effective |
| 上下文与令牌证据（D1） | token-efficiency literal appears in 334 of 1014 feedback entries；context audit fixtures total=0 findings=0 and 9 seeded rule fixtures exact；D1 3 effective + 6 not_evaluated | `verdict/verdict-summary.md` § 8 — `035-token-efficiency#M-03`, `110-context-management#M-01`, `M-02`；§ 9 — D1 | mixed（not_evaluated disclosed） |
| 状态与恢复证据（D6） | loop-state check-spine + recovery 21 passed in 7.20s；062 loop interrupted and resumed from tasks breakpoint；snapshot returns UNKNOWN for multi-package stages | `verdict/verdict-summary.md` § 8 — `133-loop-state-recovery#M-01`, `058-sdd-loop-driver#M-01`；§ 7 — `065a-state-awareness#M-01` | mixed（1 repairable failure + 5 gaps） |
| 证据缺口（全部维度） | 24 not_evaluated / 74 records = 32.4%；gap_reason no-record=23, not-recomputable=1；17 in-scope specs carry gaps | `verdict/verdict-summary.md` § 5 — Evidence gap disclosure（`gap_count=24`） | disclosure（∉ F，不得读作全部生效） |
| 判定与失配总分布 | effective 44 / partially_effective 5 / not_effective 1 / not_evaluated 24；non-`none` mismatch 30 / paired pointers 30 / missing 0；repairable 5 / non_repairable 1 / not_applicable 68 | `verdict/verdict-summary.md` § 1–§ 3；`verdict/routing.json`（F=6, F_rep=5, F_non=1, disposition=repair-then-re-examine） | — |

补充读数（均经 B 段 § 8 携带）：D4 全维 12/12 成员为 effective、D8 3/3 成员为 effective（B § 9）；测量缺口的 24 条中 23 条为 `no-record`、1 条为 `not-recomputable`（B § 5）；已评估记录 50 条携带运行证据指针，24 条为 gap（B § 2 与 § 5）。

## (b) 合理性评估

以 B 段判决与分流记录（`verdict/verdict-summary.md` § 1–§ 9 与 `verdict/routing.json`）为唯一输入，逐项对照「成本投入」与「被记录证据支持的价值」：

1. **测试执行（D4）——成本与价值匹配，价值有实测支撑。** D4 的 12 个维度成员全部为 `effective`（B § 9），实测墙钟收益显著：并行/串行同选择比 0.30（206.12s vs 687.41s）与 0.1061（73.42s vs 692.15s），缓存 45s→16s，去固定等待 8.42s→3.63s，全量墙钟 553s ≤ 600s（B § 8）。未见证据支持 D4 存在结构性成本缺陷。
2. **工作区与合并冲突（D8）——成本与价值匹配。** 3/3 维度成员 `effective`（B § 9）：按条文件存储无共享索引（1014 feedback 条目 / 983 session 文件），worktree 写面隔离、owned_paths 互斥、conflict=false（B § 8）。按条存储的额外文件成本换取了可归并与低冲突。
3. **并发与吞吐（D3）——主体有效，存在 1 条结构性与 1 条可维修失效。** 16 个维度成员中 11 effective、2 partially_effective、3 not_evaluated（B § 9）：team requested 24 / effective 18、三阶段 actual_concurrency_max > 1、wave effective=2 且写面互斥（B § 8）。失配集中在：`064-subagent-concurrency#M-01`（line-registry 拒绝受制裁 worktree 路径，工作树线未被登记，repairable）与 `093-concurrency-by-default#M-03`（有效读数始终不结算，`effective=not_evaluated`/`single-unit` 掩盖 max_parallel=1，non_repairable / structural-redesign，B § 7）。前者是有界接线修复，后者需要跨封闭词汇、读数计算与消费者的结构重设计。
4. **测量与投影（D7）——基础设施已投入，覆盖与质量字段回报不足。** 17 个维度成员中 8 effective、2 partially_effective、1 not_effective、6 not_evaluated（B § 9）。exec-quant 已积累 895 条 schema-v2 记录、1551 个聚合文件，measure/efficiency projection 可读且有 provenance（B § 8）；但 elapsed_ms 仅 212/895、tokens 仅 4/895、agent 记录 0 条，config 字段全部 `not_evaluated`（B § 8），且 exactly-one 面被 1 个重复 (unit_id, run_id) 对打破（B § 7）。5 条可维修失效中有 3 条落在 D7（`059#M-01`、`061#M-01`、`061#M-02`），说明测量成本的「采集面」已付而「可用读数面」尚未完全兑现；属于有界修复而非推倒重来。
5. **令牌与上下文（D1）、循环与往返（D2）、中断与恢复（D6）、确认门控（D5）——已有落地与部分运行证据，但大量宣称效果缺实测对照。** D1 9 个成员中 3 effective / 6 not_evaluated；D2 15 个成员中 9 effective / 6 not_evaluated；D6 9 个成员中 3 effective / 1 partially_effective（`065a-state-awareness#M-01` 快照对多包阶段返回 UNKNOWN，repairable）/ 5 not_evaluated；D5 3 个成员中 1 effective / 2 not_evaluated（B § 9）。证据缺位不等于失效：按 B § 5 的 `not_evaluated` 口径与 24 条缺口清单，这些项不可被读作「全部生效」，也不可被当作已证实的浪费。
6. **证据缺口总量与分布。** 24/74 条记录（32.4%）为 `not_evaluated`，覆盖 17 个纳入 spec；缺口中 23 条为 `no-record`、1 条为 `not-recomputable`；D1/D2/D7 各 6 条、D6 5 条、D3 3 条、D5 2 条、D4/D8 为 0 条（B § 5、§ 9）。缺口集中在「宣称效果缺前后对比/运行时记录」与「测量字段覆盖不足」，而非落地缺失。
7. **总体判断。** 已评估的 50 条记录中 44 effective、5 partially_effective、1 not_effective（即 49/50 已显示杠杆实际被使用或部分使用；B § 1、§ 3），且 30 条非 `none` 失配 100% 具备成对证据指针（B § 2）。因此「SDD 流程整体成本不可持续」不成立；但 6 条失效（含 1 条结构重设计）与 32.4% 未评估缺口构成明确的改进面，流程并非无条件可行。

## (c) 可行性判断

判据按 `../requirements.md` § 判定细则 → § 流程再审视可行性结论（闭域 `viable` / `viable-with-conditions` / `not-viable` / `not_evaluated`；本报告不复述其枚举表）逐条对照 B 段记录：

- **排除 `not_evaluated`（证据不足）**：已评估记录 50 条均有运行证据指针（B § 2 与 § 5：runtime `pointer`=50，`gap`=24），判决分布、失配配对、可维修性与分流结果完整，足以作出判断。
- **排除 `not-viable`（成本不可持续）**：测量到的成本收益均为正且幅度显著——测试并行墙钟比为串行的 0.30 / 0.1061，缓存 45s→16s，去固定等待 8.42s→3.63s，全量墙钟 553s ≤ 600s；团队有效并发 18/24 且三阶段 actual_concurrency_max > 1；按条存储与 worktree 隔离 conflict=false（B § 8）。没有记录支持「当前框架下 SDD 方法成本不可持续」。
- **排除无条件 `viable`**：6 条失效（F=6：5 条 repairable、1 条 non_repairable / structural-redesign）与 24 条 `not_evaluated`（32.4%）并存；分流结论为 `repair-then-re-examine`，两支均触发（`verdict/routing.json`）。在未采纳改造路线时，无法宣称「无证据支持的结构性成本缺陷」或「全部宣称效果已被证实」。
- **结论：`viable-with-conditions`**。SDD 开发方法在当前框架下可行，但以采纳 § (d) 的点名改造路线为条件（条件项见文首 `**conditions**`）：先落地 5 条可维修失效的维修需求，再处理 `093-concurrency-by-default#M-03` 的结构性读数重设计，并补齐 24 条证据缺口；任一条件未采纳时，本可行性结论不成立并需重新评估。
- **判据可判定性**：若后续复评时 6 条失效全部关闭、若干高成本维度出现不可持续读数，或 24 条缺口补齐后的新读数推翻现有正收益，则按同一判据重新落入 `viable` / `not-viable` / `not_evaluated` 之一。

## (d) 必要改造路线

### candidate-1 — 5 条可维修失效的维修需求落地（先于再审视交付）
- **预期收益**: 恢复 F_rep 的 5 个机制宣称效果：exec-quant 的 (unit_id, run_id) exactly-one 面、qodercli 配置解析的模型别名歧义、collect-dispatch 的派发接线、line-registry 对受制裁 worktree 路径的登记、loop-state 对多包阶段的状态读数。
- **风险/权衡**: 改动限定在既有框架面（`scripts/python/exec-quant.py`、`scripts/python/execution-config.py`、`skills/internal/run-agent/SKILL.md`、`skills/external/sdd-loop-driver/scripts/line-registry.py`、`skills/external/sdd-loop-driver/scripts/loop-state.py` 及其镜像/契约），不新增平台；风险在于需同步镜像与相关守卫测试，并保持其他特性契约不变。
- **证据状态**: supported — `verdict/verdict-summary.md` § 7（F_rep 5 条 failure detail 与成对指针）；`verdict/routing.json`（F_rep=5）；对应维修需求见 `disposition/repair-requirements/`（5 条，与 F_rep 1:1）。
- **验证方式**: 按各维修需求的 acceptance_criteria 逐条验收：重复 (unit_id, run_id) 仅留 1 条且全库 0 重复对；qodercli resolve 返回唯一模型参数或明确校验错误；派发路径写入 agent:<slug> 记录（store agent 计数 > 0）；worktree register exit 0 且 status/recovery 可读；多包阶段 loop_state 非 UNKNOWN。逐项重跑对应守卫测试与闭合检查。

### candidate-2 — 并发有效读数的有界结构重设计（`093-concurrency-by-default#M-03`）
- **预期收益**: 让 per-dispatch 与 run-level 的有效并发读数可结算、可解释，能表达 max_parallel=1 的真实串行化原因，消除 `effective=not_evaluated` / `single-unit` 长期掩盖串行的失真。
- **风险/权衡**: 涉及封闭词汇、读数计算与全部消费者，跨文件/跨 spec 契约，属于结构重设计而非局部接线；需整体协同更新，局部落地会产生口径不一致。
- **证据状态**: supported — `verdict/verdict-summary.md` § 7（`093-concurrency-by-default#M-03`：verdict=partially_effective、mismatch_kind=activated-no-effect、repairability=non_repairable、repair_reason=structural-redesign）与 § 8（对应运行读数）。
- **验证方式**: 在 max_parallel=1 与并行两类场景下，concurrency-check 的 per-dispatch 与 run-level 读数一致结算并输出明确 reason；消费者契约测试与 `093-concurrency-by-default` 既有守卫（B § 8 的 96 passed 套件）回归通过；闭合检查复算无新 finding。

### candidate-3 — 24 条 `not_evaluated` 证据缺口的闭合路线
- **预期收益**: 将可测缺口转为 `evaluated`，降低 32.4% 的未评估占比，使 D1/D2/D6/D5 等维度的价值判断有可复算依据，避免把缺口误读为「全部生效」。
- **风险/权衡**: 需要真实运行/测量采集成本；其中 1 条为 `not-recomputable`（历史基线不可重算），按 FR-007 不得估算或编造，只能继续如实标注缺口；补齐过程中不得新增第二套测量基础设施。
- **证据状态**: 部分 supported、部分 not_evaluated — `verdict/verdict-summary.md` § 5（23 条 `no-record` + 1 条 `not-recomputable`，逐条 gap_location/unblock）；§ 8（已有读数，如 elapsed_ms 212/895、tokens 4/895）。
- **验证方式**: 按 B § 5 每条 gap 的 `unblock` 采集运行时读数并复评记录；以 gap_count 下降、新增 runtime pointer 可定位读数、闭合检查 `decision=pass` 验收；不可重算项保持 `not_evaluated` 并保留缺口指针。

### candidate-4 — D7 测量质量字段与派发覆盖补齐
- **预期收益**: 提升 895 条执行量化记录中 elapsed_ms/tokens 的携带率（当前 212/895、4/895），补齐 agent 派发记录（当前 0），使 `measure` / efficiency projection 的读数可直接支撑效率判定。
- **风险/权衡**: 采集带来的运行时开销与字段噪声；仅在既有 exec-quant 存储与钩子上补齐，不新增平台/数据库（宪法 IX）；需与 candidate-1 的 idempotency 修复协同，避免重复键。
- **证据状态**: supported — `verdict/verdict-summary.md` § 8（`059-exec-quant-recording#M-02`、`061-subagent-cli-config#M-02`、`088-speckit-visualization#M-01`）与 § 7（`059-exec-quant-recording#M-01`、`061-subagent-cli-config#M-01`、`M-02`）。
- **验证方式**: 新增记录中 elapsed_ms/tokens 携带占比相对 212/895、4/895 提升；agent unit_type 记录 > 0；全库 (unit_id, run_id) 重复对 0；`measure` 只读复算与 `088` 守卫回归通过。

## 断言—证据映射

| assertion | evidence | status |
|-----------|----------|--------|
| 74 条机制记录中 44 条 effective、5 条 partially_effective、1 条 not_effective、24 条 not_evaluated | `verdict/verdict-summary.md` § 1 Verdict distribution | supported |
| 失效集 F=6，其中 F_rep=5、F_non=1（non_repairable 且 repair_reason=structural-redesign） | `verdict/routing.json`（F、F_rep、F_non、disposition） | supported |
| 分流结论为 repair-then-re-examine，branch_order 先 repair 后 re-examine，两支均 triggered | `verdict/routing.json`（disposition、branch_order、branches） | supported |
| 30 条非 none 失配 100% 具备成对证据指针（claim_pointer + counter_pointer），缺失 0 | `verdict/verdict-summary.md` § 2 Mismatch summary | supported |
| 测试并行将同选择墙钟降至串行的 30%（206.12s vs 687.41s） | `verdict/verdict-summary.md` § 8 — `086-efficient-test-execution#M-01` | supported |
| 套件提速并行墙钟 73.42s vs 串行 692.15s（ratio 0.1061）且节点集合差异 0 | `verdict/verdict-summary.md` § 8 — `098-suite-speed-optimizations#M-01` | supported |
| 缓存使墙钟 45s→16s、去固定等待使 8.42s→3.63s，判定集一致 | `verdict/verdict-summary.md` § 8 — `098-suite-speed-optimizations#M-02`、`M-03` | supported |
| 全量槽位墙钟 553s ≤ 600s，两槽位预算审计 exit=0、stages=6 complete=6 | `verdict/verdict-summary.md` § 8 — `067-loop-efficiency-hardening#M-03`、`075-sdd-loop-efficiency#M-02` | supported |
| 团队并发 requested 24 / team_effective 18，三阶段 actual_concurrency_max > 1 | `verdict/verdict-summary.md` § 8 — `085-sdd-temporary-goal-team#M-03` | supported |
| 并发有效读数出现 per-dispatch not_evaluated/single-unit 且 max_parallel=1 不可表达 | `verdict/verdict-summary.md` § 7 — `093-concurrency-by-default#M-03` | supported |
| 执行量化 895 条记录中 elapsed_ms 仅 212 条、tokens 仅 4 条携带；agent 记录 0 条 | `verdict/verdict-summary.md` § 8 — `059-exec-quant-recording#M-02`、`061-subagent-cli-config#M-02` | supported |
| 按条存储落地：1014 feedback 条目 / 1022 文件、983 session 文件，均无共享索引 | `verdict/verdict-summary.md` § 8 — `055-conflict-free-stores#M-01`、`M-02` | supported |
| 24 条 not_evaluated（32.4%）缺口：23 no-record + 1 not-recomputable，跨 17 个纳入 spec | `verdict/verdict-summary.md` § 5 Evidence gap disclosure（gap_count=24） | supported |
| D4 测试执行 12/12 维度成员 effective，D8 工作区 3/3 维度成员 effective | `verdict/verdict-summary.md` § 9 Dimension distribution | supported |
| D1 令牌/上下文节省缺前后实测对照，实际效果无法判定 | `not_evaluated` — `verdict/verdict-summary.md` § 5 — `035-token-efficiency#M-01`、`136-sdd-loop-efficiency#M-01`（gap_reason=no-record） | not_evaluated |
| D6 中断恢复完整恢复效果缺运行时测量记录 | `not_evaluated` — `verdict/verdict-summary.md` § 5 — `065-loop-interruption-recovery#M-01`、`133-loop-state-recovery#M-02`（gap_reason=no-record） | not_evaluated |
| D5 确认门控实际阻断/交互次数无实测计数 | `not_evaluated` — `verdict/verdict-summary.md` § 5 — `044-reduce-confirmation-flows#M-01`、`M-02`（gap_reason=no-record） | not_evaluated |
| 5 条可维修失效均存在有界修复点并可经维修需求移交下游 | `verdict/verdict-summary.md` § 7 — `059-exec-quant-recording#M-01`、`061-subagent-cli-config#M-01`、`M-02`、`064-subagent-concurrency#M-01`、`065a-state-awareness#M-01` | supported |
| 没有证据支持「SDD 成本不可持续」，已测正收益占主导 | `verdict/verdict-summary.md` § 1、§ 2、§ 8（44 effective、30/30 paired pointers、wall ratios 0.1061–0.30） | supported |
| SDD 开发流程在当前框架下判定为 viable-with-conditions（仅在 3 条条件被采纳时成立） | `verdict/routing.json`（disposition=repair-then-re-examine）与 `verdict/verdict-summary.md` § 1、§ 4、§ 5 | supported |
