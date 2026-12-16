# Quickstart — Requirements SC Acceptance（需求模板与 SC 验收门）

**Feature**: 128-requirements-sc-acceptance | **Date**: 2026-12-16 | **Spec**: `.specify/specs/128-requirements-sc-acceptance/requirements.md`

Execution-verify ledger for this file. Scenario 0 commands were executed at plan time (2026-12-16) and their real output is pasted; the full transcripts live in `test-evidence/plan-baseline.txt`. Scenarios 1–5 describe behavior of artifacts that do not exist until the implement stage lands them: each carries a per-scenario premise list (the facts the example rests on) and names the contract test that pins it after implementation. No expected result is pre-written for an artifact that does not exist yet.

## Scenario 0 — Pre-implementation baseline (executed 2026-12-16)

```console
$ python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id spec:128-requirements-sc-acceptance
unit_id: spec:128-requirements-sc-acceptance
flow_class: execution
flow_type: -
source: declaration
marker: null
basis: null
neutral: false

$ python3 scripts/python/validate-requirements.py .specify/specs/128-requirements-sc-acceptance/requirements.md
file: .specify/specs/128-requirements-sc-acceptance/requirements.md
status: ok
  [id-contiguous] pass (0)
  [doc-order] pass (0)
  [ref-resolvable] pass (0)
  [marker-count] pass (0)
  [dup-id] pass (0)
  [path-marker] pass (0)
scanned: 366 lines, 32 definition rows, 3 shared strings
0 error(s), 0 warning(s)

$ python3 .specify/scripts/python/scan-confirmation-gates.py --summary
blocking confirmation gates: 30
  destructive: 22
  governance_kept: 7
  reversible: 1
violations (reversible gates still blocking): 0

$ python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --stage requirements --repo .
pre-analyze-check: stage=requirements decision=pass errors=0 advisories=0 waived=0

$ python3 scripts/python/sync-mirrors.py --check   # tail
ok    shared/ == .specify/shared/ (140 files, byte-identical)
```

These readings are the stability baseline: after implementation the scanner total must still read 30 with 0 violations, mirror drift must remain zero on the touched pairs, and the six-label validator output above must gain exactly one row (`assumptions-required`) with the other six verdicts unchanged.

## Scenario 1 — requirements template three sections and the Assumptions check

