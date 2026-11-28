"""Red-first unit tests for the read-only surface-interface checker (Feature 113).

Owner page: ``shared/definitions/surface-interface-definitions.md`` (criteria and value
meaning). Engine contract: ``.specify/specs/113-surface-interface-classification/contracts/
surface-interface-checker.contract.md`` (C-201…C-210) and ``surface-classification.
contract.md`` (C-103…C-109).

Every case invokes the engine as a SUBPROCESS: while the engine is absent each test fails on
its own missing behaviour (a non-file interpreter target), never on a module-level import or
collection error.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENGINE = ROOT / "scripts" / "python" / "surface-interface-check.py"
FIXTURES = ROOT / "tests" / "fixtures" / "surface-classification"

CLOSED_FINDING_KINDS = {
    "missing-classification",
    "duplicate-classification",
    "invalid-classification",
    "layer-conflict",
    "command-entry-conflict",
    "dangling-classification",
    "inventory-truncated",
    "copy-disagreement",
}


def _run(*args: str, repo: Path | None = None) -> subprocess.CompletedProcess:
    cmd = [sys.executable, str(ENGINE), *args]
    if repo is not None:
        cmd += ["--repo", str(repo)]
    return subprocess.run(cmd, capture_output=True, text=True)


def _check(repo: Path, fmt: str = "json") -> subprocess.CompletedProcess:
    return _run("--action", "check", "--format", fmt, repo=repo)


def _inventory(repo: Path) -> subprocess.CompletedProcess:
    return _run("--action", "inventory", "--format", "json", repo=repo)


def _json(proc: subprocess.CompletedProcess) -> dict:
    return json.loads(proc.stdout)


def _findings(payload: dict) -> list:
    return payload.get("findings") or []


def _snapshot(root: Path) -> dict:
    out = {}
    for path in sorted(root.rglob("*")):
        if path.is_file():
            out[str(path.relative_to(root))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return out


def test_cli_surface_and_guard():
    """C-201: the declared CLI surface, the shared version guard and the unknown-option exit."""
    version = _run("--version")
    assert version.returncode == 0, version.stderr
    assert re.match(r"^surface-interface-check\.py \S+\s*$", version.stdout), version.stdout

    short_help = _run("-h")
    long_help = _run("--help")
    assert short_help.returncode == 0 and long_help.returncode == 0
    assert short_help.stdout == long_help.stdout, "-h and --help must render one body"
    body = long_help.stdout.lower()
    for anchor in ("check", "inventory", "lookup", "--action", "--repo", "--format",
                   "--unit-id", "side-effects", "exit"):
        assert anchor in body, f"help body lacks {anchor!r}"

    unknown = _run("--action", "check", "--bogus")
    assert unknown.returncode != 0, "an undeclared option MUST be rejected non-zero"

    missing_action = _run()
    assert missing_action.returncode == 2, "--action is required (exit 2)"


def test_check_enumerates_source_tree():
    """C-202: the authoritative source tree is enumerated one row per surface file."""
    expected_commands = sorted((ROOT / "templates" / "commands").glob("*.md"))
    expected_skills = sorted((ROOT / "skills").glob("*/*/SKILL.md"))
    assert expected_commands and expected_skills, "the source tree itself is incomplete"

    proc = _inventory(ROOT)
    assert proc.returncode == 0, proc.stderr
    payload = _json(proc)
    assert payload["mode"] == "framework-source", payload["mode"]
    for root in ("templates/commands", "skills/external", "skills/internal"):
        assert root in payload["roots"], f"roots lack {root}: {payload['roots']}"

    rows = payload["surfaces"]
    assert len(rows) == len(expected_commands) + len(expected_skills), (
        f"enumerated {len(rows)} surfaces; expected {len(expected_commands)} + "
        f"{len(expected_skills)}"
    )
    assert {row["kind"] for row in rows} == {"command", "skill"}
    assert {row["layer"] for row in rows} == {
        "commands", "skills-external", "skills-internal"}
    for row in rows:
        assert (ROOT / row["path"]).is_file(), f"row path does not exist: {row['path']}"
        assert row["unit_id"].startswith("/speckit.") or row["unit_id"].startswith("skill:")


def test_missing_duplicate_invalid_named():
    """C-103: the three per-surface defects are named, never silently repaired."""
    cases = (
        ("missing", "missing-classification", "/speckit.alpha"),
        ("duplicate", "duplicate-classification", "/speckit.alpha"),
        ("invalid", "invalid-classification", "sideways"),
    )
    for case, kind, needle in cases:
        proc = _check(FIXTURES / case)
        assert proc.returncode == 1, f"{case}: expected exit 1, got {proc.returncode}"
        payload = _json(proc)
        matching = [f for f in _findings(payload) if f["kind"] == kind]
        assert matching, f"{case}: no {kind} finding; kinds={[f['kind'] for f in _findings(payload)]}"
        blob = " ".join([matching[0].get("surface", ""), matching[0].get("path", ""),
                         matching[0].get("detail", "")])
        assert needle in blob, f"{case}: finding does not name {needle!r}: {blob}"


def test_command_entry_conflict():
    """C-104: a command template declaring `internal` is a nameable conflict."""
    proc = _check(FIXTURES / "command-entry")
    assert proc.returncode == 1
    payload = _json(proc)
    matching = [f for f in _findings(payload) if f["kind"] == "command-entry-conflict"]
    assert matching, f"kinds={[f['kind'] for f in _findings(payload)]}"
    assert matching[0]["surface"] == "/speckit.alpha", matching[0]
    assert "internal" in matching[0].get("detail", ""), matching[0]


def test_layer_conflict_no_silent_pick():
    """C-105: a value contradicting the skill layer is named; the checker picks no side."""
    proc = _check(FIXTURES / "layer-conflict")
    assert proc.returncode == 1
    payload = _json(proc)
    matching = [f for f in _findings(payload) if f["kind"] == "layer-conflict"]
    assert matching, f"kinds={[f['kind'] for f in _findings(payload)]}"
    detail = matching[0].get("detail", "")
    assert "internal" in detail and "skills-external" in detail, (
        f"the conflict must name both the value and the layer: {detail}"
    )
    assert matching[0]["surface"] == "skill:beta", matching[0]


def test_mode_detection_and_truncation(tmp_path):
    """C-106 / C-204: an empty root inside a detected mode is a finding, not a green run;
    a directory matching no mode is `owner-unavailable` at exit 2."""
    truncated = _check(FIXTURES / "truncated")
    assert truncated.returncode == 1, "an empty required root MUST NOT exit 0"
    payload = _json(truncated)
    truncating = [f for f in _findings(payload) if f["kind"] == "inventory-truncated"]
    assert truncating, f"kinds={[f['kind'] for f in _findings(payload)]}"
    blob = " ".join([truncating[0].get("surface", ""), truncating[0].get("path", "")])
    assert "templates/commands" in blob, blob

    bare = tmp_path / "bare"
    bare.mkdir()
    undetectable = _check(bare)
    assert undetectable.returncode == 2, "an undetectable tree mode MUST exit 2"
    assert "owner-unavailable" in (undetectable.stdout + undetectable.stderr), (
        "the exit-2 state must be named `owner-unavailable`"
    )


def test_dangling_marker():
    """C-109: a marker inside a declaration root but outside the surfaces is dangling."""
    proc = _check(FIXTURES / "dangling")
    assert proc.returncode == 1
    payload = _json(proc)
    matching = [f for f in _findings(payload) if f["kind"] == "dangling-classification"]
    assert matching, f"kinds={[f['kind'] for f in _findings(payload)]}"
    blob = " ".join([matching[0].get("surface", ""), matching[0].get("path", "")])
    assert "old-surface.md" in blob, f"the finding must name the marker file: {blob}"


def test_exit_codes_and_truncation(tmp_path):
    """C-204: 0 clean / 1 findings / 2 input error; truncation is 1, never 0 or 2."""
    clean = _check(FIXTURES / "control")
    assert clean.returncode == 0, clean.stderr
    clean_payload = _json(clean)
    assert _findings(clean_payload) == [], clean_payload["findings"]
    assert clean_payload["red_kind"] is None, clean_payload["red_kind"]

    red = _check(FIXTURES / "missing")
    assert red.returncode == 1
    assert _json(red)["red_kind"] == "missing-classification"

    truncated = _check(FIXTURES / "truncated")
    assert truncated.returncode == 1
    assert _json(truncated)["red_kind"] == "inventory-truncated"

    bare = tmp_path / "bare"
    bare.mkdir()
    assert _check(bare).returncode == 2


def test_inventory_view_fields():
    """C-205: the derived view carries the declared fields; a missing marker is the literal
    `unclassified`, never an omitted row."""
    proc = _inventory(FIXTURES / "control")
    assert proc.returncode == 0
    payload = _json(proc)
    for key in ("mode", "roots", "generated_at", "coverage", "surfaces"):
        assert key in payload, f"inventory lacks {key!r}"
    rows = payload["surfaces"]
    assert rows, "the control tree yields surfaces"
    for row in rows:
        for key in ("unit_id", "kind", "path", "layer", "classification"):
            assert key in row, f"surface row lacks {key!r}: {row}"
    internal = [r for r in rows if r["unit_id"] == "skill:beta"][0]
    assert internal["classification"] == "internal"
    assert internal.get("human_entry") == "/speckit.plan", internal

    missing = _json(_inventory(FIXTURES / "missing"))
    alpha = [r for r in missing["surfaces"] if r["unit_id"] == "/speckit.alpha"]
    assert alpha, "a marker-less surface still appears in the view"
    assert alpha[0]["classification"] == "unclassified", alpha[0]
    assert missing["coverage"]["gaps"] >= 1, missing["coverage"]


def test_lookup_returns_human_entry():
    """C-206: one surface record; found 0 / not-found 1 / input error 2; internal carries
    its declared `human_entry`."""
    repo = FIXTURES / "internal-addressing"
    found = _run("--action", "lookup", "--unit-id", "skill:create-plan",
                 "--format", "json", repo=repo)
    assert found.returncode == 0, found.stderr
    record = _json(found)
    assert record["classification"] == "internal", record
    assert record["human_entry"] == "/speckit.plan", record

    external = _run("--action", "lookup", "--unit-id", "/speckit.plan",
                    "--format", "json", repo=repo)
    assert external.returncode == 0
    assert _json(external)["classification"] == "external"

    absent = _run("--action", "lookup", "--unit-id", "skill:ghost", repo=repo)
    assert absent.returncode == 1, "an unknown unit id is not found at exit 1"

    no_id = _run("--action", "lookup", repo=repo)
    assert no_id.returncode == 2, "--action lookup requires --unit-id (exit 2)"


def test_read_only_and_help():
    """C-207: every action is read-only; the help body states actions, options, side
    effects and exit codes."""
    repo = FIXTURES / "control"
    before = _snapshot(repo)
    _check(repo, "text")
    _inventory(repo)
    _run("--action", "lookup", "--unit-id", "skill:beta", repo=repo)
    assert _snapshot(repo) == before, "the engine wrote to the inspected tree"

    help_body = _run("--help").stdout.lower()
    assert "inventory" in help_body and "lookup" in help_body
    assert "side-effects" in help_body and "none" in help_body
    for code in ("0", "1", "2"):
        assert code in help_body


def _marker_line(stem: str, value: str | None) -> str:
    token = f" [classification={value}]" if value else ""
    return ("<!-- AUTO-GENERATED from templates/commands/%s.md — do not edit; edit the "
            "source template, then run scripts/python/regen-command-copies.py%s -->\n\n"
            "Command body.\n" % (stem, token))


def test_client_mode_agreement(tmp_path):
    """C-208: client mode dedupes command copies by stem and names disagreement."""
    proc = _check(FIXTURES / "client-disagreement")
    assert proc.returncode == 1
    payload = _json(proc)
    matching = [f for f in _findings(payload) if f["kind"] == "copy-disagreement"]
    assert matching, f"kinds={[f['kind'] for f in _findings(payload)]}"
    detail = " ".join([matching[0].get("surface", ""), matching[0].get("detail", "")])
    assert "plan" in detail and "external" in detail and "internal" in detail, detail

    inventory = _json(_inventory(FIXTURES / "client-disagreement"))
    assert inventory["mode"] == "client-install", inventory["mode"]
    stems = [r["unit_id"] for r in inventory["surfaces"]]
    assert stems.count("/speckit.plan") == 1, f"the plan stem must dedupe: {stems}"
    assert stems.count("/speckit.tasks") == 1, f"the tasks stem must dedupe: {stems}"
    tasks = [r for r in inventory["surfaces"] if r["unit_id"] == "/speckit.tasks"][0]
    assert tasks["layer"] == "client-command-copy", tasks


def test_text_json_parity():
    """C-209: the text face exposes the same fields as the JSON face."""
    inventory_json = _json(_inventory(FIXTURES / "control"))
    text = _inventory_text = _run(
        "--action", "inventory", "--repo", str(FIXTURES / "control")).stdout
    for key in ("mode:", "roots:", "generated_at:", "coverage:"):
        assert key in text, f"the text face lacks {key!r}:\n{text}"
    text_rows = [ln for ln in text.splitlines() if ln.startswith("surface: ")]
    assert len(text_rows) == len(inventory_json["surfaces"]), (
        f"text rows {len(text_rows)} vs json rows {len(inventory_json['surfaces'])}"
    )
    for line in text_rows:
        assert "kind=" in line and "layer=" in line and "classification=" in line
        assert "path=" in line and "human_entry=" in line

    check_text = _check(FIXTURES / "missing", "text").stdout
    assert "finding: missing-classification" in check_text, check_text
    assert "result:" in check_text and "red_kind=missing-classification" in check_text


def test_client_missing_token_is_finding(tmp_path):
    """C-508: a client command copy without a classification token is a finding."""
    tree = tmp_path / "client"
    (tree / ".specify" / "skills" / "alpha").mkdir(parents=True)
    (tree / ".specify" / "skills" / "alpha" / "SKILL.md").write_text(
        "---\nname: alpha\ndescription: fixture\nclassification: external\n---\n\n# alpha\n",
        encoding="utf-8")
    (tree / ".specify" / "skills" / "internal" / "beta").mkdir(parents=True)
    (tree / ".specify" / "skills" / "internal" / "beta" / "SKILL.md").write_text(
        "---\nname: beta\ndescription: fixture\nclassification: internal\n---\n\n# beta\n",
        encoding="utf-8")
    (tree / ".claude" / "commands").mkdir(parents=True)
    (tree / ".claude" / "commands" / "speckit.plan.md").write_text(
        _marker_line("plan", None), encoding="utf-8")

    proc = _check(tree)
    assert proc.returncode == 1
    payload = _json(proc)
    matching = [f for f in _findings(payload) if f["kind"] == "missing-classification"]
    assert matching, f"kinds={[f['kind'] for f in _findings(payload)]}"
    assert matching[0]["surface"] == "/speckit.plan", matching[0]

    inventory = _json(_inventory(tree))
    plan = [r for r in inventory["surfaces"] if r["unit_id"] == "/speckit.plan"][0]
    assert plan["classification"] == "unclassified", plan


def test_finding_kinds_closed():
    """C-203: every finding kind is in the closed set and every member is reachable."""
    seen: set[str] = set()
    for case in ("missing", "duplicate", "invalid", "layer-conflict", "command-entry",
                 "dangling", "truncated", "client-disagreement"):
        payload = _json(_check(FIXTURES / case))
        seen.update(f["kind"] for f in _findings(payload))
    assert seen <= CLOSED_FINDING_KINDS, f"undeclared kind(s): {sorted(seen - CLOSED_FINDING_KINDS)}"
    assert seen == CLOSED_FINDING_KINDS, (
        f"closed kinds without a reachable fixture: {sorted(CLOSED_FINDING_KINDS - seen)}"
    )