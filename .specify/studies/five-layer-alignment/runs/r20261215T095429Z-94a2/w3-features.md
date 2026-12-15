# W3 Features Batch Report — `w3-features`

- Run: `r20261215T095429Z-94a2` · Team: `five-layer-alignment` · Wave: W3
- Lane: `/speckit.features` (feature registry / detail reconcile) · Role: feature registry owner-flow executor
- Findings: D2-F001, D2-F002, D2-F003, D2-F004, D2-F006, D2-F007, D2-F008, D2-F009, D2-F010, D2-F011, D2-F012
- Status: **completed**
- Workdir: `/storage/project/cloud-native-ai/spec-kit`
- Harness: `/storage/project/cloud-native-ai/spec-kit/AGENTS.md`

## Baseline readings (before)

- `python3 .specify/scripts/python/doc-consistency-check.py --action verify --path .specify/features --path .specify/features.md --format json` → exit `1`
  - `scope.files_scanned = 112`; faces: `reader=fail`, `evidence=fail`, `duplicate=pass`, `count=not-evaluated`
  - 124 findings = 112 `reader-declaration-missing` + 12 `grade-asof-unpaired`
- `features.md` main table: 120 data rows; malformed rows = 2 (line 96 row 086 with 8 cells from `--workers N\|auto`; line 129 stray 1-cell `|`); 121 non-empty table lines for 120 features.
- D2-F011 path scan (register reading): 2029 refs scanned, 130 refs to 79 missing paths.

## Findings

### D2-F001 (P1, features) — malformed registry row 086 (8 cells vs 7 columns)

**Resolution:** replaced the escaped pipe inside the Last Updated cell — `` `--workers N\|auto` `` → `` `--workers N` 或 `auto` `` — preserving the recorded meaning (the flag accepts `N` or `auto`, matching spec 086 FR-003 `--workers N|auto`). Row 086 now parses as 7 columns.

**Verification:** table parse over `features.md` (Python split on `|`): 120 data rows, all 7 columns, 0 malformed.

### D2-F002 (P1, features) — stray 1-cell pipe line at `features.md:129`

**Resolution:** removed the lone `|` line between row 115 (line 128) and row 119 (line 130). The main table contains 120 data rows and no stray row.

**Verification:** same table parse (120 rows × 7 columns, 0 malformed); `tests/contract/test_spec_feature_binding_integrity.py` C-0 passes.

### D2-F003 (P1, features) — registry row 027 status vs detail header

