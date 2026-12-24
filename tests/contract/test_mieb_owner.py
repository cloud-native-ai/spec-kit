"""Contract guard — the MIEB owner document, its pointers and the ambient section (C-01…C-08).

Red-first: authored before ``shared/definitions/mieb-definitions.md`` exists (T014) and,
for the ambient legs, before the template section lands and the live file is regenerated.
Every leg fails on the missing subject itself — a named assertion on the absent owner,
section or heading — never on an import error: this module imports nothing from the
mechanism, reads Markdown as text, parses one Shared Strings row, and reads the engine
constant from the engine's source text (never importing the engine, C-42).

Legs and their clauses:

- C-01 — one owner document (source + mirror, byte-identical) whose sections appear in the
  contract's order; the ownership section names the owned fact classes and states that no
  other document defines them.
- C-02 — the closed five-member delta set, one decidable predicate and one required evidence
  kind per member, the user-scope membership rule and the efficiency/safety adjudication duty.
- C-03 / C-04 / C-05 — the atomic small-step bound (cap cited from the entry, never
  restated), the correction-only ceiling citing ``shared/guidelines/fast-fail.md`` § 分流判据
  by pointer, and the non-goals with their named refusal paths.
- C-06 — the evidence gate: the exact [[STR-001]] sentence (pinned three ways: specification,
  owner text, engine constant), the binary emission rule and the fail-closed reading reasons.
- C-11 / C-12 / C-13 — the two transient projections, the reading schema with its
  out-of-schema refusal, the degree meaning and the three verdicts with their allowance cited
  from the entry.
- C-07 — the five boundary paths named verbatim with the fact each keeps (this repository's
  measured paths), the no-second-mechanism statements, the zero-hit restatement scan, and the
  implement-entry SHA-256 baseline pins for the five boundary owners and the two read-only
  engines.
- C-08 — exactly one ``## MIEB (Make It Even Better · 我可以做的更好)`` section in the template
  and the regenerated live file, summary-plus-pointer form, no table, no sub-heading, no owner
  rule text and no cap value.
- C-47 — one surface per artifact class: single owner doc, single facts entry, single engine,
  five guard modules, no MIEB-named path outside the declared surfaces, stdlib-only engine.
"""
from __future__ import annotations

import hashlib
import importlib.util
import os
import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
OWNER = REPO_ROOT / "shared" / "definitions" / "mieb-definitions.md"
OWNER_MIRROR = REPO_ROOT / ".specify" / "shared" / "definitions" / "mieb-definitions.md"
ENTRY = REPO_ROOT / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
ENTRY_MIRROR = (
    REPO_ROOT / ".specify" / "shared" / "declarations" / "facts" / "mieb-activation.yaml"
)
ENGINE = REPO_ROOT / "scripts" / "python" / "mieb-assessment.py"
ENGINE_MIRROR = REPO_ROOT / ".specify" / "scripts" / "python" / "mieb-assessment.py"
SPEC_DIR = REPO_ROOT / ".specify" / "specs" / "130-mieb-bounded-overdelivery"
SPEC = SPEC_DIR / "requirements.md"
TEMPLATE = REPO_ROOT / "templates" / "instructions-template.md"
LIVE = REPO_ROOT / ".specify" / "instructions.md"
FIXTURE_ENTRY = (
    REPO_ROOT / "tests" / "fixtures" / "mieb" / "layer" / "shared" / "declarations"
    / "facts" / "mieb-activation.yaml"
)

DELTA_MEMBERS = ("typo", "omission", "semantic-error", "efficiency", "safety")
VERDICT_MEMBERS = ("off", "small", "bounded-max")

#: The five boundary owners by this repository's measured paths (FR-019 / C-07).
BOUNDARY_PATHS = (
    "shared/definitions/decision-definitions.md",
    "shared/guidelines/confirmation-gates.md",
    "shared/guidelines/fast-fail.md",
    "shared/definitions/context-management-definitions.md",
    "shared/definitions/prompt-adherence-definitions.md",
)

#: The fact each boundary keeps; each group carries bilingual alternatives.
BOUNDARY_FACT_TOKENS = {
    "shared/definitions/decision-definitions.md": (
        ("classes", "决策类别", "类别"),
        ("archive", "档案"),
        ("propagation", "传播"),
    ),
    "shared/guidelines/confirmation-gates.md": (
        ("two-level", "两级判据"),
        ("destructive", "破坏性"),
        ("governance-kept", "治理保留"),
        ("doubtful-strict", "存疑从严"),
    ),
    "shared/guidelines/fast-fail.md": (
        ("correction-versus-decision", "校正-裁定", "分流判据"),
        ("triage", "分流"),
    ),
    "shared/definitions/context-management-definitions.md": (
        ("layer model", "层模型"),
        ("no-persistence", "无持久化"),
        ("red line", "红线"),
    ),
    "shared/definitions/prompt-adherence-definitions.md": (
        ("adherence reading", "遵从度读数"),
        ("separate", "独立"),
    ),
}

#: Implement-entry SHA-256 baseline pins collected by T001 for the five integration owners
#: and the two read-only engines (C-07: byte-identical to the implement-entry baseline).
BASELINE_PINS = {
    "shared/definitions/decision-definitions.md":
        "977db095022af862ad41bcc9067df608577b88e8ebe08e71b8e11d033f09dbb7",
    "shared/guidelines/confirmation-gates.md":
        "edf7ad9984baabc6ef1dd45379b9bcc066845820d97eaa941851e8151340ee5e",
    "shared/guidelines/fast-fail.md":
        "fabf6e87c9af32241ad116089b81ec00e7ae56b068eae1a7bf1ba89cab75dba8",
    "shared/definitions/context-management-definitions.md":
        "473f5074d4f3c44e364d7176cb5e9049d63ea0ea1898a9a6b5ff17c80574768b",
    # 138 Agent Support Rebalance updated supported instruction aliases; re-measured (2026-12-24)
    "shared/definitions/prompt-adherence-definitions.md":
        "3e74fa66c0f5fad02e349ec237b53b41a24115f084dd5bdc854c2b281ebb64af",
    "scripts/python/context-audit.py":
        "ac5df853d34cf27cf86aff3d43a2757a34f883cb70938154f856d31e2807192e",
    "scripts/python/prompt-adherence.py":
        "ce0921538fdc0f797e8972e39004c356eaf35ed421555f24291ad2734039623e",
}

