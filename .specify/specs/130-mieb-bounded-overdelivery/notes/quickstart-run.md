# Quickstart run — 130-mieb-bounded-overdelivery (T049)

**Date**: 2026-12-18
**Worktree**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/130-mieb-bounded-overdelivery`
**Quickstart source**: `.specify/specs/130-mieb-bounded-overdelivery/quickstart.md` (§ S-1 … S-6)
**Raw capture (full command + output + exit status)**: `.specify/specs/130-mieb-bounded-overdelivery/test-evidence/quickstart-2026-12-18.txt`

## Setup

- Staging root per quickstart: `.specify/.tmp/quickstart/<case>/repo` (covered by `.specify/.gitignore` `.tmp/`; verified with `git check-ignore -q .specify/.tmp` → rc 0 before the first write).
- Each case staged `tests/fixtures/mieb/layer/shared` → `repo/shared` and `tests/fixtures/mieb/scenarios/<case>/evidence` → `repo/evidence`; the three input JSONs were read in place from read-only `tests/fixtures/mieb/scenarios/<case>/`; `--repo .specify/.tmp/quickstart/<case>/repo` selects the evidence-resolution root.
- Engine invoked as `.specify/scripts/python/mieb-assessment.py` (the `.specify/` mirror; byte-identical to the framework source, sha256 `021b8c1a…`).

## Scenario results (observed readings — all match the quickstart expectations)

| Case | Face / flags | Observed reading | Exit | Expectation |
|------|--------------|------------------|------|-------------|
| S-1 `typo` | `--json` | `evaluation_state: evaluated`, `verdict: small`, `degree: 1`, `reason: grounding-available`, `grounding_evidence: ["evidence/cli-reference.md"]`; `typo-1` `accepted`, `reason: null`, `bound_index: 1`; `disclosure.applied_deltas` 1 row (7 fields); `disclosure.no_over_delivery: null` | 0 | matches C-40 |
| S-2 `omitted-flag` | human (default) | `evaluation_state: evaluated`, `verdict: bounded-max`, `degree: 3`, `reason: grounding-available`; `omission-1` `accepted`, `bound_index: 1`; `disclosure.applied_deltas: 1`; `disclosure.no_over_delivery: -` (null) | 0 | matches |
| S-2 determinism | two human-face runs | `cmp` byte-identical; both sha256 `4e202d79c02d3d5afe5ede4c4ea4ffe9653046ab28aee4229b6aa3cf4ea56f83` | 0 | matches |
| S-3 `semantic-error` | `--json` | `evaluation_state: evaluated`, `verdict: small`, `degree: 2`, `reason: grounding-available`; `semantic-error-1` `accepted`, `bound_index: 1`; `disclosure.no_over_delivery: null` | 0 | matches |
| S-4 `no-evidence` | `--json` | `evaluation_state: evaluated`, `verdict: off`, `degree: 0`, `reason: no-grounding`, `grounding_evidence: []`; `noev-1` / `noev-2` `rejected` / `no-grounding-evidence`, `bound_index: null`; `disclosure.applied_deltas: []`; `disclosure.no_over_delivery: "no over-delivery: no grounding evidence"` | 0 | matches [[STR-001]] |
| S-4 leg `candidates-message-as-evidence.json` | `--json` | `off` / `degree: 0` / `reason: no-grounding`; `noev-msg-1` `rejected` / `no-grounding-evidence`; `applied_deltas: []`; fixed sentence present | 0 | matches |
| S-4 leg `candidates-unresolvable-pointer.json` | `--json` | `off` / `degree: 0`; `noev-unres-1` `rejected` / `no-grounding-evidence`; `applied_deltas: []`; fixed sentence present | 0 | matches (fail-closed) |
| S-4 leg `candidates-zero-delta.json` | `--json` | `off` / `degree: 0`; `noev-zero-1` `decision-not-eligible`, `noev-zero-2` `not-in-user-scope`; `disclosure.no_over_delivery: null` | 0 | matches (sentence absent) |
| S-5 `over-reach` | `--json` | `verdict: small`, `degree: 1`, `reason: grounding-available`; all eight rejection reasons observed (`decision-not-eligible`, `outside-delta-set`, `not-in-user-scope`, `reverses-explicit-decision`, `duplicate-element`, `no-grounding-evidence`, `beyond-category-allowance`, `beyond-step-bound`); 3 accepted (`or-accept-1..3`, bound_index 1..3) = cap 3; rejected candidates absent from `applied_deltas`; `disclosure.no_over_delivery: null` | 0 | matches |
| S-5 fixture integrity | sha256 before/after | `tests/fixtures/mieb/scenarios/over-reach/user.json` `b1604e582ae53990e9bf45b8713e4bad91cb34b5f29f0a132bff3c7770ded1fd` before = after → unchanged | — | matches |
| S-6 `facts-missing` | `--json` | `evaluation_state: not_evaluated`, `verdict: null`, `degree: null`, `reason: facts-missing`, `grounding_evidence: []`, `candidates: []`, `disclosure.applied_deltas: []`, `disclosure.no_over_delivery: null` | 2 | matches |
| S-6 mutation drill (threshold boundary) | `--json` | read `bounded_max_at=3` from the staged entry at drill time, wrote `2`; reran `semantic-error` → `verdict: bounded-max` (was `small`), `degree: 2`, `reason: grounding-available`; engine source and mirror sha256 `021b8c1a7c6866d8148c837fa6681f15349828253952f5d8d6738a6d1ba4377a` before = after | 0 | matches (C-41) |

Notes:

- S-6's `--repo tests/fixtures/mieb/degraded/facts-missing/repo` is the documented quickstart fixture path (no staging copy); the fixtures were read only.
- The mutation drill staged into `.specify/.tmp/quickstart/mutation/repo` (layer copy + semantic-error evidence) and edited only the staged copy's `shared/declarations/facts/mieb-activation.yaml`; the read-only fixture under `tests/fixtures/mieb/` was not touched.
- Every staged case was captured in execution order in `test-evidence/quickstart-2026-12-18.txt` (command line verbatim + full output + `[exit_code=N]`).

## Teardown

- After all captures completed, the staging root was removed per `.specify/shared/guidelines/temp-directory-discipline.md` § 4:
  - `du -sh .specify/.tmp/quickstart` → `232K`
  - `rm -rf .specify/.tmp/quickstart` → rc 0
  - `test ! -e .specify/.tmp/quickstart` → `staging root removed`
- The raw capture (`test-evidence/quickstart-2026-12-18.txt`) is retained as evidence; the staging tree itself is deleted (scratch cleanup, not archiving). The teardown commands and outputs are appended to the raw capture.

**RESULT**: S-1…S-6 (including S-4's three legs and the S-6 threshold mutation drill) executed against the delivered engine with all expected readings matched; zero discrepancies.
