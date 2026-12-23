"""Unit guards for the shared state-spine layer (T004), the two 065b forms
(T006) and the check-spine validation matrix (T010) — 133-loop-state-recovery.

Red-first batches:
- T004 — shared spine layer: prefix-strip snapshot adapter, legacy schema
  tolerance, thresholds.window exposure, strict machine-segment parser core,
  atomic fence-preserving writer helper.
- T006 — US1: heartbeat-stalled (warning), lifecycle-spine-violation (evidence
  gap -> stop), I1-I8 fixed order and action-ladder insertion.
- T010 — US2: check-spine validation matrix (one fixture per violation class,
  C-03 -> C-10 rule ordering).

All tests are deterministic, use tmp_path fixtures and never touch the caller
repository's state.
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import stat
import subprocess
import sys
import time
from pathlib import Path

import pytest

pytestmark = pytest.mark.unit

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts" / "loop-state.py"

LINE = "demo-line"
NOW = int(time.time())

DEFAULT_THRESHOLDS = {
    "start-grace": 0,
    "deadline-grace": 0,
    "heartbeat-max-age": 3600,
}


def _load_engine():
    assert SCRIPT.exists(), f"engine missing: {SCRIPT}"
    spec = importlib.util.spec_from_file_location("loop_state_spine_recovery_engine", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["loop_state_spine_recovery_engine"] = module
    spec.loader.exec_module(module)
    return module


def _run(args, env=None, cwd=None, timeout=120, unset=None):
    merged = dict(os.environ)
    if env:
        merged.update(env)
    for name in unset or ():
        merged.pop(name, None)
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True, text=True, env=merged, cwd=cwd, timeout=timeout,
    )


def _dead_pid():
    proc = subprocess.Popen([sys.executable, "-c", "pass"])
    proc.wait()
    return proc.pid


class Workspace:
    """One line's evidence tree plus a git repo to derive commits."""

    def __init__(self, root: Path):
        self.root = Path(root)
        self.line = LINE
        self.stage = "tasks"
        self.state_dir = self.root / "state" / LINE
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
        self.env = {
            "SPECIFY_LINE_REGISTRY_DIR": str(self.registry_dir),
            "SPECIFY_LINE_RUNTIME_DIR": str(self.state_dir),
            "HOME": str(self.home),
            "XDG_STATE_HOME": str(self.root / "xdg"),
        }

    # -- file names -------------------------------------------------------
    def path(self, kind, stage=None):
        stage = stage or self.stage
        names = {
            "pid": "pid-%s-%s" % (self.line, stage),
            "status": "status-%s-%s" % (self.line, stage),
            "log": "log-%s-%s.log" % (self.line, stage),
            "heartbeat": "heartbeat-%s-%s.log" % (self.line, stage),
            "watchbeat": "watchbeat-%s-%s" % (self.line, stage),
        }
        return self.state_dir / names[kind]

    # -- spine ------------------------------------------------------------
    def write_spine(self, *, state="running", started_at=NOW - 100,
                    deadline=NOW + 3600, base_commit="abc1234", attempt=1,
                    retry_limit=2, run_id=None, last_verdict=None,
                    salvage=None, salvage_evidence=None, salvage_at=None,
                    prefix=""):
        """Write a fenced v1 spine. `prefix="spine_"` emits the fully prefixed
        form; the default keeps the 065a mixed fixture shape."""
        def k(name):
            return prefix + name
        lines = [
            "# Loop State Spine — %s" % self.line,
            "",
            "<!-- loop-state:begin -->",
            "spine_schema: v1",
            "spine_state: %s" % state,
        ]
        if started_at is not None:
            lines.append("%s: %d" % (k("stage_started_at"), started_at))
        if deadline is not None:
            lines.append("%s: %d" % (k("stage_deadline_epoch"), deadline))
        if base_commit is not None:
            lines.append("%s: %s" % (k("stage_base_commit"), base_commit))
        if attempt is not None:
            lines.append("%s: %d" % (k("attempt"), attempt))
        if retry_limit is not None:
            lines.append("%s: %d" % (k("retry_limit"), retry_limit))
        if run_id is not None:
            lines.append("%s: %s" % (k("run_id"), run_id))
        if last_verdict is not None:
            lines.append("%s: %s" % (k("last_verdict"), last_verdict))
        if salvage is not None:
            lines.append("%s: %s" % (k("salvage"), salvage))
        if salvage_evidence is not None:
            lines.append("%s: %s" % (k("salvage_evidence"), salvage_evidence))
        if salvage_at is not None:
            lines.append("%s: %s" % (k("salvage_at"), salvage_at))
        lines += ["<!-- loop-state:end -->", ""]
        self.spine.write_text("\n".join(lines), encoding="utf-8")

    def write_legacy_spine(self, state="running"):
        self.spine.write_text(
            "# Loop State Spine — %s\n\nstate: %s\n" % (self.line, state),
            encoding="utf-8",
        )

    def write_raw_spine(self, text):
        self.spine.write_text(text, encoding="utf-8")

    # -- registry ---------------------------------------------------------
    def write_registry(self, *, stage=None, run_id="run-1", state="active",
                       spine_path=None, status_path=None):
        entry = {
            "schema_version": 1,
            "line_id": self.line,
            "run_id": run_id,
            "state": state,
            "project_dir": str(self.repo),
            "repo_root": str(self.repo),
            "driver_session": "pid:1",
            "cli": "qodercli",
            "updated_at": "2026-10-21T10:00:00Z",
            "spine_path": str(spine_path or self.spine),
            "status_path": str(status_path or self.path("status")),
        }
        if stage:
            entry["stage"] = stage
        (self.registry_dir / ("%s.json" % self.line)).write_text(
            json.dumps(entry), encoding="utf-8")

    # -- four-piece + watchbeat ------------------------------------------
    def write_pid(self, *, pid=None, start="424242", run=None, at=None,
                  line=True, stage=None):
        tokens = [
            "pid=%d" % (os.getpid() if pid is None else pid),
            "start=%s" % start,
            "at=%d" % (NOW if at is None else at),
        ]
        if line:
            tokens.append("line=%s" % self.line)
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % (stage or self.stage), "event=pid"]
        p = self.path("pid", stage)
        p.write_text(" ".join(tokens) + "\n", encoding="utf-8")
        return p

    def write_status(self, *, exit_code=0, sentinel=1, run=None, at=None,
                     line=True, stage=None):
        tokens = [
            "exit=%s" % exit_code,
            "at=%d" % (NOW if at is None else at),
            "sentinel=%s" % sentinel,
        ]
        if line:
            tokens.append("line=%s" % self.line)
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % (stage or self.stage), "event=status"]
        p = self.path("status", stage)
        p.write_text(" ".join(tokens) + "\n", encoding="utf-8")
        return p

    def write_log(self, lines, stage=None):
        p = self.path("log", stage)
        body = lines if isinstance(lines, str) else "\n".join(lines)
        p.write_text(body + "\n", encoding="utf-8")
        return p

    def write_heartbeat(self, *, at=None, run=None, line=True, stage=None,
                        mtime=None):
        tokens = ["at=%d" % (NOW if at is None else at)]
        if line:
            tokens.append("line=%s" % self.line)
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % (stage or self.stage), "event=heartbeat"]
        p = self.path("heartbeat", stage)
        p.write_text(" ".join(tokens) + "\n", encoding="utf-8")
        if mtime is not None:
            os.utime(p, (mtime, mtime))
        return p

    def write_watchbeat(self, *, at=None, window=300, run="run-1",
                        event="watch-window", stage=None, line=True):
        tokens = []
        if run is not None:
            tokens.append("run=%s" % run)
        if line:
            tokens.append("line=%s" % self.line)
        tokens.append("stage=%s" % (stage or self.stage))
        if window is not None:
            tokens.append("window=%d" % window)
        tokens.append("at=%d" % (NOW if at is None else at))
        tokens.append("event=%s" % event)
        p = self.path("watchbeat", stage)
        p.write_text(" ".join(tokens) + "\n", encoding="utf-8")
        return p

    # -- artifacts + git ---------------------------------------------------
    def write_artifact(self, name, text="content\n"):
        p = self.spec_dir / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return p

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=str(self.repo),
                              capture_output=True, text=True)

    def git_commit(self, message):
        self.git("add", "-A")
        done = self.git("commit", "-q", "--allow-empty", "-m", message)
        assert done.returncode == 0, done.stderr
        return self.git("rev-parse", "HEAD").stdout.strip()

    def git_base(self):
        if not (self.repo / ".git").exists():
            for args in (("init", "-q"),
                         ("config", "user.email", "test@example.com"),
                         ("config", "user.name", "Test"),
                         ("config", "commit.gpgsign", "false")):
                done = self.git(*args)
                assert done.returncode == 0, done.stderr
        return self.git_commit("base")


