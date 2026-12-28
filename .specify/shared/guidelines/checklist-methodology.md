# Checklist Methodology

This document contains detailed examples, anti-examples, and methodology guidance for the `/speckit.checklist` command.

## Core Concept: "Unit Tests for English"

Checklists are **UNIT TESTS FOR REQUIREMENTS WRITING** — they validate the quality, clarity, and completeness of requirements in a given domain.

**NOT for verification/testing**:
- NOT "Verify the button clicks correctly"
- NOT "Test error handling works"
- NOT "Confirm the API returns 200"
- NOT checking if code/implementation matches the plan/specifications

**FOR requirements quality validation**:
- "Are visual hierarchy requirements defined for all card types?" [Completeness]
- "Is 'prominent display' quantified with specific sizing/positioning?" [Clarity]
- "Are hover state requirements consistent across all interactive elements?" [Consistency]
- "Are accessibility requirements defined for keyboard navigation?" [Coverage]
- "Do the requirements define what happens when logo image fails to load?" [Edge Cases]

## Category Structure

Group items by requirement quality dimensions:
- **Requirement Completeness** — Are all necessary requirements documented?
- **Requirement Clarity** — Are requirements specific and unambiguous?
- **Requirement Consistency** — Do requirements align without conflicts?
- **Acceptance Criteria Quality** — Are success criteria measurable?
- **Scenario Coverage** — Are all flows/cases addressed?
- **Edge Case Coverage** — Are boundary conditions defined?
- **Non-Functional Requirements** — Performance, Security, Accessibility — are they specified?
- **Dependencies & Assumptions** — Are they documented and validated?
- **Ambiguities & Conflicts** — What needs clarification?

## How To Write Checklist Items

### Item Structure Pattern

Each item should follow:
- Question format asking about requirement quality
- Focus on what's WRITTEN (or not written) in the requirements (What)
- Include quality dimension in brackets [Completeness/Clarity/Consistency/etc.]
- Reference requirement section using `[Req §...]` (e.g., `[Req §FR-001]`)
- Use `[Gap]` marker when checking for missing requirements

### Examples by Quality Dimension

**Completeness**:
- "Are error handling requirements defined for all API failure modes? [Gap]"
- "Are accessibility requirements specified for all interactive elements? [Completeness]"
- "Are mobile breakpoint requirements defined for responsive layouts? [Gap]"

**Clarity**:
- "Is 'fast loading' quantified with specific timing thresholds? [Clarity, Req §NFR-2]"
- "Are 'related episodes' selection criteria explicitly defined? [Clarity, Req §FR-5]"
- "Is 'prominent' defined with measurable visual properties? [Ambiguity, Req §FR-4]"

**Consistency**:
- "Do navigation requirements align across all pages? [Consistency, Req §FR-10]"
- "Are card component requirements consistent between landing and detail pages? [Consistency]"

**Coverage**:
- "Are requirements defined for zero-state scenarios (no episodes)? [Coverage, Edge Case]"
- "Are concurrent user interaction scenarios addressed? [Coverage, Gap]"
- "Are requirements specified for partial data loading failures? [Coverage, Exception Flow]"

**Measurability**:
- "Are visual hierarchy requirements measurable/testable? [Acceptance Criteria, Req §FR-1]"
- "Can 'balanced visual weight' be objectively verified? [Measurability, Req §FR-2]"

### Scenario Classification & Coverage

Check if requirements exist for: Primary, Alternate, Exception/Error, Recovery, Non-Functional scenarios.
- For each scenario class: "Are [scenario type] requirements complete, clear, and consistent?"
- If scenario class missing: "Are [scenario type] requirements intentionally excluded or missing? [Gap]"
- Include resilience/rollback when state mutation occurs

### Traceability Requirements

- MINIMUM: items MUST meet the traceability floor owned by `TRACEABILITY_FLOOR_PERCENT` in `.specify/scripts/python/validate-checklist.py` (the deterministic `traceability` check computes the ratio and flags a rate below the floor)
- Each item should reference: requirement section `[Req §X]`, or a gap marker from the closed set `TRACE_MARKERS` in `.specify/scripts/python/validate-checklist.py` (markers are illustrated in the examples below)
- When citing specification artifacts, MUST ask whether the spec decision is traceable to a requirement
- If no ID system exists: "Is a requirement & acceptance criteria ID scheme established? [Traceability]"

### Surface & Resolve Issues

