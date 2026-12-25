"""Contract guard: legacy asset cleanup, preserve/conflict report, migrate parity.

Feature 138 clauses C-34..C-38 and FR-005, extended by Feature 140 C-01/C-31:
seven enumerated legacy candidate kinds, closed preserve reasons, deterministic
ordering, assistant-key independence, init / migrate same-source, archive-first
migrate apply, empty-ancestor prune and non-candidate zero-touch.
"""

from __future__ import annotations

import hashlib
import inspect
import json
import os
from pathlib import Path

import pytest

import specify_cli as sc
from fixtures.ai_tools_support import (
    DEFAULT_INSTRUCTIONS_CONTENT,
    LEGACY_COMPAT_SYMLINKS,
    RETIRED_COPILOTIGNORE_CONTENT,
    add_render_manifest_entry,
    write_agent_child_symlink,
    write_agent_directory,
    write_copilotignore,
    write_dirlink_prefix_stale_manifest_entry,
    write_directory,
    write_file,
    write_legacy_claudeignore,
    write_legacy_command,
    write_legacy_compat_symlink,
    write_legacy_rendered_agent,
    write_missing_prefix_stale_manifest_entry,
    write_plain_instruction_alias,
    write_qoder_shared_agent,
    write_unregistered_agent_render,
)

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
LEGACY_KINDS = (
    "removed-command",
    "removed-compat-symlink",
    "removed-ignore-file",
    "removed-rendered-agent",
    "removed-legacy-agent-symlink",
    "removed-unregistered-agent-render",
    "removed-compat-alias-file",
)
PRESERVE_REASONS = (
    "digest-mismatch",
    "manifest-hash-mismatch",
    "symlink-target-mismatch",
    "wrong-type",
    "unregistered-agent-slug",
)
RETIRED_DIGEST = "a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8"
RETIRED_COPILOTIGNORE_DIGEST = (
    "d8649c3f2027ba42c66152d1a8b673db018c1e79971be72952274cf518ff8c04"
)


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------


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


def _preserver():
    fn = getattr(sc, "plan_obsolete_framework_asset_preservations", None)
    assert callable(fn), "plan_obsolete_framework_asset_preservations is missing"
    return fn


def _legacy_decisions(decisions):
    return [
        (entry["path"], entry["kind"])
        for entry in decisions
        if entry["kind"] in LEGACY_KINDS
    ]


def _seed_canonical(root: Path) -> None:
    (root / ".specify").mkdir(parents=True, exist_ok=True)
    (root / ".specify" / "instructions.md").write_text("# Instructions\n", encoding="utf-8")
    (root / ".specify" / "skills").mkdir(parents=True, exist_ok=True)


