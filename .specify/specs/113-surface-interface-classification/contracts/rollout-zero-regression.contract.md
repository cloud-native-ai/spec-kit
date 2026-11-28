# Contract: 分批改造与零回归证据（rollout-zero-regression）

**Feature**: 113-surface-interface-classification → Feature 113 Surface Interface Classification（表面接口分类）
**FR 覆盖**: FR-001, FR-003, FR-011, FR-012, FR-014, FR-015, FR-016
**载体**: `shared/definitions/surface-interface-definitions.md`（批次族与完成判据的单一所有者）；证据落在 `.specify/specs/113-surface-interface-classification/test-evidence/` 与各批次的变更清单。

本契约规定「改哪些族、每批交付什么、什么算完成、如何证明零回归、如何回滚」。它不规定单条分类判据（归 `surface-classification.contract.md`）或单条回应/契约内容（归另两份契约）。

## 条款

- **C-601** (closed batch families): the rollout MUST use exactly five units — foundation `B0` (owner page, marker schema, checker, generator projection, §1.5 migration), `B1` commands, `B2` external skills, `B3` internal skills, `B4` templates and docs; a new family MUST be an owner-page revision, and B1…B4 MUST NOT be judged before B0 lands. (FR-011)
- **C-602** (runtime inventory per batch): every batch MUST open with the checker's runtime inventory restricted to its family, taken from the current tree; a point-in-time count copied from the requirements or a prior run MUST NOT substitute for the inventory. (FR-003, FR-011)
- **C-603** (change list and evidence): every batch MUST carry an explicit change list (every file edited or created) and zero-regression evidence — machine-contract diff, mirror/copy drift, and the tests run with their names — before it is called complete. (FR-012)
- **C-604** (completion criterion): the feature's completion criterion MUST be: the checker reports zero findings on the authoritative tree (coverage 100%, no unclassified or conflicting surface), every external surface declares its response block, every internal surface declares its contract block with a resolvable `human_entry`, documentation presentations agree, and every substitution is recorded. (FR-011)
- **C-605** (machine-contract diff): the machine contract diff MUST be zero — argument sets, exit codes, output schemas and prompt-level invocation forms unchanged — except the two recorded substitutions (the §1.5 provenance migration and the humanize empty-call behavior required by FR-010); any other difference MUST stop the batch. (FR-012)
- **C-606** (test discipline): every test execution MUST go through `scripts/bash/run-tests.sh` with targeted selections forwarded; the batch evidence MUST name the tests run, their results, and the baseline failure-name set it was compared against; a direct interpreter-level test command MUST NOT be the entry. (FR-012)
- **C-607** (mirror and copy drift): every batch MUST run the mirror and per-tool copy checks and MUST report **no NEW drift** against the baseline measured immediately before that batch; an unrelated pre-existing drift is reported, never folded into the batch. (FR-003, FR-012)
- **C-608** (runtime counts only): counts printed in the plan, the batch evidence and the Feature detail MUST be derived from a run or a file at the time of writing; the requirements MUST NOT be edited to pin a point-in-time number, and a stale dated reading MUST be labeled as dated. (FR-011)
- **C-609** (per-batch rollback): each batch MUST be revertible on its own — its changes are additive declarations, a self-contained checker, and source edits whose reverse is a git revert; a batch MUST NOT depend on data migration, a rebuilt store or a second branch. (FR-012)
- **C-610** (governance landing): the principle pointer MUST land through `/speckit.constitution`, the ambient summary-plus-pointer section through `/speckit.instructions`, the authoring-schema change through `templates/skills-template.md` and `create-skills`, and the docs presentation through the docs flow; each landing MUST be pointer-shaped and MUST NOT restate the owner page's rules. (FR-001, FR-014, FR-015, FR-016)

## 可追溯性

| 条款 | FR | 计划测试 / 证据 |
|------|-----|------------------|
| C-601 | FR-011 | batch record in `test-evidence/rollout-*.md` |
| C-602 | FR-003, FR-011 | inventory capture per batch |
| C-603 | FR-012 | change list + evidence block per batch |
| C-604 | FR-011 | `surface-interface-check.py --action check` zero findings; declaration guard green |
| C-605 | FR-012 | machine-contract diff artifact (empty except substitutions) |
| C-606 | FR-012 | runner transcripts with test names in the batch evidence |
| C-607 | FR-003, FR-012 | `sync-mirrors.py --check` and `regen-command-copies.py --check` before/after |
| C-608 | FR-011 | derived-count command lines in the evidence |
| C-609 | FR-012 | per-batch revert rehearsal or file-level revert statement |
| C-610 | FR-001, FR-014, FR-015, FR-016 | constitution/instructions flow records; template and docs guards |

## 守卫义务

- The batch evidence is a dated record, never a threshold: it states what was measured, when, and against which baseline.
- A batch that cannot run its tests in the current environment MUST record the measured runner error and MUST NOT claim a green suite.
- The completion judgement is read from the checker plus the declaration guard plus the substitution record; no human confirmation substitutes for a missing measurement.