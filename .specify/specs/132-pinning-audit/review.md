# Specification-Driven Development (SDD) Process Review Report: Pinning Audit（钉住审计）

> 本报告按 `/speckit.review` 的四段固定顺序（过程 → 制品 → 实现 → 代码）+ Acceptance Reality Check（ARC，非第五段）成文。严重度家族 `P0`/`P1`/`P2` 归 `skills/internal/review-sdd-process/SKILL.md`；代码段沿用其自己的六级家族（blocking / important / suggestion / nitpick / question / praise），两族不折算、不互相映射。本评审由独立于 requirements→implement 阶段执行体的评审会话运行（制品早于本会话，非同一作者，同作者检测门不触发）。

## 0. Portable Project Context (Self-Contained Snapshot)

| Field | Value |
|-------|-------|
| Requirement ID | 132 |
| Requirement Key | 132-pinning-audit |
| Requirement Name | Pinning Audit（钉住审计） |
| Related Feature | 132 Pinning Audit（钉住审计）— evolution spec; bound parent Feature 120 Pinning Methodology（钉住方法论） |
| Repository | spec-kit |
| Repository URL | remotes: `origin=git@github.com:github/spec-kit.git` (UPSTREAM); work remotes `gitee=git@gitee.com:cloud-native-ai/spec-kit.git`, `github=git@github.com:cloud-native-ai/spec-kit.git`, `gitlab=git@gitlab.alibaba-inc.com:cloud-native-ai/spec-kit.git` — all SSH, web-blob URLs not renderable |
| Reachability of COMMIT_SHA | UNRESOLVABLE: `git branch -r --contains 69d1b255e` (and for 683d4baa5) is empty — the worktree branch `132-pinning-audit` is local-only (no push authorized). Cite absolute paths and `git show <sha>:<path>` instead of URLs |
| Branch | 132-pinning-audit |
| Commit SHA | 683d4baa515b2ce8704269b0d20747eca9c1f987 (short: 683d4baa5); review range head 69d1b255e8ce7214640ead3920788611653c190a (short: 69d1b255e) |
| Repo Root (absolute) | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit |
| Review Date | 2026-12-18 |
| Reviewer (Agent) | Qoder SDD review executor（单代理组合执行四段 + ARC；独立于 requirements→implement 各阶段执行体） |
| Environment | Linux x86_64; bash 4.4.20; Python 3.11.11; pytest 8.4.2; git 2.43.5 |
| spec-kit Source Snapshot | local fork worktree @ 683d4baa5 (review head 69d1b255e); no remote citation resolves |

### Artifact Inventory

| Artifact | Lines | Absolute Path | One-line Summary |
|----------|------:|---------------|-------------------|
| requirements.md | 368 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/requirements.md | 20 FR / 10 SC（6 final + 4 supporting）/ 8 shared strings / 10 clarifications; `**Input**` verbatim brief §1.1 |
| plan.md | 450 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/plan.md | 26 Constitution Check rows / 3 Decision Tensions / EAS 46 / Fact Impact Sweep / EP-001…EP-007 |
| tasks.md | 377 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/tasks.md | 48 task rows US1–US6 + Setup/Foundational/Polish; DoD 6; GATE-1…5; Plan-Derived Coverage 48; 33 `[green:]` claims |
| data-model.md | 151 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/data-model.md | E-1…E-11 / I-01…I-13 / V-01…V-16 design model |
| research.md | 48 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/research.md | Phase 0 measurements M-01…M-18 and rulings R1…R10 |
| quickstart.md | 134 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/quickstart.md | Scenarios S-1…S-5 |
| feature-ref.md | 106 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/feature-ref.md | Delivery roots / mirror map / FR→clause 20 / SC→evidence 10 |
| verification.md | 149 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/verification.md | Baseline / red-run record / SC-001…SC-010 / smoke record / joint acceptance / GATE-1…5 readings / Recorded bounds |
| contracts/declaration-and-emphasis.contract.md | 37 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/contracts/declaration-and-emphasis.contract.md | C-01…C-09 declaration grammar / locator / emphasis / budget |
| contracts/audit-entry.contract.md | 40 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/contracts/audit-entry.contract.md | C-10…C-20 CLI / scan surface / finding semantics / reading / exits / read-only |
| contracts/owner-and-sensors.contract.md | 30 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/contracts/owner-and-sensors.contract.md | C-21…C-26 owner semantics / two axes / sensors / scope / zero deps |
| contracts/wiring-and-distribution.contract.md | 33 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/contracts/wiring-and-distribution.contract.md | C-27…C-33 facts registration / wiring / distribution / guards / evidence |
| .specify/features/132-pinning-audit.md | 103 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/features/132-pinning-audit.md | Feature detail; Status `Implemented`; stage records and Status Tracking |
| .specify/features.md | — | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/features.md | Feature index; row 132 `Implemented`; Total Features 124 |
| scripts/python/pin-audit.py | 841 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/scripts/python/pin-audit.py | Read-only deterministic pin audit engine (framework source; mirror byte-identical) |
| shared/declarations/facts/pinning-declaration-kinds.yaml | 13 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/shared/declarations/facts/pinning-declaration-kinds.yaml | closed-set fact: `pin` / `emphasis` |
| shared/declarations/facts/pinning-forms.yaml | 12 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/shared/declarations/facts/pinning-forms.yaml | closed-set fact: `pointer` / `inline` |
| shared/declarations/facts/pinning-finding-labels.yaml | 21 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/shared/declarations/facts/pinning-finding-labels.yaml | closed-set fact: 10 finding labels |
| shared/declarations/facts/pinning-scan-surface.yaml | 34 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/shared/declarations/facts/pinning-scan-surface.yaml | mapping fact: rule / 3 families / instruction surface / exclusions / 5 non-observable |
| shared/declarations/contract.yaml | — | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/shared/declarations/contract.yaml | append-only 4 flat-key registration rows (+ mirror) |
| shared/definitions/pinning-definitions.md | 223 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/shared/definitions/pinning-definitions.md | 120 owner page: 12th face「审计声明与语义」, two-axis table, sensor boundary |
| shared/definitions/framework-map.md | — | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/shared/definitions/framework-map.md | engine row + 4 fact rows + owner-page row annotation |
| templates/commands/plan.md · implement.md | — | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/templates/commands/ | Pinning (author side) / Pinning (consumer side) pointer bullets + 8 per-tool copies |
| tests/contract/test_pin_audit_engine.py | 1388 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/tests/contract/test_pin_audit_engine.py | 93 collected engine guard cases (C-01…C-20) |
| tests/contract/test_pin_audit_declarations.py | 303 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/tests/contract/test_pin_audit_declarations.py | 10 fact/registration/drift guard cases |
| tests/contract/test_pin_audit_owner.py | 289 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/tests/contract/test_pin_audit_owner.py | 11 owner-semantics / two-axis / sensor guard cases |
| tests/contract/test_pin_audit_wiring.py | 219 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/tests/contract/test_pin_audit_wiring.py | 9 wiring / copies / framework-map / mirror guard cases |
| tests/integration/test_pinning_audit_init.py | 123 | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/tests/integration/test_pinning_audit_init.py | 2 fresh-init distribution / clean-tree guard cases |
| tests/contract/test_pinning_owner_page.py · test_declaration_facts.py | — | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/tests/contract/ | same-trip additive guard extensions (FACES 11→12; POST_132_FACT_KEYS) |
| test-evidence/ · notes/ | — | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/test-evidence/ | stage evidence (requirements→implement), closure payload, analyze R1–R6, review evidence |
| review.md · code-review.md | — | /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/ | this report + code-segment record (receipt 67/59/8/0; gate allow) |

