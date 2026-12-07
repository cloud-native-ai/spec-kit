"""Contract test — TDD segment split (Feature 119, US3 / FR-006…FR-008, FR-022).

Owner text: `skills/external/sdd-loop-driver/references/dispatch-recipes.md`
§ 阶段子代理预算与分段 (the rule authored at T018). Clause map:
`contracts/tdd-segment-split.contract.md` C-201…C-206.

The reading is structural: the section is extracted and pinned — exactly one segment
rule (test-writing ↔ implementation+green boundary, sized per task row × measured
turns, replacing a stage-constant raise), pointer-only TDD order ownership, the
untouched existing literals (stage-level budget owner text and package-boundary
figures), the stricter decomposition bound still owned by `wp-gate.py`, zero
script/agent-template changes since the baseline commit, and byte parity of the
source/mirror pair.
"""

import filecmp
import re
import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
REFERENCES = REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "references"
RECIPES = REFERENCES / "dispatch-recipes.md"
MIRROR = (
    REPO_ROOT / ".specify" / "skills" / "sdd-loop-driver"
    / "references" / "dispatch-recipes.md"
)
WP_GATE = (
    REPO_ROOT / "skills" / "external" / "sdd-loop-driver" / "scripts" / "wp-gate.py"
)

BASELINE_COMMIT = "1d6a6a8e9"

#: The segment rule's unique marker — the scatter guard (C-205).
UNIQUE_MARKER = "TDD 重段切包（119）"

#: Existing literals the rule must leave byte-identical (C-203, C-205).
PINNED_LITERALS = (
    "阶段执行子代理的 `run-turn-budget` 统一为 **500**"
    "（owner：阶段执行角色族 `agents/sdd-<stage>-<role>.agent.md`",
    "**~10 任务/包（每包 ≤16）**",
    "大阶段（implement >40 任务，或契约 >80 条）",
)

pytestmark = pytest.mark.contract


def _section():
    text = RECIPES.read_text(encoding="utf-8")
    start = re.search(r"(?m)^##\s+阶段子代理预算与分段[^\n]*$", text)
    assert start, "§ 阶段子代理预算与分段 is missing from dispatch-recipes.md"
    tail = text[start.end():]
    nxt = re.search(r"(?m)^##\s+", tail)
    return tail[: nxt.start()] if nxt else tail


def _rule_line():
    lines = [line for line in _section().splitlines() if UNIQUE_MARKER in line]
    assert len(lines) == 1, (
        "the segment rule must be exactly one bullet in the section, found %d" % len(lines))
    return lines[0]


# --------------------------------------------------------------------------- #
# C-201: exactly one segment rule, test-writing ↔ implementation+green
# --------------------------------------------------------------------------- #

def test_the_rule_puts_the_package_boundary_between_test_writing_and_implementation():
    line = _rule_line()
    assert line.lstrip().startswith("- **" + UNIQUE_MARKER + "**"), (
        "the rule must be one bold-lead bullet: %r" % line[:60])
    assert "测试写作" in line and "实现 + 转绿" in line and "之间" in line
    assert "任务行" in line and "实测回合数" in line and "`run-turn-budget`" in line
    assert "替代再次上调阶段级常数" in line, (
        "the rule must replace stage-constant raises, not repeat them")
    assert "no-op" in line, "non-TDD stages must read as a no-op, never a forced split"


# --------------------------------------------------------------------------- #
# C-202: pointer-only TDD order ownership, no restated order
# --------------------------------------------------------------------------- #

def test_the_rule_points_at_the_tdd_order_owner_without_restating_the_order():
    line = _rule_line()
    assert "`.specify/constitution.md` § IV" in line
    assert "`skills/internal/implement-feature/SKILL.md` Step 6" in line
    assert not re.search(r"(?i)red[- ]green", line), (
        "the rule must not restate the TDD order")
    assert "→" not in line, "the rule must not reorder the TDD steps"
    for restated in ("先写测试", "先测试", "再实现", "最后重构"):
        assert restated not in line, "the rule restates the TDD order: %r" % restated


# --------------------------------------------------------------------------- #
# C-203: existing constants and the package boundary stay untouched
# --------------------------------------------------------------------------- #

def test_the_section_still_carries_the_stage_constant_and_package_boundary_literals():
    section = _section()
    for literal in PINNED_LITERALS:
        assert literal in section, (
            "an existing literal moved or was reworded: %r" % literal[:40])
    assert "`slot_cap_default`" in section
    assert "write_isolation=worktree" in section


def test_the_stricter_decomposition_bound_stays_with_wp_gate():
    gate = WP_GATE.read_text(encoding="utf-8")
    assert "tasks bound %d exceeds 8" in gate, (
        "the decomposition gate's task bound moved out of wp-gate.py")
    assert "clauses bound %d exceeds 40" in gate, (
        "the decomposition gate's clause bound moved out of wp-gate.py")
    section = _section()
    assert "exceeds 8" not in section, "the stricter bound must not be copied into the section"
    assert "≤8" not in section, "the stricter bound must not be copied into the section"
    assert "WG-09" not in section, "the stricter-bound owner must be a pointer, never restated"


# --------------------------------------------------------------------------- #
# C-205: the rule exists only in this section (scatter guard)
# --------------------------------------------------------------------------- #

def test_the_rule_marker_appears_once_across_the_driver_references():
    files = sorted(path for path in REFERENCES.rglob("*.md") if path.is_file())
    assert len(files) >= 10, "the references corpus collapsed"
    total = sum(path.read_text(encoding="utf-8").count(UNIQUE_MARKER) for path in files)
    assert total == 1, "the segment rule is scattered across the references (%d hits)" % total


# --------------------------------------------------------------------------- #
# C-204: zero script / agent-template changes since the baseline
# --------------------------------------------------------------------------- #

def test_zero_script_and_agent_template_changes_since_the_baseline():
    completed = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "diff", "--stat", BASELINE_COMMIT,
         "--", "scripts/", "agents/"],
        capture_output=True, text=True, timeout=120)
    assert completed.returncode == 0, completed.stderr
    assert completed.stdout.strip() == "", (
        "gate ② must not touch scripts/ or agents/:\n" + completed.stdout)


# --------------------------------------------------------------------------- #
# C-206: source/mirror byte parity
# --------------------------------------------------------------------------- #

def test_the_source_and_mirror_are_byte_identical():
    assert MIRROR.is_file(), "runtime mirror missing — sync-mirrors --write not run"
    assert filecmp.cmp(RECIPES, MIRROR, shallow=False), (
        "mirror drift on dispatch-recipes.md")