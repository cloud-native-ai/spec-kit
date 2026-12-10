"""Contract guard: the Commission Fidelity owner page and its pending-landing draft (Feature 123).

Covers C-01…C-06 (principle-and-owner), C-07…C-16 (ledger-and-classes),
C-17…C-19 (mapping, the owner-page side) and C-20…C-23 (contract-test) as one
structural guard over exactly eighteen test functions (contract-test.contract.md
§ 断言分布). Every check is a callable over explicit inputs parsed from the two
documents; the inverse-sample legs copy the document text into ``tmp_path``,
break one structural face, assert the check turns red, restore the input and
assert green again — sensitivities of the parsers, never red-first claims about
the production tree. Test logic writes nothing inside the repository tree; the
only file writes are the ``tmp_path`` copies.

Test-side expectation sets (field names, value domains, class names, contact
paths, obligation labels) are the test pins permitted by Constitution XIV; the
member lists as *read entries* are parsed from the owner document itself.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/commission-fidelity-definitions.md"
MIRROR_REL = ".specify/shared/definitions/commission-fidelity-definitions.md"
SPEC_REL = ".specify/specs/123-commission-fidelity/requirements.md"
OWNER = ROOT / OWNER_REL
MIRROR = ROOT / MIRROR_REL
SPEC = ROOT / SPEC_REL

DRAFT_HEADING = "## 待落位原则草案：XXV. Commission Fidelity（委托保真）"
PRINCIPLE_NAME = "Commission Fidelity（委托保真）"
OWNER_PATH_TOKEN = "shared/definitions/commission-fidelity-definitions.md"

SECTION_HEADINGS = (
    "## 1. 规范载体（Canonical Carrier）",
    "## 2. 台账字段封闭集（Fidelity ledger field closed set）",
    "## 3. 要件四类成员与判别程序（Load-bearing classes and discriminator）",
    "## 4. 回译程序（Back-Translation Procedure）",
    "## 5. 适用面映射（Applicability Mapping）",
)

FIELD_TABLE_HEADER = "| 字段 | 语义 | 必填条件 |"
MAPPING_TABLE_HEADER = "| 接触点 | 路径引用 | 欠/不欠 | 判据 |"

LEDGER_FIELDS = ("source_span", "kind", "target_span", "disposition", "reason")
KIND_DOMAIN = ("carried", "renamed", "dropped")
DISPOSITION_DOMAIN = ("deferred", "excluded-with-reason", "asked")

OBLIGATION_LABELS = (
    "原文即准（The original is canonical）",
    "保真台账（Fidelity ledger）",
    "要件四类（Load-bearing classes）",
    "回译校验（Back-translation check）",
    "两跳同规（Both hops, one discipline）",
    "边界与执行形态",
)
RATIONALE_CONCLUSION = "以更窄的范围正确地做错的事"

CLASS_NAMES = ("范围量词", "质量约束", "受众与受益", "情态与顺序")
CONTACT_PATH_LITERALS = (
    "skills/internal/run-agent/SKILL.md",
    "skills/external/sdd-loop-driver/references/stage-prompts.md",
    "skills/internal/create-plan/SKILL.md",
    "skills/internal/create-tasks/SKILL.md",
    "skills/internal/create-requirements/SKILL.md",
    "skills/internal/review-feature-quality/SKILL.md",
)
REVIEW_COMMAND_SURFACE = "templates/commands/review.md"
READING_DOMAIN = ("欠台账", "不欠")

ROMAN_TOKEN = re.compile(r"\b[IVXLCDM]{1,8}\b")
ROMAN_NUMERAL = re.compile(
    r"M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})")
ROMAN_WHITELIST = frozenset({"ID", "CLI", "XML", "MD"})
ARABIC_25 = re.compile(r"(?<![0-9A-Za-z])25(?![0-9A-Za-z])")
MERGE_BAN = re.compile(r"MUST NOT\s*被?合并|不得合并")


# --------------------------------------------------------------------------- #
# parsing helpers (shared by the checks and their inverse samples)
# --------------------------------------------------------------------------- #

def _read(path: Path) -> str:
    assert Path(path).is_file(), f"missing file: {path}"
    return Path(path).read_text(encoding="utf-8")


def _cells(line: str) -> list:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _norm(cell: str) -> str:
    return cell.strip().strip("`").strip("*").strip()


def _tables(text: str) -> list:
    """Every markdown table in ``text`` as {header_line, header, rows}."""
    lines = text.splitlines()
    out = []
    sep = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
    i = 0
    while i < len(lines) - 1:
        line = lines[i]
        if line.strip().startswith("|") and sep.match(lines[i + 1]):
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append(_cells(lines[j]))
                j += 1
            out.append({"header_line": line.strip(), "header": _cells(line), "rows": rows})
            i = j
        else:
            i += 1
    return out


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


def _numbered_sections(section_text: str, label: str) -> list:
    """``### <label> N：<name>`` subsections as [(n, name, body_text)]."""
    pattern = re.compile(r"^### " + re.escape(label) + r" (\d+)：(.*)$")
    lines = section_text.splitlines()
    out = []
    index = 0
    while index < len(lines):
        match = pattern.match(lines[index].strip())
        if not match:
            index += 1
            continue
        body = []
        for follower in lines[index + 1:]:
            if follower.startswith("## ") or follower.startswith("### "):
                break
            body.append(follower)
        out.append((int(match.group(1)), match.group(2).strip(), "\n".join(body)))
        index += 1
    return out


