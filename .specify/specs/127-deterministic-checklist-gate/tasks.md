# Tasks: Deterministic Checklist Gate（确定性 checklist 校验门）

**Requirement ID**: 127
**Requirement Key**: 127-deterministic-checklist-gate
**Related Feature**: 127 Deterministic Checklist Gate（确定性 checklist 校验门）
**Input**: Design documents from `.specify/specs/127-deterministic-checklist-gate/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (5 files, 42 clauses C-01…C-42), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `9be935a54`（requirements.md 28 FR / 9 SC；Expected Artifact Set standard：292 成员 = 13 standard-spec-stage + 267 feature-delivery + 10 pinned-test + 2 lifecycle-target；Mirror Obligations 7 source rows + 1 no-mirror row；Fact Impact Sweep affected 7 test files / 7 fact entries；feature base `3152eaa216f281b881e5df14ca68180fac3e142c`）

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md` v1.23.0，NON-NEGOTIABLE：Write or update tests BEFORE implementing new behavior）要求先写测试后实现；本特性交付可执行行为（只读确定性引擎 + 三条机械 lint + pytest 守卫）与模板/方法指引/技能/编译面变更，不属 Principle VII 的 template-only 豁免；测试形态为 `tests/unit/test_validate_checklist.py`（红/绿行为）、`tests/contract/test_checklist_validator.py`（接口/schema 契约）与 `tests/contract/test_checklist_gate.py`（内容/接线/分发守卫），经唯一入口 `scripts/bash/run-tests.sh` 运行，先红后绿；红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T006），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理派发，故无 dispatch/settle 区间读数）。

**Organization**: 任务按用户故事分组（US2 → US3 → US4 → US5 → US6 → US7 → US1）；每个故事按 doc-feature 形态推进：test-first（守卫模块先落并红跑）→ author-section（引擎 / 模板 / 方法指引 / 技能内容）→ mirror-parity（既有生成器扇出并核对）→ guard-verify（守卫面转绿）→ refresh-verify（终态复采）。US1 的逐字承载与范围闭合为验收闭合面，依赖全部实现面落盘，故其相位排在故事链末。

## Definition of Done (DoD)

- DoD-1: 只读确定性引擎 `scripts/python/validate-checklist.py`（+ `.specify/scripts/python/validate-checklist.py` strict 镜像）落位：默认结构模式五项检查 = 四项结构检查 `chk-contiguous` / `traceability` / `forbidden-leading` / `file-line` 加 soft-cap 检查（`checks[]` label `soft-cap`，finding label `soft-cap-overflow-undeclared`，warning-only 时 `status=pass`/`count=1`）与 `--lint <rule|all>` 三条 lint 同模块承载；闭合词汇/阈值为模块级常量唯一定义点；接口经 `script_interface_cli.py`、退出码 0/1/2、`--json` 载荷、零写盘
- DoD-2: 模板与方法指引缺口闭合：`templates/checklist-template.md`（+ 镜像）头部 meta 块含非空 `**Readers**:` / `**Reading scenario**:` 两行；`shared/guidelines/checklist-methodology.md`（+ 镜像）加法保留既有章节并收敛 soft cap（`**Overflow**:` 声明）+ 校验/lint 规则叙述与红/绿示例；模板/技能/命令模板只按指针引用
- DoD-3: 工作流接线与相邻修复：`create-checklist` 生成后调用校验器并落 verdict 证据（`test-evidence/checklist-validator-<stem>.json`）；`pre-analyze --stage` 三值不变 + driver `stage-prompts.md` § Deterministic Gates 一行 checklist U4 指针；`run-determination.py` manifest 增列 `--feature` 经 compile → regen → sync 全量传播；`sanitize-materials` 与 `src` 两处 refusal、`docs` migrate 行同指 `/speckit.sanitize --lane layout`
- DoD-4: 三个新测试模块 + 七个受钉既有测试同趟更新且断言不削弱（5 个新增行为断言/allowance 在 Phase 2 红先预写、2 个仅注释尺寸刷新），全部经唯一入口 `scripts/bash/run-tests.sh` 先红后绿、失败名相对冻结基线零新增；`script-interface-check.py` 零新增违规
- DoD-5: 双身份闭环：`compile-embeds --check` / `regen-command-copies.py --check` / `sync-mirrors.py --check` 相对编辑前基线零新增漂移，触碰镜像逐字节一致；fresh `specify init` fixture 收到更新后的模板/方法指引/校验器
- DoD-6: 范围闭合（变更集 ⊆ Expected Artifact Set ∪ 证据落点类）与 registry 两载体同步，`verification.md` 逐 SC 证据与 smoke 记录收口

**DoD Status**: pending

## Completion Gate

