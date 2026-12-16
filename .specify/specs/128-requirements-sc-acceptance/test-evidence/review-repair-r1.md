# Review Repair Record — round 1（128-requirements-sc-acceptance）

- **Line / run / stage**: `128-requirements-sc-acceptance` / `r20261216T075252Z-128a` / `review-repair-r1`
- **Date**: 2026-12-16
- **REVIEW_BASE / REVIEW_HEAD**: `fe42d3166f78b200eacf8036fc195ba8566817b8` / `db1e4ecbdea4caa8091ae28126308365f3f0605f`
- **Repair commit**: `f173a0bf1` (`fix(128-requirements-sc-acceptance): review 回环1 — 修 P0 F1/F2 与 P1 F3/F4/F5（+ F6/F7）`) plus this evidence commit.
- **Scope**: review round 1 findings F1–F7 (P0 F1/F2, P1 F3/F4/F5, P2 F6/F7) and the two non-blocking code-review suggestions.
- **Unchanged invariants**: requirements FR/SC semantics and `**Input**` untouched; both lifecycle carriers stay `Implemented`; `review.md` / `code-review.md` untouched; existing spec directories untouched; reviewer evidence untouched; no branch/worktree change; no push; no state-spine write; no driver skill loaded.

## Dispositions

| Finding | Status | Change |
|---------|--------|--------|
| P0 F1 — new blocking `sc-acceptance-coverage` broke 4 existing clause-form unit tests | fixed | `tests/unit/test_pre_analyze_clause_form.py` `_spec()` plan fixture now appends a valid `## Success Criteria Acceptance Coverage` section with a `SC-001` row (ordered Given/When/Then scenario + non-empty evidence); the 4 `returncode == 0` assertions are unchanged. `plan.md` FIS F10 reclassified `tests/unit/test_pre_analyze_clause_form.py` as affected (PLAN-EDIT minor). |
| P0 F2 — `G-plan-fact` operator cell carried the `coverage` token against the isomorphism guard | fixed | `shared/workflow/expression-gates.md:48` pointer wording changed to “`shared/workflow/acceptance-hardening.md` 的覆盖语义章节（标题与锚由 owner 持有，不复写）”, keeping both the owner path pointer and the roster pointer while removing the owner-title literal / code-type operator token. Mirror regenerated via `python3 scripts/python/sync-mirrors.py --write --only shared`; `cmp` source/mirror rc 0. In-passing correction (disclosed): `tests/contract/test_sc_acceptance_gate_contract.py:459` C-304 assertion dropped its pinned title literal and now asserts the owner path plus semantics-section wording — the C-304 contract requires the owner/roster pointers, not the title literal, and the literal conflicts with the isomorphism guard. |
| P1 F3 — `SC-999` literal in checklist notes made all three pre-analyze stages fail; SC-003 reading misstated | fixed | `checklists/requirements.md:44` rewritten to “`unknown-sc` 点名该 fixture 的未定义 SC id” (no undefined `SC-NNN` literal); `verification.md` SC-003 quote and evidence refreshed to the final-tree reading (`--stage requirements\|plan\|tasks` all `decision=pass`, `errors=0`). |
| P1 F4 — SC-005 zero-new-failure reading backed only by a hand-picked 17-file list | fixed | After F1/F2 fixes, re-selected with `targeted-set-v1` (`stage_base=db1e4ecbd`, 31 changed paths, 439 selected files, sha256 `c91d787979fafbcc3f7a1e9785fa5124a2da26caba44e6b8bdf49a1f50a5c7e7`), ran via `scripts/bash/run-tests.sh`, and wrote the reading to `verification.md` SC-005 / GATE-1 (`204+2 failed / 8865+15 passed / 4 skipped`, 206 failed names all in the 285-name frozen baseline, `LC_ALL=C comm -13` empty = 0 new failures). `plan.md` F10 now records `test_pre_analyze_clause_form.py` as affected and names the `test_isomorphism_map.py` gate-owner guard scan surface (PLAN-EDIT minor). |
| P1 F5 — GATE-1 relied on a hand-picked module list | fixed (spec-local) | `tasks.md` GATE-1 now requires deriving the related test set mechanically from the changed paths with `targeted-set-v1` (or equivalent fixed selection program), recording `stage_base` / `changed_paths` / `selection_basis` / selected paths, and an empty `comm -13` name-level diff against the frozen baseline. Task-row structure, 45-row count and Tests Mode are unchanged; `validate-tasks.py` PASS. Framework-level recommendations remain out of this feature's EAS — recorded as named feedback candidates below. |
| P2 F6 — SC-007 count/list drifted 2 paths from REVIEW_HEAD | fixed | `verification.md` SC-007_value, `SC-007_reduced_measurement` and § Scope readings updated to the REVIEW_HEAD `db1e4ecbd` reading (192 paths = 77 EAS + 82 evidence-sink + 33 out-of-union), with measurement point named; the two close-out evidence-sink paths `test-evidence/closure-verdict.json` and `test-evidence/stage-evidence-index.md` added to the 82-path list. Earlier T043 190-path history is kept as a dated note, not rewritten. |
| P2 F7 — completion gate had no final-tree `pre-analyze-check` reading | fixed | `verification.md` § Completion Gate readings gains “Final-tree pre-analyze gate readings (review-repair round 1, 2026-12-16)”: `--stage requirements\|plan\|tasks --repo .` all `decision=pass errors=0 advisories=0 waived=0`. Root cause of the `dangling-id` false positive was eliminated at the prose source in F3 (no formal spec file carries the undefined literal). |
| Code-review suggestion 1 — `_class_scoped` accepted generic tokens | applied | `tests/contract/test_tech_agnostic_exception_contract.py`: `SCOPE_WORDS` tightened to class-scoped wording only (`expression`, `execution`, `flow class`, `flow_class`, `class-scoped`, `class scoped`, `class-scope`, `类作用域`, `按类`); generic `owner` / `requirements-guidelines.md` / `exception` / `例外` / `scope` / `作用域` and the `\bclass\b` fallback removed. |
| Code-review suggestion 2 — fresh-init distribution assertion only structural | applied | `tests/contract/test_requirements_sc_scope_contract.py:244`: C-404 now calls `copy_local_templates(tmp_path / "fresh-init", "qoder", "sh")` and asserts the fresh copies of `plan-template.md` (coverage heading) and `requirements-template.md` (three new section headings) arrive. |

