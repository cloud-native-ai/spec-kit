"""Contract gate: checklist template, methodology, wiring, adjacent repairs, distribution.

Feature 127 (127-deterministic-checklist-gate), T005 (Foundational, red-first).

Structural guards over the feature's non-engine surfaces:

* ``templates/checklist-template.md`` (and its mirror): non-empty ``**Readers**:`` /
  ``**Reading scenario**:`` declarations within the first 40 non-empty lines, outside
  fenced blocks, in exact ``READER_MARKERS`` syntax, distribution-neutral; a minimal
  checklist derived from the template passes ``doc-consistency-check.py --faces reader``
  while delete-line / clear-value mutations yield ``reader-declaration-missing``
  (C-24 / C-25);
* ``shared/guidelines/checklist-methodology.md``: soft-cap convergence with the
  ``**Overflow**:`` declaration syntax, the four structural checks + soft-cap check +
  three lint rule narratives with at least one red and green example pair each, and
  engine constants referenced by path + constant name with no second numeric threshold
  copy (C-26 / C-27);
* the compiled ``create-checklist`` Wrap-up Run Determination line carrying
  ``--feature <FEATURE>`` (C-33 / C-34);
* ``sanitize-materials`` naming ``/speckit.sanitize --lane layout`` in its Layout lane
  guidance (C-35);
* the two ``unknown-residue`` refusal reasons in ``src/specify_cli/__init__.py`` and the
  migrate docs row pointing to the same literal (C-36);
* the driver ``§ Deterministic Gates`` checklist U4 pointer line (C-30);
* fresh ``specify init`` distribution receiving the updated template / methodology /
  validator (C-31);
* the fan-out enumeration matching the ``AUTO-GENERATED`` banner set and the
  ``regen-command-copies.py`` tool directories (C-34).

Red-first: before the implementation lands these files lack the new lines/markers, so
the guards fail on missing subjects/markers, never on import or collection errors.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "templates" / "checklist-template.md"
TEMPLATE_MIRROR = ROOT / ".specify" / "templates" / "checklist-template.md"
METHODOLOGY = ROOT / "shared" / "guidelines" / "checklist-methodology.md"
CREATE_CHECKLIST = ROOT / "skills" / "internal" / "create-checklist" / "SKILL.md"
SANITIZE = ROOT / "skills" / "internal" / "sanitize-materials" / "SKILL.md"
STAGE_PROMPTS = (
    ROOT / "skills" / "external" / "sdd-loop-driver" / "references" / "stage-prompts.md"
)
CLI_INIT = ROOT / "src" / "specify_cli" / "__init__.py"
MIGRATE_DOC = ROOT / "docs" / "reference" / "commands" / "migrate.md"
DOC_CHECK = ROOT / "scripts" / "python" / "doc-consistency-check.py"

READER_MARKERS = {
    "Readers": re.compile(r"^\s*\*\*Readers\*\*\s*[:：]\s*(.*)$"),
    "Reading scenario": re.compile(r"^\s*\*\*Reading scenario\*\*\s*[:：]\s*(.*)$"),
}
READER_WINDOW = 40

RULE_KEYS = (
    "chk-contiguous",
    "traceability",
    "forbidden-leading",
    "file-line",
    "soft-cap",
    "scope-predicate-drift",
    "modal-verb-consistency",
    "credential-channel-cross-reference",
)
ENGINE_CONSTANTS = (
    "FORBIDDEN_LEADING",
    "TRACE_MARKERS",
    "MODAL_VERBS",
    "CREDENTIAL_TERMS",
    "CHANNEL_TERMS",
    "QUANTIFIERS",
    "CONDITION_LEADERS",
    "TRACEABILITY_FLOOR_PERCENT",
    "SOFT_CAP_ITEMS",
)
REPAIR_ENTRY = "/speckit.sanitize --lane layout"

BASE_REQUIREMENTS = """# Requirements: Sample Feature

## Requirements

