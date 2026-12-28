#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""loop-state.py — read-only loop state snapshot engine (Feature 065 / Slice 065a).

One deterministic, read-only call aggregates: state spine, Line Registry entry,
pid/status/log/heartbeat four-piece signals, watchbeat marker, stage artifacts,
git commit evidence and the watcher verdict when obtainable. Emits a single
JSON envelope (schema_version: 1). Supports `snapshot`, `--probe`,
`--self-test`, the read-only `check-spine` validator and the `recover`
program (dry-run by default; `--apply` writes).

Read-only boundary: the only write path is an explicit --out file, which must
resolve outside the state dir and the repo working tree (realpath before any
temp file is created; atomic replace via a same-directory temp file).

Derived loop_state mapping: the SINGLE OWNER is slice requirements.md FR-004
(parent #FR-004). The `DERIVED_MAPPING` table below is a mirror of that table;
references/state-awareness.md mirrors it too. Nothing here claims ownership of
the table (contract test pins this attribution).

Stage artifact map: `STAGE_ARTIFACTS` is the runtime owner of the stage ->
required artifacts / owned-only paths / commit obligation mapping (contract
C-50); the reference section of the same name is its human-readable mirror.

Thresholds: start-grace / deadline-grace / heartbeat-max-age defaults are owned
by .specify/scripts/watch-target.sh (--help "Defaults:" line). This engine never embeds
a second set of numbers; when discovery fails the value stays unknown and the
dependent checks do not fire. retry_limit default is owned by
references/stage-prompts.md § Stall Handling.

Thresholds and evidence semantics mirror `watch-target.sh` (R-03/R-05): the
four-piece files are space envelopes, the sentinel is the last non-empty log
line == the render of the declaration-layer fact `driver-completion-sentinels`
(`.specify/shared/declarations/facts/driver-completion-sentinels.yaml#/statement`), and
watcher verdict codes (10-16) are data recorded in watch_verdict.exit_code,
never reused as this CLI's code.

Exit codes: 0 / 1 / 2 only (see --help).

Python >= 3.8, standard library only. No daemon, no network, no polling.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_VERSION = 1

EXIT_OK = 0          # evaluation succeeded (any loop_state is data)
EXIT_REFUSED = 1     # refused / validation failed (unimplemented action refusal)
EXIT_USAGE = 2       # argument error or unreadable required CLI input

WATCHER_EXIT_CODES = "10-16"  # data only; owner: watch-target.sh --help

# Refusal seam (065a compatibility): both actions are implemented, the mapping
# stays as an empty seam so no action is routed to a structured refusal.
REFUSAL_OWNER = {}

# Closed 23-code violation table for check-spine (contract C-12, verbatim).
VIOLATION_CODES = [
    "machine-segment-missing", "malformed-fence", "malformed-line",
    "duplicate-key", "bare-state-key", "non-spine-key", "empty-value",
    "schema-unsupported", "state-missing", "invalid-state", "invalid-stage",
    "invalid-integer", "negative-attempt", "invalid-epoch", "invalid-verdict",
    "invalid-evidence", "missing-required-field", "invalid-attempt",
    "incomplete-salvage", "unexpected-salvage-fields",
    "verdict-state-conflict", "branch-mismatch", "base-commit-mismatch",
]
SPINE_STATE_VALUES = ["running", "retrying", "stalled", "reentry-required",
                      "done"]
WATCHER_VERDICT_SET = ["RUNNING", "DONE", "INCOMPLETE", "ANOMALY", "FAILED",
                       "DEAD", "TIMEOUT", "NO_SIGNAL"]

# retry_limit default — owner: references/stage-prompts.md § Stall Handling
# ("同阶段重试上限缺省 3 次"). Contract test pins this constant to the owner
# literal; do not change it here without the owner document.
RETRY_LIMIT_DEFAULT = 3

LOOP_STATES = [
    "RUNNING", "DONE", "INCOMPLETE", "ANOMALY", "FAILED", "DEAD", "TIMEOUT",
    "NO_SIGNAL", "STALLED", "REENTRY_REQUIRED", "UNKNOWN",
]
RECOVERY_ACTIONS = ["none", "watch", "verify", "resume", "retry", "stop"]
RECOVERY_RESULTS = ["dry-run", "applied", "already-applied", "locked",
                    "refused", "failed"]
SNAPSHOT_REASON_VOCAB = [
    "not-dispatched", "remote-unreachable", "evidence-gap", "unwatched",
    "deadline-overrun-live", "running", "done-complete",
    "commit-baseline-unknown", "stalled-handoff", "salvage-accepted",
    "artifacts-uncommitted", "salvage-not-recorded", "false-completion",
    "terminal-retry", "attempts-exhausted", "stale-unisolated",
    "lifecycle-spine-violation",
]
RECOVER_RESULT_REASON_VOCAB = [
    "no-run-identity", "window-unknown", "action-changed",
    "salvage-evidence-not-locatable", "implement-code-uncommitted",
    "attempt-unknown", "path-out-of-stage", "unmerged-entries",
    "missing-context",
]
INTERRUPTION_FORMS = [
    "unwatched", "dead-no-exit-record", "deadline-overrun-live",
    "heartbeat-stalled", "artifacts-without-completion", "stale-signal",
    "lifecycle-spine-violation", "remote-unreachable",
]
# Forms 065a detects (C-33); heartbeat-stalled / lifecycle-spine-violation are
# 065b's — the vocabulary stays closed here, 065a never emits them.
FORMS_065A = [
    "unwatched", "dead-no-exit-record", "deadline-overrun-live",
    "artifacts-without-completion", "stale-signal", "remote-unreachable",
]
# Forms 065b detects, emitted with detector="065b" (C-49).
FORMS_065B = ["heartbeat-stalled", "lifecycle-spine-violation"]

# ---------------------------------------------------------------------------
# Declaration layer (Feature 084, batch 2 rows of C-044)
#
# Four values this engine used to spell inline are declaration-layer facts:
#
#   driver-stage-sequence       .specify/shared/declarations/facts/driver-stage-sequence.yaml#/statement
#   driver-stage-artifacts      .specify/shared/declarations/facts/driver-stage-artifacts.yaml#/statement
#   driver-completion-sentinels .specify/shared/declarations/facts/driver-completion-sentinels.yaml#/statement
#
# All three are read through the one shared entry (`.specify/scripts/python/declaration_reader.py`), so editing
# a declaration changes this engine's behaviour with no edit here, and a second copy of any of these
# values in this file is the defect the layer exists to make impossible (`C-047` steps 3–5).
#
# Degradation (`FR-012` / `C-049`): this engine is read-only and MUST NOT raise on a layer it cannot
# read — a project that never received the declarations keeps evaluating. The absent fact is
# therefore *labelled* on stderr and the pre-migration table/render/order stands; a degraded read is
# never silent and never a pass.
# ---------------------------------------------------------------------------

READ_ENTRY_REL = Path("scripts") / "python" / "declaration_reader.py"
STAGE_SEQUENCE_FACT = "driver-stage-sequence"
STAGE_ARTIFACTS_FACT = "driver-stage-artifacts"
SENTINEL_FACT = "driver-completion-sentinels"


def declaration_entry():
    """The declaration layer's read entry, located from this file's own resolved path.

    The engine exists in three physical copies — the framework source, this repository's mirror and a
    client project's `.specify/` — so the walk resolves each copy to its **own** layer: the nearest
    ancestor carrying `.specify/scripts/python/declaration_reader.py` is the layer that invocation belongs to,
    and a nested tree cannot misdirect it. Read-only: nothing is written, and the import happens only
    once, at module load.
    """
    for parent in Path(__file__).resolve().parents:
        candidate = parent / READ_ENTRY_REL
        if candidate.is_file():
            directory = str(candidate.parent)
            if directory not in sys.path:
                sys.path.insert(0, directory)
            import declaration_reader
            return declaration_reader
    return None


DECLARATIONS = declaration_entry()
_LABELLED_FACTS = set()


def label_absent(slug):
    """Print the `STR-014` instance for a fact this engine could not read, once per slug.

    The text comes from the layer's own `absent_label` so no second copy of the code is spelled here;
    with the layer itself unreachable the note degrades to free text, which is all that path can
    honestly report (`FR-013` lets the degraded wording be free).
    """
    if slug in _LABELLED_FACTS:
        return
    _LABELLED_FACTS.add(slug)
    if DECLARATIONS is not None:
        note = DECLARATIONS.absent_label(slug)
    else:
        note = "declaration layer unreachable: %s" % slug
    sys.stderr.write("loop-state: %s\n" % note)


def declared_statement(slug):
    """`statement` of one fact declaration, or `None` when unreadable (labelled, never raised)."""
    if DECLARATIONS is None:
        label_absent(slug)
        return None
    try:
        return DECLARATIONS.load_fact(
            DECLARATIONS.find_repo(Path(__file__).resolve()), slug)["body"].get("statement")
    except (DECLARATIONS.DeclarationError, TypeError, ValueError):
        label_absent(slug)
        return None


def declared_sequence(slug):
    """`statement` as an ordered sequence; an unreadable or malformed one is empty, and labelled."""
    values = declared_statement(slug)
    if not isinstance(values, list) or not values:
        label_absent(slug)
        return ()
    return tuple(str(value) for value in values)


def declared_mapping(slug):
    """`statement` as a mapping; an unreadable or malformed one is empty, and labelled."""
    values = declared_statement(slug)
    if not isinstance(values, dict) or not values:
        label_absent(slug)
        return {}
    return dict(values)


#: The driver's stage order and the sentinel's shape. An empty read is `FR-012`'s compatibility path
#: (labelled above), which the two consumers below honour instead of substituting a second copy.
STAGE_SEQUENCE = declared_sequence(STAGE_SEQUENCE_FACT)
SENTINEL_SHAPE = declared_mapping(SENTINEL_FACT)
SENTINEL_PATTERN = str(SENTINEL_SHAPE.get("pattern") or "").strip()
SENTINEL_TRANSFORM = str(SENTINEL_SHAPE.get("transform") or "").strip().lower()


# ---------------------------------------------------------------------------
# Stage artifact map (C-50/C-51/C-52)
#
# The value is "stage -> artifacts[] / owned_paths[] / commit_required / no_change_allowed",
# owned by the `driver-stage-artifacts` declaration and read through the shared entry. Paths are
# relative to the resolved spec_dir; implement expresses completeness through code/test commit
# evidence and has no file artifact. references/state-awareness.md §Stage Artifact Map mirrors the
# effective table item by item (contract test pins the five dimensions).
#
# The literal below is `FR-012`'s compatibility value: it is used only when the declaration cannot be
# read (labelled on stderr), and it also stays the greppable assignment the isomorphism contract test
# parses for the roster owner's stage keys — so it MUST keep its literal shape even though the
# declaration is the authority. Its **order** is the `driver-stage-sequence` declaration's, applied
# below; the order is never this literal's own claim.
# ---------------------------------------------------------------------------

IMPLEMENT_CODE_PATHSPEC = [
    "src/", "skills/", ".specify/scripts/", "tests/", ".specify/templates/", "agents/",
]

STAGE_ARTIFACTS = {
    "requirements": {
        "artifacts": ["requirements.md"],
        "owned_paths": [],
        "commit_required": True,
        "no_change_allowed": False,
    },
    "clarify": {
        "artifacts": ["requirements.md"],
        "owned_paths": [],
        "commit_required": True,
        "no_change_allowed": True,
    },
    "plan": {
        "artifacts": ["plan.md", "data-model.md", "contracts/",
                      "quickstart.md", "feature-ref.md"],
        "owned_paths": ["research.md"],
        "commit_required": True,
        "no_change_allowed": False,
    },
    "tasks": {
        "artifacts": ["tasks.md"],
        "owned_paths": [],
        "commit_required": True,
        "no_change_allowed": False,
    },
    "checklist": {
        "artifacts": ["checklists/"],
        "owned_paths": [],
        "commit_required": True,
        "no_change_allowed": False,
    },
    "analyze": {
        "artifacts": [],
        "owned_paths": [],
        "commit_required": False,
        "no_change_allowed": True,
    },
    "implement": {
        "artifacts": [],
        "owned_paths": [],
        "commit_required": True,
        "no_change_allowed": False,
    },
    "review": {
        "artifacts": ["review.md"],
        "owned_paths": [],
        "commit_required": True,
        "no_change_allowed": False,
    },
}

# ---------------------------------------------------------------------------
# The map's authority: the `driver-stage-artifacts` declaration, when it is readable.
#
# A declared row is used only if it is a *complete* four-dimension row and the declared stage set
# matches the literal's — a half-row or a tenth stage would change what "complete" means for a live
# snapshot, so either one is reported and the literal stands rather than being half-overwritten.
# `commit_required` / `no_change_allowed` are compared by identity downstream (`is True` / `is False`
# in the envelope and in 065's contract test), so the declared scalars are coerced to real booleans
# here: the declaration spells them as `true` / `false` and the subset parser hands back strings.
# ---------------------------------------------------------------------------

_FLAG_VALUES = {"true": True, "yes": True, "false": False, "no": False}


def declared_flag(value):
    """One declared boolean as a real `bool`, or `None` when the value is not a boolean."""
    if isinstance(value, bool):
        return value
    flag = _FLAG_VALUES.get(str(value).strip().lower())
    return flag


def declared_artifact_row(value):
    """One declared stage row normalized to the table's four dimensions, or `None` when malformed."""
    if not isinstance(value, dict):
        return None
    row = {}
    for key in ("artifacts", "owned_paths"):
        item = value.get(key)
        if not isinstance(item, list):
            return None
        row[key] = [str(entry) for entry in item]
    for key in ("commit_required", "no_change_allowed"):
        flag = declared_flag(value.get(key))
        if flag is None:
            return None
        row[key] = flag
    return row


def apply_declared_artifacts():
    """`(rows, code_pathspec)` — the declaration's when it is usable, the literal's otherwise."""
    statement = declared_mapping(STAGE_ARTIFACTS_FACT)
    declared = statement.get("stages")
    if not isinstance(declared, dict) or not declared:
        return STAGE_ARTIFACTS, IMPLEMENT_CODE_PATHSPEC
    rows = {}
    for stage, value in declared.items():
        row = declared_artifact_row(value)
        if row is None:
            sys.stderr.write(
                "loop-state: %s: stage %r is not a complete four-dimension row; "
                "the inline table stands\n" % (STAGE_ARTIFACTS_FACT, stage))
            return STAGE_ARTIFACTS, IMPLEMENT_CODE_PATHSPEC
        rows[str(stage)] = row
    if set(rows) != set(STAGE_ARTIFACTS):
        sys.stderr.write(
            "loop-state: %s names %d stage(s) (%s) but this engine carries %d (%s); "
            "the inline table stands\n"
            % (STAGE_ARTIFACTS_FACT, len(rows), ", ".join(sorted(rows)),
               len(STAGE_ARTIFACTS), ", ".join(sorted(STAGE_ARTIFACTS))))
        return STAGE_ARTIFACTS, IMPLEMENT_CODE_PATHSPEC
    pathspec = statement.get("implement_code_pathspec")
    if not isinstance(pathspec, list) or not pathspec:
        pathspec = IMPLEMENT_CODE_PATHSPEC
    return rows, [str(entry) for entry in pathspec]


STAGE_ARTIFACTS, IMPLEMENT_CODE_PATHSPEC = apply_declared_artifacts()

# The declared stage sequence orders the rows above; with today's declarations the order is unchanged
# (both faces named the same eight stages in the same order on 2026-11-05), so this is the ordering
# the table always had, now taken from its owner. A key set that does not match the declaration is a
# wiring defect and says so instead of being swallowed — the engine still evaluates on the order it
# carries, because a read-only snapshot may not invent a stage the table has no row for.
if STAGE_SEQUENCE and set(STAGE_SEQUENCE) == set(STAGE_ARTIFACTS):
    STAGE_ARTIFACTS = {stage: STAGE_ARTIFACTS[stage] for stage in STAGE_SEQUENCE}
elif STAGE_SEQUENCE:
    sys.stderr.write(
        "loop-state: %s names %d stage(s) (%s) but STAGE_ARTIFACTS carries %d (%s); order not applied\n"
        % (STAGE_SEQUENCE_FACT, len(STAGE_SEQUENCE), ", ".join(STAGE_SEQUENCE),
           len(STAGE_ARTIFACTS), ", ".join(STAGE_ARTIFACTS)))

# ---------------------------------------------------------------------------
# Derived loop_state mapping — MIRROR of requirements.md FR-004 (the single
# owner). Row shape is {order, state, condition}: `order` is the FR-004 clause
# number and rows sharing an order are alternatives inside that clause.
# Contract test pins this table against the FR-004 clauses (three-way check
# with references/state-awareness.md §Derived Mapping, created by T018).
# ---------------------------------------------------------------------------

DERIVED_MAPPING = [
    {"order": 1, "state": "STALLED", "condition": "spine_state=stalled"},
    {"order": 1, "state": "REENTRY_REQUIRED",
     "condition": "spine_state=reentry-required"},
    {"order": 2, "state": "ANOMALY",
     "condition": "exit record or dead pid, last log line starts with ANOMALY:"},
    {"order": 2, "state": "FAILED",
     "condition": "exit record with non-zero exit code"},
    {"order": 2, "state": "DONE",
     "condition": "exit record exit=0 + final-line sentinel + artifacts complete"},
    {"order": 2, "state": "INCOMPLETE",
     "condition": "exit record exit=0 + (no final-line sentinel or artifacts incomplete)"},
    {"order": 3, "state": "DONE",
     "condition": "no exit record + final-line sentinel + artifacts complete"},
    {"order": 3, "state": "INCOMPLETE",
     "condition": "no exit record + final-line sentinel + artifacts incomplete"},
    {"order": 4, "state": "DEAD",
     "condition": "no exit record + pid record dead or start token mismatch"},
    {"order": 5, "state": "TIMEOUT",
     "condition": "now >= stage_deadline_epoch + deadline-grace, no terminal evidence"},
    {"order": 6, "state": "NO_SIGNAL",
     "condition": "no pid record and no exit record, past start grace"},
    {"order": 7, "state": "RUNNING",
     "condition": "pid alive or fresh heartbeat, no terminal evidence"},
    {"order": 8, "state": "UNKNOWN", "condition": "none of the above"},
]

SPINE_FIELDS = [
    "stage_started_at", "stage_deadline_epoch", "stage_base_commit", "attempt",
    "retry_limit", "last_verdict", "salvage", "salvage_evidence", "salvage_at",
    "pid_path", "status_path", "log_path", "heartbeat_path", "run_id",
]
# Fields whose absence is reported in missing_fields (a v1 spine that omits them
# is degraded, not merely terse).
REQUIRED_SPINE_FIELDS = [
    "stage_started_at", "stage_deadline_epoch", "stage_base_commit", "attempt",
    "retry_limit", "run_id",
]
INT_SPINE_FIELDS = {
    "stage_started_at", "stage_deadline_epoch", "attempt", "retry_limit",
}

# Evidence signals in the fixed order this engine reports them.
SIGNAL_ORDER = ["pid", "status", "heartbeat", "watchbeat"]
STALE_REASONS = ["run-mismatch", "before-stage-start", "legacy-stale"]

HELP_EPILOG = """Actions:
  snapshot     read-only loop state snapshot (default)
  check-spine  read-only state spine validator (0 pass, 1 violations)
  recover      recovery program (dry-run by default; --apply writes)

Exit codes:
  0  evaluation succeeded (any loop_state is data, never encoded as exit code)
     or recover succeeded (dry-run / applied / already-applied / stop)
  1  rejected or validation failed: check-spine violations, recover refused /
     locked / failed
  2  argument error, or a required CLI input (--line-id, a readable spine for
     check-spine, or an explicitly provided --probe file) missing / unreadable
     / unparsable. Evidence sources are NOT required inputs: an unreadable
     evidence file is reported as status=missing and the evaluation still
     completes with exit 0.

Watcher verdict codes (%s) are DATA: this CLI records them verbatim in
watch_verdict.exit_code and never reuses or redefines them as its own exit
codes. Threshold defaults are owned by watch-target.sh (--help Defaults line);
this engine embeds no second set of numbers.

Write boundary: snapshot and check-spine write nothing (the only write path is
an explicit --out file, which must resolve outside the state dir and the repo
working tree via realpath before any temp file is created). recover does
nothing without --apply (dry-run is the default); with --apply it writes only
the documented state spine fields, attempts/ isolation, lock file, handoff
file, watchbeat marker, explicit-path local commits and --out.
""" % (WATCHER_EXIT_CODES,)


def now_epoch():
    return int(datetime.now(timezone.utc).timestamp())


def now_iso_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def emit_json(obj):
    sys.stdout.write(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def fail_usage(message):
    sys.stderr.write("error: %s\n" % message)
    sys.exit(EXIT_USAGE)


def signal_obj(status, value_state, path=None, **fields):
    obj = {"status": status, "value_state": value_state, "path": path}
    obj.update(fields)
    return obj


def to_int(value):
    if value is None:
        return None
    text = str(value).strip()
    if re.match(r"^-?\d+$", text):
        return int(text)
    return None


def is_digits(value):
    return value is not None and str(value).strip().isdigit()


def mtime_ns_of(path):
    try:
        return path.stat().st_mtime_ns
    except OSError:
        return None


def read_text_if_present(path):
    if path is None:
        return None
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return None


def last_nonempty_line(text):
    lines = [ln for ln in (text or "").splitlines() if ln.strip()]
    return lines[-1] if lines else None


def parse_space_envelope(text):
    """Parse a space-separated `key=value` envelope (first occurrence wins —
    R-03 mirrors watch-target.sh, which reads the first `exit=`/`pid=` line)."""
    tokens = {}
    for raw in (text or "").split():
        if "=" not in raw:
            continue
        key, _, value = raw.partition("=")
        if not key:
            continue
        tokens.setdefault(key, value)
    return tokens


def normalize_spine_state(value):
    if not value:
        return None
    return str(value).strip().lower().replace("_", "-")


# ---------------------------------------------------------------------------
# Liveness (mirrors watch-target.sh is_alive: kill -0, zombie check, start
# token comparison). The start token is only compared when the recorded and
# the platform token are the same kind of value: on macOS the watcher obtains
# a formatted `ps -p <pid> -o lstart=` string, so a numeric runner token is
# NOT comparable there — the engine reports identity=unknown instead of
# inventing a pid reuse (no guess; C-41 needs a comparable token to fire).
# ---------------------------------------------------------------------------

def process_start_token(pid):
    if pid is None or pid <= 0:
        return None
    stat_path = Path("/proc/%s/stat" % pid)
    try:
        if stat_path.is_file():
            fields = stat_path.read_text(encoding="utf-8",
                                         errors="replace").split()
            if len(fields) > 21:
                return fields[21]
    except OSError:
        pass
    try:
        proc = subprocess.run(
            ["ps", "-p", str(pid), "-o", "lstart="],
            capture_output=True, text=True, timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    token = " ".join((proc.stdout or "").split())
    return token or None


def process_stat_state(pid):
    stat_path = Path("/proc/%s/stat" % pid)
    try:
        if stat_path.is_file():
            fields = stat_path.read_text(encoding="utf-8",
                                         errors="replace").split()
            if len(fields) > 2:
                return fields[2]
    except OSError:
        pass
    try:
        proc = subprocess.run(
            ["ps", "-p", str(pid), "-o", "stat="],
            capture_output=True, text=True, timeout=5,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    first = (proc.stdout or "").split()
    return first[0] if first else None


def process_alive(pid):
    """True / False, or None when no pid is readable (unknown, never a guess)."""
    if pid is None or pid <= 0:
        return None
    try:
        os.kill(pid, 0)
    except PermissionError:
        return True
    except OSError:
        return False
    state = process_stat_state(pid)
    if state and state.startswith("Z"):
        return False
    return True


def compare_start_identity(pid, recorded, alive):
    """ok / mismatch / unknown — only comparable tokens yield a verdict."""
    if pid is None or alive is not True or not recorded:
        return "unknown"
    actual = process_start_token(pid)
    if not actual:
        return "unknown"
    if str(recorded) == str(actual):
        return "ok"
    if is_digits(recorded) and is_digits(actual):
        return "mismatch"
    return "unknown"


# ---------------------------------------------------------------------------
# Path resolution (C-4 / R-02) and Registry projection (C-24)
# ---------------------------------------------------------------------------

def resolve_registry_dir():
    override = os.environ.get("SPECIFY_LINE_REGISTRY_DIR")
    if override:
        return Path(override).expanduser()
    xdg = os.environ.get("XDG_STATE_HOME")
    base = Path(xdg).expanduser() if xdg else Path.home() / ".local" / "state"
    return base / "spec-kit" / "lines"


def read_registry(path):
    """Return (RegistryView, raw entry). An unreadable entry is `missing`, not
    fatal (C-5); the raw dict is kept only for path fallbacks and meta paths."""
    raw = None
    if path is not None and path.is_file():
        try:
            loaded = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            loaded = None
        if isinstance(loaded, dict):
            raw = loaded
    view = {
        "status": "present" if raw is not None else "missing",
        "path": str(path) if path is not None else None,
        "state": raw.get("state") if raw else None,
        "stage": raw.get("stage") if raw else None,
        "run_id": raw.get("run_id") if raw else None,
        "spine_path": raw.get("spine_path") if raw else None,
    }
    return view, raw


def resolve_runtime_dir():
    """R-02 `state_dir` fallbacks 3-4: `$SPECIFY_LINE_RUNTIME_DIR` -> `$HOME`.

    Mirrors `line-registry.py` `resolve_runtime_dir` (the on-disk convention
    owner R-02 cites), so the engine looks where the runner writes. Nothing is
    invented: when neither variable is set the item stays `None` (null
    semantics) — `$HOME` unset is not replaced by a pwd-derived guess."""
    override = os.environ.get("SPECIFY_LINE_RUNTIME_DIR")
    if override:
        return Path(override).expanduser()
    home = os.environ.get("HOME")
    if home:
        return Path(home).expanduser()
    return None


def resolve_paths(args):
    """R-02 per-item priority (C-4 delegates the item order to R-02).

    `state_dir`: explicit --state-dir -> Registry `status_path` parent ->
    `$SPECIFY_LINE_RUNTIME_DIR` -> `$HOME`. `spine`: explicit -> Registry
    `spine_path` -> null. `spec_dir` / `repo`: explicit only -> null. A value
    that the chain cannot produce stays null; nothing is guessed."""
    registry_dir = resolve_registry_dir()
    registry_path = registry_dir / ("%s.json" % args.line_id)
    registry, raw = read_registry(registry_path)

    state_dir = Path(args.state_dir).expanduser() if args.state_dir else None
    if state_dir is None and isinstance(raw, dict):
        status_path = raw.get("status_path")
        if isinstance(status_path, str) and status_path:
            state_dir = Path(status_path).expanduser().parent
    if state_dir is None:
        state_dir = resolve_runtime_dir()

    spine = Path(args.spine).expanduser() if args.spine else None
    if spine is None and isinstance(raw, dict):
        spine_path = raw.get("spine_path")
        if isinstance(spine_path, str) and spine_path:
            spine = Path(spine_path).expanduser()

    # spec_dir and repo have no reliable default (R-02: never guessed from the
    # spine, the cwd or the Registry).
    spec_dir = Path(args.spec_dir).expanduser() if args.spec_dir else None
    repo = Path(args.repo).expanduser() if args.repo else None

    return {
        "state_dir": state_dir,
        "spec_dir": spec_dir,
        "repo": repo,
        "spine": spine,
        "probe": None,  # probe mode never resolves local paths (C-13)
        "registry_dir": registry_dir,
        "registry_path": registry_path,
    }, registry, raw


# ---------------------------------------------------------------------------
# State spine (C-23 / data-model §3.2): v1 machine fence or legacy state[:=]
# ---------------------------------------------------------------------------

FENCE_BEGIN = "<!-- loop-state:begin -->"
FENCE_END = "<!-- loop-state:end -->"
SPINE_KEY_PREFIX = "spine_"


def empty_spine_fields():
    return {key: None for key in SPINE_FIELDS}


def fence_body(text):
    start = text.find(FENCE_BEGIN)
    if start < 0:
        return None
    start += len(FENCE_BEGIN)
    end = text.find(FENCE_END, start)
    body = text[start:end] if end >= 0 else text[start:]
    return body


def parse_spine_pairs(body):
    pairs = {}
    for line in (body or "").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*[:=]\s*(.*)$", stripped)
        if not match:
            continue
        key, value = match.group(1), match.group(2).strip()
        if value.startswith("`") and value.endswith("`") and len(value) > 1:
            value = value[1:-1]
        pairs.setdefault(key, value)
    return pairs


def coerce_spine_value(key, value):
    if value is None or value == "":
        return None
    if key in INT_SPINE_FIELDS:
        return to_int(value)
    return value


def spine_violation(code, field, detail):
    return {"code": code, "field": field, "detail": detail}


def parse_machine_segment_strict(text):
    """Independent strict parser for the fenced machine segment (C-03/C-04).

    Returns {"fence": "ok"|"missing"|"malformed", "violations": [...],
    "entries": [{"key": ..., "value": ...}]}. The lenient snapshot reader is
    a separate path; this parser never guesses a missing fence."""
    text = text or ""
    violations = []
    begins = text.count(FENCE_BEGIN)
    ends = text.count(FENCE_END)
    if begins != 1 or ends != 1:
        violations.append(spine_violation(
            "machine-segment-missing", "spine_schema",
            "exactly one loop-state fence pair must be present"))
        return {"fence": "missing", "violations": violations, "entries": []}
    begin_at = text.find(FENCE_BEGIN)
    end_at = text.find(FENCE_END)
    if end_at < begin_at:
        violations.append(spine_violation(
            "malformed-fence", "spine_schema",
            "the loop-state end marker precedes the begin marker"))
        return {"fence": "malformed", "violations": violations, "entries": []}
    body = text[begin_at + len(FENCE_BEGIN):end_at]
    entries = []
    seen = set()
    duplicate_reported = set()
    for raw in body.splitlines():
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*)$", stripped)
        if not match:
            violations.append(spine_violation(
                "malformed-line", None, "expected `key: value`"))
            continue
        key, value = match.group(1), match.group(2).strip()
        if key in seen:
            if key not in duplicate_reported:
                duplicate_reported.add(key)
                violations.append(spine_violation(
                    "duplicate-key", key, "duplicate machine-segment key"))
            continue
        seen.add(key)
        if key == "state":
            violations.append(spine_violation(
                "bare-state-key", key,
                "use spine_state inside the machine segment"))
            continue
        if not key.startswith(SPINE_KEY_PREFIX):
            violations.append(spine_violation(
                "non-spine-key", key,
                "machine-segment keys must start with spine_"))
            continue
        if value == "":
            violations.append(spine_violation(
                "empty-value", key,
                "machine-segment value must not be empty"))
            continue
        entries.append({"key": key, "value": value})
    return {"fence": "ok", "violations": violations, "entries": entries}


def read_spine(paths):
    path = paths["spine"]
    text = read_text_if_present(path)
    fields = empty_spine_fields()
    if text is None:
        return {
            "path": str(path) if path else None,
            "status": "missing",
            "schema": "missing",
            "state": None,
            "state_value_state": "na",
            "consistent": None,
            "fields": fields,
            "missing_fields": list(REQUIRED_SPINE_FIELDS),
        }
    body = fence_body(text)
    schema = "v1" if body is not None else "legacy"
    pairs = parse_spine_pairs(body if body is not None else text)
    # C-16 read adapter: strip the `spine_` prefix into the snapshot field set;
    # the unprefixed legacy spelling stays a fallback; the prefix wins on a
    # same-name collision.
    normalized = {}
    for key, value in pairs.items():
        if key in fields:
            normalized[key] = value
    for key, value in pairs.items():
        if key.startswith(SPINE_KEY_PREFIX):
            stripped = key[len(SPINE_KEY_PREFIX):]
            if stripped in fields:
                normalized[stripped] = value
    for key, value in normalized.items():
        fields[key] = coerce_spine_value(key, value)
    raw_state = pairs.get("spine_state") if schema == "v1" else pairs.get("state")
    state = raw_state.strip() if isinstance(raw_state, str) else None
    state = state or None
    return {
        "path": str(path),
        "status": "present",
        "schema": schema,
        "state": state,
        "state_value_state": "known" if state else "unknown",
        "consistent": None,
        "fields": fields,
        "missing_fields": [key for key in REQUIRED_SPINE_FIELDS
                           if fields.get(key) is None],
    }


def spine_field(spine, key):
    return spine.get("fields", {}).get(key)


def _normalized_spine_updates(updates):
    normalized = {}
    for key, value in (updates or {}).items():
        name = key if key.startswith(SPINE_KEY_PREFIX) else SPINE_KEY_PREFIX + key
        normalized[name] = str(value)
    return normalized


def spine_update_text(text, updates, remove_keys=()):
    """Apply `updates` inside the fenced machine segment, keeping all prose
    outside the fence byte for byte (C-38/FR-013).

    Missing fence: append a fenced segment carrying `spine_schema: v1`.
    Existing fence: update keys in place, append new keys, preserve unknown
    `spine_*` keys, insert `spine_schema: v1` when absent. Setting
    `spine_state` to `retrying`/`stalled` drops a conflicting
    `spine_last_verdict: DONE` line."""
    text = text or ""
    normalized = _normalized_spine_updates(updates)
    removals = set()
    for key in remove_keys or ():
        removals.add(key if key.startswith(SPINE_KEY_PREFIX)
                     else SPINE_KEY_PREFIX + key)
    new_state = normalized.get("spine_state")
    conflict_done = new_state in ("retrying", "stalled")
    begins = text.count(FENCE_BEGIN)
    ends = text.count(FENCE_END)
    if begins == 1 and ends == 1:
        begin_at = text.find(FENCE_BEGIN)
        end_at = text.find(FENCE_END)
        if begin_at < end_at:
            body = text[begin_at + len(FENCE_BEGIN):end_at]
            output = []
            seen = set()
            for line in body.strip("\n").splitlines():
                match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*)$",
                                 line.strip())
                if match:
                    key, value = match.group(1), match.group(2).strip()
                    seen.add(key)
                    if key in removals:
                        continue
                    if key in normalized:
                        output.append("%s: %s" % (key, normalized[key]))
                        continue
                    if (conflict_done and key == "spine_last_verdict"
                            and value == "DONE"
                            and "spine_last_verdict" not in normalized):
                        continue
                output.append(line)
            if "spine_schema" not in seen and "spine_schema" not in normalized:
                output.insert(0, "spine_schema: v1")
                seen.add("spine_schema")
            for key, value in normalized.items():
                if key not in seen:
                    output.append("%s: %s" % (key, value))
            return (text[:begin_at + len(FENCE_BEGIN)] + "\n"
                    + "\n".join(output) + "\n" + FENCE_END
                    + text[end_at + len(FENCE_END):])
    block = [FENCE_BEGIN, "spine_schema: v1"]
    for key, value in normalized.items():
        if key == "spine_schema":
            block[1] = "spine_schema: %s" % value
            continue
        block.append("%s: %s" % (key, value))
    block.append(FENCE_END)
    separator = ""
    if text:
        separator = "\n" if text.endswith("\n") else "\n\n"
    return text + separator + "\n".join(block) + "\n"


def write_spine_fields(spine_path, updates, remove_keys=()):
    path = Path(spine_path)
    text = read_text_if_present(path)
    if text is None:
        text = ""
    new_text = spine_update_text(text, updates, remove_keys)
    atomic_write(path, new_text)
    return new_text


# ---------------------------------------------------------------------------
# check-spine validation core (contracts/check-spine.contract.md C-03..C-10)
# ---------------------------------------------------------------------------

def validate_spine_text(text):
    """Strict semantic validation of a state spine (C-03..C-09).

    Returns (fields, violations): `fields` maps prefix-stripped `spine_*` keys
    to their values (unknown keys preserved), `violations` is ordered by the
    C-03 -> C-09 rule sequence."""
    parsed = parse_machine_segment_strict(text)
    violations = list(parsed["violations"])
    fields = {}
    for entry in parsed["entries"]:
        key = entry["key"]
        if key.startswith(SPINE_KEY_PREFIX):
            fields[key[len(SPINE_KEY_PREFIX):]] = entry["value"]
    if parsed["fence"] != "ok":
        return fields, violations

    # C-05: schema / state / stage.
    if fields.get("schema") != "v1":
        violations.append(spine_violation(
            "schema-unsupported", "spine_schema",
            "spine_schema must be v1"))
    if "state" not in fields:
        violations.append(spine_violation(
            "state-missing", "spine_state", "spine_state is required"))
    elif fields["state"] not in SPINE_STATE_VALUES:
        violations.append(spine_violation(
            "invalid-state", "spine_state",
            "spine_state must be one of %s" % ", ".join(SPINE_STATE_VALUES)))
    if "stage" in fields and fields["stage"] not in STAGE_ARTIFACTS:
        violations.append(spine_violation(
            "invalid-stage", "spine_stage",
            "spine_stage must be one of the eight known stages"))

    # C-06: field types and value domains.
    if "attempt" in fields:
        raw_attempt = fields["attempt"]
        if not re.match(r"^-?\d+$", raw_attempt):
            violations.append(spine_violation(
                "invalid-integer", "spine_attempt",
                "spine_attempt must be an integer"))
        elif int(raw_attempt) < 0:
            violations.append(spine_violation(
                "negative-attempt", "spine_attempt",
                "spine_attempt must be non-negative"))
    for epoch_key in ("stage_started_at", "stage_deadline_epoch"):
        if epoch_key in fields:
            raw_epoch = fields[epoch_key]
            if not re.match(r"^\d+$", raw_epoch) or int(raw_epoch) <= 0:
                violations.append(spine_violation(
                    "invalid-epoch", "spine_" + epoch_key,
                    "spine_%s must be a positive integer epoch" % epoch_key))
    if "last_verdict" in fields \
            and fields["last_verdict"] not in WATCHER_VERDICT_SET:
        violations.append(spine_violation(
            "invalid-verdict", "spine_last_verdict",
            "spine_last_verdict must be one of the watcher verdicts"))
    if "evidence" in fields:
        items = [item.strip() for item in fields["evidence"].split(",")]
        if not items or any(not item for item in items):
            violations.append(spine_violation(
                "invalid-evidence", "spine_evidence",
                "spine_evidence must be a comma-separated list of at least "
                "one non-empty pointer"))

    # C-07: per-state required fields.
    state = fields.get("state")

    def require(field):
        if field not in fields:
            violations.append(spine_violation(
                "missing-required-field", "spine_" + field,
                "spine_%s is required for spine_state=%s" % (field, state)))

    if state == "running":
        for field in ("pid_path", "status_path", "log_path", "heartbeat_path",
                      "stage_deadline_epoch"):
            require(field)
    elif state == "retrying":
        require("retry_reason")
        if "attempt" not in fields:
            require("attempt")
        elif re.match(r"^-?\d+$", fields["attempt"]) \
                and int(fields["attempt"]) <= 0:
            violations.append(spine_violation(
                "invalid-attempt", "spine_attempt",
                "spine_attempt must be positive when spine_state=retrying"))
    elif state == "stalled":
        require("stall_reason")
        if "evidence" not in fields:
            require("evidence")
    elif state == "reentry-required":
        for field in ("stage", "attempt", "last_verdict", "evidence"):
            require(field)
    elif state == "done":
        for field in ("stage", "attempt", "last_verdict"):
            require(field)

    # C-08: salvage consistency.
    salvage = fields.get("salvage")
    has_salvage_evidence = "salvage_evidence" in fields
    has_salvage_at = "salvage_at" in fields
    if salvage == "accepted":
        if not has_salvage_evidence or not has_salvage_at:
            violations.append(spine_violation(
                "incomplete-salvage", "spine_salvage",
                "spine_salvage=accepted requires spine_salvage_evidence and "
                "spine_salvage_at"))
    elif has_salvage_evidence or has_salvage_at:
        violations.append(spine_violation(
            "unexpected-salvage-fields", "spine_salvage",
            "salvage evidence/at must be absent unless spine_salvage=accepted"))

    # C-09: verdict/state consistency.
    verdict = fields.get("last_verdict")
    conflict = False
    if state == "done":
        conflict = verdict is not None and verdict != "DONE"
    elif state in ("retrying", "stalled"):
        conflict = verdict == "DONE"
    elif state == "running":
        conflict = verdict is not None and verdict != "RUNNING"
    if conflict:
        violations.append(spine_violation(
            "verdict-state-conflict", "spine_last_verdict",
            "spine_last_verdict=%s conflicts with spine_state=%s"
            % (verdict, state)))
    return fields, violations


def git_run(repo, args):
    try:
        return subprocess.run(
            ["git", "-C", str(repo)] + list(args),
            capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None


def identity_violations(fields, repo):
    """C-10: branch / base-commit identity checks; only with a readable repo."""
    violations = []
    if repo is None:
        return violations
    repo_path = Path(repo)
    if not repo_path.is_dir() or not os.access(str(repo_path), os.R_OK | os.X_OK):
        return violations
    if "branch" in fields:
        proc = git_run(repo_path, ["rev-parse", "--abbrev-ref", "HEAD"])
        actual = proc.stdout.strip() if proc is not None and proc.returncode == 0 else ""
        if not actual or actual != fields["branch"]:
            violations.append(spine_violation(
                "branch-mismatch", "spine_branch",
                "recorded branch %r does not match checked-out branch %r"
                % (fields["branch"], actual)))
    if "stage_base_commit" in fields:
        ref = fields["stage_base_commit"]
        resolved = git_run(repo_path, ["rev-parse", "--verify", "--quiet",
                                       "%s^{commit}" % ref])
        if resolved is None or resolved.returncode != 0 \
                or not resolved.stdout.strip():
            violations.append(spine_violation(
                "base-commit-mismatch", "spine_stage_base_commit",
                "spine_stage_base_commit %r is not a resolvable commit" % ref))
        else:
            ancestor = git_run(repo_path, ["merge-base", "--is-ancestor",
                                           ref, "HEAD"])
            if ancestor is None or ancestor.returncode != 0:
                violations.append(spine_violation(
                    "base-commit-mismatch", "spine_stage_base_commit",
                    "spine_stage_base_commit %r is not an ancestor of HEAD"
                    % ref))
    return violations


# ---------------------------------------------------------------------------
# Thresholds (C-16): explicit args -> watch-target.sh --help Defaults -> unknown
# ---------------------------------------------------------------------------

def watcher_defaults_from_help(watch_script):
    if watch_script is None or not Path(watch_script).is_file():
        return {}
    try:
        proc = subprocess.run(
            ["bash", str(watch_script), "--help"],
            capture_output=True, text=True, timeout=15,
        )
    except (OSError, subprocess.SubprocessError):
        return {}
    text = proc.stdout or ""
    defaults = {}
    for key in ("window", "interval", "start-grace", "deadline-grace",
                "heartbeat-max-age"):
        m = re.search(r"%s=(\d+)s" % re.escape(key), text)
        if m:
            defaults[key] = int(m.group(1))
    return defaults


def resolve_thresholds(args, watch_script, spine=None):
    # C-16: explicit -> `watch-target.sh --help` -> unknown. The help probe is
    # skipped when every threshold was given explicitly: it would be a pointless
    # invocation of the watcher script (observable side effect).
    explicit_any = any(
        v is not None for v in
        (args.start_grace, args.deadline_grace, args.heartbeat_max_age)
    )
    explicit_all = all(
        v is not None for v in
        (args.start_grace, args.deadline_grace, args.heartbeat_max_age)
    )
    defaults = {} if explicit_all else watcher_defaults_from_help(watch_script)
    source = "explicit" if explicit_any else (
        "watch-target-help" if defaults else "unknown"
    )
    value_state = "known" if (explicit_any or defaults) else "unknown"
    spine_retry = spine_field(spine, "retry_limit") if isinstance(spine, dict) else None
    if not isinstance(spine_retry, int):
        spine_retry = None
    return {
        "source": source,
        "value_state": value_state,
        "start_grace": args.start_grace if args.start_grace is not None
        else defaults.get("start-grace"),
        "deadline_grace": args.deadline_grace if args.deadline_grace is not None
        else defaults.get("deadline-grace"),
        "heartbeat_max_age": args.heartbeat_max_age
        if args.heartbeat_max_age is not None
        else defaults.get("heartbeat-max-age"),
        # C-16/C-57 additive field: watcher --help Defaults is the single source.
        "window": defaults.get("window"),
        "retry_limit": args.retry_limit if args.retry_limit is not None
        else (spine_retry if spine_retry is not None else RETRY_LIMIT_DEFAULT),
    }


# ---------------------------------------------------------------------------
# Evidence readers (T010): four-piece space envelopes + watchbeat marker.
# Evidence sources degrade to missing / unknown; they never raise and never
# turn the evaluation into exit 2 (C-6).
# ---------------------------------------------------------------------------

def sentinel_literal(stage):
    """The completion sentinel for `stage`, rendered from the `driver-completion-sentinels` fact.

    The template and the stage-name transform are the declaration's (`pattern` / `transform`), so the
    literal exists once in the repository. The fallback below is `FR-012`'s compatibility path, taken
    only when the declaration cannot be read at all — and that read has already been labelled on
    stderr by :func:`declared_mapping`, so it is a degraded reading, never a silent second definition.
    """
    if not stage:
        return None
    name = str(stage)
    if SENTINEL_TRANSFORM == "uppercase":
        name = name.upper()
    if SENTINEL_PATTERN:
        return SENTINEL_PATTERN.replace("{stage}", name)
    return "%s-DONE" % name.upper()


def four_piece_paths(state_dir, line_id, stage):
    if state_dir is None or stage is None:
        return {}
    return {
        "pid": state_dir / ("pid-%s-%s" % (line_id, stage)),
        "status": state_dir / ("status-%s-%s" % (line_id, stage)),
        "log": state_dir / ("log-%s-%s.log" % (line_id, stage)),
        "heartbeat": state_dir / ("heartbeat-%s-%s.log" % (line_id, stage)),
        "watchbeat": state_dir / ("watchbeat-%s-%s" % (line_id, stage)),
    }


PID_FIELDS = {"pid": None, "start": None, "at": None, "alive": None,
              "identity": None, "attribution": None}
STATUS_FIELDS = {"exit_code": None, "at": None, "sentinel": None,
                 "run_id": None, "stage": None, "event": None,
                 "legacy": None, "attribution": None}
LOG_FIELDS = {"last_line": None, "sentinel_present": False, "sentinel": None,
              "anomaly": False}
HEARTBEAT_FIELDS = {"at": None, "mtime_ns": None, "fresh": None,
                    "attribution": None}
WATCHBEAT_FIELDS = {"run_id": None, "stage": None, "window": None, "at": None,
                    "event": None, "fresh": None}


def clone_fields(defaults):
    return dict(defaults)


def missing_signal(defaults, path=None):
    obj = signal_obj("missing", "na", path=str(path) if path is not None else None)
    obj.update(clone_fields(defaults))
    return obj


def na_signal(defaults):
    obj = signal_obj("na", "na", path=None)
    obj.update(clone_fields(defaults))
    return obj


def classify_attribution(tokens, current_run):
    """own / legacy / stale-run / unattributed (data-model §4.2). A current
    envelope carrying line=/stage= but no run= is `legacy`, never `own`."""
    run = tokens.get("run")
    has_line = "line" in tokens
    if run is not None and current_run is not None:
        return "own" if run == current_run else "stale-run"
    if run is not None or has_line:
        return "legacy"
    return "unattributed"


def read_pid_signal(file_path, current_run, now, thresholds):
    if file_path is None or not file_path.is_file():
        return missing_signal(PID_FIELDS, file_path), {}
    tokens = parse_space_envelope(read_text_if_present(file_path) or "")
    pid = to_int(tokens.get("pid"))
    start = tokens.get("start")
    alive = process_alive(pid) if pid is not None else None
    identity = compare_start_identity(pid, start, alive)
    obj = signal_obj("present", "known" if pid is not None else "unknown",
                     path=str(file_path))
    obj.update({
        "pid": pid,
        "start": start,
        "at": to_int(tokens.get("at")),
        "alive": alive,
        "identity": identity,
        "attribution": classify_attribution(tokens, current_run),
    })
    meta = {
        "status": "present",
        "path": str(file_path),
        "run": tokens.get("run"),
        "has_line": "line" in tokens,
        "at": obj["at"],
        "mtime_ns": mtime_ns_of(file_path),
    }
    return obj, meta


def read_status_signal(file_path, current_run, now, thresholds):
    if file_path is None or not file_path.is_file():
        return missing_signal(STATUS_FIELDS, file_path), {}
    text = read_text_if_present(file_path) or ""
    tokens = parse_space_envelope(text)
    exit_line = None
    for line in text.splitlines():
        if line.startswith("exit="):
            exit_line = line
            break
    exit_code = None
    if exit_line is not None:
        exit_code = to_int(parse_space_envelope(exit_line).get("exit"))
    sentinel = tokens.get("sentinel")
    obj = signal_obj("present", "known" if exit_code is not None else "unknown",
                     path=str(file_path))
    obj.update({
        "exit_code": exit_code,
        "at": to_int(tokens.get("at")),
        "sentinel": to_int(sentinel) if is_digits(sentinel) else None,
        "run_id": tokens.get("run"),
        "stage": tokens.get("stage"),
        "event": tokens.get("event"),
        "legacy": tokens.get("run") is None and "line" not in tokens,
        "attribution": classify_attribution(tokens, current_run),
    })
    meta = {
        "status": "present",
        "path": str(file_path),
        "run": tokens.get("run"),
        "has_line": "line" in tokens,
        "at": obj["at"],
        "mtime_ns": mtime_ns_of(file_path),
    }
    return obj, meta


def read_log_signal(file_path, stage):
    if file_path is None or not file_path.is_file():
        return missing_signal(LOG_FIELDS, file_path), {}
    text = read_text_if_present(file_path) or ""
    last = last_nonempty_line(text)
    sentinel = sentinel_literal(stage)
    obj = signal_obj("present", "known", path=str(file_path))
    obj.update({
        "last_line": last,
        "sentinel_present": bool(sentinel is not None and last is not None
                                 and last.strip() == sentinel),
        "sentinel": sentinel,
        "anomaly": bool(last is not None and last.lstrip().startswith("ANOMALY:")),
    })
    return obj, {"status": "present", "path": str(file_path)}


def read_heartbeat_signal(file_path, current_run, now, thresholds):
    if file_path is None or not file_path.is_file():
        return missing_signal(HEARTBEAT_FIELDS, file_path), {}
    tokens = parse_space_envelope(read_text_if_present(file_path) or "")
    mtime_ns = mtime_ns_of(file_path)
    max_age = thresholds.get("heartbeat_max_age")
    fresh = None
    if max_age is not None and mtime_ns is not None:
        fresh = (now * 10 ** 9 - mtime_ns) <= max_age * 10 ** 9
    obj = signal_obj("present", "known" if mtime_ns is not None else "unknown",
                     path=str(file_path))
    obj.update({
        "at": to_int(tokens.get("at")),
        "mtime_ns": mtime_ns,
        "fresh": fresh,
        "attribution": classify_attribution(tokens, current_run),
    })
    meta = {
        "status": "present",
        "path": str(file_path),
        "run": tokens.get("run"),
        "has_line": "line" in tokens,
        "at": obj["at"],
        "mtime_ns": mtime_ns,
    }
    return obj, meta


def read_watchbeat_signal(file_path, current_run, now, thresholds):
    if file_path is None or not file_path.is_file():
        return missing_signal(WATCHBEAT_FIELDS, file_path), {}
    tokens = parse_space_envelope(read_text_if_present(file_path) or "")
    at = to_int(tokens.get("at"))
    window = to_int(tokens.get("window"))
    grace = thresholds.get("deadline_grace")
    fresh = None
    if at is not None and window is not None and grace is not None:
        fresh = (now - at) <= (window + grace)
    obj = signal_obj("present", "known" if at is not None else "unknown",
                     path=str(file_path))
    obj.update({
        "run_id": tokens.get("run"),
        "stage": tokens.get("stage"),
        "window": window,
        "at": at,
        "event": tokens.get("event"),
        "fresh": fresh,
    })
    meta = {
        "status": "present",
        "path": str(file_path),
        "run": tokens.get("run"),
        "has_line": "line" in tokens,
        "at": at,
        "mtime_ns": mtime_ns_of(file_path),
    }
    return obj, meta


def hook_signal():
    return signal_obj("na", "na", path=None, observed_at=None)


def collect_signals(fp, spine, stage, thresholds, dispatched, now):
    """Read all evidence signals once. When the line was never dispatched the
    whole evidence block is `na` (C-35) — no reader is invoked."""
    if not dispatched:
        return {
            "pid": na_signal(PID_FIELDS),
            "status": na_signal(STATUS_FIELDS),
            "log": na_signal(LOG_FIELDS),
            "heartbeat": na_signal(HEARTBEAT_FIELDS),
            "watchbeat": na_signal(WATCHBEAT_FIELDS),
            "hook": hook_signal(),
        }, {}
    current_run = spine_field(spine, "run_id")
    signals = {}
    metas = {}
    readers = {
        "pid": lambda p: read_pid_signal(p, current_run, now, thresholds),
        "status": lambda p: read_status_signal(p, current_run, now, thresholds),
        "log": lambda p: read_log_signal(p, stage),
        "heartbeat": lambda p: read_heartbeat_signal(
            p, current_run, now, thresholds),
        "watchbeat": lambda p: read_watchbeat_signal(
            p, current_run, now, thresholds),
    }
    for name, reader in readers.items():
        obj, meta = reader(fp.get(name))
        signals[name] = obj
        if meta:
            metas[name] = meta
    signals["hook"] = hook_signal()
    return signals, metas


def registry_meta_present(raw):
    if not isinstance(raw, dict):
        return False
    meta = raw.get("meta_paths")
    if not isinstance(meta, dict):
        return False
    for value in meta.values():
        if isinstance(value, str) and value and Path(value).is_file():
            return True
    return False


def first_meta_path(raw):
    if not isinstance(raw, dict):
        return None
    meta = raw.get("meta_paths")
    if not isinstance(meta, dict):
        return None
    for value in meta.values():
        if isinstance(value, str) and value and Path(value).is_file():
            return value
    return None


def detect_stale_signals(metas, spine, raw_registry, signals):
    """C-43: run mismatch / mtime before stage start / legacy envelope. The
    current attempt is known from the spine or Registry, or corroborated by at
    least two four-piece envelopes; a lone run= claim cannot establish
    attribution and is stale (doubtful-strict). The watchbeat marker is a
    driver marker, not an attempt envelope: its run= is judged only against a
    known attempt, and its freshness is owned by its own window= (C-40)."""
    current_run = spine_field(spine, "run_id")
    if current_run is None and isinstance(raw_registry, dict):
        current_run = raw_registry.get("run_id")
    started_at = spine_field(spine, "stage_started_at")
    has_meta = registry_meta_present(raw_registry)

    run_counts = {}
    for name in ("pid", "status", "heartbeat"):
        meta = metas.get(name)
        if not meta:
            continue
        run = meta.get("run")
        if run is not None:
            run_counts[run] = run_counts.get(run, 0) + 1

    stale = []
    for name in SIGNAL_ORDER:
        meta = metas.get(name)
        if not meta or meta.get("status") != "present":
            continue
        run = meta.get("run")
        reason = None
        if run is not None:
            if current_run is not None:
                reason = "run-mismatch" if run != current_run else None
            elif name != "watchbeat" and run_counts.get(run, 0) < 2:
                reason = "run-mismatch"
        if reason is None and meta.get("mtime_ns") is not None \
                and started_at is not None:
            if meta["mtime_ns"] < started_at * 10 ** 9:
                reason = "before-stage-start"
        if reason is None and run is None and not meta.get("has_line") \
                and not has_meta:
            reason = "legacy-stale"
        if reason is not None:
            stale.append({
                "signal": name,
                "path": meta.get("path"),
                "reason": reason,
                "run_id": run,
                "at": meta.get("at"),
                "mtime_ns": meta.get("mtime_ns"),
            })
    return stale, current_run


# ---------------------------------------------------------------------------
# Effective (stale-excluded) view of the evidence
# ---------------------------------------------------------------------------

def ev_present(signals, stale_names, name):
    return name not in stale_names and signals.get(name, {}).get("status") == "present"


def ev_value(signals, stale_names, name, key):
    if not ev_present(signals, stale_names, name):
        return None
    return signals[name].get(key)


def build_view(signals, stale_names, spine, thresholds, now):
    started_at = spine_field(spine, "stage_started_at")
    deadline = spine_field(spine, "stage_deadline_epoch")
    grace = thresholds.get("deadline_grace")
    start_grace = thresholds.get("start_grace")
    spine_state = normalize_spine_state(spine.get("state"))

    pid_present = ev_present(signals, stale_names, "pid")
    pid_alive = ev_value(signals, stale_names, "pid", "alive")
    pid_identity = ev_value(signals, stale_names, "pid", "identity")
    exit_code = ev_value(signals, stale_names, "status", "exit_code")
    heartbeat_fresh = ev_value(signals, stale_names, "heartbeat", "fresh")
    last_line = ev_value(signals, stale_names, "log", "last_line")
    anomaly_last = ev_value(signals, stale_names, "log", "anomaly")
    sentinel_present = bool(
        ev_value(signals, stale_names, "log", "sentinel_present"))
    watchbeat_present = ev_present(signals, stale_names, "watchbeat")
    watchbeat_fresh = ev_value(signals, stale_names, "watchbeat", "fresh")

    deadline_overrun = bool(
        deadline is not None and grace is not None and now >= deadline + grace)
    start_grace_passed = bool(
        started_at is not None and start_grace is not None
        and now >= started_at + start_grace)
    pid_dead = bool(pid_present and (pid_alive is False
                                     or pid_identity == "mismatch"))
    exit_record = exit_code is not None

    return {
        "now": now,
        "started_at": started_at,
        "deadline_overrun": deadline_overrun,
        "start_grace_passed": start_grace_passed,
        "spine_state": spine_state,
        "pid_present": pid_present,
        "pid_alive": pid_alive,
        "pid_identity": pid_identity,
        "pid_dead": pid_dead,
        "exit_code": exit_code,
        "exit_record": exit_record,
        "sentinel_present": sentinel_present,
        "last_line": last_line,
        "anomaly_last": bool(anomaly_last),
        "heartbeat_fresh": heartbeat_fresh,
        "watchbeat_present": watchbeat_present,
        "watchbeat_fresh": watchbeat_fresh,
    }


def running_and_unterminated(view):
    running = view["pid_alive"] is True or view["heartbeat_fresh"] is True
    terminal = (view["sentinel_present"] or view["exit_record"]
                or view["spine_state"] in ("stalled", "reentry-required"))
    return running, terminal


# ---------------------------------------------------------------------------
# Stage artifacts + commit evidence (T011 / C-50..C-60)
# ---------------------------------------------------------------------------

def run_git(repo, args, timeout=30):
    if repo is None:
        return None
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo)] + list(args),
            capture_output=True, text=True, timeout=timeout,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    return proc.stdout


