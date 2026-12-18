# analyze-r4-a1 findings — 132-pinning-audit

- package: analyze-r4-a1 · executor_id `132-pinning-audit-analyze-r4-a1` · round 4（full re-run；repair-r3 `b09922a66` 后全量重检）
- line: `132-pinning-audit` · run `r20261218T024023Z-132a` · spec `.specify/specs/132-pinning-audit`
- flow_class: execution
- mode: 只读检测（read-only；仅写本文件；未改其他工件、未提交 git）
- harness: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/AGENTS.md`（→ `.specify/instructions.md`）
- read_domain（判定依据仅限）:
  - `.specify/specs/132-pinning-audit/requirements.md`
  - `.specify/specs/132-pinning-audit/checklists/requirements.md`
  - `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md`
  - `.specify/features.md`
  - `.specify/features/132-pinning-audit.md`
  - `.specify/features/120-pinning-methodology.md`
- passes_run: A duplication · B ambiguity · C underspecification · E coverage gaps · F inconsistency · G feature relevance & accuracy · H checklist accountability
- passes_not_applicable: D constitution alignment（constitution 不在本包读域）· I decision tension records（判定对象 `plan.md` 不在本包读域，归 analyze-r4-a2）
- prior_findings: 未读取（按简报独立重新检测；仅以当前工作树工件为判定依据）

**Deterministic readings（只读）**

- `validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` → rc 0，`status: ok`，0 error / 0 warning，7 项检查全 pass，`scanned: 369 lines, 30 definition rows, 8 shared strings`。
- `validate-checklist.py .specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md --requirements .specify/specs/132-pinning-audit/requirements.md --json` → rc 0，`status: ok`，0 error / 0 warning，5 项检查全 pass，`scanned: 99 lines / 40 items / traceable 40/40 ratio 1.0`。
- 结构计数（只读脚本核对 requirements.md）：US 6 · Acceptance Scenarios 21 · FR 20 · SC 10（`Path: final` 6 / `supporting` 4）· Assumptions 16 · RS 12 · EP 7（需求表 verified 5 / unverified 2）· Clarifications Q 10 · Shared Strings 8 · Edge Cases 15 · 显式排除项 8；`.specify/features.md` 数据行 124 = `**Total Features**: 124`。上述读数与被检文件内的记载一致。
- coverage accounting（`account-clause-coverage.py`）按派发简报是包 analyze-r4-a3 的额外义务，本包未运行（其读域 `contracts/` / `tasks.md` / `coverage-baseline.txt` 不在本包读域）。

**Independence / gate note**: 所分析制品早于本会话且由独立的阶段执行体撰写，same-author 门不触发；本包为独立只读 worker。判定依据仅限上列读域文件；跨读域疑点仅以 `cross-domain`（未裁决）标注。

## Findings

### r4-a1-F001 · MEDIUM · underspecification
- id: r4-a1-F001
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:201`, `.specify/specs/132-pinning-audit/requirements.md:316`, `.specify/specs/132-pinning-audit/requirements.md:179`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:56`
- statement: `templates` 族的 inline 载体预算读数在需求层没有定义——FR-008、SC-004 与 Edge Case「预算读数边界」只覆盖 `skills` / `instruction` / `shared` 三面，而 `templates` 是 [[STR-004]] 扫描面三个族之一且 `form: inline` 声明计入载体预算。
- evidence: `requirements.md:201` FR-008 逐字：「`skills` 族载体调用既有 `skills/external/improve-skills/scripts/skill-shape.py`（…）；`instruction` 面取声明行之前最近的 `## ` 节…；`shared` 族载体读数 `not-evaluable`」——无 `templates`；`requirements.md:179`（预算读数边界）与 `requirements.md:316` SC-004 同列三面、未提 `templates`；`checklists/requirements-quality-2026-12-18.md:56` CHK025 逐字：「FR-008 点名 `skills` 族、`instruction` 面与 `shared` 族，未提 `templates` 族的 inline 载体读数（data-model 与契约把它定为 `not-evaluable`）」。
- propagation_surface: none（下游 contract / data-model 按 checklist 记载已定为 `not-evaluable`，跨读域未裁决）

