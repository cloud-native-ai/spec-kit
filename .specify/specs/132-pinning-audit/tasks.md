# Tasks: Pinning Audit（钉住审计）

**Requirement ID**: 132
**Requirement Key**: 132-pinning-audit
**Related Feature**: 120 Pinning Methodology（钉住方法论）(bound parent — evolution spec; 本规格自身的注册行是 Feature 132 Pinning Audit（钉住审计）)
**Input**: Design documents from `.specify/specs/132-pinning-audit/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (4 files, 33 clauses C-01…C-33), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `9989095c9`（Expected Artifact Set standard 46 成员；Mirror Obligations 6 source rows + 1 no-mirror row；Fact Impact Sweep affected 2：F-5 `tests/contract/test_pinning_owner_page.py`、F-7 `tests/contract/test_declaration_facts.py`）

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md`）要求纯函数单元测试与关键流程自动化回归覆盖；本特性交付可执行行为（只读确定性引擎、四份声明事实、接线与分发）与结构守卫，不属 template-only 豁免；红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T009），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理派发，无 dispatch/settle 区间读数）。

**Organization**: 任务按用户故事分组；每个故事按 doc-feature 形态推进：author-section（引擎 / 事实 / owner 文档 / 模板内容）→ mirror-parity（既有生成器扇出并核对）→ guard-verify（经唯一入口运行守卫对应类）→ refresh-verify（Polish 终态复采）。五个新守卫模块与其红跑在 Foundational 落地并阻塞全部内容编辑；守卫模块只在 T004–T008 创作一次，其余行只读调用。US2（事实，P1）排在 US1（引擎，P1）之前：事实是引擎启动校验（C-04 / C-20）与扫描面的唯一机器 owner，同优先级按依赖序排列。

## Definition of Done (DoD)

- DoD-1: 只读确定性引擎 `scripts/python/pin-audit.py` 落盘并经 `.specify/scripts/python/pin-audit.py` 镜像，行为符合 `contracts/audit-entry.contract.md` C-10…C-20 与 `contracts/declaration-and-emphasis.contract.md` C-01…C-09（语法 / locator / 强调组 / 预算 / 四态退出码 / 双跑一致 / 只读零写盘）
- DoD-2: 四份 pin 声明事实落 `shared/declarations/facts/`、在 `shared/declarations/contract.yaml` 以 flat-key 追加登记，经 `declaration_reader.py` 可读；缺 / 坏 / 失配即退出 2
- DoD-3: 120 owner 页 `shared/definitions/pinning-definitions.md` 新增第 12 面与审计语义节、显式区分声明形态轴与四成员钉形态闭集；既有三张闭集表、计量单位、109 载体零字节差保持
- DoD-4: 接线与分发闭环：`templates/commands/plan.md` 作者侧与 `templates/commands/implement.md` 消费侧各一条指针条目；per-tool 副本经 `regen-command-copies.py` 再生；`framework-map.md` 行可解析；镜像 `--check` 无新增漂移；fresh-init 分发实测
- DoD-5: 五个新守卫模块（`tests/contract/test_pin_audit_engine.py`、`tests/contract/test_pin_audit_declarations.py`、`tests/contract/test_pin_audit_owner.py`、`tests/contract/test_pin_audit_wiring.py`、`tests/integration/test_pinning_audit_init.py`）先红后绿且每项检查带红 / 绿 fixture 与反例样本；既有守卫同趟扩展不削弱；失败名相对 implement 起点冻结基线 `comm -13` 为空
- DoD-6: 范围闭合（变更集 ⊆ `requirements.md` SC-009 允许差异集：Expected Artifact Set 具名成员 ∪ `.specify/specs/132-pinning-audit/` 路径前缀下全部文件 ∪ `.specify/features/120-pinning-methodology.md`；零新机制 / 服务 / 第二注册表 / 评分器；零新增第三方依赖）；registry 两载体同步；`verification.md` 逐 SC 证据收口

**DoD Status**: pending

## Completion Gate

