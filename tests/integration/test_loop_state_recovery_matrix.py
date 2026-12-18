"""Integration guards for `loop-state.py --action recover` matrix (133-loop-state-recovery, US3 red-first T019 part 1).

Covers resume explicit-path commits and refusals, retry(attempt-unknown)
downgrade, no-change resume, implement-code rewrite, the salvage gate
(including spine write before commit), retry isolation (dir naming, zero
deletion, partial failure, repeat already-applied), stop handoff (four
elements, watcher fields, no signals, explicit decision, rebuild), missing /
unknown evidence, and the 065a snapshot regression control.

Red-first: authored before T020..T026. Temp git repos configure an explicit
user.email/user.name; deterministic, tmp_path fixtures only.
"""

from __future__ import annotations

import concurrent.futures
import importlib.util
import json
import os
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

import pytest

pytestmark = pytest.mark.integration

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts" / "loop-state.py"

LINE = "demo-line"
NOW = int(time.time())


def _load_engine():
    spec = importlib.util.spec_from_file_location(
        "loop_state_recovery_matrix_engine", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["loop_state_recovery_matrix_engine"] = module
    spec.loader.exec_module(module)
    return module


def _live_pid_and_start():
    engine = _load_engine()
    pid = os.getpid()
    token = engine.process_start_token(pid)
    return pid, (str(token) if token else "424242")


class MatrixWorkspace:
    def __init__(self, root: Path, stage="tasks"):
        self.root = Path(root)
        self.line = LINE
        self.stage = stage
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

    def write_spine(self, *, state="running", stage=None, attempt=1,
                    retry_limit=3, run_id="run-1", started_at=NOW - 100,
                    deadline=NOW + 3600, base_commit=None, last_verdict=None,
                    salvage=None, salvage_evidence=None, salvage_at=None,
                    stall_reason=None, evidence=None):
        stage = stage or self.stage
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
                add(field, self.path(kind, stage))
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

    def write_status(self, *, exit_code=0, sentinel=0, run="run-1",
                     stage=None):
        stage = stage or self.stage
        tokens = ["exit=%s" % exit_code, "at=%d" % NOW,
                  "sentinel=%s" % sentinel, "line=%s" % self.line]
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % stage, "event=status"]
        self.path("status", stage).write_text(
            " ".join(tokens) + "\n", encoding="utf-8")

    def write_pid(self, *, pid=2147483646, start="424242", run="run-1",
                  stage=None):
        stage = stage or self.stage
        tokens = ["pid=%d" % pid, "start=%s" % start, "at=%d" % NOW,
                  "line=%s" % self.line]
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % stage, "event=pid"]
        self.path("pid", stage).write_text(
            " ".join(tokens) + "\n", encoding="utf-8")

    def write_log(self, lines, stage=None):
        stage = stage or self.stage
        body = lines if isinstance(lines, str) else "\n".join(lines)
        self.path("log", stage).write_text(body + "\n", encoding="utf-8")

    def write_heartbeat(self, *, run="run-1", stage=None, at=None):
        stage = stage or self.stage
        tokens = ["at=%d" % (NOW if at is None else at),
                  "line=%s" % self.line]
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % stage, "event=heartbeat"]
        self.path("heartbeat", stage).write_text(
            " ".join(tokens) + "\n", encoding="utf-8")

    def write_watchbeat(self, *, run="run-1", stage=None, window=300,
                        at=None):
        stage = stage or self.stage
        tokens = ["run=%s" % run, "line=%s" % self.line,
                  "stage=%s" % stage, "window=%d" % window,
                  "at=%d" % (NOW if at is None else at),
                  "event=watch-window"]
        self.path("watchbeat", stage).write_text(
            " ".join(tokens) + "\n", encoding="utf-8")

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

    def head(self):
        return self.git("rev-parse", "HEAD").stdout.strip()

    def recover(self, *extra, repo=True, spec_dir=True, spine=True,
                thresholds=True):
        argv = ["--action", "recover", "--line-id", self.line,
                "--stage", self.stage]
        if spine:
            argv += ["--spine", str(self.spine)]
        argv += ["--state-dir", str(self.state_dir)]
        if spec_dir is True:
            argv += ["--spec-dir", str(self.spec_dir)]
        elif spec_dir:
            argv += ["--spec-dir", str(spec_dir)]
        if repo is True:
            argv += ["--repo", str(self.repo)]
        elif repo:
            argv += ["--repo", str(repo)]
        argv += ["--watch-script", str(self.no_watch)]
        if thresholds:
            argv += ["--start-grace", "0", "--deadline-grace", "0",
                     "--heartbeat-max-age", "3600"]
        argv += [str(item) for item in extra]
        return subprocess.run(
            [sys.executable, str(SCRIPT), *argv],
            capture_output=True, text=True, env=self.env, timeout=120,
        )

    def snapshot(self, *extra):
        argv = ["--action", "snapshot", "--line-id", self.line,
                "--stage", self.stage, "--spine", str(self.spine),
                "--state-dir", str(self.state_dir),
                "--spec-dir", str(self.spec_dir), "--repo", str(self.repo),
                "--watch-script", str(self.no_watch),
                "--start-grace", "0", "--deadline-grace", "0",
                "--heartbeat-max-age", "3600"]
        argv += [str(item) for item in extra]
        return subprocess.run(
            [sys.executable, str(SCRIPT), *argv],
            capture_output=True, text=True, env=self.env, timeout=120,
        )

    def check_spine(self):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--action", "check-spine",
             "--line-id", self.line, "--spine", str(self.spine),
             "--state-dir", str(self.state_dir),
             "--spec-dir", str(self.spec_dir), "--repo", str(self.repo)],
            capture_output=True, text=True, env=self.env, timeout=120,
        )


def _json(proc):
    return json.loads(proc.stdout)


def _spine_text(ws):
    return ws.spine.read_text(encoding="utf-8")


def _install_precommit_capture(ws, capture_path):
    hooks = ws.repo / ".git" / "hooks"
    hooks.mkdir(parents=True, exist_ok=True)
    hook = hooks / "pre-commit"
    hook.write_text(
        "#!/bin/sh\ncp '%s' '%s' 2>/dev/null || true\nexit 0\n"
        % (ws.spine, capture_path),
        encoding="utf-8",
    )
    hook.chmod(0o755)
    return capture_path


# ---------------------------------------------------------------------------
# T019 — resume commit scope, refusals, attempt-unknown, no-change
# ---------------------------------------------------------------------------

def _resume_fixture(ws, *, attempt=1, commit_artifact=False):
    base = ws.init_git()
    ws.write_artifact("tasks.md")
    if commit_artifact:
        done = ws.git("add", "-A")
        assert done.returncode == 0, done.stderr
        done = ws.git("commit", "-q", "-m", "tasks: pre")
        assert done.returncode == 0, done.stderr
    ws.write_status(exit_code=0, sentinel=1)
    ws.write_log(["working", "TASKS-DONE"])
    ws.write_spine(state="running", base_commit=base, attempt=attempt,
                   run_id="run-1")
    return base


