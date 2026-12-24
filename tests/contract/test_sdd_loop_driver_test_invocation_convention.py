"""Contract guard — targeted test invocation convention (direction 4).

Owner text: `skills/external/sdd-loop-driver/references/efficiency-model.md` §2
subsection `§2.9 定向测试调用约定` (clauses TI-01…TI-05). The five caller surfaces
carry only operative tokens or an explicit §2.9 pointer; any drift, missing token or
bare interpreter-level test command turns a named test red.

Test execution for this module itself goes through ``scripts/bash/run-tests.sh``;
the runner name is data here, never an invocation.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]

OWNER = "skills/external/sdd-loop-driver/references/efficiency-model.md"
STAGE_PROMPTS = "skills/external/sdd-loop-driver/references/stage-prompts.md"
IMPLEMENT_SKILL = "skills/internal/implement-feature/SKILL.md"
CREATE_TASKS_SKILL = "skills/internal/create-tasks/SKILL.md"
COORDINATOR = "agents/sdd-implement-coordinator.agent.md"
EXECUTOR = "agents/sdd-implement-executor.agent.md"

CALLER_PATHS = (
    STAGE_PROMPTS,
    IMPLEMENT_SKILL,
    CREATE_TASKS_SKILL,
    COORDINATOR,
    EXECUTOR,
)

POINTER = "§2.9"
POINTER_LITERAL = "§2.9 定向测试调用约定"
SECTION_HEADING = "### 2.9 定向测试调用约定"

WORKERS_TOKEN = "--workers 4"
SERIAL_TOKEN = "--serial"
FULL_TOKEN = "run-tests.sh --full --names-out"
PYTHON_TOKEN = "SPECKIT_PYTHON"
WORKERS_PARAM_TOKEN = "--workers <N|auto>"

OWNER_TOKENS = (
    WORKERS_TOKEN,
    SERIAL_TOKEN,
    FULL_TOKEN,
    PYTHON_TOKEN,
    WORKERS_PARAM_TOKEN,
)

MAPPING_CHECKS = (
    (
        "single node or single file -> --serial",
        ("单个测试节点", "单测文件", SERIAL_TOKEN),
    ),
    (
        "general targeted small set -> --workers 4",
        ("一般定向小集", WORKERS_TOKEN),
    ),
    (
        "full slots -> default parallel without explicit worker flag",
        (FULL_TOKEN, "默认并行", "不显式加 worker 标志"),
    ),
    (
        "no new runner parameters or config",
        ("不新增", "runner 参数", "配置项"),
    ),
    (
        "forbid running the full suite under a targeted name",
        ("MUST NOT 借定向之名", "全量"),
    ),
    (
        "forbid downgrading full slots to a targeted small set",
        ("MUST NOT 把全量槽位降级为定向小集",),
    ),
    (
        "runner --workers <N|auto> default resolves to -n <effective> --dist load",
        (WORKERS_PARAM_TOKEN, "auto", "--dist load"),
    ),
    (
        "runner exit codes 0/1/2",
        ("退出码", "0/1/2"),
    ),
    (
        "runner --names-out single sorted deduplicated failed-name list",
        ("--names-out", "单一排序去重失败名清单"),
    ),
)

#: Same precision rule as the repository test-entry guard: prose about the test CLI
#: does not match; an interpreter module entry or bare CLI followed by a flag/path does.
RAW_INVOCATION = re.compile(
    r"\bpython3?\s+-m\s+pytest\b"
    r"|(?<![\w-])pytest\s+(?=(?:-{1,2}\w)|(?:[\w.<>~/]*[/\\])|(?:[\w.-]+\.py\b))"
)

BANNED_CLIENT_PATTERNS = (
    re.compile(r"\b(?:req|requirement)\s+\d{3}\b", re.IGNORECASE),
    re.compile(r"\bFeature\s+\d{3}\b"),
    re.compile(r"\.specify/specs/\d{3}-"),
    re.compile(r"\.specify/features/\d{3}"),
)


def _read(relative: str) -> str:
    path = REPO_ROOT / relative
    assert path.is_file(), "missing required file: %s" % relative
    return path.read_text(encoding="utf-8")


def _try_section(text: str, heading_prefix: str, level: int):
    marker = "#" * level
    start = re.search(
        r"(?m)^%s\s+%s[^\n]*$" % (re.escape(marker), re.escape(heading_prefix)),
        text,
    )
    if not start:
        return None
    tail = text[start.end():]
    nxt = re.search(r"(?m)^#{%d,%d}\s+" % (2, level), tail)
    return tail[: nxt.start()] if nxt else tail


def _paragraph_after(text: str, marker: str) -> str:
    lines = text.splitlines()
    start = None
    for index, line in enumerate(lines):
        if marker in line:
            start = index
            break
    if start is None:
        return ""
    collected = [lines[start]]
    for line in lines[start + 1:]:
        if line.startswith("**") or line.startswith("#"):
            break
        collected.append(line)
    return "\n".join(collected)


def _has_line(section: str, *needles: str) -> bool:
    return any(
        all(needle in line for needle in needles)
        for line in section.splitlines()
    )


def _owner_sections(text: str):
    sec2 = _try_section(text, "2.", 2)
    if sec2 is None:
        return None, None
    return sec2, _try_section(sec2, "2.9", 3)


def _owner_issues(text: str) -> list:
    issues = []
    sec2, sec29 = _owner_sections(text)
    if sec2 is None:
        return ["efficiency-model.md §2 heading missing"]
    if SECTION_HEADING not in sec2:
        issues.append("owner heading missing: %s" % SECTION_HEADING)
    if POINTER_LITERAL not in sec2:
        issues.append("owner §2 missing literal: %s" % POINTER_LITERAL)
    if sec29 is None:
        issues.append("owner subsection missing: ### 2.9")
        return issues
    for token in OWNER_TOKENS:
        if token not in sec29:
            issues.append("owner §2.9 missing operative token: %s" % token)
    for label, needles in MAPPING_CHECKS:
        if not _has_line(sec29, *needles):
            issues.append(
                "owner §2.9 missing mapping semantics (%s): %s" % (label, needles)
            )
    return issues


def _owner_section_2_9(text: str) -> str:
    _, sec29 = _owner_sections(text)
    assert sec29 is not None, "owner subsection missing: ### 2.9"
    return sec29


def _stage_prompts_sections(text: str) -> dict:
    return {
        "第②段": _try_section(text, "第②段", 3),
        "## Test Budget Blocks": _try_section(text, "Test Budget Blocks", 2),
    }


def _implement_test_runs(text: str) -> str:
    return _paragraph_after(text, "**Test runs — the runner is the only entry**")


def _caller_sections(name: str, text: str) -> dict:
    if name == STAGE_PROMPTS:
        return _stage_prompts_sections(text)
    if name == IMPLEMENT_SKILL:
        return {"Test runs": _implement_test_runs(text)}
    if name == CREATE_TASKS_SKILL:
        return {
            "Tests Are Constitution-Driven": _try_section(
                text, "Tests Are Constitution-Driven", 3
            )
        }
    return {"Workflow": _try_section(text, "Workflow", 2)}


def _has_convention(section: str) -> bool:
    return POINTER in section or WORKERS_TOKEN in section or SERIAL_TOKEN in section


def _bare_findings(text: str) -> list:
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        match = RAW_INVOCATION.search(line)
        if match:
            findings.append((lineno, line.strip()[:140]))
    return findings


def _caller_issues(name: str, text: str) -> list:
    issues = []
    sections = _caller_sections(name, text)
    if not any(section is not None for section in sections.values()):
        return ["%s: no caller surface section found" % name]
    for label, section in sections.items():
        if section is None:
            issues.append("%s: section missing: %s" % (name, label))
            continue
        if not _has_convention(section):
            issues.append(
                "%s [%s]: carries neither operative tokens nor an explicit §2.9 pointer"
                % (name, label)
            )
    for lineno, line in _bare_findings(text):
        issues.append(
            "%s: bare interpreter-level test command at line %d: %s"
            % (name, lineno, line)
        )
    return issues


def _assert_clean(issues: list) -> None:
    assert issues == [], "; ".join(issues)


# ------------------------------------------------------------------ TI-01


def test_ti_01_owner_section_2_9_exists_and_is_named():
    text = _read(OWNER)
    sec2, sec29 = _owner_sections(text)
    assert sec2 is not None, "efficiency-model.md §2 heading missing"
    assert SECTION_HEADING in sec2, "missing heading: %s" % SECTION_HEADING
    assert POINTER_LITERAL in sec2, "missing literal: %s" % POINTER_LITERAL
    assert sec29 is not None and sec29.strip(), "§2.9 subsection body is empty"


def test_ti_01_owner_carries_no_drift_issues():
    _assert_clean(_owner_issues(_read(OWNER)))


# ------------------------------------------------------------------ TI-02


def test_ti_02_owner_2_9_carries_all_operative_tokens():
    sec29 = _owner_section_2_9(_read(OWNER))
    missing = [token for token in OWNER_TOKENS if token not in sec29]
    assert missing == [], "owner §2.9 missing operative tokens: %s" % missing


def test_ti_02_owner_2_9_maps_single_node_or_file_to_serial():
    sec29 = _owner_section_2_9(_read(OWNER))
    assert _has_line(sec29, "单个测试节点", "单测文件", SERIAL_TOKEN), (
        "owner §2.9 must map a single test node or single test file to --serial"
    )


def test_ti_02_owner_2_9_maps_general_targeted_small_set_to_workers_4():
    sec29 = _owner_section_2_9(_read(OWNER))
    assert _has_line(sec29, "一般定向小集", WORKERS_TOKEN), (
        "owner §2.9 must map a general targeted small set to --workers 4"
    )


def test_ti_02_owner_2_9_keeps_full_slots_default_parallel_without_worker_flag():
    sec29 = _owner_section_2_9(_read(OWNER))
    assert _has_line(sec29, FULL_TOKEN, "默认并行", "不显式加 worker 标志"), (
        "owner §2.9 must keep full slots on run-tests.sh --full --names-out default "
        "parallel without an explicit worker flag"
    )


def test_ti_02_owner_2_9_forbids_new_parameters_full_suite_under_targeted_name_and_downgrade():
    sec29 = _owner_section_2_9(_read(OWNER))
    assert _has_line(sec29, "不新增", "runner 参数", "配置项"), (
        "owner §2.9 must forbid new runner parameters or config"
    )
    assert _has_line(sec29, "MUST NOT 借定向之名", "全量"), (
        "owner §2.9 must forbid running the full suite under a targeted name"
    )
    assert _has_line(sec29, "MUST NOT 把全量槽位降级为定向小集"), (
        "owner §2.9 must forbid downgrading full slots to a targeted small set"
    )


# ------------------------------------------------------------------ TI-03


def test_ti_03_owner_2_9_states_runner_parameter_reality():
    sec29 = _owner_section_2_9(_read(OWNER))
    assert _has_line(sec29, WORKERS_PARAM_TOKEN, "auto", "--dist load"), (
        "owner §2.9 must state --workers <N|auto> default auto resolves to "
        "-n <effective> --dist load"
    )
    assert _has_line(sec29, "退出码", "0/1/2"), (
        "owner §2.9 must state runner exit codes 0/1/2"
    )
    assert _has_line(sec29, "--names-out", "单一排序去重失败名清单"), (
        "owner §2.9 must state --names-out single sorted deduplicated failed-name list"
    )


# ------------------------------------------------------------------ TI-04


def test_ti_04_stage_prompts_para2_and_budget_block_carry_convention():
    text = _read(STAGE_PROMPTS)
    sections = _stage_prompts_sections(text)
    for label, section in sections.items():
        assert section is not None, "stage-prompts.md section missing: %s" % label
        assert _has_convention(section), (
            "stage-prompts.md [%s] carries neither operative tokens nor a §2.9 pointer"
            % label
        )
    _assert_clean(_caller_issues(STAGE_PROMPTS, text))


def test_ti_04_implement_feature_test_runs_carries_convention():
    text = _read(IMPLEMENT_SKILL)
    section = _implement_test_runs(text)
    assert section, "implement-feature SKILL.md Test runs paragraph missing"
    assert _has_convention(section), (
        "implement-feature SKILL.md Test runs carries neither operative tokens nor a "
        "§2.9 pointer"
    )
    _assert_clean(_caller_issues(IMPLEMENT_SKILL, text))


def test_ti_04_create_tasks_guidance_carries_convention():
    text = _read(CREATE_TASKS_SKILL)
    section = _try_section(text, "Tests Are Constitution-Driven", 3)
    assert section is not None, (
        "create-tasks SKILL.md Tests Are Constitution-Driven section missing"
    )
    assert _has_convention(section), (
        "create-tasks SKILL.md Tests Are Constitution-Driven carries neither operative "
        "tokens nor a §2.9 pointer"
    )
    _assert_clean(_caller_issues(CREATE_TASKS_SKILL, text))


def test_ti_04_coordinator_workflow_carries_convention():
    text = _read(COORDINATOR)
    section = _try_section(text, "Workflow", 2)
    assert section is not None, "coordinator agent Workflow section missing"
    assert _has_convention(section), (
        "coordinator agent Workflow carries neither operative tokens nor a §2.9 pointer"
    )
    _assert_clean(_caller_issues(COORDINATOR, text))


def test_ti_04_executor_workflow_carries_convention():
    text = _read(EXECUTOR)
    section = _try_section(text, "Workflow", 2)
    assert section is not None, "executor agent Workflow section missing"
    assert _has_convention(section), (
        "executor agent Workflow carries neither operative tokens nor a §2.9 pointer"
    )
    _assert_clean(_caller_issues(EXECUTOR, text))


def test_ti_04_caller_surfaces_have_no_bare_interpreter_test_command():
    offenders = []
    for name in CALLER_PATHS:
        for lineno, snippet in _bare_findings(_read(name)):
            offenders.append("%s:%d: %s" % (name, lineno, snippet))
    assert offenders == [], (
        "caller surfaces carry bare interpreter-level test commands: %s" % offenders
    )


# ------------------------------------------------------------------ TI-05


def test_ti_05_mutated_owner_missing_workers_token_turns_guard_red():
    text = _read(OWNER)
    assert WORKERS_TOKEN in text
    mutated = text.replace(WORKERS_TOKEN, "")
    assert mutated != text
    issues = _owner_issues(mutated)
    assert any(WORKERS_TOKEN in issue for issue in issues), (
        "removing --workers 4 from owner §2.9 must turn the guard red; got: %s" % issues
    )


def test_ti_05_mutated_owner_missing_section_turns_guard_red():
    text = _read(OWNER)
    assert SECTION_HEADING in text
    mutated = text.replace(SECTION_HEADING, "### 2.9 removed")
    assert mutated != text
    issues = _owner_issues(mutated)
    assert any("2.9" in issue for issue in issues), (
        "removing the §2.9 heading must turn the guard red; got: %s" % issues
    )


@pytest.mark.parametrize("name", CALLER_PATHS)
def test_ti_05_mutated_caller_without_pointer_and_tokens_turns_guard_red(name):
    text = _read(name)
    mutated = (
        text.replace(POINTER, "")
        .replace(WORKERS_TOKEN, "")
        .replace(SERIAL_TOKEN, "")
    )
    assert mutated != text, "mutation did not apply to %s" % name
    issues = _caller_issues(name, mutated)
    assert any("§2.9 pointer" in issue for issue in issues), (
        "removing §2.9 pointer and operative tokens from %s must turn the guard red; "
        "got: %s" % (name, issues)
    )


def test_ti_05_mutated_caller_with_bare_interpreter_command_turns_guard_red():
    text = _read(STAGE_PROMPTS)
    mutated = text + "\nRun `python3 -m pytest tests/unit -q` before reporting.\n"
    issues = _caller_issues(STAGE_PROMPTS, mutated)
    assert any("bare interpreter-level test command" in issue for issue in issues), (
        "a bare interpreter-level test command must turn the guard red; got: %s"
        % issues
    )


def test_ti_05_prose_only_mutation_stays_quiet():
    text = _read(STAGE_PROMPTS)
    mutated = (
        text
        + "\nA pytest module is exempt; pytest only collects test files; the "
          "pytest interpreter is resolved by the runner.\n"
    )
    assert _caller_issues(STAGE_PROMPTS, mutated) == []


# ----------------------------------------------------------------- TI-10


def test_ti_10_owner_2_9_and_caller_projections_are_client_neutral():
    _, sec29 = _owner_sections(_read(OWNER))
    assert sec29 is not None
    surfaces = {"owner §2.9": sec29}
    for name in CALLER_PATHS:
        for label, section in _caller_sections(name, _read(name)).items():
            assert section is not None, "%s [%s] missing" % (name, label)
            surfaces["%s [%s]" % (name, label)] = section
    hits = []
    for label, section in surfaces.items():
        for pattern in BANNED_CLIENT_PATTERNS:
            for match in pattern.finditer(section):
                hits.append("%s: %s" % (label, match.group(0)))
    assert hits == [], "client-runtime references in invocation convention: %s" % hits