Ask questions about the requirements themselves:
- Ambiguities: "Is the term 'fast' quantified with specific metrics? [Ambiguity, Req §NFR-1]"
- Conflicts: "Do navigation requirements conflict between §FR-10 and §FR-10a? [Conflict]"
- Assumptions: "Is the assumption of 'always available podcast API' validated? [Assumption]"
- Dependencies: "Are external podcast API requirements documented? [Dependency, Gap]"

## Content Consolidation Rules

- Soft cap: the item-count soft cap is owned by `SOFT_CAP_ITEMS` in `.specify/scripts/python/validate-checklist.py` — prioritize by risk/impact at the cap, and when covering FR/SC and delivery/task ranges needs more items use the `**Overflow**:` declaration rule in § Validator and Mechanical Lint Rules (a valid declaration passes the `soft-cap` check dimension with zero findings; over the cap without it reports the `soft-cap-overflow-undeclared` warning; no second numeric hard cap)
- Merge near-duplicates checking the same requirement aspect
- If >5 low-impact edge cases, create one item: "Are edge cases X, Y, Z addressed in requirements? [Coverage]"

## Prohibited Patterns (makes it an implementation test)

- Any item starting with a word from `FORBIDDEN_LEADING` in `.specify/scripts/python/validate-checklist.py` + implementation behavior
- References to code execution, user actions, system behavior
- "Displays correctly", "works properly", "functions as expected"
- "Click", "navigate", "render", "load", "execute"
- Test cases, test plans, QA procedures
- Implementation details (frameworks, APIs, algorithms)
- Converting design decisions into requirements without justification

## Required Patterns (tests requirements quality)

- "Are [requirement type] defined/specified/documented for [scenario]?"
- "Is [vague term] quantified/clarified with specific criteria?"
- "Are requirements consistent between [section A] and [section B]?"
- "Can [requirement] be objectively measured/verified?"
- "Are [edge cases/scenarios] addressed in requirements?"
- "Do the requirements define [missing aspect]?"

## Example Checklist Types

### UX Requirements Quality (`ux.md`)

- "Are visual hierarchy requirements defined with measurable criteria? [Clarity, Req §FR-1]"
- "Is the number and positioning of UI elements explicitly specified? [Completeness, Req §FR-1]"
- "Are interaction state requirements (hover, focus, active) consistently defined? [Consistency]"
- "Are accessibility requirements specified for all interactive elements? [Coverage, Gap]"
- "Is fallback behavior defined when images fail to load? [Edge Case, Gap]"
- "Can 'prominent display' be objectively measured? [Measurability, Req §FR-4]"

### API Requirements Quality (`api.md`)

- "Are error response formats specified for all failure scenarios? [Completeness]"
- "Are rate limiting requirements quantified with specific thresholds? [Clarity]"
- "Are authentication requirements consistent across all endpoints? [Consistency]"
- "Are retry/timeout requirements defined for external dependencies? [Coverage, Gap]"
- "Is versioning strategy documented in requirements? [Gap]"

### Performance Requirements Quality (`performance.md`)

- "Are performance requirements quantified with specific metrics? [Clarity]"
- "Are performance targets defined for all critical user journeys? [Coverage]"
- "Are performance requirements under different load conditions specified? [Completeness]"
- "Can performance requirements be objectively measured? [Measurability]"
- "Are degradation requirements defined for high-load scenarios? [Edge Case, Gap]"

### Security Requirements Quality (`security.md`)

- "Are authentication requirements specified for all protected resources? [Coverage]"
- "Are data protection requirements defined for sensitive information? [Completeness]"
- "Is the threat model documented and requirements aligned to it? [Traceability]"
- "Are security requirements consistent with compliance obligations? [Consistency]"
- "Are security failure/breach response requirements defined? [Gap, Exception Flow]"

## Anti-Examples: What NOT To Do

**WRONG — These test implementation, not requirements:**

```markdown
- [ ] CHK001 - Verify landing page displays 3 episode cards [Req §FR-001]
- [ ] CHK002 - Test hover states work correctly on desktop [Req §FR-003]
- [ ] CHK003 - Confirm logo click navigates to home page [Req §FR-010]
- [ ] CHK004 - Check that related episodes section shows 3-5 items [Req §FR-005]
```

**CORRECT — These test requirements quality:**

