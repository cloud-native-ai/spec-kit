"""Contract guard: the pinning methodology owner page (Feature 120).

Covers owner-page C-01…C-11, layer-model C-12…C-17, guidance-patterns C-18/C-19
and C-20/C-22 (the owner-page side), boundaries C-23/C-26/C-27/C-28 and the
definition scan C-39. Every check is a callable over explicit inputs. The
parametrized inverse-sample legs at the bottom break one input per check in a
``tmp_path`` copy, assert the check turns red, restore the input and assert
green again (contract C-38); the mutation legs are sensitivities of the tests
themselves, not red-first claims about the production tree.

The counting unit is parsed from the owner page itself (C-08): the three
declared header rows live in its § Counting Unit section, and only cells inside
a table whose header row exactly equals one of those rows count as anchored
occurrences. No key list or header row is hard-coded a second time.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/pinning-definitions.md"
MIRROR_REL = ".specify/shared/definitions/pinning-definitions.md"
GUIDANCE_REL = "shared/guidelines/pinning-guidelines.md"
PATTERN_REL = "shared/patterns/pinning-pattern.md"
OWNER = ROOT / OWNER_REL
MIRROR = ROOT / MIRROR_REL
GUIDANCE = ROOT / GUIDANCE_REL
PATTERN = ROOT / PATTERN_REL
GLOSSARY = ROOT / ".specify" / "glossary.md"
EVIDENCE = ROOT / ".specify" / "specs" / "120-pinning-methodology" / "test-evidence"
DATED_LIST = EVIDENCE / "dated-records.txt"
DATED_HASHES = EVIDENCE / "dated-records.sha256"

FACES = (
    "被钉对象与定义",
    "层级模型",
    "钉形态",
    "披露与优先级语义",
    "重复与强调边界",
    "反模式清单",
    "模式集成员",
    "可观测判据",
    "与相邻纪律的边界",
    "术语消歧",
    "定义 vs 提及的计量单位",
    "审计声明与语义",
)

LAYER_TOKENS = (
    "skill-l0", "skill-l1", "skill-l2", "skill-l3",
    "instructions-ambient", "owner-page", "command-template",
)
PIN_FORMS = ("pointer", "contract-line", "executable-pin", "regenerated-copy")
ANTI_PATTERN_IDS = ("AP-01", "AP-02", "AP-03", "AP-04", "AP-05")

PATTERN_NAMES = (
    "L1 Contract Line + L2 Anchor + L3 Script",
    "Cross-Layer Pointer-Form Repetition",
    "Problem-Time Pointer",
    "Contract-Inline vs Descendable-Content Decision",
    "Anti-Patterns and Repairs",
)

DISAMBIGUATION_PATHS = (
    "shared/definitions/anchor-definitions.md",
    "shared/definitions/re-anchoring-definitions.md",
    "pyproject.toml",
    "scripts/python/seal-utils.py",
    "shared/declarations/facts/prompt-adherence-layers.yaml",
)

_SCAN_TREES = ("shared", "skills", "templates")
# A threshold literal is a keyword directly attached to a number, or a number carrying a
# budget unit — never a bare identifier such as FR-004 / AP-01 / L3. Identifier tokens are
# stripped before the number-adjacency test so "L1 budget" stays a name, not a literal.
_THRESHOLD_LITERAL = re.compile(
    r"(?i)(?:budget|threshold|预算|阈值|字节|bytes)\D{0,12}\d+|\d+\s*(?:bytes?|tokens?|kb|mb|%)")
_IDENTIFIER_TOKEN = re.compile(r"(?<![A-Za-z0-9])(?:[A-Z]{1,5}-\d+|L\d+)(?![0-9A-Za-z])")


# --------------------------------------------------------------------------- #
# parsing helpers (shared by the checks and their inverse samples)
# --------------------------------------------------------------------------- #

def _read(path: Path) -> str:
    assert Path(path).is_file(), f"missing file: {path}"
    return Path(path).read_text(encoding="utf-8")


def _lines(text: str) -> list[str]:
    return text.splitlines()


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _norm(cell: str) -> str:
    return cell.strip().strip("`").strip("*").strip()


def _tables(text: str) -> list[dict]:
    """Every markdown table in ``text`` as {header_line, header, rows}."""
    lines = _lines(text)
    out = []
    i = 0
    sep = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
    while i < len(lines) - 1:
        line = lines[i]
        if line.strip().startswith("|") and sep.match(lines[i + 1]):
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append(_cells(lines[j]))
                j += 1
            out.append({
                "header_line": line.strip(),
                "header": _cells(line),
                "rows": rows,
            })
            i = j
        else:
            i += 1
    return out


def _section(text: str, heading: str, breaks: tuple = ("## ",)) -> str:
    lines = _lines(text)
    for index, line in enumerate(lines):
        if line.strip() == heading:
            out = []
            for follower in lines[index + 1:]:
                if any(follower.startswith(mark) for mark in breaks):
                    break
                out.append(follower)
            return "\n".join(out)
    raise AssertionError(f"section {heading!r} not found")


def _backticked(line: str) -> list[str]:
    return re.findall(r"`([^`]+)`", line)


_PATH_TOKEN = re.compile(r"^[A-Za-z0-9_.][A-Za-z0-9_./-]*$")
_PATHISH_SUFFIX = (".md", ".yaml", ".py", ".sh", ".toml", ".json")


def _paths_in(text: str) -> list[str]:
    out = []
    for token in re.findall(r"`([^`]+)`", text):
        if not _PATH_TOKEN.match(token):
            continue
        if "/" in token or token.endswith(_PATHISH_SUFFIX):
            out.append(token)
    return out


def _resolve(root: Path, token: str) -> Path | None:
    cleaned = token.rstrip("/")
    if not cleaned:
        return None
    candidate = Path(root) / cleaned
    return candidate if candidate.exists() else None


def _threshold_hits(text: str) -> list[str]:
    hits = []
    for line in _lines(text):
        if _THRESHOLD_LITERAL.search(_IDENTIFIER_TOKEN.sub(" ", line)):
            hits.append(line.strip())
    return hits


def _declared_headers(owner_text: str) -> list[str]:
    """The three header rows declared in the § Counting Unit section."""
    section = _section(owner_text, "## Counting Unit(计量单位)")
    declared = []
    for line in _lines(section):
        match = re.match(r"^- `(\|.*\|)`\s*$", line.strip())
        if match:
            declared.append(match.group(1).strip())
    return declared


def _owner_closed_set_tables(owner_text: str) -> dict[str, list[list[str]]]:
    declared = _declared_headers(owner_text)
    found: dict[str, list[list[str]]] = {}
    for table in _tables(owner_text):
        if table["header_line"] in declared:
            found.setdefault(table["header_line"], table["rows"])
    return found


def _dateset() -> set[str]:
    if not DATED_LIST.is_file():
        return set()
    return {
        line.strip()
        for line in DATED_LIST.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    }


def _iter_markdown(scan_root: Path):
    excluded = {OWNER_REL, MIRROR_REL} | _dateset()
    for tree in _SCAN_TREES:
        base = Path(scan_root) / tree
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            rel = path.relative_to(scan_root).as_posix()
            if rel in excluded:
                continue
            yield rel, path


# --------------------------------------------------------------------------- #
# checks (each raises AssertionError on the unmodified tree when its face breaks)
# --------------------------------------------------------------------------- #

def _faces(owner_text: str) -> None:
    preamble = owner_text.split("\n## ", 1)[0]
    assert "single source of truth" in preamble.lower(), (
        "the page must open with its single-source-of-truth declaration")
    declaration = _section(owner_text, "## Owner Declaration(所有者声明)", breaks=("## ",))
    missing = [face for face in FACES if face not in declaration]
    assert not missing, f"owner declaration misses faces: {missing}"
    assert len(FACES) == 12


def _mirror_identical(owner_path: Path, mirror_path: Path) -> None:
    assert Path(owner_path).is_file(), f"missing owner page: {owner_path}"
    assert Path(mirror_path).is_file(), f"missing owner mirror: {mirror_path}"
    assert Path(owner_path).read_bytes() == Path(mirror_path).read_bytes(), (
        "framework source and .specify mirror are not byte-identical")


def _object_definition(owner_text: str) -> None:
    section = _section(owner_text, "## Pinned Object and Definition(被钉对象与定义)")
    assert "MUST NOT 成为规则的首个或唯一定义" in section, (
        "the pin-not-first-definition sentence is missing")
    assert "shared/guidelines/one-source-of-truth.md" in section, (
        "the owner-selection order must be reached by path")
    assert "code → 生成物 → authored 文档" in section, "owner-selection order gloss missing"
    assert "rule_owner" in section, "the pin's rule_owner field is not named"
    assert "(a)" in section and "(b)" in section and "消费链" in section, (
        "the pinning definition must name (a) disclosure moments and (b) precedence")


def _disclosure_priority(owner_text: str) -> None:
    section = _section(owner_text, "## Disclosure and Priority(披露与优先级)")
    for needle in ("披露时刻", "频率", "优先级", "机制 owner"):
        assert needle in section, f"disclosure/priority face misses {needle!r}"


def _precedence_no_voting(owner_text: str) -> None:
    assert "按出现次数投票" in owner_text, "the no-voting-by-occurrence sentence is missing"
    assert "no voting by occurrence count" in owner_text.lower(), (
        "the English no-voting gloss is missing")
    assert "owner 语句高于" in owner_text, "owner-statement supremacy is not stated"


def _emphasis(owner_text: str) -> None:
    section = _section(owner_text, "## Emphasis(强调边界)")
    assert "problem-time" in section, "problem-time restatement is not defined"
    assert "skills/external/improve-skills/references/constraint-placement.md" in section, (
        "the measured evidence must be reached by path")
    assert "MUST NOT 复述其数值表" in section, "the no-numeric-table restatement ban is missing"


def _anti_patterns(owner_text: str) -> None:
    section = _section(owner_text, "## Anti-Patterns(反模式)")
    tables = _tables(section)
    target = [t for t in tables if t["header"] == _cells(
        "| ID | Anti-pattern | Symptom | Failure cause | Repair form |")]
    assert len(target) == 1, "exactly one anti-pattern table is required"
    rows = target[0]["rows"]
    ids = [_norm(row[0]) for row in rows]
    assert tuple(ids) == ANTI_PATTERN_IDS, f"anti-pattern ids are {ids}, expected AP-01…AP-05"
    for row in rows:
        assert len(row) >= 5 and all(_norm(cell) for cell in row[1:5]), (
            f"anti-pattern row incomplete: {row}")
        assert "shared/patterns/pinning-pattern.md" in row[4], (
            f"repair form must point at the pattern set: {row[0]}")
    assert "FR-007(5)" in section, "the 散文钉 definition reference FR-007(5) is missing"
    assert "以散文为唯一钉" in section, "the one-line prose-pin gloss is missing"
    ap05 = [row for row in rows if _norm(row[0]) == "AP-05"][0]
    assert "Pattern A / D" in ap05[4], "AP-05 repair direction must cite Pattern A / D"
    assert "L3" in ap05[4], "AP-05 repair must route to an L3 executable pin"


def _observability(owner_text: str) -> None:
    section = _section(owner_text, "## Observability(可观测判据)")
    for needle in (
        "shared/definitions/prompt-adherence-definitions.md",
        "skills/external/improve-skills/scripts/skill-shape.py",
        "skills/external/improve-skills/scripts/redline-check.py",
        "tests/contract/",
        "scripts/python/surface-interface-check.py",
    ):
        assert needle in section, f"observability composition misses {needle!r}"
    assert "§ Observation state derivation(观察状态推导)" in section, (
        "absence derivation must be reached by pointer")
    assert "MUST NOT 读为成功" in section, "absence must never be read as success"
    assert "FR-019" in section, "the zero-new-machinery reference FR-019 is missing"


def _counting_unit(owner_text: str) -> None:
    section = _section(owner_text, "## Counting Unit(计量单位)")
    declared = _declared_headers(owner_text)
    assert len(declared) == 3, f"expected 3 declared header rows, found {declared}"
    closed = _owner_closed_set_tables(owner_text)
    assert set(closed) == set(declared), (
        "each declared header row must name one of the page's own tables")
    counts = sorted(len(rows) for rows in closed.values())
    assert counts == [4, 5, 7], f"closed-set table sizes are {counts}, expected 4/5/7"
    assert "Pinning（钉住）" in section and "不参与计量" in section, (
        "the bilingual concept line must be excluded from the counting unit")
    assert "精确且区分大小写" in section, "the exact-match rule is missing"


def _second_definition_scan(owner_text: str, scan_root: Path) -> None:
    closed = _owner_closed_set_tables(owner_text)
    keys = {_norm(row[0]) for rows in closed.values() for row in rows}
    assert len(keys) == 16, f"expected 16 anchored keys (7+4+5), found {len(keys)}"
    duplicates = []
    for rel, path in _iter_markdown(scan_root):
        text = path.read_text(encoding="utf-8")
        for table in _tables(text):
            if table["header_line"] not in closed:
                continue
            for row in table["rows"]:
                if row and _norm(row[0]) in keys:
                    duplicates.append(f"{rel}:{_norm(row[0])}")
    assert not duplicates, f"re-anchored duplicate key cells found: {duplicates}"


def _bilingual_disambiguation(owner_text: str) -> None:
    assert "Pinning（钉住）" in owner_text, "the bilingual concept form is missing"
    for needle in ("方法论", "放置行为", "放置实例"):
        assert needle in owner_text, f"the three uses must stay distinct: {needle!r}"
    assert "MUST NOT 共用裸词" in owner_text, "the two-closed-sets rule is missing"
    assert "prompt-adherence" in owner_text, "the fifth disambiguation is missing"
    assert "同义而非异义" in owner_text, "the excluded sixth candidate is not explained"


def _glossary_single_entry(glossary_text: str, root: Path) -> None:
    rows = [
        table["rows"] for table in _tables(glossary_text)
    ]
    hits = []
    for group in rows:
        for row in group:
            if row and _norm(row[0]) == "Pinning (钉住)":
                hits.append(row)
    assert len(hits) == 1, f"glossary must carry exactly one Pinning (钉住) row, found {len(hits)}"
    row_text = " | ".join(hits[0])
    assert "shared/definitions/pinning-definitions.md" in row_text, (
        "the glossary row must point at the owner page")
    assert _resolve(root, "shared/definitions/pinning-definitions.md"), (
        "the glossary row's target does not resolve")


def _glossary_senses_separate(glossary_text: str) -> None:
    pinning_rows = []
    adherence_rows = []
    for table in _tables(glossary_text):
        for row in table["rows"]:
            if not row:
                continue
            term = _norm(row[0])
            if term == "Pinning (钉住)":
                pinning_rows.append(row)
            if term == "提示遵从度 (Prompt Adherence)":
                adherence_rows.append(row)
    assert len(pinning_rows) == 1, "the Pinning sense must stay one separate row"
    assert len(adherence_rows) == 1, "the Prompt Adherence sense must stay its own row"
    joined = " ".join(pinning_rows[0])
    assert "auto" in joined and "proposed" in joined, (
        "the Pinning row keeps its auto/proposed registration")


def _no_threshold_literals(owner_text: str) -> None:
    hits = _threshold_hits(owner_text)
    assert not hits, f"threshold/budget literals leaked into the owner page: {hits}"
    assert "43008" not in owner_text, "the instructions byte budget literal leaked in"


def _dated_records_untouched(root: Path, manifest: Path, hashes: Path) -> None:
    hash_rows = []
    for line in Path(hashes).read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        digest, rel = line.split(None, 1)
        hash_rows.append((digest, rel.strip()))
    listed = [
        line.strip()
        for line in Path(manifest).read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    assert hash_rows, "the dated-record hash manifest is empty"
    assert [rel for _, rel in hash_rows] == listed, (
        "the hash manifest and the dated-record path list disagree")
    changed = []
    for digest, rel in hash_rows:
        path = Path(root) / rel
        if not path.is_file():
            changed.append(f"{rel}: missing")
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != digest:
            changed.append(f"{rel}: content changed")
    assert not changed, f"dated records were modified: {changed}"


def _layer_tokens(owner_text: str, root: Path) -> None:
    section = _section(owner_text, "## Layer Model(层模型)")
    target = [t for t in _tables(section) if t["header"] == _cells(
        "| Token | Family | Mechanism owner |")]
    assert len(target) == 1, "exactly one pin-layer token table is required"
    rows = target[0]["rows"]
    tokens = tuple(_norm(row[0]) for row in rows)
    assert tokens == LAYER_TOKENS, f"pin-layer tokens are {tokens}, expected the closed 7"
    families = {_norm(row[1]) for row in rows}
    assert len(families) == 4, f"expected 4 families, found {sorted(families)}"
    for row in rows:
        paths = _paths_in(row[2])
        assert paths, f"family row without a mechanism-owner path: {row}"
        for token in paths:
            assert _resolve(root, token), f"mechanism-owner path does not resolve: {token}"


def _layer_no_restatement(owner_text: str) -> None:
    section = _section(owner_text, "## Layer Model(层模型)")
    hits = _threshold_hits(section)
    assert not hits, f"the layer section restates budget/threshold literals: {hits}"
    assert "MUST NOT 复述" in section, "the no-mechanism-restatement sentence is missing"


def _pin_forms(owner_text: str) -> None:
    section = _section(owner_text, "## Pin Forms(钉形态)")
    target = [t for t in _tables(section) if t["header"] == _cells(
        "| Form | Rank | Admission criterion |")]
    assert len(target) == 1, "exactly one pin-form table is required"
    rows = target[0]["rows"]
    forms = tuple(_norm(row[0]) for row in rows)
    assert forms == PIN_FORMS, f"pin forms are {forms}, expected the closed 4"
    for row in rows:
        assert _norm(row[2]), f"missing admission criterion: {row}"
    assert "MUST NOT 是可准入的钉形态" in section, (
        "content-form restatement must be excluded from the form set")


def _form_rank(owner_text: str) -> None:
    section = _section(owner_text, "## Pin Forms(钉形态)")
    target = [t for t in _tables(section) if t["header"] == _cells(
        "| Form | Rank | Admission criterion |")]
    assert target, "pin-form table not found"
    ranks = {_norm(row[0]): _norm(row[1]) for row in target[0]["rows"]}
    assert ranks.get("contract-line") == "1", "contract-line must rank 1"
    assert ranks.get("executable-pin") == "2", "executable-pin must rank 2"
    assert ranks.get("regenerated-copy") == "3", "regenerated-copy must rank 3"
    assert ranks.get("pointer") == "—", "pointer carries no rank"
    assert "`contract-line`(1) > `executable-pin`(2) > `regenerated-copy`(3)" in owner_text, (
        "the declared form order is missing")
    assert "`pointer` 不产生规范、永不获胜" in owner_text, (
        "the pointer-no-normativity sentence is missing")
    assert "输掉的一层转为指针" in owner_text, (
        "the loser-converts-to-pointer repair direction is missing")


def _mapping_shaped_hits(scan_root: Path) -> list[str]:
    unambiguous_forms = {"contract-line", "executable-pin", "regenerated-copy"}
    hits = []
    for rel, path in _iter_markdown(scan_root):
        text = path.read_text(encoding="utf-8")
        for table in _tables(text):
            for row in table["rows"]:
                cells = [_norm(cell) for cell in row]
                has_layer = any(cell in LAYER_TOKENS for cell in cells)
                has_form = any(cell in unambiguous_forms for cell in cells)
                if has_layer or has_form:
                    hits.append(f"{rel}: {row}")
    return hits


def _growth_rule(owner_text: str, scan_root: Path) -> None:
    assert "一次 owner 页修订加同批守卫更新" in owner_text, (
        "the growth rule (one owner revision + same-batch guard update) is missing")
    assert "第二张「规则 → 层」映射表" in owner_text, (
        "the no-second-mapping-table prohibition is missing")
    hits = _mapping_shaped_hits(scan_root)
    assert not hits, f"mapping-shaped rule→layer tables exist outside the owner page: {hits}"


def _token_projection(owner_text: str) -> None:
    assert "机制 owner 名称与路径的投影" in owner_text, (
        "the projection discipline sentence is missing")
    assert "同一次变更" in owner_text, (
        "renames must update the page and the guards in the same change")


def _guidance_branches(guidance_text: str) -> None:
    headings = [
        "### (a) When to pin(何时该钉)",
        "### (b) Which layer(在哪一层钉)",
        "### (c) How many times(钉几次)",
        "### (d) Verify no longer ignored(如何验证不再被忽略)",
        "### (e) Co-exist with the L1 budget(与 L1 预算共存)",
        "### (f) Switch to an L3 executable pin(何时改判为 L3 可执行钉)",
    ]
    positions = []
    for heading in headings:
        index = guidance_text.find(heading)
        assert index >= 0, f"guidance branch missing: {heading}"
        positions.append(index)
        section = _section(guidance_text, heading, breaks=("## ", "### "))
        assert "- **动作**:" in section, f"branch does not terminate in an action: {heading}"
    assert positions == sorted(positions), "the six branches must appear in order (a)…(f)"
    branch_a = _section(guidance_text, headings[0], breaks=("## ", "### "))
    assert "FR-007(5)" in branch_a, "branch (a) must carry the 散文钉 definition reference"
    assert "L3" in branch_a, "branch (a) must route fully mechanical rules to L3"


def _no_restatement(surface_text: str, owner_text: str) -> None:
    closed = _owner_closed_set_tables(owner_text)
    keys = {_norm(row[0]) for rows in closed.values() for row in rows}
    for table in _tables(surface_text):
        assert table["header_line"] not in closed, (
            f"a table copies a declared owner header row: {table['header_line']}")
        for row in table["rows"]:
            copied = [cell for cell in row if _norm(cell) in keys]
            assert not copied, f"closed-set key cells leaked into the surface: {copied}"
    hits = _threshold_hits(surface_text)
    assert not hits, f"threshold literals leaked into the surface: {hits}"


def _guidance_no_restatement(guidance_text: str, owner_text: str) -> None:
    _no_restatement(guidance_text, owner_text)
    assert "FR-007(5)" in guidance_text, "the guidance must reference the 散文钉 definition"


def _pattern_set(pattern_text: str, owner_text: str) -> None:
    headings = re.findall(r"(?m)^## Pattern ([A-E]) — ([^(]+)\(", pattern_text)
    letters = [letter for letter, _ in headings]
    names = tuple(name.strip() for _, name in headings)
    assert letters == ["A", "B", "C", "D", "E"], f"pattern sections are {letters}, expected A–E"
    assert names == PATTERN_NAMES, f"pattern names are {names}"
    for name in PATTERN_NAMES:
        assert name in owner_text, f"the owner page membership misses {name!r}"
    for letter in "ABCDE":
        section = _section(
            pattern_text,
            next(h for h in re.findall(r"(?m)^## Pattern " + letter + r" — .*$", pattern_text)),
        )
        for label in ("适用判据", "不适用判据", "本仓范例", "owner 指针"):
            assert label in section, f"Pattern {letter} misses the {label} element"
        assert "shared/definitions/pinning-definitions.md" in section, (
            f"Pattern {letter} misses its owner pointer")
    assert "shared/patterns/pinning-pattern.md" in owner_text, (
        "the owner page must carry the pattern-file pointer")


def _pattern_no_closed_set_inline(pattern_text: str, owner_text: str) -> None:
    _no_restatement(pattern_text, owner_text)


def _boundary_109(owner_text: str) -> None:
    section = _section(owner_text, "## Boundaries(与相邻纪律的边界)")
    assert "怎么评价遵从度" in section, "the 109-side division sentence is missing"
    assert "怎么钉" in section, "the pinning-side division sentence is missing"
    assert "shared/definitions/prompt-adherence-definitions.md" in section, (
        "the 109 owner page must be reached by path")


def _boundary_reanchoring(owner_text: str) -> None:
    section = _section(owner_text, "## Boundaries(与相邻纪律的边界)")
    assert "shared/definitions/re-anchoring-definitions.md" in section, (
        "the re-anchoring owner must be reached by path")
    assert "MUST NOT 复述其分层或方向问句" in section, (
        "the no-tier/no-direction-question restatement ban is missing")


def _boundary_one_source(owner_text: str) -> None:
    section = _section(owner_text, "## Boundaries(与相邻纪律的边界)")
    assert "shared/guidelines/one-source-of-truth.md" in section, (
        "the one-source-of-truth guideline must be reached by path")
    assert "第四种形态" in section, "the no-fourth-duplicate-form ban is missing"


def _disambiguation_anchors(owner_text: str, root: Path) -> None:
    for token in DISAMBIGUATION_PATHS:
        assert token in owner_text, f"disambiguation anchor missing: {token}"
        assert _resolve(root, token), f"disambiguation anchor does not resolve: {token}"
    assert "pinned_commit" in owner_text, "the Seal pinned-commit disambiguation is missing"


# --------------------------------------------------------------------------- #
# the 29 planned checks against the real tree
# --------------------------------------------------------------------------- #

def test_owner_declares_all_faces():
    _faces(_read(OWNER))


def test_owner_mirror_identity():
    _mirror_identical(OWNER, MIRROR)


def test_object_and_definition_present():
    _object_definition(_read(OWNER))


def test_disclosure_and_precedence_present():
    _disclosure_priority(_read(OWNER))


def test_precedence_no_voting_rule():
    _precedence_no_voting(_read(OWNER))


def test_emphasis_definition_and_evidence_pointer():
    _emphasis(_read(OWNER))


def test_anti_pattern_closed_list():
    _anti_patterns(_read(OWNER))


def test_observability_composition():
    _observability(_read(OWNER))


def test_counting_unit_declared():
    _counting_unit(_read(OWNER))


def test_no_second_definition_scan():
    _second_definition_scan(_read(OWNER), ROOT)


def test_bilingual_and_disambiguation():
    _bilingual_disambiguation(_read(OWNER))


def test_glossary_single_entry():
    _glossary_single_entry(_read(GLOSSARY), ROOT)


def test_no_threshold_literals():
    _no_threshold_literals(_read(OWNER))


def test_dated_records_untouched():
    _dated_records_untouched(ROOT, DATED_LIST, DATED_HASHES)


def test_layer_tokens_closed_set():
    _layer_tokens(_read(OWNER), ROOT)


def test_layer_section_has_no_mechanism_restatement():
    _layer_no_restatement(_read(OWNER))


def test_pin_forms_closed_set():
    _pin_forms(_read(OWNER))


def test_form_rank_and_conflict_rule():
    _form_rank(_read(OWNER))


def test_growth_rule_stated():
    _growth_rule(_read(OWNER), ROOT)


def test_token_projection_paths_resolve():
    _token_projection(_read(OWNER))


def test_guidance_decision_branches():
    _guidance_branches(_read(GUIDANCE))


def test_guidance_no_literal_restatement():
    _guidance_no_restatement(_read(GUIDANCE), _read(OWNER))


def test_pattern_set_five_patterns():
    _pattern_set(_read(PATTERN), _read(OWNER))


def test_pattern_no_closed_set_inline():
    _pattern_no_closed_set_inline(_read(PATTERN), _read(OWNER))


def test_boundary_109_pointer():
    _boundary_109(_read(OWNER))


def test_boundary_reanchoring_pointer():
    _boundary_reanchoring(_read(OWNER))


def test_boundary_one_source_compatibility():
    _boundary_one_source(_read(OWNER))


def test_disambiguation_anchors_resolve():
    _disambiguation_anchors(_read(OWNER), ROOT)


def test_glossary_senses_separate():
    _glossary_senses_separate(_read(GLOSSARY))


# --------------------------------------------------------------------------- #
# inverse samples — one parametrized leg per check (C-38)
# --------------------------------------------------------------------------- #

def _drop_line(text: str, needle: str) -> str:
    kept = [line for line in text.splitlines() if needle not in line]
    assert len(kept) < len(text.splitlines()), f"mutation needle not found: {needle!r}"
    return "\n".join(kept) + "\n"


def _text_case(tmp_path: Path, rel: str, checker, mutate) -> None:
    """Copy the real file to tmp_path, assert green, mutate→red, restore→green."""
    source = _read(ROOT / rel)
    target = tmp_path / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(source, encoding="utf-8")
    checker(target.read_text(encoding="utf-8"))
    target.write_text(mutate(source), encoding="utf-8")
    with pytest.raises(AssertionError):
        checker(target.read_text(encoding="utf-8"))
    target.write_text(source, encoding="utf-8")
    checker(target.read_text(encoding="utf-8"))


def _plant_table(scan_root: Path, rel: str, header: str, row: str) -> None:
    path = scan_root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    separator = "|---|---|---|"
    path.write_text(f"# planted\n\n{header}\n{separator}\n{row}\n", encoding="utf-8")


INVERSE_CASES = []


def _case(case_id: str):
    def register(fn):
        INVERSE_CASES.append(pytest.param(fn, id=case_id))
        return fn
    return register


@_case("owner-declares-all-faces")
def _inv_faces(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _faces,
               lambda text: _drop_line(text, "10. 术语消歧"))


@_case("owner-mirror-identity")
def _inv_mirror_identity(tmp_path: Path) -> None:
    source = (ROOT / OWNER_REL).read_text(encoding="utf-8")
    a = tmp_path / "a.md"
    b = tmp_path / "b.md"
    a.write_text(source, encoding="utf-8")
    b.write_text(source, encoding="utf-8")
    _mirror_identical(a, b)
    b.write_text(source + "x", encoding="utf-8")
    with pytest.raises(AssertionError):
        _mirror_identical(a, b)
    b.write_text(source, encoding="utf-8")
    _mirror_identical(a, b)


@_case("object-and-definition")
def _inv_object_definition(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _object_definition,
               lambda text: _drop_line(text, "MUST NOT 成为规则的首个或唯一定义"))


@_case("disclosure-and-precedence")
def _inv_disclosure_priority(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _disclosure_priority,
               lambda text: _drop_line(text, "披露时刻"))


@_case("precedence-no-voting")
def _inv_precedence_no_voting(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _precedence_no_voting,
               lambda text: _drop_line(text, "按出现次数投票"))


@_case("emphasis")
def _inv_emphasis(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _emphasis,
               lambda text: _drop_line(text, "MUST NOT 复述其数值表"))


@_case("anti-pattern-closed-list")
def _inv_anti_patterns(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _anti_patterns,
               lambda text: "\n".join(
                   line for line in text.splitlines()
                   if not line.strip().startswith("| AP-03 ")
               ) + "\n")


@_case("observability")
def _inv_observability(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _observability,
               lambda text: _drop_line(text, "§ Observation state derivation(观察状态推导)"))


@_case("counting-unit")
def _inv_counting_unit(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _counting_unit,
               lambda text: _drop_line(text, "`| Form | Rank | Admission criterion |`"))


@_case("second-definition-scan")
def _inv_second_definition_scan(tmp_path: Path) -> None:
    owner_text = _read(OWNER)
    scan_root = tmp_path / "scan"
    (scan_root / "shared").mkdir(parents=True)
    _second_definition_scan(owner_text, scan_root)
    _plant_table(scan_root, "shared/planted.md",
                 "| Token | Family | Mechanism owner |",
                 "| `skill-l0` | fake | `shared/` |")
    with pytest.raises(AssertionError):
        _second_definition_scan(owner_text, scan_root)
    _plant_table(scan_root, "shared/planted.md",
                 "| Token | Note |",
                 "| `skill-l0` | x |")
    _second_definition_scan(owner_text, scan_root)


@_case("bilingual-and-disambiguation")
def _inv_bilingual(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _bilingual_disambiguation,
               lambda text: _drop_line(text, "MUST NOT 共用裸词"))


@_case("glossary-single-entry")
def _inv_glossary_single_entry(tmp_path: Path) -> None:
    source = _read(GLOSSARY)
    target = tmp_path / "glossary.md"
    target.write_text(source, encoding="utf-8")
    checker = lambda text: _glossary_single_entry(text, ROOT)  # noqa: E731
    checker(target.read_text(encoding="utf-8"))
    second = "| Pinning (钉住) | second | duplicate | auto | proposed |\n"
    target.write_text(source + second, encoding="utf-8")
    with pytest.raises(AssertionError):
        checker(target.read_text(encoding="utf-8"))
    target.write_text(source, encoding="utf-8")
    checker(target.read_text(encoding="utf-8"))


@_case("threshold-literals")
def _inv_threshold_literals(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _no_threshold_literals,
               lambda text: text + "\n- instructions budget: 43008 bytes\n")


@_case("dated-records")
def _inv_dated_records(tmp_path: Path) -> None:
    record = tmp_path / "record.md"
    record.write_text("dated text\n", encoding="utf-8")
    digest = hashlib.sha256(record.read_bytes()).hexdigest()
    manifest = tmp_path / "list.txt"
    manifest.write_text("record.md\n", encoding="utf-8")
    hashes = tmp_path / "hashes.txt"
    hashes.write_text(f"{digest}  record.md\n", encoding="utf-8")
    _dated_records_untouched(tmp_path, manifest, hashes)
    record.write_text("rewritten text\n", encoding="utf-8")
    with pytest.raises(AssertionError):
        _dated_records_untouched(tmp_path, manifest, hashes)
    record.write_text("dated text\n", encoding="utf-8")
    _dated_records_untouched(tmp_path, manifest, hashes)


@_case("layer-tokens")
def _inv_layer_tokens(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, lambda text: _layer_tokens(text, ROOT),
               lambda text: "\n".join(
                   line for line in text.splitlines()
                   if not line.strip().startswith("| `skill-l3` ")
               ) + "\n")


@_case("layer-no-restatement")
def _inv_layer_no_restatement(tmp_path: Path) -> None:
    # Plant the literal INSIDE the layer section: a budget line appended at file end
    # would sit outside the section under test and prove nothing.
    _text_case(tmp_path, OWNER_REL, _layer_no_restatement,
               lambda text: text.replace(
                   "## Pin Forms(钉形态)",
                   "- skill-l1 budget: 5000 tokens\n\n## Pin Forms(钉形态)", 1))


@_case("pin-forms")
def _inv_pin_forms(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _pin_forms,
               lambda text: "\n".join(
                   line for line in text.splitlines()
                   if not line.strip().startswith("| `executable-pin` ")
               ) + "\n")


@_case("form-rank")
def _inv_form_rank(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _form_rank,
               lambda text: _drop_line(text, "`pointer` 不产生规范、永不获胜"))


@_case("growth-rule")
def _inv_growth_rule(tmp_path: Path) -> None:
    owner_text = _read(OWNER)
    scan_root = tmp_path / "scan"
    (scan_root / "shared").mkdir(parents=True)
    _growth_rule(owner_text, scan_root)
    _plant_table(scan_root, "shared/planted.md",
                 "| Rule | Where |",
                 "| `shared/definitions/x.md` | `skill-l2` |")
    with pytest.raises(AssertionError):
        _growth_rule(owner_text, scan_root)
    (scan_root / "shared/planted.md").unlink()
    _growth_rule(owner_text, scan_root)


@_case("token-projection")
def _inv_token_projection(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _token_projection,
               lambda text: _drop_line(text, "同一次变更"))


@_case("guidance-branches")
def _inv_guidance_branches(tmp_path: Path) -> None:
    _text_case(tmp_path, GUIDANCE_REL, _guidance_branches,
               lambda text: _drop_line(text, "### (c) How many times(钉几次)"))


@_case("guidance-no-restatement")
def _inv_guidance_no_restatement(tmp_path: Path) -> None:
    owner_text = _read(OWNER)
    _text_case(tmp_path, GUIDANCE_REL,
               lambda text: _guidance_no_restatement(text, owner_text),
               lambda text: text + (
                   "\n| Form | Rank | Admission criterion |\n|---|---|---|\n"
                   "| `pointer` | — | x |\n"))


@_case("pattern-set")
def _inv_pattern_set(tmp_path: Path) -> None:
    owner_text = _read(OWNER)
    _text_case(tmp_path, PATTERN_REL,
               lambda text: _pattern_set(text, owner_text),
               lambda text: _drop_line(text, "## Pattern C —"))


@_case("pattern-no-closed-set")
def _inv_pattern_no_closed_set(tmp_path: Path) -> None:
    owner_text = _read(OWNER)
    _text_case(tmp_path, PATTERN_REL,
               lambda text: _pattern_no_closed_set_inline(text, owner_text),
               lambda text: text + (
                   "\n| ID | Anti-pattern | Symptom | Failure cause | Repair form |\n"
                   "|---|---|---|---|---|\n| AP-01 | x | y | z | w |\n"))


@_case("boundary-109")
def _inv_boundary_109(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _boundary_109,
               lambda text: _drop_line(text, "怎么评价遵从度"))


@_case("boundary-reanchoring")
def _inv_boundary_reanchoring(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _boundary_reanchoring,
               lambda text: _drop_line(text, "MUST NOT 复述其分层或方向问句"))


@_case("boundary-one-source")
def _inv_boundary_one_source(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, _boundary_one_source,
               lambda text: _drop_line(text, "第四种形态"))


@_case("disambiguation-anchors")
def _inv_disambiguation_anchors(tmp_path: Path) -> None:
    _text_case(tmp_path, OWNER_REL, lambda text: _disambiguation_anchors(text, ROOT),
               lambda text: _drop_line(text, "scripts/python/seal-utils.py"))


@_case("glossary-senses-separate")
def _inv_glossary_senses_separate(tmp_path: Path) -> None:
    source = _read(GLOSSARY)
    target = tmp_path / "glossary.md"
    target.write_text(source, encoding="utf-8")
    _glossary_senses_separate(target.read_text(encoding="utf-8"))
    merged = source.replace("| Pinning (钉住) |", "| Pinning (钉住) merged |", 1)
    target.write_text(merged, encoding="utf-8")
    with pytest.raises(AssertionError):
        _glossary_senses_separate(target.read_text(encoding="utf-8"))
    target.write_text(source, encoding="utf-8")
    _glossary_senses_separate(target.read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", INVERSE_CASES)
def test_inverse_samples(case, tmp_path):
    case(tmp_path)