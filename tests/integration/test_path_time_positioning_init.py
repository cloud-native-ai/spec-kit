"""Integration guard: fresh init distributes the File Space-Time Coordinate artifacts (Feature 137).

Covers FR-015 / FR-017 / FR-019 and SC-006 / SC-008:
a fresh project initialized through the repository's own in-process init path
(``specify_cli`` with its resource root pointed at the repository root)
receives the owner document, declaration fact, engine, updated workflow/skill
surfaces and updated per-tool command copies, byte-identical to their declared
``rewrite_paths`` projections; the installed declaration reader reads the fact
and the installed engine parses a canonical ``file://<filepath>@<hash>`` locator.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.integration

ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/path-time-positioning-definitions.md"
FACT_REL = "shared/declarations/facts/path-time-positioning.yaml"
CONTRACT_REL = "shared/declarations/contract.yaml"
ENGINE_REL = "scripts/python/path-time-positioning.py"
FRAMEWORK_MAP_REL = "shared/definitions/framework-map.md"
OWNER_FILENAME = "path-time-positioning-definitions.md"
FULL40 = "0123456789abcdef0123456789abcdef01234567"

WORKFLOW_RELS = (
    "shared/workflow/evidence-step.md",
    "shared/workflow/feature-integration.md",
    "shared/workflow/acceptance-hardening.md",
)
SKILL_RELS = (
    "skills/internal/review-feature-quality/SKILL.md",
    "skills/internal/review-sdd-process/SKILL.md",
    "skills/internal/code-review/SKILL.md",
    "skills/internal/implement-feature/SKILL.md",
    "skills/internal/seal-artifact/SKILL.md",
    "skills/internal/collect-evidence/SKILL.md",
    "skills/internal/manage-features/SKILL.md",
    "skills/internal/manage-history/SKILL.md",
    "skills/internal/memory-record/SKILL.md",
    "skills/external/sdd-loop-driver/SKILL.md",
)
DISTRIBUTED = (
    OWNER_REL, FACT_REL, CONTRACT_REL, FRAMEWORK_MAP_REL, ENGINE_REL,
) + WORKFLOW_RELS + SKILL_RELS

ASSISTANT_COMMANDS = {
    "claude": (".claude/commands/speckit.{stem}.md",),
    "copilot": (".github/prompts/speckit.{stem}.prompt.md",),
    "opencode": (".opencode/command/speckit.{stem}.md",),
    "qoder": (".qoder/commands/speckit.{stem}.md",),
}
COMMAND_STEMS = ("implement", "review", "seal")


def _require_sources() -> None:
    for rel in (OWNER_REL, FACT_REL, ENGINE_REL) + WORKFLOW_RELS + SKILL_RELS:
        assert (ROOT / rel).is_file(), f"missing subject: {rel}"


def _installation_path(project: Path, rel: str) -> Path:
    if rel.startswith("shared/") or rel.startswith("scripts/"):
        return project / ".specify" / rel
    if rel.startswith("skills/internal/"):
        return project / ".specify" / rel
    if rel.startswith("skills/external/"):
        return project / ".specify" / "skills" / rel[len("skills/external/"):]
    raise AssertionError(f"unexpected source path: {rel}")


def _projection(rel: str) -> bytes:
    from specify_cli import rewrite_paths

    source = ROOT / rel
    assert source.is_file(), f"missing subject: {rel}"
    return rewrite_paths(source.read_text(encoding="utf-8")).encode("utf-8")


def _fresh_project(tmp_path: Path, monkeypatch, assistant: str = "qoder",
                   name: str = "fresh") -> Path:
    _require_sources()
    monkeypatch.setattr("specify_cli.get_resource_path", lambda: ROOT)
    from specify_cli import copy_local_templates

    project = tmp_path / name
    copy_local_templates(project, assistant, "sh")
    return project


def _check_fresh_project(project: Path) -> None:
    for rel in DISTRIBUTED:
        installed = _installation_path(project, rel)
        assert installed.is_file(), (
            f"fresh init did not distribute .specify/{_installation_path(Path('.specify'), rel)}")
        expected = _projection(rel)
        assert installed.read_bytes() == expected, (
            f"fresh install of {rel} is not byte-identical to its declared projection")

    owner = _installation_path(project, OWNER_REL).read_text(encoding="utf-8")
    assert "文件时空坐标(File Space-Time Coordinate)" in owner
    assert "## Owner Declaration(所有者声明)" in owner
    assert "## Canonical Form, Segmentation and Escaping(规范形态、切分与转义)" in owner
    assert "## File-Level Scope and Removed Dimensions(文件级范围与已移除维度)" in owner

    fact = _installation_path(project, FACT_REL).read_text(encoding="utf-8")
    assert "fact: path-time-positioning" in fact
    assert "result_categories:" in fact
    assert "anchor_kinds" not in fact

    contract = _installation_path(project, CONTRACT_REL).read_text(encoding="utf-8")
    assert "path-time-positioning:" in contract

    for rel in WORKFLOW_RELS + SKILL_RELS:
        text = _installation_path(project, rel).read_text(encoding="utf-8")
        assert OWNER_FILENAME in text, f"fresh install of {rel} misses the pointer sentence"


def _check_command_copies(project: Path, assistant: str) -> None:
    patterns = ASSISTANT_COMMANDS[assistant]
    for stem in COMMAND_STEMS:
        for pattern in patterns:
            rel = pattern.format(stem=stem)
            path = project / rel
            assert path.is_file(), f"fresh init ({assistant}) did not generate {rel}"
            text = path.read_text(encoding="utf-8")
            assert OWNER_FILENAME in text, (
                f"fresh init ({assistant}) {rel} misses the pointer sentence")


def _check_installed_engines(project: Path) -> None:
    reader = project / ".specify" / "scripts" / "python" / "declaration_reader.py"
    assert reader.is_file(), "fresh init did not distribute declaration_reader.py"
    proc = subprocess.run(
        [sys.executable, str(reader), "--action", "get",
         "--fact", "path-time-positioning", "--repo", str(project)],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    assert proc.returncode == 0, proc.stderr.decode("utf-8", "replace")[:400]
    payload = json.loads(proc.stdout.decode("utf-8"))
    body = payload.get("body", payload)
    assert body["fact"] == "path-time-positioning"
    assert body["statement"]["result_categories"][0] == "resolved"
    assert len(body["statement"]["result_categories"]) == 9
    assert body["statement"]["canonical_form_tokens"] == {
        "scheme_prefix": "file://",
        "filepath_hash_separator": "@",
    }

    engine = project / ".specify" / "scripts" / "python" / "path-time-positioning.py"
    assert engine.is_file(), "fresh init did not distribute the engine"
    proc = subprocess.run(
        [sys.executable, str(engine), "--action", "parse",
         "--locator", f"file://src/app.py@{FULL40}", "--format", "json"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(project),
    )
    assert proc.returncode == 0, proc.stderr.decode("utf-8", "replace")[:400]
    payload = json.loads(proc.stdout.decode("utf-8"))
    assert payload["action"] == "parse"
    assert payload["filepath"] == "src/app.py"
    assert payload["hash"] == FULL40
    assert payload["input_category"] == "full-commit"
    assert "anchor" not in payload and "content_identity" not in payload


# --------------------------------------------------------------------------- #
# pinned integration tests
# --------------------------------------------------------------------------- #

def test_fresh_init_receives_owner_fact_engine_and_updated_surfaces(tmp_path, monkeypatch):
    project = _fresh_project(tmp_path, monkeypatch, "qoder", "fresh_qoder")
    _check_fresh_project(project)
    _check_command_copies(project, "qoder")
    _check_installed_engines(project)

    # Inverse sample: removing an installed artifact turns the check red; restore is green.
    removed = _installation_path(project, ENGINE_REL)
    saved = removed.read_bytes()
    removed.unlink()
    with pytest.raises(AssertionError):
        _check_fresh_project(project)
    removed.write_bytes(saved)
    _check_fresh_project(project)

    owner = _installation_path(project, OWNER_REL)
    saved_owner = owner.read_bytes()
    owner.unlink()
    with pytest.raises(AssertionError):
        _check_fresh_project(project)
    owner.write_bytes(saved_owner)
    _check_fresh_project(project)


def test_fresh_init_per_tool_command_copies_include_pointer(tmp_path, monkeypatch):
    _require_sources()
    for assistant in ASSISTANT_COMMANDS:
        project = _fresh_project(
            tmp_path, monkeypatch, assistant, f"fresh_{assistant}")
        _check_command_copies(project, assistant)

    # Inverse sample on one tool copy: deleting the pointer sentence turns the check red.
    project = tmp_path / "fresh_qoder"
    copy = project / ".qoder" / "commands" / "speckit.implement.md"
    assert copy.is_file()
    original = copy.read_text(encoding="utf-8")
    stripped = "\n".join(
        line for line in original.splitlines() if OWNER_FILENAME not in line)
    assert stripped != original
    copy.write_text(stripped, encoding="utf-8")
    with pytest.raises(AssertionError):
        _check_command_copies(project, "qoder")
    copy.write_text(original, encoding="utf-8")
    _check_command_copies(project, "qoder")


def test_fresh_init_mirrors_byte_identical(tmp_path, monkeypatch):
    project = _fresh_project(tmp_path, monkeypatch, "qoder", "fresh_mirrors")
    for rel in DISTRIBUTED:
        installed = _installation_path(project, rel)
        assert installed.is_file(), f"fresh init did not distribute {rel}"
        assert installed.read_bytes() == _projection(rel), (
            f"fresh install of {rel} is not byte-identical to its declared projection")

    # Every mirror in the repository itself is byte-identical to its source.
    for rel in (OWNER_REL, FACT_REL, CONTRACT_REL, FRAMEWORK_MAP_REL, ENGINE_REL) + WORKFLOW_RELS:
        mirror_rel = ".specify/" + rel
        source = ROOT / rel
        mirror = ROOT / mirror_rel
        assert source.is_file(), f"missing subject: {rel}"
        assert mirror.is_file(), f"missing mirror subject: {mirror_rel}"
        assert mirror.read_bytes() == source.read_bytes(), (
            f"{mirror_rel} must be byte-identical to {rel}")
    for rel in SKILL_RELS:
        if rel.startswith("skills/external/"):
            mirror_rel = ".specify/skills/" + rel[len("skills/external/"):]
        else:
            mirror_rel = ".specify/" + rel
        assert (ROOT / rel).is_file(), f"missing subject: {rel}"
        assert (ROOT / mirror_rel).is_file(), f"missing mirror subject: {mirror_rel}"
        assert (ROOT / mirror_rel).read_bytes() == (ROOT / rel).read_bytes(), (
            f"{mirror_rel} must be byte-identical to {rel}")

    _check_installed_engines(project)
