# Contract: 人读面的默认回应（human-facing-response）

**Feature**: 113-surface-interface-classification → Feature 113 Surface Interface Classification（表面接口分类）
**FR 覆盖**: FR-005, FR-006, FR-007, FR-009, FR-010, FR-012, FR-013
**载体**: `shared/definitions/surface-interface-definitions.md`（人读回应契约的单一所有者）；实例面 = 每个 `external` 表面的 `## Default Response` 块，以及 `skills/external/humanize-conclusion/` 的无参分支。

本契约规定「人读面在无参、模糊输入与无人值守时给出什么、依据什么、如何可判定」。它不规定分类如何声明（归 `surface-classification.contract.md`）也不规定机读面的契约（归 `machine-facing-contract.contract.md`）。

## 条款

- **C-301** (closed trigger set): the human response contract MUST recognize exactly three triggers — `no-args` (no parameters), `unclear-input` (natural-language input whose intent cannot be determined) and `unattended-missing-input` (an unattended run that lacks a required input or confirmation); every external surface MUST declare its behavior for all three. (FR-005, FR-013)
- **C-302** (closed response kinds): each trigger response MUST belong to exactly one of `session-or-status-summary`, `one-clarifying-question`, `honest-stop`; a response mixing two kinds MUST be split or declared as one kind with the other named as the follow-up. (FR-005)
- **C-303** (observable-fact grounding): every factual statement in a human response MUST come from an observable source — the current session, project state or a readable artifact — and MUST carry an anchor (a session turn, a path, a command and its reading); no fact may be fabricated or inferred from impression. (FR-006)
- **C-304** (empty honesty): when no reportable fact exists, the response MUST say so explicitly; an empty template, a placeholder-filled report or a success-shaped message MUST NOT be produced. (FR-006)
- **C-305** (anti-pattern ban): a bare usage/flag matrix MUST NOT be the default human output of an external surface; program syntax MAY remain available for machine calls and advanced users, but it MUST NOT be the first and only answer a human receives. (FR-005, FR-009)
- **C-306** (no flag mastery): a human MUST NOT be required to know internal flags or enumerations before receiving a valuable default response; flags remain an optional refinement. (FR-009)
- **C-307** (declaration block): every external surface MUST carry a `## Default Response` block with three non-empty field lines — `no_args`, `unclear_input`, `unattended` — written as an explicit rule for that surface; a surface without the block MUST fail the declaration guard. (FR-005, FR-007)
- **C-308** (standard declaration and overrides): a surface whose behavior equals the owner page's standard declaration MAY cite that standard by pointer and state only its specifics; the standards are declared once on the owner page and a surface override MUST be explicit, never a silent omission. (FR-007)
- **C-309** (decidability): the choice among summary, question and stop MUST be supported by an explicit rule or a program, so two independent readers reach the same decision on the same input; natural language is the expression layer only. (FR-007)
- **C-310** (unattended behavior): in an unattended or non-interactive run the surface MUST NOT block waiting for a user answer and MUST NOT answer on the user's behalf; it MUST report what input or confirmation is missing and stop. (FR-013)
- **C-311** (humanize no-arg instance): `/speckit.humanize` with no parameters MUST summarize the current session in the existing five-section report shape, with every fact anchored in that session and an explicit no-content statement when the session has no reportable work; the routing table MUST gain one top-down fifth row keyed on the declared `options_present` input (no content, no instruction, no options → `session-summary`), the `mode` domain MUST admit `session-summary`, and an options-only invocation MUST remain the existing `no-input` parse refusal outside the three triggers; the field domain and ordered table are owned by `references/run-mode.md`, not by the dated 080 design record. (FR-010)
- **C-312** (humanize execution boundary and substitution): the no-arg branch MUST dispatch no executor, acquire no concurrency slot, write no file and fabricate no session fact; the previous empty-call `no-input` refusal MUST be recorded as an FR-012 substitution, the routing test that pins the four-row table MUST be updated to five rows while the no-input anchors stay, and the options-only refusal remains. (FR-010, FR-012)

## 可追溯性

| 条款 | FR | 计划测试 |
|------|-----|----------|
| C-301 | FR-005, FR-013 | `test_surface_interface_declarations.py::test_all_external_surfaces_cover_triggers` |
| C-302 | FR-005 | `test_surface_interface_declarations.py::test_response_kind_closed` |
| C-303 | FR-006 | `test_humanize_session_summary.py::test_fact_anchors_traceable` |
| C-304 | FR-006 | `test_humanize_session_summary.py::test_empty_session_no_fabrication` |
| C-305 | FR-005, FR-009 | `test_surface_interface_declarations.py::test_no_bare_usage_default` |
| C-306 | FR-009 | `test_surface_interface_declarations.py::test_default_value_without_flags` |
| C-307 | FR-005, FR-007 | `test_surface_interface_declarations.py::test_default_response_block_present` |
| C-308 | FR-007 | `test_surface_interface_declarations.py::test_standard_pointer_and_override` |
| C-309 | FR-007 | `test_surface_interface_declarations.py::test_rules_explicit_and_reproducible` |
| C-310 | FR-013 | `test_humanize_session_summary.py::test_unattended_does_not_block` |
| C-311 | FR-010 | `test_humanize_session_summary.py::test_five_sections_from_session` |
| C-312 | FR-010, FR-012 | `test_humanize_session_summary.py::test_zero_dispatch_zero_write`; `test_humanize_command_surface.py::test_ip05_routing_table_order` (updated to five rows); `::test_ip07_no_input_usage_and_hint` (preserved) |

## 守卫义务

- The declaration guard reads the checker's inventory and fails on any external surface lacking the block or any of the three field lines; a standard pointer counts only when it resolves to the owner page's declared standard.
- The humanize tests use fixture sessions (populated and empty) and assert section order, anchor traceability, no fabrication, no dispatch record and an unchanged `git status`.
- The no-arg summary is a human-facing behavior change; it MUST be listed in the batch's substitution record with the old `no-input` empty-call behavior and the updated test pin.