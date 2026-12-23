# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `130-mieb-bounded-overdelivery` |
| **基准** | `3561d13403b9c05e2a1b9930340d975753261b4c` (`3561d1340`) |
| **目标** | `67f5e60fa27acde433ce0c9ddff42fff3c853062` (`67f5e60fa`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-18T06:01:01Z` |

## 变更概览

```
 .specify/features.md                               |     4 +-
 .specify/features/130-mieb-bounded-overdelivery.md |     9 +-
 .specify/instructions.md                           |     6 +
 .specify/scripts/bash/generate-instructions.sh     |    14 +-
 .specify/scripts/python/mieb-assessment.py         |   910 ++
 .../shared/declarations/facts/mieb-activation.yaml |    80 +
 .specify/shared/definitions/mieb-definitions.md    |   124 +
 .../baseline-failed.txt                            |   285 +
 .../coverage-baseline.txt                          |     2 +-
 .../notes/pre-change-measurements.md               |   455 +
 .../notes/quickstart-run.md                        |    45 +
 .../notes/red-first-evidence.md                    |    19 +
 .../specs/130-mieb-bounded-overdelivery/tasks.md   |   102 +-
 .../test-evidence/closure-verdict.json             |    38 +
 .../test-evidence/coverage-accounting.txt          |    10 +-
 .../test-evidence/final-gates-pkg7.txt             |    72 +
 .../test-evidence/final-gates.txt                  |    94 +
 .../test-evidence/implement-e2-baseline.txt        | 12215 ++++++++++++++++++
 .../test-evidence/implement.jsonl                  |     7 +
 .../test-evidence/mirror-parity.txt                |   104 +
 .../test-evidence/pkg1-targeted-failed-names.txt   |    35 +
 .../test-evidence/pkg1-targeted-run.txt            |  1115 ++
 .../test-evidence/pkg3-targeted-failed-names.txt   |    45 +
 .../test-evidence/pkg3-targeted-run.txt            |  1979 +++
 .../test-evidence/pkg4-targeted-failed-names.txt   |     3 +
 .../test-evidence/pkg4-targeted-run.txt            |   101 +
 .../test-evidence/pkg5-targeted-failed-names.txt   |    59 +
 .../test-evidence/pkg5-targeted-run.txt            |  4909 ++++++++
 .../test-evidence/pkg6-full-failed-names.txt       |   284 +
 .../test-evidence/pkg6-full-run.txt                | 12303 ++++++++++++++++++
 .../test-evidence/pkg6-t048-guard-failed-names.txt |     0
 .../test-evidence/pkg6-targeted-failed-names.txt   |     9 +
 .../test-evidence/pkg6-targeted-run.txt            |   371 +
 .../test-evidence/pkg6-us7-guard-failed-names.txt  |     0
 .../test-evidence/pkg7-closure-reading.json        |    38 +
 .../test-evidence/pkg7-full-failed-names.txt       |   286 +
 .../test-evidence/pkg7-full-run.txt                | 12384 +++++++++++++++++++
 .../test-evidence/pkg7-gate1-attribution.txt       |    58 +
 .../test-evidence/pkg7-targeted-failed-names.txt   |     3 +
 .../test-evidence/pkg7-targeted-run.txt            |   163 +
 .../test-evidence/quickstart-2026-12-18.txt        |   595 +
 .../test-evidence/red-first-2026-12-18.txt         |  4740 +++++++
 .../test-evidence/scope-closure.txt                |   228 +
 .../test-evidence/single-surface.txt               |    71 +
 .../test-evidence/smoke-2026-12-18.txt             |    19 +
 .../test-evidence/stage-evidence-index.md          |    26 +
 .../test-evidence/us1-owner.txt                    |   462 +
 .../test-evidence/us2-evidence.txt                 |    16 +
 .../test-evidence/us3-engine-core.txt              |   604 +
 .../test-evidence/us4-overreach.txt                |    16 +
 .../test-evidence/us5-report.txt                   |    62 +
 .../test-evidence/us6-integration.txt              |   120 +
 .../test-evidence/us7-mutations.txt                |   126 +
 .../test-evidence/us7-scenarios.txt                |   322 +
 .../test-evidence/verbatim-check-implement.txt     |    67 +
 .../130-mieb-bounded-overdelivery/verification.md  |   133 +
 .specify/templates/instructions-template.md        |     6 +
 scripts/bash/generate-instructions.sh              |    14 +-
 scripts/python/mieb-assessment.py                  |   910 ++
 shared/declarations/facts/mieb-activation.yaml     |    80 +
 shared/definitions/mieb-definitions.md             |   124 +
 templates/instructions-template.md                 |     6 +
 .../contract/test_decision_governance_contracts.py |     2 +-
 tests/contract/test_fast_fail_discipline.py        |     4 +-
 tests/contract/test_mieb_declarations.py           |   917 ++
 tests/contract/test_mieb_engine.py                 |  1811 +++
 tests/contract/test_mieb_owner.py                  |  1166 ++
 tests/contract/test_mieb_readonly.py               |   436 +
 tests/contract/test_mieb_scenarios.py              |   863 ++
 tests/contract/test_pinning_distribution.py        |     8 +-
 tests/fixtures/mieb/degraded/README.md             |    28 +
 .../mieb/degraded/agent-incomplete/agent.json      |     1 +
 .../mieb/degraded/agent-incomplete/candidates.json |    11 +
 .../mieb/degraded/agent-incomplete/user.json       |    10 +
 .../mieb/degraded/agent-missing/candidates.json    |    11 +
 .../fixtures/mieb/degraded/agent-missing/user.json |    10 +
 .../mieb/degraded/agent-unreadable/agent.json      |     1 +
 .../mieb/degraded/agent-unreadable/candidates.json |    11 +
 .../mieb/degraded/agent-unreadable/user.json       |    10 +
 .../mieb/degraded/candidate-incomplete/agent.json  |     9 +
 .../degraded/candidate-incomplete/candidates.json  |    10 +
 .../mieb/degraded/candidate-incomplete/user.json   |    10 +
 .../mieb/degraded/candidate-missing/agent.json     |     9 +
 .../mieb/degraded/candidate-missing/user.json      |    10 +
 .../mieb/degraded/candidate-unreadable/agent.json  |     9 +
 .../degraded/candidate-unreadable/candidates.json  |     1 +
 .../mieb/degraded/candidate-unreadable/user.json   |    10 +
 .../mieb/degraded/facts-incomplete/agent.json      |     9 +
 .../mieb/degraded/facts-incomplete/candidates.json |    11 +
 .../shared/declarations/facts/mieb-activation.yaml |     7 +
 .../mieb/degraded/facts-incomplete/user.json       |    10 +
 .../degraded/facts-invalid-cap-range/agent.json    |     9 +
 .../facts-invalid-cap-range/candidates.json        |    11 +
 .../shared/declarations/facts/mieb-activation.yaml |    76 +
 .../degraded/facts-invalid-cap-range/user.json     |    10 +
 .../degraded/facts-invalid-non-integer/agent.json  |     9 +
 .../facts-invalid-non-integer/candidates.json      |    11 +
 .../shared/declarations/facts/mieb-activation.yaml |    76 +
 .../degraded/facts-invalid-non-integer/user.json   |    10 +
 .../facts-invalid-threshold-range/agent.json       |     9 +
 .../facts-invalid-threshold-range/candidates.json  |    11 +
 .../shared/declarations/facts/mieb-activation.yaml |    76 +
 .../facts-invalid-threshold-range/user.json        |    10 +
 .../facts-invalid-unknown-member/agent.json        |     9 +
 .../facts-invalid-unknown-member/candidates.json   |    11 +
 .../shared/declarations/facts/mieb-activation.yaml |    76 +
 .../facts-invalid-unknown-member/user.json         |    10 +
 .../mieb/degraded/facts-missing/agent.json         |     9 +
 .../mieb/degraded/facts-missing/candidates.json    |    11 +
 .../mieb/degraded/facts-missing/repo/notes.md      |     4 +
 .../fixtures/mieb/degraded/facts-missing/user.json |    10 +
 .../mieb/degraded/facts-unreadable/agent.json      |     9 +
 .../mieb/degraded/facts-unreadable/candidates.json |    11 +
 .../mieb-activation.yaml/unreadable-marker.txt     |     4 +
 .../mieb/degraded/facts-unreadable/user.json       |    10 +
 .../mieb/degraded/user-incomplete/agent.json       |     9 +
 .../mieb/degraded/user-incomplete/candidates.json  |    11 +
 .../mieb/degraded/user-incomplete/user.json        |     4 +
 .../fixtures/mieb/degraded/user-missing/agent.json |     9 +
 .../mieb/degraded/user-missing/candidates.json     |    11 +
 .../mieb/degraded/user-unreadable/agent.json       |     9 +
 .../mieb/degraded/user-unreadable/candidates.json  |    11 +
 .../mieb/degraded/user-unreadable/user.json        |     1 +
 .../shared/declarations/facts/mieb-activation.yaml |    76 +
 .../shared/declarations/facts/mieb-activation.yaml |    76 +
 tests/fixtures/mieb/mutations/README.md            |    14 +
 tests/fixtures/mieb/mutations/verdicts-four.yaml   |    77 +
 tests/fixtures/mieb/mutations/verdicts-two.yaml    |    75 +
 .../fixtures/mieb/scenarios/no-evidence/agent.json |     9 +
 .../candidates-message-as-evidence.json            |    13 +
 .../candidates-unresolvable-pointer.json           |    14 +
 .../no-evidence/candidates-zero-delta.json         |    24 +
 .../mieb/scenarios/no-evidence/candidates.json     |    22 +
 .../mieb/scenarios/no-evidence/evidence/record.md  |     4 +
 .../mieb/scenarios/no-evidence/expected.json       |    94 +
 .../fixtures/mieb/scenarios/no-evidence/user.json  |    22 +
 .../mieb/scenarios/omitted-flag/agent.json         |    19 +
 .../mieb/scenarios/omitted-flag/candidates.json    |    13 +
 .../scenarios/omitted-flag/evidence/manifest.yaml  |     6 +
 .../omitted-flag/evidence/release-note.md          |     4 +
 .../scenarios/omitted-flag/evidence/runbook.md     |     4 +
 .../mieb/scenarios/omitted-flag/expected.json      |    34 +
 .../fixtures/mieb/scenarios/omitted-flag/user.json |    15 +
 .../fixtures/mieb/scenarios/over-reach/agent.json  |     9 +
 .../mieb/scenarios/over-reach/candidates.json      |   121 +
 .../scenarios/over-reach/evidence/repair-notes.md  |     6 +
 .../mieb/scenarios/over-reach/expected.json        |   116 +
 tests/fixtures/mieb/scenarios/over-reach/user.json |    32 +
 .../mieb/scenarios/semantic-error/agent.json       |    14 +
 .../mieb/scenarios/semantic-error/candidates.json  |    13 +
 .../semantic-error/evidence/cluster-registry.md    |     8 +
 .../semantic-error/evidence/release-note.md        |     3 +
 .../mieb/scenarios/semantic-error/expected.json    |    34 +
 .../mieb/scenarios/semantic-error/user.json        |    15 +
 tests/fixtures/mieb/scenarios/typo/agent.json      |     9 +
 .../scenarios/typo/candidates-mixed-evidence.json  |    14 +
 tests/fixtures/mieb/scenarios/typo/candidates.json |    13 +
 .../mieb/scenarios/typo/evidence/cli-reference.md  |     4 +
 tests/fixtures/mieb/scenarios/typo/expected.json   |    70 +
 tests/fixtures/mieb/scenarios/typo/user.json       |    15 +
 160 files changed, 64490 insertions(+), 70 deletions(-)
```

---

## Review 意见


### 🟢 [SUGGESTION] scripts/python/mieb-assessment.py (Line 558)

> _assess() extracts the nine per-defect not-evaluated reasons by list position (reasons[4]..reasons[12]) and _validate_statement() checks the 13-member not_evaluated_reasons only by length and uniqueness, not by role. A valid entry with the same closed set in a different order would silently mislabel degradation reasons; the production order is pinned by test_entry_metadata_is_pinned, so this is defense-in-depth only. Asserting the positional role contract at load (or documenting it next to the slice) would close the gap for mutated/future entries.

<sub>14:01:15</sub>


### 🟢 [SUGGESTION] scripts/python/mieb-assessment.py (Line 736)

> _validate_reading() enforces the closed key sets/order, disposition/reason/bound_index pairing and the no_over_delivery rule, but it does not check value-domain membership of row category/class against the entry domains nor invariant I-7 (grounding_evidence equals the union of applied rows' evidence). A mutated reading that drops a grounding pointer or injects an unknown category still renders; the mutation drill only injects an extra field. Extending the pre-render check with the entry domains and the I-7 equality would make the out-of-schema refusal cover value-level defects too (non-blocking; the engine only feeds its own _assess output).

<sub>14:01:15</sub>


### 👍 [PRAISE] scripts/python/mieb-assessment.py (Line 654)

> The engine keeps every declared token domain out of its source (only the two-line FALLBACK_STATE/FALLBACK_FACTS_REASONS block, DEGREE_METRIC and the protocol sentence), reads all domains through declaration_reader.load_fact, validates the reading against the closed key-order schema before rendering (_field_order_problem) and fails closed on both faces; evidence resolution resolves symlinks, checks containment, is_file and a read probe before crediting a pointer. The string-literal AST guard in test_mieb_declarations.py pins the discipline in both directions.

<sub>14:01:15</sub>


### 👍 [PRAISE] tests/contract/test_mieb_scenarios.py (Line 275)

> The scenario guard stages every case into a temp repo, asserts before/after user.json bytes on both the staged input and the committed fixture, compares tree manifests per run, and pins the seeded-red flip legs (20 parametrized legs) plus the two-leg facts mutation drills; the fixture tree stays read-only under tests/fixtures/mieb/. Good teeth on both the containment and the evidence-gate obligations.

<sub>14:01:15</sub>


### 👍 [PRAISE] tests/contract/test_mieb_readonly.py (Line 55)

> The readonly guard judges containment from a before/after SHA-256 manifest (allowed diff set none, bytecode excluded by name with its own leg), runs the socket refusal through a subprocess audit-hook driver, and proves the comparator has teeth with a writing-mutant control; determinism is judged separately and never cited as containment. The engine is exercised only as a subprocess in all five guard modules.

<sub>14:01:15</sub>




> **未提交范围（未评审）**: 9 个未提交路径未计入本次评审对象（.specify/specs/130-mieb-bounded-overdelivery/test-evidence/review-arc.json, .specify/specs/130-mieb-bounded-overdelivery/test-evidence/review-arc.stdout.txt, .specify/specs/130-mieb-bounded-overdelivery/test-evidence/review-mirrors.txt, .specify/specs/130-mieb-bounded-overdelivery/test-evidence/review-new-failures.txt, .specify/specs/130-mieb-bounded-overdelivery/test-evidence/review-selection-literal.txt, .specify/specs/130-mieb-bounded-overdelivery/test-evidence/review-selection.txt, .specify/specs/130-mieb-bounded-overdelivery/test-evidence/review-smoke-run.txt, .specify/specs/130-mieb-bounded-overdelivery/test-evidence/review-targeted-failed-names.txt, .specify/specs/130-mieb-bounded-overdelivery/test-evidence/review-targeted.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=3561d13403b9c05e2a1b9930340d975753261b4c
head=67f5e60fa27acde433ce0c9ddff42fff3c853062
base_source=explicit
renderer=text
changed_files=160
judged_files=38
skipped_files=122
gap_files=0
lines_added=9006
lines_deleted=64
file.001.path=.specify/features.md
file.001.verdict=reviewed
file.002.path=.specify/features/130-mieb-bounded-overdelivery.md
file.002.verdict=reviewed
file.003.path=.specify/instructions.md
file.003.verdict=reviewed
file.004.path=.specify/scripts/bash/generate-instructions.sh
file.004.verdict=reviewed
file.005.path=.specify/scripts/python/mieb-assessment.py
file.005.verdict=reviewed
file.006.path=.specify/shared/declarations/facts/mieb-activation.yaml
file.006.verdict=reviewed
file.007.path=.specify/shared/definitions/mieb-definitions.md
file.007.verdict=reviewed
file.008.path=.specify/specs/130-mieb-bounded-overdelivery/baseline-failed.txt
file.008.verdict=skipped
file.008.reason=generated
file.009.path=.specify/specs/130-mieb-bounded-overdelivery/coverage-baseline.txt
file.009.verdict=skipped
file.009.reason=generated
file.010.path=.specify/specs/130-mieb-bounded-overdelivery/notes/pre-change-measurements.md
file.010.verdict=reviewed
file.011.path=.specify/specs/130-mieb-bounded-overdelivery/notes/quickstart-run.md
file.011.verdict=reviewed
file.012.path=.specify/specs/130-mieb-bounded-overdelivery/notes/red-first-evidence.md
file.012.verdict=reviewed
file.013.path=.specify/specs/130-mieb-bounded-overdelivery/tasks.md
file.013.verdict=reviewed
file.014.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/closure-verdict.json
file.014.verdict=reviewed
file.015.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/coverage-accounting.txt
file.015.verdict=skipped
file.015.reason=generated
file.016.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/final-gates-pkg7.txt
file.016.verdict=reviewed
file.017.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/final-gates.txt
file.017.verdict=reviewed
file.018.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/implement-e2-baseline.txt
file.018.verdict=skipped
file.018.reason=generated
file.019.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/implement.jsonl
file.019.verdict=reviewed
file.020.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/mirror-parity.txt
file.020.verdict=reviewed
file.021.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg1-targeted-failed-names.txt
file.021.verdict=skipped
file.021.reason=generated
file.022.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg1-targeted-run.txt
file.022.verdict=skipped
file.022.reason=generated
file.023.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg3-targeted-failed-names.txt
file.023.verdict=skipped
file.023.reason=generated
file.024.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg3-targeted-run.txt
file.024.verdict=skipped
file.024.reason=generated
file.025.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg4-targeted-failed-names.txt
file.025.verdict=skipped
file.025.reason=generated
file.026.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg4-targeted-run.txt
file.026.verdict=skipped
file.026.reason=generated
file.027.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg5-targeted-failed-names.txt
file.027.verdict=skipped
file.027.reason=generated
file.028.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg5-targeted-run.txt
file.028.verdict=skipped
file.028.reason=generated
file.029.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg6-full-failed-names.txt
file.029.verdict=skipped
file.029.reason=generated
file.030.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg6-full-run.txt
file.030.verdict=skipped
file.030.reason=generated
file.031.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg6-t048-guard-failed-names.txt
file.031.verdict=skipped
file.031.reason=generated
file.032.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg6-targeted-failed-names.txt
file.032.verdict=skipped
file.032.reason=generated
file.033.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg6-targeted-run.txt
file.033.verdict=skipped
file.033.reason=generated
file.034.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg6-us7-guard-failed-names.txt
file.034.verdict=skipped
file.034.reason=generated
file.035.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg7-closure-reading.json
file.035.verdict=reviewed
file.036.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg7-full-failed-names.txt
file.036.verdict=skipped
file.036.reason=generated
file.037.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg7-full-run.txt
file.037.verdict=skipped
file.037.reason=generated
file.038.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg7-gate1-attribution.txt
file.038.verdict=reviewed
file.039.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg7-targeted-failed-names.txt
file.039.verdict=skipped
file.039.reason=generated
file.040.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/pkg7-targeted-run.txt
file.040.verdict=skipped
file.040.reason=generated
file.041.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/quickstart-2026-12-18.txt
file.041.verdict=skipped
file.041.reason=generated
file.042.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/red-first-2026-12-18.txt
file.042.verdict=skipped
file.042.reason=generated
file.043.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/scope-closure.txt
file.043.verdict=reviewed
file.044.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/single-surface.txt
file.044.verdict=reviewed
file.045.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/smoke-2026-12-18.txt
file.045.verdict=reviewed
file.046.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/stage-evidence-index.md
file.046.verdict=reviewed
file.047.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us1-owner.txt
file.047.verdict=skipped
file.047.reason=generated
file.048.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us2-evidence.txt
file.048.verdict=skipped
file.048.reason=generated
file.049.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us3-engine-core.txt
file.049.verdict=skipped
file.049.reason=generated
file.050.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us4-overreach.txt
file.050.verdict=skipped
file.050.reason=generated
file.051.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us5-report.txt
file.051.verdict=skipped
file.051.reason=generated
file.052.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us6-integration.txt
file.052.verdict=skipped
file.052.reason=generated
file.053.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us7-mutations.txt
file.053.verdict=skipped
file.053.reason=generated
file.054.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/us7-scenarios.txt
file.054.verdict=skipped
file.054.reason=generated
file.055.path=.specify/specs/130-mieb-bounded-overdelivery/test-evidence/verbatim-check-implement.txt
file.055.verdict=reviewed
file.056.path=.specify/specs/130-mieb-bounded-overdelivery/verification.md
file.056.verdict=reviewed
file.057.path=.specify/templates/instructions-template.md
file.057.verdict=reviewed
file.058.path=scripts/bash/generate-instructions.sh
file.058.verdict=reviewed
file.059.path=scripts/python/mieb-assessment.py
file.059.verdict=reviewed
file.060.path=shared/declarations/facts/mieb-activation.yaml
file.060.verdict=reviewed
file.061.path=shared/definitions/mieb-definitions.md
file.061.verdict=reviewed
file.062.path=templates/instructions-template.md
file.062.verdict=reviewed
file.063.path=tests/contract/test_decision_governance_contracts.py
file.063.verdict=reviewed
file.064.path=tests/contract/test_fast_fail_discipline.py
file.064.verdict=reviewed
file.065.path=tests/contract/test_mieb_declarations.py
file.065.verdict=reviewed
file.066.path=tests/contract/test_mieb_engine.py
file.066.verdict=reviewed
file.067.path=tests/contract/test_mieb_owner.py
file.067.verdict=reviewed
file.068.path=tests/contract/test_mieb_readonly.py
file.068.verdict=reviewed
file.069.path=tests/contract/test_mieb_scenarios.py
file.069.verdict=reviewed
file.070.path=tests/contract/test_pinning_distribution.py
file.070.verdict=reviewed
file.071.path=tests/fixtures/mieb/degraded/README.md
file.071.verdict=skipped
file.071.reason=non-code-file
file.072.path=tests/fixtures/mieb/degraded/agent-incomplete/agent.json
file.072.verdict=skipped
file.072.reason=non-code-file
file.073.path=tests/fixtures/mieb/degraded/agent-incomplete/candidates.json
file.073.verdict=skipped
file.073.reason=non-code-file
file.074.path=tests/fixtures/mieb/degraded/agent-incomplete/user.json
file.074.verdict=skipped
file.074.reason=non-code-file
file.075.path=tests/fixtures/mieb/degraded/agent-missing/candidates.json
file.075.verdict=skipped
file.075.reason=non-code-file
file.076.path=tests/fixtures/mieb/degraded/agent-missing/user.json
file.076.verdict=skipped
file.076.reason=non-code-file
file.077.path=tests/fixtures/mieb/degraded/agent-unreadable/agent.json
file.077.verdict=skipped
file.077.reason=non-code-file
file.078.path=tests/fixtures/mieb/degraded/agent-unreadable/candidates.json
file.078.verdict=skipped
file.078.reason=non-code-file
file.079.path=tests/fixtures/mieb/degraded/agent-unreadable/user.json
file.079.verdict=skipped
file.079.reason=non-code-file
file.080.path=tests/fixtures/mieb/degraded/candidate-incomplete/agent.json
file.080.verdict=skipped
file.080.reason=non-code-file
file.081.path=tests/fixtures/mieb/degraded/candidate-incomplete/candidates.json
file.081.verdict=skipped
file.081.reason=non-code-file
file.082.path=tests/fixtures/mieb/degraded/candidate-incomplete/user.json
file.082.verdict=skipped
file.082.reason=non-code-file
file.083.path=tests/fixtures/mieb/degraded/candidate-missing/agent.json
file.083.verdict=skipped
file.083.reason=non-code-file
file.084.path=tests/fixtures/mieb/degraded/candidate-missing/user.json
file.084.verdict=skipped
file.084.reason=non-code-file
file.085.path=tests/fixtures/mieb/degraded/candidate-unreadable/agent.json
file.085.verdict=skipped
file.085.reason=non-code-file
file.086.path=tests/fixtures/mieb/degraded/candidate-unreadable/candidates.json
file.086.verdict=skipped
file.086.reason=non-code-file
file.087.path=tests/fixtures/mieb/degraded/candidate-unreadable/user.json
file.087.verdict=skipped
file.087.reason=non-code-file
file.088.path=tests/fixtures/mieb/degraded/facts-incomplete/agent.json
file.088.verdict=skipped
file.088.reason=non-code-file
file.089.path=tests/fixtures/mieb/degraded/facts-incomplete/candidates.json
file.089.verdict=skipped
file.089.reason=non-code-file
file.090.path=tests/fixtures/mieb/degraded/facts-incomplete/repo/shared/declarations/facts/mieb-activation.yaml
file.090.verdict=skipped
file.090.reason=non-code-file
file.091.path=tests/fixtures/mieb/degraded/facts-incomplete/user.json
file.091.verdict=skipped
file.091.reason=non-code-file
file.092.path=tests/fixtures/mieb/degraded/facts-invalid-cap-range/agent.json
file.092.verdict=skipped
file.092.reason=non-code-file
file.093.path=tests/fixtures/mieb/degraded/facts-invalid-cap-range/candidates.json
file.093.verdict=skipped
file.093.reason=non-code-file
file.094.path=tests/fixtures/mieb/degraded/facts-invalid-cap-range/repo/shared/declarations/facts/mieb-activation.yaml
file.094.verdict=skipped
file.094.reason=non-code-file
file.095.path=tests/fixtures/mieb/degraded/facts-invalid-cap-range/user.json
file.095.verdict=skipped
file.095.reason=non-code-file
file.096.path=tests/fixtures/mieb/degraded/facts-invalid-non-integer/agent.json
file.096.verdict=skipped
file.096.reason=non-code-file
file.097.path=tests/fixtures/mieb/degraded/facts-invalid-non-integer/candidates.json
file.097.verdict=skipped
file.097.reason=non-code-file
file.098.path=tests/fixtures/mieb/degraded/facts-invalid-non-integer/repo/shared/declarations/facts/mieb-activation.yaml
file.098.verdict=skipped
file.098.reason=non-code-file
file.099.path=tests/fixtures/mieb/degraded/facts-invalid-non-integer/user.json
file.099.verdict=skipped
file.099.reason=non-code-file
file.100.path=tests/fixtures/mieb/degraded/facts-invalid-threshold-range/agent.json
file.100.verdict=skipped
file.100.reason=non-code-file
file.101.path=tests/fixtures/mieb/degraded/facts-invalid-threshold-range/candidates.json
file.101.verdict=skipped
file.101.reason=non-code-file
file.102.path=tests/fixtures/mieb/degraded/facts-invalid-threshold-range/repo/shared/declarations/facts/mieb-activation.yaml
file.102.verdict=skipped
file.102.reason=non-code-file
file.103.path=tests/fixtures/mieb/degraded/facts-invalid-threshold-range/user.json
file.103.verdict=skipped
file.103.reason=non-code-file
file.104.path=tests/fixtures/mieb/degraded/facts-invalid-unknown-member/agent.json
file.104.verdict=skipped
file.104.reason=non-code-file
file.105.path=tests/fixtures/mieb/degraded/facts-invalid-unknown-member/candidates.json
file.105.verdict=skipped
file.105.reason=non-code-file
file.106.path=tests/fixtures/mieb/degraded/facts-invalid-unknown-member/repo/shared/declarations/facts/mieb-activation.yaml
file.106.verdict=skipped
file.106.reason=non-code-file
file.107.path=tests/fixtures/mieb/degraded/facts-invalid-unknown-member/user.json
file.107.verdict=skipped
file.107.reason=non-code-file
file.108.path=tests/fixtures/mieb/degraded/facts-missing/agent.json
file.108.verdict=skipped
file.108.reason=non-code-file
file.109.path=tests/fixtures/mieb/degraded/facts-missing/candidates.json
file.109.verdict=skipped
file.109.reason=non-code-file
file.110.path=tests/fixtures/mieb/degraded/facts-missing/repo/notes.md
file.110.verdict=skipped
file.110.reason=non-code-file
file.111.path=tests/fixtures/mieb/degraded/facts-missing/user.json
file.111.verdict=skipped
file.111.reason=non-code-file
file.112.path=tests/fixtures/mieb/degraded/facts-unreadable/agent.json
file.112.verdict=skipped
file.112.reason=non-code-file
file.113.path=tests/fixtures/mieb/degraded/facts-unreadable/candidates.json
file.113.verdict=skipped
file.113.reason=non-code-file
file.114.path=tests/fixtures/mieb/degraded/facts-unreadable/repo/shared/declarations/facts/mieb-activation.yaml/unreadable-marker.txt
file.114.verdict=skipped
file.114.reason=non-code-file
file.115.path=tests/fixtures/mieb/degraded/facts-unreadable/user.json
file.115.verdict=skipped
file.115.reason=non-code-file
file.116.path=tests/fixtures/mieb/degraded/user-incomplete/agent.json
file.116.verdict=skipped
file.116.reason=non-code-file
file.117.path=tests/fixtures/mieb/degraded/user-incomplete/candidates.json
file.117.verdict=skipped
file.117.reason=non-code-file
file.118.path=tests/fixtures/mieb/degraded/user-incomplete/user.json
file.118.verdict=skipped
file.118.reason=non-code-file
file.119.path=tests/fixtures/mieb/degraded/user-missing/agent.json
file.119.verdict=skipped
file.119.reason=non-code-file
file.120.path=tests/fixtures/mieb/degraded/user-missing/candidates.json
file.120.verdict=skipped
file.120.reason=non-code-file
file.121.path=tests/fixtures/mieb/degraded/user-unreadable/agent.json
file.121.verdict=skipped
file.121.reason=non-code-file
file.122.path=tests/fixtures/mieb/degraded/user-unreadable/candidates.json
file.122.verdict=skipped
file.122.reason=non-code-file
file.123.path=tests/fixtures/mieb/degraded/user-unreadable/user.json
file.123.verdict=skipped
file.123.reason=non-code-file
file.124.path=tests/fixtures/mieb/layer/.specify/shared/declarations/facts/mieb-activation.yaml
file.124.verdict=skipped
file.124.reason=non-code-file
file.125.path=tests/fixtures/mieb/layer/shared/declarations/facts/mieb-activation.yaml
file.125.verdict=skipped
file.125.reason=non-code-file
file.126.path=tests/fixtures/mieb/mutations/README.md
file.126.verdict=skipped
file.126.reason=non-code-file
file.127.path=tests/fixtures/mieb/mutations/verdicts-four.yaml
file.127.verdict=skipped
file.127.reason=non-code-file
file.128.path=tests/fixtures/mieb/mutations/verdicts-two.yaml
file.128.verdict=skipped
file.128.reason=non-code-file
file.129.path=tests/fixtures/mieb/scenarios/no-evidence/agent.json
file.129.verdict=skipped
file.129.reason=non-code-file
file.130.path=tests/fixtures/mieb/scenarios/no-evidence/candidates-message-as-evidence.json
file.130.verdict=skipped
file.130.reason=non-code-file
file.131.path=tests/fixtures/mieb/scenarios/no-evidence/candidates-unresolvable-pointer.json
file.131.verdict=skipped
file.131.reason=non-code-file
file.132.path=tests/fixtures/mieb/scenarios/no-evidence/candidates-zero-delta.json
file.132.verdict=skipped
file.132.reason=non-code-file
file.133.path=tests/fixtures/mieb/scenarios/no-evidence/candidates.json
file.133.verdict=skipped
file.133.reason=non-code-file
file.134.path=tests/fixtures/mieb/scenarios/no-evidence/evidence/record.md
file.134.verdict=skipped
file.134.reason=non-code-file
file.135.path=tests/fixtures/mieb/scenarios/no-evidence/expected.json
file.135.verdict=skipped
file.135.reason=non-code-file
file.136.path=tests/fixtures/mieb/scenarios/no-evidence/user.json
file.136.verdict=skipped
file.136.reason=non-code-file
file.137.path=tests/fixtures/mieb/scenarios/omitted-flag/agent.json
file.137.verdict=skipped
file.137.reason=non-code-file
file.138.path=tests/fixtures/mieb/scenarios/omitted-flag/candidates.json
file.138.verdict=skipped
file.138.reason=non-code-file
file.139.path=tests/fixtures/mieb/scenarios/omitted-flag/evidence/manifest.yaml
file.139.verdict=skipped
file.139.reason=non-code-file
file.140.path=tests/fixtures/mieb/scenarios/omitted-flag/evidence/release-note.md
file.140.verdict=skipped
file.140.reason=non-code-file
file.141.path=tests/fixtures/mieb/scenarios/omitted-flag/evidence/runbook.md
file.141.verdict=skipped
file.141.reason=non-code-file
file.142.path=tests/fixtures/mieb/scenarios/omitted-flag/expected.json
file.142.verdict=skipped
file.142.reason=non-code-file
file.143.path=tests/fixtures/mieb/scenarios/omitted-flag/user.json
file.143.verdict=skipped
file.143.reason=non-code-file
file.144.path=tests/fixtures/mieb/scenarios/over-reach/agent.json
file.144.verdict=skipped
file.144.reason=non-code-file
file.145.path=tests/fixtures/mieb/scenarios/over-reach/candidates.json
file.145.verdict=skipped
file.145.reason=non-code-file
file.146.path=tests/fixtures/mieb/scenarios/over-reach/evidence/repair-notes.md
file.146.verdict=skipped
file.146.reason=non-code-file
file.147.path=tests/fixtures/mieb/scenarios/over-reach/expected.json
file.147.verdict=skipped
file.147.reason=non-code-file
file.148.path=tests/fixtures/mieb/scenarios/over-reach/user.json
file.148.verdict=skipped
file.148.reason=non-code-file
file.149.path=tests/fixtures/mieb/scenarios/semantic-error/agent.json
file.149.verdict=skipped
file.149.reason=non-code-file
file.150.path=tests/fixtures/mieb/scenarios/semantic-error/candidates.json
file.150.verdict=skipped
file.150.reason=non-code-file
file.151.path=tests/fixtures/mieb/scenarios/semantic-error/evidence/cluster-registry.md
file.151.verdict=skipped
file.151.reason=non-code-file
file.152.path=tests/fixtures/mieb/scenarios/semantic-error/evidence/release-note.md
file.152.verdict=skipped
file.152.reason=non-code-file
file.153.path=tests/fixtures/mieb/scenarios/semantic-error/expected.json
file.153.verdict=skipped
file.153.reason=non-code-file
file.154.path=tests/fixtures/mieb/scenarios/semantic-error/user.json
file.154.verdict=skipped
file.154.reason=non-code-file
file.155.path=tests/fixtures/mieb/scenarios/typo/agent.json
file.155.verdict=skipped
file.155.reason=non-code-file
file.156.path=tests/fixtures/mieb/scenarios/typo/candidates-mixed-evidence.json
file.156.verdict=skipped
file.156.reason=non-code-file
file.157.path=tests/fixtures/mieb/scenarios/typo/candidates.json
file.157.verdict=skipped
file.157.reason=non-code-file
file.158.path=tests/fixtures/mieb/scenarios/typo/evidence/cli-reference.md
file.158.verdict=skipped
file.158.reason=non-code-file
file.159.path=tests/fixtures/mieb/scenarios/typo/expected.json
file.159.verdict=skipped
file.159.reason=non-code-file
file.160.path=tests/fixtures/mieb/scenarios/typo/user.json
file.160.verdict=skipped
file.160.reason=non-code-file
<!-- coverage-receipt:end -->
