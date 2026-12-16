# Tasks: Docs Evidence Gate（文档证据门禁）

**Requirement ID**: 129
**Requirement Key**: 129-docs-evidence-gate
**Related Feature**: 129 Docs Evidence Gate（文档证据门禁）
**Input**: Design documents from `.specify/specs/129-docs-evidence-gate/`
**Prerequisites**: plan.md (required), requirements.md (required), research.md, data-model.md, contracts/ (4 files, 28 clauses C-01…C-28), quickstart.md, feature-ref.md, checklists/requirements.md
**Basis**: plan commit `d1c545bd7`（Expected Artifact Set standard 22 成员；Mirror Obligations 4 source rows + 1 no-mirror row；Fact Impact Sweep affected 0）

**Tests Mode**: ON — 宪法 Principle IV「Test-First & Contract-Driven Implementation」（`.specify/constitution.md`）要求先写或先更新测试再实现新行为；本特性交付可执行行为（两个确定性引擎的修正与基线机制）与结构规则，不属 Principle VII 的 template-only 豁免；测试形态为守卫模块 `tests/contract/test_docs_evidence_gate.py`（C-25 八类用例，经唯一入口 `scripts/bash/run-tests.sh` 运行，先红后绿）；红先义务按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary 记录（T005），红跑完成门见 GATE-5。

**Stage execution record (concurrency)**: `requested=24`；`effective=not_evaluated`；`effective_reason=single-unit`（本阶段为 tasks 单一成文 pass，无子代理派发，故无 dispatch/settle 区间读数）。

**Organization**: 任务按用户故事分组；每个故事按 doc-feature 形态推进：author-section（引擎或 owner 文档内容）→ mirror-parity（US6 的既有生成器扇出并核对；其他故事不触达镜像）→ guard-verify（经唯一入口运行守卫对应类）→ refresh-verify（Polish 终态复采）。结构守卫模块与其红跑在 Foundational 落地并阻塞全部内容编辑；守卫模块只在 T004 创作一次，其他行只读调用。

## Definition of Done (DoD)

- DoD-1: `scripts/python/doc-consistency-check.py` 的 `evidence` 面三处修正落地（行内代码散文视图、untracked HEAD 基线、pointer-only 基线不重置），既有五条规则名、等级封闭三值与 JSON 契约不变
- DoD-2: `skills/external/create-docs/scripts/docs-utils.py` 的 `--baseline` 分类读数与 `--action update-baseline` 生命周期落地，缺省 validate 行为与既有动作不变，基线形态在 `skills/external/create-docs/references/engine-invocations.md` § Validate 成文
- DoD-3: `shared/workflow/expression-gates.md` 承载四条规则句唯一 owner 并完成 `G-plan-structure` / `G-implement-structure` 基线调用接线；结构面 dated 快照与机制句一致
- DoD-4: 守卫模块 `tests/contract/test_docs_evidence_gate.py` 覆盖 C-25 八类用例，经唯一入口先红后绿；既有断言零削弱且相对冻结基线零新增失败
- DoD-5: 四个框架源经 `sync-mirrors.py --write` 投影到 `.specify/` 镜像；源↔镜像 byte-identical，双形态执行同一 fixture 结果一致
- DoD-6: 范围闭合（变更集 ⊆ Expected Artifact Set ∪ 规格子树证据类；零新机制/服务/第二分类数据文件），registry 两载体同步，`verification.md` 逐 SC 证据收口

**DoD Status**: pending

## Completion Gate

- GATE-1: Related guard suite has zero NEW failures vs recorded baseline — check: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py tests/contract/test_doc_consistency_checker.py tests/contract/test_docs_utils_cli.py tests/unit/test_doc_consistency_rules.py tests/contract/test_expression_gates_doc.py tests/contract/test_expression_gate_wiring.py tests/integration/test_expression_line_pilot.py tests/unit/test_docs_utils_obligation.py tests/integration/test_docs_command_scenarios.py tests/unit/test_sanitize_checks_refs.py tests/contract/test_expression_compatibility.py tests/contract/test_isomorphism_map.py tests/contract/test_expression_faces.py tests/contract/test_harness_triple_structure.py --names-out <current>` and `comm -13` against the implement-entry frozen baseline is empty (baseline path / capture flag / comparison form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs)
- GATE-2: Every mirror obligation from plan.md is verified byte-identical — check: `python3 scripts/python/sync-mirrors.py --check` shows no NEW drift against the T001 pre-edit baseline and `cmp` exits 0 for each of the four touched source/mirror pairs (`scripts/python/doc-consistency-check.py`, `skills/external/create-docs/scripts/docs-utils.py`, `shared/workflow/expression-gates.md`, `skills/external/create-docs/references/engine-invocations.md`)
- GATE-3: No `[ ]` or `[>]` task rows remain — check: `grep -cE '^- \[[ >]\]' .specify/specs/129-docs-evidence-gate/tasks.md` returns 0
- GATE-4: Every `final`-path success criterion is `pass` **and** the feature's smoke record is present — check: in `.specify/specs/129-docs-evidence-gate/verification.md`, every criterion whose `**Path**` marker reads `final` (SC-001 / SC-002 / SC-003 / SC-004 / SC-005) has `SC-NNN_status=pass`, and `smoke_command=`, `smoke_exit_code=0` and `smoke_evidence_path=` (a path that exists and is non-empty) are all present; condition-set owner: `shared/workflow/acceptance-hardening.md` § Gates
- GATE-5: Red-run record complete and valid — check: conditional row, emitted because this feature claims red-first; over `.specify/specs/129-docs-evidence-gate/verification.md`: (A) block scan `awk 'function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } /^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) bad=1; exit bad }' .specify/specs/129-docs-evidence-gate/verification.md` exits 0 (each `## Red-run record — ` block carries each of the five keys exactly once, no key outside a labeled block, at least one block); (B) `grep -cE '^red_run_exit_code=' .specify/specs/129-docs-evidence-gate/verification.md` equals `grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/129-docs-evidence-gate/verification.md`; (C) `grep -cE '^red_run_failing_count=' .specify/specs/129-docs-evidence-gate/verification.md` equals `grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/129-docs-evidence-gate/verification.md`; (D) every `grep -oE '^red_run_evidence_path=.*' .specify/specs/129-docs-evidence-gate/verification.md` value resolves to an existing, non-empty file (`test -s`); (E) `grep -cE '^red_run_command=' .specify/specs/129-docs-evidence-gate/verification.md` equals `grep -cE '^red_run_command=.+' .specify/specs/129-docs-evidence-gate/verification.md`; then RUN→READ: confirm the names/count agreement and that every red-first claim cites a label that exists and covers the same test set; condition-set owner: `shared/workflow/acceptance-hardening.md` § Verification Vocabulary

## Plan-Derived Coverage

