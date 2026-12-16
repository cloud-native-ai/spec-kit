"""Contract tests: checklist validator CLI / JSON schema / exit-code / determinism.

Feature 127 (127-deterministic-checklist-gate), T004 (Foundational, red-first).

Pins the interface contract of ``scripts/python/validate-checklist.py`` from
``.specify/specs/127-deterministic-checklist-gate/contracts/engine-interface.contract.md``
(C-01..C-07) and the lint-mode parity of ``contracts/lint-rules.contract.md``
(C-23): positional ``<checklist.md>`` plus ``--requirements`` / ``--repo`` /
``--json`` / ``--lint``, the four help labels, single-line ``--version`` resolved
from ``pyproject.toml`` at run time, undeclared-option exit 2 before any action,
the strict ``--json`` top-level schema, exit codes 0/1/2, zero-write side
effects, byte-identical repeated stdout, human-readable isomorphism, and lint
selection (repeat / comma / ``all`` deduplicated preserving order).

The engine is absent before T007; tests fail on the missing-subject assertion
(``missing validator engine``), never on an import or collection error.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
ENGINE = ROOT / "scripts" / "python" / "validate-checklist.py"

FIVE_LABELS = (
    "chk-contiguous",
    "traceability",
    "forbidden-leading",
    "file-line",
    "soft-cap",
)
LINT_RULES = (
    "scope-predicate-drift",
    "modal-verb-consistency",
    "credential-channel-cross-reference",
)
TOP_KEYS = {"file", "status", "checks", "errors", "warnings", "findings", "scanned"}
CHECK_KEYS = {"label", "status", "count"}
FINDING_KEYS = {"label", "severity", "line", "message"}
SCAN_KEYS = {"lines", "items", "traceable", "traceability_ratio"}

BASE_REQUIREMENTS = """# Requirements: Sample Feature

## Requirements

### User Story 1 — Sample story

- **FR-001**: All requirements MUST be validated deterministically.
- **FR-002**: The engine MUST report dangling anchors. (C-01)

## Success Criteria

- **SC-001**: A clean checklist passes validation.

## Edge Cases

