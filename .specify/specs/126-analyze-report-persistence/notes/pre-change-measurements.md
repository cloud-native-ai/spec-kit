# Pre-change measurements — 126-analyze-report-persistence (T001)

**Date**: 2026-12-23 (re-derivation on this tree of tasks-row premises dated 2026-12-16)
**Stage**: implement / pkg1 / Setup (T001)
**Tree**: HEAD `e8280176b431` (worktree `126-analyze-report-persistence`, pre-source-edit; working tree clean at capture)
**Feature base**: `3152eaa21`
**Ignore check**: all planned new paths reported `not-ignored` by `scripts/python/gitignore-gate.py check-ignore` (rc 1 = none ignored; every path returned `"verdict":"not-ignored"`).

Failure-name baseline path, the `--names-out` capture flag and the name-level `comm -13`
comparison form are owned by `.specify/skills/internal/implement-feature/SKILL.md`
§ Test runs (pointer, not restated).

## 1. Requirement / criterion / clause counts

```text
$ grep -cE '^- \*\*FR-[0-9]{3}\*\*:' .specify/specs/126-analyze-report-persistence/requirements.md
23
$ grep -cE '^- \*\*SC-[0-9]{3}\*\*:' .specify/specs/126-analyze-report-persistence/requirements.md
10
$ for f in .specify/specs/126-analyze-report-persistence/contracts/*.md; do printf '%s: ' "$f"; grep -cE '^- \*\*C-[0-9]{2}\*\*' "$f"; done
.specify/specs/126-analyze-report-persistence/contracts/digest-and-checker.contract.md: 5
.specify/specs/126-analyze-report-persistence/contracts/guard-and-boundary.contract.md: 6
.specify/specs/126-analyze-report-persistence/contracts/ledger-records.contract.md: 9
.specify/specs/126-analyze-report-persistence/contracts/owner-and-wiring.contract.md: 7
.specify/specs/126-analyze-report-persistence/contracts/persistence-carrier.contract.md: 6
```

Sum: FR 23 / SC 10 / clauses 5+6+9+7+6 = 33 (C-01…C-33 contiguous).

## 2. Analyze-face stale `--spec <spec-dir>` files (7)

Scoped to the 7 analyze faces (source skill, mirror, command template, 4 per-tool copies):

```text
$ grep -rlE 'account-clause-coverage\.py --spec ' skills/internal/analyze-artifacts/SKILL.md .specify/skills/internal/analyze-artifacts/SKILL.md templates/commands/analyze.md .claude/commands/speckit.analyze.md .github/prompts/speckit.analyze.prompt.md .qoder/commands/speckit.analyze.md .opencode/command/speckit.analyze.md | sort
.claude/commands/speckit.analyze.md
.github/prompts/speckit.analyze.prompt.md
.opencode/command/speckit.analyze.md
.qoder/commands/speckit.analyze.md
skills/internal/analyze-artifacts/SKILL.md
.specify/skills/internal/analyze-artifacts/SKILL.md
templates/commands/analyze.md
```

Naive whole-spec-dir grep also matches defect documentation (not an analyze face):

```text
$ grep -rlE 'account-clause-coverage\.py --spec ' .specify/specs/126-analyze-report-persistence | sort
.specify/specs/126-analyze-report-persistence/plan.md
.specify/specs/126-analyze-report-persistence/requirements.md
.specify/specs/126-analyze-report-persistence/research.md
.specify/specs/126-analyze-report-persistence/tasks.md
.specify/specs/126-analyze-report-persistence/test-evidence/clarify-facts.txt
.specify/specs/126-analyze-report-persistence/test-evidence/measurements-2026-12-16.txt
.specify/specs/126-analyze-report-persistence/test-evidence/research-measurements.txt
```

## 3. Anchor lines

