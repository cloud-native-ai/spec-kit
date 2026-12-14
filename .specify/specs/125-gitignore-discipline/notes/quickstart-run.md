# Quickstart run — T025 — 2026-12-14 (UTC)

Spec: `.specify/specs/125-gitignore-discipline/quickstart.md`
HEAD: `4c4d3c383617e399a78a74fbb28a31aa681317ba` (+ pkg3 working-tree edits)
S-1 (四阶段流程推演) is a command-free reasoning scenario; the applicable executable
scenarios S-2, S-3 and S-4 were re-run below.

## S-2 — 运行守卫（unique entrance）

Command:
```bash
SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_gitignore_discipline.py
```

Output (exit code 0):
```text
# test runner: /usr/bin/python3 -m pytest -n auto --dist load -m "not slow" tests/contract/test_gitignore_discipline.py
# test runner: mode=parallel workers=auto dist=load passes=1 tier=fast excluded_slow=0
created: 192/192 workers
192 workers [26 items]

..........................                                               [100%]
============================== 26 passed in 6.59s ==============================
# exit_code: 0
```

## S-3 — 镜像基线核对

Command:
```bash
python3 scripts/python/sync-mirrors.py --check
```

Output (exit code 0):
```text
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (140 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (140 files, byte-identical)
# exit_code: 0
```

## S-4 — 分发面的只读确认（fresh init fixture）

Command (fresh `specify init` fixture in sanctioned temp root `~/tmp/125-gitignore-discipline/pkg3-qs`):
```bash
PYTHONPATH="$PWD/src" /usr/bin/python3 -c "import sys; from specify_cli import main; sys.argv=['specify','init','$HOME/tmp/125-gitignore-discipline/pkg3-qs','--ai','qoder','--script','sh','--no-git','--ignore-agent-tools']; sys.exit(main())"
```
Exit code: 0 (Project ready.)

Read-only confirmation readings on the fresh project:
```text
$ grep -n '^### XXV\. Gitignore Discipline (忽略纪律)$' ~/tmp/.../pkg3-qs/.specify/templates/constitution-template.md
505:### XXV. Gitignore Discipline (忽略纪律)
$ grep -n '^## Gitignore Discipline (忽略纪律)$' ~/tmp/.../pkg3-qs/.specify/templates/instructions-template.md
108:## Gitignore Discipline (忽略纪律)
$ test -s ~/tmp/.../pkg3-qs/.specify/shared/guidelines/gitignore-discipline.md
# rc 0 — owner page present and non-empty
$ cmp templates/gitignore-specify-template ~/tmp/.../pkg3-qs/.specify/.gitignore
# rc 0 — byte-identical
$ cmp templates/gitignore-specify-template .specify/.gitignore
# rc 0 — byte-identical
$ grep -n '^## Gitignore Discipline (忽略纪律)$' .specify/instructions.md
120:## Gitignore Discipline (忽略纪律)
```

Full T023 distribution readings: `test-evidence/distribution-check.txt`.

## Teardown

None required in the repository (no repo path was created or modified by the quickstart run).
The transient fresh-init fixture directory `~/tmp/125-gitignore-discipline/pkg3-qs` was removed
immediately after the readings were captured.
