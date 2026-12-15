"""Contract tests: R1/R2 documentation pattern and index discipline (Feature 124).

Owner of the five mechanical faces, their counterexample duties and the review-dimension
split: ``.specify/specs/124-docs-pattern-discipline/contracts/guard-module.contract.md``
(C-22.1 … C-22.5, C-23). The rule text itself belongs to
``docs/concepts/documentation-model.md`` § R1 / § R2; this module only judges document
structure and set membership, never runtime behaviour.

Engine reuse (never a second judgment surface):
* link face 1 — ``skills/external/create-docs/scripts/docs-utils.py --action validate``;
* declaration face 3 — ``scripts/python/doc-consistency-check.py --faces reader``;
* near-copy threshold/line normalisation of face 4 — the duplicate face's own constants
  and helpers (``DUPLICATE_FUZZY_MIN`` / ``DUPLICATE_FUZZY_RATIO`` / ``normalise``).

Faces 2, 4 (grammar) and 5 are test-local structural parsing — the design records this
split (``research.md`` Q6). Review dimensions (anchor stability, R1 semantics, projection
freshness) are NOT asserted here and MUST NOT be claimed as mechanically guaranteed.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import pytest

from script_api import load_engine_module, run_engine_in_process

REPO_ROOT = Path(__file__).resolve().parents[2]
OWNER_DOC = REPO_ROOT / "docs" / "concepts" / "documentation-model.md"
DOCS_UTILS = REPO_ROOT / "skills" / "external" / "create-docs" / "scripts" / "docs-utils.py"
CHECKER = REPO_ROOT / "scripts" / "python" / "doc-consistency-check.py"
BASELINE = (
    REPO_ROOT
    / ".specify"
    / "specs"
    / "124-docs-pattern-discipline"
    / "test-evidence"
    / "docs-pattern-baseline.md"
)

pytestmark = pytest.mark.contract

FORMAL_DIRS = (
    "docs/concepts",
    "docs/tutorials",
    "docs/tasks",
    "docs/reference",
    "docs/decisions",
    "docs/contribute",
)
ROOT_ENTRIES = ("README.md", "ARCHITECTURE.md", "CONTRIBUTING.md", "CHANGELOG.md")

# C-10: R1's subject set is the docs/ document space plus the two skills' output positions.
# Owner documents (shared/, .specify/), dated records and test pins are outside it (C-07…C-09).
R1_SUBJECT_DOCS = (OWNER_DOC,)
OWNER_DOCUMENT_ROOTS = ("shared/", ".specify/", "tests/")

R1_HEADING = "## R1 "
R2_HEADING = "## R2 "
OWNER_QUESTION_LINE = "1. **Owner question**"
DRIFT_QUESTION_LINE = "2. **Drift question**"
NO_OWNER_SENTENCE = "An unowned concrete fact MUST NOT enter the documentation space."
BOUNDARY_PREFIXES = (
    "- **B1 — Owner documents**:",
    "- **B2 — Dated records**:",
    "- **B3 — Test literal pins**:",
    "- **B4 — Subject set**:",
)
R2_DECISION_SENTENCE = "The docs root index layer is the single machine-readable index."
R2_ROLE_SENTENCE = "The Documentation Map is not a second full index"

SOURCE_MARKER_RE = re.compile(r"^(?:>\s?)?Source:(.*)$")
BACKTICK_RE = re.compile(r"`([^`\n]+)`")


# --------------------------------------------------------------------------- #
# shared helpers
# --------------------------------------------------------------------------- #
def _tracked_files() -> list[str]:
    proc = subprocess.run(
        ["git", "ls-files", "-z"], cwd=str(REPO_ROOT), capture_output=True, text=True
    )
    assert proc.returncode == 0, "git ls-files failed: %s" % proc.stderr
    return [item for item in proc.stdout.split("\0") if item]


def _inside(root: Path, path: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def _formal_docs(root: Path) -> list[str]:
    """A-03 formal set: six docs directories (recursive) + four root reserved entries."""
    tracked = set(_tracked_files()) if root.resolve() == REPO_ROOT.resolve() else None
    found: list[str] = []
    for directory in FORMAL_DIRS:
        base = root / directory
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            rel = path.relative_to(root).as_posix()
            if tracked is not None and rel not in tracked:
                continue
            found.append(rel)
    for name in ROOT_ENTRIES:
        path = root / name
        if path.is_file() and (tracked is None or name in tracked):
            found.append(name)
    return sorted(set(found))


def _index_nodes(root: Path) -> list[Path]:
    """C-13 source set: root README.md plus every index.md file."""
    nodes: list[Path] = []
    readme = root / "README.md"
    if readme.is_file():
        nodes.append(readme)
    if root.resolve() == REPO_ROOT.resolve():
        for rel in _tracked_files():
            if Path(rel).name == "index.md":
                nodes.append(root / rel)
    else:
        nodes.extend(sorted(root.rglob("index.md")))
    return sorted({path.resolve() for path in nodes})


def _iter_unfenced(text: str):
    """Yield ``(line_number, raw_line, in_fence)`` with per-text fence tracking."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        marker = stripped[:3]
        if marker in ("```", "~~~"):
            if fence is None:
                fence = marker
                yield number, line, True
                continue
            if marker == fence:
                fence = None
                yield number, line, True
                continue
        yield number, line, fence is not None


