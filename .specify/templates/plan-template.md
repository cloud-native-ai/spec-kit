# Implementation Plan: [SPEC]

**Branch**: `[###-spec-name]` | **Date**: [DATE] | **Spec**: [link]
**Requirement → Feature**: `[REQUIREMENTS_KEY]` → Feature [FEATURE_ID] [FEATURE_NAME]
**Input**: Specification from `.specify/specs/[REQUIREMENTS_KEY]/requirements.md`

**Note**: This template is filled in by the `/speckit.plan` command, which **replaces** every `[PLACEHOLDER]` token in place — it MUST NOT append a second copy of this template below the filled content. See the `/speckit.plan` command for the execution workflow.

> **Concurrency obligation (执行义务，按指针抵达)**: this plan authorizes execution bodies. Each one follows the framework's single concurrency obligation — consider concurrency first, default to it when the class and capability allow, and name a reason code plus record the `requested` / `effective` / `effective_reason` reading when serial. The obligation's authored text is `shared/definitions/subagent-definitions.md` § The Concurrency Obligation; its class table is `shared/declarations/facts/concurrency-class.yaml`, its reason codes `shared/declarations/facts/serial-reason.yaml`, and its reading fields `shared/declarations/facts/effective-concurrency.yaml`. This template restates none of their rules.

## Summary

[Extract from spec: primary requirement + technical approach from research]

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: [e.g., Python 3.11, Swift 5.9, Rust 1.75 or NEEDS CLARIFICATION]  
**Primary Dependencies**: [e.g., FastAPI, UIKit, LLVM or NEEDS CLARIFICATION]  
**Storage**: [if applicable, e.g., PostgreSQL, CoreData, files or N/A]  
**Testing**: [e.g., pytest, XCTest, cargo test or NEEDS CLARIFICATION]  
**Target Platform**: [e.g., Linux server, iOS 15+, WASM or NEEDS CLARIFICATION]
**Project Type**: [single/web/mobile - determines source structure]  
**Performance Goals**: [domain-specific, e.g., 1000 req/s, 10k lines/sec, 60 fps or NEEDS CLARIFICATION]  
**Constraints**: [domain-specific, e.g., <200ms p95, <100MB memory, offline-capable or NEEDS CLARIFICATION]  
**Scale/Scope**: [domain-specific, e.g., 10k users, 1M LOC, 50 screens or NEEDS CLARIFICATION]

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

<!--
  ACTION REQUIRED for /speckit.plan:
  Do NOT hard-code principle names here. Instead, read `.specify/constitution.md`,
  enumerate every heading matching `### <roman-or-arabic-numeral>. <name>` (e.g.
  `### I. Template-First Architecture`, `### IV. Test-First Development`), and render
  ONE row in the table below per principle in the exact order they appear in the
  constitution. Include the principle's NON-NEGOTIABLE / MANDATORY annotation verbatim
  when present. This avoids the drift documented in the constitution's Sync Impact Report.

  Each row must contain:
  - Principle (verbatim heading without the leading `### N.`)
  - Compliance ("✅ Pass" / "❌ Fail" / "⚠ Partial — see Complexity Tracking")
  - Evidence (one-line citation pointing at the design artefact that demonstrates compliance)
-->

**Core Principles Compliance** (rendered from `.specify/constitution.md`):

| # | Principle | Compliance | Evidence |
|---|-----------|------------|----------|
| I | [PRINCIPLE_1_NAME] [NON-NEGOTIABLE?] | ✅ Pass / ❌ Fail / ⚠ Partial | [one-line evidence: file or section] |
| II | [PRINCIPLE_2_NAME] [NON-NEGOTIABLE?] | ✅ Pass / ❌ Fail / ⚠ Partial | [...] |
| ... | [continue for every principle declared in constitution.md] | | |

**Gates Status**: [✅ All gates pass / ❌ Specific gate failures with justification — list failing principle numbers and link to Complexity Tracking row]

**Re-check after Phase 1**: [Date and short note when the post-design re-check was run; copy the same table refreshed against the design artefacts]

## Decision Tensions

