# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `131-pre-action-structure-review` |
| **基准** | `c2e22442c1e101251231015d59c2580d1536c52e` (`c2e22442c`) |
| **目标** | `385ea7a2af361e34600997aeb4e119e4f42e6964` (`385ea7a2a`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-18T04:50:57Z` |

## 变更概览

```
 .specify/features.md                               |     2 +-
 .../features/131-pre-action-structure-review.md    |     9 +-
 .specify/scripts/python/structure-review-check.py  |   824 ++
 .specify/shared/declarations/contract.yaml         |     1 +
 .../facts/pre-action-structure-review.yaml         |    91 +
 .../pre-action-structure-review-definitions.md     |   132 +
 .../baseline-failed.txt                            |   285 +
 .../checklists/requirements.md                     |     1 +
 .../specs/131-pre-action-structure-review/tasks.md |    76 +-
 .../affected-suite-failed-attempt1.names.txt       |     2 +
 .../test-evidence/affected-suite-failed.names.txt  |     1 +
 .../affected-suite-run-attempt1-pre-fix.txt        |   148 +
 .../test-evidence/affected-suite-run.txt           |   128 +
 .../test-evidence/closure-verdict-rerun.json       |    38 +
 .../test-evidence/closure-verdict.json             |    38 +
 .../coverage-accounting-implement.txt              |   818 ++
 .../test-evidence/e2-baseline-run.txt              | 12192 +++++++++++++++++++
 .../test-evidence/foundational-collect-only.txt    |   206 +
 .../test-evidence/implement.jsonl                  |    11 +
 .../test-evidence/mirror-parity-final.txt          |    57 +
 .../test-evidence/mirror-refresh-verify.txt        |    50 +
 .../test-evidence/pkg2-support-guard-run.txt       |    61 +
 .../test-evidence/pre-change-measurements.md       |   122 +
 .../test-evidence/quickstart-run.md                |   288 +
 .../test-evidence/red-first-2026-12-18.txt         |  2107 ++++
 .../test-evidence/red-first-evidence.md            |    14 +
 .../test-evidence/scope-closure.txt                |    74 +
 .../test-evidence/smoke-2026-12-18.txt             |    22 +
 .../test-evidence/stage-evidence-index.md          |    54 +
 .../test-evidence/us1-guard-run.txt                |    55 +
 .../test-evidence/us2-guard-run.txt                |    55 +
 .../test-evidence/us3-guard-run.txt                |    54 +
 .../test-evidence/us4-guard-run.txt                |    53 +
 .../test-evidence/us5-guard-run.txt                |   143 +
 .../test-evidence/us6-boundary-guard-run.txt       |    42 +
 .../test-evidence/us6-flip-mutation.txt            |    52 +
 .../test-evidence/us6-lifecycle.txt                |    41 +
 .../test-evidence/us6-mieb-instructions.txt        |    55 +
 .../test-evidence/us6-mirror-write.txt             |    54 +
 .../test-evidence/verbatim-check-implement.txt     |    10 +
 .../verification.md                                |   121 +
 scripts/python/structure-review-check.py           |   824 ++
 shared/declarations/contract.yaml                  |     1 +
 .../facts/pre-action-structure-review.yaml         |    91 +
 .../pre-action-structure-review-definitions.md     |   132 +
 tests/contract/test_declaration_facts.py           |     7 +-
 .../contract/test_structure_review_declarations.py |   447 +
 tests/contract/test_structure_review_judgement.py  |   778 ++
 tests/contract/test_structure_review_owner.py      |   347 +
 tests/contract/test_structure_review_readonly.py   |   251 +
 tests/contract/test_structure_review_scenarios.py  |   507 +
 .../mutations/facts-ceiling-below-two.yaml         |    87 +
 .../mutations/facts-ceiling-non-integer.yaml       |    87 +
 .../mutations/facts-ceiling-two.yaml               |    87 +
 .../mutations/facts-margin-half.yaml               |    87 +
 .../mutations/facts-margin-out-of-domain.yaml      |    87 +
 .../records/block-unreadable.reading.yaml          |     5 +
 .../records/class-evidence-missing.reading.yaml    |    23 +
 .../records/class-shape-contradiction.reading.yaml |    37 +
 .../records/conforming-decomposable.reading.yaml   |    40 +
 .../records/degraded-not-evaluated.reading.yaml    |    21 +
 .../records/digest-mismatch.reading.yaml           |    40 +
 .../records/duplicate-unit-id.reading.yaml         |    34 +
 .../records/edge-consumption-mismatch.reading.yaml |    38 +
 .../records/forward-edge.reading.yaml              |    39 +
 .../records/missing-block.reading.yaml             |     5 +
 .../must-not-decompose-single-unit.reading.yaml    |    25 +
 .../must-not-decompose-wrong-code.reading.yaml     |    25 +
 .../records/rebaseline-supersession.reading.yaml   |    43 +
 .../records/refusal-missing-evidence.reading.yaml  |    39 +
 .../records/top-level-unit-divergence.reading.yaml |    44 +
 .../records/unexpected-field.reading.yaml          |    41 +
 .../records/zero-unit-trivial.reading.yaml         |    11 +
 .../atomic-acceptance.reading.yaml                 |    25 +
 .../scenarios/atomic-acceptance/expected.json      |    17 +
 .../scenarios/bot-request/bot-request.reading.yaml |    24 +
 .../scenarios/bot-request/expected.json            |    17 +
 .../degraded-facts/degraded-facts.reading.yaml     |    21 +
 .../scenarios/degraded-facts/expected.json         |    17 +
 .../scenarios/fixed-order/expected.json            |    17 +
 .../scenarios/fixed-order/fixed-order.reading.yaml |    25 +
 .../scenarios/missing-block/expected.json          |    19 +
 .../missing-block/missing-block.reading.yaml       |     5 +
 .../scenarios/multi-artifact/expected.json         |    17 +
 .../multi-artifact/multi-artifact.reading.yaml     |    40 +
 .../scenarios/no-carrier/expected.json             |    17 +
 .../scenarios/no-carrier/no-carrier.reading.yaml   |    25 +
 .../scenarios/over-split/ceiling-two.expected.json |    19 +
 .../scenarios/over-split/ceiling-two.reading.yaml  |    51 +
 .../scenarios/over-split/expected.json             |    19 +
 .../scenarios/over-split/over-split.reading.yaml   |    41 +
 .../scenarios/over-split/reordered.expected.json   |    17 +
 .../scenarios/over-split/reordered.reading.yaml    |    38 +
 .../scenarios/reentry/expected.json                |    17 +
 .../scenarios/reentry/reentry.reading.yaml         |    24 +
 .../scenarios/single-writer/expected.json          |    17 +
 .../single-writer/single-writer.reading.yaml       |    25 +
 .../scenarios/typo-fix/expected.json               |    17 +
 .../scenarios/typo-fix/typo-fix.reading.yaml       |    24 +
 99 files changed, 23469 insertions(+), 43 deletions(-)
```

---

## Review 意见


### 🟠 [IMPORTANT] scripts/python/structure-review-check.py (Line 666)

> digest-mismatch is suppressed whenever graph_problems is non-empty: C-12 states recorded != recomputed -> finding digest-mismatch and C-10 says findings accumulate and may coexist; a record carrying both a malformed graph and a stale digest reports only graph-well-formedness (exit stays 1). Fix: drop 'and not graph_problems'; all three graph-defect fixtures already carry matching digests and their tests assert membership, so no fixture changes are needed - add one combined-case test instead.

<sub>12:51:09</sub>


### 🟠 [IMPORTANT] tests/contract/test_structure_review_declarations.py (Line 344)

> C-08 requires every protocol/position constant to be pinned one by one, but this test pins only 9 constants (FACT_SLUG, FACT_KIND, LITERAL_FACT_SLUG, DIGEST_ALGORITHM, DIGEST_CANONICALIZATION, MIN_DEGRADATION_REASONS, CLASS_DOMAIN_SIZE, FALLBACK_FACTS_REASONS, STATEMENT_KEYS); the engine's POS_* positions 0-9, BLOCK_REQUIRED_FIELDS/BLOCK_CONDITIONAL_FIELDS, UNIT_SCALAR_ROLES/UNIT_LIST_ROLES, RECORD_TRIPLE_KEYS, DEGREE_ROW_FIELDS/DEGREE_AXIS_KEYS/REFUSAL_ROW_FIELDS, MARGIN_TOLERANCE, SUPERSESSION_*_POSITION, CLASS_*_ROLE and FINDING_* codes are unpinned, so drift in them would not turn this guard red. Fix: extend the pin assertions, or narrow C-08's allowed-constant list.

<sub>12:51:09</sub>


### 🟢 [SUGGESTION] scripts/python/structure-review-check.py (Line 413)

> A present-but-non-mapping intermediate layer on the dotted block path (e.g. evidence is a scalar) reports block-missing because the loop treats any non-dict node like an absent layer, while C-14 reserves block-unreadable for a non-mapping destination. Distinguishing 'layer absent' from 'layer present but not a mapping' would name the real defect; non-blocking.

<sub>12:51:09</sub>


### 🟢 [SUGGESTION] tests/contract/test_structure_review_declarations.py (Line 62)

> FORBIDDEN_ENGINE_LITERALS omits the three fallback tokens facts-missing/facts-unreadable/facts-out-of-domain (allowed only inside FALLBACK_FACTS_REASONS) and the pointer-owned degraded literal, so the AST scan would not turn red if those tokens were hardcoded elsewhere in the engine source. An assertion that the fallback tokens occur only in the FALLBACK_FACTS_REASONS assignment, and that not_evaluated is absent outside text, would close the drift surface; non-blocking.

<sub>12:51:09</sub>


### ❓ [QUESTION] tests/contract/test_structure_review_readonly.py (Line 48)

> _snapshot_tree excludes the whole .specify/.tmp/ prefix (added in pkg4, disclosed), which also excludes the sanctioned scratch root where a stray engine write could land; is the exclusion meant for concurrent writers only? If so, a per-run sandbox or mtime assertion under .tmp would keep the zero-write assertion strict; asking to confirm the loosened scope is the accepted trade-off.

<sub>12:51:09</sub>


### 👍 [PRAISE] scripts/python/structure-review-check.py (Line 185)

> Every declared token/domain/margin/ceiling is read at run time through declaration_reader.load_fact, facts validation fails closed with position-derived degradation reasons (the fallback group only when the statement is unreadable), no domain literal is hardcoded (AST-pinned), and both faces render one in-memory judgement byte-deterministically - C-08/C-11/C-13 are cleanly implemented.

<sub>12:51:09</sub>


### 👍 [PRAISE] tests/contract/test_structure_review_scenarios.py (Line 407)

> Seeded-red flip legs reuse the same assert_judgement helper and raise AssertionError on the flipped expected field; the mutation drill swaps single-value fact copies into a sandbox without editing source (margin-half -> exit 1; out-of-domain -> exit 2; ceiling-two changes the binding decision; slot-fact mutation leaves the ceiling unchanged) - 10 passed.

<sub>12:51:09</sub>


### 👍 [PRAISE] tests/contract/test_structure_review_owner.py (Line 147)

> Boundary assertions compare integration owners and ambient instructions against the fixed implement-entry baseline blob (git cat-file blob c2e22442c:...), never moving HEAD; the same baseline anchor pins serial-reason vocabulary, flow-class and confirmation gates, and the non-spec shared/ second-declaration scan passes with zero hits.

<sub>12:51:09</sub>


> **未提交范围（未评审）**: 8 个未提交路径未计入本次评审对象（.specify/specs/131-pre-action-structure-review/test-evidence/review-arc.json, .specify/specs/131-pre-action-structure-review/test-evidence/review-mirrors.txt, .specify/specs/131-pre-action-structure-review/test-evidence/review-new-failures.txt, .specify/specs/131-pre-action-structure-review/test-evidence/review-selection-literal.txt, .specify/specs/131-pre-action-structure-review/test-evidence/review-selection.txt, .specify/specs/131-pre-action-structure-review/test-evidence/review-smoke-run.txt, .specify/specs/131-pre-action-structure-review/test-evidence/review-targeted.names.txt, .specify/specs/131-pre-action-structure-review/test-evidence/review-targeted.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=c2e22442c1e101251231015d59c2580d1536c52e
head=385ea7a2af361e34600997aeb4e119e4f42e6964
base_source=explicit
renderer=text
changed_files=99
judged_files=84
skipped_files=15
gap_files=0
lines_added=7161
lines_deleted=43
file.01.path=.specify/features.md
file.01.verdict=reviewed
file.02.path=.specify/features/131-pre-action-structure-review.md
file.02.verdict=reviewed
file.03.path=.specify/scripts/python/structure-review-check.py
file.03.verdict=reviewed
file.04.path=.specify/shared/declarations/contract.yaml
file.04.verdict=reviewed
file.05.path=.specify/shared/declarations/facts/pre-action-structure-review.yaml
file.05.verdict=reviewed
file.06.path=.specify/shared/definitions/pre-action-structure-review-definitions.md
file.06.verdict=reviewed
file.07.path=.specify/specs/131-pre-action-structure-review/baseline-failed.txt
file.07.verdict=skipped
file.07.reason=generated
file.08.path=.specify/specs/131-pre-action-structure-review/checklists/requirements.md
file.08.verdict=reviewed
file.09.path=.specify/specs/131-pre-action-structure-review/tasks.md
file.09.verdict=reviewed
file.10.path=.specify/specs/131-pre-action-structure-review/test-evidence/affected-suite-failed-attempt1.names.txt
file.10.verdict=skipped
file.10.reason=generated
file.11.path=.specify/specs/131-pre-action-structure-review/test-evidence/affected-suite-failed.names.txt
file.11.verdict=skipped
file.11.reason=generated
file.12.path=.specify/specs/131-pre-action-structure-review/test-evidence/affected-suite-run-attempt1-pre-fix.txt
file.12.verdict=skipped
file.12.reason=generated
file.13.path=.specify/specs/131-pre-action-structure-review/test-evidence/affected-suite-run.txt
file.13.verdict=skipped
file.13.reason=generated
file.14.path=.specify/specs/131-pre-action-structure-review/test-evidence/closure-verdict-rerun.json
file.14.verdict=reviewed
file.15.path=.specify/specs/131-pre-action-structure-review/test-evidence/closure-verdict.json
file.15.verdict=reviewed
file.16.path=.specify/specs/131-pre-action-structure-review/test-evidence/coverage-accounting-implement.txt
file.16.verdict=skipped
file.16.reason=generated
file.17.path=.specify/specs/131-pre-action-structure-review/test-evidence/e2-baseline-run.txt
file.17.verdict=skipped
file.17.reason=generated
file.18.path=.specify/specs/131-pre-action-structure-review/test-evidence/foundational-collect-only.txt
file.18.verdict=skipped
file.18.reason=generated
file.19.path=.specify/specs/131-pre-action-structure-review/test-evidence/implement.jsonl
file.19.verdict=reviewed
file.20.path=.specify/specs/131-pre-action-structure-review/test-evidence/mirror-parity-final.txt
file.20.verdict=reviewed
file.21.path=.specify/specs/131-pre-action-structure-review/test-evidence/mirror-refresh-verify.txt
file.21.verdict=reviewed
file.22.path=.specify/specs/131-pre-action-structure-review/test-evidence/pkg2-support-guard-run.txt
file.22.verdict=skipped
file.22.reason=generated
file.23.path=.specify/specs/131-pre-action-structure-review/test-evidence/pre-change-measurements.md
file.23.verdict=reviewed
file.24.path=.specify/specs/131-pre-action-structure-review/test-evidence/quickstart-run.md
file.24.verdict=reviewed
file.25.path=.specify/specs/131-pre-action-structure-review/test-evidence/red-first-2026-12-18.txt
file.25.verdict=skipped
file.25.reason=generated
file.26.path=.specify/specs/131-pre-action-structure-review/test-evidence/red-first-evidence.md
file.26.verdict=reviewed
file.27.path=.specify/specs/131-pre-action-structure-review/test-evidence/scope-closure.txt
file.27.verdict=reviewed
file.28.path=.specify/specs/131-pre-action-structure-review/test-evidence/smoke-2026-12-18.txt
file.28.verdict=reviewed
file.29.path=.specify/specs/131-pre-action-structure-review/test-evidence/stage-evidence-index.md
file.29.verdict=reviewed
file.30.path=.specify/specs/131-pre-action-structure-review/test-evidence/us1-guard-run.txt
file.30.verdict=skipped
file.30.reason=generated
file.31.path=.specify/specs/131-pre-action-structure-review/test-evidence/us2-guard-run.txt
file.31.verdict=skipped
file.31.reason=generated
file.32.path=.specify/specs/131-pre-action-structure-review/test-evidence/us3-guard-run.txt
file.32.verdict=skipped
file.32.reason=generated
file.33.path=.specify/specs/131-pre-action-structure-review/test-evidence/us4-guard-run.txt
file.33.verdict=skipped
file.33.reason=generated
file.34.path=.specify/specs/131-pre-action-structure-review/test-evidence/us5-guard-run.txt
file.34.verdict=skipped
file.34.reason=generated
file.35.path=.specify/specs/131-pre-action-structure-review/test-evidence/us6-boundary-guard-run.txt
file.35.verdict=reviewed
file.36.path=.specify/specs/131-pre-action-structure-review/test-evidence/us6-flip-mutation.txt
file.36.verdict=reviewed
file.37.path=.specify/specs/131-pre-action-structure-review/test-evidence/us6-lifecycle.txt
file.37.verdict=reviewed
file.38.path=.specify/specs/131-pre-action-structure-review/test-evidence/us6-mieb-instructions.txt
file.38.verdict=reviewed
file.39.path=.specify/specs/131-pre-action-structure-review/test-evidence/us6-mirror-write.txt
file.39.verdict=reviewed
file.40.path=.specify/specs/131-pre-action-structure-review/test-evidence/verbatim-check-implement.txt
file.40.verdict=reviewed
file.41.path=.specify/specs/131-pre-action-structure-review/verification.md
file.41.verdict=reviewed
file.42.path=scripts/python/structure-review-check.py
file.42.verdict=reviewed
file.43.path=shared/declarations/contract.yaml
file.43.verdict=reviewed
file.44.path=shared/declarations/facts/pre-action-structure-review.yaml
file.44.verdict=reviewed
file.45.path=shared/definitions/pre-action-structure-review-definitions.md
file.45.verdict=reviewed
file.46.path=tests/contract/test_declaration_facts.py
file.46.verdict=reviewed
file.47.path=tests/contract/test_structure_review_declarations.py
file.47.verdict=reviewed
file.48.path=tests/contract/test_structure_review_judgement.py
file.48.verdict=reviewed
file.49.path=tests/contract/test_structure_review_owner.py
file.49.verdict=reviewed
file.50.path=tests/contract/test_structure_review_readonly.py
file.50.verdict=reviewed
file.51.path=tests/contract/test_structure_review_scenarios.py
file.51.verdict=reviewed
file.52.path=tests/fixtures/structure-review/mutations/facts-ceiling-below-two.yaml
file.52.verdict=reviewed
file.53.path=tests/fixtures/structure-review/mutations/facts-ceiling-non-integer.yaml
file.53.verdict=reviewed
file.54.path=tests/fixtures/structure-review/mutations/facts-ceiling-two.yaml
file.54.verdict=reviewed
file.55.path=tests/fixtures/structure-review/mutations/facts-margin-half.yaml
file.55.verdict=reviewed
file.56.path=tests/fixtures/structure-review/mutations/facts-margin-out-of-domain.yaml
file.56.verdict=reviewed
file.57.path=tests/fixtures/structure-review/records/block-unreadable.reading.yaml
file.57.verdict=reviewed
file.58.path=tests/fixtures/structure-review/records/class-evidence-missing.reading.yaml
file.58.verdict=reviewed
file.59.path=tests/fixtures/structure-review/records/class-shape-contradiction.reading.yaml
file.59.verdict=reviewed
file.60.path=tests/fixtures/structure-review/records/conforming-decomposable.reading.yaml
file.60.verdict=reviewed
file.61.path=tests/fixtures/structure-review/records/degraded-not-evaluated.reading.yaml
file.61.verdict=reviewed
file.62.path=tests/fixtures/structure-review/records/digest-mismatch.reading.yaml
file.62.verdict=reviewed
file.63.path=tests/fixtures/structure-review/records/duplicate-unit-id.reading.yaml
file.63.verdict=reviewed
file.64.path=tests/fixtures/structure-review/records/edge-consumption-mismatch.reading.yaml
file.64.verdict=reviewed
file.65.path=tests/fixtures/structure-review/records/forward-edge.reading.yaml
file.65.verdict=reviewed
file.66.path=tests/fixtures/structure-review/records/missing-block.reading.yaml
file.66.verdict=reviewed
file.67.path=tests/fixtures/structure-review/records/must-not-decompose-single-unit.reading.yaml
file.67.verdict=reviewed
file.68.path=tests/fixtures/structure-review/records/must-not-decompose-wrong-code.reading.yaml
file.68.verdict=reviewed
file.69.path=tests/fixtures/structure-review/records/rebaseline-supersession.reading.yaml
file.69.verdict=reviewed
file.70.path=tests/fixtures/structure-review/records/refusal-missing-evidence.reading.yaml
file.70.verdict=reviewed
file.71.path=tests/fixtures/structure-review/records/top-level-unit-divergence.reading.yaml
file.71.verdict=reviewed
file.72.path=tests/fixtures/structure-review/records/unexpected-field.reading.yaml
file.72.verdict=reviewed
file.73.path=tests/fixtures/structure-review/records/zero-unit-trivial.reading.yaml
file.73.verdict=reviewed
file.74.path=tests/fixtures/structure-review/scenarios/atomic-acceptance/atomic-acceptance.reading.yaml
file.74.verdict=reviewed
file.75.path=tests/fixtures/structure-review/scenarios/atomic-acceptance/expected.json
file.75.verdict=reviewed
file.76.path=tests/fixtures/structure-review/scenarios/bot-request/bot-request.reading.yaml
file.76.verdict=reviewed
file.77.path=tests/fixtures/structure-review/scenarios/bot-request/expected.json
file.77.verdict=reviewed
file.78.path=tests/fixtures/structure-review/scenarios/degraded-facts/degraded-facts.reading.yaml
file.78.verdict=reviewed
file.79.path=tests/fixtures/structure-review/scenarios/degraded-facts/expected.json
file.79.verdict=reviewed
file.80.path=tests/fixtures/structure-review/scenarios/fixed-order/expected.json
file.80.verdict=reviewed
file.81.path=tests/fixtures/structure-review/scenarios/fixed-order/fixed-order.reading.yaml
file.81.verdict=reviewed
file.82.path=tests/fixtures/structure-review/scenarios/missing-block/expected.json
file.82.verdict=reviewed
file.83.path=tests/fixtures/structure-review/scenarios/missing-block/missing-block.reading.yaml
file.83.verdict=reviewed
file.84.path=tests/fixtures/structure-review/scenarios/multi-artifact/expected.json
file.84.verdict=reviewed
file.85.path=tests/fixtures/structure-review/scenarios/multi-artifact/multi-artifact.reading.yaml
file.85.verdict=reviewed
file.86.path=tests/fixtures/structure-review/scenarios/no-carrier/expected.json
file.86.verdict=reviewed
file.87.path=tests/fixtures/structure-review/scenarios/no-carrier/no-carrier.reading.yaml
file.87.verdict=reviewed
file.88.path=tests/fixtures/structure-review/scenarios/over-split/ceiling-two.expected.json
file.88.verdict=reviewed
file.89.path=tests/fixtures/structure-review/scenarios/over-split/ceiling-two.reading.yaml
file.89.verdict=reviewed
file.90.path=tests/fixtures/structure-review/scenarios/over-split/expected.json
file.90.verdict=reviewed
file.91.path=tests/fixtures/structure-review/scenarios/over-split/over-split.reading.yaml
file.91.verdict=reviewed
file.92.path=tests/fixtures/structure-review/scenarios/over-split/reordered.expected.json
file.92.verdict=reviewed
file.93.path=tests/fixtures/structure-review/scenarios/over-split/reordered.reading.yaml
file.93.verdict=reviewed
file.94.path=tests/fixtures/structure-review/scenarios/reentry/expected.json
file.94.verdict=reviewed
file.95.path=tests/fixtures/structure-review/scenarios/reentry/reentry.reading.yaml
file.95.verdict=reviewed
file.96.path=tests/fixtures/structure-review/scenarios/single-writer/expected.json
file.96.verdict=reviewed
file.97.path=tests/fixtures/structure-review/scenarios/single-writer/single-writer.reading.yaml
file.97.verdict=reviewed
file.98.path=tests/fixtures/structure-review/scenarios/typo-fix/expected.json
file.98.verdict=reviewed
file.99.path=tests/fixtures/structure-review/scenarios/typo-fix/typo-fix.reading.yaml
file.99.verdict=reviewed
<!-- coverage-receipt:end -->
