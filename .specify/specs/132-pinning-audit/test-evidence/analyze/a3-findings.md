# analyze-a3 findings — 132-pinning-audit

- line: `132-pinning-audit`
- run: `r20261218T024023Z-132a`
- package: `analyze-a3` (executor_id `132-pinning-audit-analyze-a3`, role SDD Analysis Worker, read-only detection)
- round: 1
- flow_class: execution
- read domain: `.specify/specs/132-pinning-audit/contracts/`（4 份）· `.specify/specs/132-pinning-audit/tasks.md` · `.specify/specs/132-pinning-audit/coverage-baseline.txt` · `.specify/constitution.md`
- write surface: `.specify/specs/132-pinning-audit/test-evidence/analyze/a3-findings.md`（仅此文件；未修改任何其他文件、未提交 git）
- severity counts: CRITICAL 0 · HIGH 0 · MEDIUM 2 · LOW 4 · total 6
- anomaly line: `ANOMALY: (corrected-in-passing, non-blocking) 派发命令把 account-clause-coverage.py 的参数写作 --spec，但该工具 --help 只声明 --spec-dir 与位置 target；按唯一一致读法（工具 --help + tasks.md T002 同形命令）改用 --spec-dir .specify/specs/132-pinning-audit 运行（只读，未带 --freeze，exit 0），无待裁定事项。除此之外未发现异常。`
- harness: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/AGENTS.md`（符号链接 → `.specify/instructions.md`）

## Coverage Accounting

- 命令（实际运行）：`python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/132-pinning-audit`（未带 `--freeze`；exit 0）
  - 参数说明：派发简报写 `--spec`，工具 `--help` 声明的是 `--spec-dir SPEC_DIR`（或位置 `target`）；`tasks.md` T002 记录的命令同为 `--spec-dir .specify/specs/132-pinning-audit`。按该读法纠正后运行。
- verdict: `status: ok` · `0 error(s), 1 warning(s)` · exit 0
- lanes（逐字）:
  - `[clause-uncovered] pass (785) — 785 uncovered, 0 beyond the frozen baseline`
  - `[fr-uncovered] pass (0) — 20 of 20 FRs cited from citation groups`
  - `[clause-unparsable] fail (103) — 103 files yield no clause id under the owner's forms; 1 of them declare a positive form, which is parse doubt and is never read as zero-and-covered`
  - `[coverage-baseline-delta] pass (0) — baseline holds 785 names; 785 uncovered items are baseline-internal and do not block`
- `[fr-uncovered]` 读数：**pass (0) — 20 of 20 FRs cited from citation groups**（FR universe 20 / claimed 20 / uncovered 0；与 T002 的 "FR 20/20" 目标一致）。
- 其它读数：
  - `claimed clauses (this feature): 33`；`baseline: .specify/specs/132-pinning-audit/coverage-baseline.txt (785 names)`；`baseline-internal existing uncovered: 785`；`uncovered beyond baseline: 0`
  - `scanned 434 files: parsed 331 + named-unparseable 103 == 434`（= 冻结基线 `files: 430 (parsed 327 + named 103)` + 本特性 4 份契约）；`clause universe: 3400 distinct names over 331 parsed files`
  - `coverage-baseline.txt`: 787 行（2 行 header + 785 名），header `# frozen-from: .specify/specs/*/contracts/* excluding 132-pinning-audit ... base-sha: 0e22d9cd7175 | files: 430 (parsed 327 + named 103)`
- 说明：`[clause-unparsable] fail (103)` 是全语料口径的命名不可解析文件（md-none 等，baseline-internal），不落在本特性读域产物上，不产生 finding；整体 `status: ok` 未被阻断。

## Detection Passes Run

