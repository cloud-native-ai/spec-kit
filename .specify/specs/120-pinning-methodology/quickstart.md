# Quickstart — Pinning Methodology（钉住方法论）

**Feature**: 120-pinning-methodology → Feature 120 Pinning Methodology（钉住方法论）
**Stage**: plan (Phase 1) · **Date**: 2026-12-02

Eight verification scenarios. Each command example is in one of two states, stated next to it:

- **executed** — run against the real tree during this plan; the output is saved under `test-evidence/`（`plan-measurements.txt` / `plan-gates.txt`）.
- **disclaimed** — the artifact it exercises is an implementation output of this feature and does not exist yet. The example names the contract clause and planned test that will pin it, and the premises it rests on, so `/speckit.tasks` and `/speckit.implement` re-measure those premises instead of inheriting them.

All commands run from the repository root. No scenario writes tracked repository state.

## S-1 — The distribution baseline is zero-drift (executed)

```bash
python3 scripts/python/sync-mirrors.py --check
```

Expected / observed（M-05）: `OK: all per-tool command copies match the source templates.` followed by six `ok` pair lines（templates 23 / skills-external 456 / skills-internal 140 / agents 20 / scripts 137 / shared 134 files byte-identical）; exit 0.

```bash
python3 scripts/python/regen-command-copies.py --check
```

Expected / observed（M-06）: `OK: all per-tool command copies match the source templates.`; exit 0.

Premises measured here: the mirror and copy criteria are "no NEW drift" against this zero-drift baseline（EP-005）.

## S-2 — The instructions surfaces start at 41/42 sections (executed)

```bash
grep -c '^## ' templates/instructions-template.md
grep -c '^## ' .specify/instructions.md
diff <(grep '^## ' templates/instructions-template.md) <(grep '^## ' .specify/instructions.md)
```

Expected / observed（M-04）: `41` and `42`; the diff prints one live-only heading `## Recurring Operational Lessons`. After implementation the counts MUST be 42 / 43（the new `## Pinning (钉住)` section; C-30 of `distribution.contract.md`）.

Premises measured here: the live file is generated, the template/live pair differs only by the project-owned section, and the guard literals sit in `tests/contract/test_fast_fail_discipline.py:781-782`（EP-003）.

## S-3 — The container inventory is stable apart from its timestamp (executed)

```bash
python3 scripts/python/surface-interface-check.py --action inventory | head -4
```

Expected / observed（M-07 / EP-007）: `mode: framework-source`, `roots: …`, `generated_at: <timestamp>`, and a `coverage:` line reading `surfaces=94 commands=33 skills=61 external=51 internal=43 unclassified=0 gaps=0 …`. The container audit compares the inventory output **excluding the volatile `generated_at:` line**（all other lines, member rows and `coverage:` included）；C-41 declares the remaining frozen lists（one file each under `test-evidence/container-baseline/`），covering FR-019's member set — including the three-tree executable path set（`scripts/` + `skills/` + `src/` per C-41 list (5)）and the runtime-directory list. A classification-only change is therefore counted identically under every reading.

## S-4 — The plan-stage gates read clean (executed)

```bash
python3 .specify/skills/sdd-loop-driver/scripts/pre-analyze-check.py --spec-dir .specify/specs/120-pinning-methodology --stage plan --repo .
python3 .specify/scripts/python/validate-decision-tensions.py --spec .specify/specs/120-pinning-methodology
python3 .specify/skills/sdd-loop-driver/scripts/decomposition-check.py --mode plan --requirements .specify/specs/120-pinning-methodology/requirements.md
```

Expected / observed（`test-evidence/plan-gates.txt`）: pre-analyze `decision=pass errors=0`（the advisory count grows with plan files and is not frozen; planned-path `missing-path` advisories are expected）；decision tensions `status: ok` with all six labels at `pass (0)`；decomposition `decision=proceed` with `fr_count: 21`.

Premises measured here: the plan's fidelity to its own gates; the advisory set is understood item by item（planned deliverables only）.

## S-5 — An author walks a rule through the guidance (disclaimed; pinned by the guidance/pattern guards)

Scenario: a high-risk rule keeps being ignored at a difficult decision point; the author applies `shared/guidelines/pinning-guidelines.md` C-18's branches and must land on **a problem-time restatement of the concrete contract sentence plus an owner pointer**（not a generalized reminder, not copies）. A second fixture: a fully mechanical rule（enumeration/format/count）routes to **an L3 executable pin**, leaving one contract line and a pointer in prose — a contract line is an admissible FR-004 pin form, not the 「散文钉」 FR-007(5) defines（prose as the sole pin）.

State: **disclaimed** — the guidance page is an implementation output. Pinned by `contracts/guidance-patterns.contract.md` C-18/C-19/C-20 and the planned guard `tests/contract/test_pinning_owner_page.py::test_guidance_decision_branches` / `::test_pattern_set_five_patterns`. Premises: the six branches and five patterns will exist at the declared paths after implementation; the fixture walk-through is a narrative test（US2/US3 独立测试的夹具应用），not a CLI run.

## S-6 — The new guards run through the single test entry (disclaimed; implementation-time)

```bash
bash scripts/bash/run-tests.sh tests/contract/test_pinning_owner_page.py tests/contract/test_pinning_distribution.py tests/integration/test_pinning_fresh_init.py -q
```

State: **disclaimed** — the three modules are implementation outputs. Pinned by `contracts/guards.contract.md` C-37…C-44. Premises: `scripts/bash/run-tests.sh` forwards paths verbatim（F-06）；the default parallel form applies；the modules carry `pytestmark = pytest.mark.contract` / `pytest.mark.integration` as appropriate. Expected at implementation: all pass plus the mutation legs green, with a stage-status E3 record（command, selection basis, selected paths, sufficiency, rc, passed/failed, new failures, baseline）.

## S-7 — The Feature 109 containment diff is exactly one line (disclaimed; implementation-time)

```bash
diff <(sed '/pinning-definitions\.md/d' shared/definitions/prompt-adherence-definitions.md) .specify/specs/120-pinning-methodology/test-evidence/prompt-adherence-baseline.txt
```

State: **disclaimed** — the pointer line and the frozen baseline are implementation outputs. Pinned by `contracts/boundaries.contract.md` C-24 and `test_pinning_distribution.py::test_prompt_adherence_containment`. Premises: the baseline is captured from the implementation-entry commit before any edit；the allowed line is the file's only line containing the path segment `pinning-definitions.md`（a path pointer to `shared/definitions/pinning-definitions.md` placed at the end of `## Entry(入口)`）；deleting that unique line from the current file reproduces the baseline byte-for-byte.

## S-8 — Fresh init carries the methodology (disclaimed; implementation-time)

```bash
bash scripts/bash/run-tests.sh tests/integration/test_pinning_fresh_init.py -q
```

State: **disclaimed** — the fixture is an implementation output. Pinned by `contracts/distribution.contract.md` C-34 and the module itself. Premises（F-08）: the fixture monkeypatches `specify_cli.get_resource_path` to the repository root and calls `copy_local_templates(project, "qoder", "sh")`；`specify init` alone does **not** generate `.specify/instructions.md`；the generator leg runs `git init` then `run_generate_instructions`（helper in `tests/script_api.py`）and asserts the `## Pinning (钉住)` section plus its pointers in the fresh tree.