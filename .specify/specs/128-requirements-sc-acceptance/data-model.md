# Data Model — Requirements SC Acceptance（需求模板与 SC 验收门）

**Feature**: 128-requirements-sc-acceptance | **Date**: 2026-12-16 | **Spec**: `.specify/specs/128-requirements-sc-acceptance/requirements.md`

本特性没有运行时存储或数据库：全部实体是**文档内嵌记录**或**确定性判定结构**，其形态由契约测试与既有校验器读取。章节标题字面量以 `[[STR-001]]` / `[[STR-002]]` / `[[STR-003]]` 引用（requirements § Shared Strings）。包级结构见 `plan.md` § Project Structure。

## E-1 — Template Section Contract（模板三节契约）

Carrier: `templates/requirements-template.md`（镜像 `.specify/templates/requirements-template.md`）；规则正文 owner `shared/guidelines/requirements-guidelines.md` § Section Contract (三节契约)。

| Section | Heading (verbatim) | Status | Body rule | Deterministic label |
|---------|--------------------|--------|-----------|---------------------|
| Assumptions | `[[STR-001]]` | mandatory for declared-class specs | ≥1 non-empty content line after stripping HTML comments / fenced blocks, or explicit `None`; at least 2-space-separated author-guidance comment directly under the heading | `assumptions-required` |
| Open Questions | `[[STR-002]]` | optional, non-blocking only | items carry stable `Q-NN` id + disposition (`deferred` with owner/timing, or `resolved` pointing to a `## Clarifications` line); blocking ambiguity keeps the `[NEEDS CLARIFICATION:` marker | none (checklist + review) |
| Architecture | `[[STR-003]]` | optional, requirement-level context | actors / components / boundaries / interfaces / data flow / constraints; MUST NOT define or duplicate FR/SC; detailed design belongs to plan | none (checklist + review) |

Order invariant: the three H2 sections sit after `## Success Criteria` (including its subsections) and before `## Shared Strings`, in the order STR-001, STR-002, STR-003. Guidance comments carry status / item form / relation to existing sections; the template contains no criteria table or how-to-decide sentence (preserves `test_flow_class_spec_declaration.py` template assertions) and prefills no real content.

## E-2 — Declared-class scope predicate

| Field | Rule |
|-------|------|
| `flow_class` | read from the header line matching `^\*\*Flow Class\*\*\s*:\s*(\S+)\s*$`; values owned by `shared/declarations/facts/flow-class-classes.yaml` |
| `declared` | true only when the header line is present; `assumptions-required` runs only when `declared` is true |
| `legacy` | undeclared spec: outside the closure system; no `assumptions-required` finding (same scope rule as `path-marker`) |

## E-3 — Technology-Agnostic Exception

Carrier: `shared/guidelines/requirements-guidelines.md` § Technology-Agnostic Exception (类作用域例外)（唯一 owner）.

| Field | Rule |
|-------|------|
| `expression_scope` | strictly technology-agnostic: FR/SC MUST NOT name languages, frameworks, databases, internal APIs or other implementation details |
| `execution_scope` | MAY name technical carriers (path, script/command, protocol/schema, tool/version, reproducible command) only on the machine-observable acceptance surface; MUST still state a measurable result |
| `boundary_1` | resolved class is `execution` |
| `boundary_2` | technical token belongs to the acceptance surface, not internal implementation design (data model / algorithms / module internals belong to plan) |
| `boundary_3` | technical token is necessary for decidability |
| `class_switch` | read-only declaration line via `scripts/python/flow-class-check.py --action lookup`; undeclared defaults to `execution` with the existing marker; never inferred from content |

## E-4 — SC Coverage Link

Semantics owner: `shared/workflow/acceptance-hardening.md` § Success Criteria Acceptance Coverage.

| Field | Rule |
|-------|------|
| `sc_id` | a defined `SC-NNN` in `requirements.md` (definition regex `^- \*\*SC-(\d{3})\*\*:`) |
| `source_a` | an acceptance-scenario item line inside a requirements `**Acceptance Scenarios**` block that explicitly references the `SC-NNN` |
| `source_b` | a valid row of the plan `## Success Criteria Acceptance Coverage` table (E-5) naming the `SC-NNN` |
| `prose_mention` | an `SC-NNN` mention outside both structural surfaces is NOT a coverage link |
| `covered(sc)` | `source_a` matched OR at least one valid `source_b` row exists; all rows for the same `SC-NNN` must be valid |

