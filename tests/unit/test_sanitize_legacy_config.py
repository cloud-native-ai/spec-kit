"""Unit tests: legacy-configuration residue detection and deterministic repair."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))

from script_api import sanitize_utils as su  # noqa: E402

ENGINE = ROOT / "scripts" / "python" / "sanitize-utils.py"


def _run(args, cwd):
    return subprocess.run(
        [sys.executable, str(ENGINE), *args],
        cwd=str(cwd), capture_output=True, text=True, timeout=120,
    )


def test_legacy_config_archive_and_repair_targets_detected(tmp_path):
    (tmp_path / ".migration-backups").mkdir()
    (tmp_path / ".migration-backups" / "old.md").write_text("# old\n", encoding="utf-8")
    (tmp_path / ".specify" / "skills" / ".migration-backups").mkdir(parents=True)
    (tmp_path / ".specify" / "agents" / ".backups" / "qoder").mkdir(parents=True)
    (tmp_path / ".specify" / "agents" / ".backups" / "qoder" / "old.md").write_text(
        "# backup\n", encoding="utf-8")
    (tmp_path / ".gitignore").write_text(
        "__pycache__/\n.specify/memory/feedback/packages/*.zip\n", encoding="utf-8")
    (tmp_path / ".specify").mkdir(exist_ok=True)
    (tmp_path / ".specify" / ".gitignore").write_text(
        "tools/\nmemory/sanitize/\nmemory/trigger/telemetry.jsonl\n", encoding="utf-8")
    (tmp_path / ".codexignore").write_text(
        "!.specify/instructions.md\n!.specify/memory/\n!.specify/specs/\n", encoding="utf-8")
    (tmp_path / ".specify" / "instructions.md").write_text(
        "Read .specify/memory/tools/x.md and .specify/memory/features.md; "
        "records under .specify/memory/session/; detail .specify/memory/features/001.md\n",
        encoding="utf-8")
    (tmp_path / "AGENTS.md").write_text(
        "See .specify/memory/glossary.md\n", encoding="utf-8")

    findings = su.check_legacy_config_residue(tmp_path)
    by_target = {f["target"]: f for f in findings}
    for target in (".migration-backups", ".specify/skills/.migration-backups",
                   ".specify/agents/.backups"):
        assert target in by_target, target
        assert by_target[target]["disposition"] == "archive", by_target[target]
    for target in (".gitignore", ".specify/.gitignore", ".codexignore",
                   ".specify/instructions.md", "AGENTS.md"):
        assert target in by_target, target
        assert by_target[target]["disposition"] == "repair", by_target[target]
    for finding in findings:
        assert su.validate_finding(finding, tmp_path) == [], finding


def test_legacy_config_repair_text_is_closed_and_idempotent():
    gitignore = "__pycache__/\n.specify/memory/feedback/packages/*.zip\n*.log\n"
    repaired = su.legacy_config_repair_text(".gitignore", gitignore)
    assert ".specify/memory" not in repaired
    assert "__pycache__/" in repaired and "*.log" in repaired
    assert su.legacy_config_repair_text(".gitignore", repaired) is None

    specify_ignore = (
        "tools/\nmemory/sanitize/\nmemory/trigger/telemetry.jsonl\n"
        "# memory/trigger/index.json stays tracked\n"
        "# canonical definitions live in memory/tools/\n"
    )
    fixed = su.legacy_config_repair_text(".specify/.gitignore", specify_ignore)
    assert "tools/*.json" in fixed and "sanitize/" in fixed
    assert "trigger/telemetry.jsonl" in fixed
    assert "memory/" not in fixed
    assert su.legacy_config_repair_text(".specify/.gitignore", fixed) is None

    codex = "!.specify/instructions.md\n!.specify/memory/\n!.specify/specs/\n"
    fixed = su.legacy_config_repair_text(".codexignore", codex)
    assert "!.specify/memory/" not in fixed
    for store in sorted(su.STORES):
        assert f"!.specify/{store}/" in fixed
    assert su.legacy_config_repair_text(".codexignore", fixed) is None

    instruction = (
        "Read .specify/memory/tools/x.md, .specify/memory/features.md, "
        ".specify/memory/session/a, .specify/memory/features/001.md and "
        ".specify/memory/glossary.md.\n"
    )
    fixed = su.legacy_config_repair_text(".specify/instructions.md", instruction)
    assert ".specify/memory" not in fixed
    assert ".specify/tools/x.md" in fixed and ".specify/features.md" in fixed
    assert ".specify/session/a" in fixed and ".specify/features/001.md" in fixed
    assert ".specify/glossary.md" in fixed
    assert su.legacy_config_repair_text(".specify/instructions.md", fixed) is None


def test_clean_workspace_plans_no_legacy_config_finding(tmp_path):
    (tmp_path / ".specify").mkdir()
    (tmp_path / ".gitignore").write_text("__pycache__/\n", encoding="utf-8")
    (tmp_path / "QODER.md").write_text("Read .specify/instructions.md\n", encoding="utf-8")
    assert su.check_legacy_config_residue(tmp_path) == []


def test_apply_repair_archives_original_before_rewrite(tmp_path):
    (tmp_path / ".specify").mkdir()
    (tmp_path / ".gitignore").write_text(
        "# keep\n.specify/memory/feedback/packages/*.zip\n", encoding="utf-8")
    instructions = tmp_path / ".specify" / "instructions.md"
    instructions.write_text(
        "Legacy .specify/memory/tools/rule.md\n", encoding="utf-8")

    collected = _run(["--action", "collect", "--workspace-root", str(tmp_path)], tmp_path)
    assert collected.returncode == 0, collected.stdout + collected.stderr
    store = json.loads(
        (tmp_path / ".specify" / "sanitize" / "findings.json").read_text(encoding="utf-8"))
    targets = {
        f["target"]: f for f in store["findings"]
        if f["category"] == "stale-residue" and f["target"] in (".gitignore", ".specify/instructions.md")
    }
    assert set(targets) == {".gitignore", ".specify/instructions.md"}

    plan = tmp_path / ".specify" / "sanitize" / "cleanup-plan.json"
    plan.write_text(json.dumps({
        "created": "2026-12-28T00:00:00Z",
        "confirmed": True,
        "items": [
            {"findingId": targets[".gitignore"]["id"], "disposition": "repair",
             "target": ".gitignore"},
            {"findingId": targets[".specify/instructions.md"]["id"], "disposition": "repair",
             "target": ".specify/instructions.md"},
        ],
    }), encoding="utf-8")
    applied = _run([
        "--action", "apply", "--plan", str(plan),
        "--workspace-root", str(tmp_path),
    ], tmp_path)
    assert applied.returncode == 0, applied.stdout + applied.stderr
    report = json.loads(applied.stdout)
    assert report["failures"] == []
    repaired = [a for a in report["artifacts"] if a["change"] == "repaired"]
    assert {a["path"] for a in repaired} == {".gitignore", ".specify/instructions.md"}
    assert (tmp_path / ".gitignore").read_text(encoding="utf-8").strip() == "# keep"
    assert ".specify/memory" not in instructions.read_text(encoding="utf-8")
    assert ".specify/tools/rule.md" in instructions.read_text(encoding="utf-8")
    for artifact in repaired:
        archive = tmp_path / artifact["archiveTo"]
        assert archive.is_file(), artifact
        assert "legacy-config" in artifact["archiveTo"]
    assert su.check_legacy_config_residue(tmp_path) == []


def test_framework_repo_carries_no_legacy_config_residue():
    assert su.check_legacy_config_residue(ROOT) == []
