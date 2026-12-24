"""Containment drift test — driver gate batch (Feature 119, T032 / FR-021, SC-008).

Clause map: `contracts/stability-containment.contract.md` C-601…C-607. The baseline
commit is `1d6a6a8e9` and the comparison is name-level (the frozen failed-name baseline
lives in the feature's `baseline-failed.txt`); whole-tree equality is not an obligation.

Three legs plus two side readings:

(a) the seven named guard suites are byte-identical to `git show <baseline>:<path>`;
(b) under the six source roots, `git diff --name-status <baseline>..HEAD` yields only
    the declared owner surfaces (four driver references, two gate engines, the roster);
    the derived set is self-checked non-empty, every declared path exists, mirror twins
    are byte-identical, and the working tree is clean under those roots so an
    uncommitted edit cannot pass as "no change";
(c) under `tests/`, only added files and the single declared edit
    `tests/unit/test_pre_analyze_check.py` appear;
(side) the added driver-reference text introduces zero hits of the
    `scan-confirmation-gates.py` blocking pattern (C-607).

The kill/terminate call-face containment is owned by T013's assertion in
`tests/contract/test_verifier_dispatch_death.py` and is not duplicated here.
"""

import filecmp
import importlib.util
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
BASELINE_COMMIT = "1d6a6a8e9"

SOURCE_ROOTS = ("skills/", "shared/", "scripts/", "templates/", "agents/", "src/")

DRIVER_REFERENCES = (
    "skills/external/sdd-loop-driver/references/stage-prompts.md",
    "skills/external/sdd-loop-driver/references/dispatch-recipes.md",
    "skills/external/sdd-loop-driver/references/efficiency-model.md",
    "skills/external/sdd-loop-driver/references/checkpoint-protocol.md",
)
GATE_ENGINES = (
    "skills/external/sdd-loop-driver/scripts/pre-analyze-check.py",
    "skills/external/sdd-loop-driver/scripts/audit-test-budget.py",
)
ROSTER = "shared/declarations/facts/driver-gate-roster.yaml"

DECLARED_SURFACES = set(DRIVER_REFERENCES + GATE_ENGINES + (ROSTER,))

MIRROR_TWINS = {}
for _rel in DRIVER_REFERENCES:
    MIRROR_TWINS[_rel] = ".specify/" + _rel.replace("skills/external/", "skills/", 1)
for _rel in GATE_ENGINES:
    MIRROR_TWINS[_rel] = ".specify/" + _rel.replace("skills/external/", "skills/", 1)
MIRROR_TWINS[ROSTER] = ".specify/" + ROSTER

GUARD_SUITES = (
    "tests/contract/test_sdd_loop_driver_skill.py",
    "tests/contract/test_harness_triple_structure.py",
    "tests/contract/test_sdd_loop_driver_watch_iteration.py",
    "tests/unit/test_loop_state_engine.py",
    "tests/contract/test_loop_state_contract.py",
    "tests/unit/test_audit_test_budget.py",
    "tests/contract/test_checkpoint_protocol.py",
)

DECLARED_TEST_EDIT = "tests/unit/test_pre_analyze_check.py"

# 2026-12-18 (Feature 133, 133-loop-state-recovery): two of the seven guard
# suites carry declared, disclosed updates that this 119 containment guard
# could not know when it pinned all seven byte-identical to `1d6a6a8e9`.
# Each entry is dated and names the 133 clause / commit it rests on; any
# guard suite outside this map stays under the strict byte-equality leg.
DECLARED_GUARD_UPDATES = {
    "tests/contract/test_loop_state_contract.py": (
        "2026-12-18 Feature 133 T041 / C-61 (FR-016): single-point re-pin of "
        "test_not_implemented_action_refusal_envelope; disclosed in the 133 "
        "implementation commit ca08f78d8 and verification"
    ),
    "tests/unit/test_loop_state_engine.py": (
        "2026-12-18 Feature 133 implement-repair-r1 (6f7df7bb7) C-51/C-52: "
        "fixture alignment, +2 lines ws.write_watchbeat(), assertions unchanged"
    ),
    "tests/contract/test_sdd_loop_driver_skill.py": (
        "2026-12-21 Feature 134 T074 / C-56 (FR-033): re-pin PINNED_H2_SECTIONS "
        "adds \"Delegation Declaration\" before \"Wrap-up\"; assertions unchanged; "
        "disclosed in 16db5b20e and review-repair-r1"
    ),
}

SCANNER = REPO_ROOT / "scripts" / "python" / "scan-confirmation-gates.py"

pytestmark = pytest.mark.contract


def _git(*args):
    completed = subprocess.run(["git", "-C", str(REPO_ROOT), *args],
                               capture_output=True, text=True, timeout=120)
    assert completed.returncode == 0, completed.stderr
    return completed.stdout


