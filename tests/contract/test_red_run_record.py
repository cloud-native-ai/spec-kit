"""Structural contract guard for the red-run record — Feature 116, T005.

Subject: the owner definition (``shared/workflow/acceptance-hardening.md`` § Verification
Vocabulary), the declared carrier (``templates/verification-log-template.md``), the
conditional GATE-5 row (``templates/tasks-template.md`` § Completion Gate), the two
producing skills and the review audit pointer. The fixture matrix under
``tests/fixtures/red-run-evidence/`` exercises the owner validity rule through a
test-local classifier (the projection ``data-model.md`` § E-1 calls V1); the owner's own
structural assertions guard that classifier against drift.

Red-first (T006): this module is written before any production surface changes, so the
owner / carrier / gate / pointer legs are red on their first run and are recorded at that
moment in ``.specify/specs/116-red-run-evidence/notes/red-first-evidence.md`` and the
feature's ``verification.md``. The two fixture legs test the classifier itself and are
green on their first run — the declared non-red exception in this feature's tasks.md
§ Tests.

Contracts pinned here: red-run-record C-01…C-10 (owner half), claim-surfaces
C-11…C-18, additivity-distribution C-19 (added content assertions), C-26 (carrier
key-line counting).
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest

pytestmark = pytest.mark.contract

ROOT = Path(__file__).resolve().parents[2]
OWNER = ROOT / "shared" / "workflow" / "acceptance-hardening.md"
OWNER_MIRROR = ROOT / ".specify" / "shared" / "workflow" / "acceptance-hardening.md"
CARRIER = ROOT / "templates" / "verification-log-template.md"
TASKS_TEMPLATE = ROOT / "templates" / "tasks-template.md"
CREATE_TASKS = ROOT / "skills" / "internal" / "create-tasks" / "SKILL.md"
IMPLEMENT_FEATURE = ROOT / "skills" / "internal" / "implement-feature" / "SKILL.md"
REVIEW_SKILL = ROOT / "skills" / "internal" / "review-feature-quality" / "SKILL.md"
FIXTURES = ROOT / "tests" / "fixtures" / "red-run-evidence"

OWNER_POINTER = "shared/workflow/acceptance-hardening.md"
OWNER_ANCHOR = "§ Verification Vocabulary"
DEF_HEADING = "### The red-run record — five fields, one labeled block per red-first observation"
LABEL_PREFIX = "## Red-run record — "
FIELDS = (
    "red_run_command",
    "red_run_exit_code",
    "red_run_failing_count",
    "red_run_failing_names",
    "red_run_evidence_path",
)

ACCEPTED_FIXTURES = ("complete", "none-reported", "two-blocks")
#: shell-checkable invalid fixtures the GATE row's own commands must reject
GATE_INVALID_FIXTURES = (
    "two-blocks-missing-key",
    "missing-command",
    "missing-exit-code",
    "missing-failing-count",
    "missing-failing-names",
    "missing-evidence-path",
    "empty-command",
    "exit-zero",
    "zero-failing",
    "unresolved-evidence-path",
    "duplicate-key",
    "orphan-key",
)
#: classifier-side negatives with the field/element their rejection must name
CLASSIFIER_INVALID = {
    "two-blocks-missing-key": "red_run_failing_names",
    "missing-command": "red_run_command",
    "missing-exit-code": "red_run_exit_code",
    "missing-failing-count": "red_run_failing_count",
    "missing-failing-names": "red_run_failing_names",
    "missing-evidence-path": "red_run_evidence_path",
    "empty-command": "red_run_command",
    "exit-zero": "red_run_exit_code",
    "zero-failing": "red_run_failing_count",
    "names-count-mismatch": "red_run_failing_names",
    "names-unsorted": "red_run_failing_names",
    "names-duplicated": "red_run_failing_names",
    "unresolved-evidence-path": "red_run_evidence_path",
    "duplicate-key": "red_run_command",
    "orphan-key": "orphan",
}


def _text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _section(text: str, heading_re: str) -> str:
    start = re.search(heading_re, text, re.M)
    assert start, "heading %r not found" % heading_re
    lines = text[start.end():].splitlines(keepends=True)
    in_fence = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and re.match(r"^#{2,3}\s", line):
            return "".join(lines[:i])
    return "".join(lines)


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def _strip_comments(s: str) -> str:
    """Normalization declared for the carrier's `# `-prefixed, wrapped sentences."""
    return _norm("\n".join(re.sub(r"^\s*#\s?", "", line) for line in s.splitlines()))