*Sources = plan `## Fact Impact Sweep` 的 affected 条目（本特性为 0）+ `### Expected Artifact Set` 的 22 成员；本表不构成第三套成员枚举。*

| # | Source | Entry | Action | Owning task(s) | Note |
|---|--------|-------|--------|----------------|------|
| 1 | expected-artifact | `.specify/specs/129-docs-evidence-gate/plan.md` | verify | T001, T032 | plan-stage artifact landed (`d1c545bd7`); baseline and allowed-delta derive from it |
| 2 | expected-artifact | `.specify/specs/129-docs-evidence-gate/research.md` | verify | T001 | Q1–Q9 / M-01…M-08 design input; re-measured at generation time |
| 3 | expected-artifact | `.specify/specs/129-docs-evidence-gate/data-model.md` | verify | T001, T004 | E-1…E-11 / I-01…I-10 / V-01…V-14 drive fixture and engine assertions |
| 4 | expected-artifact | `.specify/specs/129-docs-evidence-gate/quickstart.md` | verify | T024, T033 | S-1…S-4 re-run writes `notes/quickstart-run.md` |
| 5 | expected-artifact | `.specify/specs/129-docs-evidence-gate/contracts/evidence-face.contract.md` | verify | T006, T007, T009, T012, T029, T030 | C-01…C-08 green-point partition |
| 6 | expected-artifact | `.specify/specs/129-docs-evidence-gate/contracts/validate-baseline.contract.md` | verify | T015, T016, T017, T018, T019, T020 | C-09…C-16 green-point partition |
| 7 | expected-artifact | `.specify/specs/129-docs-evidence-gate/contracts/expression-gates-wiring.contract.md` | verify | T011, T013, T021, T022, T023, T030 | C-17…C-22 green-point partition |
| 8 | expected-artifact | `.specify/specs/129-docs-evidence-gate/contracts/dual-identity-and-guards.contract.md` | verify | T004, T025, T026, T027, T028, T029, T032 | C-23…C-28 green-point partition |
| 9 | expected-artifact | `.specify/specs/129-docs-evidence-gate/feature-ref.md` | verify | T001, T032 | delivery roots / mirror mapping / FR→clause / SC→evidence mapping |
| 10 | expected-artifact | `.specify/specs/129-docs-evidence-gate/verification.md` | produce | T005, T024, T028, T033, T034 | red-run records, scope readings, SC status lines, smoke record, gate readings |
| 11 | expected-artifact | `.specify/specs/129-docs-evidence-gate/tasks.md` | produce | T001, T034 | this task list; open-row closure check in GATE-3 |
| 12 | expected-artifact | `scripts/python/doc-consistency-check.py` | update | T006, T007, T009, T012 | evidence face three fixes (framework source) |
| 13 | expected-artifact | `.specify/scripts/python/doc-consistency-check.py` | update | T025 | mirror generated by `sync-mirrors.py --write` |
| 14 | expected-artifact | `skills/external/create-docs/scripts/docs-utils.py` | update | T015, T016, T017, T018, T019 | validate baseline + update-baseline + flag vocabulary |
| 15 | expected-artifact | `.specify/skills/create-docs/scripts/docs-utils.py` | update | T025 | mirror generated by `sync-mirrors.py --write` |
| 16 | expected-artifact | `shared/workflow/expression-gates.md` | update | T008, T011, T013, T021, T022, T023 | four rule sentences owner + operator wiring + structure mechanism sentence |
| 17 | expected-artifact | `.specify/shared/workflow/expression-gates.md` | update | T025 | mirror generated by `sync-mirrors.py --write` |
| 18 | expected-artifact | `skills/external/create-docs/references/engine-invocations.md` | update | T015 | § Validate baseline schema / flags / lifecycle |
| 19 | expected-artifact | `.specify/skills/create-docs/references/engine-invocations.md` | update | T025 | mirror generated by `sync-mirrors.py --write` |
| 20 | expected-artifact | `tests/contract/test_docs_evidence_gate.py` | produce | T004, T027 | new guard module (C-25 eight classes) |
| 21 | expected-artifact | `.specify/features/129-docs-evidence-gate.md` | update | T031 | feature detail synced with implementation facts |
| 22 | expected-artifact | `.specify/features.md` | update | T031 | 129 row synced with implementation facts |

- **Fact Impact Sweep**: F-1…F-11 全部 coincidental 或零命中，affected 0 → 无 pinned-test re-pin 行。
- **Action 词表**: `produce` / `update` 按模板；`verify` 用于 plan 阶段（`d1c545bd7`）已落盘、implement 只消费或复验的成员（与 123 / 125 先例同形的窄扩展）。

## Format

`- [ ] TNNN [P?] [USn?] description with file path`，单行；`[green: contracts/<file>#<C-NN>]` 为绿点归属（语义归 `.specify/templates/tasks-template.md` § Format，本文件不复述）；显式依赖用带具体任务号的 blockedBy 标签（括号形态归模板 § Format）；所有路径以仓库根为基准。本特性无外部环境依赖（本地仓 + CPython ≥3.8 标准库 + 既有 pytest + 本地 git CLI），故无 Environment Prerequisites 节。

## Premise Verification (generation-time measurements, 2026-12-16)

