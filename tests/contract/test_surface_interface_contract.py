"""Red-first contract tests for the owner page, marker carrier and projection (Feature 113).

Clause sources: ``.specify/specs/113-surface-interface-classification/contracts/
surface-classification.contract.md`` (C-101, C-102, C-107, C-108, C-110, C-112),
``surface-interface-checker.contract.md`` (C-210), ``marker-migration.contract.md``
(C-501, C-504, C-507), ``machine-facing-contract.contract.md`` (C-404…C-407) and
``human-facing-response.contract.md`` (C-312 anchors), plus FR-014 template enforcement.

The owner page is ``shared/definitions/surface-interface-definitions.md``; the marker key and
grammar stay owned by ``shared/definitions/script-interface-definitions.md``.
"""
from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER = ROOT / "shared" / "definitions" / "surface-interface-definitions.md"
MARKER_OWNER = ROOT / "shared" / "definitions" / "script-interface-definitions.md"
SKILLS_TEMPLATE = ROOT / "templates" / "skills-template.md"
CREATE_SKILLS = ROOT / "skills" / "external" / "create-skills" / "SKILL.md"
ENGINE = ROOT / "scripts" / "python" / "surface-interface-check.py"

CLOSED_KINDS_LINE = "external"


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _flat(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def _section(text: str, heading: str) -> str:
    """Body of a `## <heading>` or `### <heading>` section, up to the next same-or-higher."""
    lines = text.splitlines()
    wanted = heading.strip()
    start = None
    level = None
    for i, line in enumerate(lines):
        if line.strip() == wanted:
            start = i + 1
            level = len(line) - len(line.lstrip("#"))
            break
    assert start is not None, f"section {wanted!r} not found"
    body = []
    for line in lines[start:]:
        stripped = line.lstrip("#")
        if line.startswith("#") and len(line) - len(stripped) <= level and line.strip():
            break
        body.append(line)
    return "\n".join(body)


def _engine_module():
    spec = importlib.util.spec_from_file_location("_surface_interface_engine", ENGINE)
    assert spec is not None and spec.loader is not None, "engine module is absent"
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _surface_files() -> list:
    files = sorted((ROOT / "templates" / "commands").glob("*.md"))
    files += sorted((ROOT / "skills").glob("*/*/SKILL.md"))
    return files


def _frontmatter(text: str) -> str:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return ""
    body = []
    for line in lines[1:]:
        if line.strip() == "---":
            break
        body.append(line)
    return "\n".join(body)


def test_vocabulary_closed_and_equivalence_once():
    """C-101 / C-504: the closed binary vocabulary and the once-only equivalence."""
    page = _flat(_text(OWNER))
    assert "`external`" in page and "`internal`" in page
    assert "`external`" in page and "`human-facing`" in page
    assert "`internal`" in page and "`machine-facing`" in page
    equivalence = re.findall(
        r"equivalence `external` = `human-facing` and `internal` = `machine-facing`", page)
    assert len(equivalence) == 1, (
        f"the equivalence must be declared exactly once; found {len(equivalence)}"
    )
    assert not re.search(r"\|\s*`unclassified`\s*\|", page), (
        "`unclassified` is a view literal, never a vocabulary member"
    )
    assert not re.search(r"\|\s*`[a-z_-]+`\s*\|\s*`[a-z-]+`\s*\|\s*[^|]*\bthird\b",
                         page.lower()), "no third vocabulary value may be declared"


def test_marker_carrier_split():
    """C-102 / C-524: key+grammar at the marker owner; meaning at the owner page."""
    definitions = _text(MARKER_OWNER)
    assert "`classification`" in definitions and "frontmatter" in definitions, (
        "the marker owner must carry the key and its grammar"
    )
    assert "human-facing" not in definitions and "machine-facing" not in definitions, (
        "the marker owner must not read or restate the facing meaning"
    )
    assert "surface-interface-definitions.md" in definitions, (
        "the marker owner must point at the meaning owner"
    )
    page = _text(OWNER)
    assert "script-interface-definitions.md" in page, (
        "the owner page must point at the key/grammar owner"
    )
    assert not re.search(r"^classification\s*:", page, re.M), (
        "the owner page must not restate the key grammar"
    )


def test_no_second_data_file():
    """C-108 / C-210: no hand-written per-surface table; the inventory is derived."""
    for candidate in (
        "shared/definitions/surface-classification.yaml",
        "shared/declarations/facts/surface-classification.yaml",
        "scripts/python/surface-inventory.json",
        ".specify/state/surface-inventory.json",
    ):
        assert not (ROOT / candidate).exists(), f"a second classification data file exists: {candidate}"
    source = _text(ENGINE).lower()
    assert ".glob(" in source, "the engine must enumerate the tree instead of a written list"
    for stem in ("plan", "tasks", "analyze", "implement", "review", "constitution",
                 "clarify", "requirements", "checklist", "humanize"):
        assert f'"{stem}"' not in source, (
            f"the engine hardcodes the surface stem {stem!r}; the inventory must be derived"
        )


def test_declared_not_inferred():
    """C-110: classification is read from the marker; inference sources are named and banned."""
    page = _flat(_text(OWNER)).lower()
    assert "never inferred" in page or "declared, never inferred" in page
    for banned in ("executor type", "model", "prompt wording", "author", "self-description"):
        assert banned in page, f"the criterion must name the banned inference source {banned!r}"
    source = _text(ENGINE)
    assert "flow_class" not in source, "the checker must not read the flow_class axis"


def test_axes_and_network_boundaries():
    """C-112 / C-410: the axis stays distinct and no network surface is added."""
    page = _flat(_text(OWNER))
    for anchor in ("flow_class", "probe", "tool record"):
        assert anchor in page, f"the boundary section must name {anchor!r}"
    source = _text(ENGINE)
    for module in ("socket", "urllib", "http.client", "requests", "httpx", "ssl",
                   "ftplib", "smtplib"):
        assert f"import {module}" not in source, f"the checker imports a network module: {module}"

    commands = sorted((ROOT / "templates" / "commands").glob("*.md"))
    skills = sorted((ROOT / "skills").glob("*/*/SKILL.md"))
    assert len(commands) == 33, f"command count changed: {len(commands)}"
    assert len(skills) == 60, f"skill count changed: {len(skills)}"

    ledger = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "python" / "flow-class-check.py"),
         "--action", "check", "--repo", str(ROOT), "--format", "text"],
        capture_output=True, text=True)
    assert ledger.returncode == 0, ledger.stderr
    assert "0 finding(s)" in ledger.stdout, ledger.stdout[-400:]


