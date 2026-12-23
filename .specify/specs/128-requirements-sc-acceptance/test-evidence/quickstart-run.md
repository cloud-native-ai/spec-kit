# Quickstart rehearsal — 2026-12-16 (implement pkg7, T039)

Feature: 128-requirements-sc-acceptance | run: r20261216T075252Z-128a | package: pkg7 | attempt: pkg7-a1
Quickstart: `.specify/specs/128-requirements-sc-acceptance/quickstart.md` — Scenarios 0–5 plus teardown.
Execution: 2026-12-16 from the worktree root; outputs below are the raw captured stdout+stderr with
their shell exit codes (`exit=...`). `SPECKIT_PYTHON=/usr/bin/python3` is set for the test-runner
command; the other commands were run with the ambient `python3` (pytest-capable `/usr/bin/python3`
resolved through the runner when SPECKIT_PYTHON is set).

## Scenario 0 — Pre-implementation baseline (re-run, post-implementation tree)

```console
=== flow-class lookup ===
unit_id: spec:128-requirements-sc-acceptance
flow_class: execution
flow_type: -
source: declaration
marker: null
basis: null
neutral: false
exit=0
=== validate-requirements spec ===
file: .specify/specs/128-requirements-sc-acceptance/requirements.md
status: ok
  [id-contiguous] pass (0)
  [doc-order] pass (0)
  [ref-resolvable] pass (0)
  [marker-count] pass (0)
  [dup-id] pass (0)
  [path-marker] pass (0)
  [assumptions-required] pass (0)
scanned: 366 lines, 32 definition rows, 3 shared strings
0 error(s), 0 warning(s)
exit=0
=== scan-confirmation-gates ===
blocking confirmation gates: 30
  destructive: 22
  governance_kept: 7
  reversible: 1
violations (reversible gates still blocking): 0
exit=0
=== pre-analyze requirements ===
pre-analyze-check: stage=requirements decision=pass errors=0 advisories=0 waived=0
{"stage": "requirements", "decision": "pass", "findings": [], "summary": {"errors": 0, "advisories": 0, "waived": 0, "fr": 22, "sc": 10, "tasks": 45, "clauses": 34, "files": 13}, "checked_at": "2026-12-16T10:51:33Z"}
exit=0
=== sync-mirrors check ===
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (140 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (140 files, byte-identical)
exit=0
```

Post-implementation reading: flow-class lookup stays `execution` / `source=declaration`; the
validator gains exactly one row (`[assumptions-required] pass (0)`) beside the unchanged six;
scanner stays 30 blocking gates / 0 violations; `pre-analyze --stage requirements` passes;
all mirror pairs stay byte-identical (zero drift).

## Scenario 1 — requirements template three sections and the Assumptions check

