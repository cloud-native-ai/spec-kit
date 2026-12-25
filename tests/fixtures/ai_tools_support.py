"""Reusable fixtures for AI Tools Support feature (Feature 022; rebalanced by 138).

Provides minimal workspace builders, resource path factories, DeepSeek Harness /
Qoder / legacy-candidate helper builders, and shared assertions across contract,
integration, and unit tests.
"""

import hashlib
import json
import os
from pathlib import Path
from typing import Dict, Iterable, List, Optional

import pytest

_OFFICIAL_ASSISTANTS = [
    "codex",
    "qodercli",
    "deepseek-harness",
    "hermes",
    "qoder",
    "qoder-ide",
]

RETIRED_CLAUDEIGNORE_SHA256 = (
    "a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8"
)
RETIRED_CLAUDEIGNORE_CONTENT = (
    "# Claude Code ignore defaults for Spec Kit projects\n"
    "# Keep this file focused on high-noise, generated, local, or sensitive paths.\n"
    "\n"
    "# Dependencies and build output\n"
    "node_modules/\n"
    "build/\n"
    "dist/\n"
    "coverage/\n"
    "\n"
    "# Python cache and environments\n"
    "__pycache__/\n"
    "*.pyc\n"
    ".venv/\n"
    "venv/\n"
    "\n"
    "# Logs and temporary files\n"
    "*.log\n"
    "*.tmp\n"
    "*.swp\n"
    "*.swo\n"
    "\n"
    "# Local environment and secrets\n"
    ".env\n"
    ".env.*\n"
    "*.pem\n"
    "*.key\n"
    "secrets/\n"
    "\n"
    "# VCS and editor noise\n"
    ".git/\n"
    ".vscode/\n"
    ".idea/\n"
    "\n"
    "# Keep required Spec Kit workflow artifacts visible\n"
    "!.specify/instructions.md\n"
    "!.specify/coaching/\n"
    "!.specify/evidence/\n"
    "!.specify/exec-quant/\n"
    "!.specify/feedback/\n"
    "!.specify/housekeeping/\n"
    "!.specify/knowledge/\n"
    "!.specify/migrate/\n"
    "!.specify/renumber/\n"
    "!.specify/retention/\n"
    "!.specify/sanitize/\n"
    "!.specify/session/\n"
    "!.specify/todo/\n"
    "!.specify/tools/\n"
    "!.specify/trigger/\n"
    "!.specify/specs/\n"
    "!.claude/commands/\n"
)

LEGACY_COMMAND_SPECS = {
    "claude": (".claude/commands", "speckit.{stem}.md"),
    "copilot": (".github/prompts", "speckit.{stem}.prompt.md"),
    "opencode": (".opencode/command", "speckit.{stem}.md"),
}

LEGACY_COMPAT_SYMLINKS = {
    "CLAUDE.md": ".specify/instructions.md",
    ".claude/project_rules.md": ".specify/instructions.md",
    ".github/copilot-instructions.md": ".specify/instructions.md",
    ".opencode/instructions.md": ".specify/instructions.md",
    ".github/skills": ".specify/skills",
    ".claude/skills": ".specify/skills",
    ".opencode/skills": ".specify/skills",
}

RENDER_MANIFEST_REL = ".specify/agents/.render-manifest.json"