SECTION_HEADING = "## MIEB (Make It Even Better · 我可以做的更好)"
RUNTIME_OWNER = ".specify/shared/definitions/mieb-definitions.md"
ENGINE_RUNTIME = ".specify/scripts/python/mieb-assessment.py"

#: The twelve top-level sections, in the contract's order; each matcher is bilingual so the
#: order assertion survives an exact heading wording while still pinning one section per topic.
SECTION_MATCHERS = (
    ("Ownership", re.compile(r"(?i)ownership|归属|所有权")),
    ("Concept and purpose", re.compile(r"(?i)\bconcept\b|概念")),
    ("Allowed delta set", re.compile(r"(?i)delta set|增量集")),
    ("Small-step bound", re.compile(r"(?i)small[- ]step|小步")),
    ("Autonomous-decision ceiling", re.compile(r"(?i)decision ceiling|裁定上限|自主裁定")),
    ("Non-goals", re.compile(r"(?i)non[- ]goals?|非目标")),
    ("Evidence gate", re.compile(r"(?i)evidence gate|证据门")),
    ("Context projections", re.compile(r"(?i)projection|投影")),
    ("Reading schema", re.compile(r"(?i)reading schema|读数模式|读数\s*schema|读数")),
    ("Activation verdicts", re.compile(r"(?i)verdict|判决")),
    ("Degradation state", re.compile(r"(?i)degradation|降级")),
    ("Boundaries", re.compile(r"(?i)boundar|边界")),
)

RESTATEMENT_WIDTH = 12
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
_WORD_RE = re.compile(r"\S+")


# --------------------------------------------------------------------------- #
# red-first subject loaders (named failures, never import errors)
# --------------------------------------------------------------------------- #
def _owner_text():
    assert OWNER.is_file(), (
        "missing subject: shared/definitions/mieb-definitions.md is absent; the T008 owner "
        "guard has no subject until the owner document is authored (T014)"
    )
    return OWNER.read_text(encoding="utf-8")


def _entry_text():
    assert ENTRY.is_file(), (
        "missing subject: shared/declarations/facts/mieb-activation.yaml is absent; the owner "
        "guard reads the cap value from the entry at test time (T015)"
    )
    return ENTRY.read_text(encoding="utf-8")


def _require_engine_text():
    assert ENGINE.is_file(), (
        "missing subject: scripts/python/mieb-assessment.py is absent; the engine constant "
        "pin has no subject until the engine exists (T017+)"
    )
    return ENGINE.read_text(encoding="utf-8")


def _template_text():
    assert TEMPLATE.is_file(), "missing subject: templates/instructions-template.md is absent"
    return TEMPLATE.read_text(encoding="utf-8")


def _live_text():
    assert LIVE.is_file(), "missing subject: .specify/instructions.md is absent"
    return LIVE.read_text(encoding="utf-8")


def _h2_sections(text: str):
    """``[(title, body)]`` for each top-level ``## `` section."""
    sections = []
    title = None
    body = []
    for line in text.splitlines():
        if line.startswith("## ") and not line.startswith("### "):
            if title is not None:
                sections.append((title, "\n".join(body)))
            title = line[3:].strip()
            body = []
        elif title is not None:
            body.append(line)
    if title is not None:
        sections.append((title, "\n".join(body)))
    return sections


def _section_body(text: str, matcher: re.Pattern, label: str) -> str:
    for title, body in _h2_sections(text):
        if matcher.search(title):
            return body
    raise AssertionError(
        "missing subject: the owner document carries no %r section (C-01)" % label
    )


def _token_in(token: str, text: str) -> bool:
    return bool(
        re.search(
            r"(?<![A-Za-z0-9_-])" + re.escape(token) + r"(?![A-Za-z0-9_-])",
            text,
            re.IGNORECASE,
        )
    )


def _subsection_titles(section_body: str):
    return [
        _HEADING_RE.match(line).group(2).strip()
        for line in section_body.splitlines()
        if _HEADING_RE.match(line) and len(_HEADING_RE.match(line).group(1)) >= 3
    ]


def _matched_subheadings(section_body: str, members):
    """The member tokens carried by the section's ``###`` headings, in heading order."""
    matched = []
    for title in _subsection_titles(section_body):
        hits = [token for token in members if _token_in(token, title)]
        if len(hits) == 1:
            matched.append(hits[0])
        elif len(hits) > 1:
            raise AssertionError(
                "the sub-heading %r names more than one member %r (C-01/C-02)" % (title, hits)
            )
    return matched


def _subsection_body(section_body: str, token: str):
    lines = section_body.splitlines()
    for index, line in enumerate(lines):
        match = _HEADING_RE.match(line)
        if not match or len(match.group(1)) < 3:
            continue
        if not _token_in(token, match.group(2)):
            continue
        level = len(match.group(1))
        collected = []
        for tail in lines[index + 1:]:
            inner = _HEADING_RE.match(tail)
            if inner and len(inner.group(1)) <= level:
                break
            collected.append(tail)
        return "\n".join(collected)
    return None


def _cap_value():
    """The declared cap, read from the production entry at test time (never a literal here)."""
    text = _entry_text()
    match = re.search(r"(?m)^\s*per_run_cap:\s*(\d+)\s*$", text)
    assert match, "the facts entry declares no integer per_run_cap (C-10)"
    return int(match.group(1))


def _sentence_from_spec() -> str:
    assert SPEC.is_file(), "missing subject: the specification is absent: %s" % SPEC
    text = SPEC.read_text(encoding="utf-8")
    match = re.search(r'(?m)^\|\s*`STR-001`\s*\|\s*"([^"]+)"\s*\|', text)
    assert match, "the specification carries no STR-001 Shared Strings row"
    return match.group(1)


def _sentence_from_engine() -> str:
    text = _require_engine_text()
    match = re.search(r'(?m)^NO_OVER_DELIVERY_SENTENCE\s*=\s*"([^"]+)"\s*$', text)
    assert match, (
        "missing subject: the engine declares no NO_OVER_DELIVERY_SENTENCE constant (C-06)"
    )
    return match.group(1)


