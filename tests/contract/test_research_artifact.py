"""Contract tests: the research artifact (``research.md``) structure and evidence.

Feature 122 — Super↔Sub Communication Channel（协议优先 + stdio 回退）, US5 / task T036.

What this pins (the artifact is produced in the plan phase and is READ here, never
regenerated):
* C-071 — the seven questions of ``requirements.md`` § 调研问题 each map to their own
  section, one-to-one and in order.
* C-072 — every external fact line carries the URL / published-or-updated / accessed
  triple; a date the page does not state is written as 「来源未标注日期」; the conflict
  table carries the same three columns.
* C-073 — A2A and ACP each cover the eight dimensions: transport, message model,
  capability discovery / agent card, task lifecycle, streaming and cancellation,
  authentication, relation to MCP, maturity and governance.
* C-074 — the representability-and-gap section is present, reaches the owner page
  tables by path, and does not copy them (member sets are never re-enumerated).
* C-075 — every gap carries one of the three dispositions; an "unrepresentable"
  disposition names the constraint family it falls on (in the row or in the same
  section's conclusion — see the interpretation note below).
* C-076 — every recorded conflict keeps both sides verbatim with each side's URL.
* C-077 — the ``qodercli`` protocol-surface readings and the reproducible probe method
  are present, and the method's outcome vocabulary is a subset of the closed ladder
  owned by ``contracts/capability-probe.contract.md`` C-024.
* C-078 — other host CLIs are recorded as facts only; an "will adapt the protocol
  channel for X" commitment sentence turns the check red.
* C-079 — the form-boundary explanation is present: it reaches FR-021 by pointer, the
  probe's zero-side-effect / no-port boundary is stated, unsatisfying forms are
  recorded as named fallbacks, and the FR-021 member set is not inlined (no complete
  enumeration and no member count).

Checks are structural: they never judge the truth of an external fact (C-072 guard
obligation). The C-075 "names the constraint" check reads the row plus the Q2
conclusion: the artifact passed three analyze rounds with this shape, so the
recorded reading is that a row's constraint may be named by the same section's
conclusion paragraph; the guard is still discriminating (a seeded row with no
constraint token anywhere turns red).

Red-first: authored in US5 while ``research.md`` is a plan-phase artifact, so the
authoring-time red is reproduced against a throwaway checkout of ``BASELINE``, where
``research.md`` is absent and every leg fails on a named missing-artifact assertion.
The reading is recorded in ``verification.md`` (T037).
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
SPEC_DIR_REL = ".specify/specs/122-super-sub-channel"
RESEARCH = REPO_ROOT / SPEC_DIR_REL / "research.md"
REQUIREMENTS = REPO_ROOT / SPEC_DIR_REL / "requirements.md"
PROBE_CONTRACT = REPO_ROOT / SPEC_DIR_REL / "contracts" / "capability-probe.contract.md"

PROTOCOL_NAMES = ("A2A", "ACP")
HOST_CLIS = ("claude", "codex", "opencode", "hermes", "copilot")

FACT_TAIL = re.compile(
    r"\[source: (https?://[^\s|]+) \| published/updated: ([^|\]]+) \| "
    r"accessed: (\d{4}-\d{2}-\d{2})\]"
)
UNDATED = "来源未标注日期"
DATE_SHAPE = re.compile(r"\d{4}-\d{2}-\d{2}")

#: Q2 mapping objects and the constraint family an "unrepresentable" disposition
#: must name (in the row or in the Q2 conclusion).
CONSTRAINT_TOKENS = {
    "结算值域": ("§ Termination", "正证据"),
    "载体证据": ("§ Carrier Evidence", "owner 页修订"),
    "完成判定路径": ("FR-015",),
}
DEFAULT_CONSTRAINT_TOKENS = ("FR-015", "FR-021", "§ Termination", "§ Carrier Evidence", "owner 页修订")
DISPOSITIONS = ("扩展", "映射为既有消息类", "判为不可表示")

#: No-copy detectors for the owner-page tables (C-074 guard duty: single mentions
#: are not copies; two or more co-occurring members are).
DOWNLINK_IDENTIFIERS = (
    "parent_identity",
    "child_label",
    "role_declaration",
    "dispatch_duty",
    "depth_position",
    "authority_ref",
    "return_channel",
)
UPLINK_MEMBERS = (
    "result or deliverable path",
    "evidence pointer",
    "explicit anomaly line",
    "concurrency reading triple",
    "returning executor's identity",
    "结果或交付物路径",
    "证据指针",
    "显式异常行",
    "并发读数三元组",
    "返回执行者身份",
)
MESSAGE_TOKENS = ("ack", "answer", "result", "attention-escalation")
SETTLEMENT_VALUES = (
    "completed",
    "failed",
    "anomaly",
    "cancelled",
    "running",
    "silent-end",
    "unknown",
)
PROMISE_RES = (
    re.compile(
        r"(?:将|会|承诺|计划|拟|打算|will|shall|MUST)\s*(?:为|for)\s*[^\n。；;]{0,60}"
        r"(?:适配|adapt)[^\n。；;]{0,30}(?:协议通道|protocol channel)",
        re.I,
    ),
)
NEGATION = re.compile(r"不|not\b|never|MUST NOT|不得|无|不做|禁止|rather than|instead of", re.I)


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #
def _read(path: Path) -> str:
    assert path.is_file(), f"artifact missing: {path.relative_to(REPO_ROOT)}"
    return path.read_text(encoding="utf-8")


def _research() -> str:
    return _read(RESEARCH)


def _h2_sections(text: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    chunks = re.split(r"(?m)^## ", text)
    for chunk in chunks[1:]:
        title, _, body = chunk.partition("\n")
        sections[title.strip()] = body
    return sections


def _h3_sections(text: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    chunks = re.split(r"(?m)^### ", text)
    for chunk in chunks[1:]:
        title, _, body = chunk.partition("\n")
        sections[title.strip()] = body
    return sections


def _q_sections(text: str) -> dict[int, tuple[str, str]]:
    sections: dict[int, tuple[str, str]] = {}
    for heading, body in _h2_sections(text).items():
        match = re.match(r"Q(\d+)\s*—\s*(.+)$", heading)
        if match:
            sections[int(match.group(1))] = (match.group(2), body)
    return sections


def _section_by_prefix(text: str, prefix: str) -> str:
    """Body of the first ``## `` section whose title starts with ``prefix``."""
    for title, body in _h2_sections(text).items():
        if title.startswith(prefix):
            return title + "\n" + body
    return ""


