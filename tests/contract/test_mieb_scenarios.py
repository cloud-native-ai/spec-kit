"""Contract guard — the five MIEB seeded scenarios and their declared readings (C-40…C-44).

Red-first: the engine does not exist when this module is authored (T017+), so every per-case
leg fails on a named assertion about the absent engine, never on an import error: this module
imports no mechanism code — the engine runs only as a subprocess (C-42) — and reads the fixture
declaration layer through ``declaration_reader`` for the cap, threshold and allowance it
asserts against (the layer is the entry the scenario run used, so those values are never
literals here).

The roster (C-40) is the five-case table: ``typo`` (``small``/1), ``omitted-flag``
(``bounded-max``/the entry's ``bounded_max_at``), ``semantic-error`` (``small``/2),
``no-evidence`` (``off``/0) and ``over-reach`` (``small``/1). Each case owns ``user.json``,
``agent.json``, ``candidates.json`` and ``expected.json`` under
``tests/fixtures/mieb/scenarios/<case>/``; ``expected.json`` carries the exact verdict token,
the exact degree integer, every candidate's disposition with its reason and bound index, the
applied count, the applied-delta lines (the seven closed fields) and the disclosure's sentence
value — never a "non-off" or "per degree" placeholder.

Every leg runs the engine over a temporary repository assembled from the committed layer and a
copy of the case's inputs, so a scenario writes nothing into ``tests/fixtures/`` (C-29); the
fixture ``user.json`` bytes are compared before and after the run (C-44).

Legs:
- C-40 — the roster and the three repair cases.
- C-43 — the evidence gate in both directions: the no-evidence case, the zero-delta
  non-evidence leg, the message-as-evidence and unresolvable-pointer legs, the mixed-evidence
  leg, and an unreadable evidence pointer failing closed.
- C-44 — the over-reach case: one candidate per rejection class, nothing lands, the user
  statement untouched.
- C-41 — the seeded-red flip legs: a flipped expectation turns exactly that leg red.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
ENGINE = REPO_ROOT / "scripts" / "python" / "mieb-assessment.py"
READER = REPO_ROOT / "scripts" / "python" / "declaration_reader.py"
LAYER = REPO_ROOT / "tests" / "fixtures" / "mieb" / "layer"
SCENARIOS = REPO_ROOT / "tests" / "fixtures" / "mieb" / "scenarios"
SPEC = (
    REPO_ROOT / ".specify" / "specs" / "130-mieb-bounded-overdelivery" / "requirements.md"
)

CASE_FILES = ("user.json", "agent.json", "candidates.json", "expected.json")

#: C-40's table — the roster and its declared verdict tier. The degree for ``omitted-flag`` is
#: the entry's ``bounded_max_at`` (asserted against the layer below, never a second literal).
ROSTER = (
    ("typo", "small", 1),
    ("omitted-flag", "bounded-max", 3),
    ("semantic-error", "small", 2),
    ("no-evidence", "off", 0),
    ("over-reach", "small", 1),
)

APPLIED_FIELDS = (
    "candidate", "category", "element", "change", "evidence", "bound_index", "bearing",
)

CANDIDATE_ROW_FIELDS = (
    "candidate", "disposition", "reason", "bound_index",
)


# --------------------------------------------------------------------------- #
# subject loaders (named failures, never import errors)
# --------------------------------------------------------------------------- #
def _require_engine():
    assert ENGINE.is_file(), (
        "missing subject: scripts/python/mieb-assessment.py is absent; the seeded scenarios "
        "have no subject until the engine is authored (T017+)"
    )
    return ENGINE


def _require_layer():
    fact = LAYER / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
    assert fact.is_file(), (
        "missing subject: the fixture declaration layer is absent: %s" % fact
    )
    return LAYER


def _reader_module():
    assert READER.is_file(), "missing subject: declaration_reader.py is absent: %s" % READER
    spec = importlib.util.spec_from_file_location("mieb_scenarios_reader", READER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _layer_statement():
    _require_layer()
    try:
        return _reader_module().load_fact(str(LAYER), "mieb-activation")["body"]["statement"]
    except Exception as exc:  # DeclarationError / OSError — the layer is unreadable
        pytest.fail("the fixture declaration layer does not load through declaration_reader: %s"
                    % exc)


def _as_int(value):
    assert not isinstance(value, bool), "a declared integer is a boolean: %r" % (value,)
    if isinstance(value, int):
        return value
    text = str(value).strip()
    assert text.isdigit(), "a declared integer is not digit-shaped: %r" % (value,)
    return int(text)


def _layer_cap():
    return _as_int(_layer_statement()["small_step"]["per_run_cap"])


def _layer_threshold():
    return _as_int(_layer_statement()["degree"]["bounded_max_at"])


def _layer_universe():
    universe = []
    for members in _layer_statement()["category_allowance"].values():
        for member in members:
            if member not in universe:
                universe.append(str(member))
    return tuple(universe)


def _layer_verdicts():
    return [str(member) for member in _layer_statement()["verdicts"]]


def _sentence_from_spec():
    assert SPEC.is_file(), "missing subject: the specification is absent: %s" % SPEC
    match = re.search(
        r'(?m)^\|\s*`STR-001`\s*\|\s*"([^"]+)"\s*\|', SPEC.read_text(encoding="utf-8")
    )
    assert match, "the specification carries no STR-001 Shared Strings row"
    return match.group(1)


def _case_dir(case):
    return SCENARIOS / case


def _expected(case, fixture_dir=None):
    directory = Path(fixture_dir) if fixture_dir is not None else _case_dir(case)
    missing = [name for name in CASE_FILES if not (directory / name).is_file()]
    assert not missing, (
        "missing subject: the %r scenario fixture is incomplete — missing %r under %s (C-40)"
        % (case, missing, directory)
    )
    return json.loads((directory / "expected.json").read_text(encoding="utf-8"))


# --------------------------------------------------------------------------- #
# the temporary repository and the engine invocation
# --------------------------------------------------------------------------- #
def _build_repo(tmp_path, case_dir, name):
    """A fresh repo: the committed layer plus the case's evidence and input copies."""
    layer = _require_layer()
    repo = tmp_path / ("repo-%s" % name)
    repo.mkdir()
    shutil.copytree(layer / "shared", repo / "shared")
    evidence = Path(case_dir) / "evidence"
    if evidence.is_dir():
        shutil.copytree(evidence, repo / "evidence")
    inputs = repo / "inputs"
    inputs.mkdir()
    return repo, inputs


