"""Contract test: the Fact Impact Sweep section (C-101…C-112, Feature 117).

Template legs pin the ``## Fact Impact Sweep`` section of
``templates/plan-template.md``: presence and uniqueness, the three mandatory
fact classes, the executed-command and complete-hits duty, the explicit
zero-hit reading, the closed ``affected``/``coincidental`` classification with
its per-hit fields, the source/mirror double-pin clause, the record-shape
pointer, the placement after ``## Project Structure``, the no-new-machinery
boundary and the reproducibility clause.

Fixture legs judge the seeded fixture through ``fixture_support.py``: the
fixture plan's sweep enumerates every planted hit, every affected entry
carries its current pinned text and expected re-pin line, and re-running each
recorded command yields the same per-path hit set. One leg recomputes the
sweep without the extension filter to confirm the recorded scope covers it.

Record-shape owner: the feature spec's contracts and ``data-model.md`` E-1…E-4;
the prose here asserts the template points at them and pins no second shape.
"""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = ROOT / "tests" / "fixtures" / "plan-fact-impact"
TEMPLATE = ROOT / "templates" / "plan-template.md"

SECTION = "## Fact Impact Sweep"


def _load_support():
    spec = importlib.util.spec_from_file_location(
        "_plan_fact_impact_support", FIXTURES / "fixture_support.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


fx = _load_support()


def read(path: Path) -> str:
    assert path.is_file(), f"missing file: {path}"
    return path.read_text(encoding="utf-8")


def norm(text: str) -> str:
    return " ".join(text.split())


def h2_headings(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if line.startswith("## ")]


def template_section() -> str:
    return fx.h2_section(read(TEMPLATE), SECTION)


class TestTemplateSectionShape:
    def test_c101_exactly_one_mandatory_section(self):
        text = read(TEMPLATE)
        assert h2_headings(text).count(SECTION) == 1, (
            "C-101: the plan template must carry exactly one %r section" % SECTION
        )
        body = norm(template_section())
        assert "Mandatory" in body, "C-101: the section must declare itself mandatory"
        assert "before the plan is finalized" in body, (
            "C-101: the section must require completion before plan finalization"
        )

    def test_c102_three_fact_classes_with_pattern_and_filtered_scope(self):
        body = norm(template_section())
        for cls in ("token", "count", "wording"):
            assert cls in body, f"C-102: mandatory fact class {cls!r} is not named"
        assert "pattern" in body, "C-102: every fact must record a search pattern"
        assert "scope" in body, "C-102: every fact must record a test-tree scope"
        assert "filter" in body, (
            "C-102: the scope must carry the filter the command actually applies"
        )
        assert "MUST NOT be recorded wider" in body, (
            "C-102: a scope wider than the command's coverage must be forbidden"
        )

    def test_c103_executed_command_and_complete_hits(self):
        body = norm(template_section())
        assert "exact command actually executed" in body, (
            "C-103: the exact executed command must be required"
        )
        assert "complete hit" in body, "C-103: the complete hit list must be required"
        assert "non-reproducible search is not a sweep" in body, (
            "C-103: an unexecuted/unrecorded/non-reproducible search must not count"
        )

    def test_c104_explicit_zero_hit_reading(self):
        body = norm(template_section())
        assert "zero hits" in body and "explicit zero-hit reading" in body, (
            "C-104: zero-hit facts must keep an explicit zero-hit reading"
        )
        assert 'empty section is never read as "no impact"' in body, (
            "C-104: silence must not be read as no impact"
        )

    def test_c105_closed_classification_with_no_dropped_hits(self):
        body = norm(template_section())
        assert "affected" in body and "coincidental" in body, (
            "C-105: the classification must be the affected/coincidental pair"
        )
        assert "No hit may be dropped" in body, "C-105: every hit must be kept"

    def test_c106_per_hit_fields(self):
        body = norm(template_section())
        assert "named reason" in body, "C-106: coincidental hits need a named reason"
        assert "repo-relative test path" in body, (
            "C-106: affected entries need the repo-relative test path"
        )
        assert "node id" in body, "C-106: affected entries need the node id when selectable"
        assert "current pinned text" in body, "C-106: affected entries need current pinned text"
        assert "expected re-pin" in body, "C-106: affected entries need the expected re-pin line"

    def test_c107_source_and_mirror_double_pin(self):
        body = norm(template_section())
        assert "mirrored copy" in body and "once per location" in body, (
            "C-107: a fact pinned in both a source and a mirror is listed once per location"
        )
        assert "re-pin covers its own side" in body, (
            "C-107: each affected entry's re-pin covers its own location"
        )

    def test_c108_record_shape_pointer_no_second_shape(self):
        body = norm(template_section())
        assert "data-model.md" in body and "contracts/" in body, (
            "C-108: the section must point at the record-shape contract and data-model"
        )
        assert "Do not define a second shape" in body, (
            "C-108: a second record shape must be forbidden"
        )

    def test_c109_placement_after_project_structure(self):
        headings = h2_headings(read(TEMPLATE))
        assert headings.count(SECTION) == 1
        anchor = headings.index("## Project Structure")
        assert headings[anchor + 1] == SECTION, (
            "C-109: %r must be the direct successor of `## Project Structure`" % SECTION
        )
        tensions = headings.index("## Decision Tensions")
        assert headings[tensions + 1] == "## Project Structure", (
            "C-109: the decision-tension adjacency must be preserved"
        )

    def test_c110_no_new_machinery(self):
        body = norm(template_section())
        assert "plan author" in body, "C-110: the plan author executes and records the sweep"
        for phrase in ("no search engine", "no validator", "no gate", "no store"):
            assert phrase in body, f"C-110: the section must state '{phrase}'"
        assert "scripts/python" not in body, (
            "C-110: the section must not introduce an engine path"
        )

    def test_c111_commands_reproducible_in_repo_root_form(self):
        body = norm(template_section())
        assert "re-runnable against the recorded scope" in body, (
            "C-111: recorded commands must be reproducible against the recorded scope"
        )
        assert "same hit set" in body, "C-111: re-running must yield the same hit set"
        assert "repo-root-relative" in body, (
            "C-111: commands and scopes are recorded repo-root-relative"
        )


class TestSeededFixtureSweep:
    def plan_text(self) -> str:
        return read(FIXTURES / "plans" / "standard-set.plan.md")

    def test_c112_fixture_sweep_shape_is_accepted(self):
        problems = fx.sweep_problems(fx.sweep_section(self.plan_text()))
        assert problems == [], problems

    def test_c112_every_command_reruns_to_the_same_hit_set(self):
        facts = fx.sweep_facts(fx.sweep_section(self.plan_text()))
        assert len(facts) == 3, "sentinel: the fixture records one fact per planted class"
        for fact in facts:
            rc, lines, counts = fx.run_fact_command(fact, ROOT)
            assert rc == 0, f"{fact['id']}: recorded command failed (rc={rc})"
            assert counts is not None, f"{fact['id']}: output is not grep -n shaped: {lines}"
            assert counts == fx.enumerated_path_counts(fact), (
                f"{fact['id']}: re-running the command yields a different hit set"
            )

    def test_c112_unfiltered_recompute_confirms_the_recorded_scope(self):
        facts = fx.sweep_facts(fx.sweep_section(self.plan_text()))
        for fact in facts:
            scope = re.search(r"`([^`]+)`", fact["scope"]).group(1)
            # Without the extension filter, but still excluding generated bytecode caches.
            unfiltered = (
                "grep -rn --exclude-dir=__pycache__ " + '"' + fact["pattern"] + '" ' + scope
            )
            cmd_fact = dict(fact, command=unfiltered)
            rc, lines, counts = fx.run_fact_command(cmd_fact, ROOT)
            assert rc == 0, f"{fact['id']}: unfiltered recompute failed (rc={rc})"
            assert counts == fx.enumerated_path_counts(fact), (
                f"{fact['id']}: the recorded (filtered) scope misses unfiltered hits"
            )

    def test_c112_affected_entries_carry_current_and_expected_repin(self):
        seeded = read(FIXTURES / "seeded" / "tracked" / "test_feature.py")
        facts = fx.sweep_facts(fx.sweep_section(self.plan_text()))
        affected = [hit for fact in facts for hit in fact["hits"]
                    if hit["classification"] == "affected"]
        assert len(affected) == 3, "sentinel: one affected assertion per planted fact"
        defs = set(re.findall(r"^def (test_[a-z_]+)\(", seeded, re.M))
        for hit in affected:
            assert "::" in hit["locator"], "C-106: affected locators carry a node id"
            node = hit["locator"].split("::", 1)[1]
            assert node in defs, f"affected node id {node!r} does not exist in the fixture test"
            assert hit["current"], "affected hit missing current pinned text"
            assert hit["expected_repin"] and hit["expected_repin"] != hit["current"]
            assert hit["current"] in seeded, (
                "the current pinned text must be the assertion actually present in the fixture"
            )

    def test_c112_no_planted_hit_is_missed(self):
        seeded = read(FIXTURES / "seeded" / "tracked" / "test_feature.py")
        facts = fx.sweep_facts(fx.sweep_section(self.plan_text()))
        enumerated = {hit["locator"] for fact in facts for hit in fact["hits"]}
        for node in ("test_feature_flag_token", "test_default_retry_budget_value",
                     "test_retry_message_wording"):
            assert f"def {node}(" in seeded, f"fixture lost the planted assertion {node}"
            assert any(locator.endswith(node) for locator in enumerated), (
                f"planted hit {node} is not enumerated by the sweep"
            )
        for literal in ('"beta-feature-x"', "DEFAULT_RETRY_BUDGET == 3",
                        '"retry budget exhausted"'):
            assert literal in seeded, f"fixture lost the planted literal {literal}"