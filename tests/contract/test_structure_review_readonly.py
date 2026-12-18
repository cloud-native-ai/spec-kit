"""Contract guard for read-only, deterministic judgement (feature 131).

Contracts: ``contracts/engine-and-cli.contract.md`` C-08,
``contracts/reading-and-degree.contract.md`` C-19 and
``contracts/owner-and-declarations.contract.md`` C-06.

The guard proves the judgement engine writes nothing (before/after tree snapshot), answers
byte-identically on repeated invocations over both faces, imports only the standard
library and the two local helpers with zero network surface, leaves the existing
``concurrency-check.py reading`` verdict untouched by the additive ``evidence.structure``
block (with `/ --json-out` landing under the sanctioned ``.specify/.tmp/`` root and being
cleaned up), keeps the five-action set intact, and judges identically from source and
mirror. Red-first: the engine and its mirror are absent on the implement-entry tree.
"""
from __future__ import annotations

import ast
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

from script_api import run_engine_in_process

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
ENGINE = REPO_ROOT / "scripts/python/structure-review-check.py"
ENGINE_MIRROR = REPO_ROOT / ".specify/scripts/python/structure-review-check.py"
CONCURRENCY_ENGINE = REPO_ROOT / "scripts/python/concurrency-check.py"
RECORDS = REPO_ROOT / "tests/fixtures/structure-review/records"

SKIP_PARTS = {".git", ".pytest_cache", "__pycache__"}
CONCURRENT_PREFIXES = (
    ".git/",
    ".pytest_cache/",
    ".venv/",
    ".specify/state/",
    ".specify/session/",
    ".specify/knowledge/",
    ".specify/exec-quant/",
    ".specify/feedback/",
    ".specify/.tmp/",
)


def _require_engine() -> Path:
    assert ENGINE.is_file(), (
        "missing subject: scripts/python/structure-review-check.py is not present on this tree"
    )
    return ENGINE


def _run(*args) -> object:
    _require_engine()
    return run_engine_in_process(ENGINE, [str(arg) for arg in args])


def _snapshot_tree() -> dict:
    items = {}
    for path in sorted(REPO_ROOT.rglob("*")):
        if not path.is_file():
            continue
        parts = path.relative_to(REPO_ROOT).parts
        if any(part in SKIP_PARTS for part in parts):
            continue
        relative = path.relative_to(REPO_ROOT).as_posix()
        if any(relative.startswith(prefix) for prefix in CONCURRENT_PREFIXES):
            continue
        try:
            items[path.relative_to(REPO_ROOT).as_posix()] = hashlib.sha256(
                path.read_bytes()
            ).hexdigest()
        except OSError:
            continue
    return items


# ---------------------------------------------------------------------------
# C-08 / C-19 — zero writes, determinism, stdlib-only, zero network
# ---------------------------------------------------------------------------
def test_engine_run_writes_nothing_to_the_tree():
    before = _snapshot_tree()
    for name in (
        "conforming-decomposable.reading.yaml",
        "missing-block.reading.yaml",
        "degraded-not-evaluated.reading.yaml",
    ):
        record = RECORDS / name
        _run("--record", str(record), "--repo", str(REPO_ROOT), "--json")
        _run("--record", str(record), "--repo", str(REPO_ROOT))
    after = _snapshot_tree()
    added = sorted(set(after) - set(before))
    removed = sorted(set(before) - set(after))
    changed = sorted(key for key in before if key in after and before[key] != after[key])
    assert not (added or removed or changed), (
        "engine run wrote to the tree (C-08): added=%r removed=%r changed=%r"
        % (added, removed, changed)
    )


def test_two_invocations_are_byte_identical_on_both_faces():
    engine = _require_engine()
    record = RECORDS / "conforming-decomposable.reading.yaml"
    for face in (["--json"], []):
        runs = []
        for _ in range(2):
            proc = subprocess.run(
                [sys.executable, str(engine), "--record", str(record),
                 "--repo", str(REPO_ROOT), *face],
                capture_output=True,
            )
            runs.append((proc.returncode, proc.stdout, proc.stderr))
        assert runs[0][0] == 0, "engine must pass the conforming record"
        assert runs[0] == runs[1], (
            "two invocations over one record must be byte-identical on face %r (C-08/C-11)"
            % (face,)
        )