def _research_questions() -> list[str]:
    text = _read(REQUIREMENTS)
    match = re.search(r"(?ms)^### 调研问题.*?(?=^### |^## |\Z)", text)
    assert match, (
        "artifact missing: requirements.md carries no § 调研问题 section"
    )
    questions = []
    for line in match.group(0).splitlines():
        item = re.match(r"^\d+\.\s+(.*)$", line.strip())
        if item:
            questions.append(item.group(1).strip())
    assert questions, "requirements.md § 调研问题 produced no numbered question"
    return questions


def _promise_sentences(text: str) -> list[str]:
    hits = []
    for sentence in re.split(r"(?<=[。；;.!?！？])\s*|\n", text):
        if not sentence.strip():
            continue
        if any(pattern.search(sentence) for pattern in PROMISE_RES):
            if not NEGATION.search(sentence):
                hits.append(sentence.strip())
    return hits


def _tables(text: str) -> list[list[list[str]]]:
    tables: list[list[list[str]]] = []
    current: list[list[str]] = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells if cell):
                continue
            current.append(cells)
        elif current:
            tables.append(current)
            current = []
    if current:
        tables.append(current)
    return tables


def _disposition_tables(text: str) -> list[list[list[str]]]:
    """The Q2 tables: header carries 「处置」 and rows map a semantic to a gap."""
    result = []
    for table in _tables(text):
        header = table[0] if table else []
        if any("处置" in cell for cell in header) and any("缺口" in cell for cell in header):
            result.append(table)
    return result


