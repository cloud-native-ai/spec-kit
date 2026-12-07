"""Contract spot-checks — checkpoint observation recurrence (Feature 119, US5 / FR-018…FR-020).

Owner text: `skills/external/sdd-loop-driver/references/checkpoint-protocol.md`
§ Observations and recurrence (the section authored at T029). Clause map:
`contracts/checkpoint-recurrence.contract.md` C-501…C-509.

The section must exist as one new `##` section — never a sixth agenda part — and must
declare the entry shape, the identity rule once, the counting scope, the legacy reading,
the disposition obligation with its validity predicate, and the advisory report rows in
one shared shape. The five agenda parts, the rollback sentence, `SKILL.md` and the
existing protocol guard stay byte-identical. The seeded walkthrough lives in
`tests/integration/test_checkpoint_recurrence_flow.py`.
"""

import re
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
PROTOCOL = (
    REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "references"
    / "checkpoint-protocol.md"
)
SKILL = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "SKILL.md"
EXISTING_GUARD = REPO_ROOT / "tests" / "contract" / "test_checkpoint_protocol.py"

BASELINE_COMMIT = "1d6a6a8e9"

HEADING = "## Observations and recurrence (119)"

FIVE_PARTS = (
    "### 1. Artifact verification",
    "### 2. Goal progress",
    "### 3. Team configuration review",
    "### 4. Concurrency and roster decision for the next stage",
    "### 5. Direction audit",
)

ROLLBACK = (
    "**Rollback**: at the next checkpoint, revert the prior change when U4 fails, "
    "new test failures appear versus the stage baseline, `retries_package` increases "
    "by at least two, or `parallelism_efficiency` drops by at least 30 percent."
)

pytestmark = pytest.mark.contract


def _protocol_text():
    return PROTOCOL.read_text(encoding="utf-8")


def _section():
    text = _protocol_text()
    start = re.search(r"(?m)^" + re.escape(HEADING) + r"\s*$", text)
    assert start, "the new `##` section is missing: %r" % HEADING
    tail = text[start.end():]
    nxt = re.search(r"(?m)^##\s+", tail)
    block = tail[: nxt.start()] if nxt else tail
    return re.sub(r"\s+", " ", block)


def _git_empty(*paths):
    completed = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "diff", "--stat", BASELINE_COMMIT, "--", *paths],
        capture_output=True, text=True, timeout=120)
    assert completed.returncode == 0, completed.stderr
    return completed.stdout.strip()


# --------------------------------------------------------------------------- #
# C-501: one new `##` section, never a sixth agenda part; five parts unchanged
# --------------------------------------------------------------------------- #

def test_the_section_is_a_new_h2_after_the_published_state_check_not_a_sixth_part():
    text = _protocol_text()
    assert not re.search(r"(?m)^###\s+Observations and recurrence", text), (
        "the section must not be an `###` agenda part")
    published = text.index("## The published-state check (5b)")
    section_at = text.index(HEADING)
    rules_at = text.index("\n## Rules")
    assert published < section_at < rules_at, (
        "the section must sit after the published-state check and before ## Rules")
    assert "not a sixth agenda part" in _section()
    headings = [line for line in text.splitlines() if line.startswith("### ")]
    assert [heading.split()[1] for heading in headings[:5]] == ["1.", "2.", "3.", "4.", "5."]
    for part in FIVE_PARTS:
        assert part in text, "an agenda part moved: %r" % part
    assert ROLLBACK in text, "the rollback sentence changed"


# --------------------------------------------------------------------------- #
# C-501 / C-502: entry shape and the identity rule declared once
# --------------------------------------------------------------------------- #

def test_the_entry_shape_and_identity_rule_are_declared_once():
    section = _section()
    for field_name in ("`statement`", "`framework_location`", "`recurrence:`",
                       "`disposition`", "`evidence`"):
        assert field_name in section, "entry field missing: %r" % field_name
    assert section.count("**Identity (declared once, here).**") == 1
    for token in ("trimmed", "internal whitespace collapsed to one space",
                  "compared case-sensitively", "framework location are equal"):
        assert token in section, "identity token missing: %r" % token


# --------------------------------------------------------------------------- #
# C-503 / C-504: counting scope and legacy readings
# --------------------------------------------------------------------------- #

def test_counting_scope_and_legacy_readings_are_declared():
    section = _section()
    assert "own checkpoint sequence" in section
    assert "counting from 1" in section
    assert "never auto-accumulated" in section
    assert "reads as recurrence = 1" in section
    assert "never rewritten" in section
    assert "free-text" in section


# --------------------------------------------------------------------------- #
# C-505 / C-507: disposition obligation, validity predicate, storage reuse
# --------------------------------------------------------------------------- #

def test_the_disposition_obligation_and_validity_predicate_are_stated():
    section = _section()
    for token in ("`promoted <id>`", "`parked <todo path>`",
                  "`none` is legal only at recurrence = 1",
                  "resolve to an existing register row", "must exist",
                  "`.specify/register.md`", "`.specify/todo/`",
                  "`<PREFIX>-<feature>-NN`", "`REC-119-NN`",
                  "no new store, scheduler or second ledger"):
        assert token in section, "disposition token missing: %r" % token


# --------------------------------------------------------------------------- #
# C-506: advisory report rows, one shared shape, naming the observation
# --------------------------------------------------------------------------- #

def test_report_rows_are_advisory_and_share_one_shape():
    section = _section()
    assert "The next U4 checkpoint step" in section
    assert "`<statement> — <problem>`" in section
    assert "malformed entry" in section
    assert "same row shape" in section
    assert "advisory" in section
    assert "do not block the stage advance" in section
    assert "sentinel judgment" in section


# --------------------------------------------------------------------------- #
# C-508 / C-509: SKILL.md untouched; the existing protocol guard untouched
# --------------------------------------------------------------------------- #

def test_skill_md_and_the_existing_protocol_guard_are_byte_identical():
    assert _git_empty("skills/external/sdd-loop-driver/SKILL.md") == "", (
        "SKILL.md must not be edited by this feature")
    assert _git_empty("tests/contract/test_checkpoint_protocol.py") == "", (
        "the existing protocol guard must stay byte-identical")