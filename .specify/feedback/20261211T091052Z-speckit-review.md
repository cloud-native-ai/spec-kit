---
id: "20261211T091052Z-speckit-review"
unit_id: "/speckit.review"
unit_type: "command"
run_id: "r20261211T040000Z-124a"
scope: "local"
probe: "speckit-review-wrapup"
kind: "internal"
slice: "commands"
feature: "124-docs-pattern-discipline"
feature_id: "124"
disposition: "processed"
partial: false
created: "2026-12-11T09:10:52Z"
summary: "Review stage for line 124-docs-pattern-discipline (REVIEW_BASE=2d84fbbc0; REVIEW_HEAD=f02be7fa5): four segments + ARC completed. Process segment pass — stage chain complete; analyze 5 rounds converged"
introspection_ref: "introspection-20261216T074125Z#F-02"
disposition_reason: "introspection:introspection-20261216T074125Z#F-02"
---

## Review
Review stage for line 124-docs-pattern-discipline (REVIEW_BASE=2d84fbbc0; REVIEW_HEAD=f02be7fa5): four segments + ARC completed. Process segment pass — stage chain complete; analyze 5 rounds converged (16/17 C-H closed, one unvalidated candidate independently downgraded by the driver); recorded ruling precedents not violated. Artifact segment pass 37/37 expected members, P1 + P2: (i) plan Fact Impact Sweep F7 is blind to byte pins and closed wiring sets, so the docs-template edit and the improve-docs engine token silently flipped green guards; (ii) the two lifecycle carriers still carry pre-terminal wording (at least one guard / carrier adjudicated at plan / equivalent extension) because the analyze a1-F012 deferral to T032 never covered the named lines. Implementation segment BLOCKED: the fixed-program targeted set (targeted-set-v1, stage_base=f02be7fa5, 359 selected files; 7627 passed / 167 failed) produces 3 failing names absent from the frozen 243-name baseline — test_stage_class_wiring (docs template byte pin 33a07d30 vs current 35d5c61d), test_expression_gate_wiring test_a6 (improve-docs names doc-consistency-check.py outside W1-W4), test_channel_engineering test_two_hats_framework_source (mirror pair .specify/skills/<x>/ vs skills/external/<x>/ unrecognized) — so the acceptance claim 'failure names comm -13 empty' is scoped to two modules and does not hold at the fixed program's scope. Code segment: blocking 3 / important 1 (answered) / suggestion 1 / praise 2; triage run; coverage receipt changed 40 / judged 25 / skipped 15 / gap 0; gate deny. Status transition Implemented -> Ready for Review refused on condition (c); named literal blocking-unresolved; status stays Implemented on both carriers; feature-detail Latest Review carrier not written (outside the dispatch write surface, disclosed). ARC: verdict accept, final_path pass 3 / blocked 0 / deferred 0 / partial 0 / fail 0 / unknown 0 / total 3, claimed Implemented, comparison agree — no-substitution, it does not neutralize the regression. Smoke re-run 7 passed rc 0; review E3 row at test-evidence/review.jsonl; P0 finding independently validated (confirm) by a fresh-context read-only subagent. P0 1 / P1 1 / P2 3.

## Optimization Points
- 1) Fact Impact Sweep should scan two additional guard classes beyond token text: files byte-pinned in tests (UNCHANGED_SHA256-like maps) and closed wiring/allowlist sets (W1-W4, closed-set constants); each hit must land in the EAS/allowed set with its re-pin, or the edit form must change — this line's docs-template edit and improve-docs wiring each flipped a green guard with no in-scope authorization to re-pin. 2) The 122 two-hats guard's unmapped-mirror fallback (fixed once by 123 for the shared/ case) still cannot pair .specify/skills/<x>/ with skills/external/<x>/; make the pairing generic so every external-skills mirror is covered (second recurrence). 3) review dispatch write surface (123 F5 / REC_C1) remains ambiguous: triage=run requires code-review.md while the brief authorizes only review.md + evidence; this run wrote code-review.md and skipped the feature-detail Latest Review carrier again — enumerate the surface and name which stage lands Latest Review. 4) analyze deferred M items need a downstream disposition check: a1-F012 named T032 as carrier but T032's scope did not include the stale Description/Overview/Latest Review lines, so the item rode out on an Implemented artifact.