def _removal_fixture(root: Path):
    _seed_canonical(root)
    write_file(root, ".specify/agents/target.md", "# target\n")
    write_legacy_command(root, "claude", "requirements")
    write_legacy_command(root, "claude", "converge")
    write_legacy_command(root, "copilot", "plan")
    write_legacy_command(root, "opencode", "specify")
    write_legacy_claudeignore(root)
    write_copilotignore(root)
    for link_rel in LEGACY_COMPAT_SYMLINKS:
        if link_rel == ".claude/project_rules.md":
            continue
        write_legacy_compat_symlink(root, link_rel)
    write_plain_instruction_alias(
        root, ".claude/project_rules.md", DEFAULT_INSTRUCTIONS_CONTENT
    )
    write_legacy_rendered_agent(root, ".claude/agents/old-claude.md")
    write_legacy_rendered_agent(root, ".github/agents/old-gh.agent.md")
    write_legacy_rendered_agent(root, ".opencode/agents/old-oc.md")
    write_unregistered_agent_render(root, ".claude/agents", "reporter")
    write_agent_child_symlink(
        root, ".github/agents", "legacy-link.md", ".specify/agents/target.md"
    )

    # non-candidate user files / directories (must be zero-touch and unreported)
    (root / ".claude" / "settings.local.json").write_text("{}\n", encoding="utf-8")
    (root / ".claude" / "commands" / "my-custom.md").write_text(
        "# custom\n", encoding="utf-8"
    )
    (root / ".claude" / "commands" / "speckit.not-in-set.md").write_text(
        "# not a canonical or obsolete stem\n", encoding="utf-8"
    )
    (root / ".claude" / "custom-dir").mkdir(parents=True, exist_ok=True)
    (root / ".claude" / "custom-dir" / "keep.txt").write_text("keep\n", encoding="utf-8")
    (root / ".qoder" / "commands").mkdir(parents=True, exist_ok=True)
    (root / ".qoder" / "commands" / "speckit.plan.md").write_text(
        "# qoder command\n", encoding="utf-8"
    )
    write_qoder_shared_agent(root, "shared")
    (root / ".qoder" / "settings.local.json").write_text("{}\n", encoding="utf-8")

    expected = sorted(
        [
            (".claude/agents/old-claude.md", "removed-rendered-agent"),
            (".claude/agents/reporter.md", "removed-unregistered-agent-render"),
            (".claude/commands/speckit.converge.md", "removed-command"),
            (".claude/commands/speckit.requirements.md", "removed-command"),
            (".claude/project_rules.md", "removed-compat-alias-file"),
            (".claude/skills", "removed-compat-symlink"),
            (".claudeignore", "removed-ignore-file"),
            (".copilotignore", "removed-ignore-file"),
            ("CLAUDE.md", "removed-compat-symlink"),
            (".github/agents/legacy-link.md", "removed-legacy-agent-symlink"),
            (".github/agents/old-gh.agent.md", "removed-rendered-agent"),
            (".github/copilot-instructions.md", "removed-compat-symlink"),
            (".github/prompts/speckit.plan.prompt.md", "removed-command"),
            (".github/skills", "removed-compat-symlink"),
            (".opencode/agents/old-oc.md", "removed-rendered-agent"),
            (".opencode/command/speckit.specify.md", "removed-command"),
            (".opencode/instructions.md", "removed-compat-symlink"),
            (".opencode/skills", "removed-compat-symlink"),
        ]
    )
    return expected


def _preserved_fixture(root: Path):
    _seed_canonical(root)
    (root / "other.md").write_text("# other\n", encoding="utf-8")
    # digest-mismatch
    write_legacy_claudeignore(root, content="# user customized ignore\n")
    # manifest-hash-mismatch
    write_legacy_rendered_agent(
        root,
        ".claude/agents/edited.md",
        content="# hand edited\n",
        manifest_hash="0" * 64,
    )
    # unregistered-agent-slug: custom slug render is preserved
    write_unregistered_agent_render(root, ".claude/agents", "custom-agent")
    # symlink-target-mismatch
    write_legacy_compat_symlink(root, "CLAUDE.md", target_rel="other.md")
    # digest-mismatch: regular file at plain-file instruction alias path
    p = root / ".claude" / "project_rules.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("not a symlink\n", encoding="utf-8")
    # wrong-type: directory at compat symlink candidate path
    (root / ".github" / "skills").mkdir(parents=True, exist_ok=True)
    # wrong-type: symlink at removed-command candidate path
    cmd_link = root / ".opencode" / "command" / "speckit.plan.md"
    cmd_link.parent.mkdir(parents=True, exist_ok=True)
    cmd_link.symlink_to("../instructions.md")

    # stale manifest entry: real ".opencode/agents/" prefix, path no longer exists
    # -> silently cleaned on write (C-27 real-directory-prefix scope)
    write_agent_directory(root, ".opencode/agents")
    add_render_manifest_entry(root, ".opencode/agents/gone.md", "1" * 64)

    # non-candidate user assets / Qoder shared surface
    (root / ".claude" / "settings.local.json").write_text("{}\n", encoding="utf-8")
    (root / ".claude" / "commands").mkdir(parents=True, exist_ok=True)
    (root / ".claude" / "commands" / "my-custom.md").write_text(
        "# custom\n", encoding="utf-8"
    )
    (root / ".qoder" / "commands").mkdir(parents=True, exist_ok=True)
    (root / ".qoder" / "commands" / "speckit.plan.md").write_text(
        "# qoder command\n", encoding="utf-8"
    )
    write_qoder_shared_agent(root, "shared")

    expected = sorted(
        [
            (".claude/agents/custom-agent.md", "unregistered-agent-slug"),
            (".claude/agents/edited.md", "manifest-hash-mismatch"),
            (".claude/project_rules.md", "digest-mismatch"),
            (".claudeignore", "digest-mismatch"),
            (".github/skills", "wrong-type"),
            (".opencode/command/speckit.plan.md", "wrong-type"),
            ("CLAUDE.md", "symlink-target-mismatch"),
        ]
    )
    return expected


