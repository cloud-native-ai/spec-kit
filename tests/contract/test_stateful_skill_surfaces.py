"""Contract guard: consumer surfaces, single definition, container audit (US4).

Covers consumer-surfaces C-060…C-066 and distribution-guards C-085…C-092:

* the eight-member perceived-flow roster, each member's pointers present and
  resolvable (CS-1 asserted per Step 2 / Step 3 / Step 6 / Step 8);
* the two non-members and their recorded reasons;
* shape-gate compatibility (a compliant ``## State Declaration`` does not change
  the verdict; no frontmatter rule is added to the script);
* the command entry pointer and its per-tool generated copies;
* the glossary entry stays a pointer-shaped ``auto`` / ``proposed`` proposal;
* Feature 013 binding with the status held at ``Implemented``;
* the second-functional-definition count = 0 (counting unit owned by the owner
  page) with a planted-copy inverse;
* pointer resolvability with a dead-pointer inverse;
* the guard inventory, the guards' read-only property, and the container audit
  (comparison unit = ``git ls-tree`` path-set difference against the frozen
  implement-entry baseline; FR-012 owns the member set and the classification
  predicate lands here; the allowed difference set is empty).

The module is marked ``serial``: the container audit reads the repository's
git state, so it must not race other workers that touch the work tree.
"""
from __future__ import annotations

import hashlib
import importlib.util
import inspect
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = [pytest.mark.contract, pytest.mark.serial]

ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/stateful-skill-definitions.md"
OWNER = ROOT / OWNER_REL
REGISTRY = ROOT / "shared" / "definitions" / "probe-definitions.md"
GLOSSARY = ROOT / ".specify" / "glossary.md"
FEATURES = ROOT / ".specify" / "features.md"
FEATURE_DETAIL = ROOT / ".specify" / "features" / "013-skills-command.md"
EVIDENCE = ROOT / ".specify" / "specs" / "121-stateful-skills" / "test-evidence"
FIXTURES = ROOT / "tests" / "fixtures" / "stateful-skills"
SHAPE = ROOT / "skills" / "external" / "improve-skills" / "scripts" / "skill-shape.py"
COMMAND_TEMPLATE = ROOT / "templates" / "commands" / "skills.md"

ACTION = "State-Sync Notice at Execution End"
HANDLER = "h-state-sync-notice"
KINDS = ("feedback-entry", "learned-knowledge", "memory-record")
GUARD_FILES = (
    "tests/contract/test_stateful_skill_definition.py",
    "tests/contract/test_stateful_skill_attribute.py",
    "tests/contract/test_stateful_skill_notice.py",
    "tests/contract/test_stateful_skill_surfaces.py",
    "tests/integration/test_stateful_skill_fresh_init.py",
)
COPY_DIRS = {
    ".claude/commands/speckit.skills.md",
    ".github/prompts/speckit.skills.prompt.md",
    ".opencode/command/speckit.skills.md",
    ".qoder/commands/speckit.skills.md",
}


def _read(path: Path) -> str:
    assert Path(path).is_file(), f"missing file: {path}"
    return Path(path).read_text(encoding="utf-8")


def _section(text: str, heading: str, breaks: tuple = ("## ",)) -> str:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == heading:
            out = []
            for follower in lines[index + 1:]:
                if any(follower.startswith(mark) for mark in breaks):
                    break
                out.append(follower)
            return "\n".join(out)
    raise AssertionError(f"section {heading!r} not found")


def _slice(text: str, start: str, end_prefix: str) -> str:
    lines = text.splitlines()
    out = []
    started = False
    for line in lines:
        if not started:
            if line.strip().startswith(start):
                started = True
            continue
        if line.startswith(end_prefix):
            break
        out.append(line)
    assert started, f"section start not found: {start!r}"
    return "\n".join(out)


def _load_sibling(name: str):
    path = Path(__file__).resolve().parent / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"_121_{name}", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _tables(text: str) -> list[dict]:
    lines = text.splitlines()
    out = []
    i = 0
    sep = re.compile(r"^\s*\|[\s:|-]+\|\s*$")
    while i < len(lines) - 1:
        line = lines[i]
        if line.strip().startswith("|") and sep.match(lines[i + 1]):
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            out.append({
                "header": [c.strip() for c in line.strip().strip("|").split("|")],
                "rows": rows,
            })
            i = j
        else:
            i += 1
    return out


# --------------------------------------------------------------------------- #
# roster pointers
# --------------------------------------------------------------------------- #

