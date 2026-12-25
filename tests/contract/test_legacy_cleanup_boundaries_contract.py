"""Contract guard: legacy cleanup boundaries (Feature 140 T007).

Red-first behavior guard for FR-004..FR-016: removed-product agent directory and
child symlink boundaries, manifest priority/hash gate (including dual-key and
illegal-key protection), unregistered framework template renders, ignore digest
families, plain-file instruction aliases, skills alias preservation, empty
ancestor/product-root prune and failure stop, preserved reporting, init/migrate
same source, migrate dry-run/apply/prune, and init/migrate idempotence.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
from pathlib import Path

import pytest

import specify_cli as sc
from fixtures.ai_tools_support import (
    DEFAULT_INSTRUCTIONS_CONTENT,
    FRAMEWORK_AGENT_TEMPLATE_SLUGS,
    LEGACY_AGENT_DIR_LAYOUTS,
    RETIRED_CLAUDEIGNORE_CONTENT,
    RETIRED_CLAUDEIGNORE_LEGACY_CONTENT,
    RETIRED_COPILOTIGNORE_CONTENT,
    RETIRED_COPILOTIGNORE_EARLY_CONTENT,
    add_render_manifest_entry,
    agent_render_rel,
    write_agent_child_symlink,
    write_agent_dir_symlink,
    write_agent_directory,
    write_agent_render,
    write_ancestor_symlink,
    write_copilotignore,
    write_directory,
    write_file,
    write_fifo,
    write_legacy_command,
    write_legacy_compat_symlink,
    write_legacy_rendered_agent,
    write_plain_instruction_alias,
    write_specify_instructions,
    write_symlink,
    write_unregistered_agent_render,
    write_workspace_symlink,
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
INSTRUCTION_ALIASES = (
    "CLAUDE.md",
    ".claude/project_rules.md",
    ".github/copilot-instructions.md",
    ".opencode/instructions.md",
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
        else:
            state[rel] = ("other", None)
    return state


def _tree_state_excluding(root: Path, excluded_prefixes) -> dict:
    prefixes = tuple(excluded_prefixes)
    return {
        rel: value
        for rel, value in _tree_state(root).items()
        if not any(rel == prefix or rel.startswith(prefix + "/") for prefix in prefixes)
    }


def _seed_canonical(root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    write_specify_instructions(root, DEFAULT_INSTRUCTIONS_CONTENT)
    write_directory(root, ".specify/skills")
    write_directory(root, ".specify/agents")


def _make_migrate_workspace(tmp_path: Path, name: str) -> Path:
    root = tmp_path / name
    sc.copy_local_templates(root, "codex", "sh", is_current_dir=False)
    write_specify_instructions(root, DEFAULT_INSTRUCTIONS_CONTENT)
    return root


def _legacy_decisions(decisions):
    return [
        entry for entry in decisions if entry["kind"] in LEGACY_KINDS
    ]


def _pairs(entries, key):
    return [(entry["path"], entry[key]) for entry in entries]


def _preserved_pairs(root: Path, assistant: str = "codex"):
    fn = getattr(sc, "plan_obsolete_framework_asset_preservations", None)
    assert callable(fn), "plan_obsolete_framework_asset_preservations is missing"
    return _pairs(fn(root, assistant), "reason")


def _removal_pairs(root: Path, assistant: str = "codex"):
    return _pairs(_legacy_decisions(sc.plan_obsolete_framework_asset_removals(root, assistant)), "kind")


def _call_cleanup(root: Path, assistant: str = "qodercli", summary=None):
    fn = sc.cleanup_obsolete_framework_assets
    kwargs = {}
    if summary is not None:
        kwargs["summary"] = summary
    return fn(root, assistant, **kwargs)


def _invoke_migrate(workspace: Path, *extra):
    from typer.testing import CliRunner

    result = CliRunner().invoke(
        sc.app,
        ["migrate", "--workspace", str(workspace), "--format", "json", *extra],
    )
    text = getattr(result, "stdout", None) or result.output
    return result, text


def _combined_result(result) -> str:
    return (result.output or "") + (getattr(result, "stderr", None) or "")


def _exists_any(path: Path) -> bool:
    return path.exists() or path.is_symlink()


def _read_manifest(workspace: Path) -> dict:
    path = workspace / ".specify" / "agents" / ".render-manifest.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _assert_sorted_unique(entries, key):
    assert entries == sorted(entries), f"entries must sort by (path, {key}): {entries}"
    paths = [path for path, _ in entries]
    assert len(paths) == len(set(paths)), f"duplicate paths: {entries}"
    return entries


def _parse_preserved_line(line: str):
    match = re.match(r"^(.*) \(([^()]*)\)$", line)
    assert match, f"unexpected preserved line shape: {line!r}"
    return match.group(1), match.group(2)


def _legacy_migrate_items(payload: dict) -> dict:
    items = {}
    for item in payload.get("items", []):
        evidence = " ".join(item.get("evidence", []))
        if "#plan_obsolete_framework_asset_removals:" in evidence:
            items[item["target"]] = item
    return items


# ---------------------------------------------------------------------------
# C-04/C-05/C-06/C-13/C-27: agent directory symlinks, lexical matching, no descent
# ---------------------------------------------------------------------------


def test_agent_dir_symlink_lexical_and_no_descent(tmp_path: Path):
    preserver = sc.plan_obsolete_framework_asset_preservations

    # (a) relative directory symlink -> .specify/agents: candidate, no descent,
    # prefix manifest entries retained after unlink (link-unlinked state).
    root = tmp_path / "dir-link-relative"
    _seed_canonical(root)
    write_file(root, ".specify/agents/keep.md", "# target\n")
    target_digest = hashlib.sha256(
        (root / ".specify/agents/keep.md").read_bytes()
    ).hexdigest()
    write_agent_dir_symlink(root, ".claude/agents", ".specify/agents")
    add_render_manifest_entry(root, ".claude/agents/keep.md", target_digest)
    add_render_manifest_entry(root, ".claude/agents/missing.md", "1" * 64)

    removals = _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root, "codex"))
    assert _pairs(removals, "kind") == [
        (".claude/agents", "removed-legacy-agent-symlink")
    ]
    assert preserver(root, "codex") == []
    before_target = (root / ".specify/agents/keep.md").read_bytes()

    removed = _call_cleanup(root)
    assert removed == [".claude/agents"]
    assert not _exists_any(root / ".claude/agents")
    assert (root / ".specify/agents/keep.md").read_bytes() == before_target
    manifest = _read_manifest(root)
    assert ".claude/agents/keep.md" in manifest["entries"]
    assert ".claude/agents/missing.md" in manifest["entries"]

    # (b) absolute symlink with lexical .. and duplicate slash spelling.
    root_abs = tmp_path / "dir-link-absolute"
    _seed_canonical(root_abs)
    link_text = f"{root_abs}//no-such-dir/../.specify/agents"
    write_symlink(root_abs, ".github/agents", link_text)
    removals = _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root_abs, "codex"))
    assert _pairs(removals, "kind") == [
        (".github/agents", "removed-legacy-agent-symlink")
    ]
    assert preserver(root_abs, "codex") == []

    # (c) dangling directory symlink whose lexical target lies under .specify/agents.
    root_dangling = tmp_path / "dir-link-dangling"
    _seed_canonical(root_dangling)
    write_agent_dir_symlink(
        root_dangling, ".opencode/agents", ".specify/agents/missing-dir"
    )
    removals = _legacy_decisions(
        sc.plan_obsolete_framework_asset_removals(root_dangling, "codex")
    )
    assert _pairs(removals, "kind") == [
        (".opencode/agents", "removed-legacy-agent-symlink")
    ]

    # (d) sibling prefix .specify/agents-other is outside; preserved and zero-descent,
    # link-preserved state keeps its prefix manifest entries and target untouched.
    root_sibling = tmp_path / "dir-link-sibling"
    _seed_canonical(root_sibling)
    write_directory(root_sibling, ".specify/agents-other")
    write_file(root_sibling, ".specify/agents-other/keep.md", "# other target\n")
    write_agent_dir_symlink(
        root_sibling, ".claude/agents", ".specify/agents-other"
    )
    add_render_manifest_entry(root_sibling, ".claude/agents/keep.md", "2" * 64)
    add_render_manifest_entry(root_sibling, ".claude/agents/missing.md", "3" * 64)
    removals = _legacy_decisions(
        sc.plan_obsolete_framework_asset_removals(root_sibling, "codex")
    )
    assert removals == []
    assert _preserved_pairs(root_sibling) == [
        (".claude/agents", "symlink-target-mismatch")
    ]
    sibling_target = (root_sibling / ".specify/agents-other/keep.md").read_bytes()
    assert _call_cleanup(root_sibling) == []
    assert (root_sibling / ".claude/agents").is_symlink()
    assert (root_sibling / ".specify/agents-other/keep.md").read_bytes() == sibling_target
    manifest = _read_manifest(root_sibling)
    assert ".claude/agents/keep.md" in manifest["entries"]
    assert ".claude/agents/missing.md" in manifest["entries"]

    # (e) absolute symlink outside the workspace -> preserved, zero descent/zero touch.
    root_outside = tmp_path / "dir-link-outside"
    _seed_canonical(root_outside)
    outside_dir = tmp_path / "outside-agents"
    write_directory(outside_dir, "")
    write_file(outside_dir, "keep.md", "# outside\n")
    write_agent_dir_symlink(
        root_outside, ".opencode/agents", str(outside_dir), absolute=True
    )
    removals = _legacy_decisions(
        sc.plan_obsolete_framework_asset_removals(root_outside, "codex")
    )
    assert removals == []
    assert _preserved_pairs(root_outside) == [
        (".opencode/agents", "symlink-target-mismatch")
    ]
    outside_before = (outside_dir / "keep.md").read_bytes()
    assert _call_cleanup(root_outside) == []
    assert (outside_dir / "keep.md").read_bytes() == outside_before

    # (f) real directory children: symlink inside -> candidate, dangling -> candidate,
    # outside target -> preserved; candidate/preserved lists are disjoint and sorted.
    root_children = tmp_path / "child-symlinks"
    _seed_canonical(root_children)
    write_file(root_children, ".specify/agents/target.md", "# target\n")
    write_directory(root_children, ".specify/agents-other")
    write_agent_child_symlink(
        root_children, ".claude/agents", "ok.md", ".specify/agents/target.md"
    )
    write_agent_child_symlink(
        root_children, ".claude/agents", "dangling.md", ".specify/agents/missing.md"
    )
    write_agent_child_symlink(
        root_children, ".claude/agents", "bad.md", ".specify/agents-other/x.md"
    )
    removals = _legacy_decisions(
        sc.plan_obsolete_framework_asset_removals(root_children, "codex")
    )
    assert _assert_sorted_unique(_pairs(removals, "kind"), "kind") == [
        (".claude/agents/dangling.md", "removed-legacy-agent-symlink"),
        (".claude/agents/ok.md", "removed-legacy-agent-symlink"),
    ]
    preserved = _assert_sorted_unique(_preserved_pairs(root_children), "reason")
    assert preserved == [(".claude/agents/bad.md", "symlink-target-mismatch")]
    assert set(_pairs(removals, "kind")).isdisjoint(set(preserved))

    # (g) ancestor segment symlink (inside/outside workspace): zero candidate,
    # zero preserved, zero deletion/rewrite, no descent.
    for idx, outside in enumerate((False, True)):
        root_anc = tmp_path / f"ancestor-symlink-{idx}"
        _seed_canonical(root_anc)
        if outside:
            real_root = tmp_path / f"ancestor-real-outside-{idx}"
        else:
            real_root = root_anc / "real-claude"
        write_directory(real_root, "agents")
        write_file(real_root, "agents/reporter.md", "# user content\n")
        write_ancestor_symlink(
            root_anc,
            ".claude",
            str(real_root) if outside else "real-claude",
            absolute=outside,
        )
        before = _tree_state(root_anc)
        removals = _legacy_decisions(
            sc.plan_obsolete_framework_asset_removals(root_anc, "codex")
        )
        preserved = sc.plan_obsolete_framework_asset_preservations(root_anc, "codex")
        assert removals == []
        assert [p for p in preserved if p["path"].startswith(".claude")] == []
        assert _call_cleanup(root_anc) == []
        assert _tree_state(root_anc) == before
        assert (real_root / "agents/reporter.md").is_file()


# ---------------------------------------------------------------------------
# C-05/C-13/C-27: manifest priority, hash gate, dual-key and illegal-key protection
# ---------------------------------------------------------------------------


def test_manifest_priority_and_hash_gate(tmp_path: Path):
    root = tmp_path / "manifest-priority"
    _seed_canonical(root)
    write_agent_directory(root, ".claude/agents")

    # valid matching manifest entry -> removed-rendered-agent
    write_agent_render(root, ".claude/agents", "good.md", "# good\n")
    good_digest = hashlib.sha256((root / ".claude/agents/good.md").read_bytes()).hexdigest()
    add_render_manifest_entry(root, ".claude/agents/good.md", good_digest)

    # hash mismatch on a roster slug -> manifest-hash-mismatch (no render fallback)
    write_agent_render(root, ".claude/agents", "reporter.md", "# edited\n")
    add_render_manifest_entry(root, ".claude/agents/reporter.md", "0" * 64)

    # missing sha in manifest entry -> manifest-hash-mismatch
    write_agent_render(root, ".claude/agents", "nosha.md", "# nosha\n")
    add_render_manifest_entry(root, ".claude/agents/nosha.md", "placeholder")
    manifest = _read_manifest(root)
    del manifest["entries"][".claude/agents/nosha.md"]["sha256"]
    (root / ".specify/agents/.render-manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )

    # manifest hit symlink -> wrong-type, never removed-legacy-agent-symlink
    write_file(root, ".specify/agents/target.md", "# target\n")
    write_agent_child_symlink(
        root, ".claude/agents", "linkhit.md", ".specify/agents/target.md"
    )
    add_render_manifest_entry(root, ".claude/agents/linkhit.md", "1" * 64)

    # manifest hit directory and FIFO -> wrong-type, entries retained
    write_directory(root, ".claude/agents/dirhit.md")
    add_render_manifest_entry(root, ".claude/agents/dirhit.md", "2" * 64)
    write_fifo(root / ".claude/agents" / "fifohit.md")
    add_render_manifest_entry(root, ".claude/agents/fifohit.md", "3" * 64)

    # dual-key fixture: same child has a valid key and an illegal key; valid hit wins
    write_agent_render(root, ".claude/agents", "dual.md", "# dual\n")
    dual_digest = hashlib.sha256((root / ".claude/agents/dual.md").read_bytes()).hexdigest()
    add_render_manifest_entry(root, ".claude/agents/dual.md", dual_digest)
    add_render_manifest_entry(root, ".claude/./agents/dual.md", "f" * 64)

    # illegal key lexical target with no valid manifest entry: protected child
    write_unregistered_agent_render(root, ".claude/agents", "qa-engineer", "# protected\n")
    add_render_manifest_entry(root, ".claude//agents/qa-engineer.md", "4" * 64)

    # illegal key whose lexical target does not exist
    add_render_manifest_entry(root, ".claude/./agents/does-not-exist.md", "5" * 64)

    # stale valid entry under a real directory prefix
    add_render_manifest_entry(root, ".claude/agents/stale-missing.md", "6" * 64)

    removals = _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root, "codex"))
    removal_pairs = _assert_sorted_unique(_pairs(removals, "kind"), "kind")
    assert removal_pairs == [
        (".claude/agents/dual.md", "removed-rendered-agent"),
        (".claude/agents/good.md", "removed-rendered-agent"),
    ]

    preserved = _assert_sorted_unique(_preserved_pairs(root), "reason")
    assert preserved == sorted(
        [
            (".claude/agents/dirhit.md", "wrong-type"),
            (".claude/agents/fifohit.md", "wrong-type"),
            (".claude/agents/linkhit.md", "wrong-type"),
            (".claude/agents/nosha.md", "manifest-hash-mismatch"),
            (".claude/agents/reporter.md", "manifest-hash-mismatch"),
        ]
    )
    assert set(removal_pairs).isdisjoint(set(preserved))
    assert not any(path == ".claude/agents/qa-engineer.md" for path, _ in preserved)

    summary = sc.InitializationResultSummary()
    removed = _call_cleanup(root, summary=summary)
    assert set(removed) == {".claude/agents/dual.md", ".claude/agents/good.md"}
    for keep in (
        ".claude/agents/reporter.md",
        ".claude/agents/nosha.md",
        ".claude/agents/linkhit.md",
        ".claude/agents/dirhit.md",
        ".claude/agents/fifohit.md",
        ".claude/agents/qa-engineer.md",
    ):
        assert _exists_any(root / keep), f"{keep} must be preserved"

    manifest = _read_manifest(root)
    for kept_entry in (
        ".claude/agents/linkhit.md",
        ".claude/agents/dirhit.md",
        ".claude/agents/fifohit.md",
        ".claude/agents/reporter.md",
        ".claude/agents/nosha.md",
        ".claude//agents/qa-engineer.md",
    ):
        assert kept_entry in manifest["entries"], kept_entry
    assert ".claude/agents/stale-missing.md" not in manifest["entries"]
    assert ".claude/agents/good.md" not in manifest["entries"]
    assert ".claude/./agents/does-not-exist.md" not in manifest["entries"]

    attention = "\n".join(summary.attention_required)
    assert "rejected" in attention
    assert ".claude//agents/qa-engineer.md" in attention
    assert ".claude/./agents/dual.md" in attention


# ---------------------------------------------------------------------------
# C-03/C-07/C-13: unregistered framework renders and directory naming patterns
# ---------------------------------------------------------------------------


def test_unregistered_agent_render_roster_and_patterns(tmp_path: Path):
    root = tmp_path / "roster-patterns"
    _seed_canonical(root)
    assert len(FRAMEWORK_AGENT_TEMPLATE_SLUGS) == 28
    assert tuple(sorted(FRAMEWORK_AGENT_TEMPLATE_SLUGS)) == FRAMEWORK_AGENT_TEMPLATE_SLUGS

    for slug in FRAMEWORK_AGENT_TEMPLATE_SLUGS:
        write_unregistered_agent_render(root, ".claude/agents", slug)
    write_unregistered_agent_render(root, ".github/agents", "test-engineer")
    write_unregistered_agent_render(root, ".opencode/agents", "ux-analyst")

    # non-roster / wrong suffix / case sensitivity / real subdirectory
    write_unregistered_agent_render(root, ".claude/agents", "framework-engineer")
    write_agent_render(root, ".claude/agents", "Reporter.md")
    write_agent_render(root, ".github/agents", "reporter.md")
    write_agent_render(root, ".claude/agents", "reporter.agent.md")
    write_directory(root, ".claude/agents/nested")
    write_file(root, ".claude/agents/nested/reporter.md", "# nested\n")
    write_directory(root, ".opencode/agents/looks-like.md")

    # child symlink inside a real agent dir is the symlink kind, not a render kind
    write_file(root, ".specify/agents/x.md", "# x\n")
    write_agent_child_symlink(
        root, ".github/agents", "legacy-sym.md", ".specify/agents/x.md"
    )

    expected_candidates = sorted(
        [(agent_render_rel(".claude/agents", slug), "removed-unregistered-agent-render")
         for slug in FRAMEWORK_AGENT_TEMPLATE_SLUGS]
        + [
            (".github/agents/test-engineer.agent.md", "removed-unregistered-agent-render"),
            (".opencode/agents/ux-analyst.md", "removed-unregistered-agent-render"),
            (".github/agents/legacy-sym.md", "removed-legacy-agent-symlink"),
        ]
    )
    removals = _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root, "codex"))
    removal_pairs = _assert_sorted_unique(_pairs(removals, "kind"), "kind")
    assert removal_pairs == expected_candidates

    expected_preserved = sorted(
        [
            (".claude/agents/framework-engineer.md", "unregistered-agent-slug"),
            (".claude/agents/Reporter.md", "unregistered-agent-slug"),
            (".github/agents/reporter.md", "unregistered-agent-slug"),
            (".claude/agents/reporter.agent.md", "unregistered-agent-slug"),
            (".claude/agents/nested", "wrong-type"),
            (".opencode/agents/looks-like.md", "wrong-type"),
        ]
    )
    preserved = _assert_sorted_unique(_preserved_pairs(root), "reason")
    assert preserved == expected_preserved
    assert not any("nested/reporter.md" in path for path, _ in preserved)

    removed = _call_cleanup(root)
    for path, _kind in expected_candidates:
        assert path in removed
        assert not _exists_any(root / path), f"candidate not removed: {path}"
    for path, _reason in expected_preserved:
        assert _exists_any(root / path), f"preserved path deleted: {path}"
    assert (root / ".claude/agents/nested/reporter.md").is_file()

    # absent removed-product agent directories produce no candidate/preserved record
    empty_root = tmp_path / "absent-agent-dirs"
    _seed_canonical(empty_root)
    assert _legacy_decisions(
        sc.plan_obsolete_framework_asset_removals(empty_root, "codex")
    ) == []
    assert sc.plan_obsolete_framework_asset_preservations(empty_root, "codex") == []


# ---------------------------------------------------------------------------
# C-02/C-08/C-24: ignore digest families
# ---------------------------------------------------------------------------


def test_ignore_digest_families(tmp_path: Path):
    matching_cases = (
        (".claudeignore", RETIRED_CLAUDEIGNORE_CONTENT),
        (".claudeignore", RETIRED_CLAUDEIGNORE_LEGACY_CONTENT),
        (".copilotignore", RETIRED_COPILOTIGNORE_EARLY_CONTENT),
        (".copilotignore", RETIRED_COPILOTIGNORE_CONTENT),
    )
    for index, (rel, content) in enumerate(matching_cases):
        root = tmp_path / f"ignore-match-{index}"
        _seed_canonical(root)
        write_file(root, rel, content)
        removals = _pairs(
            _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root, "codex")),
            "kind",
        )
        assert removals == [(rel, "removed-ignore-file")], (rel, removals)
        assert _preserved_pairs(root) == []

    both = tmp_path / "ignore-both"
    _seed_canonical(both)
    write_file(both, ".claudeignore", RETIRED_CLAUDEIGNORE_CONTENT)
    write_file(both, ".copilotignore", RETIRED_COPILOTIGNORE_CONTENT)
    removals = _pairs(
        _legacy_decisions(sc.plan_obsolete_framework_asset_removals(both, "codex")),
        "kind",
    )
    assert removals == [
        (".claudeignore", "removed-ignore-file"),
        (".copilotignore", "removed-ignore-file"),
    ]
    assert set(_call_cleanup(both)) == {".claudeignore", ".copilotignore"}
    assert not _exists_any(both / ".claudeignore")
    assert not _exists_any(both / ".copilotignore")

    # cross-family content is not a match in the other family
    cross = tmp_path / "ignore-cross-family"
    _seed_canonical(cross)
    write_file(cross, ".claudeignore", RETIRED_COPILOTIGNORE_CONTENT)
    write_file(cross, ".copilotignore", RETIRED_CLAUDEIGNORE_CONTENT)
    assert _pairs(
        _legacy_decisions(sc.plan_obsolete_framework_asset_removals(cross, "codex")),
        "kind",
    ) == []
    assert _preserved_pairs(cross) == [
        (".claudeignore", "digest-mismatch"),
        (".copilotignore", "digest-mismatch"),
    ]

    # modified content / symlink / directory / unreadable regular file
    modified = tmp_path / "ignore-forms"
    _seed_canonical(modified)
    write_file(modified, ".claudeignore", "# user customized ignore\n")
    write_directory(modified, ".copilotignore")
    symlink_root = tmp_path / "ignore-symlink"
    _seed_canonical(symlink_root)
    write_workspace_symlink(
        symlink_root, ".claudeignore", ".specify/instructions.md"
    )
    assert _preserved_pairs(modified) == [
        (".claudeignore", "digest-mismatch"),
        (".copilotignore", "wrong-type"),
    ]
    assert _preserved_pairs(symlink_root) == [
        (".claudeignore", "wrong-type")
    ]

    unreadable = tmp_path / "ignore-unreadable"
    _seed_canonical(unreadable)
    unreadable_file = write_file(unreadable, ".claudeignore", "# unmatched\n")
    os.chmod(unreadable_file, 0)
    try:
        assert _preserved_pairs(unreadable) == [
            (".claudeignore", "digest-mismatch")
        ]
    finally:
        os.chmod(unreadable_file, 0o644)


# ---------------------------------------------------------------------------
# C-09/C-10/C-26: plain-file instruction alias byte gate
# ---------------------------------------------------------------------------


def test_plain_file_instruction_alias_byte_gate(tmp_path: Path):
    # all four plain aliases equal to the reference -> candidates
    root_equal = tmp_path / "alias-equal"
    root_equal.mkdir()
    write_specify_instructions(root_equal, DEFAULT_INSTRUCTIONS_CONTENT)
    for rel in INSTRUCTION_ALIASES:
        write_plain_instruction_alias(root_equal, rel, DEFAULT_INSTRUCTIONS_CONTENT)
    removals = _legacy_decisions(
        sc.plan_obsolete_framework_asset_removals(root_equal, "codex")
    )
    assert _assert_sorted_unique(_pairs(removals, "kind"), "kind") == sorted(
        [(rel, "removed-compat-alias-file") for rel in INSTRUCTION_ALIASES]
    )
    assert _preserved_pairs(root_equal) == []

    # byte mismatch / CRLF not normalized / directory form / one equal candidate
    root_diff = tmp_path / "alias-diff"
    root_diff.mkdir()
    write_file(root_diff, ".specify/instructions.md", "line1\nline2\n")
    write_plain_instruction_alias(root_diff, "CLAUDE.md", "# other\n")
    write_plain_instruction_alias(root_diff, ".claude/project_rules.md", "line1\r\nline2\r\n")
    write_directory(root_diff, ".github/copilot-instructions.md")
    write_plain_instruction_alias(root_diff, ".opencode/instructions.md", "line1\nline2\n")
    removals = _pairs(
        _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root_diff, "codex")),
        "kind",
    )
    assert removals == [(".opencode/instructions.md", "removed-compat-alias-file")]
    assert _preserved_pairs(root_diff) == sorted(
        [
            ("CLAUDE.md", "digest-mismatch"),
            (".claude/project_rules.md", "digest-mismatch"),
            (".github/copilot-instructions.md", "wrong-type"),
        ]
    )

    # reference missing / symlink / directory / unreadable
    root_missing = tmp_path / "alias-ref-missing"
    root_missing.mkdir()
    write_plain_instruction_alias(root_missing, "CLAUDE.md", DEFAULT_INSTRUCTIONS_CONTENT)
    assert _preserved_pairs(root_missing) == [("CLAUDE.md", "digest-mismatch")]

    root_ref_link = tmp_path / "alias-ref-symlink"
    write_file(root_ref_link, ".specify/real-instructions.md", DEFAULT_INSTRUCTIONS_CONTENT)
    write_workspace_symlink(
        root_ref_link, ".specify/instructions.md", "real-instructions.md"
    )
    write_plain_instruction_alias(root_ref_link, "CLAUDE.md", DEFAULT_INSTRUCTIONS_CONTENT)
    assert _preserved_pairs(root_ref_link) == [("CLAUDE.md", "digest-mismatch")]

    root_ref_dir = tmp_path / "alias-ref-dir"
    write_directory(root_ref_dir, ".specify/instructions.md")
    write_plain_instruction_alias(root_ref_dir, "CLAUDE.md", DEFAULT_INSTRUCTIONS_CONTENT)
    assert _preserved_pairs(root_ref_dir) == [("CLAUDE.md", "digest-mismatch")]

    root_ref_unreadable = tmp_path / "alias-ref-unreadable"
    root_ref_unreadable.mkdir()
    ref_path = write_file(
        root_ref_unreadable, ".specify/instructions.md", "# reference\n"
    )
    write_plain_instruction_alias(root_ref_unreadable, "CLAUDE.md", "# different\n")
    os.chmod(ref_path, 0)
    try:
        assert _preserved_pairs(root_ref_unreadable) == [
            ("CLAUDE.md", "digest-mismatch")
        ]
    finally:
        os.chmod(ref_path, 0o644)

    # unreadable alias file -> digest-mismatch (content also differs so either path agrees)
    root_alias_unreadable = tmp_path / "alias-unreadable"
    write_specify_instructions(root_alias_unreadable, "# reference\n")
    alias_path = write_plain_instruction_alias(
        root_alias_unreadable, "CLAUDE.md", "# other\n"
    )
    os.chmod(alias_path, 0)
    try:
        assert _preserved_pairs(root_alias_unreadable) == [
            ("CLAUDE.md", "digest-mismatch")
        ]
    finally:
        os.chmod(alias_path, 0o644)

    # full byte equality holds for binary bytes with no decoding/normalisation
    root_binary = tmp_path / "alias-binary"
    binary_content = b"# Instructions\n\x00\xff trailing-no-newline"
    (root_binary / ".specify").mkdir(parents=True)
    (root_binary / ".specify/instructions.md").write_bytes(binary_content)
    (root_binary / "CLAUDE.md").write_bytes(binary_content)
    removals = _pairs(
        _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root_binary, "codex")),
        "kind",
    )
    assert removals == [("CLAUDE.md", "removed-compat-alias-file")]

    # symlink branch precedes the plain-file branch
    root_precedence = tmp_path / "alias-precedence"
    root_precedence.mkdir()
    write_specify_instructions(root_precedence, DEFAULT_INSTRUCTIONS_CONTENT)
    write_legacy_compat_symlink(root_precedence, "CLAUDE.md")
    write_legacy_compat_symlink(
        root_precedence, ".claude/project_rules.md", target_rel="other.md"
    )
    write_plain_instruction_alias(
        root_precedence, ".github/copilot-instructions.md", DEFAULT_INSTRUCTIONS_CONTENT
    )
    removals = _pairs(
        _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root_precedence, "codex")),
        "kind",
    )
    assert removals == sorted(
        [
            ("CLAUDE.md", "removed-compat-symlink"),
            (".github/copilot-instructions.md", "removed-compat-alias-file"),
        ]
    )
    assert _preserved_pairs(root_precedence) == [
        (".claude/project_rules.md", "symlink-target-mismatch")
    ]

    # ancestor symlink on alias path: zero judgment/touch; reference ancestor symlink: digest-mismatch
    root_anc = tmp_path / "alias-ancestor-symlink"
    _seed_canonical(root_anc)
    write_directory(root_anc, "real-claude")
    write_file(root_anc, "real-claude/project_rules.md", DEFAULT_INSTRUCTIONS_CONTENT)
    write_ancestor_symlink(root_anc, ".claude", "real-claude")
    assert _pairs(
        _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root_anc, "codex")),
        "kind",
    ) == []
    assert not any(
        path.startswith(".claude") for path, _ in _preserved_pairs(root_anc)
    )
    before_target = (root_anc / "real-claude/project_rules.md").read_bytes()
    assert _call_cleanup(root_anc) == []
    assert (root_anc / ".claude").is_symlink()
    assert (root_anc / "real-claude/project_rules.md").read_bytes() == before_target

    root_ref_anc = tmp_path / "alias-reference-ancestor-symlink"
    write_directory(root_ref_anc, "real-specify")
    write_file(root_ref_anc, "real-specify/instructions.md", DEFAULT_INSTRUCTIONS_CONTENT)
    write_ancestor_symlink(root_ref_anc, ".specify", "real-specify")
    write_plain_instruction_alias(root_ref_anc, "CLAUDE.md", DEFAULT_INSTRUCTIONS_CONTENT)
    assert _preserved_pairs(root_ref_anc) == [("CLAUDE.md", "digest-mismatch")]


# ---------------------------------------------------------------------------
# C-09/C-11/C-23: skills alias non-symlink preservation and symlink regression
# ---------------------------------------------------------------------------


def test_skills_alias_non_symlink_preserved(tmp_path: Path):
    root = tmp_path / "skills-non-symlink"
    _seed_canonical(root)
    write_directory(root, ".github/skills")
    write_file(root, ".github/skills/keep.txt", "keep\n")
    write_file(root, ".claude/skills", "user plain file\n")
    write_directory(root, ".opencode/skills")
    write_file(root, ".opencode/skills/nested.txt", "nested\n")

    assert _legacy_decisions(
        sc.plan_obsolete_framework_asset_removals(root, "codex")
    ) == []
    preserved = _assert_sorted_unique(_preserved_pairs(root), "reason")
    assert preserved == sorted(
        [
            (".github/skills", "wrong-type"),
            (".claude/skills", "wrong-type"),
            (".opencode/skills", "wrong-type"),
        ]
    )
    before = _tree_state(root)
    assert _call_cleanup(root) == []
    assert _tree_state(root) == before
    assert not any("skills/" in path and path != "skills" for path, _ in preserved)

    # symlink forms keep the existing exact-target gate
    root_symlink = tmp_path / "skills-symlink"
    _seed_canonical(root_symlink)
    for rel in (
        "CLAUDE.md",
        ".claude/project_rules.md",
        ".github/copilot-instructions.md",
        ".opencode/instructions.md",
        ".github/skills",
        ".claude/skills",
        ".opencode/skills",
    ):
        write_legacy_compat_symlink(root_symlink, rel)
    removals = _pairs(
        _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root_symlink, "codex")),
        "kind",
    )
    assert removals == sorted(
        [
            ("CLAUDE.md", "removed-compat-symlink"),
            (".claude/project_rules.md", "removed-compat-symlink"),
            (".claude/skills", "removed-compat-symlink"),
            (".github/copilot-instructions.md", "removed-compat-symlink"),
            (".github/skills", "removed-compat-symlink"),
            (".opencode/instructions.md", "removed-compat-symlink"),
            (".opencode/skills", "removed-compat-symlink"),
        ]
    )
    assert _preserved_pairs(root_symlink) == []

    root_wrong = tmp_path / "skills-symlink-wrong"
    _seed_canonical(root_wrong)
    write_legacy_compat_symlink(root_wrong, ".github/skills")
    write_legacy_compat_symlink(
        root_wrong, ".claude/skills", target_rel=".specify/skills-other"
    )
    removals = _pairs(
        _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root_wrong, "codex")),
        "kind",
    )
    assert removals == [(".github/skills", "removed-compat-symlink")]
    assert _preserved_pairs(root_wrong) == [
        (".claude/skills", "symlink-target-mismatch")
    ]


# ---------------------------------------------------------------------------
# C-14/C-17/C-18/C-19: empty ancestor prune to product root
# ---------------------------------------------------------------------------


def test_empty_ancestor_prune_to_product_root(tmp_path: Path):
    root = tmp_path / "prune-to-product-root"
    _seed_canonical(root)
    write_legacy_rendered_agent(root, ".claude/agents/old.md")
    write_legacy_command(root, "claude", "plan")
    write_legacy_command(root, "copilot", "plan")
    write_legacy_command(root, "opencode", "plan")
    write_legacy_compat_symlink(root, "CLAUDE.md")
    write_file(root, ".claudeignore", RETIRED_CLAUDEIGNORE_CONTENT)
    write_file(root, ".copilotignore", RETIRED_COPILOTIGNORE_CONTENT)
    write_directory(root, "empty-unrelated")
    write_directory(root, ".qoder/empty")
    write_directory(root, ".dsh/empty")

    removals = _legacy_decisions(sc.plan_obsolete_framework_asset_removals(root, "codex"))
    expected = _assert_sorted_unique(_pairs(removals, "kind"), "kind")
    assert expected == sorted(
        [
            (".claude/agents/old.md", "removed-rendered-agent"),
            (".claude/commands/speckit.plan.md", "removed-command"),
            (".github/prompts/speckit.plan.prompt.md", "removed-command"),
            (".opencode/command/speckit.plan.md", "removed-command"),
            (".claudeignore", "removed-ignore-file"),
            (".copilotignore", "removed-ignore-file"),
            ("CLAUDE.md", "removed-compat-symlink"),
        ]
    )
    assert _preserved_pairs(root) == []

    removed = _call_cleanup(root)
    assert set(removed) == {path for path, _ in expected}
    for path, _kind in expected:
        assert not _exists_any(root / path), f"candidate survived: {path}"
    for product_root in (".claude", ".github", ".opencode"):
        assert not _exists_any(root / product_root), (
            f"empty product root {product_root} must be pruned"
        )
    assert root.is_dir()
    assert (root / "empty-unrelated").is_dir()
    assert (root / ".qoder/empty").is_dir()
    assert (root / ".dsh/empty").is_dir()
    assert (root / ".specify").is_dir()
    manifest = _read_manifest(root)
    assert ".claude/agents/old.md" not in manifest["entries"]

    after = _tree_state(root)
    assert _call_cleanup(root) == []
    assert _tree_state(root) == after


# ---------------------------------------------------------------------------
# C-17/C-18/C-19/C-23/C-26: prune boundaries, failure stop, ancestor symlink D filter
# ---------------------------------------------------------------------------


def test_product_root_prune_boundaries_and_failure_stop(tmp_path: Path, monkeypatch):
    # user content and non-empty product roots stop prune at the right boundary
    root = tmp_path / "prune-boundaries"
    _seed_canonical(root)
    write_unregistered_agent_render(root, ".claude/agents", "reporter")
    write_legacy_command(root, "claude", "plan")
    write_file(root, ".claude/commands/my-custom.md", "# custom\n")
    write_file(root, ".claude/settings.local.json", "{}\n")
    write_directory(root, ".github/skills")
    write_file(root, ".github/skills/keep.txt", "keep\n")
    write_legacy_command(root, "copilot", "plan")
    write_legacy_command(root, "opencode", "plan")
    write_file(root, ".qoder/active.md", "q\n")
    write_file(root, ".dsh/active.md", "d\n")
    skills_before = (root / ".github/skills/keep.txt").read_bytes()

    removed = _call_cleanup(root)
    assert set(removed) == {
        ".claude/agents/reporter.md",
        ".claude/commands/speckit.plan.md",
        ".github/prompts/speckit.plan.prompt.md",
        ".opencode/command/speckit.plan.md",
    }
    assert not (root / ".claude/agents").exists()
    assert (root / ".claude/commands/my-custom.md").is_file()
    assert (root / ".claude/commands").is_dir()
    assert (root / ".claude/settings.local.json").is_file()
    assert (root / ".claude").is_dir()
    assert not (root / ".github/prompts").exists()
    assert (root / ".github/skills/keep.txt").read_bytes() == skills_before
    assert (root / ".github").is_dir()
    assert not (root / ".opencode").exists()
    assert (root / ".qoder/active.md").is_file()
    assert (root / ".dsh/active.md").is_file()
    assert root.is_dir()

    # deterministic rmdir failure on one ancestor only skips that directory;
    # other directories in D are still evaluated and pruned.
    root_fail = tmp_path / "prune-failure-stop"
    _seed_canonical(root_fail)
    write_legacy_rendered_agent(root_fail, ".claude/agents/old.md")
    write_legacy_command(root_fail, "copilot", "plan")
    write_legacy_command(root_fail, "opencode", "plan")
    real_rmdir = os.rmdir
    attempts = []

    def fake_rmdir(path, *args, **kwargs):
        candidate = Path(str(path))
        attempts.append(candidate)
        if candidate.name == "prompts":
            raise OSError("injected rmdir failure")
        return real_rmdir(path, *args, **kwargs)

    with monkeypatch.context() as ctx:
        ctx.setattr(os, "rmdir", fake_rmdir)
        removed = _call_cleanup(root_fail)
    assert set(removed) == {
        ".claude/agents/old.md",
        ".github/prompts/speckit.plan.prompt.md",
        ".opencode/command/speckit.plan.md",
    }
    assert (root_fail / ".github/prompts").is_dir()
    assert (root_fail / ".github").is_dir()
    assert not (root_fail / ".claude").exists()
    assert not (root_fail / ".opencode").exists()
    assert attempts, "prune must attempt rmdir on D entries"
    assert len(attempts) == len(set(attempts)), (
        f"each D directory must be evaluated exactly once: {attempts}"
    )

    # deterministic rmdir failure on the product root itself keeps only that root
    root_fail_root = tmp_path / "prune-root-failure"
    _seed_canonical(root_fail_root)
    write_legacy_rendered_agent(root_fail_root, ".claude/agents/old.md")
    write_legacy_command(root_fail_root, "copilot", "plan")

    def fake_rmdir_root(path, *args, **kwargs):
        if os.path.abspath(str(path)) == str(root_fail_root / ".claude"):
            raise OSError("injected product-root rmdir failure")
        return real_rmdir(path, *args, **kwargs)

    with monkeypatch.context() as ctx:
        ctx.setattr(os, "rmdir", fake_rmdir_root)
        _call_cleanup(root_fail_root)
    assert (root_fail_root / ".claude").is_dir()
    assert not (root_fail_root / ".claude/agents").exists()
    assert not (root_fail_root / ".github").exists()

    # ancestor symlink directory is excluded from D and never rmdir-ed
    helper = getattr(sc, "_prune_legacy_empty_ancestors", None)
    assert callable(helper), "_prune_legacy_empty_ancestors is missing"
    root_anc = tmp_path / "prune-ancestor-symlink"
    write_directory(root_anc, "real-claude/agents")
    write_symlink(root_anc, ".claude", "real-claude")
    attempts_anc = []

    def fake_rmdir_anc(path, *args, **kwargs):
        attempts_anc.append(Path(str(path)))
        return real_rmdir(path, *args, **kwargs)

    with monkeypatch.context() as ctx:
        ctx.setattr(os, "rmdir", fake_rmdir_anc)
        helper(root_anc, [".claude/agents/x.md"])
    assert attempts_anc == []
    assert (root_anc / ".claude").is_symlink()
    assert (root_anc / "real-claude/agents").is_dir()


# ---------------------------------------------------------------------------
# C-14/C-15/C-20/C-23/C-31: preserved reasons and reporting surfaces
# ---------------------------------------------------------------------------


def test_preserved_reasons_and_reporting(tmp_path: Path, capsys):
    # direct init cleanup summary + terminal reporting
    root = tmp_path / "reporting-direct"
    _seed_canonical(root)
    write_file(root, ".claudeignore", "# user customized ignore\n")
    write_legacy_rendered_agent(
        root,
        ".claude/agents/edited.md",
        content="# hand edited\n",
        manifest_hash="0" * 64,
    )
    write_symlink(root, "CLAUDE.md", "missing-target.md")
    write_directory(root, ".github/skills")
    write_unregistered_agent_render(root, ".claude/agents", "custom-slug")
    write_file(root, ".claude/agents/protected.md", "# protected\n")
    add_render_manifest_entry(root, ".claude/./agents/protected.md", "a" * 64)

    expected_pairs = sorted(
        [
            (".claude/agents/edited.md", "manifest-hash-mismatch"),
            (".claude/agents/custom-slug.md", "unregistered-agent-slug"),
            (".claudeignore", "digest-mismatch"),
            (".github/skills", "wrong-type"),
            ("CLAUDE.md", "symlink-target-mismatch"),
        ]
    )
    assert _preserved_pairs(root) == expected_pairs
    assert not any(path == ".claude/agents/protected.md" for path, _ in expected_pairs)

    summary = sc.InitializationResultSummary()
    capsys.readouterr()
    removed = _call_cleanup(root, summary=summary)
    out = capsys.readouterr()
    assert removed == []
    assert summary.preserved == [
        f"{path} ({reason})" for path, reason in expected_pairs
    ]
    parsed = [_parse_preserved_line(line) for line in summary.preserved]
    assert parsed == sorted(parsed)
    assert all(reason in PRESERVE_REASONS for _, reason in parsed)
    assert len({path for path, _ in parsed}) == len(parsed)

    out_text = out.out + out.err
    for path, reason in expected_pairs:
        line = f"{path} ({reason})"
        assert line in out_text, f"terminal output missing preserved line: {line}"
    attention_text = "\n".join(summary.attention_required)
    assert "rejected" in attention_text
    assert ".claude/./agents/protected.md" in attention_text
    assert ".claude/./agents/protected.md" not in out_text or "rejected" in out_text
    assert not any(
        ".claude/./agents/protected.md" in line for line in summary.preserved
    )

    # init entry threading: InitializationResultSummary -> copy_local_templates(summary=...) -> cleanup
    root_thread = tmp_path / "reporting-init-thread"
    root_thread.mkdir()
    write_file(root_thread, ".claudeignore", "# user customized ignore\n")
    write_legacy_rendered_agent(
        root_thread,
        ".claude/agents/edited.md",
        content="# hand edited\n",
        manifest_hash="0" * 64,
    )
    write_symlink(root_thread, "CLAUDE.md", "missing-target.md")
    write_directory(root_thread, ".github/skills")
    write_unregistered_agent_render(root_thread, ".claude/agents", "custom-slug")
    write_file(root_thread, ".claude/agents/protected.md", "# protected\n")
    add_render_manifest_entry(root_thread, ".claude/./agents/protected.md", "b" * 64)

    thread_summary = sc.InitializationResultSummary()
    sc.copy_local_templates(
        root_thread,
        "qodercli",
        "sh",
        is_current_dir=False,
        summary=thread_summary,
    )
    thread_parsed = [
        _parse_preserved_line(line) for line in thread_summary.preserved
    ]
    assert sorted(thread_parsed) == expected_pairs
    assert thread_parsed == sorted(thread_parsed)
    assert all(reason in PRESERVE_REASONS for _, reason in thread_parsed)
    assert any(
        ".claude/./agents/protected.md" in line and "rejected" in line
        for line in thread_summary.attention_required
    )
    for path, _reason in expected_pairs:
        assert _exists_any(root_thread / path), f"preserved path deleted: {path}"

    # migrate plan notes and receipt notes use legacy-preserved: <path> (<reason>)
    root_migrate = _make_migrate_workspace(tmp_path, "reporting-migrate")
    write_file(root_migrate, ".claudeignore", "# user customized ignore\n")
    write_legacy_rendered_agent(
        root_migrate,
        ".claude/agents/edited.md",
        content="# hand edited\n",
        manifest_hash="0" * 64,
    )
    write_symlink(root_migrate, "CLAUDE.md", "missing-target.md")
    write_directory(root_migrate, ".github/skills")
    write_unregistered_agent_render(root_migrate, ".claude/agents", "custom-slug")
    write_unregistered_agent_render(root_migrate, ".opencode/agents", "reporter")

    migrate_expected = list(expected_pairs)
    assert _preserved_pairs(root_migrate) == migrate_expected
    expected_notes = sorted(
        f"legacy-preserved: {path} ({reason})"
        for path, reason in migrate_expected
    )

    dry_result, dry_text = _invoke_migrate(root_migrate)
    assert dry_result.exit_code == 1, _combined_result(dry_result)
    dry_payload = json.loads(dry_text)
    assert dry_payload["outcome"] == "planned"
    dry_notes = sorted(
        note for note in dry_payload["notes"] if note.startswith("legacy-preserved: ")
    )
    assert dry_notes == expected_notes
    assert ".opencode/agents/reporter.md" in _legacy_migrate_items(dry_payload)

    apply_result, apply_text = _invoke_migrate(root_migrate, "--apply")
    assert apply_result.exit_code == 0, _combined_result(apply_result)
    applied = json.loads(apply_text)
    assert applied["outcome"] == "applied"
    apply_notes = sorted(
        note for note in applied["notes"] if note.startswith("legacy-preserved: ")
    )
    assert apply_notes == expected_notes
    receipt_notes = sorted(
        note
        for note in applied["receipt"]["notes"]
        if note.startswith("legacy-preserved: ")
    )
    assert receipt_notes == expected_notes
    for path, _reason in migrate_expected:
        assert _exists_any(root_migrate / path), f"preserved path deleted: {path}"


# ---------------------------------------------------------------------------
# C-01/C-15: init and migrate share one decision source; multi-surface union
# ---------------------------------------------------------------------------


def test_init_migrate_same_source_and_surface_union(tmp_path: Path):
    root = _make_migrate_workspace(tmp_path, "same-source")
    write_directory(root, ".specify/agents")
    write_file(root, ".specify/agents/target.md", "# target\n")

    write_legacy_command(root, "claude", "requirements")
    write_legacy_command(root, "copilot", "plan")
    write_legacy_rendered_agent(root, ".github/agents/old-gh.agent.md")
    write_unregistered_agent_render(root, ".claude/agents", "reporter")
    write_agent_child_symlink(
        root, ".opencode/agents", "legacy-link.md", ".specify/agents/target.md"
    )
    write_legacy_compat_symlink(root, "CLAUDE.md")
    write_plain_instruction_alias(
        root, ".opencode/instructions.md", DEFAULT_INSTRUCTIONS_CONTENT
    )
    write_file(root, ".claudeignore", RETIRED_CLAUDEIGNORE_CONTENT)
    write_copilotignore(root, RETIRED_COPILOTIGNORE_CONTENT)

    # preserved + non-candidate user content
    write_legacy_rendered_agent(
        root,
        ".claude/agents/edited.md",
        content="# hand edit\n",
        manifest_hash="0" * 64,
    )
    write_directory(root, ".github/skills")
    write_file(root, ".claude/commands/my-custom.md", "# custom\n")
    write_file(root, ".qoder/custom.md", "# qoder custom\n")
    write_file(root, ".dsh/keep.txt", "keep\n")

    before = _tree_state(root)
    init_decisions = _legacy_decisions(
        sc.plan_obsolete_framework_asset_removals(root, "codex")
    )
    init_pairs = _assert_sorted_unique(_pairs(init_decisions, "kind"), "kind")
    assert {kind for _, kind in init_pairs} == set(LEGACY_KINDS)

    ctx_default = sc.MigrateContext(
        root, "client", ROOT / "scripts" / "python", surfaces={}
    )
    ctx_multi = sc.MigrateContext(
        root,
        "client",
        ROOT / "scripts" / "python",
        surfaces={"codex": ".codex/commands", "qodercli": ".qoder/commands"},
    )
    migrate_default = _assert_sorted_unique(
        _pairs(_legacy_decisions(sc._migrate_obsolete_decisions(ctx_default)), "kind"),
        "kind",
    )
    migrate_multi = _assert_sorted_unique(
        _pairs(_legacy_decisions(sc._migrate_obsolete_decisions(ctx_multi)), "kind"),
        "kind",
    )
    assert migrate_default == init_pairs
    assert migrate_multi == init_pairs
    assert len(migrate_multi) == len({path for path, _ in migrate_multi})

    expected_preserved = sorted(
        [
            (".claude/agents/edited.md", "manifest-hash-mismatch"),
            (".github/skills", "wrong-type"),
        ]
    )
    assert _preserved_pairs(root, "codex") == expected_preserved
    assert _preserved_pairs(root, "qodercli") == expected_preserved
    user_paths = {
        ".claude/commands/my-custom.md",
        ".qoder/custom.md",
        ".dsh/keep.txt",
        ".specify/agents/target.md",
    }
    assert user_paths.isdisjoint({path for path, _ in init_pairs})
    assert user_paths.isdisjoint({path for path, _ in expected_preserved})
    assert _tree_state(root) == before

    dry_result, dry_text = _invoke_migrate(root)
    assert dry_result.exit_code == 1, _combined_result(dry_result)
    payload = json.loads(dry_text)
    assert payload["outcome"] == "planned"
    assert _tree_state(root) == before, "dry-run must write nothing"
    legacy_items = _legacy_migrate_items(payload)
    assert set(legacy_items) == {path for path, _ in init_pairs}
    kind_by_path = dict(init_pairs)
    for target, item in legacy_items.items():
        assert item["dimension"] == "migration-residue", target
        assert item["disposition"] == "archive", target
        assert item["mechanism"] == "archive", target
        assert (
            f"#plan_obsolete_framework_asset_removals:{kind_by_path[target]}"
            in " ".join(item.get("evidence", []))
        ), target
    expected_notes = sorted(
        f"legacy-preserved: {path} ({reason})"
        for path, reason in expected_preserved
    )
    notes = sorted(
        note for note in payload["notes"] if note.startswith("legacy-preserved: ")
    )
    assert notes == expected_notes
    for user_path in user_paths:
        assert _exists_any(root / user_path), f"user content missing: {user_path}"


# ---------------------------------------------------------------------------
# C-14/C-15/C-16/C-17/C-19/C-25: migrate dry-run zero write, apply archive-first + prune
# ---------------------------------------------------------------------------


def test_migrate_dry_run_zero_write_and_apply_prunes(tmp_path: Path):
    workspace = _make_migrate_workspace(tmp_path, "migrate-prune")
    write_directory(workspace, ".specify/agents")
    write_file(workspace, ".specify/agents/target.md", "# target\n")

    write_legacy_command(workspace, "claude", "plan")
    write_legacy_rendered_agent(workspace, ".claude/agents/old.md")
    write_unregistered_agent_render(workspace, ".github/agents", "reporter")
    write_legacy_command(workspace, "copilot", "requirements")
    write_unregistered_agent_render(workspace, ".opencode/agents", "test-engineer")
    write_agent_child_symlink(
        workspace,
        ".opencode/agents",
        "legacy-link.md",
        ".specify/agents/target.md",
    )
    write_plain_instruction_alias(
        workspace, ".opencode/instructions.md", DEFAULT_INSTRUCTIONS_CONTENT
    )
    write_file(workspace, ".claudeignore", RETIRED_CLAUDEIGNORE_CONTENT)
    write_copilotignore(workspace, RETIRED_COPILOTIGNORE_CONTENT)
    write_legacy_compat_symlink(workspace, "CLAUDE.md")

    write_legacy_rendered_agent(
        workspace,
        ".claude/agents/edited.md",
        content="# hand edit\n",
        manifest_hash="0" * 64,
    )
    write_unregistered_agent_render(workspace, ".claude/agents", "custom-agent")
    write_file(workspace, ".claude/commands/my-custom.md", "# custom\n")
    write_file(workspace, ".claude/settings.local.json", "{}\n")

    expected_candidates = _assert_sorted_unique(
        _pairs(
            _legacy_decisions(
                sc.plan_obsolete_framework_asset_removals(workspace, "codex")
            ),
            "kind",
        ),
        "kind",
    )
    assert set(expected_candidates) == {
        (".claude/commands/speckit.plan.md", "removed-command"),
        (".claude/agents/old.md", "removed-rendered-agent"),
        (".github/agents/reporter.agent.md", "removed-unregistered-agent-render"),
        (".github/prompts/speckit.requirements.prompt.md", "removed-command"),
        (".opencode/agents/test-engineer.md", "removed-unregistered-agent-render"),
        (".opencode/agents/legacy-link.md", "removed-legacy-agent-symlink"),
        (".opencode/instructions.md", "removed-compat-alias-file"),
        (".claudeignore", "removed-ignore-file"),
        (".copilotignore", "removed-ignore-file"),
        ("CLAUDE.md", "removed-compat-symlink"),
    }
    expected_preserved = sorted(
        [
            (".claude/agents/edited.md", "manifest-hash-mismatch"),
            (".claude/agents/custom-agent.md", "unregistered-agent-slug"),
        ]
    )
    assert _preserved_pairs(workspace) == expected_preserved
    target_before = (workspace / ".specify/agents/target.md").read_bytes()
    before = _tree_state(workspace)

    dry_result, dry_text = _invoke_migrate(workspace)
    assert dry_result.exit_code == 1, _combined_result(dry_result)
    dry_payload = json.loads(dry_text)
    assert dry_payload["mode"] == "dry-run"
    assert dry_payload["outcome"] == "planned"
    assert _tree_state(workspace) == before, "dry-run must write nothing"
    assert not (workspace / ".specify/migrate/receipts").exists()

    legacy_items = _legacy_migrate_items(dry_payload)
    assert set(legacy_items) == {path for path, _ in expected_candidates}
    expected_notes = sorted(
        f"legacy-preserved: {path} ({reason})"
        for path, reason in expected_preserved
    )
    dry_notes = sorted(
        note
        for note in dry_payload["notes"]
        if note.startswith("legacy-preserved: ")
    )
    assert dry_notes == expected_notes

    apply_result, apply_text = _invoke_migrate(workspace, "--apply")
    assert apply_result.exit_code == 0, _combined_result(apply_result)
    applied = json.loads(apply_text)
    assert applied["outcome"] == "applied"
    applied_items = _legacy_migrate_items(applied)
    assert set(applied_items) == set(legacy_items)
    for target, item in applied_items.items():
        assert item["status"] == "done", (target, item)
        archive_to = item["archiveTo"]
        assert archive_to, target
        assert archive_to.startswith(".specify/archive/migrate/"), archive_to
        assert _exists_any(workspace / archive_to), f"archive missing: {archive_to}"
        assert not _exists_any(workspace / target), f"original remained: {target}"

    receipt = applied["receipt"]
    assert receipt["notes"]
    for target, item in applied_items.items():
        archive_to = item["archiveTo"]
        assert any(
            archive_to in line and target in line for line in receipt["recover"]
        ), (target, receipt["recover"])
    applied_notes = sorted(
        note
        for note in receipt["notes"]
        if note.startswith("legacy-preserved: ")
    )
    assert applied_notes == expected_notes

    assert (workspace / ".specify/agents/target.md").read_bytes() == target_before
    assert (workspace / ".claude/agents/edited.md").exists()
    assert (workspace / ".claude/agents/custom-agent.md").exists()
    assert (workspace / ".claude/commands/my-custom.md").exists()
    assert (workspace / ".claude/settings.local.json").exists()
    assert (workspace / ".claude").is_dir()
    assert (workspace / ".claude/agents").is_dir()
    assert (workspace / ".claude/commands").is_dir()
    assert not _exists_any(workspace / ".github"), ".github should be pruned"
    assert not _exists_any(workspace / ".opencode"), ".opencode should be pruned"

    manifest = _read_manifest(workspace)
    assert ".claude/agents/old.md" not in manifest["entries"]
    assert ".claude/agents/edited.md" in manifest["entries"]

    after_dry, after_text = _invoke_migrate(workspace)
    after_payload = json.loads(after_text)
    assert _legacy_migrate_items(after_payload) == {}
    assert after_payload["outcome"] == "clean"
    assert after_dry.exit_code == 0


# ---------------------------------------------------------------------------
# C-25: init/migrate idempotence, including retained illegal manifest key (blocked/exit 3)
# ---------------------------------------------------------------------------


def test_init_and_migrate_idempotence(tmp_path: Path):
    # init cleanup repeated: second run removes nothing and changes no bytes
    root_init = tmp_path / "init-idempotence"
    _seed_canonical(root_init)
    write_legacy_command(root_init, "claude", "plan")
    write_unregistered_agent_render(root_init, ".claude/agents", "reporter")
    write_directory(root_init, ".github/skills")
    write_file(root_init, ".github/skills/keep.txt", "keep\n")

    first_summary = sc.InitializationResultSummary()
    first_removed = _call_cleanup(root_init, summary=first_summary)
    assert set(first_removed) == {
        ".claude/commands/speckit.plan.md",
        ".claude/agents/reporter.md",
    }
    snapshot = _tree_state(root_init)
    second_summary = sc.InitializationResultSummary()
    second_removed = _call_cleanup(root_init, summary=second_summary)
    assert second_removed == []
    assert _tree_state(root_init) == snapshot
    assert second_summary.preserved == first_summary.preserved
    assert first_summary.preserved == [".github/skills (wrong-type)"]

    # migrate apply repeated on a converged workspace: success and stable
    workspace = _make_migrate_workspace(tmp_path, "migrate-idempotence")
    write_legacy_command(workspace, "claude", "plan")
    write_unregistered_agent_render(workspace, ".opencode/agents", "reporter")
    write_directory(workspace, ".github/skills")
    write_file(workspace, ".github/skills/keep.txt", "keep\n")

    first_result, first_text = _invoke_migrate(workspace, "--apply")
    assert first_result.exit_code == 0, _combined_result(first_result)
    first_payload = json.loads(first_text)
    assert first_payload["outcome"] == "applied"
    receipts_prefix = ".specify/migrate/receipts"
    snapshot_after = _tree_state_excluding(workspace, [receipts_prefix])
    first_notes = sorted(
        note
        for note in first_payload["notes"]
        if note.startswith("legacy-preserved: ")
    )
    assert first_notes == [
        "legacy-preserved: .github/skills (wrong-type)"
    ]

    second_result, second_text = _invoke_migrate(workspace, "--apply")
    assert second_result.exit_code == 0, _combined_result(second_result)
    second_payload = json.loads(second_text)
    assert second_payload["outcome"] == "clean"
    assert _tree_state_excluding(workspace, [receipts_prefix]) == snapshot_after
    second_notes = sorted(
        note
        for note in second_payload["notes"]
        if note.startswith("legacy-preserved: ")
    )
    assert second_notes == first_notes

    dry_result, dry_text = _invoke_migrate(workspace)
    assert dry_result.exit_code == 0, _combined_result(dry_result)
    dry_payload = json.loads(dry_text)
    assert dry_payload["outcome"] == "clean"
    assert _tree_state_excluding(workspace, [receipts_prefix]) == snapshot_after

    # retained illegal manifest key lexically targeting an existing path keeps
    # migrate --apply blocked (exit 3), refuse/preserved stable and zero tree change
    workspace_illegal = _make_migrate_workspace(tmp_path, "migrate-idempotence-illegal")
    write_unregistered_agent_render(
        workspace_illegal, ".claude/agents", "protected"
    )
    add_render_manifest_entry(
        workspace_illegal, ".claude/./agents/protected.md", "c" * 64
    )
    write_unregistered_agent_render(
        workspace_illegal, ".claude/agents", "custom-visible"
    )

    blocked_result, blocked_text = _invoke_migrate(workspace_illegal, "--apply")
    assert blocked_result.exit_code == 3, _combined_result(blocked_result)
    blocked_payload = json.loads(blocked_text)
    assert blocked_payload["outcome"] == "blocked"
    refused = [
        item
        for item in blocked_payload["items"]
        if item["target"] == ".claude/./agents/protected.md"
    ]
    assert len(refused) == 1, refused
    assert refused[0]["disposition"] == "refuse"
    assert refused[0]["status"] == "refused"
    assert "invalid-manifest-path" in (refused[0].get("reason") or "")
    assert (workspace_illegal / ".claude/agents/protected.md").is_file()
    manifest = _read_manifest(workspace_illegal)
    assert ".claude/./agents/protected.md" in manifest["entries"]
    blocked_snapshot = _tree_state_excluding(
        workspace_illegal, [receipts_prefix]
    )
    refused_signature = sorted(
        (
            item["target"],
            item["disposition"],
            item["current"],
            item["expected"],
            item["status"],
        )
        for item in blocked_payload["items"]
        if item["disposition"] == "refuse"
    )
    blocked_notes = sorted(
        note
        for note in blocked_payload["notes"]
        if note.startswith("legacy-preserved: ")
    )
    assert (
        "legacy-preserved: .claude/agents/custom-visible.md (unregistered-agent-slug)"
        in blocked_notes
    )
    assert not any("protected" in note for note in blocked_notes)

    second_blocked_result, second_blocked_text = _invoke_migrate(
        workspace_illegal, "--apply"
    )
    assert second_blocked_result.exit_code == 3, _combined_result(
        second_blocked_result
    )
    second_blocked_payload = json.loads(second_blocked_text)
    assert second_blocked_payload["outcome"] == "blocked"
    assert _tree_state_excluding(
        workspace_illegal, [receipts_prefix]
    ) == blocked_snapshot
    assert (
        sorted(
            (
                item["target"],
                item["disposition"],
                item["current"],
                item["expected"],
                item["status"],
            )
            for item in second_blocked_payload["items"]
            if item["disposition"] == "refuse"
        )
        == refused_signature
    )
    assert (
        sorted(
            note
            for note in second_blocked_payload["notes"]
            if note.startswith("legacy-preserved: ")
        )
        == blocked_notes
    )
    manifest_again = _read_manifest(workspace_illegal)
    assert ".claude/./agents/protected.md" in manifest_again["entries"]
    assert (workspace_illegal / ".claude/agents/protected.md").is_file()

    after_dry_result, after_dry_text = _invoke_migrate(workspace_illegal)
    assert after_dry_result.exit_code == 1, _combined_result(after_dry_result)
    after_dry_payload = json.loads(after_dry_text)
    assert after_dry_payload["outcome"] == "planned"
    assert _legacy_migrate_items(after_dry_payload) == {}
    assert any(
        item["target"] == ".claude/./agents/protected.md"
        and item["disposition"] == "refuse"
        for item in after_dry_payload["items"]
    )
    assert (
        sorted(
            note
            for note in after_dry_payload["notes"]
            if note.startswith("legacy-preserved: ")
        )
        == blocked_notes
    )