def _ledger_rows(section_text: str) -> list:
    tables = [t for t in _tables(section_text) if t["header_line"] == FIELD_TABLE_HEADER]
    assert len(tables) == 1, (
        f"exactly one ledger table with header {FIELD_TABLE_HEADER!r} required, found {len(tables)}")
    rows = []
    for row in tables[0]["rows"]:
        assert len(row) == 3, f"ledger row must carry exactly three cells: {row}"
        rows.append((_norm(row[0]), row[1].strip(), row[2].strip()))
    return rows


def _domain_values(section_text: str, field: str) -> tuple:
    prefix = f"`{field}` 取值域（恰三值）："
    hits = []
    for raw in section_text.splitlines():
        line = raw.strip().lstrip("-*").strip()
        if line.startswith(prefix):
            hits.append(tuple(re.findall(r"`([^`]+)`", line[len(prefix):])))
    assert len(hits) == 1, (
        f"exactly one '{field}' value-domain declaration required, found {len(hits)}")
    return hits[0]


def _mapping_rows(section_text: str) -> list:
    tables = [t for t in _tables(section_text) if t["header_line"] == MAPPING_TABLE_HEADER]
    assert len(tables) == 1, (
        f"exactly one mapping table with header {MAPPING_TABLE_HEADER!r} required, found {len(tables)}")
    return tables[0]["rows"]


def _obligation_labels(draft_text: str) -> list:
    labels = []
    for line in draft_text.splitlines():
        match = re.match(r"^- \*\*(.+?)\*\*：", line.strip())
        if match:
            labels.append(match.group(1))
    return labels


# --------------------------------------------------------------------------- #
# mutation helpers (inverse-sample legs; operate on copies kept in tmp_path)
# --------------------------------------------------------------------------- #

def _mutation_red_then_green(tmp_path: Path, text: str, mutant: str, check) -> None:
    variant = Path(tmp_path) / "mutant.md"
    variant.write_text(mutant, encoding="utf-8")
    with pytest.raises(AssertionError):
        check(_read(variant))
    variant.write_text(text, encoding="utf-8")
    check(_read(variant))


