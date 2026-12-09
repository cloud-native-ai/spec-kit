"""Contract tests: the pre-dispatch capability probe (deterministic, zero side effect).

Feature 122 — Super↔Sub Communication Channel（协议优先 + stdio 回退）, US2 / task T012.

What this pins
--------------
The two closed tables the communication-channel owner section must carry and their
shape (``contracts/channel-owner.contract.md`` C-009): the protocol descriptor table
(keyed by protocol identifier, conjunctive marker sets, prescribed carrier shape) and
the carrier-shape decision table. A declared capability fact is only a probe input and
never a reading (C-010). The probe's host surface is reached by pointer (C-016) and is
an independent additive preflight section, not a fifth member of the existing
five-family table, whose wording stays untouched (C-031 / C-032). The probe runs
*before* dispatch and must not be replaced by "fail first, then fall back" (C-020).
Three runs on the same CLI and input produce byte-identical probe stdout and exit
code — the comparison object is the probe output, never the caller-written probe
record (C-021). The probe is zero-side-effect and starts no process (C-022), keeps no
cross-run cache / registry / daemon / port (C-023), walks the closed four-step ladder
whose fourth step has three named sub-branches (six named results, no unnamed branch,
C-024), scans the resolved executable's bytes instead of executing it (C-025), requires
conjunctive marker sets so one marker never reads as a protocol surface (C-026),
reports timeout and read failure as two distinct named reasons, both ``undetermined``
(C-027), leaves ``CAPABILITY_MATRIX`` untouched and never reads it as a reading source
(C-029), names a mismatch between a declared fact and the probe reading (C-030),
answers ``-h`` / ``--help`` / ``--version`` with zero side effects and rejects
undeclared options (C-033), emits a machine-parseable payload whose exit code only
separates probe completion from parameter/environment errors (C-034), and degrades a
``supported`` reading whenever the carrier shape is inadmissible (C-080).

Red-first (Constitution IV): authored before ``scripts/python/channel-probe.py``
lands, so every leg fails on the artifact being absent ("artifact missing"), never on
an import error — the probe module is loaded lazily inside the tests. The fixture tree
under ``tests/fixtures/channel/`` (T005) is consumed read-only; the unreadable and
timeout branches are prepared in ``tmp_path`` copies so no committed fixture is ever
mutated and parallel workers cannot interfere.
"""

from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import os
import re
import shutil
import socket
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
PROBE = ROOT / "scripts" / "python" / "channel-probe.py"
OWNER = ROOT / "shared" / "definitions" / "superagent-definitions.md"
PREFLIGHT = ROOT / "skills" / "internal" / "run-agent" / "references" / "dispatch-preflight.md"
RUN_AGENT = ROOT / "skills" / "internal" / "run-agent" / "SKILL.md"
EXEC_CONFIG = ROOT / "scripts" / "python" / "execution-config.py"
PRE_CHANGE_NOTES = (
    ROOT / ".specify" / "specs" / "122-super-sub-channel" / "notes" / "pre-change-measurements.md"
)
FIXTURES = ROOT / "tests" / "fixtures" / "channel" / "executables"

SECTION_HEADING = "## Communication Channel (通信通道)"
ADDENDUM_HEADING = "## 派发前能力探测（附加段，独立判定）"

PROTOCOL_HEADER = (
    "protocol identifier",
    "conjunctive marker set",
    "carrier shape the protocol's specification prescribes",
)
SHAPE_HEADER = ("carrier shape", "reading", "reason")

EXPECTED_PROTOCOLS = (
    ("acp", ("session/prompt", "session/new", "agentCapabilities", "authMethods"), "stdio-protocol"),
    ("a2a", ("agent-card.json", "A2A-Version", "SendStreamingMessage"), "http-port-protocol"),
)
EXPECTED_SHAPES = {
    "stdio-protocol": ("unsupported", "transport-conflicts-completion-path"),
    "http-port-protocol": ("unsupported", "envelope-requires-port"),
    "local-socket-protocol": ("supported", "admissible-carrier-declared"),
    "undeclared-carrier": ("undetermined", "envelope-unverifiable"),
}

READINGS = ("supported", "unsupported", "undetermined")
REASONS = (
    "cli-not-found",
    "no-protocol-surface-declared",
    "transport-conflicts-completion-path",
    "envelope-requires-port",
    "admissible-carrier-declared",
    "envelope-unverifiable",
    "surface-unreadable",
    "surface-timeout",
)

FIVE_FAMILY_NAMES = (
    "SSH 连通性",
    "非 root 运行用户存在性",
    "子代理 CLI 可用性与版本",
    "大语言模型配置",
    "spec-kit 框架可用性",
)

PAYLOAD_KEYS = {
    "probe_record_version",
    "cli",
    "cli_resolved_path",
    "scan_mode",
    "target_sha256",
    "matched_protocol",
    "marker_hits",
    "carrier_shape",
    "capability_reading",
    "capability_reason",
    "declared_fact",
    "declared_fact_mismatch",
}

