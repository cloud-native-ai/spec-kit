# Pre-Action Structure Review — Owner Definitions（行动前结构审视）

**Single meaning owner**: this document is the one owner of the pre-action structure review concept. No other document defines these meanings. Every machine-read token, domain, order, margin, ceiling and field set is owned by `.specify/shared/declarations/facts/pre-action-structure-review.yaml` and referenced here by pointer only; this page never copies their members.

## Ownership

This document owns, once and only here:

- **the gate and its one-shot rule** — the structure face of the existing one-shot pre-action assessment: same trigger, same run identity, same reading record, re-entry and rebaseline rules;
- **the classification** — the four structure classes, each with its judgeable criterion and required evidence line, and the total priority semantics carried by the declared class token order;
- **the execution graph** — the eight declared unit fields (membership and declaration order owned by the facts entry), declared order as merge order, join rules and the three graph well-formedness invariants;
- **the degree bound** — the granularity floor, the judgeable coordination-cost test and the unit-count ceiling;
- **the non-decomposable mapping** — the total shape precedence, the mapped serial-code row semantics and `deciding_shape` writing;
- **the recording obligations** — the structure block inside the existing concurrency reading record, the four observables, supersession and the one-record rule;
- **the degradation rules** — explicit degradation with a declared reason, never a guessed class or split;
- **the boundaries** with the integration owners named by path in "Boundaries" below.

No other document defines these meanings. The machine-read value domains live only in `.specify/shared/declarations/facts/pre-action-structure-review.yaml`.

## Concept and purpose

The pre-action structure review（行动前结构审视）is the structure face of the framework's existing one-shot pre-action assessment. Before the first real action or dispatch of any request — from a human user or from an automated surface — it assigns one structure class to the request, constrains that class to a matching shape, admits or refuses candidate units under the degree bound, and records the outcome as one structure block inside the same concurrency reading record.

Its purpose is to make the size-and-shape decision of a request explicit and judgeable: whether the request proceeds as one serial unit, decomposes into an explicit superagent↔subagent execution graph, or proceeds serially through a declared non-decomposable shape — with one closed class set, one declared degree bound, one mapping onto the existing serial-reason vocabulary, and one read-only deterministic judgement over the recorded block. It introduces no second assessment, trigger, record, store, index, cache, log, metric or gate.

## The gate and its one-shot rule

The gate is the existing pre-action assessment owned by `.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation (`Pre-action assessment` paragraph): same trigger, same run identity, same reading record. The structure review does not start a second gate; it is the structure face of that one assessment and runs before the first state-changing action or dispatch of every request, with no exemption for any request class and with the same treatment for automated surfaces as for human requests. Evidence reads made to classify the request are inside the gate and are not real actions.

Inside the one assessment:

1. the existing carrier capability probe is read first as in-gate evidence (pointer: `concurrency-check.py capability`); it supplies the no legal carrier signal and is not a real action;
2. the structure face assigns exactly one structure class and its evidence line (see "Classification");
3. candidate units are admitted or refused under the degree bound (see "Degree bound"), producing the explicit unit graph when a split is admitted;
4. the existing concurrency conditions then judge that admitted unit set (pointer: `.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation and the five concurrency facts named in "Boundaries").

One request yields one shape and one reading record. Internal skill delegation reuses the caller's assessment through the existing delegation-reuse carrier and writes no second record.

**One-shot rule**: the assessment runs once per request. An unchanged re-entry produces no second assessment and no second record. A material change of the request scope or of the admitted units rebaselines inside the same record through the `supersession` reference owned by the facts entry (see "Recording obligations"); a second record file is never written. A degraded assessment is recorded explicitly (see "Degradation") and is never omitted.

## Classification

The structure class tokens and their total priority order are declared by `structure_classes` in the facts entry; this page does not repeat the list. Three position roles in that declared order are fixed: position 0 is the non-decomposable class, position 2 is the multi-unit class, and the remaining positions are single-unit classes. A non-decomposable signal overrides every split; the trivial size tier is tested before the two-or-more test, with an intentional anti-fragmentation bias; the remaining requests fall back to the conservative single-unit class.

