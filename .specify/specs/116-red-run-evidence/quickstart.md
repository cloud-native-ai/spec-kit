# Quickstart — Red-Run Evidence（红跑证据一等公民）

**Feature**: 116-red-run-evidence → Feature 116 Red-Run Evidence（红跑证据一等公民）
**Stage**: plan (Phase 1) · **Date**: 2026-11-30

This quickstart lists six verification scenarios. Each command example is in one of two states, stated next to it:

- **executed** — run against the real tree (or a sanctioned scratch sample) during this plan; the full output is saved under `test-evidence/`.
- **disclaimed** — the artifact it exercises is an implementation output of this feature and does not exist yet. The example names the contract test that will pin it and the premises it rests on, so `/speckit.tasks` and `/speckit.implement` re-measure those premises instead of inheriting them.

All commands run from the repository root. No scenario writes tracked repository state; the scratch samples live under `.specify/.tmp/plan-116/` (git-ignored) and the fixtures will live under `tests/fixtures/red-run-evidence/`. Teardown for the executed samples is `rm -rf .specify/.tmp/plan-116/` (scratch only); the fixtures are read-only trees and need no teardown.

## S-1 — Baseline health of the acceptance surface (executed)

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

Full capture: `test-evidence/plan-mirror-baseline.txt`.

```bash
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_acceptance_state_machine.py -q
```

```text
.................                                                        [100%]
17 passed in 6.29s
EXIT=0
```

Full capture: `test-evidence/plan-existing-smoke-guard.txt`.

Premises measured here: the three touched mirror pairs are zero-drift before the edit; the existing smoke-record guard is green, so C-19's "stays green without edit" baseline is real; `SPECKIT_PYTHON=/usr/local/bin/python3` is a pytest-bearing interpreter in this worktree.

## S-2 — The gate check command form judges every block state (executed)

The GATE-5 check designed in `contracts/claim-surfaces.contract.md` § C-16 (checks A–E), executed against labeled-block scratch samples. The block scan is one `awk` pass; B and C compare the count of all key lines with the count of key lines matching the validity pattern; D tests each evidence path; E compares the count of `red_run_command` key lines with the count of lines carrying a non-empty value.

Check A (block scan) as run:

```bash
awk '
function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 }
/^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next }
/^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ }
END { if (n==0 || (inblk && !full())) bad=1; exit bad }
' verification.md
```

The full capture, quoted verbatim from `test-evidence/quickstart-gate-command-form.txt`:

```text
== S-1 single complete block ==
A_rc=0
B_all=1 B_nonzero=1
C_all=1 C_positive=1
D_rc=0

== S-2 two complete blocks ==
A_rc=0
B_all=2 B_nonzero=2
C_all=2 C_positive=2
D_first=0 D_second=0

== S-3 second block missing one key ==
A_rc=1 (1 = rejected, correct)

== S-4 duplicate key in one block, another key absent (flat anchored count still 5) ==
flat_anchored_count=5
A_rc=1 (1 = rejected, correct)

== S-5 exit-zero block ==
B_all=1 B_nonzero=0 (unequal = rejected, correct)

== S-6 zero-failing block ==
C_all=1 C_positive=0 (unequal = rejected, correct)

== S-7 no-claim file (zero blocks) ==
A_rc=1 (1 = rejected when the gate row is present; the row is not emitted for a non-claiming feature)

== S-8 key outside any labeled block ==
A_rc=1 (1 = rejected, correct)

# --- analyze repair round 2026-11-30: check (E) added (command non-empty) ---
# E = all command key lines match ^red_run_command=.+$ ; sample .specify/.tmp/repair-116/empty-command (git-ignored)

== S-9 empty command value ==
A_rc=0
B_all=1 B_nonzero=1
C_all=1 C_positive=1
D_rc=0
E_all=1 E_nonempty=0 (unequal = rejected, correct)
```

Premises measured here: a single block and a two-block file are accepted; a block missing a key, a duplicated key compensating for a missing one (the flat count still reads 5), an orphan key outside any label, an exit-0 block, a zero-failing block and a key present with an empty command value are each rejected; a no-claim file carries no block.

## S-3 — The owner defines the block form once, the carrier projects it (disclaimed)

After implementation, from the repository root:

```bash
grep -n "The red-run record" shared/workflow/acceptance-hardening.md .specify/shared/workflow/acceptance-hardening.md
cmp shared/workflow/acceptance-hardening.md .specify/shared/workflow/acceptance-hardening.md && echo identical
grep -cE '^## Red-run record — |^red_run_' templates/verification-log-template.md
```

Expected after implementation: one subsection heading in the owner, the pair `cmp`-identical, and the carrier's example block (one label line plus the five keys) present.

