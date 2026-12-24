"""Contract guard — bounded merge of pure evidence/doc small packages (PA-08…PA-10).

Owner text: ``skills/external/sdd-loop-driver/references/decomposition-model.md``
§13 (merge whitelist, admissibility, merged package shape) and §15 (independent
verification). This module carries a self-contained, test-only deterministic
``merge_packages()`` reference model (no runtime script is added) and pins the
positive/negative merge fixtures, per-result-package verifier dispatch and the
E6 verdict fail-closed semantics.
"""
from __future__ import annotations

import copy
import json
import os
import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
MODEL_DOC = (
    REPO_ROOT
    / "skills"
    / "external"
    / "sdd-loop-driver"
    / "references"
    / "decomposition-model.md"
)

FORBIDDEN_PREFIXES = (
    "src/",
    "tests/",
    "templates/",
    "agents/",
    "skills/",
    "scripts/",
    "shared/",
    ".specify/shared/",
    ".specify/skills/",
    ".specify/agents/",
    ".specify/scripts/",
    ".specify/templates/",
)

FEATURE_SPEC_PATH = re.compile(r"^\.specify/specs/[^/]+/.+$")
E6_REQUIRED_FIELDS = (
    "schema_version",
    "wp_id",
    "stage",
    "stage_attempt",
    "wp_attempt",
    "verdict",
    "checks",
    "evidence_refs",
    "execution_id",
    "verified_at",
)
BANNED_CLIENT_PATTERNS = (
    re.compile(r"\b(?:req|requirement)\s+\d{3}\b", re.IGNORECASE),
    re.compile(r"\bFeature\s+\d{3}\b"),
    re.compile(r"\.specify/specs/\d{3}-"),
    re.compile(r"\.specify/features/\d{3}"),
)


def _is_int(value) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def normalize_path(path, repo_root=REPO_ROOT):
    """Repo-root-relative POSIX path with . / .. and symlinks resolved."""
    if not isinstance(path, str) or not path.strip():
        return None
    raw = path.strip().replace("\\", "/")
    if raw.startswith("/") or re.match(r"^[A-Za-z]:/", raw):
        return None
    root = Path(os.path.realpath(str(repo_root)))
    candidate = Path(os.path.realpath(str(root / raw)))
    try:
        relative = candidate.relative_to(root)
    except ValueError:
        return None
    normalized = relative.as_posix().rstrip("/")
    if normalized in ("", ".") or normalized.startswith("../"):
        return None
    return normalized


def normalized_intersect(left: str, right: str) -> bool:
    """File-level equality or directory-prefix containment either direction."""
    return (
        left == right
        or left.startswith(right + "/")
        or right.startswith(left + "/")
    )


def is_whitelisted_path(path, repo_root=REPO_ROOT) -> bool:
    normalized = normalize_path(path, repo_root)
    if normalized is None:
        return False
    for prefix in FORBIDDEN_PREFIXES:
        if normalized.startswith(prefix):
            return False
    if normalized.startswith("docs/"):
        return True
    return bool(FEATURE_SPEC_PATH.match(normalized))


def whitelist_blockers(package, repo_root=REPO_ROOT):
    blockers = []
    if package.get("kind") != "write":
        blockers.append("kind-not-write")
    owned = package.get("owned_paths")
    if not isinstance(owned, list) or not owned:
        blockers.append("owned-paths-empty")
        return blockers
    for path in owned:
        if not is_whitelisted_path(path, repo_root):
            blockers.append("outside-whitelist:%s" % path)
    return blockers


def _has_cycle(nodes, edges) -> bool:
    visiting = set()
    visited = set()

    def visit(node):
        if node in visited:
            return False
        if node in visiting:
            return True
        visiting.add(node)
        for target in edges.get(node, ()):
            if target in nodes and visit(target):
                return True
        visiting.remove(node)
        visited.add(node)
        return False

    return any(visit(node) for node in nodes)


def merged_bounds(members):
    units = {member["bounded_by"]["unit"] for member in members}
    counts = [member["bounded_by"]["count"] for member in members]
    turns = [member.get("max_turns") for member in members]
    if any(not _is_int(count) or count <= 0 for count in counts):
        return None, "unbounded"
    if len(units) != 1:
        return None, "unbounded"
    unit = next(iter(units))
    total = sum(counts)
    if unit == "tasks" and total > 8:
        return None, "unbounded"
    if unit == "clauses" and total > 40:
        return None, "unbounded"
    if any(not _is_int(turn) or not 1 <= turn <= 500 for turn in turns):
        return None, "unbounded"
    merged_turns = sum(turns)
    if not 1 <= merged_turns <= 500:
        return None, "unbounded"
    return {"unit": unit, "count": total}, None


