"""Contract guard: pointer wiring, carrier coverage, mirrors and distribution (Feature 137).

Covers `contracts/declaration-and-wiring.contract.md` C-45…C-47, C-51:
the 16 wired source files (3 shared workflows, 3 command templates, 10
skill SKILL.md files) with exact anchor placement and pointer-only sentences,
per-tool command copies, framework-map three registration rows updated to the
preferred term and `file://<filepath>@<hash>` description, the glossary existing
single proposed entry updated in place, dual-identity mirrors and generator
checks, agent-template exclusion read-only, existing owner immutability /
carrier compatibility with no retro rewrite, and writing discipline / client
neutrality / no new instructions section.
"""
from __future__ import annotations

import hashlib
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/path-time-positioning-definitions.md"
FACT_REL = "shared/declarations/facts/path-time-positioning.yaml"
ENGINE_REL = "scripts/python/path-time-positioning.py"
OWNER_FILENAME = "path-time-positioning-definitions.md"
FEATURE_BASE = "a7fce6aaf444f694ac2db22a59942d4a67d8eb2b"

WORKFLOW_ANCHORS = {
    "shared/workflow/evidence-step.md": "## Notes for embedders",
    "shared/workflow/feature-integration.md": "## Feature Continuous Evolution",
    "shared/workflow/acceptance-hardening.md": "## Review Composition",
}
WORKFLOW_MIRRORS = {
    rel: ".specify/" + rel for rel in WORKFLOW_ANCHORS
}
COMMAND_TEMPLATES = (
    "templates/commands/implement.md",
    "templates/commands/review.md",
    "templates/commands/seal.md",
)
PER_TOOL_COPIES = (
    ".qoder/commands/speckit.{stem}.md",
)
PER_TOOL_STEMS = ("implement", "review", "seal")

SKILL_ANCHORS = {
    "skills/internal/review-feature-quality/SKILL.md": "## Boundaries",
    "skills/internal/review-sdd-process/SKILL.md": "## Boundaries",
    "skills/internal/code-review/SKILL.md": "## Strict Requirements",
    "skills/internal/implement-feature/SKILL.md": "## Boundaries",
    "skills/internal/seal-artifact/SKILL.md": "## Behavior Rules",
    "skills/internal/collect-evidence/SKILL.md": "### 4. 边界申明",
    "skills/internal/manage-features/SKILL.md": "## Boundaries",
    "skills/internal/manage-history/SKILL.md": "## Boundaries",
    "skills/internal/memory-record/SKILL.md": "## Path Conventions",
    "skills/external/sdd-loop-driver/SKILL.md": "## Boundary",
}
SKILL_MIRRORS = {
    rel: (".specify/skills/" + rel[len("skills/external/"):]
          if rel.startswith("skills/external/")
          else ".specify/" + rel)
    for rel in SKILL_ANCHORS
}

WIRING_FILES = tuple(WORKFLOW_ANCHORS) + COMMAND_TEMPLATES + tuple(SKILL_ANCHORS)

# Sha-256 of each file's H2 heading lines at the feature base: no new H2 sections.
H2_DIGESTS = {
    "shared/workflow/evidence-step.md": "dd90d81a74fd605a77e6c7d8c2abcfaa31ab66ab260d080be70451f609fc7ef1",
    "shared/workflow/feature-integration.md": "9344af9d676972a076909f835b20fc4685b8b9e83ec4c065bf711dd5aaa7a89b",
    "shared/workflow/acceptance-hardening.md": "90abe65a897070ca8805bd0677bee542a7053cab4c567b41e340d69d79c08ce0",
    "templates/commands/implement.md": "10cd2152614834c1d308d3b90eb6e6c922f26e8e4a287aaaf5607a0070bfdc1e",
    "templates/commands/review.md": "4860f38c0222271bc24a6870fd92d9ab1d03b58cb05486b1ec265f8a97d52fc8",
    "templates/commands/seal.md": "77d6e3a8e3dc41d2e93a18577326989852344176cece452872dd84942aed1e25",
    "skills/internal/review-feature-quality/SKILL.md": "3b316db7f21c3f3212e62101fd0941af5981cff504297eaa6288ef642706a86a",
    "skills/internal/review-sdd-process/SKILL.md": "9944b39e080350d5a492d29c703889a960974823f8e12d429a433c170af7bfdc",
    "skills/internal/code-review/SKILL.md": "9b7d02d149f68a7a8cdef3d833e10331e41b10dc475d9e9cc7ee03d1efb4a2f3",
    "skills/internal/implement-feature/SKILL.md": "b65e080de905141ec3a43ac2924a6a2d902c38fc20c031d20efa9b4a4608e861",
    "skills/internal/seal-artifact/SKILL.md": "083e591ed11be262c9ad5afd6f0842746ef2c73e5aa04f3eb3c18957df4c391a",
    "skills/internal/collect-evidence/SKILL.md": "eaa4a5f3ee626ab91b6476b889c7d4df8f5c4f9f6a1fd43438b2e197a4a3d39d",
    "skills/internal/manage-features/SKILL.md": "e4aab0acf6769b14d942e624546dbc1b1c0ccf507ae366662d4ac4f088634d3d",
    "skills/internal/manage-history/SKILL.md": "079e72807fb188ee76b9f60c2e6469005e9b1d5989ac29d742b664f84edca7c7",
    "skills/internal/memory-record/SKILL.md": "7e072b04b7a514310b1320ad83923d786285ac6f4f26f9e722f70bc0f2d75420",
    "skills/external/sdd-loop-driver/SKILL.md": "6d3fb058c5856eafa6d6410faafe2d350b046623853be9b867325f3b8e0797ca",
}

