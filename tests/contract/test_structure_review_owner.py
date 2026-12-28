"""Contract guard for the pre-action structure review owner document (feature 131).

Contracts: ``contracts/owner-and-declarations.contract.md`` C-01 / C-04 / C-05 / C-07
(and the FR-021 / FR-005 boundary slices those clauses cite). The guard is deliberately
red-first on the implement-entry tree: the owner document, its mirror and the engine do
not exist yet, so every missing-subject assertion below fails naming the absent file.

Boundary assertions compare the cited integration owners against the implement-entry
baseline commit (``git cat-file blob <baseline>:<path>``), never against a moving HEAD.
"""
from __future__ import annotations

import difflib
import re
import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

REPO_ROOT = Path(__file__).resolve().parents[2]
OWNER_REL = "shared/definitions/pre-action-structure-review-definitions.md"
OWNER = REPO_ROOT / OWNER_REL
OWNER_MIRROR = REPO_ROOT / ".specify" / OWNER_REL
FACT_REL = "shared/declarations/facts/pre-action-structure-review.yaml"
FACT = REPO_ROOT / FACT_REL
FACT_MIRROR = REPO_ROOT / ".specify" / FACT_REL
ENGINE_REL = "scripts/python/structure-review-check.py"
ENGINE = REPO_ROOT / ENGINE_REL

#: Implement-entry baseline commit (captured before the first implement task; SC-010 referent).
BASELINE_SHA = "c2e22442c1e101251231015d59c2580d1536c52e"

FIXED_SECTIONS = (
    "## Ownership",
    "## Concept and purpose",
    "## The gate and its one-shot rule",
    "## Classification",
    "## Execution graph",
    "## Degree bound",
    "## Non-decomposable mapping",
    "## Recording obligations",
    "## Degradation",
    "## Boundaries",
)

CLASS_TOKENS = ("must-not-decompose", "trivial", "decomposable", "standard")

INTEGRATION_OWNERS = (
    "shared/definitions/subagent-definitions.md",
    "shared/declarations/facts/concurrency-class.yaml",
    "shared/declarations/facts/serial-reason.yaml",
    "shared/declarations/facts/effective-concurrency.yaml",
    "shared/declarations/facts/concurrency-slot-and-reserve.yaml",
    "shared/declarations/facts/concurrency-contract.yaml",
    "shared/guidelines/task-complexity-rubric.md",
    "shared/guidelines/confirmation-gates.md",
    "shared/definitions/flow-class-definitions.md",
)

INTEGRATION_PATHS = (
    INTEGRATION_OWNERS
    + tuple(".specify/" + path for path in INTEGRATION_OWNERS)
    + (
        "scripts/python/concurrency-check.py",
        ".specify/scripts/python/concurrency-check.py",
    )
)

#: 2026-12-21 (Feature 134 T034 / A-08 / C-30/C-40): one declared incremental update
#: to an integration owner — exactly one added non-empty line starting with
#: ``DECLARED_INTEGRATION_OWNER_ADDED_PREFIX``; the three original anti-nesting bans
#: stay verbatim, the mirror is synced, disclosed in 3195f8d93 and review-repair-r1.
#: Every other integration owner path stays under the strict byte-equality leg.
DECLARED_INTEGRATION_OWNER_UPDATES = {
    "shared/definitions/subagent-definitions.md": (
        "2026-12-21 Feature 134 T034 / A-08 / C-30/C-40: appends exactly one line "
        "'Bounded allowance (A-08): ...' under § Dispatch-Time Governance Obligation; "
        "the original three bans stay verbatim; mirror synced; disclosed in 3195f8d93 "
        "and review-repair-r1"
    ),
    "shared/definitions/flow-class-definitions.md": (
        "2026-12-28 remediation: draw-diagram skill migrated out of the repository "
        "(9676c0893), removing its single flow-class row"
    ),
}
DECLARED_INTEGRATION_OWNER_ADDED_PREFIX = "Bounded allowance (A-08):"
#: 2026-12-28 remediation: one declared removal from an integration owner, caused by
#: the draw-diagram skill migration (9676c0893); every other baseline line stays intact.
DECLARED_INTEGRATION_OWNER_REMOVALS = {
    "shared/definitions/flow-class-definitions.md": (
        "| skill:draw-diagram | execution | behavior-oracle |  | 交付图源与渲染产物；以渲染结果与结构判定 |",
    ),
}