def _graph_after_collapse(source, members):
    member_ids = {member["wp_id"] for member in members}
    known_ids = {package["wp_id"] for package in source}
    pending = "__pending_merge__"
    nodes = set()
    edges = {}
    for package in source:
        wp_id = package["wp_id"]
        node = pending if wp_id in member_ids else wp_id
        nodes.add(node)
        edges.setdefault(node, set())
        for dependency in package.get("depends_on", []):
            if dependency not in known_ids:
                continue
            target = pending if dependency in member_ids else dependency
            if target == node:
                continue
            edges[node].add(target)
    return nodes, edges


def _build_merged(members, repo_root=REPO_ROOT):
    ids = sorted(member["wp_id"] for member in members)
    member_ids = set(ids)
    bounded, _ = merged_bounds(members)
    assert bounded is not None
    owned = sorted(
        {
            normalize_path(path, repo_root)
            for member in members
            for path in member.get("owned_paths", [])
        }
    )
    required_outputs = sorted(
        {
            output
            for member in members
            for output in member.get("required_outputs", [])
        }
    )
    outputs = sorted(
        {output for member in members for output in member.get("outputs", [])}
    )
    depends_on = sorted(
        {
            dependency
            for member in members
            for dependency in member.get("depends_on", [])
            if dependency not in member_ids
        }
    )
    criteria = sorted(
        {
            criterion
            for member in members
            for criterion in member.get("acceptance_criteria", [])
        }
    )
    return {
        "wp_id": "merged-" + "-".join(ids),
        "kind": "write",
        "stage": members[0].get("stage", "implement"),
        "owned_paths": owned,
        "required_outputs": required_outputs,
        "outputs": outputs,
        "depends_on": depends_on,
        "bounded_by": bounded,
        "max_turns": sum(member["max_turns"] for member in members),
        "acceptance_criteria": criteria,
        "source_wp_ids": ids,
        "verifier_count": 1,
    }


def merge_packages(packages, repo_root=REPO_ROOT):
    """Deterministic test-only merge model (driver prompt logic reference)."""
    source = [copy.deepcopy(package) for package in packages]

    def unchanged(reason):
        result = []
        for package in sorted(source, key=lambda item: item["wp_id"]):
            clone = copy.deepcopy(package)
            clone["verifier_count"] = 1
            result.append(clone)
        return {
            "decision": "no-merge",
            "reasons": [reason],
            "packages": result,
            "groups": [[package["wp_id"]] for package in result],
            "source_package_count": len(source),
            "result_package_count": len(result),
            "verifier_dispatches": len(result),
        }

    if len(source) < 2:
        return unchanged("single-package")

    blockers = [
        blocker
        for package in source
        for blocker in whitelist_blockers(package, repo_root)
    ]
    if blockers:
        return unchanged("outside-whitelist")

    nodes = {package["wp_id"] for package in source}
    edges = {
        package["wp_id"]: {
            dep for dep in package.get("depends_on", []) if dep in nodes
        }
        for package in source
    }
    if _has_cycle(nodes, edges):
        return unchanged("cycle")

    groups = []
    rejected = []

    def group_admissible(members):
        bounded, reason = merged_bounds(members)
        if bounded is None:
            return False, reason
        collapsed_nodes, collapsed_edges = _graph_after_collapse(source, members)
        if _has_cycle(collapsed_nodes, collapsed_edges):
            return False, "cycle"
        return True, None

    for package in sorted(source, key=lambda item: item["wp_id"]):
        placed = False
        for group in groups:
            admissible, reason = group_admissible(group + [package])
            if admissible:
                group.append(package)
                placed = True
                break
            rejected.append(reason)
        if not placed:
            groups.append([package])

    result_packages = []
    for group in groups:
        if len(group) == 1:
            clone = copy.deepcopy(group[0])
            clone["verifier_count"] = 1
            result_packages.append(clone)
        else:
            result_packages.append(_build_merged(group, repo_root))

    merged = len(result_packages) < len(source)
    reasons = sorted(set(reason for reason in rejected if reason))
    if not merged and not reasons:
        reasons = ["unbounded"]
    return {
        "decision": "merge" if merged else "no-merge",
        "reasons": reasons,
        "packages": result_packages,
        "groups": sorted(
            sorted(member["wp_id"] for member in group) for group in groups
        ),
        "source_package_count": len(source),
        "result_package_count": len(result_packages),
        "verifier_dispatches": len(result_packages),
    }


