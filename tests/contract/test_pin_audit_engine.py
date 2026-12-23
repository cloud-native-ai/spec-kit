"""Contract guard: the read-only deterministic pin audit engine (Feature 132).

Covers `contracts/audit-entry.contract.md` C-10…C-20 and
`contracts/declaration-and-emphasis.contract.md` C-01…C-09: CLI options / help /
version / undeclared options, four-state exit codes with 3 > 1 precedence, JSON
shape / ordering / byte-identical two runs, read-only zero-write and no-network,
declaration grammar / key matrix / heading adjacency, `path#Heading` locator
resolution, emphasis group / second owner / double-inline conflict, budget
delegation (skills / instruction / shared) and the exceptions class, fact
missing / corrupt / mismatch exit 2, and the `source-shadows-runtime` scan
surface + instruction-surface selection.

Every leg drives the engine as a subprocess against a `tmp_path` fixture
workspace. Facts are always loaded from the engine's own repository (C-10), so
fact-corruption legs copy the engine + declaration layer into a `tmp_path`
engine repository; the real repository is never mutated.
"""
from __future__ import annotations

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
ENGINE_REL = "scripts/python/pin-audit.py"
ENGINE = ROOT / ENGINE_REL
READER_REL = "scripts/python/declaration_reader.py"
HELPER_REL = "scripts/python/script_interface_cli.py"
SKILL_SHAPE_REL = "skills/external/improve-skills/scripts/skill-shape.py"
FACTS_REL = "shared/declarations/facts"
DECLARATIONS_REL = "shared/declarations"

TOP_LEVEL_KEYS = (
    "workspace_root", "families", "scanned", "declarations", "findings",
    "budget", "exceptions", "unreadable", "not_observable", "exit_scope",
)
DECLARATION_KEYS = ("path", "line", "site", "kind", "form")
FINDING_KEYS = ("label", "path", "line", "message", "identity")
BUDGET_KEYS = ("path", "kind", "reading")
EXCEPTION_KEYS = ("identity", "reason")
UNREADABLE_KEYS = ("path", "reason")

LABELS = (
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
)
EM_DASH = "\u2014"
ABSENCE_STATEMENT = (
    "absence: the absence of pin declarations is neither compliance nor a defect; "
    "this audit observes the delivery surface only.（声明缺席既非遵从也非缺陷；本审计只观测交付面）"
)

_REQUIRED = ("kind", "form", "site", "theme", "consumer", "reason", "review")


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None, f"unable to load {path}"
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class _Run:
    def __init__(self, proc: subprocess.CompletedProcess) -> None:
        self.proc = proc
        self.rc = proc.returncode
        self.raw = proc.stdout
        self.out = proc.stdout.decode("utf-8", "replace")
        self.err = proc.stderr.decode("utf-8", "replace")


def _run(*args, engine: Path = ENGINE, env: dict | None = None, cwd: Path | None = None) -> _Run:
    engine = Path(engine)
    assert engine.is_file(), f"missing subject: {engine}"
    proc = subprocess.run(
        [sys.executable, str(engine), *[str(a) for a in args]],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd=str(cwd or ROOT),
        env=env,
    )
    return _Run(proc)


def _json_of(run: _Run) -> dict:
    assert run.out.strip(), (
        f"expected a JSON reading on stdout, got empty (rc={run.rc}, stderr={run.err[:400]})")
    try:
        payload = json.loads(run.out)
    except ValueError as exc:
        raise AssertionError(f"stdout is not JSON ({exc}): {run.out[:400]}")
    assert isinstance(payload, dict), f"JSON reading is not an object: {run.out[:200]}"
    return payload


def _no_reading(run: _Run) -> None:
    """Exit 2 MUST NOT emit a reading (C-16)."""
    assert '"workspace_root"' not in run.out, f"exit-2 printed a reading: {run.out[:400]}"
    for marker in ("declarations:", "findings:", "not observable:"):
        assert marker not in run.out, f"exit-2 printed reading section {marker!r}: {run.out[:400]}"


def _labels(payload: dict) -> list[str]:
    return [item["label"] for item in payload["findings"]]


def _findings_where(payload: dict, **attrs) -> list[dict]:
    out = []
    for item in payload["findings"]:
        if all(item.get(key) == value for key, value in attrs.items()):
            out.append(item)
    return out


def _block(site: str, *, kind: str = "pin", form: str = "inline", **extra) -> str:
    fields = {
        "kind": kind,
        "form": form,
        "site": site,
        "theme": extra.pop("theme", "theme text"),
        "consumer": extra.pop("consumer", "consumer"),
        "reason": extra.pop("reason", "reason text"),
        "review": extra.pop("review", "review text"),
    }
    fields.update(extra)
    lines = ["<!-- pin"]
    lines.extend(f"{key}: {value}" for key, value in fields.items())
    lines.append("-->")
    return "\n".join(lines)


def _write(root: Path, rel: str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _declare(root: Path, rel: str, heading: str, *, kind: str = "pin", form: str = "inline",
             extra: dict | None = None, body_after: str = "",
             prelude: str = "# Demo\n\n", site: str | None = None) -> str:
    site = site if site is not None else f"{rel}#{heading}"
    text = prelude + f"## {heading}\n\n" + _block(site, kind=kind, form=form, **(extra or {})) + "\n" + body_after
    _write(root, rel, text)
    return site


def _marker_lines(root: Path, rel: str) -> list[int]:
    text = (root / rel).read_text(encoding="utf-8")
    return [index + 1 for index, line in enumerate(text.splitlines()) if line.strip() == "<!-- pin"]


def _clean_workspace(tmp_path: Path, name: str = "ws") -> Path:
    root = tmp_path / name
    _declare(root, "skills/demo/SKILL.md", "Hard Constraints")
    return root


def _skill_shape_clean_carrier(heading: str) -> str:
    # tiny contract-shaped body: skill-shape.py exits 0 (no blocking finding)
    return ""


def _target(root: Path, rel: str, heading: str) -> str:
    _write(root, rel, f"# Owner\n\n## {heading}\n")
    return f"{rel}#{heading}"


# --------------------------------------------------------------------------- #
# tmp engine repositories (facts always load from the engine's own repo, C-10)
# --------------------------------------------------------------------------- #

def _engine_repo_copy(tmp_path: Path, name: str = "engine_repo", *, owner: str = "real") -> Path:
    """A tmp repository carrying the engine + helper + declaration layer.

    ``owner``: "real" copies the existing skill-shape.py budget owner; "missing"
    leaves the owner absent; "stub" installs a logging stub owner.
    """
    repo = tmp_path / name
    scripts = repo / "scripts" / "python"
    scripts.mkdir(parents=True, exist_ok=True)
    for rel in (ENGINE_REL, READER_REL, HELPER_REL):
        src = ROOT / rel
        assert src.is_file(), f"missing subject: {rel}"
        shutil.copy2(src, scripts / Path(rel).name)
    src_decl = ROOT / DECLARATIONS_REL
    assert (src_decl / "facts" / "pinning-scan-surface.yaml").is_file() or src_decl.is_dir()
    shutil.copytree(src_decl, repo / DECLARATIONS_REL)
    if owner == "real":
        src_owner = ROOT / SKILL_SHAPE_REL
        assert src_owner.is_file(), f"missing subject: {SKILL_SHAPE_REL}"
        dest_owner = repo / SKILL_SHAPE_REL
        dest_owner.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_owner, dest_owner)
    elif owner == "stub":
        dest_owner = repo / SKILL_SHAPE_REL
        dest_owner.parent.mkdir(parents=True, exist_ok=True)
        dest_owner.write_text(
            "import json, os, sys\n"
            "log = os.environ.get('PIN_AUDIT_STUB_LOG')\n"
            "if log:\n"
            "    with open(log, 'a', encoding='utf-8') as fh:\n"
            "        fh.write(json.dumps(sys.argv[1:]) + '\\n')\n"
            "carrier = sys.argv[1] if len(sys.argv) > 1 else ''\n"
            "print(json.dumps({'carrier': carrier, 'argv': sys.argv[1:]}))\n"
            "sys.exit(10 if 'OVER' in carrier else 0)\n",
            encoding="utf-8",
        )
    return repo


