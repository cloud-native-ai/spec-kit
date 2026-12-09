# T031 — stdio 通道单侧结算与定义源唯一性读数（two-channel settlement）

**Date (UTC)**: 2026-12-09
**Task**: T031（US4；blockedBy T028；FR-016、FR-017、FR-020）
**裁决前提**: 本线**协议通道不实现**；跨通道逐值比对属承载协议通道的后续特性的义务，本笔记如实记录「未执行 + 理由」，MUST NOT 以夹具替身冒充真实协议通道来满足它。

## (a) 同一夹具在 **stdio 通道**执行一次结算

- 夹具：`tests/fixtures/settlement/builders.py` 构造的 `completed` 尝试（C2 载体 `c2-subprocess`），**带六个通道附加字段**（`channel = stdio` 等），与「改前形态双胞胎」（同一记录、**不带**附加字段）对照。
- 「与变更前逐值一致」的比较基础：判定引擎与 `BASELINE` 逐字节相同（T029 的 `sha256` 读数），因此引擎对同一原始证据的结算与改前同一套；此外以不带附加字段的双胞胎直接演示同一读数。
- 复放命令：`/usr/bin/python3 .specify/.tmp/pkg4/t031/run.py`（脚本全文见下；输出全量落 `.specify/.tmp/pkg4/t031/output.txt`，本 note 逐字引用）。

### 脚本（逐字）

```python
"""T031 readings: one stdio-channel settlement + definition-source uniqueness count."""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

REPO = Path.cwd()
BUILDERS = REPO / "tests/fixtures/settlement/builders.py"
ENGINE = REPO / "scripts/python/role-edge-check.py"
TEST_MODULE = REPO / "tests/contract/test_carrier_and_settlement.py"
WORK = Path(".specify/.tmp/pkg4/t031/work")
CHANNEL = {
    "channel": "stdio",
    "channel_reason": "capability-unsupported",
    "channel_preference": "auto",
    "capability_reading": "unsupported",
    "capability_reason": "no-protocol-surface-declared",
    "capability_probe_ref": "stdio-seat.channel-probe.json",
}

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module

b = load(BUILDERS, "b")
m = load(TEST_MODULE, "carrier_module")


def settle(logs, root):
    state = root / "state"; teams = root / "teams"
    state.mkdir(parents=True, exist_ok=True); teams.mkdir(parents=True, exist_ok=True)
    proc = subprocess.run(
        [sys.executable, str(ENGINE), "--action", "settle", "--state-dir", str(state),
         "--teams-dir", str(teams), "--logs-dir", str(logs), "--registry-dir", str(root / "none")],
        capture_output=True, text=True, timeout=180)
    payload = json.loads(proc.stdout) if proc.stdout.strip() else None
    return proc.returncode, payload


def projection(row):
    claim = row["claim"]
    return {
        "verdict": row["verdict"], "class": row["class"], "detail": row["detail"],
        "consistent": row["consistent"], "legacy": row["legacy"],
        "claim": {"value": None if claim is None else claim["value"],
                  "mechanism": None if claim is None else claim["mechanism"]},
        "evidence_kinds": sorted(item["kind"] for item in row["evidence"]),
        "violations": sorted(item["kind"] for item in row["violations"]),
    }


def completed_fixture(logs, *, with_channel):
    overrides = dict(CHANNEL) if with_channel else {}
    b.write_attempt(logs, "stdio-seat", carrier="c2-subprocess", **overrides)
    b.write_end(logs, "stdio-seat", exit=0)
    b.write_status(logs, "stdio-seat", 0)
    b.write_live_log(logs, "stdio-seat", ["step one", "done"])
    (logs / "stdio-seat.return.txt").write_text("verified artifact\n", encoding="utf-8")
    b.write_claim(logs, "stdio-seat", value="completed", mechanism="return-record",
                  evidence=["stdio-seat.return.txt"])


import shutil
if WORK.exists():
    shutil.rmtree(WORK)
stdio_logs = WORK / "stdio" / "logs"; stdio_logs.mkdir(parents=True)
legacy_logs = WORK / "pre-change-twin" / "logs"; legacy_logs.mkdir(parents=True)
completed_fixture(stdio_logs, with_channel=True)
completed_fixture(legacy_logs, with_channel=False)

rc_stdio, payload_stdio = settle(stdio_logs, WORK / "stdio")
rc_twin, payload_twin = settle(legacy_logs, WORK / "pre-change-twin")
row_stdio = next(r for r in payload_stdio["findings"] if r["attempt_id"] == "stdio-seat")
row_twin = next(r for r in payload_twin["findings"] if r["attempt_id"] == "stdio-seat")
print("stdio settle rc:", rc_stdio, "| pre-change twin rc:", rc_twin)
print("stdio projection:", json.dumps(projection(row_stdio), ensure_ascii=False))
print("twin  projection:", json.dumps(projection(row_twin), ensure_ascii=False))
print("per-value identical (stdio vs pre-change twin):", projection(row_stdio) == projection(row_twin))
assert rc_stdio == 0 and rc_twin == 0
assert projection(row_stdio) == projection(row_twin)

# C-051 definition-source uniqueness over the change set (single discriminator: the
# committed contract module's classifier; no second copy of the rule).
change = m._change_set()
scanned = []
for rel in sorted(change):
    in_scope = any(rel.startswith(root + "/") for root in m.SCAN_ROOTS) or rel.startswith(".specify/")
    if not in_scope:
        continue
    if rel == m.OWNER_REL or m._record_exempt(rel) or m._mirror_identical(rel):
        continue
    scanned.append(rel)
offenders = [rel for rel in scanned
             if m._second_uplink_body_text((REPO / rel).read_text(encoding="utf-8", errors="ignore"))]
print("change-set files:", len(change))
print("scanned framework-delivery files in change set:", len(scanned))
for rel in scanned:
    print("  scanned:", rel)
print("second-definitional-body offenders:", offenders)
print("definition-source uniqueness count:", len(offenders))
assert offenders == []
# Reverse sample: the classifier detects a planted enumeration and ignores a pointer.
planted = ("Every return MUST carry the result or deliverable path, the evidence pointer(s), "
           "an explicit anomaly line, the concurrency reading triple and the returning executor's identity.")
deferred = ("The five-element uplink is owned by `shared/definitions/superagent-definitions.md` "
            "§ The super↔sub Protocol; this surface reaches it by pointer and does not own it.")
print("seeded second body detected:", m._second_uplink_body_text(planted))
print("pointer-style paragraph miscounted:", m._second_uplink_body_text(deferred))
assert m._second_uplink_body_text(planted) and not m._second_uplink_body_text(deferred)
print("ALL ASSERTIONS PASSED")
```

