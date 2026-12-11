---
id: "20261204T085147Z-speckit-analyze"
unit_id: "/speckit.analyze"
unit_type: "command"
run_id: "r20261204T042000Z-121a-analyze3"
scope: "local"
probe: "speckit-analyze-wrapup"
kind: "internal"
slice: "commands"
feature: "121-stateful-skills"
feature_id: "013"
disposition: "processed"
partial: false
created: "2026-12-04T08:51:47Z"
summary: "Read-only cross-artifact analyze Round 3 for 121-stateful-skills at HEAD 6cebb9ea8 (full re-run forced: repair2 touched all three declared domains and changed contract surfaces across the spec/plan/ta"
disposition_reason: "intake:no-actionable-point (digest 2026-12-11)"
---

## Review
Read-only cross-artifact analyze Round 3 for 121-stateful-skills at HEAD 6cebb9ea8 (full re-run forced: repair2 touched all three declared domains and changed contract surfaces across the spec/plan/tasks classes; reused domains none). Deterministic gates: validate-requirements ok 0/0 (242 lines / 20 definition rows / 3 STR); validate-tasks PASS 0/0; validate-decision-tensions ok 0/0 (1 record); account-clause-coverage 121 scope FR 13/13, claimed 57, 3 beyond-baseline names all from external line 088's uncommitted tasks.md edit; pre-analyze tasks+requirements pass errors=0 advisories=80 (9 planned paths). Detection: 3 fresh-context external read-only detectors on disjoint scopes a/b/c, all exit 0, overlap 08:27:51-08:41:19Z (requested=3/effective=3). Validation: 1 external read-only validator for the single new HIGH, confirm 1 / downgrade 0 / reject 0 (requested=1/effective=1). Round-2 closure: D-01 closed (standalone block = test-pinned literal landed in C-002(b)/C-045/plan XIV/INV-N3); D-02 closed (owner page value authority landed in FR-001(f)/SC-003/Shared Strings convention/C-040/C-089/XIV/INV-N3); F-18 closed (--json gates[] unit non-empty: 30 gates all with id; roots unified .specify/scripts/python/); E-04 partially closed (C-026 leg red-able via T006/T020; C-060 leg conditional -> residual F-46). New HIGH A-07 confirmed: C-040 prints the STR-002 literal against the citation convention and no current or planned check reads C-040. 18 new MEDIUMs (notice literal exact-count vs template; C-060 CS-8 two-carrier residue; SC-005 predicate attribution; prohibition cardinality 6/5/5/4; C-010 missing FR-006 links; C-025/C-024 legs uninstructed; C-051 .specify prohibition vs mirror; T031 dependency graph; scanner #3 900s budget vs 600s host kill; US4-AS1 projection; plan Summary state-kind enumeration; E-04 residual; FR-012 membership predicates; one-off-deliverable criterion; counting-unit self-reference; write-point hit semantics; 013 detail live restatement; FR-006 six-item list) + 7 LOW (projection notes at research B-1/plan:133/quickstart S-0/S-1; FR-012 dangling contract; 013 anchors; C-008 citation; coverage-map reverse projection; quickstart S-4 invalid-value list; Shared Strings Consumed-by). All remaining C/H residue is certification-surface; no substantive C/H open. Checklist: 40 unchecked -> raised-as-finding 9 / covered-by 30 / deferred 1 / undispositioned 0; requirements checklist 17/17. Coverage: FR 13/13, SC 7/7, 57/57 clauses exactly once, 35 tasks mapped (4 process-support), single-row none; zero-finding-floor sample = all 20 FR/SC rows verified truthful. Read-only: 14-file analysis-set sha256 identical before/after both waves; repo git status unchanged; no commit, no push; PLAN-EDIT: none.

## Optimization Points
- 1) D-02's repair rewrote C-040 to state both the value and the authority; the literal copy it left behind is now the single confirmed HIGH (A-07). A repair that rewrites an authority clause should parse the Shared Strings table or drop the literal in the same pass, since the requirements convention sentence already forbids contract copies.
- 2) E-05 / E-04 / F-19 / F-24 closures each left one neighbor un-updated (C-060 CS-8 still "two carriers"; C-060 guard granularity; US4-AS1 unconditional byte-identity; research B-1 / plan:133 / quickstart S-0/S-1 readings) — the same multi-pass defect class. A repair should sweep the full reference set of the repaired fact, not only the locations named in the finding.
- 3) Repair2's own resolution record carries two factual slips (scanner sources "byte-identical" while script-interface-check.py differs by the projected bridge; advisories=72 vs its evidence file's 80) — dated records should be transcribed from the evidence file, not from memory.