def test_resume_explicit_path_commit_and_refusals(tmp_path):
    """C-27/C-28/C-31: resume commits only explicit stage-owned paths with
    the exact message; refusals (path-out-of-stage, unmerged-entries,
    missing-context) leave no partial commit; attempt-unknown downgrades to
    retry; no-change writes no empty commit; repeat is already-applied."""
    # -- explicit-path commit + idempotent repeat ---------------------------
    ws = MatrixWorkspace(tmp_path / "commit")
    _resume_fixture(ws)
    (ws.repo / "other.txt").write_text("out of scope\n", encoding="utf-8")
    head = ws.head()
    proc = ws.recover("--apply")
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    assert env["action"] == "resume"
    assert env["result"] == "applied"
    assert env["applied"] is True
    assert env["detail"].get("commit_paths") == [
        ".specify/specs/demo/tasks.md"]
    assert ws.head() != head
    message = ws.git("log", "-1", "--format=%s").stdout.strip()
    assert message == ("docs(demo): resume tasks after interruption "
                       "(run=run-1 attempt=1)")
    committed = ws.git("show", "--name-only", "--format=", "HEAD").stdout.split()
    assert committed == [".specify/specs/demo/tasks.md"]
    status = ws.git("status", "--porcelain").stdout
    assert "other.txt" in status, "out-of-scope files must stay uncommitted"
    assert "tasks.md" not in status
    spine_text = _spine_text(ws)
    for needle in ("spine_recovery_action: resume",
                   "spine_recovery_result: applied",
                   "spine_recovery_run_id: run-1",
                   "spine_recovery_attempt: 1",
                   "spine_recovery_at:"):
        assert needle in spine_text, needle
    assert ws.check_spine().returncode == 0

    head_after = ws.head()
    spine_after = ws.spine.read_bytes()
    repeat = ws.recover("--apply")
    assert repeat.returncode == 0, repeat.stderr
    renv = _json(repeat)
    assert renv["result"] == "already-applied"
    assert renv["applied"] is False
    assert ws.head() == head_after, "repeat must not create a second commit"
    assert ws.spine.read_bytes() == spine_after, (
        "repeat must not write the spine")
    assert int(ws.git("rev-list", "--count", "HEAD").stdout.strip()) == 2

    # -- path-out-of-stage helper checks -----------------------------------
    engine = _load_engine()
    assert engine.resume_candidate_allowed("tasks.md", "tasks") is True
    assert engine.resume_candidate_allowed("evil.md", "tasks") is False
    assert engine.resume_candidate_allowed("/etc/passwd", "tasks") is False
    assert engine.resume_candidate_allowed("../evil.md", "tasks") is False
    assert engine.resume_candidate_allowed("contracts/x.md", "plan") is True
    assert engine.resume_candidate_allowed("other.md", "plan") is False

    # -- unmerged-entries refusal, no partial commit -----------------------
    ws2 = MatrixWorkspace(tmp_path / "unmerged")
    base2 = ws2.init_git()
    (ws2.repo / "conflict.txt").write_text("base\n", encoding="utf-8")
    ws2.git("add", "-A")
    assert ws2.git("commit", "-q", "-m", "conflict base").returncode == 0
    base2 = ws2.head()
    branch = ws2.git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    assert ws2.git("checkout", "-q", "-b", "side").returncode == 0
    (ws2.repo / "conflict.txt").write_text("side\n", encoding="utf-8")
    ws2.git("add", "-A")
    assert ws2.git("commit", "-q", "-m", "side").returncode == 0
    assert ws2.git("checkout", "-q", branch).returncode == 0
    (ws2.repo / "conflict.txt").write_text("main\n", encoding="utf-8")
    ws2.git("add", "-A")
    assert ws2.git("commit", "-q", "-m", "main").returncode == 0
    merged = ws2.git("merge", "side")
    assert merged.returncode != 0, "fixture must leave an unmerged entry"
    ws2.write_artifact("tasks.md")
    ws2.write_status(exit_code=0, sentinel=1)
    ws2.write_log(["working", "TASKS-DONE"])
    ws2.write_spine(state="running", base_commit=base2, attempt=1,
                    run_id="run-1")
    head2 = ws2.head()
    spine2 = ws2.spine.read_bytes()
    proc = ws2.recover("--apply")
    assert proc.returncode == 1, proc.stdout
    env = _json(proc)
    assert env["result"] == "refused"
    assert env["reason"] == "unmerged-entries"
    assert ws2.head() == head2
    assert ws2.spine.read_bytes() == spine2
    assert "spine_recovery_result" not in _spine_text(ws2)

    # -- missing-context refusals ------------------------------------------
    ws3 = MatrixWorkspace(tmp_path / "no-repo")
    base3 = ws3.init_git()
    ws3.write_artifact("tasks.md")
    ws3.write_status(exit_code=0, sentinel=0)
    ws3.write_log(["working"])
    ws3.write_spine(state="running", base_commit=base3, attempt=1,
                    run_id="run-1", salvage="accepted",
                    salvage_evidence="notes/a.md",
                    salvage_at="2026-12-18T00:00:00Z")
    head3 = ws3.head()
    proc = ws3.recover("--apply", repo=False)
    assert proc.returncode == 1, proc.stdout
    env = _json(proc)
    assert env["result"] == "refused"
    assert env["reason"] == "missing-context"
    assert ws3.head() == head3
    assert "spine_recovery_result" not in _spine_text(ws3)

    ws4 = MatrixWorkspace(tmp_path / "outside-spec")
    base4 = ws4.init_git()
    outside = tmp_path / "outside-spec-data"
    outside.mkdir()
    (outside / "tasks.md").write_text("content\n", encoding="utf-8")
    ws4.write_status(exit_code=0, sentinel=0)
    ws4.write_log(["working"])
    ws4.write_spine(state="running", base_commit=base4, attempt=1,
                    run_id="run-1", salvage="accepted",
                    salvage_evidence="notes/a.md",
                    salvage_at="2026-12-18T00:00:00Z")
    head4 = ws4.head()
    proc = ws4.recover("--apply", spec_dir=outside)
    assert proc.returncode == 1, proc.stdout
    env = _json(proc)
    assert env["result"] == "refused"
    assert env["reason"] == "missing-context"
    assert ws4.head() == head4
    assert "spine_recovery_result" not in _spine_text(ws4)

    # -- retry(attempt-unknown) downgrade ----------------------------------
    ws5 = MatrixWorkspace(tmp_path / "attempt-unknown")
    base5 = ws5.init_git()
    ws5.write_artifact("tasks.md")
    ws5.write_status(exit_code=0, sentinel=1)
    ws5.write_log(["working", "TASKS-DONE"])
    ws5.write_spine(state="running", base_commit=base5, attempt=None,
                    run_id="run-1")
    head5 = ws5.head()
    dry = ws5.recover()
    assert dry.returncode == 0, dry.stderr
    denv = _json(dry)
    assert denv["action"] == "retry"
    assert denv["reason"] == "attempt-unknown"
    assert denv["result"] == "dry-run"
    proc = ws5.recover("--apply")
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    assert env["action"] == "retry"
    assert env["reason"] == "attempt-unknown"
    assert env["result"] == "applied"
    assert ws5.head() == head5, "attempt-unknown downgrade must not commit"
    spine5 = _spine_text(ws5)
    assert "spine_state: retrying" in spine5
    assert "spine_attempt: 1" in spine5
    assert "spine_retry_reason: attempt-unknown" in spine5
    assert "spine_recovery_action: retry" in spine5
    assert "spine_recovery_result: applied" in spine5
    assert "spine_recovery_attempt: 0" in spine5
    assert ws5.check_spine().returncode == 0

    # -- no-change resume writes no empty commit ---------------------------
    ws6 = MatrixWorkspace(tmp_path / "no-change")
    base6 = ws6.init_git()
    ws6.write_artifact("tasks.md")
    ws6.git("add", "-A")
    assert ws6.git("commit", "-q", "-m", "tasks: pre").returncode == 0
    ws6.write_status(exit_code=0, sentinel=0)
    ws6.write_log(["working"])
    ws6.write_spine(state="running", base_commit=base6, attempt=1,
                    run_id="run-1", salvage="accepted",
                    salvage_evidence="notes/a.md",
                    salvage_at="2026-12-18T00:00:00Z")
    head6 = ws6.head()
    count6 = int(ws6.git("rev-list", "--count", "HEAD").stdout.strip())
    proc = ws6.recover("--apply")
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    assert env["action"] == "resume"
    assert env["result"] == "applied"
    assert ws6.head() == head6, "no uncommitted artifacts -> no empty commit"
    assert int(ws6.git("rev-list", "--count", "HEAD").stdout.strip()) == count6
    assert ws6.git("status", "--porcelain").stdout.strip() == ""
    assert "spine_recovery_result: applied" in _spine_text(ws6)


# ---------------------------------------------------------------------------
# T019 — salvage gate
# ---------------------------------------------------------------------------

def _salvage_fixture(ws, *, log_lines=None):
    base = ws.init_git()
    ws.write_artifact("tasks.md")
    ws.write_status(exit_code=0, sentinel=0)
    ws.write_log(log_lines or ["working"])
    ws.write_spine(state="running", base_commit=base, attempt=1,
                   run_id="run-1")
    return base