def make_e6_verdict(package, verdict="pass"):
    evidence_ref = ".specify/specs/example-feature/test-evidence/e6-evidence.txt"
    checks = [
        {
            "id": criterion,
            "kind": "acceptance",
            "command": "targeted guard",
            "result": verdict,
            "evidence_ref": evidence_ref,
        }
        for criterion in package["acceptance_criteria"]
    ]
    return {
        "schema_version": 1,
        "wp_id": package["wp_id"],
        "stage": package.get("stage", "implement"),
        "stage_attempt": package.get("stage_attempt", 1),
        "wp_attempt": package.get("wp_attempt", 1),
        "verdict": verdict,
        "checks": checks,
        "evidence_refs": [evidence_ref],
        "execution_id": "exec-verify-%s" % package["wp_id"],
        "verified_at": "2026-01-01T00:00:00Z",
    }


def _load_verdict(source):
    if source is None:
        return None, "missing"
    if isinstance(source, dict):
        return source, None
    if isinstance(source, (str, Path)):
        path = Path(source)
        if not path.exists():
            return None, "missing"
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None, "unreadable"
        try:
            payload = json.loads(text)
        except (ValueError, TypeError):
            return None, "malformed"
        if not isinstance(payload, dict):
            return None, "malformed"
        return payload, None
    return None, "malformed"


def judge_verdict(package, source):
    payload, error = _load_verdict(source)
    if error is not None:
        return {"verdict": "fail", "reason": error, "dependent": "blocked"}
    if any(field not in payload for field in E6_REQUIRED_FIELDS):
        return {"verdict": "fail", "reason": "malformed", "dependent": "blocked"}
    checks = payload["checks"]
    evidence_refs = payload["evidence_refs"]
    if (
        not isinstance(checks, list)
        or not checks
        or not isinstance(evidence_refs, list)
        or not evidence_refs
        or not all(isinstance(ref, str) and ref for ref in evidence_refs)
    ):
        return {"verdict": "fail", "reason": "malformed", "dependent": "blocked"}
    if payload["wp_id"] != package["wp_id"]:
        return {"verdict": "fail", "reason": "ambiguous", "dependent": "blocked"}
    if payload["verdict"] not in ("pass", "fail"):
        return {"verdict": "fail", "reason": "ambiguous", "dependent": "blocked"}
    seen = []
    for check in checks:
        if not isinstance(check, dict):
            return {"verdict": "fail", "reason": "malformed", "dependent": "blocked"}
        if not all(
            key in check
            for key in ("id", "kind", "command", "result", "evidence_ref")
        ):
            return {"verdict": "fail", "reason": "malformed", "dependent": "blocked"}
        if check["result"] not in ("pass", "fail"):
            return {"verdict": "fail", "reason": "ambiguous", "dependent": "blocked"}
        if check["evidence_ref"] not in evidence_refs:
            return {"verdict": "fail", "reason": "malformed", "dependent": "blocked"}
        seen.append(check["id"])
    if len(seen) != len(set(seen)):
        return {"verdict": "fail", "reason": "ambiguous", "dependent": "blocked"}
    if set(seen) != set(package["acceptance_criteria"]):
        return {"verdict": "fail", "reason": "malformed", "dependent": "blocked"}
    if payload["verdict"] == "pass" and any(
        check["result"] == "fail" for check in checks
    ):
        return {"verdict": "fail", "reason": "ambiguous", "dependent": "blocked"}
    if payload["verdict"] == "pass":
        return {"verdict": "pass", "reason": "verified", "dependent": "unlocked"}
    return {"verdict": "fail", "reason": "fail", "dependent": "blocked"}


def dependency_unlocked(package, verified_ids) -> bool:
    return all(dep in verified_ids for dep in package.get("depends_on", []))