def _section(text: str, heading_prefix: str) -> str | None:
    lines = text.splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith(heading_prefix)]
    if len(starts) != 1:
        return None
    start = starts[0]
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].startswith("## "):
            end = j
            break
    return "\n".join(lines[start:end])


def _orphan_set(root: Path) -> list[str]:
    """C-13: reachability = transitive closure over index-node file-level links."""
    docs_utils = load_engine_module(DOCS_UTILS)
    reach = set(_index_nodes(root))
    queue = list(reach)
    seen_nodes = set(queue)
    while queue:
        node = queue.pop()
        try:
            text = node.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        text = re.sub(r"`[^`\n]*`", "", text)
        for target in docs_utils.LINK_RE.findall(text):
            target = target.split("#", 1)[0]
            if not target or "://" in target or target.startswith(("mailto:", "/", "#")):
                continue
            try:
                resolved = (node.parent / target).resolve()
            except OSError:
                continue
            if not resolved.is_file() or not _inside(root, resolved):
                continue
            if resolved in reach:
                continue
            reach.add(resolved)
            is_source_node = resolved.name == "index.md" or resolved == (
                root / "README.md"
            ).resolve()
            if is_source_node and resolved not in seen_nodes:
                seen_nodes.add(resolved)
                queue.append(resolved)
    return sorted(rel for rel in _formal_docs(root) if (root / rel).resolve() not in reach)


def _baseline_entries(section: str) -> set[str]:
    assert BASELINE.is_file(), "frozen baseline missing: %s" % BASELINE
    entries: set[str] = set()
    current = None
    for line in BASELINE.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^\[(.+)\]$", line.strip())
        if match:
            current = match.group(1)
            continue
        stripped = line.strip()
        if current == section and stripped and not stripped.startswith("#"):
            entries.add(stripped)
    return entries


def _path_shaped(token: str) -> bool:
    token = token.split("#", 1)[0]
    if not token or " " in token:
        return False
    if "/" in token:
        return True
    return bool(re.search(r"\.[A-Za-z0-9]{1,8}$", token))


def _source_issues(text: str, root: Path) -> list[str]:
    """C-05.1 closed grammar, line-level; fenced same-shape lines never participate."""
    issues: list[str] = []
    for number, raw, in_fence in _iter_unfenced(text):
        if in_fence or not SOURCE_MARKER_RE.match(raw):
            continue
        prefix = raw.split("Source:", 1)[0]
        if prefix not in ("", "> ", ">"):
            issues.append("line %d: unsupported prefix before Source:" % number)
            continue
        rest = raw.split("Source:", 1)[1]
        if not rest.startswith(" "):
            issues.append("line %d: Source: must be followed by exactly one space" % number)
            continue
        rest = rest[1:]
        if rest.startswith(" "):
            issues.append("line %d: Source: must be followed by exactly one space" % number)
            continue
        if not rest.startswith("`"):
            issues.append("line %d: Source: must be followed by a backticked path token" % number)
            continue
        tokens = BACKTICK_RE.findall(rest)
        if not tokens:
            issues.append("line %d: Source: carries no backticked token" % number)
            continue
        first = tokens[0]
        if not _path_shaped(first):
            issues.append("line %d: first token is not a repo-root relative path: %r" % (number, first))
            continue
        path_tokens = [token for token in tokens if _path_shaped(token)]
        if len(path_tokens) != 1:
            issues.append(
                "line %d: expected exactly one path-shaped token, found %d"
                % (number, len(path_tokens))
            )
            continue
        rel = first.split("#", 1)[0]
        if rel.startswith("/") or ".." in Path(rel).parts:
            issues.append("line %d: path is not repo-root relative: %r" % (number, rel))
            continue
        target = root / rel
        if not target.is_file():
            issues.append("line %d: path does not resolve to a file: %r" % (number, rel))
    return issues


