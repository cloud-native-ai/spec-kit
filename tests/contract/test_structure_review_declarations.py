"""Contract guard for the pre-action structure review declarations (feature 131).

Contracts: ``contracts/owner-and-declarations.contract.md`` C-02 / C-03 / C-06,
``contracts/engine-and-cli.contract.md`` C-08 / C-13 and
``contracts/scenarios-and-guards.contract.md`` C-23.

Every declared value and declaration order is pinned here against
``requirements.md`` § Clarified Declared Value Domains; the facts entry is read through
the one subset parser ``scripts/python/declaration_reader.py`` and the engine source is
checked for the protocol/position constants C-08 allows and the domain literals C-08
forbids. Red-first: on the implement-entry tree the fact entry and the engine are absent
and each test fails naming the missing subject.
"""
from __future__ import annotations

import ast
import importlib.util
import json
import re
import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
FACT_REL = "shared/declarations/facts/pre-action-structure-review.yaml"
FACT = REPO_ROOT / FACT_REL
FACT_MIRROR = REPO_ROOT / ".specify" / FACT_REL
CONTRACT_REL = "shared/declarations/contract.yaml"
CONTRACT_YAML = REPO_ROOT / CONTRACT_REL
CONTRACT_MIRROR = REPO_ROOT / ".specify" / CONTRACT_REL
ENGINE_REL = "scripts/python/structure-review-check.py"
ENGINE = REPO_ROOT / ENGINE_REL
ENGINE_MIRROR = REPO_ROOT / ".specify" / ENGINE_REL
DECLARATION_READER = REPO_ROOT / "scripts/python/declaration_reader.py"
DECL_FACTS_TEST = REPO_ROOT / "tests/contract/test_declaration_facts.py"
MUTATIONS = REPO_ROOT / "tests/fixtures/structure-review/mutations"

BASELINE_SHA = "c2e22442c1e101251231015d59c2580d1536c52e"

MANDATORY_FACT_KEYS = {"fact", "kind", "statement", "consumers", "former_carriers"}
STATEMENT_KEY_ORDER = [
    "structure_classes",
    "coordination_cost",
    "unit_count_ceiling",
    "refusal_reasons",
    "shape_serial_codes",
    "structure_block",
    "digest",
    "degradation_reasons",
]
CONSUMERS = {
    "scripts/python/structure-review-check.py",
    "tests/contract/test_structure_review_declarations.py",
}

#: C-08 forbids these declared value literals in the engine source (string constants,
#: docstrings excluded). The three fail-closed fallback tokens are allowed only inside
#: FALLBACK_FACTS_REASONS and are therefore not in this list.
FORBIDDEN_ENGINE_LITERALS = (
    "must-not-decompose",
    "trivial",
    "decomposable",
    "standard",
    "elapsed-time",
    "token-consumption",
    "named-metric",
    "write-isolation",
    "permission-boundary",
    "verification-independence",
    "not-independently-verifiable",
    "coordination-cost-not-met",
    "beyond-unit-ceiling",
    "write-domain-intersects",
    "trivial-tier-anti-fragmentation",
    "single-writer",
    "fixed-order",
    "atomic-acceptance",
    "no-legal-carrier",
    "scope-change",
    "admitted-units-change",
    "input-missing",
    "input-out-of-domain",
    "record-missing",
    "record-unreadable",
    "block-missing",
    "block-unreadable",
    "block-field-unexpected",
    "0.25",
)

MUTATION_EXPECTATIONS = {
    "facts-margin-half": (("coordination_cost", "margin"), "0.125"),
    "facts-ceiling-two": (("unit_count_ceiling",), "2"),
}


def _load_reader():
    spec = importlib.util.spec_from_file_location("declaration_reader_131_decl", DECLARATION_READER)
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


def _fact_text() -> str:
    return _require_file(FACT).read_text(encoding="utf-8")


def _fact_body() -> dict:
    body = dr.parse_subset(_fact_text(), str(FACT))
    assert isinstance(body, dict), "facts entry must parse as a block mapping (block-subset/v1)"
    return body


def _statement() -> dict:
    body = _fact_body()
    statement = body.get("statement")
    assert isinstance(statement, dict), "facts entry statement must be a mapping"
    return statement


def _baseline_blob(rel: str) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "cat-file", "blob", "%s:%s" % (BASELINE_SHA, rel)],
        capture_output=True,
    )
    assert proc.returncode == 0, (
        "baseline blob unreadable: %s:%s (%s)"
        % (BASELINE_SHA, rel, proc.stderr.decode("utf-8", "replace"))
    )
    return proc.stdout