## 1. Process Execution Timeline

| # | Step / Event | Evidence (commit SHA, file, or quoted excerpt) | Deviation from prescribed flow? |
|---|--------------|------------------------------------------------|---------------------------------|
| 1 | Feature base / line start (`3ee961a1`) | worktree branch `132-pinning-audit` pre-created by the SDD driver at base commit `3ee961a171565325fbab611b25f612746aa9c0ed` | none |
| 2 | requirements（`7bcb12832`）：requirements.md 20 FR / 10 SC / 8 shared strings + `checklists/requirements.md` + registry 132 row (Total 123→124) + feature detail Draft + 6 evidence + E3 not-run-docs-only | git log 3ee961a1..69d1b255e；`.specify/features/132-pinning-audit.md:52`；`test-evidence/requirements.jsonl` | fixed-identity friction: `create-new-requirements.sh` not run; manual scaffold（F5） |
| 3 | clarify（`95e6daf5c`）：bind Feature 120 evolution spec；4 adjudications written back（FR-003/015/016、A-03/05/07/10）；Clarifications 6→10 append-only；validator ok 0/0 | `.specify/specs/132-pinning-audit/test-evidence/clarify.jsonl`；`.specify/specs/132-pinning-audit/requirements.md` § Clarifications | none |
| 4 | plan（`9989095c9`）：design bundle（plan / research / data-model / 4 contracts 33 clauses / quickstart / feature-ref）；same-author audit by two fresh-context read-only subagents（`test-evidence/plan-audit.md` 13 findings fixed, 0 downgraded）；Draft→Planned；PLAN CONSTRAINT active with plan_commit `9989095c9` | `test-evidence/plan-measurements.txt`、`plan-gates.txt`、`plan-audit.md`、`plan.jsonl` | none |
| 5 | tasks（`a28241f47`）：tasks.md 48 rows (Tests Mode ON), 33 clause `[green:]` claims, coverage-baseline.txt 787 lines, Premise Verification; validate-tasks PASS; analytic checks pass | `test-evidence/tasks-gates.txt`、`tasks.jsonl`、`coverage-accounting.txt` | none |
| 6 | checklist（`3662c14fc`）：dated requirements-quality checklist 40 CHK001…CHK040（99 lines, traceability 1.0）；validate-checklist ok | `test-evidence/checklist*.txt/json/jsonl` | none |
| 7 | analyze rounds 1–5（`010780aed`、`ace1e803e`、`b09922a66`、`c0213df1a`、`3889e3a0e`）：full waves found 9 confirmed HIGH across 5 repair rounds; each repair touched >half read domains → next round full re-run; PLAN-EDIT minor declarations only; PLAN REBASELINE after repair-r1 (`approved_baseline_commit=010780aed`, requirements.md wording only) | `.specify/specs/132-pinning-audit/test-evidence/analyze/merged-report.md:3,23`；`.specify/state/132-pinning-audit.md:367` | workflow friction: 5 repair loops / 15 full packages + 1 incremental（F2） |
| 8 | analyze verify wave attempt 1 fails instantly on `--no-session-persistence` (not valid with stream-json stdin mode); retried as r2; 9 validators confirm 9/9 HIGH, downgrade 0 / reject 0 | `.specify/state/132-pinning-audit.md:325` | automation friction: one failed dispatch wave（F3） |
| 9 | analyze round 6 incremental recheck（`r6-a3` only; a1/a2 domain hashes declared reusable）+ integrate（`f15134c5a`）：merged-report PASS, 0 new C/H; E3 not-run-docs-only | `.specify/specs/132-pinning-audit/test-evidence/analyze/r6-a3-findings.md`；`.specify/state/132-pinning-audit.md` round 6 | none |
| 10 | implement pkg1（`a7f2abcb4`、`7cb79f252`、`a2b8f2b71`）：pre-change measurements, E2 baseline full suite once (11277 passed / 285 failed, baseline sha256 d7399d05…), 5 new guard modules, red run 124 failed / 9 passed rc 1; fresh-context verify-implement-pkg1 pass | `test-evidence/e2-baseline-run.txt`、`red-first-2026-12-18.txt`、`notes/red-first-evidence.md` | none |
| 11 | implement pkg2（`f810fdf14`、`6025466a8`）：four facts + contract.yaml append-only registration + `test_declaration_facts.py` extension; verify pass | `test-evidence/us2-facts.txt` | none |
| 12 | implement pkg3 attempt 1 returns ANOMALY: 3 pkg1 guard fixtures reuse placeholder `theme text` on independent declarations while asserting zero findings; driver rules correction; pkg3-r2（`f84495613` engine 841 lines; `ccff98664` fixture theme correction, 103 passed）；verify pass | `.specify/specs/132-pinning-audit/test-evidence/pkg3-r2-correction.md:5-7`；`.specify/state/132-pinning-audit.md` pkg3 attempt 1/2 | test-first fixture conflict cost one package attempt + adjudication（F4） |
| 13 | implement pkg4（`bfaabd557`、`4782214e5`、`e6a349697`）：owner page 12th face + FACES 11→12; templates wiring + 8 per-tool copies; framework-map rows; new guard suite 133/133 green; existing related guards 86 passed / 5 failed all in baseline (comm -13 empty); scope-closure 0 violations; verify pass | `test-evidence/us3-owner.txt`、`us4-mirrors.txt`、`us4-wiring.txt`、`guard-suite.txt`、`existing-guards.txt`、`scope-closure.txt` | pkg4 disclosed local correction: template bullet uses runtime-prefixed `.specify/shared/...` paths（inline with template convention） |
| 14 | implement pkg5（`1342e2ba3` T045–T048 candidate tree; `0e708636d` single close-out commit with closure-verdict.json + stage-evidence-index + two-carrier `Planned → Implemented`; `a7091768f` closure rerun accept + HARD_GATE rows; `69d1b255e` HARD_GATE_END rewrite）；GATE-1…5 PASS; smoke 93/93 rc 0 | `test-evidence/closure-verdict.json`、`closure-verdict-rerun.json`、`completion-gate*.txt`、`smoke-2026-12-18.txt`、`verification.md` § Completion Gate / Recorded bounds | none; driver-integrated close-out (disclosed, 115 readings by driver U4) |
| 15 | implement records（`9844f7dde` wrap-up records + u4-guard-run.txt）+ checkpoint 07（`683d4baa5`） | `.specify/session/20261218T052501Z-run-determination-speckit-implement-r20261218t024023z-132a.md` | run-determination four axes read `not_evaluated`（F6） |
| 16 | review（this run）：REVIEW_BASE `1756c9199`（checkpoint 06）→ REVIEW_HEAD `69d1b255e`；smoke re-run 93 passed rc 0；targeted 9-module set 219 passed / 5 failed all in baseline (comm -13 empty); code segment triage=run → start → 8 notes → receipt 67/59/8/0 → gate allow → capture skipped hat=framework; ARC accept | `review-smoke-run.txt`、`review-targeted.txt`、`review-new-failures.txt`、`review-mirrors.txt`、`review-arc.json`、`code-review.md`、`review.jsonl` | none |

