"""Zero-divergence equivalence guard for the §1.5 marker migration (Feature 113).

Contract: ``.specify/specs/113-surface-interface-classification/contracts/
marker-migration.contract.md`` C-505. The old provenance test was
``path-external AND marker == external``; the new test is ``path-external`` alone. The
measurement runs over the full skill surface set (the provenance test applies to skills;
commands carry no provenance role) and compares the two verdicts row by row. The measured
divergence on the current tree MUST be zero: any future divergence is an explicit recorded
decision, never a silent reclassification.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
MARKER_LINE_RE = re.compile(r"^classification:\s*(\S+)\s*$", re.M)


def _marker_value(text: str):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for line in lines[1:]:
        if line.strip() == "---":
            break
        match = MARKER_LINE_RE.match(line)
        if match:
            return match.group(1)
    return None


def test_zero_divergence_on_current_tree():
    rows = []
    for path in sorted((ROOT / "skills").glob("*/*/SKILL.md")):
        relative = path.relative_to(ROOT)
        value = _marker_value(path.read_text(encoding="utf-8"))
        path_external = relative.parts[1] == "external"
        old_verdict = path_external and value == "external"
        new_verdict = path_external
        rows.append((relative.as_posix(), value, old_verdict, new_verdict))

    assert len(rows) == 61, f"the skill surface set changed: {len(rows)} rows"

    divergent = [row for row in rows if row[2] != row[3]]
    assert divergent == [], (
        "C-505: old (path AND marker) and new (path alone) disagree on: "
        + ", ".join("%s value=%r old=%s new=%s" % row for row in divergent)
    )
    old_count = sum(1 for row in rows if row[2])
    new_count = sum(1 for row in rows if row[3])
    assert (old_count, new_count) == (18, 18), (
        f"C-505: the third-party counts must agree; old={old_count} new={new_count}"
    )