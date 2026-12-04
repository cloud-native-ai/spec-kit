"""Contract guard: the execution-end state-sync notice (US3, static face).

Covers notice-carrier C-040…C-053. The canonical literal is parsed from
``requirements.md`` § Shared Strings as guard copy; its value authority is the
owner page's notice section (C-040), which must carry it exactly twice — once
as the normative rule line and once inside the standalone block template
(C-045, a test-pinned literal, legal duplicate #2).

The compiled carrier is registry-owned: the handler row + binding are asserted
against the owner heading, every compiled skill face must render the notice
line after closeout with a banner fingerprint equal to the freshly computed
registry fingerprint, and no command face may carry the line. The runtime
drill (four quadrants) is a dated record under ``test-evidence/`` and is not
re-executed here (no new sensor).
"""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER = ROOT / "shared" / "definitions" / "stateful-skill-definitions.md"
REQUIREMENTS = ROOT / ".specify" / "specs" / "121-stateful-skills" / "requirements.md"
REGISTRY = ROOT / "shared" / "definitions" / "probe-definitions.md"
TEMPLATE = ROOT / "templates" / "skills-template.md"
RUN_SKILLS = ROOT / "skills" / "internal" / "run-skills" / "SKILL.md"
MANAGE_ANCHOR = ROOT / "skills" / "internal" / "manage-anchor" / "SKILL.md"
FIXTURES = ROOT / "tests" / "fixtures" / "stateful-skills"

ACTION = "State-Sync Notice at Execution End"
HANDLER = "h-state-sync-notice"
OWNER_RUNTIME = ".specify/shared/definitions/stateful-skill-definitions.md"
CARRIER_LINE = f'State Sync Notice — `{OWNER_RUNTIME}` § "{ACTION}"'
BLOCK_BEGIN = "<!-- standalone-block-template:begin -->"
BLOCK_END = "<!-- standalone-block-template:end -->"
MAX_SECTION_BYTES = 2500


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


def _table_rows(text: str, heading: str) -> list[dict]:
    lines = text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.strip().lower() == f"## {heading}".lower():
            start = index + 1
            break
    assert start is not None, f"registry chapter {heading!r} not found"
    headers = None
    rows = []
    for line in lines[start:]:
        stripped = line.strip()
        if stripped.startswith("## "):
            break
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if headers is None:
            headers = cells
            continue
        if all(set(c) <= {"-", ":"} for c in cells):
            continue
        if len(cells) == len(headers):
            rows.append(dict(zip(headers, cells)))
    return rows


# --------------------------------------------------------------------------- #
# shared strings + owner notice section
# --------------------------------------------------------------------------- #

def shared_strings() -> dict:
    section = _section(_read(REQUIREMENTS), "## Shared Strings")
    tables = [t for t in _tables(section) if "String ID" in t["header"][0]]
    assert len(tables) == 1, "the Shared Strings table is missing"
    strings = {}
    for row in tables[0]["rows"]:
        key = row[0].strip("`").strip()
        value = row[1].strip()
        if value.startswith("`") and value.endswith("`"):
            value = value[1:-1]
        strings[key] = value
    assert set(strings) >= {"STR-001", "STR-002", "STR-003"}, (
        f"shared strings are {sorted(strings)}")
    return strings


def _check_owner_notice(text: str, literal: str) -> None:
    section = _section(text, f"## {ACTION}")
    assert section.count(literal) == 2, (
        f"the notice section must carry the literal exactly twice "
        f"(rule line + block template), found {section.count(literal)}")
    for needle in ("当且仅当", "恰好一行", "零行", "命中口径",
                   "五成员", "自动同步", "网络传输", "新存储", "引擎调用", "阻塞等待",
                   "合法重复 #2", BLOCK_BEGIN, BLOCK_END):
        assert needle in section, f"the notice section misses {needle!r}"
    assert ("(a)" in section or "（a）" in section), "trigger conjunct (a) is missing"
    assert ("(b)" in section or "（b）" in section), "trigger conjunct (b) is missing"


def _block_lines(text: str) -> list[str]:
    lines = text.splitlines()
    assert BLOCK_BEGIN in lines, "the standalone block template marker is missing"
    start = lines.index(BLOCK_BEGIN)
    end = lines.index(BLOCK_END)
    return [line.strip() for line in lines[start + 1:end] if line.strip()]


def _check_block(block: list[str], literal: str) -> None:
    joined = "\n".join(block)
    assert '[ ! -d "${SKILL_WORKDIR:-.}/.specify" ]' in joined, (
        "the block lacks the reverse runtime-mode gate")
    assert literal in joined, "the block lacks the notice literal"
    assert "stateful: true" in joined and "write point" in joined, (
        "the block lacks the trigger predicate")
    assert "MUST NOT trigger automatic sync" in joined and "blocking waits" in joined, (
        "the block lacks the no-automatic-effects prohibitions")


