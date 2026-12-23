# analyze-r5-a2 findings — 132-pinning-audit

- package: `analyze-r5-a2`
- executor_id: `132-pinning-audit-analyze-r5-a2`
- round: 5（repair-r4 提交 `c0213df1a` 后全量重跑；以当前工作树工件为唯一判定依据，未参考前轮 findings 文件）
- line: `132-pinning-audit` · run: `r20261218T024023Z-132a` · flow_class: `execution`
- date: 2026-12-18
- role: SDD Analysis Worker（只读检测 worker）
- read_domain（判定依据仅限）: `.specify/specs/132-pinning-audit/plan.md`、`data-model.md`、`quickstart.md`、`feature-ref.md`、`research.md`
- passes_run: A duplication · B ambiguity · C underspecification · E coverage gaps · F inconsistency · G feature relevance/linkage · I decision tension records（D constitution alignment 与 H checklist pass 不适用：`.specify/constitution.md` 与 `checklists/` 不在读域内，未据此判定）
- deterministic_reading: `python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/132-pinning-audit` → rc 0，`status: ok`，6 个 label 全 pass（0 findings），`scanned: 450 lines, 3 record(s)`，`channel: value_domain=HIGH-or-0, high=0`
- coverage_accounting: 非本包义务（dispatch 将其列为 `r5-a3` 的额外义务）；本包未运行 `account-clause-coverage.py`
- anomalies: 未发现异常

## Findings

### r5-a2-F001 · MEDIUM · inconsistency
- id: r5-a2-F001
- severity: MEDIUM
- category: inconsistency
- artifact: `research.md:21`, `research.md:31`, `plan.md:48`, `plan.md:359`
- statement: `research.md` 的「基线已知红项」汇总段与 `plan.md` 的 PA7 只列 `tests/contract/test_pinning_distribution.py` 的 2 个测试并称「二者」，而同一文件 `research.md:21`（M-10）与 `plan.md:359`（F-10）还记录了第 3 个在 plan 起点即红的测试 `tests/contract/test_stateful_skill_surfaces.py::test_container_audit_zero_new_members`。
- evidence: `research.md:21`（M-10）：「`tests/contract/test_stateful_skill_surfaces.py::test_container_audit_zero_new_members` 相对其基线 diff 2900 路径（含 4 条 scanner-like，基线已红）」；`research.md:31`：「**基线已知红项（不计入本特性回归）**：`tests/contract/test_pinning_distribution.py` 的 `test_framework_map_rows`（…）与 `test_container_audit_empty_delta`（…）。二者在 plan 起点基线即红」；`plan.md:48`（PA7）：「既有基线红项（`test_pinning_distribution.py` 两测）不修复、不新增失败名」；`plan.md:359`（F-10）：「该容器审计在 plan 起点已红（baseline diff 2900 路径、4 条 scanner-like，含 4 个既有脚本）」。
- propagation_surface: `tasks.md` / implement 起点冻结基线（既有失败名的豁免口径：plan → 任务 / 实现）

### r5-a2-F002 · MEDIUM · underspecification
- id: r5-a2-F002
- severity: MEDIUM
- category: underspecification
- artifact: `data-model.md:149`, `data-model.md:46`, `data-model.md:93`, `research.md:38`, `plan.md:45`
- statement: `data-model.md` 的校验规则 V-14 以斜杠列表给出「事实加载与结构校验 → 退出 2」的全部条件，但该列表缺少 E-3 / E-8 / R4 / PA4 都要求的条件——三份 closed-set 事实的成员集与引擎条件表相等断言失配（以及这三份事实自身的缺失/损坏/结构不合）同样 MUST 退出 2。
- evidence: `data-model.md:149`（V-14）：「事实加载与结构校验在审计前完成：缺键 / `rule` 非 [[STR-003]] / 家族为空 / 家族行缺 `name`/`source`/`runtime` / `exclusions` 少于 3 条 / `non_observable` ≠ 5 → 退出 2 且不输出读数。」（无失配/closed-set 事实校验项）；`data-model.md:46`（E-3）：「引擎的可发出条件表只是发射词汇表（启动时与事实成员集做相等断言，失配即退出 2）… 事实缺失 / 损坏 / 结构不合 / 与引擎条件表失配 → 退出 2，绝不降级为 finding（E-8）」；`research.md:38`（R4）：「启动时经 `declaration_reader.load_fact` 读取三份 closed-set 事实并断言 `set(fact_members) == set(condition_table)`；任何缺失、损坏、结构不合或集合失配 → 退出 2」；`plan.md:45`（PA4）：「启动时读事实断言集合相等，失配 / 缺 / 坏 → 退出 2 不输出读数」；`data-model.md:93`（E-8）：「2 用法或输入错误（… 声明事实缺失/损坏/结构不合/失配）」。
- propagation_surface: `contracts/audit-entry.contract.md` → `tests/contract/test_pin_audit_engine.py` / `tests/contract/test_pin_audit_declarations.py`（数据模型校验规则被下游契约与守卫的用例口径继承）

### r5-a2-F003 · LOW · inconsistency
- id: r5-a2-F003
- severity: LOW
- category: inconsistency
- artifact: `plan.md:87`, `plan.md:25`
- statement: Constitution Check 行 XXV 把 Summary 保真台账的「封闭字段」枚举为 `source_span` / `kind` / `target_span` 三项，而同文件台账条目（第 25 行，`kind: dropped`）实际携带 `disposition` 与 `reason` 两项；按 owner 页（`shared/definitions/commission-fidelity-definitions.md` § 2）台账字段封闭集为五项（`disposition` 仅 `kind = dropped` 时必填、`reason` 在 `excluded-with-reason` 时必填），台账条目本身合规，但第 87 行的三项枚举与该封闭集及同文件条目表面冲突。
- evidence: `plan.md:87`：「本 Summary 携带 owner 形态 fidelity ledger（封闭字段 `source_span` / `kind` / `target_span`，按原文序）」；`plan.md:25`：「… `kind`: `dropped` · `target_span`: `named-gap: G1/G2/G11 不在本线 132-pinning-audit 切片内` · `disposition`: `excluded-with-reason` · `reason`: 本线只承接 G3 pin-audit（brief §1.2 切片），其余候选缺口留待独立建线」。
- propagation_surface: none

## Severity Summary

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 0 |
| MEDIUM | 2 |
| LOW | 1 |

未发现 CRITICAL/HIGH。

- finding ids: `r5-a2-F001`, `r5-a2-F002`, `r5-a2-F003`
- counts: C=0 / H=0 / M=2 / L=1
