# Pre-change measurements — Closure Hard Gate（闭合硬门）

**Scope**: every reading taken **before** the first source edit of this implement stage, so that every
later reading is judged against it. Readings are taken from this worktree at the implement entry commit.

**Capture rule**: each row carries the command, the real output (verbatim), the exit status and the
ISO date (UTC) of the run. A row that cannot name its command and exit status is not a row.

## Rows

### Engine and sentinel SHA-256 (C-201 pins)

```text
DATE=2026-12-07T12:16:20Z
CMD=sha256sum scripts/python/closure-acceptance-check.py shared/declarations/facts/driver-completion-sentinels.yaml
ce28636c96f15eb8ebc3cf27004f4b3d1cb501e7acbe63a3cf43f08a28fe50cc  scripts/python/closure-acceptance-check.py
892a232a7c1ec37df504ca2d945496b5dead1a267f635a47dd299646b154f8b7  shared/declarations/facts/driver-completion-sentinels.yaml
EXIT=0
```

Both values equal the C-201 literals; the guard module pins them.

### Mirror pair baseline (`sync-mirrors.py --check`)

```text
DATE=2026-12-07T12:16:20Z
CMD=python3 scripts/python/sync-mirrors.py --check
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

Baseline: every pair byte-identical, zero drift. The criterion for later readings is **no NEW drift**.

### Per-tool command copies baseline (`regen-command-copies.py --check`)

```text
DATE=2026-12-07T12:16:20Z
CMD=python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
EXIT=0
```

### Fixed-name census over the framework-source scan domain (C-110 / C-203)

```text
DATE=2026-12-07T12:16:20Z
CMD=grep -rn "closure-verdict.json" shared/ skills/ templates/ | wc -l
0
EXIT=0
```

Baseline: **0** sites. After the edits the census MUST be exactly **2** — the C-101 owner subsection and
the C-107 driver U4 paragraph.

### Requirement / success-criterion counts

```text
DATE=2026-12-07T12:16:20Z
CMD=grep -cE '^\- \*\*FR-[0-9]{3}\*\*:' .specify/specs/115-closure-hard-gate/requirements.md
6
CMD=grep -cE '^\- \*\*SC-[0-9]{3}\*\*:' .specify/specs/115-closure-hard-gate/requirements.md
6
EXIT=0
```

### Clause counts (line-anchored `**C-NNN**` definition lines, per contract file)

```text
DATE=2026-12-07T12:16:20Z
CMD=grep -cE '^\*\*C-[0-9]+' .specify/specs/115-closure-hard-gate/contracts/hard-gate-obligations.contract.md
12
CMD=grep -cE '^\*\*C-[0-9]+' .specify/specs/115-closure-hard-gate/contracts/stability-boundary.contract.md
8
EXIT=0
```

Total **20** clauses. The trap form `grep -c 'C-'` also counts in-body citations and is not the unit.

### Base commit existence (C-204 `HARD_GATE_BASE_SHA`)

```text
DATE=2026-12-07T12:16:20Z
CMD=git rev-parse 6a8757bea6fc619dc914fc9fcb9267b554b23198
6a8757bea6fc619dc914fc9fcb9267b554b23198
EXIT=0
```

### Reused fixtures (C-208)

```text
DATE=2026-12-07T12:16:20Z
CMD=ls tests/fixtures/acceptance-hardening/positive tests/fixtures/acceptance-hardening/smoke-mutation
tests/fixtures/acceptance-hardening/positive:
feature-detail.md
feature-registry.md
plan.md
requirements.md
tasks.md
test-evidence
verification.md

tests/fixtures/acceptance-hardening/smoke-mutation:
feature-detail.md
feature-registry.md
plan.md
requirements.md
tasks.md
verification.md
EXIT=0
```

### The owner page's four conditions — verbatim (C-102)

```text
### `Planned → Implemented` is four conjunctive conditions

All four MUST hold. Three of four is `Blocked`.

1. `tasks.md` has zero open rows — no `[ ]` and no `[>]`.
2. Every success criterion has a status row in `verification.md` (see § Verification Vocabulary).
3. **Every `final`-path criterion's status is `pass`.**
4. The feature's smoke record is `pass` (command, exit code `0`, evidence path present — see § Verification
   Vocabulary).
```

### The owner page's four `Blocked` transitions — verbatim (C-102)

```text
| From | To | Allowed | Condition |
|------|----|---------|-----------|
| `Planned` | `Blocked` | yes | tasks are closed but at least one `final`-path criterion is not `pass` |
| `Blocked` | `Implemented` | yes | the blocker is lifted **and** every `final`-path criterion is `pass` |
| `Blocked` | `Ready for Review` | **no — illegal** | a blocked feature has not earned review; it must re-enter through `Implemented` |
| `Implemented` | `Blocked` | yes, narrow | **audit correction only**, and it MUST cite the evidence that makes the claim false |
```

### Implement entry commit (C-205 spec-directory implement-slice referent)

```text
DATE=2026-12-07T12:16:20Z
CMD=git rev-parse HEAD
d916a57ecb8aa7faab7efd1b3acfd18da17c8fd3
EXIT=0
```

HARD_GATE_IMPLEMENT_ENTRY_SHA=d916a57ecb8aa7faab7efd1b3acfd18da17c8fd3

The spec-directory implement-slice invariant reads this row: between this commit and
`HARD_GATE_END_SHA`, only `verification.md`, `coverage-baseline.txt`, `notes/`, `test-evidence/` and
`tasks.md` may change inside this spec directory, and inside `tasks.md` only task-row sigils plus a
`[~]` row's trailing `<!-- deferred: <reason> -->` comment.
