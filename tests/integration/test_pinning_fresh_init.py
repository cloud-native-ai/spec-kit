"""Integration guard: fresh init carries the pinning methodology (Feature 120).

Two separately named legs (C-34, FR-017, SC-004(e)):

* ``test_fresh_init_installs_the_three_documents`` — a fresh project initialized
  through the repository's own in-process init path (``specify_cli`` with its
  resource root pointed at the repository root) receives the three methodology
  documents byte-identically under ``.specify/shared/``.
* ``test_fresh_init_generator_emits_the_ambient_section`` — the instructions
  generator produces the ``## Pinning (钉住)`` ambient section, in
  summary-plus-pointer shape, in the fresh tree's live instructions file.

Each leg carries its own inverse sample (C-38): the installed tree is the
fixture's ``tmp_path`` copy of the source tree, so removing one of the three
documents from it (or removing the section from the fixture's own template
before generating) turns the leg red; restoring the input turns it green again.
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from tests.script_api import run_generate_instructions

pytestmark = pytest.mark.integration

REPO_ROOT = Path(__file__).resolve().parents[2]
AMBIENT_HEADING = "## Pinning (钉住)"
DOCUMENTS = (
    "shared/definitions/pinning-definitions.md",
    "shared/guidelines/pinning-guidelines.md",
    "shared/patterns/pinning-pattern.md",
)
RUNTIME_POINTERS = (
    ".specify/shared/definitions/pinning-definitions.md",
    ".specify/shared/guidelines/pinning-guidelines.md",
    ".specify/shared/patterns/pinning-pattern.md",
)


def _fresh_project(tmp_path: Path, monkeypatch) -> Path:
    monkeypatch.setattr("specify_cli.get_resource_path", lambda: REPO_ROOT)
    from specify_cli import copy_local_templates

    project = tmp_path / "fresh"
    copy_local_templates(project, "qoder", "sh")
    return project


def _check_installed(project: Path) -> None:
    # The install mechanism (copy_tree_with_rewrite) is a declared projection: every
    # UTF-8 file lands as rewrite_paths(source). The fixture therefore asserts byte
    # identity against that deterministic projection — the engine's own output — so a
    # missing, truncated or drifted document still turns this leg red.
    from specify_cli import rewrite_paths

    for relative in DOCUMENTS:
        installed = project / ".specify" / relative
        source = REPO_ROOT / relative
        assert source.is_file(), f"missing framework source document: {relative}"
        assert installed.is_file(), f"fresh init did not distribute {relative}"
        expected = rewrite_paths(source.read_text(encoding="utf-8")).encode("utf-8")
        assert installed.read_bytes() == expected, (
            f"fresh install of {relative} is not byte-identical to its declared projection")


def _ambient_body(text: str) -> str:
    lines = text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.strip() == AMBIENT_HEADING:
            start = index + 1
            break
    if start is None:
        return ""
    out = []
    for line in lines[start:]:
        if line.startswith("## "):
            break
        out.append(line)
    return "\n".join(out)


def _check_generated(project: Path) -> None:
    live = project / ".specify" / "instructions.md"
    assert live.is_file(), "the generator did not produce .specify/instructions.md"
    text = live.read_text(encoding="utf-8")
    assert AMBIENT_HEADING in text.splitlines(), (
        "the ambient section heading must appear verbatim in the fresh tree's instructions")
    body = _ambient_body(text)
    assert body.strip(), "the ambient section carries no body"
    for pointer in RUNTIME_POINTERS:
        assert pointer in body, f"the ambient section misses its pointer to {pointer}"
    assert not any(line.strip().startswith("|") for line in body.splitlines()), (
        "the ambient section must stay summary-plus-pointer, no table")


def test_fresh_init_installs_the_three_documents(tmp_path, monkeypatch):
    fresh = _fresh_project(tmp_path, monkeypatch)
    _check_installed(fresh)

    removed = fresh / ".specify" / DOCUMENTS[2]
    saved = removed.read_bytes()
    removed.unlink()
    with pytest.raises(AssertionError):
        _check_installed(fresh)
    removed.write_bytes(saved)
    _check_installed(fresh)


def test_fresh_init_generator_emits_the_ambient_section(tmp_path, monkeypatch):
    fresh = _fresh_project(tmp_path, monkeypatch)
    subprocess.run(["git", "init", "-q"], cwd=fresh, check=True)
    result = run_generate_instructions(fresh)
    assert result.returncode == 0, (
        f"the instructions generator must succeed in the fresh tree:\n"
        f"stdout={result.stdout}\nstderr={result.stderr}")
    _check_generated(fresh)

    template = fresh / ".specify" / "templates" / "instructions-template.md"
    saved = template.read_text(encoding="utf-8")
    stripped = "\n".join(
        line for line in saved.splitlines() if line.strip() != AMBIENT_HEADING)
    assert stripped != saved, "mutation failed: the ambient heading was not removed"
    # Remove the whole section body with the heading so the template no longer carries it.
    lines = saved.splitlines()
    start = lines.index(AMBIENT_HEADING)
    end = start + 1
    while end < len(lines) and not lines[end].startswith("## "):
        end += 1
    without_section = "\n".join(lines[:start] + lines[end:]) + "\n"
    template.write_text(without_section, encoding="utf-8")
    (fresh / ".specify" / "instructions.md").unlink(missing_ok=True)
    first = run_generate_instructions(fresh)
    assert first.returncode == 0, f"generator failed on the mutated template: {first.stderr}"
    with pytest.raises(AssertionError):
        _check_generated(fresh)

    template.write_text(saved, encoding="utf-8")
    second = run_generate_instructions(fresh)
    assert second.returncode == 0, f"generator failed on the restored template: {second.stderr}"
    _check_generated(fresh)