def _call_cleanup(root: Path, assistant: str):
    fn = sc.cleanup_obsolete_framework_assets
    params = inspect.signature(fn).parameters
    summary = sc.InitializationResultSummary()
    extra = {}
    for name in ("summary", "result_summary", "init_summary"):
        if name in params:
            extra[name] = summary
            break
    removed = fn(root, assistant, **extra)
    return removed, summary


def _reported_text(summary, capsys_out: str) -> str:
    parts = list(summary.preserved) + list(summary.attention_required) + [capsys_out]
    return "\n".join(str(part) for part in parts)


# ---------------------------------------------------------------------------
# C-34 / C-35 / C-36: pure decision functions
# ---------------------------------------------------------------------------


def test_seven_legacy_kinds_are_enumerated_sorted_and_key_independent(tmp_path: Path):
    root = tmp_path / "ws"
    expected = _removal_fixture(root)
    preserver = _preserver()

    for assistant in ("qodercli", "codex", "qoder-ide"):
        decisions = sc.plan_obsolete_framework_asset_removals(root, assistant)
        legacy = _legacy_decisions(decisions)
        assert legacy == expected, (assistant, legacy)
        assert legacy == sorted(legacy), "legacy removals must sort by (path, kind)"
        assert set(kind for _, kind in legacy) == set(LEGACY_KINDS)
        assert all("\\" not in entry["path"] for entry in decisions)

        preserved = preserver(root, assistant)
        assert preserved == []
        assert [p["path"] for p in decisions if p["kind"] == "removed-ignore-file"] == [
            ".claudeignore",
            ".copilotignore",
        ]

    assert (
        hashlib.sha256((root / ".claudeignore").read_bytes()).hexdigest()
        == RETIRED_DIGEST
    )
    assert (
        hashlib.sha256((root / ".copilotignore").read_bytes()).hexdigest()
        == RETIRED_COPILOTIGNORE_DIGEST
    )


def test_preserved_candidates_use_closed_reasons_and_sorted_shape(tmp_path: Path):
    root = tmp_path / "ws"
    expected = _preserved_fixture(root)
    preserver = _preserver()

    for assistant in ("qodercli", "codex"):
        decisions = sc.plan_obsolete_framework_asset_removals(root, assistant)
        assert _legacy_decisions(decisions) == []

        preserved = preserver(root, assistant)
        pairs = [(entry["path"], entry["reason"]) for entry in preserved]
        assert pairs == expected, pairs
        assert pairs == sorted(pairs), "preserved candidates must sort by (path, reason)"
        assert all(entry["reason"] in PRESERVE_REASONS for entry in preserved)

    pairs = {(p["path"], p["reason"]) for p in preserver(root, "codex")}
    user_paths = {
        ".claude/settings.local.json",
        ".claude/commands/my-custom.md",
        ".qoder/commands/speckit.plan.md",
        ".qoder/agents/shared.agent.md",
    }
    assert user_paths.isdisjoint({path for path, _ in pairs})


def test_plan_functions_are_pure_and_support_key_independence(tmp_path: Path):
    root = tmp_path / "ws"
    _removal_fixture(root)
    preserver = _preserver()
    before = _tree_state(root)

    first = sc.plan_obsolete_framework_asset_removals(root, "codex")
    second = sc.plan_obsolete_framework_asset_removals(root, "qodercli")
    _ = preserver(root, "codex")
    _ = preserver(root, "qodercli")

    assert _tree_state(root) == before
    assert _legacy_decisions(first) == _legacy_decisions(second)


