# Quickstart Run — Feature 138 (138-agent-support-rebalance)

**Run ID**: r20261224T025726Z-138a
**Workspace**: `.specify/.tmp/sdd-loop/worktrees/138-agent-support-rebalance`
**Updated**: 2026-12-24 (implement pkg3, T030 / T040 — S-4 and S-5 samples)

All temp projects ran under the sanctioned ignored root `.specify/.tmp/qs-138-*`
(checked with `python3 .specify/scripts/python/gitignore-gate.py check-ignore`: all
`ignored`, rc 0). Raw command output is captured in
`test-evidence/pkg3-qs-s4.txt` and `test-evidence/pkg3-qs-s5.txt`. T064 later extends
this file with the full S-2…S-7 / S-9 rehearsal.

## S-4 — DeepSeek Harness SKILL.md bundle sample (route (b)) — T030

**Command** (local source CLI: `PYTHONPATH=src python3 -c 'import specify_cli; specify_cli.main()'`):

```bash
rm -rf .specify/.tmp/qs-138-dsh
specify init .specify/.tmp/qs-138-dsh --ai deepseek-harness --no-git
sed -n '1,12p' .specify/.tmp/qs-138-dsh/.dsh/skills/speckit-plan/SKILL.md
sha256sum .specify/.tmp/qs-138-dsh/.dsh/skills/speckit-plan/SKILL.md > .specify/.tmp/qs-138-dsh.sha
(cd .specify/.tmp/qs-138-dsh && specify init --here --force --ai deepseek-harness --no-git)
sha256sum -c .specify/.tmp/qs-138-dsh.sha && echo DSH_IDEMPOTENT_OK
```

**Readings**:

- `init` rc 0; rerun `init --here --force` rc 0; `sha256sum -c` OK → `DSH_IDEMPOTENT_OK`.
- `speckit-plan/SKILL.md` frontmatter (exactly 3 fields):

```yaml
---
name: speckit-plan
description: 基于需求生成实现规划，产出 plan.md 设计产物
user-invocable: true
---
```

- Marker + fixed input convention lines immediately follow:

```text
<!-- AUTO-GENERATED from templates/commands/plan.md — do not edit; edit the source template, then run scripts/python/regen-command-copies.py [classification=external] -->
Input convention: `$ARGUMENTS` denotes the user input supplied with the invocation; DeepSeek Harness documents no runtime substitution.
```

- `.dsh/skills` is a real directory (not symlink) → `DSH_SKILLS_REAL_DIR`;
  `.dsh/commands` absent → `NO_DSH_COMMANDS`; `.dshignore` absent → `NO_DSHIGNORE`.
- Bundle count: 33; `compute_command_coverage(project, "deepseek-harness")` →
  `{"missing": [], "coverage_pct": 100.0, "generated": 33}`.
- Teardown: `rm -rf .specify/.tmp/qs-138-dsh .specify/.tmp/qs-138-dsh.sha`; no
  `qs-138-*` left under `.specify/.tmp`.

**Guard verification (T030)**: `tests/contract/test_deepseek_harness_contract.py`
9 passed (0 failed); DSH-relevant nodes of
`tests/contract/test_agent_support_set_contract.py` 6 passed (0 failed) — see
`test-evidence/pkg3-us2-targeted-run.txt`.

## S-5 — Qoder shared agent render, idempotence and unmapped (route (b)) — T040

**Command** (local source CLI):

```bash
rm -rf .specify/.tmp/qs-138-qoder
specify init .specify/.tmp/qs-138-qoder --ai qodercli --no-git --ignore-agent-tools
cd .specify/.tmp/qs-138-qoder
specify render-agents --ai qodercli
test -f .qoder/agents/sdd-plan-executor.agent.md
cp .qoder/agents/sdd-plan-executor.agent.md ../../.tmp/qs-138-qoder-a
specify render-agents --ai qoder-ide
diff -q ../../.tmp/qs-138-qoder-a .qoder/agents/sdd-plan-executor.agent.md
grep -nE 'maxTurns|^color:' .qoder/agents/sdd-plan-executor.agent.md || echo NO_OLD_FIELDS
python3 -c "import json;m=json.load(open('.specify/agents/.render-manifest.json'));print(len(m['entries']), m.get('tool'))"
specify render-agents --ai qoder
```

**Readings**:

- `init` rc 0.
- `render-agents --ai qodercli` rc 0:
  `rendered 20 agent(s) for qodercli; unmapped intents on 20 agent(s): disable-model-invocation, display-color, run-turn-budget, user-invocable`.
- `render-agents --ai qoder-ide` rc 0 with the same summary; `diff -q` →
  `byte_identical_rc=0` (dual-key output byte-identical).
- Target frontmatter carries only the common fields (`name`, `description`,
  `model`, `tools`, `skills`); `grep -nE 'maxTurns|^color:'` → `NO_OLD_FIELDS`.
- Manifest: `20 qoder-ide` (20 single entries, one per rendered file; no duplicate,
  no false backups on the repeated/alternating render).
- `render-agents --ai qoder` → rc 2 (`BadParameter`), message contains input `qoder`,
  `is annotated non-render`, the six-key list
  `codex, qodercli, deepseek-harness, hermes, qoder, qoder-ide`, and legal render
  values `qodercli, qoder-ide`.
- `.qoder/agents` is a real directory (not symlink) → `QODER_AGENTS_REAL_DIR`.
- Teardown: `rm -rf .specify/.tmp/qs-138-qoder .specify/.tmp/qs-138-qoder-a`; no
  `qs-138-*` left under `.specify/.tmp`.
- **Scope note**: this sample confirms the rendered target `.qoder/agents` carries no
  `maxTurns`/`color`. The repo dogfooding `.qoder/agents` (39 files) still carries
  the pre-rebalance fields until T046 (pkg4) re-renders it; pkg3 did not touch it.

**Guard verification (T040)**: `tests/contract/test_qoder_family_render_contract.py`,
`tests/contract/test_render_trigger_cli.py`, `tests/contract/test_agent_render.py`,
`tests/contract/test_agent_render_migration.py` → 38 passed, 0 failed — see
`test-evidence/pkg3-us3-targeted-run.txt`.