def _snapshot(ws, *extra, stage="tasks", spine=True, state_dir=True,
              spec_dir=True, repo=True, watch=None, thresholds=None, unset=None):
    th = dict(DEFAULT_THRESHOLDS)
    if thresholds:
        th.update(thresholds)
    args = ["--action", "snapshot", "--line-id", ws.line]
    if state_dir:
        args += ["--state-dir", str(ws.state_dir)]
    if spec_dir:
        args += ["--spec-dir", str(ws.spec_dir)]
    if repo:
        args += ["--repo", str(ws.repo)]
    if spine:
        args += ["--spine", str(ws.spine)]
    args += ["--watch-script", str(watch or ws.no_watch)]
    for flag, key in (("--start-grace", "start-grace"),
                      ("--deadline-grace", "deadline-grace"),
                      ("--heartbeat-max-age", "heartbeat-max-age")):
        if th.get(key) is not None:
            args += [flag, str(th[key])]
    if stage is not None:
        args += ["--stage", stage]
    args += [str(x) for x in extra]
    return _run(args, env=ws.env, unset=unset)


def _snap_json(ws, *extra, **kwargs):
    proc = _snapshot(ws, *extra, **kwargs)
    assert proc.returncode == 0, (
        "snapshot exit %d\nstderr: %s\nstdout: %s"
        % (proc.returncode, proc.stderr, proc.stdout)
    )
    return json.loads(proc.stdout)


def _forms(envelope):
    return [item["form"] for item in envelope["interruptions"]]


def _find(env, form):
    return [i for i in env["interruptions"] if i["form"] == form]


# ---------------------------------------------------------------------------
# T004 — shared state-spine layer (C-16, FR-002/FR-013/FR-016)
# ---------------------------------------------------------------------------

def test_spine_prefix_strip_with_fallback_and_priority(tmp_path):
    """C-16: prefixed `spine_*` fence keys strip into snapshot fields;
    unprefixed legacy keys remain a fallback; the prefixed key wins when both
    forms coexist."""
    ws = Workspace(tmp_path)
    ws.write_spine(
        state="running", started_at=NOW - 500, deadline=NOW + 500,
        base_commit="prefixed-sha", attempt=4, retry_limit=7,
        run_id="run-prefixed", last_verdict="RUNNING", prefix="spine_",
    )
    env = _snap_json(ws)
    fields = env["spine"]["fields"]
    assert env["spine"]["schema"] == "v1"
    assert fields["stage_started_at"] == NOW - 500
    assert fields["stage_deadline_epoch"] == NOW + 500
    assert fields["stage_base_commit"] == "prefixed-sha"
    assert fields["attempt"] == 4
    assert fields["retry_limit"] == 7
    assert fields["run_id"] == "run-prefixed"
    assert fields["last_verdict"] == "RUNNING"

    # Both the prefixed key and the unprefixed key in the same fence: prefix wins.
    ws.write_raw_spine(
        "# Loop State Spine — demo-line\n\n"
        "<!-- loop-state:begin -->\n"
        "spine_schema: v1\n"
        "spine_state: running\n"
        "spine_attempt: 4\n"
        "attempt: 2\n"
        "spine_stage_base_commit: prefixed-sha\n"
        "stage_base_commit: legacy-sha\n"
        "<!-- loop-state:end -->\n"
    )
    env = _snap_json(ws)
    fields = env["spine"]["fields"]
    assert fields["attempt"] == 4, "prefixed spine_attempt must win over attempt"
    assert fields["stage_base_commit"] == "prefixed-sha"

    # Unprefixed legacy keys inside the fence still work (fallback).
    ws.write_spine(state="running", started_at=NOW - 100,
                   base_commit="legacy-sha", attempt=2, retry_limit=5)
    env = _snap_json(ws)
    fields = env["spine"]["fields"]
    assert fields["attempt"] == 2
    assert fields["retry_limit"] == 5
    assert fields["stage_base_commit"] == "legacy-sha"


