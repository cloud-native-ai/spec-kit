# Tasks: Analyze Report Persistence（分析报告持久化）

**Requirement ID**: 126
**Requirement Key**: 126-analyze-report-persistence
**Related Feature**: 126 Analyze Report Persistence（分析报告持久化）
**Input**: Design documents from `.specify/specs/126-analyze-report-persistence/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (5 files, 33 clauses C-01…C-33), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `41e9763f9`（Expected Artifact Set standard：35 成员；Mirror Obligations 8 source rows + 1 no-mirror row；Fact Impact Sweep affected 0 / 9 fact entries）；feature base `3152eaa21`；stage base `403894c53`

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md`）要求 Write or update tests BEFORE implementing new behavior；本特性交付可执行行为（只读确定性检查器 `scripts/python/analyze-report-check.py` + pytest 契约/结构守卫）与结构契约（owner 页 / analyze 技能与模板 / driver / docs 接线），不属 template-only 豁免；测试形态为守卫模块 `tests/contract/test_analyze_report_persistence.py`（经唯一入口 `scripts/bash/run-tests.sh` 运行，先红后绿）；红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T004），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理派发，故无 dispatch/settle 区间读数）。

**Organization**: 任务按用户故事分组；每个故事按 doc-feature 形态推进：author-section（owner 规则正文 / 脚本 / 接线）→ mirror-parity（既有生成器扇出并核对）→ guard-verify（守卫面转绿）→ refresh-verify（终态复采）。结构守卫模块与其红跑在 Foundational 落地并阻塞全部内容编辑；共享守卫模块先红，各故事行认领自己的绿点。

## Definition of Done (DoD)

- DoD-1: 持久化契约唯一 owner 页 `shared/definitions/analyze-report-definitions.md`（+ `.specify/shared/definitions/analyze-report-definitions.md` 镜像）承载全部规则正文；`analyze-reports/` 目录种类已登记 `shared/definitions/framework-map.md` Feature specs 行；消费面只含路径/锚点指针
- DoD-2: 只读确定性检查器 `scripts/python/analyze-report-check.py`（+ 镜像）实现 `--spec-dir/--round/--repo/--json`、退出码 0/1/2、verdict `match`/`stale`/`missing-digest`/`invalid`，标准库、零写盘、无网络
- DoD-3: 守卫模块 `tests/contract/test_analyze_report_persistence.py` 覆盖 FR-020 (a)–(e)、FR-021 检查器接口与结构断言；经唯一入口 `scripts/bash/run-tests.sh` 先红后绿
- DoD-4: analyze 消费面接线完成且既有守卫不削弱：7 个 analyze 面陈旧 `--spec <spec-dir>` 清零为 `--spec-dir <spec-dir>`、driver 文案指向最新 `round-NN/` 持久化 `report.md` 与 `findings.jsonl`、docs 表述对齐、既有 `test_clause_coverage.py` `--spec` 子串断言不改写
- DoD-5: 框架源经 `sync-mirrors.py` / `regen-command-copies.py` / `specify init` 分发，镜像 byte-identical、per-tool 副本同步，fresh init 收到 owner 页/检查器/技能/模板
- DoD-6: 范围闭合（比较单元 = `git diff --name-only 3152eaa21..HEAD` ∪ 未忽略工作树变更；变更集 ⊆ 允许差异集 = `plan.md` § Expected Artifact Set 具名成员（守卫字面钉）∪ `.specify/specs/126-analyze-report-persistence/` 路径族 ∪ Wrap-up 记账记录族（`.specify/exec-quant/records/`、`.specify/feedback/`、`.specify/retention/closeout/`、`.specify/session/`）∪ 本线 observer 实例路径（`.qoder/agents/sdd-observer-126-*`、`.specify/agents/instances/sdd-observer-126-*`）（C-33，含 `tasks.md`/`checklists/**`/`checkpoints/**` 与证据落点）；`efficiency-model.md` 预算规则与既有 spec 目录零改动；不采纳 segmented-run 每阶段边界全量基线回归），registry 两载体同步，`verification.md` 逐 SC 证据收口

**DoD Status**: pending

## Completion Gate