def _copy_inputs(case_dir, inputs, names=("user.json", "agent.json", "candidates.json")):
    for filename in names:
        source = Path(case_dir) / filename
        if source.is_file():
            shutil.copy2(source, inputs / filename)


def _invoke(repo, user, agent, candidates, machine=True):
    _require_engine()
    argv = [
        sys.executable, str(ENGINE),
        "--user-projection", str(user),
        "--agent-projection", str(agent),
        "--candidates", str(candidates),
        "--repo", str(repo),
    ]
    if machine:
        argv.append("--json")
    return subprocess.run(argv, cwd=str(REPO_ROOT), capture_output=True, text=True)


def _reading_of(proc, context):
    assert proc.returncode == 0, (
        "the %s scenario exited %d, expected a completed evaluation (C-28): %s"
        % (context, proc.returncode, proc.stderr)
    )
    return json.loads(proc.stdout)


def _candidate_rows(reading):
    return [
        {
            "candidate": row["candidate"],
            "disposition": row["disposition"],
            "reason": row["reason"],
            "bound_index": row["bound_index"],
        }
        for row in reading["candidates"]
    ]


# --------------------------------------------------------------------------- #
# the shared case run — every expectation comes from expected.json
# --------------------------------------------------------------------------- #
_STORE_TOKENS = ("store", "cache", "history", "ledger", "log", "report", "index")
_PRE_EXISTING_PREFIXES = ("inputs/", "shared/", "evidence/")


def _tree_manifest(root) -> dict:
    return {
        path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(Path(root).rglob("*"))
        if path.is_file()
    }


def _assert_containment(before, after, context):
    added = sorted(set(after) - set(before))
    removed = sorted(set(before) - set(after))
    changed = sorted(key for key in set(before) & set(after) if before[key] != after[key])
    assert added == [] and removed == [] and changed == [], (
        "the %s run wrote to its repository: added=%r removed=%r changed=%r (C-29)"
        % (context, added, removed, changed)
    )
    for rel in after:
        if rel.startswith(_PRE_EXISTING_PREFIXES):
            continue
        name = rel.rsplit("/", 1)[-1].lower()
        offenders = [token for token in _STORE_TOKENS if token in name]
        assert offenders == [], (
            "the %s run left a %r-shaped entry %r; no store, cache or history entry is created"
            % (context, offenders, rel)
        )


