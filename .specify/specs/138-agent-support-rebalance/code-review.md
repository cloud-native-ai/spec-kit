# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `138-agent-support-rebalance` |
| **基准** | `db03723945320b464095f87d82b246b4b2451c6f` (`db0372394`) |
| **目标** | `050b7c23a8c20610fb6d56ced1cb0af3f2089a6e` (`050b7c23a`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-24T08:51:45Z` |

## 变更概览

```
 .claude/agents/dogfood-executor.md                 |    54 -
 .claude/agents/framework-engineer.md               |    38 -
 .claude/agents/reporter.md                         |    75 -
 .claude/agents/sdd-analysis-worker.md              |    47 -
 .claude/agents/sdd-checklist-worker.md             |    47 -
 .claude/agents/sdd-clarify-analyzer.md             |    47 -
 .claude/agents/sdd-debt-fixer.md                   |    64 -
 .claude/agents/sdd-debt-governor.md                |    82 -
 .claude/agents/sdd-implement-coordinator.md        |    47 -
 .claude/agents/sdd-implement-executor.md           |    47 -
 .claude/agents/sdd-observer-103-team-view.md       |    40 -
 .claude/agents/sdd-observer-104-agents-run.md      |    40 -
 .claude/agents/sdd-observer.md                     |    65 -
 .claude/agents/sdd-plan-coordinator.md             |    47 -
 .claude/agents/sdd-plan-executor.md                |    47 -
 .claude/agents/sdd-requirement-analyzer.md         |    47 -
 .claude/agents/sdd-review-coordinator.md           |    47 -
 .claude/agents/sdd-review-executor.md              |    47 -
 .claude/agents/sdd-setup-executor.md               |    14 -
 .claude/agents/sdd-stage-integrator.md             |    47 -
 .claude/agents/sdd-stage-verifier.md               |    47 -
 .claude/agents/sdd-task-coordinator.md             |    47 -
 .claude/agents/sdd-task-executor.md                |    47 -
 .claude/agents/skill-verifier.md                   |    60 -
 .claude/agents/structure-adjuster.md               |    60 -
 .claude/commands/speckit.agents.md                 |    43 -
 .claude/commands/speckit.analyze.md                |    59 -
 .claude/commands/speckit.anchor.md                 |    64 -
 .claude/commands/speckit.checklist.md              |    53 -
 .claude/commands/speckit.clarify.md                |    57 -
 .claude/commands/speckit.constitution.md           |    32 -
 .claude/commands/speckit.decide.md                 |    41 -
 .claude/commands/speckit.derive.md                 |    59 -
 .claude/commands/speckit.docs.md                   |    88 -
 .claude/commands/speckit.feature.md                |    38 -
 .claude/commands/speckit.feedback.md               |    57 -
 .claude/commands/speckit.goal.md                   |    66 -
 .claude/commands/speckit.history.md                |    51 -
 .claude/commands/speckit.humanize.md               |    59 -
 .claude/commands/speckit.implement.md              |    72 -
 .claude/commands/speckit.improve.md                |   122 -
 .claude/commands/speckit.instructions.md           |    70 -
 .claude/commands/speckit.interview.md              |    62 -
 .claude/commands/speckit.measure.md                |    63 -
 .claude/commands/speckit.migrate.md                |    62 -
 .claude/commands/speckit.plan.md                   |    80 -
 .claude/commands/speckit.requirements.md           |    73 -
 .claude/commands/speckit.research.md               |    83 -
 .claude/commands/speckit.review.md                 |   172 -
 .claude/commands/speckit.sanitize.md               |    55 -
 .claude/commands/speckit.seal.md                   |    52 -
 .claude/commands/speckit.session.md                |    83 -
 .claude/commands/speckit.skills.md                 |    86 -
 .claude/commands/speckit.status.md                 |    68 -
 .claude/commands/speckit.tasks.md                  |    86 -
 .claude/commands/speckit.team.md                   |   123 -
 .claude/commands/speckit.todo.md                   |    83 -
 .claude/commands/speckit.tools.md                  |   112 -
 .claude/project_rules.md                           |     1 -
 .claude/skills                                     |     1 -
 .claudeignore                                      |    38 -
 .copilotignore                                     |    52 -
 .github/agents/dogfood-executor.agent.md           |    56 -
 .github/agents/framework-engineer.agent.md         |    40 -
 .github/agents/reporter.agent.md                   |    77 -
 .github/agents/sdd-analysis-worker.agent.md        |    49 -
 .github/agents/sdd-checklist-worker.agent.md       |    49 -
 .github/agents/sdd-clarify-analyzer.agent.md       |    49 -
 .github/agents/sdd-debt-fixer.agent.md             |    66 -
 .github/agents/sdd-debt-governor.agent.md          |    84 -
 .github/agents/sdd-implement-coordinator.agent.md  |    49 -
 .github/agents/sdd-implement-executor.agent.md     |    49 -
 .github/agents/sdd-observer-103-team-view.agent.md |    42 -
 .../agents/sdd-observer-104-agents-run.agent.md    |    42 -
 .github/agents/sdd-observer.agent.md               |    67 -
 .github/agents/sdd-plan-coordinator.agent.md       |    49 -
 .github/agents/sdd-plan-executor.agent.md          |    49 -
 .github/agents/sdd-requirement-analyzer.agent.md   |    49 -
 .github/agents/sdd-review-coordinator.agent.md     |    49 -
 .github/agents/sdd-review-executor.agent.md        |    49 -
 .github/agents/sdd-setup-executor.agent.md         |    16 -
 .github/agents/sdd-stage-integrator.agent.md       |    49 -
 .github/agents/sdd-stage-verifier.agent.md         |    49 -
 .github/agents/sdd-task-coordinator.agent.md       |    49 -
 .github/agents/sdd-task-executor.agent.md          |    49 -
 .github/agents/skill-verifier.agent.md             |    62 -
 .github/agents/structure-adjuster.agent.md         |    62 -
 .github/copilot-instructions.md                    |     1 -
 .github/prompts/speckit.agents.prompt.md           |    43 -
 .github/prompts/speckit.analyze.prompt.md          |    59 -
 .github/prompts/speckit.anchor.prompt.md           |    64 -
 .github/prompts/speckit.checklist.prompt.md        |    53 -
 .github/prompts/speckit.clarify.prompt.md          |    57 -
 .github/prompts/speckit.constitution.prompt.md     |    32 -
 .github/prompts/speckit.decide.prompt.md           |    41 -
 .github/prompts/speckit.derive.prompt.md           |    59 -
 .github/prompts/speckit.docs.prompt.md             |    88 -
 .github/prompts/speckit.feature.prompt.md          |    38 -
 .github/prompts/speckit.feedback.prompt.md         |    57 -
 .github/prompts/speckit.goal.prompt.md             |    66 -
 .github/prompts/speckit.history.prompt.md          |    51 -
 .github/prompts/speckit.humanize.prompt.md         |    59 -
 .github/prompts/speckit.implement.prompt.md        |    72 -
 .github/prompts/speckit.improve.prompt.md          |   122 -
 .github/prompts/speckit.instructions.prompt.md     |    70 -
 .github/prompts/speckit.interview.prompt.md        |    62 -
 .github/prompts/speckit.measure.prompt.md          |    63 -
 .github/prompts/speckit.migrate.prompt.md          |    62 -
 .github/prompts/speckit.plan.prompt.md             |    80 -
 .github/prompts/speckit.requirements.prompt.md     |    73 -
 .github/prompts/speckit.research.prompt.md         |    83 -
 .github/prompts/speckit.review.prompt.md           |   172 -
 .github/prompts/speckit.sanitize.prompt.md         |    55 -
 .github/prompts/speckit.seal.prompt.md             |    52 -
 .github/prompts/speckit.session.prompt.md          |    83 -
 .github/prompts/speckit.skills.prompt.md           |    86 -
 .github/prompts/speckit.status.prompt.md           |    68 -
 .github/prompts/speckit.tasks.prompt.md            |    86 -
 .github/prompts/speckit.team.prompt.md             |   123 -
 .github/prompts/speckit.todo.prompt.md             |    83 -
 .github/prompts/speckit.tools.prompt.md            |   112 -
 .github/skills                                     |     1 -
 .opencode/agents/dogfood-executor.md               |    54 -
 .opencode/agents/framework-engineer.md             |    38 -
 .opencode/agents/reporter.md                       |    76 -
 .opencode/agents/sdd-analysis-worker.md            |    48 -
 .opencode/agents/sdd-checklist-worker.md           |    48 -
 .opencode/agents/sdd-clarify-analyzer.md           |    48 -
 .opencode/agents/sdd-debt-fixer.md                 |    65 -
 .opencode/agents/sdd-debt-governor.md              |    83 -
 .opencode/agents/sdd-implement-coordinator.md      |    48 -
 .opencode/agents/sdd-implement-executor.md         |    48 -
 .opencode/agents/sdd-observer-103-team-view.md     |    41 -
 .opencode/agents/sdd-observer-104-agents-run.md    |    41 -
 .opencode/agents/sdd-observer.md                   |    66 -
 .opencode/agents/sdd-plan-coordinator.md           |    48 -
 .opencode/agents/sdd-plan-executor.md              |    48 -
 .opencode/agents/sdd-requirement-analyzer.md       |    48 -
 .opencode/agents/sdd-review-coordinator.md         |    48 -
 .opencode/agents/sdd-review-executor.md            |    48 -
 .opencode/agents/sdd-setup-executor.md             |    14 -
 .opencode/agents/sdd-stage-integrator.md           |    48 -
 .opencode/agents/sdd-stage-verifier.md             |    48 -
 .opencode/agents/sdd-task-coordinator.md           |    48 -
 .opencode/agents/sdd-task-executor.md              |    48 -
 .opencode/agents/skill-verifier.md                 |    60 -
 .opencode/agents/structure-adjuster.md             |    60 -
 .opencode/command/speckit.agents.md                |    43 -
 .opencode/command/speckit.analyze.md               |    59 -
 .opencode/command/speckit.anchor.md                |    64 -
 .opencode/command/speckit.checklist.md             |    53 -
 .opencode/command/speckit.clarify.md               |    57 -
 .opencode/command/speckit.constitution.md          |    32 -
 .opencode/command/speckit.decide.md                |    41 -
 .opencode/command/speckit.derive.md                |    59 -
 .opencode/command/speckit.docs.md                  |    88 -
 .opencode/command/speckit.feature.md               |    38 -
 .opencode/command/speckit.feedback.md              |    57 -
 .opencode/command/speckit.goal.md                  |    66 -
 .opencode/command/speckit.history.md               |    51 -
 .opencode/command/speckit.humanize.md              |    59 -
 .opencode/command/speckit.implement.md             |    72 -
 .opencode/command/speckit.improve.md               |   122 -
 .opencode/command/speckit.instructions.md          |    70 -
 .opencode/command/speckit.interview.md             |    62 -
 .opencode/command/speckit.measure.md               |    63 -
 .opencode/command/speckit.migrate.md               |    62 -
 .opencode/command/speckit.plan.md                  |    80 -
 .opencode/command/speckit.requirements.md          |    73 -
 .opencode/command/speckit.research.md              |    83 -
 .opencode/command/speckit.review.md                |   172 -
 .opencode/command/speckit.sanitize.md              |    55 -
 .opencode/command/speckit.seal.md                  |    52 -
 .opencode/command/speckit.session.md               |    83 -
 .opencode/command/speckit.skills.md                |    86 -
 .opencode/command/speckit.status.md                |    68 -
 .opencode/command/speckit.tasks.md                 |    86 -
 .opencode/command/speckit.team.md                  |   123 -
 .opencode/command/speckit.todo.md                  |    83 -
 .opencode/command/speckit.tools.md                 |   112 -
 .opencode/instructions.md                          |     1 -
 .opencode/skills                                   |     1 -
 .qoder/agents/dogfood-executor.agent.md            |     3 +-
 .qoder/agents/framework-engineer.agent.md          |     1 -
 .qoder/agents/reporter.agent.md                    |     2 -
 .qoder/agents/sdd-analysis-worker.agent.md         |     2 -
 .qoder/agents/sdd-checklist-worker.agent.md        |     2 -
 .qoder/agents/sdd-clarify-analyzer.agent.md        |     2 -
 .qoder/agents/sdd-debt-fixer.agent.md              |     2 -
 .qoder/agents/sdd-debt-governor.agent.md           |     2 -
 .qoder/agents/sdd-implement-coordinator.agent.md   |     4 +-
 .qoder/agents/sdd-implement-executor.agent.md      |     4 +-
 .qoder/agents/sdd-observer-103-team-view.agent.md  |     2 -
 .qoder/agents/sdd-observer-104-agents-run.agent.md |     2 -
 .../sdd-observer-122-super-sub-channel.agent.md    |     2 -
 .../sdd-observer-123-commission-fidelity.agent.md  |     2 -
 .../sdd-observer-125-gitignore-discipline.agent.md |     2 -
 ...bserver-126-analyze-report-persistence.agent.md |     2 -
 ...erver-127-deterministic-checklist-gate.agent.md |     2 -
 ...bserver-128-requirements-sc-acceptance.agent.md |     2 -
 .../sdd-observer-129-docs-evidence-gate.agent.md   |     2 -
 ...observer-130-mieb-bounded-overdelivery.agent.md |     2 -
 ...server-131-pre-action-structure-review.agent.md |     2 -
 .../agents/sdd-observer-132-pinning-audit.agent.md |     4 +-
 .../sdd-observer-133-loop-state-recovery.agent.md  |     2 -
 .../sdd-observer-134-skill-delegation.agent.md     |     4 +-
 ...sdd-observer-135-path-time-positioning.agent.md |     4 +-
 .../sdd-observer-136-sdd-loop-efficiency.agent.md  |     4 +-
 .qoder/agents/sdd-observer.agent.md                |     2 -
 .qoder/agents/sdd-plan-coordinator.agent.md        |     2 -
 .qoder/agents/sdd-plan-executor.agent.md           |     2 -
 .qoder/agents/sdd-requirement-analyzer.agent.md    |     2 -
 .qoder/agents/sdd-review-coordinator.agent.md      |     2 -
 .qoder/agents/sdd-review-executor.agent.md         |     2 -
 .qoder/agents/sdd-setup-executor.agent.md          |     1 -
 .qoder/agents/sdd-stage-integrator.agent.md        |     2 -
 .qoder/agents/sdd-stage-verifier.agent.md          |     2 -
 .qoder/agents/sdd-task-coordinator.agent.md        |     2 -
 .qoder/agents/sdd-task-executor.agent.md           |     2 -
 .qoder/agents/skill-verifier.agent.md              |     2 -
 .qoder/agents/structure-adjuster.agent.md          |     4 +-
 .qoder/commands/speckit.agents.md                  |     2 +-
 .qoder/commands/speckit.instructions.md            |     2 +-
 .qoder/commands/speckit.tools.md                   |     2 +-
 .specify/agents/.render-manifest.json              |   104 +-
 .../agents/instances/dogfood-executor.agent.md     |     2 +-
 .../records/20261224T082101683241Z-628f7a71.json   |     1 +
 .../records/20261224T084014939633Z-7432063b.json   |     1 +
 .../records/20261224T084015703031Z-ae0d5cfd.json   |     1 +
 .../records/20261224T084016365277Z-d17285a5.json   |     1 +
 .../records/20261224T084017020451Z-ef47654b.json   |     1 +
 .specify/features.md                               |     4 +-
 .specify/features/138-agent-support-rebalance.md   |     5 +-
 .../20261224T082109Z-skill-implement-feature.md    |    23 +
 .../20261224T084015Z-skill-review-sdd-process.md   |    21 +
 .../feedback/20261224T084015Z-speckit-review.md    |    21 +
 ...0261224T084016Z-skill-review-feature-quality.md |    21 +
 .../feedback/20261224T084017Z-skill-code-review.md |    21 +
 .specify/instructions.md                           |     9 +-
 ...5726Z-138a-138-agent-support-rebalance-tasks.md |    49 +
 ...5726Z-138a-138-agent-support-rebalance-tasks.md |    46 +
 ...Z-138a-138-agent-support-rebalance-implement.md |    61 +
 ...726Z-138a-138-agent-support-rebalance-review.md |    64 +
 .specify/scripts/bash/generate-instructions.sh     |    34 +-
 .specify/scripts/bash/research-project.sh          |     7 +-
 .specify/scripts/python/regen-command-copies.py    |   151 +-
 .specify/scripts/python/sanitize-utils.py          |    17 +-
 .specify/scripts/python/seal-utils.py              |     2 +-
 .specify/scripts/python/surface-interface-check.py |    49 +-
 ...on-skill-implement-feature-r20261224t025726z.md |   195 +
 ...nation-speckit-review-r20261224t025726z-138a.md |   202 +
 ...n-skill-review-sdd-process-r20261224t025726z.md |   202 +
 ...ion-skill-code-review-r20261224t025726z-138a.md |   202 +
 ...n-skill-review-feature-quality-r20261224t025.md |   202 +
 .specify/shared/definitions/agent-definitions.md   |     6 +-
 .../shared/definitions/dogfooding-definitions.md   |     2 +-
 .../definitions/prompt-adherence-definitions.md    |     2 +-
 .specify/shared/definitions/tool-definitions.md    |     2 +-
 .specify/shared/workflow/agent-configuration.md    |    68 +-
 .specify/shared/workflow/symlink-model.md          |     7 +-
 .../sdd-house-keeping/scripts/logical-framework.py |     5 +-
 .../scripts/mechanism-inventory.py                 |     5 +-
 .specify/skills/sdd-project-setup/SKILL.md         |     4 +-
 .../sdd-project-setup/references/setup-recipes.md  |     7 +-
 .../sdd-project-setup/scripts/logical-framework.py |     5 +-
 .../scripts/mechanism-inventory.py                 |     5 +-
 .../baseline-failed.txt                            |   286 +
 .../checkpoints/07-implement.md                    |    26 +
 .../138-agent-support-rebalance/code-review.md     |  1901 +++
 .../coverage-baseline.txt                          |     2 +-
 .../notes/pre-change-measurements.md               |    60 +
 .../notes/quickstart-run.md                        |   195 +
 .../notes/red-first-evidence.md                    |    33 +
 .specify/specs/138-agent-support-rebalance/plan.md |     5 +
 .../specs/138-agent-support-rebalance/review.md    |   407 +
 .../specs/138-agent-support-rebalance/tasks.md     |   149 +-
 .../test-evidence/close-out-receipt.txt            |    12 +
 .../test-evidence/closure-containment.txt          |    18 +
 .../test-evidence/closure-count-consistency.txt    |    36 +
 .../test-evidence/closure-verdict-rerun.json       |    38 +
 .../test-evidence/closure-verdict.json             |    38 +
 .../test-evidence/docs-sync-eval.txt               |    43 +
 .../test-evidence/driver-u4-implement-115.json     |    56 +
 .../test-evidence/e2-baseline-run.txt              | 14427 +++++++++++++++++++
 .../test-evidence/eas-snapshot-2839deb8e.txt       |    11 +-
 .../test-evidence/glossary-conflict.txt            |    11 +
 .../implement-integrate-gitignore-gate.txt         |     7 +
 .../implement-pkg1-gitignore-gate-tasks.txt        |     1 +
 .../implement-pkg1-gitignore-gate-tests.txt        |     1 +
 .../implement-pkg1-gitignore-gate.txt              |     1 +
 .../implement-pkg2-gitignore-gate-evidence.txt     |     1 +
 .../implement-pkg2-gitignore-gate-tasks.txt        |     1 +
 .../implement-pkg2-gitignore-gate-tests.txt        |     1 +
 .../implement-pkg2-gitignore-gate-us1.txt          |     1 +
 .../implement-pkg3-gitignore-gate-docs.txt         |     1 +
 .../implement-pkg3-gitignore-gate-evidence.txt     |     1 +
 .../implement-pkg3-gitignore-gate-impl.txt         |     1 +
 .../implement-pkg4-gitignore-gate.txt              |     1 +
 .../implement-pkg5-gitignore-gate-check-ignore.txt |     1 +
 .../implement-pkg5-gitignore-gate.txt              |     1 +
 .../implement-pkg6-gitignore-gate-check-ignore.txt |     5 +
 .../implement-pkg6-gitignore-gate.txt              |    43 +
 .../test-evidence/implement-repair-1-repin.txt     |    80 +
 .../implement-u4-115-guard-new-vs-baseline.txt     |     5 +
 .../test-evidence/implement-u4-115-guard.txt       |   122 +
 .../test-evidence/implement.jsonl                  |     3 +
 .../test-evidence/mutation-drill.txt               |    54 +
 .../test-evidence/pkg1-guard-redcheck.txt          |  1670 +++
 .../test-evidence/pkg1-repin-redcheck.txt          |   830 ++
 .../test-evidence/pkg2-baseline-pointer.txt        |    12 +
 .../test-evidence/pkg2-new-failures.txt            |    32 +
 .../test-evidence/pkg2-red-run-new-guards.txt      |  1676 +++
 .../test-evidence/pkg2-red-run-repinned.txt        |  7682 ++++++++++
 .../test-evidence/pkg2-targeted-failed.txt         |    56 +
 .../test-evidence/pkg2-targeted-summary.txt        |    25 +
 .../test-evidence/pkg2-targeted-tests.txt          |  6772 +++++++++
 .../test-evidence/pkg2-us1-targeted-run.txt        |   171 +
 .../test-evidence/pkg3-doc-projection-check.txt    |    10 +
 .../test-evidence/pkg3-new-failures.txt            |     7 +
 .../test-evidence/pkg3-qs-s4.txt                   |   110 +
 .../test-evidence/pkg3-qs-s5.txt                   |    42 +
 .../test-evidence/pkg3-t039-helper-check.txt       |     7 +
 .../test-evidence/pkg3-targeted-failed-names.txt   |     9 +
 .../test-evidence/pkg3-targeted-failed.txt         |     9 +
 .../test-evidence/pkg3-targeted-summary.txt        |    51 +
 .../test-evidence/pkg3-targeted-tests.txt          |   290 +
 .../test-evidence/pkg3-us2-targeted-run.txt        |    63 +
 .../test-evidence/pkg3-us3-targeted-run.txt        |    32 +
 .../test-evidence/pkg4-checks.txt                  |    70 +
 .../test-evidence/pkg4-new-failures.txt            |     1 +
 .../test-evidence/pkg4-render-check.txt            |    12 +
 .../test-evidence/pkg4-targeted-failed-names.txt   |     5 +
 .../test-evidence/pkg4-targeted-summary.txt        |    12 +
 .../test-evidence/pkg4-targeted-tests.txt          |   175 +
 .../test-evidence/pkg5-new-failures.txt            |     2 +
 .../test-evidence/pkg5-t053-audit.txt              |    84 +
 .../test-evidence/pkg5-t055-mirror-lock.txt        |   108 +
 .../test-evidence/pkg5-t057-history-boundary.txt   |    57 +
 .../test-evidence/pkg5-t058-nongoals-isolation.txt |    47 +
 .../test-evidence/pkg5-t059-external-facts.txt     |    39 +
 .../test-evidence/pkg5-t060-ost-neutral.txt        |    52 +
 .../test-evidence/pkg5-t062-wrapup.txt             |    45 +
 .../test-evidence/pkg5-t063-asset-boundary.txt     |    43 +
 .../test-evidence/pkg5-targeted-failed-names.txt   |    26 +
 .../test-evidence/pkg5-targeted-summary.txt        |    21 +
 .../test-evidence/pkg5-targeted-tests.txt          |  6174 ++++++++
 .../test-evidence/pkg6-gate1-failed-names.txt      |    24 +
 .../test-evidence/pkg6-gate1-new-failures.txt      |     0
 .../test-evidence/pkg6-gate1-targeted.txt          |  6142 ++++++++
 .../test-evidence/pkg6-gate2-mirrors.txt           |    51 +
 .../test-evidence/pkg6-gates.txt                   |    80 +
 .../test-evidence/pkg6-quickstart-s10.txt          |    17 +
 .../test-evidence/pkg6-quickstart-s2.txt           |   315 +
 .../test-evidence/pkg6-quickstart-s3.txt           |    81 +
 .../test-evidence/pkg6-quickstart-s4.txt           |   122 +
 .../test-evidence/pkg6-quickstart-s5.txt           |    87 +
 .../test-evidence/pkg6-quickstart-s6.txt           |   141 +
 .../test-evidence/pkg6-quickstart-s7.txt           |    66 +
 .../test-evidence/pkg6-quickstart-s9.txt           |    42 +
 .../test-evidence/pkg6-t067-gate1-failed-names.txt |    24 +
 .../test-evidence/pkg6-t067-gate1-targeted.txt     |  6146 ++++++++
 .../test-evidence/pkg6-t067-new-failures.txt       |     0
 .../test-evidence/review-arc-output.txt            |     6 +
 .../test-evidence/review-arc.json                  |    38 +
 .../test-evidence/review-base.txt                  |     1 +
 .../test-evidence/review-capture-output.txt        |     1 +
 .../test-evidence/review-code-notes.txt            |     6 +
 .../test-evidence/review-code-start.txt            |     7 +
 .../test-evidence/review-dispatch-fallback.txt     |     8 +
 .../test-evidence/review-docs-sync-eval.txt        |     6 +
 .../test-evidence/review-gitignore-gate.txt        |     8 +
 .../test-evidence/review-mirrors.txt               |    16 +
 .../test-evidence/review-new-failures.txt          |     0
 .../test-evidence/review-receipt-output.txt        |  1357 ++
 .../test-evidence/review-repair-r1-suite.txt       |    92 +
 .../test-evidence/review-repair-r1-summary.md      |    28 +
 .../test-evidence/review-report-json.txt           |     1 +
 .../test-evidence/review-report-output.txt         |    13 +
 .../test-evidence/review-selected-paths.txt        |    22 +
 .../test-evidence/review-selection.txt             |    50 +
 .../test-evidence/review-smoke.rc                  |     1 +
 .../test-evidence/review-smoke.txt                 |    29 +
 .../test-evidence/review-targeted-failed.txt       |     4 +
 .../test-evidence/review-targeted.rc               |     1 +
 .../test-evidence/review-targeted.txt              |   196 +
 .../test-evidence/review-triage.txt                |     6 +
 .../test-evidence/review-wrapup.txt                |   130 +
 .../test-evidence/review.jsonl                     |     1 +
 .../test-evidence/smoke-2026-12-24.txt             |    34 +
 .../test-evidence/stage-evidence-index.md          |    28 +
 .../test-evidence/u4-rerun.json                    |    38 +
 .../test-evidence/verbatim-check-tasks.txt         |    20 +
 .../138-agent-support-rebalance/verification.md    |   170 +
 .specify/templates/claudeignore-template           |    51 -
 .specify/templates/instructions-template.md        |     7 +-
 .specify/templates/plan-template.md                |     2 +-
 .specify/templates/skills-template.md              |     2 +-
 .specify/templates/tools.md                        |     2 +-
 CLAUDE.md                                          |     1 -
 README.md                                          |     6 +-
 docs/concepts/overview.md                          |    18 +-
 docs/reference/agents/command-and-skills.md        |    11 +-
 docs/reference/agents/templates-and-agents.md      |     7 +-
 docs/reference/cli/claude-code.md                  |    39 -
 docs/reference/cli/codex-cli.md                    |     2 +-
 docs/reference/cli/deepseek-harness.md             |    58 +
 docs/reference/cli/github-copilot.md               |    44 -
 docs/reference/cli/hermes-agent.md                 |     2 +-
 docs/reference/cli/opencode.md                     |    37 -
 docs/reference/cli/qoder-cli.md                    |    97 +-
 docs/reference/cli/qoder-ide.md                    |    48 +
 docs/reference/cli/qoder.md                        |    46 +
 docs/reference/cli/supported-agent-tools.md        |    84 +-
 docs/reference/commands/agents.md                  |     6 +-
 docs/reference/commands/instructions.md            |    20 +-
 docs/reference/commands/tools.md                   |     2 +-
 docs/reference/skills/claude.md                    |     6 -
 docs/reference/skills/copilot.md                   |    60 -
 docs/reference/skills/qoder.md                     |     2 +-
 docs/reference/skills/sdd-project-setup.md         |     2 +-
 docs/tutorials/installation.md                     |    28 +-
 docs/tutorials/quickstart.md                       |    30 +-
 scripts/bash/generate-instructions.sh              |    34 +-
 scripts/bash/research-project.sh                   |     7 +-
 scripts/python/regen-command-copies.py             |   151 +-
 scripts/python/sanitize-utils.py                   |    17 +-
 scripts/python/seal-utils.py                       |     2 +-
 scripts/python/surface-interface-check.py          |    49 +-
 shared/definitions/agent-definitions.md            |     6 +-
 shared/definitions/dogfooding-definitions.md       |     2 +-
 shared/definitions/prompt-adherence-definitions.md |     2 +-
 shared/definitions/tool-definitions.md             |     2 +-
 shared/workflow/agent-configuration.md             |    68 +-
 shared/workflow/symlink-model.md                   |     7 +-
 .../sdd-house-keeping/scripts/logical-framework.py |     5 +-
 .../scripts/mechanism-inventory.py                 |     5 +-
 skills/external/sdd-project-setup/SKILL.md         |     4 +-
 .../sdd-project-setup/references/setup-recipes.md  |     7 +-
 .../sdd-project-setup/scripts/logical-framework.py |     5 +-
 .../scripts/mechanism-inventory.py                 |     5 +-
 src/specify_cli/__init__.py                        |  1118 +-
 templates/claudeignore-template                    |    51 -
 templates/commands/agents.md                       |     2 +-
 templates/commands/instructions.md                 |     2 +-
 templates/commands/tools.md                        |     2 +-
 templates/instructions-template.md                 |     7 +-
 templates/plan-template.md                         |     2 +-
 templates/skills-template.md                       |     2 +-
 templates/tools.md                                 |     2 +-
 tests/conftest.py                                  |    43 -
 tests/contract/test_agent_chain_guards.py          |     4 +-
 tests/contract/test_agent_dispatch_mechanism.py    |     8 +-
 tests/contract/test_agent_render.py                |    87 +-
 tests/contract/test_agent_render_migration.py      |    37 +-
 tests/contract/test_agent_support_set_contract.py  |  1026 ++
 tests/contract/test_agent_surface_docs.py          |   123 +
 tests/contract/test_agents_run_command_contract.py |     3 -
 tests/contract/test_analyze_report_persistence.py  |     3 -
 tests/contract/test_anchor_command_surface.py      |     3 -
 tests/contract/test_capability_matrix_contract.py  |     6 +-
 tests/contract/test_checklist_gate.py              |     5 +-
 tests/contract/test_cleanup_obsolete_assets.py     |    22 +-
 tests/contract/test_client_improve_loop.py         |     3 -
 tests/contract/test_closure_hard_gate.py           |     7 +-
 tests/contract/test_codex_init_contract.py         |    42 +
 tests/contract/test_decision_batch_contract.py     |     3 -
 tests/contract/test_deepseek_harness_contract.py   |   428 +
 tests/contract/test_derive_command_surface.py      |     3 -
 tests/contract/test_expression_gate_wiring.py      |     3 -
 tests/contract/test_fast_fail_discipline.py        |     3 -
 tests/contract/test_feedback_command_template.py   |     3 -
 tests/contract/test_feedback_two_path_routing.py   |     3 -
 tests/contract/test_git_workflow_observe.py        |     6 +-
 tests/contract/test_glossary_mechanism.py          |     2 -
 tests/contract/test_goal_migration.py              |     6 +-
 tests/contract/test_goal_targets_engine.py         |     3 -
 tests/contract/test_hermes_init_contract.py        |    35 +
 tests/contract/test_humanize_command_surface.py    |     3 -
 .../contract/test_legacy_asset_cleanup_contract.py |   691 +
 tests/contract/test_line_registration_wiring.py    |     8 +-
 .../contract/test_migrate_distribution_assembly.py |     7 +-
 tests/contract/test_migrate_engine_contract.py     |     2 +-
 tests/contract/test_mirror_root_guard.py           |     2 +-
 .../contract/test_path_time_positioning_engine.py  |     3 -
 .../contract/test_path_time_positioning_wiring.py  |    11 +-
 tests/contract/test_pin_audit_wiring.py            |     6 -
 tests/contract/test_proactive_trigger_section.py   |    12 +-
 tests/contract/test_qoder_command_frontmatter.py   |    30 +
 .../contract/test_qoder_family_render_contract.py  |   473 +
 tests/contract/test_render_trigger_cli.py          |    52 +-
 tests/contract/test_run_checks.py                  |     3 -
 tests/contract/test_sanitize_renumber_lane.py      |     3 -
 tests/contract/test_sanitize_retention_lane.py     |     3 -
 tests/contract/test_sanitize_template.py           |     5 +-
 tests/contract/test_sdd_diffusion.py               |    10 +-
 tests/contract/test_session_command_surface.py     |     8 +-
 tests/contract/test_skills_symlink_regression.py   |    39 +-
 tests/contract/test_stateful_skill_surfaces.py     |     3 -
 tests/contract/test_status_digest.py               |    22 +-
 tests/contract/test_summary_trigger.py             |     3 -
 tests/contract/test_surface_interface_contract.py  |   116 +-
 tests/contract/test_teaching_surfaces.py           |     3 -
 tests/contract/test_team_command_routing.py        |     5 -
 tests/contract/test_team_view_command.py           |     3 -
 tests/contract/test_tool_mapping.py                |    32 +-
 tests/contract/test_tools_domain.py                |    23 +-
 tests/contract/test_upgrade_end_state.py           |     2 +-
 tests/fixtures/ai_tools_support.py                 |   300 +-
 .../test_ai_tools_init_all_assistants.py           |    20 +-
 .../test_ai_tools_instruction_preservation.py      |    40 +-
 .../test_ai_tools_multi_assistant_coexistence.py   |    16 +-
 .../test_ai_tools_partial_core_repair.py           |     8 +-
 .../integration/test_ai_tools_refresh_isolation.py |    74 +-
 .../test_ai_tools_repeat_run_idempotence.py        |    30 +-
 .../test_ai_tools_validation_summary.py            |    37 +-
 tests/integration/test_claude_refresh.py           |    36 -
 tests/integration/test_claude_validation.py        |    27 -
 tests/integration/test_hermes_init.py              |     2 +-
 tests/integration/test_init_agents.py              |     6 +-
 .../integration/test_path_time_positioning_init.py |     5 +-
 .../integration/test_persistent_agent_lifecycle.py |     4 +-
 tests/integration/test_sanitize_us2.py             |     7 +-
 tests/integration/test_shared_dir_install.py       |     6 +-
 .../integration/test_specify_gitignore_install.py  |     8 +-
 tests/unit/test_ai_tools_support_matrix.py         |    42 +-
 tests/unit/test_claude_command_generation.py       |    34 -
 tests/unit/test_claude_ignore_policy.py            |    28 -
 tests/unit/test_cli_toml_command_render.py         |     2 +-
 tests/unit/test_copilot_layout.py                  |    64 -
 .../unit/test_core_workspace_asset_preservation.py |    31 +-
 tests/unit/test_docs_obligation_reuse.py           |     3 -
 tests/unit/test_ensure_symlink.py                  |    28 +-
 tests/unit/test_init_summary_tiers.py              |     8 +-
 tests/unit/test_initialization_result_summary.py   |    16 +-
 tests/unit/test_migrate_planner.py                 |    48 +-
 tests/unit/test_qoder_bootstrap.py                 |    47 +-
 tests/unit/test_sanitize_checks_index.py           |    26 +-
 tests/unit/test_sanitize_checks_migration.py       |    14 +-
 tests/unit/test_tier_classification.py             |     4 +-
 539 files changed, 67025 insertions(+), 13028 deletions(-)
```

---

## Review 意见


### 👍 [PRAISE] src/specify_cli/__init__.py (Line 2308)

> Round-2 closure (RESOLVED) of round-1 BLOCKING: manifest-driven legacy cleanup/migrate path traversal is closed. Single validation pair _manifest_key_rejection_reason / _workspace_target_rejection / _workspace_confined_target (l.2308-2350) rejects non-string, empty, NUL, backslash, absolute/drive, empty/dot/.. segments and resolves parent under the workspace; applied at _is_legacy_rendered_agent_path (l.2353), _enumerate_legacy_asset_decisions manifest loop (l.2424), _prune_stale_legacy_render_manifest (l.2542), cleanup_obsolete_framework_assets per-decision guard + rejected reporting (l.2589-2633), _migrate_obsolete_decisions/_migrate_obsolete_items filters (l.4074,4085), refuse items in _migrate_plan_migration_residue (l.4459-4470), _migrate_archive_target key/run_id+resolved-root containment (l.4907-4935), _migrate_archive_object source containment (l.4938-4943), and ValueError handling in _migrate_execute_item (l.5280). Independent probes: adversarial keys (.claude/agents/../../../../outside, absolute, drive, backslash, empty/dot/NUL) rejected deterministically; outside sentinels untouched; migrate dry-run zero-write and apply blocks with invalid-manifest-path; legal manifest keys still clean up and archive; new tests assert real effects and would fail if reverted. Residual sibling manifest reader is recorded below as important (outside delta).

<sub>17:01:08</sub>


### 👍 [PRAISE] src/specify_cli/__init__.py (Line 1845)

> Round-2 closure (RESOLVED) of round-1 IMPORTANT 1 (DSH description order): frontmatter_description now selects _frontmatter_scalar(fm, 'short-description') first and falls back to _frontmatter_scalar(fm, 'description'), raising only when both are absent (FR-008 / SC-004 / CL-01). New test test_dsh_short_description_only_template_renders renders a short-description-only fixture with exact name/description/user-invocable frontmatter and marker/input-convention lines; existing missing-both rejection test retained. Targeted run green for the module.

<sub>17:01:08</sub>


### 👍 [PRAISE] scripts/python/surface-interface-check.py (Line 85)

> Round-2 closure (RESOLVED) of round-1 IMPORTANT 2 (DSH bundles + marker): TOOL_BUNDLE_DIRS=(('.dsh/skills','SKILL.md'),) enumerates speckit-*/SKILL.md bundles as /speckit.<stem> command copies and adds .dsh/skills to client-install roots (l.85-87,376-387); _marker_window (l.313-328) locates the generated marker after leading YAML frontmatter while preserving the first-five-lines window for flat copies. FR-008 boundary preserved: DSH SKILL.md keeps exactly name/description/user-invocable frontmatter and classification only in the comment marker. Mirror .specify/scripts/python/surface-interface-check.py byte-identical; sync-mirrors.py --check rc 0 and regen-command-copies.py --check rc 0; new enumeration/disagreement/missing-token tests assert real behavior and would fail if reverted.

<sub>17:01:08</sub>


### 🟠 [IMPORTANT] src/specify_cli/__init__.py (Line 697)

> New round-2 important finding (reported blocking by fresh reviewer; independent validator verdict downgrade(important)): render_agents_for_tool still joins raw .specify/agents/.render-manifest.json keys under project_path with only a prefix check rel_path.startswith('.qoder/agents/') and no _manifest_key_rejection_reason/_workspace_target_rejection (l.689-703; stale=project_path/rel_path at l.697). Key .qoder/agents/../../../../outside passes prefix; matching sha256 unlinks the outside file (mismatched hash backs it up into .specify/agents/.backups then unlinks). Reproduced via render_agents_for_tool(proj,'qodercli') and reachable from render-agents --ai qodercli and init --ai qodercli. Provenance: loop lines are byte-identical to base db0372394 (git blame feature 040 5b3773f89/e4ab56ae3); feature 138 delta does not touch the loop (only KeyError(tool) and unmapped-sort hunks in the function), so it is pre-existing outside the feature delta and non-blocking for this feature gate; it remains a genuine security defect to fix by validating previous_entries/carried_entries with _workspace_target_rejection before the stale join.

<sub>17:01:08</sub>


### 🟠 [IMPORTANT] src/specify_cli/__init__.py (Line 4921)

> New round-2 important finding: _migrate_archive_target checks resolved_target.relative_to(resolved_root) but never checks that resolved_root (workspace/.specify/archive/migrate/<run_id>) resolves inside the workspace root (l.4921-4934, destination written at l.4955-4956). With .specify/archive symlinked outside the workspace, migrate --apply moves a legal file to <outside>/migrate/<run_id>/... (reproduced by fresh reviewer). The repair added containment in this function, so this is a boundary gap in the new check; fix by verifying archive_root.resolve() lies under Path(workspace).resolve() before accepting. Non-blocking per important level; answered in review.md.

<sub>17:01:09</sub>


### 🟠 [IMPORTANT] src/specify_cli/__init__.py (Line 4977)

> New round-2 important finding: relocate/write destinations lack workspace containment validation. _migrate_write_copy does target = ctx.workspace / item.target then mkdir/copy2 (l.4975-4980); _migrate_execute_relocate moves ctx.workspace/item.target to ctx.workspace/item._relocate_to (l.4996-5007); migrate_flat_internal_skills moves flat into internal_dir/flat.name (l.2712-2731). Symlinked parent directories (.specify/templates, .specify/skills/internal) cause writes/moves outside the workspace (fresh reviewer reproduced 22 files written outside and archive-session moved outside). The relocate/write primitives are pre-existing (unchanged by the repair); fix by applying _workspace_target_rejection to target/relocate destinations in the planner/executor. Non-blocking per important level; answered in review.md.

<sub>17:01:09</sub>


### 🟢 [SUGGESTION] scripts/bash/generate-instructions.sh (Line 148)

> Carried from round 1 and unchanged by repair: the tools-utils.py existence guard at generate-instructions.sh:148 sits outside T041/T052/FR-014 declared alias scope; round 1 left it intentionally unfixed (non-blocking suggestion). No regression in round 2.

<sub>17:01:09</sub>


### 🟢 [SUGGESTION] tests/contract/test_legacy_asset_cleanup_contract.py (Line 571)

> Round-2 test-coverage suggestion: traversal fixtures cover only the .claude/.../.. manifest key; add cases for absolute/drive/backslash/NUL/symlink-parent keys and guards for render_agents_for_tool manifest prune, archive-root symlink confinement, and relocate/write parent symlinks once those follow-ups are fixed.

<sub>17:01:09</sub>


---

## Round-2 provenance (记录轮转与本轮评审对象)

本记录是 `/speckit.review` round 2 的代码段记录，评审区间 `db03723945320b464095f87d82b246b4b2451c6f..050b7c23a8c20610fb6d56ced1cb0af3f2089a6e`（539 changed files，28 commits）。round 1 的代码段记录已由 `start` 轮转为 `code-review-20261224T085145Z.md`（sha256 `d5c024879b28b0ced54c930d5837dad5fbf7e43b43607df33117b020b04a8c96`，与 `git show 050b7c23a:.specify/specs/138-agent-support-rebalance/code-review.md` 逐字节一致）；本轮 `start` 以 `base=db0372394`、`head=050b7c23a`、`base_source=explicit`、`renderer: text` 新建记录。

- **修复子区间**：`1efecc35e..050b7c23a`，9 files / +616/-12（`src/specify_cli/__init__.py`、`scripts/python/surface-interface-check.py` + 镜像、4 个测试模块、2 个 repair test-evidence 记录）。
- **Round 1 code-segment findings 关闭（逐条复核）**：
  1. `blocking`（`src/specify_cli/__init__.py:2367` manifest legacy cleanup/migrate 路径遍历）→ **resolved**：统一校验对 `_manifest_key_rejection_reason` / `_workspace_target_rejection` / `_workspace_confined_target` 覆盖 init cleanup 枚举/剪枝/清理与 migrate planner/refuse/archive target/archive object/execute 错误处理；对抗 key（`..`、绝对路径、盘符、反斜杠、空段、`.`、NUL、非字符串）确定性拒绝，工作区外哨兵文件不变，归档目的不越出归档根，合法 manifest 键清理/归档正路径不退化；新测试断言真实副作用（若回退修复会删掉哨兵文件/破坏归档拒绝）。
  2. `important` ①（`src/specify_cli/__init__.py:1847` DSH description 选择顺序）→ **resolved**：`short-description` 优先、回退 `description`、皆缺才 raise；`short-description`-only 夹具渲染通过，missing-both 拒绝测试保留。
  3. `important` ②（`scripts/python/surface-interface-check.py:77` DSH bundle 枚举与 marker 定位）→ **resolved**：`TOOL_BUNDLE_DIRS` 枚举 `.dsh/skills/speckit-*/SKILL.md`，`_marker_window` 在前置 YAML frontmatter 后定位 marker，镜像逐字节一致且 `sync-mirrors.py --check` / `regen-command-copies.py --check` rc 0；DSH `SKILL.md` 仍只含三字段 frontmatter（FR-008，分类 token 仅在注释 marker 中）。
- **本轮新发现（6 条之外仅如下；均不阻断 gate）**：3 条 `important`（`render_agents_for_tool` 预存 manifest 遍历；`_migrate_archive_target` 归档根符号链接边界；relocate/write 目标缺少 workspace containment）与 2 条 `suggestion`（1 条沿续 round 1、1 条测试补强）。`render_agents_for_tool` 最初被 fresh 评审者列为 blocking，经独立只读验证者裁定为 `downgrade(important)`：缺陷真实可复现（匹配 sha 时删除工作区外文件），但该循环行与本特性基线 `db0372394` 逐字节相同（feature 040 引入，本特性 delta 未触及），不构成本特性 delta 的 blocking。
- **独立读数**：targeted 26 模块 `--workers 4` → rc 1，5 failed / 250 passed，5 名全 ∈ 冻结基线 286（sha256 `5fcf23e9…`），`comm -13` 新失败 0；smoke 4 模块复跑 62 passed rc 0；镜像 rc 0；ARC 迁移前 accept / agree（claimed `Implemented`，`final_path` pass 7/7）。

## 对 important 意见的逐条回应（收敛要求）

| # | 意见 | 本轮处置 | 依据 |
|---|------|----------|------|
| 1 | `src/specify_cli/__init__.py:697` (`render_agents_for_tool`) raw manifest key 前缀检查后直接 join/unlink，`.qoder/agents/../../../../outside` 可删工作区外文件 | **确认成立；同意修复方向；本轮不修（只读评审写面）**。修复归属：复用 `_manifest_key_rejection_reason` / `_workspace_target_rejection` 在 stale join 前校验 `previous_entries`/`carried_entries`。 | 独立验证者：缺陷真实可复现；但行归属 feature 040，基线逐字节相同，不在本特性 delta，故降为 important 不阻断；记录为后续有界修复项。 |
| 2 | `src/specify_cli/__init__.py:4921` (`_migrate_archive_target`) 只校验 target 相对 archive_root，未校验 archive_root 本身位于 workspace 内；`.specify/archive` 为外部符号链接时归档落盘工作区外 | **确认成立；同意修复方向；本轮不修（只读评审写面）**。修复归属：在 `_migrate_archive_target` 增加 `archive_root.resolve()` 位于 `Path(workspace).resolve()` 内的断言（复用同一 containment 逻辑）。 | fresh 评审者复现：`.specify/archive` symlink → `migrate --apply` 把合法文件移出工作区。修复新增 containment 的边界缺口，非 manifest key 遍历；按 important 处理并回应。 |
| 3 | `src/specify_cli/__init__.py:4977`/`:4996`/`:2712` relocate/write 目标未做 workspace containment；父目录符号链接可写出/移出工作区 | **确认成立；同意修复方向；本轮不修（只读评审写面）**。修复归属：在 planner/executor 对 `item.target`、`_relocate_to`、`internal_dir/flat.name` 的父路径应用 `_workspace_target_rejection`。 | fresh 评审者复现（`.specify/templates` symlink → 22 文件写出工作区外；`.specify/skills/internal` symlink → `archive-session` 移出）。原语为基线预存（修复未触及）；按 important 处理并回应。 |

三条 `important` 均**未被本轮修复**（本轮评审只读），且不阻断 `Implemented → Ready for Review`（`report --summary --file`：blocking 0 / important 3 / suggestion 2 / praise 3 → `gate=allow`，退出 0）；作为已知残留记录在此并建议后续有界修复。


> **未提交范围（未评审）**: 14 个未提交路径未计入本次评审对象（.specify/specs/138-agent-support-rebalance/test-evidence/review2-arc-output.txt, .specify/specs/138-agent-support-rebalance/test-evidence/review2-arc.json, .specify/specs/138-agent-support-rebalance/test-evidence/review2-base.txt, .specify/specs/138-agent-support-rebalance/test-evidence/review2-code-notes.txt, .specify/specs/138-agent-support-rebalance/test-evidence/review2-code-start.txt, .specify/specs/138-agent-support-rebalance/test-evidence/review2-mirrors.txt, .specify/specs/138-agent-support-rebalance/test-evidence/review2-new-failures.txt, .specify/specs/138-agent-support-rebalance/test-evidence/review2-receipt-output.txt, .specify/specs/138-agent-support-rebalance/test-evidence/review2-smoke.rc, .specify/specs/138-agent-support-rebalance/test-evidence/review2-smoke.txt, .specify/specs/138-agent-support-rebalance/test-evidence/review2-targeted-failed.txt, .specify/specs/138-agent-support-rebalance/test-evidence/review2-targeted.rc, .specify/specs/138-agent-support-rebalance/test-evidence/review2-targeted.txt, .specify/specs/138-agent-support-rebalance/test-evidence/review2-triage.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=db03723945320b464095f87d82b246b4b2451c6f
head=050b7c23a8c20610fb6d56ced1cb0af3f2089a6e
base_source=explicit
renderer=text
changed_files=539
judged_files=154
skipped_files=385
gap_files=0
lines_added=8102
lines_deleted=1713
file.001.path=.claude/agents/dogfood-executor.md
file.001.verdict=skipped
file.001.reason=generated
file.002.path=.claude/agents/framework-engineer.md
file.002.verdict=skipped
file.002.reason=generated
file.003.path=.claude/agents/reporter.md
file.003.verdict=skipped
file.003.reason=generated
file.004.path=.claude/agents/sdd-analysis-worker.md
file.004.verdict=skipped
file.004.reason=generated
file.005.path=.claude/agents/sdd-checklist-worker.md
file.005.verdict=skipped
file.005.reason=generated
file.006.path=.claude/agents/sdd-clarify-analyzer.md
file.006.verdict=skipped
file.006.reason=generated
file.007.path=.claude/agents/sdd-debt-fixer.md
file.007.verdict=skipped
file.007.reason=generated
file.008.path=.claude/agents/sdd-debt-governor.md
file.008.verdict=skipped
file.008.reason=generated
file.009.path=.claude/agents/sdd-implement-coordinator.md
file.009.verdict=skipped
file.009.reason=generated
file.010.path=.claude/agents/sdd-implement-executor.md
file.010.verdict=skipped
file.010.reason=generated
file.011.path=.claude/agents/sdd-observer-103-team-view.md
file.011.verdict=skipped
file.011.reason=generated
file.012.path=.claude/agents/sdd-observer-104-agents-run.md
file.012.verdict=skipped
file.012.reason=generated
file.013.path=.claude/agents/sdd-observer.md
file.013.verdict=skipped
file.013.reason=generated
file.014.path=.claude/agents/sdd-plan-coordinator.md
file.014.verdict=skipped
file.014.reason=generated
file.015.path=.claude/agents/sdd-plan-executor.md
file.015.verdict=skipped
file.015.reason=generated
file.016.path=.claude/agents/sdd-requirement-analyzer.md
file.016.verdict=skipped
file.016.reason=generated
file.017.path=.claude/agents/sdd-review-coordinator.md
file.017.verdict=skipped
file.017.reason=generated
file.018.path=.claude/agents/sdd-review-executor.md
file.018.verdict=skipped
file.018.reason=generated
file.019.path=.claude/agents/sdd-setup-executor.md
file.019.verdict=skipped
file.019.reason=generated
file.020.path=.claude/agents/sdd-stage-integrator.md
file.020.verdict=skipped
file.020.reason=generated
file.021.path=.claude/agents/sdd-stage-verifier.md
file.021.verdict=skipped
file.021.reason=generated
file.022.path=.claude/agents/sdd-task-coordinator.md
file.022.verdict=skipped
file.022.reason=generated
file.023.path=.claude/agents/sdd-task-executor.md
file.023.verdict=skipped
file.023.reason=generated
file.024.path=.claude/agents/skill-verifier.md
file.024.verdict=skipped
file.024.reason=generated
file.025.path=.claude/agents/structure-adjuster.md
file.025.verdict=skipped
file.025.reason=generated
file.026.path=.claude/commands/speckit.agents.md
file.026.verdict=skipped
file.026.reason=generated
file.027.path=.claude/commands/speckit.analyze.md
file.027.verdict=skipped
file.027.reason=generated
file.028.path=.claude/commands/speckit.anchor.md
file.028.verdict=skipped
file.028.reason=generated
file.029.path=.claude/commands/speckit.checklist.md
file.029.verdict=skipped
file.029.reason=generated
file.030.path=.claude/commands/speckit.clarify.md
file.030.verdict=skipped
file.030.reason=generated
file.031.path=.claude/commands/speckit.constitution.md
file.031.verdict=skipped
file.031.reason=generated
file.032.path=.claude/commands/speckit.decide.md
file.032.verdict=skipped
file.032.reason=generated
file.033.path=.claude/commands/speckit.derive.md
file.033.verdict=skipped
file.033.reason=generated
file.034.path=.claude/commands/speckit.docs.md
file.034.verdict=skipped
file.034.reason=generated
file.035.path=.claude/commands/speckit.feature.md
file.035.verdict=skipped
file.035.reason=generated
file.036.path=.claude/commands/speckit.feedback.md
file.036.verdict=skipped
file.036.reason=generated
file.037.path=.claude/commands/speckit.goal.md
file.037.verdict=skipped
file.037.reason=generated
file.038.path=.claude/commands/speckit.history.md
file.038.verdict=skipped
file.038.reason=generated
file.039.path=.claude/commands/speckit.humanize.md
file.039.verdict=skipped
file.039.reason=generated
file.040.path=.claude/commands/speckit.implement.md
file.040.verdict=skipped
file.040.reason=generated
file.041.path=.claude/commands/speckit.improve.md
file.041.verdict=skipped
file.041.reason=generated
file.042.path=.claude/commands/speckit.instructions.md
file.042.verdict=skipped
file.042.reason=generated
file.043.path=.claude/commands/speckit.interview.md
file.043.verdict=skipped
file.043.reason=generated
file.044.path=.claude/commands/speckit.measure.md
file.044.verdict=skipped
file.044.reason=generated
file.045.path=.claude/commands/speckit.migrate.md
file.045.verdict=skipped
file.045.reason=generated
file.046.path=.claude/commands/speckit.plan.md
file.046.verdict=skipped
file.046.reason=generated
file.047.path=.claude/commands/speckit.requirements.md
file.047.verdict=skipped
file.047.reason=generated
file.048.path=.claude/commands/speckit.research.md
file.048.verdict=skipped
file.048.reason=generated
file.049.path=.claude/commands/speckit.review.md
file.049.verdict=skipped
file.049.reason=generated
file.050.path=.claude/commands/speckit.sanitize.md
file.050.verdict=skipped
file.050.reason=generated
file.051.path=.claude/commands/speckit.seal.md
file.051.verdict=skipped
file.051.reason=generated
file.052.path=.claude/commands/speckit.session.md
file.052.verdict=skipped
file.052.reason=generated
file.053.path=.claude/commands/speckit.skills.md
file.053.verdict=skipped
file.053.reason=generated
file.054.path=.claude/commands/speckit.status.md
file.054.verdict=skipped
file.054.reason=generated
file.055.path=.claude/commands/speckit.tasks.md
file.055.verdict=skipped
file.055.reason=generated
file.056.path=.claude/commands/speckit.team.md
file.056.verdict=skipped
file.056.reason=generated
file.057.path=.claude/commands/speckit.todo.md
file.057.verdict=skipped
file.057.reason=generated
file.058.path=.claude/commands/speckit.tools.md
file.058.verdict=skipped
file.058.reason=generated
file.059.path=.claude/project_rules.md
file.059.verdict=skipped
file.059.reason=generated
file.060.path=.claude/skills
file.060.verdict=skipped
file.060.reason=generated
file.061.path=.claudeignore
file.061.verdict=skipped
file.061.reason=generated
file.062.path=.copilotignore
file.062.verdict=skipped
file.062.reason=generated
file.063.path=.github/agents/dogfood-executor.agent.md
file.063.verdict=skipped
file.063.reason=generated
file.064.path=.github/agents/framework-engineer.agent.md
file.064.verdict=skipped
file.064.reason=generated
file.065.path=.github/agents/reporter.agent.md
file.065.verdict=skipped
file.065.reason=generated
file.066.path=.github/agents/sdd-analysis-worker.agent.md
file.066.verdict=skipped
file.066.reason=generated
file.067.path=.github/agents/sdd-checklist-worker.agent.md
file.067.verdict=skipped
file.067.reason=generated
file.068.path=.github/agents/sdd-clarify-analyzer.agent.md
file.068.verdict=skipped
file.068.reason=generated
file.069.path=.github/agents/sdd-debt-fixer.agent.md
file.069.verdict=skipped
file.069.reason=generated
file.070.path=.github/agents/sdd-debt-governor.agent.md
file.070.verdict=skipped
file.070.reason=generated
file.071.path=.github/agents/sdd-implement-coordinator.agent.md
file.071.verdict=skipped
file.071.reason=generated
file.072.path=.github/agents/sdd-implement-executor.agent.md
file.072.verdict=skipped
file.072.reason=generated
file.073.path=.github/agents/sdd-observer-103-team-view.agent.md
file.073.verdict=skipped
file.073.reason=generated
file.074.path=.github/agents/sdd-observer-104-agents-run.agent.md
file.074.verdict=skipped
file.074.reason=generated
file.075.path=.github/agents/sdd-observer.agent.md
file.075.verdict=skipped
file.075.reason=generated
file.076.path=.github/agents/sdd-plan-coordinator.agent.md
file.076.verdict=skipped
file.076.reason=generated
file.077.path=.github/agents/sdd-plan-executor.agent.md
file.077.verdict=skipped
file.077.reason=generated
file.078.path=.github/agents/sdd-requirement-analyzer.agent.md
file.078.verdict=skipped
file.078.reason=generated
file.079.path=.github/agents/sdd-review-coordinator.agent.md
file.079.verdict=skipped
file.079.reason=generated
file.080.path=.github/agents/sdd-review-executor.agent.md
file.080.verdict=skipped
file.080.reason=generated
file.081.path=.github/agents/sdd-setup-executor.agent.md
file.081.verdict=skipped
file.081.reason=generated
file.082.path=.github/agents/sdd-stage-integrator.agent.md
file.082.verdict=skipped
file.082.reason=generated
file.083.path=.github/agents/sdd-stage-verifier.agent.md
file.083.verdict=skipped
file.083.reason=generated
file.084.path=.github/agents/sdd-task-coordinator.agent.md
file.084.verdict=skipped
file.084.reason=generated
file.085.path=.github/agents/sdd-task-executor.agent.md
file.085.verdict=skipped
file.085.reason=generated
file.086.path=.github/agents/skill-verifier.agent.md
file.086.verdict=skipped
file.086.reason=generated
file.087.path=.github/agents/structure-adjuster.agent.md
file.087.verdict=skipped
file.087.reason=generated
file.088.path=.github/copilot-instructions.md
file.088.verdict=skipped
file.088.reason=generated
file.089.path=.github/prompts/speckit.agents.prompt.md
file.089.verdict=skipped
file.089.reason=generated
file.090.path=.github/prompts/speckit.analyze.prompt.md
file.090.verdict=skipped
file.090.reason=generated
file.091.path=.github/prompts/speckit.anchor.prompt.md
file.091.verdict=skipped
file.091.reason=generated
file.092.path=.github/prompts/speckit.checklist.prompt.md
file.092.verdict=skipped
file.092.reason=generated
file.093.path=.github/prompts/speckit.clarify.prompt.md
file.093.verdict=skipped
file.093.reason=generated
file.094.path=.github/prompts/speckit.constitution.prompt.md
file.094.verdict=skipped
file.094.reason=generated
file.095.path=.github/prompts/speckit.decide.prompt.md
file.095.verdict=skipped
file.095.reason=generated
file.096.path=.github/prompts/speckit.derive.prompt.md
file.096.verdict=skipped
file.096.reason=generated
file.097.path=.github/prompts/speckit.docs.prompt.md
file.097.verdict=skipped
file.097.reason=generated
file.098.path=.github/prompts/speckit.feature.prompt.md
file.098.verdict=skipped
file.098.reason=generated
file.099.path=.github/prompts/speckit.feedback.prompt.md
file.099.verdict=skipped
file.099.reason=generated
file.100.path=.github/prompts/speckit.goal.prompt.md
file.100.verdict=skipped
file.100.reason=generated
file.101.path=.github/prompts/speckit.history.prompt.md
file.101.verdict=skipped
file.101.reason=generated
file.102.path=.github/prompts/speckit.humanize.prompt.md
file.102.verdict=skipped
file.102.reason=generated
file.103.path=.github/prompts/speckit.implement.prompt.md
file.103.verdict=skipped
file.103.reason=generated
file.104.path=.github/prompts/speckit.improve.prompt.md
file.104.verdict=skipped
file.104.reason=generated
file.105.path=.github/prompts/speckit.instructions.prompt.md
file.105.verdict=skipped
file.105.reason=generated
file.106.path=.github/prompts/speckit.interview.prompt.md
file.106.verdict=skipped
file.106.reason=generated
file.107.path=.github/prompts/speckit.measure.prompt.md
file.107.verdict=skipped
file.107.reason=generated
file.108.path=.github/prompts/speckit.migrate.prompt.md
file.108.verdict=skipped
file.108.reason=generated
file.109.path=.github/prompts/speckit.plan.prompt.md
file.109.verdict=skipped
file.109.reason=generated
file.110.path=.github/prompts/speckit.requirements.prompt.md
file.110.verdict=skipped
file.110.reason=generated
file.111.path=.github/prompts/speckit.research.prompt.md
file.111.verdict=skipped
file.111.reason=generated
file.112.path=.github/prompts/speckit.review.prompt.md
file.112.verdict=skipped
file.112.reason=generated
file.113.path=.github/prompts/speckit.sanitize.prompt.md
file.113.verdict=skipped
file.113.reason=generated
file.114.path=.github/prompts/speckit.seal.prompt.md
file.114.verdict=skipped
file.114.reason=generated
file.115.path=.github/prompts/speckit.session.prompt.md
file.115.verdict=skipped
file.115.reason=generated
file.116.path=.github/prompts/speckit.skills.prompt.md
file.116.verdict=skipped
file.116.reason=generated
file.117.path=.github/prompts/speckit.status.prompt.md
file.117.verdict=skipped
file.117.reason=generated
file.118.path=.github/prompts/speckit.tasks.prompt.md
file.118.verdict=skipped
file.118.reason=generated
file.119.path=.github/prompts/speckit.team.prompt.md
file.119.verdict=skipped
file.119.reason=generated
file.120.path=.github/prompts/speckit.todo.prompt.md
file.120.verdict=skipped
file.120.reason=generated
file.121.path=.github/prompts/speckit.tools.prompt.md
file.121.verdict=skipped
file.121.reason=generated
file.122.path=.github/skills
file.122.verdict=skipped
file.122.reason=generated
file.123.path=.opencode/agents/dogfood-executor.md
file.123.verdict=skipped
file.123.reason=generated
file.124.path=.opencode/agents/framework-engineer.md
file.124.verdict=skipped
file.124.reason=generated
file.125.path=.opencode/agents/reporter.md
file.125.verdict=skipped
file.125.reason=generated
file.126.path=.opencode/agents/sdd-analysis-worker.md
file.126.verdict=skipped
file.126.reason=generated
file.127.path=.opencode/agents/sdd-checklist-worker.md
file.127.verdict=skipped
file.127.reason=generated
file.128.path=.opencode/agents/sdd-clarify-analyzer.md
file.128.verdict=skipped
file.128.reason=generated
file.129.path=.opencode/agents/sdd-debt-fixer.md
file.129.verdict=skipped
file.129.reason=generated
file.130.path=.opencode/agents/sdd-debt-governor.md
file.130.verdict=skipped
file.130.reason=generated
file.131.path=.opencode/agents/sdd-implement-coordinator.md
file.131.verdict=skipped
file.131.reason=generated
file.132.path=.opencode/agents/sdd-implement-executor.md
file.132.verdict=skipped
file.132.reason=generated
file.133.path=.opencode/agents/sdd-observer-103-team-view.md
file.133.verdict=skipped
file.133.reason=generated
file.134.path=.opencode/agents/sdd-observer-104-agents-run.md
file.134.verdict=skipped
file.134.reason=generated
file.135.path=.opencode/agents/sdd-observer.md
file.135.verdict=skipped
file.135.reason=generated
file.136.path=.opencode/agents/sdd-plan-coordinator.md
file.136.verdict=skipped
file.136.reason=generated
file.137.path=.opencode/agents/sdd-plan-executor.md
file.137.verdict=skipped
file.137.reason=generated
file.138.path=.opencode/agents/sdd-requirement-analyzer.md
file.138.verdict=skipped
file.138.reason=generated
file.139.path=.opencode/agents/sdd-review-coordinator.md
file.139.verdict=skipped
file.139.reason=generated
file.140.path=.opencode/agents/sdd-review-executor.md
file.140.verdict=skipped
file.140.reason=generated
file.141.path=.opencode/agents/sdd-setup-executor.md
file.141.verdict=skipped
file.141.reason=generated
file.142.path=.opencode/agents/sdd-stage-integrator.md
file.142.verdict=skipped
file.142.reason=generated
file.143.path=.opencode/agents/sdd-stage-verifier.md
file.143.verdict=skipped
file.143.reason=generated
file.144.path=.opencode/agents/sdd-task-coordinator.md
file.144.verdict=skipped
file.144.reason=generated
file.145.path=.opencode/agents/sdd-task-executor.md
file.145.verdict=skipped
file.145.reason=generated
file.146.path=.opencode/agents/skill-verifier.md
file.146.verdict=skipped
file.146.reason=generated
file.147.path=.opencode/agents/structure-adjuster.md
file.147.verdict=skipped
file.147.reason=generated
file.148.path=.opencode/command/speckit.agents.md
file.148.verdict=skipped
file.148.reason=generated
file.149.path=.opencode/command/speckit.analyze.md
file.149.verdict=skipped
file.149.reason=generated
file.150.path=.opencode/command/speckit.anchor.md
file.150.verdict=skipped
file.150.reason=generated
file.151.path=.opencode/command/speckit.checklist.md
file.151.verdict=skipped
file.151.reason=generated
file.152.path=.opencode/command/speckit.clarify.md
file.152.verdict=skipped
file.152.reason=generated
file.153.path=.opencode/command/speckit.constitution.md
file.153.verdict=skipped
file.153.reason=generated
file.154.path=.opencode/command/speckit.decide.md
file.154.verdict=skipped
file.154.reason=generated
file.155.path=.opencode/command/speckit.derive.md
file.155.verdict=skipped
file.155.reason=generated
file.156.path=.opencode/command/speckit.docs.md
file.156.verdict=skipped
file.156.reason=generated
file.157.path=.opencode/command/speckit.feature.md
file.157.verdict=skipped
file.157.reason=generated
file.158.path=.opencode/command/speckit.feedback.md
file.158.verdict=skipped
file.158.reason=generated
file.159.path=.opencode/command/speckit.goal.md
file.159.verdict=skipped
file.159.reason=generated
file.160.path=.opencode/command/speckit.history.md
file.160.verdict=skipped
file.160.reason=generated
file.161.path=.opencode/command/speckit.humanize.md
file.161.verdict=skipped
file.161.reason=generated
file.162.path=.opencode/command/speckit.implement.md
file.162.verdict=skipped
file.162.reason=generated
file.163.path=.opencode/command/speckit.improve.md
file.163.verdict=skipped
file.163.reason=generated
file.164.path=.opencode/command/speckit.instructions.md
file.164.verdict=skipped
file.164.reason=generated
file.165.path=.opencode/command/speckit.interview.md
file.165.verdict=skipped
file.165.reason=generated
file.166.path=.opencode/command/speckit.measure.md
file.166.verdict=skipped
file.166.reason=generated
file.167.path=.opencode/command/speckit.migrate.md
file.167.verdict=skipped
file.167.reason=generated
file.168.path=.opencode/command/speckit.plan.md
file.168.verdict=skipped
file.168.reason=generated
file.169.path=.opencode/command/speckit.requirements.md
file.169.verdict=skipped
file.169.reason=generated
file.170.path=.opencode/command/speckit.research.md
file.170.verdict=skipped
file.170.reason=generated
file.171.path=.opencode/command/speckit.review.md
file.171.verdict=skipped
file.171.reason=generated
file.172.path=.opencode/command/speckit.sanitize.md
file.172.verdict=skipped
file.172.reason=generated
file.173.path=.opencode/command/speckit.seal.md
file.173.verdict=skipped
file.173.reason=generated
file.174.path=.opencode/command/speckit.session.md
file.174.verdict=skipped
file.174.reason=generated
file.175.path=.opencode/command/speckit.skills.md
file.175.verdict=skipped
file.175.reason=generated
file.176.path=.opencode/command/speckit.status.md
file.176.verdict=skipped
file.176.reason=generated
file.177.path=.opencode/command/speckit.tasks.md
file.177.verdict=skipped
file.177.reason=generated
file.178.path=.opencode/command/speckit.team.md
file.178.verdict=skipped
file.178.reason=generated
file.179.path=.opencode/command/speckit.todo.md
file.179.verdict=skipped
file.179.reason=generated
file.180.path=.opencode/command/speckit.tools.md
file.180.verdict=skipped
file.180.reason=generated
file.181.path=.opencode/instructions.md
file.181.verdict=skipped
file.181.reason=generated
file.182.path=.opencode/skills
file.182.verdict=skipped
file.182.reason=generated
file.183.path=.qoder/agents/dogfood-executor.agent.md
file.183.verdict=skipped
file.183.reason=generated
file.184.path=.qoder/agents/framework-engineer.agent.md
file.184.verdict=skipped
file.184.reason=generated
file.185.path=.qoder/agents/reporter.agent.md
file.185.verdict=skipped
file.185.reason=generated
file.186.path=.qoder/agents/sdd-analysis-worker.agent.md
file.186.verdict=skipped
file.186.reason=generated
file.187.path=.qoder/agents/sdd-checklist-worker.agent.md
file.187.verdict=skipped
file.187.reason=generated
file.188.path=.qoder/agents/sdd-clarify-analyzer.agent.md
file.188.verdict=skipped
file.188.reason=generated
file.189.path=.qoder/agents/sdd-debt-fixer.agent.md
file.189.verdict=skipped
file.189.reason=generated
file.190.path=.qoder/agents/sdd-debt-governor.agent.md
file.190.verdict=skipped
file.190.reason=generated
file.191.path=.qoder/agents/sdd-implement-coordinator.agent.md
file.191.verdict=skipped
file.191.reason=generated
file.192.path=.qoder/agents/sdd-implement-executor.agent.md
file.192.verdict=skipped
file.192.reason=generated
file.193.path=.qoder/agents/sdd-observer-103-team-view.agent.md
file.193.verdict=skipped
file.193.reason=generated
file.194.path=.qoder/agents/sdd-observer-104-agents-run.agent.md
file.194.verdict=skipped
file.194.reason=generated
file.195.path=.qoder/agents/sdd-observer-122-super-sub-channel.agent.md
file.195.verdict=skipped
file.195.reason=generated
file.196.path=.qoder/agents/sdd-observer-123-commission-fidelity.agent.md
file.196.verdict=skipped
file.196.reason=generated
file.197.path=.qoder/agents/sdd-observer-125-gitignore-discipline.agent.md
file.197.verdict=skipped
file.197.reason=generated
file.198.path=.qoder/agents/sdd-observer-126-analyze-report-persistence.agent.md
file.198.verdict=skipped
file.198.reason=generated
file.199.path=.qoder/agents/sdd-observer-127-deterministic-checklist-gate.agent.md
file.199.verdict=skipped
file.199.reason=generated
file.200.path=.qoder/agents/sdd-observer-128-requirements-sc-acceptance.agent.md
file.200.verdict=skipped
file.200.reason=generated
file.201.path=.qoder/agents/sdd-observer-129-docs-evidence-gate.agent.md
file.201.verdict=skipped
file.201.reason=generated
file.202.path=.qoder/agents/sdd-observer-130-mieb-bounded-overdelivery.agent.md
file.202.verdict=skipped
file.202.reason=generated
file.203.path=.qoder/agents/sdd-observer-131-pre-action-structure-review.agent.md
file.203.verdict=skipped
file.203.reason=generated
file.204.path=.qoder/agents/sdd-observer-132-pinning-audit.agent.md
file.204.verdict=skipped
file.204.reason=generated
file.205.path=.qoder/agents/sdd-observer-133-loop-state-recovery.agent.md
file.205.verdict=skipped
file.205.reason=generated
file.206.path=.qoder/agents/sdd-observer-134-skill-delegation.agent.md
file.206.verdict=skipped
file.206.reason=generated
file.207.path=.qoder/agents/sdd-observer-135-path-time-positioning.agent.md
file.207.verdict=skipped
file.207.reason=generated
file.208.path=.qoder/agents/sdd-observer-136-sdd-loop-efficiency.agent.md
file.208.verdict=skipped
file.208.reason=generated
file.209.path=.qoder/agents/sdd-observer.agent.md
file.209.verdict=skipped
file.209.reason=generated
file.210.path=.qoder/agents/sdd-plan-coordinator.agent.md
file.210.verdict=skipped
file.210.reason=generated
file.211.path=.qoder/agents/sdd-plan-executor.agent.md
file.211.verdict=skipped
file.211.reason=generated
file.212.path=.qoder/agents/sdd-requirement-analyzer.agent.md
file.212.verdict=skipped
file.212.reason=generated
file.213.path=.qoder/agents/sdd-review-coordinator.agent.md
file.213.verdict=skipped
file.213.reason=generated
file.214.path=.qoder/agents/sdd-review-executor.agent.md
file.214.verdict=skipped
file.214.reason=generated
file.215.path=.qoder/agents/sdd-setup-executor.agent.md
file.215.verdict=skipped
file.215.reason=generated
file.216.path=.qoder/agents/sdd-stage-integrator.agent.md
file.216.verdict=skipped
file.216.reason=generated
file.217.path=.qoder/agents/sdd-stage-verifier.agent.md
file.217.verdict=skipped
file.217.reason=generated
file.218.path=.qoder/agents/sdd-task-coordinator.agent.md
file.218.verdict=skipped
file.218.reason=generated
file.219.path=.qoder/agents/sdd-task-executor.agent.md
file.219.verdict=skipped
file.219.reason=generated
file.220.path=.qoder/agents/skill-verifier.agent.md
file.220.verdict=skipped
file.220.reason=generated
file.221.path=.qoder/agents/structure-adjuster.agent.md
file.221.verdict=skipped
file.221.reason=generated
file.222.path=.qoder/commands/speckit.agents.md
file.222.verdict=skipped
file.222.reason=generated
file.223.path=.qoder/commands/speckit.instructions.md
file.223.verdict=skipped
file.223.reason=generated
file.224.path=.qoder/commands/speckit.tools.md
file.224.verdict=skipped
file.224.reason=generated
file.225.path=.specify/agents/.render-manifest.json
file.225.verdict=reviewed
file.226.path=.specify/agents/instances/dogfood-executor.agent.md
file.226.verdict=reviewed
file.227.path=.specify/exec-quant/records/20261224T082101683241Z-628f7a71.json
file.227.verdict=skipped
file.227.reason=generated
file.228.path=.specify/exec-quant/records/20261224T084014939633Z-7432063b.json
file.228.verdict=skipped
file.228.reason=generated
file.229.path=.specify/exec-quant/records/20261224T084015703031Z-ae0d5cfd.json
file.229.verdict=skipped
file.229.reason=generated
file.230.path=.specify/exec-quant/records/20261224T084016365277Z-d17285a5.json
file.230.verdict=skipped
file.230.reason=generated
file.231.path=.specify/exec-quant/records/20261224T084017020451Z-ef47654b.json
file.231.verdict=skipped
file.231.reason=generated
file.232.path=.specify/features.md
file.232.verdict=reviewed
file.233.path=.specify/features/138-agent-support-rebalance.md
file.233.verdict=reviewed
file.234.path=.specify/feedback/20261224T082109Z-skill-implement-feature.md
file.234.verdict=skipped
file.234.reason=generated
file.235.path=.specify/feedback/20261224T084015Z-skill-review-sdd-process.md
file.235.verdict=skipped
file.235.reason=generated
file.236.path=.specify/feedback/20261224T084015Z-speckit-review.md
file.236.verdict=skipped
file.236.reason=generated
file.237.path=.specify/feedback/20261224T084016Z-skill-review-feature-quality.md
file.237.verdict=skipped
file.237.reason=generated
file.238.path=.specify/feedback/20261224T084017Z-skill-code-review.md
file.238.verdict=skipped
file.238.reason=generated
file.239.path=.specify/instructions.md
file.239.verdict=reviewed
file.240.path=.specify/retention/closeout/20261224T074803Z-r20261224T025726Z-138a-138-agent-support-rebalance-tasks.md
file.240.verdict=skipped
file.240.reason=generated
file.241.path=.specify/retention/closeout/20261224T081402Z-r20261224T025726Z-138a-138-agent-support-rebalance-tasks.md
file.241.verdict=skipped
file.241.reason=generated
file.242.path=.specify/retention/closeout/20261224T082118Z-r20261224T025726Z-138a-138-agent-support-rebalance-implement.md
file.242.verdict=skipped
file.242.reason=generated
file.243.path=.specify/retention/closeout/20261224T084032Z-r20261224T025726Z-138a-138-agent-support-rebalance-review.md
file.243.verdict=skipped
file.243.reason=generated
file.244.path=.specify/scripts/bash/generate-instructions.sh
file.244.verdict=skipped
file.244.reason=generated
file.245.path=.specify/scripts/bash/research-project.sh
file.245.verdict=skipped
file.245.reason=generated
file.246.path=.specify/scripts/python/regen-command-copies.py
file.246.verdict=skipped
file.246.reason=generated
file.247.path=.specify/scripts/python/sanitize-utils.py
file.247.verdict=skipped
file.247.reason=generated
file.248.path=.specify/scripts/python/seal-utils.py
file.248.verdict=skipped
file.248.reason=generated
file.249.path=.specify/scripts/python/surface-interface-check.py
file.249.verdict=skipped
file.249.reason=generated
file.250.path=.specify/session/20261224T082059Z-run-determination-skill-implement-feature-r20261224t025726z.md
file.250.verdict=skipped
file.250.reason=generated
file.251.path=.specify/session/20261224T084014Z-run-determination-speckit-review-r20261224t025726z-138a.md
file.251.verdict=skipped
file.251.reason=generated
file.252.path=.specify/session/20261224T084015Z-run-determination-skill-review-sdd-process-r20261224t025726z.md
file.252.verdict=skipped
file.252.reason=generated
file.253.path=.specify/session/20261224T084016Z-run-determination-skill-code-review-r20261224t025726z-138a.md
file.253.verdict=skipped
file.253.reason=generated
file.254.path=.specify/session/20261224T084016Z-run-determination-skill-review-feature-quality-r20261224t025.md
file.254.verdict=skipped
file.254.reason=generated
file.255.path=.specify/shared/definitions/agent-definitions.md
file.255.verdict=skipped
file.255.reason=generated
file.256.path=.specify/shared/definitions/dogfooding-definitions.md
file.256.verdict=skipped
file.256.reason=generated
file.257.path=.specify/shared/definitions/prompt-adherence-definitions.md
file.257.verdict=skipped
file.257.reason=generated
file.258.path=.specify/shared/definitions/tool-definitions.md
file.258.verdict=skipped
file.258.reason=generated
file.259.path=.specify/shared/workflow/agent-configuration.md
file.259.verdict=skipped
file.259.reason=generated
file.260.path=.specify/shared/workflow/symlink-model.md
file.260.verdict=skipped
file.260.reason=generated
file.261.path=.specify/skills/sdd-house-keeping/scripts/logical-framework.py
file.261.verdict=skipped
file.261.reason=generated
file.262.path=.specify/skills/sdd-house-keeping/scripts/mechanism-inventory.py
file.262.verdict=skipped
file.262.reason=generated
file.263.path=.specify/skills/sdd-project-setup/SKILL.md
file.263.verdict=skipped
file.263.reason=generated
file.264.path=.specify/skills/sdd-project-setup/references/setup-recipes.md
file.264.verdict=skipped
file.264.reason=generated
file.265.path=.specify/skills/sdd-project-setup/scripts/logical-framework.py
file.265.verdict=skipped
file.265.reason=generated
file.266.path=.specify/skills/sdd-project-setup/scripts/mechanism-inventory.py
file.266.verdict=skipped
file.266.reason=generated
file.267.path=.specify/specs/138-agent-support-rebalance/baseline-failed.txt
file.267.verdict=skipped
file.267.reason=generated
file.268.path=.specify/specs/138-agent-support-rebalance/checkpoints/07-implement.md
file.268.verdict=reviewed
file.269.path=.specify/specs/138-agent-support-rebalance/code-review.md
file.269.verdict=reviewed
file.270.path=.specify/specs/138-agent-support-rebalance/coverage-baseline.txt
file.270.verdict=skipped
file.270.reason=generated
file.271.path=.specify/specs/138-agent-support-rebalance/notes/pre-change-measurements.md
file.271.verdict=reviewed
file.272.path=.specify/specs/138-agent-support-rebalance/notes/quickstart-run.md
file.272.verdict=reviewed
file.273.path=.specify/specs/138-agent-support-rebalance/notes/red-first-evidence.md
file.273.verdict=reviewed
file.274.path=.specify/specs/138-agent-support-rebalance/plan.md
file.274.verdict=reviewed
file.275.path=.specify/specs/138-agent-support-rebalance/review.md
file.275.verdict=reviewed
file.276.path=.specify/specs/138-agent-support-rebalance/tasks.md
file.276.verdict=reviewed
file.277.path=.specify/specs/138-agent-support-rebalance/test-evidence/close-out-receipt.txt
file.277.verdict=skipped
file.277.reason=generated
file.278.path=.specify/specs/138-agent-support-rebalance/test-evidence/closure-containment.txt
file.278.verdict=skipped
file.278.reason=generated
file.279.path=.specify/specs/138-agent-support-rebalance/test-evidence/closure-count-consistency.txt
file.279.verdict=skipped
file.279.reason=generated
file.280.path=.specify/specs/138-agent-support-rebalance/test-evidence/closure-verdict-rerun.json
file.280.verdict=skipped
file.280.reason=generated
file.281.path=.specify/specs/138-agent-support-rebalance/test-evidence/closure-verdict.json
file.281.verdict=skipped
file.281.reason=generated
file.282.path=.specify/specs/138-agent-support-rebalance/test-evidence/docs-sync-eval.txt
file.282.verdict=skipped
file.282.reason=generated
file.283.path=.specify/specs/138-agent-support-rebalance/test-evidence/driver-u4-implement-115.json
file.283.verdict=skipped
file.283.reason=generated
file.284.path=.specify/specs/138-agent-support-rebalance/test-evidence/e2-baseline-run.txt
file.284.verdict=skipped
file.284.reason=generated
file.285.path=.specify/specs/138-agent-support-rebalance/test-evidence/eas-snapshot-2839deb8e.txt
file.285.verdict=skipped
file.285.reason=generated
file.286.path=.specify/specs/138-agent-support-rebalance/test-evidence/glossary-conflict.txt
file.286.verdict=skipped
file.286.reason=generated
file.287.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-integrate-gitignore-gate.txt
file.287.verdict=skipped
file.287.reason=generated
file.288.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg1-gitignore-gate-tasks.txt
file.288.verdict=skipped
file.288.reason=generated
file.289.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg1-gitignore-gate-tests.txt
file.289.verdict=skipped
file.289.reason=generated
file.290.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg1-gitignore-gate.txt
file.290.verdict=skipped
file.290.reason=generated
file.291.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg2-gitignore-gate-evidence.txt
file.291.verdict=skipped
file.291.reason=generated
file.292.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg2-gitignore-gate-tasks.txt
file.292.verdict=skipped
file.292.reason=generated
file.293.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg2-gitignore-gate-tests.txt
file.293.verdict=skipped
file.293.reason=generated
file.294.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg2-gitignore-gate-us1.txt
file.294.verdict=skipped
file.294.reason=generated
file.295.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg3-gitignore-gate-docs.txt
file.295.verdict=skipped
file.295.reason=generated
file.296.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg3-gitignore-gate-evidence.txt
file.296.verdict=skipped
file.296.reason=generated
file.297.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg3-gitignore-gate-impl.txt
file.297.verdict=skipped
file.297.reason=generated
file.298.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg4-gitignore-gate.txt
file.298.verdict=skipped
file.298.reason=generated
file.299.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg5-gitignore-gate-check-ignore.txt
file.299.verdict=skipped
file.299.reason=generated
file.300.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg5-gitignore-gate.txt
file.300.verdict=skipped
file.300.reason=generated
file.301.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg6-gitignore-gate-check-ignore.txt
file.301.verdict=skipped
file.301.reason=generated
file.302.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-pkg6-gitignore-gate.txt
file.302.verdict=skipped
file.302.reason=generated
file.303.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-repair-1-repin.txt
file.303.verdict=skipped
file.303.reason=generated
file.304.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-u4-115-guard-new-vs-baseline.txt
file.304.verdict=skipped
file.304.reason=generated
file.305.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement-u4-115-guard.txt
file.305.verdict=skipped
file.305.reason=generated
file.306.path=.specify/specs/138-agent-support-rebalance/test-evidence/implement.jsonl
file.306.verdict=skipped
file.306.reason=generated
file.307.path=.specify/specs/138-agent-support-rebalance/test-evidence/mutation-drill.txt
file.307.verdict=skipped
file.307.reason=generated
file.308.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg1-guard-redcheck.txt
file.308.verdict=skipped
file.308.reason=generated
file.309.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg1-repin-redcheck.txt
file.309.verdict=skipped
file.309.reason=generated
file.310.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg2-baseline-pointer.txt
file.310.verdict=skipped
file.310.reason=generated
file.311.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg2-new-failures.txt
file.311.verdict=skipped
file.311.reason=generated
file.312.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg2-red-run-new-guards.txt
file.312.verdict=skipped
file.312.reason=generated
file.313.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg2-red-run-repinned.txt
file.313.verdict=skipped
file.313.reason=generated
file.314.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg2-targeted-failed.txt
file.314.verdict=skipped
file.314.reason=generated
file.315.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg2-targeted-summary.txt
file.315.verdict=skipped
file.315.reason=generated
file.316.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg2-targeted-tests.txt
file.316.verdict=skipped
file.316.reason=generated
file.317.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg2-us1-targeted-run.txt
file.317.verdict=skipped
file.317.reason=generated
file.318.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg3-doc-projection-check.txt
file.318.verdict=skipped
file.318.reason=generated
file.319.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg3-new-failures.txt
file.319.verdict=skipped
file.319.reason=generated
file.320.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg3-qs-s4.txt
file.320.verdict=skipped
file.320.reason=generated
file.321.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg3-qs-s5.txt
file.321.verdict=skipped
file.321.reason=generated
file.322.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg3-t039-helper-check.txt
file.322.verdict=skipped
file.322.reason=generated
file.323.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg3-targeted-failed-names.txt
file.323.verdict=skipped
file.323.reason=generated
file.324.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg3-targeted-failed.txt
file.324.verdict=skipped
file.324.reason=generated
file.325.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg3-targeted-summary.txt
file.325.verdict=skipped
file.325.reason=generated
file.326.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg3-targeted-tests.txt
file.326.verdict=skipped
file.326.reason=generated
file.327.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg3-us2-targeted-run.txt
file.327.verdict=skipped
file.327.reason=generated
file.328.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg3-us3-targeted-run.txt
file.328.verdict=skipped
file.328.reason=generated
file.329.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg4-checks.txt
file.329.verdict=skipped
file.329.reason=generated
file.330.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg4-new-failures.txt
file.330.verdict=skipped
file.330.reason=generated
file.331.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg4-render-check.txt
file.331.verdict=skipped
file.331.reason=generated
file.332.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg4-targeted-failed-names.txt
file.332.verdict=skipped
file.332.reason=generated
file.333.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg4-targeted-summary.txt
file.333.verdict=skipped
file.333.reason=generated
file.334.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg4-targeted-tests.txt
file.334.verdict=skipped
file.334.reason=generated
file.335.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-new-failures.txt
file.335.verdict=skipped
file.335.reason=generated
file.336.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-t053-audit.txt
file.336.verdict=skipped
file.336.reason=generated
file.337.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-t055-mirror-lock.txt
file.337.verdict=skipped
file.337.reason=generated
file.338.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-t057-history-boundary.txt
file.338.verdict=skipped
file.338.reason=generated
file.339.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-t058-nongoals-isolation.txt
file.339.verdict=skipped
file.339.reason=generated
file.340.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-t059-external-facts.txt
file.340.verdict=skipped
file.340.reason=generated
file.341.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-t060-ost-neutral.txt
file.341.verdict=skipped
file.341.reason=generated
file.342.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-t062-wrapup.txt
file.342.verdict=skipped
file.342.reason=generated
file.343.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-t063-asset-boundary.txt
file.343.verdict=skipped
file.343.reason=generated
file.344.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-targeted-failed-names.txt
file.344.verdict=skipped
file.344.reason=generated
file.345.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-targeted-summary.txt
file.345.verdict=skipped
file.345.reason=generated
file.346.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg5-targeted-tests.txt
file.346.verdict=skipped
file.346.reason=generated
file.347.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-gate1-failed-names.txt
file.347.verdict=skipped
file.347.reason=generated
file.348.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-gate1-new-failures.txt
file.348.verdict=skipped
file.348.reason=generated
file.349.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-gate1-targeted.txt
file.349.verdict=skipped
file.349.reason=generated
file.350.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-gate2-mirrors.txt
file.350.verdict=skipped
file.350.reason=generated
file.351.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-gates.txt
file.351.verdict=skipped
file.351.reason=generated
file.352.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-quickstart-s10.txt
file.352.verdict=skipped
file.352.reason=generated
file.353.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-quickstart-s2.txt
file.353.verdict=skipped
file.353.reason=generated
file.354.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-quickstart-s3.txt
file.354.verdict=skipped
file.354.reason=generated
file.355.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-quickstart-s4.txt
file.355.verdict=skipped
file.355.reason=generated
file.356.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-quickstart-s5.txt
file.356.verdict=skipped
file.356.reason=generated
file.357.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-quickstart-s6.txt
file.357.verdict=skipped
file.357.reason=generated
file.358.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-quickstart-s7.txt
file.358.verdict=skipped
file.358.reason=generated
file.359.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-quickstart-s9.txt
file.359.verdict=skipped
file.359.reason=generated
file.360.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-t067-gate1-failed-names.txt
file.360.verdict=skipped
file.360.reason=generated
file.361.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-t067-gate1-targeted.txt
file.361.verdict=skipped
file.361.reason=generated
file.362.path=.specify/specs/138-agent-support-rebalance/test-evidence/pkg6-t067-new-failures.txt
file.362.verdict=skipped
file.362.reason=generated
file.363.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-arc-output.txt
file.363.verdict=skipped
file.363.reason=generated
file.364.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-arc.json
file.364.verdict=skipped
file.364.reason=generated
file.365.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-base.txt
file.365.verdict=skipped
file.365.reason=generated
file.366.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-capture-output.txt
file.366.verdict=skipped
file.366.reason=generated
file.367.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-code-notes.txt
file.367.verdict=skipped
file.367.reason=generated
file.368.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-code-start.txt
file.368.verdict=skipped
file.368.reason=generated
file.369.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-dispatch-fallback.txt
file.369.verdict=skipped
file.369.reason=generated
file.370.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-docs-sync-eval.txt
file.370.verdict=skipped
file.370.reason=generated
file.371.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-gitignore-gate.txt
file.371.verdict=skipped
file.371.reason=generated
file.372.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-mirrors.txt
file.372.verdict=skipped
file.372.reason=generated
file.373.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-new-failures.txt
file.373.verdict=skipped
file.373.reason=generated
file.374.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-receipt-output.txt
file.374.verdict=skipped
file.374.reason=generated
file.375.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-repair-r1-suite.txt
file.375.verdict=skipped
file.375.reason=generated
file.376.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-repair-r1-summary.md
file.376.verdict=skipped
file.376.reason=generated
file.377.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-report-json.txt
file.377.verdict=skipped
file.377.reason=generated
file.378.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-report-output.txt
file.378.verdict=skipped
file.378.reason=generated
file.379.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-selected-paths.txt
file.379.verdict=skipped
file.379.reason=generated
file.380.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-selection.txt
file.380.verdict=skipped
file.380.reason=generated
file.381.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-smoke.rc
file.381.verdict=skipped
file.381.reason=generated
file.382.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-smoke.txt
file.382.verdict=skipped
file.382.reason=generated
file.383.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-targeted-failed.txt
file.383.verdict=skipped
file.383.reason=generated
file.384.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-targeted.rc
file.384.verdict=skipped
file.384.reason=generated
file.385.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-targeted.txt
file.385.verdict=skipped
file.385.reason=generated
file.386.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-triage.txt
file.386.verdict=skipped
file.386.reason=generated
file.387.path=.specify/specs/138-agent-support-rebalance/test-evidence/review-wrapup.txt
file.387.verdict=skipped
file.387.reason=generated
file.388.path=.specify/specs/138-agent-support-rebalance/test-evidence/review.jsonl
file.388.verdict=skipped
file.388.reason=generated
file.389.path=.specify/specs/138-agent-support-rebalance/test-evidence/smoke-2026-12-24.txt
file.389.verdict=skipped
file.389.reason=generated
file.390.path=.specify/specs/138-agent-support-rebalance/test-evidence/stage-evidence-index.md
file.390.verdict=skipped
file.390.reason=generated
file.391.path=.specify/specs/138-agent-support-rebalance/test-evidence/u4-rerun.json
file.391.verdict=skipped
file.391.reason=generated
file.392.path=.specify/specs/138-agent-support-rebalance/test-evidence/verbatim-check-tasks.txt
file.392.verdict=skipped
file.392.reason=generated
file.393.path=.specify/specs/138-agent-support-rebalance/verification.md
file.393.verdict=reviewed
file.394.path=.specify/templates/claudeignore-template
file.394.verdict=skipped
file.394.reason=generated
file.395.path=.specify/templates/instructions-template.md
file.395.verdict=skipped
file.395.reason=generated
file.396.path=.specify/templates/plan-template.md
file.396.verdict=skipped
file.396.reason=generated
file.397.path=.specify/templates/skills-template.md
file.397.verdict=skipped
file.397.reason=generated
file.398.path=.specify/templates/tools.md
file.398.verdict=skipped
file.398.reason=generated
file.399.path=CLAUDE.md
file.399.verdict=skipped
file.399.reason=generated
file.400.path=README.md
file.400.verdict=reviewed
file.401.path=docs/concepts/overview.md
file.401.verdict=reviewed
file.402.path=docs/reference/agents/command-and-skills.md
file.402.verdict=reviewed
file.403.path=docs/reference/agents/templates-and-agents.md
file.403.verdict=reviewed
file.404.path=docs/reference/cli/claude-code.md
file.404.verdict=reviewed
file.405.path=docs/reference/cli/codex-cli.md
file.405.verdict=reviewed
file.406.path=docs/reference/cli/deepseek-harness.md
file.406.verdict=reviewed
file.407.path=docs/reference/cli/github-copilot.md
file.407.verdict=reviewed
file.408.path=docs/reference/cli/hermes-agent.md
file.408.verdict=reviewed
file.409.path=docs/reference/cli/opencode.md
file.409.verdict=reviewed
file.410.path=docs/reference/cli/qoder-cli.md
file.410.verdict=reviewed
file.411.path=docs/reference/cli/qoder-ide.md
file.411.verdict=reviewed
file.412.path=docs/reference/cli/qoder.md
file.412.verdict=reviewed
file.413.path=docs/reference/cli/supported-agent-tools.md
file.413.verdict=reviewed
file.414.path=docs/reference/commands/agents.md
file.414.verdict=reviewed
file.415.path=docs/reference/commands/instructions.md
file.415.verdict=reviewed
file.416.path=docs/reference/commands/tools.md
file.416.verdict=reviewed
file.417.path=docs/reference/skills/claude.md
file.417.verdict=reviewed
file.418.path=docs/reference/skills/copilot.md
file.418.verdict=reviewed
file.419.path=docs/reference/skills/qoder.md
file.419.verdict=reviewed
file.420.path=docs/reference/skills/sdd-project-setup.md
file.420.verdict=reviewed
file.421.path=docs/tutorials/installation.md
file.421.verdict=reviewed
file.422.path=docs/tutorials/quickstart.md
file.422.verdict=reviewed
file.423.path=scripts/bash/generate-instructions.sh
file.423.verdict=reviewed
file.424.path=scripts/bash/research-project.sh
file.424.verdict=reviewed
file.425.path=scripts/python/regen-command-copies.py
file.425.verdict=reviewed
file.426.path=scripts/python/sanitize-utils.py
file.426.verdict=reviewed
file.427.path=scripts/python/seal-utils.py
file.427.verdict=reviewed
file.428.path=scripts/python/surface-interface-check.py
file.428.verdict=reviewed
file.429.path=shared/definitions/agent-definitions.md
file.429.verdict=reviewed
file.430.path=shared/definitions/dogfooding-definitions.md
file.430.verdict=reviewed
file.431.path=shared/definitions/prompt-adherence-definitions.md
file.431.verdict=reviewed
file.432.path=shared/definitions/tool-definitions.md
file.432.verdict=reviewed
file.433.path=shared/workflow/agent-configuration.md
file.433.verdict=reviewed
file.434.path=shared/workflow/symlink-model.md
file.434.verdict=reviewed
file.435.path=skills/external/sdd-house-keeping/scripts/logical-framework.py
file.435.verdict=reviewed
file.436.path=skills/external/sdd-house-keeping/scripts/mechanism-inventory.py
file.436.verdict=reviewed
file.437.path=skills/external/sdd-project-setup/SKILL.md
file.437.verdict=reviewed
file.438.path=skills/external/sdd-project-setup/references/setup-recipes.md
file.438.verdict=reviewed
file.439.path=skills/external/sdd-project-setup/scripts/logical-framework.py
file.439.verdict=reviewed
file.440.path=skills/external/sdd-project-setup/scripts/mechanism-inventory.py
file.440.verdict=reviewed
file.441.path=src/specify_cli/__init__.py
file.441.verdict=reviewed
file.442.path=templates/claudeignore-template
file.442.verdict=reviewed
file.443.path=templates/commands/agents.md
file.443.verdict=reviewed
file.444.path=templates/commands/instructions.md
file.444.verdict=reviewed
file.445.path=templates/commands/tools.md
file.445.verdict=reviewed
file.446.path=templates/instructions-template.md
file.446.verdict=reviewed
file.447.path=templates/plan-template.md
file.447.verdict=reviewed
file.448.path=templates/skills-template.md
file.448.verdict=reviewed
file.449.path=templates/tools.md
file.449.verdict=reviewed
file.450.path=tests/conftest.py
file.450.verdict=reviewed
file.451.path=tests/contract/test_agent_chain_guards.py
file.451.verdict=reviewed
file.452.path=tests/contract/test_agent_dispatch_mechanism.py
file.452.verdict=reviewed
file.453.path=tests/contract/test_agent_render.py
file.453.verdict=reviewed
file.454.path=tests/contract/test_agent_render_migration.py
file.454.verdict=reviewed
file.455.path=tests/contract/test_agent_support_set_contract.py
file.455.verdict=reviewed
file.456.path=tests/contract/test_agent_surface_docs.py
file.456.verdict=reviewed
file.457.path=tests/contract/test_agents_run_command_contract.py
file.457.verdict=reviewed
file.458.path=tests/contract/test_analyze_report_persistence.py
file.458.verdict=reviewed
file.459.path=tests/contract/test_anchor_command_surface.py
file.459.verdict=reviewed
file.460.path=tests/contract/test_capability_matrix_contract.py
file.460.verdict=reviewed
file.461.path=tests/contract/test_checklist_gate.py
file.461.verdict=reviewed
file.462.path=tests/contract/test_cleanup_obsolete_assets.py
file.462.verdict=reviewed
file.463.path=tests/contract/test_client_improve_loop.py
file.463.verdict=reviewed
file.464.path=tests/contract/test_closure_hard_gate.py
file.464.verdict=reviewed
file.465.path=tests/contract/test_codex_init_contract.py
file.465.verdict=reviewed
file.466.path=tests/contract/test_decision_batch_contract.py
file.466.verdict=reviewed
file.467.path=tests/contract/test_deepseek_harness_contract.py
file.467.verdict=reviewed
file.468.path=tests/contract/test_derive_command_surface.py
file.468.verdict=reviewed
file.469.path=tests/contract/test_expression_gate_wiring.py
file.469.verdict=reviewed
file.470.path=tests/contract/test_fast_fail_discipline.py
file.470.verdict=reviewed
file.471.path=tests/contract/test_feedback_command_template.py
file.471.verdict=reviewed
file.472.path=tests/contract/test_feedback_two_path_routing.py
file.472.verdict=reviewed
file.473.path=tests/contract/test_git_workflow_observe.py
file.473.verdict=reviewed
file.474.path=tests/contract/test_glossary_mechanism.py
file.474.verdict=reviewed
file.475.path=tests/contract/test_goal_migration.py
file.475.verdict=reviewed
file.476.path=tests/contract/test_goal_targets_engine.py
file.476.verdict=reviewed
file.477.path=tests/contract/test_hermes_init_contract.py
file.477.verdict=reviewed
file.478.path=tests/contract/test_humanize_command_surface.py
file.478.verdict=reviewed
file.479.path=tests/contract/test_legacy_asset_cleanup_contract.py
file.479.verdict=reviewed
file.480.path=tests/contract/test_line_registration_wiring.py
file.480.verdict=reviewed
file.481.path=tests/contract/test_migrate_distribution_assembly.py
file.481.verdict=reviewed
file.482.path=tests/contract/test_migrate_engine_contract.py
file.482.verdict=reviewed
file.483.path=tests/contract/test_mirror_root_guard.py
file.483.verdict=reviewed
file.484.path=tests/contract/test_path_time_positioning_engine.py
file.484.verdict=reviewed
file.485.path=tests/contract/test_path_time_positioning_wiring.py
file.485.verdict=reviewed
file.486.path=tests/contract/test_pin_audit_wiring.py
file.486.verdict=reviewed
file.487.path=tests/contract/test_proactive_trigger_section.py
file.487.verdict=reviewed
file.488.path=tests/contract/test_qoder_command_frontmatter.py
file.488.verdict=reviewed
file.489.path=tests/contract/test_qoder_family_render_contract.py
file.489.verdict=reviewed
file.490.path=tests/contract/test_render_trigger_cli.py
file.490.verdict=reviewed
file.491.path=tests/contract/test_run_checks.py
file.491.verdict=reviewed
file.492.path=tests/contract/test_sanitize_renumber_lane.py
file.492.verdict=reviewed
file.493.path=tests/contract/test_sanitize_retention_lane.py
file.493.verdict=reviewed
file.494.path=tests/contract/test_sanitize_template.py
file.494.verdict=reviewed
file.495.path=tests/contract/test_sdd_diffusion.py
file.495.verdict=reviewed
file.496.path=tests/contract/test_session_command_surface.py
file.496.verdict=reviewed
file.497.path=tests/contract/test_skills_symlink_regression.py
file.497.verdict=reviewed
file.498.path=tests/contract/test_stateful_skill_surfaces.py
file.498.verdict=reviewed
file.499.path=tests/contract/test_status_digest.py
file.499.verdict=reviewed
file.500.path=tests/contract/test_summary_trigger.py
file.500.verdict=reviewed
file.501.path=tests/contract/test_surface_interface_contract.py
file.501.verdict=reviewed
file.502.path=tests/contract/test_teaching_surfaces.py
file.502.verdict=reviewed
file.503.path=tests/contract/test_team_command_routing.py
file.503.verdict=reviewed
file.504.path=tests/contract/test_team_view_command.py
file.504.verdict=reviewed
file.505.path=tests/contract/test_tool_mapping.py
file.505.verdict=reviewed
file.506.path=tests/contract/test_tools_domain.py
file.506.verdict=reviewed
file.507.path=tests/contract/test_upgrade_end_state.py
file.507.verdict=reviewed
file.508.path=tests/fixtures/ai_tools_support.py
file.508.verdict=reviewed
file.509.path=tests/integration/test_ai_tools_init_all_assistants.py
file.509.verdict=reviewed
file.510.path=tests/integration/test_ai_tools_instruction_preservation.py
file.510.verdict=reviewed
file.511.path=tests/integration/test_ai_tools_multi_assistant_coexistence.py
file.511.verdict=reviewed
file.512.path=tests/integration/test_ai_tools_partial_core_repair.py
file.512.verdict=reviewed
file.513.path=tests/integration/test_ai_tools_refresh_isolation.py
file.513.verdict=reviewed
file.514.path=tests/integration/test_ai_tools_repeat_run_idempotence.py
file.514.verdict=reviewed
file.515.path=tests/integration/test_ai_tools_validation_summary.py
file.515.verdict=reviewed
file.516.path=tests/integration/test_claude_refresh.py
file.516.verdict=reviewed
file.517.path=tests/integration/test_claude_validation.py
file.517.verdict=reviewed
file.518.path=tests/integration/test_hermes_init.py
file.518.verdict=reviewed
file.519.path=tests/integration/test_init_agents.py
file.519.verdict=reviewed
file.520.path=tests/integration/test_path_time_positioning_init.py
file.520.verdict=reviewed
file.521.path=tests/integration/test_persistent_agent_lifecycle.py
file.521.verdict=reviewed
file.522.path=tests/integration/test_sanitize_us2.py
file.522.verdict=reviewed
file.523.path=tests/integration/test_shared_dir_install.py
file.523.verdict=reviewed
file.524.path=tests/integration/test_specify_gitignore_install.py
file.524.verdict=reviewed
file.525.path=tests/unit/test_ai_tools_support_matrix.py
file.525.verdict=reviewed
file.526.path=tests/unit/test_claude_command_generation.py
file.526.verdict=reviewed
file.527.path=tests/unit/test_claude_ignore_policy.py
file.527.verdict=reviewed
file.528.path=tests/unit/test_cli_toml_command_render.py
file.528.verdict=reviewed
file.529.path=tests/unit/test_copilot_layout.py
file.529.verdict=reviewed
file.530.path=tests/unit/test_core_workspace_asset_preservation.py
file.530.verdict=reviewed
file.531.path=tests/unit/test_docs_obligation_reuse.py
file.531.verdict=reviewed
file.532.path=tests/unit/test_ensure_symlink.py
file.532.verdict=reviewed
file.533.path=tests/unit/test_init_summary_tiers.py
file.533.verdict=reviewed
file.534.path=tests/unit/test_initialization_result_summary.py
file.534.verdict=reviewed
file.535.path=tests/unit/test_migrate_planner.py
file.535.verdict=reviewed
file.536.path=tests/unit/test_qoder_bootstrap.py
file.536.verdict=reviewed
file.537.path=tests/unit/test_sanitize_checks_index.py
file.537.verdict=reviewed
file.538.path=tests/unit/test_sanitize_checks_migration.py
file.538.verdict=reviewed
file.539.path=tests/unit/test_tier_classification.py
file.539.verdict=reviewed
<!-- coverage-receipt:end -->
