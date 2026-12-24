"""Contract tests for the seven stage templates' class-read wiring (077, T009).

Owns the wiring-form and execution-zero-change assertions of
``.specify/specs/077-doc-sdd-integration/contracts/stage-wiring.md``
(C-001 … C-013) that ``tasks.md`` T009 names:

* **C-001** the wiring face is exactly seven command templates —
  ``requirements`` / ``clarify`` / ``plan`` / ``tasks`` / ``checklist`` /
  ``analyze`` / ``implement``. ``clarify`` is inside: the gate owner registers two
  operator rows for it, and excluding it would leave that stage as the only one
  without class awareness.
* **C-002** each template carries **exactly one** wiring subsection whose heading
  is the sole literal registered in ``research.md`` R-9 (the test reads it from
  there — it does not keep a second copy), holding **exactly one** lookup call of
  the form ``flow-class-check.py --action lookup --unit-id "spec:<spec 目录名>"``.
* **C-003** the subsection carries the two owner pointers, one two-branch
  sentence, one visible-degradation sentence and **one exit-code-1 stop
  sentence**; it carries no ``G-`` operator id, no six-face id table, no
  ``flow_class=`` / ``flow_class:`` assignment form and no allow-list keyed on a
  feature number, a path, a keyword or a file type.
* **C-007** execution-class zero behaviour change, judged by **bytes**: stripping
  the subsection with R-9's frozen algorithm must restore the baseline commit
  ``c1cd4600`` byte for byte (SHA-256 pinned below, measured with
  ``git show c1cd4600:<path> | shasum -a 256``), **and** the subsection must be
  present — otherwise the guard spins green on an unwired tree. Two rows
  (``tasks``/``implement``) were re-measured on 2026-11-03 because Feature 081
  adds a gate line outside the card; for those the pinned value is the post-081
  baseline, and the assertion the guard still makes is unchanged: *stripping the
  card restores the pinned bytes*.
* **C-011** the per-tool command copies carry the same subsection; the copy set
  is derived from the generator's own registry (``src/specify_cli``), never
  hard-coded here.
* ``docs.md`` / ``humanize.md`` are the two other wiring entry points: ``humanize.md``
  MUST keep its pre-077 bytes, and ``docs.md`` carries no wiring card either — its
  pinned bytes were refreshed once, by 087 T063 (2026-11-06, the obligation dispatch
  段), so the guard still asserts "these entry points gain no wiring card".

Red-first (Constitution IV): today the seven templates carry the wiring nowhere
(measured: zero hits for ``flow_class|flow-class|expression`` in each of them), so
every wiring assertion below is the intended pre-implementation red, while the
byte guard is red for the opposite reason — there is nothing to strip yet, which
is exactly the "do not spin green" property it must have.
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SPEC_DIR = REPO_ROOT / ".specify" / "specs" / "077-doc-sdd-integration"
RESEARCH = SPEC_DIR / "research.md"
COMMANDS_DIR = REPO_ROOT / "templates" / "commands"

STAGE_STEMS = (
    "requirements",
    "clarify",
    "plan",
    "tasks",
    "checklist",
    "analyze",
    "implement",
)
UNCHANGED_STEMS = ("docs", "humanize")

CLASS_OWNER = "shared/definitions/flow-class-definitions.md"
GATE_OWNER = "shared/workflow/expression-gates.md"
OWNER_PATHS = (CLASS_OWNER, GATE_OWNER)

# The lookup call's argument form (contract C-002 / data-model E4).
LOOKUP_ARG = '--action lookup --unit-id "spec:<spec 目录名>"'
ENGINE_NAME = "flow-class-check.py"

# The six-face closed set (owner: shared/workflow/expression-gates.md § 六面).
# A wiring card never copies a face table, so none of these ids may appear in it.
FACE_IDS = (
    "requirements-clarity",
    "reader-purpose",
    "evidence-asof",
    "structure-links-build",
    "fact-consistency",
    "review",
)

# R-9's strip algorithm, endpoint pattern: the next same-or-higher level heading.
HEADING_STOP_RE = re.compile(r"^#{1,3} ")

BASELINE_COMMIT = "c1cd4600"

# SHA-256 of `git show c1cd4600:templates/commands/<stem>.md` (measured 2026-10-30).
# A legitimate later edit to one of these templates re-measures its row; the guard
# is "stripping the wiring card restores THIS baseline", not "the file never moves".
#
# 2026-11-03 Feature 081 adds an unconditional gate line outside the 077 card;
# re-measured per this test's documented legitimate-edit path.  The two rows below
# (`tasks`, `implement`) are therefore the post-081 baseline: they pin the card
# strip, not the file's bytes, because the 081 line legitimately lives outside the
# card — in `tasks.md` § Outputs and `implement.md` § Feature Integration, its
# semantic homes.  The earlier attempt to keep the file byte-equal by moving that
# line *inside* the card was reverted: it made one document own two features.
#
# 2026-11-03 Feature 081c (dc72c941) re-measures `checklist` the same way: the
# review-gate wiring added one pointer sentence to § Outputs ("the transition's
# criteria ... are owned by templates/feature-details-template.md § Canonical
# Status State Machine"), outside the 077 card and in that sentence's semantic
# home.  The pinned value is again the card strip, not the file's bytes.
#
# 2026-11-07 all seven rows re-measured: the merge of the remote 087 line
# (a4260b34 integrating d41d0ced) recompiled the Wrap-up banner in every command
# template, because the `speckit-status-wrapup` Object and the status/measure
# `h-docs-sync-eval` bindings moved the registry fingerprint
# 7877db82c58c -> 8cb5a238739a.  Measured, not assumed: the ONLY delta in these
# seven files outside the 077 card is that one machine-owned banner line — swapping
# the live banner back for the pre-recompile one restores each previously pinned
# value byte for byte, and `probe-utils.py --action compile-embeds --check` reports
# zero drift on the merged tree.  No authored text moved, so the assertion is
# unchanged: *stripping the card restores the pinned bytes*.  Measured with this
# module's own `strip_wiring` + `_sha256_text`, per the documented legitimate-edit
# path above.
#
# 2026-11-09 all seven rows re-measured again, identically: feature 091
# (T056, the Wrap-up probe `h-closeout`) moved the registry fingerprint
# 8cb5a238739a -> 4682b9e38032 and compiled one new ordered step into every
# command template's `## Wrap-up` — `7. Closeout — .../artifact-commit-step.md
# § "The `## Close-out` step"`.  Measured, not assumed: with the machine-owned
# banner swapped back to the pre-recompile fingerprint the strip differs from the
# frozen pin by exactly that one new list line, and both deltas (banner + line)
# sit inside the strip, so the file's bytes stay unchanged outside the card and
# the assertion keeps its shape: *stripping the card restores the pinned bytes*.
# Removing only the compiled `7. Closeout` line and restoring only the banner
# fingerprint reproduces each previous pin byte for byte — which is what makes
# these two deltas machine-owned rather than an authored edit riding along.
#
# 2026-11-09 the `implement` row alone re-measured (091 fix loop, finding F1): the
# authored § Feature Integration block gained the "status claim is a gate product"
# bullet, which states the boundary the 081 closure gate pins but no stage carried —
# the registry row is read-only to the stage until the checker returns `accept`, and a
# document that declines the claim MUST NOT coexist with a registry row that makes it.
# The six other rows are untouched (their templates did not move). The assertion keeps
# its shape: *stripping the card restores the pinned bytes*.
#
# 2026-11-09 all seven rows re-measured again, plus both pre-077 entry points:
# Feature 093 T122 adds one authored pointer block ("Concurrency obligation（执行义务，
# 按指针抵达）") to every command template, deliberately OUTSIDE the 077 wiring card —
# it is a shipped-template obligation sentence that reaches its owner by path and
# carries no repo-specific fact (FR-031). Measured with this module's own
# `strip_wiring` + `_sha256_text` per the documented legitimate-edit path: the strip
# still removes exactly the one card, the files stay wired, and the pinned value is
# the post-093 bytes. The assertion is unchanged: *stripping the card restores the
# pinned bytes*, and `docs`/`humanize` still gain no wiring card.
#
# 2026-11-12 `clarify` and `checklist` re-measured (Feature 101, commit 5a091f693):
# the WP-03 registry convergence added the goal/teams binding rows and recompiled the
# Wrap-up banner fingerprint 4682b9e38032 -> 2845f5641171 in the command templates.
# Measured with this module's own `strip_wiring` + `_sha256_text`: swapping the live
# banner back to 4682b9e38032 restores each previously pinned value byte for byte, so
# the ONLY delta outside the authored text is the machine-owned banner line and the
# assertion keeps its shape: *stripping the card restores the pinned bytes*. The other
# five rows are left exactly as they were — their drift predates this feature.
# 2026-11-28 all seven rows and both pre-077 entry points re-measured (Feature 113):
# every command template gains the authored `classification: external` frontmatter line
# and the additive `## Default Response` block — both outside the 077 wiring card, both
# part of the shipped surface declaration this feature adds. `docs`/`humanize` still
# carry zero wiring cards, which is what their rows assert. Measured with this module's
# own `strip_wiring` + `_sha256_text` per the documented legitimate-edit path above.
#: Re-measured 2026-12-04 (Feature 121): the probe registry gained one skills-scoped
#: wrap-up handler (h-state-sync-notice, order 70), so `compile-embeds` re-rendered the
#: AUTO-GENERATED banner fingerprint in the compiled command templates. The strip-away-
#: the-card leg (C-007) is unchanged in substance — these are the same frozen bodies
#: with the registered banner refresh; the registry owns the compiled output, so the
#: pin follows it instead of freezing a pre-121 fingerprint. Freshly computed with the
#: module's own strip_wiring; disclosed in the feature's verification record.
#: Re-measured 2026-12-16 (Feature 127): adding `--feature` to
#: `ARG_MANIFEST["determine"]["source"]` recompiled every command template's Wrap-up
#: Run Determination line with the `--feature <FEATURE>` placeholder (27 command
#: templates, including all seven stage templates). The compiled fan-out sits outside
#: the 077 wiring card, so the C-007 judgement keeps its shape — stripping the card
#: restores the pinned bytes — and only the pinned values move. Freshly computed with
#: the module's own strip_wiring; disclosed in the feature's verification record.
#: Re-measured 2026-12-18 (Feature 132): `templates/commands/plan.md` and
#: `implement.md` gain one authored Pinning pointer bullet inside `## Skill Delegation`
#: (outside the 077 wiring card), per contracts/wiring-and-distribution C-28/C-29. The
#: strip-away-the-card leg is unchanged in substance — stripping the card still
#: restores the frozen body plus that authored bullet — and only the two pinned values
#: move. Freshly computed with the module's own strip_wiring; disclosed in the
#: feature's verification record.
#: Re-measured 2026-12-22 (Feature 135): `templates/commands/implement.md` gains one authored
#: Path-Time Positioning pointer bullet inside `## Skill Delegation` (outside the 077 wiring
#: card), per contracts/declaration-and-wiring.contract.md C-52. The strip-away-the-card leg
#: is unchanged in substance — stripping the card still restores the frozen body plus that
#: authored bullet — and only the `implement` pinned value moves. Freshly computed with the
#: module's own strip_wiring; disclosed in the feature's verification record.
#: Re-measured 2026-12-23 (Feature 126, merged with master): `templates/commands/analyze.md`
#: gains Feature 126's authored coverage-interface fix (`--spec <spec-dir>` ->
#: `python3 .specify/scripts/python/account-clause-coverage.py --spec-dir <spec-dir>`,
#: plus the persisted-report pointer line), outside the 077 wiring card, on top of the
#: post-127 compiled Wrap-up line. Freshly computed with the module's own strip_wiring on
#: the merged tree; disclosed in the feature's verification record.
BASELINE_SHA256 = {
    "requirements": "290a8f6131cca61a6f98597a12be77be8c97a09c6f6e5de2c0e57ee84b3fa855",
    "clarify": "392e16db981c6a4feafc45e9ba188ead1b28006cdb1430ae9632f05242d3b3d3",
    "plan": "2e760ce96b195d4e85a1797f2a1cf8ec39c900ac90e4e7ef3679664e031ebc01",
    "tasks": "402d9331996e4b62886e9e97dc62cfa7bbc5d0e91e266e884bd69cbae1f292b0",
    "checklist": "6d9b9f5fe508793eaac5e112093e45c2c77ba430f193fc16be3e3ea1c9f5ea95",
    "analyze": "362b2e76deb9763ceb2fe5970fe6344003832aef9782629812f5922fda3b42ac",
    "implement": "39ef54189215f61be89e03a5288550ffe19525ce0abc3ccd0ea8d38eef03c800",
}

# The two pre-077 wiring entry points keep their bytes in this feature.
# humanize re-measured 2026-10-31 (079 WC-13): the template was rewritten by 079,
# then its short-description was shortened to satisfy the 50-char frontmatter guard.
# feature 079 (run-then-report repositioning + breaking-change/migration block),
# so its pinned bytes move with that rewrite.
#
# docs is no longer "untouched" — 087 T063 (2026-11-06) legitimately edits
# `templates/commands/docs.md`: it adds the obligation dispatch段 (the
# `--action obligation` entry the create-docs skill gains) and restates the five
# counts the dispatch carries. The guard's assertion is unchanged — the pin was
# refreshed to the post-087 bytes because the edit is part of this feature, not a
# drift; humanize's pin stays byte-identical.
#
# 2026-11-07 the same merge of the remote 087 line (a4260b34 integrating
# d41d0ced) recompiled `docs.md`'s Wrap-up banner (fingerprint
# 7877db82c58c -> 8cb5a238739a), so the 087-T063 pin above no longer described the
# live bytes even though the authored content it pinned is untouched. Measured:
# swapping the pre-recompile banner back restores the previous pin byte for byte,
# and `docs.md` still carries NO wiring card (this module's `strip_wiring`
# reports zero matching subsections), which is what this guard actually asserts —
# "these entry points gain no wiring card". Re-pinned to the merged bytes; the
# `humanize` pin is untouched because that file carries no compiled banner.
#
# 2026-11-09 091 T056 re-measures `docs` once more for the same machine-owned
# reason as the seven rows above (fingerprint 8cb5a238739a -> 4682b9e38032 plus
# the compiled `7. Closeout` line).  The authored content the pin exists for is
# untouched: `docs.md` still carries no wiring card and no authored line moved —
# restoring the pre-recompile banner and dropping the one compiled list line
# reproduces the previous pin byte for byte.  Re-pinned to the live bytes.
#
# 2026-11-09/10 merged: two authored re-pins coincide on these two entry points.
# (a) Feature 093 T122 adds the concurrency-obligation pointer block to `docs.md`
# and `humanize.md` (outside any wiring card; both still carry zero wiring cards);
# (b) the humanize→humanize-conclusion rename moved the W2 delegation path inside
# `humanize.md` only. Measured on the merged bytes: `docs.md` equals the 093 re-pin
# (the rename touched no byte there); `humanize.md` carries the 093 pointer block
# plus the renamed delegation path. Both still carry no wiring card — the guard's
# subject is unchanged.
# 2026-11-28 both entry points re-measured (Feature 113): the same additive surface
# declaration (frontmatter marker + `## Default Response` block) lands on every command
# template; neither file gains a wiring card, which is the assertion this row keeps.
#: docs re-measured 2026-12-04 (Feature 121): the registered banner refresh reaches this
#: compiled template; its non-wiring body is untouched. humanize re-measured 2026-10-31 (079)
#: and remains byte-identical through 121 (it carries no compiled face).
#: 2026-12-11 Feature 124 legitimately edits docs.md once more: one `### R1/R2 纪律指针与
#: 索引义务` subsection (two pointer bullets) lands inside `## Outline` — a legal additive
#: surface outside any wiring card; the template still carries zero wiring cards, which is
#: what this row asserts. Re-pinned to the live (post-124) bytes; humanize untouched.
#: docs re-measured 2026-12-16 (Feature 127): the same `--feature <FEATURE>` compiled
#: fan-out reaches this command template's Wrap-up Run Determination line; its authored
#: non-wiring body is untouched and the template still carries zero wiring cards, which
#: is what this row asserts. Re-pinned to the live (post-127) bytes; humanize remains
#: byte-identical (it carries no compiled face).
UNCHANGED_SHA256 = {
    "docs": "1a7ff9bd338a5d37ae2f227518f229b7c99d035faf1b5ec541e3445b3fea3d57",
    "humanize": "0b15f4364eb1319f7daf48a3a2bd86a95e12f8c3b940475537a1f2cbb9d76cc1",
}


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #
def _read(path: Path) -> str:
    assert path.is_file(), "wiring target missing: %s" % path.relative_to(REPO_ROOT)
    return path.read_text(encoding="utf-8")


def _sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _r9_section() -> str:
    """R-9's body — the single registration point of the heading literal."""
    text = _read(RESEARCH)
    marker = "## R-9"
    assert marker in text, "research.md lost its R-9 section (the literal's owner)"
    tail = text[text.index(marker) + len(marker):]
    following = re.search(r"^## ", tail, re.MULTILINE)
    return tail[: following.start()] if following else tail


