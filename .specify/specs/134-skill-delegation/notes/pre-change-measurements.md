# Pre-change measurements — 134-skill-delegation (T001)

Date: 2026-12-21
Worktree: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/134-skill-delegation`
Branch: `134-skill-delegation`
HEAD at capture: `484e046de2581325aae035efd179e8950abf9da6`
`git status --porcelain`: empty (clean tree before the first task; the E2 baseline names file
`.specify/specs/134-skill-delegation/baseline-failed.txt` was written by the baseline run).

## 1. Backfill skill sizes (`wc -l`)

```text
$ wc -l skills/internal/manage-instructions/SKILL.md skills/internal/manage-todo/SKILL.md skills/internal/research-feature/SKILL.md skills/external/sdd-loop-driver/SKILL.md skills/external/sdd-project-setup/SKILL.md skills/external/sdd-house-keeping/SKILL.md skills/external/humanize-conclusion/SKILL.md skills/external/coaching-skills/SKILL.md
   448 skills/internal/manage-instructions/SKILL.md
   335 skills/internal/manage-todo/SKILL.md
   158 skills/internal/research-feature/SKILL.md
   292 skills/external/sdd-loop-driver/SKILL.md
   142 skills/external/sdd-project-setup/SKILL.md
   159 skills/external/sdd-house-keeping/SKILL.md
   138 skills/external/humanize-conclusion/SKILL.md
   335 skills/external/coaching-skills/SKILL.md
  2007 total
```

## 2. Key owner / surface document sizes (`wc -l`)

```text
$ wc -l shared/definitions/subagent-definitions.md shared/definitions/framework-map.md templates/skills-template.md scripts/bash/create-new-skill.sh templates/skills.md .specify/skills.md docs/reference/skills/specification.md
  224 shared/definitions/subagent-definitions.md
   78 shared/definitions/framework-map.md
   84 templates/skills-template.md
  484 scripts/bash/create-new-skill.sh
   32 templates/skills.md
   32 .specify/skills.md
   66 docs/reference/skills/specification.md
 1000 total
```

## 3. Skill census

```text
$ ls -d skills/external/*/ | wc -l && ls -d skills/internal/*/ | wc -l
18
43
$ find skills/external skills/internal -maxdepth 2 -name SKILL.md | wc -l
61
```

## 4. Declaration facts baseline

```text
$ ls shared/declarations/facts/*.yaml | wc -l; wc -l shared/declarations/contract.yaml; tail -1 shared/declarations/contract.yaml
51
120 shared/declarations/contract.yaml
pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml
```

## 5. Mirror baseline (`sync-mirrors.py --check`)

```text
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (144 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (148 files, byte-identical)
rc=0
```

## 6. Absence of pre-implementation deliverables

```text
$ for f in shared/definitions/skill-delegation-definitions.md scripts/python/skill-delegation-check.py shared/declarations/facts/skill-delegation.yaml tests/contract/test_skill_delegation_owner_contract.py tests/contract/test_skill_delegation_validator_contract.py tests/contract/test_skill_delegation_surfaces_contract.py tests/integration/test_skill_delegation_postprocessing.py; do test -e "$f" && echo "exists $f" || echo "absent $f"; done
absent shared/definitions/skill-delegation-definitions.md
absent scripts/python/skill-delegation-check.py
absent shared/declarations/facts/skill-delegation.yaml
absent tests/contract/test_skill_delegation_owner_contract.py
absent tests/contract/test_skill_delegation_validator_contract.py
absent tests/contract/test_skill_delegation_surfaces_contract.py
absent tests/integration/test_skill_delegation_postprocessing.py
```

## 7. Backfill declaration baseline

```text
$ grep -c 'Delegation Declaration' skills/internal/manage-instructions/SKILL.md skills/internal/manage-todo/SKILL.md skills/internal/research-feature/SKILL.md skills/external/sdd-loop-driver/SKILL.md skills/external/sdd-project-setup/SKILL.md skills/external/sdd-house-keeping/SKILL.md skills/external/humanize-conclusion/SKILL.md skills/external/coaching-skills/SKILL.md
skills/internal/manage-instructions/SKILL.md:0
skills/internal/manage-todo/SKILL.md:0
skills/internal/research-feature/SKILL.md:0
skills/external/sdd-loop-driver/SKILL.md:0
skills/external/sdd-project-setup/SKILL.md:0
skills/external/sdd-house-keeping/SKILL.md:0
skills/external/humanize-conclusion/SKILL.md:0
skills/external/coaching-skills/SKILL.md:0
```

## 8. Gitignore Discipline — `check-ignore` reading for the notes/ path

```text
$ python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/specs/134-skill-delegation/notes
{"results":[{"path":".specify/specs/134-skill-delegation/notes","verdict":"not-ignored"}]}
rc=1
$ python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/specs/134-skill-delegation/notes/pre-change-measurements.md
{"results":[{"path":".specify/specs/134-skill-delegation/notes/pre-change-measurements.md","verdict":"not-ignored"}]}
rc=1
$ python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/specs/134-skill-delegation/test-evidence/coverage-accounting.txt
{"results":[{"path":".specify/specs/134-skill-delegation/test-evidence/coverage-accounting.txt","verdict":"not-ignored"}]}
rc=1
```

Reading: `not-ignored` for the `notes/` and `test-evidence/` paths. Both are intended
deliverables / dated-record evidence files under the spec subtree (the SC-010 allow-list
class: `notes/` and `test-evidence/`), not scratch — per tasks.md § Gitignore Discipline,
intent deliverables / dated records are released by class; no ignore rule is added and no
scratch file is written outside `.specify/.tmp/`.

## 9. Failure-name baseline pointers

- Implement-entry E2 baseline (single full-suite slot): path
  `.specify/specs/134-skill-delegation/baseline-failed.txt` (286 entries; sha256
  `7811f724c7ebb8d387c4fb0722b15b17262211711a34e3a9a17fb11dfcc23336`; rc 1; full capture
  `test-evidence/e2-baseline-run.txt`); capture flag `--names-out`; comparison form owned by
  `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (pointer, not restated).
- Related guard-suite implement-entry baseline (T009): path
  `.specify/specs/134-skill-delegation/test-evidence/baseline-failed-implement.txt`.