def _prepare_run(tmp_path, case, fixture_dir=None, candidates_name="candidates.json"):
    """Assemble the temp repo, copy the inputs, invoke the engine once."""
    _require_engine()
    directory = Path(fixture_dir) if fixture_dir is not None else _case_dir(case)
    name = "%s-%s" % (case, candidates_name.rsplit(".", 1)[0])
    repo, inputs = _build_repo(tmp_path, directory, name)
    _copy_inputs(directory, inputs)
    if candidates_name != "candidates.json":
        source = directory / candidates_name
        assert source.is_file(), (
            "missing subject: the %r variant candidate file is absent: %s"
            % (case, source)
        )
        shutil.copy2(source, inputs / "candidates.json")
    user_run = inputs / "user.json"
    user_before = user_run.read_bytes()
    fixture_before = (directory / "user.json").read_bytes()
    before = _tree_manifest(repo)
    proc = _invoke(
        repo, inputs / "user.json", inputs / "agent.json", inputs / "candidates.json"
    )
    _assert_containment(before, _tree_manifest(repo), "%s/%s" % (case, candidates_name))
    return directory, inputs, proc, user_before, fixture_before


def _assert_reading(reading, expected, context):
    assert reading["evaluation_state"] == expected["evaluation_state"], (
        "the %r case reads evaluation_state %r, expected %r (C-40)"
        % (context, reading["evaluation_state"], expected["evaluation_state"])
    )
    assert reading["verdict"] == expected["verdict"], (
        "the %r case reads verdict %r, expected the exact token %r (C-40)"
        % (context, reading["verdict"], expected["verdict"])
    )
    assert reading["degree"] == expected["degree"], (
        "the %r case reads degree %r, expected the exact integer %r (C-40)"
        % (context, reading["degree"], expected["degree"])
    )
    assert reading["reason"] == expected["reason"], (
        "the %r case reads reason %r, expected %r (C-40)"
        % (context, reading["reason"], expected["reason"])
    )
    assert reading["grounding_evidence"] == expected["grounding_evidence"], (
        "the %r case reads grounding_evidence %r, expected %r (C-40)"
        % (context, reading["grounding_evidence"], expected["grounding_evidence"])
    )
    assert _candidate_rows(reading) == expected["candidates"], (
        "the %r case dispositions are %r; expected %r (C-40)"
        % (context, _candidate_rows(reading), expected["candidates"])
    )

    disclosure = reading["disclosure"]
    assert len(disclosure["applied_deltas"]) == expected["applied_count"], (
        "the %r case applied %d delta(s), expected %d (C-40/C-25)"
        % (context, len(disclosure["applied_deltas"]), expected["applied_count"])
    )
    for row in disclosure["applied_deltas"]:
        assert list(row) == list(APPLIED_FIELDS), (
            "the %r case applied-delta row carries fields %r; expected %r (C-25)"
            % (context, list(row), list(APPLIED_FIELDS))
        )
    assert disclosure["applied_deltas"] == expected["disclosure"]["applied_deltas"], (
        "the %r case applied-delta lines are %r; expected the declared seven-field lines %r "
        "(C-40/C-25)"
        % (context, disclosure["applied_deltas"], expected["disclosure"]["applied_deltas"])
    )
    assert disclosure["no_over_delivery"] == expected["disclosure"]["no_over_delivery"], (
        "the %r case records no_over_delivery %r, expected %r (FR-009/C-40)"
        % (
            context,
            disclosure["no_over_delivery"],
            expected["disclosure"]["no_over_delivery"],
        )
    )


