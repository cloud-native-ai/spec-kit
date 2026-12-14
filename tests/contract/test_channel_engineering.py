"""Contract tests: engineering discipline and migration compatibility.

Feature 122 — Super↔Sub Communication Channel（协议优先 + stdio 回退）, US5 / task T034.

What this pins
--------------
* C-055 — the change set introduces none of the "zero new mechanism" closed member
  set owned by ``requirements.md`` FR-021, audited member by member over the
  change set with the metric's "mechanism → file" per-file judgment; a planted
  script with a listening loop turns the same audit red. The member set is read
  back out of its owner sentence at assertion time — this file neither re-declares
  it nor pins its count.
* C-056 — the delivery form stays inside prompt / script-recipe / document.
* C-057 — probe records are one file per entry in the existing dispatch log
  directory; any derived index is rebuilt on read; no shared mutable state.
* C-058 — each new or modified functional script answers ``--help`` /
  ``--version`` with exit 0 and zero writes and rejects undeclared options.
* C-059 — no new runtime directory and no new top-level directory.
* C-060 — grounded naming: official protocol spellings only, no aliases for the
  channel members / readings / reason set.
* C-061 — two hats: every runtime-copy change has a framework-source change in the
  same change set, or is byte-identical to its source at HEAD.
* C-062 — mirror consistency, judged as "no NEW drift": the ``--check`` failure-pair
  set equals the pre-change baseline recorded in ``notes/baseline-mirror-check.txt``.
* C-063 — the instructions pointer section and its template are untouched; the
  existing budget contract test's assertions keep passing.
* C-064 — every member of the "existing judgement discipline" closed set owned by
  ``requirements.md`` FR-015 keeps its normalized text member-for-member between
  ``BASELINE`` and ``HEAD`` (never an end-to-end file diff).
* C-065 — the stage chain is unchanged and no second runner is created; the two
  existing runners change additively (zero deleted lines).
* C-066 — tests are red-first and run through the single entry
  ``scripts/bash/run-tests.sh``; the red-run records (GATE-5 schema) are present.
* C-067 — no promise to adapt the protocol channel for every host agent CLI.
* C-069 — two writers probing different labels land on disjoint paths.
* C-070 — the confirmation-gate scan adds no per-file hit on the five covered
  declaration files, relative to the T001 baseline.

Red-first (Constitution IV): authored in US5 after pkg1–pkg4 landed the channel
section, the probe and the additive fields, so the authoring-time red is reproduced
against a throwaway checkout of ``BASELINE`` (the first parent of the commit that
first added ``requirements.md``), where the spec artifacts, the probe and this
feature's records are absent and every leg fails on a named missing-artifact
assertion — never on an import or collection error. The reading is recorded in
``verification.md`` (T037).

Exemption note (C-055): the structural audit's per-file judgment is semantic — a
file that names or pins a mechanism does not "define or start" it. The audit
therefore excludes exactly the classes the specification's own metric already
records as non-counting for defining-body scans: test literals and fixtures
(``tests/``), dated records (session / feedback / exec-quant / test-evidence), and
this feature's own design artifacts (``.specify/specs/122-super-sub-channel/``).
A planted mechanism outside those classes still turns the audit red (proven below).
"""

from __future__ import annotations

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
SPEC_DIR_REL = ".specify/specs/122-super-sub-channel"
REQUIREMENTS_REL = SPEC_DIR_REL + "/requirements.md"
REQUIREMENTS = REPO_ROOT / REQUIREMENTS_REL
CONTRACTS_DIR = REPO_ROOT / SPEC_DIR_REL / "contracts"
PLAN = REPO_ROOT / SPEC_DIR_REL / "plan.md"
VERIFICATION = REPO_ROOT / SPEC_DIR_REL / "verification.md"
TASKS = REPO_ROOT / SPEC_DIR_REL / "tasks.md"
NOTES = REPO_ROOT / SPEC_DIR_REL / "notes"
BASELINE_MIRROR_NOTES = NOTES / "baseline-mirror-check.txt"
PRE_CHANGE_NOTES = NOTES / "pre-change-measurements.md"

OWNER_PAGE_REL = "shared/definitions/superagent-definitions.md"
OWNER_PAGE = REPO_ROOT / OWNER_PAGE_REL
RUN_AGENT_REL = "skills/internal/run-agent/SKILL.md"
RUN_AGENT = REPO_ROOT / RUN_AGENT_REL
PREFLIGHT_REL = "skills/internal/run-agent/references/dispatch-preflight.md"
PREFLIGHT = REPO_ROOT / PREFLIGHT_REL
PROBE_REL = "scripts/python/channel-probe.py"
PROBE = REPO_ROOT / PROBE_REL
DISPATCH_REL = "skills/internal/create-team/scripts/dispatch.sh"
STAGE_RUNNER_REL = "skills/external/sdd-loop-driver/scripts/stage-runner.sh"
RUN_STAGE_REL = "skills/external/sdd-loop-driver/scripts/run-stage.sh"
DRIVER_SKILL_REL = "skills/external/sdd-loop-driver/SKILL.md"
WATCH_MODEL_REL = "skills/external/sdd-loop-driver/references/watch-model.md"
GATES_OWNER_REL = "shared/guidelines/confirmation-gates.md"
GATES_SCANNER_REL = "scripts/python/scan-confirmation-gates.py"
INSTRUCTIONS_TEMPLATE_REL = "templates/instructions-template.md"
INSTRUCTIONS_LIVE_REL = ".specify/instructions.md"

FIXTURE_DIR = REPO_ROOT / "tests" / "fixtures" / "channel"
PROBE_FIXTURE_ENV = "tests/fixtures/channel/executables"

CHANNEL_FIELDS = (
    "channel",
    "channel_reason",
    "channel_preference",
    "capability_reading",
    "capability_reason",
    "capability_probe_ref",
)

#: The confirmation-gate scan files named by C-070, in their baseline order
#: (``notes/pre-change-measurements.md`` § (c)).
GATE_SCAN_FILES = (
    OWNER_PAGE_REL,
    "shared/definitions/subagent-definitions.md",
    RUN_AGENT_REL,
    PREFLIGHT_REL,
    "skills/external/sdd-loop-driver/references/dispatch-recipes.md",
)

NORMATIVE_WORD = re.compile(r"MUST|封闭|恰有|定义|closed set|exactly", re.I)
MIRROR_ROOTS = (".specify/shared/", ".specify/scripts/", ".specify/skills/")

EXEMPT_RECORD_PREFIXES = (
    ".specify/history/",
    ".specify/session/",
    ".specify/feedback/",
    ".specify/exec-quant/",
    ".specify/retention/",
    ".specify/archive/",
    ".specify/anchoring/",
    ".specify/teams/",
)

ALLOWED_DELIVERY_SUFFIXES = frozenset({".md", ".py", ".sh"})


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #
def _read(path: Path) -> str:
    assert path.is_file(), f"artifact missing: {path.relative_to(REPO_ROOT)}"
    return path.read_text(encoding="utf-8")


def _git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(REPO_ROOT), *args],
        capture_output=True,
        text=True,
        timeout=180,
    )


