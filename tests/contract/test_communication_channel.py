"""Contract tests: the communication channel owner section and its pointer surface.

Feature 122 — Super↔Sub Communication Channel（协议优先 + stdio 回退）, US1 / task T006.

What this pins
--------------
``shared/definitions/superagent-definitions.md`` newly gains ONE section,
``## Communication Channel (通信通道)`` (contracts/channel-owner.contract.md C-001), which is
the single normative defining body of: the closed two-member classification (C-002), the
scope boundary against the completion decision path (C-003 / C-004), the mechanically
decidable selection rule and its closed projection (C-005; the projection cells themselves
are pinned by test_channel_selection.py), the additive-field landing and the no-second-
surface obligation (C-011, with its channel-selection.contract.md C-044 companion: no second
state surface / registry / storage root / channel-specific log root), pointer-style reach of
the existing semantics instead of copied enumerations (C-012), the canonical term and its
``## Terminology Boundaries`` row (C-017), the exactly-one pointer line on
``subagent-definitions.md`` with ``framework-map.md`` untouched (C-018), and the existing
owner-page guards kept unbroken with source/mirror parity (C-019).

C-001's counting unit is "the normative defining body of the channel classification member
set" over the framework source tree (``shared/``, ``skills/``, ``scripts/``, ``templates/``,
``agents/``, ``src/``, ``docs/``) plus their ``.specify/`` mirror subtrees;
``.specify/specs/**`` is explicitly excluded. The mechanical discriminator implemented here
follows the measurement rule owned by ``requirements.md`` § Success Criteria:

(a) a paragraph inside the scan scope that (b) carries a normative word AND enumerates BOTH
classification members in backticked machine-identifier form, and (c) does not explicitly
defer the member set to the owner page inside the same paragraph. Byte-identical mirror
projections are exception (i) and are excluded by hash identity with their source.

Red-first (Constitution IV): authored before the T008 owner-section landing, so every leg
fails on the section being absent ("artifact missing") — never on an import error. The
seeded counter-samples call the pure classifiers directly, so the checks are proven not
blind without mutating the tree.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]

DEFS = REPO_ROOT / "shared" / "definitions"
OWNER_SRC = DEFS / "superagent-definitions.md"
OWNER_MIRROR = REPO_ROOT / ".specify" / "shared" / "definitions" / "superagent-definitions.md"
SUBAGENT_SRC = DEFS / "subagent-definitions.md"
FRAMEWORK_MAP = DEFS / "framework-map.md"

SECTION_HEADING = "## Communication Channel (通信通道)"

#: Framework delivery roots of C-001's scan range (``tests/`` is outside it; ``.specify/specs/**``
#: is outside it by construction because only the mirror roots below are scanned).
SCAN_ROOTS = ("shared", "skills", "scripts", "templates", "agents", "src", "docs")
MIRROR_ROOTS = (
    ".specify/shared",
    ".specify/skills",
    ".specify/scripts",
    ".specify/templates",
    ".specify/agents",
)
SCAN_SUFFIXES = frozenset({".md", ".py", ".sh", ".yaml", ".yml"})

MEMBER_PROTOCOL = "`protocol`"
MEMBER_STDIO = "`stdio`"
NORMATIVE_WORD = re.compile(r"MUST|封闭|恰有|定义|exactly|closed")
DEFERRAL_WORD = re.compile(r"按路径引用|by pointer|不拥有|让渡|reaches|referenc", re.I)
OWNER_PATH = "superagent-definitions.md"

#: The nine ``role-transition`` item-id slugs are owned by the owner page's existing section;
#: the channel section MUST NOT repeat them (C-019).
NINE_ITEM_SLUGS = (
    "role-activation-scope",
    "self-identity-parent-edge",
    "downward-obligation-checklist",
    "concurrency-budget-ref",
    "reporting-path",
    "state-carriers-writer-boundary",
    "attention-classes-escalation",
    "depth-remaining-prohibitions",
    "aggregate-return-contract",
)

#: The literal set is owned by tests/contract/test_superagent_definitions.py (FORBIDDEN_PAGE_TEXT);
#: duplicated here as test literals (allowed exception) so this module stays independently runnable.
FORBIDDEN_PAGE_TEXT = (
    "38912",
    "38,912",
    "INSTRUCTIONS_BUDGET_BYTES",
    "先想并发",
    "串行须具名理由并记读数",
    "汇报内容下限",
    "四要素",
    "收窄后的可判定谓词",
)

#: Existing semantics the channel section MUST reach by pointer, never copy (C-012). The tokens are
#: checked in backticked machine-identifier form only — prose may name the concepts.
COPIED_TOKEN_BAN = (
    # seven downlink role fields (§ The super↔sub Protocol)
    "`parent_identity`",
    "`child_label`",
    "`role_declaration`",
    "`dispatch_duty`",
    "`depth_position`",
    "`authority_ref`",
    "`return_channel`",
    # four message classes (§ Message classes)
    "`ack`",
    "`answer`",
    "`result`",
    "`attention-escalation`",
    # seven settlement values (§ Termination)
    "`completed`",
    "`failed`",
    "`anomaly`",
    "`cancelled`",
    "`silent-end`",
    "`running`",
    "`unknown`",
)

POINTER_TARGETS = (
    "§ The super↔sub Protocol",
    "Message classes",
    "§ Termination",
    "§ Carrier Evidence",
)

#: Path-shape predicate for C-044's added duty: no channel-specific log root, and no second
#: state surface / registry / storage root in the feature's declared surface (C-011).
SECOND_SURFACE_SHAPE = re.compile(
    r"(^|/)(channel[-_]?(logs?|state|registry|store|stores|queue)"
    r"|(logs?|state|registry|store|stores|queue)[-_]?channel)(/|$)",
    re.I,
)


def _read(path: Path) -> str:
    assert path.is_file(), f"missing required file: {path.relative_to(REPO_ROOT)}"
    return path.read_text(encoding="utf-8")


def _norm(text: str) -> str:
    return " ".join(text.split())


def _owner_text() -> str:
    return _read(OWNER_SRC)


def _channel_section() -> str:
    """Extract the ``## Communication Channel (通信通道)`` section from the owner page.

    Red-first: while T008 has not landed, the section is absent and this assertion is the
    failing reason — an artifact-missing failure, never a collection or import error.
    """
    lines = _owner_text().splitlines()
    start = next((i for i, line in enumerate(lines) if line.strip() == SECTION_HEADING), None)
    assert start is not None, (
        f"artifact missing: owner page carries no {SECTION_HEADING!r} section"
    )
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].startswith("## "):
            end = j
            break
    return "\n".join(lines[start:end])


def _paragraphs(text: str) -> list[str]:
    return [p for p in re.split(r"\n\s*\n", text) if p.strip()]


def _defining_paragraphs(text: str) -> list[str]:
    """Paragraphs that constitute a normative defining body of the member set (C-001 rule)."""
    hits = []
    for para in _paragraphs(text):
        if MEMBER_PROTOCOL not in para or MEMBER_STDIO not in para:
            continue
        if not NORMATIVE_WORD.search(para):
            continue
        if OWNER_PATH in para and DEFERRAL_WORD.search(para):
            continue
        hits.append(_norm(para))
    return hits


def _scan_sources() -> dict[str, bytes]:
    """C-001 scan scope with exception (i): byte-identical mirror projections are excluded."""
    sources: dict[str, bytes] = {}
    source_hashes: set[str] = set()
    for root in SCAN_ROOTS:
        base = REPO_ROOT / root
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if path.is_file() and path.suffix in SCAN_SUFFIXES:
                data = path.read_bytes()
                sources[path.relative_to(REPO_ROOT).as_posix()] = data
                source_hashes.add(hashlib.sha256(data).hexdigest())
    for root in MIRROR_ROOTS:
        base = REPO_ROOT / root
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*")):
            if path.is_file() and path.suffix in SCAN_SUFFIXES:
                data = path.read_bytes()
                if hashlib.sha256(data).hexdigest() in source_hashes:
                    continue
                sources[path.relative_to(REPO_ROOT).as_posix()] = data
    return sources


def _defining_body_offenders(sources: dict[str, bytes]) -> list[str]:
    return sorted(
        rel
        for rel, data in sources.items()
        if _defining_paragraphs(data.decode("utf-8", errors="ignore"))
    )


def _second_surface_offenders(paths: list[str]) -> list[str]:
    return [p for p in paths if SECOND_SURFACE_SHAPE.search(p)]


def _live_feature_surface() -> list[str]:
    """The feature's declared delivery/evidence surface, live on disk (C-044 companion scan)."""
    paths: list[str] = []
    for rel in (
        "shared/definitions/superagent-definitions.md",
        ".specify/shared/definitions/superagent-definitions.md",
        "shared/definitions/subagent-definitions.md",
        ".specify/shared/definitions/subagent-definitions.md",
        "tests/contract/test_communication_channel.py",
        "tests/fixtures/channel",
        ".specify/specs/122-super-sub-channel/notes",
        ".specify/specs/122-super-sub-channel/test-evidence",
    ):
        base = REPO_ROOT / rel
        paths.append(rel)
        if base.is_dir():
            paths.extend(p.relative_to(REPO_ROOT).as_posix() for p in sorted(base.rglob("*")))
    return paths


