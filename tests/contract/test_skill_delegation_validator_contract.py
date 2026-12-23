"""Contract guards for the read-only skill-delegation checker and its declaration fact (C-32…C-45).

Pinned test-function inventory: C-55 validator module (12 functions). Fixtures build
temporary trees in ``tmp_path`` and exercise the checker CLI. Red-first: on the
implement-entry tree the checker and fact are absent; every test fails naming the missing
subject rather than on an import, syntax or fixture error.
"""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
CHECKER_REL = "scripts/python/skill-delegation-check.py"
CHECKER = REPO_ROOT / CHECKER_REL
CHECKER_MIRROR = REPO_ROOT / ".specify" / CHECKER_REL
FACT_REL = "shared/declarations/facts/skill-delegation.yaml"
FACT = REPO_ROOT / FACT_REL
FACT_MIRROR = REPO_ROOT / ".specify" / FACT_REL
DECLARATION_READER = REPO_ROOT / "scripts/python/declaration_reader.py"

EXPECTED_LABELS = {
    "delegation-cycle",
    "undeclared-delegation-target",
    "unresolvable-delegation-target",
    "duplicate-delegation-target",
    "forbidden-delegation-target",
    "empty-delegation-condition",
    "malformed-delegation-declaration",
}

EXPECTED_GRAMMAR = {
    "heading": "## Delegation Declaration",
    "item_prefix": "- ",
    "separator": " \u2014 ",
    "target_delimiter": "`",
}

EXPECTED_VERBS = {
    "delegate", "delegates", "delegated", "delegation",
    "invoke", "invokes", "invoked",
    "dispatch", "dispatches", "dispatched",
    "apply", "applies", "applied",
    "call", "calls", "called",
    "execute", "executes", "executed",
    "委派", "委托", "调用", "派发", "驱动", "执行",
}

REQUIRED_MARKERS = {
    "pointer": {
        "§", "owner", "rule", "rules", "see", "reference", "concept", "contract",
        "convention", "belongs to", "参考", "见", "定义", "规则", "契约", "概念",
        "约定", "解释", "归", "本身",
    },
    "handoff": {"handoff", "hand off", "hand over", "交接", "回交", "软协同"},
    "inbound": {
        "delegated by", "delegated from", "invoked by", "invoked from",
        "called by", "called from", "dispatched by", "dispatched from",
        "被委派", "被调用", "被派发", "被驱动",
    },
    "negation": {
        "MUST NOT", "must not", "no", "not", "never", "none", "不适用",
        "不得", "禁止", "不调用", "不委派", "不执行", "不派发",
    },
    "runner": {"run-skills", "命令面回退", "command-face fallback"},
}

FINDING_KEYS = {"code", "skill", "path", "line", "detail"}
BACKFILL_SKILLS = (
    "skills/internal/manage-instructions/SKILL.md",
    "skills/internal/manage-todo/SKILL.md",
    "skills/internal/research-feature/SKILL.md",
    "skills/external/sdd-loop-driver/SKILL.md",
    "skills/external/sdd-project-setup/SKILL.md",
    "skills/external/sdd-house-keeping/SKILL.md",
    "skills/external/humanize-conclusion/SKILL.md",
    "skills/external/coaching-skills/SKILL.md",
)


def _require_checker():
    assert CHECKER.is_file(), f"missing subject: {CHECKER_REL}"
    assert DECLARATION_READER.is_file(), (
        "missing prerequisite: scripts/python/declaration_reader.py"
    )


def _run_checker(args, cwd=None):
    _require_checker()
    proc = subprocess.run(
        [sys.executable, str(CHECKER), *[str(a) for a in args]],
        cwd=str(cwd or REPO_ROOT),
        capture_output=True,
        text=True,
        timeout=120,
        env=dict(os.environ),
    )
    return proc


