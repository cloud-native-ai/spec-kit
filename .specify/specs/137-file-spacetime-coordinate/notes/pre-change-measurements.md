# Pre-Change Measurements — 137-file-spacetime-coordinate (implement pkg1, T002)

- **Date**: 2026-12-23
- **Line / Run / Attempt**: `137-file-spacetime-coordinate` / `r20261223T031800Z-137a` / `pkg1`
- **Branch**: `137-file-spacetime-coordinate`
- **HEAD**: `f0232a7bb2bfd41fb479419d807e95521f091135`
- **Context**: implement entry pre-change baseline (before any source edit of this package); T002 carries FR-021, SC-009

## 1. Re-derived counts (commands + readings)

```
$ grep -cE '^- \*\*FR-[0-9]{3}\*\*:' .specify/specs/137-file-spacetime-coordinate/requirements.md
22
$ grep -cE '^- \*\*SC-[0-9]{3}\*\*:' .specify/specs/137-file-spacetime-coordinate/requirements.md
10
$ grep -cE '^- \*\*C-[0-9]+\*\*' .specify/specs/137-file-spacetime-coordinate/contracts/*.md
.specify/specs/137-file-spacetime-coordinate/contracts/coordinate-grammar.contract.md:16
.specify/specs/137-file-spacetime-coordinate/contracts/declaration-and-wiring.contract.md:15
.specify/specs/137-file-spacetime-coordinate/contracts/engine-interface.contract.md:21
# 52 clauses = 16 + 21 + 15 (C-01…C-52 contiguous)
$ awk '/^### Expected Artifact Set/,/^### Mirror Obligations/' .specify/specs/137-file-spacetime-coordinate/plan.md | grep -c '^| `'
27
```

- FR: `22` (expected 22) — match.
- SC: `10` (expected 10) — match.
- Contract clauses: `52` = 16 + 21 + 15 — match.
- EAS members: `27` — match.

Affected pinned-test files re-read from read-only `test-evidence/fact-impact-sweep.txt`:

```
$ grep -oE 'tests/(contract|integration)/test_path_time_positioning_[a-z_]+\.py' .specify/specs/137-file-spacetime-coordinate/test-evidence/fact-impact-sweep.txt | sort -u
tests/contract/test_path_time_positioning_declarations.py
tests/contract/test_path_time_positioning_engine.py
tests/contract/test_path_time_positioning_grammar.py
tests/contract/test_path_time_positioning_owner.py
tests/contract/test_path_time_positioning_wiring.py
tests/integration/test_path_time_positioning_init.py
```

- affected: `6` files — match (same 6 modules as plan Fact Impact Sweep `affected: 6`).

## 2. Registration and line counts

```
$ wc -l shared/declarations/contract.yaml && tail -1 shared/declarations/contract.yaml
122 shared/declarations/contract.yaml
path-time-positioning: shared/declarations/facts/path-time-positioning.yaml
```

- `shared/declarations/contract.yaml`: `122` lines; last line `path-time-positioning: shared/declarations/facts/path-time-positioning.yaml` — match.

```
$ wc -l shared/definitions/path-time-positioning-definitions.md shared/declarations/facts/path-time-positioning.yaml scripts/python/path-time-positioning.py shared/definitions/framework-map.md .specify/glossary.md
   209 shared/definitions/path-time-positioning-definitions.md
    56 shared/declarations/facts/path-time-positioning.yaml
  1421 scripts/python/path-time-positioning.py
    84 shared/definitions/framework-map.md
   216 .specify/glossary.md
$ wc -l tests/contract/test_path_time_positioning_owner.py tests/contract/test_path_time_positioning_grammar.py tests/contract/test_path_time_positioning_engine.py tests/contract/test_path_time_positioning_declarations.py tests/contract/test_path_time_positioning_wiring.py tests/integration/test_path_time_positioning_init.py
   549 tests/contract/test_path_time_positioning_owner.py
   886 tests/contract/test_path_time_positioning_grammar.py
  2098 tests/contract/test_path_time_positioning_engine.py
   359 tests/contract/test_path_time_positioning_declarations.py
   705 tests/contract/test_path_time_positioning_wiring.py
   238 tests/integration/test_path_time_positioning_init.py
  6821 total
