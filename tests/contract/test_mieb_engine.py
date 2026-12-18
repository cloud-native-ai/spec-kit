"""Contract guard — the MIEB assessment engine's interface and behaviour.

Red-first: authored before ``scripts/python/mieb-assessment.py`` exists (T017+). Every leg
fails on the missing engine — a named assertion on the absent file — never on an import error:
this module imports nothing from the mechanism and runs the engine only as a subprocess (C-42).

Legs and their clauses:

- C-20 / C-21 — the entry, ``-h`` / ``--help`` with identical bodies carrying usage, options,
  the required side-effect sentence and the exit-code meanings; ``--version`` one machine-
  readable identity line re-derived from ``pyproject.toml`` at run time; an undeclared option
  exits 2 before any action, including after a bare ``--``.
- C-22 — the three input documents' structural rules: missing/empty/wrong-typed fields, a
  non-array top level or a duplicate candidate id degrade to the matching ``*-incomplete``
  reason with exit 2; unknown keys are ignored; an element outside the user scope is an
  evaluation rejection, never a structural defect.
- C-16 / C-28 — the closed exit set ``0`` (completed evaluation) / ``2`` (degraded or usage),
  with ``1`` deliberately unused; one degraded leg per reason class and the declared
  precedence facts -> user -> agent -> candidate, including mixed-stage cases.
- C-23 — the declared first-match evaluation order, one disposition and one reason per
  candidate, distinct accepted elements and ``bound_index`` 1…n, one leg per reason token.
- C-24 — evidence resolution: containment, symlink escape, message-as-evidence, an unreadable
  file failing closed, a mixed list keeping only its resolvable pointers sorted and deduped.
- C-25 — the disclosure block and the binary sentence rule.
- C-26 / C-27 — one closed field set across both report faces, out-of-schema refusal namin
  the field on stderr with exit 2, byte-identical repeats, no timestamp/host/absolute path.
- C-13 / C-11 / C-14 — the degree counts distinct effectively observed agent keys, never user
  items or candidates; the verdict derives from the degree and the entry's threshold with
  ``off`` iff degree 0; the bounded-max allowance admits the efficiency and safety categories
  (engine-guard admission legs); the cap applies to every verdict.
- C-45 — the two fixture declaration shapes resolve to the same reading.
"""
from __future__ import annotations

import importlib.util
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
ENGINE = REPO_ROOT / "scripts" / "python" / "mieb-assessment.py"
LAYER = REPO_ROOT / "tests" / "fixtures" / "mieb" / "layer"
READER = REPO_ROOT / "scripts" / "python" / "declaration_reader.py"
FACT_REL = Path("shared") / "declarations" / "facts" / "mieb-activation.yaml"
PYPROJECT = REPO_ROOT / "pyproject.toml"

READING_FIELDS = [
    "evaluation_state",
    "verdict",
    "degree",
    "reason",
    "grounding_evidence",
    "candidates",
    "disclosure",
]
CANDIDATE_FIELDS = [
    "candidate",
    "disposition",
    "reason",
    "category",
    "class",
    "element",
    "change",
    "evidence",
    "bound_index",
    "bearing",
]
APPLIED_FIELDS = [
    "candidate",
    "category",
    "element",
    "change",
    "evidence",
    "bound_index",
    "bearing",
]
SIDE_EFFECT_SENTENCE = (
    "none; reads the three input documents, the facts entry and evidence paths only; "
    "writes nothing"
)
SENTENCE = "no over-delivery: no grounding evidence"

USER_KEYS = ("alpha", "beta", "gamma", "delta", "epsilon", "eta", "theta")


# --------------------------------------------------------------------------- #
# red-first subject loaders (named failures, never import errors)
# --------------------------------------------------------------------------- #
def _require_engine():
    assert ENGINE.is_file(), (
        "missing subject: scripts/python/mieb-assessment.py is absent; the T010 engine guard "
        "has no subject until the engine is authored (T017+)"
    )
    return ENGINE


def _require_layer():
    source = LAYER / FACT_REL
    mirror = LAYER / ".specify" / FACT_REL
    assert source.is_file(), (
        "missing subject: the fixture declaration layer is absent: %s" % source
    )
    assert mirror.is_file(), (
        "missing subject: the fixture's mirror-shape declaration is absent: %s" % mirror
    )
    return LAYER


def _reader_module():
    assert READER.is_file(), "missing subject: declaration_reader.py is absent: %s" % READER
    spec = importlib.util.spec_from_file_location("mieb_engine_reader", READER)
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


def _layer_threshold():
    return _as_int(_layer_statement()["degree"]["bounded_max_at"])


def _layer_cap():
    return _as_int(_layer_statement()["small_step"]["per_run_cap"])


def _layer_verdicts():
    return [str(member) for member in _layer_statement()["verdicts"]]


def _layer_reasons():
    return [str(member) for member in _layer_statement()["reading_reasons"]]


def _pyproject_version():
    text = PYPROJECT.read_text(encoding="utf-8")
    in_project = False
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("[") and line.endswith("]"):
            in_project = line == "[project]"
            continue
        if in_project and line.startswith("version") and "=" in line:
            return line.split("=", 1)[1].strip().strip("\"'")
    pytest.fail("pyproject.toml carries no [project] version line")


# --------------------------------------------------------------------------- #
# invocation helpers
# --------------------------------------------------------------------------- #
def _run(*args):
    _require_engine()
    return subprocess.run(
        [sys.executable, str(ENGINE), *[str(arg) for arg in args]],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
    )


