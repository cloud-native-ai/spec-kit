# Contract: Closure Checker, Concurrency and Stage Close-out（closure-and-concurrency）

**Feature**: `139-efficiency-retrospective` → Feature 139 Efficiency Retrospective（效率回顾）
**范围**：确定性闭合检查脚本（owner、接口、检查项、阻断语义、域运行时所有权）、并发回顾方法与记录、阶段边界、生命周期载体、阶段门禁与委托保真、目录注册与唯一既有测试重钉。
**取值域 owner**：全部封闭取值域与合法配对表的唯一 owner 是 `.specify/specs/139-efficiency-retrospective/requirements.md` § 回顾范围与分类体系 / § 分类取值与谓词 / § 判定细则；并发读数/串行原因码的 owner 是 `shared/declarations/facts/effective-concurrency.yaml` 与 `shared/declarations/facts/serial-reason.yaml`（按 `shared/definitions/subagent-definitions.md` § The Concurrency Obligation）。本契约只引用。

## 条款

- **C-27** (closure checker location, mirror and script interface): 确定性闭合检查脚本 MUST 位于 `scripts/python/retrospective-closure-check.py`（框架源），并逐字节镜像至 `.specify/scripts/python/retrospective-closure-check.py`（`scripts` → `.specify/scripts` strict 镜像对，经 `sync-mirrors.py --write --only scripts/python/retrospective-closure-check.py` 生成）；脚本 MUST 遵守 `.specify/shared/definitions/script-interface-definitions.md` 的脚本接口契约：`-h`/`--help` 打印 `usage`/`options`/`side-effects`/`exit-codes`，`--version` 打印单行机器可读身份（`<script-name> <framework-version>`），未声明选项 MUST 在任何动作前以非零（exit 2）拒绝，且所有标志必须在任何动作或写盘前生效；脚本 MUST 只读（唯一允许写入为 `--json-out` 指定文件）、仅用标准库、兼容 Python ≥3.8、无网络 (FR-017; SC-008)

- **C-28** (closure CLI, envelope, exit codes and determinism): 脚本调用面 MUST 为 `python3 scripts/python/retrospective-closure-check.py --spec-dir <dir> [--repo <root>] [--json] [--json-out <file>]`；`--spec-dir` 必填（相对/绝对均可，缺省或不存在为输入错误）；`--json` 向 stdout 打印 JSON 信封 `{action: "check", decision: "pass"|"block", findings: [{rule, severity, detail, path}], measured: {records, in_scope_specs, verdicts, disposition, repair_entries, gap_count}, checked_at}`，文本面打印 `retrospective-closure-check: decision=<...> findings=<N>` 及逐条 finding；退出码 MUST 为 0（无 failure）、1（存在至少一条 failure finding）、2（输入错误）；对同一输入 MUST 确定性可重跑（同 findings 与 decision） (FR-017; SC-008)

- **C-29** (closure check closed set and blocking): 脚本的检查项 MUST 覆盖 `data-model.md` V-01…V-20 的规则闭集（范围表形状/计数/取值域、纳入 spec 均有记录、记录 JSON/字段/键/文件名/闭域/合法配对/指针/运行证据/缺口、缺口清单相等、线索记录、分流复算与分支状态、维修需求 1:1 与字段、再审视报告与断言—证据映射、交付索引、并发记录），每条 failure finding MUST 命名规则标签与路径/键；任一检查失败 MUST 使决策为 `block`（exit 1）并阻断交付；检查结果 MUST 可写入证据文件留痕 (FR-017; SC-002, SC-003, SC-004, SC-005, SC-006, SC-007, SC-008)

- **C-30** (runtime domain ownership and input-error semantics): 脚本 MUST 在运行时从 `<spec-dir>/requirements.md` 的唯一 owner 段落解析：§ 回顾范围与分类体系 的 `criterion`/`dimension` 闭域；§ 分类取值与谓词 的 `verdict`/`mismatch_kind`/`repairability`/`disposition`/`clue_outcome` 闭域与 `failure(m)`/`F`/`F_rep`/`F_non`/三分支谓词；§ 判定细则 的 `gap_reason` 闭域、`verdict`↔`mismatch_kind` 合法配对表、可维修性理由码闭域、正向运行证据判定集合与允许静态反证的失配类型（§ 证据指针与缺口 证据路由）、§ 可维修性 的 repairability 判定顺序与未失效取态、§ 流程再审视可行性结论 的 `feasibility` 闭域；MUST NOT 在脚本内携带第二份闭域/配对表/谓词常量；owner 段落缺失或解析失败 MUST 以 exit 2 报输入错误并说明缺何段落，MUST NOT 静默采用默认闭集或降级为通过；对 owner 的闭域/配对/谓词做变异（如增删某枚举成员或改配对）时脚本判决 MUST 随 owner 变化（由契约测试钉住） (FR-003, FR-007, FR-009, FR-011, FR-012, FR-014, FR-017; SC-001, SC-002, SC-004, SC-005, SC-007)

