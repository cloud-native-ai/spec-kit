# Data Model — Pinning Methodology（钉住方法论）

**Feature**: 120-pinning-methodology → Feature 120 Pinning Methodology（钉住方法论）
**Stage**: plan (Phase 1) · **Date**: 2026-12-02
**Owner constraint**: the closed sets and their semantics are defined once in `shared/definitions/pinning-definitions.md`（[[STR-001]]）at implementation time; this model describes the entities and invariants the plan's guards assert. Where this file and the owner page disagree, the owner page wins and this file is stale. Mechanism owners named below are reached by path; the layer table's one-line disclosure moments are pointer-level summaries, not restatements of their rules.

## E-1 Placement — one placement of one rule at one layer in one form

A single cross-layer placement act: "rule R is carried at layer L in form F at locator P". It is the atom the methodology describes; the emphasis forms are compositions of placements, not different atoms. A Placement whose `emphasis_role` is `owner-statement` IS the rule's definition site（E-2）and is not a pin; every other Placement is a **Pin（钉住）**.

| Field | Name | Content | Source |
|-------|------|---------|--------|
| rule owner | `rule_owner` | Path (+ `§` anchor) of the definitions/guidelines/patterns page that owns the normative statement | FR-002, FR-004 |
| layer token | `layer_token` | One member of the closed layer-token set (E-3); `-` for an `executable-pin` whose carrier is an existing gate/test mechanism（executable pins carry no disclosure layer — FR-019 confines them to existing gate/test mechanisms; `distribution.contract.md` C-35） | FR-003, FR-005 |
| pin form | `pin_form` | One member of the closed pin-form set (E-4) | FR-004, FR-005 |
| carrier locator | `carrier_locator` | Repository-relative path (+ `§` anchor where the carrier is a section) where the placement physically lands | FR-021 |
| emphasis role | `emphasis_role` | `owner-statement` \| `ambient-summary` \| `decision-point-restatement` \| `none`（E-5）；`owner-statement` ⇒ this Placement is the definition site, not a pin | FR-006 |

**Validity legs** — a placement is valid iff all hold:
1. `rule_owner` resolves and that page's statement predates the placement（a pin MUST NOT be the first definition）;
2. `layer_token` ∈ E-3, or the placement is an `executable-pin` with `layer_token = -`（carried by an existing gate/test mechanism）; `pin_form` ∈ E-4;
3. `carrier_locator` resolves at landing time（FR-021）;
4. the form's admission criterion (E-4) holds — in particular a `pointer` carries no normativity and a content-form restatement is never admissible;
5. when `emphasis_role = decision-point-restatement`, the placement's text is the rule's concrete contract sentence and the same rule's `owner-statement` placement is recorded (E-5).

## E-2 PinnedRule / OwnerStatement — the single source of truth

The normative statement (rule / contract line) owned by an existing owner page and physically carried by the rule's `owner-statement` Placement（E-1）. Every other placement of that rule is a pin; the owner statement itself is **not** a pin and outranks every pin.

| Field | Name | Content | Source |
|-------|------|---------|--------|
| owner path | `owner_path` | The defining page | FR-002, FR-001 |
| statement | `statement` | The normative sentence(s), defined once on that page | FR-005 |
| availability | `declared` | The rule exists before any pin; "pin without owner" is prohibited（AP-04） | FR-002, FR-007 |

## E-3 PinLayerToken — closed set of 7 pin-layer tokens（钉住层令牌）in 4 families

The name is qualified on purpose; the token-set qualification and the fifth disambiguation（prompt-adherence layer tokens vs pin-layer tokens）are defined once in `owner-page.contract.md` C-09 and asserted boundary-side by `boundaries.contract.md` C-28 — this entity does not restate them.

| Family | Tokens | Mechanism owner (pointer only) | Disclosure moment |
|---|---|---|---|
| skill disclosure ladder | `skill-l0` | `skills/external/improve-skills/references/skill-slimming-principles.md`（L0–L3 ladder）；budget / shape gate `skills/external/improve-skills/scripts/skill-shape.py` | L0 description always visible; L1 on skill trigger; L2 on demand; L3 executed, near-zero tokens |
| skill disclosure ladder | `skill-l1` | same | same |
| skill disclosure ladder | `skill-l2` | same | same |
| skill disclosure ladder | `skill-l3` | same | same |
| project instructions ambient | `instructions-ambient` | `shared/workflow/symlink-model.md` + `skills/internal/manage-instructions/` | resident in every session's instruction file |
| concept owner page | `owner-page` | `shared/definitions/` + `shared/guidelines/` + `shared/patterns/`（the concept-owner family — the definitions / guidelines / patterns documents themselves, whose trees resolve as paths） | when the reader opens the owner |
| command template body | `command-template` | `templates/commands/` + `scripts/python/regen-command-copies.py` | when the command runs |

