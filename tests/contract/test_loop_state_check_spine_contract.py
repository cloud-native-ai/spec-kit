"""Contract guards for `loop-state.py --action check-spine` (133-loop-state-recovery, US2 red-first T011).

Pins the check-spine CLI boundary, exit ladder 0/1/2, schema_version=1
envelope, closed 23-code violation table, --out realpath boundary, identity
checks in a temp git repo, the read-only audit and the legacy spine split
(contracts/check-spine.contract.md C-01..C-16).

Red-first: authored before the T012..T016 implementation. Deterministic, no
network, tmp_path fixtures only.
"""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts" / "loop-state.py"

LINE = "demo-line"
STAGE = "tasks"

EXPECTED_VIOLATION_CODES = [
    "machine-segment-missing",
    "malformed-fence",
    "malformed-line",
    "duplicate-key",
    "bare-state-key",
    "non-spine-key",
    "empty-value",
    "schema-unsupported",
    "state-missing",
    "invalid-state",
    "invalid-stage",
    "invalid-integer",
    "negative-attempt",
    "invalid-epoch",
    "invalid-verdict",
    "invalid-evidence",
    "missing-required-field",
    "invalid-attempt",
    "incomplete-salvage",
    "unexpected-salvage-fields",
    "verdict-state-conflict",
    "branch-mismatch",
    "base-commit-mismatch",
]

LEGAL_RUNNING_LINES = [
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


def _load_engine_module():
    spec = importlib.util.spec_from_file_location(
        "loop_state_check_spine_contract_engine", SCRIPT)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["loop_state_check_spine_contract_engine"] = module
    spec.loader.exec_module(module)
    return module


class CheckSpineWorkspace:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.state_dir = self.root / "state"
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

    def write_spine_lines(self, lines, path=None):
        target = path or self.spine
        body = (
            "# Loop State Spine — %s\n\n"
            "<!-- loop-state:begin -->\n" % LINE
            + "\n".join(lines)
            + "\n<!-- loop-state:end -->\n"
        )
        target.write_text(body, encoding="utf-8")
        return target

    def write_legacy_spine(self, path=None):
        target = path or self.spine
        target.write_text(
            "# Loop State Spine — %s\n\nstate: running\n" % LINE,
            encoding="utf-8",
        )
        return target

    def check_spine(self, *extra, repo=True, spine=True, line_id=True):
        argv = ["--action", "check-spine"]
        if line_id:
            argv += ["--line-id", LINE]
        argv += ["--spec-dir", str(self.spec_dir), "--stage", STAGE]
        if spine:
            argv += ["--spine", str(self.spine)]
        if repo:
            argv += ["--repo", str(self.repo if repo is True else repo)]
        argv += ["--state-dir", str(self.state_dir)]
        argv += [str(item) for item in extra]
        return subprocess.run(
            [sys.executable, str(SCRIPT), *argv],
            capture_output=True, text=True, env=self.env, timeout=120,
        )

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=str(self.repo),
                              capture_output=True, text=True)

    def init_git_repo(self):
        if not (self.repo / ".git").exists():
            for args in (("init", "-q"),
                         ("config", "user.email", "test@example.com"),
                         ("config", "user.name", "Test"),
                         ("config", "commit.gpgsign", "false")):
                done = self.git(*args)
                assert done.returncode == 0, done.stderr
            done = self.git("commit", "-q", "--allow-empty", "-m", "base")
            assert done.returncode == 0, done.stderr
        base = self.git("rev-parse", "HEAD").stdout.strip()
        branch = self.git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
        return base, branch


def _json(proc):
    return json.loads(proc.stdout)


def test_check_spine_pass_fail_and_exit_ladder(tmp_path):
    """C-01/C-11..C-13: pass -> exit 0, violation -> exit 1, unreadable
    required input -> exit 2 without a guessed pass envelope."""
    ws = CheckSpineWorkspace(tmp_path)
    ws.write_spine_lines(LEGAL_RUNNING_LINES)

    proc = ws.check_spine()
    assert proc.returncode == 0, proc.stderr
    env = _json(proc)
    assert env["schema_version"] == 1
    assert env["action"] == "check-spine"
    assert env["applied"] is False
    assert env["result"] == "pass"
    assert env["reason"] == "valid"
    assert env["steps"] == []
    assert env["violations"] == []
    assert Path(env["spine_path"]).resolve() == ws.spine.resolve()

    # violation: a legacy fence-less spine is rejected with machine-segment-missing
    ws.write_legacy_spine()
    proc = ws.check_spine()
    assert proc.returncode == 1
    env = _json(proc)
    assert env["result"] == "failed"
    assert env["reason"] == "spine-invalid"
    assert env["applied"] is False
    assert env["steps"] == []
    assert env["violations"], "a violation envelope must name its violations"
    codes = {(v["code"], v["field"]) for v in env["violations"]}
    assert ("machine-segment-missing", "spine_schema") in codes

    # unreadable explicit spine: exit 2, no guessed pass envelope on stdout
    missing = tmp_path / "no-such-spine.md"
    proc = ws.check_spine("--spine", str(missing), spine=False)
    assert proc.returncode == 2
    assert '"result": "pass"' not in proc.stdout
    assert '"result":"pass"' not in proc.stdout
    assert proc.stderr.strip(), "exit 2 must name the unreadable input on stderr"

    # unresolvable spine (no --spine, empty Registry): exit 2
    ws.spine.unlink()
    proc = ws.check_spine(spine=False)
    assert proc.returncode == 2
    assert '"result": "pass"' not in proc.stdout

    # missing --line-id: exit 2
    proc = ws.check_spine(line_id=False, spine=True)
    assert proc.returncode == 2