def _drop_line_starting(text: str, prefix: str) -> str:
    out = []
    dropped = False
    for line in text.splitlines():
        if not dropped and line.strip().startswith(prefix):
            dropped = True
            continue
        out.append(line)
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def _duplicate_line_starting(text: str, prefix: str) -> str:
    out = []
    duplicated = False
    for line in text.splitlines():
        out.append(line)
        if not duplicated and line.strip().startswith(prefix):
            out.append(line)
            duplicated = True
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def _insert_after_anchor(text: str, anchor: str, new_line: str, offset: int = 1) -> str:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == anchor:
            lines.insert(index + offset, new_line)
            return "\n".join(lines) + ("\n" if text.endswith("\n") else "")
    return text


def _drop_after_anchor(text: str, anchor: str, offset: int = 2) -> str:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == anchor:
            del lines[index + offset]
            return "\n".join(lines) + ("\n" if text.endswith("\n") else "")
    return text


def _append_cell_after_anchor(text: str, anchor: str, offset: int = 2) -> str:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == anchor:
            target = index + offset
            lines[target] = lines[target].rstrip() + " extra |"
            return "\n".join(lines) + ("\n" if text.endswith("\n") else "")
    return text


# --------------------------------------------------------------------------- #
# checks (each raises AssertionError on the unmodified tree when its face breaks)
# --------------------------------------------------------------------------- #

def _check_five_sections(text: str) -> None:
    headings = [line.strip() for line in text.splitlines() if line.strip().startswith("## ")]
    assert len(headings) == 5, (
        f"owner document must carry exactly five '^## ' sections, found {len(headings)}: {headings}")
    for heading in SECTION_HEADINGS:
        count = sum(1 for line in text.splitlines() if line.strip() == heading)
        assert count == 1, f"section heading {heading!r} must appear exactly once, found {count}"


def _check_mirror(owner_path: Path, mirror_path: Path) -> None:
    assert Path(owner_path).is_file(), f"missing owner document: {owner_path}"
    assert Path(mirror_path).is_file(), f"missing owner mirror: {mirror_path}"
    assert Path(owner_path).read_bytes() == Path(mirror_path).read_bytes(), (
        "framework source and .specify mirror of the owner document are not byte-identical")


def _check_ledger_fields(text: str) -> None:
    rows = _ledger_rows(_section(text, SECTION_HEADINGS[1]))
    assert len(rows) == 5, f"ledger field table must carry exactly five rows, found {len(rows)}"
    fields = [row[0] for row in rows]
    assert len(set(fields)) == 5, f"ledger field names must be distinct, found {fields}"
    assert set(fields) == set(LEDGER_FIELDS), (
        f"ledger field closed set is {sorted(fields)}, expected {sorted(LEDGER_FIELDS)}")
    for name, semantics, condition in rows:
        assert semantics, f"field {name!r} misses its semantics cell"
        assert condition, f"field {name!r} misses its required-condition cell"
    disposition_row = next(row for row in rows if row[0] == "disposition")
    assert "丢弃处置" in disposition_row[1], (
        "the disposition semantics cell must carry the '丢弃处置' qualifier")


def _check_value_domains(text: str) -> None:
    section = _section(text, SECTION_HEADINGS[1])
    kind = _domain_values(section, "kind")
    assert kind == KIND_DOMAIN, f"kind value domain is {kind}, expected {KIND_DOMAIN}"
    disposition = _domain_values(section, "disposition")
    assert disposition == DISPOSITION_DOMAIN, (
        f"disposition value domain is {disposition}, expected {DISPOSITION_DOMAIN}")
    for phrase in (
        "恒必填",
        "具名缺口位",
        "仅在 `kind = dropped` 时必填",
        "在 `kind = renamed` 或 `disposition = excluded-with-reason` 时必填",
    ):
        assert phrase in section, f"required-condition anchor missing: {phrase!r}"