**Closed-set rule**: membership changes are one owner-page revision plus a same-batch guard update（FR-020）; there is no second "rule → layer" map.

## E-4 PinForm — closed set of 4 admissible forms + priority order

| Rank | Form token | Admission criterion | Priority semantics |
|------|-----------|---------------------|--------------------|
| — | `pointer` | path (+ `§` anchor) resolves; carries no rule text beyond what identifies the target; a bare pointer alone never satisfies a disclosure need | carries no normativity; never wins a conflict |
| 1 | `contract-line` | FR-004's「摘要指针 / 契约行」as one form: one concrete normative sentence（or its summary prompt）+ owner path; the acting reader still must open the owner; no table / threshold / enumeration copied | highest pin rank; wins a pin-vs-pin conflict |
| 2 | `executable-pin` | a deterministic, offline check implementing the owner's criterion; the criterion is pinned by a test literal (legitimate duplicate #2); owner wins on disagreement | middle pin rank |
| 3 | `regenerated-copy` | machine-regenerated mirror / per-tool copy; never hand-edited; regeneration command + drift check exist | lowest pin rank |

**Not admissible**: content-form restatement（the owner's table, threshold or enumeration copied verbatim into another surface）. The owner statement outranks every form; a disagreement converts the losing layer into a pointer（FR-005）.

## E-5 EmphasisInstance — problem-time restatement, never a content copy

A composition of placements over one rule: the rule's single `owner-statement` Placement（E-2 — the definition site, not itself a pin）plus at least one `decision-point-restatement` Placement（a pin）at the point where the acting agent makes the decision the rule governs.

| Field | Name | Content | Source |
|-------|------|---------|--------|
| target rule | `rule_owner` | The owning page | FR-006 |
| decision point | `decision_point` | Repo-relative locator of the consumption moment（skill workflow step / command step / gate） | FR-006, FR-012 |
| restated sentence | `contract_sentence` | The rule's concrete contract statement, re-stated — not a generalized reminder | FR-006 |
| owner pointer | `owner_pointer` | Path back to the owner statement | FR-006 |

**Legality**: repetition is legal only while a single owner statement exists and every repetition is pointer or contract-line form（FR-006）. Multiple verbatim copies of the same block are `AP-01` / `AP-02`.

## E-6 AntiPatternEntry — closed list of 5

| ID | Anti-pattern | Symptom | Failure cause | Repair form (references the pattern set, never inlines guidance) |
|----|--------------|---------|---------------|------------------------------------------------------------------|
| AP-01 | Pin-as-copy（钉住即复制） | the owner's table/threshold/enumeration appears verbatim on another surface | restating content creates a second definition and can lower adherence | `shared/patterns/pinning-pattern.md` Pattern B / E |
| AP-02 | Emphasis-as-bloat（强调即膨胀） | repeated blocks push the L1 body past budget | repetition adds tokens without decision-point proximity | Pattern B / D |
| AP-03 | Generic reminder（泛化提醒） | a pointer-only reminder with no concrete sentence at the decision point | generalized reminders are measured as no-ops | Pattern C |
| AP-04 | Pin without owner（无 owner 的钉） | a pin is the rule's first/only definition | later readers cannot tell which copy is current | designate the owner first（one-source-of-truth first act）; then place via `shared/patterns/pinning-pattern.md` Pattern B（pointer-form placement over the owner statement） |
| AP-05 | Pinning a position-immune or fully mechanical rule in prose（「散文钉」 = prose as the sole pin — no concrete contract line, no owner pointer; definition once in FR-007(5)；contract-line / pointer are admissible FR-004 forms and are not prose pins） | trivial format/word/enum rules pinned as prose | position-immune by rule class（the measured classes live in `skills/external/improve-skills/references/constraint-placement.md`, reached by path only）; prose adds budget without behavior change | switch to an L3 executable pin（Program-First）, leaving at most a contract line + pointer in prose（Pattern A / D — the repaired state is not a prose pin） |

**Closed-set rule**: additions/deletions are one owner-page revision + same-batch guard update（FR-020）; each entry always carries the three-part form（symptom / cause / repair）.

## E-7 Pattern — reusable placement formulas A–E