def _engine_in(repo: Path) -> Path:
    return repo / ENGINE_REL


def _fact_statement(slug: str, root: Path = ROOT):
    path = Path(root) / FACTS_REL / f"{slug}.yaml"
    assert path.is_file(), f"missing subject: {FACTS_REL}/{slug}.yaml"
    reader = _load_module("declaration_reader_132", ROOT / READER_REL)
    return reader.load_fact(str(root), slug)["body"]["statement"]


def _snapshot(root: Path) -> dict:
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in sorted(root.rglob("*")) if path.is_file()
    }


def _fact_text(root: Path, slug: str) -> Path:
    return Path(root) / FACTS_REL / f"{slug}.yaml"


# --------------------------------------------------------------------------- #
# C-10 / C-11 — CLI, interface, default root
# --------------------------------------------------------------------------- #

def test_c10_c11_help_flags_move_no_bytes_and_emit_no_reading(tmp_path):
    ws = _clean_workspace(tmp_path)
    before = _snapshot(ws)
    for flag in ("-h", "--help"):
        run = _run(flag)
        assert run.rc == 0, f"{flag} must exit 0, got {run.rc}: {run.err[:300]}"
        assert "--workspace-root" in run.out and "--json" in run.out, (
            f"{flag} help does not list the closed option set")
        assert '"workspace_root"' not in run.out and "declarations:" not in run.out, (
            f"{flag} must not execute a scan")
    assert _snapshot(ws) == before


def test_c11_version_is_one_line_from_script_interface_helper():
    helper = _load_module("script_interface_cli_132", ROOT / HELPER_REL)
    expected = helper.version_text("pin-audit.py", ENGINE)
    run = _run("--version")
    assert run.rc == 0, f"--version must exit 0, got {run.rc}: {run.err[:300]}"
    lines = run.out.splitlines()
    assert len(lines) == 1, f"--version must be a single line, got {lines!r}"
    assert lines[0].strip() == expected, (
        f"--version line {lines[0]!r} != script_interface_cli helper line {expected!r}")


@pytest.mark.parametrize("argv", [
    ("--bogus",),
    ("--", "--bogus"),
    ("--help", "--bogus"),
    ("--bogus", "--help"),
    ("--version", "--bogus"),
    ("not-an-option",),
    ("--json=maybe",),
], ids=["bogus-option", "bogus-after-double-dash", "help-then-bogus",
        "bogus-then-help", "version-then-bogus", "positional", "json-with-value"])
def test_c11_undeclared_options_refused_exit_two(tmp_path, argv):
    ws = _clean_workspace(tmp_path)
    run = _run(*argv, "--workspace-root", str(ws))
    assert run.rc == 2, f"{argv!r} must be refused with exit 2, got {run.rc}: {run.out[:200]}"
    _no_reading(run)


def test_c10_explicit_workspace_root_must_be_existing_directory(tmp_path):
    missing = tmp_path / "does-not-exist"
    run = _run("--workspace-root", str(missing))
    assert run.rc == 2, f"missing workspace root must exit 2, got {run.rc}"
    _no_reading(run)

    afile = tmp_path / "afile.md"
    afile.write_text("# File\n", encoding="utf-8")
    run_file = _run("--workspace-root", str(afile))
    assert run_file.rc == 2, "a file as workspace root must exit 2"
    _no_reading(run_file)

    run_missing_value = _run("--workspace-root")
    assert run_missing_value.rc == 2, "--workspace-root without a value must exit 2"
    _no_reading(run_missing_value)


def test_c10_workspace_root_equals_empty_falls_back_to_default(tmp_path):
    repo = _engine_repo_copy(tmp_path, owner="missing")
    run = _run("--workspace-root=", "--json", engine=_engine_in(repo))
    assert run.rc == 0, f"empty --workspace-root= must fall back to the default root: {run.err[:300]}"
    payload = _json_of(run)
    assert payload["workspace_root"] == "."
    assert "shared" in payload["scanned"]


def test_c10_default_root_resolves_specify_mirror_parent(tmp_path):
    host = tmp_path / "host"
    spec_dir = host / ".specify"
    (spec_dir / "scripts" / "python").mkdir(parents=True)
    for rel in (ENGINE_REL, READER_REL, HELPER_REL):
        src = ROOT / rel
        assert src.is_file(), f"missing subject: {rel}"
        shutil.copy2(src, spec_dir / "scripts" / "python" / Path(rel).name)
    shutil.copytree(ROOT / DECLARATIONS_REL, spec_dir / "shared" / "declarations")
    site = ".specify/instructions.md#Target"
    _write(host, ".specify/instructions.md", "## Target\n\n" + _block(site) + "\n")

    run = _run("--json", engine=spec_dir / "scripts" / "python" / "pin-audit.py")
    assert run.rc == 0, f"default root from the .specify mirror shape failed: {run.err[:400]}"
    payload = _json_of(run)
    assert payload["workspace_root"] == "."
    assert ".specify/instructions.md" in payload["scanned"]
    assert payload["declarations"][0]["path"] == ".specify/instructions.md"


def test_c10_facts_load_from_engine_repo_never_from_scanned_workspace(tmp_path):
    ws = tmp_path / "ws"
    # a corrupt declaration fact planted INSIDE the scanned workspace must be ignored
    _write(ws, "shared/declarations/facts/pinning-forms.yaml",
           "fact: pinning-forms\nkind: closed-set\nstatement: [pointer, inline]\n")
    _write(ws, "shared/doc.md", "# Doc\n\nPlain carrier.\n")
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 0, (
        f"engine must load facts from its own repo, not the scanned workspace: {run.err[:400]}")
    payload = _json_of(run)
    assert payload["scanned"] == ["shared"]


# --------------------------------------------------------------------------- #
# C-14 / C-15 / C-16 / C-18 / C-19 — reading shape, determinism, exits, honesty
# --------------------------------------------------------------------------- #

def test_c14_json_top_level_keys_and_item_shapes(tmp_path):
    ws = _clean_workspace(tmp_path)
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 0, f"clean fixture must exit 0: {run.err[:300]}"
    payload = _json_of(run)
    assert set(payload) == set(TOP_LEVEL_KEYS), f"top-level keys differ: {sorted(payload)}"
    assert len(payload) == len(TOP_LEVEL_KEYS)
    assert payload["families"] == ["skills"]
    assert payload["scanned"] == ["skills"]
    assert payload["exit_scope"] == "clean"
    assert len(payload["declarations"]) == 1
    assert set(payload["declarations"][0]) == set(DECLARATION_KEYS)
    assert payload["declarations"][0]["path"] == "skills/demo/SKILL.md"
    assert payload["declarations"][0]["kind"] == "pin"
    assert payload["declarations"][0]["form"] == "inline"
    assert len(payload["budget"]) == 1
    assert set(payload["budget"][0]) == set(BUDGET_KEYS)
    assert payload["budget"][0] == {
        "path": "skills/demo/SKILL.md", "kind": "skills", "reading": "within-budget"}
    assert payload["exceptions"] == []
    assert payload["unreadable"] == []
    expected_unobservable = [str(x) for x in _fact_statement("pinning-scan-surface")["non_observable"]]
    assert payload["not_observable"] == expected_unobservable
    assert len(payload["not_observable"]) == 5


def test_c14_text_sections_absence_statement_and_non_observable_list(tmp_path):
    ws = _clean_workspace(tmp_path)
    run = _run("--workspace-root", str(ws))
    assert run.rc == 0, f"clean fixture must exit 0: {run.err[:300]}"
    text = run.out
    for marker in ("scope:", "declarations:", "findings:", "budget:", "exceptions:",
                   "unreadable:", "not observable:"):
        assert marker in text, f"text form misses section {marker!r}"
    assert ABSENCE_STATEMENT in text, "the fixed absence statement is missing from the text form"
    assert "声明缺席既非遵从也非缺陷；本审计只观测交付面" in text
    assert "declarations: 1" in text and "findings: 0" in text
    for entry in _fact_statement("pinning-scan-surface")["non_observable"]:
        assert str(entry) in text, f"text form misses non-observable entry {entry!r}"