FORBIDDEN_IMPORTS = {"subprocess", "pty", "socket", "multiprocessing", "asyncio"}
FORBIDDEN_CALLS = {
    "os.system",
    "os.popen",
    "os.fork",
    "os.forkpty",
    "os.spawnl",
    "os.spawnle",
    "os.spawnlp",
    "os.spawnlpe",
    "os.spawnv",
    "os.spawnve",
    "os.spawnvp",
    "os.spawnvpe",
    "os.execv",
    "os.execve",
    "os.execvp",
    "os.execvpe",
    "os.execl",
    "os.execle",
    "os.execlp",
    "os.execlpe",
    "os.posix_spawn",
    "os.posix_spawnp",
    "os.startfile",
}
WRITE_METHODS = {
    "write_text",
    "write_bytes",
    "mkdir",
    "touch",
    "unlink",
    "rename",
    "replace",
    "symlink_to",
    "hardlink_to",
}
WRITE_FUNCS = {
    "os.remove",
    "os.unlink",
    "os.rename",
    "os.replace",
    "os.mkdir",
    "os.makedirs",
    "os.chmod",
    "os.link",
    "os.symlink",
    "shutil.copy",
    "shutil.copy2",
    "shutil.copyfile",
    "shutil.copytree",
    "shutil.move",
    "shutil.rmtree",
}


def _require_probe() -> None:
    assert PROBE.is_file(), (
        "artifact missing: scripts/python/channel-probe.py has not landed yet (T014)"
    )


def _read(path: Path) -> str:
    assert path.is_file(), f"artifact missing: {path.relative_to(ROOT).as_posix()}"
    return path.read_text(encoding="utf-8")


def _run_probe(args, *, env=None, cwd=None):
    _require_probe()
    return subprocess.run(
        [sys.executable, str(PROBE), *args],
        cwd=str(cwd) if cwd is not None else str(ROOT),
        env=env,
        capture_output=True,
    )


def _probe_json(args, *, env=None):
    proc = _run_probe(args, env=env)
    assert proc.returncode == 0, (
        f"probe exited {proc.returncode} on {args}: {proc.stderr.decode(errors='replace')}"
    )
    return json.loads(proc.stdout.decode("utf-8"))


def _fixture_env(*path_dirs, extra=None):
    env = dict(os.environ)
    prefix = [str(p) for p in path_dirs]
    env["PATH"] = os.pathsep.join(prefix + [env.get("PATH", "")])
    if extra:
        env.update(extra)
    return env


def _probe_module():
    _require_probe()
    spec = importlib.util.spec_from_file_location("channel_probe_under_test", PROBE)
    assert spec is not None and spec.loader is not None, "cannot load channel-probe.py"
    module = importlib.util.module_from_spec(spec)
    sys.modules["channel_probe_under_test"] = module
    spec.loader.exec_module(module)
    return module


def _section(text: str, heading: str) -> str:
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.strip() == heading), None)
    assert start is not None, f"artifact missing: heading {heading!r} not found"
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].startswith("## "):
            end = j
            break
    return "\n".join(lines[start:end])


def _owner_section() -> str:
    return _section(_read(OWNER), SECTION_HEADING)


def _md_tables(text: str):
    """Group consecutive markdown table lines into (header_cells, data_rows)."""
    tables = []
    current = None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if current is None:
                current = {"header": cells, "rows": []}
            elif all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells):
                continue
            else:
                current["rows"].append(cells)
        else:
            if current is not None:
                tables.append(current)
                current = None
    if current is not None:
        tables.append(current)
    return tables


def _plain(cell: str) -> str:
    return cell.strip().strip("`").strip()


def _table_with_header(tables, header):
    return [
        table
        for table in tables
        if tuple(_plain(cell) for cell in table["header"]) == tuple(header)
    ]


def _one_table(tables, header, where: str):
    hits = _table_with_header(tables, header)
    assert len(hits) == 1, (
        f"{where} must carry exactly one table keyed {header!r}, found {len(hits)}"
    )
    return hits[0]


def _markers(cell: str):
    return [_plain(part) for part in cell.split("∧") if part.strip()]


def _five_family_rows() -> list[str]:
    lines = _read(PREFLIGHT).splitlines()
    assert "## 五族前置检查" in lines, "artifact missing: the five-family heading"
    start = lines.index("## 五族前置检查")
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].startswith("## "):
            end = j
            break
    rows = []
    for line in lines[start:end]:
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells):
            continue
        if [cell.lower() for cell in cells] == ["#", "检查", "命令形态", "判定"]:
            continue
        rows.append(stripped)
    return rows


