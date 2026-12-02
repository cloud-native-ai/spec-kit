# Close-out Receipt — skills/external push-down batch

- **Run**: `skill:improve-skills` (batch carrier) · run `20261202T0810Z-skills-external-pushdown-batch` · stage `improve` (batch: 18 concurrent seats, one per external skill)
- **Unit census**: one recorded unit — `skill:improve-skills`, executed in batch mode; the 18 seats produced content edits only (no per-seat records), so the root run produced one run-determination record, one exec-quant record and one feedback entry. Evidence was collected once and reused (run `ev-20261202-061410-improve-skills`); no new evidence run.
- **Receipt written at**: 2026-12-02T10:55:06Z (first and only write)
- **Artifact commit**: `d159d4075` — 18 `skills/external/<name>/` units plus mirrors: 8 red→pass conversions, 6 pass→pass further reductions, 4 recorded HC3 exceptions (coaching-skills, create-docs, improve-skills, sdd-loop-driver; all negative deltas), 14 new L2 references/assets. Total controllable 106,739 → 88,883 (−17,856).
- **Records commit**: this commit — carries the record rows below and this receipt.

## Covered records

| Record class | Path | Action | Read-rule owner |
|---|---|---|---|
| Run Determination | `.specify/session/20261202T080129Z-run-determination-skill-improve-skills-20261202t0810z-skills.md` | committed (new) | `scripts/python/run-determination.py` (`--action history`); schema owner `.specify/shared/workflow/feedback-step.md` § Run Determination |
| Exec Quant | `.specify/exec-quant/records/20261202T080130077716Z-29b2de90.json` | committed (new) | `scripts/python/exec-quant.py` |
| Feedback | `.specify/feedback/20261202T080136Z-skill-improve-skills.md` | committed (new) | `scripts/python/feedback-utils.py` — store rules owned by `.specify/shared/workflow/feedback-step.md` |
| This receipt | `.specify/retention/closeout/20261202T105506Z-skills-external-pushdown-batch.md` | committed | `scripts/python/record-retention.py` — retention lane |

## Report

- **Verification**: shape 14/18 pass; red-line 18/18 exit 0; mirrors 456 files byte-identical; full tests/contract+tests/unit vs a clean HEAD worktree — 164 → 160 failures, 0 new, 4 baseline reds now pass (incl. humanize WC-07).
- **Orchestrator repair**: one seat moved the contract-pinned `origin=\`self\`` literal into a reference; restored inline before the clean suite run (test_c8).
- **Outcome**: pending — batch deltas measured, no next-run comparison yet.
- **Deviations**: none — `.specify/trigger/index.json` stays uncommitted (pre-existing change).