# Contract: 加法性、零引擎变更与分发一致性（additivity-distribution）

**Feature**: 116-red-run-evidence → Feature 116 Red-Run Evidence（红跑证据一等公民）
**FR 覆盖**: FR-008, FR-009（以及 SC-004、SC-005 的验收面）
**载体**: `shared/workflow/acceptance-hardening.md`（既有语义的 owner）、`scripts/python/run-determination.py`（不变）、`scripts/python/sync-mirrors.py --check`（分发守卫）。

本契约规定「本特性必须改变什么之外的其余一切保持不变」：smoke 记录、六值状态集、五字段测量阶梯、`Planned → Implemented` 四条件、`Blocked` 迁移、closure checker 判定语义与 `run-determination` 引擎行为，以及 owner 与镜像的分发一致性。它是 SC-004（加法性）与 SC-005（分发一致）的契约化。

## 条款

- **AD-01** (smoke record unchanged): the smoke record's three fields, its exactly-one-per-feature rule and its exit-code rule MUST keep their existing statements in both the owner (`acceptance-hardening.md` § Verification Vocabulary § The smoke record) and the carrier template; the red-run block is a second, independent record. The existing guard `tests/contract/test_acceptance_state_machine.py::test_exactly_one_three_field_smoke_record` MUST stay green without edit. (FR-008)
- **AD-02** (six-value set unchanged): the closed six-value verification status set MUST be unchanged in the owner and in the carrier; no red-related value is added to it. (FR-008)
- **AD-03** (ladder, four conditions, `Blocked` unchanged): the five measurement-ladder fields, the four conjunctive `Planned → Implemented` conditions and the four `Blocked` transitions MUST be unchanged; no red-run condition is inserted into any of them. (FR-008)
- **AD-04** (closure checker untouched): `scripts/python/closure-acceptance-check.py` MUST not be modified; its verdict semantics, exit codes and `final_path` counts stay exactly as they are, and it MUST NOT learn to parse `red_run_*` keys. (FR-008)
- **AD-05** (engine untouched): `scripts/python/run-determination.py` MUST not be modified — its parameter set (including `--red-first-refs`), exit codes and record schema stay unchanged. A referenced file that is not a compliant record is `unsupported` under RR-05, never by engine logic. (FR-002 edge, Out of Scope)
- **AD-06** (distribution parity): every file this feature changes under `shared/`, `templates/` or `skills/internal/` MUST land in its `.specify/` mirror byte-identically, verified by `scripts/python/sync-mirrors.py --check` against the plan-time baseline with **no NEW drift**; downstream projects receive the obligation through the framework sources and the existing init/refresh flow, and no downstream upgrade is forced. (FR-009)
- **AD-07** (no new machinery): the feature MUST NOT add a store, scanner, scheduler, validation script, engine action or automatic red-state re-run mechanism; the gate check uses existing `grep`/`test` commands and the structural guards are pytest modules under the existing test entry. (A-05, Out of Scope)
- **AD-08** (parity baseline): the named existing guards (`tests/contract/test_acceptance_state_machine.py`, `test_closure_acceptance_check.py`, `test_acceptance_schema_ownership.py`, `test_acceptance_premises.py`, `test_acceptance_review_composition.py`, `test_measurement_instruments.py`) MUST show zero NEW failure names against the failure-name baseline frozen at implement start (`--names-out` form), and the smoke record's three fields MUST each still occur exactly once in the carrier template. (FR-008, SC-004)

## 可追溯性

| 条款 | FR | 证据 |
|------|-----|------|
| AD-01 | FR-008 | 既有守卫 `test_acceptance_state_machine.py` 全绿（实现期点名复核）+ carrier 结构断言 |
| AD-02 | FR-008 | 既有守卫 `test_measurement_instruments.py` 六值词表全绿 |
| AD-03 | FR-008 | 既有守卫 `test_acceptance_state_machine.py` 四条件/`Blocked` 行全绿 |
| AD-04 | FR-008 | 实现期 `git diff --name-only <baseline> -- scripts/python/closure-acceptance-check.py` 为空 |
| AD-05 | FR-002 edge | 实现期 `git diff --name-only <baseline> -- scripts/python/run-determination.py` 为空；`--help` 参数集不变 |
| AD-06 | FR-009 | `sync-mirrors.py --check --only shared --only templates --only skills/internal` 相对 `test-evidence/plan-mirror-baseline.txt` 无新增漂移；逐对 `cmp` |
| AD-07 | A-05, Out of Scope | GATE 行命令清单与改动文件清单的结构断言（无新脚本、无新目录根） |
| AD-08 | FR-008, SC-004 | implement 起始 `--names-out` 基线与收口重跑的 `comm -13` 名称级 diff 为空；carrier 三字段各出现一次 |

## 守卫义务

- AD-01…AD-03 are existing-guard re-runs, never new copies of those guards; the evidence is the guards' own output plus a name-level `comm -13` diff, recorded under `test-evidence/`.
- AD-04/AD-05 are proven by an empty path-scoped `git diff` against the implement-start commit, not by reading the scripts.
- AD-06 is a mirror-engine run against the frozen plan-time baseline; the criterion is "no NEW drift", not a bare exit code, because unrelated drift could predate this feature (measured zero at plan time).
- AD-07 is asserted over the change set: each changed path belongs to the declared structure in `plan.md` § Project Structure; a new `scripts/` file or a new store root turns the assertion red.
- AD-08's zero-new-failure comparison uses the failure-name baseline path owned by `/speckit.implement`'s `**Test runs**` bullet; this contract does not declare a second baseline path.