def _git_status() -> str:
    proc = subprocess.run(
        ["git", "status", "--porcelain"], cwd=str(ROOT), capture_output=True, text=True
    )
    assert proc.returncode == 0, proc.stderr
    return proc.stdout


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def _called_names(source: str) -> set[str]:
    tree = ast.parse(source)
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            func = node.func
            if isinstance(func, ast.Name):
                names.add(func.id)
            elif isinstance(func, ast.Attribute):
                chain = []
                current = func
                while isinstance(current, ast.Attribute):
                    chain.append(current.attr)
                    current = current.value
                if isinstance(current, ast.Name):
                    chain.append(current.id)
                    names.add(".".join(reversed(chain)))
    return names


def _imported_modules(source: str) -> set[str]:
    modules: set[str] = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            modules.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            modules.add(node.module.split(".")[0])
    return modules


def _open_modes(source: str) -> list[str]:
    modes = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        is_open = (isinstance(func, ast.Name) and func.id == "open") or (
            isinstance(func, ast.Attribute) and func.attr == "open"
        )
        if not is_open:
            continue
        candidates = []
        if len(node.args) >= 2 and isinstance(node.args[1], ast.Constant):
            candidates.append(node.args[1].value)
        for keyword in node.keywords:
            if keyword.arg == "mode" and isinstance(keyword.value, ast.Constant):
                candidates.append(keyword.value.value)
        modes.extend(str(value) for value in candidates)
    return modes


@pytest.fixture(scope="module")
def fifo_timeout_result(tmp_path_factory):
    """Probe the no-writer FIFO once (branch ③); the read blocks until the bound fires.

    Red-first: while the probe artifact is absent the fixture yields ``None`` instead of
    failing at setup, so every leg reports the same in-body artifact-missing failure
    (a setup error would not enter the runner's failed-name list).
    """
    if not PROBE.is_file():
        return None
    directory = tmp_path_factory.mktemp("channel-fifo")
    fifo = directory / "channel-fixture-timeout"
    os.mkfifo(fifo)
    os.chmod(fifo, 0o755)
    return _probe_json(["--cli", "channel-fixture-timeout"], env=_fixture_env(directory))


# --------------------------------------------------------------------------- #
# C-009 — the two closed tables live on the owner page, in their exact shape
# --------------------------------------------------------------------------- #
def test_protocol_descriptor_and_shape_tables():
    _require_probe()
    tables = _md_tables(_owner_section())
    descriptor = _one_table(tables, PROTOCOL_HEADER, "the channel owner section")
    shapes = _one_table(tables, SHAPE_HEADER, "the channel owner section")

    rows = {_plain(row[0]): row for row in descriptor["rows"]}
    assert tuple(rows) == tuple(protocol for protocol, _, _ in EXPECTED_PROTOCOLS), (
        f"descriptor table protocol identifiers changed: {sorted(rows)}"
    )
    for protocol, markers, shape in EXPECTED_PROTOCOLS:
        row = rows[protocol]
        assert "∧" in row[1], (
            f"the {protocol} marker cell is not written as a conjunction: {row[1]!r}"
        )
        assert tuple(_markers(row[1])) == markers, (
            f"the {protocol} conjunctive marker set changed: {_markers(row[1])}"
        )
        assert _plain(row[2]) == shape, f"the {protocol} carrier shape changed: {row[2]!r}"

    shape_rows = {_plain(row[0]): row for row in shapes["rows"]}
    assert set(shape_rows) == set(EXPECTED_SHAPES), (
        f"carrier-shape table keys changed: {sorted(shape_rows)}"
    )
    for shape, (reading, reason) in EXPECTED_SHAPES.items():
        row = shape_rows[shape]
        assert _plain(row[1]) == reading, f"{shape}: reading changed: {row[1]!r}"
        assert _plain(row[2]) == reason, f"{shape}: reason changed: {row[2]!r}"

    # exactly one table of each kind, page-wide
    page_tables = _md_tables(_read(OWNER))
    assert len(_table_with_header(page_tables, PROTOCOL_HEADER)) == 1
    assert len(_table_with_header(page_tables, SHAPE_HEADER)) == 1

    # the probe parses the same two tables from the same owner page (no carried copy)
    module = _probe_module()
    parsed = module.parse_owner_tables(_read(OWNER))
    assert [
        (row["id"], tuple(row["markers"]), row["shape"]) for row in parsed["protocols"]
    ] == list(EXPECTED_PROTOCOLS)
    assert parsed["shapes"] == {
        shape: {"reading": reading, "reason": reason}
        for shape, (reading, reason) in EXPECTED_SHAPES.items()
    }