def repo_relative(repo, target):
    try:
        return str(Path(target).resolve().relative_to(Path(repo).resolve()))
    except (ValueError, OSError):
        return None


def spec_path(spec_dir, rel, repo):
    target = Path(spec_dir) / rel
    if repo is not None:
        relative = repo_relative(repo, target)
        if relative:
            return relative
    return str(target)


def build_pathspec(stage, spec_dir, repo):
    entry = STAGE_ARTIFACTS.get(stage)
    if entry is None:
        return []
    if stage == "implement":
        # C-58/C-60: code/test paths only (docs-only commits never count).
        return list(IMPLEMENT_CODE_PATHSPEC)
    if spec_dir is None:
        return []
    rels = list(entry["artifacts"])
    for owned in entry["owned_paths"]:
        # Optional owned path: enters the commit path set only when present.
        if (Path(spec_dir) / owned).is_file():
            rels.append(owned)
    return [spec_path(spec_dir, rel, repo) for rel in rels]


def resolve_base(repo, base):
    if not base:
        return "missing"
    out = run_git(repo, ["rev-parse", "--verify", "--quiet",
                         "%s^{commit}" % base])
    return "resolved" if out is not None else "unresolved"


def parse_git_name_list(out):
    if not out:
        return set()
    return {line.strip() for line in out.splitlines() if line.strip()}