def test_marker_single_meaning():
    """C-501 / C-502 / C-503: the provenance test reads the distribution layer only."""
    definitions = _text(MARKER_OWNER)
    section_15 = _section(definitions, "### 1.5 第三方来源判据(两顶帽子)")
    assert "分发源" in section_15, "§1.5 must keep the distribution-layer test"
    assert "classification: external" not in section_15, (
        "§1.5 must not read the facing marker value as a provenance condition"
    )
    assert "SKILL.md 声明" not in section_15, (
        "§1.5 must not consult a SKILL.md declaration at all"
    )
    exceptions = _section(definitions, "## Declared Exceptions")
    assert "classification" not in exceptions, (
        "the recompute list must drop the marker limb"
    )
    for limb in ("`path` 指向的文件存在", "`skills/external/<skill>/`", "四列齐备"):
        assert limb in exceptions, f"the remaining recompute limb {limb!r} is gone"

    page = _flat(_text(OWNER)).lower()
    assert "carries exactly one meaning" in page, (
        "the owner page must declare the marker's single meaning"
    )


def test_no_second_attribute_or_file():
    """C-507: no provenance field, no second classification attribute."""
    forbidden = re.compile(
        r"^(facing|surface_kind|interface_type|surface_classification|provenance)\s*:",
        re.M)
    for path in _surface_files():
        fm = _frontmatter(_text(path))
        match = forbidden.search(fm)
        assert not match, f"{path.relative_to(ROOT)} adds a second facing attribute: {match.group(0)}"
    new_files = list((ROOT / "shared").rglob("*surface-classification*"))
    assert new_files == [], f"a second surface classification data file exists: {new_files}"


