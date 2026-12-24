#!/usr/bin/env python3
"""Deterministic read-only closure checker for the efficiency retrospective (Feature 139).

Consumes the A/B/C deliverables under one spec directory, parses every closed value domain,
legal pairing table and routing predicate at run time from the spec's own `requirements.md`
owner sections, and reports `pass` / `block` with V-01..V-20 findings.

Stdlib only, Python >= 3.8, no network, read-only: the single declared write is the file
named by `--json-out`.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))
try:
    from script_interface_cli import configure_parser, guard_argv
except ImportError:  # pragma: no cover - a tree that carries the engine without its helper
    def configure_parser(parser, **_kwargs):
        return parser

    def guard_argv(_argv=None, declared=None, **_kwargs):
        return None

EXIT_PASS = 0
EXIT_BLOCK = 1
EXIT_INPUT = 2

DECLARED_OPTIONS = ["--spec-dir", "--repo", "--json", "--json-out"]

MECHANISM_SCHEMA = "efficiency-retrospective.mechanism/v1"
GAPS_SCHEMA = "efficiency-retrospective.evidence-gaps/v1"
CLUE_SCHEMA = "efficiency-retrospective.clue-reverification/v1"
CONCURRENCY_SCHEMA = "efficiency-retrospective.concurrency/v1"
ROUTING_SCHEMA = "efficiency-retrospective.routing/v1"

SCOPE_FILE = "retrospective/scope-decision-2026-12-24.md"
RECORDS_DIR = "retrospective/records"
GAPS_FILE = "retrospective/evidence-gaps.json"
CLUE_FILE = "retrospective/clue-reverification-2026-12-24.json"
CONCURRENCY_FILE = "retrospective/concurrency-record.json"
ROUTING_FILE = "verdict/routing.json"
REPAIR_DIR = "disposition/repair-requirements"
REEXAM_FILE = "disposition/reexamination-report-2026-12-24.md"
DELIVERY_FILE = "disposition/delivery-index.md"

FIXED_TOP_JSON = {
    "evidence-gaps.json",
    "clue-reverification-2026-12-24.json",
    "concurrency-record.json",
}

CLUE_SUBCLAIM_IDS = (
    "unwired",
    "default-off",
    "no-measurement",
    "repair-or-reexamine-suggestion",
)
CLUE_FINDINGS = ("supported", "refuted", "not_evaluated")
SUB_CLAIM_FINDINGS = ("supported", "not_evaluated")
ROUTING_KEYS = ("F", "F_rep", "F_non", "F_not_evaluated")
CONFLICT_RESOLUTIONS = ("rule-1", "rule-2", "rule-3", "escalated-fast-fail")
HARNESS_STATUSES = ("triggered", "not-triggered")
REPAIR_LABELS = (
    "source_spec",
    "claim_pointer",
    "failure_evidence",
    "target_behavior",
    "acceptance_criteria",
    "affected_surfaces",
    "handoff",
)
REEXAM_HEADINGS = (
    "## (a) 实测成本分布与证据",
    "## (b) 合理性评估",
    "## (c) 可行性判断",
    "## (d) 必要改造路线",
    "## 断言—证据映射",
)
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
MECHANISM_ID_RE = re.compile(r"^M-\d{2,}$")


class InputError(Exception):
    """An input the check cannot run on; mapped to exit code 2."""


# --------------------------------------------------------------------------- #
# Markdown / text helpers
# --------------------------------------------------------------------------- #

def _extract_section(text, prefix, level):
    marker = "#" * level + " "
    lines = text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.startswith(marker) and line[len(marker):].startswith(prefix):
            start = index + 1
            break
    if start is None:
        return None
    body = []
    for line in lines[start:]:
        match = re.match(r"^(#{1,6})\s", line)
        if match and len(match.group(1)) <= level:
            break
        body.append(line)
    return "\n".join(body)


def _split_row(line):
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def _is_separator_row(cells):
    if not cells:
        return False
    for cell in cells:
        token = cell.strip()
        if not token or any(ch not in "-: " for ch in token):
            return False
    return True


def _backticks(text):
    return [token.strip() for token in re.findall(r"`([^`]+)`", text) if token.strip()]


def _table_rows(block):
    rows = []
    for line in block.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = _split_row(stripped)
        if _is_separator_row(cells):
            continue
        rows.append(cells)
    return rows


def _is_nonempty_str(value):
    return isinstance(value, str) and bool(value.strip())


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


# --------------------------------------------------------------------------- #
# Runtime owner parsing (C-30)
# --------------------------------------------------------------------------- #

def _parse_criteria(criteria_sec):
    codes = []
    for cells in _table_rows(criteria_sec):
        if len(cells) < 2:
            continue
        tokens = _backticks(cells[0])
        if len(tokens) == 1 and tokens[0] not in codes:
            codes.append(tokens[0])
    if not codes:
        raise InputError("cannot parse criterion closed domain from § 纳入 / 排除判据")
    include, exclude = set(), set()
    for line in criteria_sec.splitlines():
        if "`IN`" in line and "`OUT`" in line:
            before = line.split("`OUT`", 1)[0]
            parts = before.split("否则", 1)
            if len(parts) == 2:
                known = set(codes)
                include = {tok for tok in _backticks(parts[0]) if tok in known}
                exclude = {tok for tok in _backticks(parts[1]) if tok in known}
            break
    if not include or not exclude:
        raise InputError("cannot parse inclusion/exclusion criteria from § 纳入 / 排除判据")
    return {"all": codes, "include": include, "exclude": exclude}


def _parse_dimensions(dimension_sec):
    codes = []
    for cells in _table_rows(dimension_sec):
        if len(cells) < 2:
            continue
        tokens = _backticks(cells[0])
        if len(tokens) == 1 and re.match(r"^[A-Za-z][A-Za-z0-9_-]*$", tokens[0]):
            if tokens[0] not in codes:
                codes.append(tokens[0])
    if not codes:
        raise InputError("cannot parse dimension closed domain from § 效率维度")
    return codes


def _parse_domain_table(section_text, section_name):
    domains = {}
    for cells in _table_rows(section_text):
        if len(cells) < 2:
            continue
        keys = _backticks(cells[0])
        if len(keys) == 1:
            values = _backticks(cells[1])
            if values:
                domains[keys[0]] = values
    required = ("verdict", "mismatch_kind", "repairability", "disposition", "clue_outcome")
    for key in required:
        if not domains.get(key):
            raise InputError(
                "cannot parse %s closed domain from § %s" % (key, section_name))
    return domains


def _parse_predicates(section_text, domains):
    failure_verdicts = []
    for line in section_text.splitlines():
        if "failure(m)" in line and "verdict(m)" in line and "∈" in line:
            match = re.search(r"\{([^}]*)\}", line)
            if match:
                failure_verdicts = [
                    item.strip().strip("`")
                    for item in match.group(1).split(",")
                    if item.strip().strip("`")
                ]
                break
    if not failure_verdicts:
        raise InputError("cannot parse failure(m) predicate from § 分类取值与谓词")

    f_rep_token = None
    f_non_token = None
    for line in section_text.splitlines():
        if f_rep_token is None:
            match = re.search(
                r"F_rep\s*:=\s*\{[^}]*repairability\(m\)\s*=\s*([A-Za-z0-9_-]+)\s*\}", line)
            if match:
                f_rep_token = match.group(1)
        if f_non_token is None:
            match = re.search(
                r"F_non\s*:=\s*\{[^}]*repairability\(m\)\s*=\s*([A-Za-z0-9_-]+)\s*\}", line)
            if match:
                f_non_token = match.group(1)
    if not f_rep_token or not f_non_token:
        raise InputError("cannot parse F_rep/F_non predicates from § 分类取值与谓词")

    branches = []
    for line in section_text.splitlines():
        for span in re.findall(r"`([^`]*⇔[^`]*)`", line):
            name, _, formula = span.partition("⇔")
            name = name.strip()
            formula = formula.strip()
            if name and formula:
                branches.append((name, formula))
    if not branches:
        raise InputError("cannot parse disposition branch predicates from § 分类取值与谓词")
    for _, formula in branches:
        for var in re.findall(r"\|\s*([A-Za-z_][A-Za-z0-9_]*)\s*\|", formula):
            if var not in ("F", "F_rep", "F_non"):
                raise InputError("unknown counter in branch predicate: %s" % var)

    no_mismatch = None
    match = re.search(r"非\s*([A-Za-z0-9_-]+)\s*须成对证据指针", section_text)
    if match:
        no_mismatch = match.group(1)
    if not no_mismatch:
        raise InputError("cannot parse the no-mismatch marker from § 分类取值与谓词")

    return {
        "failure_verdicts": failure_verdicts,
        "f_rep_token": f_rep_token,
        "f_non_token": f_non_token,
        "branches": branches,
        "no_mismatch": no_mismatch,
    }


def _parse_pairing(pair_sec, domains):
    pairing = {}
    header_seen = False
    for line in pair_sec.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            if header_seen:
                break
            continue
        cells = _split_row(stripped)
        if not header_seen:
            if (len(cells) >= 2 and cells[0].strip().strip("`") == "verdict"
                    and "mismatch_kind" in cells[1]):
                header_seen = True
            continue
        if _is_separator_row(cells) or len(cells) < 2:
            continue
        verdict_tokens = _backticks(cells[0])
        mismatch_tokens = _backticks(cells[1])
        if verdict_tokens and mismatch_tokens:
            pairing[verdict_tokens[0]] = mismatch_tokens
    if not pairing:
        raise InputError(
            "cannot parse verdict/mismatch pairing table from § 判定边界与合法配对")
    return pairing


def _parse_rules(text, domains, predicates):
    detail = _extract_section(text, "判定细则", 3)
    if detail is None:
        raise InputError("missing owner section: ### 判定细则")
    gap_sec = _extract_section(text, "证据指针与缺口", 4)
    if gap_sec is None:
        raise InputError("missing owner section: #### 证据指针与缺口")
    pair_sec = _extract_section(text, "判定边界与合法配对", 4)
    if pair_sec is None:
        raise InputError("missing owner section: #### 判定边界与合法配对")
    repairability_sec = _extract_section(text, "可维修性", 4)
    if repairability_sec is None:
        raise InputError("missing owner section: #### 可维修性")
    feasibility_sec = _extract_section(text, "流程再审视可行性结论", 4)
    if feasibility_sec is None:
        raise InputError("missing owner section: #### 流程再审视可行性结论")

    match = re.search(r"`gap_reason`\s*∈\s*\{([^}]*)\}", gap_sec)
    if not match:
        raise InputError("cannot parse gap_reason closed domain from § 证据指针与缺口")
    gap_reasons = _backticks(match.group(1))
    if not gap_reasons:
        raise InputError("cannot parse gap_reason closed domain from § 证据指针与缺口")

    match = re.search(r"缺口\s*`gap`（仅\s*`([^`]+)`\s*必填）", gap_sec)
    if not match:
        raise InputError("cannot parse gap-required verdict from § 证据指针与缺口")
    gap_required_verdict = match.group(1)

    pairing = _parse_pairing(pair_sec, domains)

    match = re.search(r"理由码之一[：:]\s*([^。\n]*)", repairability_sec)
    repair_reasons = _backticks(match.group(1)) if match else []
    if not repair_reasons:
        raise InputError("cannot parse repair reason closed domain from § 可维修性")

    match = re.search(r"`verdict\s*∉\s*F`[^\n→]*→\s*`([^`]+)`", repairability_sec)
    no_failure_state = match.group(1) if match else None
    match = re.search(r"`failure\(m\)`[^\n→]*→\s*`([^`]+)`", repairability_sec)
    repairable_state = match.group(1) if match else None
    match = re.search(r"任一不满足\s*→\s*`([^`]+)`", repairability_sec)
    nonrepairable_state = match.group(1) if match else None
    match = re.search(r"`([^`]+)`[，,]?\s*并记录封闭理由码", repairability_sec)
    reason_required_state = match.group(1) if match else None
    for label, token in (
        ("no-failure repairability", no_failure_state),
        ("repairable state", repairable_state),
        ("non-repairable state", nonrepairable_state),
        ("reason-required state", reason_required_state),
    ):
        if not token:
            raise InputError(
                "cannot parse %s from § 可维修性 (got %r)" % (label, token))
    if predicates["f_rep_token"] != repairable_state:
        raise InputError(
            "repairability predicate disagrees between § 分类取值与谓词 and § 可维修性")
    if predicates["f_non_token"] != nonrepairable_state:
        raise InputError(
            "repairability predicate disagrees between § 分类取值与谓词 and § 可维修性")

    match = re.search(
        r"证据路由[（(]按判定[）)][：:]\s*(.*?)MUST\s*有运行证据指针", gap_sec)
    positive_verdicts = _backticks(match.group(1)) if match else []
    if not positive_verdicts:
        raise InputError("cannot parse positive verdict routing from § 证据指针与缺口")

    idx = gap_sec.find("允许用静态反证指针")
    if idx < 0:
        raise InputError("cannot parse static-counter mismatch routing from § 证据指针与缺口")
    prefix = gap_sec[:idx]
    cut = max(prefix.rfind("；"), prefix.rfind("，"), prefix.rfind("。"))
    segment = prefix[cut + 1:] if cut >= 0 else prefix
    allow_static = _backticks(segment)
    if not allow_static:
        raise InputError("cannot parse static-counter mismatch routing from § 证据指针与缺口")

    match = re.search(r"既有运行存储根（([^）]*)）", gap_sec)
    runtime_roots = _backticks(match.group(1)) if match else []
    if not runtime_roots:
        raise InputError("cannot parse runtime evidence roots from § 证据指针与缺口")

    match = re.search(r"(/[A-Za-z0-9_./-]*\.specify/state/)[A-Za-z0-9_.-]+", text)
    spine_root = match.group(1) if match else None

    feasibility = []
    feasibility_conditional = None
    for cells in _table_rows(feasibility_sec):
        if len(cells) < 2:
            continue
        tokens = _backticks(cells[0])
        if len(tokens) == 1 and tokens[0] not in feasibility:
            feasibility.append(tokens[0])
            if "条件项" in cells[1]:
                feasibility_conditional = tokens[0]
    if not feasibility:
        raise InputError("cannot parse feasibility closed domain from § 流程再审视可行性结论")
    if not feasibility_conditional:
        raise InputError(
            "cannot parse conditional feasibility value from § 流程再审视可行性结论")

    return {
        "gap_reasons": gap_reasons,
        "gap_required_verdict": gap_required_verdict,
        "pairing": pairing,
        "repair_reasons": repair_reasons,
        "no_failure_state": no_failure_state,
        "repairable_state": repairable_state,
        "nonrepairable_state": nonrepairable_state,
        "reason_required_state": reason_required_state,
        "positive_verdicts": positive_verdicts,
        "allow_static_mismatch": allow_static,
        "runtime_roots": runtime_roots,
        "spine_root": spine_root,
        "feasibility": feasibility,
        "feasibility_conditional": feasibility_conditional,
    }


def load_owner_model(requirements_path):
    try:
        text = requirements_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise InputError("cannot read requirements.md: %s" % exc)

    scope_sec = _extract_section(text, "回顾范围与分类体系", 2)
    if scope_sec is None:
        raise InputError("missing owner section: ## 回顾范围与分类体系")
    criteria_sec = _extract_section(text, "纳入 / 排除判据", 3)
    if criteria_sec is None:
        raise InputError("missing owner section: ### 纳入 / 排除判据")
    dimension_sec = _extract_section(text, "效率维度", 3)
    if dimension_sec is None:
        raise InputError("missing owner section: ### 效率维度")
    domain_sec = _extract_section(text, "分类取值与谓词", 3)
    if domain_sec is None:
        raise InputError("missing owner section: ### 分类取值与谓词")

    criteria = _parse_criteria(criteria_sec)
    dimensions = _parse_dimensions(dimension_sec)
    domains = _parse_domain_table(domain_sec, "分类取值与谓词")
    predicates = _parse_predicates(domain_sec, domains)
    rules = _parse_rules(text, domains, predicates)

    return {
        "criteria": criteria,
        "dimensions": dimensions,
        "domains": domains,
        "failure_verdicts": predicates["failure_verdicts"],
        "f_rep_token": predicates["f_rep_token"],
        "f_non_token": predicates["f_non_token"],
        "branches": predicates["branches"],
        "no_mismatch": predicates["no_mismatch"],
        **rules,
    }


# --------------------------------------------------------------------------- #
# Predicate evaluation
# --------------------------------------------------------------------------- #

def _eval_formula(formula, counts):
    expression = re.sub(
        r"\|\s*([A-Za-z_][A-Za-z0-9_]*)\s*\|",
        lambda m: str(counts[m.group(1)]),
        formula,
    )
    tokens = re.findall(r"≥|≤|>|<|=|∧|∨|\(|\)|\d+", expression)
    position = [0]

    def peek():
        return tokens[position[0]] if position[0] < len(tokens) else None

    def take(expected=None):
        token = peek()
        if expected is not None and token != expected:
            raise InputError("malformed branch predicate: %s" % formula)
        position[0] += 1
        return token

    def parse_atom():
        if peek() == "(":
            take("(")
            value = parse_or()
            take(")")
            return value
        left = int(take())
        operator = take()
        right = int(take())
        if operator == "≥":
            return left >= right
        if operator == "≤":
            return left <= right
        if operator == ">":
            return left > right
        if operator == "<":
            return left < right
        if operator == "=":
            return left == right
        raise InputError("unknown operator in branch predicate: %s" % operator)

    def parse_and():
        value = parse_atom()
        while peek() == "∧":
            take("∧")
            other = parse_atom()
            value = value and other
        return value

    def parse_or():
        value = parse_and()
        while peek() == "∨":
            take("∨")
            other = parse_and()
            value = value or other
        return value

    result = parse_or()
    if position[0] != len(tokens):
        raise InputError("malformed branch predicate: %s" % formula)
    return bool(result)


def _compute_disposition(model, counts):
    matches = []
    for name, formula in model["branches"]:
        try:
            if _eval_formula(formula, counts):
                matches.append(name)
        except KeyError as exc:
            raise InputError("unknown counter in branch predicate: %s" % exc)
    if len(matches) != 1:
        raise InputError(
            "disposition branch predicates are not mutually exclusive and exhaustive: %s"
            % matches)
    return matches[0]


# --------------------------------------------------------------------------- #
# Evidence pointer helpers
# --------------------------------------------------------------------------- #

def _is_runtime_evidence_source(source, model):
    if not isinstance(source, str) or not source:
        return False
    if source.startswith("git ") or source.startswith("python3 "):
        for root in model["runtime_roots"]:
            if "<key>" in root:
                prefix, suffix = root.split("<key>", 1)
                pattern = re.escape(prefix) + r"[^/\s'\"`]+" + re.escape(suffix)
                if re.search(pattern, source):
                    return True
            elif root in source:
                return True
        spine = model.get("spine_root")
        if spine and spine in source:
            return True
        return False
    spine = model.get("spine_root")
    if spine and source.startswith(spine):
        return True
    normalized = source
    while normalized.startswith("./"):
        normalized = normalized[2:]
    for root in model["runtime_roots"]:
        if "<key>" in root:
            prefix, suffix = root.split("<key>", 1)
            if normalized.startswith(prefix):
                rest = normalized[len(prefix):]
                segment = rest.split("/", 1)[0]
                if segment and rest[len(segment):].startswith(suffix):
                    return True
        else:
            if normalized == root.rstrip("/") or normalized.startswith(root):
                return True
    return False


def _pointer_issues(pointer, repo_root, model, label):
    issues = []
    if not isinstance(pointer, dict):
        return ["%s is not a pointer object" % label]
    for key in ("source", "locator", "reading", "as_of"):
        if key not in pointer:
            issues.append("%s missing %s" % (label, key))
        elif not _is_nonempty_str(pointer[key]):
            issues.append("%s empty %s" % (label, key))
    if issues:
        return issues
    source = pointer["source"].strip()
    reading = pointer["reading"].strip()
    if reading in ("-", "TBD"):
        issues.append("%s reading is a placeholder" % label)
    if not DATE_RE.match(pointer["as_of"].strip()):
        issues.append("%s as_of is not YYYY-MM-DD" % label)
    if source.startswith("git ") or source.startswith("python3 "):
        return issues
    if source.startswith("/"):
        spine = model.get("spine_root")
        if not (spine and source.startswith(spine)):
            issues.append("%s absolute source outside authorized state spine" % label)
        return issues
    if not (repo_root / source).exists():
        issues.append("%s source does not resolve under repo: %s" % (label, source))
    return issues


# --------------------------------------------------------------------------- #
# Checker
# --------------------------------------------------------------------------- #

class ClosureChecker:
    def __init__(self, spec_dir, repo_root, model):
        self.spec_dir = spec_dir
        self.repo_root = repo_root
        self.model = model
        self.findings = []
        self.records = []          # list of (filename, dict)
        self.scope_rows = []       # list of dicts
        self.scope_meta = None
        self.scope_parsed = False
        self.in_specs = set()
        self.routing = None
        self.gaps = None
        self.recomputed = {}

    def add(self, rule, path, detail):
        self.findings.append({
            "rule": rule,
            "severity": "error",
            "detail": detail,
            "path": path,
        })

    def rules_fired(self, names):
        return any(item["rule"] in names for item in self.findings)

    # ----- V-01..V-04 scope ----- #
    def check_scope(self):
        path = self.spec_dir / SCOPE_FILE
        if not path.is_file():
            self.add("scope-table-malformed", SCOPE_FILE, "scope decision table missing")
            return
        text = path.read_text(encoding="utf-8")
        match = re.search(
            r"\*\*Baseline counts\*\*:\s*candidates=(\d+)\s+active=(\d+)\s+archive=(\d+)"
            r"\s+in=(\d+)\s+in_active=(\d+)\s+in_archive=(\d+)\s+out=(\d+)",
            text,
        )
        if not match:
            self.add("scope-table-malformed", SCOPE_FILE, "baseline metadata line unparseable")
        else:
            keys = ("candidates", "active", "archive", "in", "in_active", "in_archive", "out")
            self.scope_meta = dict(zip(keys, (int(v) for v in match.groups())))

        header_cells = ["spec_dir", "location", "decision", "criterion", "dimension", "rationale"]
        header_index = None
        lines = text.splitlines()
        for index, line in enumerate(lines):
            stripped = line.strip()
            if not stripped.startswith("|"):
                continue
            if _split_row(stripped) == header_cells:
                header_index = index
                break
        if header_index is None:
            self.add("scope-table-malformed", SCOPE_FILE, "fixed table header missing or malformed")
            return
        rows = []
        malformed = False
        started = False
        for line in lines[header_index + 1:]:
            stripped = line.strip()
            if not stripped.startswith("|"):
                if started:
                    break
                continue
            started = True
            cells = _split_row(stripped)
            if _is_separator_row(cells):
                continue
            if len(cells) != 6:
                malformed = True
                continue
            rows.append({
                "spec_dir": cells[0].strip().strip("`"),
                "location": cells[1].strip(),
                "decision": cells[2].strip(),
                "criterion": cells[3].strip(),
                "dimension": cells[4].strip(),
                "rationale": cells[5].strip(),
            })
        if malformed:
            self.add("scope-table-malformed", SCOPE_FILE, "scope row does not have six columns")
        if not rows:
            self.add("scope-table-malformed", SCOPE_FILE, "scope decision table has no data rows")
            return
        self.scope_rows = rows
        self.scope_parsed = True
        self.in_specs = {row["spec_dir"] for row in rows if row["decision"] == "IN"}

        # V-02 scope-count-mismatch
        count_issues = []
        names = [row["spec_dir"] for row in rows]
        if len(names) != len(set(names)):
            count_issues.append("duplicate spec_dir rows: %d rows / %d unique"
                                % (len(names), len(set(names))))
        if self.scope_meta is not None:
            computed = {
                "candidates": len(rows),
                "active": sum(1 for row in rows if row["location"] == "active"),
                "archive": sum(1 for row in rows if row["location"] == "archive"),
                "in": sum(1 for row in rows if row["decision"] == "IN"),
                "in_active": sum(1 for row in rows
                                 if row["decision"] == "IN" and row["location"] == "active"),
                "in_archive": sum(1 for row in rows
                                  if row["decision"] == "IN" and row["location"] == "archive"),
                "out": sum(1 for row in rows if row["decision"] == "OUT"),
            }
            for key in ("candidates", "active", "archive", "in", "in_active", "in_archive", "out"):
                if computed[key] != self.scope_meta[key]:
                    count_issues.append("%s metadata=%d table=%d"
                                        % (key, self.scope_meta[key], computed[key]))
        for row in rows:
            spec = row["spec_dir"]
            if not spec:
                count_issues.append("row with empty spec_dir")
                continue
            if row["location"] == "active":
                candidate = self.repo_root / ".specify" / "specs" / spec
            elif row["location"] == "archive":
                candidate = self.repo_root / ".specify" / "archive" / "specs" / spec
            else:
                continue
            if not candidate.is_dir():
                count_issues.append("location directory missing for %s (%s)" % (spec, row["location"]))
        if count_issues:
            self.add("scope-count-mismatch", SCOPE_FILE, "; ".join(count_issues))

        # V-03 scope-domain-invalid
        domain_issues = []
        criteria = self.model["criteria"]
        dimensions = set(self.model["dimensions"])
        for row in rows:
            spec = row["spec_dir"] or "<empty>"
            if row["location"] not in ("active", "archive"):
                domain_issues.append("%s: location %r invalid" % (spec, row["location"]))
            if row["decision"] not in ("IN", "OUT"):
                domain_issues.append("%s: decision %r invalid" % (spec, row["decision"]))
                continue
            if not row["rationale"]:
                domain_issues.append("%s: rationale empty" % spec)
            if row["decision"] == "IN":
                if row["criterion"] not in criteria["include"]:
                    domain_issues.append("%s: criterion %r outside IN domain" % (spec, row["criterion"]))
                tokens = [token.strip() for token in row["dimension"].split(",") if token.strip()]
                if not tokens:
                    domain_issues.append("%s: dimension empty" % spec)
                else:
                    bad = [token for token in tokens if token not in dimensions]
                    if bad:
                        domain_issues.append("%s: dimension outside closed domain: %s" % (spec, bad))
            else:
                if row["criterion"] not in criteria["exclude"]:
                    domain_issues.append("%s: criterion %r outside OUT domain" % (spec, row["criterion"]))
                if row["dimension"] != "-":
                    domain_issues.append("%s: OUT row dimension must be '-', got %r"
                                         % (spec, row["dimension"]))
        if domain_issues:
            self.add("scope-domain-invalid", SCOPE_FILE, "; ".join(domain_issues))

    # ----- V-05..V-12 records ----- #
    def load_records(self):
        retro_dir = self.spec_dir / "retrospective"
        records_dir = self.spec_dir / RECORDS_DIR
        json_issues = []
        if not records_dir.is_dir():
            json_issues.append("records directory missing")
        else:
            files = sorted(records_dir.glob("*.json"))
            if not files:
                json_issues.append("records directory is empty")
            for path in files:
                rel = RECORDS_DIR + "/" + path.name
                try:
                    payload = json.loads(path.read_text(encoding="utf-8"))
                except (OSError, ValueError) as exc:
                    json_issues.append("%s: invalid JSON (%s)" % (rel, exc))
                    continue
                if not isinstance(payload, dict):
                    json_issues.append("%s: top-level value is not an object" % rel)
                    continue
                if not _is_nonempty_str(payload.get("key")):
                    json_issues.append("%s: record lacks a string key" % rel)
                    continue
                self.records.append((path.name, payload))
        if retro_dir.is_dir():
            for path in sorted(retro_dir.rglob("*.json")):
                rel = path.relative_to(retro_dir).as_posix()
                if rel in FIXED_TOP_JSON:
                    continue
                if rel.startswith("records/") and "/" not in rel[len("records/"):]:
                    continue
                json_issues.append("unexpected aggregate/json file: retrospective/%s" % rel)
        if json_issues:
            self.add("record-json-invalid", RECORDS_DIR, "; ".join(json_issues))

    def check_records(self):
        field_issues = {}
        key_issues = {}
        domain_issues = {}
        pairing_issues = {}
        pointer_issues = {}
        runtime_issues = {}
        gap_issues = {}
        seen_keys = {}
        model = self.model
        domains = model["domains"]
        failure_verdicts = set(model["failure_verdicts"])
        no_failure_state = model["no_failure_state"]
        repairable_state = model["repairable_state"]
        nonrepairable_state = model["nonrepairable_state"]
        reason_required_state = model["reason_required_state"]
        repair_reasons = set(model["repair_reasons"])
        pairing = model["pairing"]
        no_mismatch = model["no_mismatch"]
        positive_verdicts = set(model["positive_verdicts"])
        gap_reasons = set(model["gap_reasons"])
        gap_verdict = model["gap_required_verdict"]
        dimensions = set(model["dimensions"])
        criteria = set(model["criteria"]["include"])

        def put(bucket, rel, message):
            bucket.setdefault(rel, []).append(message)

        for filename, record in self.records:
            rel = RECORDS_DIR + "/" + filename
            issues = []
            required = (
                "schema", "key", "source_spec", "mechanism_id", "dimension", "criterion",
                "claim", "landed", "runtime_evidence", "verdict", "mismatch_kind",
                "repairability", "repair_reason", "claim_pointer", "counter_pointer",
                "gap", "as_of",
            )
            for key in required:
                if key not in record:
                    issues.append("missing field %s" % key)
            if record.get("schema") != MECHANISM_SCHEMA:
                issues.append("schema must be %s" % MECHANISM_SCHEMA)
            for key in ("key", "source_spec", "mechanism_id", "criterion",
                        "verdict", "mismatch_kind", "repairability"):
                if key in record and not _is_nonempty_str(record.get(key)):
                    issues.append("%s must be a non-empty string" % key)
            if "as_of" in record and (not isinstance(record["as_of"], str)
                                      or not DATE_RE.match(record["as_of"])):
                issues.append("as_of must match YYYY-MM-DD")
            if "dimension" in record:
                dims = record["dimension"]
                if not isinstance(dims, list) or not dims or not all(_is_nonempty_str(d) for d in dims):
                    issues.append("dimension must be a non-empty array of strings")
                elif len(dims) != len(set(dims)):
                    issues.append("dimension must not repeat members")
            claim = record.get("claim")
            if not isinstance(claim, dict):
                issues.append("claim must be an object")
            else:
                if not _is_nonempty_str(claim.get("summary")):
                    issues.append("claim.summary must be a non-empty string")
                if "pointer" not in claim or not isinstance(claim.get("pointer"), dict):
                    issues.append("claim.pointer must be a pointer object")
            landed = record.get("landed")
            if not isinstance(landed, dict):
                issues.append("landed must be an object")
            else:
                if landed.get("status") not in ("landed", "partial", "not-landed"):
                    issues.append("landed.status invalid: %r" % landed.get("status"))
                if not _is_nonempty_str(landed.get("summary")):
                    issues.append("landed.summary must be a non-empty string")
                if "pointer" not in landed or not isinstance(landed.get("pointer"), dict):
                    issues.append("landed.pointer must be a pointer object")
            runtime = record.get("runtime_evidence")
            if not isinstance(runtime, dict):
                issues.append("runtime_evidence must be an object")
            else:
                status = runtime.get("status")
                if status not in ("pointer", "gap", "not-applicable"):
                    issues.append("runtime_evidence.status invalid: %r" % status)
                if "summary" not in runtime or not (
                        runtime.get("summary") is None or isinstance(runtime.get("summary"), str)):
                    issues.append("runtime_evidence.summary key must exist (string or null)")
                if status == "pointer" and not isinstance(runtime.get("pointer"), dict):
                    issues.append("runtime_evidence.pointer required when status is pointer")
            for key in ("claim_pointer", "counter_pointer"):
                if key in record and not (
                        record[key] is None or isinstance(record[key], dict)):
                    issues.append("%s must be a pointer object or null" % key)
            if "repair_reason" in record and not (
                    record["repair_reason"] is None or isinstance(record["repair_reason"], str)):
                issues.append("repair_reason must be a string or null")
            if "gap" in record and not (record["gap"] is None or isinstance(record["gap"], dict)):
                issues.append("gap must be an object or null")
            if "lineage" in record and record["lineage"] is not None:
                lineage = record["lineage"]
                if not isinstance(lineage, dict):
                    issues.append("lineage must be an object or null")
                else:
                    if lineage.get("relation") not in ("parent", "child", "slice"):
                        issues.append("lineage.relation invalid: %r" % lineage.get("relation"))
                    if not _is_nonempty_str(lineage.get("ref")):
                        issues.append("lineage.ref must be a non-empty string")
            if issues:
                put(field_issues, rel, "; ".join(issues))

            # V-07 key checks
            key = record.get("key")
            source_spec = record.get("source_spec")
            mechanism_id = record.get("mechanism_id")
            kissues = []
            if not _is_nonempty_str(key):
                kissues.append("missing key")
            if not _is_nonempty_str(mechanism_id) or not MECHANISM_ID_RE.match(mechanism_id or ""):
                kissues.append("mechanism_id invalid: %r" % mechanism_id)
            if _is_nonempty_str(key):
                if key != "%s#%s" % (source_spec, mechanism_id):
                    kissues.append("key does not equal source_spec#mechanism_id")
                if filename != key.replace("#", "__") + ".json":
                    kissues.append("filename does not equal safe(key)+.json")
                if key in seen_keys:
                    kissues.append("duplicate key also in %s" % seen_keys[key])
                else:
                    seen_keys[key] = filename
            if self.scope_parsed and _is_nonempty_str(source_spec) and source_spec not in self.in_specs:
                kissues.append("source_spec is not in the scope IN set: %s" % source_spec)
            if kissues:
                put(key_issues, rel, "; ".join(kissues))

            # V-08 domain checks
            dissues = []
            verdict = record.get("verdict")
            mismatch = record.get("mismatch_kind")
            repairability = record.get("repairability")
            if verdict not in domains["verdict"]:
                dissues.append("verdict outside closed domain: %r" % verdict)
            if mismatch not in domains["mismatch_kind"]:
                dissues.append("mismatch_kind outside closed domain: %r" % mismatch)
            if repairability not in domains["repairability"]:
                dissues.append("repairability outside closed domain: %r" % repairability)
            if record.get("criterion") not in criteria:
                dissues.append("criterion outside IN criterion domain: %r" % record.get("criterion"))
            dims = record.get("dimension")
            if isinstance(dims, list):
                bad_dims = [d for d in dims if d not in dimensions]
                if bad_dims:
                    dissues.append("dimension outside closed domain: %s" % bad_dims)
            if dissues:
                put(domain_issues, rel, "; ".join(dissues))

            # V-09 pairing and repairability consistency
            pissues = []
            if isinstance(verdict, str) and verdict in pairing:
                allowed = pairing.get(verdict, [])
                if mismatch not in allowed:
                    pissues.append("verdict %r does not pair with mismatch_kind %r"
                                   % (verdict, mismatch))
            if isinstance(verdict, str) and verdict in domains["verdict"]:
                is_failure = verdict in failure_verdicts
                if is_failure:
                    if repairability not in (repairable_state, nonrepairable_state):
                        pissues.append("failure record repairability must be %r or %r, got %r"
                                       % (repairable_state, nonrepairable_state, repairability))
                else:
                    if repairability != no_failure_state:
                        pissues.append("non-failure record repairability must be %r, got %r"
                                       % (no_failure_state, repairability))
                repair_reason = record.get("repair_reason")
                if repairability == reason_required_state:
                    if not _is_nonempty_str(repair_reason) or repair_reason not in repair_reasons:
                        pissues.append("repair_reason must be a closed reason code for %r: %r"
                                       % (repairability, repair_reason))
                elif repair_reason is not None:
                    pissues.append("repair_reason must be null unless repairability is %r"
                                   % reason_required_state)
            if pissues:
                put(pairing_issues, rel, "; ".join(pissues))

            # V-10 pointers
            ptissues = []
            for label, pointer in (
                ("claim.pointer", claim.get("pointer") if isinstance(claim, dict) else None),
                ("landed.pointer", landed.get("pointer") if isinstance(landed, dict) else None),
            ):
                ptissues.extend(_pointer_issues(pointer, self.repo_root, model, label))
            if isinstance(runtime, dict) and runtime.get("pointer") is not None:
                ptissues.extend(
                    _pointer_issues(runtime.get("pointer"), self.repo_root, model,
                                    "runtime_evidence.pointer"))
            for key, label in (("claim_pointer", "claim_pointer"),
                               ("counter_pointer", "counter_pointer")):
                pointer = record.get(key)
                if pointer is not None:
                    ptissues.extend(_pointer_issues(pointer, self.repo_root, model, label))
            if isinstance(mismatch, str) and mismatch in domains["mismatch_kind"]:
                claim_pointer = record.get("claim_pointer")
                counter_pointer = record.get("counter_pointer")
                if mismatch != no_mismatch:
                    if not isinstance(claim_pointer, dict):
                        ptissues.append("claim_pointer required for mismatch_kind %r" % mismatch)
                    if not isinstance(counter_pointer, dict):
                        ptissues.append("counter_pointer required for mismatch_kind %r" % mismatch)
                else:
                    if counter_pointer is not None:
                        ptissues.append("counter_pointer must be null for mismatch_kind %r"
                                        % no_mismatch)
            if ptissues:
                put(pointer_issues, rel, "; ".join(ptissues))

            # V-11 runtime evidence
            rtissues = []
            if isinstance(runtime, dict):
                status = runtime.get("status")
                pointer = runtime.get("pointer")
                if isinstance(verdict, str) and verdict in positive_verdicts:
                    if status != "pointer":
                        rtissues.append("positive verdict %r requires runtime_evidence.status pointer, got %r"
                                        % (verdict, status))
                    if not isinstance(pointer, dict):
                        rtissues.append("positive verdict requires a runtime_evidence pointer")
                    else:
                        source = pointer.get("source")
                        if not _is_runtime_evidence_source(source, model):
                            rtissues.append("runtime evidence source is not under a runtime root: %r"
                                            % source)
                else:
                    if status not in ("pointer", "gap", "not-applicable"):
                        rtissues.append("runtime_evidence.status invalid: %r" % status)
                counter_pointer = record.get("counter_pointer")
                if isinstance(counter_pointer, dict):
                    source = counter_pointer.get("source")
                    if (isinstance(source, str)
                            and (source.startswith("git ") or source.startswith("python3 "))
                            and not _is_runtime_evidence_source(source, model)
                            and mismatch not in set(model["allow_static_mismatch"])):
                        rtissues.append("static counter command not allowed for mismatch_kind %r"
                                        % mismatch)
            if rtissues:
                put(runtime_issues, rel, "; ".join(rtissues))

            # V-12 gap checks
            gissues = []
            gap = record.get("gap")
            if verdict == gap_verdict:
                if not isinstance(gap, dict):
                    gissues.append("gap object required when verdict is %r" % gap_verdict)
                else:
                    if gap.get("gap_reason") not in gap_reasons:
                        gissues.append("gap_reason outside closed domain: %r" % gap.get("gap_reason"))
                    if not _is_nonempty_str(gap.get("gap_location")):
                        gissues.append("gap_location must be non-empty")
                    if not _is_nonempty_str(gap.get("unblock")):
                        gissues.append("unblock must be non-empty")
            elif gap is not None:
                gissues.append("gap must be null unless verdict is %r" % gap_verdict)
            if gissues:
                put(gap_issues, rel, "; ".join(gissues))

        for rule, bucket in (
            ("record-field-missing", field_issues),
            ("record-key-invalid", key_issues),
            ("record-domain-invalid", domain_issues),
            ("record-pairing-invalid", pairing_issues),
            ("record-pointer-invalid", pointer_issues),
            ("record-runtime-evidence-invalid", runtime_issues),
            ("record-gap-invalid", gap_issues),
        ):
            for rel in sorted(bucket):
                self.add(rule, rel, "; ".join(bucket[rel]))

    # ----- V-04 spec-without-records ----- #
    def check_spec_coverage(self):
        if not self.scope_parsed:
            return
        issues = []
        counts = {}
        for _, record in self.records:
            spec = record.get("source_spec")
            counts[spec] = counts.get(spec, 0) + 1
        for row in self.scope_rows:
            spec = row["spec_dir"]
            if row["decision"] == "IN" and counts.get(spec, 0) < 1:
                issues.append("IN spec without any mechanism record: %s" % spec)
            if row["decision"] == "OUT" and counts.get(spec, 0) > 0:
                issues.append("OUT spec carries mechanism records: %s" % spec)
        if issues:
            self.add("spec-without-records", RECORDS_DIR, "; ".join(issues))

    # ----- V-13 evidence gaps ----- #
    def check_gaps(self):
        path = self.spec_dir / GAPS_FILE
        issues = []
        parsed_gaps = None
        if not path.is_file():
            issues.append("evidence-gaps.json missing")
        else:
            try:
                payload = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError) as exc:
                issues.append("evidence-gaps.json invalid JSON: %s" % exc)
                payload = None
            if isinstance(payload, dict):
                if payload.get("schema") != GAPS_SCHEMA:
                    issues.append("schema must be %s" % GAPS_SCHEMA)
                if not isinstance(payload.get("as_of"), str) or not DATE_RE.match(payload.get("as_of", "")):
                    issues.append("as_of must match YYYY-MM-DD")
                gaps = payload.get("gaps")
                if not isinstance(gaps, list):
                    issues.append("gaps must be an array")
                else:
                    parsed_gaps = {}
                    keys = []
                    gap_reasons = set(self.model["gap_reasons"])
                    for index, item in enumerate(gaps):
                        if not isinstance(item, dict):
                            issues.append("gaps[%d] is not an object" % index)
                            continue
                        key = item.get("key")
                        if not _is_nonempty_str(key):
                            issues.append("gaps[%d] lacks a string key" % index)
                            continue
                        if key in parsed_gaps:
                            issues.append("duplicate gap key: %s" % key)
                        if item.get("gap_reason") not in gap_reasons:
                            issues.append("%s: gap_reason outside closed domain: %r"
                                          % (key, item.get("gap_reason")))
                        if not _is_nonempty_str(item.get("gap_location")):
                            issues.append("%s: gap_location must be non-empty" % key)
                        if not _is_nonempty_str(item.get("unblock")):
                            issues.append("%s: unblock must be non-empty" % key)
                        parsed_gaps[key] = (
                            item.get("gap_reason"),
                            item.get("gap_location"),
                            item.get("unblock"),
                        )
                        keys.append(key)
                    if keys != sorted(keys):
                        issues.append("gaps must be sorted by key ascending")
            elif payload is not None:
                issues.append("evidence-gaps.json top-level value is not an object")
        self.gaps = parsed_gaps

        expected = {}
        gap_verdict = self.model["gap_required_verdict"]
        for _, record in self.records:
            if record.get("verdict") == gap_verdict:
                key = record.get("key")
                gap = record.get("gap")
                if isinstance(key, str):
                    if isinstance(gap, dict):
                        expected[key] = (
                            gap.get("gap_reason"),
                            gap.get("gap_location"),
                            gap.get("unblock"),
                        )
                    else:
                        expected[key] = None
        if parsed_gaps is not None:
            if set(parsed_gaps) != set(expected):
                missing = sorted(set(expected) - set(parsed_gaps))
                extra = sorted(set(parsed_gaps) - set(expected))
                if missing:
                    issues.append("missing gaps for keys: %s" % missing)
                if extra:
                    issues.append("extra gaps for keys: %s" % extra)
            for key in sorted(set(parsed_gaps) & set(expected)):
                if parsed_gaps[key] != expected[key]:
                    issues.append("gap payload differs for key %s" % key)
        if issues:
            self.add("gap-list-mismatch", GAPS_FILE, "; ".join(issues))

    # ----- V-14 clue record ----- #
    def check_clue(self):
        path = self.spec_dir / CLUE_FILE
        issues = []
        if not path.is_file():
            issues.append("clue re-verification record missing")
        else:
            try:
                payload = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError) as exc:
                issues.append("clue record invalid JSON: %s" % exc)
                payload = None
            if isinstance(payload, dict):
                if payload.get("schema") != CLUE_SCHEMA:
                    issues.append("schema must be %s" % CLUE_SCHEMA)
                if not isinstance(payload.get("as_of"), str) or not DATE_RE.match(payload.get("as_of", "")):
                    issues.append("as_of must match YYYY-MM-DD")
                clue_pointer = payload.get("clue_pointer")
                issues.extend(_pointer_issues(clue_pointer, self.repo_root, self.model,
                                              "clue_pointer"))
                if payload.get("outcome") not in self.model["domains"]["clue_outcome"]:
                    issues.append("outcome outside closed domain: %r" % payload.get("outcome"))
                subclaims = payload.get("subclaims")
                if not isinstance(subclaims, list):
                    issues.append("subclaims must be an array")
                else:
                    seen_ids = {}
                    for index, item in enumerate(subclaims):
                        if not isinstance(item, dict):
                            issues.append("subclaims[%d] is not an object" % index)
                            continue
                        sid = item.get("id")
                        if sid not in CLUE_SUBCLAIM_IDS:
                            issues.append("subclaim[%d] id invalid: %r" % (index, sid))
                        elif sid in seen_ids:
                            issues.append("duplicate subclaim id: %s" % sid)
                        else:
                            seen_ids[sid] = index
                        if not _is_nonempty_str(item.get("claim")):
                            issues.append("subclaim %r claim must be non-empty" % sid)
                        if item.get("finding") not in CLUE_FINDINGS:
                            issues.append("subclaim %r finding outside closed set: %r"
                                          % (sid, item.get("finding")))
                        pointer = item.get("conclusion_pointer")
                        issues.extend(_pointer_issues(pointer, self.repo_root, self.model,
                                                      "subclaim %r conclusion_pointer" % sid))
                        if isinstance(pointer, dict) and isinstance(clue_pointer, dict):
                            if (pointer.get("source") == clue_pointer.get("source")
                                    and pointer.get("locator") == clue_pointer.get("locator")):
                                issues.append("subclaim %r conclusion_pointer is the clue itself" % sid)
                    missing = [sid for sid in CLUE_SUBCLAIM_IDS if sid not in seen_ids]
                    if missing:
                        issues.append("missing subclaim ids: %s" % missing)
            elif payload is not None:
                issues.append("clue record top-level value is not an object")
        if issues:
            self.add("clue-record-invalid", CLUE_FILE, "; ".join(issues))

    # ----- V-15/V-16 routing ----- #
    def check_routing(self):
        path = self.spec_dir / ROUTING_FILE
        issues = []
        payload = None
        if not path.is_file():
            issues.append("routing record missing")
        else:
            try:
                payload = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError) as exc:
                issues.append("routing record invalid JSON: %s" % exc)
                payload = None
            if payload is not None and not isinstance(payload, dict):
                issues.append("routing top-level value is not an object")
                payload = None
        self.routing = payload if isinstance(payload, dict) else None

        # recompute from records
        keys = sorted(record.get("key") for _, record in self.records
                      if isinstance(record.get("key"), str))
        failure_verdicts = set(self.model["failure_verdicts"])
        f_rep_token = self.model["f_rep_token"]
        f_non_token = self.model["f_non_token"]
        gap_verdict = self.model["gap_required_verdict"]
        failing, f_rep, f_non, f_not_eval = [], [], [], []
        for _, record in self.records:
            key = record.get("key")
            verdict = record.get("verdict")
            repairability = record.get("repairability")
            if not isinstance(key, str):
                continue
            if verdict in failure_verdicts:
                failing.append(key)
                if repairability == f_rep_token:
                    f_rep.append(key)
                if repairability == f_non_token:
                    f_non.append(key)
            if verdict == gap_verdict:
                f_not_eval.append(key)
        failing.sort()
        f_rep.sort()
        f_non.sort()
        f_not_eval.sort()
        expected_disposition = _compute_disposition(
            self.model,
            {"F": len(failing), "F_rep": len(f_rep), "F_non": len(f_non)},
        )
        expected_sha = hashlib.sha256("\n".join(keys).encode("utf-8")).hexdigest()
        in_scope = len(self.in_specs) if self.scope_parsed else len({
            record.get("source_spec") for _, record in self.records
            if isinstance(record.get("source_spec"), str)})
        self.recomputed = {
            "keys": keys,
            "record_count": len(self.records),
            "keys_sha256": expected_sha,
            "in_scope_specs": in_scope,
            "F": failing,
            "F_rep": f_rep,
            "F_non": f_non,
            "F_not_evaluated": f_not_eval,
            "gap_count": len(f_not_eval),
            "disposition": expected_disposition,
        }

        integrity_rules = {
            "record-json-invalid", "record-field-missing", "record-key-invalid",
            "record-domain-invalid", "record-pairing-invalid", "record-pointer-invalid",
            "record-runtime-evidence-invalid", "record-gap-invalid",
        }
        if self.rules_fired(integrity_rules):
            issues.append("records incomplete: record-integrity checks failed")

        if isinstance(payload, dict):
            domains = self.model["domains"]
            if payload.get("schema") != ROUTING_SCHEMA:
                issues.append("schema must be %s" % ROUTING_SCHEMA)
            if not isinstance(payload.get("as_of"), str) or not DATE_RE.match(payload.get("as_of", "")):
                issues.append("as_of must match YYYY-MM-DD")
            if payload.get("disposition") not in domains["disposition"]:
                issues.append("disposition outside closed domain: %r" % payload.get("disposition"))
            for field in ROUTING_KEYS:
                value = payload.get(field)
                if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
                    issues.append("%s must be an array of strings" % field)
                    continue
                if value != sorted(value):
                    issues.append("%s must be sorted ascending" % field)
                if len(value) != len(set(value)):
                    issues.append("%s must not repeat keys" % field)
            if not _is_int(payload.get("gap_count")):
                issues.append("gap_count must be an integer")
            rules = payload.get("rules")
            if not isinstance(rules, dict) or not all(
                    _is_nonempty_str(rules.get(key))
                    for key in ("failure", "F_rep", "F_non", "predicate_owner")):
                issues.append("rules must carry failure/F_rep/F_non/predicate_owner strings")
            source_input = payload.get("input")
            if not isinstance(source_input, dict):
                issues.append("input must be an object")
            else:
                if not _is_int(source_input.get("record_count")):
                    issues.append("input.record_count must be an integer")
                if not _is_nonempty_str(source_input.get("keys_sha256")):
                    issues.append("input.keys_sha256 must be a string")
                if not _is_int(source_input.get("in_scope_specs")):
                    issues.append("input.in_scope_specs must be an integer")
            if payload.get("disposition") != expected_disposition:
                issues.append("disposition %r != recomputed %r"
                              % (payload.get("disposition"), expected_disposition))
            for field, expected in (
                ("F", failing), ("F_rep", f_rep), ("F_non", f_non),
                ("F_not_evaluated", f_not_eval),
            ):
                if payload.get(field) != expected:
                    issues.append("%s %r != recomputed %r" % (field, payload.get(field), expected))
            if payload.get("gap_count") != len(f_not_eval):
                issues.append("gap_count %r != recomputed %d"
                              % (payload.get("gap_count"), len(f_not_eval)))
            if isinstance(source_input, dict):
                if source_input.get("record_count") != len(self.records):
                    issues.append("input.record_count %r != actual %d"
                                  % (source_input.get("record_count"), len(self.records)))
                if source_input.get("keys_sha256") != expected_sha:
                    issues.append("input.keys_sha256 does not match record keys")
                if source_input.get("in_scope_specs") != in_scope:
                    issues.append("input.in_scope_specs %r != scope IN count %d"
                                  % (source_input.get("in_scope_specs"), in_scope))
        if issues:
            self.add("routing-recompute-mismatch", ROUTING_FILE, "; ".join(issues))

    def check_branch_status(self):
        issues = []
        payload = self.routing
        if not isinstance(payload, dict):
            self.add("branch-status-invalid", ROUTING_FILE, "routing record missing or unparseable")
            return
        domains = self.model["domains"]["disposition"]
        repair_trigger_set = {value for value in domains if "repair" in value}
        reexam_trigger_set = {value for value in domains if "examine" in value}
        disposition = payload.get("disposition")
        if disposition not in domains:
            issues.append("disposition outside closed domain: %r" % disposition)
            repair_trig = False
            reexam_trig = False
        else:
            repair_trig = disposition in repair_trigger_set
            reexam_trig = disposition in reexam_trigger_set
        branches = payload.get("branches")
        if not isinstance(branches, dict):
            issues.append("branches must be an object")
            branches = {}
        for name, expected_trig in (("repair", repair_trig), ("re-examine", reexam_trig)):
            entry = branches.get(name)
            if not isinstance(entry, dict):
                issues.append("branches.%s must be an object" % name)
                continue
            status = entry.get("status")
            expected_status = "triggered" if expected_trig else "not-triggered"
            if status not in HARNESS_STATUSES:
                issues.append("branches.%s.status invalid: %r" % (name, status))
            elif status != expected_status:
                issues.append("branches.%s.status %r != expected %r"
                              % (name, status, expected_status))
            reason = entry.get("reason")
            if not isinstance(reason, str):
                issues.append("branches.%s.reason must be a string" % name)
            elif status == "not-triggered" and not reason.strip():
                issues.append("branches.%s.reason must be non-empty when not-triggered" % name)
        expected_order = []
        if repair_trig:
            expected_order.append("repair")
        if reexam_trig:
            expected_order.append("re-examine")
        if payload.get("branch_order") != expected_order:
            issues.append("branch_order %r != expected %r"
                          % (payload.get("branch_order"), expected_order))
        if issues:
            self.add("branch-status-invalid", ROUTING_FILE, "; ".join(issues))

    # ----- V-17 repair requirements ----- #
    def check_repair_set(self):
        issues = []
        payload = self.routing if isinstance(self.routing, dict) else {}
        domains = self.model["domains"]["disposition"]
        repair_trigger_set = {value for value in domains if "repair" in value}
        disposition = payload.get("disposition")
        repair_trig = disposition in repair_trigger_set
        repair_dir = self.spec_dir / REPAIR_DIR
        index_path = repair_dir / "index.md"
        if not repair_dir.is_dir():
            issues.append("repair-requirements directory missing")
        if not index_path.is_file():
            issues.append("repair-requirements/index.md missing")
            if issues:
                self.add("repair-set-mismatch", REPAIR_DIR, "; ".join(issues))
            return
        index_text = index_path.read_text(encoding="utf-8")
        first_line = ""
        for line in index_text.splitlines():
            if line.strip():
                first_line = line.strip()
                break
        status_match = re.match(r"^status:\s*(\S+)\s*$", first_line)
        status = status_match.group(1) if status_match else None
        entries = sorted(
            path.name for path in repair_dir.iterdir()
            if path.is_file() and path.name != "index.md"
        ) if repair_dir.is_dir() else []
        if repair_trig:
            expected_keys = payload.get("F_rep")
            if not isinstance(expected_keys, list) or not all(
                    isinstance(key, str) for key in expected_keys):
                expected_keys = self.recomputed.get("F_rep", [])
            if status != "triggered":
                issues.append("index.md status must be triggered, got %r" % status)
            rows = []
            header_seen = False
            for line in index_text.splitlines():
                stripped = line.strip()
                if not stripped.startswith("|"):
                    continue
                cells = _split_row(stripped)
                if _is_separator_row(cells):
                    continue
                if not header_seen:
                    if cells and cells[0].strip() == "key" and len(cells) >= 2 \
                            and cells[1].strip() == "file":
                        header_seen = True
                    continue
                if len(cells) >= 2:
                    rows.append((cells[0].strip().strip("`"), cells[1].strip().strip("`")))
            if not header_seen:
                issues.append("index.md lacks the | key | file | table")
            row_map = {}
            for key, filename in rows:
                if key in row_map:
                    issues.append("index.md repeats key %s" % key)
                row_map[key] = filename
            expected_names = sorted(key.replace("#", "__") + ".md" for key in expected_keys)
            if set(row_map) != set(expected_keys):
                missing = sorted(set(expected_keys) - set(row_map))
                extra = sorted(set(row_map) - set(expected_keys))
                if missing:
                    issues.append("index.md missing keys: %s" % missing)
                if extra:
                    issues.append("index.md extra keys: %s" % extra)
            for key in expected_keys:
                expected_name = key.replace("#", "__") + ".md"
                if row_map.get(key) not in (None, expected_name):
                    issues.append("index.md file for %s is %r, expected %r"
                                  % (key, row_map.get(key), expected_name))
            if entries != expected_names:
                issues.append("entry files %s != expected %s" % (entries, expected_names))
            for key in expected_keys:
                entry_path = repair_dir / (key.replace("#", "__") + ".md")
                if not entry_path.is_file():
                    issues.append("missing repair entry: %s" % entry_path.name)
                    continue
                entry_text = entry_path.read_text(encoding="utf-8")
                for label in REPAIR_LABELS:
                    pattern = r"(?m)^\s*-\s+\*\*" + re.escape(label) + r"\*\*:\s*(.*?)\s*$"
                    matches = re.findall(pattern, entry_text)
                    if not matches or not any(value.strip() for value in matches):
                        issues.append("%s: label %s missing or empty" % (entry_path.name, label))
        else:
            if status != "not-triggered":
                issues.append("index.md status must be not-triggered, got %r" % status)
            reason = None
            for line in index_text.splitlines():
                match = re.match(r"^reason:\s*(.*?)\s*$", line.strip())
                if match:
                    reason = match.group(1)
                    break
            if not reason:
                issues.append("index.md must carry a non-empty reason line")
            if entries:
                issues.append("not-triggered repair directory must carry no entry files: %s" % entries)
        if issues:
            self.add("repair-set-mismatch", REPAIR_DIR, "; ".join(issues))

    # ----- V-18 re-examination report ----- #
    def check_reexam_report(self):
        path = self.spec_dir / REEXAM_FILE
        issues = []
        payload = self.routing if isinstance(self.routing, dict) else {}
        domains = self.model["domains"]["disposition"]
        reexam_trigger_set = {value for value in domains if "examine" in value}
        disposition = payload.get("disposition")
        reexam_trig = disposition in reexam_trigger_set
        if not path.is_file():
            self.add("reexamination-report-invalid", REEXAM_FILE,
                     "re-examination report / not-triggered placeholder missing")
            return
        text = path.read_text(encoding="utf-8")

        def label_value(name):
            match = re.search(r"(?m)^\s*\*\*" + re.escape(name) + r"\*\*:\s*(.*?)\s*$", text)
            return match.group(1) if match else None

        status = label_value("status")
        if reexam_trig:
            if status != "triggered":
                issues.append("status must be triggered, got %r" % status)
            feasibility = label_value("feasibility")
            if feasibility not in self.model["feasibility"]:
                issues.append("feasibility outside closed domain: %r" % feasibility)
            if feasibility == self.model["feasibility_conditional"]:
                conditions = label_value("conditions")
                if not conditions:
                    issues.append("conditions must be non-empty when feasibility is %r"
                                  % feasibility)
            positions = []
            lines = text.splitlines()
            for heading in REEXAM_HEADINGS:
                found = [index for index, line in enumerate(lines) if line.strip() == heading]
                if len(found) != 1:
                    issues.append("heading %r must appear exactly once (found %d)"
                                  % (heading, len(found)))
                else:
                    positions.append(found[0])
            if len(positions) == len(REEXAM_HEADINGS) and positions != sorted(positions):
                issues.append("report headings are out of order")
            mapping_heading = REEXAM_HEADINGS[-1]
            map_start = None
            for index, line in enumerate(lines):
                if line.strip() == mapping_heading:
                    map_start = index + 1
                    break
            if map_start is None:
                issues.append("assertion-evidence mapping section missing")
            else:
                header_seen = False
                data_rows = 0
                for line in lines[map_start:]:
                    stripped = line.strip()
                    if not stripped.startswith("|"):
                        if header_seen and data_rows >= 0 and stripped.startswith("#"):
                            break
                        continue
                    cells = _split_row(stripped)
                    if _is_separator_row(cells):
                        continue
                    if not header_seen:
                        if [c.strip().lower() for c in cells[:3]] == ["assertion", "evidence", "status"]:
                            header_seen = True
                        continue
                    data_rows += 1
                    if len(cells) < 3:
                        issues.append("mapping row has fewer than three columns")
                        continue
                    assertion, evidence, row_status = cells[0].strip(), cells[1].strip(), cells[2].strip()
                    if not assertion:
                        issues.append("mapping row with empty assertion")
                    if not evidence or evidence in ("-", "TBD"):
                        issues.append("mapping row for %r has empty/placeholder evidence" % assertion)
                    if row_status not in SUB_CLAIM_FINDINGS:
                        issues.append("mapping row for %r has invalid status %r"
                                      % (assertion, row_status))
                if not header_seen:
                    issues.append("assertion-evidence mapping table header missing")
                elif data_rows == 0:
                    issues.append("assertion-evidence mapping table has no rows")
        else:
            if status != "not-triggered":
                issues.append("status must be not-triggered, got %r" % status)
            if not label_value("reason"):
                issues.append("not-triggered placeholder requires a non-empty reason")
            for heading in REEXAM_HEADINGS:
                if any(line.strip() == heading for line in text.splitlines()):
                    issues.append("not-triggered placeholder must not carry report heading %r"
                                  % heading)
        if issues:
            self.add("reexamination-report-invalid", REEXAM_FILE, "; ".join(issues))

    # ----- V-19 delivery index ----- #
    def check_delivery_index(self):
        path = self.spec_dir / DELIVERY_FILE
        issues = []
        if not path.is_file():
            self.add("delivery-index-invalid", DELIVERY_FILE, "delivery index missing")
            return
        text = path.read_text(encoding="utf-8")
        segments = []
        header_seen = False
        for line in text.splitlines():
            stripped = line.strip()
            if not stripped.startswith("|"):
                continue
            cells = _split_row(stripped)
            if _is_separator_row(cells):
                continue
            if not header_seen:
                normalized = [cell.strip().lower() for cell in cells]
                if len(cells) >= 3 and normalized[:3] == [
                        "segment", "artifacts", "verification evidence"]:
                    header_seen = True
                continue
            if len(cells) < 3:
                issues.append("delivery row has fewer than three columns")
                continue
            segment = cells[0].strip()
            artifacts = cells[1].strip()
            evidence = cells[2].strip()
            if not artifacts or not evidence:
                issues.append("segment %s has an empty cell" % segment)
            segments.append(segment)
            for token in _backticks(artifacts) + _backticks(evidence):
                candidate = token.strip()
                if not candidate or candidate.startswith(("http://", "https://")):
                    continue
                if (" " in candidate or "<" in candidate or ">" in candidate
                        or "/" not in candidate):
                    continue
                normalized = candidate
                while normalized.startswith("./"):
                    normalized = normalized[2:]
                if normalized.startswith("/"):
                    spine = self.model.get("spine_root")
                    if spine and normalized.startswith(spine):
                        continue
                    if not Path(normalized).exists():
                        issues.append("referenced path does not resolve: %s" % candidate)
                    continue
                if not (self.repo_root / normalized).exists():
                    issues.append("referenced path does not resolve: %s" % candidate)
        if not header_seen:
            issues.append("delivery index table header missing")
        if segments != ["A", "B", "C"]:
            issues.append("segment rows must be A, B, C in order, got %s" % segments)
        if "evidence-gaps.json" not in text:
            issues.append("delivery index must reference evidence-gaps.json")
        expected_gap_count = self.recomputed.get("gap_count")
        if expected_gap_count is None:
            expected_gap_count = len(self.gaps) if isinstance(self.gaps, dict) else 0
        if not re.search(r"gap_count\s*[=:]\s*%d\b" % expected_gap_count, text):
            issues.append("delivery index must disclose gap_count=%d" % expected_gap_count)
        expected_status = {}
        branches = self.routing.get("branches") if isinstance(self.routing, dict) else None
        if isinstance(branches, dict):
            for name in ("repair", "re-examine"):
                entry = branches.get(name)
                if isinstance(entry, dict) and entry.get("status") in HARNESS_STATUSES:
                    expected_status[name] = entry["status"]
        if not expected_status and isinstance(self.routing, dict):
            domains = self.model["domains"]["disposition"]
            disposition = self.routing.get("disposition")
            if disposition in domains:
                expected_status["repair"] = (
                    "triggered" if "repair" in disposition else "not-triggered")
                expected_status["re-examine"] = (
                    "triggered" if "examine" in disposition else "not-triggered")
        for name, status in expected_status.items():
            pattern = r"(?<![A-Za-z-])" + re.escape(name) + r"\s*[=:]\s*(triggered|not-triggered)"
            matches = re.findall(pattern, text)
            if not matches:
                issues.append("delivery index does not state the %s branch status" % name)
            elif status not in matches:
                issues.append("delivery index %s branch status %s disagrees with routing %s"
                              % (name, matches, status))
        if issues:
            self.add("delivery-index-invalid", DELIVERY_FILE, "; ".join(issues))

    # ----- V-20 concurrency record ----- #
    def _reading_issues(self, reading, label, serial_codes):
        issues = []
        if not isinstance(reading, dict):
            return ["%s must be an object" % label]
        requested = reading.get("requested")
        effective = reading.get("effective")
        if not _is_int(requested) or requested <= 0:
            issues.append("%s.requested must be a positive integer" % label)
            requested = None
        not_eval = self.model["gap_required_verdict"]
        effective_int = None
        if _is_int(effective):
            if effective < 0:
                issues.append("%s.effective must be >= 0" % label)
            else:
                effective_int = effective
        elif effective != not_eval:
            issues.append("%s.effective must be an integer or %r" % (label, not_eval))
        reason = reading.get("effective_reason")
        if not _is_nonempty_str(reason):
            issues.append("%s.effective_reason must be non-empty" % label)
        serial_reason = reading.get("serial_reason")
        required = False
        if requested is not None and effective_int is not None:
            if effective_int < requested:
                required = True
            if effective_int < 2 and requested > 1:
                required = True
        if required:
            if not _is_nonempty_str(serial_reason):
                issues.append("%s.serial_reason is required for a serial reading" % label)
            elif serial_codes is not None and serial_reason not in serial_codes:
                issues.append("%s.serial_reason outside closed code set: %r"
                              % (label, serial_reason))
        else:
            if serial_reason is not None and not _is_nonempty_str(serial_reason):
                issues.append("%s.serial_reason must be null or a non-empty string" % label)
            elif serial_reason is not None and serial_codes is not None \
                    and serial_reason not in serial_codes:
                issues.append("%s.serial_reason outside closed code set: %r"
                              % (label, serial_reason))
        return issues

    def _serial_codes(self):
        for candidate in (
            self.repo_root / "shared" / "declarations" / "facts" / "serial-reason.yaml",
            self.repo_root / ".specify" / "shared" / "declarations" / "facts" / "serial-reason.yaml",
        ):
            if candidate.is_file():
                try:
                    text = candidate.read_text(encoding="utf-8")
                except (OSError, UnicodeDecodeError):
                    continue
                codes = {
                    match.group(1).strip()
                    for match in re.finditer(r"(?m)^\s*-\s+code:\s*([A-Za-z0-9_-]+)\s*$", text)
                }
                if codes:
                    return codes
        return None

    def check_concurrency(self):
        path = self.spec_dir / CONCURRENCY_FILE
        issues = []
        if not path.is_file():
            self.add("concurrency-record-invalid", CONCURRENCY_FILE,
                     "concurrency record missing")
            return
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            self.add("concurrency-record-invalid", CONCURRENCY_FILE,
                     "concurrency record invalid JSON: %s" % exc)
            return
        if not isinstance(payload, dict):
            self.add("concurrency-record-invalid", CONCURRENCY_FILE,
                     "concurrency record top-level value is not an object")
            return
        if payload.get("schema") != CONCURRENCY_SCHEMA:
            issues.append("schema must be %s" % CONCURRENCY_SCHEMA)
        if not isinstance(payload.get("as_of"), str) or not DATE_RE.match(payload.get("as_of", "")):
            issues.append("as_of must match YYYY-MM-DD")
        if payload.get("split_key") not in ("dimension", "spec-slice"):
            issues.append("split_key invalid: %r" % payload.get("split_key"))
        units = payload.get("units")
        if not isinstance(units, list) or not units:
            issues.append("units must be a non-empty array")
            units = []
        dimensions = set(self.model["dimensions"])
        in_specs = self.in_specs
        serial_codes = self._serial_codes()
        unit_ids = set()
        write_surfaces = []
        for index, unit in enumerate(units):
            label = "units[%d]" % index
            if not isinstance(unit, dict):
                issues.append("%s must be an object" % label)
                continue
            unit_id = unit.get("unit_id")
            if not _is_nonempty_str(unit_id):
                issues.append("%s.unit_id must be non-empty" % label)
            elif unit_id in unit_ids:
                issues.append("duplicate unit_id: %s" % unit_id)
            else:
                unit_ids.add(unit_id)
            dims = unit.get("dimensions")
            if not isinstance(dims, list) or not all(isinstance(d, str) for d in dims):
                issues.append("%s.dimensions must be an array of strings" % label)
            else:
                bad = [d for d in dims if d not in dimensions]
                if bad:
                    issues.append("%s.dimensions outside closed domain: %s" % (label, bad))
            specs = unit.get("specs")
            if not isinstance(specs, list) or not all(isinstance(s, str) for s in specs):
                issues.append("%s.specs must be an array of strings" % label)
            elif in_specs:
                bad = [s for s in specs if s not in in_specs]
                if bad:
                    issues.append("%s.specs outside IN spec set: %s" % (label, bad))
            if not _is_nonempty_str(unit.get("ownership")):
                issues.append("%s.ownership must be non-empty" % label)
            surface = unit.get("write_surface")
            if not _is_nonempty_str(surface):
                issues.append("%s.write_surface must be non-empty" % label)
            elif surface != "read-only-return":
                write_surfaces.append((label, surface))
                for fixed in FIXED_TOP_JSON:
                    if surface.endswith("/" + fixed) or surface == fixed:
                        issues.append("%s.write_surface names a shared aggregate file: %s"
                                      % (label, surface))
            issues.extend(self._reading_issues(unit, label, serial_codes))
        for i in range(len(write_surfaces)):
            for j in range(i + 1, len(write_surfaces)):
                left_label, left = write_surfaces[i]
                right_label, right = write_surfaces[j]
                left_stem = left.rstrip("*")
                right_stem = right.rstrip("*")
                if left_stem == right_stem or left_stem.startswith(right_stem) \
                        or right_stem.startswith(left_stem):
                    issues.append("write_surface overlap between %s and %s"
                                  % (left_label, right_label))
        span_dimensions = set()
        span_specs = set()
        if self.scope_parsed:
            for row in self.scope_rows:
                if row["decision"] != "IN":
                    continue
                span_specs.add(row["spec_dir"])
                for token in row["dimension"].split(","):
                    token = token.strip()
                    if token and token != "-":
                        span_dimensions.add(token)
        else:
            for _, record in self.records:
                if isinstance(record.get("source_spec"), str):
                    span_specs.add(record["source_spec"])
                for item in record.get("dimension") or []:
                    if isinstance(item, str):
                        span_dimensions.add(item)
        requires_multi = len(span_dimensions) >= 2 or len(span_specs) >= 2
        if requires_multi and len(units) < 2:
            issues.append("range spans multiple dimensions/specs; units must be >= 2, got %d"
                          % len(units))
        merge = payload.get("merge")
        if not isinstance(merge, dict):
            issues.append("merge must be an object")
        else:
            if merge.get("order_independent") is not True:
                issues.append("merge.order_independent must be true")
            if merge.get("duplicate_keys") != 0:
                issues.append("merge.duplicate_keys must be 0, got %r"
                              % merge.get("duplicate_keys"))
            record_count = len(self.records)
            if merge.get("unique_keys") != record_count:
                issues.append("merge.unique_keys %r != records %d"
                              % (merge.get("unique_keys"), record_count))
            conflicts = merge.get("conflicts")
            if not isinstance(conflicts, list):
                issues.append("merge.conflicts must be an array")
            else:
                for index, conflict in enumerate(conflicts):
                    clabel = "merge.conflicts[%d]" % index
                    if not isinstance(conflict, dict):
                        issues.append("%s must be an object" % clabel)
                        continue
                    if not _is_nonempty_str(conflict.get("key")):
                        issues.append("%s.key must be non-empty" % clabel)
                    if conflict.get("resolution") not in CONFLICT_RESOLUTIONS:
                        issues.append("%s.resolution invalid: %r"
                                      % (clabel, conflict.get("resolution")))
                    pointers = conflict.get("evidence_pointers")
                    if not isinstance(pointers, list) or not pointers:
                        issues.append("%s.evidence_pointers must be a non-empty array" % clabel)
                    else:
                        for pointer in pointers:
                            issues.extend(_pointer_issues(
                                pointer, self.repo_root, self.model,
                                "%s.evidence_pointers" % clabel))
                    if not _is_nonempty_str(conflict.get("note")):
                        issues.append("%s.note must be non-empty" % clabel)
        issues.extend(self._reading_issues(payload.get("stage_reading"), "stage_reading",
                                           serial_codes))
        if issues:
            self.add("concurrency-record-invalid", CONCURRENCY_FILE, "; ".join(issues))

    # ----- run and measure ----- #
    def run(self):
        self.check_scope()
        self.load_records()
        self.check_records()
        self.check_spec_coverage()
        self.check_gaps()
        self.check_clue()
        self.check_routing()
        self.check_branch_status()
        self.check_repair_set()
        self.check_reexam_report()
        self.check_delivery_index()
        self.check_concurrency()
        return self.build_envelope()

    def measured(self):
        verdict_counts = {value: 0 for value in self.model["domains"]["verdict"]}
        for _, record in self.records:
            verdict = record.get("verdict")
            if isinstance(verdict, str) and verdict in verdict_counts:
                verdict_counts[verdict] += 1
        repair_dir = self.spec_dir / REPAIR_DIR
        repair_entries = 0
        if repair_dir.is_dir():
            repair_entries = sum(
                1 for path in repair_dir.iterdir()
                if path.is_file() and path.name != "index.md"
            )
        disposition = None
        if isinstance(self.routing, dict) and _is_nonempty_str(self.routing.get("disposition")):
            disposition = self.routing.get("disposition")
        gap_count = len(self.gaps) if isinstance(self.gaps, dict) else 0
        return {
            "records": len(self.records),
            "in_scope_specs": len(self.in_specs),
            "verdicts": verdict_counts,
            "disposition": disposition,
            "repair_entries": repair_entries,
            "gap_count": gap_count,
        }

    def build_envelope(self):
        decision = "block" if self.findings else "pass"
        checked_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        return {
            "action": "check",
            "decision": decision,
            "findings": self.findings,
            "measured": self.measured(),
            "checked_at": checked_at,
        }


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def build_parser():
    parser = argparse.ArgumentParser(
        prog="retrospective-closure-check.py",
        description="Deterministic read-only closure check for the efficiency retrospective.",
    )
    configure_parser(
        parser,
        effects="read-only; the only write is the file named by --json-out",
        codes="0 pass; 1 block (at least one finding); 2 input error",
    )
    parser.add_argument("--spec-dir", default=None,
                        help="spec directory holding requirements.md and the A/B/C deliverables")
    parser.add_argument("--repo", default=None,
                        help="repository root for repo-relative pointer resolution (default: cwd)")
    parser.add_argument("--json", action="store_true",
                        help="print the JSON envelope on stdout")
    parser.add_argument("--json-out", default=None,
                        help="write the JSON envelope to this file")
    return parser


def _render_text(envelope):
    lines = ["retrospective-closure-check: decision=%s findings=%d"
             % (envelope["decision"], len(envelope["findings"]))]
    for finding in envelope["findings"]:
        lines.append("  - [%s] %s %s: %s" % (
            finding["severity"], finding["rule"], finding["path"], finding["detail"]))
    return "\n".join(lines) + "\n"


def main(argv=None):
    guard_argv(argv, declared=DECLARED_OPTIONS)
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.spec_dir:
        sys.stderr.write("retrospective-closure-check: input error: --spec-dir is required\n")
        return EXIT_INPUT
    spec_dir = Path(args.spec_dir)
    if not spec_dir.is_dir():
        sys.stderr.write(
            "retrospective-closure-check: input error: --spec-dir does not exist: %s\n"
            % args.spec_dir)
        return EXIT_INPUT
    repo_root = Path(args.repo) if args.repo else Path.cwd()
    try:
        repo_root = repo_root.resolve()
    except OSError:
        repo_root = repo_root.absolute()
    spec_dir = spec_dir.resolve()

    requirements = spec_dir / "requirements.md"
    if not requirements.is_file():
        sys.stderr.write(
            "retrospective-closure-check: input error: requirements.md missing under %s\n"
            % spec_dir)
        return EXIT_INPUT
    try:
        model = load_owner_model(requirements)
    except InputError as exc:
        sys.stderr.write("retrospective-closure-check: input error: %s\n" % exc)
        return EXIT_INPUT

    try:
        checker = ClosureChecker(spec_dir, repo_root, model)
        envelope = checker.run()
    except InputError as exc:
        sys.stderr.write("retrospective-closure-check: input error: %s\n" % exc)
        return EXIT_INPUT

    payload = json.dumps(envelope, ensure_ascii=False, indent=2) + "\n"
    if args.json_out:
        try:
            out_path = Path(args.json_out)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(payload, encoding="utf-8")
        except OSError as exc:
            sys.stderr.write(
                "retrospective-closure-check: input error: cannot write --json-out: %s\n"
                % exc)
            return EXIT_INPUT
    if args.json:
        sys.stdout.write(payload)
    else:
        sys.stdout.write(_render_text(envelope))
    return EXIT_PASS if envelope["decision"] == "pass" else EXIT_BLOCK


if __name__ == "__main__":
    sys.exit(main())
