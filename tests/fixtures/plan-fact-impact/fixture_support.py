"""Stdlib-only judgment helpers for the Feature 117 plan-fact-impact fixtures.

The four contract modules load this file by path (the directory name contains a
hyphen, so it is not an importable package name). Every helper reads a
document-embedded record — the data-model E-1…E-9 shapes — and returns a
verdict: a list of problems (empty list = accepted) or the parsed record. Red
judgments are non-empty problem lists; a section lookup that cannot proceed at
all raises ``LookupError`` and the caller asserts the red leg on that.

No third-party imports; ``from __future__ import annotations`` keeps the file
importable on CPython 3.8+.
"""
from __future__ import annotations

import re
import subprocess
from collections import Counter
from pathlib import Path

MEMBER_CATEGORIES = (
    "standard-spec-stage",
    "feature-delivery",
    "pinned-test",
    "lifecycle-target",
)
MEMBER_ACTIONS = ("create", "modify")
COVERAGE_SOURCES = ("affected-pinned-test", "expected-artifact")
COVERAGE_ACTIONS = ("produce", "update", "execute re-pin")
MANDATORY_FACT_CLASSES = ("token", "count", "wording")

DECLARATION_HEADING = "### Expected Artifact Set"
SWEEP_HEADING = "## Fact Impact Sweep"
COVERAGE_HEADING = "## Plan-Derived Coverage"
PROJECTION_HEADING = "## Planned Delivery"

FORM_RE = re.compile(r"^\*\*Declaration form\*\*:\s*`?(standard|reduced)`?\s*$", re.M)
MEMBER_ROW_RE = re.compile(
    r"^\|\s*`([^`]+)`\s*\|\s*([a-z-]+)\s*\|\s*(create|modify)\s*\|\s*(.*?)\s*\|\s*$", re.M
)
OMISSION_RE = re.compile(r"^-\s+`([^`]+)`:\s*(.+?)\s*$", re.M)
LIFECYCLE_RE = re.compile(r"^\*\*Lifecycle target\*\*:\s*`?(present|none)`?\b", re.M)
SCOPE_LINE_RE = re.compile(r"^\*\*Scope\*\*:\s*(.+)$", re.M)
READING_LINE_RE = re.compile(r"^\*\*Reading\*\*:\s*`?(hits|no hits)`?\s*$", re.M)
COVERAGE_ROW_RE = re.compile(
    r"^\|\s*(\d+)\s*\|\s*(affected-pinned-test|expected-artifact)\s*"
    r"\|\s*`([^`]+)`\s*\|\s*(produce|update|execute re-pin)\s*"
    r"\|\s*([^|]+?)\s*\|\s*(.*?)\s*\|\s*$",
    re.M,
)
HIT_RE = re.compile(r"^\s{2,}- (affected|coincidental) `([^`]+)`\s*—\s*(.*)$", re.M)
AFFECTED_REST_RE = re.compile(
    r"current:\s*`([^`]+)`\s*—\s*expected re-pin:\s*`([^`]+)`"
)
COINCIDENTAL_REST_RE = re.compile(r"reason:\s*(.+?)\s*$")
TASK_ID_RE = re.compile(r"^T\d{3}[A-Za-z]?$")


def read_text(path) -> str:
    return Path(path).read_text(encoding="utf-8")


def _body_at(text: str, heading: str, child_marker: str) -> list[str]:
    pattern = re.compile(
        rf"^{re.escape(heading)}\s*$(.*?)(?=^{child_marker} |\Z)", re.M | re.S
    )
    return [m.group(1) for m in pattern.finditer(text)]


def h2_headings(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.startswith("## ")]


def h2_bodies(text: str, heading: str) -> list[str]:
    return _body_at(text, heading, "##")


def h2_section(text: str, heading: str) -> str:
    bodies = h2_bodies(text, heading)
    if len(bodies) != 1:
        raise LookupError(
            f"expected exactly one {heading!r} section, found {len(bodies)}"
        )
    return bodies[0]


def h3_headings(section_text: str) -> list[str]:
    return [line.strip() for line in section_text.splitlines() if line.startswith("### ")]


def h3_bodies(section_text: str, heading: str) -> list[str]:
    return _body_at(section_text, heading, "###")