**Resolution:**
- `.specify/features/027-team-management.md:6` `**Status**`: `Implemented` → `Ready for Review` (matches registry row 027 and the detail's own Status Tracking current marker; evidence: 2026-11-24 `103-team-view` review landed `Implemented → Ready for Review`; 2026-11-26 `108-team-view-degradation` clarify/plan records both state parent status stays `Ready for Review`).
- `.specify/features.md` row 027 Last Updated cell: appended a 2026-11-26 record for slice `108-team-view-degradation` (implement/review) so the row carries the same latest date as the detail (`2026-11-26`); status cell stays `Ready for Review`.

**Verification:** row 027 parsed 7 cells; status cell `Ready for Review`; detail `**Status**: Ready for Review`; verify reader/evidence/duplicate faces pass.

### D2-F004 (P1, features) — missing 108 implement/review record in parent detail 027

**Resolution:** added a dated `2026-11-26 implement/review for requirement 108-team-view-degradation` record under `## Latest Review` in `.specify/features/027-team-management.md`, sourced only from existing spec-108 artifacts: `tasks.md` 29 `[X]` / 0 `[ ]` / 0 `[~]`; `verification.md` derived from `test-evidence/verification-input.md`, SC-001…SC-008 all `pass`, final path 4/4 `pass`; smoke exit 0 / 37 passed; targeted set 149 passed / 0 new failure names against the 221-name implement-entry baseline; review verdicts process `pass` (0 P0 / 3 P1 / 5 P2), artifact `pass` (4 P2), implementation `pass` (1 P2), code `not-evaluated` (`gate=allow`, 0 blocking / 0 important); ARC `accept`, comparison `agree`; `Implemented → Ready for Review` allowed; reports `review.md` / `code-review.md`.
Updated `## Status Tracking` “Ready for Review” line: current slice credited to `108-team-view-degradation` (with the prior `103-team-view` extension-slice evidence retained in the same line).

**Verification:** detail contains the 2026-11-26 record and the 108 current marker; 027 header/detail/registry agree on `Ready for Review`; targeted registry tests below green.

### D2-F006 (P2, features) — stale Last Updated mismatch (detail 040 vs registry row 040)

**Resolution:** appended the 2026-09-17 record to registry row 040's Last Updated cell: `2026-09-17 (reverse cross-reference: Feature 051 records 040 as nearest structural precedent for two reused constructs; 040 scope and Implemented status unchanged)` — mirrors detail 040 body `### 反向交叉引用:Feature 051(2026-09-17)`; detail `**Last Updated**: 2026-09-17` unchanged (authoritative evidence).

**Verification:** row 040 parsed 7 cells and now carries the 2026-09-17 entry; detail 040 Last Updated remains 2026-09-17.

### D2-F007 (P2, features) — stale Last Updated (detail 061 2026-10-20 vs latest body/registry 2026-10-18)

**Resolution:** `.specify/features/061-subagent-cli-config.md:8` `**Last Updated**`: `2026-10-20` → `2026-10-18` (latest dated body record and registry row 061 both read 2026-10-18; no 2026-10-20 entry exists).

**Verification:** detail header reads 2026-10-18; registry row 061 unchanged at 2026-10-18.

### D2-F008 (P2, features) — detail 096 filename not `NNN-<slug>.md`

**Resolution:** renamed `.specify/features/096.md` → `.specify/features/096-sdd-observer-agent.md` (slug from registry row 096 wording and its spec path `.specify/specs/096-sdd-observer-agent/requirements.md`); updated `.specify/features.md` row 096 Feature Details pointer to `.specify/features/096-sdd-observer-agent.md`.
No other reference inside the editable feature surface pointed at `features/096.md`.

**Verification:** only `.specify/features/*.md` names match `NNN-<slug>.md` (0 non-conforming); registry row 096 path exists; targeted binding test C-1 passes.

### D2-F009 (P2, features) — 112 `reader-declaration-missing` findings

**Resolution:** added concise, non-empty `**Readers**` + `**Reading scenario**` declarations within the first 40 non-empty lines of `.specify/features.md` and all 111 detail files (each detail declaration parameterized by its `Feature ID` / `Name` and the detail's scope; index declaration covers locating rows, ID occupancy, status/spec binding, update history; both reference the global baseline reader owner `.specify/shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议).

**Verification:**
- Before: reader face `fail`, 112 `reader-declaration-missing`.
- After: `python3 .specify/scripts/python/doc-consistency-check.py --action verify --path .specify/features --path .specify/features.md --faces reader,evidence,duplicate --format json` → exit `0`; `faces = {reader: pass, evidence: pass, duplicate: pass}`, `findings = 0`, `files_scanned = 112`.
- Independent check: 0 of 112 files missing either declaration within the first 40 non-empty lines.

### D2-F010 (P2, features) — 12 `grade-asof-unpaired` findings

**Resolution:** paired each flagged line with the closed-grade form `引用，as-of 2026-12-15，source: <cited record>` immediately after its existing `证据：` / `证据:` marker, keeping the original dated prose intact:
- `.specify/features/037-docs-command.md` — source `.specify/specs/049-docs-reconcile/verification.md`
- `.specify/features/056-probe-handler-system.md` — source `verification.md + notes/red-first-evidence.md + notes/quickstart-run.md`
- `.specify/features/058-sdd-loop-driver.md` — source `.specify/specs/075-sdd-loop-efficiency/verification.md`
- `.specify/features/062-humanize-command.md` — source `.specify/specs/062-humanize-command/verification.md`
- `.specify/features/071-review-code-integration.md` — source `.specify/specs/071-review-code-integration/verification.md`
- `.specify/features/074-goal-team-sdd-unification.md` — source `review.md` + `code-review.md`
- `.specify/features/076-decision-tension-contract.md` — source `test-evidence/review2-probes.txt`
- `.specify/features/088-speckit-visualization.md` — source `test-evidence/polish-gates.txt`
- `.specify/features/089-script-interface-contract.md` — source `.specify/specs/089-script-interface-contract/test-evidence/requirements-gates.txt`
- `.specify/features/092-non-disposable.md` (two lines) — source `.specify/archive/specs/092-non-disposable/test-evidence/tasks-gates.txt` (+ `coverage-baseline.txt`)
- `.specify/features/115-closure-hard-gate.md` — source `test-evidence/review2-*.txt`

All cited source paths were checked to exist before writing; the added `.specify/specs/049-docs-reconcile/verification.md`, `075-sdd-loop-efficiency/verification.md`, and `071-review-code-integration/verification.md` contain the readings cited on their lines.

**Verification:**
- Before: evidence face `fail`, 12 `grade-asof-unpaired`.
- After: same `--faces reader,evidence,duplicate` run → exit `0`, evidence face `pass`, 0 findings; `parse_annotation` independently reads `('引用', '2026-12-15')` on all 12 lines.

### D2-F011 (P2, features) — historical broken path references

**Resolution:** **waived per the 2026-12-15 recorded adjudication** (no bulk edit of the 130 missing-path refs across `features.md` + 111 detail files; most sit inside dated historical records). No live-reference change made. Exemption recorded here for the supervisor to carry into the register.

**Reading (unchanged):** 130 refs to 79 missing paths remain as historical records; the existing live path references touched by this batch (`features.md` detail pointers, added source paths in D2-F010) were verified to resolve.

### D2-F012 (P2, features) — 013/057 spec-path ambiguity

**Resolution:** made the shared-specification binding explicit on both sides:
- `.specify/features/013-skills-command.md` implementation-audit sentence now names `057-decompose-command-skills` as “owned by Feature 057 and shared with this Feature's Spec Path per the explicit cross-feature specification binding declared in Related Specifications”.
- `.specify/features/057-decompose-command-skills.md` Related Features line now declares that spec 057 is also Feature 013's current `Spec Path` / detail `Current Specification` as an explicit cross-Feature shared-specification binding, without rewriting 013's scope record.
Registry rows 013 and 057 retain their existing shared Spec Path (supported by evidence: spec 057 `Related Feature: 057`; row 013 and detail 013 active-spec pointer; row 057 detail `本 Feature 首个规格`).

## Commands and readings (after)

| command | exit | reading |
|---|---|---|
| `python3 .specify/scripts/python/doc-consistency-check.py --action verify --path .specify/features --path .specify/features.md --faces reader,evidence,duplicate --format json` | 0 | `reader=pass`, `evidence=pass`, `duplicate=pass`, findings `0` (112 files scanned, degradations `[]`) |
| `python3 .specify/scripts/python/doc-consistency-check.py --action verify --path .specify/features --path .specify/features.md --format json` | 1 | findings `0`; `reader/evidence/duplicate=pass`; `count=not-evaluated` (`no --spec-dir; the count face needs a spec dir to delegate`) — exit 1 is the C-8 degraded blocking face, not a content finding |
| Python table parse of `.specify/features.md` | 0 | 120 data rows × 7 columns, 0 malformed; 0 non-conforming detail filenames |
| Reader-declaration scan over `features.md` + 111 detail files | 0 | 0 missing |
| `SPECKIT_PYTHON=/usr/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_spec_feature_binding_integrity.py tests/contract/test_registry_completeness.py -q` | 0 | `6 passed` |

Before → after: reader-declaration-missing 112 → 0; grade-asof-unpaired 12 → 0; malformed registry rows 2 → 0; detail-vs-registry status drift 1 → 0; 027 slice 108 record gap → filled; stale dates (040, 061) → aligned; 096 naming → conforming; 113 changed paths under `.specify/features.md` + `.specify/features/` (111 detail files gained reader declarations; content edits additionally in 013, 027, 037, 056, 057, 058, 061, 062, 071, 074, 076, 088, 089, 092, 115; rename `096.md` → `096-sdd-observer-agent.md`).

## Changed paths (summary)

- `.specify/features.md`
- `.specify/features/001-unify-command-handoffs.md` … `.specify/features/125-gitignore-discipline.md` (all 111 detail files: reader declaration; listed per-finding content edits in 013, 027, 037, 056, 057, 058, 061, 062, 071, 074, 076, 088, 089, 092, 115)
- rename: `.specify/features/096.md` → `.specify/features/096-sdd-observer-agent.md`

## Residual / blockers

- **D2-F011 waiver (recorded):** 130 historical missing-path refs remain untouched by adjudication; reopening condition: a future explicit policy to rewrite dated historical records across feature docs.
- **D2-F008 residual (outside editable file list):** dated records under `.specify/specs/096-sdd-observer-agent/` (`plan.md`, `verification.md`, `review.md`, `code-review.md`, `tasks.md`, `feature-ref.md`, `checklists/2026-11-10-observer-requirements-quality.md`, `review-*.md`) still cite the old `.specify/features/096.md` path. Left unchanged because this batch's editable files are `.specify/features.md` + `.specify/features/**` and those are dated spec-side records; reopening condition: a spec-side edit authorizes updating the historical pointer.
- **Default verify exit 1:** attributed to the pre-existing `count` face `not-evaluated` without `--spec-dir`; reopening condition: run with `--spec-dir` when the count face is in scope.
- **D2-F010 as-of:** all 12 annotations use `as-of 2026-12-15` (remediation date); if these files are next committed on a later date, refresh the as-of per the `as-of-stale` rule.

## Anomaly line

未发现异常

ALIGNMENT-REMEDIATION-DONE