```markdown
- [ ] CHK001 - Are the number and layout of featured episodes explicitly specified? [Completeness, Req §FR-001]
- [ ] CHK002 - Are hover state requirements consistently defined for all interactive elements? [Consistency, Req §FR-003]
- [ ] CHK003 - Are navigation requirements clear for all clickable brand elements? [Clarity, Req §FR-010]
- [ ] CHK004 - Is the selection criteria for related episodes documented? [Gap, Req §FR-005]
- [ ] CHK005 - Are loading state requirements defined for asynchronous episode data? [Gap]
- [ ] CHK006 - Can "visual hierarchy" requirements be objectively measured? [Measurability, Req §FR-001]
```

**Key Differences:**
- Wrong: Tests if the system works correctly → Correct: Tests if the requirements are written correctly
- Wrong: Verification of behavior → Correct: Validation of requirement quality
- Wrong: "Does it do X?" → Correct: "Is X clearly specified?"

## Validator and Mechanical Lint Rules

The deterministic engine is `.specify/scripts/python/validate-checklist.py` (read-only, standard library only, zero disk writes; exit codes `0` = no error, `1` = at least one error, `2` = input/parse error). Its closed vocabularies and numeric thresholds are owned only by its module-level constants; this page owns the rule narrative, the `**Overflow**:` declaration syntax and red/green examples, and cites the engine constants by path + constant name — it carries no second copy of the vocabularies or thresholds. Invoke the default structural mode with the checklist path (optional `--requirements <path>`, `--repo <root>`, `--json`); invoke the mechanical lints with `--lint <rule|all>`. Both modes share the same interface, exit codes and JSON payload schema (`file`, `status`, `checks`, `errors`, `warnings`, `findings`, `scanned`).

### chk-contiguous

- **Rule**: recognizes checkbox items outside fenced code blocks; CHK numbering MUST start at CHK001, be unique, ascending in document order and three-digit zero-padded. Missing numbers, duplicates, out-of-order ids, non-canonical ids and malformed item rows are reported as `chk-contiguous` error findings with line numbers; zero items exit 2.
- **Red example**: a list jumping from CHK001 to CHK003 reports a `chk-contiguous` error finding on the CHK003 line and exits 1 (red).
- **Green example**: CHK001, CHK002, CHK003 in order produce no `chk-contiguous` finding and exit 0 (green).

### traceability

- **Rule**: every item MUST carry at least one trace element — a requirement anchor (`[Req §...]`, `FR-nnn`, `SC-nnn`, `US-n` / `User Story n`, `Edge Case(s)`, contract clause `C-nnn`) or a gap marker from `TRACE_MARKERS`; the traceability ratio is judged against `TRACEABILITY_FLOOR_PERCENT` by integer cross-multiplication (below the floor is an error finding); an item with no trace element gets a per-item warning finding with its line number; when `requirements.md` parses, every referenced anchor MUST resolve and a dangling anchor is an error finding; missing or unparsable requirements exit 2.
- **Red example**: a checklist whose traceable share falls below `TRACEABILITY_FLOOR_PERCENT`, or one citing a nonexistent `FR-nnn` anchor, reports a `traceability` error finding (red).
- **Green example**: every item cites an existing `FR-nnn` / `SC-nnn` anchor or a member of `TRACE_MARKERS` and meets the floor (green).

### forbidden-leading

- **Rule**: the first word of the item body after the CHK id, skipping leading whitespace and punctuation, is matched case-insensitively on word boundaries against `FORBIDDEN_LEADING`; a hit is a `forbidden-leading` error finding with its line number. Words that only start with a forbidden token (e.g. `Checklist`) do not match; question-form items (e.g. `Are ...`) pass.
- **Red example**: an item body whose first word belongs to `FORBIDDEN_LEADING` reports a `forbidden-leading` error finding and exits 1 (red).
- **Green example**: a question-form item starting with `Are ...`, or an item starting with `Checklist`, reports no `forbidden-leading` finding (green).

### file-line

- **Rule**: `<repo-relative path with extension>:<line>` references in item lines resolve against the repo root (`--repo` or the nearest `.git` ancestor); the file MUST exist and the line number MUST fall within `1..file line count`. A missing file, a non-numeric / non-positive / beyond-EOF line number, and a path escaping the repo root (including a symlink realpath target) are `file-line` error findings with line numbers; an in-root symlink target passes. When the repo root cannot be resolved the `file-line` check is `degraded` with the `repo-unresolvable` warning and total `status=degraded` unless an error finding yields `error`.
- **Red example**: an item referencing a missing file or an out-of-range line reports a `file-line` error finding (red).
- **Green example**: an item referencing an existing in-repo file at an in-range line passes with no `file-line` finding (green).