Each pattern section in `shared/patterns/pinning-pattern.md` carries: `applicability`, `non_applicability`, `example`（a real in-repo carrier with resolvable path + `§` anchor）, `owner_pointer`.

| Pattern | Name | Real example (verified 2026-12-02) |
|---|---|---|
| A | L1 contract line + L2 anchor + L3 script | `skills/external/improve-skills/SKILL.md` `## Hard Constraints` + `skills/external/improve-skills/references/skill-slimming-principles.md` + `skills/external/improve-skills/scripts/skill-shape.py` |
| B | Cross-layer pointer-form repetition（emphasis, single source） | `shared/guidelines/one-source-of-truth.md` → `templates/instructions-template.md` `## One Source Of Truth` → `tests/contract/test_one_source_of_truth.py` |
| C | Problem-time pointer（decision-point restatement + owner pointer） | `shared/definitions/re-anchoring-definitions.md` → `templates/instructions-template.md` `## Re-Anchoring (不忘初心 · 温故而知新)` → `tests/contract/test_reanchoring_contract.py` |
| D | Contract-inline vs descendable-content decision | `skills/external/improve-skills/references/pushdown-optimization.md` `## The ladder — one question per content chunk` / `## Pass 1 — L1 → L2 (the push)` |
| E | Anti-patterns and repairs | `skills/external/improve-skills/references/constraint-placement.md` `## Fix ladder (apply in order, minimally)` + this feature's own four-surface dogfooding（SC-008） |

## E-8 ObservabilityReading — external composition, not a new score

"Did the pin take effect?" is composed from two existing sources and carries no new field set:

| Part | Source (pointer only) | Absence semantics |
|---|---|---|
| adherence reading | `shared/definitions/prompt-adherence-definitions.md`（per-run / longitudinal readings owned by Feature 109） | absent readings are derived per the 109 owner's reading-status rules（path pointer only — `§ Observation state derivation(观察状态推导)`）, never success |
| deterministic gates | `skills/external/improve-skills/scripts/skill-shape.py`, `skills/external/improve-skills/scripts/redline-check.py`, existing contract tests, `scripts/python/surface-interface-check.py` | a missing gate reading is not green |

No member of FR-019's closed member set is added（the enumeration is owned by FR-019 and is not restated here）; 109's red lines hold unchanged（FR-008, FR-019）.

## Relationships

```text
Placement (E-1) n ──── 1 PinnedRule (E-2)        [one placement carries one rule's statement]
Placement (E-1) n ──── 0..1 LayerToken (E-3)   [an executable-pin carries the `-` sentinel, no layer token]
Placement (E-1) n ──── 1 PinForm (E-4)
Placement(emphasis_role = owner-statement) = the rule's definition site (E-2), never a pin
Placement(emphasis_role ∈ {ambient-summary, decision-point-restatement, none}) = a Pin
Placement(owner-statement) + Pin(decision-point-restatement, same rule) = EmphasisInstance (E-5)
AntiPatternEntry (E-6) n ──── 1 Pattern (repair form)
Pattern (E-7) 1 ──── 1 real example (a set of existing placements)
ObservabilityReading (E-8) n ──── 1 PinnedRule (observation, never a definition)
```

## Invariants