def _doc_package(wp_id, **overrides):
    package = {
        "wp_id": wp_id,
        "kind": "write",
        "stage": "implement",
        "owned_paths": [".specify/specs/example-feature/%s.md" % wp_id],
        "required_outputs": [".specify/specs/example-feature/%s.md" % wp_id],
        "outputs": [".specify/specs/example-feature/%s.md" % wp_id],
        "depends_on": [],
        "bounded_by": {"unit": "tasks", "count": 2},
        "max_turns": 100,
        "acceptance_criteria": ["AC-%s" % wp_id],
    }
    package.update(overrides)
    return package


def _three_doc_packages():
    return [
        _doc_package(
            "impl-wp01",
            owned_paths=[".specify/specs/example-feature/a.md"],
            outputs=[".specify/specs/example-feature/a.md"],
            required_outputs=[".specify/specs/example-feature/a.md"],
            bounded_by={"unit": "tasks", "count": 2},
            max_turns=100,
            acceptance_criteria=["AC-1", "AC-2"],
        ),
        _doc_package(
            "impl-wp02",
            owned_paths=[".specify/specs/example-feature/./notes/../b.md"],
            outputs=[".specify/specs/example-feature/b.md"],
            required_outputs=[".specify/specs/example-feature/b.md"],
            depends_on=["impl-wp01"],
            bounded_by={"unit": "tasks", "count": 3},
            max_turns=150,
            acceptance_criteria=["AC-3"],
        ),
        _doc_package(
            "impl-wp03",
            owned_paths=["docs/guide/c.md"],
            outputs=["docs/guide/c.md"],
            required_outputs=["docs/guide/c.md"],
            depends_on=["impl-wp01", "external-pkg"],
            bounded_by={"unit": "tasks", "count": 1},
            max_turns=100,
            acceptance_criteria=["AC-4", "AC-5"],
        ),
    ]


def _section(text, number):
    marker = "## %d." % number
    assert marker in text, "decomposition-model.md missing section %d" % number
    return text.split(marker, 1)[1].split("\n## ", 1)[0]


def test_pa10_three_pure_evidence_doc_packages_merge_into_one_bounded_package():
    result = merge_packages(_three_doc_packages())
    assert result["decision"] == "merge", result
    assert result["groups"] == [["impl-wp01", "impl-wp02", "impl-wp03"]]
    assert result["source_package_count"] == 3
    assert result["result_package_count"] == 1
    assert len(result["packages"]) == 1
    merged = result["packages"][0]
    assert merged["wp_id"] == "merged-impl-wp01-impl-wp02-impl-wp03"
    assert merged["source_wp_ids"] == ["impl-wp01", "impl-wp02", "impl-wp03"]
    assert merged["required_outputs"] == [
        ".specify/specs/example-feature/a.md",
        ".specify/specs/example-feature/b.md",
        "docs/guide/c.md",
    ]
    assert merged["outputs"] == [
        ".specify/specs/example-feature/a.md",
        ".specify/specs/example-feature/b.md",
        "docs/guide/c.md",
    ]
    assert merged["owned_paths"] == [
        ".specify/specs/example-feature/a.md",
        ".specify/specs/example-feature/b.md",
        "docs/guide/c.md",
    ]
    assert merged["depends_on"] == ["external-pkg"]
    assert merged["bounded_by"] == {"unit": "tasks", "count": 6}
    assert merged["max_turns"] == 350
    assert merged["acceptance_criteria"] == [
        "AC-1", "AC-2", "AC-3", "AC-4", "AC-5",
    ]
    assert merged["verifier_count"] == 1
    assert result["verifier_dispatches"] == 1
    assert result["verifier_dispatches"] < result["source_package_count"]


def test_pa10_one_fresh_verifier_per_result_package_and_full_e6_verdict():
    merged = merge_packages(_three_doc_packages())["packages"][0]
    assert merged["verifier_count"] == 1
    verdict = make_e6_verdict(merged)
    assert set(check["id"] for check in verdict["checks"]) == {
        "AC-1", "AC-2", "AC-3", "AC-4", "AC-5",
    }
    assert verdict["evidence_refs"]
    assert all(check["evidence_ref"] in verdict["evidence_refs"] for check in verdict["checks"])
    outcome = judge_verdict(merged, verdict)
    assert outcome == {
        "verdict": "pass", "reason": "verified", "dependent": "unlocked",
    }
    dependent = _doc_package(
        "impl-wp04",
        owned_paths=["docs/dependent.md"],
        depends_on=[merged["wp_id"]],
    )
    verified = {merged["wp_id"]} if outcome["verdict"] == "pass" else set()
    assert dependency_unlocked(dependent, verified) is True
    assert dependency_unlocked(dependent, set()) is False


