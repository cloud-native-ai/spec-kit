"""Contract guard: DeepSeek Harness support, SKILL bundles and evidence boundary.

Feature 138 clauses C-15, C-16, C-17, C-28 and FR-007..FR-009, FR-022: config/profile,
init CLI-check skip, `.dsh/skills/speckit-<stem>/SKILL.md` exact transform, idempotence,
no fabricated surfaces, annotated render rejection, 100% coverage and docs discipline.
"""

from __future__ import annotations

import hashlib
import os
import re
from pathlib import Path

import pytest

import specify_cli as sc
from fixtures.ai_tools_support import (
    dsh_skill_bundle_rel,
    make_resource_with_skills,
)

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
DSH_KEY = "deepseek-harness"
OFFICIAL = [
    "codex",
    "qodercli",
    "deepseek-harness",
    "hermes",
    "qoder",
    "qoder-ide",
]
OFFICIAL_LIST_LITERAL = "codex, qodercli, deepseek-harness, hermes, qoder, qoder-ide"
INPUT_CONVENTION_LINE = (
    "Input convention: `$ARGUMENTS` denotes the user input supplied with the "
    "invocation; DeepSeek Harness documents no runtime substitution."
)
MARKER_PREFIX = (
    "<!-- AUTO-GENERATED from templates/commands/{stem}.md — do not edit; "
    "edit the source template, then run scripts/python/regen-command-copies.py"
)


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


def _resource_with_commands(tmp_path: Path, monkeypatch, extra_commands=None) -> Path:
    resource = make_resource_with_skills(tmp_path / "resource")
    commands = resource / "templates" / "commands"
    for name, content in (extra_commands or {}).items():
        (commands / f"{name}.md").write_text(content, encoding="utf-8")
    monkeypatch.setattr(sc, "get_resource_path", lambda: resource)
    return resource


def _dsh_alpha():
    return (
        "---\n"
        'description: "Alpha full description"\n'
        'short-description: "Alpha short description"\n'
        "classification: external\n"
        "sh: |\n"
        "  echo run {ARGS}\n"
        "---\n"
        "\n"
        "# Alpha\n"
        "\n"
        "Args literal: $ARGUMENTS\n"
        "Brace placeholder: {ARGS}\n"
        "Agent: __AGENT__\n"
        "See skills/internal/study-code/SKILL.md and scripts/run.sh\n"
    )


def _dsh_beta():
    return (
        "---\n"
        'description: "Beta description"\n'
        "---\n"
        "\n"
        "Beta args: $ARGUMENTS\n"
        "Agent: __AGENT__\n"
    )


def _frontmatter(text: str):
    lines = text.splitlines()
    assert lines and lines[0] == "---", "missing frontmatter opening"
    end = lines.index("---", 1)
    return lines[1:end], lines[end + 1 :]


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


# ---------------------------------------------------------------------------
# C-02 / C-05: config, profile and mapping surfaces
# ---------------------------------------------------------------------------


def test_deepseek_harness_config_profile_and_mapping_fields():
    assert sc.AGENT_CONFIG[DSH_KEY] == {
        "name": "DeepSeek Harness",
        "folder": ".dsh/",
        "install_url": "https://www.deepseek.com/en/harness/",
        "requires_cli": False,
    }
    assert DSH_KEY in sc._OFFICIAL_ASSISTANT_KEYS
    assert sc._ASSISTANT_TIERS[DSH_KEY] == "tier2"
    assert sc._ASSISTANT_COMMAND_DIRS[DSH_KEY] == ".dsh/skills"
    assert sc._ASSISTANT_EXTENSIONS[DSH_KEY] == "SKILL.md"
    assert sc._ASSISTANT_ARG_FORMATS[DSH_KEY] is None
    assert sc._INSTRUCTIONS_FILE_MAP[DSH_KEY] == "AGENTS.md"
    assert DSH_KEY not in sc._IGNORE_FILE_MAP
    assert DSH_KEY not in sc._SKILLS_SYMLINK_ASSISTANTS
    assert sc._AGENT_METADATA_MAPPING[DSH_KEY]["mode"] == "annotated"
    assert sc._AGENT_METADATA_MAPPING[DSH_KEY].get("provenance")
    assert "未发现" in sc._AGENT_METADATA_MAPPING[DSH_KEY].get("note", "")

    profile = sc.get_assistant_profile(DSH_KEY)
    assert profile["name"] == "DeepSeek Harness"
    assert profile["folder"] == ".dsh/"
    assert profile["install_url"] == "https://www.deepseek.com/en/harness/"
    assert profile["requires_cli"] is False
    assert profile["tier"] == "tier2"
    assert profile["command_directory"] == ".dsh/skills"
    assert profile["command_format"] == "SKILL.md"
    assert profile["arg_format"] is None
    assert profile["skills_symlink"] is False
    assert profile["officially_supported"] is True