- **C-31** (concurrency obligation, split key and serial reason): 回顾本体 MUST 使用并发方法执行并遵守 `.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation、093 声明事实与 sdd-loop-driver 的并发义务；切分键默认取效率维度（维度取值域 owner：`requirements.md` § 效率维度），单维度单元超出可用槽位预算时 MUST 按 spec 切片再分；当范围跨越 ≥2 个维度或 ≥2 个 spec 时 MUST 默认调度 ≥2 个只读复核单元；串行回退 MUST 引用 `shared/declarations/facts/serial-reason.yaml` 的封闭原因码并附 owner 要求的证据形态，MUST NOT 无理由串行 (FR-016; SC-009)

- **C-32** (concurrency record shape, merge, conflict order and readings): 回顾 MUST 落盘 `retrospective/concurrency-record.json`（`schema: efficiency-retrospective.concurrency/v1`），含 `split_key`、`units[]`（每单元唯一 `unit_id`、明确归属 `ownership`、互不重叠的 `write_surface`——`read-only-return` 或按条路径/前缀且不得共享可变聚合文件）、`merge{order_independent, duplicate_keys, unique_keys, conflicts[]}` 与 `stage_reading{requested, effective, effective_reason, serial_reason}`；归并 MUST 按稳定键排序且与单元完成顺序无关、去重后键唯一（`duplicate_keys == 0`、`unique_keys == 机制记录数`）；冲突 MUST 按 `requirements.md` § 判定细则 → § 稳定键、归并与冲突 的有序优先序裁定并记录 `resolution` 与 `evidence_pointers`（优先序内容以该节为唯一 owner）；每单元与阶段的 `requested` / `effective` / `effective_reason` MUST 按 `effective-concurrency.yaml` 口径记录（`effective` 为整数或字面 `not_evaluated`，三字段同行），MUST NOT 另立第二套并发度量；串行单元/阶段 MUST 填非空 `serial_reason` (FR-016; SC-009)

- **C-33** (conflict adjudication, no silent overwrite and fast-fail escalation): 两个并发单元对同一机制键返回冲突判定时 MUST 按 C-32 的有序优先序裁定并留痕，MUST NOT 静默覆盖；仍无法裁定时 MUST 保留两条读数与指针并按 fast-fail 记为待裁定异常（`resolution: escalated-fast-fail`，上抛而非就地择一）；单元产出 MUST 是一元一件的按稳定键记录或可归并的只读返回，归并后每个键恰一份记录 (FR-016, FR-018; SC-009)

- **C-34** (stage boundary: docs-only, historical read-only, worktree-only): requirements 阶段与 plan 阶段 MUST 只写规格产物、生命周期载体与阶段证据（E3 记 `not-run-docs-only`，不跑测试套件、严禁 `--full`），MUST NOT 修改任何实现代码、模板、脚本、技能或测试（实现交付由 implement 阶段按 EAS 落盘）；历史 dated 记录（既有 spec 目录、归档、状态脊、session/feedback 历史、`docs/reference/history/`）MUST NOT 被改写；唯一写工作区为本线 worktree，主仓 `/storage/project/cloud-native-ai/spec-kit` 为禁止写入路径（仅授权只读状态脊引用）；MUST NOT push、切分支或建删 worktree (FR-019; SC-010)

- **C-35** (lifecycle carriers and reuse-first binding): `.specify/features.md` 第 139 数据行与 `.specify/features/139-efficiency-retrospective.md` MUST 在 requirements 阶段落 `Status: Draft`、`Total Features` 132 → 133；本 plan 阶段 MUST 两载体同趟 `Draft → Planned`（表头与行同趟；`Total Features` 保持 133），并更新 `Last Updated` 与详情 `## Planned Delivery` 的两条指针行（指向 plan 的 EAS 与 Fact Impact Sweep）；其他既有特性行/详情/状态 MUST NOT 被改动；§ Related Feature 的宪法 VII feature reuse-first 裁决与理由 MUST 保留（新建独立 Feature 139，不改绑既有被回顾 Feature） (FR-020; SC-010)

