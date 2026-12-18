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