RETIRED_CLAUDEIGNORE_LEGACY_SHA256 = (
    "b3f7e23d845c38f47a4fc92b62ce5393a7f86e72b85048e624c096ac608cdb55"
)
RETIRED_CLAUDEIGNORE_LEGACY_CONTENT = (
    "# Claude Code ignore defaults for Spec Kit projects\n"
    "# Keep this file focused on high-noise, generated, local, or sensitive paths.\n"
    "\n"
    "# Dependencies and build output\n"
    "node_modules/\n"
    "build/\n"
    "dist/\n"
    "coverage/\n"
    "\n"
    "# Python cache and environments\n"
    "__pycache__/\n"
    "*.pyc\n"
    ".venv/\n"
    "venv/\n"
    "\n"
    "# Logs and temporary files\n"
    "*.log\n"
    "*.tmp\n"
    "*.swp\n"
    "*.swo\n"
    "\n"
    "# Local environment and secrets\n"
    ".env\n"
    ".env.*\n"
    "*.pem\n"
    "*.key\n"
    "secrets/\n"
    "\n"
    "# VCS and editor noise\n"
    ".git/\n"
    ".vscode/\n"
    ".idea/\n"
    "\n"
    "# Keep required Spec Kit workflow artifacts visible\n"
    "!.specify/instructions.md\n"
    "!.specify/memory/\n"
    "!.specify/specs/\n"
    "!.claude/commands/\n"
)

RETIRED_COPILOTIGNORE_EARLY_SHA256 = (
    "c6e084bf6a2e5959e86ccfd53adee5ad0376e2480743f5130ea3163247295590"
)
RETIRED_COPILOTIGNORE_EARLY_CONTENT = (
    "# Python\n"
    "__pycache__/\n"
    "*.py[cod]\n"
    "*$py.class\n"
    "*.so\n"
    ".Python\n"
    "build/\n"
    "develop-eggs/\n"
    "dist/\n"
    "downloads/\n"
    "eggs/\n"
    ".eggs/\n"
    "lib/\n"
    "lib64/\n"
    "parts/\n"
    "sdist/\n"
    "var/\n"
    "wheels/\n"
    "*.egg-info/\n"
    ".installed.cfg\n"
    "*.egg\n"
    "\n"
    "# Virtual environments\n"
    "venv/\n"
    "ENV/\n"
    "env/\n"
    ".venv\n"
    "\n"
    "# IDE\n"
    ".vscode/\n"
    ".idea/\n"
    "*.swp\n"
    "*.swo\n"
    ".DS_Store\n"
    "\n"
    "# Project specific\n"
    "*.log\n"
    ".env\n"
    ".env.local\n"
    "*.lock\n"
    "\n"
    "# Spec Kit-specific files\n"
    ".genreleases/\n"
    "*.zip\n"
    "sdd-*/\n"
    "# Additional patterns for Copilot indexing exclusion\n"
    ".clinerules/\n"
    ".github/\n"
    ".lingma/\n"
    ".trae/\n"
    ".qoder/\n"
)
RETIRED_COPILOTIGNORE_SHA256 = (
    "d8649c3f2027ba42c66152d1a8b673db018c1e79971be72952274cf518ff8c04"
)
RETIRED_COPILOTIGNORE_CONTENT = (
    RETIRED_COPILOTIGNORE_EARLY_CONTENT + "media/\n"
)

FRAMEWORK_AGENT_TEMPLATE_SLUGS = (
    "knowledge-manager",
    "module-designer",
    "qa-engineer",
    "reporter",
    "requirements-analyst",
    "sdd-analysis-worker",
    "sdd-checklist-worker",
    "sdd-clarify-analyzer",
    "sdd-debt-fixer",
    "sdd-debt-governor",
    "sdd-executor",
    "sdd-implement-coordinator",
    "sdd-implement-executor",
    "sdd-observer",
    "sdd-plan-coordinator",
    "sdd-plan-executor",
    "sdd-requirement-analyzer",
    "sdd-review-coordinator",
    "sdd-review-executor",
    "sdd-stage-integrator",
    "sdd-stage-verifier",
    "sdd-task-coordinator",
    "sdd-task-executor",
    "skill-verifier",
    "structure-adjuster",
    "system-designer",
    "test-engineer",
    "ux-analyst",
)

LEGACY_AGENT_DIR_LAYOUTS = (
    (".claude/agents/", ".md"),
    (".github/agents/", ".agent.md"),
    (".opencode/agents/", ".md"),
)

