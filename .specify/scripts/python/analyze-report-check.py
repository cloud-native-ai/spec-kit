#!/usr/bin/env python3
"""Read-only deterministic checker for persisted analyze reports and findings ledgers.

Owner of the persistence contract: ``.specify/shared/definitions/analyze-report-definitions.md``
(rule body) and this script (checker behaviour, code before prose).

The checker reads one ``<spec-dir>/analyze-reports/round-<NN>/`` carrier
(``report.md`` / ``findings.jsonl`` / ``digest.json`` / ``round.json``) plus prior
rounds for cross-round continuity, and emits a deterministic verdict. It is strictly
read-only: no file is written, moved or deleted; no network is used.

Usage:
  python3 .specify/scripts/python/analyze-report-check.py --spec-dir <spec-dir> [--round <NN>] [--repo <repo-root>] [--json]

Options:
  --spec-dir <spec-dir>  spec directory containing analyze-reports/ (required)
  --round <NN>           target round number (default: max existing round-NN)
  --repo <repo-root>     repository root for repo-relative loci (default: nearest ancestor of --spec-dir containing .specify/)
  --json                 emit structured JSON verdict
  -h, --help             print this help and exit
  --version              print <script-name> <framework-version> and exit

Exit codes:
  0 = all checks pass
  1 = validation failure (failed items and per-ID digest verdicts are reported)
  2 = input or argument error (missing spec dir / analyze-reports/ / target round, unparseable input)
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
try:
    from script_interface_cli import configure_parser as _sig_configure
    from script_interface_cli import guard_argv as _sig_guard
except ImportError:  # handler/sandbox copy without the sibling helper
    def _sig_configure(parser, **_kwargs):
        return parser

    def _sig_guard(_argv=None, declared=None, **_kwargs):
        return None

ID_RE = re.compile(r"^[A-Z]-\d{2}$")
LOCUS_LINE_RE = re.compile(r"^[0-9]+$")
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
ROUND_DIR_RE = re.compile(r"^round-([0-9]{2,})$")
ROUND_ARG_RE = re.compile(r"^[0-9]{2,}$")

SEVERITIES = {"CRITICAL", "HIGH", "MEDIUM", "LOW"}
STATUSES = {"new", "carried", "residue"}
DISPOSITIONS = {"open", "fixed", "deferred", "rejected"}
PROVENANCE_MARKERS = {"supplied", "carried-authoritative", "carried-unverified"}
MODES = {"full", "c-h-only"}
VERDICTS = {"findings", "zero-findings"}
VALIDATION_KEYS = {"verdict", "basis", "evidence_supported", "evidence_not_supported"}
VALIDATION_VERDICTS = {"confirm", "downgrade", "reject"}
CARRIER_FILES = ("report.md", "findings.jsonl", "digest.json", "round.json")


class InputError(Exception):
    def __init__(self, message, code="input-error"):
        super().__init__(message)
        self.code = code
        self.message = message


def _sha_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _is_nonempty_str(value):
    return isinstance(value, str) and value.strip() != ""


def _is_nonempty_value(value):
    if isinstance(value, str):
        return value.strip() != ""
    if isinstance(value, (list, dict)):
        return len(value) > 0
    return False


def _parse_locus(locus):
    if not isinstance(locus, str) or "\n" in locus or ":" not in locus:
        return None
    path, sep, line = locus.rpartition(":")
    if not sep or not path or path.startswith("/"):
        return None
    if ".." in path.split("/"):
        return None
    if not LOCUS_LINE_RE.match(line):
        return None
    number = int(line)
    if number < 1:
        return None
    return path, number


def _is_utc_iso8601(value):
    if not _is_nonempty_str(value):
        return False
    text = value[:-1] + "+00:00" if value.endswith("Z") else value
    try:
        parsed = datetime.datetime.fromisoformat(text)
    except ValueError:
        return False
    if parsed.tzinfo is None:
        return False
    return parsed.utcoffset() == datetime.timedelta(0)


def _read_text(path):
    return path.read_text(encoding="utf-8")


def _load_json(path):
    try:
        text = _read_text(path)
    except (OSError, UnicodeDecodeError) as exc:
        raise InputError("cannot read %s: %s" % (path, exc), "input-error")
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise InputError("unparseable JSON in %s: %s" % (path, exc), "input-error")


def _load_jsonl(path):
    try:
        text = _read_text(path)
    except (OSError, UnicodeDecodeError) as exc:
        raise InputError("cannot read %s: %s" % (path, exc), "input-error")
    records = []
    lines = text.splitlines()
    for index, line in enumerate(lines, 1):
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            raise InputError(
                "unparseable JSONL in %s line %d: %s" % (path, index, exc), "input-error")
        records.append(obj)
    return records


def _resolve_rounds(analyze_dir):
    rounds = {}
    for child in sorted(analyze_dir.iterdir(), key=lambda p: p.name):
        if child.is_dir():
            match = ROUND_DIR_RE.match(child.name)
            if match:
                number = int(match.group(1))
                if number not in rounds:
                    rounds[number] = child
    return rounds


def _resolve_repo(spec_dir, repo_arg):
    if repo_arg is not None:
        repo = Path(repo_arg)
        if not repo.is_dir():
            raise InputError("--repo does not exist or is not a directory: %s" % repo, "input-error")
        return repo.resolve()
    here = spec_dir.resolve()
    current = here
    while True:
        if (current / ".specify").is_dir():
            return current
        if current.parent == current:
            break
        current = current.parent
    raise InputError(
        "cannot resolve --repo: no ancestor of %s contains .specify/" % spec_dir, "input-error")


def _load_round(round_dir, round_number, need_digest_and_round=True):
    for name in CARRIER_FILES:
        if not (round_dir / name).is_file():
            raise InputError(
                "missing carrier file %s in %s" % (name, round_dir), "carrier-missing")
    report_text = _read_text(round_dir / "report.md")
    ledger = _load_jsonl(round_dir / "findings.jsonl")
    digest_doc = _load_json(round_dir / "digest.json")
    round_doc = _load_json(round_dir / "round.json")
    return {
        "dir": round_dir,
        "report": report_text,
        "ledger": ledger,
        "digest": digest_doc,
        "round": round_doc,
    }


def _digest_entries(digest_doc):
    if isinstance(digest_doc, dict) and isinstance(digest_doc.get("entries"), dict):
        return digest_doc["entries"]
    return {}


def _entry_structure_ok(entry):
    if not isinstance(entry, dict):
        return False
    if set(entry.keys()) != {"locus", "after_text", "sha256"}:
        return False
    if not isinstance(entry.get("locus"), str) or _parse_locus(entry["locus"]) is None:
        return False
    if not isinstance(entry.get("after_text"), str):
        return False
    if not isinstance(entry.get("sha256"), str) or not SHA_RE.match(entry["sha256"]):
        return False
    return True


def _entry_verdict(entry, repo):
    if entry is None:
        return "missing-digest"
    if not _entry_structure_ok(entry):
        return "invalid"
    rel, line_no = _parse_locus(entry["locus"])
    repo_root = repo.resolve()
    target = (repo / rel).resolve()
    if target != repo_root and repo_root not in target.parents:
        return "stale"
    try:
        text = target.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return "stale"
    lines = text.splitlines()
    if line_no > len(lines):
        return "stale"
    current_line = lines[line_no - 1]
    if current_line != entry["after_text"]:
        return "stale"
    if _sha_text(entry["after_text"]) != entry["sha256"]:
        return "stale"
    return "match"


def _report_ids(report_text):
    ids = set()
    for line in report_text.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
        if cells and ID_RE.match(cells[0]):
            ids.add(cells[0])
    return ids


def _prior_authority_map(prior_rounds):
    authority = {}
    for number in sorted(prior_rounds):
        doc = prior_rounds[number]["round"]
        if not isinstance(doc, dict):
            continue
        recorded = doc.get("digest_authority")
        if not isinstance(recorded, dict):
            continue
        for fid, value in recorded.items():
            if _is_int(value):
                authority[fid] = value
    return authority


def _prior_recent_fixed_entry(prior_rounds, fid):
    for number in sorted(prior_rounds, reverse=True):
        info = prior_rounds[number]
        ledger = info["ledger"]
        row = None
        for record in ledger:
            if isinstance(record, dict) and record.get("id") == fid:
                row = record
                break
        if row is None:
            continue
        if row.get("disposition") == "fixed":
            entries = _digest_entries(info["digest"])
            return entries.get(fid)
    return None


def _authority_entry(prior_rounds, round_number, fid):
    info = prior_rounds.get(round_number)
    if info is None:
        return None
    return _digest_entries(info["digest"]).get(fid)


def _validation_block_ok(value):
    if not isinstance(value, dict) or set(value.keys()) != VALIDATION_KEYS:
        return False
    if value.get("verdict") not in VALIDATION_VERDICTS:
        return False
    for key in ("basis", "evidence_supported", "evidence_not_supported"):
        if not _is_nonempty_str(value.get(key)):
            return False
    return True


def _add_error(errors, code, message, fid=None):
    item = {"code": code, "message": message}
    if fid is not None:
        item["id"] = fid
    errors.append(item)


def _validate_round_doc(round_doc, target_round, errors):
    if not isinstance(round_doc, dict):
        _add_error(errors, "round-field", "round.json must be a JSON object")
        return {}
    doc = round_doc
    if not (_is_int(doc.get("schema_version")) and doc.get("schema_version") == 1):
        _add_error(errors, "round-field", "round.json schema_version must be 1")
    if not (_is_int(doc.get("round")) and doc.get("round") == target_round):
        _add_error(errors, "round-field", "round.json round must equal the target round")
    if not _is_utc_iso8601(doc.get("recorded_at")):
        _add_error(errors, "round-field", "round.json recorded_at must be an ISO-8601 UTC timestamp")
    if doc.get("mode") not in MODES:
        _add_error(errors, "round-field", "round.json mode must be full or c-h-only")
    if doc.get("verdict") not in VERDICTS:
        _add_error(errors, "round-field", "round.json verdict must be findings or zero-findings")
    if not _is_nonempty_str(doc.get("scope")):
        _add_error(errors, "round-field", "round.json scope must be a non-empty string")
    passes = doc.get("passes_run")
    if not (isinstance(passes, list) and passes and all(_is_nonempty_str(p) for p in passes)):
        _add_error(errors, "round-field", "round.json passes_run must be a non-empty list of strings")
    if not _is_nonempty_value(doc.get("sampling")):
        _add_error(errors, "round-field", "round.json sampling must be non-empty")
    touched = doc.get("touched_loci")
    if not isinstance(touched, list) or any(
            not isinstance(item, str) or _parse_locus(item) is None for item in touched):
        _add_error(errors, "round-field", "round.json touched_loci must be a list of path:line loci")
    reused = doc.get("reused_domains")
    if not isinstance(reused, list):
        _add_error(errors, "round-field", "round.json reused_domains must be a list")
    else:
        for item in reused:
            if not isinstance(item, dict) or set(item.keys()) != {"path", "sha256"}:
                _add_error(errors, "round-field", "reused_domains entry must carry path and sha256")
            elif not _is_nonempty_str(item.get("path")):
                _add_error(errors, "round-field", "reused_domains path must be non-empty")
            elif not (isinstance(item.get("sha256"), str) and SHA_RE.match(item["sha256"])):
                _add_error(errors, "round-field", "reused_domains sha256 must be 64 lowercase hex")
    carried = doc.get("carried")
    if not isinstance(carried, list):
        _add_error(errors, "round-field", "round.json carried must be a list")
    else:
        for item in carried:
            if not isinstance(item, dict) or not {"id", "disposition", "reason"} <= set(item.keys()):
                _add_error(errors, "round-field", "carried entry must carry id, disposition and reason")
                continue
            if not isinstance(item.get("id"), str):
                _add_error(errors, "round-field", "carried entry id must be a string")
            if item.get("disposition") not in DISPOSITIONS:
                _add_error(errors, "round-field", "carried entry disposition not in closed set")
            if not isinstance(item.get("reason"), str):
                _add_error(errors, "round-field", "carried entry reason must be a string")
            elif item.get("disposition") in ("deferred", "rejected") and not item["reason"].strip():
                _add_error(errors, "round-field", "carried deferred/rejected entry requires reason")
    prov = doc.get("digest_provenance")
    if prov is not None:
        if not isinstance(prov, dict):
            _add_error(errors, "round-field", "digest_provenance must be an object")
        else:
            for fid, marker in prov.items():
                if not isinstance(fid, str) or marker not in PROVENANCE_MARKERS:
                    _add_error(errors, "round-field", "digest_provenance marker invalid for %r" % (fid,))
    authority = doc.get("digest_authority")
    if authority is not None:
        if not isinstance(authority, dict):
            _add_error(errors, "round-field", "digest_authority must be an object")
        else:
            for fid, value in authority.items():
                if not isinstance(fid, str) or not (value is None or _is_int(value)):
                    _add_error(errors, "round-field", "digest_authority value invalid for %r" % (fid,))
    return doc


def _validate_ledger(records, target_round, errors):
    ledger_by_id = {}
    ledger_ids = set()
    seen = set()
    for index, rec in enumerate(records):
        if not isinstance(rec, dict):
            _add_error(errors, "invalid-field", "findings.jsonl line %d is not a JSON object" % (index + 1))
            continue
        fid = rec.get("id")
        fid_str = fid if isinstance(fid, str) else None
        for key in ("id", "category", "severity", "claim", "locations",
                    "evidence", "disposition", "status", "round"):
            if key not in rec:
                _add_error(errors, "missing-field", "missing required field %s" % key, fid_str)
        id_ok = isinstance(fid, str) and ID_RE.match(fid) is not None
        if "id" in rec and not id_ok:
            _add_error(errors, "id-shape",
                       "id %r does not match ^[A-Z]-\\d{2}$" % (fid,), fid_str)
        category = rec.get("category")
        cat_ok = _is_nonempty_str(category) and re.match(r"^[A-Za-z]", category) is not None
        if "category" in rec and not cat_ok:
            _add_error(errors, "invalid-field",
                       "category must be a non-empty string starting with an ASCII letter", fid_str)
        if id_ok and cat_ok and fid[0] != category[0].upper():
            _add_error(errors, "id-category-mismatch",
                       "id %s prefix does not match category %r" % (fid, category), fid_str)
        severity = rec.get("severity")
        if "severity" in rec and severity not in SEVERITIES:
            _add_error(errors, "invalid-severity",
                       "severity %r not in closed set" % (severity,), fid_str)
        if "claim" in rec and not _is_nonempty_str(rec.get("claim")):
            _add_error(errors, "invalid-field", "claim must be a non-empty string", fid_str)
        if "evidence" in rec and not _is_nonempty_value(rec.get("evidence")):
            _add_error(errors, "invalid-field", "evidence must be non-empty", fid_str)
        locations = rec.get("locations")
        if "locations" in rec:
            if not isinstance(locations, list) or len(locations) == 0:
                _add_error(errors, "invalid-field", "locations must be a non-empty list", fid_str)
            else:
                for locus in locations:
                    if _parse_locus(locus) is None:
                        _add_error(errors, "invalid-location",
                                   "malformed locus %r" % (locus,), fid_str)
        disposition = rec.get("disposition")
        if "disposition" in rec and disposition not in DISPOSITIONS:
            _add_error(errors, "invalid-disposition",
                       "disposition %r not in closed set" % (disposition,), fid_str)
        status = rec.get("status")
        if "status" in rec and status not in STATUSES:
            _add_error(errors, "invalid-status",
                       "status %r not in closed set" % (status,), fid_str)
        if "round" in rec and (not _is_int(rec.get("round")) or rec.get("round") != target_round):
            _add_error(errors, "invalid-field",
                       "round must be integer %d" % target_round, fid_str)
        reason = rec.get("reason")
        if reason is not None and not isinstance(reason, str):
            _add_error(errors, "invalid-field", "reason must be a string when present", fid_str)
        needs_reason = disposition in ("deferred", "rejected") or status == "residue"
        if needs_reason and not (isinstance(reason, str) and reason.strip()):
            _add_error(errors, "missing-reason",
                       "deferred/rejected and residue rows require a non-empty reason", fid_str)
        validation = rec.get("validation")
        if severity in ("CRITICAL", "HIGH"):
            if validation is None or not _validation_block_ok(validation):
                _add_error(errors, "invalid-validation",
                           "CRITICAL/HIGH finding requires a valid validation block", fid_str)
        elif validation is not None and not _validation_block_ok(validation):
            _add_error(errors, "invalid-validation", "validation block malformed", fid_str)
        if id_ok:
            if fid in seen:
                _add_error(errors, "dup-id", "duplicate id %s in ledger" % fid, fid)
            else:
                seen.add(fid)
                ledger_ids.add(fid)
                ledger_by_id[fid] = rec
        elif fid_str is not None and fid_str not in ledger_by_id:
            ledger_by_id[fid_str] = rec
    return ledger_by_id, ledger_ids


def _validate_continuity(ledger_by_id, ledger_ids, target_round, prior_rounds, mode,
                         round_doc, errors):
    prior_immediate = prior_rounds.get(target_round - 1) if target_round > 1 else None
    prior_immediate_map = {}
    prior_ids = set()
    all_prior_ids = set()
    if prior_immediate is not None:
        for rec in prior_immediate["ledger"]:
            if isinstance(rec, dict) and isinstance(rec.get("id"), str):
                prior_ids.add(rec["id"])
                all_prior_ids.add(rec["id"])
                if rec["id"] not in prior_immediate_map:
                    prior_immediate_map[rec["id"]] = rec
    for info in prior_rounds.values():
        for rec in info["ledger"]:
            if isinstance(rec, dict) and isinstance(rec.get("id"), str):
                all_prior_ids.add(rec["id"])
    if prior_immediate is not None:
        for fid in sorted(prior_ids - ledger_ids):
            _add_error(errors, "prior-id-lost",
                       "prior-round ID %s missing from round %d" % (fid, target_round), fid)
    for fid, rec in ledger_by_id.items():
        status = rec.get("status")
        if status == "new":
            if fid in all_prior_ids:
                _add_error(errors, "prior-id-relisted",
                           "prior ID %s relisted as new" % fid, fid)
        elif status in ("carried", "residue"):
            if fid not in all_prior_ids:
                _add_error(errors, "carried-id-unknown",
                           "%s ID %s not present in any prior round" % (status, fid), fid)
            elif fid in prior_immediate_map:
                prior_row = prior_immediate_map[fid]
                if (rec.get("category") != prior_row.get("category")
                        or rec.get("claim") != prior_row.get("claim")):
                    _add_error(errors, "id-reassigned",
                               "ID %s changed category/claim from prior round" % fid, fid)
                if prior_row.get("disposition") in ("fixed", "rejected"):
                    if status != "carried" or rec.get("disposition") != prior_row.get("disposition"):
                        _add_error(errors, "prior-closed-changed",
                                   "prior closed row %s must stay status carried with unchanged disposition" % fid,
                                   fid)
        if status == "residue" and mode == "full":
            _add_error(errors, "residue-extra",
                       "residue row %s is only legal in c-h-only mode" % fid, fid)
    if mode == "c-h-only":
        if target_round == 1:
            _add_error(errors, "mode-invalid", "c-h-only mode requires a prior round")
        elif prior_immediate is not None:
            prior_open_ml = {
                rec["id"] for rec in prior_immediate["ledger"]
                if isinstance(rec, dict) and isinstance(rec.get("id"), str)
                and rec.get("disposition") == "open"
                and rec.get("severity") in ("MEDIUM", "LOW")
            }
            current_residue = {
                fid for fid, rec in ledger_by_id.items() if rec.get("status") == "residue"
            }
            for fid in sorted(prior_open_ml - current_residue):
                _add_error(errors, "residue-missing",
                           "prior open MEDIUM/LOW finding %s missing residue row" % fid, fid)
            for fid in sorted(current_residue - prior_open_ml):
                _add_error(errors, "residue-extra",
                           "residue row %s not in prior open MEDIUM/LOW set" % fid, fid)
    carried_entries = round_doc.get("carried") if isinstance(round_doc, dict) else None
    if isinstance(carried_entries, list):
        carried_map = {}
        for entry in carried_entries:
            if isinstance(entry, dict) and isinstance(entry.get("id"), str):
                carried_map[entry["id"]] = entry
        for fid, rec in ledger_by_id.items():
            if rec.get("status") == "carried":
                entry = carried_map.get(fid)
                raw_reason = rec.get("reason", "")
                reason = raw_reason if isinstance(raw_reason, str) else ""
                if (entry is None
                        or entry.get("disposition") != rec.get("disposition")
                        or entry.get("reason", "") != reason):
                    _add_error(errors, "carried-mismatch",
                               "round.json carried entry for %s does not match ledger" % fid, fid)
        for fid, entry in carried_map.items():
            rec = ledger_by_id.get(fid)
            if rec is None or rec.get("status") != "carried":
                _add_error(errors, "carried-mismatch",
                           "round.json carried entry %s has no matching carried ledger row" % fid,
                           fid)


def _validate_report_and_verdict(records, ledger_ids, report_text, round_doc, errors):
    if not isinstance(report_text, str) or not report_text.strip():
        _add_error(errors, "report-empty", "report.md must be non-empty")
        report_ids = set()
    else:
        report_ids = _report_ids(report_text)
    if report_ids != ledger_ids:
        _add_error(errors, "report-ledger-mismatch",
                   "report main-table IDs %s != ledger IDs %s" % (
                       sorted(report_ids), sorted(ledger_ids)))
    verdict = round_doc.get("verdict") if isinstance(round_doc, dict) else None
    count = len(records)
    if verdict == "zero-findings":
        if count != 0:
            _add_error(errors, "verdict-mismatch",
                       "verdict zero-findings requires 0 ledger rows, got %d" % count)
        if isinstance(report_text, str) and "zero-findings" not in report_text:
            _add_error(errors, "verdict-mismatch",
                       "zero-findings report must state the explicit zero-finding verdict")
    elif verdict == "findings":
        if count == 0:
            _add_error(errors, "verdict-mismatch",
                       "verdict findings requires at least one ledger row")


def _validate_digest(ledger_by_id, digest_doc, round_doc, target_round, repo,
                     prior_rounds, digest_verdicts, errors):
    if not isinstance(digest_doc, dict):
        _add_error(errors, "digest-schema", "digest.json must be a JSON object")
        entries = {}
    else:
        if not (_is_int(digest_doc.get("schema_version"))
                and digest_doc.get("schema_version") == 1):
            _add_error(errors, "digest-schema", "digest.json schema_version must be 1")
        if not (_is_int(digest_doc.get("round"))
                and digest_doc.get("round") == target_round):
            _add_error(errors, "digest-schema",
                       "digest.json round must equal the target round")
        if not isinstance(digest_doc.get("entries"), dict):
            _add_error(errors, "digest-schema", "digest.json entries must be an object")
            entries = {}
        else:
            entries = digest_doc["entries"]
    fixed_ids = sorted(fid for fid, rec in ledger_by_id.items()
                       if rec.get("disposition") == "fixed")
    for fid in entries:
        rec = ledger_by_id.get(fid)
        if rec is None or rec.get("disposition") != "fixed":
            _add_error(errors, "digest-orphan",
                       "digest entry %s has no fixed ledger row" % fid, fid)
    prov_map = (round_doc.get("digest_provenance")
                if isinstance(round_doc, dict)
                and isinstance(round_doc.get("digest_provenance"), dict) else {})
    for fid in prov_map:
        if fid not in fixed_ids:
            _add_error(errors, "digest-provenance-orphan",
                       "digest_provenance entry %s has no fixed ledger row" % fid, fid)
    expected_authority = {}
    prior_authority = _prior_authority_map(prior_rounds)
    for fid in fixed_ids:
        entry = entries.get(fid)
        raw_verdict = _entry_verdict(entry, repo)
        marker = prov_map.get(fid)
        prior_auth = prior_authority.get(fid)
        closure = False
        expected_auth = prior_auth
        verdict = raw_verdict
        if marker is None:
            _add_error(errors, "digest-provenance-missing",
                       "fixed ID %s lacks digest_provenance marker" % fid, fid)
            if raw_verdict != "match":
                _add_error(errors, "fixed-not-closed",
                           "fixed ID %s not closed: %s" % (fid, raw_verdict), fid)
        elif marker == "supplied":
            if prior_auth is None:
                if raw_verdict == "match":
                    closure = True
                    expected_auth = target_round
                else:
                    closure = False
                    expected_auth = None
                    _add_error(errors, "fixed-not-closed",
                               "fixed ID %s not closed: %s" % (fid, raw_verdict), fid)
            else:
                auth_entry = _authority_entry(prior_rounds, prior_auth, fid)
                if raw_verdict == "match":
                    closure = True
                    expected_auth = target_round if entry != auth_entry else prior_auth
                else:
                    if entry is not None and entry != auth_entry:
                        verdict = "invalid"
                    expected_auth = prior_auth
                    closure = False
                    _add_error(errors, "fixed-not-closed",
                               "fixed ID %s not closed: %s" % (fid, raw_verdict), fid)
        elif marker == "carried-authoritative":
            if prior_auth is None:
                _add_error(errors, "digest-provenance-invalid",
                           "carried-authoritative marker for %s without a prior authoritative round" % fid,
                           fid)
                closure = False
                expected_auth = None
                if raw_verdict != "match":
                    _add_error(errors, "fixed-not-closed",
                               "fixed ID %s not closed: %s" % (fid, raw_verdict), fid)
            else:
                auth_entry = _authority_entry(prior_rounds, prior_auth, fid)
                expected_auth = prior_auth
                if entry is None:
                    verdict = "missing-digest"
                    closure = False
                    _add_error(errors, "fixed-not-closed",
                               "fixed ID %s not closed: missing-digest" % fid, fid)
                elif entry != auth_entry:
                    verdict = "invalid"
                    closure = False
                    _add_error(errors, "carried-entry-mismatch",
                               "carried entry for %s differs from authoritative-round entry" % fid,
                               fid)
                    _add_error(errors, "fixed-not-closed",
                               "fixed ID %s not closed: invalid" % fid, fid)
                else:
                    closure = raw_verdict == "match"
                    if not closure:
                        _add_error(errors, "fixed-not-closed",
                                   "fixed ID %s not closed: %s" % (fid, raw_verdict), fid)
        elif marker == "carried-unverified":
            if prior_auth is not None:
                _add_error(errors, "digest-provenance-invalid",
                           "carried-unverified marker for %s while an authoritative round exists" % fid,
                           fid)
                expected_auth = prior_auth
                closure = False
                if raw_verdict != "match":
                    _add_error(errors, "fixed-not-closed",
                               "fixed ID %s not closed: %s" % (fid, raw_verdict), fid)
            else:
                expected_auth = None
                closure = False
                prior_entry = _prior_recent_fixed_entry(prior_rounds, fid)
                if entry is not None and prior_entry is not None and entry != prior_entry:
                    verdict = "invalid"
                    _add_error(errors, "carried-entry-mismatch",
                               "unverified carried entry for %s is not verbatim from the most recent fixed-declaration round" % fid,
                               fid)
                _add_error(errors, "carried-fixed-unverified",
                           "fixed ID %s is carried unverified (no authoritative round)" % fid, fid)
        else:
            _add_error(errors, "digest-provenance-invalid",
                       "invalid digest_provenance marker %r for %s" % (marker, fid), fid)
            closure = False
            expected_auth = prior_auth
            if raw_verdict != "match":
                _add_error(errors, "fixed-not-closed",
                           "fixed ID %s not closed: %s" % (fid, raw_verdict), fid)
        digest_verdicts[fid] = {
            "verdict": verdict,
            "closure_evidence": closure,
            "marker": marker if marker in PROVENANCE_MARKERS else None,
        }
        expected_authority[fid] = expected_auth
    recorded_auth = (round_doc.get("digest_authority")
                     if isinstance(round_doc, dict)
                     and isinstance(round_doc.get("digest_authority"), dict) else None)
    if fixed_ids:
        if recorded_auth is None:
            _add_error(errors, "digest-authority-missing",
                       "round.json must carry digest_authority when a fixed row exists")
        else:
            for fid in fixed_ids:
                if fid not in recorded_auth:
                    _add_error(errors, "digest-authority-missing",
                               "digest_authority missing key %s" % fid, fid)
                elif recorded_auth[fid] != expected_authority[fid]:
                    _add_error(errors, "digest-authority-mismatch",
                               "digest_authority[%s]=%r, expected %r" % (
                                   fid, recorded_auth[fid], expected_authority[fid]), fid)
            for fid in recorded_auth:
                if fid not in fixed_ids:
                    _add_error(errors, "digest-authority-mismatch",
                               "digest_authority extra key %s" % fid, fid)
    elif recorded_auth:
        for fid in recorded_auth:
            _add_error(errors, "digest-authority-mismatch",
                       "digest_authority extra key %s with no fixed rows" % fid, fid)
    return digest_verdicts


def _derive_delta(ledger_by_id, target_round, prior_rounds, digest_verdicts):
    prior_map = {}
    prior_num = None
    if target_round > 1 and (target_round - 1) in prior_rounds:
        prior_num = target_round - 1
        for rec in prior_rounds[prior_num]["ledger"]:
            if isinstance(rec, dict) and isinstance(rec.get("id"), str):
                if rec["id"] not in prior_map:
                    prior_map[rec["id"]] = rec
    new, resolved, carried_over, excluded_rejected = [], [], [], []
    for fid, rec in ledger_by_id.items():
        if fid not in prior_map:
            new.append(fid)
            continue
        disposition = rec.get("disposition")
        if disposition == "rejected":
            excluded_rejected.append(fid)
        elif (disposition == "fixed"
              and digest_verdicts.get(fid, {}).get("closure_evidence") is True):
            resolved.append(fid)
        else:
            carried_over.append(fid)
    return {
        "prior_round": prior_num,
        "new": sorted(new),
        "resolved": sorted(resolved),
        "carried_over": sorted(carried_over),
        "excluded_rejected": sorted(excluded_rejected),
    }


def _empty_delta():
    return {
        "prior_round": None,
        "new": [],
        "resolved": [],
        "carried_over": [],
        "excluded_rejected": [],
    }


def _check(spec_dir_arg, round_arg, repo_arg):
    spec_dir = Path(spec_dir_arg)
    if not spec_dir.is_dir():
        raise InputError("spec dir does not exist: %s" % spec_dir, "input-error")
    analyze_dir = spec_dir / "analyze-reports"
    if not analyze_dir.is_dir():
        raise InputError("analyze-reports/ not found under %s" % spec_dir, "input-error")
    rounds = _resolve_rounds(analyze_dir)
    if round_arg is not None:
        if not isinstance(round_arg, str) or not ROUND_ARG_RE.match(round_arg):
            raise InputError("--round must be two or more digits (e.g. 01)", "input-error")
        target_round = int(round_arg)
        if target_round < 1:
            raise InputError("--round must be positive", "input-error")
    else:
        if not rounds:
            raise InputError("no round-NN directory under %s" % analyze_dir, "input-error")
        target_round = max(rounds)
    if target_round not in rounds:
        raise InputError("target round round-%02d not found" % target_round, "input-error")
    repo = _resolve_repo(spec_dir, repo_arg)
    prior_rounds = {}
    for number in sorted(rounds):
        if number < target_round:
            prior_rounds[number] = _load_round(rounds[number], number)
    if target_round > 1 and (target_round - 1) not in prior_rounds:
        raise InputError("prior round round-%02d is missing" % (target_round - 1), "input-error")
    info = _load_round(rounds[target_round], target_round)
    errors = []
    warnings = []
    round_doc = _validate_round_doc(info["round"], target_round, errors)
    mode = round_doc.get("mode") if isinstance(round_doc, dict) else None
    ledger_by_id, ledger_ids = _validate_ledger(info["ledger"], target_round, errors)
    _validate_continuity(ledger_by_id, ledger_ids, target_round, prior_rounds,
                         mode, round_doc, errors)
    _validate_report_and_verdict(info["ledger"], ledger_ids, info["report"],
                                 round_doc, errors)
    digest_verdicts = {}
    _validate_digest(ledger_by_id, info["digest"], round_doc, target_round, repo,
                     prior_rounds, digest_verdicts, errors)
    delta = _derive_delta(ledger_by_id, target_round, prior_rounds, digest_verdicts)
    errors.sort(key=lambda item: (item.get("code", ""), item.get("id", ""),
                                  item.get("message", "")))
    status = "ok" if not errors else "fail"
    exit_code = 0 if not errors else 1
    payload = {
        "schema_version": 1,
        "status": status,
        "exit_code": exit_code,
        "spec_dir": str(spec_dir),
        "repo": str(repo),
        "round": target_round,
        "round_dir": str(rounds[target_round]),
        "errors": errors,
        "warnings": warnings,
        "ledger": {"count": len(info["ledger"]), "ids": sorted(ledger_ids)},
        "digest_verdicts": digest_verdicts,
        "delta": delta,
    }
    return exit_code, payload


def _print_human(payload):
    print("status: %s" % payload["status"])
    print("round: %s" % payload["round"])
    print("ledger: %d finding(s)" % payload["ledger"]["count"])
    delta = payload["delta"]
    print("delta: new=%s resolved=%s carried_over=%s excluded_rejected=%s" % (
        delta["new"], delta["resolved"], delta["carried_over"], delta["excluded_rejected"]))
    for fid in sorted(payload["digest_verdicts"]):
        result = payload["digest_verdicts"][fid]
        print("digest %s: %s (closure_evidence=%s, marker=%s)" % (
            fid, result["verdict"], result["closure_evidence"], result["marker"]))
    for error in payload["errors"]:
        label = error.get("code", "error")
        if error.get("id"):
            label += " [%s]" % error["id"]
        print("error: %s: %s" % (label, error.get("message", "")))


def main(argv=None):
    _sig_guard(argv, declared=["--spec-dir", "--round", "--repo", "--json"])
    parser = argparse.ArgumentParser(
        prog="analyze-report-check.py",
        description="Read-only deterministic checker for persisted analyze reports, "
                    "findings ledgers and after-text digests.",
    )
    _sig_configure(parser)
    parser.add_argument("--spec-dir", required=True,
                        help="spec directory containing analyze-reports/")
    parser.add_argument("--round", default=None,
                        help="target round number (default: max existing round-NN)")
    parser.add_argument("--repo", default=None,
                        help="repository root for repo-relative loci "
                             "(default: nearest ancestor of --spec-dir containing .specify/)")
    parser.add_argument("--json", action="store_true",
                        help="emit structured JSON verdict instead of text")
    args = parser.parse_args(argv)
    try:
        exit_code, payload = _check(args.spec_dir, args.round, args.repo)
    except InputError as exc:
        payload = {
            "schema_version": 1,
            "status": "input-error",
            "exit_code": 2,
            "spec_dir": str(args.spec_dir),
            "repo": args.repo,
            "round": None,
            "errors": [{"code": exc.code, "message": exc.message}],
            "warnings": [],
            "ledger": {"count": 0, "ids": []},
            "digest_verdicts": {},
            "delta": _empty_delta(),
        }
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
        else:
            print("input-error: %s" % exc.message, file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        _print_human(payload)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
