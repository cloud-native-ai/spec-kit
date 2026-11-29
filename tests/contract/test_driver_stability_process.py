"""Feature 114 — driver process obligations (C-101…C-112).

Red-first: the driver references do not yet carry the post-merge gate, U1
fail-closed rule, status-gate reading, review base/head fields, commit-grouping
disclosure, baseline drift line, runtime-root rule or host fallback section.
Static clause tests follow the per-clause convention of
``test_sdd_loop_driver_skill.py``.
"""

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DRIVER = REPO_ROOT / "skills" / "external" / "sdd-loop-driver"
STAGE_PROMPTS = (DRIVER / "references" / "stage-prompts.md").read_text(encoding="utf-8")
DISPATCH = (DRIVER / "references" / "dispatch-recipes.md").read_text(encoding="utf-8")
WATCH = (DRIVER / "references" / "watch-model.md").read_text(encoding="utf-8")
STATE = (DRIVER / "references" / "state-awareness.md").read_text(encoding="utf-8")


def test_post_merge_gate_blocks_before_flip():
    """C-101/C-102: the integration-tree comparison precedes the status flip."""
    section = re.search(r"## Recipe 4.*?(?=\n## Recipe 5)", DISPATCH, re.S)
    assert section, "Recipe 4 missing"
    body = section.group(0)
    assert "合并后" in body and "重测" in body, "post-merge re-measure step missing"
    assert "names-out" in body and "comm -13" in body, "name-level comparison not named"
    assert "状态翻转" in body or "翻转" in body, "flip ordering not stated"
    assert "blocked" in body, "blocked path not stated"


def test_u1_ambiguous_spec_fails_closed():
    """C-103: U1 resolves a unique spec dir or stops with candidates."""
    section = re.search(r"## Recipe 0.*?(?=\n## 本地原生拓扑)", DISPATCH, re.S)
    assert section, "Recipe 0 missing"
    body = section.group(0)
    assert "唯一" in body and "spec" in body, "unique spec-dir rule missing"
    assert "停线" in body or "具名" in body, "named stop missing"


def test_implement_status_gate_required():
    """C-104: implement U4 reads both status carriers for Implemented."""
    section = re.search(r"## Independent Verification.*?(?=\n## Deterministic Gates)", STAGE_PROMPTS, re.S)
    assert section, "Independent Verification missing"
    body = section.group(0)
    assert "Planned" in body and "Implemented" in body, "status gate not named"
    assert "两载体" in body or "两个载体" in body, "both-carrier requirement not named"


def test_review_base_carried_and_named():
    """C-105: the review payload carries and names the recorded base/head."""
    assert "REVIEW_BASE" in STAGE_PROMPTS, "review base payload field missing"
    assert "REVIEW_HEAD" in STAGE_PROMPTS, "review head payload field missing"
    section = re.search(r"## Independent Verification.*?(?=\n## Deterministic Gates)", STAGE_PROMPTS, re.S)
    body = section.group(0) if section else ""
    assert "REVIEW_BASE" in body or "base/head" in body, "review U4 does not read the base/head"


def test_mixed_commit_disclosed():
    """C-106: commit grouping is pointer-shaped and mixed commits are disclosed."""
    assert "artifact-commit-step" in STAGE_PROMPTS, "commit-grouping owner pointer missing"
    assert "混合提交" in STAGE_PROMPTS, "mixed-commit disclosure missing"


def test_baseline_drift_recorded():
    """C-107: the implement baseline records one premise-drift reading."""
    assert "前提漂移" in STAGE_PROMPTS, "baseline drift line missing"


def test_runtime_root_ignored_clean_status():
    """C-108: merge backups live under the ignored runtime root."""
    assert ".specify/.tmp/sdd-loop/" in DISPATCH, "runtime root not named"
    assert "合并备份" in DISPATCH or "备份" in DISPATCH, "backup placement not stated"


def test_host_fallback_reading_recorded():
    """C-112: the host-timeout fallback is documented with its readings."""
    assert "host monitor" in WATCH or "monitor" in WATCH, "host monitor fallback missing"
    assert "effective_reason" in WATCH or "effective_reason" in STATE, "fallback reading field missing"


def test_driver_contract_diff_zero():
    """C-109/C-110/C-111: pointers only; stability boundary intact."""
    skill_md = (DRIVER / "SKILL.md").read_text(encoding="utf-8")
    # C-109: the SKILL keeps pointers, not the new rule bodies.
    assert "## Stage Chain" not in skill_md or "Recipe 4" in skill_md
    assert "<STAGE>-DONE" in DISPATCH or "{stage}-DONE" in DISPATCH or "大写阶段名" in DISPATCH, (
        "sentinel contract vanished"
    )
    # C-111: the fixed stage chain stays verbatim.
    assert "requirements → clarify → plan → tasks → checklist → analyze → implement → review" in DISPATCH