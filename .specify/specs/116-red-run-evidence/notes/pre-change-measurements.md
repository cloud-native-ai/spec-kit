# Pre-change measurements — 116-red-run-evidence

Implement-start commit: `a122a903d2701abaf3eb134260e3f8886167a51d` (`git rev-parse HEAD`, 2026-12-02).
Each row records one diff premise's pre-change side with the command that produced it and the capture date.
T021's parameter-set comparison and T022's mirror baseline compare against this file.

| # | Premise | Command | Reading (verbatim) | Date |
|---|---------|---------|--------------------|------|
| 1 | Implement-start commit | `git rev-parse HEAD` | `a122a903d2701abaf3eb134260e3f8886167a51d` | 2026-12-02 |
| 2 | Mirror baseline, zero drift before any edit | `python3 .specify/scripts/python/sync-mirrors.py --check --only shared --only templates --only skills/internal` | rc 0 — `templates/` 23 files, `skills/internal/` 140 files, `shared/` 134 files, all byte-identical | 2026-12-02 |
| 3 | Per-tool command copies in sync (PA6: no command-template edit) | `python3 scripts/python/regen-command-copies.py --check` | rc 0 — `OK: all per-tool command copies match the source templates.` | 2026-12-02 |
| 4 | `run-determination.py` parameter set, including `--red-first-refs` | `python3 scripts/python/run-determination.py --help` (full output: `test-evidence/run-determination-help.txt`) | rc 0; parameter set includes `--red-first-refs`; compared by T021 | 2026-12-02 |
| 5 | Anchored `red_run_` definition count (FR-009 unit) | `grep -rE '^red_run_[a-z_]+=' shared/ templates/ skills/ scripts/ src/ \| wc -l` | `0`; naive `grep -r 'red_run' … \| wc -l` → `5` (all non-schema: `_shared_run` / `_measured_run` style hits) | 2026-12-02 |
| 6 | Owner § Verification Vocabulary start line; zero red-run content | `grep -n '## Verification Vocabulary' shared/workflow/acceptance-hardening.md`; `grep -c 'red_run_\|red-run record' shared/workflow/acceptance-hardening.md` | line `99`; count `0` | 2026-12-02 |
| 7 | tasks-template GATE rows | `grep -nE '^- GATE-[0-9]+' templates/tasks-template.md` | GATE-1…GATE-4 at lines `80–83` | 2026-12-02 |
| 8 | verification-log-template smoke keys | `grep -nE '^smoke_(command\|exit_code\|evidence_path\|comparison)=' templates/verification-log-template.md` | lines `125–128` | 2026-12-02 |
| 9 | Skill anchors | `grep -n 'notes/red-first-evidence.md' skills/internal/create-tasks/SKILL.md`; `grep -n 'TDD with failure attribution first\|Test runs — the runner is the only entry' skills/internal/implement-feature/SKILL.md`; `grep -n 'names-out' skills/internal/implement-feature/SKILL.md`; `grep -n 'red-first claim with no recorded red' skills/internal/review-feature-quality/SKILL.md` | create-tasks `374`; implement-feature `136` / `181`, `--names-out` `188`; review-feature-quality `106` | 2026-12-02 |
| 10 | Six named guards and the gate-wiring precedent exist | `ls` on the six guard modules + `tests/contract/test_gate_wiring_081.py` | all present | 2026-12-02 |
| 11 | Requirement counts | `grep -cE '^\- \*\*FR-[0-9]{3}\*\*:' requirements.md`; same for `SC-`; `grep -cE '^\| \`STR-[0-9]+\`'` | FR `11` / SC `6` / STR `5` | 2026-12-02 |
| 12 | Clause counts per contract | `grep -cE '^- \*\*C-[0-9]{2}\*\*' contracts/*.md` | red-run-record `10` / claim-surfaces `8` / additivity-distribution `8` = `26` | 2026-12-02 |
| 13 | Baseline failure-name slot (implement start, six guards, single full run) | `SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh --names-out .specify/specs/116-red-run-evidence/baseline-failed.txt tests/contract/test_acceptance_state_machine.py tests/contract/test_closure_acceptance_check.py tests/contract/test_acceptance_schema_ownership.py tests/contract/test_acceptance_premises.py tests/contract/test_acceptance_review_composition.py tests/contract/test_measurement_instruments.py` (full output: `test-evidence/baseline-slot.txt`) | rc 1 — `15 failed, 107 passed`; the 15 names are pre-existing (dangling clause refs in other specs' plans and registry-path assumptions inside pytest tmp dirs, unrelated to this feature); `test_acceptance_state_machine.py` carries 0 failed names (fully green); `baseline-failed.txt` holds the 15 entries | 2026-12-02 |
| 14 | Clause-coverage baseline re-read (T004; GATE-3) | `python3 scripts/python/account-clause-coverage.py .specify/specs/116-red-run-evidence --freeze > test-evidence/coverage-refreeze.txt`, then `diff <(grep -v 'base-sha:' coverage-baseline.txt) <(grep -v 'base-sha:' test-evidence/coverage-refreeze.txt)` | re-freeze rc 0, 787 lines; diff empty — identical to the frozen baseline excluding the `base-sha` header line (the header embeds the current HEAD and never equals the frozen value) | 2026-12-02 |

Classification of captured values vs their frozen sources (Step 0): every frozen value this feature
carries was re-captured. Row 13 (`baseline-failed.txt`) is a **first capture** — the file did not exist
before implement (provenance: no `baseline-*` file in the spec dir at HEAD `a122a903d`), so it is recorded
as a first capture, never as zero drift. Row 14 re-reads the tasks-generation freeze (`coverage-baseline.txt`,
base-sha `0147a359eb6a`) — no difference outside the header; no drift to classify.