### 真实输出（逐字）

```
stdio settle rc: 0 | pre-change twin rc: 0
stdio projection: {"verdict": "completed", "class": "terminal", "detail": "verified-completion", "consistent": true, "legacy": false, "claim": {"value": "completed", "mechanism": "return-record"}, "evidence_kinds": ["claim", "start", "terminal", "terminal"], "violations": []}
twin  projection: {"verdict": "completed", "class": "terminal", "detail": "verified-completion", "consistent": true, "legacy": false, "claim": {"value": "completed", "mechanism": "return-record"}, "evidence_kinds": ["claim", "start", "terminal", "terminal"], "violations": []}
per-value identical (stdio vs pre-change twin): True
change-set files: 142
scanned framework-delivery files in change set: 9
  scanned: .specify/features.md
  scanned: .specify/features/122-super-sub-channel.md
  scanned: scripts/python/channel-probe.py
  scanned: shared/definitions/subagent-definitions.md
  scanned: skills/external/sdd-loop-driver/references/dispatch-recipes.md
  scanned: skills/external/sdd-loop-driver/scripts/stage-runner.sh
  scanned: skills/internal/create-team/scripts/dispatch.sh
  scanned: skills/internal/run-agent/SKILL.md
  scanned: skills/internal/run-agent/references/dispatch-preflight.md
second-definitional-body offenders: []
definition-source uniqueness count: 0
seeded second body detected: True
pointer-style paragraph miscounted: False
ALL ASSERTIONS PASSED
```

## (b) 定义源唯一性（C-051 的落地判据，SC-005 度量口径）

- 计数单位 = 文件；扫描范围 = `requirements.md` § Success Criteria 度量口径的 repo scan；计数文件集 = 该范围内属于变更集定义的路径；判别规则 = SC-005 的「上行五要素与四类消息第二份定义性正文」规则（与 SC-001 同构的 (a)(b)(c) 结构与例外集 (i)–(iv)）。判别器实现为已提交契约测试模块的 `_second_uplink_body_text` / `_record_exempt` / `_mirror_identical`（**不另立第二份判别逻辑**）。
- 读数：变更集文件 **142**，其中落在框架交付面（含 `.specify/` 运行时投影）的 **9** 个文件被逐段判别；**第二份定义性正文文件计数 = 0**；例外集生效项——逐字节相同的镜像副本按 (i) 排除、`.specify/specs/` 设计制品按 (iv) 排除、`tests/` 字面量按 (ii) 排除、带日期的记录（history / session / retention / archive / feedback / anchoring / teams / exec-quant / test-evidence）按 (iii) 排除。
- 反盲：种植的第二份正文被检出（`seeded second body detected: True`），让渡给 owner 页的指针段不被误计（`pointer-style paragraph miscounted: False`）。

## (c) 如实记录的「未执行」项

- **跨通道逐值比对：未执行**。理由：协议通道在本线不实现（`plan.md` § Decision Tensions T-001）；该比对是承载协议通道的后续特性的义务。本笔记未以夹具替身冒充真实协议通道——(a) 的夹具是**stdio 通道**上的结算，不是协议通道读数。
- **协议侧条件义务：未执行**。「未分类进度不得上行」「显式异常行不得被绕过」是协议通道上的行为性判据（`contracts/carrier-and-settlement.contract.md` C-051 的条件义务）；本线不执行，MUST NOT 以夹具替身验证。

**结论**：stdio 通道单侧结算值与所需正证据类型与改前逐值一致（`completed` / `terminal` / `start`+`terminal`×2+`claim`）；变更集内上行五要素与四类消息的第二份定义性正文文件计数 = 0；两项未执行项及理由已如实记录（SC-005 的定义源唯一性与单侧读数成立）。