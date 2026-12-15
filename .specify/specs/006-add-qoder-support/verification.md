# Verification Log — 006-add-qoder-support

verification_date=2026-12-15
baseline_commit=2d94516e150dd7f3dbb22e0b4a7167e25852d913
baseline_date=2026-12-15
baseline_branch=master
baseline_tree_clean=dirty-other-batches (uncommitted changes from other five-layer-alignment batches; only 006/009/features paths touched by this batch)
implementation_note=evidence-completion batch w3-fu-006-009 (five-layer-alignment W3); closed the 10 legacy unchecked rows with executed evidence; no dated evidence rewritten

# -- Smoke test record (exactly one per feature) --

smoke_command=env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_qoder_bootstrap.py tests/integration/test_ai_tools_init_all_assistants.py -q
smoke_exit_code=0
smoke_evidence_path=.specify/specs/006-add-qoder-support/test-evidence/2026-12-15-smoke.txt

# -- Success Criteria evaluation --

SC-001_status=pass
SC-001_value=2/2 initialization runs (new-project and existing-directory forced merge) produced 33 .qoder/commands/speckit.*.md, .qoder/skills -> ../.specify/skills symlink, 20 rendered .qoder/agents, and .specify/ core assets; after the documented required instructions refresh step, .qoder/project_rules.md, .qoder/rules/instructions.md, QODER.md, AGENTS.md link to .specify/instructions.md; smoke 7 passed exit 0
SC-001_note=manual sample 2/2 + automated bootstrap/init-all-assistants tests; evidence test-evidence/2026-12-15-qa-validation.txt (scenarios 1-4) and 2026-12-15-smoke.txt
SC-001_evidence=test-evidence/2026-12-15-qa-validation.txt; test-evidence/2026-12-15-smoke.txt

SC-002_status=pass
SC-002_value=missing-CLI failure path (PATH without qoder): exit 1, output "'qoder' not found - Qoder CLI is required for this project type.", install URL https://qoder.com/cli, tip "use --ignore-agent-tools to skip this check"; deterministic single failure branch 1/1
SC-002_note=evidence test-evidence/2026-12-15-qa-validation.txt (scenario 3)
SC-002_evidence=test-evidence/2026-12-15-qa-validation.txt

SC-003_status=pass
SC-003_value=current canonical support surfaces all carry Qoder consistently: README.md (1 hit, name+URL), docs/tutorials/installation.md (3), docs/tutorials/quickstart.md (4), docs/reference/cli/supported-agent-tools.md (6; key `qoder` + name), templates/plan-template.md (1), .specify/constitution.md (2), .specify/instructions.md (3), templates/instructions-template.md (3), `specify init --help` lists qoder; AGENT_CONFIG qoder name=`Qoder CLI`, folder=`.qoder/`, install_url=`https://qoder.com/cli`
SC-003_note=2026-12-15 surface audit; historical paths docs/installation.md and .ai/instructions.md were superseded by the docs restructure; templates/commands/agents.md no longer enumerates assistants (roster owner is AGENT_CONFIG); zero contradictions found
SC-003_evidence=test-evidence/2026-12-15-qa-validation.txt