```text
$ wc -l scripts/python/doc-consistency-check.py skills/external/create-docs/scripts/docs-utils.py shared/workflow/expression-gates.md skills/external/create-docs/references/engine-invocations.md
  1756 scripts/python/doc-consistency-check.py
  1008 skills/external/create-docs/scripts/docs-utils.py
   190 shared/workflow/expression-gates.md
    33 skills/external/create-docs/references/engine-invocations.md
$ for f in tests/contract/test_doc_consistency_checker.py tests/contract/test_docs_utils_cli.py tests/unit/test_doc_consistency_rules.py tests/contract/test_expression_gates_doc.py tests/contract/test_expression_gate_wiring.py tests/integration/test_expression_line_pilot.py; do printf '%-62s %s lines %s def_test\n' "$f" "$(wc -l < $f)" "$(grep -c '^def test_' $f)"; done
tests/contract/test_doc_consistency_checker.py                 704 lines 28 def_test
tests/contract/test_docs_utils_cli.py                          210 lines 11 def_test
tests/unit/test_doc_consistency_rules.py                       323 lines 14 def_test
tests/contract/test_expression_gates_doc.py                    793 lines 21 def_test
tests/contract/test_expression_gate_wiring.py                  618 lines 16 def_test
tests/integration/test_expression_line_pilot.py                601 lines 12 def_test
$ git --version
git version 2.43.5
$ python3 --version
Python 3.11.11
$ test -f tests/contract/test_docs_evidence_gate.py && echo exists || echo absent
absent
$ ls docs/.speckit
audit
plans
runs
target-structure.md
$ test -e docs/.speckit/validate-baseline.json && echo baseline-exists || echo baseline-absent
baseline-absent
$ python3 scripts/python/sync-mirrors.py --check   # rc=0; six pairs byte-identical + six projection checks ok
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (140 files, byte-identical)
ok    shared/ == .specify/shared/ (140 files, byte-identical)
$ python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root .
{
  "violations": []
}
# rc=0
$ grep -n "def last_commit_date\|def parse_annotation\|def check_evidence" scripts/python/doc-consistency-check.py
406:def last_commit_date(path):
442:def parse_annotation(raw):
464:def check_evidence(paths, root):
$ grep -n "def cmd_validate\|choices=\[\|_SIG_DECLARED = " skills/external/create-docs/scripts/docs-utils.py
221:def cmd_validate(root: Path, extra_special: set[str] | None = None) -> dict:
835:        choices=["scan", "expire", "clean", "archive-check", "stats", "validate",
962:_SIG_DECLARED = ('--action', '--allow-special', '--apply', '--items-file', '--json',
$ grep -n "G-plan-structure\|G-implement-structure\|## 证据分级与 as-of\|violations = 3" shared/workflow/expression-gates.md
49:| plan | `G-plan-structure` | 结构面复核（`docs-utils.py --action validate`，判据为零新增违规） | structure-links-build | blocking |
56:| implement | `G-implement-structure` | 结构/链接/构建（`docs-utils.py --action validate`，零新增） | structure-links-build | blocking |
75:## 证据分级与 as-of
92:- 结构面判据 MUST 写成「零新增违规」：既有基线（2026-10-24 实测 `violations = 3` —— `broken-link` 2 + `note-frontmatter` 1）不因本特性被继承为失败，也不因本特性被顺手修复。
```

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: 证据落点、编辑前冻结基线与条款覆盖基线就绪；三条 Setup 行写目标互不相交。

- [X] T001 [P] Create `.specify/specs/129-docs-evidence-gate/notes/` and record pre-change measurements in `.specify/specs/129-docs-evidence-gate/notes/pre-change-measurements.md`: re-derive the four source line counts (1756 / 1008 / 190 / 33), the six existing guard module counts (28 / 11 / 14 / 21 / 16 / 12 `def_test`), `python3 scripts/python/sync-mirrors.py --check` (rc 0), the default validate reading `{"violations": []}` rc 0 and the absence of `docs/.speckit/validate-baseline.json`; record each command + full output + date; re-verify the design inputs `.specify/specs/129-docs-evidence-gate/plan.md`, `.specify/specs/129-docs-evidence-gate/research.md`, `.specify/specs/129-docs-evidence-gate/data-model.md`, `.specify/specs/129-docs-evidence-gate/feature-ref.md` read-only; failure-name baseline path / capture flag / comparison form: see `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated) — 承载 FR-019
- [X] T002 [P] Freeze clause coverage baseline `.specify/specs/129-docs-evidence-gate/coverage-baseline.txt`: `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/129-docs-evidence-gate --freeze > .specify/specs/129-docs-evidence-gate/coverage-baseline.txt` (read-only engine; corpus excludes this spec), then run accounting `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/129-docs-evidence-gate` and write claimed / clause-uncovered / FR-lane readings into `.specify/specs/129-docs-evidence-gate/test-evidence/coverage-accounting.txt`; re-capture at implement pre-flight: see `.specify/skills/internal/implement-feature/SKILL.md` § Test runs — 验证：freeze rc 0 and accounting status ok with FR 20/20 and all 28 clauses claimed
- [X] T003 [P] Re-verify the commission Input verbatim against dispatch brief §1 and record the character-level comparison in `.specify/specs/129-docs-evidence-gate/test-evidence/verbatim-check-implement.txt`; `.specify/specs/129-docs-evidence-gate/requirements.md` is read-only unless the comparison fails, in which case repair only the `**Input**` quote in place — 承载 FR-001

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: 结构守卫模块与其红跑是一切内容编辑的阻塞前提（先红后绿；守卫对尚未存在的 evidence 行为、validate 基线旗标与 owner 规则句判红）。

**⚠️ CRITICAL**: 任何引擎或 owner 文档内容编辑（T006 起）MUST NOT 先于 T005 的红跑发生。

- [X] T004 Author guard module `tests/contract/test_docs_evidence_gate.py` covering C-25(a)-(h) eight classes with deterministic no-network fixtures in pytest `tmp_path` + `git init` (explicit `-c user.email` / `-c user.name`; existing conftest neutralizes `GIT_CONFIG_GLOBAL` / `GIT_CONFIG_SYSTEM`): (a) inline-code marker red/green (single-backtick, multi-backtick, prose rules incl. unpaired grade/as-of, invalid grade, missing source, backticked `source:` value); (b) untracked fresh pass / stale `as-of-stale` / non-git and unborn `not-evaluated` exit 1 / same-day before-after-commit parity; (c) content → pointer-only → content sequence plus conservative cases (first commit, mixed change, whitespace-only change); (d) validate baseline known / new / identity-change / stale / missing-malformed and `update-baseline` added / removed / retained / note preservation / idempotence / only-baseline-file write; (e) gate-then-commit end-to-end including stale / malformed / new-violation failure legs; (f) both scripts CLI contract (`-h` / `--help` zero side effects, `--version` single-line identity, undeclared options incl. after `--`, `--help` lists `--baseline` / `--note`, `--action` accepts `update-baseline`); (g) OSOT definition-point counts (rule sentences only in `shared/workflow/expression-gates.md`; validate schema/flags only on docs-utils side); (h) mirror parity and dual-shape execution; structure invariants from the four contract files; `pytestmark = pytest.mark.contract`; CPython ≥3.8 stdlib only; MUST NOT modify any existing test; verify collection with `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --collect-only tests/contract/test_docs_evidence_gate.py` — 承载 FR-017
- [X] T005 [blockedBy: T004] Red run before any engine or owner-doc edit: run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py` on the tree where the three evidence-face fixes, the validate baseline flags and the owner rule sentences are still absent, capture command + full output + exit status once into `.specify/specs/129-docs-evidence-gate/test-evidence/red-first-2026-12-16.txt`; verify every failure reason is missing subject (never import/regex/fixture errors); write the five-key `## Red-run record — ` block per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary into `.specify/specs/129-docs-evidence-gate/verification.md` (seed from `.specify/templates/verification-log-template.md`) and the same run record into `.specify/specs/129-docs-evidence-gate/notes/red-first-evidence.md` pointing at the capture file — 承载 FR-017

---

## Phase 3: User Story 1 - 行内代码中的 `证据：` 不再被误判为注记行 (Priority: P1) 🎯 MVP 成员

**Goal**: 标记判定改在剥离行内代码后的散文视图（等长掩码保留偏移）；字段仍在原始行解析；合法标注中的行内代码不被破坏；既有五条规则照常。