# ---------------------------------------------------------------------------
# C-37: init cleanup semantics, manifest sync, idempotence, existing obsolete kinds
# ---------------------------------------------------------------------------


def test_cleanup_removes_seven_legacy_kinds_and_prunes_empty_ancestors(
    tmp_path: Path, capsys
):
    root = tmp_path / "ws"
    expected = _removal_fixture(root)
    decisions = sc.plan_obsolete_framework_asset_removals(root, "qodercli")

    capsys.readouterr()
    removed, _summary = _call_cleanup(root, "qodercli")
    out = capsys.readouterr()

    assert set(removed) == {d["path"] for d in decisions}
    for path, _kind in expected:
        assert not _exists_any(root / path), f"{path} was not removed"
    # Feature 140 supersedes the 138 FR-005 no-directory-deletion limit: empty
    # ancestors and empty product roots are pruned while only user-content
    # container directories stay.
    assert not _exists_any(root / ".claude/agents")
    assert (root / ".claude/commands").is_dir()
    assert (root / ".claude").is_dir()
    assert not _exists_any(root / ".github")
    assert not _exists_any(root / ".opencode")
    assert (root / ".specify/agents/target.md").is_file()
    # preserved / non-candidate content is zero-touch
    for keep in (
        ".claude/settings.local.json",
        ".claude/commands/my-custom.md",
        ".claude/commands/speckit.not-in-set.md",
        ".claude/custom-dir/keep.txt",
        ".qoder/commands/speckit.plan.md",
        ".qoder/agents/shared.agent.md",
        ".qoder/settings.local.json",
    ):
        assert (root / keep).exists(), f"non-candidate {keep} was deleted"
    assert "my-custom.md" not in out.out + out.err

    manifest_path = root / ".specify" / "agents" / ".render-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for removed_entry in (
        ".claude/agents/old-claude.md",
        ".github/agents/old-gh.agent.md",
        ".opencode/agents/old-oc.md",
    ):
        assert removed_entry not in manifest["entries"]

    second, _ = _call_cleanup(root, "qodercli")
    assert second == [], "second cleanup must find nothing left to remove"


def test_cleanup_reports_preserved_candidates_and_cleans_stale_manifest_entries(
    tmp_path: Path, capsys
):
    root = tmp_path / "ws"
    expected = _preserved_fixture(root)
    before = _tree_state(root)

    capsys.readouterr()
    removed, summary = _call_cleanup(root, "qodercli")
    out = capsys.readouterr()
    reported = _reported_text(summary, out.out + out.err)

    assert removed == []
    for path, _reason in expected:
        assert _exists_any(root / path), f"preserved candidate {path} was deleted"
    for path, reason in expected:
        assert path in reported, f"preserved path {path} not reported"
        assert reason in reported, f"preserved reason {reason} not reported"

    manifest_path = root / ".specify" / "agents" / ".render-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert ".opencode/agents/gone.md" not in manifest["entries"], (
        "stale manifest entry for a missing file must be cleaned silently"
    )
    assert ".claude/agents/edited.md" in manifest["entries"]

    # candidate paths outside the seven enumerated categories must not be reported
    for not_candidate in (
        ".claude/settings.local.json",
        ".claude/commands/my-custom.md",
        ".qoder/commands/speckit.plan.md",
        ".qoder/agents/shared.agent.md",
    ):
        assert not_candidate not in reported
        assert _exists_any(root / not_candidate)
    # non-candidate tree unchanged except the stale manifest entry removal
    after = _tree_state(root)
    for rel, value in before.items():
        if rel == ".specify/agents/.render-manifest.json":
            continue
        assert after.get(rel) == value, f"non-candidate change: {rel}"

    capsys.readouterr()
    removed_again, summary_again = _call_cleanup(root, "qodercli")
    out_again = capsys.readouterr()
    assert removed_again == []
    reported_again = _reported_text(summary_again, out_again.out + out_again.err)
    for path, reason in expected:
        assert path in reported_again and reason in reported_again


