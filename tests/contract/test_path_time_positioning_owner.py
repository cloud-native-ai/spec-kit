"""Contract guard: the File Space-Time Coordinate owner page (Feature 137).

Covers `contracts/declaration-and-wiring.contract.md` C-41…C-44:
single concept owner and ownership declaration, preferred bilingual term and
aliases, file-level definition and three-part canonical text form, live-path vs
time-frozen criteria and accepted forms, the 11 fixed H2 chapters, the 14-row
adjacent-concept boundary table, the 14-row framework-surface adoption table,
existing-owner immutability and the no-second-definition-point scan, writing
discipline / client neutrality / no new instructions section, plus a red-green
fixture over a mutated copy of the owner page in ``tmp_path``.

Every check is a function over explicit text/paths; the red fixture mutates a
copy and asserts the check turns red, then restores it.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/path-time-positioning-definitions.md"
MIRROR_REL = ".specify/shared/definitions/path-time-positioning-definitions.md"
FACT_REL = "shared/declarations/facts/path-time-positioning.yaml"
FACT_MIRROR_REL = ".specify/shared/declarations/facts/path-time-positioning.yaml"
OWNER = ROOT / OWNER_REL
MIRROR = ROOT / MIRROR_REL

CHAPTERS = (
    "## Owner Declaration(所有者声明)",
    "## Definition and Components(定义与组成)",
    "## Live Path Reference vs Time-Frozen Reference(活路径引用与时间冻结引用)",
    "## Canonical Form, Segmentation and Escaping(规范形态、切分与转义)",
    "## File-Level Scope and Removed Dimensions(文件级范围与已移除维度)",
    "## Time, Object and Repository Semantics(时间、对象与仓库语义)",
    "## Resolution and Validation Semantics(解析与校验语义)",
    "## Adjacent Concept Boundaries(相邻概念边界)",
    "## Framework Surface Adoption Classification(框架面采用分类)",
    "## Compatibility, Migration and Non-Goals(兼容、迁移与非目标)",
    "## Declarations and Engine Pointers(声明事实与引擎指针)",
)
CANONICAL_TERM = "文件时空坐标(File Space-Time Coordinate)"

# Feature-base (a7fce6aaf) content hashes of the existing owners this feature
# MUST NOT rewrite (C-11 / C-57; the three C-51 workflow files are excluded).
IMMUTABLE_EXISTING_OWNERS = {
    "shared/definitions/pinning-definitions.md": (
        "81aa1b216359f862dd3e79ce4d68627b528ed46bb15a1b0eb2733e3ece8c00ac"
    ),
    "shared/definitions/skill-reference-definitions.md": (
        "379a9a82f2601e1ec77a1b8274ca5f50055d3491cb9f93149d0ecae77a2867cb"
    ),
    "shared/definitions/anchor-definitions.md": (
        "b83f4ed48689a3ee739ffb3ad7fb081387905a2b7ded5626b29cd4ab224488fc"
    ),
    "shared/definitions/goal-definitions.md": (
        "4a5e245522b267894fdb28d1bb4c1735ac7dcade37376cd98cb581f8a462253f"
    ),
    "shared/declarations/facts/journal-format.yaml": (
        "2364369b697921774aec1f66ab543a67daffe581cc70c3995916c85f0a570bcd"
    ),
    "docs/concepts/documentation-model.md": (
        "3cd061b42def3a3ea0bb6d320721006b8ac0ccb0ad6fdc59d86f3a2304829c02"
    ),
    "shared/guidelines/checklist-methodology.md": (
        "a078dced561cc7a4600176a64d27abe1ac1dad6ec942afd2fa7e7176fe51c6dd"
    ),
}

# Independent owner pages carry their own standard `## Owner Declaration(所有者声明)`
# heading; that shared convention is not a second definition point for this concept.
# 2026-12-23: added feature 126's independent analyze-report owner page (registered in
# framework-map; its owner chapter heading is not a path-time concept restatement).
EXISTING_OWNER_DECLARATION_FILES = set(IMMUTABLE_EXISTING_OWNERS) | {
    "shared/definitions/prompt-adherence-definitions.md",
    "shared/definitions/analyze-report-definitions.md",
}

RESULT_CATEGORIES = (
    "resolved", "invalid-locator", "unsafe-path", "revision-unresolvable",
    "path-absent", "not-a-file", "object-missing", "not-a-git-repo", "unreadable",
)
BANNED_CLIENT_NEUTRALITY = (
    re.compile(r"\b(?:req|requirement)\s+\d{3}\b", re.IGNORECASE),
    re.compile(r"\bFeature\s+\d{3}\b"),
    re.compile(r"\.specify/specs/\d{3}-"),
    re.compile(r"\.specify/features/\d{3}"),
)
RETIRED_LITERAL = re.compile(r"\.specify/" + r"memory(?![A-Za-z0-9_-])")
SCAN_ROOTS = ("shared", "skills", "templates", "docs")
SCAN_SUFFIXES = {".md", ".yaml", ".yml", ".py", ".sh", ".json"}


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #

def _read(path: Path) -> str:
    assert path.is_file(), f"missing subject: {path.relative_to(ROOT).as_posix()}"
    return path.read_text(encoding="utf-8")


def _owner_text() -> str:
    return _read(OWNER)


def _cells(line: str):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _tables(section: str):
    lines = section.splitlines()
    sep = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
    out = []
    index = 0
    while index < len(lines) - 1:
        if lines[index].strip().startswith("|") and sep.match(lines[index + 1]):
            header = _cells(lines[index])
            rows = []
            cursor = index + 2
            while cursor < len(lines) and lines[cursor].strip().startswith("|"):
                rows.append(_cells(lines[cursor]))
                cursor += 1
            out.append({"header": header, "rows": rows})
            index = cursor
        else:
            index += 1
    return out


def _chapter_blocks(text: str):
    blocks = []
    current = None
    body = []
    for line in text.splitlines():
        if line.startswith("## "):
            if current is not None:
                blocks.append((current, "\n".join(body)))
            current = line.strip()
            body = []
        elif current is not None:
            body.append(line)
    if current is not None:
        blocks.append((current, "\n".join(body)))
    return blocks


def _section(text: str, heading: str) -> str:
    for name, body in _chapter_blocks(text):
        if name == heading:
            return body
    raise AssertionError(f"missing owner chapter heading: {heading!r}")


def _require(text: str, groups, label: str) -> None:
    """Every (concept, alternatives) group must match at least one alternative."""
    low = text.lower()
    missing = []
    for concept, alternatives in groups:
        if not any(alt.lower() in low for alt in alternatives):
            missing.append(f"{concept} (expected one of {alternatives!r})")
    assert not missing, f"{label}: missing required content: {'; '.join(missing)}"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _check_owner_ownership_and_definition(text: str) -> None:
    assert CHAPTERS[0] in text.splitlines(), f"missing chapter: {CHAPTERS[0]}"
    assert CHAPTERS[1] in text.splitlines(), f"missing chapter: {CHAPTERS[1]}"
    declaration = _section(text, CHAPTERS[0])
    _require(declaration, [
        ("single source of truth", ["single source of truth", "单一真源"]),
        ("pointer-only duty", ["MUST NOT", "不得"]),
        ("other locations reference by path/anchor", ["节锚", "path/anchor", "路径", "anchor"]),
        ("preferred bilingual term in Owner Declaration", [CANONICAL_TERM]),
    ], "Owner Declaration")
    assert OWNER_REL in declaration or "path-time-positioning-definitions.md" in declaration, (
        "Owner Declaration must name the owner document path")

    definition = _section(text, CHAPTERS[1])
    assert CANONICAL_TERM in definition, (
        f"Definition and Components must carry the bilingual canonical term {CANONICAL_TERM!r}")
    _require(definition, [
        ("alias 文件的时空坐标", ["文件的时空坐标"]),
        ("alias 时空坐标", ["时空坐标"]),
        ("alias coordinate", ["coordinate"]),
        ("alias file spacetime coordinate", ["file spacetime coordinate"]),
        ("alias spacetime coordinate", ["spacetime coordinate"]),
        ("alias file coordinate", ["file coordinate"]),
        ("legacy historical name", ["Path-Time Positioning", "文件路径的时空定位"]),
        ("legacy history-only wording", ["历史", "history", "legacy", "仅作"]),
        ("protocol prefix", ["file://"]),
        ("filepath component", ["filepath", "文件路径"]),
        ("Git version identifier", ["hash", "Git", "版本标识"]),
        ("three-part canonical text form", ["三部分", "three parts", "three components"]),
        ("structured two keys", ["{filepath, hash}", "filepath, hash", "两键", "two keys"]),
        ("prefix is not a field", ["不是字段", "not a field", "不参与键集"]),
        ("file-level positioning object", ["文件条目", "file entry", "file entries", "file-level", "文件级"]),
        ("uniform determinism against git object store", ["object store", "object database", "对象库", "git object"]),
        ("no mtime/latest-HEAD guess", ["mtime", "HEAD"]),
        ("removed anchor dimension", ["anchor"]),
        ("removed selector dimension", ["selector"]),
        ("removed content identity dimension", ["content_identity", "content identity", "内容标识"]),
        ("repository identity not embedded", ["repository identity", "仓库身份"]),
        ("not embedded wording", ["not embedded", "never embedded", "不内嵌", "不嵌入"]),
    ], "Definition and Components")
    assert re.search(r"origin\s*=\s*auto", definition), (
        "Definition and Components must record the glossary timing pointer origin=auto")
    assert re.search(r"status\s*=\s*proposed", definition), (
        "Definition and Components must record the glossary timing pointer status=proposed")


def _check_boundary_table(text: str) -> None:
    section = _section(text, CHAPTERS[7])
    candidates = [t for t in _tables(section) if len(t["header"]) == 4]
    assert candidates, "Adjacent Concept Boundaries must carry a four-column table"
    table = max(candidates, key=lambda t: len(t["rows"]))
    rows = table["rows"]
    assert len(rows) == 14, (
        f"adjacent-concept boundary table must have exactly 14 data rows, got {len(rows)}")
    for index, row in enumerate(rows, 1):
        assert len(row) == 4 and all(cell for cell in row), (
            f"boundary table row {index} must be a non-empty four-cell row: {row!r}")
        classification = row[1].lower()
        assert ("否" in row[1]) or ("no" in classification), (
            f"boundary table row {index} classification must state the concept is not "
            f"file space-time coordinate: {row[1]!r}")

    joined = "\n".join(" | ".join(row) for row in rows)
    _require(joined, [
        ("plain path / Markdown link / docs Source pointer", ["Source:", "Markdown", "普通文件路径"]),
        ("path#Heading pinning locator", ["path#Heading", "pinning"]),
        ("path:line", ["path:line"]),
        ("content anchors / selector removed", ["[#<selector>]", "内容锚点", "content anchor", "selector"]),
        ("skill references", ["skill-reference-definitions", "技能引用"]),
        ("evidence pointers / evidenceRefs", ["evidenceRefs", "evidence-contract"]),
        ("journal pointer grammar", ["persistent:", "runtime:"]),
        ("commit/interval references", ["base..head", "REVIEW_BASE", "REVIEW_HEAD", "commit:<sha>"]),
        ("dependency version pin", ["pyproject.toml"]),
        ("seal pinned_commit", ["pinned_commit", "seal-utils"]),
        ("state spine stage_base_commit", ["stage_base_commit", "spine_stage_base_commit"]),
        ("Anchor / Goal definitions", ["anchor-definitions", "goal-definitions"]),
        ("existing git usage", ["rev-parse", "blame", "git show"]),
        ("content identity / digest removed", ["content identity", "内容标识", "digest", "摘要"]),
    ], "adjacent-concept boundary table coverage")

    pointer_col = " ".join(row[3] for row in rows)
    file_suffixes = (".md", ".yaml", ".yml", ".py", ".toml", ".json", ".sh")
    repo_path_tokens = set()
    for row in rows:
        for cell in row:
            for token in re.findall(r"`([^`]+)`", cell):
                token = token.strip()
                if token == "pyproject.toml":
                    repo_path_tokens.add(token)
                elif ("/" in token and re.match(r"^[A-Za-z0-9_.\-/]+$", token)
                      and token.endswith(file_suffixes)):
                    repo_path_tokens.add(token)
    assert repo_path_tokens, "boundary table must cite resolvable existing-owner paths"
    unresolved = sorted(
        token for token in repo_path_tokens
        if not (ROOT / token).exists() and not (ROOT / (token + ".py")).exists()
    )
    assert not unresolved, (
        f"boundary table cites unresolvable owner pointers: {unresolved}")
    assert "pointer" in pointer_col.lower() or "owner" in pointer_col.lower() or pointer_col.strip(), (
        "boundary table pointer column must be populated")


def _check_adoption_table(text: str) -> None:
    section = _section(text, CHAPTERS[8])
    for marker in "①②③④":
        assert marker in section, (
            f"adoption classification must state the fixed decision order marker {marker}")
    positions = [section.index(marker) for marker in "①②③④"]
    assert positions == sorted(positions), (
        "adoption classification decision order markers must appear in order ①②③④")
    _require(section, [
        ("test question", ["检验问句", "test question", "旧内容", "old content"]),
        ("mixed carrier per field/line", ["混合", "mixed", "字段/行", "field/line"]),
        ("reject implicit current HEAD/latest/mtime", ["HEAD", "mtime", "最新"]),
        ("file-level positioning subject", ["文件条目", "file entry", "file entries", "file-level", "定位文件"]),
    ], "Framework Surface Adoption Classification criteria")

    candidates = [t for t in _tables(section) if len(t["header"]) == 5]
    assert candidates, "Framework Surface Adoption Classification must carry a five-column table"
    table = max(candidates, key=lambda t: len(t["rows"]))
    rows = table["rows"]
    assert len(rows) == 14, (
        f"framework-surface adoption table must have exactly 14 data rows, got {len(rows)}")
    obligations_seen = set()
    for index, row in enumerate(rows, 1):
        assert len(row) == 5 and all(cell for cell in row), (
            f"adoption table row {index} must be a non-empty five-cell row: {row!r}")
        obligation = row[3]
        assert any(token in obligation for token in ("MUST", "MAY", "必须", "可以", "不得")), (
            f"adoption table row {index} must carry MUST/MAY/MUST NOT obligations: {obligation!r}")
        if "MUST NOT" in obligation:
            obligations_seen.add("MUST NOT")
        if "MAY" in obligation:
            obligations_seen.add("MAY")
        if "MUST" in obligation.replace("MUST NOT", ""):
            obligations_seen.add("MUST")
    assert "MUST" in obligations_seen and "MAY" in obligations_seen, (
        "adoption table obligations must use the MUST / MAY / MUST NOT vocabulary")

    joined = "\n".join(" | ".join(row) for row in rows)
    _require(joined, [
        ("shared cross references", ["shared/definitions", "shared/guidelines", "glossary"]),
        ("docs links and Source pointer", ["Source:"]),
        ("path#Heading and pin-audit", ["path#Heading", "pin-audit"]),
        ("path:line", ["path:line"]),
        ("skill references", ["skill-reference-definitions", "skill"]),
        ("evidence findings.json / evidenceRefs", ["evidenceRefs", "findings.json"]),
        ("journal pointers", ["persistent:", "runtime:"]),
        ("review/verification/checkpoint/spine/seal records", ["REVIEW_BASE", "baseline_commit", "stage_base_commit", "pinned_commit"]),
        ("feature registry/detail dated records", ["features.md", "feature"]),
        ("history/session/knowledge records", [".specify/history", "history", "session", "knowledge"]),
        ("Anchor / Goal", ["Anchor", "Goal"]),
        ("dependency version pin", ["pyproject.toml"]),
        ("commit/interval references", ["commit:<sha>", "base..head"]),
        ("commands/templates/skills/agents instruction face", ["commands", "templates", "skills", "agents"]),
    ], "framework-surface adoption table coverage")
    assert "活路径" in joined or "live" in joined.lower(), (
        "adoption table must classify live path references")
    assert "时间冻结" in joined or "time-frozen" in joined.lower(), (
        "adoption table must classify time-frozen references")


def _scan_second_definition(texts):
    """Return violation strings for second definition points / closed-set restatements."""
    violations = []
    heading_set = set(CHAPTERS)
    for rel, text in texts.items():
        if rel in (OWNER_REL, MIRROR_REL):
            continue
        for line in text.splitlines():
            heading = line.strip()
            if (
                heading in heading_set
                and not (
                    heading == CHAPTERS[0]
                    and rel in EXISTING_OWNER_DECLARATION_FILES
                )
            ):
                violations.append(f"{rel}: duplicate owner chapter heading {heading!r}")
            if "空间组件" in line and "时间组件" in line:
                violations.append(f"{rel}: definition restatement (spatial+temporal components)")
        if rel in (FACT_REL, FACT_MIRROR_REL):
            # The declaration fact is the authorized machine projection of the
            # owner's value domain (C-38 / E-07), not an owner-page restatement.
            continue
        present = {cat for cat in RESULT_CATEGORIES if cat in text}
        if len(present) >= 4:
            violations.append(f"{rel}: closed result-category restatement {sorted(present)}")
        anchors = sum(1 for token in ("#line=", "#heading=", "#symbol=") if token in text)
        if anchors >= 3:
            violations.append(f"{rel}: anchor-kind closed-set restatement")
        if "%25" in text and "%23" in text:
            violations.append(f"{rel}: escaping closed-set restatement")
    return violations


def _shipped_texts():
    texts = {}
    for root_name in SCAN_ROOTS:
        base = ROOT / root_name
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file() or path.suffix not in SCAN_SUFFIXES:
                continue
            rel = path.relative_to(ROOT).as_posix()
            if rel in (OWNER_REL, MIRROR_REL):
                continue
            texts[rel] = path.read_text(encoding="utf-8", errors="replace")
    return texts


def _check_writing_discipline(text: str) -> None:
    for pattern in BANNED_CLIENT_NEUTRALITY:
        hits = [m.group(0) for m in pattern.finditer(text)]
        assert not hits, f"owner document is not client-neutral: {hits}"
    assert not RETIRED_LITERAL.search(text), "owner document carries the retired " + ".specify/" + "memory literal"
    assert re.search(r"[\u4e00-\u9fff]", text) and re.search(r"[A-Za-z]{3,}", text), (
        "owner document must be bilingual (English + Chinese)")


# --------------------------------------------------------------------------- #
# pinned contract tests
# --------------------------------------------------------------------------- #

def test_owner_doc_ownership_and_definition():
    text = _owner_text()
    _check_owner_ownership_and_definition(text)
    assert _read(MIRROR) == text, f"{MIRROR_REL} must be byte-identical to {OWNER_REL}"


def test_live_vs_time_frozen_criteria_and_forms():
    text = _owner_text()
    section = _section(text, CHAPTERS[2])
    _require(section, [
        ("live path reference", ["活路径引用", "live path reference"]),
        ("time-frozen reference", ["时间冻结引用", "time-frozen reference", "时间冻结"]),
        ("test question", ["检验问句", "test question", "旧内容", "old content", "陈述旧内容"]),
        ("mixed carrier per field/line", ["混合载体", "mixed carrier", "字段", "field"]),
        ("implicit HEAD/mtime rejected", ["HEAD", "mtime"]),
        ("rejection wording", ["MUST NOT", "不得", "拒绝", "rejected"]),
        ("accepted form (a) self-contained", ["自包含", "self-contained"]),
        ("accepted form (b) context binding", ["上下文绑定", "context", "记录级", "record-level"]),
        ("immutable or normalized commit context", ["不可变", "immutable", "已归一化", "normalized"]),
        ("multi-commit binding", ["多提交", "multi-commit"]),
        ("frozen records must not persist mutable ref", ["可变 ref", "mutable ref", "缩写", "abbreviated"]),
        ("no retro rewrite", ["回溯", "retro"]),
        ("file-level positioning subject", ["文件条目", "file entry", "file entries", "file-level", "定位文件"]),
    ], "Live Path Reference vs Time-Frozen Reference")
    assert re.search(r"context|上下文", section, re.IGNORECASE), (
        "context-bound frozen form must name the record-level context")


def test_adjacent_concept_boundary_table_14_rows():
    text = _owner_text()
    _check_boundary_table(text)


def test_adoption_classification_table_14_rows():
    text = _owner_text()
    _check_adoption_table(text)


def test_owner_chapter_structure_and_fact_groups():
    text = _owner_text()
    actual = [name for name, _body in _chapter_blocks(text)]
    assert actual == list(CHAPTERS), (
        f"owner page must carry exactly the 11 fixed H2 chapters in order;\n"
        f"expected={list(CHAPTERS)}\nactual={actual}")
    bodies = dict(_chapter_blocks(text))
    for heading in CHAPTERS:
        assert len(bodies[heading].strip()) >= 80, (
            f"chapter must carry substantive content: {heading}")
    _require(text, [("single source of truth", ["single source of truth", "单一真源"])], "owner page")
    assert "135-path-time-positioning" in text, (
        "owner page must declare supersession of the historical delivery 135-path-time-positioning")
    _require(_section(text, CHAPTERS[3]), [
        ("scheme prefix", ["file://"]),
        ("last-@ segmentation", ["last `@`", "last @", "last-`@`", "最后一个 `@`", "最后一个 @", "末位 `@`", "末位 @"]),
        ("zero escaping", ["零转义", "zero-escaping", "zero escaping", "no escaping"]),
        ("literal percent tokens", ["%25", "%23"]),
        ("path safety", ["unsafe-path"]),
        ("selector rejection message", ["selector is not part of a file coordinate"]),
        ("unsupported temporal message", ["unsupported temporal expression"]),
        ("round-trip properties", ["parse(format", "format(parse", "round-trip", "往返"]),
    ], "Canonical Form, Segmentation and Escaping chapter")
    _require(_section(text, CHAPTERS[4]), [
        ("regular file blob", ["100644", "100755", "regular file blob", "常规文件 blob", "常规文件"]),
        ("not-a-file", ["not-a-file"]),
        ("path-absent", ["path-absent"]),
        ("removed anchor dimension", ["anchor"]),
        ("removed selector dimension", ["selector"]),
        ("removed content identity dimension", ["content_identity", "content identity", "内容标识"]),
        ("selector/legacy rejection result", ["invalid-locator"]),
        ("legacy rejection rationale", ["2026-12-22", "两套格式", "dual-format", "dual format", "混淆", "confusion"]),
        ("literal '#' in filepath", ["字面", "literal"]),
        ("file-internal delegation", ["path:line", "path#Heading"]),
    ], "File-Level Scope and Removed Dimensions chapter")
    _require(_section(text, CHAPTERS[5]), [
        ("sha1", ["sha1", "SHA-1"]), ("sha256", ["sha256", "SHA-256"]),
        ("time input categories", ["full-commit", "abbreviated-commit", "mutable-ref"]),
        ("annotated tag peel", ["annotated tag", "annotated"]),
        ("workspace observation", ["not-applicable", "workspace_observation", "工作区观察"]),
        ("regular file blob", ["100644", "regular file blob", "常规文件 blob", "not-a-file"]),
        ("explicit repo context", ["--repo", "explicit"]),
        ("revision failure taxonomy", ["revision-unresolvable"]),
        ("object missing", ["object-missing"]),
    ], "Time, Object and Repository Semantics chapter")
    _require(_section(text, CHAPTERS[6]), [
        ("result categories", ["resolved", "invalid-locator"]),
        ("unsafe-path category", ["unsafe-path"]),
        ("exit codes", ["exit", "退出码", "退出"]),
        ("empty input", ["empty", "空输入"]),
        ("read-only determinism", ["read-only", "只读", "deterministic", "确定性"]),
        ("three-layer startup validation", ["A1", "层 A1", "three-layer", "三层"]),
    ], "Resolution and Validation Semantics chapter")
    assert _tables(_section(text, CHAPTERS[7])), "boundary chapter must carry its table"
    assert _tables(_section(text, CHAPTERS[8])), "adoption chapter must carry its table"
    _require(_section(text, CHAPTERS[9]), [
        ("non-goals", ["non-goal", "非目标"]),
        ("no retro rewrite", ["rewrite", "重写", "回填"]),
        ("legacy rejection rationale", ["invalid-locator", "旧格式", "legacy"]),
        ("historical delivery read-only", ["135-path-time-positioning", "历史", "historical"]),
        ("existing carriers unchanged", ["baseline_commit", "REVIEW_BASE"]),
    ], "Compatibility chapter")
    _require(_section(text, CHAPTERS[10]), [
        ("fact pointer", ["path-time-positioning.yaml"]),
        ("engine pointer", ["path-time-positioning.py"]),
        ("reader pointer", ["declaration_reader"]),
        ("mirror pointer", ["sync-mirrors.py"]),
        ("three-layer startup validation", ["A1", "层 A1", "three-layer", "三层"]),
    ], "Declarations and Engine Pointers chapter")


def test_existing_owners_immutable_and_no_second_definition():
    for rel, expected in IMMUTABLE_EXISTING_OWNERS.items():
        path = ROOT / rel
        assert path.is_file(), f"missing subject: {rel}"
        assert _sha256(path) == expected, (
            f"existing owner {rel} must stay byte-identical to the feature base")
    # The three wired workflow carriers keep their existing owner headings.
    anchors = {
        "shared/workflow/evidence-step.md": "## Notes for embedders",
        "shared/workflow/feature-integration.md": "## Feature Continuous Evolution",
        "shared/workflow/acceptance-hardening.md": "## Review Composition",
        "shared/workflow/acceptance-hardening.md#2": "## Success Criteria Acceptance Coverage",
    }
    for key, heading in anchors.items():
        rel = key.split("#", 1)[0]
        text = _read(ROOT / rel)
        assert heading in text.splitlines(), f"{rel} lost existing owner heading {heading!r}"
    # Existing owner semantic anchors / formats stay intact.
    assert "path#Heading" in _read(ROOT / "shared/definitions/pinning-definitions.md")
    assert "pointer_kinds" in _read(ROOT / "shared/declarations/facts/journal-format.yaml")
    assert "Source Pointer Grammar" in _read(ROOT / "docs/concepts/documentation-model.md")
    assert "file-line" in _read(ROOT / "shared/guidelines/checklist-methodology.md")
    assert "evidenceRefs" in _read(
        ROOT / "skills/internal/collect-evidence/references/evidence-contract.md")
    assert "pinned_commit" in _read(ROOT / "scripts/python/seal-utils.py")

    text = _owner_text()
    violations = _scan_second_definition(_shipped_texts())
    assert not violations, (
        "second definition point or closed-set restatement found outside the owner page:\n"
        + "\n".join(violations[:20]))
    assert CANONICAL_TERM in text


def test_writing_discipline_and_no_new_instructions_section():
    text = _owner_text()
    _check_writing_discipline(text)
    assert _read(MIRROR) == text, "owner mirror must be byte-identical to the source owner page"
    for rel in (".specify/instructions.md", "templates/instructions-template.md"):
        path = ROOT / rel
        assert path.is_file(), f"missing subject: {rel}"
        body = path.read_text(encoding="utf-8")
        assert "path-time-positioning-definitions.md" not in body, (
            f"{rel} must not gain a new resident instructions section for this feature")
        assert "# Path-Time Positioning" not in body
        assert "# 文件时空坐标" not in body
        assert "# File Space-Time Coordinate" not in body


def test_owner_guard_red_fixture_on_mutated_copy(tmp_path):
    text = _owner_text()
    _check_owner_ownership_and_definition(text)
    _check_boundary_table(text)
    _check_adoption_table(text)

    # Mutation 1: drop the bilingual canonical term from a tmp_path copy.
    mutated = tmp_path / "path-time-positioning-definitions.md"
    broken = text.replace(CANONICAL_TERM, "Path-Time Positioning")
    assert broken != text, "mutation failed: canonical term not found"
    mutated.write_text(broken, encoding="utf-8")
    with pytest.raises(AssertionError):
        _check_owner_ownership_and_definition(mutated.read_text(encoding="utf-8"))

    # Mutation 2: remove one data row from the boundary table copy.
    section_start = text.index(CHAPTERS[7])
    next_heading = text.find("\n## ", section_start + len(CHAPTERS[7]))
    section_end = next_heading if next_heading != -1 else len(text)
    section_text = text[section_start:section_end]
    table_lines = [ln for ln in section_text.splitlines() if ln.strip().startswith("|")]
    assert len(table_lines) >= 15, "mutation failed: boundary table rows not located"
    mutated_row = table_lines[-1]
    broken_rows = text[:section_start] + section_text.replace(mutated_row + "\n", "", 1) + text[section_end:]
    assert broken_rows != text, "mutation failed: boundary row not removed"
    mutated.write_text(broken_rows, encoding="utf-8")
    with pytest.raises(AssertionError):
        _check_boundary_table(mutated.read_text(encoding="utf-8"))

    # Restore and confirm green.
    mutated.write_text(text, encoding="utf-8")
    _check_owner_ownership_and_definition(mutated.read_text(encoding="utf-8"))
    _check_boundary_table(mutated.read_text(encoding="utf-8"))