**Independent Test**: 构造仅行内代码标记行、散文标记行、带反引号 `source:` 的合法标注三类 fixture，运行 `doc-consistency-check.py --faces evidence`，断言 finding 集合与退出码（guard class (a)）。

- [X] T006 [US1] [blockedBy: T005] Implement inline-code prose view marker detection in `scripts/python/doc-consistency-check.py` (C-01): add `prose_view(raw)` recognizing backtick runs (N ≥ 1 opening, closed by the first run of exactly N backticks) and replacing each closed span plus its backticks with equal-length spaces while preserving offsets (unmatched runs stay literal); keep `iter_lines` fence handling unchanged; in `check_evidence` treat a line as an annotated assertion only when `证据：` or `证据:` appears in the prose view (take the earliest marker offset in the prose view); marker-only-in-inline-code lines produce zero evidence findings, face `pass`, exit 0 — 承载 FR-002 [green: contracts/evidence-face.contract.md#C-01]
- [X] T007 [US1] [blockedBy: T006] Preserve annotation field semantics in `scripts/python/doc-consistency-check.py` (C-02): parse grade / `as-of` / `source` on the original line starting after the prose-view marker offset so inline code in legitimate values (e.g. `source: \`pytest -q\` exit 0`) is parsed intact and does not yield `source-missing`; keep five evidence rule names (`grade-asof-unpaired` / `grade-invalid` / `as-of-malformed` / `as-of-stale` / `source-missing`), closed grade set 实测 / 推断 / 引用, `as-of YYYY-MM-DD` form and mandatory `source:`; run guard class (a) tests and the existing suites see `tests/contract/test_doc_consistency_checker.py` and see `tests/unit/test_doc_consistency_rules.py` via `scripts/bash/run-tests.sh` — 承载 FR-002、FR-003、FR-015 [green: contracts/evidence-face.contract.md#C-02]
- [X] T008 [US1] [blockedBy: T005] Author the marker rule sentence in `shared/workflow/expression-gates.md` § 证据分级与 as-of (C-17a): bilingual「散文视图（prose view）」 — a line counts as an annotated assertion only when `证据：` or `证据:` appears in prose after inline code spans (single- or multi-backtick) are stripped; fence code blocks keep existing handling; stripping for marker detection must not break inline code inside annotation fields (`source:` values still parsed); preserve existing guarded literals (封闭三值、YYYY-MM-DD、三件套、source-missing、evidence-step.md、single-run-evidence.md) and keep stage-skip vocabulary out of owner lines or negate it per `tests/contract/test_expression_compatibility.py` — 承载 FR-002、FR-014

**Checkpoint**: US1 独立可验——行内代码标记不产生 finding，散文标记规则照常触发。

---

## Phase 4: User Story 2 - untracked 新文件可确定性判定，gate-then-commit 不再被阻断 (Priority: P1) 🎯 MVP 成员

**Goal**: git 工作树内无提交历史的路径获得确定性 git 派生基线（`HEAD` 提交日期，不使用 mtime）；过期仍报 `as-of-stale`；非 git / unborn `HEAD` 保持 `not-evaluated`；同日提交前后读数一致。

**Independent Test**: git fixture 中新建未跟踪文档，对新鲜 / 过期 / 非 git / unborn 情形运行 evidence 面，断言 face、finding、degradation 与退出码，并验证提交前后一致（guard class (b)）。

- [X] T009 [US2] [blockedBy: T006] Implement the deterministic as-of baseline resolver in `scripts/python/doc-consistency-check.py` and wire it into `check_evidence` (C-03, C-04): replace `last_commit_date` usage with `evidence_baseline(path)` — tracked paths use `git -C <parent> -c core.quotepath=off log --format=%H%x00%cs -- <name>` (argv list + `--`, safe for spaces and non-ASCII), derive repo-relative path from `git rev-parse --show-toplevel` and `git show` each commit's first-parent old/new full text via the C-05 classifier (skip pointer-only commits; first content commit `%cs` is baseline); empty log output (untracked, staged-uncommitted, ignored but explicit `--path`) takes `git -C <parent> log -1 --format=%cs HEAD`; rc≠0 or unavailable/unborn HEAD returns explicit reason for `not-evaluated`; filesystem mtime never used; same-day before/after-commit readings identical — 承载 FR-004、FR-005、FR-006、FR-007 [green: contracts/evidence-face.contract.md#C-03] [green: contracts/evidence-face.contract.md#C-04]
- [X] T010 [US2] [blockedBy: T009] Verify untracked baseline readings via guard class (b): run `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py` for the untracked node-ids (fresh pass, stale `as-of-stale`, non-git and unborn `not-evaluated` exit 1 with `--allow-degraded` the sole relaxation, same-day pre/post-commit parity); record output in `.specify/specs/129-docs-evidence-gate/test-evidence/us2-untracked.txt`; confirm degradation record fields `face` / `status` / `path` / `line` / `reason` stay unchanged — 承载 FR-004、FR-005
- [X] T011 [US2] [blockedBy: T008] Author the untracked baseline rule sentence in `shared/workflow/expression-gates.md` § 证据分级与 as-of (C-17b) and complete C-17: bilingual「untracked 基线」 — git-worktree paths with no commit history (untracked / staged uncommitted / ignored but explicit `--path`) take the `HEAD` commit date (`git log -1 --format=%cs HEAD`, same clock as tracked `%cs`), never filesystem mtime; stale as-of still reports `as-of-stale`; unborn HEAD or non-git stays explicit `not-evaluated` (exit 1; `--allow-degraded` only explicit relaxation); same-day before/after-commit reads equal; keep guard-safe vocabulary and existing literals — 承载 FR-004、FR-005、FR-012、FR-014 [green: contracts/expression-gates-wiring.contract.md#C-17]

**Checkpoint**: US2 独立可验——untracked 文件在提交前即可得到确定性判定，失败侧与降级边界不变。

---

## Phase 5: User Story 3 - pointer-only commit 不重置 as-of 基线 (Priority: P1) 🎯 MVP 成员

**Goal**: pointer-only commit（只改指针/引用记号而不改断言内容）不重置 as-of 基线；内容变更提交推进基线；判定为确定性 token 归一，不读提交信息。

**Independent Test**: git fixture 按「内容提交 → pointer-only 提交 → 内容变更提交」序列提交同一文件并逐步运行 evidence 面，断言 `as-of-stale` 只在内容变更提交后触发（guard class (c)）。

- [ ] T012 [US3] [blockedBy: T009] Harden and verify the pointer-only commit criterion in `scripts/python/doc-consistency-check.py` (C-05): `split_pointer_tokens` / `classify_commit` collect pointer tokens in order (Markdown link/image targets, URL schemes `http://` / `https://` / `ftp://` / `mailto:`, path-reference tokens containing `/` with at least one ASCII-letter segment, optional `#anchor`, leading `./` / `../`; pure-numeric date forms excluded), strip closed frame words (`owner` / `pointer` / `see` / `reference` / `ref` / `path` ASCII case-insensitive; `指针` / `路径` / `路径引用` / `见` / `链接` exact) and frame punctuation (backtick, `:`, `：`, `→`, `->`), compare remaining content token sequences; pointer-only iff content sequences equal and pointer token sequence changed; conservative cases (first commit / missing parent or blob / `old == new` / mixed pointer+content / whitespace-or-punctuation-only) classify as content; never read commit message wording; run guard class (c) sequence test via `scripts/bash/run-tests.sh` — 承载 FR-006、FR-007 [green: contracts/evidence-face.contract.md#C-05]
- [ ] T013 [US3] [blockedBy: T012] Author the pointer-only definition and baseline rule sentence in `shared/workflow/expression-gates.md` § 证据分级与 as-of (C-18): bilingual「pointer-only commit（指针提交）」 with the mechanical token-normalization criterion and the same closed frame word/punctuation sets as C-05 and data-model E-4; conservative cases classify as content; no commit-message reliance; baseline is the most recent non-pointer-only content commit `%cs`, pointer-only commits never reset the as-of baseline while content commits advance it; align the existing `as-of-stale` sentence to 「早于该文件的 as-of 基线」; preserve existing guarded literals — 承载 FR-006、FR-007、FR-012、FR-014 [green: contracts/expression-gates-wiring.contract.md#C-18]
- [ ] T014 [US3] [blockedBy: T012,T013] Verify pointer-only end-to-end readings and non-git boundaries: run guard class (c) and the existing non-git assertions see `tests/contract/test_doc_consistency_checker.py` and see `tests/unit/test_doc_consistency_rules.py` via `scripts/bash/run-tests.sh`, confirm content commit pass → pointer-only commit still pass with no `as-of-stale` → content-change commit old as-of stale, and untouched non-git `not-evaluated` assertions; record output in `.specify/specs/129-docs-evidence-gate/test-evidence/us3-pointer-only.txt` — 承载 FR-007、FR-015

**Checkpoint**: US3 独立可验——pointer-only 提交后仍 pass，内容变更提交后旧 as-of 报 stale。

---

## Phase 6: User Story 4 - docs-utils validate 拥有可复用豁免清单/基线 (Priority: P2)

**Goal**: `--action validate` 接受显式 `--baseline <FILE>`，按 `(kind, path, detail)` 精确多重集分类为 known / new / stale，新增为空退出 0、非空退出 1；缺省行为不变；`--action update-baseline` 是唯一显式更新入口；畸形/缺失基线是输入错误（退出 2）。

**Independent Test**: fixture 文档空间构造既有违规与新增违规，分别在带基线 / 无基线 / 畸形基线下运行 validate 与 update-baseline，断言退出码、JSON 分类字段与幂等性（guard class (d)）。

- [ ] T015 [US4] [blockedBy: T005] Implement baseline store schema and loader in `skills/external/create-docs/scripts/docs-utils.py` and document it: default baseline path `<root>/docs/.speckit/validate-baseline.json`; strict JSON validation (top-level object with only key `entries` as array; each entry exactly four keys `kind` / `path` / `detail` / `note`, first three non-empty strings, `note` string); input errors print `docs-utils: input error: ...` on stderr and exit 2; canonical serialization `json.dumps(..., ensure_ascii=False, indent=2)` plus trailing newline; document storage schema, flags and lifecycle in `skills/external/create-docs/references/engine-invocations.md` § Validate (path-only pointer from `expression-gates.md` later; no schema restatement there); keep `cmd_validate(root)` default `{"violations": [...]}` return, `broken_links(root)` signature, `choices=[...]` literal form; no `feedback` substring in source; place new write helpers outside the `# --action obligation` read-only block — 承载 FR-008、FR-009 [green: contracts/validate-baseline.contract.md#C-09]
- [ ] T016 [US4] [blockedBy: T015] Add opt-in `--baseline <FILE>` to validate and exact identity classification in `skills/external/create-docs/scripts/docs-utils.py` (C-10, C-11): without `--baseline` default validate output and exit stay byte-identical and no baseline file is auto-loaded or probed; with `--baseline` validate stays read-only (no baseline writes, no directory creation, no staging), baseline path resolved against caller current directory; identity key `(kind, path, detail)` exact multiset one-to-one absorption (`known = min(violations, entries)`, `new = violations - known`, `stale = entries - known`; no normalization/prefix/fuzzy matching; identity changes count as new); `--allow-special` expansions flow through the same classification — 承载 FR-008、FR-009 [green: contracts/validate-baseline.contract.md#C-10] [green: contracts/validate-baseline.contract.md#C-11]
- [ ] T017 [US4] [blockedBy: T016] Add validate baseline output object and exit codes in `skills/external/create-docs/scripts/docs-utils.py`: preserve full `violations` list (elements `kind` / `path` / `detail`, order unchanged) and add `baseline` object with keys `path` (POSIX relative to root when inside, else absolute POSIX), `known`, `new`, `stale`, `counts` (integer keys `violations` / `known` / `new` / `stale`); with baseline exit code = `new` non-empty → 1, `new` empty → 0 (`known` / `stale` visible non-blocking); missing/unreadable/invalid JSON/schema-malformed baseline → `docs-utils: input error:` on stderr + exit 2 + no success JSON — 承载 FR-010、FR-011 [green: contracts/validate-baseline.contract.md#C-12] [green: contracts/validate-baseline.contract.md#C-13]
- [ ] T018 [US4] [blockedBy: T017] Add the explicit `--action update-baseline` lifecycle entry in `skills/external/create-docs/scripts/docs-utils.py`: `--root <R>` must be an existing directory else input error exit 2; existing baseline strictly validated else exit 2 without overwrite; compute current violations with the same engine logic including `--allow-special`; output JSON keys `path`, `added`, `removed`, `retained` (elements with `kind` / `path` / `detail` / `note`), retain existing `note` verbatim, list resolved old entries in `removed`, new or excess entries in `added` with `note` from `--note` or `""`; deterministic write order (first-seen violation identity groups, retained before added, removed not written), canonical JSON with auto-created parent directories, exit 0, idempotent on unchanged tree; validate never writes; implementation outside the obligation read-only block — 承载 FR-010 [green: contracts/validate-baseline.contract.md#C-14]
- [ ] T019 [US4] [blockedBy: T018] Wire docs-utils CLI contract for the new action and flags in `skills/external/create-docs/scripts/docs-utils.py`: add `update-baseline` to `--action` choices preserving the `choices=[...]` literal form; add `--baseline` and `--note` to the parser, `_SIG_DECLARED` and `_SIG_HELP`; `--help` zero side effects lists all options, `--version` single-line identity, undeclared options (including after `--`) non-zero; `--baseline` consumed only by validate / update-baseline else input error exit 2; `--note` only by update-baseline else exit 2; `--allow-special` semantics unchanged — 承载 FR-011、FR-018 [green: contracts/validate-baseline.contract.md#C-15]
- [ ] T020 [US4] [blockedBy: T019] Verify default compatibility and boundaries: run guard class (d) plus see `tests/contract/test_docs_utils_cli.py`, see `tests/unit/test_docs_utils_obligation.py`, see `tests/integration/test_docs_command_scenarios.py`, see `tests/unit/test_sanitize_checks_refs.py` via `scripts/bash/run-tests.sh`; confirm default validate deterministic and byte-identical, other action outputs unchanged, validate never auto-writes, docs-utils baseline separate from `structure-baseline.txt`; record output in `.specify/specs/129-docs-evidence-gate/test-evidence/us4-validate-compat.txt` — 承载 FR-011、FR-015 [green: contracts/validate-baseline.contract.md#C-16]

**Checkpoint**: US4 独立可验——已知违规不重复阻断、新增违规仍阻断、生命周期与畸形输入语义成立。

---

## Phase 7: User Story 5 - owner 接线与 gate-then-commit 读数可跑通 (Priority: P2)

**Goal**: `shared/workflow/expression-gates.md` 完成 `G-plan-structure` / `G-implement-structure` 基线调用接线、定义 gate-then-commit 顺序与读数；端到端 fixture 可跑通。

**Independent Test**: 检查 owner 文档章节与算子行命令可被引擎 `--help` 接住；在 git fixture 中走「写入 → 提交前门禁 → 提交 → 复跑 → pointer-only 提交 → 复跑」，每次门禁退出 0；过期/畸形标注或基线外新增结构违规非零退出（guard class (e) 与既有算子表守卫）。

- [ ] T021 [US5] [blockedBy: T014,T020] Author the gate-then-commit order and reading set in `shared/workflow/expression-gates.md` (C-19): order fixed as write/edit (working tree) → gate (judge working-tree content, no prior commit required) → commit → re-run the same command; consistency = same exit code, same evidence face status (`pass` / `fail` / `not-evaluated`), same finding `(rule, path, line)` set and same degradation `(status, path, line, reason)` set; same-day commit does not flip, cross-day follows existing as-of semantics; pointer-only commit re-run still exits 0; stale or malformed annotation or new out-of-baseline structure violation still non-zero; preserve existing literals — 承载 FR-012、FR-013 [green: contracts/expression-gates-wiring.contract.md#C-19]
- [ ] T022 [US5] [blockedBy: T021] Wire the operator table rows `G-plan-structure` and `G-implement-structure` in `shared/workflow/expression-gates.md` (C-20): execution operator command `python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root . --baseline docs/.speckit/validate-baseline.json` and criterion 「零新增违规：`new` 为空」(known / stale visible non-blocking); keep 8-stage coverage, column set, operator ids, face `structure-links-build`, `blocking` level and row count; no code-operator tokens (`pytest` / `--cov` / `coverage`) in operator cells; keep the two `shared/declarations/facts/...#/statement` pointers and existing guarded literals — 承载 FR-009、FR-012、FR-014 [green: contracts/expression-gates-wiring.contract.md#C-20]
- [ ] T023 [US5] [blockedBy: T022] Align `shared/workflow/expression-gates.md` § 结构/链接/构建只是必要条件 (C-21): keep existing judgment sentences and literals (`零新增`, `not-applicable`, `必要条件`, MUST NOT cite structure pass as content correctness, `broken-link`, `note-frontmatter`, `violations = 3`); point the zero-new criterion by path only to `skills/external/create-docs/scripts/docs-utils.py` and `skills/external/create-docs/references/engine-invocations.md` § Validate (no field/schema restatement); keep the 2026-10-24 snapshot as a dated record and not as the mechanism baseline — 承载 FR-012、FR-014 [green: contracts/expression-gates-wiring.contract.md#C-21]
- [ ] T024 [US5] [blockedBy: T021,T022,T023] Verify gate-then-commit end-to-end and operator wiring: run guard class (e) and the operator/owner guards see `tests/contract/test_expression_gates_doc.py` and see `tests/contract/test_expression_gate_wiring.py` via `scripts/bash/run-tests.sh`; also run the quickstart S-3 / S-4 fixture sequences through guard classes (e) / (d); record readings in `.specify/specs/129-docs-evidence-gate/test-evidence/gate-then-commit.txt` — 承载 FR-013

**Checkpoint**: US5 独立可验——owner 规则句可定位，算子行命令可调用，端到端 gate-then-commit 可跑通。

---

## Phase 8: User Story 6 - 双身份源+镜像一致与接口兼容 (Priority: P2)

**Goal**: 四个框架源经 `sync-mirrors.py --write` 投影到 `.specify/` 镜像，源↔镜像 byte-identical；两形态行为一致；两脚本 CLI/JSON 契约兼容；既有守卫零新增失败。

**Independent Test**: `sync-mirrors.py --check` 无新增漂移；同一 fixture 在源形态与镜像形态输出与退出码一致；全量守卫模块经唯一入口通过（guard class (f)/(g)/(h) 与既有模块）。

- [ ] T025 [US6] [blockedBy: T012,T015,T019,T023] Generate all touched mirrors with `python3 scripts/python/sync-mirrors.py --write` for the four edited framework sources (`scripts/python/doc-consistency-check.py`, `skills/external/create-docs/scripts/docs-utils.py`, `shared/workflow/expression-gates.md`, `skills/external/create-docs/references/engine-invocations.md`); verify `python3 .specify/scripts/python/sync-mirrors.py --check` shows no NEW drift against the T001 pre-edit baseline and `cmp` exits 0 for each touched pair (`.specify/scripts/python/doc-consistency-check.py`, `.specify/skills/create-docs/scripts/docs-utils.py`, `.specify/shared/workflow/expression-gates.md`, `.specify/skills/create-docs/references/engine-invocations.md`); record readings in `.specify/specs/129-docs-evidence-gate/test-evidence/mirror-parity.txt` — 承载 FR-016 [green: contracts/dual-identity-and-guards.contract.md#C-23]
- [ ] T026 [US6] [blockedBy: T025] Verify source/mirror parity and dual-shape behavior (guard class (h)): run the parity and dual-shape guard tests (see `tests/contract/test_docs_evidence_gate.py`) via run `scripts/bash/run-tests.sh` with `SPECKIT_PYTHON=/usr/bin/python3` (arguments forwarded); confirm byte-identical pairs, zero drift, and identical exit code plus JSON surface (faces/findings/degradations or violations/baseline/added/removed/retained) when the same fixture runs in source and mirror shape; record readings in `.specify/specs/129-docs-evidence-gate/test-evidence/mirror-dual-shape.txt` — 承载 FR-016、FR-018 [green: contracts/dual-identity-and-guards.contract.md#C-24]
- [ ] T027 [US6] [blockedBy: T026] Complete and run the deterministic guard suite (see `tests/contract/test_docs_evidence_gate.py`) via run `scripts/bash/run-tests.sh` with `SPECKIT_PYTHON=/usr/bin/python3` (arguments forwarded): confirm C-25(a)-(h) eight classes all green, fill any uncovered case before closing, record full output and pass/fail counts in `.specify/specs/129-docs-evidence-gate/test-evidence/guard-suite.txt` — 承载 FR-017 [green: contracts/dual-identity-and-guards.contract.md#C-25]
- [ ] T028 [P] [US6] [blockedBy: T027] Verify existing-test boundary and zero new failures: run `scripts/bash/run-tests.sh` over the related existing modules see `tests/contract/test_doc_consistency_checker.py`, see `tests/contract/test_docs_utils_cli.py`, see `tests/unit/test_doc_consistency_rules.py`, see `tests/contract/test_expression_gates_doc.py`, see `tests/contract/test_expression_gate_wiring.py`, see `tests/integration/test_expression_line_pilot.py`, see `tests/unit/test_docs_utils_obligation.py`, see `tests/integration/test_docs_command_scenarios.py`, see `tests/unit/test_sanitize_checks_refs.py`, see `tests/contract/test_expression_compatibility.py`, see `tests/contract/test_isomorphism_map.py`, see `tests/contract/test_expression_faces.py`, see `tests/contract/test_harness_triple_structure.py` with `--names-out`; compare failure-name sets against the implement-entry frozen baseline (`comm -13` empty); confirm no existing assertion weakened; record readings in `.specify/specs/129-docs-evidence-gate/test-evidence/existing-guards.txt` — 承载 FR-015、FR-017 [green: contracts/dual-identity-and-guards.contract.md#C-26]
- [ ] T029 [P] [US6] [blockedBy: T027] Verify CLI/JSON compatibility for both scripts: run the CLI class (f) guard (see `tests/contract/test_docs_evidence_gate.py`) via run `scripts/bash/run-tests.sh`; check `-h` / `--help` zero side effects, `--version` single-line identity, undeclared options including after `--` non-zero; confirm `doc-consistency-check.py` actions (`verify` / `structure`), four faces, five evidence rule names, verify JSON fields (`action` / `checked_at` / `scope` / `faces` / `findings` / `count_check` / `degradations`) and exit codes 0/1/2 unchanged; confirm docs-utils existing action set, `--allow-special` semantics and default validate output/exit unchanged; `--help` lists `--baseline` / `--note` and accepts `update-baseline`; record readings in `.specify/specs/129-docs-evidence-gate/test-evidence/cli-compat.txt` — 承载 FR-015、FR-018 [green: contracts/evidence-face.contract.md#C-06] [green: contracts/dual-identity-and-guards.contract.md#C-27]
- [ ] T030 [US6] [blockedBy: T028,T029] Verify degradation shape, value-domain boundaries and OSOT definition points: confirm degradation fields `face` / `status` / `path` / `line` / `reason` unchanged with non-empty reasons and existing non-git assertions untouched see `tests/contract/test_doc_consistency_checker.py` and see `tests/unit/test_doc_consistency_rules.py`; confirm `shared/workflow/evidence-step.md` seven states, `shared/guidelines/single-run-evidence.md` value domains, `structure-baseline.txt` mechanism, six-face closed set and operator ids unchanged and no batch re-annotation of existing evidence; search definition-point counts: four rule sentences only in `shared/workflow/expression-gates.md`, validate schema/flags only on the docs-utils side, other locations pointers only; write readings to `.specify/specs/129-docs-evidence-gate/test-evidence/osot-check.txt` — 承载 FR-014、FR-015、FR-019 [green: contracts/evidence-face.contract.md#C-07] [green: contracts/evidence-face.contract.md#C-08] [green: contracts/expression-gates-wiring.contract.md#C-22]
- [ ] T031 [US6] [blockedBy: T030] Sync the two lifecycle carriers: update `.specify/features/129-docs-evidence-gate.md` (Status Tracking implement row, Key Changes, Implementation Notes, Last Updated) and the 129 row of `.specify/features.md` (implementation readings + Last Updated; status per implement closure reading; table header and data row edited in the same trip) — 承载 FR-019

**Checkpoint**: US6 独立可验——源与镜像一致、双形态行为一致、CLI/JSON 兼容、既有守卫零新增失败。

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: 范围闭包审计、快速开始实录、SC 证据收口与 Completion Gate 终态复验。本相位不携带故事标签。

- [ ] T032 [P] [blockedBy: T031] Scope closure audit (closed-set-claims five elements) and writing-discipline verification: compute the change set from feature base `3152eaa21` (`git diff --name-only 3152eaa21..HEAD` union untracked per `git status --porcelain`) and classify every path as Expected Artifact Set member / spec-subtree evidence class (`.specify/specs/129-docs-evidence-gate/test-evidence/`, `.specify/specs/129-docs-evidence-gate/notes/`, `.specify/specs/129-docs-evidence-gate/coverage-baseline.txt`) / violation; assert violation count 0, no new daemon/service/linter/second classification data file/new command, no rewrite of existing specs/history/unrelated owner pages, no batch re-annotation, no network dependency or auto-commit; check writing discipline (bilingual core concepts, user-facing comprehension, closed-set-claims five elements); write `.specify/specs/129-docs-evidence-gate/test-evidence/scope-closure.txt` and `verification.md` § Scope readings — 承载 FR-015、FR-019、FR-020 [green: contracts/dual-identity-and-guards.contract.md#C-28]
- [ ] T033 [P] [blockedBy: T025] Quickstart run: execute the applicable scenarios of `.specify/specs/129-docs-evidence-gate/quickstart.md` — S-2 read-only baseline commands (`python3 .specify/scripts/python/sync-mirrors.py --check`, `python3 skills/external/create-docs/scripts/docs-utils.py --action validate --root .`), S-3 gate-then-commit and S-4 validate baseline lifecycle fixture sequences through the guard module node-ids — and write real command outputs plus teardown (none) into `.specify/specs/129-docs-evidence-gate/notes/quickstart-run.md` — 承载 FR-013
- [ ] T034 [blockedBy: T031,T032,T033] Close `.specify/specs/129-docs-evidence-gate/verification.md`: write one `SC-NNN_<field>=<value>` block per SC-001…SC-010 (keys `SC-NNN_status=` / `SC-NNN_value=` / `SC-NNN_note=`, status vocabulary owned by `.specify/templates/verification-log-template.md`; final-path criteria SC-001…SC-005 must read `status=pass`; supporting path per measured readings) with named evidence pointers; execute the feature smoke command `bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py`, capture raw output and exit status into `.specify/specs/129-docs-evidence-gate/test-evidence/smoke-2026-12-16.txt`, write exactly one three-key smoke record into `verification.md` (`smoke_command=bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py`, `smoke_exit_code=0`, `smoke_evidence_path=.specify/specs/129-docs-evidence-gate/test-evidence/smoke-2026-12-16.txt`) per `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary — 承载 FR-001、FR-013、FR-017
- [ ] T035 [blockedBy: T034] Completion Gate final re-validation: run GATE-1…GATE-5 check commands from this file's § Completion Gate and record readings in `.specify/specs/129-docs-evidence-gate/verification.md` § Completion Gate readings; stop and name any failing gate, MUST NOT substitute all-checked task rows for gate readings

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 无依赖，可立即开始（三条行写目标互不相交）
- **Foundational (Phase 2)**: T004 → T005；T005 红跑阻塞全部内容编辑（T006 起 MUST NOT 先于 T005）
- **US1 (Phase 3)**: 依赖 Phase 2（T005）；先散文视图（T006 → T007），规则句 T008
- **US2 (Phase 4)**: 依赖 US1 的散文视图（T006）；基线解析器 T009 → 验证 T010 → 规则句 T011
- **US3 (Phase 5)**: 依赖 US2 的基线解析器（T009）；判据 T012 → 规则句 T013 → 验证 T014
- **US4 (Phase 6)**: 依赖 Phase 2（T005）；`docs-utils.py` 顺序实现 T015 → T016 → T017 → T018 → T019 → T020
- **US5 (Phase 7)**: 依赖 US3 规则句（T014）与 US4 CLI（T020）；owner 文档 T021 → T022 → T023 → 验证 T024
- **US6 (Phase 8)**: 依赖四个框架源编辑完成（T012 / T015 / T019 / T023）后生成镜像（T025），再验证（T026 → T027 → T028 / T029 → T030 → T031）
- **Polish (Phase 9)**: 依赖 US6 镜像终态（T025）与注册表同步（T031）；范围审计/quickstart 可并行（T032 / T033），随后 T034 → T035

### User Story Dependencies

- US1 / US2 / US3（P1）：共同构成 evidence 面与 owner 规则句的 MVP；US2 依赖 US1 的散文视图，US3 依赖 US2 的基线解析器
- US4（P2）：独立在 `docs-utils.py` 与 `engine-invocations.md` 实现 validate 基线机制
- US5（P2）：消费 US3 的 pointer-only 规则口径与 US4 的 `--baseline` 旗标完成 owner 接线与端到端读数
- US6（P2）：把全部框架源投影为 `.specify/` 镜像并验证双形态、兼容性与既有守卫零新增失败

### Parallel Opportunities

- Phase 1：T001 / T002 / T003 写不同证据文件、读不同输入，三者可并行
- Phase 8：T028（既有模块运行）与 T029（CLI/JSON 兼容）写不同证据文件、互不依赖，可并行
- Phase 9：T032（范围闭包审计）与 T033（quickstart 实录）写不同文件，可并行
- 其余行共享同一源文件、同一证据汇或同一生成器输入 → 串行（write-conflict 缺省）

### Within Each Story

守卫模块已存在（Foundational）→ author-section（引擎或 owner 文档）→ 经唯一入口运行该故事的守卫对应类 → 认领绿点 → 下一故事；镜像只在 US6 由既有生成器扇出；重钉只按 FR-017 边界执行（Fact Impact Sweep affected 0，预期零重钉）。

---

## Parallel Example: Setup & Polish

```bash
# Phase 1: three disjoint evidence writes
T001: pre-change measurements -> .specify/specs/129-docs-evidence-gate/notes/pre-change-measurements.md
T002: clause coverage baseline freeze -> .specify/specs/129-docs-evidence-gate/coverage-baseline.txt
T003: verbatim re-check -> .specify/specs/129-docs-evidence-gate/test-evidence/verbatim-check-implement.txt

# Phase 9: scope audit and quickstart run are independent
T032: scope closure -> .specify/specs/129-docs-evidence-gate/test-evidence/scope-closure.txt
T033: quickstart output -> .specify/specs/129-docs-evidence-gate/notes/quickstart-run.md
```

---

## Implementation Strategy

### MVP First

**MVP scope**: US1 + US2 + US3（三个 P1 故事的并集——evidence 面三处修正与 owner 规则句，使 gate-then-commit 门禁可跑通）；US4（validate 基线）、US5（owner 接线与端到端读数）、US6（双身份镜像与兼容）为 P2 增量。

1. 完成 Phase 1 Setup
2. 完成 Phase 2 Foundational（守卫模块 + 红跑，阻塞任何内容编辑）
3. 完成 US1 + US2 + US3 → 按各自 Checkpoint 独立验证（MVP）
4. 完成 US4 / US5 / US6（validate 基线、owner 接线、镜像与兼容）
5. 完成 Polish（范围闭包、quickstart、SC 证据收口、Completion Gate 终态复验）

### Incremental Delivery

- US1：散文视图判定 → 行内代码标记不再误判
- US2：untracked 基线 → 提交前门禁可判定
- US3：pointer-only 基线 → 指针提交不重置 as-of 基线
- US4：validate `--baseline` 与 `update-baseline` → 已知上游违规不重复阻断
- US5：owner 算子行接线与 gate-then-commit 读数 → 端到端流程可跑通
- US6：镜像投影与双形态/CLI 兼容 → 下游项目获得修正
- Polish：范围闭合、quickstart、SC 证据与 Completion Gate

### Parallel Team Strategy

单单元任务集（single-unit）：按相位顺序串行执行；标记 `[P]` 的行仅在写目标互不相交时可并行执行。

---

## Notes

- `[P]` 任务 = 不同写目标、无未完成依赖；`[P]` 行写各自证据文件或独立文件
- `[green:]` 28 个条款各恰认领一次（28 条款 / 28 认领），同契约内按条款序递增；`tests/contract/test_docs_evidence_gate.py` 仅 T004 一个写者
- 红先义务与红跑门：T005 捕获红跑原始记录，`verification.md` 五键块按 `.specify/shared/workflow/acceptance-hardening.md` § Verification Vocabulary；GATE-5 复验
- 既有失败基线以名字级 `comm -13` 相对比较判定，不以「全绿」作绝对判据
- 既有守卫约束（research.md Q9）：docs-utils.py 源码不含 `feedback` 子串、写动作在 `# --action obligation` 只读块之外、`choices=[...]` 字面量形态保留、缺省 validate 输出字节稳定、`cmd_validate` 体内不出现 `obligation`、`OWNER_PATHS` 不改、expression-gates.md 避开 stage-skip 词汇或同句否定、保留两条 `shared/declarations/facts/...#/statement` 指针、算子列禁代码型算子
- 实现只在框架源编辑；`.specify/` 镜像只由 `sync-mirrors.py --write` 生成，不手改
- 提交粒度：按相位/逻辑组提交；不 push（派发约束）；仓库既有脏文件不提交不还原
