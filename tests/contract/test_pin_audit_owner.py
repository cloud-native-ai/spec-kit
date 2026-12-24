"""Contract guard: the 120 owner page's audit semantics and the two-sensor boundary.

Covers `contracts/owner-and-sensors.contract.md` C-21…C-24: the 12th face and the
`## Audit Declaration and Semantics(审计声明与语义)` section are locatable, the two
axes (Declaration Form vs the existing four-member Pin Forms closed set) are
explicitly disambiguated, the existing three closed-set tables and the counting
unit stay intact, the five non-observable surfaces and the absence statement are
stated, the static-disclosure vs runtime-adherence sensor boundary is explicit,
and the 109 carriers baseline is byte-identical (sha256 pinned from the T001
measurement).
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/pinning-definitions.md"
MIRROR_REL = ".specify/shared/definitions/pinning-definitions.md"
OWNER = ROOT / OWNER_REL
MIRROR = ROOT / MIRROR_REL
FACTS_REL = "shared/declarations/facts"
COMMANDS_DIR = ROOT / "templates" / "commands"

SECTION_HEADING = "## Audit Declaration and Semantics(审计声明与语义)"
FACE_NAME = "审计声明与语义"
ABSENCE_PHRASE = "声明缺席既非遵从也非缺陷；本审计只观测交付面"

REQUIRED_KEYS = (
    "kind", "form", "site", "sites", "owner", "theme", "consumer",
    "reason", "review", "exception", "priority",
)
LABELS = (
    "invalid-declaration", "dangling-pointer", "emphasis-incomplete",
    "emphasis-drift", "undeclared-duplicate", "second-owner", "stale-pin",
    "double-inline-conflict", "budget-exceeded", "unreadable-carrier",
)
FACT_SLUGS = (
    "pinning-declaration-kinds", "pinning-forms",
    "pinning-finding-labels", "pinning-scan-surface",
)
ENGINE_PATH = "scripts/python/pin-audit.py"

DECLARED_HEADERS = (
    "| Token | Family | Mechanism owner |",
    "| Form | Rank | Admission criterion |",
    "| ID | Anti-pattern | Symptom | Failure cause | Repair form |",
)
LAYER_TOKENS = {
    "skill-l0", "skill-l1", "skill-l2", "skill-l3",
    "instructions-ambient", "owner-page", "command-template",
}
PIN_FORMS = {"pointer", "contract-line", "executable-pin", "regenerated-copy"}
ANTI_PATTERNS = {"AP-01", "AP-02", "AP-03", "AP-04", "AP-05"}

# 109 carriers — sha256 baseline captured at T001 (2026-12-18); byte-diff must be zero.
# 138 Agent Support Rebalance updated supported instruction aliases; re-measured (2026-12-24).
PROMPT_ADHERENCE_BASELINE = {
    "shared/definitions/prompt-adherence-definitions.md":
        "3e74fa66c0f5fad02e349ec237b53b41a24115f084dd5bdc854c2b281ebb64af",
    "scripts/python/prompt-adherence.py":
        "ce0921538fdc0f797e8972e39004c356eaf35ed421555f24291ad2734039623e",
    "shared/declarations/facts/prompt-adherence-deviation-classes.yaml":
        "6f41b6848accbaa42da10e7933eca16fe1100d9a0b53ef7fbecbf828329e59e4",
    "shared/declarations/facts/prompt-adherence-layers.yaml":
        "f02f7db67ff8cda88c3ad21b1ae2530ddb96a7d3419ab59aeaa68d1704fb9aec",
    "shared/declarations/facts/prompt-adherence-reading-status.yaml":
        "2bc64db75251721fe7d6e15baa48971d625e3c0cd35cb5e926840d96b4b8430b",
    "shared/declarations/facts/prompt-adherence-signals.yaml":
        "d7752f9735f4ea5d3d9c574b32eb0f190149102b69e9735e8580023ee3cf7252",
    "shared/declarations/facts/prompt-adherence-strengths.yaml":
        "da4413ac46688cddf801493cdb46e8407b79a11d49de72d989dfcdbf7c8c105c",
}

_THRESHOLD_LITERAL = re.compile(
    r"(?i)(?:budget|threshold|预算|阈值|字节|bytes)\D{0,12}\d+|\d+\s*(?:bytes?|tokens?|kb|mb|%)")
_IDENTIFIER_TOKEN = re.compile(r"(?<![A-Za-z0-9])(?:[A-Z]{1,5}-\d+|L\d+)(?![0-9A-Za-z])")


def _owner_text() -> str:
    assert OWNER.is_file(), f"missing subject: {OWNER_REL}"
    return OWNER.read_text(encoding="utf-8")


def _section(text: str, heading: str) -> str:
    lines = text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.strip() == heading:
            start = index
            break
    assert start is not None, f"owner page misses section {heading!r}"
    end = len(lines)
    for index in range(start + 1, len(lines)):
        if lines[index].startswith("## "):
            end = index
            break
    return "\n".join(lines[start + 1:end])


def _audit_section() -> str:
    return _section(_owner_text(), SECTION_HEADING)


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _norm(cell: str) -> str:
    return cell.strip().strip("`").strip("*").strip()


def _tables(text: str) -> list[dict]:
    lines = text.splitlines()
    out = []
    index = 0
    separator = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
    while index < len(lines) - 1:
        line = lines[index]
        if line.strip().startswith("|") and separator.match(lines[index + 1]):
            rows = []
            cursor = index + 2
            while cursor < len(lines) and lines[cursor].strip().startswith("|"):
                rows.append(_cells(lines[cursor]))
                cursor += 1
            out.append({"header_line": line.strip(), "rows": rows})
            index = cursor
            continue
        index += 1
    return out


def _declared_headers(text: str) -> list[str]:
    section = _section(text, "## Counting Unit(计量单位)")
    found = []
    for line in section.splitlines():
        match = re.match(r"^- `(\|.*\|)`\s*$", line.strip())
        if match:
            found.append(match.group(1).strip())
    return found


def _threshold_hits(text: str) -> list[str]:
    hits = []
    for line in text.splitlines():
        if _THRESHOLD_LITERAL.search(_IDENTIFIER_TOKEN.sub(" ", line)):
            hits.append(line.strip())
    return hits


# --------------------------------------------------------------------------- #
# C-21 — the 120 owner page owns the audit semantics
# --------------------------------------------------------------------------- #

def test_c21_owner_declaration_lists_the_twelfth_face():
    text = _owner_text()
    declaration = _section(text, "## Owner Declaration(所有者声明)")
    numbered = [line for line in declaration.splitlines() if re.match(r"^\s*\d+\.\s", line)]
    assert len(numbered) == 12, f"expected 12 declared faces, found {len(numbered)}"
    assert FACE_NAME in declaration, f"the twelfth face {FACE_NAME!r} is not declared"
    assert any(FACE_NAME in line for line in numbered), (
        "the twelfth face must be one of the numbered owner-declaration items")


def test_c21_audit_semantics_section_is_locatable():
    section = _audit_section()
    for needle in ("<!-- pin", "-->", "path#Heading", "source-shadows-runtime",
                   "pin", "emphasis", "pointer", "inline"):
        assert needle in section, f"the audit section misses {needle!r}"
    missing_keys = [key for key in REQUIRED_KEYS if key not in section]
    assert not missing_keys, f"the audit section misses declaration keys: {missing_keys}"
    missing_labels = [label for label in LABELS if label not in section]
    assert not missing_labels, f"the audit section misses finding labels: {missing_labels}"
    assert ABSENCE_PHRASE in section, "the absence statement is missing from the audit section"


def test_c21_owner_page_names_the_engine_and_four_facts():
    text = _owner_text()
    assert ENGINE_PATH in text, f"owner page does not name the engine {ENGINE_PATH!r}"
    for slug in FACT_SLUGS:
        assert slug in text, f"owner page does not name the fact {slug!r}"


def test_c21_owner_page_and_mirror_are_byte_identical():
    assert OWNER.is_file(), f"missing subject: {OWNER_REL}"
    assert MIRROR.is_file(), f"missing subject: {MIRROR_REL}"
    assert OWNER.read_bytes() == MIRROR.read_bytes(), (
        "the owner page source and its .specify mirror are not byte-identical")


def test_c21_five_non_observable_boundaries_are_stated():
    section = _audit_section()
    concepts = (
        r"不可观测|non_observable|honest boundar",
        r"本应被钉住|should have been pinned",
        r"运行时遵守|runtime adherence",
        r"理由是否成立|reason is valid",
        r"注意力|attention",
    )
    missing = [pattern for pattern in concepts if not re.search(pattern, section)]
    assert not missing, f"the audit section misses non-observable boundaries: {missing}"


# --------------------------------------------------------------------------- #
# C-22 — two axes disambiguated; closed sets and counting unit intact
# --------------------------------------------------------------------------- #

def test_c22_two_axes_are_explicitly_disambiguated():
    section = _audit_section()
    has_declaration_axis = ("Declaration Form" in section) or ("声明形态" in section)
    has_pin_forms_axis = ("Pin Forms" in section) or ("钉形态" in section)
    assert has_declaration_axis, "the audit section must name the Declaration Form axis"
    assert has_pin_forms_axis, "the audit section must name the Pin Forms axis"
    assert re.search(
        r"不是同一轴|不同轴|并非同一轴|不互为别名|两条不同的轴|两条轴|two (different )?axes|"
        r"not the same axis", section), (
        "the audit section must state that Declaration Form and Pin Forms are not the same axis")


def test_c22_existing_closed_set_tables_and_counting_unit_intact():
    text = _owner_text()
    declared = _declared_headers(text)
    assert tuple(declared) == DECLARED_HEADERS, f"declared header rows drifted: {declared}"
    closed = {}
    for table in _tables(text):
        if table["header_line"] in set(declared):
            closed.setdefault(table["header_line"], table["rows"])
    assert set(closed) == set(declared), (
        "each declared header row must still name one of the page's own tables")
    assert [len(closed[header]) for header in DECLARED_HEADERS] == [7, 4, 5]
    keys = {_norm(row[0]) for rows in closed.values() for row in rows}
    assert keys == LAYER_TOKENS | PIN_FORMS | ANTI_PATTERNS, (
        f"the anchored closed-set key cells drifted: {sorted(keys)}")
    assert len(keys) == 16
    unit = _section(text, "## Counting Unit(计量单位)")
    assert "Pinning（钉住）" in unit and "不参与计量" in unit


def test_c22_new_audit_tables_use_distinct_headers_and_no_threshold_literals():
    section = _audit_section()
    for table in _tables(section):
        assert table["header_line"] not in DECLARED_HEADERS, (
            f"the audit section reuses a declared closed-set table header: {table['header_line']!r}")
    hits = _threshold_hits(section)
    assert not hits, f"threshold/budget literals leaked into the audit section: {hits}"
    assert "43008" not in _owner_text()


# --------------------------------------------------------------------------- #
# C-23 / C-24 — two-sensor boundary, honesty, 109 baseline
# --------------------------------------------------------------------------- #

def test_c23_c24_two_sensor_boundary_and_honesty():
    section = _audit_section()
    assert re.search(r"静态披露|交付面", section), (
        "the audit section must state the static-disclosure (delivery-surface) sensor")
    assert "运行时" in section and "prompt-adherence" in section, (
        "the audit section must name the runtime sensor owner")
    assert "shared/definitions/prompt-adherence-definitions.md" in _owner_text()
    assert re.search(r"互不外推|不外推|不互推|不得外推|不互相替代", section), (
        "the audit section must state that the two sensors do not extrapolate to each other")
    assert "声明缺席既非遵从也非缺陷" in section


def test_c23_no_second_registry_fact_or_command():
    facts_dir = ROOT / FACTS_REL
    assert facts_dir.is_dir(), f"missing subject: {FACTS_REL}/"
    facts = sorted(path.name for path in facts_dir.glob("pinning-*.yaml"))
    assert facts == sorted(f"{slug}.yaml" for slug in FACT_SLUGS), (
        f"the pinning fact surface must be exactly the four facts: {facts}")
    commands = sorted(path.name for path in COMMANDS_DIR.glob("*.md")) if COMMANDS_DIR.is_dir() else []
    assert not [name for name in commands if "pin" in name.lower()], (
        f"no new pinning command may be added: {commands}")


def test_c23_109_carriers_match_the_t001_byte_baseline():
    for rel, expected in PROMPT_ADHERENCE_BASELINE.items():
        path = ROOT / rel
        assert path.is_file(), f"missing subject: {rel}"
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        assert actual == expected, (
            f"109 carrier {rel} drifted from the T001 baseline: {actual} != {expected}")
    facts = sorted(path.name for path in (ROOT / FACTS_REL).glob("prompt-adherence-*.yaml"))
    assert len(facts) == 5, f"expected five prompt-adherence facts, found {facts}"

