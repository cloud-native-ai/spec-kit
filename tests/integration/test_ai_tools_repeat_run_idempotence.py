"""Integration tests for repeat-run idempotence.

Validates that running initialization twice with the same assistant
produces identical results (US2).
"""

from pathlib import Path

import pytest

pytestmark = pytest.mark.integration


class TestRepeatRunIdempotence:
    def test_double_init_same_assistant_produces_same_files(
        self, monkeypatch, tmp_path: Path
    ):
        """Two consecutive inits with the same assistant must be idempotent."""
        resource_root = tmp_path / "resource"
        from fixtures.ai_tools_support import make_resource_with_skills

        make_resource_with_skills(resource_root)
        monkeypatch.setattr("specify_cli.get_resource_path", lambda: resource_root)

        from specify_cli import copy_local_templates

        project = tmp_path / "idem"
        copy_local_templates(project, "qodercli", "sh")

        files_first = sorted(
            str(p.relative_to(project)) for p in project.rglob("*") if p.is_file()
        )

        copy_local_templates(project, "qodercli", "sh", is_current_dir=True)

        files_second = sorted(
            str(p.relative_to(project)) for p in project.rglob("*") if p.is_file()
        )

        assert set(files_first) == set(files_second), (
            f"Files differ: added={set(files_second) - set(files_first)}, "
            f"removed={set(files_first) - set(files_second)}"
        )

    def test_triple_init_different_assistants(self, monkeypatch, tmp_path: Path):
        """Init codex, then qodercli, then codex again - codex intact."""
        resource_root = tmp_path / "resource"
        from fixtures.ai_tools_support import make_resource_with_skills

        make_resource_with_skills(resource_root)
        monkeypatch.setattr("specify_cli.get_resource_path", lambda: resource_root)

        from specify_cli import copy_local_templates

        project = tmp_path / "idem"
        copy_local_templates(project, "codex", "sh")

        # Record .codex/ files
        codex_first = sorted(
            str(p.relative_to(project))
            for p in (project / ".codex").rglob("*")
            if p.is_file()
        )

        # Add qodercli
        copy_local_templates(project, "qodercli", "sh", is_current_dir=True)

        # Add codex again
        copy_local_templates(project, "codex", "sh", is_current_dir=True)

        codex_third = sorted(
            str(p.relative_to(project))
            for p in (project / ".codex").rglob("*")
            if p.is_file()
        )

        for f in codex_first:
            assert f in codex_third, f"Codex file {f} was lost"