DEFAULT_INSTRUCTIONS_CONTENT = "# Instructions\n"

_FIXTURE_SURFACE_PATHS = (
    "templates/commands/constitution.md",
    "templates/commands/feature.md",
    "templates/commands/requirements.md",
    "templates/commands/plan.md",
    "templates/commands/tasks.md",
    "templates/commands/implement.md",
    "templates/instructions-template.md",
    "templates/vscode-settings.json",
    "templates/codexignore-template",
    "templates/execution-config-defaults.yaml",
    "seed/constitution.md",
    "seed/features.md",
    "seed/session/.gitkeep",
    "seed/knowledge/.gitkeep",
    "scripts/bash/common.sh",
    "skills/internal/study-code/SKILL.md",
    "shared/workflow/user-input-protocol.md",
)


def official_assistants() -> List[str]:
    """Return the list of officially supported assistant keys."""
    return list(_OFFICIAL_ASSISTANTS)


def assert_all_official_assistants_present(found: List[str], context: str = "") -> None:
    """Assert that all official assistants are present in a collection."""
    missing = set(_OFFICIAL_ASSISTANTS) - set(found)
    assert not missing, (
        f"Missing official assistants {sorted(missing)} in {context}: found {sorted(found)}"
    )


def assert_fixture_surface_exists(project: Path, rel_paths: Iterable[str]) -> None:
    """Assert every declared fixture surface path exists under `project`."""
    missing = [rel for rel in rel_paths if not (project / rel).exists()]
    assert not missing, f"fixture surface(s) missing under {project}: {missing}"


def dsh_skill_bundle_rel(stem: str) -> str:
    return f".dsh/skills/speckit-{stem}/SKILL.md"


def qoder_shared_agent_rel(slug: str) -> str:
    return f".qoder/agents/{slug}.agent.md"


def write_deepseek_skill_bundle(
    project: Path,
    stem: str,
    body: str = "# body\n",
    description: str = "fixture skill",
    name: Optional[str] = None,
    user_invocable: bool = True,
    extra_frontmatter: str = "",
) -> Path:
    """Write a `.dsh/skills/speckit-<stem>/SKILL.md` fixture bundle."""
    rel = dsh_skill_bundle_rel(stem)
    path = project / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    bundle_name = name if name is not None else f"speckit-{stem}"
    invocable = "true" if user_invocable else "false"
    path.write_text(
        f"---\nname: {bundle_name}\ndescription: {description}\n"
        f"user-invocable: {invocable}\n{extra_frontmatter}---\n{body}",
        encoding="utf-8",
    )
    assert_fixture_surface_exists(project, [rel])
    return path


def write_qoder_shared_agent(
    project: Path, slug: str, content: Optional[str] = None
) -> Path:
    """Write a shared `.qoder/agents/{slug}.agent.md` fixture file."""
    rel = qoder_shared_agent_rel(slug)
    path = project / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    if content is None:
        content = (
            f"---\nname: {slug.title()}\ndescription: Shared {slug} agent.\n---\n"
            f"Body of {slug}.\n"
        )
    path.write_text(content, encoding="utf-8")
    assert_fixture_surface_exists(project, [rel])
    return path


def legacy_command_rel(removed_key: str, stem: str) -> str:
    base, pattern = LEGACY_COMMAND_SPECS[removed_key]
    return f"{base}/{pattern.format(stem=stem)}"


def write_legacy_command(
    project: Path,
    removed_key: str,
    stem: str,
    content: str = "# legacy generated command\n",
) -> Path:
    """Write one `removed-command` candidate path for a removed key."""
    rel = legacy_command_rel(removed_key, stem)
    path = project / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    assert_fixture_surface_exists(project, [rel])
    return path