def _check_placement_and_ordering(text: str) -> None:
    section = _section(text, SECTION_HEADINGS[1])
    for anchor in ("转述工件自身", "thinking 摘要", "任务 brief", "派发载荷", "评审记录"):
        assert anchor in section, f"ledger placement anchor missing: {anchor!r}"
    assert "MUST NOT 新建" in section, "the no-new-store prohibition is missing"
    assert "第二状态面" in section, "the second-state-plane prohibition is missing"
    assert "`source_span`" in section, "the ordering rule must be anchored on source_span"
    assert "出现序" in section, "the source-order phrase is missing"
    assert "生命周期" in section, "the carrier-lifecycle sentence is missing"
    assert "不因承载" in section, "the carrier-is-not-the-owner sentence is missing"


def _check_canonical_carrier(text: str) -> None:
    section = _section(text, SECTION_HEADINGS[0])
    assert "session" in section, "the session retention location is missing"
    assert ("task brief" in section) or ("任务 brief" in section), (
        "the task-brief retention location is missing")
    assert "requirements.md" in section and "Input" in section, (
        "the requirements Input carrier is missing")
    assert "内嵌原文块" in section, "the embedded-original-block reference form is missing"
    assert re.search(r"稳定\s*[Ii][Dd]", section), "the stable-id reference form is missing"
    assert "路径锚点" in section, "the path-anchor reference form is missing"
    assert "两跳" in section, "the both-hops coverage sentence is missing from this section"


def _check_load_bearing(text: str) -> None:
    section = _section(text, SECTION_HEADINGS[2])
    items = _numbered_sections(section, "要件")
    numbers = [n for n, _, _ in items]
    assert numbers == [1, 2, 3, 4], (
        f"expected exactly four '### 要件 N：' sections numbered 1..4, found {numbers}")
    heading_names = "、".join(name for _, name, _ in items)
    for class_name in CLASS_NAMES:
        assert class_name in heading_names, (
            f"class {class_name!r} must name its '### 要件 N：' section; headings: {heading_names}")
    for anchor in ("删掉它，交付物会不会变", "会变即要件", "入口 ≠ 范围", "示例 ≠ 全集"):
        assert anchor in section, f"discriminator anchor missing: {anchor!r}"


def _check_class_samples(text: str) -> None:
    section = _section(text, SECTION_HEADINGS[2])
    items = _numbered_sections(section, "要件")
    assert len(items) == 4, f"expected exactly four '### 要件 N：' sections, found {len(items)}"
    for number, name, body in items:
        changes = [ln.strip() for ln in body.splitlines() if ln.strip().startswith("- changes: ")]
        unchanged = [ln.strip() for ln in body.splitlines() if ln.strip().startswith("- unchanged: ")]
        assert len(changes) == 1, (
            f"class {number} ({name}) must carry exactly one '- changes: ' line, found {len(changes)}")
        assert len(unchanged) == 1, (
            f"class {number} ({name}) must carry exactly one '- unchanged: ' line, found {len(unchanged)}")
        assert changes[0][len("- changes: "):].strip(), f"class {number} changes sample is empty"
        assert unchanged[0][len("- unchanged: "):].strip(), f"class {number} unchanged sample is empty"


def _check_terminology_ban(text: str) -> None:
    assert "设计模式" in text, "the user's word 「设计模式」 must be named"
    assert "设计模型" in text, "the user's word 「设计模型」 must be named"
    assert "未经确认" in text, "the pre-confirmation qualifier is missing"
    assert MERGE_BAN.search(text), "the merge prohibition sentence is missing"


def _check_back_translation_steps(text: str) -> None:
    section = _section(text, SECTION_HEADINGS[3])
    steps = _numbered_sections(section, "步骤")
    numbers = [n for n, _, _ in steps]
    assert numbers == [1, 2, 3, 4], (
        f"expected exactly four '### 步骤 N：' sections numbered 1..4, found {numbers}")
    names = {n: name for n, name, _ in steps}
    expected = ((1, ("重建",)), (2, ("diff", "差异")), (3, ("分类",)), (4, ("处置",)))
    for number, alternatives in expected:
        assert any(alt in names[number] for alt in alternatives), (
            f"step {number} name must correspond to one of {alternatives}, got {names[number]!r}")
    for number, name, body in steps:
        for label in ("- 输入：", "- 输出：", "- 判定："):
            present = [ln.strip() for ln in body.splitlines() if ln.strip().startswith(label)]
            assert len(present) == 1, (
                f"step {number} ({name}) must carry exactly one {label!r} line, found {len(present)}")
            assert present[0][len(label):].strip(), (
                f"step {number} ({name}) {label!r} line must be non-empty")