def h3_section(section_text: str, heading: str) -> str:
    bodies = h3_bodies(section_text, heading)
    if len(bodies) != 1:
        raise LookupError(
            f"expected exactly one {heading!r} subsection, found {len(bodies)}"
        )
    return bodies[0]


# --------------------------------------------------------------------------- #
# Expected artifact set (E-5 / E-6 / E-7)
# --------------------------------------------------------------------------- #

def declaration_section(plan_text: str) -> str:
    project = h2_section(plan_text, "## Project Structure")
    return h3_section(project, DECLARATION_HEADING)


def declaration_form(section_text: str):
    match = FORM_RE.search(section_text)
    return match.group(1) if match else None


def member_rows(section_text: str) -> list[dict]:
    return [
        {"path": m.group(1), "category": m.group(2), "action": m.group(3),
         "note": m.group(4)}
        for m in MEMBER_ROW_RE.finditer(section_text)
    ]


def omission_reasons(section_text: str) -> dict[str, str]:
    reasons: dict[str, str] = {}
    for m in OMISSION_RE.finditer(section_text):
        reasons[m.group(1)] = m.group(2)
    return reasons


def lifecycle_reading(section_text: str):
    match = LIFECYCLE_RE.search(section_text)
    return match.group(1) if match else None


def member_problems(section_text: str) -> list[str]:
    problems: list[str] = []
    rows = member_rows(section_text)
    if not rows:
        problems.append("declaration carries no member rows")
    seen: set[str] = set()
    for row in rows:
        path = row["path"]
        if path in seen:
            problems.append(f"duplicate member path: {path}")
        seen.add(path)
        if path.endswith("/"):
            problems.append(f"member is a directory, not a whole file: {path}")
        if path.startswith("/") or ".." in path.split("/") or "*" in path:
            problems.append(f"member is not a repo-relative whole-file path: {path}")
        if row["category"] not in MEMBER_CATEGORIES:
            problems.append(f"unknown member category {row['category']!r} for {path}")
        if row["action"] not in MEMBER_ACTIONS:
            problems.append(f"unknown member action {row['action']!r} for {path}")
    return problems


def expected_set_problems(
    plan_text: str,
    *,
    standard_members=None,
) -> list[str]:
    try:
        section = declaration_section(plan_text)
    except LookupError as exc:
        return [str(exc)]
    problems: list[str] = []
    form = declaration_form(section)
    if form not in ("standard", "reduced"):
        problems.append(f"declaration form missing or outside 'standard'/'reduced': {form!r}")
    problems.extend(member_problems(section))
    rows = member_rows(section)
    member_paths = {row["path"] for row in rows}

    reading = lifecycle_reading(section)
    if reading is None:
        problems.append("missing the explicit **Lifecycle target** reading")
    target_paths = [r["path"] for r in rows if r["category"] == "lifecycle-target"]
    if reading == "none" and target_paths:
        problems.append("lifecycle reading is 'none' but lifecycle-target members are listed")
    if reading == "present" and not target_paths:
        problems.append("lifecycle reading is 'present' but no lifecycle-target member is listed")

    omissions = omission_reasons(section)
    if form == "standard" and omissions:
        problems.append("standard form carries omission reasons")
    if form == "reduced":
        if not omissions:
            problems.append("reduced form carries no omission reasons")
        for member, reason in omissions.items():
            if not reason.strip():
                problems.append(f"omitted member {member} carries an empty reason")
            if member in member_paths:
                problems.append(f"omitted member {member} is also listed as a member")
        if standard_members is not None:
            expected_omitted = set(standard_members) - member_paths
            missing = sorted(expected_omitted - set(omissions))
            if missing:
                problems.append("omitted standard members without a reason: " + ", ".join(missing))
            extra = sorted(set(omissions) - set(standard_members))
            if extra:
                problems.append("omission reasons name non-standard members: " + ", ".join(extra))

    sweep_bodies = h2_bodies(plan_text, SWEEP_HEADING)
    if sweep_bodies:
        affected, coincidental = _hit_paths(sweep_bodies[0])
        pinned = {r["path"] for r in rows if r["category"] == "pinned-test"}
        for path in affected:
            if path not in pinned:
                problems.append(f"affected pinned test not declared as a pinned-test member: {path}")
        for path in coincidental:
            if path in pinned:
                problems.append(f"coincidental hit declared as a pinned-test member: {path}")
    return problems