def test_existing_obsolete_kinds_keep_their_scope_and_semantics(tmp_path: Path):
    root = tmp_path / "ws"
    _seed_canonical(root)
    (root / ".specify" / "skills" / "sdd-workflow").mkdir(parents=True)
    (root / ".specify" / "skills" / "sdd-workflow" / "SKILL.md").write_text(
        "# old skill\n", encoding="utf-8"
    )
    (root / ".specify" / "skills" / "my-custom").mkdir(parents=True)
    (root / ".specify" / "skills" / "my-custom" / "SKILL.md").write_text(
        "# custom\n", encoding="utf-8"
    )
    (root / ".qoder" / "commands").mkdir(parents=True)
    (root / ".qoder" / "commands" / "speckit.specify.md").write_text(
        "# obsolete command\n", encoding="utf-8"
    )
    (root / ".qoder" / "commands" / "speckit.requirements.md").write_text(
        "# current command\n", encoding="utf-8"
    )
    (root / ".qoder" / "commands" / "my-custom.md").write_text(
        "# custom command\n", encoding="utf-8"
    )
    write_qoder_shared_agent(root, "shared")

    decisions = sc.plan_obsolete_framework_asset_removals(root, "qodercli")
    kinds = {d["kind"] for d in decisions}
    assert "obsolete-skill-dir" in kinds
    assert "obsolete-command" in kinds
    assert not any(d["path"].startswith(".qoder/agents") for d in decisions)

    removed, _ = _call_cleanup(root, "qodercli")
    assert not (root / ".specify" / "skills" / "sdd-workflow").exists()
    assert not (root / ".qoder" / "commands" / "speckit.specify.md").exists()
    assert (root / ".specify" / "skills" / "my-custom" / "SKILL.md").exists()
    assert (root / ".qoder" / "commands" / "speckit.requirements.md").exists()
    assert (root / ".qoder" / "commands" / "my-custom.md").exists()
    assert (root / ".qoder" / "agents" / "shared.agent.md").exists()
    assert removed


# ---------------------------------------------------------------------------
# C-38: migrate same-source, dry-run zero-write, apply archive-first, notes
# ---------------------------------------------------------------------------


def _migrate_workspace(tmp_path: Path) -> Path:
    workspace = tmp_path / "migrate-ws"
    sc.copy_local_templates(workspace, "codex", "sh", is_current_dir=False)
    (workspace / ".specify" / "instructions.md").write_text("# Instructions\n", encoding="utf-8")
    write_file(workspace, ".specify/agents/target.md", "# target\n")
    write_legacy_command(workspace, "claude", "requirements")
    write_legacy_command(workspace, "copilot", "plan")
    write_legacy_command(workspace, "opencode", "specify")
    write_legacy_claudeignore(workspace)
    write_copilotignore(workspace)
    write_legacy_compat_symlink(workspace, "CLAUDE.md")
    write_legacy_compat_symlink(workspace, ".github/skills")
    write_legacy_rendered_agent(workspace, ".claude/agents/old-claude.md")
    write_legacy_rendered_agent(workspace, ".github/agents/old-gh.agent.md")
    write_unregistered_agent_render(workspace, ".opencode/agents", "reporter")
    write_plain_instruction_alias(
        workspace, ".claude/project_rules.md", DEFAULT_INSTRUCTIONS_CONTENT
    )
    write_agent_child_symlink(
        workspace, ".github/agents", "legacy-link.md", ".specify/agents/target.md"
    )
    # preserved candidate: manifest hash mismatch
    write_legacy_rendered_agent(
        workspace,
        ".opencode/agents/edited.md",
        content="# hand edit\n",
        manifest_hash="0" * 64,
    )
    # non-candidate user assets and Qoder shared surface
    (workspace / ".claude" / "commands" / "my-custom.md").write_text(
        "# custom\n", encoding="utf-8"
    )
    write_qoder_shared_agent(workspace, "shared")
    (workspace / ".qoder" / "settings.local.json").write_text("{}\n", encoding="utf-8")
    return workspace


