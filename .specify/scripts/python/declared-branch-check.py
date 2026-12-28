#!/usr/bin/env python3
"""declared-branch-check.py — the deterministic declared-branch checker (Feature 118).

Program-First discipline (`.specify/shared/guidelines/token-efficiency.md`): the implement gate's
declared-branch traceability reading has a fixed, decidable shape, so a program produces it.
Behaviour contract: `.specify/specs/118-implement-branch-traceability/contracts/checker-interface.contract.md`
(C-101…C-112). Record shapes and their invariants: the same feature's `data-model.md`
(DM-002…DM-005, I-1…I-10). This script **implements** those schemas; it never redefines them,
and it never restates the owner skill's obligations (those live in
`.specify/skills/internal/implement-feature/SKILL.md`).

Two actions, and only two (C-103):

  collect   read-only: enumerate the candidate branch lines in the change set from the entry
            baseline to the current tree, print them as JSON, write nothing.
  derive    read the entry-baseline row from `<feature-dir>/verification.md`, add the
            candidate enumeration, validate the run-authored classification ledger
            (`<feature-dir>/test-evidence/declared-branch-classifications.json`), resolve
            each cited anchor by existence, regenerate
            `<feature-dir>/test-evidence/declared-branches.json` wholesale, and print the
            reading (three counts, named untraceable list, inventory path).

Candidate enumeration (C-104/C-105): changed paths come from `git diff --name-status` against
the baseline plus `git ls-files --others --exclude-standard`; the C-104 exclusion set, the
`MIRROR_PAIRS` source-side dedup, deleted/binary/undeclared-extension skips land in
`skipped_files[]`. Added lines (`git diff -U0` `+` lines; untracked files read whole) matching
one row of the single `BRANCH_PATTERNS` table become candidates with a stable id (I-4).

Usage:
  python3 .specify/scripts/python/declared-branch-check.py collect --feature-dir <dir> --baseline <sha> [--repo <root>]
  python3 .specify/scripts/python/declared-branch-check.py derive  --feature-dir <dir> --baseline <sha> [--repo <root>]

Exit codes (C-111):
  0  the reading is green (untraceable = 0)
  1  the reading is red (untraceable >= 1; the inventory is still written)
  2  the reading cannot be derived (bad argument, unresolvable baseline, missing or illegal
     ledger, unclassified candidate, missing or dirty entry-baseline row)

Read-only except the `derive` inventory write under `<feature-dir>/test-evidence/`; stdlib
only — no third-party dependency (C-307).
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

EXIT_GREEN = 0
EXIT_RED = 1
EXIT_CANNOT_DERIVE = 2

LEDGER_SCHEMA = "declared-branch-classifications/1"
INVENTORY_SCHEMA = "declared-branches/1"
CANDIDATES_SCHEMA = "declared-branch-candidates/1"

LEDGER_REL = "test-evidence/declared-branch-classifications.json"
INVENTORY_REL = "test-evidence/declared-branches.json"

CLASSIFICATIONS = ("new", "moved", "excluded")

#: C-104's excluded-path set. Session/feedback/history stores and the feature-spec tree are
#: run records, not product surfaces; `test-evidence` holds this reading's own artifacts.
EXCLUDED_PREFIXES = (
    "tests/",
    "docs/",
    ".specify/specs/",
    ".specify/session/",
    ".specify/knowledge/",
    ".specify/history/",
    ".specify/feedback/",
    ".specify/state/",
    ".specify/.tmp/",
)
EXCLUDED_CONTAINS = ("/test-evidence/",)
EXCLUDED_TOPLEVEL = ("test-evidence/",)
EXCLUDED_NAMES = ("__pycache__",)

#: DM-002's surface_class derivation: the extension decides code vs text, and any other
#: extension never becomes a candidate (it lands in `skipped_files[]`).
SURFACE_BY_EXTENSION = {".py": "code", ".sh": "code", ".md": "text"}

#: C-105's single pattern table. Every row maps one pattern to exactly one DM-002 family;
#: the family's prefix decides which surface class it applies to. Over-approximation is
#: deliberate (D-5): precision is relocated to the recorded per-candidate classification.
BRANCH_PATTERNS = (
    (re.compile(r"\b(?:if|elif|else|match)\b"), "code-conditional"),
    (re.compile(r"\b(?:while|until)\b"), "code-loop-exit"),
    (re.compile(r"\b(?:try|except|catch|finally)\b"), "code-exception"),
    (re.compile(r"\b(?:case|when)\b"), "shell-case"),
    (re.compile(r"\b(?:when|if|unless|otherwise)\b", re.IGNORECASE), "text-conditional"),
    (re.compile(r"(?:如果|若|否则|除非)"), "text-conditional"),
)
FAMILY_SURFACE = {
    "code-conditional": "code",
    "code-loop-exit": "code",
    "code-exception": "code",
    "shell-case": "code",
    "text-conditional": "text",
}

#: DM-005 anchor grammars (the resolution sources are `data-model.md` § Anchor resolution
#: sources; the clause grammar's owner is `.specify/shared/definitions/contract-clause-definitions.md`,
#: consumed through `clause_extract.py` rather than re-implemented here).
FR_TOKEN_RE = re.compile(r"^FR-\d{3}$")
CLAUSE_TOKEN_RE = re.compile(r"^C-\d+(?:\.\d+)?$")
DM_TOKEN_RE = re.compile(r"^DM-\d{3}$")
FR_DEFINITION_RE = re.compile(r"(?m)^- \*\*(FR-\d{3})\*\*:")
DM_BOLD_RE = re.compile(r"(?m)^\s*(?:[-*+]\s+)?\*\*(DM-\d{3})\*\*")
DM_TABLE_RE = re.compile(r"(?m)^\s*\|\s*(?:\*\*)?(DM-\d{3})(?:\*\*)?\s*\|")
HUNK_RE = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")
BASELINE_COMMIT_ROW_RE = re.compile(r"(?m)^baseline_commit=(\S+)\s*$")
BASELINE_TREE_ROW_RE = re.compile(r"(?m)^baseline_tree_clean=(\S+)\s*$")


class InputError(Exception):
    """The derivation cannot proceed — exit 2, never a zero-branch reading (C-111/C-112)."""


# --------------------------------------------------------------------------- #
# Small helpers
# --------------------------------------------------------------------------- #

def _git(repo, *args):
    proc = subprocess.run(
        ["git", *args], cwd=str(repo), capture_output=True, text=True)
    if proc.returncode != 0:
        raise InputError(
            "baseline-error: `git %s` failed in %s: %s"
            % (" ".join(args), repo, proc.stderr.strip())
        )
    return proc.stdout


def _script_repo_root():
    root = Path(__file__).resolve().parents[2]
    # Guard: through the `.specify/scripts/python/` mirror, parents[2] is `.specify`; a
    # directory named `.specify` is never a repository root.
    if root.name == ".specify":
        root = root.parent
    return root


def _load_mirror_pairs():
    """The one mirror mapping (C-104): read out of `sync-mirrors.py`, never re-declared."""
    engine = Path(__file__).resolve().with_name("sync-mirrors.py")
    if not engine.is_file():
        raise InputError("mirror-pairs-unavailable: %s is missing beside this checker" % engine)
    spec = importlib.util.spec_from_file_location("_declared_branch_mirror_engine", engine)
    if spec is None or spec.loader is None:
        raise InputError("mirror-pairs-unavailable: cannot load %s" % engine)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return list(getattr(module, "MIRROR_PAIRS", ()))


def _clause_extract():
    """The sibling clause extractor (the clause grammar's executable counterpart)."""
    sibling = Path(__file__).resolve().with_name("clause_extract.py")
    if not sibling.is_file():
        raise InputError(
            "clause-extractor-unavailable: %s is missing beside this checker" % sibling)
    spec = importlib.util.spec_from_file_location("_declared_branch_clause_extract", sibling)
    if spec is None or spec.loader is None:
        raise InputError("clause-extractor-unavailable: cannot load %s" % sibling)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


# --------------------------------------------------------------------------- #
# Candidate enumeration (C-104…C-106)
# --------------------------------------------------------------------------- #

def _is_excluded_path(path):
    if any(name in path.split("/") for name in EXCLUDED_NAMES):
        return True
    if any(path.startswith(prefix) for prefix in EXCLUDED_PREFIXES):
        return True
    if any(path.startswith(prefix) for prefix in EXCLUDED_TOPLEVEL):
        return True
    return any(marker in path for marker in EXCLUDED_CONTAINS)


def _is_mirror_copy(path, changed_paths, mirror_pairs):
    """True when `path` is the mirror side of a pair whose canonical source also changed."""
    for source_root, mirror_root, _strict, _excluded in mirror_pairs:
        if path != mirror_root and not path.startswith(mirror_root + "/"):
            continue
        tail = path[len(mirror_root):].lstrip("/")
        source = source_root + ("/" + tail if tail else "")
        if source in changed_paths:
            return True
    return False


def _changed_paths(repo, baseline):
    """[(path, status)] from the baseline to the working tree, untracked included."""
    changed = []
    for line in _git(repo, "diff", "--name-status", baseline).splitlines():
        parts = line.split("\t")
        if len(parts) < 2 or not parts[0]:
            continue
        # A rename/copy names both sides; the new path is the one judged.
        changed.append((parts[-1].strip(), parts[0].strip()))
    for line in _git(repo, "ls-files", "--others", "--exclude-standard").splitlines():
        path = line.strip()
        if path:
            changed.append((path, "U"))
    unique = {}
    for path, status in changed:
        unique.setdefault(path, status)
    return sorted(unique.items())


def _added_lines(repo, baseline, path, status):
    """[(line_no, text)] — the added lines of one changed file (current-tree numbering)."""
    if status == "U":
        text = (repo / path).read_text(encoding="utf-8")
        return list(enumerate(text.splitlines(), 1))
    added = []
    new_line = None
    for raw in _git(repo, "diff", "-U0", baseline, "--", path).splitlines():
        header = HUNK_RE.match(raw)
        if header:
            new_line = int(header.group(1))
            continue
        if new_line is None:
            continue
        if raw.startswith("+"):
            added.append((new_line, raw[1:]))
            new_line += 1
        elif raw.startswith("\\"):
            continue
        elif raw.startswith("-"):
            continue
        else:
            new_line += 1
    return added


def _match_family(text, surface_class):
    for pattern, family in BRANCH_PATTERNS:
        if FAMILY_SURFACE[family] != surface_class:
            continue
        if pattern.search(text):
            return family
    return None


def _surface_class(path):
    return SURFACE_BY_EXTENSION.get(Path(path).suffix.lower())


def _assign_ids(candidates):
    """I-4: stable ids from (path, snippet, occurrence index); deterministic ordering."""
    occurrences = {}
    for candidate in candidates:
        key = (candidate["path"], candidate["snippet"])
        occurrences[key] = occurrences.get(key, 0) + 1
        digest = hashlib.sha256(
            ("%s\n%s\n%d" % (candidate["path"], candidate["snippet"],
                             occurrences[key])).encode("utf-8")
        ).hexdigest()
        candidate["candidate_id"] = "DB-" + digest[:12]
    candidates.sort(key=lambda c: (c["path"], c["line"], c["candidate_id"]))
    return candidates


def enumerate_candidates(repo, baseline):
    """(candidates, skipped_files) for the baseline → working-tree change set (C-104)."""
    mirror_pairs = _load_mirror_pairs()
    changed = _changed_paths(repo, baseline)
    changed_paths = {path for path, _status in changed}
    candidates = []
    skipped = []
    for path, status in changed:
        if _is_excluded_path(path):
            continue
        if _is_mirror_copy(path, changed_paths, mirror_pairs):
            continue
        absolute = repo / path
        if status.startswith("D") or not absolute.is_file():
            skipped.append({"path": path, "skip_reason": "deleted"})
            continue
        data = absolute.read_bytes()
        if b"\x00" in data:
            skipped.append({"path": path, "skip_reason": "binary"})
            continue
        surface_class = _surface_class(path)
        if surface_class is None:
            skipped.append({"path": path, "skip_reason": "undeclared-extension"})
            continue
        for line_number, text in _added_lines(repo, baseline, path, status):
            family = _match_family(text, surface_class)
            if family is None:
                continue
            candidates.append({
                "path": path,
                "line": line_number,
                "snippet": text.strip()[:200],
                "surface_class": surface_class,
                "pattern_family": family,
            })
    return _assign_ids(candidates), sorted(skipped, key=lambda item: item["path"])


# --------------------------------------------------------------------------- #
# Entry baseline (C-112 / DM-001)
# --------------------------------------------------------------------------- #

def _read_entry_baseline(feature_dir, baseline):
    """Named first-capture failure when the row is missing, mismatched or dirty (C-112)."""
    verification = feature_dir / "verification.md"
    if not verification.is_file():
        raise InputError(
            "first-capture-failure: %s is missing (capture the entry baseline before the "
            "first task)" % verification)
    text = verification.read_text(encoding="utf-8")
    commit_row = BASELINE_COMMIT_ROW_RE.search(text)
    if commit_row is None:
        raise InputError(
            "first-capture-failure: verification.md carries no baseline_commit row")
    recorded = commit_row.group(1)
    if recorded != baseline:
        raise InputError(
            "first-capture-failure: recorded baseline_commit=%s does not equal --baseline %s"
            % (recorded, baseline))
    tree_row = BASELINE_TREE_ROW_RE.search(text)
    if tree_row is None:
        raise InputError(
            "first-capture-failure: verification.md carries no baseline_tree_clean row")
    if tree_row.group(1) != "clean":
        raise InputError(
            "first-capture-failure: baseline_tree_clean=%s — the entry tree was not clean, "
            "so the change set cannot be trusted" % tree_row.group(1))


def _resolve_baseline(repo, baseline):
    proc = subprocess.run(
        ["git", "rev-parse", "--verify", baseline + "^{commit}"],
        cwd=str(repo), capture_output=True, text=True)
    if proc.returncode != 0:
        raise InputError(
            "baseline-error: %r does not resolve to a commit in %s" % (baseline, repo))


# --------------------------------------------------------------------------- #
# Ledger validation (C-107 / DM-003)
# --------------------------------------------------------------------------- #

def _read_ledger(feature_dir):
    ledger_path = feature_dir / LEDGER_REL
    if not ledger_path.is_file():
        raise InputError(
            "ledger-error: the classification ledger is missing at %s" % ledger_path)
    try:
        return json.loads(ledger_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise InputError("ledger-error: the classification ledger is unreadable (%s)" % exc)


def _validate_ledger(ledger, candidates):
    """({candidate_id: entry}, violations) — every candidate exactly one valid entry."""
    if not isinstance(ledger, dict) or ledger.get("schema") != LEDGER_SCHEMA:
        raise InputError(
            "ledger-error: the ledger schema MUST be %r" % LEDGER_SCHEMA)
    entries = ledger.get("entries")
    if not isinstance(entries, list):
        raise InputError("ledger-error: the ledger carries no `entries` list")
    known = {candidate["candidate_id"] for candidate in candidates}
    by_id = {}
    violations = []
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            violations.append("entries[%d] is not an object" % index)
            continue
        candidate_id = entry.get("candidate_id")
        if not isinstance(candidate_id, str) or not candidate_id:
            violations.append("entries[%d] carries no candidate_id" % index)
            continue
        if candidate_id not in known:
            violations.append("unknown candidate_id %s" % candidate_id)
            continue
        if candidate_id in by_id:
            violations.append("duplicate entry for candidate %s" % candidate_id)
            continue
        classification = entry.get("classification")
        if classification not in CLASSIFICATIONS:
            violations.append(
                "%s: classification %r is outside %r"
                % (candidate_id, classification, CLASSIFICATIONS))
            continue
        reason = entry.get("reason")
        if not isinstance(reason, str) or not reason.strip():
            violations.append("%s: reason is empty" % candidate_id)
            continue
        if classification == "new":
            justification = entry.get("justification")
            if not isinstance(justification, str) or not justification.strip():
                violations.append(
                    "%s: a new row carries no justification (the FR-002 anchor-branch "
                    "justification)" % candidate_id)
            if "anchors" not in entry:
                violations.append("%s: a new row carries no anchors key" % candidate_id)
            elif not isinstance(entry.get("anchors"), list):
                violations.append("%s: anchors must be a list" % candidate_id)
        by_id[candidate_id] = entry
    for candidate_id in sorted(known - set(by_id)):
        violations.append("candidate %s has no ledger entry" % candidate_id)
    return by_id, violations


# --------------------------------------------------------------------------- #
# Anchor resolution (C-108 / DM-005)
# --------------------------------------------------------------------------- #

def _anchor_definitions(feature_dir):
    """Existence sets per anchor kind, read from the feature's own formal artifacts."""
    definitions = {"fr": set(), "clause": set(), "data-model": set()}
    requirements = feature_dir / "requirements.md"
    if requirements.is_file():
        definitions["fr"] = set(
            FR_DEFINITION_RE.findall(requirements.read_text(encoding="utf-8")))
    contracts_dir = feature_dir / "contracts"
    if contracts_dir.is_dir():
        extractor = _clause_extract()
        for contract in sorted(contracts_dir.glob("*.md")):
            definitions["clause"].update(extractor.extract_clauses(contract))
    data_model = feature_dir / "data-model.md"
    if data_model.is_file():
        text = data_model.read_text(encoding="utf-8")
        definitions["data-model"] = set(DM_BOLD_RE.findall(text)) | set(
            DM_TABLE_RE.findall(text))
    return definitions


def _resolve_anchor(token, definitions):
    """DM-005: the kind names a RESOLVED anchor; an unresolved token reads `unresolvable`."""
    if FR_TOKEN_RE.match(token):
        kind = "fr"
    elif CLAUSE_TOKEN_RE.match(token):
        kind = "clause"
    elif DM_TOKEN_RE.match(token):
        kind = "data-model"
    else:
        return {"token": token, "kind": "unresolvable", "resolved": False}
    if token in definitions[kind]:
        return {"token": token, "kind": kind, "resolved": True}
    return {"token": token, "kind": "unresolvable", "resolved": False}


# --------------------------------------------------------------------------- #
# Inventory + reading (C-109 / C-110 / DM-004 / DM-006)
# --------------------------------------------------------------------------- #

def _utc_now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _inventory_rel(feature_dir, repo):
    try:
        return (feature_dir / INVENTORY_REL).relative_to(repo).as_posix()
    except ValueError:  # a feature dir outside the repo is not a run this checker judges
        return (feature_dir / INVENTORY_REL).as_posix()


def _untraceable_entry(row, unresolved_tokens):
    entry = "%s@%s:%d (%s" % (
        row["candidate_id"], row["path"], row["line"], row["reason"])
    if unresolved_tokens:
        entry += ", anchors: " + " ".join(unresolved_tokens)
    return entry + ")"


def _emit_reading(declared, traced, untraceable, named_entries, inventory_path):
    print("declared_branch_counts=declared=%d traced=%d untraceable=%d"
          % (declared, traced, untraceable))
    print("declared_branch_untraceable=%s" % ("; ".join(named_entries) or "none"))
    print("declared_branch_inventory=%s" % inventory_path)


def derive(repo, feature_dir, baseline):
    """The gate reading; returns the checker's exit code (C-111)."""
    _read_entry_baseline(feature_dir, baseline)
    _resolve_baseline(repo, baseline)
    candidates, skipped = enumerate_candidates(repo, baseline)
    ledger = _read_ledger(feature_dir)
    by_id, violations = _validate_ledger(ledger, candidates)
    if violations:
        for violation in violations:
            print("ledger validation: %s" % violation, file=sys.stderr)
        raise InputError("ledger-error: %d violation(s)" % len(violations))
    definitions = _anchor_definitions(feature_dir)
    new_rows = []
    moved_rows = []
    excluded_rows = []
    untraceable_rows = []
    named = []
    traced = 0
    for candidate in candidates:
        entry = by_id[candidate["candidate_id"]]
        classification = entry["classification"]
        if classification == "moved":
            moved_rows.append(dict(candidate, reason=entry["reason"]))
            continue
        if classification == "excluded":
            excluded_rows.append(dict(candidate, reason=entry["reason"]))
            continue
        anchors = [_resolve_anchor(str(token), definitions)
                   for token in entry.get("anchors", [])]
        row = dict(candidate, reason=entry["reason"],
                   justification=entry["justification"], anchors=anchors)
        new_rows.append(row)
        if any(anchor["resolved"] for anchor in anchors):
            traced += 1
            continue
        unresolved = [anchor for anchor in anchors if not anchor["resolved"]]
        untraceable_rows.append(dict(
            candidate, reason=entry["reason"], unresolved_anchors=unresolved))
        named.append(_untraceable_entry(row, [anchor["token"] for anchor in unresolved]))
    declared = len(new_rows)
    untraceable = len(untraceable_rows)
    inventory = {
        "schema": INVENTORY_SCHEMA,
        "feature": feature_dir.name,
        "baseline_commit": baseline,
        "generated_at": _utc_now(),
        "counts": {
            "declared": declared,
            "traced": traced,
            "untraceable": untraceable,
        },
        "new_rows": new_rows,
        "moved_rows": moved_rows,
        "excluded_rows": excluded_rows,
        "untraceable": untraceable_rows,
        "skipped_files": skipped,
    }
    target = feature_dir / INVENTORY_REL
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        json.dumps(inventory, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    _emit_reading(declared, traced, untraceable, named,
                  _inventory_rel(feature_dir, repo))
    return EXIT_GREEN if untraceable == 0 else EXIT_RED


# --------------------------------------------------------------------------- #
# CLI surface (C-102/C-103)
# --------------------------------------------------------------------------- #

# --version / undeclared-option handling through the one script-interface helper (C-102).
# `guard_argv()` answers --version and rejects an undeclared option BEFORE any parser reads
# the line; `--help` is left to argparse's own body, whose four labels ship below.
import sys as _sig_sys  # noqa: E402
import pathlib as _sig_pathlib

_SIG_DIR = str(_sig_pathlib.Path(__file__).resolve().parent)
if _SIG_DIR not in _sig_sys.path:
    _sig_sys.path.insert(0, _SIG_DIR)
try:  # the helper owns the rule; an engine copy WITHOUT it still runs its actions
    from script_interface_cli import configure_parser as _sig_configure  # noqa: E402
    from script_interface_cli import guard_argv as _sig_guard  # noqa: E402
except ImportError:  # a sandbox/handler copy carries the engine but not the helper
    def _sig_configure(parser, **_kwargs):
        return parser

    def _sig_guard(_argv=None, declared=None, **_kwargs):
        return None


def _build_parser():
    parser = argparse.ArgumentParser(
        prog="declared-branch-check.py",
        description="Enumerate and judge the declared-branch inventory of one implement run "
                    "(Feature 118).",
    )
    _sig_configure(
        parser,
        effects="collect writes nothing; derive regenerates "
                "<feature-dir>/test-evidence/declared-branches.json wholesale",
        codes="0 reading green; 1 reading red (untraceable >= 1); 2 the reading cannot be "
              "derived",
    )
    subparsers = parser.add_subparsers(dest="action", required=True)
    for action, help_text in (
        ("collect", "read-only: enumerate candidate branch lines, print JSON"),
        ("derive", "validate the ledger, resolve anchors, write the inventory, print the "
                   "reading"),
    ):
        action_parser = subparsers.add_parser(action, help=help_text)
        _sig_configure(action_parser)
        action_parser.add_argument(
            "--repo", default="",
            help="repository root (default: the checkout this checker lives in)")
        action_parser.add_argument(
            "--feature-dir", required=True,
            help="the feature directory holding verification.md, requirements.md, "
                 "contracts/ and data-model.md (relative paths resolve against --repo)")
        action_parser.add_argument(
            "--baseline", required=True,
            help="the implement entry-baseline commit SHA")
    return parser


def main(argv=None):
    _sig_guard(argv, declared=["--repo", "--feature-dir", "--baseline"])
    parser = _build_parser()
    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve() if args.repo else _script_repo_root()
    feature_dir = Path(args.feature_dir)
    if not feature_dir.is_absolute():
        feature_dir = repo / feature_dir
    feature_dir = feature_dir.resolve()
    try:
        if args.action == "collect":
            _resolve_baseline(repo, args.baseline)
            candidates, skipped = enumerate_candidates(repo, args.baseline)
            print(json.dumps({
                "schema": CANDIDATES_SCHEMA,
                "baseline_commit": args.baseline,
                "candidates": candidates,
                "skipped_files": skipped,
            }, indent=2, sort_keys=True))
            return EXIT_GREEN
        return derive(repo, feature_dir, args.baseline)
    except InputError as exc:
        if args.action == "derive":
            print("declared_branch_counts=not-evaluated (%s)" % exc)
        print("declared-branch-check: %s" % exc, file=sys.stderr)
        return EXIT_CANNOT_DERIVE


if __name__ == "__main__":
    sys.exit(main())