def test_salvage_gate_writes_before_commit(tmp_path):
    """C-30: complete artifacts without a sentinel stay retry(salvage-not-
    recorded) with requires_salvage=true; --salvage --evidence reclassifies
    to resume(salvage-accepted), writes the spine salvage+recovery record
    before the commit, refuses unlocatable evidence (exit 1), exits 2 for an
    ANOMALY: last line, and clears requires_salvage."""
    # -- default: retry(salvage-not-recorded), requires_salvage true --------
    ws = MatrixWorkspace(tmp_path / "no-salvage")
    _salvage_fixture(ws)
    dry = ws.recover()
    assert dry.returncode == 0, dry.stderr
    denv = _json(dry)
    assert denv["action"] == "retry"
    assert denv["reason"] == "salvage-not-recorded"
    assert denv["requires_salvage"] is True
    assert denv["result"] == "dry-run"
    head = ws.head()
    proc = ws.recover("--apply")
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    assert env["action"] == "retry"
    assert env["reason"] == "salvage-not-recorded"
    assert env["requires_salvage"] is True
    assert env["result"] == "applied"
    assert ws.head() == head, "a retry must not commit stage artifacts"
    assert "spine_retry_reason: salvage-not-recorded" in _spine_text(ws)

    # -- unlocatable evidence refused on dry-run and --apply ---------------
    ws2 = MatrixWorkspace(tmp_path / "unlocatable")
    _salvage_fixture(ws2)
    before = ws2.spine.read_bytes()
    head2 = ws2.head()
    for extra in ((), ("--apply",)):
        proc = ws2.recover("--salvage", "--evidence", "notes/missing.md",
                           *extra)
        assert proc.returncode == 1, proc.stdout
        env = _json(proc)
        assert env["result"] == "refused"
        assert env["reason"] == "salvage-evidence-not-locatable"
        assert ws2.spine.read_bytes() == before
        assert ws2.head() == head2

    # -- ANOMALY: last line excludes the salvage flag (exit 2) -------------
    ws3 = MatrixWorkspace(tmp_path / "anomaly")
    _salvage_fixture(ws3, log_lines=["working", "ANOMALY: broken"])
    ws3.write_artifact("notes/salvage.md")
    before3 = ws3.spine.read_bytes()
    proc = ws3.recover("--apply", "--salvage", "--evidence",
                       "notes/salvage.md")
    assert proc.returncode == 2, proc.stdout
    assert ws3.spine.read_bytes() == before3

    # -- locatable evidence reclassifies and writes spine before commit ----
    ws4 = MatrixWorkspace(tmp_path / "salvage-apply")
    _salvage_fixture(ws4)
    ws4.write_artifact("notes/salvage.md")
    capture = ws4.root / "pre-commit-spine.txt"
    _install_precommit_capture(ws4, capture)
    proc = ws4.recover("--apply", "--salvage", "--evidence",
                       "notes/salvage.md")
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    assert env["action"] == "resume"
    assert env["reason"] == "salvage-accepted"
    assert env["requires_salvage"] is False
    assert env["result"] == "applied"
    assert env["applied"] is True
    assert env["detail"].get("rewritten_from") == "retry"
    assert ws4.git("log", "-1", "--format=%s").stdout.strip() == (
        "docs(demo): resume tasks after interruption (run=run-1 attempt=1)")
    committed = ws4.git("show", "--name-only", "--format=", "HEAD").stdout.split()
    assert committed == [".specify/specs/demo/tasks.md"]
    assert capture.exists(), "pre-commit hook must have run"
    at_commit = capture.read_text(encoding="utf-8")
    assert "spine_salvage: accepted" in at_commit
    assert "spine_salvage_evidence: notes/salvage.md" in at_commit
    assert "spine_recovery_result: pending" in at_commit
    assert "spine_recovery_action: resume" in at_commit
    final = _spine_text(ws4)
    assert "spine_salvage: accepted" in final
    assert "spine_salvage_evidence: notes/salvage.md" in final
    assert re.search(r"spine_salvage_at: \d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z",
                     final), final
    assert "spine_recovery_result: applied" in final
    assert ws4.check_spine().returncode == 0


# ---------------------------------------------------------------------------
# T019 — implement special case
# ---------------------------------------------------------------------------

def test_implement_uncommitted_code_rewrites_to_retry(tmp_path):
    """C-29: resume on stage=implement with uncommitted/untracked code or test
    paths rewrites to retry(implement-code-uncommitted); code is never
    auto-committed."""
    ws = MatrixWorkspace(tmp_path, stage="implement")
    base = ws.init_git()
    (ws.repo / "src").mkdir()
    (ws.repo / "src" / "module.py").write_text("v1\n", encoding="utf-8")
    assert ws.git("add", "-A").returncode == 0
    assert ws.git("commit", "-q", "-m", "code: first").returncode == 0
    head = ws.head()
    # uncommitted + untracked code/test work
    (ws.repo / "src" / "module.py").write_text("v2\n", encoding="utf-8")
    (ws.repo / "tests").mkdir(exist_ok=True)
    (ws.repo / "tests" / "test_new.py").write_text("x\n", encoding="utf-8")
    ws.write_status(exit_code=0, sentinel=0)
    ws.write_log(["working"])
    ws.write_spine(state="running", stage="implement", base_commit=base,
                   attempt=1, run_id="run-1", salvage="accepted",
                   salvage_evidence="notes/a.md",
                   salvage_at="2026-12-18T00:00:00Z")
    snap = ws.snapshot()
    assert snap.returncode == 0, snap.stderr
    assert _json(snap)["recovery_action"] == "resume", (
        "fixture assumption: snapshot must first adjudicate resume"
    )

    proc = ws.recover("--apply")
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    assert env["action"] == "retry"
    assert env["reason"] == "implement-code-uncommitted"
    assert env["detail"].get("rewritten_from") == "resume"
    assert env["result"] == "applied"
    assert ws.head() == head, "code/test paths must never be auto-committed"
    porcelain = ws.git("status", "--porcelain", "--untracked-files=all").stdout
    assert "src/module.py" in porcelain and "tests/test_new.py" in porcelain
    spine = _spine_text(ws)
    assert "spine_state: retrying" in spine
    assert "spine_retry_reason: implement-code-uncommitted" in spine
    assert "spine_recovery_action: retry" in spine


# ---------------------------------------------------------------------------
# T019 — retry isolation
# ---------------------------------------------------------------------------

def _retry_fixture(ws):
    base = ws.init_git()
    ws.write_status(exit_code=1, sentinel=0)
    ws.write_pid()
    ws.write_heartbeat()
    ws.path("hook").write_text("event=hook stage=%s\n" % ws.stage,
                               encoding="utf-8")
    ws.write_watchbeat()
    ws.write_log(["working"])
    ws.write_spine(state="running", base_commit=base, attempt=1,
                   run_id="run-1")
    return base