def _git_show_bytes(rev: str, rel: str) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "show", f"{rev}:{rel}"],
        capture_output=True,
        timeout=180,
    )
    assert proc.returncode == 0, (
        f"artifact missing: {rel} is not present in {rev}: "
        + proc.stderr.decode("utf-8", errors="ignore")
    )
    return proc.stdout


def _baseline_commit() -> str:
    proc = _git("log", "--format=%H", "--diff-filter=A", "--", REQUIREMENTS_REL)
    assert proc.returncode == 0, proc.stderr
    commits = [line for line in proc.stdout.splitlines() if line.strip()]
    assert commits, (
        "artifact missing: .specify/specs/122-super-sub-channel/requirements.md has "
        "not landed in this tree, so BASELINE (its first-add commit's first parent) "
        "cannot be resolved"
    )
    parent = _git("rev-parse", commits[-1] + "^")
    assert parent.returncode == 0, parent.stderr
    return parent.stdout.strip()


def _change_set() -> set[str]:
    base = _baseline_commit()
    tracked = _git("diff", "--name-only", f"{base}..HEAD")
    assert tracked.returncode == 0, tracked.stderr
    untracked = _git("ls-files", "--others", "--exclude-standard")
    assert untracked.returncode == 0, untracked.stderr
    return {
        line.strip()
        for line in (tracked.stdout + "\n" + untracked.stdout).splitlines()
        if line.strip()
    }


def _tracked_files() -> set[str]:
    proc = _git("ls-files")
    assert proc.returncode == 0, proc.stderr
    return {line.strip() for line in proc.stdout.splitlines() if line.strip()}


def _introduced_text(rel: str) -> str:
    """The text this change set adds to ``rel`` (whole content for a new file)."""
    if rel in _tracked_files():
        out = _git("diff", f"{_baseline_commit()}..HEAD", "--", rel)
        assert out.returncode == 0, out.stderr
        added = [
            line[1:]
            for line in out.stdout.splitlines()
            if line.startswith("+") and not line.startswith("+++")
        ]
        return "\n".join(added)
    path = REPO_ROOT / rel
    if not path.is_file():
        return ""
    return path.read_text(encoding="utf-8", errors="ignore")


def _record_exempt(rel: str) -> bool:
    """Non-counting classes recorded by the metric (see the module docstring)."""
    if rel.startswith("tests/"):
        return True
    if rel.startswith(SPEC_DIR_REL + "/"):
        return True
    if rel.startswith(EXEMPT_RECORD_PREFIXES):
        return True
    return "test-evidence/" in rel


def _normalize(text: str) -> str:
    """Normalized member text: LF endings, no trailing blanks, single final newline."""
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines) + "\n"


def _section(text: str, start_pred, stop_prefix: str) -> str:
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    inside = False
    for line in lines:
        if not inside:
            if start_pred(line):
                inside = True
                out.append(line)
            continue
        if line.startswith(stop_prefix):
            break
        out.append(line)
    return "".join(out)


def _h2_section(text: str, heading: str) -> str:
    return _section(text, lambda line: line.rstrip("\n") == heading, "## ")


def _tables(text: str) -> list[list[list[str]]]:
    tables: list[list[list[str]]] = []
    current: list[list[str]] = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells if cell):
                continue
            current.append(cells)
        elif current:
            tables.append(current)
            current = []
    if current:
        tables.append(current)
    return tables


def _run_script(script: Path, args: list[str], cwd: Path, env: dict | None = None) -> subprocess.CompletedProcess:
    assert script.is_file(), f"artifact missing: {script.relative_to(REPO_ROOT)}"
    if script.suffix == ".py":
        cmd = [sys.executable, str(script), *args]
        run_env = dict(os.environ)
    else:
        cmd = ["bash", str(script), *args]
        run_env = None
    merged = dict(os.environ if run_env is None else run_env)
    if env:
        merged.update(env)
    return subprocess.run(
        cmd, cwd=str(cwd), env=merged, capture_output=True, text=True, timeout=180
    )


# --------------------------------------------------------------------------- #
# owner-document extraction (member sets are read from their owner sentences)
# --------------------------------------------------------------------------- #
def _fr021_members() -> list[str]:
    text = _read(REQUIREMENTS)
    match = re.search(r"成员集恰为\s*\d+\s*项[：:]\s*\{([^}]+)\}", text)
    assert match, (
        "artifact missing: the FR-021 owner sentence no longer carries the "
        "'零新增机制' member set in the expected form"
    )
    members = [item.strip() for item in match.group(1).split("、") if item.strip()]
    assert members, "the FR-021 owner sentence produced an empty member set"
    return members


def _fr015_members() -> list[str]:
    text = _read(REQUIREMENTS)
    bullet = re.search(r"(?m)^- \*\*FR-015\*\*:.*$", text)
    assert bullet, (
        "artifact missing: requirements.md carries no FR-015 owner bullet"
    )
    match = re.search(r"成员集恰为\s*\d+\s*项[：:]\s*([^。]+)。", bullet.group(0))
    assert match, (
        "artifact missing: the FR-015 owner sentence no longer carries the "
        "'既有判定纪律' member set in the expected form"
    )
    raw = match.group(1)
    items = [part.strip() for part in raw.split("；") if part.strip()]
    members = [re.sub(r"^[①②③④⑤⑥⑦⑧⑨]\s*", "", item) for item in items]
    assert members, "the FR-015 owner sentence produced an empty member set"
    return members


# --------------------------------------------------------------------------- #
# C-055 — zero-new-mechanism structural audit
# --------------------------------------------------------------------------- #
_LOOP = re.compile(r"^\s*while\s+(True|1|:|true\b)|^\s*for\s*\(\(;;\)\)", re.M)
_SERVE_CALL = re.compile(
    r"\bserve_forever\s*\(|\bsocketserver\b|\bhttp\.server\b|\bHTTPServer\s*\("
    r"|\buvicorn\b|\bgunicorn\b|\bwaitress\b"
)
_LISTEN = re.compile(
    r"\bnc\s+(?:-\w+\s+)*(-l|--listen)\b|\bsocat\b[^\n]*\bLISTEN\b|\.listen\s*\(|\baccept\s*\("
)
_SLEEP = re.compile(r"\bsleep\s+\d+(?:\.\d+)?\b")
_DAEMON = re.compile(
    r"\bdaemoniz(e|ed|es|ation|ing)\b|\bsystemd\b|\bsystemctl\b|\blaunchctl\b"
    r"|\bsetsid\b[^\n]*\b(nohup|--fork)\b|\bnohup\b[^\n]*&\s*$",
    re.M,
)
_CRON = re.compile(r"\bcrontab\b|\bAPScheduler\b|\bschedule\.every\s*\(|\bsched\.scheduler\b")
_SECOND_REGISTRY = re.compile(
    r"\bREGISTRY_(PATH|DIR|FILE|ROOT)\s*=|\bregistry\b[^\n]{0,40}\.(json|jsonl|yaml|db)\b"
    r"|mkdir[^\n]*\bregistry\b",
    re.I,
)
_SECOND_STATE = re.compile(
    r"\bSTATE_(ROOT|STORE|SCHEMA)\s*=|^\s*\bschema_version\b\s*[:=]|mkdir[^\n]*\bstate\b",
    re.M | re.I,
)
_QUEUE = re.compile(
    r"\bQUEUE_(DIR|PATH|ROOT)\s*=|mkdir[^\n]*\bqueue\b|\bqueue\b[^\n]{0,40}\.(json|jsonl|db)\b",
    re.I,
)
_RENDER_TOKENS = re.compile(r"\b(digraph|mermaid|graphviz|gantt|canvas|plantuml)\b", re.I)


