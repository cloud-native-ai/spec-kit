# pkg3-r2 correction record — T017–T029 closure (2026-12-18)

## attempt 1 breakpoint (ANOMALY)

pkg3 attempt 1 (`implement-pkg3`) returned `ANOMALY`: three pkg1 guard tests in
`tests/contract/test_pin_audit_engine.py` reuse the default placeholder theme
`theme text` on independent declarations while asserting zero findings and exit 0.
Under the authoritative contracts this is a fixture defect, not an engine defect:

- C-05 / C-06: group by identity (owner target when present, else verbatim theme);
  a verbatim-theme group with >= 2 pin sites and no emphasis declaration emits
  `undeclared-duplicate`;
- C-07: the same verbatim theme group with >= 2 distinct authority values (owner
  target or absence) emits `second-owner`;
- C-13: finding anchoring/emission surface (unchanged).

Attempt 1 did not modify the test file, did not commit, and did not tick T017–T029.

## driver correction authorization

The orchestrating driver ruled this a correction class: contracts/requirements are
authoritative (FR-007 parity with ai-harness; C-05/C-06/C-07/C-13 explicitly group
by verbatim `theme`). Minimal fixture theme correction to the three tests was
authorized, with no change to any assertion text, expected value, exit code or
contract semantics.

## fixture corrections (before → after)

File: `tests/contract/test_pin_audit_engine.py` (only `theme` keyword arguments
added to existing `_declare(...)` calls; all assertions untouched)

1. `test_c09_templates_and_shared_carriers_read_not_evaluable`
   - before (`:1228`): `_declare(ws, "templates/doc.md", "Rule")`
   - after  (`:1228`): `_declare(ws, "templates/doc.md", "Rule", extra={"theme": "templates doc theme"})`
   - before (`:1229`): `_declare(ws, "shared/doc.md", "Rule")`
   - after  (`:1229`): `_declare(ws, "shared/doc.md", "Rule", extra={"theme": "shared doc theme"})`

2. `test_c15_sorting_repo_relative_paths_and_two_runs_byte_identical`
   - before (`:428`): `_declare(ws, "skills/z/Z.md", "Rule")`
     → after: `_declare(ws, "skills/z/Z.md", "Rule", extra={"theme": "z theme"})`
   - before (`:429`): `_declare(ws, "skills/a/A.md", "Rule")`
     → after: `_declare(ws, "skills/a/A.md", "Rule", extra={"theme": "a theme"})`
   - before (`:430`): `_declare(ws, "skills/e/E2.md", "Rule", extra={"exception": "reviewed exception"}, ...)`
     → after (`:430–431`): `extra={"theme": "e2 theme", "exception": "reviewed exception"}`
   - before (`:432`): `_declare(ws, "skills/e/E1.md", "Rule", extra={"exception": "reviewed exception"}, ...)`
     → after (`:433–434`): `extra={"theme": "e1 theme", "exception": "reviewed exception"}`

3. `test_c17_sole_subprocess_is_one_delegation_per_inline_skills_carrier`
   - before (`:604`): `_declare(ws, "skills/a/A.md", "Rule")`
     → after: `_declare(ws, "skills/a/A.md", "Rule", extra={"theme": "theme a"})`
   - before (`:605`): `_declare(ws, "skills/b/B.md", "Rule")`
     → after: `_declare(ws, "skills/b/B.md", "Rule", extra={"theme": "theme b"})`

No other same-kind fixture conflicts were found: the pre-fix targeted run over the
two modules showed exactly these three failures and 100 passes; no additional test
shares `theme text` across independent declarations while asserting zero findings.

## readings

Command:
`SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_pin_audit_engine.py tests/contract/test_pin_audit_declarations.py`

- pre-fix (diagnostic, before edits): rc=1 — `3 failed, 100 passed in 7.76s`;
  failed: `test_c09_templates_and_shared_carriers_read_not_evaluable`,
  `test_c17_sole_subprocess_is_one_delegation_per_inline_skills_carrier`,
  `test_c15_sorting_repo_relative_paths_and_two_runs_byte_identical`
  (all three failures were the expected `undeclared-duplicate` / exit-1 fixture
  conflicts described above; no import/fixture errors).
- post-fix (T029 evidence, captured in `us1-engine-verify.txt`): rc=0 —
  `103 passed in 7.75s`, 0 failed.