def _check_timing_and_dispositions(text: str) -> None:
    section = _section(text, SECTION_HEADINGS[3])
    assert ("行动之前" in section) or ("行动前" in section), "the pre-action timing phrase is missing"
    for anchor in ("提问", "交互式", "具名裁定", "无人值守", "收尾披露", "静默压缩", "静默丢弃"):
        assert anchor in section, f"timing/disposition anchor missing: {anchor!r}"


def _check_both_hops(text: str) -> None:
    section = _section(text, SECTION_HEADINGS[3])
    assert "两跳同规" in section, "the both-hops phrase is missing from the back-translation section"
    assert "第二跳" in section, "the second-hop clause is missing"
    assert "第一跳已保真" in section, "the first-hop-exemption quote is missing"
    assert "锚点" in section, "the cross-language original-anchor obligation is missing"


def _check_mapping_coverage(text: str) -> None:
    rows = _mapping_rows(_section(text, SECTION_HEADINGS[4]))
    assert len(rows) == 6, (
        f"mapping table must carry exactly six contact-point rows, found {len(rows)}")
    rowwise = [" | ".join(row) for row in rows]
    for path in CONTACT_PATH_LITERALS:
        hosting = [index for index, row_text in enumerate(rowwise) if path in row_text]
        assert len(hosting) == 1, (
            f"contact-point path {path!r} must be locatable in exactly one row, found {len(hosting)}")
    review_row = next(row_text for row_text in rowwise
                      if "skills/internal/review-feature-quality/SKILL.md" in row_text)
    assert REVIEW_COMMAND_SURFACE in review_row, (
        "the review row must name both skills/internal/review-feature-quality/SKILL.md "
        "and templates/commands/review.md")


def _check_mapping_shape(text: str) -> None:
    rows = _mapping_rows(_section(text, SECTION_HEADINGS[4]))
    contacts = []
    for row in rows:
        assert len(row) == 4, f"mapping row must carry exactly four columns: {row}"
        assert all(cell.strip() for cell in row), f"mapping row must fill all four columns: {row}"
        assert row[2].strip() in READING_DOMAIN, (
            f"mapping reading {row[2]!r} is outside the closed set {READING_DOMAIN}")
        contacts.append(row[0].strip())
    assert len(set(contacts)) == len(contacts), f"duplicate contact points: {contacts}"


def _check_draft_obligations(spec_text: str) -> None:
    draft_text = _section(spec_text, DRAFT_HEADING)
    labels = _obligation_labels(draft_text)
    assert len(labels) == 6, (
        f"the draft must carry exactly six bold obligation labels, found {len(labels)}: {labels}")
    for label in OBLIGATION_LABELS:
        assert label in labels, f"obligation label missing from the draft: {label!r}"
    assert "Rationale（案例即证据）" in draft_text, "the Rationale label is missing"
    assert RATIONALE_CONCLUSION in draft_text, (
        "the Rationale conclusion sentence is missing verbatim")