def test_engine_literals_pinned():
    """C-210: the engine's two value literals equal the owner page's declared values."""
    engine = _engine_module()
    values = tuple(getattr(engine, "CLASSIFICATION_VALUES"))
    assert values == ("external", "internal"), (
        f"the engine's closed values drifted: {values}"
    )
    page = _text(OWNER)
    table_rows = re.findall(r"^\|\s*`([a-z]+)`\s*\|\s*`([a-z-]+)`\s*\|", page, re.M)
    assert dict(table_rows) == {"external": "human-facing", "internal": "machine-facing"}, (
        f"the owner page's vocabulary table drifted: {table_rows}"
    )
    assert set(dict(table_rows)) == set(values), (
        "the engine literals and the owner page table are the same closed set, both directions"
    )


def test_copy_projection_inherits(tmp_path):
    """C-107 / FR-003: the generator copies the template value into every copy's marker
    line; an unmarked template yields no token; tool frontmatter formats stay unchanged."""
    sys.path.insert(0, str(ROOT / "src"))
    import specify_cli  # noqa: E402

    resource = tmp_path / "resource"
    commands = resource / "templates" / "commands"
    commands.mkdir(parents=True)
    (commands / "classified.md").write_text(
        "---\ndescription: classified fixture\nshort-description: classified fixture\n"
        "classification: external\n---\n\nBody for {ARGS}\n", encoding="utf-8")
    (commands / "plain.md").write_text(
        "---\ndescription: plain fixture\nshort-description: plain fixture\n---\n\n"
        "Body for {ARGS}\n", encoding="utf-8")

    original = specify_cli.get_resource_path
    specify_cli.get_resource_path = lambda: resource
    try:
        out = tmp_path / "codex"
        specify_cli.generate_commands("codex", "md", "$ARGUMENTS", out, "sh")
        qoder = tmp_path / "qoder"
        specify_cli.generate_commands("qoder", "md", "$ARGUMENTS", qoder, "sh")
    finally:
        specify_cli.get_resource_path = original

    marked = (out / "speckit.classified.md").read_text(encoding="utf-8")
    plain = (out / "speckit.plain.md").read_text(encoding="utf-8")
    head = "\n".join(marked.splitlines()[:5])
    assert "classification=external" in head, (
        f"the classified template's copy lacks the token:\n{head}"
    )
    assert "classification=" not in "\n".join(plain.splitlines()[:5]), (
        "a template without the key must not gain a token"
    )

    qoder_text = (qoder / "speckit.classified.md").read_text(encoding="utf-8")
    assert re.match(r"\A---\ndescription: [^\n]+\n---\n", qoder_text), (
        "the .qoder copy must keep its one-key description frontmatter"
    )
    assert "classification=external" in "\n".join(qoder_text.splitlines()[:5])


def test_skills_template_requires_classification():
    """FR-014: the skill scaffold requires the classification field."""
    text = _text(SKILLS_TEMPLATE)
    assert re.search(r"^classification\s*:", text, re.M), (
        "templates/skills-template.md lacks the required classification field"
    )
    assert "external" in text and "internal" in text, (
        "the scaffold must state the closed values"
    )
    assert "surface-interface-definitions.md" in text, (
        "the scaffold must point at the owner page"
    )


def test_create_skills_skeleton_requires_classification():
    """FR-014: create-skills writes the field into its skeleton and fails without it."""
    text = _text(CREATE_SKILLS)
    anchor = text.find("**Frontmatter**")
    assert anchor >= 0, "create-skills lost its frontmatter specification section"
    snippet = text[anchor: anchor + 1400]
    assert "classification" in snippet, (
        "the create-skills skeleton must carry the classification field"
    )
    assert "external" in snippet and "internal" in snippet, (
        "the skeleton must state the closed values"
    )
    assert "surface-interface-definitions.md" in text, (
        "create-skills must point at the owner page"
    )
    flat = _flat(text).lower()
    assert "missing or invalid" in flat or ("missing" in flat and "outside" in flat), (
        "create-skills must declare a missing/invalid classification a validation failure"
    )
    assert "non-conformant" in flat

# ---------------------------------------------------------------------------
# US4 (T034) — machine-facing registration and fail-closed addressing
# ---------------------------------------------------------------------------

SKILLS_CMD = ROOT / "templates" / "commands" / "skills.md"
INTERNAL_ADDRESSING = ROOT / "tests" / "fixtures" / "surface-classification" / "internal-addressing"


