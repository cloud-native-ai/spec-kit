# Quickstart run — 126-analyze-report-persistence (T025)

**Date**: 2026-12-23 (UTC)
**Workdir**: `.specify/.tmp/sdd-loop/worktrees/126-analyze-report-persistence`
**Feature**: 126-analyze-report-persistence
**Spec source**: `.specify/specs/126-analyze-report-persistence/quickstart.md` (S-1…S-4)
**Sanctioned temp root**: `.specify/.tmp/` (verified ignored before first write)

## Pre-write ignore reading

```text
$ python3 .specify/scripts/python/gitignore-gate.py check-ignore --repo . .specify/.tmp/126-pkg3-quickstart .specify/.tmp/126-pkg3-quickstart/repo
{"results":[{"path":".specify/.tmp/126-pkg3-quickstart","verdict":"ignored"},{"path":".specify/.tmp/126-pkg3-quickstart/repo","verdict":"ignored"}]}
check_ignore_rc=0
```

## Fixture (real temporary Git repository under `.specify/.tmp/`)

Created `.specify/.tmp/126-pkg3-quickstart/repo`:

- `git init -q`, commit `fc6158f quickstart fixture` (`user.name='Quickstart Fixture'`, `user.email='fixture@example.invalid'`).
- `src/app.py` line 1 = `print("fixed")` (locus target `src/app.py:1`).
- Four fixture spec directories under `.specify/specs/<name>/analyze-reports/round-01/`, each with the four carrier files `report.md` / `findings.jsonl` / `digest.json` / `round.json`:
  - `900-valid`: `H-01` (`HIGH`, `fixed`, `new`, round 1) with matching digest (`after_text` = `print("fixed")`, sha256 `720f46021f86352f9b484bf74b1cc6655edf846a82288a0c7f3560d0d54f0339`), `digest_provenance: {"H-01":"supplied"}`, `digest_authority: {"H-01":1}`.
  - `900-stale`: same row, digest `after_text` = `print("old")` (current line differs) → expects `stale`.
  - `900-missing-digest`: same row, `digest.json` `entries: {}` → expects `missing-digest`.
  - `900-invalid`: same row, digest entry carries an extra key (structure invalid) → expects `invalid`.

## S-1 — first-round analyze persistence (no command; 推演)

Per `quickstart.md` S-1 and owner `shared/definitions/analyze-report-definitions.md` §1–§6:
one analyze run persists `<spec-dir>/analyze-reports/round-<NN>/` four files (report / ledger /
digest / round record), report main-table IDs == ledger IDs, zero-finding rounds also persist an
explicit verdict, and analysis artifacts remain byte-unchanged (read-only proof timing before
persistence writes). No standalone shell command exists for S-1 (agent-run scenario); its statements
are fixture-driven guarded by `tests/contract/test_analyze_report_persistence.py`
(`test_c01_c02_c03_owner_carrier_rules`, `test_c28_a_report_and_ledger_four_files_parseable`,
`test_c28_a_zero_finding_round_persists_explicit_verdict`, `test_c04_missing_carrier_is_never_read_as_zero_finding`,
`test_c05_owner_read_only_boundary_rules`, `test_c06_owner_proof_timing_rules`,
`test_c05_c06_checker_leaves_analysis_artifacts_unchanged`; green in the 40-test guard module run).
Recorded as inference (推演) + guard evidence, no command executed for S-1.

## S-2 — two-round re-check and rerun delta (no command; 推演)

Per `quickstart.md` S-2 and owner §10–§11: round N+1 reads persisted round N ledger; carried IDs
reuse prior IDs; C/H-only residue rows equal prior open MEDIUM/LOW set; closed rows stay
`status: "carried"` with unchanged disposition; authoritative-round digest carrying, no-authority
`unverified`, re-anchor, and disjoint New/Resolved/Carried over delta; prior round directory bytes
unchanged. No standalone shell command exists for S-2 (agent-run scenario); fixture-driven guards:
`test_c11_two_round_id_continuity_and_closed_row_retention`, `test_c12_c_h_only_residue_row_set_equality`,
`test_c13_delta_buckets_disjoint_and_new_fixed_only_new`, `test_c11_c18_no_authority_branch_unverified_and_first_authority`,
`test_c11_c18_authority_verbatim_stale_and_reanchor`, `test_c15_prior_round_directory_bytes_unchanged`
(green in the 40-test guard module run). Recorded as inference (推演) + guard evidence, no command
executed for S-2.

## S-3 — deterministic checker invocation (real run)

### S-3a valid carrier → match, exit 0