### r4-a1-F002 · MEDIUM · ambiguity
- id: r4-a1-F002
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/requirements.md:202`, `.specify/specs/132-pinning-audit/requirements.md:80`, `.specify/specs/132-pinning-audit/requirements.md:249`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:27`
- statement: JSON 顶层键 `exit_scope` 的取值域及其与进程退出码 0/1/2/3 的映射在 requirements.md 内没有定义，需求只把该键列入顶层键清单。
- evidence: `requirements.md:202` FR-009：「JSON 载荷顶层键为 `workspace_root` / … / `not_observable` / `exit_scope`」后只写退出码语义，未给 `exit_scope` 取值域；`requirements.md:80` US1 AS1 同只列键名；`requirements.md:249` Key Entity：「JSON 载荷或文本输出 + `exit_scope` + 退出码 0 / 1 / 2 / 3（FR-009）」；`checklists/requirements-quality-2026-12-18.md:27` CHK008 逐字：「取值 `clean` / `findings` / `unreadable-carrier` 仅见于契约」。
- propagation_surface: none

### r4-a1-F003 · MEDIUM · underspecification
- id: r4-a1-F003
- severity: MEDIUM
- category: underspecification
- artifact: `.specify/specs/132-pinning-audit/requirements.md:199`, `.specify/specs/132-pinning-audit/requirements.md:202`, `.specify/specs/132-pinning-audit/requirements.md:175`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:44`
- statement: `unreadable-carrier` finding 的 `line` / `identity` 取值、不可读目标所涉声明是否跳过后续判定、同一不可读路径的去重规则均未在需求层定义（FR-006 只规定带 path 与 reason 并退出 3）。
- evidence: `requirements.md:199` FR-006：「载体或目标不可读（OSError / UnicodeDecodeError）→ `unreadable-carrier`（带 path 与 reason）且退出码 3——不可读绝不报告为零 finding，findings 仍完整打印，退出 3 优先于退出 1」；`requirements.md:202` FR-009：「finding 形如 `{label, path, line, message, identity}`」未说不可读情形的 line / identity；`requirements.md:175` 不可读载体 / 不可读目标 Edge 同未定义；`checklists/requirements-quality-2026-12-18.md:44` CHK019 逐字：「`line` / `identity` 的取值（不可读载体与不可读目标是否一致）、不可读目标的声明是否跳过后续判定、同一不可读路径在多处被发现时的去重规则是否定义？」。
- propagation_surface: none

### r4-a1-F004 · MEDIUM · ambiguity
- id: r4-a1-F004
- severity: MEDIUM
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/requirements.md:198`, `.specify/specs/132-pinning-audit/requirements.md:173`, `.specify/specs/132-pinning-audit/requirements.md:200`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:41`
- statement: 同一声明块同时违反块内约束与邻接性规则时 `invalid-declaration` 是合并为一条还是两条，以及已被判 `invalid-declaration` 的声明是否仍参与主题分组 / locator / 预算判定，需求层均未定义。
- evidence: `requirements.md:198` FR-005：「任何违规（含未闭合块、块内空白行、未知键、重复键、空值、缺必填键、键间约束）MUST 合并为一条 `invalid-declaration` finding（消息列出全部违规）；声明块紧接着的命名标题（最近的非空非注释行的标题文本）必须等于 `site` 的标题且声明所在载体路径等于 `site` 路径，否则同样记 `invalid-declaration`」——合并枚举未含邻接性，且未说被拒声明的后续参与；`requirements.md:173`（声明邻近性）与 `requirements.md:200` FR-007 未补；`checklists/requirements-quality-2026-12-18.md:41` CHK016（`[Conflict, Ambiguity, FR-005, FR-007]`）逐字提出同一问题。
- propagation_surface: none

### r4-a1-F005 · LOW · inconsistency
- id: r4-a1-F005
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/requirements.md:341`, `.specify/specs/132-pinning-audit/requirements.md:207`, `.specify/specs/132-pinning-audit/requirements.md:343`, `.specify/specs/132-pinning-audit/requirements.md:224`
- statement: Shared Strings 表的 `Consumed by` 列漏列实际消费者——`STR-001` 未列 FR-011、`STR-003` 未列 FR-019，与同文件内的 `[[STR-NNN]]` 引用不一致。
- evidence: `requirements.md:341`「| `STR-001` | `scripts/python/pin-audit.py` | FR-003, FR-016, SC-001, SC-007 |」但 `requirements.md:207` FR-011 含「`consumers`（消费者为 [[STR-001]]）」；`requirements.md:343`「| `STR-003` | `source-shadows-runtime` | FR-004, FR-012, SC-002 |」但 `requirements.md:224` FR-019 含「[[STR-003]] 选边」。
- propagation_surface: none

