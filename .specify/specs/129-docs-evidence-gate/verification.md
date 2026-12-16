# Verification Log — 129-docs-evidence-gate

# -- Baseline (recorded once, BEFORE any /speckit.implement work changes the tree) --

baseline_commit=ad7785b3d7415c0151057b8d2281424996248c27
baseline_date=2026-12-16
baseline_branch=129-docs-evidence-gate
baseline_tree_clean=clean

# -- /speckit.implement results --

implementation_date=2026-12-16
post_change_commit=523289f8824e93c3b4517776643baec044b8582b

# -- Red-run record (labeled blocks; exactly when the feature claims red-first) --

## Red-run record — tests/contract/test_docs_evidence_gate.py (C-25 guard suite, implement entry red run)
red_run_command=SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py
red_run_exit_code=1
red_run_failing_count=23
red_run_failing_names=tests/contract/test_docs_evidence_gate.py::test_c25a_inline_code_only_marker_produces_no_finding,tests/contract/test_docs_evidence_gate.py::test_c25a_prose_offset_after_earlier_inline_code_marker,tests/contract/test_docs_evidence_gate.py::test_c25b_same_day_before_after_commit_parity,tests/contract/test_docs_evidence_gate.py::test_c25b_untracked_fresh_passes_with_head_baseline,tests/contract/test_docs_evidence_gate.py::test_c25b_untracked_stale_reports_as_of_stale,tests/contract/test_docs_evidence_gate.py::test_c25c_content_pointer_content_sequence,tests/contract/test_docs_evidence_gate.py::test_c25d_allow_special_flows_through_classification,tests/contract/test_docs_evidence_gate.py::test_c25d_fixed_violation_leaves_stale_entry_visible,tests/contract/test_docs_evidence_gate.py::test_c25d_identity_change_is_new_and_old_entry_stale,tests/contract/test_docs_evidence_gate.py::test_c25d_missing_and_malformed_baseline_input_errors,tests/contract/test_docs_evidence_gate.py::test_c25d_new_violation_reported_exit_one,tests/contract/test_docs_evidence_gate.py::test_c25d_update_baseline_initial_freeze,tests/contract/test_docs_evidence_gate.py::test_c25d_update_baseline_lifecycle_note_and_idempotence,tests/contract/test_docs_evidence_gate.py::test_c25d_validate_with_baseline_known_exit_zero,tests/contract/test_docs_evidence_gate.py::test_c25e_gate_then_commit_end_to_end,tests/contract/test_docs_evidence_gate.py::test_c25e_new_out_of_baseline_structure_violation_fails_gate,tests/contract/test_docs_evidence_gate.py::test_c25e_stale_and_malformed_annotation_fail_gate,tests/contract/test_docs_evidence_gate.py::test_c25f_docs_utils_accepts_update_baseline_action,tests/contract/test_docs_evidence_gate.py::test_c25f_docs_utils_help_advertises_baseline_and_note,tests/contract/test_docs_evidence_gate.py::test_c25f_flag_scope_baseline_and_note,tests/contract/test_docs_evidence_gate.py::test_c25g_rule_sentences_owned_by_expression_gates,tests/contract/test_docs_evidence_gate.py::test_c25g_validate_baseline_definition_points_owned_by_docs_utils_side,tests/contract/test_docs_evidence_gate.py::test_c25h_source_and_mirror_shapes_agree
red_run_evidence_path=.specify/specs/129-docs-evidence-gate/test-evidence/red-first-2026-12-16.txt

# -- Success Criteria evaluation (T034 final closure) --

## Success Criteria evaluation (T034)

SC-001_status=pass
SC-001_value=guard class (a) 4/4 passed: inline-code-only markers (single/multi-backtick) produce 0 findings/evidence pass/exit 0; prose markers trigger the existing five rules; backticked source: value parsed intact; prose marker offset resolved after earlier inline-code marker; full guard suite 39/39 passed in feature smoke
SC-001_note=final path: fixture assertions tests/contract/test_docs_evidence_gate.py::test_c25a_*; evidence test-evidence/guard-suite.txt; test-evidence/smoke-2026-12-16.txt; test-evidence/red-first-2026-12-16.txt

