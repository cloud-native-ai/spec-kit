"""Contract test: docs-utils.py engine CLI (spec 033, Feature 037).

Driven by ``.specify/specs/033-docs-command/contracts/docs-utils-cli.md``
(C-1…C-10). The engine is stdlib-only, prints a single JSON object to stdout,
and never touches the feedback engine.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

from script_api import run_engine_in_process
import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "skills" / "external" / "create-docs" / "scripts" / "docs-utils.py"
MIRROR = REPO_ROOT / ".specify" / "skills" / "create-docs" / "scripts" / "docs-utils.py"
FIXTURES = REPO_ROOT / "tests" / "fixtures" / "docs_command"

ACTIONS = {"scan", "expire", "clean", "archive-check", "stats", "validate", "audit"}


def run_engine(*args: str, cwd: Path | None = None) -> dict:
    if cwd is None:
        proc = run_engine_in_process(SCRIPT, args)
    else:
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True, text=True, cwd=cwd,
        )
    assert proc.returncode == 0, f"engine failed: {proc.stderr}"
    return json.loads(proc.stdout)


@pytest.fixture()
def notes_project(tmp_path: Path) -> Path:
    dst = tmp_path / "proj"
    shutil.copytree(FIXTURES / "notes_samples", dst)
    return dst


@pytest.fixture()
def messy_project(tmp_path: Path) -> Path:
    dst = tmp_path / "proj"
    shutil.copytree(FIXTURES / "messy_project", dst)
    return dst


@pytest.mark.contract
def test_c1_script_exists_with_fixed_action_set():
    assert SCRIPT.is_file(), "skills/external/create-docs/scripts/docs-utils.py missing"
    source = SCRIPT.read_text(encoding="utf-8")
    for action in ACTIONS:
        assert f'"{action}"' in source, f"action {action} not declared"
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--action", "bogus"],
        capture_output=True, text=True,
    )
    assert proc.returncode != 0, "unknown action must be rejected"


@pytest.mark.contract
def test_c2_scan_groups_and_invalid_suggestions(notes_project: Path):
    out = run_engine("--action", "scan", "--root", str(notes_project))
    for key in ("drafts", "expireds", "archiveds", "invalid"):
        assert key in out, f"scan output missing {key}"
    paths = lambda group: [e["path"] for e in out[group]]  # noqa: E731
    assert any("draft-note.md" in p for p in paths("drafts"))
    assert any("overdue-note.md" in p for p in paths("expireds")), \
        "overdue draft must be reported in expireds group"
    assert any("archived-ok.md" in p for p in paths("archiveds"))
    invalid = [e for e in out["invalid"] if "invalid-note.md" in e["path"]]
    assert invalid, "frontmatter-incomplete note must be reported invalid"
    assert "expires" in invalid[0]["missing"] and "status" in invalid[0]["missing"]
    # default-expiry suggestion = created + 60 days (created 2026-06-01)
    assert invalid[0]["suggestion"]["expires"] == "2026-07-31"


@pytest.mark.contract
def test_c3_expire_marks_but_never_deletes(notes_project: Path):
    out = run_engine("--action", "expire", "--root", str(notes_project))
    assert out["count"] == 1
    assert any("overdue-note.md" in p for p in out["marked"])
    overdue = notes_project / "docs" / "notes" / "overdue-note.md"
    assert overdue.exists(), "expire must not delete files"
    assert "status: expired" in overdue.read_text(encoding="utf-8")
    # idempotency: second run marks nothing
    again = run_engine("--action", "expire", "--root", str(notes_project))
    assert again["count"] == 0


@pytest.mark.contract
def test_c4_clean_dry_run_default_and_yes_gate(notes_project: Path):
    run_engine("--action", "expire", "--root", str(notes_project))
    dry = run_engine("--action", "clean", "--root", str(notes_project))
    assert dry["dry_run"] is True and dry["deleted"] == []
    assert any("overdue-note.md" in p for p in dry["candidates"])
    assert (notes_project / "docs" / "notes" / "overdue-note.md").exists()
    real = run_engine("--action", "clean", "--yes", "--root", str(notes_project))
    assert real["dry_run"] is False
    assert any("overdue-note.md" in p for p in real["deleted"])
    assert not (notes_project / "docs" / "notes" / "overdue-note.md").exists()


@pytest.mark.contract
def test_c5_archive_check_reports_broken_targets(notes_project: Path):
    out = run_engine("--action", "archive-check", "--root", str(notes_project))
    assert any("archived-ok.md" in e["path"] for e in out["ok"])
    broken = [e for e in out["broken"] if "archived-broken.md" in e["path"]]
    assert broken and broken[0]["target"] == "docs/concepts/missing.md"


@pytest.mark.contract
def test_c6_stats_counts(notes_project: Path):
    out = run_engine("--action", "stats", "--root", str(notes_project))
    assert out["total"] == 5
    assert out["drafts"] == 1        # active draft
    assert out["expireds"] == 1      # overdue draft counts as expired-pending
    assert out["archiveds"] == 2


@pytest.mark.contract
def test_c7_validate_deterministic_dimensions(messy_project: Path):
    proc = run_engine_in_process(SCRIPT, ["--action", "validate", "--root", str(messy_project)])
    assert proc.returncode == 1, "validate must exit 1 when it reports violations"
    out = json.loads(proc.stdout)
    kinds = {v["kind"] for v in out["violations"]}
    assert "reserved-name-case" in kinds, "lowercase readme.md must be flagged"
    assert "reserved-name-misuse" in kinds, "DESIGN.md misuse must be flagged"
    assert "reserved-name-misplaced" in kinds, \
        "nested README.md (reserved filename outside registered location) must be flagged"
    misplaced = [v for v in out["violations"] if v["kind"] == "reserved-name-misplaced"]
    assert any("index.md" in v["detail"] for v in misplaced), \
        "misplaced README must suggest index.md"
    assert "broken-link" in kinds, "broken relative link must be flagged"
    # validate is read-only
    assert (messy_project / "readme.md").exists()
    assert (messy_project / "DESIGN.md").exists()


@pytest.mark.contract
def test_c8_audit_appends_record_even_for_noop(tmp_path: Path):
    proj = tmp_path / "proj"
    proj.mkdir()
    out = run_engine(
        "--action", "audit", "--root", str(proj),
        "--scope", "full-sweep",
        "--summary", "all dimensions within tolerance",
    )
    assert out["written"] is True
    audit_file = Path(out["path"])
    if not audit_file.is_absolute():
        audit_file = proj / audit_file
    assert audit_file.is_file()
    text = audit_file.read_text(encoding="utf-8")
    assert "full-sweep" in text and "all dimensions within tolerance" in text
    assert "docs/.speckit/audit" in str(audit_file).replace("\\", "/")


@pytest.mark.contract
def test_c9_exit_one_on_violations_zero_on_clean(messy_project: Path, tmp_path: Path):
    dirty = run_engine_in_process(
        SCRIPT, ["--action", "validate", "--root", str(messy_project)]
    )
    assert dirty.returncode == 1, "violations are a documented check failure (exit 1)"
    assert json.loads(dirty.stdout)["violations"], "the exit 1 must correspond to reported violations"
    clean = tmp_path / "clean"
    clean.mkdir()
    ok = run_engine_in_process(
        SCRIPT, ["--action", "validate", "--root", str(clean)]
    )
    assert ok.returncode == 0, "a space with zero violations exits 0"
    assert json.loads(ok.stdout)["violations"] == []


@pytest.mark.contract
def test_c10_engine_does_not_touch_feedback_machinery():
    source = SCRIPT.read_text(encoding="utf-8").lower()
    assert "feedback" not in source, "docs engine must not reference feedback machinery"


@pytest.mark.contract
def test_c12_fix_links_move_map_anchor_and_dry_run(tmp_path: Path):
    proj = tmp_path / "proj"
    (proj / "docs" / "reference").mkdir(parents=True)
    (proj / "docs" / "concepts").mkdir(parents=True)
    (proj / "docs" / "reference" / "guide.md").write_text("# Guide\n", encoding="utf-8")
    page = proj / "docs" / "concepts" / "page.md"
    page.write_text(
        "See [guide](../old/guide.md#setup) and [gone](../old/missing.md).\n",
        encoding="utf-8",
    )
    moves = tmp_path / "moves.json"
    moves.write_text('{"docs/old/": "docs/reference/"}', encoding="utf-8")

    dry = run_engine("--action", "fix-links", "--root", str(proj), "--moves", str(moves))
    assert dry["dry_run"] is True
    assert any(f["old"] == "../old/guide.md" for f in dry["fixed"])
    assert "../old/guide.md#setup" in page.read_text(encoding="utf-8"), \
        "dry-run must not write"

    real = run_engine("--action", "fix-links", "--root", str(proj), "--moves", str(moves), "--apply")
    assert real["dry_run"] is False
    text = page.read_text(encoding="utf-8")
    assert "(../reference/guide.md#setup)" in text, "rewrite must preserve the anchor"
    assert any("missing.md" in u["target"] for u in real["unresolved"]), \
        "unmappable targets must be reported, not guessed"
