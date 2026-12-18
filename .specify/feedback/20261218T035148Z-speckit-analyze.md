---
id: "20261218T035148Z-speckit-analyze"
unit_id: "/speckit.analyze"
unit_type: "command"
run_id: "r20261218T024027Z-131a"
scope: "local"
probe: "speckit-analyze-wrapup"
kind: "internal"
slice: "commands"
feature: "131-pre-action-structure-review"
feature_id: "131"
partial: false
created: "2026-12-18T03:51:48Z"
summary: "Analyze stage for line 131-pre-action-structure-review (unattended; 2-round convergence + deterministic integrate by stage-integrator). R1 wave (3 file-disjoint read-only packages a1/a2/a3) produced 4"
---

## Review
Analyze stage for line 131-pre-action-structure-review (unattended; 2-round convergence + deterministic integrate by stage-integrator). R1 wave (3 file-disjoint read-only packages a1/a2/a3) produced 41 findings (C0/H2/M22/L17). Independent validation wave sent 2: a1-F001 rejected (severity_after=none; pointer-owned not_evaluated_literal in effective-concurrency.yaml closes the reading), a1-F002 confirmed HIGH. repair-r1 commit d35ab18fd fixed SC-010 failed-test-name baseline (requirements.md L317/L331/L351/L364: baseline-slot full-suite --names-out capture frozen to <spec-dir>/baseline-failed.txt at unedited implement-entry tree; name-level comm -13 difference empty; owner pointers to efficiency-model §2, implement-feature § Test runs, test-execution-efficiency). R2 incremental re-check (touched-loci requirements.md L317/L331/L351/L364 + one-hop neighbors; a2 domain reused digest b0291a6c... 5 files, a3 domain reused digest 4de6101d... 6 files) found C0/H0/M0/L0; a1-F002 fixed; carried a1-F001 rejected and 39 open M/L (a1 18 = 10M+8L, a2 10 = 4M+6L, a3 11 = 8M+3L) all status=open / disposition=deferred (analyze gate blocks only CRITICAL/HIGH; transferred to implement attention). Final gate: R2 new confirmed C/H = 0 and prior confirmed C/H unresolved/partial = 0 -> PASS. Merged report test-evidence/analyze/merged-report.md carries validator boundaries verbatim, convergence trajectory, coverage/feature-linkage/constitution-alignment/metrics, rerun delta and input-quality records; analyze.jsonl kept its 2 verifier-dispatch rows unchanged and appended one E3 stage-status row (not-run-docs-only). Deterministic repair-r1 gates: validate-requirements 0 error/0 warning; pre-analyze-check requirements|plan|tasks decision=pass errors=0; audit-plan-changes touched=[] undeclared=false classification=none; validate-tasks PASS 0/0. Zero CRITICAL constitution conflicts. analyze-integrate touched no spec artifacts (the only artifact change in the analyze stage is repair-r1 commit d35ab18fd); no push.

## Optimization Points
- token-efficiency: analyze findings, residue rows and verdict boundaries were recomputed mechanically from four findings files and two verdicts; a machine-readable analyze findings/residue ledger (id/severity/status/disposition) would remove the integrator re-derivation spend.
- run-determination still receives no session/token/elapsed source args from the stage dispatch payload; all four axes are recorded not_evaluated per engine reading (token_consumption/elapsed source_unavailable; artifact_correctness no_declared_checks; satisfaction pending_next_turn); no numbers fabricated.
- R1 residue count in the dispatch text said 36 while per-domain counts sum to 39 (a1 10M+8L, a2 4M+6L, a3 8M+3L); the residue rule requires enumerating every open M/L finding, so residue counts should be derived mechanically rather than hand-authored in dispatch prompts.
- analyze-r2-reused-domains.json records per-domain digest_sha256 plus file path sets but no per-file sha256, while the dispatch wording implied per-file hashes; the R2 worker measured the 11 per-file sha256 read-only into its findings header without modifying the JSON — record schema and dispatch wording should be aligned.
- a1-F001 was raised HIGH for a supposed class-domain conflict that the validator rejected: the degraded literal not_evaluated is pointer-owned by shared/declarations/facts/effective-concurrency.yaml (L22) and FR-008/FR-017/FR-018/FR-020 already close the reading; detection should follow pointer definitions named in the same file before raising a conflict.
- residue concentrates on underspecified decidable predicates (a1-F003/F004/F006/F009/F010, a2-F002/F003/F004, a3-F004/F010) and clause/task projection drift (a3-F001/F002/F003/F007/F008); since analyze gates only CRITICAL/HIGH, implement should take these 39 deferred items as attention inputs.