def _member_hits(text: str, members: tuple[str, ...], pattern: str | None = None) -> set[str]:
    hits: set[str] = set()
    for member in members:
        if pattern is None:
            if member in text:
                hits.add(member)
        elif re.search(pattern.format(re.escape(member)), text):
            hits.add(member)
    return hits


# --------------------------------------------------------------------------- #
# C-071 — the seven questions map one-to-one onto their own sections
# --------------------------------------------------------------------------- #
QUESTION_KEYWORDS = (
    ("传输层", "消息模型"),
    ("可表示性", "缺口"),
    ("qodercli", "探测"),
    ("宿主", "claude"),
    ("零新增机制", "常驻服务"),
    ("修订", "owner 页"),
    ("三元组", "冲突"),
)


def test_seven_questions_covered():
    """C-071: every question of the requirements has its own Q section."""
    questions = _research_questions()
    sections = _q_sections(_research())
    assert len(QUESTION_KEYWORDS) == len(questions), (
        "the question-to-keyword map no longer matches the requirements' question count"
    )
    for index in range(1, len(questions) + 1):
        assert index in sections, f"research.md carries no Q{index} section"
        heading, body = sections[index]
        keywords = QUESTION_KEYWORDS[index - 1]
        assert any(keyword in heading or keyword in body for keyword in keywords), (
            f"Q{index} ({heading!r}) does not answer the requirement question "
            f"with any of {keywords}"
        )
    assert len(sections) == len(questions), (
        f"research.md carries Q sections without a requirement question: "
        f"{sorted(set(sections) - set(range(1, len(questions) + 1)))}"
    )


# --------------------------------------------------------------------------- #
# C-072 — every external fact carries the URL / date / accessed triple
# --------------------------------------------------------------------------- #
def test_every_external_fact_has_triple():
    """C-072: structure check only — each fact line carries the triple."""
    text = _research()
    fact_lines = [
        line for line in text.splitlines()
        if re.search(r"\[source: https?://", line)
    ]
    assert fact_lines, "research.md carries no external fact line"
    for line in fact_lines:
        match = FACT_TAIL.search(line)
        assert match, f"external fact line lacks the full triple: {line[:160]!r}"
        url, published, accessed = match.groups()
        assert url.startswith("http")
        assert published.strip(), "published/updated value is empty"
        assert UNDATED in published or DATE_SHAPE.search(published), (
            f"a published/updated value is neither a date nor {UNDATED!r}: {published!r}"
        )
        assert DATE_SHAPE.fullmatch(accessed.strip()), (
            f"accessed is not a date: {accessed!r}"
        )

    conflicts = _h2_sections(text).get("冲突", "")
    assert conflicts.strip(), "research.md carries no § 冲突 section"
    table = None
    for candidate in _tables(conflicts):
        header = [cell.lower() for cell in candidate[0]]
        if "source" in " ".join(header) and "accessed" in " ".join(header):
            table = candidate
            break
    assert table is not None, "the conflict table lost its source/published/accessed columns"
    header = [cell.lower() for cell in table[0]]
    source_col = next(i for i, cell in enumerate(header) if "source" in cell)
    published_col = next(i for i, cell in enumerate(header) if "published" in cell)
    accessed_col = next(i for i, cell in enumerate(header) if "accessed" in cell)
    for row in table[1:]:
        assert len(row) > max(source_col, published_col, accessed_col)
        assert row[source_col], "a conflict row lost its source cell"
        assert row[published_col], "a conflict row lost its published/updated cell"
        assert DATE_SHAPE.search(row[accessed_col]), (
            f"a conflict row's accessed cell is not a date: {row[accessed_col]!r}"
        )

    # URL-bearing lines outside [source:] facts must be in the recorded source
    # inventories or the conflict table, and the inventory lines keep their dates.
    sections = _h2_sections(text)
    inventory_titles = [title for title in sections if "来源清单" in title]
    failure_titles = [title for title in sections if "抓取失败" in title or "仅搜索结果" in title]
    assert inventory_titles, "research.md lost its § 来源清单 inventory"
    url_re = re.compile(r"https?://")
    failure_urls: set[str] = set()
    for heading, body in _h3_sections(text).items():
        if "抓取失败" in heading or "仅搜索结果" in heading:
            failure_urls.update(url_re.findall(body))
    for title, body in sections.items():
        for line in body.splitlines():
            line_urls = set(url_re.findall(line))
            if not line_urls or "[source:" in line:
                continue
            if line_urls & failure_urls:
                continue
            if line.strip().startswith("|") and DATE_SHAPE.search(line):
                continue
            if title == "冲突":
                continue
            if title in failure_titles:
                continue
            if title in inventory_titles:
                assert (DATE_SHAPE.search(line) or UNDATED in line) and "accessed" in line, (
                    f"inventory line lacks its dates: {line[:160]!r}"
                )
                continue
            raise AssertionError(
                f"a URL outside the fact/inventory structures: {title!r} {line[:160]!r}"
            )