```text
$ grep -n 'strictly read-only on artifacts\|findings JSONL\|wrap-up engine entries\|account-clause-coverage.py --spec' skills/internal/analyze-artifacts/SKILL.md
21:The skill is **strictly read-only on artifacts**: it modifies no artifact. (The single
22:sanctioned exception is the wrap-up engine entries — Run Determination / Exec Quant /
34:  `MEDIUM`/`LOW` round-1 finding as a **residue row** in the findings JSONL — `status` plus a
55:- **Bounded worker output**: a worker returns findings as structured records only (id / category / claim / severity / locations / evidence) in the findings JSONL; narrative duplicated from the artifacts does not belong in worker output.
110:python3 .specify/scripts/python/account-clause-coverage.py --spec <spec-dir>

$ grep -n 'No file writes' skills/internal/analyze-artifacts/references/validation-and-report.md
76:Output a Markdown report. **No file writes.**

$ grep -n 'account-clause-coverage.py --spec\|no artifact writes\|read-only \*\*on artifacts\*\*\|sanctioned bookkeeping exception' templates/commands/analyze.md
50:`/speckit.analyze` performs a strictly read-only cross-artifact consistency and quality analysis across `requirements.md`, `plan.md`, `tasks.md`, and feature metadata — read-only **on artifacts**; the single sanctioned exception is the Wrap-up bookkeeping entries defined by the skill's read-only clause — it MUST run only after `/speckit.tasks` has produced a complete `tasks.md`.
54:- **Inputs**: ... The fixed coverage step runs `scripts/python/account-clause-coverage.py --spec <spec-dir>` read-only (never `--freeze`) and its verdict feeds the report. ...
55:- **Outputs**: one compact findings report, no artifact writes — the Wrap-up's engine entries (Run Determination / Exec Quant / Feedback Record) are the single sanctioned bookkeeping exception — ...

$ grep -n 'findings 报告正文' skills/external/sdd-loop-driver/references/stage-prompts.md skills/external/sdd-loop-driver/references/dispatch-recipes.md
skills/external/sdd-loop-driver/references/stage-prompts.md:92:2. **产物核验（充分条件之一）**：`git log` 出现该阶段的新增提交；... analyze 阶段 → findings 报告正文输出于本次阶段日志——只读命令不产新提交，哨兵 + 报告正文即产物，git log 新增提交对该阶段不作要求；...
skills/external/sdd-loop-driver/references/dispatch-recipes.md:199:  - **analyze 门**：产物 = findings 报告正文（只读命令，不产新提交）；门判据 = 报告中 CRITICAL/HIGH 发现为零或已处置。

$ grep -n 'Strictly read-only' docs/reference/commands/analyze.md
74:- **Strictly read-only** — does not modify any files

$ grep -n '^| Feature specs ' shared/definitions/framework-map.md
63:| Feature specs | `.specify/specs/<ID>-<slug>/` | requirements / plan / tasks / verification per feature; a split parent MAY hold `slices/<slice-dir>/` ...; no goal/team subdirectory — the definition kinds live in the archive layers above |
```

Incremental re-check payload anchor (`dispatch-recipes.md` lines 36–48) was read for T021/T022 reference; lines 36–48 contain the analyze-wave concurrency payload and are preserved by this line.

## 4. Engine CLI facts (`account-clause-coverage.py`)

```text
$ python3 .specify/scripts/python/account-clause-coverage.py --spec .specify/specs/125-gitignore-discipline
error: unrecognized option: --spec
spec_rc=2

$ python3 .specify/scripts/python/account-clause-coverage.py --spec-dir .specify/specs/125-gitignore-discipline
spec_dir_rc=0
spec-dir: .specify/specs/125-gitignore-discipline
corpus:   .specify/specs/*/contracts/*
...
0 error(s), 1 warning(s)
status: ok
```

Note (premise correction): the tasks-row premise suggested rc=1 for 125's own accounting;
on this tree the run returns rc=0 (`status: ok`). Parameter parsing is accepted (not exit 2),
which is the fact this task needs; the stale `--spec` form returns exit 2 with
`error: unrecognized option: --spec`.

## 5. Mirror and command-copy baseline

```text
$ python3 scripts/python/sync-mirrors.py --check
OK: all per-tool command copies match the source templates.
ok    templates/ == .specify/templates/ (23 files, byte-identical)
ok    skills/external/ == .specify/skills/ (540 files, byte-identical)
ok    skills/internal/ == .specify/skills/internal/ (163 files, byte-identical)
ok    agents/ == .specify/agents/templates/ (20 files, byte-identical)
ok    scripts/ == .specify/scripts/ (140 files, byte-identical)
projected[bash-version-guard] .specify/scripts/bash/check-prerequisites.sh <- scripts/bash/check-prerequisites.sh: ok
projected[bash-version-guard] .specify/scripts/bash/generate-instructions.sh <- scripts/bash/generate-instructions.sh: ok
projected[bash-version-guard] .specify/scripts/bash/run-tests.sh <- scripts/bash/run-tests.sh: ok
projected[python-version-bridge] .specify/scripts/python/script-interface-check.py <- scripts/python/script-interface-check.py: ok
projected[python-version-bridge] .specify/scripts/python/script_interface_cli.py <- scripts/python/script_interface_cli.py: ok
projected[python-version-bridge] .specify/scripts/python/sync-mirrors.py <- scripts/python/sync-mirrors.py: ok
ok    shared/ == .specify/shared/ (140 files, byte-identical)
sync_rc=0

$ python3 scripts/python/regen-command-copies.py --check
OK: all per-tool command copies match the source templates.
regen_rc=0
```

