# Plan-stage same-author audit & codebase exploration — 130-mieb-bounded-overdelivery

**Date**: 2026-12-18 · **Stage**: plan · **Gate owner**: `.specify/shared/workflow/objective-analysis-gate.md`

## Condition and split

- **Same-author condition**: held — requirements.md (requirements/clarify stages) and the plan artifacts (plan.md, research.md, data-model.md, contracts/ ×4, quickstart.md, feature-ref.md) were authored by the same agent in this session (requirements → clarify → plan chain without a break; plan artifacts drafted and edited in multiple passes). Detection was therefore delegated to two fresh-context read-only subagents on disjoint scopes; a third fresh-context read-only Explore subagent ran the codebase exploration pass.
- **Scope A (Constitution Check scoring)**: audit plan.md's `## Constitution Check` table (26 rows) against `.specify/constitution.md` v1.23.0 and the design artefacts.
- **Scope B (Post-Generation Quality Gate / cross-artifact consistency)**: deliberate-marker cleanup, closed-domain/schema/key-name consistency, scenario expectations vs calibration, clause/FR/SC symmetry, plan structural invariants, quickstart per-example disclaimers, Fact Impact Sweep, external path-literal leakage.
- **Scope C (codebase exploration)**: verify the plan's touchpoint assumptions against the live codebase (declaration_reader loader, script_interface_cli helper, instructions template/generator budget + pinned guards, sync-mirrors pairs, guard patterns, fact registration).
- **Mechanically derived premises (rule 8)**: before dispatch a program read the artifact set and emitted: 29 FR / 11 SC; 26 constitution principle headings; 26 Constitution Check rows; contracts 4 files / 35 clauses (C-01…C-08, C-10…C-17, C-20…C-29, C-40…C-48); data-model 12 E + 12 I; quickstart 6 S; feature-ref 29 FR rows + 11 SC rows; research 10 R + 10 D; plan 3 T records, 10 EP rows, 17 Inherited Blockers rows, 122 Expected Artifact Set rows. All were re-measured by both auditors and matched.
- **Downgrade rate**: auditors emitted findings with `propagation`-first; validation (the orchestrator's fix pass + deterministic re-measurement) downgraded none — 0 of 8 findings were downgraded; 6 corrections applied in place, 2 are capture/process notes resolved by writing the missing evidence files. Raw auditor outputs are reproduced below verbatim.

## Scope C — Codebase exploration (Explore subagent, read-only)

Confirmed (with file:line evidence at exploration time):
1. `scripts/python/declaration_reader.py:372-397` (`load_facts`) globs `layer_dir(repo)/facts/*.yaml`; `load_fact` (:400-406) matches `body["fact"].strip() == slug` and raises `ABSENT_FINDING` otherwise; neither reads `contract.yaml`/`registered_facts`. A new fact joins via the layer walk with no `contract.yaml` edit; no completeness guard maps every fact to a contract key (allow-lists bind only named slugs; many existing facts are unregistered).
2. `scripts/python/script_interface_cli.py` exposes `configure_parser` (:317), `VersionAction` (:398, attach :449), `guard_argv` (:510), `version_text` (:262); sibling `scripts/python/context-audit.py:101-111` imports them and calls `configure_parser`/`VersionAction.attach`/`guard_argv` — the planned engine pattern matches.
3. Template 43 `## ` sections / 39104 B; live 44 / 42942 B; `scripts/bash/generate-instructions.sh:131` `INSTRUCTIONS_BUDGET_BYTES=43008`; Feature 113 raise rule at :120-130. Pinned literal tests confirmed: `tests/contract/test_fast_fail_discipline.py:785-786`, `tests/contract/test_pinning_distribution.py:190-195` + mutation :534-535, `tests/contract/test_decision_governance_contracts.py:634` (:703-710 asserts). `test_pinning_owner_page.py:391` is a negative guard on another owner page. No heading-adjacency guard on the instructions template/live beyond the propagation guard (`test_instructions_section_propagation.py:65-73`); appending at EOF collides with nothing. No general bilingual-heading sweep over template headings was found; the new script falls under the script-interface classification sweep (`test_script_interface_contract.py:566`) and should follow the `context-audit.py` pattern.
4. `scripts/python/sync-mirrors.py:93-100` `MIRROR_PAIRS`; `PROJECTED_FILES` (:115-128) includes `.specify/scripts/bash/generate-instructions.sh` as `bash-version-guard`; `shared`/`scripts` pairs are byte-identity mirrors, so new files need only `--write`.
5. `scripts/python/mieb*` absent; pytest config `pyproject.toml:55-62`; `scripts/bash/run-tests.sh` exists; sibling read-only guards mix subprocess and in-process calls (`test_prompt_adherence_readonly.py:143-148`, `test_context_management_readonly.py` via support helper) and static AST zero-write scans.

Explicit anomaly line from Scope C: `未发现异常`.

## Scope A — Constitution Check audit (raw findings + disposition)

Raw findings (verbatim, propagation-first):

- `propagation: tasks.md | severity: important | location: plan.md:69 | finding: Row IV's only support for the "write tests BEFORE implementing" bullet is "五个契约守卫模块计划 red-first（C-42）". The quoted C-42 body is a guard roster with no red-first/ordering obligation, and no artifact in the set states a red-first write order ...`
  - Disposition: **correction applied** — C-42 now carries an explicit red-first obligation (guards authored before the guarded subject; each leg fails on its named absent-subject assertion, never an import error; Tests Mode ON); plan Row IV evidence cites it; PA13 added (Tests Mode ON).
- `propagation: none | severity: suggestion | location: plan.md:66 | finding: Row I claims "4 份契约 35 条款逐条承载 FR" ... only 32/35 clauses appear in the FR→clause map; "逐条承载 FR" and "全覆盖" overstate it.`
  - Disposition: **correction applied** — Row I and re-check ① reworded ("35 条款全部有 FR/SC 承载；C-48 仅绑 SC"); feature-ref FR map and contract citation tags reconciled to exact symmetry (script check reports 0 mismatches).
- `propagation: none | severity: suggestion | location: plan.md:71 | finding: ... test-evidence/plan-gates.txt ... does not exist.`
  - Disposition: **resolved** — `test-evidence/plan-gates.txt` written with raw outputs (Gate 1…9).
- `propagation: none | severity: suggestion | location: plan.md:80 | finding: Row XV's "读数人读面按声明读者面写作" cites a declaration that exists in no plan-stage artifact ...`
  - Disposition: **correction applied** — C-26 now states the human face is written for the global baseline reader (`.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议) with closed-schema key labels; Row XV evidence cites it.
- `propagation: none | severity: suggestion | location: plan.md:27 | finding: Row XXV's ledger entry 3 carries source_span "requirements FR-003…FR-029 / SC-001…SC-011" ... cannot satisfy the owner's position/sort rule.`
  - Disposition: **correction applied** — third ledger entry removed; ledger keeps the two commission-position entries only.
- `propagation: none | severity: suggestion | location: plan.md:67 | finding: Row II states "Feature 130 在本阶段 Draft → Planned" as evidence, but ... still read Status: Draft on disk ...`
  - Disposition: **resolved** — registry row 130 and detail flipped to `Planned` (features.md row status + detail `**Status**` verified by Gate 8 in plan-gates.txt).
- `ANOMALY: plan-audit.md and checkpoints/03-plan.md do not exist at scoring time.`
  - Disposition: plan-audit.md is this file; `checkpoints/03-plan.md` is driver-maintained (not a stage artifact — the stage agent MUST NOT write driver checkpoints).
- `ANOMALY: The strings "make it even better" / "我可以做的更好" cited as "用户原词" appear in neither requirements Input nor the confirmed slice selection; only "MIEB" does.`
  - Disposition: **correction applied** — Row XVIII reworded (name taken from the requirements title and the brief §1.2 slice topic line, not called "用户原词"); the requirements text is frozen and not rewritten.

Roster check by Scope A: 26 constitution headings I…XXVI match plan.md's 26 rows verbatim in order, version 1.23.0, no missing/extra row. No Fail/Partial adjudication required after the Row IV and Row XV corrections above.

## Scope B — Design consistency / Post-Generation Quality Gate audit (raw findings + disposition)

Raw findings (verbatim, propagation-first):

- `propagation: tests/contract/test_mieb_engine.py | severity: important | location: contracts/engine-and-report.contract.md:12 | finding: C-21 requires undeclared options to be rejected with exit 2 "包括裸 -- 之后" ... contradicting requirements.md:234 ("-- 之后的 token 不是未知选项") and the cited owner script_interface_cli.py ("Scanning stops at the bare -- separator ...").`
  - Disposition: **correction applied** — C-21 rewritten to match requirements/owner: undeclared options rejected non-zero (2) before any action; tokens after a bare `--` are not unknown options (owner definition). plan.md lines 17 and 86 (Summary / Row XXI) aligned to the same wording.
- `propagation: none | severity: suggestion | location: quickstart.md:28 | finding: cites "test-evidence/plan-gates.txt" but absent ...`
  - Disposition: **resolved** — file written.
- `propagation: none | severity: suggestion | location: plan.md:54 | finding: test-evidence/plan-audit.md ... does not exist on disk yet ...`
  - Disposition: **resolved** — this file.
- `propagation: none | severity: suggestion | location: plan.md:325 | finding: "affected: 3 pinned test files (6 line-hits...)" is miscounted: unique affected lines are 7 ...`
  - Disposition: **correction applied** — Reading line now states `7 unique affected lines (F-6/F-7 share lines 534–535)`.
- `propagation: none | severity: suggestion | location: plan.md:491 | finding: "13 个理由树 + 4 个 facts-invalid-* 变体" ... reads as 17 degraded dirs, while the Expected Artifact Set enumerates 16 ...`
  - Disposition: **correction applied** — plan, data-model E-12 and quickstart S-6 reworded to "16 树（12 个单树理由类 + 4 个 `facts-invalid-*` 变体树实例化第 13 个理由 `facts-invalid`）".
- `propagation: none | severity: suggestion | location: research.md:216 | finding: carries a non-quoted ai-harness path literal .ah/... (and research.md:18 names decision-governance-definitions.md) ...`
  - Disposition: **correction applied** — research.md R-1 and References reworded; external path literals removed; leakage scan re-run on plan/research/contracts/data-model/quickstart/feature-ref reports zero hits.
- `propagation: none | severity: suggestion | location: feature-ref.md:65 | finding: FR→clause map is not symmetric with contract traceability tags ...`
  - Disposition: **correction applied** — contract citations and feature-ref rows reconciled (C-04 +FR-020, C-11 +FR-016, C-23 +FR-004/FR-006, C-27 +FR-023, C-41 +FR-025; feature-ref adds C-43 to FR-008/FR-009, C-44 to FR-005/FR-007, C-11 to FR-016); symmetry check script reports 0 mismatches.
- `propagation: none | severity: suggestion | location: contracts/declarations-and-projections.contract.md:18 | finding: C-17's literal-scan list covers tokens and "cap 值" but omits the threshold value, although C-13 forbids threshold literals ...`
  - Disposition: **correction applied** — C-17 now covers threshold `bounded_max_at` and cap numeric literals by numeric-token boundary; Red-when updated.

Audit anomalies noted: `test-evidence/plan-gates.txt` and `plan-audit.md` absent at scoring time (both now written); `plan.md:25` contains the ai-harness absolute path only inside the FR-001-mandated verbatim Input quote (fidelity ledger) — kept by design.

## Verification after corrections

- Deterministic re-run after all edits: `pre-analyze-check.py --stage plan` → `decision=pass`, `errors=0`, advisories all `missing-path` (expected for not-yet-created deliverables/fixtures), `fr=29 / sc=11 / clauses=35`; `validate-decision-tensions` → `status=ok`, 3 records, 0 errors/warnings; `validate-requirements` → `status=ok`; `decomposition-check` → proceed; `overlap-check` → 44 overlaps adjudicated in `feature-ref.md`; clause-extract forms all `md-bold-closed` with 35 clauses; registry row 130 `Planned` + `Total Features 124`; `sync-mirrors --check` rc 0. Full captures: `test-evidence/plan-gates.txt`.
- No agent validated a finding it produced: both detection passes were separate fresh-context subagents; the main agent applied corrections and re-measured deterministically (scripts above).

## Anomalies / driver hand-back

- 未发现异常（同作者门槛已按 owner 派发；两名审计子代理与探查子代理均返回完整显式异常行，全部发现已按上述处置关闭或登记为已写证据文件）。
