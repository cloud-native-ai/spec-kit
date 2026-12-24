# 126 Post-Merge Gate — Attribution + Repair (U6)

- merge commits: `d28c729fe` (126 → master) then `3ecf9de45` (post-merge repair → master); local --no-ff, NO push
- master reference baseline: 137 post-merge-failed.txt @ ce686c064 (286 names, clean master tree before 126)
- gate worktree: clean detached checkout (postmerge-126), single-process serial `--full -p no:cacheprovider`

## R1 (merged tree d28c729fe, pre-repair)
- reading: **290 failed / 11977 passed / 4 skipped** in 1657.97s; vs master ref 286 → **new=5 / fixed=1** (fixed: status_digest c43 flaky)
- 5 new all deterministic (isolation 5 failed 0.47s), 126-integration cross-feature pin conflicts:
  1. `test_path_time_positioning_owner::test_existing_owners_immutable_and_no_second_definition` — over-broad "no second definition" heading scan flagged 126's independent owner `analyze-report-definitions.md` standard `## Owner Declaration(所有者声明)` chapter as duplicate (not a path-time restatement).
  2. `test_skill_delegation_owner_contract::test_existing_owner_docs_untouched_and_no_second_definition` — stage-prompts.md SHA pin (134 guard, 136 had re-pinned 7ddbef3d) broken by 126 driver analyze wiring (ee044779).
  3. `test_skill_delegation_postprocessing::test_feature_flags_and_readonly_deferred_pointer` — 126 analyze-artifacts SKILL read-only/write-surface wording changed expected phrases.
  4. `test_requirements_sc_scope_contract::test_c402_adjacent_four_points_keep_their_baseline_anchors` — 126 SKILL additions shifted line-43 "one-hop neighbors" anchor.
  5. `test_path_time_positioning_wiring::test_framework_map_three_registration_rows` — 126 modified existing "Feature specs" framework-map row (appended analyze-reports clause) + count pin baseline+3; `_assert_only_pointer_added` reported existing line modified.

## Repair (commit 3899529eb, merged 3ecf9de45)
Principle: prefer restoring 126's modified existing rows/anchors/phrases to respect immutability pins; re-pin cross-feature guards only where 126's change is legitimate and unavoidable (date-and-reason comments, core intent preserved). 126 functionality preserved.
1. framework-map: "Feature specs" row **restored to ce686c064 baseline literal**; 126 analyze-reports registration moved to an **independent pointer-only row**; count guard re-pinned +3→+4; `_assert_only_pointer_added` allowed-extra-tokens extended for the 126 pointer (existing-row immutability assertion intact). Mirror synced.
2. analyze-artifacts SKILL: line-43 "one-hop neighbors" anchor **preserved** (126 additions restructured to keep net line count before line 43); postprocessing expected phrases preserved; 128 guard untouched. Mirror synced.
3. stage-prompts.md SHA **re-measured/re-pinned** to ee044779… in both skill-delegation guards (postprocessing + owner_contract), date-reason "126 driver analyze wiring".
4. path-time owner heading uniqueness **scoped to exclude independent owner docs** (analyze-report-definitions.md is a framework-map-registered independent owner, not a path-time concept restatement); core path-time restatement scan unchanged.
- 5 guards green (driver independent re-run 5 passed 0.53s); related 8 modules 252 passed / 3 failed (humanize c06/wc10/wc11 all ∈ master ref 286) → **new vs master = 0, no cascade**; sync-mirrors --check rc0.
- PLAN-EDIT minor: 126 plan.md/feature-ref.md/contracts owner-and-wiring/data-model (framework-map registration representation row-note → independent pointer row; EAS 36 members/pin unchanged).

## R2 (repaired merged tree 3ecf9de45) — PASS
- reading: **285 failed / 11982 passed / 4 skipped** in 1646.20s; vs master ref 286 → **new=0 / fixed=1** (status_digest c43 flaky restored)
- 126 added 43 passing guards (master 11939 → 11982); zero new failures on the integrated clean tree.

## Conclusion
Feature-caused new=0 on the merged clean master tree (3ecf9de45). The 5 R1 cross-feature pin conflicts were 126-integration effects on global artifacts (framework-map / analyze-artifacts SKILL / stage-prompts / independent owner heading), reconciled by the post-merge repair preserving both 126 functionality and the other features' guard core intents. Combined with closure in-slot-rerun (282 failed, new0, final==baseline) + closure-acceptance accept (Ready for Review, 3/3, tasks 33) + review PASS (gate allow, ARC accept), Feature 126 is closed and landed clean on master at `3ecf9de45`. Total Features 131.