## 2. Findings Summary

| Severity | Count | Definition |
|----------|------:|------------|
| P0 | 0 | Blocks correct use of spec-kit, or creates silent corruption risk. Fix before next spec. |
| P1 | 3 | Recurring friction across specs. Fix when convenient — currently every spec writer pays the toll. |
| P2 | 6 | Quality-of-life. Compounding gains across many specs. |

P1 = 过程段 2（F1、F2）+ 实现段 1（I1）；P2 = 过程段 4（F3–F6）+ 制品段 3（A1–A3）。两段发现保持分列，不折算、不合并。

| Category | Count |
|----------|------:|
| Template | 0 |
| Command Prompt | 0 |
| Automation / Scripts | 5 |
| Workflow | 4 |
| Documentation | 0 |

### 2.1 Code Segment (Verdict and Pointers)

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `1756c919983e0b66a05e40d151a7451eac534258` | `git-delta-review.sh base --since 1756c9199 --head 69d1b255e` → `base_source=explicit` |
| Head commit | `69d1b255e8ce7214640ead3920788611653c190a` | dispatch `REVIEW_HEAD`（run-start head） |
| Base source | `explicit` | `base` subcommand output |
| Renderer mode | `renderer: text` | code record header marker（non-interactive agent invocation, not a TTY） |
| Changed / judged / skipped / gap files | `67` / `59` / `8` / `0` | copied field by field from the code record's `<!-- coverage-receipt -->` block（never recomputed） |
| Segment verdict | `not-evaluated` | receipt: 8 machine-generated raw captures / frozen listings skipped with the legal reason `generated`（skips do not count as coverage credit）；59 substantive files judged；0 blocking |
| Gate verdict | `allow` | `report --summary --file code-review.md`: blocking 0 / important 1 / suggestion 3 / nitpick 1 / question 0 / praise 3; exit 0（1 important is non-blocking and must be answered by the author） |
| Reason, when one applies | 8 skipped files are machine-generated raw captures / frozen name listings: `.specify/specs/132-pinning-audit/baseline-failed.txt`, `test-evidence/e2-baseline-run.txt`, `red-first-2026-12-18.txt`, `coverage-accounting.txt`, `completion-gate-gate1.txt`, `completion-gate-failed-names.txt`, `pkg4-current-failed.txt`, `workspace-implement.json`（all reason=`generated`）；`triage=run`（basis: code path in committed delta: `.specify/scripts/python/pin-audit.py`, `scripts/python/pin-audit.py`, 7 test modules）；`capture: skipped hat=framework basis=root owns framework source directories` | receipt output；`triage` output；`capture` output；`review-evidence` |
| Uncommitted scope | 8 uncommitted paths at receipt time（review's own products：`workspace-review.json`、`review-smoke-run.txt`、`review-targeted.txt`、`review-targeted-failed-names.txt`、`review-new-failures.txt`、`review-mirrors.txt`、`review-arc.json`、`review-receipt-output.txt`；later `review.md` / `review.jsonl` / `review-gates.txt` / `review-audit.md` / `code-review.md` belong to the same review class, outside `base..head`）；disclosed, no conclusion drawn over them | receipt `uncommitted_scope=8`; disclosure line in `code-review.md` |
| Record | `.specify/specs/132-pinning-audit/code-review.md` | non-interactive path（base/triage/start/note/receipt/report/capture） |
| Archive | `none` | first run, no rotation |

代码段发现正文在 `code-review.md`：1 条 `important`（fence 状态按任意 ``` / ~~~ 行翻转导致混合围栏内声明被误识别，违 C-01）、3 条 `suggestion`（locator 路径未约束在 workspace 内；`_comment_mask` 无视围栏；`_heading_texts` 把围栏内 `#` 行计入标题）、1 条 `nitpick`（`_closed_members` 集合比较放过重复成员）、3 条 `praise`（分层只读纪律；93 例 subprocess 守卫矩阵；两轴消歧与同趟 FACES 扩展）。`important` 及以下不阻断迁移；`important` 1 条待作者逐条回应（同意/不同意+理由）。

### 2.2 Artifact Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Expected set (denominator) | 47 成员 = standard spec-stage 集合（`requirements.md`、`plan.md`、`tasks.md`、`contracts/` 4 份、`data-model.md`、`quickstart.md`、`verification.md`）∪ `plan.md` § Expected Artifact Set 46 成员；逐成员：`requirements.md`, `plan.md`, `tasks.md`, `data-model.md`, `quickstart.md`, `verification.md`, `research.md`, `feature-ref.md`, `contracts/declaration-and-emphasis.contract.md`, `contracts/audit-entry.contract.md`, `contracts/owner-and-sensors.contract.md`, `contracts/wiring-and-distribution.contract.md`, `scripts/python/pin-audit.py`, `.specify/scripts/python/pin-audit.py`, `shared/declarations/facts/pinning-declaration-kinds.yaml`, `shared/declarations/facts/pinning-forms.yaml`, `shared/declarations/facts/pinning-finding-labels.yaml`, `shared/declarations/facts/pinning-scan-surface.yaml`, `.specify/shared/declarations/facts/pinning-declaration-kinds.yaml`, `.specify/shared/declarations/facts/pinning-forms.yaml`, `.specify/shared/declarations/facts/pinning-finding-labels.yaml`, `.specify/shared/declarations/facts/pinning-scan-surface.yaml`, `shared/declarations/contract.yaml`, `.specify/shared/declarations/contract.yaml`, `shared/definitions/pinning-definitions.md`, `.specify/shared/definitions/pinning-definitions.md`, `shared/definitions/framework-map.md`, `.specify/shared/definitions/framework-map.md`, `templates/commands/plan.md`, `templates/commands/implement.md`, `.claude/commands/speckit.plan.md`, `.claude/commands/speckit.implement.md`, `.github/prompts/speckit.plan.prompt.md`, `.github/prompts/speckit.implement.prompt.md`, `.qoder/commands/speckit.plan.md`, `.qoder/commands/speckit.implement.md`, `.opencode/command/speckit.plan.md`, `.opencode/command/speckit.implement.md`, `tests/contract/test_pin_audit_engine.py`, `tests/contract/test_pin_audit_declarations.py`, `tests/contract/test_pin_audit_owner.py`, `tests/contract/test_pin_audit_wiring.py`, `tests/integration/test_pinning_audit_init.py`, `tests/contract/test_pinning_owner_page.py`, `tests/contract/test_declaration_facts.py`, `.specify/features/132-pinning-audit.md`, `.specify/features.md` | `plan.md` § Project Structure / § Expected Artifact Set（46 具名成员）+ stage rules（7 规格制品，`contracts/` 展开为 4 成员；去重后 47） |
| Coverage line | `47 / 47` — missing: none | 逐成员存在性（本评审脚本复算；全 47 路径在磁盘） |
| Missing members | none | — |
| Segment verdict | `pass` | 3 条 P2 文本/读数级发现（见下表），无 P0/P1 |

