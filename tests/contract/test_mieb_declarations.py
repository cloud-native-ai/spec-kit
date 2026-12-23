"""Contract guard — the MIEB activation facts entry and every declared domain (C-10 / C-17).

Red-first: authored before ``shared/declarations/facts/mieb-activation.yaml`` exists (T015)
and before the owner document exists (T014). Every leg fails on the missing subject itself — a
named assertion on the absent entry or owner document — never on an import error: this module
imports the declaration layer only through ``declaration_reader`` and runs the engine only as a
subprocess (C-42).

Legs and their clauses:

- C-10 — the entry exists at ``shared/declarations/facts/mieb-activation.yaml`` and its
  runtime mirror, carries the five mandatory keys, parses through
  ``declaration_reader.load_fact``, and names the engine and this guard as its consumers.
- C-10 / C-14 / C-15 — the statement owns exactly the eleven declared domains, each with no
  member outside its closed set; the per-verdict allowance, the degree metric and threshold,
  the per-run cap, the projection field set, the class and disposition domains and the three
  reason sets are pinned to the contracts' closed sets (a literal pinned in a test).
- C-10 — the production values stay the calibration source for the T004 fixture layer
  (direction: entry -> fixture); calibration pinned at 3 / 3.
- C-10 / C-14 — the entry's category universe equals the owner document's five member
  headings and its verdict list equals the owner's three (the two faces agree).
- C-17 — the engine source carries no literal member of the verdict, state, category, class,
  disposition or reason domains and no copy of the threshold or cap values; the one documented
  fail-closed vocabulary block (``FALLBACK_STATE`` / ``FALLBACK_FACTS_REASONS``, exactly two
  lines) is the only exception, and the evaluated path reads the reading reason from the entry.
- C-16 / C-17 — out-of-range threshold/cap, non-integer values, unknown metric and
  member-set-inconsistent verdict lists degrade to ``facts-invalid``.
- C-17 — the mutation drills: a copy of the layer in a temporary root changes the judgement
  when ``bounded_max_at`` moves (verdict changes) and when ``per_run_cap`` moves (candidate
  disposition changes, verdict unchanged), with the engine source bytes unchanged.
"""
from __future__ import annotations

import ast
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
ENTRY = REPO_ROOT / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
MIRROR = (
    REPO_ROOT / ".specify" / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
)
LAYER = REPO_ROOT / "tests" / "fixtures" / "mieb" / "layer"
FIXTURE_ENTRY = (
    LAYER / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
)
FIXTURE_MIRROR = (
    LAYER / ".specify" / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
)
SCENARIOS = REPO_ROOT / "tests" / "fixtures" / "mieb" / "scenarios"
DEGRADED_ROOT = REPO_ROOT / "tests" / "fixtures" / "mieb" / "degraded"
MUTATIONS = REPO_ROOT / "tests" / "fixtures" / "mieb" / "mutations"
OWNER = REPO_ROOT / "shared" / "definitions" / "mieb-definitions.md"
ENGINE = REPO_ROOT / "scripts" / "python" / "mieb-assessment.py"
READER = REPO_ROOT / "scripts" / "python" / "declaration_reader.py"

MANDATORY_KEYS = ("fact", "kind", "statement", "consumers", "former_carriers")
CONSUMERS = (
    "scripts/python/mieb-assessment.py",
    "tests/contract/test_mieb_declarations.py",
)

#: The declared domains, pinned to the contracts' closed sets (C-10, C-14, C-15).
VERDICTS = ("off", "small", "bounded-max")
EVALUATION_STATES = ("evaluated", "not_evaluated")
CATEGORIES = ("typo", "omission", "semantic-error", "efficiency", "safety")
REPAIR_CATEGORIES = ("typo", "omission", "semantic-error")
ALLOWANCE = {
    "off": (),
    "small": REPAIR_CATEGORIES,
    "bounded-max": CATEGORIES,
}
ITEM_STATES = ("observed", "missing", "unreadable")
PROJECTION_FIELDS = ("items", "explicit_decisions")
ITEM_FIELDS = ("key", "source", "state")
CANDIDATE_CLASSES = ("correction", "decision")
DISPOSITIONS = ("accepted", "rejected")
READING_REASONS = ("no-grounding", "grounding-available")
REJECTION_REASONS = (
    "decision-not-eligible",
    "outside-delta-set",
    "not-in-user-scope",
    "reverses-explicit-decision",
    "duplicate-element",
    "no-grounding-evidence",
    "beyond-category-allowance",
    "beyond-step-bound",
)
NOT_EVALUATED_REASONS = (
    "facts-missing",
    "facts-unreadable",
    "facts-incomplete",
    "facts-invalid",
    "user-projection-missing",
    "user-projection-unreadable",
    "user-projection-incomplete",
    "agent-projection-missing",
    "agent-projection-unreadable",
    "agent-projection-incomplete",
    "candidate-input-missing",
    "candidate-input-unreadable",
    "candidate-input-incomplete",
)
STATEMENT_KEYS = (
    "verdicts",
    "evaluation_states",
    "category_allowance",
    "degree",
    "small_step",
    "projection",
    "candidate_classes",
    "dispositions",
    "reading_reasons",
    "rejection_reasons",
    "not_evaluated_reasons",
)

