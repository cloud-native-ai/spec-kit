---
id: "20261224T093909Z-skill-sdd-loop-driver"
unit_id: "skill:sdd-loop-driver"
unit_type: "skill"
run_id: "r20261224T025726Z-138a"
scope: "local"
probe: "skill-sdd-loop-driver-cli-profile"
kind: "internal"
slice: "skills"
feature: "138-agent-support-rebalance"
feature_id: "138"
partial: false
created: "2026-12-24T09:39:09Z"
summary: "pass"
---

## Review
pass

## Optimization Points
- watch-target.sh default --deadline-grace 120 stretches window_end to deadline+grace even with explicit --deadline-epoch; drivers must pass --deadline-grace 0 (138 review windows w67-w75).
- stage-runner.sh resolves relative prompt path after cd $PROJECT_DIR; relative prompt exits 1; driver must pass absolute prompt path.
- analyze record-03 produced duplicate/overlapping findings (a2-01 duplicate of round-02 I-04; a1-06 overlapping fixed I-06), requiring driver adjudication; analyze merge needs deterministic dedup/overlap guard.
- closure full parallel suite exhibits environment/test-order flakes: age_seconds cross-second race in status_digest C43, mid-scan .pytest_cache creation, transient templates/sync-only-probe.md fixture; closure gate needs isolation attribution protocol (137 precedent) or serial.
- pre-existing baseline includes 2 closure_hard_gate failures due hardcoded SPEC=115 guard (test_u4_additive_readings_present / test_in_set_structural_invariants); parameterize guard.
- review round 1 found manifest legacy cleanup/migrate path traversal (blocking) in new feature code; code-review gate functioned; review round 2 needed repair loop (template hash INSTRUCTIONS_HASHES second-order stale pin).
- instructions-template shipped-surface neutrality test forbids specify_cli token; template wording fix changed template hash and required updating test_path_time_positioning_wiring INSTRUCTIONS_HASHES; closure-repair also missed 4 stale old-feature pins (mieb_owner/pin_audit_owner/skill_delegation_owner_contract/structure_review_owner) + 1 stale --ai claude test; Fact Impact Sweep missed cross-feature hash pins.
- review process P1 x6 / P2 x8 framework friction: implement.jsonl lacks verifier-dispatch rows; .qoder agents model: auto dispatch failures (fallback general-purpose); branch without worktree_path false DEAD; 47 open analyze M/L findings no disposition carrier; create-requirements fixed numbering/branch check; spine timestamps vs commit chronology.
- U6 local merge into master: main repo has 469 pre-existing dirty items overlapping 44 branch paths (19 deleted on branch); git push to checked-out master refused; used ref-only fast-forward via update-ref preserving main worktree files; documented deviation.
- efficiency review (user request): past efficiency specs (075 fast-lane opt-in unused, 126 analyze persistence adds record cost, 127 checklist 50 CHK, 130 MIEB 0 refs, 131 pre-action 0 refs, 133 check-spine recover unused, 136 directions largely unenforced, 117 FIS missed INSTRUCTIONS_HASHES) largely unwired/default-off/unmeasured; 138 line ~7h with 46 qodercli launches; root SDD process/efficiency repair recommended.
