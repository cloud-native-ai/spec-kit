"""Contract guard: efficiency retrospective closure checker, deliverables and registration (Feature 139).

Covers `contracts/scope-and-records.contract.md` C-01…C-14, `contracts/routing-and-deliverables.contract.md`
C-15…C-25, and `contracts/closure-and-concurrency.contract.md` C-27…C-32/C-38:
the deterministic read-only closure checker `scripts/python/retrospective-closure-check.py`
(script interface, JSON envelope, V-01…V-20 closed check set, runtime owner parsing with
no embedded closed-set constants), valid/tampered fixture bundles across all three
deliverable segments (A retrospective, B verdict, C disposition), and the framework-map
`Efficiency retrospective carrier` registration row shape/client-neutrality.

The guard is created red-first (T005): it fails until the closure checker and the
framework-map row land. All fixtures are self-contained trees under pytest's tmp_path.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
SPEC_REL = ".specify/specs/139-efficiency-retrospective"
REQUIREMENTS_SOURCE = ROOT / SPEC_REL / "requirements.md"
SCRIPT_REL = "scripts/python/retrospective-closure-check.py"
FRAMEWORK_MAP_REL = "shared/definitions/framework-map.md"
FRAMEWORK_MAP_MIRROR_REL = ".specify/shared/definitions/framework-map.md"
CLUE_SPINE_PATH = "/storage/project/cloud-native-ai/spec-kit/.specify/state/138-agent-support-rebalance.md"
AS_OF = "2026-12-24"
HANDOFF_PATH = ".specify/specs/139-efficiency-retrospective/disposition/delivery-index.md"
FIXTURE_SPEC_PATH = ".specify/specs/139-efficiency-retrospective"


def _script_path() -> Path:
    path = ROOT / SCRIPT_REL
    assert path.is_file(), f"missing subject: {SCRIPT_REL}"
    return path


def _run_script(spec_dir: Path, repo: Path, *extra: str) -> subprocess.CompletedProcess:
    cmd = [
        sys.executable, str(_script_path()),
        "--spec-dir", str(spec_dir), "--repo", str(repo), *extra,
    ]
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(ROOT))


def _run_json(spec_dir: Path, repo: Path, *extra: str):
    proc = _run_script(spec_dir, repo, "--json", *extra)
    stdout = proc.stdout.decode("utf-8", "replace")
    stderr = proc.stderr.decode("utf-8", "replace")
    envelope = None
    if stdout.strip():
        try:
            envelope = json.loads(stdout)
        except ValueError:
            envelope = None
    return proc, envelope, stdout + stderr


def _assert_pass(spec_dir: Path, repo: Path, *extra: str):
    proc, envelope, raw = _run_json(spec_dir, repo, *extra)
    assert proc.returncode == 0, f"expected rc 0, got {proc.returncode}: {raw[:800]}"
    assert isinstance(envelope, dict), f"missing JSON envelope: {raw[:800]}"
    assert envelope.get("action") == "check", envelope
    assert envelope.get("decision") == "pass", envelope
    assert envelope.get("findings") == [], envelope.get("findings")
    measured = envelope.get("measured")
    assert isinstance(measured, dict), envelope
    for key in ("records", "in_scope_specs", "verdicts", "disposition", "repair_entries", "gap_count"):
        assert key in measured, f"measured missing {key}: {measured}"
    assert envelope.get("checked_at"), envelope
    return envelope


def _assert_block(spec_dir: Path, repo: Path, *expected_rules: str):
    proc, envelope, raw = _run_json(spec_dir, repo)
    assert proc.returncode == 1, f"expected rc 1, got {proc.returncode}: {raw[:800]}"
    assert isinstance(envelope, dict), f"missing JSON envelope: {raw[:800]}"
    assert envelope.get("action") == "check", envelope
    assert envelope.get("decision") == "block", envelope
    findings = envelope.get("findings")
    assert isinstance(findings, list) and findings, f"no findings: {raw[:800]}"
    for finding in findings:
        for key in ("rule", "severity", "detail", "path"):
            assert key in finding, f"finding missing {key}: {finding}"
        assert isinstance(finding["rule"], str) and finding["rule"], finding
    rules = {finding["rule"] for finding in findings}
    for expected in expected_rules:
        assert expected in rules, (
            f"expected finding {expected!r}; got {sorted(rules)}; raw={raw[:800]}")
    return envelope


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _dump(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _pointer(source: str, locator: str, reading: str) -> dict:
    return {"source": source, "locator": locator, "reading": reading, "as_of": AS_OF}


def _blocking_re():
    path = ROOT / "scripts" / "python" / "scan-confirmation-gates.py"
    assert path.is_file(), "missing subject: scripts/python/scan-confirmation-gates.py"
    spec = importlib.util.spec_from_file_location("scan_confirmation_gates_139", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.BLOCKING_RE


# --------------------------------------------------------------------------- #
# Fixture bundle builder (valid for both repair-triggered and re-exam-triggered)
# --------------------------------------------------------------------------- #

def _build_bundle(tmp_path: Path, mode: str = "repair"):
    assert mode in ("repair", "reexam")
    repo = tmp_path / "fixture-repo"
    spec_dir = repo / SPEC_REL
    for rel in (
        ".specify/specs/035-token-efficiency",
        ".specify/specs/044-reduce-confirmation-flows",
        ".specify/specs/060-decompose-subagent-dispatch",
        ".specify/archive/specs/066-loop-state-awareness-a",
        ".specify/exec-quant/records",
        ".specify/session",
        ".specify/feedback",
        ".specify/retention/closeout",
        ".specify/evidence",
        "shared/definitions",
    ):
        (repo / rel).mkdir(parents=True, exist_ok=True)
    for rel in (
        ".specify/specs/035-token-efficiency/requirements.md",
        ".specify/specs/044-reduce-confirmation-flows/requirements.md",
        ".specify/specs/060-decompose-subagent-dispatch/requirements.md",
        ".specify/archive/specs/066-loop-state-awareness-a/requirements.md",
        "shared/definitions/framework-map.md",
    ):
        _write(repo / rel, "# fixture subject\n")
    for rel in (
        ".specify/exec-quant/records/.keep",
        ".specify/session/.keep",
        ".specify/feedback/.keep",
        ".specify/retention/closeout/.keep",
        ".specify/evidence/.keep",
    ):
        _write(repo / rel, "")
    assert REQUIREMENTS_SOURCE.is_file(), f"missing subject: {REQUIREMENTS_SOURCE}"
    spec_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(REQUIREMENTS_SOURCE, spec_dir / "requirements.md")
    _write(spec_dir / "test-evidence/closure-check.json",
           '{"action": "check", "decision": "pass", "findings": []}\n')

    _write(
        spec_dir / "retrospective/scope-decision-2026-12-24.md",
        "\n".join([
            "# Scope Decision Table — fixture (2026-12-24)",
            "",
            "**Baseline counts**: candidates=4 active=3 archive=1 in=3 in_active=2 in_archive=1 out=1",
            "",
            "| spec_dir | location | decision | criterion | dimension | rationale |",
            "|----------|----------|----------|-----------|-----------|-----------|",
            "| `035-token-efficiency` | active | IN | I-A | D1 | fixture rationale one |",
            "| `044-reduce-confirmation-flows` | active | IN | I-A | D5 | fixture rationale two |",
            "| `066-loop-state-awareness-a` | archive | IN | I-B | D6 | fixture rationale three |",
            "| `060-decompose-subagent-dispatch` | active | OUT | O-2 | - | fixture rationale four |",
        ]) + "\n",
    )

    claim_035 = _pointer(".specify/specs/035-token-efficiency/requirements.md", "FR-001", "fixture claim reading")
    claim_044 = _pointer(".specify/specs/044-reduce-confirmation-flows/requirements.md", "FR-001", "fixture claim reading")
    claim_066 = _pointer(".specify/archive/specs/066-loop-state-awareness-a/requirements.md", "FR-001", "fixture claim reading")
    static_pointer = _pointer("shared/definitions/framework-map.md", "fixture-row", "fixture static counter reading")
    runtime_pointer = _pointer(".specify/exec-quant/records", "fixture-run-1", "fixture recorded run")

    repairability_035 = "repairable" if mode == "repair" else "non_repairable"
    repair_reason_035 = None if mode == "repair" else "structural-redesign"

    record_035 = {
        "schema": "efficiency-retrospective.mechanism/v1",
        "key": "035-token-efficiency#M-01",
        "source_spec": "035-token-efficiency",
        "mechanism_id": "M-01",
        "dimension": ["D1"],
        "criterion": "I-A",
        "claim": {"summary": "fixture claim summary", "pointer": claim_035},
        "landed": {"status": "partial", "summary": "fixture landed summary", "pointer": static_pointer},
        "runtime_evidence": {"status": "not-applicable", "summary": None, "pointer": None},
        "verdict": "not_effective",
        "mismatch_kind": "unwired",
        "repairability": repairability_035,
        "repair_reason": repair_reason_035,
        "claim_pointer": claim_035,
        "counter_pointer": static_pointer,
        "gap": None,
        "lineage": None,
        "as_of": AS_OF,
    }
    gap_044 = {
        "gap_reason": "no-record",
        "gap_location": ".specify/exec-quant/records",
        "unblock": "record the runtime run",
    }
    record_044 = {
        "schema": "efficiency-retrospective.mechanism/v1",
        "key": "044-reduce-confirmation-flows#M-01",
        "source_spec": "044-reduce-confirmation-flows",
        "mechanism_id": "M-01",
        "dimension": ["D5"],
        "criterion": "I-A",
        "claim": {"summary": "fixture claim summary", "pointer": claim_044},
        "landed": {"status": "landed", "summary": "fixture landed summary", "pointer": static_pointer},
        "runtime_evidence": {"status": "gap", "summary": "no runtime record", "pointer": None},
        "verdict": "not_evaluated",
        "mismatch_kind": "paper-only",
        "repairability": "not_applicable",
        "repair_reason": None,
        "claim_pointer": claim_044,
        "counter_pointer": static_pointer,
        "gap": gap_044,
        "lineage": None,
        "as_of": AS_OF,
    }
    record_066 = {
        "schema": "efficiency-retrospective.mechanism/v1",
        "key": "066-loop-state-awareness-a#M-01",
        "source_spec": "066-loop-state-awareness-a",
        "mechanism_id": "M-01",
        "dimension": ["D6"],
        "criterion": "I-B",
        "claim": {"summary": "fixture claim summary", "pointer": claim_066},
        "landed": {"status": "landed", "summary": "fixture landed summary", "pointer": static_pointer},
        "runtime_evidence": {"status": "pointer", "summary": "fixture runtime evidence", "pointer": runtime_pointer},
        "verdict": "effective",
        "mismatch_kind": "none",
        "repairability": "not_applicable",
        "repair_reason": None,
        "claim_pointer": None,
        "counter_pointer": None,
        "gap": None,
        "lineage": None,
        "as_of": AS_OF,
    }
    for record in (record_035, record_044, record_066):
        _dump(spec_dir / "retrospective/records" / (record["key"].replace("#", "__") + ".json"), record)

    _dump(spec_dir / "retrospective/evidence-gaps.json", {
        "schema": "efficiency-retrospective.evidence-gaps/v1",
        "as_of": AS_OF,
        "gaps": [{"key": "044-reduce-confirmation-flows#M-01", **gap_044}],
    })

    subclaim_sources = (
        ("unwired", ".specify/exec-quant/records", "fixture-u"),
        ("default-off", ".specify/session", "fixture-d"),
        ("no-measurement", ".specify/feedback", "fixture-n"),
        ("repair-or-reexamine-suggestion", ".specify/retention/closeout", "fixture-r"),
    )
    _dump(spec_dir / "retrospective/clue-reverification-2026-12-24.json", {
        "schema": "efficiency-retrospective.clue-reverification/v1",
        "as_of": AS_OF,
        "clue_pointer": _pointer(CLUE_SPINE_PATH, "380", "fixture historical clue reading"),
        "outcome": "confirmed",
        "subclaims": [
            {
                "id": subclaim_id,
                "claim": "fixture subclaim " + subclaim_id,
                "finding": "supported",
                "conclusion_pointer": _pointer(source, locator, "fixture independent reading " + subclaim_id),
            }
            for subclaim_id, source, locator in subclaim_sources
        ],
    })

    _dump(spec_dir / "retrospective/concurrency-record.json", {
        "schema": "efficiency-retrospective.concurrency/v1",
        "as_of": AS_OF,
        "split_key": "dimension",
        "units": [
            {
                "unit_id": "unit-1",
                "dimensions": ["D1", "D5"],
                "specs": ["035-token-efficiency", "044-reduce-confirmation-flows"],
                "ownership": "fixture read-only seat 1",
                "write_surface": "read-only-return",
                "requested": 1,
                "effective": 1,
                "effective_reason": "fixture single unit",
                "serial_reason": None,
            },
            {
                "unit_id": "unit-2",
                "dimensions": ["D6"],
                "specs": ["066-loop-state-awareness-a"],
                "ownership": "fixture read-only seat 2",
                "write_surface": "read-only-return",
                "requested": 1,
                "effective": 1,
                "effective_reason": "fixture single unit",
                "serial_reason": None,
            },
        ],
        "merge": {"order_independent": True, "duplicate_keys": 0, "unique_keys": 3, "conflicts": []},
        "stage_reading": {
            "requested": 2,
            "effective": 2,
            "effective_reason": "fixture two read-only units",
            "serial_reason": None,
        },
    })

    keys = sorted(record["key"] for record in (record_035, record_044, record_066))
    keys_sha256 = hashlib.sha256("\n".join(keys).encode("utf-8")).hexdigest()
    if mode == "repair":
        F = ["035-token-efficiency#M-01"]
        F_rep = ["035-token-efficiency#M-01"]
        F_non = []
        disposition = "repair"
        branch_order = ["repair"]
        branches = {
            "repair": {"status": "triggered", "reason": "fixture repairable failure present"},
            "re-examine": {"status": "not-triggered", "reason": "fixture: F_rep nonempty and F_non empty"},
        }
    else:
        F = ["035-token-efficiency#M-01"]
        F_rep = []
        F_non = ["035-token-efficiency#M-01"]
        disposition = "re-examine"
        branch_order = ["re-examine"]
        branches = {
            "repair": {"status": "not-triggered", "reason": "fixture: no repairable failure"},
            "re-examine": {"status": "triggered", "reason": "fixture: non-repairable failure with empty F_rep"},
        }
    _dump(spec_dir / "verdict/routing.json", {
        "schema": "efficiency-retrospective.routing/v1",
        "as_of": AS_OF,
        "disposition": disposition,
        "F": F,
        "F_rep": F_rep,
        "F_non": F_non,
        "F_not_evaluated": ["044-reduce-confirmation-flows#M-01"],
        "gap_count": 1,
        "rules": {
            "failure": "verdict(m) in {not_effective, partially_effective}",
            "F_rep": "failure(m) and repairability(m) == repairable",
            "F_non": "failure(m) and repairability(m) == non_repairable",
            "predicate_owner": "requirements.md § 分类取值与谓词",
        },
        "input": {"record_count": 3, "keys_sha256": keys_sha256, "in_scope_specs": 3},
        "branch_order": branch_order,
        "branches": branches,
    })

    repair_status = branches["repair"]["status"]
    reexam_status = branches["re-examine"]["status"]
    _write(spec_dir / "verdict/verdict-summary.md", "\n".join([
        "# Verdict Summary — fixture (2026-12-24)",
        "",
        "- disposition: " + disposition,
        "- gap_count=1",
        "- Evidence gaps: `retrospective/evidence-gaps.json`",
        "- Branches: repair=%s; re-examine=%s" % (repair_status, reexam_status),
    ]) + "\n")

    repair_dir = spec_dir / "disposition/repair-requirements"
    repair_dir.mkdir(parents=True, exist_ok=True)
    reexam_path = spec_dir / "disposition/reexamination-report-2026-12-24.md"
    if mode == "repair":
        _write(repair_dir / "index.md", "\n".join([
            "status: triggered",
            "| key | file |",
            "|-----|------|",
            "| 035-token-efficiency#M-01 | 035-token-efficiency__M-01.md |",
        ]) + "\n")
        _write(repair_dir / "035-token-efficiency__M-01.md", "\n".join([
            "- **source_spec**: 035-token-efficiency",
            "- **claim_pointer**: source=.specify/specs/035-token-efficiency/requirements.md; locator=FR-001; reading=fixture claim reading; as_of=2026-12-24",
            "- **failure_evidence**: verdict=not_effective; mismatch_kind=unwired; counter_pointer=source=shared/definitions/framework-map.md; locator=fixture-row; reading=fixture static counter reading; as_of=2026-12-24",
            "- **target_behavior**: fixture target behavior",
            "- **acceptance_criteria**: fixture acceptance criteria",
            "- **affected_surfaces**: shared/definitions/framework-map.md",
            "- **handoff**: " + HANDOFF_PATH,
        ]) + "\n")
        _write(reexam_path, "\n".join([
            "**status**: not-triggered",
            "**reason**: fixture: no re-examination trigger",
        ]) + "\n")
    else:
        _write(repair_dir / "index.md", "\n".join([
            "status: not-triggered",
            "reason: fixture: no repairable failure",
        ]) + "\n")
        _write(reexam_path, "\n".join([
            "**status**: triggered",
            "**feasibility**: viable-with-conditions",
            "**conditions**: fixture condition item",
            "",
            "## (a) 实测成本分布与证据",
            "fixture cost evidence for section a",
            "",
            "## (b) 合理性评估",
            "fixture rationality assessment for section b",
            "",
            "## (c) 可行性判断",
            "fixture feasibility judgement for section c",
            "",
            "## (d) 必要改造路线",
            "- candidate-1: expected benefit=fixture benefit; risk/tradeoff=fixture risk; evidence status=not_evaluated; verification=fixture verification",
            "",
            "## 断言—证据映射",
            "| assertion | evidence | status |",
            "|-----------|----------|--------|",
            "| fixture assertion | `%s/verdict/routing.json` | supported |" % FIXTURE_SPEC_PATH,
        ]) + "\n")

    _write(spec_dir / "disposition/delivery-index.md", "\n".join([
        "# Delivery Index — fixture",
        "",
        "| segment | artifacts | verification evidence |",
        "|---------|-----------|----------------------|",
        "| A | `%s/retrospective/scope-decision-2026-12-24.md`, `%s/retrospective/records/`, `%s/retrospective/evidence-gaps.json`, `%s/retrospective/clue-reverification-2026-12-24.json`, `%s/retrospective/concurrency-record.json` | `%s/test-evidence/closure-check.json` |"
        % ((FIXTURE_SPEC_PATH,) * 6),
        "| B | `%s/verdict/routing.json`, `%s/verdict/verdict-summary.md` | `%s/test-evidence/closure-check.json` |"
        % ((FIXTURE_SPEC_PATH,) * 3),
        "| C | `%s/disposition/repair-requirements/`, `%s/disposition/reexamination-report-2026-12-24.md`, `%s/disposition/delivery-index.md` | `%s/test-evidence/closure-check.json` |"
        % ((FIXTURE_SPEC_PATH,) * 4),
        "",
        "Evidence gaps: `%s/retrospective/evidence-gaps.json`; gap_count=1" % FIXTURE_SPEC_PATH,
        "Branches: repair=%s; re-examine=%s" % (repair_status, reexam_status),
    ]) + "\n")
    return repo, spec_dir


# --------------------------------------------------------------------------- #
# Script interface (C-27, C-28) — keyword: script
# --------------------------------------------------------------------------- #

def test_script_interface_help_version_and_unknown_option(tmp_path):
    script = _script_path()
    help_bodies = {}
    for flag in ("-h", "--help"):
        proc = subprocess.run(
            [sys.executable, str(script), flag],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(ROOT))
        assert proc.returncode == 0, (
            f"{flag} rc={proc.returncode}: {proc.stderr.decode('utf-8', 'replace')[:400]}")
        body = (proc.stdout + proc.stderr).decode("utf-8", "replace").lower()
        for label in ("usage", "options", "side-effects", "exit-codes"):
            assert label in body, f"{flag}: help must carry {label!r}: {body[:600]}"
        help_bodies[flag] = proc.stdout
    assert help_bodies["-h"] == help_bodies["--help"], "-h and --help must print the same body"

    proc = subprocess.run(
        [sys.executable, str(script), "--version"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(ROOT))
    assert proc.returncode == 0, proc.stderr.decode("utf-8", "replace")[:400]
    lines = proc.stdout.decode("utf-8", "replace").strip().splitlines()
    assert len(lines) == 1, f"--version must print exactly one line: {lines}"
    assert re.match(r"^retrospective-closure-check\.py \S+$", lines[0]), lines[0]

    proc = subprocess.run(
        [sys.executable, str(script), "--definitely-undeclared-option"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(ROOT))
    assert proc.returncode == 2, f"undeclared option must exit 2, got {proc.returncode}"

    proc = subprocess.run(
        [sys.executable, str(script), "--json"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(ROOT))
    assert proc.returncode == 2, f"missing --spec-dir must exit 2, got {proc.returncode}"

    proc = subprocess.run(
        [sys.executable, str(script), "--spec-dir", str(tmp_path / "missing"), "--json"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(ROOT))
    assert proc.returncode == 2, f"nonexistent --spec-dir must exit 2, got {proc.returncode}"


def test_script_valid_bundle_passes_with_all_deliverable_segments(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "case")
    envelope = _assert_pass(spec_dir, repo)
    measured = envelope["measured"]
    assert measured.get("records") == 3, measured
    assert measured.get("in_scope_specs") == 3, measured
    assert measured.get("disposition") == "repair", measured
    assert measured.get("repair_entries") == 1, measured
    assert measured.get("gap_count") == 1, measured

    out_file = tmp_path / "envelope.json"
    envelope2 = _assert_pass(spec_dir, repo, "--json-out", str(out_file))
    assert out_file.is_file(), "--json-out must write the envelope file"
    file_payload = json.loads(out_file.read_text(encoding="utf-8"))
    assert file_payload["action"] == "check"
    assert file_payload["decision"] == envelope2["decision"] == "pass"
    assert file_payload["findings"] == envelope2["findings"] == []
    assert file_payload["measured"] == envelope2["measured"]

    proc = _run_script(spec_dir, repo)
    assert proc.returncode == 0, proc.stdout.decode("utf-8", "replace")[:400]
    text_out = proc.stdout.decode("utf-8", "replace")
    assert "retrospective-closure-check: decision=pass findings=0" in text_out, text_out[:400]

    again = _assert_pass(spec_dir, repo)
    assert again["decision"] == envelope["decision"]
    assert again["findings"] == envelope["findings"]


def test_script_owner_domain_mutation_flips_decision_and_no_embedded_closed_sets(tmp_path):
    script = _script_path()
    source = script.read_text(encoding="utf-8")
    forbidden = (
        "partially_effective", "wired-not-activated", "activated-no-effect",
        "paper-only", "non_repairable", "structural-redesign", "cost-exceeds-benefit",
        "no-identifiable-mechanism", "repair-then-re-examine", "partially_confirmed",
        "viable-with-conditions", "not-viable", "record-incomplete",
        "not-recomputable", "store-unreachable",
    )
    hits = [token for token in forbidden if token in source]
    assert not hits, (
        f"script embeds closed-set constants {hits}; owner domains must be parsed at runtime")

    # 1) drop `effective` from the verdict closed-domain owner row -> valid bundle flips to block
    repo, spec_dir = _build_bundle(tmp_path / "domain")
    _assert_pass(spec_dir, repo)
    requirements = spec_dir / "requirements.md"
    lines = requirements.read_text(encoding="utf-8").splitlines()
    changed = 0
    for index, line in enumerate(lines):
        if "判定 `verdict`" in line and "`effective`" in line:
            lines[index] = line.replace("`effective`", "`effective_renamed`", 1)
            changed += 1
            break
    assert changed == 1, "fixture requirements.md must carry the verdict closed-domain row"
    requirements.write_text("\n".join(lines) + "\n", encoding="utf-8")
    _assert_block(spec_dir, repo, "record-domain-invalid")

    # 2) mutate the legal pairing table: effective no longer pairs with none
    repo, spec_dir = _build_bundle(tmp_path / "pairing")
    _assert_pass(spec_dir, repo)
    requirements = spec_dir / "requirements.md"
    lines = requirements.read_text(encoding="utf-8").splitlines()
    changed = 0
    for index, line in enumerate(lines):
        if re.match(r"^\|\s*`effective`\s*\|\s*`none`\s*\|\s*$", line):
            lines[index] = line.replace("`none`", "`unwired`", 1)
            changed += 1
            break
    assert changed == 1, "fixture requirements.md must carry the effective-none pairing row"
    requirements.write_text("\n".join(lines) + "\n", encoding="utf-8")
    _assert_block(spec_dir, repo, "record-pairing-invalid")

    # 3) missing owner section is an input error (exit 2), never a silent pass
    repo, spec_dir = _build_bundle(tmp_path / "owner-missing")
    requirements = spec_dir / "requirements.md"
    text = requirements.read_text(encoding="utf-8")
    mutated = text.replace("## 回顾范围与分类体系", "## 已移除的分类体系（owner missing）").replace(
        "### 效率维度（封闭集合，D1–D8）", "### 维度（owner missing）")
    assert mutated != text
    requirements.write_text(mutated, encoding="utf-8")
    proc = _run_script(spec_dir, repo, "--json")
    assert proc.returncode == 2, f"missing owner section must exit 2, got {proc.returncode}"
    combined = (proc.stdout + proc.stderr).decode("utf-8", "replace")
    assert combined.strip(), "missing owner section must name the section"


# --------------------------------------------------------------------------- #
# V-01…V-04 — scope decision table (keyword: scope)
# --------------------------------------------------------------------------- #

def test_scope_table_malformed_and_count_mismatch(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "malformed")
    table = spec_dir / "retrospective/scope-decision-2026-12-24.md"
    text = table.read_text(encoding="utf-8")
    mutated = text.replace(
        "| spec_dir | location | decision | criterion | dimension | rationale |",
        "spec_dir location decision criterion dimension rationale")
    assert mutated != text
    table.write_text(mutated, encoding="utf-8")
    _assert_block(spec_dir, repo, "scope-table-malformed")

    repo, spec_dir = _build_bundle(tmp_path / "count")
    table = spec_dir / "retrospective/scope-decision-2026-12-24.md"
    text = table.read_text(encoding="utf-8")
    mutated = text.replace("candidates=4", "candidates=5", 1)
    assert mutated != text
    table.write_text(mutated, encoding="utf-8")
    _assert_block(spec_dir, repo, "scope-count-mismatch")


def test_scope_domain_invalid_and_spec_without_records(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "domain")
    table = spec_dir / "retrospective/scope-decision-2026-12-24.md"
    text = table.read_text(encoding="utf-8")
    out_line = next(line for line in text.splitlines() if "`060-decompose-subagent-dispatch`" in line)
    mutated = text.replace(out_line, out_line.replace("| - |", "| D1 |"))
    assert mutated != text
    table.write_text(mutated, encoding="utf-8")
    _assert_block(spec_dir, repo, "scope-domain-invalid")

    repo, spec_dir = _build_bundle(tmp_path / "norecord")
    target = spec_dir / "retrospective/records/066-loop-state-awareness-a__M-01.json"
    assert target.is_file()
    target.unlink()
    _assert_block(spec_dir, repo, "spec-without-records")


# --------------------------------------------------------------------------- #
# V-05…V-12 — mechanism records (keyword: record)
# --------------------------------------------------------------------------- #

def test_record_json_field_key_and_domain_invalid(tmp_path):
    # V-05 record-json-invalid
    repo, spec_dir = _build_bundle(tmp_path / "json")
    _write(spec_dir / "retrospective/records/broken.json", "{not valid json\n")
    _assert_block(spec_dir, repo, "record-json-invalid")

    # V-06 record-field-missing
    repo, spec_dir = _build_bundle(tmp_path / "field")
    record_path = spec_dir / "retrospective/records/066-loop-state-awareness-a__M-01.json"
    record = _load(record_path)
    record.pop("claim")
    _dump(record_path, record)
    _assert_block(spec_dir, repo, "record-field-missing")

    # V-07 record-key-invalid (file rename no longer matches key)
    repo, spec_dir = _build_bundle(tmp_path / "key")
    record_path = spec_dir / "retrospective/records/066-loop-state-awareness-a__M-01.json"
    record_path.rename(record_path.with_name("066-loop-state-awareness-a__M-02.json"))
    _assert_block(spec_dir, repo, "record-key-invalid")

    # V-08 record-domain-invalid
    repo, spec_dir = _build_bundle(tmp_path / "domain")
    record_path = spec_dir / "retrospective/records/066-loop-state-awareness-a__M-01.json"
    record = _load(record_path)
    record["verdict"] = "not_a_closed_domain_verdict"
    _dump(record_path, record)
    _assert_block(spec_dir, repo, "record-domain-invalid")


def test_record_pairing_and_pointer_invalid(tmp_path):
    # V-09 record-pairing-invalid (effective + unwired)
    repo, spec_dir = _build_bundle(tmp_path / "pairing")
    record_path = spec_dir / "retrospective/records/066-loop-state-awareness-a__M-01.json"
    record = _load(record_path)
    record["verdict"] = "effective"
    record["mismatch_kind"] = "unwired"
    _dump(record_path, record)
    _assert_block(spec_dir, repo, "record-pairing-invalid")

    # V-10 record-pointer-invalid (empty reading)
    repo, spec_dir = _build_bundle(tmp_path / "pointer")
    record_path = spec_dir / "retrospective/records/035-token-efficiency__M-01.json"
    record = _load(record_path)
    record["claim_pointer"]["reading"] = ""
    _dump(record_path, record)
    _assert_block(spec_dir, repo, "record-pointer-invalid")


def test_record_runtime_evidence_invalid_static_source_rejected(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "runtime")
    record_path = spec_dir / "retrospective/records/066-loop-state-awareness-a__M-01.json"
    record = _load(record_path)
    assert record["verdict"] == "effective"
    # static spec path exists under repo but lies outside the positive runtime evidence roots
    record["runtime_evidence"]["pointer"]["source"] = ".specify/specs/035-token-efficiency/requirements.md"
    _dump(record_path, record)
    _assert_block(spec_dir, repo, "record-runtime-evidence-invalid")


# --------------------------------------------------------------------------- #
# V-12/V-13 — evidence gaps (keyword: gap)
# --------------------------------------------------------------------------- #

def test_record_gap_invalid_and_gap_list_mismatch(tmp_path):
    # V-12 record-gap-invalid
    repo, spec_dir = _build_bundle(tmp_path / "gap-invalid")
    record_path = spec_dir / "retrospective/records/044-reduce-confirmation-flows__M-01.json"
    record = _load(record_path)
    assert record["verdict"] == "not_evaluated"
    record["gap"] = None
    _dump(record_path, record)
    _assert_block(spec_dir, repo, "record-gap-invalid")

    # V-13 gap-list-mismatch
    repo, spec_dir = _build_bundle(tmp_path / "gap-list")
    gaps_path = spec_dir / "retrospective/evidence-gaps.json"
    gaps = _load(gaps_path)
    gaps["gaps"] = []
    _dump(gaps_path, gaps)
    _assert_block(spec_dir, repo, "gap-list-mismatch")


# --------------------------------------------------------------------------- #
# V-14 — clue re-verification record (keyword: clue)
# --------------------------------------------------------------------------- #

def test_clue_record_invalid_subclaim_missing_and_outcome_mutation(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "clue-missing")
    clue_path = spec_dir / "retrospective/clue-reverification-2026-12-24.json"
    clue = _load(clue_path)
    clue["subclaims"] = [item for item in clue["subclaims"] if item["id"] != "default-off"]
    _dump(clue_path, clue)
    _assert_block(spec_dir, repo, "clue-record-invalid")

    repo, spec_dir = _build_bundle(tmp_path / "clue-outcome")
    clue_path = spec_dir / "retrospective/clue-reverification-2026-12-24.json"
    clue = _load(clue_path)
    clue["outcome"] = "not_a_clue_outcome"
    _dump(clue_path, clue)
    _assert_block(spec_dir, repo, "clue-record-invalid")


# --------------------------------------------------------------------------- #
# V-15/V-16 — routing recompute and branch status (keyword: routing)
# --------------------------------------------------------------------------- #

def test_routing_tampered_disposition_reports_recompute_mismatch(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "routing")
    routing_path = spec_dir / "verdict/routing.json"
    routing = _load(routing_path)
    assert routing["disposition"] == "repair"
    routing["disposition"] = "re-examine"
    _dump(routing_path, routing)
    _assert_block(spec_dir, repo, "routing-recompute-mismatch")


def test_routing_branch_status_invalid_and_missing_reason(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "branch-status")
    routing_path = spec_dir / "verdict/routing.json"
    routing = _load(routing_path)
    routing["branches"]["repair"]["status"] = "not-triggered"
    _dump(routing_path, routing)
    _assert_block(spec_dir, repo, "branch-status-invalid")

    repo, spec_dir = _build_bundle(tmp_path / "branch-reason")
    routing_path = spec_dir / "verdict/routing.json"
    routing = _load(routing_path)
    routing["branches"]["re-examine"]["reason"] = ""
    _dump(routing_path, routing)
    _assert_block(spec_dir, repo, "branch-status-invalid")


# --------------------------------------------------------------------------- #
# V-17 — repair requirement set (keyword: repair)
# --------------------------------------------------------------------------- #

def test_repair_index_and_entry_set_mismatch(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "repair-missing")
    entry = spec_dir / "disposition/repair-requirements/035-token-efficiency__M-01.md"
    assert entry.is_file()
    entry.unlink()
    _assert_block(spec_dir, repo, "repair-set-mismatch")

    repo, spec_dir = _build_bundle(tmp_path / "repair-label")
    entry = spec_dir / "disposition/repair-requirements/035-token-efficiency__M-01.md"
    text = entry.read_text(encoding="utf-8")
    mutated = re.sub(r"(?m)^- \*\*handoff\*\*: .*$", "- **handoff**: ", text)
    assert mutated != text
    entry.write_text(mutated, encoding="utf-8")
    _assert_block(spec_dir, repo, "repair-set-mismatch")


# --------------------------------------------------------------------------- #
# V-18 — re-examination report and placeholder (keyword: reexam)
# --------------------------------------------------------------------------- #

def test_reexam_not_triggered_placeholder_deleted_blocks(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "placeholder")
    _assert_pass(spec_dir, repo)
    report = spec_dir / "disposition/reexamination-report-2026-12-24.md"
    assert report.is_file()
    report.unlink()
    proc, envelope, raw = _run_json(spec_dir, repo)
    assert proc.returncode == 1, f"expected rc 1, got {proc.returncode}: {raw[:600]}"
    assert isinstance(envelope, dict) and envelope.get("decision") == "block", raw[:600]
    rules = {finding.get("rule") for finding in envelope.get("findings", [])}
    assert rules & {"branch-status-invalid", "reexamination-report-invalid"}, (
        f"deleted not-triggered placeholder must block; rules={sorted(rules)}")


def test_reexam_triggered_empty_evidence_and_feasibility_mutation(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "case", mode="reexam")
    _assert_pass(spec_dir, repo)
    report = spec_dir / "disposition/reexamination-report-2026-12-24.md"
    lines = report.read_text(encoding="utf-8").splitlines()
    mutated = False
    for index, line in enumerate(lines):
        if line.startswith("| fixture assertion |"):
            cells = line.split("|")
            assert len(cells) == 5, cells
            cells[2] = " - "
            lines[index] = "|".join(cells)
            mutated = True
            break
    assert mutated, "fixture report must carry the assertion-evidence row"
    text = "\n".join(lines) + "\n"
    text = re.sub(r"(?m)^(\*\*feasibility\*\*:\s*)\S+", r"\1maybe", text, count=1)
    report.write_text(text, encoding="utf-8")
    _assert_block(spec_dir, repo, "reexamination-report-invalid")


# --------------------------------------------------------------------------- #
# V-19 — delivery index (keyword: delivery)
# --------------------------------------------------------------------------- #

def test_delivery_index_missing_segment_or_unresolvable_path(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "missing-segment")
    index = spec_dir / "disposition/delivery-index.md"
    lines = index.read_text(encoding="utf-8").splitlines()
    kept = [line for line in lines if not line.startswith("| C |")]
    assert len(kept) == len(lines) - 1
    index.write_text("\n".join(kept) + "\n", encoding="utf-8")
    _assert_block(spec_dir, repo, "delivery-index-invalid")

    repo, spec_dir = _build_bundle(tmp_path / "unresolvable")
    index = spec_dir / "disposition/delivery-index.md"
    text = index.read_text(encoding="utf-8")
    mutated = text.replace(
        "%s/verdict/routing.json" % FIXTURE_SPEC_PATH,
        "%s/verdict/missing-routing.json" % FIXTURE_SPEC_PATH,
        1,
    )
    assert mutated != text
    index.write_text(mutated, encoding="utf-8")
    _assert_block(spec_dir, repo, "delivery-index-invalid")


# --------------------------------------------------------------------------- #
# V-20 — concurrency record (keyword: concurrency)
# --------------------------------------------------------------------------- #

def test_concurrency_single_unit_rejected_and_multi_unit_accepted(tmp_path):
    repo, spec_dir = _build_bundle(tmp_path / "multi")
    _assert_pass(spec_dir, repo)
    conc_path = spec_dir / "retrospective/concurrency-record.json"
    conc = _load(conc_path)
    assert len(conc["units"]) >= 2
    conc["units"] = conc["units"][:1]
    conc["merge"]["unique_keys"] = 3
    _dump(conc_path, conc)
    _assert_block(spec_dir, repo, "concurrency-record-invalid")


# --------------------------------------------------------------------------- #
# C-38 — framework-map registration row shape and neutrality (keyword: framework_map)
# --------------------------------------------------------------------------- #

def test_framework_map_retrospective_registration_row_shape_and_neutrality():
    source = ROOT / FRAMEWORK_MAP_REL
    mirror = ROOT / FRAMEWORK_MAP_MIRROR_REL
    assert source.is_file(), f"missing subject: {FRAMEWORK_MAP_REL}"
    assert mirror.is_file(), f"missing subject: {FRAMEWORK_MAP_MIRROR_REL}"
    assert mirror.read_bytes() == source.read_bytes(), (
        f"{FRAMEWORK_MAP_MIRROR_REL} must be byte-identical to {FRAMEWORK_MAP_REL}")

    lines = source.read_text(encoding="utf-8").splitlines()
    rows = [line for line in lines if "Efficiency retrospective carrier" in line]
    assert len(rows) == 1, (
        f"framework-map must carry exactly one Efficiency retrospective carrier row: {rows}")
    row = rows[0]
    stripped = row.strip()
    assert stripped.startswith("|") and stripped.endswith("|"), row
    assert row.count("|") == 4, f"registration row must keep the three-column table shape: {row}"
    cells = [cell.strip() for cell in stripped.strip("|").split("|")]
    assert len(cells) == 3 and all(cells), f"registration row cells must be non-empty: {cells}"
    assert ".specify/specs/<ID>-<slug>" in row, (
        f"registration row must use the placeholder path form: {row}")
    for token in ("retrospective", "verdict", "disposition"):
        assert token in row, f"registration row must name the {token} directory kind: {row}"

    banned = (
        re.compile(r"\b(?:req|requirement)\s+\d{3}\b", re.IGNORECASE),
        re.compile(r"\bFeature\s+\d{3}\b"),
        re.compile(r"\.specify/specs/\d{3}-"),
        re.compile(r"\.specify/features/\d{3}"),
    )
    for pattern in banned:
        assert not pattern.search(row), (
            f"framework-map row is not client-neutral ({pattern.pattern}): {row}")
    retired = re.compile(r"\.specify/" + r"memory(?![A-Za-z0-9_-])")
    assert not retired.search(row), f"framework-map row carries a retired literal: {row}"
    match = _blocking_re().search(row)
    assert not match, (
        f"framework-map row hits confirmation-gate BLOCKING_RE {match.group(0)!r}: {row}")
