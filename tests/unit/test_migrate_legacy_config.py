"""Unit tests: legacy-config cleanup and repair through the migrate command."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

import specify_cli

ROOT = Path(__file__).resolve().parents[2]
BUILDERS_PATH = ROOT / "tests" / "fixtures" / "migrate-097" / "builders.py"


def _builders():
    spec = importlib.util.spec_from_file_location(
        "_migrate_legacy_config_builders", BUILDERS_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _invoke(args):
    from typer.testing import CliRunner

    return CliRunner().invoke(specify_cli.app, args)


def test_migrate_legacy_config_archives_residue_and_repairs_references(tmp_path):
    workspace = _builders().build_latest_project(tmp_path / "legacy-config")
    (workspace / ".migration-backups").mkdir()
    (workspace / ".migration-backups" / "old.md").write_text("# old\n", encoding="utf-8")
    (workspace / ".specify" / "agents" / ".backups" / "qoder").mkdir(parents=True)
    (workspace / ".specify" / "agents" / ".backups" / "qoder" / "old.md").write_text(
        "# backup\n", encoding="utf-8")
    with (workspace / ".gitignore").open("a", encoding="utf-8") as handle:
        handle.write("\n.specify/memory/feedback/packages/*.zip\n")
    (workspace / ".specify" / ".gitignore").write_text(
        "tools/\nmemory/sanitize/\nmemory/trigger/telemetry.jsonl\n", encoding="utf-8")
    (workspace / ".specify" / "instructions.md").write_text(
        "Read .specify/memory/tools/example.md and .specify/memory/session/a\n",
        encoding="utf-8",
    )

    dry = _invoke([
        "migrate", "--workspace", str(workspace), "--format", "json",
    ])
    assert dry.exit_code == 1, dry.output
    payload = json.loads(dry.stdout)
    legacy = {
        item["target"]: item for item in payload["items"]
        if item["dimension"] == "migration-residue"
        and item["target"] in (
            ".migration-backups", ".specify/agents/.backups",
            ".gitignore", ".specify/.gitignore", ".specify/instructions.md",
        )
    }
    assert set(legacy) == {
        ".migration-backups", ".specify/agents/.backups",
        ".gitignore", ".specify/.gitignore", ".specify/instructions.md",
    }
    assert legacy[".migration-backups"]["disposition"] == "archive"
    assert legacy[".specify/agents/.backups"]["disposition"] == "archive"
    for target in (".gitignore", ".specify/.gitignore", ".specify/instructions.md"):
        assert legacy[target]["disposition"] == "replace", legacy[target]

    applied = _invoke([
        "migrate", "--workspace", str(workspace), "--apply", "--format", "json",
    ])
    assert applied.exit_code == 0, applied.output
    result = json.loads(applied.stdout)
    assert result["outcome"] == "applied", result
    assert not (workspace / ".migration-backups").exists()
    assert not (workspace / ".specify" / "agents" / ".backups").exists()
    assert ".specify/memory" not in (workspace / ".gitignore").read_text(encoding="utf-8")
    specify_ignore = (workspace / ".specify" / ".gitignore").read_text(encoding="utf-8")
    assert "tools/*.json" in specify_ignore and "sanitize/" in specify_ignore
    assert "memory/" not in specify_ignore
    instructions = (workspace / ".specify" / "instructions.md").read_text(encoding="utf-8")
    assert ".specify/memory" not in instructions
    assert ".specify/tools/example.md" in instructions
    assert ".specify/session/a" in instructions

    rerun = _invoke([
        "migrate", "--workspace", str(workspace), "--format", "json",
    ])
    assert rerun.exit_code == 0, rerun.output
    assert json.loads(rerun.stdout)["outcome"] == "clean"
