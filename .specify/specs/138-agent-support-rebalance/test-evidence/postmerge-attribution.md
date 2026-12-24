# Post-merge gate attribution — 138-agent-support-rebalance

- Integration tree: clean detached worktree at master `c46377d50` (local master fast-forwarded from `9c5b6398f` to 138 branch head; branch commits included; pre-existing dirty main worktree preserved untouched).
- Baseline: `baseline-failed.txt` 286 names (`5fcf23e9…`).

## Runs

| run | command | failed entries | new vs baseline | fixed | attribution |
|-----|---------|---------------:|-----------------|------:|-------------|
| post-merge #1 | `run-tests.sh --full --names-out final-failed-merged.txt` | 285 | 1 | 2 | `test_context_management_readonly.py::test_containment_claims_are_decidable` — env race `.pytest_cache` created mid-scan; isolated 1 passed (1.79s); non-138 |
| post-merge #2 (authoritative) | `run-tests.sh --full --names-out final-failed-merged.txt -p no:cacheprovider` | 285 | 1 | 2 | `test_tech_agnostic_exception_contract.py::test_c201_owner_section_exists_as_single_definition_point_and_mirror_matches` — env race transient `templates/sync-only-probe.md` created/removed by concurrent test; isolated 1 passed (0.23s); non-138 |

- Fixed (now passing): `tests/contract/test_carrier_and_settlement.py::test_additive_fields_ignored_by_engine`, `::test_completion_path_identical_on_both_channels`.
- Feature-caused new failures: **0**; raw new failures: 1 per run (2 distinct env/test-order flakes), both isolated pass and both outside 138 delta.
- Verdict: **PASS with attribution** (137/127 precedent for parallel full-suite env races).
- Evidence: `postmerge-full-run.txt` (run #2), `postmerge-full-run-1.txt` (run #1), `final-failed-merged.txt` / `final-failed-merged-1.txt`, `postmerge-new-failures*.txt`, `postmerge-fixed*.txt`, `postmerge-isolation.txt`.