def _owner_subsection() -> str:
    return _section(_text(OWNER), r"(?m)^%s\s*$" % re.escape(DEF_HEADING))


# --------------------------------------------------------------------------- #
# C-01 / C-19 owner half — one definition point, five fields, block grammar,
# and the smoke record's statements kept intact
# --------------------------------------------------------------------------- #

def test_owner_definition_elements_present_once():
    text = _text(OWNER)
    assert text.count(DEF_HEADING) == 1, (
        "the red-run record must be defined exactly once, under § Verification Vocabulary"
    )
    sec = _owner_subsection()
    for field in FIELDS:
        assert "`%s`" % field in sec, "owner definition lost the field %r" % field
    assert LABEL_PREFIX in sec, "owner lost the labeled-block grammar line"
    assert not re.search(r"(?m)^red_run_[a-z_]+=", text), (
        "the owner defines fields in prose/tables; an anchored key line here is a second form"
    )
    # C-19 owner half: smoke record three field rows (row level), exactly-one
    # statement and the exit-code rule sentence stay present and unedited.
    smoke = _section(text, r"(?m)^### The smoke record — three fields, exactly one per feature\s*$")
    for field in ("smoke_command", "smoke_exit_code", "smoke_evidence_path"):
        rows = [ln for ln in smoke.splitlines()
                if re.match(r"^\|\s*`%s`\s*\|" % re.escape(field), ln)]
        assert len(rows) == 1, "smoke record field %r must keep exactly one table row" % field
    flat = _norm(smoke)
    assert "### The smoke record — three fields, exactly one per feature" in text, (
        "the smoke record's exactly-one statement must stay in its heading")
    assert "A second `smoke_command=` line is a defect" in flat
    assert "`0` for a feature claiming `Implemented`" in flat


def test_owner_mirror_identity():
    for path in (OWNER, OWNER_MIRROR):
        assert DEF_HEADING in _text(path), "%s must carry the owner definition" % path
    assert OWNER.read_bytes() == OWNER_MIRROR.read_bytes(), (
        "owner and its .specify mirror must be byte-identical (FR-009)"
    )


# --------------------------------------------------------------------------- #
# C-02…C-07 / C-10 — the rules the owner must state
# --------------------------------------------------------------------------- #

def test_owner_validity_rule_and_claim_rule():
    flat = _norm(_owner_subsection())
    required = (
        # C-02 — executed command, verbatim
        "the command actually executed, verbatim",
        "a rewritten, normalized or composite-after-the-fact command MUST NOT be recorded",
        # C-03 — the five validity legs
        "all five keys appear exactly once",
        "`red_run_command` is non-empty",
        "`red_run_exit_code` is non-zero",
        "`red_run_failing_count` is a positive integer",
        "`red_run_evidence_path` resolves to an existing, non-empty file",
        # C-04 — failing names / none-reported sentinel
        "sorted and de-duplicated, comma-separated",
        "MUST equal `red_run_failing_count`",
        "`none reported:` followed by the basis",
        # C-05 — claim rule
        "`unsupported`",
        "MUST NOT be read, counted or reported as red-first evidence",
        # C-06 — capture at the moment
        "captured at the moment the red run happens",
        "MUST NOT be written after the implementation has landed",
        "a re-run against a tree changed since the observation",
        # C-07 — teeth-check distinction
        "`teeth-check`",
        "MUST NOT be referenced by any claim as temporal red-first evidence",
        # C-10 — forward-only
        "predate this schema MUST NOT be rewritten",
    )
    missing = [phrase for phrase in required if phrase not in flat]
    assert not missing, "owner § The red-run record is missing rule sentences: %r" % missing


