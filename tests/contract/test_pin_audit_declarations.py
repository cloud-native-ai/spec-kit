"""Contract guard: the four pin declaration facts and their append-only registration.

Covers `contracts/wiring-and-distribution.contract.md` C-27: the four facts under
`shared/declarations/facts/`, their required keys (`fact` / `kind` / `statement` /
`consumers` / `former_carriers`), the closed-set domains and the scan-surface
mapping structure read through `scripts/python/declaration_reader.py`, and the
append-only flat-key registration in `shared/declarations/contract.yaml`.

The drift counterexamples assert both sides of C-04/C-20: a mutated, missing or
corrupt fact turns this guard red and makes the engine exit 2 with no reading.
"""
from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
ENGINE_REL = "scripts/python/pin-audit.py"
READER_REL = "scripts/python/declaration_reader.py"
HELPER_REL = "scripts/python/script_interface_cli.py"
FACTS_REL = "shared/declarations/facts"
DECLARATIONS_REL = "shared/declarations"

FACT_SLUGS = (
    "pinning-declaration-kinds",
    "pinning-forms",
    "pinning-finding-labels",
    "pinning-scan-surface",
)
REQUIRED_KEYS = ("fact", "kind", "statement", "consumers", "former_carriers")
KINDS = {"pin", "emphasis"}
FORMS = {"pointer", "inline"}
LABELS = {
    "invalid-declaration",
    "dangling-pointer",
    "emphasis-incomplete",
    "emphasis-drift",
    "undeclared-duplicate",
    "second-owner",
    "stale-pin",
    "double-inline-conflict",
    "budget-exceeded",
    "unreadable-carrier",
}
EXPECTED_REGISTRATION = {
    slug: f"{FACTS_REL}/{slug}.yaml" for slug in FACT_SLUGS
}


def _reader():
    spec = importlib.util.spec_from_file_location("declaration_reader_132_t5", ROOT / READER_REL)
    assert spec is not None and spec.loader is not None, f"unable to load {READER_REL}"
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _fact_path(root: Path, slug: str) -> Path:
    return Path(root) / FACTS_REL / f"{slug}.yaml"


def _require_facts(root: Path) -> None:
    missing = [
        f"{FACTS_REL}/{slug}.yaml" for slug in FACT_SLUGS
        if not _fact_path(root, slug).is_file()
    ]
    assert not missing, f"missing subject: {', '.join(missing)}"


def _fact_body(root: Path, slug: str) -> dict:
    path = _fact_path(root, slug)
    assert path.is_file(), f"missing subject: {FACTS_REL}/{slug}.yaml"
    body = _reader().parse_subset(path.read_text(encoding="utf-8"), str(path))
    assert isinstance(body, dict), f"{slug} does not parse as a mapping"
    return body


def _closed_members(root: Path, slug: str, expected_kind: str) -> list[str]:
    body = _fact_body(root, slug)
    assert body.get("kind") == expected_kind, f"{slug} kind is {body.get('kind')!r}"
    statement = body.get("statement")
    assert isinstance(statement, list), f"{slug} statement must be a list"
    members = [str(item) for item in statement]
    assert all(members), f"{slug} statement carries an empty member"
    return members


def _check_surface(root: Path) -> dict:
    body = _fact_body(root, "pinning-scan-surface")
    assert body.get("kind") == "mapping"
    statement = body.get("statement")
    assert isinstance(statement, dict), "scan-surface statement must be a mapping"
    for key in ("rule", "families", "instruction_surface", "exclusions", "non_observable"):
        assert key in statement, f"scan-surface statement misses key {key!r}"
    assert str(statement["rule"]) == "source-shadows-runtime"
    families = statement["families"]
    assert isinstance(families, list) and len(families) == 3, (
        "the scan-surface fact must declare three families")
    rows = []
    for family in families:
        assert isinstance(family, dict), f"family row is not a mapping: {family!r}"
        for key in ("name", "source", "runtime"):
            assert key in family, f"family row misses {key!r}: {family!r}"
        rows.append((str(family["name"]), str(family["source"]), str(family["runtime"])))
    assert rows == [
        ("skills", "skills", ".specify/skills"),
        ("templates", "templates", ".specify/templates"),
        ("shared", "shared", ".specify/shared"),
    ], f"scan-surface families drifted: {rows}"
    assert str(statement["instruction_surface"]) == ".specify/instructions.md"
    exclusions = statement["exclusions"]
    assert isinstance(exclusions, list) and len(exclusions) >= 3, (
        "exclusions must hold at least three rows")
    assert all(str(item).strip() for item in exclusions)
    non_observable = statement["non_observable"]
    assert isinstance(non_observable, list) and len(non_observable) == 5, (
        "non_observable must hold exactly five rows")
    assert all(str(item).strip() for item in non_observable)
    return statement