def _hit_paths(sweep_body: str):
    affected: list[str] = []
    coincidental: list[str] = []
    for m in HIT_RE.finditer(sweep_body):
        path = m.group(2).split("::")[0]
        (affected if m.group(1) == "affected" else coincidental).append(path)
    return affected, coincidental


# --------------------------------------------------------------------------- #
# Fact impact sweep (E-1…E-4)
# --------------------------------------------------------------------------- #

def sweep_section(plan_text: str) -> str:
    return h2_section(plan_text, SWEEP_HEADING)


def _field_line(body: str, name: str):
    match = re.search(rf"^(?:- )?\*\*{re.escape(name)}\*\*:\s*(.+)$", body, re.M)
    return match.group(1).strip() if match else None


def _quoted(value):
    match = re.search(r"`([^`]*)`", value) if value else None
    return match.group(1) if match else None


def sweep_facts(section_text: str) -> list[dict]:
    parts = re.split(r"(?m)^### ", section_text)[1:]
    facts: list[dict] = []
    for part in parts:
        lines = part.splitlines()
        heading = lines[0].strip()
        body = "\n".join(lines[1:])
        hits = []
        for m in HIT_RE.finditer(body):
            classification, locator, rest = m.group(1), m.group(2), m.group(3)
            hit = {"classification": classification, "locator": locator, "raw": rest}
            if classification == "affected":
                inner = AFFECTED_REST_RE.search(rest)
                if inner:
                    hit["current"] = inner.group(1)
                    hit["expected_repin"] = inner.group(2)
                else:
                    hit["current"] = None
                    hit["expected_repin"] = None
            else:
                inner = COINCIDENTAL_REST_RE.search(rest)
                hit["reason"] = inner.group(1) if inner else None
            hits.append(hit)
        facts.append(
            {
                "id": heading.split("—")[0].strip(),
                "heading": heading,
                "pattern": _quoted(_field_line(body, "pattern")),
                "scope": _field_line(body, "scope"),
                "command": _quoted(_field_line(body, "command")),
                "hits": hits,
            }
        )
    return facts


def sweep_problems(section_text: str) -> list[str]:
    problems: list[str] = []
    if not SCOPE_LINE_RE.search(section_text):
        problems.append("sweep section carries no **Scope** line")
    reading_match = READING_LINE_RE.search(section_text)
    if not reading_match:
        problems.append("sweep section carries no explicit **Reading** line")
        reading = None
    else:
        reading = reading_match.group(1)
    facts = sweep_facts(section_text)
    if not facts:
        problems.append("sweep section enumerates no fact")
    classes = set()
    for fact in facts:
        heading = fact["heading"].lower()
        for cls in MANDATORY_FACT_CLASSES:
            if cls in heading:
                classes.add(cls)
        if not fact["pattern"]:
            problems.append(f"{fact['id']}: missing pattern")
        if not fact["scope"]:
            problems.append(f"{fact['id']}: missing scope")
        if not fact["command"]:
            problems.append(f"{fact['id']}: missing executed command")
        if fact["command"] and fact["scope"] and fact["pattern"]:
            filters = re.findall(r"--include=\S+", fact["command"])
            for flt in filters:
                if flt not in fact["scope"]:
                    problems.append(
                        f"{fact['id']}: scope does not carry the command's filter {flt}"
                    )
            if fact["pattern"] not in fact["command"]:
                problems.append(f"{fact['id']}: command does not quote the recorded pattern")
        if not fact["hits"]:
            problems.append(f"{fact['id']}: no hit entry (a zero-hit fact keeps the entry)" )
        for hit in fact["hits"]:
            if hit["classification"] == "affected":
                if not hit.get("current"):
                    problems.append(f"{fact['id']}: affected hit missing current pinned text")
                if not hit.get("expected_repin"):
                    problems.append(f"{fact['id']}: affected hit missing expected re-pin line")
                if hit.get("current") and hit.get("expected_repin") == hit.get("current"):
                    problems.append(f"{fact['id']}: expected re-pin equals the current text")
            else:
                if not hit.get("reason"):
                    problems.append(f"{fact['id']}: coincidental hit missing a named reason")
    missing_classes = [c for c in MANDATORY_FACT_CLASSES if c not in classes]
    if missing_classes:
        problems.append("mandatory fact classes not enumerated: " + ", ".join(missing_classes))
    has_hits = any(fact["hits"] for fact in facts)
    if reading == "hits" and not has_hits:
        problems.append("reading says 'hits' but no hit is enumerated")
    if reading == "no hits" and has_hits:
        problems.append("reading says 'no hits' but hits are enumerated")
    return problems


