# verify-implement-pkg2-fix1 — 126-analyze-report-persistence (T013)

- **Role**: fresh-context independent verifier (leaf; read-only on artifacts/code; no driver dispatch, no state-spine write; not the pkg2-fix1 executor)
- **Date**: 2026-12-23 (UTC)
- **Workdir**: `.specify/.tmp/sdd-loop/worktrees/126-analyze-report-persistence`
- **Verified HEAD**: `9172c3ea0` (pkg2-fix1 commit; parent pkg2 end `ca3132602`; feature base `3152eaa21`)
- **Verified task**: T013 [green: contracts/digest-and-checker.contract.md#C-19] [green: contracts/digest-and-checker.contract.md#C-20]
- **Concurrency reading**: requested=24 / effective=1 / effective_reason=single-unit
- **Verdict JSON**: `/storage/project/cloud-native-ai/spec-kit/.specify/.tmp/sdd-loop/tmp/126-analyze-report-persistence/wp/126-analyze-report-persistence-verify-implement-pkg2-fix1.verdict.json`
- **Result**: **pass** — 1 check: 1 pass / 0 fail (T013). The one fail from verify-implement-pkg2 (C-20 missing-entry verdict label) is closed; all discipline and residue checks pass.

## 1. T013 — pass (C-19 / C-20)

### Contract text checked (independently opened)
- `contracts/digest-and-checker.contract.md:13` (C-18): missing `digest.json` entry -> `missing-digest`; existing entry structurally invalid (missing key / malformed locus / non-positive line / sha256 not 64 lowercase hex) -> `invalid`; with an authoritative round the carried entry must equal the authoritative-round entry verbatim, and a differing entry that is not a re-anchor -> `invalid`.
- `contracts/digest-and-checker.contract.md:15` (C-20): checker mechanical coverage includes carried `fixed` rows, authority comparison, no-authority branch, re-anchor, delta derivation, and the `match`/`stale`/`missing-digest`/`invalid` verdicts.
- Owner page `shared/definitions/analyze-report-definitions.md:144-146` (§12): missing entry -> `missing-digest`; structurally invalid entry -> `invalid`; `data-model.md:126` (E-11): `invalid` = entry exists but structure invalid.
- Tasks `tasks.md:191` (T013): C-19 CLI/exit-codes/script-interface + C-20 mechanical checks and `fixed` digest existence + C-18 verdicts.

### Implementation check
- `scripts/python/analyze-report-check.py:641` (`_validate_digest`, `marker == "supplied"` + prior authoritative round, non-match branch):
  `if entry is not None and entry != auth_entry:` — missing entry (`entry is None`) keeps raw `missing-digest`; an existing entry differing from the authoritative-round entry is still overridden to `invalid`. Exact two-line diff (source + mirror) against `9172c3ea0^` confirmed via `git diff`.
- Mirror `.specify/scripts/python/analyze-report-check.py:641` carries the same fix; `cmp` rc=0.
- Branch parity: `carried-authoritative` branch (`:660-664`) already yields `missing-digest` for a missing entry; independent probe on HEAD confirms both `supplied` and `carried-authoritative` missing-entry cases now return `missing-digest` with `closure_evidence=false`, `errors=['fixed-not-closed']`.
- `invalid` remains restricted to existing invalid/differing entries: existing malformed-entry fixture (`test_c18_digest_missing_and_invalid_entries`, 5 forms incl. extra key) passes; independent probe with an existing differing non-match entry under `supplied` + prior authority returns `invalid`.
- No change to C-19 CLI surface, exit codes, stdlib-only/read-only/no-network behavior; no contract/owner/plan/data-model edit in the fix commit.

### Independent runtime readings (unique runner `scripts/bash/run-tests.sh`, serial; no `--full`)
- Targeted 10-node set (C-16/C-17/C-18/C-20 + authority branches + C-19 probes + checker mirror): **10 passed in 1.68s**, rc=0.
- Exact 7-node evidence set from `pkg2-fix1-gates.txt`: **7 passed in 1.16s**, rc=0.
- Full guard module `tests/contract/test_analyze_report_persistence.py` (serial module run, not the full suite): **40 passed in 17.91s**, rc=0 (includes new fixture `test_c20_supplied_missing_entry_with_prior_authority_is_missing_digest` at `:1479-1508`, assertion at `:1505`; also C-11/C-18 7-state authority tests and C-33 EAS drift guard).
- Scoped interface check: `python3 scripts/python/script-interface-check.py --files scripts/python/analyze-report-check.py,.specify/scripts/python/analyze-report-check.py` → `candidates=2 applicable=2 exempt=2 violations=0`, rc=0.

### Red-first / red-green evidence check
- `test-evidence/pkg2-fix1-gates.txt` records the pre-fix red run (assert `'invalid' == 'missing-digest'`, line 1505) and post-fix green run.
- Independent in-memory probe loading `9172c3ea0^` checker vs HEAD on the same branch inputs: parent → `{'verdict': 'invalid', 'closure_evidence': False, 'marker': 'supplied'}`; HEAD → `{'verdict': 'missing-digest', 'closure_evidence': False, 'marker': 'supplied'}`. Red evidence is genuine (real behavior assertion failure, not missing-subject/import/regex error).

## 2. Residue and repair-r2 consistency
- **C-20 missing entry verdict**: fixed to `missing-digest` (not `invalid`) at `scripts/python/analyze-report-check.py:641`.
- **Fixture**: carried-fixed + prior-authority + marker `supplied` + missing-entry fixture added at `tests/contract/test_analyze_report_persistence.py:1479-1508`; green in targeted and full guard module runs; asserts rc=1, verdict `missing-digest`, closure false, delta `carried_over=['I-01']`, `resolved=[]`.
- **invalid scope**: `entry is not None` guard keeps `invalid` only for existing entries (malformed per fixture; differing/non-reanchor per C-18 state-4 test and independent probe).
- **Parity with carried-authoritative**: both branches return `missing-digest` for missing entry (independent probe).
- **Mirror byte-identical**: `cmp` rc=0; `sync-mirrors.py --check --only scripts` rc=0; full `sync-mirrors.py --check` rc=0.
- **repair-r2 rules unchanged / regression-clean**: cross-round authority/no-authority/re-anchor tests, EAS drift literal pin, and 40-test module all pass; fix touches no design artifacts.
- **PLAN-EDIT**: none in pkg2-fix1. `git diff --name-only ca3132602..HEAD` = 4 paths only (`scripts/python/analyze-report-check.py`, `.specify/scripts/python/analyze-report-check.py`, `tests/contract/test_analyze_report_persistence.py`, `.specify/specs/126-analyze-report-persistence/test-evidence/pkg2-fix1-gates.txt`), all within EAS named members / 126 spec-family allowed delta; no `contracts/*.md`, `plan.md`, `data-model.md`, `requirements.md`, or `tasks.md` touched; no design expansion.

## 3. Discipline spot checks
- **Worktree tracked-clean**: `git diff --name-only` empty; `git status --porcelain` shows only untracked verifier outputs `verify-implement-pkg1.md` and `verify-implement-pkg2.md` (prior verifiers' mandated files; no tracked modifications).
- **No push**: branch `126-analyze-report-persistence` has no upstream configured; no remote-tracking 126 ref (local `git branch -r` has none; commit is local branch tip only).
- **Explicit-path commits**: `9172c3ea0` `--name-status` lists exactly 4 intended files; numstat confirms minimal 1-line x2 engine/mirror change, 32-line guard fixture, 110-line evidence file; no unrelated/stray paths and no mass-add traces.
- **Mirror / copies**: `sync-mirrors.py --check` rc=0 (141 scripts + shared byte-identical; projected checks ok); `cmp` rc=0 for checker pair; `regen-command-copies.py --check` rc=0.
- **Script-interface scoped**: only both checker copies probed (`candidates=2 violations=0`); no probe overreach; no rogue branch/spec (single local branch, no upstream, no other 126 refs).
- **Test budget**: targeted serial runs only; no `--full` run; full guard module run is a module-scoped run (40 tests), not the full suite.
- **Evidence observation (non-blocking)**: `test-evidence/implement.jsonl` still has 2 rows (`pkg1`, `pkg2`); pkg2-fix1 evidence lives in `test-evidence/pkg2-fix1-gates.txt` as recorded by the fix commit. T013/C-19/C-20 and tasks.md do not require an implement.jsonl row; noted only.
- **Evidence anchors**: `pkg2-fix1-gates.txt` line references match actual files (checker/mirror `:641`, fixture `:1479`, assertion `:1505`); its `Anomalies: 未发现异常` present.

## 4. Anomalies

未发现异常