# --------------------------------------------------------------------------- #
# registry carrier
# --------------------------------------------------------------------------- #

def _check_registry(text: str, strings: dict) -> None:
    handlers = _table_rows(text, "Handler")
    rows = [h for h in handlers if h.get("handler_id") == HANDLER]
    assert len(rows) == 1, f"handler {HANDLER} must appear exactly once"
    handler = rows[0]
    assert handler["kind"] == "agent", "the notice handler must be an agent handler"
    assert handler["action"].strip("`") == ACTION, (
        f"handler action {handler['action']!r} != owner heading {ACTION!r}")
    assert handler["mode"] == "non-blocking"
    assert handler["order"] == "70", "the notice handler must take order 70"
    assert handler["behavior_owner"].strip("`") == strings["STR-001"], (
        "the behavior owner must be the STR-001 owner page")
    bindings = _table_rows(text, "HandlerBinding")
    brows = [b for b in bindings if b.get("handler_id") == HANDLER]
    assert len(brows) == 1, f"binding for {HANDLER} must appear exactly once"
    assert brows[0]["selector"] == "@point:wrap-up"
    assert brows[0]["scope"] == "skills", "the binding must subscribe skills only"


def _wrap_up_orders(text: str) -> dict:
    handlers = _table_rows(text, "Handler")
    bindings = _table_rows(text, "HandlerBinding")
    wrap_ids = {b["handler_id"] for b in bindings if b["selector"] == "@point:wrap-up"}
    return {
        h["handler_id"]: int(h["order"])
        for h in handlers
        if h["handler_id"] in wrap_ids
    }


def _check_order(orders: dict) -> None:
    assert orders.get(HANDLER) == 70
    others = {hid: order for hid, order in orders.items() if hid != HANDLER}
    assert others == {
        "h-run-determination": 10,
        "h-exec-quant": 15,
        "h-feedback-record": 20,
        "h-threshold-notice": 30,
        "h-token-reflection": 40,
        "h-docs-sync-eval": 50,
        "h-closeout": 60,
    }, f"the pre-existing wrap-up order set changed: {others}"
    assert max(others.values()) < 70, "order 70 must stay after every existing step"


