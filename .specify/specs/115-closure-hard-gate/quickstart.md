# Quickstart — Closure Hard Gate（闭合硬门）

**Feature**: 115 | **Spec**: `requirements.md` | **Plan**: `plan.md` | **Measured**: 2026-11-30, this worktree
**Rule for this page**: every example below is either **(a) executed once during `/speckit.plan` with its real output pasted verbatim**, or **(b) pinned by a named contract test**, with its premises listed per example. A file-level disclaimer would silently vouch for unrun examples, so each example carries its own status line.

Paths are repo-relative; run from the repository root. `SPECKIT_PYTHON=/usr/local/bin/python3` is this worktree's interpreter (the repo's Python ladder). Outputs below are pasted from the named transcripts under `test-evidence/` without elision.

---

## S-1 — Accept tree: the execution-side reading and the persisted payload (route a: executed)

Premises: fixture `tests/fixtures/acceptance-hardening/positive` exists (Feature 081); engine unchanged (C-201 hash pin); `.specify/.tmp/` is a sanctioned ignored temp root.

```bash
mkdir -p .specify/.tmp/plan-115-quickstart
python3 scripts/python/closure-acceptance-check.py \
  --spec-dir tests/fixtures/acceptance-hardening/positive \
  --json-out .specify/.tmp/plan-115-quickstart/closure-verdict.json
```

Real output (executed 2026-11-30T08:50Z; transcript `test-evidence/plan-engine-contract.txt`):

```text
verdict: accept
spec_dir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/115-closure-hard-gate/tests/fixtures/acceptance-hardening/positive
flow_class: execution
claimed_status: Planned
final_path: pass=1 blocked=0 deferred=0 partial=0 fail=0 unknown=0 total=1
reason: none
EXIT=0
```

The payload file exists after the run; selected keys (exact projection recorded in `test-evidence/plan-payload-projections.txt`):

```json
{
  "verdict": "accept",
  "reasons": [],
  "waived": [],
  "claimed_status": "Planned",
  "claimed_status_source": "/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/115-closure-hard-gate/tests/fixtures/acceptance-hardening/positive/feature-detail.md",
  "flow_class": "execution",
  "completion_conditions": {
    "every_final_path_pass": true,
    "no_open_rows": true,
    "smoke_record_pass": true,
    "status_row_per_criterion": true
  },
  "final_path": {
    "blocked": 0,
    "deferred": 0,
    "fail": 0,
    "partial": 0,
    "pass": 1,
    "total": 1,
    "unknown": 0
  }
}
```

Reading: on this tree the stage may proceed to the flip and the completion signal (C-103); the stage return names the payload path and `verdict`.

## S-2 — Block tree: the close-out is forbidden (route a: executed)

Premises: fixture `tests/fixtures/acceptance-hardening/smoke-mutation` — its own header states the smoke record (command / exit code / evidence path) is **absent** while the claimed status is `Implemented`; same engine and temp root as S-1.

```bash
python3 scripts/python/closure-acceptance-check.py \
  --spec-dir tests/fixtures/acceptance-hardening/smoke-mutation \
  --json-out .specify/.tmp/plan-115-quickstart/closure-verdict-block.json
```

Real output (executed 2026-11-30T08:50Z; transcript `test-evidence/plan-engine-contract.txt`):

```text
verdict: block
spec_dir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/115-closure-hard-gate/tests/fixtures/acceptance-hardening/smoke-mutation
flow_class: execution
claimed_status: Implemented
final_path: pass=1 blocked=0 deferred=0 partial=0 fail=0 unknown=0 total=1
reason: status-claims-implemented-but-blocked
EXIT=1
```

The written payload's selected keys (exact projection recorded in `test-evidence/plan-payload-projections.txt`):

```json
{
  "verdict": "block",
  "reasons": [
    {
      "code": "status-claims-implemented-but-blocked",
      "target": ""
    }
  ],
  "waived": [],
  "claimed_status": "Implemented",
  "flow_class": "execution",
  "completion_conditions": {
    "every_final_path_pass": true,
    "no_open_rows": true,
    "smoke_record_pass": false,
    "status_row_per_criterion": true
  }
}
```

Reading: per C-104 the stage writes `Implemented` on neither carrier, emits no `IMPLEMENT-DONE`, and returns an `ANOMALY:` line naming the payload pointer and the emitted reasons. The payload file is still written — a `block` verdict is a record, not a failed run.

## S-3 — Input defect: exit 2 is never `accept` (route a: executed)

Premises: an empty spec directory under the sanctioned temp root (no `requirements.md`); same engine.

```bash
mkdir -p .specify/.tmp/plan-115-quickstart/empty-spec
python3 scripts/python/closure-acceptance-check.py \
  --spec-dir .specify/.tmp/plan-115-quickstart/empty-spec \
  --json-out .specify/.tmp/plan-115-quickstart/closure-verdict-input.json
```

Real output (executed 2026-11-30T08:50Z; transcript `test-evidence/plan-engine-contract.txt`):

```text
closure-acceptance-check: input error: required input not found: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/115-closure-hard-gate/.specify/.tmp/plan-115-quickstart/empty-spec/requirements.md
EXIT=2
```

Reading: exit `2` writes **no** payload file and is an input defect (C-105) — repair the input and re-run on the same tree; it is not `block`, not `accept`.

## S-4 — Driver U4: the double reading of the close-out (route b: pinned by contract test)