### soft-cap

- **Rule**: the item-count soft cap is owned by `SOFT_CAP_ITEMS`; the `soft-cap` check is the fifth `checks[]` entry in default structural mode. At or under the cap no declaration is needed (`soft-cap` entry `status=pass`, `count=0`). When covering FR/SC and delivery/task ranges needs more items, the header meta block (before the first `##`) MUST carry a non-empty `**Overflow**:` declaration line with the reason and coverage map; a valid declaration yields zero soft-cap findings (`status=pass`, `count=0`) and does not exempt the four structural checks or lint error findings (total exit code follows total error count). Over the cap without a valid declaration reports the `soft-cap-overflow-undeclared` warning (`soft-cap` entry `status=pass`, `count=1`; exit code unchanged). No second numeric hard cap; historical dated checklists are not rescanned.
- **Red example**: an over-cap checklist with no `**Overflow**:` declaration line emits the `soft-cap-overflow-undeclared` warning (red).
- **Green example**: an over-cap checklist whose header meta block carries a non-empty `**Overflow**:` declaration line (reason + coverage map) emits zero soft-cap findings (green).

### scope-predicate-drift

- **Rule**: extracts three predicate dimensions from FR/SC definition lines and checklist items — `quantifier` (closed phrases in `QUANTIFIERS`), `condition` (clauses introduced by `CONDITION_LEADERS`, cut at comma/semicolon/sentence end) and `subject` (phrase before the first canonical modal on definition lines; for question items the phrase after `QUESTION_AUXILIARIES` up to the first `PREDICATE_LEADERS` word). The normalization key is ASCII lowercase with Markdown/backticks stripped, whitespace collapsed and trailing punctuation trimmed. Comparison pairs are a referenced FR/SC against its checklist item anchors (`FR-nnn` / `SC-nnn` / `Req §...`) and a paired FR against its carried SC (`承载：` / `承载` list or FR naming SC). It reports a `scope-predicate-drift` error finding naming both source and target line numbers only when both sides carry a non-empty extraction on a dimension and the normalized sets differ; one-sided absence and question-item omission do not report; `## Clarifications` and narrative lines are excluded.
- **Red example**: an FR and its checklist item both carry a quantifier from `QUANTIFIERS` but different normalized sets — the lint reports `scope-predicate-drift` naming both lines (red).
- **Green example**: an FR and its checklist item use the same normalized quantifier, condition and subject phrases — no finding (green).

### modal-verb-consistency

- **Rule**: uses the closed modal set and three strength tiers owned by `MODAL_VERBS`; inline code spans (backtick-delimited) and fenced code blocks are excluded from extraction and judgment. Over FR/SC definition lines excluding `## Clarifications`: a missing canonical modal is reported only on FR definition lines (descriptive SC lines are exempt); lowercase or mixed-case variants on definition lines are findings; when an FR and its carried SC or referencing checklist item both carry canonical modals in different tiers, a finding names both line numbers (an SC definition line participates only when both ends carry canonical modals); narrative lines and question-form checklist items without canonical modals do not participate.
- **Red example**: an FR line using a lowercase variant outside a code span reports `modal-verb-consistency`; an FR with a strong-tier modal paired with its SC carrying a weak-tier modal reports the tier mismatch naming both lines (red).
- **Green example**: an FR and its carried SC use the same strength tier with canonical spelling, and backtick-wrapped example words in rule prose are ignored (green).

### credential-channel-cross-reference

- **Rule**: the closed trigger sets `CREDENTIAL_TERMS` and `CHANNEL_TERMS` are matched over FR/SC definition lines excluding `## Clarifications` (ASCII case-insensitive word-boundary; CJK substring). Every referenced FR/SC/§ anchor in a triggered line MUST resolve (dangling → finding); a credential-triggered line referencing a channel-triggered line (or the reverse) forms a declared pairing that MUST cross-reference back (one-way missing → finding), and a referenced line pointing to another complementary-trigger line or itself is a conflict finding. Non-triggered lines produce no findings; every finding carries `label=credential-channel-cross-reference` and names the trigger and target line numbers.
- **Red example**: a credential-triggered FR citing a channel-triggered SC that does not cite back reports a one-way pairing finding, and a dangling anchor in a triggered line reports a finding (red).
- **Green example**: the credential-triggered line and its channel-triggered partner cross-reference each other and every anchor resolves — zero findings (green).
