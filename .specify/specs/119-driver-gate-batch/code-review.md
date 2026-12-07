# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `119-driver-gate-batch` |
| **基准** | `cc909e99c24a176bb4a3fcb8b890bcad5983839d` (`cc909e99c`) |
| **目标** | `a5a1a03eaf991497b385bb0e804814df5473ca64` (`a5a1a03ea`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-07T10:32:16Z` |

## 变更概览

```
 .../records/20261207T100829365211Z-53f3f71a.json   |   1 +
 .specify/features.md                               |   2 +-
 .specify/features/119-driver-gate-batch.md         |   8 +-
 .../20261207T100843Z-skill-implement-feature.md    |  21 +
 ...on-skill-implement-feature-r20261126t071500z.md |  29 +-
 ...on-skill-implement-feature-r20261127t070000z.md |  29 +-
 ...on-skill-implement-feature-r20261207t100809z.md | 218 ++++++
 .../declarations/facts/driver-gate-roster.yaml     |   9 +-
 .../references/checkpoint-protocol.md              |  47 ++
 .../sdd-loop-driver/references/dispatch-recipes.md |   1 +
 .../sdd-loop-driver/references/efficiency-model.md |  11 +-
 .../sdd-loop-driver/references/stage-prompts.md    |   4 +
 .../sdd-loop-driver/scripts/audit-test-budget.py   | 117 ++-
 .../sdd-loop-driver/scripts/pre-analyze-check.py   | 137 +++-
 .../119-driver-gate-batch/baseline-failed.txt      | 226 ++++++
 .../119-driver-gate-batch/coverage-baseline.txt    | 787 +++++++++++++++++++++
 .../specs/119-driver-gate-batch/final-failed.txt   |   1 +
 .../notes/pre-change-measurements.md               |  65 ++
 .../119-driver-gate-batch/notes/quickstart-run.md  |  36 +
 .../notes/red-first-evidence.md                    | 121 ++++
 .specify/specs/119-driver-gate-batch/tasks.md      |  74 +-
 .../test-evidence/containment-diff.txt             | 144 ++++
 .../test-evidence/containment-review.txt           |  50 ++
 .../test-evidence/implement-containment.txt        |  53 ++
 .../test-evidence/implement-us1.txt                |  11 +
 .../test-evidence/implement-us2.txt                |   7 +
 .../test-evidence/implement-us3.txt                |  10 +
 .../test-evidence/implement-us4.txt                |   7 +
 .../test-evidence/implement-us5.txt                |  61 ++
 .../test-evidence/smoke-119.txt                    |   7 +
 .../specs/119-driver-gate-batch/verification.md    | 130 ++++
 shared/declarations/facts/driver-gate-roster.yaml  |   9 +-
 .../references/checkpoint-protocol.md              |  47 ++
 .../sdd-loop-driver/references/dispatch-recipes.md |   1 +
 .../sdd-loop-driver/references/efficiency-model.md |  11 +-
 .../sdd-loop-driver/references/stage-prompts.md    |   4 +
 .../sdd-loop-driver/scripts/audit-test-budget.py   | 117 ++-
 .../sdd-loop-driver/scripts/pre-analyze-check.py   | 137 +++-
 tests/contract/test_checkpoint_recurrence.py       | 160 +++++
 .../contract/test_dispatch_recipes_tdd_segment.py  | 153 ++++
 .../contract/test_driver_gate_batch_containment.py | 176 +++++
 tests/contract/test_verifier_dispatch_death.py     | 329 +++++++++
 tests/fixtures/budget-authorizations/README.md     |  13 +
 .../budget-authorizations/coexistence-no-marker.md |  12 +
 .../fixtures/budget-authorizations/legacy-only.md  |  11 +
 .../budget-authorizations/malformed-members.md     |  24 +
 .../budget-authorizations/outside-latest-grant.md  |  13 +
 tests/fixtures/budget-authorizations/two-grants.md |  13 +
 tests/fixtures/checkpoint-recurrence/README.md     |  13 +
 .../checkpoint-recurrence/checkpoint-01.md         |   8 +
 .../checkpoint-recurrence/checkpoint-02.md         |   8 +
 .../checkpoint-recurrence/legacy-free-text.md      |   4 +
 .../checkpoint-recurrence/malformed-entry.md       |   7 +
 .../violation-no-disposition.md                    |   8 +
 tests/fixtures/clause-form-gate/README.md          |  11 +
 tests/fixtures/clause-form-gate/clean.contract.md  |   4 +
 .../clause-form-gate/legacy-namespace.contract.md  |  10 +
 .../fixtures/clause-form-gate/md-none.contract.md  |   7 +
 tests/fixtures/verifier-dispatch/README.md         |  16 +
 .../verifier-dispatch/boundary-verdict.json        |  39 +
 tests/fixtures/verifier-dispatch/no-progress.json  |  56 ++
 .../verifier-dispatch/wall-clock-exceeded.json     |  38 +
 .../verifier-dispatch/zero-dispatches.json         |   5 +
 .../integration/test_checkpoint_recurrence_flow.py | 162 +++++
 tests/unit/test_audit_budget_authorizations.py     | 215 ++++++
 tests/unit/test_pre_analyze_check.py               |   7 +-
 tests/unit/test_pre_analyze_clause_form.py         | 281 ++++++++
 67 files changed, 4450 insertions(+), 103 deletions(-)
```

---

## Review 意见


### 🟠 [IMPORTANT] tests/contract/test_driver_gate_batch_containment.py (Line 81)

> The containment window upper bound is the moving HEAD: def _name_status(pathspecs, revision_range="%s..HEAD" % BASELINE_COMMIT). Leg (b) fails on any changed path outside DECLARED_SURFACES, so once this feature merges, any later feature touching skills/, shared/, scripts/, templates/, agents/ or src/ turns test_b_only_declared_owner_surfaces_changed_under_the_six_source_roots red with no drift by 119. tests/contract/test_client_guard_sweep.py:69-72 already records the correct form (FEATURE_HEAD pinned, "diff-based checks stop at the feature last own commit instead of HEAD").

<sub>18:38:43</sub>


### 🟢 [SUGGESTION] tests/contract/test_driver_gate_batch_containment.py (Line 131)

> dirty = _git("status","--porcelain","--",*SOURCE_ROOTS).strip(); assert dirty == "" makes the guard non-hermetic: it fails on any uncommitted driver edit, including during the next feature implement stage. The property it protects (an uncommitted edit must not pass as "no change") is already covered by the filecmp mirror-parity assertions in leg (b).

<sub>18:38:43</sub>


### 🟠 [IMPORTANT] tests/contract/test_checkpoint_recurrence.py (Line 66)

> _git_empty compares the frozen baseline to the live working tree with no upper revision: ["git","-C",str(REPO_ROOT),"diff","--stat",BASELINE_COMMIT,"--",*paths]. The test then asserts SKILL.md byte-identity, while C-508 of this feature own contract records that SKILL.md still carries the stale four-step wording whose fix is Out of Scope — so the first feature that fixes it turns this assertion red although 119 never drifted. tests/contract/test_dispatch_recipes_tdd_segment.py:138 has the same unbounded form.

<sub>18:38:43</sub>


### 🟠 [IMPORTANT] skills/external/sdd-loop-driver/scripts/pre-analyze-check.py (Line 238)

> STRICT_EXEMPT falls back to an empty set when the roster strict_exempt is not a list/tuple, while declared_severity() keeps a labelled fallback. Under that degraded read the strict predicate at :1451 (and f["check"] not in STRICT_EXEMPT) blocks a clause-form advisory — the exact outcome C-104 forbids ("MUST NOT 在 --strict 下阻挡"). The severity side degrades safely; the strict side silently inverts the declared policy. Raised from the detection pass suggestion to important because it inverts a contract MUST on a documented degradation path.

<sub>18:38:43</sub>


### 🟢 [SUGGESTION] skills/external/sdd-loop-driver/scripts/pre-analyze-check.py (Line 619)

> The second module dependency is unguarded and undocumented: clause_extract is imported at module load through CLAUSE_EXTRACT = clause_extract_entry() (line 628), yet the header still says "The declaration migration accounts for the two deviations" (line 19). clause_extract.py itself imports script_interface_cli at module level, so a partial .specify/scripts/python/ copy raises ImportError out of module import — a traceback with exit 1 — instead of the labelled degradation / exit 2 the docstring promises.

<sub>18:38:52</sub>


### 🟢 [SUGGESTION] skills/external/sdd-loop-driver/scripts/pre-analyze-check.py (Line 632)

> CLAUSE_DEF_LINE / CLAUSE_HEADING_LINE / CLAUSE_TABLE_LINE re-spell the clause marker patterns that already exist 570 lines above as CLAUSE_DEF / CLAUSE_HEADING / CLAUSE_TABLE built from CLAUSE_ID, although the comment claims the probe never judges a form. Two literals of the syntax owner marker shape in one file means a change to the id shape desynchronizes the deterministic waiver line silently.

<sub>18:38:52</sub>


### 🟢 [SUGGESTION] skills/external/sdd-loop-driver/scripts/audit-test-budget.py (Line 61)

> DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}(?:[T ].*)?$") accepts any trailing junk and impossible dates — verified by execution: "2026-13-45" and "2026-11-01 whatever junk" both match. A member whose date is garbage therefore never reaches the "missing date" naming path at :126, so C-403 per-member naming obligation is bypassed by exactly the input class it exists to catch.

<sub>18:38:52</sub>


### 🟢 [SUGGESTION] tests/unit/test_audit_budget_authorizations.py (Line 162)

> C-405 compliant case has no positive control: every fixture exercises only the absence of the marker, so marked = (row.get("legacy") is True and as_int(row.get("derived_from_seq")) is not None) at audit-test-budget.py:193 is true in no test run (grep over tests/fixtures/budget-authorizations/ hits only prose in two files). An implementation that wrongly rejected a correctly marked legacy row would keep this suite green.

<sub>18:38:52</sub>


### 🟢 [SUGGESTION] tests/unit/test_pre_analyze_clause_form.py (Line 281)

> assert hasattr(os, "geteuid") and os.geteuid() != 0 is the test own skipif predicate restated, so the test can never fail and never touches C-103; meanwhile the real C-103 case (test_unreadable_contract_exits_2, line 236) carries no skipif, so under a root interpreter the C-103 leg fails outright instead of skipping. The pair delivers neither the guarantee its docstring claims nor hermeticity.

<sub>18:38:52</sub>


### 🟢 [SUGGESTION] tests/contract/test_dispatch_recipes_tdd_segment.py (Line 89)

> assert not re.search(r"(?i)red[- ]green", line) cannot go red: the pinned bullet is Chinese-only ("TDD 重段的包边界放在「测试写作」与「实现 + 转绿」之间"), so no ASCII token can ever match. It is presented as the guard for C-202 while the only live constraint is the neighbouring "→" not in line assertion.

<sub>18:38:52</sub>


### 🟢 [SUGGESTION] tests/integration/test_checkpoint_recurrence_flow.py (Line 22)

> The walkthrough reader parses a serialization the protocol never declares — FIELD = re.compile(r"^\s{2,}([a-z_]+):\s*(.*)$") requires YAML-shaped indented keys under "- statement:", while the new ## Observations and recurrence (119) section only lists five field names. Nothing in the test touches checkpoint-protocol.md, so the walkthrough validates a test-local format against fixtures authored in the same commit; tests/fixtures/checkpoint-recurrence/README.md:3 compounds this by claiming consumption by tests/contract/test_checkpoint_recurrence.py, which imports no fixture at all.

<sub>18:38:52</sub>


### 👍 [PRAISE] tests/fixtures/budget-authorizations/outside-latest-grant.md

> The two-grants.md / outside-latest-grant.md pair pins C-401/C-402/C-406 in both directions — grant 1 narrow + grant 2 wide must pass, and the mirrored grant 1 wide + grant 2 narrow must name row 2 — so neither "always use the first grant" nor "always use the last" can pass, and test_the_scanner_catches_synthetic_signal_sending_samples is the negative control most token-presence guards lack.

<sub>18:38:52</sub>


> **未提交范围（未评审）**: 6 个未提交路径未计入本次评审对象（.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt, .specify/specs/119-driver-gate-batch/review.md, .specify/specs/119-driver-gate-batch/test-evidence/review-targeted-failed.txt, .specify/specs/119-driver-gate-batch/test-evidence/review-targeted-set-command.txt, .specify/specs/119-driver-gate-batch/test-evidence/review-targeted-set.txt, .specify/specs/119-driver-gate-batch/test-evidence/review.jsonl）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=cc909e99c24a176bb4a3fcb8b890bcad5983839d
head=a5a1a03eaf991497b385bb0e804814df5473ca64
base_source=explicit
renderer=text
changed_files=67
judged_files=10
skipped_files=57
gap_files=0
lines_added=1732
lines_deleted=5
file.01.path=.specify/exec-quant/records/20261207T100829365211Z-53f3f71a.json
file.01.verdict=skipped
file.01.reason=non-code-file
file.02.path=.specify/features.md
file.02.verdict=skipped
file.02.reason=non-code-file
file.03.path=.specify/features/119-driver-gate-batch.md
file.03.verdict=skipped
file.03.reason=non-code-file
file.04.path=.specify/feedback/20261207T100843Z-skill-implement-feature.md
file.04.verdict=skipped
file.04.reason=non-code-file
file.05.path=.specify/session/20261126T125520Z-run-determination-skill-implement-feature-r20261126t071500z.md
file.05.verdict=skipped
file.05.reason=non-code-file
file.06.path=.specify/session/20261127T085746Z-run-determination-skill-implement-feature-r20261127t070000z.md
file.06.verdict=skipped
file.06.reason=non-code-file
file.07.path=.specify/session/20261207T100838Z-run-determination-skill-implement-feature-r20261207t100809z.md
file.07.verdict=skipped
file.07.reason=non-code-file
file.08.path=.specify/shared/declarations/facts/driver-gate-roster.yaml
file.08.verdict=skipped
file.08.reason=generated
file.09.path=.specify/skills/sdd-loop-driver/references/checkpoint-protocol.md
file.09.verdict=skipped
file.09.reason=generated
file.10.path=.specify/skills/sdd-loop-driver/references/dispatch-recipes.md
file.10.verdict=skipped
file.10.reason=generated
file.11.path=.specify/skills/sdd-loop-driver/references/efficiency-model.md
file.11.verdict=skipped
file.11.reason=generated
file.12.path=.specify/skills/sdd-loop-driver/references/stage-prompts.md
file.12.verdict=skipped
file.12.reason=generated
file.13.path=.specify/skills/sdd-loop-driver/scripts/audit-test-budget.py
file.13.verdict=skipped
file.13.reason=generated
file.14.path=.specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py
file.14.verdict=skipped
file.14.reason=generated
file.15.path=.specify/specs/119-driver-gate-batch/baseline-failed.txt
file.15.verdict=skipped
file.15.reason=non-code-file
file.16.path=.specify/specs/119-driver-gate-batch/coverage-baseline.txt
file.16.verdict=skipped
file.16.reason=non-code-file
file.17.path=.specify/specs/119-driver-gate-batch/final-failed.txt
file.17.verdict=skipped
file.17.reason=non-code-file
file.18.path=.specify/specs/119-driver-gate-batch/notes/pre-change-measurements.md
file.18.verdict=skipped
file.18.reason=non-code-file
file.19.path=.specify/specs/119-driver-gate-batch/notes/quickstart-run.md
file.19.verdict=skipped
file.19.reason=non-code-file
file.20.path=.specify/specs/119-driver-gate-batch/notes/red-first-evidence.md
file.20.verdict=skipped
file.20.reason=non-code-file
file.21.path=.specify/specs/119-driver-gate-batch/tasks.md
file.21.verdict=skipped
file.21.reason=non-code-file
file.22.path=.specify/specs/119-driver-gate-batch/test-evidence/containment-diff.txt
file.22.verdict=skipped
file.22.reason=non-code-file
file.23.path=.specify/specs/119-driver-gate-batch/test-evidence/containment-review.txt
file.23.verdict=skipped
file.23.reason=non-code-file
file.24.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-containment.txt
file.24.verdict=skipped
file.24.reason=non-code-file
file.25.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us1.txt
file.25.verdict=skipped
file.25.reason=non-code-file
file.26.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us2.txt
file.26.verdict=skipped
file.26.reason=non-code-file
file.27.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us3.txt
file.27.verdict=skipped
file.27.reason=non-code-file
file.28.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us4.txt
file.28.verdict=skipped
file.28.reason=non-code-file
file.29.path=.specify/specs/119-driver-gate-batch/test-evidence/implement-us5.txt
file.29.verdict=skipped
file.29.reason=non-code-file
file.30.path=.specify/specs/119-driver-gate-batch/test-evidence/smoke-119.txt
file.30.verdict=skipped
file.30.reason=non-code-file
file.31.path=.specify/specs/119-driver-gate-batch/verification.md
file.31.verdict=skipped
file.31.reason=non-code-file
file.32.path=shared/declarations/facts/driver-gate-roster.yaml
file.32.verdict=skipped
file.32.reason=non-code-file
file.33.path=skills/external/sdd-loop-driver/references/checkpoint-protocol.md
file.33.verdict=skipped
file.33.reason=non-code-file
file.34.path=skills/external/sdd-loop-driver/references/dispatch-recipes.md
file.34.verdict=skipped
file.34.reason=non-code-file
file.35.path=skills/external/sdd-loop-driver/references/efficiency-model.md
file.35.verdict=skipped
file.35.reason=non-code-file
file.36.path=skills/external/sdd-loop-driver/references/stage-prompts.md
file.36.verdict=skipped
file.36.reason=non-code-file
file.37.path=skills/external/sdd-loop-driver/scripts/audit-test-budget.py
file.37.verdict=reviewed
file.38.path=skills/external/sdd-loop-driver/scripts/pre-analyze-check.py
file.38.verdict=reviewed
file.39.path=tests/contract/test_checkpoint_recurrence.py
file.39.verdict=reviewed
file.40.path=tests/contract/test_dispatch_recipes_tdd_segment.py
file.40.verdict=reviewed
file.41.path=tests/contract/test_driver_gate_batch_containment.py
file.41.verdict=reviewed
file.42.path=tests/contract/test_verifier_dispatch_death.py
file.42.verdict=reviewed
file.43.path=tests/fixtures/budget-authorizations/README.md
file.43.verdict=skipped
file.43.reason=non-code-file
file.44.path=tests/fixtures/budget-authorizations/coexistence-no-marker.md
file.44.verdict=skipped
file.44.reason=non-code-file
file.45.path=tests/fixtures/budget-authorizations/legacy-only.md
file.45.verdict=skipped
file.45.reason=non-code-file
file.46.path=tests/fixtures/budget-authorizations/malformed-members.md
file.46.verdict=skipped
file.46.reason=non-code-file
file.47.path=tests/fixtures/budget-authorizations/outside-latest-grant.md
file.47.verdict=skipped
file.47.reason=non-code-file
file.48.path=tests/fixtures/budget-authorizations/two-grants.md
file.48.verdict=skipped
file.48.reason=non-code-file
file.49.path=tests/fixtures/checkpoint-recurrence/README.md
file.49.verdict=skipped
file.49.reason=non-code-file
file.50.path=tests/fixtures/checkpoint-recurrence/checkpoint-01.md
file.50.verdict=skipped
file.50.reason=non-code-file
file.51.path=tests/fixtures/checkpoint-recurrence/checkpoint-02.md
file.51.verdict=skipped
file.51.reason=non-code-file
file.52.path=tests/fixtures/checkpoint-recurrence/legacy-free-text.md
file.52.verdict=skipped
file.52.reason=non-code-file
file.53.path=tests/fixtures/checkpoint-recurrence/malformed-entry.md
file.53.verdict=skipped
file.53.reason=non-code-file
file.54.path=tests/fixtures/checkpoint-recurrence/violation-no-disposition.md
file.54.verdict=skipped
file.54.reason=non-code-file
file.55.path=tests/fixtures/clause-form-gate/README.md
file.55.verdict=skipped
file.55.reason=non-code-file
file.56.path=tests/fixtures/clause-form-gate/clean.contract.md
file.56.verdict=skipped
file.56.reason=non-code-file
file.57.path=tests/fixtures/clause-form-gate/legacy-namespace.contract.md
file.57.verdict=skipped
file.57.reason=non-code-file
file.58.path=tests/fixtures/clause-form-gate/md-none.contract.md
file.58.verdict=skipped
file.58.reason=non-code-file
file.59.path=tests/fixtures/verifier-dispatch/README.md
file.59.verdict=skipped
file.59.reason=non-code-file
file.60.path=tests/fixtures/verifier-dispatch/boundary-verdict.json
file.60.verdict=skipped
file.60.reason=non-code-file
file.61.path=tests/fixtures/verifier-dispatch/no-progress.json
file.61.verdict=skipped
file.61.reason=non-code-file
file.62.path=tests/fixtures/verifier-dispatch/wall-clock-exceeded.json
file.62.verdict=skipped
file.62.reason=non-code-file
file.63.path=tests/fixtures/verifier-dispatch/zero-dispatches.json
file.63.verdict=skipped
file.63.reason=non-code-file
file.64.path=tests/integration/test_checkpoint_recurrence_flow.py
file.64.verdict=reviewed
file.65.path=tests/unit/test_audit_budget_authorizations.py
file.65.verdict=reviewed
file.66.path=tests/unit/test_pre_analyze_check.py
file.66.verdict=reviewed
file.67.path=tests/unit/test_pre_analyze_clause_form.py
file.67.verdict=reviewed
<!-- coverage-receipt:end -->

## 未提交范围披露 / Uncommitted scope disclosure

`.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt` is modified in the working tree and lies outside `base..head`; this code segment issues no verdict over it.