MIRROR_PAIRS = (
    (OWNER_REL, ".specify/shared/definitions/path-time-positioning-definitions.md"),
    (FACT_REL, ".specify/shared/declarations/facts/path-time-positioning.yaml"),
    ("shared/declarations/contract.yaml", ".specify/shared/declarations/contract.yaml"),
    ("shared/definitions/framework-map.md", ".specify/shared/definitions/framework-map.md"),
    (ENGINE_REL, ".specify/scripts/python/path-time-positioning.py"),
) + tuple(WORKFLOW_MIRRORS.items()) + tuple(SKILL_MIRRORS.items())

AGENTS_DIGEST = "5a5af35bf342977c9818e71881765ba85109c6cec6e3b0c1f25cc60052bf74cd"

# 2026-12-23 (declared cross-feature merge integration): declared, dated cross-feature additions to shared
# surfaces that this 135 snapshot guard pinned at FEATURE_BASE. Each entry names the exact path and
# the exact line prefix (or literal token set) declared by the merging feature's EAS; all other
# files and all other added lines remain under the strict 135 assertions unchanged.
DECLARED_SKILL_ADDED_PREFIXES = {
    "skills/internal/implement-feature/SKILL.md": (
        "Targeted invocation follows the convention owned by",
    ),
    "skills/external/sdd-loop-driver/SKILL.md": (
        "17. **上下文预算与阈值前交接（运行期指针）**：",
        "- **并行准入与纯证据/文档小包合并（方向 3 指针）**：",
    ),
}

# Declared agent template paths legitimately extended by the merging feature (test invocation
# projection); every other file under agents/ must remain byte-identical to FEATURE_BASE, and ALL
# files (including these) must still satisfy `OWNER_FILENAME not in text` (C-54 core invariant).
DECLARED_AGENT_TEMPLATE_UPDATES = frozenset({
    "agents/sdd-implement-coordinator.agent.md",
    "agents/sdd-implement-executor.agent.md",
})

IMMUTABLE_OWNERS = {
    "shared/definitions/pinning-definitions.md": "81aa1b216359f862dd3e79ce4d68627b528ed46bb15a1b0eb2733e3ece8c00ac",
    "shared/definitions/skill-reference-definitions.md": "379a9a82f2601e1ec77a1b8274ca5f50055d3491cb9f93149d0ecae77a2867cb",
    "shared/definitions/anchor-definitions.md": "b83f4ed48689a3ee739ffb3ad7fb081387905a2b7ded5626b29cd4ab224488fc",
    "shared/definitions/goal-definitions.md": "4a5e245522b267894fdb28d1bb4c1735ac7dcade37376cd98cb581f8a462253f",
    "shared/declarations/facts/journal-format.yaml": "2364369b697921774aec1f66ab543a67daffe581cc70c3995916c85f0a570bcd",
    "docs/concepts/documentation-model.md": "3cd061b42def3a3ea0bb6d320721006b8ac0ccb0ad6fdc59d86f3a2304829c02",
    "shared/guidelines/checklist-methodology.md": "a078dced561cc7a4600176a64d27abe1ac1dad6ec942afd2fa7e7176fe51c6dd",
}
INSTRUCTIONS_HASHES = {
    ".specify/instructions.md": "caf06cb724b3d9849868167c6e48c997d917f493bc8be2cddf71b41248097ce8",
    # 2026-12-24 138 closure-repair: template made project-neutral (removed specify_cli source path); re-measured
    "templates/instructions-template.md": "10be4e78aa3b189cfc49dcf89f957ddab65833273044242b7e534743db2dd15f",
}

