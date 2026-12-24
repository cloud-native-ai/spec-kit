# Plan-stage same-author audit — 138-agent-support-rebalance (2026-12-24)

Condition: same-author (plan artifacts — `plan.md`, `research.md`, `data-model.md`, `contracts/` ×3, `quickstart.md`, `feature-ref.md`, plus lifecycle carriers — authored in this session by the same agent that ran the Constitution Check / Post-Generation Quality Gate scoring). Per `.specify/shared/workflow/objective-analysis-gate.md`, detection was delegated to two fresh-context, strictly read-only subagents with disjoint scopes (no file writes; no driver/subagent dispatch; fast-fail clause injected; explicit `ANOMALY:` line required):

- **Audit A — plan compliance & scope**: `plan.md` Constitution Check, Decision Tensions, Expected Artifact Set, Fact Impact Sweep, Execution Premises, Inherited Blockers, Phase 1 counts, SC Acceptance Coverage, lifecycle carriers, against requirements/constitution/evidence artifacts.
- **Audit B — artifact consistency & testability**: `contracts/*` × `data-model.md` × `quickstart.md` × `feature-ref.md` × `research.md` internal consistency, clause continuity/citations, FR/SC coverage, quickstart route/premises/teardown, deliberation markers/placeholders, evidence path truthfulness.

Both audits completed (`AUDIT-A-DONE`, `AUDIT-B-DONE`), each returning its explicit `ANOMALY:` line. Findings below are repaired or dispositioned before final gate capture; no file was modified by the auditors.

## Audit A — findings and disposition

| # | Propagation | Severity | Location | Issue | Disposition |
|---|-------------|----------|----------|-------|-------------|
| A1 | `test-evidence/*` / plan closure | major | referenced plan-gates/plan.jsonl/plan-audit/plan-gitignore-gate absent | Evidence claims unverifiable at audit time | **Fixed**: files generated in this close-out pass (`test-evidence/plan-gates.txt`, `plan-audit.md`, `plan.jsonl`, `plan-gitignore-gate.txt`); final gates re-run |
| A2 | `.specify/features.md` / detail | minor | carriers recorded 85 advisories vs current 81/82 | Stale gate count | **Fixed**: after final pre-analyze re-run (0 error / 82 advisory: expected missing-path + external-clause) carriers and plan-gates updated to actual 82; counts corrected |
| A3 | `plan.md` execution record | minor | no `requested`/`effective`/`effective_reason` triple | Parallel-readings obligation missing | **Fixed**: added `**Execution Record**: requested=24 / effective=1 / effective_reason=single-unit` in plan header |
| A4 | `tasks.md` / EAS pinned-test provenance | major | 28 EAS pinned-test files had no hit in F-1…F-9 (15 unmentioned); split-dir forms missed | Complete hit-list/classification requirement | **Fixed**: added F-10 (removed-key bare literals, 151/55), F-11 (split-dir components, 150/48), F-12 (render/support API & shared surface structural pins, 101/40) with raw hits in `fact-impact-sweep.txt`; all 86 affected test files (81 modify + 5 delete) covered; plan lists affected/coincidental per class |
| A5 | `plan.md` F-3 | minor | `test_agents_run_scope_contract.py` listed both affected and coincidental | Double classification | **Fixed**: classified coincidental/frozen 104 span fixture only; removed from F-3 affected narrative; F-12 notes it coincidental |
| A6 | `plan.md` F-5 | minor | `test_checklist_gate.py` listed as F-5 affected without F-5 hit; 13 files vs 12 | Attribution mismatch | **Fixed**: removed from F-5 affected (its hits are F-2/F-10/F-11); counts align 25/12 |
| A7 | EAS snapshot / feature-ref §6 | minor | `test_claude_validation.py` path kept modify while feature-ref allowed rename; requirements change record lists it as removed test | Ambiguous action vs frozen EAS | **Fixed**: decided delete (same path in EAS note, snapshot membership unchanged); its qoder CLI surface behavior moved to new guard; counts updated to **81 modify / 4 create / 5 delete** across plan/research/feature-ref/data-model/contracts |
| A8 | `plan.md` / `feature-ref.md` | minor | SC-006/SC-008 scenario cells differed | Scenario mismatch | **Fixed**: SC-006 → `US3 场景 3`; SC-008 → `US1 场景 4` in both tables (requirements-verified) |
| A9 | `plan.md` / `research.md` | minor | `docs/reference/cli/` described 7→6 pages | Arithmetic error (live final is 7: 4 modified + 3 new; per-tool 6) | **Fixed**: changed to 7→7 live everywhere; EAS/snapshot doc set remains 10 doc members (4 modify + 3 create + 3 delete) |
| A10 | `requirements.md` baseline note | minor | `.qoder/` 76 arithmetic said 45 agents vs actual 39 | Pre-existing requirements baseline note error | **Recorded erratum** in `research.md` M-16 (plan uses measured 39; requirements left unmodified as upstream record) |
| A11 | `feature-ref.md` §7 | minor | `scripts/bash/run-tests.sh` labeled shared delivery though not EAS | Overlap list wording | **Fixed**: clarified as reused unique test entry (doc reference only, not EAS modification); dependency/adjudication rows updated to actual 132 overlaps / 58 specs |

