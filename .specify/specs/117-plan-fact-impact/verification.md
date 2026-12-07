# Verification Log — 117-plan-fact-impact

# -- Baseline (recorded once, BEFORE any /speckit.implement work changes the tree) --

baseline_commit=3c66a23db274261895ac49a3c4f48037bda2c5e0
baseline_date=2026-12-07
baseline_branch=117-plan-fact-impact
baseline_scan_total=30
baseline_scan_violations=0
baseline_mirror_drift=0
baseline_eas_members=41

# -- /speckit.implement results --

implementation_date=2026-12-07
post_change_commit=41c1211fe
post_change_scan_total=30
post_change_scan_violations=0
post_change_mirror_drift=0
post_change_eas_members=41

# -- Smoke test record (exactly one per feature) --

smoke_command=env SPECKIT_PYTHON=/usr/local/bin/python3 bash scripts/bash/run-tests.sh tests/contract/test_plan_fact_impact_contract.py tests/fixtures/plan-fact-impact/seeded/tracked/test_feature.py -q
smoke_exit_code=0
smoke_evidence_path=.specify/specs/117-plan-fact-impact/test-evidence/smoke-117.txt
smoke_comparison=.specify/specs/117-plan-fact-impact/test-evidence/sc002-rehearsal.txt

# -- Evidence records (bind every pass claim to archived evidence) --

sample_id=SC-001
evidence_path=.specify/specs/117-plan-fact-impact/test-evidence/us1-green.txt
evidence_sha256=60199e1d1caceb4a8387c8f05245e0f4d4c14e4c6d1d1b49f13bdcf4e1f0f642
verdict=pass

sample_id=SC-002
evidence_path=.specify/specs/117-plan-fact-impact/test-evidence/sc002-rehearsal.txt
evidence_sha256=34848694bca422c4b21c05835833970f11cd3aeae8bf811fd6d3f370b6d74635
verdict=pass

sample_id=SC-003
evidence_path=.specify/specs/117-plan-fact-impact/test-evidence/sc003-four-modules.txt
evidence_sha256=7c718551909b140e7858e6b5375692643b72b0f4019e6477da6f46034f96a489
verdict=pass

sample_id=SC-004
evidence_path=.specify/specs/117-plan-fact-impact/test-evidence/sc004-fixture-judgments.txt
evidence_sha256=71757566821efae53440c8e56c999c9367015e1c8f9101bdd0c7f17dada15094
verdict=pass

sample_id=SC-005
evidence_path=.specify/specs/117-plan-fact-impact/test-evidence/sc005-containment-read.txt
evidence_sha256=1a436bbd0a6ced045e92b00edeaaf86b43fe4d6c5830349890ed7c7385a9bce9
verdict=pass

sample_id=SC-006
evidence_path=.specify/specs/117-plan-fact-impact/test-evidence/us3-green.txt
evidence_sha256=2a6b81061603bc9369f414a4b98d01a36727226f40cb9f65e593d0d92c1cdacf
verdict=pass

# -- Success Criteria evaluation --

SC-001_status=pass
SC-001_value=16 passed rc=0; seeded fixture 3 passed rc=0; 3/3 planted affected hits enumerated, all re-run commands reproduce the enumerated per-path hit sets
SC-001_note=Seeded fixture sweep fully enumerated (test-evidence/us1-green.txt, seeded-fixture.txt, red-t010.txt)

SC-002_status=pass
SC-002_value=3/3 declared re-pins applied in the temp copy; rehearsal 3 passed rc=0; 0 task rows added; 0 unplanned re-pins
SC-002_note=SC-002 rehearsal transcript in test-evidence/sc002-rehearsal.txt; live fixture tree untouched (git status scoped to the fixtures is empty)

SC-003_status=pass
SC-003_value=4 modules / 48 tests passed rc=0; red phases recorded for all four modules
SC-003_note=Template and skill contract modules green (test-evidence/sc003-four-modules.txt); red/green two-phase record in notes/red-first-evidence.md

SC-004_status=pass
SC-004_value=standard and reduced accepted, missing-declaration red, unclaimed-member red, reduced tasks carry no omitted-member row, lifecycle present/none readings correct
SC-004_note=Fixture judgment transcript in test-evidence/sc004-fixture-judgments.txt

SC-005_status=pass
SC-005_value=allowed set 41 (fingerprint e899e9883c503e38b5d1742f8856efb5ed0a738aee385f924279e87f282f4467); changed tracked 27, 0 outside allowed; 0 untracked outside the spec dir; 0 deletions; owner edits pure insertions; scanner diff empty; mirrors zero drift
SC-005_note=Containment verdict in test-evidence/sc005-containment-read.txt; transcript in test-evidence/stability-containment.txt; boundaries in test-evidence/stability-boundaries.txt

SC-006_status=pass
SC-006_value=projection module 9 passed rc=0; with-hits and no-hits fixtures carry two pointer lines; zero member/assertion/count copies; zero-hit fixture writes `no hits`
SC-006_note=Projection green run in test-evidence/us3-green.txt

# -- Joint acceptance (one row per runtime-stack row in requirements.md) --

RS-001_joint_acceptance=pass
RS-002_joint_acceptance=pass
RS-003_joint_acceptance=pass
RS-004_joint_acceptance=pass

# -- Deferred tasks --

deferred_tasks=
deferred_reason_summary=none — no task row was deferred

# -- Free-form notes --

notes=Tests Mode ON: the four structural contract modules were authored red before the template/skill text landed; red and green phases are recorded in notes/red-first-evidence.md. GATE-6 readings: live scanner total 30 (22 destructive / 7 governance_kept / 1 reversible), violations 0, equal to the T001 capture and the plan-time record. GATE-5/9: four mirror pairs byte-identical, no NEW drift; containment subset holds. The only non-feature file touched during the single full-suite baseline (081 smoke evidence rewritten by its own test) was restored to baseline bytes before any implementation commit. post_change_commit names the implementation head; the records commits that follow stay inside the allowed difference set (this spec directory plus the two lifecycle-target files).