# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `113-surface-interface-classification` |
| **基准** | `560efa11bde1e596d07a7d522feb304121a809ab` (`560efa11b`) |
| **目标** | `f9cb641061431daabe5afd2ecd14083aba3286e8` (`f9cb64106`) |
| **基准来源** | `feature-first-commit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-11-28T05:07:28Z` |

## 变更概览

```
 .claude/commands/speckit.agents.md                 |    9 +-
 .claude/commands/speckit.analyze.md                |    9 +-
 .claude/commands/speckit.anchor.md                 |    9 +-
 .claude/commands/speckit.checklist.md              |    9 +-
 .claude/commands/speckit.clarify.md                |    9 +-
 .claude/commands/speckit.constitution.md           |    9 +-
 .claude/commands/speckit.decide.md                 |    9 +-
 .claude/commands/speckit.derive.md                 |    9 +-
 .claude/commands/speckit.docs.md                   |    9 +-
 .claude/commands/speckit.feature.md                |    9 +-
 .claude/commands/speckit.feedback.md               |    9 +-
 .claude/commands/speckit.goal.md                   |    9 +-
 .claude/commands/speckit.history.md                |    9 +-
 .claude/commands/speckit.humanize.md               |    9 +-
 .claude/commands/speckit.implement.md              |    9 +-
 .claude/commands/speckit.improve.md                |    9 +-
 .claude/commands/speckit.instructions.md           |    9 +-
 .claude/commands/speckit.interview.md              |    9 +-
 .claude/commands/speckit.measure.md                |    9 +-
 .claude/commands/speckit.migrate.md                |    9 +-
 .claude/commands/speckit.plan.md                   |    9 +-
 .claude/commands/speckit.requirements.md           |    9 +-
 .claude/commands/speckit.research.md               |    9 +-
 .claude/commands/speckit.review.md                 |    9 +-
 .claude/commands/speckit.sanitize.md               |    9 +-
 .claude/commands/speckit.seal.md                   |    9 +-
 .claude/commands/speckit.session.md                |    9 +-
 .claude/commands/speckit.skills.md                 |   22 +-
 .claude/commands/speckit.status.md                 |    9 +-
 .claude/commands/speckit.tasks.md                  |    9 +-
 .claude/commands/speckit.team.md                   |    9 +-
 .claude/commands/speckit.todo.md                   |    9 +-
 .claude/commands/speckit.tools.md                  |    9 +-
 .github/prompts/speckit.agents.prompt.md           |    9 +-
 .github/prompts/speckit.analyze.prompt.md          |    9 +-
 .github/prompts/speckit.anchor.prompt.md           |    9 +-
 .github/prompts/speckit.checklist.prompt.md        |    9 +-
 .github/prompts/speckit.clarify.prompt.md          |    9 +-
 .github/prompts/speckit.constitution.prompt.md     |    9 +-
 .github/prompts/speckit.decide.prompt.md           |    9 +-
 .github/prompts/speckit.derive.prompt.md           |    9 +-
 .github/prompts/speckit.docs.prompt.md             |    9 +-
 .github/prompts/speckit.feature.prompt.md          |    9 +-
 .github/prompts/speckit.feedback.prompt.md         |    9 +-
 .github/prompts/speckit.goal.prompt.md             |    9 +-
 .github/prompts/speckit.history.prompt.md          |    9 +-
 .github/prompts/speckit.humanize.prompt.md         |    9 +-
 .github/prompts/speckit.implement.prompt.md        |    9 +-
 .github/prompts/speckit.improve.prompt.md          |    9 +-
 .github/prompts/speckit.instructions.prompt.md     |    9 +-
 .github/prompts/speckit.interview.prompt.md        |    9 +-
 .github/prompts/speckit.measure.prompt.md          |    9 +-
 .github/prompts/speckit.migrate.prompt.md          |    9 +-
 .github/prompts/speckit.plan.prompt.md             |    9 +-
 .github/prompts/speckit.requirements.prompt.md     |    9 +-
 .github/prompts/speckit.research.prompt.md         |    9 +-
 .github/prompts/speckit.review.prompt.md           |    9 +-
 .github/prompts/speckit.sanitize.prompt.md         |    9 +-
 .github/prompts/speckit.seal.prompt.md             |    9 +-
 .github/prompts/speckit.session.prompt.md          |    9 +-
 .github/prompts/speckit.skills.prompt.md           |   22 +-
 .github/prompts/speckit.status.prompt.md           |    9 +-
 .github/prompts/speckit.tasks.prompt.md            |    9 +-
 .github/prompts/speckit.team.prompt.md             |    9 +-
 .github/prompts/speckit.todo.prompt.md             |    9 +-
 .github/prompts/speckit.tools.prompt.md            |    9 +-
 .opencode/command/speckit.agents.md                |    9 +-
 .opencode/command/speckit.analyze.md               |    9 +-
 .opencode/command/speckit.anchor.md                |    9 +-
 .opencode/command/speckit.checklist.md             |    9 +-
 .opencode/command/speckit.clarify.md               |    9 +-
 .opencode/command/speckit.constitution.md          |    9 +-
 .opencode/command/speckit.decide.md                |    9 +-
 .opencode/command/speckit.derive.md                |    9 +-
 .opencode/command/speckit.docs.md                  |    9 +-
 .opencode/command/speckit.feature.md               |    9 +-
 .opencode/command/speckit.feedback.md              |    9 +-
 .opencode/command/speckit.goal.md                  |    9 +-
 .opencode/command/speckit.history.md               |    9 +-
 .opencode/command/speckit.humanize.md              |    9 +-
 .opencode/command/speckit.implement.md             |    9 +-
 .opencode/command/speckit.improve.md               |    9 +-
 .opencode/command/speckit.instructions.md          |    9 +-
 .opencode/command/speckit.interview.md             |    9 +-
 .opencode/command/speckit.measure.md               |    9 +-
 .opencode/command/speckit.migrate.md               |    9 +-
 .opencode/command/speckit.plan.md                  |    9 +-
 .opencode/command/speckit.requirements.md          |    9 +-
 .opencode/command/speckit.research.md              |    9 +-
 .opencode/command/speckit.review.md                |    9 +-
 .opencode/command/speckit.sanitize.md              |    9 +-
 .opencode/command/speckit.seal.md                  |    9 +-
 .opencode/command/speckit.session.md               |    9 +-
 .opencode/command/speckit.skills.md                |   22 +-
 .opencode/command/speckit.status.md                |    9 +-
 .opencode/command/speckit.tasks.md                 |    9 +-
 .opencode/command/speckit.team.md                  |    9 +-
 .opencode/command/speckit.todo.md                  |    9 +-
 .opencode/command/speckit.tools.md                 |    9 +-
 .qoder/commands/speckit.agents.md                  |    9 +-
 .qoder/commands/speckit.analyze.md                 |    9 +-
 .qoder/commands/speckit.anchor.md                  |    9 +-
 .qoder/commands/speckit.checklist.md               |    9 +-
 .qoder/commands/speckit.clarify.md                 |    9 +-
 .qoder/commands/speckit.constitution.md            |    9 +-
 .qoder/commands/speckit.decide.md                  |    9 +-
 .qoder/commands/speckit.derive.md                  |    9 +-
 .qoder/commands/speckit.docs.md                    |    9 +-
 .qoder/commands/speckit.feature.md                 |    9 +-
 .qoder/commands/speckit.feedback.md                |    9 +-
 .qoder/commands/speckit.goal.md                    |    9 +-
 .qoder/commands/speckit.history.md                 |    9 +-
 .qoder/commands/speckit.humanize.md                |    9 +-
 .qoder/commands/speckit.implement.md               |    9 +-
 .qoder/commands/speckit.improve.md                 |    9 +-
 .qoder/commands/speckit.instructions.md            |    9 +-
 .qoder/commands/speckit.interview.md               |    9 +-
 .qoder/commands/speckit.measure.md                 |    9 +-
 .qoder/commands/speckit.migrate.md                 |    9 +-
 .qoder/commands/speckit.plan.md                    |    9 +-
 .qoder/commands/speckit.requirements.md            |    9 +-
 .qoder/commands/speckit.research.md                |    9 +-
 .qoder/commands/speckit.review.md                  |    9 +-
 .qoder/commands/speckit.sanitize.md                |    9 +-
 .qoder/commands/speckit.seal.md                    |    9 +-
 .qoder/commands/speckit.session.md                 |    9 +-
 .qoder/commands/speckit.skills.md                  |   22 +-
 .qoder/commands/speckit.status.md                  |    9 +-
 .qoder/commands/speckit.tasks.md                   |    9 +-
 .qoder/commands/speckit.team.md                    |    9 +-
 .qoder/commands/speckit.todo.md                    |    9 +-
 .qoder/commands/speckit.tools.md                   |    9 +-
 .specify/constitution.md                           |   44 +-
 .../records/20261128T011348562635Z-b0b67f27.json   |    1 +
 .../records/20261128T012647080894Z-4cd05cd5.json   |    1 +
 .../records/20261128T015945183795Z-d2c53e7f.json   |    1 +
 .../records/20261128T021420372602Z-233c9a85.json   |    1 +
 .../records/20261128T022828424738Z-cf00df14.json   |    1 +
 .../records/20261128T024349106943Z-25103ec7.json   |    1 +
 .../records/20261128T031452636017Z-7703197c.json   |    1 +
 .../records/20261128T032913567778Z-a21d0395.json   |    1 +
 .../records/20261128T040358153068Z-bbf74025.json   |    1 +
 .../records/20261128T045208456644Z-3485c4a9.json   |    1 +
 .../records/20261128T045208748102Z-46d6fa46.json   |    1 +
 .../records/20261128T045209036183Z-90cee080.json   |    1 +
 .../records/20261128T045209330093Z-2e1a3458.json   |    1 +
 .specify/features.md                               |    5 +-
 .../113-surface-interface-classification.md        |  137 +
 .../20261128T011352Z-skill-create-requirements.md  |   21 +
 .../20261128T012654Z-skill-clarify-artifact.md     |   24 +
 .specify/feedback/20261128T015952Z-speckit-plan.md |   21 +
 .../feedback/20261128T021420Z-speckit-tasks.md     |   21 +
 .../feedback/20261128T022831Z-speckit-checklist.md |   21 +
 .../feedback/20261128T024359Z-speckit-analyze.md   |   21 +
 .../feedback/20261128T031503Z-speckit-analyze.md   |   21 +
 .../feedback/20261128T032913Z-speckit-analyze.md   |   21 +
 .../feedback/20261128T040358Z-speckit-implement.md |   21 +
 .../20261128T045215Z-skill-review-sdd-process.md   |   23 +
 .../feedback/20261128T045215Z-speckit-review.md    |   23 +
 .../feedback/20261128T045220Z-skill-code-review.md |   23 +
 ...0261128T045220Z-skill-review-feature-quality.md |   23 +
 .specify/glossary.md                               |    2 +-
 .specify/instructions.md                           |    4 +
 .specify/register.md                               |   13 +
 ...261128T012715Z-r20261128T012448Z-113-clarify.md |   30 +
 .../20261128T020017Z-r20261128T014100Z-113-plan.md |   32 +
 ...1128T022904Z-r20261128T022821Z-113-checklist.md |   35 +
 ...0261128T045600Z-r20261128T045100Z-113-review.md |   55 +
 .specify/scripts/bash/generate-instructions.sh     |   14 +-
 .specify/scripts/python/script-interface-check.py  |   38 +-
 .specify/scripts/python/script_interface_cli.py    |   12 +-
 .specify/scripts/python/surface-interface-check.py |  579 ++
 ...n-skill-review-sdd-process-r20261116t075500z.md |   10 +-
 ...ion-skill-code-review-r20261124t024654z-7c3e.md |   10 +-
 ...n-skill-review-feature-quality-r20261124t024.md |   10 +-
 ...n-speckit-implement-r20261127t053750z-109a-p.md |   10 +-
 ...n-skill-clarify-artifact-r20261127t070000z-1.md |   10 +-
 ...mination-speckit-plan-r20261127t071500z-111a.md |   10 +-
 ...n-speckit-implement-r20261127t053750z-109a-p.md |   10 +-
 ...ion-speckit-implement-r20261127t071500z-111a.md |   10 +-
 ...mination-speckit-plan-r20261127t081500z-112a.md |   10 +-
 ...ion-skill-code-review-r20261127t071500z-111a.md |   10 +-
 ...n-skill-review-feature-quality-r20261127t071.md |   10 +-
 ...n-skill-review-sdd-process-r20261127t071500z.md |   10 +-
 ...ion-speckit-checklist-r20261127t081500z-112a.md |   10 +-
 ...ion-speckit-implement-r20261127t081500z-112a.md |   10 +-
 ...nation-speckit-review-r20261127t070000z-110a.md |   10 +-
 ...nation-speckit-review-r20261127t081500z-112a.md |   10 +-
 ...n-skill-create-requirements-113-requirements.md |  200 +
 ...n-skill-clarify-artifact-r20261128t012448z-1.md |  224 +
 ...tion-speckit-plan-r20261128t014100z-113-plan.md |  203 +
 ...on-speckit-tasks-r20261128t021357z-113-tasks.md |  202 +
 ...n-speckit-checklist-r20261128t022821z-113-ch.md |  207 +
 ...n-speckit-analyze-r20261128t024345z-113-anal.md |  205 +
 ...n-speckit-analyze-r20261128t031425z-113-anal.md |  202 +
 ...n-speckit-analyze-r20261128t032902z-113-anal.md |  190 +
 ...n-speckit-implement-r20261128t040300z-113-im.md |  218 +
 ...n-speckit-review-r20261128t045100z-113-revie.md |  196 +
 ...n-skill-code-review-r20261128t045100z-113-re.md |  201 +
 ...n-skill-review-feature-quality-r20261128t045.md |  201 +
 ...n-skill-review-sdd-process-r20261128t045100z.md |  201 +
 .specify/shared/definitions/framework-map.md       |    1 +
 .../definitions/script-interface-definitions.md    |   17 +-
 .../definitions/surface-interface-definitions.md   |  205 +
 .specify/skills.md                                 |    2 +
 .specify/skills/coaching-skills/SKILL.md           |    5 +
 .specify/skills/create-docs/SKILL.md               |    5 +
 .specify/skills/create-pages/SKILL.md              |    5 +
 .specify/skills/create-skills/SKILL.md             |   17 +
 .specify/skills/database-utils/SKILL.md            |    5 +
 .specify/skills/document-utils/SKILL.md            |    5 +
 .specify/skills/draw-diagram/SKILL.md              |    5 +
 .specify/skills/git-utils/SKILL.md                 |    5 +
 .specify/skills/humanize-conclusion/SKILL.md       |    8 +-
 .../humanize-conclusion/references/report-shape.md |    2 +-
 .../humanize-conclusion/references/run-mode.md     |   28 +-
 .specify/skills/improve-docs/SKILL.md              |    5 +
 .specify/skills/improve-skills/SKILL.md            |    5 +
 .../skills/internal/analyze-artifacts/SKILL.md     |    7 +
 .specify/skills/internal/archive-session/SKILL.md  |    7 +
 .specify/skills/internal/clarify-artifact/SKILL.md |    7 +
 .specify/skills/internal/code-review/SKILL.md      |    7 +
 .specify/skills/internal/collect-evidence/SKILL.md |    7 +
 .specify/skills/internal/create-agent/SKILL.md     |    7 +
 .specify/skills/internal/create-checklist/SKILL.md |    7 +
 .specify/skills/internal/create-plan/SKILL.md      |    7 +
 .../skills/internal/create-requirements/SKILL.md   |    7 +
 .specify/skills/internal/create-tasks/SKILL.md     |    7 +
 .specify/skills/internal/create-team/SKILL.md      |    7 +
 .specify/skills/internal/create-tools/SKILL.md     |    7 +
 .specify/skills/internal/debt-audit/SKILL.md       |    7 +
 .specify/skills/internal/decide-batch/SKILL.md     |    7 +
 .../skills/internal/derive-architecture/SKILL.md   |    7 +
 .../skills/internal/implement-feature/SKILL.md     |    7 +
 .specify/skills/internal/improve-agent/SKILL.md    |    7 +
 .specify/skills/internal/improve-team/SKILL.md     |    7 +
 .specify/skills/internal/improve-tools/SKILL.md    |    7 +
 .specify/skills/internal/manage-agents/SKILL.md    |    7 +
 .specify/skills/internal/manage-anchor/SKILL.md    |    7 +
 .../skills/internal/manage-constitution/SKILL.md   |   20 +
 .specify/skills/internal/manage-features/SKILL.md  |    7 +
 .specify/skills/internal/manage-feedback/SKILL.md  |    7 +
 .specify/skills/internal/manage-goal/SKILL.md      |    7 +
 .specify/skills/internal/manage-history/SKILL.md   |    7 +
 .../skills/internal/manage-instructions/SKILL.md   |    7 +
 .specify/skills/internal/manage-todo/SKILL.md      |    7 +
 .specify/skills/internal/memory-recall/SKILL.md    |    7 +
 .specify/skills/internal/memory-record/SKILL.md    |    7 +
 .specify/skills/internal/research-feature/SKILL.md |    7 +
 .../internal/review-feature-quality/SKILL.md       |    7 +
 .../skills/internal/review-sdd-process/SKILL.md    |    7 +
 .specify/skills/internal/run-agent/SKILL.md        |    7 +
 .specify/skills/internal/run-interview/SKILL.md    |    7 +
 .specify/skills/internal/run-skills/SKILL.md       |    8 +
 .specify/skills/internal/run-team/SKILL.md         |    7 +
 .../skills/internal/sanitize-materials/SKILL.md    |    7 +
 .specify/skills/internal/seal-artifact/SKILL.md    |    7 +
 .specify/skills/internal/self-improvement/SKILL.md |    7 +
 .specify/skills/internal/study-kb/SKILL.md         |    7 +
 .../skills/internal/summarize-project/SKILL.md     |    7 +
 .specify/skills/internal/view-team/SKILL.md        |    7 +
 .specify/skills/merge-skills/SKILL.md              |    5 +
 .specify/skills/sdd-house-keeping/SKILL.md         |    5 +
 .specify/skills/sdd-loop-driver/SKILL.md           |    5 +
 .specify/skills/sdd-project-setup/SKILL.md         |    5 +
 .specify/skills/ssh-utils/SKILL.md                 |    5 +
 .specify/skills/study-code/SKILL.md                |    5 +
 .specify/skills/study-online/SKILL.md              |    5 +
 .../checklists/requirements.md                     |   46 +
 .../checklists/surface-interface-2026-11-28.md     |   74 +
 .../code-review.md                                 | 2299 +++++++
 .../contracts/human-facing-response.contract.md    |   45 +
 .../contracts/machine-facing-contract.contract.md  |   41 +
 .../contracts/marker-migration.contract.md         |   37 +
 .../contracts/rollout-zero-regression.contract.md  |   41 +
 .../contracts/surface-classification.contract.md   |   45 +
 .../surface-interface-checker.contract.md          |   41 +
 .../coverage-baseline.txt                          |  789 +++
 .../data-model.md                                  |  226 +
 .../feature-ref.md                                 |  100 +
 .../notes/pre-change-measurements.md               |   29 +
 .../notes/quickstart-run.md                        |  140 +
 .../notes/red-first-evidence.md                    |   79 +
 .../113-surface-interface-classification/plan.md   |  207 +
 .../quickstart.md                                  |  173 +
 .../requirements.md                                |  211 +
 .../research.md                                    |  164 +
 .../113-surface-interface-classification/review.md |  464 ++
 .../113-surface-interface-classification/tasks.md  |  417 ++
 .../test-evidence/analyze-report-20261128.md       |  219 +
 .../test-evidence/analyze2-report-20261128.md      |  194 +
 .../test-evidence/analyze3-report-20261128.md      |  187 +
 .../test-evidence/checklist-exec-quant.txt         |    1 +
 .../test-evidence/checklist-feedback-record.txt    |    9 +
 .../test-evidence/checklist-run-determination.txt  |    9 +
 .../test-evidence/checklist-stage-2026-11-28.md    |   88 +
 .../test-evidence/clarify-pre-analyze.txt          |    2 +
 .../test-evidence/clarify-validator.txt            |   10 +
 .../test-evidence/decomposition-tasks.txt          |    1 +
 .../test-evidence/foundational-green.txt           |   83 +
 .../test-evidence/full-baseline-clean-names.txt    |  229 +
 .../test-evidence/full-final-names.txt             |  220 +
 .../test-evidence/full-suite-final.txt             | 7167 +++++++++++++++++++
 .../test-evidence/full-suite-repair-rerun.txt      |   63 +
 .../test-evidence/full-suite-repair.txt            | 7253 ++++++++++++++++++++
 .../test-evidence/machine-contract-diff.txt        |   81 +
 .../test-evidence/plan-audit.md                    |   47 +
 .../test-evidence/plan-baseline-copies.txt         |    2 +
 .../test-evidence/plan-baseline-flowclass.txt      |    3 +
 .../test-evidence/plan-baseline-mirrors.txt        |   14 +
 .../test-evidence/plan-equivalence.txt             |    3 +
 .../test-evidence/plan-exec-quant.txt              |    1 +
 .../test-evidence/plan-feedback-record.txt         |    9 +
 .../test-evidence/plan-integrity.txt               |   14 +
 .../plan-pre-analyze-requirements.txt              |    3 +
 .../test-evidence/plan-requirements-validator.txt  |   11 +
 .../test-evidence/plan-run-determination.txt       |    9 +
 .../test-evidence/plan-stage-2026-11-28.md         |   81 +
 .../test-evidence/plan-tensions.txt                |   12 +
 .../test-evidence/plan-tests-collect.txt           |    9 +
 .../test-evidence/pre-analyze-plan.json            |  353 +
 .../test-evidence/pre-analyze-plan.txt             |    3 +
 .../test-evidence/pre-analyze-requirements.json    |    1 +
 .../test-evidence/pre-analyze-requirements.txt     |    1 +
 .../test-evidence/pre-analyze-tasks.json           |  696 ++
 .../test-evidence/pre-analyze-tasks.txt            |    2 +
 .../test-evidence/regression.txt                   |  152 +
 .../test-evidence/repair-1-20261128.md             |   51 +
 .../test-evidence/repair-1-pre-analyze-plan.txt    |    2 +
 .../test-evidence/repair-1-pre-analyze-tasks.txt   |    2 +
 .../repair-1-requirements-validator.txt            |   10 +
 .../test-evidence/repair-1-tasks-validator.txt     |    1 +
 .../test-evidence/repair-2-pre-analyze-plan.txt    |    3 +
 .../test-evidence/repair-2-pre-analyze-tasks.txt   |    3 +
 .../test-evidence/repair-2-recheck-20261128.md     |   35 +
 .../repair-2-requirements-validator.txt            |   11 +
 .../test-evidence/repair-2-tasks-validator.txt     |    2 +
 .../test-evidence/repair-3-20261128.md             |   42 +
 .../test-evidence/repair-3-pre-analyze-plan.txt    |    2 +
 .../test-evidence/repair-3-pre-analyze-tasks.txt   |    2 +
 .../repair-3-requirements-validator.txt            |   10 +
 .../test-evidence/repair-3-tasks-validator.txt     |    1 +
 .../test-evidence/repair-closeout-check.txt        |   11 +
 .../test-evidence/repair-closeout-confirm.txt      |   10 +
 .../test-evidence/repair-validate-tasks.txt        |    5 +
 .../test-evidence/requirements-validator.txt       |   10 +
 .../test-evidence/review-arc-entry-state.txt       |   11 +
 .../test-evidence/review-arc-first-block.txt       |   62 +
 .../test-evidence/review-arc.json                  |   38 +
 .../test-evidence/review-checker.txt               |    8 +
 .../review-regression-baseline-names.txt           |   10 +
 .../test-evidence/review-regression-diff.txt       |   10 +
 .../review-regression-failed-names.txt             |    9 +
 .../test-evidence/review-regression.txt            |  214 +
 .../test-evidence/review-repair-20261128.md        |  101 +
 .../test-evidence/review-sc004-pair.txt            |   10 +
 .../test-evidence/review-smoke.txt                 |   10 +
 .../test-evidence/review-validators.txt            |   18 +
 .../test-evidence/rollout-B0.md                    |  111 +
 .../test-evidence/rollout-B1-classification.txt    |  744 ++
 .../test-evidence/rollout-B1-inventory.txt         |  737 ++
 .../test-evidence/rollout-B1.md                    |   43 +
 .../test-evidence/rollout-B2.md                    |   46 +
 .../test-evidence/rollout-B3.md                    |   42 +
 .../test-evidence/rollout-B4.md                    |   59 +
 .../test-evidence/rollout-final.txt                |   23 +
 .../scan-confirmation-gates-baseline.txt           |    5 +
 .../test-evidence/tasks-exec-quant.txt             |    1 +
 .../test-evidence/tasks-feedback-record.txt        |    9 +
 .../test-evidence/tasks-run-determination.txt      |    8 +
 .../test-evidence/tasks-stage-2026-11-28.md        |   89 +
 .../test-evidence/tasks-validator.txt              |    1 +
 .../test-evidence/us1-green.txt                    |   87 +
 .../test-evidence/us3-green.txt                    |   77 +
 .../test-evidence/us4-green.txt                    |   65 +
 .../test-evidence/verification-input.md            |   53 +
 .../test-evidence/workspace-plan-check.txt         |    1 +
 .../test-evidence/workspace-plan.json              |  318 +
 .../test-evidence/workspace-tasks.json             |  318 +
 .../verification.md                                |   79 +
 .specify/templates/constitution-template.md        |   24 +
 .specify/templates/instructions-template.md        |    4 +
 .specify/templates/skills-template.md              |    5 +
 .specify/templates/skills.md                       |    2 +
 docs/concepts/surface-interface.md                 |   39 +
 docs/reference/commands/agents.md                  |    2 +
 docs/reference/commands/analyze.md                 |    2 +
 docs/reference/commands/anchor.md                  |    2 +
 docs/reference/commands/checklist.md               |    2 +
 docs/reference/commands/clarify.md                 |    2 +
 docs/reference/commands/constitution.md            |    2 +
 docs/reference/commands/decide.md                  |    2 +
 docs/reference/commands/derive.md                  |    2 +
 docs/reference/commands/docs.md                    |    2 +
 docs/reference/commands/feature.md                 |    2 +
 docs/reference/commands/feedback.md                |    2 +
 docs/reference/commands/goal.md                    |    2 +
 docs/reference/commands/history.md                 |    2 +
 docs/reference/commands/humanize.md                |    4 +-
 docs/reference/commands/implement.md               |    2 +
 docs/reference/commands/improve.md                 |    2 +
 docs/reference/commands/instructions.md            |    2 +
 docs/reference/commands/interview.md               |    2 +
 docs/reference/commands/migrate.md                 |    2 +
 docs/reference/commands/plan.md                    |    2 +
 docs/reference/commands/requirements.md            |    2 +
 docs/reference/commands/research.md                |    2 +
 docs/reference/commands/review.md                  |    2 +
 docs/reference/commands/sanitize.md                |    2 +
 docs/reference/commands/seal.md                    |    2 +
 docs/reference/commands/session.md                 |    2 +
 docs/reference/commands/skills.md                  |    2 +
 docs/reference/commands/tasks.md                   |    2 +
 docs/reference/commands/team.md                    |    2 +
 docs/reference/commands/todo.md                    |    2 +
 docs/reference/commands/tools.md                   |    2 +
 docs/reference/skills/specification.md             |   15 +
 scripts/bash/generate-instructions.sh              |   14 +-
 scripts/python/script-interface-check.py           |   38 +-
 scripts/python/script_interface_cli.py             |   12 +-
 scripts/python/surface-interface-check.py          |  579 ++
 shared/definitions/framework-map.md                |    1 +
 shared/definitions/script-interface-definitions.md |   17 +-
 .../definitions/surface-interface-definitions.md   |  205 +
 skills/external/coaching-skills/SKILL.md           |    5 +
 skills/external/create-docs/SKILL.md               |    5 +
 skills/external/create-pages/SKILL.md              |    5 +
 skills/external/create-skills/SKILL.md             |   17 +
 skills/external/database-utils/SKILL.md            |    5 +
 skills/external/document-utils/SKILL.md            |    5 +
 skills/external/draw-diagram/SKILL.md              |    5 +
 skills/external/git-utils/SKILL.md                 |    5 +
 skills/external/humanize-conclusion/SKILL.md       |    8 +-
 .../humanize-conclusion/references/report-shape.md |    2 +-
 .../humanize-conclusion/references/run-mode.md     |   28 +-
 skills/external/improve-docs/SKILL.md              |    5 +
 skills/external/improve-skills/SKILL.md            |    5 +
 skills/external/merge-skills/SKILL.md              |    5 +
 skills/external/sdd-house-keeping/SKILL.md         |    5 +
 skills/external/sdd-loop-driver/SKILL.md           |    5 +
 skills/external/sdd-project-setup/SKILL.md         |    5 +
 skills/external/ssh-utils/SKILL.md                 |    5 +
 skills/external/study-code/SKILL.md                |    5 +
 skills/external/study-online/SKILL.md              |    5 +
 skills/internal/analyze-artifacts/SKILL.md         |    7 +
 skills/internal/archive-session/SKILL.md           |    7 +
 skills/internal/clarify-artifact/SKILL.md          |    7 +
 skills/internal/code-review/SKILL.md               |    7 +
 skills/internal/collect-evidence/SKILL.md          |    7 +
 skills/internal/create-agent/SKILL.md              |    7 +
 skills/internal/create-checklist/SKILL.md          |    7 +
 skills/internal/create-plan/SKILL.md               |    7 +
 skills/internal/create-requirements/SKILL.md       |    7 +
 skills/internal/create-tasks/SKILL.md              |    7 +
 skills/internal/create-team/SKILL.md               |    7 +
 skills/internal/create-tools/SKILL.md              |    7 +
 skills/internal/debt-audit/SKILL.md                |    7 +
 skills/internal/decide-batch/SKILL.md              |    7 +
 skills/internal/derive-architecture/SKILL.md       |    7 +
 skills/internal/implement-feature/SKILL.md         |    7 +
 skills/internal/improve-agent/SKILL.md             |    7 +
 skills/internal/improve-team/SKILL.md              |    7 +
 skills/internal/improve-tools/SKILL.md             |    7 +
 skills/internal/manage-agents/SKILL.md             |    7 +
 skills/internal/manage-anchor/SKILL.md             |    7 +
 skills/internal/manage-constitution/SKILL.md       |   20 +
 skills/internal/manage-features/SKILL.md           |    7 +
 skills/internal/manage-feedback/SKILL.md           |    7 +
 skills/internal/manage-goal/SKILL.md               |    7 +
 skills/internal/manage-history/SKILL.md            |    7 +
 skills/internal/manage-instructions/SKILL.md       |    7 +
 skills/internal/manage-todo/SKILL.md               |    7 +
 skills/internal/memory-recall/SKILL.md             |    7 +
 skills/internal/memory-record/SKILL.md             |    7 +
 skills/internal/research-feature/SKILL.md          |    7 +
 skills/internal/review-feature-quality/SKILL.md    |    7 +
 skills/internal/review-sdd-process/SKILL.md        |    7 +
 skills/internal/run-agent/SKILL.md                 |    7 +
 skills/internal/run-interview/SKILL.md             |    7 +
 skills/internal/run-skills/SKILL.md                |    8 +
 skills/internal/run-team/SKILL.md                  |    7 +
 skills/internal/sanitize-materials/SKILL.md        |    7 +
 skills/internal/seal-artifact/SKILL.md             |    7 +
 skills/internal/self-improvement/SKILL.md          |    7 +
 skills/internal/study-kb/SKILL.md                  |    7 +
 skills/internal/summarize-project/SKILL.md         |    7 +
 skills/internal/view-team/SKILL.md                 |    7 +
 src/specify_cli/__init__.py                        |   17 +
 templates/commands/agents.md                       |    6 +
 templates/commands/analyze.md                      |    6 +
 templates/commands/anchor.md                       |    6 +
 templates/commands/checklist.md                    |    6 +
 templates/commands/clarify.md                      |    6 +
 templates/commands/constitution.md                 |    6 +
 templates/commands/decide.md                       |    8 +-
 templates/commands/derive.md                       |    6 +
 templates/commands/docs.md                         |    6 +
 templates/commands/feature.md                      |    6 +
 templates/commands/feedback.md                     |    6 +
 templates/commands/goal.md                         |    6 +
 templates/commands/history.md                      |    6 +
 templates/commands/humanize.md                     |    6 +
 templates/commands/implement.md                    |    6 +
 templates/commands/improve.md                      |    6 +
 templates/commands/instructions.md                 |    6 +
 templates/commands/interview.md                    |    6 +
 templates/commands/measure.md                      |    6 +
 templates/commands/migrate.md                      |    6 +
 templates/commands/plan.md                         |    6 +
 templates/commands/requirements.md                 |    6 +
 templates/commands/research.md                     |    6 +
 templates/commands/review.md                       |    6 +
 templates/commands/sanitize.md                     |    6 +
 templates/commands/seal.md                         |    6 +
 templates/commands/session.md                      |    6 +
 templates/commands/skills.md                       |   19 +
 templates/commands/status.md                       |    6 +
 templates/commands/tasks.md                        |    6 +
 templates/commands/team.md                         |    6 +
 templates/commands/todo.md                         |    6 +
 templates/commands/tools.md                        |    6 +
 templates/constitution-template.md                 |   24 +
 templates/instructions-template.md                 |    4 +
 templates/skills-template.md                       |    5 +
 templates/skills.md                                |    2 +
 tests/contract/test_constitution_double_landing.py |   13 +-
 .../contract/test_decision_governance_contracts.py |    2 +-
 tests/contract/test_docs_command_template.py       |    3 +
 tests/contract/test_expression_gate_wiring.py      |    5 +-
 tests/contract/test_fast_fail_discipline.py        |   20 +-
 tests/contract/test_humanize_command_surface.py    |   25 +-
 tests/contract/test_humanize_session_summary.py    |  163 +
 .../contract/test_marker_migration_equivalence.py  |   58 +
 tests/contract/test_migrate_template.py            |   11 +-
 tests/contract/test_non_regression_070.py          |    4 +
 tests/contract/test_qoder_command_frontmatter.py   |   30 +
 tests/contract/test_script_interface_contract.py   |   62 +-
 tests/contract/test_sdd_house_keeping_skill.py     |    3 +
 tests/contract/test_sdd_loop_driver_skill.py       |    3 +
 tests/contract/test_sdd_project_setup_skill.py     |    3 +
 tests/contract/test_stage_class_wiring.py          |   27 +-
 tests/contract/test_surface_interface_contract.py  |  394 ++
 .../test_surface_interface_declarations.py         |  294 +
 .../test_team_view_degradation_contract.py         |   14 +-
 .../.claude/commands/speckit.plan.md               |    3 +
 .../.claude/commands/speckit.tasks.md              |    3 +
 .../client-disagreement/.gitkeep                   |    0
 .../.qoder/commands/speckit.plan.md                |    3 +
 .../.qoder/commands/speckit.tasks.md               |    3 +
 .../.specify/skills/alpha/SKILL.md                 |    7 +
 .../.specify/skills/internal/beta/SKILL.md         |    7 +
 .../surface-classification/command-entry/.gitkeep  |    0
 .../command-entry/skills/external/beta/SKILL.md    |    7 +
 .../command-entry/skills/internal/gamma/SKILL.md   |    7 +
 .../command-entry/templates/commands/alpha.md      |    8 +
 .../surface-classification/control/.gitkeep        |    0
 .../control/skills/external/alpha/SKILL.md         |    7 +
 .../control/skills/internal/beta/SKILL.md          |   15 +
 .../control/templates/commands/plan.md             |    8 +
 .../control/templates/commands/tasks.md            |    8 +
 .../surface-classification/dangling/.gitkeep       |    0
 .../dangling/skills/external/beta/SKILL.md         |    7 +
 .../skills/external/beta/references/old-surface.md |    6 +
 .../dangling/skills/internal/gamma/SKILL.md        |    7 +
 .../dangling/templates/commands/alpha.md           |    8 +
 .../surface-classification/duplicate/.gitkeep      |    0
 .../duplicate/skills/external/beta/SKILL.md        |    7 +
 .../duplicate/skills/internal/gamma/SKILL.md       |    7 +
 .../duplicate/templates/commands/alpha.md          |    9 +
 .../surface-classification/humanize-empty/.gitkeep |    0
 .../humanize-empty/expected-summary.md             |   14 +
 .../humanize-empty/session.md                      |    3 +
 .../humanize-populated/.gitkeep                    |    0
 .../humanize-populated/expected-summary.md         |   15 +
 .../humanize-populated/session.md                  |   10 +
 .../internal-addressing/.gitkeep                   |    0
 .../internal-addressing/channels.md                |    4 +
 .../skills/external/alpha/SKILL.md                 |    7 +
 .../skills/internal/create-plan/SKILL.md           |   15 +
 .../internal-addressing/templates/commands/plan.md |    8 +
 .../surface-classification/invalid/.gitkeep        |    0
 .../invalid/skills/external/beta/SKILL.md          |    7 +
 .../invalid/skills/internal/gamma/SKILL.md         |    7 +
 .../invalid/templates/commands/alpha.md            |    8 +
 .../surface-classification/layer-conflict/.gitkeep |    0
 .../layer-conflict/skills/external/beta/SKILL.md   |    7 +
 .../layer-conflict/skills/internal/gamma/SKILL.md  |    7 +
 .../layer-conflict/templates/commands/alpha.md     |    8 +
 .../surface-classification/missing/.gitkeep        |    0
 .../missing/skills/external/beta/SKILL.md          |    7 +
 .../missing/skills/internal/gamma/SKILL.md         |    7 +
 .../missing/templates/commands/alpha.md            |    7 +
 .../surface-classification/truncated/.gitkeep      |    0
 .../truncated/skills/external/beta/SKILL.md        |    7 +
 .../truncated/skills/internal/gamma/SKILL.md       |    7 +
 .../truncated/templates/commands/.gitkeep          |    0
 tests/integration/test_docs_command_scenarios.py   |   13 +-
 tests/unit/test_surface_interface_check.py         |  358 +
 598 files changed, 35587 insertions(+), 506 deletions(-)
```