```console
=== template headings ===
18:## Related Feature *(mandatory)*
28:## User Scenarios & Testing *(mandatory)*
117:## Requirements *(mandatory)*
142:## Success Criteria *(mandatory)*
174:## Assumptions
184:## Open Questions
194:## Architecture
204:## Shared Strings *(optional, recommended when any string-literal is consumed verbatim by tests, contracts, snippets, or source)*
229:## Clarifications
=== mirror cmp ===
cmp_exit=0
=== validate valid-declared ===
file: tests/fixtures/requirements-sc-acceptance/sections/valid-declared.md
status: ok
  [id-contiguous] pass (0)
  [doc-order] pass (0)
  [ref-resolvable] pass (0)
  [marker-count] pass (0)
  [dup-id] pass (0)
  [path-marker] pass (0)
  [assumptions-required] pass (0)
scanned: 29 lines, 2 definition rows, 0 shared strings
0 error(s), 0 warning(s)
exit=0
=== validate none-assumptions ===
file: tests/fixtures/requirements-sc-acceptance/sections/none-assumptions.md
status: ok
  [id-contiguous] pass (0)
  [doc-order] pass (0)
  [ref-resolvable] pass (0)
  [marker-count] pass (0)
  [dup-id] pass (0)
  [path-marker] pass (0)
  [assumptions-required] pass (0)
scanned: 29 lines, 2 definition rows, 0 shared strings
0 error(s), 0 warning(s)
exit=0
=== validate h3-assumptions ===
file: tests/fixtures/requirements-sc-acceptance/sections/h3-assumptions.md
status: ok
  [id-contiguous] pass (0)
  [doc-order] pass (0)
  [ref-resolvable] pass (0)
  [marker-count] pass (0)
  [dup-id] pass (0)
  [path-marker] pass (0)
  [assumptions-required] pass (0)
scanned: 29 lines, 2 definition rows, 0 shared strings
0 error(s), 0 warning(s)
exit=0
=== validate legacy-undeclared ===
file: tests/fixtures/requirements-sc-acceptance/sections/legacy-undeclared.md
status: ok
  [id-contiguous] pass (0)
  [doc-order] pass (0)
  [ref-resolvable] pass (0)
  [marker-count] pass (0)
  [dup-id] pass (0)
  [path-marker] pass (0)
  [assumptions-required] pass (0)
scanned: 23 lines, 2 definition rows, 0 shared strings
0 error(s), 0 warning(s)
exit=0
=== validate missing-assumptions ===
file: tests/fixtures/requirements-sc-acceptance/sections/missing-assumptions.md
status: error
  [id-contiguous] pass (0)
  [doc-order] pass (0)
  [ref-resolvable] pass (0)
  [marker-count] pass (0)
  [dup-id] pass (0)
  [path-marker] pass (0)
  [assumptions-required] fail (1)
scanned: 25 lines, 2 definition rows, 0 shared strings
1: assumptions-required: missing-assumptions.md declares `**Flow Class**` but carries no `Assumptions` section — add an `## Assumptions` (or `### Assumptions`) section with at least one non-empty item, or write `None` explicitly (owner: shared/guidelines/requirements-guidelines.md § Section Contract)
1 error(s), 0 warning(s)
exit=1
=== validate empty-assumptions ===
file: tests/fixtures/requirements-sc-acceptance/sections/empty-assumptions.md
status: error
  [id-contiguous] pass (0)
  [doc-order] pass (0)
  [ref-resolvable] pass (0)
  [marker-count] pass (0)
  [dup-id] pass (0)
  [path-marker] pass (0)
  [assumptions-required] fail (1)
scanned: 29 lines, 2 definition rows, 0 shared strings
26: assumptions-required: empty-assumptions.md carries an empty `Assumptions` section — a spec that declares `**Flow Class**` must state at least one non-empty assumption item or an explicit `None` (owner: shared/guidelines/requirements-guidelines.md § Section Contract)
1 error(s), 0 warning(s)
exit=1
```

C-103/C-108 outcome observed: missing and empty Assumptions fixtures exit 1 naming the section;
valid / explicit-None / H3-heading / legacy-undeclared fixtures exit 0 (`assumptions-required`
pass; legacy exempt). Template headings sit between `## Success Criteria` and `## Shared Strings`
in the designed order with guidance comments; mirror `cmp` rc 0.

## Scenario 2 — class-scoped technology-agnostic exception

