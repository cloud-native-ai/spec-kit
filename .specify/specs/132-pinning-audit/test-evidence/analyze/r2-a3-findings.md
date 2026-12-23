# analyze-r2-a3 findings — 132-pinning-audit

- line: 132-pinning-audit
- run: r20261218T024023Z-132a
- package: analyze-r2-a3（executor_id: `132-pinning-audit-analyze-r2-a3`）
- round: 2（全量重跑；独立检测，未参考 round 1 findings 文件）
- flow_class: execution
- read domain: `.specify/specs/132-pinning-audit/contracts/`, `.specify/specs/132-pinning-audit/tasks.md`, `.specify/specs/132-pinning-audit/coverage-baseline.txt`, `.specify/constitution.md`
- write surface: `.specify/specs/132-pinning-audit/test-evidence/analyze/r2-a3-findings.md`
- harness: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/AGENTS.md`（symlink → `.specify/instructions.md`）
- severity counts: CRITICAL=0 · HIGH=2 · MEDIUM=3 · LOW=3（total 8）
- anomaly: 未发现异常

## Coverage Accounting

只读运行（未带 `--freeze`）：

`python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/132-pinning-audit` → exit 0

verdict: `status: ok`（`0 error(s), 1 warning(s)`）

- `claimed clauses (this feature): 33`；`FR universe: 20`；`FR claimed: 20`；`FR uncovered: 0`；`uncovered beyond baseline: 0`
- `[fr-uncovered] pass (0) — 20 of 20 FRs cited from citation groups`
- `[clause-uncovered] pass (785) — 785 uncovered, 0 beyond the frozen baseline`
- `[coverage-baseline-delta] pass (0) — baseline holds 785 names; 785 uncovered items are baseline-internal and do not block`
- `[clause-unparsable] fail (103) — 103 files yield no clause id under the owner's forms; 1 of them declare a positive form, which is parse doubt and is never read as zero-and-covered`（语料级既有 named-unparseable，不在 132 的 4 份 contract 内）
- `baseline: .specify/specs/132-pinning-audit/coverage-baseline.txt (785 names)`；`scanned 434 files: parsed 331 + named-unparseable 103 == 434 [relational sentinel OK]`
- `companion (must be non-empty on a green run): claimed clauses 33, scanned files 434, clause universe 3400, FR universe 20`

基线文件读数（读域内）：`coverage-baseline.txt` 共 787 行 = 2 行 header + 785 条 name；`LC_ALL=C sort -c` 通过、无重复行、无空行、含 0 条 `132-pinning-audit` 子句条目；header 声明 `files: 430 (parsed 327 + named 103)` 与活体扫描差恰为 132 的 4 份 contract 文件（434−4=430；331−4=327）。

## Findings

### r2-a3-F001 · HIGH · inconsistency
- id: r2-a3-F001
- severity: HIGH
- category: inconsistency
- artifact: `contracts/declaration-and-emphasis.contract.md:11`, `contracts/declaration-and-emphasis.contract.md:15`, `contracts/audit-entry.contract.md:17`, `tasks.md:195`, `tasks.md:196`
- statement: 对同一情形（声明块的 `site` 标题在目标文件中缺失或重复出现），C-01 的邻接性条款与 C-03 的 locator 解析条款把同一谓词归类到两个不同标签（`invalid-declaration` 对 `stale-pin`），而 C-13 要求十个标签的触发条件「不重叠、不遗漏」；契约未规定两条判定的先后或优先级。
- evidence: C-01（`declaration-and-emphasis.contract.md:11`）：「最近的非空非注释行必须是该标题（标题文本相等）且声明所在载体路径 MUST 等于 site 路径，否则同样记 `invalid-declaration`（不误报 `stale-pin`）」；C-03（`declaration-and-emphasis.contract.md:15`）：「目标文件 MUST 存在（文件而非目录）且标题文本（行首 `#` 运行与一个空格之后逐字相等）在目标文件中恰出现一次。站点 locator 不可解析 → `stale-pin`」；C-13（`audit-entry.contract.md:17`）：「10 个标签各自的触发条件与锚点 MUST 与 `data-model.md` E-6 一致（每个标签恰一组条件，不重叠、不遗漏）」。当 `site` 标题在目标文件出现 0 次时，C-03 判 locator 不可解析 → `stale-pin`，而 C-01 的「最近的非空非注释行必须是该标题」同时不成立 → `invalid-declaration` 且「不误报 `stale-pin`」，两条互相排斥；T019（`tasks.md:195`）与 T020（`tasks.md:196`）分别按 C-01/C-03 各自实现。全文检索四份 contract 无此二判定的 precedence 陈述（仅有 C-16 的「3 优先于 1」退出码优先级）。
- propagation_surface: `scripts/python/pin-audit.py` 标签发射（T019/T020）与 `tests/contract/test_pin_audit_engine.py` 标签矩阵 fixture（T004）

