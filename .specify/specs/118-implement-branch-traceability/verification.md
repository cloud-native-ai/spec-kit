# Verification Log — 118-implement-branch-traceability

# -- Baseline (recorded once, BEFORE any /speckit.implement work changes the tree) --

baseline_commit=4435bb2e1ddce67b00c6c2b7d4a1dc82b7dc6114
baseline_date=2026-11-30
baseline_branch=118-implement-branch-traceability
baseline_tree_clean=clean

# Entry-baseline capture (T001): recorded before the first task; `git status --porcelain` was
# empty at capture time. This row is the sole reference point for the declared-branch reading
# (A-04 / DM-001 / C-201 / C-301).

baseline_declared_branch_marker_count=0

# -- /speckit.implement results --

implementation_date=2026-11-30
post_change_commit=1027ec4c4

# -- Smoke test record (exactly one per feature) --

smoke_command=python3 scripts/python/declared-branch-check.py derive --baseline 4435bb2e1ddce67b00c6c2b7d4a1dc82b7dc6114 --feature-dir .specify/specs/118-implement-branch-traceability
smoke_exit_code=0
smoke_evidence_path=.specify/specs/118-implement-branch-traceability/test-evidence/t021-self-application-derive.txt
smoke_comparison=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t014-comparable-diff.txt

# -- Evidence records (bind every `pass` claim to archived evidence) --

sample_id=SC-001
evidence_path=.specify/specs/118-implement-branch-traceability/test-evidence/us2-t017-fixture-battery.txt
evidence_sha256=5bd3b1f927c9008903a5be9661e7e5a11ee94fd15e951fec6aa9120ae0d6dbe9
verdict=pass

sample_id=SC-002
evidence_path=.specify/specs/118-implement-branch-traceability/test-evidence/t021-self-application-derive.txt
evidence_sha256=c130c5b98d37425037723deaf43a3353e1692017d3dbc823dab7b36d6ade2bd5
verdict=pass

sample_id=SC-003
evidence_path=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t014-comparable-diff.txt
evidence_sha256=abfac82aee48576d11a261f3d176a7d5966ee24456c6baac71192a6c0077adc8
verdict=pass

sample_id=SC-004
evidence_path=.specify/specs/118-implement-branch-traceability/test-evidence/us2-t017-tests.txt
evidence_sha256=65701006768ee81562b3cd72643b4e6489fb668cc82c7c379520ddbf5cee3681
verdict=pass

sample_id=SC-005
evidence_path=.specify/specs/118-implement-branch-traceability/test-evidence/us3-t019-drill.txt
evidence_sha256=0f6a5f7b6b34682dd3617356bd0eea43fca4ffb88e6d0d19f02b8c429c7341d6
verdict=pass

sample_id=SC-006
evidence_path=.specify/specs/118-implement-branch-traceability/test-evidence/t022-final-comm.txt
evidence_sha256=90ff30853d54e8d614a62c4949480baf3c415ed75105a71883302c793a9f6e9d
verdict=pass

sample_id=SC-007
evidence_path=.specify/specs/118-implement-branch-traceability/test-evidence/us1-t015-slot-captures.txt
evidence_sha256=788194402521c02e0dd74e90a45c5a8204d833731ec25c775282908e75dbea07
verdict=pass

# -- Success Criteria evaluation --

SC-001_status=pass
SC-001_value=unanchored fixture exit=1 untraceable=1 named; anchored fixture exit=0 declared=1 traced=1 untraceable=0
SC-001_note=Seeded red/green pair reproducible through the runner and the fixture battery (test-evidence/us2-t017-fixture-battery.txt).

SC-002_status=pass
SC-002_value=declared=89 traced=89 untraceable=0 (self-application derive exit 0; counts consistent)
SC-002_note=The reading below is landed from this run's own derive (test-evidence/t021-self-application-derive.txt).

SC-003_status=pass
SC-003_value=two same-tree derives: comparable projections byte-identical except generated_at
SC-003_note=Inventories archived as us1-t014-inventory-a.json / -b.json; comparison us1-t014-comparable-diff.txt.

SC-004_status=pass
SC-004_value=untraceable rows named id@path:line (reason[, anchors: …]); silent absorption = 0
SC-004_note=Named-escalation test leg and the dangling/fixture battery (test-evidence/us2-t017-*).

SC-005_status=pass
SC-005_value=changed-path set equals the five-item allowed set; edited sources additive-only inside declared regions; marker-deletion drill red then green
SC-005_note=Containment proofs us3-t018-* and the drill us3-t019-drill.txt (five requirements of the closed-set claim).

SC-006_status=pass
SC-006_value=LC_ALL=C comm -13 baseline current: 0 new failure names (225 baseline / 223 current)
SC-006_note=Declared GATE-1 form; two baseline names recovered, none added (test-evidence/t022-final-comm.txt).

SC-007_status=pass
SC-007_value=reading marker exactly once in the owner skill; 3/3 mirror pairs byte-identical; sync-mirrors --check exit 0
SC-007_note=Single-owner and mirror-parity captures (test-evidence/us1-t015-slot-captures.txt, t022-mirror-check.txt).

# -- Declared-branch traceability reading --

declared_branch_counts=declared=89 traced=89 untraceable=0
declared_branch_untraceable=none
declared_branch_inventory=.specify/specs/118-implement-branch-traceability/test-evidence/declared-branches.json

# -- Joint acceptance (one row per `in-scope` runtime-stack row in requirements.md) --

RS-002_joint_acceptance=pass
RS-003_joint_acceptance=pass
RS-004_joint_acceptance=pass

# -- Deferred tasks (mirrors `[~]` rows in tasks.md) --

deferred_tasks=
deferred_reason_summary=none

# -- Free-form notes --

notes=T022 final QC: validate-tasks PASS 0/0 and validate-requirements ok 0/0 (test-evidence/t022-validators.txt); full-tier run captured at test-evidence/t022-full-tier-run.txt; run-1 status-digest flake attributed to a wall-clock race (test-evidence/t022-flaky-attribution.txt).