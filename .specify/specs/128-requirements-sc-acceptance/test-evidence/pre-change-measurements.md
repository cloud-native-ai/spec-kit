# Pre-change measurements — 2026-12-16 (implement pkg1 / T001, line 128-requirements-sc-acceptance)

Edit-before baseline recorded before any task-1 content edit. All commands were run from the feature
worktree root on 2026-12-16; captured referent `fe42d3166f78b200eacf8036fc195ba8566817b8` (clean tree).

## Template H2 counts

```console
$ grep -c '^## ' templates/requirements-template.md
6
$ grep -c '^## ' templates/plan-template.md
11
```

## Validator LABELS six labels (lines 79-80)

```console
$ grep -n '^LABELS' -A 1 scripts/python/validate-requirements.py
79:LABELS = ("id-contiguous", "doc-order", "ref-resolvable", "marker-count", "dup-id",
80-          "path-marker")
```

## Gate roster checks seven

```console
$ python3 -c "import re;t=open('shared/declarations/facts/driver-gate-roster.yaml').read();print(len(re.findall(r'^    - ', t.split('severities:')[0], re.M)))"
7
```

## PLAN_H2_SEQUENCE 11 entries (line 31)

```console
$ grep -n "^PLAN_H2_SEQUENCE = \[" tests/contract/test_expected_artifact_set_contract.py
31:PLAN_H2_SEQUENCE = [
$ python3 - <<'PY'
import ast, pathlib
t = pathlib.Path('tests/contract/test_expected_artifact_set_contract.py').read_text()
m = ast.parse(t)
for node in m.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'PLAN_H2_SEQUENCE':
        print("PLAN_H2_SEQUENCE entries:", len(node.value.elts))
PY
PLAN_H2_SEQUENCE entries: 11
```

## REQUIREMENTS_CHECKS six labels (line 47)

```console
$ grep -n "^REQUIREMENTS_CHECKS = {" tests/contract/test_requirements_checker.py
47:REQUIREMENTS_CHECKS = {
$ python3 - <<'PY'
import ast, pathlib
t = pathlib.Path('tests/contract/test_requirements_checker.py').read_text()
m = ast.parse(t)
for node in m.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'REQUIREMENTS_CHECKS':
        print("REQUIREMENTS_CHECKS entries:", len(node.value.elts))
PY
REQUIREMENTS_CHECKS entries: 6
```

## Exemption pins

```console
$ grep -rn '"path-marker"}' tests/contract/test_requirements_checker.py tests/contract/test_checker_form.py
tests/contract/test_requirements_checker.py:59:REQUIREMENTS_CHECKS_053 = REQUIREMENTS_CHECKS - {"path-marker"}
tests/contract/test_checker_form.py:313:    for label in VR_CHECKS - {"path-marker"}:
```

## Inline wired fixture SC-001 line

```console
$ grep -n "SC-001" tests/contract/test_expression_gate_wiring.py | head -3
504:        "- **SC-001**: first criterion.\n"
```

## Declared-class corpus census

```console
$ python3 - <<'PY'
import re, pathlib
root = pathlib.Path('.specify/specs')
declared = 0
with_non_empty = 0
missing = []
empty = []
for p in sorted(root.glob('*/requirements.md')):
    text = p.read_text(encoding='utf-8')
    lines = text.split('\n')
    out = []
    in_fence = False
    in_comment = False
    for line in lines:
        s = line.strip()
        if s.startswith('```'):
            in_fence = not in_fence
            out.append('')
            continue
        if in_fence:
            out.append('')
            continue
        while '<!--' in line:
            pre, rest = line.split('<!--', 1)
            if '-->' in rest:
                line = pre + rest.split('-->', 1)[1]
            else:
                line = pre
                in_comment = True
                break
        if in_comment:
            if '-->' in line:
                line = line.split('-->', 1)[1]
                in_comment = False
            else:
                line = ''
        out.append(line)
    clean = out
    if not any(re.match(r'^\*\*Flow Class\*\*\s*:', l) for l in clean[:40]):
        continue
    declared += 1
    heads = []
    for i, l in enumerate(clean):
        m = re.match(r'^(#{2,3})\s+(.*)$', l)
        if m:
            heads.append((i, len(m.group(1)), m.group(2).strip()))
    ans = [h for h in heads if h[2].startswith('Assumptions')]
    if not ans:
        missing.append(p.parent.name)
        continue
    start, level, _ = ans[0]
    body = []
    for j in range(start + 1, len(clean)):
        m = re.match(r'^(#{1,6})\s+', clean[j])
        if m and len(m.group(1)) <= level:
            break
        body.append(clean[j])
    content = [l for l in body if l.strip()]
    if content:
        with_non_empty += 1
    else:
        empty.append(p.parent.name)
print(f"declared={declared} with_non_empty_assumptions={with_non_empty} missing={missing} empty={empty}")
PY
declared=49 with_non_empty_assumptions=49 missing=[] empty=[]
```

## Mirror drift check (zero drift)

```console
$ python3 scripts/python/sync-mirrors.py --check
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
rc=0
```

## Confirmation-gate scanner baseline

```console
$ python3 .specify/scripts/python/scan-confirmation-gates.py --summary
blocking confirmation gates: 30
  destructive: 22
  governance_kept: 7
  reversible: 1
violations (reversible gates still blocking): 0
rc=0
```

## Flow-class lookup

```console
$ python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id spec:128-requirements-sc-acceptance
unit_id: spec:128-requirements-sc-acceptance
flow_class: execution
flow_type: -
source: declaration
marker: null
basis: null
neutral: false
rc=0
```

## Pointers (not restated)

- Failure-name baseline path (`<spec-dir>/baseline-failed.txt`), baseline-slot full-suite scope and the
  name-level comparison form (`comm -13`): owner `skills/external/sdd-loop-driver/references/efficiency-model.md`
  §2 (two-slot test budget).
- `--names-out` capture run form: owner `.specify/skills/internal/implement-feature/SKILL.md` § Test runs.

## Premise drift reading

- captured referent SHA: `fe42d3166f78b200eacf8036fc195ba8566817b8` (HEAD at implement pkg1 start, clean tree).
- tasks-stage premise authoring tree (task rows' generation-time measurements): `bb1c93e9ed16543f25e6aac085b6c380d3300ab3`
  (`tasks.md` authoring commit; tasks stage base `29636b96640d0cc9241466dc31ac328ca694245e`).
- `git diff --name-only 29636b96640d0cc9241466dc31ac328ca694245e..HEAD -- templates shared scripts skills docs tests`
  → empty (rc 0); likewise from `bb1c93e9ed16543f25e6aac085b6c380d3300ab3` → empty.
- premises re-measured above equal the task-row premises (6 / 11 / six labels / seven checks / 11 / 6 / 30+0 /
  execution-declaration) → drift=none.
