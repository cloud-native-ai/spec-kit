#!/usr/bin/env python3
"""validate-checklist.py — deterministic read-only checklist gate.

Program-First: the checklist gate's propositions are fixed, textual and decidable, so a
program judges them and prints a verdict. This engine is the single machine-readable
definition point for every closed vocabulary and numeric threshold of feature 127:

* default structural mode — five checks in fixed order:
  ``chk-contiguous``, ``traceability``, ``forbidden-leading``, ``file-line``,
  ``soft-cap`` (its finding label is ``soft-cap-overflow-undeclared`` and the
  unresolvable-repo finding label is ``repo-unresolvable``);
* ``--lint <RULES>`` mode — the three mechanical lint rules
  ``scope-predicate-drift``, ``modal-verb-consistency``,
  ``credential-channel-cross-reference`` (or ``all``), with the rule name as the
  ``checks[].label`` and ``findings[].label``.

Exit codes: 0 = no error finding (warnings and degraded allowed), 1 = at least one
error finding, 2 = input/parse/argument error. Read-only: no write point of any kind.

Usage: python3 validate-checklist.py <checklist.md> [--requirements <path>]
       [--repo <root>] [--json] [--lint <RULES>]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

EXIT_OK = 0
EXIT_ERROR = 1
EXIT_INPUT = 2

STATUS_OK = "ok"
STATUS_ERROR = "error"
STATUS_DEGRADED = "degraded"

CHECK_LABELS = (
    "chk-contiguous",
    "traceability",
    "forbidden-leading",
    "file-line",
    "soft-cap",
)
LINT_RULES = (
    "scope-predicate-drift",
    "modal-verb-consistency",
    "credential-channel-cross-reference",
)
FORBIDDEN_LEADING = ("Verify", "Test", "Confirm", "Check")
TRACE_MARKERS = ("[Gap]", "[Ambiguity]", "[Conflict]", "[Assumption]")
MODAL_VERBS = {
    "strong": ("MUST", "MUST NOT", "SHALL", "SHALL NOT"),
    "medium": ("SHOULD", "SHOULD NOT"),
    "weak": ("MAY",),
}
CREDENTIAL_TERMS = ("credential", "credentials", "凭据")
CHANNEL_TERMS = ("channel", "channels", "通道")
QUANTIFIERS = (
    "all", "every", "each", "any", "no", "none", "only", "both",
    "at least", "at most", "exactly", "always", "never",
    "所有", "每个", "任一", "仅", "至少", "至多", "恰好", "全部",
)
CONDITION_LEADERS = (
    "when", "if", "unless", "whenever", "while", "only when", "only if",
    "except", "当", "若", "除非",
)
QUESTION_AUXILIARIES = (
    "Are", "Is", "Do", "Does", "Did", "Can", "Could", "Will", "Would",
    "Should", "Shall", "May", "Must", "Has", "Have", "Had",
)
PREDICATE_LEADERS = (
    "defined", "define", "specified", "documented", "quantified", "clarified",
    "addressed", "included", "excluded", "required", "consistent",
    "measurable", "measured", "covered", "identified", "validated",
    "verified", "tracked", "mapped", "referenced", "resolved", "tested",
    "described", "listed",
)
TRACEABILITY_FLOOR_PERCENT = 80
SOFT_CAP_ITEMS = 40

ASCII_LOWER_TABLE = str.maketrans(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz"
)

ITEM_CANDIDATE_RE = re.compile(r"^\s*-\s*\[([ xX])\]")
CANONICAL_ITEM_RE = re.compile(r"^\s*-\s*\[[ xX]\]\s+CHK(\d{3})(?:\s+(.*))?$")
HEADING_RE = re.compile(r"^\s*(#{1,6})\s+(.*?)\s*$")
SOFT_CAP_DECL_RE = re.compile(r"^\s*\*\*Overflow\*\*\s*[:：]\s*(.*)$")
DEFINITION_RE = re.compile(
    r"^\s*-\s*\*\*(FR|SC)-(\d+)([a-z]?)\*\*\s*[:：]?\s*(.*)$"
)
FR_REF_RE = re.compile(r"\bFR-(\d+)\b")
SC_REF_RE = re.compile(r"\bSC-(\d+)\b")
US_REF_RE = re.compile(r"\bUS-(\d+)\b")
USER_STORY_REF_RE = re.compile(r"\bUser\s+Story\s+(\d+)\b", re.I)
EDGE_CASE_RE = re.compile(r"\bEdge\s+Cases?\b", re.I)
CLAUSE_REF_RE = re.compile(r"\bC-(\d+)\b")
REQ_SECTION_RE = re.compile(r"\[Req\s+§([^\]]+)\]")
BARE_SECTION_RE = re.compile(r"(?:^|\s)§\s*([^\s,;，。；：()\[\]）]+)")
FILE_LINE_RE = re.compile(
    r"(?<![A-Za-z0-9_./-])"
    r"(?P<path>(?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+\.[A-Za-z0-9]+)"
    r":(?P<line>-?[A-Za-z0-9_]+)"
)
WORD_RE = re.compile(r"[A-Za-z][A-Za-z-]*")


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #


class Finding:
    __slots__ = ("label", "severity", "line", "message", "owner")

    def __init__(self, label, severity, line, message, owner):
        self.label = label
        self.severity = severity
        self.line = line
        self.message = message
        self.owner = owner

    def to_dict(self):
        return {
            "label": self.label,
            "severity": self.severity,
            "line": self.line,
            "message": self.message,
        }


def _ascii_lower(text):
    return text.translate(ASCII_LOWER_TABLE)


def _strip_code_spans(text):
    out = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] != "`":
            out.append(text[i])
            i += 1
            continue
        j = i
        while j < n and text[j] == "`":
            j += 1
        run = j - i
        k = j
        close = -1
        while k < n:
            if text[k] == "`":
                m = k
                while m < n and text[m] == "`":
                    m += 1
                if m - k == run:
                    close = k
                    break
                k = m
            else:
                k += 1
        if close < 0:
            out.append(text[i:j])
            i = j
        else:
            i = close + run
    return "".join(out)


def _fence_flags(lines):
    flags = []
    fence = None
    for line in lines:
        stripped = line.strip()
        if fence is None:
            if stripped.startswith("```"):
                fence = "`"
                flags.append(True)
            elif stripped.startswith("~~~"):
                fence = "~"
                flags.append(True)
            else:
                flags.append(False)
        else:
            flags.append(True)
            if stripped.startswith(fence * 3):
                fence = None
    return flags


def _normalize_key(text):
    t = text.replace("`", "")
    t = t.replace("**", "").replace("__", "")
    t = t.strip()
    t = re.sub(r"^\s*[-*+]\s+", "", t)
    t = _ascii_lower(t)
    t = re.sub(r"\s+", " ", t).strip()
    t = t.rstrip(".,;:!?。，；：！？")
    return t.strip()


def _strip_markdown(text):
    t = text.replace("`", "")
    t = t.replace("**", "").replace("__", "")
    t = t.strip()
    t = re.sub(r"^\s*[-*+]\s+", "", t)
    return t


def _norm_id(prefix, digits):
    return "%s-%03d" % (prefix, int(digits))


def _norm_clause(digits):
    return "C-%02d" % int(digits)


# --------------------------------------------------------------------------- #
# model parsing
# --------------------------------------------------------------------------- #


class RequirementsIndex:
    def __init__(self):
        self.lines = []
        self.fr_ids = set()
        self.sc_ids = set()
        self.definitions = []
        self.sections = []
        self.user_stories = set()
        self.edge_case_section = False
        self.clause_tokens = set()


def _parse_requirements(text):
    index = RequirementsIndex()
    lines = text.splitlines()
    index.lines = lines
    flags = _fence_flags(lines)
    heading_found = False
    in_clarifications = False
    for lineno, raw in enumerate(lines, 1):
        if flags[lineno - 1]:
            continue
        heading = HEADING_RE.match(raw)
        if heading:
            heading_found = True
            level = len(heading.group(1))
            title = heading.group(2).strip()
            index.sections.append((lineno, level, title))
            if level <= 2:
                in_clarifications = title.lower().startswith("clarifications")
            story = re.match(r"^User\s+Story\s+(\d+)\b", title, re.I)
            if story:
                index.user_stories.add("US-%d" % int(story.group(1)))
            if re.search(r"\bEdge\s+Cases?\b", title, re.I):
                index.edge_case_section = True
        for clause in CLAUSE_REF_RE.finditer(raw):
            index.clause_tokens.add(_norm_clause(clause.group(1)))
        definition = DEFINITION_RE.match(raw)
        if definition:
            kind = definition.group(1)
            number = int(definition.group(2))
            norm = _norm_id(kind, number)
            if kind == "FR":
                index.fr_ids.add(norm)
            else:
                index.sc_ids.add(norm)
            index.definitions.append({
                "kind": kind,
                "id": norm,
                "number": number,
                "line": lineno,
                "text": definition.group(4).strip(),
                "in_clarifications": in_clarifications,
            })
    if not heading_found or not (index.fr_ids or index.sc_ids):
        raise ValueError("requirements file is unparsable (no heading/definition)")
    return index


def _parse_items(lines):
    flags = _fence_flags(lines)
    items = []
    in_clarifications = False
    for lineno, raw in enumerate(lines, 1):
        if not flags[lineno - 1]:
            heading = HEADING_RE.match(raw)
            if heading and len(heading.group(1)) <= 2:
                in_clarifications = (
                    heading.group(2).strip().lower().startswith("clarifications")
                )
        if flags[lineno - 1]:
            continue
        candidate = ITEM_CANDIDATE_RE.match(raw)
        if not candidate:
            continue
        checked = candidate.group(1)
        canonical = CANONICAL_ITEM_RE.match(raw)
        if canonical:
            raw_id = "CHK" + canonical.group(1)
            number = int(canonical.group(1))
            text = (canonical.group(2) or "").strip()
            format_valid = True
        else:
            raw_id = ""
            number = None
            remainder = raw[candidate.end():].lstrip()
            token = re.match(r"(CHK\S*)", remainder)
            if token:
                raw_id = token.group(1)
                text = remainder[len(raw_id):].strip()
                exact = re.fullmatch(r"CHK(\d{3})", raw_id)
                if exact:
                    number = int(exact.group(1))
            else:
                text = remainder.strip()
            format_valid = False
        items.append({
            "line": lineno,
            "checked": checked,
            "raw_id": raw_id,
            "number": number,
            "format_valid": format_valid,
            "text": text,
            "in_clarifications": in_clarifications,
        })
    return items


def _resolve_requirements_path(checklist_path, explicit):
    if explicit:
        return Path(explicit)
    if checklist_path.parent.name == "checklists":
        return checklist_path.parent.parent / "requirements.md"
    return checklist_path.parent / "requirements.md"


def _derive_repo_root(checklist_path):
    try:
        here = checklist_path.resolve().parent
    except OSError:
        return None
    for candidate in [here] + list(here.parents):
        if (candidate / ".git").exists():
            return candidate
    return None


def _section_resolves(name, sections):
    ref = _normalize_key(name)
    if not ref:
        return False
    for _, _, title in sections:
        title_norm = _normalize_key(title)
        if ref in title_norm:
            return True
        tokens = re.split(r"[^0-9a-z\u4e00-\u9fff]+", title_norm)
        if ref in tokens:
            return True
    return False


def _section_definitions(name, req):
    lines = req.lines
    for pos, (lineno, level, title) in enumerate(req.sections):
        if _normalize_key(name) not in _normalize_key(title):
            continue
        end = len(lines) + 1
        for lineno2, level2, _title2 in req.sections[pos + 1:]:
            if level2 <= level:
                end = lineno2
                break
        return [
            d for d in req.definitions
            if lineno < d["line"] < end and not d["in_clarifications"]
        ]
    return []


# --------------------------------------------------------------------------- #
# traceability analysis
# --------------------------------------------------------------------------- #


def _analyze_trace(text, req):
    """Return (traceable, dangling_token_list) for one checklist item body."""
    traceable = False
    dangling = []
    if any(marker in text for marker in TRACE_MARKERS):
        traceable = True
    for match in FR_REF_RE.finditer(text):
        traceable = True
        norm = _norm_id("FR", match.group(1))
        if norm not in req.fr_ids:
            dangling.append(norm)
    for match in SC_REF_RE.finditer(text):
        traceable = True
        norm = _norm_id("SC", match.group(1))
        if norm not in req.sc_ids:
            dangling.append(norm)
    for match in US_REF_RE.finditer(text):
        traceable = True
        norm = "US-%d" % int(match.group(1))
        if norm not in req.user_stories:
            dangling.append(norm)
    for match in USER_STORY_REF_RE.finditer(text):
        traceable = True
        norm = "US-%d" % int(match.group(1))
        if norm not in req.user_stories:
            dangling.append("User Story %s" % match.group(1))
    for match in EDGE_CASE_RE.finditer(text):
        traceable = True
        if not req.edge_case_section:
            dangling.append("Edge Case")
    for match in REQ_SECTION_RE.finditer(text):
        traceable = True
        name = match.group(1).strip()
        if not _section_resolves(name, req.sections):
            dangling.append("[Req §%s]" % name)
    for match in CLAUSE_REF_RE.finditer(text):
        traceable = True
        norm = _norm_clause(match.group(1))
        if norm not in req.clause_tokens:
            dangling.append(norm)
    return traceable, dangling


def _scan_summary(lines, items, req):
    traceable = 0
    for item in items:
        is_traceable, _dangling = _analyze_trace(item["text"], req)
        if is_traceable:
            traceable += 1
    total = len(items)
    ratio = round(traceable / total, 4) if total else 0.0
    return {
        "lines": len(lines),
        "items": total,
        "traceable": traceable,
        "traceability_ratio": ratio,
    }


# --------------------------------------------------------------------------- #
# structural checks
# --------------------------------------------------------------------------- #


def _check_chk_contiguous(items, findings):
    label = "chk-contiguous"
    seen = set()
    expected = 1
    for item in items:
        if not item["format_valid"]:
            detail = item["raw_id"] or "(missing id)"
            findings.append(Finding(
                label, "error", item["line"],
                "malformed checklist item '%s'; canonical form is '- [ ] CHK### <text>'"
                % detail, label,
            ))
            continue
        number = item["number"]
        if number in seen:
            findings.append(Finding(
                label, "error", item["line"],
                "duplicate CHK identifier CHK%03d" % number, label,
            ))
            continue
        if number < expected:
            findings.append(Finding(
                label, "error", item["line"],
                "CHK identifier out of order: found CHK%03d, expected CHK%03d"
                % (number, expected), label,
            ))
            seen.add(number)
            continue
        if number > expected:
            findings.append(Finding(
                label, "error", item["line"],
                "missing CHK identifier: expected CHK%03d before CHK%03d"
                % (expected, number), label,
            ))
        seen.add(number)
        expected = number + 1


def _check_traceability(items, req, findings):
    label = "traceability"
    traceable = 0
    for item in items:
        is_traceable, dangling = _analyze_trace(item["text"], req)
        if is_traceable:
            traceable += 1
        else:
            findings.append(Finding(
                label, "warning", item["line"],
                "checklist item lacks a trace element (requirement anchor or TRACE_MARKERS)"
                , label,
            ))
        for token in dangling:
            findings.append(Finding(
                label, "error", item["line"],
                "dangling trace anchor '%s'" % token, label,
            ))
    total = len(items)
    if traceable * 100 < TRACEABILITY_FLOOR_PERCENT * total:
        findings.append(Finding(
            label, "error", 1,
            "traceability ratio %d/%d is below TRACEABILITY_FLOOR_PERCENT (%d%%)"
            % (traceable, total, TRACEABILITY_FLOOR_PERCENT), label,
        ))


def _check_forbidden_leading(items, findings):
    label = "forbidden-leading"
    forbidden = {word.lower() for word in FORBIDDEN_LEADING}
    for item in items:
        text = item["text"]
        stripped = re.sub(r"^[\s\W_]+", "", text)
        match = re.match(r"([A-Za-z]+)", stripped)
        if not match:
            continue
        word = match.group(1)
        if word.lower() in forbidden:
            findings.append(Finding(
                label, "error", item["line"],
                "item starts with forbidden leading word '%s'" % word, label,
            ))


def _check_file_line(items, repo_root, repo_unresolvable, findings):
    label = "file-line"
    if repo_unresolvable or repo_root is None:
        findings.append(Finding(
            "repo-unresolvable", "warning", 1,
            "repository root unresolvable for file-line check; pass --repo",
            label,
        ))
        return
    root_real = os.path.realpath(str(repo_root))
    for item in items:
        for match in FILE_LINE_RE.finditer(item["text"]):
            path_raw = match.group("path")
            line_raw = match.group("line")
            raw_ref = "%s:%s" % (path_raw, line_raw)
            joined = os.path.join(root_real, path_raw)
            target_real = os.path.realpath(joined)
            try:
                inside = os.path.commonpath([root_real, target_real]) == root_real
            except ValueError:
                inside = False
            if not inside:
                findings.append(Finding(
                    label, "error", item["line"],
                    "file:line reference '%s' escapes the repository root" % raw_ref,
                    label,
                ))
                continue
            target = Path(target_real)
            if not target.is_file():
                findings.append(Finding(
                    label, "error", item["line"],
                    "file:line reference '%s' points to a missing file" % raw_ref,
                    label,
                ))
                continue
            if not re.fullmatch(r"-?\d+", line_raw):
                findings.append(Finding(
                    label, "error", item["line"],
                    "file:line reference '%s' has a non-numeric line number" % raw_ref,
                    label,
                ))
                continue
            lineno = int(line_raw)
            if lineno <= 0:
                findings.append(Finding(
                    label, "error", item["line"],
                    "file:line reference '%s' has a non-positive line number" % raw_ref,
                    label,
                ))
                continue
            try:
                target_lines = target.read_text(
                    encoding="utf-8", errors="replace"
                ).splitlines()
            except OSError:
                findings.append(Finding(
                    label, "error", item["line"],
                    "file:line reference '%s' target is unreadable" % raw_ref,
                    label,
                ))
                continue
            if lineno > len(target_lines):
                findings.append(Finding(
                    label, "error", item["line"],
                    "file:line reference '%s' exceeds file length (%d lines)"
                    % (raw_ref, len(target_lines)), label,
                ))


def _check_soft_cap(lines, items, findings):
    label = "soft-cap"
    if len(items) <= SOFT_CAP_ITEMS:
        return
    flags = _fence_flags(lines)
    declared = False
    for lineno, raw in enumerate(lines, 1):
        if flags[lineno - 1]:
            continue
        if re.match(r"^\s*##\s", raw):
            break
        match = SOFT_CAP_DECL_RE.match(raw)
        if match and match.group(1).strip():
            declared = True
            break
    if not declared:
        findings.append(Finding(
            "soft-cap-overflow-undeclared", "warning", 1,
            "item count %d exceeds SOFT_CAP_ITEMS (%d) without a non-empty "
            "**Overflow**: declaration in the header meta block"
            % (len(items), SOFT_CAP_ITEMS), label,
        ))


def _build_report(file_arg, lines, items, req, findings, check_order, degraded_label=None):
    findings.sort(key=lambda f: f.line)
    checks = []
    for label in check_order:
        owned = [f for f in findings if f.owner == label]
        has_error = any(f.severity == "error" for f in owned)
        if has_error:
            status = "fail"
        elif degraded_label == label:
            status = "degraded"
        else:
            status = "pass"
        checks.append({"label": label, "status": status, "count": len(owned)})
    errors = sum(1 for f in findings if f.severity == "error")
    warnings = sum(1 for f in findings if f.severity == "warning")
    if errors:
        status = STATUS_ERROR
    elif any(c["status"] == "degraded" for c in checks):
        status = STATUS_DEGRADED
    else:
        status = STATUS_OK
    return {
        "file": file_arg,
        "status": status,
        "checks": checks,
        "errors": errors,
        "warnings": warnings,
        "findings": [f.to_dict() for f in findings],
        "scanned": _scan_summary(lines, items, req),
    }


def _run_structural(file_arg, lines, items, req, repo_root, repo_unresolvable):
    findings = []
    _check_chk_contiguous(items, findings)
    _check_traceability(items, req, findings)
    _check_forbidden_leading(items, findings)
    _check_file_line(items, repo_root, repo_unresolvable, findings)
    _check_soft_cap(lines, items, findings)
    degraded_label = "file-line" if repo_unresolvable or repo_root is None else None
    return _build_report(
        file_arg, lines, items, req, findings, CHECK_LABELS,
        degraded_label=degraded_label,
    )


# --------------------------------------------------------------------------- #
# lint helpers (shared vocabulary)
# --------------------------------------------------------------------------- #


def _build_modal_pattern(ignore_case):
    tokens = []
    for tier_tokens in MODAL_VERBS.values():
        tokens.extend(tier_tokens)
    tokens = sorted(tokens, key=len, reverse=True)
    parts = [r"\s+".join(re.escape(word) for word in token.split()) for token in tokens]
    flags = re.IGNORECASE if ignore_case else 0
    return re.compile(
        r"(?<![A-Za-z])(?:" + "|".join(parts) + r")(?![A-Za-z])", flags
    )


MODAL_TOKEN_RE = _build_modal_pattern(True)
CANONICAL_MODAL_RE = _build_modal_pattern(False)


def _canonical_modal_tier(norm_token):
    for tier, tokens in MODAL_VERBS.items():
        if norm_token in tokens:
            return tier
    return None


def _extract_modal_info(text):
    clean = _strip_code_spans(text)
    tiers = set()
    variants = []
    for match in MODAL_TOKEN_RE.finditer(clean):
        raw = match.group(0)
        norm = re.sub(r"\s+", " ", raw)
        tier = _canonical_modal_tier(norm)
        if tier is not None:
            tiers.add(tier)
        else:
            variants.append(raw)
    return tiers, variants


def _build_condition_pattern():
    ascii_leaders = sorted(
        [l for l in CONDITION_LEADERS if re.search(r"[A-Za-z]", l)],
        key=len, reverse=True,
    )
    cjk_leaders = sorted(
        [l for l in CONDITION_LEADERS if not re.search(r"[A-Za-z]", l)],
        key=len, reverse=True,
    )
    parts = []
    if ascii_leaders:
        parts.append(
            r"(?<![A-Za-z])(?:"
            + "|".join(re.escape(leader) for leader in ascii_leaders)
            + r")(?![A-Za-z])"
        )
    for leader in cjk_leaders:
        parts.append(re.escape(leader))
    return re.compile("|".join(parts))


CONDITION_RE = _build_condition_pattern()
CONDITION_DELIMS = ",;.!?。，；！？"


def _extract_quantifiers(text):
    norm = _normalize_key(text)
    found = set()
    for term in QUANTIFIERS:
        if re.search(r"[A-Za-z]", term):
            pattern = (
                r"(?<![a-z0-9_])" + re.escape(term) + r"(?![a-z0-9_])"
            )
            if re.search(pattern, norm):
                found.add(term)
        else:
            if term in norm:
                found.add(term)
    return found


def _extract_conditions(text):
    norm = _normalize_key(text)
    found = set()
    for match in CONDITION_RE.finditer(norm):
        rest = norm[match.end():]
        end = len(rest)
        for idx, char in enumerate(rest):
            if char in CONDITION_DELIMS:
                end = idx
                break
        clause = _normalize_key(norm[match.start():match.end() + end])
        if clause:
            found.add(clause)
    return found


def _definition_subject(text):
    stripped = _strip_markdown(text)
    match = CANONICAL_MODAL_RE.search(stripped)
    if not match:
        return set()
    phrase = _normalize_key(stripped[:match.start()])
    return {phrase} if phrase else set()


def _question_subject(text):
    stripped = _strip_markdown(text)
    first = re.match(r"^\s*([A-Za-z]+)\b", stripped)
    if not first:
        return None
    auxiliaries = {word.lower() for word in QUESTION_AUXILIARIES}
    if first.group(1).lower() not in auxiliaries:
        return None
    remainder = stripped[first.end():]
    leaders = {word.lower() for word in PREDICATE_LEADERS}
    cut = None
    for word_match in WORD_RE.finditer(remainder):
        if word_match.group(0).lower() in leaders:
            cut = word_match.start()
            break
    if cut is None:
        end = len(remainder)
        for idx, char in enumerate(remainder):
            if char in "?？.!。":
                end = idx
                break
        phrase = remainder[:end]
    else:
        phrase = remainder[:cut]
    phrase_norm = _normalize_key(phrase)
    return {phrase_norm} if phrase_norm else set()


def _item_subject(text):
    question = _question_subject(text)
    if question is not None:
        return question
    return _definition_subject(text)


def _predicate_dims(text, is_item):
    return {
        "quantifier": _extract_quantifiers(text),
        "condition": _extract_conditions(text),
        "subject": _item_subject(text) if is_item else _definition_subject(text),
    }


def _strip_question_auxiliary(text):
    stripped = text.lstrip()
    first = re.match(r"^([A-Za-z]+)\b", stripped)
    if first:
        auxiliaries = {word.lower() for word in QUESTION_AUXILIARIES}
        if first.group(1).lower() in auxiliaries:
            return stripped[first.end():]
    return stripped


def _referenced_def_ids(text):
    ids = []
    seen = set()
    for match in FR_REF_RE.finditer(text):
        norm = _norm_id("FR", match.group(1))
        if norm not in seen:
            seen.add(norm)
            ids.append(norm)
    for match in SC_REF_RE.finditer(text):
        norm = _norm_id("SC", match.group(1))
        if norm not in seen:
            seen.add(norm)
            ids.append(norm)
    return ids


def _fr_sc_pairs(defs):
    def_map = {d["id"]: d for d in defs}
    pairs = []
    seen = set()

    def add(fr_def, sc_def):
        key = (fr_def["id"], sc_def["id"])
        if key not in seen:
            seen.add(key)
            pairs.append((fr_def, sc_def))

    for definition in defs:
        if definition["kind"] != "SC":
            continue
        idx = definition["text"].find("承载")
        if idx == -1:
            continue
        tail = definition["text"][idx:]
        for match in FR_REF_RE.finditer(tail):
            fr_id = _norm_id("FR", match.group(1))
            fr_def = def_map.get(fr_id)
            if fr_def and fr_def["kind"] == "FR":
                add(fr_def, definition)
    for definition in defs:
        if definition["kind"] != "FR":
            continue
        for match in SC_REF_RE.finditer(definition["text"]):
            sc_id = _norm_id("SC", match.group(1))
            sc_def = def_map.get(sc_id)
            if sc_def and sc_def["kind"] == "SC":
                add(definition, sc_def)
    return pairs


# --------------------------------------------------------------------------- #
# lint rules
# --------------------------------------------------------------------------- #


def _lint_scope_predicate_drift(items, req):
    rule = "scope-predicate-drift"
    findings = []
    defs = [d for d in req.definitions if not d["in_clarifications"]]
    def_map = {d["id"]: d for d in defs}

    def compare(src_desc, src_line, src_dims, tgt_desc, tgt_line, tgt_dims):
        for dim in ("quantifier", "condition", "subject"):
            src_vals = src_dims[dim]
            tgt_vals = tgt_dims[dim]
            if src_vals and tgt_vals and src_vals != tgt_vals:
                findings.append(Finding(
                    rule, "error", tgt_line,
                    "%s: %s drift — %s (line %d) vs %s (line %d): {%s} != {%s}"
                    % (
                        rule, dim, src_desc, src_line, tgt_desc, tgt_line,
                        ", ".join(sorted(src_vals)),
                        ", ".join(sorted(tgt_vals)),
                    ),
                    rule,
                ))

    pair_keys = set()

    def add_pair(src_def, tgt_item):
        key = (src_def["id"], tgt_item["line"])
        if key in pair_keys:
            return
        pair_keys.add(key)
        src_dims = _predicate_dims(src_def["text"], is_item=False)
        tgt_dims = _predicate_dims(tgt_item["text"], is_item=True)
        compare(
            src_def["id"], src_def["line"], src_dims,
            "checklist item", tgt_item["line"], tgt_dims,
        )

    for item in items:
        if item["in_clarifications"]:
            continue
        for def_id in _referenced_def_ids(item["text"]):
            src_def = def_map.get(def_id)
            if src_def:
                add_pair(src_def, item)
        for match in REQ_SECTION_RE.finditer(item["text"]):
            for src_def in _section_definitions(match.group(1), req):
                add_pair(src_def, item)

    for fr_def, sc_def in _fr_sc_pairs(defs):
        src_dims = _predicate_dims(fr_def["text"], is_item=False)
        tgt_dims = _predicate_dims(sc_def["text"], is_item=False)
        compare(fr_def["id"], fr_def["line"], src_dims,
                sc_def["id"], sc_def["line"], tgt_dims)
    return findings


def _lint_modal_verb_consistency(items, req):
    rule = "modal-verb-consistency"
    findings = []
    defs = [d for d in req.definitions if not d["in_clarifications"]]
    def_map = {d["id"]: d for d in defs}

    def tier_text(tiers):
        return "/".join(sorted(tiers))

    for definition in defs:
        tiers, variants = _extract_modal_info(definition["text"])
        for variant in variants:
            findings.append(Finding(
                rule, "error", definition["line"],
                "%s: modal variant '%s' on %s definition line; use the canonical "
                "uppercase form from MODAL_VERBS"
                % (rule, variant, definition["id"]), rule,
            ))
        if definition["kind"] == "FR" and not tiers and not variants:
            findings.append(Finding(
                rule, "error", definition["line"],
                "%s: %s definition line lacks a canonical modal verb from MODAL_VERBS"
                % (rule, definition["id"]), rule,
            ))

    for fr_def, sc_def in _fr_sc_pairs(defs):
        fr_tiers, _fr_variants = _extract_modal_info(fr_def["text"])
        sc_tiers, _sc_variants = _extract_modal_info(sc_def["text"])
        if fr_tiers and sc_tiers and fr_tiers != sc_tiers:
            findings.append(Finding(
                rule, "error", sc_def["line"],
                "%s: modal tier mismatch — %s (line %d, %s) vs %s (line %d, %s)"
                % (
                    rule, fr_def["id"], fr_def["line"], tier_text(fr_tiers),
                    sc_def["id"], sc_def["line"], tier_text(sc_tiers),
                ),
                rule,
            ))

    for item in items:
        if item["in_clarifications"]:
            continue
        item_tiers, _item_variants = _extract_modal_info(
            _strip_question_auxiliary(item["text"])
        )
        if not item_tiers:
            continue
        for def_id in _referenced_def_ids(item["text"]):
            definition = def_map.get(def_id)
            if not definition:
                continue
            def_tiers, _def_variants = _extract_modal_info(definition["text"])
            if def_tiers and def_tiers != item_tiers:
                findings.append(Finding(
                    rule, "error", item["line"],
                    "%s: modal tier mismatch — %s (line %d, %s) vs checklist item "
                    "(line %d, %s)"
                    % (
                        rule, definition["id"], definition["line"],
                        tier_text(def_tiers), item["line"], tier_text(item_tiers),
                    ),
                    rule,
                ))
    return findings


def _triggered_by(text, terms):
    lowered = _ascii_lower(text)
    for term in terms:
        if re.search(r"[A-Za-z]", term):
            pattern = (
                r"(?<![a-z])" + re.escape(_ascii_lower(term)) + r"(?![a-z])"
            )
            if re.search(pattern, lowered):
                return True
        else:
            if term in text:
                return True
    return False


def _lint_credential_channel(items, req):
    rule = "credential-channel-cross-reference"
    findings = []
    defs = [d for d in req.definitions if not d["in_clarifications"]]
    def_map = {d["id"]: d for d in defs}
    flags = {}
    for definition in defs:
        flags[definition["id"]] = {
            "cred": _triggered_by(definition["text"], CREDENTIAL_TERMS),
            "chan": _triggered_by(definition["text"], CHANNEL_TERMS),
        }

    emitted = set()

    def add(finding):
        key = (finding.line, finding.message)
        if key in emitted:
            return
        emitted.add(key)
        findings.append(finding)

    def refs_of(definition):
        return _referenced_def_ids(definition["text"])

    for definition in defs:
        info = flags[definition["id"]]
        if not (info["cred"] or info["chan"]):
            continue
        refs = refs_of(definition)
        for ref_id in refs:
            if ref_id not in def_map:
                add(Finding(
                    rule, "error", definition["line"],
                    "%s: dangling anchor %s on triggered line %d"
                    % (rule, ref_id, definition["line"]), rule,
                ))
        section_names = [
            match.group(1).strip()
            for match in REQ_SECTION_RE.finditer(definition["text"])
        ]
        for match in BARE_SECTION_RE.finditer(definition["text"]):
            section_names.append(match.group(1).strip())
        for name in section_names:
            if name and not _section_resolves(name, req.sections):
                add(Finding(
                    rule, "error", definition["line"],
                    "%s: dangling section anchor §%s on triggered line %d"
                    % (rule, name, definition["line"]), rule,
                ))
        if definition["id"] in refs:
            add(Finding(
                rule, "error", definition["line"],
                "%s: conflict — triggered line %d (%s) references itself"
                % (rule, definition["line"], definition["id"]), rule,
            ))
        for ref_id in refs:
            if ref_id == definition["id"]:
                continue
            target = def_map.get(ref_id)
            if not target:
                continue
            target_info = flags[target["id"]]
            complementary = (
                (info["cred"] and target_info["chan"])
                or (info["chan"] and target_info["cred"])
            )
            if not complementary:
                continue
            target_refs = refs_of(target)
            if definition["id"] not in target_refs:
                add(Finding(
                    rule, "error", target["line"],
                    "%s: one-way pairing — line %d (%s) references complementary "
                    "trigger line %d (%s) but the target does not cross-reference back"
                    % (
                        rule, definition["line"], definition["id"],
                        target["line"], target["id"],
                    ),
                    rule,
                ))
            for ref_id2 in target_refs:
                if ref_id2 == target["id"] or ref_id2 == definition["id"]:
                    continue
                other = def_map.get(ref_id2)
                if not other:
                    continue
                other_info = flags[other["id"]]
                other_complementary = (
                    (target_info["cred"] and other_info["chan"])
                    or (target_info["chan"] and other_info["cred"])
                )
                if other_complementary:
                    add(Finding(
                        rule, "error", target["line"],
                        "%s: conflict pairing — line %d (%s) references another "
                        "complementary-trigger line %d (%s) besides line %d (%s)"
                        % (
                            rule, target["line"], target["id"],
                            other["line"], other["id"],
                            definition["line"], definition["id"],
                        ),
                        rule,
                    ))
    return findings


LINT_RULE_FUNCS = {
    "scope-predicate-drift": _lint_scope_predicate_drift,
    "modal-verb-consistency": _lint_modal_verb_consistency,
    "credential-channel-cross-reference": _lint_credential_channel,
}


def _select_lint_rules(values):
    if values is None:
        return None
    selected = []
    for raw in values:
        for piece in raw.split(","):
            name = piece.strip()
            if not name:
                raise ValueError("empty lint rule name")
            if name == "all":
                for rule in LINT_RULES:
                    if rule not in selected:
                        selected.append(rule)
            elif name in LINT_RULES:
                if name not in selected:
                    selected.append(name)
            else:
                raise ValueError("unknown lint rule: %s" % name)
    if not selected:
        raise ValueError("no lint rule selected")
    return selected


def _run_lint(file_arg, lines, items, req, selected_rules):
    findings = []
    for rule in selected_rules:
        findings.extend(LINT_RULE_FUNCS[rule](items, req))
    return _build_report(
        file_arg, lines, items, req, findings, tuple(selected_rules)
    )


# --------------------------------------------------------------------------- #
# interface + output
# --------------------------------------------------------------------------- #


def _render_human(file_arg, payload):
    out = []
    out.append("file: %s" % file_arg)
    out.append("status: %s" % payload["status"])
    for check in payload["checks"]:
        out.append("  [%s] %s (%d)" % (
            check["label"], check["status"], check["count"],
        ))
    scanned = payload["scanned"]
    out.append(
        "scanned: %d lines, %d items, %d traceable, ratio %s"
        % (
            scanned["lines"], scanned["items"], scanned["traceable"],
            scanned["traceability_ratio"],
        )
    )
    for finding in payload["findings"]:
        out.append(
            "%d: %s [%s] %s"
            % (
                finding["line"], finding["severity"],
                finding["label"], finding["message"],
            )
        )
    out.append("%d error(s), %d warning(s)" % (
        payload["errors"], payload["warnings"],
    ))
    return "\n".join(out)


def build_parser():
    parser = argparse.ArgumentParser(
        prog="validate-checklist.py",
        description="Deterministic read-only checklist validator (structural checks "
                    "or --lint rules).",
    )
    _sig_configure(
        parser,
        effects="none; read-only; writes nothing to disk",
        codes="0 no error finding (warnings/degraded allowed); 1 at least one error "
              "finding; 2 input/parse/argument error",
    )
    parser.add_argument("checklist", help="path to the checklist markdown file")
    parser.add_argument(
        "--requirements", default=None,
        help="path to requirements.md (default derived from checklist path)",
    )
    parser.add_argument(
        "--repo", default=None,
        help="repository root for file:line resolution",
    )
    parser.add_argument(
        "--json", action="store_true",
        help="emit a machine-readable JSON report",
    )
    parser.add_argument(
        "--lint", action="append", default=None, metavar="RULES",
        help="run lint rule(s) instead of structural checks: %s or all"
             % ", ".join(LINT_RULES),
    )
    return parser


import sys as _sig_sys  # noqa: E402
import pathlib as _sig_pathlib  # noqa: E402

_SIG_DIR = str(_sig_pathlib.Path(__file__).resolve().parent)
if _SIG_DIR not in _sig_sys.path:
    _sig_sys.path.insert(0, _SIG_DIR)
try:
    from script_interface_cli import configure_parser as _sig_configure  # noqa: E402
    from script_interface_cli import guard_argv as _sig_guard  # noqa: E402
except ImportError:
    def _sig_configure(parser, **_kwargs):
        return parser

    def _sig_guard(_argv=None, declared=None, **_kwargs):
        return None


def main(argv=None):
    _sig_guard(
        argv,
        declared=["--requirements", "--repo", "--json", "--lint"],
    )
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        selected_rules = _select_lint_rules(args.lint)
    except ValueError as exc:
        print("validate-checklist: %s" % exc, file=sys.stderr)
        return EXIT_INPUT

    checklist_path = Path(args.checklist)
    if not checklist_path.is_file():
        print(
            "validate-checklist: checklist file not found: %s" % args.checklist,
            file=sys.stderr,
        )
        return EXIT_INPUT
    try:
        checklist_text = checklist_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(
            "validate-checklist: cannot read checklist '%s': %s"
            % (args.checklist, exc),
            file=sys.stderr,
        )
        return EXIT_INPUT
    lines = checklist_text.splitlines()
    items = _parse_items(lines)
    if not items:
        print(
            "validate-checklist: checklist has no items: %s" % args.checklist,
            file=sys.stderr,
        )
        return EXIT_INPUT

    requirements_path = _resolve_requirements_path(
        checklist_path, args.requirements
    )
    try:
        requirements_text = requirements_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(
            "validate-checklist: cannot read requirements '%s': %s"
            % (requirements_path, exc),
            file=sys.stderr,
        )
        return EXIT_INPUT
    try:
        requirements = _parse_requirements(requirements_text)
    except ValueError as exc:
        print(
            "validate-checklist: %s: %s" % (requirements_path, exc),
            file=sys.stderr,
        )
        return EXIT_INPUT

    if args.repo is not None:
        repo_path = Path(args.repo)
        if not repo_path.is_dir():
            print(
                "validate-checklist: --repo is not an existing directory: %s"
                % args.repo,
                file=sys.stderr,
            )
            return EXIT_INPUT
        repo_root = repo_path.resolve()
        repo_unresolvable = False
    else:
        repo_root = _derive_repo_root(checklist_path)
        repo_unresolvable = repo_root is None

    file_arg = str(Path(args.checklist))
    if selected_rules is None:
        payload = _run_structural(
            file_arg, lines, items, requirements,
            repo_root, repo_unresolvable,
        )
    else:
        payload = _run_lint(
            file_arg, lines, items, requirements, selected_rules
        )

    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(_render_human(file_arg, payload))
    return EXIT_ERROR if payload["errors"] else EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
