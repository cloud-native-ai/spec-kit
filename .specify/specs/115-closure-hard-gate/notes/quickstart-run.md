# Quickstart run — Closure Hard Gate（闭合硬门）

**Scope**: the executed transcripts of quickstart S-1…S-3 at implement time — the accept fixture
(`tests/fixtures/acceptance-hardening/positive`), the block fixture
(`tests/fixtures/acceptance-hardening/smoke-mutation`) and an empty spec directory under the
sanctioned ignored root `.specify/.tmp/implement-115-quickstart/` — plus the teardown.

**Capture rule**: each row carries the command, the real output (verbatim), the exit status and the
ISO date (UTC) of the run. The payloads this run produces are kept at
`test-evidence/smoke-closure-verdict.json` (accept) and `test-evidence/smoke-closure-verdict-block.json`
(block); the exit-2 input-defect reading writes no payload.

## Rows

<!-- rows appended below, oldest first -->
### T010 — S-1…S-3 executed — 2026-12-07T12:27Z (payload mtime)

#### S-1 — accept fixture

```text
CMD=python3 scripts/python/closure-acceptance-check.py --spec-dir tests/fixtures/acceptance-hardening/positive --json-out .specify/specs/115-closure-hard-gate/test-evidence/smoke-closure-verdict.json
verdict: accept
spec_dir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/115-closure-hard-gate/tests/fixtures/acceptance-hardening/positive
flow_class: execution
claimed_status: Planned
final_path: pass=1 blocked=0 deferred=0 partial=0 fail=0 unknown=0 total=1
reason: none
EXIT=0
```

Payload projection (`test-evidence/smoke-closure-verdict.json`):

```json
{
  "verdict": "accept",
  "reasons": [],
  "waived": [],
  "claimed_status": "Planned",
  "flow_class": "execution",
  "completion_conditions": {
    "every_final_path_pass": true,
    "no_open_rows": true,
    "smoke_record_pass": true,
    "status_row_per_criterion": true
  },
  "final_path": {"blocked": 0, "deferred": 0, "fail": 0, "partial": 0, "pass": 1, "total": 1, "unknown": 0}
}
```

#### S-2 — block fixture

```text
CMD=python3 scripts/python/closure-acceptance-check.py --spec-dir tests/fixtures/acceptance-hardening/smoke-mutation --json-out .specify/specs/115-closure-hard-gate/test-evidence/smoke-closure-verdict-block.json
verdict: block
spec_dir: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/115-closure-hard-gate/tests/fixtures/acceptance-hardening/smoke-mutation
flow_class: execution
claimed_status: Implemented
final_path: pass=1 blocked=0 deferred=0 partial=0 fail=0 unknown=0 total=1
reason: status-claims-implemented-but-blocked
EXIT=1
```

Payload projection (`test-evidence/smoke-closure-verdict-block.json`):

```json
{
  "verdict": "block",
  "reasons": [{"code": "status-claims-implemented-but-blocked", "target": ""}],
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

The payload is written on `block` — a `block` verdict is a record, not a failed run (C-104).

#### S-3 — input defect (C-105 evidence, not an SC-001 fixture class)

```text
CMD=python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/.tmp/implement-115-quickstart/empty-spec --json-out .specify/.tmp/implement-115-quickstart/closure-verdict-input.json
closure-acceptance-check: input error: required input not found: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/115-closure-hard-gate/.specify/.tmp/implement-115-quickstart/empty-spec/requirements.md
EXIT=2
```

Directory listing after the run: `empty-spec` only — **no payload file was written**.

#### S-3b — the same input defect against a pre-existing stale payload

```text
CMD=cp .specify/specs/115-closure-hard-gate/test-evidence/smoke-closure-verdict-block.json .specify/.tmp/implement-115-quickstart/closure-verdict.json && sha256sum .specify/.tmp/implement-115-quickstart/closure-verdict.json
5fe70e52dbf221c17c247f350b0e0f5883266ee7541ffcdf6298846bfc1d967e  .specify/.tmp/implement-115-quickstart/closure-verdict.json

CMD=python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/.tmp/implement-115-quickstart/empty-spec --json-out .specify/.tmp/implement-115-quickstart/closure-verdict.json
closure-acceptance-check: input error: required input not found: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/115-closure-hard-gate/.specify/.tmp/implement-115-quickstart/empty-spec/requirements.md
EXIT=2

CMD=sha256sum .specify/.tmp/implement-115-quickstart/closure-verdict.json
5fe70e52dbf221c17c247f350b0e0f5883266ee7541ffcdf6298846bfc1d967e  .specify/.tmp/implement-115-quickstart/closure-verdict.json
```

Reading: exit `2` writes no payload and leaves a pre-existing payload byte-identical. The old payload
is not overwritten and carries no reading identity for this close-out, so it MUST NOT be read as this
close-out's reading (C-105).

#### Teardown

```text
CMD=rm -rf .specify/.tmp/implement-115-quickstart
EXIT=0
```

`.specify/.tmp/` is git-ignored, so the removal changes no tracked path.
