"""Contract guard — stage-prompt tool-batching / read-minimization discipline.

Owner text: `skills/external/sdd-loop-driver/references/stage-prompts.md` § 第②段
fenced block. Clause map: `contracts/prompt-discipline.contract.md` PD-01…PD-09.

Each of the five discipline categories has its own named test so a mutation that
removes one category (or the source pointer) turns a named test red. The guard
asserts category semantics, never a whole-block hash.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "skills" / "external" / "sdd-loop-driver"
PROMPTS = SKILL_DIR / "references" / "stage-prompts.md"
RECIPES = SKILL_DIR / "references" / "dispatch-recipes.md"
DECOMPOSITION = SKILL_DIR / "references" / "decomposition-model.md"
AGENTS_DIR = REPO_ROOT / "agents"
SHARED_WORKFLOW = REPO_ROOT / "shared" / "workflow"

TOKEN_EFFICIENCY_POINTER = ".specify/shared/guidelines/token-efficiency.md"
C11_ADJACENCY = re.compile(r"MUST[^.]*\.specify/|必须先读|运行时必读")
BANNED_CLIENT_PATTERNS = (
    re.compile(r"\b(?:req|requirement)\s+\d{3}\b", re.IGNORECASE),
    re.compile(r"\bFeature\s+\d{3}\b"),
    re.compile(r"\.specify/specs/\d{3}-"),
    re.compile(r"\.specify/features/\d{3}"),
)
THRESHOLD_VALUE_PATTERNS = (
    re.compile(r"(?:≤|<=)\s*100\b"),
    re.compile(r"\b100\s*行"),
    re.compile(r"\b10\s*KB\b", re.IGNORECASE),
)

SECOND_DEFINITION_SIGNATURES = (
    (
        "PD-02(a) fragmented shell reads",
        re.compile(r"碎片式|碎片读取|sed.*cat.*grep.*echo"),
    ),
    (
        "PD-02(b) same-batch read-only check merge",
        re.compile(r"同批.*只读检查|只读检查.*(?:合并|一次工具调用)"),
    ),
    (
        "PD-02(c) read only needed line ranges/clauses",
        re.compile(r"行段/条款|所需行段|整文件反复注入|整文件重复注入"),
    ),
    (
        "PD-02(d) one gate after batched writes",
        re.compile(r"批量落笔|一次跑校验门"),
    ),
    (
        "PD-03 source-pointer restatement",
        re.compile(
            r"(?:摘要优先|Summary-First|升级阶梯|Escalation Ladder).*"
            r"(?:token-efficiency\.md|sed|cat|grep|echo|Read|Grep|Glob)"
            r"|(?:token-efficiency\.md).*(?:摘要优先|Summary-First|升级阶梯|Escalation Ladder)"
        ),
    ),
)

pytestmark = pytest.mark.contract


def _section_after(text: str, heading_prefix: str, level: int) -> str:
    marker = "#" * level
    start = re.search(
        rf"(?m)^{marker}\s+{re.escape(heading_prefix)}[^\n]*$", text
    )
    assert start, f"heading missing: {marker} {heading_prefix}"
    tail = text[start.end():]
    nxt = re.search(rf"(?m)^#{{{2},{level}}}\s+", tail)
    return tail[: nxt.start()] if nxt else tail


def _discipline_section() -> str:
    text = PROMPTS.read_text(encoding="utf-8")
    return _section_after(text, "第②段", level=3)


def _discipline_block() -> str:
    section = _discipline_section()
    blocks = re.findall(r"```[A-Za-z0-9_-]*\n(.*?)\n```", section, re.DOTALL)
    assert blocks, (
        "PD-01 owner missing: stage-prompts.md § 第②段 carries no fenced discipline block"
    )
    return blocks[0]


# ---------------------------------------------------------------- PD-01


def test_pd01_owner_section_carries_the_fenced_discipline_block():
    block = _discipline_block()
    assert block.strip(), "PD-01: the 第②段 fenced discipline block is empty"
    assert "直接执行不要确认" in block, (
        "PD-01: the 第②段 fenced block lost its pinned G5 discipline line"
    )


# ---------------------------------------------------------------- PD-02


def test_pd02_a_bans_fragmented_shell_reads_and_prefers_batch_tools():
    block = _discipline_block()
    lines = [
        line
        for line in block.splitlines()
        if all(token in line for token in ("sed", "cat", "grep", "echo"))
    ]
    assert lines, (
        "PD-02(a) missing: no line bans sed/cat/grep/echo fragmented per-file reads"
    )
    line = lines[0]
    assert re.search(r"禁止|禁用|不得|MUST NOT|不要", line), (
        "PD-02(a) missing: the sed/cat/grep/echo line carries no ban marker"
    )
    assert all(token in line for token in ("Read", "Grep", "Glob")), (
        "PD-02(a) missing: the ban line must prefer Read/Grep/Glob"
    )
    assert "批量提取" in line or "单次脚本" in line or "一次脚本" in line, (
        "PD-02(a) missing: single-script batch extraction alternative"
    )


def test_pd02_b_merges_same_batch_read_only_checks_into_one_call():
    block = _discipline_block()
    matches = [
        line
        for line in block.splitlines()
        if "同批" in line
        and "只读" in line
        and "合并" in line
        and "一次" in line
    ]
    assert matches, (
        "PD-02(b) missing: same-batch read-only checks must merge into one tool call"
    )


def test_pd02_c_reads_needed_ranges_not_whole_file_reposts():
    block = _discipline_block()
    matches = [
        line
        for line in block.splitlines()
        if ("行段" in line or "条款" in line)
        and ("整文件" in line or "全文" in line)
        and (
            "反复注入" in line
            or "重复注入" in line
            or "不要" in line
            or "不得" in line
        )
    ]
    assert matches, (
        "PD-02(c) missing: read only the needed line ranges/clauses, not whole-file reposts"
    )


def test_pd02_d_runs_one_gate_after_batched_writes():
    block = _discipline_block()
    matches = [
        line
        for line in block.splitlines()
        if "批量落笔" in line
        and ("校验门" in line or "验证门" in line)
        and "一次" in line
    ]
    assert matches, (
        "PD-02(d) missing: run the gate once after batched writes"
    )


# ---------------------------------------------------------------- PD-03


def test_pd03_source_pointer_names_summary_first_and_escalation_ladder_no_threshold():
    block = _discipline_block()
    lines = [
        line for line in block.splitlines() if TOKEN_EFFICIENCY_POINTER in line
    ]
    assert lines, (
        f"PD-03 source pointer missing: the 第②段 block carries no "
        f"{TOKEN_EFFICIENCY_POINTER} pointer"
    )
    pointer_line = lines[0]
    assert "摘要优先" in pointer_line or "Summary-First" in pointer_line, (
        "PD-03 missing: the source pointer must name Summary-First (摘要优先)"
    )
    assert "升级阶梯" in pointer_line or "Escalation Ladder" in pointer_line, (
        "PD-03 missing: the source pointer must name Escalation Ladder (升级阶梯)"
    )
    for pattern in THRESHOLD_VALUE_PATTERNS:
        assert not pattern.search(block), (
            "PD-03 violated: the 第②段 block copies the owner's threshold value "
            f"({pattern.pattern}) instead of pointing at {TOKEN_EFFICIENCY_POINTER}"
        )


def test_pd03_pointer_line_keeps_c11_self_containment_adjacency():
    block = _discipline_block()
    lines = block.splitlines()
    idx = next(
        (i for i, line in enumerate(lines) if TOKEN_EFFICIENCY_POINTER in line), None
    )
    assert idx is not None, (
        "PD-03 source pointer missing: cannot check c11 adjacency without the pointer line"
    )
    context = lines[idx] + "|" + (lines[idx - 1] if idx > 0 else lines[idx])
    assert not C11_ADJACENCY.search(context), (
        "PD-03: the token-efficiency pointer line forms a c11 runtime-read adjacency "
        "(MUST[^.]*\\.specify/ | 必须先读 | 运行时必读)"
    )


# ---------------------------------------------------------------- PD-04


def _recipes_budget_section() -> str:
    text = RECIPES.read_text(encoding="utf-8")
    return _section_after(text, "阶段子代理预算与分段", level=2)


def _adjacent_surface_files():
    files = [RECIPES, DECOMPOSITION]
    for root in (AGENTS_DIR, SHARED_WORKFLOW):
        if root.is_dir():
            files.extend(sorted(p for p in root.rglob("*.md") if p.is_file()))
    return files


def test_pd04_adjacent_surfaces_point_at_the_owner():
    section = _recipes_budget_section()
    assert "stage-prompts.md" in section and "第②段" in section, (
        "PD-04 missing: dispatch-recipes.md § 阶段子代理预算与分段 carries no pointer "
        "to stage-prompts.md § 第②段"
    )
    model = DECOMPOSITION.read_text(encoding="utf-8")
    pointer_lines = [
        line
        for line in model.splitlines()
        if "stage-prompts.md" in line and "第②段" in line
    ]
    assert pointer_lines, (
        "PD-04 missing: decomposition-model.md carries no pointer to "
        "stage-prompts.md § 第②段"
    )


def test_pd04_adjacent_surfaces_do_not_restate_the_five_categories():
    hits = []
    for path in _adjacent_surface_files():
        text = path.read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            for label, pattern in SECOND_DEFINITION_SIGNATURES:
                if pattern.search(line):
                    rel = path.relative_to(REPO_ROOT).as_posix()
                    hits.append(f"{rel}:{lineno} [{label}] {line.strip()[:100]}")
    assert not hits, (
        "PD-04 violated: the five discipline categories must be defined only in "
        "stage-prompts.md § 第②段; second definition(s) found in adjacent surfaces:\n"
        + "\n".join(hits[:15])
    )


# ---------------------------------------------------------------- PD-08


def test_pd08_owner_and_added_pointers_are_client_neutral():
    text = PROMPTS.read_text(encoding="utf-8")
    hits = [
        f"stage-prompts.md: {m.group(0)}"
        for pattern in BANNED_CLIENT_PATTERNS
        for m in pattern.finditer(text)
    ]
    assert not hits, (
        "PD-08 violated: stage-prompts.md carries client-runtime references: "
        + str(hits[:10])
    )
    for path in (RECIPES, DECOMPOSITION):
        for lineno, line in enumerate(
            path.read_text(encoding="utf-8", errors="replace").splitlines(), 1
        ):
            if "stage-prompts.md" in line and "第②段" in line:
                bad = [
                    m.group(0)
                    for pattern in BANNED_CLIENT_PATTERNS
                    for m in pattern.finditer(line)
                ]
                assert not bad, (
                    f"PD-08 violated: {path.name}:{lineno} pointer line carries "
                    f"client-runtime references: {bad}"
                )