def _parse_json(proc):
    assert proc.stdout.strip(), f"checker produced no JSON stdout; stderr={proc.stderr!r}"
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        raise AssertionError(f"checker stdout is not JSON: {exc}: {proc.stdout!r}")


def _fact_text():
    assert FACT.is_file(), f"missing subject: {FACT_REL}"
    return FACT.read_text(encoding="utf-8")


def _load_reader():
    assert DECLARATION_READER.is_file(), "missing declaration_reader.py"
    spec = importlib.util.spec_from_file_location(
        "skill_delegation_declaration_reader", DECLARATION_READER
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _assert_fact_contract():
    assert FACT.is_file(), f"missing subject: {FACT_REL}"
    dr = _load_reader()
    body = dr.parse_subset(_fact_text(), str(FACT))
    assert isinstance(body, dict), "fact must parse as a mapping"
    assert {"fact", "kind", "statement", "consumers", "former_carriers"} <= set(body)
    assert body["fact"] == "skill-delegation"
    assert body["kind"] == "mapping"
    assert body["former_carriers"] == []
    consumers = set(body["consumers"])
    assert "scripts/python/skill-delegation-check.py" in consumers
    assert "tests/contract/test_skill_delegation_validator_contract.py" in consumers
    statement = body["statement"]
    assert isinstance(statement, dict)
    assert list(statement.keys()) == [
        "finding_labels",
        "declaration_grammar",
        "driver_loop_targets",
        "execution_context_verbs",
        "audit_exclusion_markers",
    ]
    labels = statement["finding_labels"]
    assert len(labels) == 7 and set(labels) == EXPECTED_LABELS
    assert dict(statement["declaration_grammar"]) == EXPECTED_GRAMMAR
    assert statement["driver_loop_targets"] == ["sdd-loop-driver"]
    verbs = statement["execution_context_verbs"]
    assert len(verbs) == len(EXPECTED_VERBS) and set(verbs) == EXPECTED_VERBS
    markers = statement["audit_exclusion_markers"]
    assert set(markers.keys()) == set(REQUIRED_MARKERS.keys())
    for group, required in REQUIRED_MARKERS.items():
        values = markers[group]
        assert isinstance(values, list) and values, f"marker group {group} is empty"
        values_set = set(values)
        assert required <= values_set, (
            f"audit_exclusion_markers[{group!r}] missing members: {sorted(required - values_set)}"
        )
    loaded = dr.load_fact(str(REPO_ROOT), "skill-delegation")
    assert loaded["body"]["fact"] == "skill-delegation"


def _string_literals(tree):
    docstrings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.body and isinstance(node.body[0], ast.Expr) and \
                    isinstance(node.body[0].value, ast.Constant) and \
                    isinstance(node.body[0].value.value, str):
                docstrings.add(id(node.body[0].value))
    values = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docstrings:
            values.append(node.value)
    return values


def _assert_checker_reads_fact_only():
    source = CHECKER.read_text(encoding="utf-8")
    tree = ast.parse(source)
    dr = _load_reader()
    body = dr.parse_subset(_fact_text(), str(FACT))
    statement = body["statement"]
    forbidden = set(EXPECTED_LABELS)
    forbidden |= set(statement["declaration_grammar"].values())
    forbidden |= set(statement["driver_loop_targets"])
    forbidden |= set(statement["execution_context_verbs"])
    for group_values in statement["audit_exclusion_markers"].values():
        forbidden |= {value for value in group_values if isinstance(value, str)}
    leaks = sorted({value for value in _string_literals(tree) if value in forbidden})
    assert not leaks, f"checker source embeds fact-owned literals: {leaks}"
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported |= {alias.name.split(".")[0] for alias in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module.split(".")[0])
    network = imported & {"socket", "urllib", "http", "requests", "ftplib",
                          "telnetlib", "smtplib", "ssl"}
    assert not network, f"checker imports network modules: {sorted(network)}"


def _make_tree(base: Path, *, fact_text=None, fact_present=True, layer_present=True) -> Path:
    root = base / "repo"
    root.mkdir(parents=True, exist_ok=True)
    if layer_present:
        facts_dir = root / "shared" / "declarations" / "facts"
        facts_dir.mkdir(parents=True, exist_ok=True)
        if fact_present:
            text = _fact_text() if fact_text is None else fact_text
            (facts_dir / "skill-delegation.yaml").write_text(text, encoding="utf-8")
    return root


def _write_skill(root: Path, name: str, body: str = "", layer: str = "external") -> Path:
    path = root / "skills" / layer / name / "SKILL.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    classification = "external" if layer == "external" else "internal"
    content = (
        "---\n"
        f"name: {name}\n"
        f"description: {name} fixture skill\n"
        f'skill_id: "<SKILL:.specify/skills/{name}/SKILL.md>"\n'
        f"classification: {classification}\n"
        "---\n\n"
        f"# {name}\n\n"
        f"{body}"
    )
    path.write_text(content, encoding="utf-8")
    return path


def _decl(name: str, entries, extra: str = "") -> str:
    lines = "\n".join(entries)
    return (
        "## Delegation Declaration\n\n"
        f"{lines}\n\n"
        f"{extra}"
        "## Wrap-up\n\n"
    )


def _assert_findings_shape(findings, root: Path):
    assert isinstance(findings, list)
    for finding in findings:
        assert set(finding.keys()) == FINDING_KEYS, f"finding keys: {sorted(finding.keys())}"
        assert finding["code"] in EXPECTED_LABELS
        assert isinstance(finding["skill"], str) and finding["skill"]
        assert isinstance(finding["line"], int) and finding["line"] >= 1
        assert isinstance(finding["detail"], str) and finding["detail"].strip()
        rel = finding["path"]
        assert isinstance(rel, str) and not Path(rel).is_absolute()
        assert (root / rel).is_file(), f"finding path does not resolve under fixture repo: {rel}"
    assert findings == sorted(
        findings, key=lambda f: (f["path"], f["line"], f["code"], f["skill"])
    )


def _check(root: Path):
    proc = _run_checker(["--action", "check", "--repo", str(root), "--format", "json"])
    payload = _parse_json(proc)
    return proc, payload


def _snapshot_tree(root: Path):
    snap = {}
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root).as_posix()
        if path.is_dir():
            snap[rel] = ("dir", None, None)
        else:
            stat = path.stat()
            snap[rel] = ("file", hashlib.sha256(path.read_bytes()).hexdigest(),
                         stat.st_mtime_ns)
    return snap