def test_legacy_spine_without_fence_still_evaluates(tmp_path):
    """C-16: a fence-less legacy spine still evaluates with schema=legacy and
    is never rewritten (no migration)."""
    ws = Workspace(tmp_path)
    ws.write_legacy_spine(state="running")
    ws.write_heartbeat()
    before = ws.spine.read_bytes()

    env = _snap_json(ws)

    assert env["spine"]["schema"] == "legacy"
    assert env["spine"]["status"] == "present"
    assert env["spine"]["state"] == "running"
    assert env["loop_state"] == "RUNNING"
    assert ws.spine.read_bytes() == before, "snapshot must not rewrite a legacy spine"


def test_thresholds_window_exposed_from_watcher_help(tmp_path):
    """C-16/C-57: thresholds.window comes from watch-target.sh --help Defaults
    (no second constant in the engine)."""
    ws = Workspace(tmp_path)
    ws.write_spine(state="running", started_at=None)
    for window_value in (997, 1234):
        script = tmp_path / ("watch-help-%d.sh" % window_value)
        script.write_text(
            "#!/usr/bin/env bash\n"
            "if [ \"$1\" = \"--help\" ]; then\n"
            "  echo 'Defaults: window=%ds, interval=3s, start-grace=30s, "
            "deadline-grace=120s, heartbeat-max-age=120s'\n"
            "  exit 0\n"
            "fi\n"
            "exit 0\n" % window_value,
            encoding="utf-8",
        )
        proc = _run(
            ["--action", "snapshot", "--line-id", ws.line,
             "--state-dir", str(ws.state_dir), "--spec-dir", str(ws.spec_dir),
             "--repo", str(ws.repo), "--spine", str(ws.spine),
             "--watch-script", str(script)],
            env=ws.env,
        )
        assert proc.returncode == 0, proc.stderr
        env = json.loads(proc.stdout)
        assert env["thresholds"]["window"] == window_value, (
            "thresholds.window must be the value printed by watcher --help"
        )
        assert env["thresholds"]["start_grace"] == 30
        assert isinstance(env["thresholds"]["window"], int)


def test_strict_parser_core_rejects_line_rule_violations():
    """C-03/C-04 core: malformed line, duplicate key (recorded once), empty
    value, bare `state:` and non-spine keys are distinct violations."""
    engine = _load_engine()
    parse = engine.parse_machine_segment_strict

    legal = (
        "<!-- loop-state:begin -->\n"
        "spine_schema: v1\n"
        "spine_state: running\n"
        "spine_note: kept\n"
        "<!-- loop-state:end -->\n"
    )
    parsed = parse(legal)
    assert parsed["violations"] == []
    keys = [entry["key"] for entry in parsed["entries"]]
    assert keys == ["spine_schema", "spine_state", "spine_note"]
    assert parsed["entries"][2]["value"] == "kept"

    def codes(text):
        return [(v["code"], v["field"]) for v in parse(text)["violations"]]

    assert codes(
        "<!-- loop-state:begin -->\nspine_schema v1\n<!-- loop-state:end -->\n"
    ) == [("malformed-line", None)]

    # duplicate key recorded exactly once even when repeated more than twice
    dup = (
        "<!-- loop-state:begin -->\n"
        "spine_schema: v1\nspine_state: running\n"
        "spine_note: a\nspine_note: b\nspine_note: c\n"
        "<!-- loop-state:end -->\n"
    )
    assert codes(dup) == [("duplicate-key", "spine_note")]

    assert codes(
        "<!-- loop-state:begin -->\nspine_schema: v1\nspine_state: running\n"
        "spine_note:\n<!-- loop-state:end -->\n"
    ) == [("empty-value", "spine_note")]

    assert codes(
        "<!-- loop-state:begin -->\nspine_schema: v1\nspine_state: running\n"
        "state: running\n<!-- loop-state:end -->\n"
    ) == [("bare-state-key", "state")]

    assert codes(
        "<!-- loop-state:begin -->\nspine_schema: v1\nspine_state: running\n"
        "attempt: 1\n<!-- loop-state:end -->\n"
    ) == [("non-spine-key", "attempt")]


def test_atomic_fence_preserving_writer_helper(tmp_path, monkeypatch):
    """C-38/FR-013: the writer keeps prose outside the fence byte-identical,
    preserves unknown spine_* keys, strips a conflicting
    spine_last_verdict: DONE when setting retrying/stalled, appends a fenced
    segment carrying spine_schema: v1 when the fence is missing, and replaces
    atomically via temp file + os.replace in the same directory."""
    engine = _load_engine()
    ws = Workspace(tmp_path)

    text = (
        "# Loop State Spine — demo-line\n\n"
        "prose before the fence — keep byte-identical\n"
        "<!-- loop-state:begin -->\n"
        "spine_schema: v1\n"
        "spine_state: running\n"
        "spine_last_verdict: DONE\n"
        "spine_custom_unknown: keep-me\n"
        "<!-- loop-state:end -->\n"
        "prose after the fence — keep byte-identical\n"
    )
    ws.write_raw_spine(text)
    prefix = text[:text.index("<!-- loop-state:begin -->") + len("<!-- loop-state:begin -->")]
    suffix = text[text.index("<!-- loop-state:end -->"):]

    real_replace = os.replace
    replace_calls = []

    def recording_replace(src, dst):
        replace_calls.append((str(src), str(dst)))
        return real_replace(src, dst)

    monkeypatch.setattr(engine.os, "replace", recording_replace)

    updated = engine.write_spine_fields(
        ws.spine, {"spine_state": "retrying", "spine_attempt": 2}
    )
    on_disk = ws.spine.read_text(encoding="utf-8")
    assert updated == on_disk
    assert on_disk.startswith(prefix), "prose before the fence must stay byte-identical"
    assert on_disk.endswith(suffix), "prose after the fence must stay byte-identical"
    assert "spine_last_verdict: DONE" not in on_disk, (
        "setting retrying must strip a conflicting spine_last_verdict: DONE line"
    )
    assert "spine_custom_unknown: keep-me" in on_disk, "unknown spine_* keys are preserved"
    assert "spine_state: retrying" in on_disk
    assert "spine_attempt: 2" in on_disk

    assert replace_calls, "the writer must use os.replace for an atomic swap"
    src, dst = replace_calls[-1]
    assert Path(dst) == ws.spine
    assert Path(src).parent == ws.spine.parent, "temp file must live in the same directory"
    leftovers = [p.name for p in ws.spine.parent.iterdir()
                 if p.name not in {"spine.md"}]
    assert leftovers == [], f"no temp residue may remain: {leftovers}"

    # Missing fence: append a fenced segment with spine_schema: v1; original
    # prose remains a byte-identical prefix.
    legacy = "# Loop State Spine — demo-line\n\nplain legacy prose\n"
    ws.write_raw_spine(legacy)
    appended = engine.write_spine_fields(
        ws.spine, {"spine_state": "stalled", "spine_stall_reason": "test"}
    )
    assert appended.startswith(legacy), "prose must be preserved when appending a fence"
    assert "<!-- loop-state:begin -->" in appended
    assert "<!-- loop-state:end -->" in appended
    assert "spine_schema: v1" in appended
    assert "spine_state: stalled" in appended
    assert "spine_stall_reason: test" in appended
    assert ws.spine.read_text(encoding="utf-8") == appended