def _words(text: str):
    return _WORD_RE.findall(text)


def _shingles(text: str, width: int = RESTATEMENT_WIDTH):
    words = _words(text)
    return {
        " ".join(words[index:index + width])
        for index in range(len(words) - width + 1)
    }


def _restatement_hits(mieb_text: str):
    """Every copied 12+-word span, located per admitted boundary owner."""
    mieb_shingles = _shingles(mieb_text)
    hits = []
    for rel_path in BOUNDARY_PATHS:
        owner_path = REPO_ROOT / rel_path
        assert owner_path.is_file(), (
            "missing subject: admitted boundary owner is absent: %s" % rel_path
        )
        copied = sorted(_shingles(owner_path.read_text(encoding="utf-8")) & mieb_shingles)
        hits.extend((rel_path, span) for span in copied)
    return hits


def _copied_bullet_lines(mieb_text: str):
    """Copied closed-list proxy: a MIEB bullet identical to a boundary owner's bullet."""
    mieb_bullets = {
        line.strip()[2:].strip()
        for line in mieb_text.splitlines()
        if line.strip().startswith(("- ", "* ")) and len(_words(line.strip()[2:])) >= 3
    }
    hits = []
    for rel_path in BOUNDARY_PATHS:
        path = REPO_ROOT / rel_path
        for raw in path.read_text(encoding="utf-8").splitlines():
            stripped = raw.strip()
            if stripped.startswith(("- ", "* ")):
                item = stripped[2:].strip()
                if len(_words(item)) >= 3 and item in mieb_bullets:
                    hits.append((rel_path, item))
    return hits


def _tables(text: str):
    return re.findall(r"(?m)^\|.*$", text)


def _has_any(text: str, *alternatives: str) -> bool:
    lowered = text.lower()
    return any(alternative.lower() in lowered for alternative in alternatives)


# --------------------------------------------------------------------------- #
# C-01 — one owner document, source + mirror, in the contract's section order
# --------------------------------------------------------------------------- #
def test_owner_exists_at_source_and_mirror_and_is_byte_identical():
    text = _owner_text()
    assert text.strip(), "the owner document is empty"
    assert OWNER_MIRROR.is_file(), (
        "missing subject: the runtime mirror .specify/shared/definitions/mieb-definitions.md "
        "is absent; it is projected by sync-mirrors.py --write, never hand-edited (C-01)"
    )
    assert OWNER.read_bytes() == OWNER_MIRROR.read_bytes(), (
        "the owner document and its runtime mirror differ byte-wise (C-01)"
    )


def test_ownership_section_names_the_fact_classes_and_the_exclusivity():
    body = _section_body(_owner_text(), SECTION_MATCHERS[0][1], SECTION_MATCHERS[0][0])
    lowered = body.lower()
    for alternatives in (
        ("concept", "概念"),
        ("delta set", "增量集"),
        ("small-step", "小步界", "小步"),
        ("decision ceiling", "裁定上限"),
        ("non-goals", "非目标"),
        ("evidence gate", "证据门"),
        ("projection", "投影"),
        ("reading schema", "读数模式", "读数 schema"),
        ("verdict", "判决"),
        ("degradation state", "降级状态"),
        ("boundaries", "边界"),
    ):
        assert _has_any(lowered, *alternatives), (
            "the ownership section does not name the fact class %r it owns (C-01)"
            % (alternatives,)
        )
    assert _has_any(
        body,
        "no other document defines",
        "no other document",
        "无其他文档定义",
        "唯一 owner",
        "single owner",
    ), "the ownership section does not state that no other document defines these facts (C-01)"
    assert "shared/declarations/facts/mieb-activation.yaml" in body, (
        "the ownership section does not cite the facts entry for the machine-read domains (C-01)"
    )


def test_sections_appear_in_the_contract_order():
    headings = [title for title, _ in _h2_sections(_owner_text())]
    assert len(headings) == len(SECTION_MATCHERS), (
        "the owner carries %d top-level sections %r; the contract declares %d topics (C-01)"
        % (len(headings), headings, len(SECTION_MATCHERS))
    )
    for index, (heading, (label, matcher)) in enumerate(zip(headings, SECTION_MATCHERS)):
        assert matcher.search(heading), (
            "the owner's top-level section %d is %r; the contract order requires the %r "
            "section there (C-01)" % (index + 1, heading, label)
        )


# --------------------------------------------------------------------------- #
# C-02 — the closed five-member delta set
# --------------------------------------------------------------------------- #
def test_delta_set_is_closed_at_five_members_with_predicate_and_evidence():
    text = _owner_text()
    body = _section_body(text, SECTION_MATCHERS[2][1], SECTION_MATCHERS[2][0])
    matched = _matched_subheadings(body, DELTA_MEMBERS)
    assert tuple(matched) == DELTA_MEMBERS, (
        "the delta set headings are %r; the closed five are %r (C-02)"
        % (tuple(matched), DELTA_MEMBERS)
    )
    for member in DELTA_MEMBERS:
        member_body = _subsection_body(body, member)
        assert member_body is not None and member_body.strip(), (
            "the %r member carries no body (C-02)" % member
        )
        predicate = re.search(
            r"(?im)^\*\*(?:predicate|可判定谓词|谓词)[^*]*\*\*\s*[:：]?\s*(.+)$", member_body
        )
        evidence = re.search(
            r"(?im)^\*\*(?:required evidence|必需证据|证据类型)[^*]*\*\*\s*[:：]?\s*(.+)$",
            member_body,
        )
        assert predicate and predicate.group(1).strip(), (
            "the %r member states no decidable predicate (C-02)" % member
        )
        assert evidence and evidence.group(1).strip(), (
            "the %r member states no required evidence kind (C-02)" % member
        )
    lowered = body.lower()
    assert "user projection" in lowered or "用户投影" in body, (
        "the delta set does not state the user-scope membership rule (C-02)"
    )
    assert "not-in-user-scope" in body, (
        "the delta set does not name the out-of-scope refusal (C-02)"
    )
    assert "bearing" in lowered or "理由" in body, (
        "the delta set does not state the efficiency/safety adjudication duty (C-02)"
    )


