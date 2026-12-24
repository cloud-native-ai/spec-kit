# verify-implement-pkg2 — 126-analyze-report-persistence (T012–T023)

- **Role**: fresh-context independent verifier (leaf; read-only on artifacts/code; no driver dispatch, no state-spine write; not the pkg2 executor)
- **Date**: 2026-12-23 (UTC)
- **Workdir**: `.specify/.tmp/sdd-loop/worktrees/126-analyze-report-persistence`
- **Verified HEAD**: `ca3132602` (pkg2 chain: `920bc41b9` / `22c7300b0` / `63582c940` / `03fc09c34` / `ca3132602`; base `3152eaa21`; pkg1 end `9b13a38a2`)
- **Concurrency reading**: requested=24 / effective=1 / effective_reason=single-unit
- **Verdict JSON**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/126-analyze-report-persistence/wp/126-analyze-report-persistence-verify-implement-pkg2.verdict.json`
- **Result**: **fail** — 12 checks: 11 pass / 1 fail (T013). One contract-literal deviation found in the checker; all other tasks, residue, discipline, and parity checks pass.
- **Anomalies**: see §4.

## 1. Per-task verification (T012–T023)

### T012 — pass (C-16 / C-17 / C-18)
- Owner page `shared/definitions/analyze-report-definitions.md:138-151` §12 implements digest schema (`{"schema_version": 1, "round": <NN>, "entries": {...}}`, keyed by stable ID in ledger ID space), locus grammar pointer (§7), after_text line-terminator stripped + whitespace verbatim, lowercase-hex SHA-256 of UTF-8 after_text (contradiction → stale), closed four-state verdicts (`match`/`stale`/`missing-digest`/`invalid`), missing → `missing-digest`, structurally invalid (incl. extra key) → `invalid`, file/range/text/sha mismatch → `stale`, all-true → `match`, only `match` closure evidence, authority verbatim comparison + re-anchor + no-authority `unverified` + first-authority rules; §10:112-118 carries cross-round authority/unverified/R-01 marker/disjoint delta.
- Mirror `cmp` rc=0.
- Independent guard rerun: 39/39 passed serial (17.84s), including `test_c16_c17_digest_schema_and_match`, `test_c18_digest_stale_variants`, `test_c18_digest_missing_and_invalid_entries`, `test_c11_c18_no_authority_branch_unverified_and_first_authority`, `test_c11_c18_authority_verbatim_stale_and_reanchor`.

### T013 — **fail** (C-19 / C-20)
- **C-19 pass**: independent CLI probes — `-h` == `--help` rc=0 with `usage`/`options`/`side-effects`/`exit-codes`; `--version` single line `analyze-report-check.py 0.0.22` rc=0; unknown option rc=2; `--spec-dir` required; defaults/exit 0/1/2 verified by `test_c19_checker_defaults_and_input_errors`; scoped `script-interface-check.py --files scripts/python/analyze-report-check.py,.specify/scripts/python/analyze-report-check.py` rc=0 (`candidates=2 applicable=2 violations=0`, basis `marker-fired`, projected byte-identical); stdlib, read-only, no network (no writes; snapshot guard test passes).
- **C-20 defect**: `scripts/python/analyze-report-check.py:636-646` (`_validate_digest`, `marker == "supplied"` + prior authoritative round branch) sets `verdict = "invalid"` via `if entry != auth_entry:` even when `entry is None` (missing entry). Independent probe fixture: round-01 `I-01` fixed+match (authority 1); round-02 `I-01` carried fixed, `digest.json` `entries: {}` (missing I-01), `digest_provenance: {"I-01": "supplied"}`, `digest_authority: {"I-01": 1}` → checker `rc=1`, `digest_verdicts.I-01 = {"verdict":"invalid","closure_evidence":false,"marker":"supplied"}`, errors `[fixed-not-closed]`.
- Contract/owner requirement: C-18:13 and C-20:15 plus owner §12:145-146 (and `data-model.md:126`, `invalid = 条目存在但结构无效`) assign missing entry → `missing-digest`; `invalid` is only for an existing structurally-invalid entry. The same missing entry under `marker == "carried-authoritative"` at :660-664 correctly yields `missing-digest`, so the label is internally inconsistent.
- Minimal fix direction (not applied): in `_validate_digest`, override to `invalid` only when `entry is not None and entry != auth_entry`; leave raw `missing-digest` when `entry is None`. Add a guard fixture (carried fixed + prior authority + missing entry → `missing-digest`), then regenerate `.specify/scripts/python/analyze-report-check.py` via `sync-mirrors.py --write --only scripts`.
- Non-blocking aspects: `rc=1`, `closure_evidence=false`, delta `carried_over` are already correct; the defect is the closed-vocabulary verdict label plus guard coverage gap.

### T014 — pass (verify task; FR-012/FR-013/FR-021)
- `test-evidence/us3-guard-run.txt` records the 7-node command and 7 passed rc=0.
- Independent full guard module rerun via unique runner: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --serial tests/contract/test_analyze_report_persistence.py -q` → **39 passed in 17.84s** (includes four-state fixtures, exit 0/1/2 probes, `--help/--version`/unknown option).
- Note: the US3 subset does not exercise the T013 branch above; the implementation defect is recorded under T013.