### r2-a3-F002 · HIGH · inconsistency
- id: r2-a3-F002
- severity: HIGH
- category: inconsistency
- artifact: `contracts/owner-and-sensors.contract.md:19`, `tasks.md:251`, `tasks.md:23`, `tasks.md:39-88`
- statement: T042 的范围闭包分类流程把规格子树允许类枚举为三个证据路径（`test-evidence/`、`notes/`、`coverage-baseline.txt`）且不包含 `.specify/features/120-pinning-methodology.md`，与 C-25 及 DoD-6 的允许差异集（`.specify/specs/132-pinning-audit/` 路径前缀下全部文件 ∪ EAS 具名成员 ∪ 120 文件）不一致；按 T042 字面执行，`requirements.md`、`checklists/*` 等规格子树文件会被判为 violation，与 T042 自身的 `assert violation count 0` 冲突。
- evidence: C-25（`owner-and-sensors.contract.md:19`）：「变更集 MUST ⊆ `requirements.md` SC-009 的允许差异集（`plan.md` § Expected Artifact Set 具名成员 ∪ 本特性规格子树 `.specify/specs/132-pinning-audit/` 路径前缀下全部文件 ∪ `.specify/features/120-pinning-methodology.md`）」；DoD-6（`tasks.md:23`）同述「Expected Artifact Set 具名成员 ∪ `.specify/specs/132-pinning-audit/` 路径前缀下全部文件 ∪ `.specify/features/120-pinning-methodology.md`」；T042（`tasks.md:251`）：「classify every path as Expected Artifact Set member / spec-subtree evidence class (`.specify/specs/132-pinning-audit/test-evidence/`, `.specify/specs/132-pinning-audit/notes/`, `.specify/specs/132-pinning-audit/coverage-baseline.txt`) / violation; assert violation count 0」。Plan-Derived Coverage 表 46 条 expected-artifact 成员（`tasks.md:39-86`）不含 `requirements.md`、`checklists/`、`journal.md`、`checkpoints/` 与 `.specify/features/120-pinning-methodology.md`（仅第 45–46 行为 `.specify/features/132-pinning-audit.md` 与 `.specify/features.md`）；这些规格子树路径在 feature base `3ee961a17` 之后均已改动，故在 T042 的三分类下只能落入 violation。
- propagation_surface: T042 范围闭包审计输出（`test-evidence/scope-closure.txt`、`verification.md` § Scope readings）及其 `assert violation count 0` 断言

### r2-a3-F003 · MEDIUM · underspecification
- id: r2-a3-F003
- severity: MEDIUM
- category: underspecification
- artifact: `contracts/declaration-and-emphasis.contract.md:27`, `contracts/audit-entry.contract.md:17`, `contracts/audit-entry.contract.md:19`, `tasks.md:201`
- statement: 当 `.specify/instructions.md` 在不同 `## ` 节各含 inline pin 声明时，C-09 只以「声明行之前最近一条 `## ` 节」定义每个声明的上限比较，而 C-14/C-13 要求每载体只有一个 `budget` 读数与至多一条 `budget-exceeded`；契约未规定以哪条声明、哪一节决定该载体的唯一读数。
- evidence: C-09（`declaration-and-emphasis.contract.md:27`）：「`instruction` 面 MUST 取声明行之前最近一条 `## ` 节，在该节内解析既有节字节上限 [[STR-008]] 的 `N B` 上限并与节 UTF-8 字节数比较（缺上限 / 无节 / 不可读 → `not-evaluable`）」；C-14（`audit-entry.contract.md:19`）：「`budget`（`path` / `kind` / `reading`）」；C-13（`audit-entry.contract.md:17`）：「`budget-exceeded`（超预算无 exception，每载体一条）」。T025（`tasks.md:201`）复述为「instruction surface takes nearest prior `## ` section and compares its UTF-8 bytes to the `N B` cap (no section / no cap / unreadable → `not-evaluable`)」，同样未定义多节/多声明时的载体级归并规则。
- propagation_surface: `scripts/python/pin-audit.py` 预算判定（T025）与 `tests/contract/test_pin_audit_engine.py` 预算 fixture（T004/T029）