def _near_copy_findings(subject: Path, owner: Path, root: Path) -> list[tuple[int, str]]:
    """Owner-text near copies without an adjacent Source line naming that owner."""
    checker = load_engine_module(CHECKER)
    owner_lines = []
    for _, raw, in_fence in checker.iter_lines(owner):
        if in_fence:
            continue
        norm = checker.normalise(raw)
        if checker.excluded_line(norm, raw):
            continue
        if len(norm) >= checker.DUPLICATE_FUZZY_MIN:
            owner_lines.append(norm)
    subject_lines = list(checker.iter_lines(subject))
    findings: list[tuple[int, str]] = []
    owner_rel = owner.relative_to(root)
    for index, (number, raw, in_fence) in enumerate(subject_lines):
        if in_fence:
            continue
        norm = checker.normalise(raw)
        if checker.excluded_line(norm, raw):
            continue
        if len(norm) < checker.DUPLICATE_FUZZY_MIN:
            continue
        ratios = [
            checker.fuzzy_ratio({"norm": norm}, {"norm": candidate})
            for candidate in owner_lines
            if len(candidate) >= checker.DUPLICATE_FUZZY_MIN
        ]
        if not ratios or max(ratios) < checker.DUPLICATE_FUZZY_RATIO:
            continue
        if not _adjacent_source_names(subject_lines, index, owner_rel.as_posix()):
            findings.append((number, raw))
    return findings


def _adjacent_source_names(lines, index: int, owner_rel: str) -> bool:
    for neighbour in (index - 1, index + 1):
        if neighbour < 0 or neighbour >= len(lines):
            continue
        _, raw, in_fence = lines[neighbour]
        if in_fence:
            continue
        match = SOURCE_MARKER_RE.match(raw)
        if not match:
            continue
        tokens = BACKTICK_RE.findall(match.group(1))
        if tokens and tokens[0].split("#", 1)[0] == owner_rel:
            return True
    return False


