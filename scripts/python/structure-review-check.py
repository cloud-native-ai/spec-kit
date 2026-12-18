#!/usr/bin/env python3
"""Read-only deterministic judgement engine for the pre-action structure review.

The engine reads one existing concurrency reading record, locates the structure block at the
dotted location declared in the facts entry, validates the block (closed field set, class
and conditional fields, unit schema), recomputes the canonical graph digest from the
declared unit fields and reports the documented checks. Every declared token, domain, order,
margin, ceiling and field list is read at run time from the single declared facts entry
through ``scripts/python/declaration_reader.py``; only protocol and position schema
constants live in this file. CPython stdlib only, zero network, zero writes: output goes to
stdout and stderr only.

Usage:
  python3 scripts/python/structure-review-check.py --record PATH [--repo PATH] [--json]

Options:
  --record PATH   the reading record to judge (required)
  --repo PATH     repository root whose declaration layer is read
                  (default: resolved from this script's own location)
  --json          render the machine face; the default is the human face
  -h, --help      show this help and exit
  --version       print the script name and framework version, then exit

Exit codes:
  0  judgement passed (including a faithfully rendered degradation reading)
  1  a documented check failed (at least one finding)
  2  input error (missing, unreadable, incomplete or out-of-domain input)
"""

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

_HERE = str(Path(__file__).resolve().parent)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

try:
    from script_interface_cli import configure_parser as _sig_configure
    from script_interface_cli import guard_argv as _sig_guard
    from script_interface_cli import VersionAction as _VersionAction
except ImportError:  # pragma: no cover - a copy without the helper still runs its actions
    _VersionAction = None

    def _sig_configure(parser, **_kwargs):
        return parser

    def _sig_guard(_argv=None, declared=None, **_kwargs):
        return None

try:
    import declaration_reader
except ImportError:  # pragma: no cover - defensive; the sibling always ships together
    declaration_reader = None


FACT_SLUG = "pre-action-structure-review"
FACT_KIND = "mapping"
LITERAL_FACT_SLUG = "effective-concurrency"
DIGEST_ALGORITHM = "sha256"
DIGEST_CANONICALIZATION = "canonical-json-sorted-compact-per-unit-newline-joined"
MIN_DEGRADATION_REASONS = 10
CLASS_DOMAIN_SIZE = 4
FALLBACK_FACTS_REASONS = ("facts-missing", "facts-unreadable", "facts-out-of-domain")
STATEMENT_KEYS = (
    "structure_classes",
    "coordination_cost",
    "unit_count_ceiling",
    "refusal_reasons",
    "shape_serial_codes",
    "structure_block",
    "digest",
    "degradation_reasons",
)

CLASS_NON_DECOMPOSABLE_ROLE = 0
CLASS_MULTI_UNIT_ROLE = 2

POS_FACTS_MISSING = 0
POS_FACTS_UNREADABLE = 1
POS_FACTS_OUT_OF_DOMAIN = 2
POS_INPUT_MISSING = 3
POS_INPUT_OUT_OF_DOMAIN = 4
POS_RECORD_MISSING = 5
POS_RECORD_UNREADABLE = 6
POS_BLOCK_MISSING = 7
POS_BLOCK_UNREADABLE = 8
POS_BLOCK_FIELD_UNEXPECTED = 9

BLOCK_REQUIRED_FIELDS = ("class", "units", "graph_digest", "degree_rationale", "refusals")
BLOCK_CONDITIONAL_FIELDS = (
    "class_evidence", "deciding_shape", "supersession", "degradation_reason",
)
UNIT_SCALAR_ROLES = ("unit_id", "scope", "carrier", "verifier")
UNIT_LIST_ROLES = ("inputs", "output_paths", "write_domain", "depends_on")
RECORD_TRIPLE_KEYS = ("requested", "effective", "effective_reason")
DEGREE_ROW_FIELDS = ("unit_id", "axis", "comparison_basis", "margin", "obligation", "evidence")
DEGREE_AXIS_KEYS = ("axis", "comparison_basis", "margin")
REFUSAL_ROW_FIELDS = ("candidate_id", "reason", "evidence")
MARGIN_TOLERANCE = 1e-9
SUPERSESSION_DIGEST_POSITION = 0
SUPERSESSION_CHANGE_REASON_POSITION = 1