| Severity | Artifact path | Line | Why the line is absent | Finding |
|----------|---------------|------|------------------------|---------|
| P2 | `.specify/specs/132-pinning-audit/verification.md` | 59 | — | `SC-008_value` 写 "requirements.md unchanged since the requirements stage"，但 `requirements.md` 已被 clarify（`95e6daf5c`）与 analyze repair-r1（`010780aed`）改写——真正未变的是 `**Input**` 载荷（line 18）；措辞应把「未变」限定为 `**Input**` 载荷（证据 `verbatim-check-implement.txt` 只比对载荷，未比对全文件） |
| P2 | `.specify/specs/132-pinning-audit/data-model.md` | 115 | — | E-11 表格仍写 `assert len(FACES) == 11`（line 233）并称 `FACES` 元组 11 面；同趟扩展后该断言位于 `tests/contract/test_pinning_owner_page.py:234` 且为 `assert len(FACES) == 12`——设计文档的钉值/行号在实现后已漂移（plan-owned 未同趟小修） |
| P2 | `.specify/specs/132-pinning-audit/verification.md` | 63 | — | `SC-009_value` 以静态口吻写 "change set vs feature base 3ee961a1 = 170 paths …"，该数字是 pkg4 T042 采集快照（HEAD `e6a349697` + untracked）；pkg5 及收尾提交后 feature base→`69d1b255e` 的 tracked 变更集已是 185 路径（差异全在规格子树内，§ Scope readings 有披露）——value 单元格应标注 capture snapshot 或改引 dated record |

**逐成员 verdict（47/47）**

| Member | Verdict | Member | Verdict | Member | Verdict |
|--------|---------|--------|---------|--------|---------|
| `.specify/specs/132-pinning-audit/requirements.md` | present · complete | `.specify/specs/132-pinning-audit/plan.md` | present · complete | `.specify/specs/132-pinning-audit/tasks.md` | present · complete |
| `.specify/specs/132-pinning-audit/data-model.md` | present（A2 漂移） | `.specify/specs/132-pinning-audit/quickstart.md` | present · complete | `.specify/specs/132-pinning-audit/verification.md` | present（A1/A3 文字） |
| `.specify/specs/132-pinning-audit/research.md` | present · complete | `.specify/specs/132-pinning-audit/feature-ref.md` | present · complete | `contracts/declaration-and-emphasis.contract.md` | present · complete（C-01…C-09） |
| `contracts/audit-entry.contract.md` | present · complete（C-10…C-20） | `contracts/owner-and-sensors.contract.md` | present · complete（C-21…C-26） | `contracts/wiring-and-distribution.contract.md` | present · complete（C-27…C-33） |
| `scripts/python/pin-audit.py` | present · 841 行 | `.specify/scripts/python/pin-audit.py` | present · byte-identical | `shared/declarations/facts/pinning-declaration-kinds.yaml` | present · complete |
| `shared/declarations/facts/pinning-forms.yaml` | present · complete | `shared/declarations/facts/pinning-finding-labels.yaml` | present · complete | `shared/declarations/facts/pinning-scan-surface.yaml` | present · complete |
| `.specify/shared/declarations/facts/pinning-declaration-kinds.yaml` | present · byte-identical | `.specify/shared/declarations/facts/pinning-forms.yaml` | present · byte-identical | `.specify/shared/declarations/facts/pinning-finding-labels.yaml` | present · byte-identical |
| `.specify/shared/declarations/facts/pinning-scan-surface.yaml` | present · byte-identical | `shared/declarations/contract.yaml` | present · append-only 4 keys | `.specify/shared/declarations/contract.yaml` | present · byte-identical |
| `shared/definitions/pinning-definitions.md` | present · 12 faces | `.specify/shared/definitions/pinning-definitions.md` | present · byte-identical | `shared/definitions/framework-map.md` | present · rows resolve |
| `.specify/shared/definitions/framework-map.md` | present · byte-identical | `templates/commands/plan.md` | present · bullet at anchor | `templates/commands/implement.md` | present · bullet at anchor |
| `.claude/commands/speckit.plan.md` | present · copy | `.claude/commands/speckit.implement.md` | present · copy | `.github/prompts/speckit.plan.prompt.md` | present · copy |
| `.github/prompts/speckit.implement.prompt.md` | present · copy | `.qoder/commands/speckit.plan.md` | present · copy | `.qoder/commands/speckit.implement.md` | present · copy |
| `.opencode/command/speckit.plan.md` | present · copy | `.opencode/command/speckit.implement.md` | present · copy | `tests/contract/test_pin_audit_engine.py` | present · 93 cases |
| `tests/contract/test_pin_audit_declarations.py` | present · 10 cases | `tests/contract/test_pin_audit_owner.py` | present · 11 cases | `tests/contract/test_pin_audit_wiring.py` | present · 9 cases |
| `tests/integration/test_pinning_audit_init.py` | present · 2 cases | `tests/contract/test_pinning_owner_page.py` | present · FACES 11→12 | `tests/contract/test_declaration_facts.py` | present · POST_132_FACT_KEYS |
| `.specify/features/132-pinning-audit.md` | present · Status Implemented | `.specify/features.md` | present · row 132 Implemented | — | — |

