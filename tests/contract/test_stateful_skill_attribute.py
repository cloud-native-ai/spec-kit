"""Contract guard: the ``stateful`` attribute and the state declaration (US2).

Covers attribute-declaration C-020…C-030. The scan unit is the skill
distribution surface — framework source ``skills/`` plus the installed mirror
``.specify/skills/`` — with ``.specify/.tmp/``, ``.specify/archive/`` and
worktree copies excluded; mirror consistency is judged separately by the
mirror guards, so a drifted mirror is not double-judged here.

The scan is line-level on the raw frontmatter text (never a YAML load): YAML
would silently swallow duplicate keys and widen boolean spellings, which is
exactly what the closed two-value contract must reject.

Inverse-sample legs copy the real fixtures into ``tmp_path``, plant one defect
per leg, assert the check turns red and names the file, then restore and
assert green again. The fixtures under ``tests/fixtures/stateful-skills/`` sit
outside the distribution scan unit and are the only positive carrier of the
paired stateful form.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "tests" / "fixtures" / "stateful-skills"
TEMPLATE = ROOT / "templates" / "skills-template.md"
SCAFFOLD = ROOT / "scripts" / "bash" / "create-new-skill.sh"

KINDS = ("feedback-entry", "learned-knowledge", "memory-record")
EXCLUDED_PREFIXES = (".specify/.tmp/", ".specify/archive/")


# --------------------------------------------------------------------------- #
# scan unit
# --------------------------------------------------------------------------- #

def is_excluded(rel: str) -> bool:
    if rel.startswith(EXCLUDED_PREFIXES):
        return True
    if "worktrees" in rel.split("/"):
        return True
    return False


def iter_skill_files():
    for base_rel in ("skills", ".specify/skills"):
        base = ROOT / base_rel
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("SKILL.md")):
            rel = path.relative_to(ROOT).as_posix()
            if is_excluded(rel):
                continue
            yield rel, path


def _read(path: Path) -> str:
    assert Path(path).is_file(), f"missing file: {path}"
    return Path(path).read_text(encoding="utf-8")


def _frontmatter_block(text: str):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            return lines[1:index]
    return None


def attribute_state(text: str) -> str:
    block = _frontmatter_block(text)
    if block is None:
        return "absent"
    occurrences = [line for line in block if re.match(r"^stateful\s*:", line)]
    if not occurrences:
        return "absent"
    if len(occurrences) > 1:
        return "invalid"
    value = occurrences[0].split(":", 1)[1].strip()
    return value if value in ("true", "false") else "invalid"


def _headings(text: str) -> set:
    return {
        line.lstrip("#").strip()
        for line in text.splitlines()
        if line.startswith("## ") or line.startswith("### ")
    }


def _declaration_sections(text: str) -> list[list[str]]:
    lines = text.splitlines()
    sections: list[list[str]] = []
    current = None
    for line in lines:
        if line.strip() == "## State Declaration":
            current = []
            sections.append(current)
            continue
        if current is not None:
            if line.startswith("## "):
                current = None
            else:
                current.append(line)
    return sections


_ROW = re.compile(r"^- `([a-z0-9-]+)` — written at: § (.+?)\s*$")


def _parse_rows(section: list[str]) -> list[tuple]:
    rows = []
    for line in section:
        stripped = line.strip()
        if stripped.startswith("- "):
            match = _ROW.match(stripped)
            assert match, f"declaration row does not match the grammar: {stripped!r}"
            rows.append((match.group(1), match.group(2)))
    return rows


def check_skill(rel: str, text: str) -> None:
    state = attribute_state(text)
    assert state in ("absent", "true", "false"), (
        f"{rel}: illegal stateful value (allowed raw values: true / false, or key absent)")
    sections = _declaration_sections(text)
    has_block = "standalone-block-template:begin" in text
    if state == "true":
        assert len(sections) == 1, (
            f"{rel}: stateful: true must carry exactly one ## State Declaration "
            f"section (found {len(sections)})")
        rows = _parse_rows(sections[0])
        assert rows, f"{rel}: the state declaration carries no grammar rows"
        kinds = [kind for kind, _ in rows]
        assert len(kinds) == len(set(kinds)), f"{rel}: duplicate kind rows: {kinds}"
        assert all(kind in KINDS for kind in kinds), (
            f"{rel}: kind id outside the closed set: {kinds}")
        headings = _headings(text)
        for _, heading in rows:
            assert heading in headings, (
                f"{rel}: write point heading does not resolve in the same file: {heading!r}")
        assert has_block, (
            f"{rel}: stateful: true must carry the standalone notice block")
    else:
        assert not sections, (
            f"{rel}: a stateless skill must not carry a ## State Declaration section")
        assert not has_block, (
            f"{rel}: a stateless skill must not carry the standalone notice block")


# --------------------------------------------------------------------------- #
# the engine-free checks against the real tree
# --------------------------------------------------------------------------- #

def test_every_distributed_skill_carries_a_legal_value():
    scanned = 0
    for rel, path in iter_skill_files():
        scanned += 1
        check_skill(rel, path.read_text(encoding="utf-8"))
    assert scanned == 122, (
        f"scan unit read {scanned} SKILL.md files, expected 122 (61 framework + 61 mirror)")


def test_scan_unit_exclusions():
    assert is_excluded(".specify/.tmp/x/SKILL.md")
    assert is_excluded(".specify/archive/y/SKILL.md")
    assert is_excluded(".specify/.tmp/sdd-loop/worktrees/z/skills/a/SKILL.md")
    assert not is_excluded("skills/external/create-skills/SKILL.md")
    assert not is_excluded(".specify/skills/create-skills/SKILL.md")


def test_fixture_pair_positive_legs():
    stateful = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    stateless = _read(FIXTURES / "stateless-skill" / "SKILL.md")
    check_skill("tests/fixtures/stateful-skills/stateful-skill/SKILL.md", stateful)
    check_skill("tests/fixtures/stateful-skills/stateless-skill/SKILL.md", stateless)
    assert attribute_state(stateful) == "true"
    assert attribute_state(stateless) == "absent"


def test_creation_surfaces_carry_the_pointer():
    create = _read(ROOT / "skills" / "external" / "create-skills" / "SKILL.md")
    step2 = _slice(create, "### 2. Determine SKILL_HOME and metadata", "### 3.")
    step3 = _slice(create, "### 3. Structure the Skill", "### 4.")
    step6 = _slice(create, "### 6. Validate the Skill", "### 6.5")
    step8 = _slice(create, "### 8. Report completion", "### 9.")
    for label, chunk in (("Step 2", step2), ("Step 3", step3),
                         ("Step 6", step6), ("Step 8", step8)):
        assert "stateful-skill-definitions.md" in chunk, (
            f"create-skills {label} lost its owner-page pointer")
    assert "## State Declaration" in step3 or "State Declaration" in step3, (
        "create-skills Step 3 lost the state-declaration duty")
    assert "standalone" in step3, (
        "create-skills Step 3 lost the standalone-block duty")

    anatomy = _section(_read(ROOT / "skills" / "external" / "create-skills" / "references"
                             / "skill-anatomy.md"), "## Optional Frontmatter")
    assert "stateful" in anatomy and "stateful-skill-definitions.md" in anatomy, (
        "skill-anatomy § Optional Frontmatter lost the key registration pointer")

    creation_checklist = _section(
        _read(ROOT / "skills" / "external" / "create-skills" / "references"
              / "skill-creation-quality-checklist.md"), "## Metadata & Frontmatter")
    assert "stateful-skill-definitions.md" in creation_checklist, (
        "the creation quality checklist lost its statefulness item")

    playbook = _section(
        _read(ROOT / "skills" / "external" / "create-skills" / "references"
              / "creation-playbook.md"), "## Completion report content (Step 8)")
    assert "statefulness" in playbook.lower() and "stateful-skill-definitions.md" in playbook, (
        "creation-playbook § Completion report content lost the statefulness field")

    improve = _read(ROOT / "skills" / "external" / "improve-skills" / "SKILL.md")
    assert "stateful-skill-definitions.md" in improve, (
        "improve-skills workflow lost its re-judgment pointer")
    improve_checklist = _section(
        _read(ROOT / "skills" / "external" / "improve-skills" / "references"
              / "skill-quality-checklist.md"), "## Frontmatter")
    assert "stateful-skill-definitions.md" in improve_checklist, (
        "the improvement quality checklist lost its statefulness item")

    merge = _read(ROOT / "skills" / "external" / "merge-skills" / "SKILL.md")
    merge8 = _slice(merge, "### 8. Verify, sync mirrors, and report", "## ")
    assert "stateful-skill-definitions.md" in merge8, (
        "merge-skills § 8 lost its re-judgment pointer")


def test_template_registers_the_key_without_an_active_value():
    text = _read(TEMPLATE)
    block = _frontmatter_block(text)
    assert block is not None, "the skills template lost its frontmatter block"
    joined = "\n".join(block)
    assert "stateful" in joined, "the template comment does not register the key"
    assert "stateful-skill-definitions.md" in joined, (
        "the template comment does not point at the owner page")
    assert not re.search(r"(?m)^stateful\s*:", joined), (
        "the template must not ship an active stateful key")
    rendered = (text
                .replace("{{SKILL_NAME}}", "demo-skill")
                .replace("{{DESCRIPTION}}", "demo")
                .replace("{{SKILL_ID}}", "<SKILL:.specify/skills/demo-skill/SKILL.md>"))
    rblock = _frontmatter_block(rendered)
    assert rblock is not None
    assert not re.search(r"(?m)^stateful\s*:", "\n".join(rblock)), (
        "the scaffold-rendered frontmatter carries an active stateful key")
    scaffold = _read(SCAFFOLD)
    assert "ensure_skill_id_in_file" in scaffold, (
        "the scaffold's identity helper is gone — re-verify the default-stateless fact")
    assert "stateful" not in scaffold, (
        "the scaffold script writes statefulness — the default-stateless fact no longer holds")


def _section(text: str, heading: str) -> str:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == heading:
            out = []
            for follower in lines[index + 1:]:
                if follower.startswith("## "):
                    break
                out.append(follower)
            return "\n".join(out)
    raise AssertionError(f"section {heading!r} not found")


def _slice(text: str, start: str, end_prefix: str) -> str:
    lines = text.splitlines()
    out = []
    started = False
    for line in lines:
        if not started:
            if line.strip().startswith(start):
                started = True
            continue
        if line.startswith(end_prefix) and line.strip() != start:
            break
        out.append(line)
    assert started, f"section start not found: {start!r}"
    return "\n".join(out)


# --------------------------------------------------------------------------- #
# inverse samples
# --------------------------------------------------------------------------- #

INVERSE_CASES = []


def _case(case_id: str):
    def register(fn):
        INVERSE_CASES.append(pytest.param(fn, id=case_id))
        return fn
    return register


def _mutate_frontmatter(text: str, replacement: str) -> str:
    return text.replace("stateful: true", replacement, 1)


def _expect_red(rel: str, text: str) -> None:
    with pytest.raises(AssertionError) as excinfo:
        check_skill(rel, text)
    assert rel in str(excinfo.value), f"red message does not name the file: {excinfo.value}"


@_case("value-maybe")
def _inv_maybe(tmp_path: Path) -> None:
    source = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    rel = "tests/fixtures/stateful-skills/stateful-skill/SKILL.md"
    check_skill(rel, source)
    _expect_red(rel, _mutate_frontmatter(source, "stateful: maybe"))
    check_skill(rel, source)


@_case("value-empty")
def _inv_empty(tmp_path: Path) -> None:
    source = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    rel = "tests/fixtures/stateful-skills/stateful-skill/SKILL.md"
    _expect_red(rel, _mutate_frontmatter(source, "stateful:"))
    check_skill(rel, source)


@_case("value-quoted")
def _inv_quoted(tmp_path: Path) -> None:
    source = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    rel = "tests/fixtures/stateful-skills/stateful-skill/SKILL.md"
    _expect_red(rel, _mutate_frontmatter(source, 'stateful: "true"'))
    check_skill(rel, source)


@_case("value-number")
def _inv_number(tmp_path: Path) -> None:
    source = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    rel = "tests/fixtures/stateful-skills/stateful-skill/SKILL.md"
    _expect_red(rel, _mutate_frontmatter(source, "stateful: 1"))
    check_skill(rel, source)


@_case("value-cased-boolean")
def _inv_cased(tmp_path: Path) -> None:
    source = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    rel = "tests/fixtures/stateful-skills/stateful-skill/SKILL.md"
    _expect_red(rel, _mutate_frontmatter(source, "stateful: True"))
    check_skill(rel, source)


@_case("duplicate-key")
def _inv_duplicate(tmp_path: Path) -> None:
    source = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    rel = "tests/fixtures/stateful-skills/stateful-skill/SKILL.md"
    _expect_red(rel, source.replace("stateful: true", "stateful: true\nstateful: false", 1))
    check_skill(rel, source)


@_case("attribute-without-declaration")
def _inv_no_declaration(tmp_path: Path) -> None:
    source = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    rel = "tests/fixtures/stateful-skills/stateful-skill/SKILL.md"
    stripped = re.sub(r"## State Declaration.*?(?=## Feedback)", "", source, flags=re.S)
    assert stripped != source, "mutation failed: the declaration section was not removed"
    _expect_red(rel, stripped)
    check_skill(rel, source)


@_case("declaration-without-attribute")
def _inv_no_attribute(tmp_path: Path) -> None:
    stateless = _read(FIXTURES / "stateless-skill" / "SKILL.md")
    rel = "tests/fixtures/stateful-skills/stateless-skill/SKILL.md"
    check_skill(rel, stateless)
    planted = stateless.replace(
        "\n## Feedback\n",
        "\n## State Declaration\n\n- `learned-knowledge` — written at: § Prepare"
        "\n\n## Feedback\n", 1)
    _expect_red(rel, planted)
    check_skill(rel, stateless)


@_case("unresolvable-write-point")
def _inv_unresolvable(tmp_path: Path) -> None:
    source = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    rel = "tests/fixtures/stateful-skills/stateful-skill/SKILL.md"
    _expect_red(rel, source.replace("§ Record Attempt", "§ Nonexistent Section", 1))
    check_skill(rel, source)


@_case("missing-standalone-block")
def _inv_missing_block(tmp_path: Path) -> None:
    source = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    rel = "tests/fixtures/stateful-skills/stateful-skill/SKILL.md"
    stripped = re.sub(
        r"<!-- standalone-block-template:begin -->.*?<!-- standalone-block-template:end -->",
        "", source, flags=re.S)
    assert stripped != source, "mutation failed: the standalone block was not removed"
    _expect_red(rel, stripped)
    check_skill(rel, source)


@pytest.mark.parametrize("case", INVERSE_CASES)
def test_inverse_samples(case, tmp_path):
    case(tmp_path)