### T015 — pass (C-21)
- Owner page self-declares 12 owned surfaces, bilingual core concepts and adjacent-owner pointer table (`:1-40`); §1-§12 complete; no banned cross-file scan markers (grep + `test_decision_batch_contract.py` 10 passed).
- `shared/definitions/framework-map.md:63` Feature specs row carries additive `analyze-reports/` directory-kind registration pointer (mirror `cmp` rc=0; existing row rules untouched).
- Independent FR-014 mechanical predicate recomputation: tracked_md=8078; raw hits=8 (all inside excluded surfaces `.specify/`, `tests/` etc.); filtered hits=`['shared/definitions/analyze-report-definitions.md']` count=1; exclusion list effective.
- Guard `test_fr020_e_owner_single_definition_point` + `test_structure_framework_map_and_pinned_literals` pass in 39/39.

### T016 — pass (C-22)
- Source consumer diffs are pointer-only: `skills/internal/analyze-artifacts/SKILL.md:34-38` (findings JSONL → `<spec-dir>/analyze-reports/round-<NN>/findings.jsonl` + owner §3), `:194-198` persistence output pointer; `references/validation-and-report.md:76-79` persisted `report.md` pointer; `templates/commands/analyze.md:54-55` persisted Outputs + owner pointer; `docs/reference/commands/analyze.md:74` aligned read-only wording while preserving `**Readers**` (:3) and `**Reading scenario**` (:4).
- Pinned literals verified by direct grep: SKILL.md `strictly read-only on artifacts`=1, `wrap-up engine entries`=1; templates/commands/analyze.md `read-only **on artifacts**`=1, `Wrap-up bookkeeping entries`=1, `no artifact writes`=1, `sanctioned bookkeeping exception`=1, `no file writes`=0. No added rule table/vocab/field enumeration.

### T017 — pass (C-23)
- Only the two named read-only sentences changed: SKILL.md:21-25 sanctioned exception sentence and validation-and-report.md §6 :76-79 (old `No file writes.` replaced by persisted report pointer + read-only note + owner §2/§3/§5); method text untouched.
- Related read-only guards `test_validation_carrier_contract.py` + `test_objective_analysis_gate.py` pass (combined related-guard rerun: 1226 passed, 11 failures all in `baseline-failed.txt`, zero NEW).
- Disclosed guard corrections in `test_structure_framework_map_and_pinned_literals` preserve the phrase set (3 of 8 tokens wrap across lines in the source, so raw substring is false / whitespace-normalized lowercase true) and preserve the features.md row-count equality (only bold-tolerant header regex).

### T018 — pass (verify task; FR-014/FR-015)
- `test-evidence/us4-guard-run.txt` 7-node subset 7 passed rc=0 + deterministic readings.
- Independent rerun: full guard module 39 passed; related guards pass; 8 protected guard files untouched vs `3152eaa21` (`git diff --quiet` rc=0); owner page tracked in git index (`git ls-files --error-unmatch` rc=0); definition-point count=1 recomputed.
- L-01 (`git ls-files` index prerequisite) noted in evidence and asserted in guard (`:1612-1615`).

### T019 — pass (FR-016)
- `skills/internal/analyze-artifacts/SKILL.md:114` and `templates/commands/analyze.md:54` use `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir <spec-dir>` (read-only, no `--freeze`).
- `tests/contract/test_clause_coverage.py` untouched vs `3152eaa21`; node `test_c5_analyze_skill_runs_the_accountant_as_a_fixed_read_only_step` rerun → 1 passed.