#: The engine's documented fail-closed vocabulary block: the one sanctioned exception to
#: C-17, because a configuration that cannot be read cannot declare the vocabulary naming its
#: own absence.
FALLBACK_STATES = ("FALLBACK_STATE", "FALLBACK_FACTS_REASONS")
FALLBACK_FACT_REASONS = (
    "facts-missing",
    "facts-unreadable",
    "facts-incomplete",
    "facts-invalid",
)

_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
_TOKEN_BOUNDARY = r"(?<![A-Za-z0-9_-])%s(?![A-Za-z0-9_-])"

#: The facts-invalid degraded fixture trees (all instantiate the thirteenth reason).
FACTS_INVALID_TREES = (
    "facts-invalid-threshold-range",
    "facts-invalid-cap-range",
    "facts-invalid-non-integer",
    "facts-invalid-unknown-member",
)
VERDICT_MUTATIONS = ("verdicts-two.yaml", "verdicts-four.yaml")


# --------------------------------------------------------------------------- #
# red-first subject loaders (named failures, never import errors)
# --------------------------------------------------------------------------- #
def _require_entry():
    assert ENTRY.is_file(), (
        "missing subject: shared/declarations/facts/mieb-activation.yaml is absent; the T009 "
        "declarations guard has no subject until the entry is authored (T015)"
    )
    return ENTRY


def _require_owner():
    assert OWNER.is_file(), (
        "missing subject: shared/definitions/mieb-definitions.md is absent; the two-face "
        "consistency legs have no subject until the owner document is authored (T014)"
    )
    return OWNER


def _require_engine():
    assert ENGINE.is_file(), (
        "missing subject: scripts/python/mieb-assessment.py is absent; the engine scans and "
        "drills have no subject until the engine is authored (T017+)"
    )
    return ENGINE


