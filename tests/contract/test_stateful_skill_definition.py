"""Contract guard: the stateful-skill owner page (Feature 121, US1).

Covers owner-page C-001…C-012 — page self-declaration, reference-not-copy, the
three-question decision test, the stateless default, the state-kind closed set,
the package boundary, the four store boundaries, the attribute semantics, the
state-declaration grammar, the SSOT ruling, the perceived-flow roster and the
terminology/counting-unit face. Every check is a callable over explicit
inputs; the parametrized inverse-sample legs at the bottom break one input per
check in a ``tmp_path`` copy, assert the check turns red, restore the input and
assert green again. The mutation legs are sensitivities of the tests
themselves, not red-first claims about the production tree.

The three-role decision legs apply a deterministic decision program to the
shared fixtures: the stateful fixture must decide ``stateful``, the stateless
fixture ``stateless``, and the stateless fixture's framework-bookkeeping
paragraph must not flip that verdict.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/stateful-skill-definitions.md"
OWNER = ROOT / OWNER_REL
GLOSSARY = ROOT / ".specify" / "glossary.md"
FIXTURES = ROOT / "tests" / "fixtures" / "stateful-skills"

KINDS = ("feedback-entry", "learned-knowledge", "memory-record")
FACES = ("(a)", "(b)", "(c)", "(d)", "(e)", "(f)", "(g)", "(h)")


# --------------------------------------------------------------------------- #
# parsing helpers (shared by the checks and their inverse samples)
# --------------------------------------------------------------------------- #

def _read(path: Path) -> str:
    assert Path(path).is_file(), f"missing file: {path}"
    return Path(path).read_text(encoding="utf-8")


def _section(text: str, heading: str, breaks: tuple = ("## ",)) -> str:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == heading:
            out = []
            for follower in lines[index + 1:]:
                if any(follower.startswith(mark) for mark in breaks):
                    break
                out.append(follower)
            return "\n".join(out)
    raise AssertionError(f"section {heading!r} not found")


def _tables(text: str) -> list[dict]:
    lines = text.splitlines()
    out = []
    i = 0
    sep = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
    while i < len(lines) - 1:
        line = lines[i]
        if line.strip().startswith("|") and sep.match(lines[i + 1]):
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            out.append({
                "header": [c.strip() for c in line.strip().strip("|").split("|")],
                "rows": rows,
            })
            i = j
        else:
            i += 1
    return out


_PATHISH = (".md", ".yaml", ".py", ".sh", ".toml", ".json")
_PATH_TOKEN = re.compile(r"^[A-Za-z0-9_.][A-Za-z0-9_./-]*$")


def _paths_in(text: str) -> list[str]:
    out = []
    for token in re.findall(r"`([^`]+)`", text):
        if not _PATH_TOKEN.match(token):
            continue
        if "/" in token or token.endswith(_PATHISH):
            out.append(token)
    return out


def _resolve(root: Path, token: str):
    cleaned = token.strip()
    if cleaned.startswith("./"):
        cleaned = cleaned[2:]
    cleaned = cleaned.rstrip("/")
    if not cleaned:
        return None
    candidate = Path(root) / cleaned
    return candidate if candidate.exists() else None


def _norm(cell: str) -> str:
    return cell.strip().strip("`").strip("*").strip()


# --------------------------------------------------------------------------- #
# checks
# --------------------------------------------------------------------------- #

def _page_self_declaration(text: str) -> None:
    first = text.splitlines()[0].strip()
    assert first.startswith("# Stateful Skill（有状态的技能）"), (
        f"the page title must start with the bilingual concept form: {first!r}")
    preamble = text.split("\n## ", 1)[0]
    missing = [face for face in FACES if face not in preamble]
    assert not missing, f"owner declaration misses fact faces: {missing}"
    assert "MUST NOT 复述" in preamble, (
        "the self-declaration must carry the reference-not-copy rule")


def _reference_not_copy(text: str) -> None:
    preamble = text.split("\n## ", 1)[0]
    assert "shared/guidelines/one-source-of-truth.md" in preamble, (
        "the legal-duplicate classes must be reached by path")
    assert "合法重复" in preamble and "测试钉住" in preamble, (
        "the three legal-duplicate classes must be named")
    assert "MUST NOT 复述其闭集、判据或字面量" in preamble, (
        "the no-restatement prohibition is missing")


def _three_question_test(text: str) -> None:
    section = _section(text, "## Definition & Three-Question Test")
    for needle in ("三问判定", "跨执行", "技能包之外", "行为或输出", "任一问不满足"):
        assert needle in section, f"three-question test misses {needle!r}"
    assert "不执行技能" in section, "the decide-without-executing rule is missing"
    for needle in ("框架级簿记", "Execution Subject", "分发副本数量", "一次性交付产物"):
        assert needle in section, f"non-state input {needle!r} is not excluded"
    assert "一次运行结束即失去作用" in section, (
        "the one-off-deliverable boundary gloss is missing")


def _stateless_default(text: str) -> None:
    section = _section(text, "## Definition & Three-Question Test")
    assert "无状态是缺省读法" in section, "stateless-as-default is not stated"
    assert "无状态技能分发副本之间行为一致，除非定义本身不同。" in text, (
        "the stateless-consistency sentence is missing")


def _state_kinds(text: str, root: Path) -> None:
    section = _section(text, "## State Kinds (Closed Set)")
    tables = [t for t in _tables(section) if any("Kind ID" in c for c in t["header"])]
    assert len(tables) == 1, "exactly one state-kind table is required"
    rows = tables[0]["rows"]
    ids = [_norm(row[0]) for row in rows]
    assert tuple(ids) == KINDS, f"state-kind ids are {ids}, expected the closed three"
    for row in rows:
        assert _norm(row[2]), f"kind {row[0]!r} carries no decidable meaning"
        paths = _paths_in(row[3])
        assert paths, f"kind {row[0]!r} carries no example landing pointer"
        for token in paths:
            assert _resolve(root, token), f"example landing does not resolve: {token}"
    assert "状态实例" in section and "一条持续记录" in section, (
        "the state-instance definition is missing")
    assert "一次本页修订并同批更新守卫" in section, "the closed-set growth rule is missing"


def _package_boundary(text: str) -> None:
    section = _section(text, "## State vs Skill Package")
    for needle in ("技能目录整体", "定义变更", "MUST NOT 存放在技能目录内",
                   "mechanism-policy-definitions.md", "MUST NOT 硬编码",
                   "停下并询问"):
        assert needle in section, f"package boundary misses {needle!r}"
    assert "MUST NOT 分发状态" in section, "the no-state-distribution rule is missing"


def _store_boundaries(text: str, root: Path) -> None:
    section = _section(text, "## Boundaries with Existing Stores")
    tables = _tables(section)
    assert len(tables) == 1, "exactly one boundaries table is required"
    rows = tables[0]["rows"]
    assert len(rows) == 4, f"expected four boundary rows, found {len(rows)}"
    for row in rows:
        tokens = _paths_in(row[2])
        assert tokens, f"boundary row without owner path: {row}"
        for token in tokens:
            assert _resolve(root, token), f"boundary owner path does not resolve: {token}"
    joined = "\n".join(" | ".join(row) for row in rows).replace("**", "")
    assert "不是技能状态落点" in joined, "the history boundary sentence is missing"
    assert "不是状态" in joined, "the probe boundary sentence is missing"


def _attribute_semantics(text: str) -> None:
    section = _section(text, "## Statefulness Attribute")
    for needle in ("stateful", "true", "false", "键缺席", "无状态", "重复键",
                   "classification", "正交", "第二分类轴"):
        assert needle in section, f"attribute semantics misses {needle!r}"
    assert "`\"true\"`" in section or '"true"' in section, "quoted-string invalidity is missing"
    assert "`1`" in section and "`True`" in section, "numeric/other-boolean invalidity is missing"
    assert "停下并修正" in section, "the stop-and-fix duty is missing"


def _declaration_grammar(text: str) -> None:
    section = _section(text, "## State Declaration")
    assert "written at: §" in section, "the row grammar token is missing"
    assert "<kind-id>" in section and "<标题文本>" in section, (
        "the grammar placeholders are missing")
    assert "行数 ≥ 1" in section, "the at-least-one-row rule is missing"
    assert "逐字等于" in section, "the resolvable-heading rule is missing"
    assert "MUST NOT 携带该节" in section, "the stateless-no-declaration rule is missing"
    assert "不是新步骤、新 store 或新引擎调用" in section, (
        "the declaration-does-not-widen-the-package rule is missing")


def _ssot_ruling(text: str) -> None:
    section = _section(text, "## The SSOT Problem & No Unified Solution")
    for needle in ("状态分歧不会被分发机制消除", "不提供统一同步方案",
                   "唯一规范手段", "FR-006", "FR-008"):
        assert needle in section, f"SSOT ruling misses {needle!r}"
    assert "人工处置方式" in section, "the manual-handling allowance is missing"
    assert "MUST NOT 将其写成自动机制" in section, (
        "the no-automatic-mechanism rule is missing")


def _roster(text: str) -> None:
    section = _section(text, "## Perceived Flow Roster (Closed)")
    for number in range(1, 9):
        assert f"CS-{number}" in section, f"roster member CS-{number} is missing"
    assert "coaching-skills" in section and "不编辑技能定义" in section, (
        "the coaching-skills non-member reason is missing")
    assert "命令面" in section and "不承载技能执行提示" in section, (
        "the command-surface non-member reason is missing")
    assert "名册增删 MUST 是一次本页修订并同批更新守卫" in section, (
        "the roster growth rule is missing")


def _terminology_and_counting(text: str, root: Path) -> None:
    section = _section(text, "## Terminology Disambiguation")
    for token in ("shared/definitions/surface-interface-definitions.md",
                  "shared/definitions/self-improvement-definitions.md",
                  "skills/external/improve-skills/references/self-optimization-grant.md",
                  "shared/definitions/probe-definitions.md",
                  ".specify/glossary.md"):
        assert token in section, f"disambiguation anchor missing: {token}"
        assert _resolve(root, token), f"disambiguation anchor does not resolve: {token}"
    assert "站点记忆" in section and "触发学习状态" in section, (
        "the glossary proposed-entry neighbours are missing")
    assert "MUST NOT 被合并为同一含义" in section, "the no-merging rule is missing"

    unit = _section(text, "## Anchored Definition Counting Unit")
    for needle in ("计量单位", "扫描域", "排除清单", "guard copy", "日期化记录",
                   "单行登记形态", "计数 = 0"):
        assert needle in unit, f"counting unit misses {needle!r}"
    assert "written at: §" in unit, "the counting unit must name the grammar-token criterion"


# --------------------------------------------------------------------------- #
# decision program (deterministic; the owner page owns its criteria)
# --------------------------------------------------------------------------- #

def _frontmatter(text: str):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            return lines[1:index]
    return None


def _attribute_state(text: str) -> str:
    block = _frontmatter(text)
    if block is None:
        return "absent"
    occurrences = [line for line in block if re.match(r"^stateful\s*:", line)]
    if not occurrences:
        return "absent"
    if len(occurrences) > 1:
        return "invalid"
    value = occurrences[0].split(":", 1)[1].strip()
    return value if value in ("true", "false") else "invalid"


def _declaration_rows(text: str):
    lines = text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.strip() == "## State Declaration":
            assert start is None, "more than one ## State Declaration section"
            start = index
    if start is None:
        return []
    rows = []
    for line in lines[start + 1:]:
        if line.startswith("## "):
            break
        match = re.match(r"^- `([a-z0-9-]+)` — written at: § (.+?)\s*$", line.strip())
        if match:
            rows.append((match.group(1), match.group(2)))
    return rows


def _headings(text: str) -> set:
    return {
        line.lstrip("#").strip()
        for line in text.splitlines()
        if line.startswith("## ") or line.startswith("### ")
    }


def _has_standalone_block(text: str) -> bool:
    return "standalone-block-template:begin" in text


def _decide(text: str) -> str:
    if _attribute_state(text) != "true":
        return "stateless"
    rows = _declaration_rows(text)
    if not rows:
        return "stateless"
    headings = _headings(text)
    if not all(kind in KINDS for kind, _ in rows):
        return "stateless"
    if not all(heading in headings for _, heading in rows):
        return "stateless"
    return "stateful"


# --------------------------------------------------------------------------- #
# the checks against the real tree
# --------------------------------------------------------------------------- #

def test_owner_declares_all_faces():
    _page_self_declaration(_read(OWNER))


def test_owner_reference_not_copy():
    _reference_not_copy(_read(OWNER))


def test_owner_three_question_test():
    _three_question_test(_read(OWNER))


def test_owner_stateless_default():
    _stateless_default(_read(OWNER))


def test_owner_state_kinds_closed_set():
    _state_kinds(_read(OWNER), ROOT)


def test_owner_package_boundary():
    _package_boundary(_read(OWNER))


def test_owner_store_boundaries_resolve():
    _store_boundaries(_read(OWNER), ROOT)


def test_owner_attribute_semantics():
    _attribute_semantics(_read(OWNER))


def test_owner_declaration_grammar():
    _declaration_grammar(_read(OWNER))


def test_owner_ssot_ruling():
    _ssot_ruling(_read(OWNER))


def test_owner_roster_closed():
    _roster(_read(OWNER))


def test_owner_terminology_and_counting_unit():
    _terminology_and_counting(_read(OWNER), ROOT)


def test_owner_mirror_identical():
    mirror = ROOT / ".specify" / OWNER_REL
    assert mirror.is_file(), f"missing owner mirror: {mirror}"
    assert OWNER.read_bytes() == mirror.read_bytes(), (
        "framework source and .specify mirror are not byte-identical")


def test_decision_program_three_roles():
    stateful = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    stateless = _read(FIXTURES / "stateless-skill" / "SKILL.md")
    assert _decide(stateful) == "stateful", (
        "the stateful fixture must decide stateful")
    assert _decide(stateless) == "stateless", (
        "the stateless fixture must decide stateless")
    assert "exec-quant" in stateless and "feedback entry" in stateless and \
        "run-determination" in stateless, (
        "the bookkeeping leg is not exercised: the stateless fixture lost its "
        "framework-bookkeeping paragraph")
    assert _decide(stateless) == "stateless", (
        "framework bookkeeping must not flip the verdict to stateful")
    assert _has_standalone_block(stateful), (
        "the stateful fixture lost its standalone notice block")


# --------------------------------------------------------------------------- #
# inverse samples — one parametrized leg per check
# --------------------------------------------------------------------------- #

def _drop_line(text: str, needle: str) -> str:
    kept = [line for line in text.splitlines() if needle not in line]
    assert len(kept) < len(text.splitlines()), f"mutation needle not found: {needle!r}"
    return "\n".join(kept) + "\n"


def _text_case(tmp_path: Path, checker, mutate) -> None:
    source = _read(OWNER)
    target = tmp_path / "owner.md"
    target.write_text(source, encoding="utf-8")
    checker(target.read_text(encoding="utf-8"))
    target.write_text(mutate(source), encoding="utf-8")
    with pytest.raises(AssertionError):
        checker(target.read_text(encoding="utf-8"))
    target.write_text(source, encoding="utf-8")
    checker(target.read_text(encoding="utf-8"))


INVERSE_CASES = []


def _case(case_id: str):
    def register(fn):
        INVERSE_CASES.append(pytest.param(fn, id=case_id))
        return fn
    return register


@_case("page-self-declaration")
def _inv_faces(tmp_path: Path) -> None:
    _text_case(tmp_path, _page_self_declaration,
               lambda text: _drop_line(text, "(h)"))


@_case("reference-not-copy")
def _inv_reference(tmp_path: Path) -> None:
    _text_case(tmp_path, _reference_not_copy,
               lambda text: _drop_line(text, "MUST NOT 复述其闭集、判据或字面量"))


@_case("three-question-test")
def _inv_three_question(tmp_path: Path) -> None:
    _text_case(tmp_path, _three_question_test,
               lambda text: _drop_line(text, "**行为相关**"))


@_case("stateless-default")
def _inv_stateless_default(tmp_path: Path) -> None:
    _text_case(tmp_path, _stateless_default,
               lambda text: _drop_line(text, "无状态技能分发副本之间行为一致"))


@_case("state-kinds")
def _inv_state_kinds(tmp_path: Path) -> None:
    _text_case(tmp_path, lambda text: _state_kinds(text, ROOT),
               lambda text: "\n".join(
                   line for line in text.splitlines()
                   if not line.strip().startswith("| `memory-record` ")
               ) + "\n")


@_case("package-boundary")
def _inv_package_boundary(tmp_path: Path) -> None:
    _text_case(tmp_path, _package_boundary,
               lambda text: _drop_line(text, "MUST NOT 存放在技能目录内"))


@_case("store-boundaries")
def _inv_store_boundaries(tmp_path: Path) -> None:
    _text_case(tmp_path, lambda text: _store_boundaries(text, ROOT),
               lambda text: "\n".join(
                   line for line in text.splitlines()
                   if "`.specify/history/`" not in line
               ) + "\n")


@_case("attribute-semantics")
def _inv_attribute_semantics(tmp_path: Path) -> None:
    _text_case(tmp_path, _attribute_semantics,
               lambda text: _drop_line(text, "键缺席读作"))


@_case("declaration-grammar")
def _inv_declaration_grammar(tmp_path: Path) -> None:
    _text_case(tmp_path, _declaration_grammar,
               lambda text: _drop_line(text, "written at: §"))


@_case("ssot-ruling")
def _inv_ssot_ruling(tmp_path: Path) -> None:
    _text_case(tmp_path, _ssot_ruling,
               lambda text: _drop_line(text, "状态分歧不会被分发机制消除"))


@_case("roster")
def _inv_roster(tmp_path: Path) -> None:
    _text_case(tmp_path, _roster,
               lambda text: "\n".join(
                   line for line in text.splitlines()
                   if not line.strip().startswith("| CS-4 ")
               ) + "\n")


@_case("terminology-and-counting")
def _inv_terminology_counting(tmp_path: Path) -> None:
    _text_case(tmp_path, lambda text: _terminology_and_counting(text, ROOT),
               lambda text: _drop_line(text, "触发学习状态"))


@_case("owner-mirror-identity")
def _inv_mirror(tmp_path: Path) -> None:
    source = _read(OWNER)
    a = tmp_path / "a.md"
    b = tmp_path / "b.md"
    a.write_text(source, encoding="utf-8")
    b.write_text(source, encoding="utf-8")

    def check() -> None:
        assert a.read_bytes() == b.read_bytes(), "mirror drift"

    check()
    b.write_text(source + "x", encoding="utf-8")
    with pytest.raises(AssertionError):
        check()
    b.write_text(source, encoding="utf-8")
    check()


@_case("decision-program")
def _inv_decision(tmp_path: Path) -> None:
    source = _read(FIXTURES / "stateless-skill" / "SKILL.md")
    target = tmp_path / "skill.md"
    target.write_text(source, encoding="utf-8")
    assert _decide(target.read_text(encoding="utf-8")) == "stateless"
    mutated = source.replace(
        "classification: external",
        "classification: external\nstateful: true", 1)
    mutated = mutated.replace(
        "\n## Feedback\n",
        "\n## State Declaration\n\n- `learned-knowledge` — written at: § Nonexistent Section"
        "\n\n## Feedback\n", 1)
    target.write_text(mutated, encoding="utf-8")
    assert _decide(target.read_text(encoding="utf-8")) == "stateless", (
        "a declaration naming a non-existent heading must stay stateless")
    repaired = mutated.replace("§ Nonexistent Section", "§ Prepare", 1)
    target.write_text(repaired, encoding="utf-8")
    assert _decide(target.read_text(encoding="utf-8")) == "stateful"
    target.write_text(source, encoding="utf-8")
    assert _decide(target.read_text(encoding="utf-8")) == "stateless"


@pytest.mark.parametrize("case", INVERSE_CASES)
def test_inverse_samples(case, tmp_path):
    case(tmp_path)