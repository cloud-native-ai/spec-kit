# Pre-change Measurements — 120-pinning-methodology

**Stage**: implement · **Created**: 2026-12-04
**Purpose**: capture the pre-change side of every diff premise before the first edit (T002), and the frozen coverage-baseline re-read (T004). Each row carries the command, its real output reading, and an ISO date. Date of every row: **2026-12-04**.

| # | Premise | Command | Reading |
|---|---------|---------|---------|
| 1 | implement-entry commit | `git rev-parse HEAD` | `2fff18337a440182aca049c3e861d7b4ef8e0a09` |
| 2 | mirror baseline | `python3 .specify/scripts/python/sync-mirrors.py --check` | rc 0 — `templates/` 23, `skills/external/` 456, `skills/internal/` 140, `agents/` 20, `scripts/` 137, `shared/` 134 files byte-identical; six projected rows `ok` |
| 3 | command-copy baseline | `python3 scripts/python/regen-command-copies.py --check` | rc 0 — `OK: all per-tool command copies match the source templates.` |
| 4 | instructions section counts | `grep -c '^## ' templates/instructions-template.md`; same on `.specify/instructions.md`; heading diff | template **41** / live **42**; the only live-only heading is `## Recurring Operational Lessons` (diff `38a39`) |
| 5 | section-count guard literals | `grep -n 'TPL_EXPECTED =\|LIVE_EXPECTED =' tests/contract/test_fast_fail_discipline.py` | `781: TPL_EXPECTED = 41`; `782: LIVE_EXPECTED = 42` |
| 6 | 109 owner page | `wc -l shared/definitions/prompt-adherence-definitions.md`; `grep -n '^## Entry' …` | **186** lines; `## Entry(入口)` at **L178** (the file's last section) |
| 7 | four wiring anchors | `grep -n '^## <anchor>' <file>` | create-skills `## Design Principles` **L144**; constraint-placement `## Fix ladder (apply in order, minimally)` **L32**; commands/skills `## Delegation` **L26**; commands/instructions `## Skill Delegation` **L38** |
| 8 | glossary row | `grep -n 'Pinning (钉住)' .specify/glossary.md`; `grep -c` | exactly **1** row, **L212**, `auto` / `proposed`, target `shared/definitions/pinning-definitions.md` |
| 9 | the three new documents and three guard modules are absent | `ls shared/definitions/pinning-definitions.md shared/guidelines/pinning-guidelines.md shared/patterns/pinning-pattern.md`; `ls tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/integration/test_pinning_fresh_init.py` | all six `No such file or directory` (first creation of this feature) |
| 10 | shape gate on the touched `SKILL.md` | `python3 skills/external/improve-skills/scripts/skill-shape.py skills/external/create-skills/SKILL.md --quiet` | exit **0** (starts shape-green) |
| 11 | container inventory | `python3 scripts/python/surface-interface-check.py --action inventory` | `coverage: surfaces=94 commands=33 skills=61 external=51 internal=43 unclassified=0 gaps=0 by_kind=command:33,skill:61 by_layer=commands:33,skills-external:18,skills-internal:43`; one volatile `generated_at:` line |
| 12 | dated-record freeze (C-11) | `git grep -l '钉住' -- '.specify/archive' '.specify/retention' '.specify/feedback' '.specify/session'` → sorted into `test-evidence/dated-records.txt`; per-file `sha256sum` → `test-evidence/dated-records.sha256` | **46** tracked files frozen, one path per line; 46 hashes recorded |
| 13 | frozen coverage baseline re-read (T004) | `python3 scripts/python/account-clause-coverage.py .specify/specs/120-pinning-methodology --freeze > <scratch>`; `LC_ALL=C comm -13` / `comm -23` against `coverage-baseline.txt` (both `#` headers excluded) | re-freeze 787 lines; delta both directions **0 / 0**; live accounting `status: ok` — `[clause-uncovered] pass (785) — 0 beyond the frozen baseline`; `[fr-uncovered] pass (0) — 21 of 21 FRs`; `[clause-unparsable] fail (111)` is the frozen named-unparseable class (warning, baseline-internal) |

## Premise drift vs the task-row premises

- tasks.md § Measured Premises was re-measured at HEAD `fb62a6519` (2026-12-03); this stage's captured referent is `2fff18337` — **7 record/registry-only commits apart** (analyze7 / repair7 / analyze8 wrap-ups). Readings 2–11 above re-verify every task-row premise at the captured referent: all hold, no reading moved.
- Exception disclosed: `coverage-baseline.txt` freeze header names `base-sha: fb62a651950e` by construction (it embeds the generation-time HEAD); the name list itself re-derives identically (row 13).