def _cs1(text: str) -> None:
    step2 = _slice(text, "### 2. Determine SKILL_HOME and metadata", "### 3.")
    step3 = _slice(text, "### 3. Structure the Skill", "### 4.")
    step6 = _slice(text, "### 6. Validate the Skill", "### 6.5")
    step8 = _slice(text, "### 8. Report completion", "### 9.")
    for label, chunk in (("Step 2", step2), ("Step 3", step3),
                         ("Step 6", step6), ("Step 8", step8)):
        assert "stateful-skill-definitions.md" in chunk, (
            f"create-skills {label} lost its owner-page pointer")
    assert "State Declaration" in step3 and "standalone" in step3, (
        "create-skills Step 3 lost the declaration/standalone duty")
    assert "statefulness decision" in step8.lower() or "状态性判定" in step8, (
        "create-skills Step 8 lost the statefulness-decision report field")


def _cs2(text: str) -> None:
    workflow = _section(text, "## Workflow")
    assert "stateful-skill-definitions.md" in workflow, (
        "improve-skills Workflow lost its re-judgment pointer")


def _cs3(text: str) -> None:
    section = _slice(text, "### 8. Verify, sync mirrors, and report", "## ")
    assert "stateful-skill-definitions.md" in section, (
        "merge-skills § 8 lost its re-judgment pointer")


def _cs4(text: str) -> None:
    workflow = _slice(text, "### 3. 执行", "### 4.")
    boundaries = _section(text, "## Boundaries")
    for chunk, label in ((workflow, "§ 3"), (boundaries, "Boundaries")):
        assert "stateful-skill-definitions.md" in chunk, (
            f"run-skills {label} lost its relay pointer")
    assert "保留" in workflow and "吞掉" in boundaries and "伪造" in boundaries, (
        "run-skills lost the keep/never-swallow/never-forge duty")


def _cs5(text: str) -> None:
    lines = text.splitlines()
    assert lines[0].strip() == "---"
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    block = "\n".join(lines[:end])
    assert "stateful" in block and "stateful-skill-definitions.md" in block, (
        "the skills template lost its optional-key registration")


def _cs7(text: str) -> None:
    delegation = _section(text, "## Delegation")
    assert "stateful-skill-definitions.md" in delegation, (
        "the /speckit.skills template lost its concept entry pointer")


def _check_roster(text: str) -> None:
    _cs1(text)


def test_roster_pointers():
    _cs1(_read(ROOT / "skills" / "external" / "create-skills" / "SKILL.md"))
    _cs2(_read(ROOT / "skills" / "external" / "improve-skills" / "SKILL.md"))
    _cs3(_read(ROOT / "skills" / "external" / "merge-skills" / "SKILL.md"))
    _cs4(_read(ROOT / "skills" / "internal" / "run-skills" / "SKILL.md"))
    _cs5(_read(ROOT / "templates" / "skills-template.md"))
    _cs7(_read(COMMAND_TEMPLATE))
    playbook = _section(
        _read(ROOT / "skills" / "external" / "create-skills" / "references"
              / "creation-playbook.md"),
        "## Completion report content (Step 8)")
    assert "stateful-skill-definitions.md" in playbook, (
        "creation-playbook § Completion report content lost the statefulness field")
    registry = _read(REGISTRY)
    assert HANDLER in registry and ACTION in registry, (
        "the CS-8 execution-end chain lost its registry carrier")


def test_framework_map_registration():
    framework_map = ROOT / "shared" / "definitions" / "framework-map.md"
    rows = [row for table in _tables(_read(framework_map)) for row in table["rows"]]
    hits = [
        row for row in rows
        if any(cell.strip().strip("`").strip()
               == ".specify/shared/definitions/stateful-skill-definitions.md"
               for cell in row)
    ]
    assert len(hits) == 1, (
        f"the framework-map registration row is missing or duplicated: {len(hits)}")
    joined = " | ".join(hits[0])
    assert "framework source: `shared/definitions/`" in joined, (
        "the framework-map row lost its framework-source tail note")


