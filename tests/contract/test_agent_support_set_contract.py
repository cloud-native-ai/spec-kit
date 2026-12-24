"""Contract guard: official support set, profiles, rejection, aliases, docs, dogfooding.

Feature 138 contract clauses C-01..C-14, C-25..C-27, C-31..C-33 (support-set-and-
profiles + command-and-render + rejection-cleanup-and-closeout). Authored red-first:
every assertion targets the six-key contract and fails on the pre-138 support set.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import subprocess
from pathlib import Path

import pytest

import specify_cli as sc

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OFFICIAL = [
    "codex",
    "qodercli",
    "deepseek-harness",
    "hermes",
    "qoder",
    "qoder-ide",
]
REMOVED = ("claude", "copilot", "opencode")
OFFICIAL_LIST_LITERAL = "codex, qodercli, deepseek-harness, hermes, qoder, qoder-ide"

EXPECTED_AGENT_CONFIG = {
    "codex": {
        "name": "Codex CLI",
        "folder": ".codex/",
        "install_url": "https://github.com/openai/codex",
        "requires_cli": True,
    },
    "qodercli": {
        "name": "Qoder CLI",
        "folder": ".qoder/",
        "install_url": "https://qoder.com/zh/cli",
        "requires_cli": True,
    },
    "deepseek-harness": {
        "name": "DeepSeek Harness",
        "folder": ".dsh/",
        "install_url": "https://www.deepseek.com/en/harness/",
        "requires_cli": False,
    },
    "hermes": {
        "name": "Hermes Agent",
        "folder": ".hermes/",
        "install_url": None,
        "requires_cli": True,
    },
    "qoder": {
        "name": "Qoder Desktop",
        "folder": ".qoder/",
        "install_url": "https://qoder.com/zh/qoder",
        "requires_cli": False,
    },
    "qoder-ide": {
        "name": "Qoder IDE",
        "folder": ".qoder/",
        "install_url": "https://qoder.com/zh/ide",
        "requires_cli": False,
    },
}

EXPECTED_PROFILES = {
    "codex": {
        "name": "Codex CLI",
        "folder": ".codex/",
        "install_url": "https://github.com/openai/codex",
        "requires_cli": True,
        "tier": "tier1",
        "command_directory": ".codex/commands",
        "command_format": "md",
        "arg_format": "$ARGUMENTS",
        "skills_symlink": True,
    },
    "qodercli": {
        "name": "Qoder CLI",
        "folder": ".qoder/",
        "install_url": "https://qoder.com/zh/cli",
        "requires_cli": True,
        "tier": "tier1",
        "command_directory": ".qoder/commands",
        "command_format": "md",
        "arg_format": "$ARGUMENTS",
        "skills_symlink": True,
    },
    "deepseek-harness": {
        "name": "DeepSeek Harness",
        "folder": ".dsh/",
        "install_url": "https://www.deepseek.com/en/harness/",
        "requires_cli": False,
        "tier": "tier2",
        "command_directory": ".dsh/skills",
        "command_format": "SKILL.md",
        "arg_format": None,
        "skills_symlink": False,
    },
    "hermes": {
        "name": "Hermes Agent",
        "folder": ".hermes/",
        "install_url": None,
        "requires_cli": True,
        "tier": "tier2",
        "command_directory": ".hermes/commands",
        "command_format": "md",
        "arg_format": "$ARGUMENTS",
        "skills_symlink": True,
    },
    "qoder": {
        "name": "Qoder Desktop",
        "folder": ".qoder/",
        "install_url": "https://qoder.com/zh/qoder",
        "requires_cli": False,
        "tier": "tier2",
        "command_directory": ".qoder/commands",
        "command_format": "md",
        "arg_format": "$ARGUMENTS",
        "skills_symlink": True,
    },
    "qoder-ide": {
        "name": "Qoder IDE",
        "folder": ".qoder/",
        "install_url": "https://qoder.com/zh/ide",
        "requires_cli": False,
        "tier": "tier2",
        "command_directory": ".qoder/commands",
        "command_format": "md",
        "arg_format": "$ARGUMENTS",
        "skills_symlink": True,
    },
}

QODER_RENDER_FIELDS = {
    "name": {"emit": "name"},
    "description": {"emit": "description"},
    "user-invocable": None,
    "disable-model-invocation": None,
    "model-tier": {"emit": "model"},
    "capability-tools": {"emit": "tools", "style": "list"},
    "skills": {"emit": "skills", "style": "list"},
    "run-turn-budget": None,
    "display-color": None,
}


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------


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


def _plain(cell: str) -> str:
    return cell.replace("`", "").replace("*", "").strip()


def _markdown_tables(text: str):
    tables = []
    current = []
    for line in text.splitlines():
        if line.strip().startswith("|"):
            current.append(line.strip())
        elif current:
            tables.append(current)
            current = []
    if current:
        tables.append(current)
    return tables


def _cells(row: str):
    return [cell.strip() for cell in row.strip().strip("|").split("|")]


def _support_matrix_table(text: str):
    for table in _markdown_tables(text):
        if len(table) < 2:
            continue
        header = [_plain(cell).lower() for cell in _cells(table[0])]
        if (
            "key" in header
            and "name" in header
            and "tier" in header
            and any("folder" in cell for cell in header)
            and any("cli" in cell for cell in header)
            and any("source" in cell for cell in header)
        ):
            rows = []
            for line in table[2:]:
                cells = _cells(line)
                if len(cells) != len(header):
                    continue
                rows.append(dict(zip(header, cells)))
            return header, rows
    return None, None


def _support_matrix(text: str):
    _header, rows = _support_matrix_table(text)
    return rows


SUPPORT_MATRIX_COLUMNS = [
    "key",
    "name",
    "tier",
    "agent folder",
    "cli required",
    "official source",
]


def _matrix_row_projection_errors(header, rows, official_keys=None):
    """Return every drift between the docs matrix rows and the owner.

    Pure projection checker: the docs matrix is a projection of AGENT_CONFIG /
    get_assistant_profile, never a second source. Callers pass the parsed rows
    so mutation drills can prove new/removed/reordered keys turn it red.
    """
    official = list(sc._OFFICIAL_ASSISTANT_KEYS if official_keys is None else official_keys)
    errors = []
    if header is None or rows is None:
        return ["support matrix table not found in supported-agent-tools.md"]
    if list(header) != SUPPORT_MATRIX_COLUMNS:
        errors.append(f"support matrix columns drifted: {header!r}")
    if len(official) != 6 or set(official) != set(OFFICIAL):
        errors.append(f"owner support set is not the closed six-key order: {official!r}")
    if len(rows) != len(official):
        errors.append(
            f"support matrix must have exactly {len(official)} rows, got {len(rows)}"
        )
    keys = [_plain(row["key"]) for row in rows]
    if keys != official:
        errors.append(f"support matrix key order drifted: {keys!r} != {official!r}")
    names = [_plain(row["name"]) for row in rows]
    if len(names) != len(set(names)):
        errors.append(f"support matrix names are not unique: {names!r}")
    for row in rows:
        key = _plain(row["key"])
        try:
            profile = sc.get_assistant_profile(key)
        except KeyError:
            errors.append(f"support matrix key {key!r} has no owner profile")
            continue
        name = _plain(row["name"])
        if profile["name"] != name:
            errors.append(f"{key} name projection drifted: {name!r}")
        tier_cell = _plain(row["tier"]).lower()
        expected_tier = "1" if profile["tier"] == "tier1" else "2"
        if expected_tier not in tier_cell:
            errors.append(f"{key} tier projection drifted: {tier_cell!r}")
        folder_cell = next((cell for col, cell in row.items() if "folder" in col), "")
        if profile["folder"] not in _plain(folder_cell):
            errors.append(f"{key} folder projection drifted: {folder_cell!r}")
        cli_cell = next((cell for col, cell in row.items() if "cli" in col), "")
        if _cli_required_true(cli_cell) is not profile["requires_cli"]:
            errors.append(f"{key} CLI-required projection drifted: {cli_cell!r}")
        source_cell = next((cell for col, cell in row.items() if "source" in col), "")
        if profile["install_url"]:
            if profile["install_url"] not in source_cell:
                errors.append(f"{key} official source lacks {profile['install_url']}")
        elif not _plain(source_cell):
            errors.append(f"{key} official source cell is empty")
    folders = {key: sc.AGENT_CONFIG[key]["folder"] for key in official if key in sc.AGENT_CONFIG}
    qoder_keys = [k for k in ("qoder", "qodercli", "qoder-ide") if k in folders]
    if set(qoder_keys) == {"qoder", "qodercli", "qoder-ide"}:
        if any(folders[k] != ".qoder/" for k in qoder_keys):
            errors.append("Qoder family folder exception drifted")
        others = {k: v for k, v in folders.items() if k not in qoder_keys}
        if len(others) != len(set(others.values())) or ".qoder/" in others.values():
            errors.append("non-Qoder folders are not unique")
    return errors


_AI_SYNTAX_RE = re.compile(r"--ai\s+<?([^>\n]+)>?")


def _ai_key_tokens_from_line(line: str):
    """Parse the key tokens following ``--ai`` with token boundary awareness.

    Substring ``index`` is wrong here: ``qoder`` is a prefix of ``qodercli``
    and ``qoder-ide``, so the six keys must be compared as parsed tokens.
    """
    match = _AI_SYNTAX_RE.search(line)
    if not match:
        return None
    return [tok for tok in re.split(r"[|,/\s]+", match.group(1)) if tok]


def _cli_required_true(cell: str) -> bool:
    low = _plain(cell).lower()
    if "not required" in low or low.startswith("no") or "false" in low:
        return False
    return any(token in low for token in ("yes", "true", "required"))


def _load_engine_module(rel_path: str, name: str):
    path = ROOT / rel_path
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _lexists(path: Path) -> bool:
    return path.exists() or path.is_symlink()


# ---------------------------------------------------------------------------
# E-01 / E-02 / E-03 / E-04 / E-05: six-key owner closure
# ---------------------------------------------------------------------------


def test_official_support_set_is_the_closed_six_key_order():
    assert sc.get_official_assistants() == OFFICIAL
    assert list(sc._OFFICIAL_ASSISTANT_KEYS) == OFFICIAL
    assert list(sc.AGENT_CONFIG) == OFFICIAL
    assert set(sc.AGENT_CONFIG) == set(OFFICIAL)
    for removed in REMOVED:
        assert removed not in sc.AGENT_CONFIG
        assert removed not in sc._OFFICIAL_ASSISTANT_KEYS
        assert removed not in sc.get_official_assistants()


def test_tier_classification_closed_sets():
    tiers = sc._ASSISTANT_TIERS
    assert set(tiers) == set(OFFICIAL)
    assert {k for k, v in tiers.items() if v == "tier1"} == {"codex", "qodercli"}
    assert {k for k, v in tiers.items() if v == "tier2"} == {
        "deepseek-harness",
        "hermes",
        "qoder",
        "qoder-ide",
    }


def test_agent_config_entries_match_the_six_key_contract():
    assert {key: sc.AGENT_CONFIG[key] for key in OFFICIAL} == EXPECTED_AGENT_CONFIG
    names = [sc.AGENT_CONFIG[key]["name"] for key in OFFICIAL]
    assert len(names) == len(set(names)) == 6


def test_derived_command_and_metadata_tables_are_closed_sets():
    assert sc._ASSISTANT_COMMAND_DIRS == {
        "codex": ".codex/commands",
        "qodercli": ".qoder/commands",
        "deepseek-harness": ".dsh/skills",
        "hermes": ".hermes/commands",
        "qoder": ".qoder/commands",
        "qoder-ide": ".qoder/commands",
    }
    assert sc._ASSISTANT_EXTENSIONS == {
        "codex": "md",
        "qodercli": "md",
        "deepseek-harness": "SKILL.md",
        "hermes": "md",
        "qoder": "md",
        "qoder-ide": "md",
    }
    assert sc._ASSISTANT_COMMAND_FRONTMATTER == {"qoder", "qodercli", "qoder-ide"}
    assert sc._ASSISTANT_ARG_FORMATS == {
        "codex": "$ARGUMENTS",
        "qodercli": "$ARGUMENTS",
        "deepseek-harness": None,
        "hermes": "$ARGUMENTS",
        "qoder": "$ARGUMENTS",
        "qoder-ide": "$ARGUMENTS",
    }
    assert sc._SKILLS_SYMLINK_ASSISTANTS == {
        "codex",
        "hermes",
        "qoder",
        "qodercli",
        "qoder-ide",
    }
    assert sc._INSTRUCTIONS_FILE_MAP == {
        "codex": "AGENTS.md",
        "qodercli": "AGENTS.md",
        "deepseek-harness": "AGENTS.md",
        "hermes": "HERMES.md",
        "qoder-ide": "AGENTS.md",
    }
    assert sc._IGNORE_FILE_MAP == {"codex": ".codexignore"}
    for table in (
        sc._ASSISTANT_COMMAND_DIRS,
        sc._ASSISTANT_EXTENSIONS,
        sc._ASSISTANT_COMMAND_FRONTMATTER,
        sc._ASSISTANT_ARG_FORMATS,
        sc._SKILLS_SYMLINK_ASSISTANTS,
        sc._INSTRUCTIONS_FILE_MAP,
        sc._IGNORE_FILE_MAP,
    ):
        for removed in REMOVED:
            assert removed not in table


def test_agent_metadata_mapping_closed_set_and_qoder_common_fields():
    mapping = sc._AGENT_METADATA_MAPPING
    assert set(mapping) == set(OFFICIAL)
    render = {t for t, row in mapping.items() if row["mode"] == "render"}
    annotated = {t for t, row in mapping.items() if row["mode"] == "annotated"}
    assert render == {"qodercli", "qoder-ide"}
    assert annotated == {"codex", "hermes", "qoder", "deepseek-harness"}
    for tool in ("qodercli", "qoder-ide"):
        row = mapping[tool]
        assert row["target_dir"] == ".qoder/agents"
        assert row["file_naming"] == "{slug}.agent.md"
        assert row["fields"] == QODER_RENDER_FIELDS
        assert row.get("provenance")
    for tool in ("codex", "hermes", "qoder", "deepseek-harness"):
        row = mapping[tool]
        assert row.get("provenance"), tool
        assert row.get("note"), tool
    assert "未发现" in mapping["deepseek-harness"]["note"]
    assert "静默跳过" in mapping["deepseek-harness"]["note"]
    assert "未发现" in mapping["qoder"]["note"]
    assert "Settings" in mapping["qoder"]["note"] or "应用内" in mapping["qoder"]["note"]
    for removed in REMOVED:
        assert removed not in mapping


def test_profile_cross_asserts_owner_config_and_derived_tables():
    assert list(sc.AGENT_CONFIG) == list(sc._OFFICIAL_ASSISTANT_KEYS) == OFFICIAL
    for key in OFFICIAL:
        cfg = sc.AGENT_CONFIG[key]
        profile = sc.get_assistant_profile(key)
        assert profile["key"] == key
        assert profile["name"] == cfg["name"]
        assert profile["folder"] == cfg["folder"]
        assert profile["install_url"] == cfg["install_url"]
        assert profile["requires_cli"] == cfg["requires_cli"]
        assert profile["tier"] == sc._ASSISTANT_TIERS[key]
        assert profile["command_directory"] == sc._ASSISTANT_COMMAND_DIRS[key]
        assert profile["command_format"] == sc._ASSISTANT_EXTENSIONS[key]
        assert profile["arg_format"] == sc._ASSISTANT_ARG_FORMATS[key]
        assert profile["skills_symlink"] == (key in sc._SKILLS_SYMLINK_ASSISTANTS)
        assert profile["officially_supported"] is True
    assert len({sc.AGENT_CONFIG[key]["name"] for key in OFFICIAL}) == 6
    folders = {key: sc.AGENT_CONFIG[key]["folder"] for key in OFFICIAL}
    for key in ("qoder", "qodercli", "qoder-ide"):
        assert folders[key] == ".qoder/"
    others = {k: v for k, v in folders.items() if k not in {"qoder", "qodercli", "qoder-ide"}}
    assert len(others) == len(set(others.values()))
    assert ".qoder/" not in others.values()


def test_profiles_complete_and_unknown_keys_raise_keyerror():
    for key in OFFICIAL:
        profile = sc.get_assistant_profile(key)
        expected = EXPECTED_PROFILES[key]
        assert profile["key"] == key
        for field, value in expected.items():
            assert profile[field] == value, f"{key}.{field}: {profile[field]!r} != {value!r}"
        assert profile["officially_supported"] is True
    assert sc.get_assistant_profile("deepseek-harness")["arg_format"] is None
    assert sc.get_assistant_profile("deepseek-harness")["command_format"] == "SKILL.md"
    for bad in ("claude", "copilot", "opencode", "Claude", " codex", "codex ", "unknown"):
        with pytest.raises(KeyError):
            sc.get_assistant_profile(bad)


def test_folder_uniqueness_with_qoder_family_exception():
    folders = {key: sc.AGENT_CONFIG[key]["folder"] for key in OFFICIAL}
    for key in ("qoder", "qodercli", "qoder-ide"):
        assert folders[key] == ".qoder/"
    others = {k: v for k, v in folders.items() if k not in {"qoder", "qodercli", "qoder-ide"}}
    assert len(others) == len(set(others.values()))
    assert ".qoder/" not in others.values()


def test_detect_configured_assistants_qoder_dsh_and_removed_dirs(tmp_path: Path):
    qoder_proj = tmp_path / "qoder-proj"
    (qoder_proj / ".qoder").mkdir(parents=True)
    assert sc.detect_configured_assistants(qoder_proj) == [
        "qodercli",
        "qoder",
        "qoder-ide",
    ]

    dsh_proj = tmp_path / "dsh-proj"
    (dsh_proj / ".dsh").mkdir(parents=True)
    assert sc.detect_configured_assistants(dsh_proj) == ["deepseek-harness"]

    removed_proj = tmp_path / "removed-proj"
    for folder in (".claude", ".github", ".opencode"):
        (removed_proj / folder).mkdir(parents=True)
    assert sc.detect_configured_assistants(removed_proj) == []

    mixed = tmp_path / "mixed-proj"
    (mixed / ".hermes").mkdir(parents=True)
    (mixed / ".codex").mkdir(parents=True)
    assert sc.detect_configured_assistants(mixed) == ["codex", "hermes"]


# ---------------------------------------------------------------------------
# E-10 / C-31..C-33: pre-write rejection, default and check surfaces
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "value",
    [
        "claude",
        "copilot",
        "opencode",
        "Claude",
        "CLAUDE",
        "unknown-key",
        "claude ",
        " claude",
        "qoder-desktop",
    ],
)
def test_init_rejects_invalid_ai_values_before_any_write(tmp_path: Path, value: str):
    target = tmp_path / "proj"
    result = _invoke(
        ["init", str(target), "--ai", value, "--no-git", "--ignore-agent-tools"]
    )
    combined = _combined(result)
    assert result.exit_code == 1, combined
    assert not target.exists(), "rejection must write nothing"
    assert value in combined, f"input value {value!r} not echoed verbatim: {combined}"
    lowered = combined.lower()
    if value in REMOVED:
        assert "removed" in lowered, combined
    else:
        assert "unknown" in lowered or "unsupported" in lowered, combined
    assert OFFICIAL_LIST_LITERAL in combined, (
        f"canonical six-key list missing from rejection message: {combined}"
    )


def test_init_removed_key_without_ignore_flag_is_still_rejected_zero_write(
    tmp_path: Path,
):
    target = tmp_path / "proj"
    result = _invoke(["init", str(target), "--ai", "claude", "--no-git"])
    combined = _combined(result)
    assert result.exit_code == 1, combined
    assert not target.exists()
    assert "removed" in combined.lower()
    assert OFFICIAL_LIST_LITERAL in combined


def test_init_interactive_default_is_codex_and_choices_are_six(
    tmp_path: Path, monkeypatch
):
    captured = {}

    def fake_select(choices, prompt, default=None):
        captured["choices"] = list(choices.keys())
        captured["default"] = default
        return "codex"

    monkeypatch.setattr(sc, "select_with_arrows", fake_select)
    monkeypatch.setattr(sc, "has_local_templates", lambda: False)
    result = _invoke(
        ["init", str(tmp_path / "proj"), "--no-git", "--ignore-agent-tools"]
    )
    assert captured.get("default") == "codex", captured
    assert captured.get("choices") == OFFICIAL
    assert result.exit_code == 1  # stopped at the deliberately absent local templates


def test_init_help_lists_six_keys_without_removed_products():
    result = _invoke(["init", "--help"])
    combined = _combined(result)
    assert result.exit_code == 0
    lowered = combined.lower()
    for key in OFFICIAL:
        assert key in lowered, f"{key} missing from init --help"
    for removed in REMOVED:
        assert removed not in lowered, f"{removed} still in init --help"


def test_specify_check_traverses_only_six_keys(monkeypatch):
    called = []

    def fake_check_tool(tool, tracker=None):
        called.append(tool)
        return True

    monkeypatch.setattr(sc, "check_tool", fake_check_tool)
    result = _invoke(["check"])
    combined = _combined(result)
    assert result.exit_code == 0, combined
    agent_calls = [name for name in called if name not in ("git", "code", "code-insiders")]
    assert agent_calls == ["codex", "qodercli", "hermes"], called
    lowered = combined.lower()
    for key in OFFICIAL:
        assert key in lowered, f"{key} missing from specify check output"
    for removed in REMOVED:
        assert removed not in lowered


def _agent_project(root: Path) -> Path:
    templates = root / ".specify" / "agents" / "templates"
    templates.mkdir(parents=True, exist_ok=True)
    (templates / "alpha.agent.md").write_text(
        '---\nname: "Alpha"\ndescription: "Alpha agent."\n---\nBody.\n',
        encoding="utf-8",
    )
    return root


def test_render_agents_legal_values_and_rejections_exit_2_zero_write(tmp_path: Path):
    for tool in ("qodercli", "qoder-ide"):
        project = _agent_project(tmp_path / f"legal-{tool}")
        result = _invoke(["render-agents", "--ai", tool], cwd=project)
        assert result.exit_code == 0, _combined(result)

    rejects = {
        "claude": "removed",
        "copilot": "removed",
        "opencode": "removed",
        "unknown-key": "unknown",
        "Claude": "unknown",
        "qoder": "annotated",
        "codex": "annotated",
        "hermes": "annotated",
        "deepseek-harness": "annotated",
    }
    for value, reason in rejects.items():
        project = _agent_project(tmp_path / f"reject-{value.replace(' ', '_')}")
        before = sorted(
            p.relative_to(project).as_posix()
            for p in project.rglob("*")
        )
        result = _invoke(["render-agents", "--ai", value], cwd=project)
        combined = _combined(result)
        assert result.exit_code == 2, f"{value}: {combined}"
        assert value in combined
        lowered = combined.lower()
        if reason == "removed":
            assert "removed" in lowered, combined
        elif reason == "unknown":
            assert "unknown" in lowered or "unsupported" in lowered, combined
        else:
            assert "annotated" in lowered or "non-render" in lowered, combined
        assert OFFICIAL_LIST_LITERAL in combined, combined
        assert "qodercli" in combined and "qoder-ide" in combined, combined
        after = sorted(
            p.relative_to(project).as_posix()
            for p in project.rglob("*")
        )
        assert after == before, f"{value}: rejection wrote to the filesystem"
        assert not (project / ".qoder" / "agents").exists()
        assert not (project / ".specify" / "agents" / ".render-manifest.json").exists()


def test_render_agents_help_names_only_legal_render_values():
    result = _invoke(["render-agents", "--help"])
    combined = _combined(result)
    assert result.exit_code == 0
    assert "qodercli" in combined and "qoder-ide" in combined
    for removed in REMOVED:
        assert removed not in combined.lower()


# ---------------------------------------------------------------------------
# C-09 / C-10 / C-11: alias generator, sanitize and research lists
# ---------------------------------------------------------------------------


def test_alias_generator_creates_only_supported_instruction_aliases(tmp_path: Path):
    project = tmp_path / "proj"
    (project / ".specify" / "templates").mkdir(parents=True)
    (project / ".specify" / "templates" / "instructions-template.md").write_text(
        "# Instructions\n\n## Overview\n\nFixture project.\n", encoding="utf-8"
    )
    (project / ".specify" / "skills").mkdir(parents=True)
    (project / ".gitignore").write_text("", encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)

    env = dict(os.environ)
    env["GIT_CONFIG_GLOBAL"] = str(tmp_path / "gitconfig")
    env["GIT_CONFIG_SYSTEM"] = str(tmp_path / "gitconfig")
    Path(env["GIT_CONFIG_GLOBAL"]).write_text("", encoding="utf-8")
    Path(env["GIT_CONFIG_SYSTEM"]).write_text("", encoding="utf-8")
    proc = subprocess.run(
        ["bash", str(ROOT / "scripts" / "bash" / "generate-instructions.sh")],
        cwd=project,
        capture_output=True,
        text=True,
        env=env,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr

    supported = {
        "AGENTS.md": ".specify/instructions.md",
        "QODER.md": ".specify/instructions.md",
        "HERMES.md": ".specify/instructions.md",
        ".qoder/project_rules.md": ".specify/instructions.md",
        ".qoder/rules/instructions.md": ".specify/instructions.md",
    }
    for rel, target_rel in supported.items():
        link = project / rel
        assert link.is_symlink(), f"missing supported alias {rel}"
        assert link.resolve() == (project / target_rel).resolve(), rel

    removed_aliases = (
        "CLAUDE.md",
        ".github/copilot-instructions.md",
        ".opencode/instructions.md",
        ".claude/project_rules.md",
        ".github/skills",
        ".claude/skills",
        ".opencode/skills",
    )
    for rel in removed_aliases:
        assert not _lexists(project / rel), f"removed alias still created: {rel}"
    for rel in (".codex/skills", ".hermes/skills", ".qoder/skills"):
        assert not _lexists(project / rel), (
            f"instruction generator must not create skills directory link {rel}"
        )


def test_sanitize_compat_lists_and_research_exclusions_match_supported_aliases():
    engine = _load_engine_module(
        "scripts/python/sanitize-utils.py", "_support_set_sanitize_utils"
    )
    assert list(engine.COMPAT_SYMLINKS) == [
        "AGENTS.md",
        "QODER.md",
        "HERMES.md",
        ".qoder/project_rules.md",
        ".qoder/rules/instructions.md",
        ".codex/skills",
        ".hermes/skills",
        ".qoder/skills",
    ]
    assert engine.COMPAT_SYMLINK_EXPECTATIONS == {
        "AGENTS.md": ".specify/instructions.md",
        "QODER.md": ".qoder",
        "HERMES.md": ".hermes",
        ".qoder/project_rules.md": ".qoder",
        ".qoder/rules/instructions.md": ".qoder",
        ".codex/skills": ".codex",
        ".hermes/skills": ".hermes",
        ".qoder/skills": ".qoder",
    }
    research = (ROOT / "scripts" / "bash" / "research-project.sh").read_text(
        encoding="utf-8"
    )
    for supported in (
        "AGENTS.md",
        "QODER.md",
        "HERMES.md",
        ".qoder/project_rules.md",
        ".qoder/rules/instructions.md",
        ".specify/instructions.md",
    ):
        assert supported in research, f"research exclusion list lost {supported}"
    assert "CLAUDE.md" not in research
    assert ".github/copilot-instructions.md" not in research


# ---------------------------------------------------------------------------
# C-12 / C-13 / C-25: docs projection, glossary, dogfooding, structural invariants
# ---------------------------------------------------------------------------


def test_supported_agent_tools_matrix_projects_owner_six_rows_in_order():
    doc = (ROOT / "docs" / "reference" / "cli" / "supported-agent-tools.md").read_text(
        encoding="utf-8"
    )
    header, rows = _support_matrix_table(doc)
    assert header is not None and rows is not None, (
        "support matrix table not found in supported-agent-tools.md"
    )
    errors = _matrix_row_projection_errors(header, rows)
    assert errors == [], "\n".join(errors)

    ai_sequences = [
        tokens
        for line in doc.splitlines()
        if "--ai" in line
        for tokens in [_ai_key_tokens_from_line(line)]
        if tokens is not None
    ]
    assert OFFICIAL in ai_sequences, (
        "supported-agent-tools.md lacks an --ai syntax line in canonical six-key order: "
        f"{ai_sequences!r}"
    )


def test_docs_matrix_guard_turns_red_on_new_removed_or_reordered_keys():
    doc = (ROOT / "docs" / "reference" / "cli" / "supported-agent-tools.md").read_text(
        encoding="utf-8"
    )
    header, rows = _support_matrix_table(doc)
    assert _matrix_row_projection_errors(header, rows) == []

    extra = [dict(row) for row in rows]
    extra_row = dict(rows[-1])
    extra_row["key"] = "`extra`"
    extra_row["name"] = "Extra Tool"
    extra.append(extra_row)
    assert _matrix_row_projection_errors(header, extra), "new key did not turn guard red"

    assert _matrix_row_projection_errors(header, rows[:-1]), (
        "removed key row did not turn guard red"
    )

    reordered = [dict(rows[0]), dict(rows[2]), dict(rows[1])] + [
        dict(row) for row in rows[3:]
    ]
    assert _matrix_row_projection_errors(header, reordered), (
        "reordered key rows did not turn guard red"
    )

    duplicate_names = [dict(row) for row in rows]
    duplicate_names[1]["name"] = duplicate_names[0]["name"]
    assert _matrix_row_projection_errors(header, duplicate_names), (
        "duplicate names did not turn guard red"
    )

    assert _matrix_row_projection_errors(header, rows, OFFICIAL + ["extra"]), (
        "owner key-set drift did not turn the docs projection red"
    )

    good_line = (
        "specify init <PROJECT_NAME> --ai "
        "<codex|qodercli|deepseek-harness|hermes|qoder|qoder-ide>"
    )
    assert _ai_key_tokens_from_line(good_line) == OFFICIAL
    for bad_line in (
        "specify init <PROJECT_NAME> --ai <codex|qodercli|deepseek-harness|hermes|qoder-ide|qoder>",
        "specify init <PROJECT_NAME> --ai <codex|qodercli|deepseek-harness|hermes|qoder>",
        "specify init <PROJECT_NAME> --ai <codex|qodercli|deepseek-harness|hermes|qoder|qoder-ide|extra>",
    ):
        assert _ai_key_tokens_from_line(bad_line) != OFFICIAL, bad_line


def test_docs_pages_deleted_added_and_qoder_dsh_tables_present():
    cli_dir = ROOT / "docs" / "reference" / "cli"
    for name in ("claude-code.md", "github-copilot.md", "opencode.md"):
        assert not (cli_dir / name).exists(), f"removed page still present: {name}"
    for name in ("deepseek-harness.md", "qoder.md", "qoder-ide.md"):
        assert (cli_dir / name).is_file(), f"missing new docs page: {name}"
    for kept in ("codex-cli.md", "hermes-agent.md", "qoder-cli.md"):
        assert (cli_dir / kept).is_file(), f"missing supported docs page: {kept}"

    skills_dir = ROOT / "docs" / "reference" / "skills"
    for name in ("claude.md", "copilot.md"):
        assert not (skills_dir / name).exists(), f"removed skills page still present: {name}"
    qoder_skill = (skills_dir / "qoder.md").read_text(encoding="utf-8")
    assert "qodercli" in qoder_skill
    setup_skill = (skills_dir / "sdd-project-setup.md").read_text(encoding="utf-8")
    assert "AGENT_CONFIG" in setup_skill or all(
        key in setup_skill for key in OFFICIAL
    )

    supported = (cli_dir / "supported-agent-tools.md").read_text(encoding="utf-8")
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
    for token in (
        "deepseek-harness",
        ".dsh/skills",
        "SKILL.md",
        "https://www.deepseek.com/en/harness/",
    ):
        assert token in supported, f"supported-agent-tools.md lacks DSH fact {token!r}"
    assert "2026-12-24" in supported and "assumption" in lowered
    assert "dsh-superagent-prototype" not in supported


def test_glossary_user_entry_not_overwritten_and_conflict_recorded():
    glossary = (ROOT / ".specify" / "glossary.md").read_text(encoding="utf-8")
    qwen_lines = [line for line in glossary.splitlines() if "Qwen Code CLI" in line]
    assert qwen_lines, "existing user glossary entry disappeared"
    assert any(
        "当前 AGENT_CONFIG 只含 claude/codex/copilot/hermes/opencode/qoder 六工具"
        in line
        and "user" in line
        and "confirmed" in line
        for line in qwen_lines
    ), "origin=user/confirmed Qwen Code CLI entry was silently rewritten"
    assert "Qoder Desktop" not in glossary
    assert "DeepSeek Harness" not in glossary
    conflict = (
        ROOT
        / ".specify"
        / "specs"
        / "138-agent-support-rebalance"
        / "test-evidence"
        / "glossary-conflict.txt"
    )
    assert conflict.is_file() and conflict.stat().st_size > 0
    conflict_text = conflict.read_text(encoding="utf-8")
    assert "Qwen Code CLI" in conflict_text
    assert "pending" in conflict_text.lower() or "待用户确认" in conflict_text


def test_repo_dogfooding_removed_paths_absent_and_preserved_paths_present():
    removed_paths = (
        "CLAUDE.md",
        ".claudeignore",
        ".copilotignore",
        ".claude/agents",
        ".claude/commands",
        ".claude/project_rules.md",
        ".claude/skills",
        ".github/agents",
        ".github/prompts",
        ".github/copilot-instructions.md",
        ".github/skills",
        ".opencode/agents",
        ".opencode/command",
        ".opencode/instructions.md",
        ".opencode/skills",
    )
    for rel in removed_paths:
        assert not _lexists(ROOT / rel), f"removed dogfooding path still present: {rel}"

    preserved = (
        ".claude/settings.local.json",
        ".qoder/settings.local.json",
        ".qoder/project_rules.md",
        ".qoder/rules/instructions.md",
        ".qoder/skills",
        "AGENTS.md",
        "QODER.md",
        "HERMES.md",
    )
    for rel in preserved:
        assert _lexists(ROOT / rel), f"preserved path missing: {rel}"
    assert (ROOT / ".qoder" / "agents").is_dir()
    assert not (ROOT / ".qoder" / "agents").is_symlink()
    assert (ROOT / ".qoder" / "commands").is_dir()

    agent_files = sorted((ROOT / ".qoder" / "agents").glob("*.agent.md"))
    assert len(agent_files) == 39, f"expected 39 shared Qoder agents, got {len(agent_files)}"
    manifest = json.loads(
        (ROOT / ".specify" / "agents" / ".render-manifest.json").read_text(
            encoding="utf-8"
        )
    )
    assert manifest.get("tool") in ("qodercli", "qoder-ide")
    expected_entries = {
        f".qoder/agents/{path.name}" for path in agent_files
    }
    assert set(manifest["entries"]) == expected_entries
    assert len(manifest["entries"]) == 39
    for path in agent_files:
        text = path.read_text(encoding="utf-8")
        assert "maxTurns" not in text, f"{path.name} still emits maxTurns"
        assert not re.search(r"^color:", text, re.MULTILINE), f"{path.name} still emits color"

    instructions = (ROOT / ".specify" / "instructions.md").read_text(encoding="utf-8")
    for key in OFFICIAL:
        assert key in instructions, f".specify/instructions.md lacks {key}"
    lowered = instructions.lower()
    for removed in REMOVED:
        assert removed not in lowered, f".specify/instructions.md still names {removed}"


def test_structural_invariants_and_historical_paths_are_untouched():
    assert (ROOT / "templates" / "vscode-settings.json").is_file()
    assert (ROOT / "templates" / "codexignore-template").is_file()
    assert not _lexists(ROOT / "templates" / "claudeignore-template")
    assert not _lexists(ROOT / ".specify" / "templates" / "claudeignore-template")
    assert not _lexists(ROOT / ".dsh" / "commands")
    assert not _lexists(ROOT / ".dshignore")

    historical = [
        ".specify/specs/136-sdd-loop-efficiency",
        ".specify/specs/137-file-spacetime-coordinate",
        ".specify/archive",
        ".specify/history",
        "docs/reference/history",
    ]
    base = "9c5b6398f784ecbb6fd8066d29ea4b632d539d79"
    proc = subprocess.run(
        ["git", "-C", str(ROOT), "diff", "--name-only", base, "--", *historical],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout.strip() == "", f"historical paths changed: {proc.stdout}"