def write_legacy_compat_symlink(
    project: Path, link_rel: str, target_rel: Optional[str] = None
) -> Path:
    """Create one `removed-compat-symlink` candidate with a relative target."""
    if target_rel is None:
        target_rel = LEGACY_COMPAT_SYMLINKS[link_rel]
    link = project / link_rel
    link.parent.mkdir(parents=True, exist_ok=True)
    if link.is_symlink() or link.exists():
        link.unlink()
    relative = os.path.relpath(project / target_rel, start=link.parent)
    link.symlink_to(relative, target_is_directory=target_rel.endswith("skills"))
    return link


def legacy_claudeignore_rel() -> str:
    return ".claudeignore"


def write_legacy_claudeignore(
    project: Path, content: Optional[str] = None
) -> Path:
    """Write `.claudeignore`; default content matches the retired template digest."""
    rel = legacy_claudeignore_rel()
    path = project / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        RETIRED_CLAUDEIGNORE_CONTENT if content is None else content,
        encoding="utf-8",
    )
    assert_fixture_surface_exists(project, [rel])
    return path


def render_manifest_path(project: Path) -> Path:
    return project / RENDER_MANIFEST_REL


def add_render_manifest_entry(
    project: Path,
    rel_path: str,
    sha256: str,
    source: str = "legacy fixture",
    tool: str = "legacy",
) -> Path:
    manifest_path = render_manifest_path(project)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    else:
        manifest = {"version": 1, "tool": tool, "rendered_at": "", "entries": {}}
    manifest.setdefault("entries", {})[rel_path] = {
        "source": source,
        "sha256": sha256,
    }
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return manifest_path


def write_legacy_rendered_agent(
    project: Path,
    rel_path: str,
    content: str = "# legacy rendered agent\n",
    manifest_hash: Optional[str] = None,
    register: bool = True,
) -> Path:
    """Write one `removed-rendered-agent` candidate and (by default) its manifest entry."""
    path = project / rel_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    if register:
        digest = (
            manifest_hash
            if manifest_hash is not None
            else hashlib.sha256(path.read_bytes()).hexdigest()
        )
        add_render_manifest_entry(project, rel_path, digest)
    assert_fixture_surface_exists(project, [rel_path])
    return path


def write_file(project: Path, rel_path: str, content: str = "") -> Path:
    path = project / rel_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def write_directory(project: Path, rel_path: str) -> Path:
    path = project / rel_path
    path.mkdir(parents=True, exist_ok=True)
    return path


def write_symlink(project: Path, rel_path: str, link_text: str) -> Path:
    link = project / rel_path
    link.parent.mkdir(parents=True, exist_ok=True)
    if link.is_symlink() or link.exists():
        if link.is_dir() and not link.is_symlink():
            raise IsADirectoryError(f"cannot replace directory with symlink: {link}")
        link.unlink()
    link.symlink_to(link_text)
    return link


def write_workspace_symlink(
    project: Path,
    rel_path: str,
    target_rel: str,
    *,
    absolute: bool = False,
) -> Path:
    target = project / target_rel
    if absolute:
        link_text = (
            os.path.normpath(str(target))
            if os.path.isabs(target_rel)
            else os.path.abspath(str(target))
        )
    else:
        link_text = os.path.relpath(str(target), start=str((project / rel_path).parent))
    return write_symlink(project, rel_path, link_text)


def write_fifo(path: Path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink() or path.exists():
        path.unlink()
    os.mkfifo(path)
    return path


def write_copilotignore(
    project: Path, content: Optional[str] = None
) -> Path:
    rel = ".copilotignore"
    path = project / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        RETIRED_COPILOTIGNORE_CONTENT if content is None else content,
        encoding="utf-8",
    )
    assert_fixture_surface_exists(project, [rel])
    return path


def agent_dir_layout(dir_rel: str):
    directory = dir_rel if dir_rel.endswith("/") else dir_rel + "/"
    for layout_dir, suffix in LEGACY_AGENT_DIR_LAYOUTS:
        if layout_dir == directory:
            return layout_dir, suffix
    raise KeyError(f"unknown removed-product agent directory: {dir_rel!r}")


