"""Contract guard: template wiring, per-tool copies, framework-map and mirrors.

Covers `contracts/wiring-and-distribution.contract.md` C-28…C-30: the author-side
`- **Pinning (author side)**:` bullet in `templates/commands/plan.md` and the
consumer-side `- **Pinning (consumer side)**:` bullet in
`templates/commands/implement.md` sit inside `## Skill Delegation` immediately
after the `- **Outputs**:` entry; the eight per-tool copies carry the new
bullets; `shared/definitions/framework-map.md` registers the engine and the four
facts with resolvable paths; `sync-mirrors.py --check` and
`regen-command-copies.py --check` stay at rc 0 against the T001 baseline and
each touched source/mirror pair is byte-identical.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
PLAN_TEMPLATE = ROOT / "templates" / "commands" / "plan.md"
IMPLEMENT_TEMPLATE = ROOT / "templates" / "commands" / "implement.md"
FRAMEWORK_MAP = ROOT / "shared" / "definitions" / "framework-map.md"
FACTS_REL = "shared/declarations/facts"

AUTHOR_BULLET = "- **Pinning (author side)**:"
CONSUMER_BULLET = "- **Pinning (consumer side)**:"
FACT_SLUGS = (
    "pinning-declaration-kinds",
    "pinning-forms",
    "pinning-finding-labels",
    "pinning-scan-surface",
)
PER_TOOL_COPIES = {
    "plan": (
        ".claude/commands/speckit.plan.md",
        ".github/prompts/speckit.plan.prompt.md",
        ".qoder/commands/speckit.plan.md",
        ".opencode/command/speckit.plan.md",
    ),
    "implement": (
        ".claude/commands/speckit.implement.md",
        ".github/prompts/speckit.implement.prompt.md",
        ".qoder/commands/speckit.implement.md",
        ".opencode/command/speckit.implement.md",
    ),
}
MIRROR_PAIRS = (
    ("scripts/python/pin-audit.py", ".specify/scripts/python/pin-audit.py"),
    ("shared/declarations/facts/pinning-declaration-kinds.yaml",
     ".specify/shared/declarations/facts/pinning-declaration-kinds.yaml"),
    ("shared/declarations/facts/pinning-forms.yaml",
     ".specify/shared/declarations/facts/pinning-forms.yaml"),
    ("shared/declarations/facts/pinning-finding-labels.yaml",
     ".specify/shared/declarations/facts/pinning-finding-labels.yaml"),
    ("shared/declarations/facts/pinning-scan-surface.yaml",
     ".specify/shared/declarations/facts/pinning-scan-surface.yaml"),
    ("shared/declarations/contract.yaml", ".specify/shared/declarations/contract.yaml"),
    ("shared/definitions/pinning-definitions.md",
     ".specify/shared/definitions/pinning-definitions.md"),
    ("shared/definitions/framework-map.md", ".specify/shared/definitions/framework-map.md"),
)


def _read(path: Path, rel: str) -> str:
    assert path.is_file(), f"missing subject: {rel}"
    return path.read_text(encoding="utf-8")


def _skill_delegation_lines(text: str, rel: str) -> list[str]:
    lines = text.splitlines()
    starts = [index for index, line in enumerate(lines) if line.strip() == "## Skill Delegation"]
    assert len(starts) == 1, f"{rel}: expected one `## Skill Delegation` section, found {len(starts)}"
    start = starts[0]
    body = []
    for line in lines[start + 1:]:
        if line.startswith("## "):
            break
        body.append(line)
    return body


def _pinning_bullet(text: str, rel: str, marker: str) -> str:
    section = _skill_delegation_lines(text, rel)
    bullets = [line for line in section if line.startswith(marker)]
    assert len(bullets) == 1, (
        f"{rel}: expected exactly one {marker!r} bullet inside `## Skill Delegation`, found {bullets}")
    outputs = [index for index, line in enumerate(section) if line.startswith("- **Outputs**:")]
    assert len(outputs) == 1, f"{rel}: expected one `- **Outputs**:` entry, found {len(outputs)}"
    after = [line for line in section[outputs[0] + 1:] if line.strip()]
    assert after and after[0].startswith(marker), (
        f"{rel}: the pinning bullet must come immediately after the Outputs entry, "
        f"found {after[0] if after else None!r}")
    return bullets[0]


def _run_tool(*args) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, *[str(a) for a in args]],
        cwd=str(ROOT), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


# --------------------------------------------------------------------------- #
# C-28 / C-29 — template wiring anchors
# --------------------------------------------------------------------------- #

def test_c28_plan_template_carries_author_side_pinning_bullet():
    rel = "templates/commands/plan.md"
    text = _read(PLAN_TEMPLATE, rel)
    bullet = _pinning_bullet(text, rel, AUTHOR_BULLET)
    assert "shared/definitions/pinning-definitions.md" in bullet, (
        "the author-side bullet must point at the 120 owner document")
    assert "shared/guidelines/pinning-guidelines.md" in bullet, (
        "the author-side bullet must point at the pinning guidelines")
    assert re.search(r"pin\s+(declaration|声明)|pin declaration", bullet, re.IGNORECASE), (
        "the author-side bullet must instruct writing a pin declaration")
    assert re.search(r"non-blocking|非阻断|不阻断", bullet, re.IGNORECASE), (
        "the author-side bullet must stay non-blocking")


def test_c29_implement_template_carries_consumer_side_pinning_bullet():
    rel = "templates/commands/implement.md"
    text = _read(IMPLEMENT_TEMPLATE, rel)
    bullet = _pinning_bullet(text, rel, CONSUMER_BULLET)
    assert "python3 .specify/scripts/python/pin-audit.py" in bullet, (
        "the consumer-side bullet must name the one audit invocation")
    assert "--workspace-root" in bullet
    assert re.search(r"once|一次", bullet), "the consumer-side bullet runs the audit once at wrap-up"
    assert re.search(r"exit 3|exit-code 3|退出 3|退出码 3", bullet), (
        "the consumer-side bullet must report the exit-3 unreadable state honestly")
    assert re.search(r"unreadable|不可读", bullet, re.IGNORECASE)
    assert re.search(r"non-blocking|非阻断|不阻断", bullet, re.IGNORECASE), (
        "findings must stay disclosed non-blocking facts")


def test_c28_c29_templates_add_no_new_heading_section():
    for path, rel in ((PLAN_TEMPLATE, "templates/commands/plan.md"),
                      (IMPLEMENT_TEMPLATE, "templates/commands/implement.md")):
        text = _read(path, rel)
        for line in text.splitlines():
            assert not line.startswith("## Pinning"), (
                f"{rel} must not add a new `##` section for pinning")


# --------------------------------------------------------------------------- #
# C-30 — per-tool copies carry the new bullets
# --------------------------------------------------------------------------- #

@pytest.mark.parametrize("template_path,rel,marker,copies", [
    (PLAN_TEMPLATE, "templates/commands/plan.md", AUTHOR_BULLET, PER_TOOL_COPIES["plan"]),
    (IMPLEMENT_TEMPLATE, "templates/commands/implement.md", CONSUMER_BULLET,
     PER_TOOL_COPIES["implement"]),
], ids=["plan", "implement"])
def test_c30_per_tool_copies_carry_the_new_bullet(template_path, rel, marker, copies):
    template_text = _read(template_path, rel)
    bullet = _pinning_bullet(template_text, rel, marker)
    for copy_rel in copies:
        copy_path = ROOT / copy_rel
        copy_text = _read(copy_path, copy_rel)
        assert bullet in copy_text.splitlines(), (
            f"{copy_rel} does not carry the {marker!r} bullet from {rel}")


def test_c30_regen_command_copies_check_exits_zero():
    proc = _run_tool("scripts/python/regen-command-copies.py", "--check")
    assert proc.returncode == 0, (
        f"regen-command-copies.py --check drifted: rc={proc.returncode}\n"
        f"stdout={proc.stdout}\nstderr={proc.stderr}")


# --------------------------------------------------------------------------- #
# C-30 — framework-map rows and mirror parity
# --------------------------------------------------------------------------- #

def test_c30_framework_map_registers_engine_and_four_facts_with_resolvable_paths():
    text = _read(FRAMEWORK_MAP, "shared/definitions/framework-map.md")
    registered = ("scripts/python/pin-audit.py",) + tuple(
        f"{FACTS_REL}/{slug}.yaml" for slug in FACT_SLUGS)
    for rel in registered:
        assert rel in text, f"framework-map does not register {rel}"
        assert f"`{rel}`" in text, f"framework-map must name {rel} as a backticked pointer"
        assert (ROOT / rel).is_file(), f"framework-map row target does not resolve: {rel}"


def test_c30_framework_map_annotates_the_owner_page_row_in_place():
    text = _read(FRAMEWORK_MAP, "shared/definitions/framework-map.md")
    rows = [
        line for line in text.splitlines()
        if line.strip().startswith("|") and "shared/definitions/pinning-definitions.md" in line
    ]
    assert len(rows) == 1, f"expected one owner-page row, found {len(rows)}"
    assert re.search(r"审计|audit", rows[0], re.IGNORECASE), (
        "the existing owner-page row must be annotated with the audit semantics face")
    assert text.count(".specify/shared/") == 0, (
        "the existing `.specify/shared/` occurrence count must stay unchanged (baseline 0)")


def test_c30_sync_mirrors_check_exits_zero():
    proc = _run_tool("scripts/python/sync-mirrors.py", "--check")
    assert proc.returncode == 0, (
        f"sync-mirrors.py --check drifted: rc={proc.returncode}\n"
        f"stdout={proc.stdout}\nstderr={proc.stderr}")


@pytest.mark.parametrize("source_rel,mirror_rel", MIRROR_PAIRS,
                         ids=["engine", "fact-kinds", "fact-forms", "fact-labels",
                              "fact-surface", "contract-yaml", "owner-doc", "framework-map"])
def test_c30_touched_source_and_mirror_pairs_are_byte_identical(source_rel, mirror_rel):
    source = ROOT / source_rel
    mirror = ROOT / mirror_rel
    assert source.is_file(), f"missing subject: {source_rel}"
    assert mirror.is_file(), f"missing subject: {mirror_rel}"
    assert source.read_bytes() == mirror.read_bytes(), (
        f"mirror drift: {source_rel} != {mirror_rel}")

