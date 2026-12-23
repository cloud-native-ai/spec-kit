# U6 merge & post-merge gate — 132-pinning-audit

- Trunk: `master`; pre-merge trunk tip: `aa1e371ae` (131 merged; 132 base `3ee961a17`).
- Merge (in worktree, then fast-forward master): merge commit `7570901a6` — `merge: master (131) into 132-pinning-audit — integrate trunk; resolve features.md (rows 131+132, Total 125), contract.yaml fact registrations and declaration-facts guard union`.
- Conflicts resolved (both sides preserved): `.specify/features.md` (rows 131+132, Total Features 124→125), `shared/declarations/contract.yaml` + mirror (132 four pinning facts + 131 pre-action-structure-review last line), `tests/contract/test_declaration_facts.py` (`POST_131_FACT_KEYS` + `POST_132_FACT_KEYS` union).
- Post-merge gate r1 (`final-failed-merged.txt`, 283 entries): `comm -13 baseline(285)` = 1 new (`tests/contract/test_structure_review_declarations.py::test_contract_yaml_registration_line_is_appended_and_existing_keys_are_untouched` — 131 guard asserted the only contract addition; fixed by `46b95cd82` allowing the four 132 additive keys exactly).
- Post-merge gate r2 (`final-failed-merged-r2.txt`, 282 entries; parallel 280 failed / 11486 passed / 4 skipped + serial 2 failed / 16 passed): `comm -13 baseline(285)` = **new 0**; fixed 3. Verdict: **pass**.
- U6 closure check: `closure-acceptance-check.py --spec-dir ... --repo . --json` → `verdict=accept`, `claimed_status=Ready for Review`, final_path `pass 6 / total 6`, reasons `[]` → `test-evidence/u6-closure-check.json`.
- Master updated: `git merge --ff-only 132-pinning-audit` → master at 132 tip (see state spine for final sha).
- Main repo dirty `.specify/trigger/index.json` untouched (pre-existing; not in merge delta).