# ---------------------------------------------------------------------------
# T006 — US1: two remaining interruption forms, I1-I8 order, ladder (C-49..C-52)
# ---------------------------------------------------------------------------

def _live_pid():
    engine = _load_engine()
    pid = os.getpid()
    token = engine.process_start_token(pid)
    return pid, (str(token) if token else "424242")


def test_heartbeat_stalled_warning_and_inverse_samples(tmp_path):
    """C-50: pid present + heartbeat fresh is False + no exit record ->
    heartbeat-stalled (detector 065b, pid/heartbeat evidence); loop_state stays
    RUNNING (never STALLED/TIMEOUT) and the 065a ladder keeps `watch` for a
    live process. Inverse samples do not fire."""
    ws = Workspace(tmp_path)
    pid, start = _live_pid()
    ws.write_spine(state="running", started_at=NOW - 10000,
                   deadline=NOW + 3600, run_id="run-1")
    ws.write_pid(pid=pid, start=start)
    ws.write_heartbeat(mtime=NOW - 7200)  # stale age > heartbeat-max-age 3600

    env = _snap_json(ws)
    entries = _find(env, "heartbeat-stalled")
    assert entries, "pid present + stale heartbeat + no exit record must fire"
    entry = entries[0]
    assert entry["detector"] == "065b"
    assert isinstance(entry["detail"], str) and entry["detail"]
    signals = [item.get("signal") for item in entry["evidence"]]
    assert "pid" in signals and "heartbeat" in signals, entry["evidence"]
    assert env["loop_state"] == "RUNNING", "heartbeat-stalled must not change loop_state"
    assert env["loop_state"] not in ("STALLED", "TIMEOUT")
    assert env["recovery_action"] == "watch", (
        "a live process with heartbeat-stalled still falls to the watch row"
    )

    # Inverse 1: fresh heartbeat
    ws.write_heartbeat()
    env = _snap_json(ws)
    assert _find(env, "heartbeat-stalled") == [], "fresh heartbeat must not fire"
    assert env["loop_state"] == "RUNNING"

    # Inverse 2: no pid record
    ws.write_pid(pid=pid, start=start)
    ws.write_heartbeat(mtime=NOW - 7200)
    ws.path("pid").unlink()
    env = _snap_json(ws)
    assert _find(env, "heartbeat-stalled") == [], "no pid record must not fire"

    # Inverse 3: exit record present
    ws.write_pid(pid=pid, start=start)
    ws.write_heartbeat(mtime=NOW - 7200)
    ws.write_status(exit_code=0, sentinel=0)
    env = _snap_json(ws)
    assert _find(env, "heartbeat-stalled") == [], "an exit record must not fire"

    # Inverse 4: unknown threshold (fresh=null) must not fire
    ws.path("status").unlink()
    proc = _snapshot(ws, thresholds={"heartbeat-max-age": None})
    assert proc.returncode == 0, proc.stderr
    env = json.loads(proc.stdout)
    assert env["evidence"]["heartbeat"]["fresh"] is None
    assert _find(env, "heartbeat-stalled") == [], (
        "an unknown heartbeat threshold must not fire heartbeat-stalled"
    )


def test_lifecycle_spine_violation_and_exclusions(tmp_path):
    """C-51: spine_state=running + no live pid/fresh heartbeat + no fresh
    watchbeat + (no terminal evidence or spine_last_verdict != RUNNING) ->
    lifecycle-spine-violation (detector 065b) suggesting stalled /
    reentry-required; any live evidence excludes; pid_dead is NOT excluded."""
    # Positive: no terminal evidence at all
    ws = Workspace(tmp_path)
    ws.write_spine(state="running", started_at=NOW - 100,
                   deadline=NOW + 3600, run_id="run-1")
    env = _snap_json(ws)
    entries = _find(env, "lifecycle-spine-violation")
    assert entries, "running spine with no live evidence must report the violation"
    entry = entries[0]
    assert entry["detector"] == "065b"
    detail = entry["detail"].lower()
    assert "stalled" in detail or "reentry-required" in detail, entry["detail"]
    signals = [item.get("signal") for item in entry["evidence"]]
    assert "spine" in signals, entry["evidence"]
    assert "watchbeat" in signals and "pid" in signals, entry["evidence"]
    assert env["recovery_action"] == "stop"
    assert env["recovery_reason"] == "lifecycle-spine-violation"

    # Positive: terminal evidence exists, but recorded last_verdict contradicts running
    ws2 = Workspace(tmp_path / "contradiction")
    ws2.write_spine(state="running", started_at=NOW - 100,
                    deadline=NOW + 3600, run_id="run-1", last_verdict="FAILED")
    ws2.write_status(exit_code=0, sentinel=0)
    env = _snap_json(ws2)
    assert _find(env, "lifecycle-spine-violation"), (
        "a recorded verdict != RUNNING contradicts spine_state=running"
    )
    assert env["recovery_action"] == "stop"
    assert env["recovery_reason"] == "lifecycle-spine-violation"

    # Exclusion: pid alive
    ws3 = Workspace(tmp_path / "alive")
    pid, start = _live_pid()
    ws3.write_spine(state="running", started_at=NOW - 100,
                    deadline=NOW + 3600, run_id="run-1")
    ws3.write_pid(pid=pid, start=start)
    env = _snap_json(ws3)
    assert _find(env, "lifecycle-spine-violation") == [], "pid alive excludes the form"

    # Exclusion: fresh heartbeat
    ws4 = Workspace(tmp_path / "fresh-heartbeat")
    ws4.write_spine(state="running", started_at=NOW - 100,
                    deadline=NOW + 3600, run_id="run-1")
    ws4.write_heartbeat()
    env = _snap_json(ws4)
    assert _find(env, "lifecycle-spine-violation") == [], "fresh heartbeat excludes the form"

    # Exclusion: fresh watchbeat (driver presence condition, not liveness evidence)
    ws5 = Workspace(tmp_path / "fresh-watchbeat")
    ws5.write_spine(state="running", started_at=NOW - 100,
                    deadline=NOW + 3600, run_id="run-1")
    ws5.write_watchbeat(at=int(time.time()), window=300, run="run-1")
    env = _snap_json(ws5)
    assert _find(env, "lifecycle-spine-violation") == [], (
        "a fresh watchbeat is the driver-presence condition and excludes the form"
    )

    # Negative: terminal evidence present without a contradicting verdict
    ws6 = Workspace(tmp_path / "terminal-no-contradiction")
    ws6.write_spine(state="running", started_at=NOW - 100,
                    deadline=NOW + 3600, run_id="run-1")
    ws6.write_status(exit_code=0, sentinel=0)
    env = _snap_json(ws6)
    assert _find(env, "lifecycle-spine-violation") == [], (
        "terminal evidence without a contradicting last_verdict must not fire"
    )

    # pid_dead is NOT excluded: a dead process without terminal evidence still violates
    ws7 = Workspace(tmp_path / "pid-dead")
    ws7.write_spine(state="running", started_at=NOW - 100,
                    deadline=NOW + 3600, run_id="run-1")
    ws7.write_pid(pid=_dead_pid())
    env = _snap_json(ws7)
    assert _find(env, "lifecycle-spine-violation"), (
        "pid_dead is not an exclusion (unlike ah 089)"
    )
    assert env["loop_state"] == "DEAD"
    assert env["recovery_action"] == "stop"
    assert env["recovery_reason"] == "lifecycle-spine-violation"


