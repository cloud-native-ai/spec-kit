# Data Model — Closure Hard Gate（闭合硬门）

**Feature**: 115 | **Spec**: `requirements.md` | **Plan**: `plan.md`
**Scope**: this feature adds **no new data store and no new schema**. The entities below are (a) one existing engine-owned payload the feature persists and reads, (b) the reading records this feature obliges, (c) the declaration surfaces the guard reads. Field semantics of the payload are owned by the engine and `shared/workflow/acceptance-hardening.md` § Closure Verdict — this model names them, it never redefines them.

## E-1 — Closure verdict payload

The deterministic judgement's complete JSON record for one tree, written by the engine through `--json-out`.

| Aspect | Value | Owner |
|--------|-------|-------|
| Produced by | `scripts/python/closure-acceptance-check.py` (unchanged) | engine |
| Field set (consumed, not redefined) | `verdict`, `reasons`, `waived`, `final_path`, `flow_class`, `claimed_status`, `claimed_status_source`, `tasks`, `smoke`, `completion_conditions`, `spec_dir` | engine; semantics per § Closure Verdict |
| Reading identity (recorded beside the payload — never an engine field) | `CLOSURE_READING_COMMIT` (40-hex: `git rev-parse HEAD` at the reading — the commit whose tree is measured, i.e. the **first parent** of the implement close-out commit), `CLOSURE_READING_TREE_STATE` (fixed literal `candidate-close-out-tree`: every product final, clean working tree, both carriers `Planned`), `CLOSURE_READING_AT` (ISO-8601 UTC) | this spec; written to the stage evidence index (A-03), not inside the payload |
| `verdict` domain | `accept` \| `block` (binary; no third value) | § Closure Verdict |
| `reasons` | closed set of templates emitted on `block` | § Closure Verdict |
| `waived` | list of `{code, target}`; non-empty only when `--waive` removed a blocking reason | § Closure Verdict |
| Measured evidence | `test-evidence/plan-engine-contract.txt`; `research.md` M-02…M-05 | this spec's Phase 0 |

## E-2 — Payload location (fixed file)

| Aspect | Value |
|--------|-------|
| File name | `closure-verdict.json` (STR-004) |
| Directory | the stage evidence directory the dispatching skeleton declares — `EVIDENCE_DIR` (`stage-prompts.md:20`); this spec does not define the directory |
| Cardinality | exactly one file per implement close-out; it carries **the last (closure-use) reading** |
| Writer | the engine only, through `--json-out` (the flag triggers the write) |
| Reader | driver U4 (payload reading) and any consumer the owner admits |
| Nature | per-close-out evidence, **not** a store: no index, no ledger, no dispatch mechanism |
| Reading identity companion | recorded in `test-evidence/stage-evidence-index.md` (same `EVIDENCE_DIR`, not a sidecar file); written only together with a payload write — an exit-2 attempt or any attempt that writes no payload writes no identity row; the reading is taken on a clean working tree so the measured tree equals `CLOSURE_READING_COMMIT`'s tree, and no commit may land between the reading and the flip |

## E-3 — Execution-side close-out reading

The reading the dispatched implement stage takes before it claims closure.

| Field | Meaning | Constraint |
|-------|---------|------------|
| `tree` | the exact tree being closed: every implement product final (task rows, `SC-NNN_status` rows, smoke record, stage evidence), clean working tree, both status carriers still `Planned`; its commit is `CLOSURE_READING_COMMIT`, and the payload, the identity rows and the flip land in the single close-out commit whose first parent is that commit | a reading of an earlier tree is not a measurement of this one (I-4) |
| `command` | the engine invocation with `--json-out` targeting E-2 | engine's declared surface only |
| `exit_code` | `0` / `1` / `2` | `2` = input defect, never `accept` (I-3) |
| `verdict` | read from the payload | `accept` → may proceed to flip + completion signal; `block` → must not (I-2) |
| `payload_pointer` | path named in the stage return | returned with the `verdict` in every outcome |
| `reading_identity` | `CLOSURE_READING_COMMIT` / `CLOSURE_READING_TREE_STATE` / `CLOSURE_READING_AT` recorded beside the payload in the stage evidence index | written only when the payload is written; the stale-payload discriminator (I-3) |

## E-4 — U4 closure reading

The independent verification's double reading of the same close-out.