**五维读数**：**完备性** 47/47（standard 7 规格制品 + EAS 46 全在位且非空；`checklists/` 2 份 dated 清单与 `notes/` 补强可读；无占位符残留）。**内部一致性**——FR 20/20 均至少一条任务行引用；条款 C-01…C-33 各恰定义一次（4 契约 9+11+6+7=33），全部被任务行引用且 `[green:]` 33 条款各恰认领一次；SC-001…SC-010 状态行齐备（final SC-001…SC-006 全 `pass`；supporting SC-007/008/010 `pass`、SC-009 `partial` 带五字段梯）；两载体状态一致 `Implemented`；features `Total Features` 124 不变；10 标签/2 种类/2 形态事实与引擎条件表一致；镜像 8 对 byte-identical、`sync-mirrors.py --check` / `regen-command-copies.py --check` rc 0（本评审复跑）；3 条 P2 文字/快照级漂移见上表（均非阻断）。**可追溯性**——20 FR → 任务行 20/20；48 任务行全 `[X]`（open 0 / deferred 0）；10 SC → `verification.md` 证据指针全部解析到存在文件（`SC-xxx_note` 所列 `test-evidence/` 路径 0 缺失）；SC-007/SC-008 未在 `tasks.md` 中按编号直接出现，但其承载 FR（FR-010/018/019、FR-001）与证据指针均在任务行与 verification 中可抵达。**依赖与前提**——`plan.md` EP-001…EP-007 与 Inherited Blockers 表在位；`tasks.md` T010–T013 `[blockedBy: T009]` 已由 analyze r5 修复；RS-007…RS-011 joint acceptance 行齐备；执行前提漂移在 `implement.jsonl` header 如实登记（task-row premise `9989095c9` vs captured referent `1756c9199`，approved baseline `010780aed`，无语义漂移，T001 重测）。**验收诚实**——red-run 记录五键完整（exit 1 / 124 failed 与 124 名一致 / evidence 存在非空，GATE-5 复算通过）；smoke 三键恰一组且本评审复跑 93 passed rc 0；SC-009 `partial`（supporting）带完整 `blocked_at`/`reduced_measurement`/`reduced_measurement_run=yes`/`why_reduced_insufficient`/`unblock` 五字段梯；无 P0 级验收不诚实（A1/A3 为 P2 措辞级）。

### 2.3 Implementation Review Segment

| Field | Value | Source |
|-------|-------|--------|
| Base commit | `1756c919983e0b66a05e40d151a7451eac534258` | `git-delta-review.sh base --since 1756c9199 --head 69d1b255e`（`base_source=explicit`） |
| Head commit | `69d1b255e8ce7214640ead3920788611653c190a` | dispatch `REVIEW_HEAD`（run-start head，固定） |
| Base source | `explicit` | `base` subcommand output |
| Smoke command | `env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_engine.py` | `verification.md:77`（`smoke_command=` 逐字） |
| Smoke exit code | `0`（本评审复跑：93 passed in 7.05s，rc 0） | 本评审复跑 `test-evidence/review-smoke-run.txt`；记录原件 `test-evidence/smoke-2026-12-18.txt` 同读数 |
| Smoke evidence path | `.specify/specs/132-pinning-audit/test-evidence/smoke-2026-12-18.txt`（存在且非空，21 行） | `verification.md:79`；复跑捕获 `test-evidence/review-smoke-run.txt` |
| Scope and regression verdict | **范围：pass；回归：pass（带 1 条实现段发现 I1，P1）**——范围：区间 67 文件 = 框架源 4（引擎 `scripts/python/pin-audit.py`、`shared/declarations/facts/pinning-*.yaml` ×4 中计入 source 的部分、`contract.yaml`、`pinning-definitions.md`、`framework-map.md`、两模板）与 strict 镜像/副本（`.specify/scripts/python/pin-audit.py`、4 事实镜像、`contract.yaml` 镜像、两份定义镜像、8 per-tool 副本）以及测试 7 模块、规格子树 33 文件（tasks / verification / notes×3 / test-evidence 27）和两生命周期载体；无新服务 / 新命令 / 新依赖（`pyproject.toml` 不在区间）；SC-009 字面包含差 26 个框架阶段记账路径属已披露类别（F1；SC-009 supporting partial 带五字段梯）。**回归**：feature smoke 复跑 93/93 rc 0；9 模块相关守卫定向集（GATE-1 同型）**219 passed / 5 failed**，5 失败名全在冻结基线 `baseline-failed.txt`（285 名，sha256 `d7399d05…`）内（`LC_ALL=C comm -13` = 0 行；`review-new-failures.txt` 空）；镜像 `sync-mirrors.py --check` rc 0 + `regen-command-copies.py --check` rc 0 + 8 对 `cmp` rc 0 | `review-targeted.txt`、`review-targeted-failed-names.txt`、`review-new-failures.txt`、`review-smoke-run.txt`、`review-mirrors.txt`、`git diff --numstat 1756c9199..69d1b255e` |
| Segment verdict | `pass` | 正确性/范围/回归三判读均成立；I1 为边界情形的一致性缺口，非阻断（见下） |

| Severity | Diff path | Line | Why the line is absent | Finding |
|----------|-----------|------|------------------------|---------|
| P1 | `scripts/python/pin-audit.py` | 312 | — | **I1**：围栏状态按任意以 ``` 或 ~~~ 开头的行翻转（`FENCE_RE` line 113 + `_markers` lines 312–314），不记录开启围栏的类型/长度；一个以 ``` 开启、内部含 `~~~text` 示例行的围栏块会把 `in_fence` 翻回 False，其后仍在该围栏内的 `<!-- pin` 块被解析为真实声明并产出一条 `invalid-declaration`（本评审 fixture 复现；仓库当前扫描面未触发，exit 0 / 0 finding）——违 `contracts/declaration-and-emphasis.contract.md` C-01「围栏代码块内的同形行 MUST NOT 被识别为声明」。修法：记录开启围栏的字符与长度，只在匹配的关闭围栏行闭合（与 code-review.md 的 important 同源，按各自家族独立定级） |

**三判读**：**正确性**——FR-003/004/010 CLI 与扫描面、FR-005/006 语法与 locator、FR-007 强调组/第二 owner/双内联、FR-008 预算与 exceptions、FR-009 输出/确定性/四态退出码、FR-011/012 四事实与启动校验、FR-013/014 owner 语义与两传感器边界、FR-015–FR-017 接线与分发，在 delta 中均有对应 hunk 并被 133 例新守卫逐项钉住（红跑 124 failed → 绿 133/133）；声称的验收证据（smoke / red-first / guard-suite / existing-guards / mirror / closure）均由本 delta 产出且本评审抽凭复跑一致；唯一正确性缺口为 I1（围栏边界情形）。**范围**——无未被任务行要求的机制（无新服务/新命令/第二注册表/状态域/新依赖；`docs/`、既有 spec 目录、109 载体零改动）；67 文件全部落入 EAS ∪ 规格子树 ∪ 已披露框架阶段记账类；47 成员全部落地且镜像 byte-identical。**回归**——9 模块定向集与 smoke 复跑按失败名级基线对照零新增失败（5 名全 ∈ 285 基线与实现 GATE-1 同集）；`test_pinning_owner_page.py` / `test_declaration_facts.py` 扩展为加法式（既有断言未削弱）；43 份镜像/副本零漂移；`script-interface-check` 0 违规（实现证据 `existing-guards.txt` 尾部记录，复跑 `review-mirrors.txt`）。

### 2.4 Acceptance Reality Check

