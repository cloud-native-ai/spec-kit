# pkg5-fix2 evidence — repair three verify-implement-pkg5 failures (T040 / T042 / T048)

- captured_at: 2026-12-21T09:45:39Z
- cwd / worktree: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/134-skill-delegation`
- base HEAD: `e585f2096ac5392d64aa13e0c2f377ab4f9eee81`
- verifier evidence: `.specify/.tmp/sdd-loop/tmp/134-skill-delegation/wp/134-skill-delegation-verify-implement-pkg5.verdict.json`
  (T040 / T042 / T048 `evidence_not_supported`)
- scope: `shared/definitions/framework-map.md`, `scripts/python/skill-delegation-check.py`,
  their `.specify/` mirrors, two feature-owned guard tests, this evidence file only
- concurrency: requested=24 / effective=1 / effective_reason=single-unit
- PLAN-EDIT: none (no plan-owned artifacts touched)

## Fix 1 — T040 / C-07: framework-map checker row table shape

`shared/definitions/framework-map.md:76`

Before: Notes cell contained `` `--format text|json` ``; the unescaped `|` split the row into
4 cells (5 pipes) while the header and every other row carry 3 columns (4 pipes).

After: `` `--format text or json` `` — same CLI semantics, no pipe inside the cell; the three
new registration rows (`:74`, `:75`, `:76`) each have 4 pipes = 3 columns. Checker CLI
unchanged.

Mirror synced via `sync-mirrors.py --write` and verified with `cmp`.

Guard tightened: `tests/contract/test_skill_delegation_surfaces_contract.py::test_mirrors_and_contract_registration`
now asserts each of the three skill-delegation registration rows has `row.count("|") == 4`
(all prior assertions retained).

```
$ python3 -B - <<'EOF'   # pipe-count check
line 74: pipes=4 cols=3
line 75: pipes=4 cols=3
line 76: pipes=4 cols=3
total lines: 81
ROW 4 | Skill delegation definitions | `shared/definitions/skill-delegation-definition
ROW 4 | Skill delegation declaration fact | `shared/declarations/facts/skill-delegatio
ROW 4 | Skill delegation checker | `scripts/python/skill-delegation-check.py` | read-o
EOF
```

## Fix 2 — T042 / C-36: undetectable tree mode carries `owner-unavailable`

`scripts/python/skill-delegation-check.py` `_detect_tree_mode` / `main`

- neither skill layer present → `InputError("owner-unavailable: cannot determine tree mode:
  neither skill layer is present under <repo>", labeled=True)` — stderr prints the labeled
  line verbatim, exit 2, stdout empty.
- non-directory repo root → `owner-unavailable: repository root is not a directory: <repo>`
  (same labeled exit-2 path).
- `InputError` gains `labeled=False`; unlabeled input errors keep the existing
  `skill-delegation-check: <detail>` format.

Guard tightened: `tests/contract/test_skill_delegation_validator_contract.py::test_checker_repo_tree_pass_and_exit_zero`
(empty-tree branch) asserts `stdout == ""` and `"owner-unavailable" in stderr`.

## Fix 3 — T048 / C-42: fact missing / corrupt / out-of-contract degradation labels

`scripts/python/skill-delegation-check.py` `_load_domains`

- missing fact (`DeclarationError` with `template == declaration_reader.ABSENT_FINDING`,
  `degraded` false) → stderr is `declaration_reader.absent_label(FACT_SLUG)` =
  `declaration-absent: skill-delegation`.
- declaration layer absent (`error.degraded`), parse corruption, non-conforming contract
  (`_validate_domains` failure), or `declaration_reader` unavailable → stderr carries
  `owner-unavailable:` plus the original detail.
- all remain exit 2, stdout empty, no `pass` envelope or built-in default; zero-write and
  deterministic output unchanged.

Guard tightened: `tests/contract/test_skill_delegation_validator_contract.py::test_checker_missing_and_malformed_fact_exit_two`
asserts per-fixture stderr labels (`declaration-absent: skill-delegation` for the missing fact;
`owner-unavailable` for missing layer / malformed / incomplete) and `stdout == ""`; all prior
assertions retained.

## Manual readings

```
$ python3 -B scripts/python/skill-delegation-check.py --action check --repo /tmp --format json
tree-mode /tmp
  rc=2
  stdout=''
  stderr=owner-unavailable: cannot determine tree mode: neither skill layer is present under /tmp
missing fact
  rc=2
  stdout=''
  stderr=declaration-absent: skill-delegation
missing layer
  rc=2
  stdout=''
  stderr=owner-unavailable: skill-delegation fact unusable: declaration layer absent: missing directory .specify/shared/declarations/
malformed fact
  rc=2
  stdout=''
  stderr=owner-unavailable: skill-delegation fact unusable: shared/declarations/facts/skill-delegation.yaml:3: flow collections are outside the subset (only the empty forms are allowed)
incomplete fact
  rc=2
  stdout=''
  stderr=owner-unavailable: skill-delegation fact statement keys must be exactly ('finding_labels', 'declaration_grammar', 'driver_loop_targets', 'execution_context_verbs', 'audit_exclusion_markers')
reader-unavailable (in-memory, declaration_reader=None):
  labeled=True | owner-unavailable: scripts/python/declaration_reader.py is unavailable
```

## Mirror sync / parity

```
$ python3 -B scripts/python/sync-mirrors.py --write --only shared/definitions/framework-map.md --only scripts/python/skill-delegation-check.py
scope --only: shared/definitions/framework-map.md, scripts/python/skill-delegation-check.py
DIFF .specify/scripts/python/skill-delegation-check.py
sync  scripts/ -> .specify/scripts/ (1 files)
DIFF .specify/shared/definitions/framework-map.md
sync  shared/ -> .specify/shared/ (1 files)
WRITE_RC=0

$ cmp shared/definitions/framework-map.md .specify/shared/definitions/framework-map.md && echo MAP_CMP_OK
MAP_CMP_OK
$ cmp scripts/python/skill-delegation-check.py .specify/scripts/python/skill-delegation-check.py && echo CHECKER_CMP_OK
CHECKER_CMP_OK

$ python3 -B scripts/python/sync-mirrors.py --check --only shared/definitions/framework-map.md --only scripts/python/skill-delegation-check.py
scope --only: shared/definitions/framework-map.md, scripts/python/skill-delegation-check.py
ok    scripts/ == .specify/scripts/ (1 files, byte-identical)
ok    shared/ == .specify/shared/ (1 files, byte-identical)
CHECK_RC=0
```

## Targeted test run (unique entry)

$ SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_skill_delegation_validator_contract.py::test_self_and_static_cycle_findings tests/contract/test_skill_delegation_validator_contract.py::test_checker_missing_and_malformed_fact_exit_two tests/contract/test_skill_delegation_validator_contract.py::test_checker_help_version_and_unknown_option tests/contract/test_skill_delegation_validator_contract.py::test_checker_zero_write_and_deterministic_output tests/contract/test_skill_delegation_surfaces_contract.py::test_mirrors_and_contract_registration

```text
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_skill_delegation_validator_contract.py::test_self_and_static_cycle_findings tests/contract/test_skill_delegation_validator_contract.py::test_checker_missing_and_malformed_fact_exit_two tests/contract/test_skill_delegation_validator_contract.py::test_checker_help_version_and_unknown_option tests/contract/test_skill_delegation_validator_contract.py::test_checker_zero_write_and_deterministic_output tests/contract/test_skill_delegation_surfaces_contract.py::test_mirrors_and_contract_registration
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/134-skill-delegation
configfile: pyproject.toml
plugins: anyio-4.16.0, platformdirs-4.14.10, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [5 items]

.....                                                                    [100%]
============================== 5 passed in 6.39s ===============================
RC=0
```

Readings:
- rc: 0
- passed: 5 / failed: 0
- All five assigned targets pass: `test_self_and_static_cycle_findings`,
  `test_checker_missing_and_malformed_fact_exit_two`, `test_checker_help_version_and_unknown_option`,
  `test_checker_zero_write_and_deterministic_output`, `test_mirrors_and_contract_registration`.
