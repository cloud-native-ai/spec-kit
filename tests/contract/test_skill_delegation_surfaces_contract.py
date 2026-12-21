"""Contract guards for templates, scaffold, integration surfaces, mirrors and fact registration (C-46…C-57).

Pinned test-function inventory: C-55 surfaces module (4 functions). Red-first: on the
implement-entry tree the pointers, declarations, fact registration and mirrors are absent;
every test fails naming the missing subject rather than on an import, syntax or fixture
error.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
OWNER_INSTALL_PATH = ".specify/shared/definitions/skill-delegation-definitions.md"
OWNER_SOURCE_PATH = "shared/definitions/skill-delegation-definitions.md"
FACT_REL = "shared/declarations/facts/skill-delegation.yaml"
CHECKER_REL = "scripts/python/skill-delegation-check.py"
CONTRACT_REL = "shared/declarations/contract.yaml"
TEMPLATE_REL = "templates/skills-template.md"
SCAFFOLD_REL = "scripts/bash/create-new-skill.sh"
GUIDE_REL = "templates/skills.md"
GUIDE_LIVE_REL = ".specify/skills.md"
GUIDE_MIRROR_REL = ".specify/templates/skills.md"
DOC_SPEC_REL = "docs/reference/skills/specification.md"

EXPECTED_DECLARATIONS = {
    "skills/internal/manage-instructions/SKILL.md": [
        ("memory-recall", r"Action\s*4|召回|recall|memory-recall"),
        ("memory-record", r"Action\s*8|记录|record|memory-record"),
    ],
    "skills/internal/manage-todo/SKILL.md": [
        ("memory-recall", r"Collection|召回|recall|memory-recall"),
        ("memory-record", r"非平凡|non[- ]?trivial|记录|record|memory-record"),
    ],
    "skills/internal/research-feature/SKILL.md": [
        ("study-code", r"研究|报告|study|context|study-code"),
    ],
    "skills/external/sdd-loop-driver/SKILL.md": [
        ("create-agent", r"实例|instantiat|阶段|观察者|observer|create-agent"),
        ("run-agent", r"拓扑|派发|topology|dispatch|阶段|观察者|run-agent"),
    ],
    "skills/external/sdd-project-setup/SKILL.md": [
        ("run-agent", r"远端|bootstrap|remote|派发|dispatch|run-agent"),
    ],
    "skills/external/sdd-house-keeping/SKILL.md": [
        ("run-agent", r"远端|H2|H3|remote|派发|dispatch|run-agent"),
    ],
    "skills/external/humanize-conclusion/SKILL.md": [
        ("run-agent", r"Run\s*Mode|运行模式|run mode|执行体|派发|run-agent"),
    ],
    "skills/external/coaching-skills/SKILL.md": [
        ("improve-skills", r"计划|plan|偏离|improve-skills|应用|apply"),
    ],
}

INTEGRATION_SKILLS = (
    "skills/external/create-skills/SKILL.md",
    "skills/external/create-skills/references/skill-creation-quality-checklist.md",
    "skills/external/improve-skills/SKILL.md",
    "skills/internal/run-skills/SKILL.md",
    "skills/internal/run-agent/SKILL.md",
)

SKILL_REFERENCE_CONSUMERS = (
    "skills/internal/run-skills/SKILL.md",
    "skills/external/create-skills/SKILL.md",
    "skills/external/improve-skills/SKILL.md",
    "skills/external/merge-skills/SKILL.md",
    "skills/external/coaching-skills/SKILL.md",
)

SKILL_REFERENCE_OWNER = "shared/definitions/skill-reference-definitions.md"

SKILL_MIRROR_PAIRS = [
    ("skills/external/create-skills/SKILL.md",
     ".specify/skills/create-skills/SKILL.md"),
    ("skills/external/create-skills/references/skill-creation-quality-checklist.md",
     ".specify/skills/create-skills/references/skill-creation-quality-checklist.md"),
    ("skills/external/improve-skills/SKILL.md",
     ".specify/skills/improve-skills/SKILL.md"),
    ("skills/external/sdd-loop-driver/SKILL.md",
     ".specify/skills/sdd-loop-driver/SKILL.md"),
    ("skills/external/sdd-project-setup/SKILL.md",
     ".specify/skills/sdd-project-setup/SKILL.md"),
    ("skills/external/sdd-house-keeping/SKILL.md",
     ".specify/skills/sdd-house-keeping/SKILL.md"),
    ("skills/external/humanize-conclusion/SKILL.md",
     ".specify/skills/humanize-conclusion/SKILL.md"),
    ("skills/external/coaching-skills/SKILL.md",
     ".specify/skills/coaching-skills/SKILL.md"),
    ("skills/internal/run-skills/SKILL.md",
     ".specify/skills/internal/run-skills/SKILL.md"),
    ("skills/internal/run-agent/SKILL.md",
     ".specify/skills/internal/run-agent/SKILL.md"),
    ("skills/internal/manage-instructions/SKILL.md",
     ".specify/skills/internal/manage-instructions/SKILL.md"),
    ("skills/internal/manage-todo/SKILL.md",
     ".specify/skills/internal/manage-todo/SKILL.md"),
    ("skills/internal/research-feature/SKILL.md",
     ".specify/skills/internal/research-feature/SKILL.md"),
]

MIRROR_PAIRS = [
    (OWNER_SOURCE_PATH, ".specify/" + OWNER_SOURCE_PATH),
    (FACT_REL, ".specify/" + FACT_REL),
    (CONTRACT_REL, ".specify/" + CONTRACT_REL),
    ("shared/definitions/subagent-definitions.md",
     ".specify/shared/definitions/subagent-definitions.md"),
    ("shared/definitions/framework-map.md",
     ".specify/shared/definitions/framework-map.md"),
    (CHECKER_REL, ".specify/" + CHECKER_REL),
    (SCAFFOLD_REL, ".specify/" + SCAFFOLD_REL),
    (TEMPLATE_REL, ".specify/" + TEMPLATE_REL),
    (GUIDE_REL, GUIDE_MIRROR_REL),
    (GUIDE_REL, GUIDE_LIVE_REL),
] + SKILL_MIRROR_PAIRS

THREE_BANS = (
    "MUST NOT reference any driver/loop skill",
    "MUST NOT instruct the subagent to load any skill",
    "MUST NOT contain loop logic",
)

BANNED_CLIENT_NEUTRALITY = (
    re.compile(r"\bFeature\s+\d{3}\b"),
    re.compile(r"\.specify/specs/\d{3}-"),
    re.compile(r"\.specify/features/\d{3}"),
    re.compile(r"\b(?:req|requirement)\s+\d{3}\b", re.IGNORECASE),
)


def _read(rel: str) -> str:
    path = REPO_ROOT / rel
    assert path.is_file(), f"missing subject: {rel}"
    return path.read_text(encoding="utf-8")


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def _masked_lines(text: str):
    no_comments = re.sub(
        r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S
    )
    out = []
    in_fence = False
    for line in no_comments.splitlines():
        if re.match(r"^\s*```", line):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else line)
    return out


def _active_h2_lines(text: str):
    return [
        line.strip()
        for line in _masked_lines(text)
        if line.strip().startswith("## ") and not line.strip().startswith("### ")
    ]


def _section(text: str, heading: str) -> str:
    lines = _masked_lines(text)
    raw = text.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == heading:
            end = len(raw)
            for follower in range(index + 1, len(lines)):
                if lines[follower].strip().startswith("## "):
                    end = follower
                    break
            return "\n".join(raw[index + 1:end])
    raise AssertionError(f"section not found: {heading}")


def _comments(text: str):
    return re.findall(r"<!--.*?-->", text, flags=re.S)


def _allowance_sentence(text: str):
    norm = _norm(text)
    parts = re.split(r"(?<=[.!?。！？])\s+", norm)
    hits = []
    for sentence in parts:
        low = sentence.lower()
        if (
            "isolated-subagent" in low
            and "declar" in low
            and ("skill.md" in low or "bounded task authority" in low or "bounded leaf" in low)
        ):
            hits.append(sentence.strip())
    return hits


def test_eight_skill_declaration_sections_exact():
    for rel, expected in EXPECTED_DECLARATIONS.items():
        text = _read(rel)
        masked = _masked_lines(text)
        h2_indices = [
            i for i, line in enumerate(masked)
            if line.strip().startswith("## ") and not line.strip().startswith("### ")
        ]
        decl_indices = [
            i for i in h2_indices if masked[i].rstrip() == "## Delegation Declaration"
        ]
        assert len(decl_indices) == 1, (
            f"{rel}: expected exactly one ## Delegation Declaration, found {len(decl_indices)}"
        )
        index = decl_indices[0]
        following_h2 = [i for i in h2_indices if i > index]
        assert following_h2, f"{rel}: declaration section has no following H2"
        assert masked[following_h2[0]].strip() == "## Wrap-up", (
            f"{rel}: ## Delegation Declaration must sit immediately before ## Wrap-up"
        )
        entries = []
        for line_no in range(index + 1, following_h2[0]):
            line = masked[line_no].strip()
            if not line:
                continue
            match = re.fullmatch(r"- `([^`]+)` \u2014 (.+)", line)
            assert match, (
                f"{rel}:{line_no + 1}: non-entry text in declaration section: {line!r}"
            )
            target, condition = match.group(1), match.group(2).strip()
            assert re.fullmatch(r"[a-z0-9][a-z0-9_-]*", target), (
                f"{rel}:{line_no + 1}: declaration target must be a bare skill name: {target!r}"
            )
            assert condition, f"{rel}:{line_no + 1}: declaration condition is empty"
            entries.append((target, condition))
        expected_targets = [target for target, _pattern in expected]
        assert [target for target, _condition in entries] == expected_targets, (
            f"{rel}: declaration targets {[t for t, _ in entries]} != {expected_targets}"
        )
        for (target, condition), (expected_target, pattern) in zip(entries, expected):
            assert re.search(pattern, condition, re.IGNORECASE), (
                f"{rel}: condition for {target} must express the declared trigger: {condition!r}"
            )


def test_template_and_scaffold_default_no_declaration(tmp_path: Path):
    template = _read(TEMPLATE_REL)
    assert OWNER_INSTALL_PATH in template, "template comment must use the install-state owner path"
    assert any(
        "Delegation Declaration" in comment and OWNER_INSTALL_PATH in comment
        for comment in _comments(template)
    ), "template must register the optional declaration in an HTML comment pointer"
    assert "## Delegation Declaration" not in _active_h2_lines(template), (
        "template must not carry an active ## Delegation Declaration H2"
    )
    mirror = REPO_ROOT / ".specify" / TEMPLATE_REL
    assert mirror.is_file(), f"missing mirror: .specify/{TEMPLATE_REL}"
    assert mirror.read_bytes() == (REPO_ROOT / TEMPLATE_REL).read_bytes()

    scaffold = _read(SCAFFOLD_REL)
    pointer_lines = [
        line for line in scaffold.splitlines() if OWNER_INSTALL_PATH in line
    ]
    assert pointer_lines, "scaffold script header lacks the install-state owner pointer"
    assert any(line.lstrip().startswith("#") for line in pointer_lines), (
        "scaffold owner pointer must live in a header comment"
    )
    assert "stateful" not in scaffold, "scaffold script must not contain the word 'stateful'"

    out = tmp_path / "scaffold"
    out.mkdir()
    proc = subprocess.run(
        ["bash", str(REPO_ROOT / SCAFFOLD_REL), "--json", "--output-dir", str(out),
         "demo-delegation - demo description"],
        cwd=str(REPO_ROOT),
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert proc.returncode == 0, f"scaffold render failed: {proc.stdout}\n{proc.stderr}"
    rendered_files = sorted(out.rglob("SKILL.md"))
    assert len(rendered_files) == 1, f"expected one rendered SKILL.md, got {rendered_files}"
    rendered = rendered_files[0].read_text(encoding="utf-8")
    assert "## Delegation Declaration" not in _active_h2_lines(rendered), (
        "scaffolded skill must default to no active ## Delegation Declaration section"
    )
    assert OWNER_INSTALL_PATH in rendered, "rendered scaffold lost the comment pointer"
    assert "## Feedback" in rendered, "rendered scaffold lost the Feedback section"
    assert "## Resources" in rendered, "rendered scaffold lost the Resources section"
    assert "name: demo-delegation" in rendered, "rendered scaffold lost its frontmatter"


def test_authoring_and_runtime_integration_pointers():
    create_skills = _read("skills/external/create-skills/SKILL.md")
    checklist = _read("skills/external/create-skills/references/skill-creation-quality-checklist.md")
    improve = _read("skills/external/improve-skills/SKILL.md")
    run_skills = _read("skills/internal/run-skills/SKILL.md")
    run_agent = _read("skills/internal/run-agent/SKILL.md")
    guide = _read(GUIDE_REL)
    doc_spec = _read(DOC_SPEC_REL)

    for rel, text in (
        ("skills/external/create-skills/SKILL.md", create_skills),
        ("skills/external/create-skills/references/skill-creation-quality-checklist.md", checklist),
        ("skills/external/improve-skills/SKILL.md", improve),
        ("skills/internal/run-skills/SKILL.md", run_skills),
        ("skills/internal/run-agent/SKILL.md", run_agent),
        (GUIDE_REL, guide),
    ):
        assert OWNER_INSTALL_PATH in text, (
            f"{rel}: shipped pointer must use the install-state owner path {OWNER_INSTALL_PATH}"
        )

    assert "Delegation Declaration" in create_skills
    assert "stateful-skill-definitions.md" in create_skills
    assert "Delegation Declaration" in checklist
    assert "Delegation Declaration" in improve
    assert "stateful-skill-definitions.md" in improve
    assert re.search(
        r"(?is)(delegation|委派).{0,240}(change|变化|update|更新)"
        r"|(update|更新).{0,240}(delegation|委派)",
        improve,
    ), "improve-skills must point at same-batch declaration update on delegation change"

    assert "Delegation Declaration" in run_skills
    for token in ("STATE-SYNC", "异常", "保留", "吞掉", "伪造"):
        assert token in run_skills, f"run-skills lost preserved relay wording: {token}"

    assert "isolated-subagent" in run_agent
    assert "Delegation Declaration" in run_agent
    norm_run_agent = _norm(run_agent)
    for ban in THREE_BANS:
        assert ban in norm_run_agent, f"run-agent lost original ban: {ban}"
    assert "**Pre-dispatch probe" in run_agent
    subagent = _read("shared/definitions/subagent-definitions.md")
    sub_allow = _allowance_sentence(subagent)
    run_allow = _allowance_sentence(run_agent)
    assert len(sub_allow) == 1 and len(run_allow) == 1 and sub_allow[0] == run_allow[0], (
        "run-agent dispatch governance must carry the identical additive allowance sentence"
    )

    guide_section = _section(guide, "## Creating & improving")
    assert OWNER_INSTALL_PATH in guide_section, (
        "templates/skills.md Creating & improving must point at the install-state owner path"
    )
    assert "Delegation Declaration" in guide_section
    for other in (GUIDE_MIRROR_REL, GUIDE_LIVE_REL):
        assert _read(other) == guide, (
            f"{other} must be byte-identical to templates/skills.md"
        )

    doc_section = _section(doc_spec, "## How this project uses the format")
    assert "skill-delegation-definitions.md" in doc_section
    assert "Delegation Declaration" in doc_section
    assert "scripts/python/skill-delegation-check.py" in doc_section

    for rel in SKILL_REFERENCE_CONSUMERS:
        text = _read(rel)
        assert text.count(SKILL_REFERENCE_OWNER) == 1, (
            f"{rel} must cite the skill-reference owner exactly once; "
            f"found {text.count(SKILL_REFERENCE_OWNER)}"
        )

    touched_skills = list(EXPECTED_DECLARATIONS) + [
        "skills/external/create-skills/SKILL.md",
        "skills/external/improve-skills/SKILL.md",
        "skills/internal/run-skills/SKILL.md",
        "skills/internal/run-agent/SKILL.md",
    ]
    for rel in sorted(set(touched_skills)):
        text = _read(rel)
        assert not re.search(r"\bNP-[1-8]\b", text), (
            f"{rel}: touched skill text must not restate NP step identifiers"
        )


def test_mirrors_and_contract_registration():
    contract = _read(CONTRACT_REL)
    contract_mirror = REPO_ROOT / ".specify" / CONTRACT_REL
    assert contract_mirror.is_file(), f"missing mirror: .specify/{CONTRACT_REL}"
    assert contract_mirror.read_bytes() == (REPO_ROOT / CONTRACT_REL).read_bytes()
    lines = contract.splitlines()
    assert len(lines) == 121, (
        f"contract.yaml must gain one append-only line (120 -> 121); got {len(lines)}"
    )
    assert lines[-1] == "skill-delegation: shared/declarations/facts/skill-delegation.yaml"
    assert lines[-2] == (
        "pre-action-structure-review: shared/declarations/facts/pre-action-structure-review.yaml"
    )

    framework_map = _read("shared/definitions/framework-map.md")
    assert len(framework_map.splitlines()) >= 81, (
        "framework-map.md must gain the three registration rows"
    )
    table_lines = [
        line for line in framework_map.splitlines()
        if line.strip().startswith("|") and line.strip().endswith("|")
    ]
    registration_paths = (OWNER_SOURCE_PATH, FACT_REL, CHECKER_REL)
    for path in registration_paths:
        assert any(path in line and line.count("|") >= 4 for line in table_lines), (
            f"framework-map lacks a parseable registration row pointing at {path}"
        )
    registration_rows = [
        line for line in table_lines
        if any(path in line for path in registration_paths)
    ]
    assert len(registration_rows) == 3, (
        f"expected exactly three skill-delegation registration rows, got {len(registration_rows)}"
    )
    for row in registration_rows:
        assert row.count("|") == 4, (
            "framework-map registration row must keep the three-column table shape "
            f"(exactly four '|'): {row}"
        )
    hits = [
        match.group(0)
        for line in registration_rows
        for pattern in BANNED_CLIENT_NEUTRALITY
        for match in pattern.finditer(line)
    ]
    assert hits == [], f"framework-map registration is not client-neutral: {hits}"
    assert _read(".specify/shared/definitions/framework-map.md") == framework_map

    for source_rel, mirror_rel in MIRROR_PAIRS:
        source = REPO_ROOT / source_rel
        mirror = REPO_ROOT / mirror_rel
        assert source.is_file(), f"missing source: {source_rel}"
        assert mirror.is_file(), f"missing mirror: {mirror_rel}"
        assert mirror.read_bytes() == source.read_bytes(), (
            f"mirror drift: {mirror_rel} != {source_rel}"
        )

    assert (REPO_ROOT / FACT_REL).is_file(), f"missing subject: {FACT_REL}"
    assert (REPO_ROOT / ".specify" / FACT_REL).is_file()
    assert (REPO_ROOT / CHECKER_REL).is_file(), f"missing subject: {CHECKER_REL}"
    assert (REPO_ROOT / ".specify" / CHECKER_REL).is_file()
    assert (REPO_ROOT / OWNER_SOURCE_PATH).is_file(), f"missing subject: {OWNER_SOURCE_PATH}"
