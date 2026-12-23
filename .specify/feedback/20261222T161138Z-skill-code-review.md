---
id: "20261222T161138Z-skill-code-review"
unit_id: "skill:code-review"
unit_type: "skill"
run_id: "r20261222T101738Z-135a"
scope: "local"
probe: "skill-code-review-wrapup"
kind: "internal"
slice: "skills"
feature: "135-path-time-positioning"
feature_id: "135"
partial: false
created: "2026-12-22T16:11:38Z"
summary: "code segment for 135-path-time-positioning via non-interactive path: base ad0130a15, head 51c8012a0, explicit; triage=run (127 changed files, 12 code paths); renderer text; record created; 16 notes (1"
---

## Review
code segment for 135-path-time-positioning via non-interactive path: base ad0130a15, head 51c8012a0, explicit; triage=run (127 changed files, 12 code paths); renderer text; record created; 16 notes (1 blocking, 3 important, 6 suggestion, 2 nitpick, 1 question, 3 praise); receipt 127 changed / 117 judged / 10 skipped generated (frozen name lists and raw pytest captures) / gap 0; lines +12486/-107; gate=deny exit 1; segment verdict blocked (blocking_entries=1); capture skipped hat=framework basis=root owns framework source directories. Blocking: subdirectory --repo accepted via Git ancestor discovery causing prefix-relative ls-tree resolution and wrong root-relative path/blob (reproduced: --repo scripts HEAD:python/path-time-positioning.py -> exit 0 resolved blob c21bd8d3..., HEAD:scripts/python/path-time-positioning.py -> path-absent). Important: oversized #line int ValueError -> internal error exit 2 and batch abort; tag-body object target reused as git argv without OID validation/--end-of-options/stdin close; surrogate/control path or anchor values cause internal error exit 2 or non-roundtrippable format output. Suggestions: EACCES stat mapping, GIT_TRACE*/config env residual, no blob cap/timeouts, tautological owner assertion, missing regression fixtures, repo-root stray evidence; nitpicks: unused EXIT_CODES/spacing and absolute path in fact diagnostic; question: bare @ accepted as mutable-ref alias; praise: exact ls-tree matching, strong read-only/mutation/wiring guards, mirror/copy verification.

## Optimization Points
- 1) Blocking fix: reject non-root --repo as not-a-git-repo or execute all Git queries at resolved top-level with root-relative reported paths; add subdirectory --repo guard (blocking); 2) Important fixes: bound #line digits before int conversion to per-item anchor-unresolvable exit 1; validate tag-body target as lowercase full-len OID with --end-of-options and stdin=DEVNULL; reject surrogate/control chars in path/anchor and handle UnicodeError per item (important x3); 3) Add regression fixtures for subdir --repo, oversized #line, surrogate/control anchors, malformed tag body, GIT_TRACE env leakage; 4) Harden _git_env allowlist/clear GIT_TRACE*/config/discovery vars, map PermissionError to unreadable, lazy blob loading and match early-stop/timeouts; 5) Replace tautological owner test assertion and relocate/remove repo-root pkg3-fix1 evidence; 6) Remove unused EXIT_CODES and sanitize absolute path in fact error detail; gate stays deny until blocking resolved.
