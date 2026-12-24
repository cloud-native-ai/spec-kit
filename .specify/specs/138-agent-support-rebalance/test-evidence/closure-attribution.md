# Closure attribution — Feature 138-agent-support-rebalance (2026-12-24)

## Source readings

- Full closure output (first closure run): `test-evidence/closure-suite.txt`
- New-failure list (closure 291 failed vs baseline 286 failed → 7 new): `test-evidence/closure-new-failures.txt`
- Baseline (286 names): `baseline-failed.txt`

## New-failure attribution (7)

| # | Test node | Attribution | Disposition |
|---|-----------|-------------|-------------|
| 1 | `tests/contract/test_closed_set_claims.py::test_shipped_surfaces_stay_project_neutral` | 138-caused deterministic: `templates/instructions-template.md` line 298 carried `src/specify_cli/__init__.py`, tripping the shipped-surface forbidden token `specify_cli`. | Fixed in closure-repair (template sentence made project-neutral; `.specify/templates/instructions-template.md` mirror synced via `sync-mirrors.py --write`). |
| 2 | `tests/contract/test_mieb_owner.py::test_boundary_owner_and_read_only_engine_bytes_match_the_t001_baseline` | 138-caused deterministic: 138 intentionally updated supported instruction aliases in `shared/definitions/prompt-adherence-definitions.md` (sha256 `7709fc65…` → `3e74fa66c0f5fad02e349ec237b53b41a24115f084dd5bdc854c2b281ebb64af`); the T001 baseline pin was stale. | Fixed in closure-repair (re-pin with date-and-reason comment; guard structure/other pins untouched). |
| 3 | `tests/contract/test_pin_audit_owner.py::test_c23_109_carriers_match_the_t001_byte_baseline` | 138-caused deterministic: same `shared/definitions/prompt-adherence-definitions.md` deliberate change (`7709fc65…` → `3e74fa66…`). | Fixed in closure-repair (re-pin with date-and-reason comment). |
| 4 | `tests/contract/test_self_explanatory_distribution.py::test_c26_specify_init_distributes_the_three_documents` | 138-caused deterministic: the test passed the removed key `--ai claude`; `specify init` now aborts rc 1 with “was removed. Supported assistants: codex, qodercli, deepseek-harness, hermes, qoder, qoder-ide”. | Fixed in closure-repair (`--ai qodercli`, closest supported CLI semantics; assertion intent unchanged — three distributed documents present/non-empty). |
| 5 | `tests/contract/test_skill_delegation_owner_contract.py::test_existing_owner_docs_untouched_and_no_second_definition` | 138-caused deterministic: 138 intentionally updated render-mode / supported CLI examples in `shared/definitions/agent-definitions.md` (sha256 `d45dcdba…` → `efa8c9e3b44faef25fc57a461c12a10e65e0131b2d32fba9f669c2ec79c67e64`); read-only owner pin was stale. | Fixed in closure-repair (re-pin with date-and-reason comment; later token/owner assertions still green). |
| 6 | `tests/contract/test_structure_review_owner.py::test_ambient_instructions_surfaces_are_byte_identical_with_h2_and_budget_pins` | 138-caused deterministic: 138 intentionally changed the ambient instructions surfaces (`.specify/instructions.md`, `templates/instructions-template.md`, plus mirror sync); old `AMBIENT_BASELINE_SHA=b52a406…` was the post-merge baseline before 138. | Fixed in closure-repair (two-commit pin advance: commit 1 lands final ambient bytes → `R1`; commit 2 sets `AMBIENT_BASELINE_SHA=R1`; H2 45/44 and budget 45056 unchanged). |
| 7 | `tests/unit/test_status_digest_unit.py::test_c43_two_renders_over_one_registry_are_byte_identical` | Flaky, not 138-caused: in the full closure run the two renders crossed a wall-clock second boundary — first render `age_seconds=4172852` vs second `4172853` (all entries +1s; `generated_at` is popped by the test). Driver isolation rerun: 12/12 pass; independent isolation rerun in closure-repair: 1/1 pass (`run-tests.sh ... --serial`, 0.16s); `tests/unit/test_status_digest_unit.py` and the status-digest engine are unchanged vs feature base `9c5b6398…` (`git diff --name-only` empty). | Not fixed — recorded as flaky attribution (cross-second `age_seconds` race); not a 138 regression. |

## Summary

- Deterministic 138-caused new failures: 6 → all repaired in closure-repair (items 1–6).
- Flaky non-138 failure: 1 → attributed, not fixed (item 7).
- Post-repair targeted gates: see `test-evidence/closure-repair-gates.txt`; `comm -13 baseline-failed.txt` new failures = 0.

## Post-repair in-slot rerun history (authoritative chain)

| run | tree | failed entries | new vs baseline(286) | fixed | notes |
|-----|------|---------------:|----------------------|------:|-------|
| closure first run | `1c3b6e202` (pre-repair) | 291 | 7 | 0 | 6 deterministic 138-caused (items 1–6) + 1 flaky (item 7); `test-evidence/closure-suite.txt` |
| closure-repair r1 | `bf3b737b9` | 286 | 2 | 0 | `test_path_time_positioning_wiring.py` two tests: template hash pin stale after neutrality wording fix; `test-evidence/closure-suite-rerun-1.txt` |
| closure-repair r2 | `5fb7285aa` | 285 | 1 | 2 | C-43 flake recurrence (item 7) under full parallel load; `test-evidence/closure-suite-rerun-2.txt` |
| closure in-slot rerun #3 | `5fb7285aa` | **284** | **0** | **2** | **authoritative**: `comm -13` empty; final-failed sha256 `8c4a3d82cd55887b17ccd5641f6b3b54e09877c0716ded80b77812978e7fe4d1`; `test-evidence/closure-suite-rerun.txt` |

- Fixed baseline failures (now passing): `tests/contract/test_carrier_and_settlement.py::test_additive_fields_ignored_by_engine`, `::test_completion_path_identical_on_both_channels`.
- Closure-repair r1 commits: `de8684e56` + `bf3b737b9`; closure-repair r2 commit: `5fb7285aa`; U6 closure check: `test-evidence/u6-closure-check.json` (`verdict=accept`, claimed `Ready for Review`, final_path 7/7).
