# Contract: 加法性、零引擎变更与分发一致性（additivity-distribution）

**Feature**: 116-red-run-evidence → Feature 116 Red-Run Evidence（红跑证据一等公民）
**FR 覆盖**: FR-008, FR-009（以及 SC-004、SC-005 的验收面）
**载体**: `shared/workflow/acceptance-hardening.md`（既有语义的 owner）、`scripts/python/run-determination.py`（不变）、`scripts/python/sync-mirrors.py --check`（分发守卫）。

本契约规定「本特性必须改变什么之外的其余一切保持不变」：smoke 记录、六值状态集、五字段测量阶梯、`Planned → Implemented` 四条件、`Blocked` 迁移、closure checker 判定语义与 `run-determination` 引擎行为，以及 owner 与镜像的分发一致性。它是 SC-004（加法性）与 SC-005（分发一致）的契约化。

## 条款

- **C-19** (smoke record unchanged): the smoke record's three fields, its exactly-one-per-feature rule and its exit-code rule MUST keep their existing statements in both the owner (`acceptance-hardening.md` § Verification Vocabulary § The smoke record) and the carrier template; the red-run block is a second, independent record. The carrier half is guarded by the existing guard `tests/contract/test_acceptance_state_machine.py::test_exactly_one_three_field_smoke_record`, which MUST stay green without edit; the owner half is content-asserted by the feature's owner guard `tests/contract/test_red_run_record.py::test_owner_definition_elements_present_once` — the § The smoke record subsection keeps its three field rows and its exit-code sentence, each once. (FR-008)
- **C-20** (six-value set unchanged): the closed six-value verification status set MUST be unchanged in the owner and in the carrier; no red-related value is added to it. (FR-008)
- **C-21** (ladder, four conditions, `Blocked` unchanged): the five measurement-ladder fields, the four conjunctive `Planned → Implemented` conditions and the four `Blocked` transitions MUST be unchanged; no red-run condition is inserted into any of them. (FR-008)
- **C-22** (closure checker untouched): `scripts/python/closure-acceptance-check.py` MUST not be modified; its verdict semantics, exit codes and `final_path` counts stay exactly as they are, and it MUST NOT learn to parse `red_run_*` keys. (FR-008)
- **C-23** (engine untouched): `scripts/python/run-determination.py` MUST not be modified — its parameter set (including `--red-first-refs`), exit codes and record schema stay unchanged. A referenced file that is not a compliant record is `unsupported` under C-05, never by engine logic. (FR-002 edge, Out of Scope)
- **C-24** (distribution parity): every file this feature changes under `shared/`, `templates/` or `skills/internal/` MUST land in its `.specify/` mirror byte-identically, verified by `scripts/python/sync-mirrors.py --check` against the plan-time baseline with **no NEW drift**; downstream projects receive the obligation through the framework sources and the existing init/refresh flow, and no downstream upgrade is forced. (FR-009)
- **C-25** (no new machinery): the feature MUST NOT add a store, scanner, scheduler, validation script, engine action or automatic red-state re-run mechanism; the gate check uses existing `grep`/`test` commands and the structural guards are pytest modules under the existing test entry. (A-05, Out of Scope)
- **C-26** (parity baseline): the named existing guards (`tests/contract/test_acceptance_state_machine.py`, `test_closure_acceptance_check.py`, `test_acceptance_schema_ownership.py`, `test_acceptance_premises.py`, `test_acceptance_review_composition.py`, `test_measurement_instruments.py`) MUST show zero NEW failure names against the failure-name baseline frozen at implement start (`--names-out` form), and the smoke record's three fields MUST each still occur exactly once in the carrier template. (FR-008, SC-004)

## 可追溯性

| 条款 | FR | 证据 |
|------|-----|------|
| C-19 | FR-008 | 既有守卫 `test_acceptance_state_machine.py` 全绿（实现期点名复核，carrier 半边）+ `test_red_run_record.py::test_owner_definition_elements_present_once`（owner § The smoke record 三字段行与退出码句在场） |
| C-20 | FR-008 | 既有守卫 `test_measurement_instruments.py` 六值词表全绿 |
| C-21 | FR-008 | 既有守卫 `test_acceptance_state_machine.py` 四条件/`Blocked` 行全绿 |
| C-22 | FR-008 | 实现期 `git diff --name-only <baseline> -- scripts/python/closure-acceptance-check.py` 为空 |
| C-23 | FR-002 edge | 实现期 `git diff --name-only <baseline> -- scripts/python/run-determination.py` 为空；`--help` 参数集不变 |
| C-24 | FR-009 | `sync-mirrors.py --check --only shared --only templates --only skills/internal` 相对 `test-evidence/plan-mirror-baseline.txt` 无新增漂移；逐对 `cmp` |
| C-25 | A-05, Out of Scope | GATE 行命令清单与改动文件清单的结构断言（无新脚本、无新目录根） |
| C-26 | FR-008, SC-004 | implement 起始 `--names-out` 基线与收口重跑的 `comm -13` 名称级 diff 为空；carrier 三字段各出现一次 |

## 守卫义务

- C-19…C-21 are existing-guard re-runs, never new copies of those guards; the evidence is the guards' own output plus a name-level `comm -13` diff, recorded under `test-evidence/`. C-19's owner half rides the feature's owner guard (`test_owner_definition_elements_present_once`), which asserts the owner § The smoke record keeps its three field rows and its exit-code sentence.
- C-22/C-23 are proven by an empty path-scoped `git diff` against the implement-start commit, not by reading the scripts.
- C-24 is a mirror-engine run against the frozen plan-time baseline; the criterion is "no NEW drift", not a bare exit code, because unrelated drift could predate this feature (measured zero at plan time).
- C-25 is asserted over the change set: each changed/added path belongs to the membership base declared in `tasks.md` T023 — the six edited source files, the guard `tests/contract/test_red_run_record.py` plus the fixture tree (not distributed), the six `.specify` mirrors named in `plan.md` § Mirror Obligations, and the spec-tree paths `notes/`, `test-evidence/`, `coverage-baseline.txt`, `baseline-failed.txt`. The base is derived mechanically from `plan.md` § Project Structure; no aggregate such as "evidence files" stands in for the enumeration, and the dated record stores the implement wrap-up writes are declared as T023's exclusion list. A new `scripts/` file or a new store root turns the assertion red.
- C-26's zero-new-failure comparison uses the failure-name baseline path owned by `/speckit.implement`'s `**Test runs**` bullet; this contract does not declare a second baseline path.