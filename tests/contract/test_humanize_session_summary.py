"""Red-first tests for the humanize no-argument session summary (Feature 113 US3).

Clause sources: ``contracts/human-facing-response.contract.md`` C-303, C-304, C-310,
C-311, C-312. The humanize skill is a prompt-level surface, so its behavior is pinned as a
declaration (the runtime rules in ``references/run-mode.md`` and ``references/report-shape.md``)
plus fixture-driven checks over the two session fixtures:

* ``tests/fixtures/surface-classification/humanize-populated/`` — a session with turns, a
  path action and a command reading, plus its expected five-section summary;
* ``tests/fixtures/surface-classification/humanize-empty/`` — a fresh session.

The anchor grammar the summary must carry: ``(turn N)``, ``(path: <text>)``,
``(command: <text>)``; every anchor must resolve inside the fixture session.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
RUN_MODE = ROOT / "skills" / "external" / "humanize-conclusion" / "references" / "run-mode.md"
REPORT_SHAPE = ROOT / "skills" / "external" / "humanize-conclusion" / "references" / "report-shape.md"
SKILL = ROOT / "skills" / "external" / "humanize-conclusion" / "SKILL.md"
FIXTURES = ROOT / "tests" / "fixtures" / "surface-classification"

SECTIONS = ("## Conclusion", "## Key Changes", "## Evidence", "## Risks & Limits",
            "## Next Steps")
ANCHOR_RE = re.compile(r"\((turn \d+|path: [^)]+|command: [^)]+)\)")
FIELD_RE = re.compile(
    r"^-\s*`(no_args|unclear_input|unattended)`\s*\(([a-z-]+)\):\s*(.+?)\s*$", re.M)


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _section(text: str, heading: str) -> str:
    match = re.search(rf"^{re.escape(heading)}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    assert match, f"section {heading!r} not found"
    return match.group(1)


def _summary_sections(text: str) -> dict:
    out = {}
    for heading in SECTIONS:
        out[heading] = _section(text, heading)
    return out


def _fact_lines(body: str):
    return [line.strip() for line in body.splitlines()
            if line.strip() and line.strip() != "none"]


def test_five_sections_from_session():
    """C-311: the session-summary branch declares the five-section report shape and the
    routing table gains its fifth row."""
    run_mode = _text(RUN_MODE)
    branch = _section(run_mode, "## Session Summary")
    assert "五节" in branch, "the branch must name the five-section shape"
    assert "report-shape.md" in branch, "the branch must point at the report-shape owner"
    assert "session-summary" in branch, "the branch must name its mode literal"

    routing = _section(run_mode, "## Mode Routing")
    rows = [ln for ln in routing.splitlines() if re.match(r"^\|\s*[1-5]\s*\|", ln)]
    assert len(rows) == 5, f"the routing table must hold five rows; got {len(rows)}"
    assert "session-summary" in rows[-1], f"the fifth row is not the session summary: {rows[-1]}"
    assert "options_present" in run_mode, "the routing input options_present must be declared"

    expected = _text(FIXTURES / "humanize-populated" / "expected-summary.md")
    ordered = [expected.find(heading) for heading in SECTIONS]
    assert all(pos >= 0 for pos in ordered), "the expected summary lacks a fixed section"
    assert ordered == sorted(ordered), "the five sections are out of order"

    shape = _text(REPORT_SHAPE)
    positions = [shape.find(heading) for heading in SECTIONS]
    assert all(pos >= 0 for pos in positions), "report-shape lost a section heading"
    assert positions == sorted(positions), "report-shape's section order drifted"


def test_fact_anchors_traceable():
    """C-303: every fact in the populated summary resolves to a session anchor."""
    session = _text(FIXTURES / "humanize-populated" / "session.md")
    turns = set(re.findall(r"^## Turn (\d+)", session, re.M))
    summary = _text(FIXTURES / "humanize-populated" / "expected-summary.md")

    unresolved = []
    for heading, body in _summary_sections(summary).items():
        for line in _fact_lines(body):
            anchors = ANCHOR_RE.findall(line)
            if not anchors:
                unresolved.append(f"{heading}: no anchor on fact line {line!r}")
                continue
            for anchor in anchors:
                if anchor.startswith("turn "):
                    if anchor.split(" ")[1] not in turns:
                        unresolved.append(f"{heading}: {anchor!r} names no session turn")
                elif anchor.startswith("path: "):
                    if anchor[len("path: "):] not in session:
                        unresolved.append(f"{heading}: {anchor!r} does not occur in the session")
                elif anchor.startswith("command: "):
                    if anchor[len("command: "):] not in session:
                        unresolved.append(f"{heading}: {anchor!r} does not occur in the session")
    assert not unresolved, "untraceable facts:\n" + "\n".join(unresolved)


def test_empty_session_no_fabrication():
    """C-304: an empty session is stated explicitly; no anchor is invented."""
    session = _text(FIXTURES / "humanize-empty" / "session.md")
    assert not re.search(r"^## Turn ", session, re.M), (
        "the empty fixture must carry no turns (anti-vacuity)"
    )
    summary = _text(FIXTURES / "humanize-empty" / "expected-summary.md")
    sections = _summary_sections(summary)
    conclusion = sections["## Conclusion"]
    assert "没有可汇总的内容" in conclusion, (
        f"the conclusion must say there is no reportable content; got {conclusion!r}"
    )
    assert sections["## Evidence"].strip() == "none", (
        "the evidence section must be the literal `none`, not a filled template"
    )
    for heading, body in sections.items():
        for line in _fact_lines(body):
            assert not re.search(r"\((turn \d+|path: |command: )", line), (
                f"{heading}: a fabricated anchor appears in an empty session: {line!r}"
            )


def test_unattended_does_not_block():
    """C-310: the unattended rule is declared on the branch and in the surface block."""
    branch = _section(_text(RUN_MODE), "## Session Summary")
    for anchor in ("无人值守", "不阻塞", "停止"):
        assert anchor in branch, f"the session-summary branch lacks {anchor!r}"
    block = re.search(r"^## Default Response\s*$(.*?)(?=^## |\Z)",
                      _text(SKILL), re.M | re.S)
    assert block, "the humanize SKILL.md lacks its Default Response block"
    fields = {m.group(1): (m.group(2), m.group(3)) for m in FIELD_RE.finditer(block.group(1))}
    assert "unattended" in fields, fields
    kind, rule = fields["unattended"]
    assert kind == "honest-stop", f"the unattended response kind must be honest-stop; got {kind}"
    assert "停止" in rule or "停下" in rule, f"the unattended rule must state the stop: {rule!r}"


def test_zero_dispatch_zero_write():
    """C-312: the branch declares zero dispatch, zero slot and zero write; running the
    read-only checks leaves the working tree untouched."""
    branch = _section(_text(RUN_MODE), "## Session Summary")
    for anchor in ("不派发", "不取得并发占位", "不写入任何文件", "dispatches: 0"):
        assert anchor in branch, f"the session-summary branch lacks the {anchor!r} boundary"

    before = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT,
                            capture_output=True, text=True).stdout
    _text(RUN_MODE)
    _text(REPORT_SHAPE)
    _text(SKILL)
    after = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT,
                           capture_output=True, text=True).stdout
    assert before == after, "reading the session-summary declarations wrote repository state"