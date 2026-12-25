# Plan-stage same-author audit — 140-legacy-cleanup-boundaries (2026-12-25)

Condition: same-author (plan artifacts — `plan.md`, `research.md`, `data-model.md`, `contracts/` ×3, `quickstart.md`, `feature-ref.md`, plus lifecycle carriers — authored in this session by the same agent that scored the Constitution Check / quality gate). Per `.specify/shared/workflow/objective-analysis-gate.md`, detection was attempted with two fresh-context, strictly read-only subagents with disjoint scopes (no file writes; no subagent dispatch; fast-fail clause injected; explicit `ANOMALY:` line required).

Dispatch record (disclosed): the first two dispatch attempts used the `SDD Review Executor` agent type and failed upstream with `Model 'auto' is unavailable` (twice in a row). The audits were then completed via two fresh-context, strictly read-only `general-purpose` subagents (A and B), each returning its explicit `ANOMALY:` line and confirming zero file modification. No direct-read fallback was needed; the delegated detection condition held for the completed runs.

- **Audit A — plan compliance & scope**: `plan.md` Constitution Check, Decision Tensions, Expected Artifact Set, Fact Impact Sweep, Execution Premises, Inherited Blockers, Phase 1 counts, SC Acceptance Coverage, lifecycle carriers, evidence files.
- **Audit B — artifact consistency & testability**: `contracts/*` × `data-model.md` × `quickstart.md` × `feature-ref.md` × `research.md` internal consistency, clause continuity/citations, FR/SC coverage, quickstart route/premises/teardown, deliberation markers/placeholders, evidence path truthfulness.

## Audit A — findings and disposition

| # | Propagation | Severity | Issue | Disposition |
|---|-------------|----------|-------|-------------|
| A1 | `plan` evidence / U4 gate | high | `plan.jsonl`, `plan-audit.md`, `plan-measurements.txt`, `eas-snapshot`, `plan-gitignore-gate.txt`, plan-stage wrap-up records absent while referenced | **Fixed**: generated all evidence files; `plan.jsonl` E3 `not-run-docs-only` written with `stage_base=c7704120d`; wrap-up records created after commit gate; `plan-audit.md` is this file |
| A2 | `plan.md` EP-001 / evidence | high | Four cited evidence files absent; `plan-gates.txt` sync-mirrors capture was partial | **Fixed**: all files generated; `plan-gates.txt` re-captured with full 6-pair + 6-projection `sync-mirrors.py --check` output |
| A3 | lifecycle carrier | medium | Feature detail `## Planned Delivery` still carried requirements-stage placeholder | **Fixed**: two template pointer lines landed (EAS `form standard`; sweep `affected: 3 unique paths / 8 fact classes`) |
| A4 | EP-004 / carriers | medium | Claimed `affected: 6` while sweep has 3 unique affected paths / 8 fact classes | **Fixed**: recomputed reading as `affected: 3 unique paths / 8 fact classes` (paths: test legacy contract, fixture, migrate reference); propagated to plan Reading/EP-004/carriers/audit |
| A5 | SC Acceptance Coverage → feature-ref §4 | high | SC-010 mapped to US5 场景 3 (cites SC-007/SC-009 only); SC-008/SC-009 paths referenced plan-stage artifacts instead of their requirements-stage evidence | **Fixed**: SC-010 remapped to US5 场景 2; SC-008/SC-009 verification cells rewritten to requirements-stage evidence files + structural invariants; mirrored in feature-ref §4 |
| A6 | SC-007 / C-32 evidence | medium | SC-007 claimed docs-sync record inside plan-gates, absent | **Fixed**: `test-evidence/plan-docs-sync-eval.txt` created (target doc + points + unchanged surfaces + glossary); plan/feature-ref point at it |
| A7 | Decision Tensions admissibility | medium | All six records had poles both satisfied by selected decision (criterion 3) | **Fixed**: rewrote all six `pole_a`/`pole_b` pairs as genuinely competing constraints (single-source vs module boundaries; lexical safety vs reachability accuracy; full convergence vs minimal provable deletion; exact/content-cost vs semantic-equivalence/efficiency; minimal test files vs failure attribution; single doc owner vs upgrade-entry discoverability) |
| A8 | Technical Context / feature-ref / F-3 | low | Affected-file wording mixed docs vs tests; fixture category inconsistent; F-3 pattern abbreviated digests | **Fixed**: Technical Context separates tests (2 new guards + 2 modified test files) and docs (1 reference page); feature-ref §6 heading aligns fixture as feature-delivery; F-3 pattern lists full 64-char digests |
| A9 | research / plan anchors | low | Registry START `:788` vs actual `:791`; `_migrate_plan_and_run` `:5695` vs `:5692`; migrate doc 99 vs 98 lines | **Fixed**: re-measured and updated research M-02/M-04/M-12/R-10 and plan Delivery-surface row |

