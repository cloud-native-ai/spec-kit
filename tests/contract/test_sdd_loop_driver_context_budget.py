"""Contract guard: driver context budget, pre-threshold handoff and late watcher delivery.

Direction-2 guard (CB-01..CB-14): asserts the owner reference
(`skills/external/sdd-loop-driver/references/state-awareness.md` § 驱动者生命周期与
watchbeat 写入契约) and the `SKILL.md` Hard Requirements runtime pointer carry the
context-budget, threshold-handoff, reentry and late-watcher clauses, and drives the
real `scripts/loop-state.py` engine (check-spine / snapshot / recover) against
temporary fixtures.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
DRIVER_DIR = REPO_ROOT / "skills" / "external" / "sdd-loop-driver"
SKILL_MD = DRIVER_DIR / "SKILL.md"
STATE_AWARENESS = DRIVER_DIR / "references" / "state-awareness.md"
LOOP_STATE = DRIVER_DIR / "scripts" / "loop-state.py"

LINE = "demo-line"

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

PASS_HANDOFF_LINES = [
    "spine_schema: v1",
    "spine_state: reentry-required",
    "spine_stage: implement",
    "spine_attempt: 2",
    "spine_last_verdict: RUNNING",
    "spine_evidence: log-implement.log:12,status-implement.txt",
    "spine_next_action: resume from loop-state.py snapshot without re-dispatching completed stages",
]

RUNNING_LINES = [
    "spine_schema: v1",
    "spine_state: running",
    "spine_stage: implement",
    "spine_attempt: 1",
    "spine_run_id: run-demo-001",
    "spine_last_verdict: RUNNING",
    "spine_pid_path: {state}/pid-implement",
    "spine_status_path: {state}/status-implement.txt",
    "spine_log_path: {state}/log-implement.log",
    "spine_heartbeat_path: {state}/heartbeat-implement.log",
    "spine_stage_started_at: 1790000000",
    "spine_stage_deadline_epoch: 1790005400",
]


def _section(text: str, heading: str) -> str:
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


def _doc_table_rows(text: str, heading: str):
    rows = []
    for line in _section(text, heading).splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if all(set(cell) <= set("-: ") for cell in cells):
            continue
        rows.append(cells)
    return rows


def _hard_items(hard_section: str):
    items = {}
    current = None
    for line in hard_section.splitlines():
        match = re.match(r"^(\d+)\.\s+(.*)$", line)
        if match:
            current = int(match.group(1))
            items[current] = [match.group(2)]
        elif current is not None and line.strip():
            items[current].append(line.strip())
    return {number: " ".join(parts) for number, parts in items.items()}


def _owner_text() -> str:
    return STATE_AWARENESS.read_text(encoding="utf-8")


def _lifecycle(owner_text: str) -> str:
    return _section(owner_text, "驱动者生命周期与 watchbeat 写入契约")


def _hard_item17() -> str:
    skill = SKILL_MD.read_text(encoding="utf-8")
    items = _hard_items(_section(skill, "Hard Requirements"))
    assert 17 in items, "SKILL.md Hard Requirements must carry item 17"
    return items[17]


def _without_key(lines, key):
    return [line for line in lines
            if line.split(":", 1)[0].strip() != key]


def _replace_line(lines, key, value):
    out = []
    for line in lines:
        if line.split(":", 1)[0].strip() == key:
            out.append("%s: %s" % (key, value))
        else:
            out.append(line)
    return out


def _tree_signature(root: Path):
    files = {}
    dirs = set()
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root).as_posix()
        if path.is_dir():
            dirs.add(rel)
        else:
            data = path.read_bytes()
            files[rel] = (len(data), hashlib.sha256(data).hexdigest())
    return {"dirs": sorted(dirs), "files": files}


class _Fixture:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.state_dir = self.root / "state"
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.repo = self.root / "repo"
        self.repo.mkdir(parents=True, exist_ok=True)
        self.spec_dir = self.repo / ".specify" / "specs" / "demo"
        self.spec_dir.mkdir(parents=True, exist_ok=True)
        self.registry_dir = self.root / "registry"
        self.registry_dir.mkdir(exist_ok=True)
        self.home = self.root / "home"
        self.home.mkdir(exist_ok=True)
        self.xdg = self.root / "xdg"
        self.spine = self.state_dir / "spine.md"
        self.env = dict(os.environ)
        self.env.update({
            "SPECIFY_LINE_REGISTRY_DIR": str(self.registry_dir),
            "SPECIFY_LINE_RUNTIME_DIR": str(self.state_dir),
            "HOME": str(self.home),
            "XDG_STATE_HOME": str(self.xdg),
        })

    def write_spine(self, lines, path=None):
        target = path or self.spine
        body = (
            "# Loop State Spine — %s\n\n"
            "<!-- loop-state:begin -->\n" % LINE
            + "\n".join(lines)
            + "\n<!-- loop-state:end -->\n"
        )
        target.write_text(body, encoding="utf-8")
        return target

    def run(self, *args):
        return subprocess.run(
            [sys.executable, str(LOOP_STATE), "--line-id", LINE, *args],
            capture_output=True, text=True, env=self.env,
            cwd=str(REPO_ROOT), timeout=60,
        )

    def check_spine(self, spine_path=None):
        return self.run("--action", "check-spine",
                        "--spine", str(spine_path or self.spine))

    def snapshot(self):
        return self.run("--action", "snapshot", "--stage", "implement",
                        "--state-dir", str(self.state_dir),
                        "--spec-dir", str(self.spec_dir),
                        "--repo", str(self.repo),
                        "--spine", str(self.spine))

    def recover(self, stage="implement"):
        return self.run("--action", "recover", "--stage", stage,
                        "--state-dir", str(self.state_dir),
                        "--spec-dir", str(self.spec_dir),
                        "--repo", str(self.repo),
                        "--spine", str(self.spine))


def _json(proc):
    try:
        return json.loads(proc.stdout)
    except ValueError as exc:
        pytest.fail("loop-state.py did not emit JSON: %s\nstdout=%r\nstderr=%r"
                    % (exc, proc.stdout[:500], proc.stderr[:500]))


# ---------------------------------------------------------------- CB-01


def test_cb01_detailed_owner_and_skill_runtime_pointer():
    owner = _owner_text()
    skill = SKILL_MD.read_text(encoding="utf-8")
    lifecycle = _lifecycle(owner)
    hard = _section(skill, "Hard Requirements")
    items = _hard_items(hard)

    assert "上下文预算" in lifecycle, (
        "lifecycle owner section must carry the context-budget rules")
    assert "references/state-awareness.md" in hard
    assert 17 in items, "SKILL.md Hard Requirements must append item 17"
    assert max(items) == 17, "item 17 must be the appended runtime pointer"
    item17 = items[17]
    assert "references/state-awareness.md" in item17
    assert "驱动者生命周期与 watchbeat 写入契约" in item17
    assert "上下文预算" in item17
    assert "不复述" in item17, "SKILL pointer must stay a pointer/summary"
    assert len([line for line in skill.splitlines()
                if line.startswith("## ")]) == 17, (
        "appending the runtime pointer MUST NOT add a new H2 section")


# ---------------------------------------------------------------- CB-02


def test_cb02_forbidden_whole_file_reads():
    lifecycle = _lifecycle(_owner_text())
    for needle in ("raw-*.jsonl", "log-*.log", "整份 evidence", "MUST NOT",
                   "编辑目标", ".specify/shared/guidelines/token-efficiency.md",
                   "升级阶梯"):
        assert needle in lifecycle, "CB-02 clause missing %r" % needle
    item17 = _hard_item17()
    for needle in ("raw-*.jsonl", "log-*.log", "整份 evidence", "MUST NOT"):
        assert needle in item17, "SKILL pointer missing CB-02 needle %r" % needle


# ---------------------------------------------------------------- CB-03


def test_cb03_summary_only_sources_and_threshold_pointer():
    owner = _owner_text()
    lifecycle = _lifecycle(owner)
    for needle in ("脚本摘要", "verdict", "计数", "失败名", "git diff --stat",
                   "loop-state.py --action snapshot", "字段投影", "小文件阈值",
                   ".specify/shared/guidelines/token-efficiency.md",
                   "不复制", "阈值表"):
        assert needle in lifecycle, "CB-03 clause missing %r" % needle
    skill = SKILL_MD.read_text(encoding="utf-8")
    item17 = _hard_item17()
    assert ".specify/shared/guidelines/token-efficiency.md" in (
        owner + skill), "threshold owner pointer missing"
    for needle in ("脚本摘要", "git diff --stat", "字段投影",
                   "token-efficiency.md", "不复制阈值表"):
        assert needle in item17, "SKILL pointer missing CB-03 needle %r" % needle
    for name, text in (("state-awareness.md", owner), ("SKILL.md", skill)):
        for numeric in ("≤ 100 行", "≤100 行", "10 KB", "10KB"):
            assert numeric not in text, (
                "%s must not copy the small-file threshold number %r"
                % (name, numeric))


# ---------------------------------------------------------------- CB-04


def test_cb04_projection_recovery():
    lifecycle = _lifecycle(_owner_text())
    for needle in ("投影", "MUST NOT 重读整份日志", "raw 流",
                   "loop-state.py --action snapshot", "只读"):
        assert needle in lifecycle, "CB-04 clause missing %r" % needle
    assert "保持不变" in lifecycle


# ---------------------------------------------------------------- CB-05


def test_cb05_threshold_80_single_owner_literal():
    owner = _owner_text()
    lifecycle = _lifecycle(owner)
    assert lifecycle.count("80%") == 1, (
        "the 80% trigger value must be defined once in the lifecycle owner")
    assert owner.count("80%") == 1, "80% must be single-owner literal"
    for needle in ("配置窗口", "压缩事件", "先到为准", "单点定义",
                   "调优"):
        assert needle in lifecycle, "CB-05 clause missing %r" % needle
    item17 = _hard_item17()
    assert "80%" in item17, "SKILL pointer must carry the 80% literal"
    for needle in ("配置窗口", "压缩事件", "先到为准"):
        assert needle in item17, "SKILL pointer missing CB-05 needle %r" % needle


# ---------------------------------------------------------------- CB-06


def test_cb06_client_neutral_trigger_and_boundary_cadence():
    owner = _owner_text()
    lifecycle = _lifecycle(owner)
    for needle in ("客户端中性", "客户端专有字段", "MUST NOT 要求",
                   "阶段/包边界", "检查点", "压缩事件", "不得凭猜测"):
        assert needle in lifecycle, "CB-06 clause missing %r" % needle
    skill = SKILL_MD.read_text(encoding="utf-8")
    assert "context_usage_ratio" not in owner, (
        "owner must stay client-neutral (no undefined client field)")
    assert "context_usage_ratio" not in skill, (
        "SKILL pointer must stay client-neutral (no undefined client field)")
    item17 = _hard_item17()
    for needle in ("客户端中性", "阶段/包边界", "检查点"):
        assert needle in item17, "SKILL pointer missing CB-06 needle %r" % needle


# ---------------------------------------------------------------- CB-07


def test_cb07_handoff_keys_and_machine_fence():
    lifecycle = _lifecycle(_owner_text())
    for needle in ("<!-- loop-state:begin -->", "<!-- loop-state:end -->",
                   "spine_schema: v1", "spine_state: reentry-required",
                   "spine_stage", "spine_attempt", "spine_last_verdict",
                   "spine_evidence", "spine_next_action", "non-spine-key",
                   "empty-value", "missing-required-field", "第二状态存储",
                   "第二台账", "守护进程"):
        assert needle in lifecycle, "CB-07 clause missing %r" % needle
    assert "`next_action` MUST 写作 `spine_next_action`" in lifecycle
    item17 = _hard_item17()
    for needle in ("spine_schema: v1", "spine_state: reentry-required",
                   "spine_stage", "spine_attempt", "spine_last_verdict",
                   "spine_evidence", "spine_next_action"):
        assert needle in item17, "SKILL pointer missing CB-07 key %r" % needle


def test_cb07_handoff_fixture_passes_real_check_spine(tmp_path):
    fx = _Fixture(tmp_path)
    fx.write_spine(PASS_HANDOFF_LINES)
    proc = fx.check_spine()
    assert proc.returncode == 0, (
        "full handoff spine must pass check-spine: rc=%s stderr=%r"
        % (proc.returncode, proc.stderr[:300]))
    out = _json(proc)
    assert out["schema_version"] == 1
    assert out["action"] == "check-spine"
    assert out["applied"] is False
    assert out["result"] == "pass"
    assert out["reason"] == "valid"
    assert out["violations"] == []


def test_cb07_next_action_non_spine_key_and_spine_next_action_passes(tmp_path):
    fx = _Fixture(tmp_path)
    lines = []
    for line in PASS_HANDOFF_LINES:
        if line.startswith("spine_next_action:"):
            lines.append(line.replace("spine_next_action:", "next_action:", 1))
        else:
            lines.append(line)
    fx.write_spine(lines)
    proc = fx.check_spine()
    assert proc.returncode == 1
    out = _json(proc)
    assert out["result"] == "failed"
    assert out["reason"] == "spine-invalid"
    violations = [(v["code"], v.get("field")) for v in out["violations"]]
    assert ("non-spine-key", "next_action") in violations, violations

    fx.write_spine(PASS_HANDOFF_LINES)
    proc_ok = fx.check_spine()
    assert proc_ok.returncode == 0
    out_ok = _json(proc_ok)
    assert out_ok["result"] == "pass"
    assert out_ok["violations"] == []


# ---------------------------------------------------------------- CB-08


def test_cb08_check_spine_call_point_before_reentry_required():
    lifecycle = _lifecycle(_owner_text())
    for needle in ("写 `reentry-required` 前", "每次 U2 派发前",
                   "写 `stalled` 前", "check-spine", "非零", "阻断",
                   "记录到状态脊", "退出码"):
        assert needle in lifecycle, "CB-08 clause missing %r" % needle
    skill = SKILL_MD.read_text(encoding="utf-8")
    hard = _section(skill, "Hard Requirements")
    assert "每次 U2 派发前" in hard and "写 `stalled` 前" in hard
    assert "写 `reentry-required` 前" in _hard_item17()


# ---------------------------------------------------------------- CB-09


def test_cb09_reentry_reuses_existing_channel_and_preserves_running_work():
    lifecycle = _lifecycle(_owner_text())
    for needle in ("snapshot", "check-spine", "recover", "重入通道",
                   "reentry-required", "运行中子进程身份", "不 kill",
                   "不删证据", "不丢 runner 身份", "MUST NOT 重派已完成阶段",
                   "状态脊/既有记录", "第二状态存储", "第二台账", "守护进程",
                   "dry-run", "--apply"):
        assert needle in lifecycle, "CB-09 clause missing %r" % needle


def test_cb09_resume_fixture_does_not_redispatch_completed_stage(tmp_path):
    fx = _Fixture(tmp_path)
    fx.write_spine([
        "spine_schema: v1",
        "spine_state: reentry-required",
        "spine_stage: plan",
        "spine_attempt: 1",
        "spine_last_verdict: RUNNING",
        "spine_evidence: log-requirements.log:2,requirements.md",
        "spine_next_action: resume plan listen window; requirements already completed",
    ])
    (fx.spec_dir / "requirements.md").write_text(
        "# Requirements\ncompleted content\n", encoding="utf-8")
    log = fx.state_dir / "log-requirements.log"
    log.write_text("started\nrequirements-DONE\n", encoding="utf-8")
    before = _tree_signature(fx.root)

    proc_cs = fx.check_spine()
    assert proc_cs.returncode == 0
    assert _json(proc_cs)["result"] == "pass"

    proc = fx.run("--action", "snapshot", "--stage", "plan",
                  "--state-dir", str(fx.state_dir),
                  "--spec-dir", str(fx.spec_dir),
                  "--repo", str(fx.repo),
                  "--spine", str(fx.spine))
    assert proc.returncode == 0, proc.stderr[:300]
    out = _json(proc)
    assert out["loop_state"] == "REENTRY_REQUIRED"
    assert out["recovery_action"] == "stop"
    assert out["recovery_reason"] == "stalled-handoff"
    assert _tree_signature(fx.root) == before
    assert log.read_text(encoding="utf-8").rstrip().splitlines()[-1] == (
        "requirements-DONE")
    assert (fx.spec_dir / "requirements.md").exists()


# ---------------------------------------------------------------- CB-10


def test_cb10_reentry_required_not_stalled_and_conflict_scope():
    lifecycle = _lifecycle(_owner_text())
    for needle in ("不得置 `stalled`", "spine_stall_reason",
                   "verdict-state-conflict",
                   "`done`/`retrying`/`stalled`/`running`",
                   "`reentry-required`"):
        assert needle in lifecycle, "CB-10 clause missing %r" % needle


def test_cb10_reentry_required_with_done_passes_real_check_spine(tmp_path):
    fx = _Fixture(tmp_path)
    lines = _replace_line(PASS_HANDOFF_LINES, "spine_last_verdict", "DONE")
    fx.write_spine(lines)
    proc = fx.check_spine()
    assert proc.returncode == 0, (
        "reentry-required accepts any recorded verdict: rc=%s stderr=%r"
        % (proc.returncode, proc.stderr[:300]))
    out = _json(proc)
    assert out["result"] == "pass"
    assert out["reason"] == "valid"
    assert out["violations"] == []


# ---------------------------------------------------------------- CB-11


def test_cb11_late_or_detached_watcher_rederivation():
    lifecycle = _lifecycle(_owner_text())
    for needle in ("watch-target.sh --once", "loop-state.py --action snapshot",
                   "重新导出权威状态", "晚到", "后台", "TIMEOUT", "DONE",
                   "pid=alive", "heartbeat=fresh", "停线", "杀进程",
                   "U4/U5", "10–16", "HR4", "HR5", "HR9"):
        assert needle in lifecycle, "CB-11 clause missing %r" % needle
    item17 = _hard_item17()
    for needle in ("watch-target.sh --once", "重导权威状态",
                   "TIMEOUT/DONE"):
        assert needle in item17, "SKILL pointer missing CB-11 needle %r" % needle


# ---------------------------------------------------------------- CB-12


@pytest.mark.parametrize("missing_key,expected_code", [
    ("spine_schema", "schema-unsupported"),
    ("spine_state", "state-missing"),
    ("spine_stage", "missing-required-field"),
    ("spine_attempt", "missing-required-field"),
    ("spine_last_verdict", "missing-required-field"),
    ("spine_evidence", "missing-required-field"),
])
def test_cb12_missing_required_key_fails_real_check_spine(
        tmp_path, missing_key, expected_code):
    fx = _Fixture(tmp_path)
    fx.write_spine(_without_key(PASS_HANDOFF_LINES, missing_key))
    proc = fx.check_spine()
    assert proc.returncode == 1
    out = _json(proc)
    assert out["result"] == "failed"
    assert out["reason"] == "spine-invalid"
    assert out["applied"] is False
    matches = [v for v in out["violations"]
               if v["code"] == expected_code and v.get("field") == missing_key]
    assert matches, (
        "expected violation (%s, %s), got %r"
        % (expected_code, missing_key, out["violations"]))


def test_cb12_empty_value_fails_real_check_spine(tmp_path):
    fx = _Fixture(tmp_path)
    fx.write_spine(_replace_line(PASS_HANDOFF_LINES, "spine_evidence", ""))
    proc = fx.check_spine()
    assert proc.returncode == 1
    out = _json(proc)
    assert out["result"] == "failed"
    assert any(v["code"] == "empty-value" and v.get("field") == "spine_evidence"
               for v in out["violations"]), out["violations"]


def test_cb12_snapshot_is_read_only(tmp_path):
    fx = _Fixture(tmp_path)
    fx.write_spine(PASS_HANDOFF_LINES)
    (fx.spec_dir / "requirements.md").write_text("# req\n", encoding="utf-8")
    before = _tree_signature(fx.root)
    proc = fx.snapshot()
    assert proc.returncode == 0, proc.stderr[:300]
    out = _json(proc)
    assert out["schema_version"] == 1
    assert _tree_signature(fx.root) == before, (
        "snapshot must be read-only and write no file")


def test_cb12_recover_default_dry_run_zero_writes(tmp_path):
    fx = _Fixture(tmp_path)
    lines = [line.format(state=fx.state_dir) for line in RUNNING_LINES]
    fx.write_spine(lines)
    (fx.state_dir / "pid-implement").write_text("12345\n", encoding="utf-8")
    (fx.state_dir / "heartbeat-implement.log").write_text(
        "at=1790000000\n", encoding="utf-8")
    before = _tree_signature(fx.root)
    proc = fx.recover()
    assert proc.returncode == 0, proc.stderr[:300]
    out = _json(proc)
    assert out["result"] == "dry-run"
    assert out["applied"] is False
    assert _tree_signature(fx.root) == before, (
        "recover without --apply must be zero-write")


# ---------------------------------------------------------------- CB-14


def test_cb14_state_awareness_client_neutral_and_tables_pinned():
    owner = _owner_text()
    assert not re.search(r"Feature \d{3}", owner), (
        "state-awareness.md must stay client-neutral")
    assert ".specify/specs/" not in owner, (
        "state-awareness.md must stay client-neutral (no spec paths)")
    assert "context_usage_ratio" not in owner
    assert _doc_table_rows(owner, "Derived Mapping") == DERIVED_MAPPING_ROWS
    assert _doc_table_rows(owner, "Stage Artifact Map") == STAGE_ARTIFACT_ROWS


def test_cb14_skill_hard_requirements_preserve_hr4_hr5_hr9_and_markers():
    skill = SKILL_MD.read_text(encoding="utf-8")
    hard = _section(skill, "Hard Requirements")
    items = _hard_items(hard)
    assert 4 in items and 5 in items and 9 in items
    assert ("每线状态文件在 U2 派发前、U3 终止判定时、U4 校验后、U5 停线时"
            "先写后动；续环与重入只认状态脊，不依赖会话记忆。") in items[4]
    assert ("U2 派发与首个 U3 监听窗口 MUST 在同一驱动回合内启动，"
            "只派发不监听属生命周期违规") in items[5]
    assert ("驱动者确须结束会话前 MUST 把状态脊写为 `stalled` 或 "
            "`reentry-required`") in items[5]
    assert "`check-spine` 在每次 U2 派发前与写 `stalled` 前运行" in items[5]
    assert "监听签名唯一" in items[9]
    assert '`--iter "<run_id>-w<NN>"`' in items[9]
    assert "连续两次监听命令不得字节相同" in items[9]
    for marker in ("监听签名唯一", "--iter",
                   "shared/declarations/facts/driver-stage-sequence.yaml#/statement",
                   "shared/declarations/facts/driver-completion-sentinels.yaml#/statement"):
        assert marker in skill, "expression compatibility marker missing: %r" % marker
