# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `121-stateful-skills` |
| **基准** | `6ad89a0311499ba528d83cae08f91fa7d3e58109` (`6ad89a031`) |
| **目标** | `74f81f9a859ec4fb3d3d87444e5592cdd02d14c6` (`74f81f9a8`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-04T14:35:21Z` |

## 变更概览

```
 .claude/commands/speckit.analyze.md                |     2 +-
 .claude/commands/speckit.anchor.md                 |     2 +-
 .claude/commands/speckit.checklist.md              |     2 +-
 .claude/commands/speckit.clarify.md                |     2 +-
 .claude/commands/speckit.derive.md                 |     2 +-
 .claude/commands/speckit.docs.md                   |     2 +-
 .claude/commands/speckit.feedback.md               |     2 +-
 .claude/commands/speckit.goal.md                   |     2 +-
 .claude/commands/speckit.history.md                |     2 +-
 .claude/commands/speckit.implement.md              |     2 +-
 .claude/commands/speckit.improve.md                |     2 +-
 .claude/commands/speckit.instructions.md           |     2 +-
 .claude/commands/speckit.interview.md              |     2 +-
 .claude/commands/speckit.measure.md                |     2 +-
 .claude/commands/speckit.plan.md                   |     2 +-
 .claude/commands/speckit.requirements.md           |     2 +-
 .claude/commands/speckit.research.md               |     2 +-
 .claude/commands/speckit.review.md                 |     2 +-
 .claude/commands/speckit.sanitize.md               |     2 +-
 .claude/commands/speckit.seal.md                   |     2 +-
 .claude/commands/speckit.session.md                |     2 +-
 .claude/commands/speckit.skills.md                 |     3 +-
 .claude/commands/speckit.status.md                 |     2 +-
 .claude/commands/speckit.tasks.md                  |     2 +-
 .claude/commands/speckit.team.md                   |     2 +-
 .claude/commands/speckit.todo.md                   |     2 +-
 .claude/commands/speckit.tools.md                  |     2 +-
 .github/prompts/speckit.analyze.prompt.md          |     2 +-
 .github/prompts/speckit.anchor.prompt.md           |     2 +-
 .github/prompts/speckit.checklist.prompt.md        |     2 +-
 .github/prompts/speckit.clarify.prompt.md          |     2 +-
 .github/prompts/speckit.derive.prompt.md           |     2 +-
 .github/prompts/speckit.docs.prompt.md             |     2 +-
 .github/prompts/speckit.feedback.prompt.md         |     2 +-
 .github/prompts/speckit.goal.prompt.md             |     2 +-
 .github/prompts/speckit.history.prompt.md          |     2 +-
 .github/prompts/speckit.implement.prompt.md        |     2 +-
 .github/prompts/speckit.improve.prompt.md          |     2 +-
 .github/prompts/speckit.instructions.prompt.md     |     2 +-
 .github/prompts/speckit.interview.prompt.md        |     2 +-
 .github/prompts/speckit.measure.prompt.md          |     2 +-
 .github/prompts/speckit.plan.prompt.md             |     2 +-
 .github/prompts/speckit.requirements.prompt.md     |     2 +-
 .github/prompts/speckit.research.prompt.md         |     2 +-
 .github/prompts/speckit.review.prompt.md           |     2 +-
 .github/prompts/speckit.sanitize.prompt.md         |     2 +-
 .github/prompts/speckit.seal.prompt.md             |     2 +-
 .github/prompts/speckit.session.prompt.md          |     2 +-
 .github/prompts/speckit.skills.prompt.md           |     3 +-
 .github/prompts/speckit.status.prompt.md           |     2 +-
 .github/prompts/speckit.tasks.prompt.md            |     2 +-
 .github/prompts/speckit.team.prompt.md             |     2 +-
 .github/prompts/speckit.todo.prompt.md             |     2 +-
 .github/prompts/speckit.tools.prompt.md            |     2 +-
 .opencode/command/speckit.analyze.md               |     2 +-
 .opencode/command/speckit.anchor.md                |     2 +-
 .opencode/command/speckit.checklist.md             |     2 +-
 .opencode/command/speckit.clarify.md               |     2 +-
 .opencode/command/speckit.derive.md                |     2 +-
 .opencode/command/speckit.docs.md                  |     2 +-
 .opencode/command/speckit.feedback.md              |     2 +-
 .opencode/command/speckit.goal.md                  |     2 +-
 .opencode/command/speckit.history.md               |     2 +-
 .opencode/command/speckit.implement.md             |     2 +-
 .opencode/command/speckit.improve.md               |     2 +-
 .opencode/command/speckit.instructions.md          |     2 +-
 .opencode/command/speckit.interview.md             |     2 +-
 .opencode/command/speckit.measure.md               |     2 +-
 .opencode/command/speckit.plan.md                  |     2 +-
 .opencode/command/speckit.requirements.md          |     2 +-
 .opencode/command/speckit.research.md              |     2 +-
 .opencode/command/speckit.review.md                |     2 +-
 .opencode/command/speckit.sanitize.md              |     2 +-
 .opencode/command/speckit.seal.md                  |     2 +-
 .opencode/command/speckit.session.md               |     2 +-
 .opencode/command/speckit.skills.md                |     3 +-
 .opencode/command/speckit.status.md                |     2 +-
 .opencode/command/speckit.tasks.md                 |     2 +-
 .opencode/command/speckit.team.md                  |     2 +-
 .opencode/command/speckit.todo.md                  |     2 +-
 .opencode/command/speckit.tools.md                 |     2 +-
 .qoder/commands/speckit.analyze.md                 |     2 +-
 .qoder/commands/speckit.anchor.md                  |     2 +-
 .qoder/commands/speckit.checklist.md               |     2 +-
 .qoder/commands/speckit.clarify.md                 |     2 +-
 .qoder/commands/speckit.derive.md                  |     2 +-
 .qoder/commands/speckit.docs.md                    |     2 +-
 .qoder/commands/speckit.feedback.md                |     2 +-
 .qoder/commands/speckit.goal.md                    |     2 +-
 .qoder/commands/speckit.history.md                 |     2 +-
 .qoder/commands/speckit.implement.md               |     2 +-
 .qoder/commands/speckit.improve.md                 |     2 +-
 .qoder/commands/speckit.instructions.md            |     2 +-
 .qoder/commands/speckit.interview.md               |     2 +-
 .qoder/commands/speckit.measure.md                 |     2 +-
 .qoder/commands/speckit.plan.md                    |     2 +-
 .qoder/commands/speckit.requirements.md            |     2 +-
 .qoder/commands/speckit.research.md                |     2 +-
 .qoder/commands/speckit.review.md                  |     2 +-
 .qoder/commands/speckit.sanitize.md                |     2 +-
 .qoder/commands/speckit.seal.md                    |     2 +-
 .qoder/commands/speckit.session.md                 |     2 +-
 .qoder/commands/speckit.skills.md                  |     3 +-
 .qoder/commands/speckit.status.md                  |     2 +-
 .qoder/commands/speckit.tasks.md                   |     2 +-
 .qoder/commands/speckit.team.md                    |     2 +-
 .qoder/commands/speckit.todo.md                    |     2 +-
 .qoder/commands/speckit.tools.md                   |     2 +-
 .../records/20261204T140242947249Z-60308cc6.json   |     1 +
 .specify/features.md                               |     2 +-
 .specify/features/013-skills-command.md            |     5 +-
 .../feedback/20261204T140250Z-speckit-implement.md |    23 +
 ...204T140332Z-r20261204T042000Z-121a-implement.md |    35 +
 ...ion-speckit-implement-r20261127t053750z-109a.md |    29 +-
 ...n-speckit-implement-r20261202t111000z-120a-i.md |    29 +-
 ...n-speckit-implement-r20261204t042000z-121a-i.md |   215 +
 .specify/shared/definitions/framework-map.md       |     1 +
 .specify/shared/definitions/probe-definitions.md   |     2 +
 .../definitions/stateful-skill-definitions.md      |   167 +
 .specify/skills/coaching-skills/SKILL.md           |     3 +-
 .specify/skills/create-docs/SKILL.md               |     3 +-
 .specify/skills/create-pages/SKILL.md              |     3 +-
 .specify/skills/create-skills/SKILL.md             |    13 +-
 .../create-skills/references/creation-playbook.md  |     1 +
 .../create-skills/references/skill-anatomy.md      |     1 +
 .../references/skill-creation-quality-checklist.md |     1 +
 .specify/skills/database-utils/SKILL.md            |     3 +-
 .specify/skills/document-utils/SKILL.md            |     3 +-
 .specify/skills/draw-diagram/SKILL.md              |     3 +-
 .specify/skills/git-utils/SKILL.md                 |     3 +-
 .specify/skills/humanize-conclusion/SKILL.md       |     3 +-
 .specify/skills/improve-docs/SKILL.md              |     3 +-
 .specify/skills/improve-skills/SKILL.md            |     4 +-
 .../references/skill-quality-checklist.md          |     1 +
 .../skills/internal/analyze-artifacts/SKILL.md     |     3 +-
 .specify/skills/internal/archive-session/SKILL.md  |     3 +-
 .specify/skills/internal/clarify-artifact/SKILL.md |     3 +-
 .specify/skills/internal/code-review/SKILL.md      |     3 +-
 .specify/skills/internal/collect-evidence/SKILL.md |     3 +-
 .specify/skills/internal/create-agent/SKILL.md     |     3 +-
 .specify/skills/internal/create-checklist/SKILL.md |     3 +-
 .specify/skills/internal/create-plan/SKILL.md      |     3 +-
 .../skills/internal/create-requirements/SKILL.md   |     3 +-
 .specify/skills/internal/create-tasks/SKILL.md     |     3 +-
 .specify/skills/internal/create-team/SKILL.md      |     3 +-
 .specify/skills/internal/create-tools/SKILL.md     |     3 +-
 .specify/skills/internal/debt-audit/SKILL.md       |     3 +-
 .specify/skills/internal/decide-batch/SKILL.md     |     3 +-
 .../skills/internal/derive-architecture/SKILL.md   |     3 +-
 .../skills/internal/implement-feature/SKILL.md     |     3 +-
 .specify/skills/internal/improve-agent/SKILL.md    |     3 +-
 .specify/skills/internal/improve-team/SKILL.md     |     3 +-
 .specify/skills/internal/improve-tools/SKILL.md    |     3 +-
 .specify/skills/internal/manage-agents/SKILL.md    |     3 +-
 .../skills/internal/manage-constitution/SKILL.md   |     3 +-
 .specify/skills/internal/manage-features/SKILL.md  |     3 +-
 .specify/skills/internal/manage-feedback/SKILL.md  |     3 +-
 .specify/skills/internal/manage-goal/SKILL.md      |     3 +-
 .specify/skills/internal/manage-history/SKILL.md   |     3 +-
 .../skills/internal/manage-instructions/SKILL.md   |     3 +-
 .specify/skills/internal/manage-todo/SKILL.md      |     3 +-
 .specify/skills/internal/memory-recall/SKILL.md    |     3 +-
 .specify/skills/internal/memory-record/SKILL.md    |     3 +-
 .specify/skills/internal/research-feature/SKILL.md |     3 +-
 .../internal/review-feature-quality/SKILL.md       |     3 +-
 .../skills/internal/review-sdd-process/SKILL.md    |     3 +-
 .specify/skills/internal/run-agent/SKILL.md        |     3 +-
 .specify/skills/internal/run-interview/SKILL.md    |     3 +-
 .specify/skills/internal/run-skills/SKILL.md       |     5 +-
 .specify/skills/internal/run-team/SKILL.md         |     3 +-
 .../skills/internal/sanitize-materials/SKILL.md    |     3 +-
 .specify/skills/internal/seal-artifact/SKILL.md    |     3 +-
 .specify/skills/internal/self-improvement/SKILL.md |     3 +-
 .specify/skills/internal/study-kb/SKILL.md         |     3 +-
 .../skills/internal/summarize-project/SKILL.md     |     3 +-
 .specify/skills/internal/view-team/SKILL.md        |     3 +-
 .specify/skills/merge-skills/SKILL.md              |     7 +-
 .specify/skills/sdd-house-keeping/SKILL.md         |     3 +-
 .specify/skills/sdd-loop-driver/SKILL.md           |     3 +-
 .specify/skills/sdd-project-setup/SKILL.md         |     3 +-
 .specify/skills/ssh-utils/SKILL.md                 |     3 +-
 .specify/skills/study-code/SKILL.md                |     3 +-
 .specify/skills/study-online/SKILL.md              |     3 +-
 .../specs/121-stateful-skills/baseline-failed.txt  |   228 +
 .../contracts/consumer-surfaces.contract.md        |     4 +-
 .../contracts/notice-carrier.contract.md           |     6 +-
 .../contracts/owner-page.contract.md               |     2 +-
 .specify/specs/121-stateful-skills/data-model.md   |     2 +-
 .../specs/121-stateful-skills/feature-detail.md    |    16 +
 .../specs/121-stateful-skills/notes/plan-edits.md  |    13 +
 .../notes/pre-change-measurements.md               |    29 +
 .../121-stateful-skills/notes/quickstart-run.md    |    24 +
 .../notes/red-first-evidence.md                    |    29 +
 .specify/specs/121-stateful-skills/requirements.md |    12 +-
 .specify/specs/121-stateful-skills/tasks.md        |    74 +-
 .../test-evidence/baseline-full-suite.txt          |  7598 +++++++++
 ...ne-6ad89a0311499ba528d83cae08f91fa7d3e58109.txt | 15536 +++++++++++++++++++
 .../test-evidence/current-failed.txt               |    22 +
 .../test-evidence/gate-revalidation.txt            |    13 +
 .../test-evidence/implement-stage-status.jsonl     |     1 +
 .../test-evidence/implement-targeted-failed.txt    |   227 +
 .../test-evidence/implement-targeted-run.txt       |  7574 +++++++++
 .../test-evidence/polish-existing-gates.txt        |   959 ++
 .../test-evidence/post-slim-recheck.txt            |    20 +
 .../test-evidence/quickstart-transcript.txt        |    94 +
 .../test-evidence/red-first-guard-failed.txt       |    57 +
 .../test-evidence/red-first-guard-run.txt          |  1576 ++
 .../test-evidence/sc001-mutation-drill.txt         |    31 +
 .../test-evidence/sc005-container-audit.txt        |    51 +
 .../test-evidence/scanner-baseline.txt             |    63 +
 .../test-evidence/scanner-comparison-t031.txt      |    15 +
 .../test-evidence/shape-gate.txt                   |    12 +
 .../121-stateful-skills/test-evidence/smoke.txt    |    27 +
 .../test-evidence/stateful-notice-drill.md         |    47 +
 .../test-evidence/us1-green.txt                    |    21 +
 .../test-evidence/us2-green.txt                    |    15 +
 .../test-evidence/us2-mirror.txt                   |    25 +
 .../test-evidence/us3-fanout.txt                   |   339 +
 .../test-evidence/us3-green.attempt1-failed.txt    |   162 +
 .../test-evidence/us3-green.txt                    |    15 +
 .../test-evidence/us4-fanout.txt                   |    38 +
 .../test-evidence/us4-fresh-init.txt               |    15 +
 .../test-evidence/us4-surfaces.attempt1-failed.txt |    69 +
 .../test-evidence/us4-surfaces.txt                 |    43 +
 .../test-evidence/verification-input.md            |    47 +
 .specify/specs/121-stateful-skills/verification.md |   123 +
 .specify/templates/skills-template.md              |     6 +
 shared/definitions/framework-map.md                |     1 +
 shared/definitions/probe-definitions.md            |     2 +
 shared/definitions/stateful-skill-definitions.md   |   167 +
 skills/external/coaching-skills/SKILL.md           |     3 +-
 skills/external/create-docs/SKILL.md               |     3 +-
 skills/external/create-pages/SKILL.md              |     3 +-
 skills/external/create-skills/SKILL.md             |    13 +-
 .../create-skills/references/creation-playbook.md  |     1 +
 .../create-skills/references/skill-anatomy.md      |     1 +
 .../references/skill-creation-quality-checklist.md |     1 +
 skills/external/database-utils/SKILL.md            |     3 +-
 skills/external/document-utils/SKILL.md            |     3 +-
 skills/external/draw-diagram/SKILL.md              |     3 +-
 skills/external/git-utils/SKILL.md                 |     3 +-
 skills/external/humanize-conclusion/SKILL.md       |     3 +-
 skills/external/improve-docs/SKILL.md              |     3 +-
 skills/external/improve-skills/SKILL.md            |     4 +-
 .../references/skill-quality-checklist.md          |     1 +
 skills/external/merge-skills/SKILL.md              |     7 +-
 skills/external/sdd-house-keeping/SKILL.md         |     3 +-
 skills/external/sdd-loop-driver/SKILL.md           |     3 +-
 skills/external/sdd-project-setup/SKILL.md         |     3 +-
 skills/external/ssh-utils/SKILL.md                 |     3 +-
 skills/external/study-code/SKILL.md                |     3 +-
 skills/external/study-online/SKILL.md              |     3 +-
 skills/internal/analyze-artifacts/SKILL.md         |     3 +-
 skills/internal/archive-session/SKILL.md           |     3 +-
 skills/internal/clarify-artifact/SKILL.md          |     3 +-
 skills/internal/code-review/SKILL.md               |     3 +-
 skills/internal/collect-evidence/SKILL.md          |     3 +-
 skills/internal/create-agent/SKILL.md              |     3 +-
 skills/internal/create-checklist/SKILL.md          |     3 +-
 skills/internal/create-plan/SKILL.md               |     3 +-
 skills/internal/create-requirements/SKILL.md       |     3 +-
 skills/internal/create-tasks/SKILL.md              |     3 +-
 skills/internal/create-team/SKILL.md               |     3 +-
 skills/internal/create-tools/SKILL.md              |     3 +-
 skills/internal/debt-audit/SKILL.md                |     3 +-
 skills/internal/decide-batch/SKILL.md              |     3 +-
 skills/internal/derive-architecture/SKILL.md       |     3 +-
 skills/internal/implement-feature/SKILL.md         |     3 +-
 skills/internal/improve-agent/SKILL.md             |     3 +-
 skills/internal/improve-team/SKILL.md              |     3 +-
 skills/internal/improve-tools/SKILL.md             |     3 +-
 skills/internal/manage-agents/SKILL.md             |     3 +-
 skills/internal/manage-constitution/SKILL.md       |     3 +-
 skills/internal/manage-features/SKILL.md           |     3 +-
 skills/internal/manage-feedback/SKILL.md           |     3 +-
 skills/internal/manage-goal/SKILL.md               |     3 +-
 skills/internal/manage-history/SKILL.md            |     3 +-
 skills/internal/manage-instructions/SKILL.md       |     3 +-
 skills/internal/manage-todo/SKILL.md               |     3 +-
 skills/internal/memory-recall/SKILL.md             |     3 +-
 skills/internal/memory-record/SKILL.md             |     3 +-
 skills/internal/research-feature/SKILL.md          |     3 +-
 skills/internal/review-feature-quality/SKILL.md    |     3 +-
 skills/internal/review-sdd-process/SKILL.md        |     3 +-
 skills/internal/run-agent/SKILL.md                 |     3 +-
 skills/internal/run-interview/SKILL.md             |     3 +-
 skills/internal/run-skills/SKILL.md                |     5 +-
 skills/internal/run-team/SKILL.md                  |     3 +-
 skills/internal/sanitize-materials/SKILL.md        |     3 +-
 skills/internal/seal-artifact/SKILL.md             |     3 +-
 skills/internal/self-improvement/SKILL.md          |     3 +-
 skills/internal/study-kb/SKILL.md                  |     3 +-
 skills/internal/summarize-project/SKILL.md         |     3 +-
 skills/internal/view-team/SKILL.md                 |     3 +-
 templates/commands/analyze.md                      |     2 +-
 templates/commands/anchor.md                       |     2 +-
 templates/commands/checklist.md                    |     2 +-
 templates/commands/clarify.md                      |     2 +-
 templates/commands/derive.md                       |     2 +-
 templates/commands/docs.md                         |     2 +-
 templates/commands/feedback.md                     |     2 +-
 templates/commands/goal.md                         |     2 +-
 templates/commands/history.md                      |     2 +-
 templates/commands/implement.md                    |     2 +-
 templates/commands/improve.md                      |     2 +-
 templates/commands/instructions.md                 |     2 +-
 templates/commands/interview.md                    |     2 +-
 templates/commands/measure.md                      |     2 +-
 templates/commands/plan.md                         |     2 +-
 templates/commands/requirements.md                 |     2 +-
 templates/commands/research.md                     |     2 +-
 templates/commands/review.md                       |     2 +-
 templates/commands/sanitize.md                     |     2 +-
 templates/commands/seal.md                         |     2 +-
 templates/commands/session.md                      |     2 +-
 templates/commands/skills.md                       |     3 +-
 templates/commands/status.md                       |     2 +-
 templates/commands/tasks.md                        |     2 +-
 templates/commands/team.md                         |     2 +-
 templates/commands/todo.md                         |     2 +-
 templates/commands/tools.md                        |     2 +-
 templates/skills-template.md                       |     6 +
 tests/contract/test_review_feedback_boundary.py    |     7 +-
 tests/contract/test_stage_class_wiring.py          |    26 +-
 tests/contract/test_stateful_skill_attribute.py    |   406 +
 tests/contract/test_stateful_skill_definition.py   |   566 +
 tests/contract/test_stateful_skill_notice.py       |   530 +
 tests/contract/test_stateful_skill_surfaces.py     |   539 +
 .../test_team_view_degradation_contract.py         |    18 +-
 tests/contract/test_wrap_up_line_budget.py         |     7 +-
 .../stateful-skills/stateful-skill/SKILL.md        |    54 +
 .../stateful-skills/stateless-skill/SKILL.md       |    37 +
 .../integration/test_stateful_skill_fresh_init.py  |   120 +
 333 files changed, 38576 insertions(+), 376 deletions(-)
```

---

## Review 意见


### 🟢 [SUGGESTION] tests/contract/test_stateful_skill_surfaces.py (Line 426)

> The read-only assertion of C-066 measures a 7-file sample (owner page, registry, template, run-skills, create-skills, two fixtures) and omits the .specify/skills mirror tree and the owner-page mirror; a guard that wrote to .specify/skills would still pass this leg. Extend 'products' to the mirror faces or state the sampling basis in the guard docstring so the claim matches its measurement.

<sub>22:43:02</sub>


### 🟢 [SUGGESTION] tests/contract/test_team_view_degradation_contract.py (Line 281)

> The new _without_generated_wrap_up normalizer drops the whole '## Wrap-up' section from both sides before the baseline byte comparison, so the test name ('report naming owner and schema unchanged since baseline') now over-claims relative to what it measures for that section. The generated section is covered by compile-embeds --check; consider comparing the rendered form against the registry output instead of dropping it, or narrow the claim in the docstring.

<sub>22:43:02</sub>


### 👍 [PRAISE] tests/contract/test_stateful_skill_definition.py (Line 565)

> The inverse-sample machinery is a real sensitivity check rather than a tautology: each owner-page face is deleted/weakened on a tmp_path copy, the guard turns red, exact reverse substitution restores it, and the temporal red-first capture (57 names at capture time, evidence file retained) matches the later green runs. Same shape across all five new modules.

<sub>22:43:02</sub>


> **未提交范围（未评审）**: 5 个未提交路径未计入本次评审对象（.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt, .specify/trigger/index.json, .specify/specs/121-stateful-skills/test-evidence/review-smoke.txt, .specify/specs/121-stateful-skills/test-evidence/review-targeted-failed.txt, .specify/specs/121-stateful-skills/test-evidence/review-targeted-run.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=6ad89a0311499ba528d83cae08f91fa7d3e58109
head=74f81f9a859ec4fb3d3d87444e5592cdd02d14c6
base_source=explicit
renderer=text
changed_files=333
judged_files=333
skipped_files=0
gap_files=0
lines_added=38576
lines_deleted=376
file.001.path=.claude/commands/speckit.analyze.md
file.001.verdict=reviewed
file.002.path=.claude/commands/speckit.anchor.md
file.002.verdict=reviewed
file.003.path=.claude/commands/speckit.checklist.md
file.003.verdict=reviewed
file.004.path=.claude/commands/speckit.clarify.md
file.004.verdict=reviewed
file.005.path=.claude/commands/speckit.derive.md
file.005.verdict=reviewed
file.006.path=.claude/commands/speckit.docs.md
file.006.verdict=reviewed
file.007.path=.claude/commands/speckit.feedback.md
file.007.verdict=reviewed
file.008.path=.claude/commands/speckit.goal.md
file.008.verdict=reviewed
file.009.path=.claude/commands/speckit.history.md
file.009.verdict=reviewed
file.010.path=.claude/commands/speckit.implement.md
file.010.verdict=reviewed
file.011.path=.claude/commands/speckit.improve.md
file.011.verdict=reviewed
file.012.path=.claude/commands/speckit.instructions.md
file.012.verdict=reviewed
file.013.path=.claude/commands/speckit.interview.md
file.013.verdict=reviewed
file.014.path=.claude/commands/speckit.measure.md
file.014.verdict=reviewed
file.015.path=.claude/commands/speckit.plan.md
file.015.verdict=reviewed
file.016.path=.claude/commands/speckit.requirements.md
file.016.verdict=reviewed
file.017.path=.claude/commands/speckit.research.md
file.017.verdict=reviewed
file.018.path=.claude/commands/speckit.review.md
file.018.verdict=reviewed
file.019.path=.claude/commands/speckit.sanitize.md
file.019.verdict=reviewed
file.020.path=.claude/commands/speckit.seal.md
file.020.verdict=reviewed
file.021.path=.claude/commands/speckit.session.md
file.021.verdict=reviewed
file.022.path=.claude/commands/speckit.skills.md
file.022.verdict=reviewed
file.023.path=.claude/commands/speckit.status.md
file.023.verdict=reviewed
file.024.path=.claude/commands/speckit.tasks.md
file.024.verdict=reviewed
file.025.path=.claude/commands/speckit.team.md
file.025.verdict=reviewed
file.026.path=.claude/commands/speckit.todo.md
file.026.verdict=reviewed
file.027.path=.claude/commands/speckit.tools.md
file.027.verdict=reviewed
file.028.path=.github/prompts/speckit.analyze.prompt.md
file.028.verdict=reviewed
file.029.path=.github/prompts/speckit.anchor.prompt.md
file.029.verdict=reviewed
file.030.path=.github/prompts/speckit.checklist.prompt.md
file.030.verdict=reviewed
file.031.path=.github/prompts/speckit.clarify.prompt.md
file.031.verdict=reviewed
file.032.path=.github/prompts/speckit.derive.prompt.md
file.032.verdict=reviewed
file.033.path=.github/prompts/speckit.docs.prompt.md
file.033.verdict=reviewed
file.034.path=.github/prompts/speckit.feedback.prompt.md
file.034.verdict=reviewed
file.035.path=.github/prompts/speckit.goal.prompt.md
file.035.verdict=reviewed
file.036.path=.github/prompts/speckit.history.prompt.md
file.036.verdict=reviewed
file.037.path=.github/prompts/speckit.implement.prompt.md
file.037.verdict=reviewed
file.038.path=.github/prompts/speckit.improve.prompt.md
file.038.verdict=reviewed
file.039.path=.github/prompts/speckit.instructions.prompt.md
file.039.verdict=reviewed
file.040.path=.github/prompts/speckit.interview.prompt.md
file.040.verdict=reviewed
file.041.path=.github/prompts/speckit.measure.prompt.md
file.041.verdict=reviewed
file.042.path=.github/prompts/speckit.plan.prompt.md
file.042.verdict=reviewed
file.043.path=.github/prompts/speckit.requirements.prompt.md
file.043.verdict=reviewed
file.044.path=.github/prompts/speckit.research.prompt.md
file.044.verdict=reviewed
file.045.path=.github/prompts/speckit.review.prompt.md
file.045.verdict=reviewed
file.046.path=.github/prompts/speckit.sanitize.prompt.md
file.046.verdict=reviewed
file.047.path=.github/prompts/speckit.seal.prompt.md
file.047.verdict=reviewed
file.048.path=.github/prompts/speckit.session.prompt.md
file.048.verdict=reviewed
file.049.path=.github/prompts/speckit.skills.prompt.md
file.049.verdict=reviewed
file.050.path=.github/prompts/speckit.status.prompt.md
file.050.verdict=reviewed
file.051.path=.github/prompts/speckit.tasks.prompt.md
file.051.verdict=reviewed
file.052.path=.github/prompts/speckit.team.prompt.md
file.052.verdict=reviewed
file.053.path=.github/prompts/speckit.todo.prompt.md
file.053.verdict=reviewed
file.054.path=.github/prompts/speckit.tools.prompt.md
file.054.verdict=reviewed
file.055.path=.opencode/command/speckit.analyze.md
file.055.verdict=reviewed
file.056.path=.opencode/command/speckit.anchor.md
file.056.verdict=reviewed
file.057.path=.opencode/command/speckit.checklist.md
file.057.verdict=reviewed
file.058.path=.opencode/command/speckit.clarify.md
file.058.verdict=reviewed
file.059.path=.opencode/command/speckit.derive.md
file.059.verdict=reviewed
file.060.path=.opencode/command/speckit.docs.md
file.060.verdict=reviewed
file.061.path=.opencode/command/speckit.feedback.md
file.061.verdict=reviewed
file.062.path=.opencode/command/speckit.goal.md
file.062.verdict=reviewed
file.063.path=.opencode/command/speckit.history.md
file.063.verdict=reviewed
file.064.path=.opencode/command/speckit.implement.md
file.064.verdict=reviewed
file.065.path=.opencode/command/speckit.improve.md
file.065.verdict=reviewed
file.066.path=.opencode/command/speckit.instructions.md
file.066.verdict=reviewed
file.067.path=.opencode/command/speckit.interview.md
file.067.verdict=reviewed
file.068.path=.opencode/command/speckit.measure.md
file.068.verdict=reviewed
file.069.path=.opencode/command/speckit.plan.md
file.069.verdict=reviewed
file.070.path=.opencode/command/speckit.requirements.md
file.070.verdict=reviewed
file.071.path=.opencode/command/speckit.research.md
file.071.verdict=reviewed
file.072.path=.opencode/command/speckit.review.md
file.072.verdict=reviewed
file.073.path=.opencode/command/speckit.sanitize.md
file.073.verdict=reviewed
file.074.path=.opencode/command/speckit.seal.md
file.074.verdict=reviewed
file.075.path=.opencode/command/speckit.session.md
file.075.verdict=reviewed
file.076.path=.opencode/command/speckit.skills.md
file.076.verdict=reviewed
file.077.path=.opencode/command/speckit.status.md
file.077.verdict=reviewed
file.078.path=.opencode/command/speckit.tasks.md
file.078.verdict=reviewed
file.079.path=.opencode/command/speckit.team.md
file.079.verdict=reviewed
file.080.path=.opencode/command/speckit.todo.md
file.080.verdict=reviewed
file.081.path=.opencode/command/speckit.tools.md
file.081.verdict=reviewed
file.082.path=.qoder/commands/speckit.analyze.md
file.082.verdict=reviewed
file.083.path=.qoder/commands/speckit.anchor.md
file.083.verdict=reviewed
file.084.path=.qoder/commands/speckit.checklist.md
file.084.verdict=reviewed
file.085.path=.qoder/commands/speckit.clarify.md
file.085.verdict=reviewed
file.086.path=.qoder/commands/speckit.derive.md
file.086.verdict=reviewed
file.087.path=.qoder/commands/speckit.docs.md
file.087.verdict=reviewed
file.088.path=.qoder/commands/speckit.feedback.md
file.088.verdict=reviewed
file.089.path=.qoder/commands/speckit.goal.md
file.089.verdict=reviewed
file.090.path=.qoder/commands/speckit.history.md
file.090.verdict=reviewed
file.091.path=.qoder/commands/speckit.implement.md
file.091.verdict=reviewed
file.092.path=.qoder/commands/speckit.improve.md
file.092.verdict=reviewed
file.093.path=.qoder/commands/speckit.instructions.md
file.093.verdict=reviewed
file.094.path=.qoder/commands/speckit.interview.md
file.094.verdict=reviewed
file.095.path=.qoder/commands/speckit.measure.md
file.095.verdict=reviewed
file.096.path=.qoder/commands/speckit.plan.md
file.096.verdict=reviewed
file.097.path=.qoder/commands/speckit.requirements.md
file.097.verdict=reviewed
file.098.path=.qoder/commands/speckit.research.md
file.098.verdict=reviewed
file.099.path=.qoder/commands/speckit.review.md
file.099.verdict=reviewed
file.100.path=.qoder/commands/speckit.sanitize.md
file.100.verdict=reviewed
file.101.path=.qoder/commands/speckit.seal.md
file.101.verdict=reviewed
file.102.path=.qoder/commands/speckit.session.md
file.102.verdict=reviewed
file.103.path=.qoder/commands/speckit.skills.md
file.103.verdict=reviewed
file.104.path=.qoder/commands/speckit.status.md
file.104.verdict=reviewed
file.105.path=.qoder/commands/speckit.tasks.md
file.105.verdict=reviewed
file.106.path=.qoder/commands/speckit.team.md
file.106.verdict=reviewed
file.107.path=.qoder/commands/speckit.todo.md
file.107.verdict=reviewed
file.108.path=.qoder/commands/speckit.tools.md
file.108.verdict=reviewed
file.109.path=.specify/exec-quant/records/20261204T140242947249Z-60308cc6.json
file.109.verdict=reviewed
file.110.path=.specify/features.md
file.110.verdict=reviewed
file.111.path=.specify/features/013-skills-command.md
file.111.verdict=reviewed
file.112.path=.specify/feedback/20261204T140250Z-speckit-implement.md
file.112.verdict=reviewed
file.113.path=.specify/retention/closeout/20261204T140332Z-r20261204T042000Z-121a-implement.md
file.113.verdict=reviewed
file.114.path=.specify/session/20261127T070444Z-run-determination-speckit-implement-r20261127t053750z-109a.md
file.114.verdict=reviewed
file.115.path=.specify/session/20261204T024933Z-run-determination-speckit-implement-r20261202t111000z-120a-i.md
file.115.verdict=reviewed
file.116.path=.specify/session/20261204T140242Z-run-determination-speckit-implement-r20261204t042000z-121a-i.md
file.116.verdict=reviewed
file.117.path=.specify/shared/definitions/framework-map.md
file.117.verdict=reviewed
file.118.path=.specify/shared/definitions/probe-definitions.md
file.118.verdict=reviewed
file.119.path=.specify/shared/definitions/stateful-skill-definitions.md
file.119.verdict=reviewed
file.120.path=.specify/skills/coaching-skills/SKILL.md
file.120.verdict=reviewed
file.121.path=.specify/skills/create-docs/SKILL.md
file.121.verdict=reviewed
file.122.path=.specify/skills/create-pages/SKILL.md
file.122.verdict=reviewed
file.123.path=.specify/skills/create-skills/SKILL.md
file.123.verdict=reviewed
file.124.path=.specify/skills/create-skills/references/creation-playbook.md
file.124.verdict=reviewed
file.125.path=.specify/skills/create-skills/references/skill-anatomy.md
file.125.verdict=reviewed
file.126.path=.specify/skills/create-skills/references/skill-creation-quality-checklist.md
file.126.verdict=reviewed
file.127.path=.specify/skills/database-utils/SKILL.md
file.127.verdict=reviewed
file.128.path=.specify/skills/document-utils/SKILL.md
file.128.verdict=reviewed
file.129.path=.specify/skills/draw-diagram/SKILL.md
file.129.verdict=reviewed
file.130.path=.specify/skills/git-utils/SKILL.md
file.130.verdict=reviewed
file.131.path=.specify/skills/humanize-conclusion/SKILL.md
file.131.verdict=reviewed
file.132.path=.specify/skills/improve-docs/SKILL.md
file.132.verdict=reviewed
file.133.path=.specify/skills/improve-skills/SKILL.md
file.133.verdict=reviewed
file.134.path=.specify/skills/improve-skills/references/skill-quality-checklist.md
file.134.verdict=reviewed
file.135.path=.specify/skills/internal/analyze-artifacts/SKILL.md
file.135.verdict=reviewed
file.136.path=.specify/skills/internal/archive-session/SKILL.md
file.136.verdict=reviewed
file.137.path=.specify/skills/internal/clarify-artifact/SKILL.md
file.137.verdict=reviewed
file.138.path=.specify/skills/internal/code-review/SKILL.md
file.138.verdict=reviewed
file.139.path=.specify/skills/internal/collect-evidence/SKILL.md
file.139.verdict=reviewed
file.140.path=.specify/skills/internal/create-agent/SKILL.md
file.140.verdict=reviewed
file.141.path=.specify/skills/internal/create-checklist/SKILL.md
file.141.verdict=reviewed
file.142.path=.specify/skills/internal/create-plan/SKILL.md
file.142.verdict=reviewed
file.143.path=.specify/skills/internal/create-requirements/SKILL.md
file.143.verdict=reviewed
file.144.path=.specify/skills/internal/create-tasks/SKILL.md
file.144.verdict=reviewed
file.145.path=.specify/skills/internal/create-team/SKILL.md
file.145.verdict=reviewed
file.146.path=.specify/skills/internal/create-tools/SKILL.md
file.146.verdict=reviewed
file.147.path=.specify/skills/internal/debt-audit/SKILL.md
file.147.verdict=reviewed
file.148.path=.specify/skills/internal/decide-batch/SKILL.md
file.148.verdict=reviewed
file.149.path=.specify/skills/internal/derive-architecture/SKILL.md
file.149.verdict=reviewed
file.150.path=.specify/skills/internal/implement-feature/SKILL.md
file.150.verdict=reviewed
file.151.path=.specify/skills/internal/improve-agent/SKILL.md
file.151.verdict=reviewed
file.152.path=.specify/skills/internal/improve-team/SKILL.md
file.152.verdict=reviewed
file.153.path=.specify/skills/internal/improve-tools/SKILL.md
file.153.verdict=reviewed
file.154.path=.specify/skills/internal/manage-agents/SKILL.md
file.154.verdict=reviewed
file.155.path=.specify/skills/internal/manage-constitution/SKILL.md
file.155.verdict=reviewed
file.156.path=.specify/skills/internal/manage-features/SKILL.md
file.156.verdict=reviewed
file.157.path=.specify/skills/internal/manage-feedback/SKILL.md
file.157.verdict=reviewed
file.158.path=.specify/skills/internal/manage-goal/SKILL.md
file.158.verdict=reviewed
file.159.path=.specify/skills/internal/manage-history/SKILL.md
file.159.verdict=reviewed
file.160.path=.specify/skills/internal/manage-instructions/SKILL.md
file.160.verdict=reviewed
file.161.path=.specify/skills/internal/manage-todo/SKILL.md
file.161.verdict=reviewed
file.162.path=.specify/skills/internal/memory-recall/SKILL.md
file.162.verdict=reviewed
file.163.path=.specify/skills/internal/memory-record/SKILL.md
file.163.verdict=reviewed
file.164.path=.specify/skills/internal/research-feature/SKILL.md
file.164.verdict=reviewed
file.165.path=.specify/skills/internal/review-feature-quality/SKILL.md
file.165.verdict=reviewed
file.166.path=.specify/skills/internal/review-sdd-process/SKILL.md
file.166.verdict=reviewed
file.167.path=.specify/skills/internal/run-agent/SKILL.md
file.167.verdict=reviewed
file.168.path=.specify/skills/internal/run-interview/SKILL.md
file.168.verdict=reviewed
file.169.path=.specify/skills/internal/run-skills/SKILL.md
file.169.verdict=reviewed
file.170.path=.specify/skills/internal/run-team/SKILL.md
file.170.verdict=reviewed
file.171.path=.specify/skills/internal/sanitize-materials/SKILL.md
file.171.verdict=reviewed
file.172.path=.specify/skills/internal/seal-artifact/SKILL.md
file.172.verdict=reviewed
file.173.path=.specify/skills/internal/self-improvement/SKILL.md
file.173.verdict=reviewed
file.174.path=.specify/skills/internal/study-kb/SKILL.md
file.174.verdict=reviewed
file.175.path=.specify/skills/internal/summarize-project/SKILL.md
file.175.verdict=reviewed
file.176.path=.specify/skills/internal/view-team/SKILL.md
file.176.verdict=reviewed
file.177.path=.specify/skills/merge-skills/SKILL.md
file.177.verdict=reviewed
file.178.path=.specify/skills/sdd-house-keeping/SKILL.md
file.178.verdict=reviewed
file.179.path=.specify/skills/sdd-loop-driver/SKILL.md
file.179.verdict=reviewed
file.180.path=.specify/skills/sdd-project-setup/SKILL.md
file.180.verdict=reviewed
file.181.path=.specify/skills/ssh-utils/SKILL.md
file.181.verdict=reviewed
file.182.path=.specify/skills/study-code/SKILL.md
file.182.verdict=reviewed
file.183.path=.specify/skills/study-online/SKILL.md
file.183.verdict=reviewed
file.184.path=.specify/specs/121-stateful-skills/baseline-failed.txt
file.184.verdict=reviewed
file.185.path=.specify/specs/121-stateful-skills/contracts/consumer-surfaces.contract.md
file.185.verdict=reviewed
file.186.path=.specify/specs/121-stateful-skills/contracts/notice-carrier.contract.md
file.186.verdict=reviewed
file.187.path=.specify/specs/121-stateful-skills/contracts/owner-page.contract.md
file.187.verdict=reviewed
file.188.path=.specify/specs/121-stateful-skills/data-model.md
file.188.verdict=reviewed
file.189.path=.specify/specs/121-stateful-skills/feature-detail.md
file.189.verdict=reviewed
file.190.path=.specify/specs/121-stateful-skills/notes/plan-edits.md
file.190.verdict=reviewed
file.191.path=.specify/specs/121-stateful-skills/notes/pre-change-measurements.md
file.191.verdict=reviewed
file.192.path=.specify/specs/121-stateful-skills/notes/quickstart-run.md
file.192.verdict=reviewed
file.193.path=.specify/specs/121-stateful-skills/notes/red-first-evidence.md
file.193.verdict=reviewed
file.194.path=.specify/specs/121-stateful-skills/requirements.md
file.194.verdict=reviewed
file.195.path=.specify/specs/121-stateful-skills/tasks.md
file.195.verdict=reviewed
file.196.path=.specify/specs/121-stateful-skills/test-evidence/baseline-full-suite.txt
file.196.verdict=reviewed
file.197.path=.specify/specs/121-stateful-skills/test-evidence/container-baseline-6ad89a0311499ba528d83cae08f91fa7d3e58109.txt
file.197.verdict=reviewed
file.198.path=.specify/specs/121-stateful-skills/test-evidence/current-failed.txt
file.198.verdict=reviewed
file.199.path=.specify/specs/121-stateful-skills/test-evidence/gate-revalidation.txt
file.199.verdict=reviewed
file.200.path=.specify/specs/121-stateful-skills/test-evidence/implement-stage-status.jsonl
file.200.verdict=reviewed
file.201.path=.specify/specs/121-stateful-skills/test-evidence/implement-targeted-failed.txt
file.201.verdict=reviewed
file.202.path=.specify/specs/121-stateful-skills/test-evidence/implement-targeted-run.txt
file.202.verdict=reviewed
file.203.path=.specify/specs/121-stateful-skills/test-evidence/polish-existing-gates.txt
file.203.verdict=reviewed
file.204.path=.specify/specs/121-stateful-skills/test-evidence/post-slim-recheck.txt
file.204.verdict=reviewed
file.205.path=.specify/specs/121-stateful-skills/test-evidence/quickstart-transcript.txt
file.205.verdict=reviewed
file.206.path=.specify/specs/121-stateful-skills/test-evidence/red-first-guard-failed.txt
file.206.verdict=reviewed
file.207.path=.specify/specs/121-stateful-skills/test-evidence/red-first-guard-run.txt
file.207.verdict=reviewed
file.208.path=.specify/specs/121-stateful-skills/test-evidence/sc001-mutation-drill.txt
file.208.verdict=reviewed
file.209.path=.specify/specs/121-stateful-skills/test-evidence/sc005-container-audit.txt
file.209.verdict=reviewed
file.210.path=.specify/specs/121-stateful-skills/test-evidence/scanner-baseline.txt
file.210.verdict=reviewed
file.211.path=.specify/specs/121-stateful-skills/test-evidence/scanner-comparison-t031.txt
file.211.verdict=reviewed
file.212.path=.specify/specs/121-stateful-skills/test-evidence/shape-gate.txt
file.212.verdict=reviewed
file.213.path=.specify/specs/121-stateful-skills/test-evidence/smoke.txt
file.213.verdict=reviewed
file.214.path=.specify/specs/121-stateful-skills/test-evidence/stateful-notice-drill.md
file.214.verdict=reviewed
file.215.path=.specify/specs/121-stateful-skills/test-evidence/us1-green.txt
file.215.verdict=reviewed
file.216.path=.specify/specs/121-stateful-skills/test-evidence/us2-green.txt
file.216.verdict=reviewed
file.217.path=.specify/specs/121-stateful-skills/test-evidence/us2-mirror.txt
file.217.verdict=reviewed
file.218.path=.specify/specs/121-stateful-skills/test-evidence/us3-fanout.txt
file.218.verdict=reviewed
file.219.path=.specify/specs/121-stateful-skills/test-evidence/us3-green.attempt1-failed.txt
file.219.verdict=reviewed
file.220.path=.specify/specs/121-stateful-skills/test-evidence/us3-green.txt
file.220.verdict=reviewed
file.221.path=.specify/specs/121-stateful-skills/test-evidence/us4-fanout.txt
file.221.verdict=reviewed
file.222.path=.specify/specs/121-stateful-skills/test-evidence/us4-fresh-init.txt
file.222.verdict=reviewed
file.223.path=.specify/specs/121-stateful-skills/test-evidence/us4-surfaces.attempt1-failed.txt
file.223.verdict=reviewed
file.224.path=.specify/specs/121-stateful-skills/test-evidence/us4-surfaces.txt
file.224.verdict=reviewed
file.225.path=.specify/specs/121-stateful-skills/test-evidence/verification-input.md
file.225.verdict=reviewed
file.226.path=.specify/specs/121-stateful-skills/verification.md
file.226.verdict=reviewed
file.227.path=.specify/templates/skills-template.md
file.227.verdict=reviewed
file.228.path=shared/definitions/framework-map.md
file.228.verdict=reviewed
file.229.path=shared/definitions/probe-definitions.md
file.229.verdict=reviewed
file.230.path=shared/definitions/stateful-skill-definitions.md
file.230.verdict=reviewed
file.231.path=skills/external/coaching-skills/SKILL.md
file.231.verdict=reviewed
file.232.path=skills/external/create-docs/SKILL.md
file.232.verdict=reviewed
file.233.path=skills/external/create-pages/SKILL.md
file.233.verdict=reviewed
file.234.path=skills/external/create-skills/SKILL.md
file.234.verdict=reviewed
file.235.path=skills/external/create-skills/references/creation-playbook.md
file.235.verdict=reviewed
file.236.path=skills/external/create-skills/references/skill-anatomy.md
file.236.verdict=reviewed
file.237.path=skills/external/create-skills/references/skill-creation-quality-checklist.md
file.237.verdict=reviewed
file.238.path=skills/external/database-utils/SKILL.md
file.238.verdict=reviewed
file.239.path=skills/external/document-utils/SKILL.md
file.239.verdict=reviewed
file.240.path=skills/external/draw-diagram/SKILL.md
file.240.verdict=reviewed
file.241.path=skills/external/git-utils/SKILL.md
file.241.verdict=reviewed
file.242.path=skills/external/humanize-conclusion/SKILL.md
file.242.verdict=reviewed
file.243.path=skills/external/improve-docs/SKILL.md
file.243.verdict=reviewed
file.244.path=skills/external/improve-skills/SKILL.md
file.244.verdict=reviewed
file.245.path=skills/external/improve-skills/references/skill-quality-checklist.md
file.245.verdict=reviewed
file.246.path=skills/external/merge-skills/SKILL.md
file.246.verdict=reviewed
file.247.path=skills/external/sdd-house-keeping/SKILL.md
file.247.verdict=reviewed
file.248.path=skills/external/sdd-loop-driver/SKILL.md
file.248.verdict=reviewed
file.249.path=skills/external/sdd-project-setup/SKILL.md
file.249.verdict=reviewed
file.250.path=skills/external/ssh-utils/SKILL.md
file.250.verdict=reviewed
file.251.path=skills/external/study-code/SKILL.md
file.251.verdict=reviewed
file.252.path=skills/external/study-online/SKILL.md
file.252.verdict=reviewed
file.253.path=skills/internal/analyze-artifacts/SKILL.md
file.253.verdict=reviewed
file.254.path=skills/internal/archive-session/SKILL.md
file.254.verdict=reviewed
file.255.path=skills/internal/clarify-artifact/SKILL.md
file.255.verdict=reviewed
file.256.path=skills/internal/code-review/SKILL.md
file.256.verdict=reviewed
file.257.path=skills/internal/collect-evidence/SKILL.md
file.257.verdict=reviewed
file.258.path=skills/internal/create-agent/SKILL.md
file.258.verdict=reviewed
file.259.path=skills/internal/create-checklist/SKILL.md
file.259.verdict=reviewed
file.260.path=skills/internal/create-plan/SKILL.md
file.260.verdict=reviewed
file.261.path=skills/internal/create-requirements/SKILL.md
file.261.verdict=reviewed
file.262.path=skills/internal/create-tasks/SKILL.md
file.262.verdict=reviewed
file.263.path=skills/internal/create-team/SKILL.md
file.263.verdict=reviewed
file.264.path=skills/internal/create-tools/SKILL.md
file.264.verdict=reviewed
file.265.path=skills/internal/debt-audit/SKILL.md
file.265.verdict=reviewed
file.266.path=skills/internal/decide-batch/SKILL.md
file.266.verdict=reviewed
file.267.path=skills/internal/derive-architecture/SKILL.md
file.267.verdict=reviewed
file.268.path=skills/internal/implement-feature/SKILL.md
file.268.verdict=reviewed
file.269.path=skills/internal/improve-agent/SKILL.md
file.269.verdict=reviewed
file.270.path=skills/internal/improve-team/SKILL.md
file.270.verdict=reviewed
file.271.path=skills/internal/improve-tools/SKILL.md
file.271.verdict=reviewed
file.272.path=skills/internal/manage-agents/SKILL.md
file.272.verdict=reviewed
file.273.path=skills/internal/manage-constitution/SKILL.md
file.273.verdict=reviewed
file.274.path=skills/internal/manage-features/SKILL.md
file.274.verdict=reviewed
file.275.path=skills/internal/manage-feedback/SKILL.md
file.275.verdict=reviewed
file.276.path=skills/internal/manage-goal/SKILL.md
file.276.verdict=reviewed
file.277.path=skills/internal/manage-history/SKILL.md
file.277.verdict=reviewed
file.278.path=skills/internal/manage-instructions/SKILL.md
file.278.verdict=reviewed
file.279.path=skills/internal/manage-todo/SKILL.md
file.279.verdict=reviewed
file.280.path=skills/internal/memory-recall/SKILL.md
file.280.verdict=reviewed
file.281.path=skills/internal/memory-record/SKILL.md
file.281.verdict=reviewed
file.282.path=skills/internal/research-feature/SKILL.md
file.282.verdict=reviewed
file.283.path=skills/internal/review-feature-quality/SKILL.md
file.283.verdict=reviewed
file.284.path=skills/internal/review-sdd-process/SKILL.md
file.284.verdict=reviewed
file.285.path=skills/internal/run-agent/SKILL.md
file.285.verdict=reviewed
file.286.path=skills/internal/run-interview/SKILL.md
file.286.verdict=reviewed
file.287.path=skills/internal/run-skills/SKILL.md
file.287.verdict=reviewed
file.288.path=skills/internal/run-team/SKILL.md
file.288.verdict=reviewed
file.289.path=skills/internal/sanitize-materials/SKILL.md
file.289.verdict=reviewed
file.290.path=skills/internal/seal-artifact/SKILL.md
file.290.verdict=reviewed
file.291.path=skills/internal/self-improvement/SKILL.md
file.291.verdict=reviewed
file.292.path=skills/internal/study-kb/SKILL.md
file.292.verdict=reviewed
file.293.path=skills/internal/summarize-project/SKILL.md
file.293.verdict=reviewed
file.294.path=skills/internal/view-team/SKILL.md
file.294.verdict=reviewed
file.295.path=templates/commands/analyze.md
file.295.verdict=reviewed
file.296.path=templates/commands/anchor.md
file.296.verdict=reviewed
file.297.path=templates/commands/checklist.md
file.297.verdict=reviewed
file.298.path=templates/commands/clarify.md
file.298.verdict=reviewed
file.299.path=templates/commands/derive.md
file.299.verdict=reviewed
file.300.path=templates/commands/docs.md
file.300.verdict=reviewed
file.301.path=templates/commands/feedback.md
file.301.verdict=reviewed
file.302.path=templates/commands/goal.md
file.302.verdict=reviewed
file.303.path=templates/commands/history.md
file.303.verdict=reviewed
file.304.path=templates/commands/implement.md
file.304.verdict=reviewed
file.305.path=templates/commands/improve.md
file.305.verdict=reviewed
file.306.path=templates/commands/instructions.md
file.306.verdict=reviewed
file.307.path=templates/commands/interview.md
file.307.verdict=reviewed
file.308.path=templates/commands/measure.md
file.308.verdict=reviewed
file.309.path=templates/commands/plan.md
file.309.verdict=reviewed
file.310.path=templates/commands/requirements.md
file.310.verdict=reviewed
file.311.path=templates/commands/research.md
file.311.verdict=reviewed
file.312.path=templates/commands/review.md
file.312.verdict=reviewed
file.313.path=templates/commands/sanitize.md
file.313.verdict=reviewed
file.314.path=templates/commands/seal.md
file.314.verdict=reviewed
file.315.path=templates/commands/session.md
file.315.verdict=reviewed
file.316.path=templates/commands/skills.md
file.316.verdict=reviewed
file.317.path=templates/commands/status.md
file.317.verdict=reviewed
file.318.path=templates/commands/tasks.md
file.318.verdict=reviewed
file.319.path=templates/commands/team.md
file.319.verdict=reviewed
file.320.path=templates/commands/todo.md
file.320.verdict=reviewed
file.321.path=templates/commands/tools.md
file.321.verdict=reviewed
file.322.path=templates/skills-template.md
file.322.verdict=reviewed
file.323.path=tests/contract/test_review_feedback_boundary.py
file.323.verdict=reviewed
file.324.path=tests/contract/test_stage_class_wiring.py
file.324.verdict=reviewed
file.325.path=tests/contract/test_stateful_skill_attribute.py
file.325.verdict=reviewed
file.326.path=tests/contract/test_stateful_skill_definition.py
file.326.verdict=reviewed
file.327.path=tests/contract/test_stateful_skill_notice.py
file.327.verdict=reviewed
file.328.path=tests/contract/test_stateful_skill_surfaces.py
file.328.verdict=reviewed
file.329.path=tests/contract/test_team_view_degradation_contract.py
file.329.verdict=reviewed
file.330.path=tests/contract/test_wrap_up_line_budget.py
file.330.verdict=reviewed
file.331.path=tests/fixtures/stateful-skills/stateful-skill/SKILL.md
file.331.verdict=reviewed
file.332.path=tests/fixtures/stateful-skills/stateless-skill/SKILL.md
file.332.verdict=reviewed
file.333.path=tests/integration/test_stateful_skill_fresh_init.py
file.333.verdict=reviewed
<!-- coverage-receipt:end -->