def test_check_spine_envelope_fields_and_violation_shape(tmp_path):
    """C-11: envelope fields and the exact three-key violation shape."""
    ws = CheckSpineWorkspace(tmp_path)
    bad_lines = LEGAL_RUNNING_LINES + ["spine_note: a", "spine_note: b"]
    ws.write_spine_lines(bad_lines)

    proc = ws.check_spine()
    assert proc.returncode == 1
    env = _json(proc)
    for key in ("schema_version", "action", "applied", "result", "steps",
                "reason", "violations", "spine_path"):
        assert key in env, f"check-spine envelope missing {key}"
    assert env["action"] == "check-spine"
    assert env["applied"] is False
    assert env["result"] == "failed"
    assert env["reason"] == "spine-invalid"
    assert env["steps"] == []
    assert isinstance(env["violations"], list) and env["violations"]
    for violation in env["violations"]:
        assert set(violation) == {"code", "field", "detail"}, violation
        assert isinstance(violation["code"], str) and violation["code"]
        assert isinstance(violation["detail"], str) and violation["detail"]
    assert any(v["code"] == "duplicate-key" and v["field"] == "spine_note"
               for v in env["violations"])


def test_closed_23_code_table_names_verbatim():
    """C-12: the closed 23-code violation table, each code pinned once."""
    assert len(EXPECTED_VIOLATION_CODES) == 23
    assert len(set(EXPECTED_VIOLATION_CODES)) == 23
    engine = _load_engine_module()
    codes = list(getattr(engine, "VIOLATION_CODES", []))
    assert codes == EXPECTED_VIOLATION_CODES, (
        "VIOLATION_CODES must carry the closed 23-code table verbatim, in order"
    )


def test_check_spine_out_realpath_boundary(tmp_path):
    """C-02: --out inside state_dir/repo -> exit 2 and no file left; legal
    target is atomic and byte-identical to stdout; stdout always prints the
    envelope."""
    ws = CheckSpineWorkspace(tmp_path)
    ws.write_spine_lines(LEGAL_RUNNING_LINES)

    inside_state = ws.state_dir / "out.json"
    proc = ws.check_spine("--out", str(inside_state))
    assert proc.returncode == 2
    assert not inside_state.exists(), "no file may be left inside state_dir"

    inside_repo = ws.repo / "out.json"
    proc = ws.check_spine("--out", str(inside_repo))
    assert proc.returncode == 2
    assert not inside_repo.exists(), "no file may be left inside the repo"

    outside = tmp_path / "outside" / "check.json"
    outside.parent.mkdir()
    proc = ws.check_spine("--out", str(outside))
    assert proc.returncode == 0, proc.stderr
    assert outside.is_file()
    assert outside.read_text(encoding="utf-8") == proc.stdout
    assert _json(proc)["result"] == "pass"
    leftovers = [p.name for p in outside.parent.iterdir() if p.name != "check.json"]
    assert leftovers == [], f"atomic temp residue: {leftovers}"


def test_check_spine_identity_checks_in_temp_git_repo(tmp_path):
    """C-10: branch and base-commit identity checks run only with a readable
    --repo; branch mismatch, unresolvable base and non-ancestor base each
    produce their violation."""
    ws = CheckSpineWorkspace(tmp_path)
    base, branch = ws.init_git_repo()

    # legal identity passes
    ws.write_spine_lines(LEGAL_RUNNING_LINES + [
        "spine_branch: %s" % branch,
        "spine_stage_base_commit: %s" % base,
    ])
    proc = ws.check_spine()
    assert proc.returncode == 0, proc.stdout
    assert _json(proc)["violations"] == []

    # branch mismatch
    ws.write_spine_lines(LEGAL_RUNNING_LINES + [
        "spine_branch: no-such-branch",
        "spine_stage_base_commit: %s" % base,
    ])
    proc = ws.check_spine()
    assert proc.returncode == 1
    violations = _json(proc)["violations"]
    assert any(v["code"] == "branch-mismatch" and v["field"] == "spine_branch"
               for v in violations), violations

    # base commit unresolvable
    ws.write_spine_lines(LEGAL_RUNNING_LINES + [
        "spine_branch: %s" % branch,
        "spine_stage_base_commit: %s" % ("0" * 40),
    ])
    proc = ws.check_spine()
    assert proc.returncode == 1
    violations = _json(proc)["violations"]
    assert any(v["code"] == "base-commit-mismatch"
               and v["field"] == "spine_stage_base_commit"
               for v in violations), violations

    # base commit not an ancestor of HEAD (dangling commit object)
    tree = ws.git("rev-parse", "HEAD^{tree}").stdout.strip()
    dangling = ws.git("commit-tree", tree, "-m", "not-an-ancestor").stdout.strip()
    assert len(dangling) == 40, "fixture must produce a commit object"
    ws.write_spine_lines(LEGAL_RUNNING_LINES + [
        "spine_branch: %s" % branch,
        "spine_stage_base_commit: %s" % dangling,
    ])
    proc = ws.check_spine()
    assert proc.returncode == 1
    violations = _json(proc)["violations"]
    assert any(v["code"] == "base-commit-mismatch"
               and v["field"] == "spine_stage_base_commit"
               for v in violations), violations


