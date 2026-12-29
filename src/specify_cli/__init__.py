#!/usr/bin/env python3

"""
Specify CLI - Setup tool for Specify projects

Usage:
    uvx specify-cli.py init <project-name>
    uvx specify-cli.py init .
    uvx specify-cli.py init --here

Or install globally:
    uv tool install --from specify-cli.py specify-cli
    specify init <project-name>
    specify init .
    specify init --here
"""

import fnmatch
import hashlib
import json
import os
import platform
import posixpath
import re
import secrets
import shlex
import shutil
import ssl
import stat
import subprocess
import sys
import tempfile
import traceback
from contextlib import contextmanager
from datetime import datetime, timezone

# Check Python version
if sys.version_info < (3, 11, 5):
    sys.exit("Error: Specify CLI requires Python 3.11.5 or higher.")

# For cross-platform keyboard input
from pathlib import Path
from typing import AbstractSet, Dict, List, Optional, Set, Tuple

import httpx

# For cross-platform keyboard input
import readchar
import typer
from rich.align import Align
from rich.console import Console
from rich.live import Live
from rich.markup import escape
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.tree import Tree
from typer.core import TyperGroup

try:
    import truststore

    ssl_context = truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
except (ImportError, AttributeError):
    ssl_context = ssl.create_default_context()

client = httpx.Client(verify=ssl_context)

# Get the directory where this module is located
MODULE_DIR = Path(__file__).parent.resolve()