def test_interruption_order_i1_i8_and_ladder_insertion(tmp_path):
    """C-49/C-52: closed eight-form vocabulary with FORMS_065A kept and
    FORMS_065B added; all matching forms are listed in I1-I8 order; the
    lifecycle stop row lands after watch and before DONE/verify; heartbeat-
    stalled adds no ladder row."""
    engine = _load_engine()
    assert engine.FORMS_065A == [
        "unwatched", "dead-no-exit-record", "deadline-overrun-live",
        "artifacts-without-completion", "stale-signal", "remote-unreachable",
    ]
    assert engine.FORMS_065B == ["heartbeat-stalled", "lifecycle-spine-violation"]
    assert engine.INTERRUPTION_FORMS == [
        "unwatched", "dead-no-exit-record", "deadline-overrun-live",
        "heartbeat-stalled", "artifacts-without-completion", "stale-signal",
        "lifecycle-spine-violation", "remote-unreachable",
    ]

    # Multi-form fixture: dead pid (I2), stale heartbeat (I4), complete
    # artifacts without sentinel (I5), stale status signal (I6) and the
    # lifecycle violation (I7) all co-fire and must be listed in I1-I8 order.
    ws = Workspace(tmp_path)
    ws.write_spine(state="running", started_at=NOW - 10000,
                   deadline=NOW + 3600, run_id="run-1")
    ws.write_pid(pid=_dead_pid())
    ws.write_heartbeat(mtime=NOW - 7200)
    ws.write_status(exit_code=0, sentinel=1, run="run-other")
    ws.write_artifact("tasks.md")
    env = _snap_json(ws)
    forms = _forms(env)
    assert forms == [
        "dead-no-exit-record",
        "heartbeat-stalled",
        "artifacts-without-completion",
        "stale-signal",
        "lifecycle-spine-violation",
    ], forms
    assert forms == [f for f in engine.INTERRUPTION_FORMS if f in forms], (
        "emitted forms must follow the fixed I1-I8 order"
    )
    assert env["recovery_action"] == "stop", (
        "the full form set is adjudicated once; lifecycle-spine-violation wins"
    )
    assert env["recovery_reason"] == "lifecycle-spine-violation"

    # Live-process heartbeat-stalled stays on the watch row (no new ladder row).
    ws2 = Workspace(tmp_path / "live-heartbeat")
    pid, start = _live_pid()
    ws2.write_spine(state="running", started_at=NOW - 10000,
                    deadline=NOW + 3600, run_id="run-1")
    ws2.write_pid(pid=pid, start=start)
    ws2.write_heartbeat(mtime=NOW - 7200)
    env = _snap_json(ws2)
    assert "heartbeat-stalled" in _forms(env)
    assert "unwatched" in _forms(env)
    assert env["loop_state"] == "RUNNING"
    assert env["recovery_action"] == "watch"
    assert env["recovery_reason"] == "unwatched"
    assert _find(env, "lifecycle-spine-violation") == []

    # Ladder insertion: lifecycle stop sits after the watch row and BEFORE the
    # DONE/verify rows. A DONE spine with recorded last_verdict=DONE and no
    # live evidence would otherwise `verify`; the violation turns it into stop.
    ws3 = Workspace(tmp_path / "done-contradiction")
    base = ws3.git_base()
    ws3.write_artifact("tasks.md")
    ws3.git_commit("tasks: complete")
    ws3.write_spine(state="running", started_at=NOW - 100,
                    deadline=NOW + 3600, base_commit=base, attempt=1,
                    run_id="run-1", last_verdict="DONE")
    ws3.write_status(exit_code=0, sentinel=1)
    ws3.write_log(["TASKS-DONE"])
    env = _snap_json(ws3)
    assert env["loop_state"] == "DONE"
    assert "lifecycle-spine-violation" in _forms(env)
    assert env["recovery_action"] == "stop", (
        "lifecycle-spine-violation must be adjudicated before DONE/verify"
    )
    assert env["recovery_reason"] == "lifecycle-spine-violation"


# ---------------------------------------------------------------------------
# T010 — US2: check-spine validation matrix (C-03..C-10, FR-002/FR-003)
# ---------------------------------------------------------------------------