def test_pa10_deterministic_greedy_grouping_and_permutation_invariance():
    packages = [
        _doc_package(
            "impl-wp%02d" % index,
            owned_paths=["docs/part-%d.md" % index],
            outputs=["docs/part-%d.md" % index],
            required_outputs=["docs/part-%d.md" % index],
            bounded_by={"unit": "tasks", "count": 4},
            max_turns=100,
            acceptance_criteria=["AC-%d" % index],
        )
        for index in (1, 2, 3)
    ]
    result = merge_packages(packages)
    assert result["decision"] == "merge"
    assert result["groups"] == [["impl-wp01", "impl-wp02"], ["impl-wp03"]]
    assert result["result_package_count"] == 2
    assert result["verifier_dispatches"] == 2
    first = result["packages"][0]
    second = result["packages"][1]
    assert first["source_wp_ids"] == ["impl-wp01", "impl-wp02"]
    assert first["bounded_by"] == {"unit": "tasks", "count": 8}
    assert second["wp_id"] == "impl-wp03"
    assert second.get("source_wp_ids", [second["wp_id"]]) == ["impl-wp03"]
    assert second["bounded_by"] == {"unit": "tasks", "count": 4}
    permuted = merge_packages(list(reversed(packages)))
    assert permuted["groups"] == result["groups"]
    assert [package["wp_id"] for package in permuted["packages"]] == [
        package["wp_id"] for package in result["packages"]
    ]
    assert [package["outputs"] for package in permuted["packages"]] == [
        package["outputs"] for package in result["packages"]
    ]


@pytest.mark.parametrize(
    "forbidden",
    [
        "src/module.py",
        "tests/contract/test_x.py",
        "templates/foo.md",
        "agents/foo.agent.md",
        "skills/external/x/SKILL.md",
        "scripts/bash/x.sh",
        "shared/guidelines/x.md",
        ".specify/shared/guidelines/x.md",
        ".specify/skills/x/SKILL.md",
        ".specify/agents/x.md",
        ".specify/scripts/python/x.py",
        ".specify/templates/x.md",
        ".specify/specs/example-feature/../../skills/x/SKILL.md",
    ],
)
def test_pa10_whitelist_rejects_forbidden_write_paths(forbidden):
    packages = _three_doc_packages()
    packages[1]["owned_paths"] = [forbidden]
    result = merge_packages(packages)
    assert result["decision"] == "no-merge", forbidden
    assert "outside-whitelist" in result["reasons"]
    assert result["result_package_count"] == 3
    assert result["verifier_dispatches"] == 3
    assert sorted(package["wp_id"] for package in result["packages"]) == [
        "impl-wp01", "impl-wp02", "impl-wp03",
    ]


def test_pa10_non_write_package_is_not_merged():
    packages = _three_doc_packages()
    packages[0] = _doc_package("impl-wp01", kind="read-only")
    result = merge_packages(packages)
    assert result["decision"] == "no-merge"
    assert "outside-whitelist" in result["reasons"]
    assert result["result_package_count"] == 3


def test_pa10_symlink_escaping_whitelist_is_not_merged(tmp_path):
    repo = tmp_path / "repo"
    (repo / "skills" / "external").mkdir(parents=True)
    (repo / "docs").mkdir(parents=True)
    (repo / "skills" / "external" / "x.md").write_text("escaped\n", encoding="utf-8")
    spec_dir = repo / ".specify" / "specs" / "example-feature"
    spec_dir.mkdir(parents=True)
    (spec_dir / "link.md").symlink_to(repo / "skills" / "external" / "x.md")
    (repo / "docs" / "safe.md").write_text("safe\n", encoding="utf-8")

    packages = [
        _doc_package(
            "impl-wp01",
            owned_paths=[".specify/specs/example-feature/link.md"],
            outputs=[".specify/specs/example-feature/link.md"],
            required_outputs=[".specify/specs/example-feature/link.md"],
        ),
        _doc_package(
            "impl-wp02",
            owned_paths=["docs/safe.md"],
            outputs=["docs/safe.md"],
            required_outputs=["docs/safe.md"],
        ),
    ]
    assert normalize_path(".specify/specs/example-feature/link.md", repo) == "skills/external/x.md"
    result = merge_packages(packages, repo_root=repo)
    assert result["decision"] == "no-merge"
    assert "outside-whitelist" in result["reasons"]
    assert result["result_package_count"] == 2


