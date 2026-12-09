"""Contract tests: protocol-first channel selection with named fallback (US3 / T019).

Clause source: ``contracts/channel-selection.contract.md`` C-035 … C-044 / C-081 /
C-082 (plus the ``channel-owner.contract.md`` clauses they project: C-006 / C-007 /
C-008) and ``contracts/capability-probe.contract.md`` C-028.

What this pins
--------------
The channel-selection rule keeps a single owner (the owner page's closed projection,
C-006) and runs in the fixed two steps — the dispatch-declaration gate first, the
reading gate second. The reading domain is closed at three values with
``undetermined`` taking the conservative fallback that never blocks dispatch (C-007 /
C-028); every probe outcome carries one of the eight named reasons (C-008). The
complete eight-cell fixture matrix (four reading buckets × the two closed
``channel_preference`` values) decides cell by cell, with the per-cell reason rules of
``requirements.md`` SC-004 for the "supported but carrier shape inadmissible"
dimension (C-038). A fallback is a *named degradation*: channel identity, named
reason and capability-reading pointer land as additive fields on the existing
attempt / sidecar records and never surface as a failure (C-036); a
``channel = stdio`` record without a reason is a zero-tolerance shape (C-037). The
same guard reads the C-006 boundary in both directions — the in-matrix legal
``stdio + supported`` record (``channel_reason = declared-stdio-only``) MUST NOT be
flagged, while the out-of-matrix shape is counted at zero (analyze ``r3-wp03-F001``).
A ``supported`` reading whose protocol surface is unavailable at dispatch time is
disclosed by name, never silently re-judged (C-039). The four pre-existing dispatch
injections and the anti-nesting / permission-chain discipline stay physically present
on both channels (C-042 / C-043). Parent/child channel-identity disagreement produces
a named conflict row naming the field and both record paths, never a silent pick
(C-081), and a retry is a new label whose new attempt keeps the old attempt's records
in place without consuming the old reading as the current result (C-082).

Red-first (Constitution IV): authored before the dispatch face (T021) and the additive
field writers (T022 / T023) carry any channel text, so the dispatch-face and
additive-field legs fail on their own named assertions — never on an import or
collection error. The owner-page legs are green from US1 / US2.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER = ROOT / "shared" / "definitions" / "superagent-definitions.md"
SKILL = ROOT / "skills" / "internal" / "run-agent" / "SKILL.md"
PREFLIGHT = ROOT / "skills" / "internal" / "run-agent" / "references" / "dispatch-preflight.md"
DISPATCH = ROOT / "skills" / "internal" / "create-team" / "scripts" / "dispatch.sh"
STAGE_RUNNER = ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts" / "stage-runner.sh"
MATRIX = ROOT / "tests" / "fixtures" / "channel" / "selection-matrix.json"
RECORDS = ROOT / "tests" / "fixtures" / "channel" / "records"
PROBE_ADDENDUM = "## 派发前能力探测（附加段，独立判定）"

SECTION_HEADING = "## Communication Channel (通信通道)"

READINGS = ("supported", "unsupported", "undetermined")
CHANNEL_REASONS = (
    "declared-stdio-only",
    "capability-supported",
    "capability-unsupported",
    "capability-undetermined-conservative",
)
PROBE_REASONS = (
    "cli-not-found",
    "no-protocol-surface-declared",
    "transport-conflicts-completion-path",
    "envelope-requires-port",
    "admissible-carrier-declared",
    "envelope-unverifiable",
    "surface-unreadable",
    "surface-timeout",
)
PREFERENCES = ("auto", "stdio-only")
READING_BUCKETS = (
    "supported-admissible",
    "supported-inadmissible",
    "unsupported",
    "undetermined",
)
ADMISSIBLE_SHAPES = {"local-socket-protocol"}
SELECTION_FIELDS = (
    "channel",
    "channel_reason",
    "channel_preference",
    "capability_reading",
    "capability_reason",
    "capability_probe_ref",
)
REQUIRED_ATTEMPT_FIELDS = ("attempt_id", "parent_identity", "started_at")

EXPECTED_PROJECTION = (
    ("stdio-only", "any", "any", "stdio", "declared-stdio-only"),
    ("auto", "supported", "admissible", "protocol", "capability-supported"),
    ("auto", "supported", "inadmissible", "stdio", "capability-unsupported"),
    ("auto", "unsupported", "—", "stdio", "capability-unsupported"),
    ("auto", "undetermined", "—", "stdio", "capability-undetermined-conservative"),
)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _norm(text: str) -> str:
    return " ".join(text.split())


def _section(text: str, heading: str) -> str:
    lines = text.splitlines()
    level = len(heading) - len(heading.lstrip("#"))
    start = None
    for index, line in enumerate(lines):
        if line.strip() == heading:
            start = index + 1
            break
    assert start is not None, f"section {heading!r} not found"
    body = []
    for line in lines[start:]:
        if line.startswith("#"):
            head = len(line) - len(line.lstrip("#"))
            if head <= level:
                break
        body.append(line)
    return "\n".join(body)


def _owner_section() -> str:
    return _section(_read(OWNER), SECTION_HEADING)


def _skill() -> str:
    return _read(SKILL)


def _matrix() -> dict:
    return json.loads(_read(MATRIX))


# --------------------------------------------------------------------------- #
# The selection rule projection (C-006) — one mechanical form, used by both
# groups; the owner page and the fixture matrix are checked against it.
# --------------------------------------------------------------------------- #
def _decide(preference: str, reading: str, carrier_shape) -> tuple[str, str]:
    """The two-step rule: the declaration gate first, the reading gate second."""
    if preference == "stdio-only":
        return "stdio", "declared-stdio-only"
    assert preference == "auto", f"out-of-domain channel_preference: {preference}"
    if reading == "supported" and carrier_shape in ADMISSIBLE_SHAPES:
        return "protocol", "capability-supported"
    if reading == "supported":
        return "stdio", "capability-unsupported"
    if reading == "unsupported":
        return "stdio", "capability-unsupported"
    assert reading == "undetermined", f"out-of-domain capability reading: {reading}"
    return "stdio", "capability-undetermined-conservative"


def _persisted_record(cell: dict) -> dict:
    """The record a dispatch would land for one matrix cell.

    The "supported but carrier shape inadmissible" cell is a selection-layer fixture
    input: the probe layer degrades the reading per C-080, so the persisted record
    carries ``unsupported`` + the carrier-shape reason (T026 / SC-004 auto cell).
    """
    reading = cell["capability_reading"]
    reason = cell["capability_reason"]
    if cell["reading_bucket"] == "supported-inadmissible":
        reading = "unsupported"
    channel, channel_reason = _decide(
        cell["channel_preference"], cell["capability_reading"], cell.get("carrier_shape")
    )
    return {
        "channel": channel,
        "channel_reason": channel_reason,
        "channel_preference": cell["channel_preference"],
        "capability_reading": reading,
        "capability_reason": reason,
        "capability_probe_ref": f"{cell['id']}.channel-probe.json",
    }


def _silent_fallback_records(records) -> list[dict]:
    """Records shaped ``channel = stdio`` with a missing / empty ``channel_reason``."""
    return [
        record
        for record in records
        if record.get("channel") == "stdio"
        and not str(record.get("channel_reason") or "").strip()
    ]


def _out_of_matrix_records(records) -> list[dict]:
    """Records shaped ``stdio + supported + channel_reason != declared-stdio-only``."""
    return [
        record
        for record in records
        if record.get("channel") == "stdio"
        and record.get("capability_reading") == "supported"
        and record.get("channel_reason") != "declared-stdio-only"
    ]


def _persisted_channel_records() -> list[dict]:
    """Channel-bearing attempt records under the existing dispatch log directory."""
    logs = ROOT / ".specify" / "agents" / "execution" / "logs"
    gathered = []
    if logs.is_dir():
        for path in sorted(logs.glob("*.attempt")):
            try:
                payload = json.loads(_read(path))
            except (OSError, ValueError):
                continue
            if isinstance(payload, dict) and "channel" in payload:
                payload["path"] = path.as_posix()
                gathered.append(payload)
    return gathered


def _matrix_offenders(cells) -> list[str]:
    offenders = []
    for cell in cells:
        channel, reason = _decide(
            cell["channel_preference"],
            cell["capability_reading"],
            cell.get("carrier_shape"),
        )
        if (
            channel != cell.get("expected_channel")
            or reason != cell.get("expected_channel_reason")
            or not str(cell.get("expected_channel_reason") or "").strip()
        ):
            offenders.append(cell.get("id", "<unnamed>"))
    return offenders


def _projection_rows() -> tuple:
    """Parse the closed projection table out of the owner section (tokens only)."""
    rows = []
    in_table = False
    for line in _owner_section().splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            in_table = False
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if cells and cells[0].strip("` ") == "channel_preference":
            in_table = True
            continue
        if not in_table:
            continue
        if all(set(cell) <= set("-: ") for cell in cells):
            continue
        rows.append(tuple(_cell_token(cell) for cell in cells[:5]))
    return tuple(rows)


def _cell_token(cell: str) -> str:
    match = re.search(r"`([^`]+)`", cell)
    token = match.group(1) if match else cell
    return token.split()[0].strip("`")


def _channel_identity_conflicts(records) -> list[dict]:
    """Named conflict rows for parent/child channel-identity disagreement (C-081).

    The row names the conflicting field and both record paths and carries no chosen
    side: a silent pick is the failure this guard exists to catch.
    """
    by_label = {record.get("attempt_id"): record for record in records}
    rows = []
    for record in records:
        parent = by_label.get(record.get("parent_identity"))
        if parent is None or parent is record:
            continue
        if parent.get("channel") != record.get("channel"):
            rows.append(
                {
                    "field": "channel",
                    "paths": [parent.get("path"), record.get("path")],
                    "values": {
                        "parent": parent.get("channel"),
                        "child": record.get("channel"),
                    },
                }
            )
    return rows


def _current_label_reading(logs_dir: Path, label: str) -> tuple[str, str]:
    payload = json.loads(_read(logs_dir / f"{label}.attempt"))
    return payload["channel"], payload["channel_reason"]


# --------------------------------------------------------------------------- #
# C-006 + C-038 — one planned test, two independent assertion groups.
# Breaking the owner projection turns the C-006 group red; breaking the fixture
# matrix turns the C-038 group red (analyze A-03).
# --------------------------------------------------------------------------- #
def test_selection_matrix_exhaustive():
    raw_section = _owner_section()
    section = _norm(raw_section).lower()

    # --- C-006 group: the closed projection, the closed reason domain, the guard ---
    assert "closed projection (no cell may be added or removed)" in section, (
        "C-006: the closed projection is not declared as exhaustive"
    )
    assert _projection_rows() == EXPECTED_PROJECTION, (
        f"C-006: the owner-page projection drifted: {_projection_rows()}"
    )
    assert "closed at exactly these four values" in section, (
        "C-006: the channel_reason closed-at-four sentence is missing"
    )
    for value in CHANNEL_REASONS:
        assert f"`{value}`" in raw_section, f"C-006: channel_reason value missing: {value}"
    assert "two fixed steps" in section and "the second must not override the first" in section, (
        "C-006: the fixed two-step order is not stated"
    )

    # C-006 guard, form 1: the in-matrix legal stdio + supported record is not red.
    legal = {
        "channel": "stdio",
        "channel_reason": "declared-stdio-only",
        "channel_preference": "stdio-only",
        "capability_reading": "supported",
        "capability_reason": "admissible-carrier-declared",
    }
    assert _out_of_matrix_records([legal]) == [], (
        "C-006 guard: the legal declared-stdio-only suppression cell was flagged red"
    )
    # C-006 guard, form 2: the out-of-matrix persisted shape counts zero (and its
    # counter-sample fixture proves the check is not blind, T005).
    counter = json.loads(_read(RECORDS / "out-of-matrix-stdio-supported.json"))
    assert counter.get("expected_guard_verdict") == "red", (
        "C-006 guard: the counter-sample no longer declares its red verdict"
    )
    assert _out_of_matrix_records([counter]), (
        "C-006 guard: the out-of-matrix counter-sample was not detected (the check is blind)"
    )
    assert _out_of_matrix_records(_persisted_channel_records()) == [], (
        "C-006 guard: out-of-matrix persisted records exist (count must be 0)"
    )
    assert _out_of_matrix_records(_matrix_to_records()) == [], (
        "C-006 guard: a matrix cell lands as an out-of-matrix persisted shape"
    )

    # --- C-038 group: the eight-cell matrix, cell by cell ---
    matrix = _matrix()
    cells = matrix["cells"]
    assert len(cells) == 8, f"C-038: the matrix must be eight cells, found {len(cells)}"
    seen = {(cell["reading_bucket"], cell["channel_preference"]) for cell in cells}
    assert seen == {(bucket, pref) for bucket in READING_BUCKETS for pref in PREFERENCES}, (
        f"C-038: the matrix is not the exhaustive 4x2 grid: {sorted(seen)}"
    )
    assert tuple(matrix["channel_reason_domain"]) == CHANNEL_REASONS, (
        "C-038: the matrix registers a reason domain that differs from C-006"
    )
    assert _matrix_offenders(cells) == [], (
        f"C-038: cell decisions disagree with the two-step rule: {_matrix_offenders(cells)}"
    )
    for cell in cells:
        assert str(cell.get("expected_channel_reason") or "").strip(), (
            f"C-038: cell {cell['id']} carries an empty channel_reason"
        )
        assert cell.get("expected_channel") in {"protocol", "stdio"}, (
            f"C-038: cell {cell['id']} selects an out-of-domain channel"
        )

    # SC-004 per-cell reason rules for the "supported but inadmissible" dimension.
    by_id = {cell["id"]: cell for cell in cells}
    auto_inadmissible = by_id["auto-supported-inadmissible"]
    assert auto_inadmissible["carrier_shape"] == "stdio-protocol"
    assert auto_inadmissible["capability_reason"] == "transport-conflicts-completion-path", (
        "SC-004: the auto inadmissible cell must name the carrier-shape reason"
    )
    assert auto_inadmissible["expected_channel"] == "stdio"
    assert auto_inadmissible["expected_channel_reason"] == "capability-unsupported"
    stdio_inadmissible = by_id["stdio-only-supported-inadmissible"]
    assert stdio_inadmissible["expected_channel"] == "stdio"
    assert stdio_inadmissible["expected_channel_reason"] == "declared-stdio-only", (
        "SC-004: the stdio-only inadmissible cell must take the first-step fixed reason"
    )

    # Inverse samples: the matrix check is not blind to a wrong expectation.
    for cell_id in ("auto-undetermined", "auto-supported-inadmissible"):
        mutated = json.loads(json.dumps(matrix))["cells"]
        for cell in mutated:
            if cell["id"] == cell_id:
                cell["expected_channel"] = "protocol"
        assert cell_id in _matrix_offenders(mutated), (
            f"C-038 inverse sample: flipping {cell_id} to protocol was not detected"
        )


def _matrix_to_records() -> list[dict]:
    return [_persisted_record(cell) for cell in _matrix()["cells"]]


# --------------------------------------------------------------------------- #
# C-007 — closed reading domain with the conservative fallback
# --------------------------------------------------------------------------- #
def test_reading_domain_closed():
    raw = _owner_section()
    section = _norm(raw).lower()
    assert "a capability reading is exactly one of `supported`, `unsupported` or `undetermined`" in section, (
        "C-007: the closed three-value reading domain is missing"
    )
    assert "takes the conservative fallback" in section, (
        "C-007: the undetermined conservative-fallback obligation is missing"
    )
    assert "must not block dispatch" in section, (
        "C-007: undetermined must not be allowed to block dispatch"
    )
    assert "must not be guessed as `supported`" in section, (
        "C-007: undetermined must not be allowed to be guessed as supported"
    )
    for reading in READINGS:
        assert f"`{reading}`" in raw


# --------------------------------------------------------------------------- #
# C-008 — every probe outcome named; eight closed reasons; no silent default
# --------------------------------------------------------------------------- #
def test_every_probe_outcome_named():
    raw = _owner_section()
    section = _norm(raw).lower()
    assert "the reason domain is closed at exactly eight values" in section, (
        "C-008: the eight-value reason domain is not declared closed"
    )
    folded = section.replace("`", "")
    missing = [reason for reason in PROBE_REASONS if reason not in folded]
    assert not missing, f"C-008: named reasons missing from the owner section: {missing}"
    assert "a silent default must not stand in for one" in section, (
        "C-008: the no-silent-default sentence is missing"
    )
    ladder = {
        "cli-not-found": "unsupported",
        "no-protocol-surface-declared": "unsupported",
        "transport-conflicts-completion-path": "unsupported",
        "envelope-requires-port": "unsupported",
        "admissible-carrier-declared": "supported",
        "envelope-unverifiable": "undetermined",
        "surface-unreadable": "undetermined",
        "surface-timeout": "undetermined",
    }
    assert set(ladder) == set(PROBE_REASONS), "the ladder mapping lost or invented a reason"


# --------------------------------------------------------------------------- #
# C-028 — undetermined takes the conservative fallback and never stops dispatch
# --------------------------------------------------------------------------- #
def test_undetermined_is_conservative_fallback():
    owner = _norm(_owner_section()).lower()
    assert "conservative fallback: the dispatch selects `stdio` and records the reason" in owner
    addendum = _section(_read(PREFLIGHT), PROBE_ADDENDUM)
    assert "不停线派发" in addendum, (
        "C-028: the preflight addendum must state that an undetermined reading does not stop dispatch"
    )
    assert "保守回退" in addendum, "C-028: the conservative fallback is not stated on the host surface"
    assert _decide("auto", "undetermined", "undeclared-carrier") == (
        "stdio",
        "capability-undetermined-conservative",
    )


# --------------------------------------------------------------------------- #
# C-035 — supported + admissible carrier + auto selects the protocol channel
# --------------------------------------------------------------------------- #
def test_supported_selects_protocol():
    owner = _norm(_owner_section()).lower()
    assert "a `supported` reading whose carrier shape is admissible selects `protocol`" in owner, (
        "C-035: the protocol-first condition is missing from the owner section"
    )
    assert "must not be decided by an executor's self-description" in owner, (
        "C-035: the non-deciders are missing from the owner section"
    )
    skill = _norm(_read(SKILL))
    assert "channel_preference" in skill, (
        "C-035: the dispatch face does not carry the dispatch declaration input"
    )
    assert "stdio-only" in skill and "auto" in skill, (
        "C-035: the closed channel_preference values are not reached on the dispatch face"
    )
    assert "Communication Channel" in skill and "superagent-definitions.md" in skill, (
        "C-035: the dispatch face does not reach the selection owner by path"
    )
    assert not re.search(r"\|\s*`?channel_preference`?\s*\|\s*capability reading\s*\|", skill), (
        "C-035: the dispatch face copied the owner page's closed projection table"
    )
    assert _decide("auto", "supported", "local-socket-protocol") == ("protocol", "capability-supported")


# --------------------------------------------------------------------------- #
# C-036 — the fallback record is a named degradation, never a failure
# --------------------------------------------------------------------------- #
def test_fallback_record_complete():
    skill = _read(SKILL)
    missing = [field for field in SELECTION_FIELDS if f"`{field}`" not in skill]
    assert not missing, f"C-036: the dispatch face does not name these record fields: {missing}"
    folded = _norm(skill).lower()
    assert "additive" in folded, "C-036: the additive-field landing is not stated"
    assert re.search(r"(not|never)\s+(a\s+)?failure", folded), (
        "C-036: a fallback is not declared to be something other than a failure"
    )
    assert "attempt" in folded and "sidecar" in folded, (
        "C-036: the record landing (existing attempt / sidecar) is not stated"
    )


# --------------------------------------------------------------------------- #
# C-037 — zero silent fallback; the counter-sample proves the check is not blind
# --------------------------------------------------------------------------- #
def test_no_silent_fallback():
    legal = [
        {"channel": "stdio", "channel_reason": "capability-unsupported"},
        {"channel": "stdio", "channel_reason": "declared-stdio-only"},
        {"channel": "protocol", "channel_reason": "capability-supported"},
    ]
    assert _silent_fallback_records(legal) == [], (
        "C-037: a record with a non-empty reason was flagged as a silent fallback"
    )
    counter = json.loads(_read(RECORDS / "missing-channel-reason.json"))
    assert counter.get("expected_guard_verdict") == "red", (
        "C-037: the counter-sample no longer declares its red verdict"
    )
    assert _silent_fallback_records([counter]), (
        "C-037: the deliberately reason-less record was not counted (the check is blind)"
    )
    empty = {"channel": "stdio", "channel_reason": "   "}
    assert _silent_fallback_records([empty]), (
        "C-037: an empty-string channel_reason was not counted"
    )
    assert _silent_fallback_records(_persisted_channel_records()) == [], (
        "C-037: silent-fallback records exist in the persisted surface (count must be 0)"
    )
    skill = _norm(_read(SKILL)).lower()
    assert re.search(r"fallback[^.]*(silent|静默)", skill), (
        "C-037: the dispatch face does not forbid a silent fallback"
    )


# --------------------------------------------------------------------------- #
# C-039 — selection/actual divergence is disclosed by name, never re-judged
# --------------------------------------------------------------------------- #
def test_divergence_is_disclosed():
    skill = _norm(_read(SKILL)).lower()
    assert "divergence" in skill, (
        "C-039: the dispatch face carries no selection/actual divergence obligation"
    )
    assert "explicit anomaly line" in skill, (
        "C-039: the disclosure is not bound to the existing explicit anomaly line"
    )
    assert re.search(r"must not[^.]*silent", skill), (
        "C-039: silent re-judgement is not forbidden"
    )
    assert "stdio" in skill, (
        "C-039: the forbidden silent channel rewrite target (stdio) is not named"
    )
    assert re.search(r"rewrite[^.]*(stdio|channel identity)|(stdio|channel identity)[^.]*rewrite", skill), (
        "C-039: the channel-identity rewrite prohibition is not stated"
    )


# --------------------------------------------------------------------------- #
# C-042 — the four pre-existing injections stay physically present on both channels
# --------------------------------------------------------------------------- #
def test_injections_present_on_both_channels():
    skill = _read(SKILL)
    for literal in (
        "shared/guidelines/fast-fail.md",
        "子代理派发注入",
        "The Concurrency Obligation",
        "reporting-obligations.md",
        "re-anchoring-definitions.md",
    ):
        assert literal in skill, f"C-042: a pre-existing injection lost its owner pointer: {literal}"
    folded = _norm(skill).lower()
    assert "both channels" in folded, (
        "C-042: the dispatch face does not declare the injections present on both channels"
    )
    assert "injection" in folded, "C-042: the injection set is not named"
    assert re.search(r"must not[^.]*(weaken|削)", folded), (
        "C-042: channel selection/fallback is not forbidden from weakening the injections"
    )


# --------------------------------------------------------------------------- #
# C-043 — anti-nesting and permission-chain discipline unchanged
# --------------------------------------------------------------------------- #
def test_anti_nesting_unchanged():
    skill = _read(SKILL)
    for literal in ("driver/loop skill", "load any skill", "loop logic", "subagent-definitions.md"):
        assert literal in skill, f"C-043: the anti-nesting obligation lost its literal: {literal}"
    folded = _norm(skill).lower()
    assert "pre-dispatch self-check" in folded, (
        "C-043: the pre-dispatch self-check is not named"
    )
    assert "bypass" in folded, (
        "C-043: the protocol channel is not forbidden from bypassing the pre-dispatch self-check"
    )


# --------------------------------------------------------------------------- #
# C-081 — parent/child channel-identity disagreement produces a named conflict row
# --------------------------------------------------------------------------- #
def test_channel_identity_conflict_is_named():
    parent = {
        "attempt_id": "parent-seat",
        "parent_identity": "root",
        "channel": "stdio",
        "channel_reason": "capability-unsupported",
        "path": "/logs/parent-seat.attempt",
    }
    child = {
        "attempt_id": "child-seat",
        "parent_identity": "parent-seat",
        "channel": "protocol",
        "channel_reason": "capability-supported",
        "path": "/logs/child-seat.attempt",
    }
    snapshot = (json.loads(json.dumps(parent)), json.loads(json.dumps(child)))
    rows = _channel_identity_conflicts([parent, child])
    assert len(rows) == 1, "C-081: an inconsistent parent/child pair produced no conflict row"
    row = rows[0]
    assert row["field"] == "channel", "C-081: the conflict row does not name the conflicting field"
    assert set(row["paths"]) == {"/logs/parent-seat.attempt", "/logs/child-seat.attempt"}, (
        "C-081: the conflict row does not name both record paths"
    )
    assert row["values"] == {"parent": "stdio", "child": "protocol"}, (
        "C-081: the conflict row does not carry both recorded values"
    )
    assert "channel" not in row and "chosen" not in row and "selected_channel" not in row, (
        "C-081: the conflict row silently picks a side"
    )
    assert (parent, child) == snapshot, (
        "C-081: the guard rewrote one side's record with the other side's reading"
    )
    consistent = [parent, {**child, "channel": "stdio", "channel_reason": "capability-unsupported"}]
    assert _channel_identity_conflicts(consistent) == [], (
        "C-081: a consistent pair was reported as a conflict"
    )

    # Inverse sample: a silent-pick implementation chooses a side and reports no row;
    # the required guard must not behave that way.
    def _silent_pick(records):
        by_label = {record["attempt_id"]: record for record in records}
        return by_label[records[-1]["parent_identity"]]["channel"]

    assert _silent_pick([parent, child]) == "stdio", "the inverse sample no longer models a silent pick"
    assert rows, "the guard behaves like the silent pick (no conflict row)"

    skill = _norm(_read(SKILL)).lower()
    assert "channel identity" in skill, "C-081: the dispatch face does not name the conflict object"
    assert "conflict" in skill, "C-081: the dispatch face carries no channel-identity conflict rule"
    assert "record path" in skill or re.search(r"both[^.]*paths", skill), (
        "C-081: the dispatch face does not require naming both record paths"
    )
    assert re.search(r"must not[^.]*silently", skill), (
        "C-081: the dispatch face does not forbid a silent pick"
    )


# --------------------------------------------------------------------------- #
# C-082 — a retry is a new label; old evidence stays; old reading is not current
# --------------------------------------------------------------------------- #
def test_retry_uses_new_label_and_keeps_old_evidence(tmp_path):
    logs = tmp_path / "dispatch-logs"
    logs.mkdir()
    old_label, new_label = "retry-seat-a1", "retry-seat-a2"
    old_attempt = {
        "settlement_version": 1,
        "attempt_id": old_label,
        "parent_identity": "root",
        "started_at": "2026-12-09T00:00:00Z",
        "channel": "protocol",
        "channel_reason": "capability-supported",
        "capability_reading": "supported",
        "capability_reason": "admissible-carrier-declared",
        "capability_probe_ref": f"{old_label}.channel-probe.json",
    }
    old_probe = {"probe_record_version": 1, "label": old_label, "capability_reading": "supported"}
    old_attempt_path = logs / f"{old_label}.attempt"
    old_probe_path = logs / f"{old_label}.channel-probe.json"
    old_attempt_path.write_text(json.dumps(old_attempt), encoding="utf-8")
    old_probe_path.write_text(json.dumps(old_probe), encoding="utf-8")
    old_attempt_bytes = old_attempt_path.read_bytes()
    old_probe_bytes = old_probe_path.read_bytes()

    new_attempt = {
        "settlement_version": 1,
        "attempt_id": new_label,
        "parent_identity": "root",
        "started_at": "2026-12-09T00:05:00Z",
        "channel": "stdio",
        "channel_reason": "capability-unsupported",
        "capability_reading": "unsupported",
        "capability_reason": "no-protocol-surface-declared",
        "capability_probe_ref": f"{new_label}.channel-probe.json",
    }
    new_attempt_path = logs / f"{new_label}.attempt"
    new_attempt_path.write_text(json.dumps(new_attempt), encoding="utf-8")

    assert old_attempt_path != new_attempt_path, "C-082: the retry reused the old attempt path"
    assert old_attempt_path.is_file() and old_probe_path.is_file(), (
        "C-082: the old attempt's records disappeared after the retry"
    )
    assert old_attempt_path.read_bytes() == old_attempt_bytes, (
        "C-082: the retry rewrote the old attempt record"
    )
    assert old_probe_path.read_bytes() == old_probe_bytes, (
        "C-082: the retry rewrote the old probe record"
    )
    assert _current_label_reading(logs, new_label) == ("stdio", "capability-unsupported"), (
        "C-082: the current result is not read from the new label"
    )
    assert _current_label_reading(logs, old_label) != _current_label_reading(logs, new_label), (
        "C-082: the retry did not produce a distinct current reading"
    )
    with pytest.raises((KeyError, FileNotFoundError)):
        _current_label_reading(logs, "retry-seat-a3")

    skill = _norm(_read(SKILL)).lower()
    assert "new label" in skill and "new attempt" in skill, (
        "C-082: the dispatch face does not bind a retry to a new label / attempt"
    )
    assert "old attempt" in skill, "C-082: the dispatch face does not name the old attempt"
    assert "channel reading" in skill and "current result" in skill, (
        "C-082: the dispatch face does not forbid consuming the old channel reading as current"
    )
    for script in (DISPATCH, STAGE_RUNNER):
        text = _read(script)
        assert not re.search(r"rm[^\n]*(\.attempt|\.channel-probe)", text), (
            f"C-082: {script.name} removes attempt/probe evidence"
        )


# --------------------------------------------------------------------------- #
# T022 / T023 (FR-004 / FR-014 / FR-022) — channel fields land on existing
# records, the required fields and the completion machinery stay unchanged.
# --------------------------------------------------------------------------- #
def test_channel_fields_land_on_existing_records():
    dispatch = _read(DISPATCH)
    attempt_start = dispatch.index("_settlement_attempt_record() {")
    attempt_end = dispatch.index("_settlement_end_record() {", attempt_start)
    attempt_block = dispatch[attempt_start:attempt_end]
    for field in SELECTION_FIELDS:
        assert f'"{field}"' in attempt_block, (
            f"T022: dispatch.sh's attempt writer does not land the additive field {field}"
        )
    for field in REQUIRED_ATTEMPT_FIELDS:
        assert f'"{field}"' in attempt_block, (
            f"T022: the required attempt field {field} disappeared"
        )
    assert (
        attempt_block.index('"attempt_id"')
        < attempt_block.index('"parent_identity"')
        < attempt_block.index('"started_at"')
    ), "T022: the required attempt fields changed order"
    for env in (
        "DISPATCH_CHANNEL",
        "DISPATCH_CHANNEL_REASON",
        "DISPATCH_CHANNEL_PREFERENCE",
        "DISPATCH_CAPABILITY_READING",
        "DISPATCH_CAPABILITY_REASON",
        "DISPATCH_CAPABILITY_PROBE_REF",
    ):
        assert env in dispatch, f"T022: the dispatch face cannot receive {env}"
    for forbidden in ("channel-logs", "channel_registry", "channel-registry"):
        assert forbidden not in dispatch, (
            f"T022: dispatch.sh introduces a second channel root: {forbidden}"
        )

    runner = _read(STAGE_RUNNER)
    assert "md.meta.json" in runner, (
        "T023: stage-runner.sh does not reach the existing stage sidecar"
    )
    for field in SELECTION_FIELDS:
        assert f'"{field}"' in runner, (
            f"T023: stage-runner.sh does not land the additive field {field}"
        )
    for literal in ("last_nonempty", "sentinel=$sent", "exit=$rc at=", "progress=$progress", "--sentinel"):
        assert literal in runner, (
            f"T023: the completion machinery lost its literal from FR-015: {literal}"
        )
    for forbidden in ("channel-logs", "channel_registry", "channel-registry"):
        assert forbidden not in runner, (
            f"T023: stage-runner.sh introduces a second channel root: {forbidden}"
        )