RUNNING_LINES = [
    "spine_schema: v1",
    "spine_state: running",
    "spine_stage: tasks",
    "spine_attempt: 1",
    "spine_pid_path: /state/pid",
    "spine_status_path: /state/status",
    "spine_log_path: /state/log",
    "spine_heartbeat_path: /state/hb",
    "spine_stage_deadline_epoch: 1790005400",
    "spine_last_verdict: RUNNING",
]
RETRYING_LINES = [
    "spine_schema: v1",
    "spine_state: retrying",
    "spine_stage: tasks",
    "spine_attempt: 1",
    "spine_retry_reason: timeout",
]
STALLED_LINES = [
    "spine_schema: v1",
    "spine_state: stalled",
    "spine_stage: tasks",
    "spine_attempt: 1",
    "spine_stall_reason: manual-stop",
    "spine_evidence: notes/a.md",
]
REENTRY_LINES = [
    "spine_schema: v1",
    "spine_state: reentry-required",
    "spine_stage: tasks",
    "spine_attempt: 1",
    "spine_last_verdict: INCOMPLETE",
    "spine_evidence: notes/a.md",
]
DONE_LINES = [
    "spine_schema: v1",
    "spine_state: done",
    "spine_stage: tasks",
    "spine_attempt: 1",
    "spine_last_verdict: DONE",
]


def _seg(lines):
    return "<!-- loop-state:begin -->\n" + "\n".join(lines) + "\n<!-- loop-state:end -->\n"


def _replace_line(lines, key, new_line):
    out = []
    for line in lines:
        name = line.split(":", 1)[0].strip()
        out.append(new_line if name == key else line)
    return out


def _drop_line(lines, key):
    return [line for line in lines if line.split(":", 1)[0].strip() != key]


def _validate(text):
    engine = _load_engine()
    fields, violations = engine.validate_spine_text(text)
    for violation in violations:
        assert set(violation) == {"code", "field", "detail"}, violation
        assert isinstance(violation["detail"], str) and violation["detail"]
    return fields, [(v["code"], v["field"]) for v in violations]


def test_check_spine_legal_segments_pass_with_zero_violations():
    """C-05..C-09: legal segments for each of the five states pass with zero
    violations; unknown spine_* keys are retained without violations."""
    for label, lines in (
        ("running", RUNNING_LINES),
        ("retrying", RETRYING_LINES),
        ("stalled", STALLED_LINES),
        ("reentry-required", REENTRY_LINES),
        ("done", DONE_LINES),
    ):
        _, codes = _validate(_seg(lines))
        assert codes == [], f"legal {label} segment must pass: {codes}"

    salvage_ok = RUNNING_LINES + [
        "spine_salvage: accepted",
        "spine_salvage_evidence: notes/salvage.md",
        "spine_salvage_at: 2026-12-18T00:00:00Z",
    ]
    assert _validate(_seg(salvage_ok))[1] == []

    fields, codes = _validate(_seg(RUNNING_LINES + ["spine_custom_unknown: keep-me"]))
    assert codes == []
    assert fields.get("custom_unknown") == "keep-me"


def test_check_spine_matrix_fence_and_line_violations():
    """C-03/C-04/C-05: missing fence, malformed fence order (no crash), schema
    unsupported, malformed line, duplicate key, bare state, non-spine key and
    empty value each produce a distinguishable violation."""
    assert _validate("plain legacy text\n")[1] == [
        ("machine-segment-missing", "spine_schema")]
    malformed = (
        "<!-- loop-state:end -->\n"
        "spine_schema: v1\n"
        "<!-- loop-state:begin -->\n"
    )
    assert _validate(malformed)[1] == [("malformed-fence", "spine_schema")]
    assert _validate(_seg(_replace_line(
        RUNNING_LINES, "spine_schema", "spine_schema: v2")))[1] == [
        ("schema-unsupported", "spine_schema")]
    assert _validate(_seg(RUNNING_LINES + ["oops"]))[1] == [
        ("malformed-line", None)]
    assert _validate(_seg(
        RUNNING_LINES + ["spine_note: a", "spine_note: b"]))[1] == [
        ("duplicate-key", "spine_note")]
    assert _validate(_seg(RUNNING_LINES + ["state: running"]))[1] == [
        ("bare-state-key", "state")]
    assert _validate(_seg(RUNNING_LINES + ["foo: bar"]))[1] == [
        ("non-spine-key", "foo")]
    assert _validate(_seg(RUNNING_LINES + ["spine_note:"]))[1] == [
        ("empty-value", "spine_note")]


def test_check_spine_matrix_state_and_type_violations():
    """C-05/C-06: state/stage enums and the type rules (attempt, epochs,
    verdict, evidence) each produce a distinguishable violation."""
    assert _validate(_seg(_drop_line(RUNNING_LINES, "spine_state")))[1] == [
        ("state-missing", "spine_state")]
    assert _validate(_seg(_replace_line(
        RUNNING_LINES, "spine_state", "spine_state: bogus")))[1] == [
        ("invalid-state", "spine_state")]
    assert _validate(_seg(_replace_line(
        RUNNING_LINES, "spine_stage", "spine_stage: nope")))[1] == [
        ("invalid-stage", "spine_stage")]
    assert _validate(_seg(_replace_line(
        RUNNING_LINES, "spine_attempt", "spine_attempt: abc")))[1] == [
        ("invalid-integer", "spine_attempt")]
    assert _validate(_seg(_replace_line(
        RUNNING_LINES, "spine_attempt", "spine_attempt: -2")))[1] == [
        ("negative-attempt", "spine_attempt")]
    assert _validate(_seg(_replace_line(
        RUNNING_LINES, "spine_stage_deadline_epoch",
        "spine_stage_deadline_epoch: abc")))[1] == [
        ("invalid-epoch", "spine_stage_deadline_epoch")]
    assert _validate(_seg(
        RUNNING_LINES + ["spine_stage_started_at: 0"]))[1] == [
        ("invalid-epoch", "spine_stage_started_at")]
    assert _validate(_seg(_replace_line(
        REENTRY_LINES, "spine_last_verdict",
        "spine_last_verdict: MAYBE")))[1] == [
        ("invalid-verdict", "spine_last_verdict")]
    assert _validate(_seg(_replace_line(
        REENTRY_LINES, "spine_evidence",
        "spine_evidence: notes/a.md, ,notes/b.md")))[1] == [
        ("invalid-evidence", "spine_evidence")]


