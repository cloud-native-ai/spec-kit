"""Contract guard: pinning methodology distribution and boundaries (Feature 120).

Covers distribution C-29…C-33/C-35 (ambient section both sides, section-count
literals, skill-surface and command-template pointers, framework-map rows and the
no-mirror registrations, mirror parity), guidance-patterns C-21 and guards
C-37/C-38/C-40 (all new pointers resolve), boundaries C-24/C-25 with guards
C-42 (109 containment and the two-way no-second-evaluation-surface check) and the
container audit C-41 (seven frozen lists, empty allowed delta).

Every check is a callable over explicit inputs; the parametrized inverse-sample
legs break one input per check in ``tmp_path`` and assert red → restore → green
(C-38). The container-audit derivation functions below are the single
implementation consumed by both this guard and the implementation-entry freeze
step.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/pinning-definitions.md"
GUIDANCE_REL = "shared/guidelines/pinning-guidelines.md"
PATTERN_REL = "shared/patterns/pinning-pattern.md"
FRAMEWORK_MAP = ROOT / "shared" / "definitions" / "framework-map.md"
TEMPLATE = ROOT / "templates" / "instructions-template.md"
LIVE = ROOT / ".specify" / "instructions.md"
SKILL_CREATE = ROOT / "skills" / "external" / "create-skills" / "SKILL.md"
CONSTRAINT = ROOT / "skills" / "external" / "improve-skills" / "references" / "constraint-placement.md"
CMD_SKILLS = ROOT / "templates" / "commands" / "skills.md"
CMD_INSTR = ROOT / "templates" / "commands" / "instructions.md"
FAST_FAIL_GUARD = ROOT / "tests" / "contract" / "test_fast_fail_discipline.py"
FEATURE_REF = ROOT / ".specify" / "specs" / "120-pinning-methodology" / "feature-ref.md"
PLAN = ROOT / ".specify" / "specs" / "120-pinning-methodology" / "plan.md"
ADHERENCE = ROOT / "shared" / "definitions" / "prompt-adherence-definitions.md"
BASELINE = ROOT / ".specify" / "specs" / "120-pinning-methodology" / "test-evidence" / "prompt-adherence-baseline.txt"
CONTAINER = ROOT / ".specify" / "specs" / "120-pinning-methodology" / "test-evidence" / "container-baseline"

AMBIENT_HEADING = "## Pinning (钉住)"
STR_POINTERS = (
    "shared/definitions/pinning-definitions.md",
    "shared/guidelines/pinning-guidelines.md",
    "shared/patterns/pinning-pattern.md",
)
LAYER_TOKENS = (
    "skill-l0", "skill-l1", "skill-l2", "skill-l3",
    "instructions-ambient", "owner-page", "command-template",
)
PIN_FORM_TOKENS = ("pointer", "contract-line", "executable-pin", "regenerated-copy")

MIRROR_PAIRS = (
    ("shared/definitions/pinning-definitions.md",
     ".specify/shared/definitions/pinning-definitions.md"),
    ("shared/guidelines/pinning-guidelines.md",
     ".specify/shared/guidelines/pinning-guidelines.md"),
    ("shared/patterns/pinning-pattern.md",
     ".specify/shared/patterns/pinning-pattern.md"),
    ("shared/definitions/framework-map.md",
     ".specify/shared/definitions/framework-map.md"),
    ("shared/definitions/prompt-adherence-definitions.md",
     ".specify/shared/definitions/prompt-adherence-definitions.md"),
    ("templates/instructions-template.md",
     ".specify/templates/instructions-template.md"),
    ("skills/external/create-skills/SKILL.md",
     ".specify/skills/create-skills/SKILL.md"),
    ("skills/external/improve-skills/references/constraint-placement.md",
     ".specify/skills/improve-skills/references/constraint-placement.md"),
)


# --------------------------------------------------------------------------- #
# parsing helpers
# --------------------------------------------------------------------------- #

def _read(path: Path) -> str:
    assert Path(path).is_file(), f"missing file: {path}"
    return Path(path).read_text(encoding="utf-8")


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _norm(cell: str) -> str:
    return cell.strip().strip("`").strip("*").strip()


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
                rows.append(_cells(lines[j]))
                j += 1
            out.append({"header_line": line.strip(), "header": _cells(line), "rows": rows})
            i = j
        else:
            i += 1
    return out


def _section(text: str, heading: str) -> str:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.strip() == heading:
            out = []
            for follower in lines[index + 1:]:
                if follower.startswith("## "):
                    break
                out.append(follower)
            return "\n".join(out)
    raise AssertionError(f"section {heading!r} not found")


def _heading_lines(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if re.match(r"^#{2,4} .+", line)]


_PATH_TOKEN = re.compile(r"^[A-Za-z0-9_.][A-Za-z0-9_./-]*$")
_PATHISH_SUFFIX = (".md", ".yaml", ".py", ".sh", ".toml", ".json")


def _paths_in(text: str) -> list[str]:
    out = []
    for token in re.findall(r"`([^`]+)`", text):
        if not _PATH_TOKEN.match(token):
            continue
        if "/" in token or token.endswith(_PATHISH_SUFFIX):
            out.append(token)
    return out


def _resolve(root: Path, token: str) -> Path | None:
    cleaned = token.rstrip("/")
    if not cleaned:
        return None
    candidate = Path(root) / cleaned
    return candidate if candidate.exists() else None


def _declared_headers(owner_text: str) -> list[str]:
    section = _section(owner_text, "## Counting Unit(计量单位)")
    declared = []
    for line in section.splitlines():
        match = re.match(r"^- `(\|.*\|)`\s*$", line.strip())
        if match:
            declared.append(match.group(1).strip())
    return declared


# --------------------------------------------------------------------------- #
# checks
# --------------------------------------------------------------------------- #

def _ambient_both_sides(template_text: str, live_text: str, root: Path) -> None:
    bodies = []
    for label, text in (("template", template_text), ("live", live_text)):
        count = sum(1 for line in text.splitlines() if line.strip() == AMBIENT_HEADING)
        assert count == 1, f"{label} carries {count} {AMBIENT_HEADING!r} sections; expected 1"
        body = _section(text, AMBIENT_HEADING)
        assert body.strip(), f"{label} ambient section body is empty"
        for pointer in STR_POINTERS:
            assert pointer in body, f"{label} ambient section misses pointer {pointer!r}"
        assert not any(line.strip().startswith("|") for line in body.splitlines()), (
            f"{label} ambient section carries a table; summary-plus-pointer only")
        joined = "\n".join(body.splitlines())
        leaked = [token for token in LAYER_TOKENS + PIN_FORM_TOKENS if token in joined]
        assert not leaked, f"{label} ambient section restates owner closed sets: {leaked}"
        for token in _paths_in(body):
            if token.startswith(".specify/"):
                assert _resolve(root, token), f"{label} ambient pointer does not resolve: {token}"
        bodies.append(body)
    assert bodies[0].strip() == bodies[1].strip(), (
        "template and live ambient sections diverged; regenerate the live file")


def _section_count_literals(source_text: str) -> None:
    tpl = re.search(r"(?m)^\s*TPL_EXPECTED = (\d+)", source_text)
    live = re.search(r"(?m)^\s*LIVE_EXPECTED = (\d+)", source_text)
    assert tpl and live, "the section-count guard literals are not found"
    assert tpl.group(1) == "42", f"TPL_EXPECTED is {tpl.group(1)}, expected 42"
    assert live.group(1) == "43", f"LIVE_EXPECTED is {live.group(1)}, expected 43"


def _surface_pointer(text: str, label: str, root: Path) -> None:
    lines = [
        line for line in text.splitlines()
        if "pinning-definitions.md" in line or "pinning-guidelines.md" in line
    ]
    assert len(lines) == 1, f"{label} carries {len(lines)} pinning pointer lines; expected 1"
    pointer_line = lines[0]
    assert (
        "shared/definitions/pinning-definitions.md" in pointer_line
        or "shared/guidelines/pinning-guidelines.md" in pointer_line
    ), f"{label} pointer line names neither the owner page nor the guidance path"
    for token in _paths_in(pointer_line):
        assert _resolve(root, token), f"{label} pointer does not resolve: {token}"


def _skill_surface_pointers(create_text: str, constraint_text: str, root: Path) -> None:
    _surface_pointer(create_text, "create-skills SKILL.md", root)
    _surface_pointer(constraint_text, "constraint-placement.md", root)


def _command_template_pointers(skills_text: str, instr_text: str, root: Path) -> None:
    _surface_pointer(skills_text, "templates/commands/skills.md", root)
    _surface_pointer(instr_text, "templates/commands/instructions.md", root)


def _framework_map_rows(map_text: str) -> None:
    for path in (
        ".specify/shared/definitions/pinning-definitions.md",
        ".specify/shared/guidelines/pinning-guidelines.md",
        ".specify/shared/patterns/pinning-pattern.md",
    ):
        lines = [line for line in map_text.splitlines() if path in line and line.strip().startswith("|")]
        assert len(lines) == 1, f"framework map carries {len(lines)} rows for {path}; expected 1"


def _no_mirror_registrations(feature_ref_text: str, plan_text: str) -> None:
    for label, text in (("feature-ref.md", feature_ref_text), ("plan.md", plan_text)):
        assert "no mirror" in text.lower(), f"{label} misses the no-mirror registration sentence"
        for surface in ("tests/", "test-evidence/", "notes/"):
            assert surface in text, f"{label} misses the no-mirror surface {surface!r}"


def _mirror_pairs(root: Path, pairs) -> None:
    for source_rel, mirror_rel in pairs:
        source = Path(root) / source_rel
        mirror = Path(root) / mirror_rel
        assert source.is_file(), f"missing mirror-pair source: {source_rel}"
        assert mirror.is_file(), f"missing mirror file: {mirror_rel}"
        assert source.read_bytes() == mirror.read_bytes(), (
            f"mirror drift: {source_rel} != {mirror_rel}")


def _anchor_errors(text: str, root: Path) -> list[str]:
    errors = []
    for line in text.splitlines():
        if "§" not in line:
            continue
        before, after = line.split("§", 1)
        paths = _paths_in(before)
        if not paths:
            errors.append(f"anchor without a preceding path: {line.strip()}")
            continue
        token = paths[-1]
        anchor = re.split(r"[;；。|]", after, maxsplit=1)[0].strip()
        target = _resolve(root, token)
        if not target or not target.is_file():
            errors.append(f"anchor target does not resolve: {token}")
            continue
        if anchor not in [heading.lstrip("#").strip() for heading in _heading_lines(
                target.read_text(encoding="utf-8"))]:
            errors.append(f"dead anchor: {token} § {anchor}")
    return errors


def _all_pointers(doc_texts, root: Path) -> None:
    errors = []
    for label, text in doc_texts:
        for token in _paths_in(text):
            if not _resolve(root, token):
                errors.append(f"{label}: dead path pointer {token}")
        errors.extend(f"{label}: {error}" for error in _anchor_errors(text, root))
    assert not errors, f"dead pointers found: {errors}"


def _containment(current_text: str, baseline_text: str, root: Path) -> None:
    segment = "pinning-definitions.md"
    lines = current_text.splitlines()
    hits = [line for line in lines if segment in line]
    assert len(hits) == 1, (
        f"the 109 owner page carries {len(hits)} lines naming {segment}; exactly one is allowed")
    assert "shared/definitions/pinning-definitions.md" in hits[0], (
        "the single added line must be a path pointer to the owner page")
    assert _resolve(root, "shared/definitions/pinning-definitions.md"), (
        "the added pointer does not resolve")
    removed = "\n".join(line for line in lines if segment not in line)
    assert removed == baseline_text.rstrip("\n"), (
        "removing the single allowed line does not reproduce the implementation-entry baseline")


def _no_second_evaluation(pinning_text: str, adherence_text: str) -> None:
    adherence_headers = {table["header_line"] for table in _tables(adherence_text)}
    for table in _tables(pinning_text):
        assert table["header_line"] not in adherence_headers, (
            f"the pinning page copies a 109 table header: {table['header_line']}")
    declared = set(_declared_headers(pinning_text))
    assert declared, "the pinning page declares no closed-set header rows"
    keys = {
        _norm(row[0])
        for table in _tables(pinning_text)
        if table["header_line"] in declared
        for row in table["rows"]
    }
    assert keys, "the pinning page yields no anchored keys"
    for table in _tables(adherence_text):
        if table["header_line"] not in declared:
            continue
        copied = [_norm(row[0]) for row in table["rows"] if row and _norm(row[0]) in keys]
        assert not copied, f"the 109 owner page re-anchors pinning keys: {copied}"


# --------------------------------------------------------------------------- #
# container-audit derivation (single implementation, also used by the freeze step)
# --------------------------------------------------------------------------- #

def _derive_inventory(root: Path) -> list[str]:
    result = subprocess.run(
        [sys.executable, "scripts/python/surface-interface-check.py", "--action", "inventory"],
        cwd=root, capture_output=True, text=True)
    assert result.returncode == 0, f"inventory failed: {result.stderr}"
    return [line for line in result.stdout.splitlines() if not line.startswith("generated_at:")]


def _derive_scanners(root: Path) -> list[str]:
    import glob as globmod
    hits = set()
    for pattern in (
        "scripts/python/*check*.py", "scripts/python/*scan*.py",
        "skills/external/*/scripts/*check*.py", "skills/internal/*/scripts/*check*.py",
    ):
        for path in globmod.glob(str(root / pattern)):
            hits.add(Path(path).relative_to(root).as_posix())
    return sorted(hits)


_NETWORK_RE = re.compile(
    r"^\s*(?:import|from)\s+(httpx|requests|socket)\b|^\s*(?:import|from)\s+urllib\.request\b",
    re.M)


def _derive_network(root: Path) -> list[str]:
    hits = []
    for tree in ("scripts", "skills", "src"):
        for path in (root / tree).rglob("*.py"):
            if "__pycache__" in path.parts:
                continue
            text = path.read_text(encoding="utf-8", errors="replace")
            if _NETWORK_RE.search(text):
                hits.append(path.relative_to(root).as_posix())
    return sorted(hits)


def _parse_store_names(root: Path) -> list[str]:
    text = (root / "shared/declarations/facts/runtime-store-layout.yaml").read_text(encoding="utf-8")
    stores = []
    in_stores = False
    for line in text.splitlines():
        if re.match(r"^  stores:\s*$", line):
            in_stores = True
            continue
        if in_stores:
            match = re.match(r"^    ([A-Za-z0-9_-]+):\s*$", line)
            if match:
                stores.append(match.group(1))
                continue
            if line.strip() and not line.startswith("      "):
                in_stores = False
    return sorted(stores)


def _derive_stores(root: Path) -> list[str]:
    return _parse_store_names(root)


def _derive_executables(root: Path) -> list[str]:
    hits = []
    for tree in ("scripts", "skills", "src"):
        for suffix in ("*.py", "*.sh"):
            for path in (root / tree).rglob(suffix):
                if "__pycache__" in path.parts:
                    continue
                hits.append(path.relative_to(root).as_posix())
    return sorted(hits)


def _derive_runtime_dirs(root: Path) -> list[str]:
    stores = _parse_store_names(root)
    rules = [
        line for line in (root / ".specify/.gitignore").read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    return sorted(set([f".specify/{name}/" for name in stores] + rules))


def _derive_gate_hits(root: Path) -> list[str]:
    result = subprocess.run(
        [sys.executable, "scripts/python/scan-confirmation-gates.py", "--json"],
        cwd=root, capture_output=True, text=True)
    assert result.returncode == 0, f"gate scanner failed: {result.stderr}"
    payload = json.loads(result.stdout)
    return [
        "{}|{}|{}|{}|{}".format(
            gate["id"], gate["file"], gate["line"], gate["action_class"], gate["verdict"])
        for gate in payload["gates"]
    ]


DERIVATIONS = {
    "inventory.txt": _derive_inventory,
    "scanners.txt": _derive_scanners,
    "network.txt": _derive_network,
    "stores.txt": _derive_stores,
    "executables.txt": _derive_executables,
    "runtime-dirs.txt": _derive_runtime_dirs,
    "gate-hits.txt": _derive_gate_hits,
}


def _container_audit(root: Path, frozen_dir: Path, overrides: dict | None = None) -> None:
    overrides = overrides or {}
    problems = []
    for name, derive in DERIVATIONS.items():
        frozen_file = Path(frozen_dir) / name
        assert frozen_file.is_file(), f"missing frozen container list: {frozen_file}"
        frozen = [
            line for line in frozen_file.read_text(encoding="utf-8").splitlines() if line.strip()
        ]
        derived = overrides.get(name) or derive(root)
        delta = sorted(set(derived) ^ set(frozen))
        if delta:
            problems.append(f"{name}: {len(delta)} unexpected entries, first: {delta[:3]}")
    assert not problems, f"container audit found a non-empty allowed delta: {problems}"


# --------------------------------------------------------------------------- #
# the 10 planned checks against the real tree
# --------------------------------------------------------------------------- #

def test_ambient_section_both_sides():
    _ambient_both_sides(_read(TEMPLATE), _read(LIVE), ROOT)


def test_section_count_literals_updated():
    _section_count_literals(_read(FAST_FAIL_GUARD))


def test_skill_surface_pointers():
    _skill_surface_pointers(_read(SKILL_CREATE), _read(CONSTRAINT), ROOT)


def test_command_template_pointers():
    _command_template_pointers(_read(CMD_SKILLS), _read(CMD_INSTR), ROOT)


def test_framework_map_rows():
    _framework_map_rows(_read(FRAMEWORK_MAP))
    _no_mirror_registrations(_read(FEATURE_REF), _read(PLAN))


def test_mirror_pairs_identical():
    _mirror_pairs(ROOT, MIRROR_PAIRS)


def test_all_new_pointers_resolve():
    _all_pointers(
        [
            ("owner", _read(ROOT / OWNER_REL)),
            ("guidance", _read(ROOT / GUIDANCE_REL)),
            ("pattern", _read(ROOT / PATTERN_REL)),
        ],
        ROOT,
    )


def test_container_audit_empty_delta():
    _container_audit(ROOT, CONTAINER)


def test_prompt_adherence_containment():
    _containment(_read(ADHERENCE), _read(BASELINE), ROOT)


def test_no_second_evaluation_surface():
    _no_second_evaluation(_read(ROOT / OWNER_REL), _read(ADHERENCE))


# --------------------------------------------------------------------------- #
# inverse samples — one parametrized leg per check (C-38; 11 legs for 10 checks)
# --------------------------------------------------------------------------- #

INVERSE_CASES = []


def _case(case_id: str):
    def register(fn):
        INVERSE_CASES.append(pytest.param(fn, id=case_id))
        return fn
    return register


def _tmp_copy(tmp_path: Path, rel: str) -> Path:
    target = tmp_path / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(_read(ROOT / rel), encoding="utf-8")
    return target


@_case("ambient-section")
def _inv_ambient(tmp_path: Path) -> None:
    template = _tmp_copy(tmp_path, "templates/instructions-template.md")
    source = template.read_text(encoding="utf-8")
    live = source
    _ambient_both_sides(source, live, ROOT)
    without = "\n".join(
        line for line in source.splitlines() if line.strip() != AMBIENT_HEADING)
    template.write_text(without, encoding="utf-8")
    with pytest.raises(AssertionError):
        _ambient_both_sides(without, live, ROOT)
    template.write_text(source, encoding="utf-8")
    _ambient_both_sides(source, live, ROOT)


@_case("section-count-literals")
def _inv_section_count(tmp_path: Path) -> None:
    target = _tmp_copy(tmp_path, "tests/contract/test_fast_fail_discipline.py")
    source = target.read_text(encoding="utf-8")
    _section_count_literals(source)
    reverted = source.replace("TPL_EXPECTED = 42", "TPL_EXPECTED = 41").replace(
        "LIVE_EXPECTED = 43", "LIVE_EXPECTED = 42")
    target.write_text(reverted, encoding="utf-8")
    with pytest.raises(AssertionError):
        _section_count_literals(reverted)
    target.write_text(source, encoding="utf-8")
    _section_count_literals(source)


@_case("skill-surface")
def _inv_skill_surface(tmp_path: Path) -> None:
    create = _tmp_copy(tmp_path, "skills/external/create-skills/SKILL.md")
    source = create.read_text(encoding="utf-8")
    constraint = _read(CONSTRAINT)
    _skill_surface_pointers(source, constraint, ROOT)
    without = "\n".join(
        line for line in source.splitlines()
        if "pinning-definitions.md" not in line and "pinning-guidelines.md" not in line)
    create.write_text(without, encoding="utf-8")
    with pytest.raises(AssertionError):
        _skill_surface_pointers(without, constraint, ROOT)
    create.write_text(source, encoding="utf-8")
    _skill_surface_pointers(source, constraint, ROOT)


@_case("command-template")
def _inv_command_template(tmp_path: Path) -> None:
    skills = _tmp_copy(tmp_path, "templates/commands/skills.md")
    source = skills.read_text(encoding="utf-8")
    instr = _read(CMD_INSTR)
    _command_template_pointers(source, instr, ROOT)
    without = "\n".join(
        line for line in source.splitlines()
        if "pinning-definitions.md" not in line and "pinning-guidelines.md" not in line)
    skills.write_text(without, encoding="utf-8")
    with pytest.raises(AssertionError):
        _command_template_pointers(without, instr, ROOT)
    skills.write_text(source, encoding="utf-8")
    _command_template_pointers(source, instr, ROOT)


@_case("framework-map-rows")
def _inv_framework_map(tmp_path: Path) -> None:
    target = _tmp_copy(tmp_path, "shared/definitions/framework-map.md")
    source = target.read_text(encoding="utf-8")
    _framework_map_rows(source)
    without = "\n".join(
        line for line in source.splitlines()
        if ".specify/shared/patterns/pinning-pattern.md" not in line)
    target.write_text(without, encoding="utf-8")
    with pytest.raises(AssertionError):
        _framework_map_rows(without)
    target.write_text(source, encoding="utf-8")
    _framework_map_rows(source)


@_case("no-mirror-registration")
def _inv_no_mirror(tmp_path: Path) -> None:
    feature_ref = _read(FEATURE_REF)
    plan = _read(PLAN)
    _no_mirror_registrations(feature_ref, plan)
    without = feature_ref.replace("test-evidence/", "test-evidence-renamed/")
    with pytest.raises(AssertionError):
        _no_mirror_registrations(without, plan)
    _no_mirror_registrations(feature_ref, plan)


@_case("mirror-pairs")
def _inv_mirror_pairs(tmp_path: Path) -> None:
    source = tmp_path / "a.md"
    mirror = tmp_path / "b.md"
    source.write_text("same\n", encoding="utf-8")
    mirror.write_text("same\n", encoding="utf-8")
    _mirror_pairs(tmp_path, (("a.md", "b.md"),))
    mirror.write_text("different\n", encoding="utf-8")
    with pytest.raises(AssertionError):
        _mirror_pairs(tmp_path, (("a.md", "b.md"),))
    mirror.write_text("same\n", encoding="utf-8")
    _mirror_pairs(tmp_path, (("a.md", "b.md"),))


@_case("pointer-resolver")
def _inv_pointer_resolver(tmp_path: Path) -> None:
    good = "See `templates/instructions-template.md` § One Source Of Truth。\n"
    _all_pointers([("probe", good)], ROOT)
    dead_path = "See `shared/definitions/does-not-exist.md`。\n"
    with pytest.raises(AssertionError):
        _all_pointers([("probe", dead_path)], ROOT)
    dead_anchor = "See `templates/instructions-template.md` § No Such Heading。\n"
    with pytest.raises(AssertionError):
        _all_pointers([("probe", dead_anchor)], ROOT)
    _all_pointers([("probe", good)], ROOT)


@_case("adherence-containment")
def _inv_containment(tmp_path: Path) -> None:
    baseline = _read(BASELINE)
    current = baseline.rstrip("\n") + (
        "\n- 钉住方法论 owner: `shared/definitions/pinning-definitions.md`。\n")
    _containment(current, baseline, ROOT)
    second = current + "- see also `shared/definitions/pinning-definitions.md` again\n"
    with pytest.raises(AssertionError):
        _containment(second, baseline, ROOT)
    _containment(current, baseline, ROOT)


@_case("second-evaluation-surface")
def _inv_second_evaluation(tmp_path: Path) -> None:
    adherence = _read(ADHERENCE)
    pinning = _read(ROOT / OWNER_REL)
    _no_second_evaluation(pinning, adherence)
    copied_table = next(t for t in _tables(adherence) if len(t["rows"]) > 2)
    planted = pinning + "\n" + copied_table["header_line"] + "\n" + "|" + "---|" * (
        len(copied_table["header"]) - 1) + "\n" + "| " + " | ".join(copied_table["rows"][0]) + " |\n"
    with pytest.raises(AssertionError):
        _no_second_evaluation(planted, adherence)
    _no_second_evaluation(pinning, adherence)


@_case("container-audit")
def _inv_container_audit(tmp_path: Path) -> None:
    frozen = tmp_path / "frozen"
    frozen.mkdir()
    derived = {name: derive(ROOT) for name, derive in DERIVATIONS.items()}
    for name, lines in derived.items():
        (frozen / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    _container_audit(ROOT, frozen)
    invented = dict(derived)
    invented["stores.txt"] = derived["stores.txt"] + ["invented-store"]
    with pytest.raises(AssertionError):
        _container_audit(ROOT, frozen, overrides=invented)
    _container_audit(ROOT, frozen)


@pytest.mark.parametrize("case", INVERSE_CASES)
def test_inverse_samples(case, tmp_path):
    case(tmp_path)