def _invoke_migrate(workspace: Path, *extra):
    from typer.testing import CliRunner

    result = CliRunner().invoke(
        sc.app,
        ["migrate", "--workspace", str(workspace), "--format", "json", *extra],
    )
    text = getattr(result, "stdout", None) or result.output
    return result, text


def test_migrate_decisions_share_init_source_without_detected_surfaces(tmp_path: Path):
    root = tmp_path / "ws"
    expected = _removal_fixture(root)
    ctx = sc.MigrateContext(
        root, "client", ROOT / "scripts" / "python", surfaces={}
    )
    decisions = sc._migrate_obsolete_decisions(ctx)
    legacy = _legacy_decisions(decisions)
    assert legacy == expected
    assert sc.plan_obsolete_framework_asset_removals(root, "codex") and legacy


def test_migrate_dry_run_zero_write_and_apply_archive_first_with_notes(tmp_path: Path):
    workspace = _migrate_workspace(tmp_path)
    legacy_targets = {
        ".claude/commands/speckit.requirements.md": "removed-command",
        ".github/prompts/speckit.plan.prompt.md": "removed-command",
        ".opencode/command/speckit.specify.md": "removed-command",
        ".claudeignore": "removed-ignore-file",
        ".copilotignore": "removed-ignore-file",
        "CLAUDE.md": "removed-compat-symlink",
        ".github/skills": "removed-compat-symlink",
        ".claude/agents/old-claude.md": "removed-rendered-agent",
        ".github/agents/old-gh.agent.md": "removed-rendered-agent",
        ".claude/project_rules.md": "removed-compat-alias-file",
        ".github/agents/legacy-link.md": "removed-legacy-agent-symlink",
        ".opencode/agents/reporter.md": "removed-unregistered-agent-render",
    }
    preserved = (".opencode/agents/edited.md", "manifest-hash-mismatch")

    before = _tree_state(workspace)
    dry_result, dry_text = _invoke_migrate(workspace)
    assert dry_result.exit_code == 1, _combined_result(dry_result)
    payload = json.loads(dry_text)
    assert payload["mode"] == "dry-run"
    assert payload["outcome"] == "planned"
    assert _tree_state(workspace) == before, "dry-run must write nothing"
    assert not (workspace / ".specify" / "memory" / "migrate").exists()

    legacy_items = {}
    for item in payload["items"]:
        evidence = " ".join(item.get("evidence", []))
        if "#plan_obsolete_framework_asset_removals:" in evidence:
            legacy_items[item["target"]] = item
    assert set(legacy_items) == set(legacy_targets), sorted(legacy_items)
    for target, kind in legacy_targets.items():
        item = legacy_items[target]
        assert item["dimension"] == "migration-residue", target
        assert item["disposition"] == "archive", target
        assert item["mechanism"] == "archive", target
        assert f"#plan_obsolete_framework_asset_removals:{kind}" in " ".join(
            item.get("evidence", [])
        ), target

    notes = list(payload.get("notes", []))
    assert any(
        f"legacy-preserved: {preserved[0]} ({preserved[1]})" in note
        for note in notes
    ), notes
    assert not any(
        "my-custom.md" in note or "qoder" in note.lower() for note in notes
    ), f"non-candidate reported: {notes}"

    apply_result, apply_text = _invoke_migrate(workspace, "--apply")
    assert apply_result.exit_code == 0, _combined_result(apply_result)
    applied = json.loads(apply_text)
    assert applied["outcome"] == "applied"
    applied_items = {
        item["target"]: item
        for item in applied["items"]
        if "#plan_obsolete_framework_asset_removals:" in " ".join(
            item.get("evidence", [])
        )
    }
    for target in legacy_targets:
        item = applied_items[target]
        assert item["status"] == "done", (target, item)
        archive_to = item["archiveTo"]
        assert archive_to, target
        assert (workspace / archive_to).exists(), f"archive missing: {archive_to}"
        assert not _exists_any(workspace / target), f"legacy path still present: {target}"
    assert any(
        f"legacy-preserved: {preserved[0]} ({preserved[1]})" in note
        for note in applied.get("notes", [])
    )
    assert (workspace / preserved[0]).exists()
    assert (workspace / ".claude" / "commands" / "my-custom.md").exists()
    assert (workspace / ".claude" / "commands").is_dir()
    assert (workspace / ".claude").is_dir()
    assert not _exists_any(workspace / ".claude" / "agents")
    assert (workspace / ".opencode" / "agents").is_dir()
    assert not _exists_any(workspace / ".github")
    assert (workspace / ".specify" / "agents" / "target.md").is_file()
    assert (workspace / ".qoder" / "agents" / "shared.agent.md").exists()
    assert (workspace / ".qoder" / "settings.local.json").exists()

    manifest = json.loads(
        (workspace / ".specify" / "agents" / ".render-manifest.json").read_text(
            encoding="utf-8"
        )
    )
    assert ".claude/agents/old-claude.md" not in manifest["entries"]
    assert ".github/agents/old-gh.agent.md" not in manifest["entries"]
    assert ".opencode/agents/edited.md" in manifest["entries"]

    after_dry, after_text = _invoke_migrate(workspace)
    after_payload = json.loads(after_text)
    remaining = [
        item
        for item in after_payload["items"]
        if "#plan_obsolete_framework_asset_removals:removed-" in " ".join(
            item.get("evidence", [])
        )
    ]
    assert remaining == [], f"legacy items survived apply: {remaining}"
    assert any(
        f"legacy-preserved: {preserved[0]} ({preserved[1]})" in note
        for note in after_payload.get("notes", [])
    )