*Owner of the record shape, the admissibility criteria, the rejection forms and the load-bearing
threshold: `.specify/shared/guidelines/decision-tension.md` — one pointer, read from the repository
root (the same form this template uses for `.specify/constitution.md`); a plan artifact lives
under `.specify/specs/<key>/`, so a plan-directory-relative link would resolve to a path that does
not exist. This section lists the field names and points at that file — it MUST NOT restate the
criteria table, the rejection list or the threshold table.*

Fields: `decision`, `antithesis`, `binding_constraints` (with `pole_a` and `pole_b`),
`discriminating_evidence`, `expected_sacrifice`, `revision_trigger`; record identifier `tension_id`
(`T-NNN`).

Every record is carried by a level-3 sub-section whose heading begins with `T-NNN`
(e.g. `### T-001 — <one-line title>`), and its six fields are written in the owner's shape.

If and only if this plan contains no load-bearing decision, write the literal `N/A` plus one line
per trigger explaining why that trigger does not hold (the trigger list is owned by the owner's
threshold section); the section MUST NOT be deleted or left empty.

## Project Structure

### Documentation (this spec)

```text
.specify/specs/[REQUIREMENTS_KEY]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command) — see note below
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
├── feature-ref.md       # Phase 1 output (/speckit.plan command)
├── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
└── verification.md     # Implementation output (/speckit.implement command)
```

<!--
  research.md conditional guidance:
  Produce `research.md` as a standalone file when Phase 0 research exceeds ~50 lines
  or involves external source evaluation (API docs, vendor comparisons, benchmark data).
  When Phase 0 findings are brief (< 50 lines) and fully resolvable from internal
  investigation (project docs, constitution, existing code), inline them into plan.md
  under the `## Phase 0: Research Review` heading and note in this tree:
  "No standalone research.md — findings inlined below."
-->

### Source Code (repository root)
<!--
  ACTION REQUIRED:
  Document ONLY the directories actually changed or created by THIS spec, with a
  one-line purpose per directory. Do NOT invent a generic layout, and do NOT paste
  a "Single project / Web / Mobile" stub if it does not reflect this project.

  Examples of valid shapes (see `.specify/templates/examples/structure-*.md` if
  shipped, otherwise infer from the repo):
    - Single application:           src/, tests/
    - Web app:                      backend/, frontend/
    - Mobile + API:                 api/, ios/ or android/
    - Library / SDK:                src/<package>/, examples/, tests/
    - Monorepo:                     packages/<name>/, apps/<name>/
    - Container-image factory:      images/, script/snippets/, script/build/
    - Code generator / framework:   templates/, scripts/, src/<package>/

  If your project does not match any of these, document what is true. The goal is
  evidence-faithful structure, not adherence to a fixed taxonomy.

  MIRROR OBLIGATIONS: if any changed file has mirrors or generated runtime copies
  (dual-written template dirs, per-tool command copies, script mirrors), list EVERY
  copy explicitly in this tree — missed mirrors are the highest-frequency rework
  source during implementation.
-->

```text
[REPLACE THIS BLOCK with the real directories changed by this spec, one line per dir,
 each followed by `# <one-line purpose>`. Keep it terse — do not enumerate every file.]