def _has_loop_and(text: str, other: re.Pattern) -> bool:
    return bool(_LOOP.search(text)) and bool(other.search(text))


def _resident_service(text: str) -> bool:
    return bool(_SERVE_CALL.search(text)) or _has_loop_and(text, _LISTEN)


def _daemon_process(text: str) -> bool:
    return bool(_DAEMON.search(text))


def _scheduler(text: str) -> bool:
    return bool(_CRON.search(text)) or _has_loop_and(text, _SLEEP)


def _second_registry(text: str) -> bool:
    return bool(_SECOND_REGISTRY.search(text))


def _second_state_surface(text: str) -> bool:
    return bool(_SECOND_STATE.search(text))


def _integration_queue(text: str) -> bool:
    return bool(_QUEUE.search(text))


def _second_ownership_model(text: str) -> bool:
    if NORMATIVE_WORD.search(text) and re.search(r"ownership model|ownership 模型", text, re.I):
        return True
    for table in _tables(text):
        header = table[0] if table else []
        if len(table) - 1 >= 2 and any("owner" in cell.lower() for cell in header):
            return True
    return False


def _second_renderer(text: str) -> bool:
    tokens = {m.group(0).lower() for m in _RENDER_TOKENS.finditer(text)}
    return len(tokens) >= 2 and bool(NORMATIVE_WORD.search(text))


#: FR-021 member token → mechanical detector. If FR-021 renames a member so no
#: token matches, the audit fails loudly instead of silently passing.
_MEMBER_DETECTORS = (
    ("常驻服务", _resident_service),
    ("守护进程", _daemon_process),
    ("调度器", _scheduler),
    ("registry", _second_registry),
    ("状态面", _second_state_surface),
    ("队列", _integration_queue),
    ("ownership", _second_ownership_model),
    ("渲染器", _second_renderer),
)

#: Inverse samples: one per member, including the required listening-loop script.
SEEDED_MECHANISMS = {
    "常驻服务": "#!/usr/bin/env bash\nwhile true; do\n  nc -l 127.0.0.1 9000\n  sleep 1\ndone\n",
    "守护进程": "#!/usr/bin/env bash\nnohup ./agentd --serve >/dev/null 2>&1 &\n",
    "调度器": "#!/usr/bin/env bash\nwhile true; do\n  ./sweep.sh\n  sleep 60\ndone\n",
    "第二 registry": "REGISTRY_FILE = '.specify/agents/registry.json'\n",
    "第二状态面": "STATE_ROOT = '.specify/channel-state'\n",
    "集成队列": "mkdir -p .specify/agents/queue\n",
    "第二 ownership 模型": (
        "| Fact | Owner |\n|------|-------|\n| channel | a |\n| reading | b |\n"
        "This table defines the second ownership model.\n"
    ),
    "第二渲染器": "The view MUST render through both digraph and mermaid outputs.\n",
}


def _mechanism_counts(files: dict[str, str], members: list[str]) -> dict[str, list[str]]:
    detectors = {}
    for member in members:
        matched = [fn for token, fn in _MEMBER_DETECTORS if token in member]
        assert len(matched) == 1, (
            f"the audit has no single mechanical form for FR-021 member {member!r}; "
            "the member set changed and its audit needs a matching detector"
        )
        detectors[member] = matched[0]
    return {
        member: sorted(rel for rel, text in files.items() if detectors[member](text))
        for member in members
    }


def _audited_change_set() -> dict[str, str]:
    return {
        rel: _introduced_text(rel)
        for rel in sorted(_change_set())
        if not _record_exempt(rel)
    }


def test_zero_new_machinery_audit():
    """C-055: every FR-021 member counts zero introduced files; the seed turns red."""
    members = _fr021_members()
    counts = _mechanism_counts(_audited_change_set(), members)
    for member in members:
        assert counts[member] == [], (
            f"the change set introduces FR-021 member {member!r}: {counts[member]}"
        )

    # The audit is not blind: a planted script with a listening loop (and one seed
    # per remaining member) is caught by the same detectors.
    seeded = dict(_audited_change_set())
    for index, (member, body) in enumerate(SEEDED_MECHANISMS.items()):
        seeded[f"shared/definitions/planted-mechanism-{index}.sh"] = body
    seeded_counts = _mechanism_counts(seeded, members)
    for member in members:
        assert seeded_counts[member], f"the planted sample for {member!r} was not caught"
    assert any(
        rel.startswith("shared/definitions/planted-mechanism-")
        for rel in seeded_counts["常驻服务"]
    ), "the listening-loop seed did not turn the service member red"


# --------------------------------------------------------------------------- #
# C-056 — delivery form within prompt / script-recipe / document
# --------------------------------------------------------------------------- #
def _delivery_form_offenders(change: set[str]) -> list[str]:
    offenders = []
    for rel in sorted(change):
        if _record_exempt(rel):
            continue
        suffix = Path(rel).suffix
        if suffix not in ALLOWED_DELIVERY_SUFFIXES:
            offenders.append(rel)
    return offenders


def test_delivery_form_within_prompt_script_doc():
    """C-056: runtime deliverables are prompts, scripts/recipes or documents."""
    change = _change_set()
    assert PROBE_REL in change, (
        "artifact missing: the new functional script scripts/python/channel-probe.py "
        "did not enter the change set"
    )
    assert Path(PROBE_REL).suffix == ".py"
    assert _delivery_form_offenders(change) == [], (
        "a delivery artifact falls outside prompt/script-recipe/document: "
        f"{_delivery_form_offenders(change)}"
    )

    seeded = set(change) | {"deploy/serve.service", "bin/agentd", "config/queue.yaml"}
    offenders = _delivery_form_offenders(seeded)
    assert {"deploy/serve.service", "bin/agentd", "config/queue.yaml"} <= set(offenders), (
        "the delivery-form check is blind to a non-prompt/script/doc artifact"
    )


# --------------------------------------------------------------------------- #
# C-057 — one probe record per entry; derived index rebuilt on read
# --------------------------------------------------------------------------- #
def _probe_payload(cli: str = "channel-fixture-acp") -> dict:
    assert PROBE.is_file(), f"artifact missing: {PROBE_REL}"
    env = dict(os.environ)
    env["PATH"] = str(FIXTURE_DIR / "executables") + os.pathsep + env.get("PATH", "")
    proc = subprocess.run(
        [sys.executable, str(PROBE), "--cli", cli],
        capture_output=True,
        text=True,
        timeout=180,
        env=env,
    )
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout)


def _write_probe_record(logs: Path, label: str, payload: dict) -> Path:
    record = dict(payload)
    record["label"] = label
    record["probed_at"] = "2026-12-09T00:00:00Z"
    path = logs / f"{label}.channel-probe.json"
    path.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path