def _check_facts_at(root: Path) -> None:
    root = Path(root)
    _require_facts(root)
    for slug in FACT_SLUGS:
        body = _fact_body(root, slug)
        missing = [key for key in REQUIRED_KEYS if key not in body]
        assert not missing, f"{slug} misses required keys {missing}"
        assert str(body.get("fact")) == slug
        consumers = [str(item) for item in body.get("consumers") or []]
        assert "scripts/python/pin-audit.py" in consumers, (
            f"{slug} consumers must name the engine scripts/python/pin-audit.py")
        assert list(body.get("former_carriers") or []) == [], (
            f"{slug} former_carriers must be an empty sequence")
    assert set(_closed_members(root, "pinning-declaration-kinds", "closed-set")) == KINDS
    assert set(_closed_members(root, "pinning-forms", "closed-set")) == FORMS
    assert set(_closed_members(root, "pinning-finding-labels", "closed-set")) == LABELS
    _check_surface(root)


def _closed_yaml(slug: str, members) -> str:
    lines = [f"fact: {slug}", "kind: closed-set", "statement:"]
    lines += [f"  - {member}" for member in members]
    lines += ["consumers:", "  - scripts/python/pin-audit.py", "former_carriers: []"]
    return "\n".join(lines) + "\n"


def _engine_repo_copy(tmp_path: Path, name: str = "engine_repo") -> Path:
    repo = tmp_path / name
    (repo / "scripts" / "python").mkdir(parents=True)
    for rel in (ENGINE_REL, READER_REL, HELPER_REL):
        src = ROOT / rel
        assert src.is_file(), f"missing subject: {rel}"
        shutil.copy2(src, repo / rel)
    shutil.copytree(ROOT / DECLARATIONS_REL, repo / DECLARATIONS_REL)
    return repo