Premises: `templates/requirements-template.md` carries `[[STR-001]]` / `[[STR-002]]` / `[[STR-003]]` in the designed order (landed by this feature); `scripts/python/validate-requirements.py` carries the `assumptions-required` label scoped to specs declaring `**Flow Class**`; the fixture tree `tests/fixtures/requirements-sc-acceptance/sections/` exists. Pinned after implementation by `tests/contract/test_requirements_sections_contract.py` (the contract test also pins the invocation form below against the script's own interface).

1. Open the template and confirm the three sections sit between `## Success Criteria` and `## Shared Strings`, each with an author-guidance comment; the mirror `.specify/templates/requirements-template.md` is byte-identical.
2. Run the deterministic checker against a declared-class fixture with a missing or empty `Assumptions` section; a non-zero exit with a finding naming the section is the expected outcome stated by C-103/C-108.
3. Run the same checker against the explicit-`None`, H3-heading and non-empty fixtures and against an undeclared legacy fixture; the contract test asserts the pass/exempt verdicts.

```text
python3 scripts/python/validate-requirements.py tests/fixtures/requirements-sc-acceptance/sections/<case>.md
```

## Scenario 2 — class-scoped technology-agnostic exception

Premises: `shared/guidelines/requirements-guidelines.md` carries `## Technology-Agnostic Exception (类作用域例外)` with the three boundary conditions; the consumer surfaces (template comment, `create-requirements` step 11, guidelines checklist / Quick Rules / Success Criteria Guidelines, `docs/reference/commands/requirements.md`) carry class-scoped wording or owner pointers; the two sample fixtures exist. Pinned after implementation by `tests/contract/test_tech_agnostic_exception_contract.py`.

1. Read the owner section and confirm the class scope and the three conditions; confirm each consumer surface points at the owner section instead of restating the boundary list.
2. The contract test builds a fixture repo carrying each sample's `**Flow Class**` declaration and resolves the class through `flow-class-check.py --action lookup` (declaration-only, no content inference); this lookup example is pinned by that test, not claimed as run at plan time.
3. Apply the checklist judgment recorded by the contract test: the execution sample (SC naming a path/command acceptance carrier) passes; the expression sample (SC naming a framework implementation detail) fails.

## Scenario 3 — SC acceptance coverage plan gate

Premises: `templates/plan-template.md` carries `## Success Criteria Acceptance Coverage` as the last H2 with columns `SC` / `Acceptance scenario` / `Verification path / evidence`; `shared/declarations/facts/driver-gate-roster.yaml` lists `sc-acceptance-coverage` in `checks` (not `strict_exempt`); `pre-analyze-check.py --stage plan` implements the check; the fixture pairs live under `tests/fixtures/requirements-sc-acceptance/gate/`. Pinned after implementation by `tests/contract/test_sc_acceptance_gate_contract.py`.

```text
python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir tests/fixtures/requirements-sc-acceptance/gate/<case> --stage plan --repo .
```

The contract test pins this invocation form (it asserts `--spec-dir` / `--stage` / `--repo` parse against the script's own interface while running the fixture cases) and pins these examples and cases: covered via source (a) and via source (b), missing SC (named in the finding), undefined SC reference, empty scenario cell, empty verification/evidence cell, non-empty scenario cell without a valid scenario locator (proved by the `duplicate-invalid` invalid row), duplicate rows with one invalid row, prose-only mention, no-SC requirements, repeated-run determinism, and both execution and expression class plans.

## Scenario 4 — existing plan-stage fixtures and mirrors stay green

Premises: the six plan-stage fixtures under `tests/fixtures/acceptance-hardening/` (`positive`, `inherited-clean`, `inherited-mutation`, `premise-mutation`, `runtime-gap-mutation`, `runtime-zero-row`) carry a valid coverage section; `tests/contract/test_expression_gate_wiring.py`'s inline wired fixture carries a coverage link; `tests/fixtures/expression_line/requirements.md` carries a non-empty `Assumptions` section. Pinned after implementation by `tests/contract/test_sc_acceptance_gate_contract.py`, `tests/contract/test_requirements_sections_contract.py` and `tests/contract/test_requirements_sc_scope_contract.py` (which asserts the `sync-mirrors.py` and `run-tests.sh` invocation forms below parse against each script's own interface).

1. After editing framework sources, regenerate mirrors through the existing engine, then check zero drift:

```text
python3 scripts/python/sync-mirrors.py --write --only templates
python3 scripts/python/sync-mirrors.py --write --only shared
python3 scripts/python/sync-mirrors.py --write --only skills/internal
python3 scripts/python/sync-mirrors.py --write --only skills/external
python3 scripts/python/sync-mirrors.py --check
```

2. Run the affected contract suites through the single test entry (test paths are forwarded; the runner owns parallelism):

```text
bash scripts/bash/run-tests.sh tests/contract/test_requirements_sections_contract.py tests/contract/test_sc_acceptance_gate_contract.py tests/contract/test_tech_agnostic_exception_contract.py tests/contract/test_requirements_sc_scope_contract.py -q
```

## Scenario 5 — plan finalization reading

Premises: this feature's own `plan.md` carries the coverage section (it does; see `## Success Criteria Acceptance Coverage`); the implemented gate is available only after the implement stage. Pinned after implementation by the plan-stage gate run recorded in `test-evidence/` and by `tests/contract/test_requirements_sc_scope_contract.py` (the invocation form).

```text
python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --stage plan --repo .
```

## Teardown

Scenarios 0–5 are read-only or operate on temporary fixture copies; no command creates state outside the declared expected artifact set or the evidence directory. After a rehearsal run, verify `git status --porcelain` scoped to the fixture trees is empty.
