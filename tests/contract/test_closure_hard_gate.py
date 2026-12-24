"""Guard module — Feature 115 Closure Hard Gate (contracts C-101…C-112, C-201…C-208).

Every judgement here is a deterministic program (C-207): path comparison, counting, SHA-256 and
`git diff` name lists. No model judgement, no second criterion. Every scan prints its hit paths and
counts, never a bare boolean (C-203). No existing test or fixture is required to change (C-208).

The module is authored red-first (C-206): every content test fails on its missing subject — the
owner subsection, the driver paragraph, the two pointer lines, the `verification.md` SHA rows —
never on a collection or import error.
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = ROOT / ".specify" / "specs" / "115-closure-hard-gate"

OWNER_REL = "shared/workflow/acceptance-hardening.md"
DRIVER_REL = "skills/external/sdd-loop-driver/references/stage-prompts.md"
COMMAND_REL = "templates/commands/implement.md"
SKILL_REL = "skills/internal/implement-feature/SKILL.md"
NEW_TEST_REL = "tests/contract/test_closure_hard_gate.py"
SPEC_REL = ".specify/specs/115-closure-hard-gate/"
CARRIERS = (".specify/features.md", ".specify/features/115-closure-hard-gate.md")
DETAIL_REL = CARRIERS[1]
INDEX_REL = SPEC_REL + "test-evidence/stage-evidence-index.md"
PAYLOAD_REL = SPEC_REL + "test-evidence/closure-verdict.json"

OWNER = ROOT / OWNER_REL
DRIVER = ROOT / DRIVER_REL
COMMAND = ROOT / COMMAND_REL
SKILL = ROOT / SKILL_REL
ENGINE = ROOT / "scripts" / "python" / "closure-acceptance-check.py"
SENTINELS = ROOT / "shared" / "declarations" / "facts" / "driver-completion-sentinels.yaml"
VERIFICATION = SPEC / "verification.md"
MEASUREMENTS = SPEC / "notes" / "pre-change-measurements.md"
STAGE_INDEX = ROOT / INDEX_REL

SCAN_DIRS = ("shared", "skills", "templates")
FIXED_NAME = "closure-verdict.json"
OWNER_HEADING = "### The record-based hard gate at implement close-out"
OWNER_ANCHOR = "The record-based hard gate at implement close-out"
DRIVER_PARAGRAPH_MARK = "**阶段增补读数（115）**"
DRIVER_114_MARK = "**阶段增补读数（114）**"

#: C-201 — the two byte pins. A single changed byte fails the guard.
ENGINE_SHA256 = "ce28636c96f15eb8ebc3cf27004f4b3d1cb501e7acbe63a3cf43f08a28fe50cc"
SENTINEL_SHA256 = "892a232a7c1ec37df504ca2d945496b5dead1a267f635a47dd299646b154f8b7"

#: C-102 — the owner text that MUST stay byte-identical.
FOUR_CONDITIONS = """### `Planned → Implemented` is four conjunctive conditions

All four MUST hold. Three of four is `Blocked`.