CARRIER_FAMILIES = {
    "review.md": (
        "templates/commands/review.md",
        "skills/internal/review-feature-quality/SKILL.md",
        "skills/internal/review-sdd-process/SKILL.md",
        "skills/internal/code-review/SKILL.md",
        "shared/workflow/acceptance-hardening.md",
    ),
    "verification.md": (
        "templates/commands/implement.md",
        "skills/internal/implement-feature/SKILL.md",
        "shared/workflow/acceptance-hardening.md",
    ),
    "evidence": (
        "shared/workflow/evidence-step.md",
        "skills/internal/collect-evidence/SKILL.md",
    ),
    "state-spine/checkpoint": (
        "skills/external/sdd-loop-driver/SKILL.md",
    ),
    "seal receipt": (
        "templates/commands/seal.md",
        "skills/internal/seal-artifact/SKILL.md",
    ),
    "feature registry/detail dated records": (
        "shared/workflow/feature-integration.md",
        "skills/internal/manage-features/SKILL.md",
    ),
    "history/session/knowledge records": (
        "skills/internal/manage-history/SKILL.md",
        "skills/internal/memory-record/SKILL.md",
    ),
}

BANNED_PATTERNS = (
    re.compile(r"\b(?:req|requirement)\s+\d{3}\b", re.IGNORECASE),
    re.compile(r"\bFeature\s+\d{3}\b"),
    re.compile(r"\.specify/specs/\d{3}-"),
    re.compile(r"\.specify/features/\d{3}"),
)
RETIRED_LITERAL = re.compile(r"\.specify/" + r"memory(?![A-Za-z0-9_-])")
CLOSED_MARKERS = (
    "invalid-locator", "unsafe-path", "revision-unresolvable", "path-absent",
    "not-a-file", "object-missing", "not-a-git-repo", "unreadable", "`resolved`",
    "file://", "@", "scheme_prefix", "filepath_hash_separator",
    "空间组件", "时间组件", "缺一不可",
)
CANONICAL_TERM = "文件时空坐标(File Space-Time Coordinate)"
SECOND_GRAMMAR = re.compile(r"\b(?:ptp|ptime|path_time_positioning):")

_BASELINE_CACHE = {}


def _require_new_deliverables() -> None:
    for rel in (OWNER_REL, FACT_REL, ENGINE_REL):
        assert (ROOT / rel).is_file(), f"missing subject: {rel}"