def agent_render_rel(dir_rel: str, slug: str) -> str:
    directory, suffix = agent_dir_layout(dir_rel)
    return f"{directory}{slug}{suffix}"


def write_agent_directory(project: Path, dir_rel: str) -> Path:
    directory, _suffix = agent_dir_layout(dir_rel)
    return write_directory(project, directory)


def write_agent_render(
    project: Path,
    dir_rel: str,
    filename: str,
    content: str = "# rendered agent\n",
) -> Path:
    directory, _suffix = agent_dir_layout(dir_rel)
    return write_file(project, f"{directory}{filename}", content)


def write_unregistered_agent_render(
    project: Path,
    dir_rel: str,
    slug: str = "reporter",
    content: str = "# unregistered framework render\n",
) -> Path:
    return write_file(project, agent_render_rel(dir_rel, slug), content)


def write_agent_dir_symlink(
    project: Path,
    dir_rel: str,
    target_rel: str,
    *,
    absolute: bool = False,
) -> Path:
    directory, _suffix = agent_dir_layout(dir_rel)
    rel_path = directory.rstrip("/")
    return write_workspace_symlink(
        project, rel_path, target_rel, absolute=absolute
    )


def write_ancestor_symlink(
    project: Path,
    product_root: str,
    target_rel: str,
    *,
    absolute: bool = False,
) -> Path:
    return write_workspace_symlink(
        project, product_root, target_rel, absolute=absolute
    )


def write_agent_child_symlink(
    project: Path,
    dir_rel: str,
    filename: str,
    target_rel: str,
    *,
    absolute: bool = False,
) -> Path:
    directory, _suffix = agent_dir_layout(dir_rel)
    return write_workspace_symlink(
        project, f"{directory}{filename}", target_rel, absolute=absolute
    )


def write_missing_prefix_stale_manifest_entry(
    project: Path,
    dir_rel: str,
    filename: str,
    sha256: str = "1" * 64,
) -> Path:
    directory, _suffix = agent_dir_layout(dir_rel)
    return add_render_manifest_entry(project, f"{directory}{filename}", sha256)


def write_real_dir_stale_manifest_entry(
    project: Path,
    dir_rel: str,
    filename: str,
    sha256: str = "1" * 64,
) -> Path:
    write_agent_directory(project, dir_rel)
    directory, _suffix = agent_dir_layout(dir_rel)
    return add_render_manifest_entry(project, f"{directory}{filename}", sha256)


def write_dirlink_prefix_stale_manifest_entry(
    project: Path,
    dir_rel: str,
    target_rel: str,
    filename: str,
    sha256: str = "1" * 64,
    *,
    absolute: bool = False,
) -> Path:
    write_agent_dir_symlink(project, dir_rel, target_rel, absolute=absolute)
    directory, _suffix = agent_dir_layout(dir_rel)
    return add_render_manifest_entry(project, f"{directory}{filename}", sha256)


def write_specify_instructions(
    project: Path, content: str = DEFAULT_INSTRUCTIONS_CONTENT
) -> Path:
    return write_file(project, ".specify/instructions.md", content)


def write_plain_instruction_alias(
    project: Path,
    rel_path: str,
    content: str = DEFAULT_INSTRUCTIONS_CONTENT,
) -> Path:
    return write_file(project, rel_path, content)


