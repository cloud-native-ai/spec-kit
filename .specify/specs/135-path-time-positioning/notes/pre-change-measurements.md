# Pre-change measurements — 135-path-time-positioning (implement stage, PKG-1 / T001, 2026-12-22)

All readings re-derived read-only in this worktree before any implementation edit
(worktree HEAD `ad0130a15034d2949841f56586e26082b82babadc83`; branch `135-path-time-positioning`;
task-row premise SHA = plan commit `366986a261864da63f57a8758c5c3c41d7107957`; commands repo-root relative).

## Counts and frozen premises

```text
$ grep -cE '^- \*\*FR-[0-9]{3}\*\*:' .specify/specs/135-path-time-positioning/requirements.md
23
$ grep -cE '^- \*\*SC-[0-9]{3}\*\*:' .specify/specs/135-path-time-positioning/requirements.md
10
$ grep -cE '^- \*\*C-[0-9]+\*\*' .specify/specs/135-path-time-positioning/contracts/*.md
.specify/specs/135-path-time-positioning/contracts/declaration-and-wiring.contract.md:14
.specify/specs/135-path-time-positioning/contracts/engine-interface.contract.md:15
.specify/specs/135-path-time-positioning/contracts/grammar-and-anchors.contract.md:19
.specify/specs/135-path-time-positioning/contracts/positioning-semantics.contract.md:14
# 62 clauses = 14 + 19 + 15 + 14 (C-01…C-62)
$ awk '/^### Expected Artifact Set/,/^### Mirror Obligations/' .specify/specs/135-path-time-positioning/plan.md | grep -c '^| `'
74
$ tail -1 .specify/specs/135-path-time-positioning/test-evidence/fact-impact-sweep.txt
# Summary: affected 4 nodes (F-6 x3, F-7 x1); all other hits coincidental (see plan.md § Fact Impact Sweep)
$ wc -l shared/declarations/contract.yaml && tail -1 shared/declarations/contract.yaml
121 shared/declarations/contract.yaml
skill-delegation: shared/declarations/facts/skill-delegation.yaml
$ ls shared/declarations/facts/*.yaml | wc -l
52
$ wc -l shared/definitions/framework-map.md
81 shared/definitions/framework-map.md
$ ls -d skills/external/*/ | wc -l; ls -d skills/internal/*/ | wc -l; find skills/external skills/internal -maxdepth 2 -name SKILL.md | wc -l
18
43
61
$ wc -l tests/contract/test_declaration_facts.py tests/contract/test_structure_review_declarations.py tests/contract/test_skill_delegation_surfaces_contract.py tests/contract/test_stage_class_wiring.py
  523 tests/contract/test_declaration_facts.py
  462 tests/contract/test_structure_review_declarations.py
  441 tests/contract/test_skill_delegation_surfaces_contract.py
  585 tests/contract/test_stage_class_wiring.py
 2011 total
$ for f in new deliverables; do test -e "$f" && echo "exists $f" || echo "absent $f"; done
absent shared/definitions/path-time-positioning-definitions.md
absent .specify/shared/definitions/path-time-positioning-definitions.md
absent shared/declarations/facts/path-time-positioning.yaml
absent .specify/shared/declarations/facts/path-time-positioning.yaml
absent scripts/python/path-time-positioning.py
absent .specify/scripts/python/path-time-positioning.py
absent tests/contract/test_path_time_positioning_owner.py
absent tests/contract/test_path_time_positioning_grammar.py
absent tests/contract/test_path_time_positioning_engine.py
absent tests/contract/test_path_time_positioning_declarations.py
absent tests/contract/test_path_time_positioning_wiring.py
absent tests/integration/test_path_time_positioning_init.py
$ python3 scripts/python/sync-mirrors.py --check
rc=0 (templates 23 / skills/external 540 / skills/internal 163 / agents 20 / scripts 145 / shared 150 byte-identical + 6 projection ok)
$ python3 scripts/python/regen-command-copies.py --check
rc=0 (OK: all per-tool command copies match the source templates.)
```

## Gitignore Discipline (T001 checkpoint)

`python3 .specify/scripts/python/gitignore-gate.py check-ignore` readings (command rc=1 because the
intended-deliverable paths are deliberately not ignored):

```text
$ python3 .specify/scripts/python/gitignore-gate.py check-ignore .specify/specs/135-path-time-positioning/notes .specify/specs/135-path-time-positioning/test-evidence .specify/.tmp
{"results":[{"path":".specify/specs/135-path-time-positioning/notes","verdict":"not-ignored"},{"path":".specify/specs/135-path-time-positioning/test-evidence","verdict":"not-ignored"},{"path":".specify/.tmp","verdict":"ignored"}]}
rc=1
```

Classification:

- `.specify/specs/135-path-time-positioning/notes/` — intended deliverable (dated spec-subtree record); `not-ignored` admits it.
- `.specify/specs/135-path-time-positioning/test-evidence/` — intended deliverable (dated spec-subtree evidence); `not-ignored` admits it.
- `.specify/specs/135-path-time-positioning/verification.md` — intended deliverable (read earlier in the same call set: `not-ignored`).
- `.specify/.tmp/` — sanctioned scratch root; `ignored` under `.specify/.gitignore` (`.tmp/`); first-written scratch paths must land under it and stay untracked.

## Failure-name baseline contract (pointer)

Baseline path / capture flag / comparison form owner: `.specify/skills/internal/implement-feature/SKILL.md` § Test runs
(pointer, not restated here). The implement-entry E2 baseline capture (single lifetime slot) is recorded at
`test-evidence/e2-baseline-run.txt` with its transport row at `test-evidence/implement.jsonl` (seq=1, slot=baseline).
The targeted implement-entry failure-name baseline (T011) lands at `test-evidence/baseline-failed-implement.txt`.

## Post-red / baseline captures (T010 / T011)

- T010 red-first run (pre-implementation tree): command + full output + exit status captured once at
  `test-evidence/red-first-2026-12-22.txt`; exit 1; 55 failing / 55 collected; all 55 failure reasons
  `AssertionError: missing subject: <deliverable path>`; block recorded in `verification.md`
  `## Red-run record — 135-path-time-positioning` and `notes/red-first-evidence.md`.
- T011 implement-entry failure-name baseline: command is the 24-module targeted set from tasks.md T011 with
  `--names-out .specify/specs/135-path-time-positioning/test-evidence/baseline-failed-implement.txt`
  (capture flag `--names-out`; comparison form `LC_ALL=C comm -13 <baseline> <current>`, owner:
  `.specify/skills/internal/implement-feature/SKILL.md` § Test runs). Reading: rc 1, 57 failed / 638 passed
  (55 new guard failures + 2 pre-existing baseline failures also present in E2 `baseline-failed.txt`:
  `test_evidence_findings_schema.py::TestCF13FeedbackPackageExclusion::test_package_zip_contains_no_evidence_paths`,
  `test_pinning_owner_page.py::test_dated_records_untouched`); names sha256
  `76a5100de419e2bb90f2194bc3131178aa25e5967ffd030706e253fc20e6c2e8`.
- First-written scratch path for T011 output: `.specify/.tmp/pkg1-t011.out` (check-ignore verdict for
  `.specify/.tmp`: `ignored`; kept untracked).