def test_retry_isolation_dir_and_partial_failure(tmp_path, monkeypatch):
    """C-32/C-33: retry isolates status/pid/heartbeat/hook/watchbeat (never
    log) into attempts/<attempt>-<run-id>-<epoch>/ with unique suffixes,
    zero deletion, missing carriers ok, pending->retrying/attempt increment,
    repeated already-applied, and visible partial failure semantics."""
    ws = MatrixWorkspace(tmp_path / "retry")
    _retry_fixture(ws)
    carriers = ["status", "pid", "heartbeat", "hook-event-tasks.json",
                "watchbeat"]
    carrier_paths = {
        "status": ws.path("status"),
        "pid": ws.path("pid"),
        "heartbeat": ws.path("heartbeat"),
        "hook-event-tasks.json": ws.path("hook"),
        "watchbeat": ws.path("watchbeat"),
    }
    log_path = ws.path("log")
    log_before = log_path.read_bytes()

    dry = ws.recover()
    assert dry.returncode == 0, dry.stderr
    denv = _json(dry)
    assert denv["action"] == "retry"
    assert denv["reason"] == "terminal-retry"
    assert denv["result"] == "dry-run"
    assert denv["moved"] == [] and denv["remaining"] == []
    assert not (ws.state_dir / "attempts").exists()
    for name in carriers:
        assert carrier_paths[name].exists(), "dry-run must not move carriers"

    proc = ws.recover("--apply")
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    assert env["action"] == "retry"
    assert env["reason"] == "terminal-retry"
    assert env["result"] == "applied"
    assert env["applied"] is True
    assert set(env["moved"]) == set(carriers)
    assert env["remaining"] == []
    attempts = ws.state_dir / "attempts"
    dirs = [p for p in attempts.iterdir() if p.is_dir()]
    assert len(dirs) == 1
    iso = dirs[0]
    assert re.match(r"^1-run-1-\d+$", iso.name), iso.name
    for name in carriers:
        assert (iso / carrier_paths[name].name).exists(), name
        assert not carrier_paths[name].exists(), name
    assert log_path.exists() and log_path.read_bytes() == log_before, (
        "log is never moved")
    isolation_detail = env["detail"].get("isolation") or {}
    assert Path(isolation_detail.get("dir")).resolve() == iso.resolve()
    by_name = {item.get("name"): item
               for item in isolation_detail.get("carriers") or []}
    assert by_name["hook-event-tasks.json"]["attribution"] == "legacy-stale"
    assert by_name["status"]["attribution"] == "own"
    spine = _spine_text(ws)
    assert "spine_state: retrying" in spine
    assert "spine_attempt: 2" in spine
    assert "spine_retry_reason: terminal-retry" in spine
    assert str(iso) in spine, "spine_evidence carries the isolation pointer"
    assert "spine_recovery_action: retry" in spine
    assert "spine_recovery_result: applied" in spine
    assert "spine_recovery_run_id: run-1" in spine
    assert "spine_recovery_attempt: 1" in spine
    assert ws.check_spine().returncode == 0

    # next dispatch sees no old carriers
    snap = ws.snapshot()
    assert snap.returncode == 0, snap.stderr
    senv = _json(snap)
    for signal in ("pid", "status", "heartbeat", "watchbeat"):
        assert senv["evidence"][signal]["status"] in ("missing", "na"), signal

    # repeat after applied -> already-applied, no second isolation/increment
    spine_after = ws.spine.read_bytes()
    repeat = ws.recover("--apply")
    assert repeat.returncode == 0, repeat.stderr
    renv = _json(repeat)
    assert renv["result"] == "already-applied"
    assert renv["applied"] is False
    assert ws.spine.read_bytes() == spine_after
    assert len([p for p in attempts.iterdir() if p.is_dir()]) == 1

    # isolation dir naming: next free suffix, never overwrite
    engine = _load_engine()
    probe_root = tmp_path / "iso-naming"
    probe_state = probe_root / "state"
    (probe_state / "attempts").mkdir(parents=True)
    epoch = 1700000000
    base_dir = probe_state / "attempts" / ("1-run-1-%d" % epoch)
    assert engine.isolation_target(probe_state, 1, "run-1", epoch) == base_dir
    base_dir.mkdir()
    assert engine.isolation_target(probe_state, 1, "run-1", epoch) == (
        base_dir.parent / ("1-run-1-%d-1" % epoch))
    (base_dir.parent / ("1-run-1-%d-1" % epoch)).mkdir()
    assert engine.isolation_target(probe_state, 1, "run-1", epoch) == (
        base_dir.parent / ("1-run-1-%d-2" % epoch))

    # partial failure at the move helper: moved + remaining, no rollback
    partial_state = tmp_path / "partial"
    partial_state.mkdir()
    names = ["status", "pid", "heartbeat"]
    sources = []
    for idx, name in enumerate(names):
        path = partial_state / ("carrier-%s" % idx)
        path.write_text("x\n", encoding="utf-8")
        sources.append((name, path))
    partial_iso = partial_state / "iso"
    partial_iso.mkdir()
    real_replace = os.replace
    calls = {"n": 0}

    def flaky_replace(src, dst):
        calls["n"] += 1
        if calls["n"] == 2:
            raise OSError("injected move failure")
        return real_replace(src, dst)

    monkeypatch.setattr(engine.os, "replace", flaky_replace)
    moved, remaining, error = engine.retry_move_carriers(
        sources, partial_iso)
    monkeypatch.undo()
    assert moved == ["status"]
    assert remaining == ["pid", "heartbeat"]
    assert error, "a partial failure must surface an error"
    assert (partial_iso / "carrier-0").exists()
    assert sources[0][1].exists() is False
    assert sources[1][1].exists() and sources[2][1].exists()

    # CLI failure visibility: unwritable attempts parent -> failed exit 1,
    # moved[]/remaining[], no attempt increment, spine failed record visible
    ws3 = MatrixWorkspace(tmp_path / "retry-fail")
    _retry_fixture(ws3)
    attempts3 = ws3.state_dir / "attempts"
    attempts3.mkdir()
    attempts3.chmod(0o555)
    try:
        proc = ws3.recover("--apply")
        assert proc.returncode == 1, proc.stdout
        env3 = _json(proc)
        assert env3["action"] == "retry"
        assert env3["result"] == "failed"
        assert env3["applied"] is False
        assert env3["moved"] == []
        assert set(env3["remaining"]) == set(carriers)
        assert env3["detail"].get("failed_step")
        spine3 = _spine_text(ws3)
        assert "spine_recovery_result: failed" in spine3
        assert "spine_recovery_failed_step:" in spine3
        assert "spine_attempt: 1" in spine3, "failed retry must not increment"
        assert "spine_state: running" in spine3
        assert "spine_retry_reason" not in spine3
        for name in carriers:
            assert carrier_paths[name].exists() or (
                ws3.state_dir / carrier_paths[name].name).exists(), name
    finally:
        attempts3.chmod(0o755)


# ---------------------------------------------------------------------------
# T019 — stop handoff
# ---------------------------------------------------------------------------

def _stop_fixture(ws):
    ws.init_git()
    ws.write_status(exit_code=1, sentinel=0)
    ws.write_log(["working"])
    ws.write_spine(state="running", attempt=2, retry_limit=2,
                   run_id="run-1")


def test_stop_handoff_four_elements_and_rebuild(tmp_path):
    """C-34/C-35: stop writes stalled spine first, then one unique handoff
    with the four elements, watcher snapshot fields, process_action=none and
    no signals/deletions; repeat is already-applied or rebuilds a missing
    handoff; requires_explicit_decision is recorded without acting on it."""
    ws = MatrixWorkspace(tmp_path / "stop")
    _stop_fixture(ws)
    status_before = ws.path("status").read_bytes()
    log_before = ws.path("log").read_bytes()
    spine_before = ws.spine.read_bytes()

    dry = ws.recover()
    assert dry.returncode == 0, dry.stderr
    denv = _json(dry)
    assert denv["action"] == "stop"
    assert denv["reason"] == "attempts-exhausted"
    assert denv["result"] == "dry-run"
    assert denv["requires_explicit_decision"] is False
    assert ws.spine.read_bytes() == spine_before
    assert not list(ws.state_dir.glob("handoff-*.md"))

    proc = ws.recover("--apply")
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    assert env["action"] == "stop"
    assert env["result"] == "applied"
    assert env["applied"] is True
    assert env["requires_explicit_decision"] is False
    spine = _spine_text(ws)
    assert "spine_state: stalled" in spine
    assert "spine_stall_reason: attempts-exhausted" in spine
    assert "spine_stage: tasks" in spine
    assert "spine_evidence:" in spine
    assert "spine_recovery_action: stop" in spine
    assert "spine_recovery_result: applied" in spine
    assert "spine_recovery_run_id: run-1" in spine
    assert "spine_recovery_attempt: 2" in spine
    handoff_path = Path(env["detail"]["handoff"])
    assert handoff_path == ws.state_dir / handoff_path.name
    assert re.match(r"^handoff-demo-line-\d+\.md$", handoff_path.name)
    assert handoff_path.is_file()
    assert "spine_handoff_path: %s" % handoff_path in spine
    assert ws.check_spine().returncode == 0

    text = handoff_path.read_text(encoding="utf-8")
    for needle in ("What was found", "Why it is heavy", "derived=true",
                   "Intermediates", "Dispositions", "process_action=none",
                   str(ws.spine), str(ws.path("status")), str(ws.path("log"))):
        assert needle in text, "handoff missing %s" % needle
    dispositions = [line for line in text.splitlines()
                    if re.match(r"^\d+\.\s", line)]
    assert 2 <= len(dispositions) <= 3, dispositions
    watcher_lines = {}
    in_watcher = False
    for line in text.splitlines():
        if "Watcher snapshot" in line:
            in_watcher = True
            continue
        if in_watcher and ":" in line:
            key, _, value = line.lstrip("- ").partition(":")
            watcher_lines[key.strip()] = value.strip()
    for key in ("verdict", "pid", "heartbeat", "rc", "reason",
                "grace_expired"):
        assert key in watcher_lines, "handoff watcher field missing: %s" % key
    assert watcher_lines["verdict"] == "null"
    assert watcher_lines["pid"] == "null"
    assert watcher_lines["heartbeat"] == "null"
    assert watcher_lines["rc"] == "null"
    assert watcher_lines["reason"] == "null"
    assert watcher_lines["grace_expired"] in ("false", "null")

    # no deletions / no worktree removal / same signal files
    assert ws.path("status").read_bytes() == status_before
    assert ws.path("log").read_bytes() == log_before
    assert (ws.repo / ".git").is_dir()

    # repeat stop -> already-applied, no new handoff
    handoff_bytes = handoff_path.read_bytes()
    spine_after = ws.spine.read_bytes()
    repeat = ws.recover("--apply")
    assert repeat.returncode == 0, repeat.stderr
    renv = _json(repeat)
    assert renv["action"] == "stop"
    assert renv["result"] == "already-applied"
    assert renv["applied"] is False
    assert handoff_path.read_bytes() == handoff_bytes
    assert len(list(ws.state_dir.glob("handoff-*.md"))) == 1
    assert ws.spine.read_bytes() == spine_after

    # missing handoff -> rebuilt and reported as applied
    handoff_path.unlink()
    rebuilt = ws.recover("--apply")
    assert rebuilt.returncode == 0, rebuilt.stderr
    renv = _json(rebuilt)
    assert renv["result"] == "applied"
    assert renv["applied"] is True
    new_handoff = Path(renv["detail"]["handoff"])
    assert new_handoff != handoff_path
    assert new_handoff.is_file()
    assert "spine_handoff_path: %s" % new_handoff in _spine_text(ws)

    # requires_explicit_decision predicate (live TIMEOUT / stale-unisolated)
    engine = _load_engine()
    assert engine.stop_requires_explicit_decision(
        "stop", "TIMEOUT", True, "running") is True
    assert engine.stop_requires_explicit_decision(
        "stop", "TIMEOUT", False, "running") is False
    assert engine.stop_requires_explicit_decision(
        "stop", "FAILED", False, "stale-unisolated") is True
    assert engine.stop_requires_explicit_decision(
        "watch", "TIMEOUT", True, "running") is False
    assert engine.stop_requires_explicit_decision(
        "stop", "FAILED", False, "attempts-exhausted") is False

    # unknown deadline grace -> grace_expired null in the handoff
    ws_unknown = MatrixWorkspace(tmp_path / "stop-grace-unknown")
    _stop_fixture(ws_unknown)
    proc = ws_unknown.recover("--apply", thresholds=False)
    assert proc.returncode == 0, proc.stderr
    env_u = _json(proc)
    handoff_u = Path(env_u["detail"]["handoff"]).read_text(encoding="utf-8")
    assert re.search(r"grace_expired:\s*null", handoff_u), handoff_u

    # handoff / spine write failure -> failed exit 1 (visible)
    ws_fail = MatrixWorkspace(tmp_path / "stop-fail")
    _stop_fixture(ws_fail)
    ws_fail.state_dir.chmod(0o555)
    try:
        proc = ws_fail.recover("--apply")
        assert proc.returncode == 1, proc.stdout
        env_f = _json(proc)
        assert env_f["action"] == "stop"
        assert env_f["result"] == "failed"
        assert env_f["applied"] is False
        assert env_f["detail"].get("failed_step")
    finally:
        ws_fail.state_dir.chmod(0o755)