def run_fact_command(fact: dict, root: Path):
    """Re-run a recorded command; return (returncode, output lines, per-path counts)."""
    proc = subprocess.run(
        fact["command"],
        shell=True,
        cwd=str(root),
        capture_output=True,
        text=True,
    )
    lines = [line for line in proc.stdout.splitlines() if line.strip()]
    counts: Counter = Counter()
    for line in lines:
        match = re.match(r"^(.*?):\d+:", line)
        if not match:
            return proc.returncode, lines, None
        counts[match.group(1)] += 1
    return proc.returncode, lines, counts


def enumerated_path_counts(fact: dict) -> Counter:
    counts: Counter = Counter()
    for hit in fact["hits"]:
        counts[hit["locator"].split("::")[0]] += 1
    return counts


# --------------------------------------------------------------------------- #
# Plan-derived coverage (E-9)
# --------------------------------------------------------------------------- #

def coverage_section(tasks_text: str) -> str:
    return h2_section(tasks_text, COVERAGE_HEADING)


def coverage_rows(section_text: str) -> list[dict]:
    return [
        {
            "ordinal": int(m.group(1)),
            "source": m.group(2),
            "entry": m.group(3),
            "action": m.group(4),
            "tasks": m.group(5).strip(),
            "note": m.group(6),
        }
        for m in COVERAGE_ROW_RE.finditer(section_text)
    ]


def _task_ids(cell: str) -> list[str]:
    return [token.strip().strip("`") for token in re.split(r"[,、 ]+", cell) if token.strip()]


def coverage_problems(tasks_text: str, plan_text: str, *, omitted=()) -> list[str]:
    try:
        section = coverage_section(tasks_text)
    except LookupError as exc:
        return [str(exc)]
    problems: list[str] = []
    rows = coverage_rows(section)
    if not rows:
        problems.append("coverage map carries no rows")
    table_lines = [line for line in section.splitlines() if line.strip().startswith("|")]
    parsed_lines = sum(
        1 for line in table_lines if COVERAGE_ROW_RE.match(line.rstrip() + "\n")
    )
    data_like = [
        line for line in table_lines
        if not re.match(r"^\|\s*(#|---|:?-+)", line.strip())
    ]
    header_like = [line for line in data_like if "Source" in line and "Entry" in line]
    if len(data_like) - len(header_like) != parsed_lines:
        problems.append("coverage map carries unparsable rows")
    for row in rows:
        if row["source"] not in COVERAGE_SOURCES:
            problems.append(f"row {row['ordinal']}: unknown source {row['source']!r}")
        if row["action"] not in COVERAGE_ACTIONS:
            problems.append(f"row {row['ordinal']}: unknown action {row['action']!r}")
        ids = _task_ids(row["tasks"].replace("|", " "))
        if not ids or not all(TASK_ID_RE.match(i) for i in ids):
            problems.append(f"row {row['ordinal']}: owning task cell is not task ids: {row['tasks']!r}")

    affected_entries: list[str] = []
    member_paths: list[str] = []
    sweep_bodies = h2_bodies(plan_text, SWEEP_HEADING)
    if sweep_bodies:
        for fact in sweep_facts(sweep_bodies[0]):
            for hit in fact["hits"]:
                if hit["classification"] == "affected":
                    affected_entries.append(hit["locator"])
    try:
        member_paths = [row["path"] for row in member_rows(declaration_section(plan_text))]
    except LookupError:
        member_paths = []

    claimed_affected = {r["entry"] for r in rows if r["source"] == "affected-pinned-test"}
    claimed_members = {r["entry"] for r in rows if r["source"] == "expected-artifact"}
    for entry in affected_entries:
        if entry not in claimed_affected:
            problems.append(f"unclaimed affected pinned test: {entry}")
    for path in member_paths:
        if path not in claimed_members:
            problems.append(f"uncovered expected artifact member: {path}")
    for entry in sorted(claimed_affected - set(affected_entries)):
        problems.append(f"orphan affected-pinned-test row: {entry}")
    for entry in sorted(claimed_members - set(member_paths)):
        problems.append(f"orphan expected-artifact row: {entry}")
    for member in omitted:
        for row in rows:
            if row["entry"] == member:
                problems.append(f"reduced-form omitted member still carries a task row: {member}")
    return problems