- GATE-1: Targeted + related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_analyze_report_persistence.py tests/contract/test_clause_coverage.py tests/contract/test_expression_compatibility.py tests/contract/test_sdd_loop_driver_wrapup_accounting.py tests/contract/test_validation_carrier_contract.py tests/contract/test_objective_analysis_gate.py tests/contract/test_confirmation_gates_sweep.py tests/contract/test_decision_governance_contracts.py tests/contract/test_mirror_parity_suite.py tests/contract/test_registry_completeness.py` and the `comm -13` name-level diff against the implement-entry frozen baseline is empty (baseline path/flag/comparison form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs)
- GATE-2: Every mirror obligation from plan.md is verified byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` shows no NEW drift against the pre-edit baseline and `cmp` exits 0 for each touched source/mirror pair, and `python3 scripts/python/regen-command-copies.py --check` exits 0
- GATE-3: No `[ ]` or `[>]` task rows remain — check: `grep -cE '^- \[[ >]\]' .specify/specs/126-analyze-report-persistence/tasks.md` returns 0
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/126-analyze-report-persistence/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row, emitted because this feature claims red-first; over `.specify/specs/126-analyze-report-persistence/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/126-analyze-report-persistence/verification.md` exits 0 (each `## Red-run record — ` block carries each of the five keys exactly once, no key outside a labeled block, at least one block); (B) `grep -cE '^red_run_exit_code=' .specify/specs/126-analyze-report-persistence/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/126-analyze-report-persistence/verification.md`; (C) `grep -cE '^red_run_failing_count=' .specify/specs/126-analyze-report-persistence/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/126-analyze-report-persistence/verification.md`; (D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/126-analyze-report-persistence/verification.md` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' .specify/specs/126-analyze-report-persistence/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/126-analyze-report-persistence/verification.md`; then RUN→READ: confirm the names/count agreement and that every red-first claim cites a label that exists and covers the same test set; condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 条目（affected: 1 — F-10 `tests/contract/test_stage_class_wiring.py` analyze 剥离字节钉重测量；余 4 条零命中、5 条 coincidental）+ `### Expected Artifact Set` 的 36 成员（守卫字面钉）+ 126 spec 路径族 + Wrap-up 记账记录族 + 本线 observer 实例路径（非 EAS 允许类一行；C-33 允许差异集覆盖）；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/126-analyze-report-persistence/plan.md` | verify | T001 | plan-stage artifact landed; baseline and allowed-delta derive from it |
| 2 | expected-artifact | `.specify/specs/126-analyze-report-persistence/research.md` | verify | T001 | Q1–Q9 / M-01…M-10 / C-D1…C-D5 design input; re-measured at generation time |
| 3 | expected-artifact | `.specify/specs/126-analyze-report-persistence/data-model.md` | verify | T003, T005, T008, T012 | E-1…E-14 / I-01…I-18 / V-01…V-16 drive fixture and checker assertions |
| 4 | expected-artifact | `.specify/specs/126-analyze-report-persistence/quickstart.md` | verify | T025 | S-1…S-4 scenario re-run writes notes/quickstart-run.md |
| 5 | expected-artifact | `.specify/specs/126-analyze-report-persistence/contracts/persistence-carrier.contract.md` | verify | T005, T006 | C-01…C-06 green-point partition |
| 6 | expected-artifact | `.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md` | verify | T008, T009, T010 | C-07…C-15 green-point partition |
| 7 | expected-artifact | `.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md` | verify | T012, T013 | C-16…C-20 green-point partition |
| 8 | expected-artifact | `.specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md` | verify | T015, T016, T017, T019, T020, T021, T022, T023 | C-21…C-27 green-point partition |
| 9 | expected-artifact | `.specify/specs/126-analyze-report-persistence/contracts/guard-and-boundary.contract.md` | verify | T003, T024, T026, T027, T028, T029 | C-28…C-33 green-point partition |
| 10 | expected-artifact | `.specify/specs/126-analyze-report-persistence/feature-ref.md` | verify | T015, T029 | delivery roots / mirror mapping / FR→clause and SC→evidence mapping |
| 11 | expected-artifact | `.specify/specs/126-analyze-report-persistence/verification.md` | produce | T004, T024, T030, T031, T032 | red-run record, boundary/scope readings, SC status lines, smoke record, gate readings |
| 12 | expected-artifact | `.specify/specs/126-analyze-report-persistence/requirements.md` | update | T028 | only if verbatim re-check fails; otherwise read-only |
| 13 | expected-artifact | `shared/definitions/analyze-report-definitions.md` | produce | T005, T006, T008, T009, T010, T012, T015 | single persistence-contract owner page |
| 14 | expected-artifact | `.specify/shared/definitions/analyze-report-definitions.md` | produce | T022 | mirror generated by `sync-mirrors.py --write` |
| 15 | expected-artifact | `scripts/python/analyze-report-check.py` | produce | T013 | read-only deterministic checker (`--spec-dir/--round/--repo/--json`) |
| 16 | expected-artifact | `.specify/scripts/python/analyze-report-check.py` | produce | T022 | mirror generated by `sync-mirrors.py --write` (scripts pair strict) |
| 17 | expected-artifact | `skills/internal/analyze-artifacts/SKILL.md` | update | T016, T017, T019 | pointers + read-only alignment + `--spec-dir <spec-dir>` |
| 18 | expected-artifact | `.specify/skills/internal/analyze-artifacts/SKILL.md` | update | T020, T022 | mirror generated by `sync-mirrors.py --write` |
| 19 | expected-artifact | `skills/internal/analyze-artifacts/references/validation-and-report.md` | update | T016, T017 | §6 read-only alignment + report persistence pointer |
| 20 | expected-artifact | `.specify/skills/internal/analyze-artifacts/references/validation-and-report.md` | update | T020, T022 | mirror generated by `sync-mirrors.py --write` |
| 21 | expected-artifact | `templates/commands/analyze.md` | update | T016, T019 | output pointer + `--spec-dir <spec-dir>`; preserve pinned literals |
| 22 | expected-artifact | `.claude/commands/speckit.analyze.md` | update | T020, T022 | per-tool copy generated by `regen-command-copies.py` |
| 23 | expected-artifact | `.github/prompts/speckit.analyze.prompt.md` | update | T020, T022 | per-tool copy generated by `regen-command-copies.py` (4th copy, C-D1) |
| 24 | expected-artifact | `.qoder/commands/speckit.analyze.md` | update | T020, T022 | per-tool copy generated by `regen-command-copies.py` |
| 25 | expected-artifact | `.opencode/command/speckit.analyze.md` | update | T020, T022 | per-tool copy generated by `regen-command-copies.py` |
| 26 | expected-artifact | `skills/external/sdd-loop-driver/references/stage-prompts.md` | update | T021 | analyze U4 artifact check points at latest `round-NN/` report/ledger |
| 27 | expected-artifact | `.specify/skills/sdd-loop-driver/references/stage-prompts.md` | update | T022 | mirror generated by `sync-mirrors.py --write` |
| 28 | expected-artifact | `skills/external/sdd-loop-driver/references/dispatch-recipes.md` | update | T021 | analyze gate points at latest `round-NN/` report/ledger |
| 29 | expected-artifact | `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md` | update | T022 | mirror generated by `sync-mirrors.py --write` |
| 30 | expected-artifact | `docs/reference/commands/analyze.md` | update | T016 | read-only wording aligned to owner; preserve Readers/Reading scenario |
| 31 | expected-artifact | `shared/definitions/framework-map.md` | update | T015 | Feature specs row registers `analyze-reports/` directory kind (directory-governance §3) |
| 32 | expected-artifact | `.specify/shared/definitions/framework-map.md` | update | T022 | mirror generated by `sync-mirrors.py --write` |
| 33 | expected-artifact | `tests/contract/test_analyze_report_persistence.py` | produce | T003 | new guard module (FR-020 min set + FR-021 checker CLI + structure) |
| 34 | expected-artifact | `.specify/features/126-analyze-report-persistence.md` | update | T030 | feature detail synced with implementation facts |
| 35 | expected-artifact | `.specify/features.md` | update | T030 | 126 row synced with implementation facts |
| 36 | expected-artifact | `tests/contract/test_stage_class_wiring.py` | execute re-pin | T033 | affected pinned guard (F-10): analyze `BASELINE_SHA256` re-measured for 126 US5 intended analyze template body change |
| 37 | affected-pinned-test | `tests/contract/test_stage_class_wiring.py` | execute re-pin | T033 | analyze stripped-body byte pin re-measured (`--spec`→`--spec-dir` interface fix; F-10) |
| 38 | allowed-delta-non-EAS (class) | ① `.specify/specs/126-analyze-report-persistence/` 路径族（例：`test-evidence/`, `notes/`, `checkpoints/`, `coverage-baseline.txt`；非穷举）；② Wrap-up 记账记录族（`.specify/exec-quant/records/`、`.specify/feedback/`、`.specify/retention/closeout/`、`.specify/session/`）；③ 本线 observer 实例路径（`.qoder/agents/sdd-observer-126-*`、`.specify/agents/instances/sdd-observer-126-*`） | produce | T001, T002, T004, T007, T011, T014, T018, T020, T022, T023, T025, T026, T027, T028, T029, T030, T031, T032, T033 | non-EAS allowed-delta classes; C-33 allows the whole families (spec family incl. `tasks.md`/`checklists/**`/`checkpoints/**`; Wrap-up records per FR-004; observer instance paths); examples only, not a closed enumeration |

- **Fact Impact Sweep**: `affected: 1`（10 条事实类：F-1/F-3/F-5/F-6 零命中；F-2/F-4/F-7/F-8/F-9 仅 coincidental 命中且断言不改动；F-10 affected — `tests/contract/test_stage_class_wiring.py` analyze 剥离字节钉重测量，已由行 36/37 认领）。
- **Action 词表**: `produce` / `update` / `execute re-pin` 按模板；`verify` 用于 plan 阶段（`41e9763f9`）已落盘、implement 只消费或复验的成员（与 125 先例同形的窄扩展）。

## Format

`- [ ] TNNN [P?] [USn?] description with file path`，单行；`[green: contracts/<file>#<C-NN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用带具体任务号的 blockedBy 标签（括号形态归模板 § Format）；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有 pytest + 本地 git CLI），故无 Environment Prerequisites 节。

## Premise Verification (generation-time measurements, 2026-12-16)

```text
$ grep -cE '^- \*\*FR-[0-9]{3}\*\*:' .specify/specs/126-analyze-report-persistence/requirements.md
23
$ grep -cE '^- \*\*SC-[0-9]{3}\*\*:' .specify/specs/126-analyze-report-persistence/requirements.md
10
$ for f in .specify/specs/126-analyze-report-persistence/contracts/*.md; do printf '%s: ' "$f"; grep -cE '^- \*\*C-[0-9]{2}\*\*' "$f"; done
.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md: 5
.specify/specs/126-analyze-report-persistence/contracts/guard-and-boundary.contract.md: 6
.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md: 9
.specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md: 7
.specify/specs/126-analyze-report-persistence/contracts/persistence-carrier.contract.md: 6
$ grep -rlE 'account-clause-coverage\.py --spec ' skills/internal/analyze-artifacts/SKILL.md templates/commands/analyze.md .claude/commands/speckit.analyze.md .github/prompts/speckit.analyze.prompt.md .qoder/commands/speckit.analyze.md .opencode/command/speckit.analyze.md .specify/skills/internal/analyze-artifacts/SKILL.md | wc -l
7
# naive trap form: grepping the whole spec dir also matches requirements/plan mentions of the stale form (documentation of the defect), so the count is scoped to the 7 analyze face files; lines=7 files=7 on that scope.
$ python3 .specify/scripts/python/account-clause-coverage.py --spec .specify/specs/125-gitignore-discipline
rc=2; stderr: error: unrecognized option: --spec
$ python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/125-gitignore-discipline
rc=1 (125's own accounting verdict; first line `spec-dir: .specify/specs/125-gitignore-discipline`; parameter parsing accepted — not exit 2)
$ python3 scripts/python/sync-mirrors.py --check  # rc 0 (baseline 2026-12-16; shared == .specify/shared/ 140 files byte-identical; six projection checks ok)
$ python3 scripts/python/regen-command-copies.py --check  # rc 0: OK: all per-tool command copies match the source templates.
$ grep -n 'strictly read-only on artifacts\|sanctioned exception\|findings JSONL\|account-clause-coverage.py --spec' skills/internal/analyze-artifacts/SKILL.md
21:The skill is **strictly read-only on artifacts**: it modifies no artifact. (The single
22:sanctioned exception is the wrap-up engine entries — Run Determination / Exec Quant /
34:  `MEDIUM`/`LOW` round-1 finding as a **residue row** in the findings JSONL — `status` plus a
55:- **Bounded worker output**: a worker returns findings as structured records only (id / category / claim / severity / locations / evidence) in the findings JSONL; narrative duplicated from the artifacts does not belong in worker output.
110:python3 .specify/scripts/python/account-clause-coverage.py --spec <spec-dir>
$ grep -n 'No file writes' skills/internal/analyze-artifacts/references/validation-and-report.md
76:Output a Markdown report. **No file writes.**
$ grep -n 'account-clause-coverage.py --spec\|no artifact writes\|read-only \*\*on artifacts\*\*\|sanctioned bookkeeping exception' templates/commands/analyze.md
50:`/speckit.analyze` performs a strictly read-only cross-artifact consistency and quality analysis ... read-only **on artifacts**; the single sanctioned exception is the Wrap-up bookkeeping entries defined by the skill's read-only clause ...
54:- **Inputs**: ... The fixed coverage step runs `scripts/python/account-clause-coverage.py --spec <spec-dir>` read-only (never `--freeze`) ...
55:- **Outputs**: one compact findings report, no artifact writes — the Wrap-up's engine entries (Run Determination / Exec Quant / Feedback Record) are the single sanctioned bookkeeping exception — ...
$ grep -n 'findings 报告正文' skills/external/sdd-loop-driver/references/stage-prompts.md skills/external/sdd-loop-driver/references/dispatch-recipes.md
skills/external/sdd-loop-driver/references/stage-prompts.md:92: ... analyze 阶段 → findings 报告正文输出于本次阶段日志——只读命令不产新提交，哨兵 + 报告正文即产物 ...
skills/external/sdd-loop-driver/references/dispatch-recipes.md:199:  - **analyze 门**：产物 = findings 报告正文（只读命令，不产新提交）；门判据 = 报告中 CRITICAL/HIGH 发现为零或已处置。
$ grep -n 'Strictly read-only' docs/reference/commands/analyze.md
74:- **Strictly read-only** — does not modify any files
$ grep -n '^| Feature specs ' shared/definitions/framework-map.md
63:| Feature specs | `.specify/specs/<ID>-<slug>/` | requirements / plan / tasks / verification per feature; a split parent MAY hold `slices/<slice-dir>/` ... |
$ grep -n '^\*\*Total Features\*\*' .specify/features.md; grep -cE '^\| [0-9]{3} \|' .specify/features.md
7:**Total Features**: 121
121
$ git rev-parse --short HEAD  # 403894c53 (stage base); feature base 3152eaa21
$ git status --porcelain  # empty at generation start
```

- 既有守卫钉值（2026-12-16 实测，`research.md` M-07）：`tests/contract/test_clause_coverage.py:1061–1083`（`--spec-dir` 保持 `--spec` 子串与无 `--freeze` 断言）；`tests/contract/test_expression_compatibility.py:754–760`（`SKILL.md` 保留 `strictly read-only on artifacts` / `wrap-up engine entries`；`templates/commands/analyze.md` 保留 `read-only **on artifacts**` / `Wrap-up bookkeeping entries`）；`tests/contract/test_sdd_loop_driver_wrapup_accounting.py:99–106`（`templates/commands/analyze.md` 不含 `no file writes`，必须保留 `no artifact writes` / `sanctioned bookkeeping exception` / `read-only **on artifacts**`）；`tests/contract/test_validation_carrier_contract.py` 与 `tests/contract/test_objective_analysis_gate.py`（`validation-and-report.md` 验证波/报告/节文字钉值）；`tests/contract/test_confirmation_gates_sweep.py:76`；`tests/contract/test_decision_governance_contracts.py:590–616`；`tests/contract/test_registry_completeness.py:50–53`。

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 证据落点、编辑前冻结基线与条款覆盖基线就绪；Setup 行的写目标互不相交。

- [x] T001 [P] Create `.specify/specs/126-analyze-report-persistence/notes/` and record pre-edit baseline measurements in `.specify/specs/126-analyze-report-persistence/notes/pre-change-measurements.md`: re-derive counts (`grep -cE '^- \*\*FR-[0-9]{3}\*\*:'` → 23; `grep -cE '^- \*\*SC-[0-9]{3}\*\*:'` → 10; per-contract clause counts 5+6+9+7+6 = 33), the 7 analyze-face stale `--spec <spec-dir>` files (source skill, mirror, command template, 4 per-tool copies; naive whole-spec-dir grep also matches defect documentation), anchor lines in `skills/internal/analyze-artifacts/SKILL.md` (:21/:34/:55/:110), `skills/internal/analyze-artifacts/references/validation-and-report.md` (:76), `templates/commands/analyze.md` (:50/:54/:55), `skills/external/sdd-loop-driver/references/stage-prompts.md` (:92), `skills/external/sdd-loop-driver/references/dispatch-recipes.md` (:36–48/:199), `docs/reference/commands/analyze.md` (:74), `shared/definitions/framework-map.md` Feature specs row (:63), engine CLI facts (`--spec` rc=2 vs `--spec-dir` accepted), `python3 scripts/python/sync-mirrors.py --check` (rc 0) and `python3 scripts/python/regen-command-copies.py --check` (rc 0), and the pinned guard literals in `tests/contract/test_clause_coverage.py`, `tests/contract/test_expression_compatibility.py`, `tests/contract/test_sdd_loop_driver_wrapup_accounting.py`, `tests/contract/test_validation_carrier_contract.py`, `tests/contract/test_objective_analysis_gate.py`, `tests/contract/test_confirmation_gates_sweep.py`, `tests/contract/test_decision_governance_contracts.py`, `tests/contract/test_registry_completeness.py`; record each command + full output + 2026-12-16 date; failure-name baseline path / capture flag / comparison form stay owned by `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated) — 承载 FR-023；验证：file exists with commands, outputs and 2026-12-16 date
- [x] T002 Freeze clause coverage baseline `.specify/specs/126-analyze-report-persistence/coverage-baseline.txt`: `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/126-analyze-report-persistence --freeze > .specify/specs/126-analyze-report-persistence/coverage-baseline.txt` (read-only engine; corpus excludes this spec), then run accounting `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/126-analyze-report-persistence` and write claimed / clause-uncovered / FR-lane readings into `.specify/specs/126-analyze-report-persistence/test-evidence/coverage-accounting.txt` — 承载 FR-023；验证：freeze rc 0 and accounting records both readings (claim-time reading, not a gate verdict)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 结构守卫模块与其红跑是一切内容编辑的阻塞前提（先红后绿；守卫对尚未存在的 owner 页、检查器、接线修改判红）。

**⚠️ CRITICAL**: 任何实现或内容编辑（T005 起）MUST NOT 先于 T004 的红跑发生。

- [x] T003 Author guard module `tests/contract/test_analyze_report_persistence.py`: deterministic, no-network fixtures in `tmp_path` exercising the persistence carrier, two-round ledger derivation and `scripts/python/analyze-report-check.py`; FR-020 (a)–(e) red/green cases — (a) report + JSONL ledger real files with minimal required fields parseable, report main-table ID set == ledger ID set, zero-finding round four files (0-line ledger, empty digest entries, `verdict: "zero-findings"` + `passes_run` + `sampling`), (b) two-round fixture: carried finding reuses same ID / no renumber / not listed as New, new finding gets new category-prefixed ID, C/H-only residue rows equal previous-round open MEDIUM/LOW set, prior-round closed rows (`fixed`/`rejected`) retained in round N+1 as `status: "carried"` with unchanged disposition, carried `fixed` row's digest entry matches the authoritative-round entry verbatim, rerun delta derivation (New / Carried over / Resolved = `fixed` + digest `match`; Resolved persists across later rounds; retained `rejected` row excluded from all three buckets; stale carried `fixed` not Resolved; no-authority branch: prior-round `fixed` row without any fixed+match round counts Carried over, carries the most recent `fixed`-declaration entry as `unverified`, and a new valid+`match` entry supplied this round makes this round the first authoritative round; re-anchor: a new valid+`match` entry supersedes the old authoritative round and restores Resolved; three buckets disjoint: a new `fixed`+`match` ID counts only as New), previous-round directory bytes unchanged, (c) digest locus `path:line` + after-text match passes, missing file / line drift / changed text / contradictory sha256 → `stale`, missing digest → `missing-digest` not fixed, malformed entry (missing key / malformed locus / non-positive line / sha256 not 64 lowercase hex) → `invalid`, carried entry differing from the authoritative entry without re-anchor → `invalid`, no-authority branch per C-11/C-18, (d) coverage command arg form accepted by engine (not exit 2) and stale `--spec <spec-dir>` count = 0 across the 7 analyze faces, read-only `tests/contract/test_clause_coverage.py` untouched, (e) owner single definition point count = 1 per FR-014 mechanical predicate and exclusion list with resolvable pointers, mirror/copy parity and fresh-init distribution assertions, driver pointer assertions, docs wording alignment, (f) C-33 EAS drift guard: parse the `plan.md` § Expected Artifact Set table member set and assert it equals the guard's embedded literal expected EAS member list (35 member path literals; adding/removing a table row goes red; assertion does not reference the allowed-delta definition itself — non-circular); FR-021 checker CLI probes (`--spec-dir/--round/--repo/--json` defaults, exit codes 0/1/2, `-h/--help` four labels, `--version`, unknown option exit 2, read-only); structural assertions on owner page / `shared/definitions/framework-map.md` / consumer surfaces pinned literals; `pytestmark = pytest.mark.contract`; CPython ≥3.8 stdlib only; MUST NOT modify or weaken existing tests — 承载 FR-013、FR-020、FR-021，[green: contracts/guard-and-boundary.contract.md#C-28]；验证：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_analyze_report_persistence.py` collects successfully (rc 0)
- [x] T004 [blockedBy: T003] Red run before any implementation or content edit: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_analyze_report_persistence.py` on the tree where the owner page, checker script and wiring edits are still absent, capture command + full output + exit status once into `.specify/specs/126-analyze-report-persistence/test-evidence/red-first-2026-12-16.txt`; verify every failure reason is missing subject (never import/regex/fixture errors); write the five-key `## Red-run record — ` block per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary into `.specify/specs/126-analyze-report-persistence/verification.md` and the same run record into `.specify/specs/126-analyze-report-persistence/notes/red-first-evidence.md` pointing at the capture file — 承载 FR-020

---

## Phase 3: User Story 1 - analyze 报告与 JSONL ledger 成为 spec 目录下的一等持久化制品 (Priority: P1)

**Goal**: owner 页承载载体路径/轮次规则、四件固定文件、报告与 ledger 一致性、零 finding 显式结论与只读边界/证明时序；分析对象产物严格只读、获准写面清晰。

**Independent Test**: 守卫载体/零 finding/只读边界结构断言转绿；owner 页按确定性路径约定描述 `round-<NN>/{report.md,findings.jsonl,digest.json,round.json}` 与证明时序。

- [x] T005 [US1] [blockedBy: T004] Author carrier rules in the single owner page `shared/definitions/analyze-report-definitions.md`: bilingual ownership declaration naming the owned surfaces; carrier root `<spec-dir>/analyze-reports/` with independent `round-<NN>/` directories (two-digit zero-padded, first round `01`, new round = max existing + 1, four fixed-spelling files `report.md`/`findings.jsonl`/`digest.json`/`round.json`, prior rounds never overwritten/modified/deleted, no automatic cleanup cap, explicit error preserving original on existing/corrupt target); report.md contents (findings main table one row per finding, coverage/linkage/constitution summaries, systemic observations, metrics, rerun delta when prior round exists, zero-finding sampling evidence, main-table ID set == ledger ID set); findings.jsonl real JSON Lines ledger (one JSON object per line, zero-finding round exists with 0 lines, "findings JSONL" wording resolves to `round-<NN>/findings.jsonl`); zero-finding verdict persisted via `verdict: "zero-findings"` + `passes_run` + `sampling` in `round.json` and report (missing files never read as zero finding); avoid banned cross-file scan markers (`待决策项来源清单`/`批次呈现契约`/`批次记录契约` section titles, second Close-out owner forms, three-layer agent taxonomy markers) and zero new blocking confirmation-gate wording — 承载 FR-002、FR-003、FR-005、FR-007、FR-010、FR-011、FR-014，[green: contracts/persistence-carrier.contract.md#C-01] [green: contracts/persistence-carrier.contract.md#C-02] [green: contracts/persistence-carrier.contract.md#C-03] [green: contracts/persistence-carrier.contract.md#C-04]
- [x] T006 [US1] [blockedBy: T005] Author read-only boundary and proof-timing section in `shared/definitions/analyze-report-definitions.md`: analyze is strictly read-only on analysis artifacts (`requirements.md`, `plan.md`, `tasks.md`, `checklists/`, feature registry, `.specify/constitution.md`); sanctioned write surface limited to `<spec-dir>/analyze-reports/round-<NN>/` report/ledger/digest/round record plus existing Wrap-up bookkeeping (Run Determination / Exec Quant / Feedback Record); no new daemon/service or `.specify/` top-level runtime store (`runtime-store-layout` unchanged); validation-wave read-only proof (`git status --porcelain` unchanged) MUST pass before persistence writes and MUST NOT exclude declared paths or weaken read-only guarantees — 承载 FR-004，[green: contracts/persistence-carrier.contract.md#C-05] [green: contracts/persistence-carrier.contract.md#C-06]
- [x] T007 [US1] [blockedBy: T006] Verify US1: run `tests/contract/test_analyze_report_persistence.py` carrier / zero-finding / read-only boundary test subset via the unique entrance (read-only node-id selection) and record output in `.specify/specs/126-analyze-report-persistence/test-evidence/us1-guard-run.txt`; confirm SC-001/SC-004 fixture-structure assertions green — 承载 FR-002、FR-003、FR-004、FR-005

**Checkpoint**: US1 独立可验——载体路径/四件文件/零 finding/只读边界规则由 owner 页单一定义且守卫断言转绿。

---

## Phase 4: User Story 2 - stable finding IDs、dispositions 与跨轮次一致 (Priority: P1)

**Goal**: owner 页承载 stable ID 形态与唯一性、finding 最小字段与 locus 文法、disposition 封闭词表与理由、C/H-only residue 行、跨轮次 ID 沿用与 rerun delta、round.json 必填字段与增量持久化/保留。

**Independent Test**: 两轮 fixture 的 ID 沿用/新分配、residue 集合相等、delta 派生与 round.json 字段断言转绿；上一轮目录字节不变。

- [x] T008 [US2] [blockedBy: T004] Author ledger record rules in `shared/definitions/analyze-report-definitions.md`: stable finding ID `^[A-Z]-\d{2}$` (single uppercase category initial + two-digit zero-padded sequence, no scope letter prefix/number), unique within ledger, globally unique across rounds, never reused for another finding, never renumbered, new finding takes next free sequence, duplicate ID is dup-id validation failure; minimal required fields per ledger line (`id`, `category`, `severity` closed set `CRITICAL`/`HIGH`/`MEDIUM`/`LOW`, `claim`, `locations` ≥1 locus, `evidence`, `disposition`, `status` closed set `new`/`carried`/`residue`, `round` integer; conditional `reason` non-empty for `deferred`/`rejected` and all residue rows; C/H validation fields confirm/downgrade/reject + evidence_supported/evidence_not_supported); locus grammar `<repo-relative-path>:<1-based-line>` (path without newline, split on last colon, resolvable by deterministic tools); disposition closed set `open`/`fixed`/`deferred`/`rejected` with required reasons for `deferred`/`rejected` and digest requirement for `fixed` — 承载 FR-006、FR-007、FR-008、FR-011，[green: contracts/ledger-records.contract.md#C-07] [green: contracts/ledger-records.contract.md#C-08] [green: contracts/ledger-records.contract.md#C-09] [green: contracts/ledger-records.contract.md#C-10]
- [x] T009 [US2] [blockedBy: T008] Author cross-round rules in `shared/definitions/analyze-report-definitions.md`: round N+1 reads persisted prior-round ledger (never session memory); same finding reuses prior ID (`status` `carried` or `residue`), never re-created/renumbered/listed as New, same ID never reassigned, every prior-ledger ID appears in the new ledger (no silent deletion; false positives kept as `rejected` + reason); C/H-only round lists every prior open MEDIUM/LOW finding as residue row (same ID, `status: "residue"`, closed-set disposition, non-empty reason) with residue set set-equal to prior open MEDIUM/LOW, prose residue never gate input; prior-round closed rows (`fixed`/`rejected`) retained in round N+1 as `status: "carried"`, `round: N+1`, disposition unchanged (`rejected` keeps non-empty reason); authoritative round = first round declaring `fixed` + digest `match`; with an authoritative round the retained `fixed` row's round-N+1 `digest.json` entry is carried verbatim from it unless a new valid+`match` entry re-anchors this round as the new authoritative round; without an authoritative round the retained `fixed` row counts Carried over, carries the most recent `fixed`-declaration entry as `unverified` (if any; none required when missing-digest), and this round MAY supply a new structurally valid entry that on `match` becomes the first authoritative round; retained `rejected` row requires no digest entry; deterministic rerun delta derivation with disjoint buckets (New = first appearing this round, a new `fixed`+`match` ID counts only as New; Resolved = prior-round-existing ID with this-round `fixed` + digest `match`, or an authoritative-round carried row still `match` / re-anchor `match` — Resolved persists across later rounds; Carried over = present both rounds without valid `fixed` evidence and disposition not `rejected`; retained `rejected` rows excluded from all three buckets; missing/stale/invalid digest never counts as Resolved) — 承载 FR-008、FR-009，[green: contracts/ledger-records.contract.md#C-11] [green: contracts/ledger-records.contract.md#C-12] [green: contracts/ledger-records.contract.md#C-13]
- [x] T010 [US2] [blockedBy: T009] Author round record rules in `shared/definitions/analyze-report-definitions.md`: `<spec-dir>/analyze-reports/round-<NN>/round.json` required fields (`schema_version` 1, `round` matching directory, `recorded_at` ISO-8601 UTC, `mode` `full`|`c-h-only`, `verdict` `findings`|`zero-findings`, `scope`, `passes_run`, `sampling`, `touched_loci`, `reused_domains` entries `{path, sha256}`, `carried` entries `{id, disposition, reason}`); incremental round persists `touched_loci`/`reused_domains`/carried dispositions+reasons into that round's `round.json` (never chat-only); every round record permanently retrievable by path/round; new round never destroys/overwrites/modifies prior round directory, no automatic cleanup cap — 承载 FR-010，[green: contracts/ledger-records.contract.md#C-14] [green: contracts/ledger-records.contract.md#C-15]
- [x] T011 [US2] [blockedBy: T010] Verify US2: run `tests/contract/test_analyze_report_persistence.py` two-round ledger fixture subset via the unique entrance (read-only node-id selection) and record output in `.specify/specs/126-analyze-report-persistence/test-evidence/us2-guard-run.txt`; confirm ID continuity, residue-set equality, delta derivation and prior-round retention assertions green — 承载 FR-006、FR-008、FR-009、FR-010

**Checkpoint**: US2 独立可验——两轮 ledger 的 ID 沿用/新分配、C/H-only residue 与 delta 派生由 owner 页定义且守卫断言转绿。

---

## Phase 5: User Story 3 - finding→locus+after-text digest 与确定性核对 (Priority: P1)

**Goal**: owner 页承载 digest.json schema/after-text 语义/verdict 规则；只读确定性检查器 `scripts/python/analyze-report-check.py` 实现 CLI、退出码 0/1/2 与结构化 verdict。

**Independent Test**: match/stale/missing-digest/invalid 四态 fixture 与检查器退出码/CLI 探针转绿；缺 digest 的 `fixed` 不通过且不关闭门禁。

- [x] T012 [US3] [blockedBy: T004] Author digest and verdict rules in `shared/definitions/analyze-report-definitions.md`: `<spec-dir>/analyze-reports/round-<NN>/digest.json` schema `{"schema_version": 1, "round": <NN>, "entries": {"<ID>": {"locus": ..., "after_text": ..., "sha256": ...}}}` keyed by stable finding ID in same ID space as ledger; `locus` conforms to `<repo-relative-path>:<1-based-line>`; `after_text` = current line at locus after fix, line terminator stripped, whitespace preserved verbatim; `sha256` = lowercase hex SHA-256 of UTF-8 `after_text` bytes; verdict semantics for every `fixed` ledger ID (including prior-round `fixed` rows retained as `status: "carried"`): with an authoritative round the carried entry must equal the authoritative-round entry verbatim — differing entry → `invalid` unless it is structurally valid and verifies `match` on the current file, in which case this round re-anchors as the new authoritative round (old authority superseded, Resolved restored); without an authoritative round the carried entry is the most recent `fixed`-declaration entry marked `unverified` (not `match`), or this round supplies a new structurally valid entry that on `match` becomes the first authoritative round; missing entry → `missing-digest`; entry malformed (missing key / bad locus [malformed last-colon split, empty path, non-numeric or non-positive line] / sha256 not 64 lowercase hex) → `invalid`; valid locus but file missing / line out of range / current line differs / sha256 contradicts after_text → `stale`; all conditions true → `match`; only `match` counts as closure evidence, program exit code / structured output decides (never model judgement) — 承载 FR-011、FR-012、FR-013，[green: contracts/digest-and-checker.contract.md#C-16] [green: contracts/digest-and-checker.contract.md#C-17] [green: contracts/digest-and-checker.contract.md#C-18]
- [x] T013 [US3] [blockedBy: T012] Implement read-only deterministic checker `scripts/python/analyze-report-check.py`: stdlib Python ≥3.8, read-only, no network, no daemon; Script Interface Contract surface (`-h`/`--help` equal with `usage` / `options` / `side-effects` / `exit-codes` four labels, `--version` single line `<script-name> <framework-version>` read boundedly from `pyproject.toml`, unknown option/argument non-zero rejection exit 2); closed CLI options `--spec-dir <spec-dir>` (required) `[--round <NN>] [--repo <repo-root>] [--json]`; default `--round` = max `round-NN` under `<spec-dir>/analyze-reports/`, default `--repo` = nearest ancestor of `<spec-dir>` containing `.specify/`; exit codes 0 all pass / 1 validation failure (failed items + per-ID digest verdict `match`/`stale`/`missing-digest`/`invalid`) / 2 input or argument error (missing spec dir, `analyze-reports/`, target round, unparseable input); mechanical checks: JSONL per-line parse, minimal required fields, ID shape `^[A-Z]-\d{2}$` + uniqueness/reuse, disposition closed set + required reason, C/H-only residue rows complete vs previous round open MEDIUM/LOW, previous-round IDs no silent loss, retained closed-row representation (`status: "carried"`, disposition unchanged), carried-forward digest entry equals the authoritative-round entry (and the no-authority branch: recent `fixed`-declaration entry unverified / new valid+`match` entry becomes the first authoritative round; re-anchor: new valid+`match` entry supersedes the old authoritative round), rerun delta derivation with disjoint buckets (New/Resolved/Carried over; Resolved persists; retained `rejected` excluded), `fixed` digest existence + C-18 verdicts; `--json` structured verdict for machine consumption — 承载 FR-013、FR-021，[green: contracts/digest-and-checker.contract.md#C-19] [green: contracts/digest-and-checker.contract.md#C-20]
- [x] T014 [US3] [blockedBy: T013] Verify US3: run `tests/contract/test_analyze_report_persistence.py` digest/checker subset via the unique entrance (read-only node-id selection) and record output in `.specify/specs/126-analyze-report-persistence/test-evidence/us3-guard-run.txt`; confirm match/stale/missing-digest/invalid four-state fixtures, exit code 0/1/2 probes and `--help/--version`/unknown-option behavior green — 承载 FR-012、FR-013、FR-021

**Checkpoint**: US3 独立可验——检查器按契约对 fixture 输出程序判决，四态 verdict 与退出码逐项成立。

---

## Phase 6: User Story 4 - OSOT：持久化契约的唯一 owner 文档与指针接线 (Priority: P2)

**Goal**: 持久化规则正文单一定义点（owner 页）；`analyze-reports/` 目录种类登记 framework-map；analyze 技能/参考/命令模板/docs 页只按路径/锚点引用；既有 owner 边界与守卫钉值保留，只读句最小对齐。

**Independent Test**: 定义点计数 = 1、指针可解析、`analyze-reports/` 已登记；既有守卫不回退。

- [x] T015 [US4] [blockedBy: T006,T010,T012] Finalize the single owner page `shared/definitions/analyze-report-definitions.md` (self-declared ownership scope, bilingual core concepts, pointer boundaries to adjacent owners, no rule-table restatement elsewhere) and register the new `analyze-reports/` directory kind in the Feature specs row of `shared/definitions/framework-map.md` (line 63; pointer note only, existing row rules untouched; directory-governance §3 same-change registration) — 承载 FR-014，[green: contracts/owner-and-wiring.contract.md#C-21]
- [x] T016 [US4] [blockedBy: T015] Wire pointer-only consumer surfaces (source): in `skills/internal/analyze-artifacts/SKILL.md` point “findings JSONL” wording to the real ledger `round-<NN>/findings.jsonl` and add persistence output pointer; in `skills/internal/analyze-artifacts/references/validation-and-report.md` add report persistence pointer; in `templates/commands/analyze.md` point Outputs to persisted report/ledger; in `docs/reference/commands/analyze.md` align read-only wording to owner rules (read-only on analysis artifacts + sanctioned write surface pointer) while preserving the Readers/Reading scenario lines; all by path/anchor pointers with no rule-table, closed-vocabulary or field-enumeration restatement; preserve pinned literals (`strictly read-only on artifacts`, `wrap-up engine entries`, `read-only **on artifacts**`, `Wrap-up bookkeeping entries`, `no artifact writes`, `sanctioned bookkeeping exception`, no `no file writes` in `templates/commands/analyze.md`) — 承载 FR-014、FR-015、FR-019，[green: contracts/owner-and-wiring.contract.md#C-22]
- [x] T017 [US4] [blockedBy: T016] Minimal read-only alignment: align the sanctioned exception sentence in `skills/internal/analyze-artifacts/SKILL.md` and the §6 “No file writes.” sentence in `skills/internal/analyze-artifacts/references/validation-and-report.md` to the owner document's read-only exception (analysis artifacts remain strictly read-only; sanctioned write surface points at the owner), without rewriting detection/severity/validation-wave method text or breaking pins of read-only `tests/contract/test_validation_carrier_contract.py` and read-only `tests/contract/test_objective_analysis_gate.py` — 承载 FR-015，[green: contracts/owner-and-wiring.contract.md#C-23]
- [x] T018 [US4] [blockedBy: T017] Verify US4: run `tests/contract/test_analyze_report_persistence.py` OSOT/pointer subset via the unique entrance (read-only node-id selection) and record output in `.specify/specs/126-analyze-report-persistence/test-evidence/us4-guard-run.txt`; confirm owner single definition point count = 1, pointer resolution and unchanged existing pins — 承载 FR-014、FR-015

**Checkpoint**: US4 独立可验——规则正文单一定义点成立，消费面仅指针，既有 owner 边界无冲突。

---

## Phase 7: User Story 5 - 相关点修复：coverage 命令接口不一致（`--spec` → exit 2）(Priority: P2)

**Goal**: 7 个 analyze 面陈旧 `account-clause-coverage.py --spec <spec-dir>` 统一改为引擎接受的 `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir <spec-dir>`（只读、不传 `--freeze`）；既有 `--spec` 子串断言保留不改写。

**Independent Test**: 源面与生成面陈旧形态计数 = 0；引擎接受 `--spec-dir`（非 exit 2 参数错误）；`tests/contract/test_clause_coverage.py` 保持绿。

- [x] T019 [US5] [blockedBy: T016] Fix the source command forms: replace `account-clause-coverage.py --spec <spec-dir>` with `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir <spec-dir>` in `skills/internal/analyze-artifacts/SKILL.md` (line 110) and `templates/commands/analyze.md` (line 54), read-only, no `--freeze`; keep `tests/contract/test_clause_coverage.py` untouched (its `--spec` substring assertion is satisfied by `--spec-dir`) — 承载 FR-016
- [x] T020 [US5] [blockedBy: T019] Regenerate touched mirrors/copies and verify the fix end-to-end: run `python3 scripts/python/sync-mirrors.py --write --only skills/internal/analyze-artifacts` and `python3 scripts/python/regen-command-copies.py`; verify stale `--spec <spec-dir>` count = 0 across the 7 analyze faces (`skills/internal/analyze-artifacts/SKILL.md`, `.specify/skills/internal/analyze-artifacts/SKILL.md`, `templates/commands/analyze.md`, `.claude/commands/speckit.analyze.md`, `.github/prompts/speckit.analyze.prompt.md`, `.qoder/commands/speckit.analyze.md`, `.opencode/command/speckit.analyze.md`), engine accepts `--spec-dir` (not exit 2; record `--spec` exit 2 contrast), and read-only `tests/contract/test_clause_coverage.py` is green via the unique entrance; record readings in `.specify/specs/126-analyze-report-persistence/test-evidence/us5-guard-run.txt` — 承载 FR-016，[green: contracts/owner-and-wiring.contract.md#C-24]

**Checkpoint**: US5 独立可验——7 文件陈旧形态清零、引擎参数可解析、既有守卫保持绿。

---

## Phase 8: User Story 6 - 自托管双身份：框架源、分发投影与 driver 接线 (Priority: P2)

**Goal**: driver 的 analyze 产物核验/门说明指向最新 `round-NN/` 持久化 `report.md` 与 `findings.jsonl`；框架源经既有生成器投影到 `.specify/` 镜像与 per-tool 副本且 byte-identical；`specify init` 把改动带到下游；live 副本与 docs 对齐。

**Independent Test**: driver 文案命中持久化路径且无 log-only 唯一产物措辞；生成器 check 无新增漂移；fresh init fixture 收到更新文件。

- [x] T021 [US6] [blockedBy: T017] Wire driver analyze artifact verification: in `skills/external/sdd-loop-driver/references/stage-prompts.md` change the analyze U4 product check (line 92) to point at the latest `<spec-dir>/analyze-reports/round-<NN>/` (max existing round) persisted `report.md` and `findings.jsonl` per owner path pointer, stage log as supplement only, analyze remains read-only on analysis artifacts with sanctioned write-surface pointer, no ledger schema restatement; in `skills/external/sdd-loop-driver/references/dispatch-recipes.md` change the analyze gate (line 199) to point at the latest persisted report/ledger and remove log-only-only wording; preserve incremental re-check payload section (lines 36–48) — 承载 FR-017，[green: contracts/owner-and-wiring.contract.md#C-25]
- [x] T022 [US6] [blockedBy: T013,T015,T020,T021] Generate all touched mirrors and per-tool copies with existing generators (`python3 scripts/python/sync-mirrors.py --write --only shared`, `--only scripts`, `--only skills/internal/analyze-artifacts`, `--only skills/external/sdd-loop-driver`, and `python3 scripts/python/regen-command-copies.py`), verify `python3 scripts/python/sync-mirrors.py --check` and `python3 scripts/python/regen-command-copies.py --check` show no NEW drift against the T001 pre-edit baseline plus `cmp` byte-identical for each touched source/mirror pair (`shared/definitions/analyze-report-definitions.md`, `.specify/shared/definitions/analyze-report-definitions.md`, `scripts/python/analyze-report-check.py`, `.specify/scripts/python/analyze-report-check.py`, `skills/internal/analyze-artifacts/SKILL.md`, `.specify/skills/internal/analyze-artifacts/SKILL.md`, `skills/internal/analyze-artifacts/references/validation-and-report.md`, `.specify/skills/internal/analyze-artifacts/references/validation-and-report.md`, `shared/definitions/framework-map.md`, `.specify/shared/definitions/framework-map.md`, `skills/external/sdd-loop-driver/references/stage-prompts.md`, `.specify/skills/sdd-loop-driver/references/stage-prompts.md`, `skills/external/sdd-loop-driver/references/dispatch-recipes.md`, `.specify/skills/sdd-loop-driver/references/dispatch-recipes.md`, four per-tool analyze copies); run a fresh `specify init` fixture in a sanctioned temp root and confirm downstream receives the updated analyze skill/template/owner page/checker; record readings in `.specify/specs/126-analyze-report-persistence/test-evidence/mirror-parity.txt` and `.specify/specs/126-analyze-report-persistence/test-evidence/distribution-check.txt` — 承载 FR-018、FR-019，[green: contracts/owner-and-wiring.contract.md#C-26]
- [x] T023 [US6] [blockedBy: T022] Verify live copy sync and docs alignment: confirm live `.specify/` copies (`.specify/skills/internal/analyze-artifacts/**`, `.specify/skills/sdd-loop-driver/**`, `.specify/shared/` owner page/`framework-map.md`, `.specify/scripts/python/analyze-report-check.py`, four per-tool analyze copies) match framework sources via generator outputs, `docs/reference/commands/analyze.md` read-only wording aligned with owner while preserving Readers/Reading scenario, and existing spec dirs (125 and earlier) untouched; record readings in `.specify/specs/126-analyze-report-persistence/test-evidence/live-sync.txt` — 承载 FR-019，[green: contracts/owner-and-wiring.contract.md#C-27]

**Checkpoint**: US6 独立可验——框架源/镜像/per-tool 副本/fresh init 全链路一致，driver 文案指向持久化产物。

---

## Phase 9: User Story 7 - 相关点边界裁定：segmented-run 每阶段边界全量基线回归（明确不采纳）(Priority: P3)

**Goal**: 显式记录 segmented-run 每阶段边界全量基线回归不采纳，归既有两槽位测试预算 owner `efficiency-model.md` §2.1；本特性不改预算规则、不新增全量套件运行。

**Independent Test**: 变更集不触碰预算 owner 规则；verification/evidence 显式记载边界与理由。

- [x] T024 [US7] [blockedBy: T001] Record the explicit boundary decision: confirm the feature change set does not modify `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.1 two-slot test budget or stage-runner budget rules and adds no full-suite run; document that segmented-run per-stage-boundary full baseline regression is not adopted (owned by `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.1; adopting it requires a separate change to that owner); write readings in `.specify/specs/126-analyze-report-persistence/test-evidence/boundary-check.txt` and `.specify/specs/126-analyze-report-persistence/verification.md` § Scope readings — 承载 FR-022，[green: contracts/guard-and-boundary.contract.md#C-29]

**Checkpoint**: US7 独立可验——边界声明与零改动读数在场，范围不含全量回归交付。

---

## Phase 10: Polish & Cross-Cutting Concerns

**Purpose**: quickstart 实跑、写作合规复查、定向守卫单次运行证据、终态逐字复核、范围闭合审计、registry 同步与 SC/Completion Gate 收口。本相位不携带故事标签（校验规则）。

- [x] T025 [P] [blockedBy: T020,T022] Quickstart run: execute the applicable scenarios of `.specify/specs/126-analyze-report-persistence/quickstart.md` — S-3 checker invocation (`python3 scripts/python/analyze-report-check.py --spec-dir <fixture-or-spec-dir> [--round <NN>] [--repo <repo-root>] [--json]`) on a valid fixture carrier plus stale/missing-digest fixture, S-4 mirror/copy baseline check (`python3 scripts/python/sync-mirrors.py --check`, `python3 scripts/python/regen-command-copies.py --check`), and record S-1/S-2 as推演 or fixture-driven assertions — write real command outputs plus teardown (none) into `.specify/specs/126-analyze-report-persistence/notes/quickstart-run.md` — 承载 FR-002、FR-003、FR-005、FR-011、FR-012、FR-013、FR-018、FR-023
- [x] T026 [blockedBy: T023] Documentation expression and claims compliance review: verify new normative text presents bilingual core concepts at the definition site, human-facing messages follow User-Facing Comprehension, and the change-set containment claim satisfies Closed-Set Claims five elements (baseline reference `3152eaa21`, comparison unit = `git diff --name-only 3152eaa21..HEAD` ∪ unignored working-tree changes, allowed delta per C-33 = plan Expected Artifact Set named members (guard literal pin) ∪ 126 spec dir path family ∪ Wrap-up bookkeeping record families ∪ this line's observer instance paths, complement assertion + enumerated structural invariants, no undefined aggregates); counts/paths/line numbers dated and re-derivable; record readings in `.specify/specs/126-analyze-report-persistence/test-evidence/docs-compliance.txt` — 承载 FR-023，[green: contracts/guard-and-boundary.contract.md#C-30]
- [x] T027 [blockedBy: T022,T023] Test entry, baseline comparison and single-run evidence: run `tests/contract/test_analyze_report_persistence.py` together with related existing guards (read-only `tests/contract/test_clause_coverage.py`, read-only `tests/contract/test_expression_compatibility.py`, read-only `tests/contract/test_sdd_loop_driver_wrapup_accounting.py`, read-only `tests/contract/test_validation_carrier_contract.py`, read-only `tests/contract/test_objective_analysis_gate.py`, read-only `tests/contract/test_confirmation_gates_sweep.py`, read-only `tests/contract/test_decision_governance_contracts.py`, read-only `tests/contract/test_mirror_parity_suite.py`, read-only `tests/contract/test_registry_completeness.py`) via the unique entrance `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh` with `--names-out`, capture complete command/stdout/stderr/exit status/duration at run time into `.specify/specs/126-analyze-report-persistence/test-evidence/targeted-run.txt`, compare failure names against the implement-entry frozen baseline via `comm -13` (owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs; zero NEW failures), confirm existing pins unweakened — 承载 FR-020、FR-023，[green: contracts/guard-and-boundary.contract.md#C-31]
- [x] T028 [blockedBy: T027] Final verbatim re-check: compare the `**Input**` block and `## 特性切片（逐字自派发简报 §2）` block of `.specify/specs/126-analyze-report-persistence/requirements.md` byte-for-byte against dispatch brief §1/§2 (character diff empty), record command + output in `.specify/specs/126-analyze-report-persistence/test-evidence/verbatim-check-final.txt`; `requirements.md` is read-only unless the comparison fails, in which case repair only the verbatim blocks in place — 承载 FR-001，[green: contracts/guard-and-boundary.contract.md#C-32]
- [x] T029 [blockedBy: T022,T026] Scope closure audit (closed-set-claims five elements): compute the change set from feature base `3152eaa21` (`git diff --name-only 3152eaa21..HEAD` union untracked per `git status --porcelain`) and classify every path as Expected Artifact Set member (per `plan.md` § Expected Artifact Set; membership pinned by the T003 guard EAS drift check against its embedded literal expected member list) / allowed-delta non-EAS family (C-33: `.specify/specs/126-analyze-report-persistence/` path family [includes `tasks.md`, `checklists/**`, `checkpoints/**`, `test-evidence/**`, `notes/**`, `coverage-baseline.txt`] / Wrap-up bookkeeping record family [`.specify/exec-quant/records/`, `.specify/feedback/`, `.specify/retention/closeout/`, `.specify/session/`] / this line's observer instance paths [`.qoder/agents/sdd-observer-126-*`, `.specify/agents/instances/sdd-observer-126-*`]) / violation; assert violation count = 0, zero change to `skills/external/sdd-loop-driver/references/efficiency-model.md` §2.1 budget rules, zero change to existing spec dirs (125 and earlier), no new daemon/service or `.specify/` top-level store; write `.specify/specs/126-analyze-report-persistence/test-evidence/scope-closure.txt` and `verification.md` § Scope readings — 承载 FR-022、FR-023，[green: contracts/guard-and-boundary.contract.md#C-33]
- [x] T030 [blockedBy: T027,T029] Sync the two lifecycle carriers: update `.specify/features/126-analyze-report-persistence.md` (Status Tracking add implement row, Key Changes, Last Updated) and the 126 row of `.specify/features.md` (implementation readings + Last Updated; status per implement closure reading) — 承载 FR-023
- [x] T031 [blockedBy: T027,T029,T030] Close `.specify/specs/126-analyze-report-persistence/verification.md`: write one `SC-NNN_<field>=<value>` block per SC-001…SC-010 (keys `SC-NNN_status=` / `SC-NNN_value=` / `SC-NNN_note=`, status vocabulary owner `.specify/templates/verification-log-template.md`; final-path criteria must read `SC-001_status=pass`, `SC-002_status=pass`, `SC-003_status=pass`; supporting path per measured readings) with named evidence pointers; quote SC-008 evidence pointer and SC-009 change-set list; additionally execute the feature smoke command (one end-to-end shell command over the feature's main flow, e.g. `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_analyze_report_persistence.py`), capture raw output and exit status into `.specify/specs/126-analyze-report-persistence/test-evidence/smoke-2026-12-16.txt`, and write exactly one three-key smoke record into `verification.md` — `smoke_command=<the command verbatim, no leading VAR=value assignment>`, `smoke_exit_code=0`, `smoke_evidence_path=.specify/specs/126-analyze-report-persistence/test-evidence/smoke-2026-12-16.txt` (existing non-empty file) — 承载 FR-001…FR-023
- [x] T032 [blockedBy: T031] Completion Gate final re-validation: run GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/126-analyze-report-persistence/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings — 承载 FR-020、FR-023
- [x] T033 [blockedBy: T032] Closure repair: re-measure the 077 stage-class byte pin for `templates/commands/analyze.md` after the intended 126 US5 body change (`--spec`→`--spec-dir` + persisted-report pointer), re-pin `tests/contract/test_stage_class_wiring.py` `BASELINE_SHA256["analyze"]`, declare the affected pinned hit (F-10) in `plan.md` § Expected Artifact Set / § Fact Impact Sweep, this file's Plan-Derived Coverage (rows 36/37) and `feature-ref.md`, re-run scope closure (violation 0) and write `test-evidence/closure-repair-gates.txt` + `test-evidence/closure-attribution.md` — 承载 FR-016、FR-023

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始；T001 与 T002 写目标互不相交（T002 涉及覆盖基线冻结与记账，串行排在 Setup 内）
- **Foundational (Phase 2)**: T003 → T004；T004 红跑阻塞所有故事内容编辑（T005 起 MUST NOT 先于 T004）
- **US1 (Phase 3)**: 依赖 Phase 2（T004）；owner 页载体/只读规则 T005 → T006 → T007
- **US2 (Phase 4)**: 依赖 Phase 2（T004）；owner 页 ledger/跨轮/round record 规则 T008 → T009 → T010 → T011
- **US3 (Phase 5)**: 依赖 Phase 2（T004）；owner 页 digest 规则 T012 → 检查器 T013 → T014
- **US4 (Phase 6)**: 依赖 US1/US2/US3 的 owner 页段落（T006/T010/T012）；T015 → T016 → T017 → T018
- **US5 (Phase 7)**: 依赖 US4（T016）；T019 → T020（含镜像/副本再生成与 7 文件清零验证）
- **US6 (Phase 8)**: 依赖 US4（T017）、US5 镜像再生成（T020）、检查器（T013）与 owner 页终稿（T015）；T021 → T022 → T023
- **US7 (Phase 9)**: 依赖 Setup 基线（T001）；单行 T024
- **Polish (Phase 10)**: 依赖 US5/US6 分发终态（T020/T022/T023）；T025 可并行，T026 → T029，T027 → T028 → T029 → T030 → T031 → T032

### User Story Dependencies

- US1、US2、US3 各自独立成文，均以 T004 红跑为前置；三者按 owner 页章节顺序推进（同一文件写冲突 → 串行）
- US4 把 owner 页收口并把消费面接上指针；US5 修正 coverage 命令形态；US6 完成 driver 接线与分发投影
- US7 只做边界声明与零改动读数，不改任何预算规则
- 各故事均可在其前置故事完成后按 Checkpoint 验证

### Parallel Opportunities

- Phase 1：T001 仅写 `notes/pre-change-measurements.md`；T002 写 `coverage-baseline.txt` 与 `test-evidence/coverage-accounting.txt`，可并行但本文件仅对 T001 标 `[P]`（避免共享 evidence 目录语义歧义）
- Phase 10：T025 写 `notes/quickstart-run.md`，不与其他行共享写目标，可并行
- 其余行共享同一 owner 页、同一守卫模块或同一生成器输入 → 串行（write-conflict 缺省）

### Within Each Story

守卫模块已存在（Foundational）→ author-section（owner 页章节 / 检查器 / 接线）→ mirror-parity（仅 US5/US6 触达生成器）→ 经唯一入口运行该故事的测试函数 → 认领绿点 → 下一故事；green 点按契约条款序递增且每条款恰认领一次。

---

## Parallel Example: Setup & Polish

```bash
# Phase 1: baseline capture and baseline freeze write disjoint files
T001: pre-change measurements -> notes/pre-change-measurements.md
T002: coverage baseline -> coverage-baseline.txt + test-evidence/coverage-accounting.txt

# Phase 10: quickstart run writes only notes/quickstart-run.md
T025: quickstart scenarios -> notes/quickstart-run.md
```

---

## Implementation Strategy

### MVP First

**MVP scope**: US1 + US2 + US3（三个 P1 故事的并集——一等持久化载体规则、stable ID/dispositions/跨轮次规则、digest 与确定性检查器；三者共同组成可独立验证的持久化契约核心）。US4（OSOT/指针）、US5（coverage 参数修正）、US6（分发与 driver 接线）为 P2 增量，US7（边界裁定）为 P3。

1. 完成 Phase 1 Setup
2. 完成 Phase 2 Foundational（守卫模块 + 红跑，阻塞任何内容/代码编辑）
3. 完成 US1 + US2 + US3 → 按各自 Checkpoint 独立验证（MVP）
4. 完成 US4 / US5 / US6 / US7（OSOT 接线、coverage 修正、分发与 driver、边界）
5. 完成 Polish（quickstart / 写作合规 / 定向运行证据 / 逐字复核 / 范围闭合 / registry / SC 与 Completion Gate）

### Incremental Delivery

- US1：owner 页载体与只读边界规则 → 载体/零 finding 断言可验证
- US2：ledger 记录与跨轮次规则 → 两轮 fixture 断言可验证
- US3：digest 规则 + 确定性检查器 → 四态 verdict 与 CLI 探针可验证
- US4：owner 页收口 + 指针接线 → 定义点 = 1、指针可解析
- US5：coverage 命令 `--spec-dir <spec-dir>` → 7 文件清零、引擎接受、既有守卫绿
- US6：driver 接线 + 镜像/副本/init 分发 → 下发链路一致
- US7：边界声明 → 预算 owner 零改动可审计
- Polish：quickstart、定向运行与失败名基线、逐字复核、范围闭合、SC/smoke 证据与 Completion Gate 终态复验

### Parallel Team Strategy

单单元任务集（single-unit）：按相位顺序串行执行；标记 `[P]` 的行仅在写目标互不相交时可并行执行。

---

## Notes

- `[P]` 任务 = 不同写目标、无未完成依赖；`[P]` 行写各自证据文件或独立文件
- `[green:]` 33 个条款各恰认领一次（33 条款 / 33 认领），同契约内按条款序递增；`tests/contract/test_analyze_report_persistence.py` 仅 T003 一个写者
- 红先义务与红跑门：T004 捕获红跑原始记录，`verification.md` 五键块按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary；GATE-5 复验
- 既有失败基线以名字级 `comm -13` 相对比较判定，不以「全绿」作绝对判据
- 提交粒度：按相位/逻辑组提交；不 push（派发约束）；仓库既有脏文件不提交不还原
- 安全边界：检查器只读、零写盘、无网络；持久化规则唯一 owner 页，消费面只按路径/锚点引用
