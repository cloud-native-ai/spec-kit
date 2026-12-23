# analyze-r5-a1 findings — 132-pinning-audit

- package: `analyze-r5-a1`
- executor_id: `132-pinning-audit-analyze-r5-a1`
- round: 5（repair-r4 提交 `c0213df1a` 后全量重跑；独立重新检测，未参考前轮 findings 文件）
- line: `132-pinning-audit` · run: `r20261218T024023Z-132a` · spec: `.specify/specs/132-pinning-audit` · flow_class: `execution`
- detection path: 直接只读通读（subagent 派发由编排层统一负责；本包为只读检测 worker）
- read_domain（仅此六文件作为判定依据）:
  - `.specify/specs/132-pinning-audit/requirements.md`
  - `.specify/specs/132-pinning-audit/checklists/requirements.md`
  - `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md`
  - `.specify/features.md`
  - `.specify/features/132-pinning-audit.md`
  - `.specify/features/120-pinning-methodology.md`
- pass coverage（读域限制）: A/B/C/F/G/H 在读域内执行；D（constitution 不在读域）、E（`tasks.md` 不在读域）、I（`plan.md` 不在读域）未裁决，不据此产出 finding。
- deterministic readings（只读）: `validate-requirements.py` → `status: ok`、0 error / 0 warning、`scanned: 369 lines, 30 definition rows, 8 shared strings`（与 checklist 头部/Notes 读数一致）；`validate-checklist.py --requirements requirements.md --json` → `status: ok`、40 items / traceable 40 / ratio 1.0；`doc-consistency-check.py --faces reader,duplicate` 对 `requirements.md` 与 quality checklist 均 `reader=pass duplicate=pass`、0 findings；`features.md` 数据行 124 条、ID 唯一 124 ↔ `**Total Features**: 124`。

## Findings

### r5-a1-F001 · MEDIUM · underspecification
- id: r5-a1-F001
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:201`, `.specify/specs/132-pinning-audit/requirements.md:179`, `.specify/specs/132-pinning-audit/requirements.md:100`, `.specify/specs/132-pinning-audit/requirements.md:316`, `.specify/specs/132-pinning-audit/requirements.md:208`
- statement: 预算委派规则与验收判据只覆盖 `skills` 族、`instruction` 面与 `shared` 族，漏掉扫描面三族之一的 `templates` 族，使 `templates` 族 inline 载体的预算读数在需求层不可判定。
- evidence: `requirements.md:201` FR-008 逐字：“仅 `form: inline` 的 pin 声明计入载体预算；`skills` 族载体调用既有 `skills/external/improve-skills/scripts/skill-shape.py`（退出 10 → `over-budget`，0 → `within-budget`，其余或 owner 缺失 → `not-evaluable`）；`instruction` 面取声明行之前最近的 `## ` 节…；`shared` 族载体读数 `not-evaluable`”；`requirements.md:179` Edge Case 同样只列这三个面；`requirements.md:316` SC-004 同样只列 `skills` / `instruction` / `shared`；而 `requirements.md:208` FR-012 明确 `families` 三项含 `templates` → source `templates` / runtime `.specify/templates`，即 `templates` 是会被扫描的族，其预算读数却无规范。
- propagation_surface: `plan.md`（budget 读数 / 契约 / data-model）→ `tasks.md` 与 `scripts/python/pin-audit.py` 实现及 SC-004 budget fixtures