# --------------------------------------------------------------------------- #
# C-03 / C-04 / C-05 — bound, ceiling, non-goals
# --------------------------------------------------------------------------- #
def test_small_step_bound_cites_the_entry_cap_without_restating_it():
    body = _section_body(_owner_text(), SECTION_MATCHERS[3][1], SECTION_MATCHERS[3][0])
    lowered = body.lower()
    assert "one instruction element" in lowered or "一个指令元素" in body, (
        "the bound section does not state the atomicity rule (one delta = one element, C-03)"
    )
    assert "small_step.per_run_cap" in body, (
        "the bound section does not cite the entry's small_step.per_run_cap (C-03)"
    )
    cap = _cap_value()
    hits = [
        line.strip()
        for line in body.splitlines()
        if re.search(r"(?<![\w.-])%d(?![\w.-])" % cap, line)
    ]
    assert not hits, (
        "the owner restates the entry's cap value %d (C-03/C-01): %r" % (cap, hits)
    )
    assert "beyond-step-bound" in body, (
        "the bound section does not name the over-bound refusal (C-03)"
    )
    assert _has_any(body, "never truncated", "不截断"), (
        "the bound section does not state the no-truncation rule (C-03)"
    )
    assert _has_any(body, "acceptance criterion", "验收判据"), (
        "the bound section does not state the no-requirement-change rule (C-03)"
    )


def test_correction_only_ceiling_points_at_the_fast_fail_owner():
    body = _section_body(_owner_text(), SECTION_MATCHERS[4][1], SECTION_MATCHERS[4][0])
    assert "shared/guidelines/fast-fail.md" in body, (
        "the ceiling does not cite the fast-fail owner by its framework-source path (C-04)"
    )
    assert "§ 分流判据" in body, "the ceiling does not cite the triage section by name (C-04)"
    lowered = body.lower()
    assert "decision-not-eligible" in body, (
        "the ceiling does not name the decision-class refusal reason (C-04)"
    )
    assert "correction" in lowered and "decision" in lowered, (
        "the ceiling does not state the corrections-only domain (C-04)"
    )
    assert _has_any(body, "disclosed", "披露") and _has_any(body, "review finding", "评审"), (
        "the ceiling does not state the per-candidate disclosure and review duty (C-04)"
    )


def test_non_goals_each_carry_a_named_refusal_path():
    body = _section_body(_owner_text(), SECTION_MATCHERS[5][1], SECTION_MATCHERS[5][0])
    bullets = [line for line in body.splitlines() if line.strip().startswith("- ")]
    assert len(bullets) >= 5, (
        "the non-goals section carries %d bullets; the contract lists six non-goals (C-05)"
        % len(bullets)
    )
    for token in (
        "not-in-user-scope",
        "reverses-explicit-decision",
        "beyond-step-bound",
        "outside-delta-set",
    ):
        assert token in body, "a non-goal carries no named refusal path %r (C-05)" % token
    assert _has_any(body, "disclosed", "披露"), (
        "the non-goals do not state the no-silent-delta disclosure rule (C-05)"
    )
    lowered = body.lower()
    assert _has_any(lowered, "requirement", "需求") and _has_any(
        lowered, "acceptance criterion", "验收判据"
    ), "the non-goals do not state the no-requirement-change rule (C-05)"


# --------------------------------------------------------------------------- #
# C-06 — the evidence gate and the three-way sentence pin
# --------------------------------------------------------------------------- #
def test_evidence_gate_states_the_exact_sentence_and_the_binary_rule():
    body = _section_body(_owner_text(), SECTION_MATCHERS[6][1], SECTION_MATCHERS[6][0])
    sentence = _sentence_from_spec()
    assert sentence in body, (
        "the evidence gate does not carry the exact [[STR-001]] sentence %r (C-06)" % sentence
    )
    lowered = body.lower()
    assert _has_any(lowered, "not be paraphrased", "must not be paraphrased", "不得改写"), (
        "the evidence gate does not forbid paraphrasing the sentence (C-06)"
    )
    assert _has_any(body, "zero deltas", "零增量") and "no-grounding-evidence" in body, (
        "the evidence gate does not state the binary sentence rule (C-06)"
    )
    assert "no-grounding" in body and "grounding-available" in body, (
        "the evidence gate does not name the two reading reasons (C-06/FR-009)"
    )
    assert _has_any(lowered, "resolvability", "可解析"), (
        "the evidence gate does not point at the single resolvability predicate (C-06)"
    )
    assert _has_any(lowered, "fail closed", "fails closed", "fail-closed", "失败关闭"), (
        "the evidence gate does not state the fail-closed rule (C-06)"
    )


def test_three_way_sentence_pin_is_byte_equal():
    spec_sentence = _sentence_from_spec()
    engine_sentence = _sentence_from_engine()
    assert spec_sentence == engine_sentence, (
        "the specification's STR-001 value %r differs from the engine constant %r (C-06)"
        % (spec_sentence, engine_sentence)
    )
    body = _section_body(_owner_text(), SECTION_MATCHERS[6][1], SECTION_MATCHERS[6][0])
    assert spec_sentence in body, (
        "the owner's evidence-gate text does not carry the byte-equal sentence %r (C-06)"
        % spec_sentence
    )


#: A fuzzy match of the protocol phrase: any case, any hyphen/space/underscore separator, and
#: a colon-like connector before the payload — so a paraphrase is caught while ordinary prose
#: that does not attempt the protocol phrase is not.
_SENTENCE_PARAPHRASE_RE = re.compile(
    r"(?i)no[-\s_]*over[-\s_]*delivery[^A-Za-z0-9]{0,4}no[-\s_]*grounding[-\s_]*evidence"
)


def _paraphrase_hits(text: str):
    """Every protocol-phrase occurrence whose bytes are not the exact mandated sentence."""
    sentence = _sentence_from_spec()
    hits = []
    for match in _SENTENCE_PARAPHRASE_RE.finditer(text):
        if match.group(0) != sentence:
            hits.append(match.group(0))
    return hits