```

- owner `209` / fact `56` / engine `1421` / framework-map `84` / glossary `216` — match task-row expected values.
- guards `549` / `886` / `2098` / `359` / `705` / `238` — match task-row expected values.

## 3. Absent deliverables (before this package's edits)

```
$ ls .specify/specs/137-file-spacetime-coordinate/verification.md .specify/specs/137-file-spacetime-coordinate/notes
ls: cannot access '.specify/specs/137-file-spacetime-coordinate/verification.md': No such file or directory
.specify/specs/137-file-spacetime-coordinate/notes:
```

- `verification.md`: absent before implement (seeded at T011 per task row).
- `notes/`: created at T002 (intended dated-record deliverable); this file is its first entry.
- `baseline-failed.txt`: absent before T001; created by T001 (E2 baseline slot).

## 4. Mirror and command-copy generators

```
$ python3 scripts/python/sync-mirrors.py --check
rc=0   (ok shared/ == .specify/shared/ 152 files byte-identical; 6 projections ok incl. python-version-bridge)
$ python3 scripts/python/regen-command-copies.py --check
rc=0   OK: all per-tool command copies match the source templates.
```

- Pre-edit mirror baseline: rc 0; no drift.

## 5. Dirty-file baseline re-read

Read-only baseline file `.specify/specs/137-file-spacetime-coordinate/test-evidence/dirty-file-baseline.txt`:

```
# dirty-file baseline — captured at feature base 2e4bfa60a04c8c64d2bbb38207c09878f55535fb on 2026-12-23
# git status --short before requirements writes: (empty)
```

- `git status --short` before this stage's first write (T001 start): empty (0 lines) — re-read agrees with the recorded baseline (no pre-existing dirty files).
- After T001's own writes, `git status --short` lists only this package's new evidence files (`baseline-failed.txt`, `test-evidence/e2-baseline-run.txt`, `test-evidence/baseline-slot.txt`, `test-evidence/implement.jsonl`); no existing dirty files were committed or restored.

## 6. Gitignore Discipline pre-write reading (Constitution XXVI; GATE-6 checkpoint 1)

```
$ python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/specs/137-file-spacetime-coordinate/notes/pre-change-measurements.md
{"results":[{"path":".specify/specs/137-file-spacetime-coordinate/notes/pre-change-measurements.md","verdict":"not-ignored"}]}

$ python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/.tmp/qs-137-probe.txt
{"results":[{"path":".specify/.tmp/qs-137-probe.txt","verdict":"ignored"}]}

$ python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/specs/137-file-spacetime-coordinate/baseline-failed.txt
{"results":[{"path":".specify/specs/137-file-spacetime-coordinate/baseline-failed.txt","verdict":"not-ignored"}]}
```

- `notes/` and `test-evidence/` paths are `not-ignored`: intended dated-record deliverables (classification per GATE-6; no ignore rule needed).
- First-written scratch/runtime root: `.specify/.tmp/` probe path is `ignored` under `.specify/.gitignore` (sanctioned temp root).
- `baseline-failed.txt` is `not-ignored`: intended record inside the spec subtree (allowed-delta class per SC-009).
- No bare system temp or ad-hoc directory is used.

## 7. Baseline pointer (failure-name baseline path / capture flag / comparison form)

By pointer to `.specify/skills/internal/implement-feature/SKILL.md` § Test runs (not restated):

- failure-name baseline path: `.specify/specs/137-file-spacetime-coordinate/baseline-failed.txt` (captured by T001)
- capture flag: `--names-out`
- comparison form: `LC_ALL=C comm -13 <baseline> <current>`
