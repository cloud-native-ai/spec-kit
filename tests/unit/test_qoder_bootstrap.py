from pathlib import Path

from specify_cli import AGENT_CONFIG, copy_local_templates


def test_qoder_is_registered_in_agent_config():
    qoder = AGENT_CONFIG["qoder"]
    assert qoder["name"] == "Qoder Desktop"
    assert qoder["folder"] == ".qoder/"
    assert qoder["install_url"] == "https://qoder.com/zh/qoder"
    assert qoder["requires_cli"] is False


def test_qodercli_and_qoder_ide_are_registered_in_agent_config():
    qodercli = AGENT_CONFIG["qodercli"]
    assert qodercli["name"] == "Qoder CLI"
    assert qodercli["folder"] == ".qoder/"
    assert qodercli["install_url"] == "https://qoder.com/zh/cli"
    assert qodercli["requires_cli"] is True

    qoder_ide = AGENT_CONFIG["qoder-ide"]
    assert qoder_ide["name"] == "Qoder IDE"
    assert qoder_ide["folder"] == ".qoder/"
    assert qoder_ide["install_url"] == "https://qoder.com/zh/ide"
    assert qoder_ide["requires_cli"] is False


def test_copy_local_templates_generates_qoder_commands(
    monkeypatch, tmp_path: Path, qoder_minimal_resource_path: Path
):
    monkeypatch.setattr(
        "specify_cli.get_resource_path", lambda: qoder_minimal_resource_path
    )

    project_path = tmp_path / "demo"
    copy_local_templates(project_path, "qoder", "sh")

    commands_dir = project_path / ".qoder" / "commands"
    assert commands_dir.exists()
    assert any(commands_dir.glob("*.md"))


def test_copy_local_templates_qoder_symlinks_skills_to_specify(
    monkeypatch, tmp_path: Path, qoder_minimal_resource_path: Path
):
    monkeypatch.setattr(
        "specify_cli.get_resource_path", lambda: qoder_minimal_resource_path
    )

    project_path = tmp_path / "demo"
    copy_local_templates(project_path, "qoder", "sh")

    assert (project_path / ".specify" / "skills").exists()

    qoder_skills = project_path / ".qoder" / "skills"
    assert qoder_skills.exists()
    assert qoder_skills.is_symlink()
    assert qoder_skills.readlink() == Path("../.specify/skills")
    assert qoder_skills.resolve() == (project_path / ".specify" / "skills").resolve()


def test_copy_local_templates_qoder_migrates_existing_qoder_skills(
    monkeypatch, tmp_path: Path, qoder_minimal_resource_path: Path
):
    monkeypatch.setattr(
        "specify_cli.get_resource_path", lambda: qoder_minimal_resource_path
    )

    project_path = tmp_path / "demo"
    (project_path / ".qoder" / "skills" / "legacy").mkdir(parents=True)
    (project_path / ".qoder" / "skills" / "legacy" / "note.txt").write_text(
        "legacy", encoding="utf-8"
    )

    copy_local_templates(project_path, "qoder", "sh", is_current_dir=True)

    assert (project_path / ".specify" / "skills" / "legacy" / "note.txt").exists()
    qoder_skills = project_path / ".qoder" / "skills"
    assert qoder_skills.is_symlink()
    assert qoder_skills.readlink() == Path("../.specify/skills")


def test_qoder_family_shares_one_generated_command_set(
    monkeypatch, tmp_path: Path, qoder_minimal_resource_path: Path
):
    monkeypatch.setattr(
        "specify_cli.get_resource_path", lambda: qoder_minimal_resource_path
    )

    collected = {}
    for key in ("qoder", "qodercli", "qoder-ide"):
        project_path = tmp_path / f"shared-{key}"
        copy_local_templates(project_path, key, "sh")
        commands_dir = project_path / ".qoder" / "commands"
        assert commands_dir.is_dir(), f"{key} did not create .qoder/commands"
        files = {
            path.name: path.read_bytes()
            for path in sorted(commands_dir.glob("speckit.*.md"))
        }
        assert files, f"{key} generated no command copies"
        for name, data in files.items():
            assert data.startswith(b"---\ndescription:"), (
                f"{key} {name} lacks Qoder description frontmatter"
            )
        assert (project_path / ".qoder" / "skills").is_symlink()
        collected[key] = files
    assert collected["qoder"] == collected["qodercli"] == collected["qoder-ide"]