# ---------------------------------------------------------------------------
# T019 — missing / unknown evidence stays missing / unknown
# ---------------------------------------------------------------------------

def test_missing_and_unknown_evidence_stays_missing_or_unknown(tmp_path):
    """C-42/C-43: missing evidence stays missing (null watcher fields, no
    fabricated signal files) and an unknown commit baseline stays unknown
    (verify with commit-baseline-unknown, never guessed as resume)."""
    ws = MatrixWorkspace(tmp_path / "missing")
    _stop_fixture(ws)
    proc = ws.recover("--apply")
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    handoff = Path(env["detail"]["handoff"]).read_text(encoding="utf-8")
    for key in ("verdict", "pid", "heartbeat", "rc", "reason"):
        assert re.search(r"[- ]?%s:\s*null" % key, handoff), (
            "missing watcher field %s must be null" % key)
    assert not ws.path("pid").exists()
    assert not ws.path("heartbeat").exists()
    assert not ws.path("watchbeat").exists()

    # unknown commit baseline -> DONE verify commit-baseline-unknown
    ws2 = MatrixWorkspace(tmp_path / "unknown-baseline")
    ws2.init_git()
    ws2.write_artifact("tasks.md")
    ws2.write_status(exit_code=0, sentinel=1)
    ws2.write_log(["working", "TASKS-DONE"])
    ws2.write_spine(state="running", base_commit=None, attempt=1,
                    run_id="run-1")
    snap = ws2.snapshot()
    assert snap.returncode == 0, snap.stderr
    senv = _json(snap)
    assert senv["evidence"]["commits"]["value_state"] == "unknown"
    dry = ws2.recover()
    assert dry.returncode == 0, dry.stderr
    denv = _json(dry)
    assert denv["action"] == "verify"
    assert denv["reason"] == "commit-baseline-unknown"
    assert denv["decision"]["reason"] == "commit-baseline-unknown"
    head2 = ws2.head()
    proc = ws2.recover("--apply")
    assert proc.returncode == 0, proc.stderr
    env2 = _json(proc)
    assert env2["result"] == "already-applied"
    assert env2["applied"] is False
    assert ws2.head() == head2


# ---------------------------------------------------------------------------
# T019 — 065a snapshot regression control
# ---------------------------------------------------------------------------

def test_065a_snapshot_regression_control(tmp_path):
    """C-58/C-57: the 065a snapshot surface stays backwards-compatible —
    required top-level fields, thresholds with additive window, eight-form
    closed vocabulary with 065a/065b detectors, read-only."""
    ws = MatrixWorkspace(tmp_path / "regression")
    pid, start = _live_pid_and_start()
    ws.write_pid(pid=pid, start=start)
    ws.write_heartbeat()
    ws.write_watchbeat(at=NOW, window=300)
    ws.write_log(["working"])
    ws.write_spine(state="running", attempt=1, run_id="run-1")
    before = sorted(p.name for p in ws.state_dir.iterdir())
    spine_before = ws.spine.read_bytes()

    proc = ws.snapshot()
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    required = [
        "schema_version", "line_id", "run_id", "stage", "loop_state",
        "verdict_source", "loop_state_reason", "watch_verdict",
        "recovery_action", "recovery_reason", "recovery_decision",
        "false_completion", "spine", "registry", "paths", "thresholds",
        "evidence", "interruptions", "missing_artifacts",
        "uncommitted_artifacts", "stale_signals", "evaluated_at",
    ]
    for field in required:
        assert field in env, "snapshot field missing: %s" % field
    assert env["schema_version"] == 1
    assert env["loop_state"] == "RUNNING"
    assert env["recovery_action"] == "watch"
    for key in ("start_grace", "deadline_grace", "heartbeat_max_age",
                "retry_limit", "window"):
        assert key in env["thresholds"], "thresholds missing %s" % key
    engine = _load_engine()
    assert engine.FORMS_065A == [
        "unwatched", "dead-no-exit-record", "deadline-overrun-live",
        "artifacts-without-completion", "stale-signal", "remote-unreachable",
    ]
    for item in env["interruptions"]:
        assert set(item) == {"form", "detail", "evidence", "detector"}
        assert item["form"] in engine.INTERRUPTION_FORMS
        assert item["detector"] in ("065a", "065b")
    assert sorted(p.name for p in ws.state_dir.iterdir()) == before
    assert ws.spine.read_bytes() == spine_before


# ---------------------------------------------------------------------------
# implement-repair-r2 — PKG2-F001 regression
# ---------------------------------------------------------------------------

def test_salvage_reclassification_rechecks_attempt_unknown(tmp_path):
    """C-27/C-28/C-30/C-37/C-42 (PKG2-F001): a retry(salvage-not-recorded)
    decision with a missing spine_attempt that --salvage --evidence
    reclassifies to resume(salvage-accepted) MUST re-run the resume
    known-attempt precondition and downgrade to retry(attempt-unknown) on
    both dry-run and --apply: no resume commit, no resume pending or
    spine_salvage write, no crash (valid schema_version=1 envelope), and a
    numeric spine_recovery_attempt."""
    ws = MatrixWorkspace(tmp_path / "salvage-attempt-unknown")
    base = ws.init_git()
    ws.write_artifact("tasks.md")
    ws.write_artifact("notes/salvage.md")
    ws.write_status(exit_code=0, sentinel=0)
    ws.write_log(["working"])
    ws.write_spine(state="running", base_commit=base, attempt=None,
                   run_id="run-1")
    assert "spine_attempt:" not in _spine_text(ws)

    snap = ws.snapshot()
    assert snap.returncode == 0, snap.stderr
    senv = _json(snap)
    assert senv["recovery_action"] == "retry"
    assert senv["recovery_reason"] == "salvage-not-recorded"
    assert senv["recovery_decision"]["blocked_by"] == []

    head = ws.head()
    spine_before = ws.spine.read_bytes()

    # -- dry-run: downgrade to retry(attempt-unknown), zero write ----------
    dry = ws.recover("--salvage", "--evidence", "notes/salvage.md")
    assert dry.returncode == 0, dry.stderr
    denv = _json(dry)
    assert denv["schema_version"] == 1
    assert denv["operation"] == "recover"
    assert denv["action"] == "retry"
    assert denv["reason"] == "attempt-unknown"
    assert denv["result"] == "dry-run"
    assert denv["applied"] is False
    assert denv["requires_salvage"] is False
    assert "commit" not in " ".join(denv["steps"]).lower()
    assert ws.head() == head
    assert ws.spine.read_bytes() == spine_before
    assert not (ws.state_dir / "attempts").exists()

    # -- --apply: existing retry semantics; never a resume commit/pending ---
    proc = ws.recover("--apply", "--salvage", "--evidence",
                      "notes/salvage.md")
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    assert env["schema_version"] == 1
    assert env["operation"] == "recover"
    assert env["action"] == "retry"
    assert env["reason"] == "attempt-unknown"
    assert env["result"] == "applied"
    assert env["applied"] is True
    assert ws.head() == head, "the downgraded retry must not create a commit"
    spine = _spine_text(ws)
    assert "spine_state: retrying" in spine
    assert "spine_attempt: 1" in spine
    assert "spine_retry_reason: attempt-unknown" in spine
    assert "spine_recovery_action: retry" in spine
    assert "spine_recovery_result: applied" in spine
    assert "spine_recovery_result: pending" not in spine
    assert re.search(r"^spine_recovery_attempt: \d+$", spine, re.M), spine
    assert "spine_recovery_attempt: 0" in spine
    assert "spine_recovery_reason: attempt-unknown" in spine
    assert "spine_salvage" not in spine
    assert ws.check_spine().returncode == 0