def test_engine_imports_only_stdlib_and_local_helpers_with_zero_network():
    source = _require_engine().read_text(encoding="utf-8")
    tree = ast.parse(source)
    local_helpers = {"declaration_reader", "script_interface_cli"}
    stdlib = set(getattr(sys, "stdlib_module_names", ()))
    if not stdlib:
        stdlib = {
            "argparse", "ast", "collections", "copy", "dataclasses", "decimal", "functools",
            "hashlib", "importlib", "io", "itertools", "json", "math", "os", "pathlib", "re",
            "sys", "textwrap", "traceback", "types", "typing", "unicodedata",
        }
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imported.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0 and node.module:
                imported.add(node.module.split(".")[0])
    unexpected = sorted(name for name in imported if name not in (stdlib | local_helpers))
    assert not unexpected, "engine imports beyond the standard library and local helpers: %r" % unexpected
    network = {
        "socket", "ssl", "urllib", "http", "requests", "httpx", "ftplib", "smtplib",
        "telnetlib", "asyncio",
    }
    assert not (imported & network), "engine imports a network-capable module: %r" % (
        sorted(imported & network),
    )


# ---------------------------------------------------------------------------
# C-19 — existing reading judge untouched, five actions intact, mirror parity
# ---------------------------------------------------------------------------
def _base_reading_text() -> str:
    return (
        "requested: 1\n"
        "effective: 1\n"
        "effective_reason: single-unit\n"
        "units:\n"
        "  - unit_id: unit-a\n"
        "    dispatched_at: 1766000000\n"
        "    settled_at: 1766000010\n"
        "    executor_id: executor-a\n"
        "    verifier_id: verifier-a\n"
    )


def _with_additive_structure_text() -> str:
    conforming = (RECORDS / "conforming-decomposable.reading.yaml").read_text(encoding="utf-8")
    lines = conforming.splitlines()
    start = lines.index("evidence:")
    return _base_reading_text() + "\n".join(lines[start:]) + "\n"


def test_concurrency_check_reading_verdict_unchanged_with_and_without_structure_block():
    tmp_root = REPO_ROOT / ".specify/.tmp"
    tmp_root.mkdir(parents=True, exist_ok=True)
    sandbox = Path(tempfile.mkdtemp(prefix="s131-readonly-", dir=str(tmp_root)))
    try:
        base_record = sandbox / "base.reading.yaml"
        with_record = sandbox / "with-structure.reading.yaml"
        base_record.write_text(_base_reading_text(), encoding="utf-8")
        with_record.write_text(_with_additive_structure_text(), encoding="utf-8")
        out_base = sandbox / "base.out.json"
        out_with = sandbox / "with-structure.out.json"

        proc_base = run_engine_in_process(
            CONCURRENCY_ENGINE,
            ["reading", "--repo", str(REPO_ROOT), "--record", str(base_record),
             "--json-out", str(out_base)],
        )
        proc_with = run_engine_in_process(
            CONCURRENCY_ENGINE,
            ["reading", "--repo", str(REPO_ROOT), "--record", str(with_record),
             "--json-out", str(out_with)],
        )
        assert proc_base.returncode == 0 and proc_with.returncode == 0, (
            "existing reading judge must stay green on both records: %r / %r"
            % (proc_base.stdout, proc_with.stdout)
        )
        assert out_base.is_file() and out_with.is_file(), "--json-out files must land under the sandbox"
        assert str(sandbox).startswith(str(tmp_root)), "--json-out stays under the sanctioned .specify/.tmp/ root"
        envelope_base = json.loads(out_base.read_text(encoding="utf-8"))
        envelope_with = json.loads(out_with.read_text(encoding="utf-8"))
        assert envelope_base["decision"] == "pass"
        assert envelope_with["decision"] == envelope_base["decision"]
        assert envelope_with["findings"] == envelope_base["findings"] == []
        assert envelope_with["measured"]["effective"] == envelope_base["measured"]["effective"]
    finally:
        shutil.rmtree(sandbox, ignore_errors=True)
    assert not sandbox.exists(), "sandbox under .specify/.tmp/ must be cleaned up"


def test_concurrency_check_actions_stays_the_five_action_set():
    source = CONCURRENCY_ENGINE.read_text(encoding="utf-8")
    tree = ast.parse(source)
    actions = None
    for node in tree.body:
        if (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id == "ACTIONS"
        ):
            actions = ast.literal_eval(node.value)
    assert actions == ("classify", "serial-reason", "reading", "coverage", "capability"), (
        "concurrency-check.py ACTIONS must stay the five-action set: %r" % (actions,)
    )


def test_source_and_mirror_engines_judge_the_same_fixture_identically():
    engine = _require_engine()
    assert ENGINE_MIRROR.is_file(), (
        "missing subject: .specify/scripts/python/structure-review-check.py is not present on this tree"
    )
    record = RECORDS / "conforming-decomposable.reading.yaml"
    proc_source = run_engine_in_process(
        engine, ["--record", str(record), "--repo", str(REPO_ROOT), "--json"]
    )
    proc_mirror = run_engine_in_process(
        ENGINE_MIRROR, ["--record", str(record), "--repo", str(REPO_ROOT), "--json"]
    )
    assert proc_source.returncode == proc_mirror.returncode == 0
    assert proc_source.stdout == proc_mirror.stdout, (
        "source and mirror forms must yield the same verdict on the same fixture (C-06)"
    )