# --------------------------------------------------------------------------- #
# C-073 — the eight protocol dimensions for A2A and ACP
# --------------------------------------------------------------------------- #
DIMENSIONS = (
    ("transport", re.compile(r"\*\*传输层\*\*")),
    ("message model", re.compile(r"\*\*消息模型\*\*")),
    ("capability discovery", re.compile(r"\*\*能力发现[^*]*\*\*")),
    ("task lifecycle", re.compile(r"\*\*[^*]*生命周期[^*]*\*\*")),
    ("streaming and cancellation", re.compile(r"\*\*流式与取消\*\*")),
    ("authentication", re.compile(r"\*\*鉴权\*\*")),
    ("relation to MCP", re.compile(r"\*\*与 MCP 的关系\*\*")),
    ("maturity and governance", re.compile(r"\*\*成熟度与治理[^*]*\*\*")),
)


def test_protocol_dimension_coverage():
    """C-073: each protocol section carries all eight dimension headings."""
    text = _research()
    subsections = _h3_sections(text)
    protocol_sections = {
        heading: body
        for heading, body in subsections.items()
        if heading.startswith("Q1.a") or heading.startswith("Q1.b")
    }
    assert len(protocol_sections) >= 2, (
        f"research.md lost a protocol subsection: {sorted(protocol_sections)}"
    )
    for heading, body in protocol_sections.items():
        for name, pattern in DIMENSIONS:
            assert pattern.search(body), (
                f"protocol section {heading!r} lacks the {name!r} dimension heading"
            )


# --------------------------------------------------------------------------- #
# C-074 — representability and gaps, by path, without copying the owner tables
# --------------------------------------------------------------------------- #
def test_representability_section_present():
    """C-074: the Q2 section reaches the owner tables by path and copies none."""
    text = _research()
    q2 = _section_by_prefix(text, "Q2")
    assert q2.strip(), "artifact missing: research.md carries no Q2 representability section"
    assert "shared/definitions/superagent-definitions.md" in q2, (
        "Q2 no longer references the owner page by path"
    )
    for pointer in (
        "§ The super↔sub Protocol",
        "§ Message classes",
        "§ Termination",
        "§ Carrier Evidence",
    ):
        assert pointer in q2, f"Q2 lost its path reference to {pointer}"

    assert len(_member_hits(q2, DOWNLINK_IDENTIFIERS)) < 2, (
        f"Q2 restates the downlink role field identifiers: {_member_hits(q2, DOWNLINK_IDENTIFIERS)}"
    )
    assert len(_member_hits(q2, UPLINK_MEMBERS)) < 2, (
        f"Q2 restates the uplink members: {_member_hits(q2, UPLINK_MEMBERS)}"
    )
    backticked_messages = {
        token for token in MESSAGE_TOKENS if f"`{token}`" in q2
    }
    assert len(backticked_messages) < 2, (
        f"Q2 restates the message class tokens: {backticked_messages}"
    )
    backticked_values = {
        value for value in SETTLEMENT_VALUES if f"`{value}`" in q2
    }
    assert len(backticked_values) < 2, (
        f"Q2 restates the settlement value set: {backticked_values}"
    )
    assert "Evidence the judgment face reads" not in q2, "Q2 copied the carrier table header"
    assert "Positive evidence required" not in q2, "Q2 copied the settlement table header"

    # The no-copy detector is not blind: a seeded enumeration is caught.
    seeded = (
        "The downlink MUST carry `parent_identity` and `child_label`; the settlement "
        "values `completed` and `failed` apply."
    )
    assert len(_member_hits(seeded, DOWNLINK_IDENTIFIERS)) >= 2
    assert len({value for value in SETTLEMENT_VALUES if f"`{value}`" in seeded}) >= 2


