#!/usr/bin/env python3
"""MIEB assessment engine — deterministic, read-only evaluation of bounded over-delivery.

Reads two transient context projections, a candidate delta array and the one declared
facts entry under `.specify/shared/declarations/facts/`, emits a closed-schema reading, and writes
nothing. All machine-read value domains and closed token sets are read from the facts
entry through `declaration_reader.load_fact`; the source carries no copy of them besides
the two-line fail-closed vocabulary block below. CLI surfaces (`-h`, `--help`,
`--version`, undeclared-option refusal) answer before any document read.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_ENGINE_DIR = str(Path(__file__).resolve().parent)
if _ENGINE_DIR not in sys.path:
    sys.path.insert(0, _ENGINE_DIR)

import declaration_reader
import script_interface_cli

# The one fail-closed vocabulary block: consulted only when the facts entry itself is
# missing, unreadable, incomplete or out of domain and cannot supply the reason set.
FALLBACK_STATE = "not_evaluated"
FALLBACK_FACTS_REASONS = ("facts-missing", "facts-unreadable", "facts-incomplete", "facts-invalid")

facts_missing, facts_unreadable, facts_incomplete, facts_invalid = FALLBACK_FACTS_REASONS

DEGREE_METRIC = "grounding-gap-keys"
NO_OVER_DELIVERY_SENTENCE = "no over-delivery: no grounding evidence"
SIDE_EFFECT_SENTENCE = (
    "none; reads the three input documents, the facts entry and evidence paths only; "
    "writes nothing"
)

READING_FIELDS = (
    "evaluation_state",
    "verdict",
    "degree",
    "reason",
    "grounding_evidence",
    "candidates",
    "disclosure",
)
CANDIDATE_FIELDS = (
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
)
APPLIED_FIELDS = (
    "candidate",
    "category",
    "element",
    "change",
    "evidence",
    "bound_index",
    "bearing",
)
DISCLOSURE_FIELDS = ("applied_deltas", "no_over_delivery")

TOP_KEYS = ("fact", "kind", "statement", "consumers", "former_carriers")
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
CANDIDATE_KEYS = ("id", "category", "class", "element", "change", "evidence", "bearing")
CANDIDATE_TEXT_KEYS = ("id", "category", "class", "element", "change", "bearing")

DECLARED_OPTIONS = (
    "--user-projection",
    "--agent-projection",
    "--candidates",
    "--repo",
    "--json",
    "--version",
    "-h",
    "--help",
)
VALUE_OPTIONS = ("--user-projection", "--agent-projection", "--candidates", "--repo")


class _Defect(Exception):
    def __init__(self, reason):
        super().__init__("declaration or input defect")
        self.reason = reason


def _degraded_reading(reason):
    return {
        "evaluation_state": FALLBACK_STATE,
        "verdict": None,
        "degree": None,
        "reason": reason,
        "grounding_evidence": [],
        "candidates": [],
        "disclosure": {"applied_deltas": [], "no_over_delivery": None},
    }


def _parse_int(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str):
        text = value.strip()
        if text.isdigit():
            return int(text)
    return None


def _string_list(value):
    if not isinstance(value, list) or not value:
        raise _Defect(facts_incomplete)
    for member in value:
        if not isinstance(member, str) or not member.strip():
            raise _Defect(facts_incomplete)
    if len(set(value)) != len(value):
        raise _Defect(facts_invalid)
    return list(value)


def _load_statement(repo):
    try:
        fact = declaration_reader.load_fact(str(repo), "mieb-activation")
    except declaration_reader.DeclarationError as err:
        if (
            getattr(err, "degraded", False)
            or getattr(err, "template", None) == declaration_reader.ABSENT_FINDING
        ):
            raise _Defect(facts_missing)
        raise _Defect(facts_unreadable)
    except (OSError, UnicodeDecodeError):
        raise _Defect(facts_unreadable)
    body = fact.get("body") if isinstance(fact, dict) else None
    if not isinstance(body, dict):
        raise _Defect(facts_incomplete)
    for key in TOP_KEYS:
        if key not in body or body[key] is None:
            raise _Defect(facts_incomplete)
    if not isinstance(body["statement"], dict):
        raise _Defect(facts_incomplete)
    if str(body["fact"]).strip() != "mieb-activation":
        raise _Defect(facts_invalid)
    if str(body["kind"]).strip() != "mapping":
        raise _Defect(facts_invalid)
    extra_top = set(body) - set(TOP_KEYS) - {"note"}
    if extra_top:
        raise _Defect(facts_invalid)
    statement = body["statement"]
    if not statement:
        raise _Defect(facts_incomplete)
    for key in STATEMENT_KEYS:
        if key not in statement or statement[key] is None:
            raise _Defect(facts_incomplete)
    if set(statement) - set(STATEMENT_KEYS):
        raise _Defect(facts_invalid)
    return _validate_statement(statement)


def _validate_statement(statement):
    verdicts = _string_list(statement["verdicts"])
    try:
        v_off, v_small, v_bounded = verdicts
    except ValueError:
        raise _Defect(facts_invalid)

    allowance = statement["category_allowance"]
    if not isinstance(allowance, dict) or not allowance:
        raise _Defect(facts_incomplete)
    if list(allowance.keys()) != list(verdicts):
        raise _Defect(facts_invalid)
    universe = []
    for verdict in verdicts:
        members = allowance[verdict]
        if not isinstance(members, list):
            raise _Defect(facts_incomplete)
        for member in members:
            if not isinstance(member, str) or not member.strip():
                raise _Defect(facts_incomplete)
        if len(set(members)) != len(members):
            raise _Defect(facts_invalid)
        for member in members:
            if member not in universe:
                universe.append(member)
    if not universe:
        raise _Defect(facts_invalid)
    if list(allowance[v_off]):
        raise _Defect(facts_invalid)
    if set(allowance[v_bounded]) != set(universe):
        raise _Defect(facts_invalid)
    if len(allowance[v_bounded]) != len(universe):
        raise _Defect(facts_invalid)
    if not allowance[v_small] or not set(allowance[v_small]) <= set(universe):
        raise _Defect(facts_invalid)

    states = _string_list(statement["evaluation_states"])
    if len(states) != 2 or FALLBACK_STATE not in states:
        raise _Defect(facts_invalid)
    evaluated_tokens = [state for state in states if state != FALLBACK_STATE]
    if len(evaluated_tokens) != 1:
        raise _Defect(facts_invalid)
    evaluated_state = evaluated_tokens[0]

    degree = statement["degree"]
    if not isinstance(degree, dict):
        raise _Defect(facts_incomplete)
    if "metric" not in degree or "bounded_max_at" not in degree:
        raise _Defect(facts_incomplete)
    if set(degree) != {"metric", "bounded_max_at"}:
        raise _Defect(facts_invalid)
    if str(degree["metric"]).strip() != DEGREE_METRIC:
        raise _Defect(facts_invalid)
    threshold = _parse_int(degree["bounded_max_at"])
    if threshold is None or threshold < 2:
        raise _Defect(facts_invalid)

    small_step = statement["small_step"]
    if not isinstance(small_step, dict) or "per_run_cap" not in small_step:
        raise _Defect(facts_incomplete)
    if set(small_step) != {"per_run_cap"}:
        raise _Defect(facts_invalid)
    cap = _parse_int(small_step["per_run_cap"])
    if cap is None or cap < 1:
        raise _Defect(facts_invalid)

    projection = statement["projection"]
    if not isinstance(projection, dict):
        raise _Defect(facts_incomplete)
    for key in ("fields", "item_fields", "item_states"):
        if key not in projection:
            raise _Defect(facts_incomplete)
    if set(projection) != {"fields", "item_fields", "item_states"}:
        raise _Defect(facts_invalid)
    fields = _string_list(projection["fields"])
    item_fields = _string_list(projection["item_fields"])
    item_states = _string_list(projection["item_states"])
    try:
        items_field, explicit_field = fields
    except ValueError:
        raise _Defect(facts_invalid)
    try:
        key_field, source_field, state_field = item_fields
    except ValueError:
        raise _Defect(facts_invalid)
    try:
        observed_state, missing_state, unreadable_state = item_states
    except ValueError:
        raise _Defect(facts_invalid)
    del missing_state, unreadable_state

    classes = _string_list(statement["candidate_classes"])
    try:
        correction_class, decision_class = classes
    except ValueError:
        raise _Defect(facts_invalid)
    del correction_class

    dispositions = _string_list(statement["dispositions"])
    try:
        accept_label, reject_label = dispositions
    except ValueError:
        raise _Defect(facts_invalid)

    reading_reasons = _string_list(statement["reading_reasons"])
    try:
        no_grounding_reason, grounding_reason = reading_reasons
    except ValueError:
        raise _Defect(facts_invalid)

    rejection_reasons = _string_list(statement["rejection_reasons"])
    if len(rejection_reasons) != 8:
        raise _Defect(facts_invalid)
    try:
        (
            r_decision,
            r_outside,
            r_scope,
            r_explicit,
            r_duplicate,
            r_evidence,
            r_allowance,
            r_bound,
        ) = rejection_reasons
    except ValueError:
        raise _Defect(facts_invalid)

    not_evaluated_reasons = _string_list(statement["not_evaluated_reasons"])
    if len(not_evaluated_reasons) != 13:
        raise _Defect(facts_invalid)

    return {
        "verdict_tokens": (v_off, v_small, v_bounded),
        "evaluated_label": evaluated_state,
        "allowance_map": allowance,
        "universe_tokens": universe,
        "threshold_value": threshold,
        "cap_value": cap,
        "items_key": items_field,
        "explicit_key": explicit_field,
        "item_key_field": key_field,
        "item_source_field": source_field,
        "item_state_field": state_field,
        "item_state_tokens": item_states,
        "observed_label": observed_state,
        "class_tokens": classes,
        "decision_class": decision_class,
        "accept_label": accept_label,
        "reject_label": reject_label,
        "evidence_rejection": r_evidence,
        "reading_token_list": (no_grounding_reason, grounding_reason),
        "rejection_token_list": (
            r_decision,
            r_outside,
            r_scope,
            r_explicit,
            r_duplicate,
            r_evidence,
            r_allowance,
            r_bound,
        ),
        "not_evaluated_token_list": not_evaluated_reasons,
    }


def _read_json(path, missing_reason, unreadable_reason):
    target = Path(path)
    try:
        text = target.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise _Defect(missing_reason)
    except (OSError, UnicodeDecodeError):
        raise _Defect(unreadable_reason)
    try:
        return json.loads(text)
    except ValueError:
        raise _Defect(unreadable_reason)


def _validate_items(value, ctx, incomplete_reason):
    if not isinstance(value, list):
        raise _Defect(incomplete_reason)
    key_field = ctx["item_key_field"]
    source_field = ctx["item_source_field"]
    state_field = ctx["item_state_field"]
    states = ctx["item_state_tokens"]
    fields = (key_field, source_field, state_field)
    for item in value:
        if not isinstance(item, dict):
            raise _Defect(incomplete_reason)
        for field in fields:
            if field not in item:
                raise _Defect(incomplete_reason)
        if not isinstance(item[key_field], str) or not item[key_field].strip():
            raise _Defect(incomplete_reason)
        if not isinstance(item[source_field], str) or not item[source_field].strip():
            raise _Defect(incomplete_reason)
        state = item[state_field]
        if not isinstance(state, str) or state not in states:
            raise _Defect(incomplete_reason)


def _validate_user(doc, ctx, incomplete_reason):
    if not isinstance(doc, dict):
        raise _Defect(incomplete_reason)
    items_field = ctx["items_key"]
    explicit_field = ctx["explicit_key"]
    if items_field not in doc or explicit_field not in doc:
        raise _Defect(incomplete_reason)
    _validate_items(doc[items_field], ctx, incomplete_reason)
    explicit = doc[explicit_field]
    if not isinstance(explicit, list):
        raise _Defect(incomplete_reason)
    for element in explicit:
        if not isinstance(element, str) or not element.strip():
            raise _Defect(incomplete_reason)
    return doc


def _validate_agent(doc, ctx, incomplete_reason):
    if not isinstance(doc, dict):
        raise _Defect(incomplete_reason)
    items_field = ctx["items_key"]
    if items_field not in doc:
        raise _Defect(incomplete_reason)
    _validate_items(doc[items_field], ctx, incomplete_reason)
    return doc


def _validate_candidates(doc, ctx, incomplete_reason):
    if not isinstance(doc, list):
        raise _Defect(incomplete_reason)
    seen = set()
    classes = ctx["class_tokens"]
    for candidate in doc:
        if not isinstance(candidate, dict):
            raise _Defect(incomplete_reason)
        for key in CANDIDATE_KEYS:
            if key not in candidate:
                raise _Defect(incomplete_reason)
        for key in CANDIDATE_TEXT_KEYS:
            value = candidate[key]
            if not isinstance(value, str) or not value.strip():
                raise _Defect(incomplete_reason)
        evidence = candidate["evidence"]
        if not isinstance(evidence, list):
            raise _Defect(incomplete_reason)
        for pointer in evidence:
            if not isinstance(pointer, str):
                raise _Defect(incomplete_reason)
        identifier = candidate["id"]
        if identifier in seen:
            raise _Defect(incomplete_reason)
        seen.add(identifier)
        if candidate["class"] not in classes:
            raise _Defect(incomplete_reason)
    return doc


def _resolvable(root, pointer):
    if not isinstance(pointer, str) or not pointer.strip():
        return False
    if Path(pointer).is_absolute():
        return False
    candidate = Path(root) / pointer
    try:
        if not candidate.is_file():
            return False
        resolved = candidate.resolve(strict=True)
        root_resolved = Path(root).resolve()
        if root_resolved != resolved and root_resolved not in resolved.parents:
            return False
        with open(resolved, "rb") as handle:
            handle.read(1)
    except OSError:
        return False
    return True


def _degree(root, agent_items, ctx):
    key_field = ctx["item_key_field"]
    source_field = ctx["item_source_field"]
    state_field = ctx["item_state_field"]
    observed = ctx["observed_label"]
    keys = set()
    for item in agent_items:
        if item[state_field] != observed:
            continue
        if not _resolvable(root, item[source_field]):
            continue
        keys.add(item[key_field])
    return len(keys)


def _retained_evidence(root, pointers):
    kept = set()
    for pointer in pointers:
        if _resolvable(root, pointer):
            kept.add(pointer)
    return sorted(kept)


def _evaluate_candidates(root, candidates, user_doc, verdict, ctx):
    key_field = ctx["item_key_field"]
    user_keys = {item[key_field] for item in user_doc[ctx["items_key"]]}
    explicit_keys = set(user_doc[ctx["explicit_key"]])
    universe = set(ctx["universe_tokens"])
    allowance = ctx["allowance_map"][verdict]
    decision_class = ctx["decision_class"]
    accept_label = ctx["accept_label"]
    reject_label = ctx["reject_label"]
    cap = ctx["cap_value"]
    (
        r_decision,
        r_outside,
        r_scope,
        r_explicit,
        r_duplicate,
        r_evidence,
        r_allowance,
        r_bound,
    ) = ctx["rejection_token_list"]
    occupied = set()
    rows = []
    accepted_rows = []
    accepted_count = 0
    for candidate in candidates:
        retained = _retained_evidence(root, candidate["evidence"])
        reason = None
        if candidate["class"] == decision_class:
            reason = r_decision
        elif candidate["category"] not in universe:
            reason = r_outside
        elif candidate["element"] not in user_keys:
            reason = r_scope
        elif candidate["element"] in explicit_keys:
            reason = r_explicit
        elif candidate["element"] in occupied:
            reason = r_duplicate
        elif not retained:
            reason = r_evidence
        elif candidate["category"] not in allowance:
            reason = r_allowance
        elif accepted_count >= cap:
            reason = r_bound
        if reason is None:
            disposition = accept_label
            accepted_count += 1
            bound_index = accepted_count
            occupied.add(candidate["element"])
        else:
            disposition = reject_label
            bound_index = None
        row = {
            "candidate": candidate["id"],
            "disposition": disposition,
            "reason": reason,
            "category": candidate["category"],
            "class": candidate["class"],
            "element": candidate["element"],
            "change": candidate["change"],
            "evidence": retained,
            "bound_index": bound_index,
            "bearing": candidate["bearing"],
        }
        rows.append(row)
        if bound_index is not None:
            accepted_rows.append(row)
    return rows, accepted_rows


def _assess(repo, user_path, agent_path, candidates_path):
    try:
        ctx = _load_statement(repo)
    except _Defect as defect:
        return _degraded_reading(defect.reason)

    reasons = ctx["not_evaluated_token_list"]
    user_missing = reasons[4]
    user_unreadable = reasons[5]
    user_incomplete = reasons[6]
    agent_missing = reasons[7]
    agent_unreadable = reasons[8]
    agent_incomplete = reasons[9]
    candidate_missing = reasons[10]
    candidate_unreadable = reasons[11]
    candidate_incomplete = reasons[12]

    try:
        user_doc = _read_json(user_path, user_missing, user_unreadable)
        _validate_user(user_doc, ctx, user_incomplete)
    except _Defect as defect:
        return _degraded_reading(defect.reason)

    try:
        agent_doc = _read_json(agent_path, agent_missing, agent_unreadable)
        _validate_agent(agent_doc, ctx, agent_incomplete)
    except _Defect as defect:
        return _degraded_reading(defect.reason)

    try:
        candidate_doc = _read_json(candidates_path, candidate_missing, candidate_unreadable)
        _validate_candidates(candidate_doc, ctx, candidate_incomplete)
    except _Defect as defect:
        return _degraded_reading(defect.reason)

    degree = _degree(repo, agent_doc[ctx["items_key"]], ctx)
    threshold = ctx["threshold_value"]
    v_off, v_small, v_bounded = ctx["verdict_tokens"]
    no_grounding_reason, grounding_reason = ctx["reading_token_list"]
    if degree == 0:
        verdict = v_off
        reason = no_grounding_reason
    elif degree < threshold:
        verdict = v_small
        reason = grounding_reason
    else:
        verdict = v_bounded
        reason = grounding_reason

    rows, accepted_rows = _evaluate_candidates(
        repo, candidate_doc, user_doc, verdict, ctx
    )
    applied = []
    grounding = set()
    for row in accepted_rows:
        grounding.update(row["evidence"])
        applied.append(
            {
                "candidate": row["candidate"],
                "category": row["category"],
                "element": row["element"],
                "change": row["change"],
                "evidence": list(row["evidence"]),
                "bound_index": row["bound_index"],
                "bearing": row["bearing"],
            }
        )
    applied.sort(key=lambda applied_row: applied_row["bound_index"])
    evidence_rejected = any(
        row["reason"] == ctx["evidence_rejection"] for row in rows
    )
    sentence = (
        NO_OVER_DELIVERY_SENTENCE
        if not applied and evidence_rejected
        else None
    )

    return {
        "evaluation_state": ctx["evaluated_label"],
        "verdict": verdict,
        "degree": degree,
        "reason": reason,
        "grounding_evidence": sorted(grounding),
        "candidates": rows,
        "disclosure": {"applied_deltas": applied, "no_over_delivery": sentence},
    }


def _field_order_problem(mapping, expected):
    if not isinstance(mapping, dict):
        return expected[0]
    for field in expected:
        if field not in mapping:
            return field
    for field in mapping:
        if field not in expected:
            return field
    for index, field in enumerate(expected):
        if list(mapping)[index] != field:
            return field
    return None


def _validate_reading(reading, repo):
    problem = _field_order_problem(reading, READING_FIELDS)
    if problem is not None:
        return problem
    disclosure = reading["disclosure"]
    problem = _field_order_problem(disclosure, DISCLOSURE_FIELDS)
    if problem is not None:
        return problem
    candidates = reading["candidates"]
    if not isinstance(candidates, list):
        return "candidates"
    for row in candidates:
        problem = _field_order_problem(row, CANDIDATE_FIELDS)
        if problem is not None:
            return problem
    applied = disclosure["applied_deltas"]
    if not isinstance(applied, list):
        return "applied_deltas"
    for row in applied:
        problem = _field_order_problem(row, APPLIED_FIELDS)
        if problem is not None:
            return problem
    state = reading["evaluation_state"]
    if not isinstance(state, str) or not state:
        return "evaluation_state"
    grounding = reading["grounding_evidence"]
    if not isinstance(grounding, list) or not all(
        isinstance(pointer, str) for pointer in grounding
    ):
        return "grounding_evidence"
    sentence = disclosure["no_over_delivery"]
    if sentence is not None and not isinstance(sentence, str):
        return "no_over_delivery"
    if state == FALLBACK_STATE:
        if reading["verdict"] is not None:
            return "verdict"
        if reading["degree"] is not None:
            return "degree"
        if grounding:
            return "grounding_evidence"
        if candidates:
            return "candidates"
        if applied:
            return "applied_deltas"
        if sentence is not None:
            return "no_over_delivery"
        if not isinstance(reading["reason"], str) or not reading["reason"]:
            return "reason"
        return None
    try:
        ctx = _load_statement(repo)
    except _Defect:
        return "evaluation_state"
    if state != ctx["evaluated_label"]:
        return "evaluation_state"
    verdicts = ctx["verdict_tokens"]
    threshold = ctx["threshold_value"]
    verdict = reading["verdict"]
    degree = reading["degree"]
    if not isinstance(verdict, str) or verdict not in verdicts:
        return "verdict"
    if isinstance(degree, bool) or not isinstance(degree, int) or degree < 0:
        return "degree"
    if degree == 0:
        if verdict != verdicts[0]:
            return "verdict"
    elif degree < threshold:
        if verdict != verdicts[1]:
            return "verdict"
    elif verdict != verdicts[2]:
        return "verdict"
    reason_tokens = ctx["reading_token_list"]
    if reading["reason"] not in reason_tokens:
        return "reason"
    expected_reason = reason_tokens[0] if degree == 0 else reason_tokens[1]
    if reading["reason"] != expected_reason:
        return "reason"
    accept_label = ctx["accept_label"]
    reject_label = ctx["reject_label"]
    rejection_tokens = set(ctx["rejection_token_list"])
    bound_counter = 0
    evidence_rejected = False
    for row in candidates:
        if row["disposition"] == accept_label:
            bound_counter += 1
            if row["reason"] is not None:
                return "reason"
            bound_index = row["bound_index"]
            if (
                isinstance(bound_index, bool)
                or not isinstance(bound_index, int)
                or bound_index != bound_counter
            ):
                return "bound_index"
        elif row["disposition"] == reject_label:
            if row["reason"] not in rejection_tokens:
                return "reason"
            if row["reason"] == ctx["evidence_rejection"]:
                evidence_rejected = True
            if row["bound_index"] is not None:
                return "bound_index"
        else:
            return "disposition"
        if not isinstance(row["evidence"], list) or not all(
            isinstance(pointer, str) for pointer in row["evidence"]
        ):
            return "evidence"
    if len(applied) != bound_counter:
        return "applied_deltas"
    for expected_index, row in enumerate(applied, start=1):
        bound_index = row["bound_index"]
        if (
            isinstance(bound_index, bool)
            or not isinstance(bound_index, int)
            or bound_index != expected_index
        ):
            return "bound_index"
        if not isinstance(row["evidence"], list) or not all(
            isinstance(pointer, str) for pointer in row["evidence"]
        ):
            return "evidence"
    if not applied and evidence_rejected:
        if sentence != NO_OVER_DELIVERY_SENTENCE:
            return "no_over_delivery"
    elif sentence is not None:
        return "no_over_delivery"
    return None


def _render_machine(reading):
    return json.dumps(reading, ensure_ascii=False, indent=2)


def _display(value):
    if value is None:
        return "null"
    if isinstance(value, list):
        return ", ".join(str(item) for item in value) if value else "-"
    return str(value)


def _render_human(reading):
    lines = []
    for field in READING_FIELDS:
        if field == "disclosure":
            continue
        if field == "candidates":
            lines.append("candidates: %d" % len(reading["candidates"]))
            continue
        lines.append("%s: %s" % (field, _display(reading[field])))
    for row in reading["candidates"]:
        parts = ["%s: %s" % (field, _display(row[field])) for field in CANDIDATE_FIELDS]
        lines.append(" | ".join(parts))
    disclosure = reading["disclosure"]
    lines.append("disclosure.applied_deltas: %d" % len(disclosure["applied_deltas"]))
    for row in disclosure["applied_deltas"]:
        parts = [
            "%s=%s" % (field, _display(row[field])) for field in APPLIED_FIELDS
        ]
        lines.append("applied_delta: " + " | ".join(parts))
    sentence = disclosure["no_over_delivery"]
    lines.append(
        "disclosure.no_over_delivery: %s" % ("-" if sentence is None else sentence)
    )
    return "\n".join(lines)


def _unknown_option(argv):
    expecting_value = False
    for token in argv:
        if expecting_value:
            expecting_value = False
            continue
        if token == "--":
            continue
        if token in DECLARED_OPTIONS:
            if token in VALUE_OPTIONS:
                expecting_value = True
            continue
        if token.startswith("--") and "=" in token:
            head = token.split("=", 1)[0]
            if head in VALUE_OPTIONS:
                continue
        if token.startswith("-") and token != "-":
            return token
    return None


def _build_parser():
    parser = argparse.ArgumentParser(
        prog="mieb-assessment.py",
        description="Assess bounded over-delivery activation from two context projections and candidate deltas.",
    )
    script_interface_cli.configure_parser(
        parser,
        effects=SIDE_EFFECT_SENTENCE,
        codes="0 completed evaluation; 1 unused; 2 degraded evaluation, out-of-schema reading refusal or usage error",
    )
    parser.add_argument(
        "--user-projection",
        required=True,
        help="path to the user-submitted context projection JSON document",
    )
    parser.add_argument(
        "--agent-projection",
        required=True,
        help="path to the agent-held context projection JSON document",
    )
    parser.add_argument(
        "--candidates",
        required=True,
        help="path to the candidate delta JSON array document",
    )
    parser.add_argument(
        "--json", action="store_true", help="render the machine-readable JSON face"
    )
    parser.add_argument(
        "--repo",
        default=None,
        help="repository root used for the declaration layer and evidence resolution",
    )
    parser.add_argument(
        "--version",
        action="store_true",
        help="print the script name and framework version, then exit",
    )
    return parser


def main(argv=None):
    args_list = list(sys.argv[1:] if argv is None else argv)
    unknown = _unknown_option(args_list)
    if unknown is not None:
        print("error: unrecognized option: %s" % unknown, file=sys.stderr)
        return 2
    if "--version" in args_list:
        print(script_interface_cli.version_text(Path(__file__).name))
        return 0
    parser = _build_parser()
    args = parser.parse_args(args_list)
    repo = Path(args.repo) if args.repo else declaration_reader.find_repo()
    reading = _assess(repo, args.user_projection, args.agent_projection, args.candidates)
    problem = _validate_reading(reading, repo)
    if problem is not None:
        print("error: incomplete reading: %s" % problem, file=sys.stderr)
        return 2
    if args.json:
        print(_render_machine(reading))
    else:
        print(_render_human(reading))
    if reading["evaluation_state"] == FALLBACK_STATE:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
