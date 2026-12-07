"""Red-first unit suite — budget authorization sequence (Feature 119, US4 / FR-014…FR-017, FR-022).

Subject: `skills/external/sdd-loop-driver/scripts/audit-test-budget.py` (the sequence
implemented at T023). Fixtures: `tests/fixtures/budget-authorizations/` (T021). Clause
map: `contracts/budget-authorization-sequence.contract.md` C-401…C-410.

The existing ledger suite `tests/unit/test_audit_test_budget.py` stays byte-identical —
every new reading lives here. `loop-state.py` is untouched (its own contract suite).
The additive summary line is the contract's `<count> latest=<seq|implicit|none>` shape.
"""

import json
import re
from pathlib import Path

from script_api import run_engine_in_process

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = (
    REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts"
    / "audit-test-budget.py"
)
FIXTURES = REPO_ROOT / "tests" / "fixtures" / "budget-authorizations"

SLOT_SUMMARY = re.compile(
    r"slots=baseline:(\d+) closure:(\d+) reruns=(\d+) exceptions=(\d+) "
    r"unknown=(\d+)(?: environment_failures=(\d+))?")
STAGE_SUMMARY = re.compile(r"stages=(\d+) complete=(\d+)")
AUTH_SUMMARY = re.compile(r"(?m)^(\d+) latest=(?:(\d+)|(implicit)|(none))$")

STAGES = ("clarify", "plan", "tasks", "checklist", "analyze", "review")


def _stage_status(stage):
    return {
        "stage": stage,
        "row_type": "stage-status",
        "status": "ran",
        "command": "bash scripts/bash/run-tests.sh tests/unit/test_x.py -q",
        "selection_basis": "targeted-set-v1 (a) changed-path coverage",
        "selected_paths": ["tests/unit/test_x.py"],
        "sufficiency": "the selected test covers the changed surface",
        "rc": 0,
        "passed": 1,
        "failed": 0,
        "new_failures": [],
        "baseline": "na",
        "changed_paths": [],
        "evidence_ptr": "logs/stage.log",
    }


def _spec_dir(tmp_path):
    spec = tmp_path / "spec"
    evidence = spec / "test-evidence"
    evidence.mkdir(parents=True)
    for stage in STAGES:
        (evidence / ("%s.jsonl" % stage)).write_text(
            json.dumps(_stage_status(stage)) + "\n", encoding="utf-8")
    return spec


def _run(spine, spec_dir):
    return run_engine_in_process(
        SCRIPT, ["--spine", str(spine), "--spec-dir", str(spec_dir)])


def _run_fixture(name, tmp_path):
    return _run(FIXTURES / name, _spec_dir(tmp_path))


def _auth(completed):
    match = AUTH_SUMMARY.search(completed.stdout)
    assert match, "authorization summary line missing; stdout=%r stderr=%r" % (
        completed.stdout, completed.stderr)
    latest = match.group(2) or match.group(3) or match.group(4)
    return int(match.group(1)), latest


def _row(seq, slot):
    row = {
        "seq": seq,
        "slot": slot,
        "stage": "implement" if slot == "baseline" else "review",
        "purpose": "fixture",
        "trigger": "scheduled",
        "at": "2026-10-20T00:00:00Z",
        "command": "bash scripts/bash/run-tests.sh --names-out names.txt",
        "selection_basis": "full-suite",
        "rc": 0,
        "passed": 10,
        "failed": 0,
        "failed_names_path": "names.txt",
        "baseline_compare": "na",
        "evidence_ptr": "logs/run.log",
        "merge_source": "na",
        "merged_at": "na",
    }
    if slot == "closure":
        row["baseline_compare"] = "comm -13 baseline.txt final.txt -> 0 new failures"
    return row


# --------------------------------------------------------------------------- #
# C-401 / C-402 / C-406: latest grant by strict seq judges the ledger
# --------------------------------------------------------------------------- #

def test_two_grants_are_judged_by_the_latest_grant(tmp_path):
    """The closure row fits only the latest (wider) grant; a pass proves the
    earlier narrower grant was not used for the judgment."""
    completed = _run_fixture("two-grants.md", tmp_path)
    assert completed.returncode == 0, completed.stdout + completed.stderr
    assert _auth(completed) == (2, "2")
    assert SLOT_SUMMARY.search(completed.stdout)
    assert STAGE_SUMMARY.search(completed.stdout)
    assert "status=ok" in completed.stdout