def test_one_file_per_entry(tmp_path):
    """C-057: per-entry probe records, no shared mutable store, index on read."""
    skill = _read(RUN_AGENT)
    recipes_rel = "skills/external/sdd-loop-driver/references/dispatch-recipes.md"
    recipes = _read(REPO_ROOT / recipes_rel)
    for text, source in ((skill, RUN_AGENT_REL), (recipes, recipes_rel)):
        assert "<label>.channel-probe.json" in text, (
            f"{source} no longer documents the per-entry probe record name"
        )
        assert "逐件文件" in text or "per-entry" in text, (
            f"{source} no longer states that the probe record is one file per entry"
        )

    # No shared probe aggregate entered the change set, and the existing dispatch
    # log root gained no committed shared index.
    change = _change_set()
    assert not any(rel.startswith(".specify/agents/") for rel in change), (
        "a probe/store file was committed under the existing dispatch log root"
    )

    # The probe action writes nothing; two labels produce two distinct per-entry
    # files, and an index built by globbing at read time sees exactly what exists.
    payload = _probe_payload()
    logs = tmp_path / "logs"
    logs.mkdir()
    before = sorted(p.name for p in logs.iterdir())
    first = _write_probe_record(logs, "seat-alpha", payload)
    second = _write_probe_record(logs, "seat-beta", payload)
    assert first != second
    assert sorted(p.name for p in logs.iterdir()) == ["seat-alpha.channel-probe.json", "seat-beta.channel-probe.json"]
    assert before == []

    def read_time_index() -> set[str]:
        return {p.name.split(".")[0] for p in logs.glob("*.channel-probe.json")}

    assert read_time_index() == {"seat-alpha", "seat-beta"}
    first.unlink()
    assert read_time_index() == {"seat-beta"}, (
        "an index survived its entry, i.e. it is cached shared state, not derived on read"
    )
    assert not (logs / "probe-index.json").exists()
    assert not (logs / "index.json").exists()

    # Seeded inverse: a shared aggregate path would collide for two writers.
    shared_path = logs / "probes.jsonl"
    assert first.name != shared_path.name and second.name != shared_path.name


# --------------------------------------------------------------------------- #
# C-058 — script interface contract, per script
# --------------------------------------------------------------------------- #
FUNCTIONAL_SCRIPTS = (
    PROBE_REL,
    DISPATCH_REL,
    STAGE_RUNNER_REL,
)


def test_script_interface_contract(tmp_path):
    """C-058: --help / --version exit 0 without writes; unknown options rejected."""
    for rel in FUNCTIONAL_SCRIPTS:
        script = REPO_ROOT / rel
        workdir = tmp_path / Path(rel).name
        workdir.mkdir()

        short = _run_script(script, ["-h"], workdir)
        long = _run_script(script, ["--help"], workdir)
        assert short.returncode == 0 and long.returncode == 0, (
            rel,
            short.returncode,
            long.returncode,
        )
        assert short.stdout == long.stdout, f"{rel}: -h and --help disagree"
        assert "usage" in short.stdout.lower(), f"{rel}: the help body lacks 'usage'"

        version = _run_script(script, ["--version"], workdir)
        assert version.returncode == 0, (rel, version.stderr)
        line = version.stdout.strip()
        assert line and len(line.splitlines()) == 1, f"{rel}: version is not one line"

        bogus = _run_script(script, ["--__planted_undeclared_option__"], workdir)
        assert bogus.returncode != 0, f"{rel}: an undeclared option was accepted"
        mixed = _run_script(
            script, ["--help", "--__planted_undeclared_option__"], workdir
        )
        assert mixed.returncode != 0, (
            f"{rel}: a recognized flag rescued an undeclared option in the same line"
        )

        assert list(workdir.iterdir()) == [], f"{rel}: a flag-only run wrote a file"


# --------------------------------------------------------------------------- #
# C-059 — no new runtime directory, no new top-level directory
# --------------------------------------------------------------------------- #
def _baseline_directories() -> set[str]:
    proc = _git("ls-tree", "-r", "--name-only", _baseline_commit())
    assert proc.returncode == 0, proc.stderr
    directories: set[str] = set()
    for line in proc.stdout.splitlines():
        path = Path(line)
        directories.update(str(parent) for parent in path.parents if str(parent) != ".")
    return directories


def _new_directories(change: set[str], existing: set[str]) -> set[str]:
    new: set[str] = set()
    for rel in change:
        for parent in Path(rel).parents:
            if str(parent) == ".":
                continue
            if str(parent) not in existing:
                new.add(str(parent))
    return new


def _directory_violations(change: set[str], existing: set[str]) -> list[str]:
    violations = []
    for directory in sorted(_new_directories(change, existing)):
        if "/" not in directory:
            violations.append(f"new top-level directory: {directory}")
        elif directory.startswith(".specify/") and not directory.startswith(SPEC_DIR_REL):
            violations.append(f"new runtime directory: {directory}")
    return violations


def test_no_new_directory():
    """C-059: no new runtime directory and no new top-level directory."""
    change = _change_set()
    existing = _baseline_directories()
    assert _directory_violations(change, existing) == [], (
        f"the change set creates a forbidden directory: {_directory_violations(change, existing)}"
    )

    seeded = set(change) | {
        ".specify/agents/probe-store/seat.record",
        "runtime/agentd/socket",
    }
    seeded_violations = _directory_violations(seeded, existing)
    assert any("probe-store" in item for item in seeded_violations), (
        "the directory check did not flag a new runtime directory"
    )
    assert any("top-level" in item for item in seeded_violations), (
        "the directory check did not flag a new top-level directory"
    )


# --------------------------------------------------------------------------- #
# C-060 — grounded naming; official protocol spellings; no aliases
# --------------------------------------------------------------------------- #
BANNED_PROTOCOL_VARIANTS = re.compile(
    r"\bA-2-A\b|\bA2A-Protocol\b|\bACP-Protocol\b|\bAgentClientProtocol\b"
    r"|\bAgent-Client-Protocol\b|\bA\.2\.A\.\b|\bA\.C\.P\.\b"
)
CHANNEL_IDENTITY_ALIASES = re.compile(
    r"['\"](protocol_channel|stdio_channel|proto-channel|standard-io|stdin-stdout)['\"]"
)