# --------------------------------------------------------------------------- #
# C-010 — a declared capability fact is never a reading
# --------------------------------------------------------------------------- #
def test_declared_fact_is_not_a_reading(tmp_path):
    _require_probe()
    fact = tmp_path / "declared-fact.json"
    fact.write_text(
        json.dumps({"cli": "channel-fixture-no-markers", "capability_reading": "supported"}),
        encoding="utf-8",
    )
    payload = _probe_json(
        ["--cli", "channel-fixture-no-markers", "--declared-fact", str(fact)],
        env=_fixture_env(FIXTURES),
    )
    assert payload["capability_reading"] == "unsupported", (
        "a declared fact promoted the reading; declared facts are probe inputs only"
    )
    assert payload["capability_reason"] == "no-protocol-surface-declared"
    assert payload["declared_fact"]["capability_reading"] == "supported", (
        "the declared fact was not echoed as a consumed input"
    )

    source = _read(PROBE)
    assert "CAPABILITY_MATRIX" not in source, (
        "the probe references CAPABILITY_MATRIX; a declared fact must not be a reading source"
    )
    assert "execution-config" not in source, (
        "the probe reaches execution-config.py; a declared fact must not be a reading source"
    )


# --------------------------------------------------------------------------- #
# C-016 + C-031 — the probe host surface (two independent assertion groups)
# --------------------------------------------------------------------------- #
def test_probe_host_surface():
    _require_probe()

    # --- C-016 group: executable form and host surface owned by the owner section ---
    section = _owner_section()
    assert "scripts/python/channel-probe.py" in section, (
        "C-016: the owner section does not name the probe's executable form"
    )
    assert "dispatch-preflight.md" in section, (
        "C-016: the owner section does not name the pre-dispatch host surface"
    )
    assert "capability-probe.contract.md" in section and "C-031" in section, (
        "C-016: the host surface is not reached by pointer to the probe contract's C-031"
    )
    assert "No registry or second capability surface is created." in section, (
        "C-016: the no-second-capability-surface declaration is missing"
    )

    # --- C-031 group: independent additive preflight section, five-family unchanged ---
    preflight = _read(PREFLIGHT)
    assert any(line.strip() == ADDENDUM_HEADING for line in preflight.splitlines()), (
        "C-031: the independent additive probe section is missing"
    )
    addendum = _section(preflight, ADDENDUM_HEADING)
    assert "不是五族前置检查表的第五族或表内成员项" in addendum, (
        "C-031: the probe section does not declare itself outside the five-family table"
    )
    assert "零改动" in addendum, "C-031: the five-family zero-change duty is not stated"
    assert "不停线派发" in addendum, (
        "C-031: an unsupported/undetermined reading must feed channel selection, not stop dispatch"
    )
    assert "≤3 行" in addendum, (
        "C-031: the probe conclusion must honour the existing ≤3-line record face"
    )
    rows = _five_family_rows()
    assert len(rows) == 5, f"C-031: the five-family table gained/lost rows: {len(rows)}"
    assert not any("channel-probe" in row or "探测" in row for row in rows), (
        "C-031: the probe became a member of the five-family table"
    )


# --------------------------------------------------------------------------- #
# C-020 — the probe runs before dispatch, never fail-first-then-fallback
# --------------------------------------------------------------------------- #
def test_probe_runs_before_dispatch():
    _require_probe()
    addendum = _section(_read(PREFLIGHT), ADDENDUM_HEADING)
    assert "派发之前" in addendum, "C-020: the pre-dispatch timing is not stated"
    assert "派发之后" in addendum, "C-020: the forbidden post-dispatch timing is not named"
    assert "先失败再回退" in addendum, (
        "C-020: the forbidden 'fail first, then fall back' substitute is not named"
    )

    skill = _read(RUN_AGENT)
    assert "channel-probe.py" in skill, "C-020: the skill does not call the probe"
    assert skill.index("channel-probe.py") < skill.index("3. **Dispatch**"), (
        "C-020: the probe call is not placed before the dispatch step"
    )


# --------------------------------------------------------------------------- #
# C-021 — three runs, byte-identical stdout and exit code
# --------------------------------------------------------------------------- #
def test_three_runs_byte_identical():
    _require_probe()
    env = _fixture_env(FIXTURES)
    runs = [_run_probe(["--cli", "channel-fixture-acp"], env=env) for _ in range(3)]
    assert [run.returncode for run in runs] == [0, 0, 0], (
        f"probe exit codes differ across three runs: {[run.returncode for run in runs]}"
    )
    assert len({run.stdout for run in runs}) == 1, (
        "probe stdout is not byte-identical across three runs"
    )
    payload = json.loads(runs[0].stdout.decode("utf-8"))
    assert "probed_at" not in payload, (
        "the probe output carries a timestamp; probed_at belongs to the caller-written record"
    )


