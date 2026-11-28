# Review-repair record — Feature 113 — 2026-11-28

Scope: review round 1 returned NOT-ACCEPTED (F1 P0, F5/F6 P1). This round repairs exactly
those three items. No implementation code changed, nothing was pushed, and the status stops
at `Implemented` — the `Implemented → Ready for Review` judgement belongs to review round 2.

Entry tree: commit `5df061bc1` (clean worktree).

## F1 (P0) — land the `Planned → Implemented` gate product

Gate inputs re-measured on the current tree:

- Zero open task rows: `[ ]` = 0, `[>` = 0, `[~]` = 0; `[X]` = 49.
- `verification.md` carries `SC-001_status=` … `SC-006_status=` rows; the `final`-path
  criteria (SC-002, SC-003) are both `pass`.
- Exactly one feature smoke record: `smoke_command=`,
  `smoke_exit_code=0`, `smoke_evidence_path=.specify/specs/113-surface-interface-classification/test-evidence/review-smoke.txt`
  (exists, non-empty).
- Closure verdict — the status-landing judgement (output saved verbatim in
  `repair-closeout-check.txt`):

```
verdict: accept
spec_dir: /storage/project/cloud-native-ai/spec-kit/.specify/specs/113-surface-interface-classification
flow_class: execution
claimed_status: Planned
final_path: pass=2 blocked=0 deferred=0 partial=0 fail=0 unknown=0 total=2
reason: none
EXIT=0
```

Both carriers flipped `Planned → Implemented`: `.specify/features.md` row 113 and
`.specify/features/113-surface-interface-classification.md` (`**Status**`,
`## Latest Review`, `## Status Tracking`). Post-flip checker re-run: `claimed_status:
Implemented`, `verdict: accept` (`repair-closeout-confirm.txt`).

## F5 (P1) — machine-contract diff verdict vs its own body

`machine-contract-diff.txt` § Verdict rewritten. It now names the feature's single expected
delta — the declared additive delivery of all 33 command templates gaining exactly one
`classification` frontmatter key (§ 1: 33 of 33, `added=['classification']`, `removed=[]`) —
and states that the pre-existing machine contract (argument sets, exit codes, output schemas,
prompt-level invocation forms) is unchanged except the two recorded substitutions. The
"no other … changed" claim is now true as written. DoD-6, T044 and `verification.md` SC-005
wording aligned to the same reading. No diff was re-measured: § 1's recorded reading is the
body the old verdict contradicted.

## F6 (P1) — full-suite name list rebuilt from a single run

One fresh measurement on the current tree through the single entry (full transcript
`full-suite-repair.txt`):

```
SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/ -q
220 failed, 10550 passed, 3 skipped (89.06s)
plus the runner's declared serial pass: 1 passed, 10780 deselected (18.63s)
EXIT=1
```

`full-final-names.txt` regenerated from that transcript alone (220 ids; exact match against
the transcript's `FAILED` lines verified). The previous list (236 ids) was a stale union —
17 of its ids never occur in the implement-stage transcript (`full-suite-final.txt`, 219
FAILED lines), which is review F6; it is superseded.

Comparison against the committed 229-name baseline (`full-baseline-clean-names.txt`; its
transcript was a fresh-worktree run and is not committed — disclosed limitation):

- **Added: 2** — the ambient registry row
  `tests/integration/test_line_run_behavior.py::test_digest_lists_the_line_while_running_and_renders_nothing_running_after`
  (pre-existing and environmental: the digest reads user-level line-registry/executor-log
  carriers outside the repository; reproduced in isolation with the stale ambient entries)
  and one one-off,
  `tests/contract/test_context_management_readonly.py::test_containment_claims_are_decidable`
  (absent from every earlier transcript; **passes in isolation** — `1 failed, 1 passed`).
- **Removed: 11** — the same disclosed reductions as the implement-stage comparison
  (7 stage-class/wc13 byte-pin re-measurements, 1 docs copy convergence, 3 ordering-variance
  rows).
- The repair transcript and the implement-stage transcript differ by exactly the one one-off
  name; no deterministic Feature-113-caused failing name exists.

Re-run evidence: `full-suite-repair-rerun.txt`. Suite-level instability readings recorded in
`regression.txt`: 229 / 236 / 220 / 219 / 220.

## Verification commands run in this round

| Command | Result | Evidence |
|---|---|---|
| `python3 scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/113-surface-interface-classification --repo .` (pre-flip) | `accept`; `final_path` pass 2/2; `EXIT=0` | `repair-closeout-check.txt` |
| `python3 scripts/python/validate-tasks.py .specify/specs/113-surface-interface-classification/tasks.md` | `PASS` — 0 error(s), 0 warning(s); `EXIT=0` | `repair-validate-tasks.txt` |
| closure checker, post-flip | `accept`; `claimed_status: Implemented`; `EXIT=0` | `repair-closeout-confirm.txt` |
| full suite (single entry) | 220 failed / 10550 passed / 3 skipped; `EXIT=1` | `full-suite-repair.txt` |
| isolated re-run of the two added names | `1 failed, 1 passed`; `EXIT=1` | `full-suite-repair-rerun.txt` |

## Disclosure

- No implementation code, test, template or skill was changed; only this feature's artifacts
  and evidence.
- The historical implement-stage input (`test-evidence/verification-input.md`) was not
  rewritten (SC-005's row there predates the verdict-wording correction; the derived
  acceptance carrier records the corrected reading, same shape as the SC-004 24→26 handling).
- No anomalies encountered; no in-passing repairs.