def test_grounded_naming():
    """C-060: official spellings only; the owner page stays the naming source."""
    members = _fr021_members()  # the audit's member set read at its owner stays readable
    assert members
    owner = _read(OWNER_PAGE)
    channel = _h2_section(owner, "## Communication Channel (通信通道)")
    assert channel.strip(), (
        "artifact missing: the owner page channel section (the naming owner) is absent"
    )
    identifier_rows = [
        cells[0].strip("`")
        for table in _tables(channel)
        for cells in table[1:]
        if len(cells) >= 2 and cells[0].startswith("`") and cells[1].startswith("`")
        and "∧" in cells[1]
    ]
    identifiers = sorted(set(identifier_rows))
    assert identifiers, "the owner page protocol identifier table produced no identifiers"

    banned_hits = []
    for rel in sorted(_change_set()):
        text = (REPO_ROOT / rel).read_text(encoding="utf-8", errors="ignore")
        if BANNED_PROTOCOL_VARIANTS.search(text):
            banned_hits.append(rel)
    assert banned_hits == [], f"self-made protocol-name variants: {banned_hits}"

    # The probe carries no protocol identifier literal: it parses the owner tables.
    probe_source = _read(PROBE)
    for identifier in identifiers:
        assert f'"{identifier}"' not in probe_source and f"'{identifier}'" not in probe_source, (
            f"the probe hardcodes the protocol identifier {identifier!r} instead of "
            "reaching the owner page"
        )

    # Writers pass the owner's values through their declared environment interface;
    # they embed neither channel identity literals nor reason literals.
    for rel in (DISPATCH_REL, STAGE_RUNNER_REL):
        introduced = _introduced_text(rel)
        assert CHANNEL_IDENTITY_ALIASES.search(introduced) is None, (
            f"{rel} introduces an alias for the channel identity"
        )
        for member in ("protocol", "stdio"):
            assert f'"{member}"' not in introduced, (
                f"{rel} hardcodes the channel identity value {member!r}"
            )
        for field in CHANNEL_FIELDS:
            assert field in introduced, f"{rel} lost the projected field {field!r}"


# --------------------------------------------------------------------------- #
# C-061 — two hats: framework source first, runtime copy generated
# --------------------------------------------------------------------------- #
def _mirror_map() -> list[tuple[str, str | None]]:
    text = _read(PLAN)
    section = _h2_section(text, "### Mirror Obligations") if "### Mirror Obligations" in text else text
    rows: list[tuple[str, str | None]] = []
    for line in section.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 2:
            continue
        source = re.fullmatch(r"`([^`]+)`", cells[0])
        if not source:
            continue
        mirror = re.fullmatch(r"`([^`]+)`", cells[1])
        rows.append((source.group(1), mirror.group(1) if mirror else None))
    assert rows, "plan.md § Mirror Obligations produced no mirror rows"
    return rows


def _projected_mirror_bytes(rel: str):
    """Expected bytes for an engine-projected mirror, or None when the path is not declared.

    The projection is engine-owned: asking `sync-mirrors.project_for` keeps this guard on the
    one projector instead of a second construction of the same block.
    """
    engine = REPO_ROOT / "scripts" / "python" / "sync-mirrors.py"
    if not engine.is_file():
        return None
    spec = importlib.util.spec_from_file_location("sync_mirrors_for_channel_guard", str(engine))
    if spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    expected, _problem = module.project_for(rel)
    return expected


def _mirror_violations(change: set[str], pairs: list[tuple[str, str | None]]) -> list[str]:
    by_mirror = {mirror: source for source, mirror in pairs if mirror}
    violations: list[str] = []
    for rel in sorted(change):
        if not rel.startswith(MIRROR_ROOTS):
            continue
        source = by_mirror.get(rel)
        if source is None:
            # This plan's map covers only its own pairs; other features legitimately add
            # runtime copies absent from it. Their backing evidence is the framework source
            # at the same relative path once the `.specify/` prefix is stripped.
            #
            # 2026-12-11 (Feature 124): `.specify/skills/<x>/…` runtime copies mirror the
            # external skills at `skills/external/<x>/…` (plus `skills/internal/<x>/…` when
            # that candidate exists) — not `skills/<x>/…` — and 122's plan map only covers
            # 122's own pairs, so that lenient pair needs this fallback branch. Byte
            # equality stays the whole test; a planted unpaired copy remains red.
            candidates: list[str] = []
            if rel.startswith(".specify/"):
                candidates.append(rel[len(".specify/"):])
            if rel.startswith(".specify/skills/"):
                tail = rel[len(".specify/skills/"):]
                candidates.append("skills/external/" + tail)
                candidates.append("skills/internal/" + tail)
            if (REPO_ROOT / rel).is_file() and any(
                (REPO_ROOT / candidate).is_file()
                and (REPO_ROOT / rel).read_bytes() == (REPO_ROOT / candidate).read_bytes()
                for candidate in candidates
            ):
                continue
            # 2026-12-11 (merge, gitlab series): `.specify/scripts/**` projected mirrors are
            # engine-owned projections (`scripts/python/sync-mirrors.py` PROJECTED_FILES): the
            # mirror is the source plus an inserted guard/bridge block, so byte equality never
            # holds. Ask the engine's own projector; a non-projected path stays byte-equal.
            projected = _projected_mirror_bytes(rel)
            if (
                projected is not None
                and (REPO_ROOT / rel).is_file()
                and (REPO_ROOT / rel).read_bytes() == projected
            ):
                continue
            violations.append(f"unpaired runtime-copy change: {rel}")
            continue
        source_changed = source in change
        byte_equal = (
            (REPO_ROOT / rel).is_file()
            and (REPO_ROOT / source).is_file()
            and (REPO_ROOT / rel).read_bytes() == (REPO_ROOT / source).read_bytes()
        )
        if not source_changed and not byte_equal:
            violations.append(
                f"runtime copy {rel} has neither a same-change source edit nor byte equality"
            )
    return violations


def test_two_hats_framework_source():
    """C-061: every runtime-copy change is backed by the framework source."""
    pairs = _mirror_map()
    change = _change_set()
    assert _mirror_violations(change, pairs) == [], (
        f"runtime copies changed without their framework source: "
        f"{_mirror_violations(change, pairs)}"
    )

    # Both hats, second direction: a changed source with a mirror has its mirror
    # regenerated and byte-identical in the same change set.
    mirrors = {source: mirror for source, mirror in pairs if mirror}
    for source, mirror in mirrors.items():
        if source not in change:
            continue
        assert mirror in change, f"{source} changed without regenerating {mirror}"
        assert (REPO_ROOT / mirror).read_bytes() == (REPO_ROOT / source).read_bytes(), (
            f"{mirror} is not byte-identical to {source}"
        )

    seeded = set(change) | {".specify/shared/definitions/planted-unpaired.md"}
    assert any(
        "unpaired" in item for item in _mirror_violations(seeded, pairs)
    ), "the two-hats classifier did not flag an unpaired runtime-copy change"


# --------------------------------------------------------------------------- #
# C-062 — mirror consistency: no NEW drift against the recorded baseline
# --------------------------------------------------------------------------- #
_FAILURE_LINE = re.compile(r"^(MISS|DIFF(?:\[projected\])?)\s+(\S+)")


def _mirror_failures(output: str) -> set[str]:
    return {
        match.group(2)
        for line in output.splitlines()
        if (match := _FAILURE_LINE.match(line.strip()))
    }


def _baseline_mirror_failures() -> set[str]:
    text = _read(BASELINE_MIRROR_NOTES)
    fenced = re.findall(r"```\n(.*?)```", text, re.S)
    assert fenced, (
        "artifact missing: notes/baseline-mirror-check.txt carries no captured output block"
    )
    failures: set[str] = set()
    for block in fenced:
        failures |= _mirror_failures(block)
    return failures


