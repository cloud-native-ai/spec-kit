# Pre-change measurements — 132-pinning-audit (T001)

- Date: 2026-12-18 (captured at implement pkg1 entry, UTC)
- Worktree: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/worktrees/132-pinning-audit`
- Branch: `132-pinning-audit`; HEAD at capture: `1756c919983e0b66a05e40d151a7451eac534258`
  (task-row premise in `tasks.md` Basis = plan commit `9989095c9`; approved baseline = `010780aed`)
- Purpose: freeze the edit-time measurements before any implement-stage implementation edit
  (T001, 承载 FR-019). This pkg1 writes guard tests and evidence only; no engine / fact /
  owner / template file is edited.

## 1. Toolchain

```text
$ python3 --version
Python 3.11.11
$ git --version
git version 2.43.5
$ date -u +%Y-%m-%dT%H:%M:%SZ
2026-12-18T04:42:27Z
```

## 2. Source line counts (re-derived)

```text
$ for f in scripts/python/declaration_reader.py scripts/python/script_interface_cli.py \
    skills/external/improve-skills/scripts/skill-shape.py shared/definitions/pinning-definitions.md \
    shared/guidelines/pinning-guidelines.md shared/patterns/pinning-pattern.md \
    shared/definitions/framework-map.md templates/commands/plan.md templates/commands/implement.md \
    shared/declarations/contract.yaml; do \
    printf '%-58s %5s lines\n' "$f" "$(wc -l < "$f")"; done
scripts/python/declaration_reader.py                         496 lines
scripts/python/script_interface_cli.py                       642 lines
skills/external/improve-skills/scripts/skill-shape.py        422 lines
shared/definitions/pinning-definitions.md                   154 lines
shared/guidelines/pinning-guidelines.md                      44 lines
shared/patterns/pinning-pattern.md                           38 lines
shared/definitions/framework-map.md                          73 lines
templates/commands/plan.md                                   94 lines
templates/commands/implement.md                              86 lines
shared/declarations/contract.yaml                           110 lines
```

All ten counts match the generation-time premise block in `tasks.md` § Premise Verification.

## 3. Existing guard module counts (re-derived)

```text
$ for f in tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py \
    tests/contract/test_declaration_facts.py tests/integration/test_pinning_fresh_init.py; do \
    printf '%-55s %5s lines %s def_test\n' "$f" "$(wc -l < "$f")" "$(grep -c '^def test_' "$f")"; done
tests/contract/test_pinning_owner_page.py                1019 lines 30 def_test
tests/contract/test_pinning_distribution.py               669 lines 11 def_test
tests/contract/test_declaration_facts.py                  503 lines 10 def_test
tests/integration/test_pinning_fresh_init.py              143 lines 2 def_test
```

Pinned anchor lines (affected re-pin sites F-5 / F-7 are owned by later packages; recorded
here as the edit-time reading):

```text
$ grep -n "FACES = (\|len(FACES) == 11\|len(keys) == 16" tests/contract/test_pinning_owner_page.py
40:FACES = (
233:    assert len(FACES) == 11
330:    assert len(keys) == 16, f"expected 16 anchored keys (7+4+5), found {len(keys)}"
```

## 4. Absence of the engine and the four facts (pre-change)

```text
$ test -f scripts/python/pin-audit.py && echo exists || echo absent
absent
$ ls shared/declarations/facts/pinning-*.yaml 2>/dev/null | wc -l
0
$ ls shared/declarations/facts/pinning-* 2>&1
ls: cannot access 'shared/declarations/facts/pinning-*': No such file or directory
```

## 5. Mirror / command-copy baseline

```text
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (141 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (140 files, byte-identical)
rc=0

$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
rc=0
```

Baseline reading: zero drift before any edit; the implement-stage rule is "no NEW drift
against this baseline" plus byte-identical source/mirror pairs for every touched pair.

## 6. 109 carriers sha256 baseline (zero-byte-diff referent)

```text
$ sha256sum shared/definitions/prompt-adherence-definitions.md scripts/python/prompt-adherence.py \
    shared/declarations/facts/prompt-adherence-*.yaml
7709fc65db2d5840cd1af22c58ddb9b7632ad4d0f4e76785dcca36d763abe6b5  shared/definitions/prompt-adherence-definitions.md
ce0921538fdc0f797e8972e39004c356eaf35ed421555f24291ad2734039623e  scripts/python/prompt-adherence.py
6f41b6848accbaa42da10e7933eca16fe1100d9a0b53ef7fbecbf828329e59e4  shared/declarations/facts/prompt-adherence-deviation-classes.yaml
f02f7db67ff8cda88c3ad21b1ae2530ddb96a7d3419ab59aeaa68d1704fb9aec  shared/declarations/facts/prompt-adherence-layers.yaml
2bc64db75251721fe7d6e15baa48971d625e3c0cd35cb5e926840d96b4b8430b  shared/declarations/facts/prompt-adherence-reading-status.yaml
d7752f9735f4ea5d3d9c574b32eb0f190149102b69e9735e8580023ee3cf7252  shared/declarations/facts/prompt-adherence-signals.yaml
da4413ac46688cddf801493cdb46e8407b79a11d49de72d989dfcdbf7c8c105c  shared/declarations/facts/prompt-adherence-strengths.yaml
```

These seven hashes are the T006 guard's zero-byte-diff referent for the 109 owner doc, the
prompt-adherence engine and its five facts (contract C-23).

## 7. Failure-name baseline (implement entry slot)

- Failure-name baseline path / capture flag / comparison form: pointer — see
  `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (not restated here).
- Captured once at implement entry before T001 via the single E2 `baseline` slot:
  `.specify/specs/132-pinning-audit/baseline-failed.txt` (285 names; sha256
  `d7399d052c75b5a7a1a61f629f3978eb67b166025f0898b2068690cdf10cfbfc`);
  raw capture `.specify/specs/132-pinning-audit/test-evidence/e2-baseline-run.txt`;
  E2 row in `.specify/specs/132-pinning-audit/test-evidence/implement.jsonl` (seq=1).

## 8. Implement-slice hard-gate entry identity (pkg5 addendum)

HARD_GATE_IMPLEMENT_ENTRY_SHA=1756c919983e0b66a05e40d151a7451eac534258
(implement entry = analyze close-out checkpoint 06; recorded for the record-based hard gate's implement-slice invariant at close-out.)