# --------------------------------------------------------------------------- #
# C-03 / C-04 fixtures — the test-local classifier (V1) and the zero-misaccept count
# --------------------------------------------------------------------------- #

def _classify(path: Path) -> dict:
    """V1 — the owner validity rule projected locally. The owner path wins on disagreement."""
    blocks: list[dict] = []
    cur: dict | None = None
    orphan_keys: list[str] = []
    key_lines = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            if cur is not None:
                blocks.append(cur)
                cur = None
            if line.startswith(LABEL_PREFIX):
                cur = {"label": line[len(LABEL_PREFIX):].strip(), "keys": {}}
            continue
        m = re.match(r"^(red_run_[a-z_]+)=(.*)$", line)
        if not m:
            continue
        key_lines += 1
        if cur is None:
            orphan_keys.append(m.group(1))
        else:
            cur["keys"].setdefault(m.group(1), []).append(m.group(2))
    if cur is not None:
        blocks.append(cur)

    if not blocks:
        if key_lines or orphan_keys:
            return {"kind": "rejected",
                    "reasons": ["orphan key line(s) outside any labeled block: %r" % orphan_keys]}
        return {"kind": "no-claim", "reasons": []}
    if orphan_keys:
        return {"kind": "rejected",
                "reasons": ["orphan key line(s) outside any labeled block: %r" % orphan_keys]}

    reasons: list[str] = []
    for block in blocks:
        label = block["label"]
        keys = block["keys"]
        for field in FIELDS:
            occurrences = len(keys.get(field, []))
            if occurrences != 1:
                reasons.append("block %r: expected exactly one %s line, found %d"
                               % (label, field, occurrences))
        command = (keys.get("red_run_command") or [""])[0]
        if not command.strip():
            reasons.append("block %r: red_run_command is empty" % label)
        exit_code = (keys.get("red_run_exit_code") or [""])[0]
        if not re.fullmatch(r"[1-9][0-9]*", exit_code):
            reasons.append("block %r: red_run_exit_code=%r is not a non-zero integer"
                           % (label, exit_code))
        count = (keys.get("red_run_failing_count") or [""])[0]
        if not re.fullmatch(r"[1-9][0-9]*", count):
            reasons.append("block %r: red_run_failing_count=%r is not a positive integer"
                           % (label, count))
        names = (keys.get("red_run_failing_names") or [""])[0]
        if names.startswith("none reported:"):
            if not names[len("none reported:"):].strip():
                reasons.append("block %r: none reported: sentinel carries no basis" % label)
        else:
            entries = [entry.strip() for entry in names.split(",")]
            if any(not entry for entry in entries):
                reasons.append("block %r: red_run_failing_names has an empty entry" % label)
            if entries != sorted(entries):
                reasons.append("block %r: red_run_failing_names is not sorted" % label)
            if len(set(entries)) != len(entries):
                reasons.append("block %r: red_run_failing_names has duplicates" % label)
            if count.isdigit() and len(entries) != int(count):
                reasons.append("block %r: red_run_failing_names has %d entries, count says %s"
                               % (label, len(entries), count))
        evidence = (keys.get("red_run_evidence_path") or [""])[0]
        capture = ROOT / evidence
        if not evidence or not capture.is_file() or capture.stat().st_size == 0:
            reasons.append("block %r: red_run_evidence_path=%r resolves to no non-empty file"
                           % (label, evidence))
    return {"kind": "accepted" if not reasons else "rejected", "reasons": reasons}