def _internal_surface_rows():
    proc = subprocess.run(
        [sys.executable, str(ENGINE), "--action", "inventory", "--format", "json",
         "--repo", str(ROOT)], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    rows = json.loads(proc.stdout)["surfaces"]
    return [row for row in rows if row["classification"] == "internal" and row["kind"] == "skill"]


def test_internal_not_human_registered():
    """C-404: no internal surface is registered as a human entry."""
    internal_names = {row["unit_id"].split(":", 1)[1] for row in _internal_surface_rows()}
    command_stems = {path.stem for path in (ROOT / "templates" / "commands").glob("*.md")}
    assert internal_names & command_stems == set(), (
        f"an internal skill is also a command template: {sorted(internal_names & command_stems)}"
    )
    flat = []
    for name in sorted(internal_names):
        if (ROOT / ".specify" / "skills" / name).exists():
            flat.append(name)
    assert flat == [], f"internal skill(s) installed as a top-level human-visible dir: {flat}"


def test_fail_closed_no_half_actions():
    """C-405 / C-406: the fixture drives the lookup domain; the human-chat branch fails
    closed with a named entry and zero actions, while the programmatic channel continues."""
    lookup = subprocess.run(
        [sys.executable, str(ENGINE), "--action", "lookup", "--unit-id", "skill:create-plan",
         "--format", "json", "--repo", str(INTERNAL_ADDRESSING)],
        capture_output=True, text=True)
    assert lookup.returncode == 0, lookup.stderr
    record = json.loads(lookup.stdout)
    assert record["classification"] == "internal", record
    assert record["human_entry"] == "/speckit.plan", record
    assert (ROOT / "templates" / "commands" / "plan.md").is_file(), (
        "the named human entry must resolve in the real command namespace"
    )

    channels = _text(INTERNAL_ADDRESSING / "channels.md")
    assert "human-chat" in channels and "programmatic" in channels, (
        "the fixture must declare both addressing channels"
    )

    guard = _section(_text(SKILLS_CMD), "### Run intent addressing guard")
    for anchor in ("human-chat", "surface-interface-check.py", "--action", "lookup",
                   "human_entry", "`none`", "not-found", "unclassified", "owner-unavailable"):
        assert anchor in guard, f"the run-intent guard lacks {anchor!r}"

    flat = _flat(guard)
    assert "MUST NOT 派发执行体" in flat or "不派发" in flat
    assert "不写入" in flat or "MUST NOT 写入" in flat
    assert "并发占位" in flat
    assert "programmatic" in flat and "Programmatic Contract" in flat, (
        "the guard must name the programmatic channel and its contract"
    )


def test_skills_run_intent_guard():
    """C-407: the carrier declares its channel and its decision is total over `lookup`."""
    text = _text(SKILLS_CMD)
    guard = _section(text, "### Run intent addressing guard")
    flat = _flat(guard)
    assert "由调用方声明" in flat or "声明" in flat, (
        "the invocation channel must be declared by the caller, never inferred"
    )
    for branch in ("found-external", "found-internal", "not-found", "unclassified"):
        assert branch in flat, f"the total decision lacks the {branch!r} branch"
    assert "../../.specify/scripts" not in guard
    assert "surface-interface-check.py --action lookup" in flat, (
        "the guard must consult the checker's lookup action before routing"
    )
    # run-skills keeps its programmatic contract and resolution order unchanged (C-408)
    run_skills = _text(ROOT / "skills" / "internal" / "run-skills" / "SKILL.md")
    for needle in ("skills/internal/", "skills/external/", "canonical", "信任边界", "runtime-mode"):
        assert needle in run_skills, f"run-skills lost its {needle!r} operational fact"


# ---------------------------------------------------------------------------
# Feature 138 T052 — DeepSeek Harness command-copy bundles in client mode
# ---------------------------------------------------------------------------


def _client_tree(tmp_path: Path) -> Path:
    tree = tmp_path / "client"
    (tree / ".specify" / "skills" / "alpha").mkdir(parents=True)
    (tree / ".specify" / "skills" / "alpha" / "SKILL.md").write_text(
        "---\nname: alpha\ndescription: fixture\nclassification: external\n---\n\n# alpha\n",
        encoding="utf-8",
    )
    (tree / ".specify" / "skills" / "internal" / "beta").mkdir(parents=True)
    (tree / ".specify" / "skills" / "internal" / "beta" / "SKILL.md").write_text(
        "---\nname: beta\ndescription: fixture\nclassification: internal\n---\n\n# beta\n",
        encoding="utf-8",
    )
    return tree


def _dsh_bundle(tree: Path, stem: str, token) -> Path:
    path = tree / ".dsh" / "skills" / f"speckit-{stem}" / "SKILL.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    marker = (
        f"<!-- AUTO-GENERATED from templates/commands/{stem}.md — do not edit; "
        "edit the source template, then run scripts/python/regen-command-copies.py"
    )
    if token is not None:
        marker += f" [classification={token}]"
    marker += " -->"
    path.write_text(
        "---\n"
        f"name: speckit-{stem}\n"
        "description: fixture bundle\n"
        "user-invocable: true\n"
        "---\n"
        f"{marker}\n"
        "Input convention: fixture line\n\nBundle body.\n",
        encoding="utf-8",
    )
    return path