def wiring_heading() -> str:
    """The subsection heading, read from its single registration point (R-9)."""
    candidates = sorted(set(re.findall(r"`(### [^`\n]+)`", _r9_section())))
    assert len(candidates) == 1, (
        "R-9 must register exactly one heading literal; found %r" % candidates
    )
    return candidates[0]


def _bounds(lines: list[str], heading: str) -> tuple[int, int]:
    """R-9's frozen strip endpoints: (start, end), both inclusive."""
    starts = [index for index, line in enumerate(lines) if line == heading]
    assert len(starts) == 1, (
        "%s must carry exactly %d wiring subsection(s) headed %r, found %d"
        % ("the template", 1, heading, len(starts))
    )
    start = starts[0]
    end = len(lines) - 1
    for index in range(start + 1, len(lines)):
        if HEADING_STOP_RE.match(lines[index]):
            end = index - 1
            break
    return start, end


def wiring_block(path: Path) -> tuple[str, str]:
    """Return ``(heading, body)`` of the wiring card and assert its boundary shape.

    R-9 makes the strip reproducible only when the block ends on **exactly one**
    blank line: two or more blanks leave a stray separator behind after the strip.
    """
    heading = wiring_heading()
    lines = _read(path).split("\n")
    start, end = _bounds(lines, heading)
    block = lines[start:end + 1]
    assert len(block) > 1, (
        "%s: the wiring subsection is empty — a heading with no instruction is not a card"
        % path.name
    )
    assert block[-1].strip() == "", (
        "%s: the wiring block must end on a blank line (R-9's strip endpoint); "
        "last line is %r" % (path.name, block[-1])
    )
    assert block[-2].strip() != "", (
        "%s: the block end must be EXACTLY one blank line — two or more make the "
        "strip non-reproducible" % path.name
    )
    if end + 1 < len(lines):
        assert re.match(r"^#{1,2} ", lines[end + 1]), (
            "%s: the block must be followed by a section heading, got %r"
            % (path.name, lines[end + 1])
        )
    return heading, "\n".join(block)


