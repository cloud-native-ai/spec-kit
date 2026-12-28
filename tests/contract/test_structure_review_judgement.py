"""Contract guard for the read-only judgement engine (feature 131).

Contracts: ``contracts/engine-and-cli.contract.md`` C-09…C-13 and
``contracts/reading-and-degree.contract.md`` C-14…C-20. Every synthetic record is
derived from the shipped record fixtures and written into pytest's ``tmp_path``; the
engine is driven through its own CLI (in-process via ``run_engine_in_process``).

Red-first: the engine file is absent on the implement-entry tree and every test fails
with a missing-subject assertion naming ``scripts/python/structure-review-check.py``.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

from script_api import run_engine_in_process

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
FIXTURES = REPO_ROOT / "tests/fixtures/structure-review"
RECORDS = FIXTURES / "records"
SCENARIOS = FIXTURES / "scenarios"
ENGINE = REPO_ROOT / "scripts/python/structure-review-check.py"
DECLARATION_READER = REPO_ROOT / "scripts/python/declaration_reader.py"

UNIT_FIELDS = (
    "unit_id", "scope", "inputs", "output_paths",
    "write_domain", "depends_on", "carrier", "verifier",
)

JSON_KEYS = {
    "record", "decision", "reason", "findings", "class", "class_evidence",
    "units", "graph_digest", "concurrency", "degree",
}

STRUCTURE_PATH = ("evidence", "structure")


def _load_reader():
    spec = importlib.util.spec_from_file_location("declaration_reader_131_judge", DECLARATION_READER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


dr = _load_reader()


def _require_engine() -> Path:
    assert ENGINE.is_file(), (
        "missing subject: scripts/python/structure-review-check.py is not present on this tree"
    )
    return ENGINE


def _run(*args) -> object:
    _require_engine()
    return run_engine_in_process(ENGINE, [str(arg) for arg in args])


def _record(name: str) -> Path:
    path = RECORDS / name
    assert path.is_file(), "missing fixture: tests/fixtures/structure-review/records/%s" % name
    return path


def _parse(path: Path) -> dict:
    body = dr.parse_subset(Path(path).read_text(encoding="utf-8"), str(path))
    assert isinstance(body, dict), "record must parse as a mapping: %s" % path
    return body


def _block(body: dict) -> dict:
    node = body
    for key in STRUCTURE_PATH:
        assert isinstance(node, dict) and key in node, "structure path missing at %r" % key
        node = node[key]
    return node


def canonical_digest(units) -> str:
    lines = []
    for unit in units:
        obj = {field: unit[field] for field in UNIT_FIELDS}
        lines.append(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False))
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()


def _emit_mapping(obj: dict, indent: int) -> list:
    pad = "  " * indent
    lines = []
    for key, value in obj.items():
        if isinstance(value, dict):
            lines.append("%s%s:" % (pad, key))
            lines.extend(_emit_mapping(value, indent + 1))
        elif isinstance(value, list):
            if not value:
                lines.append("%s%s: []" % (pad, key))
            else:
                lines.append("%s%s:" % (pad, key))
                lines.extend(_emit_sequence(value, indent + 1))
        else:
            lines.append("%s%s: %s" % (pad, key, value))
    return lines


def _emit_sequence(items: list, indent: int) -> list:
    pad = "  " * indent
    lines = []
    for item in items:
        if isinstance(item, dict):
            entries = list(item.items())
            first_key, first_value = entries[0]
            if isinstance(first_value, list):
                if not first_value:
                    lines.append("%s- %s: []" % (pad, first_key))
                else:
                    lines.append("%s- %s:" % (pad, first_key))
                    lines.extend(_emit_sequence(first_value, indent + 1))
                rest = dict(entries[1:])
                lines.extend(_emit_mapping(rest, indent + 1))
            elif isinstance(first_value, dict):
                lines.append("%s-" % pad)
                lines.extend(_emit_mapping(item, indent + 1))
            else:
                lines.append("%s- %s: %s" % (pad, first_key, first_value))
                rest = dict(entries[1:])
                lines.extend(_emit_mapping(rest, indent + 1))
        else:
            lines.append("%s- %s" % (pad, item))
    return lines


def _write_record(tmp_path: Path, body: dict, name: str = "synthetic.reading.yaml") -> Path:
    path = tmp_path / name
    path.write_text("\n".join(_emit_mapping(body, 0)) + "\n", encoding="utf-8")
    return path


def _conforming_body() -> dict:
    return _parse(_record("conforming-decomposable.reading.yaml"))


def _json_run(record_path: Path, repo: Path = REPO_ROOT, extra=()):
    args = ["--record", str(record_path), "--repo", str(repo), "--json", *extra]
    return _run(*args)


def _expect_input_error(proc, reason: str, detail_contains=None):
    assert proc.returncode == 2, (
        "input error must exit 2 (got %r): %r %r" % (proc.returncode, proc.stdout, proc.stderr)
    )
    payload = json.loads(proc.stdout)
    assert payload["decision"] == "input-error"
    assert payload["reason"] == reason, "reason must be %r; got %r" % (reason, payload["reason"])
    assert payload["class"] is None
    assert payload["class_evidence"] is None
    assert payload["units"] == 0
    assert payload["graph_digest"] is None
    assert payload["concurrency"] == {
        "requested": None, "effective": None, "effective_reason": None,
    }
    assert payload["degree"] == {"rationale": 0, "refusals": 0}
    assert len(payload["findings"]) == 1
    finding = payload["findings"][0]
    assert finding["code"] == "input-error"
    assert str(finding["detail"]).strip()
    if detail_contains is not None:
        assert detail_contains in finding["detail"], (
            "input error detail must name %r; got %r" % (detail_contains, finding["detail"])
        )
    assert any(line.startswith("error: ") for line in proc.stderr.splitlines()), (
        "input error must write one `error: <detail>` line to stderr; got %r" % proc.stderr
    )
    return payload


def _finding_codes(proc) -> list:
    payload = json.loads(proc.stdout)
    return [finding["code"] for finding in payload["findings"]]


# ---------------------------------------------------------------------------
# C-09 — CLI surface and script interface contract
# ---------------------------------------------------------------------------
def test_cli_help_answers_with_four_labels_and_exits_zero():
    for flag in ("--help", "-h"):
        proc = _run(flag)
        assert proc.returncode == 0, "%s must exit 0; got %r" % (flag, proc.returncode)
        out = proc.stdout.lower()
        for label in ("usage", "options", "side-effects:", "exit-codes:"):
            assert label in out, "%s help lacks the %r label (C-09)" % (flag, label)


def test_cli_version_prints_one_identity_line_and_exits_zero():
    proc = _run("--version")
    assert proc.returncode == 0, "--version must exit 0"
    lines = proc.stdout.splitlines()
    assert len(lines) == 1, "--version prints one line; got %r" % (proc.stdout,)
    assert lines[0].startswith("structure-review-check.py "), (
        "version line is `<script-name> <version>`; got %r" % lines[0]
    )
    assert len(lines[0].split()) == 2


def test_cli_undeclared_option_is_rejected_before_the_action():
    for argv in (["--bogus"], ["--action", "reading"], ["--json-out", "/tmp/x"]):
        proc = _run(*argv)
        assert proc.returncode == 2, (
            "undeclared option %r must exit 2 before the action; got %r"
            % (argv, proc.returncode)
        )
        assert "decision" not in proc.stdout


def test_cli_requires_record_and_has_no_positionals():
    proc = _run("--json")
    assert proc.returncode == 2, "--record is required and rejected by argparse with exit 2"
    proc = _run("extra", "--record", str(_record("conforming-decomposable.reading.yaml")), "--json")
    assert proc.returncode != 0, "the engine exposes no positional arguments"


# ---------------------------------------------------------------------------
# C-10 / C-11 — exit taxonomy, JSON schema, human face, four observables
# ---------------------------------------------------------------------------
def _render(value) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def test_conforming_record_passes_with_exact_json_schema_and_human_face():
    record = _record("conforming-decomposable.reading.yaml")
    proc = _json_run(record)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    payload = json.loads(proc.stdout)
    assert set(payload) == JSON_KEYS, "JSON keys must be exactly the ten contract keys"
    assert payload["record"] == str(record)
    assert payload["decision"] == "pass"
    assert payload["reason"] is None
    assert payload["findings"] == []
    assert payload["class"] == "decomposable"
    assert payload["class_evidence"]
    assert payload["units"] == 2
    digest = payload["graph_digest"]
    assert set(digest) == {"recorded", "recomputed", "match"}
    parsed = _parse(record)
    computed = canonical_digest(_block(parsed)["units"])
    assert digest["recorded"] == computed == digest["recomputed"]
    assert digest["match"] is True
    assert payload["concurrency"] == {
        "requested": parsed["requested"],
        "effective": parsed["effective"],
        "effective_reason": parsed["effective_reason"],
    }
    assert payload["degree"] == {"rationale": 2, "refusals": 0}

    human = _run("--record", str(record), "--repo", str(REPO_ROOT))
    assert human.returncode == 0
    lines = human.stdout.splitlines()
    expected_lines = [
        "record: %s" % payload["record"],
        "decision: %s" % payload["decision"],
        "reason: %s" % _render(payload["reason"]),
        "class: %s" % _render(payload["class"]),
        "class_evidence: %s" % _render(payload["class_evidence"]),
        "units: %s" % payload["units"],
        "graph_digest: %s" % digest["recorded"],
        "graph_digest_recomputed: %s" % digest["recomputed"],
        "graph_digest_match: %s" % _render(digest["match"]),
        "requested: %s" % _render(payload["concurrency"]["requested"]),
        "effective: %s" % _render(payload["concurrency"]["effective"]),
        "effective_reason: %s" % _render(payload["concurrency"]["effective_reason"]),
        "degree_rationale: %s" % payload["degree"]["rationale"],
        "refusals: %s" % payload["degree"]["refusals"],
        "findings: 0",
    ]
    for expected_line in expected_lines:
        assert expected_line in lines, (
            "human face must render %r line by line (C-11)" % expected_line
        )


def test_four_observables_render_from_the_same_record():
    record = _record("conforming-decomposable.reading.yaml")
    payload = json.loads(_json_run(record).stdout)
    parsed = _parse(record)
    block = _block(parsed)
    assert payload["class"] == block["class"]
    assert payload["class_evidence"] == block["class_evidence"]
    assert payload["graph_digest"]["recorded"] == block["graph_digest"]
    assert payload["concurrency"]["requested"] == parsed["requested"]
    assert payload["concurrency"]["effective"] == parsed["effective"]
    assert payload["concurrency"]["effective_reason"] == parsed["effective_reason"]
    assert payload["degree"]["rationale"] == len(block["degree_rationale"])
    assert payload["degree"]["refusals"] == len(block["refusals"])


def test_input_error_shape_reason_and_stderr_line():
    proc = _json_run(_record("missing-block.reading.yaml"))
    _expect_input_error(proc, "block-missing")
    proc = _json_run(_record("block-unreadable.reading.yaml"))
    _expect_input_error(proc, "block-unreadable")
    proc = _json_run(_record("unexpected-field.reading.yaml"))
    _expect_input_error(proc, "block-field-unexpected", detail_contains="extra_field")


# ---------------------------------------------------------------------------
# C-10 — fail decisions and the nine finding codes
# ---------------------------------------------------------------------------
def test_digest_mismatch_fixture_fails_with_digest_mismatch():
    proc = _json_run(_record("digest-mismatch.reading.yaml"))
    assert proc.returncode == 1
    payload = json.loads(proc.stdout)
    assert payload["decision"] == "fail"
    assert payload["graph_digest"]["recorded"] != payload["graph_digest"]["recomputed"]
    assert payload["graph_digest"]["match"] is False
    assert "digest-mismatch" in [f["code"] for f in payload["findings"]]


def test_class_shape_contradiction_fixtures_fail_with_class_shape():
    for name in ("class-shape-contradiction", "zero-unit-trivial", "must-not-decompose-wrong-code"):
        proc = _json_run(_record("%s.reading.yaml" % name))
        assert proc.returncode == 1, "%s must exit 1; got %r" % (name, proc.returncode)
        assert _finding_codes(proc) == ["class-shape"], (
            "%s must fail with class-shape only; got %r" % (name, _finding_codes(proc))
        )


def test_class_evidence_missing_fixture_fails_with_class_evidence_missing():
    proc = _json_run(_record("class-evidence-missing.reading.yaml"))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["class-evidence-missing"]


def test_graph_well_formedness_fixtures_fail_with_graph_well_formedness():
    for name in ("duplicate-unit-id", "forward-edge", "edge-consumption-mismatch"):
        proc = _json_run(_record("%s.reading.yaml" % name))
        assert proc.returncode == 1, "%s must exit 1; got %r" % (name, proc.returncode)
        assert "graph-well-formedness" in _finding_codes(proc), (
            "%s must produce graph-well-formedness; got %r" % (name, _finding_codes(proc))
        )


def test_refusal_incomplete_fixture_fails_with_refusal_incomplete():
    proc = _json_run(_record("refusal-missing-evidence.reading.yaml"))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["refusal-incomplete"]


def test_top_level_unit_divergence_fixture_fails_with_unit_set_divergence():
    proc = _json_run(_record("top-level-unit-divergence.reading.yaml"))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["unit-set-divergence"]


# ---------------------------------------------------------------------------
# C-12 — canonical digest recomputation
# ---------------------------------------------------------------------------
def test_canonical_digest_recomputation_is_order_sensitive_and_field_scoped():
    record = _record("conforming-decomposable.reading.yaml")
    payload = json.loads(_json_run(record).stdout)
    block = _block(_parse(record))
    units = block["units"]
    assert canonical_digest(units) == block["graph_digest"]
    assert payload["graph_digest"]["recomputed"] == block["graph_digest"]
    reversed_digest = canonical_digest(list(reversed(units)))
    assert reversed_digest != block["graph_digest"], (
        "declaration order is part of the digest input (C-12)"
    )
    # Changing one declared unit field changes the canonical digest input.
    changed = [dict(unit) for unit in units]
    changed[0]["scope"] = changed[0]["scope"] + " altered"
    assert canonical_digest(changed) != block["graph_digest"]


def test_digest_mismatch_finding_when_a_unit_field_changes_under_a_stale_digest(tmp_path):
    body = _conforming_body()
    body["evidence"]["structure"]["units"][0]["scope"] = "produce artifact A but altered"
    path = _write_record(tmp_path, body)
    proc = _json_run(path)
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["digest-mismatch"]


# ---------------------------------------------------------------------------
# C-14 / C-15 — block location, closed field set, conditional fields
# ---------------------------------------------------------------------------
def test_block_field_set_is_closed_and_five_required_fields_are_enforced(tmp_path):
    body = _conforming_body()
    body["evidence"]["structure"]["ghost_field"] = "unexpected"
    proc = _json_run(_write_record(tmp_path, body, "extra-key.reading.yaml"))
    _expect_input_error(proc, "block-field-unexpected", detail_contains="ghost_field")

    for field in ("class", "units", "graph_digest", "degree_rationale", "refusals"):
        mutated = _conforming_body()
        del mutated["evidence"]["structure"][field]
        proc = _json_run(_write_record(tmp_path, mutated, "missing-%s.reading.yaml" % field))
        _expect_input_error(proc, "input-missing")


def test_conditional_deciding_shape_presence_rules(tmp_path):
    base = _parse(_record("must-not-decompose-single-unit.reading.yaml"))
    mutated = json.loads(json.dumps(base))
    del mutated["evidence"]["structure"]["deciding_shape"]
    _expect_input_error(_json_run(_write_record(tmp_path, mutated, "ds-missing.reading.yaml")),
                        "input-missing")

    mutated = json.loads(json.dumps(base))
    mutated["evidence"]["structure"]["deciding_shape"] = "ghost-shape"
    _expect_input_error(_json_run(_write_record(tmp_path, mutated, "ds-domain.reading.yaml")),
                        "input-out-of-domain")

    other = _parse(SCENARIOS / "typo-fix/typo-fix.reading.yaml")
    other["evidence"]["structure"]["deciding_shape"] = "single-writer"
    _expect_input_error(_json_run(_write_record(tmp_path, other, "ds-unexpected.reading.yaml")),
                        "input-out-of-domain")


def test_conditional_degradation_reason_presence_rules(tmp_path):
    base = _parse(_record("degraded-not-evaluated.reading.yaml"))
    mutated = json.loads(json.dumps(base))
    del mutated["evidence"]["structure"]["degradation_reason"]
    _expect_input_error(_json_run(_write_record(tmp_path, mutated, "dr-missing.reading.yaml")),
                        "input-missing")

    mutated = json.loads(json.dumps(base))
    mutated["evidence"]["structure"]["degradation_reason"] = "ghost-reason"
    _expect_input_error(_json_run(_write_record(tmp_path, mutated, "dr-domain.reading.yaml")),
                        "input-out-of-domain")

    other = _conforming_body()
    other["evidence"]["structure"]["degradation_reason"] = "facts-missing"
    _expect_input_error(_json_run(_write_record(tmp_path, other, "dr-unexpected.reading.yaml")),
                        "input-out-of-domain")


def test_class_domain_missing_and_out_of_domain(tmp_path):
    mutated = _conforming_body()
    mutated["evidence"]["structure"]["class"] = "ghost-class"
    _expect_input_error(_json_run(_write_record(tmp_path, mutated)), "input-out-of-domain")
    mutated = _conforming_body()
    del mutated["evidence"]["structure"]["class"]
    _expect_input_error(_json_run(_write_record(tmp_path, mutated)), "input-missing")


# ---------------------------------------------------------------------------
# C-16 — class verdict, class evidence and class-shape constraints
# ---------------------------------------------------------------------------
def test_must_not_decompose_green_fixture_passes_and_bad_evidence_fails(tmp_path):
    proc = _json_run(_record("must-not-decompose-single-unit.reading.yaml"))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    payload = json.loads(proc.stdout)
    assert payload["decision"] == "pass"
    assert payload["class"] == "must-not-decompose"
    assert payload["units"] == 1
    assert payload["concurrency"]["effective_reason"] == "write-conflict"

    mutated = _parse(_record("must-not-decompose-single-unit.reading.yaml"))
    mutated["evidence"]["structure"]["class_evidence"] = "no shape named in this evidence text"
    proc = _json_run(_write_record(tmp_path, mutated))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["class-shape"], (
        "must-not-decompose class_evidence must name deciding_shape (C-16); got %r"
        % _finding_codes(proc)
    )


def test_trivial_standard_and_decomposable_shape_constraints(tmp_path):
    proc = _json_run(_record("degraded-not-evaluated.reading.yaml"))
    assert proc.returncode == 0, "a faithfully recorded degradation reading passes with exit 0"
    payload = json.loads(proc.stdout)
    assert payload["class"] == "not_evaluated"
    assert payload["units"] == 1

    # decomposable with one unit contradicts its class shape.
    mutated = _conforming_body()
    block = mutated["evidence"]["structure"]
    block["units"] = [block["units"][0]]
    block["degree_rationale"] = [block["degree_rationale"][0]]
    block["graph_digest"] = canonical_digest(block["units"])
    proc = _json_run(_write_record(tmp_path, mutated))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["class-shape"]


# ---------------------------------------------------------------------------
# C-17 — unit schema and graph well-formedness
# ---------------------------------------------------------------------------
def test_unit_schema_closed_fields_and_types(tmp_path):
    mutated = _conforming_body()
    del mutated["evidence"]["structure"]["units"][0]["verifier"]
    _expect_input_error(_json_run(_write_record(tmp_path, mutated)), "input-missing")

    mutated = _conforming_body()
    mutated["evidence"]["structure"]["units"][0]["ghost"] = "x"
    _expect_input_error(_json_run(_write_record(tmp_path, mutated)), "block-field-unexpected")

    mutated = _conforming_body()
    mutated["evidence"]["structure"]["units"][0]["scope"] = ""
    _expect_input_error(_json_run(_write_record(tmp_path, mutated)), "input-out-of-domain")

    mutated = _conforming_body()
    mutated["evidence"]["structure"]["units"][0]["inputs"] = "dist/a.txt"
    _expect_input_error(_json_run(_write_record(tmp_path, mutated)), "input-out-of-domain")


def test_graph_edge_exists_iff_consumption(tmp_path):
    # inputs consume a predecessor's output without declaring the dependency edge
    mutated = _conforming_body()
    mutated["evidence"]["structure"]["units"][1]["depends_on"] = []
    proc = _json_run(_write_record(tmp_path, mutated))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["graph-well-formedness", "digest-mismatch"]

    # declared dependency edge with no consumption
    mutated = _conforming_body()
    mutated["evidence"]["structure"]["units"][1]["inputs"] = []
    proc = _json_run(_write_record(tmp_path, mutated))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["graph-well-formedness", "digest-mismatch"]


# ---------------------------------------------------------------------------
# C-18 — degree rationale and refusal rows
# ---------------------------------------------------------------------------
def _with_rationale_margin(tmp_path: Path, margin: str) -> Path:
    body = _conforming_body()
    body["evidence"]["structure"]["degree_rationale"][0]["margin"] = margin
    return _write_record(tmp_path, body, "margin-%s.reading.yaml" % margin.replace(".", "_"))


def test_degree_rationale_axis_form_margin_and_tolerance(tmp_path):
    proc = _json_run(_with_rationale_margin(tmp_path, "0.20"))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["degree-rationale-incomplete"]

    proc = _json_run(_with_rationale_margin(tmp_path, "0.2500000001"))
    assert proc.returncode == 0, (
        "|margin - declared margin| < 1e-9 stays inside the tolerance (C-18): %r %r"
        % (proc.stdout, proc.stderr)
    )

    body = _conforming_body()
    body["evidence"]["structure"]["degree_rationale"][0]["axis"] = "ghost-axis"
    assert _finding_codes(_json_run(_write_record(tmp_path, body))) == [
        "degree-rationale-incomplete"
    ]

    body = _conforming_body()
    body["evidence"]["structure"]["degree_rationale"][0]["comparison_basis"] = ""
    assert _finding_codes(_json_run(_write_record(tmp_path, body))) == [
        "degree-rationale-incomplete"
    ]


def test_degree_rationale_obligation_form_and_missing_rows(tmp_path):
    body = _conforming_body()
    body["evidence"]["structure"]["degree_rationale"][1]["obligation"] = "ghost-obligation"
    assert _finding_codes(_json_run(_write_record(tmp_path, body))) == [
        "degree-rationale-incomplete"
    ]

    body = _conforming_body()
    body["evidence"]["structure"]["degree_rationale"][1]["evidence"] = ""
    assert _finding_codes(_json_run(_write_record(tmp_path, body))) == [
        "degree-rationale-incomplete"
    ]

    body = _conforming_body()
    body["evidence"]["structure"]["degree_rationale"] = [
        body["evidence"]["structure"]["degree_rationale"][0]
    ]
    assert _finding_codes(_json_run(_write_record(tmp_path, body))) == [
        "degree-rationale-incomplete"
    ]


def test_degree_rationale_row_fields_closed_and_unit_id_required(tmp_path):
    body = _conforming_body()
    body["evidence"]["structure"]["degree_rationale"][0]["ghost"] = "x"
    _expect_input_error(_json_run(_write_record(tmp_path, body)), "block-field-unexpected")

    body = _conforming_body()
    del body["evidence"]["structure"]["degree_rationale"][0]["unit_id"]
    _expect_input_error(_json_run(_write_record(tmp_path, body)), "input-missing")

    body = _conforming_body()
    body["evidence"]["structure"]["degree_rationale"] = "none"
    _expect_input_error(_json_run(_write_record(tmp_path, body)), "input-out-of-domain")


def test_refusal_rows_closed_and_complete(tmp_path):
    base = _parse(_record("refusal-missing-evidence.reading.yaml"))

    mutated = json.loads(json.dumps(base))
    mutated["evidence"]["structure"]["refusals"][0]["reason"] = "ghost-reason"
    assert _finding_codes(_json_run(_write_record(tmp_path, mutated))) == ["refusal-incomplete"]

    mutated = json.loads(json.dumps(base))
    mutated["evidence"]["structure"]["refusals"][0]["evidence"] = ""
    assert _finding_codes(_json_run(_write_record(tmp_path, mutated))) == ["refusal-incomplete"]

    mutated = json.loads(json.dumps(base))
    mutated["evidence"]["structure"]["refusals"][0]["candidate_id"] = ""
    assert _finding_codes(_json_run(_write_record(tmp_path, mutated))) == ["refusal-incomplete"]

    mutated = json.loads(json.dumps(base))
    mutated["evidence"]["structure"]["refusals"][0]["ghost"] = "x"
    _expect_input_error(_json_run(_write_record(tmp_path, mutated)), "block-field-unexpected")

    mutated = json.loads(json.dumps(base))
    mutated["evidence"]["structure"]["refusals"] = "none"
    _expect_input_error(_json_run(_write_record(tmp_path, mutated)), "input-out-of-domain")


# ---------------------------------------------------------------------------
# C-19 — ceiling and top-level units seam
# ---------------------------------------------------------------------------
def _independent_units(count: int):
    units = []
    for index in range(count):
        units.append({
            "unit_id": "unit-%d" % index,
            "scope": "produce artifact %d" % index,
            "inputs": [],
            "output_paths": ["dist/%d.txt" % index],
            "write_domain": ["src/%d.txt" % index],
            "depends_on": [],
            "carrier": "external-process",
            "verifier": "verifier-%d" % index,
        })
    rationale = [
        {
            "unit_id": "unit-%d" % index,
            "obligation": "write-isolation",
            "evidence": "separated file-level write paths src/%d.txt" % index,
        }
        for index in range(count)
    ]
    return units, rationale


def test_unit_count_exceeds_ceiling_finding(tmp_path):
    units, rationale = _independent_units(5)
    body = {
        "requested": "5", "effective": "5", "effective_reason": "concurrent",
        "evidence": {"structure": {
            "class": "decomposable",
            "class_evidence": "five independent artifacts",
            "units": units,
            "graph_digest": canonical_digest(units),
            "degree_rationale": rationale,
            "refusals": [],
        }},
    }
    proc = _json_run(_write_record(tmp_path, body, "five-units.reading.yaml"))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["unit-count-exceeds-ceiling"]

    units, rationale = _independent_units(4)
    body["evidence"]["structure"]["units"] = units
    body["evidence"]["structure"]["degree_rationale"] = rationale
    body["evidence"]["structure"]["graph_digest"] = canonical_digest(units)
    body["requested"] = "4"
    body["effective"] = "4"
    proc = _json_run(_write_record(tmp_path, body, "four-units.reading.yaml"))
    assert proc.returncode == 0, (
        "four admitted units sit at the declared ceiling and pass (C-19): %r %r"
        % (proc.stdout, proc.stderr)
    )


def test_top_level_units_seam_membership_and_types(tmp_path):
    body = _conforming_body()
    body["units"] = [{"unit_id": "unit-a"}]
    assert _json_run(_write_record(tmp_path, body, "tl-subset.reading.yaml")).returncode == 0

    body = _conforming_body()
    body["units"] = "unit-a"
    _expect_input_error(_json_run(_write_record(tmp_path, body, "tl-scalar.reading.yaml")),
                        "input-out-of-domain")

    body = _conforming_body()
    body["units"] = [{"scope": "missing unit id"}]
    _expect_input_error(_json_run(_write_record(tmp_path, body, "tl-noid.reading.yaml")),
                        "input-missing")


# ---------------------------------------------------------------------------
# C-20 — no recomputation; supersession reference
# ---------------------------------------------------------------------------
def test_top_level_triple_rendered_verbatim_and_required(tmp_path):
    unit = {
        "unit_id": "unit-only",
        "scope": "one standard change",
        "inputs": [],
        "output_paths": ["src/only.txt"],
        "write_domain": ["src/only.txt"],
        "depends_on": [],
        "carrier": "virtual",
        "verifier": "verifier-only",
    }
    body = {
        "requested": "3", "effective": "1", "effective_reason": "single-unit",
        "evidence": {"structure": {
            "class": "standard",
            "class_evidence": "one standard change recorded regardless of the triple values",
            "units": [unit],
            "graph_digest": canonical_digest([unit]),
            "degree_rationale": [{
                "unit_id": "unit-only",
                "obligation": "verification-independence",
                "evidence": "independent verifier verifier-only holds the acceptance evidence",
            }],
            "refusals": [],
        }},
    }
    proc = _json_run(_write_record(tmp_path, body, "verbatim-triple.reading.yaml"))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    payload = json.loads(proc.stdout)
    assert payload["concurrency"] == {
        "requested": "3", "effective": "1", "effective_reason": "single-unit",
    }, "the top-level triple is rendered verbatim, never recomputed (C-20)"

    del body["effective_reason"]
    _expect_input_error(_json_run(_write_record(tmp_path, body, "triple-missing.reading.yaml")),
                        "input-missing")


def test_supersession_valid_and_invalid(tmp_path):
    proc = _json_run(_record("rebaseline-supersession.reading.yaml"))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert json.loads(proc.stdout)["decision"] == "pass"

    base = _parse(_record("rebaseline-supersession.reading.yaml"))

    def mutated_supersession(**changes):
        body = json.loads(json.dumps(base))
        body["evidence"]["structure"]["supersession"].update(changes)
        return body

    proc = _json_run(_write_record(
        tmp_path, mutated_supersession(superseded_graph_digest="abc"), "ss-short.reading.yaml"))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["supersession-invalid"]

    proc = _json_run(_write_record(
        tmp_path, mutated_supersession(superseded_graph_digest="A" * 64), "ss-upper.reading.yaml"))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["supersession-invalid"]

    proc = _json_run(_write_record(
        tmp_path, mutated_supersession(change_reason="ghost-change"), "ss-reason.reading.yaml"))
    assert proc.returncode == 1
    assert _finding_codes(proc) == ["supersession-invalid"]

    body = json.loads(json.dumps(base))
    body["evidence"]["structure"]["supersession"]["ghost"] = "x"
    _expect_input_error(_json_run(_write_record(tmp_path, body, "ss-extra.reading.yaml")),
                        "block-field-unexpected")

    body = json.loads(json.dumps(base))
    del body["evidence"]["structure"]["supersession"]["change_reason"]
    _expect_input_error(_json_run(_write_record(tmp_path, body, "ss-missing.reading.yaml")),
                        "input-missing")

    body = json.loads(json.dumps(base))
    body["evidence"]["structure"]["supersession"] = "scope-change"
    _expect_input_error(_json_run(_write_record(tmp_path, body, "ss-scalar.reading.yaml")),
                        "input-out-of-domain")
