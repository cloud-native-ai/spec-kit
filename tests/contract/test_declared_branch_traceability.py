"""Contract tests for contracts/gate-reading.contract.md (C-201…C-207) and
contracts/containment-guards.contract.md (C-301…C-308) — Feature 118.

Guards pinned here (tasks T006/T015/T018/T019):

* the owner skill's Step 0 entry-baseline capture and its Step 8 declared-branch reading
  bullet (single declaration, exact marker);
* the verification template's reading slots (baseline_tree_clean, the three DM-006 keys,
  section placement between the SC rows and Joint acceptance);
* the allowed-set drift guard: the mirror-closure fan-out derived from the engine's
  ``MIRROR_PAIRS`` plus the literal-pinned non-mirror additions, compared against the
  implement entry baseline recorded in this feature's ``verification.md``;
* the preserved existing gate literals (strike count, name-level comparison, closure call,
  void rule) and the byte parity of every edited source with its installed mirror.

Red-first (Feature 118 tasks T006/T007): authored BEFORE the owner-text/template edits, so
every case fails with an explicit "reading marker missing" / "slot missing" message.

The containment comparison is baseline-scoped by contract (C-303/C-304): the entry baseline
is read from ``verification.md`` § Baseline — the A-04 single carrier — never re-typed here.
"""
from __future__ import annotations

import importlib.util
import re
import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills" / "internal" / "implement-feature" / "SKILL.md"
SKILL_MIRROR = ROOT / ".specify" / "skills" / "internal" / "implement-feature" / "SKILL.md"
TEMPLATE = ROOT / "templates" / "verification-log-template.md"
TEMPLATE_MIRROR = ROOT / ".specify" / "templates" / "verification-log-template.md"
CHECKER = ROOT / "scripts" / "python" / "declared-branch-check.py"
CHECKER_MIRROR = ROOT / ".specify" / "scripts" / "python" / "declared-branch-check.py"
COMMAND = ROOT / "templates" / "commands" / "implement.md"
FEATURE_DIR = ROOT / ".specify" / "specs" / "118-implement-branch-traceability"
VERIFICATION = FEATURE_DIR / "verification.md"

#: The single declaration marker in the owner skill (C-304(c): exactly once). The bilingual
#: form is deliberately distinct from the plain section name the bullet cites, so the
#: reference to `verification.md` § <section> is not a second declaration.
READING_MARKER = "Declared-branch traceability reading (声明分支追溯读数)"
#: The reading section's name as the template heading and the skill's § reference carry it.
READING_SECTION = "Declared-branch traceability reading"
READING_KEYS = (
    "declared_branch_counts=",
    "declared_branch_untraceable=",
    "declared_branch_inventory=",
)
MIRRORED_SOURCES = {
    "skills/internal/implement-feature/SKILL.md":
        ".specify/skills/internal/implement-feature/SKILL.md",
    "templates/verification-log-template.md":
        ".specify/templates/verification-log-template.md",
    "scripts/python/declared-branch-check.py":
        ".specify/scripts/python/declared-branch-check.py",
}
NEW_TEST_FILES = (
    "tests/contract/test_declared_branch_traceability.py",
    "tests/contract/test_declared_branch_check.py",
)
FIXTURE_TOPIC = "tests/fixtures/declared-branch-traceability/"
OVERLAY_NAMES = (
    "unanchored", "anchored", "dangling-anchor", "moved", "excluded",
    "deleted", "zero-branch", "mirror-pair", "capture-dirty", "text-conditional",
)
EXISTING_SKILL_LITERALS = (
    "after **3** consecutive failed re-validations",
    "closure-acceptance-check.py",
    "comm -13",
    "void rule with its surfacing duty",
    "scripts/bash/run-tests.sh",
)
EXISTING_TEMPLATE_SECTIONS = (
    "# -- Baseline (recorded once, BEFORE any /speckit.implement work changes the tree) --",
    "# -- /speckit.implement results --",
    "# -- Success Criteria evaluation --",
    "# -- Deferred tasks (mirrors `[~]` rows in tasks.md) --",
    "# -- Free-form notes --",
)


def _skill_text():
    return SKILL.read_text(encoding="utf-8")


def _template_text():
    return TEMPLATE.read_text(encoding="utf-8")


def _step(text, number):
    match = re.search(r"(?ms)^### Step %s .*?(?=^### |\Z)" % number, text)
    assert match, "implement-feature SKILL.md lacks a Step %s section" % number
    return match.group(0)


def _marker_index(text):
    at = text.find(READING_SECTION)
    assert at != -1, (
        "the reading section %r is missing — the owner skill's Step 8 bullet and the "
        "verification template's reading section MUST both carry it (C-202/C-203, T010/T011)"
        % READING_SECTION
    )
    return at


def _baseline_commit():
    text = VERIFICATION.read_text(encoding="utf-8")
    match = re.search(r"(?m)^baseline_commit=([0-9a-f]{40})$", text)
    assert match, (
        "verification.md carries no `baseline_commit=<40-hex>` row; the containment guard "
        "reads its baseline from this single carrier (A-04/C-301)"
    )
    return match.group(1)