FINDING_DIGEST_MISMATCH = "digest-mismatch"
FINDING_CLASS_SHAPE = "class-shape"
FINDING_CLASS_EVIDENCE = "class-evidence-missing"
FINDING_GRAPH = "graph-well-formedness"
FINDING_DEGREE = "degree-rationale-incomplete"
FINDING_REFUSAL = "refusal-incomplete"
FINDING_UNIT_SET = "unit-set-divergence"
FINDING_CEILING = "unit-count-exceeds-ceiling"
FINDING_SUPERSESSION = "supersession-invalid"
FINDING_INPUT_ERROR = "input-error"


class InputError(Exception):
    """One fail-closed input error carrying the degradation reason token and a detail."""

    def __init__(self, reason, detail):
        super().__init__(detail)
        self.reason = reason
        self.detail = detail


def _is_text(value):
    return isinstance(value, str) and value.strip() != ""


def _is_text_list(value):
    return isinstance(value, list) and all(_is_text(item) for item in value)


def _is_nonempty_text_list(value):
    return isinstance(value, list) and bool(value) and all(_is_text(item) for item in value)


def _parse_number(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        number = float(value)
    elif isinstance(value, str):
        try:
            number = float(value.strip())
        except (TypeError, ValueError):
            return None
    else:
        return None
    if math.isnan(number) or math.isinf(number):
        return None
    return number


def _parse_integer(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str):
        text = value.strip()
        if re.fullmatch(r"-?[0-9]+", text):
            return int(text)
    return None


def _fallback_reason(statement, index):
    if isinstance(statement, dict):
        reasons = statement.get("degradation_reasons")
        if isinstance(reasons, list) and len(reasons) >= MIN_DEGRADATION_REASONS:
            if 0 <= index < len(reasons) and _is_text(reasons[index]):
                return reasons[index]
    if 0 <= index < len(FALLBACK_FACTS_REASONS):
        return FALLBACK_FACTS_REASONS[index]
    return FALLBACK_FACTS_REASONS[-1]


def _domain_error(statement, detail):
    raise InputError(_fallback_reason(statement, POS_FACTS_OUT_OF_DOMAIN), detail)


def _load_statement(repo):
    if declaration_reader is None:
        raise InputError(FALLBACK_FACTS_REASONS[POS_FACTS_OUT_OF_DOMAIN],
                         "declaration reader helper is unavailable")
    try:
        fact = declaration_reader.load_fact(repo, FACT_SLUG)
    except declaration_reader.DeclarationError as error:
        missing = error.template == getattr(declaration_reader, "ABSENT_FINDING", "STR-014")
        index = POS_FACTS_MISSING if missing else POS_FACTS_UNREADABLE
        raise InputError(
            _fallback_reason(None, index),
            "facts entry %s: %s" % ("missing" if missing else "unreadable", error),
        )
    body = fact.get("body")
    if not isinstance(body, dict):
        raise InputError(_fallback_reason(None, POS_FACTS_OUT_OF_DOMAIN),
                         "facts entry body is not a mapping")
    statement = body.get("statement")
    if body.get("kind") != FACT_KIND:
        raise InputError(_fallback_reason(statement, POS_FACTS_OUT_OF_DOMAIN),
                         "facts entry kind is not %s" % FACT_KIND)
    if not isinstance(statement, dict):
        raise InputError(_fallback_reason(None, POS_FACTS_OUT_OF_DOMAIN),
                         "facts entry statement is not a mapping")
    missing_keys = [key for key in STATEMENT_KEYS if key not in statement]
    if missing_keys:
        _domain_error(statement, "facts entry statement is missing key(s): %s"
                      % ", ".join(missing_keys))
    extra_keys = sorted(set(statement) - set(STATEMENT_KEYS))
    if extra_keys:
        _domain_error(statement, "facts entry statement carries unexpected key(s): %s"
                      % ", ".join(extra_keys))

    classes = statement["structure_classes"]
    if not _is_text_list(classes) or len(classes) != CLASS_DOMAIN_SIZE:
        _domain_error(statement, "structure_classes must be a list of %d non-empty strings"
                      % CLASS_DOMAIN_SIZE)

    coordination = statement["coordination_cost"]
    if not isinstance(coordination, dict) or not _is_text_list(coordination.get("axis_domain")):
        _domain_error(statement, "coordination_cost must carry a text axis_domain list")
    margin = _parse_number(coordination.get("margin"))
    if margin is None or margin <= 0:
        _domain_error(statement, "coordination_cost margin must be a positive number")
    obligations = coordination.get("obligations")
    if not isinstance(obligations, list) or not obligations:
        _domain_error(statement, "coordination_cost obligations must be a non-empty list")
    obligation_tokens = []
    for row in obligations:
        if (not isinstance(row, dict) or not _is_text(row.get("token"))
                or not _is_text(row.get("evidence_form"))):
            _domain_error(statement,
                          "coordination_cost obligation rows must carry token and evidence_form")
        if row["token"] in obligation_tokens:
            _domain_error(statement, "coordination_cost obligation tokens must be unique")
        obligation_tokens.append(row["token"])

    ceiling = _parse_integer(statement["unit_count_ceiling"])
    if ceiling is None or ceiling < 2:
        _domain_error(statement, "unit_count_ceiling must be an integer of at least two")

    if not _is_text_list(statement["refusal_reasons"]) or not statement["refusal_reasons"]:
        _domain_error(statement, "refusal_reasons must be a non-empty list of non-empty strings")

    shape_codes = statement["shape_serial_codes"]
    if not isinstance(shape_codes, dict) or not shape_codes:
        _domain_error(statement, "shape_serial_codes must be a non-empty mapping")
    for key, value in shape_codes.items():
        if not _is_text(key) or not _is_text_list(value) or not value:
            _domain_error(statement,
                          "shape_serial_codes rows must map a shape key to a non-empty code list")

    block_decl = statement["structure_block"]
    if not isinstance(block_decl, dict):
        _domain_error(statement, "structure_block must be a mapping")
    location = block_decl.get("location")
    if not _is_text(location) or any(not part.strip() for part in location.split(".")):
        _domain_error(statement, "structure_block location must be a dotted path")
    block_fields = block_decl.get("fields")
    expected_block_fields = set(BLOCK_REQUIRED_FIELDS) | set(BLOCK_CONDITIONAL_FIELDS)
    if (not _is_text_list(block_fields) or len(block_fields) != len(expected_block_fields)
            or set(block_fields) != expected_block_fields):
        _domain_error(statement,
                      "structure_block fields must be the declared closed block field set")
    deciding_present = block_decl.get("deciding_shape_present_when")
    if deciding_present not in classes:
        _domain_error(statement,
                      "structure_block deciding_shape_present_when must be a declared class")
    supersession = block_decl.get("supersession")
    if not isinstance(supersession, dict):
        _domain_error(statement, "structure_block supersession must be a mapping")
    sup_fields = supersession.get("fields")
    if not _is_text_list(sup_fields) or len(sup_fields) != 2:
        _domain_error(statement,
                      "structure_block supersession fields must be two declared field names")
    if not _is_text_list(supersession.get("change_reasons")) or not supersession.get("change_reasons"):
        _domain_error(statement,
                      "structure_block supersession change_reasons must be a non-empty list")

    digest_decl = statement["digest"]
    if not isinstance(digest_decl, dict):
        _domain_error(statement, "digest must be a mapping")
    if digest_decl.get("algorithm") != DIGEST_ALGORITHM:
        _domain_error(statement, "digest algorithm is not the implemented protocol identifier")
    if digest_decl.get("canonicalization") != DIGEST_CANONICALIZATION:
        _domain_error(statement, "digest canonicalization is not the implemented protocol identifier")
    unit_fields = digest_decl.get("unit_fields")
    expected_unit_fields = set(UNIT_SCALAR_ROLES) | set(UNIT_LIST_ROLES)
    if (not _is_text_list(unit_fields) or len(unit_fields) != len(expected_unit_fields)
            or set(unit_fields) != expected_unit_fields):
        _domain_error(statement, "digest unit_fields must be the declared unit field set")

    degradation = statement["degradation_reasons"]
    if not _is_text_list(degradation) or len(degradation) < MIN_DEGRADATION_REASONS:
        _domain_error(statement,
                      "degradation_reasons must be a list of at least %d non-empty strings"
                      % MIN_DEGRADATION_REASONS)
    return statement


def _load_degraded_literal(repo, statement):
    if declaration_reader is None:
        raise InputError(_fallback_reason(statement, POS_FACTS_UNREADABLE),
                         "declaration reader helper is unavailable")
    try:
        fact = declaration_reader.load_fact(repo, LITERAL_FACT_SLUG)
    except declaration_reader.DeclarationError as error:
        raise InputError(_fallback_reason(statement, POS_FACTS_UNREADABLE),
                         "literal fact read failure: %s" % error)
    literal = None
    body = fact.get("body")
    if isinstance(body, dict):
        lit_statement = body.get("statement")
        if isinstance(lit_statement, dict):
            literal = lit_statement.get("not_evaluated_literal")
    if not _is_text(literal):
        raise InputError(_fallback_reason(statement, POS_FACTS_OUT_OF_DOMAIN),
                         "degradation literal is missing or not text")
    return literal


def canonical_digest(units, unit_fields):
    lines = []
    for unit in units:
        obj = {field: unit[field] for field in unit_fields}
        lines.append(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False))
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()