### r5-a1-F002 · MEDIUM · inconsistency
- id: r5-a1-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/requirements.md:202`, `.specify/specs/132-pinning-audit/requirements.md:179`, `.specify/specs/132-pinning-audit/requirements.md:182`
- statement: FR-009 把 `exceptions` 记录的字段列为 `identity` / `reason`，同一句却要求 `exceptions` 按 `(path, line)` 排序——排序键依赖的 `path` / `line` 不在所声明的记录字段内（Edge Case 亦重复该冲突）。
- evidence: `requirements.md:202` FR-009 逐字：“…`exceptions`（`identity` / `reason`）…声明按 `(path, line)`、findings 按 `(path, line, label)`、exceptions 按 `(path, line)`、unreadable 按路径排序…”；`requirements.md:179`：“…进入 `exceptions` 输出类（identity + reason，可见于读数）…”；`requirements.md:182`：“declarations 按 `(path, line)`、findings 按 `(path, line, label)`、exceptions 按 `(path, line)`、unreadable 按路径排序”。
- propagation_surface: `plan.md`（输出 schema 契约 / data-model）→ `tasks.md` 与 `pin-audit.py` 输出构造及 SC-001 / SC-003 断言

### r5-a1-F003 · MEDIUM · ambiguity
- id: r5-a1-F003
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/requirements.md:201`, `.specify/specs/132-pinning-audit/requirements.md:179`, `.specify/specs/132-pinning-audit/requirements.md:100`
- statement: 超预算载体同时含「带 `exception`」与「不带 `exception`」的 inline 声明时，FR-008 与 Edge Case 没有界定 `budget-exceeded` 是被载体级整体抑制还是按声明级豁免，也未界定未带例外的声明如何披露。
- evidence: `requirements.md:201` FR-008 逐字：“超预算载体若无任何带 `exception` 的 inline 声明 → `budget-exceeded` finding（报在首个 inline 声明）；若有 `exception` → 每条带例外的声明进入 `exceptions` 输出类（identity + reason，可见于读数）而不发 finding”；`requirements.md:179` Edge Case 逐字：“超预算载体只要有一条 inline 声明带 `exception` 即进入 `exceptions`（identity + reason）而不发 finding；无例外才发 `budget-exceeded`（报在首个 inline）”；`requirements.md:100` US2 AS3：“带 `exception` 时进入 `exceptions` 输出类（含 identity 与 reason）而不发 finding”。两处措辞在混合声明场景下读法不同（载体级「只要有一条」vs 声明级「每条带例外的声明」）。
- propagation_surface: `plan.md`（budget 契约 / data-model）→ `tasks.md` 与 `pin-audit.py` 预算判定及 SC-004 exception fixtures

### r5-a1-F004 · MEDIUM · underspecification
- id: r5-a1-F004
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:202`, `.specify/specs/132-pinning-audit/requirements.md:80`, `.specify/specs/132-pinning-audit/requirements.md:249`
- statement: FR-009 只把 `exit_scope` 列为 JSON 顶层键，需求层未定义其取值域及其与进程退出码 0/1/2/3 的映射，使该字段的断言不可由需求独立判定。
- evidence: `requirements.md:202` FR-009 逐字：“JSON 载荷顶层键为 `workspace_root` / `families` / `scanned` / `declarations`…/ `not_observable` / `exit_scope`”（仅列键名，未给取值）；`requirements.md:80` US1 AS1 只把 `exit_scope` 列入载荷键清单；`requirements.md:249` Key Entities：“JSON 载荷或文本输出 + `exit_scope` + 退出码 0 / 1 / 2 / 3（FR-009）”（无映射定义）。
- propagation_surface: `plan.md`（audit-entry 契约 / JSON schema）→ `tasks.md` 与 `pin-audit.py` 输出断言（SC-001）

### r5-a1-F005 · MEDIUM · underspecification
- id: r5-a1-F005
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:199`, `.specify/specs/132-pinning-audit/requirements.md:202`, `.specify/specs/132-pinning-audit/requirements.md:175`, `.specify/specs/132-pinning-audit/requirements.md:315`
- statement: `unreadable-carrier` finding 的 `line` / `identity` 取值未定义（FR-006 只说带 `path` 与 `reason`，FR-009 要求 finding 必含 `line` 与 `identity`），且不可读 locator 目标是否使该声明跳过后续判定未写明。
- evidence: `requirements.md:199` FR-006 逐字：“载体或目标不可读（OSError / UnicodeDecodeError）→ `unreadable-carrier`（带 path 与 reason）且退出码 3”；`requirements.md:202` FR-009 逐字：“finding 形如 `{label, path, line, message, identity}`”；`requirements.md:175` Edge Case 逐字：“读取失败（OSError / UnicodeDecodeError）→ `unreadable-carrier`（path 与 reason 可见）且退出码 3；同时存在 findings 时 findings 仍全量打印，退出 3 优先于 1，绝不报告为零 finding 或 clean”（未给 line/identity，也未定义后续判定跳过规则）；`requirements.md:315` SC-003 要求十类 finding “带 `path` / `line` / `message` / `identity`”。
- propagation_surface: `plan.md`（finding 契约 / data-model）→ `tasks.md` 与 `pin-audit.py` 不可读载体判定及 SC-003 断言