| Pass | 状态 | 结果 |
|------|------|------|
| A duplication | 已运行 | 1 条（a3-F004） |
| B ambiguity | 已运行 | 1 条（a3-F005）；术语漂移另见 a3-F002 |
| C underspecification | 已运行 | 无发现（引用组件与路径均存在；48 任务行、33/33 条款认领） |
| D constitution alignment | 已运行（constitution 在读域内） | 未发现冲突（IV Test-First/红先 T009；VII 门 GATE-3/GATE-4；XIV 引用纪律；XXI 脚本接口 C-11；XXV 委托保真 C-25；XXVI 忽略纪律与规格子树证据类） |
| E coverage gaps | 已运行 | 0 条零覆盖条款（33/33 绿点唯一认领，脚本复核）；1 条（a3-F006，任务行缺 FR 映射标记） |
| F inconsistency | 已运行 | 3 条（a3-F001、a3-F002、a3-F003） |
| G feature relevance/linkage | 未裁决 | 注册表（`.specify/features.md` / `.specify/features/<ID>.md`）在 a3 读域外（cross-domain，不据此判定） |
| H checklist pass | 不适用 | 读域不含 `checklists/`（按派发简报"若读域含 checklist"条件不运行） |
| I decision tension records | 未裁决 | 判定对象 `plan.md` 在 a3 读域外；仅作证据读数运行了 `validate-decision-tensions.py --spec .specify/specs/132-pinning-audit`（status ok，6 标签 pass(0)，3 record(s)，channel `value_domain=HIGH-or-0, high=0`），cross-domain，不据此出 finding |

### 确定性工具读数（只读，作为证据）

- `validate-tasks.py .specify/specs/132-pinning-audit/tasks.md` → `PASS ... 0 error(s), 0 warning(s)`，exit 0（48 任务行；含四项 green-point 归属检查）
- `validate-requirements.py .specify/specs/132-pinning-audit/requirements.md` → `status: ok`，`0 error(s), 0 warning(s)`，exit 0（369 lines / 30 definition rows；读域外，仅参考读数）
- `validate-checklist.py .specify/specs/132-pinning-audit/checklists/requirements-quality-2026-12-18.md` → `status: ok`，`0 error(s), 0 warning(s)`，exit 0（99 lines / 40 items / ratio 1.0；读域外，仅参考读数）
- `validate-decision-tensions.py --spec .specify/specs/132-pinning-audit` → `status: ok`，`0 error(s), 0 warning(s)`，exit 0（450 lines / 3 record(s)；读域外，仅参考读数）
- `pre-analyze-check.py --spec-dir .specify/specs/132-pinning-audit --repo .` → `stage=tasks decision=pass errors=0 advisories=129 waived=0`，exit 0（advisory 全为 missing-path——尚待创建产物——与 AP-01/AP-05 名称碰撞的 external-clause 提示）
- `clause_extract.py .specify/specs/132-pinning-audit/contracts/*.md` → 4 份契约均按 `md-bold-closed` 解析，条款数 9 / 11 / 6 / 7，合计 33
- `account-clause-coverage.py --spec-dir .specify/specs/132-pinning-audit` → 见 `## Coverage Accounting`

### 抽样与复核读数（检测抽样）

- 33 个条款定义于 4 份契约（declaration-and-emphasis C-01…C-09、audit-entry C-10…C-20、owner-and-sensors C-21…C-26、wiring-and-distribution C-27…C-33）；`tasks.md` `[green:]` 认领 33 次，逐条唯一、逐条与定义文件一致（0 误归；同契约内按条款序递增）。
- 4 份契约 header `**FR 覆盖**` 集合 == 各自条款 FR 注解并集（脚本复核 4/4 相等）。
- 契约可追溯性表 `| C-… |` 行 FR 列 == 该行所列条款注解并集：2 行不相等（见 a3-F003），其余全部相等。
- `tasks.md` § Premise Verification（2026-12-18）再测量全部一致：10 个源文件行数（496/642/422/154/44/38/73/94/86/110）、4 个既有守卫模块（1019/30、669/11、503/10、143/2）、锚点行（`plan.md:54/60`、`implement.md:44/52`、`test_pinning_owner_page.py:40/233/330`、`test_declaration_facts.py:67/464`）。
- 路径存在性：读域引用的 23 个仓内路径全部存在；`shared/declarations/facts/prompt-adherence-*.yaml` 恰 5 份；引擎 / 4 份 pinning 事实 / 5 个新守卫模块按预期不存在；commit `3ee961a17`、`9989095c9`、`2bdffee6a` 均可解析。
- C-18 固定缺席陈述与 T027 引用逐字符相同。
- 引用锚点存在性（存在性核对，不作内容判定）：`shared/workflow/acceptance-hardening.md`、`.specify/shared/workflow/acceptance-hardening.md`、`shared/definitions/script-interface-definitions.md`、`.specify/templates/verification-log-template.md`、`.specify/skills/internal/implement-feature/SKILL.md` 均存在。