def _check_pointer_consistency(owner_text: str, draft_text: str) -> None:
    assert OWNER_PATH_TOKEN in draft_text, (
        "the pending-landing draft must carry a pointer sentence naming the owner document path")
    assert ("按路径引用" in draft_text) or ("拥有" in draft_text), (
        "the pointer relationship sentence is missing from the draft")
    assert PRINCIPLE_NAME in owner_text, (
        f"the owner document must reference the principle by name {PRINCIPLE_NAME!r}")
    assert "xxv" not in owner_text.lower(), (
        "the owner document must not carry the draft number 'XXV' in any casing")
    for line in owner_text.splitlines():
        if "Commission Fidelity" not in line:
            continue
        assert not ARABIC_25.search(line), (
            f"a principle-name line carries the standalone Arabic numeral 25: {line!r}")
        for token in ROMAN_TOKEN.findall(line):
            if token in ROMAN_WHITELIST:
                continue
            assert ROMAN_NUMERAL.fullmatch(token) is None, (
                f"a principle-name line carries a Roman-numeral numbering token {token!r}: {line!r}")
    assert RATIONALE_CONCLUSION not in owner_text, (
        "the owner document must not restate the Rationale conclusion sentence")
    for label in _obligation_labels(draft_text):
        assert label not in owner_text, (
            f"the owner document must not restate the draft obligation label {label!r}")


def _check_draft_no_tables(spec_text: str) -> None:
    draft_text = _section(spec_text, DRAFT_HEADING)
    table_rows = [line for line in draft_text.splitlines() if line.strip().startswith("|")]
    assert not table_rows, (
        f"the pending-landing draft section must carry zero markdown table rows, "
        f"found {len(table_rows)}")


# --------------------------------------------------------------------------- #
# ledger completeness predicate (pure data; the positive case is its sensitivity
# partner — a predicate that rejects everything fails the positive case, one that
# accepts everything fails the negative branches)
# --------------------------------------------------------------------------- #

def _entry_complete(entry: dict) -> bool:
    if not set(entry) <= set(LEDGER_FIELDS):
        return False
    if not entry.get("source_span") or not entry.get("kind") or not entry.get("target_span"):
        return False
    kind = entry["kind"]
    if kind not in KIND_DOMAIN:
        return False
    if kind == "dropped":
        if entry.get("disposition") not in DISPOSITION_DOMAIN:
            return False
        if entry.get("disposition") == "excluded-with-reason" and not entry.get("reason"):
            return False
    else:
        if "disposition" in entry:
            return False
        if kind == "renamed" and not entry.get("reason"):
            return False
    return True


# --------------------------------------------------------------------------- #
# the eighteen guard functions (contract-test.contract.md § 断言分布)
# --------------------------------------------------------------------------- #

def test_owner_document_five_sections(tmp_path):
    text = _read(OWNER)
    _check_five_sections(text)
    _mutation_red_then_green(
        tmp_path, text,
        text.replace(SECTION_HEADINGS[4], "## 5bis. Extra（Extraneous）", 1),
        _check_five_sections)
    _mutation_red_then_green(
        tmp_path, text,
        text + "\n## 6. Extra（Extraneous）\n",
        _check_five_sections)


def test_owner_mirror_byte_identical(tmp_path):
    _check_mirror(OWNER, MIRROR)
    owner_copy = Path(tmp_path) / "owner.md"
    mirror_copy = Path(tmp_path) / "mirror.md"
    owner_copy.write_bytes(OWNER.read_bytes())
    mirror_copy.write_bytes(MIRROR.read_bytes())
    _check_mirror(owner_copy, mirror_copy)
    mirror_copy.write_bytes(MIRROR.read_bytes() + b"\n")
    with pytest.raises(AssertionError):
        _check_mirror(owner_copy, mirror_copy)
    mirror_copy.write_bytes(MIRROR.read_bytes())
    _check_mirror(owner_copy, mirror_copy)


def test_ledger_field_closed_set(tmp_path):
    text = _read(OWNER)
    _check_ledger_fields(text)
    _mutation_red_then_green(
        tmp_path, text,
        _insert_after_anchor(text, FIELD_TABLE_HEADER, "| `extra_field` | 示例语义 | 示例条件 |", offset=2),
        _check_ledger_fields)


def test_ledger_value_domains_and_required_conditions(tmp_path):
    text = _read(OWNER)
    _check_value_domains(text)
    _mutation_red_then_green(
        tmp_path, text,
        text.replace("`carried`", "`carried-x`"),
        _check_value_domains)
    _mutation_red_then_green(
        tmp_path, text,
        text.replace("恒必填", "必要时填写"),
        _check_value_domains)