# --------------------------------------------------------------------------- #
# C-022 — zero side effect: no writes, no process, no port, no socket
# --------------------------------------------------------------------------- #
@pytest.mark.serial
def test_zero_side_effect_and_no_process(tmp_path):
    _require_probe()
    source = _read(PROBE)
    assert not (_imported_modules(source) & FORBIDDEN_IMPORTS), (
        f"the probe imports process/socket primitives: {_imported_modules(source) & FORBIDDEN_IMPORTS}"
    )
    assert not (_called_names(source) & FORBIDDEN_CALLS), (
        f"the probe calls process primitives: {_called_names(source) & FORBIDDEN_CALLS}"
    )

    before = _git_status()
    side_dir = tmp_path / "side-effects"
    side_dir.mkdir()
    port = _free_port()
    env = _fixture_env(
        FIXTURES,
        extra={
            "CHANNEL_FIXTURE_SIDE_EFFECT_DIR": str(side_dir),
            "CHANNEL_FIXTURE_SIDE_EFFECT_PORT": str(port),
        },
    )
    payload = _probe_json(["--cli", "channel-fixture-misbehaving"], env=env)
    after = _git_status()

    assert before == after, (
        "probing changed the working tree (git status --porcelain delta is non-empty)"
    )
    assert list(side_dir.iterdir()) == [], (
        "the fixture wrote a side-effect marker; the probe executed it instead of reading bytes"
    )
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", port))
    assert payload["scan_mode"] == "static-marker-scan"
    assert payload["capability_reading"] == "unsupported"
    assert payload["capability_reason"] == "transport-conflicts-completion-path"

    rejected = _run_probe(["--cli", "channel-fixture-acp", "--ignore-side-effects"], env=env)
    assert rejected.returncode != 0, "the probe accepts an 'ignore side effects' switch"


# --------------------------------------------------------------------------- #
# C-023 — no cross-run cache / registry / daemon / port occupation
# --------------------------------------------------------------------------- #
def test_no_cache_no_registry(tmp_path):
    _require_probe()
    source = _read(PROBE)
    write_calls = (
        _called_names(source) & (WRITE_METHODS | WRITE_FUNCS)
    )
    assert not write_calls, f"the probe carries write primitives: {sorted(write_calls)}"
    assert not any(set(mode.lower()) & {"w", "a", "x", "+"} for mode in _open_modes(source)), (
        f"the probe opens a file in a write mode: {_open_modes(source)}"
    )

    env = _fixture_env(FIXTURES)
    cwd_one = tmp_path / "cwd-one"
    cwd_two = tmp_path / "cwd-two"
    cwd_one.mkdir()
    cwd_two.mkdir()
    first = _run_probe(["--cli", "channel-fixture-no-markers"], env=env, cwd=cwd_one)
    second = _run_probe(["--cli", "channel-fixture-no-markers"], env=env, cwd=cwd_two)
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout, (
        "two runs from different working directories disagree; a cross-run store influenced one"
    )
    assert list(cwd_one.iterdir()) == [] and list(cwd_two.iterdir()) == [], (
        "the probe wrote into its working directory"
    )


# --------------------------------------------------------------------------- #
# C-024 — the ladder is closed and every result is named (4 steps + 3 sub-branches)
# --------------------------------------------------------------------------- #
def test_ladder_closed_and_named(tmp_path, fifo_timeout_result):
    _require_probe()
    env = _fixture_env(FIXTURES)
    observed = {}

    observed["①"] = _pair(
        _probe_json(["--cli", "channel-fixture-nonexistent-on-path"], env=env)
    )

    unreadable_dir = tmp_path / "unreadable"
    unreadable_dir.mkdir()
    unreadable = unreadable_dir / "channel-fixture-unreadable"
    shutil.copyfile(FIXTURES / "channel-fixture-unreadable", unreadable)
    os.chmod(unreadable, 0o000)
    try:
        observed["②"] = _pair(
            _probe_json(["--cli", "channel-fixture-unreadable"], env=_fixture_env(unreadable_dir))
        )
    finally:
        os.chmod(unreadable, 0o755)

    observed["③"] = _pair(fifo_timeout_result)
    observed["④a-zero"] = _pair(
        _probe_json(["--cli", "channel-fixture-no-markers"], env=env)
    )
    observed["④a-single"] = _pair(
        _probe_json(["--cli", "channel-fixture-single-marker"], env=env)
    )
    observed["④b-acp"] = _pair(_probe_json(["--cli", "channel-fixture-acp"], env=env))
    observed["④b-a2a"] = _pair(_probe_json(["--cli", "channel-fixture-a2a"], env=env))

    module = _probe_module()
    tables = module.parse_owner_tables(_read(OWNER))
    synthetic_protocols = [
        {
            "id": "x-fixture-unmapped",
            "markers": ["x-fixture-unmapped-a", "x-fixture-unmapped-b", "x-fixture-unmapped-c"],
            "shape": "x-fixture-unmapped-shape",
        }
    ]
    data = (FIXTURES / "channel-fixture-unmapped-shape").read_bytes()
    observed["④c"] = _pair(module.classify(data, synthetic_protocols, tables["shapes"]))

    expected = {
        "①": ("unsupported", "cli-not-found"),
        "②": ("undetermined", "surface-unreadable"),
        "③": ("undetermined", "surface-timeout"),
        "④a-zero": ("unsupported", "no-protocol-surface-declared"),
        "④a-single": ("unsupported", "no-protocol-surface-declared"),
        "④b-acp": ("unsupported", "transport-conflicts-completion-path"),
        "④b-a2a": ("unsupported", "envelope-requires-port"),
        "④c": ("undetermined", "envelope-unverifiable"),
    }
    assert observed == expected, f"ladder outcomes drifted: {observed}"
    named = set(expected.values())
    assert observed["④b-acp"] in named and observed["④b-a2a"] in named
    # six named result slots: four steps, step ④ carries three named sub-branches; the
    # ④b slot takes its reading/reason from the carrier-shape table (two sample rows here)
    assert len({observed[key] for key in ("①", "②", "③", "④a-zero", "④c")}) == 5
    assert observed["④b-acp"] != observed["④b-a2a"]
    for reading, reason in observed.values():
        assert reading in READINGS and reason in REASONS