def test_c14_text_and_json_finding_sets_agree_and_no_score_surface(tmp_path):
    ws = tmp_path / "ws"
    _declare(ws, "skills/demo/STALE.md", "Rule", site="skills/demo/STALE.md#Missing Heading")
    _write(ws, "skills/demo/BAD.md",
           "# Demo\n\n## Rule\n\n<!-- pin\nkind: pin\nform: inline\n"
           "site: skills/demo/BAD.md#Rule\ntheme: t\nconsumer: c\nreason: r\n-->\n")
    jrun = _run("--workspace-root", str(ws), "--json")
    trun = _run("--workspace-root", str(ws))
    assert jrun.rc == 1 and trun.rc == 1
    payload = _json_of(jrun)
    assert len(payload["findings"]) == 2
    assert sorted(_labels(payload)) == ["invalid-declaration", "stale-pin"]
    assert payload["exit_scope"] == "findings"
    assert f"findings: {len(payload['findings'])}" in trun.out
    text_lines = trun.out.splitlines()
    for item in payload["findings"]:
        assert set(item) == set(FINDING_KEYS), f"finding keys differ: {sorted(item)}"
        assert isinstance(item["message"], str) and item["message"].strip()
        assert any(item["path"] in line and f":{item['line']}" in line and item["label"] in line
                   for line in text_lines), f"finding {item} not represented in the text form"
    assert not re.search(r"(?m)^\s*(score|ranking|coverage)\s*:", trun.out)
    for banned in ("score", "ranking", "coverage", "followed", "violated"):
        assert banned not in payload, f"reading must not carry a {banned!r} surface"


def test_c15_sorting_repo_relative_paths_and_two_runs_byte_identical(tmp_path):
    ws = tmp_path / "ws"
    _declare(ws, "skills/z/Z.md", "Rule", extra={"theme": "z theme"})
    _declare(ws, "skills/a/A.md", "Rule", extra={"theme": "a theme"})
    _declare(ws, "skills/e/E2.md", "Rule",
             extra={"theme": "e2 theme", "exception": "reviewed exception"},
             body_after="\n## Examples\n\nA worked example of the pinned rule in use.\n")
    _declare(ws, "skills/e/E1.md", "Rule",
             extra={"theme": "e1 theme", "exception": "reviewed exception"},
             body_after="\n## Examples\n\nA worked example of the pinned rule in use.\n")
    _declare(ws, "skills/u/U1.md", "Rule", site="skills/u/U1.md#Missing Heading")
    _declare(ws, "skills/u/U0.md", "Rule", site="skills/u/U0.md#Missing Heading")
    for rel in ("skills/x/X.md", "skills/w/W.md"):
        path = ws / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"# Broken\n\n\xff\xfe\n")

    j1 = _run("--workspace-root", str(ws), "--json")
    j2 = _run("--workspace-root", str(ws), "--json")
    t1 = _run("--workspace-root", str(ws))
    t2 = _run("--workspace-root", str(ws))
    assert j1.rc == 3 and j2.rc == 3 and t1.rc == 3 and t2.rc == 3
    assert j1.raw == j2.raw, "two --json runs on the same tree must be byte-identical"
    assert t1.raw == t2.raw, "two text runs on the same tree must be byte-identical"

    payload = _json_of(j1)
    assert payload["exit_scope"] == "unreadable-carrier"
    decl_keys = [(d["path"], d["line"]) for d in payload["declarations"]]
    assert decl_keys == sorted(decl_keys)
    assert [d["path"] for d in payload["declarations"]] == [
        "skills/a/A.md", "skills/e/E1.md", "skills/e/E2.md", "skills/z/Z.md"]
    finding_keys = [(f["path"], f["line"], f["label"]) for f in payload["findings"]]
    assert finding_keys == sorted(finding_keys)
    assert [f["path"] for f in payload["findings"][:2]] == ["skills/u/U0.md", "skills/u/U1.md"]
    assert [f["label"] for f in payload["findings"][:2]] == ["stale-pin", "stale-pin"]
    assert [f["label"] for f in payload["findings"][2:]] == ["unreadable-carrier", "unreadable-carrier"]
    assert [b["path"] for b in payload["budget"]] == sorted(b["path"] for b in payload["budget"])
    assert [b["reading"] for b in payload["budget"]] == [
        "within-budget", "over-budget", "over-budget", "within-budget"]
    assert payload["exceptions"] == [
        {"identity": "skills/e/E1.md#Rule", "reason": "reviewed exception"},
        {"identity": "skills/e/E2.md#Rule", "reason": "reviewed exception"},
    ]
    assert [u["path"] for u in payload["unreadable"]] == ["skills/w/W.md", "skills/x/X.md"]
    for item in payload["unreadable"]:
        assert set(item) == set(UNREADABLE_KEYS)
        assert item["reason"].strip()

    absolute = str(ws.resolve())
    for output in (j1.out, t1.out):
        assert absolute not in output, "reading leaks an absolute path"
        assert not re.search(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}", output), "reading leaks a timestamp"
    for candidate in (
        [payload["workspace_root"]]
        + payload["scanned"]
        + [d["path"] for d in payload["declarations"]]
        + [f["path"] for f in payload["findings"]]
        + [b["path"] for b in payload["budget"]]
        + [u["path"] for u in payload["unreadable"]]
    ):
        assert isinstance(candidate, str) and not candidate.startswith("/"), (
            f"path is not repo-relative: {candidate!r}")


def test_c16_exit_codes_closed_four_states(tmp_path):
    clean = _clean_workspace(tmp_path, "clean")
    r0 = _run("--workspace-root", str(clean), "--json")
    assert r0.rc == 0 and _json_of(r0)["exit_scope"] == "clean"

    bad = tmp_path / "bad"
    _declare(bad, "skills/demo/BAD.md", "Rule", site="skills/demo/BAD.md#Missing Heading")
    r1 = _run("--workspace-root", str(bad), "--json")
    assert r1.rc == 1 and _json_of(r1)["exit_scope"] == "findings"

    r2 = _run("--workspace-root", str(clean), "--bogus")
    assert r2.rc == 2
    _no_reading(r2)

    unr = tmp_path / "unreadable"
    (unr / "skills/broken").mkdir(parents=True)
    (unr / "skills/broken/SKILL.md").write_bytes(b"# Broken\n\n\xff\xfe\n")
    r3 = _run("--workspace-root", str(unr), "--json")
    assert r3.rc == 3
    assert _json_of(r3)["exit_scope"] == "unreadable-carrier"


def test_c16_exit_three_takes_precedence_over_exit_one(tmp_path):
    ws = tmp_path / "ws"
    _declare(ws, "skills/demo/STALE.md", "Rule", site="skills/demo/STALE.md#Missing Heading")
    (ws / "skills/broken").mkdir(parents=True)
    (ws / "skills/broken/SKILL.md").write_bytes(b"# Broken\n\n\xff\xfe\n")
    jrun = _run("--workspace-root", str(ws), "--json")
    assert jrun.rc == 3, "a finding must never mask the unreadable-carrier state"
    payload = _json_of(jrun)
    assert payload["exit_scope"] == "unreadable-carrier"
    assert {"stale-pin", "unreadable-carrier"} <= set(_labels(payload))
    trun = _run("--workspace-root", str(ws))
    assert trun.rc == 3
    assert "findings: 0" not in trun.out


def test_c16_exit_two_emits_no_reading_for_input_errors(tmp_path):
    ws = _clean_workspace(tmp_path)
    afile = tmp_path / "afile.md"
    afile.write_text("# File\n", encoding="utf-8")
    for args in (
        ("--workspace-root", str(tmp_path / "missing-root")),
        ("--workspace-root", str(afile)),
        ("--workspace-root",),
    ):
        run = _run(*args)
        assert run.rc == 2, f"{args!r} must exit 2, got {run.rc}"
        _no_reading(run)
    assert _json_of(_run("--workspace-root", str(ws), "--json"))["exit_scope"] == "clean"


