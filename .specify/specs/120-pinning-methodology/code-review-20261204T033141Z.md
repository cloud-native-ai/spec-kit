# Code Review Report — 代码段 (code segment)

| 属性 | 值 |
|------|-----|
| **分支** | `120-pinning-methodology` |
| **基准** | `2fff18337a440182aca049c3e861d7b4ef8e0a09` (`2fff18337`) |
| **目标** | `e2a40e737ff8fb631c8d33a2467663e9e5dca1c2` (`e2a40e737`) |
| **基准来源** | `explicit` |
| **渲染模式** | `renderer: text` |
| **Reviewer** | `Qiming Liu (John)` |
| **日期** | `2026-12-04T02:54:57Z` |

## 变更概览

```
 .claude/commands/speckit.instructions.md           |    2 +
 .claude/commands/speckit.skills.md                 |    2 +
 .github/prompts/speckit.instructions.prompt.md     |    2 +
 .github/prompts/speckit.skills.prompt.md           |    2 +
 .opencode/command/speckit.instructions.md          |    2 +
 .opencode/command/speckit.skills.md                |    2 +
 .qoder/commands/speckit.instructions.md            |    2 +
 .qoder/commands/speckit.skills.md                  |    2 +
 .../records/20261204T024939848507Z-fc6a30a3.json   |    1 +
 .specify/features.md                               |    4 +-
 .specify/features/120-pinning-methodology.md       |   17 +-
 .../feedback/20261204T024939Z-speckit-implement.md |   19 +
 .specify/instructions.md                           |    4 +
 ...204T025200Z-r20261202T111000Z-120a-implement.md |   55 +
 ...n-speckit-implement-r20261127t053750z-109a-p.md |   29 +-
 ...n-speckit-implement-r20261128t040300z-113-im.md |   29 +-
 ...n-speckit-implement-r20261202t111000z-120a-i.md |  200 +
 .specify/shared/definitions/framework-map.md       |    3 +
 .specify/shared/definitions/pinning-definitions.md |  155 +
 .../definitions/prompt-adherence-definitions.md    |    1 +
 .specify/shared/guidelines/pinning-guidelines.md   |   45 +
 .specify/shared/patterns/pinning-pattern.md        |   39 +
 .specify/skills/create-skills/SKILL.md             |    2 +
 .../references/constraint-placement.md             |    2 +
 .../120-pinning-methodology/baseline-failed.txt    |  226 +
 .../specs/120-pinning-methodology/data-model.md    |    2 +-
 .../notes/pre-change-measurements.md               |   25 +
 .../notes/quickstart-run.md                        |   79 +
 .../notes/red-first-evidence.md                    |   54 +
 .specify/specs/120-pinning-methodology/plan.md     |    2 +-
 .specify/specs/120-pinning-methodology/research.md |    2 +-
 .specify/specs/120-pinning-methodology/tasks.md    |   70 +-
 .../container-baseline/executables.txt             |  209 +
 .../test-evidence/container-baseline/gate-hits.txt |   30 +
 .../test-evidence/container-baseline/inventory.txt |   97 +
 .../test-evidence/container-baseline/network.txt   |    7 +
 .../container-baseline/runtime-dirs.txt            |   23 +
 .../test-evidence/container-baseline/scanners.txt  |   26 +
 .../test-evidence/container-baseline/stores.txt    |   14 +
 .../test-evidence/current-failed.txt               |    3 +
 .../test-evidence/dated-records.sha256             |   46 +
 .../test-evidence/dated-records.txt                |   46 +
 .../test-evidence/implement-full-baseline.txt      | 7595 ++++++++++++++++++++
 .../test-evidence/implement-plan-audit.txt         |   20 +
 .../test-evidence/implement-plan-declarations.txt  |    3 +
 .../test-evidence/implement-stage-status.jsonl     |    1 +
 .../test-evidence/polish-existing-gates.txt        |   90 +
 .../test-evidence/prompt-adherence-baseline.sha256 |    1 +
 .../test-evidence/prompt-adherence-baseline.txt    |  186 +
 .../red-first-guard-names-semicolon.txt            |    1 +
 .../test-evidence/red-first-guard-names.txt        |   73 +
 .../test-evidence/red-first-guard-run.txt          | 1959 +++++
 .../test-evidence/sc001-sc002-mutation-drill.txt   |   74 +
 .../test-evidence/sc002-scan.txt                   |   24 +
 .../test-evidence/sc003-example-pointers.txt       |   24 +
 .../test-evidence/sc006-container-audit.txt        |   32 +
 .../test-evidence/sc008-dogfooding.txt             |   32 +
 .../test-evidence/smoke.txt                        |   12 +
 .../test-evidence/us1-green.txt                    |   11 +
 .../test-evidence/us2-green.txt                    |   11 +
 .../test-evidence/us3-green.txt                    |   11 +
 .../test-evidence/us4-green.txt                    |   72 +
 .../test-evidence/us4-instructions.txt             |   76 +
 .../test-evidence/us4-mirror-parity.txt            |   25 +
 .../test-evidence/us4-shape.txt                    |   13 +
 .../test-evidence/us5-109-failed.txt               |    0
 .../test-evidence/us5-green.txt                    |   30 +
 .../test-evidence/verification-input.md            |   26 +
 .../specs/120-pinning-methodology/verification.md  |   38 +
 .specify/templates/instructions-template.md        |    4 +
 shared/definitions/framework-map.md                |    3 +
 shared/definitions/pinning-definitions.md          |  155 +
 shared/definitions/prompt-adherence-definitions.md |    1 +
 shared/guidelines/pinning-guidelines.md            |   45 +
 shared/patterns/pinning-pattern.md                 |   39 +
 skills/external/create-skills/SKILL.md             |    2 +
 .../references/constraint-placement.md             |    2 +
 templates/commands/instructions.md                 |    2 +
 templates/commands/skills.md                       |    2 +
 templates/instructions-template.md                 |    4 +
 tests/contract/test_fast_fail_discipline.py        |    8 +-
 tests/contract/test_pinning_distribution.py        |  670 ++
 tests/contract/test_pinning_owner_page.py          | 1020 +++
 tests/integration/test_pinning_fresh_init.py       |  144 +
 84 files changed, 14028 insertions(+), 95 deletions(-)
```