def test_ledger_completeness_negative_cases():
    negatives = (
        ("renamed-without-reason",
         {"source_span": "L1", "kind": "renamed", "target_span": "T1"}),
        ("carried-with-disposition",
         {"source_span": "L1", "kind": "carried", "target_span": "T1", "disposition": "asked"}),
        ("kind-out-of-domain",
         {"source_span": "L1", "kind": "translated", "target_span": "T1"}),
        ("missing-source-span",
         {"kind": "carried", "target_span": "T1"}),
        ("missing-kind",
         {"source_span": "L1", "target_span": "T1"}),
        ("carried-missing-target-span",
         {"source_span": "L1", "kind": "carried"}),
        ("renamed-missing-target-span",
         {"source_span": "L1", "kind": "renamed", "reason": "normalized"}),
        ("dropped-missing-target-span",
         {"source_span": "L1", "kind": "dropped", "disposition": "deferred"}),
        ("dropped-missing-disposition",
         {"source_span": "L1", "kind": "dropped", "target_span": "gap: ledger#3"}),
        ("excluded-with-reason-missing-reason",
         {"source_span": "L1", "kind": "dropped", "target_span": "gap: ledger#3",
          "disposition": "excluded-with-reason"}),
        ("disposition-out-of-domain",
         {"source_span": "L1", "kind": "dropped", "target_span": "gap: ledger#3",
          "disposition": "parked"}),
        ("renamed-with-empty-reason",
         {"source_span": "L1", "kind": "renamed", "target_span": "T1", "reason": ""}),
        ("field-outside-closed-set",
         {"source_span": "L1", "kind": "carried", "target_span": "T1", "note": "extra"}),
    )
    for case_id, entry in negatives:
        assert _entry_complete(entry) is False, f"negative case judged complete: {case_id}"
    positive = {"source_span": "L1", "kind": "dropped", "target_span": "gap: ledger#3",
                "disposition": "excluded-with-reason", "reason": "duplicate of L2"}
    assert _entry_complete(positive) is True, "the positive case must be judged complete"


def test_ledger_placement_and_ordering(tmp_path):
    text = _read(OWNER)
    _check_placement_and_ordering(text)
    _mutation_red_then_green(
        tmp_path, text,
        text.replace("生命周期", "存续周期"),
        _check_placement_and_ordering)
    _mutation_red_then_green(
        tmp_path, text,
        text.replace("出现序", "出现"),
        _check_placement_and_ordering)


def test_canonical_carrier_forms(tmp_path):
    text = _read(OWNER)
    _check_canonical_carrier(text)
    _mutation_red_then_green(
        tmp_path, text,
        text.replace("内嵌原文块", "嵌入式原文"),
        _check_canonical_carrier)


def test_load_bearing_classes_and_discriminator(tmp_path):
    text = _read(OWNER)
    _check_load_bearing(text)
    _mutation_red_then_green(
        tmp_path, text,
        text.replace("入口 ≠ 范围", "入口即范围"),
        _check_load_bearing)


def test_class_samples_one_changes_one_unchanged(tmp_path):
    text = _read(OWNER)
    _check_class_samples(text)
    _mutation_red_then_green(
        tmp_path, text,
        _duplicate_line_starting(text, "- unchanged: "),
        _check_class_samples)
    _mutation_red_then_green(
        tmp_path, text,
        _drop_line_starting(text, "- changes: "),
        _check_class_samples)


def test_terminology_merge_ban(tmp_path):
    text = _read(OWNER)
    _check_terminology_ban(text)
    _mutation_red_then_green(
        tmp_path, text,
        MERGE_BAN.sub("允许合并", text),
        _check_terminology_ban)


def test_back_translation_four_steps(tmp_path):
    text = _read(OWNER)
    _check_back_translation_steps(text)
    _mutation_red_then_green(
        tmp_path, text,
        _drop_line_starting(text, "- 判定："),
        _check_back_translation_steps)