---

## Review 意见


### 🟠 [IMPORTANT] scripts/python/surface-interface-check.py (Line 515)

> Round-2 carry (re-verified, code unchanged since 47f4ab668): C-206 requires lookup to return exactly one surface record, but unit_id is unique only within a layer; same-named external+internal skills would yield two rows with the same unit_id, check reports nothing and lookup silently takes matches[0]. Current tree measured clean: external/internal name intersection = 0 (18 external / 43 internal). Answered: agreed as a follow-up candidate (check a duplicate face, or fail-closed when matches>1); out of this feature's scope.

<sub>13:07:58</sub>


### ❓ [QUESTION] scripts/python/surface-interface-check.py (Line 394)

> Round-2 carry: mode detection treats the existence of a top-level skills/ directory as framework-source, broader than the two real roots (skills/external, skills/internal). A client project with its own top-level skills/ plus .specify/skills would be misdetected: .specify/skills surfaces are not enumerated and the three roots report inventory-truncated false reds. Answer for this round: the question stands; no such tree exists in this repository and this feature adds no client-mode predicate, so it is recorded as a follow-up candidate rather than a defect of this delta.

<sub>13:07:58</sub>


### 🟢 [SUGGESTION] scripts/python/surface-interface-check.py (Line 300)

> Round-2 carry: _copy_token reads the first 5 lines; that window is implicitly coupled to the generator's header shape. A longer header would turn a legal copy into missing-classification silently. Suggest promoting the window to a constant shared with generate_commands' marker shape, or pinning window and generator head together in a contract test.