## 6. Pinned guard literals (existing tests; read-only)

```text
$ grep -n '"--spec" in line\|"--freeze" not in line' tests/contract/test_clause_coverage.py
1078:        assert "--spec" in line, f"the fixed step MUST pass --spec: {line}"
1079:        assert "--freeze" not in line, f"the analyze side MUST NOT freeze: {line}"

$ sed -n '752,762p' tests/contract/test_expression_compatibility.py
    "skills/internal/analyze-artifacts/SKILL.md": {
        "reason": "2026-10-28 trunk: read-only on artifacts + wrap-up bookkeeping exception",
        "markers": ("strictly read-only on artifacts", "wrap-up engine entries"),
    },
    "templates/commands/analyze.md": {
        "reason": "2026-10-28 trunk: analyze command read-only-on-artifacts wording",
        "markers": ("read-only **on artifacts**", "Wrap-up bookkeeping entries"),
    },

$ sed -n '99,106p' tests/contract/test_sdd_loop_driver_wrapup_accounting.py
def test_analyze_surface_scopes_read_only_to_artifacts():
    text = read(ANALYZE_CMD)
    assert "no file writes" not in text, (
        "the unqualified 'no file writes' clause is the dispatch trap this fix removes"
    )
    assert "no artifact writes" in text
    assert "sanctioned bookkeeping exception" in text
    assert "read-only **on artifacts**" in text

$ test_validation_carrier_contract.py (pins validation-and-report.md; lines 79-91, 153)
- `test_validation_wave_has_carrier_and_prohibition` requires:
  "Dispatch carrier", "workers, never sessions", "subagent-definitions.md",
  "external read-only CLI", "external-dispatch-recipes.md", "git status --porcelain",
  a session-creation-API prohibition line, "not a successful" and "fallback".
- `test_source_and_mirror_are_byte_identical` pins source/mirror parity for
  `skills/internal/analyze-artifacts/references/validation-and-report.md`.

$ tests/contract/test_objective_analysis_gate.py:372-413 (`test_analyze_report_form_emits_propagation_surface`)
pins validation-and-report.md §6: `propagation_surface` column before `Severity`,
columns ID/Category/Severity/Recommendation, "category initial",
"must not carry a scope-letter prefix", "systemic observations",
"without raising any single row's severity", "propagation-surface intake",
"must not be dispatched to this wave as critical/high".

$ grep -n 'the user must approve, and any follow-up editing command is invoked' tests/contract/test_confirmation_gates_sweep.py
76:    ("skills/internal/analyze-artifacts/SKILL.md", "the user must approve, and any follow-up editing command is invoked"),

$ tests/contract/test_decision_governance_contracts.py:589-616
pins `skills/internal/analyze-artifacts/SKILL.md` references `shared/definitions/decision-definitions.md`
and names review surfaces `B-04`, `B-05`, `B-07`.

$ grep -n 'Total Features\|rows = len' tests/contract/test_registry_completeness.py
50:    m = re.search(r"\*?\*?Total Features\*?\*?:\s*(\d+)", text)
51:    assert m, "features.md header lacks Total Features count"
52:    rows = len(re.findall(r"^\| \d{3} \|", text, re.M))
```

## 7. Coverage baseline state before T002

Existing `.specify/specs/126-analyze-report-persistence/coverage-baseline.txt` was frozen at
the tasks stage: 787 lines (2 header lines + 785 sorted names), header `base-sha: 403894c53562`,
`frozen-from: .specify/specs/*/contracts/* excluding 126-analyze-report-persistence`;
`test-evidence/coverage-accounting.txt` records the tasks-stage accounting reading
(claimed clauses 33, FR 23/23, uncovered beyond baseline 0, status ok).
T002 re-captures the freeze at the implement-start HEAD and records the header delta.