```text
$ python3 scripts/python/analyze-report-check.py --spec-dir .specify/.tmp/126-pkg3-quickstart/repo/.specify/specs/900-valid --json
{
  "delta": {"carried_over": [], "excluded_rejected": [], "new": ["H-01"], "prior_round": null, "resolved": []},
  "digest_verdicts": {"H-01": {"closure_evidence": true, "marker": "supplied", "verdict": "match"}},
  "errors": [],
  "exit_code": 0,
  "ledger": {"count": 1, "ids": ["H-01"]},
  "round": 1,
  "schema_version": 1,
  "status": "ok",
  "warnings": []
}
rc=0
```

### S-3b stale digest → stale, exit 1

```text
$ python3 scripts/python/analyze-report-check.py --spec-dir .specify/.tmp/126-pkg3-quickstart/repo/.specify/specs/900-stale
status: fail
round: 1
ledger: 1 finding(s)
delta: new=['H-01'] resolved=[] carried_over=[] excluded_rejected=[]
digest H-01: stale (closure_evidence=False, marker=supplied)
error: fixed-not-closed [H-01]: fixed ID H-01 not closed: stale
rc=1
```

### S-3c missing digest → missing-digest, exit 1

```text
$ python3 scripts/python/analyze-report-check.py --spec-dir .specify/.tmp/126-pkg3-quickstart/repo/.specify/specs/900-missing-digest --json
{
  "digest_verdicts": {"H-01": {"closure_evidence": false, "marker": "supplied", "verdict": "missing-digest"}},
  "errors": [{"code": "fixed-not-closed", "id": "H-01", "message": "fixed ID H-01 not closed: missing-digest"}],
  "exit_code": 1,
  "ledger": {"count": 1, "ids": ["H-01"]},
  "status": "fail"
}
rc=1
```

### S-3d invalid digest entry → invalid, exit 1

```text
$ python3 scripts/python/analyze-report-check.py --spec-dir .specify/.tmp/126-pkg3-quickstart/repo/.specify/specs/900-invalid
status: fail
round: 1
ledger: 1 finding(s)
delta: new=['H-01'] resolved=[] carried_over=[] excluded_rejected=[]
digest H-01: invalid (closure_evidence=False, marker=supplied)
error: fixed-not-closed [H-01]: fixed ID H-01 not closed: invalid
rc=1
```

### S-3e input error (missing `analyze-reports/`) → exit 2

```text
$ python3 scripts/python/analyze-report-check.py --spec-dir .specify/specs/126-analyze-report-persistence
input-error: analyze-reports/ not found under .specify/specs/126-analyze-report-persistence
rc=2
```

### S-3f checker is read-only (repeated run, file tree hash unchanged)

```text
$ find .../900-valid -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum
69578586d41616981942a048629fe84bc298872ab385a68d461ca9920b6e3dbe  -
$ python3 scripts/python/analyze-report-check.py --spec-dir .../900-valid --json >/dev/null
second_rc=0
$ find .../900-valid -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum
69578586d41616981942a048629fe84bc298872ab385a68d461ca9920b6e3dbe  -
```

### CLI surface probes (closed interface)

```text
$ python3 scripts/python/analyze-report-check.py --version
analyze-report-check.py 0.0.22
rc=0
$ python3 scripts/python/analyze-report-check.py --help | head -6
usage: analyze-report-check.py [-h] --spec-dir SPEC_DIR [--round ROUND]
                               [--repo REPO] [--json]

Read-only deterministic checker for persisted analyze reports, findings ledgers and after-text digests.

options:
help_rc=0
$ python3 scripts/python/analyze-report-check.py --bogus >/dev/null 2>&1
unknown_option_rc=2
```

## S-4 — mirror / command-copy baseline check (real run)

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
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- .specify/../scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (141 files, byte-identical)
rc=0

$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
rc=0
```

Criterion (C-26/C-27/C-33): baseline before edit was rc 0; current rc 0 with no NEW drift.

## Teardown

```text
$ rm -rf .specify/.tmp/126-pkg3-quickstart
rm_rc=0
fixture_removed=true
```

Temporary fixture removed after evidence capture (reversible scratch cleanup, sanctioned temp root
`.specify/.tmp/`, ignored per check-ignore reading above). No changes left outside the working tree.

Result: S-1/S-2 recorded as 推演 + guard evidence; S-3 real runs match/stale/missing-digest/invalid
(exit 0/1/1/1) + input error exit 2 + read-only snapshot unchanged; S-4 rc 0; teardown done.

Anomalies: 未发现异常