- GATE-1: Related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_engine.py tests/contract/test_pin_audit_declarations.py tests/contract/test_pin_audit_owner.py tests/contract/test_pin_audit_wiring.py tests/integration/test_pinning_audit_init.py tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/contract/test_declaration_facts.py tests/integration/test_pinning_fresh_init.py --names-out <current>` and `comm -13` against the implement-entry frozen baseline is empty (baseline path / capture flag / comparison form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs)
- GATE-2: Every mirror obligation from plan.md is verified byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` shows no NEW drift against the T001 pre-edit baseline and `python3 scripts/python/regen-command-copies.py --check` exits 0; `cmp` exits 0 for each touched source/mirror pair (`scripts/python/pin-audit.py` ↔ `.specify/scripts/python/pin-audit.py`, `shared/declarations/facts/pinning-*.yaml` ↔ `.specify/shared/declarations/facts/pinning-*.yaml`, `shared/declarations/contract.yaml` ↔ `.specify/shared/declarations/contract.yaml`, `shared/definitions/pinning-definitions.md` ↔ `.specify/shared/definitions/pinning-definitions.md`, `shared/definitions/framework-map.md` ↔ `.specify/shared/definitions/framework-map.md`)
- GATE-3: No `[ ]` or `[>]` task rows remain — check: `grep -cE '^- \[[ >]\]' .specify/specs/132-pinning-audit/tasks.md` returns 0
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/132-pinning-audit/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003 / SC-004 / SC-005 / SC-006) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row, emitted because this feature claims red-first; over `.specify/specs/132-pinning-audit/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/132-pinning-audit/verification.md` exits 0 (each `## Red-run record — ` block carries each of the five keys exactly once, no key outside a labeled block, at least one block); (B) `grep -cE '^red_run_exit_code=' .specify/specs/132-pinning-audit/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/132-pinning-audit/verification.md`; (C) `grep -cE '^red_run_failing_count=' .specify/specs/132-pinning-audit/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/132-pinning-audit/verification.md`; (D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/132-pinning-audit/verification.md` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' .specify/specs/132-pinning-audit/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/132-pinning-audit/verification.md`; then RUN→READ: confirm the names/count agreement and that every red-first claim cites a label that exists and covers the same test set; condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 2 条目 + `### Expected Artifact Set` 的 46 成员；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/132-pinning-audit/plan.md` | verify | T001, T042 | plan-stage artifact landed (`9989095c9`); baseline and allowed-delta derive from it |
| 2 | expected-artifact | `.specify/specs/132-pinning-audit/research.md` | verify | T001 | M-01…M-18 / R1…R10 design input; re-measured at generation time |
| 3 | expected-artifact | `.specify/specs/132-pinning-audit/data-model.md` | verify | T001, T004 | E-1…E-11 / I-01…I-13 / V-01…V-16 drive fixture and engine assertions |
| 4 | expected-artifact | `.specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md` | verify | T004, T019, T020, T021, T023, T024, T025 | C-01…C-09 green-point partition |
| 5 | expected-artifact | `.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md` | verify | T004, T017, T018, T022, T026, T027, T028 | C-10…C-20 green-point partition |
| 6 | expected-artifact | `.specify/specs/132-pinning-audit/contracts/owner-and-sensors.contract.md` | verify | T006, T030, T031, T032, T042, T043 | C-21…C-26 green-point partition |
| 7 | expected-artifact | `.specify/specs/132-pinning-audit/contracts/wiring-and-distribution.contract.md` | verify | T005, T007, T014, T035, T036, T038, T040, T041, T044 | C-27…C-33 green-point partition |
| 8 | expected-artifact | `.specify/specs/132-pinning-audit/quickstart.md` | verify | T045 | S-1…S-5 re-run writes `notes/quickstart-run.md` |
| 9 | expected-artifact | `.specify/specs/132-pinning-audit/feature-ref.md` | verify | T001, T045 | delivery roots / mirror mapping / FR→clause / SC→evidence mapping |
| 10 | expected-artifact | `.specify/specs/132-pinning-audit/verification.md` | produce | T009, T042, T044, T046, T048 | red-run records, scope readings, SC status lines, smoke record, gate readings |
| 11 | expected-artifact | `.specify/specs/132-pinning-audit/tasks.md` | verify | T001, T048 | this task list; open-row closure check in GATE-3 |
| 12 | expected-artifact | `scripts/python/pin-audit.py` | produce | T017, T019, T020, T021, T023, T024, T025, T026, T027, T028 | framework source engine ([[STR-001]]) |
| 13 | expected-artifact | `.specify/scripts/python/pin-audit.py` | produce | T038 | mirror generated by `sync-mirrors.py --write` (strict pair) |
| 14 | expected-artifact | `shared/declarations/facts/pinning-declaration-kinds.yaml` | produce | T010 | closed-set fact ([[STR-005]]) |
| 15 | expected-artifact | `.specify/shared/declarations/facts/pinning-declaration-kinds.yaml` | produce | T038 | mirror generated by `sync-mirrors.py --write` |
| 16 | expected-artifact | `shared/declarations/facts/pinning-forms.yaml` | produce | T011 | closed-set fact ([[STR-006]]) |
| 17 | expected-artifact | `.specify/shared/declarations/facts/pinning-forms.yaml` | produce | T038 | mirror generated by `sync-mirrors.py --write` |
| 18 | expected-artifact | `shared/declarations/facts/pinning-finding-labels.yaml` | produce | T012 | closed-set fact ([[STR-007]]) |
| 19 | expected-artifact | `.specify/shared/declarations/facts/pinning-finding-labels.yaml` | produce | T038 | mirror generated by `sync-mirrors.py --write` |
| 20 | expected-artifact | `shared/declarations/facts/pinning-scan-surface.yaml` | produce | T013 | mapping fact ([[STR-004]]) |
| 21 | expected-artifact | `.specify/shared/declarations/facts/pinning-scan-surface.yaml` | produce | T038 | mirror generated by `sync-mirrors.py --write` |
| 22 | expected-artifact | `shared/declarations/contract.yaml` | update | T014 | append 4 flat-key registrations (no existing key change) |
| 23 | expected-artifact | `.specify/shared/declarations/contract.yaml` | update | T038 | mirror generated by `sync-mirrors.py --write` |
| 24 | expected-artifact | `shared/definitions/pinning-definitions.md` | update | T030, T031, T032 | 12th face + audit semantics section; existing three tables / counting unit intact |
| 25 | expected-artifact | `.specify/shared/definitions/pinning-definitions.md` | update | T038 | mirror generated by `sync-mirrors.py --write` |
| 26 | expected-artifact | `shared/definitions/framework-map.md` | update | T037 | engine row + four fact rows; owner-page row annotated in place |
| 27 | expected-artifact | `.specify/shared/definitions/framework-map.md` | update | T038 | mirror generated by `sync-mirrors.py --write` |
| 28 | expected-artifact | `templates/commands/plan.md` | update | T035 | author-side `- **Pinning (author side)**:` pointer bullet |
| 29 | expected-artifact | `templates/commands/implement.md` | update | T036 | consumer-side `- **Pinning (consumer side)**:` pointer bullet |
| 30 | expected-artifact | `.claude/commands/speckit.plan.md` | update | T038 | per-tool copy regenerated by `regen-command-copies.py` |
| 31 | expected-artifact | `.claude/commands/speckit.implement.md` | update | T038 | per-tool copy regenerated by `regen-command-copies.py` |
| 32 | expected-artifact | `.github/prompts/speckit.plan.prompt.md` | update | T038 | per-tool copy regenerated by `regen-command-copies.py` |
| 33 | expected-artifact | `.github/prompts/speckit.implement.prompt.md` | update | T038 | per-tool copy regenerated by `regen-command-copies.py` |
| 34 | expected-artifact | `.qoder/commands/speckit.plan.md` | update | T038 | per-tool copy regenerated by `regen-command-copies.py` |
| 35 | expected-artifact | `.qoder/commands/speckit.implement.md` | update | T038 | per-tool copy regenerated by `regen-command-copies.py` |
| 36 | expected-artifact | `.opencode/command/speckit.plan.md` | update | T038 | per-tool copy regenerated by `regen-command-copies.py` |
| 37 | expected-artifact | `.opencode/command/speckit.implement.md` | update | T038 | per-tool copy regenerated by `regen-command-copies.py` |
| 38 | expected-artifact | `tests/contract/test_pin_audit_engine.py` | produce | T004, T029, T040 | new guard: engine behavior and read-only checks |
| 39 | expected-artifact | `tests/contract/test_pin_audit_declarations.py` | produce | T005, T029, T040 | new guard: four facts and registration |
| 40 | expected-artifact | `tests/contract/test_pin_audit_owner.py` | produce | T006, T034, T040 | new guard: owner semantics and two sensors |
| 41 | expected-artifact | `tests/contract/test_pin_audit_wiring.py` | produce | T007, T039, T040 | new guard: wiring, copies, framework-map, mirrors |
| 42 | expected-artifact | `tests/integration/test_pinning_audit_init.py` | produce | T008, T039, T040 | new integration guard: fresh-init distribution |
| 43 | expected-artifact | `tests/contract/test_pinning_owner_page.py` | update | T033, T034, T041 | same-trip extension: `FACES` 11→12 (existing 11 faces kept) |
| 44 | expected-artifact | `tests/contract/test_declaration_facts.py` | update | T015, T016, T041 | same-trip extension: `POST_132_FACT_KEYS` union (existing assertions kept) |
| 45 | expected-artifact | `.specify/features/132-pinning-audit.md` | update | T047 | feature detail synced with implementation facts |
| 46 | expected-artifact | `.specify/features.md` | update | T047 | 132 row synced with implementation facts (table header same trip) |
| 47 | affected-pinned-test | `tests/contract/test_pinning_owner_page.py` (F-5 `len(FACES) == 11`) | execute re-pin | T033, T041 | `FACES` tuple + count 11→12; existing 11 faces kept |
| 48 | affected-pinned-test | `tests/contract/test_declaration_facts.py` (F-7 `POST_110_FACT_KEYS` union) | execute re-pin | T015, T041 | add `POST_132_FACT_KEYS` into allowed key union; existing keys kept |

- **Fact Impact Sweep**: affected 2（F-5 / F-7），各映射一条 `execute re-pin` 行；其余命中在 plan 中已判 coincidental 或零命中。
- **Action 词表**: `produce` / `update` / `execute re-pin` 按模板；`verify` 用于 tasks / plan 阶段已落盘、implement 只消费或复验的成员（与 123 / 129 先例同形的窄扩展）。

## Format

`- [ ] TNNN [P?] [USn?] description with file path`，单行；`[green: contracts/<file>#<C-NN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用带具体任务号的 blockedBy 标签（形态归模板 § Format）；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有 pytest + 本地 git），故无 Environment Prerequisites 节。

## Premise Verification (generation-time measurements, 2026-12-18)

```text
$ python3 --version
Python 3.11.11
$ git --version
git version 2.43.5
$ test -f scripts/python/pin-audit.py && echo exists || echo absent
absent
$ ls shared/declarations/facts/pinning-*.yaml 2>/dev/null | wc -l
0
$ for f in scripts/python/declaration_reader.py scripts/python/script_interface_cli.py skills/external/improve-skills/scripts/skill-shape.py shared/definitions/pinning-definitions.md shared/guidelines/pinning-guidelines.md shared/patterns/pinning-pattern.md shared/definitions/framework-map.md templates/commands/plan.md templates/commands/implement.md shared/declarations/contract.yaml; do printf '%-58s %5s lines\n' "$f" "$(wc -l < $f)"; done
scripts/python/declaration_reader.py                          496 lines
scripts/python/script_interface_cli.py                       642 lines
skills/external/improve-skills/scripts/skill-shape.py        422 lines
shared/definitions/pinning-definitions.md                   154 lines
shared/guidelines/pinning-guidelines.md                      44 lines
shared/patterns/pinning-pattern.md                           38 lines
shared/definitions/framework-map.md                          73 lines
templates/commands/plan.md                                   94 lines
templates/commands/implement.md                              86 lines
shared/declarations/contract.yaml                           110 lines
$ for f in tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/contract/test_declaration_facts.py tests/integration/test_pinning_fresh_init.py; do printf '%-55s %5s lines %s def_test\n' "$f" "$(wc -l < $f)" "$(grep -c '^def test_' $f)"; done
tests/contract/test_pinning_owner_page.py                    1019 lines 30 def_test
tests/contract/test_pinning_distribution.py                   669 lines 11 def_test
tests/contract/test_declaration_facts.py                      503 lines 10 def_test
tests/integration/test_pinning_fresh_init.py                  143 lines 2 def_test
$ grep -n "FACES = (\|len(FACES) == 11\|len(keys) == 16" tests/contract/test_pinning_owner_page.py
40:FACES = (
233:    assert len(FACES) == 11
330:    assert len(keys) == 16, f"expected 16 anchored keys (7+4+5), found {len(keys)}"
$ grep -n "POST_110_FACT_KEYS" tests/contract/test_declaration_facts.py
67:POST_110_FACT_KEYS = {
464:        {"registered_facts"} | POST_094_FACT_KEYS | POST_105_FACT_KEYS | POST_110_FACT_KEYS), (
$ grep -n "^- \*\*Outputs\*\*:\|^## Skill Delegation" templates/commands/plan.md templates/commands/implement.md
templates/commands/plan.md:54:## Skill Delegation
templates/commands/plan.md:60:- **Outputs**: the filled `plan.md` ...
templates/commands/implement.md:44:## Skill Delegation
templates/commands/implement.md:52:- **Outputs**: every task `[X]` or honestly `[~]` ...
$ python3 scripts/python/sync-mirrors.py --check   # rc=0; six pairs byte-identical + six projection checks ok
$ python3 scripts/python/regen-command-copies.py --check   # rc=0; OK: all per-tool command copies match the source templates.
$ python3 .specify/scripts/python/account-clause-coverage.py .specify/specs/132-pinning-audit --freeze | wc -l
787
```

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 证据落点、编辑前冻结基线、条款覆盖基线与委托逐字复核就绪；三条 Setup 行写目标互不相交。

- [ ] T001 [P] Create `.specify/specs/132-pinning-audit/notes/` and record pre-change measurements in `.specify/specs/132-pinning-audit/notes/pre-change-measurements.md`: re-derive the source line counts (declaration_reader 496 / script_interface_cli 642 / skill-shape 422 / pinning-definitions 154 / pinning-guidelines 44 / pinning-pattern 38 / framework-map 73 / plan.md 94 / implement.md 86 / contract.yaml 110), the four existing guard module counts (1019 lines / 30 `def_test`; 669 / 11; 503 / 10; 143 / 2), `python3 scripts/python/sync-mirrors.py --check` rc 0, `python3 scripts/python/regen-command-copies.py --check` rc 0, sha256 baselines of the 109 carriers (`shared/definitions/prompt-adherence-definitions.md`, `scripts/python/prompt-adherence.py`, five `shared/declarations/facts/prompt-adherence-*.yaml`), and the absence of the engine + four facts; record each command + full output + date; failure-name baseline path / capture flag / comparison form: see `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated) — 承载 FR-019
- [ ] T002 [P] Freeze clause coverage baseline `.specify/specs/132-pinning-audit/coverage-baseline.txt` (frozen at tasks stage via `python3 .specify/scripts/python/account-clause-coverage.py .specify/specs/132-pinning-audit --freeze`; re-capture at implement pre-flight per implement-feature § Test runs) and run accounting `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/132-pinning-audit`, writing FR lane and clause-lane readings into `.specify/specs/132-pinning-audit/test-evidence/coverage-accounting.txt`; confirm 33/33 clauses claimed and FR 20/20 — 承载 FR-019
- [ ] T003 [P] Re-verify the commission `**Input**` verbatim against dispatch brief §1.1 and record the character-level comparison in `.specify/specs/132-pinning-audit/test-evidence/verbatim-check-implement.txt`; `requirements.md` is read-only unless the comparison fails, in which case repair only the `**Input**` quote in place — 承载 FR-001

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 五个守卫模块与其红跑是一切内容编辑的阻塞前提（先红后绿；守卫对尚未存在的引擎、事实、owner 语义、接线与分发判红）。

**⚠️ CRITICAL**: 任何事实 / 引擎 / owner 文档 / 模板内容编辑（T010 起）MUST NOT 先于 T009 的红跑发生。

- [ ] T004 Author guard module `tests/contract/test_pin_audit_engine.py` covering C-01…C-20 engine checks with red/green fixtures and counterexamples: CLI options / `-h` / `--help` / `--version` / undeclared options incl. after `--`; exit codes 0/1/2/3 with 3 > 1 precedence; JSON top-level keys, sorting and byte-identical two runs; read-only zero-write (no bytecode cache) and no-network; grammar, 11-key closed set, 7 required keys, key constraints and heading adjacency; `path#Heading` locator exactness (heading appears once); emphasis group, second owner and double-inline conflict; budget delegation (skills / instruction / shared) and exceptions class; fact missing / corrupt / mismatch exit 2; source-shadows-runtime scan surface and instruction-surface selection; asserting against `scripts/python/pin-audit.py`；`pytestmark = pytest.mark.contract`；CPython ≥3.8 stdlib only；MUST NOT modify any existing test — 承载 FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-019
- [ ] T005 [P] Author guard module `tests/contract/test_pin_audit_declarations.py` covering the four facts and append-only registration: required keys `fact` / `kind` / `statement` / `consumers` / `former_carriers`, closed-set members and scan-surface mapping structure read via see `scripts/python/declaration_reader.py`; registration discoverable in see `shared/declarations/contract.yaml`; drift counterexamples (mutated fact members, missing/corrupt fact) assert engine exit 2 and guard red — 承载 FR-011, FR-012, FR-019
- [ ] T006 [P] Author guard module `tests/contract/test_pin_audit_owner.py` covering owner page audit semantics locatable, explicit two-axis disambiguation (Declaration Form vs Pin Forms four-member closed set), existing three closed-set tables and counting unit intact, five non-observable surfaces and absence statement, two-sensor boundary with 109 carriers zero byte diff (see `shared/definitions/prompt-adherence-definitions.md`, see `scripts/python/prompt-adherence.py`, see `shared/declarations/facts/prompt-adherence-layers.yaml`), no second registry/storage/scorer/state domain — 承载 FR-013, FR-014, FR-018, FR-019
- [ ] T007 [P] Author guard module `tests/contract/test_pin_audit_wiring.py` covering template wiring anchors in `## Skill Delegation` right after `- **Outputs**:` (see `templates/commands/plan.md`, see `templates/commands/implement.md`), per-tool copies contain the new bullets, see `shared/definitions/framework-map.md` rows resolve, mirror no-NEW-drift against the T001 baseline (see `scripts/python/sync-mirrors.py`, see `scripts/python/regen-command-copies.py`) — 承载 FR-015, FR-016, FR-017, FR-019
- [ ] T008 [P] Author integration guard module `tests/integration/test_pinning_audit_init.py` covering fresh-init distribution of engine, four facts, updated owner doc and command copies (see `src/specify_cli/__init__.py` asset copy path) plus a clean unpinned tree audit exiting 0 with absence semantics — 承载 FR-017, FR-019
- [ ] T009 [blockedBy: T004,T005,T006,T007,T008] Red run before any implementation edit: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_engine.py tests/contract/test_pin_audit_declarations.py tests/contract/test_pin_audit_owner.py tests/contract/test_pin_audit_wiring.py tests/integration/test_pinning_audit_init.py` on the tree before engine / facts / owner / wiring exist, capture command + full output + exit status once into `.specify/specs/132-pinning-audit/test-evidence/red-first-2026-12-18.txt`; verify every failure reason is missing subject (never import/regex/fixture errors); write the five-key `## Red-run record — ` block per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary into `.specify/specs/132-pinning-audit/verification.md` (seed from `.specify/templates/verification-log-template.md`) and the same run record into `.specify/specs/132-pinning-audit/notes/red-first-evidence.md` pointing at the capture file — 承载 FR-019

---

## Phase 3: User Story 2 - 四份 pinning 声明事实落声明层并成为唯一机器值域 owner (Priority: P1) 🎯 MVP 成员

**Goal**: 四份声明事实落 `shared/declarations/facts/` 并在 `shared/declarations/contract.yaml` append-only flat-key 登记；封闭值域与扫描面由事实单一拥有，经 `declaration_reader.py` 读取；现有 094 守卫允许键集合同趟扩展且不削弱。

**Independent Test**: 经 `declaration_reader.py` 读取四份事实并断言字段与成员；`tests/contract/test_declaration_facts.py` 与 `tests/contract/test_pin_audit_declarations.py` 绿；事实缺失 / 损坏 / 成员失配时引擎退出 2（引擎侧腿在 US1 后验证）。

- [ ] T010 [P] [US2] [blockedBy: T009] Create `shared/declarations/facts/pinning-declaration-kinds.yaml` (closed-set: `pin` / `emphasis`) with required keys `fact` / `kind` / `statement` / `consumers` (`scripts/python/pin-audit.py`) / `former_carriers` (empty sequence) — 承载 FR-011
- [ ] T011 [P] [US2] [blockedBy: T009] Create `shared/declarations/facts/pinning-forms.yaml` (closed-set: `pointer` / `inline`; statement notes pointer carries owner target, inline carries pinned text at decision point) with required keys `fact` / `kind` / `statement` / `consumers` / `former_carriers` — 承载 FR-011
- [ ] T012 [P] [US2] [blockedBy: T009] Create `shared/declarations/facts/pinning-finding-labels.yaml` (closed-set of 10 labels: `invalid-declaration` / `dangling-pointer` / `emphasis-incomplete` / `emphasis-drift` / `undeclared-duplicate` / `second-owner` / `stale-pin` / `double-inline-conflict` / `budget-exceeded` / `unreadable-carrier`) with required keys — 承载 FR-011
- [ ] T013 [P] [US2] [blockedBy: T009] Create `shared/declarations/facts/pinning-scan-surface.yaml` (mapping: `rule` = `source-shadows-runtime`, 3 families `skills` / `templates` / `shared` each with source + runtime, `instruction_surface` = `.specify/instructions.md`, ≥3 `exclusions`, exactly 5 `non_observable`) with required keys — 承载 FR-012
- [ ] T014 [US2] [blockedBy: T010,T011,T012,T013] Append four flat-key registrations to `shared/declarations/contract.yaml` in the append-only registration block (093 / 105 / 110 precedent; do not touch existing keys or the `registered_facts` sequence) — 承载 FR-011 [green: contracts/wiring-and-distribution.contract.md#C-27]
- [ ] T015 [US2] [blockedBy: T014] Same-trip extend existing guard `tests/contract/test_declaration_facts.py`: add `POST_132_FACT_KEYS = {"pinning-declaration-kinds", "pinning-forms", "pinning-finding-labels", "pinning-scan-surface"}` and union it into the exact allowed-key assertion (existing keys, `registered_facts` assertion and all other assertions kept unchanged) — 承载 FR-018, FR-019
- [ ] T016 [US2] [blockedBy: T015] Verify four facts via `declaration_reader.py` (`--action get --fact <slug> --repo .` for each of the four slugs) and run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_declaration_facts.py`; record readings in `.specify/specs/132-pinning-audit/test-evidence/us2-facts.txt` — 承载 FR-011, FR-012

**Checkpoint**: US2 独立可验——四份事实可读、可发现、已登记，既有声明层守卫保持绿。

---

## Phase 4: User Story 1 - 只读确定性 pin audit 引擎可运行并给出确定读数 (Priority: P1) 🎯 MVP 成员

**Goal**: 单一 stdlib 只读引擎 `scripts/python/pin-audit.py`（framework source）按扫描面事实解析内联 `<!-- pin` 声明、解析 locator、判定强调组与主题身份、委派预算读数、输出确定性文本 / JSON 读数与四态退出码；零写盘、零网络、无索引；永不观测规则是否被遵守。

**Independent Test**: 在 fixture 工作区构造合法与各类缺陷声明，分别运行引擎文本与 `--json` 形态，断言声明清单、finding 集合、budget 读数、退出码、确定性与 help/version/未声明选项语义；只读探针确认无任何写盘（guard module `tests/contract/test_pin_audit_engine.py` 与 `tests/contract/test_pin_audit_declarations.py`）。

- [ ] T017 [US1] [blockedBy: T009,T010,T011,T012,T013] Implement audit engine CLI and script interface in `scripts/python/pin-audit.py` (C-10, C-11): single entry, closed option set `--workspace-root PATH` / `--json` / `-h` / `--help` / `--version`; default root via `declaration_reader.find_repo(<engine path>)` with `.specify` parent rule; explicit root must be an existing directory else exit 2 (`--workspace-root=` falls back to default); facts always loaded from the engine's own repository via `declaration_reader.py`; any undeclared option (incl. tokens after bare `--`) rejected before any read with exit 2; `sys.dont_write_bytecode = True` before sibling imports; `-h`/`--help` zero side effects; `--version` single-line identity via `script_interface_cli.py` — 承载 FR-003, FR-010 [green: contracts/audit-entry.contract.md#C-10] [green: contracts/audit-entry.contract.md#C-11]
- [ ] T018 [US1] [blockedBy: T017] Implement declared scan surface in `scripts/python/pin-audit.py` (C-12): resolve scan roots and families only from the `pinning-scan-surface` fact statement (engine holds no root list); apply `source-shadows-runtime` selection; include instruction surface `.specify/instructions.md` only when no source family dir exists; scan all selected-root `*.md` recursively sorted by path; structural exclusions (regenerated mirror copies, test carriers/fixtures, spec dated records) never enter the scan; print actual families/scanned; invalid scan-surface structure → exit 2 — 承载 FR-004, FR-012 [green: contracts/audit-entry.contract.md#C-12]
- [ ] T019 [US1] [blockedBy: T018] Implement inline declaration grammar and field constraints in `scripts/python/pin-audit.py` (C-01, C-02): HTML comment blocks with verbatim first line `<!-- pin` and last line `-->` outside fenced code blocks; one `key: value` per line; closed 11-key set and 7 required keys; unknown key, duplicate key, blank line, empty value, missing required key, unclosed block each a violation; exactly one `invalid-declaration` per block whose message lists all violations; `kind`/`form` must be fact-domain members; `form: pointer` requires `owner`; `kind: pin` forbids `sites`; `kind: emphasis` requires `sites` split by `|` with ≥2 items, no empty items (primary `site` membership in `sites` is judged by the emphasis rule in T023 as `emphasis-incomplete`, not an `invalid-declaration` field constraint); `priority` integer; after the `site` locator resolves per T020, nearest non-blank non-comment line must be the `site` heading (text equal) and carrier path equals site path else `invalid-declaration` (an unresolvable site locator yields only `stale-pin`, adjacency not evaluated) — 承载 FR-005 [green: contracts/declaration-and-emphasis.contract.md#C-01] [green: contracts/declaration-and-emphasis.contract.md#C-02]
- [ ] T020 [US1] [blockedBy: T019] Implement `path#Heading` locator resolution in `scripts/python/pin-audit.py` (C-03): path and heading non-empty; target file exists (file not directory) and heading text (verbatim after leading `#` run and one space) appears exactly once; site locator resolution runs before the C-01 adjacency check: unresolvable site (missing file, heading 0 times or >1 times) → `stale-pin` only, adjacency not evaluated; unresolvable in-field `owner` → `dangling-pointer`; OSError / UnicodeDecodeError on carrier or target → one `unreadable-carrier` per unreadable path (deduped by resolved absolute path, line 1, identity `—`) with path and reason, forced exit 3, target recorded in `unreadable` and declaration skipped (never parse failure) — 承载 FR-006 [green: contracts/declaration-and-emphasis.contract.md#C-03]
- [ ] T021 [US1] [blockedBy: T020] Implement fact-domain ownership validation in `scripts/python/pin-audit.py` (C-04): load the three closed-set facts via `declaration_reader.py` and assert member sets equal the engine emission condition table (`KINDS` / `FORMS` / `LABELS` is emission vocabulary only — facts remain sole owner); validate every emitted label belongs to `pinning-finding-labels` members; missing / corrupt / structural mismatch → exit 2 with no reading — 承载 FR-011 [green: contracts/declaration-and-emphasis.contract.md#C-04]
- [ ] T022 [US1] [blockedBy: T021] Implement finding emission and anchoring in `scripts/python/pin-audit.py` (C-13): all 10 labels per data-model E-6 with fields `{label, path, line, message, identity}` — `invalid-declaration`, `dangling-pointer`, `stale-pin`, `emphasis-incomplete`, `emphasis-drift`, `undeclared-duplicate`, `second-owner`, `double-inline-conflict`, `budget-exceeded`, `unreadable-carrier` (line 1, identity `—`); declaration-level findings anchored at the reported declaration (`path` / `line` / site as `identity`) — 承载 FR-006, FR-009, FR-011 [green: contracts/audit-entry.contract.md#C-13]
- [ ] T023 [US1] [blockedBy: T022] Implement theme identity and emphasis grouping in `scripts/python/pin-audit.py` (C-05, C-06): theme identity = owner target when present else verbatim theme; group by identity for emphasis rules (group ≥2 sites requires exactly one complete `kind: emphasis` declaration with primary site in `sites`; listed site without pin / second emphasis / primary site outside `sites` → `emphasis-incomplete`; listed site identity or verbatim theme mismatch → `emphasis-drift`; unlisted pin member or group without emphasis with ≥2 sites → `undeclared-duplicate`); groups never merged by path proximity or text similarity; single-site groups need no emphasis — 承载 FR-007 [green: contracts/declaration-and-emphasis.contract.md#C-05] [green: contracts/declaration-and-emphasis.contract.md#C-06]
- [ ] T024 [US1] [blockedBy: T023] Implement second-owner and double-inline conflict in `scripts/python/pin-audit.py` (C-07, C-08): same verbatim theme group with ≥2 distinct authority values (owner target or absence each one value) → one `second-owner` per group anchored at `(path, line)` first member; same site ≥2 `kind: pin` `form: inline` declarations unless all priority non-null and pairwise distinct → one `double-inline-conflict` per site anchored at first inline — 承载 FR-007 [green: contracts/declaration-and-emphasis.contract.md#C-07] [green: contracts/declaration-and-emphasis.contract.md#C-08]
- [ ] T025 [US1] [blockedBy: T024] Implement budget delegation and exception presentation in `scripts/python/pin-audit.py` (C-09): only `kind: pin` `form: inline` declarations counted; skills family delegates existing `skills/external/improve-skills/scripts/skill-shape.py <carrier> --json` once per inline-pinned skills carrier (total invocations = carrier count; rc 10 → `over-budget`, rc 0 → `within-budget`, else or missing owner → `not-evaluable`); instruction surface takes nearest prior `## ` section and compares its UTF-8 bytes to the `N B` cap (no section / no cap / unreadable → `not-evaluable`); templates and shared → `not-evaluable`; over-budget with any `exception` inline → each excepted declaration enters `exceptions` (`identity` + `reason`) and no finding; otherwise one `budget-exceeded` at first inline; no exception registry — 承载 FR-008 [green: contracts/declaration-and-emphasis.contract.md#C-09]
- [ ] T026 [US1] [blockedBy: T025] Implement reading shape, determinism and exit-code closure in `scripts/python/pin-audit.py` (C-14, C-15, C-16): JSON top-level keys `workspace_root` / `families` / `scanned` / `declarations` / `findings` / `budget` / `exceptions` / `unreadable` / `not_observable` / `exit_scope`; text form sections (scope, declarations, findings, budget, exceptions, unreadable, not observable, absence statement); fixed sort keys (declarations `(path,line)`, findings `(path,line,label)`, exceptions `(path,line)`, budget `path`, unreadable path); repo-relative paths; no timestamps / absolute paths / environment values; two runs byte-identical in both forms; exit codes closed to 0 clean / 1 findings / 2 usage-or-input error (no reading output) / 3 `unreadable-carrier` (carrier or target unreadable; findings still printed; 3 takes precedence over 1); no score / ranking / coverage% / adherence conclusion — 承载 FR-009 [green: contracts/audit-entry.contract.md#C-14] [green: contracts/audit-entry.contract.md#C-15] [green: contracts/audit-entry.contract.md#C-16]
- [ ] T027 [US1] [blockedBy: T026] Implement read-only offline honesty and advisory stance in `scripts/python/pin-audit.py` (C-17, C-18, C-19): zero disk writes (bytecode disabled, no cache/index/lock/temp files), zero network, sole subprocess is the budget owner delegation: exactly one `skill-shape.py <carrier> --json` call per inline-pinned skills carrier (total = carrier count); always carry the 5 `non_observable` strings from the fact; text output carries the fixed absence statement (`absence: the absence of pin declarations is neither compliance nor a defect; this audit observes the delivery surface only.（声明缺席既非遵从也非缺陷；本审计只观测交付面）`); no adherence/violation assertion; empty pinned tree → `declarations: 0` / `findings: 0` exit 0; findings and exceptions disclose only — 承载 FR-002, FR-003, FR-009, FR-014 [green: contracts/audit-entry.contract.md#C-17] [green: contracts/audit-entry.contract.md#C-18] [green: contracts/audit-entry.contract.md#C-19]
- [ ] T028 [US1] [blockedBy: T027] Implement startup validation of the four facts in `scripts/python/pin-audit.py` (C-20): closed-set fact statements are lists whose member sets equal the engine emission table; scan-surface statement is a mapping carrying `rule` / `families` / `instruction_surface` / `exclusions` / `non_observable` keys with `rule` = `source-shadows-runtime`, non-empty families each with `name` / `source` / `runtime`, `exclusions` ≥3, `non_observable` exactly 5; any missing / unparseable / structural mismatch → exit 2 with no reading — 承载 FR-004, FR-011, FR-012 [green: contracts/audit-entry.contract.md#C-20]
- [ ] T029 [US1] [blockedBy: T028] Verify engine behavior: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_engine.py tests/contract/test_pin_audit_declarations.py`; confirm grammar / locator / emphasis / second-owner / double-inline / budget / exception / four-state exit / determinism / read-only / scan-surface matrices and fact missing-corrupt-mismatch exit 2 legs are green; record readings in `.specify/specs/132-pinning-audit/test-evidence/us1-engine.txt` — 承载 FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012

**Checkpoint**: US1 独立可验——引擎在 fixture 上给出确定文本 / JSON 读数与四态退出码，零写盘、零网络，事实失配即退出 2。

---

## Phase 5: User Story 3 - 120 owner 页成为审计语法与语义的唯一定义点，两传感器边界保持 (Priority: P1) 🎯 MVP 成员

**Goal**: 在既有 120 载体族内补全 pin audit 语义（语法 / 键集 / locator / 声明种类与形态 / 主题身份与强调组 / 10 标签含义 / 扫描面与不可观测面 / 两传感器边界）；显式区分声明形态轴与四成员钉形态闭集；既有闭集、计量单位与 109 载体不变。

**Independent Test**: 在 owner 页定位声明语法、键集、locator、主题身份、标签含义与两轴区分句；既有 `tests/contract/test_pinning_owner_page.py` 绿（`FACES` 12）；109 载体相对 T001 基线字节差为零；无第二套注册表 / 存储 / 状态域 / 新命令（guard module `tests/contract/test_pin_audit_owner.py`）。

- [ ] T030 [US3] [blockedBy: T009] Author owner-page audit semantics in `shared/definitions/pinning-definitions.md` (C-21): add the 12th face「审计声明与语义」to the Owner Declaration face list and a new `## Audit Declaration and Semantics(审计声明与语义)` section covering (a) inline block grammar, 11-key closed set, 7 required keys and key constraints; (b) `path#Heading` locator grammar and resolution incl. adjacency; (c) declaration kind (`pin` / `emphasis`) and declaration form (`pointer` / `inline`) meanings; (d) theme identity and emphasis group rules incl. second owner and double-inline conflict; (e) all 10 finding labels meaning and triggers; (f) scan surface (families, source-shadows-runtime rule, exclusions) and the five non-observable honest boundaries; (g) absence statement「声明缺席既非遵从也非缺陷；本审计只观测交付面」; name the four facts and engine path as pointers; `shared/guidelines/pinning-guidelines.md` and `shared/patterns/pinning-pattern.md` pointer-only (no copied definitions) — 承载 FR-013 [green: contracts/owner-and-sensors.contract.md#C-21]
- [ ] T031 [US3] [blockedBy: T030] Author two-axis disambiguation and existing-closed-set protection in `shared/definitions/pinning-definitions.md` (C-22): explicitly distinguish「Declaration Form（声明形态）」∈ {`pointer`, `inline`} (from `pinning-forms`) from the existing「Pin Forms（钉形态）」four-member closed set (`pointer` / `contract-line` / `executable-pin` / `regenerated-copy`, placement forms with rank) as different axes; both `pointer` occurrences read per own axis, not aliases; do not redefine the three existing closed-set tables (7 layer tokens / 4 families, 4 pin forms, AP-01…AP-05) or the counting unit (three table anchored key cells; bilingual concept lines excluded); new explanatory table uses a header distinct from the three declared table headers; new text avoids threshold literals; existing 11 faces' text preserved — 承载 FR-013, FR-014 [green: contracts/owner-and-sensors.contract.md#C-22]
- [ ] T032 [US3] [blockedBy: T031] Author two-sensor boundary and honesty in `shared/definitions/pinning-definitions.md` (C-23, C-24): pin audit is a static-disclosure (delivery-surface) sensor only — existence, resolvability, site completeness, budget; it never observes or states runtime adherence (runtime readings belong to 109 prompt-adherence, owner `shared/definitions/prompt-adherence-definitions.md`); no cross-extrapolation; no pinning-equals-adherence assertion (observational wording only: declared and resolvable — effect unobserved); no second registry / persistent storage / scorer / ranking / pin lifecycle state domain; no new `/speckit.*` command or daemon — 承载 FR-002, FR-014 [green: contracts/owner-and-sensors.contract.md#C-23] [green: contracts/owner-and-sensors.contract.md#C-24]
- [ ] T033 [US3] [blockedBy: T031] Same-trip extend existing guard `tests/contract/test_pinning_owner_page.py`: append the 12th face name「审计声明与语义」to `FACES` tuple (line 40) and change `assert len(FACES) == 11` (line 233) to `== 12`; keep the existing 11 face texts, the three closed-set assertions and the counting assertion (`len(keys) == 16`, line 330) unchanged — 承载 FR-013, FR-018, FR-019
- [ ] T034 [US3] [blockedBy: T032,T033] Verify owner semantics and sensor boundary: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_owner.py tests/contract/test_pinning_owner_page.py`; confirm 109 carriers (see `shared/definitions/prompt-adherence-definitions.md`, see `scripts/python/prompt-adherence.py`, five `prompt-adherence-*.yaml` facts) byte-identical to the T001 sha256 baseline; record readings in `.specify/specs/132-pinning-audit/test-evidence/us3-owner.txt` — 承载 FR-013, FR-014

**Checkpoint**: US3 独立可验——owner 页可定位全部审计语义与两轴区分句；既有闭集 / 计量守卫绿；109 零字节差；无第二机制。

---

## Phase 6: User Story 4 - 必要接线：plan 作者侧、implement 消费侧与双身份分发 (Priority: P2)

**Goal**: 既有命令模板各加一条非阻断指针 bullet（作者侧 / 消费侧）；`framework-map.md` 登记新引擎 + 四事实行并补注 owner-page 行；镜像与 per-tool 副本由既有生成器产出；fresh `specify init` 收到全部产物。

**Independent Test**: 检查两模板接线行与 per-tool 副本；运行镜像 / 副本 `--check` 零漂移；`framework-map.md` 新行可解析；fresh-init fixture 产物在位（guard modules `tests/contract/test_pin_audit_wiring.py` 与 `tests/integration/test_pinning_audit_init.py`）。

- [ ] T035 [US4] [blockedBy: T009] Author author-side plan wiring in `templates/commands/plan.md` (C-28): add exactly one `- **Pinning (author side)**:` pointer bullet inside `## Skill Delegation` immediately after the `- **Outputs**:` entry (line 60); when plan mandates a contract inline block or names a pinned heading, write a pin declaration in the declared form recorded by the 120 owner doc (`shared/definitions/pinning-definitions.md`) and record the plan as the block's pinning artifact; point also at `shared/guidelines/pinning-guidelines.md`; non-blocking; do not copy owner criteria; do not add a `##` section — 承载 FR-015 [green: contracts/wiring-and-distribution.contract.md#C-28]
- [ ] T036 [US4] [blockedBy: T035] Author consumer-side implement wiring in `templates/commands/implement.md` (C-29): add exactly one `- **Pinning (consumer side)**:` pointer bullet inside `## Skill Delegation` immediately after `- **Outputs**:` (line 52); at wrap-up, when the tree carries pin declarations, run `python3 .specify/scripts/python/pin-audit.py --workspace-root <repo>` once, carry findings and exceptions as disclosed non-blocking facts into the wrap-up report, report exit 3 unreadable carriers honestly (never read as clean); no auto-fix, findings not a blocking gate; do not add a `##` section — 承载 FR-016 [green: contracts/wiring-and-distribution.contract.md#C-29]
- [ ] T037 [US4] [blockedBy: T036] Register new engine, four facts and owner-page note in `shared/definitions/framework-map.md`: add pointer rows for `scripts/python/pin-audit.py` and the four `shared/declarations/facts/pinning-*.yaml` fact files (paths resolvable), annotate the existing owner-page row in place (audit semantics face) without changing existing `.specify/shared/...` occurrence counts — 承载 FR-017
- [ ] T038 [US4] [blockedBy: T037,T028] Generate mirrors and per-tool copies via existing generators (C-30): run `python3 scripts/python/sync-mirrors.py --write` for the touched pairs (scripts → `.specify/scripts`, shared → `.specify/shared`) and `python3 scripts/python/regen-command-copies.py` for the 8 per-tool plan/implement copies (`.claude/commands/speckit.{plan,implement}.md`, `.github/prompts/speckit.{plan,implement}.prompt.md`, `.qoder/commands/speckit.{plan,implement}.md`, `.opencode/command/speckit.{plan,implement}.md`); then confirm `python3 scripts/python/sync-mirrors.py --check` and `python3 scripts/python/regen-command-copies.py --check` show zero NEW drift against the T001 baseline and `cmp` exits 0 for every touched source/mirror pair; record readings in `.specify/specs/132-pinning-audit/test-evidence/us4-mirrors.txt` — 承载 FR-015, FR-016, FR-017 [green: contracts/wiring-and-distribution.contract.md#C-30]
- [ ] T039 [US4] [blockedBy: T038] Verify wiring and distribution: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_wiring.py tests/integration/test_pinning_audit_init.py`; confirm both template anchors, per-tool copies carry the new bullets, framework-map rows resolve, fresh-init fixture receives engine / four facts / updated owner doc / copies, and an unpinned tree exits 0; record readings in `.specify/specs/132-pinning-audit/test-evidence/us4-wiring.txt` — 承载 FR-015, FR-016, FR-017

**Checkpoint**: US4 独立可验——接线行可定位、副本与镜像零新增漂移、framework-map 行可解析、fresh-init 收到全部产物。

---

## Phase 7: User Story 5 - 确定性守卫、既有守卫不回退与写作合规 (Priority: P2)

**Goal**: 新守卫覆盖引擎 / 事实 / owner / 接线分发且每项检查带红绿 fixture 与反例样本；既有 pinning 守卫与相关模块仅按结构扩展且不削弱；失败名相对冻结基线零新增；零新增第三方依赖；写作纪律合规。

**Independent Test**: 经 `scripts/bash/run-tests.sh` 运行新增与既有相关模块，逐项红 / 绿断言与基线差集；`script-interface-check.py` 零新增违规；变更集与依赖审计读数。

- [ ] T040 [US5] [blockedBy: T029,T039] Complete and run the new guard suite via `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_engine.py tests/contract/test_pin_audit_declarations.py tests/contract/test_pin_audit_owner.py tests/contract/test_pin_audit_wiring.py tests/integration/test_pinning_audit_init.py` (C-31): confirm (a) engine classes, (b) four facts registration / required keys / member drift, (c) owner page semantics / two axes / closed sets / 109 zero diff, (d) wiring / copies / mirrors / framework-map / fresh-init all green with each check carrying red and green fixtures and counterexamples; offline deterministic; record full output and pass/fail counts in `.specify/specs/132-pinning-audit/test-evidence/guard-suite.txt` — 承载 FR-019 [green: contracts/wiring-and-distribution.contract.md#C-31]
- [ ] T041 [US5] [blockedBy: T040] Verify existing guards and zero new failures (C-32): run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/contract/test_declaration_facts.py tests/integration/test_pinning_fresh_init.py --names-out <current>`; compare failure-name sets against the implement-entry frozen baseline (owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs; `comm -13` empty); confirm the two same-trip extensions (FACES 11→12, `POST_132_FACT_KEYS`) are additive, existing assertions not weakened, baseline-red tests add no new failure names; run `python3 scripts/python/script-interface-check.py` with zero new violations for the new engine; record readings in `.specify/specs/132-pinning-audit/test-evidence/existing-guards.txt` — 承载 FR-010, FR-018, FR-019 [green: contracts/wiring-and-distribution.contract.md#C-32]
- [ ] T042 [US5] [blockedBy: T041] Scope closure audit and writing-discipline verification (C-25, closed-set-claims five elements): compute the change set from feature base `3ee961a171565325fbab611b25f612746aa9c0ed` (`git diff --name-only 3ee961a1..HEAD` union untracked per `git status --porcelain`) and classify every path as Expected Artifact Set member / `.specify/specs/132-pinning-audit/` path-prefix file (all files under the feature spec subtree: `requirements.md`, `checklists/`, `checkpoints/`, `journal.md`, `coverage-baseline.txt`, `test-evidence/`, `notes/`, per SC-009) / `.specify/features/120-pinning-methodology.md` / violation; assert violation count 0, zero new mechanisms / commands / services / second registry / store / scorer / pin lifecycle state domain, existing spec dirs (129 and earlier) untouched, no existing assertion weakened, `requirements.md` `**Input**` verbatim intact; check writing discipline (bilingual core concepts in shared definitions, user-facing comprehension, closed-set-claims five elements); write readings into `.specify/specs/132-pinning-audit/test-evidence/scope-closure.txt` and `verification.md` § Scope readings — 承载 FR-001, FR-002, FR-018, FR-020 [green: contracts/owner-and-sensors.contract.md#C-25]
- [ ] T043 [US5] [blockedBy: T042] Zero-new-dependency verification (C-26): audit imports of `scripts/python/pin-audit.py` and the five guard modules — CPython standard library and existing in-repo helpers only (see `scripts/python/script_interface_cli.py`, see `scripts/python/declaration_reader.py`); confirm `pyproject.toml` dependency set and `requires-python = ">=3.8"` unchanged, no new packaging dependency or build step; write readings into `.specify/specs/132-pinning-audit/test-evidence/dependencies.txt` — 承载 FR-018 [green: contracts/owner-and-sensors.contract.md#C-26]

**Checkpoint**: US5 独立可验——新守卫全绿、既有守卫零新增失败、范围与依赖审计闭合。

---

## Phase 8: User Story 6 - 委托原文逐字承载与阶段证据闭合 (Priority: P3)

**Goal**: 委托原文逐字承载保持有效；requirements / plan / tasks 阶段证据文件与 E3 `stage-status` 行闭合；固定身份纪律保持（不运行 `create-new-requirements.sh`，不改既有 spec 目录）。

**Independent Test**: 检查 `test-evidence/` 既有证据与阶段记录；核对 `**Input**` 与 brief §1.1 一致（T003 复验）；确认分支 / 特性 ID / slug 未漂移、129 及更早 spec 目录未改写。

- [ ] T044 [US6] [blockedBy: T009] Stage evidence closure audit (C-33): verify requirements / plan / tasks evidence intact (see `.specify/specs/132-pinning-audit/test-evidence/flow-class-lookup.txt`, `requirements-validator.txt`, `pre-analyze.txt`, `verbatim-check.txt`, `measurements-2026-12-18.txt`, `requirements.jsonl`, `plan-measurements.txt`, `plan-gates.txt`, `plan-audit.md`, `plan.jsonl`, `tasks-gates.txt`, `tasks.jsonl`), fixed identity 132 / slug `pinning-audit` / branch `132-pinning-audit` unchanged, `create-new-requirements.sh` not run, existing spec dirs (129 and earlier) byte-identical to the feature base; record readings in `.specify/specs/132-pinning-audit/test-evidence/us6-evidence-closure.txt` — 承载 FR-020 [green: contracts/wiring-and-distribution.contract.md#C-33]

**Checkpoint**: US6 独立可验——委托原文与阶段证据闭合、固定身份与既有 spec 目录零漂移。

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: quickstart 实录、`verification.md` 逐 SC 证据收口、registry 两载体同步与 Completion Gate 终态复验。本相位不携带故事标签。

- [ ] T045 [P] [blockedBy: T042] Quickstart run: execute the applicable scenarios of `.specify/specs/132-pinning-audit/quickstart.md` — S-2 baseline commands (`sync-mirrors.py --check`, `regen-command-copies.py --check`), S-3a/S-3b/S-3c engine fixture runs through the guard modules, S-4 wiring/distribution checks — and write real command outputs plus teardown (none) into `.specify/specs/132-pinning-audit/notes/quickstart-run.md` — 承载 FR-003, FR-015, FR-016, FR-017
- [ ] T046 [blockedBy: T042] Close `.specify/specs/132-pinning-audit/verification.md`: write one `SC-NNN_<field>=<value>` block per SC-001…SC-010 (keys `SC-NNN_status=` / `SC-NNN_value=` / `SC-NNN_note=`, status vocabulary owned by `.specify/templates/verification-log-template.md`; final-path criteria SC-001…SC-006 must read `status=pass`; supporting path per measured readings); execute the feature smoke command `bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_engine.py`, capture raw output and exit status into `.specify/specs/132-pinning-audit/test-evidence/smoke-2026-12-18.txt`, write exactly one three-key smoke record into `verification.md` (`smoke_command=`, `smoke_exit_code=0`, `smoke_evidence_path=`) per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary — 承载 FR-001, FR-019
- [ ] T047 [blockedBy: T045,T046] Sync the two lifecycle carriers: update `.specify/features/132-pinning-audit.md` (Status Tracking implement row, Key Changes, Implementation Notes, Last Updated) and the 132 row of `.specify/features.md` (implementation readings + Last Updated; table header and data row edited in the same trip; Feature 120 status stays Ready for Review; `Total Features` unchanged) — 承载 FR-019
- [ ] T048 [blockedBy: T046,T047] Completion Gate final re-validation: run GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/132-pinning-audit/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始（三条行写目标互不相交）
- **Foundational (Phase 2)**: T004–T008 五个守卫模块可并行创作，T009 红跑依赖它们并阻塞全部内容编辑（T010 起 MUST NOT 先于 T009）
- **US2 (Phase 3)**: 依赖 T009；四份事实文件（T010–T013）可并行，随后 T014 登记 → T015 既有守卫扩展 → T016 验证
- **US1 (Phase 4)**: 依赖 US2 事实文件（T010–T013）与 T009；引擎单一文件顺序实现 T017 → T018 → T019 → T020 → T021 → T022 → T023 → T024 → T025 → T026 → T027 → T028 → T029
- **US3 (Phase 5)**: 依赖 T009；owner 页 T030 → T031 → T032；T033 扩展既有守卫；T034 验证
- **US4 (Phase 6)**: 依赖 T009；接线 T035 → T036 → T037；镜像 / 副本生成 T038 依赖 T037 与引擎 T028；T039 验证
- **US5 (Phase 7)**: 依赖 US1 验证（T029）与 US4 验证（T039）；T040 守卫套件 → T041 既有守卫零新增失败 → T042 范围闭包 → T043 零新增依赖
- **US6 (Phase 8)**: 依赖 T009；T044 阶段证据闭合审计（只读）
- **Polish (Phase 9)**: 依赖范围闭包（T042）；T045 quickstart 与 T046 `verification.md` 收口；随后 T047 两载体同步 → T048 Completion Gate 终态复验

### User Story Dependencies

- US1 / US2 / US3（P1）：共同构成 MVP——事实（US2）是引擎启动校验与扫描面的机器 owner；引擎（US1）消费事实；owner 页（US3）拥有语义并守护既有闭集与 109 边界
- US4（P2）：消费 US2 事实、US3 owner 页与 US1 引擎完成必要接线与双身份分发
- US5（P2）：把全部新行为与既有守卫纳入经唯一入口运行的确定性套件并做范围 / 依赖 / 写作审计
- US6（P3）：委托原文与阶段证据闭合、固定身份纪律的只读审计

### Parallel Opportunities

- Phase 1：T001 / T002 / T003 写不同证据文件、读不同输入，三者可并行
- Phase 2：T004 / T005 / T006 / T007 / T008 各自只写一个守卫模块（不同文件），五者可并行；T009 红跑聚合五者
- Phase 3：T010 / T011 / T012 / T013 四个事实文件互不相交，可并行
- Phase 9：T045（quickstart 实录）与其他行写目标不同
- 其余行共享同一源文件、同一证据汇或同一生成器输入 → 串行（write-conflict 缺省）

### Within Each User Story

守卫模块已存在（Foundational）→ author-section（事实 / 引擎 / owner 文档 / 模板）→ 经唯一入口运行该故事的守卫对应类 → 认领绿点 → 下一故事；镜像与命令副本只在 US4 由既有生成器扇出；既有守卫只在受影响钉值处同趟扩展（F-5 / F-7），不削弱。

---

## Parallel Example: Setup & Foundational & US2

```bash
# Phase 1: three disjoint evidence writes
T001: pre-change measurements -> .specify/specs/132-pinning-audit/notes/pre-change-measurements.md
T002: clause coverage accounting -> .specify/specs/132-pinning-audit/test-evidence/coverage-accounting.txt
T003: verbatim re-check -> .specify/specs/132-pinning-audit/test-evidence/verbatim-check-implement.txt

# Phase 2: five guard modules in parallel (distinct test files)
T004: tests/contract/test_pin_audit_engine.py
T005: tests/contract/test_pin_audit_declarations.py
T006: tests/contract/test_pin_audit_owner.py
T007: tests/contract/test_pin_audit_wiring.py
T008: tests/integration/test_pinning_audit_init.py

# Phase 3: four fact files in parallel
T010: shared/declarations/facts/pinning-declaration-kinds.yaml
T011: shared/declarations/facts/pinning-forms.yaml
T012: shared/declarations/facts/pinning-finding-labels.yaml
T013: shared/declarations/facts/pinning-scan-surface.yaml
```

---

## Implementation Strategy

### MVP First

**MVP scope**: US2 + US1 + US3（三个 P1 故事的并集——四份声明事实 + 确定性引擎 + owner 语义与边界，使「钉住是否仍成立」有确定读数且不破坏既有闭集）；US4（接线与分发）、US5（守卫 / 零回退 / 写作合规）、US6（证据闭合）为 P2 / P3 增量。

1. 完成 Phase 1 Setup
2. 完成 Phase 2 Foundational（五个守卫模块 + 红跑，阻塞任何内容编辑）
3. 完成 US2 + US1 + US3 → 按各自 Checkpoint 独立验证（MVP）
4. 完成 US4 / US5 / US6（接线与分发、守卫套件与范围审计、证据闭合）
5. 完成 Polish（quickstart、`verification.md` 收口、载体同步、Completion Gate 终态复验）

### Incremental Delivery

- US2：四份声明事实 + flat-key 登记 → 封闭值域与扫描面有唯一机器 owner
- US1：只读确定性引擎 → 声明语法 / locator / 强调组 / 预算 / 四态退出码读数可用
- US3：owner 页语义与两轴区分 → 声明写法有唯一定义点，两传感器边界保持
- US4：plan / implement 接线与镜像 / 副本 / fresh-init 分发 → 审计随框架分发并接入既有命令
- US5：守卫套件、既有守卫零回退、范围与依赖审计 → 行为与边界可回归
- US6：证据闭合与固定身份审计 → 阶段留痕闭合
- Polish：quickstart 实录、SC 证据收口、Completion Gate

### Parallel Team Strategy

单单元任务集（single-unit）：按相位顺序串行执行；标记 `[P]` 的行仅在写目标互不相交时可并行执行。

---

## Notes

- `[P]` 任务 = 不同写目标、无未完成依赖；`[P]` 行写各自证据文件或独立文件
- `[green:]` 33 个条款各恰认领一次（33 条款 / 33 认领），同契约内按条款序递增；引擎 `scripts/python/pin-audit.py` 单一写者链（T017–T028）
- 红先义务与红跑门：T009 捕获红跑原始记录，`verification.md` 五键块按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary；GATE-5 复验
- 既有失败基线以名字级 `comm -13` 相对比较判定，不以「全绿」作绝对判据；既有基线红项（`test_pinning_distribution.py` 两测）不新增失败名
- 实现只在框架源编辑；`.specify/` 镜像只由 `sync-mirrors.py --write` 生成，per-tool 副本只由 `regen-command-copies.py` 再生，不手改
- 提交粒度：按相位 / 逻辑组提交；不 push（派发约束）；仓库既有脏文件不提交不还原

**Note on counts**: 本文件的任务行与条款认领数由 `validate-tasks.py` 与 `account-clause-coverage.py` 复算，不在正文预写可能漂移的计数。