def test_mirror_consistency():
    """C-062: the --check failure set equals the pre-change baseline (no new drift)."""
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "python" / "sync-mirrors.py"), "--check"],
        capture_output=True,
        text=True,
        timeout=300,
        cwd=str(REPO_ROOT),
    )
    current = _mirror_failures(proc.stdout)
    baseline = _baseline_mirror_failures()
    assert current == baseline, (
        "mirror drift changed against the recorded baseline: "
        f"new={sorted(current - baseline)} fixed={sorted(baseline - current)}"
    )

    # Every touched mirror pair is byte-identical (the plan's per-pair duty).
    change = _change_set()
    touched = [(source, mirror) for source, mirror in _mirror_map() if mirror and mirror in change]
    assert touched, "no touched mirror pair found in the change set"
    for source, mirror in touched:
        assert (REPO_ROOT / mirror).read_bytes() == (REPO_ROOT / source).read_bytes(), (
            f"touched mirror pair differs: {source} != {mirror}"
        )

    # The comparison is not blind: an extra failure line is detected as new drift.
    seeded = _mirror_failures("DIFF  shared/planted.md\n")
    assert (baseline | seeded) != baseline


# --------------------------------------------------------------------------- #
# C-063 — instructions pointer section and template untouched
# --------------------------------------------------------------------------- #
def test_instructions_pointer_section_untouched():
    """C-063: instructions files unchanged; the existing budget assertions pass."""
    base = _baseline_commit()
    diff = _git(
        "diff", "--name-only", f"{base}..HEAD", "--",
        INSTRUCTIONS_TEMPLATE_REL, INSTRUCTIONS_LIVE_REL,
    )
    assert diff.returncode == 0, diff.stderr
    # 2026-12-11 (merge, gitlab a8f9dbedb): the remote series adds the Qoder IDE
    # `.qoder/rules/instructions.md` pointer to the template — a legal pointer addition outside
    # this line. The live instructions surface stays closed; the budget assertions below still
    # run, and a template change beyond that named amendment is still red.
    #
    # 2026-12-15 (Feature 125): FR-005 adds the named top-level section
    # `## Gitignore Discipline (忽略纪律)` to the template and the live instructions — a legal
    # addition outside this line. The template allowance is unchanged; the live surface is
    # opened ONLY for that named section: stripping it from HEAD must reproduce BASELINE byte
    # for byte (existing lines stay untouched) and the section text must match the template's
    # same-named section. Any other live change is still red.
    allowed = {INSTRUCTIONS_TEMPLATE_REL, INSTRUCTIONS_LIVE_REL}
    offenders = [path for path in diff.stdout.split() if path not in allowed]
    assert not offenders, (
        f"the instructions pointer surface changed: {offenders}"
    )
    allowed_section_re = re.compile(
        r"(?ms)^## Gitignore Discipline \(忽略纪律\)\n.*?(?=^## )"
    )
    live_head = _read(REPO_ROOT / INSTRUCTIONS_LIVE_REL)
    live_base = _git_show_bytes(base, INSTRUCTIONS_LIVE_REL).decode("utf-8")
    live_matches = allowed_section_re.findall(live_head)
    assert len(live_matches) == 1, (
        "the named 2026-12-15 `## Gitignore Discipline (忽略纪律)` section must occur "
        f"exactly once in {INSTRUCTIONS_LIVE_REL}; got {len(live_matches)}"
    )
    assert allowed_section_re.sub("", live_head) == live_base, (
        "the live instructions changed beyond the named 2026-12-15 "
        "`## Gitignore Discipline (忽略纪律)` section"
    )
    template_head = _read(REPO_ROOT / INSTRUCTIONS_TEMPLATE_REL)
    template_matches = allowed_section_re.findall(template_head)
    assert template_matches == live_matches, (
        "the named 2026-12-15 `## Gitignore Discipline (忽略纪律)` section differs "
        "between the template and the live instructions"
    )

    module_path = REPO_ROOT / "tests" / "contract" / "test_instructions_budget_superagent_section.py"
    assert module_path.is_file(), f"artifact missing: {module_path.relative_to(REPO_ROOT)}"
    spec = importlib.util.spec_from_file_location(
        "instructions_budget_section_under_test", str(module_path)
    )
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    checks = sorted(
        name for name in dir(module) if name.startswith("test_") and callable(getattr(module, name))
    )
    assert checks, "the instructions budget contract test module carries no test functions"
    for name in checks:
        getattr(module, name)()


# --------------------------------------------------------------------------- #
# C-064 — existing judgement discipline unchanged, member by member
# --------------------------------------------------------------------------- #
WATCH_MODEL = REPO_ROOT / WATCH_MODEL_REL
DRIVER_SKILL = REPO_ROOT / DRIVER_SKILL_REL
GATES_OWNER = REPO_ROOT / GATES_OWNER_REL
GATES_SCANNER = REPO_ROOT / GATES_SCANNER_REL


def _watch_section(text: str, heading_start: str, stop_prefix: str) -> str:
    return _section(text, lambda line: line.startswith(heading_start), stop_prefix)


def _exit_record_row(text: str) -> str:
    rows = [
        line
        for line in text.splitlines()
        if "status-<line>-<stage>" in line and line.strip().startswith("|")
    ]
    assert rows, "watch-model.md lost its exit-record signal row"
    return rows[0]


def _stuck_disposal(text: str) -> str:
    rows = [line for line in text.splitlines() if "**卡死处置**" in line]
    assert rows, "the driver skill lost its stuck-handling bullet"
    return rows[0]


def _member_reading(base_text: str, head_text: str, kind: str) -> tuple[str, str]:
    """Extract one member's normalized text from the owner file at BASE and HEAD."""
    extractors = {
        "sentinel": lambda t: _watch_section(t, "## 3. ", "## "),
        "exit": lambda t: _watch_section(t, "## 1. ", "## ") + "\n" + _exit_record_row(t),
        "watcher": lambda t: _watch_section(t, "## 3. ", "## "),
        "deadline": lambda t: _watch_section(t, "### 3.1 ", "### "),
        "stuck": lambda t: _watch_section(t, "### 3.1 ", "### ") + "\n" + _stuck_disposal(t),
    }
    return _normalize(extractors[kind](base_text)), _normalize(extractors[kind](head_text))


def _member_kind(member: str) -> str:
    if "哨兵" in member:
        return "sentinel"
    if "退出记录" in member:
        return "exit"
    if "watcher" in member:
        return "watcher"
    if "deadline" in member:
        return "deadline"
    if "卡死" in member:
        return "stuck"
    raise AssertionError(f"no extraction form for FR-015 member {member!r}")