def make_resource_with_skills(
    root: Path,
    assistants: Optional[List[str]] = None,
    include_claudeignore_template: bool = False,
) -> Path:
    """Create a minimal resource root with templates, memory, scripts, and skills.

    `include_claudeignore_template=True` keeps the legacy parameterisation needed
    by `.claudeignore` digest fixtures; new fixtures do not create the retired
    `templates/claudeignore-template` eagerly.
    """
    if assistants is None:
        assistants = _OFFICIAL_ASSISTANTS

    # templates/commands/*.md
    commands_dir = root / "templates" / "commands"
    commands_dir.mkdir(parents=True, exist_ok=True)
    for cmd in [
        "constitution",
        "feature",
        "requirements",
        "plan",
        "tasks",
        "implement",
    ]:
        (commands_dir / f"{cmd}.md").write_text(
            f'---\ndescription: "{cmd} command"\nsh: |\n  echo {cmd}\n---\n\n'
            f"# {cmd}\n\nScript: {{SCRIPT}}\n\nAgent: __AGENT__\n",
            encoding="utf-8",
        )

    # templates/instructions-template.md
    (root / "templates" / "instructions-template.md").parent.mkdir(
        parents=True, exist_ok=True
    )
    (root / "templates" / "instructions-template.md").write_text(
        "# Instructions\n\nSupported agents: codex, qodercli, deepseek-harness, "
        "hermes, qoder, qoder-ide\n",
        encoding="utf-8",
    )

    # templates/vscode-settings.json
    (root / "templates" / "vscode-settings.json").write_text("{}\n", encoding="utf-8")

    # Legacy parameterisation only: the retired claudeignore template is opt-in.
    if include_claudeignore_template:
        (root / "templates" / "claudeignore-template").write_text(
            RETIRED_CLAUDEIGNORE_CONTENT, encoding="utf-8"
        )

    # templates/codexignore-template
    (root / "templates" / "codexignore-template").write_text(
        "node_modules/\n", encoding="utf-8"
    )

    # templates/execution-config-defaults.yaml (Feature 061 init seeding)
    (root / "templates" / "execution-config-defaults.yaml").write_text(
        "cli: qodercli\nmodel: fixture-model\n", encoding="utf-8"
    )

    # seed (the packaged seed namespace; Feature 105 C-7)
    seed_dir = root / "seed"
    seed_dir.mkdir(parents=True, exist_ok=True)
    (seed_dir / "constitution.md").write_text(
        "# Constitution\n\nSupported: Codex CLI, Qoder CLI, DeepSeek Harness, "
        "Hermes Agent, Qoder Desktop, Qoder IDE\n",
        encoding="utf-8",
    )
    (seed_dir / "features.md").write_text(
        "# Features\n\n| ID | Name | Status |\n", encoding="utf-8"
    )
    for tier in ("session", "knowledge"):
        (seed_dir / tier).mkdir(parents=True, exist_ok=True)
        (seed_dir / tier / ".gitkeep").touch()

    # scripts
    scripts_dir = root / "scripts" / "bash"
    scripts_dir.mkdir(parents=True, exist_ok=True)
    (scripts_dir / "common.sh").write_text("#!/usr/bin/env bash\necho ok\n")

    # skills (two-layer source layout; study-code is framework-internal,
    # so it installs nested at .specify/skills/external/study-code/ and
    # stays invisible to the client agent's flat discovery face)
    skills_internal = root / "skills" / "internal"
    skills_internal.mkdir(parents=True, exist_ok=True)
    (skills_internal / "study-code").mkdir(parents=True, exist_ok=True)
    (skills_internal / "study-code" / "SKILL.md").write_text(
        "# Project Deep Analysis Skill\n", encoding="utf-8"
    )

    # shared reference directory (installed to .specify/shared)
    shared_workflow = root / "shared" / "workflow"
    shared_workflow.mkdir(parents=True, exist_ok=True)
    (shared_workflow / "user-input-protocol.md").write_text(
        "# User Input Protocol\n", encoding="utf-8"
    )

    assert_fixture_surface_exists(root, _FIXTURE_SURFACE_PATHS)
    return root


@pytest.fixture
def ai_tools_resource_root(tmp_path: Path) -> Path:
    """Create a reusable test resource root for AI tools support tests."""
    return make_resource_with_skills(tmp_path / "resource")