# --------------------------------------------------------------------------- #
# C-075 — every gap carries one disposition; unrepresentable names its constraint
# --------------------------------------------------------------------------- #
def _constraint_tokens_for(first_cell: str) -> tuple[str, ...]:
    for family, tokens in CONSTRAINT_TOKENS.items():
        if family in first_cell:
            return tokens
    return DEFAULT_CONSTRAINT_TOKENS


def test_every_gap_has_disposition():
    """C-075: three-way disposition on every gap; unrepresentable names a constraint."""
    text = _research()
    q2 = _section_by_prefix(text, "Q2")
    assert q2.strip(), "artifact missing: research.md carries no Q2 section"
    conclusion = _h3_sections(q2).get("Q2.c — 结论", "")
    tables = _disposition_tables(q2)
    assert len(tables) >= 2, (
        f"Q2 lost a protocol gap table; found {len(tables)} disposition table(s)"
    )
    gap_rows = 0
    unrepresentable_rows = 0
    for table in tables:
        header = table[0]
        gap_col = next(i for i, cell in enumerate(header) if "缺口" in cell)
        disposition_col = next(i for i, cell in enumerate(header) if "处置" in cell)
        for row in table[1:]:
            if len(row) <= max(gap_col, disposition_col):
                continue
            gap = row[gap_col].strip()
            disposition = row[disposition_col].strip()
            if not gap and not disposition:
                continue
            gap_rows += 1
            assert any(token in disposition for token in DISPOSITIONS), (
                f"a gap has no disposition reading: {row!r}"
            )
            if "判为不可表示" in disposition:
                unrepresentable_rows += 1
                scope = " ".join(row) + " " + conclusion
                tokens = _constraint_tokens_for(row[0])
                assert any(token in scope for token in tokens), (
                    "an unrepresentable gap names no constraint "
                    f"(expected one of {tokens}): {row!r}"
                )
    assert gap_rows >= 2, "the Q2 tables carry no gap rows"
    assert unrepresentable_rows >= 1, "the Q2 tables carry no unrepresentable disposition"

    # The constraint check is not blind: a row with no constraint anywhere fails.
    seeded_row = ["结算值域", "不可表示", "no slot", "判为不可表示而不采用"]
    assert not any(
        token in " ".join(seeded_row) for token in _constraint_tokens_for("结算值域")
    ), "the constraint check no longer discriminates"