```console
=== owner exception section ===
5:## Specification Quality Validation
9:### Create Spec Quality Checklist
24:## Content Quality
31:## Requirement Completeness
45:## Feature Readiness
52:## Notes
57:### Validation Process
67:### Handle Validation Results
104:## Section Contract (三节契约)
112:## Technology-Agnostic Exception (类作用域例外)
121:### Three boundary conditions (三条边界条件)
129:### Class switch read (类别开关读取)
133:## General Guidelines
135:### Quick Rules
145:### Stability and containment claims
149:### Section Requirements
155:### Acceptance Scenarios & SC Citation (验收场景与 SC 引用)
159:### For AI Generation
177:### Success Criteria Guidelines
=== consumer pointers ===
templates/requirements-template.md:149:  `.specify/shared/guidelines/requirements-guidelines.md` § Technology-Agnostic Exception (类作用域例外).
skills/internal/create-requirements/SKILL.md:127:    § Technology-Agnostic Exception (类作用域例外)).
shared/guidelines/requirements-guidelines.md:26:- [ ] Implementation details follow the class-scoped rule: `expression`-class specs stay strictly technology-agnostic (no languages, frameworks, APIs); `execution`-class specs per § Technology-Agnostic Exception (类作用域例外)
shared/guidelines/requirements-guidelines.md:37:- [ ] Success criteria follow the class-scoped technology-agnostic rule: strictly technology-agnostic for `expression`-class specs; `execution`-class criteria may name acceptance-surface technical carriers and must still state a measurable result (owner: § Technology-Agnostic Exception (类作用域例外))
shared/guidelines/requirements-guidelines.md:50:- [ ] Implementation details stay within the class-scoped exception: none leak into `expression`-class specifications (owner: § Technology-Agnostic Exception (类作用域例外))
shared/guidelines/requirements-guidelines.md:112:## Technology-Agnostic Exception (类作用域例外)
shared/guidelines/requirements-guidelines.md:138:- Avoid HOW to implement (no tech stack, APIs, code structure) — except technical carriers allowed by the class-scoped exception (`expression`-class specs stay strictly technology-agnostic; `execution`-class criteria per § Technology-Agnostic Exception (类作用域例外))
shared/guidelines/requirements-guidelines.md:168:7. **Apply the class-scoped technology-agnostic rule**: `expression`-class specs stay strictly technology-agnostic; `execution`-class criteria may name acceptance-surface technical carriers and must still state a measurable result (owner: § Technology-Agnostic Exception (类作用域例外))
shared/guidelines/requirements-guidelines.md:181:2. **Technology-agnostic by class (类作用域)**: `expression`-class criteria stay strictly technology-agnostic (no frameworks, languages, databases, or tools); `execution`-class criteria follow § Technology-Agnostic Exception (类作用域例外) — technical carriers only on the acceptance surface, with a measurable result
docs/reference/commands/requirements.md:39:   - Success criteria (measurable; class-scoped technology-agnostic rule — see § Technology-Agnostic Exception (类作用域例外) in `shared/guidelines/requirements-guidelines.md`)
docs/reference/commands/requirements.md:71:- Success criteria must be measurable and follow the class-scoped technology-agnostic exception (`expression` strict; `execution` may name acceptance-surface technical carriers) — owner: `shared/guidelines/requirements-guidelines.md` § Technology-Agnostic Exception (类作用域例外)
=== class lookup execution-sample ===
owner-unavailable: spec input not found: .specify/specs/test-execution-sample/requirements.md
unit_id: spec:test-execution-sample
flow_class: null
flow_type: null
source: default
marker: null
basis: null
neutral: false
exit=2
=== class fixture headers ===
# Requirements Specification: Class sample — execution

**Requirement Branch**: `900-class-execution-sample`
**Created**: 2026-12-16
**Status**: Draft
**Flow Class**: execution
**Flow Type**: -

# Requirements Specification: Class sample — expression

**Requirement Branch**: `900-class-expression-sample`
**Created**: 2026-12-16
**Status**: Draft
**Flow Class**: expression
**Flow Type**: technique-document
```

Owner section `## Technology-Agnostic Exception (类作用域例外)` carries the class scope and the
three boundary conditions; consumer surfaces (template comment, `create-requirements` step 11,
guidelines checklist / Quick Rules / SC Guidelines, command docs) carry class-scoped wording plus
resolvable owner pointers, not a restated boundary list.

Class lookup replication on a fixture repo carrying each sample's declaration (the same shape the
contract test builds: `.specify/specs/<unit>/requirements.md` plus `shared/definitions/flow-class-definitions.md`
and `shared/declarations/facts/flow-class-classes.yaml`, under `.specify/.tmp/pkg7/`):

```json
=== class lookup fixture-repo replication (execution sample) ===
{
  "action": "lookup",
  "checked_at": "2026-12-16T10:51:58Z",
  "unit_id": "spec:900-class-execution-sample",
  "flow_class": "execution",
  "flow_type": "-",
  "source": "declaration",
  "marker": null,
  "basis": null,
  "neutral": false,
  "error": null
}
exit=0
=== class lookup fixture-repo replication (expression sample) ===
{
  "action": "lookup",
  "checked_at": "2026-12-16T10:51:58Z",
  "unit_id": "spec:900-class-expression-sample",
  "flow_class": "expression",
  "flow_type": "technique-document",
  "source": "declaration",
  "marker": null,
  "basis": null,
  "neutral": false,
  "error": null
}
exit=0
```

