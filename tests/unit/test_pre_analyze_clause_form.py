"""Unit tests for the gate ① `clause-form` advisory (Feature 119, US1 / FR-001…FR-005).

Red-first surface: the engine does not yet emit `clause-form`, the roster does not
yet declare the check, and `efficiency-model.md` carries no § 6.6 — every case below
is red until T006/T007/T008 land. Contract: `contracts/clause-form-gate.contract.md`
C-101…C-112; fixtures: `tests/fixtures/clause-form-gate/` (T004).

Reading shape pinned here (never guessed by the implementation):
- one finding per deficient file, with the five existing keys and no others;
- the waiver line is deterministic: the first clause-definition line when the file
  carries one, else line 1;
- the message names the path, the form and the clause count;
- a legacy `[A-Z]{2,4}-\\d{2}` marker under `md-none` reads as a namespace gap with
  the observed prefix, `REC-080-03` and the `§ 6.6` escalation owner — never as
  "no clause form".
"""

import importlib.util
import json
import os
import re
from pathlib import Path

import pytest

from script_api import run_engine_in_process

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts" / "pre-analyze-check.py"
FIXTURES = REPO_ROOT / "tests" / "fixtures" / "clause-form-gate"
ROSTER = REPO_ROOT / "shared" / "declarations" / "facts" / "driver-gate-roster.yaml"
READER = REPO_ROOT / "scripts" / "python" / "declaration_reader.py"
EFFICIENCY = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "references" / "efficiency-model.md"

FIVE_KEYS = {"check", "severity", "path", "line", "message"}


def _fixture(name):
    return (FIXTURES / name).read_text(encoding="utf-8")


def _spec(tmp_path, contract_texts=None, plan_extra="", contract_dir=True):
    """A minimal conforming spec (same shape as tests/unit/test_pre_analyze_check.py)."""
    spec = tmp_path / "001-demo"
    spec.mkdir(parents=True)
    if contract_dir:
        (spec / "contracts").mkdir()
    (spec / "requirements.md").write_text(
        "# Requirements\n\n- **FR-001**: first\n- **FR-002**: second\n"
        "- **SC-001**: criterion\n"
        "\n### Runtime Stack & Dependency Ownership\n\n"
        "| ID | Capability | Form | Owner | Pin | Contract | Joint acceptance | FR | Premises |\n"
        "|----|------------|------|-------|-----|----------|------------------|-----|----------|\n"
        "| RS-001 | demo runtime capability | in-scope | this fixture | fixture-local | — | "
        "the joint-acceptance row names RS-001 | FR-001 | EP-001 |\n",
        encoding="utf-8")
    (spec / "plan.md").write_text(
        "# Plan\n\nCovers FR-001 and FR-002 against SC-001.\n" + plan_extra
        + "\n## Execution Premises\n\n"
        "| ID | Premise | Evidence | Status | Decision |\n"
        "|----|---------|----------|--------|----------|\n"
        "| EP-001 | the demo runtime is available | fixture-local | verified | — |\n"
        "\n## Inherited Blockers\n\n"
        "Dependency set: none.\n\n"
        "| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |\n"
        "|---|-----------|-------------|---------|---------------|-----------------|\n"
        "| IB-001 | (none) | not-applicable | — | — | the fixture has no dependency |\n"
        "\n## Success Criteria Acceptance Coverage\n\n"
        "| SC | Acceptance scenario | Verification path / evidence |\n"
        "|----|---------------------|-----------------------------|\n"
        "| SC-001 | Given a fixture input, When the gate runs, Then one finding is recorded. | fixture-local |\n",
        encoding="utf-8")
    (spec / "tasks.md").write_text(
        "# Tasks\n\n- [ ] T001 first (FR-001)\n- [ ] T002 second [blockedBy: T001]\n",
        encoding="utf-8")
    for name, text in (contract_texts or {}).items():
        (spec / "contracts" / name).write_text(text, encoding="utf-8")
    return spec


def _run(spec, stage="tasks", *args):
    return run_engine_in_process(
        SCRIPT, ["--spec-dir", str(spec), "--stage", stage, *args])


def _record(proc):
    return json.loads(proc.stdout)


def _clause_form(record):
    return [f for f in record["findings"] if f["check"] == "clause-form"]