| Field | Value | Source |
|-------|-------|--------|
| Claimed status (read, never written) | `Implemented`（registry 132 行与 feature detail 一致） | `closure-acceptance-check.py --json` 读数（`review-arc.json`） |
| `final_path` record, copied verbatim (7/7) | pass **6** · blocked **0** · deferred **0** · partial **0** · fail **0** · unknown **0** · total **6** | `python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/132-pinning-audit --json`（本评审复跑，exit 0；原样落盘 `test-evidence/review-arc.json`） |
| Comparison verdict | `agree` | 检查器 `verdict=accept` 与 claim `Implemented` 一致 |
| Failed condition, on refusal | none | — |
| Fixed item, on refusal | none | — |

ARC 附读（原样抄录，不重算）：`completion_conditions` 四项全真（`every_final_path_pass` / `no_open_rows` / `smoke_record_pass` / `status_row_per_criterion`）；`tasks` 48 closed / 0 deferred / 0 in_progress / 0 open；`waived=[]`；`reasons=[]`；`smoke` 记录恰 1 条（三键对齐，evidence_exists=true）；`flow_class=execution`。`final` 路径 6 条 = SC-001…SC-006（全 `pass`）；SC-007…SC-010 为 supporting（SC-009 `partial` 带五字段阶梯，不进入 final 路径）。

**状态迁移判定（`Implemented → Ready for Review`，判一次）**：四条件合取——(a) 无 open/deferred 任务行（48 `[X]` / 0 open / 0 deferred，无 `[~]`）；(b) 评审证据已产出（`review.md` + `code-review.md` + `test-evidence/review-*` + `review.jsonl`）；(c) 当前 `code-review.md` 无 `blocking` 条目（blocking 0，gate allow；1 条 `important` 不阻断、待作者逐条回应）；(d) 无 `final` 路径判据处于 blocked/deferred/fail（6/6 `pass`，无需 waive）——**四条件全部成立 → `Implemented → Ready for Review` 可迁移**。按本阶段派发写面（`review.md` / `code-review.md` / `test-evidence/` / `## Latest Review` 更新 / wrap-up 记录）与 129 先例，本阶段记录判定结果、不翻转两载体状态；状态保持 `Implemented`，迁移由驱动在 review 收口后以两载体同趟更新执行。

## 3. Findings (Problems & Improvement Targets)

> 本段只列**过程段**发现（SDD 过程 / 工具链质量）。制品段 A1–A3 与实现段 I1 的分行表已在 §2.2 / §2.3 中给出；代码段意见在 `code-review.md`。所有 location 使用绝对路径（本分支未 push，URL 不可解析，见 §0）。

### F1 — SC-009 字面包含性声明与框架阶段记账路径必然相撞（P1；129 F1 复发）

- **Severity**: P1
- **Category**: Workflow
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/verification.md:65（另见 `requirements.md` SC-009 行、`verification.md:62-69`）
- **Evidence** (verbatim quote):

  ```
  SC-009_blocked_at=2026-12-18 (non-environment; literal allowed set = 46 EAS named ∪ .specify/specs/132-pinning-audit/ prefix ∪ .specify/features/120-pinning-methodology.md does not include driver/observer framework stage-accounting records committed by earlier-stage close-outs)
  ```

- **Why it's a problem**: 一条特性自身 requirements 里的 closed-set 包含性判据（允许差异集 = EAS ∪ 规格子树 ∪ 绑定注记）与驱动/观察者收尾机制必然写入分支的框架阶段记账记录（exec-quant / feedback / retention / session / observer instance，本线 26 路径）相撞；字面包含性在每条驱动线都必不成立，判据被迫降为 `partial` 并拖一条永久字面缺口（`change_set − allowed_set = 26`），评审、closure 与后续 seal 都要反复复述同一例外。129 评审已记同型 F1，这是第二次复发。
- **Proposed fix**: 在 `shared/guidelines/closed-set-claims.md`（及 `templates/requirements-template.md` 的 SC-009 型判据指引）加入标准的 "stage-accounting" 类（具名列出 `.specify/exec-quant/records/*`、`.specify/feedback/*`、`.specify/retention/closeout/*`、`.specify/session/*` 与 observer agent 实例路径），让特性在允许差异集里按类声明或按类排除；或在驱动侧把阶段记账记录落在特性分支之外。

### F2 — analyze 收敛环放大：9 条确认 HIGH 跨 5 轮修复，每轮修复触发全量重扫（P1）

- **Severity**: P1
- **Category**: Workflow
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/test-evidence/analyze/merged-report.md:23；/storage/project/cloud-native-ai/spec-kit/.specify/state/132-pinning-audit.md:367（另见 `:426`、`:434`）
- **Evidence** (verbatim quote):

  ```
  | **合计** | 15 个全量包 + 1 个增量包 | **0** | **9** | **49** | **47** | **已闭合 9 · 部分 0 · 未闭合 0 · 具名延后 0** | **9 / 9 / 0 / 0** | 5 份修复提交（repair-r1..r5） |
  ```

  ```
  - next: analyze round 2（全量重跑；触发：3/3 读域均被 repair-r1 触碰 > 半数域 + 契约面改动）
  ```

- **Why it's a problem**: 9 条经独立验证确认的 HIGH 全部是跨制品一致性缺陷（SC/FR 措辞互相矛盾、data-model 标签路由互斥、T042 允许集枚举与 C-25/DoD-6 不一致、T010–T013 缺 `[blockedBy: T009]` 等），它们穿过了 plan 与 tasks 阶段的确定性门，只在 analyze 波里一轮一条地被发现；每次修复触碰 3 个读域中的 2–3 个（> 半数），门规则触发全量 3 包重跑（R2–R5 均为全量），直到 R6 才用增量复检（a1/a2 哈希复用）——该机制存在却留到最后。代价：5 次修复提交、15 个全量 finding 包 + 9 次验证波，约占本线墙钟一小时。
- **Proposed fix**: ① 驱动 analyze 门（`skills/external/sdd-loop-driver/SKILL.md` 与 `references/dispatch-recipes.md` 的 analyze 规则）允许修复轮对未触碰读域按声明哈希复用（增量复检不只用于 ≤ 半数情形），或先批量确认再一次性修复重扫；② 把跨制品措辞/依赖一致性检查前移成确定性门：在 `scripts/python/pre-analyze-check.py` 增加"契约条款标签 ↔ data-model ↔ tasks 引用/blockedBy 推导"对账项，让短语级矛盾在 implement 前被机械捕获。

### F3 — `--no-session-persistence` 只支持 `--print` 模式：验证波 attempt 1 三个验证器瞬间失败（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/state/132-pinning-audit.md:325（派发记录 `:315`）
- **Evidence** (verbatim quote):

  ```
  - 现象：验证器 attempt 1 加 `--no-session-persistence` 后 CLI 立即 exit=1：`--no-session-persistence can only be used with --print mode`（runner 形态为 stdin prompt + `--output-format stream-json`，非 print 模式）
  ```

