# clause-form-gate fixtures (Feature 119, US1 / FR-001)

Consumed by `tests/unit/test_pre_analyze_clause_form.py` (T005). Each case is a
minimal contract file; the test copies it into a temporary spec dir's `contracts/`
and runs `pre-analyze-check.py --stage plan|tasks`.

| Case | Seeded finding |
|------|----------------|
| `md-none.contract.md` | one `clause-form` advisory: form `md-none`, zero extractable clauses, no legacy prefix (C-102). |
| `legacy-namespace.contract.md` | one `clause-form` advisory: form reads `md-none` while a legacy `[A-Z]{2,4}-\d{2}` clause marker is present — named as a namespace read gap with the observed prefix and the `REC-080-03` / `§ 6.6` pointers, never as "no clause form" (C-107). |
| `clean.contract.md` | silence: canonical bold-closed `C-` clause form, at least one extractable clause (C-108). |