def worktree_changes(repo, base, pathspec):
    changed = set()
    out = run_git(repo, ["diff", "--name-only", base, "--"] + list(pathspec))
    changed |= parse_git_name_list(out)
    out = run_git(repo, ["ls-files", "--others", "--exclude-standard", "--"]
                  + list(pathspec))
    changed |= parse_git_name_list(out)
    return changed


def commit_context(stage, spec_dir, repo, spine, dispatched):
    entry = STAGE_ARTIFACTS.get(stage) if stage else None
    ctx = {
        "stage": stage,
        "commit_required": entry["commit_required"] if entry else None,
        "no_change_allowed": entry["no_change_allowed"] if entry else None,
        "base": None,
        "base_state": "na",
        "pathspec": [],
        "commits": [],
        "touching": None,
        "changed_committed": None,
        "changed_any": None,
        "repo_readable": False,
        "implement_complete": None,
    }
    if not dispatched or entry is None:
        return ctx
    base = spine_field(spine, "stage_base_commit")
    ctx["base"] = base
    ctx["base_state"] = resolve_base(repo, base)
    ctx["pathspec"] = build_pathspec(stage, spec_dir, repo)
    if ctx["base_state"] != "resolved" or not entry["commit_required"]:
        if entry["commit_required"] and ctx["base_state"] == "unresolved":
            # No provable commit evidence: "complete" is the no-positive-evidence
            # side (FR-051), never a HEAD guess (C-57).
            ctx["implement_complete"] = False
        return ctx
    log = run_git(repo, ["log", "--format=%H\t%s", "%s..HEAD" % base, "--"]
                  + ctx["pathspec"])
    if log is None:
        return ctx
    ctx["repo_readable"] = True
    commits = []
    for line in log.splitlines():
        sha, _, subject = line.partition("\t")
        if sha:
            commits.append({"sha": sha, "subject": subject})
    ctx["commits"] = commits
    ctx["touching"] = bool(commits)
    changed = run_git(repo, ["log", "--name-only", "--format=",
                             "%s..HEAD" % base, "--"] + ctx["pathspec"])
    ctx["changed_committed"] = parse_git_name_list(changed)
    ctx["changed_any"] = ctx["changed_committed"] | worktree_changes(
        repo, base, ctx["pathspec"])
    if entry["commit_required"]:
        ctx["implement_complete"] = bool(commits)
    return ctx


def nonempty_files(directory):
    count, total = 0, 0
    try:
        for base, _dirs, files in os.walk(str(directory)):
            for name in files:
                try:
                    size = (Path(base) / name).stat().st_size
                except OSError:
                    continue
                if size > 0:
                    count += 1
                    total += size
    except OSError:
        return 0, 0
    return count, total


def artifact_item(spec_dir, rel):
    missing = {"path": rel, "required": True, "status": "missing", "size": 0}
    if spec_dir is None:
        return dict(missing)
    target = Path(spec_dir) / rel
    if rel.endswith("/"):
        if not target.is_dir():
            return dict(missing)
        count, total = nonempty_files(target)
        if count == 0:
            return dict(missing)
        return {"path": rel, "required": True, "status": "present",
                "size": total}
    try:
        size = target.stat().st_size
    except OSError:
        return dict(missing)
    if not target.is_file() or size <= 0:
        return dict(missing)
    return {"path": rel, "required": True, "status": "present", "size": size}


def na_artifacts():
    return {
        "status": "na", "value_state": "na", "stage": None, "complete": None,
        "commit_required": None, "no_change_allowed": None, "items": [],
    }


def artifacts_block(stage, spec_dir, commit_ctx, dispatched):
    if not dispatched:
        return na_artifacts()
    entry = STAGE_ARTIFACTS.get(stage) if stage else None
    readable = spec_dir is not None and Path(spec_dir).is_dir()
    if entry is None:
        # C-56: no artifact map for an unknown stage; never substitute one.
        return {
            "status": "present" if readable else "missing",
            "value_state": "unknown" if readable else "na",
            "stage": stage, "complete": None, "commit_required": None,
            "no_change_allowed": None, "items": [],
        }
    base_state = commit_ctx.get("base_state")
    if stage == "implement":
        # C-60: completeness is code/test commit evidence; artifacts is `na`.
        complete = commit_ctx.get("implement_complete")
        return {
            "status": "na",
            "value_state": "known" if complete is not None else "unknown",
            "stage": stage,
            "complete": complete,
            "commit_required": True,
            "no_change_allowed": False,
            "items": [],
        }
    items = [artifact_item(spec_dir, rel) for rel in entry["artifacts"]]
    present_all = all(item["status"] == "present" for item in items)
    complete = present_all
    value_state = "known"
    if not entry["artifacts"]:
        # C-53: analyze has no required file artifact -> vacuous truth.
        complete = True
    elif base_state == "missing":
        # C-54: no baseline recorded -> completeness is not judgeable.
        complete = None
        value_state = "unknown"
    elif stage == "checklist":
        # C-54: pre-existing checklist files alone are not completeness.
        if base_state != "resolved" or commit_ctx.get("changed_any") is None:
            complete = None
            value_state = "unknown"
        else:
            complete = present_all and bool(commit_ctx["changed_any"])
    if not readable:
        return {
            "status": "missing",
            "value_state": "na",
            "stage": stage,
            "complete": None if base_state == "missing" else False,
            "commit_required": entry["commit_required"],
            "no_change_allowed": entry["no_change_allowed"],
            "items": items,
        }
    return {
        "status": "present",
        "value_state": value_state,
        "stage": stage,
        "complete": complete,
        "commit_required": entry["commit_required"],
        "no_change_allowed": entry["no_change_allowed"],
        "items": items,
    }


def commits_block(commit_ctx, dispatched):
    if not dispatched:
        return {"status": "na", "value_state": "na", "base": None,
                "pathspec": [], "commits": [], "touching": None}
    required = commit_ctx.get("commit_required")
    if required is None:
        return {"status": "missing", "value_state": "na", "base": None,
                "pathspec": [], "commits": [], "touching": None}
    if required is False:
        # C-57: commit_required=false -> status=na (treated as commit-ready).
        return {"status": "na", "value_state": "na",
                "base": commit_ctx.get("base"), "pathspec": [],
                "commits": [], "touching": None}
    base_state = commit_ctx.get("base_state")
    if base_state in ("missing", "unresolved"):
        # C-57: never fall back to HEAD / "the most recent commit".
        return {"status": "present", "value_state": "unknown",
                "base": commit_ctx.get("base"),
                "pathspec": commit_ctx.get("pathspec") or [],
                "commits": [], "touching": None}
    if not commit_ctx.get("repo_readable"):
        return {"status": "missing", "value_state": "na",
                "base": commit_ctx.get("base"),
                "pathspec": commit_ctx.get("pathspec") or [],
                "commits": [], "touching": None}
    return {"status": "present", "value_state": "known",
            "base": commit_ctx.get("base"),
            "pathspec": commit_ctx.get("pathspec") or [],
            "commits": commit_ctx.get("commits") or [],
            "touching": commit_ctx.get("touching")}


def artifacts_ready_for_state(artifacts, stage):
    """File-level "产物齐备" used by the FR-004 derived rules. It deliberately
    recomputes presence from `items` instead of reading `complete`, because C-54
    keeps `complete=null` when the commit baseline is unknown while a DONE
    verdict still needs the file side of completeness (C1a residual risk)."""
    if artifacts.get("status") == "na" and stage != "implement":
        return None
    if stage == "implement":
        return artifacts.get("complete")
    items = artifacts.get("items") or []
    if items:
        return all(item["status"] == "present" for item in items)
    if stage in STAGE_ARTIFACTS and not STAGE_ARTIFACTS[stage]["artifacts"]:
        return True
    return None


def missing_artifacts_of(artifacts):
    return [item["path"] for item in artifacts.get("items") or []
            if item["status"] != "present"]


def uncommitted_artifacts_of(artifacts, commit_ctx):
    """C-59: only computable with a known baseline. A no_change_allowed stage
    with no change since the baseline has nothing to commit (C-46 row 2)."""
    if commit_ctx.get("base_state") != "resolved":
        return []
    if artifacts.get("status") != "present":
        return []
    changed_any = commit_ctx.get("changed_any") or set()
    committed = commit_ctx.get("changed_committed") or set()
    no_change_allowed = bool(artifacts.get("no_change_allowed"))
    if no_change_allowed and not changed_any:
        return []
    uncommitted = []
    for item in artifacts.get("items") or []:
        if item["status"] != "present":
            continue
        rel = item["path"]
        # C-59 symmetry: a directory artifact (`contracts/`) resolves against
        # its git pathspec entry, which carries no trailing slash.
        rel_key = rel.rstrip("/")
        relative = None
        pathspec = commit_ctx.get("pathspec") or []
        for candidate in pathspec:
            key = candidate.rstrip("/")
            if key == rel_key or key.endswith("/" + rel_key):
                relative = candidate
                break
        if relative is None:
            continue
        prefix = relative.rstrip("/") + "/"
        hits = {path for path in committed
                if path == relative or path.startswith(prefix)}
        if not hits:
            uncommitted.append(rel)
    return uncommitted


def false_completion_of(sentinel_present, artifacts):
    """C-31/C-42: sentinel present and at least one required artifact missing.
    `complete=null` (no baseline) is not "incomplete" and never triggers it."""
    return bool(sentinel_present and artifacts.get("complete") is False)


# ---------------------------------------------------------------------------
# Watcher delegation (T012 / C-14/C-15)
#
# Only called with an active watch target, when the line was dispatched, no
# --probe was given, and never when unattributable evidence coexists with stale
# signals. verdict / rc / reason / attribution are parsed from the WATCH line;
# an unavailable watcher is expressed as the tri-state envelope, never as a
# fabricated verdict and never as DEAD.
# ---------------------------------------------------------------------------

def no_target_verdict():
    return {
        "present": False, "status": "na", "value_state": "na",
        "verdict": None, "reason": None, "exit_code": None,
        "attribution": None, "detail": None,
    }


def unavailable_verdict(detail):
    return {
        "present": False, "status": "missing", "value_state": "na",
        "verdict": None, "reason": "unavailable", "exit_code": None,
        "attribution": None, "detail": detail,
    }


def parse_watch_line(text):
    for line in (text or "").splitlines():
        if line.startswith("WATCH "):
            fields = {}
            for token in line.split()[1:]:
                if "=" in token:
                    key, _, value = token.partition("=")
                    fields.setdefault(key, value)
            return fields
    return None


def active_watch_target(view, spine, fp):
    """C-14: pid/status record present, sentinel present, or stage_started_at
    readable."""
    for key in ("pid", "status"):
        path = fp.get(key)
        if path is not None and path.is_file():
            return True
    if view["sentinel_present"]:
        return True
    return spine_field(spine, "stage_started_at") is not None


def delegate_watcher(args, paths, spine, registry, raw_registry, fp, view,
                     signals, metas, stale, dispatched, now):
    if args.probe or not dispatched:
        return no_target_verdict()
    if not active_watch_target(view, spine, fp):
        return no_target_verdict()
    script = args.watch_script
    if not script or not Path(script).is_file():
        return unavailable_verdict("script-missing")

    current_run = spine_field(spine, "run_id")
    if current_run is None:
        current_run = registry.get("run_id")
    pins = [name for name in ("pid", "status")
            if signals.get(name, {}).get("status") == "present"
            and metas.get(name, {}).get("run") == current_run
            and current_run is not None]
    meta_path = first_meta_path(raw_registry)
    attributed = bool(current_run is not None and (meta_path or len(pins) == 2))

    if not attributed and stale:
        return unavailable_verdict("stale-evidence")

    stage = args.stage or registry.get("stage")
    cmd = ["bash", str(script), "--once",
           "--pid-file", str(fp.get("pid")),
           "--status-file", str(fp.get("status")),
           "--log", str(fp.get("log"))]
    sentinel = sentinel_literal(stage)
    if sentinel:
        cmd += ["--sentinel", sentinel]
    heartbeat = fp.get("heartbeat")
    if heartbeat is not None and heartbeat.is_file():
        cmd += ["--heartbeat", str(heartbeat)]
    deadline = spine_field(spine, "stage_deadline_epoch")
    if deadline is not None:
        cmd += ["--deadline-epoch", str(deadline)]
    if stage:
        cmd += ["--stage", stage]
    if attributed:
        cmd += ["--line-id", args.line_id, "--run-id", str(current_run)]
        registry_dir = paths.get("registry_dir")
        if registry_dir is not None and Path(registry_dir).is_dir():
            cmd += ["--registry", str(registry_dir)]
        if meta_path:
            cmd += ["--meta", meta_path]

    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=420)
    except subprocess.TimeoutExpired:
        return unavailable_verdict("timeout")
    except (OSError, subprocess.SubprocessError):
        return unavailable_verdict("invocation-failed")

    parsed = parse_watch_line(proc.stdout or "")
    if parsed is None:
        return unavailable_verdict("unparseable")
    verdict = parsed.get("verdict")
    if not verdict or verdict == "USAGE":
        return unavailable_verdict("usage")
    rc = to_int(parsed.get("rc"))
    return {
        "present": True,
        "status": "present",
        "value_state": "known",
        "verdict": verdict,
        "reason": parsed.get("reason"),
        "exit_code": rc if rc is not None else proc.returncode,
        "attribution": parsed.get("attribution"),
        "detail": None,
    }