### T020 — pass (C-24)
- 7 analyze faces: stale `--spec <spec-dir>` = 0 in all 7; fixed `--spec-dir <spec-dir>` = 1 in each (source skill, mirror, template, 4 per-tool copies).
- Engine contrast: `--spec-dir` rc=0; `--spec` rc=2 `error: unrecognized option: --spec`.
- Generators: `sync-mirrors.py --check` rc=0; `regen-command-copies.py --check` rc=0.
- Guard nodes `test_fr020_d_coverage_command_form_and_stale_count_zero` + `test_structure_mirrors_and_command_copies_clean` pass in 39/39. `test_clause_coverage.py` full-file failure `test_c5_gate_budget_is_unchanged_by_the_owner_document` is a baseline-failed.txt name (pre-existing in `e2-baseline-run.txt`).

### T021 — pass (C-25)
- `skills/external/sdd-loop-driver/references/stage-prompts.md:92` points analyze U4 product verification to latest `<spec-dir>/analyze-reports/round-<NN>/` persisted `report.md` + `findings.jsonl` (owner §1/§2/§3 pointer), stage-log supplement-only, read-only on analysis artifacts + sanctioned write-surface pointer (owner §5), no ledger schema restatement.
- `references/dispatch-recipes.md:199` analyze gate points at latest persisted report/ledger and removes log-only wording; diff touches only :199, so incremental re-check payload section lines 36-48 (incl. `touched-loci` / `reused-domain`) is preserved.
- Guard `test_structure_driver_pointer_and_docs_alignment` passes in 39/39.

### T022 — pass (C-26)
- Independent rerun: `sync-mirrors.py --check` rc=0; `regen-command-copies.py --check` rc=0; `cmp` rc=0 for all 7 source/mirror pairs.
- Four per-tool analyze copies: owner pointer=1, fixed coverage form=1 each; match generator output (`regen --check` rc=0).
- Fresh init: guard `test_fr020_e_fresh_init_distribution` passed (in 39/39) and independent probe (`PYTHONPATH=src ... init --here --ai qoder --script sh --no-git`) rc=0 delivered owner page, checker mirror, analyze SKILL.md, `.qoder/commands/speckit.analyze.md` (pointer=1, fixed form=1, generated from updated template), driver `stage-prompts.md`/`dispatch-recipes.md`.
- `test-evidence/mirror-parity.txt` and `distribution-check.txt` present and consistent with rerun.

### T023 — pass (C-27)
- Live `.specify/` copies synced (`cmp` rc=0 on 7 pairs + generators rc=0); `docs/reference/commands/analyze.md:74` aligned with owner while preserving `**Readers**`/`**Reading scenario**`; `does not modify any files` absent (guard `test_structure_driver_pointer_and_docs_alignment` passed).
- Existing spec dirs (125 and earlier) untouched: 0 changed paths vs `3152eaa21` outside 126 spec dir and 0 porcelain paths outside it. `test-evidence/live-sync.txt` present; its 5-node guard subset passes inside 39/39.

## 2. Residue verification (analyze merged-report / repair-r2)
- **R-03 closed**: `contracts/guard-and-boundary.contract.md:16` C-33 class ③ now includes close-out receipt writer (`shared/workflow/artifact-commit-step.md` § The receipt); `requirements.md:365` SC-009 mirrors the provenance.
- **R-04 closed**: `contracts/ledger-records.contract.md:15` C-11 says first (`first`) authority + current authority = latest re-anchor superseding old authority (see C-18); `requirements.md:247` FR-009 mirrors first/current authority wording.
- **R-05 closed**: C-10 adds cross-reference `声明 fixed ≠ 计入 fixed/Resolved` for missing-digest/no-authority branch; C-11 no-entry branch cross-references C-10/C-18; FR-009 mirrors.
- **L-01**: US4 evidence documents `git ls-files` index prerequisite; guard `test_fr020_e_owner_single_definition_point` asserts owner page tracked presence with explicit residue L-01 message; owner page tracked in index.
- **US4 definition-point predicate = 1 + exclusion effective**: independently recomputed (8078 tracked .md; raw hits 8 inside excluded surfaces; filtered hit set = owner only).
- **US5 coverage `--spec` exit2**: independently confirmed `--spec` rc=2 `error: unrecognized option: --spec`; `--spec-dir` rc=0.
- **US6 mirror/per-tool/init parity**: independently confirmed by generator checks, 7 `cmp` pairs, 4 per-tool copies, fresh init probe.
- **R-01/R-02** closed in pkg1; **R-06** dated record left as-is (disclosed). **PLAN-EDIT** touched only C-33 provenance parenthetical + C-10/C-11 cross-references and FR-009/SC-009 wording (classification minor); clause extraction 33 continuous, `validate-tasks` PASS 0/0 green_claims=33, `validate-requirements` ok 0/0, coverage accounting status ok (claimed 33, FR 23/23, uncovered-beyond-baseline 0).

