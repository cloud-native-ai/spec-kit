# Verification Log — 009-claude-code-support

verification_date=2026-12-15
baseline_commit=2d94516e150dd7f3dbb22e0b4a7167e25852d913
baseline_date=2026-12-15
baseline_branch=master
baseline_tree_clean=dirty-other-batches (uncommitted changes from other five-layer-alignment batches; only 006/009/features paths touched by this batch)
implementation_note=evidence-completion batch w3-fu-006-009 (five-layer-alignment W3); executed QA scenarios and closed/dispositioned the 13 legacy unchecked rows honestly; no dated evidence rewritten

# -- Smoke test record (exactly one per feature) --

smoke_command=env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/unit/test_claude_command_generation.py tests/unit/test_claude_ignore_policy.py tests/integration/test_claude_refresh.py tests/integration/test_claude_validation.py -q
smoke_exit_code=0
smoke_evidence_path=.specify/specs/009-claude-code-support/test-evidence/2026-12-15-smoke.txt

# -- Success Criteria evaluation --

SC-001_status=pass
SC-001_value=timed walkthrough elapsed_seconds=4 (<180 s): `specify init --ai claude` (claude CLI 2.1.160 on PATH) + documented required instructions refresh step produced 33 .claude/commands/speckit.*.md, 20 .claude/agents, .claudeignore, .claude/skills -> ../.specify/skills, .specify/instructions.md, CLAUDE.md -> .specify/instructions.md, .claude/project_rules.md -> ../.specify/instructions.md
SC-001_note=single agent reviewer timed walkthrough (measurement source allows reviewer walkthroughs); specify init alone does not write instructions/CLAUDE.md — current documented Phase 1 requires the instructions refresh step (docs/tutorials/quickstart.md:278)
SC-001_evidence=test-evidence/2026-12-15-qa-validation.txt (scenario 1)

SC-002_status=pass
SC-002_value=canonical templates 33 / generated Claude commands 33 in repo and fresh init; missing=[] extra=[]; body signature preserved for all 33; $ARGUMENTS kept where template uses it; no unreplaced placeholders; AUTO-GENERATED marker present; coverage_pass=True
SC-002_note=command coverage audit; evidence test-evidence/2026-12-15-qa-validation.txt (scenario 8); test_claude_command_generation green in smoke
SC-002_evidence=test-evidence/2026-12-15-qa-validation.txt; test-evidence/2026-12-15-smoke.txt

SC-003_status=partial
SC-003_value=1 reviewer walkthrough: generated CLAUDE.md links instructions and .claude/commands/speckit.requirements.md exists; CLI next-steps prints `/speckit.requirements` in the start sequence; task identification completed 1/1 reviewer (no first-time user cohort)
SC-003_note=single agent reviewer walkthrough, not a first-time-user study; cannot establish 95% of first-time users
SC-003_blocked_at=2026-12-15 (no first-time user cohort available in this bounded environment)
SC-003_reduced_measurement=reviewer walkthrough of generated project outputs and documented start path (CLAUDE.md -> instructions, .claude/commands/speckit.requirements.md, CLI next-steps line); task completion recorded yes
SC-003_reduced_measurement_run=yes
SC-003_why_reduced_insufficient=a single experienced agent reviewer walkthrough measures one reviewer's discoverability, not the 95% first-time-user task-completion rate the criterion asserts
SC-003_unblock=run a first-use usability check / reviewer cohort walkthrough with >= 20 first-time users during acceptance review and record the task-completion rate
SC-003_evidence=test-evidence/2026-12-15-qa-validation.txt (scenario 1)