def test_roster_non_members_and_reasons():
    owner = _read(OWNER)
    roster = _section(owner, "## Perceived Flow Roster (Closed)")
    assert "coaching-skills" in roster and "不编辑技能定义" in roster
    assert "命令面" in roster and "不承载技能执行提示" in roster
    # the non-members carry none of the roster duties; the uniform compiled
    # wrap-up notice line is a carrier, not a judgment/registration obligation.
    coaching = _read(ROOT / "skills" / "external" / "coaching-skills" / "SKILL.md")
    body = coaching.split("## Wrap-up", 1)[0]
    assert not re.search(r"(?m)^stateful\s*:", body), (
        "coaching-skills must not be pressed into the roster duty")
    assert not re.search(r"(?m)^## State Declaration$", body), (
        "coaching-skills must not carry a state declaration")
    assert "stateful-skill-definitions.md" not in body, (
        "the roster duty pointer must not appear outside the uniform compiled carrier")


def test_shape_gate_fixture_compatibility(tmp_path: Path):
    source = _read(FIXTURES / "stateful-skill" / "SKILL.md")
    with_decl = tmp_path / "with-declaration.md"
    without = tmp_path / "without-declaration.md"
    with_decl.write_text(source, encoding="utf-8")
    stripped = re.sub(r"## State Declaration.*?(?=<!-- standalone-block-template)", "",
                      source, flags=re.S)
    assert stripped != source
    without.write_text(stripped, encoding="utf-8")

    def verdict(path: Path) -> int:
        return subprocess.run(
            [sys.executable, str(SHAPE), str(path), "--quiet"],
            capture_output=True, text=True, cwd=ROOT).returncode

    assert verdict(with_decl) == 0, "the compliant fixture must pass the shape gate"
    assert verdict(with_decl) == verdict(without), (
        "a compliant state declaration changed the shape-gate verdict")
    assert "stateful" not in _read(SHAPE), (
        "skill-shape.py gained a frontmatter/statefulness rule")


def test_command_copies_carry_the_pointer():
    for rel in sorted(COPY_DIRS):
        path = ROOT / rel
        assert path.is_file(), f"missing per-tool copy: {rel}"
        assert "stateful-skill-definitions.md" in _read(path), (
            f"{rel}: the concept entry pointer did not reach the copy")
    result = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "python" / "regen-command-copies.py"),
         "--check"],
        capture_output=True, text=True, cwd=ROOT)
    assert result.returncode == 0, (
        f"regen-command-copies --check failed:\n{result.stdout}\n{result.stderr}")


def test_glossary_entry_is_a_pointer_proposal():
    rows = [row for table in _tables(_read(GLOSSARY)) for row in table["rows"]
            if row and row[0].strip("`").strip() == "Stateful Skill (有状态的技能)"]
    assert len(rows) == 1, f"expected exactly one Stateful Skill glossary row, found {len(rows)}"
    joined = " | ".join(rows[0])
    assert OWNER_REL in joined, "the glossary row must point at the owner page"
    assert "auto" in joined and "proposed" in joined, (
        "the glossary proposal must stay auto / proposed")
    for kind in KINDS:
        assert kind not in joined, "the glossary row restates the closed set"
    assert "缺省" not in joined, "the glossary row restates the default reading"


def test_feature_binding_status_held():
    rows = [
        row for table in _tables(_read(FEATURES)) for row in table["rows"]
        if row and row[0].strip() == "013"
    ]
    assert len(rows) == 1, "the 013 feature row is missing"
    assert rows[0][3].strip() == "Implemented", (
        f"Feature 013 status must stay Implemented, read {rows[0][3]!r}")
    assert "121-stateful-skills" in _read(FEATURE_DETAIL), (
        "the 013 detail lost its Related Specifications entry")


def test_shared_string_consistency():
    notice = _load_sibling("test_stateful_skill_notice")
    strings = notice.shared_strings()
    assert strings["STR-001"] == OWNER_REL
    assert_owner = _read(OWNER)
    attribute = _section(assert_owner, "## Statefulness Attribute")
    assert f"`{strings['STR-003']}`" in attribute, (
        "the owner attribute section does not name the STR-003 key")
    assert strings["STR-002"] in _section(assert_owner, f"## {ACTION}"), (
        "the owner notice section does not carry the STR-002 literal")
    assert strings["STR-001"] in _read(REGISTRY)


def test_attribute_scan_unit_legality():
    attribute = _load_sibling("test_stateful_skill_attribute")
    rels = [rel for rel, _ in attribute.iter_skill_files()]
    assert len(rels) == 122, f"scan unit yields {len(rels)} files, expected 122"
    for rel in rels:
        assert rel.startswith(("skills/", ".specify/skills/")), (
            f"scan unit leaked a non-skill path: {rel}")
        assert not attribute.is_excluded(rel), f"scan unit leaked an excluded path: {rel}"