def strip_wiring(text: str) -> tuple[str, str]:
    """Apply R-9's strip algorithm; return ``(stripped_text, block)``."""
    heading = wiring_heading()
    lines = text.split("\n")
    start, end = _bounds(lines, heading)
    stripped = "\n".join(lines[:start] + lines[end + 1:])
    return stripped, "\n".join(lines[start:end + 1])


def _stage_path(stem: str) -> Path:
    return COMMANDS_DIR / ("%s.md" % stem)


def _tool_copies(stem: str) -> list[Path]:
    """Every per-tool copy the generator would actually produce in this repo.

    Derived from the generator's own registry so the copy count is never a
    number this test owns (the registry allows up to six targets; only the
    directories that exist in this checkout are written).
    """
    sys.path.insert(0, str(REPO_ROOT / "src"))
    try:
        import specify_cli
    except ImportError as exc:  # pragma: no cover — the repo always ships it
        raise AssertionError("cannot import src/specify_cli: %s" % exc)
    finally:
        sys.path.pop(0)

    copies = []
    for agent, rel in specify_cli._ASSISTANT_COMMAND_DIRS.items():
        directory = REPO_ROOT / rel
        if not directory.is_dir():
            continue
        ext = specify_cli._ASSISTANT_EXTENSIONS[agent]
        copies.append(directory / ("speckit.%s.%s" % (stem, ext)))
    return copies