# ---------------------------------------------------------------------------
# T027 — US4: lock contention/stale lock/--break-lock, action-changed,
# multi-line concurrency, atomic write/prose diff, pending->applied/failed,
# recover --out boundary, idempotent repeat, refusal re-assertions
# ---------------------------------------------------------------------------

def _recover_argv(ws, extra, repo=True, spec_dir=True, spine=True,
                  thresholds=True):
    argv = ["--action", "recover", "--line-id", ws.line,
            "--stage", ws.stage]
    if spine:
        argv += ["--spine", str(ws.spine)]
    argv += ["--state-dir", str(ws.state_dir)]
    if spec_dir is True:
        argv += ["--spec-dir", str(ws.spec_dir)]
    elif spec_dir:
        argv += ["--spec-dir", str(spec_dir)]
    if repo is True:
        argv += ["--repo", str(ws.repo)]
    elif repo:
        argv += ["--repo", str(repo)]
    argv += ["--watch-script", str(ws.no_watch)]
    if thresholds:
        argv += ["--start-grace", "0", "--deadline-grace", "0",
                 "--heartbeat-max-age", "3600"]
    argv += [str(item) for item in extra]
    return argv


def test_lock_contention_stale_lock_and_break_lock(tmp_path):
    """C-39/C-40: a held lock yields locked exit 1 with detail.holder and
    stale locks are never auto-cleared; an unreadable holder reports
    {path, unreadable}; dry-run never locks; --break-lock moves the old lock
    into attempts/lock-<epoch>-<line>/ via os.replace without unlinking it,
    then completes."""
    ws = MatrixWorkspace(tmp_path / "lock")
    _stop_fixture(ws)
    lock = ws.state_dir / ("recover-%s.lock" % ws.line)
    holder = {"pid": 424242, "start": "777", "run_id": "other-run",
              "at": NOW, "action": "stop", "stage": "tasks"}
    raw_holder = json.dumps(holder) + "\n"
    lock.write_text(raw_holder, encoding="utf-8")
    spine_before = ws.spine.read_bytes()

    proc = ws.recover("--apply", "--lock-wait", "0.1")
    assert proc.returncode == 1, proc.stdout
    env = _json(proc)
    assert env["result"] == "locked"
    assert env["result"] != "already-applied"
    assert env["applied"] is False
    assert env["action"] == "stop"
    assert env["detail"]["holder"] == holder
    assert env["steps"], "locked still carries the deterministic plan"
    assert lock.read_text(encoding="utf-8") == raw_holder, (
        "a stale lock MUST NOT be auto-cleared")
    assert ws.spine.read_bytes() == spine_before
    assert not list(ws.state_dir.glob("handoff-*.md"))
    assert not (ws.state_dir / "attempts").exists()

    dry = ws.recover("--lock-wait", "0.1")
    assert dry.returncode == 0, dry.stdout
    assert _json(dry)["result"] == "dry-run"

    lock.write_text("not json\n", encoding="utf-8")
    proc_un = ws.recover("--apply", "--lock-wait", "0")
    assert proc_un.returncode == 1, proc_un.stdout
    env_un = _json(proc_un)
    assert env_un["result"] == "locked"
    assert env_un["detail"]["holder"] == {
        "path": str(lock), "unreadable": True}

    lock.write_text(raw_holder, encoding="utf-8")
    proc_b = ws.recover("--apply", "--break-lock", "--lock-wait", "0.2")
    assert proc_b.returncode == 0, proc_b.stdout + proc_b.stderr
    env_b = _json(proc_b)
    assert env_b["result"] == "applied"
    assert env_b["applied"] is True
    assert env_b["action"] == "stop"
    assert not lock.exists(), "the own lock is released after apply"
    attempts = ws.state_dir / "attempts"
    lock_dirs = [p for p in attempts.iterdir()
                 if p.is_dir() and p.name.startswith("lock-")]
    assert len(lock_dirs) == 1, lock_dirs
    assert re.match(r"^lock-\d+-%s$" % re.escape(ws.line),
                    lock_dirs[0].name), lock_dirs[0].name
    moved_lock = lock_dirs[0] / lock.name
    assert moved_lock.is_file(), "the old lock is moved, never unlinked"
    assert moved_lock.read_text(encoding="utf-8") == raw_holder
    spine_text = _spine_text(ws)
    assert "spine_state: stalled" in spine_text
    assert "spine_recovery_result: applied" in spine_text
    assert len(list(ws.state_dir.glob("handoff-*.md"))) == 1
    assert ws.check_spine().returncode == 0


def test_action_changed_refusal_no_side_effects(tmp_path, monkeypatch, capsys):
    """C-40: after acquiring the lock the snapshot is re-evaluated; a changed
    recovery_action yields refused(action-changed) exit 1 with
    detail.current_action, zero side effects and the own lock released."""
    ws = MatrixWorkspace(tmp_path / "action-changed")
    _stop_fixture(ws)
    engine = _load_engine()
    real_eval = engine.evaluate_snapshot_for_recover
    calls = {"n": 0}

    def drifting_eval(args):
        calls["n"] += 1
        snap = real_eval(args)
        if calls["n"] >= 2:
            snap = dict(snap)
            snap["recovery_action"] = "watch"
            snap["recovery_reason"] = "running"
            decision = dict(snap.get("recovery_decision") or {})
            decision["action"] = "watch"
            decision["reason"] = "running"
            snap["recovery_decision"] = decision
        return snap

    monkeypatch.setattr(engine, "evaluate_snapshot_for_recover", drifting_eval)
    spine_before = ws.spine.read_bytes()
    argv = _recover_argv(ws, ["--apply", "--lock-wait", "0.2"])
    with pytest.raises(SystemExit) as exc:
        engine.main(argv)
    assert exc.value.code == 1
    env = json.loads(capsys.readouterr().out)
    assert env["result"] == "refused"
    assert env["reason"] == "action-changed"
    assert env["applied"] is False
    assert env["detail"]["current_action"] == "watch"
    assert calls["n"] >= 2, "the snapshot is re-evaluated after the lock"
    assert not (ws.state_dir / ("recover-%s.lock" % ws.line)).exists(), (
        "the refused caller releases its own lock")
    assert not list(ws.state_dir.glob("handoff-*.md"))
    assert ws.spine.read_bytes() == spine_before
    assert "spine_recovery_result" not in _spine_text(ws)
    assert ws.check_spine().returncode == 0


def test_two_line_concurrent_recover_apply_isolation(tmp_path):
    """C-41: two lines sharing a state dir run recover --apply concurrently
    with per-line locks and per-line paths only: no shared aggregate, no
    cross-line writes, both succeed."""
    shared_state = tmp_path / "shared-state"
    shared_state.mkdir()
    lines = []
    for name in ("line-a", "line-b"):
        ws = MatrixWorkspace(tmp_path / ("ws-%s" % name))
        ws.line = name
        ws.state_dir = shared_state
        ws.spine = shared_state / ("spine-%s.md" % name)
        ws.init_git()
        run_id = "run-%s" % name[-1]
        ws.write_status(exit_code=1, sentinel=0, run=run_id)
        ws.write_log(["working"])
        ws.write_spine(state="running", attempt=2, retry_limit=2,
                       run_id=run_id)
        lines.append((name, ws, run_id))

    barrier = threading.Barrier(2)
    env = lines[0][1].env

    def run_one(argv):
        barrier.wait(timeout=10)
        return subprocess.run(
            [sys.executable, str(SCRIPT), *argv],
            capture_output=True, text=True, env=env, timeout=120,
        )

    argvs = [_recover_argv(ws, ["--apply", "--lock-wait", "1.0"])
             for _name, ws, _run in lines]
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(run_one, argv) for argv in argvs]
        procs = [f.result() for f in futures]

    for (name, ws, run_id), proc in zip(lines, procs):
        assert proc.returncode == 0, proc.stdout + proc.stderr
        envelope = _json(proc)
        assert envelope["action"] == "stop"
        assert envelope["result"] == "applied"
        assert envelope["line_id"] == name
        handoff = Path(envelope["detail"]["handoff"])
        assert handoff.parent == shared_state
        assert handoff.name.startswith("handoff-%s-" % name)
        assert handoff.is_file()
        spine_text = ws.spine.read_text(encoding="utf-8")
        assert "spine_recovery_run_id: %s" % run_id in spine_text
        assert "spine_handoff_path: %s" % handoff in spine_text
        assert "spine_state: stalled" in spine_text
        assert ws.check_spine().returncode == 0

    spine_a = lines[0][1].spine.read_text(encoding="utf-8")
    spine_b = lines[1][1].spine.read_text(encoding="utf-8")
    assert "run-a" not in spine_b and "run-b" not in spine_a
    names = sorted(p.name for p in shared_state.iterdir())
    assert not [n for n in names if n.startswith("recover-") and n.endswith(".lock")]
    for entry in names:
        assert re.match(
            r"^(spine-line-[ab]\.md|status-line-[ab]-tasks|"
            r"log-line-[ab]-tasks\.log|handoff-line-[ab]-\d+\.md)$",
            entry), "unexpected shared aggregate/path: %s" % entry