def test_deepseek_harness_init_skips_cli_check_and_creates_skill_bundles(
    tmp_path: Path, monkeypatch
):
    _resource_with_commands(
        tmp_path, monkeypatch, {"alpha": _dsh_alpha(), "beta": _dsh_beta()}
    )
    called = []

    def fake_check_tool(tool, tracker=None):
        called.append(tool)
        return True

    monkeypatch.setattr(sc, "check_tool", fake_check_tool)
    project = tmp_path / "dsh-proj"
    result = _invoke(["init", str(project), "--ai", DSH_KEY, "--no-git"])
    combined = _combined(result)
    assert result.exit_code == 0, combined
    assert DSH_KEY not in called, "requires_cli=False must skip the CLI existence check"

    assert (project / ".dsh").is_dir()
    assert (project / ".dsh" / "skills").is_dir()
    assert not (project / ".dsh" / "skills").is_symlink()
    assert not (project / ".dsh" / "commands").exists()
    assert not (project / ".dshignore").exists()
    assert (project / ".specify" / "skills").is_dir()
    assert not (project / ".dsh" / "skills").is_symlink()
    assert (project / dsh_skill_bundle_rel("alpha")).is_file()


def test_dsh_bundle_exact_transform_and_idempotence(tmp_path: Path, monkeypatch):
    resource = _resource_with_commands(
        tmp_path, monkeypatch, {"alpha": _dsh_alpha(), "beta": _dsh_beta()}
    )
    project = tmp_path / "dsh-proj"
    sc.copy_local_templates(project, DSH_KEY, "sh")

    alpha_path = project / dsh_skill_bundle_rel("alpha")
    assert alpha_path.is_file(), f"missing {alpha_path}"
    alpha = alpha_path.read_text(encoding="utf-8")
    fm_lines, body_lines = _frontmatter(alpha)
    keys = [line.split(":", 1)[0].strip() for line in fm_lines if line.strip()]
    assert keys == ["name", "description", "user-invocable"], keys
    fm = dict(
        (line.split(":", 1)[0].strip(), _unquote(line.split(":", 1)[1]))
        for line in fm_lines
        if line.strip()
    )
    assert fm["name"] == "speckit-alpha"
    assert fm["description"] == "Alpha short description"
    assert fm["user-invocable"] == "true"
    for forbidden in (
        "disable-model-invocation",
        "classification",
        "skill_id",
        "handoffs",
        "scripts",
        "agent_scripts",
    ):
        assert all(not line.strip().startswith(forbidden) for line in fm_lines)

    assert body_lines[0].startswith(MARKER_PREFIX.format(stem="alpha"))
    assert body_lines[0].endswith("-->")
    assert "[classification=external]" in body_lines[0]
    assert body_lines[1] == INPUT_CONVENTION_LINE
    body = "\n".join(body_lines[2:])
    assert "Args literal: $ARGUMENTS" in body
    assert "Brace placeholder: $ARGUMENTS" not in body
    assert "Brace placeholder: \n" in body or "Brace placeholder: \r\n" in body or re.search(
        r"Brace placeholder:[ \t]*$", body, re.MULTILINE
    )
    assert "Agent: deepseek-harness" in body
    assert "__AGENT__" not in body
    assert (
        "See .specify/skills/internal/study-code/SKILL.md and .specify/scripts/run.sh"
        in body
    )

    beta_path = project / dsh_skill_bundle_rel("beta")
    beta = beta_path.read_text(encoding="utf-8")
    beta_fm_lines, beta_body = _frontmatter(beta)
    beta_fm = dict(
        (line.split(":", 1)[0].strip(), _unquote(line.split(":", 1)[1]))
        for line in beta_fm_lines
        if line.strip()
    )
    assert beta_fm["name"] == "speckit-beta"
    assert beta_fm["description"] == "Beta description"
    assert beta_fm["user-invocable"] == "true"
    assert beta_body[0].startswith(MARKER_PREFIX.format(stem="beta"))
    assert beta_body[1] == INPUT_CONVENTION_LINE
    beta_body_text = "\n".join(beta_body[2:])
    assert "Beta args: $ARGUMENTS" in beta_body_text
    assert "Agent: deepseek-harness" in beta_body_text

    assert not (project / ".dsh" / "commands").exists()
    assert not (project / ".dshignore").exists()
    assert not (project / ".dsh" / "skills").is_symlink()

    before = {
        path.relative_to(project).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted((project / ".dsh" / "skills").rglob("SKILL.md"))
    }
    sc.copy_local_templates(project, DSH_KEY, "sh", is_current_dir=True)
    after = {
        path.relative_to(project).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted((project / ".dsh" / "skills").rglob("SKILL.md"))
    }
    assert after == before, "repeated generation / init must be byte-identical"

    coverage = sc.compute_command_coverage(project, DSH_KEY)
    canonical = sc.get_canonical_command_stems()
    assert set(canonical) == {"constitution", "feature", "requirements", "plan", "tasks", "implement", "alpha", "beta"}
    assert coverage["missing"] == []
    assert coverage["coverage_pct"] == 100.0
    assert coverage["generated"] == sorted(canonical)
    assert sc.get_assistant_generated_commands(project, DSH_KEY) == sorted(canonical)


