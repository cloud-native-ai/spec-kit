"""Contract guards for `loop-state.py --action recover` (133-loop-state-recovery, US3 red-first T018).

Pins the recover envelope (schema_version=1 fields, result closed set),
the exit ladder 0/1/2, the recovery-flag legality matrix (exit 2), default
dry-run zero-write with identical action/reason/steps, no-run-identity
refusal, verify/none zero-write, watch refresh / already-applied / unknown
window, and the US3 acceptance readings (contracts/recovery-program.contract.md
C-17..C-26, C-36).

Red-first: authored before T020..T026. Deterministic, tmp_path fixtures only,
no network; temp git repos configure an explicit user.email/user.name.
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts" / "loop-state.py"

LINE = "demo-line"
STAGE = "tasks"
NOW = int(time.time())

RESULT_CLOSED_SET = [
    "dry-run", "applied", "already-applied", "locked", "refused", "failed",
]

ENVELOPE_FIELDS = [
    "schema_version", "operation", "action", "applied", "result", "steps",
    "reason", "detail", "requires_salvage", "requires_explicit_decision",
    "decision", "line_id", "run_id", "stage", "spine_path", "state_dir",
    "moved", "remaining",
]


def _load_engine():
    spec = importlib.util.spec_from_file_location(
        "loop_state_recovery_contract_engine", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["loop_state_recovery_contract_engine"] = module
    spec.loader.exec_module(module)
    return module


def _live_pid_and_start():
    engine = _load_engine()
    pid = os.getpid()
    token = engine.process_start_token(pid)
    return pid, (str(token) if token else "424242")


class RecoveryWorkspace:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.line = LINE
        self.stage = STAGE
        self.state_dir = self.root / "state" / self.line
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.repo = self.root / "repo"
        self.spec_dir = self.repo / ".specify" / "specs" / "demo"
        self.spec_dir.mkdir(parents=True, exist_ok=True)
        self.spine = self.state_dir / "spine.md"
        self.registry_dir = self.root / "registry"
        self.registry_dir.mkdir(exist_ok=True)
        self.home = self.root / "home"
        self.home.mkdir(exist_ok=True)
        self.no_watch = self.root / "no-such-watch.sh"
        self.env = dict(os.environ)
        self.env.update({
            "SPECIFY_LINE_REGISTRY_DIR": str(self.registry_dir),
            "SPECIFY_LINE_RUNTIME_DIR": str(self.state_dir),
            "HOME": str(self.home),
            "XDG_STATE_HOME": str(self.root / "xdg"),
        })

    def path(self, kind, stage=None):
        stage = stage or self.stage
        names = {
            "pid": "pid-%s-%s" % (self.line, stage),
            "status": "status-%s-%s" % (self.line, stage),
            "log": "log-%s-%s.log" % (self.line, stage),
            "heartbeat": "heartbeat-%s-%s.log" % (self.line, stage),
            "watchbeat": "watchbeat-%s-%s" % (self.line, stage),
            "hook": "hook-event-%s.json" % stage,
        }
        return self.state_dir / names[kind]

    def write_spine(self, *, state="running", stage=STAGE, attempt=1,
                    retry_limit=3, run_id="run-1", started_at=NOW - 100,
                    deadline=NOW + 3600, base_commit=None, last_verdict=None,
                    salvage=None, salvage_evidence=None, salvage_at=None,
                    stall_reason=None, evidence=None):
        lines = [
            "# Loop State Spine — %s" % self.line,
            "",
            "<!-- loop-state:begin -->",
            "spine_schema: v1",
            "spine_state: %s" % state,
        ]

        def add(key, value):
            if value is not None:
                lines.append("spine_%s: %s" % (key, value))

        add("stage", stage)
        add("attempt", attempt)
        add("retry_limit", retry_limit)
        add("run_id", run_id)
        if state == "running":
            add("stage_started_at", started_at)
            add("stage_deadline_epoch", deadline)
            for field, kind in (("pid_path", "pid"), ("status_path", "status"),
                                ("log_path", "log"),
                                ("heartbeat_path", "heartbeat")):
                add(field, self.path(kind))
        add("stage_base_commit", base_commit)
        add("last_verdict", last_verdict)
        add("salvage", salvage)
        add("salvage_evidence", salvage_evidence)
        add("salvage_at", salvage_at)
        if state == "stalled":
            add("stall_reason", stall_reason or "manual-stop")
            add("evidence", evidence or "notes/a.md")
        lines += ["<!-- loop-state:end -->", ""]
        self.spine.write_text("\n".join(lines), encoding="utf-8")
        return self.spine

    def write_registry(self, *, run_id="run-1", stage=None, with_spine=True):
        entry = {
            "schema_version": 1,
            "line_id": self.line,
            "run_id": run_id,
            "state": "active",
            "updated_at": "2026-12-18T00:00:00Z",
        }
        if stage:
            entry["stage"] = stage
        if with_spine:
            entry["spine_path"] = str(self.spine)
        (self.registry_dir / ("%s.json" % self.line)).write_text(
            json.dumps(entry), encoding="utf-8")

    def write_pid(self, pid=None, start="424242", run="run-1"):
        tokens = ["pid=%d" % (os.getpid() if pid is None else pid),
                  "start=%s" % start, "at=%d" % NOW,
                  "line=%s" % self.line]
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % self.stage, "event=pid"]
        self.path("pid").write_text(" ".join(tokens) + "\n", encoding="utf-8")

    def write_status(self, exit_code=0, sentinel=1, run="run-1"):
        tokens = ["exit=%s" % exit_code, "at=%d" % NOW,
                  "sentinel=%s" % sentinel, "line=%s" % self.line]
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % self.stage, "event=status"]
        self.path("status").write_text(" ".join(tokens) + "\n", encoding="utf-8")

    def write_log(self, lines):
        body = lines if isinstance(lines, str) else "\n".join(lines)
        self.path("log").write_text(body + "\n", encoding="utf-8")

    def write_heartbeat(self, run="run-1"):
        tokens = ["at=%d" % NOW, "line=%s" % self.line]
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % self.stage, "event=heartbeat"]
        self.path("heartbeat").write_text(" ".join(tokens) + "\n", encoding="utf-8")

    def write_watchbeat(self, *, at=None, window=200, run="run-1",
                        event="watch-window"):
        tokens = ["run=%s" % run, "line=%s" % self.line,
                  "stage=%s" % self.stage, "window=%d" % window,
                  "at=%d" % (NOW if at is None else at),
                  "event=%s" % event]
        self.path("watchbeat").write_text(" ".join(tokens) + "\n", encoding="utf-8")

    def write_artifact(self, name="tasks.md", text="content\n"):
        target = self.spec_dir / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        return target

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=str(self.repo),
                              capture_output=True, text=True)

    def init_git(self):
        if not (self.repo / ".git").exists():
            for args in (("init", "-q"),
                         ("config", "user.email", "test@example.com"),
                         ("config", "user.name", "Test"),
                         ("config", "commit.gpgsign", "false")):
                done = self.git(*args)
                assert done.returncode == 0, done.stderr
            done = self.git("commit", "-q", "--allow-empty", "-m", "base")
            assert done.returncode == 0, done.stderr
        return self.git("rev-parse", "HEAD").stdout.strip()

    def write_fake_watch(self, window=200):
        script = self.root / ("watch-help-%d.sh" % window)
        script.write_text(
            "#!/usr/bin/env bash\n"
            "if [ \"$1\" = \"--help\" ]; then\n"
            "  echo 'Defaults: window=%ds, interval=3s, start-grace=30s, "
            "deadline-grace=120s, heartbeat-max-age=120s'\n"
            "  exit 0\n"
            "fi\n"
            "exit 0\n" % window,
            encoding="utf-8",
        )
        return script

    def recover(self, *extra, repo=True, spec_dir=True, spine=True,
                thresholds=True, watch=None):
        argv = ["--action", "recover", "--line-id", self.line,
                "--stage", self.stage]
        if spine:
            argv += ["--spine", str(self.spine)]
        if state := getattr(self, "state_dir", None):
            argv += ["--state-dir", str(state)]
        if spec_dir:
            argv += ["--spec-dir", str(self.spec_dir)]
        if repo:
            argv += ["--repo", str(self.repo)]
        argv += ["--watch-script", str(watch or self.no_watch)]
        if thresholds:
            argv += ["--start-grace", "0", "--deadline-grace", "0",
                     "--heartbeat-max-age", "3600"]
        argv += [str(item) for item in extra]
        return subprocess.run(
            [sys.executable, str(SCRIPT), *argv],
            capture_output=True, text=True, env=self.env, timeout=120,
        )

    def snapshot(self, *extra, watch=None):
        argv = ["--action", "snapshot", "--line-id", self.line,
                "--stage", self.stage, "--spine", str(self.spine),
                "--state-dir", str(self.state_dir),
                "--spec-dir", str(self.spec_dir), "--repo", str(self.repo),
                "--watch-script", str(watch or self.no_watch),
                "--start-grace", "0", "--deadline-grace", "0",
                "--heartbeat-max-age", "3600"]
        argv += [str(item) for item in extra]
        return subprocess.run(
            [sys.executable, str(SCRIPT), *argv],
            capture_output=True, text=True, env=self.env, timeout=120,
        )

    def resume_fixture(self):
        base = self.init_git()
        self.write_artifact("tasks.md")
        self.write_status(exit_code=0, sentinel=1)
        self.write_log(["working", "TASKS-DONE"])
        self.write_spine(state="running", base_commit=base, attempt=1,
                         run_id="run-1")
        return base

    def verify_fixture(self):
        base = self.init_git()
        self.write_artifact("tasks.md")
        done = self.git("add", "-A")
        assert done.returncode == 0, done.stderr
        done = self.git("commit", "-q", "-m", "tasks: complete")
        assert done.returncode == 0, done.stderr
        self.write_status(exit_code=0, sentinel=1)
        self.write_log(["working", "TASKS-DONE"])
        self.write_spine(state="running", base_commit=base, attempt=1,
                         run_id="run-1")
        return base

    def none_fixture(self):
        # Registry identity only, never dispatched (no stage / spine / signals).
        self.write_registry(run_id="run-1", stage=None, with_spine=False)
        self.spine.write_text("# Loop State Spine — %s\n\n" % self.line,
                              encoding="utf-8")


def _json(proc):
    return json.loads(proc.stdout)


def _state_signature(ws):
    entries = sorted(p.name for p in ws.state_dir.iterdir())
    spine = ws.spine.read_bytes() if ws.spine.exists() else None
    spine_mtime = ws.spine.stat().st_mtime_ns if ws.spine.exists() else None
    return entries, spine, spine_mtime


# ---------------------------------------------------------------------------
# T018 — envelope, dry-run zero write, identical steps, exit ladder
# ---------------------------------------------------------------------------

def test_recover_dry_run_zero_write_and_envelope(tmp_path):
    """C-19/C-21/C-46: dry-run is the default, writes nothing (no commit, no
    move, no lock), prints the full recover envelope, and yields the same
    action/reason/steps[] as --apply."""
    ws = RecoveryWorkspace(tmp_path)
    ws.resume_fixture()
    signature = _state_signature(ws)
    head = ws.git("rev-parse", "HEAD").stdout.strip()
    porcelain = ws.git("status", "--porcelain").stdout

    dry = ws.recover()
    assert dry.returncode == 0, dry.stderr
    env = _json(dry)
    for field in ENVELOPE_FIELDS:
        assert field in env, "recover envelope missing %s" % field
    assert env["schema_version"] == 1
    assert env["operation"] == "recover"
    assert env["action"] == "resume"
    assert env["applied"] is False
    assert env["result"] == "dry-run"
    assert env["result"] in RESULT_CLOSED_SET
    assert isinstance(env["steps"], list) and env["steps"]
    assert env["reason"]
    assert isinstance(env["detail"], dict)
    assert env["requires_salvage"] is False
    assert env["requires_explicit_decision"] is False
    assert isinstance(env["decision"], dict)
    for key in ("action", "reason", "preconditions", "blocked_by"):
        assert key in env["decision"], "decision missing %s" % key
    assert env["decision"]["action"] == env["action"]
    assert env["line_id"] == LINE
    assert env["run_id"] == "run-1"
    assert env["stage"] == STAGE
    assert Path(env["spine_path"]).resolve() == ws.spine.resolve()
    assert env["state_dir"]
    assert env["moved"] == []
    assert env["remaining"] == []

    assert _state_signature(ws) == signature, "dry-run must write nothing"
    assert not (ws.state_dir / ("recover-%s.lock" % LINE)).exists()
    assert not (ws.state_dir / "attempts").exists()
    assert ws.git("rev-parse", "HEAD").stdout.strip() == head
    assert ws.git("status", "--porcelain").stdout == porcelain

    applied = ws.recover("--apply")
    assert applied.returncode == 0, applied.stderr
    aenv = _json(applied)
    assert aenv["result"] == "applied"
    assert aenv["applied"] is True
    assert aenv["action"] == env["action"]
    assert aenv["reason"] == env["reason"]
    assert aenv["steps"] == env["steps"], (
        "dry-run and --apply must emit the same steps[] plan"
    )
    assert ws.git("rev-parse", "HEAD").stdout.strip() != head, (
        "the resume --apply must have committed the stage artifact"
    )


def test_recover_envelope_fields_and_exit_ladder(tmp_path):
    """C-20: exit 0 on success, exit 1 on refusal, exit 2 on argument errors,
    and the envelope fields survive every rung."""
    ws = RecoveryWorkspace(tmp_path)
    ws.none_fixture()

    dry = ws.recover()
    assert dry.returncode == 0, dry.stderr
    env = _json(dry)
    assert env["action"] == "none"
    assert env["reason"] == "not-dispatched"
    assert env["result"] == "dry-run"
    assert env["steps"] == []
    for field in ENVELOPE_FIELDS:
        assert field in env

    applied = ws.recover("--apply")
    assert applied.returncode == 0, applied.stderr
    aenv = _json(applied)
    assert aenv["result"] == "already-applied"
    assert aenv["applied"] is False
    assert aenv["steps"] == []

    bad_flag = ws.recover("--break-lock")
    assert bad_flag.returncode == 2

    ws2 = RecoveryWorkspace(tmp_path / "refused")
    ws2.write_spine(state="stalled", run_id="run-1")
    ws2.spine.write_text(
        ws2.spine.read_text(encoding="utf-8").replace(
            "spine_run_id: run-1\n", ""),
        encoding="utf-8",
    )
    refused = ws2.recover("--apply")
    assert refused.returncode == 1
    renv = _json(refused)
    assert renv["result"] == "refused"
    assert renv["reason"] == "no-run-identity"
    assert renv["result"] in RESULT_CLOSED_SET


def test_recover_flags_legality_matrix(tmp_path):
    """C-17: recovery-only flags are rejected (exit 2) on snapshot /
    check-spine, and the recover flag legality matrix exits 2 on misuse."""
    ws = RecoveryWorkspace(tmp_path)
    ws.write_spine(state="running", run_id="run-1")

    recovery_flag_sets = [
        ["--apply"],
        ["--salvage", "--evidence", "x"],
        ["--evidence", "x"],
        ["--window", "100"],
        ["--lock-wait", "1.0"],
        ["--break-lock"],
    ]
    for action in ("snapshot", "check-spine"):
        for flags in recovery_flag_sets:
            argv = ["--action", action, "--line-id", LINE,
                    "--spine", str(ws.spine),
                    "--state-dir", str(ws.state_dir),
                    "--spec-dir", str(ws.spec_dir),
                    "--repo", str(ws.repo),
                    "--watch-script", str(ws.no_watch)]
            proc = subprocess.run(
                [sys.executable, str(SCRIPT), *argv, *flags],
                capture_output=True, text=True, env=ws.env, timeout=120,
            )
            assert proc.returncode == 2, (
                "%s with %s must exit 2, got %d" % (action, flags, proc.returncode)
            )

    recover_bad = [
        ["--lock-wait", "-1"],
        ["--lock-wait", "abc"],
        ["--window", "0"],
        ["--window", "-3"],
        ["--salvage"],
        ["--evidence", "notes/x.md"],
        ["--break-lock"],
    ]
    for flags in recover_bad:
        proc = ws.recover(*flags)
        assert proc.returncode == 2, (
            "recover with %s must exit 2, got %d" % (flags, proc.returncode)
        )

    # --window is only legal when the adjudicated action is watch
    none_ws = RecoveryWorkspace(tmp_path / "window-none")
    none_ws.none_fixture()
    proc = none_ws.recover("--window", "100")
    assert proc.returncode == 2, "--window on a non-watch action must exit 2"


def test_recover_no_run_identity_refused(tmp_path):
    """C-22: missing / empty / placeholder run identity is refused with exit 1
    for both dry-run and --apply, writing nothing and never reviving the
    placeholder."""
    cases = {
        "missing": {"spine_run": None, "registry_run": None},
        "empty": {"spine_run": None, "registry_run": ""},
        "run-unknown": {"spine_run": "run-unknown", "registry_run": None},
    }
    for label, spec in cases.items():
        ws = RecoveryWorkspace(tmp_path / label)
        ws.write_spine(state="stalled", run_id=spec["spine_run"])
        if spec["registry_run"] is not None:
            ws.write_registry(run_id=spec["registry_run"], stage=STAGE,
                              with_spine=True)
        before = ws.spine.read_bytes()
        entries = sorted(p.name for p in ws.state_dir.iterdir())
        for extra in ((), ("--apply",)):
            proc = ws.recover(*extra)
            assert proc.returncode == 1, (
                "%s %s must exit 1, got %d" % (label, extra, proc.returncode)
            )
            env = _json(proc)
            assert env["result"] == "refused"
            assert env["reason"] == "no-run-identity"
            assert env["applied"] is False
            assert ws.spine.read_bytes() == before, (
                "a refused identity must not write the spine"
            )
            assert sorted(p.name for p in ws.state_dir.iterdir()) == entries
            assert not (ws.state_dir / ("recover-%s.lock" % LINE)).exists()


def test_watch_verify_none_zero_write_matrix(tmp_path):
    """C-24/C-25/C-26: none/verify --apply are already-applied with zero
    writes; watch --apply refreshes only the watchbeat marker (event=
    watch-return), becomes already-applied when fresh for the same run+stage,
    and refuses window-unknown with zero write for both dry-run and --apply."""
    # -- none and verify: zero write, already-applied with --apply ---------
    none_ws = RecoveryWorkspace(tmp_path / "none")
    none_ws.none_fixture()
    none_before = _state_signature(none_ws)
    for extra, expected in (((), "dry-run"), (("--apply",), "already-applied")):
        proc = none_ws.recover(*extra)
        assert proc.returncode == 0, proc.stderr
        env = _json(proc)
        assert env["action"] == "none"
        assert env["result"] == expected
        assert env["applied"] is False
        assert env["requires_salvage"] is False
        assert env["steps"] == []
    assert _state_signature(none_ws) == none_before

    verify_ws = RecoveryWorkspace(tmp_path / "verify")
    verify_ws.verify_fixture()
    v_before = _state_signature(verify_ws)
    v_head = verify_ws.git("rev-parse", "HEAD").stdout.strip()
    dry_proc = verify_ws.recover()
    assert dry_proc.returncode == 0, dry_proc.stderr
    dry_env = _json(dry_proc)
    assert dry_env["action"] == "verify"
    assert dry_env["result"] == "dry-run"
    joined = " ".join(dry_env["steps"])
    assert "U4" in joined and "completion candidate" in joined
    proc = verify_ws.recover("--apply")
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    assert env["action"] == "verify"
    assert env["result"] == "already-applied"
    assert env["applied"] is False
    assert env["requires_salvage"] is False
    assert _state_signature(verify_ws) == v_before
    assert verify_ws.git("rev-parse", "HEAD").stdout.strip() == v_head
    assert not (verify_ws.state_dir / ("recover-%s.lock" % LINE)).exists()

    # -- watch: refresh only the watchbeat marker ---------------------------
    watch_ws = RecoveryWorkspace(tmp_path / "watch")
    watch_ws.write_spine(state="running", run_id="run-1")
    pid, start = _live_pid_and_start()
    watch_ws.write_pid(pid=pid, start=start, run="run-1")
    watch_ws.write_heartbeat(run="run-1")
    fake_watch = watch_ws.write_fake_watch(window=200)
    w_before = _state_signature(watch_ws)
    w_spine_before = watch_ws.spine.read_bytes()

    dry_watch = watch_ws.recover(watch=fake_watch, thresholds=False)
    assert dry_watch.returncode == 0, dry_watch.stderr
    dry_env = _json(dry_watch)
    assert dry_env["action"] == "watch"
    assert dry_env["result"] == "dry-run"
    assert "watchbeat" in " ".join(dry_env["steps"]).lower()
    assert not watch_ws.path("watchbeat").exists(), "dry-run must not write"
    assert _state_signature(watch_ws) == w_before

    applied = watch_ws.recover("--apply", watch=fake_watch, thresholds=False)
    assert applied.returncode == 0, applied.stderr
    aenv = _json(applied)
    assert aenv["action"] == "watch"
    assert aenv["result"] == "applied"
    assert aenv["applied"] is True
    assert aenv["requires_salvage"] is False
    marker = watch_ws.path("watchbeat").read_text(encoding="utf-8")
    assert re.match(
        r"^run=run-1 stage=tasks window=200 at=\d+ event=watch-return\n$",
        marker), marker
    assert watch_ws.spine.read_bytes() == w_spine_before, (
        "watch --apply must not write the state spine"
    )
    assert not any(p.name.startswith("handoff-")
                   for p in watch_ws.state_dir.iterdir())
    assert not (watch_ws.state_dir / "attempts").exists()

    fresh_before = watch_ws.path("watchbeat").read_bytes()
    repeat = watch_ws.recover("--apply", watch=fake_watch, thresholds=False)
    assert repeat.returncode == 0, repeat.stderr
    renv = _json(repeat)
    assert renv["action"] == "watch"
    assert renv["result"] == "already-applied"
    assert renv["applied"] is False
    assert watch_ws.path("watchbeat").read_bytes() == fresh_before

    # explicit --window wins over thresholds.window
    explicit_ws = RecoveryWorkspace(tmp_path / "watch-explicit")
    explicit_ws.write_spine(state="running", run_id="run-1")
    explicit_ws.write_pid(pid=pid, start=start, run="run-1")
    explicit_ws.write_heartbeat(run="run-1")
    explicit_fake = explicit_ws.write_fake_watch(window=200)
    proc = explicit_ws.recover("--apply", "--window", "120",
                               watch=explicit_fake, thresholds=False)
    assert proc.returncode == 0, proc.stderr
    marker = explicit_ws.path("watchbeat").read_text(encoding="utf-8")
    assert "window=120 " in marker and "event=watch-return" in marker

    # -- unknown window: refused(window-unknown), zero write, dry-run + apply
    unknown_ws = RecoveryWorkspace(tmp_path / "watch-unknown")
    unknown_ws.write_spine(state="running", run_id="run-1")
    pid, start = _live_pid_and_start()
    unknown_ws.write_pid(pid=pid, start=start, run="run-1")
    u_before = _state_signature(unknown_ws)
    for extra in ((), ("--apply",)):
        proc = unknown_ws.recover(*extra, thresholds=False)
        assert proc.returncode == 1, (
            "unknown window must exit 1, got %d" % proc.returncode
        )
        env = _json(proc)
        assert env["result"] == "refused"
        assert env["reason"] == "window-unknown"
        assert env["action"] == "watch"
        assert env["applied"] is False
        assert "window-unknown" in " ".join(env["steps"])
        assert not unknown_ws.path("watchbeat").exists()
        assert _state_signature(unknown_ws) == u_before

# ---------------------------------------------------------------------------
# T033 — US5: doc / owner-reference / mirror pins
# ---------------------------------------------------------------------------

SKILL_MD = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "SKILL.md"
STATE_AWARENESS = (REPO_ROOT / "skills" / "external" / "sdd-loop-driver"
                   / "references" / "state-awareness.md")
DOCS_PAGE = REPO_ROOT / "docs" / "reference" / "skills" / "sdd-loop-driver.md"
STAGE_PROMPTS = (REPO_ROOT / "skills" / "external" / "sdd-loop-driver"
                 / "references" / "stage-prompts.md")
WATCH_MODEL = (REPO_ROOT / "skills" / "external" / "sdd-loop-driver"
               / "references" / "watch-model.md")

DERIVED_MAPPING_ROWS = [
    ["子句", "`loop_state`（子句内判定次序）"],
    ["`1`", "`STALLED`, `REENTRY_REQUIRED`"],
    ["`2`", "`ANOMALY`, `FAILED`, `DONE`, `INCOMPLETE`"],
    ["`3`", "`DONE`, `INCOMPLETE`"],
    ["`4`", "`DEAD`"],
    ["`5`", "`TIMEOUT`"],
    ["`6`", "`NO_SIGNAL`"],
    ["`7`", "`RUNNING`"],
    ["`8`", "`UNKNOWN`"],
]

STAGE_ARTIFACT_ROWS = [
    ["阶段", "`artifacts[]`", "`owned_paths[]`", "`commit_required`",
     "`no_change_allowed`"],
    ["`requirements`", "`requirements.md`", "—", "true", "false"],
    ["`clarify`", "`requirements.md`", "—", "true", "true"],
    ["`plan`",
     "`plan.md`, `data-model.md`, `contracts/`, `quickstart.md`, `feature-ref.md`",
     "`research.md`", "true", "false"],
    ["`tasks`", "`tasks.md`", "—", "true", "false"],
    ["`checklist`", "`checklists/`", "—", "true", "false"],
    ["`analyze`", "—", "—", "false", "true"],
    ["`implement`", "—", "—", "true", "false"],
    ["`review`", "`review.md`", "—", "true", "false"],
]


def _doc_section(text, heading):
    lines = text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.startswith("#") and heading in line:
            start = index + 1
            break
    assert start is not None, "section %r missing" % heading
    body = []
    for line in lines[start:]:
        if line.startswith("## "):
            break
        body.append(line)
    return "\n".join(body)


def _doc_table_rows(text, heading):
    rows = []
    for line in _doc_section(text, heading).splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if all(set(cell) <= set("-: ") for cell in cells):
            continue
        rows.append(cells)
    return rows


def test_skill_hard_requirements_lifecycle_and_recover_pins():
    """C-53/C-63: SKILL.md Hard Requirements carry the four lifecycle rules
    (same-turn dispatch+listen, pre-end stalled/reentry-required write,
    watchbeat write obligation proving presence only, check-spine before each
    U2 dispatch and before writing stalled) plus the recover dry-run/--apply
    discipline and the state-awareness owner pointer."""
    text = SKILL_MD.read_text(encoding="utf-8")
    hard = _doc_section(text, "Hard Requirements")
    assert "references/state-awareness.md" in hard, (
        "Hard Requirements must point at references/state-awareness.md")
    # (a) same-turn U2 dispatch + first U3 listen is a lifecycle obligation
    assert "U2" in hard and "U3" in hard
    assert "同一驱动回合" in hard, "rule (a): same driver turn"
    assert "只派发不监听" in hard and "生命周期违规" in hard, "rule (a) wording"
    # (b) pre-session-end stalled/reentry-required write + explicit report
    assert "stalled" in hard and "reentry-required" in hard
    for needle in ("当前阶段", "已试次数", "最近判定", "证据指针", "显式上报"):
        assert needle in hard, "rule (b) missing %s" % needle
    assert "静默退出不是合法输出" in hard, "rule (b) silent exit prohibition"
    # (c) watchbeat write obligation and presence-only semantics
    assert "watchbeat" in hard
    assert "event=watch-window" in hard and "event=watch-return" in hard
    assert "只证驱动者存在" in hard
    assert "不是存活证据" in hard and "不参与完成/存活判定" in hard
    # (d) check-spine invocation points: before each U2 dispatch and stalled
    assert "check-spine" in hard
    assert "每次 U2 派发前" in hard and "写 `stalled` 前" in hard
    assert "非零" in hard and "阻断" in hard and "记录到状态脊" in hard
    # recover default dry-run / explicit --apply discipline
    assert "recover" in hard and "dry-run" in hard and "--apply" in hard
    # References row updated to eight-form detection + recovery owner
    refs = _doc_section(text, "References")
    ref_line = next((line for line in refs.splitlines()
                     if "references/state-awareness.md" in line), "")
    assert ref_line, "References row for state-awareness.md missing"
    assert "八类" in ref_line, "References row must name eight-form detection"
    assert "恢复" in ref_line and "owner" in ref_line
    assert "六类检测与两类保留形态" not in text, (
        "the stale six-forms / two-reserved wording must be gone")


def test_state_awareness_owner_reference_pins():
    """C-54/C-55/C-56: the owner reference documents the two new forms, the
    check-spine rule summary + 23-code pointer, recovery actions/closed sets,
    lock/isolation/handoff/recovery record fields, lifecycle + watchbeat;
    drops the refusal row and deferral notes; stays client-neutral; keeps the
    Derived Mapping and Stage Artifact Map tables verbatim."""
    text = STATE_AWARENESS.read_text(encoding="utf-8")

    # entry table: check-spine / recover forms present; refusal row gone
    assert "--action check-spine" in text
    assert "--action recover" in text
    assert "拒绝态" not in text, "the structured-refusal entry row must be gone"
    assert "结构化拒绝" not in text

    # the two new forms with detection predicates
    assert "heartbeat-stalled" in text
    assert "lifecycle-spine-violation" in text
    for needle in ("非 stale", "fresh is False", "无退出记录"):
        assert needle in text, "heartbeat-stalled predicate missing %s" % needle
    for needle in ("spine_state", "pid_alive is not True",
                   "heartbeat_fresh is not True", "watchbeat_fresh is not True",
                   "reentry-required"):
        assert needle in text, "lifecycle predicate missing %s" % needle

    # deferral notes removed
    for stale_note in ("保留不检测", "065b 保留", "065c 承接", "归 065c",
                       "只保留词表"):
        assert stale_note not in text, "deferral note still present: %s" % stale_note

    # check-spine rules summary + pointer to the closed 23-code table
    assert "check-spine" in text
    assert "fence" in text and "spine_schema" in text and "v1" in text
    assert "23" in text and "VIOLATION_CODES" in text, (
        "check-spine section must point at the 23-code violation table")
    assert "machine-segment-missing" in text

    # recovery closed sets, lock, isolation, handoff, recovery record fields
    for token in ("`none`", "`watch`", "`verify`", "`resume`", "`retry`",
                  "`stop`", "`dry-run`", "`applied`", "`already-applied`",
                  "`locked`", "`refused`", "`failed`"):
        assert token in text, "closed-set token missing: %s" % token
    assert "recover-<line>.lock" in text
    for field_name in ("pid", "start", "run_id", "at", "action", "stage"):
        assert "`%s`" % field_name in text
    assert "--lock-wait" in text and "--break-lock" in text
    assert "attempts/lock-<epoch>-<line>/" in text
    assert "attempts/<attempt>-<run-id>-<epoch>/" in text
    assert "handoff-<line>-<epoch>.md" in text
    assert "process_action=none" in text and "derived=true" in text
    for field_name in ("spine_recovery_action", "spine_recovery_result",
                       "spine_recovery_at", "spine_recovery_run_id",
                       "spine_recovery_attempt", "spine_recovery_reason",
                       "spine_recovery_failed_step", "spine_handoff_path",
                       "spine_salvage", "spine_salvage_evidence",
                       "spine_salvage_at"):
        assert field_name in text, "recovery record field missing: %s" % field_name

    # lifecycle + watchbeat write/read contract
    for needle in ("event=watch-window", "event=watch-return",
                   "只证驱动者存在", "不参与完成/存活判定",
                   "watchbeat-<line>-<stage>"):
        assert needle in text, "lifecycle/watchbeat contract missing %s" % needle
    assert "check-spine" in text and "U2" in text and "stalled" in text

    # client-neutral shipped reference (no framework feature ids / spec paths)
    assert not re.search(r"Feature \d{3}", text), (
        "state-awareness.md must stay client-neutral (no Feature NNN)")
    assert ".specify/specs/" not in text, (
        "state-awareness.md must stay client-neutral (no framework spec paths)")

    # the two pinned tables are preserved verbatim
    assert _doc_table_rows(text, "Derived Mapping") == DERIVED_MAPPING_ROWS
    assert _doc_table_rows(text, "Stage Artifact Map") == STAGE_ARTIFACT_ROWS


def test_mirror_and_docs_owner_pins():
    """C-56/C-63/C-64: docs page real-capability wording + owner pointer;
    stage-prompts minimal pointer (defaults owner untouched); watch-model
    carries no recovery rules; mirror parity via sync-mirrors --check."""
    docs = DOCS_PAGE.read_text(encoding="utf-8")
    assert "--action check-spine" in docs
    assert "--action recover" in docs
    assert "dry-run" in docs and "--apply" in docs
    assert "结构化拒绝" not in docs, (
        "the docs page must not call check-spine/recover structured refusals")
    assert "references/state-awareness.md" in docs
    assert "watch-target.sh" in docs and "references/watch-model.md" in docs
    assert "line-registry.py" in docs

    prompts = STAGE_PROMPTS.read_text(encoding="utf-8")
    gates = _doc_section(prompts, "Deterministic Gates")
    assert "check-spine" in gates and "references/state-awareness.md" in gates, (
        "U2 pre-dispatch pointer must name check-spine + owner reference")
    stall = _doc_section(prompts, "Stall Handling")
    assert "check-spine" in stall and "references/state-awareness.md" in stall
    assert "event=watch-window" in stall and "event=watch-return" in stall
    assert "180 分钟" in stall and "重试上限缺省 **3 次**" in stall, (
        "retry_limit / stage timeout defaults ownership must stay untouched")

    watch = WATCH_MODEL.read_text(encoding="utf-8")
    for token in ("spine_recovery_", "recover-<line>.lock", "stale-unisolated",
                  "handoff-<line>", "--action recover", "recover --apply"):
        assert token not in watch, (
            "watch-model.md must contain no recovery rules: %s" % token)

    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "python"
                             / "sync-mirrors.py"),
         "--check", "--only", "skills/external/sdd-loop-driver"],
        capture_output=True, text=True, cwd=str(REPO_ROOT), timeout=120,
    )
    assert proc.returncode == 0, (
        "mirror parity check failed:\n%s\n%s"
        % (proc.stdout, proc.stderr))
    assert "byte-identical" in proc.stdout


# ---------------------------------------------------------------------------
# T039 — US6: form/envelope compatibility boundary + Script Interface Contract
# ---------------------------------------------------------------------------

CLOSED_EIGHT_FORMS = [
    "unwatched", "dead-no-exit-record", "deadline-overrun-live",
    "heartbeat-stalled", "artifacts-without-completion", "stale-signal",
    "lifecycle-spine-violation", "remote-unreachable",
]
NEW_RECOVERY_FLAGS = (
    "--apply", "--break-lock", "--evidence", "--lock-wait", "--salvage",
    "--window",
)
SNAPSHOT_065A_ENVELOPE_FIELDS = [
    "schema_version", "line_id", "run_id", "stage", "loop_state",
    "verdict_source", "loop_state_reason", "watch_verdict",
    "recovery_action", "recovery_reason", "recovery_decision",
    "false_completion", "spine", "registry", "paths", "thresholds",
    "evidence", "interruptions", "missing_artifacts",
    "uncommitted_artifacts", "stale_signals", "evaluated_at",
]


def test_form_and_envelope_compatibility_boundary(tmp_path):
    """C-57: interruption entries keep the 065a shape with detector 065a|065b,
    thresholds only adds window, the eight-form vocabulary stays closed and
    the six 065a forms are unchanged."""
    engine = _load_engine()
    assert engine.FORMS_065A == [
        "unwatched", "dead-no-exit-record", "deadline-overrun-live",
        "artifacts-without-completion", "stale-signal", "remote-unreachable",
    ]
    assert engine.FORMS_065B == ["heartbeat-stalled",
                                 "lifecycle-spine-violation"]
    assert engine.INTERRUPTION_FORMS == CLOSED_EIGHT_FORMS
    assert len(CLOSED_EIGHT_FORMS) == 8
    assert set(engine.FORMS_065A) | set(engine.FORMS_065B) == set(
        engine.INTERRUPTION_FORMS)

    ws = RecoveryWorkspace(tmp_path)
    ws.write_spine(state="running", run_id="run-1",
                   started_at=NOW - 10000, deadline=NOW + 3600)
    pid, start = _live_pid_and_start()
    ws.write_pid(pid=pid, start=start, run="run-1")
    ws.write_heartbeat(run="run-1")
    old = time.time() - 7200
    os.utime(ws.path("heartbeat"), (old, old))
    proc = ws.snapshot()
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)

    for field in SNAPSHOT_065A_ENVELOPE_FIELDS:
        assert field in env, "065a envelope field missing: %s" % field
    assert env["schema_version"] == 1
    assert set(env["thresholds"]) == {
        "source", "value_state", "start_grace", "deadline_grace",
        "heartbeat_max_age", "retry_limit", "window",
    }, "thresholds may only add window over the 065a field set"

    items = env["interruptions"]
    assert items, "fixture must produce interruptions"
    detectors = set()
    for item in items:
        assert set(item) == {"form", "detail", "evidence", "detector"}, item
        assert item["form"] in CLOSED_EIGHT_FORMS
        assert isinstance(item["detail"], str) and item["detail"]
        assert isinstance(item["evidence"], list)
        assert item["detector"] in ("065a", "065b")
        expected = ("065b" if item["form"] in engine.FORMS_065B else "065a")
        assert item["detector"] == expected
        detectors.add(item["detector"])
    assert {"065a", "065b"} <= detectors, (
        "fixture must exercise both the 065a and 065b detectors")
    forms = [item["form"] for item in items]
    assert forms == [f for f in CLOSED_EIGHT_FORMS if f in forms], (
        "interruptions[] must follow the fixed I1-I8 order")


def test_script_interface_contract_us6_guards(tmp_path):
    """C-62: --help lists three actions, the six new recovery flags, the exit
    ladder, watcher codes as DATA, dry-run default and no refusal claims;
    --version is single-line identity; undeclared options (including after --)
    exit non-zero before touching actions; _SIG_DECLARED is sorted and covers
    the six new flags."""
    help_proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--help"],
        capture_output=True, text=True, timeout=120,
    )
    assert help_proc.returncode == 0
    help_text = help_proc.stdout
    for action in ("snapshot", "recover", "check-spine"):
        assert action in help_text, "action missing from --help: %s" % action
    for flag in NEW_RECOVERY_FLAGS:
        assert flag in help_text, "new flag missing from --help: %s" % flag
    assert "Exit codes:" in help_text
    ladder = help_text.split("Exit codes:", 1)[1]
    for code, keywords in (
        ("0", ("success", "succeeded")),
        ("1", ("rejected", "refused")),
        ("2", ("argument", "usage")),
    ):
        assert any(line.strip().startswith(code)
                   and any(k in line for k in keywords)
                   for line in ladder.splitlines()), (
            "exit ladder rung missing for %s" % code)
    assert "DATA" in help_text and "10-16" in help_text, (
        "watcher verdict codes 10-16 must be stated as data")
    assert "dry-run" in help_text and "default" in help_text
    assert "not-implemented-in-065a" not in help_text
    assert "refusal" not in help_text.lower(), (
        "--help must not claim a structured refusal envelope")
    assert "065b" not in help_text and "065c" not in help_text

    ver_proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--version"],
        capture_output=True, text=True, timeout=120,
    )
    assert ver_proc.returncode == 0, ver_proc.stderr
    version_lines = [line for line in ver_proc.stdout.splitlines() if line.strip()]
    assert len(version_lines) == 1, version_lines
    parts = version_lines[0].split()
    assert len(parts) == 2 and parts[0] == "loop-state.py", version_lines[0]
    assert re.match(r"^[0-9A-Za-z._-]+$", parts[1]), version_lines[0]

    ws = RecoveryWorkspace(tmp_path)
    ws.write_spine(state="running", run_id="run-1")
    before = _state_signature(ws)
    base_argv = ["--action", "snapshot", "--line-id", LINE,
                 "--stage", STAGE, "--state-dir", str(ws.state_dir),
                 "--spec-dir", str(ws.spec_dir), "--repo", str(ws.repo),
                 "--spine", str(ws.spine),
                 "--watch-script", str(ws.no_watch)]
    for extra in (["--bogus"], ["--", "--bogus"]):
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), *base_argv, *extra],
            capture_output=True, text=True, env=ws.env, timeout=120,
        )
        assert proc.returncode != 0, (
            "undeclared option %s must exit non-zero" % extra)
        assert not proc.stdout.strip().startswith("{"), (
            "a rejected option must not reach the action envelope: %s" % extra)
        assert _state_signature(ws) == before

    engine = _load_engine()
    declared = engine._SIG_DECLARED
    assert isinstance(declared, tuple)
    assert list(declared) == sorted(declared), "_SIG_DECLARED must be sorted"
    for flag in NEW_RECOVERY_FLAGS:
        assert flag in declared, "flag missing from _SIG_DECLARED: %s" % flag
    assert len(declared) == len(set(declared))
    for flag in declared:
        assert flag in help_text, "declared flag missing from --help: %s" % flag


def test_self_test_output_contract_and_no_refusal_loop():
    """C-65/C-67 output contract: --self-test keeps the ok/FAIL line shape,
    a final `SELF-TEST: N passed, M failed` summary, exit-code parity, the
    check-spine pass + 23 violation fixtures, and no REFUSAL_OWNER loop."""
    engine = _load_engine()
    assert engine.REFUSAL_OWNER == {}, (
        "REFUSAL_OWNER must be an empty compatibility seam (no refusal loop)")
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--self-test"],
        capture_output=True, text=True, timeout=120,
    )
    lines = [line for line in proc.stdout.splitlines() if line.strip()]
    assert lines, "--self-test produced no output"
    summary = re.match(r"^SELF-TEST: (\d+) passed, (\d+) failed$", lines[-1])
    assert summary, "last line must be the summary, got %r" % lines[-1]
    passed, failed = int(summary.group(1)), int(summary.group(2))
    assert passed + failed > 0
    ok_names = set()
    fail_names = []
    for line in lines[:-1]:
        if line.startswith("ok "):
            ok_names.add(line[3:])
        else:
            assert re.match(r"^FAIL .+ — .+$", line), (
                "per-case line must be 'ok <case>' or 'FAIL <case> — <detail>': %r"
                % line)
            fail_names.append(line.split(" — ", 1)[0][5:])
    assert len(ok_names) == passed, (len(ok_names), passed)
    assert len(fail_names) == failed, (len(fail_names), failed)
    assert proc.returncode == (0 if failed == 0 else 1), (
        "exit 0 when all cases pass, 1 when any fails")
    assert "check-spine-pass" in ok_names
    for code in engine.VIOLATION_CODES:
        assert "check-spine-%s" % code in ok_names, (
            "self-test lacks the %s check-spine fixture" % code)
    assert "not-implemented-in-065a" not in proc.stdout
    assert "refusal" not in proc.stdout.lower()