# ---------------------------------------------------------------------------
# C-02 / C-06 — facts entry source + mirror, block-subset/v1 load, required keys
# ---------------------------------------------------------------------------
def test_fact_source_and_mirror_exist_and_are_byte_identical():
    source = _require_file(FACT)
    mirror = _require_file(FACT_MIRROR)
    assert source.read_bytes() == mirror.read_bytes(), (
        "fact mirror differs from the framework source: %s != %s" % (FACT_REL, FACT_MIRROR)
    )


def test_fact_loads_under_block_subset_v1_with_mandatory_keys_and_consumers():
    body = _fact_body()
    assert body["fact"] == "pre-action-structure-review"
    assert body["kind"] == "mapping"
    assert MANDATORY_FACT_KEYS <= set(body), (
        "facts entry lacks mandatory fact key(s): %r" % sorted(MANDATORY_FACT_KEYS - set(body))
    )
    assert "note" in body, "facts entry carries the optional note key per C-02"
    consumers = list(body["consumers"])
    assert len(consumers) == 2 and set(consumers) == CONSUMERS, (
        "consumers must be exactly the engine and this guard: %r" % (consumers,)
    )
    loaded = dr.load_fact(str(REPO_ROOT), "pre-action-structure-review")
    assert loaded["stem"] == "pre-action-structure-review"
    assert loaded["body"]["fact"] == "pre-action-structure-review"


def test_statement_has_the_eight_keys_in_fixed_order_with_pinned_values():
    statement = _statement()
    assert list(statement.keys()) == STATEMENT_KEY_ORDER, (
        "statement key order must match the clarified domain order: %r" % (list(statement.keys()),)
    )
    assert statement["structure_classes"] == [
        "must-not-decompose", "trivial", "decomposable", "standard",
    ]
    coordination = statement["coordination_cost"]
    assert coordination["axis_domain"] == ["elapsed-time", "token-consumption", "named-metric"]
    assert abs(float(coordination["margin"]) - 0.25) < 1e-12, (
        "coordination_cost.margin must be the declared value 0.25; got %r" % coordination["margin"]
    )
    assert coordination["unit"] == "fraction"
    obligations = coordination["obligations"]
    assert [row["token"] for row in obligations] == [
        "write-isolation", "permission-boundary", "verification-independence",
    ]
    assert obligations[0]["evidence_form"] == (
        "the declared isolation form and the separated file-level write paths"
    )
    assert obligations[1]["evidence_form"] == (
        "the declared permission boundary and the operation that crosses it"
    )
    assert obligations[2]["evidence_form"] == (
        "the independent verifier identity and its separate-context basis"
    )
    ceiling = str(statement["unit_count_ceiling"])
    assert re.fullmatch(r"[0-9]+", ceiling) and int(ceiling) == 4, (
        "unit_count_ceiling must be the integer 4; got %r" % statement["unit_count_ceiling"]
    )
    assert statement["refusal_reasons"] == [
        "not-independently-verifiable",
        "coordination-cost-not-met",
        "beyond-unit-ceiling",
        "write-domain-intersects",
        "trivial-tier-anti-fragmentation",
    ]
    shapes = statement["shape_serial_codes"]
    assert list(shapes.keys()) == [
        "single-writer", "fixed-order", "atomic-acceptance", "no-legal-carrier",
    ], "shape_serial_codes key order is the shape priority order"
    assert shapes["single-writer"] == ["write-conflict"]
    assert shapes["fixed-order"] == ["dependency-edge"]
    assert shapes["atomic-acceptance"] == ["single-unit"]
    assert shapes["no-legal-carrier"] == ["host-no-parallel", "mechanism-not-yet-landed"]
    block = statement["structure_block"]
    assert block["location"] == "evidence.structure"
    assert block["fields"] == [
        "class", "class_evidence", "units", "graph_digest", "degree_rationale",
        "refusals", "deciding_shape", "supersession", "degradation_reason",
    ]
    assert block["deciding_shape_present_when"] == "must-not-decompose"
    assert block["supersession"]["fields"] == ["superseded_graph_digest", "change_reason"]
    assert block["supersession"]["change_reasons"] == ["scope-change", "admitted-units-change"]
    digest = statement["digest"]
    assert digest["algorithm"] == "sha256"
    assert digest["canonicalization"] == "canonical-json-sorted-compact-per-unit-newline-joined"
    assert digest["unit_fields"] == [
        "unit_id", "scope", "inputs", "output_paths",
        "write_domain", "depends_on", "carrier", "verifier",
    ]
    assert statement["degradation_reasons"] == [
        "facts-missing", "facts-unreadable", "facts-out-of-domain",
        "input-missing", "input-out-of-domain",
        "record-missing", "record-unreadable",
        "block-missing", "block-unreadable", "block-field-unexpected",
    ]
    assert "not_evaluated" not in json.dumps(statement, ensure_ascii=False), (
        "not_evaluated must not be redeclared here; it is read by pointer from effective-concurrency.yaml"
    )