- GATE-1: Targeted + related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py tests/contract/test_compile_propagation_order.py tests/contract/test_feedback_step_reference_form.py tests/contract/test_docs_step_injection.py tests/contract/test_review_p1_recheck_waiver.py tests/contract/test_expression_compatibility.py tests/integration/test_store_layout_migration_us1_us2.py tests/integration/test_store_layout_migration_us3_us6.py --names-out <file>` and the `comm -13` name-level diff against the implement-entry frozen baseline is empty (the baseline path / capture flag / comparison form stay owned by `.specify/skills/internal/implement-feature/SKILL.md` § Test runs)
- GATE-2: Every mirror obligation from plan.md is verified byte-identical — check: `python3 scripts/python/probe-utils.py --action compile-embeds --check` / `python3 scripts/python/regen-command-copies.py --check` / `python3 scripts/python/sync-mirrors.py --check` show no NEW drift against the pre-edit baseline and `cmp` exits 0 for each touched source/mirror pair
- GATE-3: No `[ ]` or `[>]` task rows remain at the Pre-Status-Flip point — check: `grep -cE '^- \[[ >]\]' .specify/specs/127-deterministic-checklist-gate/tasks.md` returns 0 once the closure rows T047/T048 are marked `[X]` (T047 records the completion-gate reading with only the closure rows T047/T048 exempt; T048 checks its own row last and confirms the literal reading returns 0 before flipping the lifecycle status)
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/127-deterministic-checklist-gate/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003 / SC-004) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row emitted because this feature claims red-first; over `.specify/specs/127-deterministic-checklist-gate/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/127-deterministic-checklist-gate/verification.md` exits 0 (each `## Red-run record — ` block carries each of the five keys exactly once, no key outside a labeled block, at least one block); (B) `grep -cE '^red_run_exit_code=' .specify/specs/127-deterministic-checklist-gate/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/127-deterministic-checklist-gate/verification.md`; (C) `grep -cE '^red_run_failing_count=' .specify/specs/127-deterministic-checklist-gate/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/127-deterministic-checklist-gate/verification.md`; (D) every `red_run_evidence_path` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' .specify/specs/127-deterministic-checklist-gate/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/127-deterministic-checklist-gate/verification.md`; then RUN→READ confirm names/count agreement and that every red-first claim cites a label that exists and covers the same test set; condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 条目（7 test files / 7 fact entries）+ `### Expected Artifact Set` 的 292 成员（13 standard-spec-stage + 267 feature-delivery + 10 pinned-test + 2 lifecycle-target；其中编译面 / per-tool 副本 / 技能镜像 255 个成员按 plan § Expected Artifact Set `Fan-out closure` 声明以四个机械扇出闭包组行归属，逐文件成员名以 plan 为准，不在本表重复枚举；四个闭包组行不是新成员，属同一个 EAS 的机械折叠表达）+ C-39 的**证据落点类**（族类一行）；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/plan.md` | verify | T001, T042 | plan 阶段已产出；基线与允许差异集由它派生 |
| 2 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/research.md` | verify | T001 | Q1–Q8 / M-01…M-20 / C-D1…C-D6 设计输入 |
| 3 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/data-model.md` | verify | T007, T008, T009, T010, T011, T012, T013, T014, T015, T018, T019, T020 | E/I/V 设计投影驱动测试与实现断言 |
| 4 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/quickstart.md` | verify | T045 | S-1…S-4 复跑写 test-evidence/quickstart-run.md |
| 5 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md` | verify | T007, T008, T017 | C-01…C-07 绿点分区 |
| 6 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/contracts/check-rules.contract.md` | verify | T009, T010, T011, T012, T013, T014, T015, T025 | C-08…C-16 绿点分区 |
| 7 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/contracts/lint-rules.contract.md` | verify | T018, T019, T020, T021, T022 | C-17…C-23 绿点分区 |
| 8 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/contracts/template-methodology-wiring.contract.md` | verify | T023, T024, T025, T026, T028, T029, T030, T039, T040 | C-24…C-32 绿点分区 |
| 9 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/contracts/adjacent-distribution-guard.contract.md` | verify | T031, T032, T034, T035, T037, T038, T042, T043, T044, T046 | C-33…C-42 绿点分区 |
| 10 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/feature-ref.md` | verify | T001, T042 | 交付根 / 镜像映射 / FR→条款 / SC→证据 |
| 11 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/tasks.md` | verify | T002, T042 | 本阶段产出；覆盖记账基线由它派生 |
| 12 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/verification.md` | produce | T006, T046, T047 | red-run 记录、SC 证据行、smoke 记录与门读数 |
| 13 | expected-artifact | `.specify/specs/127-deterministic-checklist-gate/requirements.md` | verify | T044 | 只读/核验；任何阶段 MUST NOT 改写 `**Input**` 五段引文（C-41）；若逐字复验失败，停下记录并按 fast-fail 上送 / `ANOMALY:`，不得就地改写原文 |
| 14 | expected-artifact | `scripts/python/validate-checklist.py` | produce | T007, T009, T010, T011, T012, T013, T014, T015, T018, T019, T020 | 只读确定性引擎（四项结构检查 + soft-cap 检查 + `--lint` 三规则 + 常量） |
| 15 | expected-artifact | `.specify/scripts/python/validate-checklist.py` | produce | T040 | strict 镜像（sync-mirrors 产出） |
| 16 | expected-artifact | `scripts/python/run-determination.py` | update | T031 | `ARG_MANIFEST["determine"]["source"]` += `--feature` |
| 17 | expected-artifact | `.specify/scripts/python/run-determination.py` | update | T040 | 镜像（sync-mirrors 产出） |
| 18 | expected-artifact | `templates/checklist-template.md` | update | T023 | 新增 `**Readers**:` / `**Reading scenario**:` 两行 |
| 19 | expected-artifact | `.specify/templates/checklist-template.md` | update | T040 | 镜像（sync-mirrors 产出） |
| 20 | expected-artifact | `templates/commands/checklist.md` | update | T029 | 阈值表述按 owner 指针收敛；编译面 `--feature <FEATURE>` 由 T031 重编译 |
| 21 | expected-artifact | `shared/guidelines/checklist-methodology.md` | update | T025, T026 | soft cap 收敛 + 规则叙述与红/绿示例（owner 页） |
| 22 | expected-artifact | `.specify/shared/guidelines/checklist-methodology.md` | update | T040 | 镜像（sync-mirrors 产出） |
| 23 | expected-artifact | `skills/internal/create-checklist/SKILL.md` | update | T028 | 生成后调用校验器 + verdict 证据 + 阈值指针化；编译面 `--feature <FEATURE>` 由 T031 重编译 |
| 24 | expected-artifact | `.specify/skills/internal/create-checklist/SKILL.md` | update | T040 | 镜像（sync-mirrors 产出） |
| 25 | expected-artifact | `skills/internal/sanitize-materials/SKILL.md` | update | T034 | layout/migration 指引点名 `/speckit.sanitize --lane layout` |
| 26 | expected-artifact | `.specify/skills/internal/sanitize-materials/SKILL.md` | update | T040 | 镜像（sync-mirrors 产出） |
| 27 | expected-artifact | `skills/external/sdd-loop-driver/references/stage-prompts.md` | update | T030 | § Deterministic Gates 的 checklist U4 一行指针 |
| 28 | expected-artifact | `.specify/skills/sdd-loop-driver/references/stage-prompts.md` | update | T040 | 镜像（sync-mirrors 产出） |
| 29 | expected-artifact | `src/specify_cli/__init__.py` | update | T035 | 两处 `unknown-residue` 拒绝理由纯文本对齐 |
| 30 | expected-artifact | `docs/reference/commands/migrate.md` | update | T035 | `unknown-residue` 行同指修复入口 |
| 31 | expected-artifact | `templates/commands/*.md`（余 26 个编译命令面，EAS 逐文件已列） | update | T031 | 闭包组：`ARG_MANIFEST` 变更经 compile-embeds 重编译渲染 `--feature <FEATURE>` |
| 32 | expected-artifact | `skills/**/SKILL.md`（余 58 个编译技能面，EAS 逐文件已列） | update | T031 | 闭包组：同上（create-checklist / sanitize-materials 见 #23 / #25） |
| 33 | expected-artifact | `.claude/commands/speckit.*.md`（27 per-tool 副本，EAS 逐文件已列） | update | T029, T031 | 闭包组：`regen-command-copies.py` 全量再生（含 checklist 副本） |
| 34 | expected-artifact | `.github/prompts/speckit.*.prompt.md`（27 per-tool 副本，EAS 逐文件已列） | update | T031 | 闭包组：`regen-command-copies.py` 全量再生 |
| 35 | expected-artifact | `.opencode/command/speckit.*.md`（27 per-tool 副本，EAS 逐文件已列） | update | T031 | 闭包组：`regen-command-copies.py` 全量再生 |
| 36 | expected-artifact | `.qoder/commands/speckit.*.md`（27 per-tool 副本，EAS 逐文件已列） | update | T031 | 闭包组：`regen-command-copies.py` 全量再生 |
| 37 | expected-artifact | `.specify/skills/**/SKILL.md`（余 58 个技能镜像，EAS 逐文件已列） | update | T040 | 闭包组：`sync-mirrors.py --write` 产出 |
| 38 | expected-artifact | `tests/unit/test_validate_checklist.py` | produce | T003 | 新引擎红/绿行为测试（含三条 lint 红/绿 fixture） |
| 39 | expected-artifact | `tests/contract/test_checklist_validator.py` | produce | T004 | 新引擎接口/JSON schema 契约测试（含 lint-mode parity） |
| 40 | expected-artifact | `tests/contract/test_checklist_gate.py` | produce | T005 | 模板/方法指引/接线/相邻/分发守卫 + 5 个受影响既有钉值测试的新增断言/allowance 红先预写 |
| 41 | affected-pinned-test | `tests/contract/test_compile_propagation_order.py` | execute re-pin | T005, T038 | F6：T005 预写红先断言（manifest `--feature` 与编译面 `--feature <FEATURE>` 传播）；T038 同趟复验/更新 |
| 42 | affected-pinned-test | `tests/contract/test_feedback_step_reference_form.py` | execute re-pin | T038 | F7：刷新 L39 尺寸注释；`MAX_SECTION_BYTES = 2500` 不变 |
| 43 | affected-pinned-test | `tests/contract/test_docs_step_injection.py` | execute re-pin | T038 | F7：刷新 L163 尺寸注释；`< 2500` 预算不变 |
| 44 | affected-pinned-test | `tests/contract/test_review_p1_recheck_waiver.py` | execute re-pin | T005, T038 | F8：T005 预写红先校验器调用断言并保留 §5 recheck 字面量；T038 同趟复验 |
| 45 | affected-pinned-test | `tests/contract/test_expression_compatibility.py` | execute re-pin | T005, T038 | F10/F12：T005 预写红先 authored allowance（create-checklist 移出 banner-only，新 markers）；T038 同趟复验/更新 |
| 46 | affected-pinned-test | `tests/integration/test_store_layout_migration_us1_us2.py` | execute re-pin | T005, T038 | F5：T005 预写红先修复入口字面量断言并保留 `unknown-residue` 断言；T038 同趟复验 |
| 47 | affected-pinned-test | `tests/integration/test_store_layout_migration_us3_us6.py` | execute re-pin | T005, T038 | F5：同上（三处断言保留），T005 预写红先、T038 同趟复验 |
| 48 | expected-artifact | `.specify/features/127-deterministic-checklist-gate.md` | update | T048 | 详情文件随实现事实同步 |
| 49 | expected-artifact | `.specify/features.md` | update | T048 | 索引 127 行随实现事实同步（表头与数据行同趟） |
| 50 | evidence-sink (class) | `.specify/specs/127-deterministic-checklist-gate/test-evidence/`、`.specify/specs/127-deterministic-checklist-gate/checkpoints/` 与 `.specify/specs/127-deterministic-checklist-gate/checklists/` 下全部文件，加 `.specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt`（spec 根） | produce | T001, T002, T006, T016, T021, T022, T024, T027, T030, T032, T033, T036, T037, T041, T042, T043, T044, T045, T046, T047 | C-39 证据落点类（含后续阶段 dated checklist 产物类与 T002 写出的 spec 根 `coverage-baseline.txt`；族类一行，非 EAS 第 50 成员） |

- **Fact Impact Sweep**: F1–F4 / F9 / F11 / F13 全部 `coincidental`（零命中或既有成员存在性断言）；F5 / F6 / F7 / F8 / F10 的 affected 条目已全部映射到 T005（红先预写）+ T038（同趟复验/更新）的 execute re-pin 行。
- **Action 词表**: `produce` / `update` / `execute re-pin` 按模板；`verify` 用于 plan 阶段（`9be935a54`）已落盘、implement 只消费或复验的成员，以及 requirements/clarify 阶段已落盘的 `requirements.md`（窄扩展，理由为成员集整体早于 tasks 阶段；`requirements.md` 任何阶段只读，C-41）。

## Format

`- [ ] TNNN [P?] [USn?] description with file path`，单行；`[green: contracts/<file>#<C-NN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用带具体任务号的 blockedBy 标签（括号形态归模板 § Format）；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有 pytest + 本地 git CLI），故无 Environment Prerequisites 节。运行期证据落点统一收敛到 `.specify/specs/127-deterministic-checklist-gate/test-evidence/`（plan PA11 证据落点类为 `test-evidence/` + `checkpoints/` + `checklists/` + spec 根 `coverage-baseline.txt`；模板默认的 `notes/` 落点不落盘，以守住 SC-009 允许差异集，等价的 pre-change-measurements / red-first-evidence / quickstart-run 等落在 `test-evidence/`）。

## Premise Verification (generation-time measurements, 2026-12-16)

```text
$ grep -cE '^- \*\*FR-[0-9]{3}\*\*:' .specify/specs/127-deterministic-checklist-gate/requirements.md
28
$ grep -cE '^- \*\*SC-[0-9]{3}\*\*:' .specify/specs/127-deterministic-checklist-gate/requirements.md
9
$ python3 scripts/python/clause_extract.py .specify/specs/127-deterministic-checklist-gate/contracts/*.md
adjacent-distribution-guard.contract.md	form=md-bold-closed	clauses=10   # C-33..C-42
check-rules.contract.md	form=md-bold-closed	clauses=9               # C-08..C-16
engine-interface.contract.md	form=md-bold-closed	clauses=7          # C-01..C-07
lint-rules.contract.md	form=md-bold-closed	clauses=7               # C-17..C-23
template-methodology-wiring.contract.md	form=md-bold-closed	clauses=9  # C-24..C-32
$ awk '/^### Expected Artifact Set/{f=1;next} /^### Mirror Obligations/{f=0} f && /^\| / && !/^\| Member/ && !/^\|--/' .specify/specs/127-deterministic-checklist-gate/plan.md | wc -l
292
$ python3 scripts/python/probe-utils.py --action compile-embeds --check
compile-embeds --check: 87 units, zero drift
$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
$ python3 scripts/python/sync-mirrors.py --check   # tail
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (140 files, byte-identical)
$ python3 .specify/scripts/python/doc-consistency-check.py --faces reader --path templates/checklist-template.md
templates/checklist-template.md:1: reader-declaration-missing: missing or empty reader declaration: readers, reading_scenario
findings: 1
rc=1
$ wc -l templates/checklist-template.md shared/guidelines/checklist-methodology.md skills/internal/create-checklist/SKILL.md skills/internal/sanitize-materials/SKILL.md skills/external/sdd-loop-driver/references/stage-prompts.md
    44 templates/checklist-template.md
   178 shared/guidelines/checklist-methodology.md
   162 skills/internal/create-checklist/SKILL.md
   510 skills/internal/sanitize-materials/SKILL.md
   490 skills/external/sdd-loop-driver/references/stage-prompts.md
$ grep -c 'Readers\|Reading scenario' templates/checklist-template.md
0
$ grep -n 'Soft cap' shared/guidelines/checklist-methodology.md
95:- Soft cap: If raw candidate items > 40, prioritize by risk/impact
$ grep -n '"--feature"' scripts/python/run-determination.py
1664:    identity.add_argument("--feature", default=None,
$ sed -n '103,116p' scripts/python/run-determination.py
ARG_MANIFEST = {
    "determine": {
        "required": ["--unit-id", "--run-id", "--complexity"],
        "source": [
            "--session-file", "--session-rows", "--tool", "--proxy-paths",
            "--token-note", "--elapsed-ms", "--elapsed-note",
            "--names-current", "--names-baseline", "--declared-check",
            "--green-check", "--red-first-refs", "--collected",
            "--prev-user-turn-class", "--unresolved-red", "--red-source",
        ],
    },
$ grep -n 'STAGES = {' skills/external/sdd-loop-driver/scripts/pre-analyze-check.py
99:STAGES = {
$ grep -n 'unknown-residue' src/specify_cli/__init__.py docs/reference/commands/migrate.md
src/specify_cli/__init__.py:4543:                MIGRATE_STORE_DIMENSION, retired, "unknown-residue",
src/specify_cli/__init__.py:4546:                    f"unknown-residue: the retired container holds "
src/specify_cli/__init__.py:5111:        f"unknown-residue: the retired container still holds {len(paths)} path(s) "
src/specify_cli/__init__.py:5119:            MIGRATE_STORE_DIMENSION, retired, "unknown-residue",
docs/reference/commands/migrate.md:83:| unclaimed members remain in the retired container (`draft/`, `git-workflow.md`, user files) | refuse `unknown-residue`, list every remaining path, preserve the container (zero deletion), run outcome `blocked` (exit 3) |
$ wc -l scripts/python/validate-requirements.py scripts/python/validate-tasks.py scripts/python/script_interface_cli.py
  555 scripts/python/validate-requirements.py
  704 scripts/python/validate-tasks.py
  642 scripts/python/script_interface_cli.py
```

- **Traps noted**: `clause_extract.py` counts clause definitions per contract file (42 total, ids contiguous C-01…C-42); a naive `grep -c 'C-'` would over-count prose references and range mentions. The EAS row count 292 comes from the bounded awk slice between `### Expected Artifact Set` and `### Mirror Obligations`; the naive whole-file `grep -c '^| ' .specify/specs/127-deterministic-checklist-gate/plan.md` returns 349 because other tables exist in plan.md.

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 编辑前冻结基线与条款覆盖基线就绪；两条 Setup 行写不同证据文件，可并行。

- [ ] T001 [P] Record pre-change measurements in `.specify/specs/127-deterministic-checklist-gate/test-evidence/pre-change-measurements.md` before any implement edit: re-derive and paste real command outputs for `python3 scripts/python/probe-utils.py --action compile-embeds --check` (87 units, zero drift), `python3 scripts/python/regen-command-copies.py --check` (rc 0), `python3 scripts/python/sync-mirrors.py --check` (rc 0; six pairs byte-identical), `python3 .specify/scripts/python/doc-consistency-check.py --faces reader --path templates/checklist-template.md` (reader-declaration-missing, rc 1), the source anchors (`templates/checklist-template.md` 44 lines with zero Readers/Reading scenario; `shared/guidelines/checklist-methodology.md` 178 lines, soft cap at L95; `skills/internal/create-checklist/SKILL.md` 162 lines), the manifest baseline (`scripts/python/run-determination.py` L103–116 has no `--feature`; parser accepts it at L1664), and engine family sizes (`scripts/python/validate-requirements.py` 555 lines / `scripts/python/validate-tasks.py` 704 lines / `scripts/python/script_interface_cli.py` 642 lines); date 2026-12-16; failure-name baseline path / capture flag / comparison form stay owned by `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated); before this first write run the Pre-Write Ignore Check per `.specify/shared/guidelines/gitignore-discipline.md` § 2–3 with `python3 scripts/python/gitignore-gate.py check-ignore` on candidate paths (expected: scratch path `.specify/.tmp` reads `ignored`; intended deliverable paths read `not-ignored` and are declared intended), recording the verdicts in the same evidence file — 承载 FR-023、FR-025、SC-006、SC-007；验证：file exists with commands, real outputs and 2026-12-16 date; check-ignore reading recorded
- [ ] T002 Re-freeze the clause coverage baseline `.specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt`: `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/127-deterministic-checklist-gate --freeze > .specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt` (read-only engine; corpus excludes this spec), then run accounting `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/127-deterministic-checklist-gate` and write claimed / clause-uncovered / FR-lane readings into `.specify/specs/127-deterministic-checklist-gate/test-evidence/coverage-accounting.txt` — 承载 FR-027、SC-009；验证：freeze rc 0; accounting records claimed clauses 42, clause-uncovered beyond baseline 0, FR lane 28 of 28 (claim-time reading, not a gate verdict)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 三个新测试模块、T005 在受影响既有钉值测试中预写的新行为断言/allowance 与其共同红跑是一切实现与内容编辑的阻塞前提（先红后绿；引擎与各载体缺席时守卫即红）。

**⚠️ CRITICAL**: 任何实现或内容编辑（T007 起）MUST NOT 先于 T006 的红跑发生。

- [ ] T003 [P] Author `tests/unit/test_validate_checklist.py` (deterministic, no-network, stdlib CPython >=3.8, repo `pytestmark` convention for the unit layer): red and green fixtures for `chk-contiguous` (missing number, duplicate, out-of-order, non-zero-padded `CHK1`/`CHK0001`, letter suffix `CHK001a`, malformed rows; clean sequence exit 0; 0 items exit 2), `traceability` (anchors `[Req §...]`/`FR-nnn`/`SC-nnn`/`US-n`/`Edge Case`/`C-nnn` and `TRACE_MARKERS` `[Gap]`/`[Ambiguity]`/`[Conflict]`/`[Assumption]`; 80% ratio passes vs 79% fails; per-item warning; dangling anchor error; missing requirements exit 2), `forbidden-leading` (`Verify`/`Test`/`Confirm`/`Check` word-boundary case-insensitive hits; `Checklist`/`Are ...` no false positive), `file-line` (valid `path:line` passes; missing file, line 0/negative/non-numeric, beyond EOF, path escaping repo root incl. symlink realpath → errors; in-root symlink passes; unresolvable repo → degraded + `repo-unresolvable` warning), `soft-cap` check (default structural mode fifth `checks[]` entry `label=soft-cap`: over cap without `**Overflow**:` yields the warning finding `label=soft-cap-overflow-undeclared`, `severity=warning`, soft-cap entry `status=pass` / `count=1`, top-level `warnings=1`, exit 0 when no error; valid declaration yields zero soft-cap findings with `soft-cap` entry `status=pass` / `count=0` while other error checks still yield exit 1; exactly at cap has `soft-cap` entry `status=pass` / `count=0` without declaration; default-mode `checks[]` contains the five labels `chk-contiguous`/`traceability`/`forbidden-leading`/`file-line`/`soft-cap` in fixed order), lint red/green fixtures for `scope-predicate-drift` (drifted quantifier/condition/subject vs consistent sample), `modal-verb-consistency` (FR missing/variant modal and FR↔SC tier mismatch red; descriptive SC line exempt; inline-code-span examples `must`/`Should` not matched; consistent sample green), and `credential-channel-cross-reference` (dangling / one-way / conflict pairing vs non-triggered sample) — the three lint red fixtures each emit a finding labelled with the rule name and exit 1, and the three lint green fixtures each yield zero findings and exit 0 (C-22); structural error red fixtures exit 1 and clean green fixtures exit 0 while the soft-cap undeclared fixture is warning-only and exits 0, interface probes (`-h`/`--help`/`--version` zero-write single line, unknown option exit 2, exit codes 0/1/2, zero-write, deterministic repeated output), module-level closed constants single-definition checks; MUST NOT modify or weaken any existing test outside the T005-authored red-first assertion additions — 承载 FR-003、FR-004、FR-005、FR-006、FR-007、FR-008、FR-009、FR-010、FR-011、FR-012、FR-013、FR-014、SC-001、SC-002、SC-003；验证：run via read-only `scripts/bash/run-tests.sh --collect-only tests/unit/test_validate_checklist.py` collects successfully
- [ ] T004 [P] Author `tests/contract/test_checklist_validator.py` (`pytestmark = pytest.mark.contract`): CLI / JSON-schema / exit-code / determinism contract against `scripts/python/validate-checklist.py` — positional `<checklist.md>` plus `--requirements <path>`, `--repo <root>`, `--json`, `--lint <RULES>`; `-h`/`--help` four labels (usage/options/side-effects/exit-codes), `--version` single line `<script-name> <framework-version>` resolved at runtime per `pyproject.toml` (floor semantics `>=`), undeclared option exit 2 before any action; `--json` top-level keys strictly `file`/`status` (`ok`/`error`/`degraded`)/`checks` (`{label,status,count}`, status in `pass`/`fail`/`degraded`; per-check `count` = attributed findings error+warning and the sum of counts equals `errors + warnings`; `status` = `fail` iff that check has an error finding, `degraded` only for `file-line` when repo root unresolvable, else `pass` including warning-only `soft-cap` with count 1; default structural mode `checks[]` has five entries in fixed order `chk-contiguous`/`traceability`/`forbidden-leading`/`file-line`/`soft-cap`; lint mode `checks[]` carries one entry per selected deduplicated rule and no structural/soft-cap entries)/`errors`/`warnings`/`findings` (`{label,severity,line,message}`)/`scanned` (`lines`/`items`/`traceable`/`traceability_ratio`); the soft-cap over-cap-undeclared fixture yields `warnings=1`/`errors=0`/exit 0; exit codes 0 (no error, warnings/degraded allowed) / 1 (at least one error) / 2 (input/parse errors incl. checklist missing/non-UTF-8/0 items, requirements missing/unparsable, `--repo` non-directory, invalid `--lint` rule, unknown option); zero-write side effects and byte-identical repeated stdout; human-readable output isomorphic with JSON; lint-mode parity assertions: `--lint <rule>` repeated or comma-enumerated and `all` deduplicate preserving order, selected rule names are the `checks[].label` / `findings[].label`, and lint mode keeps the identical positional/`--requirements`/`--repo`/`--json`/`-h`/`--help`/`--version`/unknown-option/exit-code-0-1-2/zero-write surface and JSON schema as the structural mode (invalid rule name exits 2; C-07/C-23) — 承载 FR-004、FR-010、FR-025、SC-001、SC-002；验证：run via read-only `scripts/bash/run-tests.sh --collect-only tests/contract/test_checklist_validator.py` collects successfully
- [ ] T005 [P] Author `tests/contract/test_checklist_gate.py` (`pytestmark = pytest.mark.contract`): structural guards — assert against `templates/checklist-template.md` and its mirror that non-empty `**Readers**:` / `**Reading scenario**:` lines sit within the first 40 non-empty lines, outside fenced blocks, in exact `READER_MARKERS` syntax, with no spec-local `[[STR-NNN]]` placeholders, and that a minimal checklist derived from the template passes `doc-consistency-check.py --faces reader --path <checklist>` (exit 0) while delete-line / clear-value mutation probes yield `reader-declaration-missing` (exit 1); assert against `shared/guidelines/checklist-methodology.md` soft-cap convergence rules with `**Overflow**:` declaration syntax, the four structural check, soft-cap check (`soft-cap` checks label / `soft-cap-overflow-undeclared` finding label), and three lint rule narratives, at least one red and green example pair per check and per lint, and engine constants referenced by path + constant name with no second vocabulary/threshold list; assert against the compiled create-checklist Wrap-up Run Determination line that it carries `--feature <FEATURE>`; assert against `skills/internal/sanitize-materials/SKILL.md` the literal `/speckit.sanitize --lane layout` in its layout/migration guidance; assert against `src/specify_cli/__init__.py` two `unknown-residue` refusal reasons and against `docs/reference/commands/migrate.md` its `unknown-residue` row that both point to the same literal; assert against `skills/external/sdd-loop-driver/references/stage-prompts.md` § Deterministic Gates the checklist U4 pointer line; fresh `specify init` fixture receives updated template/methodology/validator; fan-out enumeration matches the `AUTO-GENERATED` banner set and `regen-command-copies.py` directories; also author the pre-implementation red-first new-behavior assertions in the five affected existing pinned tests that receive assertions/allowance (the two comment-only size-refresh files stay with T038) — in `tests/contract/test_compile_propagation_order.py` add the manifest `--feature` assertion (against `scripts/python/run-determination.py` `ARG_MANIFEST["determine"]["source"]`) and the compiled-face `--feature <FEATURE>` propagation assertion; in `tests/contract/test_review_p1_recheck_waiver.py` add the validator-call assertion while keeping all §5 recheck literals; in `tests/contract/test_expression_compatibility.py` move `skills/internal/create-checklist/SKILL.md` out of `_FEATURE_087_BANNER_ONLY` into an authored `ALLOWED_POST_BASELINE_CHANGES` entry with new content markers; in `tests/integration/test_store_layout_migration_us1_us2.py` and `tests/integration/test_store_layout_migration_us3_us6.py` add the repair-entry literal assertion while keeping existing `unknown-residue` assertions; these new assertions MUST be red before implementation (missing subject/marker) and green after it, with no weakening of existing assertions — 承载 FR-014、FR-015、FR-016、FR-017、FR-018、FR-019、FR-020、FR-021、FR-024、FR-025、SC-002、SC-003、SC-004、SC-005、SC-006；验证：run via read-only `scripts/bash/run-tests.sh --collect-only tests/contract/test_checklist_gate.py tests/contract/test_compile_propagation_order.py tests/contract/test_review_p1_recheck_waiver.py tests/contract/test_expression_compatibility.py tests/integration/test_store_layout_migration_us1_us2.py tests/integration/test_store_layout_migration_us3_us6.py` collects successfully
- [ ] T006 [blockedBy: T003,T004,T005] Red run before any implementation or content edit: run the three new modules plus the five affected existing pinned modules carrying T005's pre-authored red-first new-behavior assertions through the unique entrance `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_validate_checklist.py tests/contract/test_checklist_validator.py tests/contract/test_checklist_gate.py tests/contract/test_compile_propagation_order.py tests/contract/test_review_p1_recheck_waiver.py tests/contract/test_expression_compatibility.py tests/integration/test_store_layout_migration_us1_us2.py tests/integration/test_store_layout_migration_us3_us6.py` on the tree where the engine, template lines, methodology rules, skill wiring, driver pointer and repairs are still absent, capture command + full output + exit status once into `.specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-2026-12-16.txt`; verify every failure reason is a missing subject or missing not-yet-implemented behavior (engine absent; required literal/line, manifest `--feature` entry, validator call or allowance marker absent), never import/regex/fixture errors; write the five-key `## Red-run record — ` block per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary into `.specify/specs/127-deterministic-checklist-gate/verification.md` and the same run record into `.specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-evidence.md` pointing at the capture file so the red-first evidence covers every new assertion — 承载 FR-003、FR-009、FR-015、FR-025、SC-001、SC-002、SC-003；验证：red capture exists with nonzero exit status and named failing tests

---

## Phase 3: User Story 2 - 确定性 checklist 校验器：CHK 连续性、可追溯、禁起首、`file:line` (Priority: P1)

**Goal**: 只读、确定性、标准库的引擎 `scripts/python/validate-checklist.py` 交付默认结构模式五项检查（四项结构检查 + soft-cap 检查）与完整接口契约（位置参数、`--requirements`、`--repo`、`--json`、`-h/--help`、`--version`、未知选项退出 2、退出码 0/1/2、零写盘），闭合词汇/阈值为模块级常量唯一定义点。

**Independent Test**: 红/绿 fixture 驱动引擎：种子化的缺号、重复、乱序、禁起首、悬空追溯引用、越界 `file:line` 各自判红；干净 checklist 判绿；`-h`/`--help`/`--version` 与未知选项按契约响应；`--json` 顶层 schema 严格一致。

- [ ] T007 [US2] [blockedBy: T006] Implement the engine carrier and CLI surface in `scripts/python/validate-checklist.py`: read-only single-process stdlib-only engine on CPython >=3.8, no network, zero disk writes, deterministic; positional `<checklist.md>` (required) plus `--requirements <path>` (default derivation: checklist under `checklists/` → parent.parent/requirements.md, else sibling requirements.md; explicit or derived missing/unreadable/non-UTF-8/unparsable exits 2), `--repo <root>` (must be an existing directory else exit 2; default nearest ancestor containing `.git` file or dir), `--json`, `--lint <RULES>` surface; `-h`/`--help` and `--version` via `scripts/python/script_interface_cli.py` answered before any action/write (`--version` single line `<script-name> <framework-version>` read at runtime per `pyproject.toml`); undeclared option rejected with exit 2 before acting; input errors exit 2 (checklist missing/unreadable/non-UTF-8/0 items) — 承载 FR-003、FR-004、SC-001，[green: contracts/engine-interface.contract.md#C-01] [green: contracts/engine-interface.contract.md#C-02] [green: contracts/engine-interface.contract.md#C-03] [green: contracts/engine-interface.contract.md#C-04]
- [ ] T008 [US2] [blockedBy: T007] Implement report assembly in `scripts/python/validate-checklist.py`: default structural mode `checks` array in fixed order `chk-contiguous`, `traceability`, `forbidden-leading`, `file-line`, `soft-cap` (`{label, status, count}` with `pass`/`fail`/`degraded`; `count` = attributed findings error+warning; `status` = `fail` iff that check has an error finding, `degraded` for `file-line` only when repo root unresolvable, else `pass` including warning-only `soft-cap` with count 1), `findings` (`{label, severity, line, message}`) sorted by `(line, emission order)`, `errors`/`warnings` counts, `status` derivation per C-06 precedence (`error` if any error finding, else `degraded` if any degraded check such as file-line repo-unresolvable, else `ok`), `scanned` `{lines, items, traceable, traceability_ratio}` (4-decimal rounding, integer cross-multiplication ratio test), strict top-level JSON keys `file`/`status`/`checks`/`errors`/`warnings`/`findings`/`scanned`, human-readable isomorphic summary with per-check verdict and numbered findings, exit codes 0 (no error, warnings/degraded allowed) / 1 (at least one error) / 2 (input/parse error) — 承载 FR-004、SC-001，[green: contracts/engine-interface.contract.md#C-05] [green: contracts/engine-interface.contract.md#C-06]
- [ ] T009 [US2] [blockedBy: T008] Implement `chk-contiguous` and checklist item recognition in `scripts/python/validate-checklist.py`: recognize checkbox items outside fenced code blocks (`- [ ] CHK###` / `- [x] CHK###`, `- [X]` accepted) via canonical `CHK` + three zero-padded digits form; require numbering from `CHK001` contiguous, unique, ascending in document order; report per-item error findings with line numbers for missing numbers, duplicates, out-of-order, non-three-digit zero-padding (`CHK1`/`CHK0001`), letter suffix (`CHK001a`), malformed row format (missing space or id) without normalizing away; 0 items exits 2 — 承载 FR-005、SC-001，[green: contracts/check-rules.contract.md#C-08]
- [ ] T010 [US2] [blockedBy: T009] Implement `traceability` in `scripts/python/validate-checklist.py`: each item carries at least one trace element — requirement anchors (`[Req §...]`, `FR-nnn`, `SC-nnn`, `US-n` / `User Story n`, `Edge Case(s)`, contract clause `C-nnn`) or explicit gap markers from closed `TRACE_MARKERS` (`[Gap]`/`[Ambiguity]`/`[Conflict]`/`[Assumption]`); traceability ratio = items carrying any trace element / total items with floor `TRACEABILITY_FLOOR_PERCENT` tested by integer cross-multiplication (80% passes, 79% fails as error finding); per-item missing trace → warning finding with line number; when `requirements.md` parses, every referenced FR/SC/§/US/Edge Case/contract anchor MUST resolve to a definition or section and dangling anchors are error findings; missing/unparsable `requirements.md` exits 2 — 承载 FR-006、FR-014、SC-001，[green: contracts/check-rules.contract.md#C-09] [green: contracts/check-rules.contract.md#C-10]
- [ ] T011 [US2] [blockedBy: T010] Implement `forbidden-leading` in `scripts/python/validate-checklist.py`: take each item's body text after the CHK identifier, skip leading whitespace/punctuation, match the first word case-insensitively on word boundaries against closed `FORBIDDEN_LEADING = {Verify, Test, Confirm, Check}`; hits are error findings with line numbers; `Checklist`-style words that only start with a forbidden token MUST NOT be flagged; question-form items (`Are ...`) pass without false positives — 承载 FR-007、SC-001，[green: contracts/check-rules.contract.md#C-11]
- [ ] T012 [US2] [blockedBy: T011] Implement `file-line` in `scripts/python/validate-checklist.py`: parse `<repo-relative path with extension>:<line>` references in item lines, resolve against the repo root (`--repo` or nearest `.git` ancestor), assert file exists and line number is within `1..file line count`; missing file, line <= 0 / non-numeric / beyond EOF, path escaping repo root (including symlink realpath target) → error finding with line number; in-root symlink targets pass; unresolvable repo root → `file-line` check `degraded` + `label=repo-unresolvable` `severity=warning` finding and total `status=degraded` when no error finding (with any error finding total `status=error` per C-06; exit 0 when no error) — 承载 FR-008、SC-001，[green: contracts/check-rules.contract.md#C-12] [green: contracts/check-rules.contract.md#C-13]
- [ ] T013 [US2] [blockedBy: T012] Implement the `soft-cap` `checks[]` entry (default structural mode fifth entry, label `soft-cap`) and soft-cap handling in `scripts/python/validate-checklist.py`: threshold owned solely by `SOFT_CAP_ITEMS`; item count <= cap needs no declaration (`soft-cap` entry `status=pass`, `count=0`); when over cap, recognize a non-empty declaration line starting with `**Overflow**:` only within the header meta block (before the first `##`); a valid declaration yields zero soft-cap findings (`soft-cap` entry `status=pass`, `count=0`) without exempting other checks' error findings (total exit code follows total error count); over cap without a valid declaration yields a warning finding `label=soft-cap-overflow-undeclared`, `severity=warning` (`soft-cap` entry `status=pass`, `count=1`; counted in `warnings`) that does not change the error-driven exit code; no second numeric hard cap; `scanned.items` matches the item count — 承载 FR-016、SC-003，[green: contracts/check-rules.contract.md#C-14]
- [ ] T014 [US2] [blockedBy: T013] Establish the engine's module-level closed constants as the single machine-readable definition point in `scripts/python/validate-checklist.py`: `FORBIDDEN_LEADING`, `TRACE_MARKERS`, `MODAL_VERBS` with three tiers, `CREDENTIAL_TERMS`, `CHANNEL_TERMS`, `QUANTIFIERS`, `CONDITION_LEADERS`, `QUESTION_AUXILIARIES`, `PREDICATE_LEADERS`, `TRACEABILITY_FLOOR_PERCENT`, `SOFT_CAP_ITEMS`, `LINT_RULES`, and the check label tuple (`chk-contiguous`, `traceability`, `forbidden-leading`, `file-line`, `soft-cap`); each vocabulary/threshold appears once in the module; methodology narrative references path + constant name only (no second copy) — 承载 FR-014、SC-002，[green: contracts/check-rules.contract.md#C-15]
- [ ] T015 [US2] [blockedBy: T014] Finalize scanning invariants in `scripts/python/validate-checklist.py`: fenced code-block lines excluded from item recognition, meta declaration recognition and anchor extraction; `## Clarifications` sections excluded from every lint comparison; findings output deterministically sorted by `(line, emission order)`; `scanned.items` equals item candidate rows including format-violating rows and `scanned.traceable` equals items carrying a trace element; checklist items are the only endpoints for `forbidden-leading` and `file-line` — 承载 FR-005、FR-006、FR-008，[green: contracts/check-rules.contract.md#C-16]
- [ ] T016 [US2] [blockedBy: T015] Verify US2 green: run through the unique entrance (`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`) the US2 behavior subset of read-only `tests/unit/test_validate_checklist.py` (four structural checks + soft-cap fixtures, exit codes 0/1/2, help/version/unknown-option, zero-write) and the engine interface subset of read-only `tests/contract/test_checklist_validator.py` (node-id selection); record output in `.specify/specs/127-deterministic-checklist-gate/test-evidence/us2-guard-run.txt`; confirm SC-001 assertions are green — 承载 FR-003、FR-004、FR-005、FR-006、FR-007、FR-008、FR-009、SC-001

**Checkpoint**: US2 独立可验——四项结构检查红/绿与 soft-cap 检查边界（`soft-cap` checks 条目）成立，接口/退出码/`--json` schema 与零写盘契约通过。

---

## Phase 4: User Story 3 - 机械 lint：scope predicate 漂移、modal-verb 一致性、credential-channel 交叉引用 (Priority: P1)

**Goal**: 同一引擎的 `--lint <rule|all>` 模式承载三条机械 lint，闭合词汇与阈值同源单一常量拥有，规则口径与红/绿示例落方法指引 owner 页。

**Independent Test**: 三条 lint 各自的红 fixture 产生以规则名为 label 的 finding 且退出 1、绿 fixture 零 finding 退出 0；`--lint` 模式接口与 JSON schema 与校验器同形。

- [ ] T017 [US3] [blockedBy: T015] Implement the `--lint <RULES>` selection mode in `scripts/python/validate-checklist.py`: accepted closed rule names `scope-predicate-drift`, `modal-verb-consistency`, `credential-channel-cross-reference` plus aggregate `all` (repeatable or comma-enumerated, deduplicated preserving order); without `--lint` run the default structural mode five checks — the four structural checks (`chk-contiguous`, `traceability`, `forbidden-leading`, `file-line`) plus the soft-cap check (`checks[].label` = `soft-cap`, finding label `soft-cap-overflow-undeclared`) — with `checks[]` in that fixed order; with `--lint` run only the selected lint rules (no structural or soft-cap checks) with the rule name as `checks[].label` and `findings[].label`; closed-set violations exit 2; same positional/`--requirements`/`--repo`/`--json`/help/version/unknown-option/exit-code/zero-write surface — 承载 FR-010、FR-014、SC-002，[green: contracts/engine-interface.contract.md#C-07]
- [ ] T018 [US3] [blockedBy: T017] Implement `scope-predicate-drift` in `scripts/python/validate-checklist.py`: extract three predicate dimensions from FR/SC definition lines and checklist items — `quantifier` (closed `QUANTIFIERS`), `condition` (closed `CONDITION_LEADERS` clauses cut at comma/semicolon/sentence end), `subject` (phrase before first canonical modal on definition lines; for question items after `QUESTION_AUXILIARIES` up to first `PREDICATE_LEADERS` word); normalization key = ASCII lowercase, strip Markdown/backticks, collapse whitespace, trim trailing punctuation; comparison pairs = referenced FR/SC vs checklist item anchors (`FR-nnn`/`SC-nnn`/`Req §...`) and paired FR vs carried SC (`承载：`/`承载` list or FR naming SC); report `label=scope-predicate-drift` error finding naming both source and target line numbers only when both sides have non-empty extraction on a dimension and normalized sets differ (question-item omission / one-sided absence does not report); `## Clarifications` and narrative lines excluded — 承载 FR-011、SC-002，[green: contracts/lint-rules.contract.md#C-17] [green: contracts/lint-rules.contract.md#C-18]
- [ ] T019 [US3] [blockedBy: T018] Implement `modal-verb-consistency` in `scripts/python/validate-checklist.py`: closed `MODAL_VERBS` with three strength tiers (strong `MUST`/`MUST NOT`/`SHALL`/`SHALL NOT`; medium `SHOULD`/`SHOULD NOT`; weak `MAY`); exclude inline code spans (backtick-delimited text) and fenced code blocks from extraction and judgment (rule examples `must`/`Should` inside code spans never match); over FR/SC definition lines excluding `## Clarifications`, report the missing-canonical-modal finding only on FR definition lines (descriptive SC definition lines without a modal are exempt), and report lowercase/mixed-case variant findings (`must`, `Should`) on definition lines; when an FR and its carried SC or referencing checklist item both carry canonical modals in different tiers, report a finding naming both line numbers (an SC definition line participates in the tier comparison only when both ends carry canonical modals); narrative lines and question-form checklist items without canonical modal do not participate — 承载 FR-012、SC-002，[green: contracts/lint-rules.contract.md#C-19]
- [ ] T020 [US3] [blockedBy: T019] Implement `credential-channel-cross-reference` in `scripts/python/validate-checklist.py`: closed trigger sets `CREDENTIAL_TERMS = {credential, credentials, 凭据}` and `CHANNEL_TERMS = {channel, channels, 通道}` (ASCII case-insensitive word-boundary, CJK substring) over FR/SC definition lines excluding `## Clarifications`; every referenced FR/SC/§ anchor in a triggered line MUST resolve (dangling → finding); credential-triggered lines referencing channel-triggered lines (or reverse) form a declared pairing that MUST cross-reference back (one-way missing → finding), and a referenced line pointing to another complementary-trigger line or itself is a conflict finding; non-triggered lines produce no finding; all findings emit `label=credential-channel-cross-reference` naming trigger and target line numbers — 承载 FR-013、SC-002，[green: contracts/lint-rules.contract.md#C-20] [green: contracts/lint-rules.contract.md#C-21]
- [ ] T021 [US3] [blockedBy: T020] Verify lint red/green fixtures green: run the lint fixture subset (three lint red/green fixtures authored in T003) of read-only `tests/unit/test_validate_checklist.py` through the unique entrance (`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`) and confirm each of the three lint rules produces a finding carrying the rule-name label on its red fixture with exit 1 and zero findings with exit 0 on its green fixture, deterministic and no-network; record output in `.specify/specs/127-deterministic-checklist-gate/test-evidence/us3-guard-run.txt` — 承载 FR-009、FR-010、FR-014、SC-002，[green: contracts/lint-rules.contract.md#C-22]
- [ ] T022 [US3] [blockedBy: T021] Verify lint interface parity: run the lint-mode parity subset (assertions authored in T004) of read-only `tests/contract/test_checklist_validator.py` through the unique entrance and confirm same positional/`--requirements`/`--repo`/`--json`/`-h`/`--help`/`--version`/unknown-option rejection/exit codes 0/1/2/zero-write and identical JSON schema with rule names as labels; record output in `.specify/specs/127-deterministic-checklist-gate/test-evidence/us3-lint-interface.txt` — 承载 FR-010、SC-002，[green: contracts/lint-rules.contract.md#C-23]

**Checkpoint**: US3 独立可验——三条 lint 红/绿 fixture 与接口契约同形成立。

---

## Phase 5: User Story 4 - checklist 模板与方法指引缺口收敛 (Priority: P1)

**Goal**: `templates/checklist-template.md` 携带非空 `**Readers**:` / `**Reading scenario**:` 两行（前 40 非空行、围栏外、精确 `READER_MARKERS` 语法、分发中立）；`shared/guidelines/checklist-methodology.md` 加法保留既有章节并收敛 soft cap 冲突（`**Overflow**:` 声明让位），新增校验/lint 规则叙述与红/绿示例并只按指针引用引擎常量。

**Independent Test**: 模板派生最小 checklist 经 `doc-consistency-check.py --faces reader` 首跑 pass（删行/清值变异判红）；方法指引含 soft-cap 规则、规则/示例与指针，其它载体无第二份词表/阈值。

- [ ] T023 [US4] [blockedBy: T006] Edit `templates/checklist-template.md`: add two non-empty reader declaration lines `**Readers**:` and `**Reading scenario**:` into the header meta block within the first 40 non-empty lines and outside fenced code blocks, matching the exact `READER_MARKERS` syntax (half-width or full-width colon, value non-empty after strip); template stays distribution-neutral with no spec-local `[[STR-NNN]]` placeholders or other spec-specific tokens; existing sections and sample skeleton preserved — 承载 FR-015、SC-003，[green: contracts/template-methodology-wiring.contract.md#C-24]
- [ ] T024 [US4] [blockedBy: T023] Verify the template reader face: before creating the sanctioned temp root under `.specify/.tmp/`, run `python3 scripts/python/gitignore-gate.py check-ignore .specify/.tmp/<temp-root>` expecting verdict `ignored` (exit 0) per `.specify/shared/guidelines/gitignore-discipline.md` § 2–3; materialize a minimal checklist from `templates/checklist-template.md` in that sanctioned temp root (cleaned in the same operation), run `python3 scripts/python/doc-consistency-check.py --faces reader --path <derived checklist>` expecting exit 0 (`G-checklist-reader` pass), and run two mutation probes (delete either declaration line; clear its value) each expecting `reader-declaration-missing` exit 1; record readings (including the check-ignore verdict) in `.specify/specs/127-deterministic-checklist-gate/test-evidence/template-reader-check.txt` — 承载 FR-015、SC-003，[green: contracts/template-methodology-wiring.contract.md#C-25]
- [ ] T025 [US4] [blockedBy: T006] Edit `shared/guidelines/checklist-methodology.md` additively to converge the soft cap conflict: keep existing sections (Core Concept, Category Structure, How To Write Checklist Items, Content Consolidation Rules, Prohibited Patterns, Required Patterns, Example Checklist Types, Anti-Examples) preserved and non-conflicting; state the threshold by referencing the engine constant `SOFT_CAP_ITEMS` in `scripts/python/validate-checklist.py` (no restated number copy); at-or-under the cap needs no declaration (`soft-cap` entry `status=pass`, `count=0`); over the cap when covering FR/SC and delivery/task ranges the soft cap yields deterministically — the header meta block carries a non-empty `**Overflow**:` declaration line with reason and coverage map; a valid declaration yields zero soft-cap findings (not exempting structural/lint error findings; total exit code follows total error count); an over-cap checklist without declaration yields the `soft-cap-overflow-undeclared` warning (`soft-cap` entry `status=pass`, `count=1`; exit code unchanged); no second numeric hard cap; historical dated checklists are not rescanned — 承载 FR-016、SC-003，[green: contracts/template-methodology-wiring.contract.md#C-26]
- [ ] T026 [US4] [blockedBy: T025] Edit `shared/guidelines/checklist-methodology.md` (additive) to carry the validator/lint rule narrative: the four structural checks (chk-contiguous, traceability, forbidden-leading, file-line), the soft-cap check (`soft-cap` checks label / `soft-cap-overflow-undeclared` finding label), the three mechanical lints (scope-predicate-drift, modal-verb-consistency, credential-channel-cross-reference) with their rule names and scope, the `**Overflow**:` declaration syntax, and at least one red/green example pair per check and per lint; cite engine closed vocabularies/thresholds only by path + constant name (`scripts/python/validate-checklist.py`, `FORBIDDEN_LEADING`, `TRACE_MARKERS`, `MODAL_VERBS`, `CREDENTIAL_TERMS`, `CHANNEL_TERMS`, `QUANTIFIERS`, `CONDITION_LEADERS`, `TRACEABILITY_FLOOR_PERCENT`, `SOFT_CAP_ITEMS`) without restating a second vocabulary/threshold list — 承载 FR-014、FR-017、SC-002、SC-003，[green: contracts/template-methodology-wiring.contract.md#C-27]
- [ ] T027 [US4] [blockedBy: T026] Verify US4 guards: run the template/methodology subset of read-only `tests/contract/test_checklist_gate.py` through the unique entrance (`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`) and record output in `.specify/specs/127-deterministic-checklist-gate/test-evidence/us4-guard-run.txt`; confirm reader-face pass + mutation red, soft-cap convergence and rule/example assertions are green — 承载 FR-014、FR-015、FR-016、FR-017、SC-002、SC-003

**Checkpoint**: US4 独立可验——模板 reader 面首跑 pass 且变异判红；soft-cap 规则与规则/示例落 owner 页。

---

## Phase 6: User Story 5 - checklist 阶段接线与 driver U4 确定性算子裁定 (Priority: P2)

**Goal**: `create-checklist` 生成后调用校验器并落 verdict 证据；checklist 阶段确定性算子边界被显式裁定并记录（`pre-analyze --stage` 三值不变 + driver 一行 checklist U4 指针）；`create-checklist` Wrap-up 的 `--feature` 在生成源补齐并经 compile → regen → sync 全量传播。

**Independent Test**: 技能正文含调用与退出码处置、证据路径；编译后 Wrap-up 行含 `--feature <FEATURE>` 且 `compile-embeds --check` 零漂移；边界裁定记录在位。

- [ ] T028 [US5] [blockedBy: T016] Edit `skills/internal/create-checklist/SKILL.md`: after generating the checklist and before the report, invoke `python3 .specify/scripts/python/validate-checklist.py <new checklist> --requirements <requirements.md> --json`; on exit 1 fix the checklist and rerun until exit 0 before reporting; on exit 2 stop as an input error and report; write exit code, errors/warnings counts and overall verdict into the skill report and write the `--json` payload to `<spec-dir>/test-evidence/checklist-validator-<checklist-stem>.json`; converge threshold wording (traceability floor, forbidden leading, soft cap) to pointers to the methodology owner page and engine constants without numeric duplicates; preserve §5 append-only recheck literals (`recheck-<date>-<topic>.md`, `append-only`, `NEW file`, `requirement line`, `MUST NOT`, `refresh`, `in place`, `history`) — 承载 FR-018、SC-004，[green: contracts/template-methodology-wiring.contract.md#C-28]
- [ ] T029 [US5] [blockedBy: T028] Edit `templates/commands/checklist.md`: converge the checklist threshold wording (the `≥80%` traceability and soft cap numeric copies in Outputs) to owner pointers (methodology owner page + engine constants), keeping the command entry, behavior and §5 recheck form unchanged; regenerate all per-tool command copies with `python3 scripts/python/regen-command-copies.py` across the four existing tool directories (`.claude/commands`, `.github/prompts`, `.opencode/command`, `.qoder/commands`) — 承载 FR-018、FR-022、SC-003，[green: contracts/template-methodology-wiring.contract.md#C-29]
- [ ] T030 [US5] [blockedBy: T006] Record the checklist-stage deterministic boundary and add the driver pointer: confirm `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` `--stage` roster stays requirements/plan/tasks (unchanged, not extended to checklist); add one pointer line to `skills/external/sdd-loop-driver/references/stage-prompts.md` § Deterministic Gates for checklist U4 — re-run `python3 .specify/scripts/python/validate-checklist.py <new checklist> --requirements <spec-dir>/requirements.md --json` and require exit 0 with `status=ok`; write the boundary adjudication to `.specify/specs/127-deterministic-checklist-gate/test-evidence/boundary-record.txt` — 承载 FR-019、SC-004，[green: contracts/template-methodology-wiring.contract.md#C-30]
- [ ] T031 [US5] [blockedBy: T029,T030] Fix the Wrap-up `--feature` at the generation source: add `--feature` to `ARG_MANIFEST["determine"]["source"]` in `scripts/python/run-determination.py` (parser already accepts it; `--feature-id` stays parser-only); MUST NOT hand-edit AUTO-GENERATED compiled segments; then propagate in fixed order — `python3 scripts/python/probe-utils.py --action compile-embeds` (recompiles 87 compiled units rendering `--feature <FEATURE>`), `python3 scripts/python/regen-command-copies.py` (108 per-tool copies), `python3 scripts/python/sync-mirrors.py --write` (mirrors incl. 60 skill mirrors) — 承载 FR-020、FR-023、SC-004，[green: contracts/adjacent-distribution-guard.contract.md#C-33]
- [ ] T032 [US5] [blockedBy: T031] Verify the compiled fan-out propagation: run `python3 scripts/python/probe-utils.py --action compile-embeds --check` expecting 87 units zero drift and confirm every compiled unit (27 command templates + 60 skill `SKILL.md`) renders `--feature <FEATURE>`; run `python3 scripts/python/regen-command-copies.py --check` expecting rc 0 and confirm the 108 per-tool copies carry it; confirm the 60 skill mirrors updated; record readings in `.specify/specs/127-deterministic-checklist-gate/test-evidence/compiled-fanout.txt` — 承载 FR-020、FR-023、SC-004、SC-006，[green: contracts/adjacent-distribution-guard.contract.md#C-34]
- [ ] T033 [US5] [blockedBy: T032] Verify US5: run the create-checklist wiring/boundary/compile subset of read-only `tests/contract/test_checklist_gate.py` through the unique entrance (`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`); confirm the compiled create-checklist Wrap-up Run Determination line carries `--feature <FEATURE>` (not `--feature-id`) and the boundary record exists; record output in `.specify/specs/127-deterministic-checklist-gate/test-evidence/us5-guard-run.txt` — 承载 FR-018、FR-019、FR-020、SC-004

**Checkpoint**: US5 独立可验——接线调用点/verdict 证据/边界裁定在位，编译面 `--feature <FEATURE>` 零漂移。

---

## Phase 7: User Story 6 - 相邻修复：sanitize unknown-residue 修复入口 (Priority: P2)

**Goal**: `sanitize-materials` 技能的 layout/migration 指引逐字点名 `/speckit.sanitize --lane layout` 为 migrate `unknown-residue` 修复入口（与 L1–L4 / archive-not-delete 一致）；`specify migrate` 两处拒绝理由与 migrate 命令文档同指该字面量（纯文本对齐，语义不变）。

**Independent Test**: 检索技能（及镜像）与 refusal/doc 文本中的字面量 `/speckit.sanitize --lane layout` 且语境为 `unknown-residue` 修复入口；守卫测试断言该字面量；migrate 既有断言不变。

- [ ] T034 [US6] [blockedBy: T006] Edit `skills/internal/sanitize-materials/SKILL.md` layout/migration guidance to name the migrate `unknown-residue` repair entry verbatim as `/speckit.sanitize --lane layout` (literal), consistent with layout lane L1–L4 convergence and archive-not-delete; preserve existing lane markers and sections — 承载 FR-021、SC-005，[green: contracts/adjacent-distribution-guard.contract.md#C-35]
- [ ] T035 [US6] [blockedBy: T034] Align the migrate refusal text and docs: update the two `unknown-residue` refusal reasons in `src/specify_cli/__init__.py` and the `unknown-residue` row in `docs/reference/commands/migrate.md` to point to the same repair entry `/speckit.sanitize --lane layout`; text-only alignment preserving zero deletion, container preservation, exit 3 semantics and existing assertions — 承载 FR-021、SC-005，[green: contracts/adjacent-distribution-guard.contract.md#C-36]
- [ ] T036 [US6] [blockedBy: T035] Verify US6: run the sanitize/migrate subset of read-only `tests/contract/test_checklist_gate.py` through the unique entrance (`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`) and grep the repair-entry literal in the source skill and refusal texts; record output in `.specify/specs/127-deterministic-checklist-gate/test-evidence/us6-guard-run.txt` — 承载 FR-021、SC-005

**Checkpoint**: US6 独立可验——修复入口字面量在技能、refusal 报文与文档三面同指。

---

## Phase 8: User Story 7 - 双身份镜像、分发与测试守卫 (Priority: P2)

**Goal**: 框架源修改经既有生成器同步到 `.specify/` 镜像与 per-tool 副本；定向守卫全绿且受影响既有钉值测试同趟更新不削弱；fresh `specify init` fixture 收到更新后的模板、方法指引与校验器。

**Independent Test**: 三条 `--check` 相对编辑前基线零新增漂移且触碰镜像逐字节一致；fresh init fixture 产物齐备；定向/相关套件相对冻结基线失败名零新增。

- [ ] T037 [US7] [blockedBy: T022,T024,T027,T033,T036] Verify all new guards green: run read-only `tests/unit/test_validate_checklist.py`, read-only `tests/contract/test_checklist_validator.py`, read-only `tests/contract/test_checklist_gate.py` through the unique entrance (`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --names-out <file>`); confirm all pass with zero failures and record outputs in `.specify/specs/127-deterministic-checklist-gate/test-evidence/us7-new-guards.txt` — 承载 FR-009、FR-014、FR-025、SC-001、SC-002、SC-003、SC-004、SC-005、SC-006、SC-007，[green: contracts/adjacent-distribution-guard.contract.md#C-37]
- [ ] T038 [US7] [blockedBy: T037,T005] Re-pin the seven affected existing pinned tests in the same trip without weakening assertions (5 files carry new behavior assertions/allowance pre-authored red-first in T005; 2 files carry comment-only size refreshes): verify and, only if the implemented behavior differs, update the expected values/allowance markers of the T005-authored assertions — `tests/contract/test_compile_propagation_order.py` (manifest `--feature` and compiled-face `--feature <FEATURE>` propagation), `tests/contract/test_review_p1_recheck_waiver.py` (validator-call assertion; keep all §5 recheck literals), `tests/contract/test_expression_compatibility.py` (`skills/internal/create-checklist/SKILL.md` moved out of `_FEATURE_087_BANNER_ONLY` into an authored `ALLOWED_POST_BASELINE_CHANGES` entry with new content markers), `tests/integration/test_store_layout_migration_us1_us2.py` and `tests/integration/test_store_layout_migration_us3_us6.py` (keep existing `unknown-residue` assertions plus the repair-entry literal assertion); refresh stale size comments only in `tests/contract/test_feedback_step_reference_form.py` (L39 `~2135 B`; `MAX_SECTION_BYTES = 2500` unchanged) and `tests/contract/test_docs_step_injection.py` (L163 `~1777 B`; `< 2500` unchanged); rerun all seven modules through the unique entrance and record the same-trip re-pin reading — 承载 FR-025、SC-007，[green: contracts/adjacent-distribution-guard.contract.md#C-38]
- [ ] T039 [US7] [blockedBy: T038] Verify fresh `specify init` distribution: before creating the sanctioned temp root under `.specify/.tmp/`, run `python3 scripts/python/gitignore-gate.py check-ignore .specify/.tmp/<temp-root>` expecting verdict `ignored` (exit 0) per `.specify/shared/guidelines/gitignore-discipline.md` § 2–3; in that sanctioned temp root (cleaned in the same operation) create a fresh `specify init` fixture through the existing `copy_tree_with_rewrite` path and assert the project receives the updated `templates/checklist-template.md` (with Readers/Reading scenario lines), `shared/guidelines/checklist-methodology.md` (soft-cap convergence + rules/examples), and `scripts/python/validate-checklist.py`; confirm init distribution semantics unchanged; record the manifest reading (including the check-ignore verdict) in `.specify/specs/127-deterministic-checklist-gate/test-evidence/init-distribution.txt` — 承载 FR-024、SC-006，[green: contracts/template-methodology-wiring.contract.md#C-31]
- [ ] T040 [US7] [blockedBy: T039] Final source-first sync and mirror parity: run `python3 scripts/python/probe-utils.py --action compile-embeds --check`, `python3 scripts/python/regen-command-copies.py --check`, `python3 scripts/python/sync-mirrors.py --write` then `python3 scripts/python/sync-mirrors.py --check`; confirm no NEW drift against the T001 pre-edit baseline and `cmp` byte-identical for each touched source/mirror pair (incl. `.specify/scripts/python/validate-checklist.py` strict scripts pair, `.specify/scripts/python/run-determination.py`, `.specify/templates/checklist-template.md`, `.specify/shared/guidelines/checklist-methodology.md`, `.specify/skills/internal/create-checklist/SKILL.md`, `.specify/skills/internal/sanitize-materials/SKILL.md`, `.specify/skills/sdd-loop-driver/references/stage-prompts.md`); record readings in `.specify/specs/127-deterministic-checklist-gate/test-evidence/mirror-parity.txt` — 承载 FR-022、FR-023、SC-006，[green: contracts/template-methodology-wiring.contract.md#C-32]
- [ ] T041 [US7] [blockedBy: T038,T040] Run the related guard suite through the unique entrance (`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --names-out <file>`) over the three new modules plus the seven re-pinned modules and compare the failure-name list against the implement-entry frozen baseline via `comm -13` (must be empty); run read-only `scripts/python/script-interface-check.py` and confirm zero new violations for the new engine; record readings in `.specify/specs/127-deterministic-checklist-gate/test-evidence/us7-related-suite.txt` — 承载 FR-025、SC-007

**Checkpoint**: US7 独立可验——守卫全绿、钉值同趟更新、镜像零新增漂移、fresh init 分发到位。

---

## Phase 9: User Story 1 - 委托原文逐字承载与范围闭合 (Priority: P1)

**Goal**: 委托原文在规格中逐字保留且后续阶段未被改写；变更集 ⊆ plan 声明的 Expected Artifact Set ∪ 证据落点类，允许集之外逐字节一致，零新机制。

**Independent Test**: `**Input**` 五段引文与派发简报 §1.1/§1.2 逐字符比对差为空；变更集逐路径归类后违规计数 = 0；既有校验器语义与历史 spec/checklist 未被改写。

- [ ] T042 [US1] [blockedBy: T041] Scope closure audit (SC-009 five elements): compute the change set from feature base `3152eaa216f281b881e5df14ca68180fac3e142c` (`git diff --name-only 3152eaa216f281b881e5df14ca68180fac3e142c..HEAD` union untracked via `git status --porcelain`) and classify every path as Expected Artifact Set member / evidence-sink class (`.specify/specs/127-deterministic-checklist-gate/test-evidence/`, `.specify/specs/127-deterministic-checklist-gate/checkpoints/`, `.specify/specs/127-deterministic-checklist-gate/checklists/`, and `.specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt`) / violation; assert outside the allowed set byte-identical to base, allowed-set structural invariants hold, no undefined aggregate terms, violation count 0, no new daemon/service/linter-registry/second rule copy, `python3 scripts/python/scan-confirmation-gates.py` no new violations vs baseline, existing specs and historical checklists untouched; before staging or committing, run the pre-staging gate from `.specify/shared/guidelines/gitignore-discipline.md` § 4 and `.specify/shared/workflow/artifact-commit-step.md`: `python3 scripts/python/gitignore-gate.py classify --intended-file <intended-paths.json> <candidate paths>` on the explicit candidate path set, requiring exit 0 (every verdict `intended`/`ignored-authorized`; any `ignored`/`unignored-undeclared` shows path + reason and blocks staging/commit; stage by explicit path, never `git add -A`); write `.specify/specs/127-deterministic-checklist-gate/test-evidence/scope-closure.txt` including the classify reading — 承载 FR-002、FR-028、SC-009，[green: contracts/adjacent-distribution-guard.contract.md#C-39]
- [ ] T043 [US1] [blockedBy: T042] Out-of-scope preservation audit: confirm with `git diff 3152eaa216f281b881e5df14ca68180fac3e142c -- scripts/python/validate-requirements.py scripts/python/validate-tasks.py skills/external/sdd-loop-driver/scripts/pre-analyze-check.py scripts/python/doc-consistency-check.py` that the existing validators' rules/labels/thresholds are unchanged (only declared consumers) and the `pre-analyze-check.py --stage` roster stays three values; confirm `src/specify_cli/__init__.py` carries only the text alignment and no migrate engine semantics change; write `.specify/specs/127-deterministic-checklist-gate/test-evidence/out-of-scope-preservation.txt` — 承载 FR-002、FR-019、SC-009，[green: contracts/adjacent-distribution-guard.contract.md#C-40]
- [ ] T044 [US1] [blockedBy: T043] Commission verbatim final re-check: compare the five `**Input**` quotes in `.specify/specs/127-deterministic-checklist-gate/requirements.md` character-by-character against the dispatch brief §1.1 and §1.2 (diff must be empty), confirm requirements.md FR/SC/Input unchanged; requirements.md is read-only in every stage — MUST NOT rewrite the `**Input**` five quotes (C-41), and if the verbatim re-check fails, stop, record the failure, and report via fast-fail / `ANOMALY:` (never edit requirements.md in place); record the reading in `.specify/specs/127-deterministic-checklist-gate/test-evidence/verbatim-check-tasks.txt` — 承载 FR-001、SC-008，[green: contracts/adjacent-distribution-guard.contract.md#C-41]

**Checkpoint**: US1 独立可验——逐字承载差为空、变更集包含性成立、零新机制。

---

## Phase 10: Polish & Cross-Cutting Concerns

**Purpose**: quickstart 实跑、verification 收口（SC 证据 + smoke 记录 + E3 stage-status）、Completion Gate 终验（T047：GATE-1…GATE-5 读数 + 每 SC status 行 + 除收口行 T047/T048 外全部 `[X]`，不要求零开放）→ 收口行全部 `[X]` 且每 SC 有 status 行后满足 Pre-Status-Flip Gate 再 registry 两载体状态翻转（T048）。本相位不携带故事标签（校验规则）。

- [ ] T045 [blockedBy: T044] Quickstart run: execute the applicable scenarios of `.specify/specs/127-deterministic-checklist-gate/quickstart.md` (S-2 engine and guards, S-3 mirror/compile/copy baseline check, S-4 distribution check; S-1 logical walkthrough) and write real command outputs plus teardown steps into `.specify/specs/127-deterministic-checklist-gate/test-evidence/quickstart-run.md` — 承载 FR-003、FR-015、FR-024
- [ ] T046 [blockedBy: T045] Close `.specify/specs/127-deterministic-checklist-gate/verification.md`: write one `SC-NNN_<field>=<value>` block per SC-001…SC-009 with named evidence pointers (every SC-001…SC-009 carries a `SC-NNN_status=` line: final-path SC-001…SC-004 read `SC-NNN_status=pass`; supporting SC per measured readings), capture one feature smoke command run and write the three-key smoke record (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=` existing non-empty) plus the Completion Gate readings; verify stage evidence files and E3 stage-status rows exist under `.specify/specs/127-deterministic-checklist-gate/test-evidence/` — 承载 FR-026、FR-027、SC-001、SC-002、SC-003、SC-004、SC-005、SC-006、SC-007、SC-008、SC-009，[green: contracts/adjacent-distribution-guard.contract.md#C-42]
- [ ] T047 [blockedBy: T046] Completion Gate final re-validation before the Pre-Status-Flip Gate: run the GATE-1…GATE-5 check commands in this file's § Completion Gate and record the readings in `.specify/specs/127-deterministic-checklist-gate/verification.md` § Completion Gate readings; confirm `verification.md` carries a `SC-NNN_status=` line for every SC-001…SC-009; confirm every task row other than the closure rows T047 and T048 is `[X]` (zero open is NOT required at this step — the closure rows are exempt, removing the self-referential loop); stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings — 承载 FR-025、FR-027、SC-007
- [ ] T048 [blockedBy: T047] Lifecycle status flip once the Pre-Status-Flip Gate conditions hold, in this exact order: (a) confirm T047 gate readings are recorded in `verification.md` § Completion Gate readings and every SC-001…SC-009 carries a `SC-NNN_status=` line; (b) complete the closure-row registration so all rows T001…T048 read `[X]` — marking this T048 row `[X]` is the last action before the flip — and confirm the literal zero-open reading (`grep -cE '^- \[[ >]\]' .specify/specs/127-deterministic-checklist-gate/tasks.md` returns 0) alongside the every-SC status lines; (c) only once `[X]` is complete (zero open `[ ]` task rows) and every SC has its status line, in the same trip update `.specify/features/127-deterministic-checklist-gate.md` (Status Tracking implement row, Key Changes, Last Updated) and the 127 row of `.specify/features.md` (implementation readings + Last Updated; status `Planned → Implemented`) with header and data row edited in the same trip — 承载 FR-026

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始；T001 与 T002 写不同证据文件，可并行
- **Foundational (Phase 2)**: T003/T004/T005 [P] 并行编写（T005 同时预写 5 个受影响既有受钉测试的新行为断言/allowance）→ T006 红跑（三新模块 + 5 个既有受钉模块）；T006 阻塞全部实现与内容编辑（T007 起 MUST NOT 先于 T006）
- **US2 (Phase 3)**: 依赖 T006；引擎按 T007 → T008 → T009 → T010 → T011 → T012 → T013 → T014 → T015 顺序增长（同一文件单写者）→ T016 验证
- **US3 (Phase 4)**: 依赖 US2 引擎（T015）；T017 → T018 → T019 → T020 → T021 → T022 顺序推进
- **US4 (Phase 5)**: 依赖 T006；模板链 T023 → T024；方法指引链 T025 → T026 → T027（T023/T025 写不同文件）
- **US5 (Phase 6)**: 依赖 US2（T016）；T028 → T029；T030 独立于 T028/T029（写 stage-prompts 与 boundary record）→ T031 生成源修复与传播 → T032 → T033
- **US6 (Phase 7)**: 依赖 T006；T034 → T035 → T036
- **US7 (Phase 8)**: 依赖 US3/US4/US5/US6 全部内容编辑与验证完成（T037 的 blockedBy 端点为 T022/T024/T027/T033/T036，祖先闭包覆盖 US3 T017–T022 与 US4 T023–T027）；T037 新守卫全绿 → T038 七受钉同趟更新/复验（前置 T037,T005）→ T039 init fixture → T040 终态同步 → T041 相关套件
- **US1 (Phase 9)**: 依赖 US7 全部落地（T041）；T042 → T043 → T044
- **Polish (Phase 10)**: 依赖 US1（T044）；T045 → T046 → T047（Completion Gate 终验：GATE-1…GATE-5 读数 + 每 SC status 行 + 除收口行 T047/T048 外全部 `[X]`，不要求零开放）→ T048（先 (a) 确认门读数与 status 行齐备、(b) 勾完收口行使 T001–T048 全部 `[X]` 且 literal zero-open 成立，再 (c) 同趟把两注册表载体状态 `Planned → Implemented` 翻转）

### User Story Dependencies

- **US2（P1）与 US3（P1）**：同以 T006 红跑为前置；US3 消费 US2 的引擎骨架与扫描器
- **US4（P1）**：独立于引擎实现（模板/方法指引成文），但守卫绿点依赖引擎常量名与指针
- **US5（P2）**：消费 US2 引擎（调用行）与 T006；T031 的编译面传播改写全量 87 编译单元
- **US6（P2）**：与引擎无关的相邻修复，仅依赖 T006 与守卫模块
- **US7（P2）**：把全部框架源编辑同趟投影、重钉并运行守卫（T037 依赖 US3/US4/US5/US6 的验证端点 T022/T024/T027/T033/T036；T038 另依赖红先测试作者 T005）
- **US1（P1）**：验收闭合面，依赖全部实现面落盘（逐字承载与范围闭合审计）

### Parallel Opportunities

- Phase 1：T001 与 T002 写不同证据文件，可并行
- Phase 2：T003、T004、T005 写不同测试文件，可并行
- Phase 5：T023（模板）与 T025（方法指引）写不同文件，可并行推进（按 blockedBy 均为 T006）
- 其余行共享同一源文件、同一生成器输入或同一门禁序列 → 串行（write-conflict 缺省）

### Within Each Story

守卫模块已存在（Foundational）→ test-first 红跑（T006）→ author-section（引擎/模板/方法指引/技能）→ mirror-parity（US5/US7 触达生成器）→ guard-verify（经唯一入口跑该故事测试子集并记证据）→ 认领绿点；受钉测试的新行为断言在 Phase 2 红先预写（T005，纳入 T006 红跑），对应源编辑之后由 T038 同趟复验/更新期望值。

---

## Implementation Strategy

### MVP First

**MVP scope**: US2 + US3 + US4（P1 故事并集——确定性校验器引擎与三条 lint、模板读者声明与方法指引 soft-cap 收敛；US5/US6/US7 为 P2 接线、相邻修复与双身份分发增量；US1 为验收闭合面）。

1. 完成 Phase 1 Setup
2. 完成 Phase 2 Foundational（三个测试模块 + T006 红跑，阻塞全部实现编辑）
3. 完成 US2 + US3 + US4 → 按各自 Checkpoint 独立验证（MVP）
4. 完成 US5（接线 + 边界 + Wrap-up 传播）与 US6（sanitize/migrate 修复入口）
5. 完成 US7（守卫全绿 + 七受钉更新 + 终态镜像 + init 分发 + 相关套件）
6. 完成 US1（逐字/范围/非目标复核）与 Polish（quickstart / verification / Completion Gate 终验 / registry 状态翻转）

### Incremental Delivery

- US2：只读引擎四项结构检查 + soft-cap 检查与接口契约 → 红/绿 fixture 可复算
- US3：`--lint` 三规则 → 规则名 label 与接口同形
- US4：模板读者声明 + 方法指引 soft-cap 收敛与规则/示例 → reader 面首跑 pass
- US5：create-checklist 接线 + 边界裁定 + Wrap-up `--feature` 全量编译传播
- US6：sanitize/migrate `unknown-residue` 修复入口同指
- US7：镜像/副本/编译面同步与守卫、七受钉同趟更新、fresh init 分发
- US1 + Polish：范围闭合、逐字复核、quickstart 实跑、SC 证据与 Completion Gate

### Parallel Team Strategy

单单元任务集（single-unit）：按相位顺序串行执行；标记 `[P]` 的行仅在写目标互不相交时可并行执行（Phase 1 证据文件、Phase 2 三个测试模块、Phase 5 模板与方法指引）。

---

## Notes

- `[P]` 任务 = 不同写目标、无未完成依赖；`[P]` 行写各自证据文件或独立文件
- `[green:]` 42 条款各恰认领一次（42 条款 / 42 认领），每份契约内按条款序随行序递增（零 `green-cross-phase`）；新守卫模块只在 T003/T004/T005 各有唯一写者（T005 另在 Phase 2 预写 5 个受影响既有受钉测试的新行为断言/allowance，红先于 T006）
- 红先义务与红跑门：T006 捕获红跑原始记录（三新模块 + T005 在 5 个受影响既有受钉测试中预写的新行为断言/allowance），`verification.md` 五键块按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary；GATE-5 复验
- 既有失败基线以名字级 `comm -13` 相对比较判定，不以「全绿」作绝对判据；测试唯一入口 `scripts/bash/run-tests.sh`（`SPECKIT_PYTHON=/usr/bin/python3`）
- 证据落点统一在 `.specify/specs/127-deterministic-checklist-gate/test-evidence/`（plan PA11 证据落点类 = `test-evidence/` + `checkpoints/` + `checklists/` + spec 根 `coverage-baseline.txt`；不新建 `notes/` 目录）
- 同步顺序固定：`probe-utils.py --action compile-embeds` → `regen-command-copies.py` → `sync-mirrors.py --write`；严禁手改 `.specify/` 镜像与 `AUTO-GENERATED` 编译段
- 提交粒度：按故事/任务切片分组；不 push；仓库既有脏文件不提交不还原；只提交本特性产物；首次写入前经 `scripts/python/gitignore-gate.py check-ignore` 查询忽略状态，staging/提交前经 `scripts/python/gitignore-gate.py classify` 门控候选路径（两个校验点与违规处置 owner：`.specify/shared/guidelines/gitignore-discipline.md`，接线 `.specify/shared/workflow/artifact-commit-step.md`；暂存按显式路径）
- 委托原文保护：`requirements.md` 的 `**Input**` 五段引文与 FR/SC 在任何后续阶段只读（C-41）；逐字复验失败时停下记录并按 fast-fail 上送 / `ANOMALY:`，不得就地改写原文（T044）
- 边界：既有校验器（`validate-requirements.py` / `validate-tasks.py` / `pre-analyze-check.py` / `doc-consistency-check.py`）规则/标签/阈值不改；`pre-analyze --stage` 三值不变