def _run_engine(repo: Path, *args) -> subprocess.CompletedProcess:
    engine = repo / ENGINE_REL
    assert engine.is_file(), f"missing subject: {ENGINE_REL}"
    return subprocess.run(
        [sys.executable, str(engine), *[str(a) for a in args]],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def _clean_workspace(tmp_path: Path) -> Path:
    ws = tmp_path / "ws"
    carrier = ws / "skills/demo/SKILL.md"
    carrier.parent.mkdir(parents=True, exist_ok=True)
    carrier.write_text(
        "# Demo\n\n## Hard Constraints\n\n<!-- pin\nkind: pin\nform: inline\n"
        "site: skills/demo/SKILL.md#Hard Constraints\ntheme: t\nconsumer: c\n"
        "reason: r\nreview: rv\n-->\n",
        encoding="utf-8")
    return ws


def _assert_no_reading(proc: subprocess.CompletedProcess) -> None:
    out = proc.stdout.decode("utf-8", "replace")
    assert '"workspace_root"' not in out, f"exit-2 printed a reading: {out[:300]}"
    for marker in ("declarations:", "findings:", "not observable:"):
        assert marker not in out, f"exit-2 printed reading section {marker!r}: {out[:300]}"


# --------------------------------------------------------------------------- #
# C-27 — the four facts: required keys, domains, scan-surface mapping, reader
# --------------------------------------------------------------------------- #

def test_c27_four_facts_declare_required_keys_and_domains():
    _check_facts_at(ROOT)


def test_c27_scan_surface_mapping_structure():
    statement = _check_surface(ROOT)
    assert len(statement["families"]) == 3
    assert len(statement["exclusions"]) >= 3
    assert len(statement["non_observable"]) == 5


def test_c27_declaration_reader_loads_each_fact():
    _require_facts(ROOT)
    reader = _reader()
    for slug in FACT_SLUGS:
        fact = reader.load_fact(str(ROOT), slug)
        assert fact["body"]["fact"] == slug
        assert isinstance(fact["body"]["statement"], (list, dict))


def test_c27_declaration_reader_cli_get_each_fact():
    _require_facts(ROOT)
    for slug in FACT_SLUGS:
        proc = subprocess.run(
            [sys.executable, str(ROOT / READER_REL), "--action", "get",
             "--fact", slug, "--repo", str(ROOT)],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        assert proc.returncode == 0, (
            f"declaration_reader --action get {slug} failed: {proc.stderr.decode()[:300]}")
        payload = json.loads(proc.stdout.decode("utf-8"))
        assert payload["body"]["fact"] == slug


def test_c27_contract_yaml_append_only_registration():
    _require_facts(ROOT)
    contract = _reader().load_contract(str(ROOT))
    for slug, expected_path in EXPECTED_REGISTRATION.items():
        assert slug in contract, f"contract.yaml misses flat-key registration {slug!r}"
        assert str(contract[slug]) == expected_path, (
            f"registration {slug!r} points at {contract[slug]!r}, expected {expected_path!r}")
    for key in ("schema", "yaml_subset", "fact_kinds", "required_fact_keys", "registered_facts"):
        assert key in contract, f"pre-existing contract key {key!r} was removed"
    assert isinstance(contract["registered_facts"], list), (
        "the registered_facts sequence must stay a sequence")
    assert [str(item) for item in contract["required_fact_keys"]] == list(REQUIRED_KEYS)


# --------------------------------------------------------------------------- #
# drift counterexamples — mutated, missing and corrupt facts
# --------------------------------------------------------------------------- #

def test_c27_mutated_fact_turns_the_guard_red(tmp_path):
    root = tmp_path / "copy"
    shutil.copytree(ROOT / DECLARATIONS_REL, root / DECLARATIONS_REL)
    _check_facts_at(root)
    target = _fact_path(root, "pinning-forms")
    original = target.read_text(encoding="utf-8")
    target.write_text(_closed_yaml("pinning-forms", ["pointer", "inline", "exotic"]),
                      encoding="utf-8")
    with pytest.raises(AssertionError):
        _check_facts_at(root)
    target.write_text(original, encoding="utf-8")
    _check_facts_at(root)


def test_c27_missing_fact_turns_the_guard_red(tmp_path):
    root = tmp_path / "copy"
    shutil.copytree(ROOT / DECLARATIONS_REL, root / DECLARATIONS_REL)
    _require_facts(root)
    _fact_path(root, "pinning-finding-labels").unlink()
    with pytest.raises(AssertionError):
        _check_facts_at(root)


def test_c04_c20_mutated_fact_member_makes_the_engine_exit_two(tmp_path):
    repo = _engine_repo_copy(tmp_path, "repo_mutated")
    _require_facts(repo)
    target = _fact_path(repo, "pinning-forms")
    target.write_text(_closed_yaml("pinning-forms", ["pointer", "inline", "exotic"]),
                      encoding="utf-8")
    proc = _run_engine(repo, "--workspace-root", str(_clean_workspace(tmp_path)), "--json")
    assert proc.returncode == 2, (
        f"a mutated fact member must exit 2, got {proc.returncode}")
    _assert_no_reading(proc)


def test_c04_c20_missing_fact_makes_the_engine_exit_two(tmp_path):
    repo = _engine_repo_copy(tmp_path, "repo_missing")
    _require_facts(repo)
    _fact_path(repo, "pinning-forms").unlink()
    proc = _run_engine(repo, "--workspace-root", str(_clean_workspace(tmp_path)), "--json")
    assert proc.returncode == 2, f"a missing fact must exit 2, got {proc.returncode}"
    _assert_no_reading(proc)


def test_c04_c20_corrupt_fact_makes_the_engine_exit_two(tmp_path):
    repo = _engine_repo_copy(tmp_path, "repo_corrupt")
    _require_facts(repo)
    _fact_path(repo, "pinning-declaration-kinds").write_text(
        "fact: pinning-declaration-kinds\nkind: closed-set\n"
        "statement: [pin, emphasis]\n",
        encoding="utf-8")
    proc = _run_engine(repo, "--workspace-root", str(_clean_workspace(tmp_path)), "--json")
    assert proc.returncode == 2, f"a corrupt fact must exit 2, got {proc.returncode}"
    _assert_no_reading(proc)