SC-004_status=pass
SC-004_value=`uv build --wheel --out-dir .specify/.tmp/w3-fu-006-009/dist2` exit 0 in 1s produced specify_cli-0.0.22-py3-none-any.whl; wheel inspection: 33 templates/commands/*.md, instructions-template, plan-template, claudeignore-template, gitignore-specify-template, agents/shared/scripts/bash/skills/seed packaged, src AGENT_CONFIG carries qoder/claude metadata; all WHEEL_CHECK=True; no manual post-processing. Current tree ships the bash script variant only (scripts/bash; plus js/python tools).
SC-004_note=one standard packaging run; evidence test-evidence/2026-12-15-package-audit.txt
SC-004_evidence=test-evidence/2026-12-15-package-audit.txt

SC-005_status=pass
SC-005_value=refresh in existing dir (pre-existing user-notes.txt + custom .github/prompts/custom.prompt.md): exit 0, 33 Qoder commands regenerated, unrelated files sha256-unchanged; re-run refresh exit 0, 33 commands, unrelated unchanged; automated refresh-isolation / coexistence / repeat-run-idempotence / instruction-preservation tests green in targeted run (53 passed; 1 pre-existing baseline failure unrelated)
SC-005_note=manual sample 1/1 + multiple automated coexistence fixtures -> 100% >= 95%; evidence test-evidence/2026-12-15-qa-validation.txt (scenario 2) and 2026-12-15-targeted-tests.txt
SC-005_evidence=test-evidence/2026-12-15-qa-validation.txt; test-evidence/2026-12-15-targeted-tests.txt

deferred_tasks=
deferred_reason_summary=none

# -- FR coverage (evidence matrix for DoD-1) --

FR-001/FR-003/FR-008/FR-011: AGENT_CONFIG qoder metadata + `specify init --ai` help + new/existing init runs (QA scenarios 1-2); targeted tests.
FR-002/FR-005/FR-006: init asset generation + refresh preservation (QA scenarios 1-2, 4); test_qoder_bootstrap, test_ai_tools_init_all_assistants, refresh isolation/coexistence tests.
FR-004/FR-010: missing-CLI failure branch (scenario 3, exit 1); missing-local-templates edge probe (exit 1, "Local templates not found. GitHub download is no longer supported.") in test-evidence/2026-12-15-qa-validation.txt.
FR-007: wheel build + wheel content audit (2026-12-15-package-audit.txt).
FR-009: cross-assistant coexistence / refresh-isolation / instruction-preservation tests green; Qwen was removed later by Feature 022 (not by this feature).
FR-012/FR-013: support-surface audit zero contradictions; .specify/constitution.md and .specify/instructions.md list Qoder (scenario 5).

# -- Targeted test run (2026-12-15) --

53 passed, 1 failed: tests/contract/test_qoder_command_frontmatter.py::test_every_template_has_short_description — PRE-EXISTING baseline failure (templates/commands/research.md short-description is 78 chars > 50; same test id listed in .specify/specs/067-loop-efficiency-hardening/test-evidence/baseline-test-ids.txt:2113; unrelated to Qoder support, not fixed in this batch). Full raw capture: test-evidence/2026-12-15-targeted-tests.txt (runner exit 1).

# -- Closure gate reading (2026-12-15) --

`python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/006-add-qoder-support --json` exits 2 with an input error (recorded in test-evidence/2026-12-15-closure-gate.txt): the legacy requirements.md SC lines carry no `**Path**` marker and the legacy requirements.md/plan.md predate the Feature 081/084 closure schema (no Runtime Stack & Dependency Ownership section; no Execution Premises / Inherited Blockers sections). Per shared/workflow/acceptance-hardening.md § Closure Verdict an exit-2 input defect is never a verdict about the feature; no `final_path` record or verdict is produced.

Evidence-side completion conditions: tasks.md 34 task rows all `[X]`, 0 `[ ]`/`[>]`/`[~]`; 5/5 SC rows present and pass; smoke exit 0 with existing non-empty evidence file. No falsifying evidence against Feature 020 `Implemented`.

Residual / reopening condition: canonical closure gate cannot run until the legacy schema is normalized by a dedicated owner flow (add Flow Class / `**Path**` markers / Runtime Stack / Execution Premises / Inherited Blockers — semantic classification not recorded in the 2026 spec and not invented here); re-run `closure-acceptance-check.py` after that normalization.

# -- Scope notes --

- tasks.md DoD rows were converted from legacy `- [ ]` checkboxes to the current template's non-checkbox `- DoD-N:` form (tasks-template.md format rule) so DoD items are no longer counted as open work rows; **DoD Status**: green recorded in tasks.md.
- requirements.md `**Status**: Draft` left as authored per shared/workflow/feature-integration.md § Sole lifecycle status authority (requirements Status is an authoring annotation, not lifecycle state; registry is the sole lifecycle authority).
- review.md records an evidence-completion review (not a fresh four-segment implementation/code review of the historical change).
- Registry/status decision: Feature 020 row stays `Implemented` (evidence complete; no falsifying evidence); the closure-gate input defect is recorded above as the exact blocker with reopening condition.