def test_c19_empty_unpinned_workspace_zero_declarations_exit_zero(tmp_path):
    ws = tmp_path / "empty"
    _write(ws, "skills/empty/README.md", "# Empty\n\nNothing pinned here.\n")
    trun = _run("--workspace-root", str(ws))
    assert trun.rc == 0, f"an unpinned tree must exit 0: {trun.err[:300]}"
    assert "declarations: 0" in trun.out and "findings: 0" in trun.out
    assert ABSENCE_STATEMENT in trun.out
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["declarations"] == [] and payload["findings"] == []
    assert payload["budget"] == [] and payload["exceptions"] == []
    assert payload["exit_scope"] == "clean"


# --------------------------------------------------------------------------- #
# C-17 — read-only zero-write, offline, sole subprocess is budget delegation
# --------------------------------------------------------------------------- #

def test_c17_zero_disk_write_no_bytecode_and_tree_unchanged(tmp_path):
    repo = _engine_repo_copy(tmp_path, name="engine_repo", owner="real")
    ws = _clean_workspace(tmp_path)
    before_repo = _snapshot(repo)
    before_ws = _snapshot(ws)
    run = _run("--workspace-root", str(ws), "--json", engine=_engine_in(repo))
    assert run.rc == 0, f"clean run failed: {run.err[:400]}"
    assert _snapshot(repo) == before_repo, "the audit wrote into its own repository tree"
    assert _snapshot(ws) == before_ws, "the audit wrote into the scanned workspace"
    assert not any(p.name == "__pycache__" for p in repo.rglob("*")), (
        "a bytecode cache was written beside the engine")


def test_c17_zero_network_socket_guard_active(tmp_path):
    repo = _engine_repo_copy(tmp_path, name="engine_repo", owner="missing")
    ws = _clean_workspace(tmp_path)
    guard = tmp_path / "guard"
    guard.mkdir()
    (guard / "sitecustomize.py").write_text(
        "import os, socket\n"
        "def _blocked(*args, **kwargs):\n"
        "    raise AssertionError('the audit engine attempted a network connection')\n"
        "socket.socket = _blocked\n"
        "socket.create_connection = _blocked\n"
        "socket.socketpair = _blocked\n"
        "log = os.environ.get('PIN_AUDIT_NET_GUARD_LOG')\n"
        "if log:\n"
        "    with open(log, 'a', encoding='utf-8') as fh:\n"
        "        fh.write('active\\n')\n",
        encoding="utf-8",
    )
    log = tmp_path / "net-guard.log"
    env = dict(os.environ)
    prior = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = str(guard) + ((os.pathsep + prior) if prior else "")
    env["PIN_AUDIT_NET_GUARD_LOG"] = str(log)
    run = _run("--workspace-root", str(ws), "--json", engine=_engine_in(repo), env=env)
    assert log.is_file() and "active" in log.read_text(encoding="utf-8"), (
        "the socket guard did not load into the engine process")
    assert run.rc == 0, f"the socket guard broke the audit run: {run.err[:400]}"


def test_c17_sole_subprocess_is_one_delegation_per_inline_skills_carrier(tmp_path):
    repo = _engine_repo_copy(tmp_path, name="engine_repo", owner="stub")
    ws = tmp_path / "ws"
    _declare(ws, "skills/a/A.md", "Rule", extra={"theme": "theme a"})
    _declare(ws, "skills/b/B.md", "Rule", extra={"theme": "theme b"})
    owner = _target(ws, "skills/owner/O.md", "Owner Target")
    _declare(ws, "skills/c/C.md", "Rule", form="pointer", extra={"owner": owner})
    log = tmp_path / "stub-calls.log"
    env = dict(os.environ)
    env["PIN_AUDIT_STUB_LOG"] = str(log)
    run = _run("--workspace-root", str(ws), "--json", engine=_engine_in(repo), env=env)
    assert run.rc == 0, f"clean run failed: {run.err[:400]}"
    calls = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(calls) == 2, f"expected one delegation per inline-pinned skills carrier, got {calls}"
    assert sorted(Path(call[0]).name for call in calls) == ["A.md", "B.md"]
    assert all(call[1:] == ["--json"] for call in calls)
    payload = _json_of(run)
    assert [b["path"] for b in payload["budget"]] == ["skills/a/A.md", "skills/b/B.md"]
    assert [b["reading"] for b in payload["budget"]] == ["within-budget", "within-budget"]


# --------------------------------------------------------------------------- #
# C-12 — scan surface is declared, never implied
# --------------------------------------------------------------------------- #

def test_c12_source_shadows_runtime(tmp_path):
    ws = tmp_path / "ws"
    _declare(ws, ".specify/skills/rt/RT.md", "Rule", site=".specify/skills/rt/RT.md#Rule")
    _write(ws, "skills/src/SRC.md", "# Src\n\nNo declaration here.\n")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["families"] == ["skills"]
    assert payload["scanned"] == ["skills"]
    assert payload["declarations"] == [], "the runtime family must be shadowed by the source family"


def test_c12_runtime_root_used_when_source_absent(tmp_path):
    ws = tmp_path / "ws"
    _declare(ws, ".specify/skills/rt/RT.md", "Rule", site=".specify/skills/rt/RT.md#Rule")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["families"] == ["skills"]
    assert payload["scanned"] == [".specify/skills"]
    assert [d["path"] for d in payload["declarations"]] == [".specify/skills/rt/RT.md"]


def test_c12_instruction_surface_only_without_any_source_family(tmp_path):
    ws = tmp_path / "ws"
    _write(ws, ".specify/instructions.md",
           "## Target\n\n" + _block(".specify/instructions.md#Target") + "\n")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["scanned"] == [".specify/instructions.md"]
    assert payload["families"] == []
    assert [d["path"] for d in payload["declarations"]] == [".specify/instructions.md"]
    assert payload["budget"] == [{
        "path": ".specify/instructions.md", "kind": "instruction", "reading": "not-evaluable"}]

    _write(ws, "shared/doc.md", "# Doc\n\nPlain carrier.\n")
    payload2 = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload2["families"] == ["shared"]
    assert payload2["scanned"] == ["shared"], (
        "a framework-source family directory disables the instruction surface")


def test_c12_families_follow_fact_declaration_order(tmp_path):
    ws = tmp_path / "ws"
    _write(ws, "shared/doc.md", "# Doc\n\nPlain.\n")
    _write(ws, "templates/doc.md", "# Doc\n\nPlain.\n")
    _write(ws, "skills/doc.md", "# Doc\n\nPlain.\n")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["families"] == ["skills", "templates", "shared"]
    assert payload["scanned"] == ["skills", "templates", "shared"]


# --------------------------------------------------------------------------- #
# C-01 / C-02 — marker grammar, closed key set, field constraints
# --------------------------------------------------------------------------- #

SITE = "skills/demo/ITEM.md#Rule"


def _raw_workspace(tmp_path: Path, block_text: str, *, name: str = "ws",
                   rel: str = "skills/demo/ITEM.md", heading: str = "Rule") -> Path:
    ws = tmp_path / name
    _write(ws, rel, f"# Demo\n\n## {heading}\n\n{block_text}\n")
    return ws


def _single_invalid(tmp_path: Path, block_text: str) -> tuple[dict, dict]:
    ws = _raw_workspace(tmp_path, block_text)
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 1, f"expected findings exit 1, got {run.rc}: {run.err[:300]}"
    payload = _json_of(run)
    invalids = _findings_where(payload, label="invalid-declaration")
    assert len(invalids) == 1, f"expected exactly one invalid-declaration, got {payload['findings']}"
    return payload, invalids[0]