def test_dsh_real_repo_templates_produce_all_33_bundles(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(sc, "get_resource_path", lambda: ROOT)
    stems = sorted(path.stem for path in (ROOT / "templates" / "commands").glob("*.md"))
    assert len(stems) == 33, f"expected 33 command templates, got {len(stems)}"

    project = tmp_path / "dsh-real"
    sc.copy_local_templates(project, DSH_KEY, "sh")

    skills_root = project / ".dsh" / "skills"
    assert skills_root.is_dir() and not skills_root.is_symlink()
    bundle_dirs = sorted(
        path.name for path in skills_root.iterdir() if path.is_dir()
    )
    assert bundle_dirs == [f"speckit-{stem}" for stem in stems]
    for stem in stems:
        bundle = skills_root / f"speckit-{stem}" / "SKILL.md"
        assert bundle.is_file(), f"missing SKILL.md for {stem}"
        text = bundle.read_text(encoding="utf-8")
        fm_lines, body_lines = _frontmatter(text)
        fm_keys = [line.split(":", 1)[0].strip() for line in fm_lines if line.strip()]
        assert fm_keys == ["name", "description", "user-invocable"], stem
        assert fm_lines[0].strip() == f"name: speckit-{stem}"
        assert fm_lines[2].strip() == "user-invocable: true"
        assert body_lines[0].startswith(MARKER_PREFIX.format(stem=stem))
        assert body_lines[1] == INPUT_CONVENTION_LINE
        assert f"<!-- {MARKER_PREFIX.format(stem=stem)}" in text or body_lines[0].startswith("<!--")

    plan_template = (ROOT / "templates" / "commands" / "plan.md").read_text(encoding="utf-8")
    match = re.search(
        r"^short-description:\s*[\"']?([^\"'\n]+)[\"']?\s*$",
        plan_template,
        re.MULTILINE,
    )
    assert match, "plan template has no short-description"
    expected_description = match.group(1).strip()
    plan_skill = (skills_root / "speckit-plan" / "SKILL.md").read_text(encoding="utf-8")
    fm_lines, _ = _frontmatter(plan_skill)
    desc_line = next(line for line in fm_lines if line.strip().startswith("description:"))
    assert _unquote(desc_line.split(":", 1)[1]) == expected_description

    assert not (project / ".dsh" / "commands").exists()
    assert not (project / ".dshignore").exists()
    assert not skills_root.is_symlink()
    coverage = sc.compute_command_coverage(project, DSH_KEY)
    assert coverage["coverage_pct"] == 100.0
    assert coverage["missing"] == []


@pytest.mark.parametrize(
    "filename,content",
    [
        ("Bad_Stem", '---\ndescription: "Bad stem"\n---\nBody\n'),
        ("bad.stem", '---\ndescription: "Dot stem"\n---\nBody\n'),
    ],
)
def test_dsh_illegal_stem_fails_without_normalization(
    tmp_path: Path, monkeypatch, filename: str, content: str
):
    _resource_with_commands(tmp_path, monkeypatch, {filename: content})
    project = tmp_path / "dsh-bad"
    with pytest.raises(Exception) as excinfo:
        sc.copy_local_templates(project, DSH_KEY, "sh")
    message = str(excinfo.value)
    assert filename in message or "stem" in message.lower()


def test_dsh_missing_description_fails_without_synthesizing_default(
    tmp_path: Path, monkeypatch
):
    _resource_with_commands(
        tmp_path,
        monkeypatch,
        {"nodesc": "---\nclassification: external\n---\n\nBody without description.\n"},
    )
    project = tmp_path / "dsh-nodesc"
    with pytest.raises(Exception) as excinfo:
        sc.copy_local_templates(project, DSH_KEY, "sh")
    message = str(excinfo.value).lower()
    assert "description" in message or "nodesc" in message


def test_dsh_short_description_only_template_renders(tmp_path: Path, monkeypatch):
    _resource_with_commands(
        tmp_path,
        monkeypatch,
        {
            "shortonly": (
                "---\n"
                'short-description: "Short only description"\n'
                "---\n"
                "\n"
                "Short-only body for {ARGS}\n"
            )
        },
    )
    project = tmp_path / "dsh-short-only"
    sc.copy_local_templates(project, DSH_KEY, "sh")

    bundle = project / dsh_skill_bundle_rel("shortonly")
    assert bundle.is_file(), f"missing {bundle}"
    fm_lines, body_lines = _frontmatter(bundle.read_text(encoding="utf-8"))
    keys = [line.split(":", 1)[0].strip() for line in fm_lines if line.strip()]
    assert keys == ["name", "description", "user-invocable"], keys
    fm = dict(
        (line.split(":", 1)[0].strip(), _unquote(line.split(":", 1)[1]))
        for line in fm_lines
        if line.strip()
    )
    assert fm["name"] == "speckit-shortonly"
    assert fm["description"] == "Short only description"
    assert fm["user-invocable"] == "true"
    assert body_lines[0].startswith(MARKER_PREFIX.format(stem="shortonly"))
    assert body_lines[1] == INPUT_CONVENTION_LINE
    assert "Short-only body for " in "\n".join(body_lines[2:])


def test_dsh_render_agents_rejected_annotated_zero_write(tmp_path: Path):
    project = tmp_path / "proj"
    (project / ".specify").mkdir(parents=True)
    before = sorted(p.relative_to(project).as_posix() for p in project.rglob("*"))
    result = _invoke(["render-agents", "--ai", DSH_KEY], cwd=project)
    combined = _combined(result)
    assert result.exit_code == 2, combined
    assert DSH_KEY in combined
    assert "annotated" in combined.lower() or "non-render" in combined.lower()
    assert OFFICIAL_LIST_LITERAL in combined
    assert "qodercli" in combined and "qoder-ide" in combined
    after = sorted(p.relative_to(project).as_posix() for p in project.rglob("*"))
    assert after == before
    assert not (project / ".qoder" / "agents").exists()
    assert not (project / ".specify" / "agents" / ".render-manifest.json").exists()


def test_dsh_docs_record_sources_assumptions_and_prototype_exclusion():
    page = ROOT / "docs" / "reference" / "cli" / "deepseek-harness.md"
    assert page.is_file(), "missing docs/reference/cli/deepseek-harness.md"
    text = page.read_text(encoding="utf-8")
    lowered = text.lower()
    for token in (
        DSH_KEY,
        "DeepSeek Harness",
        ".dsh/skills",
        "SKILL.md",
        "https://www.deepseek.com/en/harness/",
        "2026-12-24",
        "Assumption",
        "$ARGUMENTS",
        "AGENTS.md",
        "Preview",
    ):
        assert token in text, f"deepseek-harness.md lacks {token!r}"
    assert (
        "not documented" in lowered
        or "no runtime substitution" in lowered
        or "未文档化" in text
    ), "DSH docs must state $ARGUMENTS substitution is undocumented"
    assert "dsh-superagent-prototype" not in text, "research prototype cited as authority"
    assert "/storage/project/" not in text, "local prototype path leaked into docs"
    assert text.count("```") % 2 == 0, "unbalanced code fence"
