"""Contract guard for Feature 126 analyze-report-persistence.

Owner page: ``shared/definitions/analyze-report-definitions.md``.
Checker: ``scripts/python/analyze-report-check.py``.

Covers FR-020 (a)-(e), FR-021 checker probes and the C-33 EAS drift guard (case f):

* (a) carrier: report + JSONL ledger on disk, minimal required fields parseable,
  report main-table ID set == ledger ID set, zero-finding four files;
* (b) two-round ledger: carried ID reuse, new category-prefixed ID, C/H-only
  residue rows equal prior-round open MEDIUM/LOW, prior-round closed rows
  retained as ``status: "carried"`` with unchanged disposition, carried ``fixed``
  digest entry equals the authoritative-round entry, rerun delta buckets disjoint,
  no-authority branch, re-anchor, previous-round directory bytes unchanged;
* (c) digest: match / stale (missing file, line drift, changed text,
  contradictory sha256) / missing-digest / invalid (missing key, malformed locus,
  non-positive line, non-hex sha256, extra key), differing carried entry
  without re-anchor invalid;
* (d) coverage command arg form accepted by the engine and stale
  ``--spec <spec-dir>`` count 0 across the 7 analyze faces;
* (e) owner single definition point count 1 per FR-014 mechanical predicate,
  mirror parity, fresh-init distribution, driver pointers, docs alignment;
* (f) C-33 EAS drift guard: parse plan.md § Expected Artifact Set table member
  set and compare against this guard's embedded literal expected member list
  (36 path literals; add/remove a row goes red; non-circular).

Red-first contract: while the owner page, checker script or wiring edits are
absent, every failure carries an explicit ``artifact missing:`` assertion —
never an import error, a regex error or a fixture error. Tests never skip.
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

ROOT = Path(__file__).resolve().parents[2]
OWNER = ROOT / "shared" / "definitions" / "analyze-report-definitions.md"
OWNER_MIRROR = ROOT / ".specify" / "shared" / "definitions" / "analyze-report-definitions.md"
CHECKER = ROOT / "scripts" / "python" / "analyze-report-check.py"
CHECKER_MIRROR = ROOT / ".specify" / "scripts" / "python" / "analyze-report-check.py"
FRAMEWORK_MAP = ROOT / "shared" / "definitions" / "framework-map.md"
FRAMEWORK_MAP_MIRROR = ROOT / ".specify" / "shared" / "definitions" / "framework-map.md"
PLAN = ROOT / ".specify" / "specs" / "126-analyze-report-persistence" / "plan.md"
PYPROJECT = ROOT / "pyproject.toml"
ENGINE_COVERAGE = ROOT / "scripts" / "python" / "account-clause-coverage.py"
SYNC_MIRRORS = ROOT / "scripts" / "python" / "sync-mirrors.py"
REGEN_COPIES = ROOT / "scripts" / "python" / "regen-command-copies.py"

ANALYZE_FACES = (
    ROOT / "skills/internal/analyze-artifacts/SKILL.md",
    ROOT / ".specify/skills/internal/analyze-artifacts/SKILL.md",
    ROOT / "templates/commands/analyze.md",
    ROOT / ".qoder/commands/speckit.analyze.md",
)
CONSUMER_SURFACES = (
    ROOT / "skills/internal/analyze-artifacts/SKILL.md",
    ROOT / "skills/internal/analyze-artifacts/references/validation-and-report.md",
    ROOT / "templates/commands/analyze.md",
    ROOT / "skills/external/sdd-loop-driver/references/stage-prompts.md",
    ROOT / "skills/external/sdd-loop-driver/references/dispatch-recipes.md",
    ROOT / "docs/reference/commands/analyze.md",
)
DRIVER_STAGE_PROMPTS = ROOT / "skills/external/sdd-loop-driver/references/stage-prompts.md"
DRIVER_DISPATCH_RECIPES = ROOT / "skills/external/sdd-loop-driver/references/dispatch-recipes.md"
DOCS_ANALYZE = ROOT / "docs/reference/commands/analyze.md"
CLAUSE_COVERAGE_TEST = ROOT / "tests/contract/test_clause_coverage.py"

ID_RE = re.compile(r"^[A-Z]-\d{2}$")
LOCUS_RE = re.compile(r"^[^:\n]+:[0-9]+$")
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
EXPECTED_EAS_PIN_SHA256 = "43f276d0425c0b365f0757e0db1458ea34193f6419038819f5a6ba3000b7567e"

# Independent literal expected EAS named-member list (C-33 / SC-009 / T003(f)).
# 36 repo-relative path literals, table order. This literal is the pin; the test
# parses plan.md § Expected Artifact Set and compares it against this list. It
# never references the allowed-delta definition itself (non-circular).
EXPECTED_EAS_MEMBERS = (
    ".specify/specs/126-analyze-report-persistence/plan.md",
    ".specify/specs/126-analyze-report-persistence/research.md",
    ".specify/specs/126-analyze-report-persistence/data-model.md",
    ".specify/specs/126-analyze-report-persistence/quickstart.md",
    ".specify/specs/126-analyze-report-persistence/contracts/persistence-carrier.contract.md",
    ".specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md",
    ".specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md",
    ".specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md",
    ".specify/specs/126-analyze-report-persistence/contracts/guard-and-boundary.contract.md",
    ".specify/specs/126-analyze-report-persistence/feature-ref.md",
    ".specify/specs/126-analyze-report-persistence/verification.md",
    ".specify/specs/126-analyze-report-persistence/requirements.md",
    "shared/definitions/analyze-report-definitions.md",
    ".specify/shared/definitions/analyze-report-definitions.md",
    "scripts/python/analyze-report-check.py",
    ".specify/scripts/python/analyze-report-check.py",
    "skills/internal/analyze-artifacts/SKILL.md",
    ".specify/skills/internal/analyze-artifacts/SKILL.md",
    "skills/internal/analyze-artifacts/references/validation-and-report.md",
    ".specify/skills/internal/analyze-artifacts/references/validation-and-report.md",
    "templates/commands/analyze.md",
    ".claude/commands/speckit.analyze.md",
    ".github/prompts/speckit.analyze.prompt.md",
    ".qoder/commands/speckit.analyze.md",
    ".opencode/command/speckit.analyze.md",
    "skills/external/sdd-loop-driver/references/stage-prompts.md",
    ".specify/skills/sdd-loop-driver/references/stage-prompts.md",
    "skills/external/sdd-loop-driver/references/dispatch-recipes.md",
    ".specify/skills/sdd-loop-driver/references/dispatch-recipes.md",
    "docs/reference/commands/analyze.md",
    "shared/definitions/framework-map.md",
    ".specify/shared/definitions/framework-map.md",
    "tests/contract/test_analyze_report_persistence.py",
    "tests/contract/test_stage_class_wiring.py",
    ".specify/features/126-analyze-report-persistence.md",
    ".specify/features.md",
)

PREFIX_CATEGORY = {
    "A": "ambiguity",
    "C": "constitution",
    "E": "evidence",
    "F": "feature-linkage",
    "H": "hygiene",
    "I": "inconsistency",
    "L": "linkage",
    "M": "metrics",
    "U": "underspecification",
}


# --------------------------------------------------------------------------- #
# Missing-subject gates (red-first: every absent subject is an assertion)
# --------------------------------------------------------------------------- #

def _require_file(path: Path, label: str) -> Path:
    assert path.is_file(), f"artifact missing: {label} ({path})"
    return path


def _require_owner() -> Path:
    return _require_file(
        OWNER,
        "owner page shared/definitions/analyze-report-definitions.md has not landed yet (T005)",
    )


def _require_checker() -> Path:
    return _require_file(
        CHECKER,
        "checker script scripts/python/analyze-report-check.py has not landed yet (T013)",
    )


def _owner_text() -> str:
    return _require_owner().read_text(encoding="utf-8")


# --------------------------------------------------------------------------- #
# Fixture builders (deterministic, no network, tmp_path only)
# --------------------------------------------------------------------------- #

def _sha_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _line_entry(rel_path: str, line_no: int, text: str) -> dict:
    return {
        "locus": f"{rel_path}:{line_no}",
        "after_text": text,
        "sha256": _sha_text(text),
    }


def _parse_locus(locus: str):
    if not isinstance(locus, str) or "\n" in locus or ":" not in locus:
        return None
    path, sep, line = locus.rpartition(":")
    if not sep or not path or not line.isdigit():
        return None
    n = int(line)
    if n < 1:
        return None
    return path, n


def _entry_matches_file(entry: dict, repo: Path) -> bool:
    if not isinstance(entry, dict) or set(entry) != {"locus", "after_text", "sha256"}:
        return False
    if not isinstance(entry.get("locus"), str) or not isinstance(entry.get("after_text"), str):
        return False
    if not isinstance(entry.get("sha256"), str) or not SHA_RE.match(entry["sha256"]):
        return False
    parsed = _parse_locus(entry["locus"])
    if parsed is None:
        return False
    rel, line_no = parsed
    target = repo / rel
    if not target.is_file():
        return False
    try:
        lines = target.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError):
        return False
    if line_no > len(lines):
        return False
    return lines[line_no - 1] == entry["after_text"] and _sha_text(entry["after_text"]) == entry["sha256"]


def _make_repo(base: Path):
    base.mkdir(parents=True, exist_ok=True)
    repo = base / "repo"
    spec = repo / ".specify" / "specs" / "999-demo"
    spec.mkdir(parents=True, exist_ok=True)
    (repo / "checklists").mkdir(parents=True, exist_ok=True)
    (repo / "src").mkdir(parents=True, exist_ok=True)
    (repo / "requirements.md").write_text("REQ-1 line one\nREQ-2 line two\nREQ-3 line three\n", encoding="utf-8")
    (repo / "plan.md").write_text("# Plan\nplan line\n", encoding="utf-8")
    (repo / "tasks.md").write_text("# Tasks\ntask line\n", encoding="utf-8")
    (repo / "checklists" / "requirements.md").write_text("# Checklist\n- [x] item\n", encoding="utf-8")
    (repo / ".specify" / "constitution.md").write_text("# Constitution\nprinciple line\n", encoding="utf-8")
    (repo / ".specify" / "features.md").write_text("# Features\n| 999 | Demo | Planned |\n", encoding="utf-8")
    (repo / "src" / "target.txt").write_text("alpha\nbeta\ngamma\n", encoding="utf-8")
    (spec / "requirements.md").write_text("REQ-1 line one\nREQ-2 line two\n", encoding="utf-8")
    return repo, spec


def _finding(fid: str, **overrides) -> dict:
    record = {
        "id": fid,
        "category": PREFIX_CATEGORY.get(fid[0], "inconsistency") if fid else "inconsistency",
        "severity": "MEDIUM",
        "claim": f"claim for {fid}",
        "locations": ["requirements.md:1"],
        "evidence": "evidence text",
        "disposition": "open",
        "status": "new",
        "round": 1,
    }
    record.update(overrides)
    return record


def _default_report(findings) -> str:
    lines = [
        "# Analyze Report",
        "",
        "## Findings",
        "",
        "| ID | Category | Severity | Summary |",
        "|---|---|---|---|",
    ]
    for f in findings:
        if isinstance(f, dict) and "id" in f:
            lines.append(
                f"| {f['id']} | {f.get('category', '')} | {f.get('severity', '')} | "
                f"{f.get('claim', '')} |"
            )
    if not findings:
        lines.append("Verdict: zero-findings — no findings were detected.")
    return "\n".join(lines) + "\n"


def _report_ids(report_text: str):
    ids = set()
    for line in report_text.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if cells and ID_RE.match(cells[0]):
            ids.add(cells[0])
    return ids


def _write_round(spec_dir: Path, repo: Path, round_no: int, findings,
                 entries=None, meta=None, report=None):
    round_dir = spec_dir / "analyze-reports" / f"round-{round_no:02d}"
    round_dir.mkdir(parents=True, exist_ok=True)
    digest_entries = dict(entries) if entries is not None else {}
    report_text = report if report is not None else _default_report(findings)
    (round_dir / "report.md").write_text(report_text, encoding="utf-8")
    ledger_lines = []
    for f in findings:
        ledger_lines.append(json.dumps(f, sort_keys=True, ensure_ascii=False))
    ledger_text = "".join(line + "\n" for line in ledger_lines)
    (round_dir / "findings.jsonl").write_text(ledger_text, encoding="utf-8")
    digest_doc = {"schema_version": 1, "round": round_no, "entries": digest_entries}
    (round_dir / "digest.json").write_text(
        json.dumps(digest_doc, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    round_doc = {
        "schema_version": 1,
        "round": round_no,
        "recorded_at": "2026-12-23T00:00:00Z",
        "mode": "full",
        "verdict": "findings" if findings else "zero-findings",
        "scope": "demo scope",
        "passes_run": ["duplication", "ambiguity"],
        "sampling": "n/a: findings present" if findings else "full sweep; sampled all contracts",
        "touched_loci": ["requirements.md:1"],
        "reused_domains": [],
        "carried": [
            {
                "id": f["id"],
                "disposition": f.get("disposition", "open"),
                "reason": f.get("reason", ""),
            }
            for f in findings
            if isinstance(f, dict) and f.get("status") == "carried"
        ],
        "digest_provenance": {},
        "digest_authority": {},
    }
    auto_prov = {}
    auto_auth = {}
    for f in findings:
        if isinstance(f, dict) and f.get("disposition") == "fixed":
            fid = f["id"]
            if f.get("status") == "carried":
                prov = "carried-authoritative" if digest_entries.get(fid) else "carried-unverified"
            else:
                prov = "supplied"
            auto_prov[fid] = prov
            if prov == "supplied":
                entry = digest_entries.get(fid)
                auto_auth[fid] = round_no if (
                    isinstance(entry, dict) and _entry_matches_file(entry, repo)
                ) else None
            else:
                auto_auth[fid] = None
    round_doc["digest_provenance"] = auto_prov
    round_doc["digest_authority"] = auto_auth
    if meta:
        round_doc.update(meta)
    (round_dir / "round.json").write_text(
        json.dumps(round_doc, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    return round_dir


def _run_checker(args, cwd=None, env_extra=None):
    checker = _require_checker()
    env = os.environ.copy()
    if env_extra:
        env.update(env_extra)
    return subprocess.run(
        [sys.executable, str(checker)] + [str(a) for a in args],
        capture_output=True, text=True, cwd=str(cwd or ROOT), env=env, timeout=120,
    )


def _run_json(args, cwd=None):
    proc = _run_checker(list(args) + ["--json"], cwd=cwd)
    try:
        payload = json.loads(proc.stdout) if proc.stdout.strip() else None
    except json.JSONDecodeError:
        payload = None
    return proc, payload


def _codes(payload) -> set:
    if not isinstance(payload, dict):
        return set()
    return {e.get("code") for e in payload.get("errors", []) if isinstance(e, dict)}


def _digest_result(payload, fid: str):
    return payload.get("digest_verdicts", {}).get(fid, {})


def _snapshot_tree(root: Path):
    snap = {}
    for path in sorted(root.rglob("*")):
        if path.is_file():
            snap[path.relative_to(root).as_posix()] = path.read_bytes()
    return snap


# =========================================================================== #
# US1 — persistence carrier (a), zero-finding, read-only boundary (C-01..C-06)
# =========================================================================== #

def test_c28_a_report_and_ledger_four_files_parseable(tmp_path: Path):
    repo, spec = _make_repo(tmp_path)
    entry = _line_entry("src/target.txt", 2, "beta")
    findings = [
        _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1,
                 locations=["requirements.md:1"]),
        _finding(
            "I-02", severity="HIGH", disposition="fixed", status="new", round=1,
            locations=["requirements.md:2"],
            validation={
                "verdict": "confirm",
                "basis": "independent verification",
                "evidence_supported": "requirements.md:2",
                "evidence_not_supported": "none",
            },
        ),
    ]
    round_dir = _write_round(spec, repo, 1, findings, entries={"I-02": entry})
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload is not None, "checker did not emit JSON for --json"
    assert payload["status"] == "ok"

    names = sorted(p.name for p in round_dir.iterdir() if p.is_file())
    assert names == ["digest.json", "findings.jsonl", "report.md", "round.json"]
    report_text = (round_dir / "report.md").read_text(encoding="utf-8")
    assert report_text.strip()
    ledger_lines = (round_dir / "findings.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(ledger_lines) == 2
    records = [json.loads(line) for line in ledger_lines]
    required = {
        "id", "category", "severity", "claim", "locations",
        "evidence", "disposition", "status", "round",
    }
    for rec in records:
        assert required <= set(rec), f"finding record lost a minimal required field: {rec}"
    ledger_ids = {rec["id"] for rec in records}
    assert _report_ids(report_text) == ledger_ids, (
        "report main-table ID set must equal the ledger ID set"
    )
    assert _digest_result(payload, "I-02")["verdict"] == "match"


def test_c28_a_zero_finding_round_persists_explicit_verdict(tmp_path: Path):
    repo, spec = _make_repo(tmp_path)
    meta = {
        "mode": "full",
        "verdict": "zero-findings",
        "passes_run": ["duplication", "ambiguity", "constitution"],
        "sampling": "sampled all 12 artifacts and 33 clauses",
    }
    round_dir = _write_round(
        spec, repo, 1, [], entries={}, meta=meta,
        report=(
            "# Analyze Report\n\n"
            "Verdict: zero-findings\n"
            "passes_run: duplication, ambiguity, constitution\n"
            "sampling: sampled all 12 artifacts and 33 clauses\n\n"
            "No findings were detected.\n"
        ),
    )
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["status"] == "ok"
    assert (round_dir / "findings.jsonl").read_text(encoding="utf-8") == ""
    digest_doc = json.loads((round_dir / "digest.json").read_text(encoding="utf-8"))
    assert digest_doc["entries"] == {}
    round_doc = json.loads((round_dir / "round.json").read_text(encoding="utf-8"))
    assert round_doc["verdict"] == "zero-findings"
    assert round_doc["passes_run"]
    assert round_doc["sampling"]
    report_text = (round_dir / "report.md").read_text(encoding="utf-8")
    assert "zero-findings" in report_text
    assert payload["delta"]["new"] == []
    assert payload["delta"]["resolved"] == []
    assert payload["delta"]["carried_over"] == []


def test_c04_missing_carrier_is_never_read_as_zero_finding(tmp_path: Path):
    repo, spec = _make_repo(tmp_path / "a")
    round_dir = _write_round(
        spec, repo, 1, [], entries={}, meta={"verdict": "zero-findings"},
        report="# Analyze Report\n\nVerdict: zero-findings\n",
    )
    (round_dir / "findings.jsonl").unlink()
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc.returncode == 2, "missing carrier file must be an input error (exit 2)"
    assert payload is None or payload.get("status") == "input-error"
    assert payload is None or payload.get("verdict") != "zero-findings"

    repo2, spec2 = _make_repo(tmp_path / "b")
    proc2, _ = _run_json(["--spec-dir", spec2, "--repo", repo2])
    assert proc2.returncode == 2, "missing analyze-reports/ must be exit 2"
    (spec2 / "analyze-reports").mkdir()
    proc3, _ = _run_json(["--spec-dir", spec2, "--repo", repo2])
    assert proc3.returncode == 2, "missing target round must be exit 2"

    repo3, spec3 = _make_repo(tmp_path / "c")
    round3 = _write_round(
        spec3, repo3, 1, [], entries={}, meta={"verdict": "zero-findings"},
        report="# Analyze Report\n\nVerdict: zero-findings\n",
    )
    (round3 / "digest.json").unlink()
    proc4, _ = _run_json(["--spec-dir", spec3, "--repo", repo3])
    assert proc4.returncode == 2, "missing digest.json must not be read as zero-finding"


def test_c01_c02_c03_owner_carrier_rules():
    text = _owner_text()
    for token in (
        "analyze-reports/", "round-<NN>", "round-01",
        "report.md", "findings.jsonl", "digest.json", "round.json",
        "zero-findings", "passes_run", "sampling", "findings JSONL", "0 行",
    ):
        assert token in text, (
            f"artifact missing: owner carrier rule token {token!r} has not landed yet (T005)"
        )
    assert "最大" in text or "maximum" in text.lower(), (
        "owner page must state the next-round rule (max existing round-NN + 1)"
    )
    for banned in (
        "待决策项来源清单", "批次呈现契约", "批次记录契约",
        "Agent Template → Agent Instance → Agent Execution",
    ):
        assert banned not in text, f"owner page carries a banned cross-file scan marker: {banned}"
    assert not re.search(r"(?m)^## .*Close-out", text), (
        "owner page must not introduce a second Close-out owner heading"
    )


def test_c05_owner_read_only_boundary_rules():
    text = _owner_text()
    for token in (
        "requirements.md", "plan.md", "tasks.md", "checklists/",
        "feature registry", ".specify/constitution.md",
        "analyze-reports/round-<NN>/", "report.md", "findings.jsonl",
        "digest.json", "round.json", "Run Determination", "Exec Quant",
        "Feedback Record", "runtime-store-layout",
    ):
        assert token in text, (
            f"artifact missing: owner read-only boundary token {token!r} has not landed yet (T006)"
        )
    assert re.search(r"strictly read-only|严格只读", text, re.I)
    assert re.search(r"MUST NOT.*(?:daemon|service|store)|不新增", text, re.I)


def test_c06_owner_proof_timing_rules():
    text = _owner_text()
    assert "git status --porcelain" in text
    assert re.search(r"before|先于|之前", text, re.I), (
        "owner page must state the read-only proof runs before persistence writes"
    )
    assert re.search(r"MUST NOT exclude|不得排除|不排除", text, re.I), (
        "owner page must state the read-only proof does not exclude declared paths"
    )
    assert re.search(r"weaken|削弱", text, re.I), (
        "owner page must state the proof does not weaken the read-only guarantee"
    )


def test_c05_c06_checker_leaves_analysis_artifacts_unchanged(tmp_path: Path):
    repo, spec = _make_repo(tmp_path)
    entry = _line_entry("src/target.txt", 2, "beta")
    findings = [
        _finding("I-01", severity="MEDIUM", disposition="fixed", status="new", round=1),
    ]
    _write_round(spec, repo, 1, findings, entries={"I-01": entry})
    analysis_paths = [
        repo / "requirements.md",
        repo / "plan.md",
        repo / "tasks.md",
        repo / "checklists/requirements.md",
        repo / ".specify/features.md",
        repo / ".specify/constitution.md",
    ]
    before = {p: p.read_bytes() for p in analysis_paths}
    whole_before = _snapshot_tree(repo)
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["status"] == "ok"
    for path, content in before.items():
        assert path.read_bytes() == content, f"analysis artifact changed: {path}"
    assert _snapshot_tree(repo) == whole_before, (
        "the checker must be read-only over the analyzed tree"
    )


def test_structure_owner_mirror_byte_identical():
    owner = _require_owner()
    mirror = _require_file(
        OWNER_MIRROR,
        "owner page runtime mirror .specify/shared/definitions/analyze-report-definitions.md "
        "has not landed yet (sync-mirrors.py)",
    )
    assert owner.read_bytes() == mirror.read_bytes(), (
        "owner page and its .specify/ mirror must be byte-identical"
    )


def test_structure_checker_mirror_byte_identical():
    checker = _require_checker()
    mirror = _require_file(
        CHECKER_MIRROR,
        "checker runtime mirror .specify/scripts/python/analyze-report-check.py "
        "has not landed yet (sync-mirrors.py)",
    )
    assert checker.read_bytes() == mirror.read_bytes(), (
        "checker script and its .specify/ mirror must be byte-identical"
    )


# =========================================================================== #
# US2 — stable IDs, dispositions, cross-round continuity and round record
# =========================================================================== #

def _validation_confirm():
    return {
        "verdict": "confirm",
        "basis": "independent verification",
        "evidence_supported": "requirements.md:1",
        "evidence_not_supported": "none",
    }


def test_c07_c08_c09_c10_owner_ledger_rules():
    text = _owner_text()
    for token in (
        "^[A-Z]-\\d{2}$", "CRITICAL", "HIGH", "MEDIUM", "LOW",
        "`open`", "`fixed`", "`deferred`", "`rejected`",
        "`new`", "`carried`", "`residue`",
        "id", "category", "severity", "claim", "locations", "evidence",
        "disposition", "status", "round", "reason",
        "confirm", "downgrade", "reject", "evidence_supported",
        "evidence_not_supported", "locus", "last colon", "dup-id",
    ):
        assert token in text, (
            f"artifact missing: owner ledger rule token {token!r} has not landed yet (T008)"
        )
    assert re.search(r"1-based-line|1 起始行号", text), (
        "owner page must pin the 1-based line locus grammar"
    )


def test_c11_c12_c13_owner_cross_round_rules():
    text = _owner_text()
    for token in (
        "digest_provenance", "digest_authority",
        "carried-unverified", "carried-authoritative", "supplied",
        "unverified", "权威轮", "New", "Resolved", "Carried over",
        "residue", "byte-identical",
    ):
        assert token in text, (
            f"artifact missing: owner cross-round rule token {token!r} has not landed yet (T009)"
        )
    assert re.search(r"逐字节相同|verbatim", text), (
        "owner page must pin verbatim carried authority entries and byte-identical submissions"
    )


def test_c14_c15_owner_round_record_rules():
    text = _owner_text()
    for token in (
        "schema_version", "recorded_at", "mode", "verdict", "scope",
        "passes_run", "sampling", "touched_loci", "reused_domains", "carried",
        "full", "c-h-only", "findings", "zero-findings",
        "round.json", "永久", "无自动清理",
    ):
        assert token in text, (
            f"artifact missing: owner round-record token {token!r} has not landed yet (T010)"
        )
    assert "ISO-8601" in text, "owner page must pin recorded_at as ISO-8601 UTC"


def test_c07_id_shape_uniqueness_and_dup_id(tmp_path: Path):
    repo, spec = _make_repo(tmp_path / "dup")
    findings = [
        _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1),
        _finding("I-01", severity="LOW", disposition="open", status="new", round=1,
                 claim="second claim with the same id"),
    ]
    _write_round(spec, repo, 1, findings)
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc.returncode == 1
    assert "dup-id" in _codes(payload), payload

    repo2, spec2 = _make_repo(tmp_path / "shape")
    bad = _finding("I-1", severity="MEDIUM", disposition="open", status="new", round=1)
    _write_round(spec2, repo2, 1, [bad])
    proc2, payload2 = _run_json(["--spec-dir", spec2, "--repo", repo2])
    assert proc2.returncode == 1
    assert "id-shape" in _codes(payload2), payload2

    repo3, spec3 = _make_repo(tmp_path / "prefix")
    mismatch = _finding("I-01", category="ambiguity", severity="MEDIUM",
                        disposition="open", status="new", round=1)
    _write_round(spec3, repo3, 1, [mismatch])
    proc3, payload3 = _run_json(["--spec-dir", spec3, "--repo", repo3])
    assert proc3.returncode == 1
    assert "id-category-mismatch" in _codes(payload3), payload3


def test_c08_minimal_fields_and_conditional_requirements(tmp_path: Path):
    cases = []
    base = _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1)

    def mutate(**changes):
        rec = dict(base)
        rec.update(changes)
        for key, value in changes.items():
            if value is None:
                rec.pop(key, None)
        return rec

    cases.append(("missing-field", mutate(claim=None)))
    cases.append(("invalid-severity", mutate(severity="BLOCKER")))
    cases.append(("invalid-status", mutate(status="closed")))
    cases.append(("invalid-disposition", mutate(disposition="wontfix")))
    cases.append(("missing-reason", mutate(disposition="deferred")))
    cases.append(("missing-reason", mutate(disposition="rejected", reason="")))
    cases.append(("invalid-validation",
                  mutate(severity="HIGH", disposition="open", status="new", round=1)))
    cases.append(("invalid-field", mutate(locations=[])))
    cases.append(("invalid-field", mutate(evidence="")))
    cases.append(("invalid-field", mutate(round=2)))
    for index, (expected_code, record) in enumerate(cases):
        repo, spec = _make_repo(tmp_path / f"case_{index}")
        _write_round(spec, repo, 1, [record])
        proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
        assert proc.returncode == 1, f"case {index} must fail: {record}"
        assert expected_code in _codes(payload), (
            f"case {index} expected {expected_code}, got {sorted(_codes(payload))}"
        )


def test_c09_locus_grammar_invalid_forms(tmp_path: Path):
    bad_loci = ["no-colon", ":12", "requirements.md:abc", "requirements.md:0",
                "requirements.md:-1", "requirements.md:1\nsecond",
                "../outside.md:1", "src/../../outside.md:1"]
    for index, locus in enumerate(bad_loci):
        repo, spec = _make_repo(tmp_path / f"locus_{index}")
        record = _finding("I-01", locations=[locus], disposition="open", status="new", round=1)
        _write_round(spec, repo, 1, [record])
        proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
        assert proc.returncode == 1, f"bad locus {locus!r} must fail"
        assert "invalid-location" in _codes(payload), (locus, payload)


def test_c10_disposition_closed_set_and_reason(tmp_path: Path):
    repo, spec = _make_repo(tmp_path)
    entry = _line_entry("src/target.txt", 2, "beta")
    findings = [
        _finding("I-01", disposition="open", status="new", round=1),
        _finding("I-02", disposition="deferred", reason="wait for upstream", status="new", round=1),
        _finding("I-03", disposition="rejected", reason="false positive", status="new", round=1),
        _finding("I-04", disposition="fixed", status="new", round=1),
    ]
    _write_round(spec, repo, 1, findings, entries={"I-04": entry})
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["status"] == "ok"


def test_c11_two_round_id_continuity_and_closed_row_retention(tmp_path: Path):
    repo, spec = _make_repo(tmp_path)
    entry = _line_entry("src/target.txt", 2, "beta")
    r1 = [
        _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1),
        _finding("I-02", severity="LOW", disposition="open", status="new", round=1),
        _finding("I-03", severity="HIGH", disposition="fixed", status="new", round=1,
                 validation=_validation_confirm()),
        _finding("I-04", severity="MEDIUM", disposition="rejected", status="new", round=1,
                 reason="false positive"),
    ]
    _write_round(spec, repo, 1, r1, entries={"I-03": entry})
    r2 = [
        _finding("I-01", severity="MEDIUM", disposition="open", status="carried", round=2),
        _finding("I-02", severity="LOW", disposition="open", status="carried", round=2),
        _finding("I-03", severity="HIGH", disposition="fixed", status="carried", round=2,
                 validation=_validation_confirm()),
        _finding("I-04", severity="MEDIUM", disposition="rejected", status="carried", round=2,
                 reason="false positive"),
        _finding("A-01", category="ambiguity", severity="MEDIUM", disposition="open",
                 status="new", round=2),
    ]
    round2 = _write_round(
        spec, repo, 2, r2, entries={"I-03": entry},
        meta={"digest_provenance": {"I-03": "carried-authoritative"},
              "digest_authority": {"I-03": 1}},
    )
    round1_snapshot = _snapshot_tree(spec / "analyze-reports" / "round-01")
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["delta"]["new"] == ["A-01"]
    assert payload["delta"]["resolved"] == ["I-03"]
    assert payload["delta"]["carried_over"] == ["I-01", "I-02"]
    assert payload["delta"]["excluded_rejected"] == ["I-04"]
    ledger_ids = {json.loads(line)["id"]
                  for line in (round2 / "findings.jsonl").read_text(encoding="utf-8").splitlines()}
    assert _report_ids((round2 / "report.md").read_text(encoding="utf-8")) == ledger_ids
    assert _snapshot_tree(spec / "analyze-reports" / "round-01") == round1_snapshot


def test_c11_cross_round_negatives(tmp_path: Path):
    entry = _line_entry("src/target.txt", 2, "beta")

    def base_repo(name):
        repo, spec = _make_repo(tmp_path / name)
        r1 = [
            _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1),
            _finding("I-02", severity="HIGH", disposition="fixed", status="new", round=1,
                     validation=_validation_confirm()),
            _finding("I-03", severity="MEDIUM", disposition="rejected", status="new", round=1,
                     reason="false positive"),
        ]
        _write_round(spec, repo, 1, r1, entries={"I-02": entry})
        return repo, spec

    # prior-id-lost
    repo, spec = base_repo("lost")
    _write_round(spec, repo, 2, [
        _finding("I-02", severity="HIGH", disposition="fixed", status="carried", round=2,
                 validation=_validation_confirm()),
    ], entries={"I-02": entry},
       meta={"digest_provenance": {"I-02": "carried-authoritative"},
             "digest_authority": {"I-02": 1}})
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc.returncode == 1 and "prior-id-lost" in _codes(payload), payload

    # prior-id-relisted as new
    repo, spec = base_repo("relisted")
    _write_round(spec, repo, 2, [
        _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=2),
        _finding("I-02", severity="HIGH", disposition="fixed", status="carried", round=2,
                 validation=_validation_confirm()),
        _finding("I-03", severity="MEDIUM", disposition="rejected", status="carried", round=2,
                 reason="false positive"),
    ], entries={"I-02": entry},
       meta={"digest_provenance": {"I-02": "carried-authoritative"},
             "digest_authority": {"I-02": 1}})
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc.returncode == 1 and "prior-id-relisted" in _codes(payload), payload

    # prior closed row disposition changed (rejected -> fixed)
    repo, spec = base_repo("closed-changed")
    _write_round(spec, repo, 2, [
        _finding("I-01", severity="MEDIUM", disposition="open", status="carried", round=2),
        _finding("I-02", severity="HIGH", disposition="fixed", status="carried", round=2,
                 validation=_validation_confirm()),
        _finding("I-03", severity="MEDIUM", disposition="fixed", status="carried", round=2,
                 validation=_validation_confirm()),
    ], entries={"I-02": entry, "I-03": entry},
       meta={"digest_provenance": {"I-02": "carried-authoritative",
                                   "I-03": "supplied"},
             "digest_authority": {"I-02": 1, "I-03": 2}})
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc.returncode == 1 and "prior-closed-changed" in _codes(payload), payload

    # id reassigned (claim changed on carried ID)
    repo, spec = base_repo("reassigned")
    _write_round(spec, repo, 2, [
        _finding("I-01", severity="MEDIUM", disposition="open", status="carried", round=2,
                 claim="a different finding reusing the old id"),
        _finding("I-02", severity="HIGH", disposition="fixed", status="carried", round=2,
                 validation=_validation_confirm()),
        _finding("I-03", severity="MEDIUM", disposition="rejected", status="carried", round=2,
                 reason="false positive"),
    ], entries={"I-02": entry},
       meta={"digest_provenance": {"I-02": "carried-authoritative"},
             "digest_authority": {"I-02": 1}})
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc.returncode == 1 and "id-reassigned" in _codes(payload), payload

    # unknown carried id
    repo, spec = base_repo("unknown-carried")
    _write_round(spec, repo, 2, [
        _finding("I-01", severity="MEDIUM", disposition="open", status="carried", round=2),
        _finding("I-02", severity="HIGH", disposition="fixed", status="carried", round=2,
                 validation=_validation_confirm()),
        _finding("I-03", severity="MEDIUM", disposition="rejected", status="carried", round=2,
                 reason="false positive"),
        _finding("I-99", severity="LOW", disposition="open", status="carried", round=2),
    ], entries={"I-02": entry},
       meta={"digest_provenance": {"I-02": "carried-authoritative"},
             "digest_authority": {"I-02": 1}})
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc.returncode == 1 and "carried-id-unknown" in _codes(payload), payload


def test_c12_c_h_only_residue_row_set_equality(tmp_path: Path):
    entry = _line_entry("src/target.txt", 2, "beta")

    def base_repo(name):
        repo, spec = _make_repo(tmp_path / name)
        r1 = [
            _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1),
            _finding("I-02", severity="LOW", disposition="open", status="new", round=1),
            _finding("I-03", severity="HIGH", disposition="open", status="new", round=1,
                     validation=_validation_confirm()),
            _finding("I-04", severity="MEDIUM", disposition="fixed", status="new", round=1),
            _finding("I-05", severity="MEDIUM", disposition="rejected", status="new", round=1,
                     reason="false positive"),
        ]
        _write_round(spec, repo, 1, r1, entries={"I-04": entry})
        return repo, spec

    repo, spec = base_repo("ok")
    r2 = [
        _finding("I-01", severity="MEDIUM", disposition="deferred", status="residue", round=2,
                 reason="deferred to next full round"),
        _finding("I-02", severity="LOW", disposition="open", status="residue", round=2,
                 reason="not re-adjudicated in c-h-only"),
        _finding("I-03", severity="HIGH", disposition="open", status="carried", round=2,
                 validation=_validation_confirm()),
        _finding("I-04", severity="MEDIUM", disposition="fixed", status="carried", round=2),
        _finding("I-05", severity="MEDIUM", disposition="rejected", status="carried", round=2,
                 reason="false positive"),
    ]
    _write_round(spec, repo, 2, r2, entries={"I-04": entry},
                 meta={"mode": "c-h-only",
                       "digest_provenance": {"I-04": "carried-authoritative"},
                       "digest_authority": {"I-04": 1}})
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["delta"]["resolved"] == ["I-04"]
    assert payload["delta"]["carried_over"] == ["I-01", "I-02", "I-03"]
    assert payload["delta"]["excluded_rejected"] == ["I-05"]

    # residue missing: prior open M/L I-02 represented as carried instead of residue
    repo2, spec2 = base_repo("missing")
    _write_round(spec2, repo2, 2, [
        _finding("I-01", severity="MEDIUM", disposition="deferred", status="residue", round=2,
                 reason="deferred"),
        _finding("I-02", severity="LOW", disposition="open", status="carried", round=2,
                 reason="not re-adjudicated"),
        _finding("I-03", severity="HIGH", disposition="open", status="carried", round=2,
                 validation=_validation_confirm()),
        _finding("I-04", severity="MEDIUM", disposition="fixed", status="carried", round=2),
        _finding("I-05", severity="MEDIUM", disposition="rejected", status="carried", round=2,
                 reason="false positive"),
    ], entries={"I-04": entry},
       meta={"mode": "c-h-only",
             "digest_provenance": {"I-04": "carried-authoritative"},
             "digest_authority": {"I-04": 1}})
    proc2, payload2 = _run_json(["--spec-dir", spec2, "--repo", repo2, "--round", "02"])
    assert proc2.returncode == 1 and "residue-missing" in _codes(payload2), payload2

    # residue extra: open HIGH I-03 listed as residue
    repo3, spec3 = base_repo("extra")
    _write_round(spec3, repo3, 2, [
        _finding("I-01", severity="MEDIUM", disposition="deferred", status="residue", round=2,
                 reason="deferred"),
        _finding("I-02", severity="LOW", disposition="open", status="residue", round=2,
                 reason="not re-adjudicated"),
        _finding("I-03", severity="HIGH", disposition="open", status="residue", round=2,
                 reason="wrong bucket", validation=_validation_confirm()),
        _finding("I-04", severity="MEDIUM", disposition="fixed", status="carried", round=2),
        _finding("I-05", severity="MEDIUM", disposition="rejected", status="carried", round=2,
                 reason="false positive"),
    ], entries={"I-04": entry},
       meta={"mode": "c-h-only",
             "digest_provenance": {"I-04": "carried-authoritative"},
             "digest_authority": {"I-04": 1}})
    proc3, payload3 = _run_json(["--spec-dir", spec3, "--repo", repo3, "--round", "02"])
    assert proc3.returncode == 1 and "residue-extra" in _codes(payload3), payload3

    # residue row without reason
    repo4, spec4 = base_repo("reason")
    _write_round(spec4, repo4, 2, [
        _finding("I-01", severity="MEDIUM", disposition="deferred", status="residue", round=2,
                 reason=""),
        _finding("I-02", severity="LOW", disposition="open", status="residue", round=2,
                 reason="not re-adjudicated"),
        _finding("I-03", severity="HIGH", disposition="open", status="carried", round=2,
                 validation=_validation_confirm()),
        _finding("I-04", severity="MEDIUM", disposition="fixed", status="carried", round=2),
        _finding("I-05", severity="MEDIUM", disposition="rejected", status="carried", round=2,
                 reason="false positive"),
    ], entries={"I-04": entry},
       meta={"mode": "c-h-only",
             "digest_provenance": {"I-04": "carried-authoritative"},
             "digest_authority": {"I-04": 1}})
    proc4, payload4 = _run_json(["--spec-dir", spec4, "--repo", repo4, "--round", "02"])
    assert proc4.returncode == 1 and "missing-reason" in _codes(payload4), payload4

    # c-h-only on round 1 is invalid
    repo5, spec5 = _make_repo(tmp_path / "r1")
    _write_round(spec5, repo5, 1,
                 [_finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1)],
                 meta={"mode": "c-h-only"})
    proc5, payload5 = _run_json(["--spec-dir", spec5, "--repo", repo5])
    assert proc5.returncode == 1 and "mode-invalid" in _codes(payload5), payload5


def test_c13_delta_buckets_disjoint_and_new_fixed_only_new(tmp_path: Path):
    repo, spec = _make_repo(tmp_path)
    entry = _line_entry("src/target.txt", 2, "beta")
    r1 = [
        _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1),
        _finding("I-02", severity="LOW", disposition="open", status="new", round=1),
        _finding("I-03", severity="MEDIUM", disposition="rejected", status="new", round=1,
                 reason="false positive"),
        _finding("I-04", severity="MEDIUM", disposition="fixed", status="new", round=1),
    ]
    _write_round(spec, repo, 1, r1, entries={"I-04": entry})
    proc1, payload1 = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc1.returncode == 0, proc1.stdout + proc1.stderr
    assert payload1["delta"]["new"] == ["I-01", "I-02", "I-03", "I-04"]
    assert payload1["delta"]["resolved"] == []
    assert payload1["delta"]["carried_over"] == []

    r2 = [
        _finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=2),
        _finding("I-02", severity="LOW", disposition="open", status="carried", round=2),
        _finding("I-03", severity="MEDIUM", disposition="rejected", status="carried", round=2,
                 reason="false positive"),
        _finding("I-04", severity="MEDIUM", disposition="fixed", status="carried", round=2),
        _finding("A-01", category="ambiguity", severity="MEDIUM", disposition="fixed",
                 status="new", round=2),
        _finding("A-02", category="ambiguity", severity="LOW", disposition="open",
                 status="new", round=2),
    ]
    _write_round(spec, repo, 2, r2, entries={"I-01": entry, "I-04": entry, "A-01": entry},
                 meta={"digest_provenance": {
                     "I-01": "supplied", "I-04": "carried-authoritative", "A-01": "supplied"},
                       "digest_authority": {"I-01": 2, "I-04": 1, "A-01": 2}})
    proc2, payload2 = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc2.returncode == 0, proc2.stdout + proc2.stderr
    delta = payload2["delta"]
    assert delta["new"] == ["A-01", "A-02"]
    assert delta["resolved"] == ["I-01", "I-04"]
    assert delta["carried_over"] == ["I-02"]
    assert delta["excluded_rejected"] == ["I-03"]
    buckets = [set(delta["new"]), set(delta["resolved"]), set(delta["carried_over"])]
    assert not (buckets[0] & buckets[1])
    assert not (buckets[0] & buckets[2])
    assert not (buckets[1] & buckets[2])
    assert "A-01" not in buckets[1], "a new fixed+match ID must count only as New"


def test_c14_round_json_required_fields_and_incremental_persistence(tmp_path: Path):
    required_fields = (
        "schema_version", "round", "recorded_at", "mode", "verdict", "scope",
        "passes_run", "sampling", "touched_loci", "reused_domains", "carried",
    )

    def build_case(base, meta_over=None):
        repo, spec = _make_repo(base)
        _write_round(
            spec, repo, 1,
            [_finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1)],
            meta=meta_over,
        )
        return repo, spec

    mutations = []
    for field in required_fields:
        mutations.append(("round-field", lambda doc, f=field: doc.pop(f, None)))
    mutations.extend([
        ("round-field", lambda doc: doc.update({"schema_version": 2})),
        ("round-field", lambda doc: doc.update({"round": 2})),
        ("round-field", lambda doc: doc.update({"recorded_at": "not-a-date"})),
        ("round-field", lambda doc: doc.update({"mode": "partial"})),
        ("round-field", lambda doc: doc.update({"verdict": "bogus"})),
        ("round-field", lambda doc: doc.update({"scope": ""})),
        ("round-field", lambda doc: doc.update({"passes_run": []})),
        ("round-field", lambda doc: doc.update({"sampling": ""})),
        ("round-field", lambda doc: doc.update({"touched_loci": ["no-colon"]})),
        ("round-field", lambda doc: doc.update({
            "reused_domains": [{"path": "requirements.md", "sha256": "bad"}]})),
        ("round-field", lambda doc: doc.update({
            "carried": [{"id": "I-01", "disposition": "open"}]})),
    ])
    for index, (expected_code, mutate) in enumerate(mutations):
        repo, spec = build_case(tmp_path / f"mut_{index}")
        round_dir = spec / "analyze-reports" / "round-01"
        doc = json.loads((round_dir / "round.json").read_text(encoding="utf-8"))
        mutate(doc)
        (round_dir / "round.json").write_text(
            json.dumps(doc, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
        assert proc.returncode == 1, f"mutation {index} must fail"
        assert expected_code in _codes(payload), (
            f"mutation {index} expected {expected_code}, got {sorted(_codes(payload))}"
        )

    # incremental round persists touched_loci / reused_domains / carried into that round.json
    repo, spec = _make_repo(tmp_path / "incremental")
    reused = {"path": "requirements.md", "sha256": _sha_text(
        (repo / "requirements.md").read_text(encoding="utf-8"))}
    _write_round(spec, repo, 1, [
        _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1)])
    round2 = _write_round(
        spec, repo, 2,
        [_finding("I-01", severity="MEDIUM", disposition="open", status="carried", round=2)],
        meta={"touched_loci": ["src/target.txt:2"], "reused_domains": [reused]},
    )
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    round_doc = json.loads((round2 / "round.json").read_text(encoding="utf-8"))
    assert round_doc["touched_loci"] == ["src/target.txt:2"]
    assert round_doc["reused_domains"] == [reused]
    assert round_doc["carried"] == [
        {"id": "I-01", "disposition": "open", "reason": ""}]


def test_c15_prior_round_directory_bytes_unchanged(tmp_path: Path):
    repo, spec = _make_repo(tmp_path)
    _write_round(spec, repo, 1, [
        _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1)])
    before = _snapshot_tree(spec / "analyze-reports" / "round-01")
    _write_round(spec, repo, 2, [
        _finding("I-01", severity="MEDIUM", disposition="open", status="carried", round=2)])
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert _snapshot_tree(spec / "analyze-reports" / "round-01") == before
    text = _owner_text()
    assert re.search(r"不覆盖|MUST NOT be overwritten|never overwritten", text, re.I)
    assert re.search(r"永久|permanent|retriev", text, re.I)


def test_c11_c18_no_authority_branch_unverified_and_first_authority(tmp_path: Path):
    # --- Case A: prior fixed declaration had a stale entry (never an authority) ---
    repo, spec = _make_repo(tmp_path / "stale-no-authority")
    entry_v1 = _line_entry("src/target.txt", 2, "beta-v1")
    _write_round(
        spec, repo, 1,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="new", round=1)],
        entries={"I-01": entry_v1},
        meta={"digest_provenance": {"I-01": "supplied"},
              "digest_authority": {"I-01": None}},
    )
    proc1, payload1 = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc1.returncode == 1
    assert _digest_result(payload1, "I-01")["verdict"] == "stale"
    assert _digest_result(payload1, "I-01")["closure_evidence"] is False

    _write_round(
        spec, repo, 2,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=2)],
        entries={"I-01": entry_v1},
        meta={"digest_provenance": {"I-01": "carried-unverified"},
              "digest_authority": {"I-01": None}},
    )
    proc2, payload2 = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc2.returncode == 1
    res2 = _digest_result(payload2, "I-01")
    assert res2["verdict"] == "stale"
    assert res2["closure_evidence"] is False
    assert res2.get("marker") == "carried-unverified"
    assert payload2["delta"]["carried_over"] == ["I-01"]
    assert payload2["delta"]["resolved"] == []
    assert "carried-fixed-unverified" in _codes(payload2), payload2

    # anchored line reverts to the recorded after_text: entry would match, but the
    # carried-unverified marker still blocks closure evidence and Resolved
    (repo / "src" / "target.txt").write_text("alpha\nbeta-v1\ngamma\n", encoding="utf-8")
    _write_round(
        spec, repo, 3,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=3)],
        entries={"I-01": entry_v1},
        meta={"digest_provenance": {"I-01": "carried-unverified"},
              "digest_authority": {"I-01": None}},
    )
    proc3, payload3 = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "03"])
    assert proc3.returncode == 1
    res3 = _digest_result(payload3, "I-01")
    assert res3["verdict"] == "match"  # file conditions hold, but marker is not verdict
    assert res3["closure_evidence"] is False
    assert payload3["delta"]["carried_over"] == ["I-01"]
    assert payload3["delta"]["resolved"] == []
    assert "carried-fixed-unverified" in _codes(payload3), payload3

    # R-01 discriminator: byte-identical entry explicitly supplied this round becomes
    # the first authoritative round and restores Resolved
    _write_round(
        spec, repo, 4,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=4)],
        entries={"I-01": entry_v1},
        meta={"digest_provenance": {"I-01": "supplied"},
              "digest_authority": {"I-01": 4}},
    )
    proc4, payload4 = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "04"])
    assert proc4.returncode == 0, proc4.stdout + proc4.stderr
    res4 = _digest_result(payload4, "I-01")
    assert res4["verdict"] == "match"
    assert res4["closure_evidence"] is True
    assert res4["marker"] == "supplied"
    assert payload4["delta"]["resolved"] == ["I-01"]

    # --- Case B: no-authority branch with missing digest, then supplied entry ---
    repo_b, spec_b = _make_repo(tmp_path / "missing-no-authority")
    _write_round(
        spec_b, repo_b, 1,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="new", round=1)],
        entries={},
        meta={"digest_provenance": {"I-01": "supplied"},
              "digest_authority": {"I-01": None}},
    )
    proc_b1, payload_b1 = _run_json(["--spec-dir", spec_b, "--repo", repo_b])
    assert proc_b1.returncode == 1
    assert _digest_result(payload_b1, "I-01")["verdict"] == "missing-digest"
    assert _digest_result(payload_b1, "I-01")["closure_evidence"] is False

    _write_round(
        spec_b, repo_b, 2,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=2)],
        entries={},
        meta={"digest_provenance": {"I-01": "carried-unverified"},
              "digest_authority": {"I-01": None}},
    )
    proc_b2, payload_b2 = _run_json(["--spec-dir", spec_b, "--repo", repo_b, "--round", "02"])
    assert proc_b2.returncode == 1
    assert _digest_result(payload_b2, "I-01")["verdict"] == "missing-digest"
    assert payload_b2["delta"]["carried_over"] == ["I-01"]
    assert payload_b2["delta"]["resolved"] == []

    entry_beta = _line_entry("src/target.txt", 2, "beta")
    _write_round(
        spec_b, repo_b, 3,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=3)],
        entries={"I-01": entry_beta},
        meta={"digest_provenance": {"I-01": "supplied"},
              "digest_authority": {"I-01": 3}},
    )
    proc_b3, payload_b3 = _run_json(["--spec-dir", spec_b, "--repo", repo_b, "--round", "03"])
    assert proc_b3.returncode == 0, proc_b3.stdout + proc_b3.stderr
    assert _digest_result(payload_b3, "I-01")["verdict"] == "match"
    assert _digest_result(payload_b3, "I-01")["closure_evidence"] is True
    assert payload_b3["delta"]["resolved"] == ["I-01"]


def test_c11_c18_authority_verbatim_stale_and_reanchor(tmp_path: Path):
    entry_beta = _line_entry("src/target.txt", 2, "beta")
    repo, spec = _make_repo(tmp_path / "authority")
    _write_round(
        spec, repo, 1,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="new", round=1)],
        entries={"I-01": entry_beta},
        meta={"digest_provenance": {"I-01": "supplied"},
              "digest_authority": {"I-01": 1}},
    )
    proc1, payload1 = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc1.returncode == 0, proc1.stdout + proc1.stderr
    assert _digest_result(payload1, "I-01")["verdict"] == "match"
    assert _digest_result(payload1, "I-01")["closure_evidence"] is True
    assert payload1["delta"]["new"] == ["I-01"]
    assert payload1["delta"]["resolved"] == []

    _write_round(
        spec, repo, 2,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=2)],
        entries={"I-01": entry_beta},
        meta={"digest_provenance": {"I-01": "carried-authoritative"},
              "digest_authority": {"I-01": 1}},
    )
    proc2, payload2 = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc2.returncode == 0, proc2.stdout + proc2.stderr
    assert _digest_result(payload2, "I-01")["closure_evidence"] is True
    assert payload2["delta"]["resolved"] == ["I-01"]

    (repo / "src" / "target.txt").write_text("alpha\nbeta-edited\ngamma\n", encoding="utf-8")
    _write_round(
        spec, repo, 3,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=3)],
        entries={"I-01": entry_beta},
        meta={"digest_provenance": {"I-01": "carried-authoritative"},
              "digest_authority": {"I-01": 1}},
    )
    proc3, payload3 = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "03"])
    assert proc3.returncode == 1
    assert _digest_result(payload3, "I-01")["verdict"] == "stale"
    assert _digest_result(payload3, "I-01")["closure_evidence"] is False
    assert payload3["delta"]["carried_over"] == ["I-01"]
    assert payload3["delta"]["resolved"] == []

    (repo / "src" / "target.txt").write_text("alpha\nbeta-fixed\ngamma\n", encoding="utf-8")
    entry_new = _line_entry("src/target.txt", 2, "beta-fixed")
    _write_round(
        spec, repo, 4,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=4)],
        entries={"I-01": entry_new},
        meta={"digest_provenance": {"I-01": "supplied"},
              "digest_authority": {"I-01": 4}},
    )
    proc4, payload4 = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "04"])
    assert proc4.returncode == 0, proc4.stdout + proc4.stderr
    assert _digest_result(payload4, "I-01")["verdict"] == "match"
    assert _digest_result(payload4, "I-01")["closure_evidence"] is True
    assert payload4["delta"]["resolved"] == ["I-01"]

    _write_round(
        spec, repo, 5,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=5)],
        entries={"I-01": entry_new},
        meta={"digest_provenance": {"I-01": "carried-authoritative"},
              "digest_authority": {"I-01": 4}},
    )
    proc5, payload5 = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "05"])
    assert proc5.returncode == 0, proc5.stdout + proc5.stderr
    assert _digest_result(payload5, "I-01")["closure_evidence"] is True
    assert payload5["delta"]["resolved"] == ["I-01"], "Resolved must persist across later rounds"

    # --- State 4: authority + differing entry not constituting re-anchor -> invalid ---
    def _state4(name, marker):
        repo4, spec4 = _make_repo(tmp_path / name)
        _write_round(
            spec4, repo4, 1,
            [_finding("I-01", severity="MEDIUM", disposition="fixed", status="new", round=1)],
            entries={"I-01": entry_beta},
            meta={"digest_provenance": {"I-01": "supplied"},
                  "digest_authority": {"I-01": 1}},
        )
        entry_other = _line_entry("src/target.txt", 2, "other-text")
        _write_round(
            spec4, repo4, 2,
            [_finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=2)],
            entries={"I-01": entry_other},
            meta={"digest_provenance": {"I-01": marker},
                  "digest_authority": {"I-01": 1}},
        )
        proc4, payload4 = _run_json(["--spec-dir", spec4, "--repo", repo4, "--round", "02"])
        return proc4, payload4

    proc4a, payload4a = _state4("state4-authoritative-mismatch", "carried-authoritative")
    assert proc4a.returncode == 1
    assert _digest_result(payload4a, "I-01")["verdict"] == "invalid"
    assert _digest_result(payload4a, "I-01")["closure_evidence"] is False
    assert payload4a["delta"]["carried_over"] == ["I-01"]
    assert payload4a["delta"]["resolved"] == []

    proc4b, payload4b = _state4("state4-supplied-nonmatch", "supplied")
    assert proc4b.returncode == 1
    assert _digest_result(payload4b, "I-01")["verdict"] == "invalid"
    assert _digest_result(payload4b, "I-01")["closure_evidence"] is False
    assert payload4b["delta"]["carried_over"] == ["I-01"]


def test_c11_retained_rejected_excluded_and_no_digest_required(tmp_path: Path):
    repo, spec = _make_repo(tmp_path / "rejected")
    _write_round(spec, repo, 1, [
        _finding("I-01", severity="MEDIUM", disposition="rejected", status="new", round=1,
                 reason="false positive"),
        _finding("I-02", severity="LOW", disposition="open", status="new", round=1),
    ])
    _write_round(spec, repo, 2, [
        _finding("I-01", severity="MEDIUM", disposition="rejected", status="carried", round=2,
                 reason="false positive"),
        _finding("I-02", severity="LOW", disposition="open", status="carried", round=2),
    ])
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["delta"]["new"] == []
    assert payload["delta"]["resolved"] == []
    assert payload["delta"]["carried_over"] == ["I-02"]
    assert payload["delta"]["excluded_rejected"] == ["I-01"]
    for bucket in ("new", "resolved", "carried_over"):
        assert "I-01" not in payload["delta"][bucket]

    repo2, spec2 = _make_repo(tmp_path / "rejected-orphan-digest")
    entry = _line_entry("src/target.txt", 2, "beta")
    _write_round(spec2, repo2, 1, [
        _finding("I-01", severity="MEDIUM", disposition="rejected", status="new", round=1,
                 reason="false positive"),
        _finding("I-02", severity="LOW", disposition="open", status="new", round=1),
    ], entries={"I-01": entry})
    _write_round(spec2, repo2, 2, [
        _finding("I-01", severity="MEDIUM", disposition="rejected", status="carried", round=2,
                 reason="false positive"),
        _finding("I-02", severity="LOW", disposition="open", status="carried", round=2),
    ], entries={"I-01": entry},
       meta={"digest_provenance": {}, "digest_authority": {}})
    proc2, payload2 = _run_json(["--spec-dir", spec2, "--repo", repo2, "--round", "02"])
    assert proc2.returncode == 1
    assert "digest-orphan" in _codes(payload2), payload2


# =========================================================================== #
# US3 guard surface — digest match / stale / missing-digest / invalid
# =========================================================================== #

def test_c16_c17_digest_schema_and_match(tmp_path: Path):
    repo, spec = _make_repo(tmp_path)
    (repo / "src" / "target.txt").write_text("alpha\n  beta  \ngamma\n", encoding="utf-8")
    entry = _line_entry("src/target.txt", 2, "  beta  ")
    _write_round(
        spec, repo, 1,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="new", round=1)],
        entries={"I-01": entry},
        meta={"digest_provenance": {"I-01": "supplied"},
              "digest_authority": {"I-01": 1}},
    )
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert _digest_result(payload, "I-01")["verdict"] == "match"
    digest_doc = json.loads(
        (spec / "analyze-reports" / "round-01" / "digest.json").read_text(encoding="utf-8"))
    assert digest_doc["schema_version"] == 1
    assert digest_doc["round"] == 1
    assert set(digest_doc["entries"]["I-01"]) == {"locus", "after_text", "sha256"}
    assert digest_doc["entries"]["I-01"]["after_text"] == "  beta  "

    # digest schema_version / round mismatch is a validation failure
    for index, mutate in enumerate((
        lambda doc: doc.update({"schema_version": 2}),
        lambda doc: doc.update({"round": 2}),
    )):
        repo2, spec2 = _make_repo(tmp_path / f"schema_{index}")
        _write_round(
            spec2, repo2, 1,
            [_finding("I-01", severity="MEDIUM", disposition="fixed", status="new", round=1)],
            entries={"I-01": _line_entry("src/target.txt", 2, "beta")},
        )
        digest_path = spec2 / "analyze-reports" / "round-01" / "digest.json"
        doc = json.loads(digest_path.read_text(encoding="utf-8"))
        mutate(doc)
        digest_path.write_text(json.dumps(doc, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        proc2, payload2 = _run_json(["--spec-dir", spec2, "--repo", repo2])
        assert proc2.returncode == 1, f"digest schema mutation {index} must fail"
        assert "digest-schema" in _codes(payload2), payload2


def test_c18_digest_stale_variants(tmp_path: Path):
    variants = [
        ("missing-file", _line_entry("src/missing.txt", 1, "anything")),
        ("line-out-of-range", {
            "locus": "src/target.txt:99", "after_text": "beta", "sha256": _sha_text("beta")}),
        ("changed-text", _line_entry("src/target.txt", 2, "beta-old")),
        ("contradictory-sha256", {
            "locus": "src/target.txt:2", "after_text": "beta",
            "sha256": _sha_text("something-else")}),
    ]
    for name, entry in variants:
        repo, spec = _make_repo(tmp_path / name)
        _write_round(
            spec, repo, 1,
            [_finding("I-01", severity="MEDIUM", disposition="fixed", status="new", round=1)],
            entries={"I-01": entry},
            meta={"digest_provenance": {"I-01": "supplied"},
                  "digest_authority": {"I-01": None}},
        )
        proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
        assert proc.returncode == 1, f"{name} must fail validation"
        res = _digest_result(payload, "I-01")
        assert res["verdict"] == "stale", (name, res)
        assert res["closure_evidence"] is False
        assert payload["delta"]["resolved"] == []
        assert payload["delta"]["new"] == ["I-01"]


def test_c18_digest_missing_and_invalid_entries(tmp_path: Path):
    # missing entry (digest.json present, fixed ID entry absent) -> missing-digest
    repo, spec = _make_repo(tmp_path / "missing")
    _write_round(
        spec, repo, 1,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="new", round=1)],
        entries={},
        meta={"digest_provenance": {"I-01": "supplied"},
              "digest_authority": {"I-01": None}},
    )
    proc, payload = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc.returncode == 1
    assert _digest_result(payload, "I-01")["verdict"] == "missing-digest"
    assert _digest_result(payload, "I-01")["closure_evidence"] is False

    malformed = [
        ("missing-key", {"locus": "src/target.txt:2", "after_text": "beta"}),
        ("bad-locus", {"locus": "no-colon", "after_text": "beta", "sha256": _sha_text("beta")}),
        ("non-positive-line", {
            "locus": "src/target.txt:0", "after_text": "beta", "sha256": _sha_text("beta")}),
        ("bad-sha", {"locus": "src/target.txt:2", "after_text": "beta", "sha256": "ABC"}),
        ("extra-marker-key", {
            "locus": "src/target.txt:2", "after_text": "beta",
            "sha256": _sha_text("beta"), "marker": "unverified"}),
    ]
    for name, entry in malformed:
        repo_i, spec_i = _make_repo(tmp_path / name)
        _write_round(
            spec_i, repo_i, 1,
            [_finding("I-01", severity="MEDIUM", disposition="fixed", status="new", round=1)],
            entries={"I-01": entry},
            meta={"digest_provenance": {"I-01": "supplied"},
                  "digest_authority": {"I-01": None}},
        )
        proc_i, payload_i = _run_json(["--spec-dir", spec_i, "--repo", repo_i])
        assert proc_i.returncode == 1, f"{name} must fail validation"
        res = _digest_result(payload_i, "I-01")
        assert res["verdict"] == "invalid", (name, res)
        assert res["closure_evidence"] is False
        assert payload_i["delta"]["resolved"] == []


def test_c20_supplied_missing_entry_with_prior_authority_is_missing_digest(tmp_path: Path):
    # C-18: missing entry -> missing-digest (invalid is only for an existing,
    # structurally invalid entry); holds for supplied + prior-authority too.
    repo, spec = _make_repo(tmp_path / "supplied-missing-authority")
    entry = _line_entry("src/target.txt", 2, "beta")
    _write_round(
        spec, repo, 1,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="new", round=1)],
        entries={"I-01": entry},
        meta={"digest_provenance": {"I-01": "supplied"},
              "digest_authority": {"I-01": 1}},
    )
    proc1, payload1 = _run_json(["--spec-dir", spec, "--repo", repo])
    assert proc1.returncode == 0, proc1.stdout + proc1.stderr
    assert _digest_result(payload1, "I-01")["verdict"] == "match"

    _write_round(
        spec, repo, 2,
        [_finding("I-01", severity="MEDIUM", disposition="fixed", status="carried", round=2)],
        entries={},
        meta={"digest_provenance": {"I-01": "supplied"},
              "digest_authority": {"I-01": 1}},
    )
    proc2, payload2 = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc2.returncode == 1
    res = _digest_result(payload2, "I-01")
    assert res["verdict"] == "missing-digest", res
    assert res["closure_evidence"] is False
    assert payload2["delta"]["carried_over"] == ["I-01"]
    assert payload2["delta"]["resolved"] == []


# =========================================================================== #
# FR-021 checker CLI probes, FR-020 (d)/(e), C-33 EAS drift guard, structure
# =========================================================================== #

def test_c19_checker_help_version_and_unknown_option(tmp_path: Path):
    _require_checker()
    repo, spec = _make_repo(tmp_path)
    _write_round(spec, repo, 1, [], entries={},
                 report="# Analyze Report\n\nVerdict: zero-findings\n")
    before = _snapshot_tree(repo)
    short_help = _run_checker(["-h"])
    long_help = _run_checker(["--help"])
    assert short_help.returncode == 0 and long_help.returncode == 0
    assert short_help.stdout == long_help.stdout, "-h and --help must print the same body"
    body = long_help.stdout
    for label in ("usage", "options", "side-effects", "exit-codes"):
        assert label in body, f"help body missing mandatory label {label!r}"
    version = _run_checker(["--version"])
    assert version.returncode == 0
    lines = version.stdout.strip().splitlines()
    assert len(lines) == 1, f"--version must print one line, got {lines!r}"
    assert re.match(r"^analyze-report-check\.py \S+$", lines[0]), lines[0]
    match = re.search(r'(?m)^version = "([^"]+)"', PYPROJECT.read_text(encoding="utf-8"))
    assert match and lines[0].split()[1] == match.group(1)
    unknown = _run_checker(["--not-a-declared-option"])
    assert unknown.returncode == 2, "an undeclared option must be rejected with exit 2"
    assert _snapshot_tree(repo) == before, "flag-only invocations must write nothing"


def test_c19_checker_defaults_and_input_errors(tmp_path: Path):
    _require_checker()
    repo, spec = _make_repo(tmp_path / "defaults")
    _write_round(spec, repo, 1, [
        _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1)])
    _write_round(spec, repo, 2, [
        _finding("I-01", severity="MEDIUM", disposition="open", status="carried", round=2)])

    proc, payload = _run_json(["--spec-dir", spec])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["round"] == 2, "default --round must be the maximum existing round-NN"
    assert Path(payload["repo"]).resolve() == repo.resolve(), (
        "default --repo must be the nearest ancestor of --spec-dir containing .specify/")
    for key in ("status", "exit_code", "spec_dir", "repo", "round", "errors",
                "digest_verdicts", "delta"):
        assert key in payload, f"checker JSON output missing key {key}"
    for key in ("prior_round", "new", "resolved", "carried_over", "excluded_rejected"):
        assert key in payload["delta"], f"checker delta missing key {key}"

    proc_r1, payload_r1 = _run_json(["--spec-dir", spec, "--round", "01"])
    assert proc_r1.returncode == 0 and payload_r1["round"] == 1
    proc_explicit, _ = _run_json(["--spec-dir", spec, "--repo", repo, "--round", "02"])
    assert proc_explicit.returncode == 0

    missing_arg = _run_checker([])
    assert missing_arg.returncode == 2, "missing --spec-dir must be exit 2"
    missing_dir = _run_checker(["--spec-dir", tmp_path / "does-not-exist"])
    assert missing_dir.returncode == 2, "missing spec dir must be exit 2"
    invalid_round = _run_checker(["--spec-dir", spec, "--round", "2"])
    assert invalid_round.returncode == 2, "invalid --round grammar must be exit 2"
    missing_round = _run_checker(["--spec-dir", spec, "--round", "09"])
    assert missing_round.returncode == 2, "missing target round must be exit 2"
    spec_is_file = _run_checker(["--spec-dir", repo / "requirements.md"])
    assert spec_is_file.returncode == 2, "non-directory spec path must be exit 2"

    # unparseable JSON / JSONL is an input error (exit 2), never a silent green
    repo2, spec2 = _make_repo(tmp_path / "unparseable")
    round_dir = _write_round(spec2, repo2, 1, [
        _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1)])
    (round_dir / "digest.json").write_text("{not-json\n", encoding="utf-8")
    proc_json, payload_json = _run_json(["--spec-dir", spec2, "--repo", repo2])
    assert proc_json.returncode == 2
    assert payload_json is not None and payload_json["status"] == "input-error"

    repo3, spec3 = _make_repo(tmp_path / "unparseable-jsonl")
    round_dir3 = _write_round(spec3, repo3, 1, [
        _finding("I-01", severity="MEDIUM", disposition="open", status="new", round=1)])
    (round_dir3 / "findings.jsonl").write_text("{not-json\n", encoding="utf-8")
    proc_jsonl, payload_jsonl = _run_json(["--spec-dir", spec3, "--repo", repo3])
    assert proc_jsonl.returncode == 2
    assert payload_jsonl is not None and payload_jsonl["status"] == "input-error"

    # validation failure exit 1 with structured payload
    repo4, spec4 = _make_repo(tmp_path / "validation-fail")
    _write_round(spec4, repo4, 1, [
        _finding("I-01", severity="MEDIUM", disposition="deferred", status="new", round=1)])
    proc_fail, payload_fail = _run_json(["--spec-dir", spec4, "--repo", repo4])
    assert proc_fail.returncode == 1
    assert payload_fail["status"] == "fail"
    assert payload_fail["exit_code"] == 1
    assert payload_fail["errors"], "validation failure must list failed items"


def test_fr020_d_coverage_command_form_and_stale_count_zero():
    fixed_form = "account-clause-coverage.py --spec-dir <spec-dir>"
    stale_re = re.compile(r"account-clause-coverage\.py --spec(?![-\w])")
    for face in ANALYZE_FACES:
        text = face.read_text(encoding="utf-8")
        assert fixed_form in text, (
            f"artifact missing: fixed --spec-dir coverage command form not landed in "
            f"{face.relative_to(ROOT)} (T019)"
        )
        assert not stale_re.search(text), (
            f"stale --spec <spec-dir> form survives in {face.relative_to(ROOT)}"
        )
    assert ENGINE_COVERAGE.is_file(), "artifact missing: coverage engine"
    ok = subprocess.run(
        [sys.executable, str(ENGINE_COVERAGE), "--spec-dir",
         ".specify/specs/126-analyze-report-persistence"],
        cwd=str(ROOT), capture_output=True, text=True, timeout=120,
    )
    assert ok.returncode != 2 and "unrecognized option" not in ok.stderr, (
        f"engine must accept --spec-dir (got rc={ok.returncode}): {ok.stderr}")
    bad = subprocess.run(
        [sys.executable, str(ENGINE_COVERAGE), "--spec",
         ".specify/specs/126-analyze-report-persistence"],
        cwd=str(ROOT), capture_output=True, text=True, timeout=120,
    )
    assert bad.returncode == 2 and "unrecognized option: --spec" in bad.stderr, (
        f"--spec must remain an unrecognized option: rc={bad.returncode} {bad.stderr}")
    guard_text = CLAUSE_COVERAGE_TEST.read_text(encoding="utf-8")
    assert 'assert "--spec" in line' in guard_text
    assert 'assert "--freeze" not in line' in guard_text


def test_fr020_e_owner_single_definition_point():
    owner = _require_owner()
    ls = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "*.md"],
        capture_output=True, text=True, timeout=60,
    )
    assert ls.returncode == 0, ls.stderr
    tracked = [line for line in ls.stdout.splitlines() if line.strip()]
    rel_owner = owner.relative_to(ROOT).as_posix()
    assert rel_owner in tracked, (
        "artifact missing: owner page is not tracked by git ls-files; stage the owner page "
        "before running the FR-014 definition-point guard (residue L-01)"
    )
    excluded = (
        ".specify/", ".claude/", ".github/", ".qoder/", ".opencode/",
        "tests/", "docs/reference/history/", "feedback/",
    )
    signature_groups = (
        ("report.md", "findings.jsonl", "digest.json", "round.json"),
        ("^[A-Z]-\\d{2}$",),
        ("`open`", "`fixed`", "`deferred`", "`rejected`"),
        ("after_text", "sha256"),
        ("touched_loci", "reused_domains"),
    )
    hits = []
    for rel in tracked:
        if rel.startswith(excluded):
            continue
        path = ROOT / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if all(all(tok in text for tok in group) for group in signature_groups):
            hits.append(rel)
    assert hits == [rel_owner], (
        f"definition point count must be 1 (owner page only), got {sorted(hits)}"
    )


def test_fr020_e_pointer_list_and_consumer_pointers():
    text = _owner_text()
    for pointer in (
        "skills/internal/analyze-artifacts/SKILL.md",
        "skills/external/sdd-loop-driver/references/dispatch-recipes.md",
        "skills/external/sdd-loop-driver/references/efficiency-model.md",
        "shared/definitions/script-interface-definitions.md",
        "shared/guidelines/directory-governance.md",
        "shared/workflow/acceptance-hardening.md",
    ):
        assert pointer in text, (
            f"artifact missing: owner pointer boundary {pointer!r} has not landed yet (T005/T015)"
        )
    for surface in CONSUMER_SURFACES:
        body = surface.read_text(encoding="utf-8")
        assert "analyze-report-definitions.md" in body, (
            f"artifact missing: owner pointer not landed in {surface.relative_to(ROOT)} "
            f"(T016/T017/T021)"
        )


def test_structure_framework_map_and_pinned_literals():
    _require_owner()
    fm_text = FRAMEWORK_MAP.read_text(encoding="utf-8")
    rows = [
        line for line in fm_text.splitlines()
        if line.startswith("|")
        and "analyze-reports/" in line
        and "shared/definitions/analyze-report-definitions.md" in line
    ]
    assert len(rows) == 1, (
        "artifact missing: analyze-reports/ directory-kind registration pointer row "
        "(independent row naming shared/definitions/analyze-report-definitions.md) has not "
        "landed in shared/definitions/framework-map.md (T015)"
    )
    assert FRAMEWORK_MAP_MIRROR.is_file(), (
        "artifact missing: framework-map mirror .specify/shared/definitions/framework-map.md")
    assert "analyze-reports/" in FRAMEWORK_MAP_MIRROR.read_text(encoding="utf-8")

    skill_text = (ROOT / "skills/internal/analyze-artifacts/SKILL.md").read_text(encoding="utf-8")
    assert "strictly read-only on artifacts" in skill_text
    assert "wrap-up engine entries" in skill_text
    assert "shared/definitions/decision-definitions.md" in skill_text
    for rule in ("B-04", "B-05", "B-07"):
        assert rule in skill_text
    assert "the user must approve, and any follow-up editing command is invoked" in skill_text

    cmd_text = (ROOT / "templates/commands/analyze.md").read_text(encoding="utf-8")
    for token in ("read-only **on artifacts**", "Wrap-up bookkeeping entries",
                  "no artifact writes", "sanctioned bookkeeping exception"):
        assert token in cmd_text, f"templates/commands/analyze.md lost pinned literal {token!r}"
    assert "no file writes" not in cmd_text

    validation_text = (
        ROOT / "skills/internal/analyze-artifacts/references/validation-and-report.md"
    ).read_text(encoding="utf-8")
    validation_norm = " ".join(validation_text.split()).lower()
    for token in ("dispatch carrier", "workers, never sessions", "git status --porcelain",
                  "propagation_surface", "category initial",
                  "must not carry a scope-letter prefix", "systemic observations",
                  "must not be dispatched to this wave as critical/high"):
        assert token in validation_norm, (
            f"validation-and-report.md lost pinned literal {token!r}")

    features_text = (ROOT / ".specify/features.md").read_text(encoding="utf-8")
    header = re.search(r"Total Features\**\s*:\s*\**\s*(\d+)", features_text)
    assert header
    assert int(header.group(1)) == len(re.findall(r"^\| \d{3} \|", features_text, re.M))


def test_structure_driver_pointer_and_docs_alignment():
    _require_owner()
    stage_text = DRIVER_STAGE_PROMPTS.read_text(encoding="utf-8")
    recipe_text = DRIVER_DISPATCH_RECIPES.read_text(encoding="utf-8")
    for path, text in ((DRIVER_STAGE_PROMPTS, stage_text),
                       (DRIVER_DISPATCH_RECIPES, recipe_text)):
        for token in ("analyze-reports/", "report.md", "findings.jsonl"):
            assert token in text, (
                f"artifact missing: driver persisted-round pointer {token!r} not landed in "
                f"{path.relative_to(ROOT)} (T021)"
            )
    assert "touched-loci" in recipe_text and "reused-domain" in recipe_text, (
        "dispatch-recipes.md must preserve the incremental re-check payload section"
    )
    assert "findings 报告正文输出于本次阶段日志" not in stage_text
    assert "产物 = findings 报告正文" not in recipe_text

    docs_text = DOCS_ANALYZE.read_text(encoding="utf-8")
    assert "**Readers**" in docs_text and "**Reading scenario**" in docs_text
    assert "does not modify any files" not in docs_text, (
        "artifact missing: docs read-only wording alignment not landed (T016)"
    )
    assert ("analyze-report-definitions.md" in docs_text or "analyze-reports" in docs_text), (
        "artifact missing: docs persistence pointer not landed (T016)"
    )


def _parse_eas_members(plan_text: str):
    marker = "### Expected Artifact Set"
    assert marker in plan_text, "plan.md lacks the Expected Artifact Set heading"
    section = plan_text[plan_text.index(marker):].splitlines()[1:]
    rows = []
    for line in section:
        if line.startswith("### ") or line.startswith("## "):
            break
        if line.startswith("| "):
            match = re.match(r"^\|\s*`([^`]+)`\s*\|", line)
            if match:
                rows.append(match.group(1))
    return rows


def test_c33_eas_drift_guard_literal_pin():
    plan = _require_file(PLAN, "plan.md for the EAS table").read_text(encoding="utf-8")
    assert len(EXPECTED_EAS_MEMBERS) == 36
    assert len(set(EXPECTED_EAS_MEMBERS)) == 36
    pin = hashlib.sha256("\n".join(sorted(EXPECTED_EAS_MEMBERS)).encode("utf-8")).hexdigest()
    assert pin == EXPECTED_EAS_PIN_SHA256, f"guard literal pin sha drifted: {pin}"
    parsed = _parse_eas_members(plan)
    assert parsed == list(EXPECTED_EAS_MEMBERS), (
        "EAS drift: plan.md § Expected Artifact Set table differs from the embedded literal pin"
    )
    extra = "| `added/extra-member.md` | feature-delivery | create | simulated |"
    added = plan.replace("### Mirror Obligations", extra + "\n\n### Mirror Obligations", 1)
    assert _parse_eas_members(added) == list(EXPECTED_EAS_MEMBERS) + ["added/extra-member.md"]
    assert _parse_eas_members(added) != list(EXPECTED_EAS_MEMBERS)
    removed = "".join(
        line for line in plan.splitlines(keepends=True)
        if not (line.startswith("|") and "`shared/definitions/analyze-report-definitions.md`" in line)
    )
    assert _parse_eas_members(removed) != list(EXPECTED_EAS_MEMBERS)
    assert len(_parse_eas_members(removed)) == 35


# 2026-12-23 (declared cross-feature merge integration): master merged into the 126 line
# brings upstream features 127 and 130, which legitimately edit two of the eight protected
# guard files after feature base 3152eaa21. Each declared entry pins the exact upstream
# bytes; the other six files remain byte-identical to the base, and 126 itself still
# weakens no existing guard assertion.
DECLARED_UPSTREAM_PROTECTED_GUARD_SHA256 = {
    # Feature 127 (deterministic checklist gate) adds the create-checklist allow entry;
    # 2026-12-28 remediation re-pins after later improve-skills hardening (6702eef89)
    # legitimately changed the same protected guard.
    "tests/contract/test_expression_compatibility.py": (
        "9b635fafb393a27cd6911c1c6ebc54bc441e1315d4a6b2b278a22987c41da3d5"
    ),
    # Feature 130 (MIEB) raises the ambient instructions section byte ceiling
    "tests/contract/test_decision_governance_contracts.py": (
        "37fd06fb752fd8dec591a749c932997d401115a512c38369548ad4cd823cec01"
    ),
}


def test_existing_protected_guard_pins_preserved():
    protected = (
        "tests/contract/test_clause_coverage.py",
        "tests/contract/test_expression_compatibility.py",
        "tests/contract/test_sdd_loop_driver_wrapup_accounting.py",
        "tests/contract/test_validation_carrier_contract.py",
        "tests/contract/test_objective_analysis_gate.py",
        "tests/contract/test_confirmation_gates_sweep.py",
        "tests/contract/test_decision_governance_contracts.py",
        "tests/contract/test_registry_completeness.py",
    )
    for rel in protected:
        path = ROOT / rel
        assert path.is_file(), f"artifact missing: protected guard {rel}"
        if rel in DECLARED_UPSTREAM_PROTECTED_GUARD_SHA256:
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
            assert actual == DECLARED_UPSTREAM_PROTECTED_GUARD_SHA256[rel], (
                f"protected existing guard {rel} differs from its declared upstream bytes"
            )
            continue
        diff = subprocess.run(
            ["git", "-C", str(ROOT), "diff", "--quiet", "3152eaa21", "--", rel],
            capture_output=True, text=True, timeout=60,
        )
        assert diff.returncode == 0, f"protected existing guard {rel} must stay untouched"


def test_structure_mirrors_and_command_copies_clean():
    _require_owner()
    _require_checker()
    sync = subprocess.run(
        [sys.executable, str(SYNC_MIRRORS), "--check"],
        cwd=str(ROOT), capture_output=True, text=True, timeout=300,
    )
    assert sync.returncode == 0, f"sync-mirrors --check failed:\n{sync.stdout}\n{sync.stderr}"
    regen = subprocess.run(
        [sys.executable, str(REGEN_COPIES), "--check"],
        cwd=str(ROOT), capture_output=True, text=True, timeout=300,
    )
    assert regen.returncode == 0, f"regen-command-copies --check failed:\n{regen.stdout}\n{regen.stderr}"


def test_fr020_e_fresh_init_distribution(tmp_path: Path):
    _require_owner()
    _require_checker()
    project = tmp_path / "fresh"
    project.mkdir()
    env = dict(os.environ)
    env["PYTHONPATH"] = str(ROOT / "src") + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    proc = subprocess.run(
        [sys.executable, "-c", "from specify_cli import main; main()",
         "init", "--here", "--ai", "qoder", "--script", "sh", "--no-git"],
        cwd=str(project), env=env, capture_output=True, text=True, timeout=300,
        check=False,
    )
    assert proc.returncode == 0, (
        f"specify init failed (rc={proc.returncode})\n{proc.stdout[-2000:]}\n{proc.stderr[-2000:]}")
    owner = project / ".specify/shared/definitions/analyze-report-definitions.md"
    checker = project / ".specify/scripts/python/analyze-report-check.py"
    assert owner.is_file(), "fresh init did not receive the owner page (FR-018)"
    assert checker.is_file(), "fresh init did not receive the checker mirror (FR-018)"
    skill = project / ".specify/skills/internal/analyze-artifacts/SKILL.md"
    assert skill.is_file(), "fresh init did not receive the analyze skill"
    skill_text = skill.read_text(encoding="utf-8")
    assert "analyze-report-definitions.md" in skill_text, (
        "artifact missing: updated analyze skill pointer not yet distributed by fresh init "
        "(T016/T020/T022)"
    )
    template = project / ".qoder/commands/speckit.analyze.md"
    assert template.is_file(), "fresh init did not receive the analyze command copy"
    template_text = template.read_text(encoding="utf-8")
    assert "analyze-report-definitions.md" in template_text, (
        "artifact missing: updated analyze command pointer not yet distributed by fresh init "
        "(T019/T020/T022)"
    )
