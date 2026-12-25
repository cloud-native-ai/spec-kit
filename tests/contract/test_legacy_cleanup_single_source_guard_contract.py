"""Contract guard: single-source legacy registry and production-surface scan (Feature 140 T008).

Parses the OBSOLETE-ASSET-REGISTRY region of src/specify_cli/__init__.py, pins the
closed domains/roster/layouts/digests/product roots, asserts no second
roster/digest/pattern/closed-set literal exists in the runtime production
surface, asserts the retired _OBSOLETE_CLAUDEIGNORE_SHA256 is gone, and carries
a mutation drill that operates only on a temporary copy.
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "src" / "specify_cli" / "__init__.py"
REGION_START = "# OBSOLETE-ASSET-REGISTRY:START"
REGION_END = "# OBSOLETE-ASSET-REGISTRY:END"

LEGACY_KINDS = (
    "removed-command",
    "removed-compat-symlink",
    "removed-ignore-file",
    "removed-rendered-agent",
    "removed-legacy-agent-symlink",
    "removed-unregistered-agent-render",
    "removed-compat-alias-file",
)
PRESERVE_REASONS = (
    "digest-mismatch",
    "manifest-hash-mismatch",
    "symlink-target-mismatch",
    "wrong-type",
    "unregistered-agent-slug",
)
ROSTER = (
    "knowledge-manager",
    "module-designer",
    "qa-engineer",
    "reporter",
    "requirements-analyst",
    "sdd-analysis-worker",
    "sdd-checklist-worker",
    "sdd-clarify-analyzer",
    "sdd-debt-fixer",
    "sdd-debt-governor",
    "sdd-executor",
    "sdd-implement-coordinator",
    "sdd-implement-executor",
    "sdd-observer",
    "sdd-plan-coordinator",
    "sdd-plan-executor",
    "sdd-requirement-analyzer",
    "sdd-review-coordinator",
    "sdd-review-executor",
    "sdd-stage-integrator",
    "sdd-stage-verifier",
    "sdd-task-coordinator",
    "sdd-task-executor",
    "skill-verifier",
    "structure-adjuster",
    "system-designer",
    "test-engineer",
    "ux-analyst",
)
AGENT_DIR_LAYOUTS = (
    (".claude/agents/", ".md"),
    (".github/agents/", ".agent.md"),
    (".opencode/agents/", ".md"),
)
CLAUDEIGNORE_DIGESTS = {
    "a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8",
    "b3f7e23d845c38f47a4fc92b62ce5393a7f86e72b85048e624c096ac608cdb55",
}
COPILOTIGNORE_DIGESTS = {
    "c6e084bf6a2e5959e86ccfd53adee5ad0376e2480743f5130ea3163247295590",
    "d8649c3f2027ba42c66152d1a8b673db018c1e79971be72952274cf518ff8c04",
}
ALL_DIGESTS = CLAUDEIGNORE_DIGESTS | COPILOTIGNORE_DIGESTS
AGENT_DIR_PATTERNS = {
    ".claude/agents/",
    ".github/agents/",
    ".opencode/agents/",
}
PRODUCT_ROOT_DIRS = (".claude", ".github", ".opencode")
INSTRUCTION_ALIAS_PATHS = {
    "CLAUDE.md",
    ".claude/project_rules.md",
    ".github/copilot-instructions.md",
    ".opencode/instructions.md",
}
RESERVED_CONSTANTS = (
    "_LEGACY_ASSET_KINDS",
    "_LEGACY_PRESERVE_REASONS",
    "_FRAMEWORK_AGENT_TEMPLATE_SLUGS",
    "_LEGACY_AGENT_DIR_LAYOUTS",
    "_LEGACY_RENDERED_AGENT_DIRS",
    "_OBSOLETE_IGNORE_SHA256",
    "_LEGACY_COMPAT_ALIAS_FILE_PATHS",
    "_LEGACY_PRODUCT_ROOT_DIRS",
)
OLD_CONSTANT = "_OBSOLETE_CLAUDEIGNORE_SHA256"
SOURCE_PIN_TOKENS = (
    "29cfe0f4b",
    "9c5b6398f",
    "a3052a81d",
    "67d96a5c7",
    ".specify/agents/templates",
)
PRODUCTION_ROOTS = (
    "src",
    "scripts",
    "shared",
    "templates",
    "skills",
    "agents",
    "seed",
    ".specify/scripts",
    ".specify/shared",
    ".specify/templates",
    ".specify/skills",
    ".specify/agents/templates",
)

# Declared legitimate non-registry uses of removed-product directory names:
# a tool-directory signal map and two scanner skip lists. They mix product
# roots with non-product entries, so they are not copies of the product-root
# closed set. Any collection composed solely of product-root literals is
# still reported here and everywhere else on the production surface.
LEGITIMATE_NON_REGISTRY_PRODUCT_ROOT_FILES = frozenset(
    {
        "scripts/python/history-utils.py",
        "scripts/python/scan-confirmation-gates.py",
        "scripts/python/scan-temp-usage.py",
    }
)


def _region_slices(text: str):
    start = text.find(REGION_START)
    if start < 0:
        raise AssertionError(f"missing {REGION_START!r} marker")
    end = text.find(REGION_END, start + len(REGION_START))
    if end < 0:
        raise AssertionError(f"missing {REGION_END!r} marker")
    region = text[start:end]
    outside = text[:start] + text[end + len(REGION_END):]
    return region, outside, start, end


def _top_level_assigned_names(tree: ast.AST):
    names = set()
    for node in getattr(tree, "body", []):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    names.add(target.id)
        elif isinstance(node, ast.AnnAssign):
            if isinstance(node.target, ast.Name):
                names.add(node.target.id)
    return names


def _source_violations(text: str):
    violations = []
    try:
        region, outside, _start, _end = _region_slices(text)
    except AssertionError as exc:
        return [str(exc)]

    try:
        region_tree = ast.parse(region)
    except SyntaxError as exc:
        return [f"registry region is not parseable Python: {exc}"]
    region_names = _top_level_assigned_names(region_tree)
    for name in RESERVED_CONSTANTS:
        if name not in region_names:
            violations.append(f"missing registry constant in region: {name}")
    if OLD_CONSTANT in region_names:
        violations.append(f"retired constant still defined in region: {OLD_CONSTANT}")

    namespace = {}
    try:
        exec(compile(region, "<OBSOLETE-ASSET-REGISTRY>", "exec"), namespace)
    except Exception as exc:  # noqa: BLE001 - violation reporting
        violations.append(f"registry region failed to evaluate: {type(exc).__name__}: {exc}")
        namespace = {}

    def _set_value(name):
        value = namespace.get(name)
        if value is None:
            return None
        return set(value)

    kinds = _set_value("_LEGACY_ASSET_KINDS")
    if kinds is not None:
        if len(kinds) != 7 or kinds != set(LEGACY_KINDS):
            violations.append(f"_LEGACY_ASSET_KINDS mismatch: {sorted(kinds)}")
    reasons = _set_value("_LEGACY_PRESERVE_REASONS")
    if reasons is not None:
        if len(reasons) != 5 or reasons != set(PRESERVE_REASONS):
            violations.append(f"_LEGACY_PRESERVE_REASONS mismatch: {sorted(reasons)}")
    roster = namespace.get("_FRAMEWORK_AGENT_TEMPLATE_SLUGS")
    if roster is not None:
        try:
            roster_tuple = tuple(roster)
        except TypeError:
            roster_tuple = None
        if roster_tuple != ROSTER:
            violations.append(
                f"_FRAMEWORK_AGENT_TEMPLATE_SLUGS mismatch (len={len(roster) if hasattr(roster, '__len__') else '?'})"
            )
    layouts = namespace.get("_LEGACY_AGENT_DIR_LAYOUTS")
    if layouts is not None:
        try:
            layout_set = {tuple(item) for item in layouts}
        except Exception:  # noqa: BLE001
            layout_set = None
        if layout_set != set(AGENT_DIR_LAYOUTS) or not hasattr(layouts, "__len__") or len(layouts) != 3:
            violations.append(f"_LEGACY_AGENT_DIR_LAYOUTS mismatch: {layouts!r}")
    ignore_map = namespace.get("_OBSOLETE_IGNORE_SHA256")
    if ignore_map is not None:
        if not isinstance(ignore_map, dict) or len(ignore_map) != 2:
            violations.append(f"_OBSOLETE_IGNORE_SHA256 must be a 2-family mapping: {ignore_map!r}")
        else:
            claude = None
            copilot = None
            for family, digests in ignore_map.items():
                family_text = str(family)
                normalized = set(digests)
                if "claudeignore" in family_text:
                    claude = normalized
                if "copilotignore" in family_text:
                    copilot = normalized
            if claude != CLAUDEIGNORE_DIGESTS:
                violations.append(
                    f"_OBSOLETE_IGNORE_SHA256 claudeignore family mismatch: {sorted(claude or [])}"
                )
            if copilot != COPILOTIGNORE_DIGESTS:
                violations.append(
                    f"_OBSOLETE_IGNORE_SHA256 copilotignore family mismatch: {sorted(copilot or [])}"
                )
    product_roots = _set_value("_LEGACY_PRODUCT_ROOT_DIRS")
    if product_roots is not None:
        if len(product_roots) != 3 or product_roots != set(PRODUCT_ROOT_DIRS):
            violations.append(f"_LEGACY_PRODUCT_ROOT_DIRS mismatch: {sorted(product_roots)}")
    if "_LEGACY_RENDERED_AGENT_DIRS" in namespace:
        rendered = {str(item) for item in namespace["_LEGACY_RENDERED_AGENT_DIRS"]}
        if rendered != AGENT_DIR_PATTERNS:
            violations.append(f"_LEGACY_RENDERED_AGENT_DIRS mismatch: {sorted(rendered)}")
    if "_LEGACY_COMPAT_ALIAS_FILE_PATHS" in namespace:
        alias_paths = {str(item) for item in namespace["_LEGACY_COMPAT_ALIAS_FILE_PATHS"]}
        if alias_paths != INSTRUCTION_ALIAS_PATHS:
            violations.append(
                f"_LEGACY_COMPAT_ALIAS_FILE_PATHS mismatch: {sorted(alias_paths)}"
            )
    for token in SOURCE_PIN_TOKENS:
        if token not in region:
            violations.append(f"registry region missing source comment token: {token}")

    try:
        outside_tree = ast.parse(outside)
    except SyntaxError as exc:
        violations.append(f"source outside registry region is not parseable Python: {exc}")
    else:
        violations.extend(
            _scan_python_tree(
                outside_tree,
                "src/specify_cli/__init__.py outside OBSOLETE-ASSET-REGISTRY",
            )
        )
        outside_assigned = set()
        for node in ast.walk(outside_tree):
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        outside_assigned.add(target.id)
            elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
                outside_assigned.add(node.target.id)
        for name in RESERVED_CONSTANTS:
            if name in outside_assigned:
                violations.append(
                    f"registry constant assigned outside authorized region: {name}"
                )
        for node in ast.walk(outside_tree):
            if isinstance(node, ast.Name) and node.id == OLD_CONSTANT:
                violations.append(f"retired constant referenced outside: {OLD_CONSTANT}")
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                if any(digest in node.value for digest in ALL_DIGESTS):
                    violations.append(
                        f"digest literal outside authorized region near line {getattr(node, 'lineno', '?')}"
                    )

    return violations


def _collection_values(node):
    values = []
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        elements = node.elts
    elif isinstance(node, ast.Dict):
        elements = [item for pair in zip(node.keys, node.values) for item in pair if item is not None]
    else:
        return values
    for element in elements:
        if isinstance(element, ast.Constant) and isinstance(element.value, str):
            values.append(element.value)
    return values


def _is_declared_non_registry_product_root_use(label: str, values) -> bool:
    normalized = label
    if label.startswith(".specify/scripts/") and (
        ROOT / label[len(".specify/"):]
    ).is_file():
        normalized = label[len(".specify/"):]
    return normalized in LEGITIMATE_NON_REGISTRY_PRODUCT_ROOT_FILES and not (
        set(values) <= set(PRODUCT_ROOT_DIRS)
    )


def _scan_python_tree(tree: ast.AST, label: str):
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.List, ast.Tuple, ast.Set, ast.Dict)):
            values = _collection_values(node)
            if not values:
                continue
            digest_hits = set(values) & ALL_DIGESTS
            if digest_hits:
                violations.append(f"digest literal in collection in {label}: {sorted(digest_hits)}")
            roster_hits = set(values) & set(ROSTER)
            if len(roster_hits) >= 2:
                violations.append(
                    f"second roster literal in {label}: {sorted(roster_hits)}"
                )
            kind_hits = set(values) & set(LEGACY_KINDS)
            if len(kind_hits) >= 2:
                violations.append(
                    f"second kind closed-set literal in {label}: {sorted(kind_hits)}"
                )
            reason_hits = set(values) & set(PRESERVE_REASONS)
            if len(reason_hits) >= 2:
                violations.append(
                    f"second reason closed-set literal in {label}: {sorted(reason_hits)}"
                )
            pattern_hits = set(values) & AGENT_DIR_PATTERNS
            if len(pattern_hits) >= 2:
                violations.append(
                    f"second agent-dir pattern literal in {label}: {sorted(pattern_hits)}"
                )
            if prod_roots := (set(values) & set(PRODUCT_ROOT_DIRS)):
                if len(prod_roots) >= 2 and not _is_declared_non_registry_product_root_use(
                    label, values
                ):
                    violations.append(
                        f"second product-root literal in {label}: {sorted(prod_roots)}"
                    )
    return violations


def _scan_json_structure(data, label: str):
    violations = []
    if isinstance(data, list):
        values = [item for item in data if isinstance(item, str)]
        if set(values) & ALL_DIGESTS:
            violations.append(f"digest literal in JSON list in {label}")
        if len(set(values) & set(ROSTER)) >= 2:
            violations.append(f"second roster literal in JSON list in {label}")
        if len(set(values) & set(LEGACY_KINDS)) >= 2:
            violations.append(f"second kind closed-set literal in JSON list in {label}")
        if len(set(values) & set(PRESERVE_REASONS)) >= 2:
            violations.append(f"second reason closed-set literal in JSON list in {label}")
        for item in data:
            violations.extend(_scan_json_structure(item, label))
    elif isinstance(data, dict):
        keys = [key for key in data if isinstance(key, str)]
        if set(keys) & ALL_DIGESTS or len(set(keys) & set(ROSTER)) >= 2:
            violations.append(f"second registry literal in JSON keys in {label}")
        for value in data.values():
            violations.extend(_scan_json_structure(value, label))
    return violations


def _scan_text_candidate(path: Path, text: str):
    violations = []
    for digest in ALL_DIGESTS:
        if digest in text:
            violations.append(f"digest literal in production file {path.relative_to(ROOT)}")
            break
    roster_hits = {slug for slug in ROSTER if slug in text}
    if len(roster_hits) >= 10:
        violations.append(
            f"second roster literal in production file {path.relative_to(ROOT)}: {len(roster_hits)} slugs"
        )
    return violations


def _production_violations(source_text: str | None = None, *, source_skip=True):
    if source_text is None:
        source_text = SOURCE.read_text(encoding="utf-8")
    violations = list(_source_violations(source_text))
    seen = set()
    for root_name in PRODUCTION_ROOTS:
        root = ROOT / root_name
        if not root.exists():
            continue
        for path in sorted(root.rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts:
                continue
            if path.suffix in (".pyc", ".pyo"):
                continue
            resolved = path.resolve()
            if source_skip and resolved == SOURCE.resolve():
                continue
            if resolved in seen:
                continue
            seen.add(resolved)
            rel = path.relative_to(ROOT).as_posix()
            if path.suffix == ".py":
                try:
                    tree = ast.parse(path.read_text(encoding="utf-8"))
                except (SyntaxError, UnicodeDecodeError):
                    continue
                violations.extend(_scan_python_tree(tree, rel))
            else:
                try:
                    text = path.read_text(encoding="utf-8", errors="ignore")
                except OSError:
                    continue
                violations.extend(_scan_text_candidate(path, text))
                if path.suffix == ".json":
                    try:
                        parsed = json.loads(text)
                    except ValueError:
                        parsed = None
                    if parsed is not None:
                        violations.extend(_scan_json_structure(parsed, rel))
    return violations


def _drop_slug_from_region(text: str, slug: str) -> str:
    region, outside, start, end = _region_slices(text)
    pattern = re.compile(r"""(["'])""" + re.escape(slug) + r"""\1\s*,?""")
    new_region, count = pattern.subn("", region, count=1)
    if count != 1:
        raise AssertionError(f"could not locate roster slug {slug!r} in registry region")
    return text[:start] + new_region + text[end:]


def test_registry_region_constants_and_source_pins():
    text = SOURCE.read_text(encoding="utf-8")
    violations = _source_violations(text)
    assert violations == [], "\n".join(violations)


def test_no_second_registry_literal_in_production_surface():
    text = SOURCE.read_text(encoding="utf-8")
    violations = _production_violations(text)
    assert violations == [], "\n".join(violations)


def test_mutation_drill_flips_red_and_restores_green(tmp_path: Path):
    original = SOURCE.read_text(encoding="utf-8")
    original_hash = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    temp_source = tmp_path / "specify_cli" / "__init__.py"
    temp_source.parent.mkdir(parents=True, exist_ok=True)
    temp_source.write_text(original, encoding="utf-8")

    assert _source_violations(temp_source.read_text(encoding="utf-8")) == []

    # inject a duplicate roster literal outside the authorized region -> red
    duplicate_roster = original + (
        '\n_DUPLICATE_ROSTER = ("reporter", "qa-engineer", "sdd-executor")\n'
    )
    temp_source.write_text(duplicate_roster, encoding="utf-8")
    violations = _source_violations(temp_source.read_text(encoding="utf-8"))
    assert any("second" in item or "roster" in item for item in violations), violations

    # inject a duplicate digest literal outside the region -> red
    duplicate_digest = original + (
        '\n_DUPLICATE_IGNORE = ("a2320c302b2de27e4a7af4e7e9bbace7c4c5b9673c4c60e48ade9cd2915d74f8",)\n'
    )
    temp_source.write_text(duplicate_digest, encoding="utf-8")
    violations = _source_violations(temp_source.read_text(encoding="utf-8"))
    assert any("digest" in item for item in violations), violations

    # inject a duplicate product-root closed set outside the region -> red
    duplicate_product_roots = original + (
        '\n_DUPLICATE_PRODUCT_ROOTS = (".claude", ".github", ".opencode")\n'
    )
    temp_source.write_text(duplicate_product_roots, encoding="utf-8")
    violations = _source_violations(temp_source.read_text(encoding="utf-8"))
    assert any("product-root" in item for item in violations), violations

    # the declared non-registry tool/skip lists stay exempt, but an exact
    # product-root closed-set copy inside those files still flips red
    synthetic_copy = ast.parse(
        '_COPIED_PRODUCT_ROOTS = (".claude", ".github", ".opencode")\n'
    )
    violations = _scan_python_tree(
        synthetic_copy, "scripts/python/history-utils.py"
    )
    assert any("product-root" in item for item in violations), violations

    # drop one roster slug from the authorized region -> red
    dropped = _drop_slug_from_region(original, "reporter")
    temp_source.write_text(dropped, encoding="utf-8")
    violations = _source_violations(temp_source.read_text(encoding="utf-8"))
    assert any("_FRAMEWORK_AGENT_TEMPLATE_SLUGS" in item for item in violations), violations

    # restore the copy -> green
    temp_source.write_text(original, encoding="utf-8")
    assert _source_violations(temp_source.read_text(encoding="utf-8")) == []
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == original_hash