def test_sentence_is_absent_from_the_entry_and_carries_no_paraphrase_or_relocation():
    sentence = _sentence_from_spec()

    entry_text = _entry_text()
    assert sentence not in entry_text, (
        "the facts entry carries the protocol sentence; the sentence is a prose constant owned "
        "by the owner document and the engine, never a value-domain member (C-06)"
    )
    assert _paraphrase_hits(entry_text) == [], (
        "the facts entry carries a paraphrase of the protocol sentence: %r"
        % _paraphrase_hits(entry_text)
    )

    surfaces = {
        "owner": _owner_text(),
        "facts entry": entry_text,
        "engine": _require_engine_text(),
        "template": _template_text(),
        "live instructions": _live_text(),
    }
    for label, text in surfaces.items():
        hits = _paraphrase_hits(text)
        assert hits == [], (
            "the %s carries a paraphrase of the mandated sentence %r: %r (C-06)"
            % (label, sentence, hits)
        )

    owner_text = surfaces["owner"]
    assert owner_text.count(sentence) == 1, (
        "the owner carries the mandated sentence %d times; exactly one declaration is allowed "
        "(C-06)" % owner_text.count(sentence)
    )
    gate = _section_body(owner_text, SECTION_MATCHERS[6][1], SECTION_MATCHERS[6][0])
    assert sentence in gate, (
        "the mandated sentence is declared outside the owner's evidence-gate section — a "
        "relocation (C-06)"
    )
    assert surfaces["engine"].count(sentence) == 1, (
        "the engine source carries the mandated sentence %d times; exactly one constant is "
        "allowed (C-06)" % surfaces["engine"].count(sentence)
    )
    for label in ("template", "live instructions"):
        assert sentence not in surfaces[label], (
            "the %s carries the protocol sentence verbatim; the ambient section is a pointer, "
            "not a second declaration (C-06/C-08)" % label
        )


def test_paraphrase_scan_is_not_blind():
    """Seeded proof: near misses are reported, the exact sentence and ordinary prose are not."""
    sentence = _sentence_from_spec()
    seeded = (
        "No over-delivery: no grounding-evidence",
        "no over delivery - no grounding evidence",
        "NO OVER-DELIVERY: NO GROUNDING EVIDENCE",
        "no_over_delivery: no_grounding_evidence",
    )
    for variant in seeded:
        assert _paraphrase_hits("prelude %s postlude" % variant) == [variant], (
            "the paraphrase scan missed the seeded near miss %r" % variant
        )
    clean = (
        "The disclosure records %s exactly.\n\n"
        "No over-delivery: the run applies no delta.\n" % sentence
    )
    assert _paraphrase_hits(clean) == [], (
        "the paraphrase scan flagged the exact sentence or ordinary prose: %r"
        % _paraphrase_hits(clean)
    )


# --------------------------------------------------------------------------- #
# C-11 / C-12 / C-13 — projections, reading schema, degree, verdicts
# --------------------------------------------------------------------------- #
def test_two_transient_projections_are_declared_and_pointer_bounded():
    body = _section_body(_owner_text(), SECTION_MATCHERS[7][1], SECTION_MATCHERS[7][0])
    lowered = body.lower()
    assert _has_any(lowered, "user-submitted", "user projection", "用户投影") and _has_any(
        lowered, "agent-held", "agent projection", "agent 投影"
    ), "the projections section does not declare the two transient projections (C-11)"
    assert "shared/definitions/context-management-definitions.md" in body, (
        "the projections section does not cite the context-management owner (C-11/FR-019)"
    )
    assert "items" in body and "explicit_decisions" in body, (
        "the projections section does not describe the user projection's fields (C-11)"
    )
    assert "observed" in body and "unreadable" in body, (
        "the projections section does not state the effective-observation rule (C-12)"
    )
    assert _has_any(lowered, "never persisted", "not persisted", "不持久化"), (
        "the projections section does not state the no-persistence rule (C-11)"
    )
    assert _has_any(lowered, "no store", "adds no store", "不新增存储", "无存储"), (
        "the projections section does not state that MIEB adds no store (C-11)"
    )


def test_reading_schema_is_closed_and_the_refusal_is_stated():
    body = _section_body(_owner_text(), SECTION_MATCHERS[8][1], SECTION_MATCHERS[8][0])
    for token in (
        "evaluation_state",
        "verdict",
        "degree",
        "reason",
        "grounding_evidence",
        "candidates",
        "disclosure",
        "applied_deltas",
    ):
        assert token in body, (
            "the reading schema does not name the closed field %r (C-25/C-26)" % token
        )
    for token in (
        "candidate",
        "category",
        "element",
        "change",
        "evidence",
        "bound_index",
        "bearing",
    ):
        assert token in body, (
            "the reading schema does not name the applied-delta field %r (C-25)" % token
        )
    lowered = body.lower()
    assert "stderr" in lowered and _has_any(lowered, "input-error", "退出码 2", "exit 2"), (
        "the reading schema does not state the out-of-schema refusal surface and exit (C-26)"
    )
    assert _has_any(lowered, "never coerc", "绝不强行规整", "never coerces"), (
        "the reading schema does not state that an out-of-schema reading is never coerced (C-26)"
    )
    assert _has_any(lowered, "byte-identical", "逐字节"), (
        "the reading schema does not state the repeated-invocation byte identity (C-26)"
    )


def test_three_verdicts_cite_the_entry_allowance_and_define_the_degree():
    text = _owner_text()
    body = _section_body(text, SECTION_MATCHERS[9][1], SECTION_MATCHERS[9][0])
    matched = _matched_subheadings(body, VERDICT_MEMBERS)
    assert tuple(matched) == VERDICT_MEMBERS, (
        "the verdict headings are %r; the closed three are %r (C-14)"
        % (tuple(matched), VERDICT_MEMBERS)
    )
    for member in VERDICT_MEMBERS:
        member_body = _subsection_body(body, member)
        assert member_body is not None and member_body.strip(), (
            "the %r verdict carries no body (C-14)" % member
        )
    assert "category_allowance" in body, (
        "the verdicts section does not cite the entry's per-verdict allowance (C-14)"
    )
    assert "grounding-gap-keys" in body, "the verdicts section does not name the degree metric"
    lowered = body.lower()
    assert _has_any(lowered, "eligibility", "资格") and _has_any(
        lowered, "user projection", "用户投影"
    ), "the verdicts section does not state that the user projection gates eligibility only"
    assert _has_any(lowered, "degree 0", "degree 为 0", "degree 0 时") and _has_any(
        lowered, "off"
    ), "the verdicts section does not state the degree-0 ⇔ off equivalence (C-13)"
    assert "bounded_max_at" in body, "the verdicts section does not cite the entry's threshold"
    assert _has_any(lowered, "never", "绝不") and _has_any(lowered, "unbounded", "无界"), (
        "the verdicts section does not state that bounded-max never means unbounded (C-14)"
    )
    assert not _tables(body), "the verdicts section carries a table; the allowance is cited (C-14)"