def test_c01_closed_key_set_accepts_all_eleven_keys(tmp_path):
    ws = tmp_path / "ws"
    _write(ws, "skills/a/A.md",
           "# Demo\n\n## Rule\n\n"
           + _block("skills/a/A.md#Rule", priority="1", exception="approved by review") + "\n\n"
           + _block("skills/a/A.md#Rule", priority="2", theme="second theme") + "\n")
    owner = _target(ws, "skills/owner/O.md", "Owner Target")
    _declare(ws, "skills/b/B.md", "Rule", form="pointer",
             extra={"owner": owner, "theme": "pointer theme"})
    a_site = "skills/c/C.md#Rule"
    b_site = "skills/d/D.md#Rule"
    _write(ws, "skills/c/C.md",
           "# C\n\n## Rule\n\n"
           + _block(a_site, theme="group theme") + "\n\n"
           + _block(a_site, kind="emphasis", theme="group theme",
                    sites=f"{a_site} | {b_site}") + "\n")
    _write(ws, "skills/d/D.md",
           "# D\n\n## Rule\n\n" + _block(b_site, theme="group theme") + "\n")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["findings"] == [], payload["findings"]
    assert len(payload["declarations"]) == 6


def test_c01_unknown_key_is_one_invalid_declaration(tmp_path):
    _, finding = _single_invalid(tmp_path, _block(SITE, **{"bogus-key": "x"}))
    assert "bogus-key" in finding["message"]
    assert finding["path"] == "skills/demo/ITEM.md"
    assert finding["identity"] == SITE


def test_c01_duplicate_key_is_one_invalid_declaration(tmp_path):
    raw = "\n".join([
        "<!-- pin", "kind: pin", "form: inline", f"site: {SITE}",
        "theme: t", "theme: t2", "consumer: c", "reason: r", "review: rv", "-->",
    ])
    _, finding = _single_invalid(tmp_path, raw)
    assert "theme" in finding["message"]


def test_c01_blank_line_inside_block_is_one_invalid_declaration(tmp_path):
    raw = "\n".join([
        "<!-- pin", "kind: pin", "form: inline", f"site: {SITE}",
        "theme: t", "", "consumer: c", "reason: r", "review: rv", "-->",
    ])
    _, finding = _single_invalid(tmp_path, raw)
    assert finding["message"].strip()


def test_c01_empty_value_is_one_invalid_declaration(tmp_path):
    _, finding = _single_invalid(tmp_path, _block(SITE, consumer=""))
    assert "consumer" in finding["message"]


def test_c01_missing_required_key_is_one_invalid_declaration(tmp_path):
    raw = "\n".join([
        "<!-- pin", "kind: pin", "form: inline", f"site: {SITE}",
        "theme: t", "consumer: c", "reason: r", "-->",
    ])
    _, finding = _single_invalid(tmp_path, raw)
    assert "review" in finding["message"]


def test_c01_unclosed_block_is_one_invalid_declaration_and_collapses(tmp_path):
    raw = "\n".join([
        "<!-- pin", "kind: pin", "form: inline", f"site: {SITE}",
        "theme: t", "consumer: c", "reason: r", "review: rv",
    ])
    payload, finding = _single_invalid(tmp_path, raw)
    assert payload["declarations"] == []
    assert "closed" in finding["message"].lower() or "-->" in finding["message"]


def test_c01_multiple_violations_merge_into_one_invalid_declaration(tmp_path):
    raw = "\n".join([
        "<!-- pin", "kind: pin", "form: pointer", f"site: {SITE}",
        "theme: t", "consumer: ", "reason: r", "bogus-key: x", "-->",
    ])
    payload, finding = _single_invalid(tmp_path, raw)
    assert len(payload["findings"]) == 1
    message = finding["message"]
    for needle in ("bogus-key", "consumer", "review", "owner"):
        assert needle in message, f"the violation list misses {needle!r}: {message!r}"


@pytest.mark.parametrize("fence", ["```", "~~~"])
def test_c01_fenced_code_block_is_not_a_declaration(tmp_path, fence):
    ws = tmp_path / "ws"
    _write(ws, "skills/demo/FENCED.md",
           "# Demo\n\n## Rule\n\n" + fence + "markdown\n"
           + _block("skills/demo/FENCED.md#Rule") + "\n" + fence + "\n")
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 0, f"a fenced sample must not be audited: {run.out[:400]}"
    payload = _json_of(run)
    assert payload["declarations"] == [] and payload["findings"] == []


def test_c01_adjacency_rejects_prose_between_heading_and_block(tmp_path):
    ws = tmp_path / "ws"
    _write(ws, "skills/demo/ITEM.md",
           "# Demo\n\n## Rule\n\nA prose line between the heading and the block.\n\n"
           + _block(SITE) + "\n")
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 1
    payload = _json_of(run)
    assert _labels(payload) == ["invalid-declaration"], payload["findings"]


def test_c01_adjacency_rejects_carrier_path_not_equal_to_site_path(tmp_path):
    ws = tmp_path / "ws"
    _write(ws, "skills/demo/TARGET.md", "# Target\n\n## Rule\n\nText.\n")
    _write(ws, "skills/demo/OTHER.md",
           "# Demo\n\n## Rule\n\n" + _block("skills/demo/TARGET.md#Rule") + "\n")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert _labels(payload) == ["invalid-declaration"], payload["findings"]
    assert payload["findings"][0]["path"] == "skills/demo/OTHER.md"


def test_c01_adjacency_allows_blank_lines_and_other_comments(tmp_path):
    ws = tmp_path / "ws"
    _write(ws, "skills/demo/ITEM.md",
           "# Demo\n\n## Rule\n\n\n<!-- unrelated note -->\n\n" + _block(SITE) + "\n")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["findings"] == [], payload["findings"]
    assert len(payload["declarations"]) == 1


@pytest.mark.parametrize("block_text", [
    _block(SITE, kind="bogus"),
    _block(SITE, form="bogus"),
    _block(SITE, form="pointer"),
    _block(SITE, sites=f"{SITE} | skills/demo/OTHER.md#Rule"),
    _block(SITE, kind="emphasis"),
    _block(SITE, kind="emphasis", sites=SITE),
    _block(SITE, kind="emphasis", sites=f"{SITE} | "),
    _block(SITE, priority="high"),
], ids=["kind-domain", "form-domain", "pointer-without-owner", "pin-with-sites",
        "emphasis-without-sites", "emphasis-single-site", "emphasis-empty-item",
        "priority-non-integer"])
def test_c02_field_constraints_reject_invalid_declarations(tmp_path, block_text):
    payload, finding = _single_invalid(tmp_path, block_text)
    assert finding["path"] == "skills/demo/ITEM.md"
    assert payload["declarations"] == []


def test_c02_primary_site_outside_sites_is_emphasis_incomplete_not_invalid(tmp_path):
    ws = tmp_path / "ws"
    a_rel, b_rel, c_rel = ("skills/g/A.md", "skills/g/B.md", "skills/g/C.md")
    b_site, c_site = f"{b_rel}#Rule", f"{c_rel}#Rule"
    _write(ws, a_rel,
           "# A\n\n## Rule\n\n"
           + _block(f"{a_rel}#Rule", kind="emphasis", theme="shared theme",
                    sites=f"{b_site} | {c_site}") + "\n")
    _declare(ws, b_rel, "Rule", extra={"theme": "shared theme"})
    _declare(ws, c_rel, "Rule", extra={"theme": "shared theme"})
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert "invalid-declaration" not in _labels(payload), payload["findings"]
    incomplete = _findings_where(payload, label="emphasis-incomplete")
    assert len(incomplete) == 1, payload["findings"]
    assert incomplete[0]["path"] == a_rel
    assert incomplete[0]["identity"] == f"{a_rel}#Rule"


# --------------------------------------------------------------------------- #
# C-03 — locator grammar and resolution
# --------------------------------------------------------------------------- #

def test_c03_locator_resolves_heading_exactly_once(tmp_path):
    ws = tmp_path / "ws"
    _write(ws, "skills/demo/TARGET.md",
           "# T\n\n### Deep Heading\n\n"
           + _block("skills/demo/TARGET.md#Deep Heading") + "\n")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["findings"] == [], payload["findings"]
    assert [d["site"] for d in payload["declarations"]] == ["skills/demo/TARGET.md#Deep Heading"]


