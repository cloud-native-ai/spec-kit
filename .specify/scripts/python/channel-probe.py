#!/usr/bin/env python3
"""Channel probe — read-only pre-dispatch capability probe (Feature 122, US2).

One read-only, stdlib-only script. It resolves the target CLI on PATH, reads the
resolved executable's bytes and reports a capability reading for the communication
channel. It never executes the target, starts no process, opens no socket, binds no
port and writes nothing; the probe record is written by the caller into the existing
dispatch log directory.

Usage:
  python3 .specify/scripts/python/channel-probe.py --cli <cli-name-or-path>
      [--declared-fact <declared-fact.json>]

  python3 .specify/scripts/python/channel-probe.py -h | --help | --version

The reading, the reason and the matched protocol identifier are carried in the JSON
payload on stdout. Exit codes only separate probe completion from parameter or
environment errors:
  0  the probe completed (the reading lives in the payload, never in the exit code)
  2  parameter or environment error (bad input, unreadable declared-fact file,
     unreadable owner page)

Owner pointers (cited, never restated here):
  * the closed channel classification, the selection rule, the capability readings and
    the named reason domain, and the two closed tables (protocol descriptor sets and
    carrier-shape decision): `.specify/shared/definitions/superagent-definitions.md`
    § Communication Channel (通信通道);
  * the closed ladder this probe walks (four steps; step ④ carries three named
    sub-branches) and its failure readings: the carrying feature's probe contract,
    `capability-probe.contract.md` C-024, reached from the owner page;
  * the record shape of the caller-written probe record: the carrying feature's
    `data-model.md` § E-4.

The declared-fact input is the optional echo of a pre-existing capability fact
(for example a capability matrix entry). It is a probe input only: it never becomes
the reading, and when it disagrees with the probe the probe wins and the disagreement
is named in the payload (`declared_fact_mismatch`) — never silently resolved.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import signal
import sys
from pathlib import Path

PROBE_RECORD_VERSION = 1
SCAN_MODE = "static-marker-scan"

#: Resource bound for the byte read. It is a protection constant, never a decision
#: input: a read that trips it reports the named `surface-timeout` branch instead of
#: blocking the caller. The caller's determinism evidence records runs that did not
#: trip this branch.
SCAN_TIME_LIMIT_SECONDS = 5.0

OWNER_SECTION_HEADING = "## Communication Channel (通信通道)"
PROTOCOL_TABLE_HEADER = (
    "protocol identifier",
    "conjunctive marker set",
    "carrier shape the protocol's specification prescribes",
)
SHAPE_TABLE_HEADER = ("carrier shape", "reading", "reason")

MARKER_SEPARATOR = "∧"

REPO_ROOT = Path(__file__).resolve().parents[2]
# Guard: when invoked through the .specify/scripts/python/ mirror, parents[2] resolves
# to `.specify` and the owner page would double into `.specify/.specify/`.
if REPO_ROOT.name == ".specify":
    REPO_ROOT = REPO_ROOT.parent
OWNER_PAGE = REPO_ROOT / "shared" / "definitions" / "superagent-definitions.md"


class InputError(Exception):
    """Parameter or environment error surfaced as exit 2."""


class ScanTimeout(Exception):
    """The bounded read exceeded the declared time limit (named branch ③)."""


def _plain(cell: str) -> str:
    return cell.strip().strip("`").strip()


def _owner_section(text: str) -> str:
    lines = text.splitlines()
    start = next(
        (index for index, line in enumerate(lines) if line.strip() == OWNER_SECTION_HEADING),
        None,
    )
    if start is None:
        raise InputError(
            f"environment error: owner page carries no {OWNER_SECTION_HEADING!r} section"
        )
    end = len(lines)
    for index in range(start + 1, len(lines)):
        if lines[index].startswith("## "):
            end = index
            break
    return "\n".join(lines[start:end])


def _md_tables(text: str):
    tables = []
    current = None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if current is None:
                current = {"header": cells, "rows": []}
            elif all(cell.strip(":") != "" and set(cell.strip()) <= {"-", ":"} for cell in cells):
                continue
            else:
                current["rows"].append(cells)
        else:
            if current is not None:
                tables.append(current)
                current = None
    if current is not None:
        tables.append(current)
    return tables


def _table_with_header(tables, header):
    return [
        table
        for table in tables
        if tuple(_plain(cell) for cell in table["header"]) == tuple(header)
    ]


def parse_owner_tables(owner_text: str) -> dict:
    """Parse the two closed tables out of the owner page (the sole definition site)."""
    tables = _md_tables(_owner_section(owner_text))

    descriptor_tables = _table_with_header(tables, PROTOCOL_TABLE_HEADER)
    if len(descriptor_tables) != 1:
        raise InputError(
            "environment error: owner page must carry exactly one protocol descriptor "
            f"table, found {len(descriptor_tables)}"
        )
    shape_tables = _table_with_header(tables, SHAPE_TABLE_HEADER)
    if len(shape_tables) != 1:
        raise InputError(
            "environment error: owner page must carry exactly one carrier-shape table, "
            f"found {len(shape_tables)}"
        )

    protocols = []
    for row in descriptor_tables[0]["rows"]:
        if len(row) < 3:
            raise InputError(f"environment error: malformed descriptor row: {row}")
        markers = [
            _plain(part) for part in row[1].split(MARKER_SEPARATOR) if part.strip()
        ]
        if not markers:
            raise InputError(f"environment error: empty marker set for {row[0]!r}")
        protocols.append({"id": _plain(row[0]), "markers": markers, "shape": _plain(row[2])})
    if not protocols:
        raise InputError("environment error: the protocol descriptor table is empty")

    shapes = {}
    for row in shape_tables[0]["rows"]:
        if len(row) < 3:
            raise InputError(f"environment error: malformed carrier-shape row: {row}")
        shapes[_plain(row[0])] = {"reading": _plain(row[1]), "reason": _plain(row[2])}
    if not shapes:
        raise InputError("environment error: the carrier-shape table is empty")

    return {"protocols": protocols, "shapes": shapes}


def classify(data: bytes, protocols, shapes) -> dict:
    """Walk the closed ladder's step ④ over the scanned bytes.

    Marker sets are conjunctive; the first fully-matched descriptor row in the closed
    table's order is the single match (deterministic precedence, no unnamed branch).
    """
    for protocol in protocols:
        markers = protocol["markers"]
        if not all(marker.encode("utf-8") in data for marker in markers):
            continue
        shape = protocol["shape"]
        row = shapes.get(shape)
        if row is None:
            return {
                "matched_protocol": protocol["id"],
                "marker_hits": list(markers),
                "carrier_shape": shape,
                "capability_reading": "undetermined",
                "capability_reason": "envelope-unverifiable",
            }
        return {
            "matched_protocol": protocol["id"],
            "marker_hits": list(markers),
            "carrier_shape": shape,
            "capability_reading": row["reading"],
            "capability_reason": row["reason"],
        }
    return {
        "matched_protocol": None,
        "marker_hits": [],
        "carrier_shape": None,
        "capability_reading": "unsupported",
        "capability_reason": "no-protocol-surface-declared",
    }


def _read_bounded(path: Path, limit: float) -> bytes:
    def _on_alarm(_signum, _frame):
        raise ScanTimeout()

    previous = signal.signal(signal.SIGALRM, _on_alarm)
    try:
        signal.setitimer(signal.ITIMER_REAL, limit)
        return path.read_bytes()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


def _load_declared_fact(path: str):
    try:
        raw = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise InputError(f"declared-fact file unreadable: {path}: {exc}") from exc
    try:
        declared = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise InputError(f"declared-fact file is not valid JSON: {path}: {exc}") from exc
    if not isinstance(declared, dict):
        raise InputError(f"declared-fact file must carry a JSON object: {path}")
    cli = declared.get("cli")
    reading = declared.get("capability_reading")
    if not isinstance(cli, str) or not isinstance(reading, str):
        raise InputError(
            f"declared-fact file must carry string 'cli' and 'capability_reading': {path}"
        )
    return {"cli": cli, "capability_reading": reading, "source": path}


def _resolve_on_path(cli: str):
    """Resolve the CLI name the way dispatch would, then widen to an unreadable candidate.

    The standard PATH resolution (an executable match) wins. When no executable match
    exists but a file of that name does, the name is still resolved so the byte read
    can name the failure — an unreadable executable is branch ② (`surface-unreadable`),
    not an unresolvable name (branch ①); the probe reads bytes and never executes, so
    the execute bit is not what decides its reading.
    """
    found = shutil.which(cli)
    if found is not None:
        return found
    if os.sep in cli or "/" in cli:
        return cli if os.path.isfile(cli) else None
    for entry in os.environ.get("PATH", "").split(os.pathsep):
        if not entry:
            continue
        candidate = os.path.join(entry, cli)
        if os.path.isfile(candidate):
            return candidate
    return None


def probe(cli: str, tables: dict, declared_fact) -> dict:
    payload = {
        "probe_record_version": PROBE_RECORD_VERSION,
        "cli": cli,
        "cli_resolved_path": None,
        "scan_mode": SCAN_MODE,
        "target_sha256": None,
        "matched_protocol": None,
        "marker_hits": [],
        "carrier_shape": None,
        "capability_reading": None,
        "capability_reason": None,
        "declared_fact": declared_fact,
        "declared_fact_mismatch": None,
    }

    resolved = _resolve_on_path(cli)
    if resolved is None:
        payload["capability_reading"] = "unsupported"
        payload["capability_reason"] = "cli-not-found"
    else:
        payload["cli_resolved_path"] = resolved
        try:
            data = _read_bounded(Path(resolved), SCAN_TIME_LIMIT_SECONDS)
        except ScanTimeout:
            payload["capability_reading"] = "undetermined"
            payload["capability_reason"] = "surface-timeout"
        except OSError:
            payload["capability_reading"] = "undetermined"
            payload["capability_reason"] = "surface-unreadable"
        else:
            payload["target_sha256"] = hashlib.sha256(data).hexdigest()
            payload.update(classify(data, tables["protocols"], tables["shapes"]))

    if (
        declared_fact is not None
        and declared_fact["cli"] == cli
        and declared_fact["capability_reading"] != payload["capability_reading"]
    ):
        payload["declared_fact_mismatch"] = {
            "source": declared_fact["source"],
            "declared_reading": declared_fact["capability_reading"],
            "probe_reading": payload["capability_reading"],
        }
    return payload


# --version, wired through the one version source (script-interface owner), mirroring
# the house pattern: the guard answers `--version` and rejects an undeclared option
# BEFORE any parser reads the line.
import sys as _sig_sys  # noqa: E402

_SIG_DIR = str(Path(__file__).resolve().parent)
if _SIG_DIR not in _sig_sys.path:
    _sig_sys.path.insert(0, _SIG_DIR)
try:  # the helper owns the rule; a copy without it still runs the probe action
    from script_interface_cli import configure_parser as _sig_configure  # noqa: E402
    from script_interface_cli import guard_argv as _sig_guard  # noqa: E402
except ImportError:  # pragma: no cover - sandbox copy without the helper
    def _sig_configure(parser, **_kwargs):
        return parser

    def _sig_guard(_argv=None, declared=None, **_kwargs):
        return None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="channel-probe.py",
        description=(
            "Read-only pre-dispatch capability probe: resolves the target CLI on PATH and "
            "statically scans the executable's bytes against the two closed tables owned by "
            "the communication-channel section of the superagent definitions page. It never "
            "executes the target, starts no process, opens no socket, binds no port and "
            "writes nothing. The reading is carried in the JSON payload on stdout; the exit "
            "code only separates probe completion from parameter or environment errors."
        ),
    )
    _sig_configure(
        parser,
        effects=(
            "none: the probe reads files only and writes nothing; the probe record is "
            "written by the caller into the existing dispatch log directory"
        ),
        codes=(
            "0 the probe completed (the reading lives in the payload, never in the exit "
            "code); 2 parameter or environment error"
        ),
    )
    parser.add_argument(
        "--cli",
        required=True,
        help=(
            "target CLI name or path to probe; a bare name resolves through PATH, and an "
            "unresolvable name reads as unsupported / cli-not-found"
        ),
    )
    parser.add_argument(
        "--declared-fact",
        default=None,
        help=(
            "optional JSON file declaring a pre-existing capability fact as "
            "{cli, capability_reading}; it is a probe input only, never a reading, and a "
            "disagreement is named in declared_fact_mismatch"
        ),
    )
    return parser


def main(argv=None) -> int:
    _sig_guard(argv, declared=["--cli", "--declared-fact"])
    args = build_parser().parse_args(argv)
    try:
        tables = parse_owner_tables(OWNER_PAGE.read_text(encoding="utf-8"))
        declared_fact = (
            _load_declared_fact(args.declared_fact) if args.declared_fact else None
        )
    except OSError as exc:
        print(f"channel-probe: environment error: owner page unreadable: {exc}", file=sys.stderr)
        return 2
    except InputError as exc:
        print(f"channel-probe: {exc}", file=sys.stderr)
        return 2
    payload = probe(args.cli, tables, declared_fact)
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())