# --------------------------------------------------------------------------- #
# C-16 — the degradation state is explicit and never off
# --------------------------------------------------------------------------- #
def test_degradation_state_is_explicit_and_never_reported_as_off():
    body = _section_body(_owner_text(), SECTION_MATCHERS[10][1], SECTION_MATCHERS[10][0])
    lowered = body.lower()
    assert "not_evaluated" in body, "the degradation state is not named (C-16)"
    assert _has_any(lowered, "never", "绝不") and "off" in lowered, (
        "the degradation section does not state that a degraded run is never off (C-16)"
    )
    assert "exit" in lowered and "2" in body, (
        "the degradation section does not state the input-error exit (C-16)"
    )
    assert "zero" in lowered or "零" in body, (
        "the degradation section does not state the zero-candidate outcome (C-16)"
    )
    for token, alternatives in (
        ("facts", ("facts", "事实条目")),
        ("user", ("user", "用户投影")),
        ("agent", ("agent", "agent 投影")),
        ("candidate", ("candidate", "候选")),
    ):
        assert _has_any(lowered, *alternatives), (
            "the degradation section does not state the %r step of the precedence (C-16)"
            % token
        )
    assert _has_any(lowered, "first defect wins", "首个缺陷"), (
        "the degradation section does not state the first-defect-wins rule (C-16)"
    )


# --------------------------------------------------------------------------- #
# C-07 — five boundaries by pointer, baseline pins and the restatement scan
# --------------------------------------------------------------------------- #
def test_five_boundary_paths_are_named_verbatim_with_their_kept_facts():
    body = _section_body(_owner_text(), SECTION_MATCHERS[11][1], SECTION_MATCHERS[11][0])
    for rel_path in BOUNDARY_PATHS:
        assert rel_path in body, (
            "the boundaries section does not name %r (C-07)" % rel_path
        )
        for group in BOUNDARY_FACT_TOKENS[rel_path]:
            assert _has_any(body, *group), (
                "the boundaries section does not state the fact %r kept by %r (C-07)"
                % (group[0], rel_path)
            )
    lowered = body.lower()
    for alternatives in (
        ("no decision class", "不创建决策类别", "不新增决策类别"),
        ("context layer", "上下文层"),
        ("adherence signal", "遵从度信号"),
        ("store", "存储"),
    ):
        assert _has_any(lowered, *alternatives), (
            "the boundaries section does not state the no-second-mechanism clause %r "
            "(C-07/FR-019)" % (alternatives,)
        )
    assert "shared/declarations/facts/mieb-activation.yaml" in body, (
        "the boundaries section does not cite the facts entry for the machine-read domains "
        "(C-07)"
    )
    assert _has_any(lowered, "routes to the existing", "route to the existing", "路由到既有"), (
        "the boundaries section does not route a decision candidate to the existing owner "
        "(FR-006/C-04)"
    )


def test_restatement_scan_finds_no_copied_boundary_owner_text():
    text = _owner_text()
    hits = _restatement_hits(text)
    assert hits == [], (
        "the owner copies boundary-owner text (comparison unit: a contiguous span of %d or "
        "more words; admitted set: the five boundary owners; threshold: zero): %r"
        % (RESTATEMENT_WIDTH, hits[:5])
    )
    bullets = _copied_bullet_lines(text)
    assert bullets == [], (
        "the owner copies boundary-owner bullet lines (a copied closed list, C-07): %r"
        % bullets[:5]
    )
    assert not _tables(text), "the owner document carries a copied table (C-07)"


def test_restatement_scan_is_not_blind():
    """A planted 12-word span from an admitted owner must be reported (the scan has teeth)."""
    owner_text = _owner_text()
    owner_source = (REPO_ROOT / BOUNDARY_PATHS[2]).read_text(encoding="utf-8")
    words = _words(owner_source)
    assert len(words) > RESTATEMENT_WIDTH, "the fast-fail owner is too short to seed a span"
    seed = " ".join(words[:RESTATEMENT_WIDTH])
    planted = "%s\n\n%s\n" % (owner_text, seed)
    hits = _restatement_hits(planted)
    assert hits and any(span == seed for _, span in hits), (
        "a planted 12-word span from %r was not reported; the restatement scan is blind"
        % BOUNDARY_PATHS[2]
    )


# --------------------------------------------------------------------------- #
# C-07 — implement-entry SHA-256 baseline pins (five owners + two read-only engines)
# --------------------------------------------------------------------------- #
def test_boundary_owner_and_read_only_engine_bytes_match_the_t001_baseline():
    assert len(BASELINE_PINS) == 7, (
        "the baseline pin roster carries %d entries; five owners + two read-only engines = 7"
        % len(BASELINE_PINS)
    )
    for rel_path, expected in BASELINE_PINS.items():
        path = REPO_ROOT / rel_path
        assert path.is_file(), "missing subject: boundary file %s is absent" % rel_path
        measured = hashlib.sha256(path.read_bytes()).hexdigest()
        assert measured == expected, (
            "boundary file %r moved: %s != the T001 implement-entry baseline %s (C-07)"
            % (rel_path, measured, expected)
        )


# --------------------------------------------------------------------------- #
# C-08 — the ambient section
# --------------------------------------------------------------------------- #
def _ambient_body(text: str) -> str:
    lines = text.splitlines()
    try:
        start = lines.index(SECTION_HEADING)
    except ValueError:
        raise AssertionError(
            "missing subject: the ambient MIEB section %r is absent from the surface under "
            "test; the clause cannot be judged until the section lands and the live file is "
            "regenerated (C-08)" % SECTION_HEADING
        ) from None
    end = len(lines)
    for index in range(start + 1, len(lines)):
        if lines[index].startswith("## ") or lines[index].startswith("# "):
            end = index
            break
    return "\n".join(lines[start + 1:end])