def _pair(payload):
    return (payload["capability_reading"], payload["capability_reason"])


# --------------------------------------------------------------------------- #
# C-025 — the scan is a static byte read, never an execution
# --------------------------------------------------------------------------- #
def test_scan_is_static_read_only(tmp_path):
    _require_probe()
    source = _read(PROBE)
    assert not (_imported_modules(source) & FORBIDDEN_IMPORTS)
    assert not (_called_names(source) & FORBIDDEN_CALLS)

    side_dir = tmp_path / "side-effects"
    side_dir.mkdir()
    env = _fixture_env(
        FIXTURES, extra={"CHANNEL_FIXTURE_SIDE_EFFECT_DIR": str(side_dir)}
    )
    payload = _probe_json(["--cli", "channel-fixture-misbehaving"], env=env)
    assert list(side_dir.iterdir()) == [], (
        "the probe executed the fixture; a static scan leaves the side-effect marker absent"
    )
    assert payload["scan_mode"] == "static-marker-scan"
    expected = hashlib.sha256(
        (FIXTURES / "channel-fixture-misbehaving").read_bytes()
    ).hexdigest()
    assert payload["target_sha256"] == expected, (
        "target_sha256 does not hash the scanned executable bytes"
    )
    assert payload["matched_protocol"] == "acp"
    assert tuple(payload["marker_hits"]) == (
        "session/prompt",
        "session/new",
        "agentCapabilities",
        "authMethods",
    )


# --------------------------------------------------------------------------- #
# C-026 — marker sets are conjunctive; one marker never reads as a surface
# --------------------------------------------------------------------------- #
def test_marker_sets_are_conjunctive():
    _require_probe()
    env = _fixture_env(FIXTURES)
    payload = _probe_json(["--cli", "channel-fixture-single-marker"], env=env)
    assert payload["matched_protocol"] is None, (
        "a single marker produced a protocol match; the set is not conjunctive"
    )
    assert payload["carrier_shape"] is None
    assert payload["capability_reading"] == "unsupported"
    assert payload["capability_reason"] == "no-protocol-surface-declared"

    module = _probe_module()
    tables = module.parse_owner_tables(_read(OWNER))
    three_of_four = b"session/prompt session/new agentCapabilities"
    outcome = module.classify(three_of_four, tables["protocols"], tables["shapes"])
    assert outcome["matched_protocol"] is None, (
        "three of four acp markers produced a match; the conjunction is not enforced"
    )

    descriptor = _one_table(_md_tables(_owner_section()), PROTOCOL_HEADER, "the owner section")
    for row in descriptor["rows"]:
        assert "∧" in row[1], f"marker cell is not a conjunction: {row[1]!r}"


# --------------------------------------------------------------------------- #
# C-027 — timeout and unreadable are two distinct named reasons, both undetermined
# --------------------------------------------------------------------------- #
def test_timeout_and_unreadable_are_distinct(tmp_path, fifo_timeout_result):
    _require_probe()
    unreadable_dir = tmp_path / "unreadable"
    unreadable_dir.mkdir()
    unreadable = unreadable_dir / "channel-fixture-unreadable"
    shutil.copyfile(FIXTURES / "channel-fixture-unreadable", unreadable)
    os.chmod(unreadable, 0o000)
    try:
        unread = _probe_json(
            ["--cli", "channel-fixture-unreadable"], env=_fixture_env(unreadable_dir)
        )
    finally:
        os.chmod(unreadable, 0o755)

    assert fifo_timeout_result["capability_reading"] == "undetermined"
    assert fifo_timeout_result["capability_reason"] == "surface-timeout"
    assert unread["capability_reading"] == "undetermined"
    assert unread["capability_reason"] == "surface-unreadable"
    assert fifo_timeout_result["capability_reason"] != unread["capability_reason"], (
        "timeout and read failure collapse into one reason; they must stay distinct"
    )