Every assessment records exactly one class and one `class_evidence` line. A non-degraded reading without a non-blank evidence line is a reading defect.

### must-not-decompose

**Criterion**: the request carries a non-decomposable signal — one of the shapes whose keys are declared in priority order by `shape_serial_codes` in the facts entry. The first shape whose condition holds decides the mapped serial-code row (see "Non-decomposable mapping"); no split may be admitted.

**Required evidence**: a non-blank `class_evidence` line that names the deciding shape recorded in `deciding_shape`, the mapped existing serial code recorded in the reading's `effective_reason` (member comparison against that shape's declared code row), and exactly one admitted unit.

### trivial

**Criterion**: the request is not non-decomposable and its size hits the trivial tier of the scale tier source pointed at by `.specify/shared/guidelines/task-complexity-rubric.md`. Every candidate split is refused before the two-or-more test, with the declared anti-fragmentation refusal reason and the rubric's trivial-tier criterion line as its evidence.

**Required evidence**: a non-blank `class_evidence` line naming the trivial tier criterion; one declared refusal reason plus its deciding evidence for every refused candidate; and exactly one admitted unit recorded with the existing factual serial code for a unit set of size zero or one (owner: `.specify/shared/declarations/facts/serial-reason.yaml`).

### decomposable

**Criterion**: the request is not non-decomposable, not of the trivial size tier, and its proposal passes the degree bound with two or more admitted units — each independently verifiable and justified by the coordination-cost test or by a declared separation obligation with its evidence form.

**Required evidence**: a non-blank `class_evidence` line; the admitted unit graph carrying every declared unit field; the recorded graph digest; one degree rationale row per admitted unit; one declared refusal reason plus deciding evidence for every refused candidate; and two or more admitted units with no serial code.

### standard

**Criterion**: the conservative fallback for every request that is not non-decomposable, not trivial, and not admitted with two or more units. A request whose classification cannot be determined falls back here with the determining reason recorded; it never falls back to a defaulted split.

**Required evidence**: a non-blank `class_evidence` line recording why the request remains a single unit (including the recorded reason for an unjudgeable classification), and exactly one admitted unit recorded with the existing factual serial code for a unit set of size zero or one (owner: `.specify/shared/declarations/facts/serial-reason.yaml`).

## Execution graph

When a split is admitted, the assessment produces an explicit superagent↔subagent execution graph.

- **Declared unit fields**: every unit carries the eight declared unit fields; membership and declaration order are owned by `digest.unit_fields` in the facts entry and are not repeated here. A unit missing a declared field is not admitted; a unit carrying any other field is rejected.
- **Declared order is merge order**: the order of the block `units` list is the declaration order, the merge order and an input of the graph digest; replaying the same declaration yields the same order and the same digest.
- **Join rule**: each declared dependency edge has one join point; a consuming step waits for all of its predecessors to settle before it continues.
- **Merge rule**: deterministic concatenation of the unit results in declared order. Dispatch, join, merge, retry and failure rules are owned by `.specify/shared/definitions/subagent-definitions.md` § The Concurrency Obligation and the five concurrency facts named in "Boundaries"; this document adds none.
- **Well-formedness invariants** (judged by the read-only judgement): (i) `unit_id` is unique inside the run; (ii) every `depends_on` id resolves to an earlier declaration position, so the graph is acyclic; (iii) an edge exists if and only if the dependent unit's declared `inputs` intersect the predecessor's declared `output_paths` — an undeclared consumption and a declared edge without consumption are both defects.
- **Graph digest**: the graph identity is computed over the block `units` in declaration order from the declared unit fields, using the algorithm, canonicalization identifier and field order owned by `digest` in the facts entry. The canonical form serializes each unit as sorted compact JSON over the declared fields, joins the unit serializations with a single newline and hashes the UTF-8 bytes to lowercase hex. The judgement always renders the recorded digest, the recomputed digest and their match; a mismatch is a documented check failure. Recomputation reads only block fields and depends on no environment.

## Degree bound

A candidate unit is admitted only when it passes the granularity floor and is worth its coordination cost; the admitted count never exceeds the declared ceiling.

