#!/usr/bin/env python3
"""Read-only deterministic skill-delegation checker.

Parses each skill's `## Delegation Declaration` section against the declaration
grammar owned by the minimal declaration fact, emits only the closed finding labels
read from that fact, and runs the undeclared execution-reference audit with the
exclusion markers and execution-context verbs read from the same fact.

Read-only: zero disk writes, no bytecode, no cache, no lock, no temporary file and no
network. The same input produces byte-identical output. Exit codes: 0 pass (no
findings), 1 one or more findings, 2 input or usage error (diagnostics on stderr and
no guessed pass envelope).
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse
import json
import re
from pathlib import Path

_ENGINE_DIR = Path(__file__).resolve().parent
if str(_ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(_ENGINE_DIR))

try:
    import declaration_reader
except Exception:
    declaration_reader = None

try:
    from script_interface_cli import VersionAction, configure_parser, guard_argv
except Exception:
    VersionAction = None

    def configure_parser(parser, **_kwargs):
        return parser

    def guard_argv(_argv=None, declared=None, **_kwargs):
        return None

FACT_SLUG = "skill-delegation"
CHECKER_NAME = "skill-delegation-check.py"
SCHEMA_VERSION = 1
EXIT_PASS = 0
EXIT_FINDINGS = 1
EXIT_INPUT = 2

PROGRAMMATIC_HEADING = "## Programmatic Contract"
FRONTMATTER_FENCE = "---"
SKILL_FILE = "SKILL.md"

REQUIRED_FACT_KEYS = ("fact", "kind", "statement", "consumers", "former_carriers")
STATEMENT_KEYS = (
    "finding_labels",
    "declaration_grammar",
    "driver_loop_targets",
    "execution_context_verbs",
    "audit_exclusion_markers",
)
GRAMMAR_KEYS = ("heading", "item_prefix", "separator", "target_delimiter")
ROLE_KEYWORDS = (
    ("cycle", "cycle"),
    ("undeclared", "undeclared"),
    ("unresolvable", "unresolvable"),
    ("duplicate", "duplicate"),
    ("forbidden", "forbidden"),
    ("empty", "empty"),
    ("malformed", "malformed"),
)

FENCE_OPEN_RE = re.compile(r"^\s*(`{3,}|~{3,})")
H12_HEADING_RE = re.compile(r"^#{1,2}\s")
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
SKILL_SUFFIX = "SKILL.md"
LABEL_PREFIX = "skill:"
COMMAND_PREFIX = "speckit."
PATH_DOT = ".."

PROJECT_LADDER = ("skills/external/", "skills/internal/")
CLIENT_LADDER = (".specify/skills/", ".specify/skills/internal/")


class InputError(Exception):
    def __init__(self, detail, labeled=False):
        super().__init__(detail)
        self.labeled = labeled


def _is_cjk(text):
    return any(0x4E00 <= ord(ch) <= 0x9FFF for ch in text)


def _resolve_labels(labels):
    if not isinstance(labels, list) or len(labels) != 7:
        raise InputError("skill-delegation fact finding_labels must hold seven labels")
    values = []
    for item in labels:
        if not isinstance(item, str) or not item.strip():
            raise InputError("skill-delegation fact finding_labels holds an invalid member")
        values.append(item)
    resolved = {}
    for role, keyword in ROLE_KEYWORDS:
        matches = [value for value in values if keyword in value]
        if len(matches) != 1:
            raise InputError(
                "skill-delegation fact finding_labels cannot resolve role %r" % role)
        resolved[role] = matches[0]
    if len(set(resolved.values())) != 7:
        raise InputError(
            "skill-delegation fact finding_labels do not cover seven distinct labels")
    return resolved


def _string_list(statement, key, allow_empty=False):
    value = statement.get(key)
    if not isinstance(value, list) or (not value and not allow_empty):
        raise InputError("skill-delegation fact statement.%s must be a non-empty sequence" % key)
    for item in value:
        if not isinstance(item, str) or not item.strip():
            raise InputError("skill-delegation fact statement.%s holds an invalid member" % key)
    return list(value)


def _validate_domains(body):
    if not isinstance(body, dict):
        raise InputError("skill-delegation fact must be a mapping")
    for key in REQUIRED_FACT_KEYS:
        if key not in body:
            raise InputError("skill-delegation fact misses mandatory key %r" % key)
    if body.get("fact") != FACT_SLUG:
        raise InputError("skill-delegation fact carries the wrong fact name")
    if body.get("kind") != "mapping":
        raise InputError("skill-delegation fact must have kind mapping")
    if not isinstance(body.get("consumers"), list):
        raise InputError("skill-delegation fact consumers must be a sequence")
    if body.get("former_carriers") != []:
        raise InputError("skill-delegation fact former_carriers must be empty")
    statement = body.get("statement")
    if not isinstance(statement, dict):
        raise InputError("skill-delegation fact statement must be a mapping")
    if list(statement.keys()) != list(STATEMENT_KEYS):
        raise InputError(
            "skill-delegation fact statement keys must be exactly %s" % (STATEMENT_KEYS,))

    labels = _resolve_labels(statement.get("finding_labels"))

    grammar = statement.get("declaration_grammar")
    if not isinstance(grammar, dict):
        raise InputError("skill-delegation fact declaration_grammar must be a mapping")
    if set(grammar.keys()) != set(GRAMMAR_KEYS):
        raise InputError("skill-delegation fact declaration_grammar keys must be exact")
    for key in GRAMMAR_KEYS:
        if not isinstance(grammar.get(key), str) or not grammar.get(key):
            raise InputError(
                "skill-delegation fact declaration_grammar.%s must be non-empty text" % key)
    if len(grammar["target_delimiter"]) != 1:
        raise InputError(
            "skill-delegation fact declaration_grammar.target_delimiter must be one character")

    driver_targets = _string_list(statement, "driver_loop_targets")
    verbs = _string_list(statement, "execution_context_verbs")

    markers_map = statement.get("audit_exclusion_markers")
    if not isinstance(markers_map, dict) or len(markers_map) != 5:
        raise InputError(
            "skill-delegation fact audit_exclusion_markers must hold exactly five groups")
    markers = []
    for group, members in markers_map.items():
        if not isinstance(members, list) or not members:
            raise InputError(
                "skill-delegation fact audit_exclusion_markers group %r must be a non-empty sequence" % group)
        for member in members:
            if not isinstance(member, str) or not member.strip():
                raise InputError(
                    "skill-delegation fact audit_exclusion_markers group %r holds an invalid member" % group)
            markers.append(member)

    return {
        "labels": labels,
        "heading": grammar["heading"],
        "prefix": grammar["item_prefix"],
        "separator": grammar["separator"],
        "delimiter": grammar["target_delimiter"],
        "driver_targets": set(driver_targets),
        "verbs": verbs,
        "markers": markers,
    }


def _load_domains(repo):
    if declaration_reader is None:
        raise InputError(
            "owner-unavailable: .specify/scripts/python/declaration_reader.py is unavailable",
            labeled=True)
    try:
        body = declaration_reader.load_fact(str(repo), FACT_SLUG)["body"]
    except declaration_reader.DeclarationError as error:
        if not getattr(error, "degraded", False) and \
                getattr(error, "template", None) == declaration_reader.ABSENT_FINDING:
            raise InputError(declaration_reader.absent_label(FACT_SLUG), labeled=True)
        raise InputError(
            "owner-unavailable: skill-delegation fact unusable: %s" % error, labeled=True)
    except Exception as error:
        raise InputError(
            "owner-unavailable: skill-delegation fact unusable: %s" % error, labeled=True)
    try:
        return _validate_domains(body)
    except InputError as error:
        raise InputError("owner-unavailable: %s" % error, labeled=True)


def _detect_tree_mode(repo):
    if not repo.is_dir():
        raise InputError(
            "owner-unavailable: repository root is not a directory: %s" % repo, labeled=True)
    if (repo / "skills" / "external").is_dir() or (repo / "skills" / "internal").is_dir():
        return "framework-source"
    if (repo / ".specify" / "skills").is_dir():
        return "client-install"
    raise InputError(
        "owner-unavailable: cannot determine tree mode: neither skill layer is present under %s"
        % repo, labeled=True)


def _skill_entries(repo, mode):
    entries = []
    if mode == "framework-source":
        layers = (
            (repo / "skills" / "external", "external"),
            (repo / "skills" / "internal", "internal"),
        )
        for root, layer in layers:
            if not root.is_dir():
                continue
            for directory in sorted(root.iterdir(), key=lambda path: path.name):
                if not directory.is_dir():
                    continue
                skill_file = directory / "SKILL.md"
                if skill_file.is_file():
                    entries.append({
                        "name": directory.name,
                        "path": skill_file,
                        "rel": skill_file.relative_to(repo).as_posix(),
                        "dir_rel": directory.relative_to(repo).as_posix(),
                        "layer": layer,
                    })
    else:
        root = repo / ".specify" / "skills"
        if root.is_dir():
            for directory in sorted(root.iterdir(), key=lambda path: path.name):
                if not directory.is_dir() or directory.name == "internal":
                    continue
                skill_file = directory / "SKILL.md"
                if skill_file.is_file():
                    entries.append({
                        "name": directory.name,
                        "path": skill_file,
                        "rel": skill_file.relative_to(repo).as_posix(),
                        "dir_rel": directory.relative_to(repo).as_posix(),
                        "layer": "external",
                    })
            internal = root / "internal"
            if internal.is_dir():
                for directory in sorted(internal.iterdir(), key=lambda path: path.name):
                    if not directory.is_dir():
                        continue
                    skill_file = directory / "SKILL.md"
                    if skill_file.is_file():
                        entries.append({
                            "name": directory.name,
                            "path": skill_file,
                            "rel": skill_file.relative_to(repo).as_posix(),
                            "dir_rel": directory.relative_to(repo).as_posix(),
                            "layer": "internal",
                        })
    entries.sort(key=lambda entry: entry["rel"])
    return entries


def _build_skill_index(entries):
    index = {}
    for entry in entries:
        index.setdefault(entry["name"], []).append(entry)
    return index


def _read_text(path):
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise InputError("cannot read skill file %s: %s" % (path, error))


def _mask_comments(text):
    return COMMENT_RE.sub(
        lambda match: re.sub(r"[^\n]", " ", match.group(0)), text)


def _mask_frontmatter(lines):
    if lines and lines[0].strip() == FRONTMATTER_FENCE:
        for index in range(1, len(lines)):
            if lines[index].strip() == FRONTMATTER_FENCE:
                for position in range(0, index + 1):
                    lines[position] = ""
                break


def _mask_fences(lines):
    fence_char = None
    fence_len = 0
    for index, line in enumerate(lines):
        if fence_char is None:
            match = FENCE_OPEN_RE.match(line)
            if match:
                marker = match.group(1)
                fence_char = marker[0]
                fence_len = len(marker)
                lines[index] = ""
        else:
            stripped = line.strip()
            if stripped and len(stripped) >= fence_len and all(
                    ch == fence_char for ch in stripped):
                lines[index] = ""
                fence_char = None
                fence_len = 0
            else:
                lines[index] = ""


def _masked_lines(text):
    lines = text.split("\n")
    _mask_frontmatter(lines)
    lines = _mask_comments("\n".join(lines)).split("\n")
    _mask_fences(lines)
    return lines


def _section_end(lines, start):
    for index in range(start + 1, len(lines)):
        if H12_HEADING_RE.match(lines[index]):
            return index
    return len(lines)


def _mask_sections(lines, heading):
    marks = []
    for index, line in enumerate(lines):
        if line.rstrip() == heading:
            marks.append((index, _section_end(lines, index)))
    for start, end in marks:
        for position in range(start, end):
            lines[position] = ""


def _resolve_name_reference(name, skill_index):
    hits = skill_index.get(name, [])
    if hits:
        layers = {entry["layer"] for entry in hits}
        if len(layers) > 1:
            return "failure", "name resolves to two distinct layers"
        return "skill", hits[0]["name"]
    lowered = name.lower()
    matches = []
    for candidate, values in skill_index.items():
        if candidate.lower() == lowered:
            matches.extend(values)
    if matches:
        layers = {entry["layer"] for entry in matches}
        if len(layers) > 1:
            return "failure", "name resolves to two distinct layers"
        if len(matches) > 1:
            return "failure", "name resolves to more than one case-insensitive candidate"
        return "skill", matches[0]["name"]
    return "failure", "name does not resolve to a skill"


def _resolve_path_reference(text, repo, mode, skill_index):
    if text.startswith("./"):
        text = text[2:]
    ladder = PROJECT_LADDER if mode == "framework-source" else CLIENT_LADDER
    if not any(text == prefix.rstrip("/") or text.startswith(prefix) for prefix in ladder):
        return "failure", "path falls outside the position ladder"
    for values in skill_index.values():
        for entry in values:
            directory = entry["dir_rel"]
            if text == directory or text + "/SKILL.md" == entry["rel"]:
                return "skill", entry["name"]
    return "failure", "path does not resolve to a skill"


def _normalize_reference(raw, repo, mode, skill_index):
    if not isinstance(raw, str):
        return "failure", "reference is not text"
    text = raw.strip()
    if not text:
        return "failure", "empty reference"
    if text[0] in ("\"", "'"):
        if len(text) < 2 or text[-1] != text[0]:
            return "failure", "unpaired wrapping quote"
        text = text[1:-1].strip()
    if not text:
        return "failure", "empty reference"
    if "<" in text or ">" in text:
        return "failure", "placeholder reference"
    if text.startswith(LABEL_PREFIX):
        text = text[len(LABEL_PREFIX):]
        if not text:
            return "failure", "empty reference after label"
    if text.startswith("@/"):
        text = text[2:]
    elif text.startswith("@") or text.startswith("/"):
        text = text[1:]
    if not text:
        return "failure", "empty reference after prefix"
    if text.endswith(SKILL_SUFFIX):
        text = text[:-len(SKILL_SUFFIX)]
    if text.endswith("/"):
        text = text[:-1]
    if not text:
        return "failure", "empty reference after suffix"
    if "/" in text:
        if PATH_DOT in text.split("/"):
            return "failure", "relative parent segment in path reference"
        return _resolve_path_reference(text, repo, mode, skill_index)
    if text.startswith(COMMAND_PREFIX):
        return "command-surface", text
    return _resolve_name_reference(text, skill_index)


def _finding(code, skill, rel, line, detail):
    return {
        "code": code,
        "skill": skill,
        "path": rel,
        "line": int(line),
        "detail": detail,
    }


def _parse_declaration_line(line, domains):
    prefix = domains["prefix"]
    delimiter = domains["delimiter"]
    separator = domains["separator"]
    if not line.startswith(prefix):
        return None
    rest = line[len(prefix):]
    if not rest.startswith(delimiter):
        return None
    body = rest[len(delimiter):]
    close = body.find(delimiter)
    if close <= 0:
        return None
    raw_target = body[:close]
    tail = body[close + len(delimiter):]
    if not tail.startswith(separator):
        return None
    condition = tail[len(separator):]
    return raw_target, condition


def _parse_skill_declaration(entry, lines, domains, repo, mode, skill_index):
    skill_name = entry["name"]
    rel = entry["rel"]
    labels = domains["labels"]
    heading = domains["heading"]
    headings = [
        index for index, line in enumerate(lines)
        if line.rstrip() == heading
    ]
    findings = []
    parsed_entries = []
    declared = set()

    if len(headings) > 1:
        for index in headings[1:]:
            findings.append(_finding(
                labels["malformed"], skill_name, rel, index + 1,
                "duplicate declaration section: %d sections found at lines %s" % (
                    len(headings), ", ".join(str(item + 1) for item in headings))))
    if not headings:
        return {"findings": findings, "entries": parsed_entries, "declared": declared}

    start = headings[0]
    end = _section_end(lines, start)
    seen = set()
    for index in range(start + 1, end):
        raw_line = lines[index]
        if not raw_line.strip():
            continue
        line_no = index + 1
        parsed = _parse_declaration_line(raw_line, domains)
        if parsed is None:
            findings.append(_finding(
                labels["malformed"], skill_name, rel, line_no,
                "declaration line does not match the entry grammar: %r" % raw_line.strip()))
            continue
        raw_target, condition = parsed
        if not condition.strip():
            findings.append(_finding(
                labels["empty"], skill_name, rel, line_no,
                "declaration condition is empty for target %r" % raw_target))
        outcome, value = _normalize_reference(raw_target, repo, mode, skill_index)
        normalized = None
        if outcome == "skill":
            normalized = value
        else:
            findings.append(_finding(
                labels["unresolvable"], skill_name, rel, line_no,
                "target reference %r is not a resolvable skill (%s)" % (raw_target, value)))
        if normalized is not None:
            if normalized in domains["driver_targets"]:
                findings.append(_finding(
                    labels["forbidden"], skill_name, rel, line_no,
                    "target %s is a forbidden driver/loop target" % normalized))
            if normalized in seen:
                findings.append(_finding(
                    labels["duplicate"], skill_name, rel, line_no,
                    "target %s repeats an earlier normalized declaration target" % normalized))
            seen.add(normalized)
            declared.add(normalized)
        parsed_entries.append({
            "line": line_no,
            "raw": raw_target,
            "normalized": normalized,
            "condition": condition,
        })
    return {"findings": findings, "entries": parsed_entries, "declared": declared}


def _path_between(graph, start, goal):
    queue = [(start, [start])]
    visited = set()
    while queue:
        node, path = queue.pop(0)
        if node == goal:
            return path
        if node in visited:
            continue
        visited.add(node)
        for neighbour in sorted(graph.get(node, ())):
            if neighbour not in visited:
                queue.append((neighbour, path + [neighbour]))
    return None


def _cycle_path(graph, source, target):
    if target == source:
        return [source, target]
    path = _path_between(graph, target, source)
    if path is None:
        return None
    return [source] + path


def _sentence_ranges(text, delimiter):
    ranges = []
    start = 0
    inside = False
    for index, char in enumerate(text):
        if char == delimiter:
            inside = not inside
            continue
        if char == "\n":
            ranges.append((start, index))
            start = index + 1
            continue
        if char in "。；;":
            ranges.append((start, index + 1))
            start = index + 1
            continue
        if not inside and char in ".!?":
            ranges.append((start, index + 1))
            start = index + 1
    if start < len(text):
        ranges.append((start, len(text)))
    return ranges


def _english_whole_word(pattern_text, sentence):
    pattern = r"(?<![A-Za-z0-9_])" + re.escape(pattern_text) + r"(?![A-Za-z0-9_])"
    return re.search(pattern, sentence, re.IGNORECASE) is not None


def _marker_hit(marker, sentence):
    if _is_cjk(marker):
        return marker in sentence
    return _english_whole_word(marker, sentence)


def _verb_hit(verb, sentence):
    if _is_cjk(verb):
        return verb in sentence
    return _english_whole_word(verb, sentence)


def _inbound_hit(sentence, span_texts, verbs):
    cjk_verbs = [verb for verb in verbs if _is_cjk(verb)]
    if not cjk_verbs:
        return False
    tail = "|".join(re.escape(verb) for verb in sorted(cjk_verbs))
    for span_text in span_texts:
        pattern = (
            "由" + r"\s*(?:" + re.escape(span_text) + ")" + r"\s*(?:" + tail + ")"
        )
        if re.search(pattern, sentence) is not None:
            return True
    return False


def _audit_skill(entry, lines, declared, domains, repo, mode, skill_index):
    skill_name = entry["name"]
    rel = entry["rel"]
    audit_lines = list(lines)
    _mask_sections(audit_lines, PROGRAMMATIC_HEADING)
    _mask_sections(audit_lines, domains["heading"])
    text = "\n".join(audit_lines)
    delimiter = domains["delimiter"]
    escaped = re.escape(delimiter)
    span_re = re.compile(
        "(?<!" + escaped + ")" + escaped
        + "([^" + escaped + r"\n]+)" + escaped + "(?!" + escaped + ")"
    )
    marker_set = set(domains["markers"])
    candidates = []
    for match in span_re.finditer(text):
        raw_ref = match.group(1)
        outcome, value = _normalize_reference(raw_ref, repo, mode, skill_index)
        if outcome != "skill":
            continue
        normalized = value
        if normalized == skill_name:
            continue
        if normalized in marker_set:
            continue
        candidates.append({
            "start": match.start(),
            "line": text.count("\n", 0, match.start()) + 1,
            "raw": raw_ref,
            "normalized": normalized,
            "span_texts": [match.group(0), raw_ref],
        })
    if not candidates:
        return []

    ranges = _sentence_ranges(text, delimiter)
    findings = []
    for start, end in ranges:
        in_range = [item for item in candidates if start <= item["start"] < end]
        if not in_range:
            continue
        sentence = text[start:end]
        if any(_marker_hit(marker, sentence) for marker in domains["markers"]):
            continue
        span_texts = []
        for item in in_range:
            span_texts.extend(item["span_texts"])
        if _inbound_hit(sentence, span_texts, domains["verbs"]):
            continue
        if not any(_verb_hit(verb, sentence) for verb in domains["verbs"]):
            continue
        for item in in_range:
            if item["normalized"] in declared:
                continue
            findings.append(_finding(
                domains["labels"]["undeclared"], skill_name, rel, item["line"],
                "execution reference %r resolves to %s which is not declared by this skill"
                % (item["raw"], item["normalized"])))
    return findings


def _check(repo, mode, domains, entries):
    skill_index = _build_skill_index(entries)
    findings = []
    parsed = []
    for entry in entries:
        text = _read_text(entry["path"])
        lines = _masked_lines(text)
        result = _parse_skill_declaration(entry, lines, domains, repo, mode, skill_index)
        findings.extend(result["findings"])
        parsed.append((entry, lines, result))

    graph = {entry["name"]: set() for entry in entries}
    for entry, _lines, result in parsed:
        for item in result["entries"]:
            if item["normalized"] is not None:
                graph[entry["name"]].add(item["normalized"])
    for entry, _lines, result in parsed:
        for item in result["entries"]:
            target = item["normalized"]
            if target is None:
                continue
            cycle = _cycle_path(graph, entry["name"], target)
            if cycle is not None:
                findings.append(_finding(
                    domains["labels"]["cycle"], entry["name"], entry["rel"], item["line"],
                    "delegation cycle: %s" % " -> ".join(cycle)))

    for entry, lines, result in parsed:
        findings.extend(_audit_skill(
            entry, lines, result["declared"], domains, repo, mode, skill_index))
    findings.sort(key=lambda finding: (
        finding["path"], finding["line"], finding["code"], finding["skill"]))
    return findings


def build_parser():
    parser = argparse.ArgumentParser(
        prog=CHECKER_NAME,
        description=(
            "Read-only deterministic checker for skill delegation declarations "
            "and undeclared execution references."
        ),
        allow_abbrev=False,
    )
    configure_parser(
        parser,
        effects="none; read-only: writes no file, cache, lock, temporary file or network request",
        codes="0 pass (no findings); 1 one or more findings; 2 input or usage error",
    )
    parser.add_argument(
        "--action", required=True, choices=("check",),
        help="the single action to run: check")
    parser.add_argument(
        "--repo", default=None,
        help="repository root to scan (default resolved from this script's location)")
    parser.add_argument(
        "--format", default="text", choices=("text", "json"),
        help="output format: text or json")
    if VersionAction is not None:
        VersionAction.attach(parser)
    return parser


def _default_repo():
    if declaration_reader is not None:
        return Path(declaration_reader.find_repo(Path(__file__)))
    return Path(__file__).resolve().parents[2]


def main(argv=None):
    guard_argv(argv, declared=["--action", "--repo", "--format"])
    parser = build_parser()
    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve() if args.repo else _default_repo()
    try:
        mode = _detect_tree_mode(repo)
        domains = _load_domains(repo)
        entries = _skill_entries(repo, mode)
        findings = _check(repo, mode, domains, entries)
    except InputError as error:
        if error.labeled:
            print(str(error), file=sys.stderr)
        else:
            print("skill-delegation-check: %s" % error, file=sys.stderr)
        return EXIT_INPUT
    verdict = "pass" if not findings else "fail"
    payload = {
        "schema_version": SCHEMA_VERSION,
        "action": "check",
        "tree_mode": mode,
        "verdict": verdict,
        "skills_checked": len(entries),
        "findings": findings,
        "fact": FACT_SLUG,
    }
    if args.format == "json":
        print(json.dumps(payload, ensure_ascii=False))
    else:
        for finding in findings:
            print("%s:%d: %s: %s" % (
                finding["path"], finding["line"], finding["code"], finding["detail"]))
        print("skill-delegation-check: verdict=%s skills=%d findings=%d" % (
            verdict, len(entries), len(findings)))
    return EXIT_PASS if verdict == "pass" else EXIT_FINDINGS


if __name__ == "__main__":
    sys.exit(main())
