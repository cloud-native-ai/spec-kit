# Pre-change Measurements — Feature 138 (implement pkg1)

**Date**: 2026-12-24
**Stage**: implement (pkg1, T001–T012)
**Run ID**: r20261224T025726Z-138a
**Workspace**: `.specify/.tmp/sdd-loop/worktrees/138-agent-support-rebalance`
**HEAD at measurement time**: `db03723945320b464095f87d82b246b4b2451c6f`

## T001 — Implement-start baseline slot (E2, the only full run)

- **Command**: `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh --full --names-out .specify/specs/138-agent-support-rebalance/baseline-failed.txt`
- **Started**: 2026-12-24T06:17:07Z
- **Finished**: 2026-12-24T06:19:47Z
- **Exit code**: `1`
- **Passed**: `11981` (parallel pass 11965 + serial pass 16)
- **Failed**: `286` (parallel pass 284 + serial pass 2)
- **Skipped**: `4`
- **Failed-names path**: `.specify/specs/138-agent-support-rebalance/baseline-failed.txt`
- **Failed-names entries**: `286`
- **Failed-names SHA-256**: `5fcf23e928e9c44f322b17d81791f7210073be9b4f47ff7d78c782bcef433bc6`
- **Full output evidence**: `.specify/specs/138-agent-support-rebalance/test-evidence/e2-baseline-run.txt`
- **Runner mode line**: `mode=parallel workers=auto dist=load passes=2 tier=full excluded_slow=0` (`18 declared serial test(s)`)
- **Note**: This is the only `--full` invocation in implement; intermediate runs use targeted `--workers 4` / `--serial`.

## T002 — Pre-change measurements (re-derived 2026-12-24)

| Measurement | Command | Reading |
|---|---|---|
| FR definitions | `grep -cE '^- \*\*FR-[0-9]{3}\*\*:' .specify/specs/138-agent-support-rebalance/requirements.md` | `22` |
| SC definitions | `grep -cE '^- \*\*SC-[0-9]{3}\*\*:' .specify/specs/138-agent-support-rebalance/requirements.md` | `11` |
| Shared strings | `grep -cE '^\| `STR-[0-9]{3}`' .specify/specs/138-agent-support-rebalance/requirements.md` | `12` |
| Contract clauses | `python3 .specify/scripts/python/clause_extract.py .specify/specs/138-agent-support-rebalance/contracts/*.contract.md` | `48` = `14` (`support-set-and-profiles`) + `16` (`command-and-render`) + `18` (`rejection-cleanup-and-closeout`), form `md-bold-closed` |
| EAS members | `awk '/^### Expected Artifact Set/,/^### Mirror Obligations/' .specify/specs/138-agent-support-rebalance/plan.md \| grep -c '^\| `'` | `398` |
| Command templates | `ls templates/commands/*.md \| wc -l` | `33` stems |
| `.qoder/agents` tracked files | `git ls-files .qoder/agents \| wc -l` | `39` |
| `.qoder/agents` `maxTurns`/`color:` lines | `grep -nE 'maxTurns\|^color:' .qoder/agents/*.agent.md \| wc -l` | `76` |
| `.qoder/commands` tracked files | `git ls-files .qoder/commands \| wc -l` | `33` |
| Render manifest entries | `python3 -c "import json;print(len(json.load(open('.specify/agents/.render-manifest.json'))['entries']))"` | `28` |
| Repo dogfooding removal paths | `git ls-files CLAUDE.md .claudeignore .copilotignore .claude/agents .claude/commands .claude/project_rules.md .claude/skills .github/agents .github/prompts .github/copilot-instructions.md .github/skills .opencode/agents .opencode/command .opencode/instructions.md .opencode/skills \| wc -l` | `183` |
| Mirror check | `python3 .specify/scripts/python/sync-mirrors.py --check` | `rc=0` (templates 23; skills/external 540; skills/internal 163; agents 20; scripts 147; shared 153 byte-identical; 6 projections ok) |
| Command-copy check | `python3 scripts/python/regen-command-copies.py --check` | `rc=0` |
| First scratch probe ignore check | `python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/.tmp/probe-138-check` | `{"results":[{"path":".specify/.tmp/probe-138-check","verdict":"ignored"}]}` `rc=0` (`.specify/.gitignore:30:.tmp/`) |

## T003 — Clause coverage baseline and claim-time accounting

- **Freeze command**: `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/138-agent-support-rebalance --freeze > .specify/specs/138-agent-support-rebalance/coverage-baseline.txt` (`rc=0`)
- **Frozen baseline**: `787` lines = `2` header + `785` names; `files: 466 (parsed 359 + named 107)`; header `base-sha: db0372394532` (re-frozen at implement start; tasks stage had `0bf315d90d85`).
- **Claim-time accounting command**: `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/138-agent-support-rebalance` (`rc=0`)
- **Accounting reading**: `claimed clauses 48` (14+16+18 ascending unique), `FR 22/22`, `uncovered beyond baseline: 0`, `status: ok` (`0 error(s), 1 warning(s)` — pre-existing clause-unparsable 107 files, baseline-internal).
- **Evidence**: `.specify/specs/138-agent-support-rebalance/test-evidence/coverage-accounting.txt`

## T004 — Commission verbatim and plan-owned zero tasks-stage diff

- **Verbatim re-check**: payload window between `User description: "` and closing quote on the `**Input**` line → `310` chars / `440` UTF-8 bytes / SHA-256 `e7a4aa7e55013f5fb886fbe1bd76e9f564b0a54d908fea97a411f40bd2ab4d3a` → `compare_rc=0` (`PASS`); evidence `.specify/specs/138-agent-support-rebalance/test-evidence/verbatim-check-tasks.txt`.
- **Plan-owned artifacts** (`plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`, `feature-ref.md`): `git diff --name-only 44fbb9d6988b56deae053dee60a994312039165d..HEAD -- <plan-owned>` is empty; `git status --porcelain -- <plan-owned>` is empty; tasks commit `6350bf160` touched none; last change remains `44fbb9d69` (analyze repair-r3, approved baseline). Same evidence file.

## Gitignore Discipline (checkpoint ①)

- First-written scratch probe path `.specify/.tmp/probe-138-check` classified `ignored` (`.specify/.gitignore:30:.tmp/`) before any temp fixture creation.
- `notes/` and `test-evidence/` are intended deliverables (dated records) per the spec-subtree evidence class (C-46).