| Field | Meaning | Constraint |
|-------|---------|------------|
| `payload_reading` | read of E-2 and its recorded identity: present, non-empty, parsable, identity row present with `CLOSURE_READING_COMMIT` equal to the **first parent** of the commit under verification, `verdict` = `accept` | missing / empty / unparsable / identity-absent-or-mismatched / non-`accept` → stage incomplete, named (I-1, I-3, I-8) |
| `rerun` | independent execution of the same engine on the implement close-out commit's tree (both carriers already `Implemented`); its reading is captured on a distinct path (e.g. `u4-rerun.json`) or stdout, never overwriting E-2 | waiver set reproduced when `waived` non-empty (I-7) |
| `compare` | the payload identity matched first (commit equality against the close-out commit's first parent, tree-state literal, parsable timestamp); then the two `verdict`s compared — and only the verdicts | `claimed_status` difference is expected, not an inconsistency; an identity mismatch is a stale reading, not a verdict axis (I-3, I-6) |
| `containment` | post-close-out reading: U4 first rewrites `verification.md`'s `HARD_GATE_END_SHA` row from the implement stage's pre-close-out value to the commit under verification and commits that record line, then runs the declared fan-out guard over `base..end` (C-204) and records the reading in `EVIDENCE_DIR` | the judged range therefore contains the flip, the payload, the identity rows and both in-stage guard transcripts; the claim is **one-shot and bounded** — the END record commit and this reading's own transcript fall outside the judged range by construction and are **not judged by this gate**; nothing after `end` is claimed, and later changes are not bound by this gate |
| `record` | `(command, exit_code, verdict, payload_pointer)` per the existing stage-status convention | not a second ledger |

## E-5 — Hard-gate obligation entry

The single definition of the gate, carried by one owner subsection (`### The record-based hard gate at implement close-out`, inside `shared/workflow/acceptance-hardening.md` § Feature Status).

| Element | Content (owner-page clause, C-101) |
|---------|------------------------------------|
| E-5.1 record-based run | before the flip and the completion signal, the judgement runs **on the exact tree being closed** |
| E-5.2 payload persistence | the complete payload goes through `--json-out` to E-2 |
| E-5.3 `block` prohibition | a `block` verdict forbids both the `Implemented` flip and the completion signal |
| E-5.4 input defect | exit code 2 is an input defect — repair and re-run; never `accept` |
| E-5.5 non-claim | the gate is a reading/evidence obligation, not a fifth condition, a second verdict, a new status or a second counter |

## E-6 — Pointer edge

| From | To | Constraint |
|------|----|------------|
| `stage-prompts.md` § Independent Verification (U4 procedure) | owner path + section anchor | procedure only; definition stays in E-5 |
| `templates/commands/implement.md` (one line) | owner path + section anchor | pointer only — no condition table, reason set, threshold or exit-code value |
| `skills/internal/implement-feature/SKILL.md` (one line) | owner path + section anchor | pointer only, same constraint |

## E-7 — Declared change-set (fan-out)

The containment guard's subject (`contracts/stability-boundary.contract.md` C-204). Classes are declared and their members mechanically derived — never hand-listed; C-205 pins the equality between declaration and derivation. The guard reads `verification.md` for `HARD_GATE_BASE_SHA` (`6a8757bea6fc619dc914fc9fcb9267b554b23198`, clarify close-out) and `HARD_GATE_END_SHA`. **`HARD_GATE_END_SHA` is one row written twice, in order**: the implement stage writes the last content commit (the pre-flight reading's end), and the driver U4 rewrites it to the implement close-out commit — the commit that flips both carriers to `Implemented` and carries the payload and the identity rows — before running the authoritative reading. **The judged range is `base..end` with the post-close-out value**, so it contains the flip, the payload, the identity rows and both in-stage guard transcripts; the pre-flight reading uses the same guard and the same predicates over the pre-close-out value and is not the claim's judged range. The END record commit and the U4 reading's own transcript fall outside the judged range by construction; the claim is one-shot and bounded to `base..end`, and nothing after `end` is asserted — later changes are not bound by this gate. The spec-directory class additionally uses `HARD_GATE_IMPLEMENT_ENTRY_SHA` — captured at implement entry into `notes/pre-change-measurements.md` — as the referent of its implement-slice invariant (only `verification.md`, `coverage-baseline.txt`, `notes/`, `test-evidence/` and `tasks.md` may change between it and `HARD_GATE_END_SHA`, and inside `tasks.md` only task-row sigil transitions plus a `[~]` row's trailing `<!-- deferred: <reason> -->` comment; a missing row fails loudly).

| Class | Members |
|-------|---------|
| Edited sources | `shared/workflow/acceptance-hardening.md`; `skills/external/sdd-loop-driver/references/stage-prompts.md`; `templates/commands/implement.md`; `skills/internal/implement-feature/SKILL.md` |
| Generated copies | `.specify/shared/workflow/acceptance-hardening.md`; `.specify/skills/sdd-loop-driver/references/stage-prompts.md`; `.specify/skills/internal/implement-feature/SKILL.md`; `.claude/commands/speckit.implement.md`; `.github/prompts/speckit.implement.prompt.md`; `.qoder/commands/speckit.implement.md`; `.opencode/command/speckit.implement.md` |
| New test module | `tests/contract/test_closure_hard_gate.py` |
| This spec's directory | `.specify/specs/115-closure-hard-gate/` (plan set, tasks, verification, test evidence) |
| Status carriers (the flip this gate governs) | `.specify/features.md`; `.specify/features/115-closure-hard-gate.md` |
| Stage accounting (declaration-driven: every store root declared in `shared/declarations/facts/runtime-store-layout.yaml`, plus `.specify/state/`) | Members derived at guard time from the declaration (includes `.specify/exec-quant/records/`); this model does not enumerate them |

## Invariants

*Scope note: these invariants restate this spec's own FR obligations for the design view — they are not a second normative definition. The obligation's owner is `shared/workflow/acceptance-hardening.md` § Feature Status § The record-based hard gate at implement close-out; its payload field semantics are owned by § Closure Verdict.*

| ID | Invariant | Source |
|----|-----------|--------|
| I-1 | If the implement close-out commit claims `Implemented` on either carrier or emitted the completion signal, E-2 exists for that close-out with `verdict: accept`. A text-only "checker accept" is not a reading. | FR-001, SC-001 |
| I-2 | `verdict: block` ⇒ no carrier written `Implemented`, no completion signal, explicit anomaly line with the payload pointer and reasons. | FR-001, SC-001 |
| I-3 | Exit code 2 is an input defect: repaired and re-run on the same tree; never recorded or read as `accept` (and it writes no payload; a pre-existing payload is not read as this close-out's reading because the reading identity is absent or its `CLOSURE_READING_COMMIT` does not equal the close-out commit's first parent). | FR-001, edge case |
| I-4 | The execution-side reading measures the candidate close-out tree (all products final, clean working tree, carriers still `Planned`); earlier readings do not substitute. | FR-001, A-07 |
| I-5 | E-2 holds exactly one closure-use reading; earlier conclusions remain in the stage return and the stage evidence index (`test-evidence/stage-evidence-index.md`, path and shape per A-03) — never silently discarded. | A-03, edge case |
| I-6 | The payload's recorded identity is a comparability precondition; once it matches, the U4 comparison is on `verdict` only — `claimed_status` `Planned` (execution-side) vs `Implemented` (U4) is expected. | FR-003, A-02 |
| I-7 | When `waived` is non-empty, the U4 re-run reproduces the same waiver set; otherwise the readings are incomparable and the stage is incomplete. | A-04 |
| I-8 | Any U4 reading missing, empty, unparsable, identity-absent-or-mismatched, non-`accept`, or verdict-inconsistent ⇒ stage incomplete, named; next stage not dispatched. | FR-003, SC-002 |
| I-9 | The obligation's definition appears once (owner subsection); consumption surfaces carry pointers only; the fixed file name appears exactly at its two declared sites. | FR-004, SC-004 |
| I-10 | `scripts/python/closure-acceptance-check.py` and `shared/declarations/facts/driver-completion-sentinels.yaml` are byte-identical to their frozen SHA-256 pins; four conditions and four transitions keep their text; no fifth condition, status, verdict or counter exists. | FR-002, FR-006, SC-003 |
| I-11 | The tracked change set between the clarify close-out and the implement close-out commit (`base..end`, with `end` = `HARD_GATE_END_SHA` rewritten to the close-out commit by the driver U4) is a subset of E-7's declared classes; paths outside fail the guard, and the declaration-driven classes must equal their mechanical derivation (C-205); the claim is one-shot and bounded to `base..end` — no commit after `end` is judged, and later changes are not bound by this gate. Every declared class also passes its in-set structural invariant (C-205): mirrors and per-tool copies byte-equal their generator outputs; the driver reference keeps the `四条件同时成立` literal, never carries `三条件同时成立`, and adds only the U4 paragraph and the owner pointer line; the new-test class is exactly `tests/contract/test_closure_hard_gate.py` with a test-name set equal name-by-name to the two contracts' traceability tables and no edit to any existing test or fixture; the status carriers change only Feature 115's registry row cells (Status / Last Updated) and keep the detail's Status value in the closed status domain with its canonical state-machine projection block byte-identical and no H2 section removed; inside the implement slice the detail changes only Status / Last Updated lines, `Latest Review` appends and `Status Tracking` records; this spec directory changes only within its declared artifact vocabulary with no deletion or rename, and inside the implement slice (`HARD_GATE_IMPLEMENT_ENTRY_SHA`..`HARD_GATE_END_SHA`) only `verification.md`, `coverage-baseline.txt`, `notes/`, `test-evidence/` and `tasks.md` change — `tasks.md` only by task-row sigil transitions plus a `[~]` row's trailing `<!-- deferred: <reason> -->` comment, each changed line identical to its base line once the sigil and that comment are stripped, with no added or removed task row and no rewrite of descriptions, clause citations, phase structure, DoD / Completion Gate items or `## ` headings; stage-accounting records are single-entry, non-empty and parse per their store's declared content class. | SC-005 |
| I-12 | The added obligation creates no store, index, registry, ledger or dispatch mechanism; E-2 is per-run evidence. | FR-006 |

## State notes

No feature-status value, transition or counter is added (I-10). The only state-like flow is the per-close-out file lifecycle inside EVIDENCE_DIR: `absent → written(accept|block) with its identity row → (on block repair) overwritten by the next closure-use reading, whose identity row is rewritten in the same step`; an exit-2 attempt writes neither payload nor identity, and any pre-existing file stays in place with its stale identity — never read as the current close-out's reading because `CLOSURE_READING_COMMIT` does not equal the close-out commit's first parent (I-3). This lifecycle is evidence rotation for one close-out, not a state machine. The one row that is deliberately written twice is `verification.md`'s `HARD_GATE_END_SHA` (E-7): implement stage value → close-out commit value, rewritten by the driver U4 before the authoritative containment reading.