def _run_engine(action: str, tree: Path):
    return subprocess.run(
        [sys.executable, str(ENGINE), "--action", action, "--format", "json",
         "--repo", str(tree)],
        capture_output=True, text=True)


def test_client_mode_enumerates_dsh_bundles_and_marker_after_frontmatter(tmp_path):
    tree = _client_tree(tmp_path)
    bundle = _dsh_bundle(tree, "tasks", "external")

    lines = bundle.read_text(encoding="utf-8").splitlines()
    assert lines[5].startswith("<!-- AUTO-GENERATED"), lines
    assert "[classification=external]" in lines[5], lines
    assert _engine_module()._copy_token(bundle) == "external"

    inventory = _run_engine("inventory", tree)
    assert inventory.returncode == 0, inventory.stderr
    payload = json.loads(inventory.stdout)
    assert payload["mode"] == "client-install", payload["mode"]
    assert ".dsh/skills" in payload["roots"], payload["roots"]
    rows = {row["unit_id"]: row for row in payload["surfaces"]}
    assert "/speckit.tasks" in rows, sorted(rows)
    row = rows["/speckit.tasks"]
    assert row["path"] == ".dsh/skills/speckit-tasks/SKILL.md", row
    assert row["layer"] == "client-command-copy", row
    assert row["classification"] == "external", row

    check = _run_engine("check", tree)
    assert check.returncode == 0, check.stdout + check.stderr
    assert json.loads(check.stdout)["findings"] == []


def test_dsh_bundle_copy_disagreement_and_missing_token_are_detected(tmp_path):
    tree = _client_tree(tmp_path)
    qoder = tree / ".qoder" / "commands" / "speckit.plan.md"
    qoder.parent.mkdir(parents=True, exist_ok=True)
    qoder.write_text(
        "---\ndescription: plan\n---\n"
        "<!-- AUTO-GENERATED from templates/commands/plan.md — do not edit; "
        "edit the source template, then run scripts/python/regen-command-copies.py "
        "[classification=external] -->\n\nBody\n",
        encoding="utf-8",
    )
    _dsh_bundle(tree, "plan", "internal")
    _dsh_bundle(tree, "tasks", None)

    check = _run_engine("check", tree)
    assert check.returncode == 1, check.stdout + check.stderr
    payload = json.loads(check.stdout)
    findings = payload["findings"]
    disagreement = [
        finding for finding in findings if finding["kind"] == "copy-disagreement"
    ]
    assert disagreement, [finding["kind"] for finding in findings]
    assert disagreement[0]["surface"] == "/speckit.plan", disagreement[0]
    detail = disagreement[0]["detail"]
    assert ".dsh/skills/speckit-plan/SKILL.md" in detail, detail
    assert "external" in detail and "internal" in detail, detail

    missing = [
        finding for finding in findings
        if finding["kind"] == "missing-classification"
        and finding["surface"] == "/speckit.tasks"
    ]
    assert missing, [finding["kind"] for finding in findings]
    assert ".dsh/skills/speckit-tasks/SKILL.md" in missing[0]["detail"], missing[0]
