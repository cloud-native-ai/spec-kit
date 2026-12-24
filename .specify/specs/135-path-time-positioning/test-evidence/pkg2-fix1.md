# pkg2-fix1 — 135-path-time-positioning fix record (2026-12-22)

Bounded correction: remove two structural false-positive assertions in the PKG-1
contract guards for feature 135. No implementation surface, owner doc, fact,
contracts, plan-owned artifact, requirements, or tasks file was touched.

## Trigger

1. `tests/contract/test_path_time_positioning_owner.py::test_existing_owners_immutable_and_no_second_definition`
   failed on `_scan_second_definition(_shipped_texts())` with four false positives:
   - `shared/definitions/pinning-definitions.md` and
     `shared/definitions/prompt-adherence-definitions.md` were flagged for
     `## Owner Declaration(所有者声明)` (pre-existing owner pages' own shared heading);
   - `shared/declarations/facts/path-time-positioning.yaml` was flagged for
     carrying all 11 `result_categories` and `%25`/`%23` tokens (the authorized
     declaration-layer machine projection per C-49 / E-08 / T012).
2. `tests/contract/test_path_time_positioning_declarations.py::test_registration_line_append_only_and_reader_reads`
   failed because the CLI serializes with `json.dumps(..., sort_keys=True)`
   while the assertion required loader mapping order for the CLI JSON keys
   (the earlier `reader.load_fact` order assertion already covers loader order).

## Changes

| File | Location | Change |
|------|----------|--------|
| `tests/contract/test_path_time_positioning_owner.py` | constants | Added `FACT_REL` / `FACT_MIRROR_REL`; added `EXISTING_OWNER_DECLARATION_FILES = set(IMMUTABLE_EXISTING_OWNERS) \| {"shared/definitions/prompt-adherence-definitions.md"}` (prompt-adherence was pre-existing at feature base `a7fce6aaf` but absent from the pinned dict). |
| `tests/contract/test_path_time_positioning_owner.py` | `_scan_second_definition` | Exempt only `CHAPTERS[0]` (`Owner Declaration`) on pre-existing owner pages; skip owner-page closed-set/escaping scan for the `path-time-positioning.yaml` fact and its mirror; all other heading / definition-restatement / closed-set / escaping checks remain active for every other text. |
| `tests/contract/test_path_time_positioning_declarations.py` | `test_registration_line_append_only_and_reader_reads` | Replaced CLI key-order assertion with `set(body["statement"]) == set(STATEMENT_KEYS)` plus `body["statement"] == statement` (full equality with loader value); kept `list(statement) == list(STATEMENT_KEYS)` and the `result_categories` assertion. |

Guard red capability probe (synthetic new texts, in-memory): duplicate chapter
heading, spatial+temporal restatement, closed result-category set, anchor-kind
set, and escaping set each still produce a violation; only the two exempt cases
are suppressed.

## Test readings

Targeted run of the two repaired tests:

```text
SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh \
  tests/contract/test_path_time_positioning_owner.py::test_existing_owners_immutable_and_no_second_definition \
  tests/contract/test_path_time_positioning_declarations.py::test_registration_line_append_only_and_reader_reads
=> 2 passed in 6.28s (rc=0)
```

Full two-module run (output captured verbatim in `test-evidence/pkg2-fix1.txt`):

```text
SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh \
  tests/contract/test_path_time_positioning_owner.py \
  tests/contract/test_path_time_positioning_declarations.py
=> 4 failed, 8 passed in 6.82s (exit 1)
```

The two targeted false-positive tests now pass. The four remaining failures are
pre-existing implementation gaps owned by unfinished PKG-2 work (outside this
package's zero-touch boundary):

- `test_owner_chapter_structure_and_fact_groups`,
  `test_adoption_classification_table_14_rows`,
  `test_owner_guard_red_fixture_on_mutated_copy`: owner doc still lacks
  chapters 8–10 (`Framework Surface Adoption Classification`,
  `Compatibility, Migration and Non-Goals`, `Declarations and Engine Pointers`);
- `test_fact_tamper_and_drift_counterexamples`: engine
  `scripts/python/path-time-positioning.py` does not exist yet.