# Agent configuration with name, folder, install URL, and CLI tool requirement
AGENT_CONFIG = {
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

# ---------------------------------------------------------------------------
# Neutral agent metadata (Feature 044 — Agent Metadata Portability)
#
# Tool-agnostic metadata vocabulary for agent definitions. The frontmatter of
# every *.agent.md under agents/ and .specify/agents/{templates,instances}/
# MUST use only these keys (kebab-case). Per-tool field names are produced at
# render time by _AGENT_METADATA_MAPPING, never authored here.
#
# model-tier domain note (analyze U-1): `lite` is a documented tier on at
# least one supported tool and maps 1:1; `none` means "no model preference"
# and renders as field-omission via the unmapped-field policy (D3).
# ---------------------------------------------------------------------------

# key -> (value_domain, default, renders_to_tools)
# value_domain: None = any non-empty string; set = enumerated; "bool";
#               "int"; "str-list"
NEUTRAL_AGENT_METADATA_KEYS = {
    "name": (None, None, True),
    "description": (None, None, True),
    "user-invocable": ("bool", True, True),
    "disable-model-invocation": ("bool", False, True),
    "model-tier": (
        {"auto", "lite", "efficient", "performance", "ultimate", "none"},
        "auto",
        True,
    ),
    "capability-tools": ("str-list", [], True),
    "skills": ("str-list", [], True),
    "run-turn-budget": ("int", 10, True),
    "display-color": (None, None, True),
    # Framework assembly keys — never rendered to any tool (C-6).
    # `role-scope` is the team-domain counterpart of `capacity-scope`
    # (used by agent-team-supervisor-template.md); `project` marks
    # project-custom agents (agent-project-custom-template.md);
    # `team-scope` is the seat-provenance key on instances instantiated
    # by the create-team flow (which team a seat belongs to);
    # `sdd-invocation` (Feature 074 / slice 074a) is the agent half of the
    # two-half SDD invocation authorization: this entry owns its closed domain
    # and its default (the seat-side counterpart is owned by
    # skills/internal/create-team/references/create-mode.md, and
    # shared/definitions/sdd-routing-definitions.md cites this key set as the
    # value-domain owner rather than restating it).
    "supervisor": ("bool", False, False),
    "capacity-scope": (None, None, False),
    "role-scope": (None, None, False),
    "project": (None, None, False),
    "team-scope": (None, None, False),
    "sdd-invocation": ({"allowed", "forbidden"}, "forbidden", False),
}

NEUTRAL_AGENT_REQUIRED_KEYS = ("name", "description")

# Keys reserved for framework assembly; excluded from tool rendering (C-6).
NEUTRAL_AGENT_FRAMEWORK_KEYS = frozenset(
    {
        "supervisor",
        "capacity-scope",
        "role-scope",
        "project",
        "team-scope",
        "sdd-invocation",
    }
)

# Tool-dialect vocabulary forbidden anywhere in agent metadata (C-4).
FORBIDDEN_AGENT_METADATA_KEYS = frozenset(
    {
        "maxTurns",
        "disallowedTools",
        "timeoutMins",
        "mcpServers",
        "permissionMode",
        "background",
        "isolation",
        "tools",
        "color",
        "model",
    }
)


class AgentMetadataError(ValueError):
    """Structured agent metadata violation: file path + offending key(s)."""

    def __init__(self, path, message, keys=()):
        self.path = str(path)
        self.keys = tuple(keys)
        super().__init__(f"{path}: {message}")


def split_agent_frontmatter(text):
    """Split a frontmatter-bearing document into (frontmatter_lines, body).

    Shared by agent definitions and command templates. Frontmatter is the
    block between a leading '---' line and the next '---' line — a delimiter
    is a whole line, so a '---' inside a value never closes the block.
    Returns ([], text) when no frontmatter is present.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return [], text
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            return lines[1:idx], "\n".join(lines[idx + 1 :])
    return [], text


def _parse_agent_scalar(raw):
    value = raw.strip()
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [item.strip().strip("\"'") for item in inner.split(",")]
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    lowered = value.lower()
    if lowered in ("true", "false"):
        return lowered == "true"
    try:
        return int(value)
    except ValueError:
        return value


def parse_agent_frontmatter(frontmatter_lines):
    """Parse frontmatter lines into an ordered dict (stdlib-only subset).

    Supports `key: value` scalars, quoted strings, booleans, integers and
    inline lists. Nested/multi-line YAML constructs are out of scope for
    agent metadata and raise AgentMetadataError.
    """
    data = {}
    for line in frontmatter_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if line[:1] in (" ", "\t"):
            raise AgentMetadataError(
                "<frontmatter>",
                "nested/multi-line YAML is not supported in agent metadata: "
                f"{stripped!r}",
            )
        key, sep, value = stripped.partition(":")
        if not sep:
            raise AgentMetadataError(
                "<frontmatter>",
                f"malformed frontmatter line (missing ':'): {stripped!r}",
            )
        data[key.strip()] = _parse_agent_scalar(value)
    return data


def _check_agent_value_domain(key, value):
    domain, _default, _renders = NEUTRAL_AGENT_METADATA_KEYS[key]
    if domain == "bool":
        if not isinstance(value, bool):
            return f"key '{key}' expects a boolean, got {value!r}"
    elif domain == "int":
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            return f"key '{key}' expects a positive integer, got {value!r}"
    elif domain == "str-list":
        if not isinstance(value, list) or not all(
            isinstance(item, str) and item for item in value
        ):
            return f"key '{key}' expects a list of non-empty strings, got {value!r}"
    elif isinstance(domain, set):
        if value not in domain:
            allowed = "/".join(sorted(domain))
            return f"key '{key}' expects one of [{allowed}], got {value!r}"
    else:
        if not isinstance(value, str) or not value.strip():
            return f"key '{key}' expects a non-empty string, got {value!r}"
    return None


def validate_agent_metadata(path, text):
    """Validate one agent definition against the neutral metadata contract.

    Returns (metadata_dict, body). Raises AgentMetadataError for: missing
    frontmatter, out-of-set keys (C-1), forbidden dialect keys (C-4),
    non-kebab-case keys (C-3), missing required keys (C-2), domain
    violations, and placeholders inside the metadata block (C-7).
    """
    frontmatter_lines, body = split_agent_frontmatter(text)
    if not frontmatter_lines:
        raise AgentMetadataError(path, "missing frontmatter block")
    metadata = parse_agent_frontmatter(frontmatter_lines)

    unknown = sorted(set(metadata) - set(NEUTRAL_AGENT_METADATA_KEYS))
    if unknown:
        raise AgentMetadataError(
            path,
            "metadata keys outside the neutral set: " + ", ".join(unknown),
            keys=unknown,
        )
    kebab_violations = sorted(k for k in metadata if k != k.lower() or "_" in k)
    if kebab_violations:
        raise AgentMetadataError(
            path,
            "metadata keys must be kebab-case: " + ", ".join(kebab_violations),
            keys=kebab_violations,
        )
    missing = [k for k in NEUTRAL_AGENT_REQUIRED_KEYS if k not in metadata]
    if missing:
        raise AgentMetadataError(
            path, "missing required metadata keys: " + ", ".join(missing), keys=missing
        )
    for key, value in metadata.items():
        problem = _check_agent_value_domain(key, value)
        if problem:
            raise AgentMetadataError(path, problem, keys=(key,))
    placeholder_keys = sorted(
        k
        for k in frontmatter_lines
        if "{{" in k and "}}" in k
    )
    if placeholder_keys:
        raise AgentMetadataError(
            path,
            "unresolved placeholders in metadata block (authoring templates "
            "must not enter the render input)",
        )
    return metadata, body


def load_project_agent_definitions(project_path):
    """Collect validated agent definitions from the neutral source layers.

    Reads ``.specify/agents/templates/`` then ``.specify/agents/instances/``
    (instance wins on slug collision), validates every ``*.agent.md`` against
    the neutral metadata contract, and returns one record per definition:
    ``{"slug", "metadata", "body", "source"}`` sorted by slug. Any violation
    raises AgentMetadataError naming the offending file and key(s).
    """
    agents_root = Path(project_path) / ".specify" / "agents"
    collected = {}
    for layer in ("templates", "instances"):
        layer_dir = agents_root / layer
        if not layer_dir.is_dir():
            continue
        for entry in sorted(layer_dir.iterdir()):
            if not entry.is_file() or entry.suffix != ".md":
                continue
            if not entry.name.endswith(".agent.md"):
                continue
            slug = entry.name[: -len(".agent.md")]
            metadata, body = validate_agent_metadata(entry, entry.read_text())
            collected[slug] = {
                "slug": slug,
                "metadata": metadata,
                "body": body,
                "source": f"{layer}/{entry.name}",
            }
    return [collected[slug] for slug in sorted(collected)]


# ---------------------------------------------------------------------------
# Tool metadata mapping + renderer (Feature 044 — init-time distribution)
#
# unmapped-field policy (D3, contracts/tool-mapping.md M-5): a neutral field
# with no counterpart on the target tool is SKIPPED (never emitted) and
# reported per-agent in the init feedback; the policy applies identically to
# every tool. Provenance rows cite the official docs the field knowledge was
# verified from (FR-010); codex/hermes are annotated rows, not rendered.
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Tool value domains (contracts/tool-mapping.md M-6): a neutral value the
# target tool cannot parse MUST NOT be emitted. The shared Qoder render
# mapping treats `display-color` as unmapped (omitted) rather than emitting
# it, so no colour enum table is kept.
# ---------------------------------------------------------------------------


def _apply_agent_value_rule(rule, value):
    """Translate/validate one neutral value against its render rule's spec.

    Returns ``(value_to_emit, None)`` when the target tool accepts the value,
    or ``(None, reason)`` when it would not (M-6) — the caller then skips the
    field and counts it as an unmapped intent (M-5).

    Recognized spec keys (all optional; a rule carrying none of them passes
    values through unchanged, preserving every existing tool's behaviour):
      ``value_map``  — dict of neutral value → tool value (matched lowercase)
      ``value_enum`` — set of accepted final string values
      ``value_re``   — regex the final string value must fully match
      ``value_int``  — when True, the value must be a positive integer
    """
    if rule.get("value_int"):
        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            return None, f"{value!r} is not a positive integer"
        return value, None
    if not any(k in rule for k in ("value_map", "value_enum", "value_re")):
        return value, None
    text = value if isinstance(value, str) else str(value)
    value_map = rule.get("value_map")
    if value_map:
        mapped = value_map.get(text.strip().lower())
        if mapped is not None:
            return mapped, None
    value_enum = rule.get("value_enum")
    if value_enum and text in value_enum:
        return text, None
    value_re = rule.get("value_re")
    if value_re and re.fullmatch(value_re, text):
        return text, None
    return None, (
        f"{text!r} is outside the target tool's accepted domain "
        "(no translation, enum match, or pattern match)"
    )


_AGENT_METADATA_MAPPING = {
    "codex": {
        "mode": "annotated",
        "provenance": (
            "https://github.com/openai/codex (source: codex-rs/core/src/"
            "config/agent_roles.rs; official docs page unreachable at "
            "verification time)"
        ),
        "note": (
            "Codex agents are TOML files under the user-level config layer "
            "($CODEX_HOME/agents/), outside project scope — not rendered this "
            "round (FR-012)."
        ),
    },
    "qodercli": {
        "mode": "render",
        "target_dir": ".qoder/agents",
        "file_naming": "{slug}.agent.md",
        "fields": {
            "name": {"emit": "name"},
            "description": {"emit": "description"},
            "user-invocable": None,
            "disable-model-invocation": None,
            "model-tier": {"emit": "model"},
            "capability-tools": {"emit": "tools", "style": "list"},
            "skills": {"emit": "skills", "style": "list"},
            "run-turn-budget": None,
            "display-color": None,
        },
        "provenance": "https://docs.qoder.com/cli/subagent",
    },
    "deepseek-harness": {
        "mode": "annotated",
        "provenance": (
            "https://www.deepseek.com/en/harness/ (official product page, "
            "verified 2026-12-24)"
        ),
        "note": "未发现项目级 agent 定义文件约定 — 静默跳过 (FR-007).",
    },
    "hermes": {
        "mode": "annotated",
        "provenance": "https://hermes-agent.nousresearch.com/docs",
        "note": (
            "No documented project-level agent file convention — silent skip "
            "(FR-014)."
        ),
    },
    "qoder": {
        "mode": "annotated",
        "provenance": (
            "https://qoder.com/zh/qoder (official product page, verified "
            "2026-12-24)"
        ),
        "note": (
            "未发现项目级 agent 定义文件约定；Qoder Desktop manages agents in "
            "the in-app Settings > Agent surface (FR-011)."
        ),
    },
    "qoder-ide": {
        "mode": "render",
        "target_dir": ".qoder/agents",
        "file_naming": "{slug}.agent.md",
        "fields": {
            "name": {"emit": "name"},
            "description": {"emit": "description"},
            "user-invocable": None,
            "disable-model-invocation": None,
            "model-tier": {"emit": "model"},
            "capability-tools": {"emit": "tools", "style": "list"},
            "skills": {"emit": "skills", "style": "list"},
            "run-turn-budget": None,
            "display-color": None,
        },
        "provenance": "https://docs.qoder.com/extensions/subagent",
    },
}

_AGENT_MANIFEST_NAME = ".render-manifest.json"
_AGENT_BACKUP_DIR = ".backups"


def _format_agent_frontmatter_value(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, list):
        return "[" + ", ".join(value) + "]"
    text = str(value)
    if any(ch in text for ch in ":#{}[]") or text != text.strip():
        return '"' + text.replace('"', "'") + '"'
    return text


# --------------------------------------------------------------------------
# framework source provenance (043-init-commit-stamp)
#
# The grammar, resolution, and timestamp live in specify_cli._provenance
# (stdlib-only so the hatchling build hook can load them in the build
# environment); this module re-exports the SAME objects and binds them to
# MODULE_DIR.
# --------------------------------------------------------------------------

from . import _provenance as _provenance

_probe_head_commit = _provenance._probe_head_commit
_read_embedded_source_commit = _provenance._read_embedded_source_commit
_SOURCE_COMMIT_FILENAME = _provenance._SOURCE_COMMIT_FILENAME
_utc_compact_stamp = _provenance.utc_compact_stamp


def resolve_source_commit():
    """Module-dir-bound wrapper (043 contract §C-2) — see _provenance."""
    return _provenance.resolve_source_commit(MODULE_DIR)


def write_source_stamp(project_path) -> bool:
    """Write the framework source stamp (043 contract source-stamp-write):
    `<project>/.specify/source.json` = {framework, commit, [reason],
    stamped_at}, a full overwrite on every init (refresh leaves no stale id).
    Stamping is an incidental record, never a gate: any failure warns on the
    console and returns False — it MUST NOT fail init."""
    try:
        resolved = resolve_source_commit()
        payload = {"framework": "spec-kit",
                   "commit": resolved["commit"],
                   "stamped_at": _utc_compact_stamp()}
        if resolved["commit"] is None:
            payload["commit"] = "unavailable"
            payload["reason"] = resolved["reason"] or "source commit unresolvable"
        specify_dir = Path(project_path) / ".specify"
        specify_dir.mkdir(parents=True, exist_ok=True)
        (specify_dir / "source.json").write_text(
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8")
        return True
    except OSError as exc:
        console.print(
            f"[yellow]Warning:[/yellow] Source stamp not written: {escape(str(exc))}")
        return False


def _agent_file_sha256(path):
    import hashlib

    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def render_agents_for_tool(project_path, tool, tracker=None):
    """Render validated agent definitions into the target tool's agent dir.

    Real files only (no symlinks). Semantics: instance beats template
    (load order), drift detection via the render manifest (modified outputs
    are backed up before overwrite), stale outputs pruned, user assets
    untouched, legacy per-file/whole-dir symlinks replaced (migration).
    Returns stats: {"tool", "rendered", "backups", "unmapped"}.
    """
    project_path = Path(project_path)
    if tool not in AGENT_CONFIG:
        raise KeyError(tool)
    if project_path.name == ".specify":
        raise AgentMetadataError(
            project_path,
            "project path must not be a .specify runtime dir (rendering into it "
            "nests the framework tree)",
        )
    stats = {"tool": tool, "rendered": 0, "backups": [], "unmapped": {}}
    row = _AGENT_METADATA_MAPPING.get(tool)
    if not row or row["mode"] != "render":
        return stats

    definitions = load_project_agent_definitions(project_path)
    target_dir = project_path / row["target_dir"]

    # Legacy migration: a whole-dir symlink at the target is removed first,
    # then every legacy per-file symlink in the dir (even dangling ones whose
    # source slug is gone) — real files are left for drift handling below.
    if target_dir.is_symlink():
        target_dir.unlink()
    target_dir.mkdir(parents=True, exist_ok=True)
    for entry in sorted(target_dir.iterdir()):
        if entry.is_symlink():
            entry.unlink()

    manifest_path = project_path / ".specify" / "agents" / _AGENT_MANIFEST_NAME
    manifest = {"version": 1, "tool": tool, "rendered_at": "", "entries": {}}
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text())
        except (ValueError, OSError):
            pass
    previous_entries = dict(manifest.get("entries", {}))
    new_entries = {}

    def _backup(rel_path, target_file):
        backup_root = (
            project_path / ".specify" / "agents" / _AGENT_BACKUP_DIR / tool
        )
        backup_root.mkdir(parents=True, exist_ok=True)
        backup_path = backup_root / (
            f"{target_file.stem}.{_utc_compact_stamp()}{target_file.suffix}"
        )
        shutil.copy2(target_file, backup_path)
        stats["backups"].append(str(backup_path))

    for definition in definitions:
        slug = definition["slug"]
        metadata = definition["metadata"]
        out_lines = ["---"]
        if row.get("mode_from_invocability") and not metadata.get(
            "user-invocable", True
        ):
            out_lines.append("mode: subagent")
        for key in NEUTRAL_AGENT_METADATA_KEYS:
            if key not in metadata or key not in row["fields"]:
                continue
            rule = row["fields"][key]
            if rule is None:
                if key == "name" and row.get("omit_name"):
                    continue  # carried by the filename, not an unmapped intent
                if key in metadata and NEUTRAL_AGENT_METADATA_KEYS[key][2]:
                    stats["unmapped"].setdefault(slug, []).append(key)
                continue
            value = metadata[key]
            style = rule.get("style")
            if style == "comma-string":
                if not isinstance(value, list):
                    continue
                out_lines.append(f"{rule['emit']}: " + ", ".join(value))
            else:
                value, problem = _apply_agent_value_rule(rule, value)
                if problem:
                    # M-6: never emit a value the target tool would reject —
                    # skip the field and count it as an unmapped intent (M-5).
                    stats["unmapped"].setdefault(slug, []).append(key)
                    continue
                out_lines.append(
                    f"{rule['emit']}: {_format_agent_frontmatter_value(value)}"
                )
        out_lines.append("---")
        body = rewrite_paths(definition["body"].lstrip("\n"))
        content = "\n".join(out_lines) + "\n" + body
        if not content.endswith("\n"):
            content += "\n"

        filename = row["file_naming"].format(slug=slug)
        target_file = target_dir / filename
        rel_path = f"{row['target_dir']}/{filename}"

        if target_file.is_symlink():
            target_file.unlink()  # legacy per-file link → replaced by render
        elif target_file.exists():
            previous = previous_entries.get(rel_path)
            if previous and previous.get("sha256") != _agent_file_sha256(target_file):
                _backup(rel_path, target_file)
        target_file.write_text(content)
        new_entries[rel_path] = {
            "source": definition["source"],
            "sha256": _agent_file_sha256(target_file),
        }
        stats["rendered"] += 1

    # Prune stale outputs (source removed) — scoped to THIS tool's target
    # dir; other tools' entries are carried forward untouched (R-7).
    scope_prefix = row["target_dir"] + "/"
    carried_entries = {
        rel_path: entry
        for rel_path, entry in previous_entries.items()
        if not rel_path.startswith(scope_prefix)
    }
    for rel_path, entry in previous_entries.items():
        if rel_path in new_entries or not rel_path.startswith(scope_prefix):
            continue
        if _workspace_target_rejection(project_path, rel_path) is not None:
            continue
        stale = project_path / rel_path
        if stale.is_symlink():
            stale.unlink()
        elif stale.exists():
            if entry.get("sha256") != _agent_file_sha256(stale):
                _backup(rel_path, stale)
            stale.unlink()

    manifest = {
        "version": 1,
        "tool": tool,
        "rendered_at": _utc_compact_stamp(),
        "entries": {**carried_entries, **new_entries},
    }
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False))

    stats["unmapped"] = {
        slug: sorted(set(keys)) for slug, keys in stats["unmapped"].items()
    }

    if tracker:
        tracker.complete(
            "local-templates",
            f"rendered {stats['rendered']} agents for {tool} "
            f"({len(stats['backups'])} backups)",
        )
    return stats


# ---------------------------------------------------------------------------
# Assistant support profile helpers (Feature 022)
# ---------------------------------------------------------------------------

# Official assistant keys – the canonical list for this feature.
_OFFICIAL_ASSISTANT_KEYS = [
    "codex",
    "qodercli",
    "deepseek-harness",
    "hermes",
    "qoder",
    "qoder-ide",
]

# Assistant → command output directory mapping (relative to project root)
_ASSISTANT_COMMAND_DIRS = {
    "codex": ".codex/commands",
    "qodercli": ".qoder/commands",
    "deepseek-harness": ".dsh/skills",
    "hermes": ".hermes/commands",
    "qoder": ".qoder/commands",
    "qoder-ide": ".qoder/commands",
}

# Assistant → file extension for generated command files
_ASSISTANT_EXTENSIONS = {
    "codex": "md",
    "qodercli": "md",
    "deepseek-harness": "SKILL.md",
    "hermes": "md",
    "qoder": "md",
    "qoder-ide": "md",
}

# Assistants whose generated command files carry YAML frontmatter with a
# `description` field (shown in the tool's slash-command palette). Qoder
# documents `description` as a required field of `.qoder/commands/*.md`.
_ASSISTANT_COMMAND_FRONTMATTER = {"qoder", "qodercli", "qoder-ide"}

# Assistant → argument format placeholder
_ASSISTANT_ARG_FORMATS = {
    "codex": "$ARGUMENTS",
    "qodercli": "$ARGUMENTS",
    "deepseek-harness": None,
    "hermes": "$ARGUMENTS",
    "qoder": "$ARGUMENTS",
    "qoder-ide": "$ARGUMENTS",
}

# ---------------------------------------------------------------------------
# Obsolete framework artifacts (structural cleanup on init/upgrade)
#
# These names are derived from Git history: framework-owned skills, commands, and
# top-level templates that were renamed, consolidated, or removed across versions.
# On init/upgrade the additive copytree (dirs_exist_ok=True) never deletes stale
# files, so an upgraded workspace accumulates old structure. cleanup_obsolete_
# framework_assets() removes ONLY these enumerated, framework-owned artifacts —
# never user-authored skills, commands, or templates.
#
# NOTE: the names below are historical, framework-owned identifiers that are
# named here solely so init can DELETE them. Legacy-reference guardrail tests
# treat the region between the OBSOLETE-ASSET-REGISTRY markers as sanctioned
# (it is a removal manifest, not a live dependency).
# ---------------------------------------------------------------------------
# OBSOLETE-ASSET-REGISTRY:START

# Skill directories that once shipped but were renamed/consolidated/removed.
# (agent-setup→cli-setup→agent-cli-setup→manage-agents;
# docx/pdf/pptx/xlsx-utils→document-utils;
# export-session→archive-session; extension-e2e-test→browser-extension;
# mysql/postgres-utils→database-utils;
# playwright-utils/web-test→browser-utils; organize-agents→create-team;
# thought-experiment-verifier→the pre-078 coaching skill name (renamed again by
#   Feature 078 — 078-coaching-skills);
# manage-project→visualize-project→summarize-project;
# sdd-workflow→shared/workflow;
# draw-{d3js,drawio,echarts,excalidraw,mermaid,plantuml}→draw-diagram
#   (six engine skills became internal engine layers under
#    draw-diagram/references/types/<engine>/; see that skill's
#    references/merge-provenance.md for the capability-inheritance record);
# mcp-creator/refresh-mcp-tools/notebooklm-utils/theme-creator removed).
_OBSOLETE_SKILLS = (
    "agent-cli-setup",
    "agent-setup",
    "cli-setup",
    "docx-utils",
    "draw-d3js",
    "draw-drawio",
    "draw-echarts",
    "draw-excalidraw",
    "draw-mermaid",
    "draw-plantuml",
    "export-session",
    "extension-e2e-test",
    "git-fleet",
    "git-server-init",
    "git-submodule-edit",
    "git-workflow",
    "manage-project",
    "mcp-creator",
    "mysql-utils",
    "notebooklm-utils",
    "organize-agents",
    "pdf-utils",
    "playwright-utils",
    "postgres-utils",
    "pptx-utils",
    "refresh-mcp-tools",
    "sdd-workflow",
    "skill-creator",
    "theme-creator",
    "think-skills",
    "thought-experiment-verifier",
    "visualize-project",
    "web-test",
    "xlsx-utils",
)

# Files a skill once shipped but no longer owns, relative to .specify/skills/.
# (Hugo mount-mode scaffolder + reference + asset templates moved
# create-docs → create-pages when presentation was decoupled from structure;
# create-pages/scripts/scaffold.sh → scaffold-ci.sh when rendering and hosting
# were split into separate stages; create-team's four team presets
# skills-arena/workspace-cluster/artifact-optimizer/process-monitor were
# consolidated into capability-arena.md + project-cluster.md.)
_OBSOLETE_SKILL_FILES = (
    "create-docs/scripts/scaffold-hugo.py",
    "create-docs/references/hugo-site.md",
    "create-docs/assets/hugo/hugo.toml.tmpl",
    "create-docs/assets/hugo/dotgitignore",
    "create-docs/assets/hugo/layouts/index.html",
    "create-docs/assets/hugo/layouts/_default/baseof.html",
    "create-docs/assets/hugo/layouts/_default/list.html",
    "create-docs/assets/hugo/layouts/_default/single.html",
    "create-docs/assets/hugo/layouts/_default/_markup/render-link.html",
    "create-docs/assets/hugo/layouts/_default/_markup/render-image.html",
    "create-docs/assets/hugo/static/css/site.css",
    "create-pages/scripts/scaffold.sh",
    "create-team/templates/teams/skills-arena.md",
    "create-team/templates/teams/workspace-cluster.md",
    "create-team/templates/teams/artifact-optimizer.md",
    "create-team/templates/teams/process-monitor.md",
)

# Command stems that were renamed or removed (specify→requirements; converge,
# mcpcall, taskstoissues removed). Generated command files are named
# ``speckit.<stem>.<ext>`` per agent, plus ``<stem>.md`` in the fallback
# .specify/templates/commands directory.
_OBSOLETE_COMMANDS = (
    "converge",
    "mcpcall",
    "specify",
    "taskstoissues",
)

# Top-level template files that were renamed, moved into skill directories, or
# removed and therefore no longer ship at .specify/templates/<file>.
_OBSOLETE_TEMPLATES = (
    "agent-ask-template.md",
    "agent-common-template.md",
    "agent-explore-template.md",
    "agent-file-template.md",
    "agent-knowledge-template.md",
    "agent-plan-template.md",
    "agent-research-template.md",
    "agent-role-knowledge-manager-template.md",
    "agent-role-module-designer-template.md",
    "agent-role-qa-engineer-template.md",
    "agent-role-requirements-analyst-template.md",
    "agent-role-system-designer-template.md",
    "agent-role-test-engineer-template.md",
    "agent-subrole-evaluator-template.md",
    "agent-subrole-executor-template.md",
    "agent-subrole-improver-template.md",
    "agent-supervision-delegation.md",
    "agent-triad-orchestration-template.md",
    "consitution-template.md",
    "feature-template.md",
    "mcptool-template.md",
    "spec-template.md",
    "tool-mcp-call-template.md",
    "tool-project-script-template.md",
    "tool-shell-function-template.md",
    "tool-system-binary-template.md",
    "tool-webhook-template.md",
)

# Removed assistant products retired by the support-set rebalance (Feature 138).
_REMOVED_ASSISTANT_KEYS = ("claude", "copilot", "opencode")

# Legacy command surfaces of removed products: (directory, filename pattern).
_LEGACY_COMMAND_LAYOUTS = (
    (".claude/commands", "speckit.{stem}.md"),
    (".github/prompts", "speckit.{stem}.prompt.md"),
    (".opencode/command", "speckit.{stem}.md"),
)

# Legacy compatibility aliases of removed products → canonical runtime targets.
_LEGACY_COMPAT_SYMLINKS = {
    "CLAUDE.md": ".specify/instructions.md",
    ".claude/project_rules.md": ".specify/instructions.md",
    ".github/copilot-instructions.md": ".specify/instructions.md",
    ".opencode/instructions.md": ".specify/instructions.md",
    ".github/skills": ".specify/skills",
    ".claude/skills": ".specify/skills",
    ".opencode/skills": ".specify/skills",
}

# Legacy candidate decision closed domains (Feature 140).
_LEGACY_ASSET_KINDS = (
    "removed-command",
    "removed-compat-symlink",
    "removed-ignore-file",
    "removed-rendered-agent",
    "removed-legacy-agent-symlink",
    "removed-unregistered-agent-render",
    "removed-compat-alias-file",
)

# Preserved/conflict reasons (Feature 140).
_LEGACY_PRESERVE_REASONS = (
    "digest-mismatch",
    "manifest-hash-mismatch",
    "symlink-target-mismatch",
    "wrong-type",
    "unregistered-agent-slug",
)

# Framework agent template slug roster: union of all historical
# .specify/agents/templates/*.agent.md filenames (28 slugs, alphabetical).
_FRAMEWORK_AGENT_TEMPLATE_SLUGS = (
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

# Removed-product agent directory layouts: (directory, render suffix).
_LEGACY_AGENT_DIR_LAYOUTS = (
    (".claude/agents/", ".md"),
    (".github/agents/", ".agent.md"),
    (".opencode/agents/", ".md"),
)

# Manifest-registered rendered agent directories owned by removed products.
_LEGACY_RENDERED_AGENT_DIRS = tuple(
    directory for directory, _suffix in _LEGACY_AGENT_DIR_LAYOUTS
)

# Retired ignore template digests by path family:
# .claudeignore: 9c5b6398f base template and 29cfe0f4b (2026-05-14 first
#   template, before 45d2ffdd9); .copilotignore: a3052a81d (2025-10-30) and
#   67d96a5c7 (2026-01-29, 9c5b content).
_OBSOLETE_IGNORE_SHA256 = {
    ".claudeignore": (
        "a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8",
        "b3f7e23d845c38f47a4fc92b62ce5393a7f86e72b85048e624c096ac608cdb55",
    ),
    ".copilotignore": (
        "c6e084bf6a2e5959e86ccfd53adee5ad0376e2480743f5130ea3163247295590",
        "d8649c3f2027ba42c66152d1a8b673db018c1e79971be72952274cf518ff8c04",
    ),
}

# Plain-file instruction aliases derived from the compat symlink targets.
_LEGACY_COMPAT_ALIAS_FILE_PATHS = tuple(
    rel
    for rel, target in _LEGACY_COMPAT_SYMLINKS.items()
    if target == ".specify/instructions.md"
)

# Removed product root directories eligible for empty-ancestor prune.
_LEGACY_PRODUCT_ROOT_DIRS = (".claude", ".github", ".opencode")
# OBSOLETE-ASSET-REGISTRY:END

# ---------------------------------------------------------------------------
# Framework-owned INTERNAL skills (structural migration on init/upgrade)
#
# The runtime layering contract (layer introduced 2026-10) nests framework-internal
# skills at .specify/skills/internal/<name>/ so they stay invisible to the client's
# flat discovery surface while /speckit.* workflows consume them by explicit path.
# Installs that predate the layer carry these same skills FLAT at
# .specify/skills/<name>/; migrate_flat_internal_skills() relocates them on upgrade.
#
# NOTE: this is a MIGRATION manifest, NOT a removal manifest — names here are moved
# (never deleted), and it is deliberately kept OUTSIDE the OBSOLETE-ASSET-REGISTRY
# markers above (that region is the sanctioned removal list). Every name is a
# CURRENT, framework-owned internal skill; external framework skills and
# user-authored skills are never listed and never touched. The roster mirrors the
# skills/internal/ source layer.
# ---------------------------------------------------------------------------
_FRAMEWORK_INTERNAL_SKILLS = (
    "archive-session",
    "code-review",
    "collect-evidence",
    "create-agent",
    "create-team",
    "create-tools",
    "improve-agent",
    "improve-team",
    "improve-tools",
    "manage-agents",
    "memory-recall",
    "memory-record",
    "self-improvement",
    "summarize-project",
)

# Skills symlink assistants (those that need .<agent>/skills → .specify/skills link)
_SKILLS_SYMLINK_ASSISTANTS = {
    "codex",
    "hermes",
    "qoder",
    "qodercli",
    "qoder-ide",
}

# Assistant → support tier classification
# Tier 1 = common CLI-form AI tools; Tier 2 = non-CLI-form tools (IDE-based / platform agents)
_ASSISTANT_TIERS = {
    "codex": "tier1",
    "qodercli": "tier1",
    "deepseek-harness": "tier2",
    "hermes": "tier2",
    "qoder": "tier2",
    "qoder-ide": "tier2",
}


def get_official_assistants() -> List[str]:
    """Return the ordered list of officially supported assistant keys."""
    return list(_OFFICIAL_ASSISTANT_KEYS)


def get_assistant_profile(key: str) -> dict:
    """Return the full assistant profile dict or raise KeyError."""
    if key not in AGENT_CONFIG:
        raise KeyError(key)
    config = AGENT_CONFIG[key]
    return {
        "key": key,
        "name": config["name"],
        "folder": config["folder"],
        "install_url": config["install_url"],
        "requires_cli": config["requires_cli"],
        "tier": _ASSISTANT_TIERS[key],
        "command_directory": _ASSISTANT_COMMAND_DIRS[key],
        "command_format": _ASSISTANT_EXTENSIONS[key],
        "arg_format": _ASSISTANT_ARG_FORMATS[key],
        "skills_symlink": key in _SKILLS_SYMLINK_ASSISTANTS,
        "officially_supported": key in _OFFICIAL_ASSISTANT_KEYS,
    }


def _official_assistant_list_literal() -> str:
    return ", ".join(_OFFICIAL_ASSISTANT_KEYS)


def _classify_assistant_value(value: str) -> str:
    """Classify one input value for the support-set rejection message."""
    if value in _REMOVED_ASSISTANT_KEYS:
        return "removed"
    if value not in AGENT_CONFIG:
        return "unknown"
    row = _AGENT_METADATA_MAPPING.get(value) or {}
    if row.get("mode") == "render":
        return "render"
    return "annotated"


def _assistant_rejection_message(value: str, *, legal_render: bool = False) -> str:
    classification = _classify_assistant_value(value)
    if legal_render:
        legal = [
            key
            for key in _OFFICIAL_ASSISTANT_KEYS
            if (_AGENT_METADATA_MAPPING.get(key) or {}).get("mode") == "render"
        ]
        if classification == "annotated":
            reason = "is annotated non-render"
        else:
            reason = f"is {classification}"
        return (
            f"Invalid render-agents --ai value {value!r}: {reason}.\n"
            f"Official assistants:\n{_official_assistant_list_literal()}\n"
            f"Legal render values: {', '.join(legal)}"
        )
    reason = "was removed" if classification == "removed" else "is unknown"
    return (
        f"Invalid AI assistant {value!r}: {reason}.\n"
        f"Supported assistants:\n{_official_assistant_list_literal()}"
    )


class InitializationResultSummary:
    """Structured summary of an initialization or refresh operation."""

    def __init__(self):
        self.created: List[str] = []
        self.reused: List[str] = []
        self.skipped: List[str] = []
        self.preserved: List[str] = []
        self.conflicts: List[str] = []
        self.attention_required: List[str] = []
        self.configured_assistants: List[str] = []
        self.assistant_tiers: Dict[str, str] = {}

    def add_created(self, *paths: str):
        self.created.extend(paths)

    def add_reused(self, *paths: str):
        self.reused.extend(paths)

    def add_skipped(self, *paths: str):
        self.skipped.extend(paths)

    def add_preserved(self, *paths: str):
        self.preserved.extend(paths)

    def add_conflict(self, *paths: str):
        self.conflicts.extend(paths)

    def add_attention(self, *msgs: str):
        self.attention_required.extend(msgs)

    def set_configured_assistants(self, assistants: List[str]):
        self.configured_assistants = list(assistants)
        self.assistant_tiers = {k: _ASSISTANT_TIERS.get(k, "tier2") for k in assistants}

    def is_empty(self) -> bool:
        """Return True when no operation touched any asset."""
        return not any(
            [
                self.created,
                self.reused,
                self.skipped,
                self.preserved,
                self.conflicts,
                self.attention_required,
            ]
        )

    def to_dict(self) -> dict:
        return {
            "created": list(self.created),
            "reused": list(self.reused),
            "skipped": list(self.skipped),
            "preserved": list(self.preserved),
            "conflicts": list(self.conflicts),
            "attention_required": list(self.attention_required),
            "configured_assistants": list(self.configured_assistants),
            "assistant_tiers": dict(self.assistant_tiers),
        }

    def render_rich(self) -> str:
        """Return a rich-formatted summary string suitable for console output."""
        lines = []
        if self.created:
            lines.append(f"[green]Created:[/green] {', '.join(self.created)}")
        if self.reused:
            lines.append(f"[dim]Reused:[/dim] {', '.join(self.reused)}")
        if self.skipped:
            lines.append(f"[yellow]Skipped:[/yellow] {', '.join(self.skipped)}")
        if self.preserved:
            lines.append(f"[cyan]Preserved:[/cyan] {', '.join(self.preserved)}")
        if self.conflicts:
            lines.append(f"[red]Conflicts:[/red] {', '.join(self.conflicts)}")
        if self.attention_required:
            lines.append(
                f"[yellow]Attention required:[/yellow] {'; '.join(self.attention_required)}"
            )
        if self.configured_assistants:
            labeled = []
            for a in self.configured_assistants:
                tier = self.assistant_tiers.get(a, "")
                label = (
                    " (Tier 1)"
                    if tier == "tier1"
                    else " (Tier 2)"
                    if tier == "tier2"
                    else ""
                )
                labeled.append(f"{a}{label}")
            lines.append(f"[green]Configured assistants:[/green] {', '.join(labeled)}")
        return "\n".join(lines)


# ---------------------------------------------------------------------------
# Core workspace asset preservation helpers
# ---------------------------------------------------------------------------

# Paths under project/.specify/ that constitute the shared core and should
# be preserved when they already exist.
_CORE_SPECIFY_ASSETS = [
    ".specify/session",
    ".specify/knowledge",
    ".specify/templates",
    ".specify/scripts",
    ".specify/skills",
    ".specify/agents",
    ".specify/shared",
    ".specify/instructions.md",
]


# ---------------------------------------------------------------------------
# Runtime store layout (Feature 105) — the one machine owner, read through the
# declaration layer. No second roster and no retired-root literal lives here.
# ---------------------------------------------------------------------------
STORE_LAYOUT_FACT = "runtime-store-layout"


def _declaration_reader_module():
    """The shared declaration reader shipped beside this module, or None."""
    here = Path(__file__).resolve().parent
    candidates = (
        here / "scripts" / "python",               # installed package layout
        here.parent.parent / "scripts" / "python",  # source checkout layout
    )
    for engine_dir in candidates:
        if not (engine_dir / "declaration_reader.py").is_file():
            continue
        if str(engine_dir) not in sys.path:
            sys.path.insert(0, str(engine_dir))
        import declaration_reader

        return declaration_reader
    return None


def store_layout():
    """`(statement, label)` for the store layout fact; `({}, label)` on a degraded read."""
    reader = _declaration_reader_module()
    if reader is None:
        return {}, "declaration-absent: " + STORE_LAYOUT_FACT
    try:
        body = reader.load_fact(
            reader.find_repo(Path(reader.__file__).resolve()), STORE_LAYOUT_FACT
        )["body"]
    except reader.DeclarationError:
        return {}, reader.absent_label(STORE_LAYOUT_FACT)
    statement = body.get("statement")
    if not isinstance(statement, dict) or not isinstance(statement.get("stores"), dict):
        return {}, reader.absent_label(STORE_LAYOUT_FACT)
    return statement, None


def seeded_store_names(statement=None) -> List[str]:
    """The store names `specify init` seeds, in declaration order (FR-017 / C-7)."""
    if statement is None:
        statement, _label = store_layout()
    stores = statement.get("stores") or {}
    return [
        name
        for name, entry in stores.items()
        if isinstance(entry, dict)
        and str(entry.get("seeded", "")).strip().lower() == "true"
    ]


def core_asset_relpaths() -> List[str]:
    """Return the list of relative paths considered core workspace assets."""
    return list(_CORE_SPECIFY_ASSETS)


def is_core_asset_initialized(project_path: Path, rel_path: str) -> bool:
    """Return True if the core asset already exists in the workspace."""
    return (project_path / rel_path).exists()


def detect_initialized_core_assets(project_path: Path) -> List[str]:
    """Return the list of core asset relpaths that already exist."""
    return [
        p for p in _CORE_SPECIFY_ASSETS if is_core_asset_initialized(project_path, p)
    ]


def detect_configured_assistants(project_path: Path) -> List[str]:
    """Detect which assistants appear to be configured in the workspace."""
    configured = []
    for key in _OFFICIAL_ASSISTANT_KEYS:
        profile = get_assistant_profile(key)
        folder = profile.get("folder", "")
        if folder and (project_path / folder).exists():
            configured.append(key)
    return configured


# ---------------------------------------------------------------------------
# Assistant command coverage helpers
# ---------------------------------------------------------------------------


def get_canonical_command_stems() -> List[str]:
    """Return the sorted list of canonical command template stems found on disk."""
    resource_path = get_resource_path()
    if not resource_path:
        return []
    commands_dir = resource_path / "templates" / "commands"
    if not commands_dir.exists():
        return []
    return sorted(f.stem for f in commands_dir.glob("*.md") if f.is_file())


def get_assistant_generated_commands(
    project_path: Path, assistant_key: str
) -> List[str]:
    """Return the sorted list of generated speckit.* command stems for an assistant."""
    dir_rel = _ASSISTANT_COMMAND_DIRS.get(assistant_key, "")
    if not dir_rel:
        return []
    output_dir = project_path / dir_rel
    if not output_dir.exists():
        return []
    if _ASSISTANT_EXTENSIONS.get(assistant_key) == "SKILL.md":
        stems = set()
        for entry in output_dir.iterdir():
            if (
                entry.is_dir()
                and entry.name.startswith("speckit-")
                and (entry / "SKILL.md").is_file()
            ):
                stems.add(entry.name[len("speckit-") :])
        return sorted(stems)
    stems = set()
    for f in output_dir.iterdir():
        if f.is_file() and f.name.startswith("speckit."):
            stem = f.name.replace("speckit.", "", 1)
            # Strip extension
            for ext in [".prompt.md", ".md", ".toml"]:
                if stem.endswith(ext):
                    stem = stem[: -len(ext)]
                    break
            stems.add(stem)
    return sorted(stems)


def compute_command_coverage(project_path: Path, assistant_key: str) -> dict:
    """Return {canonical, generated, missing, coverage_pct} for an assistant."""
    canonical = get_canonical_command_stems()
    generated = get_assistant_generated_commands(project_path, assistant_key)
    generated_set = set(generated)
    canonical_set = set(canonical)
    missing = sorted(canonical_set - generated_set)
    coverage_pct = (
        round(100.0 * len(canonical_set & generated_set) / len(canonical_set), 1)
        if canonical_set
        else 100.0
    )
    return {
        "canonical": canonical,
        "generated": generated,
        "missing": missing,
        "coverage_pct": coverage_pct,
    }


_CAPABILITY_DIMENSIONS = [
    "initialization",
    "command_templates",
    "instructions",
    "ignore_config",
    "skills_symlink",
    "refresh_protection",
]

_IGNORE_FILE_MAP = {
    "codex": ".codexignore",
}

_INSTRUCTIONS_FILE_MAP = {
    "codex": "AGENTS.md",
    "qodercli": "AGENTS.md",
    "deepseek-harness": "AGENTS.md",
    "hermes": "HERMES.md",
    "qoder-ide": "AGENTS.md",
}


def _check_initialization(project_path: Path, tool_key: str) -> str:
    profile = get_assistant_profile(tool_key)
    folder = profile.get("folder", "")
    if folder and (project_path / folder).exists():
        return "pass"
    return "fail"


def _check_command_templates(project_path: Path, tool_key: str) -> str:
    coverage = compute_command_coverage(project_path, tool_key)
    if coverage["coverage_pct"] == 100.0:
        return "pass"
    return "fail"


def _check_instructions(project_path: Path, tool_key: str) -> str:
    instr_file = _INSTRUCTIONS_FILE_MAP.get(tool_key)
    if not instr_file:
        return "missing"
    if (project_path / instr_file).exists():
        return "pass"
    return "fail"


def _check_ignore_config(project_path: Path, tool_key: str) -> str:
    ignore_file = _IGNORE_FILE_MAP.get(tool_key)
    if not ignore_file:
        return "missing"
    if (project_path / ignore_file).exists():
        return "pass"
    return "fail"


def _check_skills_symlink(project_path: Path, tool_key: str) -> str:
    if tool_key not in _SKILLS_SYMLINK_ASSISTANTS:
        return "missing"
    profile = get_assistant_profile(tool_key)
    folder = profile.get("folder", "")
    if not folder:
        return "fail"
    skills_path = project_path / folder / "skills"
    if skills_path.exists():
        return "pass"
    return "fail"


def _check_refresh_protection(project_path: Path, tool_key: str) -> str:
    specify_dir = project_path / ".specify"
    if not specify_dir.exists():
        return "missing"
    core_assets = detect_initialized_core_assets(project_path)
    if core_assets:
        return "pass"
    return "fail"


_DIMENSION_CHECKERS = {
    "initialization": _check_initialization,
    "command_templates": _check_command_templates,
    "instructions": _check_instructions,
    "ignore_config": _check_ignore_config,
    "skills_symlink": _check_skills_symlink,
    "refresh_protection": _check_refresh_protection,
}


def audit_tool_dimension(project_path: Path, tool_key: str, dimension: str) -> str:
    checker = _DIMENSION_CHECKERS.get(dimension)
    if not checker:
        return "missing"
    return checker(project_path, tool_key)


def audit_capability_matrix(project_path: Path) -> dict:
    entries = []
    for tool_key in _OFFICIAL_ASSISTANT_KEYS:
        for dimension in _CAPABILITY_DIMENSIONS:
            status = audit_tool_dimension(project_path, tool_key, dimension)
            entries.append(
                {
                    "tool_key": tool_key,
                    "dimension": dimension,
                    "status": status,
                }
            )

    tier1_entries = [
        e for e in entries if _ASSISTANT_TIERS.get(e["tool_key"]) == "tier1"
    ]
    tier2_entries = [
        e for e in entries if _ASSISTANT_TIERS.get(e["tool_key"]) == "tier2"
    ]

    tier1_pass = sum(1 for e in tier1_entries if e["status"] == "pass")
    tier2_pass = sum(1 for e in tier2_entries if e["status"] == "pass")

    tier1_rate = (
        round(100.0 * tier1_pass / len(tier1_entries), 1) if tier1_entries else 0.0
    )
    tier2_rate = (
        round(100.0 * tier2_pass / len(tier2_entries), 1) if tier2_entries else 0.0
    )

    return {
        "entries": entries,
        "summary": {
            "tier1_pass_rate": tier1_rate,
            "tier2_pass_rate": tier2_rate,
        },
    }


SCRIPT_TYPE_CHOICES = {"sh": "POSIX Shell (bash/zsh)"}


BANNER = """
███████╗██████╗ ███████╗ ██████╗██╗███████╗██╗   ██╗
██╔════╝██╔══██╗██╔════╝██╔════╝██║██╔════╝╚██╗ ██╔╝
███████╗██████╔╝█████╗  ██║     ██║█████╗   ╚████╔╝ 
╚════██║██╔═══╝ ██╔══╝  ██║     ██║██╔══╝    ╚██╔╝  
███████║██║     ███████╗╚██████╗██║██║        ██║   
╚══════╝╚═╝     ╚══════╝ ╚═════╝╚═╝╚═╝        ╚═╝   
"""

TAGLINE = "GitHub Spec Kit - Spec-Driven Development Toolkit"


class StepTracker:
    """Track and render hierarchical steps without emojis, similar to tree output.
    Supports live auto-refresh via an attached refresh callback.
    """

    def __init__(self, title: str, plain: bool = False):
        self.title = title
        self.plain = plain
        self.steps = []  # list of dicts: {key, label, status, detail}
        self.status_order = {
            "pending": 0,
            "running": 1,
            "done": 2,
            "error": 3,
            "skipped": 4,
        }
        self._refresh_cb = None  # callable to trigger UI refresh

    def attach_refresh(self, cb):
        self._refresh_cb = cb

    def add(self, key: str, label: str):
        if key not in [s["key"] for s in self.steps]:
            self.steps.append(
                {"key": key, "label": label, "status": "pending", "detail": ""}
            )
            self._maybe_refresh()

    def start(self, key: str, detail: str = ""):
        self._update(key, status="running", detail=detail)

    def complete(self, key: str, detail: str = ""):
        self._update(key, status="done", detail=detail)

    def error(self, key: str, detail: str = ""):
        self._update(key, status="error", detail=detail)

    def skip(self, key: str, detail: str = ""):
        self._update(key, status="skipped", detail=detail)

    def _update(self, key: str, status: str, detail: str):
        for s in self.steps:
            if s["key"] == key:
                s["status"] = status
                if detail:
                    s["detail"] = detail
                self._plain_log(s)
                self._maybe_refresh()
                return

        step = {"key": key, "label": key, "status": status, "detail": detail}
        self.steps.append(step)
        self._plain_log(step)
        self._maybe_refresh()

    def _plain_log(self, step):
        if not self.plain or step["status"] in ("pending", "running"):
            return
        tags = {
            "done": ("ok", "green"),
            "error": ("error", "red"),
            "skipped": ("skip", "yellow"),
        }
        word, color = tags.get(step["status"], (step["status"], "white"))
        detail = f": {escape(step['detail'])}" if step["detail"] else ""
        console.print(
            f"[{color}]{word:>5}[/{color}] {escape(step['label'])}{detail}",
            highlight=False,
        )

    def _maybe_refresh(self):
        if self._refresh_cb:
            try:
                self._refresh_cb()
            except Exception:
                pass

    def render(self):
        tree = Tree(f"[cyan]{self.title}[/cyan]", guide_style="grey50")
        for step in self.steps:
            label = escape(step["label"])
            detail_text = escape(step["detail"].strip()) if step["detail"] else ""

            status = step["status"]
            if status == "done":
                symbol = "[green]●[/green]"
            elif status == "pending":
                symbol = "[green dim]○[/green dim]"
            elif status == "running":
                symbol = "[cyan]○[/cyan]"
            elif status == "error":
                symbol = "[red]●[/red]"
            elif status == "skipped":
                symbol = "[yellow]○[/yellow]"
            else:
                symbol = " "

            if status == "pending":
                # Entire line light gray (pending)
                if detail_text:
                    line = (
                        f"{symbol} [bright_black]{label} ({detail_text})[/bright_black]"
                    )
                else:
                    line = f"{symbol} [bright_black]{label}[/bright_black]"
            else:
                # Label white, detail (if any) light gray in parentheses
                if detail_text:
                    line = f"{symbol} [white]{label}[/white] [bright_black]({detail_text})[/bright_black]"
                else:
                    line = f"{symbol} [white]{label}[/white]"

            tree.add(line)
        return tree


def get_resource_path() -> Optional[Path]:
    """
    Get the path containing templates/seed/scripts.
    Checks MODULE_DIR first (installed package), then repo root (local dev).

    Precedence is load-bearing: an installed package that ships its own
    ``templates/`` always wins, so a globally installed CLI can never be
    silently redirected to whatever repository happens to sit above it. Only
    when the module directory carries no templates do we consider the
    development checkout, whose layout is ``<repo>/src/specify_cli/`` — hence
    ``MODULE_DIR.parent.parent`` for the repository root, the same convention
    the command/template copy paths below already use.

    Rationale (Feature 081 § T-005): without the fallback a development
    checkout reports "Local templates not found" even though the working-tree
    templates are right there, which would leave the working tree — the main
    deliverable surface of a framework change — uncovered by any smoke test.

    The fallback is additionally gated on the checkout's own
    ``src/specify_cli/__init__.py``: "a grandparent that happens to carry a
    ``templates/`` directory" is not the same fact as "this is the source
    checkout", and only the second one licenses treating that directory as the
    repository root.
    """

    if (MODULE_DIR / "templates").exists():
        return MODULE_DIR

    repo_root = MODULE_DIR.parent.parent
    if (repo_root / "templates").exists() and (
        repo_root / "src" / "specify_cli" / "__init__.py"
    ).is_file():
        return repo_root

    return None


def has_local_templates() -> bool:
    """Check if local templates are available."""
    return get_resource_path() is not None


def rewrite_paths(content: str) -> str:
    """Rewrite root-relative paths in content to use the .specify/ prefix.

    Also maps the two-branch skills source layout onto its runtime shape:
    ``skills/internal/<name>/...`` stays nested as
    ``.specify/skills/internal/<name>/...`` while ``skills/external/<name>/...``
    flattens to ``.specify/skills/<name>/...``. Skill names follow the
    ``[a-z0-9-]+`` grammar; references outside it are left untouched.
    """
    import re

    # Only rewrite a segment that STARTS a path reference. The lookbehind rejects
    # any preceding path character, which covers both an existing `.specify/`
    # prefix and nested references such as `skills/<name>/templates/`.
    # `memory` is deliberately absent: the retired container has no runtime form,
    # and packaged sources carry `.specify/<store>/` paths (Feature 105).
    for segment in ("scripts", "templates", "shared"):
        content = re.sub(rf"(?<![\w./-]){segment}/", rf".specify/{segment}/", content)

    # Two-branch skills layout, same lookbehind discipline: internal stays
    # nested at runtime, external flattens into .specify/skills/<name>/.
    # A second pass is a no-op because the rewritten forms are preceded by
    # `.specify/` (the `.` and `/` are rejected by the lookbehind).
    content = re.sub(
        r"(?<![\w./-])skills/internal/([a-z0-9-]+)/",
        r".specify/skills/internal/\1/",
        content,
    )
    content = re.sub(
        r"(?<![\w./-])skills/external/([a-z0-9-]+)/",
        r".specify/skills/\1/",
        content,
    )
    return content


# ---------------------------------------------------------------------------
# TOML command rendering helpers
#
# TOML forbids literal control characters in every string form, and a
# multiline *basic* string ("""...""") processes backslash escapes — so a
# command body carrying a Windows path or a control character must be routed
# to a form that stays parseable. One implementation owns both rules.
# Adapted-from: 034fbfcbb4c62de4f07dead3ace6b45477b81b42
# Adapted-from: 94c7ec288fd34221e62fef50f3212f8a899eda95
# ---------------------------------------------------------------------------


def _has_illegal_toml_control(value: str) -> bool:
    """True when *value* holds a character TOML forbids literally.

    Tab and newline are allowed (newline only in the multiline forms); every
    other control character (U+0000-U+001F, U+007F) must be \\u-escaped, which
    only a basic string can do. A bare CR counts as illegal: a multiline
    string reads it as a newline only when paired into CRLF.
    """
    length = len(value)
    for i, ch in enumerate(value):
        code = ord(ch)
        if ch == "\r":
            if i + 1 < length and value[i + 1] == "\n":
                continue
            return True
        if (code < 0x20 and ch not in ("\t", "\n")) or code == 0x7F:
            return True
    return False


def _escape_toml_basic(value: str) -> str:
    """Render *value* as a single-line TOML basic string, escaping everything.

    Always parseable: backslash and quote are escaped, the common control
    characters use their short escapes, and any remaining control character
    is emitted as a \\uXXXX sequence.
    """
    out: List[str] = []
    for ch in value:
        code = ord(ch)
        if ch == "\\":
            out.append("\\\\")
        elif ch == '"':
            out.append('\\"')
        elif ch == "\n":
            out.append("\\n")
        elif ch == "\r":
            out.append("\\r")
        elif ch == "\t":
            out.append("\\t")
        elif code < 0x20 or code == 0x7F:
            out.append(f"\\u{code:04x}")
        else:
            out.append(ch)
    return '"' + "".join(out) + '"'


def _render_toml_prompt(body: str) -> str:
    """Render the `prompt` key of a generated TOML command file.

    Prefer the multiline forms (they keep the body readable), then fall back
    to the fully escaped basic string. A multiline basic string processes
    backslash escapes, so a body containing one goes to the literal form
    ('''...'''), which does not — unless it also contains that delimiter.
    Control characters are illegal in every form, so they force the escaped
    basic string. No trailing newline: the caller owns the file's last one.
    """
    if _has_illegal_toml_control(body):
        return f"prompt = {_escape_toml_basic(body)}"
    if '"""' not in body and "\\" not in body:
        return 'prompt = """\n' + body + '\n"""'
    if "'''" not in body:
        return "prompt = '''\n" + body + "\n'''"
    return f"prompt = {_escape_toml_basic(body)}"


_DSH_SKILL_STEM_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_DSH_INPUT_CONVENTION_LINE = (
    "Input convention: `$ARGUMENTS` denotes the user input supplied with the "
    "invocation; DeepSeek Harness documents no runtime substitution."
)


def _frontmatter_scalar(frontmatter_lines, key: str) -> Optional[str]:
    for line in frontmatter_lines:
        if line[:1] in (" ", "\t"):
            continue
        name, sep, raw = line.strip().partition(":")
        if not sep or name.strip() != key:
            continue
        value = raw.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        return value or None
    return None


def _canonical_command_agent(agent: str) -> str:
    """First official key sharing this agent's command directory.

    Shared command surfaces (the Qoder family) have one generated set, so
    template tokens such as ``__AGENT__`` resolve to the same canonical key
    regardless of which family member triggered generation.
    """
    dir_rel = _ASSISTANT_COMMAND_DIRS.get(agent)
    if dir_rel:
        for key in _OFFICIAL_ASSISTANT_KEYS:
            if _ASSISTANT_COMMAND_DIRS.get(key) == dir_rel:
                return key
    return agent


def generate_commands(
    agent: str, ext: str, arg_format: str, output_dir: Path, script_variant: str
) -> None:
    """Generate command files from templates for the specified agent."""
    output_dir.mkdir(parents=True, exist_ok=True)

    resource_path = get_resource_path()
    if not resource_path:
        return

    commands_dir = resource_path / "templates" / "commands"
    template_files: List[Path] = []
    seen_stems: Set[str] = set()
    is_dsh_agent = agent == "deepseek-harness"

    if commands_dir.exists():
        for template_file in commands_dir.glob("*.md"):
            if template_file.is_file() and template_file.stem not in seen_stems:
                template_files.append(template_file)
                seen_stems.add(template_file.stem)

    # Fallback to repo templates if available (helps in local dev when package templates lag)
    repo_commands_dir = MODULE_DIR.parent.parent / "templates" / "commands"
    if (
        not is_dsh_agent
        and repo_commands_dir.exists()
        and repo_commands_dir.resolve() != commands_dir.resolve()
    ):
        for template_file in repo_commands_dir.glob("*.md"):
            if template_file.is_file() and template_file.stem not in seen_stems:
                template_files.append(template_file)
                seen_stems.add(template_file.stem)

    if not template_files:
        return

    for template_file in template_files:
        if not template_file.is_file():
            continue

        name = template_file.stem
        if is_dsh_agent and not _DSH_SKILL_STEM_RE.match(name):
            raise ValueError(
                f"Invalid DeepSeek Harness skill stem {name!r} from "
                f"templates/commands/{template_file.name}: must match "
                "^[a-z0-9]+(?:-[a-z0-9]+)*$"
            )

        # Read template content
        with open(template_file, "r", encoding="utf-8") as f:
            file_content = f.read()

        # Normalize line endings
        file_content = file_content.replace("\r\n", "\n").replace("\r", "\n")

        # Extract description from YAML frontmatter
        import re

        if is_dsh_agent:
            dsh_frontmatter, _ = split_agent_frontmatter(file_content)
            frontmatter_description = (
                _frontmatter_scalar(dsh_frontmatter, "short-description")
                or _frontmatter_scalar(dsh_frontmatter, "description")
            )
            if not frontmatter_description:
                raise ValueError(
                    f"DeepSeek Harness skill bundle for stem {name!r} lacks a "
                    "'short-description' or 'description' in template frontmatter"
                )
        else:
            description_match = re.search(
                r'^description:\s*["\']?([^"\']+)["\']?', file_content, re.MULTILINE
            )
            description = (
                description_match.group(1) if description_match else f"Command for {name}"
            )

            # Single-line description emitted into command-file frontmatter (see
            # _ASSISTANT_COMMAND_FRONTMATTER); falls back to the full description.
            short_description_match = re.search(
                r'^short-description:\s*["\']?([^"\'\n]+)["\']?\s*$',
                file_content,
                re.MULTILINE,
            )
            frontmatter_description = (
                short_description_match.group(1).strip()
                if short_description_match
                else description
            )

        # Surface classification (Feature 113): a template that declares a
        # `classification` key in its YAML frontmatter carries that value into every
        # generated copy's AUTO-GENERATED marker line, so a client installation without
        # a source tree stays self-describing. A template without the key emits no token.
        classification = None
        frontmatter_match = re.search(
            r"\A---\s*$\n(.*?)^---\s*$", file_content, re.MULTILINE | re.DOTALL
        )
        if frontmatter_match:
            classification_match = re.search(
                r"^classification:\s*(\S+)\s*$", frontmatter_match.group(1), re.MULTILINE
            )
            if classification_match:
                classification = classification_match.group(1)

        # Extract script command for the script variant
        script_match = re.search(
            rf"^\s*{script_variant}:\s*\|\s*$", file_content, re.MULTILINE
        )
        if script_match:
            # Multi-line block starting after the `sh: |` line until the next dedented key or frontmatter end
            lines = file_content.split("\n")
            start_idx: Optional[int] = None
            indent_prefix = ""
            for i, line in enumerate(lines):
                if re.match(rf"^\s*{script_variant}:\s*\|\s*$", line):
                    start_idx = i + 1
                    if start_idx < len(lines):
                        indent_match = re.match(r"^(\s+)", lines[start_idx])
                        indent_prefix = (
                            indent_match.group(1) if indent_match else "    "
                        )
                    break

            block_lines: List[str] = []
            if start_idx is not None:
                for j in range(start_idx, len(lines)):
                    ln = lines[j]
                    # Stop when we reach a new top-level/frontmatter key
                    if ln.strip().startswith(
                        (
                            "description:",
                            "scripts:",
                            "agent_scripts:",
                            "handoffs:",
                            "---",
                        )
                    ) and not ln.startswith(indent_prefix):
                        break
                    # Only strip the leading indent corresponding to the block
                    if indent_prefix and ln.startswith(indent_prefix):
                        block_lines.append(ln[len(indent_prefix) :])
                    else:
                        block_lines.append(ln)

            script_command = (
                "\n```bash\n" + "\n".join(block_lines).rstrip("\n") + "\n```\n"
                if block_lines
                else "(Missing script command)"
            )
        else:
            # Fallback: single-line form like `sh: some-command {ARGS}`
            single_line_match = re.search(
                rf"^\s*{script_variant}:\s*(.+)$", file_content, re.MULTILINE
            )
            script_command = (
                single_line_match.group(1).strip()
                if single_line_match
                else "(Missing script command)"
            )

        # Replace {ARGS} placeholder in script command
        script_command = script_command.replace(
            "{ARGS}", "" if arg_format is None else arg_format
        )

        # Remove scripts: and agent_scripts: sections from frontmatter
        # This is complex, so we'll keep the original frontmatter but remove those sections
        lines = file_content.split("\n")
        new_lines = []
        in_frontmatter = False
        skip_scripts_section = False

        for line in lines:
            if line.strip() == "---":
                new_lines.append(line)
                in_frontmatter = not in_frontmatter
                continue

            if in_frontmatter:
                if line.strip().startswith("scripts:") or line.strip().startswith(
                    "agent_scripts:"
                ):
                    skip_scripts_section = True
                    continue
                if skip_scripts_section and line.strip() and not line.startswith(" "):
                    skip_scripts_section = False

                if skip_scripts_section:
                    continue

            new_lines.append(line)

        # Reconstruct content without scripts sections
        cleaned_content = "\n".join(new_lines)

        # Extract body (everything after the frontmatter). The closing
        # delimiter is a *line* that is exactly `---`, never any `---`
        # substring: splitting on the substring stops at a `---` embedded in a
        # frontmatter value (e.g. `description: Separate sections with ---`)
        # and spills the rest of the frontmatter into the body, and it also
        # drops the leading body text of a template that has no frontmatter
        # but two `---` rules. Reuse the line-anchored splitter agent
        # definitions already use so one rule owns the delimiter.
        # Adapted-from: 7873c447bd5ea8f919d7bdde8b118525c463d9c0
        _, body = split_agent_frontmatter(cleaned_content)
        body = body.strip()

        # Replace placeholders in the final body.
        # A multi-line `sh: |` block expands to a fenced ```bash block; the
        # template quotes the placeholder as inline code (`{SCRIPT}`), so
        # those backticks must be consumed together with the placeholder or
        # they remain as stray characters around the fence in every copy.
        if script_command.startswith("\n```"):
            body = body.replace("`{SCRIPT}`", script_command)
        body = body.replace("{SCRIPT}", script_command)
        if is_dsh_agent:
            # DeepSeek Harness documents no $ARGUMENTS runtime substitution;
            # the template's literal $ARGUMENTS is kept as-is while {ARGS}
            # placeholders collapse to the empty string.
            body = body.replace("{ARGS}", "")
        body = body.replace("__AGENT__", _canonical_command_agent(agent))

        # Apply path rewrites
        body = rewrite_paths(body)

        # Write the command file based on format
        output_path = output_dir / f"speckit.{name}.{ext}"
        marker = (
            f"AUTO-GENERATED from templates/commands/{name}.md — do not edit; "
            "edit the source template, then run scripts/python/regen-command-copies.py"
        )
        if classification:
            marker += f" [classification={classification}]"
        if is_dsh_agent:
            skill_dir = output_dir / f"speckit-{name}"
            skill_dir.mkdir(parents=True, exist_ok=True)
            content = (
                "---\n"
                f"name: speckit-{name}\n"
                f"description: {_format_agent_frontmatter_value(frontmatter_description)}\n"
                "user-invocable: true\n"
                "---\n"
                f"<!-- {marker} -->\n"
                f"{_DSH_INPUT_CONVENTION_LINE}\n"
                f"{body}"
            )
            (skill_dir / "SKILL.md").write_text(content, encoding="utf-8")
            continue
        if ext == "toml":
            # Both values are escaped: a raw description or a body inside a
            # multiline basic string produces unparseable TOML as soon as it
            # carries a quote, a backslash or a control character.
            toml_content = (
                f"# {marker}\n"
                + f"description = {_escape_toml_basic(description)}\n\n"
                + _render_toml_prompt(body)
                + "\n"
            )
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(toml_content)
        else:
            # For "prompt.md" and "md" just write the body; tools that read a
            # description from command frontmatter get it prepended on top.
            content = f"<!-- {marker} -->\n" + body
            if agent in _ASSISTANT_COMMAND_FRONTMATTER:
                content = (
                    f"---\ndescription: {frontmatter_description}\n---\n" + content
                )
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(content)


def strip_comments(text: str) -> str:
    """Removes C-style comments (// and /* */) from text."""

    def replacer(match):
        s = match.group(0)
        if s.startswith("/"):
            return " "
        else:
            return s

    pattern = re.compile(
        r'//.*?$|/\*.*?\*/|\'(?:\\.|[^\\\'])*\'|"(?:\\.|[^\\"])*"',
        re.DOTALL | re.MULTILINE,
    )
    return re.sub(pattern, replacer, text)


def detect_tech_stack(root_dir: Path) -> Set[str]:
    stack = set()
    # Java
    if (root_dir / "pom.xml").exists() or (root_dir / "build.gradle").exists():
        stack.add("java")

    # Python
    if (
        (root_dir / "pyproject.toml").exists()
        or (root_dir / "requirements.txt").exists()
        or (root_dir / "setup.py").exists()
    ):
        stack.add("python")

    # Node/JS/TS
    if (root_dir / "package.json").exists():
        stack.add("javascript")
        if (root_dir / "tsconfig.json").exists():
            stack.add("typescript")

    return stack


def configure_vscode_settings(
    project_path: Path, tracker: Optional[StepTracker] = None
) -> None:
    """Generate VS Code settings based on project context."""
    template_path = project_path / ".specify" / "templates" / "vscode-settings.json"
    output_path = project_path / ".vscode" / "settings.json"

    if not template_path.exists():
        # Try using existing settings file as template
        if output_path.exists():
            template_path = output_path
        # Fallback to source template if not found in project (e.g. during local dev copy)
        elif (resource_path := get_resource_path()) and (
            resource_path / "templates" / "vscode-settings.json"
        ).exists():
            template_path = resource_path / "templates" / "vscode-settings.json"
        else:
            return

    if tracker:
        tracker.start("vscode-settings", "Configuring VS Code settings")

    try:
        # Load template
        with open(template_path, "r", encoding="utf-8") as f:
            content = f.read()
            json_content = strip_comments(content)
            settings = json.loads(json_content)

        # Analyze context
        stack = detect_tech_stack(project_path)

        # Apply settings
        if "java" in stack:
            settings.setdefault(
                "java.configuration.updateBuildConfiguration", "automatic"
            )
            settings.setdefault(
                "java.format.settings.url", ".vscode/java-formatter.xml"
            )

        if "python" in stack:
            settings.setdefault("python.analysis.typeCheckingMode", "basic")
            settings.setdefault("python.formatting.provider", "black")

        if "typescript" in stack or "javascript" in stack:
            settings.setdefault("editor.defaultFormatter", "esbenp.prettier-vscode")

        # Ensure .vscode exists
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Write output
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=2, ensure_ascii=False)

        if tracker:
            tracker.complete(
                "vscode-settings",
                f"Updated for {', '.join(stack) if stack else 'generic'}",
            )

    except Exception as e:
        if tracker:
            tracker.error("vscode-settings", str(e))
        else:
            console.print(
                f"[red]Error configuring VS Code settings:[/red] {escape(str(e))}"
            )


def ensure_specify_symlink(
    root_path: Path, agent_dir_name: str, specify_subdir: str
) -> None:
    """Create a directory-level symlink from <agent_dir>/<specify_subdir> to .specify/<specify_subdir>.

    Handles migration of existing regular directories and stale symlinks.
    Works for both skills and agents (and any future .specify/ subdirectory).
    """
    agent_dir = root_path / agent_dir_name
    agent_dir.mkdir(parents=True, exist_ok=True)

    specify_target = root_path / ".specify" / specify_subdir
    specify_target.mkdir(parents=True, exist_ok=True)
    link_path = agent_dir / specify_subdir
    relative_target = Path(os.path.relpath(specify_target, start=agent_dir))

    if link_path.is_symlink():
        try:
            if link_path.resolve() == specify_target.resolve():
                return
        except OSError:
            pass
        try:
            linked_path = link_path.resolve()
            if linked_path.exists() and linked_path.is_dir():
                shutil.copytree(linked_path, specify_target, dirs_exist_ok=True)
        except OSError:
            pass
        link_path.unlink(missing_ok=True)

    if link_path.exists():
        if link_path.is_dir():
            shutil.copytree(link_path, specify_target, dirs_exist_ok=True)
            shutil.rmtree(link_path)
        else:
            return

    link_path.symlink_to(relative_target, target_is_directory=True)


def ensure_agent_layer_dirs(root_path: Path,
                            defaults_source: Optional[Path] = None) -> Path:
    """Ensure the three-layer agent directory skeleton under ``.specify/agents/``.

    Layout (canonical taxonomy: ``shared/definitions/agent-definitions.md``):

    - ``templates/``  Agent Templates — shipped role set installed by ``specify init``
    - ``instances/``  Agent Instances — project-authored agents (``create-agent``)
    - ``execution/``  Agent Execution — dispatch ``configs/``, ``scripts/`` and
      runtime ``logs/`` (logs are gitignored via the shipped ``.specify/.gitignore``)

    Also migrates the legacy flat layout: any top-level
    ``.specify/agents/*.agent.md`` predates the layered layout and is moved into
    ``templates/`` — everything ``specify init`` installed at the top level was the
    shipped template set.

    Defaults layer seeding (Feature 061): when
    ``execution/configs/_defaults.yaml`` is absent, it is copied from
    ``defaults_source`` when given, else from the packaged
    ``templates/execution-config-defaults.yaml``. An existing file is never
    overwritten; an explicitly supplied missing source raises (packaging defect
    must stay visible). Without any available source, nothing is fabricated.

    Returns the ``.specify/agents`` root.
    """
    agents_root = root_path / ".specify" / "agents"
    for sub in ("templates", "instances", "execution/configs", "execution/scripts", "execution/logs"):
        (agents_root / sub).mkdir(parents=True, exist_ok=True)

    templates_dir = agents_root / "templates"
    for legacy in sorted(agents_root.glob("*.agent.md")):
        target = templates_dir / legacy.name
        if not target.exists():
            shutil.move(str(legacy), str(target))
        else:
            legacy.unlink()

    defaults_target = agents_root / "execution" / "configs" / "_defaults.yaml"
    if not defaults_target.exists():
        source = defaults_source
        if source is not None:
            if not source.is_file():
                raise RuntimeError(
                    f"execution-config defaults template not found: {source}"
                )
        else:
            resource_path = get_resource_path()
            if resource_path is not None:
                packaged = resource_path / "templates" / "execution-config-defaults.yaml"
                if packaged.is_file():
                    source = packaged
        if source is not None:
            shutil.copy2(source, defaults_target)

    return agents_root


def _workspace_rel(project_path: Path, target: Path) -> str:
    try:
        return target.relative_to(project_path).as_posix()
    except ValueError:
        return Path(os.path.relpath(str(target), str(project_path))).as_posix()


def _normalised_link_destination(link: Path, link_text: str) -> str:
    if os.path.isabs(link_text):
        candidate = link_text
    else:
        candidate = os.path.join(str(link.parent), link_text)
    return os.path.normpath(os.path.abspath(candidate))


def _lstat_or_none(path: Path):
    try:
        return os.lstat(path)
    except OSError:
        return None


def _ancestors_are_real_dirs(project_path: Path, rel: str) -> bool:
    current = Path(project_path)
    for part in Path(rel).parts[:-1]:
        current = current / part
        st = _lstat_or_none(current)
        if st is None or not stat.S_ISDIR(st.st_mode):
            return False
    return True


def _path_has_ancestor_symlink(project_path: Path, rel: str) -> bool:
    current = Path(project_path)
    for part in Path(rel).parts[:-1]:
        current = current / part
        st = _lstat_or_none(current)
        if st is None:
            return False
        if stat.S_ISLNK(st.st_mode):
            return True
        if not stat.S_ISDIR(st.st_mode):
            return False
    return False


def _lexical_link_destination(link: Path) -> Optional[str]:
    try:
        link_text = os.readlink(link)
    except OSError:
        return None
    return _normalised_link_destination(link, link_text)


def _legacy_link_within_agents(project_path: Path, link: Path) -> bool:
    actual = _lexical_link_destination(link)
    if actual is None:
        return False
    agents_root = os.path.normpath(
        os.path.abspath(str(Path(project_path) / ".specify" / "agents"))
    )
    return actual == agents_root or actual.startswith(agents_root + os.sep)


def _lexical_manifest_target_rel(key) -> Optional[str]:
    if not isinstance(key, str) or not key:
        return None
    if "\x00" in key or "\\" in key:
        return None
    if key.startswith("/") or re.match(r"^[A-Za-z]:", key):
        return None
    normalized = posixpath.normpath(key)
    if normalized in ("", ".", "..") or normalized.startswith("../"):
        return None
    if normalized.startswith("/"):
        return None
    return normalized


def _legacy_render_prefix_is_real_dir(project_path: Path, rel: str) -> bool:
    for directory in _LEGACY_RENDERED_AGENT_DIRS:
        if rel.startswith(directory):
            prefix = directory.rstrip("/")
            if not _ancestors_are_real_dirs(project_path, prefix):
                return False
            st = _lstat_or_none(Path(project_path) / prefix)
            return st is not None and stat.S_ISDIR(st.st_mode)
    return False


def _legacy_command_stems() -> Set[str]:
    stems: Set[str] = set(get_canonical_command_stems())
    stems.update(_OBSOLETE_COMMANDS)
    return stems


def _read_render_manifest_entries(project_path: Path) -> dict:
    manifest_path = project_path / ".specify" / "agents" / _AGENT_MANIFEST_NAME
    if not manifest_path.is_file():
        return {}
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    entries = data.get("entries") if isinstance(data, dict) else None
    return entries if isinstance(entries, dict) else {}


def _manifest_key_rejection_reason(rel) -> Optional[str]:
    """Deterministic reason a manifest key is not a portable workspace-relative path."""
    if not isinstance(rel, str):
        return "key is not a string"
    if not rel:
        return "key is empty"
    if "\x00" in rel:
        return "key contains a NUL byte"
    if "\\" in rel:
        return "key contains a backslash separator"
    if rel.startswith("/") or re.match(r"^[A-Za-z]:", rel):
        return "key is an absolute path"
    parts = rel.split("/")
    if any(part in ("", ".") for part in parts):
        return "key has an empty or '.' segment"
    if any(part == ".." for part in parts):
        return "key contains a '..' segment"
    return None


def _workspace_target_rejection(project_path: Path, rel) -> Optional[str]:
    """Reason ``rel`` cannot be joined under the workspace, or None when confined."""
    reason = _manifest_key_rejection_reason(rel)
    if reason is not None:
        return reason
    root = Path(project_path)
    target = root / rel
    try:
        resolved_root = root.resolve()
        resolved_parent = target.parent.resolve()
        resolved_parent.relative_to(resolved_root)
    except ValueError:
        return "path resolves outside the workspace root"
    except (OSError, RuntimeError):
        return "path cannot be resolved under the workspace root"
    return None


def _workspace_confined_target(project_path: Path, rel) -> Optional[Path]:
    """Target under ``project_path`` when ``rel`` is safe and stays inside it."""
    if _workspace_target_rejection(project_path, rel) is not None:
        return None
    return Path(project_path) / rel


def _is_legacy_rendered_agent_path(rel: str) -> bool:
    if _manifest_key_rejection_reason(rel) is not None:
        return False
    return any(rel.startswith(prefix) for prefix in _LEGACY_RENDERED_AGENT_DIRS)


def _rejected_legacy_manifest_entries(project_path: Path) -> List[dict]:
    """Manifest keys rejected before any workspace join, with a deterministic reason."""
    project_path = Path(project_path)
    rejected: List[dict] = []
    for rel in sorted(_read_render_manifest_entries(project_path)):
        reason = _workspace_target_rejection(project_path, rel)
        if reason is not None:
            rejected.append({"path": rel, "reason": reason})
    return rejected


def _enumerate_legacy_asset_decisions(project_path: Path):
    """Single internal enumeration for legacy removals and preservations."""
    project_path = Path(project_path)
    removals: List[dict] = []
    preservations: List[dict] = []

    def _safe(rel: str) -> bool:
        return _ancestors_are_real_dirs(project_path, rel)

    # 1) Removed-product commands: exact paths and canonical/obsolete stems.
    for directory, pattern in _LEGACY_COMMAND_LAYOUTS:
        for stem in sorted(_legacy_command_stems()):
            rel = f"{directory}/{pattern.format(stem=stem)}"
            if not _safe(rel):
                continue
            target = project_path / rel
            if target.is_symlink():
                preservations.append({"path": rel, "reason": "wrong-type"})
            elif target.is_file():
                removals.append({"path": rel, "kind": "removed-command"})
            elif target.exists():
                preservations.append({"path": rel, "reason": "wrong-type"})

    # 2) Removed-product compatibility aliases: symlink branch first, then
    #    plain-file instruction aliases and non-symlink skills aliases.
    for rel, expected_rel in _LEGACY_COMPAT_SYMLINKS.items():
        if not _safe(rel):
            continue
        target = project_path / rel
        st = _lstat_or_none(target)
        if st is None:
            continue
        if stat.S_ISLNK(st.st_mode):
            actual = _lexical_link_destination(target)
            expected = os.path.normpath(
                os.path.abspath(str(project_path / expected_rel))
            )
            if actual is not None and actual == expected:
                removals.append({"path": rel, "kind": "removed-compat-symlink"})
            else:
                preservations.append(
                    {"path": rel, "reason": "symlink-target-mismatch"}
                )
        elif rel in _LEGACY_COMPAT_ALIAS_FILE_PATHS:
            if stat.S_ISREG(st.st_mode):
                reference = project_path / ".specify" / "instructions.md"
                reference_st = _lstat_or_none(reference)
                reference_ok = (
                    _ancestors_are_real_dirs(
                        project_path, ".specify/instructions.md"
                    )
                    and reference_st is not None
                    and stat.S_ISREG(reference_st.st_mode)
                )
                matched = False
                if reference_ok:
                    try:
                        matched = target.read_bytes() == reference.read_bytes()
                    except OSError:
                        matched = False
                if matched:
                    removals.append(
                        {"path": rel, "kind": "removed-compat-alias-file"}
                    )
                else:
                    preservations.append(
                        {"path": rel, "reason": "digest-mismatch"}
                    )
            else:
                preservations.append({"path": rel, "reason": "wrong-type"})
        else:
            preservations.append({"path": rel, "reason": "wrong-type"})

    # 3) Retired ignore files: per-path-family digest gates.
    for ignore_rel in sorted(_OBSOLETE_IGNORE_SHA256):
        if not _safe(ignore_rel):
            continue
        target = project_path / ignore_rel
        st = _lstat_or_none(target)
        if st is None:
            continue
        if stat.S_ISLNK(st.st_mode):
            preservations.append({"path": ignore_rel, "reason": "wrong-type"})
        elif stat.S_ISREG(st.st_mode):
            try:
                digest = hashlib.sha256(target.read_bytes()).hexdigest()
            except OSError:
                digest = None
            if digest in set(_OBSOLETE_IGNORE_SHA256[ignore_rel]):
                removals.append(
                    {"path": ignore_rel, "kind": "removed-ignore-file"}
                )
            else:
                preservations.append(
                    {"path": ignore_rel, "reason": "digest-mismatch"}
                )
        else:
            preservations.append({"path": ignore_rel, "reason": "wrong-type"})

    # 4) Removed-product agent directories: dir symlink, manifest priority,
    #    unregistered symlink/render children and protected illegal-key targets.
    manifest_entries = _read_render_manifest_entries(project_path)
    protected_children: Set[str] = set()
    for key in manifest_entries:
        if _workspace_target_rejection(project_path, key) is None:
            continue
        lexical_rel = _lexical_manifest_target_rel(key)
        if lexical_rel is not None:
            protected_children.add(lexical_rel)

    for dir_rel, suffix in _LEGACY_AGENT_DIR_LAYOUTS:
        dir_path_rel = dir_rel.rstrip("/")
        if not _safe(dir_path_rel):
            continue
        dir_path = project_path / dir_path_rel
        dir_st = _lstat_or_none(dir_path)
        if dir_st is None:
            continue
        if stat.S_ISLNK(dir_st.st_mode):
            if _legacy_link_within_agents(project_path, dir_path):
                removals.append(
                    {
                        "path": dir_path_rel,
                        "kind": "removed-legacy-agent-symlink",
                    }
                )
            else:
                preservations.append(
                    {"path": dir_path_rel, "reason": "symlink-target-mismatch"}
                )
            continue
        if not stat.S_ISDIR(dir_st.st_mode):
            continue
        try:
            child_names = sorted(os.listdir(dir_path))
        except OSError:
            continue
        for name in child_names:
            child_rel = f"{dir_rel}{name}"
            if not _safe(child_rel):
                continue
            child_path = project_path / child_rel
            child_st = _lstat_or_none(child_path)
            if child_st is None:
                continue
            if child_rel in manifest_entries:
                entry = manifest_entries.get(child_rel)
                if stat.S_ISLNK(child_st.st_mode) or not stat.S_ISREG(
                    child_st.st_mode
                ):
                    preservations.append(
                        {"path": child_rel, "reason": "wrong-type"}
                    )
                    continue
                recorded = entry.get("sha256") if isinstance(entry, dict) else None
                try:
                    actual = hashlib.sha256(child_path.read_bytes()).hexdigest()
                except OSError:
                    actual = None
                if recorded and actual == recorded:
                    removals.append(
                        {"path": child_rel, "kind": "removed-rendered-agent"}
                    )
                else:
                    preservations.append(
                        {"path": child_rel, "reason": "manifest-hash-mismatch"}
                    )
                continue
            if child_rel in protected_children:
                continue
            if stat.S_ISLNK(child_st.st_mode):
                if _legacy_link_within_agents(project_path, child_path):
                    removals.append(
                        {
                            "path": child_rel,
                            "kind": "removed-legacy-agent-symlink",
                        }
                    )
                else:
                    preservations.append(
                        {
                            "path": child_rel,
                            "reason": "symlink-target-mismatch",
                        }
                    )
                continue
            if stat.S_ISREG(child_st.st_mode):
                slug = None
                if name.endswith(suffix) and len(name) > len(suffix):
                    slug = name[: -len(suffix)]
                if slug in _FRAMEWORK_AGENT_TEMPLATE_SLUGS:
                    removals.append(
                        {
                            "path": child_rel,
                            "kind": "removed-unregistered-agent-render",
                        }
                    )
                else:
                    preservations.append(
                        {"path": child_rel, "reason": "unregistered-agent-slug"}
                    )
                continue
            preservations.append({"path": child_rel, "reason": "wrong-type"})

    removals.sort(key=lambda entry: (entry["path"], entry["kind"]))
    preservations.sort(key=lambda entry: (entry["path"], entry["reason"]))
    return removals, preservations


def plan_obsolete_framework_asset_removals(
    project_path: Path,
    ai_assistant: str,
) -> List[dict]:
    """Pure decision function: enumerate obsolete framework-owned artifacts.

    Shared decision body for init's ``cleanup_obsolete_framework_assets()`` and
    the migrate planner — one implementation, two entries (FR-009). Only the
    enumerated framework-owned registries are consulted; user-authored content
    is never a candidate. Returns ``{"path": <workspace-relative>, "kind": ...}``
    entries in a stable order; the caller owns the disposal (delete for init,
    archive-not-delete for migrate).
    """
    project_path = Path(project_path)
    decisions: List[dict] = []
    specify_dir = project_path / ".specify"

    def _rel(p: Path) -> str:
        return _workspace_rel(project_path, p)

    # 1) Obsolete skills: .specify/skills/<name>/ (agent .<tool>/skills dirs are
    #    symlinks to this canonical location, so a single removal is enough).
    skills_dir = specify_dir / "skills"
    for name in _OBSOLETE_SKILLS:
        target = skills_dir / name
        if target.is_symlink() or not target.exists():
            continue
        if target.is_dir():
            decisions.append({"path": _rel(target), "kind": "obsolete-skill-dir"})

    # 2) Files a skill no longer owns (e.g. moved to another skill).
    for rel in _OBSOLETE_SKILL_FILES:
        target = skills_dir / rel
        if target.is_symlink() or not target.is_file():
            continue
        decisions.append({"path": _rel(target), "kind": "obsolete-skill-file"})

    # 3) Obsolete top-level templates: .specify/templates/<file>
    templates_dir = specify_dir / "templates"
    for filename in _OBSOLETE_TEMPLATES:
        target = templates_dir / filename
        if target.is_file() and not target.is_symlink():
            decisions.append({"path": _rel(target), "kind": "obsolete-template"})

    # 4) Obsolete commands: speckit.<stem>.<ext> in the active agent's command
    #    dir, plus the fallback .specify/templates/commands/<stem>.md. The
    #    DeepSeek Harness SKILL.md bundle format is never flat-joined.
    cmd_dir_rel = _ASSISTANT_COMMAND_DIRS.get(ai_assistant)
    cmd_ext = _ASSISTANT_EXTENSIONS.get(ai_assistant)
    for stem in _OBSOLETE_COMMANDS:
        if cmd_dir_rel and cmd_ext and cmd_ext != "SKILL.md":
            target = project_path / cmd_dir_rel / f"speckit.{stem}.{cmd_ext}"
            if target.is_file() and not target.is_symlink():
                decisions.append({"path": _rel(target), "kind": "obsolete-command"})
        target = specify_dir / "templates" / "commands" / f"{stem}.md"
        if target.is_file() and not target.is_symlink():
            decisions.append(
                {"path": _rel(target), "kind": "obsolete-command-template"}
            )

    # 5) Removed-product legacy candidates (independent of ai_assistant).
    legacy_removals, _preserved = _enumerate_legacy_asset_decisions(project_path)
    decisions.extend(legacy_removals)
    decisions.sort(key=lambda entry: (entry["path"], entry["kind"]))
    return decisions


def plan_obsolete_framework_asset_preservations(
    project_path: Path,
    ai_assistant: str,
) -> List[dict]:
    """Pure query: candidate paths preserved with closed conflict reasons."""
    _ = ai_assistant
    _removals, preservations = _enumerate_legacy_asset_decisions(
        Path(project_path)
    )
    return preservations


def _legacy_dir_symlink_prefixes(paths) -> List[str]:
    dirs = {directory.rstrip("/") for directory in _LEGACY_RENDERED_AGENT_DIRS}
    return sorted({path for path in paths if path in dirs})


def _prune_stale_legacy_render_manifest(
    project_path: Path, unlinked_dir_symlink_prefixes=None
) -> bool:
    """Drop stale legacy render entries within the Feature 140 cleanup scope."""
    project_path = Path(project_path)
    dir_prefixes = {
        str(prefix).rstrip("/")
        for prefix in (unlinked_dir_symlink_prefixes or ())
        if str(prefix).rstrip("/")
    }

    def _under_dir_symlink_prefix(rel: Optional[str]) -> bool:
        if not rel:
            return False
        return any(
            rel == prefix or rel.startswith(prefix + "/")
            for prefix in dir_prefixes
        )

    manifest_path = project_path / ".specify" / "agents" / _AGENT_MANIFEST_NAME
    if not manifest_path.is_file():
        return False
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    entries = manifest.get("entries") if isinstance(manifest, dict) else None
    if not isinstance(entries, dict):
        return False
    kept = {}
    changed = False
    for rel, entry in entries.items():
        lexical_rel = _lexical_manifest_target_rel(rel)
        if _workspace_target_rejection(project_path, rel) is not None:
            if lexical_rel is None:
                changed = True
                continue
            if _under_dir_symlink_prefix(lexical_rel):
                kept[rel] = entry
                continue
            if _path_has_ancestor_symlink(project_path, lexical_rel):
                kept[rel] = entry
                continue
            try:
                os.lstat(project_path / lexical_rel)
            except FileNotFoundError:
                changed = True
                continue
            except OSError:
                kept[rel] = entry
                continue
            kept[rel] = entry
            continue
        if _is_legacy_rendered_agent_path(rel):
            if _under_dir_symlink_prefix(rel):
                kept[rel] = entry
                continue
            if _legacy_render_prefix_is_real_dir(project_path, rel):
                try:
                    os.lstat(project_path / rel)
                except FileNotFoundError:
                    changed = True
                    continue
                except OSError:
                    kept[rel] = entry
                    continue
        kept[rel] = entry
    if not changed:
        return False
    manifest["entries"] = kept
    manifest_path.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return True


def _prune_legacy_empty_ancestors(project_path: Path, disposed_paths) -> None:
    """Remove empty ancestors of successfully disposed legacy candidates."""
    project_path = Path(project_path)
    ancestors: Set[str] = set()
    for rel in sorted({path for path in disposed_paths if path}):
        for parent in Path(rel).parents:
            parent_rel = parent.as_posix()
            if parent_rel in ("", "."):
                continue
            if Path(parent_rel).parts[0] not in _LEGACY_PRODUCT_ROOT_DIRS:
                continue
            if not _ancestors_are_real_dirs(project_path, parent_rel):
                continue
            ancestors.add(parent_rel)
    ordered = sorted(
        ancestors, key=lambda rel: (-len(Path(rel).parts), rel)
    )
    for rel in ordered:
        if not _ancestors_are_real_dirs(project_path, rel):
            continue
        target = project_path / rel
        st = _lstat_or_none(target)
        if st is None or not stat.S_ISDIR(st.st_mode):
            continue
        try:
            os.rmdir(target)
        except OSError:
            continue


def cleanup_obsolete_framework_assets(
    project_path: Path,
    ai_assistant: str,
    tracker: Optional[StepTracker] = None,
    summary: Optional["InitializationResultSummary"] = None,
) -> List[str]:
    """Remove obsolete framework-owned structure from an upgraded workspace.

    Init copies assets additively (``copytree(dirs_exist_ok=True)``) and never
    deletes files that a newer framework version dropped or renamed. This prunes
    ONLY the enumerated, framework-owned artifacts in ``_OBSOLETE_SKILLS``,
    ``_OBSOLETE_SKILL_FILES``, ``_OBSOLETE_COMMANDS``, and ``_OBSOLETE_TEMPLATES``
    — restricted to the ``.specify/`` tree and the active agent's command
    directory — plus the seven enumerated removed-product legacy kinds. Legacy
    candidates are files/symlinks unlinked in place (symlinks without touching
    their targets); only empty ancestor directories left by successfully
    disposed legacy candidates are pruned bottom-up up to the removed product
    roots. User-authored content and non-empty user directories are never
    touched. The candidate set comes from
    ``plan_obsolete_framework_asset_removals()`` — the same decision function
    the migrate planner consumes (FR-009).

    Returns the list of removed paths (relative to ``project_path``) for reporting.
    """
    removed: List[str] = []
    disposed_legacy: List[str] = []
    project_path = Path(project_path)
    decisions = plan_obsolete_framework_asset_removals(project_path, ai_assistant)
    preserved = plan_obsolete_framework_asset_preservations(
        project_path, ai_assistant
    )
    rejected = _rejected_legacy_manifest_entries(project_path)

    for decision in decisions:
        rel = decision["path"]
        kind = decision["kind"]
        rejection = _workspace_target_rejection(project_path, rel)
        if rejection is not None:
            line = f"{rel} (rejected: {rejection})"
            if summary is not None:
                summary.add_attention(line)
            console.print(escape(line), soft_wrap=True)
            continue
        target = project_path / rel
        if kind == "obsolete-skill-dir":
            shutil.rmtree(target, ignore_errors=True)
            removed.append(decision["path"])
        elif kind == "obsolete-skill-file":
            target.unlink()
            removed.append(decision["path"])
            # Prune directories the removal leaves empty, bounded to that
            # skill dir (path shape: .specify/skills/<skill>/<rel...>).
            parts = Path(decision["path"]).parts
            skill_root = project_path.joinpath(*parts[:3])
            parent = target.parent
            while parent != skill_root and parent.is_dir() and not any(parent.iterdir()):
                parent.rmdir()
                parent = parent.parent
        elif kind in _LEGACY_ASSET_KINDS:
            target.unlink()
            removed.append(decision["path"])
            disposed_legacy.append(decision["path"])
        else:  # obsolete-template / obsolete-command / obsolete-command-template
            target.unlink()
            removed.append(decision["path"])

    _prune_stale_legacy_render_manifest(
        project_path, _legacy_dir_symlink_prefixes(disposed_legacy)
    )
    _prune_legacy_empty_ancestors(project_path, disposed_legacy)

    for entry in preserved:
        line = f"{entry['path']} ({entry['reason']})"
        if summary is not None:
            summary.add_preserved(line)
        console.print(escape(line), soft_wrap=True)

    for entry in rejected:
        line = f"{entry['path']} (rejected: {entry['reason']})"
        if summary is not None:
            summary.add_attention(line)
        console.print(escape(line), soft_wrap=True)

    if tracker:
        if removed:
            detail = f"removed {len(removed)} obsolete framework asset(s)"
            if preserved:
                detail += f"; preserved {len(preserved)} legacy candidate(s)"
            tracker.complete("local-templates", detail)
        else:
            detail = "no obsolete assets to remove"
            if preserved:
                detail += f"; preserved {len(preserved)} legacy candidate(s)"
            tracker.complete("local-templates", detail)

    return removed


def plan_flat_internal_skill_migrations(project_path: Path) -> List[dict]:
    """Pure decision function: decide what happens to each flat internal skill.

    Shared decision body for init's ``migrate_flat_internal_skills()`` and the
    migrate planner — one implementation, two entries (FR-009). A flat
    directory of a framework-internal name is ``move`` when the nested target
    is absent and ``remove-stale`` when it already exists (the nested copy is
    never overwritten). Symlinks and non-directories are never candidates.
    """
    project_path = Path(project_path)
    skills_dir = project_path / ".specify" / "skills"
    internal_dir = skills_dir / "internal"
    decisions: List[dict] = []
    for name in _FRAMEWORK_INTERNAL_SKILLS:
        flat = skills_dir / name
        if flat.is_symlink() or not flat.is_dir():
            continue
        try:
            rel = str(flat.relative_to(project_path))
        except ValueError:
            rel = str(flat)
        action = "remove-stale" if (internal_dir / name).exists() else "move"
        decisions.append({"path": rel, "action": action})
    return decisions


def migrate_flat_internal_skills(
    project_path: Path,
    tracker: Optional[StepTracker] = None,
) -> dict:
    """Relocate framework-INTERNAL skills a pre-layering install left flat.

    The runtime contract (layer introduced 2026-10) nests framework-internal skills
    at ``.specify/skills/internal/<name>/`` so they stay invisible to the client's
    flat discovery surface while ``/speckit.*`` workflows consume them by explicit
    path. Installs that predate the layer carry these same skills flat at
    ``.specify/skills/<name>/``; on upgrade this moves each enumerated internal name
    into the nested location.

    Scope is exactly ``_FRAMEWORK_INTERNAL_SKILLS`` — framework-owned names. The
    skill itself is never lost: the candidate set and each action come from
    ``plan_flat_internal_skill_migrations()`` — the same decision function the
    migrate planner consumes (FR-009).

    * a flat directory is moved only when the nested target is ABSENT;
    * when the nested target already exists (e.g. a prior layered install left
      one behind), the flat copy is a stale duplicate of a framework-owned
      name and is REMOVED, counted as ``removed_stale`` — the nested copy is
      never overwritten; if the removal raises OSError, the attempt degrades
      to the legacy ``kept`` counter instead of crashing the install;
    * external framework skills and user-authored skills are never touched;
    * no user content is ever deleted.

    Returns ``{"moved": [...], "kept": [...], "removed_stale": [...]}`` of flat
    paths (relative to ``project_path``) for reporting.
    """
    moved: List[str] = []
    kept: List[str] = []
    removed_stale: List[str] = []
    project_path = Path(project_path)
    internal_dir = project_path / ".specify" / "skills" / "internal"

    for decision in plan_flat_internal_skill_migrations(project_path):
        flat = project_path / decision["path"]
        target_rel = f".specify/skills/internal/{flat.name}"
        rejection = (
            _workspace_target_rejection(project_path, decision["path"])
            or _workspace_target_rejection(project_path, target_rel)
        )
        if rejection is not None:
            kept.append(decision["path"])
            continue
        if decision["action"] == "remove-stale":
            # Nested target already present — the flat copy is a stale duplicate
            # of a framework-owned name: remove it (counted as removed_stale)
            # rather than keeping a second, older, visible copy. The nested copy
            # is never overwritten. An OSError degrades to the legacy kept
            # counter so the install never crashes over a stale duplicate.
            try:
                shutil.rmtree(flat)
            except OSError:
                kept.append(decision["path"])
                continue
            removed_stale.append(decision["path"])
            continue
        # Lazy mkdir so a project with nothing to migrate never gains an empty
        # .specify/skills/internal/ directory.
        internal_dir.mkdir(parents=True, exist_ok=True)
        shutil.move(str(flat), str(internal_dir / flat.name))
        moved.append(decision["path"])

    if tracker:
        if moved or kept or removed_stale:
            detail = f"migrated {len(moved)} flat internal skill(s) to nested"
            if removed_stale:
                detail += (
                    f"; removed {len(removed_stale)} stale flat duplicate(s)"
                )
            if kept:
                detail += f"; kept {len(kept)} (stale duplicate removal failed)"
            tracker.complete("local-templates", detail)
        else:
            tracker.complete("local-templates", "no flat internal skills to migrate")

    return {"moved": moved, "kept": kept, "removed_stale": removed_stale}


# Junk entries never copied by copy_tree_with_rewrite (mirrors the sync-mirrors
# IGNORE set minus .gitkeep: install must keep .gitkeep so target projects track
# otherwise-empty scaffold dirs, matching plain shutil.copytree behavior).
COPY_TREE_IGNORE_NAMES = frozenset({"__pycache__", "node_modules", ".DS_Store"})


def copy_tree_with_rewrite(
    src: Path,
    dst: Path,
    ignore_names: Optional[AbstractSet[str]] = None,
) -> None:
    """Copy the ``src`` tree into ``dst``, rewriting path references on the way.

    Preserves ``shutil.copytree(dirs_exist_ok=True)`` merge semantics: files
    present in ``src`` are added/overwritten; existing ``dst`` files absent
    from ``src`` are never deleted. Every UTF-8-decodable file passes through
    :func:`rewrite_paths` so source-form references (``scripts/...``,
    ``skills/external/<name>/...``, ...) land in their ``.specify/`` runtime
    form; files that fail to decode are copied byte-identical. Junk entries in
    ``ignore_names`` (default :data:`COPY_TREE_IGNORE_NAMES`) are skipped at
    any depth.
    """
    ignored = COPY_TREE_IGNORE_NAMES if ignore_names is None else ignore_names
    if not src.exists():
        return
    dst.mkdir(parents=True, exist_ok=True)
    for src_item in sorted(src.rglob("*")):
        rel = src_item.relative_to(src)
        if any(part in ignored for part in rel.parts):
            continue
        dest_item = dst / rel
        if src_item.is_dir():
            dest_item.mkdir(parents=True, exist_ok=True)
            continue
        dest_item.parent.mkdir(parents=True, exist_ok=True)
        raw = src_item.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            dest_item.write_bytes(raw)
            shutil.copystat(src_item, dest_item)
            continue
        rewritten = rewrite_paths(text)
        if rewritten != text:
            dest_item.write_text(rewritten, encoding="utf-8")
            shutil.copystat(src_item, dest_item)
        else:
            shutil.copy2(src_item, dest_item)


def copy_local_templates(
    project_path: Path,
    ai_assistant: str,
    script_type: str,
    is_current_dir: bool = False,
    tracker: Optional[StepTracker] = None,
    summary: Optional["InitializationResultSummary"] = None,
) -> Path:
    """Copy local templates to create a new project.
    Returns project_path.
    """
    if ai_assistant not in AGENT_CONFIG:
        raise KeyError(ai_assistant)

    resource_path = get_resource_path()
    if not resource_path:
        raise RuntimeError("Local templates not found")

    if tracker:
        tracker.add("local-templates", "Using local templates")
        tracker.start("local-templates", "checking template structure")

    # Create project directory only if not using current directory
    if not is_current_dir:
        project_path.mkdir(parents=True, exist_ok=True)

    try:
        # Create the .specify directory structure that the original template expects
        specify_dir = project_path / ".specify"
        specify_dir.mkdir(exist_ok=True)

        # Copy the packaged seed: project anchors land at the `.specify/` root and the
        # declared seeded stores land as first-class top-level roots (Feature 105, C-7).
        seed_src = resource_path / "seed"
        if seed_src.exists():
            statement, layout_label = store_layout()
            retired_root = statement.get("retired_container")
            seeded = seeded_store_names(statement)

            # Project anchors live at the `.specify/` root, not under a store root.
            for filename in ("constitution.md", "features.md"):
                src_file = seed_src / filename
                dest_file = specify_dir / filename

                if src_file.exists():
                    if tracker:
                        tracker.start("local-templates", f"copying {filename}")

                    legacy_anchor = (
                        project_path / retired_root / filename if retired_root else None
                    )
                    if dest_file.exists():
                        console.print(
                            f"[yellow]Anchor {filename} already exists - skipping copy to preserve existing content[/yellow]"
                        )
                    elif legacy_anchor is not None and legacy_anchor.exists():
                        console.print(
                            f"[yellow]Anchor {filename} exists under the retired store root - "
                            f"skipping the placeholder copy; specify migrate will merge the legacy anchor[/yellow]"
                        )
                    else:
                        shutil.copy2(src_file, dest_file)
                        if tracker:
                            tracker.complete("local-templates", f"{filename} copied")
                else:
                    if tracker:
                        tracker.skip(
                            "local-templates", f"{filename} not found in source"
                        )

            # Seed each declared memory tier under its own top-level root. Existing files
            # are preserved to avoid clobbering user content; a degraded declaration read
            # prints the reader's absent label instead of inventing a tier roster (C-6).
            if layout_label:
                console.print(f"[yellow]{layout_label} - skipping the seeded memory tiers[/yellow]")
            for name in seeded:
                sub_dir = seed_src / name
                if not sub_dir.is_dir():
                    if tracker:
                        tracker.skip("local-templates", f"seed/{name} not found in source")
                    continue
                dest_sub = specify_dir / name
                if tracker:
                    tracker.start("local-templates", f"copying seed/{name}")
                for src_item in sub_dir.rglob("*"):
                    rel = src_item.relative_to(sub_dir)
                    dest_item = dest_sub / rel
                    if src_item.is_dir():
                        dest_item.mkdir(parents=True, exist_ok=True)
                    elif not dest_item.exists():
                        dest_item.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copy2(src_item, dest_item)
                dest_sub.mkdir(parents=True, exist_ok=True)
                if tracker:
                    tracker.complete("local-templates", f"seed/{name} copied")

        # Copy scripts directory
        if (resource_path / "scripts").exists():
            if tracker:
                tracker.start("local-templates", "copying scripts")
            copy_tree_with_rewrite(
                resource_path / "scripts",
                specify_dir / "scripts",
            )

            # Handle script type filtering if needed
            # Only bash scripts are supported now
            pass

        # Copy templates directory (excluding commands which will be handled specially)
        if (resource_path / "templates").exists():
            if tracker:
                tracker.start("local-templates", "copying templates")
            # Copy all templates except commands directory
            for item in (resource_path / "templates").iterdir():
                if item.name != "commands":
                    if item.is_dir():
                        copy_tree_with_rewrite(
                            item,
                            specify_dir / "templates" / item.name,
                        )
                    else:
                        specify_dir.mkdir(parents=True, exist_ok=True)
                        (specify_dir / "templates").mkdir(exist_ok=True)
                        shutil.copy2(item, specify_dir / "templates" / item.name)

        # Seed the tools anchor from its template (create-only): the Guide plus the
        # Helper Tools Index scaffold; an existing file is this project's own policy.
        tools_template = resource_path / "templates" / "tools.md"
        tools_state = specify_dir / "tools.md"
        if tools_template.is_file() and not tools_state.exists():
            if tracker:
                tracker.start("local-templates", "seeding tools.md")
            shutil.copy2(tools_template, tools_state)

        # Seed the git workflow state file from its initial policy template. Create-only:
        # an existing file is this project's declared policy (owned afterwards by the
        # git-utils skill's Bootstrap and observation flows) and is never overwritten.
        workflow_template = resource_path / "templates" / "workflow" / "git.md"
        workflow_state = specify_dir / "workflow" / "git.md"
        if workflow_template.is_file() and not workflow_state.exists():
            if tracker:
                tracker.start("local-templates", "seeding workflow/git.md")
            workflow_state.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(workflow_template, workflow_state)

        # Handle AI assistant specific command files through the support-set
        # mapping (same logic as release script): every official key has an
        # explicit mapping-driven surface; no generic fallback is reachable.
        if (resource_path / "templates" / "commands").exists():
            if tracker:
                tracker.start("local-templates", f"generating {ai_assistant} commands")
            generate_commands(
                ai_assistant,
                _ASSISTANT_EXTENSIONS[ai_assistant],
                _ASSISTANT_ARG_FORMATS.get(ai_assistant),
                project_path / _ASSISTANT_COMMAND_DIRS[ai_assistant],
                script_type,
            )

        # Also copy any root-level files that might be in the original project structure
        root_files = ["README.md", ".gitignore", "spec-driven.md", "LICENSE"]
        for file_name in root_files:
            # Look for these files in the parent directory of the module (src/specify_cli -> .. -> spec-kit root)
            src_file = MODULE_DIR.parent.parent / file_name
            if src_file.exists():
                shutil.copy2(src_file, project_path / file_name)
            else:
                # If not found in development structure, check if they exist at module level (installed package)
                src_file = MODULE_DIR / file_name
                if src_file.exists():
                    shutil.copy2(src_file, project_path / file_name)

        if ai_assistant == "codex":
            codexignore_template = resource_path / "templates" / "codexignore-template"
            if not codexignore_template.exists():
                fallback_template = (
                    MODULE_DIR.parent.parent / "templates" / "codexignore-template"
                )
                if fallback_template.exists():
                    codexignore_template = fallback_template
            if codexignore_template.exists():
                shutil.copy2(codexignore_template, project_path / ".codexignore")

        # Ship the framework-owned .specify/.gitignore so target projects ignore
        # the transient /speckit.history and /speckit.team .work/ scratch dirs
        # created inside their own .specify/ tree during daily development.
        gitignore_specify_template = (
            resource_path / "templates" / "gitignore-specify-template"
        )
        if not gitignore_specify_template.exists():
            fallback_template = (
                MODULE_DIR.parent.parent / "templates" / "gitignore-specify-template"
            )
            if fallback_template.exists():
                gitignore_specify_template = fallback_template
        if gitignore_specify_template.exists():
            shutil.copy2(gitignore_specify_template, specify_dir / ".gitignore")

        # Structural migration: relocate framework-INTERNAL skills a pre-layering
        # install left flat at .specify/skills/<name>/ into the nested runtime
        # location .specify/skills/internal/<name>/ (layer introduced 2026-10).
        # ORDER MATTERS: this must run BEFORE the two-layer skills copy below —
        # if the copy ran first, its internal layer would pre-create every nested
        # target and the whole migration would degrade to its "nested target
        # exists" branch, keeping all stale flat copies (the kept-15 upgrade
        # defect). The copy afterwards refreshes the relocated content in place.
        # Scope is strictly the enumerated framework-owned internal names;
        # external and user-authored skills are never touched.
        if tracker:
            tracker.start("local-templates", "migrating flat internal skills")
        migrate_flat_internal_skills(project_path, tracker)

        # Copy skills directory (two-layer source layout):
        #   skills/external/<name>/... -> .specify/skills/<name>/...   (flat)
        #   skills/internal/<name>/... -> .specify/skills/internal/<name>/... (nested)
        # Both layers go through copy_tree_with_rewrite so source-form refs
        # (skills/external/..., skills/internal/..., seed/...) land in their
        # .specify/ runtime form. Copies are additive; user-created skills in
        # the destination are never deleted.
        skills_src = resource_path / "skills"
        skills_dest = project_path / ".specify" / "skills"
        if (skills_src / "external").exists():
            if tracker:
                tracker.start("local-templates", "copying skills (external)")
            skills_dest.mkdir(parents=True, exist_ok=True)
            copy_tree_with_rewrite(skills_src / "external", skills_dest)
            if tracker:
                tracker.complete("local-templates", "skills (external) copied")
        if (skills_src / "internal").exists():
            if tracker:
                tracker.start("local-templates", "copying skills (internal)")
            (skills_dest / "internal").mkdir(parents=True, exist_ok=True)
            copy_tree_with_rewrite(skills_src / "internal", skills_dest / "internal")
            if tracker:
                tracker.complete("local-templates", "skills (internal) copied")

        # Copy agents directory (shipped Agent Templates -> .specify/agents/templates/)
        if (resource_path / "agents").exists():
            if tracker:
                tracker.start("local-templates", "copying agents")

            agents_dest = ensure_agent_layer_dirs(
                project_path,
                defaults_source=resource_path / "templates" / "execution-config-defaults.yaml",
            ) / "templates"

            # Agent templates carry source-form refs (e.g. shared/guidelines/
            # in the injected fast-fail clause) that need the .specify/ prefix
            # in client projects; rewrite is a no-op for ref-free files.
            copy_tree_with_rewrite(
                resource_path / "agents",
                agents_dest,
            )
            if tracker:
                tracker.complete("local-templates", "agents copied")

        # Copy shared directory (shared reference documents)
        if (resource_path / "shared").exists():
            if tracker:
                tracker.start("local-templates", "copying shared")

            shared_dest = project_path / ".specify" / "shared"
            shared_dest.mkdir(parents=True, exist_ok=True)

            copy_tree_with_rewrite(
                resource_path / "shared",
                shared_dest,
            )
            if tracker:
                tracker.complete("local-templates", "shared copied")

        if ai_assistant in _SKILLS_SYMLINK_ASSISTANTS:
            agent_folder = AGENT_CONFIG[ai_assistant]["folder"].rstrip("/")
            if tracker:
                tracker.start(
                    "local-templates",
                    f"linking {agent_folder}/skills to .specify/skills",
                )
            ensure_specify_symlink(project_path, agent_folder, "skills")
            if tracker:
                tracker.complete(
                    "local-templates", f"{agent_folder}/skills symlink ready"
                )

        # Agent distribution: render the neutral metadata into the target
        # tool's own agent format as real files (Feature 044; the per-file
        # symlink model is retired). Annotated rows skip silently per FR-012/FR-014.
        agent_row = _AGENT_METADATA_MAPPING.get(ai_assistant)
        if agent_row and agent_row["mode"] == "render":
            if tracker:
                tracker.start(
                    "local-templates",
                    f"rendering agents for {ai_assistant}",
                )
            render_stats = render_agents_for_tool(project_path, ai_assistant)
            render_summary = (
                f"rendered {render_stats['rendered']} agents for {ai_assistant}"
            )
            if render_stats["backups"]:
                render_summary += f" ({len(render_stats['backups'])} hand-edited backups)"
            if render_stats["unmapped"]:
                render_summary += (
                    f"; unmapped intents on {len(render_stats['unmapped'])} agent(s)"
                )
                unmapped_keys = sorted(
                    {
                        key
                        for keys in render_stats["unmapped"].values()
                        for key in keys
                    }
                )
                if unmapped_keys:
                    render_summary += f": {', '.join(unmapped_keys)}"
            if tracker:
                tracker.complete("local-templates", render_summary)

        # Structural cleanup: remove obsolete framework-owned skills, commands,
        # and templates left behind by earlier versions (upgrade path), plus the
        # seven removed-product legacy candidate kinds (successfully disposed
        # legacy candidates may prune empty ancestors up to removed product
        # roots). Scope is strictly the framework's own enumerated artifacts;
        # user content is safe.
        if tracker:
            tracker.start("local-templates", "cleaning obsolete framework assets")
        cleanup_obsolete_framework_assets(
            project_path, ai_assistant, tracker, summary=summary
        )

    except Exception as e:
        last_step = ""
        if tracker:
            last_step = next(
                (
                    s["detail"]
                    for s in tracker.steps
                    if s["key"] == "local-templates"
                ),
                "",
            )
        step_prefix = f"failed during '{last_step}': " if last_step else ""
        message = f"{step_prefix}{type(e).__name__}: {e}"
        if tracker:
            tracker.error("local-templates", message)
        else:
            console.print(
                f"[red]Error copying local templates:[/red] {escape(message)}"
            )
        # Clean up project directory if created and not current directory
        if not is_current_dir and project_path.exists():
            shutil.rmtree(project_path)
        raise

    return project_path


# ---------------------------------------------------------------------------
# Migrate engine foundation (Feature 097)
#
# The shared model, receipt store, workspace-kind resolution and client
# reference tree for `specify migrate`. Dimension tokens/order are owned by
# data-model.md E-8 and the disposition domain by requirements.md FR-014; the
# constants below are the executable mirror the contract tests compare against
# those owner files.
# ---------------------------------------------------------------------------

# MIGRATE-ENGINE:START — pinned migrate segment (097 contract test T013 scans it)
# The five original tokens stay present, unchanged and in order, as the prefix;
# ``store-layout`` is appended last (105 contracts/migrate-store-layout.md M-1).
MIGRATE_DIMENSIONS = (
    "templates-generated",
    "anchor-layout",
    "compat-links",
    "mirror-consistency",
    "migration-residue",
    "store-layout",
)
_MIGRATE_DIMENSION_INDEX = {
    name: index for index, name in enumerate(MIGRATE_DIMENSIONS)
}

# Closed six-value disposition domain (FR-014; order and tokens are the
# owner's — the contract test extracts them from the requirements file).
MIGRATE_DISPOSITIONS = (
    "converged",
    "write",
    "replace",
    "archive",
    "refuse",
    "blocked",
)

MIGRATE_ITEM_STATUSES = ("planned", "done", "refused", "blocked", "failed")
MIGRATE_MECHANISMS = (
    "copy",
    "replace",
    "archive",
    "relocate",
    "symlink",
    "anchor-engine",
    "mirror-engine",
    "none",
)

MIGRATE_RECEIPT_VERSION = 2
MIGRATE_RECEIPT_STATUSES = ("running", "completed", "aborted")


def migrate_item_id(dimension: str, target: str) -> str:
    """Stable DiffItem id — sha1(dimension|target) prefix (data-model.md E-1)."""
    return hashlib.sha1(f"{dimension}|{target}".encode("utf-8")).hexdigest()[:12]


class MigrateItem:
    """One reviewable difference item (data-model.md E-1).

    Validation enforces the E-1 rules that are machine-decidable: the closed
    dimension/disposition domains, and the reason obligations for ``refuse``
    (non-empty, naming both candidates) and ``blocked`` (non-empty, the
    missing archive path).
    """

    def __init__(self, dimension, target, current, expected, disposition, *,
                 mechanism="none", evidence=None, archiveTo=None, status="", reason=None,
                 entries=None):
        self.dimension = dimension
        self.target = target
        self.current = current
        self.expected = expected
        self.disposition = disposition
        self.mechanism = mechanism
        self.evidence = list(evidence or [])
        self.archiveTo = archiveTo
        self.reason = reason or None
        # E-4 rows: present on `store-layout` archive items (None elsewhere, so
        # every pre-existing item keeps its exact serialized payload).
        self.entries = (
            [dict(row) for row in entries] if entries is not None else None
        )
        self.status = status or {
            "refuse": "refused",
            "blocked": "blocked",
        }.get(disposition, "planned")
        self._validate()

    def _validate(self):
        if self.dimension not in MIGRATE_DIMENSIONS:
            raise ValueError(f"unknown migration dimension: {self.dimension!r}")
        if self.disposition not in MIGRATE_DISPOSITIONS:
            raise ValueError(
                f"disposition outside the FR-014 domain: {self.disposition!r}"
            )
        if self.mechanism not in MIGRATE_MECHANISMS:
            raise ValueError(f"unknown migration mechanism: {self.mechanism!r}")
        if self.status not in MIGRATE_ITEM_STATUSES:
            raise ValueError(f"unknown migration item status: {self.status!r}")
        if self.disposition == "refuse":
            if self.status != "refused":
                raise ValueError("refuse items must carry status 'refused'")
            if self.archiveTo is not None:
                raise ValueError("refuse items never archive (archiveTo must be null)")
            if not self.reason:
                raise ValueError(
                    "refuse items require a non-empty reason naming both candidates"
                )
            if not self.current or self.current not in self.reason:
                raise ValueError("refuse reason must name the existing candidate")
            if not self.expected or self.expected not in self.reason:
                raise ValueError("refuse reason must name the expected candidate")
        if self.disposition == "blocked":
            if self.status != "blocked":
                raise ValueError("blocked items must carry status 'blocked'")
            if not self.reason:
                raise ValueError(
                    "blocked items require a non-empty reason (missing archive path)"
                )
        if self.status in ("refused", "blocked", "failed") and not self.reason:
            raise ValueError(f"status {self.status!r} requires a non-empty reason")

    @property
    def id(self) -> str:
        return migrate_item_id(self.dimension, self.target)

    def to_dict(self) -> dict:
        payload = {
            "id": self.id,
            "dimension": self.dimension,
            "target": self.target,
            "current": self.current,
            "expected": self.expected,
            "disposition": self.disposition,
            "mechanism": self.mechanism,
            "evidence": list(self.evidence),
            "archiveTo": self.archiveTo,
            "status": self.status,
            "reason": self.reason,
        }
        if self.entries is not None:
            payload["entries"] = [dict(row) for row in self.entries]
        return payload


def make_refuse_item(dimension, target, *, current, expected, note=""):
    """A conflict item: names both candidates and never picks a winner."""
    reason = (
        f"conflict — existing candidate: {current}; expected candidate: {expected}"
    )
    if note:
        reason += f"; {note}"
    return MigrateItem(dimension, target, current, expected, "refuse", reason=reason)


def make_blocked_item(
    dimension,
    target,
    *,
    current,
    expected,
    reason="destructive action has no archive step; refusing to execute it",
):
    """A destructive item with no archive-first execution path."""
    return MigrateItem(
        dimension, target, current, expected, "blocked", reason=reason
    )


def make_platform_refuse_item(dimension, target, *, current, expected):
    """A platform-degradation refusal: this host cannot create symlinks."""
    reason = (
        "platform-no-symlink — existing candidate: "
        f"{current}; expected candidate: {expected}; "
        "this host cannot create symbolic links"
    )
    return MigrateItem(
        dimension, target, current, expected, "refuse", reason=reason
    )


def _migrate_item_sort_key(item: MigrateItem):
    return (
        _MIGRATE_DIMENSION_INDEX[item.dimension],
        item.target,
        item.current,
        item.expected,
        item.disposition,
        item.mechanism,
        item.reason or "",
    )


def migrate_normalize_items(items) -> List[MigrateItem]:
    """Sort by (E-8 dimension order, target) and collapse duplicate keys.

    The full sort key includes the content fields so the surviving item of a
    duplicate ``(dimension, target)`` pair is independent of input order —
    repeated dry-runs on one tree serialize byte-identically (FR-006).
    """
    normalized: List[MigrateItem] = []
    seen = set()
    for item in sorted(items, key=_migrate_item_sort_key):
        key = (item.dimension, item.target)
        if key in seen:
            continue
        seen.add(key)
        normalized.append(item)
    return normalized


class MigratePlan:
    """A reviewable difference plan (data-model.md E-2)."""

    def __init__(self, mode="dry-run", workspace="", workspace_kind="client",
                 items=None, notes=None, pointers=None):
        self.planVersion = 1
        self.mode = mode
        self.workspace = str(workspace)
        self.workspace_kind = workspace_kind
        self.items = migrate_normalize_items(list(items or []))
        self.notes = list(notes or [])
        self.pointers = list(pointers or [])

    def summary(self) -> dict:
        by_dimension = {dimension: 0 for dimension in MIGRATE_DIMENSIONS}
        by_disposition: Dict[str, int] = {}
        for item in self.items:
            by_dimension[item.dimension] += 1
            by_disposition[item.disposition] = (
                by_disposition.get(item.disposition, 0) + 1
            )
        ordered_dispositions = {
            disposition: by_disposition[disposition]
            for disposition in MIGRATE_DISPOSITIONS
            if disposition in by_disposition
        }
        return {
            "total": len(self.items),
            "byDimension": by_dimension,
            "byDisposition": ordered_dispositions,
        }

    def to_payload(self) -> dict:
        """Deterministic plan payload — the byte-identical comparison surface.

        Volatile fields (workspace absolute path, run id, timestamps) stay out;
        the subcommand composes them into the C-4 envelope at emission time.
        """
        return {
            "planVersion": self.planVersion,
            "mode": self.mode,
            "workspaceKind": self.workspace_kind,
            "items": [item.to_dict() for item in self.items],
            "summary": self.summary(),
            "notes": list(self.notes),
            "pointers": list(self.pointers),
        }

    def to_json(self) -> str:
        return json.dumps(self.to_payload(), ensure_ascii=False, indent=2) + "\n"

    def to_text(self) -> str:
        lines = [
            f"migrate plan — mode={self.mode}, workspace-kind={self.workspace_kind}, "
            f"items={len(self.items)}"
        ]
        for dimension in MIGRATE_DIMENSIONS:
            dimension_items = [
                item for item in self.items if item.dimension == dimension
            ]
            if not dimension_items:
                continue
            lines.append(f"[{dimension}] ({len(dimension_items)})")
            for item in dimension_items:
                line = (
                    f"  {item.target}: {item.current} -> {item.expected}"
                    f" [{item.disposition}] ({item.mechanism})"
                )
                if item.evidence:
                    line += " evidence=" + ", ".join(item.evidence)
                if item.reason:
                    line += f" reason={item.reason}"
                lines.append(line)
        for note in self.notes:
            lines.append(f"note: {note}")
        return "\n".join(lines) + "\n"


def _migrate_utc_iso(moment: Optional[datetime] = None) -> str:
    return (moment or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")


def migrate_run_id(now: Optional[datetime] = None) -> str:
    """Run id ``YYYYMMDDTHHMMSSZ-<8 hex>`` (data-model.md E-3)."""
    moment = now or datetime.now(timezone.utc)
    return moment.strftime("%Y%m%dT%H%M%SZ") + "-" + secrets.token_hex(4)


def migrate_receipts_dir(workspace) -> Path:
    """Per-run receipt store root (one file per run, never an aggregate)."""
    return Path(workspace) / ".specify" / "migrate" / "receipts"


def migrate_legacy_receipts_dir(workspace):
    """The pre-105 receipt location, derived from the declaration (never a literal).

    Read-only transition input (M-6): before the ``migrate`` store has been
    relocated, the resume scan may read the retired container's receipts. The
    path is a projection of the declaration's ``retired_container`` (L-5/A-8).
    """
    statement, label = store_layout()
    if label:
        return None
    retired = statement.get("retired_container")
    if not isinstance(retired, str) or not retired:
        return None
    return Path(workspace) / retired / "migrate" / "receipts"


def create_migrate_receipt(
    workspace,
    *,
    run_id: Optional[str] = None,
    now: Optional[datetime] = None,
):
    """Exclusively create this run's receipt in ``running`` state.

    Returns ``(run_id, path)``. The exclusive create is what keeps two
    concurrent writers on distinct paths; an explicitly supplied colliding
    run id raises instead of touching the other run's file.
    """
    receipts = migrate_receipts_dir(workspace)
    receipts.mkdir(parents=True, exist_ok=True)
    moment = now or datetime.now(timezone.utc)
    while True:
        candidate = run_id or migrate_run_id(moment)
        path = receipts / f"{candidate}.json"
        try:
            descriptor = os.open(
                str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644
            )
        except FileExistsError:
            if run_id is not None:
                raise
            continue
        payload = {
            "receiptVersion": MIGRATE_RECEIPT_VERSION,
            "runId": candidate,
            "mode": "apply",
            "status": "running",
            "startedAt": _migrate_utc_iso(moment),
            "finishedAt": None,
            "workspace": str(Path(workspace).resolve()),
            "resumedFrom": None,
            "source": {},
            "target": {},
            "outcome": None,
            "exitCode": None,
            "items": [],
            "archives": [],
            "recover": [],
            "storeLayout": _migrate_empty_store_layout(),
            "notes": [],
            "pointers": [],
        }
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            handle.write(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
        return candidate, path


def _write_migrate_receipt(path, payload) -> Path:
    path = Path(path)
    part = path.with_suffix(".json.tmp")
    part.parent.mkdir(parents=True, exist_ok=True)
    part.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    os.replace(str(part), str(path))
    return path


def update_migrate_receipt(path, **fields) -> dict:
    """Update this run's own receipt file; no other run's file is touched."""
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    payload.update(fields)
    _write_migrate_receipt(path, payload)
    return payload


def complete_migrate_receipt(path, *, finished_at: Optional[str] = None, **fields) -> dict:
    """Close a run: ``running`` -> ``completed`` with a finish timestamp."""
    return update_migrate_receipt(
        path,
        status="completed",
        finishedAt=finished_at or _migrate_utc_iso(),
        **fields,
    )


def persist_migrate_receipt(workspace, receipt: dict) -> Optional[Path]:
    """Persist an apply-mode receipt; dry-run receipts never land on disk."""
    if receipt.get("mode") != "apply":
        return None
    path = migrate_receipts_dir(workspace) / f"{receipt['runId']}.json"
    return _write_migrate_receipt(path, receipt)


# ---------------------------------------------------------------------------
# Version records (FR-020) and the resume scan (C-7)
# ---------------------------------------------------------------------------

MIGRATE_SOURCE_STAMP_REL = ".specify/source.json"


def migrate_cli_version() -> str:
    """The running CLI's distribution version — record only (FR-020)."""
    try:
        from importlib import metadata
    except ImportError:  # pragma: no cover - the module guard requires py>=3.8
        return "unavailable"
    try:
        return metadata.version("specify-cli")
    except metadata.PackageNotFoundError:
        return "unavailable"


def migrate_source_record(workspace) -> dict:
    """Read the workspace's 043 source stamp — record only (FR-020).

    Absence or unreadability is data: ``unavailable`` plus a reason, never a
    guess. No disposition may read this record; it only states which source
    version the workspace came from.
    """
    path = Path(workspace) / MIGRATE_SOURCE_STAMP_REL
    record = {
        "stampFile": None,
        "frameworkCommit": "unavailable",
        "stampedAt": None,
        "reason": None,
    }
    if not path.is_file():
        record["reason"] = ".specify/source.json absent (pre-043 workspace)"
        return record
    record["stampFile"] = MIGRATE_SOURCE_STAMP_REL
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        record["reason"] = (
            ".specify/source.json unreadable: " + exc.__class__.__name__
        )
        return record
    if not isinstance(payload, dict):
        record["reason"] = ".specify/source.json is not a JSON object"
        return record
    commit = payload.get("commit")
    stamped_at = payload.get("stamped_at")
    if isinstance(commit, str) and commit:
        record["frameworkCommit"] = commit
    if isinstance(stamped_at, str) and stamped_at:
        record["stampedAt"] = stamped_at
    if record["frameworkCommit"] == "unavailable":
        stamp_reason = payload.get("reason")
        record["reason"] = (
            stamp_reason
            if isinstance(stamp_reason, str) and stamp_reason
            else "source stamp records no commit id"
        )
    return record


def migrate_target_record() -> dict:
    """The running CLI's own version and framework commit — record only."""
    resolved = resolve_source_commit()
    return {
        "cliVersion": migrate_cli_version(),
        "frameworkCommit": resolved["commit"] or "unavailable",
        "origin": resolved["origin"],
    }


def load_migrate_resume_state(workspace):
    """The nearest resumable receipt of this workspace (C-7 resume / M-6).

    A crashed apply leaves its receipt ``running`` (or ``aborted`` after a
    store-layout failure); the next run continues from that receipt's own items
    and ``archiveTo`` paths — never from paths the new run computes. A receipt
    that a completed receipt records as ``resumedFrom`` is superseded and never
    offered again (read-only: no receipt is rewritten or deleted). The pre-105
    receipt location is read as a declaration-derived transition input (M-6/A-8).
    """
    scan_dirs = [migrate_receipts_dir(workspace)]
    legacy = migrate_legacy_receipts_dir(workspace)
    if legacy is not None:
        scan_dirs.append(legacy)
    candidates = []
    superseded = set()
    seen_runs = set()
    for receipts in scan_dirs:
        if not receipts.is_dir():
            continue
        for path in sorted(receipts.glob("*.json")):
            try:
                payload = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if not isinstance(payload, dict):
                continue
            status = payload.get("status")
            if status == "completed":
                resumed_from = payload.get("resumedFrom")
                if isinstance(resumed_from, str) and resumed_from:
                    superseded.add(resumed_from)
                continue
            if status not in ("running", "aborted"):
                continue
            run_id = str(payload.get("runId") or path.stem)
            if run_id in seen_runs:
                continue
            seen_runs.add(run_id)
            started = str(payload.get("startedAt") or "")
            # A still-running receipt outranks an aborted one; within a class the
            # most recent start wins (M-6: "the last aborted").
            rank = 1 if status == "running" else 0
            candidates.append((rank, started, run_id, path, payload))
    candidates = [entry for entry in candidates if entry[2] not in superseded]
    if not candidates:
        return None
    _rank, started, run_id, path, payload = max(candidates, key=lambda entry: entry[:3])
    items = [
        item for item in (payload.get("items") or []) if isinstance(item, dict)
    ]
    archives_by_path = {}
    for entry in payload.get("archives") or []:
        if not isinstance(entry, dict):
            continue
        target = entry.get("path")
        archive_to = entry.get("archiveTo")
        if (
            isinstance(target, str) and target
            and isinstance(archive_to, str) and archive_to
        ):
            archives_by_path[target] = entry
    store_entries = {}
    for item in items:
        if item.get("dimension") != "store-layout":
            continue
        target = item.get("target")
        rows = item.get("entries")
        if isinstance(target, str) and isinstance(rows, list):
            store_entries[target] = [row for row in rows if isinstance(row, dict)]
    return {
        "runId": run_id,
        "receiptPath": path,
        "status": payload.get("status"),
        "items": items,
        "itemsDone": sum(1 for item in items if item.get("status") == "done"),
        "archivesByPath": archives_by_path,
        "storeEntries": store_entries,
    }


def migrate_resume_note(resume) -> str:
    """The interrupted stage, reported in plan notes and the new receipt (C-7/M-6)."""
    return (
        f"resume: interrupted apply {resume['runId']} "
        f"(status={resume.get('status') or 'running'}) — "
        f"recorded stage {resume['itemsDone']}/{len(resume['items'])} items done, "
        f"{len(resume['archivesByPath'])} archived object(s) kept; "
        "continuing from that receipt"
    )


def detect_migrate_workspace_kind(workspace) -> str:
    """``framework-source`` iff ``skills/external/`` is a directory.

    Same guard as sanitize-utils' legacy-residue checker (data-model.md E-6);
    no version marker and no source-version branch (FR-005, FR-020).
    """
    workspace = Path(workspace)
    if (workspace / "skills" / "external").is_dir():
        return "framework-source"
    return "client"


def resolve_migrate_engine_dir(workspace, workspace_kind: Optional[str] = None) -> Path:
    """Engine loading point: installed assets for clients, own copy for the source tree."""
    workspace = Path(workspace)
    kind = workspace_kind or detect_migrate_workspace_kind(workspace)
    if kind == "framework-source":
        return workspace / ".specify" / "scripts" / "python"
    resource_root = get_resource_path()
    if resource_root is None:
        raise RuntimeError(
            "Local templates not found — the installed asset root is unavailable"
        )
    return Path(resource_root) / "scripts" / "python"


def detect_migrate_tool_surfaces(workspace) -> Dict[str, str]:
    """Assistant key -> command dir, restricted to dirs present in the workspace."""
    workspace = Path(workspace)
    surfaces: Dict[str, str] = {}
    for assistant, rel in _ASSISTANT_COMMAND_DIRS.items():
        if (workspace / rel).is_dir():
            surfaces[assistant] = rel
    return surfaces


def detect_migrate_script_variant(workspace, surfaces: Optional[Dict[str, str]] = None) -> str:
    """``ps`` when an existing generated copy references ``.ps1``, else ``sh``."""
    workspace = Path(workspace)
    if surfaces is None:
        surfaces = detect_migrate_tool_surfaces(workspace)
    for rel in surfaces.values():
        command_dir = workspace / rel
        for path in sorted(command_dir.glob("*.md")):
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            if ".ps1" in text:
                return "ps"
    return "sh"


@contextmanager
def build_client_reference_tree(workspace):
    """Project the installed assets into a transient reference tree (E-7).

    Runs the init copy mechanism (``copy_local_templates``, which itself uses
    ``rewrite_paths`` and ``generate_commands``) against a temporary directory,
    adds the generated command surfaces for every detected tool directory, and
    removes the tree in ``finally``. The workspace itself is never written —
    the zero-write dry-run precondition depends on that.
    """
    workspace = Path(workspace)
    surfaces = detect_migrate_tool_surfaces(workspace)
    script_variant = detect_migrate_script_variant(workspace, surfaces)
    primary = next(iter(surfaces), _OFFICIAL_ASSISTANT_KEYS[0])
    temp_root = tempfile.TemporaryDirectory(prefix="specify-migrate-")
    try:
        reference_root = Path(temp_root.name)
        copy_local_templates(
            reference_root, primary, script_variant, is_current_dir=True
        )
        for assistant, rel in surfaces.items():
            if assistant == primary:
                continue
            generate_commands(
                assistant,
                _ASSISTANT_EXTENSIONS.get(assistant, "md"),
                _ASSISTANT_ARG_FORMATS.get(assistant, "$ARGUMENTS"),
                reference_root / rel,
                script_variant,
            )
        yield reference_root
    finally:
        temp_root.cleanup()


# ---------------------------------------------------------------------------
# Outcome map, static pointer, run context (FR-013, FR-019)
# ---------------------------------------------------------------------------

# Stable outcome -> exit mapping (contracts/migrate-cli.md C-3); the contract
# test compares this dict against the FR-019 table read from requirements.md.
MIGRATE_OUTCOME_EXIT_CODES = {
    "clean": 0,
    "planned": 1,
    "applied": 0,
    "blocked": 3,
}
MIGRATE_INPUT_ERROR_EXIT = 2

# Destructive-criteria owner (pointer only — the owner's list is never restated
# here). The classifier below is the executable projection of that owner onto
# the FR-014 disposition domain.
MIGRATE_DESTRUCTIVE_CRITERIA_POINTER = (
    ".specify/shared/guidelines/confirmation-gates.md"
)

# Dispositions in the destructive class (FR-015): `archive` moves or removes an
# existing object and `replace` overwrites existing content. Archive-first
# execution (a receipt records every original's recovery path) makes them
# reversible and auto-executable; the executor blocks only an item whose
# mechanism is `none` (no archive step). `write` creates a missing object.
MIGRATE_DESTRUCTIVE_DISPOSITIONS = ("archive", "replace")


def migrate_is_destructive(item) -> bool:
    """Whether this item's disposition is in the destructive class.

    The criteria themselves are owned by
    ``.specify/shared/guidelines/confirmation-gates.md``; this function is the
    executable projection of that owner onto the FR-014 disposition domain.
    Archive-first execution makes the class reversible; only a destructive
    item with no archive path is blocked.
    """
    return item.disposition in MIGRATE_DESTRUCTIVE_DISPOSITIONS


# E-9: a constant, non-probed pointer. goal/team archive migration stays owned
# by /speckit.anchor `migrate-archive`; this command never detects or disposes it.
MIGRATE_STATIC_POINTERS = (
    {
        "topic": "goal-team-archive-migration",
        "ownerCommand": "/speckit.anchor",
        "ownerEngine": "scripts/python/goal-utils.py --action migrate-archive",
        "note": (
            "goal/team archive migration is owned by /speckit.anchor "
            "(migrate-archive); specify migrate neither detects nor disposes it. "
            "/speckit.goal serves action-level, step-shaped guidance only and "
            "carries no migrate-archive mode"
        ),
    },
)


class MigrateEngineError(RuntimeError):
    """A consumed engine failed in a way the command cannot proceed past."""


class MigrateContext:
    """Per-run planning context shared by the five dimension planners."""

    def __init__(self, workspace, workspace_kind, engine_dir, surfaces=None):
        self.workspace = Path(workspace)
        self.workspace_kind = workspace_kind
        self.engine_dir = Path(engine_dir)
        self.surfaces = dict(surfaces or {})
        self.reference_root = None
        self.run_id = None
        self.resume = None
        self.notes = []
        self.archives = []
        self.mirror_items = None


def migrate_placeholder_dir():
    """The packaged placeholder anchors, used to recognise stub anchor files."""
    resource = get_resource_path()
    if resource is None:
        return None
    candidate = Path(resource) / "seed"
    return candidate if candidate.is_dir() else None


def migrate_symlink_supported() -> bool:
    """Zero-write probe: can this host create symlinks at all?

    Probes inside a system temporary directory; the workspace is never touched,
    so a dry-run keeps its zero-write invariant even when the probe fails.
    """
    if not hasattr(os, "symlink"):
        return False
    try:
        with tempfile.TemporaryDirectory(
            prefix="specify-migrate-link-probe-"
        ) as probe:
            os.symlink("target", str(Path(probe) / "link"))
        return True
    except OSError:
        return False


def _migrate_ws_rel(workspace, path) -> str:
    try:
        return Path(path).relative_to(Path(workspace)).as_posix()
    except ValueError:
        return Path(path).as_posix()


def _migrate_engine_module(engine_dir, filename):
    """Load a sibling engine in-process (read-only consumption, FR-010)."""
    import importlib.util

    path = Path(engine_dir) / filename
    if not path.is_file():
        raise MigrateEngineError(f"engine not found: {path}")
    module_name = "_migrate_engine_" + hashlib.sha1(
        str(path).encode("utf-8")
    ).hexdigest()[:10]
    cached = sys.modules.get(module_name)
    if cached is not None:
        return cached
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    sys.modules[module_name] = module
    return module


def _migrate_run_engine(script, args, cwd):
    proc = subprocess.run(
        [sys.executable, str(script)] + list(args),
        cwd=str(cwd),
        capture_output=True,
        text=True,
        timeout=300,
    )
    return proc.returncode, proc.stdout, proc.stderr


# ---------------------------------------------------------------------------
# Planner — five dimensions in E-8 order (contracts/migrate-engine.md C-1/C-4)
# ---------------------------------------------------------------------------

_MIGRATE_SURFACE_EVIDENCE_PREFIXES = (
    (".specify/skills/internal/", "skills/internal/"),
    (".specify/skills/", "skills/external/"),
    (".specify/agents/templates/", "agents/"),
    (".specify/templates/", "templates/"),
    (".specify/scripts/", "scripts/"),
    (".specify/shared/", "shared/"),
)


def _migrate_owner_evidence(rel, surfaces):
    """Map a runtime-relative path back to its owner (installed asset) path."""
    for prefix, source_prefix in _MIGRATE_SURFACE_EVIDENCE_PREFIXES:
        if rel.startswith(prefix):
            return source_prefix + rel[len(prefix):]
    for dir_rel in (surfaces or {}).values():
        if rel.startswith(dir_rel + "/"):
            name = rel[len(dir_rel) + 1:]
            pieces = name.split(".")
            if len(pieces) >= 2 and pieces[0] == "speckit":
                return f"templates/commands/{pieces[1]}.md"
            return f"{dir_rel}/{name}"
    return rel


def _migrate_ignored_or_excluded(rel_parts):
    if any(part in COPY_TREE_IGNORE_NAMES for part in rel_parts):
        return True
    # Caller runtime data under .specify/skills/ is never compared (C-4).
    return "site" in rel_parts and rel_parts[:2] == (".specify", "skills")


def _migrate_iter_reference_files(reference_root, rel_prefix):
    base = Path(reference_root) / rel_prefix
    if not base.is_dir():
        return
    for path in sorted(base.rglob("*")):
        rel = path.relative_to(reference_root)
        if _migrate_ignored_or_excluded(rel.parts):
            continue
        if path.is_file() and not path.is_symlink():
            yield rel.as_posix()


def _migrate_iter_workspace_files(workspace, rel_prefix):
    base = Path(workspace) / rel_prefix
    if not base.is_dir():
        return
    for path in sorted(base.rglob("*")):
        rel = path.relative_to(workspace)
        if _migrate_ignored_or_excluded(rel.parts):
            continue
        if path.is_symlink() or path.is_file():
            yield rel.as_posix()


def _migrate_compare_surface(ctx, rel_prefix, dimension, *, extras=False):
    """Compare one runtime surface against the transient reference tree.

    Only files present in the reference tree are candidates (C-4); extras are
    candidates solely for the strict `.specify/scripts` pair.
    """
    items = []
    reference_files = set(
        _migrate_iter_reference_files(ctx.reference_root, rel_prefix)
    )
    for rel in sorted(reference_files):
        reference = Path(ctx.reference_root) / rel
        target = ctx.workspace / rel
        evidence = [_migrate_owner_evidence(rel, ctx.surfaces)]
        item = None
        if target.is_symlink() or (target.exists() and not target.is_file()):
            item = MigrateItem(
                dimension, rel, "exists-not-file",
                "byte-equal to installed asset", "replace",
                mechanism="replace", evidence=evidence,
            )
        elif not target.exists():
            item = MigrateItem(
                dimension, rel, "missing",
                "byte-equal to installed asset", "write",
                mechanism="copy", evidence=evidence,
            )
        elif reference.read_bytes() != target.read_bytes():
            item = MigrateItem(
                dimension, rel, "differs",
                "byte-equal to installed asset", "replace",
                mechanism="replace", evidence=evidence,
            )
        if item is not None:
            item._source = str(reference)
            items.append(item)
    if extras:
        for rel in _migrate_iter_workspace_files(ctx.workspace, rel_prefix):
            if rel in reference_files:
                continue
            items.append(
                MigrateItem(
                    dimension, rel, "extra file (no installed source)",
                    "absent (archived, recoverable)", "archive",
                    mechanism="archive",
                    evidence=[f"strict mirror pair: {rel_prefix}"],
                )
            )
    return items


def _migrate_obsolete_decisions(ctx):
    """Union of the init decision function over every detected tool surface."""
    assistants = sorted(ctx.surfaces) or [_OFFICIAL_ASSISTANT_KEYS[0]]
    seen = {}
    for assistant in assistants:
        for decision in plan_obsolete_framework_asset_removals(
            ctx.workspace, assistant
        ):
            if _workspace_target_rejection(ctx.workspace, decision["path"]) is not None:
                continue
            seen.setdefault(decision["path"], decision)
    return [seen[path] for path in sorted(seen)]


def _migrate_obsolete_items(ctx, dimension, kinds):
    items = []
    for decision in _migrate_obsolete_decisions(ctx):
        if decision["kind"] not in kinds:
            continue
        if _workspace_target_rejection(ctx.workspace, decision["path"]) is not None:
            continue
        items.append(
            MigrateItem(
                dimension, decision["path"], "registry-listed",
                "absent (archived, recoverable)", "archive",
                mechanism="archive",
                evidence=[
                    "src/specify_cli/__init__.py"
                    "#plan_obsolete_framework_asset_removals:"
                    + decision["kind"]
                ],
            )
        )
    return items


_MIGRATE_DRIFT_LINE_RE = re.compile(
    r"^(MISS|DIFF\[projected\]|DIFF|ORPHAN)\s+(\S+)"
)


def _migrate_dimension_for_mirror_path(path):
    if path.startswith(".specify/scripts") or path.startswith(".specify/shared"):
        return "mirror-consistency"
    return "templates-generated"


def _migrate_collect_sync_mirror_items(ctx):
    script = Path(ctx.engine_dir) / "sync-mirrors.py"
    if not script.is_file():
        raise MigrateEngineError(f"engine not found: {script}")
    engine = _migrate_engine_module(ctx.engine_dir, "sync-mirrors.py")
    rc, stdout, stderr = _migrate_run_engine(script, ["--check"], cwd=ctx.workspace)
    if rc not in (0, 2):
        raise MigrateEngineError(
            f"sync-mirrors --check failed (exit {rc}): {stderr.strip()}"
        )
    pairs = sorted(engine.MIRROR_PAIRS, key=lambda pair: len(pair[1]), reverse=True)
    items = []
    for line in stdout.splitlines():
        match = _MIGRATE_DRIFT_LINE_RE.match(line.strip())
        if not match:
            continue
        kind, path = match.group(1), match.group(2)
        pair = next(
            (
                candidate
                for candidate in pairs
                if path == candidate[1] or path.startswith(candidate[1] + "/")
            ),
            None,
        )
        if pair is None:
            continue
        rel_in_pair = path[len(pair[1]):].lstrip("/")
        source_rel = pair[0] + ("/" + rel_in_pair if rel_in_pair else "")
        dimension = _migrate_dimension_for_mirror_path(path)
        evidence = [f"scripts/python/sync-mirrors.py#--check:{kind}"]
        if kind == "MISS":
            item = MigrateItem(
                dimension, path, "missing in mirror",
                f"mirror of {source_rel}", "write",
                mechanism="mirror-engine", evidence=evidence,
            )
        elif kind.startswith("DIFF"):
            item = MigrateItem(
                dimension, path, "differs from source",
                f"mirror of {source_rel}", "replace",
                mechanism="mirror-engine", evidence=evidence,
            )
        else:
            item = MigrateItem(
                dimension, path, "mirror-only (no canonical source)",
                "absent (archived, recoverable)", "archive",
                mechanism="archive", evidence=evidence,
            )
        item._mirror_only = source_rel
        items.append(item)
    return items


def _migrate_sync_mirror_items(ctx, dimensions):
    if ctx.mirror_items is None:
        ctx.mirror_items = _migrate_collect_sync_mirror_items(ctx)
    return [item for item in ctx.mirror_items if item.dimension in dimensions]


_MIGRATE_REGEN_DRIFT_RE = re.compile(r"^  (\S+?)(?: \((.+)\))?$")


def _migrate_regen_script(ctx):
    # The mirror copy of regen-command-copies.py refuses to run and names the
    # canonical copy; framework-source engines therefore resolve to scripts/.
    canonical = ctx.workspace / "scripts" / "python" / "regen-command-copies.py"
    if ctx.workspace_kind == "framework-source" and canonical.is_file():
        return canonical
    return Path(ctx.engine_dir) / "regen-command-copies.py"


def _migrate_regen_copy_items(ctx):
    script = _migrate_regen_script(ctx)
    if not script.is_file():
        raise MigrateEngineError(f"engine not found: {script}")
    rc, stdout, stderr = _migrate_run_engine(script, ["--check"], cwd=ctx.workspace)
    if rc not in (0, 1):
        raise MigrateEngineError(
            f"regen-command-copies --check failed (exit {rc}): {stderr.strip()}"
        )
    items = []
    in_drift = False
    for line in stdout.splitlines():
        if line.startswith("DRIFT detected"):
            in_drift = True
            continue
        if not in_drift:
            continue
        match = _MIGRATE_REGEN_DRIFT_RE.match(line)
        if not match:
            continue
        path = match.group(1)
        marker = match.group(2) or ""
        evidence = ["scripts/python/regen-command-copies.py#--check"]
        if marker.startswith("missing"):
            item = MigrateItem(
                "templates-generated", path, "missing",
                "regenerated from the command template", "write",
                mechanism="mirror-engine", evidence=evidence,
            )
        elif marker.startswith("stale"):
            item = MigrateItem(
                "templates-generated", path, "stale (no source template)",
                "absent (archived, recoverable)", "archive",
                mechanism="archive", evidence=evidence,
            )
        else:
            item = MigrateItem(
                "templates-generated", path, "differs from the generated copy",
                "regenerated from the command template", "replace",
                mechanism="mirror-engine", evidence=evidence,
            )
        item._command_surface = Path(path).parent.as_posix()
        items.append(item)
    return items


def _migrate_plan_templates_generated(ctx):
    if ctx.workspace_kind == "client":
        items = []
        for rel_prefix in (
            ".specify/templates",
            ".specify/skills",
            ".specify/agents/templates",
        ):
            items += _migrate_compare_surface(ctx, rel_prefix, "templates-generated")
        for dir_rel in sorted(ctx.surfaces.values()):
            items += _migrate_compare_surface(
                ctx, dir_rel, "templates-generated"
            )
        items += _migrate_obsolete_items(
            ctx,
            "templates-generated",
            ("obsolete-template", "obsolete-command", "obsolete-command-template"),
        )
        return items
    items = _migrate_sync_mirror_items(ctx, ("templates-generated",))
    items += _migrate_regen_copy_items(ctx)
    items += _migrate_obsolete_items(
        ctx,
        "templates-generated",
        ("obsolete-template", "obsolete-command", "obsolete-command-template"),
    )
    return items


def _migrate_plan_mirror_consistency(ctx):
    if ctx.workspace_kind == "client":
        items = _migrate_compare_surface(
            ctx, ".specify/scripts", "mirror-consistency", extras=True
        )
        items += _migrate_compare_surface(
            ctx, ".specify/shared", "mirror-consistency"
        )
        return items
    return _migrate_sync_mirror_items(ctx, ("mirror-consistency",))


def _migrate_anchor_archive_root(ctx):
    run_id = ctx.run_id or migrate_run_id()
    return (
        Path(ctx.workspace).resolve() / ".specify" / "archive" / "migrate"
        / run_id / "anchor-layout"
    )


def _migrate_anchor_engine_args(ctx, action):
    args = [
        "--action", action, "--workspace", str(Path(ctx.workspace).resolve()),
        "--json",
    ]
    placeholder_dir = migrate_placeholder_dir()
    if placeholder_dir is not None:
        args += ["--placeholder-dir", str(placeholder_dir)]
    if action == "apply":
        args += ["--archive-root", str(_migrate_anchor_archive_root(ctx))]
    return args


def _migrate_plan_anchor_layout(ctx):
    script = Path(ctx.engine_dir) / "anchor-layout-migrate.py"
    if not script.is_file():
        raise MigrateEngineError(f"engine not found: {script}")
    rc, stdout, stderr = _migrate_run_engine(
        script, _migrate_anchor_engine_args(ctx, "check"), cwd=ctx.workspace
    )
    if rc == 2:
        raise MigrateEngineError(
            f"anchor layout check refused the workspace: {stderr.strip()}"
        )
    try:
        payload = json.loads(stdout)
    except ValueError as exc:
        raise MigrateEngineError(f"anchor layout check output unreadable: {exc}")
    items = []
    evidence = ["scripts/python/anchor-layout-migrate.py#--action check"]
    for step in payload.get("steps") or []:
        source_rel = _migrate_ws_rel(ctx.workspace, step["from"])
        target_rel = _migrate_ws_rel(ctx.workspace, step["to"])
        kind = step["kind"]
        if kind == "move":
            items.append(
                MigrateItem(
                    "anchor-layout", source_rel, "legacy-location",
                    f"moved-to: {target_rel}", "archive",
                    mechanism="relocate", evidence=evidence,
                )
            )
        elif kind == "refuse-existing-target":
            items.append(
                make_refuse_item(
                    "anchor-layout",
                    source_rel,
                    current=source_rel,
                    expected=target_rel,
                    note="anchor target cannot be merged automatically; both candidates are kept",
                )
            )
        elif kind in ("placeholder-replace", "merge"):
            items.append(
                MigrateItem(
                    "anchor-layout", source_rel, "legacy-content",
                    f"{kind} ({step.get('strategy') or 'n/a'}): {target_rel}",
                    "replace", mechanism="anchor-engine", evidence=evidence,
                )
            )
        elif kind in ("drop-placeholder", "dedupe-identical"):
            items.append(
                MigrateItem(
                    "anchor-layout", source_rel, "legacy-duplicate",
                    f"removed-duplicate: {target_rel}", "archive",
                    mechanism="anchor-engine", evidence=evidence,
                )
            )
        else:
            raise MigrateEngineError(f"unknown anchor step kind: {kind}")
    return items


def _migrate_compat_target_path(compat_name):
    # Link-shape rule from shared/workflow/symlink-model.md and the
    # generate-instructions.sh ln -sf set: tool skills links point at the
    # skills mirror, instruction-file links at the generated instructions.
    if compat_name.endswith("/skills"):
        return ".specify/skills"
    return ".specify/instructions.md"


def _migrate_plan_compat_links(ctx):
    engine = _migrate_engine_module(ctx.engine_dir, "sanitize-utils.py")
    items = []
    skipped = []
    evidence = ["scripts/python/sanitize-utils.py#check_broken_symlinks"]
    symlink_supported = None
    for finding in engine.check_broken_symlinks(ctx.workspace):
        target = finding["target"]
        if target in _LEGACY_COMPAT_SYMLINKS:
            # Removed-product aliases are legacy candidates archived by the
            # migration-residue dimension; they are never recreated.
            continue
        link = ctx.workspace / target
        expected_target = _migrate_compat_target_path(target)
        resolved = ctx.workspace / expected_target
        if not resolved.exists():
            skipped.append(target)
            continue
        link_target = os.path.relpath(resolved, start=link.parent)
        expected = f"symlink -> {expected_target}"
        if symlink_supported is None:
            symlink_supported = migrate_symlink_supported()
        if not symlink_supported:
            items.append(
                make_platform_refuse_item(
                    "compat-links", target, current=target, expected=expected
                )
            )
            continue
        if link.is_symlink() and not link.exists():
            item = MigrateItem(
                "compat-links", target, "symlink-broken", expected,
                "write", mechanism="symlink", evidence=evidence,
            )
        elif link.exists() and not link.is_symlink() and link.is_dir():
            items.append(
                make_refuse_item(
                    "compat-links",
                    target,
                    current=target,
                    expected=expected,
                    note="the existing directory is populated; replacing it is never automatic",
                )
            )
            continue
        elif link.exists() and not link.is_symlink():
            item = MigrateItem(
                "compat-links", target, "regular-file", expected,
                "replace", mechanism="symlink", evidence=evidence,
            )
        else:
            item = MigrateItem(
                "compat-links", target, "missing", expected,
                "write", mechanism="symlink", evidence=evidence,
            )
        item._link_target = link_target
        items.append(item)
    if skipped:
        ctx.notes.append(
            "compat-links: instruction target .specify/instructions.md absent; "
            "skipped " + ", ".join(sorted(skipped))
        )
    return items


def _migrate_residue_finding_items(checker_name, findings):
    items = []
    for finding in findings:
        items.append(
            MigrateItem(
                "migration-residue",
                finding["target"],
                finding.get("category") or checker_name,
                "absent (archived, recoverable)",
                "archive",
                mechanism="archive",
                evidence=[f"scripts/python/sanitize-utils.py#{checker_name}"],
            )
        )
    return items


def _migrate_plan_migration_residue(ctx):
    engine = _migrate_engine_module(ctx.engine_dir, "sanitize-utils.py")
    items = _migrate_residue_finding_items(
        "check_legacy_install_residue",
        engine.check_legacy_install_residue(ctx.workspace),
    )
    items += _migrate_residue_finding_items(
        "check_flat_internal_duplicates",
        engine.check_flat_internal_duplicates(ctx.workspace),
    )
    items += _migrate_obsolete_items(
        ctx,
        "migration-residue",
        ("obsolete-skill-dir", "obsolete-skill-file") + _LEGACY_ASSET_KINDS,
    )
    for entry in _rejected_legacy_manifest_entries(ctx.workspace):
        items.append(
            make_refuse_item(
                "migration-residue",
                entry["path"],
                current="invalid-manifest-path",
                expected="confined workspace-relative path",
                note=(
                    f"{entry['reason']}; the manifest entry is neither removed "
                    "nor archived"
                ),
            )
        )
    for entry in plan_obsolete_framework_asset_preservations(
        ctx.workspace, _OFFICIAL_ASSISTANT_KEYS[0]
    ):
        ctx.notes.append(
            f"legacy-preserved: {entry['path']} ({entry['reason']})"
        )
    for decision in plan_flat_internal_skill_migrations(ctx.workspace):
        evidence = [
            "src/specify_cli/__init__.py"
            "#plan_flat_internal_skill_migrations:" + decision["action"]
        ]
        if decision["action"] == "remove-stale":
            items.append(
                MigrateItem(
                    "migration-residue", decision["path"],
                    "flat duplicate of a nested internal skill",
                    "absent (archived, recoverable)", "archive",
                    mechanism="archive", evidence=evidence,
                )
            )
        else:
            name = Path(decision["path"]).name
            destination = f".specify/skills/internal/{name}"
            item = MigrateItem(
                "migration-residue", decision["path"], "flat internal skill",
                f"moved-to: {destination}", "archive",
                mechanism="relocate", evidence=evidence,
            )
            item._relocate_to = destination
            items.append(item)
    claimed = {item.target for item in items}
    for finding in engine.check_legacy_config_residue(ctx.workspace):
        target = finding["target"]
        if target in claimed:
            continue
        rejection = _workspace_target_rejection(ctx.workspace, target)
        if rejection is not None:
            continue
        evidence = ["scripts/python/sanitize-utils.py#check_legacy_config_residue"]
        if finding.get("disposition") == "repair":
            path = ctx.workspace / target
            try:
                original = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            repaired = engine.legacy_config_repair_text(target, original)
            if repaired is None or repaired == original:
                continue
            item = MigrateItem(
                "migration-residue", target, "legacy configuration",
                "history-clean configuration (archive-first repair)",
                "replace", mechanism="replace", evidence=evidence,
            )
            item._legacy_repair_content = repaired
            items.append(item)
        else:
            items.append(
                MigrateItem(
                    "migration-residue", target,
                    finding.get("category") or "legacy-config",
                    "absent (archived, recoverable)", "archive",
                    mechanism="archive", evidence=evidence,
                )
            )
        claimed.add(target)
    return items


# ---------------------------------------------------------------------------
# Store-layout dimension — declaration-driven planner (105 M-1…M-4)
#
# The store set, the non-content predicates and the retired-container path all
# come from `shared/declarations/facts/runtime-store-layout.yaml` through the
# declaration reader; a degraded read emits a blocked item instead of inventing
# a roster (C-6 / M-1).
# ---------------------------------------------------------------------------

MIGRATE_STORE_DIMENSION = "store-layout"


def _migrate_empty_store_layout() -> dict:
    """The E-5 `storeLayout` object in its pre-plan shape (iff-rule: v2 always carries one)."""
    return {
        "stores": 0,
        "resolved": 0,
        "refused": 0,
        "blocked": 0,
        "container": "absent",
        "manifestDigest": None,
    }


def _migrate_store_declaration():
    """`(declaration, label)`; `(None, label)` when the machine owner is unreadable."""
    statement, label = store_layout()
    if label:
        return None, label
    stores = statement.get("stores")
    retired = statement.get("retired_container")
    if not isinstance(stores, dict) or not stores:
        return None, "declaration-incomplete: runtime-store-layout carries no stores"
    if not isinstance(retired, str) or not retired:
        return (
            None,
            "declaration-incomplete: runtime-store-layout carries no retired_container",
        )
    return {"stores": stores, "retired": retired.rstrip("/")}, None


def _migrate_store_entry_class(relpath, store_entry) -> str:
    """`authoritative` / `generated` / `placeholder` per the declaration (E-3)."""
    name = relpath.rsplit("/", 1)[-1]
    if name == ".gitkeep" or name.endswith(".lock"):
        return "placeholder"
    for pattern in (store_entry or {}).get("non_content") or []:
        if not isinstance(pattern, str) or not pattern:
            continue
        if fnmatch.fnmatch(relpath, pattern) or fnmatch.fnmatch(name, pattern):
            return "generated"
    return "authoritative"


def _migrate_store_walk_files(root):
    """Every file/symlink below `root` as a POSIX-relative path; symlinks never followed."""
    rows = []
    root = Path(root)
    if not root.is_dir():
        return rows
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames.sort()
        names = list(filenames)
        names += [
            name for name in dirnames if (Path(dirpath) / name).is_symlink()
        ]
        for name in sorted(names):
            rows.append((Path(dirpath) / name).relative_to(root).as_posix())
    return sorted(rows)


def _migrate_paths_under(workspace, root):
    """Every remaining path below `root`, workspace-relative (directories carry '/')."""
    root = Path(root)
    listed = []
    rel_root = _migrate_ws_rel(workspace, root)
    listed.append(rel_root + "/" if root.is_dir() and not root.is_symlink() else rel_root)
    if not root.is_dir() or root.is_symlink():
        return sorted(set(listed))
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames.sort()
        for name in sorted(dirnames):
            path = Path(dirpath) / name
            rel = _migrate_ws_rel(workspace, path)
            listed.append(rel if path.is_symlink() else rel + "/")
        for name in sorted(filenames):
            listed.append(_migrate_ws_rel(workspace, Path(dirpath) / name))
    return sorted(set(listed))


def _migrate_store_writable(*paths) -> bool:
    """Zero-write `os.access` probe: every nearest existing ancestor is writable."""
    for value in paths:
        probe = Path(value)
        while not probe.exists() and not probe.is_symlink():
            parent = probe.parent
            if parent == probe:
                break
            probe = parent
        if not os.access(str(probe), os.W_OK):
            return False
    return True


def _migrate_store_prune_empty_dirs(root) -> None:
    """Remove empty directories bottom-up (the only deletion this dimension performs)."""
    root = Path(root)
    if not root.is_dir() or root.is_symlink():
        return
    for dirpath, _dirnames, _filenames in os.walk(root, topdown=False, followlinks=False):
        try:
            os.rmdir(dirpath)
        except OSError:
            pass


def _migrate_resume_store_rows(ctx, new_rel):
    """The interrupted receipt's E-4 rows for one store target (M-6 resume input)."""
    resume = getattr(ctx, "resume", None)
    if not resume:
        return []
    rows = (resume.get("storeEntries") or {}).get(new_rel) or []
    return [row for row in rows if isinstance(row, dict)]


def _migrate_plan_store_item(ctx, name, old_rel, new_rel, store_entry, evidence):
    """One store's M-2 classification; `None` means converged (no item)."""
    old = ctx.workspace / old_rel
    new = ctx.workspace / new_rel
    if old.is_symlink():
        return MigrateItem(
            MIGRATE_STORE_DIMENSION, new_rel, "symlink", "relocated", "refuse",
            evidence=evidence,
            reason=(
                f"symlink-source: {old_rel} is a symbolic link (current=symlink); "
                f"expected relocated store at {new_rel} (expected=relocated); "
                "never followed, never unlinked; repair entry: replace the link "
                "with a real directory after review, then re-run specify migrate"
            ),
        )
    if new.is_symlink():
        return MigrateItem(
            MIGRATE_STORE_DIMENSION, new_rel, "symlink", "relocated", "refuse",
            evidence=evidence,
            reason=(
                f"symlink-target: {new_rel} is a symbolic link (current=symlink); "
                f"expected a regular relocated store at {new_rel} "
                "(expected=relocated); never followed, never unlinked; repair "
                "entry: replace the link with a real directory after review, "
                "then re-run specify migrate"
            ),
        )

    resume_rows = _migrate_resume_store_rows(ctx, new_rel)
    rows = []
    for relpath in _migrate_store_walk_files(old):
        rows.append(
            {
                "relpath": relpath,
                "class": _migrate_store_entry_class(relpath, store_entry),
                "digest": _migrate_digest(old / relpath),
                "from": f"{old_rel}/{relpath}",
                "to": f"{new_rel}/{relpath}",
                "status": "planned",
            }
        )
    fresh = {row["relpath"] for row in rows}
    resume_moved = {}
    for row in resume_rows:
        relpath = row.get("relpath")
        if not isinstance(relpath, str) or not relpath or not isinstance(row.get("digest"), str):
            continue
        status = row.get("status")
        if status == "moved":
            resume_moved[relpath] = row["digest"]
        if relpath in fresh or status not in ("moved", "planned"):
            continue
        # The previous run recorded this entry as moved/planned and the old copy is
        # gone: keep it in the manifest and verify it against the preserved digest.
        rows.append(
            {
                "relpath": relpath,
                "class": row.get("class")
                or _migrate_store_entry_class(relpath, store_entry),
                "digest": row["digest"],
                "from": f"{old_rel}/{relpath}",
                "to": f"{new_rel}/{relpath}",
                "status": "moved",
            }
        )
    rows.sort(key=lambda row: row["relpath"])

    own_receipt = (
        f".specify/migrate/receipts/{ctx.run_id}.json" if ctx.run_id else None
    )
    resume_receipt = None
    resume = getattr(ctx, "resume", None)
    if resume and resume.get("receiptPath") is not None:
        resume_receipt = _migrate_ws_rel(ctx.workspace, resume["receiptPath"])
    new_authoritative = []
    for relpath in _migrate_store_walk_files(new):
        if _migrate_store_entry_class(relpath, store_entry) != "authoritative":
            continue
        ws_rel = f"{new_rel}/{relpath}"
        if own_receipt and ws_rel == own_receipt:
            continue
        if resume_receipt and ws_rel == resume_receipt:
            continue
        if relpath in resume_moved and _migrate_digest(new / relpath) == resume_moved[relpath]:
            continue
        new_authoritative.append(relpath)

    old_authoritative = [
        row
        for row in rows
        if row["class"] == "authoritative" and row["status"] != "moved"
    ]
    if old_authoritative and new_authoritative:
        return MigrateItem(
            MIGRATE_STORE_DIMENSION, new_rel, "dual-content", "relocated", "refuse",
            evidence=evidence,
            reason=(
                f"dual-content: both {old_rel} and {new_rel} hold authoritative "
                "entries (current=dual-content); expected a single relocated store "
                f"at {new_rel} (expected=relocated); nothing moves, is overwritten "
                "or deleted on either side; repair entry: human adjudication: merge "
                "manually or reconfigure the workspace, then re-run specify migrate"
            ),
        )
    for row in old_authoritative:
        if (new / row["relpath"]).exists() or (new / row["relpath"]).is_symlink():
            collision = row["relpath"]
            return MigrateItem(
                MIGRATE_STORE_DIMENSION, new_rel, f"path-collision:{collision}",
                "relocated", "refuse",
                evidence=evidence,
                reason=(
                    f"path-collision:{collision} — the relative path exists on both "
                    f"sides (current=path-collision:{collision}); expected "
                    f"{new_rel} to receive the old authoritative entry "
                    "(expected=relocated); the new-side object is never deleted or "
                    "overwritten; repair entry: move or remove the new-side object "
                    "manually, then re-run specify migrate"
                ),
            )
    if not rows:
        return None
    if not _migrate_store_writable(
        old, new if (new.exists() or new.is_symlink()) else new.parent
    ):
        return MigrateItem(
            MIGRATE_STORE_DIMENSION, new_rel, "unreadable", "relocated", "refuse",
            evidence=evidence,
            reason=(
                f"permission-denied: {old_rel} or {new_rel} is not writable "
                "(current=unreadable); expected relocated store at "
                f"{new_rel} (expected=relocated); no partial move will be "
                "performed; repair entry: grant write permission and re-run "
                "specify migrate"
            ),
        )
    item = MigrateItem(
        MIGRATE_STORE_DIMENSION, new_rel, "legacy-content", "relocated", "archive",
        mechanism="relocate", evidence=evidence, entries=rows,
    )
    item._store_meta = {"name": name, "old": old_rel, "entry": store_entry}
    return item


def _migrate_plan_store_layout(ctx):
    declaration, label = _migrate_store_declaration()
    if declaration is None:
        return [
            MigrateItem(
                MIGRATE_STORE_DIMENSION, ".specify",
                "declaration-absent", "store roster from the declaration",
                "blocked", reason=label,
            )
        ]
    retired = declaration["retired"]
    stores = declaration["stores"]
    items = []
    for name in sorted(stores):
        store_entry = stores[name] if isinstance(stores[name], dict) else {}
        item = _migrate_plan_store_item(
            ctx,
            name,
            f"{retired}/{name}",
            f".specify/{name}",
            store_entry,
            [
                "contracts/migrate-store-layout.contract.md#M-2",
                f"shared/declarations/facts/runtime-store-layout.yaml#stores.{name}",
            ],
        )
        if item is not None:
            items.append(item)

    container = ctx.workspace / retired
    prior_items = getattr(ctx, "prior_items", None) or []
    claimed = {f"{retired}/{name}" for name in stores}
    claimed |= {
        item.target for item in prior_items if item.dimension == "anchor-layout"
    }
    if container.is_symlink():
        item = MigrateItem(
            MIGRATE_STORE_DIMENSION, retired, "symlink", "container-absent",
            "refuse",
            reason=(
                f"symlink-target: {retired} is a symbolic link (current=symlink); "
                "expected container-absent after relocation "
                "(expected=container-absent); never followed, never unlinked; "
                "repair entry: replace the link with a real directory after "
                "review, then re-run specify migrate"
            ),
        )
        item._store_container = True
        items.append(item)
        return items
    if container.is_dir():
        unknown = [
            child
            for child in sorted(container.iterdir())
            if _migrate_ws_rel(ctx.workspace, child) not in claimed
        ]
        if unknown:
            listing = []
            for child in unknown:
                listing.extend(_migrate_paths_under(ctx.workspace, child))
            item = MigrateItem(
                MIGRATE_STORE_DIMENSION, retired, "unknown-residue",
                "container-absent", "refuse",
                reason=(
                    f"unknown-residue: the retired container holds "
                    f"{len(set(listing))} unclaimed path(s) "
                    "(current=unknown-residue); expected container-absent at "
                    f"{retired} (expected=container-absent); every remaining path "
                    "is preserved (zero deletion): " + ", ".join(sorted(set(listing)))
                    + "; repair entry: /speckit.sanitize --lane layout (converge the "
                    "retired-container residue into the .specify/ layout root, then "
                    "re-run specify migrate)"
                ),
            )
        else:
            item = MigrateItem(
                MIGRATE_STORE_DIMENSION, retired, "empty-residue",
                "container-absent", "archive", mechanism="none",
                evidence=["contracts/migrate-store-layout.contract.md#M-4"],
            )
        item._store_container = True
        items.append(item)
    return items


_MIGRATE_DIMENSION_PLANNERS = {
    "templates-generated": _migrate_plan_templates_generated,
    "anchor-layout": _migrate_plan_anchor_layout,
    "compat-links": _migrate_plan_compat_links,
    "mirror-consistency": _migrate_plan_mirror_consistency,
    "migration-residue": _migrate_plan_migration_residue,
    "store-layout": _migrate_plan_store_layout,
}


def plan_migrate_items(ctx):
    items = []
    for dimension in MIGRATE_DIMENSIONS:
        # Later dimensions may need the earlier items as claim records; the
        # container pass claims anchor-relocated paths through this handoff.
        ctx.prior_items = list(items)
        items.extend(_MIGRATE_DIMENSION_PLANNERS[dimension](ctx))
    return migrate_normalize_items(items)


# ---------------------------------------------------------------------------
# Executor — write / replace / archive / relocate mechanisms (FR-009/011/016)
# ---------------------------------------------------------------------------


def _migrate_digest(path):
    path = Path(path)
    digest = hashlib.sha256()
    if path.is_symlink():
        digest.update(b"L")
        digest.update(os.readlink(path).encode("utf-8"))
        return digest.hexdigest()
    if path.is_file():
        digest.update(b"F")
        digest.update(path.read_bytes())
        return digest.hexdigest()
    for child in sorted(path.rglob("*")):
        rel = child.relative_to(path).as_posix()
        if child.is_symlink():
            digest.update(f"L {rel} {os.readlink(child)}\n".encode("utf-8"))
        elif child.is_file():
            digest.update(f"F {rel} ".encode("utf-8"))
            digest.update(hashlib.sha256(child.read_bytes()).digest())
        else:
            digest.update(f"D {rel}\n".encode("utf-8"))
    return digest.hexdigest()


def _migrate_archive_target(workspace, run_id, rel):
    reason = _manifest_key_rejection_reason(run_id)
    if reason is not None:
        raise ValueError(f"refusing unsafe migrate run id {run_id!r}: {reason}")
    reason = _manifest_key_rejection_reason(rel)
    if reason is not None:
        raise ValueError(f"refusing unsafe archive path {rel!r}: {reason}")
    parts = Path(rel).parts
    # `.specify/.gitignore` and the root `.gitignore` are distinct legacy-config
    # repair targets; keep the `.specify` segment on the former so both can be
    # archived in one run without colliding on the stripped `.gitignore` path.
    if parts and parts[0] == ".specify" and rel != ".specify/.gitignore":
        parts = parts[1:]
    if not parts:
        raise ValueError(
            f"refusing to archive the container {rel!r} without a member path"
        )
    archive_root = Path(workspace) / ".specify" / "archive" / "migrate" / run_id
    target = archive_root
    for part in parts:
        target = target / part
    try:
        resolved_workspace = Path(workspace).resolve()
        resolved_root = archive_root.resolve()
        resolved_root.relative_to(resolved_workspace)
    except ValueError:
        raise ValueError(f"archive root escapes the workspace: {rel!r}")
    except (OSError, RuntimeError):
        raise ValueError(f"archive target cannot be resolved: {rel!r}")
    try:
        resolved_target = target.resolve()
        resolved_target.relative_to(resolved_root)
    except ValueError:
        raise ValueError(f"archive target escapes the archive root: {rel!r}")
    except (OSError, RuntimeError):
        raise ValueError(f"archive target cannot be resolved: {rel!r}")
    if resolved_target == resolved_root:
        raise ValueError(f"archive target collapses to the archive root: {rel!r}")
    return target


def _migrate_archive_object(ctx, item, change):
    rejection = _workspace_target_rejection(ctx.workspace, item.target)
    if rejection is not None:
        raise ValueError(
            f"refusing to archive {item.target!r} outside the workspace: {rejection}"
        )
    source = ctx.workspace / item.target
    if not (source.exists() or source.is_symlink()):
        raise FileNotFoundError(f"planned object missing: {item.target}")
    link_text = os.readlink(source) if source.is_symlink() else None
    digest = _migrate_digest(source)
    destination = _migrate_archive_target(ctx.workspace, ctx.run_id, item.target)
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(
            "archive target already exists: "
            + _migrate_ws_rel(ctx.workspace, destination)
        )
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(source), str(destination))
    if link_text is not None and not os.path.isabs(link_text):
        resolved_target = os.path.normpath(
            os.path.join(str(source.parent), link_text)
        )
        new_text = os.path.relpath(resolved_target, start=str(destination.parent))
        destination.unlink()
        os.symlink(new_text, str(destination))
        digest = _migrate_digest(destination)
    item.archiveTo = _migrate_ws_rel(ctx.workspace, destination)
    item.status = "done"
    return {
        "path": item.target,
        "archiveTo": item.archiveTo,
        "change": change,
        "digest": digest,
    }


def _migrate_write_copy(ctx, item):
    rejection = _workspace_target_rejection(ctx.workspace, item.target)
    if rejection is not None:
        raise ValueError(
            f"refusing to write {item.target!r} outside the workspace: {rejection}"
        )
    source = Path(item._source)
    target = ctx.workspace / item.target
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
    item.status = "done"


def _migrate_write_repair(ctx, item):
    rejection = _workspace_target_rejection(ctx.workspace, item.target)
    if rejection is not None:
        raise ValueError(
            f"refusing to repair {item.target!r} outside the workspace: {rejection}"
        )
    target = ctx.workspace / item.target
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(item._legacy_repair_content, encoding="utf-8")
    item.status = "done"


def _migrate_write_symlink(ctx, item):
    rejection = _workspace_target_rejection(ctx.workspace, item.target)
    if rejection is not None:
        raise ValueError(
            f"refusing to write symlink {item.target!r} outside the workspace: {rejection}"
        )
    link = ctx.workspace / item.target
    link.parent.mkdir(parents=True, exist_ok=True)
    if link.is_dir() and not link.is_symlink():
        raise IsADirectoryError(
            f"refusing to replace the directory {item.target}"
        )
    if link.is_symlink() or link.exists():
        link.unlink()
    os.symlink(item._link_target, str(link))
    item.status = "done"


def _migrate_execute_relocate(ctx, item):
    for label, rel in (("source", item.target), ("destination", item._relocate_to)):
        rejection = _workspace_target_rejection(ctx.workspace, rel)
        if rejection is not None:
            raise ValueError(
                f"refusing to relocate {label} {rel!r} outside the workspace: {rejection}"
            )
    source = ctx.workspace / item.target
    destination = ctx.workspace / item._relocate_to
    if destination.exists():
        ctx.archives.append(_migrate_archive_object(ctx, item, "removed-stale"))
        return
    digest = _migrate_digest(source)
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.move(str(source), str(destination))
    item.archiveTo = item._relocate_to
    item.status = "done"
    ctx.archives.append(
        {
            "path": item.target,
            "archiveTo": item.archiveTo,
            "change": "relocated",
            "digest": digest,
        }
    )


def _migrate_execute_anchor(ctx, plan):
    anchor_items = [
        item
        for item in plan.items
        if item.dimension == "anchor-layout" and item.status == "planned"
    ]
    if not anchor_items:
        return
    script = Path(ctx.engine_dir) / "anchor-layout-migrate.py"
    rc, stdout, stderr = _migrate_run_engine(
        script, _migrate_anchor_engine_args(ctx, "apply"), cwd=ctx.workspace
    )
    try:
        payload = json.loads(stdout) if stdout.strip() else {}
    except ValueError:
        payload = {}
    if not payload:
        for item in anchor_items:
            item.status = "failed"
            item.reason = (
                f"anchor engine apply failed (exit {rc}): {stderr.strip()}"
            )
        return

    def _by_source(entries):
        return {
            _migrate_ws_rel(ctx.workspace, step["from"]): step
            for step in entries or []
        }

    applied = _by_source(payload.get("applied"))
    skipped = _by_source(payload.get("skipped"))
    refused = _by_source(payload.get("refused"))
    failed = _by_source(payload.get("failed"))
    change_for_kind = {
        "move": "relocated",
        "merge": "merged",
        "placeholder-replace": "replaced",
        "drop-placeholder": "removed-duplicate",
        "dedupe-identical": "removed-duplicate",
    }
    for item in anchor_items:
        if item.target in applied:
            step = applied[item.target]
            item.status = "done"
            primary = step.get("archiveTo") or step.get("archiveFrom")
            item.archiveTo = (
                _migrate_ws_rel(ctx.workspace, primary) if primary else None
            )
            change = change_for_kind.get(step["kind"], "replaced")
            archive_pairs = []
            if step.get("archiveFrom"):
                archive_pairs.append((step["from"], step["archiveFrom"]))
            if step.get("archiveTo"):
                archive_pairs.append((step["to"], step["archiveTo"]))
            for original, archive in archive_pairs:
                archive_rel = _migrate_ws_rel(ctx.workspace, archive)
                ctx.archives.append(
                    {
                        "path": _migrate_ws_rel(ctx.workspace, original),
                        "archiveTo": archive_rel,
                        "change": change,
                        "digest": _migrate_digest(ctx.workspace / archive_rel),
                    }
                )
        elif item.target in failed:
            item.status = "failed"
            item.reason = (
                failed[item.target].get("error")
                or "anchor engine reported a failed step"
            )
        elif item.target in refused:
            item.status = "failed"
            item.reason = (
                refused[item.target].get("reason")
                or "anchor engine refused the step during apply"
            )
        elif item.target in skipped:
            item.status = "failed"
            item.reason = (
                "anchor target appeared during apply; both files were kept"
            )
        else:
            item.status = "failed"
            item.reason = "anchor engine did not report this step"


def _migrate_execute_mirror(ctx, plan):
    mirror_items = [
        item
        for item in plan.items
        if item.mechanism == "mirror-engine" and item.status == "planned"
    ]
    if not mirror_items:
        return
    sync_items = [
        item for item in mirror_items if getattr(item, "_mirror_only", None)
    ]
    command_items = [
        item for item in mirror_items if getattr(item, "_command_surface", None)
    ]
    if sync_items:
        for item in sync_items:
            if item.disposition != "replace":
                continue
            try:
                ctx.archives.append(_migrate_archive_object(ctx, item, "replaced"))
            except OSError as exc:
                item.status = "failed"
                item.reason = f"archive before replace failed: {exc}"
        script = Path(ctx.engine_dir) / "sync-mirrors.py"
        args = ["--write"]
        for prefix in sorted({item._mirror_only for item in sync_items}):
            args += ["--only", prefix]
        rc, stdout, stderr = _migrate_run_engine(script, args, cwd=ctx.workspace)
        for item in sync_items:
            if item.status == "failed":
                continue
            item.status = "done" if rc == 0 else "failed"
            if rc != 0:
                item.reason = f"sync-mirrors --write failed (exit {rc})"
    if command_items:
        by_surface = {}
        for item in command_items:
            by_surface.setdefault(item._command_surface, []).append(item)
        assistant_by_dir = {
            rel: key for key, rel in _ASSISTANT_COMMAND_DIRS.items()
        }
        script_variant = detect_migrate_script_variant(
            ctx.workspace, ctx.surfaces
        )
        generated = False
        for surface, surface_items in sorted(by_surface.items()):
            assistant = assistant_by_dir.get(surface)
            if assistant is None:
                for item in surface_items:
                    item.status = "failed"
                    item.reason = f"no tool owns command surface {surface}"
                continue
            for item in surface_items:
                if item.disposition != "replace":
                    continue
                try:
                    ctx.archives.append(
                        _migrate_archive_object(ctx, item, "replaced")
                    )
                except OSError as exc:
                    item.status = "failed"
                    item.reason = f"archive before replace failed: {exc}"
            try:
                generate_commands(
                    assistant,
                    _ASSISTANT_EXTENSIONS.get(assistant, "md"),
                    _ASSISTANT_ARG_FORMATS.get(assistant, "$ARGUMENTS"),
                    ctx.workspace / surface,
                    script_variant,
                )
            except OSError as exc:
                for item in surface_items:
                    if item.status != "failed":
                        item.status = "failed"
                        item.reason = f"command regeneration failed: {exc}"
                continue
            generated = True
            for item in surface_items:
                if item.status != "failed":
                    item.status = "done"
        if generated:
            rc, stdout, stderr = _migrate_run_engine(
                _migrate_regen_script(ctx), ["--check"], cwd=ctx.workspace
            )
            if rc != 0:
                for item in command_items:
                    if item.status != "failed":
                        item.status = "failed"
                        item.reason = (
                            "regen-command-copies --check still reports drift "
                            "after regeneration"
                        )


def migrate_resume_archive_entry(ctx, item):
    """The old receipt's archive entry when it already archived this target.

    Applies only to write/replace items whose target is still missing while the
    old receipt's own ``archiveTo`` object exists — the interrupted stage is
    "object archived, target not yet written" (C-7). A target that exists again
    is judged by the current plan, not by the old receipt.
    """
    resume = getattr(ctx, "resume", None)
    if not resume or item.disposition not in ("write", "replace"):
        return None
    if item.mechanism in ("mirror-engine", "anchor-engine"):
        return None
    entry = resume["archivesByPath"].get(item.target)
    if entry is None:
        return None
    target = ctx.workspace / item.target
    if target.exists() or target.is_symlink():
        return None
    archived = ctx.workspace / entry["archiveTo"]
    if not (archived.exists() or archived.is_symlink()):
        return None
    return entry


def _migrate_resume_complete_write(ctx, item, entry):
    """Complete the write an interrupted run left undone; never re-move its archive."""
    try:
        if item.mechanism == "symlink":
            _migrate_write_symlink(ctx, item)
        elif getattr(item, "_legacy_repair_content", None) is not None:
            _migrate_write_repair(ctx, item)
        else:
            _migrate_write_copy(ctx, item)
    except OSError as exc:
        item.status = "failed"
        item.reason = f"resume write failed: {exc}"
        return
    item.archiveTo = entry["archiveTo"]
    ctx.archives.append(dict(entry))


def _migrate_execute_item(ctx, item):
    if item.status != "planned":
        return
    if item.dimension == "anchor-layout" or item.mechanism == "mirror-engine":
        return
    if item.dimension == MIGRATE_STORE_DIMENSION:
        # Store items execute in the dedicated manifest-first pass (M-4).
        return
    if migrate_is_destructive(item) and item.mechanism == "none":
        item.status = "blocked"
        item.reason = (
            "destructive action has no archive step; refusing to execute it"
        )
        return
    resumed_entry = migrate_resume_archive_entry(ctx, item)
    if resumed_entry is not None:
        _migrate_resume_complete_write(ctx, item, resumed_entry)
        return
    try:
        if item.disposition == "write":
            if item.mechanism == "symlink":
                _migrate_write_symlink(ctx, item)
            else:
                _migrate_write_copy(ctx, item)
        elif item.disposition == "replace":
            ctx.archives.append(_migrate_archive_object(ctx, item, "replaced"))
            if item.mechanism == "symlink":
                _migrate_write_symlink(ctx, item)
            elif getattr(item, "_legacy_repair_content", None) is not None:
                _migrate_write_repair(ctx, item)
            else:
                _migrate_write_copy(ctx, item)
        elif item.disposition == "archive":
            if item.mechanism == "relocate":
                _migrate_execute_relocate(ctx, item)
            else:
                change = (
                    "removed-stale"
                    if "duplicate" in item.current
                    else "archived"
                )
                ctx.archives.append(
                    _migrate_archive_object(ctx, item, change)
                )
    except (OSError, ValueError) as exc:
        item.status = "failed"
        item.reason = f"execution failed: {exc}"


# ---------------------------------------------------------------------------
# Second key, outcome computation, receipt and emission (FR-015/017/018/019)
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# Store-layout executor — manifest first, per-entry move, container pass (M-4)
# ---------------------------------------------------------------------------


def _migrate_store_remove_entry(path) -> None:
    """Remove one superseded non-content duplicate (its new-side copy is preserved)."""
    path = Path(path)
    if path.is_symlink() or path.is_file():
        path.unlink()
        return
    raise IsADirectoryError(
        f"refusing to remove a directory as a superseded duplicate: {path}"
    )


def _migrate_execute_store_item(ctx, item) -> None:
    if item.status != "planned" or item.disposition != "archive":
        return
    meta = getattr(item, "_store_meta", {}) or {}
    old_rel = meta.get("old")
    if not old_rel:
        item.status = "failed"
        item.reason = "store item carries no legacy source path"
        return
    old = ctx.workspace / old_rel
    new = ctx.workspace / item.target
    if not _migrate_store_writable(
        old, new if (new.exists() or new.is_symlink()) else new.parent
    ):
        item.disposition = "refuse"
        item.status = "refused"
        item.current = "unreadable"
        item.reason = (
            f"permission-denied: {old_rel} or {item.target} is not writable "
            "(current=unreadable); expected relocated store at "
            f"{item.target} (expected=relocated); no partial move was performed; "
            "repair entry: grant write permission and re-run specify migrate"
        )
        return

    for row in item.entries or []:
        relpath = row.get("relpath")
        from_path = ctx.workspace / str(row.get("from"))
        to_path = ctx.workspace / str(row.get("to"))
        try:
            from_exists = from_path.exists() or from_path.is_symlink()
            to_exists = to_path.exists() or to_path.is_symlink()
            if row.get("status") == "moved":
                # Resume row: the interrupted run recorded the move; verify the
                # preserved digest instead of moving again (M-4 step 2 / M-6).
                if not to_exists or _migrate_digest(to_path) != row.get("digest"):
                    item.status = "failed"
                    item.reason = (
                        f"digest mismatch on resume for {row.get('to')}: the "
                        "interrupted receipt recorded this entry as moved, but "
                        "the target is missing or differs; a concurrent writer "
                        "may have changed the store"
                    )
                    return
                ctx.archives.append(
                    {
                        "path": row.get("from"),
                        "archiveTo": row.get("to"),
                        "change": "relocated",
                        "digest": row.get("digest"),
                    }
                )
                continue
            if not from_exists:
                if to_exists and _migrate_digest(to_path) == row.get("digest"):
                    row["status"] = "moved"
                    ctx.archives.append(
                        {
                            "path": row.get("from"),
                            "archiveTo": row.get("to"),
                            "change": "relocated",
                            "digest": row.get("digest"),
                        }
                    )
                    continue
                item.status = "failed"
                item.reason = f"planned entry missing at both ends: {relpath}"
                return
            digest_now = _migrate_digest(from_path)
            if digest_now != row.get("digest"):
                item.status = "failed"
                item.reason = (
                    f"digest mismatch for {row.get('from')}: planned "
                    f"{row.get('digest')}, found {digest_now}; a concurrent "
                    "writer changed the store since planning"
                )
                return
            if to_exists:
                if row.get("class") == "authoritative":
                    item.status = "failed"
                    item.reason = (
                        f"path-collision at execution: {row.get('to')} appeared "
                        "after planning; an authoritative entry is never "
                        "overwritten or silently resolved"
                    )
                    return
                # M-3 supersede: record path+digest (already in the row) and
                # remove only the old duplicate; the new-side copy is never touched.
                _migrate_store_remove_entry(from_path)
                row["status"] = "superseded"
                continue
            to_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(from_path), str(to_path))
            row["status"] = "moved"
            ctx.archives.append(
                {
                    "path": row.get("from"),
                    "archiveTo": row.get("to"),
                    "change": "relocated",
                    "digest": row.get("digest"),
                }
            )
        except OSError as exc:
            item.status = "failed"
            item.reason = f"execution failed for {row.get('from')}: {exc}"
            return

    store_entry = meta.get("entry") or {}
    known = {row.get("relpath") for row in item.entries or []}
    for relpath in _migrate_store_walk_files(old):
        if relpath in known:
            continue
        item.entries.append(
            {
                "relpath": relpath,
                "class": _migrate_store_entry_class(relpath, store_entry),
                "digest": _migrate_digest(old / relpath),
                "from": f"{old_rel}/{relpath}",
                "to": f"{item.target}/{relpath}",
                "status": "left-in-place",
            }
        )
    for row in item.entries or []:
        if row.get("status") == "planned":
            row["status"] = "left-in-place"
    _migrate_store_prune_empty_dirs(old)
    item.status = "done"
    item.archiveTo = None


def _migrate_store_container_refuse(plan, container_item, retired, ctx, paths) -> None:
    listing = ", ".join(paths)
    reason = (
        f"unknown-residue: the retired container still holds {len(paths)} path(s) "
        "(current=unknown-residue); expected container-absent at "
        f"{retired} (expected=container-absent); every remaining path is listed "
        f"and preserved (zero deletion): {listing}; repair entry: "
        "/speckit.sanitize --lane layout (converge the retired-container residue "
        "into the .specify/ layout root, then re-run specify migrate)"
    )
    if container_item is None:
        container_item = MigrateItem(
            MIGRATE_STORE_DIMENSION, retired, "unknown-residue",
            "container-absent", "refuse", reason=reason,
        )
        container_item._store_container = True
        plan.items = migrate_normalize_items(list(plan.items) + [container_item])
        return
    container_item.disposition = "refuse"
    container_item.status = "refused"
    container_item.current = "unknown-residue"
    container_item.reason = reason


def _migrate_execute_store_container(ctx, plan, container_item) -> None:
    declaration, label = _migrate_store_declaration()
    if declaration is None:
        return
    retired = declaration["retired"]
    container = ctx.workspace / retired
    if not (container.exists() or container.is_symlink()):
        if container_item is not None and container_item.status == "planned":
            container_item.status = "done"
        return
    if container.is_symlink():
        _migrate_store_container_refuse(
            plan, container_item, retired, ctx,
            [_migrate_ws_rel(ctx.workspace, container)],
        )
        return
    container_rel = _migrate_ws_rel(ctx.workspace, container)
    blocking = _migrate_store_walk_files(container)
    if blocking:
        paths = [
            path
            for path in _migrate_paths_under(ctx.workspace, container)
            if path.rstrip("/") != container_rel
        ]
        _migrate_store_container_refuse(plan, container_item, retired, ctx, paths)
        return
    _migrate_store_prune_empty_dirs(container)
    if container_item is not None:
        container_item.status = "done"


def _migrate_store_layout_summary(plan, workspace=None) -> dict:
    """The E-5 `storeLayout` object for the current plan/execution state."""
    store_items = [
        item
        for item in plan.items
        if item.dimension == MIGRATE_STORE_DIMENSION
        and not getattr(item, "_store_container", False)
    ]
    container_item = next(
        (item for item in plan.items if getattr(item, "_store_container", False)),
        None,
    )
    manifest = []
    for item in sorted(store_items, key=lambda candidate: candidate.target):
        for row in item.entries or []:
            manifest.append(
                [
                    item.target,
                    row.get("relpath"),
                    row.get("digest"),
                    row.get("status"),
                ]
            )
    manifest_digest = hashlib.sha256(
        json.dumps(manifest, ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    container = "absent"
    if workspace is not None:
        declaration, _label = _migrate_store_declaration()
        if declaration is not None and (
            (Path(workspace) / declaration["retired"]).exists()
            or (Path(workspace) / declaration["retired"]).is_symlink()
        ):
            container = "preserved"
        elif container_item is not None:
            container = "removed"
    elif container_item is not None:
        container = "preserved"
    return {
        "stores": len(store_items),
        "resolved": sum(1 for item in store_items if item.status == "done"),
        "refused": sum(
            1
            for item in plan.items
            if item.dimension == MIGRATE_STORE_DIMENSION
            and item.status == "refused"
        ),
        "blocked": sum(
            1
            for item in plan.items
            if item.dimension == MIGRATE_STORE_DIMENSION
            and item.status == "blocked"
        ),
        "container": container,
        "manifestDigest": manifest_digest,
    }


def _migrate_execute_store_layout(ctx, plan, receipt_file=None) -> str:
    """Manifest-first store pass plus the container pass (M-4 steps 1–5)."""
    store_items = [
        item
        for item in plan.items
        if item.dimension == MIGRATE_STORE_DIMENSION
        and not getattr(item, "_store_container", False)
    ]
    container_item = next(
        (item for item in plan.items if getattr(item, "_store_container", False)),
        None,
    )
    if not store_items and container_item is None:
        return "absent"

    def _snapshot_receipt():
        if receipt_file is None:
            return
        update_migrate_receipt(
            receipt_file,
            items=[entry.to_dict() for entry in plan.items],
            archives=list(ctx.archives),
            storeLayout=_migrate_store_layout_summary(plan),
        )

    # M-4 step 1: every entries[] manifest lands in the receipt before the first move.
    _snapshot_receipt()
    for item in sorted(store_items, key=lambda candidate: candidate.target):
        _migrate_execute_store_item(ctx, item)
        _snapshot_receipt()
        if item.status == "failed":
            # M-4 step 6: the run aborts; already-moved entries stay recorded.
            return "aborted"
    _migrate_execute_store_container(ctx, plan, container_item)
    _snapshot_receipt()
    return "done"


def _migrate_dry_outcome(plan):
    if plan.items:
        return "planned", MIGRATE_OUTCOME_EXIT_CODES["planned"]
    return "clean", MIGRATE_OUTCOME_EXIT_CODES["clean"]


def _migrate_apply_outcome(plan):
    if any(
        item.status in ("refused", "blocked", "failed") for item in plan.items
    ):
        return "blocked", MIGRATE_OUTCOME_EXIT_CODES["blocked"]
    if not plan.items:
        return "clean", MIGRATE_OUTCOME_EXIT_CODES["clean"]
    return "applied", MIGRATE_OUTCOME_EXIT_CODES["applied"]


def _migrate_recover_lines(archives):
    lines = []
    for entry in archives:
        if entry["change"] == "relocated":
            lines.append(
                f"move {entry['archiveTo']} back to {entry['path']}"
            )
        else:
            lines.append(
                f"restore {entry['archiveTo']} -> {entry['path']}"
            )
    return lines


def _migrate_receipt_payload(plan, run_id, outcome, exit_code, archives,
                            started_at=None, resumed_from=None,
                            status="completed", store_layout=None):
    now = _migrate_utc_iso()
    return {
        "receiptVersion": MIGRATE_RECEIPT_VERSION,
        "runId": run_id,
        "mode": plan.mode,
        "status": status,
        "startedAt": started_at or now,
        "finishedAt": now,
        "workspace": str(Path(plan.workspace).resolve()),
        "resumedFrom": resumed_from,
        "source": migrate_source_record(plan.workspace),
        "target": migrate_target_record(),
        "outcome": outcome,
        "exitCode": exit_code,
        "items": [item.to_dict() for item in plan.items],
        "archives": list(archives),
        "recover": _migrate_recover_lines(archives),
        "storeLayout": store_layout or _migrate_empty_store_layout(),
        "notes": list(plan.notes),
        "pointers": list(plan.pointers),
    }


def _migrate_emit(plan, outcome, exit_code, receipt, receipt_path, output_format):
    if output_format == "json":
        envelope = {
            "planVersion": plan.planVersion,
            "mode": plan.mode,
            "workspaceKind": plan.workspace_kind,
            "outcome": outcome,
            "exitCode": exit_code,
            "items": [item.to_dict() for item in plan.items],
            "summary": plan.summary(),
            "notes": list(plan.notes),
            "pointers": list(plan.pointers),
            "receipt": receipt,
            "receiptPath": receipt_path,
        }
        sys.stdout.write(json.dumps(envelope, ensure_ascii=False, indent=2) + "\n")
        sys.stdout.flush()
        return
    text = plan.to_text()
    text += f"outcome: {outcome} (exit {exit_code})\n"
    if plan.pointers:
        text += (
            "pointer: goal/team archive migration stays with "
            "/speckit.anchor migrate-archive\n"
        )
    if outcome == "planned":
        text += (
            "next: review the plan, then run: specify migrate "
            f"--workspace {plan.workspace} --apply\n"
        )
    elif outcome == "applied":
        text += f"receipt: {receipt_path}\n"
    elif outcome == "blocked":
        text += "next: review refused/blocked items and re-run --apply\n"
    sys.stdout.write(text)


def _migrate_build_plan(ctx, *, mode):
    items = plan_migrate_items(ctx)
    return MigratePlan(
        mode=mode,
        workspace=str(ctx.workspace),
        workspace_kind=ctx.workspace_kind,
        items=items,
        notes=ctx.notes,
        pointers=list(MIGRATE_STATIC_POINTERS),
    )


def _migrate_dir_symlink_prefixes(plan) -> List[str]:
    candidates: List[str] = []
    for item in plan.items:
        if not any(
            "#plan_obsolete_framework_asset_removals:" in str(entry)
            for entry in item.evidence
        ):
            continue
        candidates.append(item.target)
    return _legacy_dir_symlink_prefixes(candidates)


def _migrate_disposed_legacy_paths(plan) -> List[str]:
    disposed: List[str] = []
    seen: Set[str] = set()
    for item in plan.items:
        if (
            item.dimension != "migration-residue"
            or item.mechanism != "archive"
            or item.disposition != "archive"
            or item.status != "done"
        ):
            continue
        if not any(
            f"#plan_obsolete_framework_asset_removals:{kind}" in str(entry)
            for entry in item.evidence
            for kind in _LEGACY_ASSET_KINDS
        ):
            continue
        if item.target in seen:
            continue
        seen.add(item.target)
        disposed.append(item.target)
    return disposed


def _migrate_plan_and_run(ctx, *, apply_mode, receipt_file, started_at):
    """Plan and, in apply mode, execute — all while the reference tree lives.

    The client reference tree is the replacement source for `write`/`replace`
    items, so it must stay mounted until execution finishes; output emission
    happens after this helper returns.
    """
    plan = _migrate_build_plan(ctx, mode="apply" if apply_mode else "dry-run")
    resumed_from = (ctx.resume or {}).get("runId")
    if not apply_mode:
        outcome, exit_code = _migrate_dry_outcome(plan)
        receipt = _migrate_receipt_payload(
            plan, migrate_run_id(), outcome, exit_code, [],
            resumed_from=resumed_from,
            store_layout=_migrate_store_layout_summary(plan),
        )
        return plan, outcome, exit_code, receipt, None

    _migrate_execute_anchor(ctx, plan)
    _migrate_execute_mirror(ctx, plan)
    store_status = _migrate_execute_store_layout(ctx, plan, receipt_file)
    if store_status != "aborted":
        for item in plan.items:
            _migrate_execute_item(ctx, item)
            update_migrate_receipt(
                receipt_file,
                items=[entry.to_dict() for entry in plan.items],
                archives=list(ctx.archives),
            )
        _prune_stale_legacy_render_manifest(
            ctx.workspace, _migrate_dir_symlink_prefixes(plan)
        )
        _prune_legacy_empty_ancestors(
            ctx.workspace, _migrate_disposed_legacy_paths(plan)
        )

    outcome, exit_code = _migrate_apply_outcome(plan)
    receipt_status = "aborted" if store_status == "aborted" else "completed"
    store_layout = _migrate_store_layout_summary(plan, ctx.workspace)
    receipt = _migrate_receipt_payload(
        plan, ctx.run_id, outcome, exit_code, ctx.archives,
        started_at=started_at,
        resumed_from=resumed_from,
        status=receipt_status,
        store_layout=store_layout,
    )
    update_migrate_receipt(
        receipt_file,
        status=receipt_status,
        finishedAt=receipt["finishedAt"],
        outcome=outcome,
        exitCode=exit_code,
        resumedFrom=receipt["resumedFrom"],
        source=receipt["source"],
        target=receipt["target"],
        items=receipt["items"],
        archives=receipt["archives"],
        recover=receipt["recover"],
        storeLayout=receipt["storeLayout"],
        notes=receipt["notes"],
        pointers=receipt["pointers"],
    )
    return (
        plan,
        outcome,
        exit_code,
        receipt,
        _migrate_ws_rel(ctx.workspace, receipt_file),
    )


def _run_migrate(workspace, *, apply_mode, output_format):
    import io
    from contextlib import redirect_stdout

    workspace = Path(workspace)
    kind = detect_migrate_workspace_kind(workspace)
    engine_dir = resolve_migrate_engine_dir(workspace, kind)
    surfaces = detect_migrate_tool_surfaces(workspace)
    ctx = MigrateContext(workspace, kind, engine_dir, surfaces)
    if kind == "client" and not surfaces:
        ctx.notes.append("command-copies: no tool surface detected")
    ctx.resume = load_migrate_resume_state(workspace)
    if ctx.resume is not None:
        ctx.notes.append(migrate_resume_note(ctx.resume))

    receipt_file = None
    started_at = None
    if apply_mode:
        ctx.run_id, receipt_file = create_migrate_receipt(workspace)
        started_at = _migrate_utc_iso()

    try:
        # init's copy mechanism chatters on stdout while the reference tree is
        # mounted; the transient tree must not pollute the emitted envelope.
        with redirect_stdout(io.StringIO()):
            if kind == "client":
                with build_client_reference_tree(workspace) as reference_root:
                    ctx.reference_root = reference_root
                    plan, outcome, exit_code, receipt, receipt_path = (
                        _migrate_plan_and_run(
                            ctx,
                            apply_mode=apply_mode,
                            receipt_file=receipt_file,
                            started_at=started_at,
                        )
                    )
            else:
                plan, outcome, exit_code, receipt, receipt_path = (
                    _migrate_plan_and_run(
                        ctx,
                        apply_mode=apply_mode,
                        receipt_file=receipt_file,
                        started_at=started_at,
                    )
                )
    except MigrateEngineError as exc:
        if apply_mode and receipt_file is not None:
            update_migrate_receipt(
                receipt_file,
                status="aborted",
                finishedAt=_migrate_utc_iso(),
                notes=[str(exc)],
            )
        print(f"error: {exc}", file=sys.stderr)
        return MIGRATE_INPUT_ERROR_EXIT

    _migrate_emit(
        plan, outcome, exit_code, receipt, receipt_path, output_format
    )
    return exit_code
# MIGRATE-ENGINE:END


def get_key():
    """Get a single keypress in a cross-platform way using readchar."""
    key = readchar.readkey()

    if key == readchar.key.UP or key == readchar.key.CTRL_P:
        return "up"
    if key == readchar.key.DOWN or key == readchar.key.CTRL_N:
        return "down"

    if key == readchar.key.ENTER:
        return "enter"

    if key == readchar.key.ESC:
        return "escape"

    if key == readchar.key.CTRL_C:
        raise KeyboardInterrupt

    return key


def select_with_arrows(
    options: Dict,
    prompt_text: str = "Select an option",
    default_key: Optional[str] = None,
) -> str:
    """
    Interactive selection using arrow keys with Rich Live display.

    Args:
        options: Dict with keys as option keys and values as descriptions
        prompt_text: Text to show above the options
        default_key: Default option key to start with

    Returns:
        Selected option key
    """
    option_keys = list(options.keys())
    if default_key and default_key in option_keys:
        selected_index = option_keys.index(default_key)
    else:
        selected_index = 0

    selected_key = None

    def create_selection_panel():
        """Create the selection panel with current selection highlighted."""
        table = Table.grid(padding=(0, 2))
        table.add_column(style="cyan", justify="left", width=3)
        table.add_column(style="white", justify="left")

        for i, key in enumerate(option_keys):
            if i == selected_index:
                table.add_row("▶", f"[cyan]{key}[/cyan] [dim]({options[key]})[/dim]")
            else:
                table.add_row(" ", f"[cyan]{key}[/cyan] [dim]({options[key]})[/dim]")

        table.add_row("", "")
        table.add_row(
            "", "[dim]Use ↑/↓ to navigate, Enter to select, Esc to cancel[/dim]"
        )

        return Panel(
            table,
            title=f"[bold]{prompt_text}[/bold]",
            border_style="cyan",
            padding=(1, 2),
        )

    console.print()

    def run_selection_loop():
        nonlocal selected_key, selected_index
        with Live(
            create_selection_panel(),
            console=console,
            transient=True,
            auto_refresh=False,
        ) as live:
            while True:
                try:
                    key = get_key()
                    if key == "up":
                        selected_index = (selected_index - 1) % len(option_keys)
                    elif key == "down":
                        selected_index = (selected_index + 1) % len(option_keys)
                    elif key == "enter":
                        selected_key = option_keys[selected_index]
                        break
                    elif key == "escape":
                        console.print("\n[yellow]Selection cancelled[/yellow]")
                        raise typer.Exit(1)

                    live.update(create_selection_panel(), refresh=True)

                except KeyboardInterrupt:
                    console.print("\n[yellow]Selection cancelled[/yellow]")
                    raise typer.Exit(1)

    run_selection_loop()

    if selected_key is None:
        console.print("\n[red]Selection failed.[/red]")
        raise typer.Exit(1)

    return selected_key


console = Console()


class BannerGroup(TyperGroup):
    """Custom group that shows banner before help."""

    def format_help(self, ctx, formatter):
        # Show banner before help
        show_banner()
        super().format_help(ctx, formatter)


app = typer.Typer(
    name="specify",
    help="Setup tool for Specify spec-driven development projects",
    add_completion=False,
    invoke_without_command=True,
    cls=BannerGroup,
)


def show_banner():
    """Display the ASCII art banner."""
    banner_lines = BANNER.strip().split("\n")
    colors = ["bright_blue", "blue", "cyan", "bright_cyan", "white", "bright_white"]

    styled_banner = Text()
    for i, line in enumerate(banner_lines):
        color = colors[i % len(colors)]
        styled_banner.append(line + "\n", style=color)

    console.print(Align.center(styled_banner))
    console.print(Align.center(Text(TAGLINE, style="italic bright_yellow")))
    console.print()


def version_payload() -> dict:
    """The running CLI's version identity as one machine-readable record.

    Reuses the migrate record owner (``migrate_target_record`` → distribution
    version + framework source commit) so a second version implementation
    cannot drift from it. Keys are camelCase like the other CLI JSON
    envelopes; an unresolvable value stays "unavailable", never a guess.
    Adapted-from: 8dfb15d9d8a2fb27343fe2e1140815e23f6ac718
    """
    record = migrate_target_record()
    return {
        "name": "specify-cli",
        "cliVersion": record["cliVersion"],
        "frameworkCommit": record["frameworkCommit"],
        "commitOrigin": record["origin"],
        "python": platform.python_version(),
        "platform": sys.platform,
        "architecture": platform.machine(),
    }


def _print_version_text() -> None:
    """Human-readable version lines — no banner: this is a query, not a run."""
    payload = version_payload()
    console.print(f"[cyan]specify-cli[/cyan] {escape(payload['cliVersion'])}")
    console.print(
        f"framework commit: {escape(payload['frameworkCommit'])} "
        f"({escape(payload['commitOrigin'])})"
    )
    console.print(
        f"python: {escape(payload['python'])} on {escape(payload['platform'])} "
        f"({escape(payload['architecture'])})"
    )


@app.callback()
def callback(
    ctx: typer.Context,
    version_flag: bool = typer.Option(
        False,
        "--version",
        help="Show the CLI version and exit (JSON: specify version --json).",
        is_eager=True,
    ),
):
    """Show banner when no subcommand is provided."""
    if version_flag:
        _print_version_text()
        raise typer.Exit()
    if (
        ctx.invoked_subcommand is None
        and "--help" not in sys.argv
        and "-h" not in sys.argv
    ):
        show_banner()
        console.print(
            Align.center("[dim]Run 'specify --help' for usage information[/dim]")
        )
        console.print()


@app.command()
def version(
    json_output: bool = typer.Option(
        False,
        "--json",
        help="Emit the version record as JSON on stdout (no banner, no styling).",
    ),
) -> None:
    """Show the CLI version, framework source commit and runtime."""
    if json_output:
        sys.stdout.write(
            json.dumps(version_payload(), ensure_ascii=False, indent=2) + "\n"
        )
        sys.stdout.flush()
        return
    _print_version_text()


def run_command(
    cmd: List[str],
    check_return: bool = True,
    capture: bool = False,
    shell: bool = False,
) -> Optional[str]:
    """Run a command without invoking a shell, optionally capturing output.

    ``shell`` stays in the signature so existing keyword callers do not raise
    TypeError, but only the default ``shell=False`` is honoured: ``shell=True``
    is rejected with ValueError rather than silently ignored, so the
    unsupported mode fails loudly instead of running with a different meaning.
    Adapted-from: 8e76ff3d5cd4796c4515bac84ed5c4479b2ab199
    """
    if shell:
        raise ValueError(
            "run_command() does not support shell=True; pass argv as a list"
        )

    try:
        if capture:
            result = subprocess.run(
                cmd, check=check_return, capture_output=True, text=True
            )
            return result.stdout.strip()
        else:
            subprocess.run(cmd, check=check_return)
            return None
    except subprocess.CalledProcessError as e:
        if check_return:
            # argv and process output are untrusted text: Rich reads any
            # [...] in them as a style tag, swallowing it or failing to
            # render. Escape the dynamic parts, keep the intentional markup.
            # Adapted-from: 99dc915ae38a276ce6be542b97cf2fbd4efd048b
            console.print(
                f"[red]Error running command:[/red] {escape(' '.join(cmd))}"
            )
            console.print(f"[red]Exit code:[/red] {e.returncode}")
            if hasattr(e, "stderr") and e.stderr:
                console.print(f"[red]Error output:[/red] {escape(str(e.stderr))}")
            raise
        return None


def check_tool(tool: str, tracker: Optional[StepTracker] = None) -> bool:
    """Check if a tool is installed. Optionally update tracker.

    Args:
        tool: Name of the tool to check
        tracker: Optional StepTracker to update with results

    Returns:
        True if tool is found, False otherwise
    """
    found = shutil.which(tool) is not None

    if tracker:
        if found:
            tracker.complete(tool, "available")
        else:
            tracker.error(tool, "not found")

    return found


def is_git_repo(path: Optional[Path] = None) -> bool:
    """Check if the specified path is inside a git repository."""
    if path is None:
        path = Path.cwd()

    if not path.is_dir():
        return False

    try:
        # Use git command to check if inside a work tree
        subprocess.run(
            ["git", "rev-parse", "--is-inside-work-tree"],
            check=True,
            capture_output=True,
            cwd=path,
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def init_git_repo(
    project_path: Path, quiet: bool = False
) -> Tuple[bool, Optional[str]]:
    """Initialize a git repository in the specified path.

    Args:
        project_path: Path to initialize git repository in
        quiet: if True suppress console output (tracker handles status)

    Returns:
        Tuple of (success: bool, error_message: Optional[str])
    """
    try:
        original_cwd = Path.cwd()
        os.chdir(project_path)
        if not quiet:
            console.print("[cyan]Initializing git repository...[/cyan]")
        subprocess.run(["git", "init"], check=True, capture_output=True, text=True)
        subprocess.run(["git", "add", "."], check=True, capture_output=True, text=True)
        subprocess.run(
            ["git", "commit", "-m", "Initial commit from Specify template"],
            check=True,
            capture_output=True,
            text=True,
        )
        if not quiet:
            console.print("[green]✓[/green] Git repository initialized")
        return True, None

    except subprocess.CalledProcessError as e:
        error_msg = f"Command: {' '.join(e.cmd)}\nExit code: {e.returncode}"
        if e.stderr:
            error_msg += f"\nError: {e.stderr.strip()}"
        elif e.stdout:
            error_msg += f"\nOutput: {e.stdout.strip()}"

        if not quiet:
            console.print(
                f"[red]Error initializing git repository:[/red] {escape(str(e))}"
            )
        return False, error_msg
    finally:
        os.chdir(original_cwd)


def ensure_executable_scripts(
    project_path: Path, tracker: Optional["StepTracker"] = None
) -> None:
    """Ensure POSIX .sh scripts under .specify/scripts (recursively) have execute bits (no-op on Windows)."""
    if os.name == "nt":
        return  # Windows: skip silently
    scripts_root = project_path / ".specify" / "scripts"
    if not scripts_root.is_dir():
        return
    failures: List[str] = []
    updated = 0
    for script in scripts_root.rglob("*.sh"):
        try:
            if script.is_symlink() or not script.is_file():
                continue
            try:
                with script.open("rb") as f:
                    if f.read(2) != b"#!":
                        continue
            except Exception:
                continue
            st = script.stat()
            mode = st.st_mode
            if mode & 0o111:
                continue
            new_mode = mode
            if mode & 0o400:
                new_mode |= 0o100
            if mode & 0o040:
                new_mode |= 0o010
            if mode & 0o004:
                new_mode |= 0o001
            if not (new_mode & 0o100):
                new_mode |= 0o100
            os.chmod(script, new_mode)
            updated += 1
        except Exception as e:
            failures.append(f"{script.relative_to(scripts_root)}: {e}")
    if tracker:
        detail = f"{updated} updated" + (
            f", {len(failures)} failed" if failures else ""
        )
        tracker.add("chmod", "Set script permissions recursively")
        (tracker.error if failures else tracker.complete)("chmod", detail)
    else:
        if updated:
            console.print(
                f"[cyan]Updated execute permissions on {updated} script(s) recursively[/cyan]"
            )
        if failures:
            console.print("[yellow]Some scripts could not be updated:[/yellow]")
            for f in failures:
                console.print(f"  - {escape(f)}")


@app.command()
def init(
    project_name: str = typer.Argument(
        None,
        help="Name for your new project directory (optional if using --here, or use '.' for current directory)",
    ),
    ai_assistant: str = typer.Option(
        None,
        "--ai",
        help="AI assistant to use: codex, qodercli, deepseek-harness, hermes, qoder, qoder-ide",
    ),
    script_type: str = typer.Option(
        None, "--script", help="Script type to use: sh or ps"
    ),
    ignore_agent_tools: bool = typer.Option(
        False,
        "--ignore-agent-tools",
        help="Skip checks for AI agent tools like Codex CLI, Qoder CLI, DeepSeek Harness, Hermes Agent, Qoder Desktop, or Qoder IDE",
    ),
    no_git: bool = typer.Option(
        False, "--no-git", help="Skip git repository initialization"
    ),
    here: bool = typer.Option(
        False,
        "--here",
        help="Initialize project in the current directory instead of creating a new one",
    ),
    force: bool = typer.Option(
        False,
        "--force",
        help="Force merge/overwrite when using --here (skip confirmation)",
    ),
    skip_tls: bool = typer.Option(
        False, "--skip-tls", help="Skip SSL/TLS verification (not recommended)"
    ),
    debug: bool = typer.Option(
        False,
        "--debug",
        help="Show verbose diagnostic output for network and extraction failures",
    ),
):
    """
    Initialize a new Specify project from the latest template.

    This command will:
    1. Check that required tools are installed (git is optional)
    2. Let you choose your AI assistant
    3. Use local templates (GitHub download is no longer supported)
    4. Extract the template to a new project directory or current directory
    5. Initialize a fresh git repository (if not --no-git and no existing repo)
    6. Optionally set up AI assistant commands

    Examples:
        specify init my-project
        specify init my-project --ai codex --no-git
        specify init --ignore-agent-tools my-project
        specify init . --ai qodercli         # Initialize in current directory with Qoder CLI
        specify init . --ai hermes           # Initialize in current directory with Hermes Agent
        specify init . --ai deepseek-harness # Initialize in current directory with DeepSeek Harness
        specify init . --ai qoder            # Initialize in current directory with Qoder Desktop
        specify init .                       # Initialize in current directory (interactive AI selection)
        specify init --here --ai qoder-ide   # Alternative syntax for current directory
        specify init --here
        specify init --here --force  # Skip confirmation when current directory not empty
    """

    if ai_assistant is not None and ai_assistant not in AGENT_CONFIG:
        console.print(
            f"[red]Error:[/red] {escape(_assistant_rejection_message(ai_assistant))}"
        )
        raise typer.Exit(1)

    if project_name == ".":
        here = True
        project_name = None  # Clear project_name to use existing validation logic

    if here and project_name:
        console.print(
            "[red]Error:[/red] Cannot specify both project name and --here flag"
        )
        raise typer.Exit(1)

    if not here and not project_name:
        console.print(
            "[red]Error:[/red] Must specify either a project name, use '.' for current directory, or use --here flag"
        )
        raise typer.Exit(1)

    if here:
        project_name = Path.cwd().name
        project_path = Path.cwd()
        if project_path.name == ".specify":
            console.print(
                "[red]Error:[/red] current directory is a .specify runtime dir, "
                "not a project root; cd to the project root and retry"
            )
            raise typer.Exit(1)

        existing_items = list(project_path.iterdir())
        if existing_items:
            console.print(
                f"[yellow]Warning:[/yellow] Current directory is not empty ({len(existing_items)} items)"
            )
            console.print(
                "[yellow]Template files will be merged with existing content and may overwrite existing files[/yellow]"
            )
            if force:
                console.print(
                    "[cyan]--force supplied: skipping confirmation and proceeding with merge[/cyan]"
                )
            else:
                response = typer.confirm("Do you want to continue?")
                if not response:
                    console.print("[yellow]Operation cancelled[/yellow]")
                    raise typer.Exit(0)
    else:
        # project_name is not None here due to validation above
        assert project_name is not None
        project_path = Path(project_name).resolve()
        if project_path.name == ".specify":
            console.print(
                f"[red]Error:[/red] '{escape(project_name)}' resolves to a .specify runtime "
                "dir, not a project root"
            )
            raise typer.Exit(1)
        if project_path.exists():
            console.print(
                f"[red]Error:[/red] Directory '{escape(project_name)}' already exists"
            )
            console.print(
                "Choose a different project name or remove the existing directory."
            )
            raise typer.Exit(1)

    current_dir = Path.cwd()

    console.print("[cyan]Specify project setup[/cyan]", highlight=False)
    console.print(f"  Project:      {escape(project_path.name)}", highlight=False)
    console.print(f"  Working path: {escape(str(current_dir))}", highlight=False)
    if not here:
        console.print(
            f"  Target path:  {escape(str(project_path))}", highlight=False
        )

    should_init_git = False
    if not no_git:
        should_init_git = check_tool("git")
        if not should_init_git:
            console.print(
                "[yellow]Git not found - will skip repository initialization[/yellow]"
            )

    if ai_assistant is not None:
        selected_ai = ai_assistant
    else:
        # Create options dict for selection (agent_key: display_name)
        ai_choices = {
            key: AGENT_CONFIG[key]["name"] for key in _OFFICIAL_ASSISTANT_KEYS
        }
        selected_ai = select_with_arrows(
            ai_choices,
            "Choose your AI assistant:",
            _OFFICIAL_ASSISTANT_KEYS[0],
        )

    if not ignore_agent_tools:
        agent_config = AGENT_CONFIG.get(selected_ai)
        if agent_config and agent_config["requires_cli"]:
            install_url = agent_config["install_url"]
            if not check_tool(selected_ai):
                console.print(
                    f"[red]Error:[/red] '{selected_ai}' not found - "
                    f"{agent_config['name']} is required for this project type."
                )
                console.print(f"Install from: {install_url}")
                console.print("Tip: use --ignore-agent-tools to skip this check")
                raise typer.Exit(1)

    if script_type:
        if script_type not in SCRIPT_TYPE_CHOICES:
            console.print(
                f"[red]Error:[/red] Invalid script type '{escape(script_type)}'. Choose from: {', '.join(SCRIPT_TYPE_CHOICES.keys())}"
            )
            raise typer.Exit(1)
        selected_script = script_type
    else:
        default_script = "ps" if os.name == "nt" else "sh"

        if sys.stdin.isatty():
            selected_script = select_with_arrows(
                SCRIPT_TYPE_CHOICES,
                "Choose script type (or press Enter)",
                default_script,
            )
        else:
            selected_script = default_script

    console.print(f"[cyan]Selected AI assistant:[/cyan] {selected_ai}")
    console.print(f"[cyan]Selected script type:[/cyan] {selected_script}")

    summary = InitializationResultSummary()
    tracker = StepTracker("Initialize Specify Project", plain=True)

    tracker.add("local-check", "Check for local templates")
    tracker.add("features-dir", "Prepare features directory")
    tracker.add("git", "Initialize git repository")
    tracker.add("vscode-settings", "Configure VS Code")

    git_error_message = None

    try:
        verify = not skip_tls
        local_ssl_context = ssl_context if verify else False
        local_client = httpx.Client(verify=local_ssl_context)

        # First, check if local templates are available
        if has_local_templates():
            tracker.complete("local-check", "found - using local templates")

            # Use local templates
            copy_local_templates(
                project_path,
                selected_ai,
                selected_script,
                here,
                tracker,
                summary=summary,
            )
        else:
            tracker.error("local-check", "not found")
            console.print(
                "[red]Error:[/red] Local templates not found. GitHub download is no longer supported."
            )
            raise typer.Exit(1)
        # Ensure the features directory exists under .specify/ for downstream workflows
        features_dir = project_path / ".specify" / "features"
        try:
            features_dir.mkdir(parents=True, exist_ok=True)
            tracker.complete("features-dir", f"created {features_dir}")
        except Exception as e:
            tracker.error("features-dir", str(e))

        ensure_executable_scripts(project_path, tracker=tracker)

        if not no_git:
            if is_git_repo(project_path):
                tracker.complete("git", "existing repo detected")
            elif should_init_git:
                success, error_msg = init_git_repo(project_path, quiet=True)
                if success:
                    tracker.complete("git", "initialized")
                else:
                    tracker.error("git", "init failed")
                    git_error_message = error_msg
            else:
                tracker.skip("git", "git not available")
        else:
            tracker.skip("git", "--no-git flag")

        # Configure VS Code settings
        configure_vscode_settings(project_path, tracker=tracker)
    except Exception as e:
        if isinstance(e, typer.Exit):
            detail = "aborted by an earlier error (see messages above)"
        else:
            detail = f"{type(e).__name__}: {e}"
        console.print(
            f"[red]Error:[/red] Initialization failed: {escape(detail)}"
        )
        if debug:
            console.print(
                escape(traceback.format_exc().rstrip()), highlight=False
            )
            console.print(
                f"Python {sys.version.split()[0]} on {sys.platform}, "
                f"cwd: {escape(str(Path.cwd()))}",
                highlight=False,
            )
        else:
            console.print("[dim]Re-run with --debug for the full traceback.[/dim]")
        if not here and project_path.exists():
            shutil.rmtree(project_path)
        raise typer.Exit(1)

    write_source_stamp(project_path)
    console.print("\n[bold green]Project ready.[/bold green]")

    # Show git error details if initialization failed
    if git_error_message:
        console.print(
            "[yellow]Warning:[/yellow] Git repository initialization failed: "
            f"{escape(git_error_message)}"
        )
        cd_target = project_path if not here else "."
        console.print(
            f"Initialize manually: cd {escape(str(cd_target))} && git init && git add . "
            '&& git commit -m "Initial commit"',
            highlight=False,
        )

    # Agent folder security notice
    agent_config = AGENT_CONFIG.get(selected_ai)
    if agent_config:
        agent_folder = agent_config["folder"]
        console.print(
            f"[yellow]Note:[/yellow] agents may store credentials in {agent_folder}; "
            "consider adding it (or parts of it) to .gitignore.",
            highlight=False,
        )

    console.print("\n[cyan]Next steps[/cyan]")
    step_num = 1
    if not here:
        console.print(
            f"  {step_num}. Go to the project folder: cd {escape(project_name)}",
            highlight=False,
        )
        step_num += 1

    # Add Codex-specific setup step if needed
    if selected_ai == "codex":
        codex_path = project_path / ".codex"
        quoted_path = shlex.quote(str(codex_path))
        if os.name == "nt":  # Windows
            cmd = f"setx CODEX_HOME {quoted_path}"
        else:  # Unix-like systems
            cmd = f"export CODEX_HOME={quoted_path}"
        console.print(
            f"  {step_num}. Set CODEX_HOME before running Codex: {escape(cmd)}",
            highlight=False,
        )
        step_num += 1

    console.print(
        f"  {step_num}. Start with slash commands: /speckit.constitution -> "
        "/speckit.feature -> /speckit.requirements -> /speckit.plan -> "
        "/speckit.tasks -> /speckit.implement",
        highlight=False,
    )
    console.print(
        "  Optional: /speckit.agents /speckit.analyze /speckit.anchor /speckit.checklist "
        "/speckit.clarify /speckit.derive /speckit.docs /speckit.feedback /speckit.goal "
        "/speckit.history /speckit.instructions /speckit.interview "
        "/speckit.research /speckit.review /speckit.sanitize /speckit.session "
        "/speckit.skills /speckit.team /speckit.todo /speckit.tools",
        highlight=False,
    )


@app.command()
def check():
    """Check that all required tools are installed."""
    show_banner()
    console.print("[bold]Checking for installed tools...[/bold]\n")

    tracker = StepTracker("Check Available Tools")

    tracker.add("git", "Git version control")
    git_ok = check_tool("git", tracker=tracker)

    agent_results = {}
    for agent_key, agent_config in AGENT_CONFIG.items():
        agent_name = agent_config["name"]
        requires_cli = agent_config["requires_cli"]

        tracker.add(agent_key, f"{agent_name} ({agent_key})")

        if requires_cli:
            agent_results[agent_key] = check_tool(agent_key, tracker=tracker)
        else:
            # No CLI requirement - skip CLI check and mark as optional
            tracker.skip(agent_key, "no CLI check required")
            agent_results[agent_key] = False  # Don't count no-CLI agents as "found"

    # Check VS Code variants (not in agent config)
    tracker.add("code", "Visual Studio Code")
    code_ok = check_tool("code", tracker=tracker)

    tracker.add("code-insiders", "Visual Studio Code Insiders")
    code_insiders_ok = check_tool("code-insiders", tracker=tracker)

    console.print(tracker.render())

    console.print("\n[bold green]Specify CLI is ready to use![/bold green]")

    if not git_ok:
        console.print("[dim]Tip: Install git for repository management[/dim]")

    if not any(agent_results.values()):
        console.print("[dim]Tip: Install an AI assistant for the best experience[/dim]")


@app.command()
def render_agents(
    ai_assistant: str = typer.Option(
        ...,
        "--ai",
        help=(
            "Render agent definitions for this tool's registration surface "
            "(supported assistants: codex, qodercli, deepseek-harness, hermes, "
            "qoder, qoder-ide; legal render values: qodercli, qoder-ide)"
        ),
    ),
):
    """Render validated agent definitions into the target tool's agent directory.

    Narrow render-only entry: delegates to the same pipeline `specify init`
    uses (real files, render manifest, legacy symlink replacement) without
    any other init side effects.
    """
    if ai_assistant not in AGENT_CONFIG:
        raise typer.BadParameter(
            _assistant_rejection_message(ai_assistant, legal_render=True)
        )
    row = _AGENT_METADATA_MAPPING.get(ai_assistant) or {}
    if row.get("mode") != "render":
        raise typer.BadParameter(
            _assistant_rejection_message(ai_assistant, legal_render=True)
        )
    project_path = Path.cwd()
    try:
        render_stats = render_agents_for_tool(project_path, ai_assistant)
    except AgentMetadataError as exc:
        console.print(
            f"[bold red]Agent metadata error:[/bold red] {escape(str(exc))}"
        )
        raise typer.Exit(code=1)
    summary = f"rendered {render_stats['rendered']} agent(s) for {ai_assistant}"
    if render_stats["backups"]:
        summary += f" ({len(render_stats['backups'])} hand-edited backups)"
    if render_stats["unmapped"]:
        summary += f"; unmapped intents on {len(render_stats['unmapped'])} agent(s)"
        unmapped_keys = sorted(
            {
                key
                for keys in render_stats["unmapped"].values()
                for key in keys
            }
        )
        if unmapped_keys:
            summary += f": {', '.join(unmapped_keys)}"
    console.print(escape(summary), soft_wrap=True)


@app.command()
def migrate(
    dry_run: bool = typer.Option(
        False,
        "--dry-run",
        help="Plan only (the default mode); states the default explicitly for scripts.",
    ),
    apply: bool = typer.Option(
        False,
        "--apply",
        help="Enter write mode (single authorization); archive-first items execute automatically and are recoverable from the run receipt.",
    ),
    workspace: str = typer.Option(
        ".",
        "--workspace",
        help="Target workspace root; it must already contain .specify/.",
    ),
    output_format: str = typer.Option(
        "text",
        "--format",
        help="Output format: text or json.",
    ),
):
    """One-time convergence pass after `specify install` + `specify init`.

    Compares the workspace against the assets of the currently installed CLI
    and reports (default, dry-run) or applies (--apply) every difference.
    `--apply` is the single write authorization: every destructive step is
    archive-first, recorded in the run receipt's `recover` paths, and executes
    without a second interactive confirmation. Old and new anchors are merged
    rather than one silently chosen.

    Outcomes and exit codes (stable, script-decidable):
    clean    exit 0  no differences remain
    planned  exit 1  dry-run found differences
    applied  exit 0  apply completed with nothing refused, blocked or failed
    blocked  exit 3  refused/blocked/failed items remain after apply
    Input or precondition errors exit 2.
    """
    if dry_run and apply:
        print(
            "error: --apply and --dry-run are mutually exclusive",
            file=sys.stderr,
        )
        raise typer.Exit(code=MIGRATE_INPUT_ERROR_EXIT)
    if output_format not in ("text", "json"):
        print(
            f"error: unsupported --format {output_format!r}; expected text or json",
            file=sys.stderr,
        )
        raise typer.Exit(code=MIGRATE_INPUT_ERROR_EXIT)
    target = Path(workspace).expanduser().resolve()
    if not (target / ".specify").is_dir():
        print(
            f"error: no .specify/ directory under {target} — run "
            "'specify init' first; specify migrate performs neither install "
            "nor init",
            file=sys.stderr,
        )
        raise typer.Exit(code=MIGRATE_INPUT_ERROR_EXIT)
    raise typer.Exit(
        code=_run_migrate(
            target, apply_mode=apply, output_format=output_format
        )
    )


def _force_utf8_output_streams() -> None:
    """Force UTF-8 stdout/stderr on Windows so glyphs never abort the CLI.

    The default Windows code page (e.g. cp1252) cannot encode the banner and
    box-drawing glyphs when output is piped or redirected, so the CLI would
    raise UnicodeEncodeError instead of printing. Reconfigure with
    errors="replace" so output degrades gracefully. No-op on POSIX, guarded so
    stream setup can never make things worse, and called from the CLI entry
    point only — importing this module as a library must not touch global
    streams.
    Adapted-from: 9e05195d246f94f867a13864836353d756074a30
    """
    if sys.platform != "win32":
        return
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError, OSError):
            pass


def main():
    _force_utf8_output_streams()
    app()


if __name__ == "__main__":
    main()