## Findings

### a3-F001 · MEDIUM · inconsistency
- id: a3-F001
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md:13`; `.specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md:21`; `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:17`
- statement: 同一谓词「`kind: emphasis` 声明的主 `site` 不在 `sites` 内」被分派到两个 finding 标签面——C-02 把它列为字段约束（其违反落入 C-13 的 `invalid-declaration`「语法/字段/邻接性」触发面），C-06 与 C-13 又明文要求记 `emphasis-incomplete`，两处均未声明优先级，与 C-13 要求的「每个标签恰一组条件，不重叠、不遗漏」相悖。
- evidence:
  - `declaration-and-emphasis.contract.md:13`（C-02）: "`kind: emphasis` MUST 携带 `sites`（以 `|` 分隔且 ≥2 项、无空项、主 `site` MUST 属于 `sites`）"
  - `declaration-and-emphasis.contract.md:21`（C-06）: "`sites` 列出的站点无 pin 声明、同一组内第二条及以后的 emphasis 声明、或主 `site` 不在 `sites` 内 MUST 记 `emphasis-incomplete`（锚点为相关 emphasis 声明）"
  - `audit-entry.contract.md:17`（C-13）: "10 个标签各自的触发条件与锚点 MUST 与 `data-model.md` E-6 一致（每个标签恰一组条件，不重叠、不遗漏）：`invalid-declaration`（语法/字段/邻接性，一块一条，消息列全部违规）… `emphasis-incomplete`（列出站点无声明 / 第二条 emphasis / 主 site 越出 sites）"
- propagation_surface: `tasks.md T019/T023/T004 → scripts/python/pin-audit.py 的 finding 发射与 tests/contract/test_pin_audit_engine.py 标签矩阵断言`
- cross-domain: `.specify/specs/132-pinning-audit/data-model.md` E-6（标签条件矩阵 owner）在 a3 读域外——该矩阵是否已给出标签优先级/非重叠裁定未在此裁决。

### a3-F002 · MEDIUM · inconsistency
- id: a3-F002
- severity: MEDIUM
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:19`; `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:27`; `.specify/specs/132-pinning-audit/tasks.md:202`; `.specify/specs/132-pinning-audit/tasks.md:203`
- statement: 同一份「5 条不可观测面」清单在审计读数 JSON 顶层键与事实字段名之间拼写不一致（`not_observable` vs `non_observable`），且 C-18 句中只写 `non_observable` 未指明它指读数键名还是事实字段名，构成跨条款术语漂移。
- evidence:
  - `audit-entry.contract.md:19`（C-14，读数键）: "`not_observable`（5 条）"
  - `audit-entry.contract.md:27`（C-18）: "读数 MUST 恒携带 [[STR-004]] 事实声明的 5 条 `non_observable`"
  - `audit-entry.contract.md:31`（C-20，事实字段）: "`rule` / `families` / `instruction_surface` / `exclusions` / `non_observable` 键 … `non_observable` 恰 5 条"
  - `tasks.md:202`（T026）: "JSON top-level keys `workspace_root` / `families` / `scanned` / `declarations` / `findings` / `budget` / `exceptions` / `unreadable` / `not_observable` / `exit_scope`"
  - `tasks.md:203`（T027）: "always carry the 5 `non_observable` strings from the fact"
- propagation_surface: `tasks.md T026/T027 → scripts/python/pin-audit.py 的 JSON 顶层键与 tests/contract/test_pin_audit_engine.py 键名断言`
- cross-domain: `data-model.md` E-4/E-6 是否分别固定了读数键 `not_observable` 与事实字段 `non_observable` 两种拼写未在此裁决。

