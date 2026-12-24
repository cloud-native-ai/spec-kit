# Quickstart Rehearsal — Feature 139 (T060, pkg7)

- **Date**: 2026-12-24 (UTC 2026-12-24T18:24Z–18:28Z)
- **Stage**: implement (pkg7, T060) | Run: `r20261224T151500Z-139a`
- **Quickstart**: `.specify/specs/139-efficiency-retrospective/quickstart.md` (S-1…S-10)
- **Sanctioned temp root**: `.specify/.tmp/qs-139-*`
- **Pre-write ignore check** (`gitignore-gate.py check-ignore`): `.specify/.tmp/qs-139-valid`, `-tamper`, `-placeholder`, `-placeholder-src`, `-record`, `-scope`, `-reexam`, `-conc` → all `ignored`, rc 0 (`.specify/.gitignore` `.tmp/` rule).
- **Workspace**: `.specify/.tmp/sdd-loop/worktrees/139-efficiency-retrospective` (sole write area).

## S-1 — Plan-stage read-only baseline (route (a)): re-confirmed on current tree

Commands executed (verbatim from quickstart S-1):

1. `python3 .specify/scripts/python/flow-class-check.py --action lookup --unit-id "spec:139-efficiency-retrospective"`
   → `unit_id: spec:139-efficiency-retrospective`, `flow_class: execution`, `flow_type: -`, `source: declaration`, `marker: null`; rc 0. (matches expected)
2. `python3 .specify/scripts/python/validate-requirements.py .specify/specs/139-efficiency-retrospective/requirements.md`
   → `status: ok`, 7 checks pass, `scanned: 443 lines, 33 definition rows, 0 shared strings`, `0 error(s), 0 warning(s)`; rc 0. (matches expected)
3. `python3 .specify/scripts/python/clause_extract.py .specify/specs/139-efficiency-retrospective/contracts/*.contract.md`
   → 3 files `form=md-bold-closed`, clauses 14 / 12 / 12, IDs contiguous `C-01`…`C-38`; rc 0. (matches expected: scope 14, routing 12, closure 12)
4. `python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/139-efficiency-retrospective`
   → `status: ok`, `scanned: 397 lines, 6 record(s)`, 6 checks pass, `channel: value_domain=HIGH-or-0, high=0`, `0 error(s), 0 warning(s)`; rc 0. (matches expected)
5. `python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --stage plan --spec-dir .specify/specs/139-efficiency-retrospective --repo .`
   → `stage=plan decision=pass errors=0 advisories=7 waived=0`, `fr=22 sc=11 tasks=65 clauses=38 files=12`, rc 0. Advisories are 7 expected `missing-path` for the quickstart temp fixture paths `.specify/.tmp/qs-139-*` (which do not exist during the read-only baseline). Note: the plan-stage snapshot recorded 29 `missing-path` advisories before implementation deliverables existed; on the current tree only the 7 quickstart temp paths remain absent, so errors=0 stays and advisories drop to 7 (expected post-implementation reading).
6. `python3 .specify/scripts/python/sync-mirrors.py --check`
   → rc 0: `templates/` 22, `skills/external/` 540, `skills/internal/` 163, `agents/` 20, `scripts/` 148, `shared/` 153 byte-identical; 6 projections (`bash-version-guard` ×3, `python-version-bridge` ×3) ok. (scripts count 148 = 147 + new `retrospective-closure-check.py` pair; no NEW drift)

**Teardown**: none (read-only).

## S-2 — Closure check: valid bundle passes (route (b))

```bash
rm -rf .specify/.tmp/qs-139-valid
mkdir -p .specify/.tmp/qs-139-valid
cp -r .specify/specs/139-efficiency-retrospective/. .specify/.tmp/qs-139-valid/
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-valid --repo . --json --json-out .specify/.tmp/qs-139-valid/check.json; echo "rc=$?"
python3 -c "import json;d=json.load(open('.specify/.tmp/qs-139-valid/check.json'));print(d['decision'], len(d['findings']))"
```

Observed: `rc=0`; `check.json` fields `action=check`, `decision=pass`, `findings=0`, `measured` keys `['disposition', 'gap_count', 'in_scope_specs', 'records', 'repair_entries', 'verdicts']`.
Also `--help` (`-h` identical) prints `usage` / `options` / `side-effects` / `exit-codes`, rc 0; `--version` prints single line `retrospective-closure-check.py 0.0.22`, rc 0 (C-27/C-28).

## S-3 — Closure check: tampered routing record caught by recompute (route (b))

```bash
rm -rf .specify/.tmp/qs-139-tamper && cp -r .specify/specs/139-efficiency-retrospective/. .specify/.tmp/qs-139-tamper/
python3 - <<'PY'   # flip routing.json disposition (repair-then-re-examine -> repair)
import json
p='.specify/.tmp/qs-139-tamper/verdict/routing.json'
d=json.load(open(p)); d['disposition']='repair' if d['disposition']!='repair' else 're-examine'
json.dump(d, open(p,'w'), ensure_ascii=False)
PY
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-tamper --repo . --json; echo "rc=$?"
```

Observed: `rc=1`; `decision=block`; finding rules include `routing-recompute-mismatch` (also `branch-status-invalid`, `reexamination-report-invalid` because the flipped disposition contradicts branch/report state); no new record file created.

## S-4 — Not-triggered placeholder check (route (b))

Fixture built from the contract test's fixture builder (`_build_bundle(..., mode="repair")` → single-branch repair bundle with `re-examine` not-triggered placeholder), copied to `.specify/.tmp/qs-139-placeholder`.

```bash
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-placeholder --repo . --json; echo "rc=$?"
rm -f .specify/.tmp/qs-139-placeholder/disposition/reexamination-report-2026-12-24.md
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-placeholder --repo . --json; echo "rc=$?"
```

