# Tasks: Gitignore Discipline（忽略纪律）

**Requirement ID**: 125
**Requirement Key**: 125-gitignore-discipline
**Related Feature**: 125 Gitignore Discipline（忽略纪律）
**Input**: Design documents from `.specify/specs/125-gitignore-discipline/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (5 files, 24 clauses C-01…C-24), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `9f1e77d8a`（Expected Artifact Set standard：33 成员；Mirror Obligations 6 source rows + 1 no-mirror row；Fact Impact Sweep affected 4 test files / 6 fact entries）

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md`）要求 Write or update tests BEFORE implementing new behavior；本特性交付可执行行为（只读门控脚本 + pytest 契约/结构守卫）与结构契约（owner 页 / 宪法 / instructions / 钉值），不属 Principle VII 的 template-only 豁免；测试形态为守卫模块 `tests/contract/test_gitignore_discipline.py`（经唯一入口 `scripts/bash/run-tests.sh` 运行，先红后绿）；红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T005），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理派发，故无 dispatch/settle 区间读数）。

**Organization**: 任务按用户故事分组；每个故事按 doc-feature 形态推进：author-section（规则正文 / 模板 / 脚本）→ mirror-parity（既有生成器扇出并核对）→ guard-verify（守卫面转绿）→ refresh-verify（终态复采）。结构守卫模块与其红跑在 Foundational 落地并阻塞全部内容编辑；共享守卫模块先红，各故事行认领自己的绿点。

## Definition of Done (DoD)

- DoD-1: 规则正文唯一 owner 页 `shared/guidelines/gitignore-discipline.md`（+ `.specify/shared/guidelines/gitignore-discipline.md` 镜像）落位；宪法 live `XXVI.` / template `XXV.` 与 instructions 四阶段章节只承载摘要 + 指针；既有 owner 页仅 `artifact-commit-step.md` 加一行指针
- DoD-2: 只读门控脚本 `scripts/python/gitignore-gate.py`（+ 镜像）实现 `check-ignore` / `classify` 两动作、封闭判决与退出码 0/1/2，确定性、零写盘、无网络
- DoD-3: 守卫模块 `tests/contract/test_gitignore_discipline.py` 覆盖 FR-013(a)–(e)、FR-015/016/017 例外与边界、结构断言；经唯一入口 `scripts/bash/run-tests.sh` 先红后绿
- DoD-4: 同趟重钉 4 个既有测试文件的受影响钉值，既有守卫断言不削弱，失败名相对冻结基线零新增
- DoD-5: 框架源经 `sync-mirrors.py` / `generate-instructions.sh` / `specify init` 分发，镜像 byte-identical，fresh init fixture 收到规则与 `.specify/.gitignore`
- DoD-6: 范围闭合（变更集 ⊆ Expected Artifact Set ∪ 证据落点类；零新机制 / 服务 / 第二分类数据文件），registry 两载体同步，`verification.md` 逐 SC 证据收口

**DoD Status**: pending

## Completion Gate