# --------------------------------------------------------------------------- #
# second functional definition = 0
# --------------------------------------------------------------------------- #

def _scan_definition_text(rel: str, text: str, literal: str) -> list[str]:
    hits = []
    stripped = re.sub(
        r"<!-- standalone-block-template:begin -->.*?<!-- standalone-block-template:end -->",
        "", text, flags=re.S)
    for paragraph in re.split(r"\n\s*\n", stripped):
        if ("跨执行" in paragraph and "技能包之外" in paragraph) or (
                "后续执行" in paragraph and "行为或输出" in paragraph):
            hits.append(f"{rel}: three-question restatement")
        if len({kind for kind in KINDS if kind in paragraph}) >= 2:
            hits.append(f"{rel}: state-kind ids enumerated")
        if len(set(re.findall(r"CS-[1-8]", paragraph))) >= 2:
            hits.append(f"{rel}: roster ids enumerated")
    for line in stripped.splitlines():
        if "stateful" in line:
            both_values = re.search(r"`true`.*`false`|`false`.*`true`", line)
            invalid_forms = re.findall(r"`(?:\"true\"|1|0|True|yes)`", line)
            if both_values or len(set(invalid_forms)) >= 2:
                hits.append(f"{rel}: closed value domain restated")
        # tokens (iv) and (v) of the owner page's counting unit are not scoped to
        # `stateful`-bearing lines; the standalone block was stripped above.
        if "written at: §" in line:
            hits.append(f"{rel}: declaration grammar token")
        if literal in line:
            hits.append(f"{rel}: notice literal")
    return hits


def definition_occurrences(scan_root: Path, literal: str) -> list[str]:
    hits = []
    for tree in ("shared", "skills", "templates"):
        base = Path(scan_root) / tree
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            rel = path.relative_to(scan_root).as_posix()
            if rel == OWNER_REL:
                continue
            hits.extend(_scan_definition_text(rel, path.read_text(encoding="utf-8"), literal))
    return hits


def test_second_definition_count_is_zero():
    notice = _load_sibling("test_stateful_skill_notice")
    strings = notice.shared_strings()
    hits = definition_occurrences(ROOT, strings["STR-002"])
    assert hits == [], f"second functional definitions found: {hits}"


def test_second_definition_planted_inverse(tmp_path: Path):
    notice = _load_sibling("test_stateful_skill_notice")
    strings = notice.shared_strings()
    scan_root = tmp_path / "scan"
    (scan_root / "shared").mkdir(parents=True)
    assert definition_occurrences(scan_root, strings["STR-002"]) == []
    planted = scan_root / "shared" / "planted.md"
    planted.write_text("# planted\n\n- `learned-knowledge` — written at: § X\n", encoding="utf-8")
    assert definition_occurrences(scan_root, strings["STR-002"]), (
        "the planted anchored copy was not detected")
    planted.write_text("# planted\n", encoding="utf-8")
    assert definition_occurrences(scan_root, strings["STR-002"]) == []


# --------------------------------------------------------------------------- #
# dead-pointer inverse
# --------------------------------------------------------------------------- #

def test_dead_pointer_inverse(tmp_path: Path):
    source = _read(ROOT / "skills" / "external" / "create-skills" / "SKILL.md")
    _check_roster(source)
    mutated = source.replace(
        "shared/definitions/stateful-skill-definitions.md",
        "shared/definitions/missing-page.md", 1)
    assert mutated != source
    with pytest.raises(AssertionError):
        _check_roster(mutated)
    _check_roster(source)


# --------------------------------------------------------------------------- #
# guard inventory and read-only property
# --------------------------------------------------------------------------- #

def test_guard_inventory():
    for rel in GUARD_FILES:
        path = ROOT / rel
        assert path.is_file(), f"missing guard: {rel}"
        text = _read(path)
        assert "INVERSE_CASES" in text and "test_inverse_samples" in text, (
            f"{rel}: the guard carries no inverse-sample inventory")


def test_guards_are_read_only():
    products = [
        OWNER,
        REGISTRY,
        ROOT / "templates" / "skills-template.md",
        ROOT / "skills" / "internal" / "run-skills" / "SKILL.md",
        ROOT / "skills" / "external" / "create-skills" / "SKILL.md",
        FIXTURES / "stateful-skill" / "SKILL.md",
        FIXTURES / "stateless-skill" / "SKILL.md",
    ]

    def snapshot() -> dict:
        return {str(path): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in products}

    before = snapshot()
    for name in ("test_stateful_skill_definition", "test_stateful_skill_attribute",
                 "test_stateful_skill_notice"):
        module = _load_sibling(name)
        for attr_name in dir(module):
            if attr_name.startswith("test_") and attr_name != "test_inverse_samples":
                fn = getattr(module, attr_name)
                if not inspect.signature(fn).parameters:
                    fn()
    after = snapshot()
    assert before == after, (
        "the guards wrote to the measured tree: " +
        ", ".join(path for path in before if before[path] != after.get(path)))


