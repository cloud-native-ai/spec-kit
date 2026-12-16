# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `127-deterministic-checklist-gate` |
| **基准** | `a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe` (`a5627d6b7`) |
| **目标** | `6871f2aeea406f5247db42e9b2b478aadbdefb95` (`6871f2aee`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-16T12:06:48Z` |

## 变更概览

```
 .claude/commands/speckit.analyze.md                |    2 +-
 .claude/commands/speckit.anchor.md                 |    2 +-
 .claude/commands/speckit.checklist.md              |    4 +-
 .claude/commands/speckit.clarify.md                |    2 +-
 .claude/commands/speckit.derive.md                 |    2 +-
 .claude/commands/speckit.docs.md                   |    2 +-
 .claude/commands/speckit.feedback.md               |    2 +-
 .claude/commands/speckit.goal.md                   |    2 +-
 .claude/commands/speckit.history.md                |    2 +-
 .claude/commands/speckit.implement.md              |    2 +-
 .claude/commands/speckit.improve.md                |    2 +-
 .claude/commands/speckit.instructions.md           |    2 +-
 .claude/commands/speckit.interview.md              |    2 +-
 .claude/commands/speckit.measure.md                |    2 +-
 .claude/commands/speckit.plan.md                   |    2 +-
 .claude/commands/speckit.requirements.md           |    2 +-
 .claude/commands/speckit.research.md               |    2 +-
 .claude/commands/speckit.review.md                 |    2 +-
 .claude/commands/speckit.sanitize.md               |    2 +-
 .claude/commands/speckit.seal.md                   |    2 +-
 .claude/commands/speckit.session.md                |    2 +-
 .claude/commands/speckit.skills.md                 |    2 +-
 .claude/commands/speckit.status.md                 |    2 +-
 .claude/commands/speckit.tasks.md                  |    2 +-
 .claude/commands/speckit.team.md                   |    2 +-
 .claude/commands/speckit.todo.md                   |    2 +-
 .claude/commands/speckit.tools.md                  |    2 +-
 .github/prompts/speckit.analyze.prompt.md          |    2 +-
 .github/prompts/speckit.anchor.prompt.md           |    2 +-
 .github/prompts/speckit.checklist.prompt.md        |    4 +-
 .github/prompts/speckit.clarify.prompt.md          |    2 +-
 .github/prompts/speckit.derive.prompt.md           |    2 +-
 .github/prompts/speckit.docs.prompt.md             |    2 +-
 .github/prompts/speckit.feedback.prompt.md         |    2 +-
 .github/prompts/speckit.goal.prompt.md             |    2 +-
 .github/prompts/speckit.history.prompt.md          |    2 +-
 .github/prompts/speckit.implement.prompt.md        |    2 +-
 .github/prompts/speckit.improve.prompt.md          |    2 +-
 .github/prompts/speckit.instructions.prompt.md     |    2 +-
 .github/prompts/speckit.interview.prompt.md        |    2 +-
 .github/prompts/speckit.measure.prompt.md          |    2 +-
 .github/prompts/speckit.plan.prompt.md             |    2 +-
 .github/prompts/speckit.requirements.prompt.md     |    2 +-
 .github/prompts/speckit.research.prompt.md         |    2 +-
 .github/prompts/speckit.review.prompt.md           |    2 +-
 .github/prompts/speckit.sanitize.prompt.md         |    2 +-
 .github/prompts/speckit.seal.prompt.md             |    2 +-
 .github/prompts/speckit.session.prompt.md          |    2 +-
 .github/prompts/speckit.skills.prompt.md           |    2 +-
 .github/prompts/speckit.status.prompt.md           |    2 +-
 .github/prompts/speckit.tasks.prompt.md            |    2 +-
 .github/prompts/speckit.team.prompt.md             |    2 +-
 .github/prompts/speckit.todo.prompt.md             |    2 +-
 .github/prompts/speckit.tools.prompt.md            |    2 +-
 .opencode/command/speckit.analyze.md               |    2 +-
 .opencode/command/speckit.anchor.md                |    2 +-
 .opencode/command/speckit.checklist.md             |    4 +-
 .opencode/command/speckit.clarify.md               |    2 +-
 .opencode/command/speckit.derive.md                |    2 +-
 .opencode/command/speckit.docs.md                  |    2 +-
 .opencode/command/speckit.feedback.md              |    2 +-
 .opencode/command/speckit.goal.md                  |    2 +-
 .opencode/command/speckit.history.md               |    2 +-
 .opencode/command/speckit.implement.md             |    2 +-
 .opencode/command/speckit.improve.md               |    2 +-
 .opencode/command/speckit.instructions.md          |    2 +-
 .opencode/command/speckit.interview.md             |    2 +-
 .opencode/command/speckit.measure.md               |    2 +-
 .opencode/command/speckit.plan.md                  |    2 +-
 .opencode/command/speckit.requirements.md          |    2 +-
 .opencode/command/speckit.research.md              |    2 +-
 .opencode/command/speckit.review.md                |    2 +-
 .opencode/command/speckit.sanitize.md              |    2 +-
 .opencode/command/speckit.seal.md                  |    2 +-
 .opencode/command/speckit.session.md               |    2 +-
 .opencode/command/speckit.skills.md                |    2 +-
 .opencode/command/speckit.status.md                |    2 +-
 .opencode/command/speckit.tasks.md                 |    2 +-
 .opencode/command/speckit.team.md                  |    2 +-
 .opencode/command/speckit.todo.md                  |    2 +-
 .opencode/command/speckit.tools.md                 |    2 +-
 .qoder/commands/speckit.analyze.md                 |    2 +-
 .qoder/commands/speckit.anchor.md                  |    2 +-
 .qoder/commands/speckit.checklist.md               |    4 +-
 .qoder/commands/speckit.clarify.md                 |    2 +-
 .qoder/commands/speckit.derive.md                  |    2 +-
 .qoder/commands/speckit.docs.md                    |    2 +-
 .qoder/commands/speckit.feedback.md                |    2 +-
 .qoder/commands/speckit.goal.md                    |    2 +-
 .qoder/commands/speckit.history.md                 |    2 +-
 .qoder/commands/speckit.implement.md               |    2 +-
 .qoder/commands/speckit.improve.md                 |    2 +-
 .qoder/commands/speckit.instructions.md            |    2 +-
 .qoder/commands/speckit.interview.md               |    2 +-
 .qoder/commands/speckit.measure.md                 |    2 +-
 .qoder/commands/speckit.plan.md                    |    2 +-
 .qoder/commands/speckit.requirements.md            |    2 +-
 .qoder/commands/speckit.research.md                |    2 +-
 .qoder/commands/speckit.review.md                  |    2 +-
 .qoder/commands/speckit.sanitize.md                |    2 +-
 .qoder/commands/speckit.seal.md                    |    2 +-
 .qoder/commands/speckit.session.md                 |    2 +-
 .qoder/commands/speckit.skills.md                  |    2 +-
 .qoder/commands/speckit.status.md                  |    2 +-
 .qoder/commands/speckit.tasks.md                   |    2 +-
 .qoder/commands/speckit.team.md                    |    2 +-
 .qoder/commands/speckit.todo.md                    |    2 +-
 .qoder/commands/speckit.tools.md                   |    2 +-
 .../records/20261216T114210300203Z-46ac7adc.json   |    1 +
 .../records/20261216T115523808172Z-328ac231.json   |    1 +
 .specify/features.md                               |    4 +-
 .../features/127-deterministic-checklist-gate.md   |    8 +-
 .../feedback/20261216T114210Z-speckit-implement.md |   21 +
 .../feedback/20261216T115523Z-speckit-review.md    |   21 +
 ...a-127-deterministic-checklist-gate-implement.md |   24 +
 ...127a-127-deterministic-checklist-gate-review.md |   40 +
 .specify/scripts/python/run-determination.py       |    1 +
 .specify/scripts/python/validate-checklist.py      | 1351 ++++
 ...ion-speckit-implement-r20261216t075306z-127a.md |  202 +
 ...nation-speckit-review-r20261216t075306z-127a.md |  210 +
 .../shared/guidelines/checklist-methodology.md     |   60 +-
 .specify/skills/coaching-skills/SKILL.md           |    2 +-
 .specify/skills/create-docs/SKILL.md               |    2 +-
 .specify/skills/create-pages/SKILL.md              |    2 +-
 .specify/skills/create-skills/SKILL.md             |    2 +-
 .specify/skills/database-utils/SKILL.md            |    2 +-
 .specify/skills/document-utils/SKILL.md            |    2 +-
 .specify/skills/draw-diagram/SKILL.md              |    2 +-
 .specify/skills/git-utils/SKILL.md                 |    2 +-
 .specify/skills/humanize-conclusion/SKILL.md       |    2 +-
 .specify/skills/improve-docs/SKILL.md              |    2 +-
 .specify/skills/improve-skills/SKILL.md            |    2 +-
 .../skills/internal/analyze-artifacts/SKILL.md     |    2 +-
 .specify/skills/internal/archive-session/SKILL.md  |    2 +-
 .specify/skills/internal/clarify-artifact/SKILL.md |    2 +-
 .specify/skills/internal/code-review/SKILL.md      |    2 +-
 .specify/skills/internal/collect-evidence/SKILL.md |    2 +-
 .specify/skills/internal/create-agent/SKILL.md     |    2 +-
 .specify/skills/internal/create-checklist/SKILL.md |   34 +-
 .specify/skills/internal/create-plan/SKILL.md      |    2 +-
 .../skills/internal/create-requirements/SKILL.md   |    2 +-
 .specify/skills/internal/create-tasks/SKILL.md     |    2 +-
 .specify/skills/internal/create-team/SKILL.md      |    2 +-
 .specify/skills/internal/create-tools/SKILL.md     |    2 +-
 .specify/skills/internal/debt-audit/SKILL.md       |    2 +-
 .specify/skills/internal/decide-batch/SKILL.md     |    2 +-
 .../skills/internal/derive-architecture/SKILL.md   |    2 +-
 .../skills/internal/implement-feature/SKILL.md     |    2 +-
 .specify/skills/internal/improve-agent/SKILL.md    |    2 +-
 .specify/skills/internal/improve-team/SKILL.md     |    2 +-
 .specify/skills/internal/improve-tools/SKILL.md    |    2 +-
 .specify/skills/internal/manage-agents/SKILL.md    |    2 +-
 .../skills/internal/manage-constitution/SKILL.md   |    2 +-
 .specify/skills/internal/manage-features/SKILL.md  |    2 +-
 .specify/skills/internal/manage-feedback/SKILL.md  |    2 +-
 .specify/skills/internal/manage-goal/SKILL.md      |    2 +-
 .specify/skills/internal/manage-history/SKILL.md   |    2 +-
 .../skills/internal/manage-instructions/SKILL.md   |    2 +-
 .specify/skills/internal/manage-todo/SKILL.md      |    2 +-
 .specify/skills/internal/memory-recall/SKILL.md    |    2 +-
 .specify/skills/internal/memory-record/SKILL.md    |    2 +-
 .specify/skills/internal/research-feature/SKILL.md |    2 +-
 .../internal/review-feature-quality/SKILL.md       |    2 +-
 .../skills/internal/review-sdd-process/SKILL.md    |    2 +-
 .specify/skills/internal/run-agent/SKILL.md        |    2 +-
 .specify/skills/internal/run-interview/SKILL.md    |    2 +-
 .specify/skills/internal/run-skills/SKILL.md       |    2 +-
 .specify/skills/internal/run-team/SKILL.md         |    2 +-
 .../skills/internal/sanitize-materials/SKILL.md    |    7 +-
 .specify/skills/internal/seal-artifact/SKILL.md    |    2 +-
 .specify/skills/internal/self-improvement/SKILL.md |    2 +-
 .specify/skills/internal/study-kb/SKILL.md         |    2 +-
 .../skills/internal/summarize-project/SKILL.md     |    2 +-
 .specify/skills/internal/view-team/SKILL.md        |    2 +-
 .specify/skills/merge-skills/SKILL.md              |    2 +-
 .specify/skills/sdd-house-keeping/SKILL.md         |    2 +-
 .specify/skills/sdd-loop-driver/SKILL.md           |    2 +-
 .../sdd-loop-driver/references/stage-prompts.md    |    1 +
 .specify/skills/sdd-project-setup/SKILL.md         |    2 +-
 .specify/skills/ssh-utils/SKILL.md                 |    2 +-
 .specify/skills/study-code/SKILL.md                |    2 +-
 .specify/skills/study-online/SKILL.md              |    2 +-
 .../baseline-failed.txt                            |  285 +
 .../checkpoints/07-implement.md                    |   55 +
 .../code-review.md                                 | 1286 ++++
 .../coverage-baseline.txt                          |    2 +-
 .../specs/127-deterministic-checklist-gate/plan.md |   10 +-
 .../127-deterministic-checklist-gate/review.md     |  367 +
 .../127-deterministic-checklist-gate/tasks.md      |  114 +-
 .../test-evidence/boundary-record.txt              |   44 +
 .../test-evidence/closure-verdict-rerun.json       |   38 +
 .../test-evidence/closure-verdict.json             |   38 +
 .../test-evidence/compiled-fanout.txt              |   60 +
 .../test-evidence/coverage-accounting.txt          |   31 +
 .../test-evidence/engine-mirror-sync.txt           |   33 +
 .../test-evidence/implement.jsonl                  |    6 +
 .../test-evidence/init-distribution.txt            |   40 +
 .../test-evidence/mirror-parity.txt                |   70 +
 .../test-evidence/out-of-scope-preservation.txt    |   43 +
 .../test-evidence/pre-change-measurements.md       |  133 +
 .../test-evidence/quickstart-run.md                |  294 +
 .../test-evidence/red-first-2026-12-16.txt         | 3027 ++++++++
 .../test-evidence/red-first-evidence.md            |   73 +
 .../test-evidence/review-arc.json                  |   38 +
 .../test-evidence/review-arc.stderr.txt            |    0
 .../review-code-review-skip-selectors.txt          |   78 +
 .../test-evidence/review-code-review-steps.txt     |   90 +
 .../test-evidence/review-gates.txt                 |  143 +
 .../test-evidence/review-new-failures.txt          |    9 +
 .../test-evidence/review-repair-r1-gates.txt       |  887 +++
 .../test-evidence/review-repair-r1-guard-run.txt   |  323 +
 .../test-evidence/review-repair-r1.md              |   60 +
 .../test-evidence/review-selection.txt             |  240 +
 .../test-evidence/review-smoke-2026-12-16.txt      |   35 +
 .../test-evidence/review-targeted-failed-names.txt |  176 +
 .../test-evidence/review-targeted-run.txt          | 7825 ++++++++++++++++++++
 .../test-evidence/review.jsonl                     |    1 +
 .../test-evidence/scope-closure.txt                |  530 ++
 .../test-evidence/smoke-2026-12-16.txt             |   37 +
 .../test-evidence/stage-evidence-index.md          |   46 +
 .../test-evidence/template-reader-check.txt        |   75 +
 .../test-evidence/test-budget-audit-implement.txt  |    5 +
 .../test-evidence/u4-guard-run.txt                 |  116 +
 .../test-evidence/u4-implement-readings.txt        |   25 +
 .../test-evidence/u4-rerun.json                    |   38 +
 .../test-evidence/us2-guard-run.txt                |   27 +
 .../test-evidence/us3-guard-run.txt                |   26 +
 .../test-evidence/us3-lint-interface.txt           |   20 +
 .../test-evidence/us4-guard-run.txt                |   20 +
 .../test-evidence/us5-guard-run.txt                |   22 +
 .../test-evidence/us6-guard-run.txt                |   52 +
 .../test-evidence/us7-new-guards.txt               |   40 +
 .../test-evidence/us7-related-suite.txt            |  246 +
 .../test-evidence/us7-repin.txt                    |  231 +
 .../test-evidence/verbatim-check-tasks.txt         |   31 +
 .../test-evidence/workspace-implement.json         |  297 +
 .../verification.md                                |  189 +
 .specify/templates/checklist-template.md           |    2 +
 docs/reference/commands/migrate.md                 |    2 +-
 scripts/python/run-determination.py                |    1 +
 scripts/python/validate-checklist.py               | 1351 ++++
 shared/guidelines/checklist-methodology.md         |   60 +-
 skills/external/coaching-skills/SKILL.md           |    2 +-
 skills/external/create-docs/SKILL.md               |    2 +-
 skills/external/create-pages/SKILL.md              |    2 +-
 skills/external/create-skills/SKILL.md             |    2 +-
 skills/external/database-utils/SKILL.md            |    2 +-
 skills/external/document-utils/SKILL.md            |    2 +-
 skills/external/draw-diagram/SKILL.md              |    2 +-
 skills/external/git-utils/SKILL.md                 |    2 +-
 skills/external/humanize-conclusion/SKILL.md       |    2 +-
 skills/external/improve-docs/SKILL.md              |    2 +-
 skills/external/improve-skills/SKILL.md            |    2 +-
 skills/external/merge-skills/SKILL.md              |    2 +-
 skills/external/sdd-house-keeping/SKILL.md         |    2 +-
 skills/external/sdd-loop-driver/SKILL.md           |    2 +-
 .../sdd-loop-driver/references/stage-prompts.md    |    1 +
 skills/external/sdd-project-setup/SKILL.md         |    2 +-
 skills/external/ssh-utils/SKILL.md                 |    2 +-
 skills/external/study-code/SKILL.md                |    2 +-
 skills/external/study-online/SKILL.md              |    2 +-
 skills/internal/analyze-artifacts/SKILL.md         |    2 +-
 skills/internal/archive-session/SKILL.md           |    2 +-
 skills/internal/clarify-artifact/SKILL.md          |    2 +-
 skills/internal/code-review/SKILL.md               |    2 +-
 skills/internal/collect-evidence/SKILL.md          |    2 +-
 skills/internal/create-agent/SKILL.md              |    2 +-
 skills/internal/create-checklist/SKILL.md          |   34 +-
 skills/internal/create-plan/SKILL.md               |    2 +-
 skills/internal/create-requirements/SKILL.md       |    2 +-
 skills/internal/create-tasks/SKILL.md              |    2 +-
 skills/internal/create-team/SKILL.md               |    2 +-
 skills/internal/create-tools/SKILL.md              |    2 +-
 skills/internal/debt-audit/SKILL.md                |    2 +-
 skills/internal/decide-batch/SKILL.md              |    2 +-
 skills/internal/derive-architecture/SKILL.md       |    2 +-
 skills/internal/implement-feature/SKILL.md         |    2 +-
 skills/internal/improve-agent/SKILL.md             |    2 +-
 skills/internal/improve-team/SKILL.md              |    2 +-
 skills/internal/improve-tools/SKILL.md             |    2 +-
 skills/internal/manage-agents/SKILL.md             |    2 +-
 skills/internal/manage-constitution/SKILL.md       |    2 +-
 skills/internal/manage-features/SKILL.md           |    2 +-
 skills/internal/manage-feedback/SKILL.md           |    2 +-
 skills/internal/manage-goal/SKILL.md               |    2 +-
 skills/internal/manage-history/SKILL.md            |    2 +-
 skills/internal/manage-instructions/SKILL.md       |    2 +-
 skills/internal/manage-todo/SKILL.md               |    2 +-
 skills/internal/memory-recall/SKILL.md             |    2 +-
 skills/internal/memory-record/SKILL.md             |    2 +-
 skills/internal/research-feature/SKILL.md          |    2 +-
 skills/internal/review-feature-quality/SKILL.md    |    2 +-
 skills/internal/review-sdd-process/SKILL.md        |    2 +-
 skills/internal/run-agent/SKILL.md                 |    2 +-
 skills/internal/run-interview/SKILL.md             |    2 +-
 skills/internal/run-skills/SKILL.md                |    2 +-
 skills/internal/run-team/SKILL.md                  |    2 +-
 skills/internal/sanitize-materials/SKILL.md        |    7 +-
 skills/internal/seal-artifact/SKILL.md             |    2 +-
 skills/internal/self-improvement/SKILL.md          |    2 +-
 skills/internal/study-kb/SKILL.md                  |    2 +-
 skills/internal/summarize-project/SKILL.md         |    2 +-
 skills/internal/view-team/SKILL.md                 |    2 +-
 src/specify_cli/__init__.py                        |   10 +-
 templates/checklist-template.md                    |    2 +
 templates/commands/analyze.md                      |    2 +-
 templates/commands/anchor.md                       |    2 +-
 templates/commands/checklist.md                    |    4 +-
 templates/commands/clarify.md                      |    2 +-
 templates/commands/derive.md                       |    2 +-
 templates/commands/docs.md                         |    2 +-
 templates/commands/feedback.md                     |    2 +-
 templates/commands/goal.md                         |    2 +-
 templates/commands/history.md                      |    2 +-
 templates/commands/implement.md                    |    2 +-
 templates/commands/improve.md                      |    2 +-
 templates/commands/instructions.md                 |    2 +-
 templates/commands/interview.md                    |    2 +-
 templates/commands/measure.md                      |    2 +-
 templates/commands/plan.md                         |    2 +-
 templates/commands/requirements.md                 |    2 +-
 templates/commands/research.md                     |    2 +-
 templates/commands/review.md                       |    2 +-
 templates/commands/sanitize.md                     |    2 +-
 templates/commands/seal.md                         |    2 +-
 templates/commands/session.md                      |    2 +-
 templates/commands/skills.md                       |    2 +-
 templates/commands/status.md                       |    2 +-
 templates/commands/tasks.md                        |    2 +-
 templates/commands/team.md                         |    2 +-
 templates/commands/todo.md                         |    2 +-
 templates/commands/tools.md                        |    2 +-
 tests/contract/test_checklist_gate.py              |  504 ++
 tests/contract/test_checklist_validator.py         |  616 ++
 tests/contract/test_compile_propagation_order.py   |   40 +
 tests/contract/test_docs_step_injection.py         |    3 +-
 tests/contract/test_expression_compatibility.py    |   20 +-
 .../contract/test_feedback_step_reference_form.py  |    3 +-
 tests/contract/test_review_p1_recheck_waiver.py    |   23 +
 tests/contract/test_stage_class_wiring.py          |   28 +-
 .../test_store_layout_migration_us1_us2.py         |    3 +
 .../test_store_layout_migration_us3_us6.py         |    6 +
 tests/unit/test_validate_checklist.py              | 1042 +++
 343 files changed, 23922 insertions(+), 361 deletions(-)
```

---

## Review 意见


### 👍 [PRAISE] tests/contract/test_stage_class_wiring.py (Line 183)

> Round-2 closure of the round-1 blocking: all 7 BASELINE_SHA256 stage rows and the docs UNCHANGED_SHA256 row re-measured via the module's own strip_wiring + _sha256_text (independent recompute: 7/7 stage pins + docs + humanize match live templates); assertion bodies byte-identical before/after so strip/sha strength is unchanged; humanize.md is byte-identical across the interval and its pin holds; the 2026-12-16 / Feature 127 re-measure rationale is recorded in the comment. Focused guard run: 169 passed / 3 failed (all 3 in frozen baseline), the 9 round-1 red names all PASSED, comm -13 = 0; wider related suite (12 modules) 584 passed / 10 failed, comm -13 = 0.

<sub>20:06:57</sub>


### 🟢 [SUGGESTION] tests/contract/test_checklist_gate.py (Line 445)

> Carried from round 1 (non-blocking, unchanged in the repair): test_fresh_init_distribution_receives_updated_assets only asserts the distributed validate-checklist.py is non-empty (st_size > 0). T039 evidence measured sha_distributed == sha_validator_source (byte_identical True); asserting byte-equality with scripts/python/validate-checklist.py would make a stale distributed copy fail the guard instead of passing on non-zero size.

<sub>20:06:57</sub>


> **未提交范围（未评审）**: 16 个未提交路径未计入本次评审对象（.specify/specs/127-deterministic-checklist-gate/test-evidence/review2-arc.json, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-arc.stderr.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-clause-coverage.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-code-review-skip-selectors.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-code-review-steps.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-f1-f3-check.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-f4-guard-run.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-f4-new-failures.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-gates.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-pin-remeasure.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-selection.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-smoke-2026-12-16.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-targeted-run.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-wider-failed-names.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-wider-new-failures.txt, .specify/specs/127-deterministic-checklist-gate/test-evidence/review2-wider-related-suite.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=a5627d6b7ee6c1f78ea5fbf1c14e0468f3825ffe
head=6871f2aeea406f5247db42e9b2b478aadbdefb95
base_source=explicit
renderer=text
changed_files=343
judged_files=26
skipped_files=317
gap_files=0
lines_added=3991
lines_deleted=94
file.001.path=.claude/commands/speckit.analyze.md
file.001.verdict=skipped
file.001.reason=generated
file.002.path=.claude/commands/speckit.anchor.md
file.002.verdict=skipped
file.002.reason=generated
file.003.path=.claude/commands/speckit.checklist.md
file.003.verdict=skipped
file.003.reason=generated
file.004.path=.claude/commands/speckit.clarify.md
file.004.verdict=skipped
file.004.reason=generated
file.005.path=.claude/commands/speckit.derive.md
file.005.verdict=skipped
file.005.reason=generated
file.006.path=.claude/commands/speckit.docs.md
file.006.verdict=skipped
file.006.reason=generated
file.007.path=.claude/commands/speckit.feedback.md
file.007.verdict=skipped
file.007.reason=generated
file.008.path=.claude/commands/speckit.goal.md
file.008.verdict=skipped
file.008.reason=generated
file.009.path=.claude/commands/speckit.history.md
file.009.verdict=skipped
file.009.reason=generated
file.010.path=.claude/commands/speckit.implement.md
file.010.verdict=skipped
file.010.reason=generated
file.011.path=.claude/commands/speckit.improve.md
file.011.verdict=skipped
file.011.reason=generated
file.012.path=.claude/commands/speckit.instructions.md
file.012.verdict=skipped
file.012.reason=generated
file.013.path=.claude/commands/speckit.interview.md
file.013.verdict=skipped
file.013.reason=generated
file.014.path=.claude/commands/speckit.measure.md
file.014.verdict=skipped
file.014.reason=generated
file.015.path=.claude/commands/speckit.plan.md
file.015.verdict=skipped
file.015.reason=generated
file.016.path=.claude/commands/speckit.requirements.md
file.016.verdict=skipped
file.016.reason=generated
file.017.path=.claude/commands/speckit.research.md
file.017.verdict=skipped
file.017.reason=generated
file.018.path=.claude/commands/speckit.review.md
file.018.verdict=skipped
file.018.reason=generated
file.019.path=.claude/commands/speckit.sanitize.md
file.019.verdict=skipped
file.019.reason=generated
file.020.path=.claude/commands/speckit.seal.md
file.020.verdict=skipped
file.020.reason=generated
file.021.path=.claude/commands/speckit.session.md
file.021.verdict=skipped
file.021.reason=generated
file.022.path=.claude/commands/speckit.skills.md
file.022.verdict=skipped
file.022.reason=generated
file.023.path=.claude/commands/speckit.status.md
file.023.verdict=skipped
file.023.reason=generated
file.024.path=.claude/commands/speckit.tasks.md
file.024.verdict=skipped
file.024.reason=generated
file.025.path=.claude/commands/speckit.team.md
file.025.verdict=skipped
file.025.reason=generated
file.026.path=.claude/commands/speckit.todo.md
file.026.verdict=skipped
file.026.reason=generated
file.027.path=.claude/commands/speckit.tools.md
file.027.verdict=skipped
file.027.reason=generated
file.028.path=.github/prompts/speckit.analyze.prompt.md
file.028.verdict=skipped
file.028.reason=generated
file.029.path=.github/prompts/speckit.anchor.prompt.md
file.029.verdict=skipped
file.029.reason=generated
file.030.path=.github/prompts/speckit.checklist.prompt.md
file.030.verdict=skipped
file.030.reason=generated
file.031.path=.github/prompts/speckit.clarify.prompt.md
file.031.verdict=skipped
file.031.reason=generated
file.032.path=.github/prompts/speckit.derive.prompt.md
file.032.verdict=skipped
file.032.reason=generated
file.033.path=.github/prompts/speckit.docs.prompt.md
file.033.verdict=skipped
file.033.reason=generated
file.034.path=.github/prompts/speckit.feedback.prompt.md
file.034.verdict=skipped
file.034.reason=generated
file.035.path=.github/prompts/speckit.goal.prompt.md
file.035.verdict=skipped
file.035.reason=generated
file.036.path=.github/prompts/speckit.history.prompt.md
file.036.verdict=skipped
file.036.reason=generated
file.037.path=.github/prompts/speckit.implement.prompt.md
file.037.verdict=skipped
file.037.reason=generated
file.038.path=.github/prompts/speckit.improve.prompt.md
file.038.verdict=skipped
file.038.reason=generated
file.039.path=.github/prompts/speckit.instructions.prompt.md
file.039.verdict=skipped
file.039.reason=generated
file.040.path=.github/prompts/speckit.interview.prompt.md
file.040.verdict=skipped
file.040.reason=generated
file.041.path=.github/prompts/speckit.measure.prompt.md
file.041.verdict=skipped
file.041.reason=generated
file.042.path=.github/prompts/speckit.plan.prompt.md
file.042.verdict=skipped
file.042.reason=generated
file.043.path=.github/prompts/speckit.requirements.prompt.md
file.043.verdict=skipped
file.043.reason=generated
file.044.path=.github/prompts/speckit.research.prompt.md
file.044.verdict=skipped
file.044.reason=generated
file.045.path=.github/prompts/speckit.review.prompt.md
file.045.verdict=skipped
file.045.reason=generated
file.046.path=.github/prompts/speckit.sanitize.prompt.md
file.046.verdict=skipped
file.046.reason=generated
file.047.path=.github/prompts/speckit.seal.prompt.md
file.047.verdict=skipped
file.047.reason=generated
file.048.path=.github/prompts/speckit.session.prompt.md
file.048.verdict=skipped
file.048.reason=generated
file.049.path=.github/prompts/speckit.skills.prompt.md
file.049.verdict=skipped
file.049.reason=generated
file.050.path=.github/prompts/speckit.status.prompt.md
file.050.verdict=skipped
file.050.reason=generated
file.051.path=.github/prompts/speckit.tasks.prompt.md
file.051.verdict=skipped
file.051.reason=generated
file.052.path=.github/prompts/speckit.team.prompt.md
file.052.verdict=skipped
file.052.reason=generated
file.053.path=.github/prompts/speckit.todo.prompt.md
file.053.verdict=skipped
file.053.reason=generated
file.054.path=.github/prompts/speckit.tools.prompt.md
file.054.verdict=skipped
file.054.reason=generated
file.055.path=.opencode/command/speckit.analyze.md
file.055.verdict=skipped
file.055.reason=generated
file.056.path=.opencode/command/speckit.anchor.md
file.056.verdict=skipped
file.056.reason=generated
file.057.path=.opencode/command/speckit.checklist.md
file.057.verdict=skipped
file.057.reason=generated
file.058.path=.opencode/command/speckit.clarify.md
file.058.verdict=skipped
file.058.reason=generated
file.059.path=.opencode/command/speckit.derive.md
file.059.verdict=skipped
file.059.reason=generated
file.060.path=.opencode/command/speckit.docs.md
file.060.verdict=skipped
file.060.reason=generated
file.061.path=.opencode/command/speckit.feedback.md
file.061.verdict=skipped
file.061.reason=generated
file.062.path=.opencode/command/speckit.goal.md
file.062.verdict=skipped
file.062.reason=generated
file.063.path=.opencode/command/speckit.history.md
file.063.verdict=skipped
file.063.reason=generated
file.064.path=.opencode/command/speckit.implement.md
file.064.verdict=skipped
file.064.reason=generated
file.065.path=.opencode/command/speckit.improve.md
file.065.verdict=skipped
file.065.reason=generated
file.066.path=.opencode/command/speckit.instructions.md
file.066.verdict=skipped
file.066.reason=generated
file.067.path=.opencode/command/speckit.interview.md
file.067.verdict=skipped
file.067.reason=generated
file.068.path=.opencode/command/speckit.measure.md
file.068.verdict=skipped
file.068.reason=generated
file.069.path=.opencode/command/speckit.plan.md
file.069.verdict=skipped
file.069.reason=generated
file.070.path=.opencode/command/speckit.requirements.md
file.070.verdict=skipped
file.070.reason=generated
file.071.path=.opencode/command/speckit.research.md
file.071.verdict=skipped
file.071.reason=generated
file.072.path=.opencode/command/speckit.review.md
file.072.verdict=skipped
file.072.reason=generated
file.073.path=.opencode/command/speckit.sanitize.md
file.073.verdict=skipped
file.073.reason=generated
file.074.path=.opencode/command/speckit.seal.md
file.074.verdict=skipped
file.074.reason=generated
file.075.path=.opencode/command/speckit.session.md
file.075.verdict=skipped
file.075.reason=generated
file.076.path=.opencode/command/speckit.skills.md
file.076.verdict=skipped
file.076.reason=generated
file.077.path=.opencode/command/speckit.status.md
file.077.verdict=skipped
file.077.reason=generated
file.078.path=.opencode/command/speckit.tasks.md
file.078.verdict=skipped
file.078.reason=generated
file.079.path=.opencode/command/speckit.team.md
file.079.verdict=skipped
file.079.reason=generated
file.080.path=.opencode/command/speckit.todo.md
file.080.verdict=skipped
file.080.reason=generated
file.081.path=.opencode/command/speckit.tools.md
file.081.verdict=skipped
file.081.reason=generated
file.082.path=.qoder/commands/speckit.analyze.md
file.082.verdict=skipped
file.082.reason=generated
file.083.path=.qoder/commands/speckit.anchor.md
file.083.verdict=skipped
file.083.reason=generated
file.084.path=.qoder/commands/speckit.checklist.md
file.084.verdict=skipped
file.084.reason=generated
file.085.path=.qoder/commands/speckit.clarify.md
file.085.verdict=skipped
file.085.reason=generated
file.086.path=.qoder/commands/speckit.derive.md
file.086.verdict=skipped
file.086.reason=generated
file.087.path=.qoder/commands/speckit.docs.md
file.087.verdict=skipped
file.087.reason=generated
file.088.path=.qoder/commands/speckit.feedback.md
file.088.verdict=skipped
file.088.reason=generated
file.089.path=.qoder/commands/speckit.goal.md
file.089.verdict=skipped
file.089.reason=generated
file.090.path=.qoder/commands/speckit.history.md
file.090.verdict=skipped
file.090.reason=generated
file.091.path=.qoder/commands/speckit.implement.md
file.091.verdict=skipped
file.091.reason=generated
file.092.path=.qoder/commands/speckit.improve.md
file.092.verdict=skipped
file.092.reason=generated
file.093.path=.qoder/commands/speckit.instructions.md
file.093.verdict=skipped
file.093.reason=generated
file.094.path=.qoder/commands/speckit.interview.md
file.094.verdict=skipped
file.094.reason=generated
file.095.path=.qoder/commands/speckit.measure.md
file.095.verdict=skipped
file.095.reason=generated
file.096.path=.qoder/commands/speckit.plan.md
file.096.verdict=skipped
file.096.reason=generated
file.097.path=.qoder/commands/speckit.requirements.md
file.097.verdict=skipped
file.097.reason=generated
file.098.path=.qoder/commands/speckit.research.md
file.098.verdict=skipped
file.098.reason=generated
file.099.path=.qoder/commands/speckit.review.md
file.099.verdict=skipped
file.099.reason=generated
file.100.path=.qoder/commands/speckit.sanitize.md
file.100.verdict=skipped
file.100.reason=generated
file.101.path=.qoder/commands/speckit.seal.md
file.101.verdict=skipped
file.101.reason=generated
file.102.path=.qoder/commands/speckit.session.md
file.102.verdict=skipped
file.102.reason=generated
file.103.path=.qoder/commands/speckit.skills.md
file.103.verdict=skipped
file.103.reason=generated
file.104.path=.qoder/commands/speckit.status.md
file.104.verdict=skipped
file.104.reason=generated
file.105.path=.qoder/commands/speckit.tasks.md
file.105.verdict=skipped
file.105.reason=generated
file.106.path=.qoder/commands/speckit.team.md
file.106.verdict=skipped
file.106.reason=generated
file.107.path=.qoder/commands/speckit.todo.md
file.107.verdict=skipped
file.107.reason=generated
file.108.path=.qoder/commands/speckit.tools.md
file.108.verdict=skipped
file.108.reason=generated
file.109.path=.specify/exec-quant/records/20261216T114210300203Z-46ac7adc.json
file.109.verdict=skipped
file.109.reason=generated
file.110.path=.specify/exec-quant/records/20261216T115523808172Z-328ac231.json
file.110.verdict=skipped
file.110.reason=generated
file.111.path=.specify/features.md
file.111.verdict=reviewed
file.112.path=.specify/features/127-deterministic-checklist-gate.md
file.112.verdict=reviewed
file.113.path=.specify/feedback/20261216T114210Z-speckit-implement.md
file.113.verdict=skipped
file.113.reason=generated
file.114.path=.specify/feedback/20261216T115523Z-speckit-review.md
file.114.verdict=skipped
file.114.reason=generated
file.115.path=.specify/retention/closeout/20261216T114500Z-r20261216T075306Z-127a-127-deterministic-checklist-gate-implement.md
file.115.verdict=skipped
file.115.reason=generated
file.116.path=.specify/retention/closeout/20261216T115526Z-r20261216T075306Z-127a-127-deterministic-checklist-gate-review.md
file.116.verdict=skipped
file.116.reason=generated
file.117.path=.specify/scripts/python/run-determination.py
file.117.verdict=skipped
file.117.reason=generated
file.118.path=.specify/scripts/python/validate-checklist.py
file.118.verdict=skipped
file.118.reason=generated
file.119.path=.specify/session/20261216T114209Z-run-determination-speckit-implement-r20261216t075306z-127a.md
file.119.verdict=skipped
file.119.reason=generated
file.120.path=.specify/session/20261216T115517Z-run-determination-speckit-review-r20261216t075306z-127a.md
file.120.verdict=skipped
file.120.reason=generated
file.121.path=.specify/shared/guidelines/checklist-methodology.md
file.121.verdict=skipped
file.121.reason=generated
file.122.path=.specify/skills/coaching-skills/SKILL.md
file.122.verdict=skipped
file.122.reason=generated
file.123.path=.specify/skills/create-docs/SKILL.md
file.123.verdict=skipped
file.123.reason=generated
file.124.path=.specify/skills/create-pages/SKILL.md
file.124.verdict=skipped
file.124.reason=generated
file.125.path=.specify/skills/create-skills/SKILL.md
file.125.verdict=skipped
file.125.reason=generated
file.126.path=.specify/skills/database-utils/SKILL.md
file.126.verdict=skipped
file.126.reason=generated
file.127.path=.specify/skills/document-utils/SKILL.md
file.127.verdict=skipped
file.127.reason=generated
file.128.path=.specify/skills/draw-diagram/SKILL.md
file.128.verdict=skipped
file.128.reason=generated
file.129.path=.specify/skills/git-utils/SKILL.md
file.129.verdict=skipped
file.129.reason=generated
file.130.path=.specify/skills/humanize-conclusion/SKILL.md
file.130.verdict=skipped
file.130.reason=generated
file.131.path=.specify/skills/improve-docs/SKILL.md
file.131.verdict=skipped
file.131.reason=generated
file.132.path=.specify/skills/improve-skills/SKILL.md
file.132.verdict=skipped
file.132.reason=generated
file.133.path=.specify/skills/internal/analyze-artifacts/SKILL.md
file.133.verdict=skipped
file.133.reason=generated
file.134.path=.specify/skills/internal/archive-session/SKILL.md
file.134.verdict=skipped
file.134.reason=generated
file.135.path=.specify/skills/internal/clarify-artifact/SKILL.md
file.135.verdict=skipped
file.135.reason=generated
file.136.path=.specify/skills/internal/code-review/SKILL.md
file.136.verdict=skipped
file.136.reason=generated
file.137.path=.specify/skills/internal/collect-evidence/SKILL.md
file.137.verdict=skipped
file.137.reason=generated
file.138.path=.specify/skills/internal/create-agent/SKILL.md
file.138.verdict=skipped
file.138.reason=generated
file.139.path=.specify/skills/internal/create-checklist/SKILL.md
file.139.verdict=skipped
file.139.reason=generated
file.140.path=.specify/skills/internal/create-plan/SKILL.md
file.140.verdict=skipped
file.140.reason=generated
file.141.path=.specify/skills/internal/create-requirements/SKILL.md
file.141.verdict=skipped
file.141.reason=generated
file.142.path=.specify/skills/internal/create-tasks/SKILL.md
file.142.verdict=skipped
file.142.reason=generated
file.143.path=.specify/skills/internal/create-team/SKILL.md
file.143.verdict=skipped
file.143.reason=generated
file.144.path=.specify/skills/internal/create-tools/SKILL.md
file.144.verdict=skipped
file.144.reason=generated
file.145.path=.specify/skills/internal/debt-audit/SKILL.md
file.145.verdict=skipped
file.145.reason=generated
file.146.path=.specify/skills/internal/decide-batch/SKILL.md
file.146.verdict=skipped
file.146.reason=generated
file.147.path=.specify/skills/internal/derive-architecture/SKILL.md
file.147.verdict=skipped
file.147.reason=generated
file.148.path=.specify/skills/internal/implement-feature/SKILL.md
file.148.verdict=skipped
file.148.reason=generated
file.149.path=.specify/skills/internal/improve-agent/SKILL.md
file.149.verdict=skipped
file.149.reason=generated
file.150.path=.specify/skills/internal/improve-team/SKILL.md
file.150.verdict=skipped
file.150.reason=generated
file.151.path=.specify/skills/internal/improve-tools/SKILL.md
file.151.verdict=skipped
file.151.reason=generated
file.152.path=.specify/skills/internal/manage-agents/SKILL.md
file.152.verdict=skipped
file.152.reason=generated
file.153.path=.specify/skills/internal/manage-constitution/SKILL.md
file.153.verdict=skipped
file.153.reason=generated
file.154.path=.specify/skills/internal/manage-features/SKILL.md
file.154.verdict=skipped
file.154.reason=generated
file.155.path=.specify/skills/internal/manage-feedback/SKILL.md
file.155.verdict=skipped
file.155.reason=generated
file.156.path=.specify/skills/internal/manage-goal/SKILL.md
file.156.verdict=skipped
file.156.reason=generated
file.157.path=.specify/skills/internal/manage-history/SKILL.md
file.157.verdict=skipped
file.157.reason=generated
file.158.path=.specify/skills/internal/manage-instructions/SKILL.md
file.158.verdict=skipped
file.158.reason=generated
file.159.path=.specify/skills/internal/manage-todo/SKILL.md
file.159.verdict=skipped
file.159.reason=generated
file.160.path=.specify/skills/internal/memory-recall/SKILL.md
file.160.verdict=skipped
file.160.reason=generated
file.161.path=.specify/skills/internal/memory-record/SKILL.md
file.161.verdict=skipped
file.161.reason=generated
file.162.path=.specify/skills/internal/research-feature/SKILL.md
file.162.verdict=skipped
file.162.reason=generated
file.163.path=.specify/skills/internal/review-feature-quality/SKILL.md
file.163.verdict=skipped
file.163.reason=generated
file.164.path=.specify/skills/internal/review-sdd-process/SKILL.md
file.164.verdict=skipped
file.164.reason=generated
file.165.path=.specify/skills/internal/run-agent/SKILL.md
file.165.verdict=skipped
file.165.reason=generated
file.166.path=.specify/skills/internal/run-interview/SKILL.md
file.166.verdict=skipped
file.166.reason=generated
file.167.path=.specify/skills/internal/run-skills/SKILL.md
file.167.verdict=skipped
file.167.reason=generated
file.168.path=.specify/skills/internal/run-team/SKILL.md
file.168.verdict=skipped
file.168.reason=generated
file.169.path=.specify/skills/internal/sanitize-materials/SKILL.md
file.169.verdict=skipped
file.169.reason=generated
file.170.path=.specify/skills/internal/seal-artifact/SKILL.md
file.170.verdict=skipped
file.170.reason=generated
file.171.path=.specify/skills/internal/self-improvement/SKILL.md
file.171.verdict=skipped
file.171.reason=generated
file.172.path=.specify/skills/internal/study-kb/SKILL.md
file.172.verdict=skipped
file.172.reason=generated
file.173.path=.specify/skills/internal/summarize-project/SKILL.md
file.173.verdict=skipped
file.173.reason=generated
file.174.path=.specify/skills/internal/view-team/SKILL.md
file.174.verdict=skipped
file.174.reason=generated
file.175.path=.specify/skills/merge-skills/SKILL.md
file.175.verdict=skipped
file.175.reason=generated
file.176.path=.specify/skills/sdd-house-keeping/SKILL.md
file.176.verdict=skipped
file.176.reason=generated
file.177.path=.specify/skills/sdd-loop-driver/SKILL.md
file.177.verdict=skipped
file.177.reason=generated
file.178.path=.specify/skills/sdd-loop-driver/references/stage-prompts.md
file.178.verdict=skipped
file.178.reason=generated
file.179.path=.specify/skills/sdd-project-setup/SKILL.md
file.179.verdict=skipped
file.179.reason=generated
file.180.path=.specify/skills/ssh-utils/SKILL.md
file.180.verdict=skipped
file.180.reason=generated
file.181.path=.specify/skills/study-code/SKILL.md
file.181.verdict=skipped
file.181.reason=generated
file.182.path=.specify/skills/study-online/SKILL.md
file.182.verdict=skipped
file.182.reason=generated
file.183.path=.specify/specs/127-deterministic-checklist-gate/baseline-failed.txt
file.183.verdict=skipped
file.183.reason=generated
file.184.path=.specify/specs/127-deterministic-checklist-gate/checkpoints/07-implement.md
file.184.verdict=skipped
file.184.reason=generated
file.185.path=.specify/specs/127-deterministic-checklist-gate/code-review.md
file.185.verdict=skipped
file.185.reason=non-code-file
file.186.path=.specify/specs/127-deterministic-checklist-gate/coverage-baseline.txt
file.186.verdict=skipped
file.186.reason=generated
file.187.path=.specify/specs/127-deterministic-checklist-gate/plan.md
file.187.verdict=reviewed
file.188.path=.specify/specs/127-deterministic-checklist-gate/review.md
file.188.verdict=skipped
file.188.reason=non-code-file
file.189.path=.specify/specs/127-deterministic-checklist-gate/tasks.md
file.189.verdict=reviewed
file.190.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/boundary-record.txt
file.190.verdict=skipped
file.190.reason=generated
file.191.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/closure-verdict-rerun.json
file.191.verdict=skipped
file.191.reason=generated
file.192.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/closure-verdict.json
file.192.verdict=skipped
file.192.reason=generated
file.193.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/compiled-fanout.txt
file.193.verdict=skipped
file.193.reason=generated
file.194.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/coverage-accounting.txt
file.194.verdict=skipped
file.194.reason=generated
file.195.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/engine-mirror-sync.txt
file.195.verdict=skipped
file.195.reason=generated
file.196.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/implement.jsonl
file.196.verdict=skipped
file.196.reason=generated
file.197.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/init-distribution.txt
file.197.verdict=skipped
file.197.reason=generated
file.198.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/mirror-parity.txt
file.198.verdict=skipped
file.198.reason=generated
file.199.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/out-of-scope-preservation.txt
file.199.verdict=skipped
file.199.reason=generated
file.200.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/pre-change-measurements.md
file.200.verdict=skipped
file.200.reason=generated
file.201.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/quickstart-run.md
file.201.verdict=skipped
file.201.reason=generated
file.202.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-2026-12-16.txt
file.202.verdict=skipped
file.202.reason=generated
file.203.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/red-first-evidence.md
file.203.verdict=skipped
file.203.reason=generated
file.204.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-arc.json
file.204.verdict=skipped
file.204.reason=generated
file.205.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-arc.stderr.txt
file.205.verdict=skipped
file.205.reason=generated
file.206.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-code-review-skip-selectors.txt
file.206.verdict=skipped
file.206.reason=generated
file.207.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-code-review-steps.txt
file.207.verdict=skipped
file.207.reason=generated
file.208.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-gates.txt
file.208.verdict=skipped
file.208.reason=generated
file.209.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-new-failures.txt
file.209.verdict=skipped
file.209.reason=generated
file.210.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-repair-r1-gates.txt
file.210.verdict=skipped
file.210.reason=generated
file.211.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-repair-r1-guard-run.txt
file.211.verdict=skipped
file.211.reason=generated
file.212.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-repair-r1.md
file.212.verdict=skipped
file.212.reason=generated
file.213.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-selection.txt
file.213.verdict=skipped
file.213.reason=generated
file.214.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-smoke-2026-12-16.txt
file.214.verdict=skipped
file.214.reason=generated
file.215.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-targeted-failed-names.txt
file.215.verdict=skipped
file.215.reason=generated
file.216.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review-targeted-run.txt
file.216.verdict=skipped
file.216.reason=generated
file.217.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/review.jsonl
file.217.verdict=skipped
file.217.reason=generated
file.218.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/scope-closure.txt
file.218.verdict=skipped
file.218.reason=generated
file.219.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/smoke-2026-12-16.txt
file.219.verdict=skipped
file.219.reason=generated
file.220.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/stage-evidence-index.md
file.220.verdict=skipped
file.220.reason=generated
file.221.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/template-reader-check.txt
file.221.verdict=skipped
file.221.reason=generated
file.222.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/test-budget-audit-implement.txt
file.222.verdict=skipped
file.222.reason=generated
file.223.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/u4-guard-run.txt
file.223.verdict=skipped
file.223.reason=generated
file.224.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/u4-implement-readings.txt
file.224.verdict=skipped
file.224.reason=generated
file.225.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/u4-rerun.json
file.225.verdict=skipped
file.225.reason=generated
file.226.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/us2-guard-run.txt
file.226.verdict=skipped
file.226.reason=generated
file.227.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/us3-guard-run.txt
file.227.verdict=skipped
file.227.reason=generated
file.228.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/us3-lint-interface.txt
file.228.verdict=skipped
file.228.reason=generated
file.229.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/us4-guard-run.txt
file.229.verdict=skipped
file.229.reason=generated
file.230.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/us5-guard-run.txt
file.230.verdict=skipped
file.230.reason=generated
file.231.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/us6-guard-run.txt
file.231.verdict=skipped
file.231.reason=generated
file.232.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/us7-new-guards.txt
file.232.verdict=skipped
file.232.reason=generated
file.233.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/us7-related-suite.txt
file.233.verdict=skipped
file.233.reason=generated
file.234.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/us7-repin.txt
file.234.verdict=skipped
file.234.reason=generated
file.235.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/verbatim-check-tasks.txt
file.235.verdict=skipped
file.235.reason=generated
file.236.path=.specify/specs/127-deterministic-checklist-gate/test-evidence/workspace-implement.json
file.236.verdict=skipped
file.236.reason=generated
file.237.path=.specify/specs/127-deterministic-checklist-gate/verification.md
file.237.verdict=reviewed
file.238.path=.specify/templates/checklist-template.md
file.238.verdict=skipped
file.238.reason=generated
file.239.path=docs/reference/commands/migrate.md
file.239.verdict=reviewed
file.240.path=scripts/python/run-determination.py
file.240.verdict=reviewed
file.241.path=scripts/python/validate-checklist.py
file.241.verdict=reviewed
file.242.path=shared/guidelines/checklist-methodology.md
file.242.verdict=reviewed
file.243.path=skills/external/coaching-skills/SKILL.md
file.243.verdict=skipped
file.243.reason=generated
file.244.path=skills/external/create-docs/SKILL.md
file.244.verdict=skipped
file.244.reason=generated
file.245.path=skills/external/create-pages/SKILL.md
file.245.verdict=skipped
file.245.reason=generated
file.246.path=skills/external/create-skills/SKILL.md
file.246.verdict=skipped
file.246.reason=generated
file.247.path=skills/external/database-utils/SKILL.md
file.247.verdict=skipped
file.247.reason=generated
file.248.path=skills/external/document-utils/SKILL.md
file.248.verdict=skipped
file.248.reason=generated
file.249.path=skills/external/draw-diagram/SKILL.md
file.249.verdict=skipped
file.249.reason=generated
file.250.path=skills/external/git-utils/SKILL.md
file.250.verdict=skipped
file.250.reason=generated
file.251.path=skills/external/humanize-conclusion/SKILL.md
file.251.verdict=skipped
file.251.reason=generated
file.252.path=skills/external/improve-docs/SKILL.md
file.252.verdict=skipped
file.252.reason=generated
file.253.path=skills/external/improve-skills/SKILL.md
file.253.verdict=skipped
file.253.reason=generated
file.254.path=skills/external/merge-skills/SKILL.md
file.254.verdict=skipped
file.254.reason=generated
file.255.path=skills/external/sdd-house-keeping/SKILL.md
file.255.verdict=skipped
file.255.reason=generated
file.256.path=skills/external/sdd-loop-driver/SKILL.md
file.256.verdict=skipped
file.256.reason=generated
file.257.path=skills/external/sdd-loop-driver/references/stage-prompts.md
file.257.verdict=reviewed
file.258.path=skills/external/sdd-project-setup/SKILL.md
file.258.verdict=skipped
file.258.reason=generated
file.259.path=skills/external/ssh-utils/SKILL.md
file.259.verdict=skipped
file.259.reason=generated
file.260.path=skills/external/study-code/SKILL.md
file.260.verdict=skipped
file.260.reason=generated
file.261.path=skills/external/study-online/SKILL.md
file.261.verdict=skipped
file.261.reason=generated
file.262.path=skills/internal/analyze-artifacts/SKILL.md
file.262.verdict=skipped
file.262.reason=generated
file.263.path=skills/internal/archive-session/SKILL.md
file.263.verdict=skipped
file.263.reason=generated
file.264.path=skills/internal/clarify-artifact/SKILL.md
file.264.verdict=skipped
file.264.reason=generated
file.265.path=skills/internal/code-review/SKILL.md
file.265.verdict=skipped
file.265.reason=generated
file.266.path=skills/internal/collect-evidence/SKILL.md
file.266.verdict=skipped
file.266.reason=generated
file.267.path=skills/internal/create-agent/SKILL.md
file.267.verdict=skipped
file.267.reason=generated
file.268.path=skills/internal/create-checklist/SKILL.md
file.268.verdict=reviewed
file.269.path=skills/internal/create-plan/SKILL.md
file.269.verdict=skipped
file.269.reason=generated
file.270.path=skills/internal/create-requirements/SKILL.md
file.270.verdict=skipped
file.270.reason=generated
file.271.path=skills/internal/create-tasks/SKILL.md
file.271.verdict=skipped
file.271.reason=generated
file.272.path=skills/internal/create-team/SKILL.md
file.272.verdict=skipped
file.272.reason=generated
file.273.path=skills/internal/create-tools/SKILL.md
file.273.verdict=skipped
file.273.reason=generated
file.274.path=skills/internal/debt-audit/SKILL.md
file.274.verdict=skipped
file.274.reason=generated
file.275.path=skills/internal/decide-batch/SKILL.md
file.275.verdict=skipped
file.275.reason=generated
file.276.path=skills/internal/derive-architecture/SKILL.md
file.276.verdict=skipped
file.276.reason=generated
file.277.path=skills/internal/implement-feature/SKILL.md
file.277.verdict=skipped
file.277.reason=generated
file.278.path=skills/internal/improve-agent/SKILL.md
file.278.verdict=skipped
file.278.reason=generated
file.279.path=skills/internal/improve-team/SKILL.md
file.279.verdict=skipped
file.279.reason=generated
file.280.path=skills/internal/improve-tools/SKILL.md
file.280.verdict=skipped
file.280.reason=generated
file.281.path=skills/internal/manage-agents/SKILL.md
file.281.verdict=skipped
file.281.reason=generated
file.282.path=skills/internal/manage-constitution/SKILL.md
file.282.verdict=skipped
file.282.reason=generated
file.283.path=skills/internal/manage-features/SKILL.md
file.283.verdict=skipped
file.283.reason=generated
file.284.path=skills/internal/manage-feedback/SKILL.md
file.284.verdict=skipped
file.284.reason=generated
file.285.path=skills/internal/manage-goal/SKILL.md
file.285.verdict=skipped
file.285.reason=generated
file.286.path=skills/internal/manage-history/SKILL.md
file.286.verdict=skipped
file.286.reason=generated
file.287.path=skills/internal/manage-instructions/SKILL.md
file.287.verdict=skipped
file.287.reason=generated
file.288.path=skills/internal/manage-todo/SKILL.md
file.288.verdict=skipped
file.288.reason=generated
file.289.path=skills/internal/memory-recall/SKILL.md
file.289.verdict=skipped
file.289.reason=generated
file.290.path=skills/internal/memory-record/SKILL.md
file.290.verdict=skipped
file.290.reason=generated
file.291.path=skills/internal/research-feature/SKILL.md
file.291.verdict=skipped
file.291.reason=generated
file.292.path=skills/internal/review-feature-quality/SKILL.md
file.292.verdict=skipped
file.292.reason=generated
file.293.path=skills/internal/review-sdd-process/SKILL.md
file.293.verdict=skipped
file.293.reason=generated
file.294.path=skills/internal/run-agent/SKILL.md
file.294.verdict=skipped
file.294.reason=generated
file.295.path=skills/internal/run-interview/SKILL.md
file.295.verdict=skipped
file.295.reason=generated
file.296.path=skills/internal/run-skills/SKILL.md
file.296.verdict=skipped
file.296.reason=generated
file.297.path=skills/internal/run-team/SKILL.md
file.297.verdict=skipped
file.297.reason=generated
file.298.path=skills/internal/sanitize-materials/SKILL.md
file.298.verdict=reviewed
file.299.path=skills/internal/seal-artifact/SKILL.md
file.299.verdict=skipped
file.299.reason=generated
file.300.path=skills/internal/self-improvement/SKILL.md
file.300.verdict=skipped
file.300.reason=generated
file.301.path=skills/internal/study-kb/SKILL.md
file.301.verdict=skipped
file.301.reason=generated
file.302.path=skills/internal/summarize-project/SKILL.md
file.302.verdict=skipped
file.302.reason=generated
file.303.path=skills/internal/view-team/SKILL.md
file.303.verdict=skipped
file.303.reason=generated
file.304.path=src/specify_cli/__init__.py
file.304.verdict=reviewed
file.305.path=templates/checklist-template.md
file.305.verdict=reviewed
file.306.path=templates/commands/analyze.md
file.306.verdict=skipped
file.306.reason=generated
file.307.path=templates/commands/anchor.md
file.307.verdict=skipped
file.307.reason=generated
file.308.path=templates/commands/checklist.md
file.308.verdict=reviewed
file.309.path=templates/commands/clarify.md
file.309.verdict=skipped
file.309.reason=generated
file.310.path=templates/commands/derive.md
file.310.verdict=skipped
file.310.reason=generated
file.311.path=templates/commands/docs.md
file.311.verdict=skipped
file.311.reason=generated
file.312.path=templates/commands/feedback.md
file.312.verdict=skipped
file.312.reason=generated
file.313.path=templates/commands/goal.md
file.313.verdict=skipped
file.313.reason=generated
file.314.path=templates/commands/history.md
file.314.verdict=skipped
file.314.reason=generated
file.315.path=templates/commands/implement.md
file.315.verdict=skipped
file.315.reason=generated
file.316.path=templates/commands/improve.md
file.316.verdict=skipped
file.316.reason=generated
file.317.path=templates/commands/instructions.md
file.317.verdict=skipped
file.317.reason=generated
file.318.path=templates/commands/interview.md
file.318.verdict=skipped
file.318.reason=generated
file.319.path=templates/commands/measure.md
file.319.verdict=skipped
file.319.reason=generated
file.320.path=templates/commands/plan.md
file.320.verdict=skipped
file.320.reason=generated
file.321.path=templates/commands/requirements.md
file.321.verdict=skipped
file.321.reason=generated
file.322.path=templates/commands/research.md
file.322.verdict=skipped
file.322.reason=generated
file.323.path=templates/commands/review.md
file.323.verdict=skipped
file.323.reason=generated
file.324.path=templates/commands/sanitize.md
file.324.verdict=skipped
file.324.reason=generated
file.325.path=templates/commands/seal.md
file.325.verdict=skipped
file.325.reason=generated
file.326.path=templates/commands/session.md
file.326.verdict=skipped
file.326.reason=generated
file.327.path=templates/commands/skills.md
file.327.verdict=skipped
file.327.reason=generated
file.328.path=templates/commands/status.md
file.328.verdict=skipped
file.328.reason=generated
file.329.path=templates/commands/tasks.md
file.329.verdict=skipped
file.329.reason=generated
file.330.path=templates/commands/team.md
file.330.verdict=skipped
file.330.reason=generated
file.331.path=templates/commands/todo.md
file.331.verdict=skipped
file.331.reason=generated
file.332.path=templates/commands/tools.md
file.332.verdict=skipped
file.332.reason=generated
file.333.path=tests/contract/test_checklist_gate.py
file.333.verdict=reviewed
file.334.path=tests/contract/test_checklist_validator.py
file.334.verdict=reviewed
file.335.path=tests/contract/test_compile_propagation_order.py
file.335.verdict=reviewed
file.336.path=tests/contract/test_docs_step_injection.py
file.336.verdict=reviewed
file.337.path=tests/contract/test_expression_compatibility.py
file.337.verdict=reviewed
file.338.path=tests/contract/test_feedback_step_reference_form.py
file.338.verdict=reviewed
file.339.path=tests/contract/test_review_p1_recheck_waiver.py
file.339.verdict=reviewed
file.340.path=tests/contract/test_stage_class_wiring.py
file.340.verdict=reviewed
file.341.path=tests/integration/test_store_layout_migration_us1_us2.py
file.341.verdict=reviewed
file.342.path=tests/integration/test_store_layout_migration_us3_us6.py
file.342.verdict=reviewed
file.343.path=tests/unit/test_validate_checklist.py
file.343.verdict=reviewed
<!-- coverage-receipt:end -->
