# Quickstart Run — 118-implement-branch-traceability (T020)

Implementation-time execution of `quickstart.md` scenarios 1–7, run end to end against
the fixture base tree in a scratch root with teardown. Scenario 8's three legs are carried
by T019 (drill), T021 (self-application) and T022 (name-level regression).

Raw capture: `test-evidence/t020-quickstart-raw.txt` (byte-for-byte source of this note).

```text
# Quickstart run — scenarios 1-7 (T020)

Executed end to end against the fixture trees under a scratch root; every scratch
tree is torn down at the end of this run. Commands run the real checker surface.

### Scenario 1 — no anchor → named red
declared_branch_counts=declared=1 traced=0 untraceable=1
declared_branch_untraceable=DB-d3bbec08d1c5@src/demo.py:7 (adds the non-positive render path)
declared_branch_inventory=spec/test-evidence/declared-branches.json
EXIT=1

### Scenario 2 — anchor added → green
declared_branch_counts=declared=1 traced=1 untraceable=0
declared_branch_untraceable=none
declared_branch_inventory=spec/test-evidence/declared-branches.json
EXIT=0

### Scenario 3 — dangling and out-of-grammar anchors
declared_branch_counts=declared=1 traced=0 untraceable=1
declared_branch_untraceable=DB-d3bbec08d1c5@src/demo.py:7 (adds one behavioral branch to the demo subject, anchors: FR-999 TASK-007)
declared_branch_inventory=spec/test-evidence/declared-branches.json
EXIT=1

### Scenario 4a — unclassified candidate
declared_branch_counts=not-evaluated (ledger-error: 1 violation(s))
[stderr] ledger validation: candidate DB-d3bbec08d1c5 has no ledger entry
declared-branch-check: ledger-error: 1 violation(s)
EXIT=2

### Scenario 4b — unknown candidate id
declared_branch_counts=not-evaluated (ledger-error: 2 violation(s))
[stderr] ledger validation: unknown candidate_id DB-000000000000
ledger validation: candidate DB-d3bbec08d1c5 has no ledger entry
declared-branch-check: ledger-error: 2 violation(s)
EXIT=2

### Scenario 5 — same-tree replay
declared_branch_counts=declared=1 traced=1 untraceable=0
declared_branch_untraceable=none
declared_branch_inventory=spec/test-evidence/declared-branches.json
run1 EXIT=0 / run2 EXIT=0; comparable projection identical: True

### Scenario 6 — mirror dedup
collect paths: ['skills/internal/demo/SKILL.md']
declared_branch_counts=declared=1 traced=1 untraceable=0
declared_branch_untraceable=none
declared_branch_inventory=spec/test-evidence/declared-branches.json
EXIT=0

### Scenario 7a — dirty entry baseline
declared_branch_counts=not-evaluated (first-capture-failure: baseline_tree_clean=dirty — the entry tree was not clean, so the change set cannot be trusted)
[stderr] declared-branch-check: first-capture-failure: baseline_tree_clean=dirty — the entry tree was not clean, so the change set cannot be trusted
EXIT=2

### Scenario 7b — missing entry-baseline row
declared_branch_counts=not-evaluated (first-capture-failure: verification.md carries no baseline_commit row)
[stderr] declared-branch-check: first-capture-failure: verification.md carries no baseline_commit row
EXIT=2

Teardown: scratch root removed: /storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/118-implement-branch-traceability/.specify/.tmp/t020
SCENARIO-VERDICT: all seven scenarios met their declared reading
```
