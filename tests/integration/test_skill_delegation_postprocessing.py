"""Integration guards for delegation-chain post-processing (C-49…C-53, SC-006).

Pinned test-function inventory: C-55 postprocessing module (4 functions). Existing engines
are driven in isolated temporary stores (module calls through the shared harness); no engine
schema, value domain or dedupe key is modified. Red-first: on the implement-entry tree the
owner page is absent; every test fails naming the missing subject rather than on an import,
syntax or fixture error.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import pytest

from tests.script_api import feedback_utils, load_engine_module, run_engine_in_process

pytestmark = pytest.mark.integration

ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/skill-delegation-definitions.md"
OWNER = ROOT / OWNER_REL
FEEDBACK = ROOT / "scripts/python/feedback-utils.py"
DETERMINATION = ROOT / "scripts/python/run-determination.py"
EXEC_QUANT = ROOT / "scripts/python/exec-quant.py"
STAGE_PROMPTS = ROOT / "skills/external/sdd-loop-driver/references/stage-prompts.md"
STATEFUL = ROOT / "shared/definitions/stateful-skill-definitions.md"
FEEDBACK_STEP = ROOT / "shared/workflow/feedback-step.md"
ARTIFACT_COMMIT = ROOT / "shared/workflow/artifact-commit-step.md"
PRE_ACTION = ROOT / "shared/definitions/pre-action-structure-review-definitions.md"

READ_ONLY_HASHES = {
    # stage-prompts re-measured 2026-12-23 (126 driver analyze wiring pointer)
    "skills/external/sdd-loop-driver/references/stage-prompts.md":
        "ee0447796782b0882341362106127b545a09f28ebe1b178b5288f2f1264cc0d7",
    "shared/definitions/stateful-skill-definitions.md":
        "ab5a496ba5bceca7fec041b58471c263e0ace537ddf72cfcccaf0c5742c767b9",
    "shared/workflow/feedback-step.md":
        "ed654053e5a2f9bfa356dc0ef96d11186e9c1e9da3e81eb71dfef3f3101817f8",
    "shared/workflow/artifact-commit-step.md":
        "23d7b067410e3e65edea410b8cec19c1a0f3be50777543229a899b11f0e46286",
    "shared/definitions/pre-action-structure-review-definitions.md":
        "284162a4d052192658ab660719dbd2145c985bceffa9e3ded3ba59eb0e43bdbd",
}

DETERMINATION_SCHEMA_KEYS = {
    "kind", "schema_version", "unit_id", "unit_type", "run_id", "feature",
    "feature_id", "determined_at", "settled_at", "complexity", "qualification",
    "axes", "provenance", "change_point", "passive_trigger",
}

FEATURE = "134-skill-delegation"
FEATURE_ID = "134"


@pytest.fixture
def ws(tmp_path: Path) -> Path:
    root = tmp_path / "ws"
    (root / ".specify" / "session").mkdir(parents=True)
    (root / ".specify" / "feedback").mkdir(parents=True)
    return root


def _require_owner() -> str:
    assert OWNER.is_file(), f"missing subject: {OWNER_REL}"
    return OWNER.read_text(encoding="utf-8")


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def _sentence_mentions(text: str, terms) -> bool:
    for sentence in re.split(r"(?<=[.!?。！？])\s*", _norm(text)):
        if all(re.search(term, sentence, re.IGNORECASE) for term in terms):
            return True
    return False


def _determine(ws: Path, unit_id: str, run_id: str, *, complexity: str = "complex",
               feature=None, feature_id=None, elapsed_ms: int = 1000):
    args = [
        "--json", "--action", "determine", "--workspace-root", str(ws),
        "--unit-id", unit_id, "--unit-type",
        "command" if unit_id.startswith("/") else "skill",
        "--run-id", run_id, "--complexity", complexity,
        "--qualification", "qualified", "--elapsed-ms", str(elapsed_ms),
    ]
    if feature is not None:
        args += ["--feature", feature]
    if feature_id is not None:
        args += ["--feature-id", feature_id]
    result = run_engine_in_process(DETERMINATION, args)
    payload = json.loads(result.stdout) if result.stdout.strip() else None
    return result, payload


def _record_feedback(ws: Path, unit_id: str, unit_type: str, run_id: str, *,
                     feature=None, feature_id=None):
    args = [
        "--action", "record", "--workspace-root", str(ws),
        "--unit-id", unit_id, "--unit-type", unit_type, "--run-id", run_id,
        "--review", "R", "--points", "P",
    ]
    if feature is not None:
        args += ["--feature", feature]
    if feature_id is not None:
        args += ["--feature-id", feature_id]
    result = run_engine_in_process(FEEDBACK, args)
    payload = json.loads(result.stdout) if result.stdout.strip() else None
    return result, payload


def _collect_exec_quant(ws: Path, unit_id: str, run_id: str):
    return run_engine_in_process(EXEC_QUANT, [
        "--workspace-root", str(ws), "--action", "collect",
        "--unit-id", unit_id, "--run-id", run_id,
    ])


def _determination_records(ws: Path):
    engine = load_engine_module(DETERMINATION)
    records = []
    for path in sorted((ws / ".specify" / "session").glob("*.md")):
        record = engine.parse_entry_body(path.read_text(encoding="utf-8"))
        if record is not None:
            records.append(record)
    return records


def _exec_quant_records(ws: Path):
    records_dir = ws / ".specify" / "exec-quant" / "records"
    if not records_dir.is_dir():
        return []
    return [
        json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(records_dir.glob("*.json"))
    ]


def test_per_unit_records_share_run_id_and_distinct_unit_ids(ws: Path):
    owner = _require_owner()
    assert "skill:<name>" in owner
    assert "feedback-step.md" in owner
    run_id = "run-chain-134-a"
    units = [("/speckit.review", "command"), ("skill:alpha", "skill"), ("skill:beta", "skill")]

    for unit_id, unit_type in units:
        det_result, det_payload = _determine(
            ws, unit_id, run_id, feature=FEATURE, feature_id=FEATURE_ID
        )
        assert det_result.returncode == 0, f"{det_result.stdout}\n{det_result.stderr}"
        assert det_payload["unit_id"] == unit_id
        assert det_payload["run_id"] == run_id
        fb_result, fb_payload = _record_feedback(
            ws, unit_id, unit_type, run_id, feature=FEATURE, feature_id=FEATURE_ID
        )
        assert fb_result.returncode == 0, f"{fb_result.stdout}\n{fb_result.stderr}"
        assert fb_payload["duplicate"] is False
        eq_result = _collect_exec_quant(ws, unit_id, run_id)
        assert eq_result.returncode == 0, f"{eq_result.stdout}\n{eq_result.stderr}"

    entries = feedback_utils.load_index(ws)["entries"]
    assert len(entries) == 3
    assert {entry["unit_id"] for entry in entries} == {unit for unit, _ in units}
    assert all(entry["run_id"] == run_id for entry in entries)
    assert all(entry["feature"] == FEATURE and entry["feature_id"] == FEATURE_ID
               for entry in entries)

    determinations = _determination_records(ws)
    assert len(determinations) == 3
    assert {record["unit_id"] for record in determinations} == {unit for unit, _ in units}
    assert all(record["run_id"] == run_id for record in determinations)
    assert all(record["feature"] == FEATURE and record["feature_id"] == FEATURE_ID
               for record in determinations)
    assert all(set(record) == DETERMINATION_SCHEMA_KEYS for record in determinations)

    exec_records = _exec_quant_records(ws)
    assert len(exec_records) == 3
    assert {record["unit_id"] for record in exec_records} == {unit for unit, _ in units}
    assert all(record["run_id"] == run_id for record in exec_records)
    assert {record["unit_type"] for record in exec_records
            if record["unit_id"].startswith("skill:")} == {"skill"}

    stores = {path.name for path in (ws / ".specify").iterdir() if path.is_dir()}
    assert stores <= {"session", "feedback", "exec-quant"}, (
        f"delegation added an unexpected store or record class: {sorted(stores)}"
    )


def test_duplicate_and_simple_unit_semantics(ws: Path):
    _require_owner()
    run_id = "run-dup-134"

    det1, payload1 = _determine(ws, "skill:alpha", run_id)
    assert det1.returncode == 0, f"{det1.stdout}\n{det1.stderr}"
    assert payload1.get("duplicate") is not True
    assert len(_determination_records(ws)) == 1
    det2, payload2 = _determine(ws, "skill:alpha", run_id)
    assert det2.returncode == 0
    assert payload2.get("duplicate") is True
    assert len(_determination_records(ws)) == 1

    fb1, fb_payload1 = _record_feedback(ws, "skill:alpha", "skill", run_id)
    assert fb1.returncode == 0, f"{fb1.stdout}\n{fb1.stderr}"
    assert fb_payload1["duplicate"] is False
    count = fb_payload1["count_since_submission"]
    fb2, fb_payload2 = _record_feedback(ws, "skill:alpha", "skill", run_id)
    assert fb2.returncode == 0
    assert fb_payload2["duplicate"] is True
    assert fb_payload2["count_since_submission"] == count
    assert len(list((ws / ".specify" / "feedback").glob("*.md"))) == 1

    eq1 = _collect_exec_quant(ws, "skill:alpha", run_id)
    assert eq1.returncode == 0, f"{eq1.stdout}\n{eq1.stderr}"
    assert len(_exec_quant_records(ws)) == 1
    eq2 = _collect_exec_quant(ws, "skill:alpha", run_id)
    assert eq2.returncode == 0
    assert "duplicate record" in eq2.stdout.lower()
    assert len(_exec_quant_records(ws)) == 1

    sessions_before = sorted(path.name for path in (ws / ".specify" / "session").glob("*.md"))
    simple_result, simple_payload = _determine(
        ws, "skill:beta", "run-simple-134", complexity="simple"
    )
    assert simple_result.returncode == 0, f"{simple_result.stdout}\n{simple_result.stderr}"
    assert simple_payload == {"skipped": "simple-unit"}
    sessions_after = sorted(path.name for path in (ws / ".specify" / "session").glob("*.md"))
    assert sessions_after == sessions_before


def test_feature_flags_and_readonly_deferred_pointer(ws: Path):
    owner = _require_owner()
    assert "WRAPUP-DEFERRED" in owner, "owner page must inherit the WRAPUP-DEFERRED rule"
    assert "stage-prompts.md" in owner, "owner page must point at the stage-prompts owner"
    assert re.search(r"Run Determination|Exec Quant|Feedback Record|三步", owner)
    assert re.search(r"only write surface|唯一写面", owner, re.IGNORECASE)
    assert _sentence_mentions(
        owner,
        [r"WRAPUP-DEFERRED", r"last line|最后一行|completion signal|完成信号"],
    ), "owner page must state the deferred line is the last line and not a completion signal"
    assert _sentence_mentions(
        owner,
        [r"WRAPUP-DEFERRED|补跑|backfill", r"before|放行|consume|消费|完成"],
    ), "owner page must state the deferred accounting is backfilled before release"

    stage = STAGE_PROMPTS.read_text(encoding="utf-8")
    assert "WRAPUP-DEFERRED:" in stage
    assert "只读" in stage and "唯一写面" in stage
    assert hashlib.sha256(STAGE_PROMPTS.read_bytes()).hexdigest() == \
        READ_ONLY_HASHES["skills/external/sdd-loop-driver/references/stage-prompts.md"]

    det_result, _ = _determine(
        ws, "skill:alpha", "run-feature-134", feature=FEATURE, feature_id=FEATURE_ID
    )
    assert det_result.returncode == 0, f"{det_result.stdout}\n{det_result.stderr}"
    fb_result, _ = _record_feedback(
        ws, "skill:alpha", "skill", "run-feature-134", feature=FEATURE, feature_id=FEATURE_ID
    )
    assert fb_result.returncode == 0, f"{fb_result.stdout}\n{fb_result.stderr}"

    determination = _determination_records(ws)[0]
    assert determination["feature"] == FEATURE
    assert determination["feature_id"] == FEATURE_ID
    entry = feedback_utils.load_index(ws)["entries"][0]
    assert entry["feature"] == FEATURE
    assert entry["feature_id"] == FEATURE_ID

    no_flag_det, _ = _determine(ws, "skill:beta", "run-nofeature")
    assert no_flag_det.returncode == 0
    no_flag_fb, _ = _record_feedback(ws, "skill:beta", "skill", "run-nofeature")
    assert no_flag_fb.returncode == 0
    records = {record["unit_id"]: record for record in _determination_records(ws)}
    assert records["skill:beta"]["feature"] is None
    assert records["skill:beta"]["feature_id"] is None
    entries = {item["unit_id"]: item for item in feedback_utils.load_index(ws)["entries"]}
    assert entries["skill:beta"]["feature"] == ""
    assert entries["skill:beta"]["feature_id"] == ""


def test_state_sync_and_single_owner_pointers():
    owner = _require_owner()
    stateful = STATEFUL.read_text(encoding="utf-8")
    state_sync_line = "STATE-SYNC: 当前技能有状态修改，需要进行同步"
    assert state_sync_line in stateful
    assert hashlib.sha256(STATEFUL.read_bytes()).hexdigest() == \
        READ_ONLY_HASHES["shared/definitions/stateful-skill-definitions.md"]
    assert hashlib.sha256(FEEDBACK_STEP.read_bytes()).hexdigest() == \
        READ_ONLY_HASHES["shared/workflow/feedback-step.md"]
    assert hashlib.sha256(ARTIFACT_COMMIT.read_bytes()).hexdigest() == \
        READ_ONLY_HASHES["shared/workflow/artifact-commit-step.md"]
    assert hashlib.sha256(PRE_ACTION.read_bytes()).hexdigest() == \
        READ_ONLY_HASHES["shared/definitions/pre-action-structure-review-definitions.md"]

    assert "STATE-SYNC" in owner
    assert "stateful-skill-definitions.md" in owner
    assert _sentence_mentions(
        owner,
        [r"STATE-SYNC", r"preserve|原样保留|verbatim|原样"],
    ), "owner page must state the caller preserves the STATE-SYNC notice line verbatim"
    assert _sentence_mentions(
        owner,
        [r"STATE-SYNC|notice|提示行", r"swallow|吞掉|drop"],
    ) or re.search(r"不吞掉|not swallow|never swallow", owner, re.IGNORECASE), (
        "owner page must prohibit swallowing the STATE-SYNC notice line"
    )
    assert re.search(r"不伪造|not fabricat|never fabricat", owner, re.IGNORECASE)

    for pointer in (
        "feedback-step.md",
        "probe-definitions.md",
        "artifact-commit-step.md",
        "stateful-skill-definitions.md",
        "nested-invocation.md",
        "pre-action-structure-review-definitions.md",
        "sync-mirrors.py",
    ):
        assert pointer in owner, f"owner page missing single-owner pointer: {pointer}"
    assert "skill:<name>" in owner
    assert re.search(r"skill:<name>", owner)
    assert re.search(r"Nesting rule|Nesting|嵌套规则", owner, re.IGNORECASE)
    assert re.search(r"probe|探针", owner, re.IGNORECASE)
    assert re.search(r"observer|journal", owner, re.IGNORECASE)
    assert re.search(
        r"no second (observer|journal|receipt)|不新增第二|no second|第二\s*(observer|journal)",
        owner,
        re.IGNORECASE,
    )
    assert re.search(
        r"pre-action-structure-review-definitions\.md", owner
    )
    assert re.search(
        r"(不同记录类|distinct record|separate record|no second.*structure|不写第二份)",
        owner,
        re.IGNORECASE,
    )
    assert _sentence_mentions(
        owner,
        [r"pre-action|结构评估|structure review", r"not|不|no second|不同|distinct|separate"],
    )