def test_deficient_contracts_each_get_one_finding_with_the_five_keys(tmp_path):
    """C-101/C-102/C-106: one finding per deficient file; five keys; path/form/count named."""
    spec = _spec(tmp_path, {
        "md-none.contract.md": _fixture("md-none.contract.md"),
        "legacy-namespace.contract.md": _fixture("legacy-namespace.contract.md"),
        "clean.contract.md": _fixture("clean.contract.md"),
    })
    proc = _run(spec, "plan")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    record = _record(proc)
    assert record["decision"] == "pass"
    findings = _clause_form(record)
    assert len(findings) == 2, findings
    by_path = {f["path"]: f for f in findings}
    assert "contracts/md-none.contract.md" in by_path
    assert "contracts/legacy-namespace.contract.md" in by_path
    assert "contracts/clean.contract.md" not in by_path, "a clean C- contract was flagged"
    for finding in findings:
        assert set(finding) == FIVE_KEYS, finding
        assert finding["severity"] == "advisory"
        assert "md-none" in finding["message"]
        assert finding["message"].count(finding["path"]) == 1
        assert "extractable clauses" in finding["message"]
    md_none = by_path["contracts/md-none.contract.md"]
    assert md_none["line"] == 1, "no clause definition exists; the waiver line is line 1"
    legacy = by_path["contracts/legacy-namespace.contract.md"]
    assert legacy["line"] == 3, "the first legacy definition line is the deterministic waiver line"


def test_legacy_namespace_is_named_as_a_read_gap_not_a_missing_form(tmp_path):
    """C-107: the namespace gap names the prefix, REC-080-03 and the § 6.6 owner."""
    spec = _spec(tmp_path, {"legacy-namespace.contract.md": _fixture("legacy-namespace.contract.md")})
    record = _record(_run(spec, "plan"))
    findings = _clause_form(record)
    assert len(findings) == 1, findings
    message = findings[0]["message"]
    assert "namespace read gap" in message
    assert "AB" in message, "the observed namespace prefix is named"
    assert "REC-080-03" in message
    assert "§ 6.6" in message
    lowered = message.lower()
    assert "no clause form" not in lowered
    assert "missing clause form" not in lowered
    assert "无条款形态" not in message


def test_tasks_stage_reemits_the_same_findings_independently(tmp_path):
    """SC-001: stage-independent emission — the tasks stage does not suppress the finding."""
    spec = _spec(tmp_path, {
        "md-none.contract.md": _fixture("md-none.contract.md"),
        "legacy-namespace.contract.md": _fixture("legacy-namespace.contract.md"),
    })
    plan_record = _record(_run(spec, "plan"))
    tasks_record = _record(_run(spec, "tasks"))
    assert len(_clause_form(plan_record)) == 2
    assert len(_clause_form(tasks_record)) == 2
    assert tasks_record["decision"] == "pass"


def test_clean_contract_is_silent_and_yaml_forms_are_read(tmp_path):
    """C-101/C-108: a recognizable form with clauses is silent; a YAML form with none is named."""
    clean = _spec(tmp_path / "clean", {"clean.contract.md": _fixture("clean.contract.md")})
    clean_record = _record(_run(clean, "plan"))
    assert not _clause_form(clean_record)

    spec = _spec(tmp_path, {
        "openapi.yaml": "openapi: 3.0.0\npaths:\n  /health:\n    summary: no method keys\n",
    })
    record = _record(_run(spec, "plan"))
    findings = _clause_form(record)
    assert len(findings) == 1, findings
    assert "openapi.yaml" in findings[0]["path"]
    assert "yaml-openapi" in findings[0]["message"]


def test_missing_or_empty_contracts_directory_emits_nothing(tmp_path):
    """C-101: no contracts/ (or an empty one) yields no finding."""
    absent = _spec(tmp_path / "absent", contract_dir=False)
    assert not _clause_form(_record(_run(absent, "plan")))
    empty = _spec(tmp_path / "empty", contract_texts={})
    assert not _clause_form(_record(_run(empty, "plan")))


def test_requirements_stage_does_not_scan_contracts(tmp_path):
    """C-101/FR-001: `--stage requirements` never scans contracts."""
    spec = _spec(tmp_path, {"md-none.contract.md": _fixture("md-none.contract.md")})
    record = _record(_run(spec, "requirements"))
    assert not _clause_form(record)


def test_unreadable_contract_exits_2(tmp_path):
    """C-103: an unreadable contract keeps the gate's input-error semantics (exit 2)."""
    spec = _spec(tmp_path, {"sealed.contract.md": _fixture("clean.contract.md")})
    sealed = spec / "contracts" / "sealed.contract.md"
    sealed.chmod(0)
    try:
        proc = _run(spec, "plan")
    finally:
        sealed.chmod(0o644)
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert "sealed.contract.md" in proc.stderr


