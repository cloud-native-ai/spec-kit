# Red-first evidence — 2026-12-11 (T005)

**Run**: the guard module `tests/contract/test_docs_pattern_discipline.py` was run before any
owner-page content edit, on the tree where the R1/R2 sections and the Readers/Purpose declaration
are all still absent.

- command: `SPECKIT_PYTHON=/usr/bin/python3 PYTHONDONTWRITEBYTECODE=1 bash scripts/bash/run-tests.sh -p no:cacheprovider --names-out .specify/.tmp/pkg1/red-names.txt tests/contract/test_docs_pattern_discipline.py`
- exit: 1
- failing count: 4
- failing names (sorted, de-duplicated): tests/contract/test_docs_pattern_discipline.py::test_face3_declaration, tests/contract/test_docs_pattern_discipline.py::test_face4_source_pointer, tests/contract/test_docs_pattern_discipline.py::test_owner_landmarks_r1, tests/contract/test_docs_pattern_discipline.py::test_owner_landmarks_r2
- raw capture (command, complete output, exit status):
  `.specify/specs/124-docs-pattern-discipline/test-evidence/red-first-2026-12-11.txt`
- five-key block: `.specify/specs/124-docs-pattern-discipline/verification.md` § Red-run record

**Reading of each failure — all are structural absences, not import/regex/fixture errors**:

- `test_owner_landmarks_r1` — the R1 section heading `## R1 …` is missing.
- `test_owner_landmarks_r2` — the R2 section heading `## R2 …` is missing.
- `test_face4_source_pointer` — the R1 section anchor is missing (the scan refuses to pass vacuously).
- `test_face3_declaration` — the changed-set document has no Readers/Purpose declaration
  (`reader-declaration-missing`, reported by the existing reader engine).

The three passing faces at this moment are the fixture-backed red judgment (face 1 broken-link,
face 2 orphan fixtures including the A<->B cycle, and face 4's counterexample fixtures) plus the
baseline-relative green assertions that are empty before any edit.