SC-002_status=pass
SC-002_value=guard class (b) 5/5 passed: untracked fresh doc passes with HEAD baseline exit 0 (no not-evaluated); stale as-of reports as-of-stale; non-git stays not-evaluated exit 1 (--allow-degraded sole relaxation); unborn HEAD stays not-evaluated; same-day before/after-commit readings identical (exit code, face, findings, degradations)
SC-002_note=final path: fixture faces/findings/degradations/exit codes tests/contract/test_docs_evidence_gate.py::test_c25b_*; evidence test-evidence/guard-suite.txt; test-evidence/us2-untracked.txt

SC-003_status=pass
SC-003_value=guard class (c) 4/4 passed: content commit pass -> pointer-only commit still pass with no as-of-stale -> content-change commit makes old as-of as-of-stale; conservative first-commit / whitespace-only / mixed pointer+content classify as content commits
SC-003_note=final path: commit-sequence readings tests/contract/test_docs_evidence_gate.py::test_c25c_*; evidence test-evidence/guard-suite.txt; test-evidence/us3-pointer-only.txt

SC-004_status=pass
SC-004_value=guard class (d) 9/9 passed: default validate unchanged and ignores baseline files; baseline known exit 0 with full violations preserved; new violation exit 1 listed in baseline.new; identity change counts as new and old entry stale; fixed violation leaves stale visible; missing/malformed baseline exit 2 input error with no success JSON; update-baseline added/removed/retained preserves notes and is idempotent; --allow-special flows through the same classification
SC-004_note=final path: fixture JSON/exit readings tests/contract/test_docs_evidence_gate.py::test_c25d_*; evidence test-evidence/guard-suite.txt; test-evidence/us4-validate-compat.txt

SC-005_status=pass
SC-005_value=guard class (e) 3/3 passed: write -> pre-commit evidence gate exit 0 (untracked doc) -> commit -> same-day rerun readings identical -> pointer-only commit rerun still exit 0; stale or malformed annotation and out-of-baseline structure violation fail the gate non-zero
SC-005_note=final path: end-to-end git fixture tests/contract/test_docs_evidence_gate.py::test_c25e_*; evidence test-evidence/guard-suite.txt; test-evidence/gate-then-commit.txt; notes/quickstart-run.md

SC-006_status=pass
SC-006_value=guard class (f) 8/8 passed; CLI probes: -h/--help zero side effects, --version single-line (doc-consistency-check.py 0.0.22, docs-utils.py 0.0.22), undeclared options including after -- exit 2, --help lists --baseline/--note, --action accepts update-baseline; existing actions/faces/five evidence rule names/verify JSON fields preserved; default validate {"violations": []} rc 0; 13 existing guard modules 298 passed / 18 failed all in baseline-failed.txt with comm -13 empty
SC-006_note=supporting path: CLI contract guard + existing test boundary; evidence test-evidence/cli-compat.txt; test-evidence/existing-guards.txt; test-evidence/guard-suite.txt

SC-007_status=pass
SC-007_value=OSOT scan over 836 owner-surface files: each of four rule-sentence anchors (散文视图 / untracked 基线 / 指针提交 / gate-then-commit) is defined only in shared/workflow/expression-gates.md with zero non-pointer offenders; update-baseline hits only docs-utils.py + engine-invocations.md; validate-baseline.json on docs-utils side + expression-gates pointer line; face set 6 and operator table 16 rows / 16 ids unchanged; guard class (g) 3/3 passed; test_expression_gates_doc.py passed in the existing-module run
SC-007_note=supporting path: definition-point retrieval + operator wiring guard; test_expression_gate_wiring.py carries 2 pre-existing baseline failures (present in baseline-failed.txt, not new); evidence test-evidence/osot-check.txt; test-evidence/guard-suite.txt; test-evidence/existing-guards.txt

SC-008_status=pass
SC-008_value=python3 .specify/scripts/python/sync-mirrors.py --check rc 0 (six pairs byte-identical: templates 23 / skills-external 540 / skills-internal 163 / agents 20 / scripts 140 / shared 140 + six projection ok); four touched source/mirror pairs cmp rc 0; guard class (h) 2/2 passed including identical exit code plus JSON surface when the same fixture runs in source and mirror shape
SC-008_note=supporting path: mirror parity + dual-shape guard; evidence test-evidence/mirror-parity.txt; test-evidence/mirror-dual-shape.txt; test-evidence/guard-suite.txt