Sample judgments (pinned by `tests/contract/test_tech_agnostic_exception_contract.py` C-206, green
in the 59-passed run below): the execution sample (SC naming a path/command acceptance carrier and
a measurable result) passes the checklist; the expression sample (SC naming a React/internal
implementation detail) fails.

## Scenario 3 — SC acceptance coverage plan gate

```console
=== gate: covered-source-a ===
pre-analyze-check: stage=plan decision=pass errors=0 advisories=0 waived=0
{"stage": "plan", "decision": "pass", "findings": [], "summary": {"errors": 0, "advisories": 0, "waived": 0, "fr": 1, "sc": 2, "tasks": 0, "clauses": 0, "files": 2}, "checked_at": "2026-12-16T10:51:39Z"}
exit=0
=== gate: covered-source-b ===
pre-analyze-check: stage=plan decision=pass errors=0 advisories=0 waived=0
{"stage": "plan", "decision": "pass", "findings": [], "summary": {"errors": 0, "advisories": 0, "waived": 0, "fr": 1, "sc": 2, "tasks": 0, "clauses": 0, "files": 2}, "checked_at": "2026-12-16T10:51:39Z"}
exit=0
=== gate: missing-sc ===
pre-analyze-check: stage=plan decision=fail errors=1 advisories=0 waived=0
{"stage": "plan", "decision": "fail", "findings": [{"check": "sc-acceptance-coverage", "severity": "error", "path": "plan.md", "line": 19, "message": "SC-002 has no acceptance-scenario coverage link"}], "summary": {"errors": 1, "advisories": 0, "waived": 0, "fr": 1, "sc": 2, "tasks": 0, "clauses": 0, "files": 2}, "checked_at": "2026-12-16T10:51:39Z"}
exit=1
=== gate: unknown-sc ===
pre-analyze-check: stage=plan decision=fail errors=2 advisories=0 waived=0
{"stage": "plan", "decision": "fail", "findings": [{"check": "dangling-id", "severity": "error", "path": "plan.md", "line": 24, "message": "references SC-999 which is not defined"}, {"check": "sc-acceptance-coverage", "severity": "error", "path": "plan.md", "line": 24, "message": "coverage table row references SC-999 which is not defined in requirements.md"}], "summary": {"errors": 2, "advisories": 0, "waived": 0, "fr": 1, "sc": 1, "tasks": 0, "clauses": 0, "files": 2}, "checked_at": "2026-12-16T10:51:39Z"}
exit=1
=== gate: empty-scenario ===
pre-analyze-check: stage=plan decision=fail errors=2 advisories=0 waived=0
{"stage": "plan", "decision": "fail", "findings": [{"check": "sc-acceptance-coverage", "severity": "error", "path": "plan.md", "line": 24, "message": "SC-002 coverage row has an empty `Acceptance scenario` cell"}, {"check": "sc-acceptance-coverage", "severity": "error", "path": "plan.md", "line": 19, "message": "SC-002 has no acceptance-scenario coverage link"}], "summary": {"errors": 2, "advisories": 0, "waived": 0, "fr": 1, "sc": 2, "tasks": 0, "clauses": 0, "files": 2}, "checked_at": "2026-12-16T10:51:39Z"}
exit=1
=== gate: empty-evidence ===
pre-analyze-check: stage=plan decision=fail errors=2 advisories=0 waived=0
{"stage": "plan", "decision": "fail", "findings": [{"check": "sc-acceptance-coverage", "severity": "error", "path": "plan.md", "line": 24, "message": "SC-002 coverage row has an empty `Verification path / evidence` cell"}, {"check": "sc-acceptance-coverage", "severity": "error", "path": "plan.md", "line": 19, "message": "SC-002 has no acceptance-scenario coverage link"}], "summary": {"errors": 2, "advisories": 0, "waived": 0, "fr": 1, "sc": 2, "tasks": 0, "clauses": 0, "files": 2}, "checked_at": "2026-12-16T10:51:39Z"}
exit=1
=== gate: duplicate-invalid ===
pre-analyze-check: stage=plan decision=fail errors=1 advisories=0 waived=0
{"stage": "plan", "decision": "fail", "findings": [{"check": "sc-acceptance-coverage", "severity": "error", "path": "plan.md", "line": 24, "message": "SC-001 coverage row's `Acceptance scenario` cell points to no valid acceptance scenario"}], "summary": {"errors": 1, "advisories": 0, "waived": 0, "fr": 1, "sc": 2, "tasks": 0, "clauses": 0, "files": 2}, "checked_at": "2026-12-16T10:51:39Z"}
exit=1
=== gate: prose-only ===
pre-analyze-check: stage=plan decision=fail errors=1 advisories=0 waived=0
{"stage": "plan", "decision": "fail", "findings": [{"check": "sc-acceptance-coverage", "severity": "error", "path": "plan.md", "line": 1, "message": "SC-001 has no acceptance-scenario coverage link"}], "summary": {"errors": 1, "advisories": 0, "waived": 0, "fr": 1, "sc": 1, "tasks": 0, "clauses": 0, "files": 2}, "checked_at": "2026-12-16T10:51:39Z"}
exit=1
=== gate: no-sc ===
pre-analyze-check: stage=plan decision=pass errors=0 advisories=0 waived=0
{"stage": "plan", "decision": "pass", "findings": [], "summary": {"errors": 0, "advisories": 0, "waived": 0, "fr": 1, "sc": 0, "tasks": 0, "clauses": 0, "files": 2}, "checked_at": "2026-12-16T10:51:39Z"}
exit=0
```