def _reader_module():
    assert READER.is_file(), "missing subject: declaration_reader.py is absent: %s" % READER
    spec = importlib.util.spec_from_file_location("mieb_declaration_reader", READER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _fact():
    """The production fact body through ``declaration_reader.load_fact`` (C-10's read surface)."""
    _require_entry()
    reader = _reader_module()
    try:
        return reader.load_fact(str(REPO_ROOT), "mieb-activation")
    except Exception as exc:  # DeclarationError / OSError — the entry is unreadable
        pytest.fail(
            "the production fact does not load through declaration_reader.load_fact: %s" % exc
        )


def _statement():
    return _fact()["body"]["statement"]


def _fixture_statement():
    assert FIXTURE_ENTRY.is_file(), (
        "missing subject: the fixture declaration layer is absent: %s" % FIXTURE_ENTRY
    )
    reader = _reader_module()
    try:
        return reader.load_fact(str(LAYER), "mieb-activation")["body"]["statement"]
    except Exception as exc:  # DeclarationError / OSError — the fixture layer is unreadable
        pytest.fail("the fixture declaration layer does not load through declaration_reader: %s"
                    % exc)


def _owner_text():
    _require_owner()
    return OWNER.read_text(encoding="utf-8")


def _owner_section_subheadings(text, title_pattern):
    sections = []
    title = None
    body = []
    for line in text.splitlines():
        if line.startswith("## ") and not line.startswith("### "):
            if title is not None:
                sections.append((title, "\n".join(body)))
            title = line[3:].strip()
            body = []
        elif title is not None:
            body.append(line)
    if title is not None:
        sections.append((title, "\n".join(body)))
    for section_title, section_body in sections:
        if re.search(title_pattern, section_title, re.IGNORECASE):
            headings = []
            for line in section_body.splitlines():
                match = _HEADING_RE.match(line)
                if match and len(match.group(1)) >= 3:
                    headings.append(match.group(2).strip())
            return headings
    raise AssertionError(
        "missing subject: the owner document has no %r section (C-01)" % title_pattern
    )


def _matched_heading_tokens(titles, tokens):
    matched = []
    for title in titles:
        hits = [
            token
            for token in tokens
            if re.search(_TOKEN_BOUNDARY % re.escape(token), title, re.IGNORECASE)
        ]
        if len(hits) > 1:
            raise AssertionError(
                "the heading %r names more than one member token %r (C-01)" % (title, hits)
            )
        matched.extend(hits)
    return matched


def _as_int(value):
    assert not isinstance(value, bool), "a declared integer is a boolean: %r" % (value,)
    if isinstance(value, int):
        return value
    text = str(value).strip()
    assert text.isdigit(), "a declared integer is not digit-shaped: %r" % (value,)
    return int(text)


# --------------------------------------------------------------------------- #
# C-10 — existence, keys and the reader parse
# --------------------------------------------------------------------------- #
def test_entry_exists_at_source_and_mirror_and_parses_through_the_reader():
    _require_entry()
    assert MIRROR.is_file(), (
        "missing subject: the runtime mirror .specify/shared/declarations/facts/"
        "mieb-activation.yaml is absent; it is projected by sync-mirrors.py --write, never "
        "hand-edited (C-10)"
    )
    assert ENTRY.read_bytes() == MIRROR.read_bytes(), (
        "the facts entry and its runtime mirror differ; the mirror is generated by "
        "sync-mirrors.py and the pair must be byte-identical (C-10)"
    )
    body = _fact()["body"]
    missing = [key for key in MANDATORY_KEYS if key not in body]
    assert not missing, "the facts entry lacks mandatory key(s) %r (C-10)" % missing


def test_entry_metadata_is_pinned():
    body = _fact()["body"]
    assert str(body.get("fact", "")).strip() == "mieb-activation"
    assert str(body.get("kind", "")).strip() == "mapping"
    assert isinstance(body.get("statement"), dict) and body["statement"], (
        "the entry carries no non-empty statement mapping (C-10)"
    )
    assert tuple(body.get("consumers") or ()) == CONSUMERS, (
        "the entry's consumers are %r; expected %r (C-10)"
        % (tuple(body.get("consumers") or ()), CONSUMERS)
    )
    assert isinstance(body.get("former_carriers"), list), (
        "the entry declares former_carriers %r; a list is required (C-10)"
        % body.get("former_carriers")
    )


# --------------------------------------------------------------------------- #
# C-10 / C-14 / C-15 — every declared domain is closed
# --------------------------------------------------------------------------- #
def test_statement_owns_exactly_the_declared_domains():
    statement = _statement()
    assert set(statement) == set(STATEMENT_KEYS), (
        "the entry's statement keys are %r; the closed set is %r (C-10)"
        % (sorted(statement), sorted(STATEMENT_KEYS))
    )
    assert list(statement["verdicts"]) == list(VERDICTS), "the verdict domain is not the pinned set"
    assert list(statement["evaluation_states"]) == list(EVALUATION_STATES), (
        "the evaluation-state domain is not the pinned set"
    )
    assert list(statement["candidate_classes"]) == list(CANDIDATE_CLASSES)
    assert list(statement["dispositions"]) == list(DISPOSITIONS)
    assert list(statement["reading_reasons"]) == list(READING_REASONS)
    assert list(statement["rejection_reasons"]) == list(REJECTION_REASONS), (
        "the rejection-reason set is not the declared eight-token order (C-15)"
    )
    assert list(statement["not_evaluated_reasons"]) == list(NOT_EVALUATED_REASONS), (
        "the not-evaluated-reason set is not the declared thirteen-token order (C-15)"
    )


def test_category_allowance_is_closed_per_verdict():
    allowance = _statement()["category_allowance"]
    assert list(allowance) == list(VERDICTS), (
        "the allowance's verdict keys are %r; the verdict domain order is %r (C-14)"
        % (list(allowance), list(VERDICTS))
    )
    for verdict in VERDICTS:
        values = tuple(str(member) for member in allowance[verdict])
        assert values == ALLOWANCE[verdict], (
            "the %r allowance is %r; the closed allowance is %r (C-14)"
            % (verdict, values, ALLOWANCE[verdict])
        )
    universe = []
    for verdict in VERDICTS:
        for member in allowance[verdict]:
            if member not in universe:
                universe.append(member)
    assert tuple(universe) == CATEGORIES, (
        "the category universe (the union of the allowance values) is %r; the closed five are %r"
        % (tuple(universe), CATEGORIES)
    )


def test_degree_and_small_step_domains_are_integer_bounded():
    statement = _statement()
    degree = statement["degree"]
    assert isinstance(degree, dict) and set(degree) == {"metric", "bounded_max_at"}, (
        "degree carries %r; expected exactly metric + bounded_max_at (C-10)" % (degree,)
    )
    assert str(degree["metric"]).strip() == "grounding-gap-keys", (
        "the declared metric identifier is %r; the one named algorithm is grounding-gap-keys"
        % degree["metric"]
    )
    assert _as_int(degree["bounded_max_at"]) >= 2, (
        "bounded_max_at is below its declared domain minimum 2 (FR-011)"
    )
    small_step = statement["small_step"]
    assert isinstance(small_step, dict) and "per_run_cap" in small_step, (
        "small_step carries %r; the per-run cap is its required member (C-03)"
    )
    assert _as_int(small_step["per_run_cap"]) >= 1, (
        "per_run_cap is below its declared domain minimum 1 (FR-005)"
    )


def test_projection_domains_are_closed():
    projection = _statement()["projection"]
    assert isinstance(projection, dict) and set(projection) == {
        "fields", "item_fields", "item_states"
    }, "projection carries %r; expected fields/item_fields/item_states (C-11)" % (projection,)
    assert tuple(projection["fields"]) == PROJECTION_FIELDS
    assert tuple(projection["item_fields"]) == ITEM_FIELDS
    assert tuple(projection["item_states"]) == ITEM_STATES


def test_calibration_is_pinned_at_three_and_three():
    assert FIXTURE_ENTRY.is_file(), (
        "missing subject: the fixture declaration layer is absent: %s" % FIXTURE_ENTRY
    )
    assert FIXTURE_MIRROR.is_file(), (
        "missing subject: the fixture mirror-shape declaration is absent: %s" % FIXTURE_MIRROR
    )
    assert FIXTURE_ENTRY.read_bytes() == FIXTURE_MIRROR.read_bytes(), (
        "the two fixture layer shapes are not byte-identical (C-10/C-45)"
    )
    production = _statement()
    fixture = _fixture_statement()
    assert _as_int(production["degree"]["bounded_max_at"]) == 3, (
        "the production bounded_max_at is not the authored calibration 3 (C-10)"
    )
    assert _as_int(production["small_step"]["per_run_cap"]) == 3, (
        "the production per_run_cap is not the authored calibration 3 (C-10)"
    )
    assert _as_int(fixture["degree"]["bounded_max_at"]) == 3, (
        "the fixture bounded_max_at is not the authored calibration 3 (C-10)"
    )
    assert _as_int(fixture["small_step"]["per_run_cap"]) == 3, (
        "the fixture per_run_cap is not the authored calibration 3 (C-10)"
    )


def test_production_values_pin_the_fixture_calibration():
    assert FIXTURE_ENTRY.is_file(), (
        "missing subject: the fixture declaration layer is absent: %s" % FIXTURE_ENTRY
    )
    fixture = _fixture_statement()
    production = _statement()
    assert _as_int(production["degree"]["bounded_max_at"]) == _as_int(
        fixture["degree"]["bounded_max_at"]
    ), (
        "the production threshold and the fixture's differ; calibration direction is "
        "entry -> fixture (C-10)"
    )
    assert _as_int(production["small_step"]["per_run_cap"]) == _as_int(
        fixture["small_step"]["per_run_cap"]
    ), "the production cap and the fixture's differ; calibration direction is entry -> fixture"


# --------------------------------------------------------------------------- #
# C-10 / C-14 — the two faces agree: entry universe vs owner headings
# --------------------------------------------------------------------------- #
def test_entry_category_universe_equals_the_owner_member_headings():
    allowance = _statement()["category_allowance"]
    universe = []
    for verdict in VERDICTS:
        for member in allowance[verdict]:
            if member not in universe:
                universe.append(member)
    headings = _owner_section_subheadings(_owner_text(), r"(?i)delta set|增量集")
    matched = _matched_heading_tokens(headings, universe)
    assert tuple(matched) == tuple(universe), (
        "the owner's five member headings are %r; the entry's category universe is %r (C-01, "
        "C-02: the two faces must agree)" % (tuple(matched), tuple(universe))
    )


def test_entry_verdict_list_equals_the_owner_verdict_headings():
    verdicts = [str(v) for v in _statement()["verdicts"]]
    headings = _owner_section_subheadings(_owner_text(), r"(?i)verdict|判决")
    matched = _matched_heading_tokens(headings, verdicts)
    assert tuple(matched) == tuple(verdicts), (
        "the owner's verdict headings are %r; the entry's verdict domain is %r (C-14)"
        % (tuple(matched), tuple(verdicts))
    )


# --------------------------------------------------------------------------- #
# C-17 — the engine carries no literal copy of the declared domains
# --------------------------------------------------------------------------- #
def _docstring_nodes(tree):
    docstrings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = getattr(node, "body", [])
            if (
                body
                and isinstance(body[0], ast.Expr)
                and isinstance(body[0].value, ast.Constant)
                and isinstance(body[0].value.value, str)
            ):
                docstrings.add(id(body[0].value))
    return docstrings


def _fallback_lines(tree):
    lines = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id in FALLBACK_STATES:
                    lines[target.id] = node
    return lines


def test_engine_carries_no_declared_domain_literal_or_cap():
    source = _require_engine().read_text(encoding="utf-8")
    threshold = _as_int(_statement()["degree"]["bounded_max_at"])
    cap = _as_int(_statement()["small_step"]["per_run_cap"])
    tree = ast.parse(source)
    docstrings = _docstring_nodes(tree)
    fallback_line_numbers = {
        node.lineno for node in _fallback_lines(tree).values()
    }
    tokens = {
        "verdict": VERDICTS,
        "evaluation-state": EVALUATION_STATES,
        "category": CATEGORIES,
        "class": CANDIDATE_CLASSES,
        "disposition": DISPOSITIONS,
        "reading-reason": READING_REASONS,
        "rejection-reason": REJECTION_REASONS,
        "not-evaluated-reason": NOT_EVALUATED_REASONS,
    }
    offenders = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Constant) and isinstance(node.value, str)):
            continue
        if id(node) in docstrings or node.lineno in fallback_line_numbers:
            continue
        for domain, members in tokens.items():
            for member in members:
                if re.search(_TOKEN_BOUNDARY % re.escape(member), node.value, re.IGNORECASE):
                    offenders.append((domain, member, node.lineno, node.value[:60]))
    assert not offenders, (
        "the engine carries literal domain copies outside the one documented fail-closed "
        "vocabulary block (C-17): %r" % offenders
    )

    declared_values = {threshold, cap}
    numeric_hits = []
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Constant)
            and isinstance(node.value, (int, float))
            and not isinstance(node.value, bool)
        ):
            if any(float(node.value) == float(value) for value in declared_values):
                numeric_hits.append((node.lineno, node.value))
    assert not numeric_hits, (
        "the engine carries the declared threshold/cap value(s) %r as numeric literals (C-17): %r"
        % (sorted(declared_values), numeric_hits)
    )
    assert "declaration_reader" in source and "load_fact" in source, (
        "the engine's read point is not declaration_reader.load_fact (C-10/C-17)"
    )