<sub>13:07:58</sub>


### 🟢 [SUGGESTION] tests/contract/test_sdd_loop_driver_skill.py (Line 53)

> Round-2 carry: the comment calls the new block a machine-facing contract block, but the assertion pins the ## Default Response block (a human-facing declaration). The same wording appears at tests/contract/test_sdd_project_setup_skill.py:31 and tests/contract/test_non_regression_070.py:314. The assertions are correct; the comment misleads later readers. Suggest renaming it to human-facing Default Response declaration block in all three files.

<sub>13:08:02</sub>


### ⚪ [NITPICK] tests/unit/test_surface_interface_check.py (Line 304)

> Round-2 carry: text = _inventory_text = _run(...) — _inventory_text is an unused alias (one expression assigned twice); delete the alias.

<sub>13:08:02</sub>


### ⚪ [NITPICK] tests/integration/test_docs_command_scenarios.py (Line 825)

> Round-2 carry: the continuation comment line inside the function body starts at column 0, inconsistent with the surrounding indentation. It does not affect syntax (py_compile passes) but should follow the code indentation.

<sub>13:08:02</sub>


### ⚪ [NITPICK] tests/contract/test_marker_migration_equivalence.py (Line 58)

> Round-2 carry (still present): the file ends with ')' and no trailing newline; add the final line break.

<sub>13:08:02</sub>


### 👍 [PRAISE] scripts/python/surface-interface-check.py (Line 52)

> Round-2 carry: the checker stays read-only with a closed finding-kind set, and every one of the eight finding kinds has a reachable reverse fixture (test_finding_kinds_closed asserts the reverse direction against 'written but unwired'); unit tests call the engine through a subprocess so a missing behaviour goes red first instead of passing on module import.

<sub>13:08:02</sub>


### 👍 [PRAISE] tests/contract/test_script_interface_contract.py (Line 3505)

> Round-2 carry: when the skill-declares-external limb was retired the old test was flipped to the opposite assertion rather than deleted — the path becomes the only provenance signal and the marker contradiction is explicitly handed to the surface classifier's layer-conflict. The substitution has evidence and boundary, and leaves no broken green.

<sub>13:08:02</sub>


