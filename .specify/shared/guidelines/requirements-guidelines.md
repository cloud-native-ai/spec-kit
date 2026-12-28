# Requirements Guidelines

This document contains the detailed specification quality validation logic and guidelines for `/speckit.requirements`.

## Specification Quality Validation

After writing the initial spec, validate it against these quality criteria:

### Create Spec Quality Checklist

Generate a checklist file at `FEATURE_DIR/checklists/requirements.md`:

The three-section contract (`## Section Contract (三节契约)` below) adds two items to record:
- Open Questions: no blocking item remains and every entry carries a disposition
- Architecture: every assertion traces to an FR, SC or explicit constraint; plan references rather than repeats

```markdown
# Specification Quality Checklist: [FEATURE NAME]

**Purpose**: Validate specification completeness and quality before proceeding to planning
**Created**: [DATE]
**Feature**: [Link to spec.md]

## Content Quality

- [ ] Implementation details follow the class-scoped rule: `expression`-class specs stay strictly technology-agnostic (no languages, frameworks, APIs); `execution`-class specs per § Technology-Agnostic Exception (类作用域例外)
- [ ] Focused on user value and business needs
- [ ] Written for non-technical stakeholders
- [ ] All mandatory sections completed

## Requirement Completeness

- [ ] No [NEEDS CLARIFICATION] markers remain
- [ ] Requirements are testable and unambiguous
- [ ] Stability / containment claims name a baseline referent and a derivable allowed-delta set (owner: `.specify/shared/guidelines/closed-set-claims.md`)
- [ ] Success criteria are measurable
- [ ] Success criteria follow the class-scoped technology-agnostic rule: strictly technology-agnostic for `expression`-class specs; `execution`-class criteria may name acceptance-surface technical carriers and must still state a measurable result (owner: § Technology-Agnostic Exception (类作用域例外))
- [ ] All acceptance scenarios are defined
- [ ] Edge cases are identified
- [ ] Scope is clearly bounded
- [ ] Dependencies and assumptions identified
- [ ] Open Questions carries no blocking item and every entry has a disposition
- [ ] Architecture assertions each trace to an FR, SC or explicit constraint; plan references rather than repeats

## Feature Readiness

- [ ] All functional requirements have clear acceptance criteria
- [ ] User scenarios cover primary flows
- [ ] Feature meets measurable outcomes defined in Success Criteria
- [ ] Implementation details stay within the class-scoped exception: none leak into `expression`-class specifications (owner: § Technology-Agnostic Exception (类作用域例外))

## Notes

- Items marked incomplete require spec updates before `/speckit.clarify` or `/speckit.plan`
```

### Validation Process

**Run the deterministic checker first.** `python3 .specify/scripts/python/validate-requirements.py <spec>` judges the structural propositions mechanically: id contiguity per prefix, definition-row document order (anchored on definition rows, with the `## Clarifications` history excluded), reference resolvability including the bidirectional Shared-Strings check and the `Consumed by` reverse check, the active-marker count, and duplicate ids. Its verdicts are the authority for those propositions — **every count and every reference resolution recorded in the checklist derives from a checker run, never hand-typed**. Re-run it after any clarification write-back and stamp the checklist pass/fail **after** that re-run: a checklist stamped beforehand records a state the write-back has already replaced. This section claims no owner for any pre-existing count set, and where another document asserts such an owner, that assertion is not inherited here.

1. Review the spec against each checklist item
2. Document specific issues found (quote relevant spec sections)
3. Treat `Feature ID: Need clarification` as pending (requires `/speckit.clarify`)

**Sanctioned variant — clarify in-session first.** When a `[NEEDS CLARIFICATION]` marker can be settled inside the current session (one question round, each accepted answer recorded under `## Clarifications` > `### Session YYYY-MM-DD`), resolving it **before** the checklist is written is compliant, and the checklist is then *expected* to pass green on its first pass. A first-pass all-green checklist reached this way is a legitimate outcome, not a skipped validation step: the checklist MUST still be created, reviewed item by item, and stamped with pass/fail status. The iteration path below remains the fallback for markers that cannot be settled in-session and for items failing on other grounds.

### Handle Validation Results

- **All items pass**: Mark checklist complete and proceed
- **Items fail (excluding [NEEDS CLARIFICATION])**:
  1. List failing items and specific issues
  2. Update spec to address each issue
  3. Re-run validation (max 3 iterations)
  4. If still failing, document remaining issues and warn user