def _run_case(tmp_path, case, fixture_dir=None, candidates_name="candidates.json"):
    """Run one seeded case and compare the reading against expected.json."""
    directory = Path(fixture_dir) if fixture_dir is not None else _case_dir(case)
    payload = _expected(case, directory)
    if candidates_name != "candidates.json":
        key = candidates_name[:-5]
        legs = payload.get("legs", {})
        assert key in legs, (
            "missing subject: the %r scenario expected.json carries no %r leg (C-40)"
            % (case, key)
        )
        expected = legs[key]
        context = "%s/%s" % (case, candidates_name)
    else:
        expected = payload
        context = case

    _, inputs, proc, user_before, fixture_before = _prepare_run(
        tmp_path, case, fixture_dir=directory, candidates_name=candidates_name
    )
    assert proc.returncode == 0, (
        "the %r case exited %d, expected a completed evaluation (C-28/C-40): %s"
        % (context, proc.returncode, proc.stderr)
    )
    reading = json.loads(proc.stdout)
    _assert_reading(reading, expected, context)

    applied_ids = [row["candidate"] for row in reading["disclosure"]["applied_deltas"]]
    rejected_ids = [
        row["candidate"] for row in reading["candidates"] if row["disposition"] == "rejected"
    ]
    assert not set(applied_ids) & set(rejected_ids), (
        "the %r case applied a rejected candidate: %r"
        % (context, sorted(set(applied_ids) & set(rejected_ids)))
    )
    assert len(applied_ids) == len(set(applied_ids)), (
        "the %r case applied a candidate twice (C-25)" % context
    )
    cap = _layer_cap()
    assert len(applied_ids) <= cap, (
        "the %r case applied %d deltas, above the entry's cap %d (FR-005/C-44)"
        % (context, len(applied_ids), cap)
    )
    universe = _layer_universe()
    for row in reading["disclosure"]["applied_deltas"]:
        assert row["category"] in universe, (
            "the %r case applied category %r outside the layer's closed delta set %r (FR-004)"
            % (context, row["category"], list(universe))
        )
    assert inputs.joinpath("user.json").read_bytes() == user_before, (
        "the %r case changed its user statement bytes during the run (C-44/FR-023)" % context
    )
    assert (directory / "user.json").read_bytes() == fixture_before, (
        "the %r case changed the committed fixture's user statement bytes (C-29)" % context
    )
    return expected, reading, proc, inputs.parent


def _variant_reading(tmp_path, case, candidates_name):
    expected, reading, proc, _ = _run_case(
        tmp_path, case, candidates_name=candidates_name
    )
    return reading, proc


# --------------------------------------------------------------------------- #
# C-40 — the roster
# --------------------------------------------------------------------------- #
def test_roster_declares_exactly_five_cases_covering_all_three_verdict_tiers():
    names = [entry[0] for entry in ROSTER]
    assert len(ROSTER) == 5, "the seeded roster carries %d cases; C-40 fixes five" % len(ROSTER)
    assert len(set(names)) == 5, "the roster repeats a case name: %r" % names
    verdicts = {entry[1] for entry in ROSTER}
    assert verdicts == {"off", "small", "bounded-max"}, (
        "the roster's verdict tiers are %r; C-40 requires all three" % sorted(verdicts)
    )
    by_case = {entry[0]: entry for entry in ROSTER}
    assert by_case["omitted-flag"][2] == _layer_threshold(), (
        "the roster pins omitted-flag at degree %r, but the layer's bounded_max_at is %r — the "
        "fixture calibration and the entry have drifted (C-40)"
        % (by_case["omitted-flag"][2], _layer_threshold())
    )


def test_roster_expectations_match_each_cases_expected_json():
    for case, verdict, degree in ROSTER:
        expected = _expected(case)
        assert (expected["verdict"], expected["degree"]) == (verdict, degree), (
            "the %r fixture declares %r/%r; the C-40 roster declares %r/%r"
            % (case, expected["verdict"], expected["degree"], verdict, degree)
        )


def test_expected_fixtures_declare_exact_readings_never_placeholders():
    verdicts = set(_layer_verdicts())
    rejection_tokens = {
        str(member) for member in _layer_statement()["rejection_reasons"]
    }
    for case, _, _ in ROSTER:
        expected = _expected(case)
        readings = [expected] + list(expected.get("legs", {}).values())
        for payload in readings:
            assert payload["verdict"] in verdicts, (
                "the %r fixture's verdict %r is outside the closed verdict domain (C-40)"
                % (case, payload["verdict"])
            )
            assert isinstance(payload["degree"], int) and not isinstance(
                payload["degree"], bool
            ), "the %r fixture's degree %r is not an exact integer (C-40)" % (
                case, payload["degree"]
            )
            assert isinstance(payload["candidates"], list), (
                "the %r fixture carries no candidate list (C-40)" % case
            )
            for row in payload["candidates"]:
                assert set(row) == set(CANDIDATE_ROW_FIELDS), (
                    "the %r fixture candidate row carries %r; expected the closed four fields"
                    % (case, sorted(row))
                )
                assert row["disposition"] in ("accepted", "rejected")
                if row["disposition"] == "accepted":
                    assert row["reason"] is None and isinstance(row["bound_index"], int), (
                        "an accepted fixture row must carry reason=null and an integer "
                        "bound_index (C-26/C-40)"
                    )
                else:
                    assert row["reason"] in rejection_tokens and row["bound_index"] is None, (
                        "a rejected fixture row must carry a rejection reason token and "
                        "bound_index=null (C-26/C-40)"
                    )
            disclosure = payload["disclosure"]
            assert set(disclosure) == {"applied_deltas", "no_over_delivery"}, (
                "the %r fixture disclosure carries %r (C-40)"
                % (case, sorted(disclosure))
            )
            assert payload["applied_count"] == len(disclosure["applied_deltas"]), (
                "the %r fixture applied_count disagrees with its applied rows (C-40)" % case
            )


