# Analyze a2 findings — 128-requirements-sc-acceptance (round 1)

- line: `128-requirements-sc-acceptance` / run: `r20261216T075252Z-128a` / package: `analyze-a2`
- date: 2026-12-16
- read domain: `plan.md`, `data-model.md`, `quickstart.md`, `feature-ref.md`, `research.md`
- mode: read-only, detection only (no validation wave in this package)

## Findings summary

| Severity | Count |
|----------|-------|
| CRITICAL (C) | 0 |
| HIGH (H) | 0 |
| MEDIUM (M) | 2 |
| LOW (L) | 3 |

## Findings

### a2-F001

- **id**: `a2-F001`
- **severity**: MEDIUM
- **category**: inconsistency (F)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/quickstart.md:84-88`（Scenario 4 step 1；cross-ref `plan.md:204`, `plan.md:269`, `data-model.md:130`）
- **statement**: Scenario 4 的镜像重生成命令序列缺 `--write --only scripts`，而本特性修改 `scripts/python/validate-requirements.py`，其镜像对 `scripts → .specify/scripts`（strict）是 Expected Artifact Set 成员并受逐字节一致义务约束；按该步骤执行后紧接着的 `sync-mirrors.py --check` 会在 scripts 对看到未刷新镜像（失败或新漂移），Step 1 的镜像复现路径不自洽。
- **evidence**:
  - `quickstart.md:84-88` 仅包含 `--write --only templates` / `--only shared` / `--only skills/internal` / `--only skills/external` 四条写命令，随后一条全量 `--check`；无 `scripts`。
  - `plan.md:269` Mirror Obligations 登记 `scripts/python/validate-requirements.py` → `.specify/scripts/python/validate-requirements.py`（pair `scripts → .specify/scripts`，strict）。
  - `plan.md:204` EAS 成员 `.specify/scripts/python/validate-requirements.py`（feature-delivery, modify）。
  - `data-model.md:130` I-7：所有被改框架源的镜像经 `sync-mirrors.py` 逐字节一致，no hand-edited mirror。
  - 可复算：`grep -n -- '--only' .specify/specs/128-requirements-sc-acceptance/quickstart.md` 无 `scripts`。
- **propagation_surface**: plan → implementation / verification（SC-005 镜像零漂移证据路径；implement 阶段按 quickstart 复跑会漏 scripts 对镜像）

### a2-F002

- **id**: `a2-F002`
- **severity**: MEDIUM
- **category**: inconsistency (F)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/plan.md:269`（Mirror Obligations 表 scripts 行 Verify 列；对照 `plan.md:268`）
- **statement**: scripts 行的 Verify 单元格仅写「同上」，按位置继承上一行 skills/external 的验证命令（`--write --only skills/external` 后 `--check --only skills/external`），对 `scripts → .specify/scripts` 对不成立；plan 与 quickstart 全文都没有给出 scripts 对对应的 `--write --only scripts` / `--check --only scripts` 命令，跨对「同上」引用失效。
- **evidence**:
  - `plan.md:268` Verify：``--write --only skills/external`` 后 ``--check --only skills/external`` 无新增漂移；`cmp` 一致。
  - `plan.md:269` Verify：「同上；strict 不允许镜像侧多余文件」（该行 Source/Mirror 为 `scripts/python/validate-requirements.py` / pair `scripts → .specify/scripts`，strict）。
  - 可复算：在 `plan.md` 与 `quickstart.md` 中检索 `--only scripts` 命中 0 次。
  - 与 a2-F001 同根：scripts 对的镜像写/验命令在两份 plan-owned 制品中均未落地。
- **propagation_surface**: plan → implementation / tasks（镜像验证步骤与 strict 对漂移判定的执行依据）

### a2-F003

- **id**: `a2-F003`
- **severity**: LOW
- **category**: inconsistency (F)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/quickstart.md:107`（Teardown；对照 `quickstart.md:84-88`）
- **statement**: Teardown 断言 "Scenarios 0–5 are read-only or operate on temporary fixture copies"，但 Scenario 4 step 1 的 `sync-mirrors.py --write` 系列命令原地改写仓库内框架镜像制品（既非只读，也非临时 fixture 副本）；同句后半「no command creates state outside the declared expected artifact set or the evidence directory」成立，前半的分类表述与 Scenario 4 实际行为不符。
- **evidence**:
  - `quickstart.md:107` 原文 "Scenarios 0–5 are read-only or operate on temporary fixture copies; no command creates state outside the declared expected artifact set or the evidence directory."
  - `quickstart.md:84-88` 含四条 `sync-mirrors.py --write --only ...` 命令。
  - `plan.md:186-206` EAS 将对应镜像列为 feature-delivery 制品成员（仓库内文件，非临时副本）。
- **propagation_surface**: none（叙述性 teardown 描述，不影响执行步骤；按 surface=none 上限不超过 MEDIUM）

### a2-F004

- **id**: `a2-F004`
- **severity**: LOW
- **category**: underspecification (C) / coverage-gap (E)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/quickstart.md:91-95`（Scenario 4 step 2；对照 `plan.md:244-247`, `plan.md:403`）
- **statement**: Scenario 4 step 2 自称运行 "the affected contract suites"，但给出的命令只列 4 个新契约模块，遗漏 plan.md 登记为 pinned-test modify 的 4 个重钉测试模块（`test_expected_artifact_set_contract.py`、`test_requirements_checker.py`、`test_checker_form.py`、`test_expression_gate_wiring.py`）；照该命令复跑无法覆盖受钉测试重钉与受影响套件，SC-001/SC-005 的「受影响套件」复验路径不完整。
- **evidence**:
  - `quickstart.md:94` 命令仅含 `test_requirements_sections_contract.py`、`test_sc_acceptance_gate_contract.py`、`test_tech_agnostic_exception_contract.py`、`test_requirements_sc_scope_contract.py` 四个新模块。
  - `plan.md:244-247` pinned-test 4 行登记的正是上述 4 个受影响既有模块。
  - `plan.md:403` Affected entries: "4 test files（`test_expected_artifact_set_contract.py`、`test_requirements_checker.py`、`test_checker_form.py`、`test_expression_gate_wiring.py`）"。
  - `plan.md:35` Testing：implement 阶段以红先/绿后跑 4 个新契约模块与受影响套件。
