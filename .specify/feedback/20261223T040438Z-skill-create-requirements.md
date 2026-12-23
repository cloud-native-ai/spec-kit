---
id: "20261223T040438Z-skill-create-requirements"
unit_id: "skill:create-requirements"
unit_type: "skill"
run_id: "r20261223T031800Z-137a"
scope: "local"
probe: "skill-create-requirements-wrapup"
kind: "internal"
slice: "skills"
feature: "137-file-spacetime-coordinate"
feature_id: "137"
partial: false
created: "2026-12-23T04:04:38Z"
summary: "Requirements stage for line 137-file-spacetime-coordinate: authored .specify/specs/137-file-spacetime-coordinate/requirements.md (FR-001…FR-022 / SC-001…SC-010 / 10 shared strings / A-01…A-18 / RS-001"
---

## Review
Requirements stage for line 137-file-spacetime-coordinate: authored .specify/specs/137-file-spacetime-coordinate/requirements.md (FR-001…FR-022 / SC-001…SC-010 / 10 shared strings / A-01…A-18 / RS-001…RS-007 / EP-001…EP-007) and checklist, registered Feature 137 Draft in .specify/features.md (129→130 rows/header corrected from brief's stale 128→129 premise) and .specify/features/137-file-spacetime-coordinate.md. Content: bilingual simple term 文件时空坐标（File Space-Time Coordinate）with file:// prefix; file-only positioning with anchor/selector/content_identity removed and any raw # rejected invalid-locator; canonical file://<filepath>@<hash> with last-@ split, %25/%23 closed escaping, parse(format(x))==x; old <40hex>:path and selector forms explicitly rejected invalid-locator exit 1; engine 4 actions / 9 result categories / 0-1-2 exit codes / read-only determinism; in-place evolution of Feature 135 owner/fact/engine/6 guards/glossary/framework-map/wiring with fact key path-time-positioning and contract.yaml 122 lines preserved; 135/136 archives and Ready for Review statuses untouched. Gates: validate-requirements status ok 0 error / 0 warning (401 lines / 32 definitions / 10 shared strings); flow-class lookup execution / - / source=declaration; pre-analyze --stage requirements decision=pass 0 error / 0 advisory (fr 22 sc 10); decomposition --mode plan decision=proceed (fr 22); overlap decision=clear (no delivery declaration; 135/136 overlap adjudication deferred to plan); Input verbatim 195 chars / 423 bytes SHA-256 08479d9bfd1ee40ffc3866410f2852efe3b694d17b073f5de81bfff7d0a00898; E3 not-run-docs-only stage_base=2e4bfa60a; fixed-identity scaffold 137 executed in branch-free sandbox (live branch scan would yield 138) recorded in test-evidence/scaffold.txt.

## Optimization Points
- 1) Total Features premise in brief (128→129) was stale: live registry had 129 rows / Total Features 129 at base 2e4bfa60a, so 137 registration requires 130 rows / header 130 (A-18; in-passing correction disclosed); 2) create-new-requirements.sh auto-numbering scans existing branch 137-file-spacetime-coordinate and would derive 138 and switch branches, so scaffold used a branch-free sandbox view with max specs 136 to produce exact 137 JSON/template while honoring no-branch-switch; 3) chose raw # always invalid-locator with literal # only via %23 (closed %25/%23 uppercase single-decode) so selector-like suffixes are unambiguously rejected while POSIX # filenames remain representable; 4) simplified content_identity away (removed content-mismatch and anchor-unresolvable) keeping minimal 9-value result categories and 122-line contract.yaml preserved by keeping fact key path-time-positioning; 5) overlap-check at requirements stage has no declaration artifact (plan feature-ref/tasks absent), so decision=clear is a tool-contract reading; 135/136 in-place evolution overlaps are explicitly deferred to plan Fact Impact Sweep; 6) token-efficiency: batched reads via targeted excerpts and Python scans instead of whole-file dumps; requirements stage docs-only so no tests run (E3 not-run-docs-only).