> **未提交范围（未评审）**: 2 个未提交路径未计入本次评审对象（.specify/specs/113-surface-interface-classification/code-review.md -> .specify/specs/113-surface-interface-classification/code-review-r1.md, .specify/specs/113-surface-interface-classification/review.md -> .specify/specs/113-surface-interface-classification/review-r1.md）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=560efa11bde1e596d07a7d522feb304121a809ab
head=f9cb641061431daabe5afd2ecd14083aba3286e8
base_source=feature-first-commit
renderer=text
changed_files=598
judged_files=26
skipped_files=572
gap_files=0
lines_added=2077
lines_deleted=88
file.001.path=.claude/commands/speckit.agents.md
file.001.verdict=skipped
file.001.reason=generated
file.002.path=.claude/commands/speckit.analyze.md
file.002.verdict=skipped
file.002.reason=generated
file.003.path=.claude/commands/speckit.anchor.md
file.003.verdict=skipped
file.003.reason=generated
file.004.path=.claude/commands/speckit.checklist.md
file.004.verdict=skipped
file.004.reason=generated
file.005.path=.claude/commands/speckit.clarify.md
file.005.verdict=skipped
file.005.reason=generated
file.006.path=.claude/commands/speckit.constitution.md
file.006.verdict=skipped
file.006.reason=generated
file.007.path=.claude/commands/speckit.decide.md
file.007.verdict=skipped
file.007.reason=generated
file.008.path=.claude/commands/speckit.derive.md
file.008.verdict=skipped
file.008.reason=generated
file.009.path=.claude/commands/speckit.docs.md
file.009.verdict=skipped
file.009.reason=generated
file.010.path=.claude/commands/speckit.feature.md
file.010.verdict=skipped
file.010.reason=generated
file.011.path=.claude/commands/speckit.feedback.md
file.011.verdict=skipped
file.011.reason=generated
file.012.path=.claude/commands/speckit.goal.md
file.012.verdict=skipped
file.012.reason=generated
file.013.path=.claude/commands/speckit.history.md
file.013.verdict=skipped
file.013.reason=generated
file.014.path=.claude/commands/speckit.humanize.md
file.014.verdict=skipped
file.014.reason=generated
file.015.path=.claude/commands/speckit.implement.md
file.015.verdict=skipped
file.015.reason=generated
file.016.path=.claude/commands/speckit.improve.md
file.016.verdict=skipped
file.016.reason=generated
file.017.path=.claude/commands/speckit.instructions.md
file.017.verdict=skipped
file.017.reason=generated
file.018.path=.claude/commands/speckit.interview.md
file.018.verdict=skipped
file.018.reason=generated
file.019.path=.claude/commands/speckit.measure.md
file.019.verdict=skipped
file.019.reason=generated
file.020.path=.claude/commands/speckit.migrate.md
file.020.verdict=skipped
file.020.reason=generated
file.021.path=.claude/commands/speckit.plan.md
file.021.verdict=skipped
file.021.reason=generated
file.022.path=.claude/commands/speckit.requirements.md
file.022.verdict=skipped
file.022.reason=generated
file.023.path=.claude/commands/speckit.research.md
file.023.verdict=skipped
file.023.reason=generated
file.024.path=.claude/commands/speckit.review.md
file.024.verdict=skipped
file.024.reason=generated
file.025.path=.claude/commands/speckit.sanitize.md
file.025.verdict=skipped
file.025.reason=generated
file.026.path=.claude/commands/speckit.seal.md
file.026.verdict=skipped
file.026.reason=generated
file.027.path=.claude/commands/speckit.session.md
file.027.verdict=skipped
file.027.reason=generated
file.028.path=.claude/commands/speckit.skills.md
file.028.verdict=skipped
file.028.reason=generated
file.029.path=.claude/commands/speckit.status.md
file.029.verdict=skipped
file.029.reason=generated
file.030.path=.claude/commands/speckit.tasks.md
file.030.verdict=skipped
file.030.reason=generated
file.031.path=.claude/commands/speckit.team.md
file.031.verdict=skipped
file.031.reason=generated
file.032.path=.claude/commands/speckit.todo.md
file.032.verdict=skipped
file.032.reason=generated
file.033.path=.claude/commands/speckit.tools.md
file.033.verdict=skipped
file.033.reason=generated
file.034.path=.github/prompts/speckit.agents.prompt.md
file.034.verdict=skipped
file.034.reason=generated
file.035.path=.github/prompts/speckit.analyze.prompt.md
file.035.verdict=skipped
file.035.reason=generated
file.036.path=.github/prompts/speckit.anchor.prompt.md
file.036.verdict=skipped
file.036.reason=generated
file.037.path=.github/prompts/speckit.checklist.prompt.md
file.037.verdict=skipped
file.037.reason=generated
file.038.path=.github/prompts/speckit.clarify.prompt.md
file.038.verdict=skipped
file.038.reason=generated
file.039.path=.github/prompts/speckit.constitution.prompt.md
file.039.verdict=skipped
file.039.reason=generated
file.040.path=.github/prompts/speckit.decide.prompt.md
file.040.verdict=skipped
file.040.reason=generated
file.041.path=.github/prompts/speckit.derive.prompt.md
file.041.verdict=skipped
file.041.reason=generated
file.042.path=.github/prompts/speckit.docs.prompt.md
file.042.verdict=skipped
file.042.reason=generated
file.043.path=.github/prompts/speckit.feature.prompt.md
file.043.verdict=skipped
file.043.reason=generated
file.044.path=.github/prompts/speckit.feedback.prompt.md
file.044.verdict=skipped
file.044.reason=generated
file.045.path=.github/prompts/speckit.goal.prompt.md
file.045.verdict=skipped
file.045.reason=generated
file.046.path=.github/prompts/speckit.history.prompt.md
file.046.verdict=skipped
file.046.reason=generated
file.047.path=.github/prompts/speckit.humanize.prompt.md
file.047.verdict=skipped
file.047.reason=generated
file.048.path=.github/prompts/speckit.implement.prompt.md
file.048.verdict=skipped
file.048.reason=generated
file.049.path=.github/prompts/speckit.improve.prompt.md
file.049.verdict=skipped
file.049.reason=generated
file.050.path=.github/prompts/speckit.instructions.prompt.md
file.050.verdict=skipped
file.050.reason=generated
file.051.path=.github/prompts/speckit.interview.prompt.md
file.051.verdict=skipped
file.051.reason=generated
file.052.path=.github/prompts/speckit.measure.prompt.md
file.052.verdict=skipped
file.052.reason=generated
file.053.path=.github/prompts/speckit.migrate.prompt.md
file.053.verdict=skipped
file.053.reason=generated
file.054.path=.github/prompts/speckit.plan.prompt.md
file.054.verdict=skipped
file.054.reason=generated
file.055.path=.github/prompts/speckit.requirements.prompt.md
file.055.verdict=skipped
file.055.reason=generated
file.056.path=.github/prompts/speckit.research.prompt.md
file.056.verdict=skipped
file.056.reason=generated
file.057.path=.github/prompts/speckit.review.prompt.md
file.057.verdict=skipped
file.057.reason=generated
file.058.path=.github/prompts/speckit.sanitize.prompt.md
file.058.verdict=skipped
file.058.reason=generated
file.059.path=.github/prompts/speckit.seal.prompt.md
file.059.verdict=skipped
file.059.reason=generated
file.060.path=.github/prompts/speckit.session.prompt.md
file.060.verdict=skipped
file.060.reason=generated
file.061.path=.github/prompts/speckit.skills.prompt.md
file.061.verdict=skipped
file.061.reason=generated
file.062.path=.github/prompts/speckit.status.prompt.md
file.062.verdict=skipped
file.062.reason=generated
file.063.path=.github/prompts/speckit.tasks.prompt.md
file.063.verdict=skipped
file.063.reason=generated
file.064.path=.github/prompts/speckit.team.prompt.md
file.064.verdict=skipped
file.064.reason=generated
file.065.path=.github/prompts/speckit.todo.prompt.md
file.065.verdict=skipped
file.065.reason=generated
file.066.path=.github/prompts/speckit.tools.prompt.md
file.066.verdict=skipped
file.066.reason=generated
file.067.path=.opencode/command/speckit.agents.md
file.067.verdict=skipped
file.067.reason=generated
file.068.path=.opencode/command/speckit.analyze.md
file.068.verdict=skipped
file.068.reason=generated
file.069.path=.opencode/command/speckit.anchor.md
file.069.verdict=skipped
file.069.reason=generated
file.070.path=.opencode/command/speckit.checklist.md
file.070.verdict=skipped
file.070.reason=generated
file.071.path=.opencode/command/speckit.clarify.md
file.071.verdict=skipped
file.071.reason=generated
file.072.path=.opencode/command/speckit.constitution.md
file.072.verdict=skipped
file.072.reason=generated
file.073.path=.opencode/command/speckit.decide.md
file.073.verdict=skipped
file.073.reason=generated
file.074.path=.opencode/command/speckit.derive.md
file.074.verdict=skipped
file.074.reason=generated
file.075.path=.opencode/command/speckit.docs.md
file.075.verdict=skipped
file.075.reason=generated
file.076.path=.opencode/command/speckit.feature.md
file.076.verdict=skipped
file.076.reason=generated
file.077.path=.opencode/command/speckit.feedback.md
file.077.verdict=skipped
file.077.reason=generated
file.078.path=.opencode/command/speckit.goal.md
file.078.verdict=skipped
file.078.reason=generated
file.079.path=.opencode/command/speckit.history.md
file.079.verdict=skipped
file.079.reason=generated
file.080.path=.opencode/command/speckit.humanize.md
file.080.verdict=skipped
file.080.reason=generated
file.081.path=.opencode/command/speckit.implement.md
file.081.verdict=skipped
file.081.reason=generated
file.082.path=.opencode/command/speckit.improve.md
file.082.verdict=skipped
file.082.reason=generated
file.083.path=.opencode/command/speckit.instructions.md
file.083.verdict=skipped
file.083.reason=generated
file.084.path=.opencode/command/speckit.interview.md
file.084.verdict=skipped
file.084.reason=generated
file.085.path=.opencode/command/speckit.measure.md
file.085.verdict=skipped
file.085.reason=generated
file.086.path=.opencode/command/speckit.migrate.md
file.086.verdict=skipped
file.086.reason=generated
file.087.path=.opencode/command/speckit.plan.md
file.087.verdict=skipped
file.087.reason=generated
file.088.path=.opencode/command/speckit.requirements.md
file.088.verdict=skipped
file.088.reason=generated
file.089.path=.opencode/command/speckit.research.md
file.089.verdict=skipped
file.089.reason=generated
file.090.path=.opencode/command/speckit.review.md
file.090.verdict=skipped
file.090.reason=generated
file.091.path=.opencode/command/speckit.sanitize.md
file.091.verdict=skipped
file.091.reason=generated
file.092.path=.opencode/command/speckit.seal.md
file.092.verdict=skipped
file.092.reason=generated
file.093.path=.opencode/command/speckit.session.md
file.093.verdict=skipped
file.093.reason=generated
file.094.path=.opencode/command/speckit.skills.md
file.094.verdict=skipped
file.094.reason=generated
file.095.path=.opencode/command/speckit.status.md
file.095.verdict=skipped
file.095.reason=generated
file.096.path=.opencode/command/speckit.tasks.md
file.096.verdict=skipped
file.096.reason=generated
file.097.path=.opencode/command/speckit.team.md
file.097.verdict=skipped
file.097.reason=generated
file.098.path=.opencode/command/speckit.todo.md
file.098.verdict=skipped
file.098.reason=generated
file.099.path=.opencode/command/speckit.tools.md
file.099.verdict=skipped
file.099.reason=generated
file.100.path=.qoder/commands/speckit.agents.md
file.100.verdict=skipped
file.100.reason=generated
file.101.path=.qoder/commands/speckit.analyze.md
file.101.verdict=skipped
file.101.reason=generated
file.102.path=.qoder/commands/speckit.anchor.md
file.102.verdict=skipped
file.102.reason=generated
file.103.path=.qoder/commands/speckit.checklist.md
file.103.verdict=skipped
file.103.reason=generated
file.104.path=.qoder/commands/speckit.clarify.md
file.104.verdict=skipped
file.104.reason=generated
file.105.path=.qoder/commands/speckit.constitution.md
file.105.verdict=skipped
file.105.reason=generated
file.106.path=.qoder/commands/speckit.decide.md
file.106.verdict=skipped
file.106.reason=generated
file.107.path=.qoder/commands/speckit.derive.md
file.107.verdict=skipped
file.107.reason=generated
file.108.path=.qoder/commands/speckit.docs.md
file.108.verdict=skipped
file.108.reason=generated
file.109.path=.qoder/commands/speckit.feature.md
file.109.verdict=skipped
file.109.reason=generated
file.110.path=.qoder/commands/speckit.feedback.md
file.110.verdict=skipped
file.110.reason=generated
file.111.path=.qoder/commands/speckit.goal.md
file.111.verdict=skipped
file.111.reason=generated
file.112.path=.qoder/commands/speckit.history.md
file.112.verdict=skipped
file.112.reason=generated
file.113.path=.qoder/commands/speckit.humanize.md
file.113.verdict=skipped
file.113.reason=generated
file.114.path=.qoder/commands/speckit.implement.md
file.114.verdict=skipped
file.114.reason=generated
file.115.path=.qoder/commands/speckit.improve.md
file.115.verdict=skipped
file.115.reason=generated
file.116.path=.qoder/commands/speckit.instructions.md
file.116.verdict=skipped
file.116.reason=generated
file.117.path=.qoder/commands/speckit.interview.md
file.117.verdict=skipped
file.117.reason=generated
file.118.path=.qoder/commands/speckit.measure.md
file.118.verdict=skipped
file.118.reason=generated
file.119.path=.qoder/commands/speckit.migrate.md
file.119.verdict=skipped
file.119.reason=generated
file.120.path=.qoder/commands/speckit.plan.md
file.120.verdict=skipped
file.120.reason=generated
file.121.path=.qoder/commands/speckit.requirements.md
file.121.verdict=skipped
file.121.reason=generated
file.122.path=.qoder/commands/speckit.research.md
file.122.verdict=skipped
file.122.reason=generated
file.123.path=.qoder/commands/speckit.review.md
file.123.verdict=skipped
file.123.reason=generated
file.124.path=.qoder/commands/speckit.sanitize.md
file.124.verdict=skipped
file.124.reason=generated
file.125.path=.qoder/commands/speckit.seal.md
file.125.verdict=skipped
file.125.reason=generated
file.126.path=.qoder/commands/speckit.session.md
file.126.verdict=skipped
file.126.reason=generated
file.127.path=.qoder/commands/speckit.skills.md
file.127.verdict=skipped
file.127.reason=generated
file.128.path=.qoder/commands/speckit.status.md
file.128.verdict=skipped
file.128.reason=generated
file.129.path=.qoder/commands/speckit.tasks.md
file.129.verdict=skipped
file.129.reason=generated
file.130.path=.qoder/commands/speckit.team.md
file.130.verdict=skipped
file.130.reason=generated
file.131.path=.qoder/commands/speckit.todo.md
file.131.verdict=skipped
file.131.reason=generated
file.132.path=.qoder/commands/speckit.tools.md
file.132.verdict=skipped
file.132.reason=generated
file.133.path=.specify/constitution.md
file.133.verdict=skipped
file.133.reason=non-code-file
file.134.path=.specify/exec-quant/records/20261128T011348562635Z-b0b67f27.json
file.134.verdict=skipped
file.134.reason=non-code-file
file.135.path=.specify/exec-quant/records/20261128T012647080894Z-4cd05cd5.json
file.135.verdict=skipped
file.135.reason=non-code-file
file.136.path=.specify/exec-quant/records/20261128T015945183795Z-d2c53e7f.json
file.136.verdict=skipped
file.136.reason=non-code-file
file.137.path=.specify/exec-quant/records/20261128T021420372602Z-233c9a85.json
file.137.verdict=skipped
file.137.reason=non-code-file
file.138.path=.specify/exec-quant/records/20261128T022828424738Z-cf00df14.json
file.138.verdict=skipped
file.138.reason=non-code-file
file.139.path=.specify/exec-quant/records/20261128T024349106943Z-25103ec7.json
file.139.verdict=skipped
file.139.reason=non-code-file
file.140.path=.specify/exec-quant/records/20261128T031452636017Z-7703197c.json
file.140.verdict=skipped
file.140.reason=non-code-file
file.141.path=.specify/exec-quant/records/20261128T032913567778Z-a21d0395.json
file.141.verdict=skipped
file.141.reason=non-code-file
file.142.path=.specify/exec-quant/records/20261128T040358153068Z-bbf74025.json
file.142.verdict=skipped
file.142.reason=non-code-file
file.143.path=.specify/exec-quant/records/20261128T045208456644Z-3485c4a9.json
file.143.verdict=skipped
file.143.reason=non-code-file
file.144.path=.specify/exec-quant/records/20261128T045208748102Z-46d6fa46.json
file.144.verdict=skipped
file.144.reason=non-code-file
file.145.path=.specify/exec-quant/records/20261128T045209036183Z-90cee080.json
file.145.verdict=skipped
file.145.reason=non-code-file
file.146.path=.specify/exec-quant/records/20261128T045209330093Z-2e1a3458.json
file.146.verdict=skipped
file.146.reason=non-code-file
file.147.path=.specify/features.md
file.147.verdict=skipped
file.147.reason=non-code-file
file.148.path=.specify/features/113-surface-interface-classification.md
file.148.verdict=skipped
file.148.reason=non-code-file
file.149.path=.specify/feedback/20261128T011352Z-skill-create-requirements.md
file.149.verdict=skipped
file.149.reason=non-code-file
file.150.path=.specify/feedback/20261128T012654Z-skill-clarify-artifact.md
file.150.verdict=skipped
file.150.reason=non-code-file
file.151.path=.specify/feedback/20261128T015952Z-speckit-plan.md
file.151.verdict=skipped
file.151.reason=non-code-file
file.152.path=.specify/feedback/20261128T021420Z-speckit-tasks.md
file.152.verdict=skipped
file.152.reason=non-code-file
file.153.path=.specify/feedback/20261128T022831Z-speckit-checklist.md
file.153.verdict=skipped
file.153.reason=non-code-file
file.154.path=.specify/feedback/20261128T024359Z-speckit-analyze.md
file.154.verdict=skipped
file.154.reason=non-code-file
file.155.path=.specify/feedback/20261128T031503Z-speckit-analyze.md
file.155.verdict=skipped
file.155.reason=non-code-file
file.156.path=.specify/feedback/20261128T032913Z-speckit-analyze.md
file.156.verdict=skipped
file.156.reason=non-code-file
file.157.path=.specify/feedback/20261128T040358Z-speckit-implement.md
file.157.verdict=skipped
file.157.reason=non-code-file
file.158.path=.specify/feedback/20261128T045215Z-skill-review-sdd-process.md
file.158.verdict=skipped
file.158.reason=non-code-file
file.159.path=.specify/feedback/20261128T045215Z-speckit-review.md
file.159.verdict=skipped
file.159.reason=non-code-file
file.160.path=.specify/feedback/20261128T045220Z-skill-code-review.md
file.160.verdict=skipped
file.160.reason=non-code-file
file.161.path=.specify/feedback/20261128T045220Z-skill-review-feature-quality.md
file.161.verdict=skipped
file.161.reason=non-code-file
file.162.path=.specify/glossary.md
file.162.verdict=skipped
file.162.reason=non-code-file
file.163.path=.specify/instructions.md
file.163.verdict=skipped
file.163.reason=non-code-file
file.164.path=.specify/register.md
file.164.verdict=skipped
file.164.reason=non-code-file
file.165.path=.specify/retention/closeout/20261128T012715Z-r20261128T012448Z-113-clarify.md
file.165.verdict=skipped
file.165.reason=non-code-file
file.166.path=.specify/retention/closeout/20261128T020017Z-r20261128T014100Z-113-plan.md
file.166.verdict=skipped
file.166.reason=non-code-file
file.167.path=.specify/retention/closeout/20261128T022904Z-r20261128T022821Z-113-checklist.md
file.167.verdict=skipped
file.167.reason=non-code-file
file.168.path=.specify/retention/closeout/20261128T045600Z-r20261128T045100Z-113-review.md
file.168.verdict=skipped
file.168.reason=non-code-file
file.169.path=.specify/scripts/bash/generate-instructions.sh
file.169.verdict=skipped
file.169.reason=non-code-file
file.170.path=.specify/scripts/python/script-interface-check.py
file.170.verdict=skipped
file.170.reason=non-code-file
file.171.path=.specify/scripts/python/script_interface_cli.py
file.171.verdict=skipped
file.171.reason=non-code-file
file.172.path=.specify/scripts/python/surface-interface-check.py
file.172.verdict=skipped
file.172.reason=non-code-file
file.173.path=.specify/session/20261116T120821Z-run-determination-skill-review-sdd-process-r20261116t075500z.md
file.173.verdict=skipped
file.173.reason=non-code-file
file.174.path=.specify/session/20261124T045417Z-run-determination-skill-code-review-r20261124t024654z-7c3e.md
file.174.verdict=skipped
file.174.reason=non-code-file
file.175.path=.specify/session/20261124T045417Z-run-determination-skill-review-feature-quality-r20261124t024.md
file.175.verdict=skipped
file.175.reason=non-code-file
file.176.path=.specify/session/20261127T073141Z-run-determination-speckit-implement-r20261127t053750z-109a-p.md
file.176.verdict=skipped
file.176.reason=non-code-file
file.177.path=.specify/session/20261127T073329Z-run-determination-skill-clarify-artifact-r20261127t070000z-1.md
file.177.verdict=skipped
file.177.reason=non-code-file
file.178.path=.specify/session/20261127T074258Z-run-determination-speckit-plan-r20261127t071500z-111a.md
file.178.verdict=skipped
file.178.reason=non-code-file
file.179.path=.specify/session/20261127T075943Z-run-determination-speckit-implement-r20261127t053750z-109a-p.md
file.179.verdict=skipped
file.179.reason=non-code-file
file.180.path=.specify/session/20261127T084422Z-run-determination-speckit-implement-r20261127t071500z-111a.md
file.180.verdict=skipped
file.180.reason=non-code-file
file.181.path=.specify/session/20261127T085626Z-run-determination-speckit-plan-r20261127t081500z-112a.md
file.181.verdict=skipped
file.181.reason=non-code-file
file.182.path=.specify/session/20261127T091441Z-run-determination-skill-code-review-r20261127t071500z-111a.md
file.182.verdict=skipped
file.182.reason=non-code-file
file.183.path=.specify/session/20261127T091441Z-run-determination-skill-review-feature-quality-r20261127t071.md
file.183.verdict=skipped
file.183.reason=non-code-file
file.184.path=.specify/session/20261127T091441Z-run-determination-skill-review-sdd-process-r20261127t071500z.md
file.184.verdict=skipped
file.184.reason=non-code-file
file.185.path=.specify/session/20261127T091725Z-run-determination-speckit-checklist-r20261127t081500z-112a.md
file.185.verdict=skipped
file.185.reason=non-code-file
file.186.path=.specify/session/20261127T100532Z-run-determination-speckit-implement-r20261127t081500z-112a.md
file.186.verdict=skipped
file.186.reason=non-code-file
file.187.path=.specify/session/20261127T102900Z-run-determination-speckit-review-r20261127t070000z-110a.md
file.187.verdict=skipped
file.187.reason=non-code-file
file.188.path=.specify/session/20261127T112445Z-run-determination-speckit-review-r20261127t081500z-112a.md
file.188.verdict=skipped
file.188.reason=non-code-file
file.189.path=.specify/session/20261128T011348Z-run-determination-skill-create-requirements-113-requirements.md
file.189.verdict=skipped
file.189.reason=non-code-file
file.190.path=.specify/session/20261128T012643Z-run-determination-skill-clarify-artifact-r20261128t012448z-1.md
file.190.verdict=skipped
file.190.reason=non-code-file
file.191.path=.specify/session/20261128T015944Z-run-determination-speckit-plan-r20261128t014100z-113-plan.md
file.191.verdict=skipped
file.191.reason=non-code-file
file.192.path=.specify/session/20261128T021416Z-run-determination-speckit-tasks-r20261128t021357z-113-tasks.md
file.192.verdict=skipped
file.192.reason=non-code-file
file.193.path=.specify/session/20261128T022821Z-run-determination-speckit-checklist-r20261128t022821z-113-ch.md
file.193.verdict=skipped
file.193.reason=non-code-file
file.194.path=.specify/session/20261128T024345Z-run-determination-speckit-analyze-r20261128t024345z-113-anal.md
file.194.verdict=skipped
file.194.reason=non-code-file
file.195.path=.specify/session/20261128T031448Z-run-determination-speckit-analyze-r20261128t031425z-113-anal.md
file.195.verdict=skipped
file.195.reason=non-code-file
file.196.path=.specify/session/20261128T032902Z-run-determination-speckit-analyze-r20261128t032902z-113-anal.md
file.196.verdict=skipped
file.196.reason=non-code-file
file.197.path=.specify/session/20261128T040352Z-run-determination-speckit-implement-r20261128t040300z-113-im.md
file.197.verdict=skipped
file.197.reason=non-code-file
file.198.path=.specify/session/20261128T045159Z-run-determination-speckit-review-r20261128t045100z-113-revie.md
file.198.verdict=skipped
file.198.reason=non-code-file
file.199.path=.specify/session/20261128T045200Z-run-determination-skill-code-review-r20261128t045100z-113-re.md
file.199.verdict=skipped
file.199.reason=non-code-file
file.200.path=.specify/session/20261128T045200Z-run-determination-skill-review-feature-quality-r20261128t045.md
file.200.verdict=skipped
file.200.reason=non-code-file
file.201.path=.specify/session/20261128T045200Z-run-determination-skill-review-sdd-process-r20261128t045100z.md
file.201.verdict=skipped
file.201.reason=non-code-file
file.202.path=.specify/shared/definitions/framework-map.md
file.202.verdict=skipped
file.202.reason=non-code-file
file.203.path=.specify/shared/definitions/script-interface-definitions.md
file.203.verdict=skipped
file.203.reason=non-code-file
file.204.path=.specify/shared/definitions/surface-interface-definitions.md
file.204.verdict=skipped
file.204.reason=non-code-file
file.205.path=.specify/skills.md
file.205.verdict=skipped
file.205.reason=non-code-file
file.206.path=.specify/skills/coaching-skills/SKILL.md
file.206.verdict=skipped
file.206.reason=non-code-file
file.207.path=.specify/skills/create-docs/SKILL.md
file.207.verdict=skipped
file.207.reason=non-code-file
file.208.path=.specify/skills/create-pages/SKILL.md
file.208.verdict=skipped
file.208.reason=non-code-file
file.209.path=.specify/skills/create-skills/SKILL.md
file.209.verdict=skipped
file.209.reason=non-code-file
file.210.path=.specify/skills/database-utils/SKILL.md
file.210.verdict=skipped
file.210.reason=non-code-file
file.211.path=.specify/skills/document-utils/SKILL.md
file.211.verdict=skipped
file.211.reason=non-code-file
file.212.path=.specify/skills/draw-diagram/SKILL.md
file.212.verdict=skipped
file.212.reason=non-code-file
file.213.path=.specify/skills/git-utils/SKILL.md
file.213.verdict=skipped
file.213.reason=non-code-file
file.214.path=.specify/skills/humanize-conclusion/SKILL.md
file.214.verdict=skipped
file.214.reason=non-code-file
file.215.path=.specify/skills/humanize-conclusion/references/report-shape.md
file.215.verdict=skipped
file.215.reason=non-code-file
file.216.path=.specify/skills/humanize-conclusion/references/run-mode.md
file.216.verdict=skipped
file.216.reason=non-code-file
file.217.path=.specify/skills/improve-docs/SKILL.md
file.217.verdict=skipped
file.217.reason=non-code-file
file.218.path=.specify/skills/improve-skills/SKILL.md
file.218.verdict=skipped
file.218.reason=non-code-file
file.219.path=.specify/skills/internal/analyze-artifacts/SKILL.md
file.219.verdict=skipped
file.219.reason=non-code-file
file.220.path=.specify/skills/internal/archive-session/SKILL.md
file.220.verdict=skipped
file.220.reason=non-code-file
file.221.path=.specify/skills/internal/clarify-artifact/SKILL.md
file.221.verdict=skipped
file.221.reason=non-code-file
file.222.path=.specify/skills/internal/code-review/SKILL.md
file.222.verdict=skipped
file.222.reason=non-code-file
file.223.path=.specify/skills/internal/collect-evidence/SKILL.md
file.223.verdict=skipped
file.223.reason=non-code-file
file.224.path=.specify/skills/internal/create-agent/SKILL.md
file.224.verdict=skipped
file.224.reason=non-code-file
file.225.path=.specify/skills/internal/create-checklist/SKILL.md
file.225.verdict=skipped
file.225.reason=non-code-file
file.226.path=.specify/skills/internal/create-plan/SKILL.md
file.226.verdict=skipped
file.226.reason=non-code-file
file.227.path=.specify/skills/internal/create-requirements/SKILL.md
file.227.verdict=skipped
file.227.reason=non-code-file
file.228.path=.specify/skills/internal/create-tasks/SKILL.md
file.228.verdict=skipped
file.228.reason=non-code-file
file.229.path=.specify/skills/internal/create-team/SKILL.md
file.229.verdict=skipped
file.229.reason=non-code-file
file.230.path=.specify/skills/internal/create-tools/SKILL.md
file.230.verdict=skipped
file.230.reason=non-code-file
file.231.path=.specify/skills/internal/debt-audit/SKILL.md
file.231.verdict=skipped
file.231.reason=non-code-file
file.232.path=.specify/skills/internal/decide-batch/SKILL.md
file.232.verdict=skipped
file.232.reason=non-code-file
file.233.path=.specify/skills/internal/derive-architecture/SKILL.md
file.233.verdict=skipped
file.233.reason=non-code-file
file.234.path=.specify/skills/internal/implement-feature/SKILL.md
file.234.verdict=skipped
file.234.reason=non-code-file
file.235.path=.specify/skills/internal/improve-agent/SKILL.md
file.235.verdict=skipped
file.235.reason=non-code-file
file.236.path=.specify/skills/internal/improve-team/SKILL.md
file.236.verdict=skipped
file.236.reason=non-code-file
file.237.path=.specify/skills/internal/improve-tools/SKILL.md
file.237.verdict=skipped
file.237.reason=non-code-file
file.238.path=.specify/skills/internal/manage-agents/SKILL.md
file.238.verdict=skipped
file.238.reason=non-code-file
file.239.path=.specify/skills/internal/manage-anchor/SKILL.md
file.239.verdict=skipped
file.239.reason=non-code-file
file.240.path=.specify/skills/internal/manage-constitution/SKILL.md
file.240.verdict=skipped
file.240.reason=non-code-file
file.241.path=.specify/skills/internal/manage-features/SKILL.md
file.241.verdict=skipped
file.241.reason=non-code-file
file.242.path=.specify/skills/internal/manage-feedback/SKILL.md
file.242.verdict=skipped
file.242.reason=non-code-file
file.243.path=.specify/skills/internal/manage-goal/SKILL.md
file.243.verdict=skipped
file.243.reason=non-code-file
file.244.path=.specify/skills/internal/manage-history/SKILL.md
file.244.verdict=skipped
file.244.reason=non-code-file
file.245.path=.specify/skills/internal/manage-instructions/SKILL.md
file.245.verdict=skipped
file.245.reason=non-code-file
file.246.path=.specify/skills/internal/manage-todo/SKILL.md
file.246.verdict=skipped
file.246.reason=non-code-file
file.247.path=.specify/skills/internal/memory-recall/SKILL.md
file.247.verdict=skipped
file.247.reason=non-code-file
file.248.path=.specify/skills/internal/memory-record/SKILL.md
file.248.verdict=skipped
file.248.reason=non-code-file
file.249.path=.specify/skills/internal/research-feature/SKILL.md
file.249.verdict=skipped
file.249.reason=non-code-file
file.250.path=.specify/skills/internal/review-feature-quality/SKILL.md
file.250.verdict=skipped
file.250.reason=non-code-file
file.251.path=.specify/skills/internal/review-sdd-process/SKILL.md
file.251.verdict=skipped
file.251.reason=non-code-file
file.252.path=.specify/skills/internal/run-agent/SKILL.md
file.252.verdict=skipped
file.252.reason=non-code-file
file.253.path=.specify/skills/internal/run-interview/SKILL.md
file.253.verdict=skipped
file.253.reason=non-code-file
file.254.path=.specify/skills/internal/run-skills/SKILL.md
file.254.verdict=skipped
file.254.reason=non-code-file
file.255.path=.specify/skills/internal/run-team/SKILL.md
file.255.verdict=skipped
file.255.reason=non-code-file
file.256.path=.specify/skills/internal/sanitize-materials/SKILL.md
file.256.verdict=skipped
file.256.reason=non-code-file
file.257.path=.specify/skills/internal/seal-artifact/SKILL.md
file.257.verdict=skipped
file.257.reason=non-code-file
file.258.path=.specify/skills/internal/self-improvement/SKILL.md
file.258.verdict=skipped
file.258.reason=non-code-file
file.259.path=.specify/skills/internal/study-kb/SKILL.md
file.259.verdict=skipped
file.259.reason=non-code-file
file.260.path=.specify/skills/internal/summarize-project/SKILL.md
file.260.verdict=skipped
file.260.reason=non-code-file
file.261.path=.specify/skills/internal/view-team/SKILL.md
file.261.verdict=skipped
file.261.reason=non-code-file
file.262.path=.specify/skills/merge-skills/SKILL.md
file.262.verdict=skipped
file.262.reason=non-code-file
file.263.path=.specify/skills/sdd-house-keeping/SKILL.md
file.263.verdict=skipped
file.263.reason=non-code-file
file.264.path=.specify/skills/sdd-loop-driver/SKILL.md
file.264.verdict=skipped
file.264.reason=non-code-file
file.265.path=.specify/skills/sdd-project-setup/SKILL.md
file.265.verdict=skipped
file.265.reason=non-code-file
file.266.path=.specify/skills/ssh-utils/SKILL.md
file.266.verdict=skipped
file.266.reason=non-code-file
file.267.path=.specify/skills/study-code/SKILL.md
file.267.verdict=skipped
file.267.reason=non-code-file
file.268.path=.specify/skills/study-online/SKILL.md
file.268.verdict=skipped
file.268.reason=non-code-file
file.269.path=.specify/specs/113-surface-interface-classification/checklists/requirements.md
file.269.verdict=skipped
file.269.reason=non-code-file
file.270.path=.specify/specs/113-surface-interface-classification/checklists/surface-interface-2026-11-28.md
file.270.verdict=skipped
file.270.reason=non-code-file
file.271.path=.specify/specs/113-surface-interface-classification/code-review.md
file.271.verdict=skipped
file.271.reason=non-code-file
file.272.path=.specify/specs/113-surface-interface-classification/contracts/human-facing-response.contract.md
file.272.verdict=skipped
file.272.reason=non-code-file
file.273.path=.specify/specs/113-surface-interface-classification/contracts/machine-facing-contract.contract.md
file.273.verdict=skipped
file.273.reason=non-code-file
file.274.path=.specify/specs/113-surface-interface-classification/contracts/marker-migration.contract.md
file.274.verdict=skipped
file.274.reason=non-code-file
file.275.path=.specify/specs/113-surface-interface-classification/contracts/rollout-zero-regression.contract.md
file.275.verdict=skipped
file.275.reason=non-code-file
file.276.path=.specify/specs/113-surface-interface-classification/contracts/surface-classification.contract.md
file.276.verdict=skipped
file.276.reason=non-code-file
file.277.path=.specify/specs/113-surface-interface-classification/contracts/surface-interface-checker.contract.md
file.277.verdict=skipped
file.277.reason=non-code-file
file.278.path=.specify/specs/113-surface-interface-classification/coverage-baseline.txt
file.278.verdict=skipped
file.278.reason=non-code-file
file.279.path=.specify/specs/113-surface-interface-classification/data-model.md
file.279.verdict=skipped
file.279.reason=non-code-file
file.280.path=.specify/specs/113-surface-interface-classification/feature-ref.md
file.280.verdict=skipped
file.280.reason=non-code-file
file.281.path=.specify/specs/113-surface-interface-classification/notes/pre-change-measurements.md
file.281.verdict=skipped
file.281.reason=non-code-file
file.282.path=.specify/specs/113-surface-interface-classification/notes/quickstart-run.md
file.282.verdict=skipped
file.282.reason=non-code-file
file.283.path=.specify/specs/113-surface-interface-classification/notes/red-first-evidence.md
file.283.verdict=skipped
file.283.reason=non-code-file
file.284.path=.specify/specs/113-surface-interface-classification/plan.md
file.284.verdict=skipped
file.284.reason=non-code-file
file.285.path=.specify/specs/113-surface-interface-classification/quickstart.md
file.285.verdict=skipped
file.285.reason=non-code-file
file.286.path=.specify/specs/113-surface-interface-classification/requirements.md
file.286.verdict=skipped
file.286.reason=non-code-file
file.287.path=.specify/specs/113-surface-interface-classification/research.md
file.287.verdict=skipped
file.287.reason=non-code-file
file.288.path=.specify/specs/113-surface-interface-classification/review.md
file.288.verdict=skipped
file.288.reason=non-code-file
file.289.path=.specify/specs/113-surface-interface-classification/tasks.md
file.289.verdict=skipped
file.289.reason=non-code-file
file.290.path=.specify/specs/113-surface-interface-classification/test-evidence/analyze-report-20261128.md
file.290.verdict=skipped
file.290.reason=non-code-file
file.291.path=.specify/specs/113-surface-interface-classification/test-evidence/analyze2-report-20261128.md
file.291.verdict=skipped
file.291.reason=non-code-file
file.292.path=.specify/specs/113-surface-interface-classification/test-evidence/analyze3-report-20261128.md
file.292.verdict=skipped
file.292.reason=non-code-file
file.293.path=.specify/specs/113-surface-interface-classification/test-evidence/checklist-exec-quant.txt
file.293.verdict=skipped
file.293.reason=non-code-file
file.294.path=.specify/specs/113-surface-interface-classification/test-evidence/checklist-feedback-record.txt
file.294.verdict=skipped
file.294.reason=non-code-file
file.295.path=.specify/specs/113-surface-interface-classification/test-evidence/checklist-run-determination.txt
file.295.verdict=skipped
file.295.reason=non-code-file
file.296.path=.specify/specs/113-surface-interface-classification/test-evidence/checklist-stage-2026-11-28.md
file.296.verdict=skipped
file.296.reason=non-code-file
file.297.path=.specify/specs/113-surface-interface-classification/test-evidence/clarify-pre-analyze.txt
file.297.verdict=skipped
file.297.reason=non-code-file
file.298.path=.specify/specs/113-surface-interface-classification/test-evidence/clarify-validator.txt
file.298.verdict=skipped
file.298.reason=non-code-file
file.299.path=.specify/specs/113-surface-interface-classification/test-evidence/decomposition-tasks.txt
file.299.verdict=skipped
file.299.reason=non-code-file
file.300.path=.specify/specs/113-surface-interface-classification/test-evidence/foundational-green.txt
file.300.verdict=skipped
file.300.reason=non-code-file
file.301.path=.specify/specs/113-surface-interface-classification/test-evidence/full-baseline-clean-names.txt
file.301.verdict=skipped
file.301.reason=non-code-file
file.302.path=.specify/specs/113-surface-interface-classification/test-evidence/full-final-names.txt
file.302.verdict=skipped
file.302.reason=non-code-file
file.303.path=.specify/specs/113-surface-interface-classification/test-evidence/full-suite-final.txt
file.303.verdict=skipped
file.303.reason=non-code-file
file.304.path=.specify/specs/113-surface-interface-classification/test-evidence/full-suite-repair-rerun.txt
file.304.verdict=skipped
file.304.reason=non-code-file
file.305.path=.specify/specs/113-surface-interface-classification/test-evidence/full-suite-repair.txt
file.305.verdict=skipped
file.305.reason=non-code-file
file.306.path=.specify/specs/113-surface-interface-classification/test-evidence/machine-contract-diff.txt
file.306.verdict=skipped
file.306.reason=non-code-file
file.307.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-audit.md
file.307.verdict=skipped
file.307.reason=non-code-file
file.308.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-baseline-copies.txt
file.308.verdict=skipped
file.308.reason=non-code-file
file.309.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-baseline-flowclass.txt
file.309.verdict=skipped
file.309.reason=non-code-file
file.310.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-baseline-mirrors.txt
file.310.verdict=skipped
file.310.reason=non-code-file
file.311.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-equivalence.txt
file.311.verdict=skipped
file.311.reason=non-code-file
file.312.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-exec-quant.txt
file.312.verdict=skipped
file.312.reason=non-code-file
file.313.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-feedback-record.txt
file.313.verdict=skipped
file.313.reason=non-code-file
file.314.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-integrity.txt
file.314.verdict=skipped
file.314.reason=non-code-file
file.315.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-pre-analyze-requirements.txt
file.315.verdict=skipped
file.315.reason=non-code-file
file.316.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-requirements-validator.txt
file.316.verdict=skipped
file.316.reason=non-code-file
file.317.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-run-determination.txt
file.317.verdict=skipped
file.317.reason=non-code-file
file.318.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-stage-2026-11-28.md
file.318.verdict=skipped
file.318.reason=non-code-file
file.319.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-tensions.txt
file.319.verdict=skipped
file.319.reason=non-code-file
file.320.path=.specify/specs/113-surface-interface-classification/test-evidence/plan-tests-collect.txt
file.320.verdict=skipped
file.320.reason=non-code-file
file.321.path=.specify/specs/113-surface-interface-classification/test-evidence/pre-analyze-plan.json
file.321.verdict=skipped
file.321.reason=non-code-file
file.322.path=.specify/specs/113-surface-interface-classification/test-evidence/pre-analyze-plan.txt
file.322.verdict=skipped
file.322.reason=non-code-file
file.323.path=.specify/specs/113-surface-interface-classification/test-evidence/pre-analyze-requirements.json
file.323.verdict=skipped
file.323.reason=non-code-file
file.324.path=.specify/specs/113-surface-interface-classification/test-evidence/pre-analyze-requirements.txt
file.324.verdict=skipped
file.324.reason=non-code-file
file.325.path=.specify/specs/113-surface-interface-classification/test-evidence/pre-analyze-tasks.json
file.325.verdict=skipped
file.325.reason=non-code-file
file.326.path=.specify/specs/113-surface-interface-classification/test-evidence/pre-analyze-tasks.txt
file.326.verdict=skipped
file.326.reason=non-code-file
file.327.path=.specify/specs/113-surface-interface-classification/test-evidence/regression.txt
file.327.verdict=skipped
file.327.reason=non-code-file
file.328.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-1-20261128.md
file.328.verdict=skipped
file.328.reason=non-code-file
file.329.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-1-pre-analyze-plan.txt
file.329.verdict=skipped
file.329.reason=non-code-file
file.330.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-1-pre-analyze-tasks.txt
file.330.verdict=skipped
file.330.reason=non-code-file
file.331.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-1-requirements-validator.txt
file.331.verdict=skipped
file.331.reason=non-code-file
file.332.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-1-tasks-validator.txt
file.332.verdict=skipped
file.332.reason=non-code-file
file.333.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-2-pre-analyze-plan.txt
file.333.verdict=skipped
file.333.reason=non-code-file
file.334.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-2-pre-analyze-tasks.txt
file.334.verdict=skipped
file.334.reason=non-code-file
file.335.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-2-recheck-20261128.md
file.335.verdict=skipped
file.335.reason=non-code-file
file.336.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-2-requirements-validator.txt
file.336.verdict=skipped
file.336.reason=non-code-file
file.337.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-2-tasks-validator.txt
file.337.verdict=skipped
file.337.reason=non-code-file
file.338.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-3-20261128.md
file.338.verdict=skipped
file.338.reason=non-code-file
file.339.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-3-pre-analyze-plan.txt
file.339.verdict=skipped
file.339.reason=non-code-file
file.340.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-3-pre-analyze-tasks.txt
file.340.verdict=skipped
file.340.reason=non-code-file
file.341.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-3-requirements-validator.txt
file.341.verdict=skipped
file.341.reason=non-code-file
file.342.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-3-tasks-validator.txt
file.342.verdict=skipped
file.342.reason=non-code-file
file.343.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-closeout-check.txt
file.343.verdict=skipped
file.343.reason=non-code-file
file.344.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-closeout-confirm.txt
file.344.verdict=skipped
file.344.reason=non-code-file
file.345.path=.specify/specs/113-surface-interface-classification/test-evidence/repair-validate-tasks.txt
file.345.verdict=skipped
file.345.reason=non-code-file
file.346.path=.specify/specs/113-surface-interface-classification/test-evidence/requirements-validator.txt
file.346.verdict=skipped
file.346.reason=non-code-file
file.347.path=.specify/specs/113-surface-interface-classification/test-evidence/review-arc-entry-state.txt
file.347.verdict=skipped
file.347.reason=non-code-file
file.348.path=.specify/specs/113-surface-interface-classification/test-evidence/review-arc-first-block.txt
file.348.verdict=skipped
file.348.reason=non-code-file
file.349.path=.specify/specs/113-surface-interface-classification/test-evidence/review-arc.json
file.349.verdict=skipped
file.349.reason=non-code-file
file.350.path=.specify/specs/113-surface-interface-classification/test-evidence/review-checker.txt
file.350.verdict=skipped
file.350.reason=non-code-file
file.351.path=.specify/specs/113-surface-interface-classification/test-evidence/review-regression-baseline-names.txt
file.351.verdict=skipped
file.351.reason=non-code-file
file.352.path=.specify/specs/113-surface-interface-classification/test-evidence/review-regression-diff.txt
file.352.verdict=skipped
file.352.reason=non-code-file
file.353.path=.specify/specs/113-surface-interface-classification/test-evidence/review-regression-failed-names.txt
file.353.verdict=skipped
file.353.reason=non-code-file
file.354.path=.specify/specs/113-surface-interface-classification/test-evidence/review-regression.txt
file.354.verdict=skipped
file.354.reason=non-code-file
file.355.path=.specify/specs/113-surface-interface-classification/test-evidence/review-repair-20261128.md
file.355.verdict=skipped
file.355.reason=non-code-file
file.356.path=.specify/specs/113-surface-interface-classification/test-evidence/review-sc004-pair.txt
file.356.verdict=skipped
file.356.reason=non-code-file
file.357.path=.specify/specs/113-surface-interface-classification/test-evidence/review-smoke.txt
file.357.verdict=skipped
file.357.reason=non-code-file
file.358.path=.specify/specs/113-surface-interface-classification/test-evidence/review-validators.txt
file.358.verdict=skipped
file.358.reason=non-code-file
file.359.path=.specify/specs/113-surface-interface-classification/test-evidence/rollout-B0.md
file.359.verdict=skipped
file.359.reason=non-code-file
file.360.path=.specify/specs/113-surface-interface-classification/test-evidence/rollout-B1-classification.txt
file.360.verdict=skipped
file.360.reason=non-code-file
file.361.path=.specify/specs/113-surface-interface-classification/test-evidence/rollout-B1-inventory.txt
file.361.verdict=skipped
file.361.reason=non-code-file
file.362.path=.specify/specs/113-surface-interface-classification/test-evidence/rollout-B1.md
file.362.verdict=skipped
file.362.reason=non-code-file
file.363.path=.specify/specs/113-surface-interface-classification/test-evidence/rollout-B2.md
file.363.verdict=skipped
file.363.reason=non-code-file
file.364.path=.specify/specs/113-surface-interface-classification/test-evidence/rollout-B3.md
file.364.verdict=skipped
file.364.reason=non-code-file
file.365.path=.specify/specs/113-surface-interface-classification/test-evidence/rollout-B4.md
file.365.verdict=skipped
file.365.reason=non-code-file
file.366.path=.specify/specs/113-surface-interface-classification/test-evidence/rollout-final.txt
file.366.verdict=skipped
file.366.reason=non-code-file
file.367.path=.specify/specs/113-surface-interface-classification/test-evidence/scan-confirmation-gates-baseline.txt
file.367.verdict=skipped
file.367.reason=non-code-file
file.368.path=.specify/specs/113-surface-interface-classification/test-evidence/tasks-exec-quant.txt
file.368.verdict=skipped
file.368.reason=non-code-file
file.369.path=.specify/specs/113-surface-interface-classification/test-evidence/tasks-feedback-record.txt
file.369.verdict=skipped
file.369.reason=non-code-file
file.370.path=.specify/specs/113-surface-interface-classification/test-evidence/tasks-run-determination.txt
file.370.verdict=skipped
file.370.reason=non-code-file
file.371.path=.specify/specs/113-surface-interface-classification/test-evidence/tasks-stage-2026-11-28.md
file.371.verdict=skipped
file.371.reason=non-code-file
file.372.path=.specify/specs/113-surface-interface-classification/test-evidence/tasks-validator.txt
file.372.verdict=skipped
file.372.reason=non-code-file
file.373.path=.specify/specs/113-surface-interface-classification/test-evidence/us1-green.txt
file.373.verdict=skipped
file.373.reason=non-code-file
file.374.path=.specify/specs/113-surface-interface-classification/test-evidence/us3-green.txt
file.374.verdict=skipped
file.374.reason=non-code-file
file.375.path=.specify/specs/113-surface-interface-classification/test-evidence/us4-green.txt
file.375.verdict=skipped
file.375.reason=non-code-file
file.376.path=.specify/specs/113-surface-interface-classification/test-evidence/verification-input.md
file.376.verdict=skipped
file.376.reason=non-code-file
file.377.path=.specify/specs/113-surface-interface-classification/test-evidence/workspace-plan-check.txt
file.377.verdict=skipped
file.377.reason=non-code-file
file.378.path=.specify/specs/113-surface-interface-classification/test-evidence/workspace-plan.json
file.378.verdict=skipped
file.378.reason=non-code-file
file.379.path=.specify/specs/113-surface-interface-classification/test-evidence/workspace-tasks.json
file.379.verdict=skipped
file.379.reason=non-code-file
file.380.path=.specify/specs/113-surface-interface-classification/verification.md
file.380.verdict=skipped
file.380.reason=non-code-file
file.381.path=.specify/templates/constitution-template.md
file.381.verdict=skipped
file.381.reason=non-code-file
file.382.path=.specify/templates/instructions-template.md
file.382.verdict=skipped
file.382.reason=non-code-file
file.383.path=.specify/templates/skills-template.md
file.383.verdict=skipped
file.383.reason=non-code-file
file.384.path=.specify/templates/skills.md
file.384.verdict=skipped
file.384.reason=non-code-file
file.385.path=docs/concepts/surface-interface.md
file.385.verdict=skipped
file.385.reason=non-code-file
file.386.path=docs/reference/commands/agents.md
file.386.verdict=skipped
file.386.reason=non-code-file
file.387.path=docs/reference/commands/analyze.md
file.387.verdict=skipped
file.387.reason=non-code-file
file.388.path=docs/reference/commands/anchor.md
file.388.verdict=skipped
file.388.reason=non-code-file
file.389.path=docs/reference/commands/checklist.md
file.389.verdict=skipped
file.389.reason=non-code-file
file.390.path=docs/reference/commands/clarify.md
file.390.verdict=skipped
file.390.reason=non-code-file
file.391.path=docs/reference/commands/constitution.md
file.391.verdict=skipped
file.391.reason=non-code-file
file.392.path=docs/reference/commands/decide.md
file.392.verdict=skipped
file.392.reason=non-code-file
file.393.path=docs/reference/commands/derive.md
file.393.verdict=skipped
file.393.reason=non-code-file
file.394.path=docs/reference/commands/docs.md
file.394.verdict=skipped
file.394.reason=non-code-file
file.395.path=docs/reference/commands/feature.md
file.395.verdict=skipped
file.395.reason=non-code-file
file.396.path=docs/reference/commands/feedback.md
file.396.verdict=skipped
file.396.reason=non-code-file
file.397.path=docs/reference/commands/goal.md
file.397.verdict=skipped
file.397.reason=non-code-file
file.398.path=docs/reference/commands/history.md
file.398.verdict=skipped
file.398.reason=non-code-file
file.399.path=docs/reference/commands/humanize.md
file.399.verdict=skipped
file.399.reason=non-code-file
file.400.path=docs/reference/commands/implement.md
file.400.verdict=skipped
file.400.reason=non-code-file
file.401.path=docs/reference/commands/improve.md
file.401.verdict=skipped
file.401.reason=non-code-file
file.402.path=docs/reference/commands/instructions.md
file.402.verdict=skipped
file.402.reason=non-code-file
file.403.path=docs/reference/commands/interview.md
file.403.verdict=skipped
file.403.reason=non-code-file
file.404.path=docs/reference/commands/migrate.md
file.404.verdict=skipped
file.404.reason=non-code-file
file.405.path=docs/reference/commands/plan.md
file.405.verdict=skipped
file.405.reason=non-code-file
file.406.path=docs/reference/commands/requirements.md
file.406.verdict=skipped
file.406.reason=non-code-file
file.407.path=docs/reference/commands/research.md
file.407.verdict=skipped
file.407.reason=non-code-file
file.408.path=docs/reference/commands/review.md
file.408.verdict=skipped
file.408.reason=non-code-file
file.409.path=docs/reference/commands/sanitize.md
file.409.verdict=skipped
file.409.reason=non-code-file
file.410.path=docs/reference/commands/seal.md
file.410.verdict=skipped
file.410.reason=non-code-file
file.411.path=docs/reference/commands/session.md
file.411.verdict=skipped
file.411.reason=non-code-file
file.412.path=docs/reference/commands/skills.md
file.412.verdict=skipped
file.412.reason=non-code-file
file.413.path=docs/reference/commands/tasks.md
file.413.verdict=skipped
file.413.reason=non-code-file
file.414.path=docs/reference/commands/team.md
file.414.verdict=skipped
file.414.reason=non-code-file
file.415.path=docs/reference/commands/todo.md
file.415.verdict=skipped
file.415.reason=non-code-file
file.416.path=docs/reference/commands/tools.md
file.416.verdict=skipped
file.416.reason=non-code-file
file.417.path=docs/reference/skills/specification.md
file.417.verdict=skipped
file.417.reason=non-code-file
file.418.path=scripts/bash/generate-instructions.sh
file.418.verdict=reviewed
file.419.path=scripts/python/script-interface-check.py
file.419.verdict=reviewed
file.420.path=scripts/python/script_interface_cli.py
file.420.verdict=reviewed
file.421.path=scripts/python/surface-interface-check.py
file.421.verdict=reviewed
file.422.path=shared/definitions/framework-map.md
file.422.verdict=skipped
file.422.reason=non-code-file
file.423.path=shared/definitions/script-interface-definitions.md
file.423.verdict=skipped
file.423.reason=non-code-file
file.424.path=shared/definitions/surface-interface-definitions.md
file.424.verdict=skipped
file.424.reason=non-code-file
file.425.path=skills/external/coaching-skills/SKILL.md
file.425.verdict=skipped
file.425.reason=non-code-file
file.426.path=skills/external/create-docs/SKILL.md
file.426.verdict=skipped
file.426.reason=non-code-file
file.427.path=skills/external/create-pages/SKILL.md
file.427.verdict=skipped
file.427.reason=non-code-file
file.428.path=skills/external/create-skills/SKILL.md
file.428.verdict=skipped
file.428.reason=non-code-file
file.429.path=skills/external/database-utils/SKILL.md
file.429.verdict=skipped
file.429.reason=non-code-file
file.430.path=skills/external/document-utils/SKILL.md
file.430.verdict=skipped
file.430.reason=non-code-file
file.431.path=skills/external/draw-diagram/SKILL.md
file.431.verdict=skipped
file.431.reason=non-code-file
file.432.path=skills/external/git-utils/SKILL.md
file.432.verdict=skipped
file.432.reason=non-code-file
file.433.path=skills/external/humanize-conclusion/SKILL.md
file.433.verdict=skipped
file.433.reason=non-code-file
file.434.path=skills/external/humanize-conclusion/references/report-shape.md
file.434.verdict=skipped
file.434.reason=non-code-file
file.435.path=skills/external/humanize-conclusion/references/run-mode.md
file.435.verdict=skipped
file.435.reason=non-code-file
file.436.path=skills/external/improve-docs/SKILL.md
file.436.verdict=skipped
file.436.reason=non-code-file
file.437.path=skills/external/improve-skills/SKILL.md
file.437.verdict=skipped
file.437.reason=non-code-file
file.438.path=skills/external/merge-skills/SKILL.md
file.438.verdict=skipped
file.438.reason=non-code-file
file.439.path=skills/external/sdd-house-keeping/SKILL.md
file.439.verdict=skipped
file.439.reason=non-code-file
file.440.path=skills/external/sdd-loop-driver/SKILL.md
file.440.verdict=skipped
file.440.reason=non-code-file
file.441.path=skills/external/sdd-project-setup/SKILL.md
file.441.verdict=skipped
file.441.reason=non-code-file
file.442.path=skills/external/ssh-utils/SKILL.md
file.442.verdict=skipped
file.442.reason=non-code-file
file.443.path=skills/external/study-code/SKILL.md
file.443.verdict=skipped
file.443.reason=non-code-file
file.444.path=skills/external/study-online/SKILL.md
file.444.verdict=skipped
file.444.reason=non-code-file
file.445.path=skills/internal/analyze-artifacts/SKILL.md
file.445.verdict=skipped
file.445.reason=non-code-file
file.446.path=skills/internal/archive-session/SKILL.md
file.446.verdict=skipped
file.446.reason=non-code-file
file.447.path=skills/internal/clarify-artifact/SKILL.md
file.447.verdict=skipped
file.447.reason=non-code-file
file.448.path=skills/internal/code-review/SKILL.md
file.448.verdict=skipped
file.448.reason=non-code-file
file.449.path=skills/internal/collect-evidence/SKILL.md
file.449.verdict=skipped
file.449.reason=non-code-file
file.450.path=skills/internal/create-agent/SKILL.md
file.450.verdict=skipped
file.450.reason=non-code-file
file.451.path=skills/internal/create-checklist/SKILL.md
file.451.verdict=skipped
file.451.reason=non-code-file
file.452.path=skills/internal/create-plan/SKILL.md
file.452.verdict=skipped
file.452.reason=non-code-file
file.453.path=skills/internal/create-requirements/SKILL.md
file.453.verdict=skipped
file.453.reason=non-code-file
file.454.path=skills/internal/create-tasks/SKILL.md
file.454.verdict=skipped
file.454.reason=non-code-file
file.455.path=skills/internal/create-team/SKILL.md
file.455.verdict=skipped
file.455.reason=non-code-file
file.456.path=skills/internal/create-tools/SKILL.md
file.456.verdict=skipped
file.456.reason=non-code-file
file.457.path=skills/internal/debt-audit/SKILL.md
file.457.verdict=skipped
file.457.reason=non-code-file
file.458.path=skills/internal/decide-batch/SKILL.md
file.458.verdict=skipped
file.458.reason=non-code-file
file.459.path=skills/internal/derive-architecture/SKILL.md
file.459.verdict=skipped
file.459.reason=non-code-file
file.460.path=skills/internal/implement-feature/SKILL.md
file.460.verdict=skipped
file.460.reason=non-code-file
file.461.path=skills/internal/improve-agent/SKILL.md
file.461.verdict=skipped
file.461.reason=non-code-file
file.462.path=skills/internal/improve-team/SKILL.md
file.462.verdict=skipped
file.462.reason=non-code-file
file.463.path=skills/internal/improve-tools/SKILL.md
file.463.verdict=skipped
file.463.reason=non-code-file
file.464.path=skills/internal/manage-agents/SKILL.md
file.464.verdict=skipped
file.464.reason=non-code-file
file.465.path=skills/internal/manage-anchor/SKILL.md
file.465.verdict=skipped
file.465.reason=non-code-file
file.466.path=skills/internal/manage-constitution/SKILL.md
file.466.verdict=skipped
file.466.reason=non-code-file
file.467.path=skills/internal/manage-features/SKILL.md
file.467.verdict=skipped
file.467.reason=non-code-file
file.468.path=skills/internal/manage-feedback/SKILL.md
file.468.verdict=skipped
file.468.reason=non-code-file
file.469.path=skills/internal/manage-goal/SKILL.md
file.469.verdict=skipped
file.469.reason=non-code-file
file.470.path=skills/internal/manage-history/SKILL.md
file.470.verdict=skipped
file.470.reason=non-code-file
file.471.path=skills/internal/manage-instructions/SKILL.md
file.471.verdict=skipped
file.471.reason=non-code-file
file.472.path=skills/internal/manage-todo/SKILL.md
file.472.verdict=skipped
file.472.reason=non-code-file
file.473.path=skills/internal/memory-recall/SKILL.md
file.473.verdict=skipped
file.473.reason=non-code-file
file.474.path=skills/internal/memory-record/SKILL.md
file.474.verdict=skipped
file.474.reason=non-code-file
file.475.path=skills/internal/research-feature/SKILL.md
file.475.verdict=skipped
file.475.reason=non-code-file
file.476.path=skills/internal/review-feature-quality/SKILL.md
file.476.verdict=skipped
file.476.reason=non-code-file
file.477.path=skills/internal/review-sdd-process/SKILL.md
file.477.verdict=skipped
file.477.reason=non-code-file
file.478.path=skills/internal/run-agent/SKILL.md
file.478.verdict=skipped
file.478.reason=non-code-file
file.479.path=skills/internal/run-interview/SKILL.md
file.479.verdict=skipped
file.479.reason=non-code-file
file.480.path=skills/internal/run-skills/SKILL.md
file.480.verdict=skipped
file.480.reason=non-code-file
file.481.path=skills/internal/run-team/SKILL.md
file.481.verdict=skipped
file.481.reason=non-code-file
file.482.path=skills/internal/sanitize-materials/SKILL.md
file.482.verdict=skipped
file.482.reason=non-code-file
file.483.path=skills/internal/seal-artifact/SKILL.md
file.483.verdict=skipped
file.483.reason=non-code-file
file.484.path=skills/internal/self-improvement/SKILL.md
file.484.verdict=skipped
file.484.reason=non-code-file
file.485.path=skills/internal/study-kb/SKILL.md
file.485.verdict=skipped
file.485.reason=non-code-file
file.486.path=skills/internal/summarize-project/SKILL.md
file.486.verdict=skipped
file.486.reason=non-code-file
file.487.path=skills/internal/view-team/SKILL.md
file.487.verdict=skipped
file.487.reason=non-code-file
file.488.path=src/specify_cli/__init__.py
file.488.verdict=reviewed
file.489.path=templates/commands/agents.md
file.489.verdict=skipped
file.489.reason=non-code-file
file.490.path=templates/commands/analyze.md
file.490.verdict=skipped
file.490.reason=non-code-file
file.491.path=templates/commands/anchor.md
file.491.verdict=skipped
file.491.reason=non-code-file
file.492.path=templates/commands/checklist.md
file.492.verdict=skipped
file.492.reason=non-code-file
file.493.path=templates/commands/clarify.md
file.493.verdict=skipped
file.493.reason=non-code-file
file.494.path=templates/commands/constitution.md
file.494.verdict=skipped
file.494.reason=non-code-file
file.495.path=templates/commands/decide.md
file.495.verdict=skipped
file.495.reason=non-code-file
file.496.path=templates/commands/derive.md
file.496.verdict=skipped
file.496.reason=non-code-file
file.497.path=templates/commands/docs.md
file.497.verdict=skipped
file.497.reason=non-code-file
file.498.path=templates/commands/feature.md
file.498.verdict=skipped
file.498.reason=non-code-file
file.499.path=templates/commands/feedback.md
file.499.verdict=skipped
file.499.reason=non-code-file
file.500.path=templates/commands/goal.md
file.500.verdict=skipped
file.500.reason=non-code-file
file.501.path=templates/commands/history.md
file.501.verdict=skipped
file.501.reason=non-code-file
file.502.path=templates/commands/humanize.md
file.502.verdict=skipped
file.502.reason=non-code-file
file.503.path=templates/commands/implement.md
file.503.verdict=skipped
file.503.reason=non-code-file
file.504.path=templates/commands/improve.md
file.504.verdict=skipped
file.504.reason=non-code-file
file.505.path=templates/commands/instructions.md
file.505.verdict=skipped
file.505.reason=non-code-file
file.506.path=templates/commands/interview.md
file.506.verdict=skipped
file.506.reason=non-code-file
file.507.path=templates/commands/measure.md
file.507.verdict=skipped
file.507.reason=non-code-file
file.508.path=templates/commands/migrate.md
file.508.verdict=skipped
file.508.reason=non-code-file
file.509.path=templates/commands/plan.md
file.509.verdict=skipped
file.509.reason=non-code-file
file.510.path=templates/commands/requirements.md
file.510.verdict=skipped
file.510.reason=non-code-file
file.511.path=templates/commands/research.md
file.511.verdict=skipped
file.511.reason=non-code-file
file.512.path=templates/commands/review.md
file.512.verdict=skipped
file.512.reason=non-code-file
file.513.path=templates/commands/sanitize.md
file.513.verdict=skipped
file.513.reason=non-code-file
file.514.path=templates/commands/seal.md
file.514.verdict=skipped
file.514.reason=non-code-file
file.515.path=templates/commands/session.md
file.515.verdict=skipped
file.515.reason=non-code-file
file.516.path=templates/commands/skills.md
file.516.verdict=skipped
file.516.reason=non-code-file
file.517.path=templates/commands/status.md
file.517.verdict=skipped
file.517.reason=non-code-file
file.518.path=templates/commands/tasks.md
file.518.verdict=skipped
file.518.reason=non-code-file
file.519.path=templates/commands/team.md
file.519.verdict=skipped
file.519.reason=non-code-file
file.520.path=templates/commands/todo.md
file.520.verdict=skipped
file.520.reason=non-code-file
file.521.path=templates/commands/tools.md
file.521.verdict=skipped
file.521.reason=non-code-file
file.522.path=templates/constitution-template.md
file.522.verdict=skipped
file.522.reason=non-code-file
file.523.path=templates/instructions-template.md
file.523.verdict=skipped
file.523.reason=non-code-file
file.524.path=templates/skills-template.md
file.524.verdict=skipped
file.524.reason=non-code-file
file.525.path=templates/skills.md
file.525.verdict=skipped
file.525.reason=non-code-file
file.526.path=tests/contract/test_constitution_double_landing.py
file.526.verdict=reviewed
file.527.path=tests/contract/test_decision_governance_contracts.py
file.527.verdict=reviewed
file.528.path=tests/contract/test_docs_command_template.py
file.528.verdict=reviewed
file.529.path=tests/contract/test_expression_gate_wiring.py
file.529.verdict=reviewed
file.530.path=tests/contract/test_fast_fail_discipline.py
file.530.verdict=reviewed
file.531.path=tests/contract/test_humanize_command_surface.py
file.531.verdict=reviewed
file.532.path=tests/contract/test_humanize_session_summary.py
file.532.verdict=reviewed
file.533.path=tests/contract/test_marker_migration_equivalence.py
file.533.verdict=reviewed
file.534.path=tests/contract/test_migrate_template.py
file.534.verdict=reviewed
file.535.path=tests/contract/test_non_regression_070.py
file.535.verdict=reviewed
file.536.path=tests/contract/test_qoder_command_frontmatter.py
file.536.verdict=reviewed
file.537.path=tests/contract/test_script_interface_contract.py
file.537.verdict=reviewed
file.538.path=tests/contract/test_sdd_house_keeping_skill.py
file.538.verdict=reviewed
file.539.path=tests/contract/test_sdd_loop_driver_skill.py
file.539.verdict=reviewed
file.540.path=tests/contract/test_sdd_project_setup_skill.py
file.540.verdict=reviewed
file.541.path=tests/contract/test_stage_class_wiring.py
file.541.verdict=reviewed
file.542.path=tests/contract/test_surface_interface_contract.py
file.542.verdict=reviewed
file.543.path=tests/contract/test_surface_interface_declarations.py
file.543.verdict=reviewed
file.544.path=tests/contract/test_team_view_degradation_contract.py
file.544.verdict=reviewed
file.545.path=tests/fixtures/surface-classification/client-disagreement/.claude/commands/speckit.plan.md
file.545.verdict=skipped
file.545.reason=non-code-file
file.546.path=tests/fixtures/surface-classification/client-disagreement/.claude/commands/speckit.tasks.md
file.546.verdict=skipped
file.546.reason=non-code-file
file.547.path=tests/fixtures/surface-classification/client-disagreement/.gitkeep
file.547.verdict=skipped
file.547.reason=non-code-file
file.548.path=tests/fixtures/surface-classification/client-disagreement/.qoder/commands/speckit.plan.md
file.548.verdict=skipped
file.548.reason=non-code-file
file.549.path=tests/fixtures/surface-classification/client-disagreement/.qoder/commands/speckit.tasks.md
file.549.verdict=skipped
file.549.reason=non-code-file
file.550.path=tests/fixtures/surface-classification/client-disagreement/.specify/skills/alpha/SKILL.md
file.550.verdict=skipped
file.550.reason=non-code-file
file.551.path=tests/fixtures/surface-classification/client-disagreement/.specify/skills/internal/beta/SKILL.md
file.551.verdict=skipped
file.551.reason=non-code-file
file.552.path=tests/fixtures/surface-classification/command-entry/.gitkeep
file.552.verdict=skipped
file.552.reason=non-code-file
file.553.path=tests/fixtures/surface-classification/command-entry/skills/external/beta/SKILL.md
file.553.verdict=skipped
file.553.reason=non-code-file
file.554.path=tests/fixtures/surface-classification/command-entry/skills/internal/gamma/SKILL.md
file.554.verdict=skipped
file.554.reason=non-code-file
file.555.path=tests/fixtures/surface-classification/command-entry/templates/commands/alpha.md
file.555.verdict=skipped
file.555.reason=non-code-file
file.556.path=tests/fixtures/surface-classification/control/.gitkeep
file.556.verdict=skipped
file.556.reason=non-code-file
file.557.path=tests/fixtures/surface-classification/control/skills/external/alpha/SKILL.md
file.557.verdict=skipped
file.557.reason=non-code-file
file.558.path=tests/fixtures/surface-classification/control/skills/internal/beta/SKILL.md
file.558.verdict=skipped
file.558.reason=non-code-file
file.559.path=tests/fixtures/surface-classification/control/templates/commands/plan.md
file.559.verdict=skipped
file.559.reason=non-code-file
file.560.path=tests/fixtures/surface-classification/control/templates/commands/tasks.md
file.560.verdict=skipped
file.560.reason=non-code-file
file.561.path=tests/fixtures/surface-classification/dangling/.gitkeep
file.561.verdict=skipped
file.561.reason=non-code-file
file.562.path=tests/fixtures/surface-classification/dangling/skills/external/beta/SKILL.md
file.562.verdict=skipped
file.562.reason=non-code-file
file.563.path=tests/fixtures/surface-classification/dangling/skills/external/beta/references/old-surface.md
file.563.verdict=skipped
file.563.reason=non-code-file
file.564.path=tests/fixtures/surface-classification/dangling/skills/internal/gamma/SKILL.md
file.564.verdict=skipped
file.564.reason=non-code-file
file.565.path=tests/fixtures/surface-classification/dangling/templates/commands/alpha.md
file.565.verdict=skipped
file.565.reason=non-code-file
file.566.path=tests/fixtures/surface-classification/duplicate/.gitkeep
file.566.verdict=skipped
file.566.reason=non-code-file
file.567.path=tests/fixtures/surface-classification/duplicate/skills/external/beta/SKILL.md
file.567.verdict=skipped
file.567.reason=non-code-file
file.568.path=tests/fixtures/surface-classification/duplicate/skills/internal/gamma/SKILL.md
file.568.verdict=skipped
file.568.reason=non-code-file
file.569.path=tests/fixtures/surface-classification/duplicate/templates/commands/alpha.md
file.569.verdict=skipped
file.569.reason=non-code-file
file.570.path=tests/fixtures/surface-classification/humanize-empty/.gitkeep
file.570.verdict=skipped
file.570.reason=non-code-file
file.571.path=tests/fixtures/surface-classification/humanize-empty/expected-summary.md
file.571.verdict=skipped
file.571.reason=non-code-file
file.572.path=tests/fixtures/surface-classification/humanize-empty/session.md
file.572.verdict=skipped
file.572.reason=non-code-file
file.573.path=tests/fixtures/surface-classification/humanize-populated/.gitkeep
file.573.verdict=skipped
file.573.reason=non-code-file
file.574.path=tests/fixtures/surface-classification/humanize-populated/expected-summary.md
file.574.verdict=skipped
file.574.reason=non-code-file
file.575.path=tests/fixtures/surface-classification/humanize-populated/session.md
file.575.verdict=skipped
file.575.reason=non-code-file
file.576.path=tests/fixtures/surface-classification/internal-addressing/.gitkeep
file.576.verdict=skipped
file.576.reason=non-code-file
file.577.path=tests/fixtures/surface-classification/internal-addressing/channels.md
file.577.verdict=skipped
file.577.reason=non-code-file
file.578.path=tests/fixtures/surface-classification/internal-addressing/skills/external/alpha/SKILL.md
file.578.verdict=skipped
file.578.reason=non-code-file
file.579.path=tests/fixtures/surface-classification/internal-addressing/skills/internal/create-plan/SKILL.md
file.579.verdict=skipped
file.579.reason=non-code-file
file.580.path=tests/fixtures/surface-classification/internal-addressing/templates/commands/plan.md
file.580.verdict=skipped
file.580.reason=non-code-file
file.581.path=tests/fixtures/surface-classification/invalid/.gitkeep
file.581.verdict=skipped
file.581.reason=non-code-file
file.582.path=tests/fixtures/surface-classification/invalid/skills/external/beta/SKILL.md
file.582.verdict=skipped
file.582.reason=non-code-file
file.583.path=tests/fixtures/surface-classification/invalid/skills/internal/gamma/SKILL.md
file.583.verdict=skipped
file.583.reason=non-code-file
file.584.path=tests/fixtures/surface-classification/invalid/templates/commands/alpha.md
file.584.verdict=skipped
file.584.reason=non-code-file
file.585.path=tests/fixtures/surface-classification/layer-conflict/.gitkeep
file.585.verdict=skipped
file.585.reason=non-code-file
file.586.path=tests/fixtures/surface-classification/layer-conflict/skills/external/beta/SKILL.md
file.586.verdict=skipped
file.586.reason=non-code-file
file.587.path=tests/fixtures/surface-classification/layer-conflict/skills/internal/gamma/SKILL.md
file.587.verdict=skipped
file.587.reason=non-code-file
file.588.path=tests/fixtures/surface-classification/layer-conflict/templates/commands/alpha.md
file.588.verdict=skipped
file.588.reason=non-code-file
file.589.path=tests/fixtures/surface-classification/missing/.gitkeep
file.589.verdict=skipped
file.589.reason=non-code-file
file.590.path=tests/fixtures/surface-classification/missing/skills/external/beta/SKILL.md
file.590.verdict=skipped
file.590.reason=non-code-file
file.591.path=tests/fixtures/surface-classification/missing/skills/internal/gamma/SKILL.md
file.591.verdict=skipped
file.591.reason=non-code-file
file.592.path=tests/fixtures/surface-classification/missing/templates/commands/alpha.md
file.592.verdict=skipped
file.592.reason=non-code-file
file.593.path=tests/fixtures/surface-classification/truncated/.gitkeep
file.593.verdict=skipped
file.593.reason=non-code-file
file.594.path=tests/fixtures/surface-classification/truncated/skills/external/beta/SKILL.md
file.594.verdict=skipped
file.594.reason=non-code-file
file.595.path=tests/fixtures/surface-classification/truncated/skills/internal/gamma/SKILL.md
file.595.verdict=skipped
file.595.reason=non-code-file
file.596.path=tests/fixtures/surface-classification/truncated/templates/commands/.gitkeep
file.596.verdict=skipped
file.596.reason=non-code-file
file.597.path=tests/integration/test_docs_command_scenarios.py
file.597.verdict=reviewed
file.598.path=tests/unit/test_surface_interface_check.py
file.598.verdict=reviewed
<!-- coverage-receipt:end -->