def test_shape_serial_codes_are_existing_serial_reason_members_and_vocabulary_is_unchanged():
    serial = dr.load_fact(str(REPO_ROOT), "serial-reason")["body"]["statement"]
    codes = [row["code"] for row in serial["codes"]]
    shapes = _statement()["shape_serial_codes"]
    mapped = [code for row in shapes.values() for code in row]
    assert mapped, "shape_serial_codes must map at least one code"
    coined = [code for code in mapped if code not in codes]
    assert not coined, "shape_serial_codes coins codes outside serial-reason.yaml: %r" % coined
    for rel in (
        "shared/declarations/facts/serial-reason.yaml",
        ".specify/shared/declarations/facts/serial-reason.yaml",
    ):
        current = REPO_ROOT / rel
        assert current.is_file(), "serial-reason vocabulary missing: %s" % rel
        assert current.read_bytes() == _baseline_blob(rel), (
            "serial-reason vocabulary file changed against the implement-entry baseline: %s" % rel
        )


# ---------------------------------------------------------------------------
# C-03 — append-only registration and additive allowed-key extension
# ---------------------------------------------------------------------------
def test_contract_yaml_registration_line_is_appended_and_existing_keys_are_untouched():
    text = _require_file(CONTRACT_YAML).read_text(encoding="utf-8")
    lines = text.rstrip("\n").splitlines()
    assert lines[-1] == (
        "path-time-positioning: shared/declarations/facts/path-time-positioning.yaml"
    ), "registration line must be appended as the last line of contract.yaml (C-03)"
    assert lines[-2] == (
        "skill-delegation: shared/declarations/facts/skill-delegation.yaml"
    ), "the 134 registration line must remain immediately before the last line (C-03)"
    assert lines[-3] == (
        "pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml"
    ), "the 131 registration line must remain immediately before the 134 line (C-03)"
    contract = dr.load_contract(str(REPO_ROOT))
    assert contract["pre-action-structure-review"] == FACT_REL
    assert contract["skill-delegation"] == "shared/declarations/facts/skill-delegation.yaml"
    baseline = dr.parse_subset(
        _baseline_blob(CONTRACT_REL).decode("utf-8"), "baseline-contract.yaml"
    )
    for key, value in baseline.items():
        assert key in contract, "pre-existing contract key vanished: %s (C-03)" % key
        assert contract[key] == value, "pre-existing contract key changed: %s (C-03)" % key
    # Feature 132 (pinning-audit, contract C-27) adds four flat pinning-fact registration
    # keys on top of the 131 baseline; Feature 134 (skill-delegation, contract C-54/C-56)
    # adds the skill-delegation flat key; Feature 135 (path-time-positioning, contract C-49)
    # adds the path-time-positioning flat key. The pre-existing keys stay untouched. The
    # exact additive set is pinned so an unrelated addition still fails this guard.
    allowed_post_baseline = {
        "pre-action-structure-review",
        "pinning-declaration-kinds", "pinning-forms",
        "pinning-finding-labels", "pinning-scan-surface",
        "skill-delegation",
        "path-time-positioning",
    }
    assert set(contract) - set(baseline) == allowed_post_baseline, (
        "contract additions must be the registered post-baseline flat keys only (C-03); "
        "found extra: %r" % (set(contract) - set(baseline) - allowed_post_baseline)
    )
    mirror = _require_file(CONTRACT_MIRROR)
    assert mirror.read_bytes() == _require_file(CONTRACT_YAML).read_bytes(), (
        "contract.yaml mirror differs from its framework source (C-06)"
    )