- **C-36** (stage gates, evidence and wrap-up): requirements 阶段与 plan 阶段的门禁 MUST 全部执行并将输出留于 `test-evidence/`：requirements 阶段——`validate-requirements.py`（0 error / 0 warning）、`flow-class-check.py --action lookup`（execution / - / source=declaration）、`pre-analyze-check.py --stage requirements` pass、`decomposition-check.py --mode plan` proceed、`overlap-check.py`、`requirements.jsonl` E3 六字段 `not-run-docs-only`；plan 阶段——`validate-requirements.py`、`clause_extract.py`（连续 C 编号、`md-bold-closed`）、`validate-decision-tensions.py`、`pre-analyze-check.py --stage plan`、`overlap-check.py --json-out`、`flow-class-check.py --action lookup`、`sync-mirrors.py --check`、E3 `plan.jsonl` 六字段（`stage_base` = plan 起点 HEAD）；完整 wrap-up（Run Determination / Exec Quant / Feedback Record / Threshold Notice 非阻塞不外发 / Token Reflection 不虚构 / Close-out：gitignore-gate classify + close-out receipt）MUST 以 run_id `r20261224T151500Z-139a`、unit-id `skill:create-plan` 落账，证据仅落 `test-evidence/` 与 wrap-up 记录路径，不得提交运行时缓存 (FR-021; SC-011)

- **C-37** (commission verbatim fidelity): `requirements.md` 的 `**Input**` 窗口 payload（`User description: "` 前缀与其后闭环引号之间）MUST 与委托原文逐字节相等：207 个 Unicode 字符、UTF-8 579 字节、SHA-256 `840fb193b9cc5b9cc9886fa689dc5bd94390fda9b44cf18aa1e88e84e311dea7`，标点/措辞/空白 MUST NOT 被改写；复算读数 MUST 存于 `test-evidence/verbatim-check.txt`（三项全等） (FR-001; SC-011)

- **C-38** (directory registration and sole pinned-test re-pin; mirror parity): 新目录种类 `.specify/specs/<ID>-<slug>/{retrospective,verdict,disposition}/` MUST 在创建同趟登记到 `shared/definitions/framework-map.md`（新增一行三列、client-neutral 的 `Efficiency retrospective carrier` 注册行：使用 `.specify/specs/<ID>-<slug>/...` 占位写法，不含 `Feature \d{3}` 或 `.specify/specs/\d{3}-` 字面、不含已退休旧 store 根字面（见目录治理 owner 的墓碑记录）、不含确认门阻断词）并同步镜像 `.specify/shared/definitions/framework-map.md`（`sync-mirrors.py --write --only shared/definitions/framework-map.md`）；因该行改变 framework-map 相对 135 feature-base 的新增行数，`tests/contract/test_path_time_positioning_wiring.py::test_framework_map_three_registration_rows` MUST 按 126 先例在同趟重钉（`len(lines) == len(baseline_lines) + 4` → `+5`、`extra_lines` 期望 4 → 5、`allowed_extra_tokens` 追加该注册行唯一 token，并对该行执行 `_check_neutral_line`）；新增守卫 `tests/contract/test_retrospective_closure_contract.py` MUST 覆盖新脚本接口/检查项/域运行时所有权与 framework-map 新行形态；这两项测试与上述两文件是本 plan 在既有 pin 面上的全部触碰面（其余 `tests/` 断言不动） (FR-017, FR-022; SC-008, SC-010)

## 可追溯性

| 条款 | FR | SC |
|------|----|----|
| C-27 | FR-017 | SC-008 |
| C-28 | FR-017 | SC-008 |
| C-29 | FR-017 | SC-002, SC-003, SC-004, SC-005, SC-006, SC-007, SC-008 |
| C-30 | FR-003, FR-007, FR-009, FR-011, FR-012, FR-014, FR-017 | SC-001, SC-002, SC-004, SC-005, SC-007 |
| C-31 | FR-016 | SC-009 |
| C-32 | FR-016 | SC-009 |
| C-33 | FR-016, FR-018 | SC-009 |
| C-34 | FR-019 | SC-010 |
| C-35 | FR-020 | SC-010 |
| C-36 | FR-021 | SC-011 |
| C-37 | FR-001 | SC-011 |
| C-38 | FR-017, FR-022 | SC-008, SC-010 |