def test_ambient_section_exists_exactly_once_in_template_and_live_file():
    for name, text in (("template", _template_text()), ("live", _live_text())):
        count = text.count(SECTION_HEADING)
        if count == 0:
            raise AssertionError(
                "missing subject: the ambient MIEB section %r is absent from the %s file (C-08)"
                % (SECTION_HEADING, name)
            )
        assert count == 1, (
            "the %s file carries the MIEB section %d times; exactly one is required (C-08)"
            % (name, count)
        )
    template_headings = [
        line for line in _template_text().splitlines() if line.startswith("## MIEB")
    ]
    live_headings = [line for line in _live_text().splitlines() if line.startswith("## MIEB")]
    assert template_headings == live_headings == [SECTION_HEADING], (
        "the MIEB headings are not byte-equal across template and live file: %r vs %r (C-08)"
        % (template_headings, live_headings)
    )
    template_titles = [title for title, _ in _h2_sections(_template_text())]
    assert template_titles[-1] == SECTION_HEADING[3:], (
        "the MIEB section is not appended at the end of the template after the existing "
        "sections; last heading is %r (C-08)" % template_titles[-1]
    )


def test_ambient_section_is_summary_plus_pointer_with_no_table_and_no_owner_rule_text():
    body = _ambient_body(_template_text())
    assert RUNTIME_OWNER in body, (
        "the ambient section carries no runtime owner pointer %r (C-08)" % RUNTIME_OWNER
    )
    assert ENGINE_RUNTIME in body, (
        "the ambient section carries no engine entry line naming %r (C-08)" % ENGINE_RUNTIME
    )
    for option in ("--user-projection", "--agent-projection", "--candidates"):
        assert option in body, (
            "the engine entry line does not name the required input %r (C-08)" % option
        )
    assert not _tables(body), "the ambient section carries a table (C-08)"
    assert not [
        line for line in body.splitlines() if line.startswith("### ")
    ], "the ambient section carries a level-3 sub-heading; a single pointer section is required (C-08)"
    owner_text = _owner_text()
    copied_headings = [
        heading
        for heading in re.findall(r"(?m)^#{2,3} .+$", owner_text)
        if heading in body
    ]
    assert copied_headings == [], (
        "the ambient section reproduces the owner's heading(s) %r; it is a pointer, not a copy "
        "(C-08)" % copied_headings
    )
    copied = sorted(_shingles(owner_text) & _shingles(body))
    assert copied == [], (
        "the ambient section copies owner rule text (a contiguous span of %d+ words): %r"
        % (RESTATEMENT_WIDTH, copied[:3])
    )
    cap = _cap_value()
    assert not re.search(r"(?<![\w.-])%d(?![\w.-])" % cap, body), (
        "the ambient section carries the entry's cap value %d; the cap is never restated (C-08)"
        % cap
    )


# --------------------------------------------------------------------------- #
# C-47 — one surface per artifact class; no second mechanism
# --------------------------------------------------------------------------- #
GUARD_FILES = (
    "tests/contract/test_mieb_owner.py",
    "tests/contract/test_mieb_declarations.py",
    "tests/contract/test_mieb_engine.py",
    "tests/contract/test_mieb_readonly.py",
    "tests/contract/test_mieb_scenarios.py",
)

MIEB_ALLOWED_FILES = frozenset(
    (
        "shared/definitions/mieb-definitions.md",
        ".specify/shared/definitions/mieb-definitions.md",
        "shared/declarations/facts/mieb-activation.yaml",
        ".specify/shared/declarations/facts/mieb-activation.yaml",
        "scripts/python/mieb-assessment.py",
        ".specify/scripts/python/mieb-assessment.py",
        ".specify/features/130-mieb-bounded-overdelivery.md",
        ".qoder/agents/sdd-observer-130-mieb-bounded-overdelivery.agent.md",
        ".specify/agents/instances/sdd-observer-130-mieb-bounded-overdelivery.agent.md",
        # 131's US6 evidence file records the shared ambient-instructions check that names MIEB;
        # it is another line's dated record, not a surface of this feature.
        ".specify/specs/131-pre-action-structure-review/test-evidence/us6-mieb-instructions.txt",
    )
    + GUARD_FILES
)

MIEB_ALLOWED_ROOTS = (
    "tests/fixtures/mieb",
    ".specify/specs/130-mieb-bounded-overdelivery",
    ".specify/retention/closeout",
)

_WALK_EXCLUDE_COMPONENTS = frozenset(
    (
        ".git", "__pycache__", ".pytest_cache", "node_modules", ".venv", "venv",
        "build", "dist", ".mypy_cache", ".ruff_cache",
    )
)
#: Driver runtime state (line state spines are named after the line id, which carries the
#: feature slug) and dispatch scratch are not product surfaces; excluded so the walk agrees
#: between a feature worktree and the integrated master tree.
_WALK_EXCLUDE_ROOTS = (".specify/.tmp", ".specify/state")


def _mieb_named_paths():
    offenders = []
    for dirpath, dirnames, filenames in os.walk(REPO_ROOT):
        rel_dir = Path(dirpath).relative_to(REPO_ROOT).as_posix()
        if rel_dir == ".":
            rel_dir = ""
        kept = []
        for name in dirnames:
            if name in _WALK_EXCLUDE_COMPONENTS:
                continue
            child = (rel_dir + "/" + name).lstrip("/")
            if any(
                child == root or child.startswith(root + "/") for root in _WALK_EXCLUDE_ROOTS
            ):
                continue
            kept.append(name)
        dirnames[:] = sorted(kept)
        for name in sorted(filenames):
            if "mieb" not in name.lower():
                continue
            rel = (rel_dir + "/" + name).lstrip("/")
            if rel in MIEB_ALLOWED_FILES:
                continue
            if any(
                rel == root or rel.startswith(root + "/") for root in MIEB_ALLOWED_ROOTS
            ):
                continue
            offenders.append(rel)
    return sorted(offenders)