## E-5 — Plan Coverage Map Row

Carrier: plan `## Success Criteria Acceptance Coverage` (H2, exactly once in the template; mandatory section).

| Column (in order) | Rule |
|-------------------|------|
| `SC` | carries `SC-NNN`; an id not defined in requirements is an unknown-SC failure naming that id |
| `Acceptance scenario` | valid scenario cell: non-empty and pointing to a valid acceptance scenario — either a requirements scenario locator matching `US(\d+)\s*场景\s*\d+` whose `US<n>` resolves to an existing `### User Story <n>` heading in requirements.md, or a plan-level Given/When/Then scenario carrying the whole-word markers `Given`, `When`, `Then` in order (case-insensitive); blank/`—`-style empty cell is the empty-scenario failure; a non-empty cell matching neither form is the invalid-scenario-locator failure naming that SC |
| `Verification path / evidence` | non-empty cell pointing at the verification path or evidence; empty cell makes the row invalid and names the SC |

Row validity: defined SC + valid scenario cell (non-empty with a valid locator per above) + non-empty verification/evidence cell. Duplicate rows for one SC are all judged; one invalid row fails even beside a valid row.

## E-6 — Plan Gate Finding (`sc-acceptance-coverage`)

| Field | Rule |
|-------|------|
| `check` | `sc-acceptance-coverage` (name owned by `shared/declarations/facts/driver-gate-roster.yaml` `statement.checks`; severity `error`; NOT in `strict_exempt`) |
| `failure classes` | (1) uncovered `SC-NNN`; (2) undefined SC reference in a coverage-link surface; (3) empty scenario cell; (4) empty verification/evidence cell; (5) non-empty scenario cell not pointing to a valid acceptance scenario (invalid scenario locator) |
| `named id` | every finding message names the specific SC id (or ids) it judges |
| `stage` | plan stage only, executed via `pre-analyze-check.py --stage plan` at the existing `G-plan-fact` call point (no new operator row) |
| `determinism` | same input → same findings/decision; no network; no model judgement; class-neutral (no `flow_class` branch in the check) |
| `no-SC case` | zero SC definitions → zero uncovered items (no fabricated failure) |

## E-7 — Check Roster Entry

| Field | Rule |
|-------|------|
| `statement.checks` | appends `sc-acceptance-coverage` to the existing list in `shared/declarations/facts/driver-gate-roster.yaml` |
| `statement.stages` | unchanged (`requirements` / `plan` / `tasks`) |
| `statement.severities` | unchanged; call-site literal `error` keeps the check blocking |
| `statement.strict_exempt` | must NOT contain `sc-acceptance-coverage` |

## E-8 — Adjacent Points Register（划界记录）

| Point | Current anchor (baseline) | Owner | Disposition |
|-------|---------------------------|-------|-------------|
| expression-class Phase-1 artifacts still unconditional | `skills/internal/create-plan/SKILL.md` § Phase 1 (from line 239; output line 257) | plan-stage design artifact policy | not-applicable — zero change (out of scope) |
| post-remediation restatement sweep is one hop | `skills/internal/analyze-artifacts/SKILL.md` line 43; `references/validation-and-report.md` rerun delta | analyze stage | not-applicable — zero change |
| derived-count revisit | `shared/constants/clarify-taxonomy.md` line 95 (Mode A only) | clarify taxonomy | not-applicable — zero change |
| constitution sync propagation fixed template | `skills/internal/manage-constitution/SKILL.md` § Step 4 (from line 316, 5-item list) | constitution revision skill | not-applicable — zero change |

## E-9 — Expected Artifact Set & Evidence Sink

| Field | Rule |
|-------|------|
| `baseline_referent` | feature base commit `3152eaa216f281b881e5df14ca68180fac3e142c` |
| `comparison_unit` | Expected Artifact Set member paths + evidence-sink path family (`.specify/specs/128-requirements-sc-acceptance/test-evidence/`) + spec-root evidence files (`coverage-baseline.txt`, `baseline-failed.txt`; FR-019 / `skills/external/sdd-loop-driver/references/efficiency-model.md` §2) |
| `allowed_delta` | named members ∪ mirror projections derived from edited sources by `scripts/python/sync-mirrors.py`; complement byte-identical to baseline; invariants inside the set (no unexpanded placeholders, existing section sequences/headings kept) |
| `undefined_aggregates` | zero ("unaffected leaves" style phrases void per `shared/guidelines/closed-set-claims.md`) |

