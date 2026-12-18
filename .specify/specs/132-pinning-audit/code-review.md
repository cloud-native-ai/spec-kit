# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `132-pinning-audit` |
| **基准** | `1756c919983e0b66a05e40d151a7451eac534258` (`1756c9199`) |
| **目标** | `69d1b255e8ce7214640ead3920788611653c190a` (`69d1b255e`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-18T05:31:37Z` |

## 变更概览

```
 .claude/commands/speckit.implement.md              |     1 +
 .claude/commands/speckit.plan.md                   |     1 +
 .github/prompts/speckit.implement.prompt.md        |     1 +
 .github/prompts/speckit.plan.prompt.md             |     1 +
 .opencode/command/speckit.implement.md             |     1 +
 .opencode/command/speckit.plan.md                  |     1 +
 .qoder/commands/speckit.implement.md               |     1 +
 .qoder/commands/speckit.plan.md                    |     1 +
 .specify/features.md                               |     4 +-
 .specify/features/132-pinning-audit.md             |     8 +-
 .specify/scripts/python/pin-audit.py               |   841 ++
 .specify/shared/declarations/contract.yaml         |     9 +
 .../facts/pinning-declaration-kinds.yaml           |    13 +
 .../declarations/facts/pinning-finding-labels.yaml |    21 +
 .../shared/declarations/facts/pinning-forms.yaml   |    12 +
 .../declarations/facts/pinning-scan-surface.yaml   |    34 +
 .specify/shared/definitions/framework-map.md       |     7 +-
 .specify/shared/definitions/pinning-definitions.md |    77 +-
 .../specs/132-pinning-audit/baseline-failed.txt    |   285 +
 .../notes/pre-change-measurements.md               |   135 +
 .../132-pinning-audit/notes/quickstart-run.md      |   253 +
 .../132-pinning-audit/notes/red-first-evidence.md  |    34 +
 .specify/specs/132-pinning-audit/tasks.md          |    96 +-
 .../test-evidence/closure-verdict-rerun.json       |    38 +
 .../test-evidence/closure-verdict.json             |    38 +
 .../test-evidence/completion-gate-failed-names.txt |     5 +
 .../test-evidence/completion-gate-gate1.txt        |   206 +
 .../test-evidence/completion-gate-gate5.txt        |     7 +
 .../test-evidence/completion-gate.txt              |    52 +
 .../test-evidence/coverage-accounting.txt          |   833 ++
 .../test-evidence/dependencies.txt                 |    38 +
 .../test-evidence/e2-baseline-run.txt              | 12217 +++++++++++++++++++
 .../test-evidence/existing-guards.txt              |   278 +
 .../test-evidence/guard-suite.txt                  |    32 +
 .../test-evidence/implement.jsonl                  |     7 +
 .../test-evidence/pkg3-r2-correction.md            |    70 +
 .../test-evidence/pkg4-current-failed.txt          |     5 +
 .../test-evidence/red-first-2026-12-18.txt         |  3969 ++++++
 .../test-evidence/scope-closure.txt                |   246 +
 .../test-evidence/smoke-2026-12-18.txt             |    21 +
 .../test-evidence/stage-evidence-index.md          |    33 +
 .../test-evidence/us1-engine-verify.txt            |    20 +
 .../132-pinning-audit/test-evidence/us2-facts.txt  |   127 +
 .../132-pinning-audit/test-evidence/us3-owner.txt  |    95 +
 .../test-evidence/us4-mirrors.txt                  |    55 +
 .../132-pinning-audit/test-evidence/us4-wiring.txt |    31 +
 .../test-evidence/us6-evidence-closure.txt         |    77 +
 .../test-evidence/verbatim-check-implement.txt     |    19 +
 .../test-evidence/workspace-implement.json         |   305 +
 .specify/specs/132-pinning-audit/verification.md   |   149 +
 scripts/python/pin-audit.py                        |   841 ++
 shared/declarations/contract.yaml                  |     9 +
 .../facts/pinning-declaration-kinds.yaml           |    13 +
 .../declarations/facts/pinning-finding-labels.yaml |    21 +
 shared/declarations/facts/pinning-forms.yaml       |    12 +
 .../declarations/facts/pinning-scan-surface.yaml   |    34 +
 shared/definitions/framework-map.md                |     7 +-
 shared/definitions/pinning-definitions.md          |    77 +-
 templates/commands/implement.md                    |     1 +
 templates/commands/plan.md                         |     1 +
 tests/contract/test_declaration_facts.py           |    11 +-
 tests/contract/test_pin_audit_declarations.py      |   303 +
 tests/contract/test_pin_audit_engine.py            |  1388 +++
 tests/contract/test_pin_audit_owner.py             |   289 +
 tests/contract/test_pin_audit_wiring.py            |   219 +
 tests/contract/test_pinning_owner_page.py          |     3 +-
 tests/integration/test_pinning_audit_init.py       |   123 +
 67 files changed, 24097 insertions(+), 65 deletions(-)
```

---

## Review 意见


### 🟠 [IMPORTANT] scripts/python/pin-audit.py (Line 312)

> FENCE_RE toggles in_fence on any line starting with triple-backtick or triple-tilde regardless of the opening delimiter type or run length (lines 113 and 312-314). A fenced block opened with triple-backtick that contains a line starting with triple-tilde flips in_fence back to False, so a later <!-- pin inside the same code block is parsed as a real declaration (reproduced: fixture returns invalid-declaration for a block fully inside the fence). This violates contracts/declaration-and-emphasis.contract.md C-01 (lines inside fenced code blocks MUST NOT be recognized). Fix: remember the opening fence marker (char + length) and close only on a matching fence line.

<sub>13:31:37</sub>


### 🟢 [SUGGESTION] scripts/python/pin-audit.py (Line 413)

> target = workspace / path_part accepts absolute paths and .. traversal, so a site/owner locator can read files outside the workspace root (a ../outside.md#Rule probe resolved and read the target; adjacency then rejected the declaration as invalid-declaration). Locators are defined repo-relative (data-model E-2); consider rejecting resolved paths outside the workspace as unresolvable instead of reading them.

<sub>13:31:37</sub>


### 🟢 [SUGGESTION] scripts/python/pin-audit.py (Line 280)

> _comment_mask ignores fenced code blocks: an unclosed <!-- inside a fenced example marks every following line as comment until a --> appears, and the mask drives _nearest_heading adjacency detection, so a genuine declaration heading below such an example can be skipped as a comment. Apply the mask only outside fences.

<sub>13:31:37</sub>


### ⚪ [NITPICK] scripts/python/pin-audit.py (Line 203)

> _closed_members compares set(members) != set(expected), so a closed-set fact with duplicated members (for example [pin, pin, emphasis]) still passes startup validation. A length check would treat duplicate rows as corrupt input.

<sub>13:31:41</sub>


### 🟢 [SUGGESTION] scripts/python/pin-audit.py (Line 392)

> _heading_texts counts any line matching ^#{1,6}\s inside fenced code blocks in the target file; a document that shows a heading example inside a fence plus a real heading with the same text would make count 2 and emit a false stale-pin. Heading counting should skip fenced regions the same way declaration scanning does.

<sub>13:31:41</sub>


### 👍 [PRAISE] scripts/python/pin-audit.py (Line 37)

> Read-only discipline is layered and test-backed: sys.dont_write_bytecode = True is set before sibling imports, the single delegated subprocess gets PYTHONDONTWRITEBYTECODE=1, and the guards assert tree-hash invariance and a socket-blocked probe.

<sub>13:31:41</sub>


### 👍 [PRAISE] tests/contract/test_pin_audit_engine.py (Line 1)

> 93 subprocess-driven cases cover the C-01 to C-20 matrices: red/green finding fixtures, exit-3-over-1 precedence, two-run byte identity, and fact-missing/corrupt/mismatch exit 2 executed in a copied tmp engine repo (the real tree is never mutated).

<sub>13:31:41</sub>


### 👍 [PRAISE] shared/definitions/pinning-definitions.md (Line 177)

> The explicit two-axis table disambiguates Declaration Form (pointer/inline) from the existing four-member Pin Forms closed set without redefining the existing closed tables or counting unit; the same-trip FACES guard extension is additive (11 to 12).

<sub>13:31:41</sub>


> **未提交范围（未评审）**: 8 个未提交路径未计入本次评审对象（.specify/specs/132-pinning-audit/test-evidence/review-arc.json, .specify/specs/132-pinning-audit/test-evidence/review-mirrors.txt, .specify/specs/132-pinning-audit/test-evidence/review-new-failures.txt, .specify/specs/132-pinning-audit/test-evidence/review-receipt-output.txt, .specify/specs/132-pinning-audit/test-evidence/review-smoke-run.txt, .specify/specs/132-pinning-audit/test-evidence/review-targeted-failed-names.txt, .specify/specs/132-pinning-audit/test-evidence/review-targeted.txt, .specify/specs/132-pinning-audit/test-evidence/workspace-review.json）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=1756c919983e0b66a05e40d151a7451eac534258
head=69d1b255e8ce7214640ead3920788611653c190a
base_source=explicit
renderer=text
changed_files=67
judged_files=59
skipped_files=8
gap_files=0
lines_added=6272
lines_deleted=65
file.01.path=.claude/commands/speckit.implement.md
file.01.verdict=reviewed
file.02.path=.claude/commands/speckit.plan.md
file.02.verdict=reviewed
file.03.path=.github/prompts/speckit.implement.prompt.md
file.03.verdict=reviewed
file.04.path=.github/prompts/speckit.plan.prompt.md
file.04.verdict=reviewed
file.05.path=.opencode/command/speckit.implement.md
file.05.verdict=reviewed
file.06.path=.opencode/command/speckit.plan.md
file.06.verdict=reviewed
file.07.path=.qoder/commands/speckit.implement.md
file.07.verdict=reviewed
file.08.path=.qoder/commands/speckit.plan.md
file.08.verdict=reviewed
file.09.path=.specify/features.md
file.09.verdict=reviewed
file.10.path=.specify/features/132-pinning-audit.md
file.10.verdict=reviewed
file.11.path=.specify/scripts/python/pin-audit.py
file.11.verdict=reviewed
file.12.path=.specify/shared/declarations/contract.yaml
file.12.verdict=reviewed
file.13.path=.specify/shared/declarations/facts/pinning-declaration-kinds.yaml
file.13.verdict=reviewed
file.14.path=.specify/shared/declarations/facts/pinning-finding-labels.yaml
file.14.verdict=reviewed
file.15.path=.specify/shared/declarations/facts/pinning-forms.yaml
file.15.verdict=reviewed
file.16.path=.specify/shared/declarations/facts/pinning-scan-surface.yaml
file.16.verdict=reviewed
file.17.path=.specify/shared/definitions/framework-map.md
file.17.verdict=reviewed
file.18.path=.specify/shared/definitions/pinning-definitions.md
file.18.verdict=reviewed
file.19.path=.specify/specs/132-pinning-audit/baseline-failed.txt
file.19.verdict=skipped
file.19.reason=generated
file.20.path=.specify/specs/132-pinning-audit/notes/pre-change-measurements.md
file.20.verdict=reviewed
file.21.path=.specify/specs/132-pinning-audit/notes/quickstart-run.md
file.21.verdict=reviewed
file.22.path=.specify/specs/132-pinning-audit/notes/red-first-evidence.md
file.22.verdict=reviewed
file.23.path=.specify/specs/132-pinning-audit/tasks.md
file.23.verdict=reviewed
file.24.path=.specify/specs/132-pinning-audit/test-evidence/closure-verdict-rerun.json
file.24.verdict=reviewed
file.25.path=.specify/specs/132-pinning-audit/test-evidence/closure-verdict.json
file.25.verdict=reviewed
file.26.path=.specify/specs/132-pinning-audit/test-evidence/completion-gate-failed-names.txt
file.26.verdict=skipped
file.26.reason=generated
file.27.path=.specify/specs/132-pinning-audit/test-evidence/completion-gate-gate1.txt
file.27.verdict=skipped
file.27.reason=generated
file.28.path=.specify/specs/132-pinning-audit/test-evidence/completion-gate-gate5.txt
file.28.verdict=reviewed
file.29.path=.specify/specs/132-pinning-audit/test-evidence/completion-gate.txt
file.29.verdict=reviewed
file.30.path=.specify/specs/132-pinning-audit/test-evidence/coverage-accounting.txt
file.30.verdict=skipped
file.30.reason=generated
file.31.path=.specify/specs/132-pinning-audit/test-evidence/dependencies.txt
file.31.verdict=reviewed
file.32.path=.specify/specs/132-pinning-audit/test-evidence/e2-baseline-run.txt
file.32.verdict=skipped
file.32.reason=generated
file.33.path=.specify/specs/132-pinning-audit/test-evidence/existing-guards.txt
file.33.verdict=reviewed
file.34.path=.specify/specs/132-pinning-audit/test-evidence/guard-suite.txt
file.34.verdict=reviewed
file.35.path=.specify/specs/132-pinning-audit/test-evidence/implement.jsonl
file.35.verdict=reviewed
file.36.path=.specify/specs/132-pinning-audit/test-evidence/pkg3-r2-correction.md
file.36.verdict=reviewed
file.37.path=.specify/specs/132-pinning-audit/test-evidence/pkg4-current-failed.txt
file.37.verdict=skipped
file.37.reason=generated
file.38.path=.specify/specs/132-pinning-audit/test-evidence/red-first-2026-12-18.txt
file.38.verdict=skipped
file.38.reason=generated
file.39.path=.specify/specs/132-pinning-audit/test-evidence/scope-closure.txt
file.39.verdict=reviewed
file.40.path=.specify/specs/132-pinning-audit/test-evidence/smoke-2026-12-18.txt
file.40.verdict=reviewed
file.41.path=.specify/specs/132-pinning-audit/test-evidence/stage-evidence-index.md
file.41.verdict=reviewed
file.42.path=.specify/specs/132-pinning-audit/test-evidence/us1-engine-verify.txt
file.42.verdict=reviewed
file.43.path=.specify/specs/132-pinning-audit/test-evidence/us2-facts.txt
file.43.verdict=reviewed
file.44.path=.specify/specs/132-pinning-audit/test-evidence/us3-owner.txt
file.44.verdict=reviewed
file.45.path=.specify/specs/132-pinning-audit/test-evidence/us4-mirrors.txt
file.45.verdict=reviewed
file.46.path=.specify/specs/132-pinning-audit/test-evidence/us4-wiring.txt
file.46.verdict=reviewed
file.47.path=.specify/specs/132-pinning-audit/test-evidence/us6-evidence-closure.txt
file.47.verdict=reviewed
file.48.path=.specify/specs/132-pinning-audit/test-evidence/verbatim-check-implement.txt
file.48.verdict=reviewed
file.49.path=.specify/specs/132-pinning-audit/test-evidence/workspace-implement.json
file.49.verdict=skipped
file.49.reason=generated
file.50.path=.specify/specs/132-pinning-audit/verification.md
file.50.verdict=reviewed
file.51.path=scripts/python/pin-audit.py
file.51.verdict=reviewed
file.52.path=shared/declarations/contract.yaml
file.52.verdict=reviewed
file.53.path=shared/declarations/facts/pinning-declaration-kinds.yaml
file.53.verdict=reviewed
file.54.path=shared/declarations/facts/pinning-finding-labels.yaml
file.54.verdict=reviewed
file.55.path=shared/declarations/facts/pinning-forms.yaml
file.55.verdict=reviewed
file.56.path=shared/declarations/facts/pinning-scan-surface.yaml
file.56.verdict=reviewed
file.57.path=shared/definitions/framework-map.md
file.57.verdict=reviewed
file.58.path=shared/definitions/pinning-definitions.md
file.58.verdict=reviewed
file.59.path=templates/commands/implement.md
file.59.verdict=reviewed
file.60.path=templates/commands/plan.md
file.60.verdict=reviewed
file.61.path=tests/contract/test_declaration_facts.py
file.61.verdict=reviewed
file.62.path=tests/contract/test_pin_audit_declarations.py
file.62.verdict=reviewed
file.63.path=tests/contract/test_pin_audit_engine.py
file.63.verdict=reviewed
file.64.path=tests/contract/test_pin_audit_owner.py
file.64.verdict=reviewed
file.65.path=tests/contract/test_pin_audit_wiring.py
file.65.verdict=reviewed
file.66.path=tests/contract/test_pinning_owner_page.py
file.66.verdict=reviewed
file.67.path=tests/integration/test_pinning_audit_init.py
file.67.verdict=reviewed
<!-- coverage-receipt:end -->