# --------------------------------------------------------------------------- #
# C-001 — the classification has exactly one defining body (owner page section)
# --------------------------------------------------------------------------- #
def test_single_defining_body():
    """The channel classification's normative defining body exists exactly once (owner page)."""
    section = _channel_section()
    assert _defining_paragraphs(section), (
        "the owner section carries no normative enumeration of both classification members"
    )

    sources = _scan_sources()
    offenders = _defining_body_offenders(sources)
    assert offenders == ["shared/definitions/superagent-definitions.md"], (
        "the channel classification has a defining body outside the owner page: "
        f"{[p for p in offenders if p != 'shared/definitions/superagent-definitions.md']}"
    )

    planted = (
        "The communication channel classification has exactly two members, `protocol` and "
        "`stdio`; the set is closed and MUST NOT be extended."
    )
    seeded = dict(sources)
    seeded["skills/planted-second-copy.md"] = planted.encode()
    assert _defining_body_offenders(seeded), (
        "a seeded second defining body inside the scan scope was not detected"
    )

    deferred = (
        "The channel classification (`protocol` / `stdio`) is owned by "
        "`shared/definitions/superagent-definitions.md` § Communication Channel; this "
        "surface reaches the member set by pointer and MUST NOT be read as owning it."
    )
    seeded_deferred = dict(sources)
    seeded_deferred["skills/pointer-usage.md"] = deferred.encode()
    assert _defining_body_offenders(seeded_deferred) == offenders, (
        "a pointer-style paragraph that defers the member set to the owner page was "
        "mis-counted as a definition"
    )


