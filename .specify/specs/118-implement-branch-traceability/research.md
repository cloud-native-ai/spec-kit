# Research — Implement Declared-Branch Traceability（实现声明分支追溯）

**Stage**: Phase 0 of `/speckit.plan` | **Date**: 2026-11-30 | **Spec**: `requirements.md`
**Method**: one read-only codebase exploration pass (Explore subagent, 2026-11-30) over the surfaces this
feature touches, plus deterministic baseline measurements captured to `test-evidence/`.

## Findings

### F-1 — Implement skill insertion points (owner surface)

`skills/internal/implement-feature/SKILL.md` (446 lines; installed mirror byte-identical):

- **Step 0 — Baseline pre-flight** (lines 42–55) re-captures `<spec-dir>/baseline-*`,
  `<spec-dir>/notes/baseline-*` and `<spec-dir>/coverage-baseline.txt`; it captures **no entry commit
  SHA and no tree cleanliness**, so the entry baseline required by A-04 is a genuinely new capture.
- **Step 8 — Completion validation** (255–320) holds the Completion Gate re-validation bullet
  (259–266, including the run-scoped 3-strike counter written into `verification.md`), the closure
  verdict bullet (267–271) and the gate-premise decay bullet (273–279).
- **Step 9** (322–352) populates `verification.md` from the template and owns the closure-verdict call;
  its template owns the SC-status vocabulary.
- The NEW-test-name escalation is implement-resident as the runner comparison
  `--names-out <spec-dir>/baseline-failed.txt` + `comm -13` (181–208, § Test runs); the shape to copy
  is “named (position + reason), counted, never silently absorbed” — no separate gate-report artifact
  exists in this repository; the run's verification record and the gate item are the carriers.
- Guard pins that constrain edits: `tests/contract/test_baseline_preflight_contract.py` requires the
  Step 0 section to keep its glob roots, coverage baseline and provenance classes;
  `test_evidence_binding_contract.py` requires the template’s evidence section to stay between results
  and SC evaluation; `test_gate_wiring_081.py` pins Step 9 wiring; `test_test_entry_guard.py` forbids
  raw pytest invocations in `skills/`, `templates/`, `shared/`. All are satisfiable by additive edits.

### F-2 — Verification record carrier

`templates/verification-log-template.md` is a fixed-marker `key=value` record, not free-form:

- Baseline section (95–99) already declares `baseline_commit=[GIT_SHA_AT_RUN_START]` with the comment
  “recorded once, BEFORE any /speckit.implement work changes the tree”; there is **no tree-cleanliness
  field** anywhere (the closest is `baseline_mirror_check=clean` in Feature 042).
- Safe additive slots: `baseline_tree_clean=` in the Baseline section, and a new reading section after
  the SC rows and before Joint acceptance (the closure parser reads only `SC-*`, `RS-*`, `smoke_*`
  and the documented keys, so a `declared_branch_*` family is ignored by it).

### F-3 — Pre-Status-Flip Gate relationship

`shared/workflow/feature-integration.md` § Pre-Status-Flip Gate (46–66) enumerates items 1–7 and binds
`## Completion Gate` items as it binds DoD rows. The new reading needs **no edit there**: FR-005’s
allowed product classes do not include that file, RS-003 consumes it by pointer (“既有判据不改写”),
and Step 8 already cites the gate’s void rule. Editing it would violate the containment claim.

### F-4 — Deterministic checker precedent and placement

- 56 scripts live in `scripts/python/`; the majority use the shared `script_interface_cli` helper
  (grep importers). House pattern: `configure_parser` + `guard_argv` with the declared option list,
  `-h/--help` carrying `usage/options/side-effects/exit-codes`, `--version` one identity line,
  undeclared option → non-zero; exit codes 0 clean/accept, 1 finding/block, 2 input error.
- Tool-reuse check (Constitution XII): the `.specify/tools/` records (10 entries — build-summary-input,
  derive-utils, evidence-utils, feedback-utils, goal-utils, interview-utils, refresh-tools,
  sanitize-utils, sync-mirrors, trigger-utils) cover no branch enumeration; `sync-mirrors.py` is
  reused for mirror regeneration.
- CLI action structure: `surface-interface-check.py:564–568` (guard → parse → act → `sys.exit(main())`).
  The repository-root pattern — `parents[2]` with a `.specify` guard — lives in
  `closure-acceptance-check.py:278–281`; surface-interface-check resolves `--repo` or the cwd instead.
- **No registry or allowlist edit is needed for a new script**: `script-interface-definitions.md`
  derives candidates from `git ls-files '*.sh' '*.py'`; `tests/contract/test_mirror_parity_suite.py`
  auto-derives its parameters from `MIRROR_PAIRS`, so the new script is probed and mirror-checked
  automatically.
- Baseline-diff precedent: `scripts/python/bilingual-expression-check.py:376–417` computes
  `changed_paths(base)` as `git diff --name-only base..HEAD` ∪ `git status --porcelain` with a
  `merge_base()` helper — the closest reusable pattern. The checker needs added-line detail, so it
  parses `git diff -U0 <baseline> -- <path>` hunks (plus untracked files as wholly added).

### F-5 — Mirror and distribution mechanics