### r5-a1-F006 · LOW · underspecification
- id: r5-a1-F006
- severity: LOW
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:82`, `.specify/specs/132-pinning-audit/requirements.md:196`, `.specify/specs/132-pinning-audit/requirements.md:202`
- statement: 退出码 2 路径的输出契约未在需求层写全：需求只规定退出 2 与「不输出读数」，未写明错误诊断写 stdout 还是 stderr、是否允许输出错误载荷。
- evidence: `requirements.md:82` US1 AS3 逐字：“…**When** 调用引擎，**Then** 退出 2 且不输出读数；…”；`requirements.md:196` FR-003：“任何未声明选项（含裸 `--` 之后的选项）MUST 在读取任何输入前被拒绝并以退出 2 结束”；`requirements.md:202` FR-009：“…/ 2 用法或输入错误（未声明选项、缺失 workspace、缺失或不可用的声明事实）/…”（三处均无错误消息通道或载荷约定）。
- propagation_surface: `plan.md`（audit-entry 契约）→ `tasks.md` 与 CLI 错误路径测试

### r5-a1-F007 · MEDIUM · feature-linkage
- id: r5-a1-F007
- severity: MEDIUM
- category: feature-linkage
- artifact: `.specify/features/132-pinning-audit.md:15`, `.specify/features/120-pinning-methodology.md:81`, `.specify/features/132-pinning-audit.md:6`, `.specify/features.md:140`
- statement: 两处 live 特性载体仍把已绑定的 spec 132 记为 `Draft`，与索引行及 132 详情头部 `Status: Planned` 不一致（120 详情 Latest Review 的 clarify 行为 dated 记录，不计入）。
- evidence: `.specify/features/132-pinning-audit.md:6`：“**Status**: Planned”；同文件 `:15` Overview 逐字：“…Feature 132 stays a registered spec row (`Draft`) and Feature 120's status is held at `Ready for Review`”；`.specify/features/120-pinning-methodology.md:81` Related Specifications 逐字：“…演化规格（spec 行 132，`Draft`；2026-12-18 clarify 绑定）…”；`.specify/features.md:140` 132 行 `Status` 列为 `Planned`。
- propagation_surface: none

## Severity Summary

| Severity | Count |
|----------|-------|
| CRITICAL | 0 |
| HIGH | 0 |
| MEDIUM | 6 |
| LOW | 1 |
| Total | 7 |

未发现 CRITICAL/HIGH。

## Checklist Accountability

- 读域内未勾选 `[Gap]` 项（`checklists/requirements-quality-2026-12-18.md`）: 6（CHK007、CHK008、CHK019、CHK025、CHK034、CHK038）；`checklists/requirements.md` 全勾选，无未勾选 `[Gap]` 项。
- raised-as-finding: 4 · covered-by: 2 · unraised: 0 · undispositioned: 0 · residual（unchecked + unraised + undispositioned）= 0
- 说明：其余 34 条未勾选项不带 `[Gap]` 标签，不属 H 强制处置集。

CHK007 disposition: raised-as-finding r5-a1-F006
CHK008 disposition: raised-as-finding r5-a1-F004
CHK019 disposition: raised-as-finding r5-a1-F005
CHK025 disposition: raised-as-finding r5-a1-F001
CHK034 disposition: covered-by .specify/specs/132-pinning-audit/requirements.md § Success Criteria SC-006 (line 318)
CHK038 disposition: covered-by .specify/specs/132-pinning-audit/requirements.md § Success Criteria SC-009 (line 321)