def test_post_131_fact_keys_extension_is_additive_in_the_pinned_test():
    text = _require_file(DECL_FACTS_TEST).read_text(encoding="utf-8")
    assert re.search(
        r'POST_131_FACT_KEYS\s*=\s*\{\s*"pre-action-structure-review"\s*\}', text
    ), (
        "missing subject: POST_131_FACT_KEYS = {\"pre-action-structure-review\"} is not present "
        "in tests/contract/test_declaration_facts.py (C-03)"
    )
    assert re.search(r"\|\s*POST_110_FACT_KEYS\s*\|\s*POST_131_FACT_KEYS", text), (
        "POST_131_FACT_KEYS must be unioned into the exact-key assertion without weakening it (C-03)"
    )
    for needle in (
        "assert not vanished",
        "POST_094_FACT_KEYS",
        "POST_105_FACT_KEYS",
        "POST_110_FACT_KEYS",
        'assert top_level[-1] == "registered_facts"',
    ):
        assert needle in text, "existing pinned assertion was weakened or removed: %r" % needle


# ---------------------------------------------------------------------------
# C-08 / C-13 — engine protocol constants pinned, no declared value literals, mirror parity
# ---------------------------------------------------------------------------
def _engine_text() -> str:
    return _require_file(ENGINE).read_text(encoding="utf-8")


def test_engine_source_carries_no_declared_value_literals():
    tree = ast.parse(_engine_text())
    docstrings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            doc = ast.get_docstring(node, clean=False)
            if doc:
                docstrings.add(doc)
    offenders = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            value = node.value
            if value in docstrings:
                continue
            for literal in FORBIDDEN_ENGINE_LITERALS:
                if literal in value:
                    offenders.append((literal, value))
    assert not offenders, (
        "engine source carries declared value literals instead of reading the facts entry: %r"
        % sorted(set(offenders))
    )


def test_engine_protocol_and_position_constants_are_pinned_per_c08():
    tree = ast.parse(_engine_text())
    consts = {}
    for node in tree.body:
        if (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
        ):
            try:
                consts[node.targets[0].id] = ast.literal_eval(node.value)
            except (ValueError, TypeError):
                continue
    assert consts.get("FACT_SLUG") == "pre-action-structure-review"
    assert consts.get("FACT_KIND") == "mapping"
    assert consts.get("LITERAL_FACT_SLUG") == "effective-concurrency"
    assert consts.get("DIGEST_ALGORITHM") == "sha256"
    assert consts.get("DIGEST_CANONICALIZATION") == (
        "canonical-json-sorted-compact-per-unit-newline-joined"
    )
    assert consts.get("MIN_DEGRADATION_REASONS") == 10
    assert consts.get("CLASS_DOMAIN_SIZE") == 4
    assert tuple(consts.get("FALLBACK_FACTS_REASONS", ())) == (
        "facts-missing", "facts-unreadable", "facts-out-of-domain",
    )
    assert list(consts.get("STATEMENT_KEYS", ())) == STATEMENT_KEY_ORDER
    assert consts.get("CLASS_NON_DECOMPOSABLE_ROLE") == 0
    assert consts.get("CLASS_MULTI_UNIT_ROLE") == 2
    assert [
        consts.get("POS_" + name)
        for name in (
            "FACTS_MISSING", "FACTS_UNREADABLE", "FACTS_OUT_OF_DOMAIN",
            "INPUT_MISSING", "INPUT_OUT_OF_DOMAIN", "RECORD_MISSING",
            "RECORD_UNREADABLE", "BLOCK_MISSING", "BLOCK_UNREADABLE",
            "BLOCK_FIELD_UNEXPECTED",
        )
    ] == list(range(10))
    assert tuple(consts.get("BLOCK_REQUIRED_FIELDS", ())) == (
        "class", "units", "graph_digest", "degree_rationale", "refusals",
    )
    assert tuple(consts.get("BLOCK_CONDITIONAL_FIELDS", ())) == (
        "class_evidence", "deciding_shape", "supersession", "degradation_reason",
    )
    assert tuple(consts.get("UNIT_SCALAR_ROLES", ())) == (
        "unit_id", "scope", "carrier", "verifier",
    )
    assert tuple(consts.get("UNIT_LIST_ROLES", ())) == (
        "inputs", "output_paths", "write_domain", "depends_on",
    )
    assert tuple(consts.get("RECORD_TRIPLE_KEYS", ())) == (
        "requested", "effective", "effective_reason",
    )
    assert tuple(consts.get("DEGREE_ROW_FIELDS", ())) == (
        "unit_id", "axis", "comparison_basis", "margin", "obligation", "evidence",
    )
    assert tuple(consts.get("DEGREE_AXIS_KEYS", ())) == (
        "axis", "comparison_basis", "margin",
    )
    assert tuple(consts.get("REFUSAL_ROW_FIELDS", ())) == (
        "candidate_id", "reason", "evidence",
    )
    assert consts.get("MARGIN_TOLERANCE") == 1e-9
    assert consts.get("SUPERSESSION_DIGEST_POSITION") == 0
    assert consts.get("SUPERSESSION_CHANGE_REASON_POSITION") == 1
    assert {
        "FINDING_DIGEST_MISMATCH": "digest-mismatch",
        "FINDING_CLASS_SHAPE": "class-shape",
        "FINDING_CLASS_EVIDENCE": "class-evidence-missing",
        "FINDING_GRAPH": "graph-well-formedness",
        "FINDING_DEGREE": "degree-rationale-incomplete",
        "FINDING_REFUSAL": "refusal-incomplete",
        "FINDING_UNIT_SET": "unit-set-divergence",
        "FINDING_CEILING": "unit-count-exceeds-ceiling",
        "FINDING_SUPERSESSION": "supersession-invalid",
        "FINDING_INPUT_ERROR": "input-error",
    } == {key: consts.get(key) for key in (
        "FINDING_DIGEST_MISMATCH", "FINDING_CLASS_SHAPE",
        "FINDING_CLASS_EVIDENCE", "FINDING_GRAPH", "FINDING_DEGREE",
        "FINDING_REFUSAL", "FINDING_UNIT_SET", "FINDING_CEILING",
        "FINDING_SUPERSESSION", "FINDING_INPUT_ERROR",
    )}