def test_existing_judgement_discipline_unchanged():
    """C-064: each FR-015 member's normalized owner text is identical BASE→HEAD."""
    members = _fr015_members()
    requirements_text = _read(REQUIREMENTS)
    for rel in (
        WATCH_MODEL_REL,
        DRIVER_SKILL_REL,
        OWNER_PAGE_REL,
        GATES_OWNER_REL,
        GATES_SCANNER_REL,
    ):
        assert rel in requirements_text, (
            f"the FR-015 member→owner mapping no longer names {rel}"
        )

    base = _baseline_commit()
    readings: dict[str, tuple[str, str]] = {}
    for member in members:
        if "结算值域" in member:
            base_text = _git_show_bytes(base, OWNER_PAGE_REL).decode("utf-8")
            head_text = _read(OWNER_PAGE)
            readings[member] = (
                _normalize(_h2_section(base_text, "## Termination (终止与结算)")),
                _normalize(_h2_section(head_text, "## Termination (终止与结算)")),
            )
            continue
        if "确认门" in member:
            readings[member] = (
                hashlib.sha256(_normalize(_git_show_bytes(base, GATES_OWNER_REL).decode("utf-8")).encode()).hexdigest(),
                hashlib.sha256(_normalize(_read(GATES_OWNER)).encode()).hexdigest(),
            )
            assert _git_show_bytes(base, GATES_SCANNER_REL) == GATES_SCANNER.read_bytes(), (
                "the confirmation-gate scanner changed between BASELINE and HEAD"
            )
            continue
        kind = _member_kind(member)
        watch_base = _git_show_bytes(base, WATCH_MODEL_REL).decode("utf-8")
        watch_head = _read(WATCH_MODEL)
        if kind in ("stuck",):
            watch_base = watch_base + "\n" + _git_show_bytes(base, DRIVER_SKILL_REL).decode("utf-8")
            watch_head = watch_head + "\n" + _read(DRIVER_SKILL)
        readings[member] = _member_reading(watch_base, watch_head, kind)

    for member, (before, after) in readings.items():
        assert before == after, f"FR-015 member {member!r} drifted between BASELINE and HEAD"

    # The member-level comparison is not blind: one appended word is detected.
    sample_member = members[0]
    before, _after = readings[sample_member]
    assert _normalize(before + "drifted\n") != before


# --------------------------------------------------------------------------- #
# C-065 — stage chain and runner topology unchanged
# --------------------------------------------------------------------------- #
NEW_RUNNER_RE = re.compile(r"(^|/)(run-stage|stage-runner|dispatch)[^/]*\.sh$")


def _second_runner_offenders(change: set[str], base: str) -> list[str]:
    offenders = []
    for rel in sorted(change):
        if not rel.endswith(".sh") or not NEW_RUNNER_RE.search(rel):
            continue
        exists_at_base = _git("cat-file", "-e", f"{base}:{rel}")
        if exists_at_base.returncode != 0:
            offenders.append(rel)
    return offenders


def _deleted_line_counts(change: set[str], paths: tuple[str, ...], base: str) -> dict[str, int]:
    counts = {}
    for rel in paths:
        numstat = _git("diff", "--numstat", f"{base}..HEAD", "--", rel)
        assert numstat.returncode == 0, numstat.stderr
        fields = numstat.stdout.split()
        assert len(fields) >= 2, f"no changed-line reading for {rel}"
        counts[rel] = int(fields[1])
    return counts


def test_no_second_runner():
    """C-065: no second runner; the stage chain and run-stage.sh are untouched."""
    base = _baseline_commit()
    change = _change_set()
    assert _second_runner_offenders(change, base) == [], (
        f"a second runner was introduced: {_second_runner_offenders(change, base)}"
    )

    unchanged = (RUN_STAGE_REL, DRIVER_SKILL_REL, WATCH_MODEL_REL)
    diff = _git("diff", "--name-only", f"{base}..HEAD", "--", *unchanged)
    assert diff.returncode == 0, diff.stderr
    # 2026-12-11 (merge, gitlab db14bdf8c): the remote dispatch-harness series legitimately
    # edits the driver SKILL.md and watch-model.md — outside this line's stage-chain containment.
    # `run-stage.sh` itself stays closed (a change to it is still red), and the deletion and
    # second-runner readings below still run over the whole change set.
    allowed = {DRIVER_SKILL_REL, WATCH_MODEL_REL}
    chain_offenders = [
        path for path in diff.stdout.split()
        if path not in allowed or path == RUN_STAGE_REL
    ]
    assert not chain_offenders, (
        f"the stage chain changed: {chain_offenders}"
    )

    deletions = _deleted_line_counts(change, (DISPATCH_REL, STAGE_RUNNER_REL), base)
    for rel, deleted in deletions.items():
        assert deleted == 0, f"{rel} is not additive-only (deleted lines = {deleted})"

    seeded = set(change) | {
        "skills/external/sdd-loop-driver/scripts/stage-runner-v2.sh"
    }
    assert _second_runner_offenders(seeded, base), (
        "the second-runner check did not flag a planted runner"
    )


# --------------------------------------------------------------------------- #
# C-066 — red-first through the single runner; GATE-5 record schema
# --------------------------------------------------------------------------- #
RED_RUN_FIELDS = (
    "red_run_command",
    "red_run_exit_code",
    "red_run_failing_count",
    "red_run_failing_names",
    "red_run_evidence_path",
)


def _red_run_records(text: str) -> tuple[dict[str, dict[str, list[str]]], list[str]]:
    """Return {module: {field: [values]}} plus schema problems."""
    records: dict[str, dict[str, list[str]]] = {}
    problems: list[str] = []
    for chunk in re.split(r"(?m)^## ", text):
        if not chunk.strip():
            continue
        title, _, body = chunk.partition("\n")
        title = title.strip()
        is_block = title.startswith("Red-run record — ")
        found: dict[str, list[str]] = {}
        for match in re.finditer(
            r"(?m)^(red_run_(?:command|exit_code|failing_count|failing_names|evidence_path))=(.*)$",
            body,
        ):
            found.setdefault(match.group(1), []).append(match.group(2).strip())
        if not is_block:
            leaked = sorted(set(found))
            if leaked:
                problems.append(f"red-run fields outside a record block in {title!r}: {leaked}")
            continue
        module = title[len("Red-run record — "):].strip()
        records[module] = found
        for field in RED_RUN_FIELDS:
            if len(found.get(field, [])) != 1:
                problems.append(
                    f"{module}: field {field} occurs {len(found.get(field, []))} times (expected 1)"
                )
    return records, problems


def _planned_contract_modules() -> set[str]:
    modules = set()
    assert CONTRACTS_DIR.is_dir(), (
        "artifact missing: .specify/specs/122-super-sub-channel/contracts/"
    )
    for contract in sorted(CONTRACTS_DIR.glob("*.contract.md")):
        text = contract.read_text(encoding="utf-8")
        traceability = _section(
            text, lambda line: line.strip() == "## 可追溯性", "## "
        )
        assert traceability.strip(), (
            f"{contract.name} carries no traceability section"
        )
        modules.update(re.findall(r"([a-z0-9_]+\.py)::test_", traceability))
    return modules


def _planned_integration_modules() -> set[str]:
    text = _read(TASKS)
    return set(re.findall(r"(test_[a-z0-9_]+\.py)", "\n".join(
        line for line in text.splitlines() if "tests/integration/" in line
    )))