def _assert_card_contract(stem: str, body: str) -> None:
    """C-002 / C-003 content assertions, applied to one stage's card."""
    lookups = body.count(ENGINE_NAME)
    assert lookups == 1, (
        "%s: the card must name the engine exactly once (one read per stage run), "
        "found %d" % (stem, lookups)
    )
    assert LOOKUP_ARG in body, (
        "%s: the single lookup must be spelled `%s` (contract C-002), got:\n%s"
        % (stem, LOOKUP_ARG, body)
    )
    for owner in OWNER_PATHS:
        assert owner in body, (
            "%s: the card must point at %s (C-003)" % (stem, owner)
        )

    # Two branches only: expression runs the stage's operator rows; everything
    # else keeps the existing gate set verbatim.
    assert "表达类" in body, "%s: the card must name the expression branch" % stem
    assert "既有门禁集" in body and "逐字不变" in body, (
        "%s: the card must state that the other branch keeps the existing gate set "
        "verbatim (C-004)" % stem
    )

    # Visible degradation: the label and the exit-2 path, never a silent skip.
    assert "owner-unavailable" in body, (
        "%s: the card must make the degradation visible by name" % stem
    )
    assert "退出码 2" in body, (
        "%s: the card must name the exit-2 degradation path" % stem
    )
    assert "不中断" in body, (
        "%s: the degradation path must state that the stage is not interrupted" % stem
    )

    # Exit-code-1 stop sentence (C-003 / FR-005).
    assert "退出码 1" in body, (
        "%s: the card must carry the exit-code-1 stop sentence" % stem
    )
    assert "停下" in body, (
        "%s: exit code 1 must stop the stage, not fall through to the gate set" % stem
    )
    assert "ANOMALY" in body, (
        "%s: the stop must end on the stage-protocol anomaly line (ANOMALY: …)" % stem
    )
    assert "行号" in body, (
        "%s: the stop must name the file and the line number" % stem
    )