def test_check_spine_identity_skipped_when_repo_absent_or_unreadable(tmp_path):
    """C-10: with --repo absent or unreadable the identity checks are skipped
    (no cwd guess)."""
    ws = CheckSpineWorkspace(tmp_path)
    ws.write_spine_lines(LEGAL_RUNNING_LINES + [
        "spine_branch: some-other-branch",
        "spine_stage_base_commit: %s" % ("f" * 40),
    ])

    proc = ws.check_spine(repo=False)
    assert proc.returncode == 0, proc.stdout
    assert _json(proc)["result"] == "pass"

    proc = ws.check_spine(repo=str(tmp_path / "unreadable-repo"))
    assert proc.returncode == 0, proc.stdout
    assert _json(proc)["result"] == "pass"


def test_check_spine_readonly_mtime_and_content_audit(tmp_path):
    """C-01/C-14: check-spine changes no mtime, leaves the spine and git
    state untouched, and creates no file (except an explicit --out outside)."""
    ws = CheckSpineWorkspace(tmp_path)
    base, branch = ws.init_git_repo()
    ws.write_spine_lines(LEGAL_RUNNING_LINES + [
        "spine_branch: %s" % branch,
        "spine_stage_base_commit: %s" % base,
    ])
    extra = ws.state_dir / "keep.txt"
    extra.write_text("keep\n", encoding="utf-8")

    tracked = [ws.spine, extra, ws.spec_dir]
    before = {}
    for path in (ws.spine, extra):
        stat = path.stat()
        before[path] = (stat.st_mtime_ns, path.read_bytes())
    state_entries = sorted(p.name for p in ws.state_dir.iterdir())
    git_before = ws.git("status", "--porcelain").stdout

    # pass run
    proc = ws.check_spine()
    assert proc.returncode == 0, proc.stdout
    # violation run
    ws.write_spine_lines(["spine_schema: v2", "spine_state: running"])
    bad_bytes = ws.spine.read_bytes()
    bad_mtime = ws.spine.stat().st_mtime_ns
    proc = ws.check_spine()
    assert proc.returncode == 1
    assert ws.spine.read_bytes() == bad_bytes
    assert ws.spine.stat().st_mtime_ns == bad_mtime
    assert sorted(p.name for p in ws.state_dir.iterdir()) == state_entries

    # restore a legal spine and audit the pass run mtimes
    ws.write_spine_lines(LEGAL_RUNNING_LINES)
    stat = ws.spine.stat()
    pass_before = (stat.st_mtime_ns, ws.spine.read_bytes())
    proc = ws.check_spine()
    assert proc.returncode == 0
    stat = ws.spine.stat()
    assert (stat.st_mtime_ns, ws.spine.read_bytes()) == pass_before
    assert extra.stat().st_mtime_ns == before[extra][0]
    assert extra.read_bytes() == before[extra][1]
    assert ws.git("status", "--porcelain").stdout == git_before
    assert tracked, "sanity: the audit tracked real paths"


def test_legacy_spine_split_check_spine_rejects_snapshot_degrades(tmp_path):
    """C-03/C-16: a legacy fence-less spine is rejected by check-spine with
    machine-segment-missing (exit 1) while snapshot degrades with
    schema=legacy; neither rewrites the file."""
    ws = CheckSpineWorkspace(tmp_path)
    ws.write_legacy_spine()
    before = ws.spine.read_bytes()

    proc = ws.check_spine()
    assert proc.returncode == 1
    env = _json(proc)
    assert env["result"] == "failed"
    assert env["reason"] == "spine-invalid"
    assert {(v["code"], v["field"]) for v in env["violations"]} == {
        ("machine-segment-missing", "spine_schema")}
    assert ws.spine.read_bytes() == before, "check-spine must not rewrite the spine"

    snap = subprocess.run(
        [sys.executable, str(SCRIPT), "--action", "snapshot",
         "--line-id", LINE, "--stage", STAGE,
         "--spine", str(ws.spine), "--state-dir", str(ws.state_dir),
         "--spec-dir", str(ws.spec_dir), "--repo", str(ws.repo),
         "--watch-script", str(ws.no_watch)],
        capture_output=True, text=True, env=ws.env, timeout=120,
    )
    assert snap.returncode == 0, snap.stderr
    snap_env = _json(snap)
    assert snap_env["spine"]["schema"] == "legacy"
    assert ws.spine.read_bytes() == before, "snapshot must not rewrite the spine"