def test_atomic_spine_write_prose_diff_and_no_half_write(tmp_path, monkeypatch,
                                                        capsys):
    """C-38/FR-013: the recovery spine write goes through a same-dir temp
    file + os.replace (target is never truncated in place) and prose outside
    the fence stays byte-identical."""
    ws = MatrixWorkspace(tmp_path / "atomic")
    ws.init_git()
    ws.write_status(exit_code=1, sentinel=0)
    ws.write_log(["working"])
    prose_prefix = (
        "# Loop State Spine — demo-line\n\n"
        "prose before fence — keep exactly  \n"
    )
    prose_suffix = "\nprose after fence — unchanged ✓\n"
    fence = [
        "<!-- loop-state:begin -->",
        "spine_schema: v1",
        "spine_state: running",
        "spine_stage: tasks",
        "spine_attempt: 2",
        "spine_retry_limit: 2",
        "spine_run_id: run-1",
        "spine_stage_started_at: %d" % (NOW - 100),
        "spine_stage_deadline_epoch: %d" % (NOW + 3600),
        "spine_pid_path: %s" % ws.path("pid"),
        "spine_status_path: %s" % ws.path("status"),
        "spine_log_path: %s" % ws.path("log"),
        "spine_heartbeat_path: %s" % ws.path("heartbeat"),
        "<!-- loop-state:end -->",
    ]
    original = prose_prefix + "\n".join(fence) + prose_suffix
    ws.spine.write_text(original, encoding="utf-8")

    engine = _load_engine()
    replace_records = []
    real_replace = os.replace

    def spy_replace(src, dst):
        src_path = Path(src)
        dst_path = Path(dst)
        temp_content = None
        if dst_path == ws.spine and src_path.exists():
            temp_content = src_path.read_text(encoding="utf-8")
        target_before = None
        if dst_path == ws.spine and dst_path.exists():
            target_before = dst_path.read_text(encoding="utf-8")
        result = real_replace(src, dst)
        if dst_path == ws.spine:
            replace_records.append(
                (src_path.parent, temp_content, target_before))
        return result

    monkeypatch.setattr(engine.os, "replace", spy_replace)
    argv = _recover_argv(ws, ["--apply", "--lock-wait", "0.2"])
    with pytest.raises(SystemExit) as exc:
        engine.main(argv)
    assert exc.value.code == 0
    capsys.readouterr()

    after = ws.spine.read_text(encoding="utf-8")
    assert after.startswith(prose_prefix)
    assert after.endswith(prose_suffix)
    assert "spine_state: stalled" in after
    assert "spine_recovery_result: applied" in after
    assert ws.check_spine().returncode == 0
    spine_writes = [r for r in replace_records
                    if r[1] and "spine_state: stalled" in r[1]]
    assert spine_writes, "spine write must use a same-dir temp + os.replace"
    assert spine_writes[0][2] == original, (
        "the target file is never truncated in place before the atomic swap")
    for src_parent, temp_content, target_before in spine_writes:
        assert src_parent == ws.spine.parent
        assert "<!-- loop-state:begin -->" in temp_content
        assert "<!-- loop-state:end -->" in temp_content
        assert target_before is not None
        assert "<!-- loop-state:end -->" in target_before, (
            "every observed pre-replace target is a complete spine")
    assert "spine_recovery_result: pending" in spine_writes[0][1]
    assert "spine_recovery_result: applied" in spine_writes[-1][1]
    leftovers = [p.name for p in ws.state_dir.iterdir()
                 if p.name.startswith(".")]
    assert leftovers == [], leftovers


def test_recovery_record_pending_then_applied_and_failed_visible(
        tmp_path, monkeypatch, capsys):
    """C-37/C-42/FR-013/FR-014: pending is written before side effects and
    backfilled to applied; a failure leaves a visible failed record and failed
    step; a failed record does not short-circuit re-entry."""
    ws = MatrixWorkspace(tmp_path / "pending-applied")
    _stop_fixture(ws)
    engine = _load_engine()
    seen_at_handoff = {}
    real_atomic = engine.atomic_write

    def spy_atomic(path, content):
        target = Path(path)
        if target.name.startswith("handoff-"):
            seen_at_handoff["spine"] = ws.spine.read_text(encoding="utf-8")
        return real_atomic(path, content)

    monkeypatch.setattr(engine, "atomic_write", spy_atomic)
    argv = _recover_argv(ws, ["--apply", "--lock-wait", "0.2"])
    with pytest.raises(SystemExit) as exc:
        engine.main(argv)
    assert exc.value.code == 0
    capsys.readouterr()
    at_handoff = seen_at_handoff.get("spine")
    assert at_handoff, "the handoff write must have been observed"
    assert "spine_state: stalled" in at_handoff
    assert "spine_recovery_action: stop" in at_handoff
    assert "spine_recovery_result: pending" in at_handoff
    final = _spine_text(ws)
    assert "spine_recovery_result: applied" in final
    assert "spine_recovery_result: pending" not in final
    assert ws.check_spine().returncode == 0

    ws2 = MatrixWorkspace(tmp_path / "failed")
    _resume_fixture(ws2)
    hooks = ws2.repo / ".git" / "hooks"
    hooks.mkdir(parents=True, exist_ok=True)
    hook = hooks / "pre-commit"
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    head_before = ws2.head()
    proc = ws2.recover("--apply", "--lock-wait", "0.2")
    assert proc.returncode == 1, proc.stdout
    env = _json(proc)
    assert env["action"] == "resume"
    assert env["result"] == "failed"
    assert env["applied"] is False
    assert env["detail"].get("failed_step") == "commit"
    spine2 = _spine_text(ws2)
    assert "spine_recovery_result: failed" in spine2
    assert "spine_recovery_failed_step: commit" in spine2
    assert ws2.head() == head_before
    assert not (ws2.state_dir / ("recover-%s.lock" % ws2.line)).exists()

    hook.unlink()
    retry_proc = ws2.recover("--apply", "--lock-wait", "0.2")
    assert retry_proc.returncode == 0, retry_proc.stdout + retry_proc.stderr
    renv = _json(retry_proc)
    assert renv["result"] == "applied", (
        "a failed record must not short-circuit re-entry")
    assert renv["applied"] is True
    assert "spine_recovery_result: applied" in _spine_text(ws2)
    assert ws2.head() != head_before
    assert ws2.check_spine().returncode == 0


def test_recover_out_realpath_boundary_and_legal_target(tmp_path):
    """C-45: recover --out reuses the realpath boundary (inside state dir /
    repo -> exit 2, no file left); a legal target is atomic and identical to
    the stdout envelope."""
    ws = MatrixWorkspace(tmp_path / "out")
    _resume_fixture(ws)
    spine_before = ws.spine.read_bytes()
    bad_state = ws.state_dir / "recover-out.json"
    proc = ws.recover("--apply", "--out", str(bad_state))
    assert proc.returncode == 2
    assert not bad_state.exists()
    assert ws.spine.read_bytes() == spine_before

    bad_repo = ws.repo / "recover-out.json"
    proc = ws.recover("--out", str(bad_repo))
    assert proc.returncode == 2
    assert not bad_repo.exists()

    link = tmp_path / "link-out.json"
    os.symlink(ws.state_dir / "evil.json", link)
    proc = ws.recover("--out", str(link))
    assert proc.returncode == 2
    assert not (ws.state_dir / "evil.json").exists()

    out_dir = tmp_path / "outside"
    out_dir.mkdir()
    out = out_dir / "recover.json"
    proc = ws.recover("--out", str(out))
    assert proc.returncode == 0, proc.stderr
    assert out.read_text(encoding="utf-8") == proc.stdout
    assert json.loads(out.read_text(encoding="utf-8")) == json.loads(proc.stdout)
    assert [p.name for p in out_dir.iterdir()] == ["recover.json"]
    assert not (ws.state_dir / ("recover-%s.lock" % ws.line)).exists()