def test_checker_help_version_and_unknown_option():
    _require_checker()
    for flag in ("-h", "--help"):
        proc = _run_checker([flag])
        assert proc.returncode == 0, proc.stderr
        low = proc.stdout.lower()
        for label in ("usage", "options", "side-effects", "exit-codes"):
            assert label in low, f"{flag} output missing {label!r}: {proc.stdout!r}"
    version = _run_checker(["--version"])
    assert version.returncode == 0, version.stderr
    lines = [line for line in version.stdout.splitlines() if line.strip()]
    assert len(lines) == 1, f"--version must be a single line: {version.stdout!r}"
    assert re.fullmatch(r"skill-delegation-check(?:\.py)?\s+\S+", lines[0].strip()), lines[0]
    unknown = _run_checker(["--definitely-not-an-option"])
    assert unknown.returncode == 2, f"unknown option must exit 2: {unknown.returncode}"
    assert "verdict" not in unknown.stdout.lower()
    bad_action = _run_checker(["--action", "bogus"])
    assert bad_action.returncode == 2
    assert "verdict" not in bad_action.stdout.lower()


def test_checker_repo_tree_pass_and_exit_zero(tmp_path: Path):
    _require_checker()
    proc = _run_checker(
        ["--action", "check", "--repo", str(REPO_ROOT), "--format", "json"]
    )
    assert proc.returncode == 0, f"repo tree must pass:\n{proc.stdout}\n{proc.stderr}"
    payload = _parse_json(proc)
    assert set(payload.keys()) == {
        "schema_version", "action", "tree_mode", "verdict", "skills_checked",
        "findings", "fact",
    }
    assert payload["schema_version"] == 1
    assert payload["action"] == "check"
    assert payload["tree_mode"] == "framework-source"
    assert payload["verdict"] == "pass"
    assert payload["skills_checked"] == 61
    assert payload["findings"] == []
    assert payload["fact"] == "skill-delegation"

    text = _run_checker(
        ["--action", "check", "--repo", str(REPO_ROOT), "--format", "text"]
    )
    assert text.returncode == 0, text.stderr
    non_empty = [line for line in text.stdout.splitlines() if line.strip()]
    assert non_empty[-1] == "skill-delegation-check: verdict=pass skills=61 findings=0"

    default_repo = _run_checker(["--action", "check", "--format", "json"], cwd=tmp_path)
    assert default_repo.returncode == 0, default_repo.stderr
    default_payload = _parse_json(default_repo)
    assert default_payload["tree_mode"] == "framework-source"
    assert default_payload["verdict"] == "pass"

    client = tmp_path / "client"
    facts = client / ".specify" / "shared" / "declarations" / "facts"
    facts.mkdir(parents=True)
    (facts / "skill-delegation.yaml").write_text(_fact_text(), encoding="utf-8")
    skill = client / ".specify" / "skills" / "alpha" / "SKILL.md"
    skill.parent.mkdir(parents=True)
    skill.write_text(
        "---\nname: alpha\ndescription: alpha fixture\n---\n\n# alpha\n\nBody.\n",
        encoding="utf-8",
    )
    client_proc = _run_checker(
        ["--action", "check", "--repo", str(client), "--format", "json"]
    )
    assert client_proc.returncode == 0, f"{client_proc.stdout}\n{client_proc.stderr}"
    client_payload = _parse_json(client_proc)
    assert client_payload["tree_mode"] == "client-install"
    assert client_payload["verdict"] == "pass"
    assert client_payload["skills_checked"] == 1

    empty = tmp_path / "empty"
    empty.mkdir()
    empty_proc = _run_checker(["--action", "check", "--repo", str(empty), "--format", "json"])
    assert empty_proc.returncode == 2
    assert "verdict" not in empty_proc.stdout.lower()
    assert empty_proc.stdout == ""
    assert "owner-unavailable" in empty_proc.stderr
    assert empty_proc.stderr.strip()


