# Contract: 机读面的程序化契约与 fail-closed 寻址（machine-facing-contract）

**Feature**: 113-surface-interface-classification → Feature 113 Surface Interface Classification（表面接口分类）
**FR 覆盖**: FR-008, FR-012, FR-015, FR-016, FR-018
**载体**: `shared/definitions/surface-interface-definitions.md`（程序化契约的单一所有者）；实例面 = 每个 `internal` 技能的 `## Programmatic Contract` 块，以及 `/speckit.skills` 的 run 意图与 `run-skills` 的调用契约。

本契约规定「机读面如何暴露其程序化契约、如何拒绝人读寻址、如何保持既有机器语义」。它不规定分类声明（归 `surface-classification.contract.md`）也不规定人读面的回应形态（归 `human-facing-response.contract.md`）。

## 条款

- **C-401** (declaration presence): every internal surface MUST carry a `## Programmatic Contract` block; a missing block MUST fail the declaration guard and MUST NOT be silently read as the standard contract. (FR-008)
- **C-402** (contract fields): the block MUST declare `invocation`, `inputs`, `outputs` and `failure`; a standard-contract pointer MAY cover those four when the surface follows the owner page's standard form, but the pointer MUST resolve and MUST NOT restate the standard's content. (FR-008)
- **C-403** (human entry pointer): the block MUST declare `human_entry` explicitly — a `/speckit.<stem>` resolving to an existing command template, or the literal `none` with honest wording; a named value that does not resolve MUST be a defect named by the guard, never a runtime surprise. (FR-008, FR-018)
- **C-404** (no human-entry registration): an internal surface MUST NOT be registered as a directly invocable human entry — a command template whose body is the surface, a top-level installed skill directory, or a user-invocable skill listing; a command or skill that delegates to it by explicit path as an execution step is delegation, not registration; a registration conflict MUST fail and MUST NOT be downgraded to a warning. (FR-008)
- **C-405** (fail-closed addressing): when a human addresses an internal surface through a chat carrier (by name or path), the carrier MUST fail closed, name the human entry (or state `none`), and MUST NOT execute any part of the surface's action. (FR-008)
- **C-406** (no half actions): a fail-closed response MUST perform no dispatch, no write, no slot acquisition and no retry; it MUST NOT substitute an equivalent action. (FR-008)
- **C-407** (carrier wiring): a carrier that accepts a human-supplied target MUST declare its invocation channel (`human-chat` or `programmatic`, declared by the caller and never inferred) and its decision MUST be total over the `lookup` result domain — found-external routes, found-internal on `human-chat` fails closed per C-405, and not-found / unclassified / error stops with a named reason; `/speckit.skills`' run intent MUST consult the checker's `lookup` before routing, `run-skills` MUST declare itself a machine-only carrier, and command/script callers MUST use its programmatic contract. (FR-008)
- **C-408** (existing machine semantics unchanged): the internal backfill MUST be additive declarations; flags, exit codes, JSON schemas and prompt-level behavior of existing surfaces MUST remain unchanged except a substitution expressly recorded under FR-012. (FR-012)
- **C-409** (documentation): documentation that presents an internal surface MUST state its machine-facing nature and its human entry (or `none`), and MUST NOT present a usage block as a human entry experience. (FR-015)
- **C-410** (no second carrier): this contract MUST NOT introduce a second dispatch mechanism, a network surface, a new permission boundary or a new runtime store; the existing carriers are sufficient. (FR-016)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-401 | FR-008 | `test_surface_interface_declarations.py::test_internal_contract_blocks_present` |
| C-402 | FR-008 | `test_surface_interface_declarations.py::test_contract_fields_or_standard_pointer` |
| C-403 | FR-008, FR-018 | `test_surface_interface_declarations.py::test_human_entry_resolves_or_none` |
| C-404 | FR-008 | `test_surface_interface_contract.py::test_internal_not_human_registered` |
| C-405 | FR-008 | `test_surface_interface_contract.py::test_fail_closed_no_half_actions` (fixture-driven) |
| C-406 | FR-008 | `test_surface_interface_contract.py::test_fail_closed_no_half_actions` (fixture-driven) |
| C-407 | FR-008 | `test_surface_interface_contract.py::test_skills_run_intent_guard` |
| C-408 | FR-012 | batch evidence: `test_migration_distribution.py`, `test_script_interface_contract.py` unchanged semantics |
| C-409 | FR-015 | `test_surface_interface_declarations.py::test_internal_docs_presentation` |
| C-410 | FR-016 | `test_surface_interface_contract.py::test_axes_and_network_boundaries` |

## 守卫义务

- The declaration guard reads the checker's inventory: every internal skill has the block, a non-empty `human_entry`, and a resolvable command stem when not `none`.
- The fail-closed fixture drives `/speckit.skills`' run intent with an internal target and the declared `human-chat` channel, and asserts the named human entry, no dispatch, no write and no slot acquisition; a second fixture drives a machine invocation through `run-skills` with the `programmatic` channel and asserts the existing programmatic result. Both are pinned by `test_surface_interface_contract.py::test_fail_closed_no_half_actions`; the channel is a declared field, never inferred.
- `run-skills`' machine-only declaration is additive; its resolution order and trust boundary are unchanged.