# --------------------------------------------------------------------------- #
# C-001 / C-002 — one card per stage, exactly one lookup
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("stem", STAGE_STEMS)
def test_each_stage_template_carries_exactly_one_wiring_card(stem):
    heading, _body = wiring_block(_stage_path(stem))
    assert heading == wiring_heading(), (
        "%s: the card heading must be the R-9 literal verbatim, got %r"
        % (stem, heading)
    )


@pytest.mark.parametrize("stem", STAGE_STEMS)
def test_the_card_calls_the_single_lookup_once(stem):
    _heading, body = wiring_block(_stage_path(stem))
    _assert_card_contract(stem, body)


@pytest.mark.parametrize("stem", STAGE_STEMS)
def test_the_card_points_at_both_owners(stem):
    _heading, body = wiring_block(_stage_path(stem))
    for owner in OWNER_PATHS:
        assert owner in body, "%s: missing owner pointer %s" % (stem, owner)
    assert "--unit-id" in body, (
        "%s: the lookup must carry the spec key, not a bare unit id" % stem
    )


@pytest.mark.parametrize("stem", STAGE_STEMS)
def test_the_card_states_the_two_branches_and_the_degradation(stem):
    _heading, body = wiring_block(_stage_path(stem))
    assert "表达类" in body and "既有门禁集" in body
    assert "owner-unavailable" in body and "退出码 2" in body