def test_checker_missing_and_malformed_fact_exit_two(tmp_path: Path):
    _require_checker()
    _assert_fact_contract()
    _assert_checker_reads_fact_only()

    missing = _make_tree(tmp_path / "missing", fact_present=False)
    _write_skill(missing, "alpha")
    missing_proc = _run_checker(
        ["--action", "check", "--repo", str(missing), "--format", "json"]
    )
    assert missing_proc.returncode == 2
    assert "verdict" not in missing_proc.stdout.lower()
    assert missing_proc.stdout == ""
    assert "declaration-absent: skill-delegation" in missing_proc.stderr
    assert missing_proc.stderr.strip()

    no_layer = _make_tree(tmp_path / "nolayer", layer_present=False)
    _write_skill(no_layer, "alpha")
    no_layer_proc = _run_checker(
        ["--action", "check", "--repo", str(no_layer), "--format", "json"]
    )
    assert no_layer_proc.returncode == 2
    assert "verdict" not in no_layer_proc.stdout.lower()
    assert no_layer_proc.stdout == ""
    assert "owner-unavailable" in no_layer_proc.stderr
    assert no_layer_proc.stderr.strip()

    malformed = _make_tree(
        tmp_path / "malformed",
        fact_text="fact: skill-delegation\nkind: mapping\nstatement: [broken, flow]\n",
    )
    _write_skill(malformed, "alpha")
    malformed_proc = _run_checker(
        ["--action", "check", "--repo", str(malformed), "--format", "json"]
    )
    assert malformed_proc.returncode == 2
    assert "verdict" not in malformed_proc.stdout.lower()
    assert malformed_proc.stdout == ""
    assert "owner-unavailable" in malformed_proc.stderr
    assert malformed_proc.stderr.strip()

    incomplete = _make_tree(
        tmp_path / "incomplete",
        fact_text=(
            "fact: skill-delegation\n"
            "kind: mapping\n"
            "statement:\n"
            "  finding_labels:\n"
            "    - delegation-cycle\n"
            "consumers:\n"
            "  - scripts/python/skill-delegation-check.py\n"
            "former_carriers: []\n"
        ),
    )
    _write_skill(incomplete, "alpha")
    incomplete_proc = _run_checker(
        ["--action", "check", "--repo", str(incomplete), "--format", "json"]
    )
    assert incomplete_proc.returncode == 2
    assert "verdict" not in incomplete_proc.stdout.lower()
    assert incomplete_proc.stdout == ""
    assert "owner-unavailable" in incomplete_proc.stderr
    assert incomplete_proc.stderr.strip()


