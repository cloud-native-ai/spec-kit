# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `140-legacy-cleanup-boundaries` |
| **基准** | `7db93c5ac47363cfe678ca68d304f549d6929c8c` (`7db93c5ac`) |
| **目标** | `ae99fc9da6c6e8cde0bf4f7e7fa3d60d8ebab263` (`ae99fc9da`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-25T12:47:06Z` |

## 变更概览

```
 .../records/20261225T124225099077Z-b1a01251.json   |     1 +
 .specify/features.md                               |     4 +-
 .specify/features/140-legacy-cleanup-boundaries.md |     5 +-
 .../20261225T124229Z-skill-implement-feature.md    |    23 +
 ...140a-140-legacy-cleanup-boundaries-implement.md |    59 +
 ...on-skill-implement-feature-r20261225t072425z.md |   202 +
 .../baseline-failed.txt                            |   291 +
 .../checkpoints/07-implement.md                    |    26 +
 .../notes/pre-change-measurements.md               |    39 +
 .../notes/quickstart-run.md                        |   141 +
 .../notes/red-first-evidence.md                    |    24 +
 .../specs/140-legacy-cleanup-boundaries/tasks.md   |   112 +-
 .../test-evidence/close-out-receipt.txt            |    29 +
 .../test-evidence/closure-verdict-rerun.json       |    38 +
 .../test-evidence/closure-verdict.json             |    38 +
 .../test-evidence/containment-claims-check.txt     |    33 +
 .../test-evidence/dated-readonly-check.txt         |   441 +
 .../test-evidence/docs-sync-eval.txt               |    38 +
 .../test-evidence/e2-baseline-run.txt              | 15476 +++++++++++++++++++
 .../test-evidence/failure-semantics-check.txt      |    21 +
 .../test-evidence/final-regression-failed.txt      |     0
 .../test-evidence/final-regression-run.txt         |    36 +
 .../test-evidence/final-targeted-failed.txt        |     0
 .../test-evidence/final-targeted-run.txt           |    39 +
 .../test-evidence/four-kinds-nonregression.txt     |    19 +
 .../test-evidence/idempotence-check.txt            |    19 +
 .../test-evidence/implement-gates.txt              |    94 +
 .../implement-pkg1-gitignore-gate.txt              |     9 +
 .../implement-pkg2-gitignore-gate.txt              |     6 +
 .../implement-pkg3-gitignore-gate.txt              |     6 +
 .../implement-pkg4-gitignore-gate.txt              |     8 +
 .../implement-pkg5-gitignore-gate.txt              |     9 +
 .../implement-pkg6-gitignore-gate.txt              |    30 +
 .../test-evidence/lifecycle-closure-check.txt      |    47 +
 .../test-evidence/manifest-lifecycle-check.txt     |    25 +
 .../test-evidence/mutation-drill.txt               |    55 +
 .../test-evidence/non-goals-check.txt              |    47 +
 .../test-evidence/obsolete-kinds-check.txt         |    28 +
 .../test-evidence/pinned-test-set-check.txt        |    52 +
 .../test-evidence/pkg2-legacy-asset-check.txt      |    87 +
 .../test-evidence/red-run-asset-cleanup-t009.txt   |   227 +
 .../test-evidence/red-run-boundaries-t007.txt      |   540 +
 .../test-evidence/red-run-single-source-t008.txt   |   108 +
 .../test-evidence/scope-closure-check.txt          |    88 +
 .../test-evidence/single-source-guard-check.txt    |    44 +
 .../test-evidence/smoke-run.txt                    |    18 +
 .../test-evidence/stage-evidence-index.md          |    46 +
 .../test-evidence/stage-gates-check.txt            |    45 +
 .../test-evidence/supersession-check.txt           |    50 +
 .../test-evidence/tasks-measurements.txt           |    12 +
 .../test-evidence/test-obligation-check.txt        |    51 +
 .../test-evidence/us1-guard-check.txt              |    27 +
 .../test-evidence/us2-guard-check.txt              |    41 +
 .../test-evidence/us3-guard-check.txt              |    33 +
 .../test-evidence/us4-failed.txt                   |     0
 .../test-evidence/us4-guard-check.txt              |    92 +
 .../test-evidence/us5-guard-check.txt              |    40 +
 .../test-evidence/user-zero-touch-check.txt        |    18 +
 .../test-evidence/verbatim-check-closure.txt       |    39 +
 .../test-evidence/verbatim-check-tasks.txt         |    17 +
 .../140-legacy-cleanup-boundaries/verification.md  |   136 +
 docs/reference/commands/migrate.md                 |    16 +
 src/specify_cli/__init__.py                        |   553 +-
 .../contract/test_legacy_asset_cleanup_contract.py |   131 +-
 .../test_legacy_cleanup_boundaries_contract.py     |  1597 ++
 ..._legacy_cleanup_single_source_guard_contract.py |   522 +
 tests/fixtures/ai_tools_support.py                 |   338 +
 67 files changed, 22341 insertions(+), 145 deletions(-)
```

---

## Review 意见


### 🟠 [IMPORTANT] src/specify_cli/__init__.py (Line 6056)

> The new migrate path _migrate_dir_symlink_prefixes() is untested. Every directory-symlink fixture (including test_agent_dir_symlink_lexical_and_no_descent and test_non_real_prefix_stale_manifest_entries_are_retained) calls only init cleanup; no migrate --apply test contains a .claude/agents / .github/agents / .opencode/agents symlink. Contract C-31 / quickstart premise (7) explicitly requires prefix manifest entries to be retained after BOTH init cleanup and migrate --apply, with the symlink preserved and unlinked. If _migrate_dir_symlink_prefixes were removed, no test would turn red. Fix: add migrate --apply cases for a preserved target-mismatch prefix and a candidate prefix that is unlinked (plus a dangling child link), asserting manifest entries retained, target bytes unchanged, status=done/archiveTo, and empty product-root prune.

<sub>20:55:42</sub>


### ❓ [QUESTION] src/specify_cli/__init__.py (Line 2443)

> _read_render_manifest_entries() returns {} both when no manifest exists and when it is unreadable or malformed JSON (lines 2443-2452). With the new removed-unregistered-agent-render rule, a malformed/unreadable manifest makes every roster-slug regular file in .claude/agents etc. a deletion candidate, so a hand-edited render that would be preserved as manifest-hash-mismatch can be deleted instead. Is 'no valid render-manifest entry' intended to include an unreadable/corrupt manifest? If not, distinguish absent from unreadable/corrupt (e.g., suppress unregistered-render candidates or surface attention when the manifest exists but cannot be parsed).

<sub>20:55:42</sub>


### 🟢 [SUGGESTION] src/specify_cli/__init__.py (Line 2843)

> Rejected-key cleanup does not consult _under_dir_symlink_prefix (branch 2843-2859). An illegal key whose lexical relative path is under a dir-symlink prefix that was unlinked this run sees its ancestor missing (_path_has_ancestor_symlink returns False), then os.lstat raises FileNotFoundError and the entry is dropped; when the same dir symlink is preserved, _path_has_ancestor_symlink returns True and the entry is kept. That contradicts C-27 'prefix entries zero-treatment whether the link is preserved or unlinked'. Decide precedence and make both states consistent; if C-27 zero-treatment wins, add _under_dir_symlink_prefix(lexical_rel) to the rejected branch before the ancestor/lstat probe, and add tests for illegal keys under preserved vs unlinked prefixes.

<sub>20:55:42</sub>


### 🟢 [SUGGESTION] tests/contract/test_legacy_cleanup_boundaries_contract.py (Line 615)

> The unreadable-file cases (lines 615, 691, 705) use content that already mismatches ('# unmatched\n', '# different\n', '# other\n'), so digest-mismatch holds even if the OSError handler were deleted; chmod 0 also does not block root. The C-26 read-failure paths in ignore and alias code are therefore not reliably exercised. Fix: make the readable content match the expected digest/reference, then force the read failure via monkeypatch on Path.read_bytes raising OSError (or skip when os.geteuid()==0).

<sub>20:55:42</sub>


### 🟢 [SUGGESTION] src/specify_cli/__init__.py (Line 2517)

> _enumerate_legacy_asset_decisions is now ~205 lines with deeply nested precedence and repeated lstat/branch blocks; extracting per-kind helpers (commands, aliases/ignores, agent-dir entries) around the single ordered sort would reduce P3 complexity without adding a second decision source. Also hoist set(_OBSOLETE_IGNORE_SHA256[ignore_rel]) out of the per-iteration loop at line 2605 (store frozensets/sets in the registry constant).

<sub>20:55:42</sub>


### ⚪ [NITPICK] tests/contract/test_legacy_cleanup_boundaries_contract.py (Line 17)

> Unused imports shutil and LEGACY_AGENT_DIR_LAYOUTS (line 17/26; also RETIRED_COPILOTIGNORE_CONTENT, write_directory in test_legacy_asset_cleanup_contract.py:23/29 and write_real_dir_stale_manifest_entry unused in fixtures:591); seven trailing blank lines at EOF (git diff --check flags line 1592 'new blank line at EOF'); and line 1074 assert '.claude/./agents/protected.md' not in out_text or 'rejected' in out_text is tautological because the rejected line is printed — assert the path is absent from summary.preserved/preserved output lines instead.

<sub>20:55:42</sub>


### ⚪ [NITPICK] docs/reference/commands/migrate.md (Line 94)

> Line 94 says alias bytes equal .specify/instructions.md, while code additionally requires the reference to be a readable regular file (symlink/directory/missing yields digest-mismatch); line 100's '(--apply only; dry-run never prunes)' reads as migrate-scoped but init cleanup also prunes per FR-012 — scope the sentence explicitly. Otherwise the section matches code accurately.

<sub>20:55:42</sub>


### ⚪ [NITPICK] src/specify_cli/__init__.py (Line 6835)

> init() creates and threads InitializationResultSummary per C-14, but never renders or reads it after copy_local_templates; only tests observe the populated fields (cleanup prints the same lines directly). Consider rendering summary.render_rich() at completion or add a comment stating it is intentionally unused in the command path.

<sub>20:55:42</sub>


### 👍 [PRAISE] src/specify_cli/__init__.py (Line 2354)

> Pure lexical link normalization (abspath+normpath, no realpath, dangling links handled) with exact path-segment boundary (actual == root or startswith(root + os.sep)); strict S_ISREG/S_ISLNK gates before reads/unlinks (e.g. lines 2560-2600, 2662-2679) avoid FIFO hangs and symlink-target writes.

<sub>20:55:42</sub>


### 👍 [PRAISE] src/specify_cli/__init__.py (Line 2883)

> _prune_legacy_empty_ancestors implements the global dedup/depth-sorted D-set, real-directory lstat guard, and rmdir failure skip cleanly and is shared by init and migrate; _migrate_disposed_legacy_paths filters strictly on done archive items.

<sub>20:55:42</sub>


### 👍 [PRAISE] tests/contract/test_legacy_cleanup_single_source_guard_contract.py (Line 458)

> Closed-set/AST pins plus a temp-copy mutation drill (duplicate roster, digest, product roots, dropped slug) that never touches the real source; production-surface scan is a solid regression net.

<sub>20:55:42</sub>

---

## Important — responses（`important` 不阻断迁移，逐条回应）

> Per `.specify/shared/workflow/acceptance-hardening.md` § Status Transition — `important` items do not block the `Implemented → Ready for Review` transition, and each one is answered. The review stage's write face is read-only for code/tests, so the answers record disposition rather than an in-place fix; the reviewed tree's current tests pass and the gap is a missing migrate-side node, not a failing assertion.

1. **Response to important #1 (`src/specify_cli/__init__.py:6056`, `_migrate_dir_symlink_prefixes` untested)**: **confirmed** — contract C-31 and quickstart premise (7) require directory-symlink manifest-prefix entries to remain zero-disposition after both init cleanup and migrate `--apply` (symlink preserved and unlinked states); the current new-guard fixture exercises only init cleanup, so `_migrate_dir_symlink_prefixes` has no direct red-capability test. Disposition: accepted for a follow-up test repair (out of this review's read-only write surface); the implementation helper mirrors `_legacy_dir_symlink_prefixes` and the migrate apply path calls it at `src/specify_cli/__init__.py:6121-6122`, so no main-flow defect is observed; add migrate `--apply` preserved/unlinked dir-symlink cases in the follow-up.

## Question — response（记录回应，不构成阻断）

1. **Response to question #1 (`src/specify_cli/__init__.py:2443`, malformed/unreadable render manifest)**: Under FR-004/FR-006/FR-007 the candidate predicate is literally "无合法 manifest 条目"; an unreadable/malformed manifest yields no readable valid entry, so current behavior is consistent with the literal specification (an unreadable manifest cannot prove the file is a manifest-recorded render). Follow-up consideration for the spec owner: distinguish "manifest absent" from "manifest present but corrupt" and surface attention rather than treating corrupt as empty; recorded as a follow-up question, not a defect against the current contract.


> **未提交范围（未评审）**: 24 个未提交路径未计入本次评审对象（.specify/specs/140-legacy-cleanup-boundaries/review.md, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-analyze-recheck.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-arc-output.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-arc-premigration.json, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-base.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-changed-paths.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-closure-chain.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-code-start.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-mirror-delta.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-mirrors.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-new-failures.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-new-guard.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-receipt-output.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-scope-check.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-script-interface.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-selected-paths.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-selection.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-smoke.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-stage-gates.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-targeted-failed.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-targeted.rc, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-targeted.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review-triage.txt, .specify/specs/140-legacy-cleanup-boundaries/test-evidence/review.jsonl）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=7db93c5ac47363cfe678ca68d304f549d6929c8c
head=ae99fc9da6c6e8cde0bf4f7e7fa3d60d8ebab263
base_source=explicit
renderer=text
changed_files=67
judged_files=15
skipped_files=52
gap_files=0
lines_added=3545
lines_deleted=145
file.01.path=.specify/exec-quant/records/20261225T124225099077Z-b1a01251.json
file.01.verdict=skipped
file.01.reason=generated
file.02.path=.specify/features.md
file.02.verdict=reviewed
file.03.path=.specify/features/140-legacy-cleanup-boundaries.md
file.03.verdict=reviewed
file.04.path=.specify/feedback/20261225T124229Z-skill-implement-feature.md
file.04.verdict=skipped
file.04.reason=generated
file.05.path=.specify/retention/closeout/20261225T124259Z-r20261225T072425Z-140a-140-legacy-cleanup-boundaries-implement.md
file.05.verdict=skipped
file.05.reason=generated
file.06.path=.specify/session/20261225T124222Z-run-determination-skill-implement-feature-r20261225t072425z.md
file.06.verdict=skipped
file.06.reason=generated
file.07.path=.specify/specs/140-legacy-cleanup-boundaries/baseline-failed.txt
file.07.verdict=skipped
file.07.reason=generated
file.08.path=.specify/specs/140-legacy-cleanup-boundaries/checkpoints/07-implement.md
file.08.verdict=reviewed
file.09.path=.specify/specs/140-legacy-cleanup-boundaries/notes/pre-change-measurements.md
file.09.verdict=reviewed
file.10.path=.specify/specs/140-legacy-cleanup-boundaries/notes/quickstart-run.md
file.10.verdict=reviewed
file.11.path=.specify/specs/140-legacy-cleanup-boundaries/notes/red-first-evidence.md
file.11.verdict=reviewed
file.12.path=.specify/specs/140-legacy-cleanup-boundaries/tasks.md
file.12.verdict=reviewed
file.13.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/close-out-receipt.txt
file.13.verdict=skipped
file.13.reason=generated
file.14.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/closure-verdict-rerun.json
file.14.verdict=skipped
file.14.reason=generated
file.15.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/closure-verdict.json
file.15.verdict=skipped
file.15.reason=generated
file.16.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/containment-claims-check.txt
file.16.verdict=skipped
file.16.reason=generated
file.17.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/dated-readonly-check.txt
file.17.verdict=skipped
file.17.reason=generated
file.18.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/docs-sync-eval.txt
file.18.verdict=skipped
file.18.reason=generated
file.19.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/e2-baseline-run.txt
file.19.verdict=skipped
file.19.reason=generated
file.20.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/failure-semantics-check.txt
file.20.verdict=skipped
file.20.reason=generated
file.21.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/final-regression-failed.txt
file.21.verdict=skipped
file.21.reason=generated
file.22.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/final-regression-run.txt
file.22.verdict=skipped
file.22.reason=generated
file.23.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/final-targeted-failed.txt
file.23.verdict=skipped
file.23.reason=generated
file.24.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/final-targeted-run.txt
file.24.verdict=skipped
file.24.reason=generated
file.25.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/four-kinds-nonregression.txt
file.25.verdict=skipped
file.25.reason=generated
file.26.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/idempotence-check.txt
file.26.verdict=skipped
file.26.reason=generated
file.27.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/implement-gates.txt
file.27.verdict=skipped
file.27.reason=generated
file.28.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/implement-pkg1-gitignore-gate.txt
file.28.verdict=skipped
file.28.reason=generated
file.29.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/implement-pkg2-gitignore-gate.txt
file.29.verdict=skipped
file.29.reason=generated
file.30.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/implement-pkg3-gitignore-gate.txt
file.30.verdict=skipped
file.30.reason=generated
file.31.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/implement-pkg4-gitignore-gate.txt
file.31.verdict=skipped
file.31.reason=generated
file.32.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/implement-pkg5-gitignore-gate.txt
file.32.verdict=skipped
file.32.reason=generated
file.33.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/implement-pkg6-gitignore-gate.txt
file.33.verdict=skipped
file.33.reason=generated
file.34.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/lifecycle-closure-check.txt
file.34.verdict=skipped
file.34.reason=generated
file.35.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/manifest-lifecycle-check.txt
file.35.verdict=skipped
file.35.reason=generated
file.36.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/mutation-drill.txt
file.36.verdict=skipped
file.36.reason=generated
file.37.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/non-goals-check.txt
file.37.verdict=skipped
file.37.reason=generated
file.38.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/obsolete-kinds-check.txt
file.38.verdict=skipped
file.38.reason=generated
file.39.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/pinned-test-set-check.txt
file.39.verdict=skipped
file.39.reason=generated
file.40.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/pkg2-legacy-asset-check.txt
file.40.verdict=skipped
file.40.reason=generated
file.41.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/red-run-asset-cleanup-t009.txt
file.41.verdict=skipped
file.41.reason=generated
file.42.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/red-run-boundaries-t007.txt
file.42.verdict=skipped
file.42.reason=generated
file.43.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/red-run-single-source-t008.txt
file.43.verdict=skipped
file.43.reason=generated
file.44.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/scope-closure-check.txt
file.44.verdict=skipped
file.44.reason=generated
file.45.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/single-source-guard-check.txt
file.45.verdict=skipped
file.45.reason=generated
file.46.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/smoke-run.txt
file.46.verdict=skipped
file.46.reason=generated
file.47.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/stage-evidence-index.md
file.47.verdict=reviewed
file.48.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/stage-gates-check.txt
file.48.verdict=skipped
file.48.reason=generated
file.49.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/supersession-check.txt
file.49.verdict=skipped
file.49.reason=generated
file.50.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/tasks-measurements.txt
file.50.verdict=skipped
file.50.reason=generated
file.51.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/test-obligation-check.txt
file.51.verdict=skipped
file.51.reason=generated
file.52.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/us1-guard-check.txt
file.52.verdict=skipped
file.52.reason=generated
file.53.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/us2-guard-check.txt
file.53.verdict=skipped
file.53.reason=generated
file.54.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/us3-guard-check.txt
file.54.verdict=skipped
file.54.reason=generated
file.55.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/us4-failed.txt
file.55.verdict=skipped
file.55.reason=generated
file.56.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/us4-guard-check.txt
file.56.verdict=skipped
file.56.reason=generated
file.57.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/us5-guard-check.txt
file.57.verdict=skipped
file.57.reason=generated
file.58.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/user-zero-touch-check.txt
file.58.verdict=skipped
file.58.reason=generated
file.59.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/verbatim-check-closure.txt
file.59.verdict=skipped
file.59.reason=generated
file.60.path=.specify/specs/140-legacy-cleanup-boundaries/test-evidence/verbatim-check-tasks.txt
file.60.verdict=skipped
file.60.reason=generated
file.61.path=.specify/specs/140-legacy-cleanup-boundaries/verification.md
file.61.verdict=reviewed
file.62.path=docs/reference/commands/migrate.md
file.62.verdict=reviewed
file.63.path=src/specify_cli/__init__.py
file.63.verdict=reviewed
file.64.path=tests/contract/test_legacy_asset_cleanup_contract.py
file.64.verdict=reviewed
file.65.path=tests/contract/test_legacy_cleanup_boundaries_contract.py
file.65.verdict=reviewed
file.66.path=tests/contract/test_legacy_cleanup_single_source_guard_contract.py
file.66.verdict=reviewed
file.67.path=tests/fixtures/ai_tools_support.py
file.67.verdict=reviewed
<!-- coverage-receipt:end -->