```

**Structure Decision**: [Name the shape this spec actually lands in (e.g. "extends the
existing container-image factory by adding two new snippets under
`script/snippets/docker/config/users/` and weaving them into 19 daemon images") and
reference the real directories captured above. Explicitly note any new top-level dir.]

### Expected Artifact Set

*Finalized at the plan checkpoint, before the plan is complete: enumerate every artifact this spec creates or modifies. This declaration MUST NOT be deferred to review or to implementation.*

**Declaration form**: [standard | reduced]

| Member (repo-relative path) | Category | Action | Note |
|-----------------------------|----------|--------|------|
| [<whole-file repo-relative path>] | [standard-spec-stage | feature-delivery | pinned-test | lifecycle-target] | [create | modify] | [<one line>] |

- One row per member, whole-file paths only. The category set is closed: `standard-spec-stage`, `feature-delivery`, `pinned-test`, `lifecycle-target`; the action is `create` or `modify`.
- The set covers this spec's standard spec-stage members, its feature deliveries (sources, tests, fixtures, mirrors, documents), every pinned test file the fact-impact sweep classified `affected` (a `coincidental` hit is never a member), and the repository's standard lifecycle target.
- Deliberately omitting a standard member switches the declaration to `reduced`: give one reason per omitted member, and tasks then generates no row for it.
- **Lifecycle target**: [present — name the surface every feature must create or update, with its registration rule | none — the literal reading when the repository declares no such surface]. Silence never stands in for `none`.
- The declaration is an input to the review-side derivation rule owned by `shared/workflow/acceptance-hardening.md` § Review Composition; that owner keeps the derivation, and this section MUST NOT restate its enumeration or introduce a second derivation.

**Omitted standard members** (reduced form only; one reason each):

- [<omitted member path>]: [<reason it is deliberately not produced>]

### Mirror Obligations *(mandatory when any changed file has mirrors or generated copies)*

<!--
  ACTION REQUIRED: for every source file this spec touches that has mirrors or
  generated runtime copies (dual-written template dirs, skills/ ↔ .specify/skills/,
  shared/ ↔ .specify/shared/, per-tool command copies, script mirrors), list EVERY
  affected copy as a first-class design output. /speckit.tasks turns each row into a
  paired dual-write + diff-verify task; /speckit.implement checks every row off.
  Delete this section only when the spec touches NO mirrored surface.

  The live mirror pairs are defined in scripts/python/sync-mirrors.py MIRROR_PAIRS —
  consult it, not memory. NOTE: `.specify/templates/commands/` is RETIRED (the
  templates pair excludes commands/); command templates fan out ONLY to the
  regen-command-copies.py per-tool copies listed below.

  BASELINE DRIFT: a Verify cell is an expected result, and expected results are
  measured, never pre-written. Run the mirror check once BEFORE the edit, record the
  drift it already reports, and state the criterion as "no NEW drift on the mirror
  pairs this spec touches". An absolute pass criterion (a bare exit code or "all
  green") is unpassable whenever unrelated drift predates this spec — writing it down
  anyway ships a criterion nobody measured and forces a correction pass at
  implementation time.
-->

| Source file (edited) | Mirror / generated copies (must land identically) | Verify |
|----------------------|---------------------------------------------------|--------|
| [e.g. `templates/commands/x.md`] | [e.g. `.claude/commands/speckit.x.md`; `.github/prompts/speckit.x.prompt.md`; `.qoder/commands/speckit.x.md`; `.opencode/command/speckit.x.md` — per-tool copies via regen-command-copies.py; NO `.specify/templates/commands/` mirror (retired)] | [e.g. `diff -q` on the pairs touched here, judged against the baseline measured before the edit — "no NEW drift"; regenerated copies contain the edit. Never a pre-written exit code] |

## Fact Impact Sweep

*Mandatory before the plan is finalized. The plan author executes one search per changed fact against the test tree and records the result here; this section MUST NOT be deferred to review or to implementation. A feature that changes no pinnable fact still lists its candidate fact classes with explicit zero-hit readings.*

**Record shape**: this section carries one instance of the fact-impact-sweep record; the feature spec's `contracts/` record-shape contract and `data-model.md` E-1…E-4 refine the per-fact and per-hit field sets. Do not define a second shape.

**Scope**: [<the test-tree path or subtree this sweep searched>] — each fact records the exact filter its command applies; a scope MUST NOT be recorded wider than the command's coverage.
**Reading**: [hits | no hits]

- One entry per changed fact class. At minimum the three mandatory classes — **token** (literal strings), **count** (numbers), **wording** (phrases); add same-kind classes when the feature changes more.
- Each entry records its exact search pattern and the test-tree scope, the exact command actually executed, and the complete hit list. An unexecuted, unrecorded or non-reproducible search is not a sweep.
- Every hit is enumerated and classified exactly once: `affected` (its assertion must be re-pinned) or `coincidental` (a named reason says why no assertion changes). No hit may be dropped.
- An `affected` entry carries the repo-relative test path (a node id when the runner can select it), the current pinned text and the expected re-pin line.
- A fact searched to zero hits keeps its entry with the pattern and the executed command and writes the explicit zero-hit reading; an empty section is never read as "no impact".
- A fact pinned by a test in both a source and a mirrored copy is listed once per location, and each affected entry's re-pin covers its own side.
- The recorded commands MUST be re-runnable against the recorded scope and yield the same hit set; record command and scope repo-root-relative.
- This obligation adds no search engine, no validator, no gate and no store — the commands and their results live in the plan itself.

### [<fact id — fact class: one-line fact>]

- **pattern**: `[<exact search pattern, quoted so it can be re-run>]`
- **scope**: `[<repo-relative test path or subtree>]`（[<the executed filter, e.g. --include=*.py>]）
- **command**: `[<the exact command executed, repo-root-relative>]`
- **hits**:
  - affected `[<repo-relative test path, plus node id when the runner can select it>]` — current: `[<current pinned text>]` — expected re-pin: `[<post-change pinned text>]`
  - coincidental `[<repo-relative path>]` — reason: [<why no assertion changes>]

## Execution Premises

Owner of this table's shape, its `Status` and `Decision` value domains and its invalid-row rule: `shared/workflow/acceptance-hardening.md` § Execution Premises — this skeleton carries the column set and nothing else, so a value domain written here would be a second definition.

| ID | Premise | Evidence | Status | Decision |
|----|---------|----------|--------|----------|
| [<premise id>] | [<one load-bearing assumption this plan rests on>] | [<path, command or measurement that bears on it>] | [<value from the owner's domain>] | [<value from the owner's domain, where the owner requires it>] |

## Inherited Blockers

Owner of this table's shape, its `Disposition` domain, the `Source row` / `Carrier` / `Carrier slice` grammar and the carrier's eligibility rule: `shared/workflow/acceptance-hardening.md` § Inherited Blockers — this skeleton carries the column set and nothing else. The dependency set these rows are extracted from MUST be declared in this section, either as the literal `**Dependency artifacts (declared, never implied)**` block or as the exact sentence `Dependency set: none`.

| # | Source row | Disposition | Carrier | Carrier slice | Evidence / note |
|---|-----------|-------------|---------|---------------|-----------------|
| [<ordinal>] | [<the extracted dependency record's locator>] | [<value from the owner's domain>] | [<carrier, where the owner requires one>] | [<the slice that carries it>] | [<path plus one line, or the reason the disposition holds>] |

## Document Structure

<!--
  ACTION REQUIRED (expression-class lines only): replace every [<placeholder>] below, or delete
  this whole section. Delete it also when this line declares no class.

  OWNERSHIP: this template is the **producer** of the skeleton, so the literals are written here
  verbatim — the chapter heading `## Document Structure` and its four subsections `### Chapter Tree`,
  `### Reader Baseline`, `### Evidence List`, `### Fact Owners`. Read them from this file, not from
  another project's spec artifacts: `[[STR-NNN]]` ids are a per-spec namespace, so a downstream
  project that went looking for `STR-002`…`STR-006` in its own § Shared Strings would find
  unrelated literals or nothing at all.
  The semantics, and the code-first owner of the grammar, are
  `scripts/python/doc-consistency-check.py` (`STRUCTURE_HEADING`, `STRUCTURE_SUBSECTIONS`,
  `CHAPTER_TREE_COLUMNS`, `EVIDENCE_LIST_COLUMNS`, `FACT_OWNERS_COLUMNS`,
  `READER_BASELINE_MARKERS`); a checker consumes those constants, never a copied heading.
  A feature spec that keeps its own Shared Strings table MAY cite this section by its STR ids —
  that is a per-spec convenience and never the owner.

  CLASS CONDITION: 表达类 MUST 产出该章节、执行类 MUST NOT 被要求产出 — this section is a required
  plan output for an expression-class line, and it MUST NOT become a new mandatory section for an
  execution-class line (that would contradict the zero-change guarantee for execution-class lines).

  JUDGEMENT: `doc-consistency-check.py --action structure --spec-dir <spec dir>` reads this section;
  a missing chapter is `document-structure-missing` and a missing subsection is `subsection-missing`.
  Add `--path <delivered document>` to compare the delivered document's top-level chapters against
  the Chapter Tree; without it the run says `two-way: not-run` and MUST NOT be read as two-way pass.