### r4-a1-F006 · LOW · feature-linkage
- id: r4-a1-F006
- severity: LOW
- category: feature-linkage
- artifact: `.specify/features/132-pinning-audit.md:15`, `.specify/features/132-pinning-audit.md:6`, `.specify/features/120-pinning-methodology.md:81`, `.specify/features.md:140`
- statement: 132 详情 Overview 与 120 详情 Related Specifications 两处现行描述仍称 Feature 132 的注册行状态为 `Draft`，与唯一权威注册表的 `Planned`（及 132 详情 `**Status**: Planned`）不一致。
- evidence: `.specify/features.md:140` 132 行 Status 列为 `Planned`；`.specify/features/132-pinning-audit.md:6` `**Status**: Planned`；`.specify/features/132-pinning-audit.md:15`「Feature 132 stays a registered spec row (`Draft`) and Feature 120's status is held at `Ready for Review` (no regression)」；`.specify/features/120-pinning-methodology.md:81`「演化规格（spec 行 132，`Draft`；2026-12-18 clarify 绑定）」。注：`requirements.md:25`、`:255`、`:365` 与 `features/120-pinning-methodology.md:23` 的同值措辞属 clarify 时点 dated 记录，按 dated-record 规则未计入本 finding。
- propagation_surface: none

### r4-a1-F007 · LOW · inconsistency
- id: r4-a1-F007
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:97`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:63`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:81`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:13`
- statement: dated requirements-quality checklist 自述「其未勾选行原样留存」并按 append-only 写入独立 recheck 文件，但 CHK029 与 CHK038 两条未勾选行已被 repair-r1 就地改写并追加注记，且 `checklists/` 下不存在 recheck 文件。
- evidence: `checklists/requirements-quality-2026-12-18.md:97` 逐字：「本文件是本阶段新增的 dated 文件，其未勾选行原样留存，后续答复按技能规定的 append-only 形态写入新的 `recheck-<date>-<topic>.md`」；`:13` Note 同述 append-only；`:63` CHK029 句末含「（repair-r1：已一致，冲突消除）」；`:81` CHK038 句末含「（repair-r1：SC-009 已显式命名上述路径）」；`checklists/` 目录下仅 `requirements.md` 与 `requirements-quality-2026-12-18.md` 两文件。
- propagation_surface: none