# --------------------------------------------------------------------------- #
# C-002 — closed two-member classification and the revision duty
# --------------------------------------------------------------------------- #
def test_closed_two_member_classification():
    section = _norm(_channel_section()).lower()
    assert MEMBER_PROTOCOL in section, "machine identifier `protocol` missing"
    assert MEMBER_STDIO in section, "machine identifier `stdio` missing"
    assert "exactly two machine identifiers" in section, (
        "the closed two-member count is not stated as exactly two machine identifiers"
    )
    assert "adding a member must be done by revising this page" in section, (
        "the member-addition revision duty is missing or paraphrased"
    )
    assert "must not extend the set on its own" in section, (
        "the no-self-extension duty is missing"
    )


# --------------------------------------------------------------------------- #
# C-003 — scope boundary: channel governs carriers, not the completion path
# --------------------------------------------------------------------------- #
def test_channel_scope_boundary_stated():
    section = _norm(_channel_section()).lower()
    assert "carrier of structured returns and message classification" in section, (
        "the governed scope (structured returns + message classification carrier) is missing"
    )
    assert "completion decision path" in section, "the completion decision path is not named"
    assert "independent of the channel" in section, (
        "the completion decision path is not declared channel-independent"
    )
    assert "present unchanged on both channels" in section, (
        "the unchanged-on-both-channels obligation is missing"
    )