def test_repeat_idempotency_short_circuits_without_lock(tmp_path):
    """C-31/C-44: an already-applied repeat returns already-applied with zero
    writes and no lock acquisition (a foreign-held lock stays untouched),
    while locked stays a distinct result."""
    ws = MatrixWorkspace(tmp_path / "idempotent")
    _stop_fixture(ws)
    first = ws.recover("--apply", "--lock-wait", "0.2")
    assert first.returncode == 0, first.stdout
    first_env = _json(first)
    assert first_env["result"] == "applied"
    handoff = Path(first_env["detail"]["handoff"])
    handoff_bytes = handoff.read_bytes()
    spine_after = ws.spine.read_bytes()
    lock = ws.state_dir / ("recover-%s.lock" % ws.line)
    assert not lock.exists()

    foreign = {"pid": 999, "start": "1", "run_id": "other", "at": NOW,
               "action": "stop", "stage": "tasks"}
    raw_foreign = json.dumps(foreign) + "\n"
    lock.write_text(raw_foreign, encoding="utf-8")
    repeat = ws.recover("--apply", "--lock-wait", "0.2")
    assert repeat.returncode == 0, repeat.stdout
    renv = _json(repeat)
    assert renv["result"] == "already-applied"
    assert renv["applied"] is False
    assert renv["action"] == "stop"
    assert renv["detail"].get("prior_execution", {}).get("run_id") == "run-1"
    assert len(list(ws.state_dir.glob("handoff-*.md"))) == 1
    assert handoff.read_bytes() == handoff_bytes
    assert ws.spine.read_bytes() == spine_after
    assert lock.read_text(encoding="utf-8") == raw_foreign, (
        "the idempotent short-circuit does not acquire or touch the lock")
    lock.unlink()


def test_pending_or_failed_record_does_not_short_circuit_reentry(tmp_path):
    """C-44: pending/failed recovery records do not short-circuit re-entry;
    a stale applied-equivalent prefix in the spine is overwritten with the
    new pending -> applied sequence."""
    for prior in ("pending", "failed"):
        ws = MatrixWorkspace(tmp_path / ("reentry-%s" % prior))
        _stop_fixture(ws)
        text = ws.spine.read_text(encoding="utf-8")
        injected = text.replace(
            "<!-- loop-state:end -->",
            "spine_recovery_action: stop\n"
            "spine_recovery_result: %s\n"
            "spine_recovery_at: 2026-12-18T00:00:00Z\n"
            "spine_recovery_run_id: run-1\n"
            "spine_recovery_attempt: 2\n"
            "spine_recovery_reason: attempts-exhausted\n"
            "spine_recovery_failed_step: handoff\n"
            "<!-- loop-state:end -->" % prior,
        )
        ws.spine.write_text(injected, encoding="utf-8")
        assert ws.check_spine().returncode == 0
        proc = ws.recover("--apply", "--lock-wait", "0.2")
        assert proc.returncode == 0, proc.stdout + proc.stderr
        env = _json(proc)
        assert env["result"] == "applied", (
            "a %s record must not short-circuit re-entry" % prior)
        assert env["applied"] is True
        assert env["detail"].get("handoff")
        final = _spine_text(ws)
        assert "spine_recovery_result: applied" in final
        assert "spine_state: stalled" in final
        assert not (ws.state_dir / ("recover-%s.lock" % ws.line)).exists()
        assert ws.check_spine().returncode == 0


def test_path_out_of_stage_refusal_no_lock_or_commit(tmp_path, monkeypatch,
                                                     capsys):
    """C-28: a resume candidate outside the Stage Artifact Map yields
    refused(path-out-of-stage) exit 1 with no commit, no spine write and no
    lock residue."""
    ws = MatrixWorkspace(tmp_path / "path-out")
    _resume_fixture(ws)
    head = ws.head()
    spine_before = ws.spine.read_bytes()
    engine = _load_engine()
    monkeypatch.setattr(engine, "expand_resume_paths",
                        lambda *a, **k: (None, "path-out-of-stage"))
    argv = _recover_argv(ws, ["--apply", "--lock-wait", "0.2"])
    with pytest.raises(SystemExit) as exc:
        engine.main(argv)
    assert exc.value.code == 1
    env = json.loads(capsys.readouterr().out)
    assert env["result"] == "refused"
    assert env["reason"] == "path-out-of-stage"
    assert env["applied"] is False
    assert ws.head() == head
    assert ws.spine.read_bytes() == spine_before
    assert not (ws.state_dir / ("recover-%s.lock" % ws.line)).exists()


def test_resume_refusals_and_attempt_unknown_downgrade_no_lock_residue(tmp_path):
    """C-28/C-48: unmerged-entries / missing-context refusals leave no lock
    residue or commit; retry(attempt-unknown) re-asserted under the US4 lock
    flow."""
    # -- unmerged-entries refusal ------------------------------------------
    ws = MatrixWorkspace(tmp_path / "unmerged")
    base = ws.init_git()
    (ws.repo / "conflict.txt").write_text("base\n", encoding="utf-8")
    assert ws.git("add", "-A").returncode == 0
    assert ws.git("commit", "-q", "-m", "conflict base").returncode == 0
    branch = ws.git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    assert ws.git("checkout", "-q", "-b", "side").returncode == 0
    (ws.repo / "conflict.txt").write_text("side\n", encoding="utf-8")
    assert ws.git("add", "-A").returncode == 0
    assert ws.git("commit", "-q", "-m", "side").returncode == 0
    assert ws.git("checkout", "-q", branch).returncode == 0
    (ws.repo / "conflict.txt").write_text("main\n", encoding="utf-8")
    assert ws.git("add", "-A").returncode == 0
    assert ws.git("commit", "-q", "-m", "main").returncode == 0
    assert ws.git("merge", "side").returncode != 0
    ws.write_artifact("tasks.md")
    ws.write_status(exit_code=0, sentinel=1)
    ws.write_log(["working", "TASKS-DONE"])
    ws.write_spine(state="running", base_commit=base, attempt=1,
                   run_id="run-1")
    head = ws.head()
    proc = ws.recover("--apply", "--lock-wait", "0.2")
    assert proc.returncode == 1, proc.stdout
    env = _json(proc)
    assert env["result"] == "refused"
    assert env["reason"] == "unmerged-entries"
    assert ws.head() == head
    assert "spine_recovery_result" not in _spine_text(ws)
    assert not (ws.state_dir / ("recover-%s.lock" % ws.line)).exists()

    # -- missing-context refusal -------------------------------------------
    ws2 = MatrixWorkspace(tmp_path / "missing-context")
    base2 = ws2.init_git()
    ws2.write_artifact("tasks.md")
    ws2.write_status(exit_code=0, sentinel=0)
    ws2.write_log(["working"])
    ws2.write_spine(state="running", base_commit=base2, attempt=1,
                    run_id="run-1", salvage="accepted",
                    salvage_evidence="notes/a.md",
                    salvage_at="2026-12-18T00:00:00Z")
    head2 = ws2.head()
    proc = ws2.recover("--apply", "--lock-wait", "0.2", repo=False)
    assert proc.returncode == 1, proc.stdout
    env = _json(proc)
    assert env["result"] == "refused"
    assert env["reason"] == "missing-context"
    assert ws2.head() == head2
    assert "spine_recovery_result" not in _spine_text(ws2)
    assert not (ws2.state_dir / ("recover-%s.lock" % ws2.line)).exists()

    # -- retry(attempt-unknown) downgrade under the lock flow --------------
    ws3 = MatrixWorkspace(tmp_path / "attempt-unknown")
    base3 = ws3.init_git()
    ws3.write_artifact("tasks.md")
    ws3.write_status(exit_code=0, sentinel=1)
    ws3.write_log(["working", "TASKS-DONE"])
    ws3.write_spine(state="running", base_commit=base3, attempt=None,
                    run_id="run-1")
    head3 = ws3.head()
    proc = ws3.recover("--apply", "--lock-wait", "0.2")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    env = _json(proc)
    assert env["action"] == "retry"
    assert env["reason"] == "attempt-unknown"
    assert env["result"] == "applied"
    assert ws3.head() == head3
    spine3 = _spine_text(ws3)
    assert "spine_state: retrying" in spine3
    assert "spine_attempt: 1" in spine3
    assert "spine_recovery_action: retry" in spine3
    assert "spine_recovery_result: applied" in spine3
    assert "spine_recovery_attempt: 0" in spine3
    assert not (ws3.state_dir / ("recover-%s.lock" % ws3.line)).exists()
    assert ws3.check_spine().returncode == 0