**Verified clean by Audit A**: 26-principle Constitution Check order/rows; mechanical `validate-decision-tensions`; EAS 18 structurally valid members; Inherited Blockers declared dependency set + zero extracted rows; FR/SC clause mappings match tails; `**Input**` 100/202/`94348a69…`; Fact Impact Sweep F-1…F-6/F-8…F-12 reproducible.

## Audit B — findings and disposition

| # | Propagation | Severity | Issue | Disposition |
|---|-------------|----------|-------|-------------|
| B1 | planned test file / quickstart | major | Quickstart `-k` selectors and S-6 node name were not pinned in C-31/feature-ref; could select zero tests | **Fixed**: C-31 and feature-ref §6 list 12 planned test node names; quickstart selectors rewritten to match them exactly |
| B2 | quickstart S-5 | major | S-5 premise (`.claude/settings.local.json`) contradicted expectation that all empty product roots are removed; root-candidate and rmdir-drill setups missing | **Fixed**: split fixtures A (candidates only → empty roots pruned), B (settings/user/active dirs → non-empty roots preserved), C (read-only rmdir failure stop); premises/expectations aligned |
| B3 | quickstart S-6 | major | S-6 asserted empty `.opencode` removed without an `.opencode` candidate; missing `--workspace`/`--format json` flags and `CLAUDE.md` target | **Fixed**: fixture adds `.opencode/agents/reporter.md`; flags and `CLAUDE.md → .specify/instructions.md` stated; expectation aligns with preserved `.claude` members |
| B4 | quickstart S-7 | major | S-7 omitted illegal-key fixture; "不使退出码非零" contradicted migrate outcomes for planned/refuse items | **Fixed**: illegal-key fixture added; exit semantics qualified (preserved-only clean 0; candidates dry-run planned 1; illegal key refuse → planned 1 / apply blocked 3 not caused by preserved items) |
| B5 | init summary path (src) | major | FR-016 requires real init to fill `summary.preserved`, but init/copy_local_templates passed no summary | **Fixed**: C-14 requires init to create `InitializationResultSummary` and thread it via `copy_local_templates(..., summary=...)`; E-09/R-10 updated; S-7 premise exercises the init path; new contract test node covers it |
| B6 | C-04 vs C-27 | major | C-04 forbade "other rules examination" of symlink-prefix manifest entries, conflicting with stale cleanup/illegal-key rules | **Fixed**: reworded C-04/C-27/E-10/R-04: not candidates, no target deletion/rewrite, not candidate-rule examined; stale cleanup only for path-missing entries per existing behavior |
| B7 | C-02/C-28/E-11 | minor | `9c5b6398f` date grouping imprecise; product-root constant grouped under derived list; old single-digest constant retirement unstated | **Fixed**: dates corrected (`29cfe0f4b` 2026-05-14 before `45d2ffdd9`; `9c5b6398f` base template); `_LEGACY_PRODUCT_ROOT_DIRS` listed as direct constant; `_OBSOLETE_CLAUDEIGNORE_SHA256` retired by `_OBSOLETE_IGNORE_SHA256` and guarded absent in C-28 |
| B8 | Fact Impact Sweep shape | minor | Record-shape reference pointed at C-29 (wrong); no per-fact reading; notes inside hits | **Fixed**: record shape references E-12 only; per-fact `reading` added (`F-7 no hits`, rest `hits`); non-hit notes moved to `note:` lines; global reading states `affected: 3 unique paths / 8 fact classes` |
| B9 | research line drift | minor | Multiple line anchors off from current HEAD (registry/cleanup/residue/archive/execute/plan_and_run/test/doc/fixture) | **Fixed**: re-measured all: registry :791–:946; cleanup :2560–:2647; legacy branch :2614–:2616; residue :4444–:4502; archive :4907–:4935/:4938–:4972; execute :5238–:5282; plan_and_run :5692–:5755; obsolete test :186; fixture helpers :194–:288; migrate doc 98; evidence :4093–:4096; R-03 helper bool contract resolved |
| B10 | C-23 wording | minor | "四类新增候选路径之外的 skills 别名" garbled (three new kinds; skills never candidates) | **Fixed**: reworded to "三组 skills 别名的非 symlink 形态 MUST 原样保留且不下降" |
| B11 | feature-ref §8 containment | minor | Wrap-up record paths not enumerated, so complement not mechanically recomputable | **Fixed**: enumerated `.specify/session/`, `.specify/exec-quant/records/`, `.specify/feedback/`, `.specify/retention/closeout/` per requirements SC-009 |
| B12 | C-31 / feature-ref §6 | minor | Coincidental file list incomplete; keep set omitted `RETIRED_CLAUDEIGNORE_SHA256` | **Fixed**: coincidental hits now point to complete Fact Impact Sweep list; keep set adds `RETIRED_CLAUDEIGNORE_SHA256` |
| B13 | quickstart S-10 | minor | S-10 marked route (a) but used mutating `rm -rf` | **Fixed**: S-10 is teardown-only; route (a) read-only `ls ... | wc -l` reading is 0; `rm -rf` only in teardown |
| B14 | plan-gates sync-mirrors | minor | Only scripts/shared lines captured | **Fixed**: full output re-captured (all 6 pairs + 6 projections) |
| B15 | placeholder hygiene | minor | `eas-snapshot-<sha>.txt` placeholder left unresolved | **Fixed**: snapshot generated as `eas-snapshot-34b3e367.txt` (`member_count=18`, `list_sha256` recorded) and references updated |