def test_checker_zero_write_and_deterministic_output(tmp_path: Path):
    _require_checker()
    root = _make_tree(tmp_path / "det")
    _write_skill(root, "alpha")
    _write_skill(root, "caller", body=_decl("caller", [
        "- `alpha` \u2014 when the bounded task needs alpha",
    ]))
    before_tree = _snapshot_tree(root)
    checker_before = (CHECKER.stat().st_mtime_ns, CHECKER.read_bytes())
    fact_before = (FACT.stat().st_mtime_ns, FACT.read_bytes())

    first = _run_checker(["--action", "check", "--repo", str(root), "--format", "json"])
    second = _run_checker(["--action", "check", "--repo", str(root), "--format", "json"])
    assert first.returncode == 0, f"{first.stdout}\n{first.stderr}"
    assert second.returncode == 0
    assert first.stdout == second.stdout, "JSON output is not deterministic"

    first_text = _run_checker(["--action", "check", "--repo", str(root), "--format", "text"])
    second_text = _run_checker(["--action", "check", "--repo", str(root), "--format", "text"])
    assert first_text.returncode == 0
    assert second_text.returncode == 0
    assert first_text.stdout == second_text.stdout, "text output is not deterministic"

    after_tree = _snapshot_tree(root)
    assert after_tree == before_tree, "checker wrote to the scanned repository tree"
    assert (CHECKER.stat().st_mtime_ns, CHECKER.read_bytes()) == checker_before
    assert (FACT.stat().st_mtime_ns, FACT.read_bytes()) == fact_before


def test_declaration_grammar_valid_and_malformed_fixtures(tmp_path: Path):
    _require_checker()

    valid = _make_tree(tmp_path / "valid")
    for target in ("alpha", "beta", "gamma"):
        _write_skill(valid, target)
    _write_skill(valid, "absent-skill", body="No declaration here.\n")
    _write_skill(valid, "empty-skill", body=(
        "## Delegation Declaration\n\n"
        "<!-- empty declaration: blank lines and comments only -->\n\n"
        "## Wrap-up\n\n"
    ))
    _write_skill(valid, "valid-skill", body=_decl("valid-skill", [
        "- `alpha` \u2014 when a bounded task needs alpha",
        "- `skill:beta` \u2014 when the labelled form is used",
        "- `/gamma` \u2014 when the slash form names a skill",
    ]))
    valid_proc, valid_payload = _check(valid)
    assert valid_proc.returncode == 0, f"{valid_proc.stdout}\n{valid_proc.stderr}"
    assert valid_payload["findings"] == []
    assert valid_payload["verdict"] == "pass"

    malformed = _make_tree(tmp_path / "malformed")
    _write_skill(malformed, "alpha")
    _write_skill(malformed, "duplicate-h2", body=(
        "## Delegation Declaration\n\n"
        "## Wrap-up\n\n"
        "## Delegation Declaration\n\n"
        "## Wrap-up\n\n"
    ))
    _write_skill(malformed, "bad-line", body=_decl("bad-line", [
        "- alpha - missing backticks and em dash",
    ]))
    _write_skill(malformed, "empty-condition", body=_decl("empty-condition", [
        "- `alpha` \u2014 ",
    ]))
    proc, payload = _check(malformed)
    assert proc.returncode == 1
    _assert_findings_shape(payload["findings"], malformed)
    by_skill = {}
    for finding in payload["findings"]:
        by_skill.setdefault(finding["skill"], set()).add(finding["code"])
    assert "malformed-delegation-declaration" in by_skill.get("duplicate-h2", set())
    assert "malformed-delegation-declaration" in by_skill.get("bad-line", set())
    assert by_skill.get("empty-condition") == {"empty-delegation-condition"}