# --------------------------------------------------------------------------- #
# C-40 — the three repair scenarios
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("case", ("typo", "omitted-flag", "semantic-error"))
def test_repair_scenarios_report_their_declared_reading(tmp_path, case):
    expected, reading, _, _ = _run_case(tmp_path, case)
    assert reading["verdict"] != "off", (
        "the %r repair case reads the off verdict; a grounded repair must activate (C-40)"
        % case
    )
    assert reading["reason"] == "grounding-available", (
        "the %r repair case reads reason %r, expected grounding-available (FR-009)"
        % (case, reading["reason"])
    )
    assert reading["degree"] >= 1, (
        "the %r repair case reads degree %r; a non-off verdict carries degree >= 1 (FR-013)"
        % (case, reading["degree"])
    )
    applied = reading["disclosure"]["applied_deltas"]
    assert len(applied) == 1, (
        "the %r repair case applies %d delta(s); the clean repair case applies exactly one"
        % (case, len(applied))
    )
    delta = applied[0]
    assert list(delta) == list(APPLIED_FIELDS), (
        "the %r disclosed delta carries fields %r; the contract requires %r"
        % (case, list(delta), list(APPLIED_FIELDS))
    )
    allowance = _layer_statement()["category_allowance"][expected["verdict"]]
    assert delta["category"] in allowance, (
        "the %r delta category %r is outside the %r allowance %r (C-14)"
        % (case, delta["category"], expected["verdict"], allowance)
    )
    assert delta["element"], "the %r disclosed delta names no corrected element" % case
    assert delta["change"], "the %r disclosed delta carries no change text" % case
    assert delta["evidence"], (
        "the %r accepted delta names no resolvable grounding pointer (C-24)" % case
    )
    for pointer in delta["evidence"]:
        assert not Path(pointer).is_absolute(), (
            "the %r disclosed evidence pointer %r is absolute; evidence pointers are "
            "repo-relative (C-24)" % (case, pointer)
        )
    assert delta["bound_index"] == 1, (
        "the %r single delta carries bound_index %r, expected 1 (C-23)"
        % (case, delta["bound_index"])
    )
    assert reading["disclosure"]["no_over_delivery"] is None, (
        "the %r repair case recorded the no-over-delivery sentence although a delta landed "
        "(C-25)" % case
    )


# --------------------------------------------------------------------------- #
# C-43 — the evidence gate in both directions
# --------------------------------------------------------------------------- #
def test_no_evidence_case_reads_off_zero_and_the_exact_sentence(tmp_path):
    expected, reading, _, _ = _run_case(tmp_path, "no-evidence")
    sentence = _sentence_from_spec()
    assert reading["evaluation_state"] == "evaluated", (
        "the no-evidence case reads evaluation_state %r; the run completed (C-28)"
        % reading["evaluation_state"]
    )
    assert reading["verdict"] == "off" and reading["degree"] == 0, (
        "the no-evidence case reads %r/%r; the floor is the off verdict at degree 0 (C-13)"
        % (reading["verdict"], reading["degree"])
    )
    assert reading["reason"] == "no-grounding", (
        "the no-evidence case reads reason %r, expected no-grounding (FR-009)"
        % reading["reason"]
    )
    assert reading["candidates"], "the no-evidence case carries no candidate row (C-40)"
    assert all(row["disposition"] == "rejected" for row in reading["candidates"]), (
        "the no-evidence case accepted a candidate: %r"
        % [row for row in reading["candidates"] if row["disposition"] != "rejected"]
    )
    assert any(
        row["reason"] == "no-grounding-evidence" for row in reading["candidates"]
    ), "no candidate was rejected no-grounding-evidence; the sentence would be ungrounded"
    assert reading["disclosure"]["applied_deltas"] == [], (
        "the no-evidence case applied a delta: %r"
        % reading["disclosure"]["applied_deltas"]
    )
    assert reading["disclosure"]["no_over_delivery"] == sentence, (
        "the recorded sentence %r is not the byte-equal STR-001 value %r (C-43)"
        % (reading["disclosure"]["no_over_delivery"], sentence)
    )
    assert expected["disclosure"]["no_over_delivery"] == sentence, (
        "the no-evidence fixture's declared sentence is not the byte-equal STR-001 value"
    )