- GATE-1: Targeted + related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py tests/contract/test_constitution_double_landing.py tests/contract/test_fast_fail_discipline.py tests/contract/test_pinning_distribution.py tests/contract/test_script_interface_contract.py tests/contract/test_temp_directory_discipline.py tests/contract/test_directory_governance.py tests/contract/test_root_gitignore_anchoring.py tests/contract/test_specify_gitignore_template.py tests/contract/test_channel_engineering.py tests/integration/test_specify_gitignore_install.py` and the `comm -13` name-level diff against the implement-entry frozen baseline is empty (the module list includes the 122 instructions closure guard `tests/contract/test_channel_engineering.py`, added in review-repair-r1; baseline path/flag/comparison form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs)
- GATE-2: Every mirror obligation from plan.md is verified byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` shows no NEW drift against the pre-edit baseline and `cmp` exits 0 for each touched source/mirror pair
- GATE-3: No `[ ]` or `[>]` task rows remain — check: `grep -cE '^- \[[ >]\]' .specify/specs/125-gitignore-discipline/tasks.md` returns 0
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/125-gitignore-discipline/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row, emitted because this feature claims red-first; over `.specify/specs/125-gitignore-discipline/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/125-gitignore-discipline/verification.md` exits 0 (each `## Red-run record — ` block carries each of the five keys exactly once, no key outside a labeled block, at least one block); (B) `grep -cE '^red_run_exit_code=' .specify/specs/125-gitignore-discipline/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/125-gitignore-discipline/verification.md`; (C) `grep -cE '^red_run_failing_count=' .specify/specs/125-gitignore-discipline/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/125-gitignore-discipline/verification.md`; (D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/125-gitignore-discipline/verification.md` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' .specify/specs/125-gitignore-discipline/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/125-gitignore-discipline/verification.md`; then RUN→READ: confirm the names/count agreement and that every red-first claim cites a label that exists and covers the same test set; condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 条目（4 test files / 6 fact entries）+ `### Expected Artifact Set` 的 33 成员 + C-23 的**证据落点类**（族类一行，非 EAS 第 34 成员）；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/125-gitignore-discipline/plan.md` | verify | T001, T026 | plan-stage artifact landed; baseline and allowed-delta derive from it |
| 2 | expected-artifact | `.specify/specs/125-gitignore-discipline/research.md` | verify | T001 | M-01…M-11 / C-D1…C-D6 design input; re-measured at generation time |
| 3 | expected-artifact | `.specify/specs/125-gitignore-discipline/data-model.md` | verify | T004, T011, T012 | E-1…E-11 / I-01…I-10 / V-01…V-12 drive fixture and gate-script assertions |
| 4 | expected-artifact | `.specify/specs/125-gitignore-discipline/quickstart.md` | verify | T025 | S-2 / S-3 / S-4 re-run writes notes/quickstart-run.md |
| 5 | expected-artifact | `.specify/specs/125-gitignore-discipline/contracts/input-and-verbatim.contract.md` | verify | T003 | C-01 verbatim re-check |
| 6 | expected-artifact | `.specify/specs/125-gitignore-discipline/contracts/governance-landing.contract.md` | verify | T006, T008, T014, T018, T023 | C-02…C-07 green-point partition |
| 7 | expected-artifact | `.specify/specs/125-gitignore-discipline/contracts/gate-interface.contract.md` | verify | T011, T012, T016 | C-08…C-13 green-point partition |
| 8 | expected-artifact | `.specify/specs/125-gitignore-discipline/contracts/owner-page-rules.contract.md` | verify | T014, T015, T017 | C-14…C-19 green-point partition |
| 9 | expected-artifact | `.specify/specs/125-gitignore-discipline/contracts/guard-and-wiring.contract.md` | verify | T004, T010, T026, T027 | C-20…C-24 green-point partition |
| 10 | expected-artifact | `.specify/specs/125-gitignore-discipline/feature-ref.md` | verify | T015, T026 | delivery roots / mirror mapping / FR→clause and SC→evidence mapping |
| 11 | expected-artifact | `.specify/specs/125-gitignore-discipline/verification.md` | produce | T005, T017, T026, T029, T030 | red-run records, review dimensions, scope readings, SC status lines, smoke record, gate readings |
| 12 | expected-artifact | `.specify/specs/125-gitignore-discipline/requirements.md` | update | T003 | only if verbatim re-check fails; otherwise read-only |
| 13 | expected-artifact | `templates/constitution-template.md` | update | T006 | add `XXV. Gitignore Discipline (忽略纪律)` principle block |
| 14 | expected-artifact | `.specify/templates/constitution-template.md` | update | T022 | mirror generated by `sync-mirrors.py --write` |
| 15 | expected-artifact | `.specify/constitution.md` | update | T006 | live `XXVI.` principle + Sync Impact Report + version 1.23.0 |
| 16 | expected-artifact | `templates/instructions-template.md` | update | T008 | add top-level `## Gitignore Discipline (忽略纪律)` section |
| 17 | expected-artifact | `.specify/templates/instructions-template.md` | update | T022 | mirror generated by `sync-mirrors.py --write` |
| 18 | expected-artifact | `.specify/instructions.md` | update | T009 | live refreshed by `generate-instructions.sh` |
| 19 | expected-artifact | `shared/guidelines/gitignore-discipline.md` | produce | T014 | single rule-body owner page |
| 20 | expected-artifact | `.specify/shared/guidelines/gitignore-discipline.md` | produce | T022 | mirror generated by `sync-mirrors.py --write` |
| 21 | expected-artifact | `shared/workflow/artifact-commit-step.md` | update | T010 | `## The step` one-line pointer before step 1 (pure addition) |
| 22 | expected-artifact | `.specify/shared/workflow/artifact-commit-step.md` | update | T022 | mirror generated by `sync-mirrors.py --write` |
| 23 | expected-artifact | `scripts/python/gitignore-gate.py` | produce | T011, T012 | read-only gate script (`check-ignore` / `classify`) |
| 24 | expected-artifact | `.specify/scripts/python/gitignore-gate.py` | produce | T022 | mirror generated by `sync-mirrors.py --write` (scripts pair strict) |
| 25 | expected-artifact | `skills/internal/manage-constitution/SKILL.md` | update | T018 | MUST-include 18th entry |
| 26 | expected-artifact | `.specify/skills/internal/manage-constitution/SKILL.md` | update | T022 | mirror generated by `sync-mirrors.py --write` |
| 27 | expected-artifact | `tests/contract/test_gitignore_discipline.py` | produce | T004 | new guard module (FR-013 min set + exceptions/boundary + structure) |
| 28 | affected-pinned-test | `tests/contract/test_constitution_double_landing.py` | execute re-pin | T018 | F-6: TEMPLATE 24→25 / LIVE 25→26 / COMMAND 17→18 / watchlist 11→12 |
| 29 | affected-pinned-test | `tests/contract/test_fast_fail_discipline.py` | execute re-pin | T019 | F-6b / F-7 / F-8 / F-9: version 1.22.0→1.23.0, watchlist 11→12, rows 25/24→26/25, sections 42/43→43/44 |
| 30 | affected-pinned-test | `tests/contract/test_pinning_distribution.py` | execute re-pin | T020 | F-8: section literals 42/43→43/44 and mutation leg |
| 31 | affected-pinned-test | `tests/contract/test_script_interface_contract.py` | execute re-pin | T021 | F-10: test_c26 MUST-include count 14→18 |
| 32 | expected-artifact | `.specify/features/125-gitignore-discipline.md` | update | T028 | feature detail synced with implementation facts |
| 33 | expected-artifact | `.specify/features.md` | update | T028 | 125 row synced with implementation facts |
| 34 | evidence-sink (class) | `.specify/specs/125-gitignore-discipline/test-evidence/`, `.specify/specs/125-gitignore-discipline/notes/`, `.specify/specs/125-gitignore-discipline/coverage-baseline.txt` | produce | T001, T002, T003, T005, T007, T009, T013, T015, T016, T017, T022, T023, T024, T025, T026, T027, T029, T030 | C-23 evidence sink class: not an EAS member; family included for scope audit |

- **Fact Impact Sweep**: F-1…F-5、F-6b/fast-fail 之外的 coincidental 命中均不改动；4 个受影响测试文件的 affected 条目已全部映射到 T018–T021 的 execute re-pin 行。
- **Action 词表**: `produce` / `update` / `execute re-pin` 按模板；`verify` 用于 plan 阶段（`9f1e77d8a`）已落盘、implement 只消费或复验的成员（与 124 先例同形的窄扩展）。

## Format

`- [ ] TNNN [P?] [USn?] description with file path`，单行；`[green: contracts/<file>#<C-NN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用带具体任务号的 blockedBy 标签（括号形态归模板 § Format）；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有 pytest + 本地 git CLI），故无 Environment Prerequisites 节。

## Premise Verification (generation-time measurements, 2026-12-14)

```text
$ grep -cE '^### [IVXL]+\. ' .specify/constitution.md
25
$ grep -cE '^### [IVXL]+\. ' templates/constitution-template.md
24
$ grep -c '^## ' .specify/instructions.md
43
$ grep -c '^## ' templates/instructions-template.md
42
$ grep -n 'TEMPLATE_COUNT = \|LIVE_COUNT = \|COMMAND_COUNT = ' tests/contract/test_constitution_double_landing.py
77:TEMPLATE_COUNT = 24
86:LIVE_COUNT = 25
94:COMMAND_COUNT = 17
$ grep -n 'len(entries) == 11\|1\.22\.0\|TPL_EXPECTED = 42\|LIVE_EXPECTED = 43\|len(rows) == 25\|len(before) == 24' tests/contract/test_fast_fail_discipline.py
785:    TPL_EXPECTED = 42
786:    LIVE_EXPECTED = 43
1117:    assert m.group(1) == "1.22.0", ...
1307:    assert len(entries) == 11, ...
1357:    assert len(rows) == 25, ...
1367:    assert len(before) == 24, ...
$ grep -n 'tpl.group(1) == "42"\|live.group(1) == "43"\|TPL_EXPECTED = 42\|LIVE_EXPECTED = 43' tests/contract/test_pinning_distribution.py
194:    assert tpl.group(1) == "42", ...
195:    assert live.group(1) == "43", ...
534:    reverted = source.replace("TPL_EXPECTED = 42", "TPL_EXPECTED = 41").replace(
535:        "LIVE_EXPECTED = 43", "LIVE_EXPECTED = 42")
$ grep -n 'len(names) == 14' tests/contract/test_script_interface_contract.py
367:    assert len(names) == 14, (
$ sed -n '/- \*\*MUST include\*\*/,/^#/p' skills/internal/manage-constitution/SKILL.md | grep -c '^  - \*\*'
17
$ cmp .specify/.gitignore templates/gitignore-specify-template
# rc 0, byte-identical (34 lines)
$ python3 scripts/python/sync-mirrors.py --check
# rc 0; templates 23 / shared 139 / scripts 139 / skills/internal 163 files byte-identical; six projection checks ok
```

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 证据落点、编辑前冻结基线与条款覆盖基线就绪；三条 Setup 行读写互不相交（写目标各异）。

- [X] T001 [P] Create `.specify/specs/125-gitignore-discipline/notes/` and record pre-edit baseline measurements in `.specify/specs/125-gitignore-discipline/notes/pre-change-measurements.md`: re-derive principle counts (`grep -cE '^### [IVXL]+\. ' .specify/constitution.md` → 25; `templates/constitution-template.md` → 24), instructions top-level section counts (`.specify/instructions.md` → 43; `templates/instructions-template.md` → 42), the pinned literals in `tests/contract/test_constitution_double_landing.py`, `tests/contract/test_fast_fail_discipline.py`, `tests/contract/test_pinning_distribution.py`, `tests/contract/test_script_interface_contract.py`, the mirror baseline `python3 scripts/python/sync-mirrors.py --check` (rc 0), and `cmp .specify/.gitignore templates/gitignore-specify-template` (byte-identical); record each command + full output + date; failure-name baseline path / capture flag / comparison form stay owned by `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated) — 承载 FR-020、FR-023；验证：file exists with commands, outputs and 2026-12-14 date
- [X] T002 Freeze clause coverage baseline `.specify/specs/125-gitignore-discipline/coverage-baseline.txt`: `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/125-gitignore-discipline --freeze > .specify/specs/125-gitignore-discipline/coverage-baseline.txt` (read-only engine; corpus excludes this spec), then run accounting `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/125-gitignore-discipline` and write claimed / clause-uncovered / FR-lane readings into `.specify/specs/125-gitignore-discipline/test-evidence/coverage-accounting.txt` — 验证：freeze rc 0 and accounting records both readings (claim-time reading, not a gate verdict)
- [X] T003 [P] Re-verify the commission Input verbatim against the dispatch brief §1 and record the character-level comparison in `.specify/specs/125-gitignore-discipline/test-evidence/verbatim-check-implement.txt`; `.specify/specs/125-gitignore-discipline/requirements.md` is read-only unless the comparison fails, in which case repair only the `**Input**` quote in place — 承载 FR-001、SC-008，[green: contracts/input-and-verbatim.contract.md#C-01]

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 结构守卫模块与其红跑是一切内容编辑的阻塞前提（先红后绿；守卫对尚未存在的门控脚本/owner 页/宪法原则/instructions 节判红）。

**⚠️ CRITICAL**: 任何实现或内容编辑（T006 起）MUST NOT 先于 T005 的红跑发生。

- [X] T004 Author guard module `tests/contract/test_gitignore_discipline.py`: deterministic, no-network fixtures in `tmp_path` via `git init` (including the worktree form with `.git` as a file) exercising `scripts/python/gitignore-gate.py`; FR-013(a)–(e) red/green cases ((a) unignored-undeclared new path staged → `unignored-undeclared` reject exit 1; (b) ignored path staged without authorization → `ignored` reject exit 1; (c) untracked unstaged ignored scratch not a candidate / no violation; (d) intended unignored new file → `intended` allow exit 0; (e) pre-write check: ignored sanctioned root → `ignored` exit 0, uncovered path → `not-ignored` exit 1); FR-015 five exceptions condition-true allow / condition-false deny (atomic-write temp cleaned not a candidate and residue is violation; library/OS temp dir and out-of-repo path not candidates, absolute and `..` paths exit 2; dated record as intended deliverable allowed, ignored without authorization rejected; valid authorization allowed / missing-field or self-authorization rejected); FR-016 tracked file matching ignore pattern reported only as `tracked-ignored` finding without `git rm --cached` or deletion; FR-017 non-git context explicit degradation (`check-ignore` `non-git` exit 2; `classify` exit 2, no false green); determinism (two runs identical stdout, no working-tree mutation), paths with spaces and non-ASCII via NUL-safe stdin; structure assertions (live/template constitution principle title `Gitignore Discipline (忽略纪律)`, instructions section title + four stages + resolvable pointers, owner page and mirror byte-identical, owner definition point count = 1 with owner `##` headings absent from projection surfaces and existing owner pages, `shared/workflow/artifact-commit-step.md` pointer line in place, existing owner body not copied/rewritten); `pytestmark = pytest.mark.contract`; CPython ≥3.8 stdlib only; MUST NOT modify or weaken existing tests — 承载 FR-013、FR-015、FR-016、FR-017，[green: contracts/guard-and-wiring.contract.md#C-20] [green: contracts/guard-and-wiring.contract.md#C-21]；验证：`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_gitignore_discipline.py` collects successfully (rc 0)
- [X] T005 [blockedBy: T004] Red run before any implementation or content edit: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py` on the tree where the gate script, owner page, constitution principle and instructions section are still absent, capture command + full output + exit status once into `.specify/specs/125-gitignore-discipline/test-evidence/red-first-2026-12-14.txt`; verify every failure reason is missing subject (never import/regex/fixture errors); write the five-key `## Red-run record — ` block per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary into `.specify/specs/125-gitignore-discipline/verification.md` and the same run record into `.specify/specs/125-gitignore-discipline/notes/red-first-evidence.md` pointing at the capture file — 承载 FR-013

---

## Phase 3: User Story 1 - 宪法原则：项目 `.gitignore` 是版本控制排除的权威载体 (Priority: P1)

**Goal**: live `.specify/constitution.md` 与 `templates/constitution-template.md` 两侧携带 `.gitignore` 尊重原则（权威载体 + 硬禁止 + 两个校验点 + `confirmation-gates` 与 owner 页指针），live 版本与 Sync Impact Report 同趟更新。

**Independent Test**: 读取 live 与模板，两侧原则标题逐字一致且含必需要素与 owner 页指针；结构守卫的宪法结构断言转绿。

- [X] T006 [US1] [blockedBy: T005] Author the `.gitignore`-respect principle in both constitution tables: append `### XXV. Gitignore Discipline (忽略纪律)` at the table tail of `templates/constitution-template.md` and `### XXVI. Gitignore Discipline (忽略纪律)` at the table tail of `.specify/constitution.md`; prepend a Sync Impact Report to live (`Version change: 1.22.0 → 1.23.0`, `Added principles: Gitignore Discipline`, templates requiring updates) and set `**Version**: 1.23.0` and `**Last Amended**: 2026-12-14`; principle block = colon-terminated claim sentence + 3–6 MUST/MUST NOT bullets (project `.gitignore` and its patterns are the authoritative carrier across all git-applicable ignore layers with git's own matching semantics and no custom matcher; hard prohibition on creating/leaving/staging/committing files not covered by `.gitignore` and not intended deliverables outside the closed exception set; two checkpoints — pre-write ignore check and pre-staging/pre-commit gate — with path+reason violation display and `confirmation-gates` pointer; cleanup with reversible automatic-action pointer; owner page path pointer `.specify/shared/guidelines/gitignore-discipline.md` with no-restatement and zero-new-mechanism sentences) + `Rationale:` 1–4 sentences; every line <100 chars; no five-exception enumeration and no owner-page rule tables; zero `BLOCKING_RE` hits in the template block — 承载 FR-002、FR-003、FR-004、SC-001，[green: contracts/governance-landing.contract.md#C-02] [green: contracts/governance-landing.contract.md#C-03]；验证：both-side titles verbatim and block structure checked
- [X] T007 [US1] [blockedBy: T006] Verify US1: run the guard module's constitution structure test subset via the unique entrance (read-only node-id selection on `tests/contract/test_gitignore_discipline.py`) and record output in `.specify/specs/125-gitignore-discipline/test-evidence/us1-guard-run.txt`; confirm live and template both carry the principle with the owner-page pointer and that SC-001 principle-structure assertions are green — 承载 FR-002、FR-003、FR-004、SC-001

**Checkpoint**: US1 独立可验——宪法原则两侧在位、结构合规、指针可解析。

---

## Phase 4: User Story 2 - instructions 完整流程：创建前 → 落盘前 → 暂存/提交前 → 清理与例外 (Priority: P1)

**Goal**: `templates/instructions-template.md` 与 live `.specify/instructions.md` 新增顶层 `## Gitignore Discipline (忽略纪律)` 四阶段摘要 + 指针章节；`artifact-commit-step.md` 暂存步前一行指针接入暂存前门控。

**Independent Test**: live 与模板均含新节、四阶段与指针可定位、owner 规则表不被复述；`generate-instructions.sh` 刷新后既有节保留；`artifact-commit-step.md` 既有步骤字节不变。

- [X] T008 [US2] [blockedBy: T005] Author the complete-flow section in `templates/instructions-template.md`: insert top-level `## Gitignore Discipline (忽略纪律)` after `## Temporary Directory Discipline` and before `## Script Interface Contract`; summary + pointers covering four stages — (1) create/generate-time classification, (2) pre-write ignore check via [[STR-001]] / `scripts/python/gitignore-gate.py check-ignore`, (3) pre-staging/pre-commit gate via `classify` wired through `artifact-commit-step.md`, (4) cleanup and exceptions wired through `confirmation-gates.md` / `temp-directory-discipline.md` — with pointers to `.specify/shared/guidelines/gitignore-discipline.md`, `shared/workflow/artifact-commit-step.md`, `shared/guidelines/confirmation-gates.md`, `shared/guidelines/temp-directory-discipline.md`, `shared/guidelines/directory-governance.md`, the gate script and phase commands; MUST NOT restate owner rule tables/thresholds/enumerations, owner-page `##` headings must not appear, zero `BLOCKING_RE` hits, within `INSTRUCTIONS_BUDGET_BYTES=43008`; existing sections byte-preserved (only necessary single-line pointer additions allowed) — 承载 FR-005、FR-006、FR-007、FR-008、FR-009，[green: contracts/governance-landing.contract.md#C-04]
- [X] T009 [US2] [blockedBy: T008] Refresh live `.specify/instructions.md` via the existing per-section additive reconcile `python3 scripts/bash/generate-instructions.sh` so `## Gitignore Discipline (忽略纪律)` lands in live; confirm existing sections (including `## Recurring Operational Lessons`) are preserved and the diff contains only the additive section and declared rewrites; capture output in `.specify/specs/125-gitignore-discipline/test-evidence/us2-refresh.txt` — 承载 FR-005、FR-019
- [X] T010 [P] [US2] [blockedBy: T005] Wire `shared/workflow/artifact-commit-step.md`: insert exactly one pointer line before numbered step 1 in `## The step`, pointing to `shared/guidelines/gitignore-discipline.md` and the pre-staging `scripts/python/gitignore-gate.py classify` invocation; existing step text and heading sequence MUST stay byte-identical (pure addition, no gate-rule restatement) — 承载 FR-008、FR-011，[green: contracts/guard-and-wiring.contract.md#C-22]

**Checkpoint**: US2 独立可验——流程章节两侧在位、live 刷新无损、提交步骤接线为一行指针。

---

## Phase 5: User Story 3 - 可机械判定的守卫：未忽略、非意图文件不得被暂存或提交 (Priority: P1)

**Goal**: 只读确定性门控脚本 `scripts/python/gitignore-gate.py` 实现 `check-ignore` 与 `classify` 两动作、封闭判决值与退出码 0/1/2、授权记录校验与 findings；红/绿守卫用例转绿。

**Independent Test**: 红/绿反例 (a)–(e) 与判定序通过；两次同输入运行 stdout 一致；脚本零写盘、无网络。

- [X] T011 [US3] [blockedBy: T005] Implement the gate script carrier and `check-ignore` action in `scripts/python/gitignore-gate.py`: read-only deterministic single process, zero disk writes, no network, stdlib only on CPython ≥3.8, read-only git subcommands only; `-h` / `--help` equal with `usage` / `options` / `side-effects` / `exit-codes` four labels and `--version` single line `<script-name> <framework-version>` read boundedly from `pyproject.toml`; unknown option/action exit 2 and answer flags before acting; closed actions `check-ignore` / `classify` and closed options `--repo PATH` (default current dir), `--stdin`, `--intended PATH`, `--intended-file FILE`, `--authorization-file FILE` plus `-h/--help/--version`; `check-ignore` accepts non-empty repo-root-relative POSIX paths as positional args or NUL-separated via `--stdin` (mutually exclusive; empty / absolute / `..` / both → exit 2), runs one `git -C <repo> check-ignore --no-index --stdin -z` (`--no-index` makes tracked/staged paths report `.gitignore` hits too, matching C-09/C-11), parses NUL output membership and emits single-line JSON `{"results":[{"path":"…","verdict":"ignored|not-ignored|non-git"},…]}` in input order with `ensure_ascii=False`, compact separators, fixed key order; exit 0 all ignored / 1 any not-ignored / 2 non-git (all verdicts `non-git`, stderr `gitignore-gate: non-git context:`) or input/env error; never fabricate an ignored/pass reading — 承载 FR-007、FR-013、FR-014、FR-017、FR-021，[green: contracts/gate-interface.contract.md#C-08] [green: contracts/gate-interface.contract.md#C-09]
- [X] T012 [US3] [blockedBy: T011] Implement the `classify` action, findings and authorization-record validation in `scripts/python/gitignore-gate.py`: non-empty candidate paths via positional args or NUL `--stdin` (mutually exclusive); intended set as union of repeatable `--intended PATH` and `--intended-file FILE` (UTF-8 JSON string array; unreadable/wrong shape → exit 2); optional `--authorization-file FILE` JSON Lines (blank lines ignored; unreadable/unparseable JSON → exit 2); validate candidate/intended paths as repo-root-relative POSIX (no leading `/`, no `..`, non-empty, no trailing `/`; violation → exit 2); verdict order: ignored via [[STR-001]] using the same query semantics as C-09 (`git check-ignore --no-index --stdin -z`; staged/tracked candidates covered by `.gitignore` also match, so ignored-authorized/ignored applies to them too; tracked normal changes not matching ignore patterns fall through) → with valid authorization record `ignored-authorized` else `ignored`, otherwise intended set → `intended` else `unignored-undeclared`; findings = candidates-outer untracked unignored files via `git ls-files --others --exclude-standard -z` (kind `untracked-unignored-outside-candidates`) and tracked files matching ignore patterns via `git ls-files -z` + `git check-ignore --no-index --stdin -z` (kind `tracked-ignored`; report only, never `git rm --cached` or delete), sorted by `(path, kind)`, findings never change exit code; output single-line JSON with fixed key order `results` then `findings`, exit 0 all candidates allowed / 1 any denied / 2 input or env error or non-git (stderr declares `non-git`, no allow verdict on stdout); authorization record closed four keys `path` / `reason` / `authority` / `recorded_at`, `authority` only `user: <non-empty quote/pointer>` or `record:<repo-relative .md path>#<named ruling>` (path exists and ruling literal present), `recorded_at` ISO-8601 UTC regex, missing/extra keys or self-authorization (`agent` / `self` / `model`) invalid → no authorization, duplicate `path` records all invalid; deterministic byte-identical stdout, zero writes — 承载 FR-008、FR-013、FR-014、FR-015、FR-016，[green: contracts/gate-interface.contract.md#C-10] [green: contracts/gate-interface.contract.md#C-11] [green: contracts/gate-interface.contract.md#C-12]
- [X] T013 [US3] [blockedBy: T012] Verify US3 behavior green: run the gate behavior test subset of `tests/contract/test_gitignore_discipline.py` via the unique entrance `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py` (read-only node-id selection), confirm red/green cases (a)–(d), pre-write check (e), determinism and no-write assertions pass; record output in `.specify/specs/125-gitignore-discipline/test-evidence/us3-guard-run.txt` — 承载 FR-013、FR-014、SC-002

**Checkpoint**: US3 独立可验——门控脚本按契约运行，红/绿反例逐项成立。

---

## Phase 6: User Story 4 - 单一 owner 页与既有 owner 的 OSOT 边界 (Priority: P2)

**Goal**: 完整规则正文落唯一 owner 页 `shared/guidelines/gitignore-discipline.md`；宪法/instructions 只含摘要 + 指针；既有 owner 页保留各自 scope 且仅 `artifact-commit-step.md` 有一行指针加法。

**Independent Test**: 规则正文定义点计数 = 1；owner 页 `##` 标题不出现在投影面与既有 owner 页；既有 owner 正文零改写。

- [X] T014 [US4] [blockedBy: T012] Author the single rule-body owner page `shared/guidelines/gitignore-discipline.md`: open with a bilingual ownership declaration naming the owned facts, then stable-order `##` sections (authority carrier and hard constraint; stage 1 create-time classification; stage 2 pre-write ignore check; stage 3 pre-staging/pre-commit gate; stage 4 cleanup; closed exceptions and authorization record; violation handling and degradation; boundary with adjacent owners; gate interface summary); closed five exceptions with per-item conditions (atomic-write temp; library/OS temp; dated records; [[STR-002]] authorization with four fields `path` / `reason` / `authority` / `recorded_at` and only `user:` / `record:` authority forms; out-of-repo path; set closed, additions require owner-page revision, no implicit exceptions); violation path+reason and staging block, cleanup at work-item end with stated retention reason+location, reversible cleanup auto per `shared/guidelines/confirmation-gates.md`, destructive/governance-kept actions keep their gates, tracked files matching ignore patterns reported never silently `git rm --cached`/deleted, non-git explicit degradation never false green, candidates-outer untracked unignored files are findings only; boundary table naming existing owners (`shared/guidelines/temp-directory-discipline.md`, `shared/guidelines/directory-governance.md`, `shared/workflow/artifact-commit-step.md`, `shared/guidelines/confirmation-gates.md`, `scripts/python/scan-temp-usage.py`) with pointer-only cross-references, no new mechanisms, writing compliance (bilingual core concepts, closed-set claims, zero `BLOCKING_RE` hits); stage 1/2 rules with `git check-ignore` single oracle and ignore-rule landing route (framework-owned `.specify/` runtime rules same-trip into `templates/gitignore-specify-template` and installed copy; project paths into project `.gitignore`); gate interface semantics summary; owner `##` heading set must not appear in constitution/instructions/existing owner pages — 承载 FR-004、FR-006、FR-007、FR-009、FR-010、FR-011、FR-012、FR-015、FR-016、FR-017、FR-018、FR-021、FR-022、SC-001、SC-005，[green: contracts/governance-landing.contract.md#C-05] [green: contracts/owner-page-rules.contract.md#C-14] [green: contracts/owner-page-rules.contract.md#C-15] [green: contracts/owner-page-rules.contract.md#C-16] [green: contracts/owner-page-rules.contract.md#C-17] [green: contracts/owner-page-rules.contract.md#C-18] [green: contracts/owner-page-rules.contract.md#C-19]
- [X] T015 [US4] [blockedBy: T014] Verify OSOT boundary: confirm the rule-body definition point count = 1 and that the owner page `##` heading set does not appear in `templates/constitution-template.md`, `.specify/constitution.md`, `templates/instructions-template.md`, `.specify/instructions.md`, or the existing owner pages `shared/guidelines/temp-directory-discipline.md`, `shared/guidelines/directory-governance.md`, `shared/guidelines/confirmation-gates.md`, `shared/workflow/artifact-commit-step.md` (only the one-line pointer addition there); write readings to `.specify/specs/125-gitignore-discipline/test-evidence/us4-osot-check.txt` and run the guard's owner/OSOT structure test subset via the unique entrance (read-only) — 承载 FR-010、FR-011、FR-012、SC-005

**Checkpoint**: US4 独立可验——规则正文单一定义点成立，既有 owner 边界无冲突。

---

## Phase 7: User Story 5 - 例外封闭集与边界：合法临时形态不被误伤 (Priority: P2)

**Goal**: 例外五项封闭、条件可判定且授权记录四字段可校验；已跟踪文件只报告不静默移除；非 git 上下文显式降级不假绿。

**Independent Test**: 例外与边界 fixtures 条件成立放行 / 不成立拒绝；已跟踪命中只报告；非 git 降级无假绿；owner 页例外措辞与 fixture 读数一致。

- [X] T016 [US5] [blockedBy: T012] Verify the exception and boundary fixtures green: 经唯一入口运行 `tests/contract/test_gitignore_discipline.py`（只读）的 exception/boundary test subset（node-id 选择），confirming FR-015 five exceptions allow/deny conditions (atomic-write temp cleaned not candidate, residue rejected; library/OS temp and out-of-repo not candidates, absolute and `..` paths exit 2; dated record allowed as intended deliverable and rejected if ignored without authorization; valid authorization allowed / missing field or self-authorization rejected), FR-016 tracked-ignored finding reported without silent removal, FR-017 non-git explicit degradation with no false green; record output in `.specify/specs/125-gitignore-discipline/test-evidence/us5-guard-run.txt` — 承载 FR-015、FR-016、FR-017、SC-003、SC-006，[green: contracts/gate-interface.contract.md#C-13]
- [X] T017 [US5] [blockedBy: T014,T016] Manual verification: review the owner page exception set and authorization-record definitions against the fixture readings (exactly five closed exceptions, no implicit exception, authorization four fields and authority forms, self-authorization rejected, tracked files not silently removed, non-git degradation stated) and record the checklist in `.specify/specs/125-gitignore-discipline/verification.md` § Review dimensions; MUST NOT claim mechanical coverage beyond fixtures — 承载 FR-015、FR-016、FR-017、SC-006、SC-010

**Checkpoint**: US5 独立可验——例外封闭集与边界行为逐项可判定，人工核对记录在场。

---

## Phase 8: User Story 6 - 分发、双落地与自托管闭环 (Priority: P2)

**Goal**: 宪法/instructions 双落地与受影响钉值同趟更新；框架源经既有生成器投影到 `.specify/` 镜像并抵达 fresh `specify init` 项目；既有 gitignore 机制保持。

**Independent Test**: 4 个受影响测试文件重钉后既有断言不削弱；`sync-mirrors.py --check` 无新增漂移且触碰镜像 byte-identical；fresh init fixture 收到原则/流程/owner 页/`.specify/.gitignore`。

- [X] T018 [US6] [blockedBy: T006,T008] Re-pin the double-landing guards and the MUST-include list in the same trip: in `tests/contract/test_constitution_double_landing.py` set `TEMPLATE_COUNT = 25`, `LIVE_COUNT = 26`, `COMMAND_COUNT = 18`, and append `"Gitignore Discipline (忽略纪律)"` as the last (12th) entry of `DOUBLE_LANDING_WATCHLIST`; in `skills/internal/manage-constitution/SKILL.md` append the 18th MUST-include entry in uniform form `  - **Gitignore Discipline (忽略纪律)** — …` naming the installed owner pointer `.specify/shared/guidelines/gitignore-discipline.md`, the no-restatement sentence and the zero-new-mechanism sentence; existing assertions MUST NOT be weakened — 承载 FR-002、FR-020、SC-004，[green: contracts/governance-landing.contract.md#C-06]
- [X] T019 [P] [US6] [blockedBy: T006,T009] Re-pin `tests/contract/test_fast_fail_discipline.py`: live version literal `"1.22.0"` → `"1.23.0"` (L1117), watchlist length `len(entries) == 11` → `12` (L1307), principle row counts `len(rows) == 25` → `26` and `len(before) == 24` → `25` (L1357 / L1367), instructions top-level section counts `TPL_EXPECTED = 42` → `43` and `LIVE_EXPECTED = 43` → `44` (L785–786); existing assertions not weakened — 承载 FR-020、SC-004
- [X] T020 [US6] [blockedBy: T019] Re-pin `tests/contract/test_pinning_distribution.py`: section-count literals assert `"43"` / `"44"` (L194–195) and the mutation leg becomes `source.replace("TPL_EXPECTED = 43", "TPL_EXPECTED = 42").replace("LIVE_EXPECTED = 44", "LIVE_EXPECTED = 43")` (L534–535); keep mutation-test semantics intact — 承载 FR-020、SC-004
- [X] T021 [US6] [blockedBy: T018] Re-pin `tests/contract/test_script_interface_contract.py::test_c26_generator_skill_carries_the_mandate_entry`: MUST-include list count assertion `len(names) == 14` → `18` (stale baseline reconciled to the new fact 17→18 without weakening) — 承载 FR-020、SC-004
- [X] T022 [US6] [blockedBy: T006,T008,T010,T012,T014,T018] Generate all touched mirrors with `python3 scripts/python/sync-mirrors.py --write` (templates constitution/instructions, shared owner page and artifact-commit-step, scripts gate, skills manage-constitution) and verify `python3 scripts/python/sync-mirrors.py --check` shows no NEW drift against the T001 pre-edit baseline (current − baseline = ∅) plus `cmp` byte-identical for each touched pair; record readings in `.specify/specs/125-gitignore-discipline/test-evidence/mirror-parity.txt` — 承载 FR-019、FR-023、SC-004
- [X] T023 [US6] [blockedBy: T009,T022] Verify distribution: run a fresh `specify init` fixture in a sanctioned temp root and confirm the project receives the templated principle, flow section, owner page and `.specify/.gitignore`; confirm `cmp templates/gitignore-specify-template .specify/.gitignore` byte-identical and live `.specify/instructions.md` carries `## Gitignore Discipline (忽略纪律)`; record readings in `.specify/specs/125-gitignore-discipline/test-evidence/distribution-check.txt` — 承载 FR-012、FR-019、SC-004，[green: contracts/governance-landing.contract.md#C-07]

**Checkpoint**: US6 独立可验——双落地钉值同趟更新、镜像零新增漂移、下游分发收到规则。

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: 终态镜像复采、范围闭包审计、自托管守卫零新增失败、registry 同步与 SC 证据收口。本相位不携带故事标签（校验规则）。

- [X] T024 [blockedBy: T022] Final mirror refresh-verify: re-run `python3 scripts/python/sync-mirrors.py --check` (zero drift), re-run `python3 scripts/bash/generate-instructions.sh` for idempotence (second run changes nothing), `cmp` each touched mirror pair byte-identical; write readings into `.specify/specs/125-gitignore-discipline/test-evidence/mirror-parity-final.txt` — 承载 FR-019
- [X] T025 [P] [blockedBy: T023] Quickstart run: execute the applicable scenarios of `.specify/specs/125-gitignore-discipline/quickstart.md` — S-2 guard run via the unique entrance, S-3 mirror baseline check, S-4 distribution confirmation — and write real command outputs plus teardown (none) into `.specify/specs/125-gitignore-discipline/notes/quickstart-run.md` — 承载 FR-013、FR-019、FR-023
- [X] T026 [blockedBy: T023,T024] Scope closure audit (closed-set-claims five elements): compute the change set from base `aaccec31d` (`git diff --name-only aaccec31d..HEAD` union untracked per `git status --porcelain`) and classify every path as Expected Artifact Set member / evidence sink class (`.specify/specs/125-gitignore-discipline/test-evidence/`, `notes/`, `coverage-baseline.txt`) / violation; assert violation count = 0, no new daemon/service/linter/registry or second classification data file, no change to `shared/guidelines/confirmation-gates.md` criteria or `scripts/python/scan-temp-usage.py` rules, no existing spec rewritten and no existing dirty file converged; write `.specify/specs/125-gitignore-discipline/test-evidence/scope-closure.txt` and `verification.md` § Scope readings — 承载 FR-018、FR-021、FR-022、SC-009、SC-010，[green: contracts/guard-and-wiring.contract.md#C-23]
- [X] T027 [blockedBy: T018,T019,T020,T021,T026] Self-hosting closure and existing guards zero new failures: run the new guard module, the five existing related guard modules (`tests/contract/test_temp_directory_discipline.py`, `tests/contract/test_directory_governance.py`, `tests/contract/test_root_gitignore_anchoring.py`, `tests/contract/test_specify_gitignore_template.py`, `tests/integration/test_specify_gitignore_install.py`) and the four re-pinned modules via the unique entrance `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh`; compare failure-name sets with the frozen baseline via `comm -13` (must be empty); confirm live `.specify/constitution.md` and `.specify/instructions.md` carry the new principle/section and agree with sources/mirrors; run `scripts/python/scan-temp-usage.py` and `scripts/python/scan-confirmation-gates.py` against baseline (zero new violations); write readings into `.specify/specs/125-gitignore-discipline/test-evidence/self-hosting-closure.txt` — 承载 FR-020、FR-023、SC-007，[green: contracts/guard-and-wiring.contract.md#C-24]
- [X] T028 [blockedBy: T027] Sync the two lifecycle carriers: update `.specify/features/125-gitignore-discipline.md` (Status Tracking add implement row, Key Changes, Last Updated) and the 125 row of `.specify/features.md` (implementation readings + Last Updated; status per implement closure reading) — 承载 FR-023
- [X] T029 [blockedBy: T026,T027,T028] Close `.specify/specs/125-gitignore-discipline/verification.md`: write one `SC-NNN_<field>=<value>` block per SC-001…SC-010 (keys `SC-NNN_status=` / `SC-NNN_value=` / `SC-NNN_note=`, status vocabulary owned by `.specify/templates/verification-log-template.md`; final-path criteria must read `SC-001_status=pass`, `SC-002_status=pass`, `SC-003_status=pass`; supporting path per measured readings) with named evidence pointers, quote the SC-008 evidence pointer and the SC-009 change-set list; additionally execute the feature smoke command (one end-to-end shell command over the feature's main flow, not the whole suite, e.g. `bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py`), capture its raw output and exit status into `.specify/specs/125-gitignore-discipline/test-evidence/smoke-2026-12-14.txt`, and write exactly one three-key smoke record into `verification.md` — `smoke_command=<the command verbatim, no leading VAR=value assignment>`, `smoke_exit_code=0`, `smoke_evidence_path=.specify/specs/125-gitignore-discipline/test-evidence/smoke-2026-12-14.txt` (existing non-empty file) — so GATE-4's status and smoke checks are satisfiable from declared task outputs (condition-set owner: `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary) — 承载 FR-001…FR-023
- [X] T030 [blockedBy: T029] Completion Gate final re-validation: run GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/125-gitignore-discipline/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始（三条行读写互不相交）
- **Foundational (Phase 2)**: T004 → T005；T005 红跑阻塞所有故事内容编辑（T006 起 MUST NOT 先于 T005）
- **US1 (Phase 3)**: 依赖 Phase 2（T005）；写宪法模板与 live 宪法
- **US2 (Phase 4)**: 依赖 Phase 2（T005）；写 instructions 模板 / live / artifact-commit-step
- **US3 (Phase 5)**: 依赖 Phase 2（T005）；门控脚本 `scripts/python/gitignore-gate.py` 顺序实现（T011 → T012 → T013）
- **US4 (Phase 6)**: 依赖 US3 接口（T012）；写 owner 页并验证 OSOT 边界
- **US5 (Phase 7)**: 依赖 US3（T012）的例外/边界行为，且人工核对依赖 T014 的 owner 页措辞
- **US6 (Phase 8)**: 依赖 US1/US2/US3/US4 的源编辑到位后同趟重钉与镜像生成（T018–T023）
- **Polish (Phase 9)**: 依赖 US6 的镜像终态（T022/T023）与重钉完成；范围审计与自托管收口在 T024/T026/T027 之后

### User Story Dependencies

- US1（P1）与 US2（P1）各自独立成文，但同以 T005 红跑为前置
- US3（P1）独立实现门控脚本；US4 与 US5 消费其接口语义（规则正文与例外 fixtures）
- US6（P2）把 US1/US2/US3/US4 的框架源编辑同趟投影并重钉既有守卫
- 各故事均可在其前置故事完成后按 Checkpoint 验证

### Parallel Opportunities

- Phase 1：T001 与 T003 写不同证据文件、读不同输入，可并行
- Phase 4：T010 与 T009 写不同文件（`shared/workflow/artifact-commit-step.md` vs `.specify/instructions.md`），T010 可并行
- Phase 8：T019 仅编辑 `tests/contract/test_fast_fail_discipline.py`，可与其他故事行并行（T020 以 T019 完成后为准）
- Phase 9：T025 写 `notes/quickstart-run.md`，不与其他行共享写目标，可并行
- 其余行共享同一源文件、同一证据汇或同一生成器输入 → 串行（write-conflict 缺省）

### Within Each Story

守卫模块已存在（Foundational）→ author-section → mirror-parity（仅 US6 触达生成器）→ 经唯一入口运行该故事的测试函数 → 认领绿点 → 下一故事；重钉行在对应源编辑之后同趟更新。

---

## Parallel Example: Setup & US2

```bash
# Phase 1: baseline capture and verbatim re-check write disjoint evidence files
T001: pre-change measurements -> notes/pre-change-measurements.md
T003: verbatim re-check -> test-evidence/verbatim-check-implement.txt

# Phase 4: live refresh and artifact-commit-step wiring are independent files
T009: generate-instructions.sh -> .specify/instructions.md
T010: one-line pointer -> shared/workflow/artifact-commit-step.md
```

---

## Implementation Strategy

### MVP First

**MVP scope**: US1 + US2 + US3（三个 P1 故事的并集——宪法原则、instructions 完整流程与机械守卫；规则正文 owner 页（US4）与例外/边界（US5）、分发闭环（US6）为 P2 增量，其中 P1 的结构断言指针指向 owner 页路径）。

1. 完成 Phase 1 Setup
2. 完成 Phase 2 Foundational（守卫模块 + 红跑，阻塞任何内容编辑）
3. 完成 US1 + US2 + US3 → 按各自 Checkpoint 独立验证（MVP）
4. 完成 US4 / US5 / US6（规则正文 owner 页、例外边界、双落地与分发）
5. 完成 Polish（镜像终态 / 范围与自托管闭合 / quickstart / registry / SC 证据）

### Incremental Delivery

- US1：宪法原则双落地 → 结构断言可验证
- US2：instructions 四阶段流程 + 提交步骤指针接线 → 流程可推演
- US3：门控脚本 `check-ignore` / `classify` → 红/绿反例可复跑
- US4 / US5：单一 owner 页规则正文及例外封闭集 → 定义点 = 1、边界可判定
- US6：双落地钉值重钉 + 镜像生成 + 分发验证
- Polish：范围闭包、自托管收口、SC 证据与 Completion Gate 终态复验

### Parallel Team Strategy

单单元任务集（single-unit）：按相位顺序串行执行；标记 `[P]` 的行仅在写目标互不相交时可并行执行。

---

## Notes

- `[P]` 任务 = 不同写目标、无未完成依赖；`[P]` 行写各自证据文件或独立文件
- `[green:]` 24 个条款各恰认领一次（24 条款 / 24 认领），同契约内按条款序递增；`tests/contract/test_gitignore_discipline.py` 仅 T004 一个写者
- 红先义务与红跑门：T005 捕获红跑原始记录，`verification.md` 五键块按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary；GATE-5 复验
- 既有失败基线以名字级 `comm -13` 相对比较判定，不以「全绿」作绝对判据
- 提交粒度：按相位/逻辑组提交；不 push（派发约束）；仓库既有脏文件不提交不还原
- 安全边界：本特性只读门控脚本零写盘、无网络；例外封闭集增补 MUST 修订 owner 页
