"""Integration tests for user-content preservation during assistant addition/refresh.

Validates that user-modified ``.specify`` assets — ``instructions.md``, the
compatibility instruction files, and ``.specify/features.md`` — survive when another
assistant is added to an already-initialized workspace (US2).

Absorbs ``test_ai_tools_core_preservation.py``, whose instructions case duplicated
``test_specify_instructions_preserved_on_second_assistant`` below and whose
assets-remain case is asserted strictly (full file-set equality) by
``test_ai_tools_refresh_isolation.py``.
"""

from pathlib import Path

import pytest

pytestmark = pytest.mark.integration


class TestInstructionPreservation:
    def test_specify_instructions_preserved_on_second_assistant(
        self, monkeypatch, tmp_path: Path
    ):
        """Adding a second assistant must not overwrite .specify/instructions.md."""
        resource_root = tmp_path / "resource"
        from fixtures.ai_tools_support import make_resource_with_skills

        make_resource_with_skills(resource_root)
        monkeypatch.setattr("specify_cli.get_resource_path", lambda: resource_root)

        from specify_cli import copy_local_templates

        project = tmp_path / "workspace"
        copy_local_templates(project, "codex", "sh")

        # Create user-customized instructions
        instr_path = project / ".specify" / "instructions.md"
        instr_path.parent.mkdir(parents=True, exist_ok=True)
        instr_path.write_text(
            "# Custom AI Instructions\n\nUser specific content.", encoding="utf-8"
        )

        # Add qodercli assistant
        copy_local_templates(project, "qodercli", "sh", is_current_dir=True)

        # Verify instructions preserved
        content = instr_path.read_text(encoding="utf-8")
        assert "Custom AI Instructions" in content
        assert "User specific content" in content

    def test_supported_compat_instructions_preserved_on_assistant_add(
        self, monkeypatch, tmp_path: Path
    ):
        """Adding a second assistant must not overwrite a supported compatibility file."""
        resource_root = tmp_path / "resource"
        from fixtures.ai_tools_support import make_resource_with_skills

        make_resource_with_skills(resource_root)
        monkeypatch.setattr("specify_cli.get_resource_path", lambda: resource_root)

        from specify_cli import copy_local_templates

        project = tmp_path / "workspace"
        copy_local_templates(project, "codex", "sh")

        # Create user-customized supported compatibility instructions
        instr_path = project / "HERMES.md"
        instr_path.parent.mkdir(parents=True, exist_ok=True)
        instr_path.write_text(
            "# Custom Copilot Instructions\n\nDo not override.", encoding="utf-8"
        )

        # Add qodercli
        copy_local_templates(project, "qodercli", "sh", is_current_dir=True)

        # Verify compatibility instructions preserved
        assert instr_path.exists()
        content = instr_path.read_text(encoding="utf-8")
        assert "Do not override" in content

    def test_multiple_compatibility_files_preserved(self, monkeypatch, tmp_path: Path):
        """When multiple compatibility instruction files exist, all must survive."""
        resource_root = tmp_path / "resource"
        from fixtures.ai_tools_support import make_resource_with_skills

        make_resource_with_skills(resource_root)
        monkeypatch.setattr("specify_cli.get_resource_path", lambda: resource_root)

        from specify_cli import copy_local_templates

        project = tmp_path / "workspace"
        copy_local_templates(project, "codex", "sh")

        # Create several supported compatibility instruction files
        files = {
            "HERMES.md": "# Hermes rules",
            "AGENTS.md": "# Agents rules",
        }
        for path, content in files.items():
            f = project / path
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(content, encoding="utf-8")

        # Add qodercli - should not overwrite the compatibility files
        copy_local_templates(project, "qodercli", "sh", is_current_dir=True)

        # Verify all files preserved
        for path, expected in files.items():
            f = project / path
            actual = f.read_text(encoding="utf-8") if f.exists() else ""
            assert expected in actual, f"{path} was not preserved"

    def test_modified_features_md_is_preserved(self, monkeypatch, tmp_path: Path):
        """Adding an assistant must not overwrite an already-modified features.md.

        features.md is hand-maintained by the /speckit.* commands, so a second init
        that regenerated it would silently discard the user's entries — and the file
        would still look well-formed afterwards.
        """
        resource_root = tmp_path / "resource"
        from fixtures.ai_tools_support import make_resource_with_skills

        make_resource_with_skills(resource_root)
        monkeypatch.setattr("specify_cli.get_resource_path", lambda: resource_root)

        from specify_cli import copy_local_templates

        project = tmp_path / "workspace"
        copy_local_templates(project, "codex", "sh")

        features_path = project / ".specify" / "features.md"
        assert features_path.exists()

        # Modify features.md with user content
        custom_content = "# Custom Features\n\nUser-modified content.\n"
        features_path.write_text(custom_content, encoding="utf-8")

        # Now add qodercli as second assistant
        copy_local_templates(project, "qodercli", "sh")

        # Verify features.md was preserved (not overwritten)
        preserved = features_path.read_text(encoding="utf-8")
        assert preserved == custom_content, (
            f"features.md was overwritten. Expected custom content, got: {preserved[:100]}"
        )