SC-009_status=pass
SC-009_value=**Input** payload (376 chars) contains both backlog originals as exact character substrings: quote_374 PASS (161 chars) and quote_391 PASS (193 chars); backtick literal 证据： and all three backticked paths preserved; requirements_modified=no
SC-009_note=supporting path: verbatim check at requirements stage plus implement re-verification T003; evidence test-evidence/verbatim-check.txt; test-evidence/verbatim-check-implement.txt

SC-010_status=partial
SC-010_value=change set 129 = EAS named 22 + spec-subtree evidence class 70 + spec-subtree workflow artifacts 9 + driver slot baseline-failed.txt 1 + framework stage-accounting 27; VIOLATION 0; docs/ + existing specs + history + command templates touched 0; new .py only the guard module; structural invariants hold; writing discipline (bilingual core concepts, input-error prefix, closed-set-claims five elements) verified
SC-010_note=supporting path honest reading: feature-authored product/evidence face fully classified and violation-free; literal containment change_set minus (22 EAS named U named evidence class) = 37 paths on disclosed framework/workflow classes (same disclosed form as 123 SC-007 / 125 SC-009); evidence test-evidence/scope-closure.txt; verification.md § Scope readings
SC-010_blocked_at=2026-12-16 (non-environment; literal allowed set = 22 EAS named U named spec-subtree evidence class (test-evidence/, notes/, coverage-baseline.txt) does not explicitly include framework stage-accounting records, the driver slot baseline-failed.txt, or spec-subtree workflow artifacts (requirements.md/checklists/checkpoints))
SC-010_reduced_measurement=feature-authored product/evidence face (22 EAS named + 70 evidence class) classified; violations 0; forbidden surfaces unchanged (docs/, existing spec dirs, .specify/history/, command templates); zero new daemon/service/linter/second classification data file/new command; structural invariants and writing discipline checks pass
SC-010_reduced_measurement_run=yes
SC-010_why_reduced_insufficient=reduced reading covers only this line authored product and evidence changes; the literal change_set minus allowed_set = 37 paths (27 framework stage-accounting records, 9 spec-tree workflow artifacts, 1 driver slot file) written by existing stage/accounting machinery and carried by driver commits, so literal containment emptiness does not hold for them and the reduced reading cannot substitute
SC-010_unblock=owner revises the requirements/plan/contract allowed-set definition to explicitly include or exclude framework stage-accounting / driver slot / spec-tree workflow artifacts, or a user ruling waives them; then recompute the literal reading

## Smoke record (T034)

smoke_command=bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py
smoke_exit_code=0
smoke_evidence_path=.specify/specs/129-docs-evidence-gate/test-evidence/smoke-2026-12-16.txt

## Joint acceptance (in-scope runtime rows RS-004..RS-007)

RS-004_joint_acceptance=pass（evidence face engine: inline-code prose view / untracked HEAD baseline / pointer-only baseline verified by guard classes (a)(b)(c) — guard-suite.txt）
RS-005_joint_acceptance=pass（docs-utils validate baseline classification / update-baseline lifecycle / CLI contract verified by guard classes (d)(f) — guard-suite.txt, cli-compat.txt）
RS-006_joint_acceptance=pass（expression-gates four rule sentences single owner + operator wiring + structure pointer alignment verified by OSOT scan and test_expression_gates_doc.py — osot-check.txt）
RS-007_joint_acceptance=pass（deterministic guard + end-to-end scenario: red-first 23 failed -> 39/39 green, deterministic, no network, single entry run-tests.sh — guard-suite.txt, smoke-2026-12-16.txt）

## Scope readings

**T032 — scope closure audit (2026-12-16; feature base `3152eaa21`, HEAD `6bdacf373` + untracked evidence)**