1. `tasks.md` has zero open rows — no `[ ]` and no `[>]`.
2. Every success criterion has a status row in `verification.md` (see § Verification Vocabulary).
3. **Every `final`-path criterion's status is `pass`.**
4. The feature's smoke record is `pass` (command, exit code `0`, evidence path present — see § Verification
   Vocabulary)."""

FOUR_TRANSITIONS = """| From | To | Allowed | Condition |
|------|----|---------|-----------|
| `Planned` | `Blocked` | yes | tasks are closed but at least one `final`-path criterion is not `pass` |
| `Blocked` | `Implemented` | yes | the blocker is lifted **and** every `final`-path criterion is `pass` |
| `Blocked` | `Ready for Review` | **no — illegal** | a blocked feature has not earned review; it must re-enter through `Implemented` |
| `Implemented` | `Blocked` | yes, narrow | **audit correction only**, and it MUST cite the evidence that makes the claim false |"""

#: C-204 — the declared fan-out classes. The derived sets are computed at run time and the
#: declaration must equal the derivation (C-205).
EDITED_SOURCES = (OWNER_REL, DRIVER_REL, COMMAND_REL, SKILL_REL)
DECLARED_COPIES = (
    ".specify/shared/workflow/acceptance-hardening.md",
    ".specify/skills/sdd-loop-driver/references/stage-prompts.md",
    ".specify/skills/internal/implement-feature/SKILL.md",
    ".qoder/commands/speckit.implement.md",
)
# Retired per-tool copies still present in the historical 115 judged range.
RETIRED_GENERATED_COPIES = (
    ".claude/commands/speckit.implement.md",
    ".github/prompts/speckit.implement.prompt.md",
    ".opencode/command/speckit.implement.md",
)
DECLARED_ACCOUNTING_ROOTS = (
    ".specify/coaching/",
    ".specify/evidence/",
    ".specify/exec-quant/",
    ".specify/feedback/",
    ".specify/housekeeping/",
    ".specify/knowledge/",
    ".specify/migrate/",
    ".specify/renumber/",
    ".specify/retention/",
    ".specify/sanitize/",
    ".specify/session/",
    ".specify/todo/",
    ".specify/tools/",
    ".specify/trigger/",
    ".specify/state/",
)
DECLARED_SPEC_ARTIFACTS = (
    "requirements.md",
    "plan.md",
    "research.md",
    "data-model.md",
    "quickstart.md",
    "feature-ref.md",
    "tasks.md",
    "verification.md",
    "coverage-baseline.txt",
)
DECLARED_SPEC_PREFIXES = ("checklists/", "contracts/", "notes/", "test-evidence/")
IMPLEMENT_SLICE_ALLOWED = ("verification.md", "coverage-baseline.txt", "notes/", "test-evidence/", "tasks.md")

#: C-111 — the surfaces this feature MUST NOT touch, by name.
ZERO_CHANGE_SURFACES = (
    "scripts/python/closure-acceptance-check.py",
    "shared/declarations/facts/driver-completion-sentinels.yaml",
    "tests/fixtures/acceptance-hardening/",
)

#: A pointer line carries the path and the section anchor, and nothing else (C-109 / C-110).
#: The value tokens are pinned in their backticked spelling: the bare word `accept` is a substring
#: of the owner path itself (`acceptance-hardening.md`), so a bare-word check would forbid the very
#: path the pointer must carry.
POINTER_FORBIDDEN = (
    FIXED_NAME,
    "四条件",
    "条件表",
    "理由集",
    "reason set",
    "阈值",
    "threshold",
    "退出码",
    "exit code",
    "`accept`",
    "`block`",
)


# --------------------------------------------------------------------------- #
# Small deterministic helpers
# --------------------------------------------------------------------------- #

def _text(path: Path) -> str:
    """File text, or the empty string — a missing subject must fail an assertion, not a read."""
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def _flat(text: str) -> str:
    """Whitespace-normalised text — an authored paragraph wraps, a token check must not."""
    return re.sub(r"\s+", " ", text)


def _bytes(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError:
        return b""


def _git(*args: str) -> tuple[int, str]:
    proc = subprocess.run(["git", *args], cwd=str(ROOT), capture_output=True, text=True)
    return proc.returncode, proc.stdout


def _show(rev: str, rel: str) -> str | None:
    rc, out = _git("show", "%s:%s" % (rev, rel))
    return out if rc == 0 else None


def _changed_lines(base: str, end: str, rel: str) -> tuple[list[str], list[str]]:
    _rc, out = _git("diff", "-U0", "%s..%s" % (base, end), "--", rel)
    added: list[str] = []
    removed: list[str] = []
    for line in out.splitlines():
        if line.startswith("+++") or line.startswith("---"):
            continue
        if line.startswith("+"):
            added.append(line[1:])
        elif line.startswith("-"):
            removed.append(line[1:])
    return added, removed


def _name_status(base: str, end: str) -> list[tuple[str, str]]:
    """`[(status, path)]` over `base..end`; a rename contributes both its paths."""
    _rc, out = _git("diff", "--name-status", "%s..%s" % (base, end))
    rows: list[tuple[str, str]] = []
    for line in out.splitlines():
        parts = line.split("\t")
        if len(parts) < 2:
            continue
        status = parts[0]
        for path in parts[1:]:
            rows.append((status, path))
    return rows


def _report(title: str, hits: list[tuple[str, int]]) -> str:
    total = sum(count for _path, count in hits)
    lines = ["%s: %d hit(s) in %d file(s)" % (title, total, len(hits))]
    for path, count in hits:
        lines.append("  %s: %d" % (path, count))
    rendered = "\n".join(lines)
    print(rendered)
    return rendered


def _scan(needle: str, dirs: tuple[str, ...] = SCAN_DIRS) -> list[tuple[str, int]]:
    """`[(repo-relative path, occurrence count)]` for every text file holding `needle`."""
    hits: list[tuple[str, int]] = []
    for rel in dirs:
        base = ROOT / rel
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file():
                continue
            if any(part in ("__pycache__", "node_modules", ".git") for part in path.parts):
                continue
            text = _text(path)
            if not text:
                continue
            count = text.count(needle)
            if count:
                hits.append((str(path.relative_to(ROOT)), count))
    return hits


def _heading_hits(heading: str) -> list[tuple[str, int]]:
    hits: list[tuple[str, int]] = []
    for rel in SCAN_DIRS:
        base = ROOT / rel
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            if not path.is_file():
                continue
            if any(part in ("__pycache__", "node_modules", ".git") for part in path.parts):
                continue
            count = sum(1 for line in _text(path).splitlines() if line.strip() == heading)
            if count:
                hits.append((str(path.relative_to(ROOT)), count))
    return hits


def _section_body(text: str, heading: str) -> list[str]:
    """Lines under `heading`, up to the next heading of the same or a higher level."""
    lines = text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.strip() == heading:
            start = index
            break
    if start is None:
        return []
    level = len(heading) - len(heading.lstrip("#"))
    body: list[str] = []
    for line in lines[start + 1:]:
        match = re.match(r"^(#{1,6})\s", line)
        if match and len(match.group(1)) <= level:
            break
        body.append(line)
    return body


def _driver_paragraph() -> list[str]:
    """The `**阶段增补读数（115）**` paragraph: its own line plus the lines up to the blank."""
    lines = _text(DRIVER).splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.strip().startswith(DRIVER_PARAGRAPH_MARK):
            start = index
            break
    if start is None:
        return []
    body = [lines[start]]
    for line in lines[start + 1:]:
        if not line.strip():
            break
        body.append(line)
    return body


def _sha_rows() -> tuple[str, str]:
    """`HARD_GATE_BASE_SHA` / `HARD_GATE_END_SHA` from `verification.md` — loud when absent."""
    text = _text(VERIFICATION)
    base = re.search(r"(?m)^HARD_GATE_BASE_SHA=([0-9a-f]{40})\s*$", text)
    end = re.search(r"(?m)^HARD_GATE_END_SHA=([0-9a-f]{40})\s*$", text)
    assert base and end, (
        "verification.md must carry both recorded bounds — HARD_GATE_BASE_SHA=<40-hex> and "
        "HARD_GATE_END_SHA=<40-hex>. The containment judgement MUST NOT degrade to base..HEAD "
        "(C-204). Present: base=%s end=%s" % (bool(base), bool(end))
    )
    return base.group(1), end.group(1)


def _entry_sha() -> str:
    text = _text(MEASUREMENTS)
    match = re.search(r"(?m)^HARD_GATE_IMPLEMENT_ENTRY_SHA=([0-9a-f]{40})\s*$", text)
    assert match, (
        "notes/pre-change-measurements.md must carry HARD_GATE_IMPLEMENT_ENTRY_SHA=<40-hex> — the "
        "implement-slice invariant of C-205 has no other referent and MUST NOT be skipped"
    )
    return match.group(1)


def _derive_copies() -> set[str]:
    """The generated-copy set the mapping engines derive from the four edited sources."""
    derived: set[str] = set()
    source = _text(ROOT / "scripts" / "python" / "sync-mirrors.py")
    match = re.search(r"(?m)^MIRROR_PAIRS = (\[.*?\n\])", source, re.S)
    assert match, "sync-mirrors.py no longer exposes a parseable MIRROR_PAIRS declaration"
    pairs = ast.literal_eval(match.group(1))
    for src_name, dst_name, _strict, excluded in pairs:
        for edited in EDITED_SOURCES:
            if not edited.startswith(src_name + "/"):
                continue
            rel = edited[len(src_name) + 1:]
            if any(rel == item or rel.startswith(item + "/") for item in excluded):
                continue
            derived.add("%s/%s" % (dst_name, rel))
    sys.path.insert(0, str(ROOT / "src"))
    try:
        from specify_cli import _ASSISTANT_COMMAND_DIRS, _ASSISTANT_EXTENSIONS
    finally:
        sys.path.pop(0)
    for agent, rel_dir in _ASSISTANT_COMMAND_DIRS.items():
        if not (ROOT / rel_dir).is_dir():
            continue
        derived.add("%s/speckit.implement.%s" % (rel_dir, _ASSISTANT_EXTENSIONS[agent]))
    return derived


def _derive_accounting_roots() -> set[str]:
    """`.specify/<store>/` for every declared store root, plus `.specify/state/` (C-204)."""
    sys.path.insert(0, str(ROOT / "scripts" / "python"))
    try:
        import declaration_reader
    finally:
        sys.path.pop(0)
    statement = declaration_reader.load_fact(str(ROOT), "runtime-store-layout")["body"]["statement"]
    roots = {".specify/%s/" % name for name in statement["stores"]}
    roots.add(".specify/state/")
    return roots


def _classify(path: str) -> str | None:
    if path in EDITED_SOURCES:
        return "edited-source"
    if path in DECLARED_COPIES or path in RETIRED_GENERATED_COPIES:
        return "generated-copy"
    if path == NEW_TEST_REL:
        return "new-test"
    if path.startswith(SPEC_REL):
        return "spec-dir"
    if path in CARRIERS:
        return "status-carrier"
    for root in DECLARED_ACCOUNTING_ROOTS:
        if path.startswith(root):
            return "stage-accounting"
    return None


def _table_rows(text: str) -> dict[str, list[str]]:
    """`{first cell: [cells]}` for every pipe row of `text`."""
    rows: dict[str, list[str]] = {}
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|") or not stripped.endswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if not cells or set(cells[0]) <= set("-: "):
            continue
        rows.setdefault(cells[0], cells)
    return rows


def _status_domain() -> set[str]:
    """The closed feature-status domain, read from the canonical projection block."""
    body = _section_body(_text(ROOT / "templates" / "feature-details-template.md"),
                         "### Canonical Status State Machine (single source of truth)")
    domain: set[str] = set()
    for line in body:
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip().strip("`").strip("*") for cell in stripped.strip("|").split("|")]
        if cells[:2] == ["From", "To"]:
            continue  # the projection block's own header row is not a status
        for cell in cells[:2]:
            if re.fullmatch(r"[A-Z][A-Za-z ]*", cell or ""):
                domain.add(cell)
    return domain


def _in_sections(text: str, line: str, headings: tuple[str, ...]) -> bool:
    for heading in headings:
        if any(candidate == line for candidate in _section_body(text, heading)):
            return True
    return False


def _contract_test_names() -> set[str]:
    """The guard-test names the two contracts' traceability tables declare.

    Only backtick-delimited names count: the table header also names the module path
    (`` `tests/contract/test_closure_hard_gate.py` ``), whose stem would otherwise be read as a
    test function and make the equality impossible.
    """
    names: set[str] = set()
    for path in sorted((SPEC / "contracts").glob("*.md")):
        text = _text(path)
        start = text.find("## 可追溯性")
        if start < 0:
            continue
        tail = text[start:]
        nxt = re.search(r"(?m)^##\s", tail[3:])
        body = tail[: nxt.start() + 3] if nxt else tail
        names.update(re.findall(r"`(test_[a-z0-9_]+)`", body))
    return names


def _module_test_names() -> set[str]:
    tree = ast.parse(_text(Path(__file__).resolve()))
    return {
        node.name
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
    }


# --------------------------------------------------------------------------- #
# Group 1 — the owner subsection (C-101, C-102)
# --------------------------------------------------------------------------- #

def test_owner_subsection_present_with_four_elements():
    text = _text(OWNER)
    headings = [line for line in text.splitlines() if line.strip() == OWNER_HEADING]
    _report("owner heading occurrences in the owner page", [(OWNER_REL, len(headings))])
    assert len(headings) == 1, (
        "%s § Feature Status must carry exactly one `%s` heading; found %d"
        % (OWNER_REL, OWNER_HEADING, len(headings))
    )

    body = _section_body(text, OWNER_HEADING)
    body_text = _flat("\n".join(body))
    index_transitions = text.find("### The four `Blocked` transitions")
    index_never = text.find("### Never regress")
    index_owner = text.find(OWNER_HEADING)
    assert index_transitions < index_owner < index_never, (
        "the subsection must sit after the four `Blocked` transitions table and before "
        "`### Never regress` (C-101); positions: transitions=%d owner=%d never=%d"
        % (index_transitions, index_owner, index_never)
    )

    required = {
        "(a) the exact tree before the flip and the completion signal": (
            "exact tree", "flip", "completion signal"),
        "(b) the payload through --json-out to the fixed file in EVIDENCE_DIR": (
            "--json-out", FIXED_NAME, "EVIDENCE_DIR"),
        "(d) exit code 2 is an input defect, never accept": (
            "Exit code 2", "input defect", "accept"),
    }
    missing = {
        element: [token for token in tokens if token not in body_text]
        for element, tokens in required.items()
    }
    missing = {element: tokens for element, tokens in missing.items() if tokens}
    print("owner subsection element tokens missing: %r" % (missing,))
    assert not missing, (
        "the owner subsection must carry all four C-101 elements; missing tokens: %r" % (missing,)
    )
    assert not any(line.strip().startswith("|") for line in body), (
        "the owner subsection is prose bullets only (T007); a table row would be read as a new "
        "schema or a second condition table"
    )


def test_owner_four_conditions_and_transitions_untouched():
    text = _text(OWNER)
    hits = [
        (OWNER_REL, text.count(FOUR_CONDITIONS)),
        (OWNER_REL + " (four Blocked transitions)", text.count(FOUR_TRANSITIONS)),
    ]
    _report("pinned owner blocks", hits)
    assert text.count(FOUR_CONDITIONS) == 1, (
        "the four `Planned → Implemented` conditions must stay byte-identical and appear once "
        "(C-102); occurrences: %d" % text.count(FOUR_CONDITIONS)
    )
    assert text.count(FOUR_TRANSITIONS) == 1, (
        "the four `Blocked` transitions table must stay byte-identical and appear once (C-102); "
        "occurrences: %d" % text.count(FOUR_TRANSITIONS)
    )


def test_owner_states_not_a_fifth_condition():
    body = _flat("\n".join(_section_body(_text(OWNER), OWNER_HEADING)))
    disclaimers = ("fifth condition", "second verdict", "new status value", "second counter")
    present = [token for token in disclaimers if token in body]
    print("owner non-claim tokens present: %r" % (present,))
    assert len(present) == len(disclaimers), (
        "the subsection must state that the gate is a reading/evidence obligation and not a fifth "
        "condition, a second verdict, a new status value or a second counter (C-101); missing: %r"
        % ([token for token in disclaimers if token not in body],)
    )
    assert "not a fifth condition" in body, (
        "the non-claim must be stated as a sentence, not left to inference"
    )
    numbered = [line for line in body.splitlines() if re.match(r"^\s*\d+\.\s", line)]
    print("numbered items inside the subsection: %d" % len(numbered))
    assert not numbered, (
        "the subsection MUST NOT add a numbered condition — the four conditions stay four "
        "(C-102); found %r" % (numbered,)
    )


# --------------------------------------------------------------------------- #
# Group 2 — the execution-side obligations (C-103 … C-106)
# --------------------------------------------------------------------------- #

def test_execution_side_obligations_present():
    body = _flat("\n".join(_section_body(_text(OWNER), OWNER_HEADING)))
    required = {
        "the engine runs on the exact tree before either carrier and before the signal": (
            "scripts/python/closure-acceptance-check.py", "exact tree", "either carrier",
            "completion signal"),
        "the payload lands through --json-out at the fixed file in the stage evidence dir": (
            "--json-out", FIXED_NAME, "EVIDENCE_DIR"),
        "the stage return names the payload path and the verdict": ("payload path", "verdict"),
        "exit 2 is an input defect, repaired and re-run, never accept, and writes no payload": (
            "Exit code 2", "input defect", "re-run", "writes no payload"),
        "the exact tree is the candidate close-out tree": (
            "every implement product final", "clean working tree", "Planned"),
        "a stale payload is not read as this close-out's reading": (
            "identity", "CLOSURE_READING_COMMIT"),
    }
    missing = {
        element: [token for token in tokens if token not in body]
        for element, tokens in required.items()
    }
    missing = {element: tokens for element, tokens in missing.items() if tokens}
    print("execution-side obligation tokens missing: %r" % (missing,))
    assert not missing, (
        "the owner subsection must carry the execution-side obligations (C-103 / C-105 / C-106); "
        "missing tokens: %r" % (missing,)
    )


def test_payload_fixed_name_at_declared_sites():
    hits = _scan(FIXED_NAME)
    _report("fixed payload file name in the framework-source scan domain", hits)
    assert len(hits) == 2, (
        "the fixed file name must appear at exactly its two declared sites (C-110); hits: %r"
        % (hits,)
    )
    owner_body = _flat("\n".join(_section_body(_text(OWNER), OWNER_HEADING)))
    driver_body = _flat("\n".join(_driver_paragraph()))
    print("occurrences inside the owner subsection: %d" % owner_body.count(FIXED_NAME))
    print("occurrences inside the driver U4 paragraph: %d" % driver_body.count(FIXED_NAME))
    assert owner_body.count(FIXED_NAME) == 1, (
        "the owner subsection (C-101) is one declared site and must name the fixed file exactly "
        "once; found %d" % owner_body.count(FIXED_NAME)
    )
    assert driver_body.count(FIXED_NAME) == 1, (
        "the driver U4 paragraph (C-107) is the other declared site and must name the fixed file "
        "exactly once; found %d" % driver_body.count(FIXED_NAME)
    )


def test_block_forbids_flip_and_signal_clause():
    body = _flat("\n".join(_section_body(_text(OWNER), OWNER_HEADING)))
    required = {
        "a block verdict forbids writing Implemented on either carrier": (
            "block", "Implemented", "either carrier"),
        "a block verdict forbids the completion signal": ("block", "completion signal"),
        "the stage returns an explicit anomaly line naming the payload and the reasons": (
            "ANOMALY:", "reasons"),
        "a text-only claim without a payload file is not a reading": (
            "textual claim", "payload file"),
    }
    missing = {
        element: [token for token in tokens if token not in body]
        for element, tokens in required.items()
    }
    missing = {element: tokens for element, tokens in missing.items() if tokens}
    print("block-clause tokens missing: %r" % (missing,))
    assert not missing, (
        "the owner subsection must carry the C-104 block clause in full; missing tokens: %r"
        % (missing,)
    )


# --------------------------------------------------------------------------- #
# Group 3 — the driver U4 readings (C-107, C-108, C-112)
# --------------------------------------------------------------------------- #

def test_u4_additive_readings_present():
    text = _text(DRIVER)
    index_114 = text.find(DRIVER_114_MARK)
    index_115 = text.find(DRIVER_PARAGRAPH_MARK)
    print("driver marks: 114 at %d, 115 at %d" % (index_114, index_115))
    assert index_115 >= 0, (
        "stage-prompts.md § Independent Verification must carry a `%s` paragraph (C-107)"
        % DRIVER_PARAGRAPH_MARK
    )
    assert 0 <= index_114 < index_115, (
        "the 115 paragraph must sit immediately after the 114 paragraph (T011); positions "
        "114=%d 115=%d" % (index_114, index_115)
    )
    between = text[index_114:index_115]
    assert between.count("\n") <= 2, (
        "nothing may sit between the 114 paragraph and the 115 paragraph; found %r" % (between,)
    )

    body = _flat("\n".join(_driver_paragraph()))
    required = {
        "(1) read the recorded payload and its reading identity": (
            FIXED_NAME, "CLOSURE_READING_COMMIT", "CLOSURE_READING_TREE_STATE",
            "CLOSURE_READING_AT", "第一父提交", "缺失", "为空", "不可解析"),
        "(2) a non-accept verdict is incomplete, naming reasons and the pointer": (
            "非 `accept`", "reasons", "载荷指针"),
        "(3) an independent re-run on the close-out commit's exact tree": (
            "独立复跑", "收尾提交", "u4-rerun.json", "MUST NOT 覆盖"),
        "(4) identity match is the comparability precondition; verdict-only comparison": (
            "读数身份匹配", "claimed_status", "只在 `verdict`"),
        "(5) the U4 reading is recorded per the stage-status convention": (
            "stage-status", "命令", "退出码", "verdict", "载荷指针", "EVIDENCE_DIR"),
        "(6) the post-close-out containment reading rewrites the END row first": (
            "HARD_GATE_END_SHA", "HARD_GATE_BASE_SHA", "tests/contract/test_closure_hard_gate.py",
            "base..end"),
        "the owner pointer by path and section anchor": (OWNER_REL, OWNER_ANCHOR),
    }
    missing = {
        element: [token for token in tokens if token not in body]
        for element, tokens in required.items()
    }
    missing = {element: tokens for element, tokens in missing.items() if tokens}
    print("driver U4 element tokens missing: %r" % (missing,))
    assert not missing, (
        "the driver U4 paragraph must carry all six C-107 elements plus the owner pointer; "
        "missing tokens: %r" % (missing,)
    )


def test_u4_failure_modes_named():
    body = _flat("\n".join(_driver_paragraph()))
    modes = {
        "payload missing / empty / unparsable": ("缺失", "为空", "不可解析"),
        "reading identity absent or mismatched": ("身份行缺失", "不匹配"),
        "payload verdict not accept": ("非 `accept`",),
        "re-run verdict not accept": ("复跑", "非 `accept`"),
        "the two verdicts disagree": ("`verdict` 不一致",),
        "the waiver set cannot be reproduced": ("无法复现",),
        "the post-close-out containment reading missing or not green": (
            "收口后包含性读数", "非绿"),
        "the stage is incomplete and the next stage is not dispatched": (
            "未完成", "MUST NOT 派发"),
    }
    missing = {
        mode: [token for token in tokens if token not in body]
        for mode, tokens in modes.items()
    }
    missing = {mode: tokens for mode, tokens in missing.items() if tokens}
    print("U4 failure-mode tokens missing: %r" % (missing,))
    assert not missing, (
        "every refusal branch of C-108 must be named in the driver paragraph; missing tokens: %r"
        % (missing,)
    )


def test_waiver_reproduction_clause():
    body = _flat("\n".join(_driver_paragraph()))
    required = ("waived", "--waive", "CODE:TARGET", "相同豁免集", "无法复现")
    missing = [token for token in required if token not in body]
    print("waiver-reproduction tokens missing: %r" % (missing,))
    assert not missing, (
        "the driver paragraph must carry the C-112 waiver-reproduction clause; missing tokens: %r"
        % (missing,)
    )


# --------------------------------------------------------------------------- #
# Group 4 — single definition and pointers (C-109, C-110, C-203)
# --------------------------------------------------------------------------- #

def test_pointer_lines_reach_owner_anchor():
    surfaces = {
        COMMAND_REL: _text(COMMAND),
        SKILL_REL: _text(SKILL),
    }
    for rel, text in surfaces.items():
        lines = [line for line in text.splitlines() if OWNER_ANCHOR in line]
        _report("pointer lines carrying the owner anchor in %s" % rel, [(rel, len(lines))])
        assert len(lines) == 1, (
            "%s must carry exactly one pointer line reaching the owner subsection (C-109); "
            "found %d" % (rel, len(lines))
        )
        line = lines[0]
        assert OWNER_REL in line, (
            "the pointer line must reach the owner by path; found %r" % (line,)
        )
        forbidden = [token for token in POINTER_FORBIDDEN if token in line]
        assert not forbidden, (
            "the pointer line MUST NOT restate a condition table, a reason set, a threshold, an "
            "exit-code value or the fixed payload file name (C-109 / C-110); found %r in %r"
            % (forbidden, line)
        )
        assert (ROOT / OWNER_REL).is_file(), "the pointer's owner path must resolve"
        assert OWNER_HEADING in _text(OWNER).splitlines() or OWNER_HEADING in _text(OWNER), (
            "the pointer's section anchor must exist in the owner page"
        )


def test_fixed_name_site_census():
    hits = _scan(FIXED_NAME)
    rendered = _report("fixed payload file name census (shared/, skills/, templates/)", hits)
    assert sum(count for _path, count in hits) == 2, (
        "the fixed file name must occur exactly twice across the framework-source scan domain "
        "(C-110 / C-203); census:\n%s" % rendered
    )
    assert len(hits) == 2, (
        "the two occurrences must live in two distinct declared sites, not twice in one file; "
        "census:\n%s" % rendered
    )
    consumer_hits = [
        (path, count) for path, count in hits
        if path not in (OWNER_REL, DRIVER_REL)
    ]
    assert not consumer_hits, (
        "a consumption surface must not carry the fixed file name (C-110); found %r"
        % (consumer_hits,)
    )


def test_single_definition_scan():
    heading_hits = _heading_hits(OWNER_HEADING)
    _report("owner subsection heading lines in the scan domain", heading_hits)
    assert len(heading_hits) == 1 and heading_hits[0] == (OWNER_REL, 1), (
        "the obligation is defined once: the heading must appear as a heading line exactly once, "
        "in the owner page (C-203); found %r" % (heading_hits,)
    )
    # The probe is the pinned block itself: it carries the heading line, so a projection that
    # restates the conditions in its own words (as `templates/feature-details-template.md` does)
    # is not a second definition, while a copy of the owner's block would be.
    definition_hits = _scan(FOUR_CONDITIONS)
    _report("second-definition probe (the owner's four-condition block)", definition_hits)
    assert len(definition_hits) == 1 and definition_hits[0][0] == OWNER_REL, (
        "no consumption surface may carry a second copy of the owner's four-condition block "
        "(C-203); found %r" % (definition_hits,)
    )
    for rel in (COMMAND_REL, SKILL_REL):
        text = _text(ROOT / rel)
        assert OWNER_HEADING not in text, (
            "%s must not carry a second definition section" % rel
        )


# --------------------------------------------------------------------------- #
# Group 5 — the stability boundary (C-111, C-201, C-204, C-205)
# --------------------------------------------------------------------------- #

def test_engine_and_sentinel_byte_identity():
    engine = hashlib.sha256(_bytes(ENGINE)).hexdigest()
    sentinel = hashlib.sha256(_bytes(SENTINELS)).hexdigest()
    _report("C-201 byte pins", [
        ("scripts/python/closure-acceptance-check.py", 1 if engine == ENGINE_SHA256 else 0),
        ("shared/declarations/facts/driver-completion-sentinels.yaml",
         1 if sentinel == SENTINEL_SHA256 else 0),
    ])
    assert engine == ENGINE_SHA256, (
        "the judgement engine must stay byte-identical (C-201): expected %s, measured %s"
        % (ENGINE_SHA256, engine)
    )
    assert sentinel == SENTINEL_SHA256, (
        "the completion-sentinel declaration must stay byte-identical (C-201): expected %s, "
        "measured %s" % (SENTINEL_SHA256, sentinel)
    )


def test_zero_change_boundary_names():
    base, end = _sha_rows()
    rows = _name_status(base, end)
    print("judged range %s..%s — %d entry/entries" % (base, end, len(rows)))
    offenders: list[tuple[str, str]] = []
    for status, path in rows:
        for surface in ZERO_CHANGE_SURFACES:
            if path == surface or path.startswith(surface):
                offenders.append((status, path))
    _report("zero-change boundary offenders", [(path, 1) for _status, path in offenders])
    assert not offenders, (
        "C-111 names the surfaces this feature MUST NOT modify; they appear in the judged range: "
        "%r" % (offenders,)
    )
    touched_tests = sorted(
        path for _status, path in rows
        if path.startswith("tests/") and path != NEW_TEST_REL
    )
    _report("existing test/fixture paths touched", [(path, 1) for path in touched_tests])
    assert not touched_tests, (
        "no existing test or fixture may change (C-111 / C-208); touched: %r" % (touched_tests,)
    )


def test_declared_fanout_containment():
    base, end = _sha_rows()
    rows = _name_status(base, end)
    outside = [(status, path) for status, path in rows if _classify(path) is None]
    per_class: dict[str, int] = {}
    for _status, path in rows:
        name = _classify(path)
        if name:
            per_class[name] = per_class.get(name, 0) + 1
    print("judged range %s..%s — %d entry/entries" % (base, end, len(rows)))
    print("declared classes and judged member counts: %r" % (per_class,))
    _report("paths outside the declared fan-out", [(path, 1) for _status, path in outside])
    assert rows, "the judged range must not be empty — a silent empty diff proves nothing"
    assert not outside, (
        "every changed path in base..end must fall inside a declared fan-out class (C-204); "
        "outside: %r" % (outside,)
    )

    derived_copies = _derive_copies()
    declared_copies = set(DECLARED_COPIES)
    print("declared copies %d / derived copies %d" % (len(declared_copies), len(derived_copies)))
    assert declared_copies == derived_copies, (
        "the generated-copy class must equal the mapping engines' derivation (C-205); "
        "declared-only=%r derived-only=%r"
        % (sorted(declared_copies - derived_copies), sorted(derived_copies - declared_copies))
    )

    derived_roots = _derive_accounting_roots()
    declared_roots = set(DECLARED_ACCOUNTING_ROOTS)
    print("declared accounting roots %d / derived accounting roots %d"
          % (len(declared_roots), len(derived_roots)))
    assert declared_roots == derived_roots, (
        "the stage-accounting class must equal the declared store roots plus `.specify/state/` "
        "(C-204 / C-205); declared-only=%r derived-only=%r"
        % (sorted(declared_roots - derived_roots), sorted(derived_roots - declared_roots))
    )

    # N-02 — the committed `end` is bound to the flip commit, not merely present.
    reading = re.search(r"(?m)^CLOSURE_READING_COMMIT=([0-9a-f]{40})\s*$", _text(STAGE_INDEX))
    if reading is None:
        print(
            "closure reading identity rows are absent — this is the pre-flight reading; the "
            "end-binding conjunct is not applied"
        )
    else:
        rc, parent = _git("rev-parse", "%s^" % end)
        assert rc == 0, "the recorded end commit must resolve: %s" % end
        print("end=%s end^=%s CLOSURE_READING_COMMIT=%s"
              % (end, parent.strip(), reading.group(1)))
        assert parent.strip() == reading.group(1), (
            "the recorded HARD_GATE_END_SHA must be the flip commit whose first parent is the "
            "measured candidate tree: end^=%s but CLOSURE_READING_COMMIT=%s"
            % (parent.strip(), reading.group(1))
        )
        _rc, shown = _git("show", "--name-only", "--format=", end)
        names = set(shown.split())
        required = (PAYLOAD_REL, INDEX_REL) + CARRIERS
        missing = [name for name in required if name not in names]
        print("close-out commit carries: %r" % (sorted(names),))
        assert not missing, (
            "the close-out commit must carry the payload, the stage evidence index and both "
            "status carriers (C-105 / C-106); missing: %r" % (missing,)
        )


def test_in_set_structural_invariants():
    base, end = _sha_rows()
    entry = _entry_sha()
    rows = _name_status(base, end)
    readings: list[str] = []

    # (1) generated copies — content parity, not mere presence.
    for source in EDITED_SOURCES:
        for candidate in DECLARED_COPIES:
            if not candidate.startswith(".specify/"):
                continue
            if not candidate.endswith(source.split("/")[-1]):
                continue
            src_bytes = _bytes(ROOT / source)
            copy_bytes = _bytes(ROOT / candidate)
            readings.append("mirror %s == %s: %s"
                            % (source, candidate, src_bytes == copy_bytes and bool(src_bytes)))
            assert src_bytes and src_bytes == copy_bytes, (
                "the mirror %s must be byte-identical to its source %s (C-205)" % (candidate, source)
            )
    for argv, label in (
        (["python3", "scripts/python/sync-mirrors.py", "--check"], "sync-mirrors --check"),
        (["python3", "scripts/python/regen-command-copies.py", "--check"],
         "regen-command-copies --check"),
    ):
        proc = subprocess.run(argv, cwd=str(ROOT), capture_output=True, text=True)
        readings.append("%s rc=%d" % (label, proc.returncode))
        assert proc.returncode == 0, (
            "%s must stay clean — a copy that is present but not equal to its generator output is "
            "not parity (C-205):\n%s" % (label, proc.stdout + proc.stderr)
        )
    for copy in DECLARED_COPIES:
        if copy.startswith(".specify/"):
            continue
        assert OWNER_ANCHOR in _text(ROOT / copy), (
            "the per-tool copy %s must carry the pointer line" % copy
        )

    # (2) edited sources.
    owner_text = _text(OWNER)
    assert FOUR_CONDITIONS in owner_text and FOUR_TRANSITIONS in owner_text, (
        "the owner page's four conditions and four transitions must still be present in the "
        "judged tree (C-205)"
    )
    driver_text = _text(DRIVER)
    assert "四条件同时成立" in driver_text, "the driver reference must keep its four-condition literal"
    assert "三条件同时成立" not in driver_text, (
        "the driver reference must not carry the old three-condition wording"
    )
    paragraph = _driver_paragraph()
    assert paragraph, "the driver reference must carry the 115 paragraph"
    added, removed = _changed_lines(base, end, DRIVER_REL)
    stray = [line for line in added if line.strip() and line not in paragraph]
    readings.append("driver added lines %d / removed %d / stray %d"
                    % (len(added), len(removed), len(stray)))
    assert not removed, "the driver reference edit must be additive; removed: %r" % (removed,)
    assert not stray, (
        "the driver reference may add only the 115 paragraph (with its owner pointer); stray "
        "added lines: %r" % (stray,)
    )
    for rel in (COMMAND_REL, SKILL_REL):
        added, removed = _changed_lines(base, end, rel)
        pointer_added = [line for line in added if OWNER_ANCHOR in line]
        other_added = [line for line in added if OWNER_ANCHOR not in line and line.strip()]
        readings.append("%s added %d (pointer %d) / removed %d"
                        % (rel, len(added), len(pointer_added), len(removed)))
        assert len(pointer_added) == 1, (
            "%s must add exactly one pointer line (C-109 / C-205); found %d"
            % (rel, len(pointer_added))
        )
        assert not removed, "%s must be edited additively; removed: %r" % (rel, removed)
        assert not other_added, (
            "%s may add only its pointer line; other added lines: %r" % (rel, other_added)
        )

    # (3) the new-test class.
    test_paths = sorted({path for _status, path in rows if path.startswith("tests/")})
    readings.append("test-class paths: %r" % (test_paths,))
    assert test_paths == [NEW_TEST_REL], (
        "the new-test class is exactly %s and no existing test or fixture may change (C-205); "
        "found %r" % (NEW_TEST_REL, test_paths)
    )
    declared_names = _contract_test_names()
    module_names = _module_test_names()
    readings.append("declared guard-test names %d / module test names %d"
                    % (len(declared_names), len(module_names)))
    assert declared_names == module_names, (
        "the module's test-function name set must equal the two contracts' traceability tables "
        "name by name (C-205); declared-only=%r module-only=%r"
        % (sorted(declared_names - module_names), sorted(module_names - declared_names))
    )

    # (4) the status carriers.
    old_index = _table_rows(_show(base, CARRIERS[0]) or "")
    new_index = _table_rows(_show(end, CARRIERS[0]) or "")
    assert old_index and new_index, "the feature registry must parse at both bounds"
    changed_rows = sorted(
        key for key in set(old_index) | set(new_index)
        if old_index.get(key) != new_index.get(key)
    )
    readings.append("registry rows changed: %r" % (changed_rows,))
    assert changed_rows == ["115"], (
        "the registry change may touch Feature 115's row only (C-205); changed rows: %r"
        % (changed_rows,)
    )
    old_cells = old_index["115"]
    new_cells = new_index["115"]
    assert len(old_cells) == len(new_cells), "the registry row must keep its column count"
    differing = [
        old_cells[i] for i in range(len(old_cells)) if old_cells[i] != new_cells[i]
    ]
    header = _table_rows(_show(base, CARRIERS[0]) or "").get("ID", [])
    allowed_columns = {"Status", "Last Updated"}
    differing_columns = []
    for index, (old, new) in enumerate(zip(old_cells, new_cells)):
        if old != new:
            column = header[index] if index < len(header) else "column-%d" % index
            differing_columns.append(column)
    readings.append("registry row 115 differing columns: %r" % (differing_columns,))
    assert differing and set(differing_columns) <= allowed_columns, (
        "only the Status and Last Updated cells of row 115 may change (C-205); differing "
        "columns: %r (cells %r)" % (differing_columns, differing)
    )

    old_detail = _show(base, DETAIL_REL) or ""
    new_detail = _show(end, DETAIL_REL) or ""
    status_match = re.search(r"(?m)^\*\*Status\*\*:\s*(.+?)\s*$", new_detail)
    assert status_match, "the feature detail must carry a `**Status**` line"
    domain = _status_domain()
    readings.append("detail status %r in domain %r" % (status_match.group(1), sorted(domain)))
    assert status_match.group(1) in domain, (
        "the detail's `**Status**` value must fall inside the closed status domain (C-205); "
        "value=%r domain=%r" % (status_match.group(1), sorted(domain))
    )
    canonical = "### Canonical Status State Machine (single source of truth)"
    old_block = "\n".join(_section_body(old_detail, canonical))
    new_block = "\n".join(_section_body(new_detail, canonical))
    readings.append("canonical projection block identical: %s" % (old_block == new_block))
    assert old_block and old_block == new_block, (
        "the detail's canonical status-machine projection block must stay byte-identical (C-205)"
    )
    old_h2 = {line for line in old_detail.splitlines() if line.startswith("## ")}
    new_h2 = {line for line in new_detail.splitlines() if line.startswith("## ")}
    readings.append("H2 sections removed: %r" % (sorted(old_h2 - new_h2),))
    assert not (old_h2 - new_h2), (
        "no existing H2 section of the detail may be removed (C-205); removed: %r"
        % (sorted(old_h2 - new_h2),)
    )
    entry_detail = _show(entry, DETAIL_REL) or ""
    slice_added, slice_removed = _changed_lines(entry, end, DETAIL_REL)
    allowed_line = re.compile(r"^\*\*(Status|Last Updated)\*\*:")
    review_headings = ("## Latest Review", "## Status Tracking")
    illegal = [
        line for line in slice_added + slice_removed
        if not allowed_line.match(line.strip())
        and not _in_sections(new_detail, line, review_headings)
        and not _in_sections(entry_detail, line, review_headings)
    ]
    readings.append("detail implement-slice changed lines %d / illegal %d"
                    % (len(slice_added) + len(slice_removed), len(illegal)))
    assert not illegal, (
        "inside the implement slice the detail may change only `**Status**` / `**Last Updated**` "
        "values, `## Latest Review` appends and `## Status Tracking` records (C-205); illegal: %r"
        % (illegal,)
    )

    # (5) this spec's directory.
    spec_rows = [(status, path) for status, path in rows if path.startswith(SPEC_REL)]
    undeclared = [
        (status, path) for status, path in spec_rows
        if not (
            path[len(SPEC_REL):] in DECLARED_SPEC_ARTIFACTS
            or path[len(SPEC_REL):].startswith(DECLARED_SPEC_PREFIXES)
        )
    ]
    readings.append("spec-directory entries %d / undeclared %d" % (len(spec_rows), len(undeclared)))
    assert not undeclared, (
        "this spec's directory may change only inside its declared artifact vocabulary (C-205); "
        "undeclared: %r" % (undeclared,)
    )
    destructive = [
        (status, path) for status, path in spec_rows
        if status.startswith("D") or status.startswith("R")
    ]
    assert not destructive, (
        "no deletion or rename inside this spec's directory (C-205); found %r" % (destructive,)
    )
    slice_rows = [
        (status, path) for status, path in _name_status(entry, end)
        if path.startswith(SPEC_REL)
    ]
    illegal_slice = [
        (status, path) for status, path in slice_rows
        if not any(
            path[len(SPEC_REL):] == item or path[len(SPEC_REL):].startswith(item)
            for item in IMPLEMENT_SLICE_ALLOWED
        )
    ]
    readings.append("implement-slice spec entries %d / illegal %d"
                    % (len(slice_rows), len(illegal_slice)))
    assert not illegal_slice, (
        "inside the implement slice only verification.md, coverage-baseline.txt, notes/, "
        "test-evidence/ and tasks.md may change (C-205); illegal: %r" % (illegal_slice,)
    )
    old_tasks = (_show(entry, SPEC_REL + "tasks.md") or "").splitlines()
    new_tasks = (_show(end, SPEC_REL + "tasks.md") or "").splitlines()
    assert old_tasks and new_tasks, "tasks.md must parse at both slice bounds"

    def _strip(line: str) -> str:
        line = re.sub(r"^(\s*)- \[[ X>~]\] ", r"\1- ", line)
        return re.sub(r"\s*<!-- deferred: .*? -->\s*$", "", line)

    assert len(old_tasks) == len(new_tasks), (
        "tasks.md MUST NOT gain or lose a line inside the implement slice (C-205): %d → %d"
        % (len(old_tasks), len(new_tasks))
    )
    rewritten = [
        (old, new) for old, new in zip(old_tasks, new_tasks)
        if old != new and _strip(old) != _strip(new)
    ]
    readings.append("tasks.md slice lines changed %d / rewritten %d"
                    % (sum(1 for old, new in zip(old_tasks, new_tasks) if old != new),
                       len(rewritten)))
    assert not rewritten, (
        "tasks.md may change only by task-row sigils and a `[~]` row's trailing deferred comment "
        "(C-205); rewritten lines: %r" % (rewritten,)
    )

    # (6) stage accounting.
    sys.path.insert(0, str(ROOT / "scripts" / "python"))
    try:
        import declaration_reader
        statement = declaration_reader.load_fact(
            str(ROOT), "runtime-store-layout")["body"]["statement"]
    finally:
        sys.path.pop(0)
    accounting = [
        (status, path) for status, path in rows
        if any(path.startswith(root) for root in DECLARED_ACCOUNTING_ROOTS)
    ]
    added_total = sum(1 for status, _path in rows if status.startswith("A"))
    readings.append("stage-accounting entries %d of %d judged entries (added entries in range %d)"
                    % (len(accounting), len(rows), added_total))
    deleted = [(status, path) for status, path in accounting if status.startswith("D")]
    assert not deleted, "no existing record may be deleted (C-205); deleted: %r" % (deleted,)
    for status, path in accounting:
        if not status.startswith("A"):
            continue
        full = ROOT / path
        assert full.is_file() and full.stat().st_size > 0, (
            "every added accounting record must be a non-empty single entry (C-205): %s" % path
        )
        store = path.split("/")[1] if path.startswith(".specify/") else ""
        non_content = statement["stores"].get(store, {}).get("non_content", []) or []
        rel_in_store = "/".join(path.split("/")[2:])
        hit = [item for item in non_content
               if rel_in_store == item or rel_in_store.endswith("/" + item)
               or (item.startswith("*") and rel_in_store.endswith(item[1:]))]
        assert not hit, (
            "the added record %s hits the store's declared non_content list (C-205): %r"
            % (path, hit)
        )
        if path.endswith(".json"):
            try:
                json.loads(_text(full))
            except ValueError as exc:
                raise AssertionError(
                    "a JSON-store record must parse with json.load (C-205): %s (%s)" % (path, exc)
                )
        else:
            head = _text(full).lstrip()
            assert head.startswith("---") or head.startswith("#"), (
                "a Markdown/YAML-store record must open with the same head form as its siblings "
                "(C-205): %s" % path
            )

    print("in-set structural invariant readings:")
    for line in readings:
        print("  " + line)
    print("declared copies %d / accounting roots %d / judged entries %d"
          % (len(DECLARED_COPIES), len(DECLARED_ACCOUNTING_ROOTS), len(rows)))