SC-004_status=pass
SC-004_value=current canonical surfaces consistently name Claude Code: AGENT_CONFIG claude (Claude Code, .claude/, https://www.anthropic.com/claude-code) matches README.md, docs/tutorials/installation.md, docs/reference/cli/supported-agent-tools.md; .specify/constitution.md and .specify/instructions.md name Claude Code; docs/reference/cli/claude-code.md present; `specify init --help` lists claude; zero contradictory Claude Code support claims found in the audited surfaces
SC-004_note=surface/release audit; behavioral gaps found by QA scenario 3/5 are recorded under Residual (they are implementation/expectation gaps, not contradictory support-surface claims)
SC-004_evidence=test-evidence/2026-12-15-qa-validation.txt (scenario 7); test-evidence/2026-12-15-package-audit.txt

SC-005_status=pass
SC-005_value=existing Copilot workspace with custom .github/prompts/speckit.plan.prompt.md: adding Claude left .github file list and custom content sha256-unchanged; Claude assets created (33 commands, .claudeignore, skills symlink); automated claude refresh/validation + ai-tools refresh-isolation/coexistence/instruction-preservation/repeat-run-idempotence tests green -> 100% of tested coexistence scenarios
SC-005_note=manual sample 1/1 + automated fixtures; evidence test-evidence/2026-12-15-qa-validation.txt (scenario 2), 2026-12-15-targeted-tests.txt, 2026-12-15-smoke.txt
SC-005_evidence=test-evidence/2026-12-15-qa-validation.txt; test-evidence/2026-12-15-targeted-tests.txt

deferred_tasks=T021,T037,T062
deferred_reason_summary=2026-12-15 QA executed: scenario 3 exposes FR-006 customized-file conflict/preservation gap (T037), scenario 5 lacks skipped-validation guidance message (T021); T062 full pytest regression not run in this bounded batch (dispatcher rule forbids full-suite runs; no dated 009 full-suite record found)

# -- Quickstart QA results (2026-12-15) --

Scenario 1: PASS (with note) — init + documented instructions step, 4 s; all Claude assets present.
Scenario 2: PASS — Copilot workspace untouched; custom Copilot content preserved; Claude assets created.
Scenario 3: PARTIAL / expectation NOT MET — extra user-authored files (.claude/agents/my-custom.md, .claude/commands/speckit.custom.md, .claude/settings.json) preserved; customized generated .claude/commands/speckit.requirements.md and .claudeignore overwritten by init refresh; regular-file CLAUDE.md and .claude/project_rules.md silently replaced by symlinks by generate-instructions.sh; no per-file conflict report (only generic non-empty-directory warning / anchor-skip lines). FR-006 gap.
Scenario 4: PASS — PATH without claude: exit 1, "'claude' not found - Claude Code is required for this project type.", install URL, --ignore-agent-tools tip.
Scenario 5: PARTIAL — exit 0 with structurally identical assets; output contains no explicit guidance that local Claude Code availability was not verified (expected bullet 3 unmet). FR-009 gap.
Scenario 6: PASS — .claudeignore excludes deps/build/cache/temp/env/secrets/VCS noise, keeps !.specify/instructions.md !.specify/specs/ !.claude/commands/; generated file equals template.
Scenario 7: PASS — support-surface + release audit zero contradictory claims; wheel audit includes claudeignore template and Claude metadata.
Scenario 8: PASS — 33/33 command coverage, descriptions/body intent preserved, $ARGUMENTS kept.

# -- Residuals / blockers --

R1 (FR-006, blocking): refresh of customized Claude Code files does not preserve or clearly report conflicts — generated command content and .claudeignore overwritten by init refresh; regular-file CLAUDE.md/.claude/project_rules.md replaced by symlinks on instruction refresh; no per-file conflict report; contract `claude-code-support.openapi.yaml` 409 ConflictResult / preservedCustomContent / conflictedAssets have no runtime implementation. Reopening condition: implement preservation/conflict-reporting behavior and re-run QA scenario 3.
R2 (FR-009, minor): `--ignore-agent-tools` skip path prints no explicit notice that Claude Code availability was not verified. Reopening condition: print the skipped-validation guidance and re-run QA scenario 5.
R3 (T062): full pytest regression suite not run in this bounded batch (dispatcher rule forbids full-suite runs) and no dated 009 full-suite record exists. Reopening condition: run the full suite via scripts/bash/run-tests.sh with name-level baseline comparison and record evidence.
R4 (DoD-2): historical red-first ordering ("tests written before implementation and fail first") is unverifiable from the tree — tests and implementation landed together in single commit 29cfe0f4b; no red-run record exists. Reopening condition: owner ruling on retroactive red-first evidence or waiver.
R5 (closure gate input defect): `closure-acceptance-check.py --spec-dir .specify/specs/009-claude-code-support --json` exits 2 because legacy requirements.md SC lines carry no `**Path**` marker and requirements.md/plan.md lack the closure schema (Runtime Stack & Dependency Ownership / Execution Premises / Inherited Blockers). No verdict produced (input defect, not a feature finding per acceptance-hardening.md). Reopening condition: dedicated schema-normalization owner flow, then re-run the checker.
R6 (test-suite consolidation): several original 009 test file paths referenced by checked task rows (e.g. test_claude_init.py, test_claude_support_matrix.py, test_claude_distribution.py) were consolidated/removed by later features (e.g. Feature 022); current equivalents were run (targeted run 53 passed, 1 pre-existing baseline failure unrelated: research.md short-description 78>50 listed in 067 baseline).

# -- Targeted test run (2026-12-15) --

53 passed, 1 failed: tests/contract/test_qoder_command_frontmatter.py::test_every_template_has_short_description — PRE-EXISTING baseline failure (templates/commands/research.md short-description 78 chars > 50; listed in .specify/specs/067-loop-efficiency-hardening/test-evidence/baseline-test-ids.txt:2113; unrelated, not fixed). Raw capture: test-evidence/2026-12-15-targeted-tests.txt.

# -- Registry / status decision (2026-12-15) --

Feature 021 claimed `Implemented`; the evidence above does not fully support that claim (FR-006 gap R1; FR-009 gap R2; unverified red-first R4; unrun full regression R3; closure gate input defect R5; DoD-1/DoD-7 unmet, DoD-2 unverified in tasks.md). Aligned status per shared/workflow/acceptance-hardening.md § Feature Status (audit correction `Implemented → Blocked`, citing this verification.md): registry row 021 and feature detail 021 set to `Blocked`. Reopening conditions: close R1/R2, complete R3/R4, normalize the legacy closure schema (R5), then re-run closure-acceptance-check and restore status only on evidence.

# -- Scope notes --

- tasks.md DoD rows were converted from legacy `- [ ]` checkboxes to the current template's non-checkbox `- DoD-N:` form; **DoD Status**: pending (DoD-1 and DoD-7 unmet, DoD-2 unverified) recorded in tasks.md.
- requirements.md `**Status**: Draft` left as authored per shared/workflow/feature-integration.md § Sole lifecycle status authority.
- review.md records an evidence-completion review (not a fresh four-segment implementation/code review of the historical change).
