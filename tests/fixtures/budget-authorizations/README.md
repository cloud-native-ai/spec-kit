# budget-authorizations fixtures (Feature 119, US4 / FR-014)

Consumed by `tests/unit/test_audit_budget_authorizations.py` (T022). Each file is a
minimal line state spine carrying one `<!-- test-budget:begin/end -->` fence; the
test points `audit-test-budget.py --spine` at it.

| Case | Expected audit verdict |
|------|------------------------|
| `two-grants.md` | two `kind: authorizations` lines, strict increasing `seq`, different `scope`/`slots`; the audit judges ledger rows by the latest grant (C-401, C-402, C-406). |
| `malformed-members.md` | members missing `date` / `scope` / non-empty `scope.selection` / `slots` / `source`, plus duplicate `seq`, descending `seq` and an out-of-set slot value; every member is named `authorization seq N: <problem>` (C-403). |
| `legacy-only.md` | an execution row carrying `test_budget_after_baseline`, no authorizations; read as one implicit grant, legacy verdict unchanged, `implicit` in the summary (C-404). |
| `coexistence-no-marker.md` | legacy field beside authorizations without the `legacy` / `derived_from_seq` marker; named violation (C-405). |
| `outside-latest-grant.md` | an execution row whose slot is not in the latest grant; row and latest seq named (C-406). |