- **Command**: `git diff --name-only 3152eaa21..HEAD` union `git status --porcelain` untracked (per-path classification in `.specify/specs/129-docs-evidence-gate/test-evidence/scope-closure.txt`).
- **Change set (capture snapshot)**: 129 paths = EAS named members 22 (of 22 declared, all present) + spec-subtree evidence class 70 (`test-evidence/` / `notes/` / `coverage-baseline.txt`) + spec-subtree workflow artifacts 9 (`requirements.md`, `checklists/` ×2, `checkpoints/` ×6) + driver slot `baseline-failed.txt` 1 + framework stage-accounting 27 (exec-quant 6 / feedback 6 / retention 6 / session 7 / observer instance 2) + **VIOLATION 0**. Later same-class additions in this package (`notes/quickstart-run.md`, `test-evidence/scope-closure.txt`, `test-evidence/smoke-2026-12-16.txt`, `test-evidence/pkg4-gate1.txt`, `test-evidence/pkg4-gate1-failed-names.txt`, `verification.md` readings, `tasks.md` closure marks) stay inside the same classes.
- **Literal containment reading (SC-010)**: literal allowed set `22 EAS named ∪ named spec-subtree evidence class` = 92; `change_set − allowed_set = 37` paths, all disclosed orchestration/framework-produced classes above (same disclosed form as 125 SC-009), none feature-authored outside declared artifact classes; zero path touches `docs/`, existing spec dirs, `.specify/history/`, command templates, or product surfaces outside EAS.
- **Forbidden-surface checks**: `docs/` touched 0; existing spec dirs touched 0; `.specify/history/` touched 0; command templates touched 0; added `.py` files = only the declared guard `tests/contract/test_docs_evidence_gate.py`; new command files 0; `docs/.speckit/validate-baseline.json` not created in this repo; `shared/guidelines/confirmation-gates.md` / `shared/workflow/evidence-step.md` / `shared/guidelines/single-run-evidence.md` / `scripts/python/scan-confirmation-gates.py` / `scripts/python/scan-temp-usage.py` unchanged vs base; network imports 0 in changed scripts/tests; auto-commit calls 0 in changed scripts; removed evidence-annotation lines in `*.md` diff = 2 (the superseded marker rule sentence in owner + mirror replaced per C-17a), zero in `docs/` or existing specs.
- **Structural invariants inside allowed set**: 3 changed `.py` files compile; unresolved placeholders added = 0 in product diff; `shared/workflow/expression-gates.md` heading sequence unchanged (18→18, base subsequence true); `engine-invocations.md` `##` section order preserved (Notes lifecycle → Validate → Audit; `## Validate` title extended with "and the baseline store" + 3 `###` subsections added by T015); key pointers resolve (4 contracts, feature detail, § Validate, expression-gates path pointers, all 22 EAS members exist); four source/mirror pairs byte-identical.
- **Writing discipline**: bilingual core concepts present (散文视图 / prose view; untracked 基线 / untracked baseline; pointer-only commit / 指针提交; gate-then-commit); docs-utils input-error prefix present (`docs-utils: input error:`); SC-010 statement in `requirements.md` carries the closed-set-claims five elements (baseline `3152eaa21`; comparison unit = plan-declared artifact classes; allowed-delta source = EAS named members mapped/guarded ∪ spec-subtree evidence class; complement assertion + structural invariants; undefined aggregate terms cleared).
- **Evidence**: `.specify/specs/129-docs-evidence-gate/test-evidence/scope-closure.txt` (full per-path classification).

## Completion Gate readings

**T035 — Completion Gate final re-validation (2026-12-16; check commands from `tasks.md` § Completion Gate; run after T025–T034 closed and T035 marked)**

### GATE-1 — related guard suite zero NEW failures vs recorded baseline

Command:
`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py tests/contract/test_doc_consistency_checker.py tests/contract/test_docs_utils_cli.py tests/unit/test_doc_consistency_rules.py tests/contract/test_expression_gates_doc.py tests/contract/test_expression_gate_wiring.py tests/integration/test_expression_line_pilot.py tests/unit/test_docs_utils_obligation.py tests/integration/test_docs_command_scenarios.py tests/unit/test_sanitize_checks_refs.py tests/contract/test_expression_compatibility.py tests/contract/test_isomorphism_map.py tests/contract/test_expression_faces.py tests/contract/test_harness_triple_structure.py --names-out .specify/specs/129-docs-evidence-gate/test-evidence/pkg4-gate1-failed-names.txt`

