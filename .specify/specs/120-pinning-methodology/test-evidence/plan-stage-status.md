# Plan Stage — Test Evidence (120-pinning-methodology)

**Recorded**: 2026-12-02 | **Stage**: plan | **Base**: `5c553c575` | **Flow class**: `execution`（source=declaration）
**Test budget status**: `executed-pytest` — full E3 field set row in `plan-stage-status.jsonl`.

## 1. Test selection and run

`targeted-set-v1`（owner: `.specify/skills/sdd-loop-driver/references/efficiency-model.md` § 2.3）selects tests by changed paths. Every path changed by this stage is a spec / registry document（the plan artifact set, the stage evidence, and the two feature-registry carriers）; no file under `tests/` was edited and no changed path references a fixture, so the executable-surface portion of the selection is empty（the docs-only case）. **Auxiliary targeted selection**: this stage edited the two feature-registry carriers, so exactly the two guards that assert them were run — same suites and interpreter as the clarify stage:

```text
$ SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh \
    tests/contract/test_spec_feature_binding_integrity.py tests/contract/test_registry_completeness.py -q
6 passed in 6.28s    exit 0    baseline (clarify, same suites): 6 passed    new failures: []
```

Selected paths: `tests/contract/test_spec_feature_binding_integrity.py`, `tests/contract/test_registry_completeness.py`. Sufficiency: the only machine-checked surfaces this stage edited are the two registry carriers; both guards read them; no other test references a changed path. Full capture: `plan-registry-guards.txt`. No full-suite run was made and no `--full` slot was consumed.

## 2. Stage gates (executed; full captures in `plan-gates.txt`)

| Gate | Command | Reading |
|------|---------|---------|
| pre-analyze plan | `python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/120-pinning-methodology --stage plan --repo .` | `decision=pass errors=0 advisories=76 waived=0`（fr=21 sc=8 clauses=44 files=13），exit 0。Advisories are planned-path `missing-path`（the three new shared docs, three guard modules, frozen baselines the implementation creates）and `external-clause` notices for the `AP-NN` anti-pattern id namespace（an internal id set declared by the data model/owner page, not contract clauses — advisory only） |
| decision tensions | `python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/120-pinning-methodology` | `status: ok`；six labels all `pass (0)`；2 records；`0 error(s), 0 warning(s)`，exit 0 |
| structure face | `python3 .specify/scripts/python/doc-consistency-check.py --action structure --spec-dir .specify/specs/120-pinning-methodology` | `class=execution`；`status: not-applicable`；`two-way: not-run`，exit 0（execution-class lines are not required to produce the chapter tree） |
| decomposition | `python3 .specify/skills/sdd-loop-driver/scripts/decomposition-check.py --mode plan --requirements .specify/specs/120-pinning-methodology/requirements.md` | `decision=proceed`；`fr_count: 21` ≤ 120；exit 0 |

## 3. Measurements and baselines (full captures in `plan-measurements.txt`)

- M-01 flow-class `execution`；M-02 no existing pinning owner；M-03 glossary row present（`auto` / `proposed`）；M-04 instructions 41/42 sections.
- M-05 `sync-mirrors.py --check` rc 0（six pairs byte-identical；templates 23 / skills-external 456 / skills-internal 140 / agents 20 / scripts 137 / shared 134）。
- M-06 `regen-command-copies.py --check` rc 0。
- M-07 inventory `surfaces=94 commands=33 skills=61`；the only volatile line is `generated_at`。
- M-08 `skill-shape.py` on the touched `SKILL.md` exit 0。
- M-09 touchpoint sizes（one-line edits fit every budget）。

## 4. Plan integrity

`# Implementation Plan:` headings = 1；`Requirement → Feature` stamp = present；placeholder tokens = 0；template Note line removed. Phase 1 summary backfilled from the written files（8 entities / 16 invariants / 20 validation rules；6 contracts / 44 clauses；8 quickstart scenarios）.

## 5. Same-author detection

The plan artifacts were self-authored in an unbroken requirements → clarify → plan chain, so the objective-analysis gate fired: two fresh-context read-only detectors（disjoint scopes: Constitution Check / plan integrity + traceability + tension semantics）audited the set; findings, dispositions and the disclosure that the two earlier **research** dispatches omitted the fast-fail injection clause are recorded in `plan-audit.md`. Validation of accepted findings was done by this author; no agent validated its own finding.

## 6. Dirty-file boundary

`.specify/trigger/index.json` was already modified before this stage and is neither committed nor restored；`.specify/specs/120-pinning-methodology/plan.md` and this evidence set are this stage's products.