def _mirror_pairs():
    engine = ROOT / "scripts" / "python" / "sync-mirrors.py"
    spec = importlib.util.spec_from_file_location("_sync_mirrors_drift_guard", engine)
    assert spec is not None and spec.loader is not None, "cannot load %s" % engine
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.MIRROR_PAIRS


def _mirror_of(source_rel):
    for src_root, dst_root, _strict, _excluded in _mirror_pairs():
        if source_rel == src_root or source_rel.startswith(src_root + "/"):
            tail = source_rel[len(src_root):].lstrip("/")
            return dst_root + ("/" + tail if tail else "")
    raise AssertionError(
        "%s sits under no MIRROR_PAIRS source root — the containment guard cannot derive "
        "its fan-out (C-303(a))" % source_rel
    )


# --------------------------------------------------------------------------- #
# C-201 / C-202 — Step 0 capture, Step 8 re-derivation
# --------------------------------------------------------------------------- #

def test_step0_capture_and_step8_rederive():
    text = _skill_text()
    step0 = _step(text, 0)
    assert "baseline_commit" in step0, (
        "Step 0 MUST capture `baseline_commit` into the run's verification.md before the "
        "first task (C-201)"
    )
    assert "baseline_tree_clean" in step0, (
        "Step 0 MUST capture `baseline_tree_clean` (clean|dirty) (C-201)"
    )
    assert "verification.md" in step0 and "git status --porcelain" in step0, (
        "Step 0 MUST name the carrier (verification.md) and the cleanliness command (C-201)"
    )
    assert re.search(r"first[- ]capture failure", step0, re.I), (
        "a missing capture or dirty tree MUST be a named first-capture failure (C-201)"
    )

    step8 = _step(text, 8)
    assert READING_SECTION in step8, (
        "Step 8 MUST carry the %r bullet in its Completion Gate re-validation (C-202)"
        % READING_SECTION
    )
    assert "declared-branch-check.py" in step8, (
        "Step 8 MUST name the checker that performs collect → classify → derive (C-202)"
    )
    assert "collect" in step8 and "derive" in step8, (
        "Step 8 MUST state the collect → derive re-derivation (C-202)"
    )
    assert re.search(r"MUST NOT trust", step8), (
        "Step 8 MUST refuse earlier-round and plan-stage inventories (C-202)"
    )


# --------------------------------------------------------------------------- #
# C-203 / C-205 / C-206 — template slots and gate semantics
# --------------------------------------------------------------------------- #

def test_reading_slots_and_gate_semantics():
    template = _template_text()
    baseline_at = template.find("# -- Baseline (recorded once")
    assert baseline_at != -1, "the template's Baseline marker is missing"
    results_at = template.find("# -- /speckit.implement results --")
    baseline_section = template[baseline_at:results_at]
    assert "baseline_tree_clean=[clean|dirty]" in baseline_section, (
        "the Baseline section MUST carry the `baseline_tree_clean=[clean|dirty]` slot (T011)"
    )

    reading_at = _marker_index(template)
    sc_at = template.find("# -- Success Criteria evaluation --")
    joint_at = template.find("# -- Joint acceptance")
    assert sc_at != -1 and joint_at != -1, "the template lost an existing section marker"
    assert sc_at < reading_at < joint_at, (
        "the reading section MUST sit after the SC evaluation rows and before Joint "
        "acceptance (T011/C-306)"
    )
    reading_section = template[reading_at:joint_at]
    for key in READING_KEYS:
        assert key in reading_section, (
            "the reading section MUST carry the `%s` slot (DM-006/C-203)" % key
        )
    assert "skills/internal/implement-feature/SKILL.md" in reading_section, (
        "the reading section MUST point at the owner skill instead of restating the rules "
        "(C-306)"
    )

    step8 = _step(_skill_text(), 8)
    assert "not-evaluated" in step8, (
        "Step 8 MUST state the not-evaluated reading shape for undecidable derivations "
        "(C-205)"
    )
    assert "declared=0" in step8, (
        "Step 8 MUST state the zero-branch present reading `declared=0 traced=0 "
        "untraceable=0` (C-206)"
    )
    assert "DM-006" in step8, (
        "Step 8 MUST cite the slot schema by its owner id instead of restating it (C-203)"
    )
    assert re.search(r"MUST NOT rewrite", step8), (
        "Step 8 MUST forbid rewriting, tightening or loosening existing gate items (C-205)"
    )


# --------------------------------------------------------------------------- #
# C-301 / C-303 / C-304(a)(b) — allowed-set drift guard
# --------------------------------------------------------------------------- #

