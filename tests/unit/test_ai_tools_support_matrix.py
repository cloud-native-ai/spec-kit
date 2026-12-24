"""Unit tests for assistant profile uniqueness and official assistant list.

Validates that the assistant support matrix is complete, consistent, and
that each official assistant has a well-defined profile (Feature 022).
"""

import pytest

from specify_cli import (
    _OFFICIAL_ASSISTANT_KEYS,
    AGENT_CONFIG,
    get_assistant_profile,
    get_official_assistants,
)


class TestAssistantProfileUniqueness:
    def test_all_official_keys_are_in_agent_config(self):
        """Every official assistant key must have an AGENT_CONFIG entry."""
        for key in _OFFICIAL_ASSISTANT_KEYS:
            assert key in AGENT_CONFIG, (
                f"Official assistant '{key}' missing from AGENT_CONFIG"
            )

    def test_agent_config_folder_uniqueness(self):
        """Folders are unique except the Qoder family sharing .qoder/."""
        folders = {k: AGENT_CONFIG[k]["folder"] for k in _OFFICIAL_ASSISTANT_KEYS}
        qoder_family = {"qoder", "qodercli", "qoder-ide"}
        for key in qoder_family:
            assert folders[key] == ".qoder/"
        others = {k: v for k, v in folders.items() if k not in qoder_family}
        assert len(others) == len(set(others.values())), (
            f"Duplicate folders detected: {others}"
        )
        assert ".qoder/" not in others.values()

    def test_agent_config_name_uniqueness(self):
        """Each assistant display name must be unique."""
        names = [AGENT_CONFIG[k]["name"] for k in _OFFICIAL_ASSISTANT_KEYS]
        assert len(names) == len(set(names)), (
            f"Duplicate display names detected: {names}"
        )

    def test_six_official_assistants(self):
        """The official list must contain exactly the six rebalanced assistants."""
        assert len(_OFFICIAL_ASSISTANT_KEYS) == 6
        assert _OFFICIAL_ASSISTANT_KEYS == [
            "codex",
            "qodercli",
            "deepseek-harness",
            "hermes",
            "qoder",
            "qoder-ide",
        ]

    def test_get_official_assistants_returns_correct_list(self):
        """get_official_assistants() returns the canonical ordered list."""
        result = get_official_assistants()
        assert result == _OFFICIAL_ASSISTANT_KEYS
        assert len(result) == 6


class TestAssistantProfile:
    def test_profile_has_required_fields(self):
        """Each profile must contain key metadata fields."""
        for key in _OFFICIAL_ASSISTANT_KEYS:
            profile = get_assistant_profile(key)
            assert "key" in profile
            assert profile["key"] == key
            assert "name" in profile or "display_name" in profile
            assert "folder" in profile
            assert "officially_supported" in profile
            assert profile["officially_supported"] is True

    def test_deepseek_harness_does_not_require_cli(self):
        profile = get_assistant_profile("deepseek-harness")
        assert profile.get("requires_cli") is False
        assert profile.get("command_format") == "SKILL.md"
        assert profile.get("arg_format") is None

    def test_qoder_desktop_and_ide_do_not_require_cli(self):
        for key in ("qoder", "qoder-ide"):
            profile = get_assistant_profile(key)
            assert profile.get("requires_cli") is False

    def test_qodercli_requires_cli(self):
        profile = get_assistant_profile("qodercli")
        assert profile.get("requires_cli") is True

    def test_unknown_key_raises_keyerror(self):
        with pytest.raises(KeyError):
            get_assistant_profile("nonexistent")

    def test_each_profile_has_command_directory(self):
        for key in _OFFICIAL_ASSISTANT_KEYS:
            profile = get_assistant_profile(key)
            assert profile.get("command_directory"), (
                f"Assistant '{key}' missing command_directory"
            )

    def test_each_profile_has_extension(self):
        for key in _OFFICIAL_ASSISTANT_KEYS:
            profile = get_assistant_profile(key)
            assert profile.get("command_format"), (
                f"Assistant '{key}' missing command_format"
            )