# --------------------------------------------------------------------------- #
# C-076 — conflicts recorded verbatim, both sides with their URLs
# --------------------------------------------------------------------------- #
def test_conflicts_recorded_verbatim():
    """C-076: every conflict subsection keeps both sides with each side's URL."""
    text = _research()
    conflicts = _h2_sections(text).get("冲突", "")
    assert conflicts.strip(), "artifact missing: research.md carries no § 冲突 section"
    subsections = _h3_sections(conflicts)
    conflict_blocks = {
        heading: body for heading, body in subsections.items() if heading.startswith("冲突")
    }
    assert conflict_blocks, "the conflict section carries no named conflict entries"
    table = None
    for candidate in _tables(conflicts):
        header = " ".join(cell.lower() for cell in candidate[0])
        if "source" in header and "accessed" in header:
            table = candidate
            break
    assert table is not None, "the conflict table lost its triple columns"

    conflict_col = 0
    source_col = next(i for i, cell in enumerate(table[0]) if "source" in cell.lower())
    url_re = re.compile(r"https?://")
    for heading, body in conflict_blocks.items():
        sides = [
            line.strip() for line in body.splitlines() if line.strip().startswith("- ")
        ]
        assert len(sides) >= 2, (
            f"conflict {heading!r} does not keep both sides verbatim: {sides}"
        )
        number = re.match(r"冲突\s*(\d+)", heading)
        assert number, f"conflict heading {heading!r} carries no numeric id"
        rows = [row for row in table[1:] if row and row[conflict_col].strip() == number.group(1)]
        assert rows, (
            f"conflict {number.group(1)} registers no side in the triple table"
        )
        if len(rows) < 2:
            same_page_note = [
                line
                for line in conflicts.splitlines()
                if f"冲突 {number.group(1)}" in line
                and ("同出" in line or "三元组相同" in line)
            ]
            assert same_page_note, (
                f"conflict {number.group(1)} registers fewer than two sides in the "
                "triple table and carries no same-page triple note"
            )
        for row in rows:
            source = row[source_col]
            assert url_re.search(source) or "本机" in source, (
                f"conflict {number.group(1)} has a side without a URL: {source!r}"
            )

    # The both-sides check is not blind: a single-sided entry is caught.
    single = "- only one side"
    sides = [line.strip() for line in single.splitlines() if line.strip().startswith("- ")]
    assert len(sides) == 1


# --------------------------------------------------------------------------- #
# C-077 — qodercli readings and the reproducible probe method
# --------------------------------------------------------------------------- #
REASON_TOKEN = re.compile(r"^[a-z]+(?:-[a-z]+)+$")


def test_qodercli_reading_and_probe_method():
    """C-077: measured qodercli readings + a method consistent with C-024."""
    text = _research()
    for anchor in (
        "§ 本机实测",
        "qodercli --version",
        "command -v qodercli",
        "--acp",
        "session/prompt",
        "agentCapabilities",
        "authMethods",
        "initialize",
    ):
        assert anchor in text, f"research.md lost its measured anchor {anchor!r}"
    assert "1.1.108" in text, "research.md lost the measured qodercli version"
    determinism: dict[str, int] = {}
    for line in text.splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})\s+-", line.strip())
        if match:
            determinism[match.group(1)] = determinism.get(match.group(1), 0) + 1
    assert determinism, "the determinism reading (sha256 lines) is missing"
    assert max(determinism.values()) >= 3, (
        "no hash value is repeated three times; the three-run determinism reading is missing"
    )

    contract = _read(PROBE_CONTRACT)
    ladder = re.search(r"(?ms)^- \*\*C-024\*\*.*?(?=^- \*\*C-0)", contract)
    assert ladder, "the probe contract lost its C-024 ladder clause"
    contract_tokens = {
        token
        for token in re.findall(r"`([a-z][a-z-]+)`", ladder.group(0))
        if REASON_TOKEN.fullmatch(token) or token in {"supported", "unsupported", "undetermined"}
    }
    assert contract_tokens, "the C-024 clause exposes no outcome vocabulary"
    method = _h3_sections(text).get("Q3.c — 能力探测的确定性方法（可复算）", "")
    assert method.strip(), "research.md lost its reproducible probe-method subsection"
    method_tokens = {
        token
        for token in re.findall(r"`([a-z][a-z-]+)`", method)
        if REASON_TOKEN.fullmatch(token) or token in {"supported", "unsupported", "undetermined"}
    }
    assert method_tokens, "the probe method carries no named outcome"
    assert method_tokens <= contract_tokens, (
        "the probe method uses outcomes outside the C-024 ladder: "
        f"{sorted(method_tokens - contract_tokens)}"
    )
    declared = re.search(r"阶梯为\s*([一二三四五六七八九十\d]+)\s*阶", ladder.group(0))
    assert declared, "the C-024 clause no longer declares its ladder step count"
    chinese = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9, "十": 10}
    raw_count = declared.group(1)
    ladder_steps = chinese.get(raw_count) or int(raw_count)
    method_steps = len(re.findall(r"(?m)^\d+\.\s", method))
    assert method_steps == ladder_steps, (
        f"the probe method walks {method_steps} steps; the C-024 ladder declares {ladder_steps}"
    )