### r2-a3-F004 · MEDIUM · underspecification
- id: r2-a3-F004
- severity: MEDIUM
- category: underspecification
- artifact: `contracts/declaration-and-emphasis.contract.md:11`, `contracts/declaration-and-emphasis.contract.md:15`, `contracts/audit-entry.contract.md:19`, `tasks.md:195`, `tasks.md:198`
- statement: 契约规定了语法/字段/邻接性违规块的 `invalid-declaration` 上报，但未规定该无效声明块是否仍出现在 `declarations` 输出、是否参与主题分组、强调组、second-owner、double-inline-conflict 与预算计数；只有不可读目标带有显式的「跳过该声明后续判定」规则。
- evidence: C-01（`declaration-and-emphasis.contract.md:11`）：「**一块恰一条** `invalid-declaration` finding，消息 MUST 列出该块的全部违规。」（未附任何后续判定豁免）；C-03（`declaration-and-emphasis.contract.md:15`）：「不可读目标同时进入 `unreadable` 清单并跳过该声明后续判定。」（仅此一处显式 skip 规则）；C-14（`audit-entry.contract.md:19`）：「`declarations`（每项 `path` / `line` / `site` / `kind` / `form`）」——缺必填键的无效块无 `site`/`kind`/`form` 可填，是否列出未定义。T019（`tasks.md:195`）与 T022（`tasks.md:198`）据此实现，均未给归并规则。
- propagation_surface: `scripts/python/pin-audit.py` 声明清单 / 分组 / 预算（T019/T022/T023/T025）与 `tests/contract/test_pin_audit_engine.py` fixture（T004）

### r2-a3-F005 · MEDIUM · inconsistency
- id: r2-a3-F005
- severity: MEDIUM
- category: inconsistency
- artifact: `tasks.md:175-178`, `tasks.md:158`, `tasks.md:287`, `tasks.md:95`, `tasks.md:193`, `tasks.md:217`, `tasks.md:233`
- statement: T010–T013（四份事实创建，`[P] [US2]`）的行内依赖标签缺少 `[blockedBy: T009]`，与 Phase 2 声明「任何事实 / 引擎 / owner 文档 / 模板内容编辑（T010 起）MUST NOT 先于 T009 的红跑发生」及 Dependencies 的「US2 (Phase 3): 依赖 T009」不一致；同属 T009 之后的内容编辑任务 T030 / T035 均显式携带 `[blockedBy: T009]`。
- evidence: `tasks.md:158`：「**⚠️ CRITICAL**: 任何事实 / 引擎 / owner 文档 / 模板内容编辑（T010 起）MUST NOT 先于 T009 的红跑发生。」；`tasks.md:287`：「- **US2 (Phase 3)**: 依赖 T009；四份事实文件（T010–T013）可并行，随后 T014 登记 → T015 既有守卫扩展 → T016 验证」；`tasks.md:175-178`：T010–T013 行均为 `- [ ] T010 [P] [US2] ...` 至 `T013 [P] [US2]`，无 `[blockedBy: ...]` 段（对照 `tasks.md:193` T017 `[blockedBy: T009,T010,T011,T012,T013]`、`tasks.md:217` T030 `[blockedBy: T009]`、`tasks.md:233` T035 `[blockedBy: T009]`）；`tasks.md:95`：「显式依赖用带具体任务号的 blockedBy 标签」。`validate-tasks.py` 读数 PASS（0 error / 0 warning），缺口仅在依赖语义层面。
- propagation_surface: `implement` 阶段按 blockedBy 拓扑排序执行 T010–T013 的次序（T009 红跑前置约束）与 red-first 证据（T009）