def test_pa10_normalized_paths_intersect_on_equality_or_containment():
    assert normalized_intersect("docs/a.md", "docs/a.md")
    assert normalized_intersect("docs/a.md", "docs/a.md/child")
    assert normalized_intersect("docs/a.md/child", "docs/a.md")
    assert not normalized_intersect("docs/a.md", "docs/ab.md")


@pytest.mark.parametrize(
    "overrides_a,overrides_b,reason",
    [
        ({"bounded_by": {"unit": "tasks", "count": 5}},
         {"bounded_by": {"unit": "tasks", "count": 4}}, "unbounded"),
        ({"bounded_by": {"unit": "clauses", "count": 25}},
         {"bounded_by": {"unit": "clauses", "count": 20}}, "unbounded"),
        ({"bounded_by": {"unit": "clauses", "count": 0}},
         {"bounded_by": {"unit": "clauses", "count": 1}}, "unbounded"),
        ({"max_turns": 300}, {"max_turns": 300}, "unbounded"),
        ({"max_turns": 0}, {"max_turns": 10}, "unbounded"),
        ({"max_turns": 501}, {"max_turns": 10}, "unbounded"),
    ],
)
def test_pa10_bounded_overflow_or_turn_out_of_range_is_not_merged(
    overrides_a, overrides_b, reason
):
    packages = [
        _doc_package(
            "impl-wp01",
            owned_paths=["docs/a.md"],
            outputs=["docs/a.md"],
            required_outputs=["docs/a.md"],
            **overrides_a,
        ),
        _doc_package(
            "impl-wp02",
            owned_paths=["docs/b.md"],
            outputs=["docs/b.md"],
            required_outputs=["docs/b.md"],
            **overrides_b,
        ),
    ]
    result = merge_packages(packages)
    assert result["decision"] == "no-merge"
    assert reason in result["reasons"]
    assert result["result_package_count"] == 2
    assert result["verifier_dispatches"] == 2


def test_pa10_dependency_cycle_is_not_merged():
    packages = [
        _doc_package(
            "impl-wp01",
            owned_paths=["docs/a.md"],
            outputs=["docs/a.md"],
            required_outputs=["docs/a.md"],
            depends_on=["impl-wp02"],
        ),
        _doc_package(
            "impl-wp02",
            owned_paths=["docs/b.md"],
            outputs=["docs/b.md"],
            required_outputs=["docs/b.md"],
            depends_on=["impl-wp01"],
        ),
    ]
    result = merge_packages(packages)
    assert result["decision"] == "no-merge"
    assert "cycle" in result["reasons"]
    assert result["result_package_count"] == 2


def test_pa10_merge_introduced_cycle_rejects_the_cyclic_group():
    packages = [
        _doc_package(
            "wp-a",
            owned_paths=["docs/a.md"],
            outputs=["docs/a.md"],
            required_outputs=["docs/a.md"],
            depends_on=["wp-x"],
        ),
        _doc_package(
            "wp-b",
            owned_paths=["docs/b.md"],
            outputs=["docs/b.md"],
            required_outputs=["docs/b.md"],
        ),
        _doc_package(
            "wp-x",
            owned_paths=["docs/x.md"],
            outputs=["docs/x.md"],
            required_outputs=["docs/x.md"],
            depends_on=["wp-b"],
        ),
    ]
    result = merge_packages(packages)
    assert result["decision"] == "merge"
    assert "cycle" in result["reasons"]
    assert result["groups"] == [["wp-a", "wp-x"], ["wp-b"]]
    assert result["result_package_count"] == 2
    for package in result["packages"]:
        sources = package.get("source_wp_ids", [package["wp_id"]])
        assert not ({"wp-a", "wp-b"} <= set(sources))
    merged = result["packages"][0]
    assert merged["depends_on"] == ["wp-b"]