def _graph_problems(units):
    problems = []
    positions = {}
    for index, unit in enumerate(units):
        uid = unit["unit_id"]
        if uid in positions:
            problems.append("duplicate unit_id %s" % uid)
        else:
            positions[uid] = index
    for index, unit in enumerate(units):
        uid = unit["unit_id"]
        for dep in unit["depends_on"]:
            if dep not in positions:
                problems.append("unit %s depends_on unresolved id %s" % (uid, dep))
            elif positions[dep] >= index:
                problems.append(
                    "unit %s depends_on %s does not resolve to an earlier declaration position"
                    % (uid, dep))
    for index, unit in enumerate(units):
        for earlier in range(index):
            predecessor = units[earlier]
            declared = predecessor["unit_id"] in unit["depends_on"]
            consumed = bool(set(unit["inputs"]) & set(predecessor["output_paths"]))
            if declared and not consumed:
                problems.append(
                    "unit %s declares a dependency on %s without consuming its output_paths"
                    % (unit["unit_id"], predecessor["unit_id"]))
            elif consumed and not declared:
                problems.append(
                    "unit %s consumes %s output_paths without declaring the dependency"
                    % (unit["unit_id"], predecessor["unit_id"]))
    return problems


def judge(record_label, repo):
    statement = _load_statement(repo)
    degraded_literal = _load_degraded_literal(repo, statement)
    classes = statement["structure_classes"]
    shape_codes = statement["shape_serial_codes"]
    block_decl = statement["structure_block"]
    unit_fields = statement["digest"]["unit_fields"]
    degradation_reasons = statement["degradation_reasons"]
    axis_domain = statement["coordination_cost"]["axis_domain"]
    declared_margin = _parse_number(statement["coordination_cost"]["margin"])
    obligation_tokens = [row["token"] for row in statement["coordination_cost"]["obligations"]]
    refusal_reasons = statement["refusal_reasons"]
    ceiling = _parse_integer(statement["unit_count_ceiling"])
    location = block_decl["location"]
    location_parts = location.split(".")
    block_fields = block_decl["fields"]
    deciding_shape_class = block_decl["deciding_shape_present_when"]
    supersession_fields = block_decl["supersession"]["fields"]
    supersession_change_reasons = block_decl["supersession"]["change_reasons"]

    try:
        record_text = Path(record_label).read_text(encoding="utf-8")
    except FileNotFoundError:
        raise InputError(degradation_reasons[POS_RECORD_MISSING],
                         "record file not found: %s" % record_label)
    except (OSError, UnicodeDecodeError):
        raise InputError(degradation_reasons[POS_RECORD_UNREADABLE],
                         "record file unreadable: %s" % record_label)
    try:
        record = declaration_reader.parse_subset(record_text, record_label)
    except declaration_reader.DeclarationError as error:
        raise InputError(degradation_reasons[POS_RECORD_UNREADABLE],
                         "record unreadable: %s" % error)
    if not isinstance(record, dict):
        raise InputError(degradation_reasons[POS_RECORD_UNREADABLE],
                         "record is not a mapping")

    for key in RECORD_TRIPLE_KEYS:
        if key not in record or record.get(key) is None:
            raise InputError(degradation_reasons[POS_INPUT_MISSING],
                             "record top-level field missing: %s" % key)
    concurrency = {key: record.get(key) for key in RECORD_TRIPLE_KEYS}

    node = record
    for part in location_parts:
        if not isinstance(node, dict) or part not in node:
            raise InputError(degradation_reasons[POS_BLOCK_MISSING],
                             "structure block path missing at: %s" % part)
        node = node[part]
    if not isinstance(node, dict):
        raise InputError(degradation_reasons[POS_BLOCK_UNREADABLE],
                         "structure block at %s is not a mapping" % location)
    block = node

    allowed_fields = set(block_fields)
    extras = sorted(key for key in block if key not in allowed_fields)
    if extras:
        raise InputError(degradation_reasons[POS_BLOCK_FIELD_UNEXPECTED],
                         "unexpected structure block field(s): %s" % ", ".join(extras))
    for field in BLOCK_REQUIRED_FIELDS:
        if field not in block:
            raise InputError(degradation_reasons[POS_INPUT_MISSING],
                             "required structure block field missing: %s" % field)

    cls = block.get("class")
    if not _is_text(cls):
        raise InputError(degradation_reasons[POS_INPUT_MISSING],
                         "structure block class is missing or not text")
    if cls not in classes and cls != degraded_literal:
        raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                         "structure block class is outside the declared domain: %s" % cls)
    is_degraded = cls == degraded_literal

    if cls == deciding_shape_class:
        if "deciding_shape" not in block:
            raise InputError(degradation_reasons[POS_INPUT_MISSING],
                             "deciding_shape is required for this structure class")
        deciding_shape = block.get("deciding_shape")
        if not isinstance(deciding_shape, str) or deciding_shape not in shape_codes:
            raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                             "deciding_shape is not a declared shape key")
    else:
        if "deciding_shape" in block:
            raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                             "deciding_shape is not allowed for this structure class")
        deciding_shape = None

    if is_degraded:
        if "degradation_reason" not in block:
            raise InputError(degradation_reasons[POS_INPUT_MISSING],
                             "degradation_reason is required for the degraded class")
        degradation_reason = block.get("degradation_reason")
        if not isinstance(degradation_reason, str) or degradation_reason not in degradation_reasons:
            raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                             "degradation_reason is outside the declared domain")
    else:
        if "degradation_reason" in block:
            raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                             "degradation_reason is not allowed for a non-degraded class")

    units_raw = block.get("units")
    if not isinstance(units_raw, list):
        raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                         "structure block units must be a list")
    expected_unit_fields = set(unit_fields)
    units = []
    for index, unit in enumerate(units_raw):
        if not isinstance(unit, dict):
            raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                             "unit %d is not a mapping" % index)
        missing = [field for field in unit_fields if field not in unit]
        if missing:
            raise InputError(degradation_reasons[POS_INPUT_MISSING],
                             "unit %d is missing field(s): %s" % (index, ", ".join(missing)))
        unexpected = sorted(key for key in unit if key not in expected_unit_fields)
        if unexpected:
            raise InputError(degradation_reasons[POS_BLOCK_FIELD_UNEXPECTED],
                             "unit %d carries unexpected field(s): %s"
                             % (index, ", ".join(unexpected)))
        for field in unit_fields:
            value = unit[field]
            if field in UNIT_SCALAR_ROLES:
                if not _is_text(value):
                    raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                                     "unit %d field %s must be a non-empty string" % (index, field))
            elif field in UNIT_LIST_ROLES:
                if not _is_text_list(value):
                    raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                                     "unit %d field %s must be a list of non-empty strings"
                                     % (index, field))
            else:
                raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                                 "unit %d field %s has no declared role" % (index, field))
        units.append(unit)

    recorded_digest = block.get("graph_digest")
    if not _is_text(recorded_digest):
        raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                         "graph_digest must be a non-empty string")

    if "supersession" in block:
        raw_supersession = block.get("supersession")
        if not isinstance(raw_supersession, dict):
            raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                             "supersession must be a mapping")
        sup_extra = sorted(key for key in raw_supersession if key not in supersession_fields)
        if sup_extra:
            raise InputError(degradation_reasons[POS_BLOCK_FIELD_UNEXPECTED],
                             "unexpected supersession field(s): %s" % ", ".join(sup_extra))
        sup_missing = [field for field in supersession_fields if field not in raw_supersession]
        if sup_missing:
            raise InputError(degradation_reasons[POS_INPUT_MISSING],
                             "supersession is missing field(s): %s" % ", ".join(sup_missing))

    rationale_raw = block.get("degree_rationale")
    if not isinstance(rationale_raw, list):
        raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                         "degree_rationale must be a list")
    rationale = []
    rationale_field_set = set(DEGREE_ROW_FIELDS)
    for index, row in enumerate(rationale_raw):
        if not isinstance(row, dict):
            raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                             "degree_rationale row %d is not a mapping" % index)
        unexpected = sorted(key for key in row if key not in rationale_field_set)
        if unexpected:
            raise InputError(degradation_reasons[POS_BLOCK_FIELD_UNEXPECTED],
                             "degree_rationale row %d carries unexpected field(s): %s"
                             % (index, ", ".join(unexpected)))
        if not _is_text(row.get("unit_id")):
            raise InputError(degradation_reasons[POS_INPUT_MISSING],
                             "degree_rationale row %d is missing a non-empty unit_id" % index)
        rationale.append(row)

    refusals_raw = block.get("refusals")
    if not isinstance(refusals_raw, list):
        raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                         "refusals must be a list")
    refusals = []
    refusal_field_set = set(REFUSAL_ROW_FIELDS)
    for index, row in enumerate(refusals_raw):
        if not isinstance(row, dict):
            raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                             "refusals row %d is not a mapping" % index)
        unexpected = sorted(key for key in row if key not in refusal_field_set)
        if unexpected:
            raise InputError(degradation_reasons[POS_BLOCK_FIELD_UNEXPECTED],
                             "refusals row %d carries unexpected field(s): %s"
                             % (index, ", ".join(unexpected)))
        refusals.append(row)

    top_level_unit_ids = None
    if "units" in record:
        raw_top_units = record.get("units")
        if not isinstance(raw_top_units, list):
            raise InputError(degradation_reasons[POS_INPUT_OUT_OF_DOMAIN],
                             "record top-level units must be a list")
        top_level_unit_ids = []
        for index, entry in enumerate(raw_top_units):
            if not isinstance(entry, dict) or not _is_text(entry.get("unit_id")):
                raise InputError(degradation_reasons[POS_INPUT_MISSING],
                                 "record top-level units entry %d lacks a non-empty unit_id"
                                 % index)
            top_level_unit_ids.append(entry["unit_id"])

    rationale_count = len(rationale)
    refusals_count = len(refusals)

    issues = {}

    def note(code, detail):
        bucket = issues.setdefault(code, [])
        if detail not in bucket:
            bucket.append(detail)

    class_evidence_raw = block.get("class_evidence")
    class_evidence = class_evidence_raw if isinstance(class_evidence_raw, str) else None
    if not is_degraded and not _is_text(class_evidence_raw):
        note(FINDING_CLASS_EVIDENCE,
             "non-degraded reading lacks a non-blank class_evidence line")

    unit_count = len(units)

    valid_rationale_units = set()
    for index, row in enumerate(rationale):
        if any(key in row for key in DEGREE_AXIS_KEYS):
            axis_value = row.get("axis")
            margin_value = _parse_number(row.get("margin"))
            valid = (
                isinstance(axis_value, str) and axis_value in axis_domain
                and _is_text(row.get("comparison_basis"))
                and margin_value is not None
                and abs(margin_value - declared_margin) < MARGIN_TOLERANCE
            )
        else:
            obligation_value = row.get("obligation")
            valid = (
                isinstance(obligation_value, str) and obligation_value in obligation_tokens
                and _is_text(row.get("evidence"))
            )
        if valid:
            valid_rationale_units.add(row["unit_id"])
        else:
            note(FINDING_DEGREE,
                 "degree_rationale row %d does not satisfy the declared axis or obligation form"
                 % index)
    if not is_degraded:
        for unit in units:
            if unit["unit_id"] not in valid_rationale_units:
                note(FINDING_DEGREE,
                     "admitted unit %s has no valid degree_rationale row" % unit["unit_id"])

    declared_refusals = set(refusal_reasons)
    for index, row in enumerate(refusals):
        candidate_id = row.get("candidate_id")
        reason = row.get("reason")
        evidence = row.get("evidence")
        evidence_ok = _is_text(evidence) or _is_nonempty_text_list(evidence)
        if not (_is_text(candidate_id)
                and isinstance(reason, str) and reason in declared_refusals
                and evidence_ok):
            note(FINDING_REFUSAL,
                 "refusals row %d must carry a non-empty candidate_id, a declared reason "
                 "and non-empty evidence" % index)

    if unit_count > ceiling:
        note(FINDING_CEILING,
             "%d admitted units exceed the declared unit_count_ceiling %d"
             % (unit_count, ceiling))

    if top_level_unit_ids is not None:
        block_unit_ids = {unit["unit_id"] for unit in units}
        for uid in top_level_unit_ids:
            if uid not in block_unit_ids:
                note(FINDING_UNIT_SET,
                     "record top-level unit id %s is outside the structure block unit set" % uid)

    if "supersession" in block:
        raw_supersession = block.get("supersession")
        digest_field = supersession_fields[SUPERSESSION_DIGEST_POSITION]
        change_field = supersession_fields[SUPERSESSION_CHANGE_REASON_POSITION]
        digest_value = raw_supersession.get(digest_field)
        change_value = raw_supersession.get(change_field)
        if not (isinstance(digest_value, str)
                and re.fullmatch(r"[0-9a-f]{64}", digest_value)):
            note(FINDING_SUPERSESSION,
                 "supersession %s must be a lowercase 64-hex sha256 digest" % digest_field)
        if not (isinstance(change_value, str)
                and change_value in supersession_change_reasons):
            note(FINDING_SUPERSESSION,
                 "supersession %s is outside the declared change_reasons" % change_field)

    graph_problems = _graph_problems(units)
    for problem in graph_problems:
        note(FINDING_GRAPH, problem)

    recomputed_digest = canonical_digest(units, unit_fields)
    digest_match = recorded_digest == recomputed_digest
    if not digest_match and not graph_problems:
        note(FINDING_DIGEST_MISMATCH,
             "recorded graph_digest %s does not match the canonical recomputation %s"
             % (recorded_digest, recomputed_digest))

    shape_problems = []
    if is_degraded:
        if unit_count != 1:
            shape_problems.append(
                "degraded reading must declare exactly one unit, found %d" % unit_count)
    elif cls == classes[CLASS_NON_DECOMPOSABLE_ROLE]:
        if unit_count != 1:
            shape_problems.append(
                "class %s must declare exactly one unit, found %d" % (cls, unit_count))
        allowed_codes = shape_codes.get(deciding_shape, []) if isinstance(deciding_shape, str) else []
        effective_reason = concurrency.get("effective_reason")
        if not isinstance(effective_reason, str) or effective_reason not in allowed_codes:
            shape_problems.append(
                "recorded effective_reason %r is not a member of the mapped serial code row for "
                "shape %s" % (effective_reason, deciding_shape))
        if not (isinstance(class_evidence, str) and isinstance(deciding_shape, str)
                and deciding_shape in class_evidence):
            shape_problems.append("class_evidence must name the deciding_shape %s" % deciding_shape)
    elif cls == classes[CLASS_MULTI_UNIT_ROLE]:
        if unit_count < 2:
            shape_problems.append(
                "class %s must declare at least two units, found %d" % (cls, unit_count))
    else:
        if unit_count != 1:
            shape_problems.append(
                "class %s must declare exactly one unit, found %d" % (cls, unit_count))
    for problem in shape_problems:
        note(FINDING_CLASS_SHAPE, problem)

    findings = [{"code": code, "detail": "; ".join(parts)} for code, parts in issues.items()]
    decision = "fail" if findings else "pass"
    return {
        "record": record_label,
        "decision": decision,
        "reason": None,
        "findings": findings,
        "class": cls,
        "class_evidence": class_evidence,
        "units": unit_count,
        "graph_digest": {
            "recorded": recorded_digest,
            "recomputed": recomputed_digest,
            "match": digest_match,
        },
        "concurrency": concurrency,
        "degree": {"rationale": rationale_count, "refusals": refusals_count},
    }