@pytest.mark.parametrize("stem", STAGE_STEMS)
def test_the_card_stops_on_author_input_errors(stem):
    _heading, body = wiring_block(_stage_path(stem))
    assert "退出码 1" in body and "停下" in body and "ANOMALY" in body


# --------------------------------------------------------------------------- #
# C-003 / C-009 — text hygiene: no table copies, no allow-lists
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("stem", STAGE_STEMS)
def test_the_card_carries_no_copied_tables_or_allow_lists(stem):
    _heading, body = wiring_block(_stage_path(stem))
    assert not re.search(r"\bG-[a-z]", body), (
        "%s: the card must not copy an operator id (the operator table has one owner)"
        % stem
    )
    for face_id in FACE_IDS:
        assert face_id not in body, (
            "%s: the card must not copy the six-face table (%r found)"
            % (stem, face_id)
        )
    assert "flow_class=" not in body and "flow_class:" not in body, (
        "%s: the card must not assign the class key" % stem
    )
    assert "077" not in body, (
        "%s: the card must not key on a feature number (switching is class-driven "
        "only, FR-012)" % stem
    )
    for allow_list_word in ("允许列表", "白名单", "whitelist"):
        assert allow_list_word not in body, (
            "%s: the card must not carry a path/keyword allow-list (%r)"
            % (stem, allow_list_word)
        )