def _write(root: Path, rel: str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _validate_json(root: Path) -> dict:
    result = run_engine_in_process(DOCS_UTILS, ["--action", "validate", "--root", str(root)])
    assert result.stdout.strip(), "validate emitted no JSON (rc=%s): %s" % (
        result.returncode, result.stderr)
    payload = json.loads(result.stdout)
    expected_rc = 1 if payload.get("violations") else 0
    assert result.returncode == expected_rc, (
        "validate exit contract drifted: rc=%s with %d violations"
        % (result.returncode, len(payload.get("violations") or []))
    )
    return payload


def _reader_payload(*paths: Path) -> tuple[int, dict]:
    args = ["--action", "verify", "--format", "json", "--faces", "reader"]
    for path in paths:
        args.extend(["--path", str(path)])
    result = run_engine_in_process(CHECKER, args)
    payload = json.loads(result.stdout) if result.stdout.strip() else {}
    return result.returncode, payload


# --------------------------------------------------------------------------- #
# Face 1 — links resolve; the broken-link judgment stays the engine's
# --------------------------------------------------------------------------- #
def test_face1_link(tmp_path: Path):
    fixture = tmp_path / "link-fixture"
    _write(fixture, "docs/ok.md", "# Ok\n\n[good](target.md)\n")
    _write(fixture, "docs/target.md", "# Target\n")
    violations = _validate_json(fixture)["violations"]
    assert not [v for v in violations if v["kind"] == "broken-link"], (
        "a resolvable relative link must not be reported as broken"
    )

    _write(fixture, "docs/broken.md", "# Broken\n\n[gone](missing.md)\n")
    violations = _validate_json(fixture)["violations"]
    broken = [v for v in violations if v["kind"] == "broken-link"]
    assert broken and broken[-1]["path"] == "docs/broken.md", (
        "the broken-link counterexample must be judged red by the existing engine"
    )

    assert OWNER_DOC.is_file(), "changed-set document missing: %s" % OWNER_DOC
    violations = _validate_json(REPO_ROOT)["violations"]
    changed_doc_broken = [
        v
        for v in violations
        if v["kind"] == "broken-link"
        and v["path"] == OWNER_DOC.relative_to(REPO_ROOT).as_posix()
    ]
    assert changed_doc_broken == [], (
        "the changed-set document's relative links must all resolve: %r"
        % changed_doc_broken
    )


# --------------------------------------------------------------------------- #
# Face 2 — orphan predicate (transitive closure) and the frozen-baseline delta
# --------------------------------------------------------------------------- #
def test_face2_orphan(tmp_path: Path):
    fixture = tmp_path / "orphan-fixture"
    _write(fixture, "README.md", "# Root\n\n[docs](docs/concepts/index.md)\n")
    _write(fixture, "docs/concepts/index.md", "# Concepts\n\n[a](a.md)\n\n[b](b.md)\n")
    _write(fixture, "docs/concepts/a.md", "# A\n\n[b](b.md)\n")
    _write(fixture, "docs/concepts/b.md", "# B\n\n[a](a.md)\n")
    _write(fixture, "docs/concepts/lonely.md", "# Lonely\n")
    _write(fixture, "docs/concepts/cycle-one.md", "# One\n\n[two](cycle-two.md)\n")
    _write(fixture, "docs/concepts/cycle-two.md", "# Two\n\n[one](cycle-one.md)\n")
    orphans = set(_orphan_set(fixture))
    assert {
        "docs/concepts/lonely.md",
        "docs/concepts/cycle-one.md",
        "docs/concepts/cycle-two.md",
    } <= orphans, "orphans (including an A<->B cycle with no index start) must be judged"
    assert "docs/concepts/a.md" not in orphans and "docs/concepts/b.md" not in orphans

    baseline = _baseline_entries("orphans")
    assert baseline, "the frozen orphan baseline is empty — baseline honesty is broken"
    current = set(_orphan_set(REPO_ROOT))
    assert current - baseline == set(), (
        "the changed set must add no orphan over the frozen baseline: %r"
        % sorted(current - baseline)
    )


# --------------------------------------------------------------------------- #
# Face 3 — Readers/Purpose declaration via the existing reader face
# --------------------------------------------------------------------------- #
def test_face3_declaration(tmp_path: Path):
    undeclared = _write(tmp_path, "no-declaration.md", "# No declaration\n\nBody.\n")
    code, payload = _reader_payload(undeclared)
    rules = [f.get("rule") for f in payload.get("findings", [])]
    assert code == 1 and "reader-declaration-missing" in rules, (
        "an undeclared document must be judged reader-declaration-missing"
    )

    assert OWNER_DOC.is_file(), "changed-set document missing: %s" % OWNER_DOC
    code, payload = _reader_payload(OWNER_DOC)
    assert code == 0, (
        "the changed-set document must pass the reader face with zero findings: %r"
        % payload.get("findings")
    )


# --------------------------------------------------------------------------- #
# Face 4 — Source pointer grammar and the changed-set document's pointer lines
# --------------------------------------------------------------------------- #
OWNER_FIXTURE_LINE = (
    "The single authoritative definition point is the code that records this fact, "
    "never the prose that restates it."
)


def test_face4_source_pointer(tmp_path: Path):
    root = tmp_path / "pointer-fixture"
    _write(root, "shared/owner.md", "# Owner\n\n%s\n" % OWNER_FIXTURE_LINE)
    _write(root, "docs/a.md", "# A\n")
    _write(root, "docs/b.md", "# B\n")

    # Missing pointer: an owner near copy with no adjacent Source line is red.
    missing = _write(root, "docs/missing.md", "# Missing\n\n%s\n" % OWNER_FIXTURE_LINE)
    assert _near_copy_findings(missing, root / "shared/owner.md", root), (
        "an owner near copy without a Source line must be judged red"
    )

    # Adjacent Source line naming the owner turns the same copy green.
    pointed = _write(
        root,
        "docs/pointed.md",
        "# Pointed\n\nSource: `shared/owner.md`\n%s\n" % OWNER_FIXTURE_LINE,
    )
    assert _near_copy_findings(pointed, root / "shared/owner.md", root) == []

    # A pure pattern paragraph is allowed without any pointer.
    pattern = _write(
        root,
        "docs/pattern.md",
        "# Pattern\n\nPrefer the stable pointer over a drifting copy when a fact has one owner.\n",
    )
    assert _near_copy_findings(pattern, root / "shared/owner.md", root) == []

    # Grammar: two path-shaped tokens, a directory target and an unresolvable path are red.
    two_tokens = _write(
        root, "docs/two.md", "# Two\n\nSource: `docs/a.md` and also `docs/b.md`\n"
    )
    assert _source_issues(two_tokens.read_text(encoding="utf-8"), root), (
        "two path-shaped tokens on one Source line must be judged red"
    )
    directory = _write(root, "docs/dir.md", "# Dir\n\nSource: `docs/`\n")
    assert _source_issues(directory.read_text(encoding="utf-8"), root), (
        "a directory target must be judged red"
    )
    unresolved = _write(root, "docs/gone.md", "# Gone\n\nSource: `docs/not-there.md`\n")
    assert _source_issues(unresolved.read_text(encoding="utf-8"), root), (
        "an unresolvable path must be judged red"
    )

    # A fenced same-shape line never participates; the unfenced Source line still does.
    fenced = _write(
        root,
        "docs/fenced.md",
        "# Fenced\n\n```text\nSource: `docs/missing.md`\n```\n\nSource: `docs/a.md`\n",
    )
    assert _source_issues(fenced.read_text(encoding="utf-8"), root) == []

    positive = _write(
        root, "docs/positive.md", "# Positive\n\nSource: `docs/a.md#stable-heading`\n"
    )
    assert _source_issues(positive.read_text(encoding="utf-8"), root) == []

    # The changed-set document: anchor on its R1 section, then judge fence-outside lines.
    assert OWNER_DOC.is_file(), "changed-set document missing: %s" % OWNER_DOC
    text = OWNER_DOC.read_text(encoding="utf-8")
    section = _section(text, R1_HEADING)
    assert section is not None, (
        "the R1 section anchor is missing — a vacuous Source-line scan is not a pass"
    )
    assert _source_issues(section, REPO_ROOT) == [], (
        "every fence-outside Source line in the changed-set document must satisfy C-05.1"
    )


# --------------------------------------------------------------------------- #
# Face 5 — owner page structural landmarks
# --------------------------------------------------------------------------- #
def test_owner_landmarks_r1():
    assert OWNER_DOC.is_file(), "owner page missing: %s" % OWNER_DOC
    section = _section(OWNER_DOC.read_text(encoding="utf-8"), R1_HEADING)
    assert section is not None, "the R1 section heading `## R1 …` is missing"
    lines = section.splitlines()
    owner_questions = [line for line in lines if line.startswith(OWNER_QUESTION_LINE)]
    drift_questions = [line for line in lines if line.startswith(DRIFT_QUESTION_LINE)]
    assert len(owner_questions) == 1, "expected exactly one Owner question line"
    assert len(drift_questions) == 1, "expected exactly one Drift question line"
    assert NO_OWNER_SENTENCE in section, (
        "the no-owner sentence must be present verbatim in the R1 section"
    )
    boundary = [
        line
        for line in lines
        if any(line.startswith(prefix) for prefix in BOUNDARY_PREFIXES)
    ]
    assert len(boundary) == 4, (
        "the closed boundary set must hold exactly four entries (B1…B4), found %d"
        % len(boundary)
    )


def test_owner_landmarks_r2():
    assert OWNER_DOC.is_file(), "owner page missing: %s" % OWNER_DOC
    section = _section(OWNER_DOC.read_text(encoding="utf-8"), R2_HEADING)
    assert section is not None, "the R2 section heading `## R2 …` is missing"
    assert R2_DECISION_SENTENCE in section, "the single-index decision sentence is missing"
    assert R2_ROLE_SENTENCE in section, (
        "the Documentation Map non-second-index role sentence is missing"
    )


def test_r1_subject_set_excludes_owner_documents_and_records():
    assert R1_SUBJECT_DOCS, "the R1 subject set must not be empty"
    for subject in R1_SUBJECT_DOCS:
        rel = subject.resolve().relative_to(REPO_ROOT).as_posix()
        assert rel.startswith("docs/"), (
            "the R1 subject set must stay inside the docs/ document space: %r" % rel
        )
        for prefix in OWNER_DOCUMENT_ROOTS:
            assert not rel.startswith(prefix), (
                "owner documents / dated records / test pins are exempt (B1…B3): %r" % rel
            )
        assert "test-evidence/" not in rel and "/notes/" not in rel