## Audit B — findings and disposition

| # | Propagation | Severity | Location | Issue | Disposition |
|---|-------------|----------|----------|-------|-------------|
| B1 | `quickstart.md` S-6 | major | `specify init <path> --here` combination rejected by CLI; fixture path mismatch | Scenario cannot run | **Fixed**: init-side now `(cd .specify/.tmp/qs-138-legacy && specify init --here --force --ai codex --ignore-agent-tools --no-git)`; comment names actual guard/fixture |
| B2 | `quickstart.md` S-7 | major | `generate-instructions.sh <temp-project>` positional argument unsupported; would mutate cwd | Invalid command | **Fixed**: premise/command now use isolated fixture project cwd + `bash "$REPO_ROOT/scripts/bash/generate-instructions.sh"` (script uses `$PWD`), pinned route (b) |
| B3 | `quickstart.md` S-3/S-6 | minor | nonexistent test refs `test_rejection_*` / `test_rejection-cleanup` | Broken pin references | **Fixed**: replaced with `test_agent_support_set_contract.py` / `test_render_trigger_cli.py` / `test_legacy_asset_cleanup_contract.py` |
| B4 | `quickstart.md` S-8 | minor | advisory categories described only as missing-path | Understates external-clause advisories | **Fixed**: expectations state both expected `missing-path` and `external-clause` (CL-01…CL-05 clarification ids), actual count taken from `plan-gates.txt` |
| B5 | `research.md` R-12 | major | deliberation/uncertainty (“Wait…”, “?”, tentative COMPAT lists) in a finalized decision record | Non-decisive record | **Fixed**: R-12 rewritten as exact closed sets: COMPAT_SYMLINKS 8 entries, COMPAT_SYMLINK_EXPECTATIONS 8 mappings, research exclusion 6 entries; script-vs-CLI ownership of instruction aliases vs skills links stated precisely; mirrored in C-09/C-10 |
| B6 | `feature-ref.md` §3 | major | 8 FR→clause rows disagreed with clause citation tails | Traceability drift | **Fixed**: §3 regenerated mechanically from clause citation tails (all 22 FR) |
| B7 | contract headers | major | three `**FR 覆盖**` / `**SC 覆盖**` headers disagreed with tails | Coverage headers untruthful | **Fixed**: recomputed from clause tails in all 3 contracts (support-set FR-13/SC-7; command-and-render FR-15/SC-7; rejection FR-16/SC-9; union FR 22 / SC 11) |
| B8 | `research.md` measurements | minor | neutral keys 10 vs 9; `.claudeignore` 822 vs 562 bytes; 83 vs 82 modify; shared 5/scripts 5 vs 6/6; docs 7→6; M-15 future tense | Measurement/count errors | **Fixed**: corrected 9 neutral keys; repo `.claudeignore` 562 bytes (template 822/digest a2320c); 81 modify/5 delete; shared 6/scripts 6; docs 7→7; M-15 replaced with actual overlap readings (checked 120/current 19/overlaps 132: 93 same, 39 nested, 58 specs) |
| B9 | `feature-ref.md` §6 | major | rename option for frozen EAS test path; duplicate bullets | EAS/scope ambiguity + duplicate noise | **Fixed**: `test_claude_validation.py` pinned delete (no rename); duplicate bullets for `test_tools_domain.py` and `test_agent_dispatch_mechanism.py` removed |
| B10 | `feature-ref.md` §4 | minor | SC-006/SC-008 scenario labels | Wrong scenario locators | **Fixed**: same as A8 |
| B11 | `data-model.md` E-11/I-12/V-12 | minor | per-page source/date rule not carried | Missing validation obligation | **Fixed**: added per-page source URL + 2026-12-24 or Assumption requirement to E-11/I-12/V-12 |
| B12 | `data-model.md` V-13 | minor | git diff over `.specify/session` would false-positive on allowed wrap-up records | Over-broad invariant | **Fixed**: V-13 now excludes allowed new wrap-up record class and restricts to pre-existing historical files |
| B13 | `plan.md` Phase 1 summary | minor | “18 mirror rows” vs actual 23 | Count drift | **Fixed**: stated 23 mirror/delivery rows (matching feature-ref §2) |
| B14 | `feature-ref.md` §7 | minor | frequency list omitted 088 (5); lifecycle row not JSON-backed | Incomplete/overstated evidence | **Fixed**: added `088` 5; lifecycle row relabeled boundary note (zero overlap JSON hits); frequency list matches overlap-plan.json |
| B15 | `quickstart.md` hygiene | minor | S-2 premise path var; S-4 teardown .sha; S-5 fixture mismatch; S-7 teardown | Hygiene gaps | **Fixed**: S-2 premise `qs-138-init-<key>`; S-4/S-5 teardown via S-10 wildcard (`qs-138-*` covers `.sha`/copied file); S-5 premise uses init-provided `sdd-plan-executor.agent.md` (removed alpha option); S-7 teardown matches guard fixture |
| B16 | `test-evidence/requirements-validator.txt` | minor | stale 385 lines vs current 387 | Historical evidence snapshot stale | **Recorded note** in research M-16 (dated clarify capture; current 387) |