def test_check_spine_matrix_required_state_salvage_conflict():
    """C-07/C-08/C-09: per-state required fields, retrying attempt rules,
    salvage consistency and verdict/state conflicts."""
    assert _validate(_seg(_drop_line(RUNNING_LINES, "spine_pid_path")))[1] == [
        ("missing-required-field", "spine_pid_path")]
    assert _validate(_seg(_drop_line(DONE_LINES, "spine_stage")))[1] == [
        ("missing-required-field", "spine_stage")]
    assert _validate(_seg(_replace_line(
        RETRYING_LINES, "spine_attempt", "spine_attempt: 0")))[1] == [
        ("invalid-attempt", "spine_attempt")]
    assert _validate(_seg(_drop_line(RETRYING_LINES, "spine_retry_reason")))[1] == [
        ("missing-required-field", "spine_retry_reason")]
    assert _validate(_seg(_drop_line(RETRYING_LINES, "spine_attempt")))[1] == [
        ("missing-required-field", "spine_attempt")]
    assert _validate(_seg(RUNNING_LINES + ["spine_salvage: accepted"]))[1] == [
        ("incomplete-salvage", "spine_salvage")]
    assert _validate(_seg(
        RUNNING_LINES + ["spine_salvage_evidence: notes/x.md"]))[1] == [
        ("unexpected-salvage-fields", "spine_salvage")]
    assert _validate(_seg(RUNNING_LINES + [
        "spine_salvage: none",
        "spine_salvage_at: 2026-12-18T00:00:00Z",
    ]))[1] == [("unexpected-salvage-fields", "spine_salvage")]
    assert _validate(_seg(_replace_line(
        DONE_LINES, "spine_last_verdict",
        "spine_last_verdict: FAILED")))[1] == [
        ("verdict-state-conflict", "spine_last_verdict")]
    assert _validate(_seg(
        STALLED_LINES + ["spine_last_verdict: DONE"]))[1] == [
        ("verdict-state-conflict", "spine_last_verdict")]


def test_check_spine_matrix_violation_rule_order():
    """C-11: violations follow the C-03 -> C-10 rule order."""
    bad = _seg([
        "spine_schema: v2",
        "spine_state: running",
        "spine_stage: tasks",
        "spine_attempt: abc",
        "spine_pid_path: /state/pid",
        "spine_status_path: /state/status",
        "spine_log_path: /state/log",
        "spine_stage_deadline_epoch: abc",
        "spine_last_verdict: DONE",
        "foo: bar",
        "spine_note:",
        "spine_salvage_evidence: notes/x.md",
    ])
    _, codes = _validate(bad)
    assert codes == [
        ("non-spine-key", "foo"),
        ("empty-value", "spine_note"),
        ("schema-unsupported", "spine_schema"),
        ("invalid-integer", "spine_attempt"),
        ("invalid-epoch", "spine_stage_deadline_epoch"),
        ("missing-required-field", "spine_heartbeat_path"),
        ("unexpected-salvage-fields", "spine_salvage"),
        ("verdict-state-conflict", "spine_last_verdict"),
    ], codes



# ---------------------------------------------------------------------------
# T027 — US4 pure helpers: isolation naming, lock holder/release, recovery
# record prose byte preservation, stale-unisolated + closed reason vocabulary
# ---------------------------------------------------------------------------

def test_isolation_dir_naming_next_free_suffix(tmp_path):
    """C-32/E-08: isolation dir naming walks to the next free suffix and
    never overwrites an existing attempt directory."""
    engine = _load_engine()
    state = tmp_path / "state"
    attempts = state / "attempts"
    attempts.mkdir(parents=True)
    epoch = 1700000000
    base = attempts / ("1-run-1-%d" % epoch)
    assert engine.isolation_target(state, 1, "run-1", epoch) == base

    first = engine.create_isolation_dir(state, 1, "run-1", epoch)
    assert first == base and first.is_dir()
    marker = first / "keep.txt"
    marker.write_text("keep\n", encoding="utf-8")

    second = engine.create_isolation_dir(state, 1, "run-1", epoch)
    assert second == attempts / ("1-run-1-%d-1" % epoch)
    assert engine.isolation_target(state, 1, "run-1", epoch) == (
        attempts / ("1-run-1-%d-2" % epoch))
    third = engine.create_isolation_dir(state, 1, "run-1", epoch)
    assert third.name == "1-run-1-%d-2" % epoch
    assert marker.read_text(encoding="utf-8") == "keep\n", (
        "existing isolation dirs are never overwritten")


def test_lock_holder_json_keys_and_release_own_lock(tmp_path):
    """C-39/E-09: the lock path/holder shape, O_CREAT|O_EXCL 0644 create,
    and release-only-own-lock (pid/start/run_id must all match; unreadable
    locks stay untouched)."""
    engine = _load_engine()
    state = tmp_path / "state"
    state.mkdir()
    assert engine.recover_lock_path(state, "line-x") == (
        state / "recover-line-x.lock")

    holder = engine.build_lock_holder(
        "run-1", "stop", "tasks", pid=4242, start="999", at=1700000000)
    assert set(holder) == {"pid", "start", "run_id", "at", "action", "stage"}
    assert holder == {
        "pid": 4242, "start": "999", "run_id": "run-1", "at": 1700000000,
        "action": "stop", "stage": "tasks",
    }
    live = engine.build_lock_holder("run-2", "retry", "tasks")
    assert set(live) == {"pid", "start", "run_id", "at", "action", "stage"}
    assert live["pid"] == os.getpid()
    assert isinstance(live["at"], int)
    assert live["run_id"] == "run-2" and live["action"] == "retry"
    assert live["stage"] == "tasks"

    lock = engine.recover_lock_path(state, "line-x")
    assert engine.try_create_lock(lock, holder) is True
    assert lock.is_file()
    assert stat.S_IMODE(lock.stat().st_mode) == 0o644
    assert json.loads(lock.read_text(encoding="utf-8")) == holder
    assert engine.try_create_lock(lock, holder) is False, (
        "O_CREAT|O_EXCL must fail when the lock already exists")

    assert engine.release_own_lock(lock, dict(holder, pid=4243)) is False
    assert lock.exists()
    assert engine.release_own_lock(lock, dict(holder, start="other")) is False
    assert lock.exists()
    assert engine.release_own_lock(lock, dict(holder, run_id="run-9")) is False
    assert lock.exists()

    unreadable = state / "recover-bad.lock"
    unreadable.write_text("not-json\n", encoding="utf-8")
    assert engine.release_own_lock(unreadable, holder) is False
    assert unreadable.exists(), "an unreadable lock is never removed"
    assert engine.read_lock_holder(unreadable) == {
        "path": str(unreadable), "unreadable": True}

    assert engine.release_own_lock(lock, holder) is True
    assert not lock.exists()
    assert engine.release_own_lock(lock, holder) is False


