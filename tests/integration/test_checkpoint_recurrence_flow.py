"""Seeded walkthrough — checkpoint observation recurrence (Feature 119, US5 / FR-018…FR-020).

Fixtures: `tests/fixtures/checkpoint-recurrence/` (T027), one checkpoint file per case
in the shape the protocol's new `##` section defines. The reader below applies exactly
that section's declared rules — the identity rule (normalized statement + framework
location), per-line counting from 1, the legacy reading, and the two advisory report
rows (same row shape) — so the seeded pair, the legacy file, the missing-disposition
case and the identity-less case are each read, never hand-asserted from prose.
"""

import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
FIXTURES = REPO_ROOT / "tests" / "fixtures" / "checkpoint-recurrence"

pytestmark = pytest.mark.integration

ENTRY_START = re.compile(r"^\s*-\s+statement:\s*(.*)$")
FIELD = re.compile(r"^\s{2,}([a-z_]+):\s*(.*)$")


def _entries(path):
    """Observation entries of one checkpoint file, from its `## Observations` block."""
    text = path.read_text(encoding="utf-8")
    start = re.search(r"(?m)^##\s+Observations\s*$", text)
    if not start:
        return [], ""
    tail = text[start.end():]
    nxt = re.search(r"(?m)^##\s+", tail)
    block = tail[: nxt.start()] if nxt else tail
    entries = []
    current = None
    for line in block.splitlines():
        m = ENTRY_START.match(line)
        if m:
            if current is not None:
                entries.append(current)
            current = {"statement": m.group(1).strip()}
            continue
        m = FIELD.match(line)
        if m and current is not None:
            current[m.group(1)] = m.group(2).strip()
    if current is not None:
        entries.append(current)
    return entries, block


def _identity(entry):
    """The protocol's identity rule: trimmed, whitespace-collapsed, case-sensitive
    statement + framework location; no location or no statement is no identity."""
    statement = re.sub(r"\s+", " ", entry.get("statement", "").strip())
    location = entry.get("framework_location", "").strip()
    if not statement or not location:
        return None
    return statement + "\n" + location


def _walk(paths):
    """Replay a line's checkpoint sequence; returns (readings, malformed names)."""
    counts = {}
    readings = []
    malformed = []
    for path in paths:
        entries, block = _entries(path)
        if not entries:
            if "observations:" in block:
                readings.append({"path": path.name, "legacy": True})
            continue
        for entry in entries:
            key = _identity(entry)
            if key is None:
                malformed.append(entry.get("statement") or "(no statement)")
                continue
            counts[key] = counts.get(key, 0) + 1
            readings.append({
                "path": path.name,
                "entry": entry,
                "derived": counts[key],
                "declared": int(entry.get("recurrence", "1")),
            })
    return readings, malformed


def _report_rows(readings):
    rows = []
    for reading in readings:
        if reading.get("legacy"):
            continue
        entry = reading["entry"]
        if reading["declared"] >= 2:
            disposition = (entry.get("disposition") or "none").strip()
            if not (disposition.startswith("promoted ") or
                    disposition.startswith("parked ")):
                rows.append("%s — recurrence %d without a valid disposition"
                            % (entry["statement"], reading["declared"]))
    return rows


def _malformed_rows(names):
    return ["%s — malformed entry (no identity); not counted toward recurrence" % name
            for name in names]


# --------------------------------------------------------------------------- #
# The seeded pair: the second checkpoint carries recurrence 2 with a disposition.
# --------------------------------------------------------------------------- #

def test_the_pair_reads_recurrence_two_with_a_disposition():
    readings, malformed = _walk(
        [FIXTURES / "checkpoint-01.md", FIXTURES / "checkpoint-02.md"])
    assert malformed == []
    assert [reading["derived"] for reading in readings] == [1, 2], (
        "the identity rule must match the pair across differing whitespace")
    second = readings[1]
    assert second["declared"] == second["derived"] == 2
    disposition = second["entry"]["disposition"]
    assert disposition.startswith(("promoted ", "parked ")), disposition
    assert _report_rows(readings) == []


# --------------------------------------------------------------------------- #
# Legacy free text reads 1, and the history file is never rewritten.
# --------------------------------------------------------------------------- #

def test_legacy_free_text_reads_one_and_the_file_bytes_are_unchanged():
    path = FIXTURES / "legacy-free-text.md"
    before = path.read_bytes()
    readings, malformed = _walk([path])
    assert malformed == []
    assert len(readings) == 1 and readings[0].get("legacy") is True
    assert _report_rows(readings) == []
    assert path.read_bytes() == before, "reading must never rewrite a history file"


# --------------------------------------------------------------------------- #
# recurrence 2 without a disposition: one advisory row naming the observation.
# --------------------------------------------------------------------------- #

def test_recurrence_two_without_disposition_is_reported_naming_the_observation():
    readings, _ = _walk([FIXTURES / "violation-no-disposition.md"])
    assert readings[0]["declared"] == 2
    rows = _report_rows(readings)
    assert len(rows) == 1
    assert "the verifier dispatch stalled again after two waves" in rows[0]
    assert " — " in rows[0], "report rows share one shape: <statement> — <problem>"


# --------------------------------------------------------------------------- #
# Identity-less entry: not counted toward recurrence, reported in the same shape.
# --------------------------------------------------------------------------- #

def test_malformed_entry_is_not_counted_and_reported_naming_it():
    readings, malformed = _walk([FIXTURES / "malformed-entry.md"])
    assert readings == [], "an identity-less entry must not be counted toward recurrence"
    assert malformed == ["the gate advisory fired twice on the same line"]
    rows = _malformed_rows(malformed)
    assert len(rows) == 1
    assert rows[0].startswith("the gate advisory fired twice on the same line")
    assert " — " in rows[0], "the malformed row shares the violation row's shape"