AMBIENT_PATHS = (
    ".specify/instructions.md",
    "templates/instructions-template.md",
    "scripts/bash/generate-instructions.sh",
)

#: Post-merge ambient baseline: Feature 130 (MIEB) adds one ambient section and raises the
#: instructions budget (43008 -> 45056), so these three surfaces are pinned against the
#: merged tree instead of the pre-merge implement-entry baseline. 138 Agent Support
#: Rebalance updated the ambient instructions surfaces; baseline advanced to closure-repair
#: commit R1 (de8684e561ba175ab33b2cce5b1456b9e4e5ddf9, two-commit pin advance).
AMBIENT_BASELINE_SHA = "de8684e561ba175ab33b2cce5b1456b9e4e5ddf9"

#: Feature 130's two declared MIEB owner artifacts under shared/ (the MIEB owner now exists).
MIEB_OWNER_ARTIFACTS = frozenset(
    (
        "shared/definitions/mieb-definitions.md",
        "shared/declarations/facts/mieb-activation.yaml",
    )
)

#: Declared domain member literals the owner document MUST NOT copy (C-01: pointer, not restatement).
#: Class tokens are exempt because the fixed Classification subsection headings spell them; the
#: fact entry itself is the domain owner's only home for these literals.
DOMAIN_LITERALS_NOT_TO_COPY = (
    "not-independently-verifiable",
    "coordination-cost-not-met",
    "beyond-unit-ceiling",
    "write-domain-intersects",
    "trivial-tier-anti-fragmentation",
    "single-writer",
    "fixed-order",
    "atomic-acceptance",
    "no-legal-carrier",
    "scope-change",
    "admitted-units-change",
    "facts-missing",
    "facts-unreadable",
    "facts-out-of-domain",
    "input-missing",
    "input-out-of-domain",
    "record-missing",
    "record-unreadable",
    "block-missing",
    "block-unreadable",
    "block-field-unexpected",
    "write-isolation",
    "permission-boundary",
    "verification-independence",
    "elapsed-time",
    "token-consumption",
    "named-metric",
    "0.25",
)

#: Distinctive tokens scanned across the non-spec ``shared/`` tree for a second declaration.
SECOND_DECLARATION_TOKENS = (
    "must-not-decompose",
    "trivial-tier-anti-fragmentation",
    "beyond-unit-ceiling",
    "not-independently-verifiable",
    "coordination-cost-not-met",
    "write-domain-intersects",
    "deciding_shape",
    "deciding_shape_present_when",
    "superseded_graph_digest",
    "admitted-units-change",
    "scope-change",
    "write-isolation",
    "permission-boundary",
    "verification-independence",
    "elapsed-time",
    "named-metric",
    "single-writer",
    "fixed-order",
    "atomic-acceptance",
    "no-legal-carrier",
)


def _require_file(path: Path) -> Path:
    assert path.is_file(), (
        "missing subject: %s is not present on this tree"
        % path.relative_to(REPO_ROOT).as_posix()
    )
    return path


def _owner_text() -> str:
    return _require_file(OWNER).read_text(encoding="utf-8")


def _baseline_blob(rel: str, sha: str = BASELINE_SHA) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "cat-file", "blob", "%s:%s" % (sha, rel)],
        capture_output=True,
    )
    assert proc.returncode == 0, (
        "baseline blob unreadable: %s:%s (%s)"
        % (sha, rel, proc.stderr.decode("utf-8", "replace"))
    )
    return proc.stdout


