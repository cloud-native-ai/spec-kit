"""Contract guard for the seeded scenarios, flip legs and fact mutation drill (feature 131).

Contracts: ``contracts/scenarios-and-guards.contract.md`` C-21 / C-22 / C-23.

``assert_judgement(case, expected)`` is the single comparison helper: it runs the engine
over the case's reading record and compares exit status, decision, class, units, digest,
effective_reason, degree counts, finding codes and (for non-input-error cases) the
record's deciding_shape and refusal reasons against the case's ``expected.json``.

Test function names carry the case names (``typo_fix``, ``multi_artifact``, ...),
``flip_leg`` for the seeded-red flip legs and ``mutation_drill`` for the mutation drill,
so ``-k`` selection matches the task rows. Red-first: the engine is absent on the
implement-entry tree and every call fails naming the missing subject.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import tempfile
from contextlib import contextmanager
from pathlib import Path

import pytest

from script_api import run_engine_in_process

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
FIXTURES = REPO_ROOT / "tests/fixtures/structure-review"
RECORDS = FIXTURES / "records"
MUTATIONS = FIXTURES / "mutations"
SCENARIOS = FIXTURES / "scenarios"
ENGINE = REPO_ROOT / "scripts/python/structure-review-check.py"
FACT = REPO_ROOT / "shared/declarations/facts/pre-action-structure-review.yaml"
DECLARATION_READER = REPO_ROOT / "scripts/python/declaration_reader.py"

UNIT_FIELDS = (
    "unit_id", "scope", "inputs", "output_paths",
    "write_domain", "depends_on", "carrier", "verifier",
)

RECORD_NAMES = (
    "conforming-decomposable", "digest-mismatch", "class-shape-contradiction",
    "class-evidence-missing", "duplicate-unit-id", "forward-edge",
    "edge-consumption-mismatch", "top-level-unit-divergence",
    "refusal-missing-evidence", "rebaseline-supersession", "missing-block",
    "block-unreadable", "unexpected-field", "zero-unit-trivial",
    "must-not-decompose-single-unit", "must-not-decompose-wrong-code",
    "degraded-not-evaluated",
)
MUTATION_NAMES = (
    "facts-margin-half", "facts-margin-out-of-domain", "facts-ceiling-two",
    "facts-ceiling-below-two", "facts-ceiling-non-integer",
)
SCENARIO_CASES = (
    "typo-fix", "multi-artifact", "atomic-acceptance", "over-split",
    "single-writer", "fixed-order", "no-carrier",
    "bot-request", "reentry", "degraded-facts", "missing-block",
)


def _load_reader():
    spec = importlib.util.spec_from_file_location("declaration_reader_131_scen", DECLARATION_READER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


dr = _load_reader()


def _require_file(path: Path) -> Path:
    assert path.is_file(), (
        "missing subject: %s is not present on this tree"
        % path.relative_to(REPO_ROOT).as_posix()
    )
    return path


def _require_engine() -> Path:
    assert ENGINE.is_file(), (
        "missing subject: scripts/python/structure-review-check.py is not present on this tree"
    )
    return ENGINE


def canonical_digest(units) -> str:
    lines = []
    for unit in units:
        obj = {field: unit[field] for field in UNIT_FIELDS}
        lines.append(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False))
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()


def _reading_path(case: str) -> Path:
    if "/" in case:
        folder, stem = case.split("/", 1)
        return SCENARIOS / folder / ("%s.reading.yaml" % stem)
    return SCENARIOS / case / ("%s.reading.yaml" % case)


def _expected_path(case: str) -> Path:
    if "/" in case:
        folder, stem = case.split("/", 1)
        return SCENARIOS / folder / ("%s.expected.json" % stem)
    return SCENARIOS / case / "expected.json"


def _load_expected(case: str) -> dict:
    path = _require_file(_expected_path(case))
    return json.loads(path.read_text(encoding="utf-8"))


def _parse_record(path: Path) -> dict:
    body = dr.parse_subset(Path(path).read_text(encoding="utf-8"), str(path))
    assert isinstance(body, dict), "record must parse as a mapping: %s" % path
    return body


def _block(body: dict) -> dict:
    node = body["evidence"]["structure"]
    assert isinstance(node, dict)
    return node


def _declared_ceiling() -> int:
    _require_file(FACT)
    statement = dr.load_fact(str(REPO_ROOT), "pre-action-structure-review")["body"]["statement"]
    return int(str(statement["unit_count_ceiling"]))


@contextmanager
def _sandbox_repo(mutation=None, slot_mutation=None):
    tmp_root = REPO_ROOT / ".specify/.tmp"
    tmp_root.mkdir(parents=True, exist_ok=True)
    sandbox = Path(tempfile.mkdtemp(prefix="s131-scen-", dir=str(tmp_root)))
    try:
        shutil.copytree(REPO_ROOT / "shared/declarations", sandbox / "shared/declarations")
        if mutation:
            source = _require_file(MUTATIONS / Path(mutation).name)
            shutil.copyfile(
                source,
                sandbox / "shared/declarations/facts/pre-action-structure-review.yaml",
            )
        if slot_mutation:
            slot_path = sandbox / "shared/declarations/facts/concurrency-slot-and-reserve.yaml"
            text = slot_path.read_text(encoding="utf-8")
            for old, new in slot_mutation:
                assert old in text, "slot fact fixture lacks %r" % old
                text = text.replace(old, new, 1)
            slot_path.write_text(text, encoding="utf-8")
        yield sandbox
    finally:
        shutil.rmtree(sandbox, ignore_errors=True)


def _run_engine(record_path: Path, repo: Path):
    _require_engine()
    return run_engine_in_process(
        ENGINE,
        ["--record", str(record_path), "--repo", str(repo), "--json"],
    )


def assert_judgement(case: str, expected: dict) -> dict:
    _require_engine()
    record_path = _reading_path(case)
    assert record_path.is_file(), "missing fixture: %s" % record_path
    mutation = expected.get("facts_mutation")
    if mutation:
        with _sandbox_repo(mutation=mutation) as repo:
            proc = _run_engine(record_path, repo)
    else:
        proc = _run_engine(record_path, REPO_ROOT)
    assert proc.returncode == expected["exit_status"], (
        "%s: exit status %r != expected %r: %r %r"
        % (case, proc.returncode, expected["exit_status"], proc.stdout, proc.stderr)
    )
    payload = json.loads(proc.stdout)
    assert payload["decision"] == expected["decision"], (
        "%s: decision %r != expected %r" % (case, payload["decision"], expected["decision"])
    )
    assert payload["reason"] == expected["reason"], (
        "%s: reason %r != expected %r" % (case, payload["reason"], expected["reason"])
    )
    assert payload["class"] == expected["class"], (
        "%s: class %r != expected %r" % (case, payload["class"], expected["class"])
    )
    assert payload["units"] == expected["units"], (
        "%s: units count %r != expected %r" % (case, payload["units"], expected["units"])
    )
    if expected["class_evidence_contains"] is not None:
        assert expected["class_evidence_contains"] in (payload["class_evidence"] or ""), (
            "%s: class_evidence must name %r" % (case, expected["class_evidence_contains"])
        )
    digest = payload["graph_digest"]
    if expected["digest"] is None:
        assert digest is None, "%s: digest must be null for an input-error reading" % case
    else:
        assert digest is not None and set(digest) == {"recorded", "recomputed", "match"}
        assert digest["recorded"] == expected["digest"], (
            "%s: recorded digest %r != expected %r" % (case, digest["recorded"], expected["digest"])
        )
        assert digest["recomputed"] == expected["digest"], (
            "%s: recomputed digest %r != expected %r"
            % (case, digest["recomputed"], expected["digest"])
        )
        assert digest["match"] is True
        block = _block(_parse_record(record_path))
        assert canonical_digest(block["units"]) == expected["digest"], (
            "%s: expected digest must equal the canonical recomputation of the units" % case
        )
    assert payload["concurrency"]["effective_reason"] == expected["effective_reason"], (
        "%s: effective_reason %r != expected %r"
        % (case, payload["concurrency"]["effective_reason"], expected["effective_reason"])
    )
    assert payload["degree"]["rationale"] == expected["degree_rationale"]
    assert payload["degree"]["refusals"] == expected["degree_refusals"]
    codes = [finding["code"] for finding in payload["findings"]]
    assert codes == expected["finding_codes"], (
        "%s: finding codes %r != expected %r" % (case, codes, expected["finding_codes"])
    )
    if expected["decision"] != "input-error":
        block = _block(_parse_record(record_path))
        assert block.get("deciding_shape") == expected["deciding_shape"], (
            "%s: deciding_shape %r != expected %r"
            % (case, block.get("deciding_shape"), expected["deciding_shape"])
        )
        refusals = block.get("refusals", [])
        assert [row.get("reason") for row in refusals] == expected["refusal_reasons"], (
            "%s: refusal reasons %r != expected %r"
            % (case, [row.get("reason") for row in refusals], expected["refusal_reasons"])
        )
        assert len(refusals) == expected["degree_refusals"]
    return payload


# ---------------------------------------------------------------------------
# C-21 — the fixture tree roster is exactly the contract roster (48 files)
# ---------------------------------------------------------------------------
def test_fixture_tree_roster_matches_the_c21_roster():
    expected = set()
    for name in RECORD_NAMES:
        expected.add("records/%s.reading.yaml" % name)
    for name in MUTATION_NAMES:
        expected.add("mutations/%s.yaml" % name)
    for case in SCENARIO_CASES:
        expected.add("scenarios/%s/%s.reading.yaml" % (case, case))
        expected.add("scenarios/%s/expected.json" % case)
    for leg in ("ceiling-two", "reordered"):
        expected.add("scenarios/over-split/%s.reading.yaml" % leg)
        expected.add("scenarios/over-split/%s.expected.json" % leg)
    actual = {
        path.relative_to(FIXTURES).as_posix()
        for path in FIXTURES.rglob("*")
        if path.is_file()
    }
    assert actual == expected, (
        "fixture tree roster drifted from C-21: missing=%r extra=%r"
        % (sorted(expected - actual), sorted(actual - expected))
    )
    assert len(actual) == 48


# ---------------------------------------------------------------------------
# C-22 — the four seeded scenarios and their legs
# ---------------------------------------------------------------------------
def test_scenario_typo_fix():
    expected = _load_expected("typo-fix")
    assert_judgement("typo-fix", expected)
    case_dir = SCENARIOS / "typo-fix"
    assert sorted(path.name for path in case_dir.iterdir()) == [
        "expected.json", "typo-fix.reading.yaml",
    ], "the typo-fix store holds exactly one reading record and no second record"
    block = _block(_parse_record(_reading_path("typo-fix")))
    assert block["class"] == "trivial"
    assert len(block["units"]) == 1
    assert block["units"][0]["unit_id"] == "typo-fix"


def test_scenario_multi_artifact():
    expected = _load_expected("multi-artifact")
    payload = assert_judgement("multi-artifact", expected)
    block = _block(_parse_record(_reading_path("multi-artifact")))
    units = block["units"]
    assert len(units) >= 2
    for unit in units:
        assert set(unit) == set(UNIT_FIELDS), "every admitted unit carries all eight declared fields"
        assert str(unit["carrier"]).strip(), "every unit names a carrier"
        assert str(unit["verifier"]).strip(), "every unit names an independent verifier"
    domains = [set(unit["write_domain"]) for unit in units]
    for i in range(len(domains)):
        for j in range(i + 1, len(domains)):
            assert not (domains[i] & domains[j]), "write domains must be disjoint"
    verifiers = [unit["verifier"] for unit in units]
    assert len(set(verifiers)) == len(verifiers), "verifiers must be distinct across units"
    assert payload["graph_digest"]["match"] is True


def test_scenario_atomic_acceptance():
    expected = _load_expected("atomic-acceptance")
    payload = assert_judgement("atomic-acceptance", expected)
    block = _block(_parse_record(_reading_path("atomic-acceptance")))
    assert block["class"] == "must-not-decompose"
    assert block["deciding_shape"] == "atomic-acceptance"
    assert payload["concurrency"]["effective_reason"] == "single-unit"
    assert len(block["units"]) == 1


def test_scenario_over_split():
    expected = _load_expected("over-split")
    assert_judgement("over-split", expected)
    block = _block(_parse_record(_reading_path("over-split")))
    refusals = block["refusals"]
    assert refusals, "the over-split scenario carries at least one refusal row"
    for row in refusals:
        assert str(row.get("reason", "")).strip(), "every refusal carries one declared reason"
        assert row.get("evidence"), "every refusal carries its deciding evidence"
    ceiling = _declared_ceiling()
    assert len(block["units"]) <= ceiling, "admitted unit count never exceeds the declared ceiling"
    assert len(block["units"]) >= 2, "the merged executor-of-record unit set stays admitted"


def test_over_split_leg_ceiling_two():
    expected = _load_expected("over-split/ceiling-two")
    assert expected["facts_mutation"] == "mutations/facts-ceiling-two.yaml"
    payload = assert_judgement("over-split/ceiling-two", expected)
    assert "unit-count-exceeds-ceiling" in [f["code"] for f in payload["findings"]]


def test_over_split_leg_reordered():
    expected = _load_expected("over-split/reordered")
    payload = assert_judgement("over-split/reordered", expected)
    main_block = _block(_parse_record(_reading_path("over-split")))
    reordered_block = _block(_parse_record(_reading_path("over-split/reordered")))
    assert [unit["unit_id"] for unit in reordered_block["units"]] == [
        unit["unit_id"] for unit in reversed(main_block["units"])
    ], "the reordered leg declares the same unit set in reversed order"
    assert payload["graph_digest"]["match"] is True
    assert expected["digest"] != _load_expected("over-split")["digest"], (
        "declaration order is part of the digest identity"
    )


def test_scenario_single_writer():
    expected = _load_expected("single-writer")
    assert_judgement("single-writer", expected)
    block = _block(_parse_record(_reading_path("single-writer")))
    assert block["deciding_shape"] == "single-writer"
    assert len(block["units"]) == 1


def test_scenario_fixed_order():
    expected = _load_expected("fixed-order")
    assert_judgement("fixed-order", expected)
    block = _block(_parse_record(_reading_path("fixed-order")))
    assert block["deciding_shape"] == "fixed-order"
    assert len(block["units"]) == 1


def test_scenario_no_carrier():
    expected = _load_expected("no-carrier")
    assert expected["effective_reason"] in {"host-no-parallel", "mechanism-not-yet-landed"}
    assert_judgement("no-carrier", expected)
    block = _block(_parse_record(_reading_path("no-carrier")))
    assert block["deciding_shape"] == "no-legal-carrier"
    assert len(block["units"]) == 1


def test_scenario_bot_request():
    assert_judgement("bot-request", _load_expected("bot-request"))


def test_scenario_reentry():
    assert_judgement("reentry", _load_expected("reentry"))
    case_dir = SCENARIOS / "reentry"
    assert sorted(path.name for path in case_dir.iterdir()) == [
        "expected.json", "reentry.reading.yaml",
    ], "an unchanged re-entry adds no second assessment record"


def test_scenario_degraded_facts():
    expected = _load_expected("degraded-facts")
    payload = assert_judgement("degraded-facts", expected)
    block = _block(_parse_record(_reading_path("degraded-facts")))
    assert block["class"] == "not_evaluated"
    _require_file(FACT)
    statement = dr.load_fact(str(REPO_ROOT), "pre-action-structure-review")["body"]["statement"]
    assert block["degradation_reason"] in statement["degradation_reasons"]
    assert payload["decision"] == "pass"


def test_scenario_missing_block():
    expected = _load_expected("missing-block")
    payload = assert_judgement("missing-block", expected)
    assert payload["decision"] == "input-error"
    assert payload["reason"] == "block-missing"
    assert payload["decision"] != "pass"


# ---------------------------------------------------------------------------
# C-23 — seeded-red flip legs (same helper, one flipped expected field)
# ---------------------------------------------------------------------------
def test_seeded_red_flip_leg_typo_fix():
    expected = _load_expected("typo-fix")
    assert_judgement("typo-fix", expected)
    flipped = dict(expected)
    flipped["class"] = "standard"
    with pytest.raises(AssertionError):
        assert_judgement("typo-fix", flipped)


def test_seeded_red_flip_leg_multi_artifact():
    expected = _load_expected("multi-artifact")
    assert_judgement("multi-artifact", expected)
    flipped = dict(expected)
    flipped["units"] = 1
    with pytest.raises(AssertionError):
        assert_judgement("multi-artifact", flipped)


def test_seeded_red_flip_leg_atomic_acceptance():
    expected = _load_expected("atomic-acceptance")
    assert_judgement("atomic-acceptance", expected)
    flipped = dict(expected)
    flipped["effective_reason"] = "write-conflict"
    with pytest.raises(AssertionError):
        assert_judgement("atomic-acceptance", flipped)


def test_seeded_red_flip_leg_over_split():
    expected = _load_expected("over-split")
    assert_judgement("over-split", expected)
    flipped = dict(expected)
    flipped["refusal_reasons"] = ["beyond-unit-ceiling"]
    with pytest.raises(AssertionError):
        assert_judgement("over-split", flipped)


# ---------------------------------------------------------------------------
# C-23 — fact mutation drill (declared value path, zero source edit)
# ---------------------------------------------------------------------------
def test_mutation_drill_margin_half_invalidates_the_axis_rationale():
    with _sandbox_repo(mutation="mutations/facts-margin-half.yaml") as repo:
        proc = _run_engine(RECORDS / "conforming-decomposable.reading.yaml", repo)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    payload = json.loads(proc.stdout)
    assert payload["decision"] == "fail"
    assert "degree-rationale-incomplete" in [f["code"] for f in payload["findings"]]


def test_mutation_drill_margin_out_of_domain_is_input_error():
    with _sandbox_repo(mutation="mutations/facts-margin-out-of-domain.yaml") as repo:
        proc = _run_engine(RECORDS / "conforming-decomposable.reading.yaml", repo)
    assert proc.returncode == 2, proc.stdout + proc.stderr
    payload = json.loads(proc.stdout)
    assert payload["decision"] == "input-error"
    assert payload["reason"] == "facts-out-of-domain"


def test_mutation_drill_ceiling_two_changes_the_ceiling_binding_decision():
    record = _require_file(_reading_path("over-split/ceiling-two"))
    baseline = _run_engine(record, REPO_ROOT)
    assert baseline.returncode == 0, (
        "without the mutation three units sit under the declared ceiling: %r %r"
        % (baseline.stdout, baseline.stderr)
    )
    with _sandbox_repo(mutation="mutations/facts-ceiling-two.yaml") as repo:
        proc = _run_engine(record, repo)
    assert proc.returncode == 1, proc.stdout + proc.stderr
    payload = json.loads(proc.stdout)
    assert "unit-count-exceeds-ceiling" in [f["code"] for f in payload["findings"]]


def test_mutation_drill_ceiling_below_two_is_input_error():
    with _sandbox_repo(mutation="mutations/facts-ceiling-below-two.yaml") as repo:
        proc = _run_engine(RECORDS / "conforming-decomposable.reading.yaml", repo)
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert json.loads(proc.stdout)["reason"] == "facts-out-of-domain"


def test_mutation_drill_ceiling_non_integer_is_input_error():
    with _sandbox_repo(mutation="mutations/facts-ceiling-non-integer.yaml") as repo:
        proc = _run_engine(RECORDS / "conforming-decomposable.reading.yaml", repo)
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert json.loads(proc.stdout)["reason"] == "facts-out-of-domain"


def test_mutation_drill_slot_fact_mutation_leaves_structure_ceiling_decision_unchanged():
    record = _require_file(_reading_path("over-split/ceiling-two"))
    baseline = _run_engine(record, REPO_ROOT)
    baseline_payload = json.loads(baseline.stdout)
    with _sandbox_repo(slot_mutation=(
        ("slot_cap_default: 6", "slot_cap_default: 2"),
        ("verifier_reserve: 1", "verifier_reserve: 2"),
    )) as repo:
        proc = _run_engine(record, repo)
    assert proc.returncode == baseline.returncode, (
        "mutating the slot fact must not change the structure ceiling decision: %r %r"
        % (proc.stdout, proc.stderr)
    )
    payload = json.loads(proc.stdout)
    assert payload["decision"] == baseline_payload["decision"] == "pass"
    assert "unit-count-exceeds-ceiling" not in [f["code"] for f in payload["findings"]]