def test_the_fallback_block_is_the_only_exemption_and_is_named():
    source = _require_engine().read_text(encoding="utf-8")
    tree = ast.parse(source)
    fallback = _fallback_lines(tree)
    assert set(fallback) == set(FALLBACK_STATES), (
        "the engine's fail-closed vocabulary block is %r; the documented exception is exactly "
        "FALLBACK_STATE + FALLBACK_FACTS_REASONS (C-17)" % sorted(fallback)
    )
    line_numbers = sorted({node.lineno for node in fallback.values()})
    assert len(line_numbers) == 2, (
        "the fail-closed vocabulary block spans %d source lines; it is exactly two lines (C-17): "
        "%r" % (len(line_numbers), line_numbers)
    )
    for node in fallback.values():
        assert node.end_lineno == node.lineno, (
            "a fail-closed vocabulary constant spans multiple lines; the block is exactly two "
            "lines (C-17)"
        )
    state_strings = [
        part.value
        for part in ast.walk(fallback["FALLBACK_STATE"].value)
        if isinstance(part, ast.Constant) and isinstance(part.value, str)
    ]
    assert state_strings == ["not_evaluated"], (
        "FALLBACK_STATE carries %r; it names the single not_evaluated token (C-17)"
        % state_strings
    )
    reason_strings = [
        part.value
        for part in ast.walk(fallback["FALLBACK_FACTS_REASONS"].value)
        if isinstance(part, ast.Constant) and isinstance(part.value, str)
    ]
    assert len(reason_strings) == 4 and set(reason_strings) == set(
        FALLBACK_FACT_REASONS
    ), (
        "FALLBACK_FACTS_REASONS carries %r; it names the four facts-* reasons (C-17)"
        % reason_strings
    )
    declared = {str(member) for member in _fixture_statement()["not_evaluated_reasons"]}
    assert set(reason_strings) <= declared, (
        "the fallback reasons %r are outside the entry's closed not-evaluated set (C-17)"
        % reason_strings
    )


