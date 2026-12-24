# Quickstart Run — Feature 138 (138-agent-support-rebalance)

**Run ID**: r20261224T025726Z-138a
**Workspace**: `.specify/.tmp/sdd-loop/worktrees/138-agent-support-rebalance`
**Updated**: 2026-12-24 (implement pkg3, T030 / T040 — S-4 and S-5 samples; T064 full rehearsal S-2…S-7 / S-9 / S-10 appended)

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

## T064 — Full quickstart rehearsal (S-2, S-3, S-4, S-5, S-6, S-7, S-9, S-10) — 2026-12-24

**Run ID**: r20261224T025726Z-138a · implement pkg6 · workspace `.specify/.tmp/sdd-loop/worktrees/138-agent-support-rebalance`.
**CLI under test**: local source — `PYTHONPATH=src /usr/bin/python3 -c 'import sys, specify_cli; specify_cli.main()'`.
**Grammar**: all scratch roots under the sanctioned ignored `.specify/.tmp/qs-138-*`; pre-write
`python3 .specify/scripts/python/gitignore-gate.py check-ignore` on the 7 planned roots →
all `ignored`, `rc=0` (`test-evidence/implement-pkg6-gitignore-gate-check-ignore.txt`); all 23
created scratch paths re-read as `ignored`, `rc=0` (`test-evidence/implement-pkg6-gitignore-gate.txt`).
**Raw captures**: `test-evidence/pkg6-quickstart-s2.txt` … `pkg6-quickstart-s10.txt`.

### S-2 — 六键 `specify init --ai <key>` (route b)

- `init_rc=0` for all six keys: `codex`, `qodercli`, `deepseek-harness`, `hermes`, `qoder`, `qoder-ide`.
- Folders created: `codex → .codex/`; `qodercli`/`qoder`/`qoder-ide → .qoder/`; `deepseek-harness → .dsh/`; `hermes → .hermes/`.
- `.qoder/commands` lists `speckit.agents.md`, `speckit.analyze.md`, …; `.dsh/skills` lists `speckit-agents`, `speckit-analyze`, … .
- `DSH_BUNDLE_OK` (`speckit-plan/SKILL.md` present); `DSH_SKILLS_REAL_DIR` (real directory, not symlink);
  `DSH_NEGATIVE_OK` (no `.dsh/commands`, no `.dshignore`).
- Skills links present: `SKILLS_LINK` for `.codex/skills`, `.hermes/skills`,
  `.qoder/skills` (qodercli / qoder / qoder-ide — shared link); `deepseek-harness` creates none.

### S-3 — 移除/未知 key 写入前拒绝 (route b)

- `init --ai claude|copilot|opencode` → `rc=1`, message `Invalid AI assistant '<value>': was removed.` + six-key list;
  `Claude`/`unknown-key` → `rc=1`, `is unknown.` + six-key list; every target absent → `NO_WRITE`.
- `render-agents --ai qoder|deepseek-harness|claude|unknown-key` → `render_rc=2` (BadParameter) with input,
  reason (`is annotated non-render` / removed / unknown), `Official assistants:` six-key list and
  `Legal render values: qodercli, qoder-ide`; `NO_QODER_AGENTS`, `NO_MANIFEST`; workdir pre/post file list empty.

### S-4 — DeepSeek Harness SKILL.md bundle 样本 (route b; T030 sample above preserved, full rerun)

- `init_rc=0`; rerun `init --here --force` `rerun_rc=0`; `sha256sum -c` OK → `DSH_IDEMPOTENT_OK`.
- `speckit-plan/SKILL.md` frontmatter exactly `---/name/description/user-invocable/---` (3 fields); marker line +
  `Input convention:` line follow; `$ARGUMENTS` literal preserved; `__AGENT__` count `0`; `{ARGS}` count `0`.
- `bundle_count=33`; `DSH_SKILLS_REAL_DIR`; `DSH_NEGATIVE_OK`;
  `compute_command_coverage(..., "deepseek-harness")` → `generated_count=33, coverage_pct=100.0, missing=[]`, `coverage_rc=0`.
- Disclosure: the raw capture contains an initial ad-hoc probe assertion that wrongly treated
  `generated` as an integer (product output is a list); the corrected count assertion was appended to
  the same evidence file and exited `0`.

### S-5 — Qoder 共享 agent 渲染、幂等与 unmapped (route b; T040 sample above preserved, full rerun)

- `init_rc=0`; `render-agents --ai qodercli` `render_qodercli_rc=0`:
  `rendered 20 agent(s) for qodercli; unmapped intents on 20 agent(s): disable-model-invocation, display-color, run-turn-budget, user-invocable`;
  `.qoder/agents/sdd-plan-executor.agent.md` exists (`AGENT_FILE_OK`).