def test_allowed_set_drift_guard():
    for source, expected_mirror in MIRRORED_SOURCES.items():
        assert (ROOT / source).is_file(), "the edited source %s is missing" % source
        assert _mirror_of(source) == expected_mirror, (
            "the MIRROR_PAIRS fan-out of %s MUST be exactly %s (C-303(a)); a different "
            "mirror path would leave the declared set unguarded"
            % (source, expected_mirror)
        )

    for rel in NEW_TEST_FILES:
        assert (ROOT / rel).is_file(), (
            "the literal-pinned new test %s is missing (C-303(b))" % rel
        )
    assert (ROOT / FIXTURE_TOPIC / "base").is_dir(), (
        "the fixture base tree under %s is missing (C-303(b))" % FIXTURE_TOPIC
    )
    for overlay in OVERLAY_NAMES:
        assert (ROOT / FIXTURE_TOPIC / overlay).is_dir(), (
            "the fixture overlay %s%s is missing (C-303(b))" % (FIXTURE_TOPIC, overlay)
        )

    baseline = _baseline_commit()
    proc = subprocess.run(
        ["git", "diff", "--name-only", baseline, "--", "tests/"],
        cwd=str(ROOT), capture_output=True, text=True,
    )
    assert proc.returncode == 0, (
        "`git diff --name-only %s -- tests/` failed: %s" % (baseline, proc.stderr)
    )
    untracked = subprocess.run(
        ["git", "ls-files", "--others", "--exclude-standard", "--", "tests/"],
        cwd=str(ROOT), capture_output=True, text=True,
    )
    assert untracked.returncode == 0, (
        "`git ls-files --others -- tests/` failed: %s" % untracked.stderr
    )
    changed = sorted({
        line for line in (proc.stdout + untracked.stdout).splitlines() if line.strip()
    })
    allowed = set(NEW_TEST_FILES)
    outside = [
        path for path in changed
        if path not in allowed and not path.startswith(FIXTURE_TOPIC)
    ]
    assert not outside, (
        "paths outside the literal-pinned allowed set appeared under tests/ against the "
        "entry baseline %s (C-303(b)/C-304(a)): %r" % (baseline, outside)
    )
    for rel in NEW_TEST_FILES:
        assert rel in changed, (
            "%s MUST appear as a new path against the entry baseline (C-303(b))" % rel
        )
    assert any(path.startswith(FIXTURE_TOPIC) for path in changed), (
        "the fixture topic MUST appear in the tests/ change set (C-303(b))"
    )


# --------------------------------------------------------------------------- #
# C-304(c) / C-305 — preserved literals and structural invariants
# --------------------------------------------------------------------------- #

def test_existing_gate_literals_preserved():
    skill = _skill_text()
    for literal in EXISTING_SKILL_LITERALS:
        assert literal in skill, (
            "the existing gate literal %r was removed or rewritten — new readings must be "
            "additive only (C-304(c)/C-308)" % literal
        )

    assert skill.count(READING_MARKER) == 1, (
        "the structural invariant `the reading marker appears exactly once in the owner "
        "skill` MUST hold (C-304(c)); found %d occurrence(s)" % skill.count(READING_MARKER)
    )

    template = _template_text()
    positions = []
    for marker in EXISTING_TEMPLATE_SECTIONS:
        at = template.find(marker)
        assert at != -1, (
            "the existing template section marker %r was removed (C-304(c)/C-308)" % marker
        )
        positions.append(at)
    assert positions == sorted(positions), (
        "the pre-existing template section order changed (C-304(c))"
    )

    step_boundaries = re.findall(r"(?m)^### Step \d+", skill)
    assert step_boundaries == [
        "### Step %d" % number for number in range(10)
    ], (
        "the skill's step sequence was altered: %r (C-308: the stage sequence stays "
        "byte-identical)" % step_boundaries
    )


# --------------------------------------------------------------------------- #
# C-305 / C-306 — single declaration and mirror parity
# --------------------------------------------------------------------------- #

def test_owner_single_declaration_and_mirror_parity():
    skill = _skill_text()
    assert skill.count(READING_MARKER) == 1, (
        "the reading obligation MUST be declared exactly once in the owner skill, found %d "
        "occurrence(s) of %r (C-306/SC-007)" % (skill.count(READING_MARKER), READING_MARKER)
    )
    template = _template_text()
    assert template.count(READING_SECTION) == 1, (
        "the template carries the reading section exactly once, found %d occurrences "
        "(C-306)" % template.count(READING_SECTION)
    )
    if COMMAND.is_file():
        command = COMMAND.read_text(encoding="utf-8")
        assert READING_SECTION not in command, (
            "the implement command template MUST NOT restate the reading; it delegates to "
            "the owner skill (C-306)"
        )

    pairs = (
        (SKILL, SKILL_MIRROR, "owner skill"),
        (TEMPLATE, TEMPLATE_MIRROR, "verification template"),
        (CHECKER, CHECKER_MIRROR, "declared-branch checker"),
    )
    for source, mirror, label in pairs:
        assert source.is_file(), "the %s source is missing: %s" % (label, source)
        assert mirror.is_file(), (
            "the %s mirror is missing: %s — regenerate it with "
            "`python3 scripts/python/sync-mirrors.py --write` (C-306/FR-007)"
            % (label, mirror)
        )
        assert source.read_bytes() == mirror.read_bytes(), (
            "the %s mirror drifted from its source: %s — regenerate with "
            "`python3 scripts/python/sync-mirrors.py --write`, never hand-edit (C-306)"
            % (label, mirror)
        )