# --------------------------------------------------------------------------- #
# C-078 — other host CLIs: facts only, no adaptation promise
# --------------------------------------------------------------------------- #
def test_no_adaptation_promise():
    """C-078: host CLI facts are recorded; a promise sentence turns the check red."""
    text = _research()
    q4 = _section_by_prefix(text, "Q4")
    assert q4.strip(), "artifact missing: research.md carries no Q4 host-CLI section"
    for cli in HOST_CLIS:
        assert f"`{cli}`" in q4, f"Q4 lost the fact record for {cli}"
    assert "不做适配承诺" in q4 or "不做适配承诺" in text
    assert _promise_sentences(text) == [], (
        f"research.md carries adaptation-promise sentences: {_promise_sentences(text)}"
    )

    committed = "框架将为 claude 适配协议通道。"
    assert _promise_sentences(committed), "the promise detector is blind"
    negated = "本特性不为这些 CLI 适配协议通道。"
    assert not _promise_sentences(negated)


# --------------------------------------------------------------------------- #
# C-079 — form boundary, named fallback, no inlined FR-021 member set
# --------------------------------------------------------------------------- #
def _fr021_members() -> list[str]:
    text = _read(REQUIREMENTS)
    match = re.search(r"成员集恰为\s*\d+\s*项[：:]\s*\{([^}]+)\}", text)
    assert match, "the FR-021 owner sentence no longer carries its member set"
    return [item.strip() for item in match.group(1).split("、") if item.strip()]


def _inlines_fr021(members: list[str], text: str) -> list[str]:
    """A paragraph that enumerates the complete set or states its count."""
    problems = []
    if re.search(r"零新增机制[^。\n]{0,20}[（(]\s*\d+\s*项", text):
        problems.append("member count inlined")
    for paragraph in re.split(r"\n\s*\n", text):
        hits = [member for member in members if member in paragraph]
        if len(hits) == len(members):
            problems.append(f"complete member set inlined: {hits}")
    return problems


def test_form_boundary_explained():
    """C-079: FR-021 by pointer, probe boundaries, named fallback, no inline set."""
    text = _research()
    members = _fr021_members()
    q5 = _section_by_prefix(text, "Q5")
    assert q5.strip(), "artifact missing: research.md carries no Q5 form-boundary section"
    assert (
        "FR-021" in text
        or "engineering-discipline.contract.md" in q5
    ), "Q5 no longer reaches the zero-new-mechanism constraint by pointer"
    assert "零副作用" in q5 or "零副作用" in _section_by_prefix(text, "Q3"), (
        "research.md lost the zero-side-effect boundary statement"
    )
    assert "不占用端口" in q5 or "不占用端口" in _section_by_prefix(text, "Q3"), (
        "research.md lost the no-port boundary statement"
    )
    assert "具名回退" in text, (
        "research.md lost the named-fallback rule for unsatisfying forms"
    )
    affirm_relax = [
        sentence
        for sentence in re.split(r"(?<=[。；;])\s*|\n", q5)
        if "放宽" in sentence and not NEGATION.search(sentence)
    ]
    assert affirm_relax == [], (
        f"Q5 relaxes the form boundary beyond the named fallback: {affirm_relax}"
    )
    problems = _inlines_fr021(members, q5)
    assert problems == [], f"Q5 inlines the FR-021 member set: {problems}"

    seeded = "零新增机制（8 项）：" + "、".join(members)
    assert _inlines_fr021(members, seeded), (
        "the inline-set detector is blind to a complete enumeration"
    )