- **Granularity floor**: a candidate is admitted only if it is independently verifiable — it carries its own acceptance evidence and a verifier distinct from its executor. A candidate that fails this test is merged back into its parent unit, and the refusal is recorded with one declared refusal reason from `refusal_reasons` in the facts entry plus the deciding evidence. The refusal reason set is closed and grows only by revising the facts entry; a refusal missing its reason or its evidence is an incomplete reading.
- **Coordination-cost test**: a split is admitted only when the expected independent execution beats the merged single-unit path by at least the declared margin on one axis named in the declared axis domain, or when a declared separation obligation token requires separated execution with its declared evidence form. The axis domain, margin, unit, and obligation tokens with their evidence forms are owned by `coordination_cost` in the facts entry; this document repeats none of them. The declared margin must be a positive number; a rationale row names either an axis with a non-empty comparison basis and a numeric margin whose absolute difference from the declared margin is less than `1e-9`, or a declared separation obligation token with non-empty evidence. A missing or invalid rationale row, or a missing rationale row for an admitted unit in a non-degraded reading, is an incomplete reading.
- **Unit-count ceiling**: `unit_count_ceiling` in the facts entry is the declared integer ceiling of admitted units and is at least two. It is an independent declared value: it is never derived from `.specify/shared/declarations/facts/concurrency-slot-and-reserve.yaml` or from any runtime slot bound, and it never widens a runtime dispatch bound (at dispatch the smaller bound applies). When the ceiling binds, the proposal admits the first declared candidates in declaration order up to the ceiling and refuses the rest with the declared ceiling refusal reason and its evidence, merging them; the judgement reports a documented check failure when an admitted reading exceeds the declared ceiling. The declared ceiling is read at judgement time and is never frozen into source.

## Non-decomposable mapping

A request carrying a non-decomposable signal proceeds serially as exactly one unit after the assessment records the deciding shape and the mapped serial reason.

**Total shape precedence**: the four non-decomposable shapes are considered in the key order of `shape_serial_codes` in the facts entry; the first shape whose condition holds decides the mapped code row, and the deciding shape key is written to `deciding_shape`. In priority order the shapes are: a single writer (intersecting file-level write paths); a fixed combination order; atomic acceptance (the change can only be accepted as one whole unit); and no legal carrier (decided by the carrier capability probe condition, with exactly one mapped code recorded per reading).

The mapped serial codes are existing members of the closed vocabulary `.specify/shared/declarations/facts/serial-reason.yaml`; this feature extends no vocabulary and coins no code. Each recorded serial reason carries the declared evidence form of its code in that vocabulary (a bare placeholder is never evidence). The capability probe decides which code applies for the no legal carrier shape. A budget reserve condition remains a dispatch budget condition and is never a structural shape.

The judgement performs its shape check only as a member comparison of the recorded `effective_reason` against the declared code row of the recorded `deciding_shape`; it never re-derives or recomputes the serial code.

## Recording obligations

The assessment records its outcome inside the same existing concurrency reading record — the record handed to `concurrency-check.py reading --record` under the existing per-entry naming convention; the record schema and the existing reading judgement stay owned by `.specify/shared/declarations/facts/effective-concurrency.yaml` and `.specify/scripts/python/concurrency-check.py`. No second record, store, index, cache or log is created.

**Structure block**: the outcome lives in the block at the dotted location owned by `structure_block.location` in the facts entry (the `evidence.structure` block of that record). The block field set is closed and owned by `structure_block.fields`; the required fields and the conditional presence of `deciding_shape`, `supersession` and `degradation_reason` follow that entry. A field outside the declared set is rejected as an input error naming the offending field; a missing required block field is an input error; the block is never extended with undeclared fields.