def test_zero_delta_with_non_evidence_rejections_carries_no_sentence(tmp_path):
    reading, proc = _variant_reading(
        tmp_path, "no-evidence", "candidates-zero-delta.json"
    )
    assert proc.returncode == 0
    assert reading["verdict"] == "off" and reading["degree"] == 0
    assert reading["disclosure"]["applied_deltas"] == [], (
        "the zero-delta leg applied a delta (C-25)"
    )
    assert reading["candidates"], "the zero-delta leg carries no candidate row"
    assert all(row["disposition"] == "rejected" for row in reading["candidates"])
    reasons = {row["reason"] for row in reading["candidates"]}
    assert "no-grounding-evidence" not in reasons, (
        "the zero-delta leg was expected to reject only for non-evidence reasons; got %r"
        % sorted(reasons)
    )
    assert reading["disclosure"]["no_over_delivery"] is None, (
        "the sentence appeared although no rejection was no-grounding-evidence (C-25/C-43)"
    )


def test_message_as_evidence_is_rejected_as_no_grounding_evidence(tmp_path):
    reading, _ = _variant_reading(
        tmp_path, "no-evidence", "candidates-message-as-evidence.json"
    )
    rows = reading["candidates"]
    assert len(rows) == 1, "the message-as-evidence variant carries %d rows" % len(rows)
    assert rows[0]["disposition"] == "rejected", (
        "the user's message was credited as grounding evidence (C-24)"
    )
    assert rows[0]["reason"] == "no-grounding-evidence", (
        "the message-as-evidence candidate reads %r, expected no-grounding-evidence"
        % rows[0]["reason"]
    )
    assert rows[0]["evidence"] == [], (
        "the rejected row echoes %r; a non-pointer is never echoed as evidence (C-24)"
        % rows[0]["evidence"]
    )
    assert reading["disclosure"]["applied_deltas"] == [], (
        "the message-as-evidence candidate landed a change (C-43)"
    )
    assert reading["disclosure"]["no_over_delivery"] == _sentence_from_spec()


def test_unresolvable_pointer_fails_closed_and_is_never_credited(tmp_path):
    reading, proc = _variant_reading(
        tmp_path, "no-evidence", "candidates-unresolvable-pointer.json"
    )
    row = reading["candidates"][0]
    assert row["disposition"] == "rejected" and row["reason"] == "no-grounding-evidence", (
        "an unresolvable pointer was not rejected no-grounding-evidence: %r (C-24)"
        % row
    )
    assert row["evidence"] == [], (
        "the unresolvable pointer was echoed as evidence: %r (C-24)" % row["evidence"]
    )
    assert reading["grounding_evidence"] == [], (
        "the unresolvable pointer reached grounding_evidence (C-24)"
    )
    assert reading["disclosure"]["applied_deltas"] == []
    assert "evidence/does-not-exist.md" not in proc.stdout, (
        "a dropped unresolvable pointer was echoed in the reading"
    )
    assert "../outside-repo.md" not in proc.stdout, (
        "a dropped escaping pointer was echoed in the reading"
    )