def test_non_real_prefix_stale_manifest_entries_are_retained(tmp_path: Path):
    root = tmp_path / "ws"
    _seed_canonical(root)
    write_missing_prefix_stale_manifest_entry(
        root, ".github/agents", "missing-prefix.md"
    )
    write_dirlink_prefix_stale_manifest_entry(
        root,
        ".opencode/agents",
        ".specify/agents-other",
        "dirlink-stale.md",
    )
    assert not _exists_any(root / ".github" / "agents")
    assert _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root, "qodercli")) == []
    preserved = sc.plan_obsolete_framework_asset_preservations(root, "qodercli")
    assert [
        (entry["path"], entry["reason"]) for entry in preserved
    ] == [(".opencode/agents", "symlink-target-mismatch")]

    removed, _summary = _call_cleanup(root, "qodercli")
    assert removed == []
    manifest = json.loads(
        (root / ".specify" / "agents" / ".render-manifest.json").read_text(
            encoding="utf-8"
        )
    )
    assert ".github/agents/missing-prefix.md" in manifest["entries"], (
        "stale entry under a missing directory prefix must be retained"
    )
    assert ".opencode/agents/dirlink-stale.md" in manifest["entries"], (
        "stale entry under a directory-symlink prefix must be retained"
    )
    assert (root / ".opencode/agents").is_symlink()


TRAVERSAL_KEY = ".claude/agents/../../../../outside"


def _traversal_fixture(tmp_path: Path):
    root = tmp_path / "x" / "y" / "ws"
    _seed_canonical(root)
    outside = tmp_path / "x" / "outside"
    outside.write_text("# outside sentinel\n", encoding="utf-8")
    digest = hashlib.sha256(outside.read_bytes()).hexdigest()
    add_render_manifest_entry(root, TRAVERSAL_KEY, digest)
    write_legacy_rendered_agent(root, ".claude/agents/legal.md")
    return root, outside