-->

### Chapter Tree

*The single structural source for the delivered document: every chapter planned here MUST appear in
the delivered document, and a delivered top-level chapter absent from this table is
`chapter-unexpected`. `父节` takes the top-level marker `—` or the name of another row of this table.*

| 节名 | 父节 | 目的 | 边界 |
|------|------|------|------|
| [<chapter name>] | — | [<the decision the reader must be able to make after this chapter>] | [<what this chapter does not cover>] |
| [<chapter name>] | [<another row's chapter name>] | [<...>] | [<...>] |

### Reader Baseline

**Readers**: [<the baseline reader — reuse `shared/guidelines/user-facing-comprehension.md` § 基准读者与覆盖协议; do NOT invent a second definition>]
**Reading scenario**: [<the reading situation this document is written for>]

### Evidence List

*One row per factual assertion the delivered document will carry. Grade, as-of and source are a
triple: `shared/workflow/expression-gates.md` § 证据分级与 as-of owns the vocabulary and the
marriage rule, so this table only repeats the four columns.*

| 断言 | 证据等级 | as-of | source |
|------|----------|-------|--------|
| [<assertion>] | [<grade>] | [<YYYY-MM-DD>] | [<path, command or URL the grade rests on>] |

### Fact Owners

*Each fact has exactly one owner. Two rows owning the same fact is `owner-duplicate`; an owner path
that does not exist in the repository is `owner-path-missing`; an empty anchor is
`owner-anchor-missing`.*

| 事实 | owner 路径 | 章节锚 |
|------|------------|--------|
| [<fact>] | [<repository-relative owner path>] | [<§ section anchor in that owner>] |

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**
> If no violations, explicitly write "N/A" and remove the table.

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

## Phase 1: Design Artifacts Summary

<!--
  ACTION REQUIRED (backfill ONLY — delete this comment when filling):
  Fill this section AFTER the Phase 1 artifacts (data-model.md, contracts/,
  quickstart.md, feature-ref.md) have landed on disk — never pre-write counts
  here. Record the actual artifact inventory: entity count, contract count and
  names, quickstart scenario count, and any drift from the Phase 0 expectation.
  Summarize after, not before: pre-written counts routinely drift from the
  actual output and force a correction pass.
  Every derived command printed here MUST have been actually run with its real
  output pasted, and every count taken from that output — never from memory;
  where a count comes from a pattern match, state whether that pattern can also
  match non-target lines. (The run-and-paste duty for EVERY emitted command
  example, declared expected results included, is owned by the execution-verify
  rule in `/speckit.plan`'s Post-Generation Quality Gate
  (`templates/commands/plan.md`) — this note is only its count-taking
  specialization.)
-->

| Artifact | Path | Count / Scope |
|----------|------|---------------|
| [e.g. Data model] | [`data-model.md`] | [N entities] |
| [e.g. Contracts] | [`contracts/`] | [N files: names] |
| [e.g. Quickstart] | [`quickstart.md`] | [N scenarios] |

## Success Criteria Acceptance Coverage

<!--
  ACTION REQUIRED (mandatory before plan finalization):
  Map every `SC-NNN` defined in `requirements.md` to at least one acceptance scenario and a
  verification path or evidence cell. The mapping derives from the requirements SC definitions
  and MUST NOT redefine SCs here. The `Acceptance scenario` cell MUST point to a valid acceptance
  scenario — either a requirements scenario locator `US<n> 场景 <m>` whose `US<n>` names an
  existing `### User Story <n>` heading in requirements.md, or a plan-level Given/When/Then
  scenario carrying Given, When and Then in order. An empty cell, an unresolvable locator or an
  empty verification path/evidence cell fails the plan-stage coverage gate.
  Fill this section before plan finalization, then run
  `python3 skills/external/sdd-loop-driver/scripts/pre-analyze-check.py --stage plan --spec-dir <spec dir> --repo .`
  and report its gate reading in the plan completion summary. Semantics owner:
  `shared/workflow/acceptance-hardening.md` § Success Criteria Acceptance Coverage.
-->

| SC | Acceptance scenario | Verification path / evidence |
|----|---------------------|-----------------------------|
| [<SC-NNN>] | [<requirements scenario locator US<n> 场景 <m> or plan-level Given/When/Then scenario>] | [<verification path or evidence pointer>] |