def test_fixture_matrix_classification():
    verdicts = {case: _classify(FIXTURES / case / "verification.md")
                for case in sorted(p.name for p in FIXTURES.iterdir() if p.is_dir())}
    assert len(verdicts) == 19, "expected the 19 declared fixtures, found %r" % sorted(verdicts)
    for case in ACCEPTED_FIXTURES:
        assert verdicts[case]["kind"] == "accepted", (
            "%r must be accepted; classifier said %r" % (case, verdicts[case]))
    assert verdicts["no-claim"]["kind"] == "no-claim", (
        "a feature making no claim carries zero blocks and no rejection; got %r"
        % verdicts["no-claim"])
    for case, expected_fragment in CLASSIFIER_INVALID.items():
        assert verdicts[case]["kind"] == "rejected", (
            "%r must be rejected; classifier said %r" % (case, verdicts[case]))
        joined = " | ".join(verdicts[case]["reasons"])
        assert expected_fragment in joined, (
            "%r rejection must name %r; reasons: %s" % (case, expected_fragment, joined))


def test_fixture_misaccept_zero():
    misaccepted = []
    wrong_rejects = []
    for case in sorted(CLASSIFIER_INVALID):
        if _classify(FIXTURES / case / "verification.md")["kind"] != "rejected":
            misaccepted.append(case)
    for case in ACCEPTED_FIXTURES:
        if _classify(FIXTURES / case / "verification.md")["kind"] != "accepted":
            wrong_rejects.append(case)
    assert not misaccepted, "invalid fixtures accepted (mis-accept count must be 0): %r" % misaccepted
    assert not wrong_rejects, "valid fixtures rejected: %r" % wrong_rejects


# --------------------------------------------------------------------------- #
# C-08 — every claim surface reaches the owner by pointer; no second definition
# --------------------------------------------------------------------------- #

def test_claim_surface_pointers():
    for path in (CARRIER, CREATE_TASKS, IMPLEMENT_FEATURE):
        text = _text(path)
        assert OWNER_POINTER in text, "%s must reach the owner by path" % path.name
        assert OWNER_ANCHOR in text, "%s must reach the owner by section anchor" % path.name
    hits: list[str] = []
    for tree in ("shared", "templates", "skills"):
        for path in sorted((ROOT / tree).rglob("*.md")):
            if path in (OWNER, CARRIER):
                continue  # the owner and its declared carrier are the allowed definition homes
            for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if re.match(r"^red_run_[a-z_]+=", line) or line.startswith(LABEL_PREFIX):
                    hits.append("%s:%d" % (path.relative_to(ROOT), lineno))
    assert not hits, (
        "framework source carries anchored red-run definition lines outside the owner and "
        "the declared carrier (C-08/SC-003): %r" % hits[:10]
    )


# --------------------------------------------------------------------------- #
# C-11 / C-12 / C-13 — the producing surfaces
# --------------------------------------------------------------------------- #

def test_tasks_and_implement_pointers():
    ct = _text(CREATE_TASKS)
    lines = ct.splitlines()
    start = next(i for i, line in enumerate(lines)
                 if "`<spec-dir>/notes/red-first-evidence.md`" in line)
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("- ")), len(lines))
    bullet = _norm("\n".join(lines[start:end]))
    assert "red-run record captured at the moment of the run" in bullet, (
        "the create-tasks landing point must be the record captured at the moment of the run:\n%s"
        % bullet)
    assert OWNER_POINTER in bullet and OWNER_ANCHOR in bullet, (
        "the landing point must reach the owner by pointer, never restate the fields")
    assert "quote the gate row verbatim" in bullet, (
        "the existing gate-quote rule must be retained")
    assert "red_run_" not in ct, "create-tasks must not restate the field set (C-08)"
    flat_ct = _norm(ct)
    assert "Red-first emission duty" in flat_ct, (
        "create-tasks must state the Tests-Mode emission duty (C-11)")
    assert "`templates/tasks-template.md` § Completion Gate" in flat_ct, (
        "the emission duty must point at the gate row skeleton")
    assert "migration/regression exceptions" in flat_ct

    impl = _text(IMPLEMENT_FEATURE)
    start = impl.index("**TDD with failure attribution first**")
    end = impl.index("**Validate every project-side regen/build command**", start)
    tdd = _norm(impl[start:end])
    assert "red-run record" in tdd and "at that moment" in tdd, (
        "the implement TDD section must require the record at the moment of the red run:\n%s" % tdd)
    assert OWNER_POINTER in tdd and OWNER_ANCHOR in tdd, (
        "the capture duty must reach the owner by pointer")
    assert "notes/red-first-evidence.md" in tdd and "verification.md" in tdd, (
        "the capture duty must name both landing points")
    assert "MUST NOT produce red-first evidence" in tdd
    assert "red_run_" not in impl, "implement-feature must not restate the field set (C-08)"