---

## Review 意见


### 🔴 [BLOCKING] .specify/specs/120-pinning-methodology/verification.md (Line 20)

> The acceptance record is outside the canonical verification schema: the file carries zero SC-NNN_status= lines (the eight SC statuses exist only as bold bullets, lines 20-27), the smoke record fields sit inline in the line-23 bullet with a leading SPECKIT_PYTHON= assignment instead of three line-anchored keys, and no RS-004_joint_acceptance= / RS-005_joint_acceptance= rows exist although requirements.md marks RS-004/RS-005 in-scope. Running the owner checker (python3 .specify/scripts/python/closure-acceptance-check.py --spec-dir .specify/specs/120-pinning-methodology) returns verdict=block with zero-final-path-pass, runtime-dependency-not-owned: RS-004, runtime-dependency-not-owned: RS-005 and status-claims-implemented-but-blocked. Must-fix: emit the SC-NNN_status= / SC-NNN_value= / SC-NNN_note= block, the three smoke keys with no leading env assignment, and both joint-acceptance rows, then re-run the checker to accept.

<sub>10:59:33</sub>


### 🟠 [IMPORTANT] tests/contract/test_pinning_distribution.py (Line 223)

> test_framework_map_rows asserts only that each of the three framework-map rows exists; the row bodies' .specify/shared/... pointers are never asserted resolvable, while contract C-40 requires every newly added pointer in artifacts and wiring to be asserted repository-relative and resolvable. The skill and command-template pointers get a resolution leg (_surface_pointer) and the three documents do (_all_pointers), but the framework-map rows do not. Add a resolution assertion over each row's backticked path.

<sub>10:59:33</sub>


> **未提交范围（未评审）**: 5 个未提交路径未计入本次评审对象（.specify/specs/081-acceptance-hardening/test-evidence/smoke-081.txt, .specify/trigger/index.json, .specify/specs/120-pinning-methodology/test-evidence/review-current-failed.txt, .specify/specs/120-pinning-methodology/test-evidence/review-smoke.txt, .specify/specs/120-pinning-methodology/test-evidence/review-targeted-run.txt）；本回执不对该范围给出任何结论。