### a3-F003 · LOW · inconsistency
- id: a3-F003
- severity: LOW
- category: inconsistency
- artifact: `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:39`; `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:40`
- statement: `audit-entry.contract.md` 可追溯性表的行级 FR 列与所列条款的 FR 注解并集不一致：第 39 行漏 FR-014（C-14 注解含 FR-014），第 40 行漏 FR-009（C-18 注解含 FR-009）。
- evidence:
  - `audit-entry.contract.md:39`: "| C-13 / C-14 / C-15 / C-16 | FR-006, FR-009, FR-011 | 标签矩阵 / JSON 键 / 排序 / 双跑一致 / 四态退出码 fixture |"；同行所列 C-14（`:19`）注解为 "(FR-009, FR-014)"，并集应为 FR-006/FR-009/FR-011/FR-014
  - `audit-entry.contract.md:40`: "| C-17 / C-18 / C-19 | FR-003, FR-002, FR-014 | 树哈希不变 / socket-blocked 探针 / 缺席陈述与 5 条不可观测面断言 |"；同行所列 C-18（`:27`）注解为 "(FR-009, FR-014)"，并集应为 FR-002/FR-003/FR-009/FR-014
  - 其余 3 份契约的全部 `| C-` 追踪行与该行条款注解并集一一相等（脚本复核）
- propagation_surface: `none`
- note: 条款正文、契约 header `**FR 覆盖**` 与 `tasks.md` `[green:]` 认领不受影响；覆盖记账工具的 FR 覆盖读数为 20/20。

### a3-F004 · LOW · duplication
- id: a3-F004
- severity: LOW
- category: duplication
- artifact: `.specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md:17`; `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:31`; `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md:15`; `.specify/specs/132-pinning-audit/contracts/wiring-and-distribution.contract.md:11`
- statement: 四份声明事实的启动校验与结构约束以 MUST 在多个契约条款中近重复重述：闭集成员集等于引擎发射表 + 缺失/损坏/失配退出 2 同时出现在 C-04 与 C-20；扫描面 mapping 结构（`rule`/`families`/`instruction_surface`/`exclusions` ≥3/`non_observable` 恰 5）同时出现在 C-12、C-20 与 C-27。
- evidence:
  - `declaration-and-emphasis.contract.md:17`（C-04）: "引擎启动时 MUST 通过 `scripts/python/declaration_reader.py` 读取三份 closed-set 事实并校验其成员集等于引擎的可发出条件表（`KINDS` / `FORMS` / `LABELS`）… 任何事实缺失、损坏、结构不合或成员集失配 MUST 为输入错误（退出 2，不输出读数）"
  - `audit-entry.contract.md:31`（C-20）: "审计启动时 MUST 校验四份事实：closed-set 事实的 `statement` 为列表且成员集等于引擎可发出条件表（[[STR-005]] 2 值 / [[STR-006]] 2 值 / [[STR-007]] 10 值）；[[STR-004]] 的 `statement` 为 mapping 且含 `rule` / `families` / `instruction_surface` / `exclusions` / `non_observable` 键，`rule` 为 [[STR-003]]，`families` 非空且每项带 `name` / `source` / `runtime`，`exclusions` 至少 3 条，`non_observable` 恰 5 条。任何缺失、不可解析、结构不合或失配 MUST 以退出 2 结束且不输出读数。"
  - `audit-entry.contract.md:15`（C-12）: "事实的 `rule` 非 [[STR-003]]、`families` 为空、族行缺 `name` / `source` / `runtime`、缺 `instruction_surface` 或 `non_observable` 非恰 5 条 MUST 退出 2。"
  - `wiring-and-distribution.contract.md:11`（C-27）: "值域为 [[STR-005]] 2 值 / [[STR-006]] 2 值 / [[STR-007]] 10 标签 / [[STR-004]] mapping（`rule` = [[STR-003]]、3 族、`instruction_surface` = `.specify/instructions.md`、≥3 条 `exclusions`、恰 5 条 `non_observable`）"
  - 契约自述分工边界（`audit-entry.contract.md:7`）: "它不规定声明键约束与强调组判据（归 `declaration-and-emphasis.contract.md`），不规定 owner 页语义（归 `owner-and-sensors.contract.md`）。"