This is a driver procedure, not a single CLI call: it reads the payload S-1/S-2 produced and re-runs the engine on the implement close-out commit.

```bash
# (1) read the recorded payload and its reading identity
grep -E 'CLOSURE_READING_(COMMIT|TREE_STATE|AT)' "$EVIDENCE_DIR/stage-evidence-index.md"
cat "$EVIDENCE_DIR/closure-verdict.json"
# (2) independent re-run on the exact tree of the implement close-out commit.
#     The driver's U4 runs with the close-out commit as the checked-out tree;
#     when the worktree has moved on, materialize the close-out tree elsewhere
#     (e.g. a separate worktree) instead of checking out over the live tree.
git rev-parse HEAD   # must equal the implement close-out commit recorded by the stage
python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/<key> --json-out "$EVIDENCE_DIR/u4-rerun.json"
# (3) when the recorded payload's `waived` is non-empty, reproduce it per entry:
#     --waive CODE:TARGET (one flag per recorded entry)
```

Premises (not runnable at plan time — no implement close-out exists yet): a payload at `$EVIDENCE_DIR/closure-verdict.json` written by the execution side, with its reading identity rows (`CLOSURE_READING_COMMIT` / `CLOSURE_READING_TREE_STATE` / `CLOSURE_READING_AT`) in `$EVIDENCE_DIR/stage-evidence-index.md`; a commit representing the implement close-out tree; the recorded `waived` set; the unchanged engine (C-201). `EVIDENCE_DIR` = `<spec-dir>/test-evidence` (driver skeleton definition: `stage-prompts.md:20`). The re-run's capture channel is a distinct path (`$EVIDENCE_DIR/u4-rerun.json` below) or stdout — never the fixed payload file (C-107 element 3).
Pinned by: `tests/contract/test_closure_hard_gate.py::test_u4_additive_readings_present` — asserts the driver paragraph carries the C-107 elements (1)–(5): payload read with its identity check (missing / empty / unparsable / identity-absent-or-mismatched), verdict check, independent re-run with waiver reproduction, identity-matched verdict-only comparison, and the U4 reading record — plus the owner pointer (C-107/C-112).

Reading: either reading missing, empty, unparsable, identity-absent-or-mismatched, non-`accept`, or the two verdicts disagreeing ⇒ stage incomplete, named, next stage not dispatched (C-108).

## S-5 — Stability checks: mirrors and per-tool copies (route a: executed baseline)

Premises: clean tree at the clarify close-out commit `6a8757bea6fc619dc914fc9fcb9267b554b23198`; after the source edits these are re-run and judged as **no NEW drift** against this baseline (`plan.md` § Mirror Obligations).

```bash
python3 scripts/python/sync-mirrors.py --check
python3 scripts/python/regen-command-copies.py --check
```

Real output (executed 2026-11-30T08:50Z; verbatim transcripts `test-evidence/plan-mirror-baseline.txt`, `plan-command-copies-baseline.txt`):

```text
CMD=python3 scripts/python/sync-mirrors.py --check
DATE=2026-11-30T08:50:28Z
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (440 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (140 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (137 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (134 files, byte-identical)
EXIT=0
```

```text
CMD=python3 scripts/python/regen-command-copies.py --check
DATE=2026-11-30T08:50:29Z
OK: all per-tool command copies match the source templates.
EXIT=0
```

Reading: after the edits, `--check` is expected to stay exit 0 once `sync-mirrors.py --write` and `regen-command-copies.py` have run — a non-zero exit names the drifted pair, never silently republished.

## S-6 — Declared fan-out containment (route b: pinned by contract test; runs at implement close-out)

```bash
bash scripts/bash/run-tests.sh tests/contract/test_closure_hard_gate.py -q
```

Premises (not runnable at plan time — the guard module does not exist yet): `verification.md` carries `HARD_GATE_BASE_SHA=6a8757bea6fc619dc914fc9fcb9267b554b23198` (clarify close-out) and `HARD_GATE_END_SHA` — one row written twice: the implement stage writes the last content commit (pre-flight reading), the driver U4 rewrites it to the implement close-out commit before the authoritative reading (C-204 / C-107 element (6)); the declared fan-out classes are C-204's (with the derivation equality of C-205).
Pinned by: `tests/contract/test_closure_hard_gate.py::test_declared_fanout_containment` — reads both SHA rows, computes `git diff --name-status <base>..<end>` over the closed interval only (asserting nothing about any commit after `end`; the unbounded `end..HEAD` tail was removed by user adjudication on 2026-12-07), and fails loudly if either row is missing (never degrades to the live worktree). The in-set invariants pinned by `test_in_set_structural_invariants` cover all six declared classes (copy parity, driver-reference literals, new-test name set, status-carrier cells, spec-directory slice incl. `tasks.md` sigil-only changes, stage-accounting shapes) and additionally read `HARD_GATE_IMPLEMENT_ENTRY_SHA` from `notes/pre-change-measurements.md` (loud failure when absent) for the spec-directory implement-slice invariant (C-205).

Reading: a path outside the declared classes (first of all the engine script, the sentinel declaration, or any existing test/fixture) fails the guard; a clean run prints the judged entry count and the declared set size.

## Teardown (route a: executed)

Premises: only this page's scratch lives under the directory being removed.

```bash
rm -rf .specify/.tmp/plan-115-quickstart
```

Executed 2026-11-30; `.specify/.tmp/` is git-ignored (`.specify/.gitignore:30`), so the removal changes no tracked path.