- **propagation_surface**: quickstart → verification evidence（SC-001 / SC-005 的受钉测试复验路径）

### a2-F005

- **id**: `a2-F005`
- **severity**: LOW
- **category**: ambiguity (B)
- **artifact**: `.specify/specs/128-requirements-sc-acceptance/plan.md:39`（Constraints）与 `.specify/specs/128-requirements-sc-acceptance/data-model.md:132`（I-9）；对照 `plan.md:173`, `plan.md:185`
- **statement**: Constraints 与 I-9 写「既有 `.specify/specs/` 目录 … MUST NOT 改写 / existing `.specify/specs/` directories are never rewritten」，未限定为「其他已存在的既有 spec 目录」，字面上与本特性 EAS 将 `.specify/specs/128-requirements-sc-acceptance/requirements.md`（modify）与 `checklists/requirements.md`（modify）列为变更集成员相冲突。意图可由 EAS 消歧（应指本特性目录之外的既有 spec 目录），但约束文本本身欠限定。
- **evidence**:
  - `plan.md:39`："既有 `.specify/specs/` 目录与仓内既有脏文件 MUST NOT 改写"。
  - `data-model.md:132` I-9："existing `.specify/specs/` directories are never rewritten"。
  - `plan.md:173` EAS：`.specify/specs/128-requirements-sc-acceptance/requirements.md`，category standard-spec-stage，action **modify**。
  - `plan.md:185` EAS：`.specify/specs/128-requirements-sc-acceptance/checklists/requirements.md`，action **modify**。
- **propagation_surface**: plan → tasks / implementation（SC-007 变更集归类与范围闭合判定）

## Coverage & consistency notes (no finding)

- Expected Artifact Set 77 成员与分类分解核对一致：standard-spec-stage 13 / feature-delivery 58 / pinned-test 4 / lifecycle-target 2（逐行计数 171-249）。
- 条款计数一致：4 contracts × (9+6+9+10) = 34；`feature-ref.md` FR 22/22、SC 10/10，34 条条款全部至少被 1 条 FR 引用，无未映射条款。
- 结构与计数一致：research M-1…M-12 / D-1…D-8 / R-1…R-3（plan:461）；data-model E-1…E-10 / V-1…V-5 / I-1…I-9（plan:462）；Constitution Check 26 行编号 I–XXVI 连续且 26/26 Pass。
- Decision Tensions：`## Decision Tensions` 位于 `## Constitution Check` 与 `## Project Structure` 之间（plan.md:42/81/129），T-001…T-004 编号唯一递增，字段（decision / antithesis / binding_constraints pole_a+pole_b / discriminating_evidence / expected_sacrifice / revision_trigger）齐全非空。
- Mirror Obligations 中 templates/shared/skills-internal 行的「同上」均指同对相邻行，合法（除 a2-F002 的 scripts 行外）。
- Fact Impact Sweep 内部行数/文件数算术核对一致（F9: 43 行/9 文件；F10: 19 行/15 文件；F9b: 36 行/36 文件；F5b/F7/F7b 命中与 pin 对应）。
- quickstart Scenario 0 读数与 plan（22 FR/10 SC → 32 definition rows）、research M-10（366 行 / 32 definition rows / 3 shared strings；30/0；flow_class=execution）一致；Scenario 1–5 均带 premise 列表并点名 post-implementation 契约测试。
- 本域内未发现宪法冲突（26 行均为 Pass）、未发现重复定义/未定义引用/内部计数矛盾；0 条 CRITICAL/HIGH 发现。

## Cross-domain references（未作域外判定）

- `feature-ref.md` 与 `.specify/features/128-requirements-sc-acceptance.md` / `.specify/features.md` 的 registry 一致性、contracts 条款正文、`requirements.md` 的 FR/SC/Assumptions 原文、`test-evidence/*` 读数与 `test_*.py` 行号均属域外文件，本包未读取、未以其作判定依据。