# --------------------------------------------------------------------------- #
# C-09 / C-14 — the carrier block form (and C-19's carrier exit-code sentence)
# --------------------------------------------------------------------------- #

def test_carrier_keys_and_presence_condition():
    text = _text(CARRIER)
    assert LABEL_PREFIX in text, "the carrier must carry the labeled-block form"
    for field in FIELDS:
        occurrences = len(re.findall(r"(?m)^%s=" % re.escape(field), text))
        assert occurrences == 1, (
            "carrier key %r must appear exactly once as a key line; found %d"
            % (field, occurrences))
    flat = _norm(text)
    for phrase in (
        "exactly when the feature claims red-first",
        "zero blocks",
        "sorted and de-duplicated, comma-separated",
        "`none reported:` followed by the basis",
        "declared projection",
        "may not widen any value domain",
        OWNER_POINTER,
        OWNER_ANCHOR,
    ):
        assert phrase in flat, "carrier lost the required statement %r" % phrase
    # C-19 carrier half — the smoke exit-code rule stays, matched after the declared
    # normalization (strip the `# ` comment prefixes, join the wrapped lines).
    assert ("`smoke_exit_code` MUST be 0 for a feature claiming `Implemented`"
            in _strip_comments(text))


# --------------------------------------------------------------------------- #
# C-15 / C-16 / C-17 — the conditional gate row, extracted and executed
# --------------------------------------------------------------------------- #

def _gate5_row() -> str:
    rows = [line for line in _text(TASKS_TEMPLATE).splitlines() if line.startswith("- GATE-5:")]
    assert len(rows) == 1, "templates/tasks-template.md must carry exactly one GATE-5 row"
    return rows[0]


def _extract(row: str, literal: str) -> str:
    pattern = re.escape(literal)
    match = re.search(r"`(%s)`" % pattern, row)
    assert match, "GATE-5 row does not carry the command %r as written" % literal
    return match.group(1)


def _run(fixture: Path, command: str) -> subprocess.CompletedProcess:
    target = fixture / "verification.md"
    rewritten = command.replace("verification.md", str(target.relative_to(ROOT)))
    return subprocess.run(["bash", "-c", rewritten], cwd=str(ROOT),
                          capture_output=True, text=True)