`scripts/python/sync-mirrors.py:93–100` pairs (six): `templates → .specify/templates` (commands
excluded), `skills/internal → .specify/skills/internal`, `skills/external → .specify/skills`,
`scripts → .specify/scripts` (strict extras), `shared → .specify/shared`,
`agents → .specify/agents/templates`; `PROJECTED_FILES` (115–129) is a closed list of six projected
pairs (three `python-version-bridge` scripts and three `bash-version-guard` scripts) — the new checker
is a plain byte copy. Direction is one-way (source → mirror). Measured baseline at plan time:
`--check` exit 0, every pair `ok` (`test-evidence/plan-mirror-baseline.txt`), so the Mirror Obligations
criterion is “no NEW drift against a measured-clean baseline”, not an unverified absolute.

### F-6 — Contract clause and data-model identifier grammar

- Clause grammar owner: `shared/definitions/contract-clause-definitions.md:13,28–53` — id `C-<digits>`
  with an optional single decimal suffix, canonical `**C-N**` at line start, optional list prefix
  tolerated, FR/SC citation as the trailing parenthetical. The owner defines six forms (canonical
  Markdown plus legacy and YAML); resolution recognizes all six read-only (`data-model.md` § Anchor
  resolution sources), while new authoring stays canonical. Recent siblings use per-file blocks
  (`C-1xx`, `C-2xx`, …) in `<topic>.contract.md` files (111, 113, 114).
- **No repo-level data-model identifier grammar exists** (114 uses `E-1…`, 113 `E-1…`, 111 `INV-…`).
  A-03 requires the plan to fix one for anchor resolution; this plan fixes `DM-\d{3}` as the
  data-model-branch anchor token, defined by a bold-token definition line or a table row’s first cell
  in `data-model.md`. Features that carry no `DM-` ids simply cannot cite data-model anchors until
  they adopt the grammar; FR and clause anchors remain available to them.

### F-7 — Documentation and packaging effects

`docs/reference/commands/implement.md` is a projection of the command template; this feature does not
edit command templates, so no docs churn. `.specify/skills.md` is not a registry. `pyproject.toml`
force-includes all of `scripts/`, so the new checker ships automatically to `specify init` consumers.
No new top-level directory is created: the checker lands in the existing `scripts/python/`; tests and
fixtures land under existing `tests/contract/` and `tests/fixtures/<topic>/` conventions.

### F-8 — Blocking risk review

- Probe registration: the skill carries two default-context probes; adding a probe would touch
  `shared/definitions/probe-definitions.md` and break a count pin — **no probe is added**.
- Test-name collisions: three contract tests scan scripts by regex families; the chosen test names
  (`test_declared_branch_traceability.py`, `test_declared_branch_check.py`) match none of the scanned
  patterns.
- The mirror `scripts → .specify/scripts` pair is strict: a mirror-only file is an ORPHAN, so the
  source is authored first and the mirror regenerated (`--write`).

## Design Decisions

- **D-1 — Checker**: new first-party stdlib script `scripts/python/declared-branch-check.py` with two
  actions (`collect`, `derive`), house CLI conventions, mirror via `sync-mirrors.py --write`.
- **D-2 — Two-file evidence design**: run-authored classification ledger
  (`test-evidence/declared-branch-classifications.json`) + checker-written inventory
  (`test-evidence/declared-branches.json`, regenerated wholesale). `verification.md` carries only the
  reading (three counts, untraceable named list, inventory path) per QA-5.
- **D-3 — Entry baseline**: Step 0 writes `baseline_commit` + `baseline_tree_clean` into
  `verification.md` before the first task; `derive` refuses a missing or dirty capture with a named
  first-capture failure (A-04) — never zero branches.
- **D-4 — Anchor resolution**: existence-based against the target feature’s own artifacts
  (`requirements.md` FR definition lines, `contracts/*.md` clause definitions, `data-model.md`
  `DM-NNN` definitions), plus a per-row justification (`justification`, REQUIRED non-empty on `new`
  rows, validated by C-107) carried by the ledger (QA-4). No cross-feature
  ids, task rows, comments, commit messages or test names resolve.
- **D-5 — Candidate enumeration over-approximates**: a closed branch-pattern family table in the
  checker (code conditionals/loop exits/exception handling/shell `case|when`; text conditional-rule
  tokens incl. CJK), with every candidate requiring a recorded `new | moved | excluded` classification
  and reason — precision is relocated from the pattern set to the recorded classification, so no
  candidate is silently dropped.
- **D-6 — Mirror dedup**: mirror-side paths are not counted as separate candidates when the paired
  canonical source also changed (import `MIRROR_PAIRS` from `sync-mirrors.py`; one owner, one
  mapping). Mirror consistency remains the mirror guard’s job.
- **D-7 — Containment edit surface**: only the three source files (skill, template, checker) + their
  mirrors + new tests/fixtures; `feature-integration.md` and all command templates stay untouched.

## Open Questions

None — all design points above are decidable from the spec, the constitution, or the measured
baseline. The requirements-side `Premises` reconciliation (descriptive text → `EP-NNN` ids) is an
in-passing correction under `shared/workflow/acceptance-hardening.md` § Runtime Stack; it is disclosed
in the plan and the stage receipt.