def test_the_artifact_classes_are_single_instances():
    assert OWNER.is_file(), (
        "missing subject: shared/definitions/mieb-definitions.md is absent; exactly one owner "
        "document is required (C-47)"
    )
    assert ENTRY.is_file(), (
        "missing subject: shared/declarations/facts/mieb-activation.yaml is absent; exactly "
        "one facts entry is required (C-47)"
    )
    assert ENGINE.is_file(), (
        "missing subject: scripts/python/mieb-assessment.py is absent; exactly one engine is "
        "required (C-47)"
    )
    owner_docs = sorted(p.name for p in (REPO_ROOT / "shared" / "definitions").glob("*mieb*"))
    assert owner_docs == ["mieb-definitions.md"], (
        "the owner-document class carries %r; exactly one owner is allowed (C-47)"
        % owner_docs
    )
    entries = sorted(
        p.name for p in (REPO_ROOT / "shared" / "declarations" / "facts").glob("*mieb*")
    )
    assert entries == ["mieb-activation.yaml"], (
        "the facts-entry class carries %r; exactly one entry is allowed (C-47)" % entries
    )
    engines = sorted(p.name for p in (REPO_ROOT / "scripts" / "python").glob("*mieb*"))
    assert engines == ["mieb-assessment.py"], (
        "the engine class carries %r; exactly one engine is allowed (C-47)" % engines
    )
    guards = sorted(p.name for p in (REPO_ROOT / "tests" / "contract").glob("test_mieb_*.py"))
    assert guards == sorted(Path(rel).name for rel in GUARD_FILES), (
        "the guard roster is %r; C-42 fixes five files — %r (C-47/C-42)"
        % (guards, sorted(Path(rel).name for rel in GUARD_FILES))
    )
    mirrors = (
        (
            ".specify/shared/definitions/mieb-definitions.md",
            "shared/definitions/mieb-definitions.md",
        ),
        (
            ".specify/shared/declarations/facts/mieb-activation.yaml",
            "shared/declarations/facts/mieb-activation.yaml",
        ),
        (
            ".specify/scripts/python/mieb-assessment.py",
            "scripts/python/mieb-assessment.py",
        ),
    )
    for mirror, source in mirrors:
        mirror_path = REPO_ROOT / mirror
        source_path = REPO_ROOT / source
        assert mirror_path.is_file(), (
            "missing subject: the declared mirror %r is absent (C-45)" % mirror
        )
        assert mirror_path.read_bytes() == source_path.read_bytes(), (
            "the mirror %r differs from %r; mirrors are generated, never hand-edited (C-45)"
            % (mirror, source)
        )


def test_no_mieb_named_artifact_outside_the_declared_surfaces():
    offenders = _mieb_named_paths()
    assert offenders == [], (
        "MIEB-named paths exist outside the declared surfaces — a second command, skill, "
        "store, registry, ledger, scheduler or artifact class was added (C-47): %r" % offenders
    )


def test_engine_is_stdlib_only_and_adds_no_network_or_dependency():
    text = _require_engine_text()
    imported = {
        name.split(".")[0]
        for name in re.findall(r"(?m)^\s*(?:from|import)\s+([A-Za-z_][A-Za-z0-9_.]*)", text)
    }
    allowed = {
        "__future__", "argparse", "json", "os", "sys", "pathlib", "re", "typing",
        "declaration_reader", "script_interface_cli",
    }
    assert imported <= allowed, (
        "the engine imports modules outside its declared stdlib + declaration-layer set: %r "
        "(C-47)" % sorted(imported - allowed)
    )
    for module in ("socket", "ssl", "urllib", "http", "requests", "httpx"):
        assert re.search(r"(?m)^\s*(?:from|import)\s+%s\b" % module, text) is None, (
            "the engine imports the network module %r; MIEB adds no network call (C-47)"
            % module
        )
    pyproject = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8").lower()
    assert "mieb" not in pyproject, (
        "pyproject.toml names the mechanism; the feature adds no dependency (C-47)"
    )


def _fact_statement():
    assert ENTRY.is_file(), (
        "missing subject: shared/declarations/facts/mieb-activation.yaml is absent (T015)"
    )
    reader_path = REPO_ROOT / "scripts" / "python" / "declaration_reader.py"
    assert reader_path.is_file(), "the declaration reader is absent: %s" % reader_path
    spec = importlib.util.spec_from_file_location("mieb_owner_reader", reader_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    try:
        return module.load_fact(str(REPO_ROOT), "mieb-activation")["body"]["statement"]
    except Exception as exc:  # DeclarationError / OSError — the entry is unreadable
        pytest.fail("the facts entry does not load through declaration_reader: %s" % exc)


def test_the_value_domains_are_declared_once():
    statement = _fact_statement()
    owner_text = _owner_text()
    expected_keys = [
        "verdicts", "evaluation_states", "category_allowance", "degree", "small_step",
        "projection", "candidate_classes", "dispositions", "reading_reasons",
        "rejection_reasons", "not_evaluated_reasons",
    ]
    assert list(statement) == expected_keys, (
        "the entry's declared domains are %r; the contract order is %r (C-10)"
        % (list(statement), expected_keys)
    )
    facts_dir = REPO_ROOT / "shared" / "declarations" / "facts"
    second_declarations = [
        path.name
        for path in sorted(facts_dir.glob("*.yaml"))
        if path.name != ENTRY.name
        and "category_allowance" in path.read_text(encoding="utf-8")
    ]
    assert second_declarations == [], (
        "a second facts entry declares the per-verdict category allowance domain: %r (C-47)"
        % second_declarations
    )
    for member in DELTA_MEMBERS + VERDICT_MEMBERS:
        count = sum(
            1
            for line in owner_text.splitlines()
            if _HEADING_RE.match(line)
            and len(_HEADING_RE.match(line).group(1)) == 3
            and _token_in(member, _HEADING_RE.match(line).group(2))
            and len(
                [
                    token
                    for token in DELTA_MEMBERS + VERDICT_MEMBERS
                    if _token_in(token, _HEADING_RE.match(line).group(2))
                ]
            ) == 1
        )
        assert count == 1, (
            "the owner declares the %r heading %d time(s); each member meaning has exactly one "
            "declaration point (C-47)" % (member, count)
        )
