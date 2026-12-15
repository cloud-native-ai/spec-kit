# W3 Instructions Batch Report — D6-F013

- Batch: `w3-instructions` (lane `/speckit.instructions`, team `five-layer-alignment`, run `r20261215T095429Z-94a2`, wave W3)
- Finding: **D6-F013** (P2, mechanisms, stale-claim, `.specify/instructions.md:286`)
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Date: 2026-12-15

## Status: completed

## Per-finding resolution

### D6-F013 — stale declared root path corrected in `.specify/instructions.md`

- Pre-change evidence:
  - `test -e /Users/liuqiming.lqm/project/cloud-native-ai/spec-kit` → exit 1 (path absent on this host).
  - `test -d /storage/project/cloud-native-ai/spec-kit` → exit 0 (actual repo root).
  - `.specify/instructions.md:286` before:
    `- **Root Path**: /Users/liuqiming.lqm/project/cloud-native-ai/spec-kit`
- Owner-flow execution (`manage-instructions` / `/speckit.instructions`, Action 5 § Section-by-section refresh):
  - Read the owner skill (`skills/internal/manage-instructions/SKILL.md`) and the generator (`.specify/scripts/bash/generate-instructions.sh`). Action 5's stale-fact rule says: update *only* the stale facts within the section, preserving surrounding prose/structure; "No wholesale replacement: modify only what mismatches; everything else stays byte-for-byte."
  - Regeneration via `generate-instructions.sh` was **not run**: when `.specify/instructions.md` exists the script keeps it as the refresh base and never rewrites existing sections (it only injects missing template sections), so it would not change this line; it would also create a timestamped backup, regenerate `.specify/tools/*.json`, touch `.gitignore` patterns, re-create symlinks and run glossary init — unrelated churn.
  - Applied the minimal one-line correction in place to `.specify/instructions.md`:
    `- **Root Path**: /storage/project/cloud-native-ai/spec-kit`
  - `git diff -- .specify/instructions.md` shows exactly 1 changed line (line 286); no other edits.
- Post-change verification:
  - `sed -n '286p' .specify/instructions.md` → `- **Root Path**: /storage/project/cloud-native-ai/spec-kit` (matches actual workdir `/storage/project/cloud-native-ai/spec-kit`).
  - `grep -c 'liuqiming\.lqm' .specify/instructions.md` → `0`.
  - Symlinks intact and all resolve to `.specify/instructions.md` (`test -L` yes, `test -e` yes, `readlink -f` = `/storage/project/cloud-native-ai/spec-kit/.specify/instructions.md`):
    - `AGENTS.md -> .specify/instructions.md`
    - `CLAUDE.md -> .specify/instructions.md`
    - `QODER.md -> .specify/instructions.md`
    - `HERMES.md -> .specify/instructions.md`
    - `.github/copilot-instructions.md -> ../.specify/instructions.md`
    - `.qoder/rules/instructions.md -> ../../.specify/instructions.md`
    - `.qoder/project_rules.md -> ../.specify/instructions.md`
    - `.claude/project_rules.md -> ../.specify/instructions.md`
    - `.opencode/instructions.md -> ../.specify/instructions.md`
    - `.github/skills -> ../.specify/skills` (resolves to `.specify/skills`, exists)
  - `git status --short -- .specify/instructions.md` → ` M .specify/instructions.md` only.
  - Targeted tests (canonical runner):
    `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_instructions_size_budget.py tests/contract/test_instructions_section_propagation.py tests/contract/test_skills_symlink_regression.py -q`
    → exit 0, `25 passed`.

## Commands and exits (summary)

| Command | Exit | Reading |
|---|---|---|
| `test -e /Users/liuqiming.lqm/project/cloud-native-ai/spec-kit` | 1 | declared path absent on host |
| `test -d /storage/project/cloud-native-ai/spec-kit` | 0 | actual workdir exists |
| `sed -n '286p' .specify/instructions.md` (before) | 0 | old `/Users/...` root path |
| `git diff -- .specify/instructions.md` (after) | 0 | one-line change only (line 286) |
| `sed -n '286p' .specify/instructions.md` (after) | 0 | `/storage/project/cloud-native-ai/spec-kit` |
| `grep -c 'liuqiming\.lqm' .specify/instructions.md` | 1 (grep count 0) | stale path gone from live instructions |
| symlink loop (`test -L` / `readlink` / `test -e`) | 0 | 10/10 links present and resolving |
| `run-tests.sh tests/contract/test_instructions_size_budget.py tests/contract/test_instructions_section_propagation.py tests/contract/test_skills_symlink_regression.py -q` | 0 | `25 passed` |

## Residual / blockers

- None for acceptance. No regeneration run; no backup artifact created.
- Historical dated records that also mention `/Users/liuqiming.lqm/...` (`.specify/session/**`, `.specify/archive/**`, `.specify/renumber/**`, `test-evidence/**`) are out of scope (waived under D2-F011 historical feature-doc path refs) and left untouched.

## Anomaly line

未发现异常

ALIGNMENT-REMEDIATION-DONE