**Four observables**: every recorded block carries (a) the classification verdict and its evidence line; (b) the unit graph digest — the deterministic digest of the declared units in declaration order (see "Execution graph"); (c) the `requested` / `effective` / `effective_reason` concurrency triple, rendered verbatim by the judgement and never recomputed or re-derived (interval overlap and the triple's computation stay owned by the existing concurrency owner); and (d) the degree rationale — one rationale row per admitted unit plus one refusal row per refused candidate, each carrying its declared reason and evidence.

**Supersession**: on a material change of scope or of admitted units, the rebaseline is written inside the same record: `supersession` appears with the two declared fields from `structure_block.supersession.fields` — the superseded graph digest and one change reason from `structure_block.supersession.change_reasons`. No second record file is ever written. The judgement validates a present reference only and never infers its absence.

**Top-level units seam**: the record's optional top-level unit list is an existing record shape; when present, every top-level `unit_id` must belong to the unit set declared by the block (an outside id is a reading defect), and the judgement never infers or fills block units missing from that list.

**One record**: the structure block rides the existing concurrency reading record written by the running session-holding agent's one-shot pre-action assessment (the same writer as the concurrency triple); the judgement is read-only and writes nothing.

## Degradation

Degradation is explicit and fail-closed. When the facts entry or a required input is missing, unreadable, structurally incomplete, or carries an out-of-domain value, the assessment records the degradation class literal — read by pointer from `.specify/shared/declarations/facts/effective-concurrency.yaml` (`not_evaluated_literal`) — together with one declared degradation reason from `degradation_reasons` in the facts entry, and continues as exactly one serial unit with the existing factual serial code for a unit set of size zero or one. It never records a guessed class or a guessed split.

A degraded reading is a recorded reading: the judgement renders it faithfully and passes (exit 0), with no `class_evidence` required and an empty degree rationale allowed, and its shape constraint is exactly one unit. Degradation reason tokens and their fixed positions are owned by `degradation_reasons` in the facts entry; the fail-closed fallback group for an unreadable facts entry is an engine protocol constant only.

When the recorded structure block is missing or unreadable, carries a field outside the declared set, or a required input is missing or out-of-domain, the read-only judgement reports an input error (exit 2) naming the reason or the offending field and never judges a pass; it never falls back to a defaulted class. A documented check failure — the block's checks such as a digest mismatch, a class-shape contradiction, missing class evidence, graph well-formedness, unit-set divergence, an incomplete refusal or degree rationale, an over-ceiling admitted count or an invalid supersession reference — exits 1; a faithfully recorded reading that fails none exits 0.

## Boundaries

This document defines meanings only; it integrates with the following owners by pointer and never restates their rules:

- `.specify/shared/definitions/subagent-definitions.md` — the concurrency obligation, the Pre-action assessment paragraph, the three execution modes, and dispatch/join/merge/failure rules; the structure review is the structure face of that same one-shot assessment, and this integration owner is not edited here.
- `.specify/shared/declarations/facts/concurrency-class.yaml`, `.specify/shared/declarations/facts/serial-reason.yaml`, `.specify/shared/declarations/facts/effective-concurrency.yaml`, `.specify/shared/declarations/facts/concurrency-slot-and-reserve.yaml`, `.specify/shared/declarations/facts/concurrency-contract.yaml` — the concurrency class table, the serial-reason vocabulary, the reading schema and literal, the slot and reserve bounds and the concurrency contract; this feature adds no code, no metric and no bound to them.
- `.specify/shared/guidelines/task-complexity-rubric.md` — the size tier source cited by the classification criteria; its tier names, signals and thresholds are not repeated here.
- `.specify/shared/guidelines/confirmation-gates.md` — the gate criteria and destructive list stay owned there: the structure review adds no gate, exemption or criterion and never widens the destructive list; a refusal there stops only the affected unit, never the whole assessment.
- `.specify/shared/definitions/flow-class-definitions.md` — the flow-class axis is a different axis and stays untouched.

**Out of scope**: no second assessment, trigger, record, store, index, cache, log, metric or gate; no dispatch mechanism, scheduler, queue or transport; no extension of the serial-reason vocabulary; no persistence of structure history or dashboards; no new resident instruction section. The machine-read domains remain the single facts entry `.specify/shared/declarations/facts/pre-action-structure-review.yaml`, and every framework source here is projected to its runtime mirror by the existing mirror generator rather than hand-edited.