# --------------------------------------------------------------------------- #
# C-403: malformed members are named one by one, never silently dropped
# --------------------------------------------------------------------------- #

def test_malformed_members_are_named_one_by_one(tmp_path):
    completed = _run_fixture("malformed-members.md", tmp_path)
    assert completed.returncode == 1, completed.stdout + completed.stderr
    output = completed.stdout + completed.stderr
    for expected in (
        "authorization seq 1: missing date",
        "authorization seq 2: missing scope",
        "authorization seq 3: empty scope.selection",
        "authorization seq 4: missing slots",
        "authorization seq 5: missing source",
        "authorization seq 6: slot 'overtime' is outside the closed slot set",
        "authorization seq 7: duplicate seq",
        "authorization seq 8: not strictly increasing (after seq 9)",
    ):
        assert expected in output, "unnamed malformed member: %r" % expected
    assert _auth(completed) == (10, "9")


# --------------------------------------------------------------------------- #
# C-404: legacy-only reads as one implicit, non-restrictive grant
# --------------------------------------------------------------------------- #

def test_legacy_only_reads_as_one_implicit_grant_with_the_unchanged_verdict(tmp_path):
    completed = _run_fixture("legacy-only.md", tmp_path)
    assert completed.returncode == 0, completed.stdout + completed.stderr
    slots = SLOT_SUMMARY.search(completed.stdout)
    assert slots, completed.stdout
    assert slots.group(0) == (
        "slots=baseline:1 closure:1 reruns=0 exceptions=0 unknown=0 "
        "environment_failures=0")
    assert STAGE_SUMMARY.search(completed.stdout)
    assert _auth(completed) == (1, "implicit")
    assert "status=ok" in completed.stdout


# --------------------------------------------------------------------------- #
# C-405: coexistence without the legacy marker is named
# --------------------------------------------------------------------------- #

def test_legacy_beside_authorizations_without_the_marker_is_named(tmp_path):
    completed = _run_fixture("coexistence-no-marker.md", tmp_path)
    assert completed.returncode == 1, completed.stdout + completed.stderr
    output = completed.stdout + completed.stderr
    assert "row 1" in output
    assert "test_budget_after_baseline" in output
    assert "legacy" in output and "derived_from_seq" in output


# --------------------------------------------------------------------------- #
# C-406: a ledger row outside the latest grant is named with row and latest seq
# --------------------------------------------------------------------------- #

def test_row_outside_the_latest_grant_is_named_with_row_and_latest_seq(tmp_path):
    completed = _run_fixture("outside-latest-grant.md", tmp_path)
    assert completed.returncode == 1, completed.stdout + completed.stderr
    output = completed.stdout + completed.stderr
    assert "row 2" in output
    assert "'closure'" in output
    assert "latest authorization seq 2" in output
    assert _auth(completed) == (2, "2")


# --------------------------------------------------------------------------- #
# C-407: the summary line is additive; no sequence and no legacy reads `none`
# --------------------------------------------------------------------------- #

def test_no_sequence_and_no_legacy_reads_none(tmp_path):
    spec = _spec_dir(tmp_path)
    spine = tmp_path / "none.md"
    spine.write_text(
        "# Line State Spine\n\n<!-- test-budget:begin -->\n"
        + json.dumps(_row(1, "baseline")) + "\n"
        + json.dumps(_row(2, "closure")) + "\n"
        + "<!-- test-budget:end -->\n",
        encoding="utf-8")
    completed = _run(spine, spec)
    assert completed.returncode == 0, completed.stdout + completed.stderr
    assert _auth(completed) == (0, "none")
    assert SLOT_SUMMARY.search(completed.stdout)
    assert STAGE_SUMMARY.search(completed.stdout)


# --------------------------------------------------------------------------- #
# C-410: exit 2 on input errors is unchanged
# --------------------------------------------------------------------------- #

def test_input_error_exit_2_is_unchanged(tmp_path):
    spec = _spec_dir(tmp_path)
    spine = tmp_path / "no-fence.md"
    spine.write_text("# Spine without a fence\n", encoding="utf-8")
    completed = _run(spine, spec)
    assert completed.returncode == 2, completed.stdout + completed.stderr
    assert "status=error" in completed.stderr