def test_recovery_record_prose_byte_preservation_pure(tmp_path, monkeypatch):
    """C-37/C-38/FR-013: recovery record keys are written only inside the
    fence; prose outside stays byte-identical; unknown spine_* keys and a
    DONE-conflict rule hold; missing fence appends spine_schema: v1; the
    disk write fsyncs before the atomic replace."""
    engine = _load_engine()
    ws = Workspace(tmp_path)
    text = (
        "# Loop State Spine — demo-line\n\n"
        "prose before — keep exactly, trailing spaces   \n"
        "<!-- loop-state:begin -->\n"
        "spine_schema: v1\n"
        "spine_state: running\n"
        "spine_stage: tasks\n"
        "spine_attempt: 1\n"
        "spine_custom_unknown: keep-me\n"
        "<!-- loop-state:end -->\n"
        "prose after — untouched bytes stay ✓\n"
    )
    prefix = text[:text.index("<!-- loop-state:begin -->")]
    suffix = text[text.index("<!-- loop-state:end -->"):]
    updates = {
        "spine_recovery_action": "resume",
        "spine_recovery_result": "pending",
        "spine_recovery_at": "2026-12-18T00:00:00Z",
        "spine_recovery_run_id": "run-1",
        "spine_recovery_attempt": "1",
        "spine_recovery_reason": "artifacts-uncommitted",
    }
    updated = engine.spine_update_text(text, updates)
    assert updated.startswith(prefix) and updated.endswith(suffix)
    assert updated[:len(prefix)].encode("utf-8") == prefix.encode("utf-8")
    assert updated[-len(suffix):].encode("utf-8") == suffix.encode("utf-8")
    for key, value in updates.items():
        assert "%s: %s" % (key, value) in updated
    assert "spine_custom_unknown: keep-me" in updated
    assert not re.search(r"^state:", updated, re.M), (
        "recovery writes never emit a bare state: key")

    conflict = text.replace(
        "spine_custom_unknown: keep-me",
        "spine_custom_unknown: keep-me\nspine_last_verdict: DONE")
    retried = engine.spine_update_text(
        conflict, {"spine_state": "retrying", "spine_attempt": "2"})
    assert "spine_last_verdict: DONE" not in retried
    assert retried.startswith(prefix) and retried.endswith(suffix)

    legacy = "# Loop State Spine — demo-line\n\nplain prose only\n"
    appended = engine.spine_update_text(
        legacy, {"spine_recovery_action": "stop"})
    assert appended.startswith(legacy)
    assert "spine_schema: v1" in appended
    assert "spine_recovery_action: stop" in appended

    ws.write_raw_spine(text)
    fsync_calls = []
    real_fsync = os.fsync

    def recording_fsync(fd):
        fsync_calls.append(fd)
        return real_fsync(fd)

    monkeypatch.setattr(engine.os, "fsync", recording_fsync)
    written = engine.write_spine_fields(ws.spine, updates)
    on_disk = ws.spine.read_bytes()
    assert on_disk.startswith(prefix.encode("utf-8"))
    assert on_disk.endswith(suffix.encode("utf-8"))
    assert on_disk.decode("utf-8") == written
    assert fsync_calls, "the spine write path must fsync before os.replace"


def test_stale_unisolated_ladder_row_and_reason_vocabulary(tmp_path):
    """C-47/C-48: stale signals in an unisolatable state dir yield stop
    (reason=stale-unisolated, preconditions state the reason,
    requires_explicit_decision=true); a writable state dir keeps the 065a
    ladder; the reason vocabularies stay closed."""
    engine = _load_engine()
    for reason in ("not-dispatched", "remote-unreachable", "evidence-gap",
                   "unwatched", "deadline-overrun-live", "running",
                   "done-complete", "commit-baseline-unknown",
                   "stalled-handoff", "salvage-accepted",
                   "artifacts-uncommitted", "salvage-not-recorded",
                   "false-completion", "terminal-retry",
                   "attempts-exhausted", "stale-unisolated",
                   "lifecycle-spine-violation"):
        assert reason in engine.SNAPSHOT_REASON_VOCAB, reason
    for reason in ("no-run-identity", "window-unknown", "action-changed",
                   "salvage-evidence-not-locatable",
                   "implement-code-uncommitted", "attempt-unknown",
                   "path-out-of-stage", "unmerged-entries",
                   "missing-context"):
        assert reason in engine.RECOVER_RESULT_REASON_VOCAB, reason

    stale_sample = [{"signal": "heartbeat"}]
    assert engine.stale_unisolated_reason([], tmp_path) is None
    assert engine.stale_unisolated_reason(stale_sample, None)
    assert engine.stale_unisolated_reason(stale_sample, tmp_path / "absent")
    readonly = tmp_path / "readonly"
    readonly.mkdir()
    readonly.chmod(0o555)
    try:
        assert engine.stale_unisolated_reason(stale_sample, readonly)
    finally:
        readonly.chmod(0o755)
    assert engine.stale_unisolated_reason(stale_sample, tmp_path) is None

    # Writable state dir: stale signal present but the candidate action keeps
    # the 065a ladder (watch for a live process), never stale-unisolated.
    ws = Workspace(tmp_path / "writable")
    pid, start = _live_pid()
    ws.write_spine(state="running", started_at=NOW - 100,
                   deadline=NOW + 3600, attempt=1, run_id="run-1")
    ws.write_pid(pid=pid, start=start)
    ws.write_heartbeat(run="run-other")
    env = _snap_json(ws)
    assert env["stale_signals"], "fixture must carry a stale signal"
    assert env["recovery_reason"] != "stale-unisolated"
    assert env["recovery_action"] == "watch"

    # Read-only state dir: stale signal present and unisolatable -> stop.
    ws2 = Workspace(tmp_path / "unisolated")
    pid2, start2 = _live_pid()
    ws2.write_spine(state="running", started_at=NOW - 100,
                    deadline=NOW + 3600, attempt=1, run_id="run-1")
    ws2.write_pid(pid=pid2, start=start2)
    ws2.write_heartbeat(run="run-other")
    ws2.state_dir.chmod(0o555)
    try:
        env2 = _snap_json(ws2)
    finally:
        ws2.state_dir.chmod(0o755)
    assert env2["stale_signals"]
    assert env2["recovery_action"] == "stop"
    assert env2["recovery_reason"] == "stale-unisolated"
    decision = env2["recovery_decision"]
    assert decision["action"] == "stop"
    assert decision["reason"] == "stale-unisolated"
    assert decision["requires_explicit_decision"] is True
    joined = " ".join(decision["preconditions"]).lower()
    assert "state" in joined and ("writ" in joined or "isolat" in joined), (
        decision["preconditions"])