def _input_error_reading(record_label, reason, detail):
    return {
        "record": record_label,
        "decision": "input-error",
        "reason": reason,
        "findings": [{"code": FINDING_INPUT_ERROR, "detail": detail}],
        "class": None,
        "class_evidence": None,
        "units": 0,
        "graph_digest": None,
        "concurrency": {"requested": None, "effective": None, "effective_reason": None},
        "degree": {"rationale": 0, "refusals": 0},
    }


def _render_value(value):
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def render_human(reading):
    lines = [
        "record: %s" % _render_value(reading["record"]),
        "decision: %s" % _render_value(reading["decision"]),
        "reason: %s" % _render_value(reading["reason"]),
        "class: %s" % _render_value(reading["class"]),
        "class_evidence: %s" % _render_value(reading["class_evidence"]),
        "units: %s" % _render_value(reading["units"]),
    ]
    graph = reading["graph_digest"]
    if isinstance(graph, dict):
        lines.append("graph_digest: %s" % _render_value(graph.get("recorded")))
        lines.append("graph_digest_recomputed: %s" % _render_value(graph.get("recomputed")))
        lines.append("graph_digest_match: %s" % _render_value(graph.get("match")))
    else:
        lines.append("graph_digest: null")
        lines.append("graph_digest_recomputed: null")
        lines.append("graph_digest_match: null")
    concurrency = reading["concurrency"]
    lines.append("requested: %s" % _render_value(concurrency.get("requested")))
    lines.append("effective: %s" % _render_value(concurrency.get("effective")))
    lines.append("effective_reason: %s" % _render_value(concurrency.get("effective_reason")))
    degree = reading["degree"]
    lines.append("degree_rationale: %s" % _render_value(degree.get("rationale")))
    lines.append("refusals: %s" % _render_value(degree.get("refusals")))
    lines.append("findings: %s" % len(reading["findings"]))
    for finding in reading["findings"]:
        lines.append("finding: %s | %s" % (finding["code"], finding["detail"]))
    return "\n".join(lines)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="structure-review-check.py",
        description=(
            "Read-only deterministic judgement of the structure block inside one "
            "concurrency reading record."
        ),
    )
    _sig_configure(
        parser,
        effects="none; reads the record and the declared facts; writes nothing (stdout and stderr only)",
        codes="0 judgement passed; 1 a documented check failed; 2 an input error",
    )
    if _VersionAction is not None:
        parser.add_argument("--version", action=_VersionAction)
    parser.add_argument("--record", required=True, help="the reading record to judge")
    parser.add_argument("--repo", default=None,
                        help="repository root whose declaration layer is read "
                             "(default: resolved from this script's own location)")
    parser.add_argument("--json", action="store_true",
                        help="render the machine face; the default is the human face")
    return parser


def main():
    _sig_guard(declared=("--record", "--repo", "--json"))
    parser = build_parser()
    args = parser.parse_args(sys.argv[1:])
    record_label = args.record
    if args.repo:
        repo = args.repo
    elif declaration_reader is not None:
        repo = declaration_reader.find_repo()
    else:
        repo = str(Path(__file__).resolve().parents[2])
    try:
        reading = judge(record_label, repo)
    except InputError as error:
        reading = _input_error_reading(record_label, error.reason, error.detail)
    if args.json:
        sys.stdout.write(json.dumps(reading, indent=2, sort_keys=True, ensure_ascii=False) + "\n")
    else:
        sys.stdout.write(render_human(reading) + "\n")
    if reading["decision"] == "input-error":
        sys.stderr.write("error: %s\n" % reading["findings"][0]["detail"])
        return 2
    return 0 if reading["decision"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
