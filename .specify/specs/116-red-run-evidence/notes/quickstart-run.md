# Quickstart run — 116-red-run-evidence

Executed 2026-12-02 during `/speckit.implement` (T025), from the repository root. S-1 and S-2 were
re-run; S-3…S-6 were executed against the landed artifacts. Every scenario below is read-only; the
only teardown this run owes is the S-2 note — the plan-time scratch samples under
`.specify/.tmp/plan-116/` were torn down by the plan, and S-2 re-ran against the 19 landed fixture
samples under `tests/fixtures/red-run-evidence/`, which carry the same block shapes. No repository
state was written by any scenario.

## S-1 — Baseline health of the acceptance surface (re-run)

```bash
python3 scripts/python/sync-mirrors.py --check --only shared --only templates --only skills/internal
```

```text
scope --only: shared, templates, skills/internal
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
ok    shared/ == .specify/shared/ (134 files, byte-identical)
EXIT=0
```

```bash
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_acceptance_state_machine.py -q
```

```text
.................                                                        [100%]
17 passed in 6.24s
EXIT=0
```

## S-2 — The gate check command form judges every block state (re-run against the landed fixtures)

The A–E composition from `contracts/claim-surfaces.contract.md` § C-16, executed per fixture. Readings:
`A` = block-scan exit (0 accepted / 1 rejected); `B`, `C`, `E` = all-lines count / pattern-matching
count (equal and non-zero = pass); `D` = evidence-path resolution (1 = a path failed `test -s`).

```text
complete: A=0 B=1/1 C=1/1 E=1/1 D=0
duplicate-key: A=1 B=1/1 C=1/1 E=2/2 D=0
empty-command: A=0 B=1/1 C=1/1 E=1/0 D=0        (E unequal = rejected)
exit-zero: A=0 B=1/0 C=1/1 E=1/1 D=0            (B unequal = rejected)
missing-command: A=1 B=1/1 C=1/1 E=0/0 D=0
missing-evidence-path: A=1 B=1/1 C=1/1 E=1/1 D=0
missing-exit-code: A=1 B=0/0 C=1/1 E=1/1 D=0
missing-failing-count: A=1 B=1/1 C=0/0 E=1/1 D=0
missing-failing-names: A=1 B=1/1 C=1/1 E=1/1 D=0
names-count-mismatch: A=0 B=1/1 C=1/1 E=1/1 D=0   (rejected by the classifier leg, C-04)
names-duplicated: A=0 B=1/1 C=1/1 E=1/1 D=0       (rejected by the classifier leg, C-04)
names-unsorted: A=0 B=1/1 C=1/1 E=1/1 D=0         (rejected by the classifier leg, C-04)
no-claim: A=1 B=0/0 C=0/0 E=0/0 D=0               (row not emitted for a non-claiming feature)
none-reported: A=0 B=1/1 C=1/1 E=1/1 D=0
orphan-key: A=1 B=2/2 C=1/1 E=1/1 D=0
two-blocks: A=0 B=2/2 C=2/2 E=2/2 D=0
two-blocks-missing-key: A=1 B=2/2 C=2/2 E=2/2 D=0
unresolved-evidence-path: A=0 B=1/1 C=1/1 E=1/1 D=1 (D = rejected)
zero-failing: A=0 B=1/1 C=1/0 E=1/1 D=0           (C unequal = rejected)
```

Verdict: every accepted shape passes the shell checks; every shell-checkable invalid shape is rejected
by at least one check; the three names-leg negatives are rejected by the fixture classifier (S-4).

## S-3 — The owner defines the block form once, the carrier projects it (executed)

```bash
grep -n "The red-run record" shared/workflow/acceptance-hardening.md .specify/shared/workflow/acceptance-hardening.md
cmp shared/workflow/acceptance-hardening.md .specify/shared/workflow/acceptance-hardening.md && echo identical
grep -cE '^## Red-run record — |^red_run_' templates/verification-log-template.md
```

```text
shared/workflow/acceptance-hardening.md:142:### The red-run record — five fields, one labeled block per red-first observation
.specify/shared/workflow/acceptance-hardening.md:142:### The red-run record — five fields, one labeled block per red-first observation
identical
6
EXIT=0
```

## S-4 — The fixture matrix classifies every state (executed)

```bash
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py -q
```

```text
..........                                                               [100%]
10 passed in 6.38s
EXIT=0
```

## S-5 — A feature making no red-first claim owes no block and no gate row (executed)

```bash
grep -cE '^## Red-run record — ' tests/fixtures/red-run-evidence/no-claim/verification.md
```

```text
0
EXIT=1
```

(`grep -c` exits 1 on zero matches — the reading `0` labeled blocks is the expected correct state,
never an empty block.)

```bash
grep -n "^- GATE-5" .specify/specs/<this-feature-with-no-claim>/tasks.md
```

The placeholder is a premise the quickstart itself declares as not created by the plan; no
non-claiming feature exists in this tree. The deciding artifact is the template's emission condition,
which the run verified in place:

```text
emit only when the feature claims red-first; a feature making no claim deletes this row
```

Contrast (the claiming side): this feature's own `tasks.md` carries exactly `1` GATE-5 row.

## S-6 — This feature's own red-first claim resolves to its own labeled block (executed; dogfooding)

```bash
grep -cE '^## Red-run record — ' .specify/specs/116-red-run-evidence/verification.md
awk '<block scan>' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_exit_code=' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_failing_count=' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_command=' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_command=.+' .specify/specs/116-red-run-evidence/verification.md
grep -oE '^red_run_evidence_path=.*' .specify/specs/116-red-run-evidence/verification.md
```

```text
1
block_scan_exit=0
1
1
1
1
1
1
red_run_evidence_path=.specify/specs/116-red-run-evidence/test-evidence/red-first-guard-run.txt
evidence_path exists and non-empty: .specify/specs/116-red-run-evidence/test-evidence/red-first-guard-run.txt
```

The block was captured at the T006 red run (not reconstructed); its evidence path resolves inside this
spec directory and is non-empty.