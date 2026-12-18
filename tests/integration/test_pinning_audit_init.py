"""Integration guard: fresh init distributes the pin audit engine and facts (Feature 132).

Two separately named legs (C-30 / FR-017):

* ``test_fresh_init_installs_pin_audit_products`` — a fresh project initialized
  through the repository's own in-process init path (``specify_cli`` with its
  resource root pointed at the repository root) receives the engine, the four
  pinning facts, the updated owner page and the updated qoder command copies.
  Each installed artifact is byte-identical to its declared ``rewrite_paths``
  projection, and the inverse sample (removing one installed artifact) turns
  the leg red.
* ``test_clean_unpinned_tree_audit_exits_zero_with_absence_semantics`` — the
  installed engine audits the fresh unpinned tree: exit 0, declarations 0,
  findings 0, the five non-observable surfaces and the fixed absence statement.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.integration

REPO_ROOT = Path(__file__).resolve().parents[2]
ENGINE_REL = "scripts/python/pin-audit.py"
FACT_SLUGS = (
    "pinning-declaration-kinds",
    "pinning-forms",
    "pinning-finding-labels",
    "pinning-scan-surface",
)
ABSENCE_PHRASE = "声明缺席既非遵从也非缺陷；本审计只观测交付面"
ABSENCE_STATEMENT = (
    "absence: the absence of pin declarations is neither compliance nor a defect; "
    "this audit observes the delivery surface only.（声明缺席既非遵从也非缺陷；本审计只观测交付面）"
)
AUDIT_SECTION = "## Audit Declaration and Semantics(审计声明与语义)"

DISTRIBUTED = (
    ENGINE_REL,
    *tuple(f"shared/declarations/facts/{slug}.yaml" for slug in FACT_SLUGS),
    "shared/definitions/pinning-definitions.md",
)


def _fresh_project(tmp_path: Path, monkeypatch) -> Path:
    monkeypatch.setattr("specify_cli.get_resource_path", lambda: REPO_ROOT)
    from specify_cli import copy_local_templates

    project = tmp_path / "fresh"
    copy_local_templates(project, "qoder", "sh")
    return project


def _projection(relative: str) -> bytes:
    from specify_cli import rewrite_paths

    source = REPO_ROOT / relative
    assert source.is_file(), f"missing subject: {relative}"
    return rewrite_paths(source.read_text(encoding="utf-8")).encode("utf-8")


def _check_installed(project: Path) -> None:
    for relative in DISTRIBUTED:
        installed = project / ".specify" / relative
        assert installed.is_file(), f"fresh init did not distribute .specify/{relative}"
        assert installed.read_bytes() == _projection(relative), (
            f"fresh install of {relative} is not byte-identical to its declared projection")
    owner = project / ".specify" / "shared" / "definitions" / "pinning-definitions.md"
    owner_text = owner.read_text(encoding="utf-8")
    assert AUDIT_SECTION in owner_text, (
        "the fresh install carries a pre-132 owner page without the audit semantics section")
    plan_copy = project / ".qoder" / "commands" / "speckit.plan.md"
    implement_copy = project / ".qoder" / "commands" / "speckit.implement.md"
    assert plan_copy.is_file() and implement_copy.is_file(), (
        "fresh init did not generate the qoder plan/implement command copies")
    assert "- **Pinning (author side)**:" in plan_copy.read_text(encoding="utf-8"), (
        "the generated plan command copy misses the author-side pinning bullet")
    assert "- **Pinning (consumer side)**:" in implement_copy.read_text(encoding="utf-8"), (
        "the generated implement command copy misses the consumer-side pinning bullet")


def test_fresh_init_installs_pin_audit_products(tmp_path, monkeypatch):
    fresh = _fresh_project(tmp_path, monkeypatch)
    _check_installed(fresh)

    removed = fresh / ".specify" / ENGINE_REL
    saved = removed.read_bytes()
    removed.unlink()
    with pytest.raises(AssertionError):
        _check_installed(fresh)
    removed.write_bytes(saved)
    _check_installed(fresh)


def test_clean_unpinned_tree_audit_exits_zero_with_absence_semantics(tmp_path, monkeypatch):
    fresh = _fresh_project(tmp_path, monkeypatch)
    engine = fresh / ".specify" / ENGINE_REL
    assert engine.is_file(), f"missing subject: fresh .specify/{ENGINE_REL}"

    proc = subprocess.run(
        [sys.executable, str(engine), "--workspace-root", str(fresh), "--json"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.returncode == 0, (
        f"the fresh unpinned tree must audit clean: rc={proc.returncode}\n"
        f"stderr={proc.stderr.decode('utf-8', 'replace')[:500]}")
    payload = json.loads(proc.stdout.decode("utf-8"))
    assert payload["declarations"] == [], payload["declarations"]
    assert payload["findings"] == [], payload["findings"]
    assert payload["exit_scope"] == "clean"
    assert len(payload["not_observable"]) == 5

    text_proc = subprocess.run(
        [sys.executable, str(engine), "--workspace-root", str(fresh)],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert text_proc.returncode == 0
    text = text_proc.stdout.decode("utf-8")
    assert "declarations: 0" in text and "findings: 0" in text
    assert ABSENCE_STATEMENT in text
    assert ABSENCE_PHRASE in text