@pytest.mark.parametrize("site", [
    "no-hash-here",
    "#Rule",
    "skills/demo/ITEM.md#",
    "skills/demo/MISSING.md#Rule",
    SITE.replace("#Rule", "#Nope"),
], ids=["no-hash", "empty-path", "empty-heading", "missing-file", "heading-zero"])
def test_c03_unresolvable_site_is_stale_pin(tmp_path, site):
    ws = _raw_workspace(tmp_path, _block(site))
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 1
    payload = _json_of(run)
    assert _labels(payload) == ["stale-pin"], payload["findings"]
    assert payload["findings"][0]["identity"] == site
    assert payload["declarations"] == []


def test_c03_duplicate_heading_is_stale_pin(tmp_path):
    ws = tmp_path / "ws"
    _write(ws, "skills/demo/ITEM.md",
           "# Demo\n\n## Rule\n\n" + _block(SITE) + "\n\n## Rule\n")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert _labels(payload) == ["stale-pin"], payload["findings"]


def test_c03_unresolvable_owner_is_dangling_pointer(tmp_path):
    ws = tmp_path / "ws"
    _declare(ws, "skills/demo/ITEM.md", "Rule", form="pointer",
             extra={"owner": "skills/demo/ITEM.md#Missing Owner"})
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 1
    payload = _json_of(run)
    assert _labels(payload) == ["dangling-pointer"], payload["findings"]
    assert payload["findings"][0]["path"] == "skills/demo/ITEM.md"
    assert payload["findings"][0]["identity"] == "skills/demo/ITEM.md#Rule"


def test_c03_resolvable_owner_pointer_is_clean(tmp_path):
    ws = tmp_path / "ws"
    owner = _target(ws, "skills/owner/O.md", "Owner Target")
    _declare(ws, "skills/demo/ITEM.md", "Rule", form="pointer", extra={"owner": owner})
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["findings"] == [], payload["findings"]
    assert payload["budget"] == [], "pointer declarations carry no budget row"


def test_c03_unreadable_carrier_is_unreadable_carrier_line_one_exit_three(tmp_path):
    ws = tmp_path / "ws"
    path = ws / "skills/broken/SKILL.md"
    path.parent.mkdir(parents=True)
    path.write_bytes(b"# Broken\n\n\xff\xfe\n")
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 3
    payload = _json_of(run)
    assert payload["exit_scope"] == "unreadable-carrier"
    findings = _findings_where(payload, label="unreadable-carrier")
    assert len(findings) == 1, payload["findings"]
    assert findings[0]["path"] == "skills/broken/SKILL.md"
    assert findings[0]["line"] == 1
    assert findings[0]["identity"] == EM_DASH
    assert findings[0]["message"].strip()
    assert [u["path"] for u in payload["unreadable"]] == ["skills/broken/SKILL.md"]
    assert payload["unreadable"][0]["reason"].strip()


def test_c03_unreadable_target_is_deduped_and_skips_the_declaration(tmp_path):
    ws = tmp_path / "ws"
    target = ws / "docs/target.md"
    target.parent.mkdir(parents=True)
    target.write_bytes(b"# Target\n\n\xff\xfe\n")
    site = "docs/target.md#Rule"
    _declare(ws, "skills/demo/THIN.md", "Rule", site=site)
    _declare(ws, "skills/demo/THIN2.md", "Rule", site=site)
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 3
    payload = _json_of(run)
    assert payload["declarations"] == [], "a declaration with an unreadable target is skipped"
    findings = _findings_where(payload, label="unreadable-carrier")
    assert len(findings) == 1, f"unreadable paths must be deduped: {payload['findings']}"
    assert findings[0]["path"] == "docs/target.md"
    assert findings[0]["line"] == 1
    assert findings[0]["identity"] == EM_DASH
    assert [u["path"] for u in payload["unreadable"]] == ["docs/target.md"]


# --------------------------------------------------------------------------- #
# C-05 / C-06 / C-07 / C-08 — theme identity, emphasis, second owner, double inline
# --------------------------------------------------------------------------- #

def _valid_group(tmp_path: Path, *, name: str = "ws", theme: str = "shared theme",
                 owner: str | None = None, pin_theme_b: str | None = None,
                 emphasis_sites: str | None = None):
    ws = tmp_path / name
    a_rel, b_rel = "skills/group/A.md", "skills/group/B.md"
    a_site, b_site = f"{a_rel}#Rule", f"{b_rel}#Rule"
    sites = emphasis_sites if emphasis_sites is not None else f"{a_site} | {b_site}"
    common = {"owner": owner} if owner else {}
    _write(ws, a_rel,
           "# A\n\n## Rule\n\n"
           + _block(a_site, theme=theme, **common) + "\n\n"
           + _block(a_site, kind="emphasis", theme=theme, sites=sites, **common) + "\n")
    _write(ws, b_rel,
           "# B\n\n## Rule\n\n"
           + _block(b_site, theme=pin_theme_b if pin_theme_b is not None else theme, **common) + "\n")
    return ws, a_rel, b_rel, a_site, b_site


def test_c06_complete_emphasis_group_is_clean(tmp_path):
    ws, _, _, _, _ = _valid_group(tmp_path)
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 0, f"a complete emphasis group must be clean: {run.out[:400]}"
    payload = _json_of(run)
    assert payload["findings"] == [], payload["findings"]
    assert len(payload["declarations"]) == 3


def test_c06_single_site_group_needs_no_emphasis(tmp_path):
    ws = tmp_path / "ws"
    _declare(ws, "skills/demo/SKILL.md", "Rule")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["findings"] == [], payload["findings"]
    assert len(payload["declarations"]) == 1


def test_c06_second_emphasis_is_emphasis_incomplete(tmp_path):
    ws = tmp_path / "ws"
    a_site, b_site = "skills/group/A.md#Rule", "skills/group/B.md#Rule"
    _write(ws, "skills/group/A.md",
           "# A\n\n## Rule\n\n" + _block(a_site, theme="shared theme") + "\n\n"
           + _block(a_site, kind="emphasis", theme="shared theme",
                    sites=f"{a_site} | {b_site}") + "\n")
    _write(ws, "skills/group/B.md",
           "# B\n\n## Rule\n\n" + _block(b_site, theme="shared theme") + "\n\n"
           + _block(b_site, kind="emphasis", theme="shared theme",
                    sites=f"{a_site} | {b_site}") + "\n")
    b_lines = _marker_lines(ws, "skills/group/B.md")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert _labels(payload) == ["emphasis-incomplete"], payload["findings"]
    finding = payload["findings"][0]
    assert finding["path"] == "skills/group/B.md"
    assert finding["line"] == b_lines[1]


def test_c06_listed_site_without_pin_is_incomplete_anchored_on_emphasis(tmp_path):
    ws = tmp_path / "ws"
    a_rel, b_rel = "skills/group/A.md", "skills/group/B.md"
    a_site, b_site = f"{a_rel}#Rule", f"{b_rel}#Rule"
    _write(ws, a_rel,
           "# A\n\n## Rule\n\n" + _block(a_site, theme="shared theme") + "\n\n"
           + _block(a_site, kind="emphasis", theme="shared theme",
                    sites=f"{a_site} | {b_site}") + "\n")
    a_lines = _marker_lines(ws, a_rel)
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    incomplete = _findings_where(payload, label="emphasis-incomplete")
    assert len(incomplete) == 1, payload["findings"]
    assert incomplete[0]["path"] == a_rel
    assert incomplete[0]["line"] == a_lines[1], "anchored on the emphasis declaration"
    assert incomplete[0]["identity"] == a_site


def test_c06_listed_site_theme_mismatch_is_emphasis_drift(tmp_path):
    ws = tmp_path / "ws"
    owner = _target(ws, "skills/owner/O.md", "Owner Target")
    ws, a_rel, b_rel, a_site, b_site = _valid_group(
        tmp_path, owner=owner, pin_theme_b="drifted theme")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    drift = _findings_where(payload, label="emphasis-drift")
    assert len(drift) == 1, payload["findings"]
    assert drift[0]["path"] == b_rel
    assert drift[0]["identity"] == b_site