## Verification readings (final tree)

### Targeted-set-v1 selection (`test-evidence/review-repair-selection.txt`)

- `stage_base=db1e4ecbd`; `changed_paths = git diff --name-only --diff-filter=ACMR db1e4ecbd..HEAD (31) ∪ git status --porcelain (0) = 31 paths`; candidates 657 `test_*.py` under `tests/{unit,contract,integration,scenarios}`.
- Rule (a) changed-path path-or-stem `grep -lF`; (b) feature short name `requirements-sc-acceptance` + delivery surfaces `skills/external/sdd-loop-driver`, `docs/reference/skills/sdd-loop-driver.md`; (c) test-root changed paths select themselves; fixture changes select referencing tests.
- Selected **439** files, `LC_ALL=C sort -u`, sha256 `c91d787979fafbcc3f7a1e9785fa5124a2da26caba44e6b8bdf49a1f50a5c7e7`.

### Targeted run (`test-evidence/review-repair-targeted.txt`, `.names.txt`)

```text
$ env SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh $(cat <439 selected paths>) -q --names-out .specify/specs/128-requirements-sc-acceptance/test-evidence/review-repair-targeted.names.txt
204 failed, 8865 passed, 4 skipped, 1154 warnings in 93.88s (0:01:33)   # parallel pass
2 failed, 15 passed, 9080 deselected, 6 warnings in 24.81s             # serial pass
# failed-name list written: ...review-repair-targeted.names.txt (206 entries) passes=2
# exit_code=1
```

