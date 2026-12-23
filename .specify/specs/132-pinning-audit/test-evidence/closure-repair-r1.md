# Closure repair r1 — 132-pinning-audit

Trigger: closure slot (E2, `final-failed.txt`, 285 entries) name-level diff vs baseline showed **3 new failures** (fixed 3):
- `tests/contract/test_humanize_command_surface.py::test_wc13_stage_class_pin_remeasured`
- `tests/contract/test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[implement]`
- `tests/contract/test_stage_class_wiring.py::test_stripping_the_card_restores_the_baseline_bytes[plan]`

Root cause: pkg4 legitimately added one authored Pinning pointer bullet in `templates/commands/plan.md` and `implement.md` (inside `## Skill Delegation`, outside the 077 wiring card; contracts/wiring-and-distribution C-28/C-29). `test_stage_class_wiring.BASELINE_SHA256` pins the 077-card-stripped bytes; per the module's documented legitimate-edit path those rows must be re-measured when a template legitimately moves outside the card.

Fix (test pin re-measured with the module's own `strip_wiring` + `_sha256_text`, assertions unchanged):
- plan: `744560506c3e…` -> `2e760ce96b195d4e85a1797f2a1cf8ec39c900ac90e4e7ef3679664e031ebc01`
- implement: `31d3f77de2ed…` -> `279da3b6a3401bc55b1aa90fa9906b239b0ffd27a5ff5fa3fbecc2d360d6584e`
- dated reason comment added in `test_stage_class_wiring.py` (2026-12-18, Feature 132).

Readings:
- targeted (2 modules): 169 passed / 3 failed (3 failures all baseline members: `test_c06_registry_rows_resolve`, `test_wc11_feature_row_name_description`, `test_wc10_feature_062_status_held`) — `test-evidence/closure-repair-targeted.txt`
- closure in-slot-rerun: `final-failed-r2.txt` 282 entries; `comm -13 baseline(285) final-failed-r2(282)` → new 0 / fixed 3 — `test-evidence/closure-suite-r2.txt`, `closure-new-failures-r2.txt`, `closure-fixed-r2.txt`
- repair commit: `5e7e36481`