# --------------------------------------------------------------------------- #
# C-17 — engine subprocess helpers for the evaluated-path and drill legs
# --------------------------------------------------------------------------- #
def _write_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def _user(keys=("alpha", "beta"), explicit=()):
    return {
        "items": [
            {"key": key, "source": "user-message", "state": "observed"} for key in keys
        ],
        "explicit_decisions": list(explicit),
    }


def _agent(keys=("topic-0",), source="notes.md"):
    return {
        "items": [
            {"key": key, "source": source, "state": "observed"} for key in keys
        ]
    }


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


def _run_raw(repo, box, machine=True):
    _require_engine()
    argv = [
        sys.executable, str(ENGINE),
        "--user-projection", str(box / "user.json"),
        "--agent-projection", str(box / "agent.json"),
        "--candidates", str(box / "candidates.json"),
        "--repo", str(repo),
    ]
    if machine:
        argv.append("--json")
    return subprocess.run(argv, cwd=str(REPO_ROOT), capture_output=True, text=True)


def _degraded(proc, reason):
    assert proc.returncode == 2, (
        "the degraded run exited %d, expected 2 (C-16/C-28): %s"
        % (proc.returncode, proc.stderr)
    )
    try:
        payload = json.loads(proc.stdout)
    except ValueError:
        pytest.fail("the degraded run printed no JSON reading: %r" % proc.stdout[:200])
    assert payload.get("evaluation_state") == "not_evaluated", (
        "the degraded reading reports state %r, expected not_evaluated (C-16)"
        % payload.get("evaluation_state")
    )
    assert payload.get("verdict") is None and payload.get("degree") is None, (
        "a degraded reading carries verdict/degree %r/%r; both must be null (C-16)"
        % (payload.get("verdict"), payload.get("degree"))
    )
    assert payload.get("reason") == reason, (
        "the degraded reason is %r, expected %r (C-16)" % (payload.get("reason"), reason)
    )
    assert payload.get("candidates") == [], (
        "a degraded reading accepted candidate rows: %r (C-16)" % payload.get("candidates")
    )
    assert payload.get("grounding_evidence") == [], (
        "a degraded reading carries grounding evidence (C-16)"
    )
    assert payload.get("disclosure") == {
        "applied_deltas": [], "no_over_delivery": None
    }, (
        "a degraded disclosure is %r; expected empty applied_deltas and a null sentence (C-16)"
        % payload.get("disclosure")
    )
    return payload