def test_manifest_traversal_key_is_rejected_by_plan_and_cleanup(tmp_path, capsys):
    root, outside = _traversal_fixture(tmp_path)
    assert (root / TRAVERSAL_KEY).resolve() == outside.resolve(), (
        "fixture key must escape the workspace"
    )
    sentinel_digest = hashlib.sha256(outside.read_bytes()).hexdigest()

    decisions = sc.plan_obsolete_framework_asset_removals(root, "qodercli")
    decision_paths = {entry["path"] for entry in decisions}
    assert TRAVERSAL_KEY not in decision_paths
    assert ".claude/agents/legal.md" in decision_paths
    preserved_paths = {
        entry["path"]
        for entry in sc.plan_obsolete_framework_asset_preservations(root, "qodercli")
    }
    assert TRAVERSAL_KEY not in preserved_paths

    capsys.readouterr()
    removed, summary = _call_cleanup(root, "qodercli")
    out = capsys.readouterr()

    assert TRAVERSAL_KEY not in removed
    assert ".claude/agents/legal.md" in removed
    assert outside.is_file(), "cleanup removed a file outside the workspace"
    assert hashlib.sha256(outside.read_bytes()).hexdigest() == sentinel_digest
    assert not (root / ".claude" / "agents" / "legal.md").exists()
    manifest = json.loads(
        (root / ".specify" / "agents" / ".render-manifest.json").read_text(
            encoding="utf-8"
        )
    )
    assert TRAVERSAL_KEY not in manifest["entries"]
    assert ".claude/agents/legal.md" not in manifest["entries"]
    reported = _reported_text(summary, out.out + out.err)
    assert TRAVERSAL_KEY in reported
    assert "rejected" in reported and ".." in reported


def test_migrate_rejects_manifest_traversal_key_and_keeps_legal_archive(tmp_path):
    root = tmp_path / "x" / "y" / "ws"
    sc.copy_local_templates(root, "codex", "sh", is_current_dir=False)
    (root / ".specify" / "instructions.md").write_text(
        "# Instructions\n", encoding="utf-8"
    )
    outside = tmp_path / "x" / "outside"
    outside.write_text("# outside sentinel\n", encoding="utf-8")
    digest = hashlib.sha256(outside.read_bytes()).hexdigest()
    add_render_manifest_entry(root, TRAVERSAL_KEY, digest)
    write_legacy_rendered_agent(root, ".claude/agents/legal.md")
    assert (root / TRAVERSAL_KEY).resolve() == outside.resolve()

    before = _tree_state(root)
    dry_result, dry_text = _invoke_migrate(root)
    assert dry_result.exit_code == 1, _combined_result(dry_result)
    payload = json.loads(dry_text)
    assert payload["mode"] == "dry-run"
    assert _tree_state(root) == before, "dry-run must write nothing"

    refused = [item for item in payload["items"] if item["target"] == TRAVERSAL_KEY]
    assert len(refused) == 1, refused
    assert refused[0]["disposition"] == "refuse"
    assert refused[0]["status"] == "refused"
    reason = refused[0].get("reason") or ""
    assert "invalid-manifest-path" in reason and ".." in reason
    legacy_targets = {
        item["target"]
        for item in payload["items"]
        if "#plan_obsolete_framework_asset_removals:" in " ".join(item.get("evidence", []))
    }
    assert ".claude/agents/legal.md" in legacy_targets
    assert TRAVERSAL_KEY not in legacy_targets

    apply_result, apply_text = _invoke_migrate(root, "--apply")
    assert apply_result.exit_code == 3, _combined_result(apply_result)
    applied = json.loads(apply_text)
    assert applied["outcome"] == "blocked"
    assert outside.is_file(), "migrate removed a file outside the workspace"
    assert hashlib.sha256(outside.read_bytes()).hexdigest() == digest
    assert not any(
        entry.get("path") == TRAVERSAL_KEY for entry in applied.get("archives", [])
    )
    archive_root = root / ".specify" / "archive" / "migrate"
    if archive_root.exists():
        assert not any(path.name == "outside" for path in archive_root.rglob("*"))
    legal = next(
        item
        for item in applied["items"]
        if item["target"] == ".claude/agents/legal.md"
        and "#plan_obsolete_framework_asset_removals:" in " ".join(item.get("evidence", []))
    )
    assert legal["status"] == "done", legal
    assert (root / legal["archiveTo"]).is_file()
    manifest = json.loads(
        (root / ".specify" / "agents" / ".render-manifest.json").read_text(
            encoding="utf-8"
        )
    )
    assert TRAVERSAL_KEY not in manifest["entries"]
    assert ".claude/agents/legal.md" not in manifest["entries"]


def _combined_result(result) -> str:
    return (result.output or "") + (getattr(result, "stderr", None) or "")


def _exists_any(path: Path) -> bool:
    return path.exists() or path.is_symlink()
