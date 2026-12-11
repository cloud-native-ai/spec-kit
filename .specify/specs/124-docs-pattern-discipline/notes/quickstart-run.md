# Quickstart replay — 2026-12-11 (T031)

**Purpose**: re-execute the two executable quickstart scenarios against the final tree (S-2 guard run; S-4 frozen-baseline name-level delta) and record the real command output (FR-020 / FR-023). Teardown: none — both scenarios are read-only.

## S-2 — run the R1/R2 guard (quickstart.md § S-2)

Command: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_docs_pattern_discipline.py`

Exit: 0 (expected; 7 passed)

```text
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_docs_pattern_discipline.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
============================= test session starts ==============================
platform linux -- Python 3.11.11, pytest-8.4.2, pluggy-1.6.0
rootdir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/124-docs-pattern-discipline
configfile: pyproject.toml
plugins: anyio-4.13.0, cov-7.1.0, xdist-3.8.0, asyncio-1.4.0, Faker-40.43.0, typeguard-4.4.2, mock-3.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
created: 192/192 workers
192 workers [7 items]

.......                                                                  [100%]
============================== 7 passed in 6.58s ===============================
```

## S-4 — frozen-baseline name-level delta (quickstart.md § S-4)

Premise replay: the guard's changed-set assertions read `test-evidence/docs-pattern-baseline.md` as the referent and compare name-level sets (direction `current − baseline`). Re-executed with the guard helpers and the existing reader engine (read-only):

Command: `/usr/bin/python3 .specify/.tmp/pkg3/t026_selfref.py`

Exit: 0

```text
formal= 95
orphans current= 75  baseline= 75  current-baseline= []
no-declaration current= 93  baseline= 94  current-baseline= []
owner doc in current orphans: True
owner doc in current no-declaration: False
other finding rules: []
owner doc R1 section: True | R2 section: True
owner doc Source-line issues in R1: []
owner doc decision sentence: True
owner doc role sentence: True
```

Readings: orphans 75 = 75 (delta empty); no-declaration 93 < 94 (delta empty; the owner page left the no-declaration set after the pkg1 declaration — improvement, not regression). S-1 and S-3 are non-command / already-executed scenarios (S-3 evidence: `test-evidence/two-hats.txt` and `test-evidence/mirror-parity-final.txt`).

## Teardown

None — no temporary fixtures or processes were created.