@pytest.mark.parametrize("stem", STAGE_STEMS)
def test_the_template_names_no_feature_number(stem):
    text = _read(_stage_path(stem))
    assert "077" not in text, (
        "%s: the whole template must stay feature-neutral — no feature number may "
        "decide whether the docs gate runs (FR-012)" % stem
    )


def test_clarify_is_inside_and_the_other_entry_points_are_untouched():
    assert "clarify" in STAGE_STEMS, (
        "clarify must be wired: the gate owner registers two operator rows for it"
    )
    for stem in UNCHANGED_STEMS:
        path = _stage_path(stem)
        assert path.is_file(), "sentinel: %s moved" % path.relative_to(REPO_ROOT)
        assert _sha256_text(_read(path)) == UNCHANGED_SHA256[stem], (
            "%s is a non-wiring entry point whose bytes are pinned; a mismatch "
            "means either an unregistered edit or a stale pin (see UNCHANGED_SHA256)"
            % path.relative_to(REPO_ROOT)
        )


# --------------------------------------------------------------------------- #
# C-011 — the generated per-tool copies carry the same card
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("stem", STAGE_STEMS)
def test_each_generated_command_copy_carries_the_card(stem):
    copies = _tool_copies(stem)
    assert copies, (
        "sentinel: no per-tool command directory exists, so this leg would spin green"
    )
    heading = wiring_heading()
    for path in copies:
        assert path.is_file(), "generated command copy missing: %s" % path.relative_to(
            REPO_ROOT
        )
        text = path.read_text(encoding="utf-8")
        assert text.count(heading) == 1, (
            "%s: the copy must carry the wiring card exactly once (run "
            "regen-command-copies.py)" % path.relative_to(REPO_ROOT)
        )
        assert text.count(ENGINE_NAME) == 1, (
            "%s: the copy must carry the single lookup (run regen-command-copies.py)"
            % path.relative_to(REPO_ROOT)
        )


# --------------------------------------------------------------------------- #
# C-007 — execution zero change, judged by bytes, and never vacuous
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize("stem", STAGE_STEMS)
def test_stripping_the_card_restores_the_baseline_bytes(stem):
    text = _read(_stage_path(stem))
    stripped, block = strip_wiring(text)

    assert block.strip(), (
        "%s: the strip found an empty block — the guard would spin green on an "
        "unwired template (C-013's anti-empty-green clause)" % stem
    )
    assert stripped != text, (
        "%s: stripping changed nothing, so the byte judge measured the unwired file "
        "against itself" % stem
    )
    assert _sha256_text(stripped) == BASELINE_SHA256[stem], (
        "%s: stripping the wiring card must restore %s byte for byte (C-007); the "
        "execution-class behaviour difference this feature is allowed to introduce "
        "is exactly zero" % (stem, BASELINE_COMMIT)
    )


@pytest.mark.parametrize("stem", STAGE_STEMS)
def test_the_card_is_not_inside_another_section(stem):
    """The card sits after ``## User Input`` and before the next ``## `` heading."""
    heading = wiring_heading()
    lines = _read(_stage_path(stem)).split("\n")
    start, _end = _bounds(lines, heading)
    user_input = [i for i, line in enumerate(lines) if line.strip() == "## User Input"]
    assert len(user_input) == 1, "%s: expected one `## User Input` heading" % stem
    anchor = user_input[0]
    assert anchor < start, (
        "%s: the card must come after `## User Input` (R-9's placement)" % stem
    )
    between = [
        line
        for line in lines[anchor + 1:start]
        if re.match(r"^#{1,3} ", line)
    ]
    assert between == [], (
        "%s: the card must be the first heading block after `## User Input`, found "
        "%r before it" % (stem, between)
    )