- **[NEEDS CLARIFICATION] markers remain**:
  1. Extract all markers from the spec
  2. **LIMIT CHECK**: Keep only 3 most critical (by scope/security/UX impact)
  3. Present options to user in table format:

     ```markdown
     ## Question [N]: [Topic]
     
     **Context**: [Quote relevant spec section]
     **What we need to know**: [Specific question]
     
     **Suggested Answers**:
     
     | Option | Answer | Implications |
     |--------|--------|--------------|
     | A      | [First answer] | [Implications] |
     | B      | [Second answer] | [Implications] |
     | C      | [Third answer] | [Implications] |
     | Custom | Provide your own | [How to provide] |
     
     **Your choice**: _[Wait for user response]_
     ```

  4. Number questions sequentially (Q1, Q2, Q3 — max 3 total)
  5. Present all questions together before waiting
  6. Update spec after user responds — record each accepted answer under `## Clarifications` > `### Session YYYY-MM-DD` (same convention as /speckit.clarify), never as loose bullets outside a session heading
  7. Re-run validation after all resolved

## Section Contract (三节契约)

Owner of the three-section rule body for `[[STR-001]]` `## Assumptions`, `[[STR-002]]` `## Open Questions` and `[[STR-003]]` `## Architecture`. `.specify/templates/requirements-template.md` carries only the heading skeleton and a short author-guidance comment; the status, body rule and deterministic label mapping live here and nowhere else.

- **Assumptions (`[[STR-001]]`) — mandatory for declared-class specs.** Every spec whose header declares `**Flow Class**` (execution or expression) carries an `Assumptions` section (H2 or H3 heading whose text starts with `Assumptions`) with at least one non-empty content item after HTML comments and fenced code blocks are stripped, or an explicit `None` when the spec rests on no assumptions. The deterministic validator label `assumptions-required` (`.specify/scripts/python/validate-requirements.py`) judges it: a missing or empty section fails naming the section, and undeclared legacy specs are exempt (scope, not decidability — same declaration predicate as `path-marker`). Answers settled by `/speckit.clarify` belong under `## Clarifications`, not here.
- **Open Questions (`[[STR-002]]`) — optional, non-blocking only.** Carries unresolved questions that do not block planning. Every entry has a stable `Q-NN` id and a disposition: `deferred` naming the owner and timing, or `resolved` pointing to the matching `## Clarifications` line. A blocking ambiguity MUST stay in its requirement row as the `[NEEDS CLARIFICATION:` marker — it MUST NOT live only in Open Questions. No validator label is assigned here; the requirements-quality checklist and review judge this section.
- **Architecture (`[[STR-003]]`) — optional requirement-level context.** Recommended for `execution`-class features with cross-component scope or external interface boundaries. Records requirement-level context: actors, components and boundaries, interfaces and data flow, and constraints. It MUST NOT define or duplicate FR or SC items and MUST NOT contradict them; every assertion traces to an FR, an SC or an explicit constraint, and `plan` references rather than repeats it. Detailed design — technical context, data model, contracts, structure — belongs to plan (`## Technical Context`, `## Project Structure`), not here. No validator label is assigned here; the requirements-quality checklist and review judge this section.

## Technology-Agnostic Exception (类作用域例外)

Owner of the class-scoped technology-agnostic rule for requirements artifacts: this section is the single rule-body definition point for the exception and its three boundary conditions. Consumer surfaces carry class-scoped wording or a pointer to this section and MUST NOT copy the boundary list.

The technology-agnostic rule is class-scoped — it applies according to the flow class declared in the spec header:

- **`expression` class** (`**Flow Class**: expression`): stays strictly technology-agnostic — FR and SC items MUST NOT name languages, frameworks, databases, internal APIs or other implementation details.
- **`execution` class** (`**Flow Class**: execution`): MAY name concrete technical carriers in FR/SC items — path (路径), script/command (脚本/命令), protocol/schema (协议/schema), tool/version (工具/版本), reproducible command (可复现命令) — only when the carrier belongs to the machine-observable acceptance surface (验收面) and removing it would make the criterion undecidable. An `execution`-class criterion MUST still state a measurable result (可测结果); implementation details alone are not a success criterion.

### Three boundary conditions (三条边界条件)

A technical carrier is allowed only when all three boundary conditions hold at once:

1. **Resolved class is `execution`** — the class resolved for the spec from its `**Flow Class**` declaration line is `execution`.
2. **Acceptance surface, not internal implementation design** — the technical token belongs to the machine-observable acceptance surface (验收面), not to internal implementation design (内部实现设计: data model, algorithms, module internals belong to plan).
3. **Necessary for decidability** — the technical token is necessary (必需) for the criterion to be decidable (可判定).

### Class switch read (类别开关读取)

The class switch reads only the header `**Flow Class**` declaration line via `.specify/scripts/python/flow-class-check.py --action lookup`; criteria and values are owned by `.specify/shared/definitions/flow-class-definitions.md`. An undeclared spec defaults to `execution` (默认 `execution`) with the existing marker. The class MUST NOT be inferred from content (不按内容推断); changing the declaration line re-baselines requirements gates under the existing re-baseline rule.

## General Guidelines

### Quick Rules

