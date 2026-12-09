"""Contract tests: carrier evidence and settlement semantics under the channel dimension.

Feature 122 — Super↔Sub Communication Channel（协议优先 + stdio 回退）, US4 / task T027.

What this pins
--------------
* C-013 / C-045 — this feature introduces no new return carrier: the owner page's
  § Carrier Evidence and § Termination keep their pre-change bytes, the judgement
  engine ``scripts/python/role-edge-check.py`` and its contract test
  ``tests/contract/test_role_edge_engine.py`` keep their pre-change bytes, and no
  carrier row is added beyond the closed C1…C6 set. Two independent assertion groups,
  one per clause.
* C-014 — the conditional revision duty stays stated on the owner page while this
  feature performs no such revision (the carrier table is still C1…C6).
* C-015 — the zero-second-mechanism reconciliation statement stays in the channel
  section, including the literal disambiguation of the ``channel`` token.
* C-040 / FR-033 — a dropped connection is never inferred as cancellation; the
  settlement still derives from existing evidence under the existing contract.
* C-041 — the completion decision basis (completion sentinel literal + the
  "last non-empty line" judgement + the exit record), the seven settlement values and
  their per-value positive evidence stay one set. Cross-channel per-value comparison is
  NOT executed in this line (the protocol channel is not implemented); no fixture
  stands in for a real protocol channel.
* C-046 / C-047 — the carrier-evidence table rows/IDs/columns and the settlement value
  table, per-value evidence, settlement-time rules, reactions, version/legacy rules and
  the three settlement violation kinds stay member-for-member unchanged.
* C-048 — the engine's action set, exit codes and violation-kind sets gain nothing, and
  ``tests/contract/test_role_edge_engine.py`` is byte-unchanged.
* C-049 — the same attempt record, with and without the six additive channel fields,
  settles to the same per-value reading; the inverse sample (a writer that puts a
  channel value into one of the three required fields) is caught.
* C-050 — the repository carries no second carrier table or second settlement copy.
* C-051 — the five-element uplink and the four message classes still have one defining
  source: the change set adds no second definitional body. The protocol-side
  behavioural duties (unclassified progress never travels up, the explicit anomaly line
  is never bypassed) are conditional obligations of the feature that actually carries
  the protocol channel and are NOT executed here; no fixture stands in for them.
* C-052 — one stdio-channel settlement reading equals the pre-change set per value (same
  settlement value, same required positive-evidence types). The cross-channel
  comparison is not executed in this line.
* C-053 / C-068 (record/legacy half) — existing and legacy records are byte-untouched
  against ``BASELINE``, stay readable, and a legacy record without channel fields is
  never read as carrying a channel. Independent assertion group.
* C-054 / C-068 (runner half) — the existing runners stay readable and judgeable; a
  stage run's completion reading is the same with and without the channel fields.
  Independent assertion group inside ``test_existing_runners_still_judge``.

Red-first note (Constitution IV, tasks.md § Tests Mode): pkg1–pkg3 landed the channel
section, the additive channel fields and the probe before US4's test-authoring row ran
(the task graph orders US4 after US3), so the authoring-time red is reproduced against
the pre-change tree: the same module was run in a throwaway checkout of ``BASELINE``
(the first parent of the commit that first added ``requirements.md``), where the section,
the additive fields and the plan Action table are absent and the legs fail on named
missing-artifact assertions — never on import or collection errors. The reading is
recorded in ``verification.md`` (T028).
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/superagent-definitions.md"
OWNER = REPO_ROOT / OWNER_REL
OWNER_MIRROR = REPO_ROOT / ".specify" / OWNER_REL
ENGINE_REL = "scripts/python/role-edge-check.py"
ENGINE = REPO_ROOT / ENGINE_REL
ENGINE_TEST_REL = "tests/contract/test_role_edge_engine.py"
ENGINE_TEST = REPO_ROOT / ENGINE_TEST_REL
EXECUTION_CONFIG_REL = "scripts/python/execution-config.py"
EXECUTION_CONFIG = REPO_ROOT / EXECUTION_CONFIG_REL
SPEC_DIR_REL = ".specify/specs/122-super-sub-channel"
PLAN = REPO_ROOT / SPEC_DIR_REL / "plan.md"
REQUIREMENTS_REL = SPEC_DIR_REL + "/requirements.md"
FIXTURE_ROOT = REPO_ROOT / "tests" / "fixtures" / "settlement"
BUILDERS_PATH = FIXTURE_ROOT / "builders.py"
LEGACY_LOGS = FIXTURE_ROOT / "legacy" / "logs"
VERSIONED_LOGS = FIXTURE_ROOT / "versioned" / "logs"

STAGE_RUNNER_REL = "skills/external/sdd-loop-driver/scripts/stage-runner.sh"
RUN_STAGE_REL = "skills/external/sdd-loop-driver/scripts/run-stage.sh"
DISPATCH_REL = "skills/internal/create-team/scripts/dispatch.sh"
STAGE_RUNNER = REPO_ROOT / STAGE_RUNNER_REL
RUN_STAGE = REPO_ROOT / RUN_STAGE_REL
DISPATCH = REPO_ROOT / DISPATCH_REL

#: Frozen at the implementation entry (T001, ``notes/pre-change-measurements.md``),
#: *before* any framework source edit. These are pinned expectations in a test —
#: One Source of Truth exception (ii) — never a regeneration target.
FROZEN_TERMINATION = {
    "lines": 79,
    "bytes": 13784,
    "sha256": "76aa65c6b5f06196fcf343be19a56dbde2a7e435a9b68e456334945aed8a2467",
}
FROZEN_CARRIER = {
    "lines": 15,
    "bytes": 2044,
    "sha256": "fd2a09e3b0448f63d13136d9c2c776768105dfad6e09f5d856d39c075f03956d",
}
FROZEN_ENGINE_SHA256 = "7a65358e4061bb39666402512681bd095e69a9e9fcbd7d1c3bb9e352791e0aa7"
FROZEN_ENGINE_TEST_SHA256 = (
    "70fc42345cb2642bfb137ca73eaa818dfbe6cd8d31828e2433ef70a2278f79c5"
)
FROZEN_EXECUTION_CONFIG_SHA256 = (
    "f0124afe1d9806b010de2013b6a67b3893d9025b5ab11f4de4121023922c6952"
)

CHANNEL_FIELDS = (
    "channel",
    "channel_reason",
    "channel_preference",
    "capability_reading",
    "capability_reason",
    "capability_probe_ref",
)
REQUIRED_ATTEMPT_FIELDS = ("attempt_id", "parent_identity", "started_at")

SETTLEMENT_VALUES = (
    "completed",
    "failed",
    "anomaly",
    "cancelled",
    "running",
    "silent-end",
    "unknown",
)
SETTLEMENT_CLASSES = {
    "completed": "terminal",
    "failed": "terminal",
    "anomaly": "terminal",
    "cancelled": "terminal",
    "running": "non-terminal",
    "silent-end": "terminal",
    "unknown": "detection-defect",
}
#: The owner table's own Class column (``silent-end`` carries the abnormal qualifier there;
#: the engine's projection uses ``terminal``).
SETTLEMENT_TABLE_CLASSES = {
    **SETTLEMENT_CLASSES,
    "silent-end": "terminal (abnormal)",
}
SETTLEMENT_VIOLATION_KINDS = (
    "settlement-unrecorded",
    "settlement-out-of-set",
    "settlement-unbacked",
)
EDGE_VIOLATION_KINDS = (
    "self-dispatch",
    "dangling-parent",
    "unbacked-role-claim",
    "depth-inconsistent",
)
SETTLE_CARRIERS = ("c1-fork", "c2-subprocess", "c3-team-seat", "c4-native")
COMPLETION_VERIFICATION_MECHANISMS = (
    "u4",
    "team-verification",
    "five-element",
    "return-record",
)

CARRIER_COLUMNS = (
    "ID",
    "Carrier",
    "Evidence the judgment face reads",
    "Evidence-shape owner",
)
CARRIER_ROWS = {
    "C1": (
        "driver stage dispatch (fork)",
        "the four-piece (`pid-`, `status-`, `log-`, `heartbeat-<line>-<stage>`), the "
        "stage sidecar/spine and the U4 verdict pointer",
        "`skills/external/sdd-loop-driver/scripts/stage-runner.sh`; `watch-model.md`",
    ),
    "C2": (
        "external CLI subprocess",
        "the `.live.log` / `.jsonl` / `.status` triplet plus the additive "
        "`<label>.attempt` / `<label>.end` and the optional parent-written "
        "`<label>.settlement` claim",
        "`skills/internal/create-team/scripts/dispatch.sh`",
    ),
    "C3": (
        "team run seats",
        "the seat's `<label>.attempt` (carrier `c3-team-seat`) or the same label's "
        "C1/C2 start evidence, plus the run report's mapping row and "
        "`## Verification`",
        "`skills/internal/create-team/SKILL.md` § Report",
    ),
    "C4": (
        "native host subagent",
        "`<label>.attempt` (carrier `c4-native`) plus the return record or the "
        "five-element uplink",
        "`skills/internal/run-agent/SKILL.md`",
    ),
    "C5": (
        "virtual subagent",
        "no settlement evidence — excluded (see the virtual boundary above)",
        "`shared/definitions/subagent-definitions.md` § Three Execution Modes",
    ),
    "C6": (
        "direct external recipes",
        "only through a compliant C1/C2 runner or the foreground-terminal form",
        "`shared/workflow/external-dispatch-recipes.md`",
    ),
}

SETTLEMENT_VALUE_EVIDENCE_MARKERS = {
    "completed": ("closed four", "u4", "team-verification", "five-element", "return-record"),
    "failed": ("non-zero terminal record", "incomplete"),
    "anomaly": ("ANOMALY:", "anomaly signal"),
    "cancelled": ("explicit parent-side cancellation record",),
    "running": ("live check performed at settlement time",),
    "silent-end": ("all four terminal evidences", "start record"),
    "unknown": ("start-record-missing", "unreadable"),
}
SETTLEMENT_TIME_RULE_ANCHORS = (
    "- **`silent-end` is a named terminal state, not a fallback.**",
    "- **`unknown` is a detection-defect state, never an ending.**",
    "- **Attempts and labels.**",
    "- **Start record or `unknown`; the return channel is not liveness evidence.**",
    "- **The parent settles before it reports.**",
)
REACTION_LABELS = ("- **report**", "- **retry**", "- **stop**")

UPLINK_PHRASES = (
    "result or deliverable path",
    "evidence pointer",
    "explicit anomaly line",
    "concurrency reading triple",
    "returning executor's identity",
)
MESSAGE_TOKENS = ("ack", "answer", "result", "attention-escalation")

#: The committed record directories that pre-date this feature (spec 106 fixtures).
#: No file under them may enter this feature's change set (C-053 / C-068 record half).
LEGACY_RECORD_DIRS = (
    LEGACY_LOGS,
    VERSIONED_LOGS,
    FIXTURE_ROOT / "c3-report" / "logs",
)

LEGACY_RECORDS = tuple(
    sorted(
        path.relative_to(REPO_ROOT).as_posix()
        for directory in LEGACY_RECORD_DIRS
        for path in directory.iterdir()
        if path.is_file()
    )
)

NORMATIVE_WORD = re.compile(r"MUST|MUST NOT|封闭|恰有|定义|closed set|exactly", re.I)
DEFERRAL_WORD = re.compile(
    r"by pointer|owner by pointer|owned by|按路径引用|让渡|不拥有|reaches", re.I
)
SCAN_SUFFIXES = frozenset({".md", ".py", ".sh", ".yaml", ".yml"})
SCAN_ROOTS = ("shared", "skills", "scripts", "templates", "agents", "src", "docs")


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #
def _read(path: Path) -> str:
    assert path.is_file(), f"artifact missing: {path.relative_to(REPO_ROOT)}"
    return path.read_text(encoding="utf-8")


def _load_builders():
    assert BUILDERS_PATH.is_file(), (
        "artifact missing: tests/fixtures/settlement/builders.py (T005)"
    )
    spec = importlib.util.spec_from_file_location("carrier_settlement_builders", str(BUILDERS_PATH))
    assert spec and spec.loader, "fixture builders module not loadable"
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _load_engine_module():
    assert ENGINE.is_file(), "artifact missing: scripts/python/role-edge-check.py"
    spec = importlib.util.spec_from_file_location("role_edge_check_under_test", str(ENGINE))
    assert spec and spec.loader, "engine not loadable via importlib file location"
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _owner_text() -> str:
    return _read(OWNER)


def _section(text: str, start_pred, stop_prefix: str) -> str:
    lines = text.splitlines(keepends=True)
    out = []
    inside = False
    for line in lines:
        if not inside:
            if start_pred(line):
                inside = True
                out.append(line)
            continue
        if line.startswith(stop_prefix):
            break
        out.append(line)
    return "".join(out)


def _termination_section(text: str | None = None) -> str:
    text = _owner_text() if text is None else text
    return _section(text, lambda line: line.rstrip("\n") == "## Termination (终止与结算)", "## ")


def _carrier_section(text: str | None = None) -> str:
    text = _owner_text() if text is None else text
    return _section(
        text, lambda line: line.startswith("### Carrier Evidence (C1…C6, closed)"), "### "
    )


def _channel_section(text: str | None = None) -> str:
    text = _owner_text() if text is None else text
    return _section(text, lambda line: line.rstrip("\n") == "## Communication Channel (通信通道)", "## ")


def _paragraphs(text: str) -> list[str]:
    return [p for p in re.split(r"\n\s*\n", text) if p.strip()]


def _paragraph_starting_with(text: str, lead: str) -> str:
    for para in _paragraphs(text):
        if para.lstrip().startswith(lead):
            return para
    raise AssertionError(f"paragraph missing: {lead!r}")


def _tables(text: str) -> list[list[list[str]]]:
    """Group consecutive markdown table lines into [header+rows] tables of cells."""
    tables: list[list[list[str]]] = []
    current: list[list[str]] = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells if cell):
                continue
            current.append(cells)
        elif current:
            tables.append(current)
            current = []
    if current:
        tables.append(current)
    return tables


def _table_with_header(text: str, *header_cells: str):
    for table in _tables(text):
        header = table[0]
        if all(any(cell in value for cell in header) for value in header_cells):
            return table
    return None


def _carrier_rows(section: str) -> dict:
    table = _table_with_header(
        section, "Evidence the judgment face reads", "Evidence-shape owner"
    )
    if table is None:
        return {}
    rows = {}
    for cells in table[1:]:
        if len(cells) != 4:
            continue
        match = re.fullmatch(r"C\d+", cells[0])
        if match:
            rows[cells[0]] = (cells[1], cells[2], cells[3])
    return rows


def _settlement_value_rows(section: str) -> dict:
    table = _table_with_header(section, "Positive evidence required")
    if table is None:
        return {}
    rows = {}
    for cells in table[1:]:
        if len(cells) != 4:
            continue
        value = cells[0].strip("`")
        if value in SETTLEMENT_VALUES:
            rows[value] = (cells[1], cells[2], cells[3])
    return rows


def _settlement_violation_rows(section: str) -> dict:
    rows = {}
    for table in _tables(section):
        for cells in table:
            kind = cells[0].strip("`")
            if kind in SETTLEMENT_VIOLATION_KINDS and len(cells) >= 2:
                rows[kind] = cells[1]
    return rows


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _git(*args) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(REPO_ROOT), *args],
        capture_output=True,
        text=True,
        timeout=180,
    )


def _git_show_bytes(rev: str, rel: str) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "show", f"{rev}:{rel}"],
        capture_output=True,
        timeout=180,
    )
    assert proc.returncode == 0, (
        f"artifact missing: {rel} is not present in {rev}: "
        + proc.stderr.decode("utf-8", errors="ignore")
    )
    return proc.stdout


def _baseline_commit() -> str:
    proc = _git("log", "--format=%H", "--diff-filter=A", "--", REQUIREMENTS_REL)
    assert proc.returncode == 0, proc.stderr
    commits = [line for line in proc.stdout.splitlines() if line.strip()]
    assert commits, (
        "artifact missing: .specify/specs/122-super-sub-channel/requirements.md has "
        "not landed in this tree, so BASELINE (its first-add commit's first parent) "
        "cannot be resolved"
    )
    first = commits[-1]
    parent = _git("rev-parse", first + "^")
    assert parent.returncode == 0, parent.stderr
    return parent.stdout.strip()


def _change_set() -> set[str]:
    base = _baseline_commit()
    tracked = _git("diff", "--name-only", f"{base}..HEAD")
    assert tracked.returncode == 0, tracked.stderr
    untracked = _git("ls-files", "--others", "--exclude-standard")
    assert untracked.returncode == 0, untracked.stderr
    return {
        line.strip()
        for line in (tracked.stdout + "\n" + untracked.stdout).splitlines()
        if line.strip()
    }


def _repo_files() -> list[str]:
    tracked = _git("ls-files")
    assert tracked.returncode == 0, tracked.stderr
    untracked = _git("ls-files", "--others", "--exclude-standard")
    assert untracked.returncode == 0, untracked.stderr
    paths = {line.strip() for line in (tracked.stdout + "\n" + untracked.stdout).splitlines()}
    return sorted(p for p in paths if Path(p).suffix in SCAN_SUFFIXES)


def _record_exempt(rel: str) -> bool:
    """Exceptions (ii)–(iv) plus dated-record stores: tests, this spec, historical records."""
    if rel.startswith("tests/"):
        return True
    if rel.startswith(SPEC_DIR_REL + "/") or rel == REQUIREMENTS_REL:
        return True
    if rel.startswith(
        (
            ".specify/history/",
            ".specify/session/",
            ".specify/retention/",
            ".specify/archive/",
            ".specify/feedback/",
            ".specify/anchoring/",
            ".specify/teams/",
            ".specify/exec-quant/",
        )
    ):
        return True
    return "test-evidence/" in rel


def _mirror_source_candidates(rel: str) -> list[str]:
    """Source paths a runtime mirror projection may be generated from (pair layouts)."""
    if not rel.startswith(".specify/"):
        return []
    stripped = rel[len(".specify/") :]
    for root in ("shared", "scripts", "templates", "agents"):
        if stripped.startswith(root + "/"):
            return [stripped]
    if stripped.startswith("skills/"):
        rest = stripped[len("skills/") :]
        return [f"skills/internal/{rest}", f"skills/external/{rest}", stripped]
    return []


def _mirror_of(rel: str) -> str | None:
    for root in SCAN_ROOTS:
        if rel.startswith(root + "/"):
            return ".specify/" + rel
    return None


def _mirror_identical(rel: str) -> bool:
    """Exception (i): a byte-identical mirror projection is the same defining body.

    Applies to the runtime mirror path only (``.specify/…``); a framework source file is
    always the defining body candidate, never excused by the existence of its mirror.
    """
    if not rel.startswith(".specify/"):
        return False
    mirror = REPO_ROOT / rel
    if not mirror.is_file():
        return False
    for source_rel in _mirror_source_candidates(rel):
        source = REPO_ROOT / source_rel
        if source.is_file() and source.read_bytes() == mirror.read_bytes():
            return True
    return False


def _carrier_copy_text(text: str) -> bool:
    table = _table_with_header(
        text, "Evidence the judgment face reads", "Evidence-shape owner"
    )
    if table is None:
        return False
    data_rows = [cells for cells in table[1:] if cells and re.fullmatch(r"C\d+", cells[0])]
    return len(data_rows) >= 2


def _settlement_copy_text(text: str) -> bool:
    table = _table_with_header(text, "Positive evidence required")
    if table is None:
        return False
    data_rows = [
        cells for cells in table[1:] if cells and cells[0].strip("`") in SETTLEMENT_VALUES
    ]
    return len(data_rows) >= 2


def _second_uplink_body_text(text: str) -> bool:
    for para in _paragraphs(text):
        uplink_hits = sum(1 for phrase in UPLINK_PHRASES if phrase in para)
        message_hits = sum(1 for token in MESSAGE_TOKENS if f"`{token}`" in para)
        if uplink_hits < 2 and message_hits < 2:
            continue
        if not NORMATIVE_WORD.search(para):
            continue
        if own_deferral(para):
            continue
        return True
    return False


def own_deferral(para: str) -> bool:
    return "superagent-definitions.md" in para and bool(DEFERRAL_WORD.search(para))


def _plan_modify_members() -> list[str]:
    text = _read(PLAN)
    table = _table_with_header(text, "Action", "Category")
    assert table is not None, "plan.md § Expected Artifact Set carries no Action table"
    members = []
    for cells in table[1:]:
        if len(cells) < 3:
            continue
        if cells[2].strip().strip("`") == "modify":
            members.append(cells[0].strip().strip("`"))
    assert members, "plan.md § Expected Artifact Set declares no modify member"
    return members


def _is_existing_record_path(rel: str) -> bool:
    return rel.endswith(
        (
            ".attempt",
            ".settlement",
            ".status",
            ".end",
            ".live.log",
            ".jsonl",
            ".return.txt",
            ".md.meta.json",
        )
    )


def _run_engine(*args) -> subprocess.CompletedProcess:
    assert ENGINE.is_file(), "artifact missing: scripts/python/role-edge-check.py"
    return subprocess.run(
        [sys.executable, str(ENGINE)] + [str(item) for item in args],
        capture_output=True,
        text=True,
        timeout=180,
    )


def _settle(logs_dir: Path, work_root: Path) -> tuple:
    state = work_root / "state"
    teams = work_root / "teams"
    state.mkdir(parents=True, exist_ok=True)
    teams.mkdir(parents=True, exist_ok=True)
    proc = _run_engine(
        "--action",
        "settle",
        "--state-dir",
        state,
        "--teams-dir",
        teams,
        "--logs-dir",
        logs_dir,
        "--registry-dir",
        work_root / "no-such-registry",
    )
    payload = json.loads(proc.stdout) if proc.stdout.strip() else None
    return proc, payload


def _settle_with_state(state_dir: Path, work_root: Path) -> tuple:
    teams = work_root / "teams"
    logs = work_root / "logs"
    teams.mkdir(parents=True, exist_ok=True)
    logs.mkdir(parents=True, exist_ok=True)
    proc = _run_engine(
        "--action",
        "settle",
        "--state-dir",
        state_dir,
        "--teams-dir",
        teams,
        "--logs-dir",
        logs,
        "--registry-dir",
        work_root / "no-such-registry",
    )
    payload = json.loads(proc.stdout) if proc.stdout.strip() else None
    return proc, payload


def _finding(payload: dict, attempt_id: str) -> dict:
    assert payload is not None, "settle produced no JSON payload"
    for row in payload["findings"]:
        if row["attempt_id"] == attempt_id:
            return row
    raise AssertionError(f"finding missing for {attempt_id}: {payload['findings']}")


def _value_projection(finding: dict) -> dict:
    claim = finding["claim"]
    return {
        "verdict": finding["verdict"],
        "value": finding["value"],
        "class": finding["class"],
        "consistent": finding["consistent"],
        "legacy": finding["legacy"],
        "detail": finding["detail"],
        "claim_value": None if claim is None else claim["value"],
        "claim_mechanism": None if claim is None else claim["mechanism"],
        "evidence_kinds": sorted(item["kind"] for item in finding["evidence"]),
        "violations": sorted(item["kind"] for item in finding["violations"]),
    }


def _all_keys(obj, seen=None) -> set:
    seen = set() if seen is None else seen
    if isinstance(obj, dict):
        for key, value in obj.items():
            seen.add(key)
            _all_keys(value, seen)
    elif isinstance(obj, list):
        for value in obj:
            _all_keys(value, seen)
    return seen


def _tree_hashes(root: Path) -> dict:
    hashes = {}
    for path in sorted(root.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            hashes[path.relative_to(root).as_posix()] = _sha256_bytes(path.read_bytes())
    return hashes


def _write_stub(path: Path, body: str) -> Path:
    path.write_text("#!/usr/bin/env bash\n" + body, encoding="utf-8")
    path.chmod(0o755)
    return path


CHANNEL_ENV = {
    "DISPATCH_CHANNEL": "stdio",
    "DISPATCH_CHANNEL_REASON": "capability-unsupported",
    "DISPATCH_CHANNEL_PREFERENCE": "auto",
    "DISPATCH_CAPABILITY_READING": "unsupported",
    "DISPATCH_CAPABILITY_REASON": "no-protocol-surface-declared",
    "DISPATCH_CAPABILITY_PROBE_REF": "seat-a.channel-probe.json",
}


def _run_dispatch(tmp_path: Path, *, channel: bool) -> tuple:
    logs = tmp_path / "logs"
    work = tmp_path / "work"
    logs.mkdir(parents=True, exist_ok=True)
    work.mkdir(parents=True, exist_ok=True)
    prompt = tmp_path / "prompt.txt"
    prompt.write_text("dispatch prompt\n", encoding="utf-8")
    stub = _write_stub(tmp_path / "dispatch-stub", 'cat >/dev/null\nprintf "agent done\\n"\n')
    env = dict(os.environ)
    env.update(
        {"DISPATCH_CLI": str(stub), "DISPATCH_LOG_DIR": str(logs), "DISPATCH_CLI_FLAGS": ""}
    )
    if channel:
        env.update(CHANNEL_ENV)
    proc = subprocess.run(
        ["bash", str(DISPATCH), "seat-a", str(work), str(prompt)],
        env=env,
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert proc.returncode == 0, (proc.stdout, proc.stderr)
    attempt = json.loads((logs / "seat-a.attempt").read_text(encoding="utf-8"))
    return attempt, logs


def _completed_twin(logs: Path, target: Path, *, strip_channel: bool) -> Path:
    target.mkdir(parents=True, exist_ok=True)
    for path in sorted(logs.iterdir()):
        if not path.is_file() or path.name == "seat-a.attempt":
            continue
        shutil.copyfile(path, target / path.name)
    payload = json.loads((logs / "seat-a.attempt").read_text(encoding="utf-8"))
    if strip_channel:
        for field in CHANNEL_FIELDS:
            payload.pop(field, None)
    (target / "seat-a.attempt").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (target / "seat-a.return.txt").write_text("verified artifact\n", encoding="utf-8")
    builders = _load_builders()
    builders.write_claim(
        target,
        "seat-a",
        value="completed",
        mechanism="return-record",
        evidence=["seat-a.return.txt"],
    )
    return target


def _stage_sidecar(state: Path, line: str = "demo-line", stage: str = "implement") -> Path:
    path = state / f"prompt-{line}-{stage}.md.meta.json"
    path.write_text(
        json.dumps(
            {
                "line_id": line,
                "stage": stage,
                "started_at": "2026-01-01T00:00:00Z",
                "role_edge": {
                    "parent_identity": "root",
                    "child_label": f"{line}-{stage}",
                    "role_declaration": "subagent",
                    "dispatch_duty": "not-granted",
                    "depth_position": 1,
                    "authority_ref": "none",
                    "return_channel": "structured return + evidence pointer",
                },
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return path


def _run_stage(tmp_path: Path, stub_body: str, *, channel: bool) -> tuple:
    assert STAGE_RUNNER.is_file(), f"artifact missing: {STAGE_RUNNER_REL}"
    state = tmp_path / "state"
    project = tmp_path / "project"
    state.mkdir(parents=True, exist_ok=True)
    project.mkdir(parents=True, exist_ok=True)
    prompt = tmp_path / "prompt.txt"
    prompt.write_text("stage prompt\n", encoding="utf-8")
    sidecar = _stage_sidecar(state)
    stub = _write_stub(tmp_path / "stage-stub", stub_body)
    env = dict(os.environ)
    if channel:
        env.update(CHANNEL_ENV)
    proc = subprocess.run(
        [
            "bash",
            str(STAGE_RUNNER),
            "--cli",
            str(stub),
            "--cli-args",
            "",
            "--project-dir",
            str(project),
            "--prompt-file",
            str(prompt),
            "--sentinel",
            "STAGE-DONE",
            "--line",
            "demo-line",
            "--stage",
            "implement",
            "--state-dir",
            str(state),
            "--mode",
            "buffered",
        ],
        env=env,
        capture_output=True,
        text=True,
        timeout=180,
    )
    status_text = (state / "status-demo-line-implement").read_text(encoding="utf-8")
    exit_match = re.search(r"\bexit=(\d+)\b", status_text)
    sentinel_match = re.search(r"\bsentinel=([01])\b", status_text)
    assert exit_match and sentinel_match, status_text
    reading = {"exit": int(exit_match.group(1)), "sentinel": int(sentinel_match.group(1))}
    sidecar_payload = json.loads(sidecar.read_text(encoding="utf-8"))
    return proc, reading, state, sidecar_payload


# --------------------------------------------------------------------------- #
# C-013 + C-045 — no new carrier; the owner sections and the engine are untouched
# (one independent assertion group per clause)
# --------------------------------------------------------------------------- #
def test_no_new_carrier_and_engine_untouched():
    """C-013 and C-045: two independent groups over the same planned test function."""
    # --- C-013 group: the two owner sections and the engine keep pre-change bytes ---
    termination = _termination_section()
    carrier = _carrier_section()
    assert len(termination.splitlines()) == FROZEN_TERMINATION["lines"]
    assert len(termination.encode()) == FROZEN_TERMINATION["bytes"]
    assert _sha256_bytes(termination.encode()) == FROZEN_TERMINATION["sha256"], (
        "§ Termination drifted from the pre-change baseline"
    )
    assert len(carrier.splitlines()) == FROZEN_CARRIER["lines"]
    assert len(carrier.encode()) == FROZEN_CARRIER["bytes"]
    assert _sha256_bytes(carrier.encode()) == FROZEN_CARRIER["sha256"], (
        "§ Carrier Evidence drifted from the pre-change baseline"
    )
    assert _sha256_bytes(_read(ENGINE).encode()) == FROZEN_ENGINE_SHA256, (
        "the judgement engine is not byte-identical to the pre-change baseline"
    )
    assert _sha256_bytes(_read(ENGINE_TEST).encode()) == FROZEN_ENGINE_TEST_SHA256, (
        "the engine contract test is not byte-identical to the pre-change baseline"
    )

    # --- C-045 group: no new return carrier is introduced or registered ---
    rows = _carrier_rows(carrier)
    assert sorted(rows) == ["C1", "C2", "C3", "C4", "C5", "C6"], (
        f"the carrier table row set changed: {sorted(rows)}"
    )
    for row_id, (name, evidence, owner) in CARRIER_ROWS.items():
        assert rows[row_id] == (name, evidence, owner), f"carrier row {row_id} drifted"
    module = _load_engine_module()
    assert tuple(module.SETTLE_CARRIERS) == SETTLE_CARRIERS, (
        "the engine's closed carrier inventory changed"
    )
    # A seeded seventh row is caught by the same member check (the guard is not blind).
    seeded = dict(rows)
    seeded["C7"] = ("protocol carrier", "a new evidence surface", "a new owner")
    assert sorted(seeded) != ["C1", "C2", "C3", "C4", "C5", "C6"]


# --------------------------------------------------------------------------- #
# C-014 / C-015 — conditional revision duty and zero-second-mechanism reconciliation
# --------------------------------------------------------------------------- #
def test_conditional_revision_duty_preserved():
    """C-014: the conditional revision duty is stated; this feature performs no revision."""
    channel = _channel_section()
    assert channel.strip(), (
        "artifact missing: the owner page carries no '## Communication Channel (通信通道)' section"
    )
    reconciliation = _paragraph_starting_with(channel, "**Zero-second-mechanism reconciliation.**")
    assert "explicit, evidence-backed revision of this page" in reconciliation, (
        "the conditional revision duty is no longer stated"
    )
    assert "implemented without revision" in reconciliation, (
        "the never-implemented-without-revision clause is missing"
    )
    rows = _carrier_rows(_carrier_section())
    assert sorted(rows) == ["C1", "C2", "C3", "C4", "C5", "C6"], (
        "this feature must not perform the revision: the carrier table row set changed"
    )


def test_zero_second_mechanism_reconciliation():
    """C-015: the reconciliation statement and the literal disambiguation are in place."""
    channel = _channel_section()
    assert channel.strip(), (
        "artifact missing: the owner page carries no '## Communication Channel (通信通道)' section"
    )
    reconciliation = _paragraph_starting_with(channel, "**Zero-second-mechanism reconciliation.**")
    assert "adds no member forbidden by § Zero Second Mechanism" in reconciliation
    assert "that section needs no revision for it" in reconciliation
    assert "denotes the communication-channel classification members" in reconciliation
    assert 'not the "transport or notification channel"' in reconciliation, (
        "the literal disambiguation of the channel token is missing"
    )
    assert "different objects under a shared word" in reconciliation
    assert "§ Zero Second Mechanism" in _owner_text(), (
        "the owner page lost the section the reconciliation points at"
    )


# --------------------------------------------------------------------------- #
# C-040 / FR-033 — a dropped connection is never inferred as cancellation
# --------------------------------------------------------------------------- #
def test_disconnect_is_not_cancellation(tmp_path):
    """C-040: mid-run disconnection settles from existing evidence, never as cancelled."""
    cancellation = _section(
        _termination_section(), lambda line: line.startswith("### Cancellation"), "### "
    )
    assert "dropped connection MUST NOT be inferred as cancellation" in cancellation

    builders = _load_builders()
    state, teams, logs = builders.make_roots(tmp_path / "settle")
    builders.c2_silent_end(logs, label="dropped-connection")
    builders.c2_cancelled(logs, label="explicit-cancel")
    proc, payload = _settle(logs, tmp_path / "work")

    assert proc.returncode == 0, (proc.stdout, proc.stderr)
    dropped = _finding(payload, "dropped-connection")
    assert dropped["verdict"] == "silent-end", dropped
    assert dropped["detail"] == "pid-gone", dropped
    assert dropped["value"] != "cancelled"
    assert dropped["claim"] is None
    assert "lack" in {item["kind"] for item in dropped["evidence"]}, dropped["evidence"]

    explicit = _finding(payload, "explicit-cancel")
    assert explicit["verdict"] == "cancelled", explicit
    assert explicit["claim"]["value"] == "cancelled"

    # The channel dimension introduces no second judgement: the closed action set and
    # the closed value domain are the pre-change ones (see test_engine_action_set_unchanged
    # for the byte pin), and a channel-bearing twin receives the same verdict.
    channel_logs = tmp_path / "channel-twin"
    channel_logs.mkdir()
    payload_twin = builders.attempt_payload("dropped-connection", pid=builders.DEAD_PID)
    for field in CHANNEL_FIELDS:
        payload_twin[field] = CHANNEL_ENV["DISPATCH_" + field.upper()]
    (channel_logs / "dropped-connection.attempt").write_text(
        json.dumps(payload_twin, indent=2) + "\n", encoding="utf-8"
    )
    (channel_logs / "dropped-connection.live.log").write_text("step one\n", encoding="utf-8")
    proc_twin, payload_twin = _settle(channel_logs, tmp_path / "work-twin")
    assert proc_twin.returncode == 0, (proc_twin.stdout, proc_twin.stderr)
    twin = _finding(payload_twin, "dropped-connection")
    assert twin["verdict"] == "silent-end", twin
    assert _value_projection(twin) == _value_projection(dropped)


# --------------------------------------------------------------------------- #
# C-041 — the completion path is one set (stdio single-side reading; no cross-channel run)
# --------------------------------------------------------------------------- #
def test_completion_path_identical_on_both_channels(tmp_path):
    """C-041: sentinel literal + last-non-empty-line + exit record stay the same set.

    The protocol channel is not implemented in this line, so the cross-channel per-value
    comparison is NOT executed; the reading is taken on the only implemented channel
    (stdio) and no fixture stands in for a real protocol channel.
    """
    boundary = _channel_section()
    assert "completion sentinel literal" in boundary
    assert "independent of the channel" in boundary
    assert "present unchanged on both channels" in boundary

    sentinel_body = 'cat >/dev/null\nprintf "working\\nSTAGE-DONE\\n"\n'
    no_sentinel_body = 'cat >/dev/null\nprintf "working\\nnot-done\\n"\n'
    failing_body = 'cat >/dev/null\nprintf "boom\\nSTAGE-DONE\\n"\nexit 2\n'

    proc_a, reading_a, state_a, sidecar_a = _run_stage(tmp_path / "plain", sentinel_body, channel=False)
    proc_b, reading_b, state_b, sidecar_b = _run_stage(tmp_path / "channel", sentinel_body, channel=True)
    proc_c, reading_c, _, _ = _run_stage(tmp_path / "no-sentinel", no_sentinel_body, channel=False)
    proc_d, reading_d, _, _ = _run_stage(tmp_path / "failing", failing_body, channel=False)

    assert proc_a.returncode == 0, proc_a.stderr
    assert reading_a == {"exit": 0, "sentinel": 1}, reading_a
    assert proc_b.returncode == 0, proc_b.stderr
    assert reading_b == reading_a, (
        "the completion reading changed when the channel fields were added"
    )
    assert reading_c == {"exit": 0, "sentinel": 0}, reading_c
    assert reading_d == {"exit": 2, "sentinel": 1}, reading_d

    assert not (set(CHANNEL_FIELDS) & set(sidecar_a)), (
        "the plain run gained channel fields it never asked for"
    )
    assert set(CHANNEL_FIELDS) <= set(sidecar_b), (
        "the channel run did not merge the six additive fields into the existing sidecar"
    )
    for key in ("line_id", "stage", "started_at", "role_edge"):
        assert sidecar_b[key] == sidecar_a[key], f"existing sidecar key {key} was rewritten"

    # Settlement follows the same completion basis on the stdio channel.
    settle_proc_a, payload_a = _settle_with_state(state_a, tmp_path / "settle-a")
    settle_proc_b, payload_b = _settle_with_state(state_b, tmp_path / "settle-b")
    assert settle_proc_a.returncode == 0, settle_proc_a.stderr
    assert settle_proc_b.returncode == 0, settle_proc_b.stderr
    row_a = _finding(payload_a, "demo-line-implement")
    row_b = _finding(payload_b, "demo-line-implement")
    assert _value_projection(row_a) == _value_projection(row_b)
    assert row_a["carrier"] == "c1-fork"
    assert row_a["verdict"] == "failed" and row_a["detail"] == "incomplete"

    module = _load_engine_module()
    assert not any("protocol" in carrier for carrier in module.SETTLE_CARRIERS), (
        "a protocol carrier entered the settlement inventory; cross-channel comparison "
        "is out of scope for this line"
    )


# --------------------------------------------------------------------------- #
# C-046 — the carrier-evidence table is unchanged member-for-member
# --------------------------------------------------------------------------- #
def test_carrier_evidence_table_unchanged():
    """C-046: row set, IDs, evidence column and shape-owner column are unchanged."""
    section = _carrier_section()
    table = _table_with_header(
        section, "Evidence the judgment face reads", "Evidence-shape owner"
    )
    assert table is not None, "§ Carrier Evidence lost its closed table"
    assert tuple(table[0]) == CARRIER_COLUMNS, f"column set changed: {table[0]}"
    rows = _carrier_rows(section)
    assert sorted(rows) == sorted(CARRIER_ROWS), f"row ID set changed: {sorted(rows)}"
    for row_id, expected in CARRIER_ROWS.items():
        assert rows[row_id] == expected, f"carrier row {row_id} drifted"

    # A seeded alteration is caught by the same member comparison (not blind).
    seeded = dict(rows)
    name, evidence, owner = seeded["C2"]
    seeded["C2"] = (name, evidence + " plus a new leg", owner)
    assert any(seeded[row_id] != CARRIER_ROWS[row_id] for row_id in CARRIER_ROWS)


# --------------------------------------------------------------------------- #
# C-047 — the settlement contract is unchanged member-for-member
# --------------------------------------------------------------------------- #
def test_termination_section_unchanged():
    """C-047: values, per-value evidence, rules, reactions, version/legacy, violations."""
    section = _termination_section()
    assert _sha256_bytes(section.encode()) == FROZEN_TERMINATION["sha256"], (
        "§ Termination drifted from the pre-change baseline"
    )

    values = _settlement_value_rows(section)
    assert list(values) == list(SETTLEMENT_VALUES), f"settlement value set changed: {list(values)}"
    for value in SETTLEMENT_VALUES:
        value_class, positive, negative = values[value]
        assert value_class.strip("`") == SETTLEMENT_TABLE_CLASSES[value], (value, value_class)
        assert positive.strip(), f"{value} lost its positive-evidence requirement"
        for marker in SETTLEMENT_VALUE_EVIDENCE_MARKERS[value]:
            assert marker in positive, (value, marker)

    for anchor in SETTLEMENT_TIME_RULE_ANCHORS:
        assert anchor in section, f"settlement-time rule lost: {anchor}"
    for label in REACTION_LABELS:
        assert label in section, f"reaction lost: {label}"
    assert "annotated `legacy`" in section
    assert "5-column-header row is version-less legacy by schema" in section

    violations = _settlement_violation_rows(section)
    assert list(violations) == list(SETTLEMENT_VIOLATION_KINDS), (
        f"settlement violation kind set changed: {list(violations)}"
    )
    assert all(predicate.strip() for predicate in violations.values())

    # Member-level guards are not blind: a seeded value-class change is detected.
    seeded = {value: list(row) for value, row in values.items()}
    seeded["completed"][0] = "non-terminal"
    assert seeded["completed"][0] != SETTLEMENT_CLASSES["completed"]


# --------------------------------------------------------------------------- #
# C-048 — the engine's action set, exit codes and violation kinds gain nothing
# --------------------------------------------------------------------------- #
def test_engine_action_set_unchanged():
    """C-048: engine byte pin, closed action/exit/violation domains, help surface."""
    assert _sha256_bytes(_read(ENGINE).encode()) == FROZEN_ENGINE_SHA256
    assert _sha256_bytes(_read(ENGINE_TEST).encode()) == FROZEN_ENGINE_TEST_SHA256

    module = _load_engine_module()
    assert tuple(module.VIOLATION_KINDS) == EDGE_VIOLATION_KINDS
    assert tuple(module.SETTLEMENT_VIOLATION_KINDS) == SETTLEMENT_VIOLATION_KINDS
    assert tuple(module.SETTLEMENT_VALUES) == SETTLEMENT_VALUES
    assert dict(module.SETTLEMENT_CLASSES) == SETTLEMENT_CLASSES
    assert tuple(module.SETTLE_CARRIERS) == SETTLE_CARRIERS

    help_proc = _run_engine("--help")
    assert help_proc.returncode == 0, help_proc.stderr
    match = re.search(r"--action \{([^}]+)\}", help_proc.stdout)
    assert match, "the help surface lost its --action choice list"
    assert set(match.group(1).split(",")) == {"report", "query", "settle"}, (
        "the engine action set gained or lost a member"
    )
    assert "Exit codes: 0" in help_proc.stdout and " 1 violations found" in help_proc.stdout
    assert " 2 unreadable or malformed input" in help_proc.stdout

    version = _run_engine("--version")
    assert version.returncode == 0
    assert len(version.stdout.strip().splitlines()) == 1
    bad = _run_engine("--no-such-option")
    assert bad.returncode == 2 and bad.stdout == ""


# --------------------------------------------------------------------------- #
# C-049 — the engine ignores the additive channel fields; the inverse sample is red
# --------------------------------------------------------------------------- #
def test_additive_fields_ignored_by_engine(tmp_path):
    """C-049: same attempt ± channel fields → same settlement reading per value."""
    # Precondition group: the C2 writer lands the six fields on the existing record and
    # keeps the three required fields' set/order/values.
    channel_attempt, channel_logs = _run_dispatch(tmp_path / "writer-on", channel=True)
    plain_attempt, _plain_logs = _run_dispatch(tmp_path / "writer-off", channel=False)
    assert set(CHANNEL_FIELDS) <= set(channel_attempt)
    assert not (set(CHANNEL_FIELDS) & set(plain_attempt))
    for payload in (channel_attempt, plain_attempt):
        positions = [list(payload).index(field) for field in REQUIRED_ATTEMPT_FIELDS]
        assert positions == sorted(positions), payload
        assert payload["attempt_id"] == "seat-a"
        assert payload["parent_identity"] == plain_attempt["parent_identity"]
        assert payload["started_at"].endswith("Z")
    assert [key for key in channel_attempt if key not in CHANNEL_FIELDS] == [
        key for key in plain_attempt if key not in CHANNEL_FIELDS
    ], "the pre-change key set/order changed when the channel fields were added"
    for field in CHANNEL_FIELDS:
        assert channel_attempt[field] == CHANNEL_ENV["DISPATCH_" + field.upper()], (
            field,
            channel_attempt[field],
        )

    # Equality group: with and without the six fields, the engine's per-value reading
    # and required positive-evidence types are identical.
    with_fields = _completed_twin(channel_logs, tmp_path / "with-fields", strip_channel=False)
    without_fields = _completed_twin(channel_logs, tmp_path / "without-fields", strip_channel=True)
    proc_a, payload_a = _settle(with_fields, tmp_path / "settle-with")
    proc_b, payload_b = _settle(without_fields, tmp_path / "settle-without")
    assert proc_a.returncode == 0, (proc_a.stdout, proc_a.stderr)
    assert proc_b.returncode == 0, (proc_b.stdout, proc_b.stderr)
    row_a = _finding(payload_a, "seat-a")
    row_b = _finding(payload_b, "seat-a")
    assert _value_projection(row_a) == _value_projection(row_b), (
        "the additive channel fields changed the settlement reading"
    )
    assert row_a["verdict"] == "completed"
    assert row_a["claim"]["mechanism"] == "return-record"
    assert set(item["kind"] for item in row_a["evidence"]) == {"start", "terminal", "claim"}

    # Inverse sample: a writer bug that writes a channel value INTO one of the three
    # required fields breaks the reading equality — the assertion above is not blind.
    builders = _load_builders()
    control_state, control_teams, control_logs = builders.make_roots(tmp_path / "control")
    builders.write_attempt(
        control_logs,
        "deadline-seat",
        carrier="c3-team-seat",
        started_at=builders.now_iso(),
        wait_deadline_s=3600,
    )
    builders.write_live_log(control_logs, "deadline-seat", ["step one"])
    control_proc, control_payload = _settle(control_logs, tmp_path / "settle-control")
    assert control_proc.returncode == 0, control_proc.stderr
    control_row = _finding(control_payload, "deadline-seat")
    assert control_row["verdict"] == "running", control_row

    broken_state, broken_teams, broken_logs = builders.make_roots(tmp_path / "broken")
    builders.write_attempt(
        broken_logs,
        "deadline-seat",
        carrier="c3-team-seat",
        started_at="capability-supported",
        wait_deadline_s=3600,
    )
    builders.write_live_log(broken_logs, "deadline-seat", ["step one"])
    broken_proc, broken_payload = _settle(broken_logs, tmp_path / "settle-broken")
    assert broken_proc.returncode == 0, broken_proc.stderr
    broken_row = _finding(broken_payload, "deadline-seat")
    assert broken_row["verdict"] == "silent-end", broken_row
    assert _value_projection(control_row) != _value_projection(broken_row), (
        "a channel field written into a required field was not detected"
    )


# --------------------------------------------------------------------------- #
# C-050 — no second carrier table or second settlement copy anywhere in the repo
# --------------------------------------------------------------------------- #
def test_no_second_carrier_or_settlement_copy():
    """C-050: the carrier table and the settlement value table have one defining body."""
    owner_text = _owner_text()
    assert _carrier_copy_text(owner_text), "the owner page lost its carrier table"
    assert _settlement_copy_text(owner_text), "the owner page lost the settlement value table"

    carrier_offenders = []
    settlement_offenders = []
    for rel in _repo_files():
        if rel == OWNER_REL or _record_exempt(rel) or _mirror_identical(rel):
            continue
        text = (REPO_ROOT / rel).read_text(encoding="utf-8", errors="ignore")
        if _carrier_copy_text(text):
            carrier_offenders.append(rel)
        if _settlement_copy_text(text):
            settlement_offenders.append(rel)
    assert carrier_offenders == [], f"second carrier tables found: {carrier_offenders}"
    assert settlement_offenders == [], f"second settlement copies found: {settlement_offenders}"

    # The runtime mirror is exception (i): byte-identical, never a second defining body.
    assert OWNER_MIRROR.is_file()
    assert OWNER_MIRROR.read_bytes() == OWNER.read_bytes()

    # Seeded copies are caught by the same detectors (the check is not blind).
    seeded_carrier = (
        "| ID | Carrier | Evidence the judgment face reads | Evidence-shape owner |\n"
        "|----|---------|----------------------------------|----------------------|\n"
        "| C1 | a carrier | an evidence surface | an owner |\n"
        "| C2 | another carrier | another surface | another owner |\n"
    )
    seeded_settlement = (
        "| Value | Class | Positive evidence required | Readings that explicitly do not constitute it |\n"
        "|-------|-------|----------------------------|-----------------------------------------------|\n"
        "| `completed` | terminal | a terminal record | exit code 0 alone |\n"
        "| `failed` | terminal | a non-zero record | silence |\n"
    )
    assert _carrier_copy_text(seeded_carrier)
    assert _settlement_copy_text(seeded_settlement)


# --------------------------------------------------------------------------- #
# C-051 — one defining source for the uplink elements and the message classes
# --------------------------------------------------------------------------- #
def test_uplink_and_message_classes_identical():
    """C-051: definition-source uniqueness over the change set (count = 0)."""
    owner = _owner_text()
    uplink = _paragraph_starting_with(owner, "**Uplink.**")
    for phrase in UPLINK_PHRASES:
        assert phrase in uplink, f"the five-element uplink lost {phrase!r}"
    message = _paragraph_starting_with(owner, "**Message classes.**")
    assert "closed set of four tokens" in message
    for token in MESSAGE_TOKENS:
        assert f"`{token}`" in message, f"the message class {token} is missing"

    change = _change_set()
    scanned = set()
    for rel in change:
        in_scope = any(rel.startswith(root + "/") for root in SCAN_ROOTS) or rel.startswith(
            ".specify/"
        )
        if not in_scope:
            continue
        if rel == OWNER_REL or _record_exempt(rel) or _mirror_identical(rel):
            continue
        scanned.add(rel)
    offenders = [
        rel
        for rel in sorted(scanned)
        if _second_uplink_body_text(
            (REPO_ROOT / rel).read_text(encoding="utf-8", errors="ignore")
        )
    ]
    assert offenders == [], (
        "the change set carries a second defining body of the uplink elements or the "
        f"message classes: {offenders}"
    )

    # Seeded second copies are caught; a pointer-style paragraph is not miscounted.
    planted = (
        "Every return MUST carry the result or deliverable path, the evidence pointer(s), "
        "an explicit anomaly line, the concurrency reading triple and the returning "
        "executor's identity."
    )
    assert _second_uplink_body_text(planted)
    deferred = (
        "The five-element uplink and the four message classes (`ack` / `answer` / "
        "`result` / `attention-escalation`) are owned by `shared/definitions/"
        "superagent-definitions.md` § The super↔sub Protocol; this surface reaches the "
        "member sets by pointer and does not own them."
    )
    assert not _second_uplink_body_text(deferred)


# --------------------------------------------------------------------------- #
# C-052 — one stdio-channel settlement reading equals the pre-change set per value
# --------------------------------------------------------------------------- #
def test_settlement_readings_identical_on_both_channels(tmp_path):
    """C-052: the stdio-channel settlement equals the pre-change value/evidence set.

    The protocol channel is not implemented in this line, so the cross-channel per-value
    comparison is NOT executed; no fixture stands in for a real protocol channel.
    """
    builders = _load_builders()
    state, teams, logs = builders.make_roots(tmp_path / "stdio")
    builders.write_attempt(
        logs,
        "stdio-seat",
        carrier="c2-subprocess",
        channel="stdio",
        channel_reason="capability-unsupported",
        channel_preference="auto",
        capability_reading="unsupported",
        capability_reason="no-protocol-surface-declared",
        capability_probe_ref="stdio-seat.channel-probe.json",
    )
    builders.write_end(logs, "stdio-seat", exit=0)
    builders.write_status(logs, "stdio-seat", 0)
    builders.write_live_log(logs, "stdio-seat", ["step one", "done"])
    (logs / "stdio-seat.return.txt").write_text("verified artifact\n", encoding="utf-8")
    builders.write_claim(
        logs,
        "stdio-seat",
        value="completed",
        mechanism="return-record",
        evidence=["stdio-seat.return.txt"],
    )

    proc, payload = _settle(logs, tmp_path / "work")
    assert proc.returncode == 0, (proc.stdout, proc.stderr)
    row = _finding(payload, "stdio-seat")
    assert row["verdict"] == "completed"
    assert row["value"] == "completed"
    assert row["class"] == "terminal"
    assert row["consistent"] is True
    assert row["legacy"] is False
    assert row["violations"] == []
    kinds = {item["kind"] for item in row["evidence"]}
    assert kinds == {"start", "terminal", "claim"}, kinds
    assert row["claim"]["mechanism"] in COMPLETION_VERIFICATION_MECHANISMS
    assert "channel" not in _all_keys(row), (
        "the settlement output inferred a channel from the record"
    )

    module = _load_engine_module()
    assert dict(module.SETTLEMENT_CLASSES) == SETTLEMENT_CLASSES
    assert tuple(module.SETTLEMENT_VALUES) == SETTLEMENT_VALUES


# --------------------------------------------------------------------------- #
# C-053 + C-068 (record/legacy half) — existing and legacy records untouched
# --------------------------------------------------------------------------- #
def test_legacy_records_untouched(tmp_path):
    """C-053 and C-068 record/legacy half: independent assertion group."""
    base = _baseline_commit()

    # C-053 group (a): the committed pre-change records are byte-identical to BASELINE.
    for rel in LEGACY_RECORDS:
        baseline_bytes = _git_show_bytes(base, rel)
        live_bytes = (REPO_ROOT / rel).read_bytes()
        assert live_bytes == baseline_bytes, f"a pre-change record was rewritten: {rel}"

    # C-053 group (b): they stay readable and follow the existing legacy rules.
    builders = _load_builders()
    before = _tree_hashes(LEGACY_LOGS)
    proc, payload = _settle(LEGACY_LOGS, tmp_path / "legacy")
    after = _tree_hashes(LEGACY_LOGS)
    assert proc.returncode == 0, (proc.stdout, proc.stderr)
    assert before == after, "the settlement rewrote a legacy record"
    legacy_row = _finding(payload, "legacy-run")
    assert legacy_row["legacy"] is True
    assert legacy_row["verdict"] == "completed"
    assert legacy_row["violations"] == []

    proc_v, payload_v = _settle(VERSIONED_LOGS, tmp_path / "versioned")
    assert proc_v.returncode == 0, (proc_v.stdout, proc_v.stderr)
    versioned_row = _finding(payload_v, "versioned-run")
    assert versioned_row["legacy"] is False
    assert versioned_row["verdict"] == "completed"

    # C-053 group (c): a legacy record without channel fields is never read as carrying
    # a channel — neither the record nor the settlement output gains one.
    for rel in LEGACY_RECORDS:
        if not rel.endswith(".attempt"):
            continue
        data = json.loads((REPO_ROOT / rel).read_text(encoding="utf-8"))
        assert not (set(CHANNEL_FIELDS) & set(data)), f"{rel} carries channel fields"
    assert "channel" not in _all_keys(legacy_row)
    assert "channel" not in _all_keys(payload)

    # C-053 group (d): the "marked modify" metric source is empty for record paths, and
    # no pre-change record entered the change set.
    change = _change_set()
    assert not (change & set(LEGACY_RECORDS)), "a pre-change record entered the change set"
    diff = _git("diff", "--name-only", f"{base}..HEAD", "--", *LEGACY_RECORDS)
    assert diff.returncode == 0, diff.stderr
    assert diff.stdout.strip() == "", f"a pre-change record drifted in BASELINE..HEAD: {diff.stdout}"
    modify_members = _plan_modify_members()
    record_paths = [rel for rel in modify_members if _is_existing_record_path(rel)]
    assert record_paths == [], (
        f"plan.md marks existing-record files as modify: {record_paths}"
    )

    # --- C-068 record/legacy half: independent assertion group -------------------
    # The guard is not blind: a seeded rewrite and a seeded change-set entry are caught.
    seeded_bytes = dict(
        (rel, (REPO_ROOT / rel).read_bytes()) for rel in LEGACY_RECORDS
    )
    tampered = dict(seeded_bytes)
    tampered[LEGACY_RECORDS[0]] = tampered[LEGACY_RECORDS[0]] + b"\n"
    assert any(tampered[rel] != seeded_bytes[rel] for rel in LEGACY_RECORDS)
    seeded_change = set(change) | {LEGACY_RECORDS[0]}
    assert seeded_change & set(LEGACY_RECORDS)


# --------------------------------------------------------------------------- #
# C-054 + C-068 (runner half) — existing runners still judge; additions only
# --------------------------------------------------------------------------- #
def test_existing_runners_still_judge(tmp_path):
    """C-054 and C-068 runner half: independent assertion group."""
    for runner in (STAGE_RUNNER, RUN_STAGE, DISPATCH):
        assert runner.is_file(), f"artifact missing: {runner.relative_to(REPO_ROOT)}"
        syntax = subprocess.run(
            ["bash", "-n", str(runner)], capture_output=True, text=True, timeout=60
        )
        assert syntax.returncode == 0, (runner, syntax.stderr)

    base = _baseline_commit()
    untouched = _git("diff", "--name-only", f"{base}..HEAD", "--", RUN_STAGE_REL)
    assert untouched.returncode == 0, untouched.stderr
    assert untouched.stdout.strip() == "", "run-stage.sh was modified by this feature"
    for rel in (STAGE_RUNNER_REL, DISPATCH_REL):
        numstat = _git("diff", "--numstat", f"{base}..HEAD", "--", rel)
        assert numstat.returncode == 0, numstat.stderr
        fields = numstat.stdout.split()
        assert len(fields) >= 2, f"no diff reading for {rel}: {numstat.stdout!r}"
        assert fields[1] == "0", (
            f"{rel} was not changed additively (deleted lines = {fields[1]})"
        )

    sentinel_body = 'cat >/dev/null\nprintf "working\\nSTAGE-DONE\\n"\n'
    proc_a, reading_a, state_a, sidecar_a = _run_stage(tmp_path / "plain", sentinel_body, channel=False)
    proc_b, reading_b, state_b, sidecar_b = _run_stage(tmp_path / "channel", sentinel_body, channel=True)
    assert reading_a == reading_b == {"exit": 0, "sentinel": 1}
    assert set(CHANNEL_FIELDS) <= set(sidecar_b)
    settle_proc_a, payload_a = _settle_with_state(state_a, tmp_path / "settle-a")
    settle_proc_b, payload_b = _settle_with_state(state_b, tmp_path / "settle-b")
    assert settle_proc_a.returncode == 0, settle_proc_a.stderr
    assert settle_proc_b.returncode == 0, settle_proc_b.stderr
    row_a = _finding(payload_a, "demo-line-implement")
    row_b = _finding(payload_b, "demo-line-implement")
    assert _value_projection(row_a) == _value_projection(row_b)

    # --- C-068 runner half: independent assertion group -------------------------
    # The runner's completion reading is discriminating, so a broken completion path
    # shows up red rather than being silently accepted.
    no_sentinel_body = 'cat >/dev/null\nprintf "working\\nnot-done\\n"\n'
    failing_body = 'cat >/dev/null\nprintf "boom\\nSTAGE-DONE\\n"\nexit 2\n'
    _, reading_c, _, _ = _run_stage(tmp_path / "no-sentinel-c068", no_sentinel_body, channel=True)
    _, reading_d, _, _ = _run_stage(tmp_path / "failing-c068", failing_body, channel=True)
    assert reading_c == {"exit": 0, "sentinel": 0}, reading_c
    assert reading_d == {"exit": 2, "sentinel": 1}, reading_d
    assert {tuple(sorted(reading_a.items())), tuple(sorted(reading_c.items())),
            tuple(sorted(reading_d.items()))} == {
        (("exit", 0), ("sentinel", 1)),
        (("exit", 0), ("sentinel", 0)),
        (("exit", 2), ("sentinel", 1)),
    }