# pkg1-fix1 — 135-path-time-positioning fix record (2026-12-22)

Bounded correction: replace the malformed 43-hex baseline commit string
`ad0130a15034d2949841f56586e26082b82babadc83` with the actual implement-start commit
`ad0130a15034d2949841f56586e26082babadc83` (40-hex; recomputable via `git rev-parse ad0130a15`).

## Failure items (verify-implement-pkg1 verdict=fail)

1. `verification.md:12` `baseline_commit=ad0130a15034d2949841f56586e26082b82babadc83` — 43-hex malformed string, not equal to actual implement-start commit.
2. Same malformed string at `notes/pre-change-measurements.md:4` and `notes/red-first-evidence.md:4`.

## Replacement locations

| File | Line | Before | After |
|------|------|--------|-------|
| `.specify/specs/135-path-time-positioning/verification.md` | 12 | `ad0130a15034d2949841f56586e26082b82babadc83` | `ad0130a15034d2949841f56586e26082babadc83` |
| `.specify/specs/135-path-time-positioning/notes/pre-change-measurements.md` | 4 | `ad0130a15034d2949841f56586e26082b82babadc83` | `ad0130a15034d2949841f56586e26082babadc83` |
| `.specify/specs/135-path-time-positioning/notes/red-first-evidence.md` | 4 | `ad0130a15034d2949841f56586e26082b82babadc83` | `ad0130a15034d2949841f56586e26082babadc83` |

## Verification readings

- Malformed 43-hex string scan (whole worktree, excluding `.git`): 0 hits (`grep` rc=1).
- Malformed 43-hex string scan (`.specify/specs/135-path-time-positioning` subtree): 0 hits (`grep` rc=1).
- Malformed 43-hex string scan (`.specify/features/` and `.specify/features.md`): 0 hits (`grep` rc=1; no matches).
- `verification.md:12` `baseline_commit` extraction: `ad0130a15034d2949841f56586e26082babadc83`, length=40.
- `git rev-parse --verify ad0130a15034d2949841f56586e26082babadc83^{commit}`: rc=0, output `ad0130a15034d2949841f56586e26082babadc83`.
- Correct 40-hex string hits in spec subtree: `verification.md:12`, `notes/pre-change-measurements.md:4`, `notes/red-first-evidence.md:4` (plus pre-existing `test-evidence/e2-baseline-run.txt:5`).