# ---------------------------------------------------------------------------
# Dispatch evidence + not-dispatched short circuit (C-35/C-36)
# ---------------------------------------------------------------------------

def four_piece_any_exists(fp):
    for key in ("pid", "status", "log", "heartbeat", "watchbeat"):
        path = fp.get(key)
        if path is not None and path.is_file():
            return True
    return False


def has_dispatch_evidence(registry, fp, view):
    """C-36: Registry stage/attempt, any four-piece file, sentinel or commit
    evidence proves a dispatch happened; a missing spine is then a gap, never
    "not dispatched"."""
    if registry.get("stage"):
        return True
    if four_piece_any_exists(fp):
        return True
    if view.get("sentinel_present"):
        return True
    return False


def not_dispatched(probe_mode, spine, registry, fp, view):
    """C-35: every condition must hold, and a non-empty spine_state excludes it
    even when stage_started_at and the four-piece files are absent."""
    if probe_mode:
        return False
    if spine.get("state"):
        return False
    if spine_field(spine, "stage_started_at") is not None:
        return False
    if four_piece_any_exists(fp):
        return False
    if view.get("sentinel_present"):
        return False
    if has_dispatch_evidence(registry, fp, view):
        return False
    return True


# ---------------------------------------------------------------------------
# Derived loop_state (T013) — mirror of requirements.md FR-004 (the owner)
# ---------------------------------------------------------------------------

def derive_loop_state(view, watch, artifacts, not_dispatched_flag,
                      evidence_gap, remote_unreachable):
    if remote_unreachable:
        return "STALLED", "remote-unreachable", "derived"
    if not_dispatched_flag:
        return "UNKNOWN", "not-dispatched", "derived"
    if watch.get("present"):
        # FR-004 watcher invariant: verbatim, never rewritten.
        return watch.get("verdict"), "watcher-verdict", "watcher"
    if evidence_gap:
        return "UNKNOWN", "evidence-gap", "derived"
    ready = artifacts_ready_for_state(artifacts, artifacts.get("stage"))

    state = view["spine_state"]
    if state == "stalled":
        return "STALLED", "spine-stalled", "derived"
    if state == "reentry-required":
        return "REENTRY_REQUIRED", "spine-reentry-required", "derived"

    if view["exit_record"] or view["pid_dead"]:
        if view["anomaly_last"]:
            return "ANOMALY", "anomaly-line", "derived"
        if view["exit_record"]:
            if view["exit_code"] != 0:
                return "FAILED", "exit-nonzero", "derived"
            if view["sentinel_present"] and ready is True:
                return "DONE", "sentinel-and-artifacts", "derived"
            return "INCOMPLETE", "exit-zero-incomplete", "derived"

    if not view["exit_record"] and view["sentinel_present"]:
        if ready is True:
            return "DONE", "sentinel-no-exit", "derived"
        return "INCOMPLETE", "sentinel-no-exit", "derived"

    if not view["exit_record"] and view["pid_dead"]:
        return "DEAD", "dead-no-exit-record", "derived"

    if view["deadline_overrun"]:
        return "TIMEOUT", "deadline-overrun", "derived"

    if not view["pid_present"] and not view["exit_record"] \
            and view["start_grace_passed"]:
        return "NO_SIGNAL", "no-signal", "derived"

    if view["pid_alive"] is True or view["heartbeat_fresh"] is True:
        return "RUNNING", "running", "derived"

    return "UNKNOWN", "unknown", "derived"


# ---------------------------------------------------------------------------
# Read-only detectors (T014 / C-33/C-34/C-40/C-41/C-42/C-43/C-44)
# 065b detects heartbeat-stalled and lifecycle-spine-violation (detector
# "065b"); the six 065a forms keep their vocabulary and detector "065a".
# `interruptions[]` lists every matching form in the fixed I1-I8 order.
# ---------------------------------------------------------------------------

def finding(form, detail, evidence, detector="065a"):
    return {
        "form": form,
        "detail": detail,
        "evidence": evidence,
        "detector": detector,
    }


def signal_pointer(name, signals):
    path = signals.get(name, {}).get("path")
    return {"signal": name, "path": path}


def lifecycle_violation(view, spine):
    """C-51 predicate for lifecycle-spine-violation (065b, I7).

    spine_state=running AND no live evidence (pid alive / fresh heartbeat) AND
    no fresh watchbeat (driver-presence condition only, never liveness
    evidence) AND (no terminal evidence OR a recorded last_verdict that
    contradicts running). pid_dead is NOT an exclusion (133 differs from ah 089)."""
    if view.get("spine_state") != "running":
        return False
    if view.get("pid_alive") is True or view.get("heartbeat_fresh") is True:
        return False
    if view.get("watchbeat_fresh") is True:
        return False
    no_terminal = (not view.get("exit_record")
                   and not view.get("sentinel_present"))
    last_verdict = spine_field(spine, "last_verdict") if isinstance(spine, dict) else None
    contradicts = (last_verdict is not None
                   and str(last_verdict).strip().upper() != "RUNNING")
    return bool(no_terminal or contradicts)


def detect_interruptions(view, artifacts, stale, signals, dispatched,
                         remote_unreachable, probe_path, spine=None):
    findings = []
    if remote_unreachable:
        findings.append(finding(
            "remote-unreachable",
            "probe reported the remote evidence host unreachable",
            [{"signal": "probe", "path": probe_path}],
        ))
        return findings
    if not dispatched:
        return findings

    stale_names = {entry["signal"] for entry in stale}
    running, terminal = running_and_unterminated(view)

    # I1: unwatched
    if running and not terminal:
        if not view["watchbeat_present"]:
            findings.append(finding(
                "unwatched",
                "stage is running and no watchbeat marker exists",
                [signal_pointer("watchbeat", signals),
                 signal_pointer("heartbeat", signals)],
            ))
        elif view["watchbeat_fresh"] is False:
            findings.append(finding(
                "unwatched",
                "stage is running and the watchbeat marker is past its window",
                [signal_pointer("watchbeat", signals)],
            ))

    # I2: dead-no-exit-record
    if not view["exit_record"] and view["pid_present"] and view["pid_dead"]:
        findings.append(finding(
            "dead-no-exit-record",
            "pid record exists, the process is gone and no exit record was "
            "written",
            [signal_pointer("pid", signals), signal_pointer("status", signals)],
        ))

    # I3: deadline-overrun-live
    if (view["deadline_overrun"] and view["pid_alive"] is True
            and not view["exit_record"] and not view["sentinel_present"]):
        findings.append(finding(
            "deadline-overrun-live",
            "stage deadline plus grace has passed while the process is still "
            "alive and no terminal evidence exists",
            [signal_pointer("pid", signals),
             signal_pointer("heartbeat", signals)],
        ))

    # I4: heartbeat-stalled (065b warning) — non-stale pid signal present,
    # non-stale heartbeat fresh is False, no exit record. Threshold unknown
    # (fresh=None) never fires; loop_state and the 065a ladder are untouched.
    if (ev_present(signals, stale_names, "pid")
            and ev_value(signals, stale_names, "heartbeat", "fresh") is False
            and not view["exit_record"]):
        findings.append(finding(
            "heartbeat-stalled",
            "pid signal is present and the heartbeat is older than the max "
            "age while no exit record exists; the stage keeps its derived "
            "state (warning only)",
            [signal_pointer("pid", signals),
             signal_pointer("heartbeat", signals)],
            detector="065b",
        ))

    # I5: artifacts-without-completion
    if artifacts.get("complete") is True and not view["sentinel_present"]:
        findings.append(finding(
            "artifacts-without-completion",
            "all required stage artifacts are complete but no final-line "
            "sentinel exists",
            [{"signal": "artifacts", "path": artifacts.get("path")}],
        ))

    # I6: stale-signal
    for reason in STALE_REASONS:
        group = [entry for entry in stale if entry["reason"] == reason]
        if not group:
            continue
        findings.append(finding(
            "stale-signal",
            "%d signal file(s) fail the current attempt's attribution (%s) and "
            "are excluded from this evaluation" % (len(group), reason),
            [{"signal": entry["signal"], "path": entry["path"]}
             for entry in group],
        ))

    # I7: lifecycle-spine-violation (065b)
    if lifecycle_violation(view, spine):
        findings.append(finding(
            "lifecycle-spine-violation",
            "spine_state is running but no live process, fresh heartbeat or "
            "fresh watchbeat exists and terminal evidence is missing or "
            "contradicts running; write the spine stalled or reentry-required "
            "instead of assuming completion",
            [{"signal": "spine",
              "path": spine.get("path") if isinstance(spine, dict) else None},
             signal_pointer("watchbeat", signals),
             signal_pointer("pid", signals)],
            detector="065b",
        ))
    return findings


# ---------------------------------------------------------------------------
# Recovery suggestion (T015 / C-45..C-49)
#
# The candidate ladder order is OWNED by contracts/interruption-and-action.md
# C-46 (`提交齐备` predicate); this function is its implementation, not a second
# definition. Two structural notes that follow from that owner:
#   - rows 8-10 MUST NOT re-judge STALLED / REENTRY_REQUIRED, so row 11 is
#     evaluated before them (the owner states this explicitly);
#   - with an unknown `attempt`, `resume` is never emitted (C-47).
# 065a only ever suggests: it never commits, isolates, re-dispatches, kills a
# process, writes a spine or stops a line (C-45/C-49).
# ---------------------------------------------------------------------------

def salvage_record_complete(spine):
    """C-48: `salvage=accepted` alone is not a record; evidence and at are."""
    accepted = str(spine_field(spine, "salvage") or "").strip().lower()
    if accepted != "accepted":
        return False
    return bool(spine_field(spine, "salvage_evidence")) and bool(
        spine_field(spine, "salvage_at"))


def stale_unisolated_reason(stale, state_dir):
    """C-47: stale signals exist but the state dir cannot isolate them."""
    if not stale:
        return None
    if state_dir is None:
        return "state_dir unresolved"
    path = Path(state_dir)
    if not path.exists() or not path.is_dir():
        return "state_dir does not exist"
    if not os.access(str(path), os.W_OK | os.X_OK):
        return "state_dir is not writable"
    return None


def commit_ready_of(artifacts, commits, commit_ctx):
    """C-46 `提交齐备` predicate (owner: interruption-and-action.md C-46)."""
    if artifacts.get("commit_required") is False:
        return True
    if commits.get("status") == "na":
        return True
    if commits.get("value_state") == "unknown":
        # No provable baseline: never a HEAD guess, never commit-ready.
        return False
    if artifacts.get("no_change_allowed") is True:
        changed_any = (commit_ctx or {}).get("changed_any")
        if changed_any is not None and not changed_any:
            return True  # a legitimate no-change stage has nothing to commit
    return commits.get("touching") is True


def action_ladder(loop_state, view, artifacts, commits, commit_ctx, spine,
                  not_dispatched_flag, remote_unreachable, false_completion,
                  forms, stale=None, state_dir=None):
    """C-46 rows 1-13 in owner order (row 11 hoisted above rows 8-10)."""
    attempt = spine_field(spine, "attempt")
    artifacts_complete = artifacts.get("complete") is True
    salvage_ok = salvage_record_complete(spine)
    sentinel = bool(view.get("sentinel_present"))
    anomaly_last = bool(view.get("anomaly_last"))

    # Rows 1-3: short circuits that outrank every evidence-based candidate.
    if not_dispatched_flag:
        return "none", "not-dispatched", [], []
    if remote_unreachable:
        return ("stop", "remote-unreachable",
                ["the probe proves the remote evidence host unreachable"], [])
    if loop_state == "UNKNOWN":
        return ("stop", "evidence-gap",
                ["no evaluable evidence set (or spine missing after dispatch)"],
                [])

    # C-47 stale-unisolated: after evidence-gap/remote-unreachable, before
    # the watch row. Writable state dirs keep stale isolatable (065a intact).
    isolation_block = stale_unisolated_reason(stale, state_dir)
    if isolation_block is not None:
        return ("stop", "stale-unisolated",
                ["stale signals present and the state dir cannot be isolated: "
                 "%s" % isolation_block], [])

    # Row 4: keep watching — a live TIMEOUT is watched, never killed (C-49).
    timeout_live = loop_state == "TIMEOUT" and view.get("pid_alive") is True
    if ("unwatched" in forms or "deadline-overrun-live" in forms
            or loop_state == "RUNNING" or timeout_live):
        if "deadline-overrun-live" in forms:
            reason = "deadline-overrun-live"
        elif "unwatched" in forms:
            reason = "unwatched"
        else:
            reason = "running"
        return ("watch", reason,
                ["live or recently active stage", "no terminal evidence"], [])

    # 065b row: lifecycle-spine-violation -> stop, inserted after the watch
    # row and before the DONE/verify rows (C-52). heartbeat-stalled adds no
    # ladder row.
    if "lifecycle-spine-violation" in forms:
        return ("stop", "lifecycle-spine-violation",
                ["spine_state=running without live evidence or terminal "
                 "evidence"], [])

    # Rows 5-7: DONE only. DONE is the single state allowed to reach `verify`
    # on an unknown commit baseline (row 6).
    if loop_state == "DONE":
        if artifacts.get("commit_required") is False \
                or commits.get("status") == "na":
            return ("verify", "done-complete",
                    ["loop_state=DONE", "commit_required=false"], [])
        if commits.get("value_state") == "unknown":
            return ("verify", "commit-baseline-unknown",
                    ["loop_state=DONE",
                     "stage_base_commit missing or unresolvable"], [])
        if artifacts_complete and commit_ready_of(artifacts, commits,
                                                  commit_ctx):
            return ("verify", "done-complete",
                    ["loop_state=DONE", "required artifacts complete",
                     "commit-ready"], [])

    # Row 11: STALLED / REENTRY_REQUIRED are judged here and only here.
    if loop_state in ("STALLED", "REENTRY_REQUIRED"):
        return ("stop", "stalled-handoff",
                ["spine_state=%s" % (view.get("spine_state") or "stalled")], [])

    # Row 8: resume needs complete artifacts, a non-ANOMALY final line and
    # either the final-line sentinel or a complete salvage record (C-48).
    if artifacts_complete and not anomaly_last and (sentinel or salvage_ok):
        reason = ("salvage-accepted" if (salvage_ok and not sentinel)
                  else "artifacts-uncommitted")
        preconditions = ["required artifacts complete",
                         "final log line is not ANOMALY:"]
        preconditions.append("final-line sentinel present" if sentinel
                             else "complete salvage record")
        if attempt is None:
            return "retry", reason, preconditions, ["attempt-unknown"]
        return "resume", reason, preconditions, []

    # Row 9: artifacts complete, no sentinel, no complete salvage record.
    if artifacts_complete:
        return ("retry", "salvage-not-recorded",
                ["required artifacts complete",
                 "no final-line sentinel and no complete salvage record"], [])

    # Row 10: a sentinel over missing artifacts (C-31/C-42) is a retry.
    if false_completion:
        return ("retry", "false-completion",
                ["final-line sentinel present", "required artifacts missing "
                 "or empty"], [])

    # Row 12: every remaining terminal state.
    if loop_state in ("INCOMPLETE", "ANOMALY", "FAILED", "DEAD", "TIMEOUT",
                      "NO_SIGNAL"):
        return ("retry", "terminal-retry",
                ["terminal evidence is not completion evidence"], [])

    # Row 13: fallback (e.g. a watcher DONE whose artifacts contradict it).
    return ("stop", "evidence-gap",
            ["completion evidence is contradicted by the artifact side"], [])


def suggest_action(loop_state, view, artifacts, commits, commit_ctx, spine,
                   thresholds, not_dispatched_flag, remote_unreachable,
                   false_completion, forms, stale=None, state_dir=None):
    """C-46 ladder + C-47 attempt cap (C-48 is folded into row 8)."""
    action, reason, preconditions, blocked_by = action_ladder(
        loop_state, view, artifacts, commits, commit_ctx, spine,
        not_dispatched_flag, remote_unreachable, false_completion, forms,
        stale=stale, state_dir=state_dir)

    # C-47: with a known attempt at the limit, every candidate the owner lists
    # (`resume` / `retry` / `stop`) resolves to `stop` + `attempts-exhausted`;
    # `watch` / `none` / `verify` are unaffected.
    attempt = spine_field(spine, "attempt")
    retry_limit = thresholds.get("retry_limit")
    if action in ("resume", "retry", "stop") and attempt is not None \
            and retry_limit is not None and attempt >= retry_limit:
        return ("stop", "attempts-exhausted",
                preconditions + ["attempt >= retry_limit"], blocked_by)

    # Defensive: `resume` is never emitted with an unknown attempt (C-47).
    if action == "resume" and attempt is None:
        if "attempt-unknown" not in blocked_by:
            blocked_by = blocked_by + ["attempt-unknown"]
        return "retry", reason, preconditions, blocked_by

    return action, reason, preconditions, blocked_by


# ---------------------------------------------------------------------------
# --out boundary (C-10): realpath BEFORE any temp file; atomic replace.
# ---------------------------------------------------------------------------

def out_boundary_reject(out_raw, protected_dirs):
    target = Path(out_raw).expanduser()
    try:
        resolved_target = target.resolve(strict=False)
        resolved_parent = target.parent.resolve(strict=False)
    except OSError:
        return "unresolvable"
    for protected in protected_dirs:
        if protected is None:
            continue
        for candidate in (resolved_target, resolved_parent):
            if candidate == protected or protected in candidate.parents:
                return "inside-protected"
    return None


def atomic_write(path, content):
    parent = path.parent
    parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(parent), prefix=".loop-state-out-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(content)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_name, str(path))
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


# ---------------------------------------------------------------------------
# Envelope assembly
# ---------------------------------------------------------------------------

def build_envelope(args, paths, parts):
    spine = parts["spine"]
    registry = parts["registry"]
    watch = parts["watch"]
    return {
        "schema_version": SCHEMA_VERSION,
        "line_id": args.line_id,
        "run_id": parts["run_id"],
        "stage": parts["stage"],
        "loop_state": parts["loop_state"],
        "verdict_source": parts["verdict_source"],
        "loop_state_reason": parts["loop_state_reason"],
        "watch_verdict": watch,
        "recovery_action": parts["action"],
        "recovery_reason": parts["action_reason"],
        "recovery_decision": {
            "action": parts["action"],
            "reason": parts["action_reason"],
            "preconditions": parts["preconditions"],
            "blocked_by": parts["blocked_by"],
            "requires_explicit_decision": bool(
                parts.get("requires_explicit_decision")),
        },
        "false_completion": parts["false_completion"],
        "spine": spine,
        "registry": registry,
        "paths": {
            "state_dir": str(paths["state_dir"]) if paths["state_dir"] else None,
            "spec_dir": str(paths["spec_dir"]) if paths["spec_dir"] else None,
            "repo": str(paths["repo"]) if paths["repo"] else None,
            "spine": str(paths["spine"]) if paths["spine"] else None,
            "probe": paths["probe"],
        },
        "thresholds": parts["thresholds"],
        "evidence": parts["evidence"],
        "interruptions": parts["interruptions"],
        "missing_artifacts": parts["missing_artifacts"],
        "uncommitted_artifacts": parts["uncommitted_artifacts"],
        "stale_signals": parts["stale"],
        "evaluated_at": now_iso_utc(),
    }


def spine_consistent(spine, loop_state):
    """C-39: report only — never pick one side."""
    last_verdict = spine_field(spine, "last_verdict")
    if loop_state is None or last_verdict is None:
        return None
    return str(last_verdict).strip().upper() == str(loop_state).strip().upper()


# ---------------------------------------------------------------------------
# Actions
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# --probe (T016 / C-11..C-13)
#
# Two shapes are accepted: (a) a snapshot envelope whose spine / registry /
# watch_verdict / evidence blocks are consumed verbatim and only the derived
# fields are recomputed locally, and (b) a minimal reachability proof
# (`reachable=false`) that maps to STALLED + remote-unreachable + stop.
# Probe mode never resolves local paths, never reads local evidence and never
# invokes the local watcher (C-13).
# ---------------------------------------------------------------------------

PROBE_WATCH_KEYS = ("present", "status", "value_state", "verdict", "reason",
                    "exit_code", "attribution", "detail")


def missing_spine_view():
    return {
        "path": None, "status": "missing", "schema": "missing", "state": None,
        "state_value_state": "na", "consistent": None,
        "fields": empty_spine_fields(),
        "missing_fields": list(REQUIRED_SPINE_FIELDS),
    }


def missing_registry_view():
    return {"status": "missing", "path": None, "state": None, "stage": None,
            "run_id": None, "spine_path": None}


def missing_artifacts_block():
    return {"status": "missing", "value_state": "na", "stage": None,
            "complete": None, "commit_required": None,
            "no_change_allowed": None, "items": []}


def missing_commits_block():
    return {"status": "missing", "value_state": "na", "base": None,
            "pathspec": [], "commits": [], "touching": None}


def normalize_probe_watch(raw):
    watch = {"present": False, "status": "missing", "value_state": "na",
             "verdict": None, "reason": None, "exit_code": None,
             "attribution": None, "detail": None}
    if isinstance(raw, dict):
        for key in PROBE_WATCH_KEYS:
            if key in raw:
                watch[key] = raw[key]
    watch["present"] = watch["present"] is True
    return watch


def unreachable_watch():
    watch = normalize_probe_watch(None)
    watch["reason"] = "unavailable"
    watch["detail"] = "probe-unreachable"
    return watch


def probe_missing_signals():
    return {
        "pid": missing_signal(PID_FIELDS),
        "status": missing_signal(STATUS_FIELDS),
        "log": missing_signal(LOG_FIELDS),
        "heartbeat": missing_signal(HEARTBEAT_FIELDS),
        "watchbeat": missing_signal(WATCHBEAT_FIELDS),
        "hook": hook_signal(),
    }


def load_probe(path_raw, line_id):
    """C-11/C-12: a required input. Anything unusable is exit 2, never `missing`."""
    path = Path(path_raw).expanduser()
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        fail_usage("--probe %s is unreadable (exit 2: required input)"
                   % path_raw)
    try:
        payload = json.loads(text)
    except ValueError:
        fail_usage("--probe %s is not parseable JSON (exit 2: required input)"
                   % path_raw)
    if not isinstance(payload, dict):
        fail_usage("--probe %s must contain a JSON object (exit 2)" % path_raw)

    schema = payload.get("schema_version")
    if isinstance(schema, bool) or schema != SCHEMA_VERSION:
        fail_usage("--probe schema_version must be %d (exit 2)"
                   % SCHEMA_VERSION)

    probe_line = payload.get("line_id")
    if probe_line is not None and str(probe_line) != str(line_id):
        fail_usage("--probe line_id %r does not match --line-id %r (exit 2)"
                   % (probe_line, line_id))

    if "reachable" in payload:
        # Shape (b): reachability only. `reachable=true` carries no evaluable
        # evidence and is therefore a required-input error, not a snapshot.
        if payload.get("reachable") is not False:
            fail_usage("--probe shape (b) requires reachable=false; "
                       "reachable=true has no evaluable evidence (exit 2)")
        return "unreachable", payload, path

    if "watch_verdict" not in payload or "evidence" not in payload:
        fail_usage("--probe matches neither shape (a) [watch_verdict + "
                   "evidence] nor shape (b) [reachable=false] (exit 2)")
    return "envelope", payload, path