def registration_row_present(tasks_text: str, target_path: str) -> bool:
    try:
        rows = coverage_rows(coverage_section(tasks_text))
    except LookupError:
        return False
    return any(
        row["entry"] == target_path and row["source"] == "expected-artifact"
        for row in rows
    )


# --------------------------------------------------------------------------- #
# Planned delivery projection (E-8)
# --------------------------------------------------------------------------- #

def projection_section(detail_text: str) -> str:
    return h2_section(detail_text, PROJECTION_HEADING)


def projection_pointer_lines(section_text: str) -> list[str]:
    return [line.strip() for line in section_text.splitlines() if line.strip().startswith("- ")]


def projection_problems(section_text: str) -> list[str]:
    problems: list[str] = []
    lines = projection_pointer_lines(section_text)
    if len(lines) != 2:
        problems.append(f"projection must carry exactly two pointer lines, found {len(lines)}")
    set_lines = [line for line in lines if "Expected artifact set" in line]
    sweep_lines = [line for line in lines if "Fact impact sweep" in line]
    if len(set_lines) != 1:
        problems.append("missing the expected-artifact-set pointer line")
    else:
        line = set_lines[0]
        if "### Expected Artifact Set" not in line:
            problems.append("expected-artifact-set pointer does not name the plan section")
        if not re.search(r"(standard|reduced)", line):
            problems.append("expected-artifact-set pointer does not state the declaration form")
    if len(sweep_lines) != 1:
        problems.append("missing the fact-impact-sweep pointer line")
    else:
        line = sweep_lines[0]
        if "## Fact Impact Sweep" not in line:
            problems.append("sweep pointer does not name the plan section")
        if not ("no hits" in line or re.search(r"affected:\s*`?\d+`?", line)):
            problems.append("sweep pointer states neither 'no hits' nor an affected count")
    for line in lines:
        path = re.search(r"`([^`]*plan\.md)`", line)
        if not path:
            problems.append(f"pointer line carries no repo-relative plan path: {line}")
        elif path.group(1).startswith("/") or ".." in path.group(1).split("/"):
            problems.append(f"pointer path is not repo-relative: {path.group(1)}")
    return problems


def projection_copy_violations(section_text: str, plan_text: str) -> list[str]:
    violations: list[str] = []
    pointer_paths = set(re.findall(r"`([^`]*plan\.md)`", section_text))
    try:
        members = [row["path"] for row in member_rows(declaration_section(plan_text))]
    except LookupError:
        members = []
    for path in members:
        if path in section_text and path not in pointer_paths:
            violations.append(f"member path copied into the projection: {path}")
    sweep_bodies = h2_bodies(plan_text, SWEEP_HEADING)
    if sweep_bodies:
        for fact in sweep_facts(sweep_bodies[0]):
            for hit in fact["hits"]:
                if hit["locator"] in section_text:
                    violations.append(f"hit locator copied into the projection: {hit['locator']}")
                for key in ("current", "expected_repin"):
                    text = hit.get(key)
                    if text and text in section_text:
                        violations.append(f"assertion text copied into the projection: {text}")
    residual = re.sub(r"affected:\s*`?\d+`?", "", section_text)
    residual = re.sub(r"`[^`]*plan\.md`", "", residual)
    if re.search(r"\d", residual):
        violations.append("a count is copied into the projection outside the affected result field")
    return violations