def test_strict_keeps_the_advisory_non_blocking(tmp_path):
    """C-104: `--strict` never escalates `clause-form` (the roster-declared exemption)."""
    spec = _spec(tmp_path, {"md-none.contract.md": _fixture("md-none.contract.md")})
    proc = _run(spec, "plan", "--repo", str(tmp_path), "--strict")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    record = _record(proc)
    assert record["decision"] == "pass"
    assert len(_clause_form(record)) == 1
    assert _clause_form(record)[0]["severity"] == "advisory"


def test_missing_path_strict_escalation_is_unchanged(tmp_path):
    """C-104/C-112: the existing `missing-path` strict path still blocks."""
    spec = _spec(
        tmp_path,
        {"md-none.contract.md": _fixture("md-none.contract.md")},
        plan_extra="\nSee `skills/demo/absent.md`.\n")
    lenient = _run(spec, "plan", "--repo", str(tmp_path))
    assert lenient.returncode == 0, lenient.stdout + lenient.stderr
    strict = _run(spec, "plan", "--repo", str(tmp_path), "--strict")
    assert strict.returncode == 1
    record = _record(strict)
    assert record["decision"] == "fail"
    blocking = [f for f in record["findings"] if f["check"] == "missing-path"]
    assert blocking and blocking[0]["severity"] == "advisory"
    assert len(_clause_form(record)) == 1


def test_waiver_clears_the_finding_and_counts(tmp_path):
    """C-105: the existing `--waive CHECK:REL_PATH:LINE` grammar clears one finding."""
    spec = _spec(tmp_path, {
        "md-none.contract.md": _fixture("md-none.contract.md"),
        "legacy-namespace.contract.md": _fixture("legacy-namespace.contract.md"),
    })
    proc = _run(spec, "plan", "--waive", "clause-form:contracts/md-none.contract.md:1")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    record = _record(proc)
    waived = [f for f in _clause_form(record) if f.get("waived")]
    assert len(waived) == 1
    assert record["summary"]["waived"] == 1
    assert record["summary"]["advisories"] == 1, "only the unwaived legacy finding remains"


def _reader_module():
    spec = importlib.util.spec_from_file_location("declaration_reader_cf", READER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_roster_declares_the_check_severity_and_strict_exemption_once():
    """C-109: name, severity and strict policy resolve from the roster declaration only."""
    reader = _reader_module()
    statement = reader.load_fact(str(REPO_ROOT), "driver-gate-roster")["body"]["statement"]
    checks = list(statement.get("checks") or ())
    assert checks.count("clause-form") == 1, checks
    severities = dict(statement.get("severities") or {})
    assert severities.get("clause-form") == "advisory", severities
    assert "clause-form" in set(statement.get("strict_exempt") or ()), statement.get("strict_exempt")
    for name in ("dangling-id", "external-clause", "blocked-by", "count-claim",
                 "missing-path", "duplicate-id"):
        assert name in checks, "an existing check name left the roster: %s" % name


def test_escalation_owner_section_carries_e1_e2_exactly_once():
    """C-110/C-111: § 6.6 defines E1/E2 once; § 6.2 gains no duplicate row; no auto-upgrade."""
    text = EFFICIENCY.read_text(encoding="utf-8")
    start = re.search(r"(?m)^###\s+6\.6\b.*$", text)
    assert start, "§ 6.6 is missing"
    tail = text[start.end():]
    nxt = re.search(r"(?m)^#{2,3}\s", tail)
    section = tail[: nxt.start()] if nxt else tail
    assert "recurrence-two-lines" in section
    assert "downstream-anomaly-attribution" in section
    assert text.count("recurrence-two-lines") == 1
    assert text.count("downstream-anomaly-attribution") == 1
    assert not re.search(r"(?m)^\|\s*`clause-form`", text), (
        "§ 6.2's table must not gain a duplicate clause-form row (C-109)")
    assert re.search(r"(?m)^###\s+6\.4\b", text), "§ 6.4 owner section is missing"
    stricter = text[re.search(r"(?m)^###\s+6\.4\b", text).start():start.start()]
    assert "roster" in stricter and "strict" in stricter, (
        "§ 6.4 must carry the pointer-shaped strict exemption (no restated list)")


@pytest.mark.skipif(not hasattr(os, "geteuid") or os.geteuid() == 0,
                    reason="root ignores file permission bits")
def test_unreadable_contract_exits_2_is_not_skippable_under_a_normal_user():
    """The C-103 case above runs for real unless the interpreter is root."""
    assert hasattr(os, "geteuid") and os.geteuid() != 0