def test_each_finding_label_has_a_red_fixture(tmp_path: Path):
    _require_checker()
    root = _make_tree(tmp_path / "labels")
    for target in ("alpha", "gamma", "sdd-loop-driver"):
        _write_skill(root, target)
    _write_skill(root, "cycle-self", body=_decl("cycle-self", [
        "- `cycle-self` \u2014 when a recursive call is requested",
    ]))
    _write_skill(root, "undeclared", body=(
        "Delegate the bounded task to `gamma` skill.\n\n"
    ))
    _write_skill(root, "unresolvable", body=_decl("unresolvable", [
        "- `<missing-target>` \u2014 when the placeholder target is used",
    ]))
    _write_skill(root, "duplicate", body=_decl("duplicate", [
        "- `alpha` \u2014 first trigger",
        "- `skill:alpha` \u2014 second trigger",
    ]))
    _write_skill(root, "forbidden", body=_decl("forbidden", [
        "- `sdd-loop-driver` \u2014 when a driver target is requested",
    ]))
    _write_skill(root, "empty-condition", body=_decl("empty-condition", [
        "- `alpha` \u2014 ",
    ]))
    _write_skill(root, "malformed", body=_decl("malformed", [
        "- alpha \u2014 missing backticks",
    ]))
    proc, payload = _check(root)
    assert proc.returncode == 1
    _assert_findings_shape(payload["findings"], root)
    codes = {finding["code"] for finding in payload["findings"]}
    assert codes == EXPECTED_LABELS, f"each label needs a red fixture; got {sorted(codes)}"
    assert payload["verdict"] == "fail"


def test_self_and_static_cycle_findings(tmp_path: Path):
    _require_checker()

    self_tree = _make_tree(tmp_path / "self")
    _write_skill(self_tree, "alpha", body=_decl("alpha", [
        "- `alpha` \u2014 when calling itself",
    ]))
    self_proc, self_payload = _check(self_tree)
    assert self_proc.returncode == 1
    _assert_findings_shape(self_payload["findings"], self_tree)
    self_findings = [f for f in self_payload["findings"] if f["code"] == "delegation-cycle"]
    assert len(self_findings) == 1
    assert self_findings[0]["skill"] == "alpha"
    assert self_findings[0]["path"] == "skills/external/alpha/SKILL.md"

    cycle_tree = _make_tree(tmp_path / "cycle")
    _write_skill(cycle_tree, "alpha", body=_decl("alpha", [
        "- `beta` \u2014 when handing work to beta",
    ]))
    _write_skill(cycle_tree, "beta", body=_decl("beta", [
        "- `alpha` \u2014 when handing work back to alpha",
    ]))
    cycle_proc, cycle_payload = _check(cycle_tree)
    assert cycle_proc.returncode == 1
    _assert_findings_shape(cycle_payload["findings"], cycle_tree)
    cycle_findings = [f for f in cycle_payload["findings"] if f["code"] == "delegation-cycle"]
    assert len(cycle_findings) >= 2, "each cycle edge must produce a delegation-cycle finding"
    assert {f["skill"] for f in cycle_findings} == {"alpha", "beta"}

    acyclic_tree = _make_tree(tmp_path / "acyclic")
    handoff = {"alpha": "beta", "beta": "gamma"}
    for target in ("alpha", "beta", "gamma"):
        _write_skill(acyclic_tree, target, body=(
            _decl(target, [f"- `{handoff[target]}` \u2014 when handing off to {handoff[target]}"])
            if target in handoff else "Terminal skill.\n"
        ))
    acyclic_proc, acyclic_payload = _check(acyclic_tree)
    assert acyclic_proc.returncode == 0, f"{acyclic_proc.stdout}\n{acyclic_proc.stderr}"
    assert acyclic_payload["findings"] == []