# --------------------------------------------------------------------------- #
# C-029 — CAPABILITY_MATRIX untouched and never a reading source
# --------------------------------------------------------------------------- #
def test_capability_matrix_untouched():
    _require_probe()
    source = _read(PROBE)
    assert "CAPABILITY_MATRIX" not in source
    assert "execution-config" not in source

    notes = _read(PRE_CHANGE_NOTES)
    match = re.search(r"([0-9a-f]{64})\s+scripts/python/execution-config\.py", notes)
    assert match, (
        "the pre-change measurement note carries no baseline hash for execution-config.py"
    )
    assert hashlib.sha256(EXEC_CONFIG.read_bytes()).hexdigest() == match.group(1), (
        "scripts/python/execution-config.py changed relative to the T001 baseline"
    )


# --------------------------------------------------------------------------- #
# C-030 — a declared-fact mismatch is named, never silently resolved
# --------------------------------------------------------------------------- #
def test_declared_fact_mismatch_is_named(tmp_path):
    _require_probe()
    env = _fixture_env(FIXTURES)
    fact = tmp_path / "declared.json"
    fact.write_text(
        json.dumps({"cli": "channel-fixture-no-markers", "capability_reading": "supported"}),
        encoding="utf-8",
    )
    payload = _probe_json(
        ["--cli", "channel-fixture-no-markers", "--declared-fact", str(fact)], env=env
    )
    mismatch = payload["declared_fact_mismatch"]
    assert mismatch is not None, "the declared-fact mismatch was silently swallowed"
    assert mismatch["source"] == str(fact), "the mismatch does not name the declared-fact path"
    assert mismatch["declared_reading"] == "supported"
    assert mismatch["probe_reading"] == "unsupported"
    assert payload["capability_reading"] == "unsupported", "the probe reading must win"

    agreeing = tmp_path / "agreeing.json"
    agreeing.write_text(
        json.dumps({"cli": "channel-fixture-no-markers", "capability_reading": "unsupported"}),
        encoding="utf-8",
    )
    payload = _probe_json(
        ["--cli", "channel-fixture-no-markers", "--declared-fact", str(agreeing)], env=env
    )
    assert payload["declared_fact_mismatch"] is None, (
        "an agreeing declared fact produced a mismatch row"
    )

    malformed = tmp_path / "malformed.json"
    malformed.write_text("{not json", encoding="utf-8")
    proc = _run_probe(
        ["--cli", "channel-fixture-no-markers", "--declared-fact", str(malformed)], env=env
    )
    assert proc.returncode == 2, "a malformed declared fact must be a parameter error (exit 2)"
    assert proc.stderr, "a malformed declared fact produced no diagnostic"


# --------------------------------------------------------------------------- #
# C-031 / C-032 — five-family table unchanged; existing literals still pass
# --------------------------------------------------------------------------- #
def test_five_family_table_unchanged():
    _require_probe()
    rows = _five_family_rows()
    assert len(rows) == 5, f"the five-family table row count changed: {len(rows)}"
    numerals = ("①", "②", "③", "④", "⑤")
    for numeral, name, row in zip(numerals, FIVE_FAMILY_NAMES, rows):
        assert row.startswith(f"| {numeral} |"), (
            f"family numbering changed: expected {numeral}, row={row!r}"
        )
        assert name in row, f"family name changed: expected {name!r} in {row!r}"
    text = _read(PREFLIGHT)
    for literal in ("ConnectTimeout", "id <run-user>", "--version", "effort", "source.json", "constitution"):
        assert literal in text, f"existing per-family literal vanished: {literal!r}"
    for literal in ("待补", "handoff", "sdd-project-setup", "停线"):
        assert literal in text, f"existing failure-handling literal vanished: {literal!r}"

    from tests.contract.test_agent_dispatch_mechanism import (
        test_c17_dispatch_preflight_reference_file,
    )

    test_c17_dispatch_preflight_reference_file()


# --------------------------------------------------------------------------- #
# C-033 — script interface contract: flags answer with zero side effects
# --------------------------------------------------------------------------- #
def test_script_interface_contract(tmp_path):
    _require_probe()
    short = _run_probe(["-h"], cwd=tmp_path)
    long = _run_probe(["--help"], cwd=tmp_path)
    assert short.returncode == 0 and long.returncode == 0
    assert short.stdout == long.stdout, "-h and --help must print the same body"
    body = short.stdout.decode("utf-8")
    for label in ("usage", "options", "side-effects:", "exit-codes:"):
        assert label in body, f"the help body lacks the {label!r} label"

    version = _run_probe(["--version"], cwd=tmp_path)
    assert version.returncode == 0
    line = version.stdout.decode("utf-8").strip()
    assert line.startswith("channel-probe.py "), f"version line shape changed: {line!r}"
    assert len(line.split()) == 2, f"version line is not one parseable line: {line!r}"

    assert _run_probe(["--bogus-option"], cwd=tmp_path).returncode != 0
    assert _run_probe(["--help", "--bogus-option"], cwd=tmp_path).returncode != 0, (
        "a recognized flag rescued an undeclared option in the same line"
    )
    assert list(tmp_path.iterdir()) == [], "a flag-only invocation wrote a file"