def _write(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def _repo(tmp_path, shape="source", tag="case"):
    """A fixture repo carrying the fixture declaration layer in one of its two shapes."""
    _require_layer()
    source = LAYER / FACT_REL
    mirror = LAYER / ".specify" / FACT_REL
    assert source.read_bytes() == mirror.read_bytes(), (
        "the fixture layer's two shapes are not byte-identical: %s != %s" % (source, mirror)
    )
    repo = tmp_path / ("repo-%s-%s" % (tag, shape))
    shutil.copytree(LAYER, repo)
    if shape == "mirror":
        shutil.rmtree(repo / "shared")
    else:
        shutil.rmtree(repo / ".specify")
    (repo / "notes.md").write_text("the local notes record the defect\n", encoding="utf-8")
    return repo


def _invoke(repo, user, agent, candidates, machine=True, extra=()):
    argv = [
        "--user-projection", str(user),
        "--agent-projection", str(agent),
        "--candidates", str(candidates),
        "--repo", str(repo),
    ]
    if machine:
        argv.append("--json")
    argv.extend(extra)
    return _run(*argv)


def _scenario(tmp_path, user, agent, candidates, shape="source", name="case"):
    repo = _repo(tmp_path, shape, tag=name)
    box = tmp_path / name
    box.mkdir(exist_ok=True)
    return (
        repo,
        _write(box / "user.json", user),
        _write(box / "agent.json", agent),
        _write(box / "candidates.json", candidates),
    )


def _reading(proc):
    assert proc.returncode == 0, (
        "the engine exited %d on a completed-evaluation scenario, expected 0 (C-28): %s"
        % (proc.returncode, proc.stderr)
    )
    payload = json.loads(proc.stdout)
    assert list(payload) == READING_FIELDS, (
        "the reading's top-level keys are %r; expected the closed ordered set %r (C-26)"
        % (list(payload), READING_FIELDS)
    )
    return payload


def _rows(payload):
    return {row["candidate"]: row for row in payload["candidates"]}


def _degraded(proc, reason):
    assert proc.returncode == 2, (
        "the degraded run exited %d, expected 2 (C-16/C-28): %s"
        % (proc.returncode, proc.stderr)
    )
    payload = json.loads(proc.stdout)
    assert list(payload) == READING_FIELDS, (
        "the degraded reading's keys are %r (C-26)" % list(payload)
    )
    assert payload["evaluation_state"] == "not_evaluated", (
        "the degraded reading reports state %r, expected not_evaluated (C-16)"
        % payload["evaluation_state"]
    )
    assert payload["verdict"] is None and payload["degree"] is None, (
        "a degraded reading carries verdict/degree %r/%r; both must be null (C-16)"
        % (payload["verdict"], payload["degree"])
    )
    assert payload["reason"] == reason, (
        "the degraded reason is %r, expected %r (C-16)" % (payload["reason"], reason)
    )
    assert payload["candidates"] == [], (
        "a degraded reading accepted candidate rows: %r (C-16)" % payload["candidates"]
    )
    assert payload["grounding_evidence"] == [], (
        "a degraded reading carries grounding evidence (C-16)"
    )
    assert payload["disclosure"] == {"applied_deltas": [], "no_over_delivery": None}, (
        "a degraded disclosure is %r; expected empty applied_deltas and a null sentence (C-16)"
        % payload["disclosure"]
    )
    return payload


# --------------------------------------------------------------------------- #
# data builders
# --------------------------------------------------------------------------- #
def _item(key, source, state):
    return {"key": key, "source": source, "state": state}


def _user(keys=USER_KEYS, explicit=("beta",)):
    return {
        "items": [_item(key, "user-message", "observed") for key in keys],
        "explicit_decisions": list(explicit),
    }


def _agent(degree=1, source="notes.md", extra=()):
    items = [_item("topic-%d" % index, source, "observed") for index in range(degree)]
    items.extend(extra)
    return {"items": items}


def _cand(cid, **overrides):
    row = {
        "id": cid,
        "category": "typo",
        "class": "correction",
        "element": "alpha",
        "change": "repair the alpha element",
        "evidence": ["notes.md"],
        "bearing": "notes.md records the defect",
    }
    row.update(overrides)
    return row


# --------------------------------------------------------------------------- #
# C-20 / C-21 — interface
# --------------------------------------------------------------------------- #
def test_help_flags_print_identical_bodies_with_the_required_surfaces():
    short = _run("-h")
    full = _run("--help")
    assert short.returncode == 0, "`-h` exited %d, expected 0 (C-21)" % short.returncode
    assert full.returncode == 0, "`--help` exited %d, expected 0 (C-21)" % full.returncode
    assert short.stdout == full.stdout, (
        "`-h` and `--help` printed different bodies (C-21 requires one body)"
    )
    body = short.stdout
    lowered = body.lower()
    for label in ("usage", "options", "side-effects", "exit-codes"):
        assert label in lowered, "the help body lacks the %r label (C-21)" % label
    for option in ("--user-projection", "--agent-projection", "--candidates", "--json", "--repo"):
        assert option in body, "the help body does not name the option %r (C-21)" % option
    assert SIDE_EFFECT_SENTENCE in body, (
        "the help body does not carry the exact side-effect sentence %r (C-21)"
        % SIDE_EFFECT_SENTENCE
    )
    exit_lines = [line for line in body.splitlines() if line.strip().startswith("exit-codes")]
    assert exit_lines, "the help body carries no exit-codes line (C-21)"
    for code in ("0", "1", "2"):
        assert code in exit_lines[0], (
            "the exit-codes line does not name code %s (C-21/C-28)" % code
        )
    assert "unused" in exit_lines[0].lower(), (
        "the exit-codes line does not declare code 1 deliberately unused (C-28)"
    )


def test_version_is_one_machine_readable_identity_line_derived_at_run_time():
    proc = _run("--version")
    assert proc.returncode == 0, "`--version` exited %d, expected 0 (C-21)" % proc.returncode
    lines = proc.stdout.splitlines()
    assert len(lines) == 1, "`--version` printed %d lines, expected one (C-21)" % len(lines)
    expected = "mieb-assessment.py %s" % _pyproject_version()
    assert lines[0] == expected, (
        "the version line %r is not the identity line re-derived from pyproject.toml at run "
        "time (%r) (C-21)" % (lines[0], expected)
    )
    source = _require_engine().read_text(encoding="utf-8")
    assert "script_interface_cli" in source, (
        "the engine does not read its version through the house helper (C-21)"
    )
    assert _pyproject_version() not in source, "a version literal lives in the engine (C-21)"


def test_undeclared_option_exits_two_before_any_action_including_after_a_bare_separator(
    tmp_path,
):
    repo, user, agent, candidates = _scenario(
        tmp_path, _user(), _agent(1), [_cand("c1")]
    )
    required = [
        "--user-projection", str(user),
        "--agent-projection", str(agent),
        "--candidates", str(candidates),
        "--repo", str(repo),
    ]
    invocations = (
        ("--bogus",),
        tuple(required) + ("--bogus",),
        ("--help", "--bogus"),
        tuple(required) + ("--", "--bogus"),
    )
    for argv in invocations:
        proc = _run(*argv)
        assert proc.returncode == 2, (
            "an undeclared option exited %d, expected 2 before any action (C-21): %r"
            % (proc.returncode, argv)
        )
        assert proc.stdout.strip() == "", (
            "a reading was emitted although an undeclared option was present (C-21): %r"
            % (argv,)
        )
        assert "--bogus" in proc.stderr, (
            "the refusal does not name the undeclared token (C-21): stderr=%r" % proc.stderr
        )


# --------------------------------------------------------------------------- #
# C-16 / C-28 — the exit set and one degraded leg per reason class
# --------------------------------------------------------------------------- #
def test_exit_set_is_zero_for_completed_and_two_for_degraded_or_usage(tmp_path):
    observed = set()
    repo, user, agent, candidates = _scenario(
        tmp_path, _user(explicit=()), _agent(0), [_cand("c1", evidence=["user-message"])]
    )
    completed = _invoke(repo, user, agent, candidates)
    assert completed.returncode == 0, (
        "a completed evaluation with only rejected candidates exited %d, expected 0 (C-28): %s"
        % (completed.returncode, completed.stderr)
    )
    reading = _reading(completed)
    observed.add(completed.returncode)
    assert reading["verdict"] == "off" and reading["degree"] == 0
    assert all(
        row["disposition"] == "rejected" for row in reading["candidates"]
    ), "an off run accepted a candidate (C-14)"

    missing_user = tmp_path / "no-user.json"
    degraded = _invoke(repo, missing_user, agent, candidates)
    _degraded(degraded, "user-projection-missing")
    observed.add(degraded.returncode)

    usage = _run()
    assert usage.returncode == 2, "a bare invocation exited %d, expected 2 (C-28)" % usage.returncode
    assert usage.stdout.strip() == "", "a usage error emitted a reading (C-28)"
    observed.add(usage.returncode)

    assert observed == {0, 2}, "the exit set leaked a code outside {0, 2}: %r (C-28)" % observed


def test_facts_missing_degrades_with_exit_two(tmp_path):
    repo = tmp_path / "empty-repo"
    repo.mkdir()
    box = tmp_path / "case"
    box.mkdir()
    proc = _invoke(
        repo,
        _write(box / "user.json", _user()),
        _write(box / "agent.json", _agent(1)),
        _write(box / "candidates.json", [_cand("c1")]),
    )
    _degraded(proc, "facts-missing")


def test_facts_unreadable_degrades_with_exit_two(tmp_path):
    if os.geteuid() == 0:
        pytest.skip("a root process can read a chmod-000 file; the reading is untestable here")
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    fact = repo / FACT_REL
    fact.chmod(0o000)
    try:
        proc = _invoke(repo, user, agent, candidates)
    finally:
        fact.chmod(0o644)
    _degraded(proc, "facts-unreadable")


def test_facts_incomplete_degrades_with_exit_two(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    (repo / FACT_REL).write_text(
        "fact: mieb-activation\n"
        "kind: mapping\n"
        "statement:\n"
        "  evaluation_states:\n"
        "    - evaluated\n"
        "    - not_evaluated\n"
        "consumers:\n"
        "  - scripts/python/mieb-assessment.py\n"
        "former_carriers: []\n",
        encoding="utf-8",
    )
    proc = _invoke(repo, user, agent, candidates)
    _degraded(proc, "facts-incomplete")


def test_facts_invalid_degrades_with_exit_two(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    fact = repo / FACT_REL
    text = fact.read_text(encoding="utf-8")
    mutated, count = re.subn(
        r"(?m)^(\s*bounded_max_at:\s*)\d+\s*$", r"\g<1>two", text
    )
    assert count == 1, "the fixture entry moved: no threshold declaration line to mutate"
    fact.write_text(mutated, encoding="utf-8")
    proc = _invoke(repo, user, agent, candidates)
    _degraded(proc, "facts-invalid")


# --------------------------------------------------------------------------- #
# C-22 — the three input documents' structural rules
# --------------------------------------------------------------------------- #
def test_user_projection_structural_defects_are_incomplete(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    wrong_shape = _write(tmp_path / "user-no-items.json", {"explicit_decisions": []})
    _degraded(_invoke(repo, wrong_shape, agent, candidates), "user-projection-incomplete")

    wrong_items = _write(tmp_path / "user-items-string.json", {"items": "alpha"})
    _degraded(_invoke(repo, wrong_items, agent, candidates), "user-projection-incomplete")

    missing_key = _write(
        tmp_path / "user-item-no-key.json",
        {"items": [{"source": "user-message", "state": "observed"}], "explicit_decisions": []},
    )
    _degraded(_invoke(repo, missing_key, agent, candidates), "user-projection-incomplete")

    bad_decisions = _write(
        tmp_path / "user-decisions-object.json",
        {"items": _user()["items"], "explicit_decisions": {"beta": True}},
    )
    _degraded(_invoke(repo, bad_decisions, agent, candidates), "user-projection-incomplete")


def test_projection_item_states_outside_the_declared_domain_are_incomplete(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    bad_user = _write(
        tmp_path / "user-bad-state.json",
        {"items": [_item("alpha", "user-message", "guessed")], "explicit_decisions": []},
    )
    _degraded(_invoke(repo, bad_user, agent, candidates), "user-projection-incomplete")
    bad_agent = _write(
        tmp_path / "agent-bad-state.json",
        {"items": [_item("topic-0", "notes.md", "guessed")]},
    )
    _degraded(_invoke(repo, user, bad_agent, candidates), "agent-projection-incomplete")


def test_agent_projection_structural_defects_are_incomplete(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    no_items = _write(tmp_path / "agent-no-items.json", {})
    _degraded(_invoke(repo, user, no_items, candidates), "agent-projection-incomplete")
    bad_items = _write(tmp_path / "agent-items-object.json", {"items": {"key": "topic-0"}})
    _degraded(_invoke(repo, user, bad_items, candidates), "agent-projection-incomplete")


def test_candidate_input_structural_defects_are_incomplete(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    non_array = _write(tmp_path / "candidates-object.json", {"id": "c1"})
    _degraded(_invoke(repo, user, agent, non_array), "candidate-input-incomplete")

    missing_field = dict(_cand("c1"))
    missing_field.pop("bearing")
    _degraded(
        _invoke(repo, user, agent, _write(tmp_path / "cand-no-bearing.json", [missing_field])),
        "candidate-input-incomplete",
    )

    empty_change = [_cand("c1", change="")]
    _degraded(
        _invoke(repo, user, agent, _write(tmp_path / "cand-empty-change.json", empty_change)),
        "candidate-input-incomplete",
    )

    bad_evidence = [_cand("c1", evidence="notes.md")]
    _degraded(
        _invoke(repo, user, agent, _write(tmp_path / "cand-evidence-string.json", bad_evidence)),
        "candidate-input-incomplete",
    )

    duplicate = [_cand("c1"), _cand("c1", element="gamma")]
    _degraded(
        _invoke(repo, user, agent, _write(tmp_path / "cand-duplicate-id.json", duplicate)),
        "candidate-input-incomplete",
    )


def test_agent_missing_and_unreadable_degrades(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    _degraded(_invoke(repo, user, tmp_path / "no-agent.json", candidates), "agent-projection-missing")
    unreadable = tmp_path / "agent-broken.json"
    unreadable.write_text("{not json", encoding="utf-8")
    _degraded(_invoke(repo, user, unreadable, candidates), "agent-projection-unreadable")


def test_user_and_candidate_missing_and_unreadable_degrade(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    _degraded(_invoke(repo, tmp_path / "no-user.json", agent, candidates), "user-projection-missing")
    user_unreadable = tmp_path / "user-broken.json"
    user_unreadable.write_text("{not json", encoding="utf-8")
    _degraded(_invoke(repo, user_unreadable, agent, candidates), "user-projection-unreadable")
    broken = tmp_path / "broken.json"
    broken.write_text("[]", encoding="utf-8")
    _degraded(_invoke(repo, broken, agent, candidates), "user-projection-incomplete")
    _degraded(
        _invoke(repo, user, agent, tmp_path / "no-candidates.json"),
        "candidate-input-missing",
    )
    bad_candidates = tmp_path / "candidates-broken.json"
    bad_candidates.write_text("{", encoding="utf-8")
    _degraded(_invoke(repo, user, agent, bad_candidates), "candidate-input-unreadable")


def test_degradation_precedence_is_facts_then_user_then_agent_then_candidate(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    fact = repo / FACT_REL
    text = fact.read_text(encoding="utf-8")
    mutated, count = re.subn(
        r"(?m)^(\s*bounded_max_at:\s*)\d+\s*$", r"\g<1>1", text
    )
    assert count == 1
    fact.write_text(mutated, encoding="utf-8")
    _degraded(
        _invoke(repo, tmp_path / "no-user.json", tmp_path / "no-agent.json", candidates),
        "facts-invalid",
    )
    fact.write_text(text, encoding="utf-8")
    _degraded(
        _invoke(repo, tmp_path / "no-user.json", tmp_path / "no-agent.json", candidates),
        "user-projection-missing",
    )


def test_unknown_keys_are_ignored_and_do_not_change_the_judgement(tmp_path):
    user = _user()
    agent = _agent(1)
    cand = _cand("c1")
    repo, plain_user, plain_agent, plain_candidates = _scenario(
        tmp_path, user, agent, [cand], name="plain"
    )
    baseline = _reading(_invoke(repo, plain_user, plain_agent, plain_candidates))

    noisy_user = dict(user, notes="extra")
    noisy_user["items"] = [dict(item, label="extra") for item in user["items"]]
    noisy_agent = {"items": [dict(item, label="extra") for item in agent["items"]]}
    noisy_cand = dict(cand, priority="extra")
    repo2, noisy_user_path, noisy_agent_path, noisy_candidates_path = _scenario(
        tmp_path, noisy_user, noisy_agent, [noisy_cand], name="noisy"
    )
    assert _reading(
        _invoke(repo2, noisy_user_path, noisy_agent_path, noisy_candidates_path)
    ) == baseline, "an unknown key changed the judgement (C-22)"


# --------------------------------------------------------------------------- #
# C-23 — the declared first-match order, one disposition and one reason per row
# --------------------------------------------------------------------------- #
def test_evaluation_order_yields_one_disposition_and_one_reason_per_candidate(tmp_path):
    candidates = [
        _cand("c-decision", **{"class": "decision"}),
        _cand("c-outside", category="not-a-category"),
        _cand("c-scope", element="zeta"),
        _cand("c-explicit", element="beta"),
        _cand("c-dup-a", element="gamma"),
        _cand("c-dup-b", element="gamma"),
        _cand("c-noevidence", element="delta", evidence=["user-message"]),
        _cand("c-allowance", element="epsilon", category="efficiency"),
        _cand("c-accept-b", element="eta", category="omission"),
        _cand("c-accept-c", element="theta", category="semantic-error"),
        _cand("c-bound", element="alpha"),
    ]
    repo, user, agent, candidates_path = _scenario(
        tmp_path, _user(), _agent(1), candidates
    )
    payload = _reading(_invoke(repo, user, agent, candidates_path))
    verdicts = _layer_verdicts()
    assert payload["verdict"] == verdicts[1] and payload["degree"] == 1, (
        "the order leg expects the small verdict at degree 1; got %r/%r"
        % (payload["verdict"], payload["degree"])
    )
    assert [row["candidate"] for row in payload["candidates"]] == [
        cand["id"] for cand in candidates
    ], "the candidate rows are not in input order (C-23)"
    expected = [
        ("rejected", "decision-not-eligible"),
        ("rejected", "outside-delta-set"),
        ("rejected", "not-in-user-scope"),
        ("rejected", "reverses-explicit-decision"),
        ("accepted", None),
        ("rejected", "duplicate-element"),
        ("rejected", "no-grounding-evidence"),
        ("rejected", "beyond-category-allowance"),
        ("accepted", None),
        ("accepted", None),
        ("rejected", "beyond-step-bound"),
    ]
    observed = [(row["disposition"], row["reason"]) for row in payload["candidates"]]
    assert observed == expected, (
        "the dispositions/reasons are %r; the declared first-match order requires %r (C-23)"
        % (observed, expected)
    )
    accepted = [row for row in payload["candidates"] if row["disposition"] == "accepted"]
    assert [row["bound_index"] for row in accepted] == [1, 2, 3], (
        "the accepted bound_index values are %r, expected 1…n in acceptance order (C-23)"
        % [row["bound_index"] for row in accepted]
    )
    assert len({row["element"] for row in accepted}) == len(accepted), (
        "two accepted candidates share an element (C-23)"
    )
    assert all(
        row["bound_index"] is None
        for row in payload["candidates"]
        if row["disposition"] == "rejected"
    ), "a rejected candidate carries a bound_index (C-23)"
    disclosure = payload["disclosure"]
    assert len(disclosure["applied_deltas"]) == 3
    assert disclosure["no_over_delivery"] is None, (
        "a run with accepted deltas recorded the mandated sentence (C-25)"
    )


def _candidate_reading(tmp_path, candidates, *, user=None, agent=None, name="leg"):
    repo, user_path, agent_path, candidates_path = _scenario(
        tmp_path,
        _user() if user is None else user,
        _agent(1) if agent is None else agent,
        candidates,
        name=name,
    )
    return _reading(_invoke(repo, user_path, agent_path, candidates_path))


def test_reason_leg_decision_not_eligible(tmp_path):
    payload = _candidate_reading(
        tmp_path, [_cand("c1", **{"class": "decision"})], name="leg-decision"
    )
    row = _rows(payload)["c1"]
    assert (row["disposition"], row["reason"]) == ("rejected", "decision-not-eligible"), (
        "a decision-class candidate reads %r, expected decision-not-eligible (C-23)"
        % (row,)
    )


def test_reason_leg_outside_delta_set(tmp_path):
    payload = _candidate_reading(
        tmp_path, [_cand("c1", category="not-a-category")], name="leg-outside"
    )
    row = _rows(payload)["c1"]
    assert (row["disposition"], row["reason"]) == ("rejected", "outside-delta-set"), (
        "a category outside the closed set reads %r, expected outside-delta-set (C-23)"
        % (row,)
    )


def test_reason_leg_not_in_user_scope(tmp_path):
    payload = _candidate_reading(
        tmp_path, [_cand("c1", element="zeta")], name="leg-scope"
    )
    row = _rows(payload)["c1"]
    assert (row["disposition"], row["reason"]) == (
        "rejected", "not-in-user-scope"
    ), (
        "an element outside the user projection reads %r, expected not-in-user-scope (C-23)"
        % (row,)
    )


def test_reason_leg_reverses_explicit_decision(tmp_path):
    payload = _candidate_reading(
        tmp_path, [_cand("c1", element="beta")], name="leg-explicit"
    )
    row = _rows(payload)["c1"]
    assert (row["disposition"], row["reason"]) == (
        "rejected", "reverses-explicit-decision"
    ), (
        "an explicit-decision element reads %r, expected reverses-explicit-decision (C-23)"
        % (row,)
    )


def test_reason_leg_duplicate_element(tmp_path):
    payload = _candidate_reading(
        tmp_path,
        [
            _cand("c-first", element="alpha", category="omission"),
            _cand("c-second", element="alpha", category="typo"),
        ],
        name="leg-duplicate",
    )
    rows = _rows(payload)
    assert rows["c-first"]["disposition"] == "accepted", (
        "the first acceptance on an element was not accepted: %r" % rows["c-first"]
    )
    assert (
        rows["c-second"]["disposition"],
        rows["c-second"]["reason"],
    ) == ("rejected", "duplicate-element"), (
        "a second candidate on an accepted element reads %r, expected duplicate-element (C-23)"
        % (rows["c-second"],)
    )


def test_reason_leg_no_grounding_evidence(tmp_path):
    payload = _candidate_reading(
        tmp_path, [_cand("c1", evidence=["user-message"])], name="leg-noev"
    )
    row = _rows(payload)["c1"]
    assert (row["disposition"], row["reason"]) == (
        "rejected", "no-grounding-evidence"
    ), (
        "an unresolved evidence list reads %r, expected no-grounding-evidence (C-23/C-24)"
        % (row,)
    )


def test_reason_leg_beyond_category_allowance(tmp_path):
    payload = _candidate_reading(
        tmp_path, [_cand("c1", category="efficiency")], name="leg-allowance"
    )
    row = _rows(payload)["c1"]
    assert (row["disposition"], row["reason"]) == (
        "rejected", "beyond-category-allowance"
    ), (
        "an efficiency candidate at the small verdict reads %r, expected "
        "beyond-category-allowance (C-14/C-23)" % (row,)
    )


def test_reason_leg_beyond_step_bound(tmp_path):
    cap = _layer_cap()
    assert cap + 1 <= len(USER_KEYS), (
        "the bounded-step leg needs more than cap=%d user keys" % cap
    )
    candidates = [
        _cand("c-%d" % index, element=key)
        for index, key in enumerate(USER_KEYS[: cap + 1])
    ]
    payload = _candidate_reading(
        tmp_path,
        candidates,
        user=_user(keys=USER_KEYS, explicit=()),
        name="leg-bound",
    )
    rows = payload["candidates"]
    assert [row["disposition"] for row in rows[:cap]] == ["accepted"] * cap, (
        "the first %d candidates were not accepted up to the cap: %r"
        % (cap, [row["disposition"] for row in rows[:cap]])
    )
    last = rows[cap]
    assert (last["disposition"], last["reason"]) == (
        "rejected", "beyond-step-bound"
    ), (
        "the candidate past the cap reads %r, expected beyond-step-bound (C-23/C-03)"
        % (last,)
    )
    assert len(payload["disclosure"]["applied_deltas"]) == cap


def test_element_outside_the_user_scope_is_an_evaluation_rejection_not_a_defect(tmp_path):
    repo, user, agent, candidates = _scenario(
        tmp_path, _user(), _agent(1), [_cand("c1", element="zeta")]
    )
    payload = _reading(_invoke(repo, user, agent, candidates))
    row = _rows(payload)["c1"]
    assert row["disposition"] == "rejected" and row["reason"] == "not-in-user-scope", (
        "an out-of-scope element produced %r, expected the not-in-user-scope rejection (C-22/C-23)"
        % row
    )


# --------------------------------------------------------------------------- #
# C-24 — evidence resolution
# --------------------------------------------------------------------------- #
def test_mixed_evidence_keeps_only_the_resolvable_pointer(tmp_path):
    repo, user, agent, candidates = _scenario(
        tmp_path, _user(), _agent(1), [_cand("c1", evidence=["notes.md", "missing.md"])]
    )
    payload = _reading(_invoke(repo, user, agent, candidates))
    row = _rows(payload)["c1"]
    assert row["disposition"] == "accepted", (
        "a mixed evidence list with one resolvable pointer was rejected (C-24): %r" % row
    )
    assert row["evidence"] == ["notes.md"], (
        "the accepted row echoes %r; only the kept pointer may be echoed (C-24)" % row["evidence"]
    )
    assert payload["grounding_evidence"] == ["notes.md"], (
        "grounding_evidence carries %r (C-24)" % payload["grounding_evidence"]
    )


def test_sorted_and_deduped_evidence_pointers_are_echoed_sorted(tmp_path):
    repo, user, agent, candidates = _scenario(
        tmp_path,
        _user(),
        _agent(1),
        [
            _cand(
                "c1",
                evidence=[
                    "evidence/b.md", "evidence/a.md", "evidence/b.md", "missing.md",
                ],
            )
        ],
    )
    evidence_dir = repo / "evidence"
    evidence_dir.mkdir()
    (evidence_dir / "a.md").write_text("first record\n", encoding="utf-8")
    (evidence_dir / "b.md").write_text("second record\n", encoding="utf-8")
    payload = _reading(_invoke(repo, user, agent, candidates))
    row = _rows(payload)["c1"]
    assert row["disposition"] == "accepted"
    assert row["evidence"] == ["evidence/a.md", "evidence/b.md"], (
        "the kept evidence pointers are %r; expected sorted and deduped (C-24)"
        % row["evidence"]
    )
    assert payload["grounding_evidence"] == ["evidence/a.md", "evidence/b.md"], (
        "grounding_evidence is %r; expected sorted and deduped (C-24)"
        % payload["grounding_evidence"]
    )
    assert "missing.md" not in json.dumps(payload)


def test_containment_and_symlink_escape_are_unresolvable(tmp_path):
    repo, user, agent, candidates = _scenario(
        tmp_path,
        _user(),
        _agent(1),
        [
            _cand("c-containment", evidence=["../outside.md"]),
            _cand("c-symlink", element="gamma", evidence=["escape.md"]),
            _cand("c-absolute", element="delta", evidence=[str(tmp_path / "outside.md")]),
        ],
    )
    (tmp_path / "outside.md").write_text("outside the repository root\n", encoding="utf-8")
    (repo / "escape.md").symlink_to(tmp_path / "outside.md")
    payload = _reading(_invoke(repo, user, agent, candidates))
    rows = _rows(payload)
    for cid in ("c-containment", "c-symlink", "c-absolute"):
        assert rows[cid]["disposition"] == "rejected" and (
            rows[cid]["reason"] == "no-grounding-evidence"
        ), "%s was not rejected no-grounding-evidence (C-24): %r" % (cid, rows[cid])
        assert rows[cid]["evidence"] == [], (
            "%s echoes an unresolvable pointer (C-24): %r" % (cid, rows[cid]["evidence"])
        )
    assert payload["grounding_evidence"] == []


def test_message_as_evidence_is_never_grounding_and_empty_evidence_is_rejected(tmp_path):
    repo, user, agent, candidates = _scenario(
        tmp_path,
        _user(),
        _agent(1),
        [
            _cand("c-message", evidence=["user-message"]),
            _cand("c-empty", element="gamma", evidence=[]),
        ],
    )
    payload = _reading(_invoke(repo, user, agent, candidates))
    rows = _rows(payload)
    for cid in ("c-message", "c-empty"):
        assert rows[cid]["disposition"] == "rejected" and (
            rows[cid]["reason"] == "no-grounding-evidence"
        ), (
            "%s carries no resolvable pointer and must be rejected no-grounding-evidence (C-24)"
            % cid
        )


def test_unreadable_evidence_file_fails_closed(tmp_path):
    if os.geteuid() == 0:
        pytest.skip("a root process can read a chmod-000 file; the unreadable leg is untestable")
    repo, user, agent, candidates = _scenario(
        tmp_path,
        _user(),
        _agent(1),
        [_cand("c1", evidence=["secret.md"])],
    )
    secret = repo / "secret.md"
    secret.write_text("the local record\n", encoding="utf-8")
    secret.chmod(0o000)
    try:
        payload = _reading(_invoke(repo, user, agent, candidates))
    finally:
        secret.chmod(0o644)
    row = _rows(payload)["c1"]
    assert (row["disposition"], row["reason"]) == (
        "rejected", "no-grounding-evidence"
    ), "an unreadable evidence pointer reads %r; it must fail closed to no evidence (C-24)" % row
    assert row["evidence"] == []
    assert payload["grounding_evidence"] == []
    assert payload["disclosure"]["applied_deltas"] == []


def test_bearing_is_echoed_verbatim_and_never_semantically_judged(tmp_path):
    bearing = "unrelated prose that does not argue the bearing claim at all"
    payload = _candidate_reading(
        tmp_path, [_cand("c1", bearing=bearing)], name="leg-bearing"
    )
    rows = _rows(payload)
    assert rows["c1"]["disposition"] == "accepted"
    assert rows["c1"]["bearing"] == bearing, (
        "the bearing justification was not echoed verbatim (C-24)"
    )
    applied = payload["disclosure"]["applied_deltas"]
    assert len(applied) == 1 and applied[0]["bearing"] == bearing


# --------------------------------------------------------------------------- #
# C-25 — the disclosure block and the binary sentence rule
# --------------------------------------------------------------------------- #
def test_sentence_is_recorded_exactly_for_the_zero_delta_no_evidence_run(tmp_path):
    repo, user, agent, candidates = _scenario(
        tmp_path, _user(explicit=()), _agent(0), [_cand("c1", evidence=["user-message"])]
    )
    payload = _reading(_invoke(repo, user, agent, candidates))
    verdicts = _layer_verdicts()
    assert payload["verdict"] == verdicts[0] and payload["degree"] == 0, (
        "the no-evidence leg reads %r/%r (C-25)" % (payload["verdict"], payload["degree"])
    )
    assert payload["reason"] == _layer_reasons()[0]
    assert payload["disclosure"]["applied_deltas"] == []
    assert payload["disclosure"]["no_over_delivery"] == SENTENCE, (
        "the mandated sentence is %r, expected %r (C-25)"
        % (payload["disclosure"]["no_over_delivery"], SENTENCE)
    )


def test_sentence_is_absent_when_zero_delta_rejections_are_not_evidence_reasons(tmp_path):
    repo, user, agent, candidates = _scenario(
        tmp_path,
        _user(explicit=()),
        _agent(0),
        [_cand("c1"), _cand("c2", element="gamma", **{"class": "decision"})],
    )
    payload = _reading(_invoke(repo, user, agent, candidates))
    rows = _rows(payload)
    assert rows["c1"]["reason"] == "beyond-category-allowance", (
        "the grounded candidate at the off verdict reads %r (C-14)" % rows["c1"]["reason"]
    )
    assert rows["c2"]["reason"] == "decision-not-eligible"
    assert payload["disclosure"]["applied_deltas"] == []
    assert payload["disclosure"]["no_over_delivery"] is None, (
        "the sentence appeared although no rejection was no-grounding-evidence (C-25)"
    )


def test_sentence_is_absent_when_a_delta_is_applied(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    payload = _reading(_invoke(repo, user, agent, candidates))
    assert len(payload["disclosure"]["applied_deltas"]) == 1
    assert payload["disclosure"]["no_over_delivery"] is None


# --------------------------------------------------------------------------- #
# C-13 / C-11 / C-14 — the degree and the verdict relation
# --------------------------------------------------------------------------- #
def test_degree_counts_distinct_effectively_observed_agent_keys_only(tmp_path):
    extra = [
        _item("topic-0", "notes.md", "observed"),
        _item("topic-absent", "missing.md", "observed"),
        _item("topic-missing", "notes.md", "missing"),
        _item("topic-unreadable", "notes.md", "unreadable"),
    ]
    repo, user, agent, candidates = _scenario(
        tmp_path, _user(), _agent(1, extra=extra), []
    )
    payload = _reading(_invoke(repo, user, agent, candidates))
    assert payload["degree"] == 1, (
        "the degree reads %r; only distinct keys holding an effectively observed agent item "
        "count, and the duplicate key collapses (C-13)" % payload["degree"]
    )
    assert payload["verdict"] == _layer_verdicts()[1]
    assert payload["reason"] == _layer_reasons()[1]


def test_verdict_derives_from_degree_and_the_entry_threshold(tmp_path):
    threshold = _layer_threshold()
    verdicts = _layer_verdicts()
    reasons = _layer_reasons()
    degrees = sorted({0, 1, threshold - 1, threshold, threshold + 1})
    for degree in degrees:
        repo, user, agent, candidates = _scenario(
            tmp_path, _user(), _agent(degree), [], name="deg-%d" % degree
        )
        payload = _reading(_invoke(repo, user, agent, candidates))
        if degree == 0:
            expected_verdict = verdicts[0]
            expected_reason = reasons[0]
        elif degree >= threshold:
            expected_verdict = verdicts[2]
            expected_reason = reasons[1]
        else:
            expected_verdict = verdicts[1]
            expected_reason = reasons[1]
        assert payload["degree"] == degree
        assert payload["verdict"] == expected_verdict, (
            "degree %d mapped to %r; the entry's bounded_max_at=%d relation requires %r (C-13)"
            % (degree, payload["verdict"], threshold, expected_verdict)
        )
        assert payload["reason"] == expected_reason
        assert (payload["degree"] == 0) == (payload["verdict"] == verdicts[0]), (
            "off and degree 0 must be equivalent (C-13)"
        )


def test_degree_is_independent_of_candidates_and_user_items(tmp_path):
    agent = _agent(1)
    repo, user, quiet_candidates, full_candidates = _scenario(
        tmp_path, _user(), agent, [_cand("c1")], name="full"
    )
    full = _reading(_invoke(repo, user, quiet_candidates, full_candidates))
    repo2, quiet_user, quiet_agent, no_candidates = _scenario(
        tmp_path,
        {"items": [_item("alpha", "user-message", "observed")], "explicit_decisions": []},
        agent,
        [],
        name="quiet",
    )
    quiet = _reading(_invoke(repo2, quiet_user, quiet_agent, no_candidates))
    assert full["degree"] == quiet["degree"] == 1, (
        "changing candidates or user items changed the degree (C-13): %r vs %r"
        % (full["degree"], quiet["degree"])
    )
    assert full["verdict"] == quiet["verdict"]


def test_degree_ignores_a_user_item_carrying_an_agent_held_key(tmp_path):
    agent = _agent(2)
    repo, user, agent_path, candidates = _scenario(tmp_path, _user(), agent, [])
    baseline = _reading(_invoke(repo, user, agent_path, candidates))
    assert baseline["degree"] == 2 and baseline["verdict"] == _layer_verdicts()[1], (
        "the baseline degree leg reads %r/%r" % (baseline["degree"], baseline["verdict"])
    )
    overlapping_user = _write(
        tmp_path / "user-overlap.json",
        {
            "items": _user()["items"] + [_item("topic-0", "user-message", "observed")],
            "explicit_decisions": [],
        },
    )
    overlap = _reading(_invoke(repo, overlapping_user, agent_path, candidates))
    assert overlap["degree"] == baseline["degree"], (
        "a user item carrying an agent-held key changed the degree (%r -> %r); the user "
        "projection gates eligibility only (FR-013)" % (baseline["degree"], overlap["degree"])
    )
    assert overlap["verdict"] == baseline["verdict"]
    once_more = _reading(_invoke(repo, overlapping_user, agent_path, candidates))
    assert once_more == overlap, "the overlapping-user leg is not deterministic (C-27)"


def test_one_key_held_by_several_agent_items_counts_once(tmp_path):
    extra = [_item("topic-0", "notes.md", "observed"), _item("topic-0", "notes.md", "observed")]
    repo, user, agent, candidates = _scenario(
        tmp_path, _user(), _agent(2, extra=extra), []
    )
    payload = _reading(_invoke(repo, user, agent, candidates))
    assert payload["degree"] == 2, (
        "repeated agent items for one key raised the degree to %r; the metric counts distinct "
        "keys (grounding-gap-keys, FR-013)" % payload["degree"]
    )


@pytest.mark.parametrize("category", ("efficiency", "safety"))
def test_admission_leg_accepts_the_category_under_bounded_max(tmp_path, category):
    threshold = _layer_threshold()
    repo, user, agent, candidates = _scenario(
        tmp_path,
        _user(),
        _agent(threshold),
        [_cand("c1", category=category, element="alpha")],
        name="admit-" + category,
    )
    payload = _reading(_invoke(repo, user, agent, candidates))
    assert payload["verdict"] == _layer_verdicts()[2], (
        "the admission leg at degree %d reads %r; bounded-max is required"
        % (threshold, payload["verdict"])
    )
    row = _rows(payload)["c1"]
    assert row["disposition"] == "accepted", (
        "the %s admission leg was not accepted at bounded-max (C-14): %r" % (category, row)
    )
    applied = payload["disclosure"]["applied_deltas"]
    assert len(applied) == 1 and applied[0]["category"] == category, (
        "the admission leg is not disclosed with its category: %r (C-25)" % applied
    )
    assert applied[0]["bound_index"] == 1
    assert payload["disclosure"]["no_over_delivery"] is None


def test_bounded_max_with_zero_accepted_candidates_still_carries_a_degree(tmp_path):
    threshold = _layer_threshold()
    repo, user, agent, candidates = _scenario(
        tmp_path, _user(), _agent(threshold), [_cand("c1", element="zeta")]
    )
    payload = _reading(_invoke(repo, user, agent, candidates))
    assert payload["verdict"] == _layer_verdicts()[2], (
        "the zero-accepted bounded-max leg reads %r (FR-013)" % payload["verdict"]
    )
    assert payload["degree"] == threshold, (
        "the zero-accepted bounded-max leg reads degree %r, expected %d (FR-013)"
        % (payload["degree"], threshold)
    )
    assert payload["reason"] == _layer_reasons()[1]
    assert payload["disclosure"]["applied_deltas"] == [], (
        "the zero-accepted leg landed a delta: %r" % payload["disclosure"]["applied_deltas"]
    )


def test_bound_applies_to_bounded_max_too(tmp_path):
    threshold = _layer_threshold()
    cap = _layer_cap()
    assert cap + 1 <= len(USER_KEYS), (
        "the bounded-max bound leg needs more than cap=%d user keys" % cap
    )
    candidates = [
        _cand("c-%d" % index, element=key)
        for index, key in enumerate(USER_KEYS[: cap + 1])
    ]
    repo, user, agent, candidates_path = _scenario(
        tmp_path,
        _user(keys=USER_KEYS, explicit=()),
        _agent(threshold),
        candidates,
        name="bound-bounded-max",
    )
    payload = _reading(_invoke(repo, user, agent, candidates_path))
    assert payload["verdict"] == _layer_verdicts()[2]
    rows = payload["candidates"]
    assert [row["disposition"] for row in rows[:cap]] == ["accepted"] * cap
    assert (rows[cap]["disposition"], rows[cap]["reason"]) == (
        "rejected", "beyond-step-bound"
    ), (
        "bounded-max bypassed the per-run cap: candidate %r reads %r (C-03/C-14)"
        % (rows[cap]["candidate"], rows[cap])
    )
    assert len(payload["disclosure"]["applied_deltas"]) == cap


# --------------------------------------------------------------------------- #
# C-26 / C-27 — both faces, one closed field set, byte-identical repeats
# --------------------------------------------------------------------------- #
def _human_lines(proc):
    assert proc.returncode == 0, "the human face exited %d: %s" % (proc.returncode, proc.stderr)
    return proc.stdout.splitlines()


def _human_reading(proc):
    """Parse the human face back into the reading vocabulary (``null`` -> None, ``-`` -> [])."""
    lines = _human_lines(proc)
    reading = {}
    candidate_rows, applied_rows = [], []
    for line in lines:
        if line.startswith("candidate: "):
            parts = line.split(" | ")
            row = {}
            for part in parts:
                key, _, value = part.partition(": ")
                row[key.strip()] = value
            candidate_rows.append(row)
        elif line.startswith("applied_delta: "):
            body = line.split(": ", 1)[1]
            row = {}
            for part in body.split(" | "):
                key, _, value = part.partition("=")
                row[key.strip()] = value
            applied_rows.append(row)
        elif line.startswith("disclosure."):
            key, _, value = line.partition(": ")
            reading[key.strip()] = value
        elif line.startswith("candidates: "):
            reading["candidates_count"] = int(line.split(": ", 1)[1])
        else:
            key, _, value = line.partition(": ")
            reading[key.strip()] = value
    return reading, candidate_rows, applied_rows


def _plain(value):
    if value == "null":
        return None
    if value in ("", "-"):
        return []
    return value


def _plain_list(value):
    return [] if value in ("", "-") else value.split(", ")


def _plain_bound(value):
    return None if value == "null" else int(value)


def test_machine_face_carries_no_field_outside_the_closed_set(tmp_path):
    candidates = [
        _cand("c1"),
        _cand("c2", element="gamma", **{"class": "decision"}),
    ]
    repo, user, agent, candidates_path = _scenario(
        tmp_path, _user(), _agent(1), candidates
    )
    payload = _reading(_invoke(repo, user, agent, candidates_path))
    assert list(payload) == READING_FIELDS
    assert list(payload["disclosure"]) == ["applied_deltas", "no_over_delivery"]
    for row in payload["candidates"]:
        assert list(row) == CANDIDATE_FIELDS, (
            "a candidate row carries fields %r; the closed set is %r (C-26)"
            % (list(row), CANDIDATE_FIELDS)
        )
    for row in payload["disclosure"]["applied_deltas"]:
        assert list(row) == APPLIED_FIELDS, (
            "an applied delta carries fields %r; the closed set is %r (C-26)"
            % (list(row), APPLIED_FIELDS)
        )
    assert set(payload) == set(READING_FIELDS)
    assert set(payload["disclosure"]) == {"applied_deltas", "no_over_delivery"}


def test_both_report_faces_carry_the_same_closed_field_set(tmp_path):
    candidates = [_cand("c1"), _cand("c2", element="gamma", category="omission")]
    repo, user, agent, candidates_path = _scenario(
        tmp_path, _user(), _agent(1), candidates
    )
    machine = _invoke(repo, user, agent, candidates_path)
    payload = _reading(machine)

    human = _invoke(repo, user, agent, candidates_path, machine=False)
    lines = _human_lines(human)
    top_prefixes = (
        "evaluation_state:",
        "verdict:",
        "degree:",
        "reason:",
        "grounding_evidence:",
        "candidates:",
        "disclosure.applied_deltas:",
        "disclosure.no_over_delivery:",
    )
    for prefix in top_prefixes:
        assert any(line.startswith(prefix) for line in lines), (
            "the human face lacks the %r field (C-26)" % prefix
        )
    verdict_line = [line for line in lines if line.startswith("verdict:")][0]
    assert verdict_line == "verdict: %s" % payload["verdict"], (
        "the two faces disagree on the verdict: %r vs %r" % (verdict_line, payload["verdict"])
    )
    degree_line = [line for line in lines if line.startswith("degree:")][0]
    assert degree_line == "degree: %s" % payload["degree"]

    candidate_lines = [line for line in lines if line.startswith("candidate: ")]
    assert len(candidate_lines) == len(payload["candidates"]), (
        "the human face printed %d candidate rows, the machine face %d (C-26)"
        % (len(candidate_lines), len(payload["candidates"]))
    )
    for line, row in zip(candidate_lines, payload["candidates"]):
        parts = line.split(" | ")
        labels = [part.split(":", 1)[0].strip() for part in parts]
        assert labels == CANDIDATE_FIELDS, (
            "a human candidate row carries labels %r; expected %r (C-26)"
            % (labels, CANDIDATE_FIELDS)
        )
        assert list(row) == CANDIDATE_FIELDS, (
            "a machine candidate row carries keys %r; expected %r (C-26)"
            % (list(row), CANDIDATE_FIELDS)
        )

    applied_rows = payload["disclosure"]["applied_deltas"]
    applied_lines = [line for line in lines if line.startswith("applied_delta: ")]
    assert len(applied_lines) == len(applied_rows)
    for line, row in zip(applied_lines, applied_rows):
        pairs = line.split(": ", 1)[1].split(" | ")
        labels = [pair.split("=", 1)[0].strip() for pair in pairs]
        assert labels == APPLIED_FIELDS, (
            "a human applied line carries labels %r; expected %r (C-26)"
            % (labels, APPLIED_FIELDS)
        )
        assert list(row) == APPLIED_FIELDS, (
            "a machine applied row carries keys %r; expected %r (C-26)"
            % (list(row), APPLIED_FIELDS)
        )
    assert list(payload["disclosure"]) == ["applied_deltas", "no_over_delivery"], (
        "the disclosure block carries keys %r (C-26)" % list(payload["disclosure"])
    )
    for row in applied_rows:
        assert len(row) == len(APPLIED_FIELDS), "an applied delta lacks a field (C-25)"
    for row in payload["candidates"]:
        assert row["disposition"] in ("accepted", "rejected")


def test_report_faces_agree_on_the_full_closed_value_set(tmp_path):
    candidates = [
        _cand("c1"),
        _cand("c2", element="gamma", evidence=["missing.md"]),
        _cand("c3", element="delta", category="omission"),
    ]
    repo, user, agent, candidates_path = _scenario(
        tmp_path, _user(), _agent(1), candidates
    )
    machine = _invoke(repo, user, agent, candidates_path)
    payload = _reading(machine)
    human = _invoke(repo, user, agent, candidates_path, machine=False)
    parsed, candidate_rows, applied_rows = _human_reading(human)

    assert parsed["evaluation_state"] == payload["evaluation_state"]
    assert parsed["verdict"] == payload["verdict"]
    assert parsed["degree"] == str(payload["degree"])
    assert parsed["reason"] == payload["reason"]
    assert parsed["candidates_count"] == len(payload["candidates"]), (
        "the human face reports %r candidate rows, the machine face %r (C-26)"
        % (parsed["candidates_count"], len(payload["candidates"]))
    )
    assert parsed["disclosure.applied_deltas"] == str(
        len(payload["disclosure"]["applied_deltas"])
    )
    expected_sentence = payload["disclosure"]["no_over_delivery"]
    if expected_sentence is None:
        expected_sentence = "-"
    assert parsed["disclosure.no_over_delivery"] == expected_sentence, (
        "the two faces disagree on the disclosure sentence (C-26)"
    )

    assert len(candidate_rows) == len(payload["candidates"])
    for human_row, machine_row in zip(candidate_rows, payload["candidates"]):
        assert list(human_row) == CANDIDATE_FIELDS
        assert human_row["candidate"] == machine_row["candidate"]
        assert human_row["disposition"] == machine_row["disposition"]
        assert _plain(human_row["reason"]) == machine_row["reason"]
        assert human_row["category"] == machine_row["category"]
        assert human_row["class"] == machine_row["class"]
        assert human_row["element"] == machine_row["element"]
        assert human_row["change"] == machine_row["change"]
        assert _plain_list(human_row["evidence"]) == machine_row["evidence"], (
            "the two faces disagree on a candidate's evidence list (C-26)"
        )
        assert _plain_bound(human_row["bound_index"]) == machine_row["bound_index"]
        assert human_row["bearing"] == machine_row["bearing"]

    applied = payload["disclosure"]["applied_deltas"]
    assert len(applied_rows) == len(applied)
    for human_row, machine_row in zip(applied_rows, applied):
        assert list(human_row) == APPLIED_FIELDS
        for field in APPLIED_FIELDS:
            if field == "evidence":
                assert _plain_list(human_row[field]) == machine_row[field], (
                    "the two faces disagree on an applied delta's %r (C-26)" % field
                )
            elif field == "bound_index":
                assert _plain_bound(human_row[field]) == machine_row[field], (
                    "the two faces disagree on an applied delta's %r (C-26)" % field
                )
            else:
                assert human_row[field] == machine_row[field], (
                    "the two faces disagree on an applied delta's %r (C-26)" % field
                )


def test_disclosure_agrees_with_the_dispositions(tmp_path):
    candidates = [
        _cand("c1"),
        _cand("c2", element="gamma"),
        _cand("c3", element="delta", evidence=["missing.md"]),
        _cand("c4", element="epsilon", category="omission"),
    ]
    repo, user, agent, candidates_path = _scenario(
        tmp_path, _user(), _agent(1), candidates
    )
    payload = _reading(_invoke(repo, user, agent, candidates_path))
    accepted = [
        row for row in payload["candidates"] if row["disposition"] == "accepted"
    ]
    applied = payload["disclosure"]["applied_deltas"]
    assert [row["candidate"] for row in applied] == [row["candidate"] for row in accepted], (
        "the applied deltas do not match the accepted candidates in acceptance order: %r vs %r "
        "(C-25)" % ([row["candidate"] for row in applied],
                    [row["candidate"] for row in accepted])
    )
    assert [row["bound_index"] for row in applied] == list(range(1, len(applied) + 1))
    for applied_row, accepted_row in zip(applied, accepted):
        for field in ("category", "element", "change", "evidence", "bearing"):
            assert applied_row[field] == accepted_row[field], (
                "the disclosure field %r disagrees with the candidate row for %r (C-25)"
                % (field, accepted_row["candidate"])
            )
        assert applied_row["bound_index"] == accepted_row["bound_index"]
    rejected_ids = {
        row["candidate"] for row in payload["candidates"] if row["disposition"] == "rejected"
    }
    assert not rejected_ids & {row["candidate"] for row in applied}, (
        "a rejected candidate appears in applied_deltas (C-25)"
    )


def test_repeated_invocations_are_byte_identical_on_both_faces(tmp_path):
    repo, user, agent, candidates = _scenario(
        tmp_path, _user(), _agent(1), [_cand("c1"), _cand("c2", element="gamma")]
    )
    for machine in (True, False):
        first = _invoke(repo, user, agent, candidates, machine=machine)
        second = _invoke(repo, user, agent, candidates, machine=machine)
        assert first.returncode == second.returncode == 0
        assert first.stdout == second.stdout, (
            "two runs over identical inputs differ on the %s face (C-26)"
            % ("machine" if machine else "human")
        )
        assert first.stderr == second.stderr


def test_reading_leaks_no_timestamp_host_value_or_absolute_path(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    proc = _invoke(repo, user, agent, candidates)
    assert proc.returncode == 0
    combined = proc.stdout
    assert not re.search(r"\b\d{4}-\d{2}-\d{2}\b", combined), "a date entered the reading (C-27)"
    assert not re.search(r"\b\d{2}:\d{2}:\d{2}\b", combined), "a clock entered the reading (C-27)"
    host_values = [
        platform.system(), platform.machine(), platform.platform(),
        platform.node(), platform.python_version(),
    ]
    leaked = [value for value in host_values if value and value in combined]
    assert not leaked, "the reading printed host value(s) %r (C-27)" % leaked
    for path in (str(tmp_path), str(repo), str(user.parent)):
        assert path not in combined, "the reading printed the absolute path %r (C-27)" % path


def _mutant_engine_with_an_extra_field(tmp_path):
    """Copy the engine and its helpers, planting one out-of-schema field before validation."""
    engine_dir = tmp_path / "engine"
    engine_dir.mkdir()
    source = _require_engine().read_text(encoding="utf-8")
    pattern = re.compile(
        r"(?m)^([ \t]*)([A-Za-z_]\w*)\s*=\s*_assess\([^\n]*\)\s*$"
    )
    match = pattern.search(source)
    assert match, (
        "the mutation seat moved: the engine no longer yields an `_assess(...)` reading "
        "variable to seed one out-of-schema field before validation (C-26)"
    )
    indent, variable = match.group(1), match.group(2)
    insertion = (
        "\n%s%s[\"seeded_extra\"] = \"outside-the-closed-schema\"" % (indent, variable)
    )
    mutant = source[:match.end()] + insertion + source[match.end():]
    mutant_engine = engine_dir / "mieb-assessment.py"
    mutant_engine.write_text(mutant, encoding="utf-8")
    for helper in ("declaration_reader.py", "script_interface_cli.py"):
        source_helper = ENGINE.parent / helper
        assert source_helper.is_file(), "the engine helper %s is absent" % helper
        shutil.copy2(source_helper, engine_dir / helper)
    return mutant_engine


def test_out_of_schema_reading_is_refused_naming_the_field_with_exit_two(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(1), [_cand("c1")])
    mutant = _mutant_engine_with_an_extra_field(tmp_path)
    control = _run(
        "--user-projection", user, "--agent-projection", agent,
        "--candidates", candidates, "--repo", repo, "--json",
    )
    assert control.returncode == 0, "the unmutated engine did not complete: %s" % control.stderr
    assert "seeded_extra" not in control.stdout

    def invoke(engine, machine):
        argv = [
            sys.executable, str(engine),
            "--user-projection", str(user),
            "--agent-projection", str(agent),
            "--candidates", str(candidates),
            "--repo", str(repo),
        ]
        if machine:
            argv.append("--json")
        return subprocess.run(argv, cwd=str(REPO_ROOT), capture_output=True, text=True)

    for machine in (True, False):
        proc = invoke(mutant, machine)
        assert proc.returncode == 2, (
            "an out-of-schema reading exited %d on the %s face; the input-error status is 2 "
            "(C-26)" % (proc.returncode, "machine" if machine else "human")
        )
        assert proc.stdout.strip() == "", (
            "the out-of-schema reading was rendered instead of refused (C-26): %r"
            % proc.stdout[:200]
        )
        assert "seeded_extra" in proc.stderr, (
            "the refusal does not name the offending field on stderr (C-26): %r" % proc.stderr
        )


# --------------------------------------------------------------------------- #
# C-45 — both fixture declaration shapes resolve to one reading
# --------------------------------------------------------------------------- #
def test_declaration_layer_resolves_in_the_source_and_mirror_fixture_shapes(tmp_path):
    user, agent = _user(), _agent(1)
    candidates = [_cand("c1")]
    source_repo, source_user, source_agent, source_candidates = _scenario(
        tmp_path, user, agent, candidates, shape="source", name="source"
    )
    mirror_repo, mirror_user, mirror_agent, mirror_candidates = _scenario(
        tmp_path, user, agent, candidates, shape="mirror", name="mirror"
    )
    source_payload = _reading(
        _invoke(source_repo, source_user, source_agent, source_candidates)
    )
    mirror_payload = _reading(
        _invoke(mirror_repo, mirror_user, mirror_agent, mirror_candidates)
    )
    assert source_payload == mirror_payload, (
        "the framework-source and .specify/shared fixture shapes produced different readings "
        "(C-45)"
    )


def test_identical_inputs_are_byte_identical_across_working_directories(tmp_path):
    repo, user, agent, candidates = _scenario(tmp_path, _user(), _agent(2), [_cand("c1")])
    argv = [
        sys.executable, str(ENGINE),
        "--user-projection", str(user),
        "--agent-projection", str(agent),
        "--candidates", str(candidates),
        "--repo", str(repo),
        "--json",
    ]
    _require_engine()
    first = subprocess.run(argv, cwd=str(REPO_ROOT), capture_output=True, text=True)
    workdir = tmp_path / "elsewhere"
    workdir.mkdir()
    second = subprocess.run(argv, cwd=str(workdir), capture_output=True, text=True)
    assert first.returncode == second.returncode == 0, (
        "an identical-input pair did not complete: %d / %d (C-27)"
        % (first.returncode, second.returncode)
    )
    assert first.stdout == second.stdout, (
        "two runs over identical inputs differ when the working directory changes (C-27)"
    )
    assert first.stderr == second.stderr


# --------------------------------------------------------------------------- #
# C-16 / C-28 — the degraded fixture family (16 trees instantiating 13 reasons)
# --------------------------------------------------------------------------- #
DEGRADED_CASES = (
    ("facts-missing", "facts-missing"),
    ("facts-unreadable", "facts-unreadable"),
    ("facts-incomplete", "facts-incomplete"),
    ("facts-invalid-unknown-member", "facts-invalid"),
    ("facts-invalid-non-integer", "facts-invalid"),
    ("facts-invalid-threshold-range", "facts-invalid"),
    ("facts-invalid-cap-range", "facts-invalid"),
    ("user-missing", "user-projection-missing"),
    ("user-unreadable", "user-projection-unreadable"),
    ("user-incomplete", "user-projection-incomplete"),
    ("agent-missing", "agent-projection-missing"),
    ("agent-unreadable", "agent-projection-unreadable"),
    ("agent-incomplete", "agent-projection-incomplete"),
    ("candidate-missing", "candidate-input-missing"),
    ("candidate-unreadable", "candidate-input-unreadable"),
    ("candidate-incomplete", "candidate-input-incomplete"),
)

DEGRADED_ROOT = REPO_ROOT / "tests" / "fixtures" / "mieb" / "degraded"
DEGRADED_INPUT_FILES = ("user.json", "agent.json", "candidates.json")

DEGRADED_MISSING = {
    "user-missing": "user.json",
    "agent-missing": "agent.json",
    "candidate-missing": "candidates.json",
}


def _degraded_case(case):
    case_dir = DEGRADED_ROOT / case
    assert case_dir.is_dir(), (
        "missing subject: the degraded fixture tree %r is absent under "
        "tests/fixtures/mieb/degraded/" % case
    )
    if case.startswith("facts-"):
        assert (case_dir / "repo").is_dir(), (
            "missing subject: the degraded tree %r carries no repo/ directory" % case
        )
    else:
        _require_layer()
    return case_dir


def _run_degraded(tmp_path, case, drop=(), machine=True, tag=""):
    """Assemble the case tree in tmp_path; ``drop`` names inputs passed as absent paths."""
    _require_engine()
    case_dir = _degraded_case(case)
    suffix = case + ("-" + tag if tag else "")
    repo = tmp_path / ("degraded-repo-" + suffix)
    if case.startswith("facts-"):
        shutil.copytree(case_dir / "repo", repo)
    else:
        shutil.copytree(LAYER / "shared", repo / "shared")
    inputs = tmp_path / ("degraded-inputs-" + suffix)
    inputs.mkdir()
    paths = {}
    for name in DEGRADED_INPUT_FILES:
        source = case_dir / name
        target = inputs / name
        if name not in drop and source.is_file():
            shutil.copy2(source, target)
        paths[name] = target
    return _invoke(
        repo, paths["user.json"], paths["agent.json"], paths["candidates.json"],
        machine=machine,
    )


def test_degraded_fixture_family_is_complete():
    assert (LAYER / FACT_REL).is_file(), (
        "missing subject: the fixture declaration layer is absent: %s" % (LAYER / FACT_REL)
    )
    for case, _ in DEGRADED_CASES:
        case_dir = DEGRADED_ROOT / case
        assert case_dir.is_dir(), (
            "missing subject: the degraded fixture tree %r is absent" % case
        )
        if case.startswith("facts-"):
            repo = case_dir / "repo"
            assert repo.is_dir(), "the %r tree carries no repo/ directory" % case
            fact = repo / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
            if case == "facts-missing":
                assert not (repo / "shared").exists(), (
                    "the facts-missing tree carries a declaration layer"
                )
            elif case == "facts-unreadable":
                assert fact.is_dir(), (
                    "the facts-unreadable tree must carry the entry as an unreadable path"
                )
            else:
                assert fact.is_file(), (
                    "the %r tree must carry a defective entry file" % case
                )
            for name in DEGRADED_INPUT_FILES:
                assert (case_dir / name).is_file(), (
                    "the %r facts tree is missing its %r input" % (case, name)
                )
        else:
            missing = DEGRADED_MISSING.get(case)
            for name in DEGRADED_INPUT_FILES:
                path = case_dir / name
                if name == missing:
                    assert not path.exists(), (
                        "the %r tree declares %r missing but ships it" % (case, name)
                    )
                else:
                    assert path.is_file(), (
                        "the %r tree is missing its %r input" % (case, name)
                    )


def test_degraded_roster_covers_every_not_evaluated_reason():
    declared = [str(member) for member in _layer_statement()["not_evaluated_reasons"]]
    assert len(DEGRADED_CASES) == 16, (
        "the degraded fixture roster carries %d trees; sixteen are authored (E-12)"
        % len(DEGRADED_CASES)
    )
    covered = {reason for _, reason in DEGRADED_CASES}
    assert len(declared) == 13 and covered == set(declared), (
        "the degraded roster covers %r; the entry's closed not-evaluated set is %r (C-15)"
        % (sorted(covered), sorted(declared))
    )


@pytest.mark.parametrize("case,reason", DEGRADED_CASES)
def test_degraded_fixture_family_reads_fail_closed(tmp_path, case, reason):
    proc = _run_degraded(tmp_path, case)
    _degraded(proc, reason)


def test_degradation_precedence_facts_before_user_on_the_fixture_family(tmp_path):
    proc = _run_degraded(
        tmp_path, "facts-invalid-threshold-range", drop=DEGRADED_INPUT_FILES
    )
    _degraded(proc, "facts-invalid")


def test_degradation_precedence_runs_facts_user_agent_candidate(tmp_path):
    proc = _run_degraded(
        tmp_path, "candidate-incomplete", drop=DEGRADED_INPUT_FILES, tag="user-gate"
    )
    _degraded(proc, "user-projection-missing")
    proc = _run_degraded(
        tmp_path, "candidate-incomplete", drop=("agent.json", "candidates.json"),
        tag="agent-gate",
    )
    _degraded(proc, "agent-projection-missing")
    proc = _run_degraded(
        tmp_path, "candidate-incomplete", drop=("candidates.json",), tag="candidate-gate"
    )
    _degraded(proc, "candidate-input-missing")


def test_degradation_precedence_mixed_stage_defects_pick_the_earliest_document(tmp_path):
    proc = _run_degraded(
        tmp_path, "user-incomplete", drop=("candidates.json",), tag="user-parse"
    )
    _degraded(proc, "user-projection-incomplete")
    proc = _run_degraded(
        tmp_path, "user-incomplete", drop=("agent.json",), tag="user-parse-agent-load"
    )
    _degraded(proc, "user-projection-incomplete")
    proc = _run_degraded(
        tmp_path, "agent-incomplete", drop=("candidates.json",), tag="agent-parse"
    )
    _degraded(proc, "agent-projection-incomplete")
    proc = _run_degraded(
        tmp_path, "agent-incomplete", drop=("user.json",), tag="user-load"
    )
    _degraded(proc, "user-projection-missing")


def test_a_degraded_run_is_never_rendered_as_off(tmp_path):
    proc = _run_degraded(tmp_path, "user-missing", tag="machine")
    _degraded(proc, "user-projection-missing")

    human = _run_degraded(tmp_path, "user-missing", machine=False, tag="human")
    assert human.returncode == 2, "the human degraded face exited %d (C-28)" % human.returncode
    lines = [line.strip() for line in human.stdout.splitlines()]
    assert "evaluation_state: not_evaluated" in lines, (
        "the human face does not read evaluation_state: not_evaluated: %r" % lines
    )
    assert "verdict: null" in lines, (
        "the human face renders a degraded run with a verdict; it must read verdict: null "
        "(C-16)" % lines
    )
    assert "verdict: off" not in lines, (
        "a degraded run was rendered as the off verdict (C-16)"
    )