# --------------------------------------------------------------------------- #
# container audit (FR-012 member set; C-092 comparison mechanism)
# --------------------------------------------------------------------------- #

def _git(*args: str) -> list[str]:
    result = subprocess.run(["git", *args], capture_output=True, text=True, cwd=ROOT)
    assert result.returncode == 0, f"git {args} failed: {result.stderr}"
    return [line for line in result.stdout.splitlines() if line.strip()]


def _baseline_path() -> Path:
    candidates = sorted(EVIDENCE.glob("container-baseline-*.txt"))
    assert len(candidates) == 1, (
        f"expected exactly one container baseline, found {[str(p) for p in candidates]}")
    return candidates[0]


def _classify_member_membership(rel: str) -> str:
    """Classify one diff path against the FR-012 member classes.

    The member set is owned by ``requirements.md`` FR-012 (command, skill, store,
    scanner, collection point, scoring surface, network surface, scheduler,
    runtime directory); this predicate is the guard's implementation of the
    derivation C-092 assigns to it. Anything not matched by a member rule is
    legal for this feature.
    """
    parts = rel.split("/")
    if rel.startswith(("skills/", ".specify/skills/")):
        return "skill"
    if rel.startswith("templates/commands/") or (
            re.match(r"^\.(claude|github|opencode|qoder)/(commands|prompts)/", rel)
            and "speckit." in rel):
        return "command"
    if rel.startswith(("scripts/", ".specify/scripts/")) and rel.endswith((".py", ".sh")):
        return "scanner"
    if parts[0] == ".specify" and len(parts) > 1:
        top = parts[1]
        known = {
            "specs", "state", "archive", "shared", "skills", "templates", "scripts",
            "agents", "teams", "goals", "anchoring", "workflow", "glossary.md",
            "features.md", "constitution.md", "instructions.md", "register.md",
            "tools.md", "skills.md", "memory", "feedback", "session", "knowledge",
            "history", "exec-quant", "evidence", "trigger", "retention", "renumber",
            "sanitize", "housekeeping", "coaching", "todo", "tools", "migrate",
        }
        if top not in known:
            return "runtime-directory/store"
        return "legal"
    if rel.endswith(".gitignore"):
        return "legal"
    return "legal"


def test_container_audit_zero_new_members():
    baseline_file = _baseline_path()
    baseline = {
        line.strip()
        for line in baseline_file.read_text(encoding="utf-8").splitlines()
        if line.strip()
    }
    tree = set(_git("ls-tree", "-r", "--name-only", "HEAD"))
    untracked = set(_git("ls-files", "--others", "--exclude-standard"))
    deleted = set(_git("ls-files", "--deleted"))
    current = (tree | untracked) - deleted
    diff = sorted((current - baseline) | (baseline - current))
    classified = {rel: _classify_member_membership(rel) for rel in diff}
    members = {rel: kind for rel, kind in classified.items() if kind != "legal"}
    print(f"container-audit: baseline={baseline_file.name} diff_paths={len(diff)}")
    for rel in diff:
        print(f"container-audit: {classified[rel]:<18} {rel}")
    assert not members, f"FR-012 member paths were added or removed: {members}"


def test_container_audit_registry_deltas_are_only_the_two_rows():
    notice = _load_sibling("test_stateful_skill_notice")
    probe = notice._load_probe()
    text = _read(REGISTRY)
    handlers = probe._table_rows(text, "Handler")
    bindings = probe._table_rows(text, "HandlerBinding")
    assert len(handlers) == 13, f"handler rows are {len(handlers)}, expected 13 (12 + 1)"
    assert len(bindings) == 60, f"binding rows are {len(bindings)}, expected 60 (59 + 1)"
    registry = probe.load_probe_registry(ROOT)
    assert registry["errors"] == [], f"registry errors: {registry['errors']}"
    assert len(registry["objects"]) == 131, (
        f"probe objects are {len(registry['objects'])}, expected 131 — a collection point was added")