def _name_status(pathspecs, revision_range="%s..HEAD" % BASELINE_COMMIT):
    rows = []
    for line in _git("diff", "--name-status", revision_range, "--", *pathspecs).splitlines():
        parts = line.split("\t")
        status = parts[0]
        for path in parts[1:]:
            rows.append((status, path))
    return rows


# --------------------------------------------------------------------------- #
# Leg (a): the seven named guard suites are byte-identical to the baseline
# --------------------------------------------------------------------------- #

def test_a_the_seven_guard_suites_are_byte_identical_to_the_baseline():
    unused = set(DECLARED_GUARD_UPDATES) - set(GUARD_SUITES)
    assert not unused, (
        "declared guard update is not a named guard suite: %r" % sorted(unused))
    for rel in GUARD_SUITES:
        baseline_bytes = subprocess.run(
            ["git", "-C", str(REPO_ROOT), "show", "%s:%s" % (BASELINE_COMMIT, rel)],
            capture_output=True, timeout=120)
        assert baseline_bytes.returncode == 0, "%s missing at the baseline" % rel
        working = REPO_ROOT / rel
        assert working.is_file(), "%s missing from the working tree" % rel
        if rel in DECLARED_GUARD_UPDATES:
            assert working.read_bytes() != baseline_bytes.stdout, (
                "declared guard update has no effect versus %s: %s (%s)"
                % (BASELINE_COMMIT, rel, DECLARED_GUARD_UPDATES[rel]))
            continue
        assert working.read_bytes() == baseline_bytes.stdout, (
            "guard suite modified versus %s: %s" % (BASELINE_COMMIT, rel))


# --------------------------------------------------------------------------- #
# Leg (b): only the declared owner surfaces changed under the six source roots
# --------------------------------------------------------------------------- #

def test_b_only_declared_owner_surfaces_changed_under_the_six_source_roots():
    rows = _name_status(SOURCE_ROOTS)
    changed = {path for status, path in rows if status[0] in ("A", "M", "D", "R", "C")}
    outside = sorted(changed - DECLARED_SURFACES)
    assert outside == [], (
        "changes outside the declared owner surfaces under the six source roots: %r"
        % outside)
    derived = changed & DECLARED_SURFACES
    assert derived, (
        "no declared surface changed since %s — the containment reading would be vacuous"
        % BASELINE_COMMIT)
    for rel in sorted(DECLARED_SURFACES):
        assert (REPO_ROOT / rel).is_file(), "declared surface missing: %s" % rel
        assert (REPO_ROOT / MIRROR_TWINS[rel]).is_file(), (
            "declared surface mirror missing: %s" % MIRROR_TWINS[rel])
        assert filecmp.cmp(REPO_ROOT / rel, REPO_ROOT / MIRROR_TWINS[rel],
                           shallow=False), "mirror drift on %s" % rel


def test_b_the_working_tree_is_clean_under_the_six_source_roots():
    dirty = _git("status", "--porcelain", "--", *SOURCE_ROOTS).strip()
    assert dirty == "", (
        "an uncommitted edit under the six source roots must not pass as 'no change':\n"
        + dirty)


# --------------------------------------------------------------------------- #
# Leg (c): under tests/, only added files and the declared single edit
# --------------------------------------------------------------------------- #

def test_c_only_additions_and_the_one_declared_test_edit_appear_under_tests():
    rows = _name_status(("tests/",))
    assert rows, "the test tree carries no difference at all — the feature added no tests"
    violations = []
    for status, path in rows:
        if status.startswith("A"):
            continue
        if status.startswith("M") and path == DECLARED_TEST_EDIT:
            continue
        violations.append("%s %s" % (status, path))
    assert violations == [], (
        "tests/ carries changes beyond additions and the declared non-guard edit: %r"
        % violations)


# --------------------------------------------------------------------------- #
# Side reading (C-607): zero new blocking-pattern hits in the added driver text
# --------------------------------------------------------------------------- #

def _scanner_blocking_re():
    spec = importlib.util.spec_from_file_location("confirmation_gate_scanner", SCANNER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.BLOCKING_RE


def test_added_driver_reference_text_hits_zero_blocking_gate_patterns():
    blocking_re = _scanner_blocking_re()
    diff = _git("diff", "%s..HEAD" % BASELINE_COMMIT, "--", *DRIVER_REFERENCES)
    added = [line for line in diff.splitlines()
             if line.startswith("+") and not line.startswith("+++")]
    assert added, "the driver references gained no text — the zero-hit reading would be vacuous"
    hits = [line for line in added if blocking_re.search(line)]
    assert hits == [], (
        "the added driver text introduces blocking confirmation-gate hits: %r"
        % hits[:5])