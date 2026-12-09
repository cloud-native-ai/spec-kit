# T030 — 附加字段被引擎忽略读数（additive fields vs engine）

**Date (UTC)**: 2026-12-09
**Task**: T030（US4；blockedBy T028/T022/T023；FR-004、FR-016、FR-020）
**判据（C-049）**: 同一 attempt 记录在加入通道附加字段前后各跑一次 `python3 scripts/python/role-edge-check.py --action settle`，结算值与所需正证据类型逐值一致；逆样本（把附加字段写进 `attempt_id` / `parent_identity` / `started_at` 之一）使断言转红。
**夹具**: `tests/fixtures/settlement/builders.py`（只读消费；与既有结算契约测试同一 owner 的夹具构造器）。脚本与原始输出落在被忽略的临时根 `.specify/.tmp/pkg4/t030/`（`run.py` / `output.txt`），note 内嵌脚本全文使读数可复算。

## 复放脚本（逐字）

```python
"""T030: same attempt record ± the six channel additive fields, settled twice.

Read-only engine; fixtures built in a temp tree from tests/fixtures/settlement/builders.py.
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

REPO = Path.cwd()
BUILDERS = REPO / "tests/fixtures/settlement/builders.py"
ENGINE = REPO / "scripts/python/role-edge-check.py"
WORK = Path(".specify/.tmp/pkg4/t030/work")
CHANNEL_FIELDS = {
    "channel": "stdio",
    "channel_reason": "capability-unsupported",
    "channel_preference": "auto",
    "capability_reading": "unsupported",
    "capability_reason": "no-protocol-surface-declared",
    "capability_probe_ref": "seat-a.channel-probe.json",
}

spec = importlib.util.spec_from_file_location("b", str(BUILDERS))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)


def settle(logs: Path, root: Path):
    state = root / "state"; teams = root / "teams"
    state.mkdir(parents=True, exist_ok=True); teams.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        [sys.executable, str(ENGINE), "--action", "settle",
         "--state-dir", str(state), "--teams-dir", str(teams),
         "--logs-dir", str(logs), "--registry-dir", str(root / "none")],
        capture_output=True, text=True, timeout=180,
    )
    payload = json.loads(proc.stdout) if proc.stdout.strip() else None
    return proc.returncode, payload


def projection(row):
    claim = row["claim"]
    return {
        "verdict": row["verdict"], "class": row["class"],
        "consistent": row["consistent"], "legacy": row["legacy"],
        "detail": row["detail"],
        "claim_value": None if claim is None else claim["value"],
        "claim_mechanism": None if claim is None else claim["mechanism"],
        "evidence_kinds": sorted(item["kind"] for item in row["evidence"]),
        "violations": sorted(item["kind"] for item in row["violations"]),
    }


def make_completed(logs: Path, label: str, *, with_channel: bool):
    overrides = dict(CHANNEL_FIELDS) if with_channel else {}
    b.write_attempt(logs, label, **overrides)
    b.write_end(logs, label, exit=0)
    b.write_status(logs, label, 0)
    b.write_live_log(logs, label, ["step one", "done"])
    (logs / f"{label}.return.txt").write_text("verified artifact\n", encoding="utf-8")
    b.write_claim(logs, label, value="completed", mechanism="return-record",
                  evidence=[f"{label}.return.txt"])


import shutil
if WORK.exists():
    shutil.rmtree(WORK)

before_root = WORK / "before"; before_logs = before_root / "logs"; before_logs.mkdir(parents=True)
after_root = WORK / "after"; after_logs = after_root / "logs"; after_logs.mkdir(parents=True)
make_completed(before_logs, "same-attempt", with_channel=False)
make_completed(after_logs, "same-attempt", with_channel=True)

before_attempt = json.loads((before_logs / "same-attempt.attempt").read_text())
after_attempt = json.loads((after_logs / "same-attempt.attempt").read_text())
print("before attempt keys:", list(before_attempt))
print("after  attempt keys:", list(after_attempt))
print("required three fields unchanged:",
      all(before_attempt[f] == after_attempt[f] for f in ("attempt_id", "parent_identity", "started_at")))

rc_b, payload_b = settle(before_logs, before_root)
rc_a, payload_a = settle(after_logs, after_root)
row_b = next(row for row in payload_b["findings"] if row["attempt_id"] == "same-attempt")
row_a = next(row for row in payload_a["findings"] if row["attempt_id"] == "same-attempt")
print("settle rc before/after:", rc_b, rc_a)
print("projection before:", json.dumps(projection(row_b), ensure_ascii=False))
print("projection after :", json.dumps(projection(row_a), ensure_ascii=False))
print("per-value reading identical:", projection(row_b) == projection(row_a))
assert projection(row_b) == projection(row_a)

# Inverse sample: a writer bug writes a channel value INTO one of the three required
# fields (started_at). The reading must change; the equality assertion above would be red.
inv_root = WORK / "inverse"; inv_logs = inv_root / "logs"; inv_logs.mkdir(parents=True)
b.write_attempt(inv_logs, "same-attempt", carrier="c3-team-seat",
                started_at=b.now_iso(), wait_deadline_s=3600)
b.write_live_log(inv_logs, "same-attempt", ["step one"])
rc_c, payload_c = settle(inv_logs, inv_root)
row_c = next(row for row in payload_c["findings"] if row["attempt_id"] == "same-attempt")
print("control (clean started_at) verdict:", row_c["verdict"], row_c["detail"])

bad_root = WORK / "inverse-bad"; bad_logs = bad_root / "logs"; bad_logs.mkdir(parents=True)
b.write_attempt(bad_logs, "same-attempt", carrier="c3-team-seat",
                started_at="capability-supported", wait_deadline_s=3600)
b.write_live_log(bad_logs, "same-attempt", ["step one"])
rc_d, payload_d = settle(bad_logs, bad_root)
row_d = next(row for row in payload_d["findings"] if row["attempt_id"] == "same-attempt")
print("inverse (channel value in started_at) verdict:", row_d["verdict"], row_d["detail"])
print("inverse projection differs from control:", projection(row_c) != projection(row_d))
assert projection(row_c) != projection(row_d)
print("ALL ASSERTIONS PASSED")
```