def _stage_layer_repo(tmp_path, name):
    assert FIXTURE_ENTRY.is_file(), (
        "missing subject: the fixture declaration layer is absent: %s" % FIXTURE_ENTRY
    )
    repo = tmp_path / ("repo-" + name)
    shutil.copytree(LAYER / "shared", repo / "shared")
    return repo


def test_evaluated_path_reads_reading_reasons_from_the_entry_not_the_fallback(tmp_path):
    _require_engine()
    repo = _stage_layer_repo(tmp_path, "entry-reason")
    (repo / "notes.md").write_text("the local notes record the defect\n", encoding="utf-8")
    entry = repo / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
    text = entry.read_text(encoding="utf-8")
    mutated, count = re.subn(
        r"(?m)^(\s*-\s*)grounding-available\s*$", r"\g<1>entry-reading-reason", text
    )
    assert count == 1, (
        "the copied entry carries no single grounding-available line to mutate (entry read at "
        "drill time)"
    )
    entry.write_text(mutated, encoding="utf-8")
    box = tmp_path / "box-entry-reason"
    box.mkdir()
    _write_json(box / "user.json", _user())
    _write_json(box / "agent.json", _agent(("topic-0",)))
    _write_json(box / "candidates.json", [])
    proc = _run_raw(repo, box)
    assert proc.returncode == 0, (
        "the evaluated-path run exited %d, expected 0 (C-28): %s" % (proc.returncode, proc.stderr)
    )
    reading = json.loads(proc.stdout)
    assert reading["reason"] == "entry-reading-reason", (
        "the evaluated path emitted reason %r instead of the entry-declared reading reason; the "
        "fail-closed fallback must never be consulted on evaluated paths (C-17)"
        % reading["reason"]
    )
    assert reading["verdict"] == str(_fixture_statement()["verdicts"][1]), (
        "the verdict %r does not follow the evaluated degree relation" % reading["verdict"]
    )


