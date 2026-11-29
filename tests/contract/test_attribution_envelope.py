"""Feature 114 — attribution envelope contract (C-201…C-206).

Red-first: the runner does not yet write ``run=``; these tests fail until T005.
"""

import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
RUNNER = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts" / "stage-runner.sh"
WATCHER = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts" / "watch-target.sh"

RUN_ID = "r20260101T000000Z-a114"


def _stub_cli(tmp_path: Path) -> Path:
    stub = tmp_path / "stub-cli"
    stub.write_text("#!/bin/bash\ncat >/dev/null\necho TEST-DONE\n", encoding="utf-8")
    stub.chmod(0o755)
    return stub


def _run_stage(tmp_path: Path, run_id: str | None) -> dict[str, str]:
    prompt = tmp_path / "prompt.md"
    prompt.write_text("stage body\n", encoding="utf-8")
    state = tmp_path / "state"
    state.mkdir()
    cmd = [
        "bash", str(RUNNER),
        "--cli", str(_stub_cli(tmp_path)),
        "--project-dir", str(tmp_path),
        "--prompt-file", str(prompt),
        "--sentinel", "TEST-DONE",
        "--line", "L1",
        "--stage", "test",
        "--state-dir", str(state),
        "--mode", "buffered",
        "--detached", "no",
    ]
    if run_id:
        cmd += ["--run-id", run_id]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    files = {
        "pid": state / "pid-L1-test",
        "status": state / "status-L1-test",
        "heartbeat": state / "heartbeat-L1-test.log",
    }
    return {
        "rc": str(proc.returncode),
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        **{k: v.read_text(encoding="utf-8") if v.exists() else "" for k, v in files.items()},
        "state": str(state),
    }


def test_attribution_envelope_run_field(tmp_path):
    """C-201: a supplied run id lands as ``run=<id>`` on all three lines."""
    out = _run_stage(tmp_path, RUN_ID)
    assert out["rc"] == "0", out["stderr"]
    for kind in ("pid", "status", "heartbeat"):
        assert f"run={RUN_ID}" in out[kind], f"{kind} line lacks run=: {out[kind]!r}"
    # C-205: the envelope keeps the four fields; no new class.
    assert "event=pid" in out["pid"]
    assert "event=status" in out["status"]


def test_envelope_backward_compat_no_verdict_change(tmp_path):
    """C-202/C-203: without a run id the old format and judgments are unchanged."""
    out = _run_stage(tmp_path, None)
    assert out["rc"] == "0", out["stderr"]
    for kind in ("pid", "status", "heartbeat"):
        assert " run=" not in out[kind], f"{kind} unexpectedly carries run=: {out[kind]!r}"
    state = Path(out["state"])
    watcher = subprocess.run(
        [
            "bash", str(WATCHER),
            "--label", "t",
            "--pid-file", str(state / "pid-L1-test"),
            "--status-file", str(state / "status-L1-test"),
            "--log", str(state / "log-L1-test.log"),
            "--sentinel", "TEST-DONE",
            "--heartbeat", str(state / "heartbeat-L1-test.log"),
            "--line-id", "L1",
            "--run-id", RUN_ID,
            "--iter", f"{RUN_ID}-w01",
            "--once",
        ],
        capture_output=True,
        text=True,
        timeout=120,
    )
    # Old format cannot prove ownership: the existing unattributed path applies.
    assert "attribution=unattributed" in watcher.stdout, watcher.stdout


def test_watcher_reads_own_when_run_present(tmp_path):
    """C-204: with both line= and run= the watcher classifies the carrier as own."""
    out = _run_stage(tmp_path, RUN_ID)
    state = Path(out["state"])
    watcher = subprocess.run(
        [
            "bash", str(WATCHER),
            "--label", "t",
            "--pid-file", str(state / "pid-L1-test"),
            "--status-file", str(state / "status-L1-test"),
            "--log", str(state / "log-L1-test.log"),
            "--sentinel", "TEST-DONE",
            "--heartbeat", str(state / "heartbeat-L1-test.log"),
            "--line-id", "L1",
            "--run-id", RUN_ID,
            "--iter", f"{RUN_ID}-w02",
            "--once",
        ],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert "attribution=own" in watcher.stdout, watcher.stdout