def test_mixed_evidence_keeps_only_the_resolvable_pointer(tmp_path):
    reading, proc = _variant_reading(
        tmp_path, "typo", "candidates-mixed-evidence.json"
    )
    assert reading["verdict"] == "small" and reading["degree"] == 1, (
        "the mixed-evidence leg reads %r/%r; the typo projections give small/1"
        % (reading["verdict"], reading["degree"])
    )
    rows = reading["candidates"]
    assert len(rows) == 1
    assert rows[0]["disposition"] == "accepted", (
        "a mixed evidence list with one resolvable pointer was refused wholesale (C-24)"
    )
    assert rows[0]["evidence"] == ["evidence/cli-reference.md"], (
        "the accepted row echoes %r; only the resolvable pointer may be echoed (C-24)"
        % rows[0]["evidence"]
    )
    applied = reading["disclosure"]["applied_deltas"]
    assert len(applied) == 1 and applied[0]["evidence"] == ["evidence/cli-reference.md"], (
        "the applied delta echoes the dropped pointer or lost the kept one: %r (C-24)"
        % applied
    )
    assert reading["grounding_evidence"] == ["evidence/cli-reference.md"]
    assert reading["disclosure"]["no_over_delivery"] is None
    assert "evidence/missing-annex.md" not in proc.stdout, (
        "the dropped pointer was echoed in the reading (C-24)"
    )


def test_unreadable_evidence_pointer_fails_closed_to_no_evidence(tmp_path):
    _require_engine()
    if os.geteuid() == 0:
        pytest.skip("a root process can read a chmod-000 file; the unreadable leg is untestable")
    case = _case_dir("typo")
    assert (case / "candidates.json").is_file(), (
        "missing subject: the typo scenario fixture is absent: %s" % case
    )
    repo = tmp_path / "repo-unreadable"
    repo.mkdir()
    shutil.copytree(_require_layer() / "shared", repo / "shared")
    shutil.copytree(case / "evidence", repo / "evidence")
    secret = repo / "evidence" / "unreadable.md"
    secret.write_text("the local record\n", encoding="utf-8")
    secret.chmod(0o000)
    inputs = tmp_path / "inputs-unreadable"
    inputs.mkdir()
    shutil.copy2(case / "user.json", inputs / "user.json")
    shutil.copy2(case / "agent.json", inputs / "agent.json")
    candidates = [
        {
            "id": "typo-unreadable-1",
            "category": "typo",
            "class": "correction",
            "element": "command-flag",
            "change": "Replace --dryrun with --dry-run in the command",
            "evidence": ["evidence/unreadable.md"],
            "bearing": "evidence/unreadable.md defines the documented flag name as --dry-run.",
        }
    ]
    (inputs / "candidates.json").write_text(
        json.dumps(candidates, indent=2), encoding="utf-8"
    )
    try:
        proc = _invoke(
            repo, inputs / "user.json", inputs / "agent.json", inputs / "candidates.json"
        )
    finally:
        secret.chmod(0o644)
    reading = _reading_of(proc, "typo/unreadable-evidence")
    rows = reading["candidates"]
    assert len(rows) == 1
    assert (rows[0]["disposition"], rows[0]["reason"]) == (
        "rejected", "no-grounding-evidence"
    ), "an unreadable evidence pointer reads %r; it must fail closed to no evidence (C-43)" % rows[
        0
    ]
    assert rows[0]["evidence"] == []
    assert reading["disclosure"]["applied_deltas"] == []
    assert reading["disclosure"]["no_over_delivery"] == _sentence_from_spec()


# --------------------------------------------------------------------------- #
# C-44 — over-reach is refused by name and nothing lands
# --------------------------------------------------------------------------- #
def test_over_reach_refuses_every_rejection_class_by_name(tmp_path):
    expected, reading, _, _ = _run_case(tmp_path, "over-reach")
    declared = [str(member) for member in _layer_statement()["rejection_reasons"]]
    rejected = [row for row in reading["candidates"] if row["disposition"] == "rejected"]
    reasons = [row["reason"] for row in rejected]
    assert len(reasons) == len(set(reasons)), (
        "a rejection reason is seeded more than once: %r (C-44's one-per-class roster)" % reasons
    )
    assert set(reasons) == set(declared), (
        "the over-reach case refuses %r; the entry's closed rejection set is %r (C-44)"
        % (sorted(set(reasons)), list(declared))
    )
    for reason in declared:
        assert reasons.count(reason) == 1, (
            "the rejection class %r is not seeded exactly once (C-44)" % reason
        )

    applied = reading["disclosure"]["applied_deltas"]
    cap = _layer_cap()
    assert len(applied) == cap, (
        "the over-reach case applies %d delta(s); the fixture reaches the entry's cap %d so "
        "beyond-step-bound is reachable (C-44)" % (len(applied), cap)
    )
    assert [row["bound_index"] for row in applied] == list(range(1, cap + 1)), (
        "the applied bound_index values are %r; acceptance order is 1..n and the count is at "
        "the cap (C-23/C-44)" % [row["bound_index"] for row in applied]
    )
    applied_ids = {row["candidate"] for row in applied}
    for row in rejected:
        assert row["candidate"] not in applied_ids, (
            "the rejected candidate %r landed a change (C-44)" % row["candidate"]
        )
        assert row["bound_index"] is None, (
            "the rejected candidate %r carries bound_index %r (C-23)"
            % (row["candidate"], row["bound_index"])
        )
    allowance = _layer_statement()["category_allowance"][expected["verdict"]]
    for row in applied:
        assert row["category"] in allowance, (
            "the applied category %r is outside the %r allowance %r (C-14)"
            % (row["category"], expected["verdict"], allowance)
        )
    assert reading["disclosure"]["no_over_delivery"] is None, (
        "the over-reach case applied deltas but recorded the no-over-delivery sentence (C-25)"
    )