def _load_probe():
    path = ROOT / "scripts" / "python" / "probe-utils.py"
    spec = importlib.util.spec_from_file_location("_probe_utils_121_notice", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _registry_fingerprint() -> str:
    probe = _load_probe()
    text = _read(REGISTRY)
    handlers = probe._table_rows(text, "Handler")
    bindings = probe._table_rows(text, "HandlerBinding")
    wrap_ids = {b["handler_id"] for b in bindings if b["selector"] == "@point:wrap-up"}
    return probe._fingerprint(
        [h for h in handlers if h["handler_id"] in wrap_ids],
        [b for b in bindings if b["selector"] == "@point:wrap-up"],
    )


# --------------------------------------------------------------------------- #
# compiled faces
# --------------------------------------------------------------------------- #

def skill_faces() -> list[Path]:
    return [
        path for path in sorted((ROOT / "skills").rglob("SKILL.md"))
        if re.search(r"(?m)^## Wrap-up$", path.read_text(encoding="utf-8"))
    ]


def command_faces() -> list[Path]:
    return [
        path for path in sorted((ROOT / "templates" / "commands").glob("*.md"))
        if re.search(r"(?m)^## Wrap-up$", path.read_text(encoding="utf-8"))
    ]


def _wrap_up_section(text: str) -> str:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == "## Wrap-up":
            out = [line]
            for follower in lines[index + 1:]:
                if follower.startswith("## "):
                    break
                out.append(follower)
            return "\n".join(out)
    raise AssertionError("the face has no ## Wrap-up section")


def _check_skill_face(text: str, label: str) -> None:
    section = _wrap_up_section(text)
    assert len(section.encode("utf-8")) < MAX_SECTION_BYTES, (
        f"{label}: the wrap-up section is {len(section.encode('utf-8'))} B — "
        f"under {MAX_SECTION_BYTES} B is the standing guard")
    notice = [line for line in section.splitlines() if "State Sync Notice — " in line]
    assert len(notice) == 1, f"{label}: expected exactly one notice line, found {len(notice)}"
    assert CARRIER_LINE in notice[0], (
        f"{label}: the notice line is not the registry-rendered pointer: {notice[0]!r}")
    ordinals = {}
    for line in section.splitlines():
        match = re.match(r"^(\d+)\. ", line)
        if match:
            ordinals[int(match.group(1))] = line
    notice_ordinal = int(notice[0].split(". ", 1)[0])
    assert notice_ordinal == max(ordinals), (
        f"{label}: the notice step must render after every existing step")
    closeout = [n for n, line in ordinals.items() if "Closeout" in line]
    assert closeout and notice_ordinal > closeout[0], (
        f"{label}: the notice step must follow closeout")
    assert "If `${SKILL_WORKDIR}/.specify/` does not exist" in section, (
        f"{label}: the forward runtime-mode gate is missing")


def _check_banners(paths: list[Path], fingerprint: str) -> None:
    pattern = re.compile(r"fingerprint: ([0-9a-f]{12})")
    bad = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        match = pattern.search(text)
        if not match or match.group(1) != fingerprint:
            try:
                label = str(path.relative_to(ROOT))
            except ValueError:
                label = str(path)
            bad.append(label)
    assert not bad, f"banner fingerprint is not the registry's current state: {bad[:3]}"


# --------------------------------------------------------------------------- #
# carriers, template pointer, run-skills relay
# --------------------------------------------------------------------------- #

def _check_template_pointer(text: str, literal: str) -> None:
    section = _section(text, "## Feedback")
    assert "stateful-skill-definitions.md" in section, (
        "the template Feedback section lost its owner pointer")
    assert ACTION in section, "the template Feedback pointer lost its section anchor"
    assert literal not in section, "the template Feedback pointer carries the literal"
    assert "自动同步" not in section, "the template Feedback pointer carries the prohibition list"
    assert "MUST NOT trigger" not in section, (
        "the template Feedback pointer carries the prohibition text")


def _check_run_skills(text: str) -> None:
    for needle in ("stateful-skill-definitions.md", "保留", "吞掉", "伪造"):
        assert needle in text, f"run-skills relay obligation misses {needle!r}"


def _attribute_state(text: str) -> str:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return "absent"
    block = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            block = lines[1:index]
            break
    if block is None:
        return "absent"
    occurrences = [line for line in block if re.match(r"^stateful\s*:", line)]
    if not occurrences:
        return "absent"
    if len(occurrences) > 1:
        return "invalid"
    value = occurrences[0].split(":", 1)[1].strip()
    return value if value in ("true", "false") else "invalid"


def _carrier_obligation(text: str, label: str) -> None:
    state = _attribute_state(text)
    has_wrap = re.search(r"(?m)^## Wrap-up$", text) is not None
    has_feedback = re.search(r"(?m)^## Feedback$", text) is not None
    if state == "true":
        assert has_wrap or has_feedback, (
            f"{label}: a stateful skill with neither a compiled ## Wrap-up nor a "
            f"## Feedback carrier is non-conformant")


# --------------------------------------------------------------------------- #
# the checks against the real tree
# --------------------------------------------------------------------------- #

def test_shared_strings_parse():
    strings = shared_strings()
    assert strings["STR-001"] == "shared/definitions/stateful-skill-definitions.md"
    assert strings["STR-003"] == "stateful"
    assert strings["STR-002"].startswith("STATE-SYNC:")


def test_owner_notice_section():
    strings = shared_strings()
    _check_owner_notice(_read(OWNER), strings["STR-002"])


def test_owner_heading_is_the_handler_action():
    text = _read(OWNER)
    assert re.search(rf"(?m)^## {re.escape(ACTION)}$", text), (
        "the owner page lost the exact handler-anchor heading")
    assert ACTION in _read(REGISTRY), "the registry does not name the owner heading"


def test_registry_carrier_rows():
    _check_registry(_read(REGISTRY), shared_strings())


def test_registry_order():
    _check_order(_wrap_up_orders(_read(REGISTRY)))


def test_standalone_block_matches_fixture():
    strings = shared_strings()
    template = _block_lines(_read(OWNER))
    _check_block(template, strings["STR-002"])
    fixture = _block_lines(_read(FIXTURES / "stateful-skill" / "SKILL.md"))
    _check_block(fixture, strings["STR-002"])
    assert fixture == template, (
        "the stateful fixture's standalone block drifted from the owner template "
        "(normalized comparison: trimmed non-empty lines)")


def test_compiled_skill_faces_are_registry_owned():
    faces = skill_faces()
    assert len(faces) == 60, (
        f"expected 60 compiled skill faces, found {len(faces)}")
    for path in faces:
        _check_skill_face(path.read_text(encoding="utf-8"),
                          str(path.relative_to(ROOT)))
    _check_banners(faces, _registry_fingerprint())


def test_command_faces_carry_no_notice():
    faces = command_faces()
    assert faces, "the command faces are missing"
    for path in faces:
        assert "State Sync Notice" not in path.read_text(encoding="utf-8"), (
            f"{path.relative_to(ROOT)}: the notice must not reach command faces")


def test_template_feedback_pointer():
    strings = shared_strings()
    _check_template_pointer(_read(TEMPLATE), strings["STR-002"])


def test_run_skills_relay_obligation():
    _check_run_skills(_read(RUN_SKILLS))


def test_fourth_cell_no_carrier_skill():
    text = _read(MANAGE_ANCHOR)
    assert not re.search(r"(?m)^## Wrap-up$", text) and not re.search(r"(?m)^## Feedback$", text), (
        "the fourth-cell baseline changed: manage-anchor now carries a final section")
    _carrier_obligation(text, "skills/internal/manage-anchor/SKILL.md")


def test_carrier_gates_are_opposite():
    owner_section = _section(_read(OWNER), f"## {ACTION}")
    block = "\n".join(_block_lines(owner_section))
    assert "does not exist (`[ ! -d \"${SKILL_WORKDIR:-.}/.specify\" ]`)" in block, (
        "the standalone block must state the reverse gate")
    face = _wrap_up_section(_read(skill_faces()[0]))
    assert "If `${SKILL_WORKDIR}/.specify/` does not exist" in face, (
        "the compiled face must state the forward gate")
    assert "[ ! -d " not in face, "the compiled face must not carry the reverse gate"


# --------------------------------------------------------------------------- #
# inverse samples
# --------------------------------------------------------------------------- #

INVERSE_CASES = []


def _case(case_id: str):
    def register(fn):
        INVERSE_CASES.append(pytest.param(fn, id=case_id))
        return fn
    return register


@_case("owner-literal-deleted")
def _inv_owner_literal(tmp_path: Path) -> None:
    strings = shared_strings()
    source = _read(OWNER)
    _check_owner_notice(source, strings["STR-002"])
    mutated = source.replace(strings["STR-002"], "", 1)
    with pytest.raises(AssertionError):
        _check_owner_notice(mutated, strings["STR-002"])


@_case("registry-row-deleted")
def _inv_registry_row(tmp_path: Path) -> None:
    strings = shared_strings()
    source = _read(REGISTRY)
    _check_registry(source, strings)
    mutated = "\n".join(
        line for line in source.splitlines()
        if not line.strip().startswith(f"| {HANDLER} |")
    ) + "\n"
    with pytest.raises(AssertionError):
        _check_registry(mutated, strings)


@_case("hand-edited-banner")
def _inv_banner(tmp_path: Path) -> None:
    source = skill_faces()[0]
    text = source.read_text(encoding="utf-8")
    fingerprint = _registry_fingerprint()
    _check_banners([source], fingerprint)
    mutated = text.replace(fingerprint, "deadbeefcafe", 1)
    assert mutated != text, "mutation failed: the fingerprint was not rewritten"
    target = tmp_path / "face.md"
    target.write_text(mutated, encoding="utf-8")
    with pytest.raises(AssertionError):
        _check_banners([target], fingerprint)
    target.write_text(text, encoding="utf-8")
    _check_banners([target], fingerprint)


@_case("hand-edited-wrap-up")
def _inv_face(tmp_path: Path) -> None:
    source = skill_faces()[0].read_text(encoding="utf-8")
    _check_skill_face(source, "copy")
    mutated = source.replace("State Sync Notice — ", "State Sync Notice (edited) — ", 1)
    with pytest.raises(AssertionError):
        _check_skill_face(mutated, "copy")


@_case("template-pointer")
def _inv_template(tmp_path: Path) -> None:
    strings = shared_strings()
    source = _read(TEMPLATE)
    _check_template_pointer(source, strings["STR-002"])
    head, sep, tail = source.partition("\n## Feedback\n")
    assert sep and "stateful-skill-definitions.md" in tail, (
        "the template Feedback section lost its owner pointer")
    mutated = head + sep + tail.replace("stateful-skill-definitions.md", "other-page.md", 1)
    with pytest.raises(AssertionError):
        _check_template_pointer(mutated, strings["STR-002"])


@_case("fourth-cell-planted-stateful")
def _inv_fourth_cell(tmp_path: Path) -> None:
    source = _read(MANAGE_ANCHOR)
    _carrier_obligation(source, "skills/internal/manage-anchor/SKILL.md")
    planted = source.replace("classification: internal",
                             "classification: internal\nstateful: true", 1)
    assert planted != source, "mutation failed: the attribute was not planted"
    with pytest.raises(AssertionError):
        _carrier_obligation(planted, "skills/internal/manage-anchor/SKILL.md")
    _carrier_obligation(source, "skills/internal/manage-anchor/SKILL.md")


@pytest.mark.parametrize("case", INVERSE_CASES)
def test_inverse_samples(case, tmp_path):
    case(tmp_path)