<!-- coverage-receipt:begin -->
receipt_version=1
base=2fff18337a440182aca049c3e861d7b4ef8e0a09
head=e2a40e737ff8fb631c8d33a2467663e9e5dca1c2
base_source=explicit
renderer=text
changed_files=84
judged_files=84
skipped_files=0
gap_files=0
lines_added=14028
lines_deleted=95
file.01.path=.claude/commands/speckit.instructions.md
file.01.verdict=reviewed
file.02.path=.claude/commands/speckit.skills.md
file.02.verdict=reviewed
file.03.path=.github/prompts/speckit.instructions.prompt.md
file.03.verdict=reviewed
file.04.path=.github/prompts/speckit.skills.prompt.md
file.04.verdict=reviewed
file.05.path=.opencode/command/speckit.instructions.md
file.05.verdict=reviewed
file.06.path=.opencode/command/speckit.skills.md
file.06.verdict=reviewed
file.07.path=.qoder/commands/speckit.instructions.md
file.07.verdict=reviewed
file.08.path=.qoder/commands/speckit.skills.md
file.08.verdict=reviewed
file.09.path=.specify/exec-quant/records/20261204T024939848507Z-fc6a30a3.json
file.09.verdict=reviewed
file.10.path=.specify/features.md
file.10.verdict=reviewed
file.11.path=.specify/features/120-pinning-methodology.md
file.11.verdict=reviewed
file.12.path=.specify/feedback/20261204T024939Z-speckit-implement.md
file.12.verdict=reviewed
file.13.path=.specify/instructions.md
file.13.verdict=reviewed
file.14.path=.specify/retention/closeout/20261204T025200Z-r20261202T111000Z-120a-implement.md
file.14.verdict=reviewed
file.15.path=.specify/session/20261127T071703Z-run-determination-speckit-implement-r20261127t053750z-109a-p.md
file.15.verdict=reviewed
file.16.path=.specify/session/20261128T040352Z-run-determination-speckit-implement-r20261128t040300z-113-im.md
file.16.verdict=reviewed
file.17.path=.specify/session/20261204T024933Z-run-determination-speckit-implement-r20261202t111000z-120a-i.md
file.17.verdict=reviewed
file.18.path=.specify/shared/definitions/framework-map.md
file.18.verdict=reviewed
file.19.path=.specify/shared/definitions/pinning-definitions.md
file.19.verdict=reviewed
file.20.path=.specify/shared/definitions/prompt-adherence-definitions.md
file.20.verdict=reviewed
file.21.path=.specify/shared/guidelines/pinning-guidelines.md
file.21.verdict=reviewed
file.22.path=.specify/shared/patterns/pinning-pattern.md
file.22.verdict=reviewed
file.23.path=.specify/skills/create-skills/SKILL.md
file.23.verdict=reviewed
file.24.path=.specify/skills/improve-skills/references/constraint-placement.md
file.24.verdict=reviewed
file.25.path=.specify/specs/120-pinning-methodology/baseline-failed.txt
file.25.verdict=reviewed
file.26.path=.specify/specs/120-pinning-methodology/data-model.md
file.26.verdict=reviewed
file.27.path=.specify/specs/120-pinning-methodology/notes/pre-change-measurements.md
file.27.verdict=reviewed
file.28.path=.specify/specs/120-pinning-methodology/notes/quickstart-run.md
file.28.verdict=reviewed
file.29.path=.specify/specs/120-pinning-methodology/notes/red-first-evidence.md
file.29.verdict=reviewed
file.30.path=.specify/specs/120-pinning-methodology/plan.md
file.30.verdict=reviewed
file.31.path=.specify/specs/120-pinning-methodology/research.md
file.31.verdict=reviewed
file.32.path=.specify/specs/120-pinning-methodology/tasks.md
file.32.verdict=reviewed
file.33.path=.specify/specs/120-pinning-methodology/test-evidence/container-baseline/executables.txt
file.33.verdict=reviewed
file.34.path=.specify/specs/120-pinning-methodology/test-evidence/container-baseline/gate-hits.txt
file.34.verdict=reviewed
file.35.path=.specify/specs/120-pinning-methodology/test-evidence/container-baseline/inventory.txt
file.35.verdict=reviewed
file.36.path=.specify/specs/120-pinning-methodology/test-evidence/container-baseline/network.txt
file.36.verdict=reviewed
file.37.path=.specify/specs/120-pinning-methodology/test-evidence/container-baseline/runtime-dirs.txt
file.37.verdict=reviewed
file.38.path=.specify/specs/120-pinning-methodology/test-evidence/container-baseline/scanners.txt
file.38.verdict=reviewed
file.39.path=.specify/specs/120-pinning-methodology/test-evidence/container-baseline/stores.txt
file.39.verdict=reviewed
file.40.path=.specify/specs/120-pinning-methodology/test-evidence/current-failed.txt
file.40.verdict=reviewed
file.41.path=.specify/specs/120-pinning-methodology/test-evidence/dated-records.sha256
file.41.verdict=reviewed
file.42.path=.specify/specs/120-pinning-methodology/test-evidence/dated-records.txt
file.42.verdict=reviewed
file.43.path=.specify/specs/120-pinning-methodology/test-evidence/implement-full-baseline.txt
file.43.verdict=reviewed
file.44.path=.specify/specs/120-pinning-methodology/test-evidence/implement-plan-audit.txt
file.44.verdict=reviewed
file.45.path=.specify/specs/120-pinning-methodology/test-evidence/implement-plan-declarations.txt
file.45.verdict=reviewed
file.46.path=.specify/specs/120-pinning-methodology/test-evidence/implement-stage-status.jsonl
file.46.verdict=reviewed
file.47.path=.specify/specs/120-pinning-methodology/test-evidence/polish-existing-gates.txt
file.47.verdict=reviewed
file.48.path=.specify/specs/120-pinning-methodology/test-evidence/prompt-adherence-baseline.sha256
file.48.verdict=reviewed
file.49.path=.specify/specs/120-pinning-methodology/test-evidence/prompt-adherence-baseline.txt
file.49.verdict=reviewed
file.50.path=.specify/specs/120-pinning-methodology/test-evidence/red-first-guard-names-semicolon.txt
file.50.verdict=reviewed
file.51.path=.specify/specs/120-pinning-methodology/test-evidence/red-first-guard-names.txt
file.51.verdict=reviewed
file.52.path=.specify/specs/120-pinning-methodology/test-evidence/red-first-guard-run.txt
file.52.verdict=reviewed
file.53.path=.specify/specs/120-pinning-methodology/test-evidence/sc001-sc002-mutation-drill.txt
file.53.verdict=reviewed
file.54.path=.specify/specs/120-pinning-methodology/test-evidence/sc002-scan.txt
file.54.verdict=reviewed
file.55.path=.specify/specs/120-pinning-methodology/test-evidence/sc003-example-pointers.txt
file.55.verdict=reviewed
file.56.path=.specify/specs/120-pinning-methodology/test-evidence/sc006-container-audit.txt
file.56.verdict=reviewed
file.57.path=.specify/specs/120-pinning-methodology/test-evidence/sc008-dogfooding.txt
file.57.verdict=reviewed
file.58.path=.specify/specs/120-pinning-methodology/test-evidence/smoke.txt
file.58.verdict=reviewed
file.59.path=.specify/specs/120-pinning-methodology/test-evidence/us1-green.txt
file.59.verdict=reviewed
file.60.path=.specify/specs/120-pinning-methodology/test-evidence/us2-green.txt
file.60.verdict=reviewed
file.61.path=.specify/specs/120-pinning-methodology/test-evidence/us3-green.txt
file.61.verdict=reviewed
file.62.path=.specify/specs/120-pinning-methodology/test-evidence/us4-green.txt
file.62.verdict=reviewed
file.63.path=.specify/specs/120-pinning-methodology/test-evidence/us4-instructions.txt
file.63.verdict=reviewed
file.64.path=.specify/specs/120-pinning-methodology/test-evidence/us4-mirror-parity.txt
file.64.verdict=reviewed
file.65.path=.specify/specs/120-pinning-methodology/test-evidence/us4-shape.txt
file.65.verdict=reviewed
file.66.path=.specify/specs/120-pinning-methodology/test-evidence/us5-109-failed.txt
file.66.verdict=reviewed
file.67.path=.specify/specs/120-pinning-methodology/test-evidence/us5-green.txt
file.67.verdict=reviewed
file.68.path=.specify/specs/120-pinning-methodology/test-evidence/verification-input.md
file.68.verdict=reviewed
file.69.path=.specify/specs/120-pinning-methodology/verification.md
file.69.verdict=reviewed
file.70.path=.specify/templates/instructions-template.md
file.70.verdict=reviewed
file.71.path=shared/definitions/framework-map.md
file.71.verdict=reviewed
file.72.path=shared/definitions/pinning-definitions.md
file.72.verdict=reviewed
file.73.path=shared/definitions/prompt-adherence-definitions.md
file.73.verdict=reviewed
file.74.path=shared/guidelines/pinning-guidelines.md
file.74.verdict=reviewed
file.75.path=shared/patterns/pinning-pattern.md
file.75.verdict=reviewed
file.76.path=skills/external/create-skills/SKILL.md
file.76.verdict=reviewed
file.77.path=skills/external/improve-skills/references/constraint-placement.md
file.77.verdict=reviewed
file.78.path=templates/commands/instructions.md
file.78.verdict=reviewed
file.79.path=templates/commands/skills.md
file.79.verdict=reviewed
file.80.path=templates/instructions-template.md
file.80.verdict=reviewed
file.81.path=tests/contract/test_fast_fail_discipline.py
file.81.verdict=reviewed
file.82.path=tests/contract/test_pinning_distribution.py
file.82.verdict=reviewed
file.83.path=tests/contract/test_pinning_owner_page.py
file.83.verdict=reviewed
file.84.path=tests/integration/test_pinning_fresh_init.py
file.84.verdict=reviewed
<!-- coverage-receipt:end -->