def _section(text: str, heading: str) -> str:
    tail = text.split(heading, 1)[1]
    return tail.split("\n## ", 1)[0]


# ---------------------------------------------------------------------------
# C-01 — owner document exists at both trees and declares ownership
# ---------------------------------------------------------------------------
def test_owner_source_and_mirror_exist_and_are_byte_identical():
    source = _require_file(OWNER)
    mirror = _require_file(OWNER_MIRROR)
    assert source.read_bytes() == mirror.read_bytes(), (
        "owner mirror differs from the framework source: %s != %s"
        % (OWNER_REL, OWNER_MIRROR.relative_to(REPO_ROOT).as_posix())
    )


def test_owner_document_declares_ownership_and_the_fixed_section_shape():
    text = _owner_text()
    positions = []
    for heading in FIXED_SECTIONS:
        assert re.search(r"(?m)^%s\s*$" % re.escape(heading), text), (
            "owner document lacks fixed section heading %r (C-01)" % heading
        )
        positions.append(text.index(heading))
    assert positions == sorted(positions), (
        "owner document fixed sections must appear in the contract order: %r" % (FIXED_SECTIONS,)
    )
    assert "No other document defines these meanings" in text, (
        "owner document must carry the single-owner sentence (C-01)"
    )
    ownership = _section(text, "## Ownership").lower()
    assert "owner" in ownership, "the Ownership section must state the ownership explicitly (C-01)"
    for meaning in ("gate", "classification", "graph", "degree", "mapping",
                    "recording", "degradation", "boundar"):
        assert meaning in ownership, (
            "the Ownership section must enumerate the owned meanings; %r missing (C-01)" % meaning
        )