def _gate_checks(fixture: Path) -> list[tuple[str, bool, str]]:
    row = _gate5_row()
    awk_cmd = _extract(
        row,
        "awk 'function full() { return c[\"red_run_command\"]==1 && c[\"red_run_exit_code\"]==1 "
        "&& c[\"red_run_failing_count\"]==1 && c[\"red_run_failing_names\"]==1 && "
        "c[\"red_run_evidence_path\"]==1 } /^## / { if (n>0 && !full()) bad=1; if ($0 ~ "
        "/^## Red-run record — /) { n++; delete c; inblk=1 } else { inblk=0 } next } "
        "/^red_run_(command|exit_code|failing_count|failing_names|evidence_path)=/ { if (!inblk) "
        "{ bad=1; next } split($0, kv, \"=\"); c[kv[1]]++ } END { if (n==0 || (inblk && !full())) "
        "bad=1; exit bad }' verification.md")
    checks: list[tuple[str, bool, str]] = []
    proc = _run(fixture, awk_cmd)
    checks.append(("A", proc.returncode == 0, proc.stdout + proc.stderr))

    for tag, all_literal, pattern_literal in (
        ("B", "grep -cE '^red_run_exit_code=' verification.md",
         "grep -cE '^red_run_exit_code=[1-9][0-9]*$' verification.md"),
        ("C", "grep -cE '^red_run_failing_count=' verification.md",
         "grep -cE '^red_run_failing_count=[1-9][0-9]*$' verification.md"),
        ("E", "grep -cE '^red_run_command=' verification.md",
         "grep -cE '^red_run_command=.+' verification.md"),
    ):
        all_cmd = _extract(row, all_literal)
        pattern_cmd = _extract(row, pattern_literal)
        total = _run(fixture, all_cmd)
        matched = _run(fixture, pattern_cmd)
        equal = (total.returncode == 0 and matched.returncode == 0
                 and total.stdout.strip() == matched.stdout.strip()
                 and total.stdout.strip() != "0")
        checks.append((tag, equal,
                       "all=%r matched=%r" % (total.stdout.strip(), matched.stdout.strip())))

    d_cmd = _extract(row, "grep -oE '^red_run_evidence_path=.*' verification.md")
    proc = _run(fixture, d_cmd)
    values = [line.split("=", 1)[1] for line in proc.stdout.splitlines() if "=" in line]
    paths_ok = bool(values) and all(
        (ROOT / value).is_file() and (ROOT / value).stat().st_size > 0 for value in values)
    checks.append(("D", paths_ok, "values=%r" % values))
    return checks


def test_gate_row_present_and_conditional():
    row = _gate5_row()
    flat = _norm(row)
    assert "emit only when the feature claims red-first" in flat, (
        "the GATE-5 row must declare its emission condition (C-15)")
    assert "deletes this row" in flat, "a feature making no claim must delete the row"
    assert OWNER_POINTER in row and OWNER_ANCHOR in flat, (
        "the gate row must cite the condition set's owner without restating the schema")
    assert "naming the missing or invalid element" in flat and "blocks implement closure" in flat, (
        "the row must carry the failure semantics (C-17)")
    assert "never downgraded to a self-disclosure" in flat
    assert "names/count agreement" in flat and "same test set" in flat, (
        "the row must carry the RUN→READ duties")

    for case in ACCEPTED_FIXTURES:
        failing = [tag for tag, ok, _ in _gate_checks(FIXTURES / case) if not ok]
        assert not failing, "complete fixture %r must pass every gate check; failed %r" % (
            case, failing)
    for case in GATE_INVALID_FIXTURES:
        results = _gate_checks(FIXTURES / case)
        assert not all(ok for _, ok, _ in results), (
            "invalid fixture %r slipped through every shell check: %r" % (case, results))


# --------------------------------------------------------------------------- #
# C-18 — the audit pointer in the review skill
# --------------------------------------------------------------------------- #

def test_review_pointer():
    text = _text(REVIEW_SKILL)
    start = text.index("5. **Acceptance honesty**")
    nxt = re.search(r"(?m)^#{2,3}\s", text[start:])
    clause = _norm(text[start:start + nxt.start()] if nxt else text[start:])
    assert "a status claim, a coverage number and a red-first record" in clause, (
        "the existing Acceptance honesty wording must stay")
    assert OWNER_POINTER in clause and OWNER_ANCHOR in clause, (
        "the red-first clause must reach the owner by pointer (C-18)")
    assert "`P0`" in clause and "unsupported" in clause
    assert "red_run_" not in text, "the review skill must not restate the field set"