### r2-a3-F006 · LOW · inconsistency
- id: r2-a3-F006
- severity: LOW
- category: inconsistency
- artifact: `contracts/audit-entry.contract.md:39`, `contracts/audit-entry.contract.md:40`, `contracts/audit-entry.contract.md:19`, `contracts/audit-entry.contract.md:27`
- statement: `audit-entry.contract.md` 可追溯性表的两行汇总省略了条款正文的 FR 标签：第 39 行（C-13/C-14/C-15/C-16）缺 FR-014（C-14 正文含 FR-014），第 40 行（C-17/C-18/C-19）缺 FR-009（C-18 正文含 FR-009）。
- evidence: 正文 `contracts/audit-entry.contract.md:19` C-14 行尾：「...。(FR-009, FR-014)」；`contracts/audit-entry.contract.md:27` C-18 行尾：「...`。(FR-009, FR-014)」；表行 `contracts/audit-entry.contract.md:39`：「| C-13 / C-14 / C-15 / C-16 | FR-006, FR-009, FR-011 | 标签矩阵 / JSON 键 / 排序 / 双跑一致 / 四态退出码 fixture |」；表行 `contracts/audit-entry.contract.md:40`：「| C-17 / C-18 / C-19 | FR-003, FR-002, FR-014 | 树哈希不变 / socket-blocked 探针 / 缺席陈述与 5 条不可观测面断言 |」。其余 3 份 contract 的汇总行与正文 FR 标签完全一致；同一文件 header 的 `**FR 覆盖**`（line 4）与正文标签一致。
- propagation_surface: none

### r2-a3-F007 · LOW · inconsistency
- id: r2-a3-F007
- severity: LOW
- category: inconsistency
- artifact: `tasks.md:179`, `tasks.md:202`, `tasks.md:249`, `contracts/wiring-and-distribution.contract.md:11`, `contracts/wiring-and-distribution.contract.md:19`, `contracts/audit-entry.contract.md:19`, `contracts/audit-entry.contract.md:23`
- statement: 三条认领了契约条款的任务行的 `承载 FR` 归属遗漏该条款正文的 FR 标签：T014 认领 C-27 只写 `承载 FR-011`（C-27 正文为 FR-011, FR-012）；T026 认领 C-14/C-15/C-16 只写 `承载 FR-009`（缺 C-14 的 FR-014 与 C-16 的 FR-006）；T040 认领 C-31 只写 `承载 FR-019`（缺 FR-010）。
- evidence: `contracts/wiring-and-distribution.contract.md:11` C-27 行尾「(FR-011, FR-012)」对 `tasks.md:179` T014 行尾「承载 FR-011 [green: contracts/wiring-and-distribution.contract.md#C-27]」；`contracts/audit-entry.contract.md:19` C-14「(FR-009, FR-014)」与 `:23` C-16「(FR-006, FR-009)」对 `tasks.md:202` T026 行尾「承载 FR-009 [green: contracts/audit-entry.contract.md#C-14] [green: ...#C-15] [green: ...#C-16]」；`contracts/wiring-and-distribution.contract.md:19` C-31「(FR-010, FR-019)」对 `tasks.md:249` T040 行尾「承载 FR-019 [green: contracts/wiring-and-distribution.contract.md#C-31]」。其余 21 条带 `[green:]` 的任务行其 `承载 FR` 集合与所认领条款正文 FR 集合逐字一致（个别行含超集）。聚合层 FR 覆盖不受影响（20/20 FR 均被至少一条任务 `承载` 引用，见 Coverage Accounting）。
- propagation_surface: none

### r2-a3-F008 · LOW · coverage-gap
- id: r2-a3-F008
- severity: LOW
- category: coverage-gap
- artifact: `tasks.md:277`
- statement: T048（Completion Gate 终态复验）是 48 条任务行中唯一不携带 `承载 FR-xxx` 归属的行，其余 47 行均携带至少一个 FR 归属。
- evidence: `tasks.md:277`：「- [ ] T048 [blockedBy: T046,T047] Completion Gate final re-validation: run GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/132-pinning-audit/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings」——行尾无「承载 FR-…」段；脚本核对 48 条任务行仅 T048 匹配 `承载` 缺失（其余 47 行均含）。T048 在 Plan-Derived Coverage 表中以 owning task 出现（行 10/11：`tasks.md:50-51`），故非源映射空缺，仅缺 FR 归属。
- propagation_surface: none

## Severity Summary

| Severity | Count | IDs |
|----------|-------|-----|
| CRITICAL | 0 | — |
| HIGH | 2 | r2-a3-F001, r2-a3-F002 |
| MEDIUM | 3 | r2-a3-F003, r2-a3-F004, r2-a3-F005 |
| LOW | 3 | r2-a3-F006, r2-a3-F007, r2-a3-F008 |

CRITICAL 计数为 0；HIGH 2 条（F001 / F002），按 propagation_surface 规则派生（非 `none`，见各条）。未发现 CRITICAL；不适用「未发现 CRITICAL/HIGH」声明。

## Detection Passes & Readings

- A duplication：读域内未发现超出 noise floor 的近重复需求；C-12 尾句与 C-20 对扫描面事实校验条件存在部分重叠，但各自条款边界清晰（扫描面解析 vs 四事实启动校验），按项目条款体例不计为 finding。
- B ambiguity：无模糊形容词与未解决占位符（`[green: contracts/<file>#<C-NN>]` 为 Format 节声明的模板占位符，属 do-not-flag）。
- C underspecification：F003、F004。
- D constitution alignment（constitution 在读域内，v1.23.0，I–XXVI）：未发现 conflicts。核对要点：Principle IV 测试先行由 T009/GATE-5 覆盖；Principle VII Workflow Gates 由 GATE-3/GATE-4 覆盖；Principle XIV One Source of Truth 由 C-21/C-27 的 owner 指向满足；Principle XVI Fast Fail / XXI Script Interface（C-11）/ XXIV 分类（skipped，无新 surface）/ XXV Commission Fidelity（C-25 逐字委托）/ XXVI Gitignore（写面在已跟踪 spec 子树内）均无冲突。
- E coverage gaps：F008；33/33 clauses 各恰认领一次、20/20 FR 在 contract 与 tasks 中均出现、46 条 expected-artifact + 2 条 affected-pinned-test 全部有 owning task、无表外 task id。T002/T003 不出现于该表但各自携带 `承载 FR-019` / `承载 FR-001`，不构成未映射任务。
- F inconsistency：F001（跨条款标签归类冲突）、F002（C-25 vs T042 允许差异集）、F005（T010–T013 缺 blockedBy: T009）、F006（可追溯性表 FR 遗漏）、F007（任务行 `承载 FR` 遗漏）。
- G feature linkage：**cross-domain**（`.specify/features.md` 与 `.specify/features/<ID>.md` 不在本包读域，未裁决）；读域内四份 contract 的 `**Feature**` 头与 `tasks.md:5` 命名一致（`132-pinning-audit` / Feature 132 Pinning Audit；Related Feature 120）。
- H checklist pass：不适用——`checklists/` 不在本包读域，未读取、未裁决。
- I decision tension records：**cross-domain**——判定对象 `plan.md` 不在本包读域，未裁决；只读工具读数：`python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/132-pinning-audit` → `status: ok`，六标签全部 `pass (0)`，`scanned: 450 lines, 3 record(s)`，`channel: value_domain=HIGH-or-0, high=0`。

### Deterministic tool readings（只读）

- `python3 .specify/scripts/python/validate-tasks.py .specify/specs/132-pinning-audit/tasks.md` → `PASS: ... 0 error(s), 0 warning(s)`（exit 0）
- `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --repo . --spec-dir .specify/specs/132-pinning-audit` → `stage=tasks decision=pass errors=0 advisories=129 waived=0`（summary: fr 20 / sc 10 / tasks 48 / clauses 33 / files 13）；advisories 均为任务阶段预期项（待创建路径、`AP-01…AP-05` 外部命名空间引用）
- `python3 .specify/scripts/python/clause_extract.py .specify/specs/132-pinning-audit/contracts/*.md` → 4 文件 33 clauses（audit-entry 11 / declaration-and-emphasis 9 / owner-and-sensors 6 / wiring-and-distribution 7），C-01…C-33 连续无缺号
- 自校验抽样：48 条任务行 `T001…T048` 连续、单行；`[green:]` 33 个条款各认领恰一次且同契约内按条款序递增；48 行 Plan-Derived Coverage 表 `#` 1…48 连续（46 expected-artifact + 2 affected-pinned-test）；blockedBy 目标全部可解析；`coverage-baseline.txt` 785 name 有序无重。

### Cross-domain notes（不作判定依据，未裁决）

- 合同正文对 `data-model.md`（E-1…E-11）、`requirements.md`（SC-008/SC-009、FR 语义）、`plan.md`（Expected Artifact Set 46 成员、Mirror Obligations）与 `[[STR-000]]` 事实的引用均在读域外，本包未打开这些文件核对其内容。
- C-14 的 `budget.kind` 值域（`skills` / `instruction` / `templates` / `shared`？）在本读域内未定义，可能由 `data-model.md` E-7/E-8 拥有（cross-domain，未裁决）。
- `families` 输出在 instruction 面被扫描时是否含 `instruction` 族名，本读域内（C-12/C-14/C-27）未定义，可能由扫描面事实或 data-model 拥有（cross-domain，未裁决）。
- do-not-flag 命中：`tasks.md:373` 已记录既有基线红项（`test_pinning_distribution.py` 两测），按 do-not-flag 不报告；`constitution.md` 中历史 Sync Impact Report 的 Follow-up TODO 属 dated record，不报告。