- **I-01** The owner page declares every fact face it owns in its opening（object/definition, layer model, pin forms, disclosure/priority, emphasis, anti-patterns, pattern-set membership, observability, boundaries, disambiguation, counting unit）— FR-001, FR-020.
- **I-02** A pin requires a pre-existing owner statement; a pin MUST NOT be a rule's first definition（AP-04）— FR-002, FR-007.
- **I-03** The layer-token set is closed at 7 tokens / 4 families; growth is one owner revision + same-batch guard update — FR-003, FR-020.
- **I-04** The pin-form set is closed at 4 admissible forms; content-form restatement is never admissible — FR-004, FR-020.
- **I-05** The owner statement outranks every pin; a pin-vs-pin conflict follows the form rank; a loser converts to a pointer — FR-005.
- **I-06** A pointer carries no normativity; a contract-line leaves the acting reader needing the owner — FR-004, FR-005.
- **I-07** Emphasis is problem-time restatement of the concrete contract sentence; content duplication is an anti-pattern — FR-006.
- **I-08** An executable pin implements the owner's criterion and is pinned by a test literal（legitimate duplicate #2）— FR-004, FR-018.
- **I-09** The anti-pattern list is closed at AP-01…AP-05, each with symptom / cause / repair — FR-007, FR-020.
- **I-10** Observability composes 109 readings + existing gates; absence follows the 109 owner's reading-status derivation（pointer only, never restated）; no new member of FR-019's closed member set — FR-008, FR-019.
- **I-11** No second functional definition: the counting unit is the owner-declared anchored forms; prose mentions and pointers do not count — FR-018, A-10.
- **I-12** Every new pointer is repository-relative (+ `§` anchor) and resolves at landing; dead pointer = red — FR-021.
- **I-13** Framework source and `.specify/` mirrors are byte-identical; the framework map registers the three new documents; the no-mirror surfaces（`tests/` / `test-evidence/` / `notes/`）are registered as no-mirror / non-distributed duties（SC-004(d)；`distribution.contract.md` C-33）; fresh init carries them and the ambient section — FR-017.
- **I-14** Zero new machinery over FR-019's closed nine-member set（the member enumeration lives only in FR-019; this line MUST NOT re-enumerate）; container audit allowed delta = empty over the frozen lists of `guards.contract.md` C-41 — FR-018, FR-019.
- **I-15** Feature 109 receives exactly one added pointer line; the rest of its owner page is byte-identical to the implementation-entry baseline — FR-009.
- **I-16** The glossary carries one `Pinning (钉住)` entry pointing at the owner; the five disambiguations keep distinct meanings — FR-011.

## Validation rules (requirement trace)

| Rule | Assertion | Guard (planned) | FR |
|------|-----------|-----------------|----|
| V-01 | owner page exists; opening declares all eleven faces | `test_pinning_owner_page.py` face presence + mutation legs | FR-001 |
| V-02 | pin-before-owner prohibited（rule text or guard assertion） | owner-page face + test clause | FR-002, FR-007 |
| V-03 | layer tokens closed at 7/4; each family points at its mechanism owner; paths resolve | closed-set guard | FR-003, FR-020 |
| V-04 | pin forms closed at 4; admission criteria present; content-copy not admitted | closed-set guard | FR-004 |
| V-05 | precedence text present（owner > pins; form rank; loser → pointer） | owner-page face assertion | FR-005 |
| V-06 | emphasis definition + evidence pointer resolve; no duplication wording | face assertion + pointer resolver | FR-006 |
| V-07 | anti-pattern list closed at AP-01…AP-05 with three parts; 「散文钉」 carried via the FR-007(5) definition reference（pointer form）with no second definition; AP-05 repair = L3 executable pin, at most a contract line + pointer（Pattern A / D） | closed-set guard | FR-007 |
| V-08 | observability references 109 + the four gate paths; no new member of FR-019's closed member set（pointer; not re-enumerated） | face assertion + container audit | FR-008, FR-019 |
| V-09 | 109 containment（baseline + exactly one line） | `test_pinning_distribution.py` + inverse sample | FR-009 |
| V-10 | boundaries to XXII / XIV resolve; no restated tiers or duplicate forms | face assertion + pointer resolver | FR-010 |
| V-11 | bilingual form + five disambiguations; glossary single entry | face assertion + glossary check | FR-011 |
| V-12 | guidance branches present, each terminating in an action; branch (a) carries the FR-007(5) definition reference and leaves at most a contract line + pointer in prose; no literal restatement | guidance guard | FR-012 |
| V-13 | five patterns present with applicability + non-applicability + example + owner pointer; examples resolve; the owner page declares the five-name membership with a resolving pattern-file pointer | pattern guard + inverse sample（C-20 两半） | FR-013, FR-020 |
| V-14 | ambient section exactly once on both sides; no closed-set restatement | distribution guard | FR-014 |
| V-15 | four wiring pointers present and resolving; `SKILL.md` shape gate exit 0 | distribution guard | FR-015, FR-016 |
| V-16 | framework map rows; mirrors byte-identical; no-mirror surfaces registered（C-33 / SC-004(d)）; fresh init carries docs + section | distribution + fresh-init guards | FR-017 |
| V-17 | counting-unit scan under C-08's table mode（declared header rows + key cells of the three closed-set tables only; the bilingual concept line is a naming declaration and is not counted）= 0 re-anchored duplicates; inverse sample red | owner-page guard | FR-018（A-10） |
| V-18 | container audit over the C-41 frozen lists covering FR-019's member set, allowed delta empty; inverse sample red | distribution guard | FR-018 |
| V-19 | all new pointers resolve; dead-pointer inverse sample red | distribution guard | FR-021 |
| V-20 | no new member of FR-019's closed member set | container audit | FR-019 |