- Missing requirements file exits with code 2.
"""

CLEAN_ITEMS = [
    "- [ ] CHK001 Are requirements defined with measurable criteria? [FR-001]",
    "- [ ] CHK002 Are success criteria traceable to definitions? [SC-001]",
]


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #


def _run(*args, cwd=None):
    assert ENGINE.is_file(), f"missing validator engine: {ENGINE}"
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(
        [sys.executable, str(ENGINE), *args],
        capture_output=True,
        text=True,
        env=env,
        cwd=str(cwd or ROOT),
    )


def _run_json(*args, cwd=None):
    proc = _run(*args, "--json", cwd=cwd)
    payload = None
    if proc.stdout.strip():
        try:
            payload = json.loads(proc.stdout)
        except json.JSONDecodeError:
            payload = None
    return proc, payload


def _checklist_text(items, *, extra_meta=()):
    lines = [
        "# Requirements Quality Checklist: Sample",
        "",
        "**Purpose**: fixture",
        "**Created**: 2026-12-16",
        "**Feature (Requirement Scope)**: sample",
        "**Requirements (What)**: requirements.md",
    ]
    lines.extend(extra_meta)
    lines += ["", "## Completeness", ""]
    lines.extend(items)
    return "\n".join(lines) + "\n"


def _make_repo(tmp_path, name="repo"):
    repo = tmp_path / name
    (repo / ".git").mkdir(parents=True)
    return repo


def _write_spec(repo, *, items=None, requirements=BASE_REQUIREMENTS,
                checklist_text=None, name="ux.md", in_checklists=True):
    spec = repo / "spec"
    (spec / "checklists").mkdir(parents=True, exist_ok=True)
    if requirements is not None:
        (spec / "requirements.md").write_text(requirements, encoding="utf-8")
    checklist = (spec / "checklists" if in_checklists else spec) / name
    if checklist_text is None:
        checklist_text = _checklist_text(items if items is not None else CLEAN_ITEMS)
    checklist.write_text(checklist_text, encoding="utf-8")
    return spec, checklist


def _over_cap_items(count=41):
    return [
        f"- [ ] CHK{i:03d} Are requirements defined for aspect {i}? [FR-001]"
        for i in range(1, count + 1)
    ]


def _snapshot(root: Path):
    entries = []
    for path in sorted(root.rglob("*")):
        if "__pycache__" in path.parts:
            continue
        if path.is_file():
            entries.append((
                str(path.relative_to(root)),
                path.stat().st_size,
                hashlib.sha256(path.read_bytes()).hexdigest(),
            ))
    return entries


def _assert_payload_schema(payload, *, expect_structural=True):
    assert set(payload) == TOP_KEYS, (
        f"top-level keys must be exactly {sorted(TOP_KEYS)}, got {sorted(payload)}"
    )
    assert isinstance(payload["file"], str)
    assert payload["status"] in ("ok", "error", "degraded")
    assert isinstance(payload["errors"], int) and payload["errors"] >= 0
    assert isinstance(payload["warnings"], int) and payload["warnings"] >= 0
    assert isinstance(payload["checks"], list)
    for entry in payload["checks"]:
        assert set(entry) == CHECK_KEYS, f"check entry keys: {entry}"
        assert entry["status"] in ("pass", "fail", "degraded")
        assert isinstance(entry["count"], int) and entry["count"] >= 0
    assert isinstance(payload["findings"], list)
    for finding in payload["findings"]:
        assert set(finding) == FINDING_KEYS, f"finding keys: {finding}"
        assert finding["severity"] in ("error", "warning")
        assert isinstance(finding["line"], int) and finding["line"] >= 1
        assert isinstance(finding["message"], str) and finding["message"].strip()
    assert set(payload["scanned"]) == SCAN_KEYS, payload["scanned"]
    assert isinstance(payload["scanned"]["lines"], int)
    assert isinstance(payload["scanned"]["items"], int)
    assert isinstance(payload["scanned"]["traceable"], int)
    assert isinstance(payload["scanned"]["traceability_ratio"], (int, float))
    assert sum(c["count"] for c in payload["checks"]) == (
        payload["errors"] + payload["warnings"]
    ), "sum of checks[].count must equal errors + warnings"
    if expect_structural:
        assert [c["label"] for c in payload["checks"]] == list(FIVE_LABELS)


# --------------------------------------------------------------------------- #
# help / version / undeclared option (C-02)
# --------------------------------------------------------------------------- #


def test_help_four_labels_and_aliases():
    short = _run("-h")
    long = _run("--help")
    assert short.returncode == 0, short.stdout + short.stderr
    assert long.returncode == 0, long.stdout + long.stderr
    assert short.stdout == long.stdout, "-h and --help must answer the same body"
    text = short.stdout
    assert re.search(r"(?m)^usage:", text), "help lacks the usage label"
    assert re.search(r"(?mi)^options:", text), "help lacks the options label"
    assert "side-effects:" in text, "help lacks the side-effects label"
    assert "exit-codes:" in text, "help lacks the exit-codes label"


def test_version_single_line_matches_pyproject(tmp_path):
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'(?m)^version\s*=\s*"([^"]+)"', pyproject)
    assert match, "pyproject.toml carries no version literal"
    expected_version = match.group(1)

    version = _run("--version")
    assert version.returncode == 0, version.stdout + version.stderr
    lines = [line for line in version.stdout.splitlines() if line.strip()]
    assert len(lines) == 1, f"--version must print one line: {lines}"
    script_name, sep, version_value = lines[0].partition(" ")
    assert sep and script_name == "validate-checklist.py", lines[0]
    assert version_value == expected_version, (
        f"--version resolved {version_value!r}, expected pyproject version {expected_version!r}"
    )

    from_outside = _run("--version", cwd=tmp_path)
    assert from_outside.returncode == 0
    assert from_outside.stdout == version.stdout


def test_undeclared_option_exits_2_before_action(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo)
    before = _snapshot(repo)
    proc = _run("--bogus-option", str(checklist))
    assert proc.returncode == 2, proc.stdout + proc.stderr
    assert not proc.stdout.lstrip().startswith("{"), "no report may be emitted"
    assert _snapshot(repo) == before, "an undeclared option must act nowhere"


# --------------------------------------------------------------------------- #
# JSON schema and checks semantics (C-05)
# --------------------------------------------------------------------------- #


def test_json_top_level_schema_strict(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo)
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    _assert_payload_schema(payload)
    assert Path(payload["file"]).resolve() == checklist.resolve()
    assert [c["label"] for c in payload["checks"]] == list(FIVE_LABELS)


def test_checks_count_sum_and_status_mapping(tmp_path):
    # clean: zero findings, every check pass
    repo = _make_repo(tmp_path, "repo-clean")
    _, clean = _write_spec(repo)
    proc, payload = _run_json(str(clean))
    assert proc.returncode == 0
    _assert_payload_schema(payload)
    assert payload["errors"] == 0 and payload["warnings"] == 0
    assert all(c["status"] == "pass" and c["count"] == 0 for c in payload["checks"])
    assert payload["status"] == "ok"

    # error: forbidden-leading fails; the other checks stay pass
    repo = _make_repo(tmp_path, "repo-error")
    _, error_checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Verify requirements are defined. [FR-001]",
        "- [ ] CHK002 Are success criteria traceable? [SC-001]",
    ])
    proc, payload = _run_json(str(error_checklist))
    assert proc.returncode == 1
    _assert_payload_schema(payload)
    assert payload["status"] == "error"
    by_label = {c["label"]: c for c in payload["checks"]}
    assert by_label["forbidden-leading"]["status"] == "fail"
    assert by_label["forbidden-leading"]["count"] >= 1
    for label in ("chk-contiguous", "traceability", "file-line", "soft-cap"):
        assert by_label[label]["status"] == "pass", by_label
    assert any(f["severity"] == "error" for f in payload["findings"])

    # warning-only soft-cap: status pass with count 1; total warnings=1, exit 0
    repo = _make_repo(tmp_path, "repo-overcap")
    _, over_cap = _write_spec(repo, items=_over_cap_items(41))
    proc, payload = _run_json(str(over_cap))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    _assert_payload_schema(payload)
    assert payload["errors"] == 0 and payload["warnings"] == 1
    soft_cap = next(c for c in payload["checks"] if c["label"] == "soft-cap")
    assert soft_cap == {"label": "soft-cap", "status": "pass", "count": 1}

    # degraded: unresolvable repo root degrades only file-line; total degraded, exit 0
    work = tmp_path / "nogit"
    spec = work / "spec"
    (spec / "checklists").mkdir(parents=True)
    (spec / "requirements.md").write_text(BASE_REQUIREMENTS, encoding="utf-8")
    degraded_checklist = spec / "checklists" / "ux.md"
    degraded_checklist.write_text(_checklist_text(CLEAN_ITEMS), encoding="utf-8")
    proc, payload = _run_json(str(degraded_checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    _assert_payload_schema(payload)
    assert payload["status"] == "degraded"
    by_label = {c["label"]: c for c in payload["checks"]}
    assert by_label["file-line"]["status"] == "degraded"
    for label in ("chk-contiguous", "traceability", "forbidden-leading", "soft-cap"):
        assert by_label[label]["status"] == "pass", by_label
    assert any(
        f["label"] == "repo-unresolvable" and f["severity"] == "warning"
        for f in payload["findings"]
    )


def test_softcap_over_cap_undeclared_is_warning_only(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=_over_cap_items(41))
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["errors"] == 0 and payload["warnings"] == 1
    findings = [
        f for f in payload["findings"] if f["label"] == "soft-cap-overflow-undeclared"
    ]
    assert len(findings) == 1 and findings[0]["severity"] == "warning"
    soft_cap = next(c for c in payload["checks"] if c["label"] == "soft-cap")
    assert soft_cap["status"] == "pass" and soft_cap["count"] == 1
    assert payload["status"] == "ok"


# --------------------------------------------------------------------------- #
# requirements / repo resolution (C-03 / C-04)
# --------------------------------------------------------------------------- #


def test_requirements_default_derivation_and_explicit_path(tmp_path):
    # checklists/ layout -> parent.parent / requirements.md
    repo = _make_repo(tmp_path, "repo-checklists")
    _, in_checklists = _write_spec(repo)
    proc, payload = _run_json(str(in_checklists))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["errors"] == 0

    # sibling layout -> same directory / requirements.md
    repo = _make_repo(tmp_path, "repo-sibling")
    _, sibling = _write_spec(repo, in_checklists=False)
    proc, payload = _run_json(str(sibling))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["errors"] == 0

    # explicit --requirements wins
    repo = _make_repo(tmp_path, "repo-explicit")
    _, checklist = _write_spec(repo, in_checklists=False, requirements=None)
    other = tmp_path / "elsewhere" / "requirements.md"
    other.parent.mkdir()
    other.write_text(BASE_REQUIREMENTS, encoding="utf-8")
    proc, payload = _run_json(str(checklist), "--requirements", str(other))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert payload["errors"] == 0

    # derived target missing -> exit 2
    repo = _make_repo(tmp_path, "repo-missing-req")
    _, orphan = _write_spec(repo, requirements=None)
    proc = _run(str(orphan))
    assert proc.returncode == 2, proc.stdout + proc.stderr


def test_repo_resolution_explicit_and_git_ancestor(tmp_path):
    repo = _make_repo(tmp_path, "repo-root")
    (repo / "src").mkdir()
    (repo / "src" / "app.py").write_text("a\nb\nc\n", encoding="utf-8")

    # default: nearest ancestor containing .git is resolved
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Is src/app.py:2 covered by requirements? [FR-001]",
    ])
    proc, payload = _run_json(str(checklist))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    file_line = next(c for c in payload["checks"] if c["label"] == "file-line")
    assert file_line["status"] == "pass"

    # explicit --repo points the file:line resolution at another root
    other_repo = tmp_path / "other-repo"
    (other_repo / "lib").mkdir(parents=True)
    (other_repo / "lib" / "tool.py").write_text("x\ny\n", encoding="utf-8")
    repo2 = _make_repo(tmp_path, "repo-second")
    _, checklist2 = _write_spec(repo2, items=[
        "- [ ] CHK001 Is lib/tool.py:1 covered by requirements? [FR-001]",
    ])
    proc, payload = _run_json(str(checklist2), "--repo", str(other_repo))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    file_line = next(c for c in payload["checks"] if c["label"] == "file-line")
    assert file_line["status"] == "pass"


# --------------------------------------------------------------------------- #
# exit codes (C-06)
# --------------------------------------------------------------------------- #


def test_exit_codes_0_1_2(tmp_path):
    # 0: clean checklist
    repo = _make_repo(tmp_path, "repo-0")
    _, clean = _write_spec(repo)
    assert _run(str(clean)).returncode == 0

    # 1: at least one error finding
    repo = _make_repo(tmp_path, "repo-1")
    _, error = _write_spec(repo, items=[
        "- [ ] CHK001 Verify requirements are defined. [FR-001]",
    ])
    assert _run(str(error)).returncode == 1

    # 2: missing checklist file
    assert _run(str(tmp_path / "missing-checklist.md")).returncode == 2

    # 2: checklist non-UTF-8
    repo = _make_repo(tmp_path, "repo-binary")
    spec = repo / "spec"
    (spec / "checklists").mkdir(parents=True)
    (spec / "requirements.md").write_text(BASE_REQUIREMENTS, encoding="utf-8")
    binary = spec / "checklists" / "ux.md"
    binary.write_bytes(b"\xff\xfe\x00not-utf8")
    assert _run(str(binary)).returncode == 2

    # 2: zero items
    repo = _make_repo(tmp_path, "repo-zero")
    _, zero = _write_spec(
        repo, checklist_text="# Checklist\n\n## Completeness\n\nNo items.\n"
    )
    assert _run(str(zero)).returncode == 2

    # 2: explicit requirements missing
    repo = _make_repo(tmp_path, "repo-req-missing")
    _, checklist = _write_spec(repo)
    proc = _run(str(checklist), "--requirements", str(tmp_path / "nope.md"))
    assert proc.returncode == 2

    # 2: requirements unparsable
    repo = _make_repo(tmp_path, "repo-req-unparsable")
    _, checklist = _write_spec(
        repo, requirements="Just some prose without headings or definitions.\n"
    )
    proc = _run(str(checklist))
    assert proc.returncode == 2, proc.stdout + proc.stderr

    # 2: --repo non-directory
    repo = _make_repo(tmp_path, "repo-bad-root")
    _, checklist = _write_spec(repo)
    proc = _run(str(checklist), "--repo", str(repo / "spec" / "requirements.md"))
    assert proc.returncode == 2, proc.stdout + proc.stderr

    # 2: invalid --lint rule name
    repo = _make_repo(tmp_path, "repo-bad-lint")
    _, checklist = _write_spec(repo)
    proc = _run(str(checklist), "--lint", "not-a-rule")
    assert proc.returncode == 2, proc.stdout + proc.stderr

    # 2: unknown option
    assert _run("--unknown-option").returncode == 2


# --------------------------------------------------------------------------- #
# determinism / zero-write / human isomorphism (C-05 / C-06)
# --------------------------------------------------------------------------- #


def test_zero_write_side_effects(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo)
    before_workspace = _snapshot(repo)
    before_engine_dir = _snapshot(ENGINE.parent)
    _run(str(checklist), "--json")
    _run(str(checklist))
    _run("-h")
    _run("--version")
    assert _snapshot(repo) == before_workspace, "engine wrote into the workspace"
    assert _snapshot(ENGINE.parent) == before_engine_dir, "engine wrote into scripts/python"


def test_repeated_stdout_is_byte_identical(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Verify requirements are defined. [FR-001]",
    ])
    json_first = _run(str(checklist), "--json")
    json_second = _run(str(checklist), "--json")
    assert json_first.returncode == json_second.returncode == 1
    assert json_first.stdout == json_second.stdout

    human_first = _run(str(checklist))
    human_second = _run(str(checklist))
    assert human_first.stdout == human_second.stdout


def test_human_output_isomorphic_with_json(tmp_path):
    repo = _make_repo(tmp_path)
    _, checklist = _write_spec(repo, items=[
        "- [ ] CHK001 Verify requirements are defined. [FR-001]",
        "- [ ] CHK002 Are success criteria traceable? [SC-001]",
    ])
    json_proc, payload = _run_json(str(checklist))
    human_proc = _run(str(checklist))
    assert json_proc.returncode == human_proc.returncode == 1
    human = human_proc.stdout
    assert payload["status"] in human
    for label in FIVE_LABELS:
        assert label in human, f"human output omits check {label!r}"
    assert "%d error(s), %d warning(s)" % (payload["errors"], payload["warnings"]) in human
    for finding in payload["findings"]:
        assert finding["label"] in human
        assert finding["message"] in human or str(finding["line"]) in human
    assert checklist.name in human or str(checklist) in human

    repo2 = _make_repo(tmp_path, "repo-warn")
    _, warn_checklist = _write_spec(repo2, items=_over_cap_items(41))
    warn_json_proc, warn_payload = _run_json(str(warn_checklist))
    warn_human = _run(str(warn_checklist)).stdout
    assert "0 error(s), 1 warning(s)" in warn_human
    assert warn_payload["status"] in warn_human


# --------------------------------------------------------------------------- #
# lint mode selection and interface parity (C-07 / C-23)
# --------------------------------------------------------------------------- #


def _lint_spec(tmp_path, requirements_line, items=None):
    repo = _make_repo(tmp_path)
    requirements = "# Requirements: Sample\n\n## Requirements\n\n" + requirements_line
    _, checklist = _write_spec(
        repo, items=items or [
            "- [ ] CHK001 Are requirements quality concerns recorded? [FR-001]",
        ], requirements=requirements,
    )
    return repo, checklist


def test_lint_mode_selection_dedup_and_parity(tmp_path):
    repo, checklist = _lint_spec(
        tmp_path,
        "- **FR-001**: The system must validate checklists.\n",
    )

    # single rule: rule name is checks[].label and findings[].label; identical schema
    proc, payload = _run_json(str(checklist), "--lint", "modal-verb-consistency")
    assert proc.returncode == 1, proc.stdout + proc.stderr
    _assert_payload_schema(payload, expect_structural=False)
    assert [c["label"] for c in payload["checks"]] == ["modal-verb-consistency"]
    assert payload["findings"]
    assert all(f["label"] == "modal-verb-consistency" for f in payload["findings"])
    for forbidden in FIVE_LABELS:
        assert forbidden not in [c["label"] for c in payload["checks"]]

    # repeated flag deduplicates preserving order
    _, repeated = _run_json(
        str(checklist), "--lint", "modal-verb-consistency",
        "--lint", "modal-verb-consistency",
    )
    assert [c["label"] for c in repeated["checks"]] == ["modal-verb-consistency"]

    # comma enumeration deduplicates and preserves the given order
    _, ordered = _run_json(
        str(checklist), "--lint", "modal-verb-consistency,scope-predicate-drift",
    )
    assert [c["label"] for c in ordered["checks"]] == [
        "modal-verb-consistency", "scope-predicate-drift",
    ]
    _, ordered_reverse = _run_json(
        str(checklist), "--lint", "scope-predicate-drift,modal-verb-consistency",
    )
    assert [c["label"] for c in ordered_reverse["checks"]] == [
        "scope-predicate-drift", "modal-verb-consistency",
    ]
    _, duplicated = _run_json(
        str(checklist), "--lint",
        "modal-verb-consistency,modal-verb-consistency",
    )
    assert [c["label"] for c in duplicated["checks"]] == ["modal-verb-consistency"]

    # all expands to the closed rule set in fixed order
    _, all_rules = _run_json(str(checklist), "--lint", "all")
    assert [c["label"] for c in all_rules["checks"]] == list(LINT_RULES)

    # interface parity: help / version / unknown option / invalid rule
    assert _run("--lint", "modal-verb-consistency", "-h").returncode == 0
    assert _run("--lint", "modal-verb-consistency", "--help").returncode == 0
    version = _run("--lint", "modal-verb-consistency", "--version")
    assert version.returncode == 0 and len(version.stdout.strip().splitlines()) == 1
    assert _run(
        str(checklist), "--lint", "modal-verb-consistency", "--bogus"
    ).returncode == 2
    assert _run(str(checklist), "--lint", "no-such-rule").returncode == 2

    # lint green fixture: zero findings, exit 0
    repo_green, green_checklist = _lint_spec(
        tmp_path / "green",
        "- **FR-001**: The system MUST validate checklists.\n",
    )
    proc, green_payload = _run_json(
        str(green_checklist), "--lint", "modal-verb-consistency"
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert green_payload["findings"] == []
    assert green_payload["status"] == "ok"
    entry = next(
        c for c in green_payload["checks"]
        if c["label"] == "modal-verb-consistency"
    )
    assert entry["status"] == "pass" and entry["count"] == 0

    # lint mode zero-write and byte-identical repeated stdout
    before = _snapshot(repo)
    first = _run(str(checklist), "--lint", "modal-verb-consistency", "--json")
    second = _run(str(checklist), "--lint", "modal-verb-consistency", "--json")
    assert first.returncode == second.returncode == 1
    assert first.stdout == second.stdout
    assert _snapshot(repo) == before