# --------------------------------------------------------------------------- #
# C-004 — inadmissible protocol shapes are named and fall back
# --------------------------------------------------------------------------- #
def test_inadmissible_transport_named():
    section = _norm(_channel_section()).lower()
    assert "must not be adopted" in section, (
        "the MUST NOT adopt obligation for completion-path-replacing shapes is missing"
    )
    assert "`unsupported`" in _channel_section(), "the fallback reading `unsupported` is missing"
    assert "`transport-conflicts-completion-path`" in _channel_section(), (
        "the named fallback reason `transport-conflicts-completion-path` is missing"
    )


# --------------------------------------------------------------------------- #
# C-005 — selection rule: single owner, mechanically decidable
# --------------------------------------------------------------------------- #
def test_selection_rule_single_owner():
    raw = _channel_section()
    section = _norm(raw).lower()
    assert "inputs are the capability reading and the dispatch declaration `channel_preference`" in section, (
        "the selection inputs (reading + dispatch declaration) are missing"
    )
    assert "outputs are the channel identity and `channel_reason`" in section, (
        "the selection outputs (channel identity + channel_reason) are missing"
    )
    assert "must not be decided by an executor's self-description, executor type, model, tool list or prompt wording" in section, (
        "the non-deciders (self-description / executor type / model / tool list / wording) are missing"
    )
    assert "two fixed steps" in section and "the second must not override the first" in section, (
        "the fixed two-step order obligation is missing"
    )
    assert "set by the dispatching parent" in section, (
        "the channel_preference setter (the dispatching parent) is missing"
    )
    assert "`auto`" in raw and "`stdio-only`" in raw, (
        "the closed channel_preference values are missing"
    )


# --------------------------------------------------------------------------- #
# C-011 + C-044 — additive fields only; no second surface, no channel log root
# (one test, two independent assertion groups: breaking either turns it red)
# --------------------------------------------------------------------------- #
def test_additive_fields_only():
    raw = _channel_section()
    section = _norm(raw).lower()

    # --- C-011 group: the additive-field landing statement and its boundaries ---
    assert "additive fields on the existing carrier records" in section, (
        "C-011: additive fields on the existing carrier records are not declared"
    )
    assert "no second state surface, second registry or second storage root" in section, (
        "C-011: the no-second-surface member set is missing"
    )
    assert "must not become an eighth role field" in section, (
        "C-011: the eighth-role-field prohibition is missing"
    )
    assert "§ the super↔sub protocol" in section, (
        "C-011: the downlink field block is not reached by pointer"
    )
    assert "unchanged and remain readable" in section, (
        "C-011: the existing-record readability obligation is missing"
    )

    # --- C-044 group: no channel-specific log root; no second-surface path shapes ---
    assert "existing dispatch log directory" in section, (
        "C-044: the probe record's existing-directory landing is not stated"
    )
    assert "never a channel-specific log root" in section, (
        "C-044: the no-channel-specific-log-root obligation is missing"
    )
    assert _second_surface_offenders(_live_feature_surface()) == [], (
        "C-044: the feature surface contains a second-surface / channel-log-root path shape"
    )
    assert _second_surface_offenders(["channel-logs/probe-1.jsonl"]), (
        "C-044: a seeded channel-specific log root was not detected"
    )
    assert _second_surface_offenders([".specify/state/channel-registry/index.json"]), (
        "C-044: a seeded second state/registry root was not detected"
    )
    assert _second_surface_offenders(["logs/channel-probe.json"]) == [], (
        "C-044: a probe record file inside an existing log directory was mis-flagged"
    )


