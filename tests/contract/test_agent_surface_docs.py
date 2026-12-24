"""Contract test: agent-surface docs (contracts/teaching-and-guards.md C-5..C-8).

The host-registration-surface concept lands once in agent-definitions.md
(owner); symlink-model.md and supported-agent-tools.md carry their additions
as pointers, with the verified IDE/CLI provenance pinned.
"""
from __future__ import annotations

from pathlib import Path

import pytest

import specify_cli as sc

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]

AGENT_DEFINITIONS = REPO_ROOT / "shared" / "definitions" / "agent-definitions.md"
SYMLINK_MODEL = REPO_ROOT / "shared" / "workflow" / "symlink-model.md"
SUPPORTED_TOOLS = REPO_ROOT / "docs" / "reference" / "cli" / "supported-agent-tools.md"

OFFICIAL = [
    "codex",
    "qodercli",
    "deepseek-harness",
    "hermes",
    "qoder",
    "qoder-ide",
]


def _plain(cell: str) -> str:
    return cell.replace("`", "").replace("*", "").strip()


def _cells(row: str):
    return [cell.strip() for cell in row.strip().strip("|").split("|")]


def _support_matrix_table(text: str):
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
    for table in tables:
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


def _cli_required_true(cell: str) -> bool:
    low = _plain(cell).lower()
    if "not required" in low or low.startswith("no") or "false" in low:
        return False
    return any(token in low for token in ("yes", "true", "required"))

PROVENANCE_URLS = (
    "https://docs.qoder.com/extensions/subagent",
    "https://docs.qoder.com/cli/subagent",
)


def test_c5_host_registration_surface_defined_once_in_owner():
    text = AGENT_DEFINITIONS.read_text(encoding="utf-8")
    assert "Host Registration Surface" in text
    # C-8 pointer discipline: the section heading appears exactly once
    assert text.count("## Host Registration Surface") == 1


def test_c5_seat_instance_taxonomy_entry():
    text = AGENT_DEFINITIONS.read_text(encoding="utf-8")
    assert "Seat Instance" in text
    assert "team-scope" in text


def test_c6_symlink_model_agent_surface_entry_with_provenance():
    text = SYMLINK_MODEL.read_text(encoding="utf-8")
    for url in PROVENANCE_URLS:
        assert url in text
    assert "2026-10-08" in text
    # pointer, not restatement
    assert "agent-definitions.md" in text


def test_c7_supported_tools_qoder_agent_surface():
    text = SUPPORTED_TOOLS.read_text(encoding="utf-8")
    assert ".qoder/agents" in text
    assert "frontmatter" in text
    assert "~/.qoder/agents" in text


def test_c8_pointer_discipline_no_restatement():
    sym = SYMLINK_MODEL.read_text(encoding="utf-8")
    sup = SUPPORTED_TOOLS.read_text(encoding="utf-8")
    # the concept definition section lives only in the owner
    assert "## Host Registration Surface" not in sym
    assert "## Host Registration Surface" not in sup
    # both reference the owner
    assert "agent-definitions.md" in sym
    assert "agent-definitions.md" in sup


def test_c8_qoder_family_shared_surface_declared_with_three_pages():
    sym = SYMLINK_MODEL.read_text(encoding="utf-8")
    sup = SUPPORTED_TOOLS.read_text(encoding="utf-8")
    agent_defs = AGENT_DEFINITIONS.read_text(encoding="utf-8")
    for text in (sym, sup, agent_defs):
        assert "qodercli" in text and "qoder-ide" in text
    assert ".qoder/agents" in sym or ".qoder/agents" in agent_defs
    pages = ("qoder-cli.md", "qoder.md", "qoder-ide.md")
    for name in pages:
        assert (REPO_ROOT / "docs" / "reference" / "cli" / name).is_file(), name


def test_support_matrix_cross_asserts_owner_profiles_and_columns():
    doc = SUPPORTED_TOOLS.read_text(encoding="utf-8")
    header, rows = _support_matrix_table(doc)
    assert header is not None and rows is not None, "support matrix table not found"
    assert header == [
        "key",
        "name",
        "tier",
        "agent folder",
        "cli required",
        "official source",
    ], header
    keys = [_plain(row["key"]) for row in rows]
    assert keys == sc.get_official_assistants() == list(sc._OFFICIAL_ASSISTANT_KEYS)
    assert keys == OFFICIAL
    assert len(rows) == 6
    names = [_plain(row["name"]) for row in rows]
    assert len(names) == len(set(names)) == 6
    for row in rows:
        key = _plain(row["key"])
        profile = sc.get_assistant_profile(key)
        assert _plain(row["name"]) == profile["name"], key
        tier_cell = _plain(row["tier"]).lower()
        assert ("1" if profile["tier"] == "tier1" else "2") in tier_cell, key
        folder_cell = next(cell for col, cell in row.items() if "folder" in col)
        assert profile["folder"] in _plain(folder_cell), key
        cli_cell = next(cell for col, cell in row.items() if "cli" in col)
        assert _cli_required_true(cli_cell) is profile["requires_cli"], key
        source_cell = next(cell for col, cell in row.items() if "source" in col)
        if profile["install_url"]:
            assert profile["install_url"] in source_cell, key
        else:
            assert _plain(source_cell), key
    folders = {key: sc.AGENT_CONFIG[key]["folder"] for key in OFFICIAL}
    for key in ("qoder", "qodercli", "qoder-ide"):
        assert folders[key] == ".qoder/"
    others = {k: v for k, v in folders.items() if k not in {"qoder", "qodercli", "qoder-ide"}}
    assert len(others) == len(set(others.values()))
    assert ".qoder/" not in others.values()


def test_support_matrix_is_a_docs_projection_pointing_at_the_owner():
    doc = SUPPORTED_TOOLS.read_text(encoding="utf-8")
    assert "AGENT_CONFIG" in doc and "src/specify_cli/__init__.py" in doc, (
        "the docs matrix must point at the AGENT_CONFIG owner instead of becoming "
        "a second source"
    )
    header, rows = _support_matrix_table(doc)
    assert header is not None and rows is not None
    assert [_plain(row["key"]) for row in rows] == OFFICIAL
