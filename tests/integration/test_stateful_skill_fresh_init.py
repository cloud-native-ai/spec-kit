"""Integration guard: fresh init carries the concept page and its wiring (US4).

Two separately named legs (C-084):

* ``test_fresh_init_installs_the_owner_page`` — a fresh project initialized
  through the repository's own in-process init path (``specify_cli`` with its
  resource root pointed at the repository root) receives the owner page
  byte-identically under ``.specify/shared/`` after the init projection
  (``rewrite_paths``).
* ``test_fresh_init_carries_the_pointer_wiring`` — the installed skills
  template, skill anatomy and both quality checklists carry their statefulness
  pointer/registration lines.

Each leg carries its own inverse sample: the installed tree is the fixture's
``tmp_path`` copy, so removing the owner page (or stripping one pointer from an
installed file) turns the leg red; restoring the input turns it green again.
"""
from __future__ import annotations

from pathlib import Path

import pytest

pytestmark = pytest.mark.integration

REPO_ROOT = Path(__file__).resolve().parents[2]
DOCUMENT = "shared/definitions/stateful-skill-definitions.md"

POINTER_CHECKS = (
    (".specify/templates/skills-template.md",
     ("stateful", "stateful-skill-definitions.md")),
    (".specify/skills/create-skills/references/skill-anatomy.md",
     ("stateful", "stateful-skill-definitions.md")),
    (".specify/skills/create-skills/references/skill-creation-quality-checklist.md",
     ("stateful-skill-definitions.md",)),
    (".specify/skills/improve-skills/references/skill-quality-checklist.md",
     ("stateful-skill-definitions.md",)),
)


def _fresh_project(tmp_path: Path, monkeypatch) -> Path:
    monkeypatch.setattr("specify_cli.get_resource_path", lambda: REPO_ROOT)
    from specify_cli import copy_local_templates

    project = tmp_path / "fresh"
    copy_local_templates(project, "qoder", "sh")
    return project


def _check_installed_document(project: Path) -> None:
    from specify_cli import rewrite_paths

    source = REPO_ROOT / DOCUMENT
    installed = project / ".specify" / DOCUMENT
    assert source.is_file(), f"missing framework source document: {DOCUMENT}"
    assert installed.is_file(), f"fresh init did not distribute {DOCUMENT}"
    expected = rewrite_paths(source.read_text(encoding="utf-8")).encode("utf-8")
    assert installed.read_bytes() == expected, (
        "fresh install of the owner page is not byte-identical to its declared projection")


def _check_installed_pointers(project: Path) -> None:
    for rel, needles in POINTER_CHECKS:
        path = project / rel
        assert path.is_file(), f"fresh init did not distribute {rel}"
        text = path.read_text(encoding="utf-8")
        for needle in needles:
            assert needle in text, f"{rel}: installed copy lost the {needle!r} pointer"


INVERSE_CASES = []


def _case(case_id: str):
    def register(fn):
        INVERSE_CASES.append(pytest.param(fn, id=case_id))
        return fn
    return register


@_case("installed-owner-page")
def _inv_document(tmp_path: Path, monkeypatch) -> None:
    fresh = _fresh_project(tmp_path, monkeypatch)
    _check_installed_document(fresh)
    removed = fresh / ".specify" / DOCUMENT
    saved = removed.read_bytes()
    removed.unlink()
    with pytest.raises(AssertionError):
        _check_installed_document(fresh)
    removed.write_bytes(saved)
    _check_installed_document(fresh)


@_case("installed-pointer-wiring")
def _inv_pointers(tmp_path: Path, monkeypatch) -> None:
    fresh = _fresh_project(tmp_path, monkeypatch)
    _check_installed_pointers(fresh)
    target = fresh / ".specify" / "skills" / "create-skills" / "references" / "skill-anatomy.md"
    saved = target.read_text(encoding="utf-8")
    target.write_text(saved.replace("stateful-skill-definitions.md", "missing-page.md", 1),
                      encoding="utf-8")
    with pytest.raises(AssertionError):
        _check_installed_pointers(fresh)
    target.write_text(saved, encoding="utf-8")
    _check_installed_pointers(fresh)


def test_fresh_init_installs_the_owner_page(tmp_path, monkeypatch):
    fresh = _fresh_project(tmp_path, monkeypatch)
    _check_installed_document(fresh)


def test_fresh_init_carries_the_pointer_wiring(tmp_path, monkeypatch):
    fresh = _fresh_project(tmp_path, monkeypatch)
    _check_installed_pointers(fresh)


@pytest.mark.parametrize("case", INVERSE_CASES)
def test_inverse_samples(case, tmp_path, monkeypatch):
    case(tmp_path, monkeypatch)