def _blocking_re():
    path = ROOT / "scripts" / "python" / "scan-confirmation-gates.py"
    assert path.is_file(), "missing subject: scripts/python/scan-confirmation-gates.py"
    spec = importlib.util.spec_from_file_location("scan_confirmation_gates_135", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.BLOCKING_RE


def _read(rel: str) -> str:
    path = ROOT / rel
    assert path.is_file(), f"missing subject: {rel}"
    return path.read_text(encoding="utf-8")


def _baseline_text(rel: str) -> str:
    if rel not in _BASELINE_CACHE:
        proc = subprocess.run(
            ["git", "-C", str(ROOT), "show", f"{FEATURE_BASE}:{rel}"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        assert proc.returncode == 0, (
            f"unable to read feature-base content for {rel}: "
            f"{proc.stderr.decode('utf-8', 'replace')[:200]}")
        _BASELINE_CACHE[rel] = proc.stdout.decode("utf-8")
    return _BASELINE_CACHE[rel]


def _pointer_hits(text: str):
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        if OWNER_FILENAME in line:
            hits.append((number, line))
    return hits


def _section_range(lines, heading: str):
    for index, line in enumerate(lines):
        if line.strip() == heading:
            level = len(heading) - len(heading.lstrip("#"))
            end = index + 1
            while end < len(lines):
                match = re.match(r"^(#{1,6})\s", lines[end])
                if match and len(match.group(1)) <= level:
                    break
                end += 1
            return index, end
    raise AssertionError(f"missing anchor heading: {heading!r}")


def _check_neutral_line(line: str, label: str) -> None:
    hits = [m.group(0) for pattern in BANNED_PATTERNS for m in pattern.finditer(line)]
    assert not hits, f"{label}: client-neutrality violation {hits}: {line.strip()!r}"
    assert not RETIRED_LITERAL.search(line), f"{label}: retired " + ".specify/" + "memory literal"
    match = _blocking_re().search(line)
    assert not match, f"{label}: confirmation-gate BLOCKING_RE hit {match.group(0)!r}"


def _assert_pointer_only(line: str, rel: str) -> None:
    for token in CLOSED_MARKERS:
        assert token not in line, (
            f"{rel}: pointer sentence restates closed-set content {token!r}: {line.strip()!r}")
    assert not SECOND_GRAMMAR.search(line), (
        f"{rel}: pointer sentence invents a second pointer grammar: {line.strip()!r}")
    _check_neutral_line(line, rel)


def _check_h2_unchanged(rel: str, text: str) -> None:
    h2 = [line.rstrip("\n") for line in text.splitlines(True) if line.startswith("## ")]
    digest = hashlib.sha256(("\n".join(h2) + "\n").encode("utf-8")).hexdigest()
    assert digest == H2_DIGESTS[rel], (
        f"{rel}: H2 heading set changed (no new ## section allowed); headings={h2}")


def _assert_only_pointer_added(rel: str, text: str, allowed_extra_tokens=(OWNER_FILENAME,)):
    base_lines = _baseline_text(rel).splitlines()
    current_lines = text.splitlines()
    declared_prefixes = DECLARED_SKILL_ADDED_PREFIXES.get(rel, ())
    cursor = 0
    extras = []
    for line in base_lines:
        found = None
        for index in range(cursor, len(current_lines)):
            if current_lines[index] == line:
                found = index
                break
        if found is None:
            raise AssertionError(f"{rel}: existing line missing or modified: {line!r}")
        extras.extend(current_lines[cursor:found])
        cursor = found + 1
    extras.extend(current_lines[cursor:])
    for extra in extras:
        if not extra.strip():
            continue
        if any(token in extra for token in allowed_extra_tokens):
            continue
        assert any(extra.startswith(prefix) for prefix in declared_prefixes), (
            f"{rel}: unexpected edit outside the pointer sentence: {extra!r}")
    assert any(any(token in extra for token in allowed_extra_tokens) for extra in extras), (
        f"{rel}: pointer sentence not found")



def _check_carrier_pointer(rel: str, heading: str, mirror_rel: str = None) -> int:
    text = _read(rel)
    hits = _pointer_hits(text)
    assert len(hits) == 1, (
        f"{rel}: expected exactly one pointer sentence naming {OWNER_FILENAME}, got {len(hits)}")
    number, line = hits[0]
    lines = text.splitlines()
    start, end = _section_range(lines, heading)
    assert start < number - 1 < end, (
        f"{rel}: pointer sentence at line {number} is outside section {heading!r} "
        f"(lines {start + 1}..{end})")
    _assert_pointer_only(line, rel)
    _check_h2_unchanged(rel, text)
    _assert_only_pointer_added(rel, text)
    if mirror_rel is not None:
        mirror = ROOT / mirror_rel
        assert mirror.is_file(), f"missing mirror subject: {mirror_rel}"
        assert mirror.read_bytes() == (ROOT / rel).read_bytes(), (
            f"{mirror_rel} must be byte-identical to {rel}")
    return number


def _check_glossary_entry() -> None:
    glossary = _read(".specify/glossary.md")
    rows = [line for line in glossary.splitlines() if line.strip().startswith("|")]
    canonical_rows = [line for line in rows if CANONICAL_TERM in line.split("|")[1]]
    assert len(canonical_rows) == 1, (
        "glossary must carry exactly one proposed entry whose term cell is the "
        f"preferred canonical term {CANONICAL_TERM!r}: {canonical_rows}")
    row = canonical_rows[0]
    for alias in ("文件的时空坐标", "时空坐标", "coordinate",
                  "file spacetime coordinate", "spacetime coordinate", "file coordinate"):
        assert alias.lower() in row.lower(), f"glossary entry misses alias {alias!r}: {row}"
    assert OWNER_REL in row or "path-time-positioning-definitions.md" in row, (
        "glossary entry must point at the unique owner page")
    cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
    assert "auto" in cells, f"glossary entry must keep origin=auto: {row}"
    assert "proposed" in cells, f"glossary entry must keep status=proposed: {row}"
    old_terms = [line for line in rows if "Path-Time Positioning" in line.split("|")[1]]
    assert not old_terms, (
        f"glossary must not keep a second conflicting Path-Time Positioning entry: {old_terms}")

# --------------------------------------------------------------------------- #
# C-51 — shared-workflow pointer wiring
# --------------------------------------------------------------------------- #

def test_shared_workflow_pointer_wiring_anchors():
    _require_new_deliverables()
    for rel, heading in WORKFLOW_ANCHORS.items():
        _check_carrier_pointer(rel, heading, WORKFLOW_MIRRORS[rel])
    hardening = _read("shared/workflow/acceptance-hardening.md")
    lines = hardening.splitlines()
    start, end = _section_range(lines, "## Review Composition")
    nxt = end
    assert nxt < len(lines) and lines[nxt].strip() == "## Success Criteria Acceptance Coverage", (
        "Review Composition must still be followed by Success Criteria Acceptance Coverage")
    pointer_index = _pointer_hits(hardening)[0][0] - 1
    assert start < pointer_index < nxt


# --------------------------------------------------------------------------- #
# C-52 — command-template pointer wiring and per-tool copies
# --------------------------------------------------------------------------- #

def test_command_template_pointer_wiring_and_per_tool_copies():
    _require_new_deliverables()

    implement_text = _read("templates/commands/implement.md")
    implement_hits = _pointer_hits(implement_text)
    assert len(implement_hits) == 1
    implement_lines = implement_text.splitlines()
    pointer_idx = implement_hits[0][0] - 1
    start, end = _section_range(implement_lines, "## Skill Delegation")
    assert start < pointer_idx < end
    bullet = implement_lines[pointer_idx]
    assert bullet.strip().startswith("- **Path-Time Positioning (consumer side)**:"), (
        f"implement.md must add the consumer pointer bullet: {bullet!r}")
    _assert_pointer_only(bullet, "templates/commands/implement.md")
    pinning_idx = next(
        (i for i, line in enumerate(implement_lines) if "- **Pinning (consumer side)**:" in line), None)
    assert pinning_idx is not None, "implement.md lost the Pinning consumer bullet"
    nxt_nonblank = next(
        i for i in range(pinning_idx + 1, len(implement_lines))
        if implement_lines[i].strip())
    assert nxt_nonblank == pointer_idx, (
        "the Path-Time Positioning bullet must immediately follow the Pinning bullet")
    outputs_idx = next(
        (i for i, line in enumerate(implement_lines) if line.strip().startswith("- **Outputs**:")), None)
    assert outputs_idx is not None, "implement.md lost the Outputs bullet"
    first_after_outputs = next(
        implement_lines[i] for i in range(outputs_idx + 1, len(implement_lines))
        if implement_lines[i].strip())
    assert "- **Pinning (consumer side)**:" in first_after_outputs, (
        "the first non-blank line after `- **Outputs**:` must remain the Pinning bullet")
    _check_h2_unchanged("templates/commands/implement.md", implement_text)
    _assert_only_pointer_added("templates/commands/implement.md", implement_text)

    review_text = _read("templates/commands/review.md")
    review_hits = _pointer_hits(review_text)
    assert len(review_hits) == 1
    review_lines = review_text.splitlines()
    review_idx = review_hits[0][0] - 1
    start, end = _section_range(review_lines, "## Delegation")
    assert start < review_idx < end
    _assert_pointer_only(review_lines[review_idx], "templates/commands/review.md")
    desc_idx = next(
        (i for i, line in enumerate(review_lines)
         if line.startswith("All four segments are described by the same five fields")), None)
    seg1_idx = next(
        (i for i, line in enumerate(review_lines) if line.startswith("### Segment 1 ")), None)
    assert desc_idx is not None and seg1_idx is not None
    assert desc_idx < review_idx < seg1_idx, (
        "review.md pointer must sit after the four-segment description and before Segment 1")
    _check_h2_unchanged("templates/commands/review.md", review_text)
    _assert_only_pointer_added("templates/commands/review.md", review_text)

    seal_text = _read("templates/commands/seal.md")
    seal_hits = _pointer_hits(seal_text)
    assert len(seal_hits) == 1
    seal_lines = seal_text.splitlines()
    seal_idx = seal_hits[0][0] - 1
    start, end = _section_range(seal_lines, "## Delegation")
    assert start < seal_idx < end
    assert end < len(seal_lines) and seal_lines[end].strip() == "## Glossary", (
        "seal.md pointer must stay inside ## Delegation before ## Glossary")
    _assert_pointer_only(seal_lines[seal_idx], "templates/commands/seal.md")
    _check_h2_unchanged("templates/commands/seal.md", seal_text)
    _assert_only_pointer_added("templates/commands/seal.md", seal_text)

    copies = []
    for stem in PER_TOOL_STEMS:
        for template in PER_TOOL_COPIES:
            rel = template.format(stem=stem)
            copies.append(rel)
            text = _read(rel)
            hits = _pointer_hits(text)
            assert hits, f"{rel}: per-tool copy misses the pointer sentence"
            for _number, line in hits:
                _assert_pointer_only(line, rel)
    assert len(copies) == 3

    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "python" / "regen-command-copies.py"), "--check"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(ROOT))
    assert proc.returncode == 0, (
        "regen-command-copies.py --check failed:\n"
        + (proc.stdout + proc.stderr).decode("utf-8", "replace")[:500])


# --------------------------------------------------------------------------- #
# C-53 — skill pointer wiring (ten skills)
# --------------------------------------------------------------------------- #

def test_skill_pointer_wiring_ten_skills():
    _require_new_deliverables()
    assert len(SKILL_ANCHORS) == 10
    for rel, heading in SKILL_ANCHORS.items():
        _check_carrier_pointer(rel, heading, SKILL_MIRRORS[rel])

    driver = _read("skills/external/sdd-loop-driver/SKILL.md")
    lines = driver.splitlines()
    assert "## Delegation Declaration" in [line.strip() for line in lines], (
        "sdd-loop-driver must keep ## Delegation Declaration")
    assert "## Hard Requirements" in [line.strip() for line in lines]
    pointer_idx = _pointer_hits(driver)[0][0] - 1
    decl_idx = next(i for i, line in enumerate(lines) if line.strip() == "## Delegation Declaration")
    assert pointer_idx < decl_idx, (
        "the sdd-loop-driver pointer must stay in ## Boundary, not in ## Delegation Declaration")

    for rel in SKILL_ANCHORS:
        text = _read(rel)
        if "## Wrap-up" in text:
            lines = text.splitlines()
            pointer_line_idx = _pointer_hits(text)[0][0] - 1
            wrap_idx = next(i for i, line in enumerate(lines) if line.strip() == "## Wrap-up")
            assert pointer_line_idx < wrap_idx, (
                f"{rel}: pointer must not land inside the auto-generated Wrap-up block")


# --------------------------------------------------------------------------- #
# C-54 — agent templates no direct time-frozen content claims
# --------------------------------------------------------------------------- #

def test_agent_templates_no_direct_time_frozen_content_claims():
    _require_new_deliverables()
    agents_dir = ROOT / "agents"
    assert agents_dir.is_dir(), "missing subject: agents/"
    files = sorted(path for path in agents_dir.rglob("*") if path.is_file())
    assert files, "no agent templates found"
    changed_files = set()
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        raw = path.read_bytes()
        text = raw.decode("utf-8", errors="replace")
        assert OWNER_FILENAME not in text, (
            f"{rel}: agent template must not carry time-frozen content claims (C-54)")
        proc = subprocess.run(
            ["git", "-C", str(ROOT), "show", f"{FEATURE_BASE}:{rel}"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )
        assert proc.returncode == 0, f"missing baseline blob for {rel}"
        if raw != proc.stdout:
            changed_files.add(rel)
    undeclared = sorted(changed_files - DECLARED_AGENT_TEMPLATE_UPDATES)
    assert not undeclared, (
        f"undeclared agent template edits outside DECLARED_AGENT_TEMPLATE_UPDATES: {undeclared}")
    assert changed_files == set(DECLARED_AGENT_TEMPLATE_UPDATES), (
        f"declared agent template updates not all present: {sorted(changed_files)}")

    observer = _read("agents/sdd-observer.agent.md")
    assert "journal-utils.py" in observer, (
        "the observer must keep recording carrier facts through journal-utils.py")
    for host_dir in (".qoder/agents",):
        base = ROOT / host_dir
        if not base.is_dir():
            continue
        for path in base.rglob("*"):
            if path.is_file():
                text = path.read_text(encoding="utf-8", errors="replace")
                assert OWNER_FILENAME not in text, (
                    f"{path.relative_to(ROOT).as_posix()}: rendered host copy must not be edited")


# --------------------------------------------------------------------------- #
# C-55 — carrier-family coverage and pointer-only boundary
# --------------------------------------------------------------------------- #

def test_carrier_family_coverage_and_pointer_only_boundary():
    _require_new_deliverables()
    for family, files in CARRIER_FAMILIES.items():
        carriers = []
        for rel in files:
            text = _read(rel)
            if _pointer_hits(text):
                carriers.append(rel)
                for _number, line in _pointer_hits(text):
                    _assert_pointer_only(line, rel)
        assert carriers, f"carrier family {family!r} lacks any pointer wiring"
        assert len(carriers) == len(files), (
            f"carrier family {family!r} has unwired member(s): "
            f"{sorted(set(files) - set(carriers))}")

    # Live-reference surfaces stay spatial-only and are not frozen or edited.
    for rel, expected in IMMUTABLE_OWNERS.items():
        path = ROOT / rel
        assert path.is_file(), f"missing subject: {rel}"
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, (
            f"live-reference / owner surface changed: {rel}")
        assert OWNER_FILENAME not in path.read_text(encoding="utf-8"), (
            f"{rel} must not gain a time-frozen pointer")
    for rel, expected in INSTRUCTIONS_HASHES.items():
        path = ROOT / rel
        assert path.is_file(), f"missing subject: {rel}"
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, (
            f"instructions surface changed: {rel}")
        assert OWNER_FILENAME not in path.read_text(encoding="utf-8")


# --------------------------------------------------------------------------- #
# C-56 — dual identity, mirror obligations and distribution
# --------------------------------------------------------------------------- #

def test_dual_identity_mirrors_and_distribution():
    _require_new_deliverables()
    for source_rel, mirror_rel in MIRROR_PAIRS:
        source = ROOT / source_rel
        mirror = ROOT / mirror_rel
        assert source.is_file(), f"missing subject: {source_rel}"
        assert mirror.is_file(), f"missing mirror subject: {mirror_rel}"
        assert mirror.read_bytes() == source.read_bytes(), (
            f"{mirror_rel} must be byte-identical to {source_rel}")

    assert not (ROOT / ".specify" / "templates" / "commands").exists(), (
        ".specify/templates/commands/ mirror is retired")

    for script, args in (
        ("scripts/python/sync-mirrors.py", ("--check",)),
        ("scripts/python/regen-command-copies.py", ("--check",)),
    ):
        path = ROOT / script
        assert path.is_file(), f"missing subject: {script}"
        proc = subprocess.run(
            [sys.executable, str(path), *args],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=str(ROOT))
        assert proc.returncode == 0, (
            f"{script} {' '.join(args)} failed rc={proc.returncode}:\n"
            + (proc.stdout + proc.stderr).decode("utf-8", "replace")[:600])


# --------------------------------------------------------------------------- #
# C-57 — existing owners and existing carriers compatible
# --------------------------------------------------------------------------- #

def test_existing_owners_and_existing_carriers_compatible():
    _require_new_deliverables()
    for rel, expected in IMMUTABLE_OWNERS.items():
        path = ROOT / rel
        assert path.is_file(), f"missing subject: {rel}"
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, (
            f"existing owner {rel} must stay byte-identical to the feature base")

    carrier_tokens = (
        ("templates/verification-log-template.md", "baseline_commit="),
        ("templates/verification-log-template.md", "smoke_command="),
        ("shared/workflow/acceptance-hardening.md", "base..head"),
        ("skills/external/sdd-loop-driver/references/stage-prompts.md", "REVIEW_BASE"),
        ("skills/external/sdd-loop-driver/references/stage-prompts.md", "REVIEW_HEAD"),
        ("skills/external/sdd-loop-driver/references/state-awareness.md", "stage_base_commit"),
        ("scripts/python/seal-utils.py", "pinned_commit"),
        ("shared/declarations/facts/journal-format.yaml", "pointer_kinds"),
        ("skills/internal/collect-evidence/references/evidence-contract.md", "evidenceRefs"),
        ("docs/concepts/documentation-model.md", "Source Pointer Grammar"),
        ("shared/guidelines/checklist-methodology.md", "file-line"),
        ("shared/definitions/pinning-definitions.md", "path#Heading"),
    )
    for rel, token in carrier_tokens:
        text = _read(rel)
        assert token in text, f"{rel}: existing carrier format token lost: {token!r}"

    # No retro rewrite / backfill into existing specs, other features or history stores.
    specs = ROOT / ".specify" / "specs"
    leaks = []
    for path in specs.iterdir():
        if path.name.startswith(("135-", "137-")) or not path.is_dir():
            continue
        for child in path.rglob("*"):
            if child.is_file() and child.suffix in (".md", ".yaml", ".json", ".txt"):
                if OWNER_FILENAME in child.read_text(encoding="utf-8", errors="replace"):
                    leaks.append(child.relative_to(ROOT).as_posix())
    assert not leaks, f"retro rewrite of existing specs: {leaks[:10]}"
    features_dir = ROOT / ".specify" / "features"
    if features_dir.is_dir():
        for path in features_dir.iterdir():
            if path.is_file() and not path.name.startswith(("135-", "137-")):
                assert OWNER_FILENAME not in path.read_text(encoding="utf-8", errors="replace"), (
                    f"existing feature detail rewritten: {path.name}")
    for store in (".specify/history", ".specify/session", ".specify/knowledge"):
        base = ROOT / store
        if not base.is_dir():
            continue
        for path in base.rglob("*"):
            if path.is_file() and path.suffix in (".md", ".json", ".yaml"):
                assert OWNER_FILENAME not in path.read_text(encoding="utf-8", errors="replace"), (
                    f"dated record rewritten: {path.relative_to(ROOT).as_posix()}")


# --------------------------------------------------------------------------- #
# C-50 — framework-map three registration rows
# --------------------------------------------------------------------------- #

ANALYZE_REPORT_OWNER_REL = "shared/definitions/analyze-report-definitions.md"


def test_framework_map_three_registration_rows():
    _require_new_deliverables()
    rel = "shared/definitions/framework-map.md"
    text = _read(rel)
    lines = text.splitlines()
    baseline_lines = _baseline_text(rel).splitlines()
    # count re-measured 2026-12-24 (139 adds Efficiency retrospective carrier registration row)
    assert len(lines) == len(baseline_lines) + 5, (
        f"framework-map must add exactly five rows (three path-time rows, the "
        f"Feature 126 analyze-reports registration row and the Efficiency retrospective "
        f"carrier registration row); baseline={len(baseline_lines)}, "
        f"current={len(lines)}")
    _assert_only_pointer_added(
        rel, text,
        allowed_extra_tokens=(
            OWNER_REL, FACT_REL, ENGINE_REL, ANALYZE_REPORT_OWNER_REL,
            "Efficiency retrospective carrier"))

    registration = []
    for token in (OWNER_REL, FACT_REL, ENGINE_REL):
        matches = [line for line in lines if f"`{token}`" in line]
        assert len(matches) == 1, (
            f"framework-map must carry exactly one registration row for `{token}`: {matches}")
        row = matches[0]
        registration.append(row)
        assert row.strip().startswith("|") and row.strip().endswith("|"), row
        assert row.count("|") == 4, (
            f"registration row must keep the three-column table shape (4 `|`): {row}")
        cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
        assert len(cells) == 3 and all(cells), row
        assert (ROOT / token).is_file(), f"registration path does not resolve: {token}"
        _check_neutral_line(row, rel)

    extra_lines = [line for line in lines if line not in baseline_lines]
    assert len(extra_lines) == 5, f"unexpected framework-map rows: {extra_lines}"
    for row in registration:
        assert row in extra_lines
    # 2026-12-23: Feature 126 registers the analyze-reports directory kind in its own
    # pointer row (the Feature specs baseline line stays byte-identical).
    analyze_rows = [line for line in extra_lines if ANALYZE_REPORT_OWNER_REL in line]
    assert len(analyze_rows) == 1, (
        f"framework-map must carry one Feature 126 analyze-reports registration row: {analyze_rows}")
    assert "analyze-reports/" in analyze_rows[0]
    _check_neutral_line(analyze_rows[0], rel)
    # 2026-12-24: Feature 139 registers the Efficiency retrospective carrier directory kind
    # in its own client-neutral pointer row.
    efficiency_rows = [line for line in extra_lines if "Efficiency retrospective carrier" in line]
    assert len(efficiency_rows) == 1, (
        f"framework-map must carry one Efficiency retrospective carrier registration row: {efficiency_rows}")
    _check_neutral_line(efficiency_rows[0], rel)

    joined = "\n".join(registration)
    assert CANONICAL_TERM in joined, (
        f"framework-map three rows must carry the preferred term {CANONICAL_TERM!r}")
    assert "file://" in joined, (
        "framework-map three rows must describe the file://<filepath>@<hash> form")
    assert "anchor" not in joined.lower(), (
        f"framework-map three rows still describe anchors: {joined}")
    assert "content identity" not in joined.lower(), (
        f"framework-map three rows still describe content identity: {joined}")

    mirror = ROOT / ".specify" / "shared" / "definitions" / "framework-map.md"
    assert mirror.is_file(), "missing mirror subject: .specify/shared/definitions/framework-map.md"
    assert mirror.read_bytes() == (ROOT / rel).read_bytes()


# --------------------------------------------------------------------------- #
# C-61 / C-12 — writing discipline and client neutrality
# --------------------------------------------------------------------------- #

def test_writing_discipline_and_client_neutrality():
    _require_new_deliverables()
    owner = _read(OWNER_REL)
    for pattern in BANNED_PATTERNS:
        assert not pattern.search(owner), f"owner document is not client-neutral: {pattern.pattern}"
    assert not RETIRED_LITERAL.search(owner)
    assert not _blocking_re().search(owner), "owner document has a confirmation-gate hit"
    assert CANONICAL_TERM in owner
    assert re.search(r"[\u4e00-\u9fff]", owner) and re.search(r"[A-Za-z]{3,}", owner)
    _check_glossary_entry()

    fact = _read(FACT_REL)
    engine = _read(ENGINE_REL)
    for rel, text in ((FACT_REL, fact), (ENGINE_REL, engine)):
        for pattern in BANNED_PATTERNS:
            assert not pattern.search(text), f"{rel} is not client-neutral"
        assert not RETIRED_LITERAL.search(text), f"{rel} carries retired " + ".specify/" + "memory"

    for rel in WIRING_FILES:
        text = _read(rel)
        for _number, line in _pointer_hits(text):
            _assert_pointer_only(line, rel)

    framework_map = _read("shared/definitions/framework-map.md")
    for line in framework_map.splitlines():
        if any(token in line for token in (OWNER_REL, FACT_REL, ENGINE_REL)):
            _check_neutral_line(line, "shared/definitions/framework-map.md")

    for rel, expected in INSTRUCTIONS_HASHES.items():
        path = ROOT / rel
        assert path.is_file(), f"missing subject: {rel}"
        assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, (
            f"{rel} must stay unchanged (no new resident instructions section)")
        text = path.read_text(encoding="utf-8")
        assert OWNER_FILENAME not in text
        assert "# Path-Time Positioning" not in text
        assert "# 文件时空坐标" not in text
        assert "# File Space-Time Coordinate" not in text