- **Why it's a problem**: 只读验证波按 `--no-session-persistence` 派发，而 runner 承载形态是 stdin prompt + `--output-format stream-json`；三个并行验证器全部立即 exit=1，需要以新 label `verify-*-r2` 整波重派（旧 attempt 证据保留，但浪费一轮派发与墙钟）。约束没有写在驱动所依赖的 CLI 档案或验证波模板里。
- **Proposed fix**: 在驱动的 CLI 档案（`skills/external/sdd-loop-driver/references/cli/` 下的 qodercli 条目）或 verify-wave 派发模板里记明 `--no-session-persistence` 仅限 `--print` 模式；可让 `skills/external/sdd-loop-driver/scripts/stage-runner.sh` 在 stdin/stream-json 形态下拒绝该 flag 并给出具名错误。

### F4 — TDD 先写守卫夹具与契约的逐字 theme 分组冲突：pkg3 attempt 1 ANOMALY + 一轮纠正（P2）

- **Severity**: P2
- **Category**: Workflow
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/specs/132-pinning-audit/test-evidence/pkg3-r2-correction.md:5-7
- **Evidence** (verbatim quote):

  ```
  three pkg1 guard tests in
  `tests/contract/test_pin_audit_engine.py` reuse the default placeholder theme
  `theme text` on independent declarations while asserting zero findings and exit 0.
  ```

- **Why it's a problem**: Foundational 包在引擎尚不存在时先写五个守卫模块；其中三个测试在互相独立的声明上复用占位 `theme text` 却断言零 finding / 退出 0，与 C-05/C-06/C-07 的逐字 theme 分组（同文本组 ≥2 站点且无 emphasis → `undeclared-duplicate` / `second-owner`）直接冲突。pkg3 attempt 1 按包约束停抛 `ANOMALY`，由驱动裁定为纠正类，pkg3-r2 才修正 3 个测试里的 6 条声明 `theme`（10 insertions / 8 deletions，断言零改动）；损失一次完整包尝试与一次裁定往返。
- **Proposed fix**: 在 `templates/tasks-template.md` 的 TDD/守卫创作指引（或 implement-feature 的 test-first 小节）补一条规则：为身份分组语义编写 fixture 时，独立声明必须各自变化身份键（`theme` / `owner`），不得复用默认占位；或在 Foundational 守卫写作任务里点名先读 `data-model.md` 的分组不变量。

### F5 — 固定身份纪律下 `create-new-requirements.sh` 不可用，每条驱动线手工 scaffold（P2）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/features/132-pinning-audit.md:52（另见 `.specify/state/132-pinning-audit.md:32`）
- **Evidence** (verbatim quote):

  ```
  已知摩擦：`create-new-requirements.sh` 未运行（固定身份纪律，就地填写 scaffold）
  ```

- **Why it's a problem**: SDD 驱动预建 branch 与 worktree 后，`scripts/bash/create-new-requirements.sh` 仍坚持新建分支并另推编号，导致每条驱动线都必须 `mkdir -p` + 手工复制模板 scaffold `requirements.md`，并把同一偏离反复记入状态脊与特性记录；任何依赖该脚本产出的派生动作随之失效。
- **Proposed fix**: 为 `scripts/bash/create-new-requirements.sh` 增加固定身份模式（如 `--spec-dir <path>` / `--no-branch`：只 scaffold 指定目录、不切分支不推号），并在 `templates/commands/requirements.md`（或驱动 requirements 派发模板）记录该调用形态。

### F6 — 无人值守派发不携带 run-determination 源参数，四轴恒 `not_evaluated`（P2；129 F6 复发）

- **Severity**: P2
- **Category**: Automation / Scripts
- **Location**: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/.specify/session/20261218T052501Z-run-determination-speckit-implement-r20261218t024023z-132a.md:9
- **Evidence** (verbatim quote):

  ```
  summary: "/speckit.implement run=r20261218T024023Z-132a token=not_evaluated elapsed=not_evaluated artifact=not_evaluated satisfaction=not_evaluated"
  ```

- **Why it's a problem**: 无人值守阶段派发不传 `--session-file` / `--elapsed-ms` / `--names-current` 等源参数，每个阶段的 run-determination 四个量全部读 `not_evaluated`（requirements→implement 各阶段记录一致）；improve 流程的被动传感器因此累积不到任何可比较测量（与 129 F6 同型，持续复发）。
- **Proposed fix**: 让 `skills/external/sdd-loop-driver/scripts/stage-runner.sh`（或 `references/stage-prompts.md` 的 wrap-up 片段）在派发时向各阶段 wrap-up 命令注入会话文件与耗时等源参数（至少 `--session-file` / `--elapsed-ms` / `--names-current`）。

## 4. What Worked — Preserve (Brief)

- **事实驱动扫描面 + 启动相等断言**：引擎不持有根列表，四份事实经 `declaration_reader.py` 读取；三份 closed-set 事实在启动时与引擎条件表做相等断言，失配即退出 2、不输出读数——值域单 owner 与失败关闭都可由守卫钉住（C-04/C-20）。
- **分层只读纪律**：`sys.dont_write_bytecode = True` 先于 sibling import；唯一委派子进程注入 `PYTHONDONTWRITEBYTECODE=1`；守卫以树哈希与 socket-blocked 探针把"零写盘 / 零网络"变成可测事实。
- **TDD 红先后绿 + 冻结失败名基线**：pkg1 先写五个守卫模块红跑 124 failed / 9 passed，pkg3–pkg4 逐绿至 133/133；E2 全量基线恰一次（285 失败名、sha256 冻结），后续一切读数以 `comm -13` 名字级对照零新增失败。
- **record-based 硬门与单一 close-out 提交**：closure payload + 身份行 + 两载体 `Planned → Implemented` 同落一个提交（`0e708636d`），`CLOSURE_READING_COMMIT == end^` 可由驱动复核；`HARD_GATE_END_SHA` 被重写为收尾提交本身。
- **同作者审计两席与独立验证波**：plan 的同作者检测委托两个 fresh-context 只读子代理（`plan-audit.md` 13 条全修），analyze 每条 C/H 走独立验证波（9 sent / 9 confirm / 0 downgrade / 0 reject）——检测与验证不共席。
- **同趟守卫扩展的加法纪律**：`test_pinning_owner_page.py` 只加第 12 面与 `len(FACES)` 11→12、`test_declaration_facts.py` 只并入 `POST_132_FACT_KEYS` 并集，既有断言未削弱（`scope-closure.txt` 记 deleted_line_count=2，各为被替换断言）。
- **任务派发 prompt 已含 `code-review.md` 写面**：129 F2 的"review 派发写面漏列 code-review.md"本轮未复发（本阶段 prompt 明确要求段 4 写 `REQUIREMENTS_DIR/code-review.md`）。

## 5. spec-kit / SDD Improvement Recommendations

> 沿用 125/129 先例，本报告不新造 `REC-…` 持久编号，采用具名建议标题（故 `.specify/register.md` 无新增登记义务；仍建议框架维护者按名归档）。目标路径均 repo-relative。