Disclaimer for these three examples: the owner subsection and the carrier block are implementation outputs of this feature. Premises: § Verification Vocabulary currently carries no red-run content (measured M-04); the carrier template carries no `red_run_` key and no label line (measured M-07); the two pairs are byte-identical now (measured M-12) and `sync-mirrors.py --check` applies to them. Pinned by `tests/contract/test_red_run_record.py::test_owner_definition_elements_present_once`, `::test_owner_mirror_identity`, `::test_owner_validity_rule_and_claim_rule` and `::test_carrier_keys_and_presence_condition`.

## S-4 — The fixture matrix classifies every state (disclaimed)

```bash
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_red_run_record.py -q
```

Expected after implementation: the fixture matrix passes — `complete`, `two-blocks` and `none-reported` accepted; `two-blocks-missing-key` rejected by the per-block scan; each of the five per-field-missing samples rejected naming that field; `empty-command` rejected (key present, value empty); `exit-zero` and `zero-failing` rejected naming the invalid element; `names-count-mismatch`, `names-unsorted` and `names-duplicated` rejected by the names leg; `unresolved-evidence-path` rejected (path present but unresolvable); `duplicate-key` and `orphan-key` rejected by the block scan; `no-claim` produces no block and no rejection; mis-accept count 0.

Disclaimer: the guard module and the fixtures are implementation outputs. Premises: the fixture set is `tests/fixtures/red-run-evidence/{complete,two-blocks,none-reported,two-blocks-missing-key,missing-command,missing-exit-code,missing-failing-count,missing-failing-names,missing-evidence-path,empty-command,exit-zero,zero-failing,names-count-mismatch,names-unsorted,names-duplicated,unresolved-evidence-path,duplicate-key,orphan-key,no-claim}/verification.md` (19 samples); the test-local classifier implements the owner's validity rule (the owner path wins; `data-model.md` § E-1 projects its legs as V1) and is drift-guarded by S-3's structural assertions; the single test entry is the runner. Pinned by `tests/contract/test_red_run_record.py::test_fixture_matrix_classification` and `::test_fixture_misaccept_zero`, whose mutation drill (SC-001) runs in the same stage.

## S-5 — A feature making no red-first claim owes no block and no gate row (disclaimed)

```bash
grep -cE '^## Red-run record — ' tests/fixtures/red-run-evidence/no-claim/verification.md
grep -n "^- GATE-5" .specify/specs/<this-feature-with-no-claim>/tasks.md
```

Expected after implementation: `0` labeled blocks in the no-claim sample (absence is the correct state, not an empty block), and no `GATE-5` row in a non-claiming feature's generated `tasks.md`.

Disclaimer: the no-claim fixture and the conditional gate row are implementation outputs; `<this-feature-with-no-claim>` is a premise placeholder for whichever downstream feature exercises the scenario, and it is not created by this plan. Premises: `templates/tasks-template.md` states the emission condition (the row is deleted when no red-first claim exists); the no-claim fixture carries no label line and no `red_run_` line; absence is never rendered as an empty block (C-09). Pinned by `tests/contract/test_red_run_record.py::test_gate_row_present_and_conditional` and the `no-claim` fixture.

## S-6 — This feature's own red-first claim resolves to its own labeled block (disclaimed; dogfooding)

At implement, this feature's `verification.md` carries its own labeled block, and the full check set (A–E, matching S-2/S-9) passes over it:

```bash
grep -cE '^## Red-run record — ' .specify/specs/116-red-run-evidence/verification.md
awk '
function full() { return c["red_run_command"]==1 && c["red_run_exit_code"]==1 && c["red_run_failing_count"]==1 && c["red_run_failing_names"]==1 && c["red_run_evidence_path"]==1 }
/^## / { if (n>0 && !full()) bad=1; if ($0 ~ /^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next }
/^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) { bad=1; next } split($0, kv, "="); c[kv[1]]++ }
END { if (n==0 || (inblk && !full())) bad=1; exit bad }
' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_exit_code=' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_exit_code=[1-9][0-9]*$' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_failing_count=' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_failing_count=[1-9][0-9]*$' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_command=' .specify/specs/116-red-run-evidence/verification.md
grep -cE '^red_run_command=.+' .specify/specs/116-red-run-evidence/verification.md
grep -oE '^red_run_evidence_path=.*' .specify/specs/116-red-run-evidence/verification.md
```

Expected at implement: at least one labeled block; the block scan exits 0; each key's total count equals its pattern-matching count (A–E full set, including (E) command non-emptiness); the evidence path is inside this spec directory and exists non-empty.

Disclaimer: `verification.md` is an implementation output of this feature; the block must be captured at the moment this feature's contract tests first go red, not reconstructed. Premises: Tests Mode is ON for this feature (PA7); the guard module of S-4 is the red-first subject; the implement run writes both the `notes/red-first-evidence.md` entry and the `verification.md` block (C-13). Pinned by this feature's own generated `GATE-5` row (C-15/C-16) and by `tests/contract/test_red_run_record.py::test_carrier_keys_and_presence_condition` (the block grammar the record follows).