### r4-a1-F008 · LOW · ambiguity
- id: r4-a1-F008
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/requirements.md:180`, `.specify/specs/132-pinning-audit/requirements.md:196`, `.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md:25`
- statement: Edge Case「`--workspace-root` 与默认工作区」的「`--workspace-root=` 形式合法」不带值占位符，无法判定其指 `--workspace-root=PATH` 赋值语法还是空值形态；若按字面空值读，则与同句「显式路径必须是已存在目录，否则退出 2」及 FR-003 的 `--workspace-root PATH` 声明相抵。
- evidence: `requirements.md:180` 逐字：「**`--workspace-root` 与默认工作区**：缺省取宿主引擎所在仓库根；显式路径必须是已存在目录，否则退出 2；`--workspace-root=` 形式合法；`--` 后的未声明选项同样退出 2」；`requirements.md:196` FR-003：「CLI 选项集合为 `--workspace-root PATH`…显式值必须是已存在目录」；`checklists/requirements-quality-2026-12-18.md:25` CHK006 逐字含「`--workspace-root=` 空值形态」。
- propagation_surface: none

### r4-a1-F009 · MEDIUM · coverage-gap
- id: r4-a1-F009
- severity: MEDIUM
- category: coverage-gap
- artifact: `.specify/specs/132-pinning-audit/requirements.md:321`, `.specify/specs/132-pinning-audit/requirements.md:225`, `.specify/specs/132-pinning-audit/requirements.md:322`
- statement: SC-009 的允许差异集在内文只枚举三个来源（plan EAS 具名成员 ∪ 本特性 spec 子树 ∪ 120 详情绑定注记），未列本线必改的 `.specify/features.md` 与 `.specify/features/132-pinning-audit.md`；二者是否被 `plan.md` § Expected Artifact Set 覆盖需跨读域核对，本包未裁决（cross-domain）。
- evidence: `requirements.md:321` SC-009：「允许差异集 = `plan.md` § Expected Artifact Set 的具名成员（按被编辑源与依赖映射派生或由守卫钉住）∪ 本特性规格子树 `.specify/specs/132-pinning-audit/` 路径前缀下的全部文件…∪ `.specify/features/120-pinning-methodology.md`（clarify 绑定注记）」；`requirements.md:225` FR-020 与 `requirements.md:322` SC-010 要求 `.specify/features.md` 132 行与 `.specify/features/132-pinning-audit.md` 落盘 / 更新。
- propagation_surface: `plan.md` § Expected Artifact Set（cross-domain，未裁决）
- cross-domain: 需核对 `plan.md` § Expected Artifact Set 的 46 成员是否具名包含 `.specify/features.md` 与 `.specify/features/132-pinning-audit.md`（本包读域外，未裁决）

## Checklist Accountability（H pass）

- 范围：`.specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md`（40 条全部未勾选）中带 `[Gap]` 标记的条目共 6 条（CHK007、CHK008、CHK019、CHK025、CHK034、CHK038）；`.specify/specs/132-pinning-audit/checklists/requirements.md` 全部已勾选、无 `[Gap]` 标记。
- 读数：`unchecked [Gap] = 6` = `raised-as-finding 3` + `covered-by 3` + `undispositioned 0`（待处置计数 = 0）。
- `CHK008 disposition: raised-as-finding r4-a1-F002`
- `CHK019 disposition: raised-as-finding r4-a1-F003`
- `CHK025 disposition: raised-as-finding r4-a1-F001`
- `CHK007 disposition: covered-by requirements.md § US1 Acceptance Scenario 3 + FR-009`（US1 AS3 已载「退出 2 且不输出读数」；checklist 原文「只在契约条款成文」的前提已过时，错误消息流向属实现细节）
- `CHK034 disposition: covered-by requirements.md § SC-006 + RS-012`（SC-006 给出 fresh-init 产物清单判据；RS-012 声明 `specify init` 为既有消费方、零改动；fixture 参数属 plan / 测试细节）
- `CHK038 disposition: covered-by requirements.md § SC-009`（SC-009 已显式命名 `checklists/`、`checkpoints/`、`journal.md`、`coverage-baseline.txt`、`test-evidence/` 与 120 详情绑定注记）

## Severity Summary

| severity | count | ids |
|----------|-------|-----|
| CRITICAL | 0 | — |
| HIGH | 0 | — |
| MEDIUM | 5 | r4-a1-F001, r4-a1-F002, r4-a1-F003, r4-a1-F004, r4-a1-F009 |
| LOW | 4 | r4-a1-F005, r4-a1-F006, r4-a1-F007, r4-a1-F008 |

未发现 CRITICAL/HIGH。

Total findings: 9（r4-a1-F001 … r4-a1-F009）· 无溢出项（< 50 上限）。