## 真实输出（逐字）

```
before attempt keys: ['settlement_version', 'attempt_id', 'carrier', 'parent_identity', 'started_at', 'contract']
after  attempt keys: ['settlement_version', 'attempt_id', 'carrier', 'parent_identity', 'started_at', 'contract', 'channel', 'channel_reason', 'channel_preference', 'capability_reading', 'capability_reason', 'capability_probe_ref']
required three fields unchanged: True
settle rc before/after: 0 0
projection before: {"verdict": "completed", "class": "terminal", "consistent": true, "legacy": false, "detail": "verified-completion", "claim_value": "completed", "claim_mechanism": "return-record", "evidence_kinds": ["claim", "start", "terminal", "terminal"], "violations": []}
projection after : {"verdict": "completed", "class": "terminal", "consistent": true, "legacy": false, "detail": "verified-completion", "claim_value": "completed", "claim_mechanism": "return-record", "evidence_kinds": ["claim", "start", "terminal", "terminal"], "violations": []}
per-value reading identical: True
control (clean started_at) verdict: running return-channel-open
inverse (channel value in started_at) verdict: silent-end deadline-passed
inverse projection differs from control: True
ALL ASSERTIONS PASSED
```

## 断言与结论

- 六个通道附加字段只**追加**在既有记录尾部；三个必备字段（`attempt_id` / `parent_identity` / `started_at`）的集合、顺序与取值前后不变（`required three fields unchanged: True`）。
- 同一记录加/不加附加字段两次结算：结算值（`completed`）、所需正证据类型（`start`、`terminal`×2、`claim`）、类、一致性与违例集合**逐值相同**（`per-value reading identical: True`）。
- 逆样本（把通道值 `capability-supported` 写进必备字段 `started_at`）使同一投影断言可区分地与对照不同（`running`/`return-channel-open` → `silent-end`/`deadline-passed`），证明断言不盲。

**结论**：C-049 成立——判定引擎忽略通道附加字段；该效应的机械断言形态由 `tests/contract/test_carrier_and_settlement.py::test_additive_fields_ignored_by_engine` 在唯一入口承载。