## Post-fix verification (2026-12-25)

- `validate-requirements.py` → status ok, 0 error / 0 warning (414 lines / 34 rows / 0 shared strings), rc 0.
- `flow-class-check.py --action lookup` → execution / - / source=declaration, rc 0.
- `validate-decision-tensions.py` → status ok, 6 records, 0 error / 0 warning, rc 0.
- `clause_extract.py` → 3 contracts `md-bold-closed`, 13+14+9=36 contiguous unique C-01…C-36, rc 0.
- `pre-analyze-check.py --stage plan` → decision=pass, errors=0, advisories=31 (all expected missing-path: planned test files + illustrative `.specify/agents-other`/`.specify/...`), fr=24 sc=10 clauses=36, rc 0.
- `overlap-check.py` → decision=overlap, checked=122, current_paths=2, overlaps=28, all adjudicated in feature-ref §7.
- `sync-mirrors.py --check` rc 0 (6 pairs + 6 projections ok); `regen-command-copies.py --check` rc 0.
- 138 requirements diff vs base = 0 lines; quickstart S-10 read-only check = 0 residual temp roots.
- Full readings in `test-evidence/plan-gates.txt`; EAS snapshot in `test-evidence/eas-snapshot-34b3e367.txt`; raw sweep in `test-evidence/fact-impact-sweep.txt`.

**Downgrade note**: audit findings were detection-only; repairs were applied by the plan author; validation was re-run deterministically rather than a third subagent pass. Same-author condition held; detection split A/B; 6 major items from Audit B and 3 high items from Audit A were fixed before final gate capture. Both auditors confirmed zero file modification and each supplied an explicit `ANOMALY:` line (their anomalies were the pre-repair evidence gaps reported above).
