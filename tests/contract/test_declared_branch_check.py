"""Contract tests for contracts/checker-interface.contract.md — C-101…C-112 (Feature 118).

Subject: ``scripts/python/declared-branch-check.py`` — the deterministic declared-branch
checker. Every assertion below drives the checker through its real calling surface
(``collect`` / ``derive`` as a subprocess), never a regex of its internals: a second copy of
the parser would be a second answer to the same question.

Red-first (Feature 118 tasks T005/T007): this module is authored BEFORE the checker exists,
so every case opens with ``_require_checker`` and fails with the missing-checker behaviour's
own name and message — never with an index error or a traceback about a missing file.

Fixture map (``tests/fixtures/declared-branch-traceability/``, tasks T002/T004):

======================  ======================================================================
overlay                 shape / expected reading
======================  ======================================================================
``unanchored``          one added code branch, ledger cites no anchor → exit 1, untraceable 1
``anchored``            same branch, ledger cites a resolvable anchor → exit 0, traced 1
``dangling-anchor``     same branch, ledger cites ``FR-999`` (undefined) → unresolvable, exit 1
``moved``               one added branch classified ``moved`` → outside the three counts
``excluded``            a comment line matching the over-approximate family → excluded row
``deleted``             a deleted path plus a binary and an undeclared extension → skipped_files
``zero-branch``         an edit without any branch pattern → declared=0 traced=0 untraceable=0
``mirror-pair``         a source and its ``.specify`` mirror both changed → source counted once
``capture-dirty``       ``baseline_tree_clean=dirty`` → exit 2, named first-capture failure
``text-conditional``    two Markdown conditional-rule lines → pattern_family text-conditional
======================  ======================================================================
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / "scripts" / "python" / "declared-branch-check.py"
CHECKER_MIRROR = ROOT / ".specify" / "scripts" / "python" / "declared-branch-check.py"
FIXTURES = ROOT / "tests" / "fixtures" / "declared-branch-traceability"
BASE = FIXTURES / "base"
FEATURE_REL = "spec"
LEDGER_REL = "spec/test-evidence/declared-branch-classifications.json"
INVENTORY_REL = "spec/test-evidence/declared-branches.json"
LEDGER_SCHEMA = "declared-branch-classifications/1"
INVENTORY_SCHEMA = "declared-branches/1"
CANDIDATE_ID_RE = re.compile(r"^DB-[0-9a-f]{12}$")


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #

def _require_checker(behaviour):
    """Red-first gate: every case names the behaviour it cannot verify yet."""
    assert CHECKER.is_file(), (
        "the declared-branch checker is missing at scripts/python/declared-branch-check.py; "
        "cannot verify %s yet (contract C-101…C-112 lands with tasks T008/T009)" % behaviour
    )


def _run(*args, cwd=None):
    return subprocess.run(
        [sys.executable, str(CHECKER), *args],
        capture_output=True,
        text=True,
        cwd=str(cwd or ROOT),
    )


def _git(repo, *args):
    proc = subprocess.run(["git", *args], cwd=str(repo), capture_output=True, text=True)
    assert proc.returncode == 0, "git %s failed: %s" % (" ".join(args), proc.stderr)
    return proc.stdout


def _make_repo(tip):
    """A fresh git repo holding the fixture base; returns (repo, baseline_commit).

    The entry baseline is the base commit; the run's verification.md then records that SHA as
    an uncommitted change — exactly the A-04 shape (the row lands before the first task and is
    part of the run, not of the baseline).
    """
    repo = tip / "repo"
    shutil.copytree(BASE, repo)
    _git(repo, "init", "-q")
    _git(repo, "config", "user.email", "fixture@example.invalid")
    _git(repo, "config", "user.name", "fixture")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "fixture base")
    baseline = _git(repo, "rev-parse", "HEAD").strip()
    verification = repo / FEATURE_REL / "verification.md"
    verification.write_text(
        verification.read_text().replace("@BASELINE_COMMIT@", baseline)
    )
    return repo, baseline


def _apply_overlay(repo, name, baseline):
    """Copy one overlay over the repo; `_delete.txt` lists repo-relative paths to remove."""
    overlay = FIXTURES / name
    assert overlay.is_dir(), "fixture overlay missing: %s" % overlay
    for path in sorted(overlay.rglob("*")):
        if path.is_dir() or path.name == "_delete.txt":
            continue
        target = repo / path.relative_to(overlay)
        target.parent.mkdir(parents=True, exist_ok=True)
        data = path.read_bytes()
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            target.write_bytes(data)
            continue
        target.write_text(text.replace("@BASELINE_COMMIT@", baseline))
    delete_list = overlay / "_delete.txt"
    if delete_list.is_file():
        for rel in delete_list.read_text().split():
            _git(repo, "rm", "-q", "--", rel)


def _collect(repo, baseline):
    _require_checker("candidate enumeration and skipped_files[] derivation")
    proc = _run("collect", "--repo", str(repo), "--feature-dir", FEATURE_REL,
                "--baseline", baseline)
    assert proc.returncode == 0, (
        "collect exited %d\nstdout:\n%s\nstderr:\n%s"
        % (proc.returncode, proc.stdout, proc.stderr)
    )
    return json.loads(proc.stdout)


def _one_candidate(repo, baseline):
    candidates = _collect(repo, baseline)["candidates"]
    assert len(candidates) == 1, (
        "expected exactly one candidate on this fixture, got %d: %r"
        % (len(candidates), candidates)
    )
    return candidates[0]


def _new_entry(candidate_id, anchors, reason="adds one behavioral branch to the demo subject",
               justification="The branch realizes the fixture's declared demo behavior."):
    return {
        "candidate_id": candidate_id,
        "classification": "new",
        "reason": reason,
        "justification": justification,
        "anchors": list(anchors),
    }


def _write_ledger(repo, entries):
    path = repo / LEDGER_REL
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(
        {"schema": LEDGER_SCHEMA, "entries": entries}, indent=2, sort_keys=True))


def _derive(repo, baseline):
    _require_checker("ledger validation, anchor resolution and the inventory write")
    return _run("derive", "--repo", str(repo), "--feature-dir", FEATURE_REL,
                "--baseline", baseline)


def _inventory(repo):
    path = repo / INVENTORY_REL
    assert path.is_file(), "the inventory was not written at %s" % path
    return json.loads(path.read_text())


def _reading_line(stdout, key):
    prefix = key + "="
    matches = [line for line in stdout.splitlines() if line.startswith(prefix)]
    assert matches, "the derive reading carries no `%s` line; stdout:\n%s" % (key, stdout)
    return matches[0][len(prefix):]


def _comparable(inventory):
    return {key: value for key, value in inventory.items() if key != "generated_at"}


# --------------------------------------------------------------------------- #
# C-101 / C-102 / C-111 — CLI surface, mirror discipline, exit codes
# --------------------------------------------------------------------------- #

def test_cli_surface_and_exit_codes(tmp_path):
    _require_checker("the CLI surface (-h/--version/label body, undeclared-option rejection) "
                     "and the 0/1/2 exit-code semantics")

    help_proc = _run("-h")
    assert help_proc.returncode == 0, help_proc.stderr
    body = help_proc.stdout
    for label in ("usage", "options", "side-effects:", "exit-codes:"):
        assert label in body, "the help body MUST carry the `%s` label (C-102):\n%s" % (label, body)

    version_proc = _run("--version")
    assert version_proc.returncode == 0, version_proc.stderr
    lines = version_proc.stdout.strip().splitlines()
    assert len(lines) == 1 and "declared-branch-check.py" in lines[0], (
        "--version MUST print one machine-readable identity line (C-102), got: %r" % lines
    )

    bogus = _run("--bogus-option")
    assert bogus.returncode == 2, (
        "an undeclared option MUST exit non-zero before any action (C-102), got %d"
        % bogus.returncode
    )
    assert "unrecognized option" in (bogus.stderr + bogus.stdout), (
        "the undeclared-option rejection MUST be identifiable (C-102):\n%s\n%s"
        % (bogus.stdout, bogus.stderr)
    )

    assert CHECKER_MIRROR.is_file(), (
        "the installed mirror .specify/scripts/python/declared-branch-check.py is missing "
        "(C-101: regenerate it with sync-mirrors.py --write, never hand-write it)"
    )
    assert CHECKER.read_bytes() == CHECKER_MIRROR.read_bytes(), (
        "source and mirror differ (C-101): regenerate the mirror with "
        "`python3 scripts/python/sync-mirrors.py --write`"
    )

    green_repo, green_base = _make_repo(tmp_path / "green")
    _apply_overlay(green_repo, "anchored", green_base)
    green_cand = _one_candidate(green_repo, green_base)
    _write_ledger(green_repo, [_new_entry(green_cand["candidate_id"], ["FR-001"])])
    green = _derive(green_repo, green_base)
    assert green.returncode == 0, (
        "a traced reading MUST exit 0 (C-111), got %d\n%s\n%s"
        % (green.returncode, green.stdout, green.stderr)
    )

    red_repo, red_base = _make_repo(tmp_path / "red")
    _apply_overlay(red_repo, "unanchored", red_base)
    red_cand = _one_candidate(red_repo, red_base)
    _write_ledger(red_repo, [_new_entry(red_cand["candidate_id"], [])])
    red = _derive(red_repo, red_base)
    assert red.returncode == 1, (
        "an untraceable reading MUST exit 1 (C-111), got %d\n%s\n%s"
        % (red.returncode, red.stdout, red.stderr)
    )
    assert (red_repo / INVENTORY_REL).is_file(), (
        "exit 1 MUST still write the inventory (C-111)"
    )

    dirty_repo, dirty_base = _make_repo(tmp_path / "dirty")
    _apply_overlay(dirty_repo, "capture-dirty", dirty_base)
    _write_ledger(dirty_repo, [])
    cannot = _derive(dirty_repo, dirty_base)
    assert cannot.returncode == 2, (
        "an undecidable derivation MUST exit 2 (C-111), got %d\n%s\n%s"
        % (cannot.returncode, cannot.stdout, cannot.stderr)
    )


# --------------------------------------------------------------------------- #
# C-103…C-106 — candidate enumeration, stable ids, skipped files
# --------------------------------------------------------------------------- #

def test_candidate_enumeration_and_id_stability(tmp_path):
    _require_checker("candidate enumeration, stable candidate ids and skipped_files[]")

    repo, baseline = _make_repo(tmp_path / "enum")
    _apply_overlay(repo, "unanchored", baseline)
    first = _collect(repo, baseline)
    candidates = first["candidates"]
    assert len(candidates) == 1, "expected one added branch, got %r" % candidates
    candidate = candidates[0]
    assert candidate["path"] == "src/demo.py"
    assert candidate["line"] > 0
    assert "if VALUE > 0" in candidate["snippet"]
    assert candidate["surface_class"] == "code", (
        "a .py path MUST derive surface_class=code (DM-002), got %r"
        % candidate["surface_class"]
    )
    assert candidate["pattern_family"] == "code-conditional", (
        "`if` MUST map to code-conditional (C-105), got %r" % candidate["pattern_family"]
    )
    assert CANDIDATE_ID_RE.match(candidate["candidate_id"]), (
        "the candidate id MUST be DB- + 12 lowercase hex (DM-002/I-4), got %r"
        % candidate["candidate_id"]
    )
    assert not (repo / INVENTORY_REL).exists(), "collect is read-only (C-103)"

    second = _collect(repo, baseline)
    assert second["candidates"] == first["candidates"], (
        "the same tree MUST yield the same candidate list and ids (C-106)"
    )

    text_repo, text_base = _make_repo(tmp_path / "text")
    _apply_overlay(text_repo, "text-conditional", text_base)
    text_candidates = _collect(text_repo, text_base)["candidates"]
    assert len(text_candidates) == 2, (
        "the text-conditional overlay declares exactly two conditional-rule lines, got %r"
        % text_candidates
    )
    assert {c["pattern_family"] for c in text_candidates} == {"text-conditional"}
    assert all(c["surface_class"] == "text" for c in text_candidates), (
        "a .md path MUST derive surface_class=text (DM-002)"
    )
    keys = [(c["path"], c["line"], c["candidate_id"]) for c in text_candidates]
    assert keys == sorted(keys), "candidates MUST be ordered by (path, line, candidate_id) (C-106)"

    skip_repo, skip_base = _make_repo(tmp_path / "skips")
    _apply_overlay(skip_repo, "deleted", skip_base)
    skipped_payload = _collect(skip_repo, skip_base)
    assert skipped_payload["candidates"] == [], (
        "a deletion, a binary and an undeclared extension yield no candidate, got %r"
        % skipped_payload["candidates"]
    )
    skipped = {item["path"]: item["skip_reason"] for item in skipped_payload["skipped_files"]}
    assert skipped == {
        "src/blob.bin": "binary",
        "src/demo.py": "deleted",
        "src/notes.txt": "undeclared-extension",
    }, "skipped_files MUST name each skip with its declared reason (C-104/DM-004), got %r" % skipped


# --------------------------------------------------------------------------- #
# C-107 / C-108 / C-109 — ledger coverage, anchor resolution, counting
# --------------------------------------------------------------------------- #

def test_ledger_coverage_and_anchor_resolution(tmp_path):
    _require_checker("ledger coverage validation and existence-based anchor resolution")

    repo, baseline = _make_repo(tmp_path / "anchors")
    _apply_overlay(repo, "anchored", baseline)
    candidate_id = _one_candidate(repo, baseline)["candidate_id"]

    for token, kind in (("FR-001", "fr"), ("C-101", "clause"), ("DM-001", "data-model")):
        _write_ledger(repo, [_new_entry(candidate_id, [token])])
        proc = _derive(repo, baseline)
        assert proc.returncode == 0, (
            "the %s anchor %s MUST resolve by existence (C-108), got %d\n%s\n%s"
            % (kind, token, proc.returncode, proc.stdout, proc.stderr)
        )
        inventory = _inventory(repo)
        assert inventory["counts"] == {"declared": 1, "traced": 1, "untraceable": 0}
        anchor = inventory["new_rows"][0]["anchors"][0]
        assert (anchor["token"], anchor["kind"], anchor["resolved"]) == (token, kind, True), (
            "the resolved anchor MUST carry its kind and resolution (DM-005), got %r" % anchor
        )

    _write_ledger(repo, [_new_entry(candidate_id, ["FR-001"], justification="")])
    missing_justification = _derive(repo, baseline)
    assert missing_justification.returncode == 2, (
        "a `new` row without justification MUST be an input error (C-107)"
    )
    assert "justification" in (missing_justification.stderr + missing_justification.stdout)

    entry_without_anchors = _new_entry(candidate_id, ["FR-001"])
    del entry_without_anchors["anchors"]
    _write_ledger(repo, [entry_without_anchors])
    missing_key = _derive(repo, baseline)
    assert missing_key.returncode == 2, (
        "a `new` row without the anchors key MUST be an input error (C-107/DM-003)"
    )
    assert "anchors" in (missing_key.stderr + missing_key.stdout)

    _write_ledger(repo, [_new_entry("DB-000000000000", ["FR-001"])])
    unknown_id = _derive(repo, baseline)
    assert unknown_id.returncode == 2, (
        "an unknown candidate id MUST be an input error naming it (C-107)"
    )

    _write_ledger(repo, [])
    missing_entry = _derive(repo, baseline)
    assert missing_entry.returncode == 2, (
        "a candidate without a ledger entry MUST be an input error (C-107)"
    )
    assert candidate_id in (missing_entry.stderr + missing_entry.stdout), (
        "the unclassified candidate MUST be named, never silently dropped (C-107)"
    )

    _write_ledger(repo, [_new_entry(candidate_id, ["FR-999"])])
    dangling = _derive(repo, baseline)
    assert dangling.returncode == 1, "a dangling anchor MUST read untraceable (C-109)"
    inventory = _inventory(repo)
    assert inventory["counts"] == {"declared": 1, "traced": 0, "untraceable": 1}
    unresolved = inventory["untraceable"][0]["unresolved_anchors"]
    assert [(a["token"], a["kind"], a["resolved"]) for a in unresolved] == [
        ("FR-999", "unresolvable", False),
    ], "the cited-but-unresolvable anchor MUST be named beside its row (C-108/DM-005)"

    zero_repo, zero_base = _make_repo(tmp_path / "zero")
    _apply_overlay(zero_repo, "zero-branch", zero_base)
    assert _collect(zero_repo, zero_base)["candidates"] == []
    _write_ledger(zero_repo, [])
    zero = _derive(zero_repo, zero_base)
    assert zero.returncode == 0
    assert _reading_line(zero.stdout, "declared_branch_counts") == (
        "declared=0 traced=0 untraceable=0"
    ), "zero new branches is a PRESENT reading (I-9/C-206), got stdout:\n%s" % zero.stdout
    assert _inventory(zero_repo)["counts"] == {
        "declared": 0, "traced": 0, "untraceable": 0,
    }


def test_moved_and_excluded_rows(tmp_path):
    _require_checker("`moved`/`excluded` rows staying outside the three counts")

    moved_repo, moved_base = _make_repo(tmp_path / "moved")
    _apply_overlay(moved_repo, "moved", moved_base)
    moved_id = _one_candidate(moved_repo, moved_base)["candidate_id"]
    _write_ledger(moved_repo, [{
        "candidate_id": moved_id,
        "classification": "moved",
        "reason": "the render conditional was relocated without a behavior change",
    }])
    moved = _derive(moved_repo, moved_base)
    assert moved.returncode == 0, (
        "a fully classified moved row reads green (C-206), got %d\n%s\n%s"
        % (moved.returncode, moved.stdout, moved.stderr)
    )
    moved_inventory = _inventory(moved_repo)
    assert [row["candidate_id"] for row in moved_inventory["moved_rows"]] == [moved_id], (
        "the moved row MUST be listed separately (C-206/DM-004)"
    )
    assert moved_inventory["counts"] == {"declared": 0, "traced": 0, "untraceable": 0}, (
        "moved rows MUST NOT enter the three counts (I-3/C-109)"
    )
    assert moved_inventory["untraceable"] == []

    excluded_repo, excluded_base = _make_repo(tmp_path / "excluded")
    _apply_overlay(excluded_repo, "excluded", excluded_base)
    excluded_id = _one_candidate(excluded_repo, excluded_base)["candidate_id"]
    _write_ledger(excluded_repo, [{
        "candidate_id": excluded_id,
        "classification": "excluded",
        "reason": "comment prose matches the over-approximate family; no behavioral branch",
    }])
    excluded = _derive(excluded_repo, excluded_base)
    assert excluded.returncode == 0
    excluded_inventory = _inventory(excluded_repo)
    assert [row["candidate_id"] for row in excluded_inventory["excluded_rows"]] == [excluded_id]
    assert excluded_inventory["counts"] == {"declared": 0, "traced": 0, "untraceable": 0}


# --------------------------------------------------------------------------- #
# C-110 / C-112 — inventory regeneration determinism, first-capture failure
# --------------------------------------------------------------------------- #

def test_inventory_determinism_and_capture_failure(tmp_path):
    _require_checker("wholesale inventory regeneration determinism and the first-capture failure")

    repo, baseline = _make_repo(tmp_path / "determinism")
    _apply_overlay(repo, "anchored", baseline)
    candidate_id = _one_candidate(repo, baseline)["candidate_id"]
    _write_ledger(repo, [_new_entry(candidate_id, ["C-101"])])
    assert _derive(repo, baseline).returncode == 0
    first = _inventory(repo)
    assert first["schema"] == INVENTORY_SCHEMA, (
        "the inventory schema MUST be %r (C-110/DM-004), got %r"
        % (INVENTORY_SCHEMA, first.get("schema"))
    )
    assert first["baseline_commit"] == baseline
    assert first["feature"] == "spec"
    assert _derive(repo, baseline).returncode == 0
    second = _inventory(repo)
    assert _comparable(first) == _comparable(second), (
        "two derives on the same tree MUST produce an identical comparable projection "
        "(all fields except generated_at — C-110/SC-003)"
    )

    dirty_repo, dirty_base = _make_repo(tmp_path / "dirty")
    _apply_overlay(dirty_repo, "capture-dirty", dirty_base)
    _write_ledger(dirty_repo, [])
    dirty = _derive(dirty_repo, dirty_base)
    assert dirty.returncode == 2, (
        "a dirty entry baseline is a first-capture failure at exit 2 (C-112), got %d"
        % dirty.returncode
    )
    output = dirty.stdout + dirty.stderr
    assert "first-capture-failure" in output, (
        "the failure MUST be named `first-capture-failure` (C-112):\n%s" % output
    )
    assert _reading_line(dirty.stdout, "declared_branch_counts").startswith("not-evaluated ("), (
        "an undecidable derivation MUST read not-evaluated, never zero counts (C-205/DM-006)"
    )
    assert "declared=0" not in dirty.stdout
    assert not (dirty_repo / INVENTORY_REL).exists(), (
        "a first-capture failure MUST NOT emit an inventory posing as a reading (C-112)"
    )

    missing_repo, missing_base = _make_repo(tmp_path / "missing")
    verification = missing_repo / FEATURE_REL / "verification.md"
    verification.write_text("\n".join(
        line for line in verification.read_text().splitlines()
        if not line.startswith("baseline_commit=")
    ) + "\n")
    _write_ledger(missing_repo, [])
    missing = _derive(missing_repo, missing_base)
    assert missing.returncode == 2, (
        "a missing baseline row is a first-capture failure at exit 2 (C-112)"
    )
    assert "first-capture-failure" in (missing.stdout + missing.stderr)


# --------------------------------------------------------------------------- #
# C-104 (mirror clause) — the source counts once, never the mirror copy
# --------------------------------------------------------------------------- #

def test_mirror_deduplication_counts_source_once(tmp_path):
    _require_checker("mirror-side dedup — the paired source counts once")

    repo, baseline = _make_repo(tmp_path / "mirror")
    _apply_overlay(repo, "mirror-pair", baseline)
    payload = _collect(repo, baseline)
    paths = [candidate["path"] for candidate in payload["candidates"]]
    assert paths == ["skills/internal/demo/SKILL.md"], (
        "the source MUST count once and the mirror path MUST be excluded via MIRROR_PAIRS "
        "(C-104/US2-AC3), got %r" % paths
    )
    candidate_id = payload["candidates"][0]["candidate_id"]
    _write_ledger(repo, [_new_entry(candidate_id, ["C-102"])])
    proc = _derive(repo, baseline)
    assert proc.returncode == 0, proc.stderr
    assert _inventory(repo)["counts"] == {"declared": 1, "traced": 1, "untraceable": 0}


# --------------------------------------------------------------------------- #
# C-204 shape — untraceable rows are named, counted and never absorbed
# --------------------------------------------------------------------------- #

def test_untraceable_named_escalation(tmp_path):
    _require_checker("the named untraceable escalation (position + reason + cited anchors)")

    reason = "adds the non-positive render path"
    repo, baseline = _make_repo(tmp_path / "unanchored")
    _apply_overlay(repo, "unanchored", baseline)
    candidate = _one_candidate(repo, baseline)
    _write_ledger(repo, [_new_entry(candidate["candidate_id"], [], reason=reason)])
    proc = _derive(repo, baseline)
    assert proc.returncode == 1
    reading = _reading_line(proc.stdout, "declared_branch_untraceable")
    expected = "%s@src/demo.py:%d (%s)" % (
        candidate["candidate_id"], candidate["line"], reason,
    )
    assert reading == expected, (
        "the reading MUST name id@path:line (reason) without an anchors part when none "
        "were cited (C-204/DM-006); expected %r, got %r" % (expected, reading)
    )
    inventory = _inventory(repo)
    assert inventory["counts"] == {"declared": 1, "traced": 0, "untraceable": 1}
    row = inventory["untraceable"][0]
    assert (row["path"], row["line"]) == ("src/demo.py", candidate["line"])
    assert row["unresolved_anchors"] == []

    dangling_repo, dangling_base = _make_repo(tmp_path / "dangling")
    _apply_overlay(dangling_repo, "dangling-anchor", dangling_base)
    dangling_candidate = _one_candidate(dangling_repo, dangling_base)
    _write_ledger(dangling_repo, [_new_entry(
        dangling_candidate["candidate_id"], ["FR-999"], reason=reason)])
    dangling = _derive(dangling_repo, dangling_base)
    assert dangling.returncode == 1
    reading = _reading_line(dangling.stdout, "declared_branch_untraceable")
    expected = "%s@src/demo.py:%d (%s, anchors: FR-999)" % (
        dangling_candidate["candidate_id"], dangling_candidate["line"], reason,
    )
    assert reading == expected, (
        "the anchors part MUST be present iff the row cited unresolvable anchors "
        "(DM-006); expected %r, got %r" % (expected, reading)
    )

    green_repo, green_base = _make_repo(tmp_path / "green")
    _apply_overlay(green_repo, "anchored", green_base)
    green_id = _one_candidate(green_repo, green_base)["candidate_id"]
    _write_ledger(green_repo, [_new_entry(green_id, ["DM-001"])])
    green = _derive(green_repo, green_base)
    assert green.returncode == 0
    assert _reading_line(green.stdout, "declared_branch_untraceable") == "none", (
        "a green reading carries `none` in the untraceable slot (DM-006)"
    )