# --------------------------------------------------------------------------- #
# C-16 / C-17 — out-of-range, non-integer, unknown member, member-set mismatch
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("tree", FACTS_INVALID_TREES)
def test_out_of_range_non_integer_and_unknown_member_degrade_to_facts_invalid(tmp_path, tree):
    _require_engine()
    source = DEGRADED_ROOT / tree
    assert source.is_dir(), "missing subject: degraded fixture tree %r is absent" % tree
    repo = tmp_path / ("repo-" + tree)
    shutil.copytree(source / "repo", repo)
    box = tmp_path / ("box-" + tree)
    box.mkdir()
    for name in ("user.json", "agent.json", "candidates.json"):
        shutil.copy2(source / name, box / name)
    proc = _run_raw(repo, box)
    _degraded(proc, "facts-invalid")


@pytest.mark.parametrize("name", VERDICT_MUTATIONS)
def test_out_of_domain_verdict_count_degrades_to_facts_invalid(tmp_path, name):
    _require_engine()
    mutation = MUTATIONS / name
    assert mutation.is_file(), (
        "missing subject: the verdict-domain mutation fixture %r is absent under "
        "tests/fixtures/mieb/mutations/ (C-41)" % name
    )
    engine_before = ENGINE.read_bytes()
    repo = _stage_layer_repo(tmp_path, name.split(".")[0])
    (repo / "notes.md").write_text("the local notes record the defect\n", encoding="utf-8")
    entry = repo / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
    shutil.copy2(mutation, entry)
    box = tmp_path / ("box-" + name.split(".")[0])
    box.mkdir()
    _write_json(box / "user.json", _user())
    _write_json(box / "agent.json", _agent(("topic-0",)))
    _write_json(box / "candidates.json", [_cand("c1")])
    proc = _run_raw(repo, box)
    _degraded(proc, "facts-invalid")
    assert ENGINE.read_bytes() == engine_before, (
        "the verdict-count mutation test must not edit the engine source (C-17)"
    )


# --------------------------------------------------------------------------- #
# C-17 / C-41 — mutation drills: entry values drive the judgement, engine untouched
# --------------------------------------------------------------------------- #
def test_mutation_drill_threshold_leg_changes_the_verdict_with_engine_unchanged(tmp_path):
    _require_engine()
    engine_before = ENGINE.read_bytes()
    case = SCENARIOS / "semantic-error"
    assert (case / "candidates.json").is_file(), (
        "missing subject: the semantic-error scenario fixture is absent: %s" % case
    )
    repo = tmp_path / "repo-threshold"
    shutil.copytree(LAYER / "shared", repo / "shared")
    shutil.copytree(case / "evidence", repo / "evidence")
    entry = repo / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
    text = entry.read_text(encoding="utf-8")
    match = re.search(r"(?m)^(\s*bounded_max_at:\s*)(\d+)\s*$", text)
    assert match, "the copied entry carries no single bounded_max_at line to mutate"
    published_threshold = int(match.group(2))
    verdicts = [str(member) for member in _fixture_statement()["verdicts"]]

    box = tmp_path / "box-threshold"
    box.mkdir()
    for name in ("user.json", "agent.json", "candidates.json"):
        shutil.copy2(case / name, box / name)

    base_proc = _run_raw(repo, box)
    assert base_proc.returncode == 0, (
        "the baseline threshold leg degraded: %s" % base_proc.stderr
    )
    base = json.loads(base_proc.stdout)
    degree = base["degree"]
    assert degree == published_threshold - 1, (
        "the semantic-error scenario sits at degree %r; the threshold drill crosses the "
        "bounded_max_at-1 -> bounded_max_at boundary at published bounded_max_at %d (C-41)"
        % (degree, published_threshold)
    )
    assert base["verdict"] == verdicts[-2], (
        "at degree %d < bounded_max_at %d the verdict reads %r, expected %r (C-13)"
        % (degree, published_threshold, base["verdict"], verdicts[-2])
    )

    new_threshold = published_threshold - 1
    assert new_threshold >= 2, (
        "lowering bounded_max_at to %d leaves the declared domain minimum 2 (C-16)"
        % new_threshold
    )
    mutated = text[:match.start(2)] + str(new_threshold) + text[match.end(2):]
    entry.write_text(mutated, encoding="utf-8")

    mut_proc = _run_raw(repo, box)
    assert mut_proc.returncode == 0, (
        "the mutated threshold leg degraded: %s" % mut_proc.stderr
    )
    changed = json.loads(mut_proc.stdout)
    assert changed["degree"] == degree, (
        "the degree moved (%r -> %r) although only the threshold changed (C-17)"
        % (degree, changed["degree"])
    )
    assert changed["verdict"] == verdicts[-1] and changed["verdict"] != base["verdict"], (
        "after moving bounded_max_at from %d to %d, degree %d reads %r, expected %r — the "
        "entry is not the judgement source (C-17/C-41)"
        % (published_threshold, new_threshold, degree, changed["verdict"], verdicts[-1])
    )
    assert ENGINE.read_bytes() == engine_before, (
        "the threshold drill changed the engine source; the drill must observe a judgement "
        "change with no engine edit (C-17)"
    )