Gate matrix observed: covered-source-a and covered-source-b pass; missing-sc names SC-002;
unknown-sc names SC-999 (dangling-id + sc-acceptance-coverage); empty-scenario and empty-evidence
name SC-002; duplicate-invalid names SC-001 (invalid scenario locator row); prose-only names
SC-001; no-sc passes with zero uncovered.

## Scenario 4 — existing plan-stage fixtures and mirrors stay green

Mirror regeneration (idempotent; no tree change) then check:

```console
scope --only: templates
ok    templates/ == .specify/templates/ (23 files, byte-identical)
exit=0
scope --only: shared
ok    shared/ == .specify/shared/ (140 files, byte-identical)
exit=0
scope --only: skills/internal
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
exit=0
scope --only: skills/external
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
exit=0
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (140 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (140 files, byte-identical)
exit=0
$ git status --porcelain   # after mirror write: empty

```

Affected contract suites via the single test entry:

```console
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_requirements_sections_contract.py tests/contract/test_sc_acceptance_gate_contract.py tests/contract/test_tech_agnostic_exception_contract.py tests/contract/test_requirements_sc_scope_contract.py -q
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
bringing up nodes...
bringing up nodes...

...........................................................              [100%]
=============================== warnings summary ===============================
../../../../../../../../../usr/local/lib/python3.11/site-packages/typer/__init__.py:24: 192 warnings
  /usr/local/lib/python3.11/site-packages/typer/__init__.py:24: DeprecationWarning: 'click.utils.get_binary_stream' is deprecated and will be removed in Click 9.0.
    from click.utils import get_binary_stream as get_binary_stream

../../../../../../../../../usr/local/lib/python3.11/site-packages/typer/__init__.py:25: 192 warnings
  /usr/local/lib/python3.11/site-packages/typer/__init__.py:25: DeprecationWarning: 'click.utils.get_text_stream' is deprecated and will be removed in Click 9.0.
    from click.utils import get_text_stream as get_text_stream

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
59 passed, 384 warnings in 6.97s
exit=0
```

## Scenario 5 — plan finalization reading

```console
pre-analyze-check: stage=plan decision=pass errors=0 advisories=0 waived=0
{"stage": "plan", "decision": "pass", "findings": [], "summary": {"errors": 0, "advisories": 0, "waived": 0, "fr": 22, "sc": 10, "tasks": 45, "clauses": 34, "files": 13}, "checked_at": "2026-12-16T10:51:53Z"}
exit=0
```

## Teardown

No teardown command creates state; fixture trees were read-only during rehearsal.

```console
$ git status --porcelain -- tests/fixtures
fixture_status_rc=0
```

Fixture-tree status is empty (rc 0) — no written state outside the declared evidence directory.
