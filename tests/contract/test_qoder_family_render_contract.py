"""Contract guard: Qoder family profiles, shared surfaces and render semantics.

Feature 138 clauses C-06..C-08, C-18..C-23, C-29: three product keys over a shared
`.qoder/` folder, shared commands, shared agent render with common fields only,
sorted/deduped unmapped reporting, single manifest entries, byte-identical dual-key
rendering, `--ai qoder` rejection, detection and migration documentation.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path

import pytest

import specify_cli as sc
from fixtures.ai_tools_support import (
    add_render_manifest_entry,
    qoder_shared_agent_rel,
    write_legacy_command,
    write_qoder_shared_agent,
)

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OFFICIAL_LIST_LITERAL = "codex, qodercli, deepseek-harness, hermes, qoder, qoder-ide"
QODER_FAMILY = ("qoder", "qodercli", "qoder-ide")
COMMON_FIELDS = {"name", "description", "model", "tools", "skills"}
UNMAPPED_KEYS = ["disable-model-invocation", "display-color", "run-turn-budget", "user-invocable"]


def _combined(result) -> str:
    return (result.output or "") + (getattr(result, "stderr", None) or "")


def _invoke(args, cwd=None):
    from typer.testing import CliRunner

    previous = os.getcwd()
    if cwd is not None:
        os.chdir(cwd)
    try:
        return CliRunner().invoke(sc.app, args)
    finally:
        os.chdir(previous)


def _min_resource(tmp_path: Path, monkeypatch) -> Path:
    from fixtures.ai_tools_support import make_resource_with_skills

    resource = make_resource_with_skills(tmp_path / "resource")
    monkeypatch.setattr(sc, "get_resource_path", lambda: resource)
    return resource


def _agent_def(slug: str, extra: str = "") -> str:
    return (
        "---\n"
        f'name: "{slug.title()}"\n'
        f'description: "{slug.title()} agent."\n'
        "user-invocable: true\n"
        "disable-model-invocation: false\n"
        "model-tier: performance\n"
        "capability-tools: [Read, Grep]\n"
        "skills: [memory-recall]\n"
        "run-turn-budget: 12\n"
        "display-color: blue\n"
        "team-scope: my-team\n"
        f"{extra}"
        "---\n"
        f"Body of {slug}.\n"
    )


def _agent_project(root: Path, slug: str = "alpha", extra: str = "") -> Path:
    templates = root / ".specify" / "agents" / "templates"
    templates.mkdir(parents=True, exist_ok=True)
    (templates / f"{slug}.agent.md").write_text(_agent_def(slug, extra), encoding="utf-8")
    return root


def _frontmatter(text: str):
    lines = text.splitlines()
    assert lines and lines[0] == "---"
    end = lines.index("---", 1)
    return lines[1:end], lines[end + 1 :]


def _tree_state(root: Path) -> dict:
    state = {}
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root).as_posix()
        if path.is_symlink():
            state[rel] = ("symlink", os.readlink(path))
        elif path.is_dir():
            state[rel] = ("dir", None)
        elif path.is_file():
            state[rel] = ("file", hashlib.sha256(path.read_bytes()).hexdigest())
    return state


def _mentions_key(text: str, key: str) -> bool:
    return re.search(rf"(?<![A-Za-z0-9-]){re.escape(key)}(?![A-Za-z0-9-])", text) is not None


# ---------------------------------------------------------------------------
# C-06 / C-08 / C-19: profiles, folder exception, detection
# ---------------------------------------------------------------------------


def test_qoder_family_profiles_modes_and_urls():
    expected = {
        "qoder": {
            "name": "Qoder Desktop",
            "install_url": "https://qoder.com/zh/qoder",
            "requires_cli": False,
            "tier": "tier2",
            "mode": "annotated",
        },
        "qodercli": {
            "name": "Qoder CLI",
            "install_url": "https://qoder.com/zh/cli",
            "requires_cli": True,
            "tier": "tier1",
            "mode": "render",
        },
        "qoder-ide": {
            "name": "Qoder IDE",
            "install_url": "https://qoder.com/zh/ide",
            "requires_cli": False,
            "tier": "tier2",
            "mode": "render",
        },
    }
    for key in QODER_FAMILY:
        assert key in sc.AGENT_CONFIG
        assert key in sc._OFFICIAL_ASSISTANT_KEYS
        profile = sc.get_assistant_profile(key)
        config = expected[key]
        assert profile["name"] == config["name"]
        assert profile["folder"] == ".qoder/"
        assert profile["install_url"] == config["install_url"]
        assert profile["requires_cli"] is config["requires_cli"]
        assert profile["tier"] == config["tier"]
        assert profile["command_directory"] == ".qoder/commands"
        assert profile["command_format"] == "md"
        assert profile["arg_format"] == "$ARGUMENTS"
        assert profile["skills_symlink"] is True
        assert profile["officially_supported"] is True
        assert sc._ASSISTANT_COMMAND_DIRS[key] == ".qoder/commands"
        assert sc._ASSISTANT_COMMAND_FRONTMATTER.issuperset({key})
        assert sc._ASSISTANT_TIERS[key] == config["tier"]
        assert sc._SKILLS_SYMLINK_ASSISTANTS.issuperset({key})
        assert sc._AGENT_METADATA_MAPPING[key]["mode"] == config["mode"]
        assert sc._AGENT_METADATA_MAPPING[key].get("provenance")

    assert sc._INSTRUCTIONS_FILE_MAP.get("qodercli") == "AGENTS.md"
    assert sc._INSTRUCTIONS_FILE_MAP.get("qoder-ide") == "AGENTS.md"
    assert "qoder" not in sc._INSTRUCTIONS_FILE_MAP
    assert sc._IGNORE_FILE_MAP.get("qoder") is None
    assert "qoder" not in sc._IGNORE_FILE_MAP

    for constant in ("_QODER_AGENT_COLORS", "_OPENCODE_THEME_COLORS", "_OPENCODE_COLOR_HEX_MAP"):
        assert not hasattr(sc, constant), f"retired constant still present: {constant}"

    for tool in ("qodercli", "qoder-ide"):
        fields = sc._AGENT_METADATA_MAPPING[tool]["fields"]
        assert fields["name"] == {"emit": "name"}
        assert fields["description"] == {"emit": "description"}
        assert fields["model-tier"] == {"emit": "model"}
        assert fields["capability-tools"] == {"emit": "tools", "style": "list"}
        assert fields["skills"] == {"emit": "skills", "style": "list"}
        for key in ("user-invocable", "disable-model-invocation", "run-turn-budget", "display-color"):
            assert fields[key] is None


def test_qoder_folder_exception_and_detection_returns_three_keys(tmp_path: Path):
    (tmp_path / ".qoder").mkdir()
    assert sc.detect_configured_assistants(tmp_path) == [
        "qodercli",
        "qoder",
        "qoder-ide",
    ]
    folders = {k: sc.AGENT_CONFIG[k]["folder"] for k in sc._OFFICIAL_ASSISTANT_KEYS}
    assert folders["qoder"] == folders["qodercli"] == folders["qoder-ide"] == ".qoder/"
    others = {k: v for k, v in folders.items() if k not in QODER_FAMILY}
    assert len(others) == len(set(others.values()))


# ---------------------------------------------------------------------------
# C-06 / C-18: CLI check semantics and shared command surface
# ---------------------------------------------------------------------------


def test_qodercli_cli_check_failure_and_ignore_flag_behavior(tmp_path: Path, monkeypatch):
    target = tmp_path / "proj"
    called = []

    def fake_false(tool, tracker=None):
        called.append(tool)
        return False

    monkeypatch.setattr(sc, "check_tool", fake_false)
    result = _invoke(["init", str(target), "--ai", "qodercli", "--no-git"])
    combined = _combined(result)
    assert result.exit_code == 1, combined
    assert "qodercli" in called
    assert "qodercli" in combined
    assert "https://qoder.com/zh/cli" in combined
    assert "--ignore-agent-tools" in combined
    assert not target.exists(), "failed CLI check must not write the target"

    _min_resource(tmp_path, monkeypatch)
    called.clear()
    target2 = tmp_path / "proj-ignore"
    result2 = _invoke(
        ["init", str(target2), "--ai", "qodercli", "--no-git", "--ignore-agent-tools"]
    )
    assert result2.exit_code == 0, _combined(result2)
    assert "qodercli" not in called, "--ignore-agent-tools must skip the CLI check"
    assert (target2 / ".qoder" / "commands").is_dir()
    assert (target2 / ".qoder" / "skills").is_symlink()


def test_qoder_desktop_init_does_not_run_cli_check(tmp_path: Path, monkeypatch):
    _min_resource(tmp_path, monkeypatch)
    called = []
    monkeypatch.setattr(
        sc, "check_tool", lambda tool, tracker=None: called.append(tool) or False
    )
    target = tmp_path / "proj-qoder"
    result = _invoke(["init", str(target), "--ai", "qoder", "--no-git"])
    assert result.exit_code == 0, _combined(result)
    assert "qoder" not in called
    assert (target / ".qoder").is_dir()
    assert (target / ".qoder" / "commands").is_dir()
    assert not (target / ".qoder" / "agents").exists(), (
        "qoder Desktop is annotated and must not render agents"
    )


def test_shared_qoder_commands_are_one_byte_identical_set(tmp_path: Path, monkeypatch):
    _min_resource(tmp_path, monkeypatch)
    collected = {}
    for key in QODER_FAMILY:
        project = tmp_path / f"cmd-{key}"
        sc.copy_local_templates(project, key, "sh")
        commands_dir = project / ".qoder" / "commands"
        assert commands_dir.is_dir(), f"{key} did not create .qoder/commands"
        files = {
            path.name: path.read_bytes()
            for path in sorted(commands_dir.glob("speckit.*.md"))
        }
        assert len(files) >= 6, f"{key} generated too few commands: {sorted(files)}"
        for name, data in files.items():
            assert data.startswith(b"---\ndescription:"), (
                f"{key} {name} lacks Qoder description frontmatter"
            )
        assert (project / ".qoder" / "skills").is_symlink()
        collected[key] = files
    assert collected["qoder"] == collected["qodercli"] == collected["qoder-ide"]


# ---------------------------------------------------------------------------
# C-19 / C-20 / C-21: shared agent render, unmapped, manifest, idempotence
# ---------------------------------------------------------------------------


def test_shared_qoder_agent_render_common_fields_unmapped_and_manifest(tmp_path: Path):
    project = _agent_project(tmp_path / "proj")

    stats_cli = sc.render_agents_for_tool(project, "qodercli")
    assert stats_cli["rendered"] == 1
    assert stats_cli["backups"] == []
    assert stats_cli["unmapped"]["alpha"] == UNMAPPED_KEYS
    assert stats_cli["unmapped"]["alpha"] == sorted(set(stats_cli["unmapped"]["alpha"]))

    target = project / ".qoder" / "agents" / "alpha.agent.md"
    assert target.is_file() and not target.is_symlink()
    text = target.read_text(encoding="utf-8")
    fm_lines, body_lines = _frontmatter(text)
    keys = [line.split(":", 1)[0].strip() for line in fm_lines if line.strip()]
    assert set(keys) == COMMON_FIELDS, keys
    assert len(keys) == len(COMMON_FIELDS)
    fm = {line.split(":", 1)[0].strip(): line.split(":", 1)[1].strip() for line in fm_lines if line.strip()}
    assert fm["name"] == "Alpha"
    assert fm["description"] == "Alpha agent."
    assert fm["model"] == "performance"
    assert fm["tools"] == "[Read, Grep]"
    assert fm["skills"] == "[memory-recall]"
    assert "Body of alpha." in "\n".join(body_lines)
    for forbidden in (
        "maxTurns",
        "color:",
        "user-invocable",
        "disable-model-invocation",
        "run-turn-budget",
        "display-color",
        "team-scope",
    ):
        assert forbidden not in text, f"shared output leaks {forbidden!r}"
    cli_bytes = target.read_bytes()

    stats_ide = sc.render_agents_for_tool(project, "qoder-ide")
    assert stats_ide["rendered"] == 1
    assert stats_ide["backups"] == []
    assert stats_ide["unmapped"] == stats_cli["unmapped"]
    assert target.read_bytes() == cli_bytes, "qodercli/qoder-ide output must be byte-identical"

    manifest_path = project / ".specify" / "agents" / ".render-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert set(manifest["entries"]) == {".qoder/agents/alpha.agent.md"}
    assert len(manifest["entries"]) == 1
    assert manifest["tool"] == "qoder-ide"
    entry_hash = manifest["entries"][".qoder/agents/alpha.agent.md"]["sha256"]

    stats_again = sc.render_agents_for_tool(project, "qodercli")
    assert stats_again["backups"] == []
    assert target.read_bytes() == cli_bytes
    manifest_again = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert set(manifest_again["entries"]) == {".qoder/agents/alpha.agent.md"}
    assert len(manifest_again["entries"]) == 1
    assert manifest_again["entries"][".qoder/agents/alpha.agent.md"]["sha256"] == entry_hash
    assert manifest_again["tool"] == "qodercli"
    backup_root = project / ".specify" / "agents" / ".backups"
    assert not backup_root.exists() or not any(backup_root.rglob("*")), (
        "idempotent shared rendering must not create false backups"
    )


def test_shared_render_unmapped_report_cli_and_no_invented_unmapped(tmp_path: Path):
    project = tmp_path / "proj"
    templates = project / ".specify" / "agents" / "templates"
    templates.mkdir(parents=True, exist_ok=True)
    (templates / "alpha.agent.md").write_text(
        '---\nname: "Alpha"\ndescription: "Alpha agent."\n'
        "user-invocable: true\n"
        "run-turn-budget: 12\n"
        "display-color: blue\n"
        "---\nBody.\n",
        encoding="utf-8",
    )
    result = _invoke(["render-agents", "--ai", "qodercli"], cwd=project)
    combined = _combined(result)
    assert result.exit_code == 0, combined
    assert "unmapped intents on 1 agent(s)" in combined
    assert "display-color, run-turn-budget, user-invocable" in combined

    plain = tmp_path / "plain-proj"
    plain_templates = plain / ".specify" / "agents" / "templates"
    plain_templates.mkdir(parents=True, exist_ok=True)
    (plain_templates / "minimal.agent.md").write_text(
        '---\nname: "Minimal"\ndescription: "Minimal agent."\n---\nBody.\n',
        encoding="utf-8",
    )
    stats = sc.render_agents_for_tool(plain, "qodercli")
    assert stats["rendered"] == 1
    assert stats["unmapped"] == {}


def test_render_agents_ai_qoder_rejected_zero_write(tmp_path: Path):
    project = _agent_project(tmp_path / "proj")
    before = _tree_state(project)
    result = _invoke(["render-agents", "--ai", "qoder"], cwd=project)
    combined = _combined(result)
    assert result.exit_code == 2, combined
    assert "qoder" in combined
    assert "annotated" in combined.lower() or "non-render" in combined.lower()
    assert OFFICIAL_LIST_LITERAL in combined
    assert "qodercli" in combined and "qoder-ide" in combined
    assert _tree_state(project) == before
    assert not (project / ".qoder" / "agents").exists()
    assert not (project / ".specify" / "agents" / ".render-manifest.json").exists()


# ---------------------------------------------------------------------------
# C-29: migration documentation and difference tables
# ---------------------------------------------------------------------------


def test_qoder_migration_docs_and_difference_tables():
    docs = {
        "README.md": (ROOT / "README.md").read_text(encoding="utf-8"),
        "installation": (ROOT / "docs" / "tutorials" / "installation.md").read_text(
            encoding="utf-8"
        ),
        "qoder-cli.md": (ROOT / "docs" / "reference" / "cli" / "qoder-cli.md").read_text(
            encoding="utf-8"
        ),
    }
    for name, text in docs.items():
        assert _mentions_key(text, "qoder"), f"{name} lacks standalone qoder key"
        assert "qodercli" in text, f"{name} lacks qodercli"
        assert "qoder-ide" in text, f"{name} lacks qoder-ide"
        assert "Qoder Desktop" in text, f"{name} lacks Qoder Desktop product mapping"
    combined = "\n".join(docs.values())
    assert "2026-12-24" in combined
    assert "--ai qodercli" in combined
    assert "render-agents" in combined
    assert "2026-12-24" in docs["qoder-cli.md"]

    supported = (ROOT / "docs" / "reference" / "cli" / "supported-agent-tools.md").read_text(
        encoding="utf-8"
    )
    lowered = supported.lower()
    for token in (
        "Qoder Desktop",
        "Qoder CLI",
        "Qoder IDE",
        "https://qoder.com/zh/qoder",
        "https://qoder.com/zh/cli",
        "https://qoder.com/zh/ide",
        "2026-12-24",
    ):
        assert token in supported, f"supported-agent-tools.md lacks {token!r}"
    assert "assumption" in lowered
    assert ("history" in lowered and "memory" in lowered) or (
        "历史" in supported and "记忆" in supported
    )

    pages = {
        "qoder.md": "https://qoder.com/zh/qoder",
        "qoder-cli.md": "https://qoder.com/zh/cli",
        "qoder-ide.md": "https://qoder.com/zh/ide",
    }
    for filename, url in pages.items():
        page = ROOT / "docs" / "reference" / "cli" / filename
        assert page.is_file(), f"missing docs page {filename}"
        text = page.read_text(encoding="utf-8")
        assert url in text, f"{filename} lacks {url}"
        assert "2026-12-24" in text, f"{filename} lacks dated source capture"
        assert "assumption" in text.lower(), f"{filename} lacks Assumption marking"
    ide_text = (ROOT / "docs" / "reference" / "cli" / "qoder-ide.md").read_text(
        encoding="utf-8"
    )
    assert "VS Code" in ide_text or "vscode" in ide_text.lower()


def test_existing_qoder_workspace_artifacts_are_not_legacy_candidates(tmp_path: Path):
    root = tmp_path / "ws"
    (root / ".specify").mkdir(parents=True)
    (root / ".specify" / "instructions.md").write_text("# I\n", encoding="utf-8")
    (root / ".specify" / "skills").mkdir()
    (root / ".qoder" / "commands").mkdir(parents=True)
    (root / ".qoder" / "commands" / "speckit.plan.md").write_text(
        "# qoder plan\n", encoding="utf-8"
    )
    write_qoder_shared_agent(root, "shared")
    (root / ".qoder" / "rules").mkdir(parents=True)
    (root / ".qoder" / "rules" / "instructions.md").write_text("# rules\n", encoding="utf-8")
    (root / ".qoder" / "project_rules.md").write_text("# project rules\n", encoding="utf-8")
    (root / ".qoder" / "skills").mkdir()

    decisions = sc.plan_obsolete_framework_asset_removals(root, "qodercli")
    assert not any(d["path"].startswith(".qoder/") for d in decisions)
    preserver = getattr(sc, "plan_obsolete_framework_asset_preservations", None)
    if callable(preserver):
        assert not any(
            entry["path"].startswith(".qoder/") for entry in preserver(root, "qodercli")
        )
    sc.cleanup_obsolete_framework_assets(root, "qodercli")
    for keep in (
        ".qoder/commands/speckit.plan.md",
        qoder_shared_agent_rel("shared"),
        ".qoder/rules/instructions.md",
        ".qoder/project_rules.md",
        ".qoder/skills",
    ):
        assert (root / keep).exists(), f"Qoder artifact {keep} was touched"
