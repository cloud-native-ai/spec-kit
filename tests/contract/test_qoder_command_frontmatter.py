"""Contract tests: Qoder command copies carry a description frontmatter.

Qoder documents `description` as a required frontmatter field of
`.qoder/commands/*.md` (rendered in the slash-command palette), so
generate_commands() prepends ``---\\ndescription: ...\\n---`` sourced from the
template's `short-description:` key (falling back to the full `description:`).
Pins: every template defines a short single-line description (<=50 chars),
every Qoder copy carries a non-empty frontmatter description matching its
template, and the AUTO-GENERATED marker survives below the frontmatter.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
TEMPLATES_DIR = ROOT / "templates" / "commands"
QODER_DIR = ROOT / ".qoder" / "commands"

FRONTMATTER_RE = re.compile(r"\A---\ndescription: ([^\n]+)\n---\n")
SHORT_DESCRIPTION_RE = re.compile(r"^short-description:\s*(.+)$", re.MULTILINE)


def test_every_template_has_short_description():
    templates = sorted(TEMPLATES_DIR.glob("*.md"))
    assert templates, "no command templates found"
    for template in templates:
        match = SHORT_DESCRIPTION_RE.search(template.read_text(encoding="utf-8"))
        assert match, f"{template.name} missing frontmatter short-description"
        value = match.group(1).strip()
        assert value, f"{template.name} has empty short-description"
        assert len(value) <= 50, (
            f"{template.name} short-description exceeds 50 chars: {value!r}"
        )


def test_qoder_copies_carry_frontmatter_description():
    copies = sorted(QODER_DIR.glob("speckit.*.md"))
    assert copies, "no qoder command copies found"
    for copy in copies:
        match = FRONTMATTER_RE.match(copy.read_text(encoding="utf-8"))
        assert match, f"{copy.name} missing description frontmatter"
        assert match.group(1).strip(), f"{copy.name} has empty description"


def test_qoder_frontmatter_matches_template():
    for copy in sorted(QODER_DIR.glob("speckit.*.md")):
        stem = copy.name[len("speckit.") : -len(".md")]
        template = TEMPLATES_DIR / f"{stem}.md"
        if not template.is_file():
            continue
        short = SHORT_DESCRIPTION_RE.search(template.read_text(encoding="utf-8"))
        frontmatter = FRONTMATTER_RE.match(copy.read_text(encoding="utf-8"))
        assert short and frontmatter, f"{copy.name} frontmatter/template incomplete"
        assert frontmatter.group(1) == short.group(1).strip(), (
            f"{copy.name} frontmatter description drifted from template"
        )


def test_qoder_copies_keep_generated_marker():
    for copy in sorted(QODER_DIR.glob("speckit.*.md")):
        head = "\n".join(copy.read_text(encoding="utf-8").splitlines()[:5])
        assert "AUTO-GENERATED" in head, f"{copy.name} lost AUTO-GENERATED header"


def test_qoder_family_keys_share_one_generated_set(
    monkeypatch, tmp_path: Path, qoder_minimal_resource_path: Path
):
    import specify_cli

    monkeypatch.setattr(
        specify_cli, "get_resource_path", lambda: qoder_minimal_resource_path
    )
    assert specify_cli._ASSISTANT_COMMAND_FRONTMATTER == {
        "qoder",
        "qodercli",
        "qoder-ide",
    }
    collected = {}
    for key in ("qoder", "qodercli", "qoder-ide"):
        project = tmp_path / f"proj-{key}"
        specify_cli.copy_local_templates(project, key, "sh")
        commands_dir = project / ".qoder" / "commands"
        collected[key] = {
            path.name: path.read_bytes()
            for path in sorted(commands_dir.glob("speckit.*.md"))
        }
        assert collected[key], f"{key} generated no copies"
        for name, data in collected[key].items():
            assert FRONTMATTER_RE.match(data.decode("utf-8")), (
                f"{key} {name} lacks generated description frontmatter"
            )
    assert collected["qoder"] == collected["qodercli"] == collected["qoder-ide"]


CLASSIFICATION_RE = re.compile(r"^classification:\s*(\S+)\s*$", re.MULTILINE)
CLASSIFICATION_TOKEN_RE = re.compile(r"\[classification=([A-Za-z_-]+)\]")


def test_copies_carry_template_classification_token():
    """Feature 113 C-107 / FR-003: a classified template's copy carries its value.

    Vacuous until the command templates gain their markers (batch B1); once a template
    declares a value, its generated copy MUST carry the same value in the AUTO-GENERATED
    marker line. The value is derived from each template, never pinned here.
    """
    checked = 0
    for template in sorted(TEMPLATES_DIR.glob("*.md")):
        source = template.read_text(encoding="utf-8")
        match = CLASSIFICATION_RE.search(source)
        if not match:
            continue
        copy = QODER_DIR / f"speckit.{template.stem}.md"
        if not copy.is_file():
            continue
        head = "\n".join(copy.read_text(encoding="utf-8").splitlines()[:5])
        token = CLASSIFICATION_TOKEN_RE.search(head)
        assert token, f"{copy.name} lacks the classification token in its marker line"
        assert token.group(1) == match.group(1), (
            f"{copy.name} token {token.group(1)!r} drifted from template "
            f"{match.group(1)!r}"
        )
        checked += 1
