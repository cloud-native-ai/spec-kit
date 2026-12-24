"""Contract tests for Codex CLI assistant profile (T016).

Validates that codex is registered in AGENT_CONFIG, _OFFICIAL_ASSISTANT_KEYS,
and that get_assistant_profile returns the expected profile shape.
"""

from pathlib import Path

from specify_cli import (
    AGENT_CONFIG,
    _OFFICIAL_ASSISTANT_KEYS,
    get_assistant_profile,
)

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = (
    ROOT
    / ".specify"
    / "specs"
    / "018-cli-priority-support"
    / "contracts"
    / "cli-priority-support.openapi.yaml"
)


def test_codex_in_agent_config():
    assert "codex" in AGENT_CONFIG


def test_codex_in_official_assistant_keys():
    assert "codex" in _OFFICIAL_ASSISTANT_KEYS


def test_codex_profile_folder():
    profile = get_assistant_profile("codex")
    assert profile["folder"] == ".codex/"


def test_codex_profile_command_directory():
    profile = get_assistant_profile("codex")
    assert profile["command_directory"] == ".codex/commands"


def test_codex_profile_command_format():
    profile = get_assistant_profile("codex")
    assert profile["command_format"] == "md"


def test_codex_profile_arg_format():
    profile = get_assistant_profile("codex")
    assert profile["arg_format"] == "$ARGUMENTS"


def test_codex_profile_requires_cli():
    profile = get_assistant_profile("codex")
    assert profile["requires_cli"] is True


def test_codex_profile_officially_supported():
    profile = get_assistant_profile("codex")
    assert profile["officially_supported"] is True


def test_codex_profile_tier():
    profile = get_assistant_profile("codex")
    assert profile["tier"] == "tier1"


def test_contract_file_lists_codex():
    content = CONTRACT.read_text(encoding="utf-8")
    assert "codex" in content
    assert "/projects/init:" in content


def test_official_support_set_is_closed_six_keys_in_order():
    assert list(_OFFICIAL_ASSISTANT_KEYS) == [
        "codex",
        "qodercli",
        "deepseek-harness",
        "hermes",
        "qoder",
        "qoder-ide",
    ]
    assert set(AGENT_CONFIG) == set(_OFFICIAL_ASSISTANT_KEYS)
    for removed in ("claude", "copilot", "opencode"):
        assert removed not in AGENT_CONFIG
        assert removed not in _OFFICIAL_ASSISTANT_KEYS


def test_shared_support_maps_reflect_the_six_key_contract():
    from specify_cli import (
        _ASSISTANT_TIERS,
        _IGNORE_FILE_MAP,
        _INSTRUCTIONS_FILE_MAP,
        _SKILLS_SYMLINK_ASSISTANTS,
    )

    assert _INSTRUCTIONS_FILE_MAP == {
        "codex": "AGENTS.md",
        "qodercli": "AGENTS.md",
        "deepseek-harness": "AGENTS.md",
        "hermes": "HERMES.md",
        "qoder-ide": "AGENTS.md",
    }
    assert _IGNORE_FILE_MAP == {"codex": ".codexignore"}
    assert _SKILLS_SYMLINK_ASSISTANTS == {
        "codex",
        "hermes",
        "qoder",
        "qodercli",
        "qoder-ide",
    }
    assert _ASSISTANT_TIERS["codex"] == "tier1"
    assert _ASSISTANT_TIERS["qodercli"] == "tier1"