def test_pa10_missing_unreadable_malformed_ambiguous_verdict_fails_and_blocks(tmp_path):
    merged = merge_packages(_three_doc_packages())["packages"][0]
    dependent = _doc_package(
        "impl-wp04",
        owned_paths=["docs/dependent.md"],
        depends_on=[merged["wp_id"]],
    )
    assert dependency_unlocked(dependent, set()) is False

    missing_file = tmp_path / "absent-verdict.json"
    unreadable_path = tmp_path / "unreadable-verdict.json"
    unreadable_path.mkdir()
    malformed_json = tmp_path / "malformed-verdict.json"
    malformed_json.write_text("{not json", encoding="utf-8")
    malformed_shape = tmp_path / "malformed-shape.json"
    malformed_shape.write_text(json.dumps(["not", "a", "dict"]), encoding="utf-8")

    valid = make_e6_verdict(merged)
    missing_fields = copy.deepcopy(valid)
    missing_fields.pop("evidence_refs")
    incomplete = copy.deepcopy(valid)
    incomplete["checks"] = incomplete["checks"][:-1]
    wrong_wp = copy.deepcopy(valid)
    wrong_wp["wp_id"] = "impl-wp999"
    bad_verdict_value = copy.deepcopy(valid)
    bad_verdict_value["verdict"] = "maybe"
    conflicting = copy.deepcopy(valid)
    conflicting["checks"][0]["result"] = "fail"
    bad_check_result = copy.deepcopy(valid)
    bad_check_result["checks"][0]["result"] = "unknown"
    duplicate_check = copy.deepcopy(valid)
    duplicate_check["checks"].append(copy.deepcopy(duplicate_check["checks"][0]))

    cases = [
        (None, "missing"),
        (missing_file, "missing"),
        (unreadable_path, "unreadable"),
        (malformed_json, "malformed"),
        (malformed_shape, "malformed"),
        (missing_fields, "malformed"),
        (incomplete, "malformed"),
        (wrong_wp, "ambiguous"),
        (bad_verdict_value, "ambiguous"),
        (conflicting, "ambiguous"),
        (bad_check_result, "ambiguous"),
        (duplicate_check, "ambiguous"),
    ]
    for source, expected_reason in cases:
        outcome = judge_verdict(merged, source)
        assert outcome["verdict"] == "fail", (expected_reason, outcome)
        assert outcome["reason"] == expected_reason, (expected_reason, outcome)
        assert outcome["dependent"] == "blocked"
        assert dependency_unlocked(dependent, set()) is False

    failed_verdict = make_e6_verdict(merged, verdict="fail")
    outcome = judge_verdict(merged, failed_verdict)
    assert outcome == {"verdict": "fail", "reason": "fail", "dependent": "blocked"}
    assert dependency_unlocked(dependent, set()) is False

    passing = judge_verdict(merged, valid)
    assert passing["verdict"] == "pass"
    assert dependency_unlocked(dependent, {merged["wp_id"]}) is True


def test_pa10_owner_section13_and_section15_carry_merge_and_verifier_rules():
    text = MODEL_DOC.read_text(encoding="utf-8")
    section13 = _section(text, 13)
    section15 = _section(text, 15)
    section13_tokens = (
        "Pure evidence/doc small-package merge",
        "kind=write",
        ".specify/specs/<feature-spec-dir>/",
        "docs/",
        "src/",
        "tests/",
        "templates/",
        "agents/",
        "skills/",
        "scripts/",
        "shared/",
        ".specify/{shared,skills,agents,scripts,templates}/",
        "WG-09",
        "`tasks` ≤8",
        "`clauses` ≤40",
        "`max_turns`",
        "1..500",
        "no dependency cycle",
        "required_outputs",
        "outputs",
        "owned_paths",
        "depends_on",
        "internal",
        "normalized",
        "realpath",
        "exactly one independent fresh-context verifier",
        "E6 verdict",
        "fail",
        "section 15",
    )
    for token in section13_tokens:
        assert token in section13, "section 13 missing merge rule token: %s" % token
    section15_tokens = (
        "bounded merge",
        "exactly one",
        "fresh-context",
        "E6",
        "evidence_refs",
        "unmerged packages",
        "fail",
    )
    for token in section15_tokens:
        assert token in section15, "section 15 missing verifier token: %s" % token
    for pattern in BANNED_CLIENT_PATTERNS:
        assert not pattern.search(section13), (
            "section 13 merge rules must stay client-neutral: %s"
            % pattern.pattern
        )