- **FR-001**: All requirements MUST be validated deterministically.
- **SC-001**: A clean checklist passes validation.
"""
CLEAN_ITEMS = [
    "- [ ] CHK001 Are requirements defined with measurable criteria? [FR-001]",
    "- [ ] CHK002 Are success criteria traceable to definitions? [SC-001]",
]


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #


def _read(path: Path) -> str:
    assert path.is_file(), f"missing subject: {path}"
    return path.read_text(encoding="utf-8")


def _iter_lines_with_fence(text: str):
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


def _scan_reader_declarations(text: str):
    declared = {}
    seen = 0
    for number, raw, in_fence in _iter_lines_with_fence(text):
        if not raw.strip():
            continue
        seen += 1
        if not in_fence:
            for key, pattern in READER_MARKERS.items():
                if key in declared:
                    continue
                match = pattern.match(raw)
                if match:
                    declared[key] = (number, seen, match.group(1).strip())
        if len(declared) >= len(READER_MARKERS) or seen >= READER_WINDOW:
            break
    return declared


def _assert_reader_declarations(path: Path):
    text = _read(path)
    declared = _scan_reader_declarations(text)
    for key in READER_MARKERS:
        assert key in declared, (
            f"{path.relative_to(ROOT)} lacks a **{key}**: declaration within the first "
            f"{READER_WINDOW} non-empty lines outside fenced blocks"
        )
        _, seen, value = declared[key]
        assert value, (
            f"{path.relative_to(ROOT)}: the **{key}**: declaration value is empty"
        )
        assert seen <= READER_WINDOW
    assert not re.search(r"\[\[STR-\d+\]\]", text), (
        f"{path.relative_to(ROOT)} carries a spec-local [[STR-NNN]] placeholder"
    )
    return text


def _doc_check(path: Path):
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(
        [sys.executable, str(DOC_CHECK), "--faces", "reader", "--path", str(path)],
        capture_output=True,
        text=True,
        env=env,
        cwd=str(ROOT),
    )


def _headed_sections(text: str, needle: str):
    lines = text.splitlines()
    needle_lower = needle.lower()
    for index, line in enumerate(lines):
        match = re.match(r"^(#{1,6})\s+(.*)$", line)
        if not match or needle_lower not in match.group(2).lower():
            continue
        level = len(match.group(1))
        body = [line]
        for following in lines[index + 1:]:
            next_match = re.match(r"^(#{1,6})\s+", following)
            if next_match and len(next_match.group(1)) <= level:
                break
            body.append(following)
        yield "\n".join(body)


def _h2_section(text: str, heading_prefix: str):
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("## ") and heading_prefix in line:
            body = [line]
            for following in lines[index + 1:]:
                if following.startswith("## "):
                    break
                body.append(following)
            return "\n".join(body)
    return None


def _checklist_text(items, *, extra_meta=()):
    lines = [
        "# Requirements Quality Checklist: Sample",
        "",
        "**Purpose**: fixture",
        "**Created**: 2026-12-16",
        "**Feature (Requirement Scope)**: sample",
        "**Requirements (What)**: requirements.md",
    ]
    lines.extend(extra_meta)
    lines += ["", "## Completeness", ""]
    lines.extend(items)
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- #
# checklist template reader face (C-24 / C-25)
# --------------------------------------------------------------------------- #


def test_template_and_mirror_carry_reader_declarations():
    _assert_reader_declarations(TEMPLATE)
    _assert_reader_declarations(TEMPLATE_MIRROR)


def test_template_derived_checklist_reader_face_and_mutations(tmp_path):
    template_text = _read(TEMPLATE)
    derived = tmp_path / "derived-checklist.md"
    derived.write_text(template_text, encoding="utf-8")
    proc = _doc_check(derived)
    assert proc.returncode == 0, (
        "a minimal checklist derived from templates/checklist-template.md must pass "
        f"doc-consistency-check --faces reader:\n{proc.stdout}{proc.stderr}"
    )

    lines = template_text.splitlines()
    for key, pattern in READER_MARKERS.items():
        assert any(pattern.match(line) for line in lines), (
            f"template has no {key!r} line to mutate"
        )
        index = next(i for i, line in enumerate(lines) if pattern.match(line))

        deleted = tmp_path / f"deleted-{key.replace(' ', '-')}.md"
        deleted.write_text(
            "\n".join(lines[:index] + lines[index + 1:]) + "\n", encoding="utf-8"
        )
        proc = _doc_check(deleted)
        assert proc.returncode == 1, f"delete-line mutation must fail: {proc.stdout}"
        assert "reader-declaration-missing" in (proc.stdout + proc.stderr)

        cleared_lines = list(lines)
        cleared_lines[index] = re.sub(r"([:：]).*$", r"\1 ", lines[index])
        cleared = tmp_path / f"cleared-{key.replace(' ', '-')}.md"
        cleared.write_text("\n".join(cleared_lines) + "\n", encoding="utf-8")
        proc = _doc_check(cleared)
        assert proc.returncode == 1, f"clear-value mutation must fail: {proc.stdout}"
        assert "reader-declaration-missing" in (proc.stdout + proc.stderr)


# --------------------------------------------------------------------------- #
# methodology owner page (C-26 / C-27)
# --------------------------------------------------------------------------- #


def test_methodology_softcap_convergence():
    text = _read(METHODOLOGY)
    for heading in (
        "Core Concept",
        "Category Structure",
        "How To Write Checklist Items",
        "Content Consolidation Rules",
        "Prohibited Patterns",
        "Required Patterns",
        "Example Checklist Types",
        "Anti-Examples",
    ):
        assert re.search(rf"(?m)^##\s+.*{re.escape(heading)}", text), (
            f"existing methodology section {heading!r} must be preserved"
        )
    assert "**Overflow**:" in text, (
        "methodology must carry the **Overflow**: declaration syntax"
    )
    assert "soft-cap-overflow-undeclared" in text, (
        "methodology must name the soft-cap finding label"
    )
    assert "scripts/python/validate-checklist.py" in text, (
        "methodology must reference the engine by path"
    )
    assert "SOFT_CAP_ITEMS" in text, (
        "methodology must reference the soft-cap threshold by engine constant name"
    )
    assert "TRACEABILITY_FLOOR_PERCENT" in text, (
        "methodology must reference the traceability floor by engine constant name"
    )
    assert not re.search(r"≥\s*80\s*%|>=\s*80\s*%", text), (
        "methodology must not restate the 80% traceability threshold as a second numeric copy"
    )
    assert not re.search(r"raw candidate items\s*>\s*40\b", text), (
        "methodology must not restate the soft-cap numeric threshold copy"
    )
    assert not re.search(r"soft[ -]cap[^\n]{0,30}\b40\b", text, re.I), (
        "methodology must not restate the soft-cap numeric threshold copy"
    )


def test_methodology_rule_narratives_and_example_pairs():
    text = _read(METHODOLOGY)
    for rule in RULE_KEYS:
        sections = list(_headed_sections(text, rule))
        assert sections, (
            f"methodology must carry a headed rule narrative for {rule!r}"
        )
        assert any(
            re.search(r"(?i)(\bred\b|红)", section)
            and re.search(r"(?i)(\bgreen\b|绿)", section)
            for section in sections
        ), f"{rule!r} narrative must carry at least one red and green example pair"
    assert "soft-cap-overflow-undeclared" in text
    assert "scripts/python/validate-checklist.py" in text
    for name in ENGINE_CONSTANTS:
        assert name in text, (
            f"methodology must cite the engine constant {name} by name"
        )


# --------------------------------------------------------------------------- #
# compiled create-checklist Wrap-up + driver pointer (C-30 / C-33 / C-34)
# --------------------------------------------------------------------------- #


def test_compiled_create_checklist_run_determination_carries_feature():
    text = _read(CREATE_CHECKLIST)
    lines = [line for line in text.splitlines() if "Run Determination" in line]
    assert lines, "create-checklist SKILL.md has no Run Determination line"
    assert any("--feature <FEATURE>" in line for line in lines), (
        "compiled create-checklist Run Determination line must carry --feature <FEATURE>"
    )
    for line in lines:
        assert "--feature-id" not in line, (
            "--feature-id stays parser-only and is never rendered"
        )


def test_stage_prompts_deterministic_gates_has_checklist_u4_pointer():
    text = _read(STAGE_PROMPTS)
    section = _h2_section(text, "Deterministic Gates")
    assert section is not None, (
        "stage-prompts.md lacks the ## Deterministic Gates section"
    )
    pointer_lines = [
        line for line in section.splitlines()
        if "validate-checklist.py" in line
        and "checklist" in line.lower()
        and "--json" in line
    ]
    assert pointer_lines, (
        "§ Deterministic Gates must carry a checklist U4 pointer line naming "
        "validate-checklist.py, the checklist stage, and --json"
    )


# --------------------------------------------------------------------------- #
# adjacent repair: sanitize-materials + migrate refusal/docs (C-35 / C-36)
# --------------------------------------------------------------------------- #


def test_sanitize_materials_layout_guidance_names_repair_entry():
    text = _read(SANITIZE)
    section = _h2_section(text, "Layout lane")
    assert section is not None, (
        "sanitize-materials SKILL.md lacks the ## Layout lane section"
    )
    assert REPAIR_ENTRY in section, (
        f"Layout lane guidance must name {REPAIR_ENTRY!r} as the migrate "
        "unknown-residue repair entry"
    )
    assert "unknown-residue" in section, (
        "Layout lane guidance must name unknown-residue so the repair entry has context"
    )


def test_migrate_refusal_reasons_and_docs_point_to_same_literal():
    src = _read(CLI_INIT)
    prefixes = (
        "unknown-residue: the retired container holds ",
        "unknown-residue: the retired container still holds ",
    )
    for prefix in prefixes:
        index = src.find(prefix)
        assert index != -1, f"missing unknown-residue refusal reason prefix: {prefix!r}"
        window = src[index:index + 1200]
        assert REPAIR_ENTRY in window, (
            f"the refusal reason starting {prefix!r} must name the repair entry "
            f"{REPAIR_ENTRY!r}"
        )
    doc = _read(MIGRATE_DOC)
    rows = [line for line in doc.splitlines() if "unknown-residue" in line]
    assert rows, "docs/reference/commands/migrate.md has no unknown-residue row"
    assert any(REPAIR_ENTRY in row for row in rows), (
        f"the migrate unknown-residue row must name the repair entry {REPAIR_ENTRY!r}"
    )


# --------------------------------------------------------------------------- #
# distribution: fresh specify init + fan-out enumeration (C-31 / C-34)
# --------------------------------------------------------------------------- #


def test_fresh_init_distribution_receives_updated_assets(monkeypatch, tmp_path):
    from specify_cli import copy_local_templates

    monkeypatch.setattr("specify_cli.get_resource_path", lambda: ROOT)
    project = tmp_path / "fresh-project"
    copy_local_templates(project, "claude", "sh")

    template = project / ".specify" / "templates" / "checklist-template.md"
    assert template.is_file(), "fresh init project lacks .specify/templates/checklist-template.md"
    declared = _scan_reader_declarations(template.read_text(encoding="utf-8"))
    for key in READER_MARKERS:
        assert key in declared and declared[key][2], (
            f"fresh init template lacks a non-empty {key!r} declaration"
        )

    methodology = (
        project / ".specify" / "shared" / "guidelines" / "checklist-methodology.md"
    )
    assert methodology.is_file(), (
        "fresh init project lacks .specify/shared/guidelines/checklist-methodology.md"
    )
    methodology_text = methodology.read_text(encoding="utf-8")
    assert "SOFT_CAP_ITEMS" in methodology_text and "**Overflow**:" in methodology_text, (
        "fresh init methodology is not the updated owner page"
    )

    validator = project / ".specify" / "scripts" / "python" / "validate-checklist.py"
    assert validator.is_file(), (
        "fresh init project lacks .specify/scripts/python/validate-checklist.py"
    )
    assert validator.stat().st_size > 0


def test_fanout_enumeration_matches_banner_and_regen_dirs():
    from specify_cli import _ASSISTANT_COMMAND_DIRS, _ASSISTANT_EXTENSIONS

    templates = sorted((ROOT / "templates" / "commands").glob("*.md"))
    assert templates, "no command templates found under templates/commands/"
    compiled_templates = [
        path for path in templates
        if "AUTO-GENERATED by probe-utils.py" in path.read_text(encoding="utf-8")
    ]
    assert compiled_templates, "no command template carries the AUTO-GENERATED banner"

    skills = sorted(
        list((ROOT / "skills" / "internal").glob("*/SKILL.md"))
        + list((ROOT / "skills" / "external").glob("*/SKILL.md"))
    )
    compiled_skills = [
        path for path in skills
        if "AUTO-GENERATED by probe-utils.py" in path.read_text(encoding="utf-8")
    ]
    assert compiled_skills, "no skill SKILL.md carries the AUTO-GENERATED banner"

    live_tool_dirs = {
        agent: ROOT / rel
        for agent, rel in _ASSISTANT_COMMAND_DIRS.items()
        if (ROOT / rel).is_dir()
    }
    assert set(live_tool_dirs.values()) == {
        ROOT / ".claude" / "commands",
        ROOT / ".github" / "prompts",
        ROOT / ".opencode" / "command",
        ROOT / ".qoder" / "commands",
    }, "regen-command-copies.py tool directories drifted"

    for agent, directory in live_tool_dirs.items():
        extension = _ASSISTANT_EXTENSIONS[agent]
        expected = {f"speckit.{tpl.stem}.{extension}" for tpl in templates}
        actual = {path.name for path in directory.glob("speckit.*")}
        assert actual == expected, (
            f"{directory.relative_to(ROOT)} copies do not match templates/commands/*.md: "
            f"missing={sorted(expected - actual)} extra={sorted(actual - expected)}"
        )

    for template in compiled_templates:
        for agent, directory in live_tool_dirs.items():
            extension = _ASSISTANT_EXTENSIONS[agent]
            copy = directory / f"speckit.{template.stem}.{extension}"
            assert copy.is_file(), f"missing per-tool copy for compiled template: {copy}"

    for skill in compiled_skills:
        rel = skill.relative_to(ROOT / "skills")
        if rel.parts[0] == "external":
            # mirror pairs: skills/external/ == .specify/skills/ (flat),
            # skills/internal/ == .specify/skills/internal/
            mirror = ROOT / ".specify" / "skills" / Path(*rel.parts[1:])
        else:
            mirror = ROOT / ".specify" / "skills" / rel
        assert mirror.is_file(), f"missing skill mirror for compiled skill: {mirror}"