# --------------------------------------------------------------------------- #
# C-012 — existing semantics are reached by pointer, never copied
# --------------------------------------------------------------------------- #
def test_no_copied_protocol_semantics():
    raw = _channel_section()
    section = _norm(raw)
    missing = [target for target in POINTER_TARGETS if target not in section]
    assert not missing, f"existing sections not reached by pointer from the channel section: {missing}"
    assert "none of their member sets is copied" in section.lower(), (
        "the no-copied-semantics sentence is missing"
    )
    leaked = [token for token in COPIED_TOKEN_BAN if token in raw]
    assert not leaked, f"copied machine identifiers from existing owner sections: {leaked}"
    # The two closed tables of C-009 ARE owned here; the carrier-evidence row ids are not.
    assert "| c1 |" not in raw.lower() and "`c1`" not in raw.lower(), (
        "the carrier-evidence closed table's row ids were copied into the channel section"
    )


# --------------------------------------------------------------------------- #
# C-017 — terminology: canonical form + Terminology Boundaries row
# --------------------------------------------------------------------------- #
def test_terminology_boundary():
    raw = _channel_section()
    section = _norm(raw).lower()
    assert "通信通道（communication channel）" in section, (
        "the canonical term 通信通道（Communication Channel）is missing"
    )
    assert "反馈通道（feedback channel）" in section, (
        "the confusable glossary term 反馈通道（Feedback Channel）is not named"
    )
    assert "must not be conflated" in section, (
        "the MUST NOT conflate statement is missing"
    )

    page = _owner_text()
    assert page.count(SECTION_HEADING) == 1, (
        "the channel section heading must appear exactly once on the owner page"
    )
    rows = [
        line for line in page.splitlines()
        if line.strip().startswith("|") and "Communication Channel" in line
    ]
    assert rows, "## Terminology Boundaries carries no row pointing at the channel section"
    assert any("here" in row.lower() for row in rows), (
        "the Terminology Boundaries row does not resolve to 'here'"
    )


# --------------------------------------------------------------------------- #
# C-018 — pointer surface: exactly one pointer line; framework map untouched
# --------------------------------------------------------------------------- #
def test_pointer_surface():
    lines = _read(SUBAGENT_SRC).splitlines()
    pointer_lines = [line for line in lines if "Communication Channel" in line]
    assert len(pointer_lines) == 1, (
        f"subagent-definitions.md must carry exactly one channel pointer line, found {len(pointer_lines)}"
    )
    assert "superagent-definitions.md" in pointer_lines[0], (
        "the single pointer line does not resolve to the owner page"
    )

    framework_map = _read(FRAMEWORK_MAP)
    assert "Communication Channel" not in framework_map, (
        "framework-map.md carries a channel row; this feature must not modify that file (C-018)"
    )
    assert "通信通道" not in framework_map, (
        "framework-map.md carries a channel row; this feature must not modify that file (C-018)"
    )


# --------------------------------------------------------------------------- #
# C-019 — existing owner-page guards unbroken; source/mirror parity
# --------------------------------------------------------------------------- #
def test_owner_page_existing_guards_unbroken():
    page = _owner_text()
    leaked = [literal for literal in FORBIDDEN_PAGE_TEXT if literal in page]
    assert not leaked, f"owner page carries a forbidden literal from its existing guards: {leaked}"
    assert "## What a Subagent Is" not in page, (
        "the owner page gained a second subagent definition heading"
    )

    section = _channel_section()
    slug_leaks = [slug for slug in NINE_ITEM_SLUGS if slug in section]
    assert not slug_leaks, (
        f"the channel section repeats role-transition item-id slugs: {slug_leaks}"
    )

    assert OWNER_MIRROR.is_file(), (
        "missing runtime mirror: .specify/shared/definitions/superagent-definitions.md"
    )
    assert OWNER_SRC.read_bytes() == OWNER_MIRROR.read_bytes(), (
        "owner page drifted between framework source and runtime mirror; run "
        "python3 scripts/python/sync-mirrors.py --write --only shared"
    )