Reading:
- pytest: `18 failed, 337 passed, 384 warnings`, exit code 1 (all 18 failures are pre-existing baseline names); guard module 39/39 passed within the run.
- names-out: 18 entries; `LC_ALL=C sort` on both sides + `LC_ALL=C comm -13 baseline-failed.txt current` → 0 lines; membership sanity `failed_names_outside_baseline=0`, `failed_names_in_baseline=18`.
- raw capture: `test-evidence/pkg4-gate1.txt`; names-out: `test-evidence/pkg4-gate1-failed-names.txt`.
- Verdict: **PASS** — zero NEW failures vs implement-entry frozen baseline (`baseline-failed.txt`, 285 names).

### GATE-2 — mirror obligations byte-identical

Command: `python3 scripts/python/sync-mirrors.py --check` + `cmp` per touched pair.
Reading: `--check` rc 0 — six pairs byte-identical (templates 23 / skills-external 540 / skills-internal 163 / agents 20 / scripts 140 / shared 140) and six projection checks ok (bash-version-guard x3, python-version-bridge x3); `cmp` rc 0 for all four touched source/mirror pairs (`doc-consistency-check.py`, `docs-utils.py`, `expression-gates.md`, `engine-invocations.md`). No NEW drift against the T001 pre-edit baseline (rc 0).
- Verdict: **PASS**.

### GATE-3 — no open/claimed task rows

Command: `grep -cE '^- \[[ >]\]' .specify/specs/129-docs-evidence-gate/tasks.md`
Reading: `0` (all 35 task rows are `[X]`; 0 open, 0 in-progress).
- Verdict: **PASS**.

### GATE-4 — every final-path SC is pass and the smoke record is present

- Reading: final-path criteria SC-001…SC-005 are all `status=pass` (5/5); supporting criteria SC-006…SC-009 `pass` and SC-010 `partial` with complete five-field ladder; the smoke record carries exactly one `smoke_command` (bash scripts/bash/run-tests.sh tests/contract/test_docs_evidence_gate.py), one `smoke_exit_code` (0), one `smoke_evidence_path` (.specify/specs/129-docs-evidence-gate/test-evidence/smoke-2026-12-16.txt) and the evidence file exists and is non-empty (39 passed, exit 0 raw capture).
- Verdict: **PASS**.

### GATE-5 — red-run record complete and valid

- Reading (A): awk block scan exits 0 — one `## Red-run record — tests/contract/test_docs_evidence_gate.py (C-25 guard suite, implement entry red run)` block, each of the five keys once, no key outside a labeled block.
- Reading (B): exit_code key count 1 equals numeric-nonzero count 1 (`1`).
- Reading (C): failing_count key count 1 equals numeric-positive count 1 (`23`).
- Reading (D): every evidence_path value resolves to an existing non-empty file (`test-evidence/red-first-2026-12-16.txt`).
- Reading (E): command key count 1 equals non-empty count 1.
- RUN→READ: `red_run_failing_count=23` matches `red_run_failing_names` entries 23 (unique 23, sorted); the label exists and covers the same test set `tests/contract/test_docs_evidence_gate.py` (C-25 guard suite, implement-entry red run, `test-evidence/red-first-2026-12-16.txt`).
- Verdict: **PASS**.

## Recorded bounds（记录式硬门；115 规则）

HARD_GATE_BASE_SHA=3152eaa216f281b881e5df14ca68180fac3e142c
HARD_GATE_END_SHA=55800a7c2248a2c710829ea0065e87e9069f266b
`base` 取本线 feature base `3152eaa21`（具名偏差：非 `1a4f85e7b^`=`c1a77f060`，同 125 先例披露——`1a4f85e7b` 的第一父为 observer 实例提交 `c1a77f060`，其第一父即本线 feature base `3152eaa21`）。`end` 行由实现阶段在收尾提交中写入**收尾前的候选树**（即 `CLOSURE_READING_COMMIT`），由驱动 U4 在收尾提交落账后重写为该收尾提交本身并在 `base..end` 上复跑 `tests/contract/test_closure_hard_gate.py`（owner：`skills/external/sdd-loop-driver/references/stage-prompts.md` § 阶段增补读数（115）(6)）。被测树的读数身份见 `test-evidence/stage-evidence-index.md`。