def test_mutation_drill_cap_leg_changes_candidate_disposition_with_verdict_unchanged(
    tmp_path,
):
    _require_engine()
    engine_before = ENGINE.read_bytes()
    case = SCENARIOS / "over-reach"
    assert (case / "candidates.json").is_file(), (
        "missing subject: the over-reach scenario fixture is absent: %s" % case
    )
    repo = tmp_path / "repo-cap"
    shutil.copytree(LAYER / "shared", repo / "shared")
    shutil.copytree(case / "evidence", repo / "evidence")
    entry = repo / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
    text = entry.read_text(encoding="utf-8")
    match = re.search(r"(?m)^(\s*per_run_cap:\s*)(\d+)\s*$", text)
    assert match, "the copied entry carries no single per_run_cap line to mutate"
    published_cap = int(match.group(2))
    assert published_cap >= 2, (
        "the cap drill needs per_run_cap >= 2 to cross the accepted -> beyond-step-bound "
        "boundary with a valid value >= 1 (C-41)"
    )

    box = tmp_path / "box-cap"
    box.mkdir()
    for name in ("user.json", "agent.json", "candidates.json"):
        shutil.copy2(case / name, box / name)

    base_proc = _run_raw(repo, box)
    assert base_proc.returncode == 0, "the baseline cap leg degraded: %s" % base_proc.stderr
    base = json.loads(base_proc.stdout)
    accepted_rows = [
        row for row in base["candidates"] if row["disposition"] == "accepted"
    ]
    assert len(accepted_rows) == published_cap, (
        "the over-reach scenario accepted %d candidate(s); the drill expects the entry cap %d "
        "to be reached so the next acceptance crosses the cap boundary (C-41)"
        % (len(accepted_rows), published_cap)
    )
    accepted_ids = [row["candidate"] for row in accepted_rows]
    target = accepted_ids[published_cap - 1]
    base_rows = {row["candidate"]: row for row in base["candidates"]}
    assert base_rows[target]["disposition"] == "accepted"

    new_cap = published_cap - 1
    mutated = text[:match.start(2)] + str(new_cap) + text[match.end(2):]
    entry.write_text(mutated, encoding="utf-8")

    mut_proc = _run_raw(repo, box)
    assert mut_proc.returncode == 0, "the mutated cap leg degraded: %s" % mut_proc.stderr
    changed = json.loads(mut_proc.stdout)
    assert changed["verdict"] == base["verdict"], (
        "the cap drill changed the verdict (%r -> %r); the cap leg must change a candidate "
        "disposition with the verdict unchanged (C-41)"
        % (base["verdict"], changed["verdict"])
    )
    assert changed["degree"] == base["degree"], (
        "the cap drill changed the degree; only the candidate disposition may change (C-41)"
    )
    changed_rows = {row["candidate"]: row for row in changed["candidates"]}
    assert changed_rows[target]["disposition"] == "rejected", (
        "after lowering per_run_cap from %d to %d, the candidate %r accepted at the cap "
        "boundary still reads %r; it must flip to rejected (C-41)"
        % (
            published_cap,
            new_cap,
            target,
            changed_rows[target]["disposition"],
        )
    )
    assert changed_rows[target]["reason"] == "beyond-step-bound", (
        "the flipped candidate %r reads reason %r; expected beyond-step-bound (C-41/C-15)"
        % (target, changed_rows[target]["reason"])
    )
    mutated_accepted_ids = [
        row["candidate"]
        for row in changed["candidates"]
        if row["disposition"] == "accepted"
    ]
    assert mutated_accepted_ids == accepted_ids[:new_cap], (
        "the accepted candidates after the cap move are %r; expected the first %d accepted "
        "candidates %r (C-41)"
        % (mutated_accepted_ids, new_cap, accepted_ids[:new_cap])
    )
    assert len(changed["disclosure"]["applied_deltas"]) == new_cap, (
        "the applied-delta count is %d; expected the lowered cap %d (C-41)"
        % (len(changed["disclosure"]["applied_deltas"]), new_cap)
    )
    assert ENGINE.read_bytes() == engine_before, (
        "the cap drill changed the engine source; the drill must observe a disposition change "
        "with no engine edit (C-17)"
    )