- Frozen baseline: `baseline-failed.txt`, 285 entries, sha256 `d7399d052c75b5a7a1a61f629f3978eb67b166025f0898b2068690cdf10cfbfc`.
- `LC_ALL=C comm -13 <(LC_ALL=C sort -u baseline-failed.txt) <(LC_ALL=C sort -u review-repair-targeted.names.txt)` → empty (0 NEW failed names); all 206 failed names are baseline members.
- All 6 review-added failures (`test_pre_analyze_clause_form.py` ×4, `test_isomorphism_map.py` ×2) are absent from the final failed-name list.

### Gates (`test-evidence/review-repair-gates.txt`)

- `validate-requirements.py`: `status: ok`, 7 labels pass, 366 lines / 32 definition rows / 3 shared strings, 0 error / 0 warning, rc 0.
- `validate-tasks.py`: PASS, 0 error(s), 0 warning(s), rc 0.
- `pre-analyze-check.py --repo .`: `--stage requirements|plan|tasks` all `decision=pass errors=0 advisories=0 waived=0` (fr=22, sc=10, tasks=45, clauses=34, files=13), rc 0.
- `sync-mirrors.py --check`: rc 0, six projections byte-identical; `shared/workflow/expression-gates.md` ↔ `.specify/shared/workflow/expression-gates.md` byte-identical (`cmp` rc 0).
- `closure-acceptance-check.py --spec-dir .specify/specs/128-requirements-sc-acceptance --repo .`: `claimed_status: Implemented`, `final_path: pass=3 ... total=3`, verdict accept, rc 0.
- Fixed modules: `run-tests.sh tests/unit/test_pre_analyze_clause_form.py tests/contract/test_isomorphism_map.py -q` → `40 passed` (13 + 27), rc 0.
- Contract modules after suggestion edits: `test_tech_agnostic_exception_contract.py` + `test_requirements_sc_scope_contract.py` → 19 passed; the 4-module contract set also has zero failures in the 439-file targeted run.

## PLAN-EDIT declaration

- `PLAN-EDIT: .specify/specs/128-requirements-sc-acceptance/plan.md` — FIS F10 affected classification updated per review F1/F2/F4 (`test_pre_analyze_clause_form.py` moved from coincidental to affected; `test_isomorphism_map.py` gate-owner guard scan surface recorded; affected counts and C-304 pointer note aligned)；分类=minor

## Framework feedback candidates（named, not edited here — out of this feature's EAS）

1. **GATE-1 mechanical derivation (F5)** — `templates/tasks-template.md` § Completion Gate GATE-1 and `skills/internal/implement-feature/SKILL.md` self-host close-out: require the related test set to be derived mechanically from changed paths via `targeted-set-v1` (or equivalent fixed selection program) and record `selection_basis`, with empty `comm -13` as the hard criterion.
2. **FIS stage-entry call-site / owner-table guard surface (F4/F1/F2)** — `templates/plan-template.md` § Fact Impact Sweep and `skills/internal/create-plan/SKILL.md`: add the scan surface for existing tests invoking `--stage <stage>` and guards reading an edited owner table (e.g. the isomorphism map), so hits land as affected.
3. **Final-tree `pre-analyze-check` reading in Completion Gate (F3/F7)** — `skills/internal/implement-feature/SKILL.md` / `templates/tasks-template.md` § Completion Gate: require a final-tree `pre-analyze-check.py --stage plan --repo .` reading.
4. **`dangling-id` prose false positive (F3/F7)** — `skills/external/sdd-loop-driver/scripts/pre-analyze-check.py` `check_references`: skip inline-code/fenced spans or checklist notes for `SC_REF`, or declare in the owner doc that formal spec prose must not spell undefined `SC-NNN` literals.

## Deferred

- None within this feature's write surface. The framework-level items above stay feedback candidates for the driver close-out to file.