- propagation_surface: `tasks.md T018/T019/T021/T025/T028 → scripts/python/pin-audit.py 启动校验与 tests/contract/test_pin_audit_engine.py 断言须同时满足多处重述`
- note: 当前各重述一致、无冲突；按 pass A「近重复需求，标记较低质量副本待整合」，建议收敛为单一 owner、其余以指针引用。

### a3-F005 · LOW · ambiguity
- id: a3-F005
- severity: LOW
- category: ambiguity
- artifact: `.specify/specs/132-pinning-audit/tasks.md:148`; `.specify/specs/132-pinning-audit/tasks.md:162`; `.specify/specs/132-pinning-audit/tasks.md:20`; `.specify/specs/132-pinning-audit/contracts/owner-and-sensors.contract.md:15`
- statement: 「109 载体」（英文 "109 carriers"）既可读作「109 个载体」的计数，也可读作「特性 109 的载体集合」；读域内实际列举的是 7 个文件（1 owner + 1 引擎 + 5 事实），但没有任何一处写出「7」。
- evidence:
  - `owner-and-sensors.contract.md:15`（C-23）: "变更集 MUST NOT 修改 `shared/definitions/prompt-adherence-definitions.md`、`scripts/python/prompt-adherence.py` 或 5 份 `shared/declarations/facts/prompt-adherence-*.yaml`（字节差为零）"
  - `owner-and-sensors.contract.md:28`: "109 owner / 引擎 / 5 事实基线字节差为零"
  - `tasks.md:148`（T001）: "sha256 baselines of the 109 carriers (`shared/definitions/prompt-adherence-definitions.md`, `scripts/python/prompt-adherence.py`, five `shared/declarations/facts/prompt-adherence-*.yaml`)"
  - `tasks.md:162`（T006）: "two-sensor boundary with 109 carriers zero byte diff (see `shared/definitions/prompt-adherence-definitions.md`, see `scripts/python/prompt-adherence.py`, see `shared/declarations/facts/prompt-adherence-layers.yaml`)"
  - `tasks.md:221`（T034）: "confirm 109 carriers (see `shared/definitions/prompt-adherence-definitions.md`, see `scripts/python/prompt-adherence.py`, five `prompt-adherence-*.yaml` facts) byte-identical to the T001 sha256 baseline"
  - 盘面事实：`shared/declarations/facts/prompt-adherence-*.yaml` 恰 5 份，清单合计 7 文件。
- propagation_surface: `tasks.md T001/T006/T034 → sha256 基线快照与 tests/contract/test_pin_audit_owner.py 的载体集合断言`

### a3-F006 · LOW · coverage-gap
- id: a3-F006
- severity: LOW
- category: coverage-gap
- artifact: `.specify/specs/132-pinning-audit/tasks.md:277`
- statement: 48 条任务行中仅 T048（Completion Gate 终态复验）缺少本文件其余 47 行统一携带的 `承载 FR-…` 需求映射标记，是本文件唯一未声明 FR 归属的任务行。
- evidence:
  - `tasks.md:277`: "- [ ] T048 [blockedBy: T046,T047] Completion Gate final re-validation: run GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/132-pinning-audit/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings"
  - 其余 47 行（T001–T047）均以 "— 承载 FR-…" 结尾；`grep -c "承载 FR" tasks.md` = 47 / 48 行；`validate-tasks.py` 仍 PASS（0 error / 0 warning）——非结构校验口径错误。
- propagation_surface: `none`
- note: T048 语义上服务于 GATE-1…GATE-5（其对应 FR 未在本行显式标注）。

## Severity Summary

- CRITICAL: 0
- HIGH: 0
- MEDIUM: 2 — a3-F001, a3-F002
- LOW: 4 — a3-F003, a3-F004, a3-F005, a3-F006
- Total: 6

**未发现 CRITICAL/HIGH。** 本包仅做检测（不做验证波）；severity 已按 propagation_surface 规则派生（`none` 行封顶 MEDIUM，本包 `none` 行均为 LOW）。