## 3. Deterministic gates and discipline
- `python3 scripts/python/clause_extract.py .specify/specs/126-analyze-report-persistence/contracts/*.md` → 5 files, 33 clauses continuous, rc=0.
- `python3 scripts/python/validate-tasks.py ... --json` → PASS errors=0 warnings=0 green_claims=33, rc=0.
- `python3 scripts/python/validate-requirements.py ...` → status ok 0/0, rc=0.
- `account-clause-coverage.py --spec-dir .specify/specs/126-analyze-report-persistence` → status ok, claimed 33, FR 23/23, uncovered beyond baseline 0, rc=0.
- `sync-mirrors.py --check` rc=0; `regen-command-copies.py --check` rc=0; 7 `cmp` pairs rc=0.
- Scoped script-interface: `script-interface-check.py --files scripts/python/analyze-report-check.py,.specify/scripts/python/analyze-report-check.py` rc=0 (`candidates=2 applicable=2 exempt=2 violations=0`; JSON candidates basis `marker-fired`, projected byte-identical, zero side effect); no rogue branch/spec (single local ref `refs/heads/126-analyze-report-persistence`; no remote/upstream config).
- Worktree hygiene: tracked-clean (`git status --porcelain` only untracked `.specify/specs/126-analyze-report-persistence/test-evidence/verify-implement-pkg1.md`, the pkg1 verifier's mandated output; no tracked modifications). All probe scratch removed.
- Commits: pkg2 commits each touch explicit path sets only (verified `git show --name-status`): US3 owner/tasks/evidence; US4 owner+mirrors+framework-map+consumer+contract/requirements/tasks+guard correction+evidence; US5 7 analyze faces+mirror+evidence+tasks; US6 driver source+mirror+parity/init/live-sync evidence+tasks; final gates/implement log. No mass-add/unrelated path; no push.
- Protected guard files (`test_clause_coverage`, `test_expression_compatibility`, `test_sdd_loop_driver_wrapup_accounting`, `test_validation_carrier_contract`, `test_objective_analysis_gate`, `test_confirmation_gates_sweep`, `test_decision_governance_contracts`, `test_registry_completeness`) unchanged vs `3152eaa21`.
- Related guard rerun (9 files, serial): 1226 passed, 11 failed; all 11 failure names present in `baseline-failed.txt` (`e2-baseline-run.txt` confirms pre-existing), zero NEW failures. Red-first T004 is pkg1 scope; `red-run-pkg1.txt` verified: 37 failed / 2 passed, all failures missing-subject assertions (23 checker-missing, 13 owner-missing, 1 fixed-form-missing), no import/regex/fixture errors.
- `test_decision_batch_contract.py` 10 passed (owner page banned-marker scan clean).

## 4. Anomalies / findings
- **ANOMALY (T013 fail)**: `scripts/python/analyze-report-check.py:636-646` returns digest verdict `invalid` instead of `missing-digest` for a carried `disposition: "fixed"` ledger row when a prior authoritative round exists, `digest_provenance` marker is `supplied`, and `digest.json` `entries` lacks the ID. C-18:13 / C-20:15 and owner §12:145-146 require `missing-digest` (`invalid` only for an existing structurally-invalid entry; `data-model.md:126` agrees). Independent probe: round-01 authority=1, round-02 carried fixed + missing entry + marker supplied → rc=1, verdict=`invalid`, closure=false, errors=[fixed-not-closed]. Minimal repair direction stated under T013; verifier did not modify code/artifacts.
- No execution-discipline anomalies found (no push, no tracked dirty state, no illegal mirror/copy hand-edit, no rogue branch/spec, existing specs untouched).