def test_back_translation_timing_and_dispositions(tmp_path):
    text = _read(OWNER)
    _check_timing_and_dispositions(text)
    _mutation_red_then_green(
        tmp_path, text,
        text.replace("静默丢弃", "静默归档"),
        _check_timing_and_dispositions)


def test_both_hops_anchor_obligation(tmp_path):
    text = _read(OWNER)
    _check_both_hops(text)
    _mutation_red_then_green(
        tmp_path, text,
        text.replace("第一跳已保真", "第一跳同样保真"),
        _check_both_hops)


def test_mapping_closed_set_coverage(tmp_path):
    text = _read(OWNER)
    _check_mapping_coverage(text)
    _mutation_red_then_green(
        tmp_path, text,
        _drop_after_anchor(text, MAPPING_TABLE_HEADER, offset=2),
        _check_mapping_coverage)


def test_mapping_rows_shape(tmp_path):
    text = _read(OWNER)
    _check_mapping_shape(text)
    _mutation_red_then_green(
        tmp_path, text,
        _append_cell_after_anchor(text, MAPPING_TABLE_HEADER, offset=2),
        _check_mapping_shape)


def test_principle_draft_six_obligations_and_rationale(tmp_path):
    text = _read(SPEC)
    _check_draft_obligations(text)
    _mutation_red_then_green(
        tmp_path, text,
        _drop_line_starting(text, f"- **{OBLIGATION_LABELS[1]}**："),
        _check_draft_obligations)
    _mutation_red_then_green(
        tmp_path, text,
        text.replace(RATIONALE_CONCLUSION, "以更窄的范围做错的事"),
        _check_draft_obligations)


def test_principle_pointer_consistency(tmp_path):
    spec_text = _read(SPEC)
    owner_text = _read(OWNER)
    draft_text = _section(spec_text, DRAFT_HEADING)
    _check_pointer_consistency(owner_text, draft_text)
    variant = Path(tmp_path) / "owner-variant.md"

    def red_on(mutant: str) -> None:
        variant.write_text(mutant, encoding="utf-8")
        with pytest.raises(AssertionError):
            _check_pointer_consistency(_read(variant), draft_text)

    red_on(owner_text + "\n该原则的草案编号为 XXV。\n")
    red_on(owner_text + "\n该原则的草案编号为 xxv。\n")
    red_on(owner_text + f"\n{PRINCIPLE_NAME} 原则 25 的编号待定。\n")
    red_on(owner_text + f"\n{PRINCIPLE_NAME} 草案编号 IV 待定。\n")
    red_on(owner_text + f"\n- **{OBLIGATION_LABELS[1]}**：转述义务标签。\n")
    red_on(owner_text + f"\n{RATIONALE_CONCLUSION}。\n")
    variant.write_text(owner_text, encoding="utf-8")
    _check_pointer_consistency(_read(variant), draft_text)

    benign = owner_text + (
        "\nCommission Fidelity 的 CLI 形态与 MD 文档同规；"
        "MILD 与 LID 一类词不构成罗马数字编号。\n")
    variant.write_text(benign, encoding="utf-8")
    _check_pointer_consistency(_read(variant), draft_text)

    spec_variant = Path(tmp_path) / "spec-variant.md"
    spec_variant.write_text(
        spec_text.replace(OWNER_PATH_TOKEN, "shared/definitions/other-definitions.md"),
        encoding="utf-8")
    with pytest.raises(AssertionError):
        _check_pointer_consistency(owner_text, _section(_read(spec_variant), DRAFT_HEADING))


def test_principle_draft_has_no_field_tables(tmp_path):
    text = _read(SPEC)
    _check_draft_no_tables(text)
    _mutation_red_then_green(
        tmp_path, text,
        _insert_after_anchor(text, DRAFT_HEADING, "| 字段 | 语义 | 必填条件 |", offset=1),
        _check_draft_no_tables)