## E-10 — Fixture Matrix (evidence carrier, test data)

Lives under `tests/fixtures/requirements-sc-acceptance/` and `tests/fixtures/acceptance-hardening/` (updated plan-stage fixtures); not product surface.

| Fixture group | Shape | Proves |
|---------------|-------|--------|
| `sections/` | declared valid / missing-Assumptions / empty-Assumptions / explicit-`None` / H3-Assumptions / legacy-undeclared requirement docs | validator label red/green + scope exemption (FR-003, FR-007) |
| `gate/` | plan+requirements pairs: covered (both sources), missing SC, unknown SC, empty scenario, empty evidence, duplicate invalid row (its invalid row carries a non-empty scenario cell failing the valid-locator predicate), prose-only omission, no-SC | gate pass/fail, named ids, determinism, class neutrality (FR-011, FR-015) |
| `class/` | execution sample (SC with path/command acceptance carrier) + expression sample (SC with framework detail) | exception judgment + class lookup (FR-010) |
| `tests/fixtures/acceptance-hardening/{positive,inherited-clean,inherited-mutation,premise-mutation,runtime-gap-mutation,runtime-zero-row}/plan.md` | updated to carry a valid coverage section | existing plan-stage fixtures stay green under the new blocking check (FR-015, FR-019) |
| `tests/fixtures/expression_line/requirements.md` | updated to carry `## Assumptions` | existing validator integration fixture stays green (FR-003) |

## Validation Rules

- **V-1** `assumptions-required` fires only on a spec whose header declares `**Flow Class**`; an undeclared legacy doc yields no finding.
- **V-2** A section heading is detected at H2 or H3 and the heading text starts with the section name literal; body runs to the next heading of the same or higher level.
- **V-3** "Empty" content means no non-whitespace line remains after removing HTML comments and fence-blanked lines; a sole `None` (optionally list-prefixed) or any non-empty item satisfies.
- **V-4** Coverage source (a) requires the SC reference to sit inside a `**Acceptance Scenarios**` block item line; a mention anywhere else is not a link.
- **V-5** Coverage source (b) cells are positional (SC / scenario / verification path-evidence) per the template column set; empty cells use the existing `blank_cell` set (`""`, `-`, `--`, `—`, `–`); scenario-cell validity follows the decidable locator predicate in E-5 (an empty cell or a non-empty cell carrying no valid locator is an invalid row).

## Invariants

- **I-1** Each new rule has exactly one definition point (C-403): three-section contract + exception in `shared/guidelines/requirements-guidelines.md`; coverage semantics in `shared/workflow/acceptance-hardening.md`; operator/call point in `shared/workflow/expression-gates.md`; check names in `shared/declarations/facts/driver-gate-roster.yaml`.
- **I-2** `validate-requirements.py` `LABELS` length equals 7 and the docstring enumeration equals the pinned `REQUIREMENTS_CHECKS` set after the same-trip re-pin.
- **I-3** `PLAN_H2_SEQUENCE` equals 12 entries with the new H2 appended after `## Phase 1: Design Artifacts Summary`; Decision Tensions → Project Structure → Fact Impact Sweep adjacency stays intact.
- **I-4** The `sc-acceptance-coverage` check reads only requirements.md and plan.md text (stdlib, deterministic); it never branches on `flow_class`.
- **I-5** Every affected existing plan-stage fixture carries a valid coverage link (E-10) and existing assertions are not weakened.
- **I-6** Scope predicate parity: `assumptions-required` and `path-marker` read the same declaration-only flow-class predicate.
- **I-7** Mirrors of all edited framework sources are byte-identical via `sync-mirrors.py`; no hand-edited mirror.
- **I-8** Confirmation-gate scanner baseline (30 blocking gates / 0 violations, measured 2026-12-16) stays unchanged; no blocking-pattern wording added.
- **I-9** The change set is enclosed by the Expected Artifact Set plus the evidence-sink path family; existing `.specify/specs/` directories are never rewritten.