- Focus on **WHAT** users need and **WHY**
- Avoid HOW to implement (no tech stack, APIs, code structure) — except technical carriers allowed by the class-scoped exception (`expression`-class specs stay strictly technology-agnostic; `execution`-class criteria per § Technology-Agnostic Exception (类作用域例外))
- Written for business stakeholders, not developers
- Fill the three sections per `## Section Contract (三节契约)` above: `Assumptions` mandatory for declared-class specs (an item or explicit `None`), `Open Questions` non-blocking with dispositions, `Architecture` requirement-level only (detailed design belongs to plan)
- DO NOT create checklists embedded in the spec (separate command)
- User-facing wording and context rules are defined once in `.specify/shared/guidelines/user-facing-comprehension.md` (this file covers surface classes ⑤ and ⑦); its condition sets MUST NOT be restated here.
- Recorded gap, deliberately not filled: class ⑦'s plan- and task-artifact side carries no wording rules of its own — a stakeholder / plain-language / business search of those two templates returns zero hits — and this discipline adds none, because a plan and a task list are written for implementers rather than for stakeholders. Adding wording rules there would widen scope, not close a gap.

### Stability and containment claims

A requirement or success criterion that a machine-produced surface changes only within an enumerated set, or that anything "unaffected" stays identical, MUST follow `.specify/shared/guidelines/closed-set-claims.md` — read that owner; do not restate its criteria. Such a claim is a completion predicate: it MUST meet the owner's five requirements, and a hand-written byte-site list over a generated surface, or an undefined aggregate such as "unaffected leaves", is void.

### Section Requirements

- **Mandatory sections**: Must be completed for every feature
- **Optional sections**: Include only when relevant; remove entirely if not applicable
- **Three-section contract**: `Assumptions` is mandatory for declared-class specs (at least one non-empty item or an explicit `None`); `Open Questions` and `Architecture` are optional — status, item form and the full rule body are owned by `## Section Contract (三节契约)` below

### Acceptance Scenarios & SC Citation (验收场景与 SC 引用)

Every acceptance scenario line under `**Acceptance Scenarios**` MUST keep the Given/When/Then structure and explicitly reference the `SC-NNN` criterion it covers (for example `(SC-001)`). `.specify/scripts/python/validate-requirements.py` keeps resolving those references under `ref-resolvable`. The plan-stage SC acceptance coverage gate consumes these scenario links as coverage source (a) for every defined `SC-NNN`; the coverage semantics, valid-scenario predicate and failure classes are owned by `.specify/shared/workflow/acceptance-hardening.md` § Success Criteria Acceptance Coverage, and the plan mapping section is `## Success Criteria Acceptance Coverage` in `.specify/templates/plan-template.md`. A mention of an `SC-NNN` outside the scenario block and the plan mapping table is prose only, not a coverage link.

### For AI Generation

1. **Make informed guesses**: Use context, industry standards, common patterns
   - **Conceptual/philosophy inputs** (idea essays, methodology write-ups): first distill them into concrete deliverable slices — typically "what the system itself must embody" vs "what its consumers receive" — before drafting user stories; this cuts clarification rounds
2. **Document assumptions**: Record defaults in the Assumptions section
3. **Limit clarifications**: Maximum 3 [NEEDS CLARIFICATION] markers for critical decisions only
4. **Prioritize clarifications**: scope > security/privacy > user experience > technical details
5. **Think like a tester**: Every vague requirement should fail "testable and unambiguous"
6. **Use the three sections per the owner**: record defaults in `Assumptions` (`[[STR-001]]`), non-blocking open items in `Open Questions` (`[[STR-002]]`), and requirement-level context in `Architecture` (`[[STR-003]]`) — rule body in `## Section Contract (三节契约)`; detailed design belongs to plan
7. **Apply the class-scoped technology-agnostic rule**: `expression`-class specs stay strictly technology-agnostic; `execution`-class criteria may name acceptance-surface technical carriers and must still state a measurable result (owner: § Technology-Agnostic Exception (类作用域例外))

**Examples of reasonable defaults (don't ask about these)**:
- Data retention: Industry-standard for the domain
- Performance: Standard web/mobile expectations unless specified
- Error handling: User-friendly messages with appropriate fallbacks
- Authentication: Standard session-based or OAuth2 for web apps
- Integration patterns: RESTful APIs unless specified

### Success Criteria Guidelines

Success criteria must be:
1. **Measurable**: Include specific metrics (time, percentage, count, rate)
2. **Technology-agnostic by class (类作用域)**: `expression`-class criteria stay strictly technology-agnostic (no frameworks, languages, databases, or tools); `execution`-class criteria follow § Technology-Agnostic Exception (类作用域例外) — technical carriers only on the acceptance surface, with a measurable result
3. **User-focused**: Outcomes from user/business perspective
4. **Verifiable**: Can be tested without knowing implementation details

**Good examples**:
- "Users can complete checkout in under 3 minutes"
- "System supports 10,000 concurrent users"
- "95% of searches return results in under 1 second"

**Bad examples** (implementation-focused):
- "API response time is under 200ms" → use "Users see results instantly"
- "Database can handle 1000 TPS" → use user-facing metric
- "React components render efficiently" → framework-specific