def test_engine_mirror_exists_and_equals_the_source():
    source = _require_file(ENGINE)
    mirror = _require_file(ENGINE_MIRROR)
    assert source.read_bytes() == mirror.read_bytes(), (
        "engine mirror differs from the framework source: %s != %s"
        % (ENGINE_REL, ENGINE_MIRROR)
    )


# ---------------------------------------------------------------------------
# C-23 — mutation fixtures are single-value copies of the facts entry shape
# ---------------------------------------------------------------------------
def _leaf_diffs(a, b, prefix=()):
    diffs = []
    if isinstance(a, dict) and isinstance(b, dict):
        for key in a:
            if key not in b:
                diffs.append((prefix + (key,), a[key], "<missing>"))
            else:
                diffs.extend(_leaf_diffs(a[key], b[key], prefix + (key,)))
        for key in b:
            if key not in a:
                diffs.append((prefix + (key,), "<missing>", b[key]))
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            diffs.append((prefix, a, b))
        else:
            for position, (left, right) in enumerate(zip(a, b)):
                diffs.extend(_leaf_diffs(left, right, prefix + (position,)))
    elif a != b:
        diffs.append((prefix, a, b))
    return diffs


def test_mutation_fixtures_are_single_value_copies_of_the_facts_entry_statement():
    body = _fact_body()
    statement = _statement()
    for name in (
        "facts-margin-half",
        "facts-margin-out-of-domain",
        "facts-ceiling-two",
        "facts-ceiling-below-two",
        "facts-ceiling-non-integer",
    ):
        path = _require_file(MUTATIONS / ("%s.yaml" % name))
        mutated = dr.parse_subset(path.read_text(encoding="utf-8"), str(path))
        assert isinstance(mutated, dict)
        assert set(mutated) == set(body), (
            "%s must carry the same fact keys as the declared entry: %r" % (name, sorted(mutated))
        )
        assert mutated["fact"] == "pre-action-structure-review"
        assert mutated["kind"] == "mapping"
        assert sorted(mutated["consumers"]) == sorted(body["consumers"])
        diffs = _leaf_diffs(statement, mutated["statement"])
        assert len(diffs) == 1, (
            "%s must differ from the declared statement in exactly one leaf value; diffs=%r"
            % (name, diffs)
        )
        (path_tuple, _old, new) = diffs[0]
        if name in MUTATION_EXPECTATIONS:
            expected_path, expected_value = MUTATION_EXPECTATIONS[name]
            assert path_tuple == expected_path and str(new) == expected_value, (
                "%s mutated the wrong leaf: %r -> %r" % (name, path_tuple, new)
            )
        elif name == "facts-margin-out-of-domain":
            assert path_tuple == ("coordination_cost", "margin")
            assert float(new) <= 0, "margin mutation must be non-positive; got %r" % (new,)
        elif name == "facts-ceiling-below-two":
            assert path_tuple == ("unit_count_ceiling",)
            assert int(new) < 2, "ceiling mutation must be below two; got %r" % (new,)
        elif name == "facts-ceiling-non-integer":
            assert path_tuple == ("unit_count_ceiling",)
            assert not re.fullmatch(r"-?[0-9]+", str(new)), (
                "ceiling mutation must be non-integer; got %r" % (new,)
            )
            float(new)