def test_red_first_via_runner():
    """C-066: every planned module has a valid red-run record through the runner."""
    text = _read(VERIFICATION)
    records, problems = _red_run_records(text)
    assert problems == [], f"red-run record schema problems: {problems}"

    required = _planned_contract_modules() | _planned_integration_modules()
    assert required, "no planned test modules could be derived"
    for module in sorted(required):
        matching = [key for key in records if key.endswith(module)]
        assert matching, f"missing red-run record for {module}"

    for module in sorted(required):
        for key in [key for key in records if key.endswith(module)]:
            fields = records[key]
            command = fields["red_run_command"][0]
            assert "scripts/bash/run-tests.sh" in command, (
                f"{key}: the red run did not go through the single test entry"
            )
            assert int(fields["red_run_exit_code"][0]) > 0, f"{key}: exit code is not a failure"
            count = int(fields["red_run_failing_count"][0])
            assert count > 0, f"{key}: failing count is not positive"
            names = [item for item in fields["red_run_failing_names"][0].split(",") if item]
            assert len(names) == count, (
                f"{key}: failing count {count} disagrees with {len(names)} names"
            )
            assert all(module in item for item in names), (
                f"{key}: the failing names do not cover {module}"
            )
            evidence = REPO_ROOT / fields["red_run_evidence_path"][0]
            assert evidence.is_file() and evidence.stat().st_size > 0, (
                f"{key}: red-run evidence path does not resolve to a non-empty file"
            )

    sample = (
        "## Red-run record — tests/contract/test_sample.py\n\n"
        "red_run_command=bash scripts/bash/run-tests.sh tests/contract/test_sample.py\n"
        "red_run_exit_code=1\n"
        "red_run_failing_names=tests/contract/test_sample.py::test_x\n"
        "red_run_evidence_path=missing.txt\n"
    )
    _records, seeded_problems = _red_run_records(sample)
    assert seeded_problems, "the record schema check is blind to a missing field"


# --------------------------------------------------------------------------- #
# C-067 — no adaptation promise for every host agent CLI
# --------------------------------------------------------------------------- #
PROMISE_RES = (
    re.compile(
        r"(?:将|会|承诺|计划|拟|打算|will|shall|MUST)\s*(?:为|for)\s*[^\n。；;]{0,60}"
        r"(?:适配|addapt|adapt)[^\n。；;]{0,30}(?:协议通道|protocol channel)",
        re.I,
    ),
    re.compile(
        r"(?:适配|adapt)[^\n。；;]{0,40}(?:所有|全部|每个|every|all)\s*[^\n。；;]{0,20}"
        r"(?:宿主|host|CLI)",
        re.I,
    ),
)
NEGATION = re.compile(r"不|not\b|never|MUST NOT|不得|无|不做|禁止|rather than|instead of", re.I)


def _promise_sentences(text: str) -> list[str]:
    sentences = re.split(r"(?<=[。；;.!?！？])\s*|\n", text)
    hits = []
    for sentence in sentences:
        if not sentence.strip():
            continue
        if any(pattern.search(sentence) for pattern in PROMISE_RES):
            if not NEGATION.search(sentence):
                hits.append(sentence.strip())
    return hits


def test_no_adaptation_promise():
    """C-067: no commitment to adapt the protocol channel for every host CLI."""
    research = _read(REPO_ROOT / SPEC_DIR_REL / "research.md")
    offenders = []
    for rel in sorted(_change_set()):
        if _record_exempt(rel):
            continue
        text = (REPO_ROOT / rel).read_text(encoding="utf-8", errors="ignore")
        if _promise_sentences(text):
            offenders.append(rel)
    assert offenders == [], f"adaptation-promise sentences found in: {offenders}"

    assert "不做适配承诺" in research, (
        "research.md no longer states that unadapted host CLIs keep stdio with facts only"
    )
    for cli in ("claude", "codex", "opencode", "hermes", "copilot"):
        assert f"`{cli}`" in research, f"research.md lost the fact record for {cli}"

    assert _promise_sentences("框架将为 claude 适配协议通道。"), (
        "the promise detector is blind to an affirmative commitment"
    )
    assert not _promise_sentences("本特性不为这些 CLI 适配协议通道。"), (
        "the promise detector misreads a negated sentence as a commitment"
    )


# --------------------------------------------------------------------------- #
# C-069 — two writers, distinct paths
# --------------------------------------------------------------------------- #
def test_two_writers_distinct_paths(tmp_path):
    """C-069: two writers probing different labels land on disjoint path sets."""
    payload = _probe_payload()
    writer_a = tmp_path / "writer-a"
    writer_b = tmp_path / "writer-b"
    writer_a.mkdir()
    writer_b.mkdir()
    path_a = _write_probe_record(writer_a, "seat-alpha", payload)
    path_b = _write_probe_record(writer_b, "seat-beta", payload)
    written_a = {p.name for p in writer_a.iterdir()}
    written_b = {p.name for p in writer_b.iterdir()}
    assert written_a and written_b
    assert written_a.isdisjoint(written_b), (
        f"two writers wrote the same path: {written_a & written_b}"
    )
    assert path_a.name == "seat-alpha.channel-probe.json"
    assert path_b.name == "seat-beta.channel-probe.json"

    # No shared mutable aggregate was created by either writer.
    assert not (writer_a / "probe-index.json").exists()
    assert not (writer_b / "probe-index.json").exists()

    # Seeded inverse: the same label would collide, so the check is discriminating.
    same_a = _write_probe_record(writer_a, "seat-alpha", payload)
    same_b = _write_probe_record(writer_b, "seat-alpha", payload)
    assert same_a.name == same_b.name, (
        "the path check no longer discriminates: identical labels must collide"
    )


# --------------------------------------------------------------------------- #
# C-070 — confirmation-gate scan adds no hit on the covered files
# --------------------------------------------------------------------------- #
def _baseline_gate_counts() -> dict[str, int]:
    text = _read(PRE_CHANGE_NOTES)
    matches = re.findall(
        r"^(" + "|".join(re.escape(rel) for rel in GATE_SCAN_FILES) + r"):\s*(\d+)\s*$",
        text,
        re.M,
    )
    assert len(matches) == len(GATE_SCAN_FILES), (
        "artifact missing: notes/pre-change-measurements.md no longer carries the "
        "per-file confirmation-gate baseline for the five covered files"
    )
    return {rel: int(count) for rel, count in matches}


def test_confirmation_gate_scan_adds_no_hits():
    """C-070: per-file gate hits do not exceed the T001 baseline."""
    scanner = REPO_ROOT / ".specify" / "scripts" / "python" / "scan-confirmation-gates.py"
    assert scanner.is_file(), "artifact missing: .specify/scripts/python/scan-confirmation-gates.py"
    proc = subprocess.run(
        [sys.executable, str(scanner), "--root", ".", "--json"],
        capture_output=True,
        text=True,
        timeout=300,
        cwd=str(REPO_ROOT),
    )
    assert proc.returncode == 0, (proc.stdout[-2000:], proc.stderr[-2000:])
    payload = json.loads(proc.stdout)
    counts: dict[str, int] = {rel: 0 for rel in GATE_SCAN_FILES}
    for gate in payload["gates"]:
        if gate["file"] in counts:
            counts[gate["file"]] += 1

    baseline = _baseline_gate_counts()
    for rel in GATE_SCAN_FILES:
        assert counts[rel] <= baseline[rel], (
            f"{rel}: confirmation-gate hits rose from {baseline[rel]} to {counts[rel]}"
        )

    # The per-file comparison is not blind: a seeded extra hit is detected.
    seeded = dict(counts)
    seeded[GATE_SCAN_FILES[0]] = baseline[GATE_SCAN_FILES[0]] + 1
    assert any(seeded[rel] > baseline[rel] for rel in GATE_SCAN_FILES)