def test_classification_section_has_four_class_subsections_with_criterion_and_evidence():
    text = _owner_text()
    classification = _section(text, "## Classification")
    parts = re.split(r"(?m)^###\s+(\S+)\s*$", classification)
    bodies = {parts[i].strip(): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    found_order = [parts[i].strip() for i in range(1, len(parts) - 1, 2)]
    assert found_order == list(CLASS_TOKENS), (
        "Classification must carry exactly the four contract class subsections in order; got %r"
        % (found_order,)
    )
    for token in CLASS_TOKENS:
        body = bodies[token]
        assert re.search(r"criterion", body, re.IGNORECASE), (
            "### %s must state its Criterion line (C-01)" % token
        )
        assert re.search(r"required\s+evidence", body, re.IGNORECASE), (
            "### %s must state its Required evidence line (C-01)" % token
        )


# ---------------------------------------------------------------------------
# C-01 / C-04 — pointer-only references, zero restatement, no second declaration
# ---------------------------------------------------------------------------
def test_owner_points_to_the_facts_entry_and_integration_owners_without_restating_domains():
    text = _owner_text()
    assert FACT_REL in text, (
        "owner document must reference the machine-read facts entry by pointer: %s (C-01)" % FACT_REL
    )
    for path in INTEGRATION_OWNERS:
        assert path in text, (
            "owner document must reference the integration owner by path: %s (C-04)" % path
        )
    assert "The Concurrency Obligation" in text, (
        "owner document must point at the shared one-shot pre-action assessment section (C-04)"
    )
    assert "Pre-action assessment" in text, (
        "owner document must point at the Pre-action assessment paragraph (C-04)"
    )
    copied = [literal for literal in DOMAIN_LITERALS_NOT_TO_COPY if literal in text]
    assert not copied, (
        "owner document copies declared domain literals instead of pointing at the facts entry: %r"
        % (copied,)
    )


def test_non_spec_shared_tree_has_no_second_declaration_of_class_refusal_or_boundary_sets():
    _require_file(OWNER)
    _require_file(FACT)
    owned = {OWNER.resolve(), FACT.resolve()}
    hits = []
    for path in sorted((REPO_ROOT / "shared").rglob("*")):
        if not path.is_file() or path.resolve() in owned:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for token in SECOND_DECLARATION_TOKENS:
            if token in text:
                hits.append("%s: %s" % (path.relative_to(REPO_ROOT).as_posix(), token))
    assert not hits, (
        "second declaration of class/refusal/boundary sets found outside the owner and fact "
        "entry: %r" % (hits,)
    )


# ---------------------------------------------------------------------------
# C-05 — MIEB absence and ambient instructions boundary
# ---------------------------------------------------------------------------
def test_mieb_has_zero_references_in_owner_document_and_engine():
    owner = _owner_text()
    assert "mieb" not in owner.lower(), (
        "owner document names MIEB, which has no owner in this repository (C-05)"
    )
    engine = _require_file(ENGINE).read_text(encoding="utf-8")
    assert "mieb" not in engine.lower(), "engine names MIEB, which has no owner here (C-05)"
    hits = []
    for path in sorted((REPO_ROOT / "shared").rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(REPO_ROOT).as_posix()
        if rel in MIEB_OWNER_ARTIFACTS:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if "mieb" in text.lower():
            hits.append(rel)
    assert not hits, "MIEB reference found under shared/: %r (C-05)" % (hits,)


def test_ambient_instructions_surfaces_are_byte_identical_with_h2_and_budget_pins():
    for rel in AMBIENT_PATHS:
        current = REPO_ROOT / rel
        assert current.is_file(), "ambient surface missing: %s" % rel
        assert current.read_bytes() == _baseline_blob(rel, AMBIENT_BASELINE_SHA), (
            "ambient instructions surface changed relative to the post-merge baseline: %s (C-05)"
            % rel
        )
    live = (REPO_ROOT / ".specify/instructions.md").read_text(encoding="utf-8")
    template = (REPO_ROOT / "templates/instructions-template.md").read_text(encoding="utf-8")
    assert len(re.findall(r"(?m)^## ", live)) == 45, "live instructions H2 count moved from 45"
    assert len(re.findall(r"(?m)^## ", template)) == 44, "template H2 count moved from 44"
    generator = (REPO_ROOT / "scripts/bash/generate-instructions.sh").read_text(encoding="utf-8")
    assert "INSTRUCTIONS_BUDGET_BYTES=45056" in generator, (
        "INSTRUCTIONS_BUDGET_BYTES pin moved from 45056 (C-05)"
    )


# ---------------------------------------------------------------------------
# C-04 / C-07 — byte-identical integration owners, flow-class axis, confirmation gates
# ---------------------------------------------------------------------------
def _assert_declared_integration_update(rel: str, base_bytes: bytes, current_bytes: bytes) -> None:
    base_lines = base_bytes.decode("utf-8").splitlines()
    current_lines = current_bytes.decode("utf-8").splitlines()
    inserted = []
    removed = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(
        a=base_lines, b=current_lines, autojunk=False
    ).get_opcodes():
        if tag == "equal":
            continue
        if tag == "replace":
            removed.extend(base_lines[i1:i2])
            inserted.extend(current_lines[j1:j2])
        elif tag == "delete":
            removed.extend(base_lines[i1:i2])
        elif tag == "insert":
            inserted.extend(current_lines[j1:j2])
    non_empty_added = [line for line in inserted if line.strip()]
    non_empty_removed = [line for line in removed if line.strip()]
    source_rel = rel[len(".specify/"):] if rel.startswith(".specify/") else rel
    if source_rel in DECLARED_INTEGRATION_OWNER_REMOVALS:
        assert non_empty_removed == list(DECLARED_INTEGRATION_OWNER_REMOVALS[source_rel]), (
            "integration owner %s removed undeclared lines: %r (C-04)"
            % (rel, non_empty_removed)
        )
        assert not non_empty_added, (
            "integration owner %s added undeclared lines: %r (C-04)"
            % (rel, non_empty_added)
        )
        return
    assert not non_empty_removed, (
        "integration owner removed or reordered baseline lines: %s (C-04)" % rel
    )
    assert len(non_empty_added) == 1 and non_empty_added[0].startswith(
        DECLARED_INTEGRATION_OWNER_ADDED_PREFIX
    ), (
        "integration owner %s must add exactly one line starting %r; got %r (C-04)"
        % (rel, DECLARED_INTEGRATION_OWNER_ADDED_PREFIX, non_empty_added)
    )
    blank_added = [line for line in inserted if not line.strip()]
    assert len(blank_added) <= 1 and len(blank_added) == len(inserted) - 1, (
        "integration owner %s adds lines beyond the single declared allowance sentence: %r (C-04)"
        % (rel, inserted)
    )


def test_integration_owners_and_concurrency_engine_are_byte_identical_to_baseline_at_both_trees():
    unused = set(DECLARED_INTEGRATION_OWNER_UPDATES) - set(INTEGRATION_OWNERS)
    assert not unused, (
        "declared integration owner update is not a named integration owner: %r"
        % sorted(unused)
    )
    for rel in INTEGRATION_PATHS:
        current = REPO_ROOT / rel
        assert current.is_file(), "integration owner path missing: %s" % rel
        source_rel = rel[len(".specify/"):] if rel.startswith(".specify/") else rel
        if source_rel in DECLARED_INTEGRATION_OWNER_UPDATES:
            baseline = _baseline_blob(rel)
            current_bytes = current.read_bytes()
            assert current_bytes != baseline, (
                "declared integration owner update has no effect versus the baseline: %s (%s)"
                % (rel, DECLARED_INTEGRATION_OWNER_UPDATES[source_rel])
            )
            _assert_declared_integration_update(rel, baseline, current_bytes)
            continue
        assert current.read_bytes() == _baseline_blob(rel), (
            "integration owner changed against the implement-entry baseline: %s (C-04)" % rel
        )
    for source_rel in DECLARED_INTEGRATION_OWNER_UPDATES:
        source = REPO_ROOT / source_rel
        mirror = REPO_ROOT / (".specify/" + source_rel)
        assert source.is_file() and mirror.is_file(), (
            "declared integration owner source/mirror missing: %s" % source_rel
        )
        assert source.read_bytes() == mirror.read_bytes(), (
            "declared integration owner source/mirror differ: %s" % source_rel
        )


def test_flow_class_axis_is_untouched():
    _owner_text()
    for rel in (
        "shared/definitions/flow-class-definitions.md",
        ".specify/shared/definitions/flow-class-definitions.md",
    ):
        current = REPO_ROOT / rel
        assert current.is_file(), "flow-class owner missing: %s" % rel
        source_rel = rel[len(".specify/"):] if rel.startswith(".specify/") else rel
        if source_rel in DECLARED_INTEGRATION_OWNER_UPDATES:
            _assert_declared_integration_update(rel, _baseline_blob(rel), current.read_bytes())
            continue
        assert current.read_bytes() == _baseline_blob(rel), (
            "flow-class axis owner changed against the implement-entry baseline: %s (C-04)" % rel
        )
    assert "flow-class-definitions.md" in _owner_text(), (
        "owner document must reference the flow-class axis owner by path (C-04)"
    )


def test_confirmation_gates_stay_authoritative():
    text = _owner_text()
    assert "shared/guidelines/confirmation-gates.md" in text, (
        "owner document must reference the confirmation gates owner by path (C-04/C-07)"
    )
    for rel in (
        "shared/guidelines/confirmation-gates.md",
        ".specify/shared/guidelines/confirmation-gates.md",
    ):
        current = REPO_ROOT / rel
        assert current.is_file(), "confirmation gates owner missing: %s" % rel
        assert current.read_bytes() == _baseline_blob(rel), (
            "confirmation gates owner changed against the implement-entry baseline: %s (C-04)" % rel
        )