def test_c06_unlisted_member_is_undeclared_duplicate(tmp_path):
    ws = tmp_path / "ws"
    a_site, b_site, c_site = (
        "skills/group/A.md#Rule", "skills/group/B.md#Rule", "skills/group/C.md#Rule")
    _write(ws, "skills/group/A.md",
           "# A\n\n## Rule\n\n" + _block(a_site, theme="shared theme") + "\n\n"
           + _block(a_site, kind="emphasis", theme="shared theme",
                    sites=f"{a_site} | {b_site}") + "\n")
    _write(ws, "skills/group/B.md",
           "# B\n\n## Rule\n\n" + _block(b_site, theme="shared theme") + "\n")
    _write(ws, "skills/group/C.md",
           "# C\n\n## Rule\n\n" + _block(c_site, theme="shared theme") + "\n")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    dup = _findings_where(payload, label="undeclared-duplicate")
    assert len(dup) == 1, payload["findings"]
    assert dup[0]["path"] == "skills/group/C.md"
    assert dup[0]["identity"] == c_site


def test_c06_group_without_emphasis_two_sites_each_undeclared_duplicate(tmp_path):
    ws = tmp_path / "ws"
    _declare(ws, "skills/group/A.md", "Rule", extra={"theme": "shared theme"})
    _declare(ws, "skills/group/B.md", "Rule", extra={"theme": "shared theme"})
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    dup = _findings_where(payload, label="undeclared-duplicate")
    assert len(dup) == 2, payload["findings"]
    assert sorted(item["path"] for item in dup) == [
        "skills/group/A.md", "skills/group/B.md"]


def test_c07_second_owner_is_one_finding_anchored_at_first_member(tmp_path):
    ws = tmp_path / "ws"
    o1 = _target(ws, "skills/owner/O1.md", "Owner One")
    o2 = _target(ws, "skills/owner/O2.md", "Owner Two")
    a_rel, b_rel = "skills/group/A.md", "skills/group/B.md"
    _declare(ws, a_rel, "Rule", form="pointer",
             extra={"owner": o1, "theme": "same pinned text"})
    _declare(ws, b_rel, "Rule", form="pointer",
             extra={"owner": o2, "theme": "same pinned text"})
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 1
    payload = _json_of(run)
    assert _labels(payload) == ["second-owner"], payload["findings"]
    finding = payload["findings"][0]
    assert finding["path"] == a_rel
    assert finding["identity"] == f"{a_rel}#Rule"
    assert payload["budget"] == []


def test_c07_same_authority_repeat_goes_through_emphasis_not_second_owner(tmp_path):
    ws = tmp_path / "ws"
    owner = _target(ws, "skills/owner/O.md", "Owner Target")
    ws, _, _, _, _ = _valid_group(tmp_path, owner=owner)
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["findings"] == [], payload["findings"]
    assert "second-owner" not in _labels(payload)


def test_c08_double_inline_conflict_one_finding_anchored_at_first_inline(tmp_path):
    ws = tmp_path / "ws"
    rel, site = "skills/demo/ITEM.md", "skills/demo/ITEM.md#Rule"
    _write(ws, rel,
           "# Demo\n\n## Rule\n\n" + _block(site, theme="first theme") + "\n\n"
           + _block(site, theme="second theme") + "\n")
    lines = _marker_lines(ws, rel)
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert _labels(payload) == ["double-inline-conflict"], payload["findings"]
    finding = payload["findings"][0]
    assert finding["line"] == lines[0]
    assert finding["identity"] == site
    assert len(payload["declarations"]) == 2
    assert len(payload["budget"]) == 1, "one budget row per carrier, not per declaration"


def test_c08_double_inline_distinct_priorities_is_clean(tmp_path):
    ws = tmp_path / "ws"
    rel, site = "skills/demo/ITEM.md", "skills/demo/ITEM.md#Rule"
    _write(ws, rel,
           "# Demo\n\n## Rule\n\n"
           + _block(site, theme="first theme", priority="1") + "\n\n"
           + _block(site, theme="second theme", priority="2") + "\n")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["findings"] == [], payload["findings"]
    assert len(payload["declarations"]) == 2


# --------------------------------------------------------------------------- #
# C-09 — budget delegation and the exceptions class
# --------------------------------------------------------------------------- #

def _instruction_workspace(tmp_path: Path, name: str, *, cap: str | None = None,
                           heading: str = "## Target", extra: dict | None = None) -> Path:
    ws = tmp_path / name
    site = ".specify/instructions.md#Target"
    text = f"{heading}\n\n" + _block(site, **(extra or {})) + "\n"
    if cap is not None:
        text += f"\n**本节字节上限：{cap}**\n"
    _write(ws, ".specify/instructions.md", text)
    return ws


def test_c09_skills_budget_within_budget(tmp_path):
    ws = _clean_workspace(tmp_path)
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["budget"] == [
        {"path": "skills/demo/SKILL.md", "kind": "skills", "reading": "within-budget"}]
    assert payload["findings"] == []


def test_c09_skills_budget_over_budget_without_exception_emits_budget_exceeded(tmp_path):
    ws = tmp_path / "ws"
    rel = "skills/demo/SKILL.md"
    _declare(ws, rel, "Hard Constraints",
             body_after="\n## Examples\n\nA worked example of the pinned rule in use.\n")
    lines = _marker_lines(ws, rel)
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 1
    payload = _json_of(run)
    assert payload["budget"] == [
        {"path": rel, "kind": "skills", "reading": "over-budget"}]
    assert _labels(payload) == ["budget-exceeded"], payload["findings"]
    assert payload["findings"][0]["line"] == lines[0]
    assert payload["findings"][0]["identity"] == f"{rel}#Hard Constraints"
    assert payload["exceptions"] == []


def test_c09_skills_budget_missing_owner_reads_not_evaluable(tmp_path):
    repo = _engine_repo_copy(tmp_path, owner="missing")
    ws = _clean_workspace(tmp_path)
    run = _run("--workspace-root", str(ws), "--json", engine=_engine_in(repo))
    assert run.rc == 0, f"a missing budget owner must read not-evaluable: {run.err[:400]}"
    payload = _json_of(run)
    assert payload["budget"] == [
        {"path": "skills/demo/SKILL.md", "kind": "skills", "reading": "not-evaluable"}]
    assert payload["findings"] == []


def test_c09_instruction_surface_budget_readings(tmp_path):
    ws = _instruction_workspace(tmp_path, "ins_within", cap="5000 B")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["budget"] == [
        {"path": ".specify/instructions.md", "kind": "instruction", "reading": "within-budget"}]
    assert payload["findings"] == []

    ws = _instruction_workspace(tmp_path, "ins_over", cap="50 B")
    lines = _marker_lines(ws, ".specify/instructions.md")
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 1
    payload = _json_of(run)
    assert payload["budget"] == [
        {"path": ".specify/instructions.md", "kind": "instruction", "reading": "over-budget"}]
    assert _labels(payload) == ["budget-exceeded"], payload["findings"]
    assert payload["findings"][0]["line"] == lines[0]
    assert payload["findings"][0]["identity"] == ".specify/instructions.md#Target"
    assert payload["exceptions"] == []

    ws = _instruction_workspace(tmp_path, "ins_exc", cap="50 B",
                                extra={"exception": "approved exception"})
    run = _run("--workspace-root", str(ws), "--json")
    assert run.rc == 0, f"an excepted over-budget carrier is clean: {run.out[:300]}"
    payload = _json_of(run)
    assert payload["budget"] == [
        {"path": ".specify/instructions.md", "kind": "instruction", "reading": "over-budget"}]
    assert payload["exceptions"] == [
        {"identity": ".specify/instructions.md#Target", "reason": "approved exception"}]
    assert payload["findings"] == []
    assert payload["exit_scope"] == "clean"

    ws = _instruction_workspace(tmp_path, "ins_nocap")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["budget"] == [
        {"path": ".specify/instructions.md", "kind": "instruction", "reading": "not-evaluable"}]
    assert payload["findings"] == []

    ws = _instruction_workspace(tmp_path, "ins_nosection", heading="### Target", cap="5000 B")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["budget"] == [
        {"path": ".specify/instructions.md", "kind": "instruction", "reading": "not-evaluable"}]
    assert payload["findings"] == []