- `render-agents --ai qoder-ide` `render_qoderide_rc=0` (same summary); `byte_identical_rc=0`; `NO_OLD_FIELDS`.
- Target frontmatter carries common fields only; manifest `20 qoder-ide` (single entry per file).
- `render-agents --ai qoder` → `render_qoder_rc=2` (`is annotated non-render`); `QODER_AGENTS_REAL_DIR`.

### S-6 — 遗留物清理/保留与 migrate 同源 (route b)

Fixture constructed with `tests/fixtures/ai_tools_support.py` helpers: four legacy kinds + preserved
`manifest-hash-mismatch` / `wrong-type` / `symlink-target-mismatch` candidates + hand-edited
`removed-command` + non-candidate user files + Qoder shared surface.
- `migrate --dry-run --format json`: `dry_rc=1` (pending items); `legacy_count=13` across
  `removed-command`, `removed-compat-symlink`, `removed-ignore-file`, `removed-rendered-agent`;
  3 `legacy-preserved:` notes; tree digest unchanged → `dry_zero_write=True`.
- `migrate --apply --format json`: `apply_rc=0`, `outcome=applied`, 51 total items (13 legacy archived);
  receipt `recover_count=14`, `archives_count=14` (archive-first recover paths); preserved 3 remain and are reported.
- Rerun `migrate --dry-run`: `rerun_dry_rc=0`, `rerun_items=0`, 3 preserved notes remain.
- `init --here --force --ai codex --ignore-agent-tools --no-git`: `init_rc=0`;
  `no obsolete assets to remove; preserved 3 legacy candidate(s)` naming all three reasons; user files and
  Qoder assets intact.
- Disclosure: the raw capture's first ad-hoc summary filter used wrong item fields and printed
  `legacy_items 0`; the corrected extraction (reading each item's
  `#plan_obsolete_framework_asset_removals:<kind>` evidence) was appended to the same file and reports 13 items across four kinds.

### S-7 — 指令别名生成、仓库自用产物与镜像 (route b)

- Isolated fixture (`qs-138-alias-proj`, own `.git`, `.specify/templates/instructions-template.md`):
  `generator_rc=0`; supported aliases created exactly:
  `AGENTS.md`, `QODER.md`, `HERMES.md`, `.qoder/project_rules.md`, `.qoder/rules/instructions.md`;
  removed aliases and skills directory links absent (`ABSENT_AS_EXPECTED` ×10); `.specify/instructions.md` generated.
- Repo dogfooding: `REMOVED` for `CLAUDE.md`, `.claudeignore`, `.copilotignore`, `.claude/agents`,
  `.claude/commands`, `.github/agents`, `.github/prompts`, `.opencode`; `KEEP_CLAUDE_SETTINGS`;
  `QODER_RETAINED`; tracked `.claude` only `.claude/settings.local.json`; tracked `.github` and `.opencode` empty;
  `.qoder/agents` 39 files, `qoder_old_fields=0`; manifest `39 entry tool qodercli`.
- Mirrors: `mirror_rc=0`; `regen_rc=0`. `.specify/instructions.md` line 2 carries the six key names
  (`codex`, `qodercli`, `deepseek-harness`, `hermes`, `qoder`, `qoder-ide`), each key count ≥2; old product live mentions `0`.

### S-9 — 范围闭合、EAS 快照、verbatim 与结构不变量 (route a/b)

- EAS snapshot SHA-256 `a366a9b9e711df2712af68f8560f342307ea54a2f407873bf3ab60834caf31a3`; `member_count=403` == plan EAS declared.
- Changed-set classification (572 paths): `eas-member=403`, `spec-subtree-evidence=144`, `wrapup-record=25`, `outside=0`, `rc=0`.
- Verbatim payload: `chars=310 bytes=440 sha256=e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a`, `verbatim_rc=0`.
- Historical archive diff empty (`historical_diff_rc=0`).
- Structural invariants: `AGENT_CONFIG_OWNER_OK`, `OFFICIAL_KEYS_OWNER_OK`, `QODER_NO_OLD_FIELDS`, `DSH_NEGATIVE_OK`;
  `sync_mirrors_rc=0`; `regen_rc=0`; `test_registry_completeness.py` → `3 passed`, `registry_completeness_rc=0`
  (`**Total Features**: 132` == 132 data rows).

### S-10 — Teardown 与清理复算

- `rm -rf .specify/.tmp/qs-138-*` → `teardown_rc=0`; `find .specify/.tmp -maxdepth 1 -name 'qs-138-*'` no output;
  no scratch remains. `git status --short` at teardown showed only the new pkg6 evidence files produced by this rehearsal.