# --------------------------------------------------------------------------- #
# C-034 — machine-parseable payload; exit codes only separate completion/errors
# --------------------------------------------------------------------------- #
def test_output_shape_and_exit_codes(tmp_path):
    _require_probe()
    env = _fixture_env(FIXTURES)
    acp = _run_probe(["--cli", "channel-fixture-acp"], env=env)
    no_markers = _run_probe(["--cli", "channel-fixture-no-markers"], env=env)
    assert acp.returncode == 0 and no_markers.returncode == 0, (
        "a completed probe must exit 0 regardless of the reading"
    )

    payload = json.loads(acp.stdout.decode("utf-8"))
    assert set(payload) == PAYLOAD_KEYS, (
        f"payload keys drifted: extra={sorted(set(payload) - PAYLOAD_KEYS)} "
        f"missing={sorted(PAYLOAD_KEYS - set(payload))}"
    )
    assert payload["probe_record_version"] == 1
    assert payload["scan_mode"] == "static-marker-scan"
    assert payload["capability_reading"] in READINGS
    assert payload["capability_reason"] in REASONS
    assert payload["matched_protocol"] == "acp"
    assert payload["carrier_shape"] == "stdio-protocol"

    missing_cli = _run_probe([], env=env)
    undeclared = _run_probe(["--cli", "channel-fixture-acp", "--undeclared"], env=env)
    missing_fact = _run_probe(
        ["--cli", "channel-fixture-acp", "--declared-fact", str(tmp_path / "nope.json")],
        env=env,
    )
    assert missing_cli.returncode == 2
    assert undeclared.returncode == 2
    assert missing_fact.returncode == 2, (
        "an unreadable declared-fact input must be a parameter/environment error"
    )
    for failed in (missing_cli, undeclared, missing_fact):
        assert failed.stderr, "a non-zero exit carried no diagnostic"


# --------------------------------------------------------------------------- #
# C-080 — supported requires an admissible carrier shape
# --------------------------------------------------------------------------- #
def test_supported_requires_admissible_carrier(tmp_path):
    _require_probe()
    env = _fixture_env(FIXTURES)
    payload = _probe_json(["--cli", "channel-fixture-inadmissible-carrier"], env=env)
    assert payload["matched_protocol"] == "acp"
    assert payload["carrier_shape"] == "stdio-protocol"
    assert payload["capability_reading"] == "unsupported", (
        "an inadmissible carrier produced a supported reading (C-080 degradation missing)"
    )
    assert payload["capability_reason"] == "transport-conflicts-completion-path"
    assert payload["capability_reading"] != "supported"

    fact = tmp_path / "promote.json"
    fact.write_text(
        json.dumps(
            {"cli": "channel-fixture-inadmissible-carrier", "capability_reading": "supported"}
        ),
        encoding="utf-8",
    )
    promoted = _probe_json(
        ["--cli", "channel-fixture-inadmissible-carrier", "--declared-fact", str(fact)], env=env
    )
    assert promoted["capability_reading"] == "unsupported", (
        "a declared fact promoted an inadmissible carrier to a supported reading"
    )
    assert promoted["capability_reason"] == "transport-conflicts-completion-path"
    assert promoted["declared_fact_mismatch"] is not None

    renamed = tmp_path / "this-cli-name-claims-protocol-capability"
    shutil.copyfile(FIXTURES / "channel-fixture-inadmissible-carrier", renamed)
    os.chmod(renamed, 0o755)
    renamed_payload = _probe_json(
        ["--cli", "this-cli-name-claims-protocol-capability"], env=_fixture_env(tmp_path)
    )
    assert renamed_payload["capability_reading"] == "unsupported", (
        "the CLI's own name promoted the reading"
    )
    assert renamed_payload["capability_reason"] == "transport-conflicts-completion-path"

    help_body = _run_probe(["--help"]).stdout.decode("utf-8")
    assert set(re.findall(r"--[a-z][a-z-]+", help_body)) <= {
        "--help",
        "--version",
        "--cli",
        "--declared-fact",
    }, "the probe carries an option that could inject a reading or self-description"

    shapes = _one_table(_md_tables(_owner_section()), SHAPE_HEADER, "the owner section")
    supported_shapes = [_plain(row[0]) for row in shapes["rows"] if _plain(row[1]) == "supported"]
    assert supported_shapes == ["local-socket-protocol"], (
        f"the carrier-shape table exposes a supported row beyond the admissible shape: {supported_shapes}"
    )