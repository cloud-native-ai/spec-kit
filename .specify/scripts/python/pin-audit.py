#!/usr/bin/env python3
"""Read-only pin audit — the methodology's one deterministic audit entry (Feature 132).

The engine answers one question over the delivery surface: do the pin declarations still hold?
It scans the carrier families declared by `.specify/shared/declarations/facts/pinning-scan-surface.yaml`,
parses the inline `<!-- pin` declarations, resolves their locators, judges the emphasis groups,
and delegates the budget reading to the existing skill-shape owner. It writes nothing, keeps no
index and opens no network connection. It never observes whether a rule was followed: that
reading belongs to the prompt-adherence engine.

Usage:
  python3 .specify/scripts/python/pin-audit.py [--workspace-root PATH] [--json]

Exit codes:
  0  clean (the exceptions class may still be presented)
  1  at least one finding on a fully read scan
  2  usage or input error (undeclared option, unusable or unknown declaration fact, missing
     workspace root)
  3  at least one unreadable carrier (the findings are still printed; findings never mask it)

Read-only: side-effects: none — a reading reads the declaration facts, the scan-surface files
and the budget owner's output; it writes nothing, keeps no cache or lock, and makes no network
access.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

# The engine promises zero write points; a byte-code cache beside an imported sibling would be
# a write. Set before the helper imports so the import machinery cannot cache anything.
sys.dont_write_bytecode = True

_ENGINE_HOME = Path(__file__).resolve()
_HERE = str(_ENGINE_HOME.parent)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

try:  # the interface owner's helper; a copy without it still answers its flags
    from script_interface_cli import add_version_argument, configure_parser
except ImportError:  # pragma: no cover - sandbox copies

    class _FallbackVersionAction(argparse.Action):
        """Answer `--version` without the helper: `<script-name> unknown`, exit 0."""

        def __init__(self, option_strings=("--version",), dest="version", nargs=0,
                     const=None, default=None, type=None, choices=None, required=False,
                     help="print the script name and the framework version, then exit",
                     metavar=None, **kwargs):
            super().__init__(option_strings=list(option_strings), dest=dest, nargs=nargs,
                             const=const, default=default, type=type, choices=choices,
                             required=required, help=help, metavar=metavar, **kwargs)

        def __call__(self, parser, namespace, values, option_string=None):
            name = Path(sys.argv[0]).name if sys.argv and sys.argv[0] else "pin-audit.py"
            print("%s unknown" % name)
            parser.exit(0)

    def add_version_argument(parser):
        parser.add_argument("--version", action=_FallbackVersionAction)
        return parser

    def configure_parser(parser, **_kwargs):
        return parser

import declaration_reader

SCRIPT_NAME = "pin-audit.py"

#: Every option this engine declares; anything else is refused before any input is read —
#: including a token after a bare `--` (C-11).
DECLARED_OPTIONS = ("--workspace-root", "--json")

FACT_KINDS = "pinning-declaration-kinds"
FACT_FORMS = "pinning-forms"
FACT_LABELS = "pinning-finding-labels"
FACT_SURFACE = "pinning-scan-surface"

#: The engine's own condition table (emission vocabulary only). The facts are the value-domain
#: owner; startup asserts the two sets are equal, so a fact edit and the engine cannot silently
#: drift (C-04 / C-20).
LABELS = (
    "invalid-declaration",
    "dangling-pointer",
    "emphasis-incomplete",
    "emphasis-drift",
    "undeclared-duplicate",
    "second-owner",
    "stale-pin",
    "double-inline-conflict",
    "budget-exceeded",
    "unreadable-carrier",
)
KINDS = ("pin", "emphasis")
FORMS = ("pointer", "inline")

MARKER_KEYS = (
    "kind", "form", "site", "sites", "owner", "theme", "consumer", "reason", "review",
    "exception", "priority",
)
REQUIRED_KEYS = ("kind", "form", "site", "theme", "consumer", "reason", "review")

EXIT_OK = 0
EXIT_FINDINGS = 1
EXIT_INPUT = 2
EXIT_UNREADABLE = 3

FENCE_OPEN_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})(.*)$")
FENCE_CLOSE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})\s*$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
FIELD_RE = re.compile(r"^\s*([A-Za-z][A-Za-z0-9_-]*)\s*:\s*(.*)$")
CAP_RE = re.compile(r"本节字节上限\s*[:：]\s*([0-9][0-9,]*)\s*B")
INTEGER_RE = re.compile(r"[+-]?[0-9]+")
IDENTITY_EMPTY = "—"

ABSENCE_STATEMENT = (
    "absence: the absence of pin declarations is neither compliance nor a defect; "
    "this audit observes the delivery surface only.（声明缺席既非遵从也非缺陷；本审计只观测交付面）"
)


class UsageError(Exception):
    """A usage or input error: exit 2, no reading is emitted."""


# --------------------------------------------------------------------------- #
# interface
# --------------------------------------------------------------------------- #
def build_parser():
    parser = argparse.ArgumentParser(
        prog=SCRIPT_NAME,
        description=(
            "Read-only pin audit over the declared carrier families: parse the inline pin "
            "blocks, resolve their locators, judge emphasis groups and budgets, and print the "
            "deterministic reading. It never observes whether a rule was followed."
        ),
    )
    configure_parser(
        parser,
        effects=(
            "none — a reading reads the declaration facts, the scan-surface files and the "
            "budget owner's output; it writes nothing and opens no network connection"
        ),
        codes=(
            "0 clean (exceptions may be presented); 1 at least one finding; 2 usage or input "
            "error; 3 at least one unreadable carrier"
        ),
    )
    parser.add_argument(
        "--workspace-root", default=None, metavar="PATH",
        help="the project root to scan (default: the repository root that hosts the engine)",
    )
    parser.add_argument(
        "--json", action="store_true", help="emit the machine-readable reading form",
    )
    add_version_argument(parser)
    return parser


def _judge_options(argv):
    """Refuse every undeclared option BEFORE any read, including after a bare ``--`` (C-11)."""
    args = list(sys.argv[1:] if argv is None else argv)
    index = 0
    while index < len(args):
        token = args[index]
        if token in ("-h", "--help", "--json", "--version"):
            index += 1
            continue
        if token == "--workspace-root":
            if index + 1 >= len(args):
                raise UsageError("--workspace-root requires a value")
            index += 2
            continue
        if token.startswith("--workspace-root="):
            index += 1
            continue
        if token == "--":
            index += 1
            continue
        raise UsageError("unrecognized option: %s" % token)


# --------------------------------------------------------------------------- #
# the declaration layer
# --------------------------------------------------------------------------- #
def _fact_body(engine_repo, slug):
    try:
        return declaration_reader.load_fact(str(engine_repo), slug)["body"]
    except Exception as error:  # DeclarationError / OSError: an input error, never a finding
        raise UsageError("declaration fact %r is unusable: %s" % (slug, error))


def _closed_members(engine_repo, slug, expected):
    body = _fact_body(engine_repo, slug)
    statement = body.get("statement")
    if not isinstance(statement, list):
        raise UsageError("declaration fact %r statement is not a list" % slug)
    members = tuple(str(member) for member in statement)
    if len(members) != len(set(members)):
        raise UsageError(
            "declaration fact %r declares duplicate members %r" % (slug, members)
        )
    if set(members) != set(expected):
        raise UsageError(
            "declaration fact %r declares %r; the engine's condition table expects %r"
            % (slug, members, expected)
        )
    return members


def _load_domains(engine_repo):
    kinds = _closed_members(engine_repo, FACT_KINDS, KINDS)
    forms = _closed_members(engine_repo, FACT_FORMS, FORMS)
    labels = _closed_members(engine_repo, FACT_LABELS, LABELS)
    surface = _fact_body(engine_repo, FACT_SURFACE).get("statement")
    if not isinstance(surface, dict):
        raise UsageError("the scan-surface fact carries no mapping statement")
    for key in ("rule", "families", "instruction_surface", "exclusions", "non_observable"):
        if key not in surface:
            raise UsageError("the scan-surface fact misses the %r key" % key)
    if str(surface["rule"]) != "source-shadows-runtime":
        raise UsageError("the scan-surface rule is not source-shadows-runtime")
    families = surface.get("families")
    if not isinstance(families, list) or not families:
        raise UsageError("the scan-surface fact declares no families")
    for family in families:
        if not isinstance(family, dict):
            raise UsageError("a scan-surface family row is not a mapping")
        for key in ("name", "source", "runtime"):
            if key not in family or not str(family[key]).strip():
                raise UsageError("a scan-surface family row misses %r" % key)
    exclusions = surface.get("exclusions")
    if not isinstance(exclusions, list) or len(exclusions) < 3:
        raise UsageError("the scan-surface fact must declare at least three exclusions")
    if any(not str(item).strip() for item in exclusions):
        raise UsageError("a scan-surface exclusion row is empty")
    if not str(surface.get("instruction_surface") or "").strip():
        raise UsageError("the scan-surface fact misses the instruction surface")
    raw_non_observable = surface.get("non_observable")
    if not isinstance(raw_non_observable, list):
        raise UsageError("the scan-surface fact must declare the five non-observable surfaces")
    non_observable = tuple(str(entry) for entry in raw_non_observable)
    if len(non_observable) != 5 or any(not entry.strip() for entry in non_observable):
        raise UsageError("the scan-surface fact must declare the five non-observable surfaces")
    return {
        "kinds": kinds,
        "forms": forms,
        "labels": labels,
        "surface": surface,
        "non_observable": non_observable,
    }


# --------------------------------------------------------------------------- #
# scan surface and marker grammar
# --------------------------------------------------------------------------- #
def _resolve_scan(workspace, surface):
    families = []
    roots = []
    for family in surface["families"]:
        name = str(family["name"])
        source = workspace / str(family["source"])
        runtime = workspace / str(family["runtime"])
        if source.is_dir():
            families.append(name)
            roots.append((name, source))
        elif runtime.is_dir():
            families.append(name)
            roots.append((name, runtime))
    instruction = None
    any_source = any((workspace / str(family["source"])).is_dir()
                     for family in surface["families"])
    if not any_source:
        candidate = workspace / str(surface["instruction_surface"])
        if candidate.is_file():
            instruction = candidate
    return families, roots, instruction


def _fence_flags(lines):
    flags = [False] * len(lines)
    opening = None
    for index, line in enumerate(lines):
        if opening is None:
            match = FENCE_OPEN_RE.match(line)
            if match:
                run = match.group(1)
                opening = (run[0], len(run))
                flags[index] = True
            continue
        flags[index] = True
        match = FENCE_CLOSE_RE.match(line)
        if match:
            run = match.group(1)
            if run[0] == opening[0] and len(run) >= opening[1]:
                opening = None
    return flags


def _comment_mask(lines):
    fences = _fence_flags(lines)
    mask = [False] * len(lines)
    start = None
    for index, line in enumerate(lines):
        stripped = line.strip()
        if start is None:
            if fences[index]:
                continue
            if "<!--" in stripped:
                start = index
        if start is not None:
            mask[index] = True
            if "-->" in stripped:
                start = None
    return mask


def _nearest_heading(lines, comment_mask, marker_index):
    index = marker_index - 1
    while index >= 0:
        stripped = lines[index].strip()
        if not stripped or comment_mask[index]:
            index -= 1
            continue
        match = HEADING_RE.match(lines[index])
        return match.group(2).strip() if match else None
    return None


def _markers(lines):
    comment_mask = _comment_mask(lines)
    fences = _fence_flags(lines)
    markers = []
    index = 0
    while index < len(lines):
        if fences[index]:
            index += 1
            continue
        if lines[index].strip() == "<!-- pin":
            entries = []
            cursor = index + 1
            closed = False
            while cursor < len(lines):
                if lines[cursor].strip() == "-->":
                    closed = True
                    break
                entries.append((cursor + 1, lines[cursor]))
                cursor += 1
            markers.append({
                "line": index + 1,
                "entries": entries,
                "closed": closed,
                "heading": _nearest_heading(lines, comment_mask, index),
            })
            index = cursor + 1 if closed else len(lines)
            continue
        index += 1
    return markers


def _parse_marker(marker, domains):
    fields = {}
    violations = []
    if not marker["closed"]:
        violations.append("the declaration block is not closed with -->")
    for lineno, raw in marker["entries"]:
        if not raw.strip():
            violations.append("line %d: a blank line inside the declaration block" % lineno)
            continue
        match = FIELD_RE.match(raw)
        if not match:
            violations.append("line %d: expected one `key: value` line" % lineno)
            continue
        key, value = match.group(1), match.group(2).strip()
        if key not in MARKER_KEYS:
            violations.append("unknown key %r" % key)
            continue
        if key in fields:
            violations.append("duplicated key %r" % key)
            continue
        if not value:
            violations.append("empty value for key %r" % key)
            continue
        fields[key] = value
    for key in REQUIRED_KEYS:
        if key not in fields:
            violations.append("missing required key %r" % key)
    kind = fields.get("kind")
    form = fields.get("form")
    if kind is not None and kind not in domains["kinds"]:
        violations.append("unknown kind %r" % kind)
    if form is not None and form not in domains["forms"]:
        violations.append("unknown form %r" % form)
    if form == "pointer" and "owner" not in fields:
        violations.append("owner is required for form=pointer")
    if kind == "pin" and "sites" in fields:
        violations.append("sites is forbidden on kind=pin")
    if kind == "emphasis":
        if "sites" not in fields:
            violations.append("sites is required for kind=emphasis")
        else:
            entries = [entry.strip() for entry in fields["sites"].split("|")]
            if len(entries) < 2:
                violations.append("sites must list two or more locators")
            if any(not entry for entry in entries):
                violations.append("sites must not contain an empty entry")
    if "priority" in fields and not INTEGER_RE.fullmatch(fields["priority"]):
        violations.append("priority must be an integer")
    return fields, violations


# --------------------------------------------------------------------------- #
# locator resolution
# --------------------------------------------------------------------------- #
def _heading_texts(text):
    lines = text.splitlines()
    fences = _fence_flags(lines)
    texts = []
    for index, line in enumerate(lines):
        if fences[index]:
            continue
        match = HEADING_RE.match(line)
        if match:
            texts.append(match.group(2).strip())
    return texts


def _read_target(path):
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        return error


def _resolve_locator(workspace, locator, unreadable, out_path_for):
    """True / False for resolve / not-resolve; None when the target is unreadable (C-03)."""
    path_part, separator, heading = locator.partition("#")
    if not separator or not path_part or not heading:
        return False
    candidate = workspace / path_part
    workspace_root = workspace.resolve()
    try:
        target = candidate.resolve()
    except OSError:
        return False
    if target != workspace_root and workspace_root not in target.parents:
        return False
    if not target.is_file():
        return False
    text = _read_target(target)
    if isinstance(text, Exception):
        reason = getattr(text, "strerror", None) or text.__class__.__name__
        unreadable.setdefault(str(target), {
            "path": out_path_for(candidate), "reason": str(reason),
        })
        return None
    return _heading_texts(text).count(heading) == 1


def _rel(path, workspace, host_repo):
    resolved = Path(path).resolve()
    for base in (host_repo, workspace):
        try:
            return resolved.relative_to(Path(base).resolve()).as_posix()
        except ValueError:
            continue
    return resolved.name


# --------------------------------------------------------------------------- #
# budget
# --------------------------------------------------------------------------- #
def _budget_owner(host_repo):
    for candidate in (
        host_repo / "skills" / "external" / "improve-skills" / "scripts" / "skill-shape.py",
        host_repo / ".specify" / "skills" / "improve-skills" / "scripts" / "skill-shape.py",
    ):
        if candidate.is_file():
            return candidate
    return None


def _skill_reading(owner, carrier):
    if owner is None:
        return "not-evaluable"
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    try:
        process = subprocess.run(
            [sys.executable, str(owner), str(carrier), "--json"],
            capture_output=True, text=True, env=env,
        )
    except OSError:
        return "not-evaluable"
    if process.returncode == 10:
        return "over-budget"
    if process.returncode == 0:
        return "within-budget"
    return "not-evaluable"


def _instruction_section(lines, line):
    heading_index = None
    for index in range(line - 1, -1, -1):
        if lines[index].startswith("## "):
            heading_index = index
            break
    if heading_index is None:
        return None
    end = len(lines)
    for index in range(heading_index + 1, len(lines)):
        if lines[index].startswith("## "):
            end = index
            break
    section = "\n".join(lines[heading_index:end])
    match = CAP_RE.search(section)
    cap = int(match.group(1).replace(",", "")) if match else None
    return cap, len(section.encode("utf-8"))


def _instruction_reading(path, line):
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return "not-evaluable"
    section = _instruction_section(text.splitlines(), line)
    if section is None:
        return "not-evaluable"
    cap, size = section
    if cap is None:
        return "not-evaluable"
    return "over-budget" if size > cap else "within-budget"


# --------------------------------------------------------------------------- #
# the audit
# --------------------------------------------------------------------------- #
def _finding(label, path, line, message, identity=IDENTITY_EMPTY):
    return {"label": label, "path": path, "line": int(line),
            "message": message, "identity": identity}


def _audit(workspace, host_repo, engine_repo, domains):
    surface = domains["surface"]
    families, roots, instruction = _resolve_scan(workspace, surface)
    scanned = []
    carriers = []
    for name, root in roots:
        scanned.append(_rel(root, workspace, host_repo))
        for path in sorted(root.glob("**/*.md"), key=lambda candidate: candidate.as_posix()):
            carriers.append((name, path))
    if instruction is not None:
        scanned.append(_rel(instruction, workspace, host_repo))
        carriers.append(("instruction", instruction))

    def out_path_for(path):
        return _rel(path, workspace, host_repo)

    unreadable = {}
    findings = []
    declarations = []
    carrier_family = {}
    carrier_file = {}

    for family, path in carriers:
        out_path = out_path_for(path)
        carrier_family[out_path] = family
        carrier_file[out_path] = path
        text = _read_target(path)
        if isinstance(text, Exception):
            reason = getattr(text, "strerror", None) or text.__class__.__name__
            unreadable.setdefault(str(path.resolve()), {"path": out_path, "reason": str(reason)})
            continue
        lines = text.splitlines()
        workspace_relative = None
        try:
            workspace_relative = path.resolve().relative_to(workspace.resolve()).as_posix()
        except ValueError:
            pass
        for marker in _markers(lines):
            fields, violations = _parse_marker(marker, domains)
            site = fields.get("site", "")
            if violations:
                findings.append(_finding(
                    "invalid-declaration", out_path, marker["line"],
                    "declaration violations: " + "; ".join(violations), site or IDENTITY_EMPTY))
                continue
            verdict = _resolve_locator(workspace, site, unreadable, out_path_for)
            if verdict is None:
                continue
            if not verdict:
                findings.append(_finding(
                    "stale-pin", out_path, marker["line"],
                    "the declaration's site heading does not resolve: %s" % site, site))
                continue
            site_path, _, site_heading = site.partition("#")
            if site_path != workspace_relative or marker["heading"] != site_heading:
                findings.append(_finding(
                    "invalid-declaration", out_path, marker["line"],
                    "the marker is not adjacent to its named heading: %s" % site, site))
                continue
            owner = fields.get("owner")
            if owner is not None:
                owner_verdict = _resolve_locator(workspace, owner, unreadable, out_path_for)
                if owner_verdict is None:
                    continue
                if not owner_verdict:
                    findings.append(_finding(
                        "dangling-pointer", out_path, marker["line"],
                        "the owner target does not resolve: %s" % owner, site))
            declarations.append({
                "path": out_path,
                "line": marker["line"],
                "site": site,
                "kind": fields["kind"],
                "form": fields["form"],
                "owner": owner,
                "theme": fields["theme"],
                "priority": int(fields["priority"]) if "priority" in fields else None,
                "exception": fields.get("exception"),
                "sites": ([entry.strip() for entry in fields["sites"].split("|")]
                          if "sites" in fields else None),
            })

    declarations.sort(key=lambda item: (item["path"], item["line"]))
    pins = [item for item in declarations if item["kind"] == "pin"]

    def identity(declaration):
        return declaration["owner"] if declaration["owner"] is not None else declaration["theme"]

    # --- emphasis: identity groups (C-05/C-06), text groups for second-owner (C-07) ---
    groups = {}
    for declaration in declarations:
        groups.setdefault(identity(declaration), []).append(declaration)

    pins_by_site = {}
    for declaration in pins:
        pins_by_site.setdefault(declaration["site"], []).append(declaration)

    for group_members in groups.values():
        group_pins = [item for item in group_members if item["kind"] == "pin"]
        emphases = sorted((item for item in group_members if item["kind"] == "emphasis"),
                          key=lambda item: (item["path"], item["line"]))
        pin_sites = []
        for declaration in group_pins:
            if declaration["site"] not in pin_sites:
                pin_sites.append(declaration["site"])
        if emphases:
            primary = emphases[0]
            for extra in emphases[1:]:
                findings.append(_finding(
                    "emphasis-incomplete", extra["path"], extra["line"],
                    "a second emphasis declaration exists in one theme group", extra["site"]))
            if primary["site"] not in (primary["sites"] or []):
                findings.append(_finding(
                    "emphasis-incomplete", primary["path"], primary["line"],
                    "the emphasis declaration's primary site is outside its sites set",
                    primary["site"]))
            listed = primary["sites"] or []
            for entry in listed:
                at_site = pins_by_site.get(entry, [])
                if not at_site:
                    findings.append(_finding(
                        "emphasis-incomplete", primary["path"], primary["line"],
                        "the emphasis lists a site with no pin declaration: %s" % entry,
                        primary["site"]))
                    continue
                for declaration in at_site:
                    if (identity(declaration) != identity(primary)
                            or declaration["theme"] != primary["theme"]):
                        findings.append(_finding(
                            "emphasis-drift", declaration["path"], declaration["line"],
                            "the listed site's declaration drifts from the emphasis declaration",
                            declaration["site"]))
            listed_set = set(listed)
            for declaration in group_pins:
                if declaration["site"] not in listed_set:
                    findings.append(_finding(
                        "undeclared-duplicate", declaration["path"], declaration["line"],
                        "the theme group member is not listed by the emphasis declaration",
                        declaration["site"]))
        elif len(pin_sites) >= 2:
            for declaration in group_pins:
                findings.append(_finding(
                    "undeclared-duplicate", declaration["path"], declaration["line"],
                    "the theme is repeated without an emphasis declaration", declaration["site"]))

    # --- second owner: text groups (C-07) ---
    text_groups = {}
    for declaration in pins:
        text_groups.setdefault(declaration["theme"], []).append(declaration)
    for text, members in text_groups.items():
        members.sort(key=lambda item: (item["path"], item["line"]))
        authorities = {item["owner"] for item in members}
        if len(authorities) >= 2:
            first = members[0]
            findings.append(_finding(
                "second-owner", first["path"], first["line"],
                "the same pinned text is claimed under %d distinct authorities" % len(authorities),
                first["site"]))

    # --- double-inline conflict (C-08) ---
    for site, members in pins_by_site.items():
        inline = [item for item in members if item["form"] == "inline"]
        if len(inline) < 2:
            continue
        inline.sort(key=lambda item: (item["path"], item["line"]))
        priorities = [item["priority"] for item in inline]
        distinct = (all(value is not None for value in priorities)
                    and len(set(priorities)) == len(priorities))
        if not distinct:
            first = inline[0]
            findings.append(_finding(
                "double-inline-conflict", first["path"], first["line"],
                "%d inline pin declarations share one site without distinct priorities"
                % len(inline), site))

    # --- budget (C-09) ---
    inline_by_carrier = {}
    for declaration in pins:
        if declaration["form"] == "inline":
            inline_by_carrier.setdefault(declaration["path"], []).append(declaration)
    budget = []
    exceptions = []
    owner_script = _budget_owner(host_repo)
    for carrier_path in sorted(inline_by_carrier):
        family = carrier_family.get(carrier_path)
        inline = sorted(inline_by_carrier[carrier_path],
                        key=lambda item: (item["path"], item["line"]))
        carrier_abs = carrier_file.get(carrier_path)
        if family == "skills":
            reading = _skill_reading(owner_script, carrier_abs)
        elif family == "instruction":
            reading = _instruction_reading(carrier_abs, inline[0]["line"])
        else:
            reading = "not-evaluable"
        budget.append({"path": carrier_path, "kind": family or "shared", "reading": reading})
        if reading == "over-budget":
            excepted = [item for item in inline if item["exception"]]
            if excepted:
                for declaration in excepted:
                    exceptions.append({
                        "path": declaration["path"],
                        "line": declaration["line"],
                        "identity": declaration["site"],
                        "reason": declaration["exception"],
                    })
            else:
                first = inline[0]
                findings.append(_finding(
                    "budget-exceeded", first["path"], first["line"],
                    "the carrier is over its existing budget and the declaration carries no exception",
                    first["site"]))

    # --- unreadable carriers (C-03 / C-13) ---
    unreadable_keys = sorted(unreadable, key=lambda item: (unreadable[item]["path"], item))
    for key in unreadable_keys:
        entry = unreadable[key]
        findings.append(_finding(
            "unreadable-carrier", entry["path"], 1,
            "the carrier cannot be read: %s" % entry["reason"]))

    findings.sort(key=lambda item: (item["path"], item["line"], item["label"]))
    exceptions.sort(key=lambda item: (item["path"], item["line"]))
    label_domain = set(domains["labels"])
    for item in findings:
        if item["label"] not in label_domain:
            raise UsageError("emitted label %r is outside the fact domain" % item["label"])

    if unreadable:
        exit_code = EXIT_UNREADABLE
        exit_scope = "unreadable-carrier"
    elif findings:
        exit_code = EXIT_FINDINGS
        exit_scope = "findings"
    else:
        exit_code = EXIT_OK
        exit_scope = "clean"

    workspace_root = "." if workspace.resolve() == Path(host_repo).resolve() else _rel(
        workspace, workspace, host_repo)
    payload = {
        "workspace_root": workspace_root,
        "families": families,
        "scanned": scanned,
        "declarations": [
            {"path": item["path"], "line": item["line"], "site": item["site"],
             "kind": item["kind"], "form": item["form"]}
            for item in declarations
        ],
        "findings": findings,
        "budget": budget,
        "exceptions": [{"identity": item["identity"], "reason": item["reason"]}
                       for item in exceptions],
        "unreadable": [{"path": unreadable[key]["path"], "reason": unreadable[key]["reason"]}
                       for key in unreadable_keys],
        "not_observable": list(domains["non_observable"]),
        "exit_scope": exit_scope,
    }
    return payload, exit_code


def _render_json(payload):
    return json.dumps(payload, indent=2, ensure_ascii=False)


def _render_text(payload):
    lines = []
    lines.append("scope: workspace_root=%s; families=%s; roots=%s" % (
        payload["workspace_root"],
        ",".join(payload["families"]) or "none",
        ",".join(payload["scanned"]) or "none",
    ))
    lines.append("declarations: %d" % len(payload["declarations"]))
    for item in payload["declarations"]:
        lines.append("- %s:%d %s/%s %s" % (
            item["path"], item["line"], item["kind"], item["form"], item["site"]))
    lines.append("findings: %d" % len(payload["findings"]))
    for item in payload["findings"]:
        lines.append("- %s %s:%d %s [identity=%s]" % (
            item["label"], item["path"], item["line"], item["message"], item["identity"]))
    lines.append("budget: %d" % len(payload["budget"]))
    for item in payload["budget"]:
        lines.append("- %s %s %s" % (item["path"], item["kind"], item["reading"]))
    lines.append("exceptions: %d" % len(payload["exceptions"]))
    for item in payload["exceptions"]:
        lines.append("- exception %s: %s" % (item["identity"], item["reason"]))
    lines.append("unreadable: %d" % len(payload["unreadable"]))
    for item in payload["unreadable"]:
        lines.append("- %s: %s" % (item["path"], item["reason"]))
    lines.append("not observable:")
    for entry in payload["not_observable"]:
        lines.append("- %s" % entry)
    lines.append(ABSENCE_STATEMENT)
    return "\n".join(lines)


def main(argv=None):
    try:
        _judge_options(argv)
    except UsageError as error:
        print("pin-audit: %s" % error, file=sys.stderr)
        return EXIT_INPUT
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        engine_repo = Path(declaration_reader.find_repo(_ENGINE_HOME))
    except Exception as error:  # pragma: no cover - defensive
        print("pin-audit: cannot resolve the repository root: %s" % error, file=sys.stderr)
        return EXIT_INPUT
    host_repo = engine_repo.parent if engine_repo.name == ".specify" else engine_repo
    if args.workspace_root:
        workspace = Path(args.workspace_root).expanduser()
        if not workspace.is_dir():
            print("pin-audit: workspace root is not a directory: %s" % args.workspace_root,
                  file=sys.stderr)
            return EXIT_INPUT
        workspace = workspace.resolve()
    else:
        workspace = Path(host_repo).resolve()
    try:
        domains = _load_domains(engine_repo)
        payload, exit_code = _audit(workspace, host_repo, engine_repo, domains)
    except UsageError as error:
        print("pin-audit: %s" % error, file=sys.stderr)
        return EXIT_INPUT
    except declaration_reader.DeclarationError as error:
        print("pin-audit: declaration layer unusable: %s" % error, file=sys.stderr)
        return EXIT_INPUT
    print(_render_json(payload) if args.json else _render_text(payload))
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