## Post-fix re-verification (2026-12-24)

- `python3 .specify/scripts/python/validate-requirements.py .specify/specs/138-agent-support-rebalance/requirements.md` → status ok, 0 error / 0 warning (387 lines / 33 definition rows / 12 shared strings), rc 0.
- `python3 .specify/scripts/python/clause_extract.py .specify/specs/138-agent-support-rebalance/contracts/*.contract.md` → 3 files `md-bold-closed`, clauses 14+16+18=48 contiguous C-01…C-48, rc 0.
- `python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/138-agent-support-rebalance` → status ok, 5 records, 0 error / 0 warning, rc 0.
- `pre-analyze-check.py --stage plan --spec-dir .specify/specs/138-agent-support-rebalance --repo .` → decision=pass, errors=0, advisories=82 (expected missing-path for planned files/example paths + external-clause for CL-01…CL-05), fr=22 sc=11 clauses=48, rc 0.
- `overlap-check.py --json-out .../test-evidence/overlap-plan.json` → decision=overlap, checked=120, current_paths=19, overlaps=132 (93 same / 39 nested), 58 specs, rc 1; adjudicated in feature-ref §7.
- `sync-mirrors.py --check` rc 0; `regen-command-copies.py --check` rc 0; `flow-class-check.py --action lookup` execution / - / source=declaration rc 0.
- EAS snapshot recompute: `member_count=397`, `list_sha256=c4496a62cff916ef49d13a4c994fa120b55213cf3493ec04632e93b1093e4425`; all 81 modify pinned tests covered by F-1…F-12 raw hits (plus 5 delete + 4 create).
- Full readings in `test-evidence/plan-gates.txt`.

**Downgrade note**: audits were detection-only; repairs were applied by the plan author; validation was re-run deterministically (gates above) rather than a third subagent pass. Same-author condition held; detection split A/B; auditor findings included 6 major items, all fixed before final gate capture.