def test_duplicate_and_driver_target_findings(tmp_path: Path):
    _require_checker()

    dup_tree = _make_tree(tmp_path / "duplicate")
    _write_skill(dup_tree, "alpha")
    dup_path = _write_skill(dup_tree, "caller", body=_decl("caller", [
        "- `alpha` \u2014 first trigger",
        "- `skill:alpha` \u2014 second trigger",
    ]))
    dup_proc, dup_payload = _check(dup_tree)
    assert dup_proc.returncode == 1
    _assert_findings_shape(dup_payload["findings"], dup_tree)
    dup_findings = [f for f in dup_payload["findings"]
                    if f["code"] == "duplicate-delegation-target"]
    assert len(dup_findings) == 1
    assert dup_findings[0]["skill"] == "caller"
    assert dup_findings[0]["path"] == "skills/external/caller/SKILL.md"
    lines = dup_path.read_text(encoding="utf-8").splitlines()
    second_line = next(i + 1 for i, line in enumerate(lines) if "second trigger" in line)
    assert dup_findings[0]["line"] == second_line

    driver_tree = _make_tree(tmp_path / "driver")
    _write_skill(driver_tree, "sdd-loop-driver")
    driver_path = _write_skill(driver_tree, "caller", body=_decl("caller", [
        "- `sdd-loop-driver` \u2014 when a driver target is named",
    ]))
    driver_proc, driver_payload = _check(driver_tree)
    assert driver_proc.returncode == 1
    _assert_findings_shape(driver_payload["findings"], driver_tree)
    driver_findings = [f for f in driver_payload["findings"]
                       if f["code"] == "forbidden-delegation-target"]
    assert len(driver_findings) == 1
    assert driver_findings[0]["skill"] == "caller"
    assert driver_findings[0]["path"] == "skills/external/caller/SKILL.md"
    driver_lines = driver_path.read_text(encoding="utf-8").splitlines()
    assert driver_findings[0]["line"] == next(
        i + 1 for i, line in enumerate(driver_lines) if "sdd-loop-driver" in line
    )

    command_tree = _make_tree(tmp_path / "command")
    _write_skill(command_tree, "caller", body=_decl("caller", [
        "- `speckit.plan` \u2014 when a command surface is named",
    ]))
    command_proc, command_payload = _check(command_tree)
    assert command_proc.returncode == 1
    _assert_findings_shape(command_payload["findings"], command_tree)
    assert [f["code"] for f in command_payload["findings"]] == [
        "unresolvable-delegation-target"
    ]