def do_probe_snapshot(args):
    now = now_epoch()
    shape, payload, probe_path = load_probe(args.probe, args.line_id)
    paths = {"state_dir": None, "spec_dir": None, "repo": None, "spine": None,
             "probe": str(probe_path), "registry_dir": None,
             "registry_path": None}
    remote_unreachable = shape == "unreachable"

    if remote_unreachable:
        spine = missing_spine_view()
        registry = missing_registry_view()
        watch = unreachable_watch()
        signals = probe_missing_signals()
        artifacts = missing_artifacts_block()
        commits = missing_commits_block()
        stage = args.stage
    else:
        spine = payload.get("spine")
        if not isinstance(spine, dict):
            spine = missing_spine_view()
        registry = payload.get("registry")
        if not isinstance(registry, dict):
            registry = missing_registry_view()
        watch = normalize_probe_watch(payload.get("watch_verdict"))
        raw_evidence = payload.get("evidence")
        raw_evidence = raw_evidence if isinstance(raw_evidence, dict) else {}
        signals = {}
        for name, defaults in (("pid", PID_FIELDS), ("status", STATUS_FIELDS),
                               ("log", LOG_FIELDS),
                               ("heartbeat", HEARTBEAT_FIELDS),
                               ("watchbeat", WATCHBEAT_FIELDS)):
            block = raw_evidence.get(name)
            signals[name] = (block if isinstance(block, dict)
                             else missing_signal(defaults))
        signals["hook"] = (raw_evidence["hook"]
                           if isinstance(raw_evidence.get("hook"), dict)
                           else hook_signal())
        artifacts = raw_evidence.get("artifacts")
        if not isinstance(artifacts, dict):
            artifacts = missing_artifacts_block()
        commits = raw_evidence.get("commits")
        if not isinstance(commits, dict):
            commits = missing_commits_block()
        stage = (args.stage or registry.get("stage")
                 or artifacts.get("stage"))

    threshold_set = resolve_thresholds(args, None, spine)
    # Probe evidence carries its own freshness: no local reader runs, so the
    # view is built from the probe signals alone (C-13).
    view = build_view(signals, set(), spine, threshold_set, now)
    view["sentinel_present"] = bool(
        ev_value(signals, set(), "log", "sentinel_present"))

    false_completion = false_completion_of(view["sentinel_present"], artifacts)
    loop_state, loop_state_reason, verdict_source = derive_loop_state(
        view, watch, artifacts, False, False, remote_unreachable)
    interruptions = detect_interruptions(
        view, artifacts, [], signals, not remote_unreachable,
        remote_unreachable, str(probe_path), spine=spine)
    action, action_reason, preconditions, blocked_by = suggest_action(
        loop_state, view, artifacts, commits, {}, spine, threshold_set, False,
        remote_unreachable, false_completion,
        {item["form"] for item in interruptions}, stale=[], state_dir=None)

    spine["consistent"] = spine_consistent(spine, loop_state)

    evidence = {"evidence_source": "probe"}
    for name in ("pid", "status", "log", "heartbeat", "watchbeat", "hook"):
        evidence[name] = signals[name]
    evidence["artifacts"] = artifacts
    evidence["commits"] = commits

    parts = {
        "spine": spine,
        "registry": registry,
        "run_id": (registry.get("run_id")
                   if registry.get("run_id") is not None
                   else spine_field(spine, "run_id")),
        "stage": stage,
        "loop_state": loop_state,
        "verdict_source": verdict_source,
        "loop_state_reason": loop_state_reason,
        "watch": watch,
        "action": action,
        "action_reason": action_reason,
        "preconditions": preconditions,
        "blocked_by": blocked_by,
        "requires_explicit_decision": stop_requires_explicit_decision(
            action, loop_state, view.get("pid_alive"), action_reason),
        "false_completion": false_completion,
        "thresholds": threshold_set,
        "evidence": evidence,
        "interruptions": interruptions,
        "missing_artifacts": missing_artifacts_of(artifacts),
        # Probe mode reads no local git evidence; unknown stays unsaid rather
        # than invented (null semantics, C-6).
        "uncommitted_artifacts": [],
        "stale": [],
    }
    envelope = build_envelope(args, paths, parts)
    content = json.dumps(envelope, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        atomic_write(Path(args.out).expanduser(), content)
    sys.stdout.write(content)
    sys.exit(EXIT_OK)


def do_snapshot(args, parser):
    now = now_epoch()
    paths, registry, raw_registry = resolve_paths(args)
    spine = read_spine(paths)
    stage = args.stage or registry.get("stage")
    threshold_set = resolve_thresholds(args, args.watch_script, spine)
    fp = four_piece_paths(paths["state_dir"] if paths["state_dir"] else None,
                          args.line_id, stage)

    probe_mode = bool(args.probe)
    # Without a stage the four-piece names cannot be built: no per-stage
    # evidence is expected, so the shells stay `na` (never missing/guessed).
    if not fp:
        signals = {
            "pid": na_signal(PID_FIELDS),
            "status": na_signal(STATUS_FIELDS),
            "log": na_signal(LOG_FIELDS),
            "heartbeat": na_signal(HEARTBEAT_FIELDS),
            "watchbeat": na_signal(WATCHBEAT_FIELDS),
            "hook": hook_signal(),
        }
        metas = {}
    else:
        signals, metas = collect_signals(
            fp, spine, stage, threshold_set, True, now)

    stale, current_run = detect_stale_signals(
        metas, spine, raw_registry, signals)
    stale_names = {entry["signal"] for entry in stale}
    view = build_view(signals, stale_names, spine, threshold_set, now)
    view["sentinel_present"] = bool(
        ev_value(signals, stale_names, "log", "sentinel_present"))

    nd = not_dispatched(probe_mode, spine, registry, fp, view)
    if nd:
        signals = {
            "pid": na_signal(PID_FIELDS),
            "status": na_signal(STATUS_FIELDS),
            "log": na_signal(LOG_FIELDS),
            "heartbeat": na_signal(HEARTBEAT_FIELDS),
            "watchbeat": na_signal(WATCHBEAT_FIELDS),
            "hook": hook_signal(),
        }
        stale = []
        stale_names = set()
        view = build_view(signals, stale_names, spine, threshold_set, now)

    dispatched = not nd
    evidence_gap = bool(dispatched and spine.get("status") != "present")

    commit_ctx = commit_context(stage, paths["spec_dir"], paths["repo"], spine,
                                dispatched)
    artifacts = artifacts_block(stage, paths["spec_dir"], commit_ctx,
                                dispatched)
    commits = commits_block(commit_ctx, dispatched)
    missing_artifacts = missing_artifacts_of(artifacts)
    uncommitted_artifacts = uncommitted_artifacts_of(artifacts, commit_ctx)
    false_completion = false_completion_of(
        view["sentinel_present"], artifacts)

    watch = delegate_watcher(args, paths, spine, registry, raw_registry, fp,
                             view, signals, metas, stale, dispatched, now)
    loop_state, loop_state_reason, verdict_source = derive_loop_state(
        view, watch, artifacts, nd, evidence_gap, False)
    interruptions = detect_interruptions(
        view, artifacts, stale, signals, dispatched, False, None, spine=spine)

    action, action_reason, preconditions, blocked_by = suggest_action(
        loop_state, view, artifacts, commits, commit_ctx, spine,
        threshold_set, nd, False, false_completion,
        {item["form"] for item in interruptions},
        stale=stale, state_dir=paths["state_dir"])

    spine["consistent"] = spine_consistent(spine, loop_state)

    evidence = {"evidence_source": "local"}
    for name in ("pid", "status", "log", "heartbeat", "watchbeat", "hook"):
        evidence[name] = signals[name]
    evidence["artifacts"] = artifacts
    evidence["commits"] = commits

    parts = {
        "spine": spine,
        "registry": registry,
        "run_id": (registry.get("run_id")
                   if registry.get("run_id") is not None
                   else spine_field(spine, "run_id")),
        "stage": stage,
        "loop_state": loop_state,
        "verdict_source": verdict_source,
        "loop_state_reason": loop_state_reason,
        "watch": watch,
        "action": action,
        "action_reason": action_reason,
        "preconditions": preconditions,
        "blocked_by": blocked_by,
        "requires_explicit_decision": stop_requires_explicit_decision(
            action, loop_state, view.get("pid_alive"), action_reason),
        "false_completion": false_completion,
        "thresholds": threshold_set,
        "evidence": evidence,
        "interruptions": interruptions,
        "missing_artifacts": missing_artifacts,
        "uncommitted_artifacts": uncommitted_artifacts,
        "stale": stale,
    }
    envelope = build_envelope(args, paths, parts)
    content = json.dumps(envelope, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        protected = []
        for key in ("state_dir", "repo"):
            p = paths[key]
            if p is not None:
                protected.append(Path(p).expanduser().resolve(strict=False))
        violation = out_boundary_reject(args.out, protected)
        if violation:
            fail_usage("--out %s rejected (%s): target must stay outside the "
                       "state dir and the repo working tree"
                       % (args.out, violation))
        atomic_write(Path(args.out).expanduser(), content)
    sys.stdout.write(content)
    sys.exit(EXIT_OK)


def do_check_spine(args):
    """Read-only state spine validator (C-01..C-15)."""
    paths, _registry, _raw = resolve_paths(args)
    spine_path = paths["spine"]
    if spine_path is None:
        fail_usage("--action check-spine requires a readable spine "
                   "(--spine or a Registry entry naming spine_path)")
    text = read_text_if_present(spine_path)
    if text is None:
        fail_usage("--action check-spine: unreadable required input: %s"
                   % spine_path)
    fields, violations = validate_spine_text(text)
    if paths["repo"] is not None:
        violations = violations + identity_violations(fields, paths["repo"])
    result = "pass" if not violations else "failed"
    envelope = {
        "schema_version": SCHEMA_VERSION,
        "action": "check-spine",
        "applied": False,
        "result": result,
        "steps": [],
        "reason": "valid" if not violations else "spine-invalid",
        "violations": violations,
        "spine_path": str(Path(spine_path).resolve()),
    }
    content = json.dumps(envelope, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        protected = []
        for key in ("state_dir", "repo"):
            p = paths[key]
            if p is not None:
                protected.append(Path(p).expanduser().resolve(strict=False))
        violation = out_boundary_reject(args.out, protected)
        if violation:
            fail_usage("--out %s rejected (%s): target must stay outside the "
                       "state dir and the repo working tree"
                       % (args.out, violation))
        atomic_write(Path(args.out).expanduser(), content)
    sys.stdout.write(content)
    sys.exit(EXIT_OK if result == "pass" else EXIT_REFUSED)


class _SelfTestFixture:
    """Throwaway on-disk fixture for --self-test (C-17).

    Everything lives under one temp dir: the spec dir sits inside a fresh git
    repo (never the caller's), the Registry dir starts empty, and HOME/XDG are
    redirected. No network, no candidate real process, no caller repository
    state is read.
    """

    def __init__(self, root):
        self.root = Path(root)
        self.line = "self-test"
        self.stage = "tasks"
        self.state = self.root / "state"
        self.repo = self.root / "repo"
        self.spec = self.repo / ".specify" / "specs" / "self-test"
        self.registry = self.root / "registry"
        self.home = self.root / "home"
        for directory in (self.state, self.spec, self.registry, self.home,
                          self.root / "xdg"):
            directory.mkdir(parents=True, exist_ok=True)
        self.spine_path = self.state / "spine.md"
        self.env = dict(os.environ)
        self.env.update({
            "SPECIFY_LINE_REGISTRY_DIR": str(self.registry),
            "SPECIFY_LINE_RUNTIME_DIR": str(self.state),
            "HOME": str(self.home),
            "XDG_STATE_HOME": str(self.root / "xdg"),
        })
        self.now = now_epoch()

    # -- layout -----------------------------------------------------------
    def signal_path(self, kind):
        names = {
            "pid": "pid-%s-%s" % (self.line, self.stage),
            "status": "status-%s-%s" % (self.line, self.stage),
            "log": "log-%s-%s.log" % (self.line, self.stage),
            "heartbeat": "heartbeat-%s-%s.log" % (self.line, self.stage),
            "watchbeat": "watchbeat-%s-%s" % (self.line, self.stage),
        }
        return self.state / names[kind]

    def clear(self):
        for directory in (self.state, self.registry):
            for entry in directory.iterdir():
                if entry.is_file():
                    entry.unlink()
        for base, _dirs, files in os.walk(str(self.spec)):
            for name in files:
                (Path(base) / name).unlink()

    def write(self, path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    # -- evidence ---------------------------------------------------------
    def write_spine(self, state="running", started_at=None, deadline=None,
                    base_commit="abc1234", attempt=1, retry_limit=2,
                    run_id=None, salvage=None, salvage_evidence=None,
                    salvage_at=None):
        lines = ["# Loop State Spine — %s" % self.line, "",
                 "<!-- loop-state:begin -->", "spine_schema: v1",
                 "spine_state: %s" % state]
        if started_at is not None:
            lines.append("stage_started_at: %d" % started_at)
        if deadline is not None:
            lines.append("stage_deadline_epoch: %d" % deadline)
        if base_commit is not None:
            lines.append("stage_base_commit: %s" % base_commit)
        if attempt is not None:
            lines.append("attempt: %d" % attempt)
        if retry_limit is not None:
            lines.append("retry_limit: %d" % retry_limit)
        if run_id is not None:
            lines.append("run_id: %s" % run_id)
        if salvage is not None:
            lines.append("salvage: %s" % salvage)
        if salvage_evidence is not None:
            lines.append("salvage_evidence: %s" % salvage_evidence)
        if salvage_at is not None:
            lines.append("salvage_at: %s" % salvage_at)
        lines += ["<!-- loop-state:end -->", ""]
        self.write(self.spine_path, "\n".join(lines))

    def write_legacy_spine(self, state="running"):
        self.write(self.spine_path,
                   "# Loop State Spine — %s\n\nstate: %s\n"
                   % (self.line, state))

    def write_pid(self, pid=None, start=None, run=None):
        target_pid = os.getpid() if pid is None else pid
        if start is None:
            start = process_start_token(target_pid) or "424242"
        tokens = ["pid=%d" % target_pid,
                  "start=%s" % start, "at=%d" % self.now,
                  "line=%s" % self.line]
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % self.stage, "event=pid"]
        self.write(self.signal_path("pid"), " ".join(tokens) + "\n")

    def write_status(self, exit_code=0, sentinel=1, run=None):
        tokens = ["exit=%s" % exit_code, "at=%d" % self.now,
                  "sentinel=%s" % sentinel, "line=%s" % self.line]
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % self.stage, "event=status"]
        self.write(self.signal_path("status"), " ".join(tokens) + "\n")

    def write_log(self, lines):
        body = lines if isinstance(lines, str) else "\n".join(lines)
        self.write(self.signal_path("log"), body + "\n")

    def write_heartbeat(self, run=None):
        tokens = ["at=%d" % self.now, "line=%s" % self.line]
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % self.stage, "event=heartbeat"]
        self.write(self.signal_path("heartbeat"), " ".join(tokens) + "\n")

    def write_watchbeat(self, at=None, window=300, run=None):
        tokens = []
        if run is not None:
            tokens.append("run=%s" % run)
        tokens += ["stage=%s" % self.stage, "window=%d" % window,
                   "at=%d" % (self.now if at is None else at),
                   "event=watch-window"]
        self.write(self.signal_path("watchbeat"), " ".join(tokens) + "\n")

    def write_artifact(self, name="tasks.md", text="content\n"):
        self.write(self.spec / name, text)

    def write_registry(self, stage="tasks", run_id=None):
        entry = {"schema_version": 1, "line_id": self.line,
                 "run_id": run_id or "run-1", "state": "active",
                 "updated_at": "2026-10-21T10:00:00Z",
                 "spine_path": str(self.spine_path),
                 "status_path": str(self.signal_path("status"))}
        if stage:
            entry["stage"] = stage
        self.write(self.registry / ("%s.json" % self.line),
                   json.dumps(entry))

    # -- git --------------------------------------------------------------
    def git(self, *args):
        return subprocess.run(["git"] + list(args), cwd=str(self.repo),
                              capture_output=True, text=True)

    def git_commit(self, message):
        if self.git("add", "-A").returncode != 0:
            return None
        done = self.git("commit", "-q", "--allow-empty", "-m", message)
        if done.returncode != 0:
            return None
        sha = self.git("rev-parse", "HEAD")
        return sha.stdout.strip() if sha.returncode == 0 else None

    def git_base(self):
        if not (self.repo / ".git").exists():
            for args in (("init", "-q"),
                         ("config", "user.email", "self-test@example.com"),
                         ("config", "user.name", "Self Test"),
                         ("config", "commit.gpgsign", "false")):
                if self.git(*args).returncode != 0:
                    return None
        return self.git_commit("base")

    # -- invocation -------------------------------------------------------
    def run(self, argv):
        return subprocess.run([sys.executable, __file__] + list(argv),
                              capture_output=True, text=True, env=self.env)

    def snapshot(self, *extra, stage="tasks", env=None):
        argv = ["--action", "snapshot", "--line-id", self.line,
                "--state-dir", str(self.state), "--spec-dir", str(self.spec),
                "--repo", str(self.repo), "--spine", str(self.spine_path),
                "--watch-script", str(self.root / "no-such-watch.sh"),
                "--start-grace", "0", "--deadline-grace", "0",
                "--heartbeat-max-age", "3600"]
        if stage is not None:
            argv += ["--stage", stage]
        return self.run(argv + [str(item) for item in extra])

    def snapshot_json(self, *extra, **kwargs):
        proc = self.snapshot(*extra, **kwargs)
        try:
            return proc.returncode, json.loads(proc.stdout)
        except ValueError:
            return proc.returncode, None

    def probe(self, probe_path, line_id=None):
        # Probe mode carries no local path flags at all (C-13).
        return self.run(["--action", "snapshot", "--line-id",
                         line_id or self.line, "--probe", str(probe_path)])

    def probe_json(self, probe_path, line_id=None):
        proc = self.probe(probe_path, line_id)
        try:
            return proc.returncode, json.loads(proc.stdout)
        except ValueError:
            return proc.returncode, None


def _selftest_forms(envelope):
    return [item.get("form") for item in envelope.get("interruptions") or []]


def do_self_test(args):
    """Built-in fixture suite (C-17/C-18): six 065a forms, stale pollution,
    artifact/commit gates, the C-46 ladder, not-dispatched, degraded sources,
    probe shapes and rejections, check-spine pass/violation fixtures, recover
    key paths, determinism and the help ladder. No real process is spawned,
    no network is used and no caller-repository state is touched."""
    passed, failed = 0, 0

    def check(name, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
            print("ok %s" % name)
        else:
            failed += 1
            print("FAIL %s — %s" % (name, detail or "assertion failed"))

    # -- process-level contract -------------------------------------------
    help_proc = subprocess.run(
        [sys.executable, __file__, "--help"],
        capture_output=True, text=True,
    )
    help_text = help_proc.stdout
    check("help-ladder", "Exit codes:" in help_text
          and "0" in help_text and "1" in help_text and "2" in help_text,
          "exit ladder text missing from --help")
    check("help-watcher-codes-are-data",
          "DATA" in help_text and WATCHER_EXIT_CODES in help_text,
          "watcher codes as data note missing")

    with tempfile.TemporaryDirectory(prefix="loop-state-selftest-") as tmp:
        fx = _SelfTestFixture(tmp)

        # -- check-spine: pass fixture + one fixture per closed violation code
        legal_lines = [
            "spine_schema: v1",
            "spine_state: running",
            "spine_stage: tasks",
            "spine_attempt: 1",
            "spine_pid_path: /state/pid",
            "spine_status_path: /state/status",
            "spine_log_path: /state/log",
            "spine_heartbeat_path: /state/hb",
            "spine_stage_deadline_epoch: 1790005400",
            "spine_last_verdict: RUNNING",
        ]

        def cs_seg(lines):
            return ("<!-- loop-state:begin -->\n" + "\n".join(lines)
                    + "\n<!-- loop-state:end -->\n")

        def cs_replace(lines, key, new_line):
            return [new_line if line.split(":", 1)[0].strip() == key else line
                    for line in lines]

        def cs_drop(lines, key):
            return [line for line in lines
                    if line.split(":", 1)[0].strip() != key]

        def cs_run(text):
            fx.write(fx.spine_path, text)
            proc = fx.run(["--action", "check-spine", "--line-id", fx.line,
                           "--spine", str(fx.spine_path),
                           "--state-dir", str(fx.state),
                           "--spec-dir", str(fx.spec), "--repo", str(fx.repo)])
            try:
                return proc.returncode, json.loads(proc.stdout)
            except ValueError:
                return proc.returncode, {}

        code, cenv = cs_run(cs_seg(legal_lines))
        check("check-spine-pass",
              code == EXIT_OK and cenv.get("result") == "pass"
              and cenv.get("reason") == "valid"
              and cenv.get("violations") == []
              and cenv.get("applied") is False,
              "a legal spine must pass with exit 0")

        code_fixtures = {
            "machine-segment-missing": "legacy text without a fence\n",
            "malformed-fence": ("<!-- loop-state:end -->\n"
                                "spine_schema: v1\n"
                                "<!-- loop-state:begin -->\n"),
            "malformed-line": cs_seg(legal_lines + ["oops"]),
            "duplicate-key": cs_seg(legal_lines + ["spine_note: a",
                                                   "spine_note: b"]),
            "bare-state-key": cs_seg(legal_lines + ["state: running"]),
            "non-spine-key": cs_seg(legal_lines + ["foo: bar"]),
            "empty-value": cs_seg(legal_lines + ["spine_note:"]),
            "schema-unsupported": cs_seg(cs_replace(
                legal_lines, "spine_schema", "spine_schema: v2")),
            "state-missing": cs_seg(cs_drop(legal_lines, "spine_state")),
            "invalid-state": cs_seg(cs_replace(
                legal_lines, "spine_state", "spine_state: bogus")),
            "invalid-stage": cs_seg(cs_replace(
                legal_lines, "spine_stage", "spine_stage: nope")),
            "invalid-integer": cs_seg(cs_replace(
                legal_lines, "spine_attempt", "spine_attempt: abc")),
            "negative-attempt": cs_seg(cs_replace(
                legal_lines, "spine_attempt", "spine_attempt: -2")),
            "invalid-epoch": cs_seg(cs_replace(
                legal_lines, "spine_stage_deadline_epoch",
                "spine_stage_deadline_epoch: 0")),
            "invalid-verdict": cs_seg(cs_replace(
                legal_lines, "spine_last_verdict", "spine_last_verdict: MAYBE")),
            "invalid-evidence": cs_seg(
                legal_lines + ["spine_evidence: a, ,b"]),
            "missing-required-field": cs_seg(
                cs_drop(legal_lines, "spine_pid_path")),
            "invalid-attempt": cs_seg([
                "spine_schema: v1", "spine_state: retrying",
                "spine_stage: tasks", "spine_attempt: 0",
                "spine_retry_reason: timeout"]),
            "incomplete-salvage": cs_seg(
                legal_lines + ["spine_salvage: accepted"]),
            "unexpected-salvage-fields": cs_seg(
                legal_lines + ["spine_salvage_evidence: notes/x.md"]),
            "verdict-state-conflict": cs_seg(cs_replace(
                legal_lines, "spine_last_verdict", "spine_last_verdict: DONE")),
            "branch-mismatch": cs_seg(
                legal_lines + ["spine_branch: no-such-branch-self-test"]),
            "base-commit-mismatch": cs_seg(
                legal_lines + ["spine_stage_base_commit: " + "0" * 40]),
        }
        for expected_code, fixture_text in sorted(code_fixtures.items()):
            rc, cenv = cs_run(fixture_text)
            codes = {item.get("code")
                     for item in (cenv.get("violations") or [])}
            check("check-spine-%s" % expected_code,
                  rc == EXIT_REFUSED and cenv.get("result") == "failed"
                  and cenv.get("reason") == "spine-invalid"
                  and expected_code in codes,
                  "expected violation %s with exit 1" % expected_code)

        check("required-input-missing-line-id",
              fx.run(["--action", "snapshot"]).returncode == EXIT_USAGE,
              "a missing --line-id must exit 2")

        # -- dispatch evidence and degraded sources -----------------------
        fx.clear()
        fx.write_registry(stage=fx.stage)
        proc = fx.run(["--action", "snapshot", "--line-id", fx.line,
                       "--stage", fx.stage, "--spine", str(fx.state),
                       "--state-dir", str(fx.state), "--spec-dir",
                       str(fx.spec), "--repo", str(fx.repo),
                       "--start-grace", "0", "--deadline-grace", "0",
                       "--heartbeat-max-age", "3600"])
        try:
            env = json.loads(proc.stdout)
        except ValueError:
            env = {}
        check("evidence-source-unreadable-exits-0",
              proc.returncode == EXIT_OK
              and env.get("spine", {}).get("status") == "missing"
              and env.get("recovery_action") == "stop"
              and env.get("recovery_reason") == "evidence-gap",
              "an unreadable spine is `missing` with exit 0, never exit 2")

        fx.clear()
        code, env = fx.snapshot_json()
        check("not-dispatched",
              code == EXIT_OK and env and env["loop_state"] == "UNKNOWN"
              and env["loop_state_reason"] == "not-dispatched"
              and env["recovery_action"] == "none"
              and env["evidence"]["artifacts"]["status"] == "na",
              "--stage alone is intent, not dispatch evidence")

        fx.clear()
        fx.write_spine(state="running", started_at=fx.now - 100)
        code, env = fx.snapshot_json()
        check("not-dispatched-excluded-by-spine",
              code == EXIT_OK and env
              and env["loop_state_reason"] != "not-dispatched"
              and env["loop_state"] == "NO_SIGNAL"
              and env["recovery_action"] != "none",
              "a non-empty spine_state excludes not-dispatched")

        fx.clear()
        fx.write_spine(state="running", started_at=fx.now - 100)
        fx.write_pid()
        fx.write_heartbeat()
        code, env = fx.snapshot_json()
        check("registry-missing-continues",
              code == EXIT_OK and env
              and env["registry"]["status"] == "missing"
              and env["loop_state"] == "RUNNING"
              and env["verdict_source"] == "derived",
              "a missing Registry must not stop evaluation (C-5)")

        # -- the six 065a interruption forms ------------------------------
        fx.clear()
        fx.write_spine(state="running", started_at=fx.now - 100)
        fx.write_pid()
        fx.write_heartbeat()
        code, env = fx.snapshot_json()
        check("unwatched-missing-marker",
              code == EXIT_OK and env and "unwatched" in _selftest_forms(env)
              and env["recovery_action"] == "watch"
              and env["recovery_reason"] == "unwatched",
              "a running stage without a watchbeat is unwatched")

        fx.write_watchbeat(at=fx.now - 1000, window=300, run="run-1")
        code, env = fx.snapshot_json()
        check("unwatched-expired-marker",
              code == EXIT_OK and env and "unwatched" in _selftest_forms(env)
              and env["recovery_action"] == "watch",
              "a watchbeat past window + grace is the expired branch")

        fx.write_watchbeat(at=fx.now, window=300, run="run-1")
        code, env = fx.snapshot_json()
        check("unwatched-fresh-marker-negative",
              code == EXIT_OK and env and "unwatched" not in _selftest_forms(env)
              and env["recovery_action"] == "watch"
              and env["recovery_reason"] == "running",
              "a fresh watchbeat must not report unwatched")

        fx.clear()
        fx.write_spine(state="running", started_at=fx.now - 100,
                       run_id="run-1")
        fx.write_pid(pid=2147483646)  # no real process can own this pid
        fx.write_watchbeat(at=fx.now, window=300, run="run-1")
        code, env = fx.snapshot_json()
        check("dead-no-exit-record",
              code == EXIT_OK and env and env["loop_state"] == "DEAD"
              and "dead-no-exit-record" in _selftest_forms(env)
              and env["recovery_action"] == "retry",
              "a dead pid without an exit record is DEAD, never DONE")

        fx.clear()
        fx.write_spine(state="running", started_at=fx.now - 900,
                       deadline=fx.now - 100)
        fx.write_pid()
        fx.write_heartbeat()
        fx.write_watchbeat(at=fx.now, window=300, run="run-1")
        code, env = fx.snapshot_json()
        check("timeout-live-process-watch",
              code == EXIT_OK and env and env["loop_state"] == "TIMEOUT"
              and "deadline-overrun-live" in _selftest_forms(env)
              and env["recovery_action"] == "watch",
              "a live TIMEOUT must be watched, never stopped (C-49)")

        fx.clear()
        fx.write_spine(state="running", started_at=fx.now - 100,
                       run_id="run-1")
        fx.write_pid(run="run-1")
        fx.write_heartbeat(run="run-other")
        fx.write_watchbeat(at=fx.now, window=300, run="run-1")
        code, env = fx.snapshot_json()
        stale = {entry["signal"]: entry["reason"]
                 for entry in (env or {}).get("stale_signals") or []}
        check("stale-signal-excluded-without-action-change",
              code == EXIT_OK and env and stale.get("heartbeat") == "run-mismatch"
              and env["loop_state"] == "RUNNING"
              and env["recovery_action"] == "watch",
              "a foreign-run heartbeat is listed as stale, never a new action")

        fx.clear()
        fx.write_legacy_spine(state="running")
        fx.write_pid()
        fx.write_heartbeat()
        code, env = fx.snapshot_json()
        spine = (env or {}).get("spine") or {}
        check("legacy-spine-degrades",
              code == EXIT_OK and env and spine.get("schema") == "legacy"
              and spine.get("fields", {}).get("attempt") is None
              and "attempt" in spine.get("missing_fields", [])
              and env["loop_state"] == "RUNNING",
              "a legacy spine reports missing fields instead of guessing")

        # -- artifact / commit gates + C-46 rows --------------------------
        fx.clear()
        base = fx.git_base()
        check("git-fixture", base is not None,
              "git init/commit failed; commit-evidence cases cannot run")
        fx.write_artifact("tasks.md")
        fx.write_status(exit_code=0, sentinel=0)
        fx.write_log(["working"])
        fx.write_spine(state="running", started_at=fx.now - 100,
                       base_commit=base)
        code, env = fx.snapshot_json()
        check("artifacts-without-sentinel-retry",
              base is not None and code == EXIT_OK and env
              and env["loop_state"] == "INCOMPLETE"
              and "artifacts-without-completion" in _selftest_forms(env)
              and env["false_completion"] is False
              and env["recovery_action"] == "retry",
              "complete artifacts without a sentinel are never a resume")

        fx.write_status(exit_code=0, sentinel=1)
        fx.write_log(["TASKS-DONE"])
        fx.write_spine(state="running", started_at=fx.now - 100,
                       base_commit=base)
        (fx.spec / "tasks.md").unlink()  # sentinel present, artifact gone
        code, env = fx.snapshot_json()
        check("false-completion-retry",
              base is not None and code == EXIT_OK and env
              and env["false_completion"] is True
              and env["recovery_action"] == "retry"
              and env["recovery_reason"] == "false-completion"
              and "artifacts-without-completion" not in _selftest_forms(env),
              "sentinel over missing artifacts is a false completion")

        fx.write_artifact("tasks.md")
        fx.write_log(["TASKS-DONE"])
        code, env = fx.snapshot_json()
        check("done-uncommitted-resume",
              base is not None and code == EXIT_OK and env
              and env["loop_state"] == "DONE"
              and env["uncommitted_artifacts"] == ["tasks.md"]
              and env["recovery_action"] == "resume",
              "DONE with an uncommitted artifact is resumed, not verified")
        fx.git_commit("tasks: complete")
        code, env = fx.snapshot_json()
        check("done-committed-verify",
              base is not None and code == EXIT_OK and env
              and env["loop_state"] == "DONE"
              and env["evidence"]["commits"]["touching"] is True
              and env["uncommitted_artifacts"] == []
              and env["recovery_action"] == "verify"
              and env["recovery_reason"] == "done-complete",
              "DONE + commit-ready must verify")

        fx.write_spine(state="running", started_at=fx.now - 100,
                       base_commit=base, salvage="accepted")
        fx.write_log(["working"])
        code, env = fx.snapshot_json()
        check("salvage-incomplete-no-resume",
              base is not None and code == EXIT_OK and env
              and env["recovery_action"] == "retry"
              and env["recovery_reason"] == "salvage-not-recorded",
              "an incomplete salvage record never resumes")

        fx.write_spine(state="running", started_at=fx.now - 100,
                       base_commit=base, attempt=1, retry_limit=2,
                       salvage="accepted",
                       salvage_evidence="notes/salvage.md",
                       salvage_at="2026-10-21T10:00:00Z")
        code, env = fx.snapshot_json()
        check("salvage-complete-resume",
              base is not None and code == EXIT_OK and env
              and env["recovery_action"] == "resume",
              "a complete salvage record allows a resume")

        fx.write_spine(state="running", started_at=fx.now - 100,
                       base_commit=base, attempt=2, retry_limit=2)
        fx.write_status(exit_code=1, sentinel=0)
        fx.write_log(["working"])
        code, env = fx.snapshot_json()
        check("attempt-limit-forces-stop",
              base is not None and code == EXIT_OK and env
              and env["recovery_action"] == "stop"
              and env["recovery_reason"] == "attempts-exhausted",
              "attempt >= retry_limit rewrites retry to stop (C-47)")

        fx.write_spine(state="stalled", started_at=fx.now - 100,
                       base_commit=base, attempt=2, retry_limit=2)
        fx.write_status(exit_code=0, sentinel=1)
        fx.write_log(["TASKS-DONE"])
        code, env = fx.snapshot_json()
        check("attempt-limit-relabels-stop",
              base is not None and code == EXIT_OK and env
              and env["loop_state"] == "STALLED"
              and env["recovery_action"] == "stop"
              and env["recovery_reason"] == "attempts-exhausted",
              "C-47 lists stop among the rewritten candidates, so row 11's "
              "stalled-handoff is relabelled at the limit")

        fx.write_spine(state="stalled", started_at=fx.now - 100,
                       base_commit=base)
        fx.write_status(exit_code=0, sentinel=1)
        fx.write_log(["TASKS-DONE"])
        code, env = fx.snapshot_json()
        check("stalled-with-complete-artifacts-stop",
              base is not None and code == EXIT_OK and env
              and env["loop_state"] == "STALLED"
              and env["recovery_action"] == "stop"
              and env["recovery_reason"] == "stalled-handoff",
              "rows 8-10 must not re-judge STALLED (C-46 row 11)")

        fx.write_spine(state="running", started_at=fx.now - 100,
                       base_commit=None)
        fx.write_status(exit_code=0, sentinel=1)
        fx.write_log(["TASKS-DONE"])
        code, env = fx.snapshot_json()
        check("done-unknown-baseline-verify",
              code == EXIT_OK and env
              and env["evidence"]["commits"]["value_state"] == "unknown"
              and env["loop_state"] == "DONE"
              and env["recovery_action"] == "verify"
              and env["recovery_reason"] == "commit-baseline-unknown",
              "only a DONE state may verify on an unknown baseline")

        # -- determinism ---------------------------------------------------
        fx.write_spine(state="running", started_at=fx.now - 100,
                       base_commit=base)
        first_code, first = fx.snapshot_json()
        second_code, second = fx.snapshot_json()
        check("deterministic-except-evaluated-at",
              first_code == second_code == EXIT_OK and first and second
              and {k: v for k, v in first.items() if k != "evaluated_at"}
              == {k: v for k, v in second.items() if k != "evaluated_at"},
              "two runs of the same input may differ only in evaluated_at")

        # -- probe shapes and rejections ----------------------------------
        probe_a = {
            "schema_version": 1,
            "line_id": fx.line,
            "watch_verdict": {
                "present": True, "status": "present", "value_state": "known",
                "verdict": "STALLED", "reason": "stalled", "exit_code": 13,
                "attribution": "own", "detail": None,
            },
            "evidence": {
                "evidence_source": "probe",
                "pid": {"status": "missing", "value_state": "na", "path": None},
                "status": {"status": "missing", "value_state": "na",
                           "path": None},
                "log": {"status": "missing", "value_state": "na", "path": None},
                "heartbeat": {"status": "missing", "value_state": "na",
                              "path": None},
                "watchbeat": {"status": "missing", "value_state": "na",
                              "path": None},
                "hook": {"status": "na", "value_state": "na", "path": None},
                "artifacts": {"status": "missing", "value_state": "na",
                              "stage": None, "complete": None,
                              "commit_required": None,
                              "no_change_allowed": None, "items": []},
                "commits": {"status": "missing", "value_state": "na",
                            "base": None, "pathspec": [], "commits": [],
                            "touching": None},
            },
        }
        probe_a_path = fx.root / "probe-a.json"
        fx.write(probe_a_path, json.dumps(probe_a))
        code, env = fx.probe_json(probe_a_path)
        check("probe-shape-a-verdict-verbatim",
              code == EXIT_OK and env
              and env["evidence"]["evidence_source"] == "probe"
              and env["paths"]["probe"] == str(probe_a_path)
              and env["verdict_source"] == "watcher"
              and env["loop_state"] == "STALLED"
              and env["recovery_action"] == "stop",
              "probe shape (a) consumes the watcher verdict verbatim")

        probe_b_path = fx.root / "probe-b.json"
        fx.write(probe_b_path, json.dumps({"schema_version": 1,
                                           "reachable": False,
                                           "reason": "ssh-255"}))
        code, env = fx.probe_json(probe_b_path)
        missing_everywhere = env is not None and all(
            env["evidence"][key]["status"] == "missing"
            for key in ("pid", "status", "log", "heartbeat", "watchbeat",
                        "artifacts", "commits"))
        check("probe-shape-b-unreachable",
              code == EXIT_OK and env and env["loop_state"] == "STALLED"
              and env["loop_state_reason"] == "remote-unreachable"
              and env["recovery_action"] == "stop"
              and "remote-unreachable" in _selftest_forms(env)
              and missing_everywhere,
              "probe shape (b) is STALLED + remote-unreachable + stop")

        fx.write(fx.root / "probe-bad.json", "{not json")
        bad_schema = fx.root / "probe-schema.json"
        fx.write(bad_schema, json.dumps({"schema_version": 2,
                                         "watch_verdict": {},
                                         "evidence": {}}))
        reachable = fx.root / "probe-reachable.json"
        fx.write(reachable, json.dumps({"schema_version": 1,
                                        "reachable": True, "reason": "x"}))
        mismatch = fx.root / "probe-line.json"
        fx.write(mismatch, json.dumps({"schema_version": 1, "line_id": "other",
                                       "watch_verdict": {},
                                       "evidence": {}}))
        rejections = {
            "unparseable": fx.root / "probe-bad.json",
            "wrong-schema": bad_schema,
            "reachable-true": reachable,
            "line-mismatch": mismatch,
            "unreadable": fx.root / "probe-absent.json",
        }
        for label, probe_path in sorted(rejections.items()):
            proc = fx.run(["--action", "snapshot", "--line-id", fx.line,
                           "--probe", str(probe_path)])
            check("probe-reject-%s" % label, proc.returncode == EXIT_USAGE,
                  "expected exit 2, got %d" % proc.returncode)
        proc = fx.run(["--action", "snapshot", "--line-id", fx.line,
                       "--probe", str(probe_a_path),
                       "--spine", str(fx.spine_path)])
        check("probe-local-path-mutex", proc.returncode == EXIT_USAGE,
              "--probe together with --spine must exit 2 (C-13)")

        # -- recover key paths (C-67): dry-run zero write, salvage gate,
        #    retry isolation, stop handoff, watch refresh and lock
        #    contention/--break-lock; each fixture is its own temp subtree so
        #    no real process or network is used.
        def recover_fixture(label):
            fixture = _SelfTestFixture(Path(tmp) / ("recover-" + label))
            fixture.now = now_epoch()
            return fixture

        def write_recover_spine(fixture, *, state="running", attempt=1,
                                retry_limit=3, base_commit=None,
                                run_id="run-1"):
            lines = [
                "# Loop State Spine — %s" % fixture.line, "",
                "<!-- loop-state:begin -->",
                "spine_schema: v1",
                "spine_state: %s" % state,
                "spine_stage: %s" % fixture.stage,
                "spine_attempt: %d" % attempt,
                "spine_retry_limit: %d" % retry_limit,
                "spine_run_id: %s" % run_id,
            ]
            if state == "running":
                lines += [
                    "spine_stage_started_at: %d" % (fixture.now - 100),
                    "spine_stage_deadline_epoch: %d" % (fixture.now + 3600),
                    "spine_pid_path: %s" % fixture.signal_path("pid"),
                    "spine_status_path: %s" % fixture.signal_path("status"),
                    "spine_log_path: %s" % fixture.signal_path("log"),
                    "spine_heartbeat_path: %s"
                    % fixture.signal_path("heartbeat"),
                ]
            if base_commit:
                lines.append("spine_stage_base_commit: %s" % base_commit)
            lines += ["<!-- loop-state:end -->", ""]
            fixture.write(fixture.spine_path, "\n".join(lines))

        def recover_run(fixture, *extra):
            argv = ["--action", "recover", "--line-id", fixture.line,
                    "--stage", fixture.stage,
                    "--state-dir", str(fixture.state),
                    "--spec-dir", str(fixture.spec),
                    "--repo", str(fixture.repo),
                    "--spine", str(fixture.spine_path),
                    "--watch-script", str(fixture.root / "no-such-watch.sh"),
                    "--start-grace", "0", "--deadline-grace", "0",
                    "--heartbeat-max-age", "3600"]
            return fixture.run(argv + [str(item) for item in extra])

        def recover_json(proc):
            try:
                return json.loads(proc.stdout)
            except ValueError:
                return {}

        # dry-run zero write: resume plan is reported, nothing is written
        f_dry = recover_fixture("dry")
        base_dry = f_dry.git_base()
        f_dry.write_artifact("tasks.md")
        f_dry.write_status(exit_code=0, sentinel=1, run="run-1")
        f_dry.write_log(["working", "TASKS-DONE"])
        write_recover_spine(f_dry, attempt=1, base_commit=base_dry)
        state_before = sorted(p.name for p in f_dry.state.iterdir())
        spine_before = f_dry.spine_path.read_bytes()
        proc = recover_run(f_dry)
        env = recover_json(proc)
        check("recover-dry-run-zero-write",
              proc.returncode == EXIT_OK
              and env.get("result") == "dry-run"
              and env.get("applied") is False
              and env.get("action") == "resume"
              and isinstance(env.get("steps"), list) and env["steps"]
              and sorted(p.name for p in f_dry.state.iterdir())
              == state_before
              and f_dry.spine_path.read_bytes() == spine_before,
              "recover dry-run must report a plan and write nothing")

        # salvage gate: complete artifacts without sentinel stay retry
        f_sal = recover_fixture("salvage")
        base_sal = f_sal.git_base()
        f_sal.write_artifact("tasks.md")
        f_sal.write_status(exit_code=0, sentinel=0, run="run-1")
        f_sal.write_log(["working"])
        write_recover_spine(f_sal, attempt=1, base_commit=base_sal)
        proc = recover_run(f_sal)
        env = recover_json(proc)
        check("recover-salvage-gate",
              proc.returncode == EXIT_OK
              and env.get("action") == "retry"
              and env.get("reason") == "salvage-not-recorded"
              and env.get("requires_salvage") is True
              and env.get("result") == "dry-run",
              "missing sentinel and no salvage record must retry, not resume")

        # retry isolation: carriers move into attempts/<attempt>-<run>-<epoch>
        f_retry = recover_fixture("retry")
        base_retry = f_retry.git_base()
        f_retry.write_status(exit_code=1, sentinel=0, run="run-1")
        f_retry.write_pid(pid=2147483646, start="424242", run="run-1")
        f_retry.write_heartbeat(run="run-1")
        f_retry.write(f_retry.state / ("hook-event-%s.json" % f_retry.stage),
                      "event=hook\n")
        f_retry.write_watchbeat(run="run-1")
        f_retry.write_log(["working"])
        write_recover_spine(f_retry, attempt=1, base_commit=base_retry)
        cargo = ["status", "pid", "heartbeat",
                 "hook-event-%s.json" % f_retry.stage, "watchbeat"]
        proc = recover_run(f_retry, "--apply")
        env = recover_json(proc)
        attempts = f_retry.state / "attempts"
        iso_dirs = ([p for p in attempts.iterdir() if p.is_dir()]
                    if attempts.is_dir() else [])
        spine_text = f_retry.spine_path.read_text(encoding="utf-8")
        check("recover-retry-isolation",
              proc.returncode == EXIT_OK
              and env.get("action") == "retry"
              and env.get("result") == "applied"
              and set(env.get("moved") or []) == set(cargo)
              and env.get("remaining") == []
              and len(iso_dirs) == 1
              and all((iso_dirs[0] / name).exists()
                      for name in (
                          "status-%s-%s" % (f_retry.line, f_retry.stage),
                          "pid-%s-%s" % (f_retry.line, f_retry.stage),
                          "heartbeat-%s-%s.log" % (f_retry.line, f_retry.stage),
                          "hook-event-%s.json" % f_retry.stage,
                          "watchbeat-%s-%s" % (f_retry.line, f_retry.stage)))
              and "spine_state: retrying" in spine_text
              and "spine_attempt: 2" in spine_text
              and "spine_recovery_result: applied" in spine_text,
              "retry must isolate old carriers and write retrying/attempt+1")

        # stop handoff: stalled spine + unique handoff with process_action=none
        f_stop = recover_fixture("stop")
        f_stop.git_base()
        f_stop.write_status(exit_code=1, sentinel=0, run="run-1")
        f_stop.write_log(["working"])
        write_recover_spine(f_stop, attempt=2, retry_limit=2)
        proc = recover_run(f_stop, "--apply")
        env = recover_json(proc)
        handoff = env.get("detail", {}).get("handoff")
        handoff_text = (Path(handoff).read_text(encoding="utf-8")
                        if handoff and Path(handoff).is_file() else "")
        spine_text = f_stop.spine_path.read_text(encoding="utf-8")
        check("recover-stop-handoff",
              proc.returncode == EXIT_OK
              and env.get("action") == "stop"
              and env.get("result") == "applied"
              and bool(handoff) and "process_action=none" in handoff_text
              and "derived=true" in handoff_text
              and "spine_state: stalled" in spine_text
              and "spine_recovery_action: stop" in spine_text
              and "spine_handoff_path:" in spine_text,
              "stop must write stalled spine and a handoff with no process "
              "action")

        # watch refresh: only the watchbeat marker is refreshed
        f_watch = recover_fixture("watch")
        f_watch.write_pid(run="run-1")
        f_watch.write_heartbeat(run="run-1")
        write_recover_spine(f_watch, attempt=1)
        proc = recover_run(f_watch, "--apply", "--window", "200")
        env = recover_json(proc)
        marker = f_watch.signal_path("watchbeat")
        marker_text = (marker.read_text(encoding="utf-8")
                       if marker.is_file() else "")
        repeat = recover_run(f_watch, "--apply", "--window", "200")
        renv = recover_json(repeat)
        check("recover-watch-refresh",
              proc.returncode == EXIT_OK
              and env.get("action") == "watch"
              and env.get("result") == "applied"
              and "event=watch-return" in marker_text
              and "window=200" in marker_text
              and repeat.returncode == EXIT_OK
              and renv.get("result") == "already-applied",
              "watch --apply refreshes only watchbeat (watch-return) and "
              "repeats as already-applied")

        # lock contention and --break-lock (stale lock is moved, not unlinked)
        f_lock = recover_fixture("lock")
        f_lock.git_base()
        f_lock.write_status(exit_code=1, sentinel=0, run="run-1")
        f_lock.write_log(["working"])
        write_recover_spine(f_lock, attempt=2, retry_limit=2)
        lock_path = f_lock.state / ("recover-%s.lock" % f_lock.line)
        holder = build_lock_holder("other-run", "stop", f_lock.stage,
                                   at=now_epoch())
        f_lock.write(lock_path, json.dumps(holder))
        lock_bytes = lock_path.read_bytes()
        spine_before_lock = f_lock.spine_path.read_bytes()
        proc = recover_run(f_lock, "--apply", "--lock-wait", "0.1")
        env = recover_json(proc)
        locked_ok = (proc.returncode == EXIT_REFUSED
                     and env.get("result") == "locked"
                     and env.get("applied") is False
                     and bool(env.get("detail", {}).get("holder"))
                     and lock_path.read_bytes() == lock_bytes
                     and f_lock.spine_path.read_bytes() == spine_before_lock)
        proc = recover_run(f_lock, "--apply", "--lock-wait", "0.1",
                           "--break-lock")
        env = recover_json(proc)
        attempts = f_lock.state / "attempts"
        lock_dirs = ([p for p in attempts.iterdir()
                      if p.is_dir() and p.name.startswith("lock-")]
                     if attempts.is_dir() else [])
        check("recover-lock-contention-break-lock",
              locked_ok
              and proc.returncode == EXIT_OK
              and env.get("action") == "stop"
              and env.get("result") == "applied"
              and not lock_path.exists()
              and len(lock_dirs) == 1
              and (lock_dirs[0] / lock_path.name).read_bytes() == lock_bytes,
              "a held lock returns locked; --break-lock moves it and retries")

    print("SELF-TEST: %d passed, %d failed" % (passed, failed))
    sys.exit(EXIT_OK if failed == 0 else EXIT_REFUSED)


# ---------------------------------------------------------------------------
# recover — recovery program (contracts/recovery-program.contract.md C-17..C-48)
# ---------------------------------------------------------------------------

PLACEHOLDER_RUN = "run-unknown"
DEFAULT_LOCK_WAIT = 2.0


def recover_lock_path(state_dir, line_id):
    return Path(state_dir) / ("recover-%s.lock" % line_id)


def build_lock_holder(run_id, action, stage, pid=None, start=None, at=None):
    pid = os.getpid() if pid is None else int(pid)
    if start is None:
        token = process_start_token(pid)
        start = str(token) if token is not None else ""
    return {
        "pid": pid,
        "start": start,
        "run_id": run_id,
        "at": now_epoch() if at is None else int(at),
        "action": action,
        "stage": stage,
    }


def read_lock_holder(lock_path):
    try:
        text = Path(lock_path).read_text(encoding="utf-8")
    except OSError:
        return {"path": str(lock_path), "unreadable": True}
    try:
        parsed = json.loads(text)
    except ValueError:
        return {"path": str(lock_path), "unreadable": True}
    if not isinstance(parsed, dict):
        return {"path": str(lock_path), "unreadable": True}
    return parsed


def try_create_lock(lock_path, holder):
    try:
        fd = os.open(str(lock_path), os.O_CREAT | os.O_EXCL | os.O_WRONLY,
                     0o644)
    except FileExistsError:
        return False
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(holder, ensure_ascii=False) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(str(lock_path), 0o644)
    except OSError:
        try:
            os.unlink(str(lock_path))
        except OSError:
            pass
        raise
    return True


def release_own_lock(lock_path, holder):
    path = Path(lock_path)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return False
    try:
        current = json.loads(text)
    except ValueError:
        return False
    if not isinstance(current, dict):
        return False
    for key in ("pid", "start", "run_id"):
        if str(current.get(key)) != str((holder or {}).get(key)):
            return False
    try:
        os.unlink(str(path))
    except OSError:
        return False
    return True


def unique_lock_break_dir(state_dir, line_id, epoch):
    attempts = Path(state_dir) / "attempts"
    attempts.mkdir(parents=True, exist_ok=True)
    base = "lock-%d-%s" % (int(epoch), line_id)
    suffix = 0
    while True:
        name = base if suffix == 0 else "%s-%d" % (base, suffix)
        candidate = attempts / name
        try:
            candidate.mkdir()
            return candidate
        except FileExistsError:
            suffix += 1


def break_stale_lock(lock_path, state_dir, line_id):
    target_dir = unique_lock_break_dir(state_dir, line_id, now_epoch())
    target = target_dir / Path(lock_path).name
    os.replace(str(lock_path), str(target))
    return target


def acquire_recover_lock(lock_path, holder, wait_seconds, break_lock=False,
                         state_dir=None, line_id=None):
    deadline = time.monotonic() + max(0.0, float(wait_seconds or 0.0))
    broken = False
    while True:
        if try_create_lock(lock_path, holder):
            return True, None
        if break_lock and not broken:
            try:
                break_stale_lock(lock_path,
                                 state_dir or Path(lock_path).parent,
                                 line_id or "")
            except OSError:
                pass
            broken = True
            continue
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            return False, read_lock_holder(lock_path)
        time.sleep(min(0.05, remaining))


def recovery_flag_used(args):
    return bool(args.apply or args.salvage or args.evidence
                or args.window is not None or args.lock_wait is not None
                or args.break_lock)


def validate_recover_flags(args):
    if args.lock_wait is not None:
        if not (args.lock_wait >= 0) or args.lock_wait == float("inf"):
            fail_usage("--lock-wait must be a non-negative finite number (exit 2)")
    if args.window is not None and args.window <= 0:
        fail_usage("--window must be a positive integer (exit 2)")
    evidence = list(args.evidence or [])
    if args.salvage and not evidence:
        fail_usage("--salvage requires at least one --evidence <ref> (exit 2)")
    if evidence and not args.salvage:
        fail_usage("--evidence is only valid together with --salvage (exit 2)")
    if args.break_lock and not args.apply:
        fail_usage("--break-lock requires --apply (exit 2)")


def evaluate_snapshot_for_recover(args):
    cmd = [sys.executable, os.path.abspath(__file__),
           "--action", "snapshot", "--line-id", args.line_id]
    for flag, value in (
        ("--stage", args.stage),
        ("--state-dir", args.state_dir),
        ("--spec-dir", args.spec_dir),
        ("--repo", args.repo),
        ("--spine", args.spine),
        ("--probe", args.probe),
        ("--watch-script", args.watch_script),
        ("--start-grace", args.start_grace),
        ("--deadline-grace", args.deadline_grace),
        ("--heartbeat-max-age", args.heartbeat_max_age),
        ("--retry-limit", args.retry_limit),
    ):
        if value is not None:
            cmd += [flag, str(value)]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    except (OSError, subprocess.SubprocessError) as exc:
        fail_usage("recover snapshot evaluation failed: %s (exit 2)" % exc)
    if proc.returncode != 0:
        fail_usage("recover snapshot evaluation failed with exit %d: %s"
                   % (proc.returncode, (proc.stderr or "").strip()))
    try:
        snapshot = json.loads(proc.stdout)
    except ValueError:
        fail_usage("recover snapshot evaluation returned unparseable output (exit 2)")
    if not isinstance(snapshot, dict) or "recovery_action" not in snapshot:
        fail_usage("recover snapshot evaluation returned no envelope (exit 2)")
    return snapshot


def read_spine_fields_map(spine_path):
    if not spine_path:
        return {}
    text = read_text_if_present(Path(spine_path))
    if text is None:
        return {}
    body = fence_body(text)
    return parse_spine_pairs(body if body is not None else text)


def snapshot_log_anomaly(snapshot):
    log = ((snapshot.get("evidence") or {}).get("log") or {})
    if log.get("anomaly"):
        return True
    last_line = log.get("last_line")
    return bool(isinstance(last_line, str)
                and last_line.lstrip().startswith("ANOMALY:"))


def salvage_evidence_locatable(refs, spec_dir, repo):
    locatable = []
    for ref in refs or []:
        if not isinstance(ref, str) or not ref:
            continue
        path = Path(ref).expanduser()
        if path.is_absolute():
            if path.exists():
                locatable.append(ref)
            continue
        candidates = []
        if spec_dir:
            candidates.append(Path(spec_dir) / ref)
        if repo:
            candidates.append(Path(repo) / ref)
        if any(candidate.exists() for candidate in candidates):
            locatable.append(ref)
    return locatable


def valid_run_id(run_id):
    if not isinstance(run_id, str):
        return False
    value = run_id.strip()
    return bool(value) and value != PLACEHOLDER_RUN


def snapshot_pid_alive(snapshot):
    stale = {entry.get("signal")
             for entry in snapshot.get("stale_signals") or []}
    if "pid" in stale:
        return None
    pid_signal = (snapshot.get("evidence") or {}).get("pid") or {}
    return pid_signal.get("alive")


def stop_requires_explicit_decision(action, loop_state, pid_alive, reason):
    if action != "stop":
        return False
    if loop_state == "TIMEOUT" and pid_alive is True:
        return True
    return reason == "stale-unisolated"


def resume_candidate_allowed(rel, stage):
    """C-27: a resume candidate must be a stage-owned relative artifact path."""
    if not isinstance(rel, str) or not rel:
        return False
    if rel.startswith("/") or Path(rel).is_absolute():
        return False
    parts = Path(rel).parts
    if ".." in parts:
        return False
    normalized = posix_norm(rel)
    if normalized.startswith("..") or normalized.startswith("/"):
        return False
    entry = STAGE_ARTIFACTS.get(stage) or {}
    allowed = list(entry.get("artifacts") or []) + list(entry.get("owned_paths") or [])
    for item in allowed:
        if item.endswith("/"):
            base = item.rstrip("/")
            if normalized == base or normalized.startswith(base + "/"):
                return True
        elif normalized == item:
            return True
    return False


def posix_norm(rel):
    parts = []
    for part in str(rel).replace("\\", "/").split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if parts:
                parts.pop()
            else:
                return "../" + part
            continue
        parts.append(part)
    return "/".join(parts)


def recover_context_ok(state_dir, stage, spine_path, repo=None, spec_dir=None,
                       need_repo=False):
    if not state_dir or not stage or not spine_path:
        return False
    if need_repo:
        if not repo or not spec_dir:
            return False
        repo_path = Path(repo)
        spec_path_obj = Path(spec_dir)
        if not repo_path.is_dir() or not spec_path_obj.is_dir():
            return False
        try:
            spec_path_obj.resolve().relative_to(repo_path.resolve())
        except (ValueError, OSError):
            return False
    return True


def expand_resume_paths(candidates, stage, spec_dir, repo):
    """C-27: validate candidates against the stage map and resolve explicit
    repo-relative paths (directory artifacts expand to git-reported
    uncommitted existing files). Returns (paths, refusal_reason)."""
    repo_path = Path(repo).resolve()
    spec_resolved = Path(spec_dir).resolve()
    try:
        spec_rel = spec_resolved.relative_to(repo_path)
    except (ValueError, OSError):
        return None, "missing-context"
    explicit = []
    for rel in candidates or []:
        if not resume_candidate_allowed(rel, stage):
            return None, "path-out-of-stage"
        target = spec_resolved / rel
        if rel.endswith("/") or target.is_dir():
            dir_repo_rel = (spec_rel / rel).as_posix()
            proc = git_run(repo_path, ["status", "--porcelain",
                                       "--untracked-files=all", "--",
                                       dir_repo_rel])
            if proc is None or proc.returncode != 0:
                return None, "failed"
            for line in proc.stdout.splitlines():
                if not line.strip():
                    continue
                path_part = line[3:]
                if " -> " in path_part:
                    path_part = path_part.split(" -> ", 1)[1]
                path_part = path_part.strip().strip('"')
                full = repo_path / path_part
                if full.is_file():
                    explicit.append(path_part)
        else:
            full = repo_path / (spec_rel / rel)
            if full.exists():
                explicit.append((spec_rel / rel).as_posix())
    seen = set()
    deduped = []
    for path in explicit:
        if path not in seen:
            seen.add(path)
            deduped.append(path)
    return deduped, None


def repo_unmerged_entries(repo):
    proc = git_run(repo, ["ls-files", "-u"])
    if proc is None or proc.returncode != 0:
        return None
    return bool((proc.stdout or "").strip())


def implement_uncommitted_code(repo):
    proc = git_run(repo, ["status", "--porcelain", "--"] + list(IMPLEMENT_CODE_PATHSPEC))
    if proc is None or proc.returncode != 0:
        return None
    return bool((proc.stdout or "").strip())


def find_gitignore_gate(repo):
    candidates = []
    if repo:
        candidates.append(Path(repo) / ".specify" / "scripts" / "python"
                          / "gitignore-gate.py")
    for parent in Path(__file__).resolve().parents:
        candidates.append(parent / ".specify" / "scripts" / "python"
                          / "gitignore-gate.py")
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def gitignore_gate_classify(repo, paths):
    gate = find_gitignore_gate(repo)
    if gate is None:
        return True
    cmd = [sys.executable, str(gate), "classify"]
    for path in paths:
        cmd += ["--intended", path]
    cmd += ["--"] + list(paths)
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True,
                              cwd=str(repo), timeout=120)
    except (OSError, subprocess.SubprocessError):
        return False
    return proc.returncode == 0


def isolation_target(state_dir, attempt, run_id, epoch):
    attempts = Path(state_dir) / "attempts"
    base = attempts / ("%d-%s-%d" % (int(attempt), run_id, int(epoch)))
    if not base.exists():
        return base
    suffix = 1
    while True:
        candidate = attempts / ("%d-%s-%d-%d" % (int(attempt), run_id,
                                                 int(epoch), suffix))
        if not candidate.exists():
            return candidate
        suffix += 1


def create_isolation_dir(state_dir, attempt, run_id, epoch):
    attempts = Path(state_dir) / "attempts"
    attempts.mkdir(parents=True, exist_ok=True)
    suffix = 0
    while True:
        name = ("%d-%s-%d" % (int(attempt), run_id, int(epoch))
                + ("" if suffix == 0 else "-%d" % suffix))
        candidate = attempts / name
        try:
            candidate.mkdir()
            return candidate
        except FileExistsError:
            suffix += 1


def retry_carrier_specs(state_dir, line_id, stage):
    fp = four_piece_paths(Path(state_dir), line_id, stage)
    specs = [
        ("status", fp.get("status")),
        ("pid", fp.get("pid")),
        ("heartbeat", fp.get("heartbeat")),
        ("hook-event-%s.json" % stage,
         Path(state_dir) / ("hook-event-%s.json" % stage)),
        ("watchbeat", fp.get("watchbeat")),
    ]
    return [(name, path) for name, path in specs if path is not None]


def carrier_attribution(path, run_id):
    tokens = parse_space_envelope(read_text_if_present(Path(path)) or "")
    if tokens.get("run") == run_id:
        return "own"
    if "run" not in tokens:
        return "legacy-stale"
    return "foreign"


def retry_move_carriers(carriers, iso_dir):
    """Move each existing carrier into iso_dir with os.replace; stop issuing
    moves after the first failure and report moved / remaining / error."""
    moved = []
    remaining = []
    error = None
    for name, src in carriers:
        src_path = Path(src)
        if not src_path.exists():
            continue
        if error is not None:
            remaining.append(name)
            continue
        try:
            os.replace(str(src_path), str(Path(iso_dir) / src_path.name))
            moved.append(name)
        except OSError as exc:
            error = str(exc)
            remaining.append(name)
    return moved, remaining, error


def unique_handoff_path(state_dir, line_id, epoch, avoid=None):
    state_path = Path(state_dir)
    base = state_path / ("handoff-%s-%d.md" % (line_id, int(epoch)))
    candidates = [base]
    suffix = 1
    while True:
        if not base.exists() and (not avoid or str(base) != str(avoid)):
            return base
        candidate = state_path / ("handoff-%s-%d-%d.md"
                                  % (line_id, int(epoch), suffix))
        if not candidate.exists() and (not avoid or str(candidate) != str(avoid)):
            return candidate
        suffix += 1
        candidates.append(candidate)


def _handoff_fmt(value):
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def build_handoff_text(snapshot, args, reason):
    paths = snapshot.get("paths") or {}
    evidence = snapshot.get("evidence") or {}
    spine = snapshot.get("spine") or {}
    stage = snapshot.get("stage")
    forms = [item.get("form") for item in snapshot.get("interruptions") or []]

    def four(name):
        return (evidence.get(name) or {}).get("path")

    watcher = snapshot.get("watch_verdict") or {}
    if watcher.get("present") is True:
        verdict = watcher.get("verdict")
        rc = watcher.get("exit_code")
        watch_reason = watcher.get("reason")
    else:
        verdict = rc = watch_reason = None
    pid_signal = evidence.get("pid") or {}
    pid_val = pid_signal.get("pid") if pid_signal.get("status") == "present" else None
    heartbeat = evidence.get("heartbeat") or {}
    hb_val = heartbeat.get("at") if heartbeat.get("status") == "present" else None
    deadline = spine_field(spine, "stage_deadline_epoch")
    grace = (snapshot.get("thresholds") or {}).get("deadline_grace")
    grace_expired = None
    if isinstance(deadline, int) and isinstance(grace, int):
        grace_expired = bool(now_epoch() >= deadline + grace)
    artifacts = evidence.get("artifacts") or {}
    artifact_desc = ", ".join(
        "%s (%s)" % (item.get("path"), item.get("status"))
        for item in artifacts.get("items") or []) or "none"
    commits = (evidence.get("commits") or {}).get("commits") or []
    commit_desc = ", ".join(
        "%s %s" % (item.get("sha"), item.get("subject"))
        for item in commits) or "none"
    lines = [
        "# Stop Handoff — %s — %s" % (args.line_id, reason),
        "",
        "## What was found",
        "- loop_state: %s" % _handoff_fmt(snapshot.get("loop_state")),
        "- recovery_reason: %s" % _handoff_fmt(reason),
        "- line_id: %s" % args.line_id,
        "- stage: %s" % _handoff_fmt(stage),
        "- run_id: %s" % _handoff_fmt(snapshot.get("run_id")),
        "- interruptions: %s" % (", ".join(f for f in forms if f) or "none"),
        "",
        "## Why it is heavy",
        "- root cause class: %s" % reason,
        "- derived=true",
        "",
        "## Intermediates (all locatable)",
        "- spine: %s" % _handoff_fmt(paths.get("spine")),
        "- pid: %s" % _handoff_fmt(four("pid")),
        "- status: %s" % _handoff_fmt(four("status")),
        "- log: %s" % _handoff_fmt(four("log")),
        "- heartbeat: %s" % _handoff_fmt(four("heartbeat")),
        "- watchbeat: %s" % _handoff_fmt(four("watchbeat")),
        "- artifacts: %s" % artifact_desc,
        "- commits: %s" % commit_desc,
        "",
        "## Dispositions (choose at most one)",
        "1. inspect the intermediates and resume the stage manually",
        "2. write the state spine reentry-required and re-dispatch",
        "3. leave the line stopped and archive the evidence",
        "",
        "## Watcher snapshot",
        "- verdict: %s" % _handoff_fmt(verdict),
        "- pid: %s" % _handoff_fmt(pid_val),
        "- heartbeat: %s" % _handoff_fmt(hb_val),
        "- rc: %s" % _handoff_fmt(rc),
        "- reason: %s" % _handoff_fmt(watch_reason),
        "- grace_expired: %s" % _handoff_fmt(grace_expired),
        "process_action=none",
        "",
    ]
    return "\n".join(lines)


def build_recover_envelope(snapshot, args, action, reason, result, steps,
                           detail, requires_salvage, requires_explicit_decision,
                           moved=None, remaining=None):
    paths = snapshot.get("paths") or {}
    return {
        "schema_version": SCHEMA_VERSION,
        "operation": "recover",
        "action": action,
        "applied": result == "applied",
        "result": result,
        "steps": list(steps or []),
        "reason": reason,
        "detail": detail or {},
        "requires_salvage": bool(requires_salvage),
        "requires_explicit_decision": bool(requires_explicit_decision),
        "decision": snapshot.get("recovery_decision") or {
            "action": snapshot.get("recovery_action"),
            "reason": snapshot.get("recovery_reason"),
            "preconditions": [],
            "blocked_by": [],
        },
        "line_id": args.line_id,
        "run_id": snapshot.get("run_id"),
        "stage": snapshot.get("stage"),
        "spine_path": paths.get("spine"),
        "state_dir": paths.get("state_dir"),
        "moved": list(moved or []),
        "remaining": list(remaining or []),
    }


def recover_exit_code(result):
    if result in ("dry-run", "applied", "already-applied"):
        return EXIT_OK
    return EXIT_REFUSED


def emit_recover(args, envelope):
    content = json.dumps(envelope, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        atomic_write(Path(args.out).expanduser(), content)
    sys.stdout.write(content)
    sys.exit(recover_exit_code(envelope["result"]))


def recovery_attempt_text(attempt):
    """C-37: `spine_recovery_attempt` is always a decimal numeric string."""
    if isinstance(attempt, int) and not isinstance(attempt, bool):
        return str(attempt)
    return "0"


def spine_write_safe(spine_path, updates):
    if not spine_path:
        return False
    try:
        write_spine_fields(spine_path, updates)
        return True
    except (OSError, ValueError):
        return False


def do_recover(args, parser):
    validate_recover_flags(args)

    def derive_plan(snapshot):
        paths = snapshot.get("paths") or {}
        decision = snapshot.get("recovery_decision") or {}
        pre_action = snapshot.get("recovery_action")
        pre_reason = snapshot.get("recovery_reason")
        action = pre_action
        reason = pre_reason
        detail = {}
        stage = snapshot.get("stage")
        run_id = snapshot.get("run_id")
        spine_path = paths.get("spine")
        state_dir = paths.get("state_dir")
        spec_dir = paths.get("spec_dir")
        repo = paths.get("repo")
        spine_obj = snapshot.get("spine") or {}
        attempt_raw = spine_field(spine_obj, "attempt")
        attempt = attempt_raw if isinstance(attempt_raw, int) else None
        log_anomaly = snapshot_log_anomaly(snapshot)
        salvage_refs = list(args.evidence or [])

        requires_salvage = bool(
            pre_action == "retry" and pre_reason == "salvage-not-recorded"
            and not salvage_record_complete(spine_obj))

        # C-29: implement special case (uncommitted code/test paths never commit).
        if action == "resume" and stage == "implement" and repo:
            code_dirty = implement_uncommitted_code(repo)
            if code_dirty:
                action = "retry"
                reason = "implement-code-uncommitted"
                detail["rewritten_from"] = "resume"
                detail["original_reason"] = pre_reason
                requires_salvage = False

        # C-28/C-48: resume preconditions with unknown attempt downgrade reason.
        if action == "retry" and "attempt-unknown" in (decision.get("blocked_by") or []):
            reason = "attempt-unknown"
        if action == "resume" and attempt is None:
            action = "retry"
            reason = "attempt-unknown"
            detail.setdefault("rewritten_from", "resume")

        # C-30: --salvage legality and reclassification.
        if args.salvage:
            if action == "resume":
                pass
            elif action == "retry" and reason == "salvage-not-recorded" \
                    and not log_anomaly:
                action = "resume"
                reason = "salvage-accepted"
                detail["rewritten_from"] = "retry"
                detail["original_reason"] = "salvage-not-recorded"
                requires_salvage = False
                if stage == "implement" and repo and implement_uncommitted_code(repo):
                    action = "retry"
                    reason = "implement-code-uncommitted"
                    detail["rewritten_from"] = "resume"
            else:
                fail_usage("--salvage is only legal when the adjudicated action "
                           "is resume (exit 2)")

        # C-28/C-48: re-run the resume known-attempt precondition after the
        # --salvage reclassification (PKG2-F001): a resume reclassified from
        # retry(salvage-not-recorded) with a missing spine_attempt must still
        # downgrade to retry(attempt-unknown).
        if action == "resume" and attempt is None:
            action = "retry"
            reason = "attempt-unknown"
            detail["rewritten_from"] = "resume"

        # R-16b: --window only legal when the adjudicated action is watch.
        if args.window is not None and action != "watch":
            fail_usage("--window is only legal for the watch action (exit 2)")

        return {
            "action": action,
            "reason": reason,
            "detail": detail,
            "stage": stage,
            "run_id": run_id,
            "spine_path": spine_path,
            "state_dir": state_dir,
            "spec_dir": spec_dir,
            "repo": repo,
            "attempt": attempt,
            "requires_salvage": requires_salvage,
            "salvage_refs": salvage_refs,
        }

    def out_boundary_check(snapshot):
        if not args.out:
            return
        spaths = snapshot.get("paths") or {}
        protected = []
        for key in ("state_dir", "repo"):
            value = spaths.get(key)
            if value:
                protected.append(Path(value).expanduser().resolve(strict=False))
        violation = out_boundary_reject(args.out, protected)
        if violation:
            fail_usage("--out %s rejected (%s): target must stay outside the "
                       "state dir and the repo working tree"
                       % (args.out, violation))

    def run_recover(snapshot, lock=None):
        out_boundary_check(snapshot)
        plan = derive_plan(snapshot)
        action = plan["action"]
        reason = plan["reason"]
        detail = plan["detail"]
        stage = plan["stage"]
        run_id = plan["run_id"]
        spine_path = plan["spine_path"]
        state_dir = plan["state_dir"]
        spec_dir = plan["spec_dir"]
        repo = plan["repo"]
        attempt = plan["attempt"]
        requires_salvage = plan["requires_salvage"]
        salvage_refs = plan["salvage_refs"]
        pre_action = snapshot.get("recovery_action")
        is_apply = bool(args.apply)

        def refuse(reason_code, steps_list=None, extra_detail=None):
            merged = dict(detail)
            merged.update(extra_detail or {})
            envelope = build_recover_envelope(
                snapshot, args, action, reason_code, "refused",
                steps_list or [], merged, requires_salvage, False, [], [])
            emit_recover(args, envelope)

        def fail(failed_step, steps_list, extra_detail=None, moved=None,
                 remaining=None):
            merged = dict(detail)
            merged.update(extra_detail or {})
            merged["failed_step"] = failed_step
            envelope = build_recover_envelope(
                snapshot, args, action, reason, "failed", steps_list, merged,
                requires_salvage, False, moved, remaining)
            emit_recover(args, envelope)

        def locked_branch(steps_list, extra_detail=None, explicit=False):
            lock_path = recover_lock_path(state_dir, args.line_id)
            holder = build_lock_holder(run_id, action, stage)
            wait = (args.lock_wait if args.lock_wait is not None
                    else DEFAULT_LOCK_WAIT)
            try:
                acquired, holder_info = acquire_recover_lock(
                    lock_path, holder, wait, break_lock=bool(args.break_lock),
                    state_dir=state_dir, line_id=args.line_id)
            except OSError:
                fail("lock", steps_list, extra_detail)
            if not acquired:
                merged = dict(detail)
                merged.update(extra_detail or {})
                merged["holder"] = holder_info
                envelope = build_recover_envelope(
                    snapshot, args, action, reason, "locked", steps_list,
                    merged, requires_salvage, explicit, [], [])
                emit_recover(args, envelope)
            try:
                snapshot2 = evaluate_snapshot_for_recover(args)
                if snapshot2.get("recovery_action") != pre_action:
                    merged = dict(detail)
                    merged.update(extra_detail or {})
                    merged["current_action"] = snapshot2.get("recovery_action")
                    envelope = build_recover_envelope(
                        snapshot, args, action, "action-changed", "refused",
                        steps_list, merged, requires_salvage, explicit, [], [])
                    emit_recover(args, envelope)
                run_recover(snapshot2, lock=(lock_path, holder))
            finally:
                release_own_lock(lock_path, holder)

        # C-22: run identity (input refusal; never locks).
        if not valid_run_id(run_id):
            refuse("no-run-identity", ["refused: no-run-identity"])

        # C-30: salvage evidence locatability (input refusal; never locks).
        if args.salvage:
            locatable = salvage_evidence_locatable(salvage_refs, spec_dir, repo)
            if not locatable:
                refuse("salvage-evidence-not-locatable",
                       ["refused: salvage-evidence-not-locatable"])
            detail["salvage_evidence"] = ",".join(salvage_refs)

        record = read_spine_fields_map(spine_path) if spine_path else {}

        # -- zero-write actions: none / verify ---------------------------------
        if action == "none":
            if reason != "not-dispatched":
                refuse("evidence-gap", [])
            envelope = build_recover_envelope(
                snapshot, args, action, reason,
                "already-applied" if is_apply else "dry-run",
                [], {}, requires_salvage, False, [], [])
            emit_recover(args, envelope)

        if action == "verify":
            steps = [
                "loop_state=DONE is a completion candidate, not yet independently verified",
                "hand control back to U4 (no writes)",
            ]
            envelope = build_recover_envelope(
                snapshot, args, action, reason,
                "already-applied" if is_apply else "dry-run",
                steps, {}, requires_salvage, False, [], [])
            emit_recover(args, envelope)

        # -- watch: refresh only the watchbeat marker --------------------------
        if action == "watch":
            window = args.window if args.window is not None \
                else (snapshot.get("thresholds") or {}).get("window")
            if window is None or not isinstance(window, int) or window <= 0:
                refuse("window-unknown",
                       ["refused: window-unknown (set --window or provide watcher "
                        "thresholds)"])
            if not state_dir or not stage:
                refuse("missing-context", ["refused: missing-context"])
            marker_path = Path(state_dir) / ("watchbeat-%s-%s" % (args.line_id, stage))
            steps = ["refresh watchbeat %s (run=%s stage=%s window=%d event=watch-return)"
                     % (marker_path, run_id, stage, window)]
            explicit = False
            if not is_apply:
                envelope = build_recover_envelope(
                    snapshot, args, action, reason, "dry-run", steps,
                    {"marker": str(marker_path)}, requires_salvage, explicit, [], [])
                emit_recover(args, envelope)
            watchbeat = (snapshot.get("evidence") or {}).get("watchbeat") or {}
            if (watchbeat.get("fresh") is True
                    and watchbeat.get("run_id") == run_id
                    and str(watchbeat.get("stage")) == str(stage)):
                prior = {"marker": str(marker_path)}
                envelope = build_recover_envelope(
                    snapshot, args, action, reason, "already-applied", steps,
                    {"prior_execution": prior, "marker": str(marker_path)},
                    requires_salvage, explicit, [], [])
                emit_recover(args, envelope)
            if lock is None:
                locked_branch(steps)
                return
            line = ("run=%s stage=%s window=%d at=%d event=watch-return\n"
                    % (run_id, stage, window, now_epoch()))
            try:
                atomic_write(marker_path, line)
            except OSError:
                fail("watchbeat", steps, {"marker": str(marker_path)})
            envelope = build_recover_envelope(
                snapshot, args, action, reason, "applied", steps,
                {"marker": str(marker_path)}, requires_salvage, explicit, [], [])
            emit_recover(args, envelope)

        # -- resume ------------------------------------------------------------
        if action == "resume":
            if not recover_context_ok(state_dir, stage, spine_path, repo, spec_dir,
                                      need_repo=True):
                refuse("missing-context", ["refused: missing-context"])
            candidates = snapshot.get("uncommitted_artifacts") or []
            commit_paths, refusal = expand_resume_paths(
                candidates, stage, spec_dir, repo)
            if refusal == "path-out-of-stage":
                refuse("path-out-of-stage", ["refused: path-out-of-stage"])
            if refusal == "missing-context":
                refuse("missing-context", ["refused: missing-context"])
            if refusal == "failed":
                fail("expand-paths", [])
            unmerged = repo_unmerged_entries(repo)
            if unmerged is None:
                fail("unmerged-check", [])
            if unmerged:
                refuse("unmerged-entries", ["refused: unmerged-entries"])
            steps = []
            if args.salvage:
                steps.append("record salvage acceptance in state spine (spine_salvage=accepted)")
            if commit_paths:
                steps.append("commit explicit stage artifacts: %s"
                             % ", ".join(commit_paths))
            steps.append("record recovery decision in state spine (spine_recovery_action=resume)")
            plan_detail = {"commit_paths": commit_paths}
            explicit = False
            if not is_apply:
                merged = dict(detail)
                merged.update(plan_detail)
                envelope = build_recover_envelope(
                    snapshot, args, action, reason, "dry-run", steps, merged,
                    requires_salvage, explicit, [], [])
                emit_recover(args, envelope)
            if (record.get("spine_recovery_result") == "applied"
                    and record.get("spine_recovery_action") == "resume"
                    and record.get("spine_recovery_run_id") == run_id):
                merged = dict(detail)
                merged.update(plan_detail)
                merged["prior_execution"] = {
                    "action": record.get("spine_recovery_action"),
                    "result": record.get("spine_recovery_result"),
                    "run_id": record.get("spine_recovery_run_id"),
                    "attempt": record.get("spine_recovery_attempt"),
                    "at": record.get("spine_recovery_at"),
                }
                envelope = build_recover_envelope(
                    snapshot, args, action, reason, "already-applied", steps,
                    merged, requires_salvage, explicit, [], [])
                emit_recover(args, envelope)
            if lock is None:
                locked_branch(steps, plan_detail, explicit)
                return
            pending = {
                "spine_recovery_action": "resume",
                "spine_recovery_result": "pending",
                "spine_recovery_at": now_iso_utc(),
                "spine_recovery_run_id": run_id,
                "spine_recovery_attempt": recovery_attempt_text(attempt),
                "spine_recovery_reason": reason,
            }
            if args.salvage:
                pending.update({
                    "spine_salvage": "accepted",
                    "spine_salvage_evidence": ",".join(salvage_refs),
                    "spine_salvage_at": now_iso_utc(),
                })
            if not spine_write_safe(spine_path, pending):
                fail("spine-pending", steps, plan_detail)
            if commit_paths:
                if not gitignore_gate_classify(repo, commit_paths):
                    spine_write_safe(spine_path, {
                        "spine_recovery_result": "failed",
                        "spine_recovery_failed_step": "candidate-gate",
                    })
                    fail("candidate-gate", steps, plan_detail)
                added = git_run(repo, ["add", "--"] + commit_paths)
                if added is None or added.returncode != 0:
                    spine_write_safe(spine_path, {
                        "spine_recovery_result": "failed",
                        "spine_recovery_failed_step": "stage",
                    })
                    fail("stage", steps, plan_detail)
                spec_key = Path(spec_dir).name
                message = ("docs(%s): resume %s after interruption "
                           "(run=%s attempt=%d)"
                           % (spec_key, stage, run_id, attempt))
                committed = git_run(repo, ["commit", "-q", "-m", message, "--"]
                                    + commit_paths)
                if committed is None or committed.returncode != 0:
                    spine_write_safe(spine_path, {
                        "spine_recovery_result": "failed",
                        "spine_recovery_failed_step": "commit",
                    })
                    fail("commit", steps, plan_detail)
            if not spine_write_safe(spine_path, {
                    "spine_recovery_result": "applied",
                    "spine_recovery_at": now_iso_utc()}):
                fail("spine-backfill", steps, plan_detail)
            merged = dict(detail)
            merged.update(plan_detail)
            envelope = build_recover_envelope(
                snapshot, args, action, reason, "applied", steps, merged,
                requires_salvage, explicit, [], [])
            emit_recover(args, envelope)

        # -- retry -------------------------------------------------------------
        if action == "retry":
            if not recover_context_ok(state_dir, stage, spine_path):
                refuse("missing-context", ["refused: missing-context"])
            attempt_current = attempt if isinstance(attempt, int) else 0
            epoch = now_epoch()
            planned_iso = isolation_target(state_dir, attempt_current, run_id, epoch)
            specs = retry_carrier_specs(state_dir, args.line_id, stage)
            existing = [(name, path) for name, path in specs if path.exists()]
            steps = [
                "write recovery record pending in state spine (spine_recovery_action=retry)",
                "isolate old carriers into <state-dir>/attempts/<attempt>-<run-id>-<epoch>/",
                "write spine_state=retrying, attempt=%d, spine_retry_reason=%s and "
                "backfill recovery record applied" % (attempt_current + 1, reason),
            ]
            planned_carriers = [
                {"name": name, "path": str(path),
                 "attribution": carrier_attribution(path, run_id), "moved": False}
                for name, path in existing]
            attributions = {item["name"]: item["attribution"]
                            for item in planned_carriers}
            plan_detail = {"isolation": {"dir": str(planned_iso),
                                         "carriers": planned_carriers}}
            explicit = False
            if not is_apply:
                merged = dict(detail)
                merged.update(plan_detail)
                envelope = build_recover_envelope(
                    snapshot, args, action, reason, "dry-run", steps, merged,
                    requires_salvage, explicit, [], [])
                emit_recover(args, envelope)
            if (record.get("spine_recovery_result") == "applied"
                    and record.get("spine_recovery_action") == "retry"
                    and record.get("spine_recovery_run_id") == run_id):
                merged = dict(detail)
                merged.update(plan_detail)
                merged["prior_execution"] = {
                    "action": record.get("spine_recovery_action"),
                    "result": record.get("spine_recovery_result"),
                    "run_id": record.get("spine_recovery_run_id"),
                    "attempt": record.get("spine_recovery_attempt"),
                    "at": record.get("spine_recovery_at"),
                }
                envelope = build_recover_envelope(
                    snapshot, args, action, reason, "already-applied", steps,
                    merged, requires_salvage, explicit, [], [])
                emit_recover(args, envelope)
            if lock is None:
                locked_branch(steps, plan_detail, explicit)
                return
            pending = {
                "spine_recovery_action": "retry",
                "spine_recovery_result": "pending",
                "spine_recovery_at": now_iso_utc(),
                "spine_recovery_run_id": run_id,
                "spine_recovery_attempt": recovery_attempt_text(attempt_current),
                "spine_recovery_reason": reason,
            }
            if not spine_write_safe(spine_path, pending):
                fail("spine-pending", steps, plan_detail, [], [n for n, _ in existing])
            try:
                iso_dir = create_isolation_dir(state_dir, attempt_current,
                                               run_id, epoch)
            except OSError:
                spine_write_safe(spine_path, {
                    "spine_recovery_result": "failed",
                    "spine_recovery_failed_step": "isolation",
                })
                fail("isolation", steps,
                     {"isolation": {"dir": str(planned_iso),
                                    "carriers": planned_carriers}},
                     [], [name for name, _ in existing])
            moved, remaining, error = retry_move_carriers(existing, iso_dir)
            iso_detail = {
                "dir": str(iso_dir),
                "carriers": [
                    {"name": name, "path": str(path),
                     "attribution": attributions.get(name,
                                                    carrier_attribution(path, run_id)),
                     "moved": name in moved}
                    for name, path in existing]}
            merged = dict(detail)
            merged["isolation"] = iso_detail
            if error is not None:
                spine_write_safe(spine_path, {
                    "spine_recovery_result": "failed",
                    "spine_recovery_failed_step": "isolation",
                })
                fail("isolation", steps, {"isolation": iso_detail}, moved, remaining)
            if not spine_write_safe(spine_path, {
                    "spine_state": "retrying",
                    "spine_attempt": str(attempt_current + 1),
                    "spine_retry_reason": reason,
                    "spine_evidence": str(iso_dir),
                    "spine_recovery_result": "applied",
                    "spine_recovery_at": now_iso_utc()}):
                fail("spine-backfill", steps, {"isolation": iso_detail}, moved, remaining)
            envelope = build_recover_envelope(
                snapshot, args, action, reason, "applied", steps, merged,
                requires_salvage, explicit, moved, remaining)
            emit_recover(args, envelope)

        # -- stop --------------------------------------------------------------
        if action == "stop":
            if not recover_context_ok(state_dir, stage, spine_path):
                refuse("missing-context", ["refused: missing-context"])
            attempt_current = attempt if isinstance(attempt, int) else 0
            explicit = stop_requires_explicit_decision(
                action, snapshot.get("loop_state"), snapshot_pid_alive(snapshot),
                reason)
            steps = [
                "write spine_state=stalled and recovery record pending",
                "write handoff <state-dir>/handoff-<line>-<epoch>.md",
                "backfill recovery record applied and spine_handoff_path",
            ]
            if not is_apply:
                envelope = build_recover_envelope(
                    snapshot, args, action, reason, "dry-run", steps, dict(detail),
                    requires_salvage, explicit, [], [])
                emit_recover(args, envelope)
            old_handoff = record.get("spine_handoff_path")
            if (record.get("spine_recovery_result") == "applied"
                    and record.get("spine_recovery_action") == "stop"
                    and record.get("spine_recovery_run_id") == run_id
                    and old_handoff and Path(old_handoff).is_file()):
                merged = dict(detail)
                merged["prior_execution"] = {
                    "action": record.get("spine_recovery_action"),
                    "result": record.get("spine_recovery_result"),
                    "run_id": record.get("spine_recovery_run_id"),
                    "attempt": record.get("spine_recovery_attempt"),
                    "at": record.get("spine_recovery_at"),
                }
                envelope = build_recover_envelope(
                    snapshot, args, action, reason, "already-applied", steps,
                    merged, requires_salvage, explicit, [], [])
                emit_recover(args, envelope)
            if lock is None:
                locked_branch(steps, None, explicit)
                return
            pointers = []
            if spine_path:
                pointers.append(str(spine_path))
            if state_dir:
                pointers.append(str(Path(state_dir)
                                    / ("log-%s-%s.log" % (args.line_id, stage))))
            evidence_csv = ",".join(pointers) or "spine"
            pending = {
                "spine_state": "stalled",
                "spine_stall_reason": reason,
                "spine_evidence": evidence_csv,
                "spine_stage": stage,
                "spine_recovery_action": "stop",
                "spine_recovery_result": "pending",
                "spine_recovery_at": now_iso_utc(),
                "spine_recovery_run_id": run_id,
                "spine_recovery_attempt": recovery_attempt_text(attempt_current),
                "spine_recovery_reason": reason,
            }
            if not spine_write_safe(spine_path, pending):
                fail("spine-pending", steps)
            epoch = now_epoch()
            handoff = unique_handoff_path(state_dir, args.line_id, epoch,
                                          avoid=old_handoff)
            content = build_handoff_text(snapshot, args, reason)
            try:
                atomic_write(handoff, content)
            except OSError:
                spine_write_safe(spine_path, {
                    "spine_recovery_result": "failed",
                    "spine_recovery_failed_step": "handoff",
                })
                fail("handoff", steps)
            if not spine_write_safe(spine_path, {
                    "spine_recovery_result": "applied",
                    "spine_recovery_at": now_iso_utc(),
                    "spine_handoff_path": str(handoff)}):
                fail("spine-backfill", steps, {"handoff": str(handoff)})
            merged = dict(detail)
            merged["handoff"] = str(handoff)
            envelope = build_recover_envelope(
                snapshot, args, action, reason, "applied", steps, merged,
                requires_salvage, explicit, [], [])
            emit_recover(args, envelope)

        fail_usage("unknown recovery action: %s (exit 2)" % action)

    snapshot = evaluate_snapshot_for_recover(args)
    run_recover(snapshot)


def build_parser():
    parser = _sig_configure(argparse.ArgumentParser(
        prog="loop-state.py",
        description="Loop state engine (Feature 065): read-only snapshot and "
                    "check-spine validation plus the recover program (dry-run "
                    "by default; --apply writes).",
        epilog=HELP_EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    ))
    parser.add_argument("--action", choices=["snapshot", "recover", "check-spine"],
                        default="snapshot")
    parser.add_argument("--self-test", action="store_true", dest="self_test",
                        help="run built-in self-test fixtures (no real processes)")
    parser.add_argument("--line-id", help="line identifier (required for snapshot)")
    parser.add_argument("--stage", help="caller intent for the current stage")
    parser.add_argument("--state-dir", help="runtime state directory override")
    parser.add_argument("--spec-dir", help="feature spec directory override")
    parser.add_argument("--repo", help="repository root override")
    parser.add_argument("--spine", help="state spine file override")
    parser.add_argument("--probe", help="caller-collected probe JSON (mutually "
                                        "exclusive with local path arguments)")
    parser.add_argument("--watch-script", help="watch-target.sh path for verdict "
                                               "delegation")
    parser.add_argument("--out", help="write the envelope to this file (must "
                                      "resolve outside state dir and repo)")
    parser.add_argument("--start-grace", type=int)
    parser.add_argument("--deadline-grace", type=int)
    parser.add_argument("--heartbeat-max-age", type=int)
    parser.add_argument("--retry-limit", type=int)
    parser.add_argument("--apply", action="store_true",
                        help="execute the recovery plan (default is dry-run)")
    parser.add_argument("--salvage", action="store_true",
                        help="explicitly record salvage acceptance (with --evidence)")
    parser.add_argument("--evidence", action="append", dest="evidence",
                        help="salvage evidence reference (repeatable; with --salvage)")
    parser.add_argument("--window", type=int,
                        help="watchbeat window seconds (watch action only)")
    parser.add_argument("--lock-wait", type=float, dest="lock_wait",
                        help="bounded recovery lock wait seconds (default 2.0)")
    parser.add_argument("--break-lock", action="store_true", dest="break_lock",
                        help="move a stale lock into attempts/ and retry (with --apply)")
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.self_test:
        do_self_test(args)

    if args.action != "recover" and recovery_flag_used(args):
        fail_usage("recovery-only flags are valid only with --action recover "
                   "(exit 2)")

    if not args.line_id:
        fail_usage("--line-id is required (exit 2: missing required input)")

    if args.action == "snapshot":
        if args.probe:
            local_flags = [args.spine, args.state_dir, args.spec_dir, args.repo,
                           args.watch_script]
            if any(v is not None for v in local_flags):
                fail_usage("--probe is mutually exclusive with --spine/"
                           "--state-dir/--spec-dir/--repo/--watch-script "
                           "(exit 2)")
            do_probe_snapshot(args)
        do_snapshot(args, parser)
    if args.action == "check-spine":
        if args.probe:
            fail_usage("--probe is not valid with --action check-spine (exit 2)")
        do_check_spine(args)
    if args.action == "recover":
        do_recover(args, parser)
    fail_usage("unreachable action: %s" % args.action)


#
# Emitted by `.specify/scripts/python/sync-mirrors.py`; the authority for this block is
# `contracts/mirror-projection.contract.md` C-34 / C-36. It depends on nothing
# that exists only in the source tree: it re-derives its own version line (C-36).
_VERSION_SOURCE = "pyproject.toml"
_VERSION_QUOTES = chr(39) + chr(34)
_MAX_UPWARD_LEVELS = 12


def _bridge_version(start):
    _here = start.resolve()
    for _ in range(_MAX_UPWARD_LEVELS + 1):
        if (_here / _VERSION_SOURCE).is_file() and (_here / ".git").exists():
            try:
                _text = (_here / _VERSION_SOURCE).read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                return "unknown"
            _in_project = False
            for _raw in _text.splitlines():
                _line = _raw.strip()
                if not _line or _line.startswith("#"):
                    continue
                if _line.startswith("[") and _line.endswith("]"):
                    _in_project = _line == "[project]"
                    continue
                if not _in_project:
                    continue
                _key, _sep, _value = _line.partition("=")
                if _sep and _key.strip() == "version":
                    _value = _value.strip()
                    if len(_value) >= 2 and _value[0] == _value[-1] and _value[0] in _VERSION_QUOTES:
                        _value = _value[1:-1]
                    return _value or "unknown"
            return "unknown"
        if _here.parent == _here:
            return "unknown"
        _here = _here.parent
    return "unknown"

def _bridge_main():
    import sys as _bridge_sys
    from pathlib import Path as _bridge_path

    _argv = list(_bridge_sys.argv[1:])
    if "--version" not in _argv:
        return
    if "--" in _argv and _argv.index("--version") > _argv.index("--"):
        return
    _invoked = _bridge_sys.argv[0] if _bridge_sys.argv[0] else "."
    _name = _bridge_path(_invoked).name or "script"
    print("%s %s" % (_name, _bridge_version(_bridge_path(_invoked).resolve().parent)))
    raise SystemExit(0)


_bridge_main()
del _bridge_main
# script-interface:86:begin (feature 086 -- generated; the rule is owned by
# `.specify/shared/definitions/script-interface-definitions.md`, its executable form by
# `.specify/scripts/python/script_interface_cli.py`. This block owns no rule of its own.)
import sys as _sig_sys
import pathlib as _sig_pathlib

_SIG_OWNER = _sig_pathlib.Path(__file__).resolve().parent
while not ((_SIG_OWNER / 'pyproject.toml').is_file()
           and (_SIG_OWNER / '.git').exists()) and _SIG_OWNER.parent != _SIG_OWNER:
    _SIG_OWNER = _SIG_OWNER.parent
_SIG_OWNER = str(_SIG_OWNER / 'scripts' / 'python')
if _SIG_OWNER not in _sig_sys.path:
    _sig_sys.path.insert(0, _SIG_OWNER)

_SIG_SCRIPT = '.specify/skills/sdd-loop-driver/scripts/loop-state.py'
_SIG_DECLARED = ('--action', '--apply', '--break-lock', '--deadline-grace', '--evidence', '--heartbeat-max-age', '--line-id', '--lock-wait', '--out', '--probe', '--repo', '--retry-limit', '--salvage', '--self-test', '--spec-dir', '--spine', '--stage', '--start-grace', '--state-dir', '--watch-script', '--window')
_SIG_HELP = (
    'usage: loop-state.py [options]\n'
    'options:\n'
    '  --action\n  --apply\n  --break-lock\n  --deadline-grace\n  --evidence\n  --heartbeat-max-age\n  --line-id\n  --lock-wait\n  --out\n  --probe\n  --repo\n  --retry-limit\n  --salvage\n  --self-test\n  --spec-dir\n  --spine\n  --stage\n  --start-grace\n  --state-dir\n  --watch-script\n  --window\n'
    '  -h, --help    print this help and exit\n'
    '  --version     print the script name and the framework version, then exit\n'
    +
    'side-effects:' + ' ' + 'writes only through the options it documents; a flag-only invocation writes nothing' + '\n'
    +
    'exit-codes:' + ' ' + '0 success; 1 a documented check failed; 2 argument or environment error' + '\n'
)


def _sig_guard(argv):
    # Answer the flags and reject an undeclared option before any parsing or write.
    # RULES are asked of the owner (script_interface_cli.guard_argv), never restated:
    # the declared vocabulary and the flag forms are its, and C-9 (a recognized option
    # never rescues an unrecognized one) is its judgement. What stays local is the help
    # BODY, because its operand sentence is this script's own.
    try:
        import script_interface_cli as _sig  # noqa: E402 -- deferred: a copied script may lack it
    except ImportError:  # skill-local or sandbox copy: the module's own parser still runs
        return list(argv)
    line = list(argv)
    try:
        _sig.guard_argv(line, declared=_SIG_DECLARED)
    except SystemExit as answered:  # what guard_argv raises; _sig_sys.exit IS SystemExit
        if answered.code == 0:
            raise
        # The owner prints the rejection line and this script's help body is appended after
        # it, so the reader sees the vocabulary and not only the refusal.
        _sig_sys.stderr.write(_SIG_HELP)
        raise _sig_sys.exit(answered.code)
    # `--help` is NOT answered here: the argparse body owns the authoritative help (it names
    # the --action choices). The guard's body is the rejection vocabulary.
    return line


def _sig_configure(parser):
    # Add the two help labels the parser cannot give itself (owner: script_interface_cli).
    try:
        import script_interface_cli as _sig  # noqa: E402 -- deferred: a copied script may lack it
    except ImportError:
        return parser
    return _sig.configure_parser(parser)

if __name__ == "__main__":
    _sig_sys.argv = [_sig_sys.argv[0]] + _sig_guard(_sig_sys.argv[1:])
# script-interface:86:end

if __name__ == "__main__":
    main()