### 5.1 Template Improvements

- **T1 — Test-first guard fixture identity-key rule（守卫夹具身份键规则）** — Target: `templates/tasks-template.md`（绝对补充：/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/templates/tasks-template.md）。Change: 在 TDD / 守卫写作指引中加一条：为按主题身份分组的语义写 fixture 时，独立声明必须变化身份键（`theme`/`owner`），不得共享默认占位；点名先读 data-model 的分组不变量。Source: F4. Expected impact: 避免先写守卫在引擎实现阶段才发现夹具与契约冲突（本线损失一次完整包尝试 + 一次 ANOMALY 裁定）。

### 5.2 Command Prompt Improvements

- **C1 — 固定身份 scaffold 的调用形态写进阶段模板（fixed-identity scaffold form）** — Target: `skills/external/sdd-loop-driver/references/stage-prompts.md`（绝对补充：/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/skills/external/sdd-loop-driver/references/stage-prompts.md）。Change: requirements 派发模板写明固定身份下应调用 `create-new-requirements.sh --spec-dir <dir> --no-branch`（随 A2 落地），而非只写"不运行该脚本、手工 scaffold"。Source: F5. Expected impact: 把每线重复的已知摩擦收敛为一处受测调用。

### 5.3 Automation / Script Improvements

- **A1 — `create-new-requirements.sh` 支持固定身份模式** — Target: `scripts/bash/create-new-requirements.sh`（绝对补充：/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/scripts/bash/create-new-requirements.sh）。Change: 增加 `--spec-dir <path>` / `--no-branch`（只 scaffold 指定规格目录、不切分支不推号）；默认行为不变。Source: F5. Expected impact: 驱动预建 worktree/branch 的线不再手工 scaffold，模板/清单可以照常由脚本产出。
- **A2 — 跨制品一致性检查前移到 `pre-analyze-check.py`** — Target: `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py`（绝对补充：/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/skills/external/sdd-loop-driver/scripts/pre-analyze-check.py）。Change: 在 tasks/plan 阶段域增加确定性的跨制品对账项（契约条款标签 ↔ data-model 标签路由 ↔ tasks 引用 / `[blockedBy]` 推导 / SC 允许集与 DoD 短语一致），把 look-alike 措辞矛盾在 implement 前报 error/advisory。Source: F2. Expected impact: 减少 analyze 全量重跑轮次（本线 9 条确认 HIGH 中多数属此类）。
- **A3 — stage-runner 注入 run-determination 源参数并拒绝不兼容 flag** — Target: `skills/external/sdd-loop-driver/scripts/stage-runner.sh`（绝对补充：/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/skills/external/sdd-loop-driver/scripts/stage-runner.sh）。Change: ① 向各阶段 wrap-up 注入 `--session-file` / `--elapsed-ms` / `--names-current` 等源参数，使四轴产出实测值；② 在 stdin + stream-json 形态下拒绝 `--no-session-persistence` 并在 `references/cli/qodercli.md` 记明其仅限 `--print` 模式。Source: F3, F6. Expected impact: run-determination 传感器从恒 `not_evaluated` 转为可比较读数；验证波不再因不兼容 flag 整波失败重派。

### 5.4 Workflow Improvements

- **W1 — 为 closed-set-claims 引入 stage-accounting 排除类** — Target: `shared/guidelines/closed-set-claims.md`（绝对补充：/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/shared/guidelines/closed-set-claims.md）。Change: 增加标准 "framework stage-accounting" 类（具名列出 `.specify/exec-quant/records/*`、`.specify/feedback/*`、`.specify/retention/closeout/*`、`.specify/session/*`、observer agent 实例路径），允许特性在允许差异集中按类声明/排除。Source: F1. Expected impact: 消除每线必现的字面包含性假缺口，SC-009 不再被迫 `partial`。
- **W2 — analyze 修复轮允许增量复检与批量修复** — Target: `skills/external/sdd-loop-driver/SKILL.md` 与 `skills/external/sdd-loop-driver/references/dispatch-recipes.md`（绝对补充：/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit/skills/external/sdd-loop-driver/SKILL.md、.../references/dispatch-recipes.md）。Change: 修复轮对未触碰读域按声明哈希复用（与 R6 同型）而非仅在 ≤ 半数情形启用；或同轮内批量修复后一次重扫。Source: F2. Expected impact: 修复轮成本从"全量 3 包 + 验证波"降到"触碰域 + 一跳邻居"。

## 6. Priority Roadmap

| Priority | Recommendation | Target File / Subsystem | Source Finding(s) |
|----------|----------------|--------------------------|-------------------|
| P1 | W1 — stage-accounting 排除类 | `shared/guidelines/closed-set-claims.md` | F1 |
| P1 | A2 — 跨制品一致性前移检查 | `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` | F2 |
| P1 | W2 — analyze 修复轮增量复检/批量修复 | `skills/external/sdd-loop-driver/SKILL.md`, `references/dispatch-recipes.md` | F2 |
| P1 | I1 修复（实现段）— 围栏开启者类型/长度配对 | `scripts/python/pin-audit.py`（`FENCE_RE` / `_markers`） | I1（§2.3）；code-review.md important |
| P2 | T1 — 守卫夹具身份键规则 | `templates/tasks-template.md` | F4 |
| P2 | A1 + C1 — 固定身份 scaffold 模式与模板调用 | `scripts/bash/create-new-requirements.sh`, `skills/external/sdd-loop-driver/references/stage-prompts.md` | F5 |
| P2 | A3 — run-determination 源参数注入 / flag 拒绝 | `skills/external/sdd-loop-driver/scripts/stage-runner.sh` | F3, F6 |

## 7. Self-Containment Check

- [x] Every `REC-…` target is repo-relative (primary), with an absolute path only as a parenthetical supplement; targets with no repo-relative form are marked `external` with a reason. （本报告未新造 `REC-…` 标识符，沿用 125/129 先例的具名建议标题，故无 register 登记义务。）
- [x] Every finding in Section 3 has a quoted excerpt that lets the reader judge the problem without opening the source file. （A1–A3 / I1 的引文在 §2.2 / §2.3 的行内摘要与位置列中给出；源码级细节见 §2.3 I1 行与 `code-review.md`。）
- [x] No bullet says "see attached", "as discussed earlier", or otherwise references context outside this document.
- [x] No placeholder tokens (`[...]`) remain anywhere in the report.
- [x] Section 4 is short and bullet-only — no multi-paragraph narrative summaries leaked back in.
- [x] Section 5 recommendations each cite an exact target file in the spec-kit repo and at least one source finding ID.
- [x] P0 validation status is stated explicitly: "No P0 findings raised; the P0 independent-validation pass is vacuously satisfied." —— 过程段 / 制品段 / 实现段均无 P0，故独立验证波空洞满足；同作者检测门未触发（制品早于本评审会话，非同一作者）。

## 8. Feedback

Please share the contents of this document with the spec-kit framework developers.