def test_undeclared_execution_reference_is_flagged(tmp_path: Path):
    _require_checker()

    root = _make_tree(tmp_path / "undeclared")
    _write_skill(root, "gamma")
    sentence = "Delegate the bounded task to `gamma` skill."
    source_path = _write_skill(root, "auditor", body=f"{sentence}\n")
    proc, payload = _check(root)
    assert proc.returncode == 1
    _assert_findings_shape(payload["findings"], root)
    findings = [f for f in payload["findings"]
                if f["code"] == "undeclared-delegation-target"]
    assert len(findings) == 1
    assert findings[0]["skill"] == "auditor"
    assert findings[0]["path"] == "skills/external/auditor/SKILL.md"
    lines = source_path.read_text(encoding="utf-8").splitlines()
    expected_line = next(i + 1 for i, line in enumerate(lines) if sentence in line)
    assert findings[0]["line"] == expected_line

    declared = _make_tree(tmp_path / "declared")
    _write_skill(declared, "gamma")
    _write_skill(declared, "auditor", body=(
        f"{sentence}\n\n" + _decl("auditor", [
            "- `gamma` \u2014 when the audit needs gamma",
        ])
    ))
    declared_proc, declared_payload = _check(declared)
    assert declared_proc.returncode == 0, f"{declared_proc.stdout}\n{declared_proc.stderr}"
    assert declared_payload["findings"] == []


def test_audit_exclusions_a_to_g_never_flag(tmp_path: Path):
    _require_checker()
    root = _make_tree(tmp_path / "exclusions")
    for target in ("gamma", "delta", "run-skills"):
        _write_skill(root, target)
    body = "\n".join([
        "## Programmatic Contract",
        "",
        "Invoke `delta` from the programmatic entry.",
        "",
        "## Delegation Declaration",
        "",
        "- `gamma` \u2014 when the audit needs gamma",
        "",
        "<!-- Invoke `delta` inside the declaration comment. -->",
        "",
        "## Wrap-up",
        "",
        "Invoke `delta` per the concept and rules.",
        "",
        "Hand off to `delta` and let it execute the next stage.",
        "",
        "Invoke `auditor` when needed.",
        "",
        "```text",
        "Invoke `delta` to execute the task.",
        "```",
        "",
        "Delegate the task to `.specify/skills/internal/<name>/SKILL.md`.",
        "",
        "Invoke `run-skills` to execute the target.",
        "",
        "Delegate `delta` only through command-face fallback.",
        "",
        "The task was delegated by `delta` for context.",
        "",
        "由 `delta` 委派 的任务。",
        "",
        "Do not delegate to `delta` here.",
        "",
    ])
    _write_skill(root, "auditor", body=body)
    proc, payload = _check(root)
    assert proc.returncode == 0, f"{proc.stdout}\n{proc.stderr}"
    assert payload["findings"] == [], f"exclusion fixtures produced findings: {payload['findings']}"


def test_references_files_are_out_of_audit_scope(tmp_path: Path):
    _require_checker()
    root = _make_tree(tmp_path / "references")
    _write_skill(root, "gamma")
    _write_skill(root, "auditor", body="Auditor body with no execution reference.\n")
    refs = root / "skills" / "external" / "auditor" / "references" / "notes.md"
    refs.parent.mkdir(parents=True, exist_ok=True)
    refs.write_text("Delegate the bounded task to `gamma` skill.\n", encoding="utf-8")
    proc, payload = _check(root)
    assert proc.returncode == 0, f"{proc.stdout}\n{proc.stderr}"
    assert payload["findings"] == [], (
        "references/**/*.md must stay outside the undeclared audit scope"
    )
    assert payload["skills_checked"] == 2


def test_backfilled_tree_has_zero_findings():
    _require_checker()
    for rel in BACKFILL_SKILLS:
        path = REPO_ROOT / rel
        assert path.is_file(), f"missing skill: {rel}"
        active = [
            line.strip() for line in path.read_text(encoding="utf-8").splitlines()
        ]
        assert "## Delegation Declaration" in active, (
            f"backfilled skill missing ## Delegation Declaration: {rel}"
        )
    proc = _run_checker(
        ["--action", "check", "--repo", str(REPO_ROOT), "--format", "json"]
    )
    assert proc.returncode == 0, f"{proc.stdout}\n{proc.stderr}"
    payload = _parse_json(proc)
    assert payload["verdict"] == "pass"
    assert payload["findings"] == []
    assert payload["skills_checked"] == 61
