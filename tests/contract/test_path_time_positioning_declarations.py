"""Contract guard: the minimal declaration fact and append-only registration (Feature 137).

Covers `contracts/declaration-and-wiring.contract.md` C-38…C-40 / C-50:
the fact schema with the exact six-key statement and two-key canonical tokens,
the nine closed result categories, the append-only `contract.yaml` registration
line (121 -> 122) read through `declaration_reader.py`, tampered / corrupt /
missing fact counterexamples (engine exit 2 via a tmp_path copy), and byte-level
mirror parity for the fact and the registration file.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
FACT_REL = "shared/declarations/facts/path-time-positioning.yaml"
FACT_MIRROR_REL = ".specify/shared/declarations/facts/path-time-positioning.yaml"
CONTRACT_REL = "shared/declarations/contract.yaml"
CONTRACT_MIRROR_REL = ".specify/shared/declarations/contract.yaml"
ENGINE_REL = "scripts/python/path-time-positioning.py"
READER_REL = "scripts/python/declaration_reader.py"

FACT = ROOT / FACT_REL
FACT_MIRROR = ROOT / FACT_MIRROR_REL
CONTRACT = ROOT / CONTRACT_REL
CONTRACT_MIRROR = ROOT / CONTRACT_MIRROR_REL
ENGINE = ROOT / ENGINE_REL

FULL40 = "0123456789abcdef0123456789abcdef01234567"

# Feature-base content hash of the 121-line shared/declarations/contract.yaml.
CONTRACT_BASELINE_LINES = 121
CONTRACT_BASELINE_SHA256 = (
    "1afd98e288f13a62289a93b8b0efc04669ef0b50574b3ef8459d0e5d82557c23"
)
REGISTRATION_LINE = "path-time-positioning: shared/declarations/facts/path-time-positioning.yaml"

TOP_LEVEL_KEYS = ("fact", "kind", "statement", "consumers", "former_carriers")
STATEMENT_KEYS = (
    "actions",
    "time_input_categories",
    "result_categories",
    "workspace_observations",
    "canonical_form_tokens",
    "exit_codes",
)
ACTIONS = ["parse", "format", "resolve", "check"]
TIME_INPUT_CATEGORIES = ["full-commit", "abbreviated-commit", "mutable-ref"]
RESULT_CATEGORIES = [
    "resolved", "invalid-locator", "unsafe-path", "revision-unresolvable",
    "path-absent", "not-a-file", "object-missing", "not-a-git-repo", "unreadable",
]
WORKSPACE_OBSERVATIONS = ["not-applicable", "clean", "dirty", "absent"]
CANONICAL_FORM_TOKENS = {
    "scheme_prefix": "file://",
    "filepath_hash_separator": "@",
}
EXIT_CODES = {"ok": "0", "locator-failure": "1", "input-error": "2"}


def _read(path: Path, rel: str = None) -> str:
    label = rel or path.relative_to(ROOT).as_posix()
    assert path.is_file(), f"missing subject: {label}"
    return path.read_text(encoding="utf-8")


def _require_fact_subject() -> None:
    assert FACT.is_file(), f"missing subject: {FACT_REL}"


def _load_reader():
    reader_path = ROOT / READER_REL
    assert reader_path.is_file(), f"missing subject: {READER_REL}"
    spec = importlib.util.spec_from_file_location("declaration_reader_137", reader_path)
    assert spec is not None and spec.loader is not None, "unable to load declaration_reader.py"
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _parse_fact(text: str, source: str = FACT_REL):
    reader = _load_reader()
    body = reader.parse_subset(text, source)
    assert isinstance(body, dict), f"{source} must parse as a mapping"
    return body


def _as_list(value, label: str):
    assert isinstance(value, list), f"{label} must be a list, got {value!r}"
    assert all(isinstance(item, str) for item in value), f"{label} members must be strings"
    return value


def _check_fact_schema(text: str) -> None:
    body = _parse_fact(text)
    for key in TOP_LEVEL_KEYS:
        assert key in body, f"fact is missing required key {key!r}"
    assert set(body) == set(TOP_LEVEL_KEYS), (
        f"fact top-level keys must be exactly {list(TOP_LEVEL_KEYS)}, got {sorted(body)}")
    assert body["fact"] == "path-time-positioning", body.get("fact")
    assert body["kind"] == "mapping", body.get("kind")
    assert body["former_carriers"] == [], f"former_carriers must be []: {body['former_carriers']!r}"

    consumers = _as_list(body["consumers"], "consumers")
    assert consumers and all(item.strip() for item in consumers), "consumers must be non-empty"
    assert "scripts/python/path-time-positioning.py" in consumers, (
        "consumers must include the engine scripts/python/path-time-positioning.py")
    assert any(
        item.startswith("tests/") and "test_path_time_positioning" in item
        for item in consumers
    ), "consumers must include the guard test paths"

    statement = body["statement"]
    assert isinstance(statement, dict), "statement must be a mapping"
    assert list(statement) == list(STATEMENT_KEYS), (
        f"statement keys must be {list(STATEMENT_KEYS)} in order, got {list(statement)}")
    assert "anchor_kinds" not in statement, "statement must not retain anchor_kinds"
    assert "anchor_kinds" not in text, "fact must not retain anchor_kinds"

    checks = (
        ("actions", ACTIONS),
        ("time_input_categories", TIME_INPUT_CATEGORIES),
        ("result_categories", RESULT_CATEGORIES),
        ("workspace_observations", WORKSPACE_OBSERVATIONS),
    )
    for key, expected in checks:
        actual = _as_list(statement[key], key)
        assert actual == expected, f"statement.{key} drifted: expected {expected}, got {actual}"

    tokens = statement["canonical_form_tokens"]
    assert isinstance(tokens, dict), "canonical_form_tokens must be a mapping"
    assert list(tokens) == list(CANONICAL_FORM_TOKENS), (
        f"canonical_form_tokens keys drifted: {list(tokens)}")
    for key, expected in CANONICAL_FORM_TOKENS.items():
        assert str(tokens[key]) == expected, (key, tokens[key], expected)
    for retired in ("temporal_path_separator", "anchor_lead",
                    "anchor_kind_value_separator", "escape_lead",
                    "escape_percent", "escape_hash"):
        assert retired not in tokens, f"canonical_form_tokens retains removed token {retired!r}"

    exit_codes = statement["exit_codes"]
    assert isinstance(exit_codes, dict), "exit_codes must be a mapping"
    assert list(exit_codes) == list(EXIT_CODES), f"exit_codes keys drifted: {list(exit_codes)}"
    for key, expected in EXIT_CODES.items():
        assert str(exit_codes[key]) == expected, (key, exit_codes[key], expected)


def _contract_lines(text: str):
    return text.splitlines()


def _check_contract_lines(lines) -> None:
    assert len(lines) == CONTRACT_BASELINE_LINES + 1, (
        f"contract.yaml must be 121 -> 122 lines, got {len(lines)}")
    assert lines[-1] == REGISTRATION_LINE, (
        f"last contract.yaml line must be {REGISTRATION_LINE!r}, got {lines[-1]!r}")
    prefix = ("\n".join(lines[:CONTRACT_BASELINE_LINES]) + "\n").encode("utf-8")
    assert hashlib.sha256(prefix).hexdigest() == CONTRACT_BASELINE_SHA256, (
        "contract.yaml existing keys/lines changed: the registration must be append-only")


def _check_mirror_pair(source: Path, mirror: Path, source_label: str, mirror_label: str) -> None:
    assert source.is_file(), f"missing subject: {source_label}"
    assert mirror.is_file(), f"missing mirror subject: {mirror_label}"
    assert mirror.read_bytes() == source.read_bytes(), (
        f"{mirror_label} must be byte-identical to {source_label}")


def _append_member(text: str, key: str, member: str) -> str:
    lines = text.splitlines(True)
    for index, line in enumerate(lines):
        if line.strip() == f"{key}:":
            cursor = index + 1
            while cursor < len(lines):
                stripped = lines[cursor].strip()
                if stripped.startswith("- "):
                    indent = len(lines[cursor]) - len(lines[cursor].lstrip())
                    lines.insert(cursor + 1, " " * indent + "- " + member + "\n")
                    return "".join(lines)
                if stripped and not stripped.startswith("#"):
                    break
                cursor += 1
    raise AssertionError(f"fixture could not locate block list {key!r}")


def _insert_leftover_anchor_kinds(text: str) -> str:
    marker = "statement:\n"
    assert marker in text, "fixture could not locate statement block"
    return text.replace(marker, marker + "  anchor_kinds:\n    - line\n", 1)


def _engine_repo_copy(tmp_path: Path) -> Path:
    assert ENGINE.is_file(), f"missing subject: {ENGINE_REL}"
    repo = tmp_path / "engine_repo"
    scripts = repo / "scripts" / "python"
    scripts.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ENGINE, scripts / "path-time-positioning.py")
    for helper in ("declaration_reader.py", "script_interface_cli.py"):
        source = ROOT / "scripts" / "python" / helper
        assert source.is_file(), f"missing subject: scripts/python/{helper}"
        shutil.copy2(source, scripts / helper)
    shutil.copy2(ROOT / "pyproject.toml", repo / "pyproject.toml")
    shutil.copytree(ROOT / "shared" / "declarations", repo / "shared" / "declarations")
    return repo


# --------------------------------------------------------------------------- #
# pinned contract tests
# --------------------------------------------------------------------------- #

def test_fact_schema_keys_and_members():
    _require_fact_subject()
    text = _read(FACT, FACT_REL)
    _check_fact_schema(text)
    reader = _load_reader()
    fact = reader.load_fact(ROOT, "path-time-positioning")
    assert fact["body"]["fact"] == "path-time-positioning"
    assert fact["path"].endswith("shared/declarations/facts/path-time-positioning.yaml")


def test_registration_line_append_only_and_reader_reads():
    _require_fact_subject()
    text = _read(CONTRACT, CONTRACT_REL)
    lines = _contract_lines(text)
    _check_contract_lines(lines)
    _check_mirror_pair(CONTRACT, CONTRACT_MIRROR, CONTRACT_REL, CONTRACT_MIRROR_REL)
    _check_mirror_pair(FACT, FACT_MIRROR, FACT_REL, FACT_MIRROR_REL)

    reader = _load_reader()
    contract = reader.load_contract(ROOT)
    assert contract.get("path-time-positioning") == FACT_REL, (
        "contract.yaml must register path-time-positioning at the fact path")
    fact = reader.load_fact(ROOT, "path-time-positioning")
    statement = fact["body"]["statement"]
    assert list(statement) == list(STATEMENT_KEYS)
    assert "anchor_kinds" not in statement

    reader_cli = ROOT / ".specify" / "scripts" / "python" / "declaration_reader.py"
    assert reader_cli.is_file(), "missing subject: .specify/scripts/python/declaration_reader.py"
    proc = subprocess.run(
        [sys.executable, str(reader_cli), "--action", "get",
         "--fact", "path-time-positioning", "--repo", str(ROOT)],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    assert proc.returncode == 0, proc.stderr.decode("utf-8", "replace")[:400]
    payload = json.loads(proc.stdout.decode("utf-8"))
    body = payload.get("body", payload)
    assert body["fact"] == "path-time-positioning"
    assert set(body["statement"]) == set(STATEMENT_KEYS)
    assert body["statement"] == statement
    assert body["statement"]["result_categories"] == RESULT_CATEGORIES
    assert len(body["statement"]["result_categories"]) == 9
    assert body["statement"]["canonical_form_tokens"] == CANONICAL_FORM_TOKENS


def test_fact_tamper_and_drift_counterexamples(tmp_path):
    _require_fact_subject()
    original = _read(FACT, FACT_REL)
    _check_fact_schema(original)

    # Guard-level red fixtures over mutated copies of the fact text.
    tampered = _append_member(original, "result_categories", "undeclared-category")
    assert tampered != original
    with pytest.raises(AssertionError):
        _check_fact_schema(tampered)
    removed = original.replace("    - unreadable\n", "", 1)
    if removed == original:
        removed = original.replace("- unreadable\n", "", 1)
    assert removed != original, "fixture could not remove a result_categories member"
    with pytest.raises(AssertionError):
        _check_fact_schema(removed)
    wrong_kind = original.replace("kind: mapping", "kind: sequence", 1)
    assert wrong_kind != original
    with pytest.raises(AssertionError):
        _check_fact_schema(wrong_kind)
    leftover_anchor = _insert_leftover_anchor_kinds(original)
    assert leftover_anchor != original
    with pytest.raises(AssertionError):
        _check_fact_schema(leftover_anchor)
    wrong_scheme = original.replace(
        'scheme_prefix: "file://"', 'scheme_prefix: "http://"', 1)
    assert wrong_scheme != original
    with pytest.raises(AssertionError):
        _check_fact_schema(wrong_scheme)
    _check_fact_schema(original)

    # Contract drift counterexamples (missing last line, extra line, edited prefix).
    lines = _contract_lines(_read(CONTRACT, CONTRACT_REL))
    _check_contract_lines(lines)
    for mutated_lines in (
        lines[:-1],
        lines + ["another-fact: shared/declarations/facts/another-fact.yaml"],
        lines[:1] + ["first-key: changed"] + lines[2:],
    ):
        with pytest.raises(AssertionError):
            _check_contract_lines(mutated_lines)

    # Mirror drift counterexample in tmp_path.
    src = tmp_path / "source.txt"
    mirror = tmp_path / "mirror.txt"
    src.write_bytes(b"same\n")
    mirror.write_bytes(b"same\n")
    _check_mirror_pair(src, mirror, "source.txt", "mirror.txt")
    mirror.write_bytes(b"drifted\n")
    with pytest.raises(AssertionError):
        _check_mirror_pair(src, mirror, "source.txt", "mirror.txt")
    mirror.write_bytes(b"same\n")
    _check_mirror_pair(src, mirror, "source.txt", "mirror.txt")

    # Engine tampered-fact mismatch counterexample via a tmp_path copy.
    eng_repo = _engine_repo_copy(tmp_path)
    eng_engine = eng_repo / "scripts" / "python" / "path-time-positioning.py"
    fact = eng_repo / "shared/declarations/facts/path-time-positioning.yaml"
    assert fact.is_file(), f"missing subject: {FACT_REL}"
    target = tmp_path / "target_repo"
    target.mkdir()
    subprocess.run(["git", "-C", str(target), "init", "-q"], check=True)

    def _parse_with(engine: Path):
        return subprocess.run(
            [sys.executable, str(engine), "--action", "parse",
             "--locator", f"file://src/app.py@{FULL40}",
             "--format", "json"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    ok = _parse_with(eng_engine)
    assert ok.returncode == 0, ok.stderr.decode("utf-8", "replace")[:300]

    fact.write_text(leftover_anchor, encoding="utf-8")
    bad = _parse_with(eng_engine)
    assert bad.returncode == 2, (bad.returncode, bad.stdout, bad.stderr)
    assert bad.stdout == b""
    assert "declaration fact 'path-time-positioning' is unusable:" in bad.stderr.decode("utf-8", "replace")

    fact.write_bytes(b'fact: "unclosed\n')
    corrupt = _parse_with(eng_engine)
    assert corrupt.returncode == 2
    assert corrupt.stdout == b""
    assert "declaration fact 'path-time-positioning' is unusable:" in corrupt.stderr.decode("utf-8", "replace")

    fact.unlink()
    missing = _parse_with(eng_engine)
    assert missing.returncode == 2
    assert missing.stdout == b""
    assert "declaration fact 'path-time-positioning' is unusable:" in missing.stderr.decode("utf-8", "replace")

    fact.write_text(original, encoding="utf-8")
    recovered = _parse_with(eng_engine)
    assert recovered.returncode == 0, recovered.stderr.decode("utf-8", "replace")[:300]


def test_contract_yaml_exact_keys_and_mirror_parity():
    _require_fact_subject()
    text = _read(CONTRACT, CONTRACT_REL)
    lines = _contract_lines(text)
    _check_contract_lines(lines)
    reader = _load_reader()
    contract = reader.load_contract(ROOT)
    assert list(contract)[-1] == "path-time-positioning", (
        f"path-time-positioning must be the last registered key: {list(contract)[-3:]}")
    assert contract["path-time-positioning"] == FACT_REL
    assert contract.get("skill-delegation") == (
        "shared/declarations/facts/skill-delegation.yaml"), (
        "existing skill-delegation registration must stay untouched")

    _check_mirror_pair(CONTRACT, CONTRACT_MIRROR, CONTRACT_REL, CONTRACT_MIRROR_REL)
    _check_mirror_pair(FACT, FACT_MIRROR, FACT_REL, FACT_MIRROR_REL)
    assert FACT_MIRROR.read_bytes() == FACT.read_bytes()
    assert CONTRACT_MIRROR.read_bytes() == CONTRACT.read_bytes()
