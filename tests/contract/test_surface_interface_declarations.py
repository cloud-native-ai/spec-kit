"""Red-first declaration guards for the human-facing response contract (Feature 113 US3).

Clause sources: ``contracts/human-facing-response.contract.md`` C-301, C-302, C-305,
C-306, C-307, C-308, C-309; the external surface set is the checker's runtime inventory
(never a written list). The declaration block format is:

    ## Default Response
    - `no_args` (<response-kind>): <explicit rule for this surface>
    - `unclear_input` (<response-kind>): <explicit rule for this surface>
    - `unattended` (<response-kind>): <explicit rule for this surface>

Owner page: ``shared/definitions/surface-interface-definitions.md`` § 6.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER = ROOT / "shared" / "definitions" / "surface-interface-definitions.md"
CHECKER = ROOT / "scripts" / "python" / "surface-interface-check.py"

BLOCK_HEADING = "## Default Response"
FIELD_RE = re.compile(
    r"^-\s*`(no_args|unclear_input|unattended)`\s*\(([a-z-]+)\):\s*(.+?)\s*$", re.M)
FIELDS = ("no_args", "unclear_input", "unattended")
RESPONSE_KINDS = {"session-or-status-summary", "one-clarifying-question", "honest-stop"}
EXPECTED_KIND = {
    "no_args": "session-or-status-summary",
    "unclear_input": "one-clarifying-question",
    "unattended": "honest-stop",
}


def _inventory_rows():
    proc = subprocess.run(
        [sys.executable, str(CHECKER), "--action", "inventory", "--format", "json",
         "--repo", str(ROOT)],
        capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout)["surfaces"]


def _external_rows():
    return [row for row in _inventory_rows() if row["classification"] == "external"]


def _block(text: str) -> str:
    match = re.search(r"^## Default Response\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1) if match else ""


def _fields(block: str):
    return [(m.group(1), m.group(2), m.group(3)) for m in FIELD_RE.finditer(block)]


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_all_external_surfaces_cover_triggers():
    """C-301 / C-307: every external surface declares all three triggers."""
    rows = _external_rows()
    assert len(rows) >= 51, f"the external surface set shrank: {len(rows)}"
    missing = []
    for row in rows:
        block = _block(_text(ROOT / row["path"]))
        fields = {name for name, _kind, _rule in _fields(block)}
        absent = [field for field in FIELDS if field not in fields]
        if absent:
            missing.append(f"{row['unit_id']} ({row['path']}): {absent}")
    assert not missing, "external surfaces without the three trigger fields:\n" + "\n".join(missing)


def test_response_kind_closed():
    """C-302: every trigger response names exactly one closed response kind."""
    bad = []
    for row in _external_rows():
        for name, kind, _rule in _fields(_block(_text(ROOT / row["path"]))):
            if kind not in RESPONSE_KINDS:
                bad.append(f"{row['unit_id']} {name}: kind {kind!r}")
    assert not bad, "undeclared response kind(s):\n" + "\n".join(bad)


def test_no_bare_usage_default():
    """C-305: a bare usage/flag matrix is never the default block."""
    bad = []
    for row in _external_rows():
        block = _block(_text(ROOT / row["path"]))
        if not block:
            bad.append(f"{row['unit_id']}: no block")
            continue
        if "```" in block:
            bad.append(f"{row['unit_id']}: fenced code block")
        if re.search(r"^\s*(Usage|用法)[:：]", block, re.M):
            bad.append(f"{row['unit_id']}: usage matrix line")
        no_args = [rule for name, _k, rule in _fields(block) if name == "no_args"]
        if no_args and no_args[0].strip().startswith("`--"):
            bad.append(f"{row['unit_id']}: no_args starts with a flag matrix")
    assert not bad, "usage-shaped defaults:\n" + "\n".join(bad)


def test_default_value_without_flags():
    """C-306: the no-argument default does not require knowing a flag."""
    bad = []
    for row in _external_rows():
        for name, _kind, rule in _fields(_block(_text(ROOT / row["path"]))):
            if name == "no_args" and "`--" in rule:
                bad.append(f"{row['unit_id']}: no_args names a flag literal")
    assert not bad, "flag-dependent defaults:\n" + "\n".join(bad)


def test_default_response_block_present():
    """C-307: exactly one block; the three fields appear once each, in order."""
    bad = []
    for row in _external_rows():
        text = _text(ROOT / row["path"])
        count = len(re.findall(r"^## Default Response\s*$", text, re.M))
        if count != 1:
            bad.append(f"{row['unit_id']}: heading count {count}")
            continue
        names = [name for name, _k, _r in _fields(_block(text))]
        if names != list(FIELDS):
            bad.append(f"{row['unit_id']}: field order {names}")
    assert not bad, "declaration block defects:\n" + "\n".join(bad)


def test_standard_pointer_and_override():
    """C-308: a standard citation must resolve; the owner page declares the standard."""
    owner = _text(OWNER)
    assert "Standard declaration" in owner, (
        "the owner page must declare the standard declaration once"
    )
    bad = []
    for row in _external_rows():
        for name, _kind, rule in _fields(_block(_text(ROOT / row["path"]))):
            lowered = rule.lower()
            if ("standard declaration" in lowered or "标准声明" in rule) and (
                    "surface-interface-definitions.md" not in rule):
                bad.append(f"{row['unit_id']} {name}: unresolvable standard pointer")
    assert not bad, "silent standard citations:\n" + "\n".join(bad)


def test_rules_explicit_and_reproducible():
    """C-309: the kind choice is declared and every rule is a real rule."""
    bad = []
    for row in _external_rows():
        fields = _fields(_block(_text(ROOT / row["path"])))
        if len(fields) != 3:
            bad.append(f"{row['unit_id']}: {len(fields)} fields")
            continue
        for name, kind, rule in fields:
            if kind != EXPECTED_KIND[name]:
                bad.append(f"{row['unit_id']} {name}: kind {kind!r} != {EXPECTED_KIND[name]!r}")
            if len(rule.strip()) < 12:
                bad.append(f"{row['unit_id']} {name}: rule too short ({rule!r})")
    assert not bad, "non-explicit rules:\n" + "\n".join(bad)
    owner = _text(OWNER)
    assert "Decidability" in owner or "decidability" in owner, (
        "the owner page must state the decidability rule"
    )

# ---------------------------------------------------------------------------
# US4 (T034) — internal programmatic-contract declarations
# ---------------------------------------------------------------------------

CONTRACT_HEADING = "## Programmatic Contract"
CONTRACT_FIELD_RE = re.compile(
    r"^-\s*`(invocation|inputs|outputs|failure|human_entry)`\s*:\s*(.+?)\s*$", re.M)
INTERNAL_FIELDS = ("invocation", "inputs", "outputs", "failure", "human_entry")


def _internal_rows():
    return [row for row in _inventory_rows() if row["classification"] == "internal"]


def _contract_block(text: str) -> str:
    match = re.search(r"^## Programmatic Contract\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1) if match else ""


def _contract_fields(block: str):
    return {m.group(1): m.group(2) for m in CONTRACT_FIELD_RE.finditer(block)}


def test_internal_contract_blocks_present():
    """C-401: every internal surface carries exactly one Programmatic Contract block."""
    rows = _internal_rows()
    assert len(rows) >= 43, f"the internal surface set shrank: {len(rows)}"
    bad = []
    for row in rows:
        text = _text(ROOT / row["path"])
        count = len(re.findall(r"^## Programmatic Contract\s*$", text, re.M))
        if count != 1:
            bad.append(f"{row['unit_id']} ({row['path']}): heading count {count}")
    assert not bad, "internal surfaces without exactly one contract block:\n" + "\n".join(bad)


def test_contract_fields_or_standard_pointer():
    """C-402: the block declares invocation / inputs / outputs / failure."""
    bad = []
    for row in _internal_rows():
        fields = _contract_fields(_contract_block(_text(ROOT / row["path"])))
        absent = [name for name in INTERNAL_FIELDS if name not in fields]
        if absent:
            bad.append(f"{row['unit_id']}: missing {absent}")
    assert not bad, "incomplete contract blocks:\n" + "\n".join(bad)


def test_human_entry_resolves_or_none():
    """C-403: `human_entry` is an existing `/speckit.<stem>` or the literal `none`."""
    bad = []
    for row in _internal_rows():
        value = _contract_fields(_contract_block(_text(ROOT / row["path"]))).get("human_entry", "")
        if value.startswith("`/speckit."):
            stem = value.split("/speckit.", 1)[1].rstrip("`")
            if not (ROOT / "templates" / "commands" / f"{stem}.md").is_file():
                bad.append(f"{row['unit_id']}: {value!r} names no command template")
        elif "none" in value.lower():
            continue
        else:
            bad.append(f"{row['unit_id']}: human_entry {value!r} is neither resolvable nor `none`")
    assert not bad, "unresolvable human entries:\n" + "\n".join(bad)


# ---------------------------------------------------------------------------
# US5 (T039) — documentation presentation projections
# ---------------------------------------------------------------------------

DOCS_DIR = ROOT / "docs" / "reference" / "commands"
SPEC_DOC = ROOT / "docs" / "reference" / "skills" / "specification.md"
FACING_RE = re.compile(r"^\*\*接口面向 \(Facing\)\*\*: `(external|internal)`", re.M)
# Plan PA9: the two pre-existing missing command docs are disclosed, never repaired here.
DISCLOSED_MISSING_DOCS = {"measure", "status"}


def _frontmatter(text: str) -> str:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return ""
    body = []
    for line in lines[1:]:
        if line.strip() == "---":
            break
        body.append(line)
    return "\n".join(body)


def _template_classification(stem: str) -> str:
    frontmatter = _frontmatter(_text(ROOT / "templates" / "commands" / f"{stem}.md"))
    match = re.search(r"^classification:\s*(\S+)\s*$", frontmatter, re.M)
    assert match, f"template {stem} carries no classification marker"
    return match.group(1)


def test_docs_projection_drift():
    """C-111: each existing command doc presents a facing line equal to its source marker."""
    assert "**接口面向 (Facing)**" in _text(OWNER), (
        "the owner page must declare the projection line form"
    )
    templates = {path.stem for path in (ROOT / "templates" / "commands").glob("*.md")}
    docs = {path.stem: path for path in DOCS_DIR.glob("*.md")}
    assert set(docs) == templates - DISCLOSED_MISSING_DOCS, (
        "the doc set must be the template set minus the disclosed missing docs; delta: "
        f"{sorted((set(docs) ^ (templates - DISCLOSED_MISSING_DOCS)))}"
    )
    bad = []
    for stem in sorted(docs):
        text = _text(docs[stem])
        values = FACING_RE.findall(text)
        if len(values) != 1:
            bad.append(f"{stem}.md: {len(values)} facing lines")
            continue
        expected = _template_classification(stem)
        if values[0] != expected:
            bad.append(f"{stem}.md: presented {values[0]!r} vs source {expected!r}")
    assert not bad, "documentation projection drift:\n" + "\n".join(bad)


def test_internal_docs_presentation():
    """C-409: documentation presenting an internal surface states its machine-facing nature
    and the human-entry rule, and never teaches a usage block as the human experience."""
    text = _text(SPEC_DOC)
    flat = re.sub(r"\s+", " ", text)
    for anchor in ("machine-facing", "human_entry", "`none`",
                   "MUST NOT teach a usage block", "human entry"):
        assert anchor in flat, f"{SPEC_DOC.name} lacks the internal-presentation anchor {anchor!r}"
