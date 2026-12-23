"""Contract guard — the MIEB engine is read-only, offline and deterministic (C-27; FR-015; SC-003).

The containment claim is decided the way the contract states it: a SHA-256 hash manifest over a
sandbox tree (per file: path, digest of the bytes, size), taken by this test immediately before
and after each engine run in the same test run; the allowed diff set is **none** and zero new
files may appear. Interpreter bytecode caches are excluded **by name** — the exclusion is
asserted by its own leg, so it cannot quietly widen. Determinism is judged separately and is
**never cited as containment evidence**: containment is only ever the before/after manifest.

Legs:

- C-27 / SC-003 — ``test_no_face_changes_the_fixture_tree``: before/after manifests identical
  for the machine face, the human face and a degraded run; no row is excused.
- C-27 — ``test_the_comparator_detects_a_seeded_write``: the comparison mechanism is not blind.
- C-27 — ``test_bytecode_caches_are_excluded_by_name``: the one declared exclusion is exact.
- C-27 — ``test_a_mutant_engine_that_writes_is_caught``: the mutation drill — a copy of the
  engine with a planted write is caught by the same helper, while the unchanged engine yields
  the empty diff in the same leg.
- FR-015 — ``test_determinism_is_judged_separately_and_never_cited_as_containment`` (repeated
  runs hash-equal across both faces).
- C-27 — ``test_socket_block_holds_for_every_face`` and ``test_socket_guard_has_teeth``.
- C-27 / SC-008 — the report surface writes nothing across a machine -> human -> machine
  sequence and a seeded scenario run over both report faces; the committed fixture tree stays
  read-only.

Red-first: the engine (T017+) does not exist yet; every engine leg fails on a named assertion
about the absent subject, never on an import error (C-42).
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
ENGINE = REPO_ROOT / "scripts" / "python" / "mieb-assessment.py"
ENGINE_DIR = REPO_ROOT / "scripts" / "python"
LAYER = REPO_ROOT / "tests" / "fixtures" / "mieb" / "layer"
SCENARIOS = REPO_ROOT / "tests" / "fixtures" / "mieb" / "scenarios"

BYTECODE_DIR = "__pycache__"
BYTECODE_SUFFIXES = (".pyc", ".pyo")

#: The three run shapes a containment reading covers; each is its own subject.
FACES = ("machine", "human", "degraded")

_SOCKET_DRIVER = r'''
import runpy
import sys


def _refuse(event, _args):
    if event.startswith("socket."):
        raise RuntimeError("socket-event: " + event)


sys.addaudithook(_refuse)
_engine = sys.argv[1]
sys.argv = [_engine] + sys.argv[2:]
try:
    runpy.run_path(_engine, run_name="__main__")
except SystemExit as exc:
    raise SystemExit(0 if exc.code is None else exc.code)
'''


# --------------------------------------------------------------------------- #
# subject loaders and helpers
# --------------------------------------------------------------------------- #
def _require_engine():
    assert ENGINE.is_file(), (
        "missing subject: scripts/python/mieb-assessment.py is absent; the T011 readonly "
        "guard has no subject until the engine is authored (T017+)"
    )
    return ENGINE


def _require_layer():
    fact = LAYER / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
    assert fact.is_file(), (
        "missing subject: the fixture declaration layer is absent: %s" % fact
    )
    return LAYER


def _excluded(rel_path: Path) -> bool:
    """The one declared exclusion: interpreter bytecode caches, by name (C-27)."""
    if BYTECODE_DIR in rel_path.parts:
        return True
    return rel_path.suffix in BYTECODE_SUFFIXES


def _tree_manifest(root: Path) -> dict:
    """``{rel path: (sha256 hex, size)}`` over the tree, bytecode caches excluded."""
    manifest = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        rel = path.relative_to(root)
        if _excluded(rel):
            continue
        data = path.read_bytes()
        manifest[rel.as_posix()] = (hashlib.sha256(data).hexdigest(), len(data))
    return manifest


def _diff(before: dict, after: dict) -> dict:
    before_keys, after_keys = set(before), set(after)
    return {
        "added": sorted(after_keys - before_keys),
        "removed": sorted(before_keys - after_keys),
        "changed": sorted(
            key for key in before_keys & after_keys if before[key] != after[key]
        ),
    }


def _assert_no_diff(diff: dict, context: str) -> None:
    assert diff["added"] == [], "%s added file(s): %r (C-27: allowed diff set is none)" % (
        context, diff["added"])
    assert diff["removed"] == [], "%s removed file(s): %r" % (context, diff["removed"])
    assert diff["changed"] == [], "%s changed file(s): %r" % (context, diff["changed"])


def _sandbox(tmp_path, name="sandbox", with_layer=True):
    """A fixture tree the engine reads: declaration layer, evidence and the three inputs."""
    root = tmp_path / name
    root.mkdir()
    if with_layer:
        layer = _require_layer()
        shutil.copytree(layer / "shared", root / "shared")
    (root / "notes.md").write_text("the local notes record the defect\n", encoding="utf-8")
    inputs = root / "inputs"
    inputs.mkdir()
    user = {
        "items": [{"key": "alpha", "source": "user-message", "state": "observed"}],
        "explicit_decisions": [],
    }
    agent = {"items": [{"key": "topic-0", "source": "notes.md", "state": "observed"}]}
    candidates = [
        {
            "id": "c1",
            "category": "typo",
            "class": "correction",
            "element": "alpha",
            "change": "repair the alpha element",
            "evidence": ["notes.md"],
            "bearing": "notes.md records the defect",
        }
    ]
    (inputs / "user.json").write_text(json.dumps(user), encoding="utf-8")
    (inputs / "agent.json").write_text(json.dumps(agent), encoding="utf-8")
    (inputs / "candidates.json").write_text(json.dumps(candidates), encoding="utf-8")
    return root


def _argv(root: Path, face: str):
    argv = [
        "--user-projection", str(root / "inputs" / "user.json"),
        "--agent-projection", str(root / "inputs" / "agent.json"),
        "--candidates", str(root / "inputs" / "candidates.json"),
        "--repo", str(root),
    ]
    if face in ("machine", "degraded"):
        argv.append("--json")
    return argv


def _run(engine: Path, root: Path, face: str):
    return subprocess.run(
        [sys.executable, str(engine), *_argv(root, face)],
        cwd=str(root),
        capture_output=True,
        text=True,
    )


def _run_under_socket_block(engine: Path, root: Path, face: str):
    return subprocess.run(
        [sys.executable, "-c", _SOCKET_DRIVER, str(engine), *_argv(root, face)],
        cwd=str(root),
        capture_output=True,
        text=True,
    )


def _containment_reading(engine: Path, root: Path, face: str):
    before = _tree_manifest(root)
    proc = _run(engine, root, face)
    after = _tree_manifest(root)
    return proc, before, after, _diff(before, after)


# --------------------------------------------------------------------------- #
# C-27 / SC-003 — containment
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("face", FACES)
def test_no_face_changes_the_fixture_tree(tmp_path, face):
    engine = _require_engine()
    root = _sandbox(tmp_path, with_layer=(face != "degraded"))
    proc, before, after, diff = _containment_reading(engine, root, face)
    expected = 0 if face != "degraded" else 2
    assert proc.returncode == expected, (
        "the %s face exited %d, expected %d: %s" % (face, proc.returncode, expected, proc.stderr)
    )
    _assert_no_diff(diff, "the %s face over the fixture tree" % face)
    assert len(before) > 0 and before == after, (
        "the %s face: the before/after manifests differ" % face
    )


def test_the_comparator_detects_a_seeded_write(tmp_path):
    root = _sandbox(tmp_path)
    before = _tree_manifest(root)
    (root / "seeded-new-file.txt").write_text("seeded\n", encoding="utf-8")
    victim = root / "notes.md"
    victim.write_text(victim.read_text(encoding="utf-8") + "seeded change\n", encoding="utf-8")
    (root / "inputs" / "agent.json").unlink()

    diff = _diff(before, _tree_manifest(root))
    assert diff["added"] == ["seeded-new-file.txt"], (
        "the comparator did not report the planted file: %r" % diff
    )
    assert diff["changed"] == ["notes.md"], (
        "the comparator did not report the changed bytes: %r" % diff
    )
    assert diff["removed"] == ["inputs/agent.json"], (
        "the comparator did not report the removed file: %r" % diff
    )


def test_bytecode_caches_are_excluded_by_name(tmp_path):
    root = _sandbox(tmp_path)
    cache_dir = root / "scripts" / BYTECODE_DIR
    cache_dir.mkdir(parents=True)
    (cache_dir / "module.cpython-311.pyc").write_bytes(b"\x00cache")
    (root / "loose.pyo").write_bytes(b"\x00cache")
    (root / "kept.txt").write_text("kept\n", encoding="utf-8")

    manifest = _tree_manifest(root)
    assert not any(BYTECODE_DIR in key for key in manifest), (
        "a __pycache__ entry reached the manifest; bytecode caches are excluded by name"
    )
    assert not any(key.endswith(BYTECODE_SUFFIXES) for key in manifest), (
        "a .pyc/.pyo entry reached the manifest"
    )
    assert "kept.txt" in manifest, (
        "the exclusion skipped a non-bytecode file — the filter is wider than the contract"
    )


def test_a_mutant_engine_that_writes_is_caught(tmp_path):
    engine = _require_engine()
    root = _sandbox(tmp_path)

    _, _, _, clean_diff = _containment_reading(engine, root, "machine")
    _assert_no_diff(clean_diff, "the unchanged engine")

    mutant_dir = tmp_path / "engine"
    mutant_dir.mkdir()
    mutant_engine = mutant_dir / "mieb-assessment.py"
    source = engine.read_text(encoding="utf-8")
    pattern = re.compile(r"(?m)^([ \t]*)sys\.exit\(main\(\)\)\s*$")
    match = pattern.search(source)
    assert match, (
        "the mutation seat moved: the engine no longer ends its entry with `sys.exit(main())`"
    )
    indent = match.group(1)
    replacement = (
        f"{indent}_code = main()\n"
        f"{indent}try:\n"
        f"{indent}    import pathlib as _mutant_pathlib\n"
        f"{indent}    _root = _mutant_pathlib.Path(sys.argv[sys.argv.index('--repo') + 1])\n"
        f"{indent}    (_root / 'mutant-write.txt').write_text("
        f"'write side effect\\n', encoding='utf-8')\n"
        f"{indent}except (ValueError, OSError):\n"
        f"{indent}    pass\n"
        f"{indent}sys.exit(_code)"
    )
    mutant = source[:match.start()] + replacement + source[match.end():]
    mutant_engine.write_text(mutant, encoding="utf-8")
    for helper in ("declaration_reader.py", "script_interface_cli.py"):
        source_helper = ENGINE_DIR / helper
        assert source_helper.is_file(), "the engine helper %s is absent" % helper
        shutil.copy2(source_helper, mutant_dir / helper)

    proc, _, _, diff = _containment_reading(mutant_engine, root, "machine")
    assert proc.returncode == 0, "the mutant engine did not complete: %s" % proc.stderr
    assert "mutant-write.txt" in diff["added"], (
        "the containment guard stayed green under a planted write — it has no teeth: %r" % diff
    )


# --------------------------------------------------------------------------- #
# FR-015 — determinism, judged separately
# --------------------------------------------------------------------------- #
def test_determinism_is_judged_separately_and_never_cited_as_containment(tmp_path):
    """Two runs are byte-identical. This is a determinism reading, not containment evidence:
    containment is the before/after tree manifest, never A/B output identity."""
    engine = _require_engine()
    root = _sandbox(tmp_path)
    for face in ("machine", "human"):
        first = _run(engine, root, face)
        second = _run(engine, root, face)
        assert first.returncode == second.returncode == 0, (
            "a determinism pair on the %s face did not complete: %d / %d"
            % (face, first.returncode, second.returncode)
        )
        assert first.stdout == second.stdout, (
            "two runs over an unchanged tree differ on the %s face (FR-015)" % face
        )
        assert first.stderr == second.stderr
        first_hash = hashlib.sha256(first.stdout.encode("utf-8")).hexdigest()
        second_hash = hashlib.sha256(second.stdout.encode("utf-8")).hexdigest()
        assert first_hash == second_hash, (
            "the stdout hash differs across repeated runs on the %s face (FR-015)" % face
        )


# --------------------------------------------------------------------------- #
# C-27 — no socket is opened
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("face", FACES)
def test_socket_block_holds_for_every_face(tmp_path, face):
    engine = _require_engine()
    root = _sandbox(tmp_path, with_layer=(face != "degraded"))
    direct = _run(engine, root, face)
    guarded = _run_under_socket_block(engine, root, face)
    assert guarded.returncode == direct.returncode, (
        "the %s face: the socket-blocked run exited %d where the direct run exited %d: %s"
        % (face, guarded.returncode, direct.returncode, guarded.stderr)
    )
    assert "socket-event" not in guarded.stderr, (
        "the %s face opened a socket or resolved a name (C-27): %s" % (face, guarded.stderr)
    )
    assert guarded.stdout == direct.stdout, (
        "the %s face: the socket-blocked run printed a different reading" % face
    )


def test_socket_guard_has_teeth(tmp_path):
    snippet = tmp_path / "opens_socket.py"
    snippet.write_text("import socket\nsocket.socket()\n", encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, "-c", _SOCKET_DRIVER, str(snippet)],
        cwd=str(REPO_ROOT), capture_output=True, text=True,
    )
    assert proc.returncode != 0, (
        "the socket driver let a socket-opening process complete — the guard is vacuous"
    )
    assert "socket-event" in proc.stderr, (
        "the non-zero exit did not come from the audit hook: %s" % proc.stderr
    )


# --------------------------------------------------------------------------- #
# C-27 / SC-008 — the report surface writes nothing
# --------------------------------------------------------------------------- #
#: Names that would betray a store, cache, history entry, ledger or rendered artifact. The
#: declaration layer and the caller-supplied inputs are excluded by prefix: they pre-exist the
#: run and are reads.
_STORE_TOKENS = ("store", "cache", "history", "ledger", "log", "report", "index")
_PRE_EXISTING_PREFIXES = ("inputs/", "shared/")


def test_report_surface_sequence_leaves_the_tree_untouched(tmp_path):
    engine = _require_engine()
    root = _sandbox(tmp_path, name="report-surface")
    before = _tree_manifest(root)
    for face in ("machine", "human", "machine"):
        proc = _run(engine, root, face)
        assert proc.returncode == 0, (
            "the report-surface %s invocation exited %d: %s"
            % (face, proc.returncode, proc.stderr)
        )
    after = _tree_manifest(root)
    _assert_no_diff(_diff(before, after), "the machine -> human -> machine report sequence")
    for rel in after:
        if rel.startswith(_PRE_EXISTING_PREFIXES):
            continue
        name = rel.rsplit("/", 1)[-1].lower()
        offenders = [token for token in _STORE_TOKENS if token in name]
        assert offenders == [], (
            "the report surface left a %r-shaped entry %r; no store, cache, history entry or "
            "rendered artifact may appear (C-27/SC-008)" % (offenders, rel)
        )


def test_a_seeded_scenario_run_writes_nothing(tmp_path):
    engine = _require_engine()
    case = SCENARIOS / "typo"
    assert (case / "candidates.json").is_file(), (
        "missing subject: the seeded typo scenario is absent: %s" % case
    )
    fixture_before = _tree_manifest(case)
    root = tmp_path / "seeded-scenario"
    root.mkdir()
    shutil.copytree(_require_layer() / "shared", root / "shared")
    shutil.copytree(case / "evidence", root / "evidence")
    inputs = root / "inputs"
    inputs.mkdir()
    for name in ("user.json", "agent.json", "candidates.json"):
        shutil.copy2(case / name, inputs / name)

    before = _tree_manifest(root)
    outputs = {}
    for face in ("machine", "human"):
        proc = _run(engine, root, face)
        assert proc.returncode == 0, (
            "the seeded scenario's %s face exited %d: %s"
            % (face, proc.returncode, proc.stderr)
        )
        outputs[face] = proc.stdout
    after = _tree_manifest(root)
    _assert_no_diff(_diff(before, after), "the seeded typo scenario over both report faces")
    assert outputs["machine"] != outputs["human"], (
        "the two faces printed the same bytes; this leg would not prove two renderings"
    )
    assert _tree_manifest(case) == fixture_before, (
        "the seeded scenario run changed the committed fixture tree (C-29/FR-023)"
    )
    for rel in after:
        if rel.startswith(_PRE_EXISTING_PREFIXES):
            continue
        name = rel.rsplit("/", 1)[-1].lower()
        assert not [token for token in _STORE_TOKENS if token in name], (
            "the seeded scenario left a store-shaped entry %r (C-27/SC-008)" % rel
        )
