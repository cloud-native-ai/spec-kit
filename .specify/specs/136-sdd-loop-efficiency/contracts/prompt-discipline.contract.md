# Contract: 阶段提示词工具批处理与阅读最小化纪律（prompt-discipline）

**Feature**: 136-sdd-loop-efficiency → Feature 136 SDD Loop Efficiency（SDD 循环效率）
**FR 覆盖**: FR-002, FR-003, FR-004
**运行时 owner**: `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段「执行要求（默认纪律，每次派发原样携带）」代码围栏块；来源指针 owner：`shared/guidelines/token-efficiency.md`（运行时镜像 `.specify/shared/guidelines/token-efficiency.md`）。
**守卫落点**: `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py`（新模块）；既有钉住保持见 PD-06。

本契约规定方向 1 的唯一运行时定义点、五类纪律条款、来源指针、相邻 surface 边界、确定性守卫与既有钉住兼容。不规定测试调用约定（归 `test-invocation-convention.contract.md`）与方向 2–3 规则。

## 条款

- **PD-01** (single runtime owner): 阶段子代理工具批处理与阅读最小化纪律的规则正文 MUST 只定义在 `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段（`### 第②段：执行要求（默认纪律，每次派发原样携带）` 下的代码围栏块）一处。任何其他文件 MUST NOT 复述或改写该纪律的五类条款正文；只允许指针或受守卫的短投影。(FR-002)

- **PD-02** (five discipline categories inlined verbatim): 第②段代码围栏块 MUST 新增并原样携带五类可核验纪律行：(a) 禁止用 `sed`/`cat`/`grep`/`echo` 做碎片式逐文件读取，优先用 `Read`/`Grep`/`Glob` 或单次脚本批量提取；(b) 同批只读检查合并为一次工具调用；(c) 只读任务所需行段/条款而非整文件反复注入；(d) 批量落笔后一次跑校验门；(e) 纪律来源指向 `.specify/shared/guidelines/token-efficiency.md` 的摘要优先/升级阶梯。五类 MUST 各自以可定位的规范句出现，缺任一类即违背本条款。(FR-002)

- **PD-03** (source pointer, no threshold copy): 来源指针 MUST 指向 `.specify/shared/guidelines/token-efficiency.md` 的摘要优先（Summary-First）与升级阶梯（Escalation Ladder）术语；第②段 MUST NOT 复制该 owner 的小文件阈值数值表（≤100 行 / ≤10 KB 只归该 owner 定义），只以指针/术语引用。新增指针行及其相邻上一行 MUST 不形成 `MUST[^.]*\.specify/`、`必须先读` 或 `运行时必读` 的邻接（`test_c11_self_containment_no_runtime_framework_reads` 判据）。(FR-002)

- **PD-04** (adjacent surfaces are pointers or guarded projections): 方向 1 相邻 surface——`skills/external/sdd-loop-driver/references/dispatch-recipes.md` § 阶段子代理预算与分段、`skills/external/sdd-loop-driver/references/decomposition-model.md` 的任务分解提示面、`agents/sdd-*.agent.md` 角色族与共享 workflow 指引——MUST 仅为指向 `stage-prompts.md` § 第②段的指针或受守卫的短运行期投影，MUST NOT 复述五类规则形成第二定义点。派发提示词组装 MUST 原样携带第②段（三段骨架逐字给出），不得绕过或删改该段纪律行。(FR-002, FR-003)

- **PD-05** (deterministic guard asserts every category): 新 contract 模块 `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` MUST 从 `stage-prompts.md` 第②段代码围栏块提取文本并逐类断言 PD-02 的五类条款与 PD-03 的来源指针；缺任一类或指针即至少一条具名测试转红，测试消息 MUST 点名缺失的类别或指针。守卫 MUST NOT 依赖整段哈希作为唯一判据。(FR-004)

- **PD-06** (existing pins stay green; two hash re-pins only): 既有钉住 MUST 保持绿且不得削弱：`tests/contract/test_sdd_loop_driver_skill.py` 的 `test_c7_g5_discipline_lines_inlined`（五行 G5 + `明确授权` 逐字）、`test_c10_stage_prompts_all_sections_present` / `test_c10_stage_prompts_sections_replace_placeholders`、`test_c11_self_containment_no_runtime_framework_reads`、`test_c18_mirror_pair_no_drift`；`tests/contract/test_suite_tier_contract.py::test_the_two_slot_commands_request_the_full_tier`（含 `run-tests.sh`+`baseline-failed.txt` 与 `run-tests.sh`+`final-failed.txt` 的行各恰 1 条——第②段新增行 MUST NOT 含这两个文件名）。`stage-prompts.md` 内容 SHA-256 的两个既有钉值 MUST 同趟以新内容新哈希重钉且断言强度不变：`tests/integration/test_skill_delegation_postprocessing.py` 与 `tests/contract/test_skill_delegation_owner_contract.py`。(FR-004, FR-021)

- **PD-07** (mutation sensitivity of direction 1 guard): 守卫 MUST 具备变异敏感性：从第②段移除任一类条款（或删除来源指针）的变异 MUST 使 `tests/contract/test_sdd_loop_driver_stage_prompt_discipline.py` 至少一条具名测试转红；恢复后转绿。实现阶段 MUST 记录一次红跑（含命令、rc、失败测试名与断言摘要）与恢复证据，并确认被恢复文件的 `git diff` 为空。(FR-004, FR-021)

- **PD-08** (client-neutral additions): 新增 owner 文本与相邻投影 MUST 遵守客户端中性：不出现 `Feature NNN`（`\bFeature\s+\d{3}\b`）、`req/requirement NNN`、`.specify/specs/NNN-`、`.specify/features/NNN` 或绝对工作区路径/本线 ID；不新增 `tests/contract/test_shipped_surface_client_neutrality.py` 的 `KNOWN_DEBT` 豁免；`stage-prompts.md` 不在 KNOWN_DEBT 中，必须零违规。(FR-020)

- **PD-09** (no second definition point, no behavioral weakening): 全仓检索 MUST 确认五类纪律规则正文只出现在第②段一处（相邻 surface 仅指针/受守卫投影）；本方向 MUST NOT 修改阶段链、哨兵语义、U4 独立校验、确认门或 watcher 判定；MUST NOT 新增技能/命令/第二机制/依赖。(FR-003, FR-019, FR-022)

## 可追溯性

| 条款 | FR | 判定 |
|------|-----|------|
| PD-01 / PD-02 / PD-03 | FR-002 | 第②段围栏块语义类别断言 + 来源指针断言 + 无阈值复制 |
| PD-04 | FR-002, FR-003 | 相邻 surface 二次定义扫描 + 派发提示词原样携带 |
| PD-05 / PD-06 / PD-07 | FR-004, FR-021（PD-05：FR-004；PD-06/PD-07：两者） | 新守卫模块逐类断言 + 既有钉住保持/两处哈希新值重钉 + 变异红跑/恢复记录 |
| PD-08 | FR-020 | 客户端中性扫描零违规 |
| PD-09 | FR-003, FR-019, FR-022 | 全仓唯一 owner 检索与范围/边界扫描 |