Observed: first run `rc=0`, `decision=pass`, `findings=0` (not-triggered placeholder is valid); after deleting the placeholder `rc=1`, `decision=block`, rule `reexamination-report-invalid` (missing not-triggered placeholder never read as pass).

## S-5 — Record key / filename / legal pairing invalid input (route (b))

```bash
rm -rf .specify/.tmp/qs-139-record && cp -r .specify/specs/139-efficiency-retrospective/. .specify/.tmp/qs-139-record/
# mutate sorted first record: verdict=effective + mismatch_kind=unwired (illegal pairing)
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-record --repo . --json; echo "rc=$?"
# rename the record file replacing first '__' with '--'
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-record --repo . --json; echo "rc=$?"
```

Observed:
- first run: `rc=1`, `decision=block`, rules include `record-pairing-invalid` (plus cascading `delivery-index-invalid`, `gap-list-mismatch`, `record-gap-invalid`, `record-runtime-evidence-invalid`, `routing-recompute-mismatch`).
- after rename: `rc=1`, `decision=block`, rules include `record-key-invalid` (plus `record-pairing-invalid`, cascading findings).

## S-6 — Scope count mismatch and spec-without-records (route (b))

```bash
rm -rf .specify/.tmp/qs-139-scope && cp -r .specify/specs/139-efficiency-retrospective/. .specify/.tmp/qs-139-scope/
# increment candidates=N by 1 in scope-decision metadata line
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-scope --repo . --json; echo "rc=$?"
# delete all records whose source_spec is the sorted-first record's source_spec (035-token-efficiency)
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-scope --repo . --json; echo "rc=$?"
```

Observed:
- first run: `rc=1`, `decision=block`, rules `['scope-count-mismatch']`.
- after deletion: `rc=1`, `decision=block`, rules include `spec-without-records` (plus `scope-count-mismatch`, `concurrency-record-invalid`, `delivery-index-invalid`, `gap-list-mismatch`, `routing-recompute-mismatch`).

## S-7 — Re-examination report assertion-evidence mapping and feasibility domain (route (b))

```bash
rm -rf .specify/.tmp/qs-139-reexam && cp -r .specify/specs/139-efficiency-retrospective/. .specify/.tmp/qs-139-reexam/
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-reexam --repo . --json; echo "rc=$?"
# mutate first assertion-evidence data row evidence -> '-' and **feasibility** -> maybe
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-reexam --repo . --json; echo "rc=$?"
```

Observed: first run `rc=0`, `decision=pass`, `findings=0`; after mutation (`changed=1` row + feasibility `maybe`) `rc=1`, `decision=block`, rule `reexamination-report-invalid`.

## S-8 — Concurrency record: single-unit violation and legal ≥2 read-only units (route (b))

```bash
rm -rf .specify/.tmp/qs-139-conc && cp -r .specify/specs/139-efficiency-retrospective/. .specify/.tmp/qs-139-conc/
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-conc --repo . --json; echo "rc=$?"
# truncate units to the first unit (keeps merge.unique_keys == records 74)
python3 scripts/python/retrospective-closure-check.py --spec-dir .specify/.tmp/qs-139-conc --repo . --json; echo "rc=$?"
```

Observed: first run `rc=0`, `decision=pass`, `findings=0` (8 read-only dimension units D1–D8, write_surface `read-only-return`, `order_independent=true`, `duplicate_keys=0`); after truncation to 1 unit `rc=1`, `decision=block`, rule `concurrency-record-invalid`.

## S-9 — Existing evidence-source existence read-only probe (route (a)): re-confirmed

```bash
for f in .specify/exec-quant/records .specify/session .specify/feedback .specify/retention/closeout .specify/evidence \
  .specify/skills/sdd-loop-driver/references/efficiency-model.md .specify/skills/sdd-loop-driver/references/stage-prompts.md \
  shared/guidelines/token-efficiency.md shared/definitions/subagent-definitions.md \
  shared/declarations/facts/concurrency-class.yaml shared/declarations/facts/serial-reason.yaml \
  shared/declarations/facts/effective-concurrency.yaml; do test -e "$f" || echo "MISSING $f"; done
test -d .specify/archive/specs/066-loop-state-awareness-a && test -d .specify/archive/specs/069b-isomorphism-migration-metrics && echo EVIDENCE_SOURCES_OK
```

Observed: 0 `MISSING` lines; prints `EVIDENCE_SOURCES_OK`; rc 0.
Counts at rehearsal time (all non-decreasing vs plan capture): exec-quant `records/*.json` = 895 (plan ≥891); session `*run-determination*` = 969 (plan ≥965); feedback `*.md` = 1022 (plan ≥1018); retention `closeout/*` = 333 (plan ≥329).

## S-10 — Unified teardown (route (a)): no side effects

```bash
rm -rf .specify/.tmp/qs-139-valid .specify/.tmp/qs-139-tamper .specify/.tmp/qs-139-placeholder \
       .specify/.tmp/qs-139-record .specify/.tmp/qs-139-scope .specify/.tmp/qs-139-reexam \
       .specify/.tmp/qs-139-conc
ls -d .specify/.tmp/qs-139-* 2>/dev/null || echo "QS_139_CLEAN"
```

Observed: prints `QS_139_CLEAN`; rc 0; no residual `.specify/.tmp/qs-139-*` path; `git status --short` shows no cleanup-produced change (only this package's untracked evidence files). The S-4 fixture-build scratch root `.specify/.tmp/qs-139-placeholder-src` was removed immediately after copying the fixture.

**Route (b) verdict**: S-2…S-8 all observed as expected (pass on valid bundle; block with the named rules on each mutation).
