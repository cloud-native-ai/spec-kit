"""Contract test: ensure_specify_symlink with 'skills' preserves existing behavior."""

import pytest
from pathlib import Path

from specify_cli import ensure_specify_symlink


@pytest.mark.contract
class TestSkillsSymlinkRegression:
    """Regression guard: skills symlinks work identically after refactor to ensure_specify_symlink."""

    def test_codex_skills_symlink_resolves(self, tmp_path):
        (tmp_path / ".specify").mkdir()
        ensure_specify_symlink(tmp_path, ".codex", "skills")

        link = tmp_path / ".codex" / "skills"
        assert link.is_symlink()
        assert link.resolve() == (tmp_path / ".specify" / "skills").resolve()

    def test_qoder_skills_symlink_resolves(self, tmp_path):
        (tmp_path / ".specify").mkdir()
        ensure_specify_symlink(tmp_path, ".qoder", "skills")

        link = tmp_path / ".qoder" / "skills"
        assert link.is_symlink()
        assert link.resolve() == (tmp_path / ".specify" / "skills").resolve()

    def test_hermes_skills_symlink_resolves(self, tmp_path):
        (tmp_path / ".specify").mkdir()
        ensure_specify_symlink(tmp_path, ".hermes", "skills")

        link = tmp_path / ".hermes" / "skills"
        assert link.is_symlink()
        assert link.resolve() == (tmp_path / ".specify" / "skills").resolve()

    def test_qoder_family_shares_one_skills_symlink(self, tmp_path):
        from specify_cli import _SKILLS_SYMLINK_ASSISTANTS

        assert _SKILLS_SYMLINK_ASSISTANTS == {
            "codex",
            "hermes",
            "qoder",
            "qodercli",
            "qoder-ide",
        }
        (tmp_path / ".specify").mkdir()
        ensure_specify_symlink(tmp_path, ".qoder", "skills")
        link = tmp_path / ".qoder" / "skills"
        assert link.is_symlink()
        assert link.resolve() == (tmp_path / ".specify" / "skills").resolve()
        assert not (tmp_path / ".github" / "skills").exists()
        assert not (tmp_path / ".claude" / "skills").exists()
        assert not (tmp_path / ".opencode" / "skills").exists()

    def test_skills_content_preserved_after_migration(self, tmp_path):
        (tmp_path / ".specify").mkdir()
        skills_dir = tmp_path / ".codex" / "skills"
        skills_dir.mkdir(parents=True)
        (skills_dir / "my-skill" / "SKILL.md").parent.mkdir()
        (skills_dir / "my-skill" / "SKILL.md").write_text("skill content")

        ensure_specify_symlink(tmp_path, ".codex", "skills")

        assert (tmp_path / ".specify" / "skills" / "my-skill" / "SKILL.md").read_text() == "skill content"
        assert (tmp_path / ".codex" / "skills").is_symlink()