def test_c09_templates_and_shared_carriers_read_not_evaluable(tmp_path):
    ws = tmp_path / "ws"
    _declare(ws, "templates/doc.md", "Rule", extra={"theme": "templates doc theme"})
    _declare(ws, "shared/doc.md", "Rule", extra={"theme": "shared doc theme"})
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert payload["families"] == ["templates", "shared"]
    assert payload["budget"] == [
        {"path": "shared/doc.md", "kind": "shared", "reading": "not-evaluable"},
        {"path": "templates/doc.md", "kind": "templates", "reading": "not-evaluable"},
    ]
    assert payload["findings"] == []


# --------------------------------------------------------------------------- #
# C-04 / C-20 — startup validation of the four facts
# --------------------------------------------------------------------------- #

FACT_SLUGS = ("pinning-declaration-kinds", "pinning-forms",
              "pinning-finding-labels", "pinning-scan-surface")


def _closed_yaml(slug: str, members) -> str:
    lines = [f"fact: {slug}", "kind: closed-set", "statement:"]
    lines += [f"  - {member}" for member in members]
    lines += ["consumers:", "  - scripts/python/pin-audit.py", "former_carriers: []"]
    return "\n".join(lines) + "\n"


def _surface_yaml(*, rule: str = "source-shadows-runtime", families=None,
                  instruction: str = ".specify/instructions.md",
                  exclusions=None, non_observable=None) -> str:
    if families is None:
        families = [
            ("skills", "skills", ".specify/skills"),
            ("templates", "templates", ".specify/templates"),
            ("shared", "shared", ".specify/shared"),
        ]
    if exclusions is None:
        exclusions = [
            "machine-regenerated mirror copies of a scanned source",
            "test carriers and fixtures",
            "dated records under the spec directories",
        ]
    if non_observable is None:
        non_observable = [
            "whether a text should have been pinned",
            "whether a pin improved runtime adherence",
            "the runtime adherence reading itself (owned by the prompt-adherence engine)",
            "whether a pin's reason is valid",
            "whether emphasis improved attention",
        ]
    lines = ["fact: pinning-scan-surface", "kind: mapping", "statement:", f"  rule: {rule}"]
    if families:
        lines.append("  families:")
        for name, source, runtime in families:
            lines.append(f"    - name: {name}")
            lines.append(f"      source: {source}")
            if runtime is not None:
                lines.append(f"      runtime: {runtime}")
    else:
        lines.append("  families: []")
    lines.append(f"  instruction_surface: {instruction}")
    lines.append("  exclusions:")
    lines += [f"    - {item}" for item in exclusions]
    lines.append("  non_observable:")
    lines += [f"    - {item}" for item in non_observable]
    lines += ["consumers:", "  - scripts/python/pin-audit.py", "former_carriers: []"]
    return "\n".join(lines) + "\n"


@pytest.mark.parametrize("slug", FACT_SLUGS)
def test_c04_c20_missing_fact_exits_two_without_reading(tmp_path, slug):
    repo = _engine_repo_copy(tmp_path, name=f"repo-{slug}", owner="missing")
    _fact_text(repo, slug).unlink(missing_ok=True)
    ws = _clean_workspace(tmp_path, name=f"ws-{slug}")
    run = _run("--workspace-root", str(ws), "--json", engine=_engine_in(repo))
    assert run.rc == 2, f"missing fact {slug} must exit 2, got {run.rc}: {run.out[:200]}"
    _no_reading(run)


def test_c04_c20_corrupt_fact_exits_two(tmp_path):
    repo = _engine_repo_copy(tmp_path, owner="missing")
    _fact_text(repo, "pinning-forms").write_text(
        "fact: pinning-forms\nkind: closed-set\nstatement: [pointer, inline]\n",
        encoding="utf-8")
    ws = _clean_workspace(tmp_path, name="ws-corrupt")
    run = _run("--workspace-root", str(ws), "--json", engine=_engine_in(repo))
    assert run.rc == 2, f"a corrupt fact must exit 2, got {run.rc}"
    _no_reading(run)


@pytest.mark.parametrize("slug,members", [
    ("pinning-forms", ["pointer", "inline", "exotic"]),
    ("pinning-declaration-kinds", ["pin"]),
    ("pinning-finding-labels", ["invalid-declaration", "stale-pin"]),
], ids=["forms-extra", "kinds-missing", "labels-reduced"])
def test_c04_c20_mismatched_closed_set_fact_exits_two(tmp_path, slug, members):
    repo = _engine_repo_copy(tmp_path, name=f"repo-mis-{slug}", owner="missing")
    _fact_text(repo, slug).write_text(_closed_yaml(slug, members), encoding="utf-8")
    ws = _clean_workspace(tmp_path, name=f"ws-mis-{slug}")
    run = _run("--workspace-root", str(ws), "--json", engine=_engine_in(repo))
    assert run.rc == 2, (
        f"a fact/condition-table mismatch for {slug} must exit 2, got {run.rc}")
    _no_reading(run)


def test_c20_identical_closed_set_and_surface_rewrites_are_accepted(tmp_path):
    repo = _engine_repo_copy(tmp_path, owner="missing")
    _fact_text(repo, "pinning-forms").write_text(
        _closed_yaml("pinning-forms", ["pointer", "inline"]), encoding="utf-8")
    _fact_text(repo, "pinning-scan-surface").write_text(_surface_yaml(), encoding="utf-8")
    ws = _clean_workspace(tmp_path, name="ws-rewrite")
    run = _run("--workspace-root", str(ws), "--json", engine=_engine_in(repo))
    assert run.rc == 0, f"identical fact rewrites must stay valid: {run.err[:400]}"


@pytest.mark.parametrize("mutator", [
    "rule-wrong",
    "families-empty",
    "family-row-missing-runtime",
    "exclusions-two",
    "non-observable-four",
])
def test_c20_scan_surface_structure_breaks_exit_two(tmp_path, mutator):
    kwargs = {
        "rule-wrong": {"rule": "runtime-only"},
        "families-empty": {"families": []},
        "family-row-missing-runtime": {"families": [("skills", "skills", None)]},
        "exclusions-two": {"exclusions": ["one", "two"]},
        "non-observable-four": {"non_observable": ["a", "b", "c", "d"]},
    }[mutator]
    repo = _engine_repo_copy(tmp_path, name=f"repo-{mutator}", owner="missing")
    _fact_text(repo, "pinning-scan-surface").write_text(_surface_yaml(**kwargs), encoding="utf-8")
    ws = _clean_workspace(tmp_path, name=f"ws-{mutator}")
    run = _run("--workspace-root", str(ws), "--json", engine=_engine_in(repo))
    assert run.rc == 2, f"scan-surface break {mutator!r} must exit 2, got {run.rc}"
    _no_reading(run)


def test_c20_scan_surface_missing_key_exits_two(tmp_path):
    repo = _engine_repo_copy(tmp_path, owner="missing")
    lines = [line for line in _surface_yaml().splitlines()
             if not line.strip().startswith("instruction_surface:")]
    _fact_text(repo, "pinning-scan-surface").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    ws = _clean_workspace(tmp_path, name="ws-missing-key")
    run = _run("--workspace-root", str(ws), "--json", engine=_engine_in(repo))
    assert run.rc == 2, "a scan-surface fact missing a required key must exit 2"
    _no_reading(run)


def test_c04_emitted_labels_belong_to_the_fact_domain(tmp_path):
    fact_members = {str(m) for m in _fact_statement("pinning-finding-labels")}
    assert fact_members == set(LABELS)
    ws = tmp_path / "ws"
    _declare(ws, "skills/demo/STALE.md", "Rule", site="skills/demo/STALE.md#Missing Heading")
    _write(ws, "skills/demo/BAD.md",
           "# Demo\n\n## Rule\n\n<!-- pin\nkind: pin\nform: inline\n"
           "site: skills/demo/BAD.md#Rule\ntheme: t\nconsumer: c\nreason: r\n-->\n")
    payload = _json_of(_run("--workspace-root", str(ws), "--json"))
    assert set(_labels(payload)) <= fact_members
    assert set(_labels(payload)) == {"invalid-declaration", "stale-pin"}