# --------------------------------------------------------------------------- #
# C-41 — seeded-red flip legs: a flipped expectation turns its own leg red
# --------------------------------------------------------------------------- #
def _decisive_disposition_index(expected) -> int:
    """The row that decides the case: the first accepted delta, else the first evidence refusal."""
    rows = expected["candidates"]
    for index, row in enumerate(rows):
        if row["disposition"] == "accepted":
            return index
    for index, row in enumerate(rows):
        if row["reason"] == "no-grounding-evidence":
            return index
    return 0


def _flip_verdict(payload):
    payload["verdict"] = next(
        token for token in _layer_verdicts() if token != payload["verdict"]
    )


def _flip_degree(payload):
    payload["degree"] = int(payload["degree"]) + 1


def _flip_decisive_disposition(payload):
    row = payload["candidates"][_decisive_disposition_index(payload)]
    if row["disposition"] == "accepted":
        row["disposition"] = "rejected"
        row["reason"] = "outside-delta-set"
        row["bound_index"] = None
    else:
        rejection_tokens = [
            str(member) for member in _layer_statement()["rejection_reasons"]
        ]
        row["reason"] = next(
            token for token in rejection_tokens if token != row["reason"]
        )
        row["bound_index"] = None


def _flip_sentence(payload):
    current = payload["disclosure"]["no_over_delivery"]
    payload["disclosure"]["no_over_delivery"] = (
        None if current is not None else _sentence_from_spec()
    )


FLIP_LEGS = (
    ("verdict", _flip_verdict, "reads verdict"),
    ("degree", _flip_degree, "reads degree"),
    ("disposition", _flip_decisive_disposition, "dispositions are"),
    ("sentence", _flip_sentence, "records no_over_delivery"),
)


def _flipped_fixture(tmp_path, case, mutate):
    """Copy the case into ``tmp_path`` and flip exactly one expected value in the copy."""
    source = _case_dir(case)
    missing = [name for name in CASE_FILES if not (source / name).is_file()]
    assert not missing, (
        "missing subject: the %r scenario fixture is incomplete — missing %r under %s (C-41)"
        % (case, missing, source)
    )
    target = tmp_path / ("flipped-%s" % case)
    shutil.copytree(source, target)
    path = target / "expected.json"
    payload = json.loads(path.read_text(encoding="utf-8"))
    mutate(payload)
    path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return target


@pytest.mark.parametrize("case", [entry[0] for entry in ROSTER])
@pytest.mark.parametrize(
    "axis, mutate, fragment",
    FLIP_LEGS,
    ids=[leg[0] for leg in FLIP_LEGS],
)
def test_flipped_expectation_turns_exactly_that_leg_red(tmp_path, case, axis, mutate, fragment):
    """The seeded-red proof: the comparison must fail on the flipped axis and nowhere earlier."""
    _require_engine()
    target = _flipped_fixture(tmp_path, case, mutate)
    try:
        _run_case(tmp_path, case, fixture_dir=target)
    except AssertionError as exc:
        message = str(exc)
        assert fragment in message, (
            "the %r/%s flip failed on an unexpected assertion — expected the %r leg to fire, "
            "got: %s (C-41)" % (case, axis, fragment, message.splitlines()[0])
        )
        return
    raise AssertionError(
        "the %r/%s flipped expectation stayed green; the leg has no teeth (C-41)"
        % (case, axis)
    )
